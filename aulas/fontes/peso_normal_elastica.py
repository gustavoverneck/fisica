from montar_aula import *

SLUG = "peso-normal-elastica"
SERIE = "1-serie"
TITULO = "Peso, normal e força elástica"
COBERTURA = """Peso (P = m·g) e diferença entre massa e peso; força normal (apoio, perpendicular à superfície,
não é reação do peso); força elástica e lei de Hooke (F = k·x), com dinamômetro (EM13CNT303FISa/ES,
EM13CNT205FISb/ES). Elevador como aplicação da 2ª lei, só na pergunta.
Pré-requisito: Força e as Leis de Newton (partes 1 e 2)."""
SCRIPTS = ["mola.js"]

LUA = '''<svg class="illus" viewBox="0 0 240 170" role="img" aria-label="Astronauta na Terra e na Lua">
 <rect width="240" height="170" fill="#1b1f3b"/><circle cx="60" cy="210" r="90" fill="#7ccf6a" stroke="#111" stroke-width="4"/><circle cx="185" cy="205" r="70" fill="#ccc" stroke="#111" stroke-width="4"/>
 <circle cx="170" cy="150" r="7" fill="#999"/><circle cx="200" cy="165" r="5" fill="#999"/>
 <g stroke="#111" stroke-width="3"><circle cx="60" cy="88" r="11" fill="#fff"/><rect x="50" y="99" width="20" height="24" fill="#fff"/><circle cx="185" cy="98" r="11" fill="#fff"/><rect x="175" y="109" width="20" height="24" fill="#fff"/></g>
 <text x="22" y="30" font-size="16" font-weight="800" fill="#fff">Terra</text><text x="160" y="30" font-size="16" font-weight="800" fill="#fff">Lua</text>
 <text x="88" y="66" font-size="22" font-weight="800" fill="#ffd23f">?</text></svg>'''

LIVRO = '''<svg class="illus" viewBox="0 0 220 180" role="img" aria-label="Livro sobre a mesa com peso e normal">
 <rect x="20" y="110" width="180" height="14" fill="#c9b79c" stroke="#111" stroke-width="4"/><path d="M40 124v50M180 124v50" stroke="#111" stroke-width="6"/>
 <rect x="70" y="84" width="80" height="26" fill="#2d5bff" stroke="#111" stroke-width="4"/>
 <path d="M95 97v52" stroke="#111" stroke-width="6"/><path d="M95 162l-9-15h18z"/><path d="M125 97V45" stroke="#111" stroke-width="6"/><path d="M125 32l-9 15h18z"/>
 <text x="72" y="156" font-size="20" font-weight="800">P</text><text x="134" y="52" font-size="20" font-weight="800">N</text></svg>'''

