# Guia do professor · Potência e energia elétrica

**Objetivo:** Calcular potência ($P = Ui$) e energia ($E = P\Delta t$, em kWh), estimar o consumo e o custo de aparelhos e relacionar corrente, fios e disjuntor.

**Pré-requisitos:** Tensão, corrente e lei de Ohm.

## Conteúdo de quadro · Quadro 1 · Potência e energia

## Potência elétrica

**Potência** é a energia transformada por segundo. Unidade: watt (W) $=$ J/s.

$$P = U \cdot i \qquad \text{no resistor: } P = R\,i^2 = \frac{U^2}{R}$$

- $P$: potência (W); $U$: tensão (V); $i$: corrente (A)
- A etiqueta do aparelho informa a potência: lâmpada LED 9 W, TV 100 W, chuveiro 5 500 W.

**Energia consumida:**

$$E = P \cdot \Delta t$$

- Em joule: $P$ em W e $\Delta t$ em s. Na conta de luz: $P$ em **kW** e $\Delta t$ em **h** → **kWh**.


<svg viewBox="0 0 330 70" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><path d="M20 10h110v50H20z" stroke="#111" stroke-width="2" fill="none"/><path d="M30 18h90v18H30z" stroke="#111" stroke-width="2" fill="none"/><text x="75" y="32" text-anchor="middle" font-size="11" font-weight="normal">0 0 4 7 kWh</text><circle cx="75" cy="50" r="5" stroke="#111" stroke-width="2" fill="none"/><text x="230" y="30" text-anchor="middle" font-size="12" font-weight="normal">1 000 W × 1 h</text><text x="230" y="52" text-anchor="middle" font-size="14" font-weight="bold">= 1 kWh</text></svg>


- $1\ \text{kWh} = 1\,000\ \text{W} \cdot 3\,600\ \text{s} = 3{,}6 \times 10^6$ J

**Exemplo.** Chuveiro de 5 500 W, 15 min por dia, 30 dias:

1. Tempo: $0{,}25\ \text{h} \cdot 30 = 7{,}5$ h
2. Energia: $5{,}5\ \text{kW} \cdot 7{,}5\ \text{h} \approx 41$ kWh


## Conteúdo de quadro · Quadro 2 · Conta de luz, corrente e segurança

## Usando a energia com cuidado

**Conta de luz:** a distribuidora cobra a **energia** (kWh) $\times$ a tarifa (R$/kWh). O que pesa é **potência × tempo de uso**.

**Corrente e fios:** $i = P/U$.

- Chuveiro de 5 500 W: em 220 V, $i = 25$ A; em 127 V, $i \approx 43$ A.
- Corrente maior exige **fio mais grosso** (menos resistência, menos aquecimento).
- **Disjuntor:** desliga o circuito se a corrente passar do limite (evita superaquecimento e incêndio).

**Economia:**

- Etiqueta de eficiência (classe A = mais eficiente) e selo de economia.
- Trocar lâmpadas comuns por LED (mesma luz com bem menos potência).
- Banho mais curto; desligar aparelhos em espera; geladeira longe do fogão.

**Atenção:** kW é potência, kWh é energia · converta minutos para horas antes de multiplicar · "gastar 100 W" não faz sentido: o aparelho **tem** 100 W de potência.


## Dúvidas comuns dos alunos

**“kWh é "quilowatt por hora"?”** Não: é quilowatt **vezes** hora. É uma unidade de energia: 1 kW funcionando durante 1 h.

**“Aparelho em 220 V gasta menos que em 127 V?”** A energia depende da potência e do tempo, não da tensão. Em 220 V a corrente é menor para a mesma potência, o que permite fios mais finos, mas o consumo é o mesmo.

**“O que gasta mais: chuveiro ou geladeira?”** Depende do tempo. O chuveiro tem potência alta por pouco tempo; a geladeira, potência baixa ligada o dia todo (o motor liga e desliga). Calcule $P \cdot \Delta t$ de cada um.

