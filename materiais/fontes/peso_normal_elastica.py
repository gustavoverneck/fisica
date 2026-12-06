"""
Fonte dos materiais de "peso-normal-elastica".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/peso_normal_elastica.py
"""
SLUG = "peso-normal-elastica"
SERIE = "1-serie"
TEMA = "Peso, normal e força elástica"
CODIGOS = "EM13CNT303FISa/ES · EM13CNT205FISb/ES (1ª série · Integral)"

Q = [
 ("Sobre massa e peso, é correto afirmar:",
  ["são a mesma grandeza.", "a massa é medida em newtons.", "o peso é uma força e depende da gravidade do lugar.", "a massa muda quando o corpo vai à Lua.", "o peso é medido em quilogramas."],
  "C", "Peso é força ($P = mg$), em N; a massa não depende do lugar."),
 ("Na Terra ($g = 10$ m/s²), uma mochila de 6 kg pesa:",
  ["6 N", "0,6 N", "16 N", "60 N", "600 N"],
  "D", "$P = 6 \\cdot 10 = 60$ N."),
 ("Na Lua ($g \\approx 1{,}6$ m/s²), a massa e o peso da mesma mochila são:",
  ["6 kg e 9,6 N", "1 kg e 9,6 N", "6 kg e 60 N", "9,6 kg e 6 N", "zero e zero"],
  "A", "A massa continua 6 kg; $P = 6 \\cdot 1{,}6 = 9{,}6$ N."),
 ("A força normal é sempre:",
  ["vertical para cima.", "igual ao peso.", "perpendicular à superfície de apoio.", "a reação do peso.", "paralela à superfície."],
  "C", "Ela é perpendicular à superfície; só é vertical em superfícies horizontais."),
 ("A reação ao peso de uma pessoa (força da Terra sobre ela) é:",
  ["a normal do chão na pessoa.", "a força da pessoa no chão.", "a força com que a pessoa puxa a Terra.", "o atrito.", "não existe."],
  "C", "Trocando os nomes: a pessoa puxa a Terra, para cima."),
 ("Uma mola de constante 50 N/m é esticada 10 cm. A força elástica vale:",
  ["500 N", "5 N", "0,2 N", "60 N", "50 N"],
  "B", "$F = 50 \\cdot 0{,}10 = 5$ N (atenção: 10 cm = 0,10 m)."),
 ("Num gráfico força elástica × deformação de uma mola (lei de Hooke), obtemos:",
  ["uma reta que passa pela origem.", "uma reta horizontal.", "uma curva que sobe cada vez mais.", "uma reta vertical.", "um ponto."],
  "A", "$F = kx$: proporcional; a inclinação da reta é $k$."),
 ("Ao pendurar 0,4 kg numa mola, ela estica 8 cm ($g = 10$ m/s²).\n\na) Calcule a constante elástica da mola.\n\nb) Quanto ela esticaria com 1,0 kg?",
  None, None,
  "a) $P = 4$ N; $k = 4 / 0{,}08 = 50$ N/m.\n\nb) $x = 10 / 50 = 0{,}20$ m = 20 cm.\n\n**Critérios:** a) peso e conversão de cm (60%); b) 40%."),
 ("Uma pessoa de 60 kg está sobre uma balança num elevador ($g = 10$ m/s²).\n\na) Quanto vale a normal com o elevador parado?\n\nb) E quando ele sobe acelerando a 2 m/s²?\n\nc) Quantos \"kg\" a balança mostra em b)?",
  None, None,
  "a) $N = P = 600$ N.\n\nb) $N - 600 = 60 \\cdot 2 \\Rightarrow N = 720$ N.\n\nc) $720 / 10 = 72$ \"kg\" (a massa continua 60 kg).\n\n**Critérios:** a) 25%; b) 2ª lei com N e P (50%); c) 25%."),
 ("Um aluno afirma: \"O livro fica parado na mesa porque a normal é a reação do peso, e por isso as duas se anulam\". Corrija a frase.",
  None, None,
  "O livro fica parado porque peso e normal, que agem no próprio livro, se equilibram (resultante zero). Mas elas não são par de ação e reação: a reação do peso é o livro puxando a Terra; a da normal é o livro empurrando a mesa.\n\n**Critérios:** equilíbrio no mesmo corpo (50%); pares corretos (50%)."),
]

QUADRO = r"""
## PESO, NORMAL E FORÇA ELÁSTICA

## PESO

$P = m \cdot g$  (N)   ·   Terra: $g \approx 10$ m/s²; Lua: $g \approx 1{,}6$ m/s²

**Massa** (kg) não muda de lugar; **peso** (N) muda.

## NORMAL

Força do apoio, **perpendicular** à superfície.

Livro parado na mesa: $N = P$, mas **não** são par de ação e reação.

## FORÇA ELÁSTICA (lei de Hooke)

$F_{el} = k \cdot x$   ($k$ em N/m; $x$ em m)

Gráfico F × x: reta pela origem. Dinamômetro: mede força pela mola.

## EXEMPLO

Mola de 200 N/m, saco de 1,5 kg: $P = 15$ N; $x = 15/200 = 0{,}075$ m = 7,5 cm.
"""
RODAPE = "Cabe em um quadro. Desenhe o livro na mesa com P e N, e a mola com a régua."
