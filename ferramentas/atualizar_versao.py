#!/usr/bin/env python3
"""
Aumenta em 1 o número de versão (?v=N) de todos os links para arquivos
comuns em index.html, nas aulas e nas páginas do ensino superior, deixando todos com o mesmo número.
Use sempre que mudar algo em assets/css, assets/js ou assets/data.

Uso: python3 ferramentas/atualizar_versao.py
"""
import re, pathlib
RAIZ = pathlib.Path(__file__).resolve().parent.parent
arqs = [RAIZ / 'index.html'] + sorted((RAIZ / 'aulas').rglob('*.html')) + sorted((RAIZ / 'superior').rglob('*.html'))
atual = max((int(n) for a in arqs for n in re.findall(r'\?v=(\d+)', a.read_text(encoding='utf-8'))), default=0)
nova = atual + 1
for a in arqs:
    t = a.read_text(encoding='utf-8')
    t2 = re.sub(r'(\.(?:css|js))\?v=\d+', rf'\1?v={nova}', t)
    if t2 != t:
        a.write_text(t2, encoding='utf-8'); print('atualizado', a.relative_to(RAIZ))
print(f'versão: {atual} -> {nova}')
