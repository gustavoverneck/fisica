# Guia do professor · Lançamento horizontal e oblíquo

**Objetivo:** Analisar lançamentos horizontais e oblíquos pela independência dos movimentos: MU na horizontal e queda livre na vertical.

**Pré-requisitos:** MU, queda livre e decomposição de vetores.

## Conteúdo de quadro · Quadro 1 · Lançamentos

## Princípio da independência

Sem resistência do ar, o movimento do projétil é a **soma de dois movimentos independentes**:

- **Horizontal:** MU ($v_x$ constante).
- **Vertical:** queda livre ($g = 10$ m/s², para baixo).
- O **tempo** é o mesmo para os dois.


<svg viewBox="0 0 330 110" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><path d="M10 30L60 30" stroke="#111" stroke-width="3"/><path d="M60 30L60 100" stroke="#111" stroke-width="2"/><path d="M60 30Q140 30 180 100" stroke="#111" stroke-width="2" fill="none" stroke-dasharray="5 4"/><circle cx="60" cy="30" r="4" stroke="#111" stroke-width="2" fill="none"/><circle cx="90" cy="37" r="4" stroke="#111" stroke-width="2" fill="none"/><circle cx="120" cy="58" r="4" stroke="#111" stroke-width="2" fill="none"/><circle cx="150" cy="93" r="4" stroke="#111" stroke-width="2" fill="none"/><path d="M60 22L100 22" stroke="#111" stroke-width="1.5"/><path d="M100 22L93.6 24.7L93.6 19.3z" fill="#111"/><text x="80" y="15" text-anchor="middle" font-size="9" font-weight="normal">vₓ constante</text><path d="M5 100L320 100" stroke="#111" stroke-width="1.5"/><text x="120" y="108" text-anchor="middle" font-size="9" font-weight="normal">alcance</text><path d="M200 100Q255 0 310 100" stroke="#111" stroke-width="2" fill="none" stroke-dasharray="5 4"/><path d="M200 100L225 70" stroke="#111" stroke-width="1.5"/><path d="M225 70L223.0 76.7L218.8 73.2z" fill="#111"/><text x="255" y="40" text-anchor="middle" font-size="9" font-weight="normal">no alto: só vₓ</text></svg>


## Lançamento horizontal

$$x = v_0\,t \qquad y = \frac{g\,t^2}{2}$$

- $x$: distância horizontal (m); $y$: queda (m); $v_0$: velocidade horizontal inicial (m/s).
- O tempo de queda depende **só da altura**: uma bola lançada e outra solta da mesma altura chegam juntas ao chão.

**Exemplo.** Bola sai de uma mesa de 1,25 m a 2,0 m/s: $1{,}25 = 5t^2 \Rightarrow t = 0{,}5$ s; $x = 2{,}0 \cdot 0{,}5 = 1{,}0$ m.

## Lançamento oblíquo

$$v_x = v_0 \cos\theta \ (\text{constante}) \qquad v_{y0} = v_0\,\text{sen}\,\theta$$

- Na vertical, $v_y$ perde 10 m/s a cada segundo.
- No ponto mais alto, $v_y = 0$ e sobra só $v_x$.
- Tempo de subida: $t_s = v_{y0}/g$. Altura máxima: $h = v_{y0}^2/(2g)$. Alcance (mesmo nível): $A = v_x \cdot 2t_s$.
- Saindo e chegando no mesmo nível, o **maior alcance** é a **45°**.

**Atenção:** a velocidade no ponto mais alto **não** é zero (sobra $v_x$) · não use $v_0$ inteiro na vertical: use a componente.


## Dúvidas comuns dos alunos

**“A bola chutada para frente demora mais para cair que a solta?”** Não. Da mesma altura, as duas chegam juntas: o movimento horizontal não interfere no vertical.

**“No ponto mais alto a bola para?”** Só a parte vertical da velocidade é zero; a horizontal continua. Por isso a bola segue em frente.

**“Por que 45° dá o maior alcance?”** É o equilíbrio entre ficar mais tempo no ar (ângulos altos) e andar mais rápido na horizontal (ângulos baixos). Isso vale sem ar e com saída e chegada no mesmo nível.

**“Ângulos de 30° e 60° dão o mesmo alcance?”** Sim, ângulos complementares dão o mesmo alcance (sem ar), mas o de 60° sobe mais e demora mais.

