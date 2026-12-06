"""
Fonte dos materiais de "forca-leis-newton-parte-2".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/forca_leis_newton_parte_2.py
"""
SLUG = "forca-leis-newton-parte-2"
SERIE = "1-serie"
TEMA = "Força e as Leis de Newton · Parte 2 (ação e reação)"
CODIGOS = "EM13CNT303FISa/ES · EM13CNT205FISb/ES (1ª série · Integral)"

Q = [
 ("Pela 3ª lei de Newton, as forças de ação e reação:",
  ["agem no mesmo corpo e se anulam.", "agem em corpos diferentes.", "têm módulos diferentes.", "têm o mesmo sentido.", "só existem quando há contato."],
  "B", "Cada força do par age num corpo diferente."),
 ("Ação e reação não se anulam porque:",
  ["uma é maior que a outra.", "agem em corpos diferentes.", "acontecem em instantes diferentes.", "têm direções diferentes.", "só uma delas é real."],
  "B", "Forças só se somam (e podem se anular) quando agem no mesmo corpo."),
 ("Ao andar, o que empurra você para frente é:",
  ["seu próprio músculo, sem ajuda.", "o ar.", "o chão, reagindo ao empurrão do seu pé para trás.", "o peso.", "a inércia."],
  "C", "O pé empurra o chão para trás; o chão empurra o pé para frente (atrito)."),
 ("Num chute, o pé faz 800 N na bola. A bola faz no pé:",
  ["zero.", "menos de 800 N.", "800 N, em sentido oposto.", "mais de 800 N.", "800 N, no mesmo sentido."],
  "C", "Par de ação e reação: mesmo módulo, sentidos opostos."),
 ("A Terra puxa uma maçã com 2 N. A maçã puxa a Terra com:",
  ["0 N", "uma força desprezível, muito menor que 2 N.", "2 N, para cima.", "2 N, para baixo.", "20 N."],
  "C", "Mesmo módulo; a Terra quase não se move porque tem massa enorme."),
 ("Um foguete sobe porque:",
  ["empurra o ar abaixo dele.", "os gases expelidos para baixo o empurram para cima.", "fica mais leve.", "a gravidade diminui.", "o calor o levanta."],
  "B", "O foguete empurra os gases para baixo; os gases empurram o foguete para cima. Funciona até no vácuo."),
 ("Dois patinadores parados se empurram. O de 40 kg sai com aceleração de 3 m/s². A força entre eles e a aceleração do outro, de 60 kg, são:",
  ["120 N e 2 m/s²", "120 N e 3 m/s²", "60 N e 1 m/s²", "180 N e 3 m/s²", "40 N e 0,67 m/s²"],
  "A", "$F = 40 \\cdot 3 = 120$ N; $a = 120 / 60 = 2$ m/s²."),
 ("Uma moto (200 kg) bate num caminhão (8 000 kg). Durante a batida, a força entre eles chega a 40 000 N.\n\na) Qual força a moto recebe? E o caminhão?\n\nb) Calcule a aceleração de cada um.\n\nc) Explique por que o piloto da moto corre muito mais risco.",
  None, None,
  "a) Os dois recebem 40 000 N, em sentidos opostos (3ª lei).\n\nb) Moto: $40\\,000/200 = 200$ m/s². Caminhão: $40\\,000/8\\,000 = 5$ m/s².\n\nc) A moto tem massa muito menor, então sofre aceleração 40 vezes maior; isso é o que fere o piloto.\n\n**Critérios:** a) 30%; b) 40%; c) 30%."),
 ("Um livro está em repouso sobre a mesa.\n\na) Cite as duas forças que agem no livro.\n\nb) Para cada uma, indique a reação e em que corpo ela age.",
  None, None,
  "a) Peso (a Terra puxa o livro para baixo) e normal (a mesa empurra o livro para cima).\n\nb) Reação do peso: o livro puxa a Terra para cima (age na Terra). Reação da normal: o livro empurra a mesa para baixo (age na mesa). Peso e normal **não** são par entre si.\n\n**Critérios:** a) 40%; b) 60%."),
 ("Um aluno diz: \"Se o cavalo puxa a carroça e a carroça puxa o cavalo com a mesma força, eles nunca vão sair do lugar\". Explique o erro.",
  None, None,
  "As duas forças agem em corpos diferentes e não se anulam. A carroça anda porque a força do cavalo nela é maior que o atrito nas rodas. O cavalo anda porque o chão o empurra para frente (reação ao empurrão das patas) com força maior que a puxada da carroça.\n\n**Critérios:** corpos diferentes (50%); análise das forças em cada corpo (50%)."),
]

QUADRO = r"""
## FORÇA E AS LEIS DE NEWTON (PARTE 2)

## 3ª LEI · AÇÃO E REAÇÃO

Se A faz força em B, B faz força em A:

- mesmo **módulo** e mesma **direção**;
- **sentidos opostos**;
- em **corpos diferentes** → não se anulam.

$\vec F_{A \to B} = -\,\vec F_{B \to A}$

## EXEMPLOS DE PARES

- Pé empurra o chão para trás · chão empurra o pé para frente.
- Foguete empurra os gases para baixo · gases empurram o foguete para cima.
- Terra puxa você · você puxa a Terra.

## COM A 2ª LEI

Patinadores de 50 kg e 75 kg, empurrão de 150 N: $a = 3{,}0$ m/s² e $a = 2{,}0$ m/s².
"""
RODAPE = "Cabe em um quadro. Peso e normal NÃO são par de ação e reação (próxima aula)."
