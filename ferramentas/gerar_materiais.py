#!/usr/bin/env python3
"""
Gera os materiais impressos de um tema a partir de um arquivo-fonte em
materiais/fontes/ (veja docs/ia/05-materiais.md).

Uso:
  python3 ferramentas/gerar_materiais.py materiais/fontes/notacao_cientifica.py

Saída (em atividades/<SERIE>/):
  <SLUG>-lista.pdf          lista do aluno (sem gabarito)
  <SLUG>-gabarito.pdf       gabarito com resolução e critérios
  <SLUG>-guia.pdf           guia do professor (inclui o conteúdo de quadro para o caderno): visão geral, roteiro slide a slide, quadro,
                            exemplos, dúvidas comuns, perguntas de checagem, demonstração e plano B
  <SLUG>-ficha-grupos.pdf   ficha de atividade em grupo (só se FICHA existir)
E em materiais/fontes/<SLUG>.md: tudo em Markdown editável (versão do professor).

O arquivo-fonte define: SLUG, SERIE, TEMA, CODIGOS, Q (questões), QUADRO,
ou QUADROS (lista de pares título/texto), e opcionalmente os campos do guia (OBJETIVO,
PRE_REQUISITOS, NOTAS, DUVIDAS, EXEMPLOS_EXTRA, EXPERIMENTO (dicionário), DEMONSTRACAO, PLANO_B, SAIDA), FICHA, FICHA_TITULO, FICHA_GABARITO (vai para o gabarito) e RODAPE.
Cada questão de Q é (enunciado, alternativas ou None, letra certa ou None, resolução).
Requer: pip install playwright markdown && python3 -m playwright install chromium
"""
import sys, re, pathlib, importlib.util, asyncio, tempfile
import markdown
from playwright.async_api import async_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
ASSETS = (RAIZ / 'assets').as_uri()
L = 'ABCDE'

def carregar(caminho):
    spec = importlib.util.spec_from_file_location('fonte', caminho)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    # conteúdo do guia do professor pode vir de materiais/fontes/guias_<série>.py (GUIAS[slug] = dict(...))
    n = m.SERIE.split('-')[0]
    g = pathlib.Path(caminho).resolve().parent / f'guias_{n}.py'
    if g.exists():
        sg = importlib.util.spec_from_file_location(f'guias_{n}', g)
        mg = importlib.util.module_from_spec(sg); sys.path.insert(0, str(g.parent)); sg.loader.exec_module(mg)
        for k, v in getattr(mg, 'GUIAS', {}).get(m.SLUG, {}).items():
            setattr(m, k, v)
    return m

def md2html(txt):
    """Markdown -> HTML protegendo as fórmulas $...$ (viram \\( \\) para o KaTeX)."""
    maths = []
    def limpa(x):  # KaTeX não aceita "·" dentro de \text{...}: troca por \cdot fora do texto
        while True:
            y = re.sub(r'\\text\{([^{}]*)·([^{}]*)\}', r'\\text{\1}\\cdot\\text{\2}', x)
            if y == x: return y
            x = y
    def guarda(m): maths.append(limpa(m.group(1))); return f'@@M{len(maths)-1}@@'
    disp = []
    def guarda_d(m): disp.append(limpa(m.group(1))); return f'@@D{len(disp)-1}@@'
    txt = re.sub(r'\$\$(.+?)\$\$', guarda_d, txt, flags=re.S)
    h = markdown.markdown(re.sub(r'\$(.+?)\$', guarda, txt))
    h = re.sub(r'@@D(\d+)@@', lambda m: '\\[' + disp[int(m.group(1))] + '\\]', h)
    return re.sub(r'@@M(\d+)@@', lambda m: '\\(' + maths[int(m.group(1))] + '\\)', h)

