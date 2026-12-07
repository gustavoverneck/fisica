from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "sistema-solar-mares"
SERIE = "2-serie"
TITULO = "Sistema Solar, eclipses e marés"
PERIODOS = 2
DURACAO_MIN = 95
PARTES = ["Sistema Solar, fases e eclipses", "Marés"]
COBERTURA = """Sequência de 2 períodos com pausa (a mesma geometria Sol–Terra–Lua explica fases, eclipses e marés).
Bloco 1: Sistema Solar em escala; fases da Lua (metade sempre iluminada; não é a sombra da Terra; vista do hemisfério sul);
eclipses solar e lunar; inclinação de cerca de 5° da órbita lunar (eclipses não todo mês).
Bloco 2: marés: atração diferencial da Lua, dois bojos, duas marés altas por cerca de 24 h 50 min; sizígia e quadratura;
efeito do Sol cerca de metade do da Lua (NOAA). EM13CNT204, EM13CNT209FIS/ES, EM13CNT302 (2ª série · 1º tri)."""
SCRIPTS = ["lua.js", "mares.js"]

SIM_LUA = r'''<div class="sim-ep" data-lua>
   <canvas class="card cena" style="height:clamp(280px,58vh,440px)" data-lu-cena aria-label="Sol, Terra e Lua vistos de cima, com a fase da Lua vista do Brasil e a vista de lado"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-lu-play>❚❚ Pausar</button><button class="btn" data-lu-passo>Avançar uma fase</button></div>
    <div class="ctrl"><label>Direção da linha dos nós <output data-lu-o-no>0°</output></label><input type="range" min="0" max="180" step="15" value="0" data-lu-no></div>
    <p class="pista-leitura" data-lu-leitura></p>
    <p class="hint">A linha dos nós muda de direção ao longo do ano. Gire-a até a Lua nova ou cheia cruzar o plano: aí há eclipse. Distâncias fora de escala.</p>
   </div>
  </div>'''

