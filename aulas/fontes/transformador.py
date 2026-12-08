from montar_aula import *
from figuras_3serie import FIG as FIGS

SLUG = "geradores-transformadores-ca"
SERIE = "3-serie"
TITULO = "Geradores, transformadores e corrente alternada"
DURACAO_MIN = 52
COBERTURA = """1 período (cerca de 52 min). Gerador de corrente alternada (espira girando, tensão senoidal; 60 Hz no Brasil), corrente
contínua x alternada, transformador (Vs/Vp = Ns/Np; potência conservada no ideal; só funciona com CA), transmissão em alta tensão
(perdas ∝ i²). Fecha a unidade de Magnetismo. EM13CNT103FIS/ES, EM13CNT107, EM13CNT309FIS/ES (3ª série · 3º tri). Pré-requisito: Indução."""
SCRIPTS = ["transformador.js"]

SIM = r'''<div class="sim-ep" data-transf>
   <canvas class="card cena" style="height:clamp(250px,52vh,410px)" data-tr-cena aria-label="Gerador de corrente alternada com gráfico da tensão e transformador com número de voltas ajustável"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-tr-modo="gerador">Gerador</button><button class="btn" data-tr-modo="transf">Transformador</button><button class="btn" data-tr-fonte>Trocar por pilha (CC)</button></div>
    <div class="ctrl tr-transf"><label>Voltas no primário: <output data-tr-o-np></output></label><input type="range" min="100" max="1000" step="100" value="500" data-tr-np></div>
    <div class="ctrl tr-transf"><label>Voltas no secundário: <output data-tr-o-ns></output></label><input type="range" min="50" max="1000" step="50" value="100" data-tr-ns></div>
    <p class="pista-leitura" data-tr-leitura></p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 3ª série · Magnetismo", "Geradores e<br>transformadores", "Da usina até a tomada: corrente alternada.",
      "EM13CNT103FIS/ES · EM13CNT107 · EM13CNT309FIS/ES"),

 previsao("Um transformador ligado a uma pilha (e não à tomada) funciona?",
          ["Sim, igual à tomada.", "Sim, com tensão dobrada.", "Não: só funciona com corrente alternada.", "Só se a pilha for grande."], 2,
          texto='<span style="display:block;max-width:240px">' + FIGS['usina_casa'] + '</span>'),

 conceito("O gerador",
          "Numa usina, a turbina faz <mark>bobinas girarem num campo magnético</mark> (ou ímãs girarem dentro de bobinas).",
          ["O fluxo na bobina aumenta e diminui sem parar: aparece tensão por indução.",
           "A tensão muda de sinal a cada meia volta: <strong>corrente alternada (CA)</strong>, em forma de senoide.",
           "Pilhas e baterias dão <strong>corrente contínua (CC)</strong>: sempre no mesmo sentido.",
           "No Brasil, a rede elétrica é de <strong>60 Hz</strong>; a tomada tem 127 V ou 220 V, conforme a cidade."],
          rotulo="Conceito: gerador"),

 livre("Simulação", "Gerador e transformador", SIM, rotulo="Simulação: gerador e transformador"),

 conceito("O transformador",
          "Duas bobinas no mesmo núcleo de ferro. A corrente alternada no <strong>primário</strong> cria um fluxo que varia e induz tensão no <strong>secundário</strong>.",
          ["Mais voltas no secundário: <strong>elevador</strong> de tensão. Menos voltas: <strong>abaixador</strong>.",
           "No transformador ideal, a potência se conserva: se a tensão sobe, a corrente cai.",
           "Com corrente contínua, o fluxo não varia: <mark>não há tensão no secundário</mark>."],
          formula=("Transformador ideal", r"\(\dfrac{V_s}{V_p} = \dfrac{N_s}{N_p}\)", [(r"\(V_p\,i_p\)", r"\(\approx V_s\,i_s\)")]),
          rotulo="Conceito: transformador"),

 exemplo("Carregador de 12 V",
         r"<p>Um transformador liga em 220 V e tem 1 100 voltas no primário. (a) Quantas voltas no secundário para dar 12 V? (b) Se o secundário fornece 2,0 A, qual a corrente no primário (ideal)?</p>",
         [("(a)", r"\(N_s = N_p\,\dfrac{V_s}{V_p} = 1\,100\cdot\dfrac{12}{220} = 60\) voltas"),
          ("(b) Potência:", r"\(P = 12\cdot2{,}0 = 24\) W nos dois lados"),
          ("(b) Primário:", r"\(i_p = \dfrac{24}{220} \approx 0{,}11\) A"),
          ("Leitura:", r"abaixa a tensão e aumenta a corrente, com a mesma potência.")],
         rotulo="Exemplo resolvido: transformador"),

 conceito("Por que transmitir em alta tensão?",
          "Os fios esquentam e perdem energia: a perda é \\(P_{\\text{perdida}} = R\\,i^2\\).",
          ["Para a mesma potência \\(P = V\\,i\\), tensão alta significa corrente baixa.",
           "Ex.: 100 MW a 10 kV exigem 10 000 A; a 500 kV, só 200 A. Corrente 50 vezes menor: perda 2 500 vezes menor.",
           "Por isso a usina eleva a tensão e transformadores perto das cidades e nos postes a abaixam."],
          rotulo="Conceito: transmissão"),

 mitos([("Transformador funciona com pilha.",
         "Ele depende de fluxo variável. Com corrente contínua, o secundário fica sem tensão."),
        ("Um transformador elevador cria energia.",
         "Ele aumenta a tensão, mas diminui a corrente: a potência não aumenta (no real, até diminui um pouco).")]),

 pergunta("Proporção", "Um transformador tem 400 voltas no primário e 100 no secundário, ligado a 220 V. A tensão no secundário é:",
          ["880 V.", "220 V.", "55 V.", "0 V."], 2,
          "Vs = 220 × 100/400 = 55 V (abaixador)."),

 livre("Voltando à aposta", "Só com corrente alternada",
       r'''<div class="cols"><div>
    <p><strong>Resposta: C.</strong> A indução precisa de fluxo que varia. A pilha dá corrente contínua: o fluxo no núcleo fica constante e o secundário não recebe tensão.</p>
    <p class="frag">Essa é uma das razões de a rede elétrica usar corrente alternada: com ela, os transformadores podem subir e descer a tensão ao longo do caminho.</p>
   </div><div style="max-width:260px">''' + FIGS['usina_casa'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Gerador", "Bobina girando no campo: tensão alternada."),
          ("CA x CC", "Tomada: CA, 60 Hz. Pilha: CC."),
          ("Transformador", "Vs/Vp = Ns/Np; só com CA."),
          ("Transmissão", "Alta tensão, corrente baixa, menos perda.")]),
]
