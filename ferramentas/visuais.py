"""
visuais.py — encaixa figuras de apoio (SVG) nos slides de uma aula pelo aria-label.

As figuras ficam em aulas/fontes/visuais_1.py, visuais_2.py e visuais_3.py, num dicionário
VIS = {slug: {aria-label do slide: svg ou (svg, modo)}}.
Modos: '' (padrão; em exemplo resolvido vai dentro do cartão do enunciado) · 'p' (idem) · 'm' (pequena, acima do cartão de fórmula) · 'faixa' (faixa baixa no fim do slide).
Onde a figura entra (modo padrão):
  1. coluna da direita vazia → ocupa a coluna;
  2. slide com cartão de fórmula → fim da coluna de texto;
  3. slide sem colunas → o texto vira a coluna da esquerda e a figura fica à direita;
  4. senão → não põe (avisa); use o modo 'faixa' se quiser uma faixa baixa no fim do slide.
Toda figura vai num <div class="vis ...">, então pode ser trocada sem duplicar.

- montar_aula.py aplica sozinho ao montar uma aula a partir da fonte.
- Para as aulas escritas à mão:  python3 ferramentas/visuais.py [slug ...]   (sem slug: todas)
"""
import re, sys, pathlib, importlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'ferramentas')); sys.path.insert(0, str(RAIZ / 'aulas' / 'fontes'))

def carregar():
    vis = {}
    for n in (1, 2, 3):
        try:
            m = importlib.import_module(f'visuais_{n}'); importlib.reload(m); vis.update(m.VIS)
        except ModuleNotFoundError:
            pass
    return vis

LIMPA = re.compile(r'<div class="vis[^"]*">.*?</svg></div>\n?', re.S)

def _um(sl, svg, modo):
    caixa = lambda c: f'<div class="vis{c}">{svg}</div>'
    if modo == 'faixa':
        k = sl.rindex('</div>\n</section>') if '</div>\n</section>' in sl else sl.rindex('</div></section>')
        return sl[:k] + caixa(' faixa') + '\n ' + sl[k:]
    if (modo == 'p' or not modo) and '<div class="problem card">' in sl:
        i = sl.index('<div class="problem card">') + len('<div class="problem card">')
        j = sl.index('</div>', i)
        return sl[:j] + caixa(' fig-prob') + sl[j:]
    if modo == 'm' and '<div class="formula-card' in sl:
        return sl.replace('<div class="formula-card', caixa(' fig-mini') + '\n    <div class="formula-card', 1)
    m = re.search(r'<div>\s*</div>(\s*</div>\s*</div>\s*</section>)', sl)
    if m:
        return sl[:m.start()] + '<div>\n    ' + caixa('') + '\n   </div>' + sl[m.start(1):]
    if '<div class="formula-card' in sl and '<div class="cols' in sl:
        i = sl.index('<div class="cols'); i = sl.index('<div>', i) + 5
        # fim da primeira coluna: acha o </div> que fecha o <div> aberto em i
        prof, j = 1, i
        for t in re.finditer(r'<div\b|</div>', sl[i:]):
            prof += 1 if t.group().startswith('<div') else -1
            if prof == 0: j = i + t.start(); break
        return sl[:j] + caixa(' fig-esq') + '\n   ' + sl[j:]
    if '<div class="cols' not in sl and '</h2>' in sl and 'class="myth' not in sl:
        a = sl.index('</h2>') + 5
        k = sl.rindex('</div>\n</section>') if '</div>\n</section>' in sl else sl.rindex('</div></section>')
        return sl[:a] + '\n  <div class="cols"><div>' + sl[a:k] + '</div>\n  <div>' + caixa('') + '</div></div>\n ' + sl[k:]
    print('  aviso: slide sem espaço livre para figura (use o modo "faixa" se quiser mesmo assim)')
    return sl

def aplicar_slides(slides, mapa):
    out, usados = [], set()
    for sl in slides:
        if 'class="slide pausa' in sl:
            out.append(sl); continue
        for rot, v in mapa.items():
            if f'aria-label="{rot}"' in sl:
                svg, modo = (v if isinstance(v, tuple) else (v, ''))
                sl = _um(LIMPA.sub('', sl), svg, modo); usados.add(rot)
        out.append(sl)
    falta = set(mapa) - usados
    if falta: print('  aviso: slides não achados:', sorted(falta))
    return out

def aplicar_html(html, mapa):
    partes = re.split(r'(<section\b.*?</section>)', html, flags=re.S)
    idx = [i for i, p in enumerate(partes) if p.startswith('<section')]
    novos = aplicar_slides([partes[i] for i in idx], mapa)
    for i, n in zip(idx, novos): partes[i] = n
    return ''.join(partes)

if __name__ == '__main__':
    vis = carregar()
    alvo = sys.argv[1:] or list(vis)
    for slug in alvo:
        arqs = list((RAIZ / 'aulas').glob(f'*-serie/{slug}.html'))
        if not arqs or slug not in vis: print('sem aula ou sem figuras:', slug); continue
        f = arqs[0]; h = f.read_text(encoding='utf-8')
        if 'Gerado por ferramentas/montar_aula.py' in h:
            print('gerada por fonte (use montar_aula.py):', slug); continue
        f.write_text(aplicar_html(h, vis[slug]), encoding='utf-8'); print('ok', slug, len(vis[slug]), 'figuras')
