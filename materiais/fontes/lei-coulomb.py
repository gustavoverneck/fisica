"""
Fonte dos materiais de "lei-coulomb".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/lei-coulomb.py
"""
SLUG = "lei-coulomb"
SERIE = "3-serie"
TEMA = "Lei de Coulomb"
CODIGOS = "EM13CNT106 · EM13CNT205FISd/ES · EM13CNT307 (3ª série · Integral · 1º tri)"

Q = [
 ("Pela lei de Coulomb, a força entre duas cargas é:",
  ["diretamente proporcional à distância.", "inversamente proporcional ao quadrado da distância.", "independente da distância.", "proporcional à soma das cargas.", "sempre de atração."],
  "B", "$F \\propto 1/d^2$."),
 ("Se a distância entre duas cargas dobra, a força:",
  ["dobra.", "cai pela metade.", "fica 4 vezes menor.", "fica 4 vezes maior.", "não muda."],
  "C", "$(1/2)^2 = 1/4$."),
 ("Se uma das cargas dobra (mesma distância), a força:",
  ["dobra.", "quadruplica.", "cai pela metade.", "não muda.", "zera."],
  "A", "Proporcional ao produto das cargas."),
 ("Uma carga de 6 µC e outra de 2 µC interagem. A força que a de 6 µC faz na de 2 µC é:",
  ["três vezes maior.", "igual, em valor, à que a de 2 µC faz na de 6 µC.", "três vezes menor.", "zero.", "o dobro."],
  "B", "Ação e reação."),
 ("Duas cargas de sinais opostos:",
  ["se repelem.", "se atraem.", "não interagem.", "se anulam sempre.", "giram."],
  "B", "Sinais opostos atraem."),
 ("Uma diferença entre a força elétrica e a gravitacional é que a elétrica:",
  ["não depende da distância.", "pode ser de atração ou de repulsão.", "é sempre mais fraca.", "só age com contato.", "não depende das cargas."],
  "B", "A gravidade só atrai."),
 ("Duas cargas se atraem com 16 N. Se a distância cai pela metade, a força passa a:",
  ["8 N.", "4 N.", "32 N.", "64 N.", "16 N."],
  "D", "Distância pela metade: força 4 vezes maior."),
 ("Duas cargas de $4{,}0\\ \\mu$C e $-5{,}0\\ \\mu$C estão a 20 cm ($k = 9{,}0 \\times 10^9$ N·m²/C²).\n\na) Calcule a força.\n\nb) É de atração ou de repulsão?",
  None, None,
  "a) $F = 9 \\times 10^9 \\cdot 4 \\times 10^{-6} \\cdot 5 \\times 10^{-6}/0{,}20^2 = 0{,}18/0{,}04 = 4{,}5$ N.\n\nb) Atração (sinais opostos).\n\n**Critérios:** a) 70%; b) 30%."),
 ("Duas cargas iguais, a 1,0 m uma da outra, se repelem com 0,9 N. Qual o valor de cada carga?",
  None, None,
  "$0{,}9 = 9 \\times 10^9 \\cdot q^2 / 1{,}0^2$ → $q^2 = 10^{-10}$ → $q = 1{,}0 \\times 10^{-5}$ C $= 10\\ \\mu$C.\n\n**Critérios:** montagem (50%); resultado (50%)."),
 ("A força elétrica entre o próton e o elétron é cerca de $10^{39}$ vezes maior que a gravitacional. Explique por que, mesmo assim, é a gravidade que mantém a Terra em órbita do Sol.",
  None, None,
  "Planetas e estrelas têm quase a mesma quantidade de cargas positivas e negativas: estão praticamente neutros, e as forças elétricas se cancelam. A gravidade só atrai e se soma para toda a massa; por isso domina em grandes escalas.\n\n**Critérios:** corpos neutros (60%); gravidade sempre atrativa e cumulativa (40%)."),
]

QUADRO = r"""
**Lei de Coulomb:** $F = k\,\dfrac{|q_1 q_2|}{d^2}$, com $k = 9{,}0 \times 10^9$ N·m²/C² (vácuo).

- Sinais iguais: repulsão. Opostos: atração.
- Forças **iguais e opostas** nas duas cargas (ação e reação).

**Inverso do quadrado:** $d \times 2$ → $F \div 4$; $d \times 3$ → $F \div 9$; $d \div 2$ → $F \times 4$.

**Coulomb × gravitação:** mesma forma; a elétrica atrai ou repele e é muito mais forte; corpos grandes são quase neutros.

**Exemplo:** $q_1 = 2\ \mu$C, $q_2 = 3\ \mu$C, $d = 0{,}30$ m → $F = 9 \times 10^9 \cdot 6 \times 10^{-12}/0{,}09 = 0{,}60$ N.
"""
RODAPE = "Cabe em um quadro. Desenhe as duas cargas com setas iguais e opostas."
