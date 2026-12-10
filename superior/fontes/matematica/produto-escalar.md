---
id: produto-escalar
---

O produto escalar tem duas formas: uma **geométrica**, com o ângulo entre os vetores, e uma **em componentes**, que só usa os números de cada vetor. Vamos mostrar que as duas dão sempre o mesmo resultado, usando apenas a lei dos cossenos e o teorema de Pitágoras.

## Hipóteses

- Dois vetores $\vec A$ e $\vec B$ no espaço, com componentes cartesianas $\vec A = (A_x, A_y, A_z)$ e $\vec B = (B_x, B_y, B_z)$.
- Os eixos $x$, $y$ e $z$ são perpendiculares entre si (base ortonormal $\hat\imath$, $\hat\jmath$, $\hat k$).
- $\theta$ é o ângulo entre $\vec A$ e $\vec B$ quando os dois saem do mesmo ponto, com $0 \le \theta \le 180°$.

## Derivação

:::passo Ponto de partida: a definição geométrica
O produto escalar é definido como o produto dos módulos pelo cosseno do ângulo entre os vetores:

$$\vec A\cdot\vec B = A\,B\cos\theta$$ {#definicao}

O resultado é um **número** (um escalar), não um vetor.

Por quê: é uma definição, escolhida porque tem um significado geométrico simples, mostrado na figura a seguir: $B\cos\theta$ é a **projeção** de $\vec B$ sobre a direção de $\vec A$. Por isso o produto mede "quanto um vetor está na direção do outro".
:::

:::figura projecao A projeção de B sobre a direção de A
Imagine uma luz caindo perpendicularmente à reta de $\vec A$: a **sombra** de $\vec B$ sobre essa reta é a projeção. No triângulo retângulo formado por $\vec B$, pela linha tracejada e pela sombra, $\vec B$ é a hipotenusa e a sombra é o cateto vizinho ao ângulo $\theta$, então a sombra mede $B\cos\theta$. Multiplicando pelo comprimento de $\vec A$:

$$\vec A\cdot\vec B = A\,(B\cos\theta)$$

Arraste a ponta de $\vec B$ (ou use o controle) e observe:

- **$\theta < 90°$:** a sombra cai no mesmo sentido de $\vec A$ e o produto é **positivo**;
- **$\theta = 90°$:** a sombra some e o produto é **zero**, qualquer que seja o tamanho dos vetores;
- **$\theta > 90°$:** a sombra cai para trás e o produto é **negativo**;
- **$\theta = 0°$ e $\theta = 180°$:** a sombra é o próprio $\vec B$, e o produto vale $+AB$ ou $-AB$.

A conta é simétrica: projetar $\vec A$ sobre a direção de $\vec B$ dá $B\,(A\cos\theta)$, o mesmo número.
:::

:::passo Montar um triângulo com os dois vetores
Colocando $\vec A$ e $\vec B$ saindo do mesmo ponto, o vetor que vai da ponta de $\vec B$ até a ponta de $\vec A$ é $\vec A - \vec B$. Os três formam um triângulo de lados $A$, $B$ e $|\vec A - \vec B|$, e o ângulo entre os lados $A$ e $B$ é $\theta$. Pela lei dos cossenos:

$$|\vec A - \vec B|^2 = A^2 + B^2 - 2AB\cos\theta$$ {#cossenos}

Por quê: a lei dos cossenos vale para qualquer triângulo. Com $\theta = 90°$ ela vira o teorema de Pitágoras; o termo $-2AB\cos\theta$ corrige o caso em que o ângulo não é reto.
:::

:::figura triangulo O triângulo de A, B e A − B
Os vetores $\vec A$ (azul) e $\vec B$ (vermelho) saem do mesmo ponto; a seta verde vai da ponta de $\vec B$ à ponta de $\vec A$ e é $\vec A - \vec B$, porque $\vec B + (\vec A - \vec B) = \vec A$. Gire $\vec B$: a leitura calcula $|\vec A - \vec B|^2$ pelos **dois caminhos** desta derivação (lei dos cossenos, @cossenos, e componentes, @pitagoras) e mostra que os números coincidem para qualquer ângulo.
:::

:::passo Calcular o mesmo comprimento pelas componentes
O vetor $\vec A - \vec B$ tem componentes $(A_x - B_x,\ A_y - B_y,\ A_z - B_z)$. Como os eixos são perpendiculares, o quadrado do seu comprimento é a soma dos quadrados das componentes:

$$\begin{aligned}|\vec A - \vec B|^2 = {}&(A_x - B_x)^2 + (A_y - B_y)^2\\ &+ (A_z - B_z)^2\end{aligned}$$ {#pitagoras}

Por quê: é o teorema de Pitágoras aplicado duas vezes: primeiro no plano $xy$, depois entre essa diagonal e o eixo $z$. Ele só vale porque a base é ortonormal (hipótese).
:::

:::passo Expandir os quadrados
Usando $(a - b)^2 = a^2 - 2ab + b^2$ em cada termo de @pitagoras:

$$\begin{aligned}|\vec A - \vec B|^2 = {}&\left(A_x^2 + A_y^2 + A_z^2\right)\\ &+ \left(B_x^2 + B_y^2 + B_z^2\right)\\ &- 2\left(A_xB_x + A_yB_y + A_zB_z\right)\end{aligned}$$

O primeiro parêntese é $A^2$ e o segundo é $B^2$ (Pitágoras de novo, agora para $\vec A$ e para $\vec B$ sozinhos):

$$\begin{aligned}|\vec A - \vec B|^2 = {}&A^2 + B^2\\ &- 2\left(A_xB_x + A_yB_y + A_zB_z\right)\end{aligned}$$ {#expandido}

Por quê: só reagrupamos os nove termos da expansão em três grupos: os quadrados de $\vec A$, os de $\vec B$ e os produtos cruzados.
:::

:::passo Comparar as duas expressões
@cossenos e @expandido calculam o mesmo comprimento, então são iguais. Os termos $A^2 + B^2$ aparecem dos dois lados e se cancelam:

$$-2AB\cos\theta = -2\left(A_xB_x + A_yB_y + A_zB_z\right)$$

Dividindo por $-2$ e usando @definicao:

$$\begin{aligned}\vec A\cdot\vec B &= A\,B\cos\theta\\ &= A_xB_x + A_yB_y + A_zB_z\end{aligned}$$ {#resultado}

Por quê: duas expressões para a mesma grandeza geométrica precisam dar o mesmo número. Nenhuma hipótese nova entrou: a forma em componentes é uma consequência da definição geométrica, e não outra definição.
:::

## Consequências imediatas

- **Ângulo entre dois vetores** a partir das componentes:

$$\cos\theta = \frac{A_xB_x + A_yB_y + A_zB_z}{A\,B}$$ {#angulo}

- **Teste de perpendicularidade:** $\vec A \perp \vec B$ se, e somente se, $A_xB_x + A_yB_y + A_zB_z = 0$ (com $\vec A$ e $\vec B$ não nulos).
- **Produtos dos versores:** $\hat\imath\cdot\hat\imath = \hat\jmath\cdot\hat\jmath = \hat k\cdot\hat k = 1$ e $\hat\imath\cdot\hat\jmath = \hat\jmath\cdot\hat k = \hat k\cdot\hat\imath = 0$.
- **Módulo de um vetor:** $\vec A\cdot\vec A = A^2$, então $A = \sqrt{\vec A\cdot\vec A}$.

:::confere Conferências
- **Vetores iguais:** com $\vec B = \vec A$, @resultado dá $A_x^2 + A_y^2 + A_z^2 = A^2$, e @definicao dá $A\cdot A\cos 0 = A^2$. Coincidem.
- **Número:** $\vec A = (3, 4, 0)$ e $\vec B = (4, 3, 0)$. Componentes: $12 + 12 = 24$. Módulos: $5$ e $5$. Por @angulo, $\cos\theta = 24/25 = 0{,}96$, então $\theta \approx 16{,}3°$. Conferindo pela geometria: $\vec A$ faz $53{,}1°$ com o eixo $x$ e $\vec B$ faz $36{,}9°$; a diferença é $16{,}3°$.
- **Sinal:** o produto é negativo quando $\theta > 90°$, porque o cosseno é negativo nesse intervalo.
- A álgebra de @pitagoras a @expandido foi conferida com sympy.
:::

:::nota Onde o produto escalar aparece na física
Trabalho de uma força ($W = \vec F\cdot\vec d$), potência ($P = \vec F\cdot\vec v$), fluxo de um campo por uma superfície ($\vec E\cdot d\vec A$) e a lei de Malus na polarização. Em todos, só a parte de um vetor **na direção** do outro importa.
:::
