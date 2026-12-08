#!/usr/bin/env python3
"""
Monta uma aula completa (HTML) a partir de uma descrição curta em Python.

Uso:
  python3 ferramentas/montar_aula.py aulas/fontes/queda_livre.py

A descrição define:
  SLUG, SERIE, TITULO (vai no <title> e na barra), COBERTURA (comentário no topo),
  SCRIPTS (simulações de assets/js/sims/ que a aula usa) e SLIDES (lista),
  e, para sequências de vários períodos num só HTML: PERIODOS, DURACAO_MIN e
  PARTES (títulos dos blocos). Separe os blocos com pausa(...): o montador
  põe na capa a duração e o índice de partes, e marca o .deck com
  data-duracao-min e data-periodos (veja docs/ia/01-didatica.md).
  montada com as funções abaixo (capa, previsao, conceito, mitos, exemplo,
  pergunta, sintese, livre). Cada função devolve o HTML de um slide.
Fórmulas em LaTeX: \\( ... \\) e \\[ ... \\]. Use strings r"..." para não dobrar as barras.

Também é possível escrever o HTML à mão (veja aulas/modelo-de-aula.html):
o montador só evita repetir o esqueleto e garante o padrão.
"""
import sys, re, pathlib, importlib.util

RAIZ = pathlib.Path(__file__).resolve().parent.parent
IMG = '../../assets/img/ilustracoes/'

def _opts(opcoes, correta):
    return '\n'.join(f'    <button class="opt"{" data-correct" if i == correta else ""}><b>{"ABCDE"[i]}</b> {o}</button>'
                     for i, o in enumerate(opcoes))

def capa(kicker, titulo, lead, habilidades, estilo_h1=''):
    st = f' style="{estilo_h1}"' if estilo_h1 else ''
    return f'''<section class="slide s-cover" aria-label="Capa">
 <div class="inner">
  <p class="kicker">{kicker}</p>
  <h1{st}>{titulo}</h1>
  <p class="lead">{lead}</p><!--PARTES-->
  <p class="meta">Prof. Gustavo · EEEFM Jesus Cristo Rei</p>
  <p class="skills">Habilidades: {habilidades}</p>
 </div>
</section>'''

def previsao(titulo, opcoes, correta, texto='', icone='', nota='Anote sua aposta. A resposta vem mais adiante.', kicker='Faça sua aposta'):
    ic = f'\n  <img class="icon-hero" src="{IMG}{icone}.svg" alt="">' if icone else ''
    tx = f'\n  <p>{texto}</p>' if texto else ''
    return f'''<section class="slide" aria-label="Previsão">
 <div class="inner">
  <p class="kicker">{kicker}</p>{ic}
  <h2>{titulo}</h2>{tx}
  <div class="quiz">
   <div class="opts" role="group" aria-label="Alternativas">
{_opts(opcoes, correta)}
   </div>
  </div>
  <p class="predict-note">{nota}</p>
 </div>
</section>'''

def conceito(titulo, texto, pontos=(), formula=None, direita='', kicker='Conceito', rotulo=None, colunas='', figura=''):
    """formula = (rótulo, latex, [(símbolo, descrição)], nota) ; direita = HTML livre da coluna direita;
    figura = SVG pequeno mostrado acima do cartão da fórmula (classe fig-mini)."""
    pts = ''.join(f'\n     <li class="frag">{p}</li>' for p in pontos)
    ul = f'\n    <ul class="points">{pts}\n    </ul>' if pontos else ''
    if formula:
        rot, tex, leg, nota = (list(formula) + [None, None])[:4]
        lg = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in (leg or []))
        dl = f'\n     <dl class="legend">{lg}</dl>' if lg else ''
        nt = f'\n     <p class="note frag">{nota}</p>' if nota else ''
        fig = f'<div class="fig-mini">{figura}</div>\n    ' if figura else ''
        direita = fig + f'''<div class="formula-card card">
     <p class="label">{rot}</p>
     <div class="formula">{tex}</div>{dl}{nt}
    </div>'''
    cs = f' style="grid-template-columns:{colunas}"' if colunas else ''
    return f'''<section class="slide" aria-label="{rotulo or titulo}">
 <div class="inner">
  <p class="kicker">{kicker}</p>
  <h2>{titulo}</h2>
  <div class="cols"{cs}>
   <div>
    <p>{texto}</p>{ul}
   </div>
   <div>
    {direita}
   </div>
  </div>
 </div>
</section>'''

