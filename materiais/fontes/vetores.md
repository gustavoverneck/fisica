# Guia do professor · Vetores

**Objetivo:** Diferenciar grandezas escalares e vetoriais, somar vetores em casos simples e decompor um vetor em componentes.

**Pré-requisitos:** Teorema de Pitágoras; seno e cosseno (introduzidos na aula).

## Conteúdo de quadro · Quadro 1 · Vetores

## Grandezas escalares e vetoriais

- **Escalar:** fica definida por um **número com unidade** (massa, tempo, temperatura, energia).
- **Vetorial:** precisa de **módulo** (tamanho), **direção** e **sentido** (deslocamento, velocidade, aceleração, força).
- Representação: uma **seta**. O comprimento indica o módulo.

## Soma de vetores (ponta de um na cauda do outro)


<svg viewBox="0 0 330 90" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><path d="M20 70L120 70" stroke="#111" stroke-width="2"/><path d="M120 70L113.6 72.7L113.6 67.3z" fill="#111"/><text x="70" y="85" text-anchor="middle" font-size="11" font-weight="normal">A</text><path d="M120 70L120 20" stroke="#111" stroke-width="2"/><path d="M120 20L122.7 26.4L117.3 26.4z" fill="#111"/><text x="132" y="48" text-anchor="start" font-size="11" font-weight="normal">B</text><path d="M20 70L120 20" stroke="#111" stroke-width="2.5"/><path d="M120 20L115.5 25.3L113.0 20.4z" fill="#111"/><text x="62" y="38" text-anchor="middle" font-size="11" font-weight="bold">R</text><path d="M200 70L300 30" stroke="#111" stroke-width="2"/><path d="M300 30L295.0 34.9L293.0 29.9z" fill="#111"/><path d="M200 70L300 70" stroke="#111" stroke-width="1" stroke-dasharray="3 3"/><path d="M300 70L300 30" stroke="#111" stroke-width="1" stroke-dasharray="3 3"/><text x="250" y="85" text-anchor="middle" font-size="10" font-weight="normal">Aₓ = A cos θ</text><text x="305" y="55" text-anchor="start" font-size="10" font-weight="normal">A sen θ</text><path d="M225 70A25 25 0 0 0 223 61" stroke="#111" stroke-width="1.5" fill="none"/><text x="232" y="66" text-anchor="start" font-size="10" font-weight="normal">θ</text></svg>


- **Mesmo sentido:** $R = A + B$.
- **Sentidos opostos:** $R = A - B$, no sentido do maior.
- **Perpendiculares:** $R^2 = A^2 + B^2$ (Pitágoras).
- **Sempre:** $|A - B| \le R \le A + B$.

## Decomposição

Um vetor $A$ que faz ângulo $\theta$ com a horizontal tem componentes:

$$A_x = A\cos\theta \qquad A_y = A\,\text{sen}\,\theta$$

- Valores úteis: $\cos 30° \approx 0{,}87$; $\text{sen}\,30° = 0{,}50$; $\cos 60° = 0{,}50$; $\text{sen}\,60° \approx 0{,}87$; $\cos 45° = \text{sen}\,45° \approx 0{,}71$.

## Exemplo

Barco a 4 m/s atravessando um rio cuja correnteza é 3 m/s, perpendicular: $v = \sqrt{4^2 + 3^2} = 5$ m/s.

**Atenção:** vetores não se somam como números comuns: 3 + 4 pode dar qualquer valor de 1 a 7 · o ângulo $\theta$ deve ser medido em relação ao eixo $x$ para usar as fórmulas acima.


## Dúvidas comuns dos alunos

**“Por que 3 N + 4 N pode dar 5 N?”** Porque força é vetor: se as forças forem perpendiculares, a resultante vale 5 N (Pitágoras). Só dá 7 N se tiverem o mesmo sentido.

**“Velocidade e rapidez são a mesma coisa?”** No dia a dia, sim. Na Física, velocidade inclui direção e sentido; a "rapidez" é só o módulo.

