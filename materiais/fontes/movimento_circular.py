"""
Fonte dos materiais de "movimento-circular" (sequência de 2 períodos).
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/movimento_circular.py
"""
SLUG = "movimento-circular"
SERIE = "2-serie"
TEMA = "Movimento circular e força centrípeta"
CODIGOS = "EM13CNT204 · EM13CNT201FIS/ES (2ª série · Integral e Técnico · 1º tri)"

Q = [
 ("Uma roda dá 4 voltas por segundo. Seu período é:",
  ["4 s", "0,25 s", "0,4 s", "2 s", "40 s"],
  "B", "$T = 1/f = 1/4 = 0{,}25$ s."),
 ("Um disco gira a 45 rpm. Sua frequência, em hertz, é:",
  ["45 Hz", "0,75 Hz", "2 700 Hz", "1,33 Hz", "7,5 Hz"],
  "B", "$45/60 = 0{,}75$ Hz."),
 ("Dois pontos de um mesmo disco que gira, um na borda e outro perto do centro, têm:",
  ["mesma velocidade linear e mesmo período.", "mesmo período e a mesma velocidade angular; a velocidade linear é maior na borda.", "mesma velocidade linear e velocidades angulares diferentes.", "períodos diferentes.", "velocidade zero no centro e na borda."],
  "B", "Giram juntos: mesmo $T$ e $\\omega$; $v = \\omega R$ cresce com $R$."),
 ("No movimento circular uniforme:",
  ["não há aceleração.", "a aceleração aponta para fora da curva.", "há aceleração centrípeta, apontando para o centro.", "a velocidade é constante em módulo e direção.", "a força resultante é nula."],
  "C", "A direção da velocidade muda: $a_{cp} = v^2/R$, para o centro."),
 ("Num carro fazendo uma curva plana, a força que faz o papel de centrípeta é:",
  ["o peso.", "a normal.", "o atrito entre os pneus e o asfalto.", "a força centrífuga.", "a resistência do ar."],
  "C", "O atrito lateral aponta para o centro da curva."),
 ("Um corpo de 2 kg gira num círculo de raio 0,5 m com velocidade de 3 m/s. A força centrípeta é:",
  ["3 N", "12 N", "36 N", "18 N", "6 N"],
  "C", "$F = 2 \\cdot 3^2 / 0{,}5 = 36$ N."),
 ("Uma pedra gira presa a um fio, que arrebenta. Logo depois, a pedra:",
  ["vai para fora, na direção do fio.", "vai para o centro.", "segue pela tangente à trajetória.", "continua girando.", "para imediatamente."],
  "C", "Sem força para o centro, segue em linha reta com a velocidade que tinha (1ª lei)."),
 ("A Terra gira em torno do seu eixo com período de cerca de 24 h. Considere o raio de 6 400 km ($\\pi \\approx 3{,}14$).\n\na) Calcule a velocidade de um ponto do equador, em km/h.\n\nb) Explique por que um ponto perto do polo tem velocidade menor, com o mesmo período.",
  None, None,
  "a) $v = 2\\pi R / T = 2 \\cdot 3{,}14 \\cdot 6\\,400 / 24 \\approx 1\\,670$ km/h.\n\nb) O ponto perto do polo está mais perto do eixo: o raio do seu círculo é menor, e $v = \\omega R$ diminui (o $\\omega$ é o mesmo).\n\n**Critérios:** a) 50%; b) 50%."),
 ("Um carro de 1 200 kg faz uma curva plana de raio 40 m a 12 m/s.\n\na) Calcule a força centrípeta necessária.\n\nb) Que força faz esse papel?\n\nc) O que acontece se a pista estiver molhada e essa força não puder ser tão grande?",
  None, None,
  "a) $F = 1\\,200 \\cdot 144 / 40 = 4\\,320$ N.\n\nb) O atrito entre os pneus e o asfalto.\n\nc) O carro não consegue completar a curva: segue numa trajetória mais aberta, saindo pela tangente.\n\n**Critérios:** a) 40%; b) 30%; c) 30%."),
 ("Numa máquina de lavar, na centrifugação, a água sai da roupa e passa pelos furos do tambor. Explique o que acontece sem usar a ideia de \"força centrífuga\".",
  None, None,
  "O tambor empurra a roupa para o centro (força normal), fazendo-a girar. A água não fica presa: onde há furos, nada a empurra para o centro, e ela segue em linha reta, pela tangente, saindo do tambor.\n\n**Critérios:** papel da normal como centrípeta (50%); água segue pela tangente por inércia (50%)."),
]

QUADROS = [
 ("Bloco 1 · Movimento circular uniforme", r"""
## MOVIMENTO CIRCULAR UNIFORME (MCU)

**Período** $T$: tempo de uma volta (s). **Frequência** $f$: voltas por segundo (Hz).

$f = \dfrac{1}{T}$   ·   rpm ÷ 60 = Hz

**Velocidade linear:** $v = \dfrac{2\pi R}{T}$   ·   **angular:** $\omega = \dfrac{2\pi}{T}$ (rad/s)   ·   $v = \omega R$

Mesmo disco: mesmo $T$ e $\omega$; $v$ maior na borda.

**Aceleração centrípeta:** $a_{cp} = \dfrac{v^2}{R}$, para o centro.

## EXEMPLO

Roda de 0,35 m a 2 voltas/s: $T = 0{,}5$ s; $\omega \approx 12{,}6$ rad/s; $v \approx 4{,}4$ m/s.
"""),
 ("Bloco 2 · Força centrípeta", r"""
## FORÇA CENTRÍPETA

Resultante para o centro:  $F_{cp} = \dfrac{m \cdot v^2}{R}$

Não é uma força nova: é o papel de uma força real.

| Situação | Quem faz o papel |
|---|---|
| Carro na curva | atrito |
| Pedra no fio | tração |
| Lua em volta da Terra | gravidade |
| Roupa na máquina | normal |

Sem força para o centro → segue pela **tangente**. Não existe "força centrífuga" no referencial do chão.

## EXEMPLO

Carro de 1 000 kg, $R = 50$ m, $v = 10$ m/s: $F_{cp} = 2\,000$ N. A 20 m/s: 8 000 N.
"""),
]
RODAPE = "Um quadro por bloco (período)."