def mitos(pares, titulo='Muita gente pensa que…'):
    blocos = []
    for k, (errado, certo) in enumerate(pares):
        f1 = ' frag' if k else ''
        blocos.append(f'''  <div class="myth pair">
   <div class="card wrong{f1}"><span class="tagline">Muita gente pensa</span><p>{errado}</p></div>
   <div class="card right frag"><span class="tagline">Na verdade</span><p>{certo}</p></div>
  </div>''')
    return f'''<section class="slide" aria-label="Erros comuns">
 <div class="inner">
  <p class="kicker">Cuidado</p>
  <h2>{titulo}</h2>
{chr(10).join(blocos)}
 </div>
</section>'''

def exemplo(titulo, problema, passos, kicker='Exemplo resolvido', dica='Avance para revelar cada passo.', colunas='', rotulo=None):
    """passos = lista de (rótulo em negrito, texto/latex). O último fica destacado."""
    li = []
    for k, (r, t) in enumerate(passos):
        fim = ' final' if k == len(passos) - 1 else ''
        li.append(f'    <li class="frag card{fim}"><div><strong>{r}</strong> {t}</div></li>')
    dc = f'\n    <p class="hint">{dica}</p>' if dica else ''
    cs = f' style="grid-template-columns:{colunas}"' if colunas else ''
    return f'''<section class="slide" aria-label="{rotulo or titulo}">
 <div class="inner">
  <p class="kicker">{kicker}</p>
  <h2>{titulo}</h2>
  <div class="cols"{cs}>
   <div class="problem card">
    {problema}{dc}
   </div>
   <ol class="steps">
{chr(10).join(li)}
   </ol>
  </div>
 </div>
</section>'''

def pergunta(titulo, texto, opcoes, correta, resposta, icone='', kicker='Pergunta para a turma'):
    ic = f'\n  <img class="icon-hero" src="{IMG}{icone}.svg" alt="">' if icone else ''
    tx = f'\n  <p>{texto}</p>' if texto else ''
    return f'''<section class="slide" aria-label="Pergunta para a turma">
 <div class="inner">
  <p class="kicker">{kicker}</p>{ic}
  <h2>{titulo}</h2>{tx}
  <div class="quiz">
   <div class="opts" role="group" aria-label="Alternativas">
{_opts(opcoes, correta)}
   </div>
   <button class="btn primary reveal">Revelar resposta</button>
   <div class="answer card frag"><strong>Resposta: {"ABCDE"[correta]}.</strong> {resposta}</div>
  </div>
 </div>
</section>'''

def pausa(titulo, objetivo, retome):
    """Slide de retomada entre blocos de uma sequência de vários períodos."""
    return f'''<section class="slide pausa" aria-label="{titulo}">
 <div class="inner">
  <p class="kicker">Retomada e novo objetivo</p>
  <h2>{titulo}</h2>
  <p><strong>Pausa sugerida · próximo período de 50 min.</strong></p>
  <p>{objetivo}</p>
  <div class="card esquema" style="padding:.8em 1.1em"><p><strong>Retome:</strong> {retome}</p></div>
  <p class="hint">O professor pode continuar ou interromper aqui, conforme a turma.</p>
 </div>
</section>'''

