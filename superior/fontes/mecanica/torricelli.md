---
id: torricelli
---

A equação de Torricelli relaciona velocidade e deslocamento **sem passar pelo tempo**. Vamos deduzi-la de três maneiras diferentes: cada uma mostra uma ideia que volta muitas vezes na física.

## Hipóteses

- Movimento retilíneo com aceleração **constante** $a$.
- Velocidade $v_0$ na posição $x_0$ e velocidade $v$ na posição $x$; $\Delta x = x - x_0$.

## Derivação 1: eliminando o tempo

:::passo Isolar o tempo na equação da velocidade
Da equação da velocidade do MUV,

$$v = v_0 + a\,t \quad\Rightarrow\quad t = \frac{v - v_0}{a}$$ {#tempo}

Por quê: é a equação $v = v_0 + at$, deduzida na derivação das equações do MUV. Supomos $a \neq 0$ (com $a = 0$ a velocidade não muda e a relação é trivial).
:::

:::passo Substituir na equação da posição
Levamos @tempo para $\Delta x = v_0\,t + \tfrac{1}{2}a\,t^2$:

$$\Delta x = v_0\,\frac{v - v_0}{a} + \frac{1}{2}a\left(\frac{v - v_0}{a}\right)^2$$

Multiplicando tudo por $2a$:

$$\begin{aligned}2a\,\Delta x &= 2v_0(v - v_0) + (v - v_0)^2\\ &= 2v_0v - 2v_0^2 + v^2 - 2v_0v + v_0^2\end{aligned}$$

Os termos $2v_0v$ se cancelam e sobra:

$$v^2 = v_0^2 + 2a\,\Delta x$$ {#torricelli}

Por quê: é só álgebra. Ao elevar $(v - v_0)/a$ ao quadrado, um fator $a$ do denominador cancela com o $a$ que multiplica, por isso multiplicar por $2a$ limpa todas as frações.
:::

:::figura frenagem Torricelli numa frenagem
Em @torricelli, $v^2$ é uma função **linear** de $\Delta x$: o gráfico de $v^2$ contra $\Delta x$ é uma reta que começa em $v_0^2$ e tem inclinação $2a$ (negativa numa frenagem). O carro para onde a reta cruza o eixo, em $\Delta x = v_0^2/(2|a|)$.

A reta tracejada mostra o mesmo freio com o **dobro** da velocidade inicial: ela começa 4 vezes mais alto e cruza o eixo 4 vezes mais longe.
:::

## Derivação 2: regra da cadeia

:::passo Escrever a aceleração como derivada em relação à posição
Pela regra da cadeia, se $v$ depende de $x$ e $x$ depende de $t$:

$$a = \frac{dv}{dt} = \frac{dv}{dx}\,\frac{dx}{dt} = v\,\frac{dv}{dx}$$ {#cadeia}

Por quê: a regra da cadeia diz que $\frac{d}{dt}f(x(t)) = f'(x)\,\frac{dx}{dt}$, e $\frac{dx}{dt}$ é a própria velocidade.
:::

:::passo Separar as variáveis e integrar
De @cadeia, $a\,dx = v\,dv$. Integrando de $(x_0, v_0)$ até $(x, v)$:

$$\int_{x_0}^{x} a\,dx' = \int_{v_0}^{v} v'\,dv'$$

$$a\,(x - x_0) = \frac{v^2}{2} - \frac{v_0^2}{2}$$

que é @torricelli multiplicada por $1/2$.

Por quê: com $a$ constante, a integral da esquerda é $a\,\Delta x$; a da direita usa a regra da potência. Esse truque, trocar a variável tempo pela posição, funciona também quando a aceleração depende da posição, como numa mola.
:::

## Derivação 3: trabalho e energia

:::passo Usar o teorema trabalho–energia
Uma força resultante constante $F = ma$ ao longo de $\Delta x$ realiza trabalho $W = F\,\Delta x$, que é igual à variação da energia cinética:

$$m\,a\,\Delta x = \frac{1}{2}m v^2 - \frac{1}{2}m v_0^2$$

Dividindo por $m/2$, aparece de novo @torricelli.

Por quê: o teorema trabalho–energia é a Derivação 2 multiplicada pela massa: $m\,a\,dx = m\,v\,dv$. Por isso as duas dão o mesmo resultado; a energia é uma forma de organizar a mesma conta.
:::

:::confere Conferências
- **Unidades:** $[v^2] = \text{m}^2/\text{s}^2$ e $[a\,\Delta x] = (\text{m/s}^2)(\text{m}) = \text{m}^2/\text{s}^2$.
- **Frenagem:** com $v = 0$, $\Delta x = \dfrac{v_0^2}{2|a|}$: dobrar a velocidade quadruplica a distância de frenagem.
- **Número:** um carro a $20$ m/s que freia com $|a| = 5$ m/s² para em $\Delta x = 400/10 = 40$ m.
- **Queda livre:** com $v_0 = 0$, $a = g$ e $\Delta x = h$, obtemos $v = \sqrt{2gh}$, o mesmo resultado da conservação da energia.
:::
