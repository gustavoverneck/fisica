"""
Fonte dos materiais de "fenomenos-ondulatorios".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/fenomenos-ondulatorios.py
"""
SLUG = "fenomenos-ondulatorios"
SERIE = "2-serie"
TEMA = "Fenômenos ondulatórios"
CODIGOS = "EM13CNT303FISb/ES · EM13CNT103 (2ª série · Integral · 3º tri)"

Q = [
 ("O eco é um exemplo de:",
  ["refração.", "reflexão.", "difração.", "polarização.", "interferência destrutiva."],
  "B", "O som volta após bater num obstáculo."),
 ("Na reflexão de uma onda:",
  ["a frequência muda.", "o ângulo de reflexão é igual ao de incidência.", "a velocidade dobra.", "a onda muda de meio.", "a onda desaparece."],
  "B", "Medidos a partir da normal."),
 ("Quando uma onda passa de um meio para outro (refração), não muda:",
  ["a velocidade.", "o comprimento de onda.", "a frequência.", "a direção, nunca.", "nada muda."],
  "C", "A frequência é definida pela fonte."),
 ("Ondas do mar chegando à água rasa ficam:",
  ["mais rápidas, com cristas mais afastadas.", "mais lentas, com cristas mais próximas.", "com frequência maior.", "paradas.", "sem crista."],
  "B", "Refração: v diminui, λ diminui."),
 ("A difração é mais intensa quando:",
  ["a abertura é muito maior que o comprimento de onda.", "a abertura tem tamanho parecido com o comprimento de onda.", "não há obstáculo.", "a onda é longitudinal.", "a frequência é zero."],
  "B", "Abertura ≈ λ."),
 ("Fones com cancelamento de ruído funcionam por:",
  ["reflexão.", "interferência destrutiva.", "difração.", "refração.", "polarização."],
  "B", "Produzem um som invertido que anula o ruído."),
 ("Qual onda NÃO pode ser polarizada?",
  ["Luz.", "Onda de rádio.", "Onda transversal numa corda.", "Som no ar.", "Micro-ondas."],
  "D", "Só ondas transversais polarizam; o som no ar é longitudinal."),
 ("Uma onda passa do ar (340 m/s) para a água (cerca de 1 500 m/s) com frequência de 500 Hz.\n\na) Qual o comprimento de onda no ar?\n\nb) E na água?",
  None, None,
  "a) $\\lambda = 340/500 = 0{,}68$ m.\n\nb) A frequência não muda: $\\lambda = 1\\,500/500 = 3{,}0$ m.\n\n**Critérios:** a) 40%; b) 60% (incluindo f constante)."),
 ("Dois pulsos iguais, um com crista para cima e outro para baixo, viajam numa corda em sentidos opostos. Descreva o que acontece no encontro e depois dele.",
  None, None,
  "No encontro, os deslocamentos se somam e se anulam: a corda fica quase reta naquele instante (interferência destrutiva). Depois, cada pulso continua seu caminho com a mesma forma: as ondas não se destroem.\n\n**Critérios:** anulação no encontro (50%); pulsos seguem iguais (50%)."),
 ("Explique por que conseguimos ouvir uma música vinda de outra sala, com a porta aberta, mesmo sem ver o aparelho de som.",
  None, None,
  "O som tem comprimento de onda de centímetros a metros, parecido com o tamanho da porta: sofre difração forte e se espalha depois da abertura, chegando até nós. A luz tem λ minúsculo e quase não contorna: só a vemos em linha reta.\n\n**Critérios:** difração (40%); comparação de λ do som e da luz (60%)."),
]

QUADRO = r"""
**Reflexão:** volta ao mesmo meio; ângulo de incidência = ângulo de reflexão. Eco, sonar.

**Refração:** muda de meio → muda $v$ e $\lambda$; **$f$ constante**. Mar mais lento na água rasa.

**Difração:** contorna obstáculos e se espalha após aberturas; forte quando abertura ≈ $\lambda$.

- Ouvimos atrás do muro (λ do som grande), mas não vemos (λ da luz minúsculo).

**Interferência:** ondas se somam no encontro.

- Construtiva: crista + crista. Destrutiva: crista + vale (cancelamento de ruído).
- Depois, cada onda segue igual.

**Polarização:** filtro deixa passar uma direção de vibração; só ondas transversais (luz sim, som não).

**Exemplo:** som de 500 Hz: ar $\lambda = 340/500 = 0{,}68$ m; água $\lambda = 1\,500/500 = 3{,}0$ m.
"""
RODAPE = "Cabe em um quadro. Desenhe a fenda estreita (ondas em arco) e a larga (ondas quase retas)."
