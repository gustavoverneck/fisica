#!/usr/bin/env python3
"""
Testa aulas do site em tamanho de projetor (1280x720) e de celular (390x844).

Uso:
  python3 ferramentas/testar_aula.py aulas/1-serie/notacao-cientifica.html [outras.html ...]
  python3 ferramentas/testar_aula.py --todas
Opções:
  --fotos PASTA   salva uma captura de cada slide (padrão: não salva)

Verifica: erros de JavaScript, fórmulas LaTeX com erro, slides que
não cabem na tela do projetor e pedidos à internet (tudo deve ser local).
Requer: pip install playwright && python3 -m playwright install chromium
"""
import asyncio, sys, pathlib
from playwright.async_api import async_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
TELAS = [({'width': 1280, 'height': 720}, 'projetor'), ({'width': 390, 'height': 844}, 'celular')]

async def testar(pw, arq, fotos):
    falhas = []
    b = await pw.chromium.launch()
    for vp, nome in TELAS:
        pg = await b.new_page(viewport=vp)
        erros, externos = [], []
        pg.on('pageerror', lambda e: erros.append(str(e)))
        pg.on('console', lambda m: erros.append(m.text) if m.type == 'error' else None)
        await pg.context.route('**/*', lambda r: (externos.append(r.request.url), r.abort())[1]
                               if r.request.url.startswith('http') else r.continue_())
        await pg.goto(arq.resolve().as_uri()); await pg.wait_for_timeout(700)
        n = await pg.evaluate("document.querySelectorAll('.slide').length")
        for k in range(n):
            await pg.evaluate(f'deck.show({k},true)'); await pg.wait_for_timeout(250)
            if fotos:
                pasta = pathlib.Path(fotos); pasta.mkdir(parents=True, exist_ok=True)
                await pg.screenshot(path=str(pasta / f'{arq.stem}-{nome}-{k+1:02d}.png'))
        tex = await pg.evaluate("document.querySelectorAll('.katex-error').length")
        sobra = await pg.evaluate("[...document.querySelectorAll('.slide')].map((s,i)=>[i+1,s.scrollHeight>s.clientHeight+2]).filter(x=>x[1]).map(x=>x[0])")
        print(f'{arq.name} [{nome}] slides={n} erros_js={len(erros)} erros_latex={tex} '
              f'pedidos_internet={len(externos)} slides_que_rolam={sobra}')
        for e in erros: print('   JS:', e)
        for u in externos: print('   INTERNET:', u)
        if erros or tex or externos: falhas.append(nome)
        if nome == 'projetor' and sobra: falhas.append('projetor: slides ' + str(sobra) + ' não cabem')
    await b.close()
    return falhas

async def main():
    args = sys.argv[1:]
    fotos = None
    if '--fotos' in args:
        i = args.index('--fotos'); fotos = args[i + 1]; del args[i:i + 2]
    if '--todas' in args:
        arqs = sorted((RAIZ / 'aulas').rglob('*.html'))
    else:
        arqs = [pathlib.Path(a) if pathlib.Path(a).is_absolute() else RAIZ / a for a in args]
    if not arqs:
        print(__doc__); sys.exit(1)
    async with async_playwright() as pw:
        ruins = {a.name: f for a in arqs if (f := await testar(pw, a, fotos))}
    print('\nRESULTADO:', 'tudo certo' if not ruins else ruins)
    sys.exit(1 if ruins else 0)

asyncio.run(main())
