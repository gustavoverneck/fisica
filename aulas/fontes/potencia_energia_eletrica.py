from montar_aula import *
from figuras_3serie import FIG as FIGS

SLUG = "potencia-energia-eletrica"
SERIE = "3-serie"
TITULO = "Potência e energia elétrica"
DURACAO_MIN = 50
COBERTURA = """1 período (cerca de 50 min). Potência elétrica (P = U·i = R·i² = U²/R, watt), energia (E = P·Δt, kWh = 3,6 × 10⁶ J), leitura
da conta de luz, calculadora de consumo doméstico, etiqueta do Inmetro e selo Procel, economia (LED, banho), corrente e disjuntor.
Tarifa ilustrativa, sem valores oficiais. EM13CNT103FIS/ES, EM13CNT107 (3ª série · 2º tri). Pré-requisito: Resistores e Lei de Ohm."""
SCRIPTS = ["consumo.js"]

SIM = r'''<div data-consumo>
   <div data-cs-lista></div>
   <div class="cols" style="grid-template-columns:1fr 1.4fr;align-items:center;margin-top:.3em">
    <div class="ctrl"><label>Tarifa (ilustrativa): <output data-cs-o-tarifa></output></label><input type="range" min="50" max="120" step="5" value="80" data-cs-tarifa></div>
    <p class="pista-leitura" data-cs-leitura></p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 3ª série · Eletrodinâmica", "Potência e<br>energia elétrica", "Lendo a conta de luz.",
      "EM13CNT103FIS/ES · EM13CNT107"),

 previsao("Na conta de luz, o consumo vem em kWh. O kWh é unidade de…",
          ["potência.", "energia.", "corrente.", "tensão."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['conta_luz'] + '</span>'),

 conceito("Potência elétrica",
          "Potência é a energia transformada por segundo. Num aparelho elétrico:",
          ["\\(P = U\\cdot i\\): tensão vezes corrente. Unidade: watt (W) = J/s.",
           "Num resistor, usando a lei de Ohm: \\(P = R\\,i^2 = U^2/R\\).",
           "A potência vem na etiqueta: chuveiro de 5 500 W, lâmpada LED de 9 W."],
          formula=("Potência elétrica", r"\(P = U\cdot i\)", [(r"\(P\)", "watt (W)"), (r"\(U\)", "volt"), (r"\(i\)", "ampere")]),
          rotulo="Conceito: potência elétrica"),

 conceito("Energia e o kWh",
          "A energia depende da potência <strong>e</strong> do tempo de uso.",
          ["\\(E = P\\cdot\\Delta t\\). Com P em kW e Δt em horas, a energia sai em <mark>kWh</mark>.",
           "1 kWh é a energia de um aparelho de 1 000 W ligado por 1 hora: \\(3{,}6\\times10^6\\) J.",
           "A conta cobra a energia (kWh), não a potência."],
          formula=("Energia", r"\(E = P\cdot\Delta t\)", [(r"\(E\)", "J ou kWh")]),
          rotulo="Conceito: energia e kWh"),

 livre("Calculadora", "Quanto a casa consome?", SIM, rotulo="Simulação: calculadora de consumo"),

 exemplo("O banho",
         r"<p>Um chuveiro de 5 500 W é usado 15 minutos por dia, durante 30 dias. Quanta energia ele consome? Qual a corrente, em 220 V?</p>",
         [("Tempo por mês:", r"\(0{,}25\ \text{h}\times30 = 7{,}5\) h"),
          ("Energia:", r"\(E = 5{,}5\ \text{kW}\times7{,}5\ \text{h} \approx 41\) kWh"),
          ("Corrente:", r"\(i = P/U = 5\,500/220 = 25\) A"),
          ("Leitura:", r"cada minuto a menos de banho economiza cerca de 2,8 kWh por mês.")],
         rotulo="Exemplo resolvido: consumo do chuveiro"),

 conceito("Etiqueta e economia",
          "A etiqueta do Inmetro mostra a classe de eficiência e o consumo do aparelho; o selo Procel indica os mais eficientes da categoria.",
          ["Lâmpada LED gasta bem menos que a incandescente para iluminar o mesmo tanto.",
           "Banho mais curto e chuveiro na posição verão nos dias quentes.",
           "Aparelhos em modo de espera (standby) também consomem um pouco o tempo todo."],
          rotulo="Conceito: eficiência"),

 conceito("Fios, corrente e disjuntor",
          "Para a mesma potência, a corrente depende da tensão: \\(i = P/U\\).",
          ["Chuveiro de 5 500 W: 25 A em 220 V, mas cerca de 43 A em 127 V.",
           "Corrente alta pede fios mais grossos (menos resistência, menos aquecimento).",
           "O <strong>disjuntor</strong> desliga o circuito quando a corrente passa do limite, evitando superaquecimento e incêndio."],
          rotulo="Conceito: disjuntor"),

 mitos([("O kWh é unidade de potência.",
         "kWh é <strong>energia</strong>: potência (kW) vezes tempo (h)."),
        ("O aparelho de maior potência é sempre o que mais gasta.",
         "Depende do tempo de uso: a geladeira, de potência média baixa, fica ligada o dia todo.")]),

 pergunta("Lâmpada LED", "Uma lâmpada LED de 10 W fica acesa 5 h por dia, durante 30 dias. Quanto ela consome?",
          ["50 kWh", "15 kWh", "1,5 kWh", "0,15 kWh"], 2,
          "E = 0,010 kW × 5 h × 30 = 1,5 kWh."),

 livre("Voltando à aposta", "kWh é energia",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> O kWh mede energia: um aparelho de 1 kW funcionando por 1 hora. A distribuidora cobra pela energia entregue.</p>
    <p class="frag">Procure na sua conta o consumo em kWh e a tarifa: com eles você calcula quanto custa cada banho.</p>
   </div><div style="max-width:240px">''' + FIGS['conta_luz'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Potência", "P = U·i = Ri² = U²/R (watt)."),
          ("Energia", "E = P·Δt; 1 kWh = 3,6 × 10⁶ J."),
          ("Conta", "Cobra kWh: potência e tempo importam."),
          ("Segurança", "i = P/U; fios adequados e disjuntor.")]),
]
