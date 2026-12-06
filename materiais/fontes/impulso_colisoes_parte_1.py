"""
Fonte dos materiais de "impulso-colisoes-parte-1".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/impulso_colisoes_parte_1.py
"""
SLUG = "impulso-colisoes-parte-1"
SERIE = "1-serie"
TEMA = "Impulso e quantidade de movimento · Parte 1"
CODIGOS = "EM13CNT101FIS/ES · EM13CNT205FISa/ES · EM13CNT301FISa/ES (1ª série · Integral · 2º tri)"

Q = [
 ("A quantidade de movimento de um corpo é definida como:",
  ["$m \\cdot a$", "$m \\cdot v$", "$m v^2 / 2$", "$F \\cdot d$", "$F \\cdot \\Delta t$"],
  "B", "$\\vec Q = m \\vec v$."),
 ("Uma bicicleta com ciclista (80 kg) anda a 5 m/s. Sua quantidade de movimento é:",
  ["16 kg·m/s", "85 kg·m/s", "400 kg·m/s", "1 000 kg·m/s", "2 000 kg·m/s"],
  "C", "$Q = 80 \\cdot 5 = 400$ kg·m/s."),
 ("A unidade de impulso no SI, N·s, é equivalente a:",
  ["J", "kg·m/s", "W", "kg·m/s²", "N/m"],
  "B", "$\\text{N} \\cdot \\text{s} = \\text{kg} \\cdot \\text{m/s}^2 \\cdot \\text{s} = \\text{kg} \\cdot \\text{m/s}$."),
 ("Uma força de 200 N age sobre um corpo durante 0,5 s. O impulso é:",
  ["400 N·s", "100 N·s", "200,5 N·s", "0,0025 N·s", "40 N·s"],
  "B", "$I = 200 \\cdot 0{,}5 = 100$ N·s."),
 ("Se a velocidade de um corpo dobra, sua quantidade de movimento:",
  ["fica igual.", "dobra.", "quadruplica.", "cai à metade.", "triplica."],
  "B", "$Q$ é proporcional a $v$ (a energia cinética é que quadruplica)."),
 ("Capacetes e airbags reduzem lesões porque:",
  ["reduzem a variação da quantidade de movimento.", "aumentam o tempo de parada, reduzindo a força média.", "aumentam a massa da pessoa.", "anulam o impulso.", "aumentam a velocidade final."],
  "B", "$F = \\Delta Q / \\Delta t$: com o mesmo $\\Delta Q$ e mais tempo, menos força."),
 ("Num gráfico força × tempo, o impulso corresponde:",
  ["à inclinação da curva.", "ao valor máximo da força.", "à área sob a curva.", "ao tempo total.", "ao ponto final."],
  "C", "Área de $F \\times t$ = impulso."),
 ("Um carro de 1 200 kg passa de 10 m/s para 25 m/s em 6,0 s, no mesmo sentido.\n\na) Calcule a variação da quantidade de movimento.\n\nb) Calcule o impulso da força resultante.\n\nc) Calcule a força resultante média.",
  None, None,
  "a) $\\Delta Q = 1\\,200 \\cdot (25 - 10) = 18\\,000$ kg·m/s.\n\nb) $I = \\Delta Q = 18\\,000$ N·s.\n\nc) $F = 18\\,000 / 6{,}0 = 3\\,000$ N.\n\n**Critérios:** a) 35%; b) 30%; c) 35%."),
 ("Uma bola de tênis de 0,060 kg chega à raquete a 20 m/s e volta, na mesma direção e sentido oposto, a 30 m/s. O contato dura 0,010 s.\n\na) Calcule a variação da quantidade de movimento (atenção aos sinais).\n\nb) Calcule a força média da raquete na bola.",
  None, None,
  "a) Com o sentido da volta positivo: $\\Delta Q = 0{,}060 \\cdot 30 - 0{,}060 \\cdot (-20) = 1{,}8 + 1{,}2 = 3{,}0$ kg·m/s.\n\nb) $F = 3{,}0 / 0{,}010 = 300$ N.\n\n**Critérios:** sinais corretos (50%); força (50%)."),
 ("Explique, usando o teorema do impulso, por que é mais seguro dobrar os joelhos ao saltar de um muro baixo.",
  None, None,
  "Ao chegar ao chão, o corpo precisa perder a mesma quantidade de movimento (mesmo impulso). Dobrar os joelhos aumenta o tempo da parada; como $F = \\Delta Q / \\Delta t$, a força média nas pernas diminui.\n\n**Critérios:** mesmo $\\Delta Q$ (40%); tempo maior → força menor (60%)."),
]

QUADRO = r"""
## IMPULSO E QUANTIDADE DE MOVIMENTO (PARTE 1)

**Quantidade de movimento:** $\vec Q = m \cdot \vec v$  (vetor; kg·m/s)

**Impulso:** $\vec I = \vec F \cdot \Delta t$  (N·s = kg·m/s) = área do gráfico $F \times t$

## TEOREMA DO IMPULSO

$\vec I = \Delta \vec Q$  →  $F_{média} = \dfrac{\Delta Q}{\Delta t}$

Mesmo $\Delta Q$ + **mais tempo** → **menos força** (airbag, capacete, joelhos).

## CUIDADO

$Q = mv$ (vetor) ≠ $E_c = mv^2/2$ (escalar).

## EXEMPLO

Bola de 0,40 kg chutada a 25 m/s em 0,010 s: $\Delta Q = 10$ kg·m/s; $F = 1\,000$ N.
"""
RODAPE = "Cabe em um quadro. Desenhe os dois pulsos F × t com a mesma área."
