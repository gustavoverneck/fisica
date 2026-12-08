from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "espectro-eletromagnetico"
SERIE = "2-serie"
TITULO = "Espectro eletromagnético"
DURACAO_MIN = 50
COBERTURA = """1 período (cerca de 48 min). Ondas eletromagnéticas (não precisam de meio, c = 3,0 × 10⁸ m/s, c = λf; Maxwell e Hertz),
faixas do espectro e usos (rádio, micro-ondas, infravermelho, visível de cerca de 400 a 700 nm, UV, raios X, gama),
radiação ionizante × não ionizante, cuidados (protetor solar, proteção em raio X), mitos (rádio é som; toda radiação é perigosa).
EM13CNT303FISb/ES, EM13CNT103 (2ª série · 3º tri, Ondas)."""
SCRIPTS = ["espectro.js"]

SIM = r'''<div data-espectro>
   <canvas class="card" style="width:100%;height:clamp(220px,40vh,330px)" data-es-cena aria-label="Espectro eletromagnético em faixa, com cursor de frequência e a luz visível ampliada"></canvas>
   <div class="cols" style="grid-template-columns:1.3fr 1fr;align-items:start;margin-top:.4em">
    <div><div class="ctrl"><label>Arraste para mudar a frequência</label><input type="range" min="4" max="20" step="0.1" value="8" data-es-f></div>
    <div class="btns"><button class="btn" data-es-ir="8">FM</button><button class="btn" data-es-ir="9.4">Micro-ondas</button><button class="btn" data-es-ir="13.5">Controle remoto</button><button class="btn" data-es-ir="14.74">Luz verde</button><button class="btn" data-es-ir="15.2">UV</button><button class="btn" data-es-ir="18">Raio X</button></div></div>
    <p class="pista-leitura" data-es-leitura></p>
   </div>
  </div>'''

TABELA = r'''<table class="compare" style="font-size:.74em">
 <thead><tr><th>Faixa</th><th>λ aproximado</th><th>Usos e exemplos</th></tr></thead>
 <tbody><tr><td>Rádio</td><td>de metros a quilômetros</td><td>rádio, TV, celular</td></tr>
 <tr><td>Micro-ondas</td><td>milímetros a dezenas de cm</td><td>forno (cerca de 12 cm), Wi-Fi, radar</td></tr>
 <tr><td>Infravermelho</td><td>micrômetros a 1 mm</td><td>controle remoto, câmera térmica</td></tr>
 <tr><td>Luz visível</td><td>cerca de 400 a 700 nm</td><td>visão: do violeta ao vermelho</td></tr>
 <tr><td>Ultravioleta</td><td>cerca de 10 a 400 nm</td><td>queimadura solar, esterilização</td></tr>
 <tr><td>Raios X</td><td>menos de 10 nm</td><td>radiografia, segurança em aeroportos</td></tr>
 <tr><td>Raios gama</td><td>menores ainda</td><td>radioterapia, núcleos radioativos</td></tr></tbody></table>
 <p class="frag" style="font-size:.78em">Os limites entre as faixas são aproximados: o espectro é contínuo.</p>'''

