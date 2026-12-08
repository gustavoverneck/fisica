"""
Fonte dos materiais de "potencial-descargas-atmosfericas".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/potencial-descargas-atmosfericas.py
"""
SLUG = "potencial-descargas-atmosfericas"
SERIE = "3-serie"
TEMA = "Potencial elétrico e descargas atmosféricas"
CODIGOS = "EM13CNT103FIS/ES (3ª série · Integral · 2º tri)"

Q = [
 ("A unidade de potencial elétrico, o volt, equivale a:",
  ["newton por coulomb.", "joule por coulomb.", "coulomb por segundo.", "watt por ampere ao quadrado.", "joule por segundo."],
  "B", "V = Ep/q."),
 ("O potencial elétrico perto de uma carga negativa é:",
  ["positivo.", "negativo.", "sempre zero.", "infinito em todo lugar.", "igual ao de uma carga positiva."],
  "B", "V = kQ/d com Q < 0."),
 ("Uma carga positiva solta num campo elétrico tende a ir:",
  ["para potenciais maiores.", "para potenciais menores.", "para onde o potencial é constante.", "para fora do campo sempre.", "para cima."],
  "B", "Como uma bola descendo um relevo."),
 ("Mover uma carga ao longo de uma equipotencial:",
  ["exige muito trabalho.", "não exige trabalho da força elétrica.", "muda o potencial.", "cria carga.", "só é possível no vácuo."],
  "B", "ddp nula."),
 ("O para-raios funciona porque:",
  ["atrai nuvens.", "oferece caminho seguro até a terra, aproveitando o poder das pontas.", "impede raios.", "absorve a chuva.", "isola o prédio."],
  "B", "Campo intenso na ponta e ligação à terra."),
 ("Segundo o ELAT/INPE, o Brasil é:",
  ["um país quase sem raios.", "o país com maior incidência de raios do mundo.", "o segundo país em raios da Europa.", "um país onde raios só caem no Sul.", "livre de mortes por raios."],
  "B", "Cerca de 78 milhões de raios por ano."),
 ("Duas placas paralelas, a 2,0 cm uma da outra, estão sob ddp de 300 V. O campo entre elas vale:",
  ["6 V/m.", "150 V/m.", "15 000 V/m.", "600 V/m.", "3 000 V/m."],
  "C", "$E = U/d = 300/0{,}020 = 15\\,000$ V/m."),
 ("Uma carga de $5{,}0\\ \\mu$C vai de um ponto a 120 V até outro a 20 V.\n\na) Qual a ddp?\n\nb) Qual o trabalho da força elétrica?",
  None, None,
  "a) $U = 120 - 20 = 100$ V.\n\nb) $W = qU = 5 \\times 10^{-6} \\cdot 100 = 5{,}0 \\times 10^{-4}$ J (positivo: a carga \"desceu\").\n\n**Critérios:** a) 40%; b) 60%."),
 ("Calcule o potencial a 30 cm de uma carga de $+3{,}0$ nC ($k = 9{,}0 \\times 10^9$).",
  None, None,
  "$V = kQ/d = 9 \\times 10^9 \\cdot 3 \\times 10^{-9}/0{,}30 = 90$ V.\n\n**Critérios:** fórmula (50%); resultado (50%)."),
 ("Durante uma tempestade, uma pessoa está num campo de futebol aberto. Usando o que aprendeu sobre raios e poder das pontas, explique dois cuidados que ela deve ter.",
  None, None,
  "Exemplos: sair do campo aberto e buscar abrigo numa construção ou num carro fechado (blindagem); não se abrigar sob árvores isoladas, que funcionam como pontas e atraem descargas; afastar-se de água e de estruturas metálicas altas.\n\n**Critérios:** dois cuidados corretos e justificados (50% cada)."),
]

QUADRO = r"""
**Potencial elétrico:** energia potencial por carga, $V = E_p/q$ (volt = J/C).

- Carga puntiforme: $V = kQ/d$ (com sinal; é escalar).

**ddp (tensão):** $U = V_A - V_B$; trabalho $W = qU$; campo uniforme $U = E\,d$.

- Pilha 1,5 V · bateria 12 V · tomada 127 ou 220 V.
- Equipotencial: mover carga não exige trabalho.

**Raios:** gelo e granizo separam cargas; base da nuvem em geral negativa; ar isola até cerca de 3 milhões de V/m. Brasil: cerca de 78 milhões de raios/ano (ELAT/INPE).

**Poder das pontas:** campo maior nas pontas → para-raios ligado à terra.

**Segurança:** evitar áreas abertas, árvores isoladas e água; abrigo em casa ou carro fechado.

**Exemplo:** $q = 2\ \mu$C, $U = 12$ V → $W = 2{,}4 \times 10^{-5}$ J.
"""
RODAPE = "Cabe em um quadro. Desenhe a nuvem, o solo com cargas e o para-raios."
