# Guia do professor · Circuitos em série, paralelo e misto

**Objetivo:** Calcular resistência equivalente, correntes e tensões em associações em série, em paralelo e mistas, e explicar a instalação elétrica de uma casa.

**Pré-requisitos:** Lei de Ohm e potência elétrica.

## Conteúdo de quadro · Quadro 1 · Série e paralelo

## Associação de resistores


<svg viewBox="0 0 330 100" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><path d="M20 20H150V80H20z" stroke="#111" stroke-width="2" fill="none"/><path d="M8 46L32 46" stroke="#111" stroke-width="2.5"/><path d="M14 54L26 54" stroke="#111" stroke-width="4"/><text x="38" y="48" text-anchor="start" font-size="12" font-weight="normal">+</text><text x="38" y="60" text-anchor="start" font-size="12" font-weight="normal">−</text><circle cx="65" cy="20" r="9" stroke="#111" stroke-width="2" fill="none"/><path d="M59 14L71 26" stroke="#111" stroke-width="2"/><path d="M71 14L59 26" stroke="#111" stroke-width="2"/><circle cx="105" cy="20" r="9" stroke="#111" stroke-width="2" fill="none"/><path d="M99 14L111 26" stroke="#111" stroke-width="2"/><path d="M111 14L99 26" stroke="#111" stroke-width="2"/><text x="85" y="96" text-anchor="middle" font-size="12" font-weight="normal">série: um caminho</text><path d="M190 20H310V80H190zM260 20V80" stroke="#111" stroke-width="2" fill="none"/><path d="M178 46L202 46" stroke="#111" stroke-width="2.5"/><path d="M184 54L196 54" stroke="#111" stroke-width="4"/><text x="208" y="48" text-anchor="start" font-size="12" font-weight="normal">+</text><text x="208" y="60" text-anchor="start" font-size="12" font-weight="normal">−</text><circle cx="260" cy="50" r="9" stroke="#111" stroke-width="2" fill="none"/><path d="M254 44L266 56" stroke="#111" stroke-width="2"/><path d="M266 44L254 56" stroke="#111" stroke-width="2"/><circle cx="310" cy="50" r="9" stroke="#111" stroke-width="2" fill="none"/><path d="M304 44L316 56" stroke="#111" stroke-width="2"/><path d="M316 44L304 56" stroke="#111" stroke-width="2"/><text x="250" y="96" text-anchor="middle" font-size="12" font-weight="normal">paralelo: vários ramos</text></svg>


**Em série** (um único caminho):

- A **corrente é a mesma** em todos: $i_1 = i_2 = i$.
- As **tensões se somam**: $U = U_1 + U_2 + \dots$
- $R_{eq} = R_1 + R_2 + \dots$ (aumenta).
- Se um elemento queima, **todos apagam** (pisca-pisca antigo).

**Em paralelo** (vários ramos ligados aos mesmos dois pontos):

- A **tensão é a mesma** em todos: $U_1 = U_2 = U$.
- As **correntes se somam**: $i = i_1 + i_2 + \dots$
- $\dfrac{1}{R_{eq}} = \dfrac{1}{R_1} + \dfrac{1}{R_2} + \dots$ (diminui). Para dois: $R_{eq} = \dfrac{R_1 R_2}{R_1 + R_2}$.
- Se um ramo queima, **os outros continuam** (tomadas da casa).


## Conteúdo de quadro · Quadro 2 · Circuito misto e casa

## Resolvendo um circuito misto

**Estratégia:** troque cada parte por sua resistência equivalente, ache a corrente total e "volte" calculando cada parte.

**Exemplo.** 4 Ω em série com (6 Ω ∥ 3 Ω), bateria de 12 V.

1. Paralelo: $R_p = \dfrac{6 \cdot 3}{6 + 3} = 2\ \Omega$
2. Total: $R_{eq} = 4 + 2 = 6\ \Omega$; $i = 12/6 = 2{,}0$ A
3. Tensões: no 4 Ω: $4 \cdot 2 = 8$ V; no paralelo: $2 \cdot 2 = 4$ V
4. Ramos: $i_6 = 4/6 \approx 0{,}67$ A; $i_3 = 4/3 \approx 1{,}33$ A (soma 2,0 A ✓)

**Instalação da casa:** os aparelhos ficam **em paralelo**, todos com a mesma tensão (127 V ou 220 V). Cada aparelho ligado **soma corrente** no circuito; o **disjuntor** desliga se a corrente total passar do limite.

