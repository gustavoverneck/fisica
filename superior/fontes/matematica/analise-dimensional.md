---
id: analise-dimensional
---

Toda equação física correta tem as **mesmas unidades** dos dois lados. Essa exigência, por si só, já descobre a forma de muitas leis sem resolver nenhuma equação. Vamos usá-la para encontrar o período do pêndulo e a velocidade de uma onda numa corda, e ver também até onde ela **não** chega.

## Hipóteses

- As grandezas da mecânica podem ser escritas a partir de três dimensões fundamentais: massa $\mathsf M$, comprimento $\mathsf L$ e tempo $\mathsf T$.
- Uma lei física não depende das unidades escolhidas (metro ou pé, segundo ou hora).
- Sabemos, por experiência ou intuição física, **de quais grandezas** o resultado pode depender.

## Derivação

:::passo Ponto de partida: dimensões e homogeneidade
A dimensão de uma grandeza $Q$, escrita $[Q]$, diz como ela é feita de $\mathsf M$, $\mathsf L$ e $\mathsf T$:

| Grandeza | Dimensão |
|---|---|
| velocidade | $\mathsf L\,\mathsf T^{-1}$ |
| aceleração ($g$) | $\mathsf L\,\mathsf T^{-2}$ |
| força | $\mathsf M\,\mathsf L\,\mathsf T^{-2}$ |
| densidade linear ($\mu$, kg/m) | $\mathsf M\,\mathsf L^{-1}$ |
| ângulo (rad) | adimensional |

**Princípio da homogeneidade:** só se podem igualar ou somar grandezas de mesma dimensão.

Por quê: se os dois lados de uma igualdade tivessem dimensões diferentes, trocar de unidade (de metro para centímetro, por exemplo) mudaria um lado e não o outro, e a igualdade deixaria de valer. Isso contraria a hipótese de que a lei não depende das unidades.
:::

:::passo Pêndulo: escrever a forma mais geral possível
O período $T_p$ de um pêndulo pode depender do comprimento $L$, da gravidade $g$ e da massa $m$. Supomos um produto de potências, com uma constante sem dimensão $C$:

$$T_p = C\,L^a\,g^b\,m^c$$ {#ansatz}

Por quê: qualquer combinação dessas grandezas que tenha dimensão de tempo pode ser escrita assim. A constante $C$ é um número puro, e a análise dimensional não consegue determiná-la.
:::

:::passo Igualar as dimensões
Substituindo as dimensões em @ansatz:

$$\mathsf T^1 = \mathsf L^a\,\left(\mathsf L\,\mathsf T^{-2}\right)^b\,\mathsf M^c = \mathsf L^{a+b}\,\mathsf T^{-2b}\,\mathsf M^c$$

Para os dois lados serem iguais, o expoente de cada dimensão tem de coincidir:

$$\begin{aligned}\mathsf M&:\quad c = 0\\ \mathsf L&:\quad a + b = 0\\ \mathsf T&:\quad -2b = 1\end{aligned}$$ {#sistema}

Por quê: $\mathsf M$, $\mathsf L$ e $\mathsf T$ são independentes (não dá para escrever uma em termos das outras), então a igualdade de potências exige a igualdade de cada expoente separadamente.
:::

:::passo Resolver o sistema
De @sistema: $b = -\tfrac12$, então $a = \tfrac12$, e $c = 0$. Levando de volta a @ansatz:

$$T_p = C\,L^{1/2}\,g^{-1/2} = C\sqrt{\frac{L}{g}}$$ {#pendulo}

**A massa não aparece**: não existe outra grandeza com $\mathsf M$ para cancelar o quilograma.

Por quê: é a solução única do sistema linear @sistema (três equações, três incógnitas). A resolução da equação de movimento, na derivação do pêndulo simples, confirma o resultado e dá $C = 2\pi$ para ângulos pequenos.
:::

:::figura dois-pendulos O que @pendulo prevê sem conhecer C
O pêndulo azul tem fio 4 vezes mais comprido que o vermelho. Como $T_p \propto \sqrt{L}$, o período do azul deve ser $\sqrt4 = 2$ vezes maior, seja qual for o valor de $C$. Solte os dois: o vermelho faz duas idas e voltas enquanto o azul faz uma.
:::

:::passo Velocidade de uma onda numa corda
A velocidade $v$ de um pulso numa corda pode depender da tração $F$ (uma força) e da densidade linear $\mu$. Escrevendo $v = C\,F^a\,\mu^b$:

$$\mathsf L\,\mathsf T^{-1} = \left(\mathsf M\,\mathsf L\,\mathsf T^{-2}\right)^a\left(\mathsf M\,\mathsf L^{-1}\right)^b = \mathsf M^{a+b}\,\mathsf L^{a-b}\,\mathsf T^{-2a}$$

Igualando expoentes: $\mathsf M$: $a + b = 0$; $\mathsf L$: $a - b = 1$; $\mathsf T$: $-2a = -1$. Logo $a = \tfrac12$ e $b = -\tfrac12$:

$$v = C\sqrt{\frac{F}{\mu}}$$ {#corda}

Por quê: o mesmo procedimento do pêndulo. A equação de onda, deduzida da segunda lei de Newton num pedaço da corda, mostra que aqui $C = 1$.
:::

:::passo O limite do método: grandezas sem dimensão
No pêndulo, a amplitude $\theta_0$ é um ângulo, adimensional. Qualquer função dela pode multiplicar @pendulo sem estragar as dimensões:

$$T_p = \sqrt{\frac{L}{g}}\;f(\theta_0)$$ {#limite}

A análise dimensional **não** consegue dizer se o período depende da amplitude. Só a equação de movimento mostra que $f(\theta_0) \to 2\pi$ quando $\theta_0 \to 0$ e que cresce para amplitudes maiores.

Por quê: um número puro elevado a qualquer potência continua sem dimensão, então não entra no sistema de expoentes. Essa é a ideia do teorema $\Pi$ de Buckingham: a análise dimensional determina a resposta a menos de uma função das combinações adimensionais do problema.
:::

:::confere Conferências
- **Número:** com $C = 2\pi$, $L = 1{,}00$ m e $g = 9{,}81$ m/s², @pendulo dá $T_p \approx 2{,}01$ s, o valor medido para pêndulos de 1 m.
- **Escala:** @pendulo prevê que quadruplicar o comprimento dobra o período, sem precisar conhecer $C$.
- **Unidades da corda:** $\sqrt{\text{N}/(\text{kg/m})} = \sqrt{(\text{kg·m/s}^2)(\text{m/kg})} = \sqrt{\text{m}^2/\text{s}^2} = \text{m/s}$.
- Os sistemas de expoentes dos dois exemplos foram resolvidos com sympy.
:::

:::nota Para conferir qualquer conta
Antes de usar uma fórmula, confira as dimensões de cada termo. Uma soma como $x_0 + v_0t + \tfrac12at^2$ só faz sentido porque os três termos são comprimentos. Se aparecer, por exemplo, $v + at^2$, há um erro de álgebra em algum lugar.
:::