**“Temperatura é vetor?”** Não. Não tem direção nem sentido: 30 °C é só um número com unidade.

**“Como saber se uso seno ou cosseno?”** A componente do lado do ângulo (adjacente) usa cosseno; a oposta usa seno.

**“Dois vetores iguais em módulo podem dar resultante zero?”** Sim, se tiverem a mesma direção e sentidos opostos.

## Exemplos extras

**Extra 1.** Duas forças perpendiculares de 6 N (leste) e 8 N (norte) puxam uma caixa. Qual a resultante?

*Resolução:* $R = \sqrt{6^2 + 8^2} = 10$ N, inclinada entre leste e norte.

**Extra 2.** Uma bola sai do pé a 10 m/s, 60° acima do chão. Quais as componentes da velocidade?

*Resolução:* $v_x = 10 \cdot \cos 60° = 5{,}0$ m/s; $v_y = 10 \cdot \text{sen}\,60° \approx 8{,}7$ m/s.

## Atividade experimental investigativa · A mesa de forças com elásticos

*Tempo:* 1 período em grupos de 4

**Pergunta investigativa**

Duas forças de 3 e 4 unidades somam sempre 7? Como o ângulo entre elas muda a resultante?

**Hipóteses que costumam aparecer**

- "A resultante é sempre a soma dos valores."
- "Quanto maior o ângulo, maior a resultante."
- "Com 90°, dá 5."

**Materiais**

3 elásticos iguais (de dinheiro) ou 3 dinamômetros simples, 1 argola (chaveiro), papel A3 ou cartolina, transferidor, régua, percevejos ou fita.

**Segurança**

Elásticos podem escapar: estique com cuidado e longe do rosto.

**Procedimento**

1. Calibre os elásticos: meça quanto cada um estica com 1, 2, 3 e 4 moedas (ou use dinamômetros). Use o esticamento como medida da força.
2. Prenda dois elásticos na argola e puxe com forças "3" e "4", formando 0°, 60°, 90° e 120°.
3. O terceiro elástico equilibra a argola: meça a força dele e desenhe as três forças no papel.
4. Compare a força do terceiro com a soma geométrica das duas primeiras.

| Ângulo entre F₁ e F₂ | F₁ | F₂ | F₃ medida | R calculada |
|---|---|---|---|---|
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |

**Análise dos dados**

1. Em que ângulo a resultante foi maior? E menor?
2. A 90°, o valor ficou perto de 5?
3. Desenhe as setas ponta com cauda. Elas fecham um triângulo?
4. Por que dizemos que força é uma grandeza vetorial?

**O que se espera encontrar**

A resultante diminui conforme o ângulo aumenta: perto de 7 a 0°, cerca de 5 a 90° e menor ainda a 120°. As setas desenhadas ponta com cauda fecham aproximadamente um triângulo (equilíbrio). Desvios vêm de atrito e da leitura dos elásticos.

**Retomada dos conceitos**

- **Soma vetorial** e regra do polígono.
- Pitágoras para vetores perpendiculares.
- **Equilíbrio:** resultante nula.

**Sem laboratório**

Use a simulação de soma de vetores da aula: fixe os módulos em 3 e 4, gire um deles de 0° a 180° e anote a resultante a cada 30°.

## Sem projetor (plano B)

Desenhe no quadro os três casos de soma (Quadro) e faça o problema do barco atravessando o rio com setas.

## Pergunta de saída

"Duas forças de 5 N e 12 N perpendiculares. Qual a resultante?" (13 N.)

---
```
EEEFM Jesus Cristo Rei
Disciplina: Física  Turma: ________  Data: ___/___/____
Professor(a): Gustavo  Aluno(a): ________________________
```

# Lista de exercícios · Vetores

Habilidades: EM13CNT204FISa/ES · EM13CNT301FISa/ES · EM13CNT205FISb/ES (1ª série · Integral); EM13CNT301FISa/ES (1ª série · Técnico)

**1.** Qual destas grandezas é vetorial?

