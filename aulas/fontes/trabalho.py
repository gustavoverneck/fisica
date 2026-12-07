from montar_aula import *

SLUG = "trabalho"
SERIE = "1-serie"
TITULO = "Trabalho de uma força"
COBERTURA = """1 período (cerca de 45 min). Trabalho mecânico como transferência de energia por uma força ao longo de
um deslocamento: W = F·d·cos θ, unidade joule; trabalho motor, resistente e nulo; trabalho do peso
(±m·g·h); área do gráfico F × d (EM13CNT101FIS/ES, EM13CNT205FISa/ES, EM13CNT301FISa/ES).
Uma aula basta: uma fórmula central e um gráfico. O teorema da energia cinética fica na aula seguinte."""
SCRIPTS = ["trabalho.js"]

CAIXA = '''<svg class="illus" viewBox="0 0 240 170" role="img" aria-label="Pessoa carregando uma caixa andando no plano">
 <path d="M0 158H240" stroke="#111" stroke-width="5"/>
 <g stroke="#111" stroke-width="4" fill="#9fd4ff"><circle cx="100" cy="36" r="14"/><path d="M100 50v52M100 102l-14 56M100 102l16 56" fill="none"/></g>
 <rect x="112" y="58" width="56" height="42" fill="#ffd23f" stroke="#111" stroke-width="4"/><path d="M100 64l14 6M100 76l14 4" stroke="#111" stroke-width="4"/>
 <path d="M150 120h64" stroke="#2d5bff" stroke-width="6"/><path d="M226 120l-14-9v18z" fill="#2d5bff"/><text x="160" y="142" font-size="15" font-weight="800" fill="#2d5bff">20 m</text>
 <path d="M140 100v36" stroke="#111" stroke-width="5"/><path d="M140 148l-8-14h16z"/><text x="146" y="134" font-size="15" font-weight="800">P</text></svg>'''

