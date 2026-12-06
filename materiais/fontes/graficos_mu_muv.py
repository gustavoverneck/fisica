"""
Fonte dos materiais de "graficos-mu-muv".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/graficos_mu_muv.py
"""
SLUG = "graficos-mu-muv"
SERIE = "1-serie"
TEMA = "Gráficos do MU e do MUV"
CODIGOS = "EM13CNT205FISb/ES · EM13CNT301FISa/ES · EM13CNT204FISa/ES (1ª série · Integral); EM13CNT301FISa/ES (1ª série · Técnico)"

Q = [
 ("Num gráfico posição × tempo, uma reta horizontal indica que o corpo:",
  ["está parado.", "anda com velocidade constante.", "está acelerando.", "está freando.", "anda numa estrada plana."],
  "A", "A posição não muda com o tempo: o corpo está parado."),
 ("Num gráfico s × t, uma reta que desce indica:",
  ["um corpo descendo uma ladeira.", "um corpo parado.", "movimento para trás, com velocidade constante.", "aceleração negativa.", "velocidade aumentando."],
  "C", "A posição diminui igualmente a cada segundo: velocidade constante e negativa. O gráfico não mostra o formato do caminho."),
 ("Num gráfico velocidade × tempo, a inclinação da linha representa:",
  ["a posição.", "o deslocamento.", "a aceleração.", "o tempo total.", "a distância até a origem."],
  "C", "$a = \\dfrac{\\Delta v}{\\Delta t}$, que é a inclinação do gráfico v × t."),
 ("Num gráfico v × t, a área entre a linha e o eixo do tempo representa:",
  ["a aceleração.", "o deslocamento.", "a velocidade média.", "o instante final.", "a massa."],
  "B", "Para o MU, área = $v \\cdot \\Delta t = \\Delta s$; a ideia vale para qualquer gráfico v × t."),
 ("No MU, o gráfico velocidade × tempo é:",
  ["uma reta inclinada.", "uma curva.", "uma reta horizontal.", "uma reta vertical.", "um ponto."],
  "C", "A velocidade é constante: a linha é horizontal."),
 ("No MUV com aceleração positiva, partindo do repouso, o gráfico s × t é:",
  ["uma reta horizontal.", "uma reta inclinada.", "uma curva cada vez mais inclinada.", "uma curva cada vez menos inclinada.", "uma reta vertical."],
  "C", "A velocidade (inclinação) aumenta com o tempo: a curva fica cada vez mais inclinada."),
 ("Um ciclista tem velocidade constante de 5 m/s durante 8 s. A área sob o gráfico v × t nesse intervalo é:",
  ["13 m", "40 m", "1,6 m", "3 m", "80 m"],
  "B", "Retângulo: $5 \\cdot 8 = 40$ m, que é o deslocamento."),
 ("Um carro, a 15 m/s, freia com aceleração constante e para em 6 s.\n\na) Desenhe o gráfico v × t.\n\nb) Calcule a aceleração.\n\nc) Calcule a distância percorrida durante a freada.",
  None, None,
  "a) Reta descendo de 15 m/s (t = 0) até 0 (t = 6 s).\n\nb) $a = \\dfrac{0 - 15}{6} = -2{,}5$ m/s².\n\nc) Área do triângulo: $\\dfrac{6 \\cdot 15}{2} = 45$ m.\n\n**Critérios:** a) 30%; b) 30%; c) 40%."),
 ("Um ônibus parte do repouso e atinge 10 m/s em 5 s; anda 20 s a 10 m/s; depois freia até parar em 5 s.\n\na) Desenhe o gráfico v × t.\n\nb) Calcule o deslocamento total.",
  None, None,
  "a) Trapézio: sobe de 0 a 10 m/s (0 a 5 s), fica em 10 m/s (5 a 25 s), desce a 0 (25 a 30 s).\n\nb) $\\dfrac{5 \\cdot 10}{2} + 20 \\cdot 10 + \\dfrac{5 \\cdot 10}{2} = 25 + 200 + 25 = 250$ m.\n\n**Critérios:** a) gráfico com três trechos (40%); b) áreas e soma (60%)."),
 ("Uma pessoa sai de casa, anda 10 min até a padaria, fica 5 min lá e volta para casa em 10 min.\n\na) Esboce o gráfico s × t (origem em casa).\n\nb) Explique por que o gráfico tem um trecho horizontal e um trecho descendo.",
  None, None,
  "a) Reta subindo (0 a 10 min), reta horizontal (10 a 15 min), reta descendo até s = 0 (15 a 25 min).\n\nb) Horizontal: posição constante, a pessoa está parada na padaria. Descendo: a posição diminui, ela volta em direção à origem.\n\n**Critérios:** a) três trechos corretos (60%); b) interpretação (40%)."),
]

QUADRO = r"""
## GRÁFICOS DO MU E DO MUV

O gráfico mostra como uma grandeza muda com o tempo. **Não é a trajetória.**

## POSIÇÃO × TEMPO (s × t)

- Inclinação = **velocidade**
- Reta subindo: MU para frente · reta descendo: MU para trás · horizontal: parado
- Curva: MUV (a inclinação muda)

## VELOCIDADE × TEMPO (v × t)

- Inclinação = **aceleração**: $a = \dfrac{\Delta v}{\Delta t}$
- Área sob a linha = **deslocamento**: $\Delta s = \text{área}$
- MU: reta horizontal · MUV: reta inclinada

## ACELERAÇÃO × TEMPO (a × t)

MU: $a = 0$ · MUV: reta horizontal ($a$ constante)

## EXEMPLO

0 a 20 m/s em 4 s, depois 6 s a 20 m/s: $a = 5$ m/s²; $\Delta s = \dfrac{4 \cdot 20}{2} + 6 \cdot 20 = 160$ m.
"""
RODAPE = "Cabe em um quadro. Desenhe pequenos gráficos ao lado de cada caso."