SLIDES = [
 capa("Física · 2ª série · Ondas", "Espectro<br>eletromagnético", "Rádio, Wi-Fi, luz e raio X: a mesma onda em frequências diferentes.",
      "EM13CNT303FISb/ES · EM13CNT103"),

 previsao("O que o sinal de Wi-Fi, a luz da lâmpada e o raio X do hospital têm em comum?",
          ["Nada: são coisas diferentes.", "São ondas eletromagnéticas; muda a frequência.", "São tipos de som.", "São todos radioativos."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['casa_ondas'] + '</span>'),

 conceito("Ondas eletromagnéticas",
          "São campos elétricos e magnéticos que oscilam juntos e se propagam, <mark>mesmo no vácuo</mark>. São produzidas por cargas elétricas que oscilam, como os elétrons numa antena.",
          ["No vácuo, todas viajam a cerca de \\(3{,}0\\times10^8\\) m/s: é a velocidade da luz.",
           "Maxwell previu essas ondas na década de 1860; Hertz as produziu e detectou em laboratório no fim da década de 1880.",
           "A luz é uma onda eletromagnética; rádio, micro-ondas e raio X também."],
          formula=("Velocidade da luz", r"\(c = \lambda \cdot f\)", [(r"\(c\)", r"\(3{,}0\times10^8\) m/s"), (r"\(\lambda\)", "comprimento de onda"), (r"\(f\)", "frequência")]),
          rotulo="Conceito: ondas eletromagnéticas"),

 livre("Simulação", "Passeando pelo espectro", SIM, rotulo="Simulação: espectro"),

 livre("As faixas", "Do rádio aos raios gama", TABELA, rotulo="Tabela das faixas do espectro"),

 exemplo("Forno e luz verde",
         r"<p>(1) O forno de micro-ondas usa cerca de 2,45 GHz. Qual é o λ? (2) A luz verde tem λ ≈ 550 nm. Qual é a frequência?</p>",
         [("Forno:", r"\(\lambda = c/f = 3{,}0\times10^8 / 2{,}45\times10^9 \approx 0{,}12\) m = 12 cm"),
          ("Luz verde:", r"\(f = c/\lambda = 3{,}0\times10^8 / 5{,}5\times10^{-7} \approx 5{,}5\times10^{14}\) Hz"),
          ("Comparação:", r"a luz verde oscila cerca de 200 mil vezes mais rápido que a micro-onda"),
          ("Leitura:", r"menor \(\lambda\), maior frequência; a velocidade é a mesma.")],
         rotulo="Exemplo resolvido: c = λf"),

 conceito("Ionizante ou não ionizante?",
          "Quanto maior a frequência, mais energia cada \"pacote\" de radiação leva.",
          ["A partir do <strong>ultravioleta</strong>, a radiação pode arrancar elétrons dos átomos (é <mark>ionizante</mark>) e danificar o DNA das células.",
           "Por isso: protetor solar contra o UV; avental de chumbo e doses pequenas nos exames de raio X.",
           "Rádio, micro-ondas, Wi-Fi e celular são <strong>não ionizantes</strong>: o efeito conhecido é aquecer, e há limites legais de exposição.",
           "O perigo depende da <strong>frequência</strong> e da <strong>dose</strong>, não só da palavra \"radiação\"."],
          rotulo="Conceito: radiação ionizante"),

 mitos([("Ondas de rádio são som.",
         "São ondas eletromagnéticas, a 300 mil km/s. O aparelho de rádio é que transforma o sinal em som no alto-falante."),
        ("Toda radiação é perigosa.",
         "A luz visível e o calor que sentimos são radiação. O risco depende da frequência e da quantidade.")]),

 pergunta("Mais frequência", "Qual destas ondas tem a maior frequência?",
          ["Rádio FM.", "Micro-ondas.", "Luz vermelha.", "Raio X."], 3,
          "Na ordem: rádio < micro-ondas < luz vermelha < raio X. Maior frequência, menor comprimento de onda."),

 livre("Voltando à aposta", "Todas são ondas eletromagnéticas",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Wi-Fi (micro-ondas), luz e raio X são o mesmo tipo de onda, com frequências muito diferentes.</p>
    <p class="frag">A diferença de frequência muda tudo: o que atravessa a parede, o que os nossos olhos percebem e o que pode danificar células.</p>
   </div><div style="max-width:240px">''' + FIGS['casa_ondas'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Onda EM", "Campos elétrico e magnético; propaga no vácuo a 3,0 × 10⁸ m/s."),
          ("Espectro", "Rádio, micro-ondas, IV, visível, UV, raio X, gama."),
          ("c = λf", "Maior frequência, menor comprimento de onda."),
          ("Cuidado", "UV, raio X e gama são ionizantes; o risco depende da dose.")]),
]
