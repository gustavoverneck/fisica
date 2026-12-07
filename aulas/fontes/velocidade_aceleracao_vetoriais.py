from montar_aula import *

SLUG = "velocidade-aceleracao-vetoriais"
SERIE = "1-serie"
TITULO = "Velocidade e aceleração vetoriais"
COBERTURA = """Velocidade média vetorial (deslocamento ÷ tempo) comparada à escalar; velocidade vetorial
tangente à trajetória; aceleração que muda o módulo (tangencial) e a que muda a direção (centrípeta,
a = v²/R) (EM13CNT204FISa/ES, EM13CNT301FISa/ES, EM13CNT205FISb/ES). Pré-requisito: Vetores."""
SCRIPTS = ["curva.js"]

ROTATORIA = '''<svg class="illus" viewBox="0 0 220 200" role="img" aria-label="Carro fazendo a curva numa rotatória">
 <circle cx="110" cy="100" r="70" fill="none" stroke="#555" stroke-width="30"/><circle cx="110" cy="100" r="70" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="10 8"/>
 <circle cx="110" cy="100" r="40" fill="#7ccf6a" stroke="#111" stroke-width="4"/>
 <rect x="166" y="86" width="28" height="18" rx="3" fill="#ffd23f" stroke="#111" stroke-width="3" transform="rotate(-90 180 95)"/>
 <path d="M180 80V36" stroke="#ff4f3a" stroke-width="6"/><path d="M180 24l-9 14h18z" fill="#ff4f3a"/>
 <text x="188" y="44" font-size="20" font-weight="800" fill="#ff4f3a">v</text></svg>'''

SIM = r'''<div class="curva" data-curva>
   <canvas class="card" data-c-cena aria-label="Carro numa pista circular com setas de velocidade, aceleração e deslocamento"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-c-modo="constante">Módulo constante</button><button class="btn" data-c-modo="acelerando">Acelerando</button></div>
    <div class="ctrl"><label>Rapidez inicial <output data-c-o-v>10 m/s</output></label><input type="range" min="5" max="20" step="1" value="10" data-c-v></div>
    <div class="btns"><button class="btn primary" data-c-play>▶ Iniciar</button><button class="btn" data-c-reset>↺</button></div>
    <p class="pista-leitura" data-c-leitura></p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Cinemática", "Velocidade e<br>aceleração vetoriais", "Fazer a curva também é acelerar.",
      "EM13CNT204FISa/ES · EM13CNT301FISa/ES · EM13CNT205FISb/ES"),

 previsao("Na rotatória, o velocímetro fica parado em 30 km/h. O carro está acelerando?",
          ["Não: a velocidade não muda.", "Sim: a direção da velocidade muda.", "Só se frear.", "Só na reta."], 1,
          texto='<span style="display:block;max-width:150px">' + ROTATORIA + '</span>'),

 conceito("Velocidade média vetorial",
          "Até agora usamos a velocidade média <strong>escalar</strong>: distância percorrida ÷ tempo. A vetorial usa o <mark>deslocamento</mark>: a seta do ponto de partida ao ponto de chegada.",
          ["Numa reta, sem voltar, dão o mesmo valor; numa curva, o deslocamento é menor que o caminho.",
           "Numa volta completa, o deslocamento é <strong>zero</strong>: a velocidade média vetorial também."],
          formula=("Velocidade média vetorial", r"\(\vec v_m = \dfrac{\Delta \vec r}{\Delta t}\)", [(r"\(\Delta \vec r\)", "deslocamento (vetor), em m"), (r"\(\Delta t\)", "intervalo de tempo, em s")],
                   "A direção e o sentido de \\(\\vec v_m\\) são os do deslocamento.")),

 livre("Simulação", "Um carro na pista circular", SIM, rotulo="Simulação: velocidade e aceleração na curva"),

 conceito("A velocidade é tangente à trajetória",
          "Em cada instante, a velocidade aponta para onde o corpo <mark>iria</mark> se a pista acabasse ali: tangente à curva.",
          ["Mudar o <strong>módulo</strong> (acelerar ou frear) exige aceleração.",
           "Mudar a <strong>direção</strong> (fazer a curva) também exige aceleração, apontando para o centro da curva: a <strong>centrípeta</strong>."],
          formula=("Aceleração centrípeta", r"\(a_{cp} = \dfrac{v^2}{R}\)", [(r"\(v\)", "módulo da velocidade, em m/s"), (r"\(R\)", "raio da curva, em m")],
                   "Dobrar a rapidez quadruplica a aceleração na curva.")),

 mitos([("Velocímetro parado no mesmo número = sem aceleração.",
         "O velocímetro mostra só o <strong>módulo</strong>. Na curva, a direção muda: há aceleração centrípeta."),
        ("Na curva, o carro é jogado para fora.",
         "Sem nada segurando, ele seguiria <strong>reto, pela tangente</strong>. A sensação de ser jogado para fora é o seu corpo tentando seguir reto.")]),

 exemplo("A volta no quarteirão da escola",
         r"<p>Um aluno dá uma volta completa num quarteirão quadrado de <strong>100 m</strong> de lado em <strong>200 s</strong>, voltando ao portão.</p>",
         [("Distância:", r"\(4 \cdot 100 = 400\ \text{m}\)"),
          ("Média escalar:", r"\(400 \div 200 = 2{,}0\ \text{m/s}\)"),
          ("Deslocamento:", r"voltou ao portão: \(\Delta \vec r = \vec 0\)"),
          ("Média vetorial:", r"\(0 \div 200 = 0\): terminou onde começou.")],
         rotulo="Exemplo resolvido: escalar × vetorial"),

 pergunta("Quanto acelera na curva?", r"Um carro faz uma curva de raio 40 m a 20 m/s, com velocímetro constante. Qual é a aceleração centrípeta?",
          [r"\(0\)", r"\(0{,}5\ \text{m/s}^2\)", r"\(10\ \text{m/s}^2\)", r"\(800\ \text{m/s}^2\)"], 2,
          r"\(a_{cp} = \dfrac{v^2}{R} = \dfrac{20^2}{40} = \dfrac{400}{40} = 10\ \text{m/s}^2\). Mesmo com o velocímetro parado, há aceleração."),

 livre("Voltando à aposta", "Sim, ele está acelerando",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Aceleração é qualquer mudança no <strong>vetor</strong> velocidade. Na rotatória, o módulo fica em 30 km/h, mas a direção muda o tempo todo.</p>
    <p class="frag">É o atrito dos pneus com o chão que faz essa aceleração para o centro. Em pista molhada, o atrito pode não bastar, e o carro <mark>sai pela tangente</mark>.</p>
   </div><div style="max-width:240px">''' + ROTATORIA + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Média vetorial", r"\(\vec v_m = \Delta \vec r / \Delta t\). Volta completa: zero."),
          ("Velocidade", "Sempre tangente à trajetória."),
          ("Aceleração", r"Muda o módulo ou a direção. Na curva: \(a_{cp} = v^2/R\), para o centro.")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"Velocidade média vetorial": (FIG["vm_vetorial"], "p")})