CSS = '''
@page{size:A4;margin:16mm}
body{font-family:'Archivo',Arial,sans-serif;font-size:11pt;line-height:1.4;color:#111}
.cab{position:relative;border:2px solid #111;border-radius:8px;padding:6px 86px 6px 12px;font-size:10pt;line-height:1.25}
.cab-l{display:flex;gap:14px;align-items:flex-end;margin:6px 0}
.campo{display:flex;align-items:flex-end;gap:5px;white-space:nowrap}
.campo b{font-weight:700}
.campo i{flex:1;border-bottom:1.2px solid #111;min-width:30px;height:1.05em}
.campo.g{flex:1}.campo.p{flex:0 0 auto}.campo.p i{width:70px;flex:none}.campo.pp i{width:38px;flex:none}
.nota{position:absolute;top:6px;right:8px;bottom:6px;width:68px;border:1.5px solid #111;border-radius:6px;font-size:9pt;text-align:center;padding-top:2px}
h1{font-family:'Archivo Black',Arial,sans-serif;text-transform:uppercase;font-size:15pt;margin:14px 0 2px}
h1.uma-linha{max-width:170mm;font-family:'Archivo',Arial,sans-serif;font-weight:800;text-transform:none;font-size:13pt;white-space:nowrap;overflow:hidden;margin:12px 0 6px;letter-spacing:-.01em}
h2{font-family:'Archivo Black',Arial,sans-serif;text-transform:uppercase;font-size:12pt;margin:14px 0 4px;border-bottom:2px solid #111;padding-bottom:2px}
.cod{font-size:9pt;color:#444;margin:0 0 10px}
.q{break-inside:avoid;margin:0 0 12px} .q p{margin:3px 0}
.alts{list-style:none;padding:0;margin:4px 0 0 14px} .alts li{margin:2px 0}
.alts.c3{display:grid;grid-template-columns:repeat(3,1fr);column-gap:10px}
.esp{border:1.5px dashed #999;border-radius:6px;height:170px;margin-top:6px}
.quebra{break-before:page}
.sol{break-inside:avoid;margin:0 0 10px} .sol p{margin:3px 0}
.quadro h2{border:0;margin:4px 0}
.quadro{border:3px solid #111;border-radius:10px;padding:6px 16px 10px;font-size:11.5pt}
.quadro ul{margin:3px 0 3px 18px;padding:0} .quadro p{margin:4px 0}
.ficha li{margin:3px 0} .ficha ol li{margin:8px 0 34px}
.katex{font-size:1.05em}
.rodape{font-size:8.5pt;color:#666;margin-top:10px}
.guia h2{margin-top:16px;break-after:avoid}
.resumo{display:grid;grid-template-columns:1fr 1fr;gap:4px 18px;border:2px solid #111;border-radius:8px;padding:8px 12px;font-size:10.5pt}
.resumo p{margin:2px 0}
table.rot{width:100%;border-collapse:collapse;font-size:9.5pt} .rot th,.rot td{border:1px solid #999;padding:3px 6px;vertical-align:top;text-align:left}
.rot th{background:#111;color:#fff} .rot tr.pausa td{background:#ffe7a8;font-weight:bold} .rot td.n{width:22px;text-align:center} .rot td.min{width:38px;text-align:center}
.duv{break-inside:avoid;border-left:5px solid #2d5bff;padding:2px 0 2px 10px;margin:0 0 8px} .duv p{margin:2px 0}
.ex{border:1.5px solid #111;border-radius:8px;padding:4px 10px;margin:0 0 8px} .ex p{margin:3px 0}
.ex svg{display:block;max-height:95px;width:auto;margin:4px 0}
.dados td{height:22px}
.caixa{border:2px dashed #111;border-radius:8px;padding:4px 12px;margin:0 0 8px;break-inside:avoid} .caixa p{margin:3px 0}

'''

def pagina(corpo):
    return f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="stylesheet" href="{ASSETS}/fonts/fonts.css"><link rel="stylesheet" href="{ASSETS}/vendor/katex/katex.min.css">
