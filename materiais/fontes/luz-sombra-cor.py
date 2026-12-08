"""
Fonte dos materiais de "luz-sombra-cor".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/luz-sombra-cor.py
"""
SLUG = "luz-sombra-cor"
SERIE = "2-serie"
TEMA = "Introdução à óptica: luz, sombra e cor"
CODIGOS = "EM13CNT205FISc/ES · EM13CNT308 (2ª série · Integral · 3º tri)"

Q = [
 ("Enxergamos um livro sobre a mesa porque:",
  ["nossos olhos lançam raios até ele.", "a luz refletida pelo livro chega aos nossos olhos.", "o livro produz luz própria.", "o ar fica colorido.", "o cérebro imagina o livro."],
  "B", "O livro é fonte secundária."),
 ("São fontes primárias de luz:",
  ["Lua e espelho.", "Sol e lâmpada acesa.", "livro e parede.", "Lua e planetas.", "nuvem e neblina."],
  "B", "Produzem a própria luz."),
 ("Um vidro fosco de banheiro é um meio:",
  ["transparente.", "translúcido.", "opaco.", "refletor.", "polarizador."],
  "B", "Deixa passar luz, mas sem imagem nítida."),
 ("A formação de sombras é evidência de que a luz:",
  ["é uma onda sonora.", "se propaga em linha reta num meio uniforme.", "não se propaga no vácuo.", "é sempre branca.", "é emitida pelos olhos."],
  "B", "Propagação retilínea."),
 ("Iluminado por uma fonte extensa, um objeto opaco produz no anteparo:",
  ["só sombra nítida.", "sombra e penumbra.", "nenhuma sombra.", "uma imagem colorida.", "uma imagem ampliada."],
  "B", "Na penumbra, só parte da fonte ilumina."),
 ("Uma folha verde, iluminada só com luz vermelha, parece:",
  ["verde.", "vermelha.", "escura (quase preta).", "amarela.", "branca."],
  "C", "Ela reflete o verde, que não está presente."),
 ("Na tela de um celular, as luzes vermelha, verde e azul acesas juntas e com a mesma intensidade formam:",
  ["preto.", "marrom.", "branco.", "cinza escuro.", "amarelo."],
  "C", "Mistura aditiva."),
 ("Numa câmara escura de orifício com 30 cm de profundidade, a imagem de uma árvore situada a 12 m tem 10 cm de altura.\n\na) Qual a altura da árvore?\n\nb) A imagem é direita ou invertida? Por quê?",
  None, None,
  "a) $\\dfrac{i}{o} = \\dfrac{p'}{p}$ → $o = 0{,}10 \\times \\dfrac{12}{0{,}30} = 4{,}0$ m.\n\nb) Invertida: os raios do topo e da base se cruzam no orifício (propagação retilínea).\n\n**Critérios:** a) 60%; b) 40%."),
 ("Um poste projeta uma sombra de 6,0 m no chão no mesmo instante em que uma pessoa de 1,6 m projeta uma sombra de 2,0 m. Qual a altura do poste?",
  None, None,
  "Semelhança de triângulos: $\\dfrac{H}{6{,}0} = \\dfrac{1{,}6}{2{,}0}$ → $H = 4{,}8$ m.\n\n**Critérios:** proporção correta (60%); resultado (40%)."),
 ("Explique por que uma camisa branca parece vermelha sob luz vermelha, enquanto uma camisa azul parece escura sob a mesma luz.",
  None, None,
  "A camisa branca reflete todas as cores; sob luz vermelha, só há vermelho para refletir, então ela parece vermelha. A camisa azul reflete só o azul e absorve o vermelho: sem azul na luz, quase nada é refletido e ela parece escura.\n\n**Critérios:** branca reflete tudo (50%); azul absorve o vermelho (50%)."),
]

QUADRO = r"""
**Ver:** a luz que sai do objeto chega ao olho (o olho só recebe).

- Fonte primária (produz luz) × secundária (reflete).
- Meios: transparente, translúcido, opaco.
- Princípios: propagação retilínea, independência dos raios, reversibilidade.

**Sombra:** fonte pontual → sombra nítida; fonte extensa → sombra + **penumbra**.

**Câmara escura:** imagem invertida; $\dfrac{i}{o} = \dfrac{p'}{p}$.

**Cor:** luz branca = mistura de cores. O objeto reflete algumas cores e absorve as outras.

- Vermelha sob luz azul → escura. Branco reflete tudo; preto absorve quase tudo.
- Telas: vermelho + verde = amarelo; vermelho + verde + azul = branco.

**Exemplo:** prédio de 15 m a 30 m, caixa de 20 cm → $i = 15 \times 0{,}20/30 = 0{,}10$ m (invertida).
"""
RODAPE = "Cabe em um quadro. Desenhe a sombra com fonte pontual e com fonte extensa."
