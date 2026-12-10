#!/usr/bin/env python3
"""
Monta as páginas do ensino superior a partir das fontes em Markdown.

  fonte:   superior/fontes/<área>/<id>.md
  página:  superior/<área>/<id>.html
  livro:   superior/livro.html (todas as derivações publicadas, na ordem do catálogo)

O catálogo (assets/data/superior.js) é a única fonte de título, resultado, nível,
pré-requisitos e ordem: a fonte .md traz só o texto da derivação. A mesma fonte
gera a página e o capítulo do livro, para que o conteúdo possa virar um livro.

Uso:
  python3 ferramentas/montar_superior.py            monta tudo (páginas + livro.html)
  python3 ferramentas/montar_superior.py --pdf      também gera superior/livro.pdf
  python3 ferramentas/montar_superior.py <id> ...   monta só essas derivações

Sintaxe extra da fonte (o resto é Markdown comum, fórmulas em $...$ e $$...$$):
  $$ ... $$ {#rotulo}        equação numerada; cite com @rotulo  ->  (n)
  :::passo Título            passo numerado da derivação (fecha com :::)
  Por quê: texto             dentro de um passo, vira a justificativa que abre e fecha
  :::nota Título             caixa de observação (fecha com :::)
  :::confere Título          caixa de conferência: unidades, casos-limite, números
  :::figura nome Título      figura (interativa) desenhada por assets/js/derivacao.js (FIGURAS[nome]);
                             o texto do bloco é a legenda
"""
import json, pathlib, re, subprocess, sys, html
import markdown

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FONTES = RAIZ / 'superior' / 'fontes'
NIVEIS = {1: 'Básico', 2: 'Intermediário', 3: 'Avançado'}


def catalogo():
    js = (RAIZ / 'assets/data/superior.js').read_text(encoding='utf-8')
    out = subprocess.run(['node', '-e', 'global.window={};eval(require("fs").readFileSync(0,"utf8"));'
                          'process.stdout.write(JSON.stringify(window.SUPERIOR))'], input=js, capture_output=True, text=True, check=True)
    areas = json.loads(out.stdout)
    itens = {}
    for a in areas:
        for c in a['capitulos']:
            for it in c['itens']:
                if it['id'] in itens:
                    sys.exit(f'id repetido no catálogo: {it["id"]}')
                itens[it['id']] = dict(it, area=a, capitulo=c)
    for i in itens.values():
        for p in i['pre']:
            if p not in itens:
                sys.exit(f'{i["id"]}: pré-requisito inexistente "{p}"')
    return areas, itens


def versao():
    m = re.findall(r'\?v=(\d+)', (RAIZ / 'index.html').read_text(encoding='utf-8'))
    return max(map(int, m)) if m else 1


# ------------------------------------------------------------------ Markdown -> HTML
def md(txt, eqs, prefixo=''):
    """Markdown com fórmulas protegidas. eqs: dict rótulo -> número (preenchido aqui)."""
    guardadas = []
    def guarda(s):
        guardadas.append(s); return f'@@F{len(guardadas)-1}@@'
    def eq_display(m):
        corpo, rot = m.group(1).strip(), m.group(2)
        if rot:
            if rot not in eqs:
                eqs[rot] = len(eqs) + 1
            n = f'{prefixo}{eqs[rot]}'
            return guarda(f'<div class="eq" id="eq-{rot}"><div class="eq-f">\\[{corpo}\\]</div><span class="eq-n">({n})</span></div>')
        return guarda(f'<div class="eq"><div class="eq-f">\\[{corpo}\\]</div></div>')
    txt = re.sub(r'\$\$(.+?)\$\$[ \t]*(?:\{#([\w-]+)\})?', eq_display, txt, flags=re.S)
    txt = re.sub(r'\$(.+?)\$', lambda m: guarda('\\(' + m.group(1) + '\\)'), txt)
    h = markdown.markdown(txt, extensions=['tables'])
    h = re.sub(r'<p>(@@F\d+@@)</p>', r'\1', h)
    for _ in range(2):
        h = re.sub(r'@@F(\d+)@@', lambda m: guardadas[int(m.group(1))], h)
    return h


def refs(h, eqs, prefixo=''):
    def troca(m):
        r = m.group(1)
        if r not in eqs:
            sys.exit(f'referência a equação inexistente: @{r}')
        return f'<a class="ref-eq" href="#eq-{r}">({prefixo}{eqs[r]})</a>'
    return re.sub(r'(?<![\w@])@([a-z][\w-]*)', troca, h)


