from montar_aula import *

SLUG = "matriz-energetica"
SERIE = "1-serie"
TITULO = "Matriz energética e usinas"
PERIODOS = 2
DURACAO_MIN = 90
PARTES = ["Usinas e transformações", "Matriz, impactos e debate"]
COBERTURA = """Sequência de 2 períodos com pausa: a mesma pergunta ("de onde vem a energia?") em dois blocos.
Bloco 1: transformações de energia nas usinas (hidrelétrica, termelétrica, nuclear, eólica, solar), gerador,
renováveis × não renováveis, potência de uma hidrelétrica. Bloco 2: matriz energética × matriz elétrica,
dados oficiais do Brasil (EPE, BEN 2026, ano-base 2025) e do mundo (IEA 2023, via EPE), impactos ambientais,
sociais e econômicos, desenvolvimento sustentável; debate em grupo com ficha.
EM13CNT103FIS/ES, EM13CNT107, EM13CNT309FIS/ES, EM13CNT203 (1ª série · Integral · 2º tri).
Funcionamento do gerador (indução) fica para a 3ª série."""
SCRIPTS = ["cadeia-energia.js"]

def barras(titulo, itens, maximo):
    linhas = ''.join(f'<div class="linha"><span>{n}</span><div><div class="barra" style="width:{v/maximo*100:.1f}%;--cor:{c}"></div></div><span class="val">{str(v).replace(".", ",")}%</span></div>' for n, v, c in itens)
    return f'<div class="barras"><h3>{titulo}</h3>{linhas}</div>'

REN, NREN = '#7ccf6a', '#ffb3a8'
ELETRICA = barras("Matriz elétrica · Brasil 2025", [
    ("Hidráulica*", 52.1, REN), ("Eólica", 14.9, REN), ("Solar", 11.4, REN), ("Biomassa", 8.4, REN),
    ("Gás natural", 7.5, NREN), ("Carvão", 2.2, NREN), ("Nuclear", 2.0, NREN), ("Derivados de petróleo", 1.5, NREN)], 55)
ENERGETICA = barras("Matriz energética · Brasil 2025", [
    ("Petróleo e derivados", 33.7, NREN), ("Biomassa da cana", 15.8, REN), ("Hidráulica*", 10.7, REN), ("Gás natural", 10.3, NREN),
    ("Outras renováveis", 8.9, REN), ("Lenha e carvão vegetal", 8.3, REN), ("Eólica e solar", 5.7, REN), ("Carvão mineral", 4.5, NREN), ("Urânio e outras", 2.1, NREN)], 36)

TOMADA = '''<svg class="illus" viewBox="0 0 200 170" role="img" aria-label="Tomada ligada por fios a uma usina distante">
 <rect x="20" y="40" width="70" height="90" rx="10" fill="#fff" stroke="#111" stroke-width="4"/><circle cx="45" cy="80" r="7" fill="#111"/><circle cx="65" cy="80" r="7" fill="#111"/><circle cx="55" cy="104" r="6" fill="#111"/>
 <path d="M90 85 C120 85 120 40 150 40" fill="none" stroke="#111" stroke-width="4" stroke-dasharray="8 6"/>
 <text x="134" y="30" font-size="34" font-weight="800">?</text><text x="20" y="160" font-size="14" font-weight="800">de onde vem?</text></svg>'''

