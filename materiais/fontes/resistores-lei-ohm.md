# Guia do professor · Resistores e Lei de Ohm

**Objetivo:** Usar a 1ª lei de Ohm ($U = Ri$) e a 2ª ($R = \rho L/A$), ler gráficos $U \times i$ e explicar a chave verão/inverno do chuveiro.

**Pré-requisitos:** Corrente e tensão.

## Conteúdo de quadro · Quadro 1 · 1ª lei de Ohm

## Resistência elétrica

**Resistência** ($R$) é a dificuldade que um material oferece à passagem da corrente. Unidade: ohm ($\Omega$) $=$ V/A. Símbolo do **resistor**: zigue-zague.

**1ª lei de Ohm:**

$$U = R \cdot i$$

- $U$: tensão (V); $R$: resistência ($\Omega$); $i$: corrente (A)
- Para a mesma tensão, **mais resistência → menos corrente**.


<svg viewBox="0 0 330 100" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><path d="M30 80L150 80" stroke="#111" stroke-width="2"/><path d="M150 80L143.6 82.7L143.6 77.3z" fill="#111"/><path d="M30 80L30 10" stroke="#111" stroke-width="2"/><path d="M30 10L32.7 16.4L27.3 16.4z" fill="#111"/><text x="150" y="94" text-anchor="end" font-size="12" font-weight="normal">i</text><text x="26" y="18" text-anchor="end" font-size="12" font-weight="normal">U</text><path d="M30 80L140 15" stroke="#111" stroke-width="2.5"/><text x="90" y="98" text-anchor="middle" font-size="12" font-weight="normal">ôhmico: reta</text><path d="M200 80L320 80" stroke="#111" stroke-width="2"/><path d="M320 80L313.6 82.7L313.6 77.3z" fill="#111"/><path d="M200 80L200 10" stroke="#111" stroke-width="2"/><path d="M200 10L202.7 16.4L197.3 16.4z" fill="#111"/><text x="320" y="94" text-anchor="end" font-size="12" font-weight="normal">i</text><text x="196" y="18" text-anchor="end" font-size="12" font-weight="normal">U</text><path d="M200 80Q290 75 315 15" stroke="#111" stroke-width="2.5" fill="none"/><text x="260" y="98" text-anchor="middle" font-size="12" font-weight="normal">lâmpada: curva</text></svg>


- **Resistor ôhmico:** $R$ constante; o gráfico $U \times i$ é uma **reta** que passa pela origem.
- **Não ôhmicos:** lâmpada de filamento (esquenta e $R$ aumenta), LED.

**Exemplo.** Resistor de 11 $\Omega$ ligado a 12 V: $i = U/R = 12/11 \approx 1{,}1$ A.


## Conteúdo de quadro · Quadro 2 · 2ª lei de Ohm e chuveiro

## Do que depende a resistência


<svg viewBox="0 0 330 70" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><path d="M20 15h200v10H20z" stroke="#111" stroke-width="2" fill="none"/><text x="270" y="24" text-anchor="middle" font-size="12" font-weight="normal">R maior</text><path d="M20 40h90v22H20z" stroke="#111" stroke-width="2" fill="none"/><text x="160" y="56" text-anchor="middle" font-size="12" font-weight="normal">R menor</text><text x="120" y="10" text-anchor="middle" font-size="10" font-weight="normal">longo e fino</text><text x="65" y="36" text-anchor="middle" font-size="10" font-weight="normal">curto e grosso</text></svg>


$$R = \rho\,\frac{L}{A}$$

- $\rho$: resistividade do material ($\Omega\cdot$m); $L$: comprimento (m); $A$: área da seção (m²)
- **Mais comprido → $R$ maior; mais grosso → $R$ menor.** $1\ \text{mm}^2 = 10^{-6}\ \text{m}^2$.
- Cobre: $\rho \approx 1{,}7 \times 10^{-8}\ \Omega\cdot$m (fios). Nicromo: $\rho \approx 1{,}1 \times 10^{-6}\ \Omega\cdot$m (resistências).

**Exemplo.** Nicromo, 1,0 m, 0,10 mm²: $R = 1{,}1 \times 10^{-6} \cdot \dfrac{1{,}0}{1{,}0 \times 10^{-7}} = 11\ \Omega$.

