# Guia do professor · Lei de Coulomb

**Objetivo:** Calcular a força entre cargas pela Lei de Coulomb e prever como ela muda com a distância (inverso do quadrado).

**Pré-requisitos:** Carga elétrica, notação científica e prefixos (µ, n).

## Conteúdo de quadro · Quadro 1 · Lei de Coulomb

## Lei de Coulomb

Duas cargas puntiformes se atraem ou se repelem com uma força que depende das cargas e da distância.


<svg viewBox="0 0 330 80" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><circle cx="80" cy="40" r="14" stroke="#111" stroke-width="2" fill="none"/><text x="80" y="44.5" text-anchor="middle" font-size="14" font-weight="bold">+</text><circle cx="250" cy="40" r="14" stroke="#111" stroke-width="2" fill="none"/><text x="250" y="44.5" text-anchor="middle" font-size="14" font-weight="bold">+</text><path d="M64 40L24 40" stroke="#111" stroke-width="2"/><path d="M24 40L30.4 37.3L30.4 42.7z" fill="#111"/><path d="M266 40L306 40" stroke="#111" stroke-width="2"/><path d="M306 40L299.6 42.7L299.6 37.3z" fill="#111"/><text x="165" y="32" text-anchor="middle" font-size="12" font-weight="normal">repulsão</text><path d="M80 66L250 66" stroke="#111" stroke-width="2"/><text x="165" y="78" text-anchor="middle" font-size="12" font-weight="normal">d</text></svg>


$$F = k\,\frac{|q_1 \cdot q_2|}{d^2}$$

- $F$: módulo da força elétrica, em newton (N)
- $q_1, q_2$: cargas, em coulomb (C) (converta µC e nC!)
- $d$: distância entre as cargas, em metro (m)
- $k = 9{,}0 \times 10^{9}\ \text{N·m}^2/\text{C}^2$ (no vácuo e, aproximadamente, no ar)

**Sentido:** sinais iguais → repulsão; sinais opostos → atração.

**Ação e reação:** as duas cargas recebem forças **iguais em módulo e opostas**, mesmo que uma carga seja maior.

**Exemplo.** $q_1 = 2\ \mu$C e $q_2 = 3\ \mu$C a 30 cm.

1. SI: $2 \times 10^{-6}$ C, $3 \times 10^{-6}$ C, $0{,}30$ m
2. $F = 9 \times 10^9 \cdot \dfrac{2 \times 10^{-6} \cdot 3 \times 10^{-6}}{0{,}30^2} = 0{,}60$ N (repulsão)


## Conteúdo de quadro · Quadro 2 · Inverso do quadrado

## Como a força muda com a distância


<svg viewBox="0 0 330 100" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><path d="M30 80L310 80" stroke="#111" stroke-width="2"/><path d="M310 80L303.6 82.7L303.6 77.3z" fill="#111"/><path d="M30 80L30 10" stroke="#111" stroke-width="2"/><path d="M30 10L32.7 16.4L27.3 16.4z" fill="#111"/><text x="310" y="94" text-anchor="end" font-size="12" font-weight="normal">d</text><text x="26" y="18" text-anchor="end" font-size="12" font-weight="normal">F</text><path d="M45 15Q70 70 140 74T300 79" stroke="#111" stroke-width="2.5" fill="none"/><text x="60" y="30" text-anchor="start" font-size="12" font-weight="normal">F</text><text x="120" y="60" text-anchor="start" font-size="12" font-weight="normal">F/4</text><text x="200" y="72" text-anchor="start" font-size="12" font-weight="normal">F/9</text></svg>


A força é **inversamente proporcional ao quadrado** da distância:

| distância | força |
|---|---|
| $d \times 2$ | $F \div 4$ |
| $d \times 3$ | $F \div 9$ |
| $d \div 2$ | $F \times 4$ |

Se uma das cargas dobra, a força dobra (é diretamente proporcional a cada carga).

**Coulomb e gravitação:** mesma forma matemática ($1/d^2$). Diferenças: a força elétrica pode **atrair ou repelir** e é **muito mais forte** (no átomo de hidrogênio, cerca de $10^{39}$ vezes). Corpos grandes quase não mostram força elétrica porque são praticamente neutros.

**Atenção:** eleve a distância **ao quadrado** · use o módulo das cargas e decida atração ou repulsão pelos sinais.


