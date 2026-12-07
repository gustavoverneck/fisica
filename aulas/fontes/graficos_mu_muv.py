from montar_aula import *

SLUG = "graficos-mu-muv"
SERIE = "1-serie"
TITULO = "Gráficos do MU e do MUV"
COBERTURA = """Leitura e construção de gráficos s × t, v × t e a × t (EM13CNT205FISb/ES: tabelas, gráficos e
relações matemáticas; EM13CNT301FISa/ES, EM13CNT204FISa/ES: MU e MUV). Inclinação = taxa de variação;
área sob v × t = deslocamento. Pré-requisitos: MU e Aceleração e MUV."""
SCRIPTS = ["graficos.js"]

def mini(pontos, cor="#2d5bff", eixo_y="s"):
    pts = " ".join(f"{40+x*28},{150-y*24}" for x, y in pontos)
    return f'''<svg class="illus" viewBox="0 0 220 180" role="img" aria-label="Gráfico {eixo_y} × t">
 <path d="M40 10V150H210" fill="none" stroke="#111" stroke-width="4"/>
 <polyline points="{pts}" fill="none" stroke="{cor}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
 <text x="14" y="24" font-size="18">{eixo_y}</text><text x="196" y="174" font-size="18">t</text></svg>'''

SIM = r'''<div class="graficos" data-graficos>
   <div class="btns">
    <button class="btn" data-historia="parado">Parado</button><button class="btn" data-historia="frente">MU para frente</button>
    <button class="btn" data-historia="tras">MU para trás</button><button class="btn" data-historia="acelera">Acelerando</button>
    <button class="btn" data-historia="freia">Freando</button>
    <button class="btn primary" data-g-play>▶ Iniciar</button><button class="btn" data-g-reset>↺</button>
   </div>
   <canvas class="card g-pista" data-g-pista aria-label="Carro na pista"></canvas>
   <div class="g-trio">
    <canvas class="card" data-g-s aria-label="Gráfico s × t"></canvas>
    <canvas class="card" data-g-v aria-label="Gráfico v × t, com a área pintada"></canvas>
    <canvas class="card" data-g-a aria-label="Gráfico a × t"></canvas>
   </div>
   <p class="pista-leitura" data-g-leitura style="margin:0"></p>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Cinemática", "Gráficos do<br>MU e do MUV", "Contar a história de um movimento com um desenho.",
      "EM13CNT205FISb/ES · EM13CNT301FISa/ES · EM13CNT204FISa/ES"),

 previsao("No gráfico s × t, uma reta que sobe. O que o carro faz?",
          ["Subindo uma ladeira.", "Andando para frente com velocidade constante.", "Acelerando.", "Parado."], 1,
          texto='<span style="display:block;max-width:170px">' + mini([(0, 0), (5.5, 5)]) + '</span>'),

 livre("Simulação", "Um movimento, três gráficos", SIM, rotulo="Simulação: gráficos ligados"),

 conceito("Posição × tempo: a inclinação é a velocidade",
          "No gráfico s × t, quanto mais <mark>inclinada</mark> a linha, mais rápido o corpo anda.",
          ["<strong>Reta</strong>: velocidade constante (MU). Subindo: para frente; descendo: para trás; horizontal: parado.",
           "<strong>Curva</strong>: a velocidade muda (MUV). A inclinação vai mudando.",
           r"A inclinação de uma reta é \(\dfrac{\Delta s}{\Delta t}\): a própria velocidade."],
          direita='<div class="cols" style="grid-template-columns:1fr 1fr;gap:.6em">' + mini([(0, 0), (5.5, 5)]) + mini([(0, 0), (1, .2), (2, .8), (3, 1.8), (4, 3.2), (5, 5)]) + '</div><p class="hint" style="text-align:center">reta: MU · curva: MUV</p>'),

 conceito("Velocidade × tempo: inclinação e área",
          "O gráfico v × t guarda <mark>duas informações</mark>:",
          [r"A <strong>inclinação</strong> é a aceleração: \(a = \dfrac{\Delta v}{\Delta t}\).",
           r"A <strong>área</strong> entre a linha e o eixo do tempo é o deslocamento: \(\Delta s = \text{área}\).",
           "Área abaixo do eixo conta como deslocamento <strong>negativo</strong> (para trás)."],
          formula=("No gráfico v × t", r"\(\Delta s = \text{área}\)", [(r"\(a\)", "inclinação da linha"), (r"\(\Delta s\)", "área sob a linha")],
                   "No MU, a área é um retângulo: \\(\\Delta s = v \\cdot \\Delta t\\).")),

 mitos([("O gráfico mostra o caminho do corpo: subiu no gráfico, subiu na ladeira.",
         "O gráfico <strong>não é a trajetória</strong>. Um carro andando numa rua plana pode ter um gráfico s × t que sobe."),
        ("No s × t, o ponto mais alto é o de maior velocidade.",
         "Altura no s × t é <strong>posição</strong>. Velocidade é a <strong>inclinação</strong>: um carro parado longe tem s alto e v = 0.")]),

 exemplo("Quanto o carro andou?",
         r"<p>Um carro parte do repouso e chega a <strong>20 m/s em 4 s</strong> (reta subindo). Depois, anda <strong>6 s</strong> a 20 m/s (reta horizontal).</p><span style='display:block;max-width:190px'>" + mini([(0, 0), (2, 5), (5.5, 5)], "#ff4f3a", "v") + "</span>",
         [("Aceleração (inclinação):", r"<span class='m'>\(a = \dfrac{20 - 0}{4} = 5\ \text{m/s}^2\)</span>"),
          ("Área do triângulo (0 a 4 s):", r"<span class='m'>\(\dfrac{4 \cdot 20}{2} = 40\ \text{m}\)</span>"),
          ("Área do retângulo (4 a 10 s):", r"<span class='m'>\(6 \cdot 20 = 120\ \text{m}\)</span>"),
          ("Resposta:", r"\(\Delta s = 40 + 120 = 160\ \text{m}\) em 10 s.")],
         rotulo="Exemplo resolvido: área sob o gráfico v × t"),

 pergunta("Qual é a história?", r"Num gráfico v × t, a velocidade começa em 10 m/s e cai em linha reta até zero, em 5 s. Que história ele conta?",
          ["Um carro freando até parar.", "Um carro parado.", "Um carro acelerando.", "Um carro dando ré."], 0,
          r"A velocidade diminui de modo constante até zero: é uma freada com \(a = -2\ \text{m/s}^2\). A área do triângulo dá a distância de frenagem: \(\tfrac{5 \cdot 10}{2} = 25\ \text{m}\)."),

 livre("Voltando à aposta", "Reta subindo não é ladeira",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> No gráfico s × t, uma reta subindo quer dizer que a posição aumenta sempre do mesmo tanto a cada segundo: o carro anda para frente com <strong>velocidade constante</strong>.</p>
    <p class="frag">O carro pode estar numa rua plana, numa ladeira ou numa curva: o gráfico conta como a <mark>posição muda com o tempo</mark>, não o formato do caminho.</p>
   </div><div class="card" style="padding:1em 1.2em"><p><strong>Desafio:</strong> desenhe no caderno o gráfico s × t de alguém que sai de casa, vai à padaria, fica parado comprando pão e volta.</p></div></div>''',
       rotulo="Voltando à aposta"),

 sintese([("s × t", "Inclinação = velocidade. Reta: MU. Curva: MUV. Horizontal: parado."),
          ("v × t", r"Inclinação = aceleração. Área = deslocamento \(\Delta s\)."),
          ("Cuidado", "Gráfico não é trajetória. No s × t, altura é posição, não velocidade.")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"Velocidade × tempo: inclinação e área": FIG["vt_area"]})