**“Aparelho em espera (luz vermelha) gasta?”** Gasta pouco, alguns watts, mas o dia inteiro, o mês inteiro. Somando vários aparelhos, faz diferença.

**“Por que o disjuntor desarma quando ligo o chuveiro e o forno juntos?”** As correntes se somam (aparelhos em paralelo). Se passar do limite do disjuntor, ele desliga para proteger os fios.

## Exemplos extras

**Extra 1.** Uma lâmpada LED de 9 W fica acesa 6 h por dia durante 30 dias. Quanta energia gasta? Quanto custa, com tarifa ilustrativa de R$ 0,90 por kWh?

*Resolução:* $E = 9\ \text{W} \cdot 180\ \text{h} = 1\,620$ Wh $= 1{,}62$ kWh; custo $\approx 1{,}62 \cdot 0{,}90 \approx$ R$ 1,46 no mês.

**Extra 2.** Um ferro de passar de 1 000 W é ligado em 127 V. Calcule a corrente e a resistência.

*Resolução:* $i = P/U = 1\,000/127 \approx 7{,}9$ A; $R = U^2/P = 127^2/1\,000 \approx 16\ \Omega$.

## Atividade experimental investigativa · Auditoria de energia

*Tempo:* Coleta em casa (1 semana) + 1 período de análise em grupos

**Pergunta investigativa**

Quais aparelhos mais pesam na conta de luz de uma casa? A estimativa da turma bate com a conta real?

**Hipóteses que costumam aparecer**

- "A geladeira é o que mais gasta."
- "Carregador de celular pesa muito."
- "O chuveiro é o maior consumo."

**Materiais**

Etiquetas e manuais dos aparelhos (potência em W), uma conta de luz da família (só o consumo em kWh; não traga nome, endereço nem número de cliente), calculadora.

**Segurança**

Não abra aparelhos nem mexa em tomadas para ler etiquetas; use a etiqueta externa ou o manual. **Não traga dados pessoais** da conta: só o consumo mensal em kWh.

**Procedimento**

1. Em casa, liste 8 aparelhos com a potência (W) e estime as horas de uso por dia (para geladeira, use cerca de 8 h, pois o motor liga e desliga).
2. Calcule a energia mensal de cada um: $P \cdot h \cdot 30/1\,000$ (kWh).
3. Some e compare com o consumo da conta.
4. Em sala, junte os dados do grupo.

| Aparelho | Potência (W) | Horas por dia | kWh no mês | % do total |
|---|---|---|---|---|
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |

**Análise dos dados**

1. Qual aparelho tem maior consumo? Era o de maior potência?
2. A soma ficou perto da conta? Por que pode diferir?
3. Proponha duas mudanças de hábito e calcule quanto economizariam em kWh.
4. Compare os dados do grupo: o que varia de casa para casa?

**O que se espera encontrar**

O chuveiro elétrico costuma liderar mesmo usado pouco tempo; a geladeira vem em seguida pelo tempo de uso. Carregadores pesam pouco. A soma costuma ficar abaixo ou acima da conta por estimativas de tempo e aparelhos esquecidos.

**Retomada dos conceitos**

- **Energia = potência × tempo**; **kWh**.
- **Corrente** $i = P/U$ e dimensionamento de fios.
- **Eficiência** e consumo consciente (ligação com a matriz energética).

**Sem laboratório**

Use a calculadora de consumo da aula: monte uma casa típica com a turma, ajuste os tempos de uso e veja o efeito de reduzir o banho em 5 minutos.

## Sem projetor (plano B)

Faça a conta do chuveiro no quadro (Quadro 1) e monte com a turma uma tabela de aparelhos com potências estimadas, calculando o kWh de cada um.

## Pergunta de saída