**“Na vida real a trajetória é uma parábola perfeita?”** Não exatamente: a resistência do ar encurta o alcance, principalmente em bolas leves e rápidas.

## Exemplos extras

**Extra 1.** Uma pedra é lançada horizontalmente a 15 m/s do alto de um prédio de 20 m. Quanto tempo leva e a que distância cai?

*Resolução:* $20 = 5t^2 \Rightarrow t = 2{,}0$ s; $x = 15 \cdot 2{,}0 = 30$ m. Chega com $v_y = 20$ m/s.

**Extra 2.** Uma bola é lançada a 10 m/s, 45° acima do chão. Calcule a altura máxima e o alcance ($\cos 45° = \text{sen}\,45° \approx 0{,}71$).

*Resolução:* $v_x = v_{y0} \approx 7{,}1$ m/s. $t_s \approx 0{,}71$ s; $h = 7{,}1^2/20 \approx 2{,}5$ m; $A = 7{,}1 \cdot 1{,}42 \approx 10$ m.

## Atividade experimental investigativa · Prever onde a bolinha cai

*Tempo:* 1 período em grupos de 4

**Pergunta investigativa**

Sabendo a altura da mesa e a velocidade da bolinha, dá para prever onde ela vai cair?

**Hipóteses que costumam aparecer**

- "Ela cai logo abaixo da borda."
- "Quanto mais rápida, mais tempo demora para cair."
- "Dá para acertar o alvo com a conta."

**Materiais**

Rampa (calha ou régua com canaleta) apoiada na mesa, bolinha de gude, fita crepe, trena, cronômetro, papel com papel-carbono (ou farinha numa bandeja) para marcar a queda, um copo como alvo.

**Segurança**

Atividade segura. Bandeja ou caixa para segurar a bolinha.

**Procedimento**

1. Solte a bolinha sempre do mesmo ponto da rampa; ela rola na mesa e sai pela borda.
2. Meça a velocidade na mesa: tempo para percorrer os últimos 50 cm antes da borda.
3. Meça a altura da mesa e calcule o tempo de queda e o alcance $x = v_0 t$.
4. Coloque o copo no ponto previsto e solte a bolinha. Marque onde caiu (média de 3).
5. Repita soltando de outro ponto da rampa.

| Soltura | v₀ (m/s) | h (m) | t queda (s) | x previsto (m) | x medido (m) |
|---|---|---|---|---|---|
|   |   |   |   |   |   |
|   |   |   |   |   |   |
|   |   |   |   |   |   |
|   |   |   |   |   |   |

**Análise dos dados**

1. Qual o erro entre previsto e medido?
2. Dobrando v₀, o alcance dobrou? E o tempo de queda mudou?
3. Quais as fontes de erro (cronometragem, rolamento, ar)?
4. Desenhe a trajetória com as posições a cada 0,1 s.

**O que se espera encontrar**

Para mesas de 0,75 m, o tempo de queda é cerca de 0,39 s, independentemente da velocidade; o alcance é proporcional a v₀. O erro costuma ficar entre 5 e 15%, principalmente pela cronometragem.

**Retomada dos conceitos**

- **Independência** dos movimentos.
- Tempo de queda depende **só da altura**.
- Previsão e teste com margem de erro.

**Sem laboratório**

Use a simulação de lançamentos da aula: dispare com ângulos de 15° a 75° (de 15 em 15) e anote o alcance; confira os pares de mesmo alcance e o máximo a 45°.

## Sem projetor (plano B)

Faça a demonstração de soltar uma moeda e empurrar outra da borda da mesa ao mesmo tempo (o som das duas caindo junto). Desenhe as trajetórias (Quadro).

## Pergunta de saída

"Uma bola é solta e outra é lançada horizontalmente da mesma altura, ao mesmo tempo. Qual chega primeiro?" (Chegam juntas.)

---
```
EEEFM Jesus Cristo Rei
Disciplina: Física  Turma: ________  Data: ___/___/____
Professor(a): Gustavo  Aluno(a): ________________________
```

# Lista de exercícios · Lançamento horizontal e oblíquo

Habilidades: EM13CNT204FISa/ES · EM13CNT301FISa/ES · EM13CNT205FISb/ES (1ª série · Integral); EM13CNT301FISa/ES (1ª série · Técnico)

