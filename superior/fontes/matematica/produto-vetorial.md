---
id: produto-vetorial
---

O produto vetorial de dois vetores é outro **vetor**, perpendicular aos dois. Partindo da definição geométrica, vamos chegar à fórmula em componentes (e ao determinante usado como regra prática), calculando os nove produtos entre os versores um por um.

## Hipóteses

- Dois vetores $\vec A = A_x\hat\imath + A_y\hat\jmath + A_z\hat k$ e $\vec B = B_x\hat\imath + B_y\hat\jmath + B_z\hat k$.
- Base ortonormal **dextrógira** (de mão direita): girando $\hat\imath$ para $\hat\jmath$ com os dedos da mão direita, o polegar aponta para $\hat k$.
- $\theta$ é o ângulo entre $\vec A$ e $\vec B$, com $0 \le \theta \le 180°$.

## Derivação

:::passo Ponto de partida: a definição geométrica
O produto vetorial $\vec A\times\vec B$ é o vetor com:

$$|\vec A\times\vec B| = A\,B\,\text{sen}\,\theta$$ {#modulo}

- **direção** perpendicular ao plano formado por $\vec A$ e $\vec B$;
- **sentido** dado pela regra da mão direita: dedos de $\vec A$ para $\vec B$, polegar aponta $\vec A\times\vec B$.

Por quê: é uma definição. O módulo é a área do paralelogramo formado por $\vec A$ e $\vec B$ (base $A$, altura $B\,\text{sen}\,\theta$). Por isso o produto é nulo para vetores paralelos e máximo para perpendiculares.
:::

:::figura paralelogramo Área do paralelogramo e regra da mão direita
O paralelogramo roxo tem base $A$ e altura $B\,\text{sen}\,\theta$ (linha tracejada, perpendicular à base), então sua área é $A\,B\,\text{sen}\,\theta$: é o **módulo** de $\vec A\times\vec B$. A seta curva mostra o giro de $\vec A$ para $\vec B$ pelo menor ângulo:

- giro **anti-horário** (como está na tela): com a mão direita, os dedos seguem o giro e o polegar aponta para **fora da tela** ($\odot$, sentido $+\hat k$);
- giro **horário**: o polegar aponta para **dentro da tela** ($\otimes$, sentido $-\hat k$).

Arraste a ponta de $\vec B$ para baixo de $\vec A$ e veja o sentido se inverter: é a propriedade $\vec B\times\vec A = -\vec A\times\vec B$ do passo 2. Com $\vec B$ paralelo a $\vec A$, a altura e a área vão a zero.
:::

:::passo Duas propriedades que saem da definição
**Anticomutativo:** trocar a ordem inverte o giro da mão direita, então o sentido se inverte e o módulo fica igual:

$$\vec B\times\vec A = -\,\vec A\times\vec B$$ {#anti}

**Distributivo:** $\vec A\times(\vec B + \vec C) = \vec A\times\vec B + \vec A\times\vec C$, e o mesmo pelo outro lado.

Por quê: a primeira é imediata da regra da mão direita. A segunda tem uma prova geométrica (projetar $\vec B$ e $\vec C$ no plano perpendicular a $\vec A$ e girar $90°$); aqui ela é aceita como propriedade, porque é o que permite abrir os parênteses no passo 4.
:::

:::passo Os nove produtos entre versores
Aplicando @modulo e a regra da mão direita aos versores, que têm módulo 1 e fazem $90°$ entre si:

- Versor com ele mesmo: $\theta = 0$, então $\hat\imath\times\hat\imath = \hat\jmath\times\hat\jmath = \hat k\times\hat k = \vec 0$.
- Em ordem cíclica ($\hat\imath \to \hat\jmath \to \hat k \to \hat\imath$):

$$\hat\imath\times\hat\jmath = \hat k \qquad \hat\jmath\times\hat k = \hat\imath \qquad \hat k\times\hat\imath = \hat\jmath$$ {#ciclicos}

- Na ordem contrária, por @anti: $\hat\jmath\times\hat\imath = -\hat k$, $\hat k\times\hat\jmath = -\hat\imath$, $\hat\imath\times\hat k = -\hat\jmath$.

Por quê: $\text{sen}\,90° = 1$, então cada produto de dois versores diferentes tem módulo 1 e é perpendicular aos dois, ou seja, é o terceiro versor ($\pm$). O sinal sai da regra da mão direita e da hipótese de base dextrógira.
:::

:::figura ciclo-versores O ciclo dos versores
Para lembrar @ciclicos sem decorar: escreva $\hat\imath$, $\hat\jmath$ e $\hat k$ num círculo, nessa ordem. Multiplicar dois versores **seguindo a seta** dá o terceiro com sinal $+$; **contra a seta**, com sinal $-$. Um versor com ele mesmo dá zero.
:::

:::passo Abrir os parênteses
Pela distributividade, $\vec A\times\vec B$ é a soma de nove termos, um para cada par de componentes:

$$\vec A\times\vec B = \sum_{i,\,j} A_iB_j\,(\hat e_i\times\hat e_j)$$

Escrevendo cada um com @ciclicos:

| Termo | Produto dos versores | Resultado |
|---|---|---|
| $A_xB_x$ | $\hat\imath\times\hat\imath$ | $\vec 0$ |
| $A_xB_y$ | $\hat\imath\times\hat\jmath$ | $+A_xB_y\,\hat k$ |
| $A_xB_z$ | $\hat\imath\times\hat k$ | $-A_xB_z\,\hat\jmath$ |
| $A_yB_x$ | $\hat\jmath\times\hat\imath$ | $-A_yB_x\,\hat k$ |
| $A_yB_y$ | $\hat\jmath\times\hat\jmath$ | $\vec 0$ |
| $A_yB_z$ | $\hat\jmath\times\hat k$ | $+A_yB_z\,\hat\imath$ |
| $A_zB_x$ | $\hat k\times\hat\imath$ | $+A_zB_x\,\hat\jmath$ |
| $A_zB_y$ | $\hat k\times\hat\jmath$ | $-A_zB_y\,\hat\imath$ |
| $A_zB_z$ | $\hat k\times\hat k$ | $\vec 0$ |

Por quê: os escalares $A_i$ e $B_j$ saem do produto vetorial (multiplicar um vetor por um número só muda seu módulo), e cada par de versores foi calculado no passo anterior.
:::

:::passo Juntar por versor
Agrupando os termos da tabela que multiplicam o mesmo versor:

$$\begin{aligned}\vec A\times\vec B = {}&(A_yB_z - A_zB_y)\,\hat\imath\\ &+ (A_zB_x - A_xB_z)\,\hat\jmath\\ &+ (A_xB_y - A_yB_x)\,\hat k\end{aligned}$$ {#componentes}

Essa expressão é exatamente o desenvolvimento do determinante

$$\vec A\times\vec B = \begin{vmatrix}\hat\imath&\hat\jmath&\hat k\\A_x&A_y&A_z\\B_x&B_y&B_z\end{vmatrix}$$ {#determinante}

pela primeira linha.

Por quê: o determinante é só uma forma de lembrar @componentes; ele não é um "determinante de verdade" (a primeira linha tem vetores, não números), mas a regra de expansão produz os mesmos seis termos.
:::

:::passo Conferir que o resultado respeita a definição
Duas checagens, com a álgebra feita termo a termo:

- **Perpendicular aos dois:** $(\vec A\times\vec B)\cdot\vec A = A_x(A_yB_z - A_zB_y) + A_y(A_zB_x - A_xB_z) + A_z(A_xB_y - A_yB_x) = 0$, pois os seis termos se cancelam aos pares. O mesmo vale com $\vec B$.
- **Módulo certo:** expandindo, chega-se à identidade de Lagrange

$$\begin{aligned}|\vec A\times\vec B|^2 &= A^2B^2 - (\vec A\cdot\vec B)^2\\ &= A^2B^2(1 - \cos^2\theta)\\ &= A^2B^2\,\text{sen}^2\,\theta\end{aligned}$$ {#lagrange}

que é o quadrado de @modulo.

Por quê: a fórmula em componentes foi obtida a partir da definição, então precisa reproduzi-la. Na segunda linha usamos o produto escalar, $\vec A\cdot\vec B = AB\cos\theta$, e $\text{sen}^2\theta + \cos^2\theta = 1$.
:::

:::confere Conferências
- **Número:** $\vec A = (2, 1, 0)$ e $\vec B = (1, 3, 0)$. Por @componentes, $\vec A\times\vec B = (0, 0, 2\cdot3 - 1\cdot1) = 5\,\hat k$, perpendicular ao plano $xy$, como esperado. Módulos: $\sqrt5$ e $\sqrt{10}$, então $\text{sen}\,\theta = 5/\sqrt{50} \approx 0{,}707$ e $\theta = 45°$. Pelo produto escalar, $\cos\theta = (2 + 3)/\sqrt{50} \approx 0{,}707$: também $45°$.
- **Paralelos:** com $\vec B = k\vec A$, todos os parênteses de @componentes se anulam.
- A anulação dos produtos com $\vec A$ e $\vec B$ e a identidade @lagrange foram conferidas com sympy.
:::

:::nota Onde o produto vetorial aparece na física
Torque ($\vec\tau = \vec r\times\vec F$), momento angular ($\vec L = \vec r\times\vec p$), força magnética sobre uma carga ($\vec F = q\,\vec v\times\vec B$) e sobre um fio, a lei de Biot–Savart e o vetor de Poynting. Em todos, o efeito é perpendicular às duas grandezas que o produzem.
:::
