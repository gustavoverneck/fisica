from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "satelites"
SERIE = "2-serie"
TITULO = "Satélites, órbitas e velocidade de escape"
COBERTURA = """1 período (cerca de 48 min). Velocidade orbital (gravidade como força centrípeta, v = √(GM/r), sem depender da
massa do satélite), relação altitude × velocidade × período, satélites reais (estação espacial ≈ 400 km; GPS ≈ 20 200 km,
2 voltas por dia; geoestacionário ≈ 35 786 km, 1 volta por dia sideral) e velocidade de escape (≈ 11,2 km/s).
EM13CNT204, EM13CNT209FIS/ES, EM13CNT302 (2ª série · 1º tri). Pré-requisito: Gravitação universal."""
SCRIPTS = ["orbita.js"]

SIM = r'''<div class="sim-ep" data-orbita>
   <canvas class="card cena" style="height:clamp(260px,56vh,420px)" data-or-cena aria-label="Terra e um satélite em órbita circular, em escala"></canvas>
   <div>
    <div class="ctrl"><label>Altitude <output data-or-o-h>400 km</output></label><input type="range" min="0" max="100" step="1" value="20" data-or-h></div>
    <div class="btns"><button class="btn" data-or-pre="400">Estação espacial</button><button class="btn" data-or-pre="20200">GPS</button><button class="btn" data-or-pre="35786">Geoestacionário</button></div>
    <p class="pista-leitura" data-or-leitura></p>
    <p class="hint">Animação acelerada: cada volta dura 6 s na tela, qualquer que seja o período.</p>
   </div>
  </div>'''

TABELA = r'''<table class="compare" style="font-size:.78em">
 <thead><tr><th>Satélite</th><th>Altitude</th><th>Velocidade</th><th>Período</th></tr></thead>
 <tbody><tr><td>Estação espacial</td><td>≈ 400 km</td><td>7,7 km/s</td><td>≈ 92 min</td></tr>
 <tr><td>GPS</td><td>≈ 20 200 km</td><td>3,9 km/s</td><td>≈ 12 h</td></tr>
 <tr><td>Geoestacionário</td><td>≈ 35 786 km</td><td>3,1 km/s</td><td>23 h 56 min</td></tr>
 <tr><td>Lua</td><td>≈ 384 000 km</td><td>1,0 km/s</td><td>≈ 27 dias</td></tr></tbody></table>'''