"O que consome mais energia: uma lâmpada de 100 W acesa 10 h ou um chuveiro de 5 000 W ligado 10 min?" (Lâmpada: 1 kWh; chuveiro: cerca de 0,83 kWh. A lâmpada.)

---
```
EEEFM Jesus Cristo Rei
Disciplina: Física  Turma: ________  Data: ___/___/____
Professor(a): Gustavo  Aluno(a): ________________________
```

# Lista de exercícios · Potência e energia elétrica

Habilidades: EM13CNT103FIS/ES · EM13CNT107 (3ª série · Integral · 2º tri)

**1.** A potência elétrica de um aparelho é dada por:

A) $P = U/i$.  
B) $P = U \cdot i$.  
C) $P = i/U$.  
D) $P = U + i$.  
E) $P = Q/t$ sempre.  

**2.** O kWh é unidade de:

A) potência.  
B) energia.  
C) corrente.  
D) tensão.  
E) resistência.  

**3.** 1 kWh equivale a:

A) 1 000 J.  
B) 3 600 J.  
C) $3{,}6 \times 10^6$ J.  
D) 60 J.  
E) 1 J.  

**4.** Uma lâmpada de 60 W ligada por 10 h consome:

A) 6 kWh.  
B) 0,6 kWh.  
C) 600 kWh.  
D) 0,06 kWh.  
E) 60 kWh.  

**5.** Um aparelho de 2 200 W em 220 V é percorrido por uma corrente de:

A) 10 A.  
B) 0,1 A.  
C) 484 A.  
D) 2 A.  
E) 22 A.  

**6.** O disjuntor serve para:

A) aumentar a tensão.  
B) desligar o circuito quando a corrente passa do limite.  
C) medir o consumo.  
D) guardar energia.  
E) transformar CA em CC.  

**7.** A etiqueta do Inmetro num aparelho informa principalmente:

A) a cor do aparelho.  
B) a classe de eficiência e o consumo de energia.  
C) a tensão da casa.  
D) o preço da energia.  
E) a corrente da rede.  

**8.** Uma família usa um chuveiro de 4 400 W durante 40 minutos por dia.

a) Qual a energia consumida em 30 dias?

b) Com tarifa de R\$ 0,80 por kWh, quanto custa?

_Espaço para a resolução._

**9.** Um resistor de 10 Ω é percorrido por 2,0 A. Calcule a potência dissipada de duas formas: com $P = Ri^2$ e com $P = Ui$.

_Espaço para a resolução._

**10.** Explique por que trocar 10 lâmpadas incandescentes de 60 W por LEDs de 9 W reduz a conta, e calcule a economia mensal com 5 h de uso por dia.

_Espaço para a resolução._

---

# Gabarito e resolução · Potência e energia elétrica

**1.** **B.** Tensão vezes corrente.

**2.** **B.** kW × h.

**3.** **C.** 1 000 W × 3 600 s.

**4.** **B.** $0{,}06 \times 10 = 0{,}6$ kWh.

**5.** **A.** $i = P/U$.

**6.** **B.** Proteção contra sobrecorrente.

**7.** **B.** Ajuda a comparar aparelhos.

**8.** a) $E = 4{,}4\ \text{kW} \times (40/60)\ \text{h} \times 30 = 88$ kWh.

b) Custo $= 88 \times 0{,}80 = $ R\$ 70,40.

**Critérios:** a) 60%; b) 40%.

**9.** $P = Ri^2 = 10 \cdot 4 = 40$ W. $U = Ri = 20$ V; $P = Ui = 20 \cdot 2 = 40$ W. Mesmo resultado.

**Critérios:** cada forma correta (50% cada).

**10.** Os LEDs iluminam parecido com menos potência. Economia de potência: $10 \times (60 - 9) = 510$ W. Energia: $0{,}51 \times 5 \times 30 = 76{,}5$ kWh por mês.

**Critérios:** explicação (40%); cálculo (60%).
