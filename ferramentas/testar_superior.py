#!/usr/bin/env python3
"""
Teste das páginas do ensino superior (página central, derivações e livro).

Confere, no computador (1280 px) e no celular (390 px):
  - fórmulas sem erro do KaTeX;
  - nenhuma rolagem horizontal da página, e nenhuma fórmula mais larga que o celular;
  - links internos apontando para arquivos que existem;
  - nenhum pedido para fora do site (tudo local).

Uso:
  python3 ferramentas/testar_superior.py                 testa tudo
  python3 ferramentas/testar_superior.py --fotos /tmp/s  e salva capturas
"""
import pathlib, sys
from urllib.parse import urlparse, unquote
from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
TELAS = {'computador': (1280, 800), 'celular': (390, 844)}


def main():
    fotos = None
    if '--fotos' in sys.argv:
        fotos = pathlib.Path(sys.argv[sys.argv.index('--fotos') + 1]); fotos.mkdir(parents=True, exist_ok=True)
    paginas = [RAIZ / 'index.html', RAIZ / 'superior/index.html', RAIZ / 'superior/livro.html'] + sorted(
        p for p in (RAIZ / 'superior').rglob('*.html') if p.parent != RAIZ / 'superior')
    problemas = {}
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for nome, (w, h) in TELAS.items():
            for arq in paginas:
                pg = b.new_page(viewport={'width': w, 'height': h})
                externos, erros = [], []
                pg.on('request', lambda r: externos.append(r.url) if not r.url.startswith(('file:', 'data:', 'blob:')) else None)
                pg.on('pageerror', lambda e: erros.append(str(e)))
                pg.goto(arq.as_uri()); pg.wait_for_timeout(700)
                rel = str(arq.relative_to(RAIZ)); p = problemas.setdefault(rel, set())
                if erros: p.add('erro de JavaScript: ' + erros[0][:120])
                if externos: p.add('pedido externo: ' + externos[0])
                n = pg.evaluate("document.querySelectorAll('.katex-error').length")
                if n: p.add(f'{n} fórmula(s) com erro do KaTeX')
                if nome == 'celular' and arq.name != 'livro.html':
                    for d in pg.evaluate("[...document.querySelectorAll('.eq-f')].filter(e=>e.scrollWidth>e.clientWidth+2).map(e=>(e.closest('.eq')||{}).id||e.textContent.slice(0,30))"):
                        p.add('fórmula mais larga que o celular (quebre em linhas): ' + d)
                larg = pg.evaluate('document.documentElement.scrollWidth')
                if larg > w + 1: p.add(f'rolagem horizontal no {nome} ({larg} px)')
                for href in pg.eval_on_selector_all('a[href]', 'e=>e.map(a=>a.href)'):
                    u = urlparse(href)
                    if u.scheme == 'file' and not pathlib.Path(unquote(u.path)).exists():
                        p.add('link quebrado: ' + unquote(u.path).replace(str(RAIZ) + '/', ''))
                if fotos:
                    pg.screenshot(path=str(fotos / f'{rel.replace("/", "_")}-{nome}.png'), full_page=arq.name != 'livro.html')
                pg.close()
        b.close()
    ruins = {k: sorted(v) for k, v in problemas.items() if v}
    for k, v in ruins.items():
        print(k); [print('  -', x) for x in v]
    print('RESULTADO:', 'tudo certo' if not ruins else f'{len(ruins)} página(s) com problema')
    sys.exit(1 if ruins else 0)


if __name__ == '__main__':
    main()
