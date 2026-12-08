"""
Fonte dos materiais de "elementos-ondas".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/elementos-ondas.py
"""
SLUG = "elementos-ondas"
SERIE = "2-serie"
TEMA = "Elementos e classificação das ondas"
CODIGOS = "EM13CNT303FISb/ES · EM13CNT103 (2ª série · Integral · 3º tri)"

Q = [
 ("Uma onda é uma perturbação que se propaga transportando:",
  ["matéria, mas não energia.", "energia, sem transportar matéria.", "matéria e energia.", "só água.", "nada."],
  "B", "Como a ola no estádio."),
 ("Qual destas ondas NÃO precisa de um meio material para se propagar?",
  ["Som.", "Onda numa corda.", "Onda do mar.", "Luz.", "Onda numa mola."],
  "D", "Ondas eletromagnéticas se propagam no vácuo."),
 ("Numa onda transversal, as partes do meio vibram:",
  ["na mesma direção da propagação.", "perpendicularmente à propagação.", "em círculos sempre.", "só para a frente.", "não vibram."],
  "B", "Exemplo: corda."),
 ("O som no ar é uma onda:",
  ["eletromagnética e transversal.", "mecânica e longitudinal.", "mecânica e transversal.", "eletromagnética e longitudinal.", "que não transporta energia."],
  "B", "Compressões e rarefações do ar."),
 ("A distância entre duas cristas seguidas de uma onda é:",
  ["a amplitude.", "o período.", "o comprimento de onda.", "a frequência.", "a velocidade."],
  "C", "λ."),
 ("Uma onda tem período de 0,5 s. Sua frequência é:",
  ["0,5 Hz.", "1 Hz.", "2 Hz.", "5 Hz.", "50 Hz."],
  "C", "$f = 1/T = 1/0{,}5 = 2$ Hz."),
 ("Numa mesma corda, aumentar a frequência da fonte faz:",
  ["a velocidade aumentar.", "o comprimento de onda diminuir.", "o comprimento de onda aumentar.", "a amplitude aumentar sempre.", "a onda parar."],
  "B", "O meio define $v$; como $v = \\lambda f$, $\\lambda$ diminui."),
 ("Uma onda numa corda tem frequência de 4 Hz e comprimento de onda de 0,5 m.\n\na) Qual a velocidade da onda?\n\nb) Qual o período?",
  None, None,
  "a) $v = \\lambda f = 0{,}5 \\times 4 = 2{,}0$ m/s.\n\nb) $T = 1/f = 0{,}25$ s.\n\n**Critérios:** a) 60%; b) 40%."),
 ("Uma rádio FM transmite em 90 MHz. Sabendo que ondas de rádio viajam a $3{,}0 \\times 10^8$ m/s, calcule o comprimento de onda.",
  None, None,
  "$\\lambda = v/f = 3{,}0 \\times 10^8 / 9{,}0 \\times 10^7 \\approx 3{,}3$ m.\n\n**Critérios:** fórmula (40%); conversão de MHz (30%); resultado (30%)."),
 ("Um surfista espera longe da praia, parado sobre a prancha, enquanto as ondas passam sem quebrar. Explique por que ele não é levado até a areia e o que muda quando a onda quebra.",
  None, None,
  "Antes de quebrar, a onda transporta energia, não a água: a água (e o surfista) sobe, desce e volta quase ao mesmo lugar. Perto da praia, a onda fica mais alta e quebra; aí a água avança e pode levar o surfista, que também usa a remada para \"pegar\" a onda.\n\n**Critérios:** onda transporta energia, não matéria (60%); o que muda ao quebrar (40%)."),
]

QUADRO = r"""
**Onda:** perturbação que se propaga levando **energia**, sem levar matéria.

**Classificação:**

- Natureza: **mecânica** (precisa de meio: som, corda, mar) × **eletromagnética** (não precisa: luz, rádio; $3{,}0 \times 10^8$ m/s no vácuo).
- Vibração: **transversal** (perpendicular: corda, luz) × **longitudinal** (paralela: som).
- Dimensões: uni (corda), bi (água), tri (som no ar).

**Elementos:** amplitude $A$ · comprimento de onda $\lambda$ · período $T$ · frequência $f = 1/T$ (Hz).

**Equação fundamental:** $v = \lambda \cdot f$

**Regra:** a fonte define $f$; o meio define $v$; ao mudar de meio, $f$ não muda.

**Exemplo:** FM de 100 MHz → $\lambda = 3{,}0 \times 10^8 / 10^8 = 3{,}0$ m.
"""
RODAPE = "Cabe em um quadro. Desenhe uma senoide e marque A, λ, crista e vale."
