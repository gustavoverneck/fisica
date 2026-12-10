---
id: pendulo-simples
---

O período de um pêndulo pequeno depende só do comprimento do fio e da gravidade. Para chegar a isso, montamos a equação de movimento, vemos que ela **não tem solução simples** e usamos uma aproximação controlada: ângulos pequenos.

## Hipóteses

- Uma massa $m$ pontual presa a um fio de comprimento $L$, inextensível e de massa desprezível.
- Sem atrito no ponto de suspensão e sem resistência do ar.
- Movimento num plano vertical; o ângulo com a vertical é $\theta(t)$, positivo para um lado.
- Gravidade uniforme $g$.

## Derivação

:::passo Escolher a coordenada certa
A massa anda sobre um arco de circunferência de raio $L$. A distância percorrida sobre o arco, medida a partir do ponto mais baixo, é

$$s = L\,\theta$$ {#arco}

com $\theta$ em radianos. Como $L$ é constante, a velocidade e a aceleração ao longo do arco são

$$v = L\,\dot\theta \qquad a_t = L\,\ddot\theta$$ {#acel-t}

Por quê: a definição de radiano é justamente comprimento de arco dividido pelo raio. O ponto em cima ($\dot\theta$) indica derivada no tempo; derivar @arco duas vezes dá @acel-t.
:::

:::passo Decompor as forças
Atuam o peso $mg$, vertical, e a tração $T$, ao longo do fio. A tração é perpendicular ao arco e não empurra a massa ao longo dele. O peso tem uma componente ao longo do arco, que aponta sempre de volta para o ponto mais baixo:

$$F_t = -\,m g\,\text{sen}\,\theta$$ {#forca-t}

Por quê: o ângulo entre o peso e a direção do fio é $\theta$, então a componente perpendicular ao fio (tangente ao arco) vale $mg\,\text{sen}\,\theta$. O sinal negativo diz que ela é **restauradora**: se $\theta > 0$, a força puxa para $\theta$ menor.
:::

:::figura pendulo-forcas As forças no pêndulo
O peso $m\vec g$ (preto) se divide em duas componentes, que fecham um retângulo com ele (linhas pontilhadas):

- **ao longo do fio** (azul tracejada): $mg\cos\theta$, equilibrada pela tração $\vec T$ (rosa) quando a massa está parada;
- **ao longo do arco** (verde): $mg\,\text{sen}\,\theta$, que muda a velocidade sobre o arco.

A faixa amarela é o arco $s = L\theta$ de @arco. Leve o pêndulo para o outro lado: a seta verde troca de sentido e continua apontando para o ponto mais baixo. É o sinal negativo de @forca-t.
:::

:::passo Aplicar a segunda lei de Newton ao longo do arco
$F_t = m\,a_t$ com @forca-t e @acel-t:

$$m L\,\ddot\theta = -\,m g\,\text{sen}\,\theta$$

Dividindo os dois lados por $mL$:

$$\ddot\theta + \frac{g}{L}\,\text{sen}\,\theta = 0$$ {#pendulo-exata}

A massa se cancelou: o movimento não depende de $m$.

Por quê: a mesma massa aparece como inércia (lado esquerdo) e como fonte do peso (lado direito). Essa igualdade entre massa inercial e gravitacional é a mesma razão pela qual todos os corpos caem com a mesma aceleração.
:::

:::passo Aproximar para ângulos pequenos
@pendulo-exata não é linear por causa do $\text{sen}\,\theta$, e sua solução não se escreve com funções elementares. Expandimos o seno em série de Taylor em torno de $\theta = 0$:

$$\text{sen}\,\theta = \theta - \frac{\theta^3}{6} + \dots$$

Para $\theta$ pequeno (em radianos), o termo cúbico é desprezível frente a $\theta$, e ficamos com

$$\ddot\theta + \frac{g}{L}\,\theta = 0$$ {#pendulo-linear}

Por quê: o erro relativo de trocar $\text{sen}\,\theta$ por $\theta$ é cerca de $\theta^2/6$. A $10°$ ($0{,}175$ rad), $\text{sen}\,\theta/\theta \approx 0{,}995$: erro de meio por cento na força.
:::

:::figura seno-angulo Quando sen θ ≈ θ vale
As curvas de $\theta$ (azul, em radianos) e de $\text{sen}\,\theta$ (vermelha) quase se encostam perto de zero e se afastam para ângulos maiores; a faixa amarela é o erro da aproximação até a amplitude escolhida. A leitura mostra também quanto o período real (calculado sem aproximação) é maior que $2\pi\sqrt{L/g}$.
:::

:::passo Reconhecer o oscilador harmônico
@pendulo-linear tem a forma $\ddot x + \omega^2 x = 0$, a equação do oscilador harmônico, cuja solução é

$$\theta(t) = \theta_0\cos(\omega t + \varphi) \qquad \omega = \sqrt{\frac{g}{L}}$$ {#solucao}

Por quê: substituindo, $\ddot\theta = -\omega^2\theta_0\cos(\omega t + \varphi) = -\omega^2\theta$, e a equação é satisfeita se $\omega^2 = g/L$. As constantes $\theta_0$ (amplitude) e $\varphi$ (fase) vêm das condições iniciais.
:::

:::passo Calcular o período
O cosseno se repete quando o argumento aumenta $2\pi$, ou seja, depois de um tempo $T$ tal que $\omega T = 2\pi$:

$$T = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{L}{g}}$$ {#periodo}

Por quê: é a definição de período de uma função periódica. Note que $T$ não depende da amplitude $\theta_0$ (isocronismo), **dentro** da aproximação de ângulos pequenos.
:::

:::confere Conferências
- **Unidades:** $\sqrt{L/g} = \sqrt{\text{m}/(\text{m/s}^2)} = \sqrt{\text{s}^2} = \text{s}$.
- **Tendências:** fio mais comprido, período maior; gravidade maior (outro planeta), período menor. Na Lua ($g \approx 1{,}6$ m/s²), o mesmo pêndulo fica cerca de $2{,}5$ vezes mais lento.
- **Número:** $L = 1{,}00$ m e $g = 9{,}81$ m/s² dão $T \approx 2{,}01$ s.
- **Validade da aproximação:** resolvendo @pendulo-exata sem aproximar (com integrais elípticas), o período real é maior que @periodo em cerca de $0{,}05\%$ a $5°$, $0{,}19\%$ a $10°$, $0{,}77\%$ a $20°$ e $18\%$ a $90°$. Para amplitudes moderadas, $T \approx 2\pi\sqrt{L/g}\left(1 + \theta_0^2/16\right)$.
:::

:::nota Análise dimensional chega perto
Sem resolver nada: se $T$ só pode depender de $L$, $g$ e $m$, a única combinação com unidade de tempo é $\sqrt{L/g}$, e $m$ não pode aparecer. A análise dimensional dá $T = C\sqrt{L/g}$; a derivação acima mostra que $C = 2\pi$.
:::
