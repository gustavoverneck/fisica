# Guia do professor · Aceleração e MUV

**Objetivo:** Calcular aceleração média, interpretar os sinais de v e a e usar as equações do MUV, inclusive a de Torricelli.

**Pré-requisitos:** Movimento uniforme; potências e raiz quadrada.

## Conteúdo de quadro · Quadro 1 · Aceleração e MUV

## Aceleração

$$a_m = \frac{\Delta v}{\Delta t}$$

- Quanto a velocidade muda **por segundo**. Unidade: m/s² (metros por segundo, a cada segundo).
- $a = 2$ m/s²: a velocidade muda 2 m/s a cada segundo.

## Movimento uniformemente variado (MUV)

A aceleração é **constante**. A velocidade muda igualmente em tempos iguais, mas os **deslocamentos não são iguais**.


<svg viewBox="0 0 330 60" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><path d="M10 35L320 35" stroke="#111" stroke-width="1.5"/><circle cx="20" cy="35" r="5" stroke="#111" stroke-width="2" fill="none"/><text x="20" y="55" text-anchor="middle" font-size="9" font-weight="normal">0 s</text><circle cx="38" cy="35" r="5" stroke="#111" stroke-width="2" fill="none"/><text x="38" y="55" text-anchor="middle" font-size="9" font-weight="normal">1 s</text><circle cx="92" cy="35" r="5" stroke="#111" stroke-width="2" fill="none"/><text x="92" y="55" text-anchor="middle" font-size="9" font-weight="normal">2 s</text><circle cx="182" cy="35" r="5" stroke="#111" stroke-width="2" fill="none"/><text x="182" y="55" text-anchor="middle" font-size="9" font-weight="normal">3 s</text><circle cx="308" cy="35" r="5" stroke="#111" stroke-width="2" fill="none"/><text x="308" y="55" text-anchor="middle" font-size="9" font-weight="normal">4 s</text><text x="170" y="15" text-anchor="middle" font-size="10" font-weight="normal">distâncias crescem em tempos iguais</text></svg>


## Sinais (trajetória orientada)

- $v$ e $a$ com o **mesmo sinal**: o módulo da velocidade **aumenta** (acelerado).
- Sinais **opostos**: o módulo **diminui** (retardado, freando).
- Velocidade alta não significa aceleração alta: no MU, $a = 0$.

## Equações do MUV

$$v = v_0 + a\,t \qquad s = s_0 + v_0\,t + \frac{a\,t^2}{2} \qquad v^2 = v_0^2 + 2\,a\,\Delta s$$

- A terceira (Torricelli) serve quando o problema **não dá o tempo**.
- $v, v_0$ em m/s; $a$ em m/s²; $s, s_0, \Delta s$ em m; $t$ em s.

## Exemplo

Parte do repouso em $s_0 = 10$ m, com $a = 2$ m/s², durante 4 s:

- $v = 0 + 2 \cdot 4 = 8$ m/s
- $\Delta s = \dfrac{2 \cdot 4^2}{2} = 16$ m, então $s = 26$ m

**Atenção:** freando, $a$ tem sinal oposto a $v$ · $t^2$: eleve o tempo ao quadrado antes de multiplicar.


## Dúvidas comuns dos alunos

**“Aceleração negativa é sempre frear?”** Não. Só freia se v e a tiverem sinais opostos. Com v negativa e a negativa, o corpo acelera no sentido negativo.

**“Se a velocidade é zero, a aceleração também é?”** Não. No instante em que uma bola lançada para cima para no alto, v = 0 mas a aceleração continua sendo g.

**“Por que m/s²?”** Porque é variação de velocidade (m/s) por tempo (s): (m/s)/s = m/s².

**“Quando uso Torricelli?”** Quando o problema não dá nem pede o tempo: por exemplo, distância de frenagem a partir da velocidade.

**“Um carro rápido tem aceleração grande?”** Não necessariamente. Aceleração é mudar de velocidade rápido; um carro a 100 km/h constantes tem aceleração zero.

## Exemplos extras

**Extra 1.** Um carro a 72 km/h freia com $a = -5$ m/s². Quanto tempo leva para parar e que distância percorre?

*Resolução:* $v_0 = 20$ m/s. $t = 20/5 = 4$ s. Torricelli: $0 = 20^2 - 2 \cdot 5 \cdot \Delta s \Rightarrow \Delta s = 40$ m.

**Extra 2.** Uma moto vai de 0 a 30 m/s em 6 s. Qual a aceleração e o deslocamento?

*Resolução:* $a = 30/6 = 5$ m/s²; $\Delta s = 5 \cdot 6^2/2 = 90$ m.

## Atividade experimental investigativa · A rampa de Galileu

*Tempo:* 1 período em grupos de 4

**Pergunta investigativa**

Uma bolinha descendo uma rampa percorre distâncias iguais em tempos iguais? Como a distância cresce com o tempo?

**Hipóteses que costumam aparecer**