## Dúvidas comuns dos alunos

**“A carga maior faz mais força na menor do que a menor faz na maior?”** Não. Pela 3ª lei de Newton, as forças têm o mesmo módulo e sentidos opostos.

**“Por que $d^2$ e não $d$?”** O efeito da carga se espalha em todas as direções, por uma esfera cuja área cresce com $d^2$. É a mesma ideia da luz de uma lâmpada, que enfraquece com o quadrado da distância.

**“Coloco o sinal negativo das cargas na conta?”** Use o módulo para calcular o valor da força. O sinal serve só para decidir se é atração ou repulsão.

**“Se a força elétrica é tão forte, por que não sinto o celular me puxando?”** Os objetos do dia a dia são praticamente neutros: as cargas positivas e negativas se cancelam.

**“Por que $k$ vale $9 \times 10^9$?”** Porque o coulomb é uma carga enorme. Duas cargas de 1 C a 1 m se empurrariam com $9 \times 10^9$ N; na prática lidamos com µC e nC.

## Exemplos extras

**Extra 1.** Cargas de $+4\ \mu$C e $-5\ \mu$C estão a 20 cm. Calcule a força e diga se é atração ou repulsão.

*Resolução:* $F = 9 \times 10^9 \cdot \dfrac{4 \times 10^{-6} \cdot 5 \times 10^{-6}}{0{,}20^2} = 4{,}5$ N, **atração** (sinais opostos).

**Extra 2.** Duas cargas a 10 cm se repelem com 1,8 N. Qual a força se a distância passar para 30 cm?

*Resolução:* A distância triplica, a força cai $3^2 = 9$ vezes: $1{,}8/9 = 0{,}20$ N.

## Atividade experimental investigativa · Quanto mais perto, mais forte?

*Tempo:* 1 período em grupos de 4

**Pergunta investigativa**

Como o desvio de um pêndulo leve depende da distância até um canudo carregado?

**Hipóteses que costumam aparecer**

- "O desvio diminui pela metade quando a distância dobra."
- "Não muda com a distância."
- "Muda muito mais perto do que longe."

**Materiais**

Bolinha de papel-alumínio (cerca de 1 cm) pendurada por linha de costura de 30 cm num suporte (lápis preso entre livros), canudo plástico, flanela, régua, folha quadriculada colada atrás do pêndulo para medir o desvio.

**Segurança**

Atividade segura.

**Procedimento**

1. Encoste o canudo carregado na bolinha uma vez (ela fica com carga de mesmo sinal) e recarregue o canudo.
2. Segure o canudo na altura da bolinha a 10 cm do ponto onde ela pende parada.
3. Meça na folha quadriculada o desvio horizontal da bolinha.
4. Repita a 8, 6, 4 e 3 cm, recarregando o canudo a cada medida (10 esfregadas).

| Distância canudo–bolinha (cm) | Desvio 1 (mm) | Desvio 2 (mm) | Média (mm) |
|---|---|---|---|
|   |   |   |   |
|   |   |   |   |
|   |   |   |   |
|   |   |   |   |
|   |   |   |   |

**Análise dos dados**

1. Faça o gráfico desvio × distância. É uma reta?
2. Quando a distância cai pela metade, o desvio dobra, mais que dobra ou menos?
3. Que fatores atrapalham a medida (carga que escapa, mão tremendo)?
4. O resultado combina com $F \propto 1/d^2$?

**O que se espera encontrar**

O desvio cresce bem mais que proporcionalmente ao aproximar: ao reduzir a distância à metade, costuma mais que dobrar. O gráfico é uma curva que sobe rápido perto do canudo, compatível qualitativamente com o inverso do quadrado (a medida é imprecisa: a carga muda a cada recarga).

**Retomada dos conceitos**

- **Lei de Coulomb:** a força depende de $1/d^2$.
- **Repulsão** entre cargas de mesmo sinal (a bolinha foi carregada por contato).
- **Limites da medida:** carga variável, umidade, erro de leitura.

**Sem laboratório**

Use a simulação de Coulomb da aula: registre o valor da força para d = 1, 2, 3 e 4 (unidades da simulação), calcule $F \cdot d^2$ em cada caso e verifique que fica constante.

## Sem projetor (plano B)

