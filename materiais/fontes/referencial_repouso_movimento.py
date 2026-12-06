"""
Fonte dos materiais de "referencial-repouso-movimento".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/referencial_repouso_movimento.py
Fórmulas: LaTeX entre $...$. Negrito: **texto**. Parágrafos: linha em branco (\n\n).
"""
SLUG = "referencial-repouso-movimento"
SERIE = "1-serie"
TEMA = "Referencial, repouso e movimento"
CODIGOS = "EM13CNT301FISa/ES · EM13CNT204FISa/ES · EM13CNT205FISb/ES (1ª série · Integral); EM13CNT301FISa/ES (1ª série · Técnico)"

Q = [
 ("Um passageiro está sentado num ônibus que viaja pela BR-101. Em relação ao **motorista**, o passageiro está:",
  ["em movimento, a 60 km/h.", "em repouso.", "em movimento, para trás.", "em repouso apenas quando o ônibus para.", "em movimento, porque a Terra gira."],
  "B", "O passageiro e o motorista andam juntos: a posição de um em relação ao outro não muda."),
 ("A frase \"o carro está em movimento\" fica completa quando dizemos:",
  ["a cor do carro.", "em relação a qual referencial.", "a marca do carro.", "o horário em que foi observado.", "o tamanho do carro."],
  "B", "Repouso e movimento dependem do referencial. Sem ele, a frase é incompleta."),
 ("Dentro de um trem que anda em linha reta com velocidade constante, um passageiro solta uma moeda. Para uma pessoa parada na estação, a trajetória da moeda é:",
  ["uma reta vertical.", "uma curva.", "um círculo.", "uma reta horizontal.", "um ponto parado."],
  "B", "Para quem está na estação, a moeda avança junto com o trem enquanto cai: a trajetória é uma curva. Para o passageiro, é uma reta vertical."),
 ("Em qual situação o ônibus pode ser considerado um **ponto material**?",
  ["Ao manobrar para entrar na garagem.", "Ao passar por baixo de um viaduto baixo.", "Numa viagem de cerca de 500 km, de Vitória ao Rio de Janeiro.", "Ao estacionar numa vaga apertada.", "Ao atravessar uma ponte estreita de 15 m."],
  "C", "Na viagem longa, os 12 m do ônibus são desprezíveis perto de 500 km. Nas outras situações, o tamanho importa."),
 ("Um carro passa pelo km 15 de uma rodovia e, depois, pelo km 85, sem voltar. Seu deslocamento foi:",
  ["15 km", "85 km", "70 km", "100 km", "−70 km"],
  "C", "$\\Delta s = s - s_0 = 85 - 15 = 70$ km."),
 ("Um entregador sai do km 40, vai até o km 10 e volta ao km 40. O deslocamento e a distância percorrida foram, respectivamente:",
  ["0 e 60 km", "60 km e 0", "30 km e 30 km", "0 e 30 km", "−30 km e 60 km"],
  "A", "Terminou onde começou: $\\Delta s = 40 - 40 = 0$. Andou 30 km na ida e 30 km na volta: 60 km."),
 ("Uma pessoa sentada em casa, em Vitória, está em repouso em relação:",
  ["ao Sol.", "à Lua.", "à própria casa.", "a um avião que passa no céu.", "ao centro da Via Láctea."],
  "C", "Em relação à casa, a posição dela não muda. Em relação ao Sol, ela se move com a rotação e a órbita da Terra."),
 ("Um ônibus parte do km 30 de uma rodovia, vai até o km 110 e retorna até o km 70.\n\na) Qual foi o deslocamento?\n\nb) Qual foi a distância percorrida?\n\nc) Em que situação deslocamento e distância percorrida teriam o mesmo valor?",
  None, None,
  "a) $\\Delta s = 70 - 30 = 40$ km.\n\nb) $d = (110 - 30) + (110 - 70) = 80 + 40 = 120$ km.\n\nc) Quando o corpo se move sempre no mesmo sentido, sem voltar.\n\n**Critérios:** a) 30%; b) 40%; c) 30%."),
 ("Joana está num carrossel que gira. Pedro está parado do lado de fora, olhando.\n\na) Joana está em repouso ou em movimento em relação a Pedro? E em relação ao cavalinho em que está sentada?\n\nb) Qual é a trajetória de Joana para Pedro?",
  None, None,
  "a) Em relação a Pedro, em movimento. Em relação ao cavalinho, em repouso.\n\nb) Uma circunferência (se o cavalinho também sobe e desce, uma curva ondulada em volta do círculo).\n\n**Critérios:** a) as duas respostas corretas, com o referencial dito (60%); b) trajetória circular (40%)."),
 ("Um aluno afirma: \"Agora, sentado na carteira, estou completamente parado\".\n\na) Explique por que a frase está incompleta.\n\nb) Dê um referencial em que ele está em repouso e outro em que está em movimento.",
  None, None,
  "a) Repouso e movimento dependem do referencial; a frase não diz em relação a quê.\n\nb) Em repouso: a sala, a carteira, a escola. Em movimento: o Sol (a Terra gira e orbita o Sol), um carro passando na rua.\n\n**Critérios:** a) ideia de referencial (50%); b) dois exemplos corretos (25% cada)."),
]

QUADRO = r"""
## REFERENCIAL, REPOUSO E MOVIMENTO

**Referencial:** corpo ou lugar a partir do qual observamos e medimos posições.

- **Movimento:** a posição muda em relação ao referencial.
- **Repouso:** a posição não muda em relação ao referencial.
- Todo movimento é **relativo**: diga sempre "em relação a quê".

## TRAJETÓRIA

Caminho formado pelas posições sucessivas. Também depende do referencial: bola solta no ônibus → reta (passageiro) ou curva (calçada).

## PONTO MATERIAL × CORPO EXTENSO

- Ponto material: o tamanho **não importa** na situação (ônibus numa viagem de 500 km).
- Corpo extenso: o tamanho **importa** (ônibus manobrando).

## POSIÇÃO E DESLOCAMENTO

- Posição $s$: distância até a origem, com sinal (marco quilométrico).
- Deslocamento: $\Delta s = s - s_0$ (só começo e fim).
- Distância percorrida $d$: soma de todo o caminho.

Exemplo: km 20 → km 80 → km 50: $\Delta s = 30$ km; $d = 90$ km.
"""

RODAPE = "Cabe em um quadro. Copie na ordem: referencial, trajetória, ponto material, posição e deslocamento."
