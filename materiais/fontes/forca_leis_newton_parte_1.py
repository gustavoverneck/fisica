"""
Fonte dos materiais de "forca-leis-newton-parte-1".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/forca_leis_newton_parte_1.py
"""
SLUG = "forca-leis-newton-parte-1"
SERIE = "1-serie"
TEMA = "Força e as Leis de Newton · Parte 1 (inércia e 2ª lei)"
CODIGOS = "EM13CNT303FISa/ES · EM13CNT205FISb/ES (1ª série · Integral)"

Q = [
 ("A unidade de força no Sistema Internacional é:",
  ["quilograma (kg)", "newton (N)", "joule (J)", "metro por segundo (m/s)", "watt (W)"],
  "B", "Força é medida em newtons: $1\\ \\text{N} = 1\\ \\text{kg} \\cdot \\text{m/s}^2$."),
 ("Duas forças de 50 N e 30 N puxam uma caixa em sentidos opostos. A resultante é:",
  ["80 N, no sentido da de 50 N.", "20 N, no sentido da de 50 N.", "20 N, no sentido da de 30 N.", "zero.", "40 N."],
  "B", "$50 - 30 = 20$ N, no sentido da maior."),
 ("Quando um ônibus freia de repente, os passageiros em pé são \"jogados\" para frente. Isso se explica:",
  ["pela 3ª lei de Newton.", "pela inércia (1ª lei).", "por uma força que empurra os passageiros para frente.", "pela gravidade.", "pelo atrito do ar."],
  "B", "Os passageiros tendem a manter a velocidade que tinham; o ônibus é que para."),
 ("Um corpo se move em linha reta com velocidade constante. A força resultante sobre ele é:",
  ["na direção do movimento.", "contrária ao movimento.", "nula.", "igual ao peso.", "crescente."],
  "C", "Pela 1ª lei, MU corresponde a resultante nula."),
 ("Uma força resultante de 30 N age num corpo de 6 kg. Sua aceleração é:",
  ["180 m/s²", "0,2 m/s²", "5 m/s²", "36 m/s²", "24 m/s²"],
  "C", "$a = 30 / 6 = 5$ m/s²."),
 ("Para dar a um carro de 1 000 kg uma aceleração de 2 m/s², a força resultante precisa ser:",
  ["500 N", "1 002 N", "2 000 N", "998 N", "20 N"],
  "C", "$F_R = 1\\,000 \\cdot 2 = 2\\,000$ N."),
 ("Se a mesma força resultante for aplicada num corpo com o dobro da massa, a aceleração:",
  ["dobra.", "fica igual.", "cai pela metade.", "quadruplica.", "zera."],
  "C", "$a = F_R/m$: dobrando $m$, $a$ cai à metade."),
 ("Explique, usando a 1ª lei de Newton, por que o cinto de segurança é importante numa freada brusca.",
  None, None,
  "Na freada, o carro perde velocidade, mas o corpo do passageiro tende a manter a velocidade (inércia) e seguiria para frente, batendo no painel ou no vidro. O cinto aplica a força que faz o passageiro frear junto com o carro.\n\n**Critérios:** inércia (50%); papel do cinto como força (50%)."),
 ("Um bloco de 4 kg é puxado por uma força de 30 N para a direita sobre uma mesa; o atrito vale 10 N.\n\na) Calcule a força resultante.\n\nb) Calcule a aceleração.\n\nc) Qual deveria ser a força aplicada para o bloco seguir em velocidade constante?",
  None, None,
  "a) $F_R = 30 - 10 = 20$ N, para a direita.\n\nb) $a = 20 / 4 = 5$ m/s².\n\nc) 10 N: assim $F_R = 0$ e, pela 1ª lei, a velocidade fica constante.\n\n**Critérios:** a) 30%; b) 30%; c) 40%."),
 ("Uma pessoa diz: \"Se eu parar de pedalar, a bicicleta para, então para manter o movimento é preciso força\". Explique o erro dessa ideia.",
  None, None,
  "A bicicleta para porque há forças contrárias ao movimento (atrito e resistência do ar). Pedalar serve para compensar essas forças. Sem elas, a bicicleta continuaria em movimento sem pedalar (1ª lei).\n\n**Critérios:** identificar o atrito/ar (50%); citar a 1ª lei (50%)."),
]

QUADRO = r"""
## FORÇA E AS LEIS DE NEWTON (PARTE 1)

**Força:** interação entre corpos. Vetor. Unidade: newton (N).

**Força resultante** $F_R$: soma vetorial das forças no corpo.

## 1ª LEI · INÉRCIA

$F_R = 0$ → parado fica parado; em movimento segue em **MU**.

Exemplo: no ônibus que freia, você continua indo para frente.

## 2ª LEI · PRINCÍPIO FUNDAMENTAL

$F_R = m \cdot a$  ($1\ \text{N} = 1\ \text{kg} \cdot \text{m/s}^2$)

A aceleração tem o sentido da resultante.

## EXEMPLO

Carrinho de 20 kg, empurrão de 60 N, atrito de 20 N: $F_R = 40$ N; $a = 40/20 = 2{,}0$ m/s².
"""
RODAPE = "Cabe em um quadro. Desenhe o bloco com as setas F, Fat e FR."
