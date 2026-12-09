# Guia do professor · Pilhas, baterias e geradores elétricos

**Objetivo:** Entender força eletromotriz e resistência interna, usar $U = \varepsilon - ri$ e $i = \varepsilon/(R + r)$, calcular rendimento e associar pilhas.

**Pré-requisitos:** Lei de Ohm, circuitos em série.

## Conteúdo de quadro · Quadro 1 · Gerador e força eletromotriz

## Geradores elétricos

**Gerador** transforma outra energia em energia elétrica e mantém a ddp no circuito:

- Pilha e bateria: química → elétrica · usina: movimento → elétrica · painel solar: luz → elétrica.

**Força eletromotriz** ($\varepsilon$): energia que o gerador fornece por coulomb. Unidade: volt. É a tensão **sem corrente** (gerador desligado do circuito).

**Gerador real** tem **resistência interna** $r$: parte da energia vira calor dentro dele.


<svg viewBox="0 0 330 90" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><path d="M30 15h120v60H30z" stroke="#111" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><path d="M48 41L72 41" stroke="#111" stroke-width="2.5"/><path d="M54 49L66 49" stroke="#111" stroke-width="4"/><text x="78" y="43" text-anchor="start" font-size="12" font-weight="normal">+</text><text x="78" y="55" text-anchor="start" font-size="12" font-weight="normal">−</text><path d="M90 45l4.0 -8l4.0 8l4.0 -8l4.0 8l4.0 -8l4.0 8l4.0 -8l4.0 8l4.0 -8l4.0 0" stroke="#111" stroke-width="2" fill="none"/><text x="110" y="30" text-anchor="middle" font-size="12" font-weight="normal">r</text><text x="60" y="86" text-anchor="middle" font-size="12" font-weight="normal">ε</text><path d="M130 45L160 45" stroke="#111" stroke-width="2"/><path d="M72 45L90 45" stroke="#111" stroke-width="2"/><text x="90" y="10" text-anchor="middle" font-size="10" font-weight="normal">gerador real</text><path d="M160 45H300V80H30V75" stroke="#111" stroke-width="2" fill="none"/><path d="M250 80l4.0 -8l4.0 8l4.0 -8l4.0 8l4.0 -8l4.0 8l4.0 -8l4.0 8l4.0 -8l4.0 0" stroke="#111" stroke-width="2" fill="none"/><text x="270" y="70" text-anchor="middle" font-size="12" font-weight="normal">R</text></svg>


$$U = \varepsilon - r\,i \qquad\qquad i = \frac{\varepsilon}{R + r}$$

- $U$: tensão útil nos terminais (V); $i$: corrente (A); $R$: resistência externa ($\Omega$)
- Quanto maior a corrente, maior a "perda" $r\,i$ e menor a tensão útil.

**Rendimento:** $\eta = \dfrac{U}{\varepsilon}$ (em %).


## Conteúdo de quadro · Quadro 2 · Exemplo e associação de pilhas

## Exemplo e baterias

**Exemplo.** Bateria com $\varepsilon = 12$ V e $r = 0{,}5\ \Omega$ ligada a $R = 5{,}5\ \Omega$.

1. $i = \dfrac{12}{5{,}5 + 0{,}5} = 2{,}0$ A
2. $U = 12 - 0{,}5 \cdot 2{,}0 = 11$ V
3. $\eta = 11/12 \approx 92\%$ (1 V "se perde" dentro da bateria, virando calor)

**Pilhas em série:** as fem se somam. Duas de 1,5 V → 3,0 V (controle remoto).

**Curto-circuito:** ligar os polos com um fio ($R \approx 0$): corrente máxima $i = \varepsilon/r$; a bateria esquenta e pode estragar ou pegar fogo.

**Bateria de celular:** 3,7 V; capacidade em mAh (carga que fornece). 4 000 mAh = 4 A durante 1 h, ou 0,4 A durante 10 h.

**Descarte:** pilhas e baterias têm metais tóxicos: entregue em **pontos de coleta**, nunca no lixo comum.

**Atenção:** $\varepsilon$ é a tensão sem corrente; com corrente, a tensão nos terminais é menor · mAh mede carga, não energia nem potência.