SLIDES = [
 capa("Física · 2ª série · Gravitação", "Satélites, órbitas e<br>velocidade de escape", "Do GPS à TV por antena: física em órbita.",
      "EM13CNT204 · EM13CNT209FIS/ES · EM13CNT302"),

 previsao("Dois satélites na mesma altura, um de 100 kg e outro de 5 000 kg. Qual precisa de mais velocidade?",
          ["O de 5 000 kg.", "O de 100 kg.", "Os dois precisam da mesma velocidade.", "Depende do formato."], 2,
          texto='<span style="display:block;max-width:220px">' + FIGS["dois_satelites"] + '</span>'),

 conceito("Velocidade para ficar em órbita",
          "Numa órbita circular, a <mark>gravidade faz o papel de força centrípeta</mark>:",
          [r"\(G\dfrac{M m}{r^2} = \dfrac{m v^2}{r}\): a massa \(m\) do satélite aparece dos dois lados e se cancela.",
           "Mais perto da Terra, a gravidade é mais forte e a velocidade precisa ser maior.",
           "Não é preciso motor ligado: como no canhão de Newton, o satélite cai o tempo todo em volta da Terra."],
          formula=("Velocidade orbital", r"\(v = \sqrt{\dfrac{G M}{r}}\)", [(r"\(M\)", "massa da Terra"), (r"\(r\)", "raio da órbita = R + altitude")])),

 livre("Simulação", "Escolha a altitude", SIM, rotulo="Simulação: altitude, velocidade e período"),

 livre("Satélites reais", "Quanto mais alto, mais devagar", '<div class="cols"><div>' + TABELA + r'''<p class="hint" style="margin-top:.3em">Valores aproximados; fontes no material do professor.</p></div><div>
   <p>Subindo, a velocidade diminui e o caminho aumenta: o <strong>período cresce</strong> (3ª lei de Kepler).</p>
   <p class="frag">A <mark>23 h 56 min</mark>, o satélite acompanha a rotação da Terra. Sobre o equador, ele parece parado no céu: é o <strong>geoestacionário</strong>, usado em TV por antena e meteorologia.</p></div></div>''',
       rotulo="Tabela: satélites reais"),

 mitos([("Os astronautas flutuam porque lá não há gravidade.",
         "A 400 km, a gravidade é cerca de 89% da daqui. Eles flutuam porque estão em <strong>queda livre</strong> junto com a estação."),
        ("Satélite precisa de motor ligado para não cair.",
         "Uma vez em órbita, ele segue sozinho. Os motores só corrigem pequenos desvios, como o freio causado por restos de atmosfera.")]),

 conceito("Velocidade de escape",
          "Com velocidade suficiente, um objeto lançado da superfície <mark>não volta mais</mark>: sua energia cinética vence toda a energia potencial gravitacional.",
          ["Para a Terra, sem contar o ar: cerca de 11,2 km/s.",
           "Também não depende da massa do objeto.",
           "É \\(\\sqrt{2}\\) vezes a velocidade de órbita rasante (cerca de 7,9 km/s)."],
          formula=("Velocidade de escape", r"\(v_{esc} = \sqrt{\dfrac{2\,G M}{R}}\)", [(r"\(R\)", "raio do planeta"), (r"\(v_{esc}\)", "≈ 11,2 km/s na Terra")])),

 exemplo("A volta da estação espacial",
         r"<p>A estação espacial orbita a cerca de <strong>400 km</strong> de altitude: \(r \approx 6{,}77 \times 10^{6}\ \text{m}\). Use \(GM = 3{,}99 \times 10^{14}\ \text{m}^3/\text{s}^2\).</p>",
         [("Velocidade:", r"<span class='m'>\(v = \sqrt{\dfrac{3{,}99 \times 10^{14}}{6{,}77 \times 10^{6}}} \approx 7{,}7 \times 10^{3}\ \text{m/s}\)</span>"),
          ("Período:", r"<span class='m'>\(T = \dfrac{2\pi r}{v} \approx \dfrac{4{,}25 \times 10^{7}}{7{,}7 \times 10^{3}} \approx 5{,}5 \times 10^{3}\ \text{s} \approx 92\ \text{min}\)</span>"),
          ("Leitura:", r"cerca de 16 voltas por dia: 16 \"amanheceres\" para os astronautas.")],
         rotulo="Exemplo resolvido: órbita da estação espacial"),

 pergunta("Parado no céu", "Por que a antena parabólica de TV fica sempre apontada para o mesmo ponto do céu?",
          ["Porque o satélite está parado no espaço.", "Porque o satélite gira junto com a Terra, uma volta por dia, sobre o equador.", "Porque o satélite está muito perto.", "Porque o sinal faz curva."], 1,
          "O satélite geoestacionário se move a cerca de 3,1 km/s, mas com o mesmo período de rotação da Terra: visto daqui, parece parado."),

 livre("Voltando à aposta", "A mesma velocidade",
       r'''<div class="cols"><div>
    <p><strong>Resposta: C.</strong> Em \(v = \sqrt{GM/r}\) não aparece a massa do satélite. Mais massa significa mais força da gravidade, mas também mais inércia: os efeitos se compensam.</p>
    <p class="frag">É a mesma razão pela qual, sem ar, uma bola leve e uma pesada caem juntas.</p>
   </div><div style="max-width:260px">''' + FIGS['antena_tv'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Órbita", r"Gravidade = centrípeta: \(v = \sqrt{GM/r}\), sem depender da massa do satélite."),
          ("Altitude", "Mais alto: mais devagar e período maior. Geoestacionário: 1 volta por dia."),
          ("Escape", r"\(v_{esc} = \sqrt{2GM/R} \approx 11{,}2\ \text{km/s}\) na Terra.")]),
]
