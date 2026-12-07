from montar_aula import *

SLUG = "energia-cinetica-potencial"
SERIE = "1-serie"
TITULO = "Energia cinética e energia potencial"
PERIODOS = 2
DURACAO_MIN = 95
PARTES = ["Energia cinética", "Energias potenciais"]
COBERTURA = """Sequência de 2 períodos com pausa (mesma ideia aprofundada: energia associada ao estado do corpo).
Bloco 1: energia cinética (Ec = m·v²/2) e teorema da energia cinética (W_total = ΔEc), com frenagem.
Bloco 2: energia potencial gravitacional (m·g·h, nível de referência) e elástica (k·x²/2, área do gráfico).
EM13CNT101/ES, EM13CNT205FISa/ES, EM13CNT301FISa/ES (1ª série · 2º tri). Conservação: próxima aula."""
SCRIPTS = ["energia-formas.js"]

CARROS = '''<svg class="illus" viewBox="0 0 240 150" role="img" aria-label="Dois carros iguais, a 40 km/h e a 80 km/h">
 <path d="M0 60H240M0 130H240" stroke="#555" stroke-width="22"/>
 <g stroke="#111" stroke-width="3"><rect x="20" y="46" width="44" height="22" rx="5" fill="#ffd23f"/><rect x="20" y="116" width="44" height="22" rx="5" fill="#ffd23f"/></g>
 <path d="M70 57h30" stroke="#ff4f3a" stroke-width="5"/><path d="M106 57l-9-6v12z" fill="#ff4f3a"/><path d="M70 127h60" stroke="#ff4f3a" stroke-width="5"/><path d="M136 127l-9-6v12z" fill="#ff4f3a"/>
 <text x="112" y="40" font-size="16" font-weight="800">40 km/h</text><text x="142" y="110" font-size="16" font-weight="800">80 km/h</text></svg>'''

MOCHILA = '''<svg class="illus" viewBox="0 0 220 170" role="img" aria-label="Mochila erguida do chão até a mesa">
 <path d="M0 160H220" stroke="#111" stroke-width="5"/><rect x="110" y="70" width="100" height="12" fill="#c9b79c" stroke="#111" stroke-width="4"/><path d="M120 82v78M200 82v78" stroke="#111" stroke-width="6"/>
 <rect x="30" y="122" width="34" height="38" rx="6" fill="#9fd4ff" stroke="#111" stroke-width="3"/><rect x="140" y="32" width="34" height="38" rx="6" fill="#9fd4ff" stroke="#111" stroke-width="3" opacity=".9"/>
 <path d="M70 120 Q100 40 134 50" fill="none" stroke="#2d5bff" stroke-width="4" stroke-dasharray="7 6"/><path d="M138 52l-14 2 8-12z" fill="#2d5bff"/>
 <text x="74" y="104" font-size="15" font-weight="800">1 m</text></svg>'''

SIM_K = r'''<div class="sim-ep" data-ecin>
   <canvas class="card cena" data-k-cena aria-label="Carro na estrada com a barra de energia cinética e a distância de frenagem"></canvas>
   <div>
    <div class="ctrl"><label>Velocidade <output data-k-o-v>40 km/h</output></label><input type="range" min="0" max="120" step="10" value="40" data-k-v></div>
    <div class="ctrl"><label>Massa <output data-k-o-m>1000 kg</output></label><input type="range" min="500" max="2000" step="250" value="1000" data-k-m></div>
    <div class="btns"><button class="btn primary" data-k-frear>Frear</button><button class="btn" data-k-reset>↺</button></div>
    <p class="pista-leitura" data-k-leitura></p>
    <p class="hint">Frenagem supondo desaceleração de 7 m/s² (pista seca). Não inclui o tempo de reação.</p>
   </div>
  </div>'''

