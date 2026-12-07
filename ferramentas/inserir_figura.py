"""
inserir_figura.py — põe uma figura SVG num slide de aula escrito à mão (HTML), pelo aria-label.

Modos:
  'esq'      fim da primeira coluna de um .cols (texto à esquerda, fórmula à direita)
  'lado'     embrulha tudo o que vem depois do <h2> numa grade de duas colunas, figura à direita
  'cartoes'  uma figura no topo de cada .card dentro de .cols (svg = lista de figuras)
Uso em Python:  from inserir_figura import inserir ; html = inserir(html, 'Rótulo', svg, 'lado')
A função não insere de novo se o slide já tiver a marca data-fig="1".
"""
import re


def _fecha_div(s, i):
    """Índice logo após o </div> que fecha o <div ...> que começa em i."""
    prof = 0
    for m in re.finditer(r'<div\b|</div>', s[i:]):
        prof += 1 if m.group() == '<div' else -1
        if prof == 0:
            return i + m.end()
    raise ValueError('div sem fechamento')


def inserir(html, rotulo, svg, modo='esq', classe=''):
    m = re.search(rf'<section class="slide[^"]*" aria-label="{re.escape(rotulo)}">', html)
    if not m:
        raise KeyError(rotulo)
    ini = m.end()
    fim = html.index('</section>', ini)
    sl = html[ini:fim]
    if 'data-fig="1"' in sl:
        return html
    if modo == 'esq':
        c = sl.index('<div class="cols"')
        a = sl.index('<div', sl.index('>', c) + 1)          # primeira coluna
        b = _fecha_div(sl, a)
        fig = f'\n    <div class="fig-esq {classe}" data-fig="1">{svg}</div>\n   '
        sl = sl[:b - 6] + fig + sl[b - 6:]
    elif modo == 'lado':
        h = sl.index('</h2>') + 5
        inner_fim = sl.rindex('</div>')                       # fecha .inner
        corpo = sl[h:inner_fim]
        sl = (sl[:h] + f'\n  <div class="cols fig-lado{" larga" if "larga" in classe else ""}" data-fig="1"><div>{corpo}</div>\n   <div class="fig-dir {classe}">{svg}</div>\n  </div>\n ' + sl[inner_fim:])
    elif modo == 'cartoes':
        partes = list(svg)
        pos = 0
        for fig in partes:
            k = sl.index('class="card', pos)
            k = sl.index('>', k) + 1
            sl = sl[:k] + f'<div class="fig-card" data-fig="1">{fig}</div>' + sl[k:]
            pos = k + 10
    return html[:ini] + sl + html[fim:]
