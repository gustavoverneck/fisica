from montar_aula import *

SLUG = "queda-livre"
SERIE = "1-serie"
TITULO = "Queda livre e lançamento vertical"
COBERTURA = """Lançamento vertical e queda livre (EM13CNT301FISa/ES, EM13CNT204FISa/ES): papel do ar,
aceleração da gravidade, funções horárias como MUV com a = -g, altura máxima, simetria subida/descida.
Pré-requisito: Aceleração e MUV. Lançamento horizontal e oblíquo ficam para a aula de Lançamentos."""
SCRIPTS = ["queda.js"]

SIM = r'''<div class="sim queda" data-queda>
   <canvas class="track card" data-q-cena style="height:clamp(220px,40vh,360px)" aria-label="Dois objetos caindo de 20 m, com marcas a cada 0,2 s"></canvas>
   <div class="cols" style="grid-template-columns:auto 1fr;align-items:center;gap:1em">
    <div class="btns">
     <button class="btn" data-q-ar>Com ar</button><button class="btn" data-q-vacuo>No vácuo</button>
     <button class="btn primary" data-q-play>▶ Soltar</button><button class="btn" data-q-reset>↺</button>
    </div>
    <div>
     <label class="lab-range">Velocidade inicial para cima <output data-q-o-v0></output><input type="range" data-q-v0 min="0" max="15" step="5" value="0"></label>
     <p data-q-leitura class="pista-leitura" style="margin:0"></p>
    </div>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Cinemática", "Queda livre e<br>lançamento vertical",
      "Por que, sem o ar, tudo cai do mesmo jeito.",
      "EM13CNT301FISa/ES · EM13CNT204FISa/ES · EM13CNT205FISb/ES"),

 previsao("Uma bola de boliche e uma folha de papel caem de 20 m. Sem o ar, qual chega primeiro?",
          ["A bola de boliche, porque é mais pesada.", "A folha, porque é mais leve.",
           "As duas chegam juntas.", "Depende da altura."], 2),

 livre("Simulação", "Com ar e no vácuo", SIM, rotulo="Simulação: queda com ar e no vácuo"),

 conceito("A aceleração da gravidade",
          "Sem a resistência do ar, todos os corpos caem com a <mark>mesma aceleração</mark>, não importa a massa.",
          ["Perto da Terra: cerca de \\(9{,}8\\ \\text{m/s}^2\\); nas contas, \\(10\\ \\text{m/s}^2\\): a velocidade cresce cerca de <strong>10 m/s a cada segundo</strong>.",
           "Em 1971, na Lua, sem ar, um astronauta da Apollo 15 soltou um martelo e uma pena: chegaram juntos ao chão."],
          formula=("Aceleração na queda livre", r"\(a = g \approx 10\ \text{m/s}^2\)", [(r"\(g\)", "aceleração da gravidade, sempre para baixo")],
                   "Queda livre é um MUV: as fórmulas que você já conhece valem com \\(a = g\\).")),

 mitos([("Corpos mais pesados caem mais rápido.",
         "No vácuo, todos caem juntos. Com ar, a diferença vem da <strong>resistência do ar</strong>, que atrapalha mais a folha do que a bola."),
        ("No ponto mais alto de um lançamento, a aceleração é zero, porque a velocidade é zero.",
         "A velocidade é zero só por um instante. A aceleração continua sendo \\(g\\), <strong>para baixo</strong>, o tempo todo: é ela que faz a bola voltar.")]),

 conceito("As equações da queda",
          "Vamos orientar o eixo <strong>para cima</strong>. Então a aceleração é \\(a = -g\\), e valem as funções do MUV:",
          ["Velocidade: \\(v = v_0 - g\\,t\\)", "Altura: \\(h = h_0 + v_0\\,t - \\dfrac{g\\,t^2}{2}\\)",
           "Torricelli: \\(v^2 = v_0^2 - 2\\,g\\,\\Delta h\\)"],
          direita=r'''<div class="card" style="padding:1em 1.2em">
     <p><strong>Lançamento para cima:</strong> \(v_0 &gt; 0\).</p>
     <p><strong>Queda livre:</strong> soltar do repouso, \(v_0 = 0\).</p>
     <p class="frag"><strong>No ponto mais alto:</strong> \(v = 0\). Daí sai a altura máxima: \(h_{\text{máx}} = \dfrac{v_0^2}{2g}\).</p>
     <p class="frag">A subida e a descida levam o <mark>mesmo tempo</mark>, sem ar.</p>
    </div>''', rotulo="Equações da queda e do lançamento"),

 exemplo("Uma pedra cai de 20 m",
         r"<p>Uma pedra é solta, do repouso, do alto de um prédio de <strong>20 m</strong>. Use \(g = 10\ \text{m/s}^2\) e despreze o ar.</p><p><strong>Quanto tempo ela leva e com que velocidade chega ao chão?</strong></p>",
         [("Dados:", r"<span class='m'>\(h_0 = 20\ \text{m}\), \(v_0 = 0\), \(g = 10\ \text{m/s}^2\)</span>"),
          ("Tempo (chega em h = 0):", r"<span class='m'>\(0 = 20 - 5\,t^2 \Rightarrow t^2 = 4 \Rightarrow t = 2\ \text{s}\)</span>"),
          ("Velocidade:", r"<span class='m'>\(v = 0 - 10 \cdot 2 = -20\ \text{m/s}\)</span>"),
          ("Resposta:", "2 s e 20 m/s (o sinal negativo indica que está descendo). São 72 km/h!")]),

 exemplo("Até onde a bola sobe?",
         r"<p>Uma bola é lançada verticalmente para cima com <strong>20 m/s</strong>. Use \(g = 10\ \text{m/s}^2\).</p><p><strong>Quanto tempo ela sobe e qual a altura máxima?</strong></p>",
         [("No topo, v = 0:", r"<span class='m'>\(0 = 20 - 10\,t \Rightarrow t = 2\ \text{s}\)</span>"),
          ("Altura máxima:", r"<span class='m'>\(h_{\text{máx}} = \dfrac{20^2}{2 \cdot 10} = 20\ \text{m}\)</span>"),
          ("E a volta?", "Mais 2 s para descer: ela volta à mão em 4 s, com os mesmos 20 m/s, agora para baixo.")],
         rotulo="Exemplo resolvido: lançamento vertical"),

 pergunta("No ponto mais alto", "Uma bola é lançada verticalmente para cima. No instante em que ela está no ponto mais alto:",
          ["v = 0 e a = 0", "v = 0 e a = g, para baixo", "v = g e a = 0", "v e a apontam para cima"], 1,
          "A velocidade se anula por um instante, mas a gravidade continua puxando: \\(a = g\\), para baixo. Se a aceleração fosse zero, a bola ficaria parada lá em cima."),

 livre("Voltando à aposta", "Sem o ar, chegam juntas",
       r'''<div class="cols">
   <div>
    <p><strong>Resposta: C.</strong> No vácuo, a bola de boliche e a folha caem com a mesma aceleração e chegam juntas.</p>
    <ul class="points">
     <li class="frag">Com ar, a folha cai devagar porque o ar a freia muito: ela atinge logo uma velocidade máxima, a <strong>velocidade terminal</strong>.</li>
     <li class="frag">Amasse a folha numa bolinha e solte junto com um caderno: a diferença quase some.</li>
    </ul>
   </div>
   <div class="card" style="padding:1em 1.2em"><p><strong>Experimente em casa:</strong> solte uma moeda e uma folha lisa; depois, ponha a folha <em>em cima</em> do caderno e solte os dois juntos.</p><p class="frag">A folha cai junto: o caderno a protege do ar.</p></div>
  </div>''', rotulo="Voltando à aposta"),

 sintese([("Gravidade", r"Sem ar, todos os corpos caem com \(a = g \approx 10\ \text{m/s}^2\), para baixo."),
          ("Equações", r"MUV com \(a = -g\): \(v = v_0 - g t\) e \(h = h_0 + v_0 t - \frac{g t^2}{2}\)."),
          ("Ponto mais alto", r"\(v = 0\), mas \(a = g\). Altura máxima: \(\frac{v_0^2}{2g}\).")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"A aceleração da gravidade": (FIG["gravidade"], "p")})
