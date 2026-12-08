"""
Fonte dos materiais de "campo-eletrico".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/campo-eletrico.py
"""
SLUG = "campo-eletrico"
SERIE = "3-serie"
TEMA = "Campo elétrico"
CODIGOS = "EM13CNT106 · EM13CNT205FISd/ES · EM13CNT307 (3ª série · Integral · 1º tri)"

Q = [
 ("A unidade de campo elétrico no SI é:",
  ["volt.", "newton por coulomb (N/C).", "coulomb.", "joule.", "ampere."],
  "B", "E = F/q."),
 ("O campo elétrico de uma carga positiva:",
  ["aponta para ela.", "aponta para fora dela.", "é sempre zero.", "não tem direção.", "gira em volta dela."],
  "B", "Linhas saem do +."),
 ("Num ponto onde o campo aponta para baixo, um próton e um elétron sentem forças, respectivamente:",
  ["para baixo e para baixo.", "para baixo e para cima.", "para cima e para baixo.", "para cima e para cima.", "nulas."],
  "B", "Positivo: sentido do campo; negativo: oposto."),
 ("Se a distância a uma carga puntiforme dobra, o campo:",
  ["dobra.", "cai pela metade.", "fica 4 vezes menor.", "não muda.", "quadruplica."],
  "C", "$E \\propto 1/d^2$."),
 ("Onde as linhas de campo estão mais próximas:",
  ["o campo é mais fraco.", "o campo é mais forte.", "não há campo.", "as cargas param.", "o campo muda de sinal."],
  "B", "Densidade das linhas = intensidade."),
 ("Entre duas placas paralelas com cargas opostas, o campo é:",
  ["nulo.", "uniforme.", "circular.", "sempre crescente.", "aleatório."],
  "B", "Linhas paralelas e igualmente espaçadas."),
 ("O celular perde sinal dentro de um elevador metálico por causa da:",
  ["lei de Coulomb.", "blindagem eletrostática (gaiola de Faraday).", "gravidade.", "refração.", "eletrização por atrito."],
  "B", "Campo praticamente nulo dentro de condutores."),
 ("Uma carga $Q = 5{,}0\\ \\mu$C está fixa no vácuo ($k = 9{,}0 \\times 10^9$).\n\na) Qual o campo a 30 cm dela?\n\nb) Qual a força sobre uma carga de $+3{,}0$ nC colocada ali?",
  None, None,
  "a) $E = 9 \\times 10^9 \\cdot 5 \\times 10^{-6}/0{,}09 = 5{,}0 \\times 10^5$ N/C, apontando para fora de Q.\n\nb) $F = qE = 3 \\times 10^{-9} \\cdot 5 \\times 10^5 = 1{,}5 \\times 10^{-3}$ N, afastando-se de Q.\n\n**Critérios:** a) 50%; b) 50%."),
 ("Uma gota de óleo com carga negativa fica parada entre duas placas horizontais, com campo uniforme. Desenhe as forças na gota e diga para onde aponta o campo.",
  None, None,
  "Na gota parada, o peso (para baixo) é equilibrado pela força elétrica (para cima). Como a gota é negativa, a força elétrica é oposta ao campo: o campo aponta para baixo (placa positiva em cima).\n\n**Critérios:** equilíbrio de forças (50%); sentido do campo (50%)."),
 ("Explique por que linhas de campo não são trajetórias de partículas carregadas.",
  None, None,
  "A linha mostra a direção da força (e da aceleração) em cada ponto. Uma partícula que já tem velocidade pode seguir um caminho diferente da linha, como uma bola lançada não segue a direção da gravidade. Só uma carga que parte do repouso num campo de linhas retas segue a linha.\n\n**Critérios:** linha = direção da força (50%); velocidade pode desviar a trajetória (50%)."),
]

QUADRO = r"""
**Campo elétrico:** força por unidade de carga: $\vec{E} = \vec{F}/q$ (N/C).

- Carga positiva: força no sentido de $\vec{E}$. Negativa: sentido oposto.

**Carga puntiforme:** $E = k\,\dfrac{|Q|}{d^2}$; aponta para fora do +, para dentro do −.

**Linhas de campo:** saem do + e chegam ao −; mais juntas = campo mais forte; **não** são trajetórias.

**Placas paralelas:** campo uniforme.

**Blindagem eletrostática:** campo nulo dentro de condutores (carro na tempestade, elevador).

**Exemplo:** $Q = 4\ \mu$C, $d = 0{,}20$ m → $E = 9{,}0 \times 10^5$ N/C; em $q = -2$ nC: $F = 1{,}8 \times 10^{-3}$ N, para Q.
"""
RODAPE = "Cabe em um quadro. Desenhe as linhas de uma carga +, de uma carga − e do par + e −."
