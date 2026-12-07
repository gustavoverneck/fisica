from montar_aula import *

SLUG = "forca-atrito"
SERIE = "1-serie"
TITULO = "Força de atrito"
COBERTURA = """Atrito de deslizamento: estático (de zero até μe·N) e cinético (μc·N), com μc < μe; atrito
contrário ao deslizamento ou à tendência; papel útil do atrito (andar, frear) (EM13CNT303FISa/ES,
EM13CNT205FISb/ES). Pré-requisitos: Leis de Newton; Peso e normal."""
SCRIPTS = ["forcas.js"]

ARMARIO = '''<svg class="illus" viewBox="0 0 230 180" role="img" aria-label="Pessoa empurrando um armário pesado">
 <path d="M0 160H230" stroke="#111" stroke-width="5"/>
 <rect x="110" y="40" width="90" height="120" fill="#c9b79c" stroke="#111" stroke-width="4"/><path d="M155 40v120" stroke="#111" stroke-width="3"/>
 <circle cx="146" cy="100" r="4" fill="#111"/><circle cx="164" cy="100" r="4" fill="#111"/>
 <g stroke="#111" stroke-width="4" fill="#9fd4ff"><circle cx="58" cy="58" r="13"/><path d="M60 72 L82 108" fill="none"/><path d="M76 96 L108 86 M74 90 L108 72" fill="none"/><path d="M82 108 L60 160 M82 108 L96 160" fill="none"/></g>
 <path d="M205 100h20" stroke="#111" stroke-width="5"/><path d="M230 100l-9-6v12z"/></svg>'''