A) Massa  
B) Tempo  
C) Temperatura  
D) Velocidade  
E) Energia  

**2.** Um vetor fica totalmente descrito quando se informam:

A) só o módulo.  
B) módulo e unidade.  
C) módulo, direção e sentido.  
D) direção e sentido.  
E) só o sinal.  

**3.** Duas forças de 8 N e 5 N, de mesma direção e mesmo sentido, atuam num objeto. A resultante vale:

A) 3 N  
B) 5 N  
C) 8 N  
D) 13 N  
E) 40 N  

**4.** Duas pessoas puxam uma caixa em sentidos opostos, com 30 N e 18 N. A resultante tem módulo:

A) 48 N, no sentido da força de 30 N.  
B) 12 N, no sentido da força de 30 N.  
C) 12 N, no sentido da força de 18 N.  
D) zero.  
E) 24 N.  

**5.** Dois vetores perpendiculares têm módulos 9 e 12. O módulo da resultante é:

A) 21  
B) 3  
C) 15  
D) 108  
E) 10,5  

**6.** Dois vetores de módulos 6 e 4 podem ter resultante de módulo:

A) entre 2 e 10, conforme o ângulo entre eles.  
B) sempre 10.  
C) sempre 2.  
D) qualquer valor acima de 10.  
E) sempre 7,2.  

**7.** Uma força de 40 N faz 60° com a horizontal ($\cos 60° = 0{,}50$). Sua componente horizontal vale:

A) 40 N  
B) 20 N  
C) 34,6 N  
D) 80 N  
E) 10 N  

**8.** Um entregador de bicicleta anda 300 m para o norte e depois 400 m para o leste.

a) Qual a distância percorrida?

b) Qual o módulo do deslocamento?

c) Por que os dois valores são diferentes?

_Espaço para a resolução._

**9.** Um avião voa para o norte a 240 km/h em relação ao ar, e o vento sopra para o leste a 70 km/h.

a) Faça o desenho dos vetores e da resultante.

b) Calcule a velocidade do avião em relação ao solo.

_Espaço para a resolução._

**10.** Uma criança puxa um carrinho com uma corda, com força de 50 N, inclinada 37° acima da horizontal ($\cos 37° = 0{,}80$; $\operatorname{sen} 37° = 0{,}60$).

a) Calcule a componente horizontal da força.

b) Calcule a componente vertical.

c) Qual delas faz o carrinho andar para frente?

_Espaço para a resolução._

---

# Gabarito e resolução · Vetores

**1.** **D.** A velocidade precisa de módulo, direção e sentido.

**2.** **C.** São as três características de um vetor.

**3.** **D.** Mesmo sentido: $8 + 5 = 13$ N.

**4.** **B.** Opostos: $30 - 18 = 12$ N, no sentido da maior.

**5.** **C.** $R = \sqrt{9^2 + 12^2} = \sqrt{225} = 15$.

**6.** **A.** O mínimo é com sentidos opostos (2) e o máximo com mesmo sentido (10).

**7.** **B.** $F_x = 40 \cdot \cos 60° = 40 \cdot 0{,}50 = 20$ N.

**8.** a) $300 + 400 = 700$ m.

b) $\sqrt{300^2 + 400^2} = 500$ m.

c) A distância soma todo o caminho; o deslocamento é o vetor do início ao fim, e os trechos são perpendiculares.

**Critérios:** a) 25%; b) 45%; c) 30%.

**9.** a) Vetor de 240 para cima, de 70 para a direita (ponta à cauda) e resultante inclinada.

b) $\sqrt{240^2 + 70^2} = \sqrt{62\,500} = 250$ km/h.

**Critérios:** a) desenho com ponta à cauda (40%); b) cálculo (60%).

**10.** a) $F_x = 50 \cdot 0{,}80 = 40$ N.

b) $F_y = 50 \cdot 0{,}60 = 30$ N.

c) A horizontal (40 N). A vertical só alivia o apoio do carrinho no chão.

**Critérios:** a) 35%; b) 35%; c) 30%.