**Atenção:** em série, $R_{eq}$ é maior que a maior; em paralelo, menor que a menor · confira se as correntes dos ramos somam a total.


## Dúvidas comuns dos alunos

**“Por que no paralelo a resistência equivalente diminui se estou colocando mais resistores?”** Cada resistor novo abre mais um caminho para a corrente. Mais caminhos, mais fácil passar: a resistência total cai (como abrir mais caixas num supermercado).

**“Em série, a primeira lâmpada brilha mais porque recebe a corrente primeiro?”** Não. A corrente é a mesma em todo o caminho. Lâmpadas iguais em série brilham igual.

**“Por que as tomadas de casa são em paralelo?”** Para cada aparelho receber a tensão completa e funcionar independente dos outros.

**“Benjamim ("T") com muitos aparelhos é perigoso?”** Sim: os aparelhos ficam em paralelo e as correntes se somam no mesmo fio e tomada, que podem esquentar.

**“Como saber se está em série ou paralelo num desenho confuso?”** Siga a corrente: se ela não tem escolha, é série; se ela se divide entre pontos comuns, é paralelo.

## Exemplos extras

**Extra 1.** Resistores de 10, 20 e 30 Ω em série ligados a 12 V. Ache a corrente e a tensão em cada um.

*Resolução:* $R_{eq} = 60\ \Omega$; $i = 12/60 = 0{,}20$ A; $U_{10} = 2{,}0$ V, $U_{20} = 4{,}0$ V, $U_{30} = 6{,}0$ V (soma 12 V).

**Extra 2.** Resistores de 6 Ω e 12 Ω em paralelo, ligados a 12 V. Ache $R_{eq}$ e as correntes.

*Resolução:* $R_{eq} = \dfrac{6 \cdot 12}{18} = 4{,}0\ \Omega$; $i_6 = 12/6 = 2{,}0$ A; $i_{12} = 12/12 = 1{,}0$ A; total $3{,}0$ A $= 12/4$ ✓.

## Atividade experimental investigativa · Pisca-pisca ou tomada?

*Tempo:* 1 período em grupos de 4

**Pergunta investigativa**

O que acontece com o brilho das lâmpadas e com o circuito quando ligamos lâmpadas em série e em paralelo e quando uma delas é retirada?

**Hipóteses que costumam aparecer**

- "A primeira lâmpada brilha mais."
- "Em paralelo, cada lâmpada brilha menos porque divide a energia."
- "Tirar uma lâmpada apaga todas sempre."

**Materiais**

Suporte com 2 pilhas AA, 3 lâmpadas pequenas de lanterna (3 V) com soquete, ou 3 LEDs com resistor de 100 Ω cada, fios com garra jacaré, multímetro (opcional, escala de 200 mA).

**Segurança**

Só pilhas. Não ligue os fios da pilha diretamente um no outro (curto-circuito esquenta).

**Procedimento**

1. Ligue 1 lâmpada e observe o brilho (referência).
2. Ligue 2 e depois 3 lâmpadas **em série**. Compare o brilho. Retire uma: o que acontece?
3. Ligue 2 e depois 3 lâmpadas **em paralelo**. Compare. Retire uma.
4. Se houver multímetro, meça a corrente que sai da pilha em cada caso.

| Montagem | Nº de lâmpadas | Brilho (comparado a 1 sozinha) | Ao tirar uma | Corrente da pilha (mA) |
|---|---|---|---|---|
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |

**Análise dos dados**

1. Em série, o brilho aumenta ou diminui com mais lâmpadas? Por quê?
2. Em paralelo, o brilho de cada uma mudou? E a corrente da pilha?
3. Qual montagem gasta a pilha mais rápido?
4. Qual montagem é a da sua casa? E a de um pisca-pisca antigo?

**O que se espera encontrar**

Em série, mais lâmpadas → brilho menor (R total aumenta, corrente cai) e tirar uma apaga todas. Em paralelo, cada lâmpada mantém praticamente o brilho de uma sozinha, a corrente da pilha aumenta (soma dos ramos) e tirar uma não apaga as outras. Pilhas reais perdem um pouco de tensão com corrente alta.

**Retomada dos conceitos**

- **Série:** mesma corrente, tensões somam, $R_{eq}$ maior.
- **Paralelo:** mesma tensão, correntes somam, $R_{eq}$ menor.
- **Casa** em paralelo; **disjuntor** e corrente total.

