"""
Fonte dos materiais de "satelites".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/satelites.py
"""
SLUG = "satelites"
SERIE = "2-serie"
TEMA = "Satélites, órbitas e velocidade de escape"
CODIGOS = "EM13CNT204 · EM13CNT209FIS/ES · EM13CNT302 (2ª série · Integral e Técnico · 1º tri)"

Q = [
 ("Num satélite em órbita circular, a força que faz o papel de centrípeta é:",
  ["o empuxo dos motores.", "a atração gravitacional da Terra.", "a força centrífuga.", "a resistência do ar.", "a força magnética."],
  "B", "A gravidade aponta para o centro da Terra."),
 ("A velocidade necessária para um satélite ficar em órbita circular:",
  ["aumenta com a massa do satélite.", "não depende da massa do satélite.", "é a mesma em qualquer altitude.", "é maior em órbitas mais altas.", "é zero."],
  "B", "$v = \\sqrt{GM/r}$: a massa do satélite se cancela."),
 ("Comparando um satélite a 400 km com outro a 20 200 km de altitude, o mais alto tem:",
  ["maior velocidade e menor período.", "menor velocidade e maior período.", "a mesma velocidade.", "o mesmo período.", "período zero."],
  "B", "Mais alto: gravidade menor, menor $v$ e caminho maior."),
 ("Um satélite geoestacionário:",
  ["está parado no espaço.", "dá uma volta por dia, sobre o equador, acompanhando a rotação da Terra.", "fica a 400 km de altitude.", "dá 16 voltas por dia.", "precisa de motor sempre ligado."],
  "B", "Período de 23 h 56 min, a cerca de 35 786 km de altitude."),
 ("Os satélites do GPS, a cerca de 20 200 km de altitude, dão aproximadamente:",
  ["uma volta por dia.", "duas voltas por dia.", "16 voltas por dia.", "uma volta por mês.", "uma volta por hora."],
  "B", "Período de cerca de 12 h (11 h 58 min)."),
 ("A velocidade de escape da Terra (cerca de 11,2 km/s) é a velocidade mínima, a partir da superfície e sem ar, para que um objeto:",
  ["entre em órbita baixa.", "não volte mais para a Terra.", "chegue à Lua em um dia.", "pare no espaço.", "flutue."],
  "B", "Energia cinética suficiente para vencer a atração gravitacional."),
 ("Dentro de uma estação espacial em órbita, um astronauta flutua porque:",
  ["a gravidade lá é zero.", "ele e a estação estão em queda livre juntos.", "o ar da estação o sustenta.", "a Lua o atrai para cima.", "a estação gira muito devagar."],
  "B", "A 400 km a gravidade ainda é cerca de 89% da superfície."),
 ("Um satélite está em órbita circular a $r = 7{,}0 \\times 10^6$ m do centro da Terra ($GM = 4{,}0 \\times 10^{14}$ m³/s², $\\pi \\approx 3{,}14$).\n\na) Calcule sua velocidade.\n\nb) Calcule seu período, em minutos.",
  None, None,
  "a) $v = \\sqrt{4{,}0 \\times 10^{14} / 7{,}0 \\times 10^6} \\approx 7{,}6 \\times 10^3$ m/s.\n\nb) $T = 2\\pi r / v \\approx 4{,}4 \\times 10^7 / 7{,}6 \\times 10^3 \\approx 5{,}8 \\times 10^3$ s $\\approx 97$ min.\n\n**Critérios:** a) 50%; b) 50%."),
 ("Explique por que um satélite não precisa manter o motor ligado para continuar em órbita, usando as ideias de inércia e de queda livre.",
  None, None,
  "Por inércia, o satélite tende a seguir em linha reta com a velocidade que tem. A gravidade o puxa continuamente para a Terra, curvando a trajetória (queda livre). Com a velocidade certa, essa queda o mantém em volta da Terra sem motor; motores só corrigem pequenos desvios.\n\n**Critérios:** inércia (40%); gravidade como centrípeta/queda (60%)."),
 ("A velocidade de escape da Lua é cerca de 2,4 km/s, e a da Terra, 11,2 km/s. Explique por que é mais fácil lançar uma nave da Lua do que da Terra e cite uma consequência para missões espaciais.",
  None, None,
  "A Lua tem massa muito menor, e a atração gravitacional na sua superfície é mais fraca; por isso a velocidade de escape é menor e é preciso menos energia (menos combustível). Consequência: naves que saem da Lua (ou bases futuras lá) precisam de foguetes bem menores que os da Terra.\n\n**Critérios:** relação com a massa/gravidade (60%); consequência (40%)."),
]

QUADRO = r"""
## SATÉLITES E ÓRBITAS

Gravidade = força centrípeta:  $G\dfrac{Mm}{r^2} = \dfrac{m v^2}{r}$  →  $v = \sqrt{\dfrac{GM}{r}}$  (não depende da massa do satélite)

$r = R + \text{altitude}$   ·   $T = \dfrac{2\pi r}{v}$

| Satélite | Altitude | Período |
|---|---|---|
| Estação espacial | ≈ 400 km | ≈ 92 min |
| GPS | ≈ 20 200 km | ≈ 12 h |
| Geoestacionário | ≈ 35 786 km | 23 h 56 min (parece parado) |

Mais alto → mais devagar e período maior.

## VELOCIDADE DE ESCAPE

$v_{esc} = \sqrt{\dfrac{2GM}{R}} \approx 11{,}2$ km/s na Terra (sem ar).
"""
RODAPE = "Cabe em um quadro. Desenhe a Terra com três órbitas em escala aproximada."