def corpo(fonte, prefixo=''):
    """Converte a fonte inteira; devolve o HTML do corpo."""
    txt = re.sub(r'^---\n.*?\n---\n', '', fonte, flags=re.S)
    eqs, partes, passo, figs = {}, [], 0, 0
    blocos = re.split(r'^:::(passo|nota|confere|figura)[ \t]*([^\n]*)\n(.*?)^:::[ \t]*$', txt, flags=re.S | re.M)
    i = 0
    while i < len(blocos):
        partes.append(md(blocos[i], eqs, prefixo)); i += 1
        if i >= len(blocos):
            break
        tipo, titulo, conteudo = blocos[i], blocos[i + 1].strip(), blocos[i + 2]; i += 3
        if tipo == 'passo':
            passo += 1
            m = re.search(r'^Por qu[eê]:[ \t]*(.*)', conteudo, flags=re.S | re.M)
            porque = ''
            if m:
                conteudo, just = conteudo[:m.start()], m.group(1).strip()
                just = just[:1].upper() + just[1:]
                porque = f'<details class="porque"><summary>Por que este passo vale?</summary>{md(just, eqs, prefixo)}</details>'
            partes.append(f'<section class="passo"><h3><span class="passo-n">Passo {passo}</span> {html.escape(titulo)}</h3>'
                          f'{md(conteudo, eqs, prefixo)}{porque}</section>')
        elif tipo == 'figura':
            nome, _, titulo_fig = titulo.partition(' ')
            figs += 1
            partes.append(f'<figure class="fig" id="fig-{nome}" data-fig="{html.escape(nome)}"><p class="caixa-t">Figura {prefixo}{figs} · {html.escape(titulo_fig.strip())}</p>'
                          f'<div class="fig-area"></div><figcaption>{md(conteudo, eqs, prefixo)}</figcaption></figure>')
        else:
            rot = {'nota': 'Observação', 'confere': 'Conferência'}[tipo]
            partes.append(f'<aside class="caixa {tipo}"><p class="caixa-t">{html.escape(titulo or rot)}</p>{md(conteudo, eqs, prefixo)}</aside>')
    return refs(''.join(partes), eqs, prefixo)


def em_linhas(tex):
    """Resultado com várias equações separadas por \\qquad: no site, uma por linha (cabe no celular)."""
    if '\\qquad' not in tex:
        return tex
    return '\\begin{gathered}' + tex.replace('\\qquad', '\\\\') + '\\end{gathered}'


def katex_inline(s):
    return f'\\({s}\\)'


# ------------------------------------------------------------------ página
def link(it, base):
    return base + it['pagina'] if it.get('pagina') else None


def pagina(it, itens, v):
    base = '../../'
    area, cap = it['area'], it['capitulo']
    fonte = (FONTES / area['id'] / f'{it["id"]}.md').read_text(encoding='utf-8')
    pre = ''.join(
        f'<li><a href="{base}{itens[p]["pagina"]}">{html.escape(itens[p]["titulo"])}</a></li>' if itens[p].get('pagina')
        else f'<li class="breve">{html.escape(itens[p]["titulo"])} <small>em breve</small></li>' for p in it['pre'])
    usam = [x for x in itens.values() if it['id'] in x['pre']]
    usam_h = ''.join(
        f'<li><a href="{base}{x["pagina"]}">{html.escape(x["titulo"])}</a></li>' if x.get('pagina')
        else f'<li class="breve">{html.escape(x["titulo"])} <small>em breve</small></li>' for x in usam)
    em = (f'<p class="ponte-em">No ensino médio: <a href="{base}{it["em"]}">abrir a aula</a> com a versão sem cálculo.</p>'
          if it.get('em') else '')
    lista = cap['itens']; k = next(j for j, x in enumerate(lista) if x['id'] == it['id'])
    ant = next((x for x in reversed(lista[:k]) if x.get('pagina')), None)
    prox = next((x for x in lista[k + 1:] if x.get('pagina')), None)
    nav = (f'<nav class="vizinhos">'
           + (f'<a class="ant" href="{base}{ant["pagina"]}">← {html.escape(ant["titulo"])}</a>' if ant else '<span></span>')
           + (f'<a class="prox" href="{base}{prox["pagina"]}">{html.escape(prox["titulo"])} →</a>' if prox else '<span></span>')
           + '</nav>')
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(it["titulo"])} · Física · Ensino superior</title>
<link rel="stylesheet" href="{base}assets/fonts/fonts.css">
<link rel="stylesheet" href="{base}assets/vendor/katex/katex.min.css">
<link rel="stylesheet" href="{base}assets/css/superior.css?v={v}">
</head>
<body class="deriv" style="--cor:{area["cor"]};--tinta:{area.get("tinta", "#111")}">
<!-- Página gerada por ferramentas/montar_superior.py a partir de superior/fontes/{area["id"]}/{it["id"]}.md: edite a fonte, não este arquivo. -->
<header class="topo"><div class="wrap">
 <p class="trilha"><a href="{base}superior/index.html#{area["id"]}">Ensino superior</a> › <a href="{base}superior/index.html#{area["id"]}">{html.escape(area["titulo"])}</a> › {html.escape(cap["titulo"])}</p>
 <h1>{html.escape(it["titulo"])}</h1>
 <p class="meta"><span class="nivel n{it["nivel"]}">{NIVEIS[it["nivel"]]}</span></p>
