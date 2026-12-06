"""
Fonte dos materiais de "queda-livre".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/queda_livre.py
"""
SLUG = "queda-livre"
SERIE = "1-serie"
TEMA = "Queda livre e lançamento vertical"
CODIGOS = "EM13CNT301FISa/ES · EM13CNT204FISa/ES · EM13CNT205FISb/ES (1ª série · Integral); EM13CNT301FISa/ES (1ª série · Técnico)"

Q = [
 ("No vácuo, uma bola de ferro e uma pena são soltas da mesma altura, no mesmo instante. Então:",
  ["a bola chega primeiro.", "a pena chega primeiro.", "as duas chegam juntas.", "a pena flutua.", "a bola cai com velocidade constante."],
  "C", "Sem ar, todos os corpos caem com a mesma aceleração $g$."),
 ("Desprezando o ar, a cada segundo de queda livre a velocidade de um corpo aumenta cerca de:",
  ["1 m/s", "5 m/s", "10 m/s", "20 m/s", "100 m/s"],
  "C", "$g \\approx 10$ m/s²: a velocidade aumenta 10 m/s a cada segundo."),
 ("Uma bola é lançada para cima. No ponto mais alto da trajetória, a velocidade e a aceleração são:",
  ["$v = 0$ e $a = 0$", "$v = 0$ e $a = g$, para baixo", "$v = g$ e $a = 0$", "$v$ máxima e $a = 0$", "$v = 0$ e $a = g$, para cima"],
  "B", "A velocidade se anula por um instante; a aceleração continua sendo $g$, para baixo."),
 ("Uma pedra é solta do repouso e leva 3 s para chegar ao chão. Com $g = 10$ m/s² e sem ar, a velocidade ao chegar é:",
  ["3 m/s", "10 m/s", "13 m/s", "30 m/s", "90 m/s"],
  "D", "$v = g\\,t = 10 \\cdot 3 = 30$ m/s."),
 ("Na situação da questão anterior, a altura de onde a pedra caiu é:",
  ["15 m", "30 m", "45 m", "90 m", "150 m"],
  "C", "$h = \\dfrac{g t^2}{2} = \\dfrac{10 \\cdot 9}{2} = 45$ m."),
 ("Uma bola é lançada verticalmente para cima com 30 m/s ($g = 10$ m/s², sem ar). O tempo de subida é:",
  ["1 s", "2 s", "3 s", "6 s", "30 s"],
  "C", "No topo $v = 0$: $0 = 30 - 10\\,t \\Rightarrow t = 3$ s."),
 ("Com ar, uma folha de papel aberta cai mais devagar que a mesma folha amassada. Isso acontece porque:",
  ["a folha aberta é mais leve.", "a gravidade é menor para a folha aberta.", "a resistência do ar é maior na folha aberta.", "a folha amassada tem mais massa.", "o ar empurra a folha amassada para baixo."],
  "C", "A massa é a mesma; muda a área que enfrenta o ar, e com ela a resistência."),
 ("Uma bola é lançada verticalmente para cima com 20 m/s ($g = 10$ m/s², sem ar).\n\na) Qual é a altura máxima?\n\nb) Quanto tempo ela leva para voltar à mão de quem lançou?\n\nc) Com que velocidade ela volta?",
  None, None,
  "a) $h_{máx} = \\dfrac{v_0^2}{2g} = \\dfrac{400}{20} = 20$ m.\n\nb) Subida: $t = 2$ s; descida: 2 s. Total: 4 s.\n\nc) 20 m/s, para baixo.\n\n**Critérios:** a) 40%; b) 30%; c) 30% (aceite sem o sentido, mas valorize quem o indicar)."),
 ("Um aluno solta uma moeda do alto de uma escada e mede 0,6 s até ela tocar o chão.\n\na) Estime a altura da escada ($g = 10$ m/s²).\n\nb) Por que o resultado com uma folha de papel aberta seria diferente?",
  None, None,
  "a) $h = \\dfrac{10 \\cdot 0{,}6^2}{2} = 1{,}8$ m.\n\nb) A folha sofre grande resistência do ar e cai mais devagar; a fórmula vale para quando o ar pode ser desprezado.\n\n**Critérios:** a) 60%; b) 40%."),
 ("Em 1971, na Lua, um astronauta da Apollo 15 soltou um martelo e uma pena ao mesmo tempo, e eles chegaram juntos ao chão.\n\na) Por que isso não acontece na Terra?\n\nb) Na Lua, $g \\approx 1{,}6$ m/s². Se o martelo caiu de 1,6 m, quanto tempo levou?",
  None, None,
  "a) Na Terra há ar, que freia muito mais a pena; na Lua praticamente não há atmosfera.\n\nb) $1{,}6 = \\dfrac{1{,}6\\,t^2}{2} \\Rightarrow t^2 = 2 \\Rightarrow t \\approx 1{,}4$ s.\n\n**Critérios:** a) papel do ar (40%); b) equação montada (30%) e resultado (30%)."),
]

QUADRO = r"""
## QUEDA LIVRE E LANÇAMENTO VERTICAL

Sem ar, **todos os corpos caem com a mesma aceleração**: $g \approx 9{,}8$ m/s² (nas contas, 10 m/s²), sempre **para baixo**.

## EQUAÇÕES (eixo para cima, $a = -g$)

- $v = v_0 - g\,t$
- $h = h_0 + v_0\,t - \dfrac{g\,t^2}{2}$
- $v^2 = v_0^2 - 2\,g\,\Delta h$

Queda livre: $v_0 = 0$. Lançamento para cima: $v_0 > 0$.

## PONTO MAIS ALTO

$v = 0$, mas $a = g$ (para baixo). Altura máxima: $h_{máx} = \dfrac{v_0^2}{2g}$. Subida e descida levam o mesmo tempo.

## EXEMPLO

Pedra solta de 20 m: $0 = 20 - 5t^2 \Rightarrow t = 2$ s; $v = 10 \cdot 2 = 20$ m/s.

## CUIDADO

Mais pesado **não** cai mais rápido: a diferença do dia a dia vem da **resistência do ar**.
"""
RODAPE = "Cabe em um quadro. Copie na ordem: ideia principal, equações, ponto mais alto, exemplo e cuidado."
