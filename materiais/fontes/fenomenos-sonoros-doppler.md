# Guia do professor · Fenômenos sonoros e efeito Doppler

**Objetivo:** Explicar reflexão (eco), absorção, difração, interferência e ressonância do som e calcular a frequência percebida no efeito Doppler (fonte móvel).

**Pré-requisitos:** Ondas sonoras e $v = \lambda f$.

## Conteúdo de quadro · Quadro 1 · Fenômenos sonoros

## O som e os obstáculos

- **Reflexão:** o som volta ao bater numa superfície.
  - **Eco:** reflexão que chega separada do som original (obstáculo longe, a mais de cerca de 17 m).
  - **Reverberação:** muitas reflexões que se misturam (igreja, quadra vazia).
- **Absorção:** parte da energia fica no material (cortinas, espuma, estofados).
- **Difração:** o som contorna obstáculos e se espalha em aberturas (você ouve quem está atrás da porta).
- **Refração:** o som muda de velocidade e direção ao passar de uma região para outra.
- **Interferência:** sons se somam. **Batimentos:** duas frequências próximas fazem o volume oscilar: $f_b = |f_1 - f_2|$.
- **Ressonância:** um objeto vibra muito quando recebe som na sua **frequência natural** (taça que quebra, caixa do violão).

**Eco e distância** (emissor e receptor juntos):

$$d = \frac{v\,\Delta t}{2}$$

- $\Delta t$: tempo de ida e volta; dividir por 2 porque o som vai e volta. Usado no sonar e no ultrassom.


## Conteúdo de quadro · Quadro 2 · Efeito Doppler

## Efeito Doppler

Quando a fonte se move, as frentes de onda ficam **mais juntas na frente** e **mais espaçadas atrás**.


<svg viewBox="0 0 330 90" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><circle cx="130" cy="45" r="12" stroke="#111" stroke-width="2" fill="none"/><circle cx="136" cy="45" r="24" stroke="#111" stroke-width="2" fill="none"/><circle cx="142" cy="45" r="36" stroke="#111" stroke-width="2" fill="none"/><circle cx="148" cy="45" r="48" stroke="#111" stroke-width="2" fill="none"/><circle cx="154" cy="45" r="60" stroke="#111" stroke-width="2" fill="none"/><circle cx="160" cy="45" r="4" stroke="#111" stroke-width="2" fill="#111"/><path d="M160 45L185 45" stroke="#111" stroke-width="2"/><path d="M185 45L178.6 47.7L178.6 42.3z" fill="#111"/><text x="60" y="86" text-anchor="middle" font-size="10" font-weight="normal">atrás: frentes espaçadas (grave)</text><text x="270" y="86" text-anchor="middle" font-size="10" font-weight="normal">na frente: juntas (agudo)</text></svg>


- **Aproximando:** o observador recebe frequência **maior** (mais agudo).
- **Afastando:** frequência **menor** (mais grave).
- A fonte **não muda de nota**: muda o intervalo de chegada das frentes.

Fonte móvel, observador parado, ar parado:

$$\text{aproximação: } f_o = f\,\frac{v}{v - v_f} \qquad \text{afastamento: } f_o = f\,\frac{v}{v + v_f}$$

- $f$: frequência emitida; $f_o$: percebida (Hz); $v$: velocidade do som (m/s); $v_f$: velocidade da fonte (m/s)

**Exemplo.** Sirene de 450 Hz se aproxima a 34 m/s ($v = 340$ m/s): $f_o = 450 \cdot \dfrac{340}{306} = 500$ Hz.

**Usos:** radar de velocidade, exames de fluxo de sangue, astronomia (galáxias se afastando).

**Atenção:** confira o resultado: aproximando, $f_o > f$ · no eco, divida o tempo por 2.


## Dúvidas comuns dos alunos

**“A sirene muda de som de verdade quando passa?”** Não. Ela emite sempre a mesma frequência. O que muda é a frequência que chega ao seu ouvido, por causa do movimento.

**“Por que dividir por 2 no eco?”** O tempo medido é de ida e volta. A distância até o obstáculo é só a ida.

**“Por que ouço a música da festa vizinha, mas só os graves?”** Os sons graves (λ grande) contornam melhor os obstáculos (difração) e são menos absorvidos pelas paredes.

**“Por que o banheiro faz minha voz soar melhor?”** Paredes lisas refletem muito (reverberação) e reforçam algumas frequências (ressonância do ambiente).

**“O Doppler só acontece com som?”** Não. Acontece com qualquer onda: radar da polícia (ondas de rádio) e luz de galáxias, que fica mais avermelhada quando elas se afastam.

## Exemplos extras

**Extra 1.** Você grita diante de um paredão e ouve o eco 0,50 s depois. A que distância está o paredão? ($v = 340$ m/s)

*Resolução:* $d = \dfrac{340 \cdot 0{,}50}{2} = 85$ m.

