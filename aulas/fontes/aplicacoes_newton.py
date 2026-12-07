from montar_aula import *

SLUG = "aplicacoes-newton"
SERIE = "1-serie"
TITULO = "Aplicações: blocos, polias e Máquina de Atwood"
COBERTURA = """Aplicações das Leis de Newton (EM13CNT303FISa/ES, EM13CNT205FISb/ES): método de isolar os corpos
e desenhar as forças; blocos encostados (força de contato); fio e polia ideais (tração); bloco na mesa
puxado por bloco pendurado; Máquina de Atwood, a = (m2 − m1)g/(m1 + m2). Sem atrito, g = 10 m/s².
Pré-requisitos: Leis de Newton; Peso, normal e força elástica."""
SCRIPTS = ["atwood.js"]

ATWOOD = '''<svg class="illus" viewBox="0 0 200 200" role="img" aria-label="Máquina de Atwood com blocos de 2 kg e 3 kg">
 <path d="M100 0v30" stroke="#555" stroke-width="8"/><circle cx="100" cy="40" r="28" fill="#ccc" stroke="#111" stroke-width="4"/>
 <path d="M72 40v80M128 40v50" stroke="#111" stroke-width="3"/>
 <rect x="52" y="120" width="40" height="40" fill="#9fd4ff" stroke="#111" stroke-width="4"/><rect x="104" y="90" width="48" height="48" fill="#ffb3a8" stroke="#111" stroke-width="4"/>
 <text x="56" y="146" font-size="16" font-weight="800">2 kg</text><text x="110" y="120" font-size="16" font-weight="800">3 kg</text></svg>'''

