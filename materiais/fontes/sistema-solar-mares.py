"""
Fonte dos materiais de "sistema-solar-mares".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/sistema-solar-mares.py
"""
SLUG = "sistema-solar-mares"
SERIE = "2-serie"
TEMA = "Sistema Solar, eclipses e marés"
CODIGOS = "EM13CNT204 · EM13CNT209FIS/ES · EM13CNT302 (2ª série · Integral e Técnico · 1º tri)"

Q = [
 ("As fases da Lua acontecem porque:",
  ["a sombra da Terra cobre parte da Lua.", "vemos, de ângulos diferentes, a metade da Lua iluminada pelo Sol.", "a Lua tem luz própria que varia.", "nuvens escondem parte da Lua.", "a Lua muda de tamanho."],
  "B", "O Sol ilumina sempre metade da Lua; a parte visível depende da posição dela na órbita."),
 ("Na Lua nova, a posição dos astros é:",
  ["Terra entre o Sol e a Lua.", "Lua entre o Sol e a Terra (quase alinhados).", "Sol entre a Terra e a Lua.", "Lua em ângulo reto com o Sol.", "qualquer uma."],
  "B", "A face iluminada da Lua fica de costas para a Terra."),
 ("Um eclipse lunar só pode ocorrer na fase de Lua:",
  ["nova.", "quarto crescente.", "cheia.", "quarto minguante.", "crescente."],
  "C", "A Terra precisa estar entre o Sol e a Lua."),
 ("Não ocorre eclipse todo mês porque:",
  ["a Lua para de girar em alguns meses.", "a órbita da Lua é inclinada cerca de 5° em relação à da Terra.", "o Sol se apaga.", "a Terra é plana.", "a Lua fica longe demais."],
  "B", "Na maioria dos meses, a Lua nova ou cheia passa acima ou abaixo do alinhamento."),
 ("O intervalo entre duas fases iguais da Lua (por exemplo, de uma Lua cheia à seguinte) é de cerca de:",
  ["7 dias.", "15 dias.", "24 horas.", "29,5 dias.", "365 dias."],
  "D", "Mês sinódico: 29,53 dias (NASA)."),
 ("Na maior parte do litoral, o número de marés altas por dia é:",
  ["zero.", "uma.", "duas.", "quatro.", "depende da fase da Lua."],
  "C", "Dois bojos de água; cada lugar passa por eles a cada cerca de 24 h 50 min."),
 ("As marés de maior amplitude (marés vivas) ocorrem:",
  ["só no quarto crescente.", "na Lua nova e na Lua cheia.", "só no inverno.", "só ao meio-dia.", "quando a Lua está em ângulo reto com o Sol."],
  "B", "Sizígia: Sol e Lua alinhados somam seus efeitos."),
 ("Numa praia, a maré alta ocorreu às 4h10. Usando o intervalo médio de 12 h 25 min entre marés altas:\n\na) Qual o horário da próxima maré alta?\n\nb) Por volta de que horas ocorre a maré baixa entre elas?",
  None, None,
  "a) 4h10 + 12 h 25 min = **16h35**.\n\nb) Metade do intervalo, cerca de 6 h 12 min depois: **por volta de 10h22**.\n\n**Critérios:** a) 50%; b) 50%."),
 ("Explique por que há maré alta também no lado da Terra oposto à Lua.",
  None, None,
  "A atração da Lua diminui com a distância. O lado próximo é puxado mais que o centro da Terra, e o centro mais que o lado oposto. A água do lado oposto, puxada menos, \"fica para trás\" em relação ao centro, formando o segundo bojo.\n\n**Critérios:** atração diminui com a distância (50%); comparação centro × lado oposto (50%)."),
 ("Um colega diz: \"As fases da Lua são a sombra da Terra passando por ela.\" Use o eclipse lunar para mostrar que essa ideia está errada.",
  None, None,
  "A sombra da Terra só atinge a Lua quando a Terra está entre o Sol e a Lua, isto é, na Lua cheia, e só quando há alinhamento (eclipse lunar, poucas vezes por ano). As fases acontecem todo mês e em todas as posições; logo, vêm do ângulo de onde vemos a metade iluminada, não da sombra.\n\n**Critérios:** sombra só na cheia/eclipse (50%); fases pelo ângulo de visão (50%)."),
]

QUADROS = [("Bloco 1: Sistema Solar, fases e eclipses", r"""
**Sistema Solar em escala:** Sol de 1 m → Terra de 9 mm a 107 m. Desenhos nunca estão em escala.

**Fases da Lua:** o Sol ilumina sempre **metade** da Lua; vemos partes diferentes dela.

- Nova: Lua entre Sol e Terra.
- Cheia: Terra entre Sol e Lua.
- Ciclo: cerca de **29,5 dias**. No hemisfério sul, a crescente é um "C".

**Eclipses** (alinhamento):

- Solar: Lua nova entre Sol e Terra.
- Lunar: Lua cheia na sombra da Terra.
- Órbita da Lua inclinada cerca de **5°** → não há eclipse todo mês.

**Exemplo:** eclipse lunar em Lua nova? Não: a Terra precisa estar entre Sol e Lua.
"""), ("Bloco 2: Marés", r"""
**Por quê:** a atração da Lua **diminui com a distância** → dois bojos de água (lado da Lua e lado oposto).

**Ritmo:** duas marés altas e duas baixas a cada cerca de **24 h 50 min**; entre marés altas, cerca de **12 h 25 min**.

**Sol:** efeito de cerca de metade do da Lua.

- Sizígia (Lua nova ou cheia): efeitos somados → **marés vivas**.
- Quadratura (quartos): → **marés mortas**.

**Exemplo:** maré alta às 6h00 → próxima às 18h25.
""")]
RODAPE = "Cabe em um quadro por bloco. Desenhe Sol, Terra e Lua vistos de cima com as oito fases."