SIM_P = r'''<div class="sim-ep" data-epot>
   <canvas class="card cena" data-p-cena aria-label="Caixa numa prateleira e mola comprimida, com barras de energia"></canvas>
   <div>
    <div class="ctrl"><label>Altura da caixa <output data-p-o-h>4 m</output></label><input type="range" min="0" max="10" step="1" value="4" data-p-h></div>
    <div class="ctrl"><label>Massa da caixa <output data-p-o-m>2 kg</output></label><input type="range" min="1" max="5" step="1" value="2" data-p-m></div>
    <div class="ctrl"><label>Compressão da mola <output data-p-o-x>10 cm</output></label><input type="range" min="0" max="50" step="5" value="10" data-p-x></div>
    <div class="ctrl"><label>Constante da mola <output data-p-o-k>400 N/m</output></label><input type="range" min="200" max="2000" step="200" value="400" data-p-k></div>
    <div class="btns"><button class="btn primary" data-p-solta>Soltar a caixa</button><button class="btn" data-p-reset>↺</button></div>
    <p class="pista-leitura" data-p-leitura></p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Energia", "Energia cinética<br>e potencial", "A energia do movimento e a energia guardada.",
      "EM13CNT101/ES · EM13CNT205FISa/ES · EM13CNT301FISa/ES"),

 # ---------- Bloco 1: energia cinética ----------
 previsao("Dois carros iguais: um a 40 km/h e outro a 80 km/h. A energia de movimento do mais rápido é:",
          ["Igual.", "O dobro.", "O triplo.", "O quádruplo."], 3,
          texto='<span style="display:block;max-width:190px">' + CARROS + '</span>'),

 conceito("Energia cinética",
          "Todo corpo em movimento tem <mark>energia cinética</mark>: a capacidade de realizar trabalho por estar se movendo.",
          ["Cresce com a massa: um caminhão a 40 km/h tem mais que um carro a 40 km/h.",
           "Cresce com o <strong>quadrado</strong> da velocidade: dobrar \\(v\\) multiplica a energia por 4."],
          formula=("Energia cinética", r"\(E_c = \dfrac{m \cdot v^2}{2}\)", [(r"\(m\)", "massa, em kg"), (r"\(v\)", "velocidade, em m/s"), (r"\(E_c\)", "energia, em J")],
                   "Converta km/h para m/s: divida por 3,6.")),

 livre("Simulação", "Velocidade e frenagem", SIM_K, rotulo="Simulação: energia cinética e frenagem"),

 conceito("Teorema da energia cinética",
          "O trabalho de todas as forças sobre um corpo é igual à <mark>variação</mark> da sua energia cinética.",
          ["Trabalho total positivo: o corpo ganha velocidade.",
           "Trabalho total negativo (freios, atrito): o corpo perde velocidade.",
           "Para parar, os freios precisam \"retirar\" toda a energia cinética: velocidade dobrada, distância de frenagem quatro vezes maior."],
          formula=("Teorema da energia cinética", r"\(W_{total} = \Delta E_c\)", [(r"\(W_{total}\)", "soma dos trabalhos, em J"), (r"\(\Delta E_c\)", r"\(E_{c,final} - E_{c,inicial}\)")],
                   "Liga a aula de trabalho à de energia.")),

 mitos([("A energia cinética dobra quando a velocidade dobra.",
         "Ela <strong>quadruplica</strong>: \\(E_c\\) depende de \\(v^2\\)."),
        ("Energia e força são a mesma coisa.",
         "Força é uma interação (N); energia é uma quantidade que se transfere e se transforma (J).")]),

 exemplo("O carro que freia",
         r"<p>Um carro de <strong>1 000 kg</strong> anda a <strong>20 m/s</strong> (72 km/h) e freia até parar. A força de atrito total vale <strong>8 000 N</strong>.</p>",
         [("Energia cinética inicial:", r"<span class='m'>\(E_c = \dfrac{1\,000 \cdot 20^2}{2} = 200\,000\ \text{J}\)</span>"),
          ("Teorema:", r"\(W_{at} = 0 - 200\,000 = -200\,000\ \text{J}\)"),
          ("Distância:", r"<span class='m'>\(-8\,000 \cdot d = -200\,000 \Rightarrow d = 25\ \text{m}\)</span>")],
         rotulo="Exemplo resolvido: teorema da energia cinética"),

 pergunta("E a 40 m/s?", "O mesmo carro, com a mesma força de frenagem, agora anda a 40 m/s. A distância de frenagem passa a ser:",
          ["25 m", "50 m", "75 m", "100 m"], 3,
          r"\(E_c = \tfrac{1\,000 \cdot 40^2}{2} = 800\,000\ \text{J}\), quatro vezes mais. Com a mesma força, \(d = 800\,000 / 8\,000 = 100\ \text{m}\)."),

 livre("Voltando à aposta", "O quádruplo",
       r'''<div class="cols"><div>
    <p><strong>Resposta: D.</strong> 80 km/h é o dobro de 40 km/h, e \(E_c\) depende de \(v^2\): \(2^2 = 4\).</p>
    <p class="frag">É por isso que pequenos aumentos de velocidade fazem tanta diferença numa batida ou na frenagem: a energia que precisa ser dissipada cresce muito mais rápido que a velocidade.</p>
   </div><div style="max-width:230px">''' + CARROS + '</div></div>', rotulo="Voltando à aposta do bloco 1"),

 sintese([("Energia cinética", r"\(E_c = m v^2 / 2\). Depende do quadrado da velocidade."),
          ("Teorema", r"\(W_{total} = \Delta E_c\).")], titulo="Fechando o bloco 1"),

 # ---------- Bloco 2: energias potenciais ----------
 pausa("Energias potenciais", "Objetivo: reconhecer a energia guardada pela posição (altura) ou pela deformação (mola).",
       r"\(E_c = m v^2/2\) e \(W_{total} = \Delta E_c\). Trabalho do peso: \(\pm m g h\)."),

 previsao("Você ergue uma mochila de 5 kg do chão até a mesa. A energia que você gastou nisso:",
          ["Sumiu.", "Ficou guardada por causa da altura.", "Virou energia cinética da mochila.", "Virou peso."], 1,
          texto='<span style="display:block;max-width:170px">' + MOCHILA + '</span>'),

 conceito("Energia potencial gravitacional",
          "Um corpo no alto pode cair e ganhar velocidade: tem energia <mark>guardada pela posição</mark>.",
          ["É igual ao trabalho que o peso faria se o corpo descesse até o nível de referência.",
           "A altura \\(h\\) é medida a partir de um <strong>nível de referência</strong> que você escolhe (chão, mesa…). O que importa são as <strong>diferenças</strong>."],
          formula=("Energia potencial gravitacional", r"\(E_{pg} = m \cdot g \cdot h\)", [(r"\(h\)", "altura acima da referência, em m"), (r"\(g\)", "10 m/s² (aproximado)")],
                   "Na mochila: \\(5 \\cdot 10 \\cdot 1 = 50\\ \\text{J}\\) guardados.")),

 livre("Simulação", "Energia guardada", SIM_P, rotulo="Simulação: energias potenciais"),

 conceito("Energia potencial elástica",
          "Uma mola comprimida ou esticada (um estilingue, um arco) guarda energia <mark>pela deformação</mark>.",
          ["A força da mola cresce com a deformação: \\(F = k x\\).",
           "A energia guardada é a área do triângulo no gráfico \\(F \\times x\\): \\(\\tfrac{x \\cdot kx}{2}\\).",
           "Dobrar a deformação quadruplica a energia."],
          formula=("Energia potencial elástica", r"\(E_{pel} = \dfrac{k \cdot x^2}{2}\)", [(r"\(k\)", "constante elástica, em N/m"), (r"\(x\)", "deformação, em m")])),

 exemplo("Subindo a escada e armando a mola",
         r"<p>a) Uma pessoa de <strong>60 kg</strong> sobe três andares (<strong>9 m</strong>). b) Uma mola de <strong>400 N/m</strong> é comprimida <strong>10 cm</strong>.</p>",
         [("a) Gravitacional:", r"<span class='m'>\(E_{pg} = 60 \cdot 10 \cdot 9 = 5\,400\ \text{J}\)</span>"),
          ("b) Converta:", r"\(10\ \text{cm} = 0{,}10\ \text{m}\)"),
          ("b) Elástica:", r"<span class='m'>\(E_{pel} = \dfrac{400 \cdot 0{,}10^2}{2} = 2{,}0\ \text{J}\)</span>")],
         rotulo="Exemplo resolvido: energias potenciais"),

 pergunta("Estilingue", "Você estica o elástico de um estilingue o dobro do que esticava antes. A energia guardada fica:",
          ["igual.", "o dobro.", "o quádruplo.", "a metade."], 2,
          r"\(E_{pel}\) depende de \(x^2\): dobrar \(x\) multiplica por 4 (supondo que o elástico siga \(F = kx\))."),

 livre("Voltando à aposta", "A energia ficou guardada",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> A mochila na mesa tem \(E_{pg} = 5 \cdot 10 \cdot 1 = 50\ \text{J}\) a mais que no chão (referência no chão).</p>
    <p class="frag">Se ela cair da mesa, essa energia volta a aparecer como <mark>energia cinética</mark>. É essa troca que estudaremos na conservação da energia mecânica.</p>
   </div><div style="max-width:210px">''' + MOCHILA + '</div></div>', rotulo="Voltando à aposta do bloco 2"),

 sintese([("Cinética", r"\(E_c = m v^2/2\); \(W_{total} = \Delta E_c\)."),
          ("Gravitacional", r"\(E_{pg} = m g h\), a partir de um nível de referência."),
          ("Elástica", r"\(E_{pel} = k x^2/2\), a área do gráfico \(F \times x\).")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"Energia cinética": FIG["ec_v2"], "Teorema da energia cinética": (FIG["tec"], "p"), "Energia potencial gravitacional": FIG["epg"], "Energia potencial elástica": FIG["epel"]})
