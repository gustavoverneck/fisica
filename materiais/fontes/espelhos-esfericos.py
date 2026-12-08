"""
Fonte dos materiais de "espelhos-esfericos".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/espelhos-esfericos.py
"""
SLUG = "espelhos-esfericos"
SERIE = "2-serie"
TEMA = "Espelhos esféricos"
CODIGOS = "EM13CNT205FISc/ES · EM13CNT308 (2ª série · Integral · 3º tri)"

Q = [
 ("Num espelho esférico, a distância focal é:",
  ["igual ao raio de curvatura.", "metade do raio de curvatura.", "o dobro do raio.", "sempre 10 cm.", "zero."],
  "B", "$f = R/2$."),
 ("Um raio que incide paralelo ao eixo principal de um espelho côncavo reflete:",
  ["paralelo ao eixo.", "passando pelo foco.", "voltando sobre si mesmo.", "pelo centro C.", "não reflete."],
  "B", "Raio notável."),
 ("O espelho convexo forma, de um objeto real:",
  ["imagem real e invertida.", "imagem virtual, direita e menor.", "imagem virtual e maior.", "imagem real e maior.", "nenhuma imagem."],
  "B", "Em qualquer posição."),
 ("Um espelho de maquiagem aumenta o rosto porque é:",
  ["convexo, com o rosto além de C.", "côncavo, com o rosto entre o foco e o vértice.", "plano.", "côncavo, com o rosto além de C.", "convexo, com o rosto no foco."],
  "B", "Imagem virtual, direita e maior."),
 ("Faróis de carro usam espelhos côncavos com a lâmpada:",
  ["no centro C.", "no foco, para sair um feixe paralelo.", "no vértice.", "fora do espelho.", "atrás do espelho."],
  "B", "Raio pelo foco reflete paralelo."),
 ("Espelhos de garagem e retrovisores externos costumam ser convexos porque:",
  ["aumentam os objetos.", "ampliam o campo visual.", "formam imagens reais.", "concentram a luz.", "são mais baratos."],
  "B", "Imagens menores, campo maior."),
 ("Num espelho côncavo, um objeto colocado além do centro de curvatura forma imagem:",
  ["virtual e maior.", "real, invertida e menor.", "real e maior.", "virtual e direita.", "imprópria."],
  "B", "Caso de telescópios refletores."),
 ("Um espelho côncavo tem distância focal de 15 cm. Um objeto de 4 cm está a 45 cm dele.\n\na) Onde se forma a imagem?\n\nb) Qual o seu tamanho e como ela é?",
  None, None,
  "a) $\\frac{1}{p'} = \\frac{1}{15} - \\frac{1}{45} = \\frac{2}{45}$ → $p' = 22{,}5$ cm (real).\n\nb) $A = -22{,}5/45 = -0{,}5$; $i = -2$ cm: real, invertida e com metade do tamanho (2 cm).\n\n**Critérios:** a) 50%; b) 50%."),
 ("Um espelho convexo tem $f = -10$ cm. Um objeto está a 20 cm dele. Calcule $p'$ e o aumento e descreva a imagem.",
  None, None,
  "$\\frac{1}{p'} = -\\frac{1}{10} - \\frac{1}{20} = -\\frac{3}{20}$ → $p' \\approx -6{,}7$ cm; $A = 6{,}7/20 \\approx 0{,}33$. Imagem virtual, direita e com um terço do tamanho.\n\n**Critérios:** sinais corretos (40%); valores (40%); descrição (20%)."),
 ("Explique, com raios, por que a imagem formada por um espelho côncavo pode ser projetada numa folha de papel quando o objeto está longe, mas não quando está muito perto.",
  None, None,
  "Longe (além do foco), os raios refletidos se cruzam de verdade na frente do espelho: imagem real, que aparece no papel. Perto (entre o foco e o vértice), os raios refletidos se afastam; só seus prolongamentos se encontram atrás do espelho: imagem virtual, que não pode ser projetada.\n\n**Critérios:** caso real com raios cruzando (50%); caso virtual com prolongamentos (50%)."),
]

QUADRO = r"""
**Espelhos esféricos:** côncavo (reflete por dentro) e convexo (por fora). Elementos: V, F, C; $f = R/2$.

**Raios notáveis:** paralelo → passa por F; por F → sai paralelo; por C → volta; no vértice → simétrico.

**Côncavo:**

- objeto além de F → imagem **real e invertida** (menor, igual ou maior);
- objeto em F → imprópria (faróis);
- objeto entre F e V → **virtual, direita e maior** (maquiagem).

**Convexo:** sempre virtual, direita e menor; campo visual maior (garagem, retrovisor).

**Gauss:** $\dfrac{1}{f} = \dfrac{1}{p} + \dfrac{1}{p'}$; $A = -\dfrac{p'}{p}$ ($f > 0$ côncavo; $f < 0$ convexo; $p' > 0$ real).

**Exemplo:** $f = 10$ cm, $p = 30$ cm → $p' = 15$ cm, $A = -0{,}5$ (real, invertida, metade).
"""
RODAPE = "Cabe em um quadro. Desenhe o côncavo com os três raios notáveis e a imagem."
