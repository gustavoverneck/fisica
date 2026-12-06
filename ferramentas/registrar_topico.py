#!/usr/bin/env python3
"""
Liga uma aula e seus materiais a um tópico da página inicial
(assets/data/conteudos.js), sem editar o arquivo à mão.

Uso:
  python3 ferramentas/registrar_topico.py "Título exato do tópico" <slug> <serie>
Exemplo:
  python3 ferramentas/registrar_topico.py "Velocidade média" velocidade-media 1-serie

Usa aulas/<serie>/<slug>.html (se existir) e os PDFs atividades/<serie>/<slug>-*.pdf
(lista, gabarito, quadro, ficha-grupos e outros). Se o tópico já tiver aula ou
materiais, eles são substituídos. Lembre de rodar ferramentas/atualizar_versao.py.
"""
import sys, re, pathlib
RAIZ = pathlib.Path(__file__).resolve().parent.parent
NOMES = {'lista': 'Lista de exercícios', 'gabarito': 'Gabarito com resolução (professor)',
         'quadro': 'Conteúdo de quadro', 'ficha-grupos': 'Ficha da atividade em grupos'}
ORDEM = ['lista', 'gabarito', 'quadro', 'ficha-grupos']

def main():
    if len(sys.argv) != 4: print(__doc__); sys.exit(1)
    titulo, slug, serie = sys.argv[1:]
    arq = RAIZ / 'assets/data/conteudos.js'; t = arq.read_text(encoding='utf-8')
    m = re.search(r'\{ titulo: "' + re.escape(titulo) + r'"(?:[^{}]|\{[^{}]*\}|\[[^\]]*\])*\}', t)
    if not m: sys.exit(f'Tópico não encontrado: "{titulo}"')
    bloco = m.group(0)
    ref = re.search(r'ref: "[^"]*"', bloco)
    partes = [f'titulo: "{titulo}"'] + ([ref.group(0)] if ref else [])
    aula = RAIZ / 'aulas' / serie / f'{slug}.html'
    if aula.exists(): partes.append(f'aula: "aulas/{serie}/{slug}.html"')
    pdfs = sorted((RAIZ / 'atividades' / serie).glob(f'{slug}-*.pdf'))
    def chave(p):
        tipo = p.stem[len(slug) + 1:]
        return (ORDEM.index(tipo) if tipo in ORDEM else 99, tipo)
    itens = []
    for p in sorted(pdfs, key=chave):
        tipo = p.stem[len(slug) + 1:]
        nome = NOMES.get(tipo, tipo.replace('-', ' ').capitalize())
        itens.append(f'{{ titulo: "{nome}", url: "atividades/{serie}/{p.name}" }}')
    if itens: partes.append('materiais: [\n       ' + ',\n       '.join(itens) + ' ]')
    novo = '{ ' + ', '.join(partes) + ' }'
    arq.write_text(t.replace(bloco, novo, 1), encoding='utf-8')
    print('atualizado:', titulo, '| aula' if aula.exists() else '| sem aula', f'| {len(itens)} materiais')

main()