SIM = r'''<div class="mola" data-mola>
   <canvas class="card" data-m-cena aria-label="Mola com uma massa pendurada e régua em centímetros"></canvas>
   <div>
    <div class="ctrl"><label>Massa pendurada <output data-m-o-massa>200 g</output></label><input type="range" min="0" max="500" step="50" value="200" data-m-massa></div>
    <div class="btns"><button class="btn" data-m-k="10">Mola mole (10 N/m)</button><button class="btn primary" data-m-k="25">Média (25 N/m)</button><button class="btn" data-m-k="50">Dura (50 N/m)</button></div>
    <div class="btns"><button class="btn primary" data-m-g="10">Terra</button><button class="btn" data-m-g="1.6">Lua</button><button class="btn" data-m-g="3.7">Marte</button><button class="btn" data-m-limpa>Limpar gráfico</button></div>
    <p class="pista-leitura" data-m-leitura></p>
    <canvas class="card" data-m-graf aria-label="Gráfico força por deformação"></canvas>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Dinâmica", "Peso, normal e<br>força elástica", "As forças que aparecem em quase todo problema.",
      "EM13CNT303FISa/ES · EM13CNT205FISb/ES"),

 previsao("Um astronauta de 70 kg vai da Terra para a Lua. O que muda?",
          ["A massa diminui.", "O peso diminui; a massa não muda.", "Massa e peso diminuem.", "Nada muda."], 1,
          texto='<span style="display:block;max-width:200px">' + LUA + '</span>'),

 conceito("Peso não é massa",
          "<strong>Massa</strong> é quanto de matéria (e de inércia) o corpo tem, em kg. <strong>Peso</strong> é a <mark>força</mark> com que um planeta puxa o corpo, em N.",
          ["A massa é a mesma em qualquer lugar.",
           r"O peso depende da gravidade do lugar: \(g\) na Terra \(\approx 10\ \text{m/s}^2\); na Lua \(\approx 1{,}6\ \text{m/s}^2\).",
           "O peso aponta para o centro do planeta (para baixo)."],
          formula=("Peso", r"\(P = m \cdot g\)", [(r"\(P\)", "peso, em N"), (r"\(m\)", "massa, em kg"), (r"\(g\)", "aceleração da gravidade, em m/s²")],
                   "Na Terra, 1 kg pesa cerca de 10 N.")),

 conceito("Força normal: a força do apoio",
          "Quando um corpo se apoia numa superfície, ela empurra o corpo de volta: é a <mark>normal</mark>, sempre perpendicular à superfície.",
          ["Livro parado na mesa: a normal equilibra o peso, \\(N = P\\).",
           "Mas <strong>não são par de ação e reação</strong>: agem no mesmo corpo e vêm de interações diferentes (Terra e mesa).",
           "A normal pode ser maior ou menor que o peso: num elevador acelerando, por exemplo."],
          direita=LIVRO),

 mitos([("A balança mede o meu peso em quilogramas.",
         "A balança mede a força com que você a aperta (a normal) e a converte em kg supondo \\(g\\) da Terra. Na Lua, ela marcaria bem menos."),
        ("A normal é a reação do peso.",
         "A reação do peso é <strong>você puxando a Terra</strong>. A reação da normal é <strong>você empurrando o chão</strong>.")]),

 livre("Simulação", "Pendurando massas numa mola", SIM, rotulo="Simulação: mola e lei de Hooke"),

 conceito("Força elástica: a lei de Hooke",
          "Uma mola esticada (ou comprimida) faz força para <mark>voltar ao tamanho natural</mark>. Quanto mais deformada, maior a força.",
          ["A força é proporcional à deformação: o gráfico F × x é uma reta.",
           "Molas duras têm \\(k\\) grande; molas moles, \\(k\\) pequeno.",
           "O <strong>dinamômetro</strong> mede forças assim: pela deformação de uma mola."],
          formula=("Lei de Hooke", r"\(F_{el} = k \cdot x\)", [(r"\(k\)", "constante elástica, em N/m"), (r"\(x\)", "deformação, em m")],
                   "Vale enquanto a mola não é esticada demais (sem deformar de vez).")),

 exemplo("Quanto a mola estica?",
         r"<p>Uma mola de constante <strong>200 N/m</strong> está presa no teto. Penduramos nela um saco de <strong>1,5 kg</strong> (\(g = 10\ \text{m/s}^2\)). Quanto ela estica?</p>",
         [("Peso do saco:", r"<span class='m'>\(P = 1{,}5 \cdot 10 = 15\ \text{N}\)</span>"),
          ("Equilíbrio:", r"a força elástica iguala o peso: \(k \cdot x = P\)."),
          ("Deformação:", r"<span class='m'>\(x = \dfrac{15}{200} = 0{,}075\ \text{m} = 7{,}5\ \text{cm}\)</span>")],
         rotulo="Exemplo resolvido: lei de Hooke"),

 pergunta("A balança no elevador", "Você está sobre uma balança dentro de um elevador que começa a subir, acelerando. Comparada com o elevador parado, a balança marca:",
          ["Mais.", "Menos.", "O mesmo.", "Zero."], 0,
          r"Para você acelerar para cima, a resultante tem de apontar para cima: \(N - P = m \cdot a\), então \(N > P\). A balança mede a normal, por isso marca mais."),

 livre("Voltando à aposta", "Na Lua, o peso diminui",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> A massa continua 70 kg. O peso cai de \(70 \cdot 10 = 700\ \text{N}\) para \(70 \cdot 1{,}6 = 112\ \text{N}\).</p>
    <p class="frag">Por isso os astronautas pulam alto na Lua. Mas empurrar um objeto pesado de lado continua difícil: a <mark>inércia depende da massa</mark>, que não mudou.</p>
   </div><div style="max-width:230px">''' + LUA + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Peso", r"\(P = m \cdot g\), em N. Massa (kg) não muda de lugar para lugar."),
          ("Normal", "Força do apoio, perpendicular à superfície. Não é a reação do peso."),
          ("Elástica", r"\(F_{el} = k \cdot x\). Gráfico F × x: reta pela origem.")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"Peso não é massa": FIG["peso_massa"], "Força elástica: a lei de Hooke": (FIG["hooke"], "p")})
