"""
Fonte dos materiais de "forca-atrito".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/forca_atrito.py
"""
SLUG = "forca-atrito"
SERIE = "1-serie"
TEMA = "Força de atrito"
CODIGOS = "EM13CNT303FISa/ES · EM13CNT205FISb/ES (1ª série · Integral)"

Q = [
 ("A força de atrito entre duas superfícies é:",
  ["perpendicular à superfície.", "paralela à superfície e contrária ao deslizamento.", "sempre igual ao peso.", "sempre no sentido do movimento.", "uma força à distância."],
  "B", "O atrito é paralelo às superfícies e se opõe ao deslizamento (ou à tendência)."),
 ("Para andar, empurramos o chão para trás com o pé. O que nos empurra para frente é:",
  ["o peso.", "a normal.", "o atrito do chão no pé.", "o ar.", "a inércia."],
  "C", "Sem atrito (gelo liso), o pé escorrega e não andamos."),
 ("O coeficiente de atrito estático, comparado ao cinético, para os mesmos materiais, costuma ser:",
  ["menor.", "igual.", "maior.", "zero.", "negativo."],
  "C", "Por isso é mais difícil tirar do lugar do que manter deslizando."),
 ("Uma caixa de 20 kg está num piso horizontal com $\\mu_e = 0{,}5$ ($g = 10$ m/s²). A força mínima para começar a movê-la é um pouco maior que:",
  ["10 N", "20 N", "100 N", "200 N", "40 N"],
  "C", "$\\mu_e N = 0{,}5 \\cdot 200 = 100$ N."),
 ("A mesma caixa, parada, é empurrada com 60 N. O atrito nela vale:",
  ["0", "60 N", "100 N", "200 N", "40 N"],
  "B", "Parada, o atrito estático equilibra a força aplicada: 60 N (menor que o máximo de 100 N)."),
 ("Uma caixa de 30 kg desliza num piso com $\\mu_c = 0{,}2$ ($g = 10$ m/s²). O atrito cinético vale:",
  ["6 N", "30 N", "60 N", "150 N", "300 N"],
  "C", "$0{,}2 \\cdot 300 = 60$ N."),
 ("Num gráfico atrito × força aplicada, para um bloco inicialmente parado, observa-se:",
  ["uma reta horizontal desde o início.", "o atrito crescendo junto com a força até um máximo e depois caindo para um valor constante.", "o atrito sempre zero.", "o atrito sempre igual à força.", "o atrito diminuindo desde o início."],
  "B", "Estático: acompanha a força até $\\mu_e N$. Depois de deslizar, cai para $\\mu_c N$."),
 ("Um bloco de 5 kg é puxado por uma força horizontal de 25 N sobre uma mesa com $\\mu_c = 0{,}3$, já em movimento ($g = 10$ m/s²).\n\na) Calcule o atrito cinético.\n\nb) Calcule a aceleração.\n\nc) Qual força manteria o bloco em velocidade constante?",
  None, None,
  "a) $N = 50$ N; $F_{at} = 0{,}3 \\cdot 50 = 15$ N.\n\nb) $a = (25 - 15) / 5 = 2$ m/s².\n\nc) 15 N, igual ao atrito ($F_R = 0$).\n\n**Critérios:** a) 30%; b) 40%; c) 30%."),
 ("Um carro de 1 000 kg freia com as rodas travadas, deslizando no asfalto seco ($\\mu_c = 0{,}7$; $g = 10$ m/s²).\n\na) Calcule a força de atrito.\n\nb) Calcule a desaceleração.\n\nc) Explique por que, em pista molhada, a frenagem é mais longa.",
  None, None,
  "a) $F_{at} = 0{,}7 \\cdot 10\\,000 = 7\\,000$ N.\n\nb) $a = 7\\,000 / 1\\,000 = 7$ m/s².\n\nc) A água diminui o coeficiente de atrito; a força de atrito e a desaceleração ficam menores, e o carro precisa de mais distância para parar.\n\n**Critérios:** a) 30%; b) 30%; c) 40%."),
 ("Explique, com a ideia de atrito estático e cinético, por que é mais fácil manter um móvel pesado deslizando do que tirá-lo do lugar.",
  None, None,
  "Para tirar do lugar, a força precisa superar o atrito estático máximo, $\\mu_e N$. Depois que desliza, o atrito passa a ser o cinético, $\\mu_c N$, que é menor, então basta uma força menor para manter o movimento.\n\n**Critérios:** comparação $\\mu_e > \\mu_c$ (60%); aplicação ao caso (40%)."),
]

QUADRO = r"""
## FORÇA DE ATRITO

Força de contato **paralela** à superfície, contra o deslizamento (ou a tendência).

Depende dos **materiais** ($\mu$) e da **normal** $N$.

## ESTÁTICO (corpo parado)

$0 \le F_{at} \le \mu_e \cdot N$  → vale o necessário para equilibrar, até o máximo.

## CINÉTICO (corpo deslizando)

$F_{at} = \mu_c \cdot N$, com $\mu_c < \mu_e$

## ATRITO ÚTIL

Andar, frear, pneus, segurar objetos.

## EXEMPLO

Caixa de 40 kg; $\mu_e = 0{,}5$; $\mu_c = 0{,}3$: para começar, $F > 200$ N; deslizando, $F_{at} = 120$ N.
"""
RODAPE = "Cabe em um quadro. Desenhe o gráfico atrito × força: subida, pico e patamar."