SIM = r'''<div class="cadeia" data-cadeia>
   <div class="btns"><button class="btn primary" data-u="hidro">Hidrelétrica</button><button class="btn" data-u="termo">Termelétrica</button><button class="btn" data-u="nuclear">Nuclear</button><button class="btn" data-u="eolica">Eólica</button><button class="btn" data-u="solar">Solar</button></div>
   <ol data-cad-passos></ol>
   <p data-cad-info></p>
   <button class="btn primary" data-cad-proximo>Próxima etapa ▶</button>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Energia", "Matriz energética<br>e usinas", "De onde vem a energia que usamos?",
      "EM13CNT103FIS/ES · EM13CNT107 · EM13CNT309FIS/ES · EM13CNT203"),

 # ---------- Bloco 1 ----------
 previsao("Na maior parte das usinas, a eletricidade que chega à tomada é produzida por:",
          ["Pilhas e baterias gigantes.", "Um gerador girado por uma turbina.", "Painéis solares.", "Raios guardados em tanques."], 1,
          texto='<span style="display:block;max-width:170px">' + TOMADA + '</span>'),

 conceito("Usina: uma cadeia de transformações",
          "Uma usina não \"cria\" energia: ela <mark>transforma</mark> uma forma de energia em energia elétrica, em etapas.",
          ["Hidrelétrica, termelétrica, nuclear e eólica fazem uma <strong>turbina girar</strong>; a turbina gira um <strong>gerador</strong>.",
           "O gerador transforma energia de rotação em elétrica (como funciona, veremos na 3ª série).",
           "A solar fotovoltaica é a exceção: o painel gera eletricidade direto da luz.",
           "Em cada etapa parte da energia é dissipada: o <strong>rendimento</strong> é menor que 100%."],
          direita='''<svg class="illus" viewBox="0 0 230 170" role="img" aria-label="Água movendo turbina ligada a gerador"><path d="M10 20h60v60H10z" fill="#9fd4ff" stroke="#111" stroke-width="4"/><path d="M70 60c30 0 40 20 50 50" fill="none" stroke="#2d5bff" stroke-width="10"/><circle cx="128" cy="118" r="22" fill="#ccc" stroke="#111" stroke-width="4"/><path d="M128 96v44M106 118h44" stroke="#111" stroke-width="4"/><path d="M150 118h22" stroke="#111" stroke-width="6"/><rect x="172" y="100" width="44" height="36" fill="#ffd23f" stroke="#111" stroke-width="4"/><path d="M194 100l-6 12h8l-6 12" fill="none" stroke="#111" stroke-width="3"/><text x="10" y="14" font-size="12" font-weight="800">represa</text><text x="100" y="160" font-size="12" font-weight="800">turbina</text><text x="168" y="158" font-size="12" font-weight="800">gerador</text></svg>'''),

 livre("Explore", "Cada usina, uma cadeia", SIM, rotulo="Explorar: cadeias de transformação nas usinas"),

 conceito("Renováveis e não renováveis",
          "<strong>Renovável</strong>: a fonte se refaz na escala do tempo humano (água das chuvas, vento, Sol, biomassa replantada). <strong>Não renovável</strong>: estoque que leva milhões de anos para se formar ou que não se refaz (petróleo, gás, carvão, urânio).",
          ["Quase todas as fontes vêm, no fundo, da energia do <strong>Sol</strong>: chuva, vento, plantas e até os combustíveis fósseis.",
           "Renovável <strong>não</strong> quer dizer sem impacto: toda usina muda o ambiente de algum jeito."]),

 mitos([("Energia renovável não tem impacto ambiental.",
         "Hidrelétricas alagam áreas e deslocam comunidades; parques eólicos e solares ocupam terra. O impacto é <strong>diferente</strong>, não zero."),
        ("Energia é o mesmo que eletricidade.",
         "Eletricidade é só uma parte. Gasolina, diesel, gás de cozinha e lenha também são energia, e entram na <strong>matriz energética</strong>.")]),

 exemplo("A potência de uma hidrelétrica",
         r"<p>Numa usina, <strong>100 m³</strong> de água (100 000 kg) descem <strong>50 m</strong> a cada segundo. Suponha rendimento de <strong>90%</strong> (\(g = 10\ \text{m/s}^2\)).</p>",
         [("Energia potencial liberada por segundo:", r"<span class='m'>\(m g h = 100\,000 \cdot 10 \cdot 50 = 5{,}0 \times 10^7\ \text{J}\)</span>"),
          ("Potência disponível:", r"\(5{,}0 \times 10^7\ \text{W} = 50\ \text{MW}\)"),
          ("Potência elétrica:", r"<span class='m'>\(0{,}90 \cdot 50 = 45\ \text{MW}\)</span>")],
         rotulo="Exemplo resolvido: potência de uma hidrelétrica"),

 pergunta("A cadeia da eólica", "Qual sequência descreve as transformações de energia numa usina eólica?",
          ["Química → térmica → elétrica.", "Cinética do vento → rotação das pás → elétrica.", "Luz → elétrica.", "Potencial gravitacional → cinética → elétrica."], 1,
          "O vento move as pás; o rotor gira o gerador. A opção D é a hidrelétrica; a C, a solar; a A, a termelétrica (com vapor e turbina no meio)."),

 sintese([("Usina", "Transforma energia em etapas; quase sempre turbina + gerador."),
          ("Fontes", "Renováveis se refazem; não renováveis se esgotam. Todas têm impactos.")], titulo="Fechando o bloco 1"),

 # ---------- Bloco 2 ----------
 pausa("Matriz, impactos e debate", "Objetivo: ler a matriz energética e a elétrica do Brasil, comparar com o mundo e avaliar impactos de cada fonte.",
       "cadeia de transformações nas usinas; renováveis × não renováveis; rendimento < 100%."),

 previsao("Somando tudo (eletricidade, combustíveis, lenha…), quanto da energia usada no Brasil vem de fontes renováveis?",
          ["Cerca de 10%.", "Cerca de metade.", "Quase 90%.", "100%."], 1),

 conceito("Matriz energética × matriz elétrica",
          "A <mark>matriz energética</mark> reúne <strong>todas</strong> as fontes de energia de um país: combustíveis para carros e caminhões, gás, lenha, eletricidade. A <mark>matriz elétrica</mark> é só a parte usada para gerar eletricidade.",
          ["No Brasil, a eletricidade é muito renovável, graças às hidrelétricas, à eólica e à solar.",
           "Mas o transporte usa muito petróleo: por isso a matriz energética é bem menos renovável."]),

 livre("Dados oficiais", "O Brasil em números",
       '<div class="cols" style="grid-template-columns:1fr 1fr;gap:1.2em"><div>' + ELETRICA + '<p class="hint" style="margin:.3em 0 0"><strong>Renováveis: 86,8%</strong></p></div><div>' + ENERGETICA +
       '<p class="hint" style="margin:.3em 0 0"><strong>Renováveis: cerca de 49%</strong> · no mundo (2023): 14,5%</p></div></div>'
       '<p class="hint" style="margin-top:.4em">Fonte: EPE, Balanço Energético Nacional 2026, Relatório Síntese (ano-base 2025); mundo: IEA, via EPE. *Hidráulica inclui a eletricidade importada (quase toda de Itaipu). Verde: renováveis.</p>',
       rotulo="Gráficos: matriz elétrica e matriz energética do Brasil"),

 conceito("Toda escolha tem custos",
          "Decidir que usina construir envolve o <mark>ambiente</mark>, as <mark>pessoas</mark> e o <mark>dinheiro</mark>:",
          ["<strong>Ambiental:</strong> emissões de gás carbônico e poluentes, alagamento, uso de água e de terra, rejeitos.",
           "<strong>Social:</strong> comunidades deslocadas, empregos, saúde, risco de acidentes.",
           "<strong>Econômico:</strong> custo de construção e do combustível, se gera o tempo todo ou só com sol e vento.",
           "Desenvolvimento sustentável também passa por <strong>economizar</strong> e usar aparelhos de maior rendimento."]),

 livre("Atividade em grupo", "Conselho de energia",
       r'''<div class="cols"><div>
    <p>Uma cidade precisa de uma nova usina. Cada grupo defende <strong>uma fonte</strong> (hidrelétrica, termelétrica a gás, nuclear, eólica ou solar).</p>
    <ol class="points"><li class="frag">Monte a cadeia de transformações da sua usina.</li><li class="frag">Liste duas vantagens e dois impactos (ambiental, social, econômico).</li><li class="frag">Diga em que situação a sua fonte é a melhor escolha.</li><li class="frag">Apresente em 1 minuto; a turma vota.</li></ol>
   </div><div class="card" style="padding:1em 1.2em"><p><strong>15 min</strong> · ficha do grupo nos materiais.</p><p>Regra: toda vantagem precisa de um argumento físico ou de um dado.</p></div></div>''',
       rotulo="Atividade em grupo"),

 livre("Voltando à aposta", "Cerca de metade",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Em 2025, cerca de 49% da matriz energética brasileira foi renovável, contra 14,5% na média mundial (2023). Na matriz elétrica, o número sobe para 86,8%.</p>
    <p class="frag">A diferença está nos <mark>transportes</mark>, que ainda dependem muito de derivados de petróleo. Etanol, biodiesel e veículos elétricos são caminhos para mudar isso.</p>
   </div><div class="card" style="padding:1em 1.2em"><p class="hint">Fonte: EPE, BEN 2026 (ano-base 2025); IEA, via EPE.</p></div></div>''',
       rotulo="Voltando à aposta do bloco 2"),

 sintese([("Usinas", "Cadeias de transformação; turbina + gerador, exceto a solar fotovoltaica."),
          ("Matrizes", "Energética: todas as fontes. Elétrica: só eletricidade. Brasil: ~49% e ~87% renováveis (2025)."),
          ("Escolhas", "Toda fonte tem impactos; avaliar ambiente, pessoas e custos, e economizar.")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"Renováveis e não renováveis": FIG["renovaveis"], "Matriz energética × matriz elétrica": FIG["matrizes"], "Toda escolha tem custos": FIG["custos"]})