SIM_MARES = r'''<div class="sim-ep" data-mares>
   <canvas class="card cena" style="height:clamp(220px,44vh,360px)" data-ma-cena aria-label="Terra com os dois bojos de água das marés, a Lua e o Sol"></canvas>
   <div>
    <div class="ctrl"><label>Ângulo entre Lua e Sol <output data-ma-o-lua>0°</output></label><input type="range" min="0" max="180" step="15" value="0" data-ma-lua></div>
    <div class="btns"><button class="btn primary" data-ma-play>❚❚ Pausar</button></div>
    <p class="pista-leitura" data-ma-leitura></p>
    <canvas class="card graf" data-ma-graf aria-label="Nível da água na cidade ao longo de dois dias"></canvas>
    <p class="hint">Bojos exagerados e fora de escala. 0° ou 180°: Lua nova ou cheia. 90°: quartos.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 2ª série · Gravitação", "Sistema Solar,<br>eclipses e marés", "Sol, Terra e Lua em movimento.",
      "EM13CNT204 · EM13CNT209FIS/ES · EM13CNT302"),

 # ---------- Bloco 1 ----------
 previsao("Por que a Lua muda de forma ao longo do mês?",
          ["A sombra da Terra cobre parte dela.", "Vemos partes diferentes da sua metade iluminada pelo Sol.", "Nuvens a escondem.", "Ela muda de tamanho."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['lua_fases_banner'] + '</span>'),

 conceito("O Sistema Solar em escala",
          "O Sol concentra mais de 99% da massa do Sistema Solar. Os oito planetas giram em torno dele, quase no mesmo plano.",
          ["Se o Sol fosse uma bola de <strong>1 m</strong>, a Terra seria uma bolinha de <strong>9 mm</strong> a <strong>107 m</strong> de distância.",
           "Nessa escala, a Lua teria 2,5 mm e ficaria a 28 cm da Terra.",
           "Os desenhos dos livros (e as nossas simulações) nunca estão em escala: não caberiam na página."],
          direita=FIGS['escala_sol'], rotulo="Conceito: Sistema Solar em escala"),

 conceito("As fases da Lua",
          "A Lua não tem luz própria. O Sol ilumina sempre <mark>metade</mark> dela. Conforme ela gira em volta da Terra, vemos uma parte maior ou menor dessa metade.",
          ["<strong>Nova</strong>: a Lua está entre a Terra e o Sol; a face iluminada está de costas para nós.",
           "<strong>Cheia</strong>: a Terra está entre o Sol e a Lua (quase alinhados); vemos toda a face iluminada.",
           "Um ciclo de fases dura cerca de <strong>29,5 dias</strong>.",
           "No hemisfério sul, a Lua crescente aparece como um \"C\"."]),

 livre("Simulação", "Fases e eclipses", SIM_LUA, rotulo="Simulação: fases da Lua e eclipses"),

 conceito("Eclipses",
          "Um eclipse acontece quando Sol, Terra e Lua ficam <mark>alinhados</mark> e uma sombra cai sobre o outro corpo.",
          ["<strong>Eclipse solar</strong>: a Lua (nova) passa entre o Sol e a Terra; a sombra da Lua cai sobre uma faixa da Terra.",
           "<strong>Eclipse lunar</strong>: a Terra fica entre o Sol e a Lua (cheia); a Lua entra na sombra da Terra e fica avermelhada.",
           "A órbita da Lua é inclinada cerca de 5°: na maioria dos meses, a Lua nova ou cheia passa acima ou abaixo do alinhamento."],
          direita=FIGS['eclipses'], rotulo="Conceito: eclipses"),

 mitos([("As fases da Lua são causadas pela sombra da Terra.",
         "As fases vêm do <strong>ângulo</strong> de onde vemos a metade iluminada. A sombra da Terra só aparece no eclipse lunar, e só na Lua cheia."),
        ("Se a Lua gira em volta da Terra todo mês, deveria haver eclipse todo mês.",
         "Por causa da inclinação de cerca de 5°, só há eclipse quando a Lua nova ou cheia coincide com a passagem dela pelo plano da órbita da Terra.")]),

 pergunta("Qual fase?", "Um eclipse lunar só pode acontecer em qual fase da Lua?",
          ["Nova.", "Quarto crescente.", "Cheia.", "Quarto minguante."], 2,
          "No eclipse lunar, a Terra fica entre o Sol e a Lua: é justamente a configuração da Lua cheia."),

 livre("Voltando à aposta", "Vemos partes da metade iluminada",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> O Sol sempre ilumina metade da Lua. Ao longo do mês, a Lua muda de posição em volta da Terra, e vemos uma parte maior ou menor dessa metade.</p>
    <p class="frag">Se fosse a sombra da Terra, a Lua minguante teria a borda da sombra curva para o lado errado, e as fases só ocorreriam na Lua cheia. Experimente com uma bola e uma lanterna.</p>
   </div><div style="max-width:250px">''' + FIGS['lua_fases_banner'] + '</div></div>', rotulo="Voltando à aposta do bloco 1"),

 sintese([("Fases", "Vemos partes diferentes da metade da Lua iluminada pelo Sol; ciclo de 29,5 dias."),
          ("Eclipses", "Solar na Lua nova; lunar na Lua cheia; nem todo mês, pela inclinação de 5°.")], titulo="Fechando o bloco 1"),

 # ---------- Bloco 2 ----------
 pausa("Marés", "Objetivo: explicar por que há duas marés altas por dia e por que elas são maiores na Lua nova e na cheia.",
       "Lua nova e cheia: Sol, Terra e Lua quase alinhados. Gravidade diminui com a distância (inverso do quadrado)."),

 previsao("Numa praia comum, quantas marés altas ocorrem, em média, por dia?",
          ["Uma, quando a Lua está no céu.", "Duas.", "Quatro.", "Nenhuma: maré só existe na Lua cheia."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['praia_mare'] + '</span>'),

 conceito("Por que existem marés?",
          "A Lua atrai toda a Terra, mas a atração <mark>diminui com a distância</mark>: o oceano do lado da Lua é puxado mais que o centro da Terra, e o centro mais que o oceano do lado oposto.",
          ["Resultado: <strong>dois bojos</strong> de água, um voltado para a Lua e outro do lado oposto.",
           "A Terra gira por baixo desses bojos: cada lugar passa por <strong>duas marés altas e duas baixas</strong> a cada cerca de <strong>24 h 50 min</strong>.",
           "Os 50 min a mais vêm do movimento da Lua na órbita: por isso a maré atrasa um pouco a cada dia."]),

 livre("Simulação", "Os bojos de água", SIM_MARES, rotulo="Simulação: marés"),

 conceito("Sizígia e quadratura",
          "O Sol também produz marés, com efeito de cerca de <mark>metade</mark> do efeito da Lua (o Sol é muito mais massivo, mas está muito mais longe).",
          ["<strong>Sizígia</strong> (Lua nova ou cheia): Sol e Lua alinhados, efeitos somados: marés de <strong>maior amplitude</strong> (marés vivas).",
           "<strong>Quadratura</strong> (quartos crescente e minguante): efeitos em ângulo reto: marés de <strong>menor amplitude</strong> (marés mortas).",
           "A forma do litoral e do fundo do mar muda muito a altura real da maré em cada lugar."]),

 mitos([("A maré alta só acontece do lado da Terra virado para a Lua.",
         "Há maré alta também do lado <strong>oposto</strong>: ali a água é menos puxada que o centro da Terra e \"fica para trás\"."),
        ("A Lua só influencia as marés na Lua cheia.",
         "A Lua causa marés todos os dias. Na cheia e na nova, o Sol soma o seu efeito e a amplitude fica maior.")]),

 exemplo("Prevendo a próxima maré",
         r"<p>Numa praia, a maré alta de hoje foi às <strong>6h00</strong>. Use o intervalo médio de <strong>12 h 25 min</strong> entre marés altas.</p>",
         [("Próxima maré alta:", r"6h00 + 12 h 25 min = <strong>18h25</strong>"),
          ("A seguinte:", r"18h25 + 12 h 25 min = <strong>6h50</strong> de amanhã"),
          ("Maré baixa entre elas:", r"cerca de 6 h 12 min depois de cada alta: por volta de 12h12"),
          ("Leitura:", r"a cada dia, as marés chegam cerca de 50 min mais tarde.")],
         rotulo="Exemplo resolvido: horários das marés"),

 pergunta("Pescaria na lua cheia", "Pescadores dizem que, na Lua cheia, a maré \"enche e seca mais\". Isso faz sentido?",
          ["Não: a Lua cheia não influencia as marés.", "Sim: Sol e Lua alinhados somam seus efeitos.", "Sim: a Lua cheia fica mais perto da Terra.", "Não: isso só vale na Lua nova."], 1,
          "Na Lua cheia e na nova, os efeitos se somam (sizígia): marés vivas."),

 livre("Voltando à aposta", "Duas marés altas por dia",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Há dois bojos de água, um de cada lado da Terra. Girando por baixo deles, cada praia passa por duas marés altas a cada cerca de 24 h 50 min.</p>
    <p class="frag">Em alguns lugares, a forma da costa faz a maré ser diferente (até uma por dia), mas na maior parte do litoral brasileiro são duas.</p>
   </div><div style="max-width:250px">''' + FIGS['praia_mare'] + '</div></div>', rotulo="Voltando à aposta do bloco 2"),

 sintese([("Fases e eclipses", "Metade da Lua sempre iluminada; eclipses só com alinhamento no plano."),
          ("Marés", "Atração diferencial da Lua: dois bojos, duas marés altas por dia."),
          ("Sizígia", "Lua nova ou cheia: Sol e Lua somam efeitos, marés maiores.")]),
]