- "A bolinha desce com velocidade constante."
- "A distância dobra quando o tempo dobra."
- "A distância cresce mais rápido que o tempo."

**Materiais**

Calha (meia cana de PVC, régua de 1 m com canaleta ou trilho de cortina), bolinha de gude, livros para inclinar pouco, fita crepe, cronômetro, metrônomo de celular (opcional).

**Segurança**

Atividade segura. Uma caixa no fim da rampa para segurar a bolinha.

**Procedimento**

1. Monte a rampa bem pouco inclinada (1 ou 2 livros).
2. Solte a bolinha do repouso e meça o tempo para percorrer 25, 50, 75 e 100 cm (3 medidas para cada, use a média).
3. Opcional: com o metrônomo a 1 batida por segundo, marque com fita onde a bolinha está em cada batida.
4. Calcule $t^2$ para cada distância.

| d (cm) | t₁ (s) | t₂ (s) | t₃ (s) | t médio (s) | t² (s²) |
|---|---|---|---|---|---|
|   |   |   |   |   |   |
|   |   |   |   |   |   |
|   |   |   |   |   |   |
|   |   |   |   |   |   |

**Análise dos dados**

1. Faça o gráfico d × t. É uma reta?
2. Faça o gráfico d × t². O que mudou?
3. Use $d = a t^2/2$ para estimar a aceleração da bolinha.
4. Se o tempo dobra, a distância fica quantas vezes maior?

**O que se espera encontrar**

O gráfico d × t é uma curva; d × t² fica quase reto: a distância é proporcional a t² (MUV). Dobrando o tempo, a distância fica 4 vezes maior. A aceleração é pequena (algumas dezenas de cm/s²) por causa da pouca inclinação.

**Retomada dos conceitos**

- **MUV:** $s = s_0 + v_0 t + at^2/2$.
- Linearização (gráfico com $t^2$).
- Galileu e o estudo da queda com planos inclinados.

**Sem laboratório**

Use a simulação de MUV da aula: registre a posição a cada segundo, faça os gráficos s × t e s × t² e calcule a aceleração.

## Sem projetor (plano B)

Desenhe as marcas da bolinha em tempos iguais (Quadro) e resolva o carro freando com a turma.

## Pergunta de saída

"Um carro vai de 10 m/s para 30 m/s em 5 s. Qual a aceleração?" (4 m/s².)

---
```
EEEFM Jesus Cristo Rei
Disciplina: Física  Turma: ________  Data: ___/___/____
Professor(a): Gustavo  Aluno(a): ________________________
```

# Lista de exercícios · Aceleração e MUV

Habilidades: EM13CNT301FISa/ES (Integral e Técnico, 1º trimestre); EM13CNT204FISa/ES (Integral, 1º trimestre)

**1.** Um ônibus mantém 60 km/h em um trecho reto. Nesse intervalo, sua aceleração é:

A) 60 m/s²  
B) 60 km/h²  
C) zero  
D) positiva porque ele anda  
E) negativa porque há atrito  

**2.** Um carrinho em linha reta passa de +2 m/s para +8 m/s em 3 s. Qual sua aceleração média?

A) +2 m/s²  
B) +6 m/s²  
C) +10 m/s²  
D) −2 m/s²  
E) +24 m/s²  

**3.** Em um modelo de movimento em uma reta, a aceleração vale +3 m/s² durante todo o intervalo. Isso significa que:

A) a velocidade é sempre 3 m/s  
B) a posição aumenta 3 m a cada segundo  
C) o móvel percorre 3 m/s²  
D) a velocidade aumenta algebricamente 3 m/s a cada segundo  
E) o módulo da velocidade sempre diminui  

**4.** Um carrinho tem velocidade −4 m/s e mantém aceleração −2 m/s² por 1 s. Ao final, ele:

A) tem velocidade −2 m/s e fica mais lento  
B) tem velocidade −6 m/s e fica mais rápido  
C) tem velocidade +6 m/s e inverte o sentido  
D) mantém −4 m/s  
E) para  

**5.** Um veículo parte do repouso, em uma rua reta, com aceleração constante de +2 m/s². Qual sua velocidade em 4 s?

A) 2 m/s  
B) 4 m/s  
C) 6 m/s  
D) 16 m/s  
E) 8 m/s  

**6.** Um carrinho parte do repouso na posição 10 m e mantém +2 m/s² por 4 s. Sua posição final é:

A) 16 m  
B) 18 m  
C) 26 m  
D) 32 m  
E) 42 m  

**7.** Em um modelo de frenagem numa reta, um carrinho tem velocidade inicial +10 m/s e aceleração constante −2 m/s². Qual o deslocamento até parar pela primeira vez?

A) 25 m  
B) 5 m  
C) 10 m  
D) 50 m  
E) −25 m  

**8.** Um veículo parte do repouso na posição 5 m e mantém aceleração +2 m/s² durante 3 s.

a) Calcule a velocidade final.