<style>{CSS}</style></head><body>{corpo}
<script src="{ASSETS}/vendor/katex/katex.min.js"></script><script src="{ASSETS}/vendor/katex/auto-render.min.js"></script>
<script>renderMathInElement(document.body,{{delimiters:[{{left:'\\\\(',right:'\\\\)',display:false}},{{left:'\\\\[',right:'\\\\]',display:true}}],throwOnError:false}});document.fonts.ready.then(function(){{document.querySelectorAll('.uma-linha').forEach(function(h){{var t=13;while(h.scrollWidth>h.clientWidth&&t>8.5){{t-=.25;h.style.fontSize=t+'pt';}}}});document.body.dataset.ok=1}})</script>
</body></html>'''

def cabecalho(rotulo='Aluno(a)'):
    """Cabeçalho geral, para qualquer escola e professor: todos os campos em branco, exceto a disciplina."""
    c = lambda r, larg='': f'<span class="campo{(" " + larg) if larg else ""}"><b>{r}:</b><i></i></span>'
    return ('<div class="cab"><div class="cab-l">' + c('Escola', 'g') + '</div>'
            '<div class="cab-l">' + c('Professor(a)', 'g') + '<span class="campo p"><b>Disciplina:</b> Física</span>' + c('Turma', 'p') + '</div>'
            '<div class="cab-l">' + c(rotulo, 'g') + '<span class="campo p"><b>Data:</b> ____/____/______</span></div>'
            '<div class="nota"><b>Nota</b></div></div>')

def html_lista(F):
    b = [cabecalho(), f'<h1 class="uma-linha">Lista de exercícios · {F.TEMA}</h1>']
    for i, (enun, alts, resp, res) in enumerate(F.Q, 1):
        if alts:
            cls = 'alts c3' if max(len(x) for x in alts) < 32 else 'alts'
            a = f'<ul class="{cls}">' + ''.join(f'<li><b>{L[k]})</b> {md2html(x)[3:-4]}</li>' for k, x in enumerate(alts)) + '</ul>'
        else:
            a = '<div class="esp"></div>'
        b.append(f'<div class="q">{md2html(f"**{i}.** " + enun)}{a}</div>')
    return ''.join(b)

def html_gabarito(F):
    b = [f'<h1>Gabarito e resolução · {F.TEMA}</h1>']
    for i, (enun, alts, resp, res) in enumerate(F.Q, 1):
        b.append('<div class="sol">' + md2html(f"**{i}.** " + (f"**{resp}.** " if resp else "") + res) + '</div>')
    if getattr(F, 'FICHA_GABARITO', None):
        b.append(f'<h2>{F.FICHA_TITULO}: respostas esperadas</h2><div class="sol">{md2html(F.FICHA_GABARITO)}</div>')
    return ''.join(b)

def blocos_quadro(F):
    """Mantém fontes antigas e permite uma página de quadro por bloco."""
    return getattr(F, 'QUADROS', None) or [(F.TEMA, F.QUADRO)]


def html_quadro(F):
    return ''.join(
        f'<section class="{("quebra" if i else "")}"><h1>Conteúdo de quadro · {titulo}</h1>'
        f'<div class="quadro">{md2html(texto)}</div>'
        f'<p class="rodape">{getattr(F, "RODAPE", "Um quadro por bloco.")}</p></section>'
        for i, (titulo, texto) in enumerate(blocos_quadro(F)))


# ------------------------------------------------------------------ guia do professor
def _aula(F):
    arq = RAIZ / 'aulas' / F.SERIE / f'{F.SLUG}.html'
    return arq.read_text(encoding='utf-8') if arq.exists() else ''

def _txt(h):
    import html as H
    h = re.sub(r'<script.*?</script>|<style.*?</style>|<svg.*?</svg>', ' ', h, flags=re.S)
    return ' '.join(H.unescape(re.sub(r'<[^>]+>', ' ', h)).split())

def _minutos(sl, i):
    lab = (re.search(r'aria-label="([^"]*)"', sl) or [None, ''])[1]
    if i == 0: return 1
    if re.search('grupo', lab, re.I): return 15
    if re.search(r'<canvas|class="(cc|vf|tl)\b|data-pista|data-som|data-doppler|class="sim|data-termica|data-th-', sl): return 9
    if re.search(r'class="steps"', sl) and 'frag' in sl: return 7
    if 'class="quiz' in sl or 'class="opt' in sl: return 5
    if 'class="summary' in sl or 'Síntese' in lab: return 2
    return 4

def _tipo(sl, i):
    lab = (re.search(r'aria-label="([^"]*)"', sl) or [None, ''])[1]
    if 'class="slide pausa' in sl: return 'Pausa'
    if i == 0: return 'Capa'
    for chave, nome in (('Previsão', 'Previsão'), ('Simulação', 'Simulação'), ('Exemplo', 'Exemplo'), ('Pergunta', 'Pergunta'),
                        ('Erros comuns', 'Erros comuns'), ('Voltando', 'Retomada'), ('Síntese', 'Síntese'), ('Conceito', 'Conceito')):
        if lab.startswith(chave): return nome
    k = re.search(r'class="kicker">([^<]*)', sl)
    return (k.group(1).split('·')[0].strip() if k else 'Slide')[:22]

DICA = {'Capa': 'Apresente o tema e diga para que serve; avise que haverá uma aposta logo no início.',
        'Conceito': 'Faça do título uma pergunta para a turma. Revele um ponto por vez e peça um exemplo do dia a dia.',
        'Previsão': 'Leia a pergunta, dê 1 min para cada um escolher (mãos, cartões ou votação). Não diga a resposta: ela volta no fim.',
        'Simulação': 'Deixe a turma propor o que mexer. Faça as perguntas da leitura antes de mostrar o valor.',
        'Exemplo': 'Peça uma estimativa antes de revelar os passos. Revele um passo por vez.',
        'Pergunta': 'Votação rápida; peça a quem errou para explicar o raciocínio antes de mostrar a resposta.',
        'Erros comuns': 'Pergunte quem já pensou assim. Trate a ideia errada como hipótese razoável que não resiste ao teste.',
        'Retomada': 'Volte à aposta do início: quem mudou de ideia? Por quê?',
        'Síntese': 'Peça que a turma diga cada cartão com as próprias palavras antes de mostrar.',
        'Pausa': 'Bom ponto para encerrar o período. Na volta, retome com a pergunta do slide.'}

def _dica_livre(tipo):
    t = tipo.lower()
    for chave, dica in (('observ', DICA['Simulação']), ('simula', DICA['Simulação']), ('laborat', DICA['Simulação']),
                        ('explor', DICA['Conceito']), ('formaliz', 'Escreva a relação no quadro junto com o significado e a unidade de cada símbolo; peça um exemplo numérico rápido.'),
                        ('desafio', 'Dê 3 a 5 min em duplas; circule ouvindo as estratégias antes de corrigir.'),
                        ('retom', 'Retome com uma pergunta rápida para a turma; anote no canto do quadro o que ainda gera dúvida.'),
                        ('exemplo', DICA['Exemplo']), ('pergunta', DICA['Pergunta']), ('jogo', DICA['Pergunta']),
                        ('atividade', 'Forme os grupos, distribua papéis (leitor, escriba, porta-voz) e combine o tempo.'),
                        ('linha do tempo', 'Peça que a turma localize cada evento no tempo e no lugar; pergunte o que mudou de um para o outro.'),
                        ('compar', 'Peça à turma para apontar uma semelhança e uma diferença antes de mostrar a tabela.'),
                        ('síntese', DICA['Síntese']), ('aposta', DICA['Retomada'])):
        if chave in t: return dica
    return DICA['Conceito']

def _slides(F):
    h = _aula(F)
    return [x.split('</section>')[0] for x in re.split(r'(?=<section\b)', h) if x.startswith('<section')]

def html_guia(F):
    sl = _slides(F); h = _aula(F)
    dur = re.search(r'data-duracao-min="(\d+)"', h); per = re.search(r'data-periodos="(\d+)"', h)
    total = sum(_minutos(x, i) for i, x in enumerate(sl))
    plano = (f'{dur.group(1)} min em {per.group(1)} períodos' if dur and per else f'cerca de {total} min (1 período)')
    b = [f'<div class="guia"><h1>Guia do professor · {F.TEMA}</h1><p class="cod">Habilidades: {F.CODIGOS}</p>',
         '<div class="resumo">',
         f'<p><b>Duração:</b> {plano}</p><p><b>Slides:</b> {len(sl)}</p>',
         f'<p><b>Objetivo:</b> {md2html(getattr(F, "OBJETIVO", "ver capa da aula"))[3:-4]}</p>',
         f'<p><b>Pré-requisitos:</b> {md2html(getattr(F, "PRE_REQUISITOS", "—"))[3:-4]}</p>',
         f'<p><b>Materiais do aluno:</b> lista de exercícios e gabarito na aba Materiais</p>',
         f'<p><b>Sem internet:</b> a aula abre do pendrive; nada depende da rede</p></div>']
    # roteiro
    notas = getattr(F, 'NOTAS', {})
    linhas = []
    for i, x in enumerate(sl):
        lab = (re.search(r'aria-label="([^"]*)"', x) or [None, ''])[1]
        t2 = re.search(r'<h[12][^>]*>(.*?)</h[12]>', x, re.S); tit = _txt(t2.group(1)) if t2 else lab
        tipo = _tipo(x, i); nota = notas.get(lab) or DICA.get(tipo, '') or _dica_livre(tipo)
        cls = ' class="pausa"' if tipo == 'Pausa' else ''
        linhas.append(f'<tr{cls}><td class="n">{i+1}</td><td><b>{tipo}</b><br>{tit}</td><td class="min">{_minutos(x, i) if tipo != "Pausa" else "—"}</td><td>{md2html(nota)[3:-4] if nota else ""}</td></tr>')
    b.append('<h2>Roteiro slide a slide</h2><table class="rot"><tr><th>#</th><th>Slide</th><th>min</th><th>Como conduzir</th></tr>' + ''.join(linhas) + '</table>')
    b.append('<p class="rodape">Minutos estimados pelo tipo de slide; ajuste ao ritmo da turma.</p>')
    # quadro
    blocos = blocos_quadro(F)
    for k, (titulo, texto) in enumerate(blocos):
        pal = len(re.sub(r'<svg.*?</svg>|\$.*?\$', ' x ', texto, flags=re.S).split())
        b.append(f'<h2 class="quebra">Conteúdo de quadro · {titulo}</h2>'
                 f'<p class="cod">Para o caderno do aluno · cópia estimada: {max(3, round(pal / 15))} min (cerca de 15 palavras por minuto, mais os desenhos)</p>'
                 f'<div class="quadro">{md2html(texto)}</div>')
    # dúvidas
    duv = getattr(F, 'DUVIDAS', [])
    mitos = []
    for x in sl:
        for m in re.finditer(r'class="card wrong[^"]*">.*?<p>(.*?)</p>.*?class="card right[^"]*">.*?<p>(.*?)</p>', x, re.S):
            mitos.append((_txt(m.group(1)), _txt(m.group(2))))
    if duv or mitos:
        b.append('<h2>Dúvidas comuns dos alunos</h2>')
        b += [f'<div class="duv">{md2html("**“" + p + "”**")}{md2html(r)}</div>' for p, r in duv]
        if mitos:
            b.append('<p><b>Ideias erradas tratadas nos slides:</b></p>')
            b += [f'<div class="duv"><p><b>Ideia:</b> {a}</p><p><b>Na verdade:</b> {c}</p></div>' for a, c in mitos]
    # exemplos
    exs = []
    for x in sl:
        if '<div class="problem card">' in x:
            fig = re.search(r'<div class="vis[^"]*">(<svg.*?</svg>)</div>', x, re.S)
            x = re.sub(r'<div class="vis[^"]*">.*?</svg></div>', '', x, flags=re.S)
            pr = x.split('<div class="problem card">')[1].split('</div>')[0] + (fig.group(1) if fig else '')
            pr = re.sub(r'<p class="hint">.*?</p>', '', pr, flags=re.S)
            passos = re.findall(r'<li class="frag card[^"]*"><div>(.*?)</div></li>', x, re.S)
            exs.append(f'<div class="ex"><p><b>Nos slides:</b></p>{pr}<ol>' + ''.join(f'<li>{p}</li>' for p in passos) + '</ol></div>')
    extra = getattr(F, 'EXEMPLOS_EXTRA', [])
    if exs or extra:
        b.append('<h2>Exemplos para o quadro</h2>' + ''.join(exs))
        b += [f'<div class="ex">{md2html("**Extra " + str(k) + ".** " + e)}{md2html("**Resolução:** " + r)}</div>' for k, (e, r) in enumerate(extra, 1)]
    # perguntas de checagem
    pergs = []
    for x in sl:
        if 'class="opt' in x:
            tit = re.search(r'<h2[^>]*>(.*?)</h2>', x, re.S)
            ops = re.findall(r'<button class="opt"[^>]*?(data-correct[^>]*)?>(.*?)</button>', x, re.S)
            enun = re.search(r'</h2>\s*<p[^>]*>(.*?)</p>', x, re.S)
            certa = [_txt(o[1]) for o in ops if o[0]]
            expl = re.search(r'class="answer card[^"]*"[^>]*>(.*?)</div>', x, re.S)
            ops_txt = ' · '.join(_txt(o[1]) for o in ops)
            pergs.append(f'<div class="duv"><p><b>{(_txt(tit.group(1)).rstrip(':.?') + '.') if tit else ""}</b> {_txt(enun.group(1)) if enun else ""}</p><p style="color:#444">{ops_txt}</p>'
                         + (f'<p>{_txt(expl.group(1))}</p></div>' if expl else f'<p>Resposta: <b>{certa[0] if certa else "ver slide"}</b></p></div>'))
    if pergs:
        b.append('<h2>Perguntas de checagem (com resposta)</h2>' + ''.join(pergs))
    E = getattr(F, 'EXPERIMENTO', None)
    if E:
        b.append(f'<h2 class="quebra">Atividade experimental investigativa · {E["titulo"]}</h2>'
                 f'<p class="cod">Competência Específica 3 de Ciências da Natureza (BNCC): investigar, analisar dados e comunicar conclusões. Tempo: {E.get("tempo", "")}</p>')
        sec = [('Pergunta investigativa', E.get('pergunta')), ('Hipóteses que costumam aparecer', E.get('hipoteses')),
               ('Materiais', E.get('materiais')), ('Segurança', E.get('seguranca')), ('Procedimento', E.get('procedimento'))]
        b += [f'<div class="caixa"><p><b>{t}</b></p>{md2html(v)}</div>' for t, v in sec if v]
        if E.get('tabela'):
            cols, n = E['tabela']
            b.append('<table class="rot dados"><tr>' + ''.join(f'<th>{c}</th>' for c in cols) + '</tr>'
                     + ''.join('<tr>' + ''.join('<td>&nbsp;</td>' for _ in cols) + '</tr>' for _ in range(n)) + '</table>')
        sec = [('Análise dos dados', E.get('analise')), ('O que se espera encontrar', E.get('esperado')),
               ('Retomada dos conceitos', E.get('retomada')), ('Sem laboratório', E.get('sem_laboratorio'))]
        b += [f'<div class="caixa"><p><b>{t}</b></p>{md2html(v)}</div>' for t, v in sec if v]
    for campo, titulo in (('DEMONSTRACAO', 'Demonstração com material simples'), ('PLANO_B', 'Sem projetor (plano B)'), ('SAIDA', 'Pergunta de saída')):
        if getattr(F, campo, None):
            b.append(f'<h2>{titulo}</h2><div class="caixa">{md2html(getattr(F, campo))}</div>')
    b.append('<h2>Tarefa</h2><p>Lista de exercícios do tema (10 questões, gabarito com critérios na aba Materiais).</p></div>')
    return ''.join(b)


def html_ficha(F):
    return cabecalho('Grupo') + f'<h1 class="uma-linha">{F.FICHA_TITULO} · {F.TEMA}</h1><div class="ficha">{md2html(F.FICHA)}</div>'

def markdown_professor(F):
    cab = "```\nEscola: ______________________________________________\nProfessor(a): ______________________  Disciplina: Física  Turma: ______\nAluno(a): __________________________________  Data: ___/___/______\n```"
    out = []
    out += [f'# Guia do professor · {F.TEMA}', '']
    for campo, rot in (('OBJETIVO', 'Objetivo'), ('PRE_REQUISITOS', 'Pré-requisitos')):
        if getattr(F, campo, None):
            out += [f'**{rot}:** {getattr(F, campo)}', '']
    for titulo, texto in blocos_quadro(F):
        out += [f'## Conteúdo de quadro · {titulo}', texto, '']
    if getattr(F, 'DUVIDAS', None):
        out += ['## Dúvidas comuns dos alunos', '']
        for q, r in F.DUVIDAS:
            out += [f'**“{q}”** {r}', '']
    if getattr(F, 'EXEMPLOS_EXTRA', None):
        out += ['## Exemplos extras', '']
        for k, (e, r) in enumerate(F.EXEMPLOS_EXTRA, 1):
            out += [f'**Extra {k}.** {e}', '', f'*Resolução:* {r}', '']
    E = getattr(F, 'EXPERIMENTO', None)
    if E:
        out += [f"## Atividade experimental investigativa · {E.get('titulo', '')}", '']
        if E.get('tempo'):
            out += [f"*Tempo:* {E['tempo']}", '']
        for chave, rot in (('pergunta', 'Pergunta investigativa'), ('hipoteses', 'Hipóteses que costumam aparecer'), ('materiais', 'Materiais'),
                           ('seguranca', 'Segurança'), ('procedimento', 'Procedimento')):
            if E.get(chave):
                out += [f'**{rot}**', '', E[chave], '']
        if E.get('tabela'):
            cols, n = E['tabela']
            out += ['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)] + ['|' + '   |' * len(cols)] * n + ['']
        for chave, rot in (('analise', 'Análise dos dados'), ('esperado', 'O que se espera encontrar'), ('retomada', 'Retomada dos conceitos'),
                           ('sem_laboratorio', 'Sem laboratório')):
            if E.get(chave):
                out += [f'**{rot}**', '', E[chave], '']
    for campo, rot in (('DEMONSTRACAO', 'Demonstração com material simples'), ('PLANO_B', 'Sem projetor (plano B)'), ('SAIDA', 'Pergunta de saída')):
        if getattr(F, campo, None):
            out += [f'## {rot}', '', getattr(F, campo), '']
    out += ['---', cab, '', f'# Lista de exercícios · {F.TEMA}', '']
    for i, (enun, alts, resp, res) in enumerate(F.Q, 1):
        out += [f'**{i}.** {enun}', '']
        out += ([f'{L[k]}) {a}  ' for k, a in enumerate(alts)] + [''] if alts else ['_Espaço para a resolução._', ''])
    out += ['---', '', f'# Gabarito e resolução · {F.TEMA}', '']
    for i, (enun, alts, resp, res) in enumerate(F.Q, 1):
        out += [f'**{i}.** ' + (f'**{resp}.** ' if resp else '') + res, '']
    if getattr(F, 'FICHA', None):
        out += ['---', '', f'# {F.FICHA_TITULO} · {F.TEMA}', F.FICHA]
    if getattr(F, 'FICHA_GABARITO', None):
        out += ['', f'## {F.FICHA_TITULO}: respostas esperadas', F.FICHA_GABARITO]
    return '\n'.join(out)

async def pdfs(trabalhos):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for html, destino in trabalhos:
            with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8') as t:
                t.write(html); tmp = t.name
            pg = await b.new_page(); await pg.goto(pathlib.Path(tmp).as_uri())
            await pg.wait_for_function('document.body.dataset.ok'); await pg.wait_for_timeout(300)
            erros = await pg.evaluate("document.querySelectorAll('.katex-error').length")
            await pg.pdf(path=str(destino), format='A4', print_background=True, prefer_css_page_size=True)
            print(('ERRO NO LATEX ' if erros else 'ok ') + str(destino.relative_to(RAIZ)))
        await b.close()

def main():
    if len(sys.argv) != 2: print(__doc__); sys.exit(1)
    F = carregar(sys.argv[1])
    pasta = RAIZ / 'atividades' / F.SERIE; pasta.mkdir(parents=True, exist_ok=True)
    trabalhos = [(pagina(html_lista(F)), pasta / f'{F.SLUG}-lista.pdf'),
                 (pagina(html_gabarito(F)), pasta / f'{F.SLUG}-gabarito.pdf'),
                 (pagina(html_guia(F)), pasta / f'{F.SLUG}-guia.pdf')]
    if getattr(F, 'FICHA', None):
        trabalhos.append((pagina(html_ficha(F)), pasta / f'{F.SLUG}-ficha-grupos.pdf'))
    asyncio.run(pdfs(trabalhos))
    md = RAIZ / 'materiais' / 'fontes' / f'{F.SLUG}.md'
    md.write_text(markdown_professor(F), encoding='utf-8'); print('ok', md.relative_to(RAIZ))
    print('\nLembre de listar os PDFs no tópico, em assets/data/conteudos.js (campo materiais).')

if __name__ == '__main__':
    main()
