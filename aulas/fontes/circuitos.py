from montar_aula import *
from figuras_3serie import FIG as FIGS

SLUG = "circuitos-serie-paralelo"
SERIE = "3-serie"
TITULO = "Circuitos em série, paralelo e misto"
DURACAO_MIN = 52
COBERTURA = """1 período (cerca de 52 min). Associação em série (mesma corrente, tensões se somam, Req = ΣR), em paralelo (mesma tensão,
correntes se somam, 1/Req = Σ1/R), mista; lâmpada queimada em cada caso; instalação de casa em paralelo, sobrecarga em benjamins,
curto-circuito e disjuntor. EM13CNT103FIS/ES, EM13CNT107 (3ª série · 2º tri). Pré-requisitos: Lei de Ohm e Potência elétrica."""
SCRIPTS = ["circuito.js"]

SIM = r'''<div class="sim-ep" data-circuito>
   <canvas class="card cena" style="height:clamp(250px,54vh,420px);touch-action:none" data-ci-cena aria-label="Circuito com bateria e três lâmpadas em série, paralelo ou misto"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-ci-tipo="serie">Série</button><button class="btn" data-ci-tipo="paralelo">Paralelo</button><button class="btn" data-ci-tipo="misto">Misto</button></div>
    <div class="ctrl"><label>Tensão da bateria <output data-ci-o-u></output></label><input type="range" min="3" max="12" step="3" value="12" data-ci-u></div>
    <p class="pista-leitura" data-ci-leitura></p>
    <p class="hint">Lâmpadas iguais, tratadas como resistores de 10 Ω. O brilho mostra a potência.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 3ª série · Eletrodinâmica", "Circuitos em série,<br>paralelo e misto", "Por que as lâmpadas de casa não apagam juntas?",
      "EM13CNT103FIS/ES · EM13CNT107"),

 previsao("Em casa, quando uma lâmpada queima, as outras continuam acesas. Elas estão ligadas…",
          ["em série.", "em paralelo.", "sem fios.", "só ao disjuntor."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['casa_lampadas'] + '</span>'),

 conceito("Associação em série",
          "Os componentes ficam um depois do outro, num <mark>único caminho</mark>.",
          ["A <strong>mesma corrente</strong> passa por todos.",
           "A tensão da fonte se <strong>divide</strong> entre eles: \\(U = U_1 + U_2 + \\dots\\)",
           "Se um componente queima (abre), o circuito todo para."],
          formula=("Resistência equivalente em série", r"\(R_{eq} = R_1 + R_2 + \dots\)", [(r"\(R_{eq}\)", "maior que cada uma")]),
          rotulo="Conceito: série"),

 conceito("Associação em paralelo",
          "Os componentes ficam lado a lado, cada um num <mark>caminho próprio</mark> entre os mesmos dois pontos.",
          ["Todos ficam com a <strong>mesma tensão</strong>.",
           "A corrente total se <strong>divide</strong> entre os ramos: \\(i = i_1 + i_2 + \\dots\\)",
           "Se um ramo abre, os outros continuam funcionando.",
           "Dois resistores: \\(R_{eq} = \\dfrac{R_1 R_2}{R_1 + R_2}\\) (produto pela soma)."],
          formula=("Resistência equivalente em paralelo", r"\(\dfrac{1}{R_{eq}} = \dfrac{1}{R_1} + \dfrac{1}{R_2} + \dots\)", [(r"\(R_{eq}\)", "menor que a menor delas")]),
          rotulo="Conceito: paralelo"),

 livre("Simulação", "Três lâmpadas", SIM, rotulo="Simulação: circuitos"),

 exemplo("Circuito misto",
         r"<p>Um resistor de 4 Ω está em série com um par em paralelo de 6 Ω e 3 Ω. A bateria tem 12 V. Encontre as correntes.</p>",
         [("Paralelo:", r"\(R_p = \dfrac{6\cdot3}{6+3} = 2\ \Omega\)"),
          ("Total:", r"\(R_{eq} = 4 + 2 = 6\ \Omega\); \(i = 12/6 = 2{,}0\) A"),
          ("Tensões:", r"no de 4 Ω: \(4\cdot2 = 8\) V; no paralelo: \(2\cdot2 = 4\) V"),
          ("Ramos:", r"\(i_6 = 4/6 \approx 0{,}67\) A; \(i_3 = 4/3 \approx 1{,}33\) A (soma: 2,0 A).")],
         rotulo="Exemplo resolvido: circuito misto"),

 conceito("Na sua casa",
          "As tomadas e lâmpadas de uma casa estão em <mark>paralelo</mark>: cada aparelho recebe a tensão da rede e funciona sozinho.",
          ["Cada aparelho ligado acrescenta um ramo: a <strong>corrente total</strong> aumenta.",
           "Muitos aparelhos num benjamim (\"T\") podem passar do limite da tomada e dos fios: sobrecarga e aquecimento.",
           "<strong>Curto-circuito</strong>: caminho de resistência quase nula; a corrente dispara. O disjuntor desliga."],
          rotulo="Conceito: instalação de casa"),

 mitos([("Em série, a primeira lâmpada brilha mais, porque a corrente \"chega\" nela antes.",
         "A corrente é a mesma em todo o caminho: lâmpadas iguais em série brilham igual."),
        ("Ligar mais aparelhos em paralelo diminui a corrente total.",
         "Cada ramo novo é mais um caminho: a resistência equivalente cai e a corrente total <strong>aumenta</strong>.")]),

 pergunta("Três em paralelo", "Três resistores de 30 Ω são ligados em paralelo. A resistência equivalente é:",
          ["90 Ω", "30 Ω", "10 Ω", "3 Ω"], 2,
          "Iguais em paralelo: R/n = 30/3 = 10 Ω."),

 livre("Voltando à aposta", "Ligação em paralelo",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Em paralelo, cada lâmpada tem seu próprio caminho até a rede. Se uma queima, os outros caminhos continuam fechados.</p>
    <p class="frag">Pisca-piscas antigos eram em série: uma lâmpada queimada apagava o fio inteiro.</p>
   </div><div style="max-width:240px">''' + FIGS['casa_lampadas'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Série", "Mesma corrente; tensões somam; Req = ΣR."),
          ("Paralelo", "Mesma tensão; correntes somam; 1/Req = Σ1/R."),
          ("Misto", "Resolva por partes: primeiro o paralelo."),
          ("Casa", "Paralelo; cuidado com sobrecarga e curto.")]),
]
