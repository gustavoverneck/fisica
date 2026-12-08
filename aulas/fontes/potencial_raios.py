from montar_aula import *
from figuras_3serie import FIG as FIGS

SLUG = "potencial-descargas-atmosfericas"
SERIE = "3-serie"
TITULO = "Potencial elétrico e descargas atmosféricas"
DURACAO_MIN = 52
COBERTURA = """1 período (cerca de 52 min). Potencial elétrico (V = Ep/q, volt = J/C; carga puntiforme V = kQ/d), diferença de potencial
(U = V_A − V_B; W = qU; campo uniforme U = E·d), equipotenciais, raios (separação de cargas na nuvem, rigidez dielétrica do ar),
poder das pontas e para-raios, segurança (dados ELAT/INPE: Brasil campeão mundial em incidência, cerca de 78 milhões de raios por ano).
EM13CNT103FIS/ES (3ª série · 2º tri, Eletrodinâmica). Pré-requisito: Campo elétrico."""
SCRIPTS = ["potencial.js"]

SIM = r'''<div class="sim-ep" data-potencial>
   <canvas class="card cena" style="height:clamp(250px,54vh,420px);touch-action:none" data-pt-cena aria-label="Mapa de cores do potencial elétrico com linhas equipotenciais e uma sonda"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-pt-conf="pos">Carga +</button><button class="btn" data-pt-conf="neg">Carga −</button><button class="btn" data-pt-conf="dipolo">+ e −</button><button class="btn" data-pt-conf="placas">Placas</button></div>
    <p class="pista-leitura" data-pt-leitura></p>
    <p class="hint">Toque no mapa para mover a sonda amarela. Pense no potencial como a altura de um relevo.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 3ª série · Eletrodinâmica", "Potencial elétrico e<br>descargas atmosféricas", "Do passarinho no fio aos raios.",
      "EM13CNT103FIS/ES"),

 previsao("Por que um passarinho pousa num fio de alta tensão e não leva choque?",
          ["O fio está desligado.", "Não há diferença de potencial entre os pés dele.", "As penas isolam tudo.", "Animais não conduzem corrente."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['passaros_fio'] + '</span>'),

 conceito("Potencial elétrico",
          "Assim como um corpo no alto tem energia potencial gravitacional, uma carga num campo elétrico tem <mark>energia potencial elétrica</mark>.",
          ["Potencial elétrico é essa energia por unidade de carga: \\(V = E_p/q\\).",
           "Unidade: volt (V) = joule por coulomb (J/C).",
           "Perto de uma carga positiva o potencial é alto; perto de uma negativa, baixo (negativo).",
           "Para uma carga puntiforme: \\(V = kQ/d\\) (com sinal; é um número, não um vetor)."],
          formula=("Potencial de carga puntiforme", r"\(V = k\,\dfrac{Q}{d}\)", [(r"\(V\)", "volt (J/C)")]),
          rotulo="Conceito: potencial elétrico"),

 conceito("Diferença de potencial (tensão)",
          "O que importa na prática é a <mark>diferença</mark> de potencial entre dois pontos: a ddp, ou tensão.",
          ["É como o desnível de um terreno: uma carga positiva solta \"desce\" do potencial alto para o baixo.",
           "Trabalho da força elétrica ao levar a carga \\(q\\) de A até B: \\(W = q\\,U\\).",
           "Pilha: 1,5 V. Bateria de carro: 12 V. Tomadas: 127 V ou 220 V. Campo uniforme: \\(U = E\\cdot d\\)."],
          formula=("Tensão e trabalho", r"\(U = V_A - V_B \qquad W = q\,U\)", [(r"\(U\)", "volt"), (r"\(W\)", "joule")]),
          rotulo="Conceito: ddp"),

 livre("Simulação", "Relevo do potencial", SIM, rotulo="Simulação: mapa do potencial"),

 exemplo("Trabalho e campo uniforme",
         r"<p>(a) Qual o trabalho para uma carga de 2 µC atravessar uma ddp de 12 V? (b) Duas placas a 5,0 cm têm campo uniforme de 2 000 V/m. Qual a ddp?</p>",
         [("(a)", r"\(W = qU = 2\times10^{-6}\cdot12 = 2{,}4\times10^{-5}\) J"),
          ("(b)", r"\(U = E\cdot d = 2\,000\cdot0{,}050 = 100\) V"),
          ("Unidades:", r"V/m é o mesmo que N/C"),
          ("Leitura:", r"o volt mede energia por carga; muitos volts com pouca carga podem ser pouca energia.")],
         rotulo="Exemplo resolvido: ddp"),

 conceito("Como nasce um raio",
          "Em nuvens de tempestade, colisões entre gelo e granizo separam cargas: em geral, a base fica <mark>negativa</mark> e induz carga positiva no solo.",
          ["A ddp entre nuvem e solo chega a milhões de volts.",
           "O ar seco é isolante até cerca de 3 milhões de V/m; acima disso ele conduz e a descarga acontece.",
           "O Brasil é o país com mais raios do mundo: cerca de 78 milhões por ano, segundo o ELAT/INPE."],
          direita=FIGS['nuvem_raio'], rotulo="Conceito: raios"),

 conceito("Para-raios e segurança",
          "Num condutor, as cargas se acumulam nas <mark>pontas</mark>, onde o campo fica mais intenso (poder das pontas).",
          ["O para-raios é uma haste pontiaguda ligada à terra: oferece um caminho seguro para a descarga.",
           "Na tempestade, evite áreas abertas, árvores isoladas, rios e mar; prefira casas e carros fechados.",
           "Dentro de casa, evite usar aparelhos ligados à tomada e tomar banho de chuveiro elétrico durante raios."],
          rotulo="Conceito: para-raios e segurança"),

 mitos([("Potencial e carga são a mesma coisa.",
         "Carga é uma propriedade do corpo (C). Potencial é energia por carga num ponto (V)."),
        ("Um raio nunca cai duas vezes no mesmo lugar.",
         "Cai, sim: prédios altos e torres são atingidos muitas vezes por ano.")]),

 pergunta("Energia de 220 V", "Quanta energia a rede entrega a 3,0 C de carga que passam por uma ddp de 220 V?",
          ["73 J.", "223 J.", "660 J.", "6 600 J."], 2,
          "W = qU = 3,0 × 220 = 660 J."),

 livre("Voltando à aposta", "Sem ddp, sem corrente",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Os dois pés estão no mesmo fio, praticamente no mesmo potencial. Sem diferença de potencial, quase nenhuma corrente passa pelo corpo do passarinho.</p>
    <p class="frag">O perigo seria tocar o fio e outro ponto de potencial diferente (outro fio ou o poste ligado à terra) ao mesmo tempo.</p>
   </div><div style="max-width:240px">''' + FIGS['passaros_fio'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Potencial", "Energia por carga: V = Ep/q (volt)."),
          ("Tensão", "U = V_A − V_B; W = qU; campo uniforme U = Ed."),
          ("Raios", "Nuvem separa cargas; o ar deixa de isolar."),
          ("Segurança", "Para-raios, abrigo fechado, longe de árvores e água.")]),
]
