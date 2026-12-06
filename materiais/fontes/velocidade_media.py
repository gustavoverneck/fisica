"""
Fonte dos materiais de "velocidade-media".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/velocidade_media.py
Fórmulas: LaTeX entre $...$. Negrito: **texto**. Parágrafos: linha em branco (\n\n).
"""
SLUG = "velocidade-media"
SERIE = "1-serie"
TEMA = "Velocidade média"
CODIGOS = "EM13CNT301FISa/ES · EM13CNT204FISa/ES · EM13CNT205FISb/ES (1ª série · Integral); EM13CNT301FISa/ES (1ª série · Técnico)"

Q = [
 ("Um ônibus percorre 150 km em 2 h. Sua velocidade média foi:",
  ["300 km/h", "75 km/h", "152 km/h", "148 km/h", "50 km/h"],
  "B", "$v_m = \\dfrac{\\Delta s}{\\Delta t} = \\dfrac{150}{2} = 75$ km/h."),
 ("Um carro está a 90 km/h. Essa velocidade, em m/s, é:",
  ["324 m/s", "25 m/s", "90 m/s", "9 m/s", "30 m/s"],
  "B", "$90 \\div 3{,}6 = 25$ m/s."),
 ("Um ciclista mantém 5 m/s. Essa velocidade, em km/h, é:",
  ["1,4 km/h", "5 km/h", "18 km/h", "50 km/h", "300 km/h"],
  "C", "$5 \\times 3{,}6 = 18$ km/h."),
 ("O velocímetro de um carro mostra 80 km/h. Isso significa que:",
  ["a velocidade média da viagem foi 80 km/h.",
   "o carro vai percorrer exatamente 80 km na próxima hora.",
   "naquele instante, o carro está a 80 km/h.",
   "o carro andou 80 km desde a saída.",
   "o carro nunca passou de 80 km/h."],
  "C", "O velocímetro indica a velocidade instantânea, não a média da viagem."),
 ("Uma família viaja 200 km. Dirige 3 h e para 1 h para almoçar. A velocidade média da viagem foi:",
  ["50 km/h", "66,7 km/h", "200 km/h", "40 km/h", "100 km/h"],
  "A", "O tempo parado entra no $\\Delta t$: $v_m = \\dfrac{200}{3 + 1} = 50$ km/h."),
 ("Um carro faz 60 km a 60 km/h e mais 60 km a 30 km/h. A velocidade média no percurso todo é:",
  ["45 km/h", "40 km/h", "50 km/h", "90 km/h", "30 km/h"],
  "B", "Tempos: $\\dfrac{60}{60} = 1$ h e $\\dfrac{60}{30} = 2$ h. $v_m = \\dfrac{120}{3} = 40$ km/h. A média das velocidades (45) só valeria com tempos iguais."),
 ("Em 2009, Usain Bolt correu 100 m em 9,58 s. Sua velocidade média foi de aproximadamente:",
  ["9,6 m/s", "10,4 m/s", "37,6 m/s", "100 m/s", "958 m/s"],
  "B", "$v_m = \\dfrac{100}{9{,}58} \\approx 10{,}4$ m/s, ou cerca de 37,6 km/h."),
 ("Um ônibus sai de Vitória às 8h00 e chega a uma cidade a 120 km de distância às 10h30. No caminho, ficou 30 min parado num engarrafamento.\n\na) Qual foi a velocidade média da viagem?\n\nb) Qual seria a velocidade média se não tivesse havido o engarrafamento e o ônibus andasse do mesmo jeito no resto do tempo?",
  None, None,
  "a) $\\Delta t = 2{,}5$ h. $v_m = \\dfrac{120}{2{,}5} = 48$ km/h.\n\nb) Tempo em movimento: $2{,}5 - 0{,}5 = 2$ h. $v_m = \\dfrac{120}{2} = 60$ km/h.\n\n**Critérios:** a) tempo total correto, com a parada (50%); b) tempo sem a parada e nova velocidade (50%)."),
 ("Um atleta corre 400 m numa pista em 50 s, voltando ao ponto de partida.\n\na) Qual foi o deslocamento? E a velocidade média ($\\Delta s / \\Delta t$)?\n\nb) Qual foi a distância percorrida dividida pelo tempo? Por que os dois resultados são diferentes?",
  None, None,
  "a) $\\Delta s = 0$, logo $v_m = 0$.\n\nb) $\\dfrac{400}{50} = 8$ m/s. A velocidade média usa o deslocamento (começo e fim); a outra conta usa todo o caminho percorrido.\n\n**Critérios:** a) deslocamento e $v_m$ nulos (40%); b) 8 m/s (30%) e explicação da diferença (30%)."),
 ("Uma motorista diz: \"Fiz metade do caminho a 100 km/h e metade a 60 km/h, então minha velocidade média foi 80 km/h\". O caminho tem 150 km no total.\n\na) Calcule a velocidade média de verdade.\n\nb) Explique o erro da motorista.",
  None, None,
  "a) Tempos: $\\dfrac{75}{100} = 0{,}75$ h e $\\dfrac{75}{60} = 1{,}25$ h. $\\Delta t = 2$ h. $v_m = \\dfrac{150}{2} = 75$ km/h.\n\nb) Ela fez a média das velocidades, mas passou mais tempo no trecho lento. A velocidade média é o deslocamento total dividido pelo tempo total.\n\n**Critérios:** a) tempos corretos (40%) e $v_m$ (30%); b) explicação (30%)."),
]

QUADRO = r"""
## VELOCIDADE MÉDIA

$v_m = \dfrac{\Delta s}{\Delta t}$  ($\Delta s$ = deslocamento; $\Delta t$ = tempo total, **com as paradas**)

É a velocidade constante que faria a mesma viagem no mesmo tempo. O velocímetro mostra a velocidade **instantânea**.

## UNIDADES

- SI: m/s. No dia a dia: km/h.
- $1 \text{ km/h} = \dfrac{1000 \text{ m}}{3600 \text{ s}}$, então: km/h $\div 3{,}6$ = m/s e m/s $\times 3{,}6$ = km/h.
- Exemplo: $72$ km/h $= 20$ m/s.

## CUIDADO

Velocidade média **não** é a média das velocidades (só se os tempos forem iguais).

## EXEMPLO RÁPIDO

60 km a 100 km/h (0,6 h) + parada de 30 min (0,5 h) + 40 km a 80 km/h (0,5 h):
$v_m = \dfrac{100}{1{,}6} \approx 62{,}5$ km/h
"""

RODAPE = "Cabe em um quadro. Copie na ordem: definição, unidades, cuidado e exemplo."
