from montar_aula import *

SLUG = "lancamentos"
SERIE = "1-serie"
TITULO = "Lançamento horizontal e oblíquo"
COBERTURA = """Noções de lançamento horizontal e oblíquo sem resistência do ar (EM13CNT204FISa/ES,
EM13CNT301FISa/ES, EM13CNT205FISb/ES): independência dos movimentos, horizontal em MU e vertical como
queda livre/lançamento vertical; decomposição de v0; alcance máximo a 45° (mesmo nível).
Pré-requisitos: MU, Queda livre e Vetores."""
SCRIPTS = ["lancamento.js"]

MESA = '''<svg class="illus" viewBox="0 0 240 190" role="img" aria-label="Duas bolas saindo da mesa: uma solta e outra empurrada">
 <rect x="10" y="60" width="110" height="14" fill="#c9b79c" stroke="#111" stroke-width="4"/><path d="M25 74V170M105 74V170" stroke="#111" stroke-width="6"/>
 <path d="M0 172H240" stroke="#111" stroke-width="5"/>
 <circle cx="112" cy="48" r="11" fill="#ffd23f" stroke="#111" stroke-width="3"/><path d="M112 66v40" stroke="#111" stroke-width="3" stroke-dasharray="6 5"/>
 <circle cx="96" cy="48" r="11" fill="#ff4f3a" stroke="#111" stroke-width="3"/><path d="M118 48 q60 4 90 110" fill="none" stroke="#ff4f3a" stroke-width="3" stroke-dasharray="6 5"/>
 <text x="128" y="36" font-size="15" font-weight="800">empurrada</text><text x="128" y="96" font-size="15" font-weight="800">solta</text></svg>'''

