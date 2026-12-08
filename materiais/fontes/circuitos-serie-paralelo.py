"""
Fonte dos materiais de "circuitos-serie-paralelo".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/circuitos-serie-paralelo.py
"""
SLUG = "circuitos-serie-paralelo"
SERIE = "3-serie"
TEMA = "Circuitos em série, paralelo e misto"
CODIGOS = "EM13CNT103FIS/ES · EM13CNT107 (3ª série · Integral · 2º tri)"

Q = [
 ("Em uma associação em série, todos os resistores têm a mesma:",
  ["tensão.", "corrente.", "potência sempre.", "resistência sempre.", "cor."],
  "B", "Um único caminho."),
 ("Em uma associação em paralelo, todos os resistores têm a mesma:",
  ["corrente.", "tensão.", "resistência sempre.", "potência sempre.", "carga."],
  "B", "Ligados entre os mesmos dois pontos."),
 ("Resistores de 5 Ω, 10 Ω e 15 Ω em série têm resistência equivalente:",
  ["30 Ω.", "10 Ω.", "2,7 Ω.", "15 Ω.", "5 Ω."],
  "A", "Soma."),
 ("Dois resistores de 12 Ω em paralelo equivalem a:",
  ["24 Ω.", "12 Ω.", "6 Ω.", "3 Ω.", "144 Ω."],
  "C", "R/2."),
 ("Num pisca-pisca com lâmpadas em série, se uma queima:",
  ["só ela apaga.", "todas apagam.", "as outras brilham mais.", "nada muda.", "a corrente aumenta."],
  "B", "O circuito abre."),
 ("Ligando mais aparelhos num benjamim, a corrente total na tomada:",
  ["diminui.", "aumenta.", "não muda.", "zera.", "fica negativa."],
  "B", "Mais ramos em paralelo."),
 ("Curto-circuito é:",
  ["uma lâmpada queimada.", "um caminho de resistência quase nula, com corrente muito alta.", "um fio cortado.", "uma tomada desligada.", "um disjuntor desligado."],
  "B", "O disjuntor deve desligar."),
 ("Um resistor de 2 Ω está em série com um par em paralelo de 4 Ω e 4 Ω, ligados a 12 V.\n\na) Qual a resistência equivalente?\n\nb) Qual a corrente total e a corrente em cada resistor de 4 Ω?",
  None, None,
  "a) Paralelo: 4/2 = 2 Ω; total: 2 + 2 = 4 Ω.\n\nb) $i = 12/4 = 3{,}0$ A; o paralelo divide igualmente: 1,5 A em cada.\n\n**Critérios:** a) 50%; b) 50%."),
 ("Três lâmpadas iguais (10 Ω cada) estão em paralelo numa bateria de 12 V. Calcule a corrente em cada lâmpada e a corrente total. O que acontece com a corrente total se uma queimar?",
  None, None,
  "Cada uma: $12/10 = 1{,}2$ A. Total: 3,6 A. Se uma queimar, as outras continuam com 1,2 A cada; o total cai para 2,4 A.\n\n**Critérios:** correntes (60%); efeito da queima (40%)."),
 ("Explique por que a instalação elétrica de uma casa é feita em paralelo, e não em série.",
  None, None,
  "Em paralelo, cada aparelho recebe a tensão da rede (127 V ou 220 V) e funciona de modo independente: desligar ou queimar um não afeta os outros. Em série, a tensão se dividiria entre os aparelhos e, se um fosse desligado, todos parariam.\n\n**Critérios:** mesma tensão (50%); independência (50%)."),
]

QUADRO = r"""
**Série** (um caminho):

- mesma corrente; $U = U_1 + U_2 + \dots$; $R_{eq} = R_1 + R_2 + \dots$
- um abre → todos param.

**Paralelo** (caminhos lado a lado):

- mesma tensão; $i = i_1 + i_2 + \dots$; $\dfrac{1}{R_{eq}} = \dfrac{1}{R_1} + \dfrac{1}{R_2} + \dots$
- dois: $R_{eq} = \dfrac{R_1 R_2}{R_1 + R_2}$; n iguais: $R/n$.
- um abre → os outros continuam.

**Misto:** resolva o paralelo primeiro, depois a série.

**Casa:** tudo em paralelo; mais aparelhos → mais corrente total → sobrecarga; curto-circuito → disjuntor.

**Exemplo:** 4 Ω + (6 Ω ∥ 3 Ω) em 12 V → $R_{eq} = 6\ \Omega$, $i = 2{,}0$ A; $i_6 \approx 0{,}67$ A, $i_3 \approx 1{,}33$ A.
"""
RODAPE = "Cabe em um quadro. Desenhe os três circuitos com três lâmpadas."