## Dúvidas comuns dos alunos

**“A pilha "guarda" corrente?”** Não. Ela guarda energia química e cria uma ddp. A corrente só existe quando o circuito é fechado.

**“Por que a pilha usada ainda marca 1,5 V no multímetro, mas não funciona no controle?”** O multímetro mede quase sem corrente ($U \approx \varepsilon$). Na pilha gasta, $r$ fica grande: com corrente, $U = \varepsilon - ri$ cai muito.

**“Por que a bateria esquenta quando carrego ou uso muito o celular?”** Corrente passando pela resistência interna gera calor ($r\,i^2$).

**“Juntar pilhas em paralelo dobra a tensão?”** Não. Em paralelo (iguais) a tensão continua a de uma pilha; o que aumenta é quanto tempo duram. Para somar tensão, é em série.

**“O que é o mAh do carregador portátil?”** Carga que ele fornece. Para comparar energia de baterias diferentes, multiplique pela tensão (Wh).

## Exemplos extras

**Extra 1.** Uma bateria de 9,0 V com resistência interna de 1,0 Ω alimenta um resistor de 8,0 Ω. Ache $i$, $U$ e o rendimento.

*Resolução:* $i = 9{,}0/(8{,}0 + 1{,}0) = 1{,}0$ A; $U = 9{,}0 - 1{,}0 \cdot 1{,}0 = 8{,}0$ V; $\eta = 8/9 \approx 89\%$.

**Extra 2.** Qual a corrente de curto-circuito de uma bateria com $\varepsilon = 12$ V e $r = 0{,}50\ \Omega$? Por que é perigoso?

*Resolução:* $i_{cc} = \varepsilon/r = 12/0{,}50 = 24$ A. Toda a energia vira calor dentro da bateria e no fio: risco de aquecimento, vazamento e incêndio.

## Atividade experimental investigativa · Pilha de limão

*Tempo:* 1 período em grupos de 4

**Pergunta investigativa**

Uma fruta com dois metais diferentes funciona como pilha? Como aumentar a tensão?

**Hipóteses que costumam aparecer**

- "A energia vem do limão."
- "Dois pregos iguais funcionam."
- "Mais limões em série somam tensão."

**Materiais**

4 limões (ou batatas), 4 pregos galvanizados (zinco), 4 pedaços de fio de cobre grosso descascado (ou plaquinhas de cobre), fios com garra jacaré, multímetro (escala 20 V DC), 1 LED vermelho.

**Segurança**

Não coma os limões depois. Lave as mãos. Pregos com cuidado ao espetar.

**Procedimento**

1. Espete um prego e um cobre num limão, a 2 cm um do outro. Meça a tensão.
2. Teste com dois pregos (mesmo metal). Meça.
3. Ligue 2, 3 e 4 limões **em série** (cobre de um no prego do outro) e meça a tensão em cada caso.
4. Tente acender o LED com 3 e 4 limões.

| Montagem | Tensão (V) | LED acende? |
|---|---|---|
|   |   |   |
|   |   |   |
|   |   |   |
|   |   |   |
|   |   |   |
|   |   |   |

**Análise dos dados**

1. Com metais iguais houve tensão? O que isso indica sobre a origem da energia?
2. A tensão cresceu proporcionalmente ao número de limões?
3. Por que o LED acende fraco mesmo com tensão suficiente? (Pense na resistência interna.)
4. De onde vem a energia: do limão ou dos metais?

**O que se espera encontrar**

Cada limão com zinco e cobre dá cerca de 0,8 a 1,0 V; com metais iguais, quase zero. Em série, as tensões se somam (cerca de 3 V com 3 a 4 limões), o suficiente para um LED vermelho acender fraco. A corrente é pequena porque a resistência interna é alta. A energia vem da reação química entre os metais e o ácido; o zinco se desgasta.

**Retomada dos conceitos**

- **Gerador químico** e força eletromotriz.
- **Associação em série** soma as fem.
- **Resistência interna** limita a corrente: $U = \varepsilon - ri$.

**Sem laboratório**

Use a simulação de gerador real: com R variando de 1 Ω a 20 Ω, registre i e U, faça o gráfico U × i e encontre ε (corte no eixo U) e r (inclinação).

