"""
Fonte dos materiais de "potencia-rendimento".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/potencia_rendimento.py
"""
SLUG = "potencia-rendimento"
SERIE = "1-serie"
TEMA = "Potência e rendimento"
CODIGOS = "EM13CNT101FIS/ES · EM13CNT106FIS/ES · EM13CNT107FIS/ES (1ª série · Integral · 2º tri)"

Q = [
 ("A unidade de potência no SI é:",
  ["joule (J)", "newton (N)", "watt (W)", "quilowatt-hora (kWh)", "volt (V)"],
  "C", "$1\\ \\text{W} = 1\\ \\text{J/s}$."),
 ("Um motor realiza 6 000 J de trabalho em 30 s. Sua potência média é:",
  ["200 W", "180 000 W", "6 030 W", "0,005 W", "2 000 W"],
  "A", "$P = 6\\,000 / 30 = 200$ W."),
 ("Duas pessoas iguais sobem a mesma escada: uma em 20 s, outra em 40 s. Comparando as duas:",
  ["o trabalho contra o peso e a potência são iguais.", "o trabalho é igual; a potência da mais rápida é o dobro.", "o trabalho da mais rápida é o dobro.", "a potência da mais lenta é o dobro.", "nenhuma realiza trabalho."],
  "B", "Mesmo $mgh$; tempo pela metade → potência dobrada."),
 ("Uma lâmpada de 10 W fica acesa por 1 minuto. A energia elétrica que ela transforma é:",
  ["10 J", "60 J", "600 J", "6 J", "0,17 J"],
  "C", "$E = P \\cdot \\Delta t = 10 \\cdot 60 = 600$ J."),
 ("O rendimento de uma máquina é sempre menor que 100% porque:",
  ["a energia se perde e some.", "parte da energia recebida é dissipada, principalmente como calor.", "as máquinas criam energia.", "a potência útil é maior que a total.", "o tempo de uso é curto."],
  "B", "Atrito, aquecimento e ruído dissipam parte da energia."),
 ("Um motor recebe 2 000 W e fornece 1 600 W úteis. Seu rendimento é:",
  ["20%", "40%", "80%", "125%", "160%"],
  "C", "$\\eta = 1\\,600 / 2\\,000 = 0{,}80$."),
 ("Um aparelho de rendimento 25% recebe 400 W. A potência dissipada é:",
  ["100 W", "300 W", "400 W", "25 W", "375 W"],
  "B", "Útil: $0{,}25 \\cdot 400 = 100$ W; dissipada: $300$ W."),
 ("Um guindaste ergue uma carga de 500 kg a 20 m de altura em 25 s, com velocidade constante ($g = 10$ m/s²).\n\na) Calcule o trabalho realizado contra o peso.\n\nb) Calcule a potência útil.\n\nc) Se o motor consome 5 000 W, calcule o rendimento e a potência dissipada.",
  None, None,
  "a) $W = 500 \\cdot 10 \\cdot 20 = 100\\,000$ J.\n\nb) $P = 100\\,000 / 25 = 4\\,000$ W.\n\nc) $\\eta = 4\\,000 / 5\\,000 = 80\\%$; dissipada: $1\\,000$ W.\n\n**Critérios:** a) 30%; b) 30%; c) 40%."),
 ("Uma pessoa de 50 kg sobe 3 andares (9 m) de escada em 18 s ($g = 10$ m/s²).\n\na) Calcule a potência média contra o peso.\n\nb) Seu corpo, porém, gasta bem mais energia que isso. Explique por quê, usando a ideia de rendimento.",
  None, None,
  "a) $P = 50 \\cdot 10 \\cdot 9 / 18 = 250$ W.\n\nb) O corpo não aproveita toda a energia dos alimentos para subir: grande parte vira calor (o corpo esquenta e transpira), e há gasto com respiração e movimento dos braços e pernas. O rendimento para o trabalho mecânico é bem menor que 100%.\n\n**Critérios:** a) 50%; b) dissipação como calor (50%)."),
 ("Explique a diferença entre potência e energia usando o exemplo de uma lâmpada de 10 W ligada por 1 hora e outra de 60 W ligada por 10 minutos. Qual delas transformou mais energia?",
  None, None,
  "Potência é a rapidez com que a energia é transformada; energia é a quantidade total. 10 W por 3 600 s: $36\\,000$ J. 60 W por 600 s: $36\\,000$ J. Transformaram a mesma energia, em ritmos diferentes.\n\n**Critérios:** distinção potência × energia (40%); cálculos (60%)."),
]

QUADRO = r"""
## POTÊNCIA E RENDIMENTO

## POTÊNCIA

$P = \dfrac{W}{\Delta t} = \dfrac{E}{\Delta t}$   (watt: $1\ \text{W} = 1\ \text{J/s}$; $1\ \text{kW} = 1\,000\ \text{W}$)

Mesmo trabalho em menos tempo → mais potência.

## RENDIMENTO

$P_{total} = P_{útil} + P_{dissipada}$

$\eta = \dfrac{P_{útil}}{P_{total}}$  (sempre **menor que 100%**)

Dissipação: atrito, aquecimento, ruído.

## EXEMPLO

Elevador de 800 kg sobe 15 m em 20 s: $P_{útil} = 6\,000$ W. Motor consome 8 000 W: $\eta = 75\%$; dissipa 2 000 W.
"""
RODAPE = "Cabe em um quadro. Desenhe o fluxo: total → útil + dissipada."
