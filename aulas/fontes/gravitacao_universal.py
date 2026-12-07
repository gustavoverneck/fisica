from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "gravitacao-universal"
SERIE = "2-serie"
TITULO = "Lei da Gravitação Universal"
COBERTURA = """1 período (cerca de 48 min). Lei da Gravitação Universal (F = G·m₁·m₂/d²; publicada por Newton em 1687),
dependência com o inverso do quadrado, constante G (medida possibilitada pelo experimento de Cavendish, 1798),
órbita como queda contínua (canhão de Newton), g = GM/R² e g com a altitude; "no espaço não há gravidade".
EM13CNT201FIS/ES, EM13CNT204, EM13CNT209FIS/ES (2ª série · 1º tri). Pré-requisitos: Kepler; Leis de Newton; MCU."""
SCRIPTS = ["canhao.js"]

SIM = r'''<div class="sim-ep" data-canhao>
   <canvas class="card cena" style="height:clamp(260px,56vh,420px)" data-cn-cena aria-label="Terra com um canhão numa montanha disparando projéteis com velocidades diferentes"></canvas>
   <div>
    <div class="ctrl"><label>Velocidade do disparo <output data-cn-o-v>5 km/s</output></label><input type="range" min="3" max="11" step="0.5" value="5" data-cn-v></div>
    <div class="btns"><button class="btn primary" data-cn-fogo>Disparar</button><button class="btn" data-cn-limpa>Limpar</button></div>
    <p class="pista-leitura" data-cn-leitura></p>
    <p class="hint">Sem ar. Experimente 5; 7,5; 10 e 11 km/s.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 2ª série · Gravitação", "Lei da Gravitação<br>Universal", "A mesma força derruba a maçã e segura a Lua.",
      "EM13CNT201FIS/ES · EM13CNT204 · EM13CNT209FIS/ES"),

 previsao("Na estação espacial, a 400 km de altura, os astronautas flutuam. Ali, a gravidade da Terra é:",
          ["Zero.", "Quase a mesma daqui (cerca de 90%).", "Cerca de metade.", "Maior que aqui."], 1,
          texto='<span style="display:block;max-width:230px">' + FIGS['estacao'] + '</span>'),

 conceito("Toda massa atrai toda massa",
          "Newton propôs, em 1687, que a força que faz a maçã cair é a mesma que mantém a Lua em órbita: a <mark>atração gravitacional</mark>, que age entre quaisquer dois corpos com massa.",
          ["Proporcional ao produto das massas.",
           "Inversamente proporcional ao <strong>quadrado da distância</strong> entre os centros.",
           "As duas forças formam um par de ação e reação: iguais e opostas."],
          formula=("Gravitação universal", r"\(F = G\,\dfrac{m_1 \cdot m_2}{d^2}\)", [(r"\(G\)", r"\(6{,}67 \times 10^{-11}\ \text{N·m}^2/\text{kg}^2\)"), (r"\(d\)", "distância entre os centros, em m")]),
          rotulo="Conceito: gravitação universal"),

 conceito("O inverso do quadrado",
          "Afastar os corpos enfraquece a força rapidamente:",
          ["Distância dobrada: força 4 vezes menor. Triplicada: 9 vezes menor.",
           "\\(G\\) é minúsculo: a atração entre objetos do dia a dia é imperceptível. Só massas enormes, como planetas, produzem forças grandes.",
           "Em 1798, Cavendish mediu no laboratório a atração entre esferas de chumbo; desse tipo de medida se obtém \\(G\\)."],
          direita=FIGS['duas_massas'], rotulo="Conceito: inverso do quadrado"),

 livre("Simulação", "O canhão de Newton", SIM, rotulo="Simulação: o canhão de Newton"),

 conceito("A Lua está caindo",
          "Lançado com pouca velocidade, o projétil cai perto. Mais rápido, cai mais longe. Rápido o bastante, ele <mark>cai em volta</mark> da Terra sem nunca chegar ao chão: é uma órbita.",
          ["A Lua e os satélites estão em queda livre contínua: a gravidade é a força centrípeta.",
           "Na superfície, a mesma lei dá o peso: \\(g = G M/R^2 \\approx 9{,}8\\ \\text{m/s}^2\\).",
           "Subindo, \\(g\\) diminui devagar: a 400 km, ainda vale cerca de 8,7 m/s²."],
          formula=("Gravidade na superfície", r"\(g = \dfrac{G\,M}{R^2}\)", [(r"\(M\)", "massa do planeta, em kg"), (r"\(R\)", "raio do planeta, em m")])),

 mitos([("No espaço não há gravidade.",
         "A gravidade da Terra alcança a Lua, a 384 mil km. Astronautas flutuam porque estão <strong>caindo junto</strong> com a estação."),
        ("Só a Terra atrai; os objetos não atraem nada.",
         "Toda massa atrai toda massa. Você também puxa a Terra, com a mesma força que ela puxa você.")]),

 exemplo("Duas pessoas e a Terra",
         r"<p>Duas pessoas de <strong>60 kg</strong> estão a <strong>1,0 m</strong> uma da outra. Compare a atração entre elas com o peso de cada uma (\(g = 10\ \text{m/s}^2\)).</p>",
         [("Entre as pessoas:", r"<span class='m'>\(F = 6{,}67 \times 10^{-11} \cdot \dfrac{60 \cdot 60}{1{,}0^2} \approx 2{,}4 \times 10^{-7}\ \text{N}\)</span>"),
          ("Peso:", r"\(P = 60 \cdot 10 = 600\ \text{N}\)"),
          ("Comparação:", r"o peso é cerca de \(2{,}5 \times 10^{9}\) vezes maior: a Terra tem massa gigantesca.")],
         rotulo="Exemplo resolvido: gravitação universal"),

 pergunta("Mais longe", "Se a distância entre dois corpos triplicar, a força gravitacional entre eles fica:",
          ["3 vezes maior.", "3 vezes menor.", "9 vezes menor.", "igual."], 2,
          r"\(F \propto 1/d^2\): \(3^2 = 9\). A força fica 9 vezes menor."),

 livre("Voltando à aposta", "A gravidade continua lá",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> A 400 km, \(g = GM/(R + h)^2 \approx 8{,}7\ \text{m/s}^2\), cerca de 89% do valor na superfície.</p>
    <p class="frag">Os astronautas flutuam porque eles e a estação estão em <mark>queda livre</mark> em volta da Terra, como no canhão de Newton: caem juntos, então nada os empurra contra o piso.</p>
   </div><div style="max-width:260px">''' + FIGS['estacao'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Lei", r"\(F = G m_1 m_2/d^2\): toda massa atrai toda massa."),
          ("Inverso do quadrado", "Distância dobrada, força 4 vezes menor."),
          ("Órbita", r"Queda contínua; na superfície, \(g = GM/R^2\).")]),
]