## Sem projetor (plano B)

Desenhe o gerador real (Quadro 1) e resolva o exemplo. Traga pilhas novas e usadas e discuta por que a usada "tem tensão mas não funciona".

## Pergunta de saída

"Uma bateria de 12 V alimenta um circuito e o voltímetro nos terminais marca 11 V. Para onde foi 1 V?" (Perdido na resistência interna, virando calor.)

---
```
EEEFM Jesus Cristo Rei
Disciplina: Física  Turma: ________  Data: ___/___/____
Professor(a): Gustavo  Aluno(a): ________________________
```

# Lista de exercícios · Pilhas, baterias e geradores elétricos

Habilidades: EM13CNT107 · EM13CNT103FIS/ES (3ª série · Integral · 2º tri)

**1.** Um gerador elétrico:

A) cria cargas elétricas.  
B) transforma outra forma de energia em energia elétrica.  
C) guarda elétrons.  
D) destrói energia.  
E) só existe em usinas.  

**2.** Numa pilha, a energia elétrica vem de energia:

A) nuclear.  
B) química.  
C) solar.  
D) eólica.  
E) magnética.  

**3.** A tensão nos terminais de um gerador real, quando ele fornece corrente, é:

A) maior que a fem.  
B) menor que a fem.  
C) igual a zero sempre.  
D) igual à fem sempre.  
E) negativa.  

**4.** Em curto-circuito, a corrente num gerador de fem ε e resistência interna r vale:

A) zero.  
B) $\varepsilon/r$.  
C) $\varepsilon \cdot r$.  
D) $r/\varepsilon$.  
E) infinita sempre.  

**5.** Duas pilhas de 1,5 V em série fornecem:

A) 0,75 V.  
B) 1,5 V.  
C) 3,0 V.  
D) 2,25 V.  
E) 6,0 V.  

**6.** A capacidade de uma bateria em mAh indica:

A) sua tensão.  
B) a carga que ela pode fornecer.  
C) sua potência máxima.  
D) sua resistência.  
E) seu peso.  

**7.** Pilhas e baterias usadas devem:

A) ir para o lixo comum.  
B) ser levadas a pontos de coleta.  
C) ser enterradas.  
D) ser queimadas.  
E) ser jogadas em rios.  

**8.** Uma bateria tem fem de 9,0 V e resistência interna de 1,0 Ω. Ela alimenta um resistor de 8,0 Ω.

a) Calcule a corrente e a tensão nos terminais.

b) Qual o rendimento?

_Espaço para a resolução._

**9.** Uma bateria de celular tem 3,7 V e 5 000 mAh. Estime a energia armazenada em Wh e em J.

_Espaço para a resolução._

**10.** Explique, usando a equação do gerador, por que os faróis de um carro ficam um pouco mais fracos quando se dá a partida no motor.

_Espaço para a resolução._

---

# Gabarito e resolução · Pilhas, baterias e geradores elétricos

**1.** **B.** Conversão de energia.

**2.** **B.** Reações químicas.

**3.** **B.** $U = \varepsilon - r\,i$.

**4.** **B.** U = 0.

**5.** **C.** As fem se somam.

**6.** **B.** mA × h = carga.

**7.** **B.** Contêm metais poluentes.

**8.** a) $i = 9/(8 + 1) = 1{,}0$ A; $U = 9 - 1 \cdot 1 = 8{,}0$ V.

b) $\eta = 8/9 \approx 89\%$.

**Critérios:** a) 60%; b) 40%.

**9.** $E \approx 3{,}7\ \text{V} \times 5\ \text{Ah} = 18{,}5$ Wh $= 18{,}5 \times 3\,600 \approx 6{,}7 \times 10^4$ J.

**Critérios:** Wh (60%); conversão para J (40%).

**10.** A partida exige uma corrente muito grande da bateria. Pela equação $U = \varepsilon - r\,i$, a tensão nos terminais cai bastante quando $i$ é grande. Os faróis, ligados à mesma bateria, recebem tensão menor e brilham menos.

**Critérios:** corrente alta na partida (40%); queda de U pela resistência interna (60%).