**Chuveiro:** a tensão é fixa. Potência $P = U^2/R$: **menor $R$ → mais potência → água mais quente**.

- **Inverno:** usa um trecho **menor** da resistência ($R$ menor). **Verão:** trecho maior.

**Reostato:** resistor com $R$ ajustável (controle de volume antigo, dimmer).

**Atenção:** no chuveiro, $R$ menor esquenta mais (porque $U$ é fixa) · converta mm² para m².


## Dúvidas comuns dos alunos

**“Se a resistência atrapalha a corrente, por que o chuveiro esquenta mais com resistência menor?”** Porque a tensão da casa é fixa: com $R$ menor passa **mais corrente** e $P = U^2/R$ aumenta. Mais potência, mais calor.

**“Resistor e resistência são a mesma coisa?”** Resistor é o componente (a peça); resistência é a grandeza, medida em ohms.

**“Todo material segue a lei de Ohm?”** Não. Vale bem para metais em temperatura constante. Lâmpadas de filamento, LEDs e o corpo humano não têm $R$ constante.

**“Por que fio de chuveiro é grosso?”** Para ter **pouca resistência** e não esquentar: a corrente é alta (25 A ou mais), e fio fino esquentaria e poderia derreter a capa.

**“Dá para medir a resistência do corpo?”** Dá, com multímetro: é alta com a pele seca (dezenas de milhares de ohms) e cai muito com a pele molhada. Por isso não se mexe em aparelhos com as mãos molhadas.

## Exemplos extras

**Extra 1.** Um resistor de 220 $\Omega$ está ligado a uma bateria de 9,0 V. Qual a corrente?

*Resolução:* $i = U/R = 9{,}0/220 \approx 0{,}041$ A $= 41$ mA.

**Extra 2.** Qual a resistência de 10 m de fio de cobre com seção de 2,5 mm² ($\rho = 1{,}7 \times 10^{-8}\ \Omega\cdot$m)?

*Resolução:* $A = 2{,}5 \times 10^{-6}$ m²; $R = 1{,}7 \times 10^{-8} \cdot 10/2{,}5 \times 10^{-6} \approx 0{,}068\ \Omega$. Bem pequena: por isso cobre serve para fios.

## Atividade experimental investigativa · Resistor de grafite

*Tempo:* 1 período em grupos de 4

**Pergunta investigativa**

Como a resistência de um traço de grafite depende do seu comprimento e da sua largura?

**Hipóteses que costumam aparecer**

- "O comprimento não importa."
- "Dobrar o comprimento dobra a resistência."
- "Traço mais largo resiste mais."

**Materiais**

Folha sulfite, lápis 6B ou 8B, régua, multímetro na escala de resistência (200 kΩ ou 2 MΩ).

**Segurança**

Atividade segura (o multímetro mede resistência com bateria interna pequena).

**Procedimento**

1. Pinte uma faixa de 1 cm de largura e 20 cm de comprimento, bem escura e uniforme.
2. Encoste as pontas do multímetro na faixa com 5, 10, 15 e 20 cm de distância entre elas. Anote.
3. Pinte faixas de 10 cm com larguras de 0,5, 1 e 2 cm e meça a resistência entre as pontas.

| Comprimento (cm) | Largura (cm) | R medida (kΩ) | R ÷ comprimento |
|---|---|---|---|
|   |   |   |   |
|   |   |   |   |
|   |   |   |   |
|   |   |   |   |
|   |   |   |   |
|   |   |   |   |
|   |   |   |   |

**Análise dos dados**

1. Faça o gráfico R × comprimento. É aproximadamente uma reta?
2. O que acontece com R quando a largura dobra?
3. Compare com $R = \rho L/A$. A largura faz o papel de quê?
4. Por que é difícil repetir o mesmo valor? (Pressão das pontas, camadas de grafite.)

**O que se espera encontrar**

R cresce aproximadamente em proporção ao comprimento (R ÷ comprimento quase constante) e diminui quando a largura aumenta (a faixa larga tem área de passagem maior). Os valores ficam na faixa de dezenas a centenas de kΩ e variam com a pressão das pontas.

**Retomada dos conceitos**

- **2ª lei de Ohm:** $R \propto L$ e $R \propto 1/A$.
- A grafite é **condutora**, mas com resistividade bem maior que a dos metais.
- **Erros de medida** e por que repetir.