b) Determine deslocamento e posição final.

c) Explique por que não podemos multiplicar a velocidade final pelo tempo para obter o deslocamento.

_Espaço para a resolução._

**9.** Um carrinho tem os seguintes registros de velocidade: 0 s → +6 m/s; 1 s → +4 m/s; 2 s → +2 m/s; 3 s → 0 m/s; 4 s → −2 m/s. Admita aceleração constante em todo o intervalo.

a) Determine a aceleração e desenhe o gráfico v × t, com unidades.

b) Quando ocorre a inversão do sentido?

c) Em quais intervalos o módulo da velocidade diminui e aumenta?

_Espaço para a resolução._

**10.** Um carrinho parte de 30 m com velocidade inicial −2 m/s e aceleração constante −1 m/s².

a) Após deslocamento de −12 m, qual é o módulo da velocidade? Use uma equação que não inclua o tempo.

b) Qual o sinal da velocidade nesse instante? Justifique.

c) Determine a posição final e explique se o módulo da velocidade aumentou ou diminuiu.

_Espaço para a resolução._

---

# Gabarito e resolução · Aceleração e MUV

**1.** **C.** A velocidade permanece constante em valor e sentido; portanto, sua variação é zero e a aceleração também é zero. Velocidade alta não implica aceleração alta.

**2.** **A.** $a_m=\dfrac{8\ \text{m/s}-2\ \text{m/s}}{3\ \text{s}}=+2\ \text{m/s}^2$. É a variação da velocidade dividida pelo intervalo de tempo.

**3.** **D.** m/s² significa (m/s) por segundo. O acréscimo algébrico é +3 m/s em 1 s. Se v for negativa, esse acréscimo reduz seu módulo até a parada; não se pode decidir a rapidez olhando apenas a aceleração.

**4.** **B.** $v=-4\ \text{m/s}+(-2\ \text{m/s}^2)(1\ \text{s})=-6\ \text{m/s}$. O módulo aumenta de 4 m/s para 6 m/s; os sinais iguais de v e a indicam aumento da rapidez.

**5.** **E.** $v=0\ \text{m/s}+(2\ \text{m/s}^2)(4\ \text{s})=8\ \text{m/s}$. O valor 16 m seria o deslocamento, não a velocidade.

**6.** **C.** $\Delta s=\dfrac{(2\ \text{m/s}^2)(4\ \text{s})^2}{2}=16\ \text{m}$. A posição é $s=10\ \text{m}+16\ \text{m}=26\ \text{m}$. Não confunda posição e deslocamento.

**7.** **A.** Torricelli: $0=(10\ \text{m/s})^2+2(-2\ \text{m/s}^2)\Delta s$. Logo, $\Delta s=25\ \text{m}$. A aceleração é negativa, mas o deslocamento até a parada é positivo.

**8.** a) $v=0\ \text{m/s}+(2\ \text{m/s}^2)(3\ \text{s})=6\ \text{m/s}$. b) $\Delta s=\dfrac{(2\ \text{m/s}^2)(3\ \text{s})^2}{2}=9\ \text{m}$; $s=5\ \text{m}+9\ \text{m}=14\ \text{m}$. c) A velocidade cresce de 0 m/s até 6 m/s; não vale 6 m/s durante todo o intervalo. A média é 3 m/s, e $\Delta s=(3\ \text{m/s})(3\ \text{s})=9\ \text{m}$. **Critérios:** velocidade (25%); deslocamento (25%); posição (20%); explicação ou média correta (30%).

**9.** a) $a=\dfrac{4\ \text{m/s}-6\ \text{m/s}}{1\ \text{s}}=-2\ \text{m/s}^2$. Gráfico: reta de (0 s; 6 m/s) a (4 s; −2 m/s), cruzando v = 0 m/s em 3 s; eixos t (s) e v (m/s). b) Em 3 s, a velocidade zera e muda de sinal; a aceleração continua −2 m/s². c) De 0 s a 3 s, o módulo diminui; de 3 s a 4 s, aumenta no sentido negativo. **Critérios:** aceleração (20%); gráfico e eixos (25%); instante e mudança de sentido (25%); interpretação dos dois intervalos (15% cada).

**10.** a) $v^2=(-2\ \text{m/s})^2+2(-1\ \text{m/s}^2)(-12\ \text{m})=28\ \text{m}^2/\text{s}^2$. O módulo é $\sqrt{28}\ \text{m/s}\approx5{,}3\ \text{m/s}$. b) $v\approx-5{,}3\ \text{m/s}$: o móvel já se deslocava no sentido negativo e a aceleração tem o mesmo sinal; não há inversão. c) $s=30\ \text{m}-12\ \text{m}=18\ \text{m}$. O módulo aumentou de 2 m/s para aproximadamente 5,3 m/s. **Critérios:** Torricelli com sinais (25%); módulo (20%); sinal e justificativa (25%); posição (15%); comparação dos módulos (15%).