Monte no quadro a tabela distância × força (Quadro 2) a partir de $F = 0{,}60$ N em 30 cm e peça à turma para completar 60 cm, 90 cm e 15 cm antes de conferir.

## Pergunta de saída

"Se eu aproximar duas cargas até a metade da distância, a força fica quantas vezes maior?" (4 vezes.)

---
```
EEEFM Jesus Cristo Rei
Disciplina: Física  Turma: ________  Data: ___/___/____
Professor(a): Gustavo  Aluno(a): ________________________
```

# Lista de exercícios · Lei de Coulomb

Habilidades: EM13CNT106 · EM13CNT205FISd/ES · EM13CNT307 (3ª série · Integral · 1º tri)

**1.** Pela lei de Coulomb, a força entre duas cargas é:

A) diretamente proporcional à distância.  
B) inversamente proporcional ao quadrado da distância.  
C) independente da distância.  
D) proporcional à soma das cargas.  
E) sempre de atração.  

**2.** Se a distância entre duas cargas dobra, a força:

A) dobra.  
B) cai pela metade.  
C) fica 4 vezes menor.  
D) fica 4 vezes maior.  
E) não muda.  

**3.** Se uma das cargas dobra (mesma distância), a força:

A) dobra.  
B) quadruplica.  
C) cai pela metade.  
D) não muda.  
E) zera.  

**4.** Uma carga de 6 µC e outra de 2 µC interagem. A força que a de 6 µC faz na de 2 µC é:

A) três vezes maior.  
B) igual, em valor, à que a de 2 µC faz na de 6 µC.  
C) três vezes menor.  
D) zero.  
E) o dobro.  

**5.** Duas cargas de sinais opostos:

A) se repelem.  
B) se atraem.  
C) não interagem.  
D) se anulam sempre.  
E) giram.  

**6.** Uma diferença entre a força elétrica e a gravitacional é que a elétrica:

A) não depende da distância.  
B) pode ser de atração ou de repulsão.  
C) é sempre mais fraca.  
D) só age com contato.  
E) não depende das cargas.  

**7.** Duas cargas se atraem com 16 N. Se a distância cai pela metade, a força passa a:

A) 8 N.  
B) 4 N.  
C) 32 N.  
D) 64 N.  
E) 16 N.  

**8.** Duas cargas de $4{,}0\ \mu$C e $-5{,}0\ \mu$C estão a 20 cm ($k = 9{,}0 \times 10^9$ N·m²/C²).

a) Calcule a força.

b) É de atração ou de repulsão?

_Espaço para a resolução._

**9.** Duas cargas iguais, a 1,0 m uma da outra, se repelem com 0,9 N. Qual o valor de cada carga?

_Espaço para a resolução._

**10.** A força elétrica entre o próton e o elétron é cerca de $10^{39}$ vezes maior que a gravitacional. Explique por que, mesmo assim, é a gravidade que mantém a Terra em órbita do Sol.

_Espaço para a resolução._

---

# Gabarito e resolução · Lei de Coulomb

**1.** **B.** $F \propto 1/d^2$.

**2.** **C.** $(1/2)^2 = 1/4$.

**3.** **A.** Proporcional ao produto das cargas.

**4.** **B.** Ação e reação.

**5.** **B.** Sinais opostos atraem.

**6.** **B.** A gravidade só atrai.

**7.** **D.** Distância pela metade: força 4 vezes maior.

**8.** a) $F = 9 \times 10^9 \cdot 4 \times 10^{-6} \cdot 5 \times 10^{-6}/0{,}20^2 = 0{,}18/0{,}04 = 4{,}5$ N.

b) Atração (sinais opostos).

**Critérios:** a) 70%; b) 30%.

**9.** $0{,}9 = 9 \times 10^9 \cdot q^2 / 1{,}0^2$ → $q^2 = 10^{-10}$ → $q = 1{,}0 \times 10^{-5}$ C $= 10\ \mu$C.

**Critérios:** montagem (50%); resultado (50%).

**10.** Planetas e estrelas têm quase a mesma quantidade de cargas positivas e negativas: estão praticamente neutros, e as forças elétricas se cancelam. A gravidade só atrai e se soma para toda a massa; por isso domina em grandes escalas.

**Critérios:** corpos neutros (60%); gravidade sempre atrativa e cumulativa (40%).