SIM = r'''<div class="sim-ep" data-trabalho>
   <canvas class="card cena" data-t-cena aria-label="Caixa arrastada por uma força inclinada"></canvas>
   <div>
    <div class="ctrl"><label>Força F <output data-t-o-F>40 N</output></label><input type="range" min="0" max="100" step="10" value="40" data-t-F></div>
    <div class="ctrl"><label>Ângulo θ com o deslocamento <output data-t-o-ang>0°</output></label><input type="range" min="0" max="180" step="15" value="0" data-t-ang></div>
    <div class="ctrl"><label>Deslocamento d <output data-t-o-d>6 m</output></label><input type="range" min="1" max="10" step="1" value="6" data-t-d></div>
    <div class="btns"><button class="btn primary" data-t-play>▶ Arrastar</button><button class="btn" data-t-reset>↺</button><button class="btn" data-t-pn>Peso e normal</button></div>
    <p class="pista-leitura" data-t-leitura></p>
    <canvas class="card graf" data-t-graf aria-label="Gráfico da força horizontal pelo deslocamento, com a área pintada"></canvas>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Energia", "Trabalho de<br>uma força", "Quando uma força transfere energia.",
      "EM13CNT101FIS/ES · EM13CNT205FISa/ES · EM13CNT301FISa/ES"),

 previsao("Você carrega uma caixa pesada por 20 m, no plano, em velocidade constante. O trabalho do peso da caixa foi:",
          ["Positivo.", "Negativo.", "Zero.", "Depende da massa."], 2,
          texto='<span style="display:block;max-width:170px">' + CAIXA + '</span>'),

 conceito("Trabalho, em Física",
          "Uma força realiza <mark>trabalho</mark> quando o corpo se desloca e a força tem uma parte na direção desse deslocamento. O trabalho mede a <strong>energia transferida</strong> pela força.",
          ["Só conta a parte da força <strong>ao longo</strong> do deslocamento: \\(F \\cos\\theta\\).",
           "Unidade: <strong>joule (J)</strong> = newton × metro."],
          formula=("Trabalho de força constante", r"\(W = F \cdot d \cdot \cos\theta\)", [(r"\(F\)", "força, em N"), (r"\(d\)", "deslocamento, em m"), (r"\(\theta\)", "ângulo entre força e deslocamento")],
                   "\\(\\cos 0° = 1\\), \\(\\cos 90° = 0\\), \\(\\cos 180° = -1\\).")),

 livre("Simulação", "Arrastando uma caixa", SIM, rotulo="Simulação: trabalho de uma força"),

 conceito("Motor, resistente ou nulo",
          "O <strong>sinal</strong> do trabalho diz se a força dá ou tira energia do corpo:",
          ["<strong>Motor</strong> (\\(W > 0\\)): a força tem parte a favor do movimento. Ex.: quem empurra o carrinho.",
           "<strong>Resistente</strong> (\\(W < 0\\)): a força tem parte contra o movimento. Ex.: o atrito.",
           "<strong>Nulo</strong> (\\(W = 0\\)): força perpendicular ao deslocamento. Ex.: peso e normal num movimento horizontal.",
           r"Peso numa subida ou descida de altura \(h\): \(W_P = -m g h\) subindo; \(W_P = +m g h\) descendo."],
          direita='''<svg class="illus" viewBox="0 0 220 180" role="img" aria-label="Três setas de força: a favor, contra e perpendicular ao deslocamento"><path d="M20 160h180" stroke="#2d5bff" stroke-width="5"/><path d="M210 160l-12-8v16z" fill="#2d5bff"/><text x="80" y="150" font-size="14" font-weight="800" fill="#2d5bff">deslocamento</text><g stroke="#111" stroke-width="5"><path d="M30 30h60"/><path d="M190 80h-60"/><path d="M110 130V90"/></g><path d="M100 30l-14-8v16zM120 80l14-8v16zM110 80l-8 14h16z"/><text x="96" y="36" font-size="13" font-weight="800" fill="#11a36a">motor</text><text x="20" y="86" font-size="13" font-weight="800" fill="#ff4f3a">resistente</text><text x="120" y="120" font-size="13" font-weight="800">nulo</text></svg>'''),

 mitos([("Cansou, então realizou trabalho.",
         "Segurar uma mochila parado cansa os músculos, mas o trabalho da sua força sobre a mochila é <strong>zero</strong>: não há deslocamento."),
        ("Toda força que age num corpo em movimento realiza trabalho.",
         "Forças <strong>perpendiculares</strong> ao deslocamento não realizam trabalho, por maiores que sejam.")]),

 exemplo("Puxando a mala de rodinhas",
         r"<p>Você puxa uma mala com <strong>50 N</strong>, alça a <strong>60°</strong> do chão, por <strong>10 m</strong>. O atrito vale <strong>15 N</strong>. Qual o trabalho de cada força?</p>",
         [("Sua força:", r"<span class='m'>\(W_F = 50 \cdot 10 \cdot \cos 60° = 50 \cdot 10 \cdot 0{,}5 = 250\ \text{J}\)</span>"),
          ("Atrito (contra, 180°):", r"<span class='m'>\(W_{at} = 15 \cdot 10 \cdot (-1) = -150\ \text{J}\)</span>"),
          ("Peso e normal:", r"perpendiculares: \(W = 0\)."),
          ("Total:", r"\(250 - 150 = 100\ \text{J}\).")],
         rotulo="Exemplo resolvido: trabalho de várias forças"),

 pergunta("Subindo a caixa", r"Um elevador sobe uma caixa de 20 kg por 3,0 m (\(g = 10\ \text{m/s}^2\)). Qual é o trabalho do <strong>peso</strong> da caixa?",
          [r"\(+600\ \text{J}\)", r"\(-600\ \text{J}\)", r"\(0\)", r"\(-60\ \text{J}\)"], 1,
          r"O peso (200 N, para baixo) é oposto ao deslocamento (para cima): \(W_P = -m g h = -20 \cdot 10 \cdot 3{,}0 = -600\ \text{J}\). Quem fez trabalho positivo foi o cabo do elevador."),

 livre("Voltando à aposta", "O trabalho do peso foi zero",
       r'''<div class="cols"><div>
    <p><strong>Resposta: C.</strong> O peso é vertical e o deslocamento é horizontal: \(\theta = 90°\) e \(\cos 90° = 0\).</p>
    <p class="frag">E o cansaço? Seus músculos gastam energia para sustentar a caixa e para andar, mas isso não é trabalho do <mark>peso</mark>. Em Física, "trabalho" tem um significado mais estreito que no dia a dia.</p>
   </div><div style="max-width:220px">''' + CAIXA + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Trabalho", r"\(W = F d \cos\theta\), em joules: energia transferida por uma força."),
          ("Sinal", "Motor (+), resistente (−) ou nulo (força perpendicular)."),
          ("Gráfico", r"No gráfico \(F_x \times d\), a área é o trabalho.")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"Trabalho, em Física": FIG["trabalho"]})
