"""
Fonte dos materiais de "espectro-eletromagnetico".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/espectro-eletromagnetico.py
"""
SLUG = "espectro-eletromagnetico"
SERIE = "2-serie"
TEMA = "Espectro eletromagnético"
CODIGOS = "EM13CNT303FISb/ES · EM13CNT103 (2ª série · Integral · 3º tri)"

Q = [
 ("As ondas eletromagnéticas:",
  ["precisam do ar para se propagar.", "se propagam também no vácuo, a cerca de $3{,}0 \\times 10^8$ m/s.", "são sempre visíveis.", "são ondas sonoras.", "só existem no Sol."],
  "B", "Não precisam de meio material."),
 ("Qual sequência está em ordem crescente de frequência?",
  ["Raio X, luz, rádio.", "Rádio, micro-ondas, luz visível, raio X.", "Luz, rádio, gama.", "Gama, UV, infravermelho.", "Micro-ondas, rádio, luz."],
  "B", "Rádio < micro-ondas < IV < visível < UV < X < gama."),
 ("O controle remoto da TV usa:",
  ["raios X.", "ultravioleta.", "infravermelho.", "raios gama.", "som."],
  "C", "Luz infravermelha, invisível para nós."),
 ("A luz visível vai, aproximadamente, de:",
  ["1 m a 10 m.", "400 nm a 700 nm.", "1 cm a 10 cm.", "1 km a 100 km.", "0,001 nm a 0,01 nm."],
  "B", "Do violeta (cerca de 400 nm) ao vermelho (cerca de 700 nm)."),
 ("São radiações ionizantes:",
  ["rádio e micro-ondas.", "infravermelho e luz visível.", "ultravioleta, raios X e raios gama.", "apenas a luz visível.", "todas as ondas eletromagnéticas."],
  "C", "Têm energia para arrancar elétrons."),
 ("Uma rádio FM é captada pelo aparelho porque:",
  ["o som viaja pelo ar até o aparelho.", "a antena recebe ondas eletromagnéticas e o aparelho as transforma em som.", "o rádio produz o som sozinho.", "as ondas de rádio são ultrassom.", "o sinal viaja por fios."],
  "B", "Rádio não é som."),
 ("Todas as ondas eletromagnéticas no vácuo têm a mesma:",
  ["frequência.", "velocidade.", "energia.", "cor.", "amplitude."],
  "B", "$c \\approx 3{,}0 \\times 10^8$ m/s."),
 ("Use $c = 3{,}0 \\times 10^8$ m/s.\n\na) Qual o comprimento de onda de um Wi-Fi de 5,0 GHz?\n\nb) Qual a frequência da luz vermelha de 700 nm?",
  None, None,
  "a) $\\lambda = 3{,}0 \\times 10^8 / 5{,}0 \\times 10^9 = 0{,}06$ m = 6 cm.\n\nb) $f = 3{,}0 \\times 10^8 / 7{,}0 \\times 10^{-7} \\approx 4{,}3 \\times 10^{14}$ Hz.\n\n**Critérios:** a) 50%; b) 50%."),
 ("Explique por que usamos protetor solar contra o ultravioleta, mas não precisamos de proteção especial contra a luz de uma lâmpada comum.",
  None, None,
  "O UV tem frequência maior que a luz visível: cada \"pacote\" leva energia suficiente para ionizar e danificar o DNA das células da pele, causando queimaduras e aumentando o risco de câncer. A luz visível de uma lâmpada não é ionizante.\n\n**Critérios:** relação frequência–energia (50%); efeito ionizante do UV (50%)."),
 ("Um colega diz que \"toda radiação faz mal\". Escreva uma resposta usando o espectro eletromagnético.",
  None, None,
  "A palavra radiação inclui a luz visível e o calor do Sol, que usamos o tempo todo. O risco depende da frequência (só UV, raios X e gama são ionizantes) e da dose. Rádio, micro-ondas e Wi-Fi são não ionizantes; seu efeito conhecido é aquecer, e há limites de exposição.\n\n**Critérios:** exemplos de radiação comum (30%); ionizante × não ionizante (40%); papel da dose (30%)."),
]

QUADRO = r"""
**Onda eletromagnética:** campos elétrico e magnético oscilando; propaga no vácuo; $c \approx 3{,}0 \times 10^8$ m/s.

**Equação:** $c = \lambda \cdot f$ (maior $f$, menor $\lambda$).

**Espectro (frequência crescente):** rádio → micro-ondas → infravermelho → **visível (400 a 700 nm)** → ultravioleta → raios X → raios gama.

**Usos:** rádio/TV/celular · forno e Wi-Fi · controle remoto · visão · esterilização · radiografia · radioterapia.

**Ionizante** (UV, X, gama): pode danificar células → proteção e dose controlada.
**Não ionizante** (rádio, micro-ondas, IV, visível): efeito principal é aquecer.

**Exemplo:** forno de 2,45 GHz → $\lambda = 3{,}0 \times 10^8 / 2{,}45 \times 10^9 \approx 12$ cm.
"""
RODAPE = "Cabe em um quadro. Desenhe a faixa do espectro com as setas de frequência e λ."
