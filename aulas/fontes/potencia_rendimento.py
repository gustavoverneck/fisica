from montar_aula import *

SLUG = "potencia-rendimento"
SERIE = "1-serie"
TITULO = "Potência e rendimento"
COBERTURA = """1 período (cerca de 45 min). Potência média (P = W/Δt = E/Δt, watt); potência útil, total e dissipada;
rendimento (η = P_útil/P_total, sempre menor que 100%); transformação de energia mecânica em térmica
(EM13CNT101FIS/ES, EM13CNT106FIS/ES, EM13CNT107FIS/ES, 1ª série · 2º tri). Motores elétricos e
geradores em detalhe: 3ª série; usinas: próxima aula."""
SCRIPTS = ["potencia.js"]

ESCADA = '''<svg class="illus" viewBox="0 0 220 170" role="img" aria-label="Duas pessoas subindo a mesma escada, uma andando e outra correndo">
 <path d="M10 160h40v-25h40v-25h40v-25h40v-25h40" fill="none" stroke="#111" stroke-width="5"/>
 <g stroke="#111" stroke-width="3"><circle cx="40" cy="120" r="9" fill="#9fd4ff"/><path d="M40 129v18M40 147l-6 12M40 147l6 12" fill="none"/><circle cx="148" cy="44" r="9" fill="#ffb3a8"/><path d="M148 53l4 16M152 69l-10 12M152 69l12 6" fill="none"/></g>
 <text x="56" y="120" font-size="13" font-weight="800">andando</text><text x="160" y="40" font-size="13" font-weight="800">correndo</text></svg>'''

