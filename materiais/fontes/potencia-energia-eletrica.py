"""
Fonte dos materiais de "potencia-energia-eletrica".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/potencia-energia-eletrica.py
"""
SLUG = "potencia-energia-eletrica"
SERIE = "3-serie"
TEMA = "Potência e energia elétrica"
CODIGOS = "EM13CNT103FIS/ES · EM13CNT107 (3ª série · Integral · 2º tri)"

Q = [
 ("A potência elétrica de um aparelho é dada por:",
  ["$P = U/i$.", "$P = U \\cdot i$.", "$P = i/U$.", "$P = U + i$.", "$P = Q/t$ sempre."],
  "B", "Tensão vezes corrente."),
 ("O kWh é unidade de:",
  ["potência.", "energia.", "corrente.", "tensão.", "resistência."],
  "B", "kW × h."),
 ("1 kWh equivale a:",
  ["1 000 J.", "3 600 J.", "$3{,}6 \\times 10^6$ J.", "60 J.", "1 J."],
  "C", "1 000 W × 3 600 s."),
 ("Uma lâmpada de 60 W ligada por 10 h consome:",
  ["6 kWh.", "0,6 kWh.", "600 kWh.", "0,06 kWh.", "60 kWh."],
  "B", "$0{,}06 \\times 10 = 0{,}6$ kWh."),
 ("Um aparelho de 2 200 W em 220 V é percorrido por uma corrente de:",
  ["10 A.", "0,1 A.", "484 A.", "2 A.", "22 A."],
  "A", "$i = P/U$."),
 ("O disjuntor serve para:",
  ["aumentar a tensão.", "desligar o circuito quando a corrente passa do limite.", "medir o consumo.", "guardar energia.", "transformar CA em CC."],
  "B", "Proteção contra sobrecorrente."),
 ("A etiqueta do Inmetro num aparelho informa principalmente:",
  ["a cor do aparelho.", "a classe de eficiência e o consumo de energia.", "a tensão da casa.", "o preço da energia.", "a corrente da rede."],
  "B", "Ajuda a comparar aparelhos."),
 ("Uma família usa um chuveiro de 4 400 W durante 40 minutos por dia.\n\na) Qual a energia consumida em 30 dias?\n\nb) Com tarifa de R\\$ 0,80 por kWh, quanto custa?",
  None, None,
  "a) $E = 4{,}4\\ \\text{kW} \\times (40/60)\\ \\text{h} \\times 30 = 88$ kWh.\n\nb) Custo $= 88 \\times 0{,}80 = $ R\\$ 70,40.\n\n**Critérios:** a) 60%; b) 40%."),
 ("Um resistor de 10 Ω é percorrido por 2,0 A. Calcule a potência dissipada de duas formas: com $P = Ri^2$ e com $P = Ui$.",
  None, None,
  "$P = Ri^2 = 10 \\cdot 4 = 40$ W. $U = Ri = 20$ V; $P = Ui = 20 \\cdot 2 = 40$ W. Mesmo resultado.\n\n**Critérios:** cada forma correta (50% cada)."),
 ("Explique por que trocar 10 lâmpadas incandescentes de 60 W por LEDs de 9 W reduz a conta, e calcule a economia mensal com 5 h de uso por dia.",
  None, None,
  "Os LEDs iluminam parecido com menos potência. Economia de potência: $10 \\times (60 - 9) = 510$ W. Energia: $0{,}51 \\times 5 \\times 30 = 76{,}5$ kWh por mês.\n\n**Critérios:** explicação (40%); cálculo (60%)."),
]

QUADRO = r"""
**Potência elétrica:** $P = U \cdot i$ (W = J/s). Resistor: $P = R\,i^2 = U^2/R$.

**Energia:** $E = P \cdot \Delta t$. Com kW e h → **kWh**. 1 kWh $= 3{,}6 \times 10^6$ J.

**Conta de luz:** cobra energia (kWh) × tarifa. Potência e tempo importam.

**Eficiência:** etiqueta do Inmetro (classe e consumo); selo Procel; LED; banho curto; standby.

**Corrente:** $i = P/U$. Chuveiro 5 500 W: 25 A em 220 V; cerca de 43 A em 127 V → fios grossos e disjuntor.

**Exemplo:** 5 500 W, 15 min/dia, 30 dias → $5{,}5 \times 7{,}5 \approx 41$ kWh.
"""
RODAPE = "Cabe em um quadro. Monte com a turma a tabela de consumo de uma casa."