**Sem laboratório**

Use a simulação de circuitos: monte série, paralelo e misto com as mesmas lâmpadas, registre brilho e correntes e preveja o que acontece ao queimar uma lâmpada antes de testar.

## Sem projetor (plano B)

Desenhe os dois circuitos (Quadro 1) e faça a turma "ser" a corrente: pergunte em cada ponto se ela tem escolha de caminho. Resolva o misto do Quadro 2 passo a passo.

## Pergunta de saída

"Por que, quando uma lâmpada da sua casa queima, as outras continuam acesas?" (Estão em paralelo: cada uma tem seu ramo.)

---
```
EEEFM Jesus Cristo Rei
Disciplina: Física  Turma: ________  Data: ___/___/____
Professor(a): Gustavo  Aluno(a): ________________________
```

# Lista de exercícios · Circuitos em série, paralelo e misto

Habilidades: EM13CNT103FIS/ES · EM13CNT107 (3ª série · Integral · 2º tri)

**1.** Em uma associação em série, todos os resistores têm a mesma:

A) tensão.  
B) corrente.  
C) potência sempre.  
D) resistência sempre.  
E) cor.  

**2.** Em uma associação em paralelo, todos os resistores têm a mesma:

A) corrente.  
B) tensão.  
C) resistência sempre.  
D) potência sempre.  
E) carga.  

**3.** Resistores de 5 Ω, 10 Ω e 15 Ω em série têm resistência equivalente:

A) 30 Ω.  
B) 10 Ω.  
C) 2,7 Ω.  
D) 15 Ω.  
E) 5 Ω.  

**4.** Dois resistores de 12 Ω em paralelo equivalem a:

A) 24 Ω.  
B) 12 Ω.  
C) 6 Ω.  
D) 3 Ω.  
E) 144 Ω.  

**5.** Num pisca-pisca com lâmpadas em série, se uma queima:

A) só ela apaga.  
B) todas apagam.  
C) as outras brilham mais.  
D) nada muda.  
E) a corrente aumenta.  

**6.** Ligando mais aparelhos num benjamim, a corrente total na tomada:

A) diminui.  
B) aumenta.  
C) não muda.  
D) zera.  
E) fica negativa.  

**7.** Curto-circuito é:

A) uma lâmpada queimada.  
B) um caminho de resistência quase nula, com corrente muito alta.  
C) um fio cortado.  
D) uma tomada desligada.  
E) um disjuntor desligado.  

**8.** Um resistor de 2 Ω está em série com um par em paralelo de 4 Ω e 4 Ω, ligados a 12 V.

a) Qual a resistência equivalente?

b) Qual a corrente total e a corrente em cada resistor de 4 Ω?

_Espaço para a resolução._

**9.** Três lâmpadas iguais (10 Ω cada) estão em paralelo numa bateria de 12 V. Calcule a corrente em cada lâmpada e a corrente total. O que acontece com a corrente total se uma queimar?

_Espaço para a resolução._

**10.** Explique por que a instalação elétrica de uma casa é feita em paralelo, e não em série.

_Espaço para a resolução._

---

# Gabarito e resolução · Circuitos em série, paralelo e misto

**1.** **B.** Um único caminho.

**2.** **B.** Ligados entre os mesmos dois pontos.

**3.** **A.** Soma.

**4.** **C.** R/2.

**5.** **B.** O circuito abre.

**6.** **B.** Mais ramos em paralelo.

**7.** **B.** O disjuntor deve desligar.

**8.** a) Paralelo: 4/2 = 2 Ω; total: 2 + 2 = 4 Ω.

b) $i = 12/4 = 3{,}0$ A; o paralelo divide igualmente: 1,5 A em cada.

**Critérios:** a) 50%; b) 50%.

**9.** Cada uma: $12/10 = 1{,}2$ A. Total: 3,6 A. Se uma queimar, as outras continuam com 1,2 A cada; o total cai para 2,4 A.

**Critérios:** correntes (60%); efeito da queima (40%).

**10.** Em paralelo, cada aparelho recebe a tensão da rede (127 V ou 220 V) e funciona de modo independente: desligar ou queimar um não afeta os outros. Em série, a tensão se dividiria entre os aparelhos e, se um fosse desligado, todos parariam.

**Critérios:** mesma tensão (50%); independência (50%).