SIM = r'''<div class="atwood" data-atwood>
   <canvas class="card" data-w-cena aria-label="Blocos ligados por um fio que passa por uma polia, com as forças"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-w-modo="atwood">Máquina de Atwood</button><button class="btn" data-w-modo="mesa">Mesa e polia</button></div>
    <div class="ctrl"><label>Massa do bloco 1 (azul) <output data-w-o-m1>2 kg</output></label><input type="range" min="1" max="8" step="1" value="2" data-w-m1></div>
    <div class="ctrl"><label>Massa do bloco 2 (vermelho) <output data-w-o-m2>3 kg</output></label><input type="range" min="1" max="8" step="1" value="3" data-w-m2></div>
    <div class="btns"><button class="btn primary" data-w-solta>▶ Soltar</button><button class="btn" data-w-reset>↺</button></div>
    <p class="pista-leitura" data-w-leitura></p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Dinâmica", "Blocos, polias e<br>Máquina de Atwood", "Juntando tudo: forças, Newton e um método.",
      "EM13CNT303FISa/ES · EM13CNT205FISb/ES"),

 previsao("Soltos na polia, o bloco de 3 kg desce com aceleração:",
          ["Igual a g (10 m/s²), como em queda livre.", "Menor que g.", "Maior que g.", "Zero: fica parado."], 1,
          texto='<span style="display:block;max-width:170px">' + ATWOOD + '</span>'),

 conceito("Um método para qualquer problema",
          "Problemas com vários corpos ficam simples se você seguir <mark>sempre os mesmos passos</mark>:",
          ["<strong>1.</strong> Separe cada corpo e desenhe <strong>todas</strong> as forças nele (peso, normal, tração, contato…).",
           r"<strong>2.</strong> Escolha o sentido do movimento como positivo e escreva \(F_R = m \cdot a\) para cada corpo.",
           "<strong>3.</strong> Corpos ligados por fio esticado têm a <strong>mesma aceleração</strong>.",
           "<strong>Fio e polia ideais</strong>: o fio puxa as duas pontas com a mesma <strong>tração</strong> \\(T\\); a polia só muda a direção."],
          direita='''<svg class="illus" viewBox="0 0 230 190" role="img" aria-label="Diagrama de forças de um bloco isolado"><rect x="75" y="70" width="80" height="60" fill="#ffd23f" stroke="#111" stroke-width="4"/><g stroke="#111" stroke-width="5"><path d="M115 100v70"/><path d="M115 100V30"/><path d="M155 100h55"/><path d="M75 100H25"/></g><path d="M115 182l-8-14h16zM115 18l-8 14h16zM222 100l-14-8v16zM13 100l14-8v16z"/><g font-size="17" font-weight="800"><text x="122" y="168">P</text><text x="122" y="30">N</text><text x="186" y="90">T</text><text x="14" y="90">F</text></g><text x="40" y="60" font-size="13" font-weight="700">corpo isolado</text></svg>'''),

 exemplo("Dois blocos encostados",
         r"<p>Num piso sem atrito, você empurra com <strong>20 N</strong> o bloco A (<strong>2 kg</strong>), que empurra o bloco B (<strong>3 kg</strong>). Qual a aceleração e a força que A faz em B?</p>",
         [("Os dois juntos:", r"<span class='m'>\(a = \dfrac{20}{2 + 3} = 4{,}0\ \text{m/s}^2\)</span>"),
          ("Só o bloco B:", r"a única força horizontal nele é a de A: \(F_{AB} = m_B \cdot a\)"),
          ("Força de contato:", r"<span class='m'>\(F_{AB} = 3 \cdot 4{,}0 = 12\ \text{N}\)</span>"),
          ("Conferindo em A:", r"\(20 - 12 = 8 = 2 \cdot 4{,}0\) ✓")],
         rotulo="Exemplo resolvido: blocos encostados"),

 livre("Simulação", "Polias", SIM, rotulo="Simulação: Atwood e mesa com polia"),

 conceito("Máquina de Atwood",
          "Dois blocos pendurados num fio que passa por uma polia. O mais pesado desce, o mais leve sobe, <mark>com a mesma aceleração</mark>.",
          [r"Bloco que desce: \(P_2 - T = m_2 \cdot a\).",
           r"Bloco que sobe: \(T - P_1 = m_1 \cdot a\).",
           "Somando as duas, a tração some:"],
          formula=("Aceleração na Atwood", r"\(a = \dfrac{(m_2 - m_1)\, g}{m_1 + m_2}\)", [(r"\(m_2\)", "massa maior (desce)"), (r"\(m_1\)", "massa menor (sobe)")],
                   "Massas iguais: \\(a = 0\\). Atenção: acelerando, a tração não é igual a nenhum dos pesos.")),

 exemplo("A Atwood da aposta",
         r"<p>Blocos de <strong>2 kg</strong> e <strong>3 kg</strong> (\(g = 10\ \text{m/s}^2\)). Calcule a aceleração e a tração.</p>",
         [("Aceleração:", r"<span class='m'>\(a = \dfrac{(3 - 2) \cdot 10}{2 + 3} = 2{,}0\ \text{m/s}^2\)</span>"),
          ("Tração (no bloco que sobe):", r"<span class='m'>\(T - 20 = 2 \cdot 2{,}0 \Rightarrow T = 24\ \text{N}\)</span>"),
          ("Conferindo (no que desce):", r"\(30 - 24 = 6 = 3 \cdot 2{,}0\) ✓")],
         rotulo="Exemplo resolvido: Máquina de Atwood"),

 pergunta("Bloco na mesa", r"Um bloco de 4 kg está numa mesa sem atrito, preso por um fio que passa por uma polia na borda a um bloco pendurado de 1 kg. Qual é a aceleração?",
          [r"\(10\ \text{m/s}^2\)", r"\(2{,}5\ \text{m/s}^2\)", r"\(2{,}0\ \text{m/s}^2\)", r"\(0{,}5\ \text{m/s}^2\)"], 2,
          r"Só o peso do bloco pendurado puxa o conjunto: \(a = \dfrac{1 \cdot 10}{4 + 1} = 2{,}0\ \text{m/s}^2\). A tração vale \(T = 4 \cdot 2{,}0 = 8\ \text{N}\), menor que o peso de 10 N."),

 livre("Voltando à aposta", "Menor que g",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> O bloco de 3 kg não cai livre: o fio o segura com 24 N. A resultante nele é só \(30 - 24 = 6\ \text{N}\), e \(a = 2{,}0\ \text{m/s}^2\).</p>
    <p class="frag">Por isso a máquina foi usada para estudar a queda em <mark>câmera lenta</mark>: com massas quase iguais, a aceleração fica pequena e fácil de medir.</p>
   </div><div style="max-width:200px">''' + ATWOOD + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Método", r"Isole cada corpo, desenhe as forças, aplique \(F_R = m a\) a cada um."),
          ("Fio ideal", "Mesma tração nas pontas e mesma aceleração nos corpos ligados."),
          ("Atwood", r"\(a = (m_2 - m_1) g / (m_1 + m_2)\). Massas iguais: \(a = 0\).")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"Máquina de Atwood": FIG["atwood"]})