**Sem laboratório**

Use a simulação de resistor: para três valores de R, varie a tensão, anote U e i, monte o gráfico U × i e calcule R pela inclinação.

## Sem projetor (plano B)

Desenhe os dois gráficos U × i (Quadro 1) e os dois fios (Quadro 2). Se houver um chuveiro desmontado ou foto da resistência, mostre os três terminais e a chave verão/inverno.

## Pergunta de saída

"Por que o inverno do chuveiro usa um pedaço menor da resistência?" (R menor, com U fixa, aumenta a corrente e a potência.)

---
```
EEEFM Jesus Cristo Rei
Disciplina: Física  Turma: ________  Data: ___/___/____
Professor(a): Gustavo  Aluno(a): ________________________
```

# Lista de exercícios · Resistores e Lei de Ohm

Habilidades: EM13CNT103FIS/ES · EM13CNT107 · EM13CNT205FISd/ES (3ª série · Integral)

**1.** A unidade de resistência elétrica é:

A) volt.  
B) ohm.  
C) ampere.  
D) watt.  
E) coulomb.  

**2.** Num resistor ôhmico, o gráfico U × i é:

A) uma parábola.  
B) uma reta que passa pela origem.  
C) uma reta horizontal.  
D) um círculo.  
E) uma curva que cai.  

**3.** Um resistor de 20 Ω ligado a 10 V é percorrido por uma corrente de:

A) 200 A.  
B) 2 A.  
C) 0,5 A.  
D) 30 A.  
E) 10 A.  

**4.** Aumentando o comprimento de um fio (mesmo material e espessura), sua resistência:

A) diminui.  
B) aumenta.  
C) não muda.  
D) zera.  
E) muda de sinal.  

**5.** Fios mais grossos têm resistência:

A) maior.  
B) menor.  
C) igual.  
D) infinita.  
E) negativa.  

**6.** Os fios das casas são de cobre porque o cobre tem:

A) resistividade alta.  
B) resistividade baixa.  
C) massa pequena.  
D) cor bonita.  
E) magnetismo.  

**7.** Ligado sempre na mesma tomada, o chuveiro esquenta mais quando sua resistência:

A) aumenta.  
B) diminui.  
C) não muda.  
D) é infinita.  
E) é negativa.  

**8.** Um fio de cobre ($\rho = 1{,}7 \times 10^{-8}\ \Omega\cdot$m) tem 10 m e seção de 1,5 mm².

a) Calcule sua resistência.

b) Qual a tensão sobre ele quando passa uma corrente de 20 A?

_Espaço para a resolução._

**9.** A tabela mostra medidas num componente: (2 V; 0,1 A), (4 V; 0,2 A), (6 V; 0,3 A). Ele é ôhmico? Qual sua resistência?

_Espaço para a resolução._

**10.** Explique por que, num chuveiro, mudar de verão para inverno aumenta o aquecimento, mesmo diminuindo a resistência.

_Espaço para a resolução._

---

# Gabarito e resolução · Resistores e Lei de Ohm

**1.** **B.** Ω = V/A.

**2.** **B.** R constante.

**3.** **C.** $i = 10/20 = 0{,}5$ A.

**4.** **B.** $R \propto L$.

**5.** **B.** $R \propto 1/A$.

**6.** **B.** Conduz bem.

**7.** **B.** $P = U^2/R$ com U fixa.

**8.** a) $R = 1{,}7 \times 10^{-8} \cdot 10/1{,}5 \times 10^{-6} \approx 0{,}11\ \Omega$.

b) $U = Ri = 0{,}11 \cdot 20 \approx 2{,}3$ V.

**Critérios:** a) 60% (conversão de mm²); b) 40%.

**9.** U/i é constante: 2/0,1 = 4/0,2 = 6/0,3 = 20 Ω. É ôhmico, com R = 20 Ω.

**Critérios:** verificar razão constante (60%); valor (40%).

**10.** A tensão da tomada é fixa. Com resistência menor, a corrente $i = U/R$ aumenta, e a potência $P = U^2/R$ também. No inverno, a corrente percorre um trecho menor do fio, com R menor: mais potência, água mais quente.

**Critérios:** tensão fixa (30%); relação i ou P com R (50%); trecho menor (20%).
