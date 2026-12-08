"""
Fonte dos materiais de "processos-eletrizacao".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/processos-eletrizacao.py
"""
SLUG = "processos-eletrizacao"
SERIE = "3-serie"
TEMA = "Processos de eletrização"
CODIGOS = "EM13CNT106 · EM13CNT205FISd/ES · EM13CNT307 (3ª série · Integral · 1º tri)"

Q = [
 ("Na eletrização por atrito, os dois corpos ficam com cargas:",
  ["iguais e de mesmo sinal.", "de mesmo valor e sinais opostos.", "nulas.", "positivas.", "negativas."],
  "B", "Elétrons passam de um para o outro."),
 ("Na eletrização por contato entre condutores, os corpos ficam com cargas:",
  ["de sinais opostos.", "de mesmo sinal.", "nulas.", "sempre positivas.", "sempre iguais a zero."],
  "B", "A carga se espalha pelos dois."),
 ("Na eletrização por indução, o corpo induzido fica com carga:",
  ["de mesmo sinal do indutor.", "de sinal oposto ao do indutor.", "nula.", "dobrada.", "igual à do indutor."],
  "B", "Com ligação à terra."),
 ("Para eletrizar por indução, é necessário:",
  ["encostar o indutor no corpo.", "ligar o induzido à terra enquanto o indutor está próximo.", "esfregar os corpos.", "usar só isolantes.", "aquecer o corpo."],
  "B", "A terra fornece ou recebe elétrons."),
 ("Um balão esfregado no cabelo gruda numa parede neutra porque:",
  ["a parede tem ímãs.", "a parede se polariza e a atração vence.", "a parede é positiva.", "o balão é metálico.", "há cola no balão."],
  "B", "Atração de corpo neutro por polarização."),
 ("Duas esferas metálicas iguais, com $+10\\ \\mu$C e $+2\\ \\mu$C, são colocadas em contato. Cada uma fica com:",
  ["$+12\\ \\mu$C.", "$+6\\ \\mu$C.", "$+8\\ \\mu$C.", "$+4\\ \\mu$C.", "zero."],
  "B", "$(10 + 2)/2 = 6$."),
 ("O eletroscópio de folhas serve para:",
  ["medir corrente.", "indicar se um corpo está eletrizado.", "gerar eletricidade.", "medir temperatura.", "medir massa."],
  "B", "As folhas se abrem por repulsão."),
 ("Três esferas metálicas iguais: A com $+12\\ \\mu$C, B com $-4\\ \\mu$C e C neutra. A toca C; depois C toca B.\n\na) Qual a carga de cada esfera no final?\n\nb) Confira a conservação da carga.",
  None, None,
  "a) A–C: $(12 + 0)/2 = +6$ para A e C. C–B: $(6 - 4)/2 = +1$ para C e B. Final: A $= +6$, B $= +1$, C $= +1\\ \\mu$C.\n\nb) Total: $6 + 1 + 1 = 8 = 12 - 4 + 0$.\n\n**Critérios:** a) 70%; b) 30%."),
 ("Descreva, passo a passo, como eletrizar negativamente uma esfera metálica neutra por indução, usando um bastão positivo e um fio terra.",
  None, None,
  "1) Aproximar o bastão positivo da esfera, sem tocar: os elétrons da esfera são atraídos para o lado do bastão. 2) Ligar a esfera à terra: elétrons sobem da terra para a esfera. 3) Desligar a terra com o bastão ainda perto. 4) Afastar o bastão: a esfera fica com elétrons a mais, negativa.\n\n**Critérios:** os quatro passos na ordem certa (25% cada)."),
 ("Por que caminhões de combustível costumam ter uma corrente ou fita que encosta no chão? Relacione com a eletrização.",
  None, None,
  "O atrito do veículo e do combustível com o ar e com as peças pode eletrizá-lo. Uma faísca perto do combustível é perigosa. A ligação com o chão (terra) deixa a carga escoar aos poucos, evitando acúmulo e faíscas.\n\n**Critérios:** eletrização por atrito (40%); escoamento para a terra e segurança (60%)."),
]

QUADRO = r"""
**Atrito:** materiais diferentes trocam elétrons → cargas **iguais e opostas** (série triboelétrica).

**Contato:** condutor carregado encosta em outro → cargas de **mesmo sinal**.

- Esferas iguais: $Q_{final} = \dfrac{Q_A + Q_B}{2}$. A carga total se conserva.

**Indução** (sem tocar): indutor perto → polarização → liga à terra → desliga a terra → afasta o indutor → induzido com **sinal oposto**.

**Corpo neutro é atraído** por um carregado: polarização (pente e papel, balão na parede).

**Eletroscópio:** folhas se abrem quando há carga por perto.

**Exemplo:** A $= +8$, B $= -2$, C $= 0\ \mu$C; A toca B → $+3$ cada; B toca C → $+1{,}5$ cada.
"""
RODAPE = "Cabe em um quadro. Desenhe os quatro passos da indução."
