"""
Fonte dos materiais de "trabalho".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/trabalho.py
"""
SLUG = "trabalho"
SERIE = "1-serie"
TEMA = "Trabalho de uma força"
CODIGOS = "EM13CNT101FIS/ES · EM13CNT205FISa/ES · EM13CNT301FISa/ES (1ª série · Integral · 2º tri)"

Q = [
 ("A unidade de trabalho no Sistema Internacional é:",
  ["newton (N)", "watt (W)", "joule (J)", "quilograma (kg)", "metro (m)"],
  "C", "$1\\ \\text{J} = 1\\ \\text{N} \\cdot \\text{m}$."),
 ("Uma força de 30 N, na mesma direção e sentido do deslocamento, empurra uma caixa por 4 m. O trabalho dessa força é:",
  ["7,5 J", "34 J", "120 J", "−120 J", "0"],
  "C", "$W = 30 \\cdot 4 \\cdot \\cos 0° = 120$ J."),
 ("Uma pessoa segura uma mochila parada no ar por 5 minutos. O trabalho da força que ela faz sobre a mochila é:",
  ["positivo.", "negativo.", "nulo, porque não há deslocamento.", "igual ao peso.", "depende do tempo."],
  "C", "Sem deslocamento, $W = 0$, mesmo que a pessoa se canse."),
 ("Num carro que anda em estrada plana, o trabalho do peso do carro é:",
  ["positivo.", "negativo.", "nulo.", "igual à energia do combustível.", "máximo."],
  "C", "O peso é perpendicular ao deslocamento horizontal."),
 ("O trabalho da força de atrito sobre um bloco que desliza é, em geral:",
  ["positivo (motor).", "negativo (resistente).", "nulo.", "sempre igual ao peso.", "positivo ou nulo."],
  "B", "O atrito de deslizamento é contrário ao movimento: $\\theta = 180°$."),
 ("Uma força de 20 N faz 60° com o deslocamento de 5 m ($\\cos 60° = 0{,}5$). Seu trabalho é:",
  ["100 J", "50 J", "10 J", "86,6 J", "−50 J"],
  "B", "$W = 20 \\cdot 5 \\cdot 0{,}5 = 50$ J."),
 ("Um livro de 2 kg cai de uma estante de 1,5 m até o chão ($g = 10$ m/s²). O trabalho do peso é:",
  ["−30 J", "30 J", "3 J", "15 J", "0"],
  "B", "Peso e deslocamento para baixo: $W = m g h = 2 \\cdot 10 \\cdot 1{,}5 = 30$ J."),
 ("Um operário empurra um carrinho de mão com força horizontal de 80 N por 15 m. O atrito vale 50 N.\n\na) Calcule o trabalho da força do operário.\n\nb) Calcule o trabalho do atrito.\n\nc) Calcule o trabalho total e diga se o carrinho ganhou ou perdeu energia de movimento.",
  None, None,
  "a) $80 \\cdot 15 = 1\\,200$ J.\n\nb) $50 \\cdot 15 \\cdot (-1) = -750$ J.\n\nc) $1\\,200 - 750 = 450$ J, positivo: o carrinho ganhou energia de movimento.\n\n**Critérios:** a) 30%; b) 30%; c) 40%."),
 ("Num gráfico força × deslocamento, a força vale 40 N de 0 a 3 m e cai em linha reta até zero entre 3 m e 5 m.\n\na) Esboce o gráfico.\n\nb) Calcule o trabalho total pela área.",
  None, None,
  "a) Retângulo de 0 a 3 m na altura 40 N, seguido de triângulo de 3 a 5 m.\n\nb) $40 \\cdot 3 + \\dfrac{2 \\cdot 40}{2} = 120 + 40 = 160$ J.\n\n**Critérios:** a) 40%; b) área do retângulo e do triângulo (60%)."),
 ("Um estudante diz: \"Passei a tarde estudando e fiz muito trabalho\". Explique a diferença entre esse uso da palavra e o trabalho em Física, dando um exemplo de cada.",
  None, None,
  "No dia a dia, trabalho é esforço ou atividade. Em Física, trabalho é a energia transferida por uma força ao longo de um deslocamento, $W = F d \\cos\\theta$. Exemplos: estudar ou segurar um peso parado (esforço sem trabalho mecânico) × empurrar uma caixa por alguns metros (trabalho mecânico).\n\n**Critérios:** definição física (50%); exemplos coerentes (50%)."),
]

QUADRO = r"""
## TRABALHO DE UMA FORÇA

Trabalho = energia transferida por uma força ao longo de um deslocamento.

$W = F \cdot d \cdot \cos\theta$   (joule: $1\ \text{J} = 1\ \text{N} \cdot \text{m}$)

$\theta$: ângulo entre a força e o deslocamento.

## SINAL

- **Motor** ($W > 0$): força a favor do movimento.
- **Resistente** ($W < 0$): força contra (ex.: atrito).
- **Nulo** ($W = 0$): força perpendicular (peso e normal no plano) ou sem deslocamento.

**Peso:** descendo $W = + m g h$; subindo $W = - m g h$.

## GRÁFICO

Área do gráfico $F \times d$ = trabalho.

## EXEMPLO

Mala: 50 N a 60°, 10 m → $W = 250$ J; atrito 15 N → $-150$ J; total 100 J.
"""
RODAPE = "Cabe em um quadro. Desenhe as três setas: motor, resistente e nulo."