SIM = r'''<div class="forcas com-graf" data-forcas data-atrito-ligado data-mue="0,4" data-muc="0,3">
   <canvas class="card" data-f-cena aria-label="Bloco no chão com atrito e as setas das forças"></canvas>
   <div>
    <div class="ctrl"><label>Força aplicada F <output data-f-o-F>0 N</output></label><input type="range" min="0" max="40" step="2" value="0" data-f-F></div>
    <div class="ctrl"><label>Massa <output data-f-o-m>5 kg</output></label><input type="range" min="1" max="10" step="1" value="5" data-f-m></div>
    <div class="btns"><button class="btn" data-f-zero>Soltar (F = 0)</button><button class="btn" data-f-atrito>Atrito</button><button class="btn" data-f-reset>↺</button></div>
    <p class="pista-leitura" data-f-leitura></p>
    <canvas class="card" data-f-graf aria-label="Gráfico do atrito em função da força aplicada"></canvas>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Dinâmica", "Força de atrito", "A força que atrapalha e que nos deixa andar.",
      "EM13CNT303FISa/ES · EM13CNT205FISb/ES"),

 previsao("O armário enfim começou a deslizar. Para mantê-lo andando, você precisa de:",
          ["Mais força que antes.", "A mesma força.", "Menos força.", "Nenhuma força."], 2,
          texto='<span style="display:block;max-width:180px">' + ARMARIO + '</span>'),

 conceito("O que é o atrito?",
          "Atrito é uma força de contato <mark>paralela à superfície</mark>, que se opõe ao deslizamento (ou à tendência de deslizar).",
          ["Vem das irregularidades e da \"grudação\" microscópica entre as superfícies.",
           "Depende dos materiais (borracha no asfalto: muito; gelo: pouco) e de quão forte as superfícies se apertam: a <strong>normal</strong>.",
           "Sem atrito, não dá para andar, frear ou segurar um copo."],
          direita='''<svg class="illus" viewBox="0 0 240 150" role="img" aria-label="Superfícies ásperas vistas de perto"><path d="M10 70 l15 -15 l12 18 l14 -22 l12 16 l16 -14 l12 20 l15 -18 l14 16 l16 -20 l14 18 l15 -14 l14 18 l16 -16 l15 14 L230 20 H10z" fill="#ffd23f" stroke="#111" stroke-width="4"/><path d="M10 90 l14 14 l14 -16 l15 20 l13 -14 l16 16 l14 -18 l15 14 l14 -12 l16 18 l13 -16 l16 14 l14 -18 l15 16 l16 -12 L230 140 H10z" fill="#c9b79c" stroke="#111" stroke-width="4"/><text x="70" y="86" font-size="14" font-weight="800">visto de muito perto</text></svg>'''),

 livre("Simulação", "Empurrando cada vez mais forte", SIM, rotulo="Simulação: atrito estático e cinético"),

 conceito("Estático e cinético",
          "Parado: atrito <strong>estático</strong>, que se ajusta até um limite. Deslizando: atrito <strong>cinético</strong>, um pouco menor.",
          [r"Estático: \(0 \le F_{at} \le \mu_e N\).",
           r"Cinético: \(F_{at} = \mu_c N\), com \(\mu_c < \mu_e\)."],
          formula=("Atrito máximo e cinético", r"\(F_{at,máx} = \mu_e N \qquad F_{at,c} = \mu_c N\)", [(r"\(\mu_e, \mu_c\)", "coeficientes (sem unidade; dependem dos materiais)"), (r"\(N\)", "força normal, em N")],
                   "No chão horizontal, sem outras forças verticais: \\(N = P = m g\\).")),

 mitos([("O atrito só atrapalha.",
         "Para andar, o pé empurra o chão para trás e o <strong>atrito</strong> empurra você para frente. Freios e pneus funcionam graças a ele."),
        ("Corpo parado com uma força puxando: o atrito vale sempre μ·N.",
         "Parado, o atrito vale <strong>o que for preciso</strong> para equilibrar. μe·N é só o máximo.")]),

 exemplo("Arrastando a caixa de livros",
         r"<p>Uma caixa de <strong>40 kg</strong> está no chão (\(g = 10\ \text{m/s}^2\)), com \(\mu_e = 0{,}5\) e \(\mu_c = 0{,}3\).</p>",
         [("Normal:", r"<span class='m'>\(N = P = 40 \cdot 10 = 400\ \text{N}\)</span>"),
          ("Para começar a mover:", r"<span class='m'>\(F > \mu_e N = 0{,}5 \cdot 400 = 200\ \text{N}\)</span>"),
          ("Deslizando, o atrito vale:", r"<span class='m'>\(\mu_c N = 0{,}3 \cdot 400 = 120\ \text{N}\)</span>"),
          ("Empurrando com 150 N, já em movimento:", r"\(a = \dfrac{150 - 120}{40} = 0{,}75\ \text{m/s}^2\)")],
         rotulo="Exemplo resolvido: atrito estático e cinético"),

 pergunta("Ela se mexe?", r"Uma caixa de 10 kg está parada no chão, com \(\mu_e = 0{,}4\). Você a empurra com 30 N. O que acontece?",
          ["Desliza, com atrito de 40 N.", "Fica parada, com atrito de 30 N.", "Fica parada, com atrito de 40 N.", "Desliza, sem atrito."], 1,
          r"O atrito máximo é \(0{,}4 \cdot 100 = 40\ \text{N}\). Como 30 N < 40 N, a caixa fica parada, e o atrito estático vale só 30 N: o suficiente para equilibrar."),

 livre("Voltando à aposta", "Depois que desliza, fica mais fácil",
       r'''<div class="cols"><div>
    <p><strong>Resposta: C.</strong> Para tirar do lugar, é preciso vencer o atrito estático máximo, \(\mu_e N\). Andando, basta equilibrar o cinético, \(\mu_c N\), que é menor.</p>
    <p class="frag">É por isso que o freio ABS evita travar as rodas: a roda girando sem deslizar usa o atrito <mark>estático</mark>, maior, e o carro para em menos espaço.</p>
   </div><div style="max-width:220px">''' + ARMARIO + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Atrito", "Paralelo à superfície, contra o deslizamento. Depende dos materiais e da normal."),
          ("Estático", r"Ajusta-se de 0 até \(\mu_e N\). Corpo parado."),
          ("Cinético", r"\(\mu_c N\), menor que o estático máximo. Corpo deslizando.")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"Estático e cinético": (FIG["atrito_grafico"], "pp")})
