#!/usr/bin/env python3
"""
Gera os materiais impressos de um tema a partir de um arquivo-fonte em
materiais/fontes/ (veja docs/ia/05-materiais.md).

Uso:
  python3 ferramentas/gerar_materiais.py materiais/fontes/notacao_cientifica.py

Saída (em atividades/<SERIE>/):
  <SLUG>-lista.pdf          lista do aluno (sem gabarito)
  <SLUG>-gabarito.pdf       gabarito com resolução e critérios
  <SLUG>-quadro.pdf         conteúdo de quadro (uma página por bloco)
  <SLUG>-ficha-grupos.pdf   ficha de atividade em grupo (só se FICHA existir)
E em materiais/fontes/<SLUG>.md: tudo em Markdown editável (versão do professor).

O arquivo-fonte define: SLUG, SERIE, TEMA, CODIGOS, Q (questões), QUADRO,
ou QUADROS (lista de pares título/texto), e opcionalmente FICHA, FICHA_TITULO, FICHA_GABARITO (vai para o gabarito) e RODAPE.
Cada questão de Q é (enunciado, alternativas ou None, letra certa ou None, resolução).
Requer: pip install playwright markdown && python3 -m playwright install chromium
"""
import sys, re, pathlib, importlib.util, asyncio, tempfile
import markdown
from playwright.async_api import async_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
ASSETS = (RAIZ / 'assets').as_uri()
L = 'ABCDE'
ESCOLA = 'EEEFM Jesus Cristo Rei'
PROFESSOR = 'Gustavo'

def carregar(caminho):
    spec = importlib.util.spec_from_file_location('fonte', caminho)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def md2html(txt):
    """Markdown -> HTML protegendo as fórmulas $...$ (viram \\( \\) para o KaTeX)."""
    maths = []
    def guarda(m): maths.append(m.group(1)); return f'@@M{len(maths)-1}@@'
    h = markdown.markdown(re.sub(r'\$(.+?)\$', guarda, txt))
    return re.sub(r'@@M(\d+)@@', lambda m: '\\(' + maths[int(m.group(1))] + '\\)', h)

CSS = '''
@page{size:A4;margin:16mm}
body{font-family:'Archivo',Arial,sans-serif;font-size:11pt;line-height:1.4;color:#111}
.cab{border:2px solid #111;border-radius:6px;padding:8px 12px;font-size:10.5pt;line-height:1.9}
.cab b{font-size:11.5pt}
h1{font-family:'Archivo Black',Arial,sans-serif;text-transform:uppercase;font-size:15pt;margin:14px 0 2px}
h2{font-family:'Archivo Black',Arial,sans-serif;text-transform:uppercase;font-size:12pt;margin:14px 0 4px;border-bottom:2px solid #111;padding-bottom:2px}
.cod{font-size:9pt;color:#444;margin:0 0 10px}
.q{break-inside:avoid;margin:0 0 12px} .q p{margin:3px 0}
.alts{list-style:none;padding:0;margin:4px 0 0 14px} .alts li{margin:2px 0}
.alts.c3{display:grid;grid-template-columns:repeat(3,1fr);column-gap:10px}
.esp{border:1.5px dashed #999;border-radius:6px;height:170px;margin-top:6px}
.quebra{break-before:page}
.sol{break-inside:avoid;margin:0 0 10px} .sol p{margin:3px 0}
.quadro{border:3px solid #111;border-radius:10px;padding:6px 16px 10px;font-size:11.5pt}
.quadro ul{margin:3px 0 3px 18px;padding:0} .quadro p{margin:4px 0}
.ficha li{margin:3px 0} .ficha ol li{margin:8px 0 34px}
.katex{font-size:1.05em}
.rodape{font-size:8.5pt;color:#666;margin-top:10px}
'''

def pagina(corpo):
    return f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="stylesheet" href="{ASSETS}/fonts/fonts.css"><link rel="stylesheet" href="{ASSETS}/vendor/katex/katex.min.css">
<style>{CSS}</style></head><body>{corpo}
<script src="{ASSETS}/vendor/katex/katex.min.js"></script><script src="{ASSETS}/vendor/katex/auto-render.min.js"></script>
<script>renderMathInElement(document.body,{{delimiters:[{{left:'\\\\(',right:'\\\\)',display:false}}],throwOnError:false}});document.body.dataset.ok=1</script>
</body></html>'''

def cabecalho(rotulo='Aluno(a)'):
    return (f'<div class="cab"><b>{ESCOLA}</b><br>Disciplina: Física &nbsp;&nbsp; Turma: ____________ &nbsp;&nbsp; '
            f'Data: ___/___/______<br>Professor(a): {PROFESSOR} &nbsp;&nbsp; {rotulo}: __________________________________________</div>')

def html_lista(F):
    b = [cabecalho(), f'<h1>Lista de exercícios · {F.TEMA}</h1>', f'<p class="cod">Habilidades: {F.CODIGOS}</p>']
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


def html_ficha(F):
    return cabecalho('Grupo') + f'<h1>{F.FICHA_TITULO} · {F.TEMA}</h1><div class="ficha">{md2html(F.FICHA)}</div>'

def markdown_professor(F):
    cab = f"```\n{ESCOLA}\nDisciplina: Física  Turma: ________  Data: ___/___/____\nProfessor(a): {PROFESSOR}  Aluno(a): ________________________\n```"
    out = []
    for titulo, texto in blocos_quadro(F):
        out += [f'# Conteúdo de quadro · {titulo}', texto, '']
    out += ['---', cab, '', f'# Lista de exercícios · {F.TEMA}', '', f'Habilidades: {F.CODIGOS}', '']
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
                 (pagina(html_quadro(F)), pasta / f'{F.SLUG}-quadro.pdf')]
    if getattr(F, 'FICHA', None):
        trabalhos.append((pagina(html_ficha(F)), pasta / f'{F.SLUG}-ficha-grupos.pdf'))
    asyncio.run(pdfs(trabalhos))
    md = RAIZ / 'materiais' / 'fontes' / f'{F.SLUG}.md'
    md.write_text(markdown_professor(F), encoding='utf-8'); print('ok', md.relative_to(RAIZ))
    print('\nLembre de listar os PDFs no tópico, em assets/data/conteudos.js (campo materiais).')

if __name__ == '__main__':
    main()
