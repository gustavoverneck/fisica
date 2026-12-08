"""
Fonte dos materiais de "forca-magnetica".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/forca-magnetica.py
"""
SLUG = "forca-magnetica"
SERIE = "3-serie"
TEMA = "Força magnética"
CODIGOS = "EM13CNT103FIS/ES · EM13CNT107 (3ª série · Integral · 3º tri)"

Q = [
 ("Uma carga elétrica parada num campo magnético:",
  ["sofre força para o polo norte.", "não sofre força magnética.", "sofre força máxima.", "é sempre repelida.", "acelera em linha reta."],
  "B", "$v = 0 \\Rightarrow F = 0$."),
 ("A força magnética sobre uma carga em movimento é:",
  ["paralela ao campo.", "paralela à velocidade.", "perpendicular à velocidade e ao campo.", "sempre nula.", "contrária à velocidade."],
  "C", "Regra da mão direita."),
 ("Uma carga se move paralela às linhas de um campo magnético. A força magnética é:",
  ["máxima.", "nula.", "metade da máxima.", "o dobro da máxima.", "contrária ao movimento."],
  "B", "sen 0° = 0."),
 ("Uma carga entra perpendicularmente num campo magnético uniforme. Sua trajetória será:",
  ["reta.", "parábola.", "circunferência.", "zigue-zague.", "espiral para fora."],
  "C", "Força sempre perpendicular à velocidade."),
 ("A força magnética muda, na carga:",
  ["só a direção do movimento.", "só a rapidez.", "a massa.", "a carga.", "nada."],
  "A", "Não realiza trabalho."),
 ("Se a velocidade de uma carga num campo uniforme dobra, o raio da trajetória circular:",
  ["dobra.", "cai pela metade.", "não muda.", "quadruplica.", "cai a um quarto."],
  "A", "$r = mv/(|q|B)$."),
 ("O funcionamento de um alto-falante se baseia em:",
  ["força magnética sobre a bobina com corrente.", "atrito.", "pressão do ar parado.", "efeito fotoelétrico.", "radioatividade."],
  "A", "A força vibra o cone."),
 ("Uma partícula com carga $1{,}6 \\times 10^{-19}$ C entra a $2{,}0 \\times 10^{6}$ m/s, perpendicular a um campo de 0,50 T. Calcule a força magnética.",
  None, None,
  "$F = |q|vB = 1{,}6 \\times 10^{-19} \\cdot 2{,}0 \\times 10^{6} \\cdot 0{,}50 = 1{,}6 \\times 10^{-13}$ N.\n\n**Critérios:** fórmula (50%); resultado (50%)."),
 ("Um fio de 10 cm, com corrente de 5,0 A, está perpendicular a um campo de 0,40 T.\n\na) Qual a força sobre o fio?\n\nb) O que acontece com a força se a corrente for invertida?",
  None, None,
  "a) $F = BiL = 0{,}40 \\cdot 5{,}0 \\cdot 0{,}10 = 0{,}20$ N.\n\nb) Mesmo valor, sentido oposto.\n\n**Critérios:** a) 60%; b) 40%."),
 ("Explique por que um motor elétrico gira, usando a ideia de força magnética.",
  None, None,
  "Uma espira (ou bobina) com corrente fica entre ímãs. Os dois lados da espira têm correntes em sentidos opostos, então sofrem forças magnéticas opostas, que formam um giro. Um comutador inverte a corrente a cada meia volta para o giro continuar.\n\n**Critérios:** força em fio com corrente (40%); forças opostas nos lados (40%); continuidade do giro (20%)."),
]

QUADRO = r"""
**Força magnética na carga:** $F = |q|\,v\,B\,\text{sen}\,\theta$; perpendicular a $v$ e a $B$.

**Sem força:** carga parada ($v = 0$) ou paralela ao campo ($\theta = 0°$).

**Mão direita espalmada:** polegar = $v$, dedos = $B$, palma = $F$ (carga +). Carga −: oposto.

**Círculo:** a força muda só a direção; $r = \dfrac{m\,v}{|q|\,B}$.

**Fio com corrente:** $F = B\,i\,L\,\text{sen}\,\theta$ → motores e alto-falantes.

**Exemplo:** próton a $10^6$ m/s em 0,10 T → $F = 1{,}6 \times 10^{-14}$ N, $r \approx 0{,}10$ m. Fio de 20 cm, 2,0 A, 0,50 T → $F = 0{,}20$ N.
"""
RODAPE = "Cabe em um quadro. Desenhe a mão direita espalmada e a carga fazendo o círculo."
