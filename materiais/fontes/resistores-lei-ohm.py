"""
Fonte dos materiais de "resistores-lei-ohm".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/resistores-lei-ohm.py
"""
SLUG = "resistores-lei-ohm"
SERIE = "3-serie"
TEMA = "Resistores e Lei de Ohm"
CODIGOS = "EM13CNT103FIS/ES · EM13CNT107 · EM13CNT205FISd/ES (3ª série · Integral)"

Q = [
 ("A unidade de resistência elétrica é:",
  ["volt.", "ohm.", "ampere.", "watt.", "coulomb."],
  "B", "Ω = V/A."),
 ("Num resistor ôhmico, o gráfico U × i é:",
  ["uma parábola.", "uma reta que passa pela origem.", "uma reta horizontal.", "um círculo.", "uma curva que cai."],
  "B", "R constante."),
 ("Um resistor de 20 Ω ligado a 10 V é percorrido por uma corrente de:",
  ["200 A.", "2 A.", "0,5 A.", "30 A.", "10 A."],
  "C", "$i = 10/20 = 0{,}5$ A."),
 ("Aumentando o comprimento de um fio (mesmo material e espessura), sua resistência:",
  ["diminui.", "aumenta.", "não muda.", "zera.", "muda de sinal."],
  "B", "$R \\propto L$."),
 ("Fios mais grossos têm resistência:",
  ["maior.", "menor.", "igual.", "infinita.", "negativa."],
  "B", "$R \\propto 1/A$."),
 ("Os fios das casas são de cobre porque o cobre tem:",
  ["resistividade alta.", "resistividade baixa.", "massa pequena.", "cor bonita.", "magnetismo."],
  "B", "Conduz bem."),
 ("Ligado sempre na mesma tomada, o chuveiro esquenta mais quando sua resistência:",
  ["aumenta.", "diminui.", "não muda.", "é infinita.", "é negativa."],
  "B", "$P = U^2/R$ com U fixa."),
 ("Um fio de cobre ($\\rho = 1{,}7 \\times 10^{-8}\\ \\Omega\\cdot$m) tem 10 m e seção de 1,5 mm².\n\na) Calcule sua resistência.\n\nb) Qual a tensão sobre ele quando passa uma corrente de 20 A?",
  None, None,
  "a) $R = 1{,}7 \\times 10^{-8} \\cdot 10/1{,}5 \\times 10^{-6} \\approx 0{,}11\\ \\Omega$.\n\nb) $U = Ri = 0{,}11 \\cdot 20 \\approx 2{,}3$ V.\n\n**Critérios:** a) 60% (conversão de mm²); b) 40%."),
 ("A tabela mostra medidas num componente: (2 V; 0,1 A), (4 V; 0,2 A), (6 V; 0,3 A). Ele é ôhmico? Qual sua resistência?",
  None, None,
  "U/i é constante: 2/0,1 = 4/0,2 = 6/0,3 = 20 Ω. É ôhmico, com R = 20 Ω.\n\n**Critérios:** verificar razão constante (60%); valor (40%)."),
 ("Explique por que, num chuveiro, mudar de verão para inverno aumenta o aquecimento, mesmo diminuindo a resistência.",
  None, None,
  "A tensão da tomada é fixa. Com resistência menor, a corrente $i = U/R$ aumenta, e a potência $P = U^2/R$ também. No inverno, a corrente percorre um trecho menor do fio, com R menor: mais potência, água mais quente.\n\n**Critérios:** tensão fixa (30%); relação i ou P com R (50%); trecho menor (20%)."),
]

QUADRO = r"""
**Resistência:** dificuldade à passagem da corrente; ohm (Ω) = V/A.

**1ª lei de Ohm:** $U = R \cdot i$. Ôhmico: R constante, gráfico U × i é reta.

**2ª lei de Ohm:** $R = \rho\,\dfrac{L}{A}$.

- Comprido → R maior; grosso → R menor.
- Cobre: $\rho \approx 1{,}7 \times 10^{-8}\ \Omega\cdot$m (fios). Nicromo: $\approx 1{,}1 \times 10^{-6}\ \Omega\cdot$m (resistências).

**Chuveiro:** U fixa; $P = U^2/R$; inverno = trecho menor = R menor = mais quente.

**Não ôhmicos:** lâmpada incandescente, LED. **Reostato:** R ajustável.

**Exemplo:** nicromo, 1,0 m, 0,10 mm² → $R = 11\ \Omega$; com 12 V → $i \approx 1{,}1$ A.
"""
RODAPE = "Cabe em um quadro. Desenhe o gráfico U × i de um resistor ôhmico."