**Extra 2.** A mesma sirene de 450 Hz se afasta a 34 m/s. Que frequência o observador percebe?

*Resolução:* $f_o = 450 \cdot \dfrac{340}{340 + 34} = 450 \cdot \dfrac{340}{374} \approx 409$ Hz, mais grave que 450 Hz.

## Atividade experimental investigativa · Medindo a velocidade do som com palmas

*Tempo:* 1 período, com a turma no pátio ou quadra (precisa de um muro grande)

**Pergunta investigativa**

É possível medir a velocidade do som só com um muro, uma trena e um cronômetro?

**Hipóteses que costumam aparecer**

- "O som é instantâneo, não dá para medir."
- "Vamos achar algo perto de 340 m/s."
- "O vento muda muito o resultado."

**Materiais**

Muro grande e plano (muro da escola, prédio), trena ou passos medidos, cronômetro do celular, caderno.

**Segurança**

Faça em área livre da escola, longe da rua. Combine sinais para não atrapalhar outras turmas.

**Procedimento**

1. Fique a cerca de 50 m do muro e meça a distância $d$ (passos de 1 m ou trena).
2. Um aluno bate palmas num ritmo que faça cada palma coincidir com o eco da anterior.
3. Outro cronometra 20 palmas nesse ritmo.
4. O intervalo entre palmas ($T$ = tempo total ÷ 20) é o tempo de ida e volta: $v = 2d/T$.
5. Repita 3 vezes com alunos diferentes.

| Tentativa | Distância d (m) | Tempo de 20 palmas (s) | T (s) | v = 2d/T (m/s) |
|---|---|---|---|---|
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |

**Análise dos dados**

1. Calcule a média das velocidades. Ficou perto do valor de referência (cerca de 340 m/s)?
2. Por que cronometrar 20 palmas, e não só uma?
3. Quais são as maiores fontes de erro (ritmo, distância, reação)?
4. O que mudaria num dia muito quente?

**O que se espera encontrar**

Valores entre cerca de 300 e 380 m/s, com média próxima de 340 m/s. Cronometrar várias palmas reduz o erro de reação. Erros: acertar o ritmo exato, medir a distância, eco de outras paredes. Em dias mais quentes o som é um pouco mais rápido.

**Retomada dos conceitos**

- **Reflexão** e **eco**: $d = v\,\Delta t/2$.
- O som tem **velocidade finita**, que depende do meio.
- **Medida** com média e discussão de erros.

**Sem laboratório**

Use a simulação de Doppler: com a fonte parada, aproximando e afastando, registre a frequência percebida para 3 velocidades e compare com a fórmula. Depois resolva o eco com o tempo do trovão (3 s por km).

## Sem projetor (plano B)

Desenhe as frentes de onda da fonte em movimento (Quadro 2) e imite uma sirene passando. Para eco, use a regra do trovão.

## Pergunta de saída

"Uma ambulância passa por você. O som fica mais agudo antes ou depois de passar?" (Antes, enquanto se aproxima.)

---
```
EEEFM Jesus Cristo Rei
Disciplina: Física  Turma: ________  Data: ___/___/____
Professor(a): Gustavo  Aluno(a): ________________________
```

# Lista de exercícios · Fenômenos sonoros e efeito Doppler

Habilidades: EM13CNT104FIS/ES (3ª série Integral, 1º trimestre; 2ª série Técnico, 3º trimestre)

**1.** Uma pessoa emite um som diante de uma parede distante e ouve um retorno separado. O fenômeno principal é:

A) refração.  
B) reflexão.  
C) ressonância obrigatória.  
D) efeito Doppler.  
E) mudança da frequência da fonte.  

**2.** Um emissor e um receptor estão juntos diante de uma superfície. Adote c = 340 m/s. Um pulso retorna 0,20 s após a emissão. Qual é a distância até a superfície?

A) 17 m  
B) 68 m  
C) 170 m  
D) 34 m  
E) 340 m  

**3.** Uma conversa é percebida mesmo quando a fonte está atrás de uma abertura na parede. O espalhamento das ondas ao passar pela abertura é chamado de:

A) difração.  
B) polarização obrigatória do som no ar.  
C) efeito Doppler.  
D) ressonância.  
E) mudança de frequência na fonte.  

**4.** Numa sala, muitas reflexões próximas no tempo prolongam os sons e prejudicam a clareza da fala. Qual descrição é adequada?

A) É Doppler causado pelas paredes paradas.  
B) É sempre um único eco separado.  
C) É reverberação; materiais absorventes podem reduzir as reflexões.  
D) É aumento obrigatório da frequência emitida.  
E) É propagação de som no vácuo.  

**5.** Duas fontes emitem 440 Hz e 444 Hz, produzindo batimentos. Qual é a frequência dos batimentos?

A) 884 Hz  
B) 442 Hz  
C) 440 Hz  
D) 444 Hz  
E) 4 Hz  

