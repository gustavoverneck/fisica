from montar_aula import *
from figuras_3serie import FIG as FIGS

SLUG = "imas-bussola-campo-terra"
SERIE = "3-serie"
TITULO = "Ímãs, bússola e campo magnético da Terra"
DURACAO_MIN = 50
COBERTURA = """1 período (cerca de 50 min). Polos de um ímã (inseparáveis), atração e repulsão, materiais ferromagnéticos e imantação,
campo magnético e linhas (saem do N e entram no S, por fora), bússola, Terra como grande ímã (polo sul magnético perto do norte
geográfico; polos magnéticos se deslocam), proteção contra partículas do Sol e auroras.
EM13CNT103FIS/ES, EM13CNT107, EM13CNT309FIS/ES (3ª série · 3º tri, Magnetismo)."""
SCRIPTS = ["ima.js"]

SIM = r'''<div class="sim-ep" data-ima>
   <canvas class="card cena" style="height:clamp(250px,52vh,410px);touch-action:none" data-im-cena aria-label="Ímãs com linhas de campo e uma grade de bússolas"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-im-conf="um">Um ímã</button><button class="btn" data-im-conf="atrai">N diante de S</button><button class="btn" data-im-conf="repele">N diante de N</button><button class="btn" data-im-conf="partido">Ímã partido</button></div>
    <p class="pista-leitura" data-im-leitura></p>
    <p class="hint">Como com limalha de ferro sobre um papel: as bússolas mostram o desenho do campo.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 3ª série · Magnetismo", "Ímãs, bússola e<br>campo magnético da Terra", "O que acontece ao partir um ímã?",
      "EM13CNT103FIS/ES · EM13CNT107 · EM13CNT309FIS/ES"),

 previsao("Você parte um ímã ao meio, entre o polo norte e o polo sul. O que obtém?",
          ["Um polo norte e um polo sul separados.", "Dois ímãs menores, cada um com norte e sul.", "Dois pedaços sem magnetismo.", "Só um pedaço continua ímã."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['ima_partido'] + '</span>'),

 conceito("Polos de um ímã",
          "Todo ímã tem dois polos: <mark>norte (N)</mark> e <mark>sul (S)</mark>.",
          ["Polos iguais se repelem; polos diferentes se atraem.",
           "Os polos são inseparáveis: não existe ímã com um polo só.",
           "Ímãs atraem materiais <strong>ferromagnéticos</strong> (ferro, níquel, cobalto e suas ligas). Alumínio, cobre e plástico quase não são atraídos.",
           "Um pedaço de ferro perto de um ímã também se imanta por um tempo."],
          rotulo="Conceito: polos"),

 conceito("Campo magnético",
          "Em volta de um ímã existe um <mark>campo magnético</mark>, que age sobre outros ímãs e sobre o ferro.",
          ["Linhas de campo: por fora do ímã, saem do polo N e entram no polo S.",
           "Onde as linhas estão mais juntas, o campo é mais forte.",
           "A agulha da bússola é um pequeno ímã: ela se alinha com o campo, com seu norte apontando no sentido das linhas.",
           "Limalha de ferro sobre um papel revela o desenho das linhas."],
          rotulo="Conceito: campo magnético"),

 livre("Simulação", "Ímãs e bússolas", SIM, rotulo="Simulação: ímãs e bússolas"),

 conceito("A Terra é um grande ímã",
          "A agulha da bússola aponta aproximadamente para o norte geográfico porque a Terra tem campo magnético.",
          ["O norte da agulha é atraído por um polo <strong>sul magnético</strong>, que fica perto do polo <strong>norte geográfico</strong>.",
           "Os polos magnéticos não coincidem com os geográficos e se deslocam com o tempo.",
           "O campo nasce do movimento de metal derretido no núcleo da Terra.",
           "Ele desvia partículas que vêm do Sol; perto dos polos, elas geram as auroras."],
          direita=FIGS['terra_ima'], rotulo="Conceito: campo da Terra"),

 conceito("Usos dos ímãs",
          "Ímãs estão em muitos objetos do dia a dia:",
          ["Bússolas para orientação; ímãs de geladeira e fechos de portas e bolsas.",
           "Alto-falantes, motores e geradores (próximas aulas).",
           "Discos rígidos de computador e cartões com tarja magnética.",
           "Aparelhos de ressonância magnética em hospitais."],
          rotulo="Conceito: usos"),

 mitos([("Os polos do ímã são cargas elétricas positiva e negativa.",
         "Polos magnéticos não são cargas elétricas. Um ímã parado não atrai um pedaço de papel eletrizado."),
        ("O ímã atrai qualquer metal.",
         "Só os ferromagnéticos (como ferro, níquel e cobalto) são atraídos com força. Uma lata de alumínio não gruda.")]),

 pergunta("Bússola", "O polo norte da agulha de uma bússola aponta para o norte geográfico. Isso indica que lá existe um polo magnético:",
          ["norte.", "sul.", "neutro.", "elétrico positivo."], 1,
          "Polos diferentes se atraem: o norte da agulha é atraído por um polo sul magnético, que fica perto do norte geográfico."),

 livre("Voltando à aposta", "Dois ímãs completos",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Cada pedaço vira um ímã completo, com polo norte e polo sul. Dá para continuar partindo: os pedaços continuam com dois polos.</p>
    <p class="frag">O magnetismo vem de pequenos ímãs dentro do material, alinhados. Partir o ímã não separa os polos.</p>
   </div><div style="max-width:240px">''' + FIGS['ima_partido'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Polos", "N e S, inseparáveis; iguais repelem, diferentes atraem."),
          ("Campo", "Linhas saem do N e entram no S (por fora)."),
          ("Bússola", "Pequeno ímã que se alinha com o campo."),
          ("Terra", "Polo sul magnético perto do norte geográfico; protege e gera auroras.")]),
]
