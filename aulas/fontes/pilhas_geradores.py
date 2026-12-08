from montar_aula import *
from figuras_3serie import FIG as FIGS

SLUG = "pilhas-baterias-geradores"
SERIE = "3-serie"
TITULO = "Pilhas, baterias e geradores elétricos"
DURACAO_MIN = 50
COBERTURA = """1 período (cerca de 50 min). Geradores (pilha química, usinas, painel solar), força eletromotriz ε, resistência interna r,
equação do gerador U = ε − r·i, corrente de curto ε/r, rendimento U/ε, associação de pilhas em série, capacidade (mAh e Wh),
recarregáveis e descarte. EM13CNT107, EM13CNT103FIS/ES (3ª série · 2º tri). Pré-requisitos: Lei de Ohm e circuitos."""
SCRIPTS = ["gerador.js"]

SIM = r'''<div class="sim-ep" data-gerador>
   <canvas class="card cena" style="height:clamp(200px,40vh,320px)" data-gr-cena aria-label="Gerador com resistência interna ligado a uma carga, com amperímetro em série e voltímetro em paralelo"></canvas>
   <div>
    <div class="ctrl"><label>Resistência da carga <output data-gr-o-r></output></label><input type="range" min="0" max="30" step="1" value="11" data-gr-r></div>
    <div class="btns"><span>Resistência interna:</span><button class="btn" data-gr-int="0.5">0,5 Ω (nova)</button><button class="btn" data-gr-int="1">1 Ω</button><button class="btn" data-gr-int="4">4 Ω (gasta)</button></div>
    <p class="pista-leitura" data-gr-leitura></p>
    <canvas class="card graf" style="height:clamp(110px,22vh,170px)" data-gr-graf aria-label="Gráfico U × i do gerador"></canvas>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 3ª série · Eletrodinâmica", "Pilhas, baterias e<br>geradores elétricos", "O que a pilha guarda?",
      "EM13CNT107 · EM13CNT103FIS/ES"),

 previsao("Quando uma pilha \"descarrega\", o que ela perdeu?",
          ["Seus elétrons.", "Energia química: os reagentes se transformaram.", "Sua carga elétrica total.", "Seu peso."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['pilhas'] + '</span>'),

 conceito("Geradores elétricos",
          "Um gerador transforma outra forma de energia em <mark>energia elétrica</mark>, mantendo uma ddp entre seus polos.",
          ["Pilha e bateria: energia química (a primeira pilha foi construída por Volta, por volta de 1800).",
           "Usinas: energia mecânica girando geradores. Painel solar: energia da luz.",
           "<strong>Força eletromotriz</strong> (ε): energia que o gerador fornece por unidade de carga, em volts."],
          rotulo="Conceito: geradores"),

 conceito("O gerador real",
          "Todo gerador tem uma <mark>resistência interna</mark> \\(r\\): parte da energia vira calor dentro dele.",
          ["A tensão nos terminais cai quando a corrente aumenta.",
           "Sem corrente (circuito aberto): \\(U = \\varepsilon\\).",
           "Curto-circuito (\\(R = 0\\)): corrente máxima \\(i_{cc} = \\varepsilon/r\\) e \\(U = 0\\).",
           "Rendimento: \\(\\eta = U/\\varepsilon\\)."],
          formula=("Equação do gerador", r"\(U = \varepsilon - r\cdot i\)", [(r"\(\varepsilon\)", "fem (V)"), (r"\(r\)", "resistência interna (Ω)")]),
          rotulo="Conceito: equação do gerador"),

 livre("Simulação", "Gerador e carga", SIM, rotulo="Simulação: gerador real"),

 exemplo("Bateria e lâmpada",
         r"<p>Uma bateria tem \(\varepsilon = 12\) V e \(r = 0{,}5\ \Omega\). Ela alimenta um resistor de 5,5 Ω. Calcule i, U e o rendimento.</p>",
         [("Corrente:", r"\(i = \dfrac{\varepsilon}{R + r} = \dfrac{12}{6{,}0} = 2{,}0\) A"),
          ("Tensão útil:", r"\(U = 12 - 0{,}5\cdot2{,}0 = 11\) V"),
          ("Rendimento:", r"\(\eta = 11/12 \approx 0{,}92 = 92\%\)"),
          ("Leitura:", r"1 V \"se perde\" dentro da bateria, virando calor.")],
         rotulo="Exemplo resolvido: equação do gerador"),

 conceito("Baterias no dia a dia",
          "Uma <strong>bateria</strong> é um conjunto de células (pilhas) associadas.",
          ["Pilhas em <strong>série</strong> somam as fem: duas de 1,5 V no controle remoto dão 3 V.",
           "Capacidade em mAh: carga que a bateria entrega. Bateria de celular de 3,7 V e 4 000 mAh guarda cerca de 15 Wh.",
           "Recarregáveis: a reação química pode ser revertida com energia do carregador.",
           "Pilhas e baterias têm metais que contaminam solo e água: devem ir para pontos de coleta."],
          rotulo="Conceito: baterias"),

 mitos([("A pilha guarda elétrons e os gasta.",
         "Os elétrons circulam pelo circuito e voltam. A pilha guarda <strong>energia química</strong>, que se esgota."),
        ("Uma pilha sempre fornece a mesma tensão.",
         "A tensão útil cai com a corrente (resistência interna) e com o desgaste.")]),

 pergunta("Três pilhas", "Três pilhas de 1,5 V são ligadas em série, com o + de uma no − da seguinte. A fem total é:",
          ["1,5 V", "3,0 V", "4,5 V", "0,5 V"], 2,
          "Em série, as fem se somam: 3 × 1,5 = 4,5 V."),

 livre("Voltando à aposta", "A pilha perde energia, não elétrons",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Dentro da pilha, uma reação química empurra os elétrons pelo circuito. Os elétrons voltam pelo outro polo; o que se esgota são os reagentes, isto é, a energia química.</p>
    <p class="frag">Uma pilha gasta também tem resistência interna maior: a tensão cai quando o aparelho pede corrente.</p>
   </div><div style="max-width:240px">''' + FIGS['pilhas'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Gerador", "Transforma outra energia em elétrica; fem ε."),
          ("Real", "U = ε − r·i; curto: i = ε/r."),
          ("Rendimento", "η = U/ε."),
          ("Baterias", "Células em série somam fem; capacidade em mAh; descarte correto.")]),
]
