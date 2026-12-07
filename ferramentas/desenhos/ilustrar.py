"""
ilustrar.py — insere figuras em aulas escritas à mão e ajusta o tamanho até caber no projetor.
Uso:  python3 ferramentas/desenhos/ilustrar.py <plano.py>
O plano define PLANO = {'<serie>/<aula>': [('rótulo do slide', svg), ...]} e pode importar figuras.
Para cada slide tenta, nesta ordem: tamanho normal, 'p', 'pp'/'p larga'; se nada couber, deixa sem figura.
Parte sempre da versão do HTML registrada no git (git show HEAD:arquivo), sem acumular inserções.
"""
import sys, re, subprocess, pathlib, importlib.util
RAIZ = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / 'ferramentas')); sys.path.insert(0, str(RAIZ / 'aulas' / 'fontes'))
from inserir_figura import inserir

def rotulos(html):
    return re.findall(r'<section class="slide[^"]*" aria-label="([^"]*)">', html)

def falhas(arq):
    out = subprocess.run([sys.executable, str(RAIZ / 'ferramentas' / 'testar_aula.py'), str(arq)], capture_output=True, text=True).stdout
    m = re.search(r'\[projetor\].*?slides_que_rolam=\[([^\]]*)\]', out)
    return [int(x) for x in m.group(1).split(',') if x.strip()] if m else []

def montar(base, itens, nivel):
    h = base
    for rot, svg in itens:
        n = nivel.get(rot, 0)
        if n >= 3:
            continue
        sl = h[h.index(f'aria-label="{rot}"'):]
        sl = sl[:sl.index('</section>')]
        modo = 'esq' if '<div class="cols"' in sl else 'lado'
        classe = ['', 'p', 'pp' if modo == 'esq' else 'p larga'][n]
        h = inserir(h, rot, svg, modo, classe)
    return h

def ilustrar(caminho, itens):
    arq = RAIZ / 'aulas' / f'{caminho}.html'
    base = subprocess.run(['git', 'show', f'HEAD:aulas/{caminho}.html'], cwd=RAIZ, capture_output=True, text=True).stdout
    rots = rotulos(base)
    nivel = {}
    for _ in range(4):
        arq.write_text(montar(base, itens, nivel))
        ruins = [rots[i - 1] for i in falhas(arq) if 0 < i <= len(rots)]
        alvo = [r for r in ruins if r in dict(itens)]
        if not alvo:
            break
        for r in alvo:
            nivel[r] = nivel.get(r, 0) + 1
    sem = [r for r, _ in itens if nivel.get(r, 0) >= 3]
    print(f'{caminho}: {len(itens) - len(sem)} figuras' + (f'; sem figura: {sem}' if sem else '') + (f'; ainda rolam: {ruins}' if ruins and not alvo else ''))

if __name__ == '__main__':
    spec = importlib.util.spec_from_file_location('plano', sys.argv[1]); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
    for caminho, itens in P.PLANO.items():
        ilustrar(caminho, itens)