**1.** Sem resistência do ar, a componente horizontal do movimento de um projétil é:

A) uma queda livre.  
B) um MU.  
C) um MUV acelerado.  
D) um repouso.  
E) um movimento circular.  

**2.** Uma bola é solta e outra é lançada horizontalmente, da mesma altura e no mesmo instante. Sem ar:

A) a solta chega antes.  
B) a lançada chega antes.  
C) chegam juntas.  
D) a mais pesada chega antes.  
E) depende da velocidade da lançada.  

**3.** No lançamento horizontal, o tempo de queda depende:

A) só da velocidade horizontal.  
B) só da altura.  
C) da massa.  
D) da altura e da velocidade horizontal.  
E) do formato da trajetória.  

**4.** No ponto mais alto de um lançamento oblíquo, a velocidade da bola é:

A) zero.  
B) só vertical.  
C) só horizontal.  
D) máxima.  
E) igual à inicial.  

**5.** Uma pedra rola para fora de um muro de 5 m de altura ($g = 10$ m/s²). Ela leva para cair:

A) 0,5 s  
B) 1,0 s  
C) 2,0 s  
D) 5,0 s  
E) 10 s  

**6.** Se a pedra da questão anterior sai a 3 m/s na horizontal, ela toca o chão a que distância do muro?

A) 1,5 m  
B) 3,0 m  
C) 5,0 m  
D) 15 m  
E) 0,3 m  

**7.** Saindo e chegando no mesmo nível, sem ar, o ângulo que dá o maior alcance é:

A) 15°  
B) 30°  
C) 45°  
D) 60°  
E) 90°  

**8.** Um avião voa a 100 m/s, na horizontal, a 500 m de altura, e solta uma caixa de mantimentos ($g = 10$ m/s²; despreze o ar).

a) Quanto tempo a caixa leva para chegar ao chão?

b) Quantos metros antes do alvo a caixa deve ser solta?

c) Onde está o avião quando a caixa toca o chão?

_Espaço para a resolução._

**9.** Um jogador chuta uma bola a 20 m/s, a 30° da horizontal ($\cos 30° \approx 0{,}87$; $\operatorname{sen} 30° = 0{,}50$; $g = 10$ m/s²).

a) Calcule $v_x$ e $v_y$ iniciais.

b) Calcule o tempo de subida e a altura máxima.

c) Calcule o alcance.

_Espaço para a resolução._

**10.** Explique, usando a independência dos movimentos, por que uma bola lançada para cima por uma pessoa dentro de um ônibus em movimento reto e constante cai de volta na mão dela.

_Espaço para a resolução._

---

# Gabarito e resolução · Lançamento horizontal e oblíquo

**1.** **B.** Nada age na horizontal: a velocidade horizontal é constante.

**2.** **C.** Na vertical, as duas fazem a mesma queda livre.

**3.** **B.** $h = g t^2 / 2$: só a altura (e $g$).

**4.** **C.** A componente vertical zera; a horizontal continua.

**5.** **B.** $5 = 10 t^2 / 2 \Rightarrow t^2 = 1 \Rightarrow t = 1{,}0$ s.

**6.** **B.** $x = 3 \cdot 1{,}0 = 3{,}0$ m.

**7.** **C.** O alcance é máximo a 45°.

**8.** a) $500 = 5 t^2 \Rightarrow t = 10$ s.

b) $x = 100 \cdot 10 = 1\,000$ m antes do alvo.

c) Bem em cima da caixa: os dois têm a mesma velocidade horizontal.

**Critérios:** a) 35%; b) 35%; c) 30%.

**9.** a) $v_x \approx 17{,}3$ m/s; $v_y = 10$ m/s.

b) Subida: $10 / 10 = 1{,}0$ s. Altura: $10 \cdot 1^2 / 2 = 5{,}0$ m.

c) Voo de 2,0 s: $17{,}3 \cdot 2{,}0 \approx 35$ m.

**Critérios:** a) 30%; b) 35%; c) 35%.

**10.** A bola sai da mão já com a mesma velocidade horizontal do ônibus e da pessoa. Na horizontal ela faz MU com essa velocidade, acompanhando a mão; na vertical, sobe e desce. Por isso volta à mão.

**Critérios:** velocidade horizontal compartilhada (50%); separação horizontal/vertical (50%).
