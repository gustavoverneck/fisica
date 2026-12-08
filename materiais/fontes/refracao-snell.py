"""
Fonte dos materiais de "refracao-snell".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/refracao-snell.py
"""
SLUG = "refracao-snell"
SERIE = "2-serie"
TEMA = "Refração e Lei de Snell"
CODIGOS = "EM13CNT205FISc/ES · EM13CNT308 (2ª série · Integral · 3º tri)"

Q = [
 ("O índice de refração de um meio é a razão entre:",
  ["a massa e o volume.", "a velocidade da luz no vácuo e a velocidade da luz no meio.", "a frequência e o período.", "o ângulo de incidência e o de refração.", "a cor e o brilho."],
  "B", "$n = c/v$."),
 ("A luz, ao passar do ar para a água com incidência oblíqua:",
  ["se afasta da normal.", "se aproxima da normal.", "não muda de direção.", "sempre reflete totalmente.", "muda de cor."],
  "B", "Vai para um meio de índice maior."),
 ("Na refração, NÃO muda:",
  ["a velocidade.", "o comprimento de onda.", "a frequência.", "a direção (em incidência oblíqua).", "nada muda."],
  "C", "A frequência é definida pela fonte."),
 ("A reflexão total só pode ocorrer quando a luz:",
  ["vai do ar para a água.", "vai de um meio de índice maior para um de índice menor, acima do ângulo limite.", "incide perpendicularmente.", "atravessa o vácuo.", "é de uma única cor."],
  "B", "Condição para a reflexão total."),
 ("As fibras ópticas transportam luz por longas distâncias graças à:",
  ["difração.", "reflexão total.", "dispersão.", "polarização.", "absorção."],
  "B", "A luz fica presa no vidro."),
 ("Uma piscina vista de cima parece mais rasa porque a luz que sai da água:",
  ["se aproxima da normal.", "se afasta da normal, e o cérebro prolonga os raios em linha reta.", "é absorvida pelo fundo.", "muda de frequência.", "sofre reflexão total."],
  "B", "Profundidade aparente."),
 ("O arco-íris se forma porque:",
  ["a luz reflete nas nuvens.", "cada cor tem um índice de refração um pouco diferente na água (dispersão).", "o Sol emite cores separadas.", "a chuva é colorida.", "há difração no ar."],
  "B", "Dispersão nas gotas."),
 ("Um raio de luz passa da água ($n = 1{,}33$) para o ar ($n = 1{,}00$) com ângulo de incidência de 30°.\n\na) Qual o ângulo de refração?\n\nb) O raio se aproxima ou se afasta da normal?",
  None, None,
  "a) $1{,}33 \\cdot \\text{sen}\\,30^\\circ = 1{,}00 \\cdot \\text{sen}\\,\\theta_2$ → $\\text{sen}\\,\\theta_2 = 0{,}665$ → $\\theta_2 \\approx 42^\\circ$.\n\nb) Se afasta (vai para um meio de índice menor).\n\n**Critérios:** a) 60%; b) 40%."),
 ("Calcule a velocidade da luz num vidro de índice 1,5 e o ângulo limite vidro–ar ($\\text{sen}\\,L = 1/1{,}5$).",
  None, None,
  "$v = c/n = 3{,}0 \\times 10^8 / 1{,}5 = 2{,}0 \\times 10^8$ m/s. $\\text{sen}\\,L \\approx 0{,}667$ → $L \\approx 42^\\circ$.\n\n**Critérios:** velocidade (50%); ângulo limite (50%)."),
 ("Um pescador que tenta acertar um peixe com uma lança mira onde vê o peixe e erra. Explique o erro e para onde ele deveria mirar.",
  None, None,
  "A luz que sai do peixe refrata ao passar da água para o ar e se afasta da normal; o cérebro prolonga os raios em linha reta e vê o peixe mais alto (mais raso) do que está. O pescador deve mirar abaixo de onde vê o peixe.\n\n**Critérios:** refração afastando da normal (50%); mirar mais abaixo (50%)."),
]

QUADRO = r"""
**Índice de refração:** $n = c/v$. Ar 1,00 · água 1,33 · vidro ≈ 1,5 · diamante 2,42.

**Lei de Snell:** $n_1 \,\text{sen}\,\theta_1 = n_2 \,\text{sen}\,\theta_2$ (ângulos com a normal).

- Para $n$ maior: aproxima da normal. Para $n$ menor: afasta.
- Incidência normal: não desvia. A frequência não muda.

**Reflexão total:** de $n$ maior para menor, com $\theta > L$; $\text{sen}\,L = n_{menor}/n_{maior}$.

- Água–ar ≈ 49°; vidro–ar ≈ 42°; diamante–ar ≈ 24°. Fibras ópticas, brilho do diamante.

**Dia a dia:** lápis quebrado; piscina mais rasa ($h_{ap} \approx h/1{,}33$); dispersão (arco-íris).

**Exemplo:** ar → água, 45°: $\text{sen}\,\theta_2 = 0{,}707/1{,}33 = 0{,}53$ → $\theta_2 \approx 32^\circ$.
"""
RODAPE = "Cabe em um quadro. Desenhe a fronteira, a normal e os raios ar → água e água → ar."
