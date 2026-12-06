"""
Fonte dos materiais de "lancamentos".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/lancamentos.py
"""
SLUG = "lancamentos"
SERIE = "1-serie"
TEMA = "Lançamento horizontal e oblíquo"
CODIGOS = "EM13CNT204FISa/ES · EM13CNT301FISa/ES · EM13CNT205FISb/ES (1ª série · Integral); EM13CNT301FISa/ES (1ª série · Técnico)"

Q = [
 ("Sem resistência do ar, a componente horizontal do movimento de um projétil é:",
  ["uma queda livre.", "um MU.", "um MUV acelerado.", "um repouso.", "um movimento circular."],
  "B", "Nada age na horizontal: a velocidade horizontal é constante."),
 ("Uma bola é solta e outra é lançada horizontalmente, da mesma altura e no mesmo instante. Sem ar:",
  ["a solta chega antes.", "a lançada chega antes.", "chegam juntas.", "a mais pesada chega antes.", "depende da velocidade da lançada."],
  "C", "Na vertical, as duas fazem a mesma queda livre."),
 ("No lançamento horizontal, o tempo de queda depende:",
  ["só da velocidade horizontal.", "só da altura.", "da massa.", "da altura e da velocidade horizontal.", "do formato da trajetória."],
  "B", "$h = g t^2 / 2$: só a altura (e $g$)."),
 ("No ponto mais alto de um lançamento oblíquo, a velocidade da bola é:",
  ["zero.", "só vertical.", "só horizontal.", "máxima.", "igual à inicial."],
  "C", "A componente vertical zera; a horizontal continua."),
 ("Uma pedra rola para fora de um muro de 5 m de altura ($g = 10$ m/s²). Ela leva para cair:",
  ["0,5 s", "1,0 s", "2,0 s", "5,0 s", "10 s"],
  "B", "$5 = 10 t^2 / 2 \\Rightarrow t^2 = 1 \\Rightarrow t = 1{,}0$ s."),
 ("Se a pedra da questão anterior sai a 3 m/s na horizontal, ela toca o chão a que distância do muro?",
  ["1,5 m", "3,0 m", "5,0 m", "15 m", "0,3 m"],
  "B", "$x = 3 \\cdot 1{,}0 = 3{,}0$ m."),
 ("Saindo e chegando no mesmo nível, sem ar, o ângulo que dá o maior alcance é:",
  ["15°", "30°", "45°", "60°", "90°"],
  "C", "O alcance é máximo a 45°."),
 ("Um avião voa a 100 m/s, na horizontal, a 500 m de altura, e solta uma caixa de mantimentos ($g = 10$ m/s²; despreze o ar).\n\na) Quanto tempo a caixa leva para chegar ao chão?\n\nb) Quantos metros antes do alvo a caixa deve ser solta?\n\nc) Onde está o avião quando a caixa toca o chão?",
  None, None,
  "a) $500 = 5 t^2 \\Rightarrow t = 10$ s.\n\nb) $x = 100 \\cdot 10 = 1\\,000$ m antes do alvo.\n\nc) Bem em cima da caixa: os dois têm a mesma velocidade horizontal.\n\n**Critérios:** a) 35%; b) 35%; c) 30%."),
 ("Um jogador chuta uma bola a 20 m/s, a 30° da horizontal ($\\cos 30° \\approx 0{,}87$; $\\operatorname{sen} 30° = 0{,}50$; $g = 10$ m/s²).\n\na) Calcule $v_x$ e $v_y$ iniciais.\n\nb) Calcule o tempo de subida e a altura máxima.\n\nc) Calcule o alcance.",
  None, None,
  "a) $v_x \\approx 17{,}4$ m/s; $v_y = 10$ m/s.\n\nb) Subida: $10 / 10 = 1{,}0$ s. Altura: $10 \\cdot 1^2 / 2 = 5{,}0$ m.\n\nc) Voo de 2,0 s: $17{,}4 \\cdot 2{,}0 \\approx 35$ m.\n\n**Critérios:** a) 30%; b) 35%; c) 35%."),
 ("Explique, usando a independência dos movimentos, por que uma bola lançada para cima por uma pessoa dentro de um ônibus em movimento reto e constante cai de volta na mão dela.",
  None, None,
  "A bola sai da mão já com a mesma velocidade horizontal do ônibus e da pessoa. Na horizontal ela faz MU com essa velocidade, acompanhando a mão; na vertical, sobe e desce. Por isso volta à mão.\n\n**Critérios:** velocidade horizontal compartilhada (50%); separação horizontal/vertical (50%)."),
]

QUADRO = r"""
## LANÇAMENTOS (sem resistência do ar, $g = 10$ m/s²)

**Independência:** horizontal = **MU** · vertical = **queda livre**. O mesmo tempo vale para os dois.

## HORIZONTAL

$x = v_0\, t$  ·  $y = \dfrac{g\, t^2}{2}$

Tempo de queda: depende **só da altura**.

## OBLÍQUO

$v_x = v_0 \cos\theta$ (constante)  ·  $v_y = v_0 \operatorname{sen}\theta$ (perde 10 m/s a cada s)

- No ponto mais alto: $v_y = 0$, sobra $v_x$.
- Mesmo nível: maior alcance a **45°**.

## EXEMPLO

Mesa de 1,25 m, bola a 2,0 m/s: $t = 0{,}5$ s; $x = 1{,}0$ m.
"""
RODAPE = "Cabe em um quadro. Desenhe a parábola com as setas de vx e vy."