**6.** Uma fonte de frequência constante se aproxima, em linha reta, de um observador parado. O ar está parado e a fonte é subsônica. Qual descrição do Doppler é correta?

A) A fonte necessariamente aumenta a frequência emitida.  
B) O observador recebe mais frentes por segundo; a frequência recebida é maior.  
C) O som passa a se propagar no ar a c mais a velocidade da fonte.  
D) O observador recebe frequência zero.  
E) Toda mudança de intensidade comprova Doppler.  

**7.** Uma fonte emite 450 Hz e se aproxima a 34 m/s de um observador parado. Adote c = 340 m/s e movimento colinear. A frequência recebida é:

A) 409,1 Hz  
B) 450 Hz  
C) 484 Hz  
D) 500 Hz  
E) 306 Hz  

**8.** Em um ensaio de eco, emissor e receptor estão juntos. O retorno demora 0,50 s e c = 340 m/s.

a) Determine o percurso total do pulso e a distância até a superfície.

b) Por que não se deve atribuir toda a distância percorrida à separação entre o receptor e a superfície?

c) Diferencie eco e reverberação.

_Espaço para a resolução._

**9.** Uma onda de 500 Hz atravessa uma interface parada entre regiões onde sua velocidade vale 340 m/s e 300 m/s.

a) A frequência muda nessa interface? Explique.

b) Calcule o comprimento de onda em cada região.

c) Diferencie refração e difração.

_Espaço para a resolução._

**10.** Um observador parado recebe 500 Hz de uma fonte que emite 450 Hz. O ar está parado, c = 340 m/s, e o movimento é colinear e subsônico.

a) A fonte se aproxima ou se afasta? Justifique.

b) Usando a relação de Doppler, determine o módulo da velocidade da fonte.

c) Na mesma velocidade, qual frequência seria recebida no afastamento?

_Espaço para a resolução._

---

# Gabarito e resolução · Fenômenos sonoros e efeito Doppler

**1.** **B.** O som refletido retorna ao ouvinte. A percepção de eco separado depende do atraso e das condições de escuta.

**2.** **D.** O percurso é de ida e volta: $d=c\Delta t/2=(340\ \text{m/s})(0{,}20\ \text{s})/2=34\ \text{m}$.

**3.** **A.** Difração é o espalhamento de ondas por aberturas ou ao contornar obstáculos. A intensidade e a geometria do que se ouve dependem das condições do ambiente.

**4.** **C.** A reverberação envolve a persistência de sons por múltiplas reflexões. Absorção reduz parte da energia refletida; isso não equivale automaticamente a isolar a sala de ambientes vizinhos.

**5.** **E.** $f_b=|f_1-f_2|=|440-444|\ \text{Hz}=4\ \text{Hz}$. É a frequência da alternância de amplitude, não a substituição das duas frequências emitidas por uma única nota de 4 Hz.

**6.** **B.** O movimento da fonte reduz a separação das frentes à frente dela. No ar parado, cada frente continua se propagando a c; muda a frequência recebida, mesmo com emissão constante.

**7.** **D.** $f_o=f\dfrac{c}{c-v_f}=450\ \text{Hz}\,\dfrac{340\ \text{m/s}}{306\ \text{m/s}}=500\ \text{Hz}$. Aproximação exige frequência recebida maior que a emitida.

**8.** a) Percurso total: $c\Delta t=(340\ \text{m/s})(0{,}50\ \text{s})=170\ \text{m}$; distância até a superfície: $170/2\ \text{m}=85\ \text{m}$. b) O tempo inclui ida e volta. c) Eco é um retorno percebido separadamente; reverberação é a persistência por reflexões próximas no tempo, sem separação nítida. **Critérios:** percurso (20%); distância (25%); ida e volta (20%); distinção dos fenômenos (35%).

**9.** a) A frequência se mantém em 500 Hz: a interface é parada e as oscilações são transmitidas com a frequência da fonte. b) $\lambda_1=340/500\ \text{m}=0{,}68\ \text{m}$; $\lambda_2=300/500\ \text{m}=0{,}60\ \text{m}$. c) Refração envolve mudança da propagação em regiões com velocidades distintas e pode mudar a direção; difração é o espalhamento em aberturas ou obstáculos. **Critérios:** frequência e justificativa (30%); cada comprimento (20% cada); distinção (30%).

**10.** a) Aproxima-se: $f_o>f$. b) $500=450\cdot340/(340-v_f)$, usando frequências em Hz e velocidades em m/s. Portanto, $340\ \text{m/s}-v_f=306\ \text{m/s}$ e $v_f=34\ \text{m/s}$. c) $f_o=450\ \text{Hz}\cdot340/(340+34)\approx409{,}1\ \text{Hz}$. A fonte mantém 450 Hz. **Critérios:** aproximação e justificativa (20%); equação (25%); velocidade com unidade (25%); afastamento com sinal correto e resultado (30%).
