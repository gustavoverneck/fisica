---
id: equacoes-muv
---

No ensino médio, as equações do movimento uniformemente variado aparecem prontas, ou saem da área do gráfico $v \times t$. Aqui elas são **deduzidas** a partir de duas definições e de uma hipótese, usando derivada e integral.

## Hipóteses

- O corpo se move ao longo de uma reta; a posição é dada pela coordenada $x(t)$.
- A aceleração é **constante**: $a(t) = a$ para todo $t$.
- No instante $t = 0$ o corpo está em $x_0$ com velocidade $v_0$ (condições iniciais).

## Derivação

:::passo Ponto de partida: as definições
A velocidade é a taxa de variação da posição, e a aceleração é a taxa de variação da velocidade:

$$v(t) = \frac{dx}{dt}$$ {#def-v}

$$a(t) = \frac{dv}{dt}$$ {#def-a}

Por quê: são definições. A derivada é o limite da razão $\Delta x/\Delta t$ quando o intervalo de tempo tende a zero, isto é, a velocidade média num intervalo cada vez menor (velocidade instantânea).
:::

:::passo Integrar a aceleração para obter a velocidade
Integramos @def-a dos dois lados, de $0$ até um instante $t$ qualquer. Para não confundir o limite de integração com a variável, chamamos a variável de integração de $t'$:

$$\int_0^{t} \frac{dv}{dt'}\,dt' = \int_0^{t} a\,dt'$$

Do lado esquerdo, o teorema fundamental do cálculo dá $v(t) - v(0) = v - v_0$. Do lado direito, como $a$ é constante, ele sai da integral: $a\int_0^t dt' = a\,t$. Então:

$$v = v_0 + a\,t$$ {#v-t}

Por quê: o teorema fundamental do cálculo diz que integrar a derivada de uma função entre dois instantes dá a variação da função entre esses instantes, $\int_a^b f'(t)\,dt = f(b) - f(a)$. A hipótese de aceleração constante é usada exatamente aqui, ao tirar $a$ da integral.
:::

:::passo Integrar a velocidade para obter a posição
Agora fazemos o mesmo com @def-v, usando a velocidade que acabamos de encontrar em @v-t:

$$\int_0^{t} \frac{dx}{dt'}\,dt' = \int_0^{t} \left(v_0 + a\,t'\right)dt'$$

O lado esquerdo vale $x - x_0$. O lado direito se separa em duas integrais:

$$\int_0^{t} v_0\,dt' + \int_0^{t} a\,t'\,dt' = v_0\,t + a\,\frac{t^2}{2}$$

Portanto:

$$x = x_0 + v_0\,t + \frac{1}{2}a\,t^2$$ {#x-t}

Por quê: $v_0$ é constante, então sua integral é $v_0 t$. Para $a\,t'$ usamos a regra da potência, $\int t'\,dt' = t'^2/2$, e avaliamos de $0$ a $t$.
:::

:::figura muv-area A integral como área sob o gráfico v × t
A integral de @x-t é a área entre a reta $v(t) = v_0 + at$ e o eixo do tempo, de $0$ até $t$. Ela se divide em duas partes:

- o **retângulo** azul, de base $t$ e altura $v_0$: área $v_0\,t$;
- o **triângulo** laranja, de base $t$ e altura $a\,t$: área $\tfrac12\,t\,(a\,t) = \tfrac12 a\,t^2$.

Mude $v_0$, $a$ e $t$. Com $a < 0$ o triângulo fica abaixo de $v_0$ e **diminui** a área; se a reta cruzar o eixo, a parte abaixo dele conta como deslocamento negativo (o corpo volta).
:::

:::passo Um resultado extra: a velocidade média
Isolando $a\,t = v - v_0$ em @v-t e substituindo em @x-t:

$$x - x_0 = v_0\,t + \frac{1}{2}(v - v_0)\,t = \frac{v_0 + v}{2}\,t$$ {#vm}

No MUV, a velocidade média num intervalo é a **média aritmética** das velocidades inicial e final.

Por quê: só reorganizamos @x-t. Esse resultado vale porque $v(t)$ é linear no tempo; num movimento com aceleração variável, ele em geral não vale.
:::

:::confere Conferências
- **Unidades:** em @x-t, cada termo tem unidade de comprimento: $[v_0 t] = (\text{m/s})(\text{s}) = \text{m}$ e $[a t^2] = (\text{m/s}^2)(\text{s}^2) = \text{m}$.
- **Caso particular:** com $a = 0$, @v-t dá $v = v_0$ e @x-t dá $x = x_0 + v_0 t$, a função do movimento uniforme.
- **Derivando de volta:** $\dfrac{d}{dt}\left(x_0 + v_0 t + \tfrac{1}{2}a t^2\right) = v_0 + a t$ e $\dfrac{d}{dt}(v_0 + a t) = a$. Recuperamos as definições.
- **Número:** com $x_0 = 10$ m, $v_0 = 0$ e $a = 2$ m/s², em $t = 4$ s: $v = 8$ m/s e $x = 10 + 16 = 26$ m.
:::

## Ponte com o ensino médio

No ensino médio, @x-t sai da **área** sob o gráfico $v \times t$: um trapézio de bases $v_0$ e $v$ e altura $t$, de área $\frac{(v_0 + v)}{2}t$, que é exatamente @vm. A integral é a generalização dessa ideia: ela calcula a área sob a curva mesmo quando o gráfico não é uma reta.
