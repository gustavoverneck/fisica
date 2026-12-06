"""
Fonte dos materiais de "conservacao-energia".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/conservacao_energia.py
"""
SLUG = "conservacao-energia"
SERIE = "1-serie"
TEMA = "Conservação da energia mecânica"
CODIGOS = "EM13CNT101/ES · EM13CNT205FISa/ES · EM13CNT301FISa/ES (1ª série · Integral · 2º tri)"

Q = [
 ("A energia mecânica de um corpo é:",
  ["só a energia cinética.", "só a energia potencial.", "a soma da energia cinética com a potencial.", "a energia térmica.", "o trabalho do peso."],
  "C", "$E_{mec} = E_c + E_p$."),
 ("Uma bola cai de uma janela, sem resistência do ar. Durante a queda:",
  ["a energia potencial aumenta.", "a energia cinética diminui.", "a energia potencial vira cinética e a mecânica se conserva.", "a energia mecânica diminui.", "a energia some."],
  "C", "Só o peso realiza trabalho: a mecânica se conserva."),
 ("Uma pedra é solta de 5 m de altura ($g = 10$ m/s², sem ar). Ela chega ao chão com velocidade:",
  ["5 m/s", "10 m/s", "50 m/s", "100 m/s", "25 m/s"],
  "B", "$v = \\sqrt{2 \\cdot 10 \\cdot 5} = 10$ m/s."),
 ("Se a pedra da questão anterior tivesse o dobro da massa, chegaria ao chão com velocidade:",
  ["o dobro.", "a metade.", "igual.", "quatro vezes maior.", "nula."],
  "C", "A massa se cancela: $v = \\sqrt{2gh}$."),
 ("Um pêndulo de verdade, solto no ar, vai diminuindo a altura de cada oscilação. Isso acontece porque:",
  ["a energia some.", "parte da energia mecânica vira energia térmica pela resistência do ar e atritos.", "a massa diminui.", "a gravidade aumenta.", "a energia potencial cresce."],
  "B", "Forças dissipativas transformam energia mecânica em térmica; a total se conserva."),
 ("Um carrinho de montanha-russa passa a 10 m/s pelo ponto mais baixo. Sem atrito ($g = 10$ m/s²), a maior altura que ele pode atingir acima desse ponto é:",
  ["1 m", "5 m", "10 m", "20 m", "100 m"],
  "B", "$h = v^2 / (2g) = 100 / 20 = 5$ m."),
 ("Num escorregador real, uma criança de 30 kg desce 4 m de altura, partindo do repouso, e chega embaixo a 6 m/s ($g = 10$ m/s²). A energia dissipada foi:",
  ["0", "540 J", "660 J", "1 200 J", "1 740 J"],
  "C", "$E_{p} = 30 \\cdot 10 \\cdot 4 = 1\\,200$ J; $E_c = 30 \\cdot 36 / 2 = 540$ J; dissipada: $660$ J."),
 ("Um carrinho de 200 kg parte do repouso no alto de uma montanha-russa a 45 m de altura. Despreze os atritos ($g = 10$ m/s²).\n\na) Calcule a energia mecânica.\n\nb) Calcule a velocidade no ponto mais baixo (h = 0).\n\nc) Calcule a velocidade num ponto a 25 m de altura.",
  None, None,
  "a) $E = 200 \\cdot 10 \\cdot 45 = 90\\,000$ J.\n\nb) $v = \\sqrt{2 \\cdot 10 \\cdot 45} = 30$ m/s.\n\nc) Desceu 20 m: $v = \\sqrt{2 \\cdot 10 \\cdot 20} = 20$ m/s.\n\n**Critérios:** a) 30%; b) 35%; c) 35%."),
 ("Uma mola de constante 800 N/m, comprimida 0,10 m, lança verticalmente uma bolinha de 0,020 kg ($g = 10$ m/s²; despreze o ar).\n\na) Calcule a energia guardada na mola.\n\nb) Calcule a altura máxima que a bolinha atinge acima do ponto de lançamento.",
  None, None,
  "a) $E_{pel} = 800 \\cdot 0{,}10^2 / 2 = 4{,}0$ J.\n\nb) $4{,}0 = 0{,}020 \\cdot 10 \\cdot h \\Rightarrow h = 20$ m.\n\n**Critérios:** a) 40%; b) conservação (60%)."),
 ("Um estudante diz: \"Quando o skate para no fim da pista, a energia dele acabou\". Corrija a frase usando as ideias de energia mecânica e energia total.",
  None, None,
  "A energia mecânica (cinética + potencial) do skate diminuiu por causa do atrito e da resistência do ar, mas não acabou: foi transformada em energia térmica (e um pouco em som) da pista, das rodas e do ar. A energia total se conservou.\n\n**Critérios:** distinção mecânica × total (50%); transformação em térmica (50%)."),
]

QUADRO = r"""
## CONSERVAÇÃO DA ENERGIA MECÂNICA

$E_{mec} = E_c + E_p$

**Sem atrito/resistência do ar:**  $E_{c,A} + E_{p,A} = E_{c,B} + E_{p,B}$

Descendo: potencial → cinética. Subindo: cinética → potencial.

**Queda ou rampa lisa:** $m g h = \dfrac{m v^2}{2} \Rightarrow v = \sqrt{2 g h}$ (não depende da massa)

## COM ATRITO

A mecânica **diminui**; aparece energia **térmica**.

A energia **total** se conserva: $E_{dissipada} = E_{mec,inicial} - E_{mec,final}$

## EXEMPLO

Montanha-russa a 20 m, do repouso: embaixo $v = 20$ m/s; a 15 m, $v = 10$ m/s.
"""
RODAPE = "Cabe em um quadro. Desenhe as barras de energia em três pontos da pista."
