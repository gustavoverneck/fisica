"""
Fonte dos materiais de "carga-condutores-isolantes".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/carga-condutores-isolantes.py
"""
SLUG = "carga-condutores-isolantes"
SERIE = "3-serie"
TEMA = "Carga elétrica, condutores e isolantes"
CODIGOS = "EM13CNT106 · EM13CNT205FISd/ES · EM13CNT307 (3ª série · Integral · 1º tri)"

Q = [
 ("Um corpo eletricamente neutro tem:",
  ["nenhuma carga.", "o mesmo número de prótons e de elétrons.", "só nêutrons.", "mais prótons que elétrons.", "mais elétrons que prótons."],
  "B", "As cargas se compensam."),
 ("Um corpo fica eletrizado positivamente quando:",
  ["ganha prótons.", "perde elétrons.", "ganha elétrons.", "perde prótons.", "ganha nêutrons."],
  "B", "Os prótons não saem do núcleo."),
 ("Duas esferas com cargas negativas, próximas uma da outra:",
  ["se atraem.", "se repelem.", "não interagem.", "ficam neutras.", "trocam prótons."],
  "B", "Mesmo sinal: repulsão."),
 ("A carga elétrica de qualquer corpo é:",
  ["qualquer valor.", "um múltiplo inteiro da carga elementar.", "sempre positiva.", "sempre zero.", "medida em volts."],
  "B", "$Q = n \\cdot e$."),
 ("São bons condutores elétricos:",
  ["borracha e plástico.", "cobre e alumínio.", "vidro e madeira seca.", "ar seco e isopor.", "porcelana e papel."],
  "B", "Metais têm elétrons livres."),
 ("Nos metais, a condução elétrica acontece pelo movimento de:",
  ["prótons.", "elétrons livres.", "nêutrons.", "núcleos inteiros.", "íons positivos."],
  "B", "Os núcleos ficam fixos."),
 ("Em dias secos, levamos mais choques ao tocar metais porque:",
  ["o metal esquenta.", "o ar seco dificulta que a carga do corpo escape aos poucos.", "o corpo produz carga.", "a maçaneta fica ligada à rede.", "a umidade cria cargas."],
  "B", "O ar úmido ajuda a descarregar lentamente."),
 ("Um corpo tem carga $Q = -4{,}8\\ \\mu$C ($e = 1{,}6 \\times 10^{-19}$ C).\n\na) Ele ganhou ou perdeu elétrons?\n\nb) Quantos?",
  None, None,
  "a) Ganhou (carga negativa).\n\nb) $n = 4{,}8 \\times 10^{-6}/1{,}6 \\times 10^{-19} = 3{,}0 \\times 10^{13}$ elétrons.\n\n**Critérios:** a) 30%; b) 70%."),
 ("Duas esferas idênticas, uma com $+6\\ \\mu$C e outra com $-2\\ \\mu$C, são postas em contato e depois separadas. Qual a carga final de cada uma? Use a conservação da carga.",
  None, None,
  "Carga total: $+6 - 2 = +4\\ \\mu$C. Esferas idênticas dividem igualmente: $+2\\ \\mu$C cada.\n\n**Critérios:** conservação (50%); divisão igual (50%)."),
 ("Explique por que os fios elétricos são feitos de cobre e cobertos de plástico.",
  None, None,
  "O cobre é condutor (tem elétrons livres) e deixa a corrente passar com facilidade. O plástico é isolante (elétrons presos) e impede que a corrente passe para quem toca o fio ou para outros fios, evitando choques e curtos-circuitos.\n\n**Critérios:** cobre condutor (50%); plástico isolante e segurança (50%)."),
]

QUADRO = r"""
**Átomo:** prótons (+) no núcleo; elétrons (−) em volta.

- Neutro: nº prótons = nº elétrons.
- Eletrizado: **ganhou** elétrons (−) ou **perdeu** elétrons (+). Prótons não saem.
- Mesmo sinal: repulsão. Sinais opostos: atração.

**Quantização:** $Q = n \cdot e$, com $e = 1{,}6 \times 10^{-19}$ C. **Conservação:** a carga total não muda.

**Condutores** (elétrons livres): metais, grafite, corpo humano, água com sais.
**Isolantes** (elétrons presos): plástico, borracha, vidro, madeira seca.

**Choque na maçaneta:** atrito eletriza o corpo; a carga escoa de repente pelo metal.

**Exemplo:** $Q = -3{,}2\ \mu$C → $n = 3{,}2 \times 10^{-6}/1{,}6 \times 10^{-19} = 2 \times 10^{13}$ elétrons a mais.
"""
RODAPE = "Cabe em um quadro. Desenhe o metal com elétrons livres e o plástico com elétrons presos."
