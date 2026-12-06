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
# Estimativa de duração por tipo de slide (docs/ia/01-didatica.md, seção "Dimensionar")
DURACAO = """[...document.querySelectorAll('.slide')].reduce((m,s)=>{
  const tem=q=>s.querySelector(q);
  if(s.classList.contains('s-cover')) return m+1;
  if(/grupo/i.test(s.getAttribute('aria-label')||'')) return m+15;
  if(tem('canvas,.cc,.vf,.tl,[data-pista],[data-som],[data-doppler]')) return m+9;
  if(tem('.steps .frag')) return m+7;
  if(tem('.quiz .reveal')) return m+5;
  if(tem('.summary')) return m+2;
  return m+4;},0)"""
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
        if nome == 'projetor':
            minutos = await pg.evaluate(DURACAO)
            plano = await pg.evaluate("""(()=>{
              const d=document.querySelector('.deck');
              const total=Number(d?.dataset.duracaoMin),periodos=Number(d?.dataset.periodos);
              const links=[...document.querySelectorAll('.partes a')];
              const slides=[...document.querySelectorAll('.slide')];
              const destinos=links.map(a=>Number((a.getAttribute('href')||'').slice(1)));
              const partesValidas=destinos.length>=periodos && new Set(destinos).size===destinos.length
                && destinos.every(i=>Number.isInteger(i)&&i>=1&&i<=slides.length);
              return {total,periodos,valido:Number.isInteger(periodos)&&periodos>=2
                && total>50&&total<=50*periodos&&partesValidas
                && slides.filter(s=>s.classList.contains('pausa')).length>=periodos-1};
            })()""")
            if (minutos > 60 or n > 14) and not plano['valido']:
                aviso = '  <-- PLANEJAR: divida ou declare períodos, duração e pausas/partes na sequência longa'
                falhas.append(f'duração estimada {minutos} min sem planejamento de vários períodos')
            elif plano['valido']:
                aviso = f"  | planejada: {plano['total']} min em {plano['periodos']} períodos; professor ajusta pausas"
            elif minutos > 50 or n > 13:
                aviso = '  <-- no limite: confira se cabe ou corte um slide'
            else:
                aviso = ''
            print(f'{arq.name} duração estimada: {minutos} min em {n} slides{aviso}')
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
