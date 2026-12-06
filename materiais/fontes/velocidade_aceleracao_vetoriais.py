"""
Fonte dos materiais de "velocidade-aceleracao-vetoriais".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/velocidade_aceleracao_vetoriais.py
"""
SLUG = "velocidade-aceleracao-vetoriais"
SERIE = "1-serie"
TEMA = "Velocidade e aceleração vetoriais"
CODIGOS = "EM13CNT204FISa/ES · EM13CNT301FISa/ES · EM13CNT205FISb/ES (1ª série · Integral); EM13CNT301FISa/ES (1ª série · Técnico)"

Q = [
 ("A velocidade média vetorial é calculada dividindo:",
  ["a distância percorrida pelo tempo.", "o deslocamento pelo tempo.", "a aceleração pelo tempo.", "o tempo pelo deslocamento.", "a distância pelo deslocamento."],
  "B", "$\\vec v_m = \\Delta \\vec r / \\Delta t$."),
 ("Um atleta dá uma volta completa numa pista de 400 m em 80 s. Sua velocidade média vetorial nessa volta é:",
  ["5 m/s", "zero", "320 m/s", "0,2 m/s", "400 m/s"],
  "B", "Ele termina onde começou: deslocamento nulo."),
 ("No mesmo caso, a velocidade média escalar do atleta é:",
  ["zero", "4 m/s", "5 m/s", "8 m/s", "480 m/s"],
  "C", "$400 / 80 = 5$ m/s."),
 ("Em cada instante, a velocidade de um corpo em trajetória curva é:",
  ["apontada para o centro da curva.", "apontada para fora da curva.", "tangente à trajetória.", "sempre vertical.", "nula."],
  "C", "A velocidade é tangente à trajetória."),
 ("Um carro faz uma curva com o velocímetro marcando sempre 40 km/h. Podemos afirmar que:",
  ["não há aceleração, pois o módulo é constante.", "há aceleração, pois a direção da velocidade muda.", "a aceleração aponta para fora da curva.", "a velocidade aponta para o centro.", "o carro está freando."],
  "B", "Mudança de direção é mudança do vetor velocidade: há aceleração centrípeta."),
 ("A aceleração centrípeta aponta:",
  ["para fora da curva.", "no sentido da velocidade.", "contra a velocidade.", "para o centro da curva.", "para cima."],
  "D", "Ela muda a direção da velocidade, puxando a trajetória para o centro."),
 ("Uma moto faz uma curva de raio 50 m a 10 m/s. Sua aceleração centrípeta é:",
  ["0,2 m/s²", "2 m/s²", "5 m/s²", "500 m/s²", "20 m/s²"],
  "B", "$a_{cp} = 10^2 / 50 = 2$ m/s²."),
 ("Uma pessoa caminha 80 m para o leste e depois 60 m para o norte, em 50 s.\n\na) Calcule a distância e o módulo do deslocamento.\n\nb) Calcule a velocidade média escalar e o módulo da velocidade média vetorial.",
  None, None,
  "a) Distância: $80 + 60 = 140$ m. Deslocamento: $\\sqrt{80^2 + 60^2} = 100$ m.\n\nb) Escalar: $140 / 50 = 2{,}8$ m/s. Vetorial: $100 / 50 = 2{,}0$ m/s.\n\n**Critérios:** a) 50%; b) 50%."),
 ("Um carro faz uma curva de raio 100 m.\n\na) Calcule a aceleração centrípeta a 10 m/s e a 20 m/s.\n\nb) Explique, com esse resultado, por que é perigoso fazer curvas em alta velocidade.",
  None, None,
  "a) $10^2 / 100 = 1$ m/s²; $20^2 / 100 = 4$ m/s².\n\nb) Dobrar a velocidade quadruplica a aceleração necessária. Quem garante essa aceleração é o atrito dos pneus; se ele não basta, o carro sai pela tangente.\n\n**Critérios:** a) 50%; b) relação $v^2$ e atrito (50%)."),
 ("Na brincadeira de girar uma pedra presa num barbante, o barbante arrebenta quando a pedra passa pelo ponto mais à direita do círculo.\n\na) Para onde a pedra sai? Faça um desenho.\n\nb) Justifique com a ideia de velocidade vetorial.",
  None, None,
  "a) Sai pela tangente: no ponto mais à direita, para cima ou para baixo, conforme o sentido do giro (não para fora, na direção do raio).\n\nb) Sem o barbante, não há aceleração centrípeta; a pedra segue com a velocidade que tinha, que é tangente à trajetória.\n\n**Critérios:** a) desenho tangente (50%); b) justificativa (50%)."),
]

QUADRO = r"""
## VELOCIDADE E ACELERAÇÃO VETORIAIS

**Velocidade média escalar:** distância ÷ tempo.

**Velocidade média vetorial:** $\vec v_m = \dfrac{\Delta \vec r}{\Delta t}$ (deslocamento ÷ tempo).

Volta completa: deslocamento zero → $\vec v_m = \vec 0$.

## VELOCIDADE NA CURVA

Sempre **tangente** à trajetória.

## ACELERAÇÃO

- Muda o **módulo** da velocidade: acelerar ou frear.
- Muda a **direção**: aceleração centrípeta, para o centro.

$a_{cp} = \dfrac{v^2}{R}$

## EXEMPLO

Curva de raio 40 m a 20 m/s: $a_{cp} = 400 / 40 = 10$ m/s².
"""
RODAPE = "Cabe em um quadro. Desenhe um círculo com as setas de v (tangente) e a (para o centro)."
