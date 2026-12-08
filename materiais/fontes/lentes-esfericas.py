"""
Fonte dos materiais de "lentes-esfericas".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/lentes-esfericas.py
"""
SLUG = "lentes-esfericas"
SERIE = "2-serie"
TEMA = "Lentes esféricas"
CODIGOS = "EM13CNT205FISc/ES · EM13CNT308 (2ª série · Integral · 3º tri)"

Q = [
 ("No ar, uma lente de vidro com bordas finas é:",
  ["divergente.", "convergente.", "plana.", "um espelho.", "sempre divergente."],
  "B", "Bordas finas convergem a luz."),
 ("Um raio que passa pelo centro óptico de uma lente delgada:",
  ["volta.", "passa sem desviar.", "vai para o foco.", "sai paralelo ao eixo.", "é absorvido."],
  "B", "Raio notável."),
 ("A lente divergente forma, de um objeto real, imagem:",
  ["real e maior.", "virtual, direita e menor.", "real e invertida.", "virtual e maior.", "imprópria."],
  "B", "Em qualquer posição."),
 ("Para funcionar como lupa, o objeto deve estar:",
  ["além de 2F de uma convergente.", "entre o foco e uma lente convergente.", "no foco de uma divergente.", "muito longe de uma divergente.", "sobre 2F."],
  "B", "Imagem virtual, direita e maior."),
 ("A câmera de um celular forma, no sensor, uma imagem:",
  ["virtual e maior.", "real, invertida e menor.", "real e maior.", "virtual e direita.", "imprópria."],
  "B", "Objeto longe de uma lente convergente."),
 ("Óculos de +4 dioptrias têm lentes:",
  ["divergentes com f = 0,25 m.", "convergentes com f = 0,25 m.", "convergentes com f = 4 m.", "divergentes com f = −4 m.", "planas."],
  "B", "$f = 1/4 = 0{,}25$ m; vergência positiva."),
 ("Cobrindo metade de uma lente que projeta uma imagem, a imagem:",
  ["perde metade.", "fica inteira e mais escura.", "inverte.", "dobra de tamanho.", "some."],
  "B", "Cada ponto recebe luz de toda a lente."),
 ("Uma lente convergente de $f = 20$ cm projeta a imagem de um objeto de 2 cm, colocado a 30 cm dela.\n\na) A que distância da lente deve ficar a tela?\n\nb) Qual o tamanho da imagem e como ela é?",
  None, None,
  "a) $\\frac{1}{p'} = \\frac{1}{20} - \\frac{1}{30} = \\frac{1}{60}$ → $p' = 60$ cm.\n\nb) $A = -60/30 = -2$: imagem real, invertida, com 4 cm.\n\n**Critérios:** a) 50%; b) 50%."),
 ("Uma lente divergente tem $f = -25$ cm. Um objeto está a 50 cm dela. Calcule $p'$ e $A$ e descreva a imagem.",
  None, None,
  "$\\frac{1}{p'} = -\\frac{1}{25} - \\frac{1}{50} = -\\frac{3}{50}$ → $p' \\approx -16{,}7$ cm; $A = 16{,}7/50 \\approx 0{,}33$. Virtual, direita e com um terço do tamanho.\n\n**Critérios:** sinais (40%); valores (40%); descrição (20%)."),
 ("Explique, com o caminho dos raios, por que a lupa só aumenta a imagem quando está perto do objeto (a menos de uma distância focal).",
  None, None,
  "Com o objeto entre o foco e a lente, os raios que saem da lente divergem; seus prolongamentos se encontram do mesmo lado do objeto, formando uma imagem virtual, direita e maior. Com o objeto além do foco, os raios convergem do outro lado: imagem real e invertida, que não é vista como uma ampliação direita.\n\n**Critérios:** caso virtual (60%); contraste com o caso real (40%)."),
]

QUADRO = r"""
**Lentes (no ar):** convergente (bordas finas) × divergente (bordas grossas).

**Raios notáveis:** paralelo → sai pelo foco (ou parece vir dele); pelo centro → não desvia; pelo foco → sai paralelo.

**Convergente:**

- objeto longe → real, invertida, menor (câmera, olho);
- entre F e 2F → real, invertida, maior (projetor);
- entre F e a lente → virtual, direita, maior (lupa).

**Divergente:** sempre virtual, direita e menor.

**Gauss:** $\dfrac{1}{f} = \dfrac{1}{p} + \dfrac{1}{p'}$; $A = -\dfrac{p'}{p}$. **Vergência:** $V = 1/f$ (f em m) em dioptrias = "grau".

**Exemplo:** lupa de $f = 5$ cm a 4 cm da formiga → $p' = -20$ cm, $A = 5$.
"""
RODAPE = "Cabe em um quadro. Desenhe a lupa com os raios e a imagem virtual."