SIM = r'''<div class="sim-ep" data-potencia>
   <canvas class="card cena" data-po-cena aria-label="Pessoa subindo a escada ou fluxo de energia de uma máquina"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-po-modo="escada">Escada</button><button class="btn" data-po-modo="fluxo">Rendimento</button></div>
    <div class="po-escada">
     <div class="ctrl"><label>Massa da pessoa <output data-po-o-m>60 kg</output></label><input type="range" min="40" max="100" step="10" value="60" data-po-m></div>
     <div class="ctrl"><label>Tempo de subida <output data-po-o-t>30 s</output></label><input type="range" min="10" max="60" step="5" value="30" data-po-t></div>
     <div class="btns"><button class="btn primary" data-po-play>▶ Subir</button></div>
    </div>
    <div class="po-fluxo" hidden>
     <div class="ctrl"><label>Potência recebida <output data-po-o-pt>1000 W</output></label><input type="range" min="200" max="1000" step="100" value="1000" data-po-pt></div>
     <div class="ctrl"><label>Rendimento <output data-po-o-eta>60%</output></label><input type="range" min="5" max="95" step="5" value="60" data-po-eta></div>
    </div>
    <p class="pista-leitura" data-po-leitura></p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Energia", "Potência e<br>rendimento", "Quão rápido e quão bem a energia é usada.",
      "EM13CNT101FIS/ES · EM13CNT106FIS/ES · EM13CNT107FIS/ES"),

 previsao("Você sobe a escada da escola andando e, depois, correndo. O trabalho que seu corpo faz contra o peso é:",
          ["Maior correndo.", "Maior andando.", "Igual nos dois casos.", "Zero nos dois casos."], 2,
          texto='<span style="display:block;max-width:180px">' + ESCADA + '</span>'),

 conceito("Potência",
          "Potência mede a <mark>rapidez</mark> com que um trabalho é feito, ou com que a energia é transferida.",
          ["Mesmo trabalho em menos tempo: mais potência.",
           "Unidade: <strong>watt (W)</strong> = joule por segundo. 1 kW = 1 000 W.",
           "Uma lâmpada de 9 W transforma 9 J de energia elétrica a cada segundo."],
          formula=("Potência média", r"\(P = \dfrac{W}{\Delta t} = \dfrac{E}{\Delta t}\)", [(r"\(W\) ou \(E\)", "trabalho ou energia, em J"), (r"\(\Delta t\)", "tempo, em s"), (r"\(P\)", "potência, em W")])),

 livre("Simulação", "Subindo a escada e o fluxo de energia", SIM, rotulo="Simulação: potência e rendimento"),

 conceito("Rendimento",
          "Nenhuma máquina aproveita toda a energia que recebe. Parte vira o que queremos (<strong>útil</strong>); parte se perde, quase sempre como <mark>calor</mark> (<strong>dissipada</strong>).",
          [r"\(P_{total} = P_{útil} + P_{dissipada}\).",
           "O rendimento é a fração útil. Fica sempre <strong>abaixo de 100%</strong>.",
           "Atrito nas peças, aquecimento dos fios e do motor e ruído são formas de dissipação."],
          formula=("Rendimento", r"\(\eta = \dfrac{P_{útil}}{P_{total}}\)", [(r"\(\eta\)", "rendimento (sem unidade; × 100 para %)")],
                   "\\(\\eta = 0{,}75\\) significa 75% aproveitado e 25% dissipado.")),

 mitos([("Mais potência é o mesmo que mais força.",
         "Potência é energia por tempo (W). Um guindaste pequeno pode erguer a mesma carga que um grande, só que mais devagar."),
        ("Uma máquina muito boa pode ter rendimento acima de 100%.",
         "Isso significaria criar energia do nada. A energia útil nunca supera a recebida.")]),

 exemplo("O motor do elevador",
         r"<p>Um elevador de <strong>800 kg</strong> (com passageiros) sobe <strong>15 m</strong> em <strong>20 s</strong>, com velocidade constante. O motor consome <strong>8 000 W</strong> (\(g = 10\ \text{m/s}^2\)).</p>",
         [("Trabalho útil:", r"<span class='m'>\(W = m g h = 800 \cdot 10 \cdot 15 = 120\,000\ \text{J}\)</span>"),
          ("Potência útil:", r"<span class='m'>\(P_{útil} = 120\,000 / 20 = 6\,000\ \text{W}\)</span>"),
          ("Rendimento:", r"<span class='m'>\(\eta = 6\,000 / 8\,000 = 0{,}75 = 75\%\)</span>"),
          ("Dissipada:", r"\(8\,000 - 6\,000 = 2\,000\ \text{W}\), principalmente calor.")],
         rotulo="Exemplo resolvido: potência e rendimento"),

 pergunta("Quanto se aproveita?", "Um motor recebe 500 W e dissipa 150 W como calor. Qual é o seu rendimento?",
          ["30%", "70%", "150%", "350%"], 1,
          r"\(P_{útil} = 500 - 150 = 350\ \text{W}\); \(\eta = 350/500 = 0{,}70 = 70\%\)."),

 livre("Voltando à aposta", "O trabalho é o mesmo",
       r'''<div class="cols"><div>
    <p><strong>Resposta: C.</strong> Contra o peso, o trabalho é \(m g h\) nos dois casos: mesma pessoa, mesma altura. O que muda é o <strong>tempo</strong>.</p>
    <p class="frag">Correndo, a potência é maior: por isso cansa mais rápido. Uma pessoa de 60 kg que sobe 12 m em 30 s desenvolve \(7\,200 / 30 = 240\ \text{W}\) contra o peso; em 10 s, <mark>720 W</mark>.</p>
   </div><div style="max-width:210px">''' + ESCADA + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Potência", r"\(P = W/\Delta t = E/\Delta t\), em watts."),
          ("Útil e dissipada", r"\(P_{total} = P_{útil} + P_{dissipada}\)."),
          ("Rendimento", r"\(\eta = P_{útil}/P_{total}\), sempre menor que 100%.")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"Potência": FIG["potencia"], "Rendimento": (FIG["rendimento"], "p")})