SIM = r'''<div class="lanc" data-lanc>
   <canvas class="card" data-l-cena aria-label="Trajetória da bola com marcas a cada 0,2 s e sombras nos eixos"></canvas>
   <div>
    <div class="ctrl"><label>Ângulo <output data-l-o-ang>0°</output></label><input type="range" min="0" max="85" step="5" value="0" data-l-ang></div>
    <div class="ctrl"><label>Velocidade inicial <output data-l-o-v0>10 m/s</output></label><input type="range" min="2" max="25" step="1" value="10" data-l-v0></div>
    <div class="ctrl"><label>Altura <output data-l-o-h>10 m</output></label><input type="range" min="0" max="20" step="1" value="10" data-l-h></div>
    <div class="btns"><button class="btn primary" data-l-play>▶ Lançar</button><button class="btn" data-l-reset>↺</button><button class="btn" data-l-solta>Bola solta junto</button></div>
    <p class="pista-leitura" data-l-leitura></p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Cinemática", "Lançamento<br>horizontal e oblíquo", "Dois movimentos simples, ao mesmo tempo.",
      "EM13CNT204FISa/ES · EM13CNT301FISa/ES · EM13CNT205FISb/ES"),

 previsao("Uma bola é solta da beira da mesa e outra é empurrada para fora, no mesmo instante. Qual chega primeiro ao chão?",
          ["A solta.", "A empurrada.", "Chegam juntas.", "Depende da força do empurrão."], 2,
          texto='<span style="display:block;max-width:180px">' + MESA + '</span>'),

 livre("Simulação", "Lançando a bola", SIM, rotulo="Simulação: lançamentos"),

 conceito("Um movimento vira dois",
          "Sem resistência do ar, o movimento da bola pode ser separado em <mark>dois movimentos independentes</mark>:",
          ["<strong>Horizontal</strong>: nada empurra nem freia a bola para o lado. É um <strong>MU</strong>.",
           "<strong>Vertical</strong>: só a gravidade age. É uma <strong>queda livre</strong> (ou um lançamento vertical).",
           "<strong>Mesmo relógio</strong>: o tempo de queda define o tempo de voo."],
          formula=("Lançamento horizontal", r"\(x = v_0\, t \qquad y = \dfrac{g\, t^2}{2}\)", [(r"\(x\)", "distância na horizontal, em m"), (r"\(y\)", "quanto caiu, em m")],
                   "Use \\(g = 10\\ \\text{m/s}^2\\).")),

 mitos([("Quem é lançado mais rápido para o lado demora mais para cair.",
         "O tempo de queda só depende da <strong>altura</strong>. A velocidade para o lado muda só o <strong>alcance</strong>."),
        ("A bola anda reto e depois cai, como nos desenhos animados.",
         "Ela começa a cair <strong>no mesmo instante</strong> em que sai da mesa. A trajetória é uma curva (parábola) desde o início.")]),

 exemplo("A bola rola para fora da mesa",
         r"<p>Uma bola sai da beira de uma mesa de <strong>1,25 m</strong> de altura, a <strong>2,0 m/s</strong> na horizontal. Quanto tempo leva para cair e a que distância da mesa toca o chão?</p>",
         [("Tempo (vertical):", r"<span class='m'>\(1{,}25 = \dfrac{10\, t^2}{2} \Rightarrow t^2 = 0{,}25 \Rightarrow t = 0{,}5\ \text{s}\)</span>"),
          ("Alcance (horizontal):", r"<span class='m'>\(x = 2{,}0 \cdot 0{,}5 = 1{,}0\ \text{m}\)</span>"),
          ("Resposta:", r"cai em 0,5 s, a 1,0 m do pé da mesa.")],
         rotulo="Exemplo resolvido: lançamento horizontal"),

 conceito("Lançamento oblíquo",
          r"Quando a bola sai inclinada, decompomos \(v_0\) como nos vetores:",
          [r"Horizontal: \(v_x = v_0 \cos\theta\), que <strong>não muda</strong> (MU).",
           r"Vertical: \(v_y = v_0 \operatorname{sen}\theta\), que diminui 10 m/s a cada segundo, zera no ponto mais alto e depois cresce para baixo.",
           "No ponto mais alto, a velocidade <strong>não é zero</strong>: sobra a horizontal.",
           "Saindo e chegando no mesmo nível, o maior alcance é com <strong>45°</strong>."],
          direita='''<svg class="illus" viewBox="0 0 290 220" role="img" aria-label="Parábola: velocidade horizontal constante, vertical para cima na saída e para baixo na chegada">
 <defs><marker id="pv" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L10 5L0 10z" fill="#ff4f3a"/></marker></defs>
 <path d="M0 150H270" stroke="#111" stroke-width="5"/>
 <path d="M20 150 Q130 -50 240 150" fill="none" stroke="#999" stroke-width="3" stroke-dasharray="7 6"/>
 <g stroke="#ff4f3a" stroke-width="5" marker-end="url(#pv)"><path d="M20 150h34"/><path d="M20 150v-50"/><path d="M130 50h34"/><path d="M240 150h34"/><path d="M240 150v50"/></g>
 <circle cx="20" cy="150" r="7" fill="#111"/><circle cx="130" cy="50" r="7" fill="#111"/><circle cx="240" cy="150" r="7" fill="#111"/>
 <g font-size="15" font-weight="800" fill="#ff4f3a"><text x="44" y="140">v<tspan font-size="11" dy="4">x</tspan></text><text x="28" y="96">v<tspan font-size="11" dy="4">y</tspan></text>
 <text x="210" y="196">v<tspan font-size="11" dy="4">y</tspan></text></g>
 <text x="98" y="34" font-size="15" font-weight="800">só v<tspan font-size="11" dy="4">x</tspan></text></svg>''', rotulo="Conceito: lançamento oblíquo"),

 pergunta("O chute de meta", r"Uma bola sai do chão a 20 m/s, com 30° de inclinação (\(\operatorname{sen}30° = 0{,}50\)). Quanto tempo ela leva para chegar ao ponto mais alto?",
          [r"\(0{,}5\ \text{s}\)", r"\(1{,}0\ \text{s}\)", r"\(2{,}0\ \text{s}\)", r"\(3{,}0\ \text{s}\)"], 1,
          r"\(v_y = 20 \cdot 0{,}50 = 10\ \text{m/s}\). Perdendo 10 m/s a cada segundo, zera em \(1{,}0\ \text{s}\). O voo todo dura 2,0 s e a altura máxima é \(\tfrac{10 \cdot 1^2}{2} = 5\ \text{m}\)."),

 livre("Voltando à aposta", "As duas chegam juntas",
       r'''<div class="cols"><div>
    <p><strong>Resposta: C.</strong> Na vertical, as duas bolas fazem a mesma queda livre: partem da mesma altura, com velocidade vertical zero. O empurrão só dá velocidade <strong>horizontal</strong>.</p>
    <p class="frag">Teste em casa: com uma régua, empurre uma moeda para fora da mesa enquanto outra cai da beira. Você vai ouvir <mark>um só "tlim"</mark>.</p>
   </div><div style="max-width:240px">''' + MESA + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Independência", "Horizontal: MU. Vertical: queda livre. Mesmo tempo para os dois."),
          ("Horizontal", r"\(x = v_0 t\), \(y = g t^2/2\). Tempo de voo depende só da altura."),
          ("Oblíquo", r"\(v_x = v_0\cos\theta\) constante; \(v_y = v_0\operatorname{sen}\theta\) muda. Mesmo nível: alcance máximo a 45°.")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"Um movimento vira dois": (FIG["independencia"], "pp")})