</div></header>
<main class="wrap texto">
 <section class="resultado"><p class="caixa-t">Onde vamos chegar</p><div class="eq"><div class="eq-f">\\[{em_linhas(it["resultado"])}\\]</div></div>{em}</section>
 {f'<section class="pre"><p class="caixa-t">Antes, convém ler</p><ul>{pre}</ul></section>' if pre else ''}
 <article class="derivacao">
{corpo(fonte)}
 </article>
 {f'<section class="usam"><h2>Onde este resultado é usado</h2><ul>{usam_h}</ul></section>' if usam_h else ''}
 {nav}
</main>
<footer><div class="wrap"><p>Derivação escrita para o site de Física do Prof. Gustavo Verneck. Fórmulas com KaTeX; funciona sem internet.</p></div></footer>
<script src="{base}assets/vendor/katex/katex.min.js"></script>
<script src="{base}assets/vendor/katex/auto-render.min.js"></script>
<script src="{base}assets/js/derivacao.js?v={v}"></script>
</body>
</html>
'''


# ------------------------------------------------------------------ livro
def livro(areas, itens, v):
    base = '../'
    sumario, cap_html, s = [], [], 0
    for a in areas:
        pub_a = [it for c in a['capitulos'] for it in c['itens'] if it.get('pagina')]
        if not pub_a:
            continue
        sumario.append(f'<li><b>{html.escape(a["titulo"])}</b><ul>')
        cap_html.append(f'<section class="parte"><h1 class="parte-t">{html.escape(a["titulo"])}</h1><p>{html.escape(a["descricao"])}</p></section>')
        for c in a['capitulos']:
            pub = [it for it in c['itens'] if it.get('pagina')]
            if not pub:
                continue
            sumario.append(f'<li>{html.escape(c["titulo"])}<ul>')
            cap_html.append(f'<h2 class="cap-t">{html.escape(c["titulo"])}</h2>')
            for it in pub:
                s += 1
                fonte = (FONTES / a['id'] / f'{it["id"]}.md').read_text(encoding='utf-8')
                sumario.append(f'<li><a href="#d-{it["id"]}">{s}. {html.escape(it["titulo"])}</a></li>')
                cap_html.append(
                    f'<section class="secao" id="d-{it["id"]}"><h3 class="sec-t">{s}. {html.escape(it["titulo"])}</h3>'
                    f'<section class="resultado"><div class="eq"><div class="eq-f">\\[{em_linhas(it["resultado"])}\\]</div></div></section>'
                    + corpo(fonte, prefixo=f'{s}.').replace('id="eq-', f'id="eq-{it["id"]}-').replace('href="#eq-', f'href="#eq-{it["id"]}-')
                    + '</section>')
            sumario.append('</ul></li>')
        sumario.append('</ul></li>')
    return f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Física: derivações passo a passo (rascunho do livro)</title>
<link rel="stylesheet" href="{base}assets/fonts/fonts.css"><link rel="stylesheet" href="{base}assets/vendor/katex/katex.min.css">
<link rel="stylesheet" href="{base}assets/css/superior.css?v={v}"></head>
<body class="deriv livro">
<!-- Gerado por ferramentas/montar_superior.py: rascunho do livro, na ordem do catálogo. -->
<header class="topo"><div class="wrap"><p class="trilha"><a href="index.html">Ensino superior</a></p>
<h1>Física: derivações passo a passo</h1><p class="meta">Rascunho do livro · Prof. Gustavo Verneck · só as derivações já publicadas</p></div></header>
<main class="wrap texto"><nav class="sumario"><h2>Sumário</h2><ul>{''.join(sumario)}</ul></nav>{''.join(cap_html)}</main>
<script src="{base}assets/vendor/katex/katex.min.js"></script><script src="{base}assets/vendor/katex/auto-render.min.js"></script>
<script src="{base}assets/js/derivacao.js?v={v}"></script></body></html>
'''


def pdf_livro():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.goto((RAIZ / 'superior/livro.html').as_uri()); pg.wait_for_function('document.body.dataset.ok')
        pg.pdf(path=str(RAIZ / 'superior/livro.pdf'), format='A4', print_background=True,
               margin=dict(top='18mm', bottom='18mm', left='18mm', right='18mm'))
        b.close()
    print('ok superior/livro.pdf')


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    areas, itens = catalogo()
    v = versao()
    pub = [it for it in itens.values() if it.get('pagina')]
    for it in pub:
        if args and it['id'] not in args:
            continue
        f = FONTES / it['area']['id'] / f'{it["id"]}.md'
        if not f.exists():
            sys.exit(f'{it["id"]}: catálogo aponta página, mas falta a fonte {f.relative_to(RAIZ)}')
        destino = RAIZ / it['pagina']
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(pagina(it, itens, v), encoding='utf-8')
        print('ok', destino.relative_to(RAIZ))
    for f in FONTES.rglob('*.md'):
        if f.stem not in itens or not itens[f.stem].get('pagina'):
            print(f'aviso: {f.relative_to(RAIZ)} não está publicada no catálogo (falta "pagina")')
    (RAIZ / 'superior/livro.html').write_text(livro(areas, itens, v), encoding='utf-8')
    print('ok superior/livro.html')
    if '--pdf' in sys.argv:
        pdf_livro()


if __name__ == '__main__':
    main()