def sintese(cartoes, extra='', titulo='O que levar desta aula'):
    cs = ''.join(f'\n   <div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in cartoes)
    ex = f'\n  <p class="frag" style="margin-top:1em">{extra}</p>' if extra else ''
    return f'''<section class="slide" aria-label="Síntese">
 <div class="inner">
  <p class="kicker">Para o caderno</p>
  <h2>{titulo}</h2>
  <div class="summary">{cs}
  </div>{ex}
 </div>
</section>'''

def livre(kicker, titulo, html, rotulo=None):
    return f'''<section class="slide" aria-label="{rotulo or titulo}">
 <div class="inner">
  <p class="kicker">{kicker}</p>
  <h2>{titulo}</h2>
  {html}
 </div>
</section>'''

def versao_atual():
    for a in sorted((RAIZ / 'aulas').rglob('*.html')):
        m = re.search(r'aula\.css\?v=(\d+)', a.read_text(encoding='utf-8'))
        if m: return m.group(1)
    return '1'

def figuras(slides, mapa):
    """Põe figuras em slides já montados. mapa = {aria-label do slide: svg}.
    Se o slide tem cartão de fórmula, a figura entra acima dele (classe fig-mini);
    se a coluna da direita está vazia, a figura ocupa essa coluna."""
    saida = []
    for sl in slides:
        for rot, svg in mapa.items():
            tam = ''
            if isinstance(svg, tuple):   # (svg, 'p') = figura menor; (svg, 'm') = pequena, acima da fórmula
                svg, tam = svg[0], ' ' + svg[1]
            if f'aria-label="{rot}"' not in sl:
                continue
            if tam == ' m' and '<div class="formula-card' in sl:
                sl = sl.replace('<div class="formula-card', f'<div class="fig-mini">{svg}</div>\n    <div class="formula-card', 1)
            elif '<div class="formula-card' in sl:
                # com fórmula: a figura vai para o fim da coluna de texto (mais espaço que acima da fórmula)
                i = sl.index('<div class="cols"')
                j = sl.index('\n   </div>', i)
                sl = sl[:j] + f'\n    <div class="fig-esq{tam}">{svg}</div>' + sl[j:]
            elif '   <div>\n    \n   </div>' in sl:
                sl = sl.replace('   <div>\n    \n   </div>', f'   <div>\n    {svg}\n   </div>', 1)
        saida.append(sl)
    return saida

def montar(F):
    v = versao_atual()
    sims = ''.join(f'\n<script src="../../assets/js/sims/{s}?v={v}"></script>' for s in getattr(F, 'SCRIPTS', []))
    cobertura = getattr(F, 'COBERTURA', '').strip()
    slides = list(F.SLIDES)
    import visuais
    mapa = visuais.carregar().get(F.SLUG)
    if mapa: slides = visuais.aplicar_slides(slides, mapa)
    periodos = getattr(F, 'PERIODOS', 1)
    deck_attr = ''
    if periodos > 1:
        dur = F.DURACAO_MIN
        inicios = [1] + [i for i, sl in enumerate(slides) if 'class="slide pausa"' in sl]
        nomes = getattr(F, 'PARTES', [f'Parte {k+1}' for k in range(len(inicios))])
        links = ''.join(f'<a class="btn" href="#{i+1}" onclick="deck.show({i});return false">{n}</a>' for i, n in zip(inicios, nomes))
        bloco = f'\n  <p><strong>{dur} min estimados · {periodos} períodos</strong> · O professor ajusta as pausas.</p>\n  <div class="partes">{links}</div>'
        slides[0] = slides[0].replace('<!--PARTES-->', bloco)
        deck_attr = f' data-duracao-min="{dur}" data-periodos="{periodos}"'
    slides = [sl.replace('<!--PARTES-->', '') for sl in slides]
    serie_txt = {'1-serie': '1ª série', '2-serie': '2ª série', '3-serie': '3ª série'}[F.SERIE]
    html = f'''<!DOCTYPE html>
<html lang="pt-BR">
<!--
  Gerado por ferramentas/montar_aula.py a partir de aulas/fontes/{F.SLUG.replace('-', '_')}.py
  (edite a fonte e monte de novo).
  Cobertura: {cobertura}
-->
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{F.TITULO} · Física {serie_txt}</title>
<link rel="stylesheet" href="../../assets/fonts/fonts.css">
<link rel="stylesheet" href="../../assets/vendor/katex/katex.min.css">
<link rel="stylesheet" href="../../assets/css/aula.css?v={v}">
</head>
<body>
<div class="progress" aria-hidden="true"><span></span></div>

<main class="deck"{deck_attr}>

{(chr(10) + chr(10)).join(slides)}

</main>

<nav class="ui" aria-label="Navegação">
 <span class="tag">Física · {serie_txt} · {F.TITULO}</span>
 <a class="btn" href="../../index.html" aria-label="Página inicial" title="Página inicial">⌂</a>
 <button class="btn" id="b-prev" aria-label="Anterior">◀</button>
 <span class="count" id="count"></span>
 <button class="btn" id="b-next" aria-label="Próximo">▶</button>
 <button class="btn" id="b-full" aria-label="Tela cheia" title="Tela cheia (F)">⛶</button>
</nav>

<script src="../../assets/vendor/katex/katex.min.js"></script>
<script src="../../assets/vendor/katex/auto-render.min.js"></script>
<script src="../../assets/js/aula.js?v={v}"></script>{sims}
</body>
</html>
'''
    destino = RAIZ / 'aulas' / F.SERIE / f'{F.SLUG}.html'
    destino.write_text(html, encoding='utf-8')
    print('ok', destino.relative_to(RAIZ), f'({len(slides)} slides' + (f', {periodos} períodos' if periodos > 1 else '') + ')')

if __name__ == '__main__':
    if len(sys.argv) < 2: print(__doc__); sys.exit(1)
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    for arq in sys.argv[1:]:
        sys.path.insert(0, str(pathlib.Path(arq).resolve().parent))   # permite importar figuras_*.py da pasta da fonte
        spec = importlib.util.spec_from_file_location('fonte_aula', arq)
        F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
        montar(F)
