"""
Fonte dos materiais de "espelhos-planos".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/espelhos-planos.py
"""
SLUG = "espelhos-planos"
SERIE = "2-serie"
TEMA = "Reflexão e espelhos planos"
CODIGOS = "EM13CNT205FISc/ES · EM13CNT308 (2ª série · Integral · 3º tri)"

Q = [
 ("Um raio de luz incide num espelho plano formando 30° com a normal. O ângulo de reflexão é:",
  ["15°.", "30°.", "60°.", "90°.", "120°."],
  "B", "Ângulo de incidência = ângulo de reflexão."),
 ("Vemos uma parede branca de qualquer ponto da sala por causa da:",
  ["reflexão regular.", "reflexão difusa.", "refração.", "absorção total.", "polarização."],
  "B", "Superfície áspera espalha a luz."),
 ("A imagem de um objeto num espelho plano é:",
  ["real, invertida e menor.", "virtual, direita e do mesmo tamanho.", "real e do mesmo tamanho.", "virtual e maior.", "virtual e invertida de cabeça para baixo."],
  "B", "Formada pelos prolongamentos dos raios."),
 ("Uma pessoa está a 2 m de um espelho plano. A distância entre ela e sua imagem é:",
  ["1 m.", "2 m.", "4 m.", "8 m.", "0 m."],
  "C", "A imagem fica 2 m atrás do espelho."),
 ("Se a pessoa se afasta 1 m do espelho, a distância entre ela e sua imagem:",
  ["aumenta 1 m.", "aumenta 2 m.", "não muda.", "diminui 2 m.", "dobra sempre."],
  "B", "Cada lado ganha 1 m."),
 ("Dois espelhos planos formam um ângulo de 45°. O número de imagens de um objeto entre eles é:",
  ["3.", "5.", "7.", "8.", "9."],
  "C", "$N = 360/45 - 1 = 7$."),
 ("A palavra AMBULÂNCIA é escrita ao contrário na frente do veículo porque o espelho plano:",
  ["aumenta as letras.", "troca esquerda e direita.", "inverte de cabeça para baixo.", "apaga as letras.", "forma imagem real."],
  "B", "Imagem enantiomorfa."),
 ("Uma pessoa de 1,80 m, com os olhos a 1,70 m do chão, quer se ver de corpo inteiro num espelho vertical.\n\na) Qual o menor tamanho do espelho?\n\nb) A que altura do chão deve ficar a borda inferior?",
  None, None,
  "a) Metade da altura: $1{,}80/2 = 0{,}90$ m.\n\nb) Metade da altura dos olhos: $1{,}70/2 = 0{,}85$ m.\n\n**Critérios:** a) 50%; b) 50%."),
 ("Explique, com um desenho de raios, por que a imagem num espelho plano é chamada de virtual.",
  None, None,
  "Os raios que saem do objeto refletem no espelho e chegam ao olho. Eles não passam por trás do espelho: só os prolongamentos dos raios refletidos se encontram ali. Como a imagem é formada por prolongamentos, e não por raios reais, ela não pode ser projetada numa tela: é virtual.\n\n**Critérios:** desenho com i = r (40%); prolongamentos atrás do espelho (40%); não pode ser projetada (20%)."),
 ("Um colega diz que, para se ver inteiro num espelho pequeno, basta se afastar dele. Ele está certo? Justifique.",
  None, None,
  "Não. O pedaço de espelho usado para ver do topo da cabeça aos pés é sempre metade da altura da pessoa, a qualquer distância; afastar-se não muda isso (a imagem também se afasta na mesma proporção).\n\n**Critérios:** resposta correta (40%); justificativa com metade da altura e independência da distância (60%)."),
]

QUADRO = r"""
**Leis da reflexão:** raio incidente, normal e refletido no mesmo plano; $\hat{i} = \hat{r}$ (a partir da normal).

- Regular (superfície lisa) × difusa (áspera: é como vemos os objetos).

**Espelho plano — imagem:**

- virtual (prolongamentos), direita, mesmo tamanho;
- simétrica: mesma distância atrás do espelho;
- troca esquerda e direita (AMBULÂNCIA).

**Corpo inteiro:** espelho com **metade da altura**, borda de baixo na metade da altura dos olhos; não depende da distância.

**Translação:** afastar 1 m → distância até a imagem aumenta 2 m.

**Associação:** $N = \dfrac{360^\circ}{\alpha} - 1$ (90° → 3; 60° → 5).

**Exemplo:** 1,70 m, olhos a 1,60 m → espelho de 0,85 m, começando a 0,80 m do chão.
"""
RODAPE = "Cabe em um quadro. Desenhe o objeto, o espelho, dois raios até o olho e a imagem atrás."
