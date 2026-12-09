"""
Conteúdo do guia do professor da 3ª série (ver docs/ia/05-materiais.md, seção "Guia do professor").
GUIAS[slug] = dict(QUADROS=[(título, texto)], OBJETIVO, PRE_REQUISITOS, NOTAS, DUVIDAS=[(pergunta, resposta)],
                   EXEMPLOS_EXTRA=[(enunciado, resolução)], EXPERIMENTO=dict(...), PLANO_B, SAIDA)
Os campos aqui substituem os de mesmo nome na fonte da aula. Contas conferidas rodando o cálculo.
"""
from desenhos_quadro import *

GUIAS = {}

# ======================================================================= Eletrostática
D_ATOMO = d('0 0 330 110',
    c(60, 50, 14) + t(60, 55, '+ +') + p('M60 50m-40 0a40 26 0 1 0 80 0a40 26 0 1 0 -80 0') + c(20, 50, 6, '') + c(100, 50, 6, '')
    + t(60, 100, 'neutro: prótons = elétrons')
    + c(220, 50, 14) + t(220, 55, '+ +') + p('M220 50m-40 0a40 26 0 1 0 80 0a40 26 0 1 0 -80 0') + c(180, 50, 6) + c(260, 50, 6) + c(220, 24, 6)
    + t(220, 100, 'ganhou elétron: fica −'), 330)
D_COND = d('0 0 330 110',
    p('M20 20h130v40H20z') + ''.join(c(35 + 28 * k, 40, 5) for k in range(5)) + s(40, 75, 130, 75) + t(85, 95, 'metal: elétrons livres andam')
    + p('M180 20h130v40H180z') + ''.join(c(195 + 28 * k, 40, 5) for k in range(5)) + t(245, 95, 'plástico: elétrons presos'), 330)

GUIAS['carga-condutores-isolantes'] = dict(
 OBJETIVO="Explicar o que é um corpo eletrizado (elétrons a mais ou a menos), usar $Q = n\\,e$ e diferenciar condutores de isolantes.",
 PRE_REQUISITOS="Modelo de átomo com núcleo e elétrons (Química, 1ª série) e notação científica.",
 QUADROS=[
  ("Quadro 1 · Carga elétrica", r"""
## Carga elétrica

**Toda matéria é feita de átomos:** no **núcleo** ficam os **prótons** (carga positiva) e os nêutrons (sem carga); em volta ficam os **elétrons** (carga negativa).
""" + D_ATOMO + r"""
- **Corpo neutro:** número de prótons = número de elétrons.
- **Corpo eletrizado:** **ganhou** elétrons (fica **negativo**) ou **perdeu** elétrons (fica **positivo**). Os prótons não saem do núcleo.
- **Sinais iguais se repelem; sinais opostos se atraem.**

**Quantização:** a carga vem em "pacotes" do tamanho da carga do elétron.

$$Q = n \cdot e \qquad e = 1{,}6 \times 10^{-19}\ \text{C}$$

- $Q$: carga, em coulomb (C); $n$: número de elétrons a mais ou a menos; $e$: carga elementar.
- Prefixos: $1\ \mu\text{C} = 10^{-6}$ C; $1\ \text{nC} = 10^{-9}$ C.

**Conservação:** a carga total de um sistema isolado não muda; ela só passa de um corpo para outro.
"""),
  ("Quadro 2 · Condutores e isolantes", r"""
## Condutores e isolantes
""" + D_COND + r"""
- **Condutores:** têm elétrons livres, que se movem com facilidade. Ex.: metais, grafite, corpo humano, água com sais.
- **Isolantes:** os elétrons ficam presos aos átomos. Ex.: plástico, borracha, vidro, madeira seca, ar seco.
- Num condutor, a carga extra se espalha pela **superfície**; num isolante, fica onde foi colocada.

**Choque na maçaneta:** andando no tapete, o corpo ganha elétrons por atrito. Ao chegar perto do metal (condutor), a carga escoa de uma vez: faísca.

**Exemplo.** Uma pessoa fica com $Q = -3{,}2\ \mu\text{C}$. Quantos elétrons a mais?

1. $3{,}2\ \mu\text{C} = 3{,}2 \times 10^{-6}$ C
2. $n = Q/e = 3{,}2 \times 10^{-6} / 1{,}6 \times 10^{-19} = 2 \times 10^{13}$ elétrons

**Atenção:** quem se move são os elétrons, nunca os prótons · "neutro" não quer dizer "sem cargas".
""")],
 DUVIDAS=[
  ("Se o corpo ficou positivo, ele ganhou prótons?", "Não. Os prótons estão presos no núcleo. Ele ficou positivo porque **perdeu elétrons**."),
  ("Um corpo neutro não tem carga nenhuma?", "Tem muitas cargas, mas em quantidades iguais: os efeitos se cancelam. Por isso um corpo neutro ainda pode ser atraído (próxima aula)."),
  ("Por que $1{,}6 \\times 10^{-19}$? É um número muito pequeno.", "É a carga de um único elétron. Um coulomb é uma carga enorme: precisa de cerca de $6 \\times 10^{18}$ elétrons."),
  ("Por que levo choque no carro ou na maçaneta só em dias secos?", "O ar úmido conduz um pouco e descarrega o corpo aos poucos. No ar seco a carga se acumula até escoar de uma vez."),
  ("A água conduz eletricidade?", "A água com sais dissolvidos (torneira, suor, mar) conduz. Água muito pura conduz pouquíssimo. Na prática, trate água como condutora."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um objeto perde $5{,}0 \\times 10^{12}$ elétrons. Qual a sua carga?",
   "$Q = n\\,e = 5{,}0 \\times 10^{12} \\cdot 1{,}6 \\times 10^{-19} = 8{,}0 \\times 10^{-7}$ C $= +0{,}80\\ \\mu$C (positiva, porque perdeu elétrons)."),
  ("Uma esfera neutra recebe $2{,}0 \\times 10^{10}$ elétrons e depois perde $5{,}0 \\times 10^{9}$. Qual a carga final?",
   "Sobram $1{,}5 \\times 10^{10}$ elétrons a mais: $Q = -1{,}5 \\times 10^{10} \\cdot 1{,}6 \\times 10^{-19} = -2{,}4 \\times 10^{-9}$ C $= -2{,}4$ nC."),
 ],
 EXPERIMENTO=dict(
  titulo="Quem conduz?",
  tempo="1 período em grupos de 4 (20 min de testes, 20 de análise, 10 de conclusão)",
  pergunta="Quais materiais do dia a dia deixam a corrente passar? Existe algo em comum entre eles?",
  hipoteses="- \"Tudo que é duro conduz.\"\n- \"Só metal conduz.\"\n- \"Água sempre conduz.\"\n\nRegistre as hipóteses antes dos testes.",
  materiais="Por grupo: 2 pilhas AA num suporte (ou uma bateria de 9 V), 1 LED, 3 fios com garra jacaré (ou fios descascados e fita), objetos para testar: clipe, moeda, papel-alumínio, grafite de lapiseira, borracha, régua de plástico, lápis de madeira, papel, um copo com água da torneira e outro com água com bastante sal.",
  seguranca="Use **só pilhas**. Nunca ligue nada à tomada. Não coloque a bateria de 9 V na boca. Na água, mergulhe só as pontas dos fios, sem encostar uma na outra.",
  procedimento="1. Monte o testador: pilha → fio → LED → fio solto (ponta A); outro fio da pilha → ponta B.\n2. Encoste A em B: o LED deve acender (se não acender, inverta o LED).\n3. Encoste A e B em cada material, a cerca de 2 cm uma da outra.\n4. Anote se o LED acende e se o brilho é forte, fraco ou nenhum.",
  tabela=(["Material", "LED acende?", "Brilho (forte/fraco/nada)", "Condutor ou isolante?"], 10),
  analise="1. Separe os materiais em dois grupos. O que os condutores têm em comum?\n2. A grafite é metal? Por que conduz?\n3. Compare água da torneira e água com sal. O que o sal mudou?\n4. Qual hipótese da turma foi derrubada pelos dados?\n5. Por que fios elétricos têm cobre por dentro e plástico por fora?",
  esperado="Metais acendem o LED com brilho forte; grafite também conduz (tem elétrons livres, mas não é metal). Plástico, borracha, madeira e papel não acendem. A água com sal costuma dar brilho fraco ou visível; a da torneira, quase nada com pilhas comuns: o sal fornece cargas móveis (íons).",
  retomada="- **Condutores** têm cargas livres para se mover; **isolantes**, não.\n- A ideia de carga livre explica o choque na maçaneta (metal) e o uso de cabos encapados.\n- Na eletrodinâmica, essa diferença vira a **resistência elétrica**.",
  sem_laboratorio="Use a simulação de condutor e isolante da aula: coloque carga extra em cada barra e descreva o que acontece. Depois classifique a lista de materiais da tabela com base no que a turma conhece do dia a dia e discuta casos difíceis (grafite, água, corpo humano).",
 ),
 PLANO_B="Desenhe no quadro o átomo neutro e o eletrizado (Quadro 1) e faça o teste do canudo: esfregue um canudo plástico no cabelo seco e aproxime de papel picado. Pergunte: o canudo ganhou ou perdeu elétrons?",
 SAIDA="\"Uma régua ficou positiva depois de esfregada num pano. Ela ganhou prótons?\" (Resposta esperada: não; perdeu elétrons para o pano.)",
)

D_ATRITO = d('0 0 330 90',
    p('M20 20h80v40H20z') + t(60, 45, 'lã') + ''.join(c(32 + 20 * k, 72, 6, '+') for k in range(3))
    + s(110, 40, 160, 40) + t(135, 30, 'elétrons')
    + p('M200 40a50 30 0 1 0 100 0a50 30 0 1 0 -100 0') + t(250, 45, 'balão') + ''.join(c(222 + 20 * k, 80, 6, '−') for k in range(3)), 330)
D_INDUCAO = d('0 0 340 100',
    ''.join(c(45 + 110 * k, 50, 22) for k in range(3))
    + p('M2 20h14v60H2z') + t(9, 15, '+') + c(30, 50, 5, '−') + c(60, 50, 5, '+') + t(45, 95, '1. aproxima')
    + p('M112 20h14v60h-14z') + c(140, 50, 5, '−') + l(170, 55, 170, 80) + l(160, 80, 180, 80) + l(164, 85, 176, 85) + t(155, 95, '2. liga à terra')
    + c(265, 42, 5, '−') + c(275, 58, 5, '−') + t(265, 95, '3. desliga e afasta'), 340)

GUIAS['processos-eletrizacao'] = dict(
 OBJETIVO="Descrever e prever o sinal das cargas nos três processos de eletrização (atrito, contato e indução) e explicar por que um corpo neutro é atraído.",
 PRE_REQUISITOS="Carga elétrica, condutores e isolantes (aula anterior).",
 QUADROS=[
  ("Quadro 1 · Atrito e contato", r"""
## Processos de eletrização

Eletrizar é fazer um corpo **ganhar ou perder elétrons**. A carga total sempre se conserva.

**1. Atrito:** dois materiais **diferentes** são esfregados e trocam elétrons. Ficam com cargas **iguais em valor e de sinais opostos**.
""" + D_ATRITO + r"""
- Quem fica com sinal + ou − depende do par de materiais (série triboelétrica).

**2. Contato:** um condutor eletrizado encosta em outro condutor. A carga se divide e os dois ficam com **o mesmo sinal**.

- Para esferas **iguais**: $Q_{final} = \dfrac{Q_A + Q_B}{2}$ (cada uma).

**Exemplo.** A $= +8\ \mu$C, B $= -2\ \mu$C, C neutra (esferas iguais). A toca B; depois B toca C.

1. A toca B: $(+8 - 2)/2 = +3\ \mu$C para cada.
2. B toca C: $(+3 + 0)/2 = +1{,}5\ \mu$C para cada.
3. Final: A $= +3$, B $= +1{,}5$, C $= +1{,}5\ \mu$C. Total $= +6$ (igual ao início).
"""),
  ("Quadro 2 · Indução e atração de neutros", r"""
## Indução (sem encostar)
""" + D_INDUCAO + r"""
1. Aproxime o **indutor** (carregado) do condutor neutro: as cargas do condutor se **separam** (polarização).
2. Ligue o condutor à **terra** (fio, dedo): elétrons sobem ou descem pela ligação.
3. **Desligue a terra** e só depois afaste o indutor.

**Resultado:** o induzido fica com carga de **sinal oposto** ao do indutor.

**Por que um corpo neutro é atraído?** O carregado polariza o neutro: o lado de sinal oposto fica **mais perto**, e a atração (perto) vence a repulsão (longe). Ex.: pente atrai papel picado; balão gruda na parede.

**Eletroscópio:** duas folhas metálicas que se abrem quando há carga por perto (repulsão entre cargas iguais).

**Atenção:** no atrito, sinais opostos; no contato, mesmo sinal; na indução, sinal oposto ao do indutor.
""")],
 DUVIDAS=[
  ("Esfregar dois pedaços do mesmo material eletriza?", "Quase nada. O atrito eletriza bem quando os materiais são diferentes, pois um prende elétrons com mais força que o outro."),
  ("No contato com esferas de tamanhos diferentes também divide ao meio?", "Não. A maior fica com mais carga. A divisão ao meio só vale para esferas iguais."),
  ("Na indução, por que tem que desligar a terra antes de afastar o bastão?", "Se afastar primeiro, os elétrons que vieram da terra voltam para ela e o condutor fica neutro de novo."),
  ("Se o papel picado é neutro, por que ele é atraído?", "Polarização: as cargas do papel se deslocam um pouco. O lado de sinal oposto fica mais perto do pente, e a força elétrica é maior quando a distância é menor."),
  ("Dá para eletrizar um metal segurando na mão?", "Por atrito, quase não: a carga escoa pelo corpo para a terra. Com cabo isolante, sim."),
 ],
 EXEMPLOS_EXTRA=[
  ("Duas esferas iguais, A com $-4\\ \\mu$C e B com $+10\\ \\mu$C, se tocam. Qual a carga final de cada uma? Quantos elétrons A perdeu?",
   "Cada uma: $(-4 + 10)/2 = +3\\ \\mu$C. A variou $+7\\ \\mu$C, então perdeu $n = 7 \\times 10^{-6}/1{,}6 \\times 10^{-19} \\approx 4{,}4 \\times 10^{13}$ elétrons."),
  ("A esfera A ($+12\\ \\mu$C) toca a B (neutra) e depois a C (neutra); todas iguais. Cargas finais?",
   "A com B: $+6$ e $+6$. A com C: $(+6 + 0)/2 = +3$ cada. Final: A $= +3$, B $= +6$, C $= +3\\ \\mu$C; total $+12$, conservado."),
 ],
 EXPERIMENTO=dict(
  titulo="Que par de materiais eletriza mais?",
  tempo="1 período em grupos de 4",
  pergunta="O material usado para esfregar muda a quantidade de carga no canudo? Como medir isso sem aparelho?",
  hipoteses="- \"Qualquer pano eletriza igual.\"\n- \"Quanto mais esfregar, mais carga.\"\n- \"Papel eletriza mais porque é áspero.\"",
  materiais="Canudos plásticos, pedaços de lã ou flanela, papel toalha, saco plástico, papel-alumínio picado ou papel picado bem fino (cerca de 5 mm), régua.",
  seguranca="Atividade segura. Evite fazer perto de equipamentos eletrônicos sensíveis.",
  procedimento="1. Espalhe 20 pedacinhos de papel sobre a mesa.\n2. Esfregue o canudo 10 vezes com o primeiro material.\n3. Aproxime o canudo a 2 cm dos papeizinhos por 3 s e conte quantos subiram.\n4. Descarregue o canudo (passe a mão nele), repita 3 vezes e faça a média.\n5. Repita com os outros materiais e depois com 20 esfregadas.",
  tabela=(["Material", "Esfregadas", "Papéis (1ª)", "Papéis (2ª)", "Papéis (3ª)", "Média"], 6),
  analise="1. Qual material deixou o canudo mais carregado? Como você sabe?\n2. Dobrar as esfregadas dobrou o número de papéis?\n3. Por que repetir 3 vezes?\n4. Por que os papéis, que são neutros, sobem?\n5. Em dias úmidos o resultado muda? Por quê?",
  esperado="A lã ou flanela costuma dar mais papéis que o papel toalha; o saco plástico (material parecido com o canudo) quase não eletriza. Mais esfregadas aumentam a carga até um limite. A variação entre tentativas é grande: por isso a média.",
  retomada="- **Atrito** entre materiais diferentes transfere elétrons.\n- **Polarização** explica a atração do papel neutro.\n- A **umidade** descarrega o canudo (o ar úmido conduz um pouco).",
  sem_laboratorio="Use a simulação de eletrização da aula: faça os três processos e registre, numa tabela, o sinal final de cada corpo. Depois responda: em qual processo os corpos terminam com sinais iguais?",
 ),
 PLANO_B="Faça o experimento do canudo com papel picado na frente da turma e desenhe os três processos (Quadros 1 e 2), pedindo para a turma prever o sinal final em cada etapa.",
 SAIDA="\"Esfreguei um balão no cabelo e ele ficou negativo. Com que sinal ficou o cabelo? Por quê?\" (Positivo: perdeu os elétrons que o balão ganhou.)",
)

D_COUL = d('0 0 330 80',
    c(80, 40, 14, '+') + c(250, 40, 14, '+') + s(64, 40, 24, 40) + s(266, 40, 306, 40) + t(165, 32, 'repulsão') + l(80, 66, 250, 66) + t(165, 78, 'd'), 330)
D_QUAD = d('0 0 330 100',
    eixos(30, 10, 280, 70, 'd', 'F') + p('M45 15Q70 70 140 74T300 79', 2.5) + t(60, 30, 'F', 'start') + t(120, 60, 'F/4', 'start') + t(200, 72, 'F/9', 'start'), 330)

GUIAS['lei-coulomb'] = dict(
 OBJETIVO="Calcular a força entre cargas pela Lei de Coulomb e prever como ela muda com a distância (inverso do quadrado).",
 PRE_REQUISITOS="Carga elétrica, notação científica e prefixos (µ, n).",
 QUADROS=[
  ("Quadro 1 · Lei de Coulomb", r"""
## Lei de Coulomb

Duas cargas puntiformes se atraem ou se repelem com uma força que depende das cargas e da distância.
""" + D_COUL + r"""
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
"""),
  ("Quadro 2 · Inverso do quadrado", r"""
## Como a força muda com a distância
""" + D_QUAD + r"""
A força é **inversamente proporcional ao quadrado** da distância:

| distância | força |
|---|---|
| $d \times 2$ | $F \div 4$ |
| $d \times 3$ | $F \div 9$ |
| $d \div 2$ | $F \times 4$ |

Se uma das cargas dobra, a força dobra (é diretamente proporcional a cada carga).

**Coulomb e gravitação:** mesma forma matemática ($1/d^2$). Diferenças: a força elétrica pode **atrair ou repelir** e é **muito mais forte** (no átomo de hidrogênio, cerca de $10^{39}$ vezes). Corpos grandes quase não mostram força elétrica porque são praticamente neutros.

**Atenção:** eleve a distância **ao quadrado** · use o módulo das cargas e decida atração ou repulsão pelos sinais.
""")],
 DUVIDAS=[
  ("A carga maior faz mais força na menor do que a menor faz na maior?", "Não. Pela 3ª lei de Newton, as forças têm o mesmo módulo e sentidos opostos."),
  ("Por que $d^2$ e não $d$?", "O efeito da carga se espalha em todas as direções, por uma esfera cuja área cresce com $d^2$. É a mesma ideia da luz de uma lâmpada, que enfraquece com o quadrado da distância."),
  ("Coloco o sinal negativo das cargas na conta?", "Use o módulo para calcular o valor da força. O sinal serve só para decidir se é atração ou repulsão."),
  ("Se a força elétrica é tão forte, por que não sinto o celular me puxando?", "Os objetos do dia a dia são praticamente neutros: as cargas positivas e negativas se cancelam."),
  ("Por que $k$ vale $9 \\times 10^9$?", "Porque o coulomb é uma carga enorme. Duas cargas de 1 C a 1 m se empurrariam com $9 \\times 10^9$ N; na prática lidamos com µC e nC."),
 ],
 EXEMPLOS_EXTRA=[
  ("Cargas de $+4\\ \\mu$C e $-5\\ \\mu$C estão a 20 cm. Calcule a força e diga se é atração ou repulsão.",
   "$F = 9 \\times 10^9 \\cdot \\dfrac{4 \\times 10^{-6} \\cdot 5 \\times 10^{-6}}{0{,}20^2} = 4{,}5$ N, **atração** (sinais opostos)."),
  ("Duas cargas a 10 cm se repelem com 1,8 N. Qual a força se a distância passar para 30 cm?",
   "A distância triplica, a força cai $3^2 = 9$ vezes: $1{,}8/9 = 0{,}20$ N."),
 ],
 EXPERIMENTO=dict(
  titulo="Quanto mais perto, mais forte?",
  tempo="1 período em grupos de 4",
  pergunta="Como o desvio de um pêndulo leve depende da distância até um canudo carregado?",
  hipoteses="- \"O desvio diminui pela metade quando a distância dobra.\"\n- \"Não muda com a distância.\"\n- \"Muda muito mais perto do que longe.\"",
  materiais="Bolinha de papel-alumínio (cerca de 1 cm) pendurada por linha de costura de 30 cm num suporte (lápis preso entre livros), canudo plástico, flanela, régua, folha quadriculada colada atrás do pêndulo para medir o desvio.",
  seguranca="Atividade segura.",
  procedimento="1. Encoste o canudo carregado na bolinha uma vez (ela fica com carga de mesmo sinal) e recarregue o canudo.\n2. Segure o canudo na altura da bolinha a 10 cm do ponto onde ela pende parada.\n3. Meça na folha quadriculada o desvio horizontal da bolinha.\n4. Repita a 8, 6, 4 e 3 cm, recarregando o canudo a cada medida (10 esfregadas).",
  tabela=(["Distância canudo–bolinha (cm)", "Desvio 1 (mm)", "Desvio 2 (mm)", "Média (mm)"], 5),
  analise="1. Faça o gráfico desvio × distância. É uma reta?\n2. Quando a distância cai pela metade, o desvio dobra, mais que dobra ou menos?\n3. Que fatores atrapalham a medida (carga que escapa, mão tremendo)?\n4. O resultado combina com $F \\propto 1/d^2$?",
  esperado="O desvio cresce bem mais que proporcionalmente ao aproximar: ao reduzir a distância à metade, costuma mais que dobrar. O gráfico é uma curva que sobe rápido perto do canudo, compatível qualitativamente com o inverso do quadrado (a medida é imprecisa: a carga muda a cada recarga).",
  retomada="- **Lei de Coulomb:** a força depende de $1/d^2$.\n- **Repulsão** entre cargas de mesmo sinal (a bolinha foi carregada por contato).\n- **Limites da medida:** carga variável, umidade, erro de leitura.",
  sem_laboratorio="Use a simulação de Coulomb da aula: registre o valor da força para d = 1, 2, 3 e 4 (unidades da simulação), calcule $F \\cdot d^2$ em cada caso e verifique que fica constante.",
 ),
 PLANO_B="Monte no quadro a tabela distância × força (Quadro 2) a partir de $F = 0{,}60$ N em 30 cm e peça à turma para completar 60 cm, 90 cm e 15 cm antes de conferir.",
 SAIDA="\"Se eu aproximar duas cargas até a metade da distância, a força fica quantas vezes maior?\" (4 vezes.)",
)

D_CAMPO = d('0 0 340 100',
    c(60, 50, 12, '+') + ''.join(s(60 + 16 * math.cos(a), 50 + 16 * math.sin(a), 60 + 42 * math.cos(a), 50 + 42 * math.sin(a)) for a in [k * math.pi / 4 for k in range(8)])
    + c(200, 50, 12, '−') + ''.join(s(200 + 42 * math.cos(a), 50 + 42 * math.sin(a), 200 + 16 * math.cos(a), 50 + 16 * math.sin(a)) for a in [k * math.pi / 4 for k in range(8)])
    + p('M270 15h8v70h-8z') + p('M326 15h8v70h-8z') + ''.join(s(282, 25 + 15 * k, 322, 25 + 15 * k) for k in range(5)) + t(274, 10, '+') + t(330, 10, '−'), 340)

GUIAS['campo-eletrico'] = dict(
 OBJETIVO="Entender o campo elétrico como propriedade do espaço em volta de uma carga, calcular $E$ de uma carga puntiforme e a força $F = qE$, e ler linhas de campo.",
 PRE_REQUISITOS="Lei de Coulomb.",
 QUADROS=[
  ("Quadro 1 · Campo elétrico", r"""
## Campo elétrico

Toda carga cria em volta de si um **campo elétrico**: uma região onde outra carga sente força. O campo existe mesmo sem carga de prova.

$$\vec E = \frac{\vec F}{q} \qquad \Rightarrow \qquad F = |q|\,E$$

- $E$: intensidade do campo, em newton por coulomb (N/C); $q$: carga colocada no ponto (C); $F$: força (N)
- Carga **positiva**: força no **mesmo sentido** de $\vec E$. Carga **negativa**: força em **sentido oposto**.

**Campo de uma carga puntiforme $Q$:**

$$E = k\,\frac{|Q|}{d^2} \qquad k = 9{,}0 \times 10^9\ \text{N·m}^2/\text{C}^2$$

- $\vec E$ aponta **para fora** de uma carga positiva e **para dentro** de uma carga negativa.

**Exemplo.** $Q = 4\ \mu$C; ponto a 20 cm.

1. $E = 9 \times 10^9 \cdot \dfrac{4 \times 10^{-6}}{0{,}20^2} = 9{,}0 \times 10^5$ N/C, para fora de $Q$.
2. Carga de $-2$ nC nesse ponto: $F = 2 \times 10^{-9} \cdot 9{,}0 \times 10^5 = 1{,}8 \times 10^{-3}$ N, **para $Q$** (é negativa).
"""),
  ("Quadro 2 · Linhas de campo", r"""
## Linhas de campo
""" + D_CAMPO + r"""
- Saem das cargas **positivas** e chegam às **negativas**.
- Onde estão **mais juntas**, o campo é **mais forte**.
- Em cada ponto, $\vec E$ é tangente à linha. Linhas **nunca se cruzam**.
- Linhas **não são trajetórias**: mostram para onde a força apontaria numa carga positiva.

**Placas paralelas** com cargas opostas: linhas retas, paralelas e igualmente espaçadas → **campo uniforme** (mesmo valor e direção em todo o espaço entre elas).

**Blindagem eletrostática:** dentro de um condutor fechado o campo é nulo. Por isso o carro é um bom abrigo numa tempestade e o celular perde o sinal no elevador.

**Atenção:** $E$ não depende da carga de prova; $F$ depende · converta µC e cm para C e m.
""")],
 DUVIDAS=[
  ("Se eu tirar a carga de prova, o campo some?", "Não. O campo é criado por $Q$ e existe no espaço. A carga de prova só serve para revelar e medir o campo."),
  ("Por que dividir a força pela carga?", "Para ter uma grandeza que não depende de quem está sendo testado. Cargas diferentes sentem forças diferentes, mas $F/q$ é o mesmo no mesmo ponto."),
  ("A carga segue a linha de campo?", "Não necessariamente. A força aponta ao longo da linha, mas a trajetória depende também da velocidade que a carga já tinha."),
  ("Qual a diferença entre a fórmula do campo e a de Coulomb?", "Coulomb dá a força entre duas cargas. O campo usa só a carga que o cria: $E = k|Q|/d^2$. Multiplicando por $q$, volta-se a Coulomb."),
  ("Por que o celular perde o sinal no elevador?", "A caixa metálica funciona como blindagem (gaiola de Faraday): as ondas de rádio quase não entram."),
 ],
 EXEMPLOS_EXTRA=[
  ("Calcule o campo a 30 cm de uma carga de $-6\\ \\mu$C e diga o sentido.",
   "$E = 9 \\times 10^9 \\cdot 6 \\times 10^{-6}/0{,}30^2 = 6{,}0 \\times 10^5$ N/C, apontando **para a carga** (ela é negativa)."),
  ("Um elétron está num campo uniforme de $1{,}0 \\times 10^4$ N/C. Calcule a força e a aceleração ($m = 9{,}1 \\times 10^{-31}$ kg).",
   "$F = 1{,}6 \\times 10^{-19} \\cdot 1{,}0 \\times 10^4 = 1{,}6 \\times 10^{-15}$ N, oposta ao campo. $a = F/m \\approx 1{,}8 \\times 10^{15}$ m/s²: enorme, porque a massa é minúscula."),
 ],
 EXPERIMENTO=dict(
  titulo="A gaiola de Faraday do celular",
  tempo="1 período em grupos de 4 (um celular por grupo, emprestado com autorização)",
  pergunta="Que tipo de invólucro impede um celular de receber uma chamada? O que eles têm em comum?",
  hipoteses="- \"Qualquer coisa grossa bloqueia.\"\n- \"Só metal bloqueia.\"\n- \"Nada bloqueia o sinal do celular.\"",
  materiais="Um celular por grupo (de alguém da equipe, com autorização), outro celular para ligar, saco plástico, caixa de papelão, papel-alumínio, panela com tampa (ou lata de biscoito metálica), pote de plástico com tampa.",
  seguranca="Não use micro-ondas como gaiola. Devolva os celulares aos donos ao fim. Não molhe os aparelhos.",
  procedimento="1. Confira que o celular recebe chamadas sem nada em volta.\n2. Coloque-o dentro de cada invólucro, bem fechado, e ligue para ele.\n3. Anote se tocou e quantas barras de sinal havia antes de fechar.\n4. No papel-alumínio, teste 1 camada e depois 3 camadas, sem frestas.",
  tabela=(["Invólucro", "Material", "Fechado sem frestas?", "Recebeu a chamada?"], 7),
  analise="1. Quais invólucros bloquearam? Que material eles têm?\n2. O papel-alumínio com frestas bloqueou? O que isso indica?\n3. Por que o plástico grosso não bloqueia e o alumínio fino bloqueia?\n4. Relacione com o carro numa tempestade e com o elevador.",
  esperado="Plástico e papelão não bloqueiam. A lata ou panela metálica fechada costuma bloquear; o papel-alumínio bloqueia quando envolve sem frestas (com frestas, o sinal entra). O que importa é ser condutor e fechado, não a espessura.",
  retomada="- **Blindagem eletrostática:** cargas livres do condutor se rearranjam e anulam o campo dentro.\n- **Condutores x isolantes** (aula 1).\n- As ondas do celular são **ondas eletromagnéticas** (campos elétricos e magnéticos), assunto da 2ª série.",
  sem_laboratorio="Use a simulação de campo elétrico: com carga de prova positiva e negativa, registre o sentido da força em 4 pontos e compare com o desenho das linhas. Discuta o caso do elevador e do carro a partir da ideia de blindagem.",
 ),
 PLANO_B="Desenhe as linhas de uma carga positiva, de uma negativa e de placas paralelas (Quadro 2) e pergunte, ponto a ponto, para onde iria uma carga positiva e uma negativa.",
 SAIDA="\"Num ponto, o campo aponta para a direita. Para onde vai a força num elétron colocado ali?\" (Para a esquerda.)",
)

# ======================================================================= Eletrodinâmica
D_POT = d('0 0 330 100',
    p('M20 20h10v60H20z') + t(25, 15, '+') + p('M300 20h10v60h-10z') + t(305, 15, '−') + ''.join(s(34, 30 + 20 * k, 296, 30 + 20 * k, 1.5) for k in range(3))
    + ''.join(l(90 + 70 * k, 20, 90 + 70 * k, 80, 1.5, '4 4') for k in range(3)) + t(90, 96, '9 V') + t(160, 96, '6 V') + t(230, 96, '3 V'), 330)
D_RAIO = d('0 0 330 120',
    p('M40 40a20 20 0 0 1 30-18a25 25 0 0 1 46 4a18 18 0 0 1 10 30H44a16 16 0 0 1-4-16z') + ''.join(t(60 + 18 * k, 52, '−') for k in range(4))
    + p('M86 58l-10 22h10l-10 24', 2.5) + l(10, 110, 320, 110, 2) + ''.join(t(50 + 20 * k, 106, '+') for k in range(4))
    + p('M230 110V60h40v50') + l(250, 60, 250, 30, 2.5) + p('M246 34l4-10 4 10z', 2, '#111') + p('M270 70h30v40', 1.5) + t(300, 50, 'para-raios', 'end'), 330)

GUIAS['potencial-descargas-atmosfericas'] = dict(
 OBJETIVO="Interpretar potencial e diferença de potencial (tensão) como energia por carga, calcular $W = qU$ e $U = Ed$, e explicar raios e para-raios.",
 PRE_REQUISITOS="Campo elétrico; energia potencial gravitacional (1ª série) como analogia.",
 QUADROS=[
  ("Quadro 1 · Potencial e tensão", r"""
## Potencial elétrico e tensão

**Analogia:** uma bola no alto tem energia potencial gravitacional; uma carga num campo elétrico tem **energia potencial elétrica**.

**Potencial elétrico** ($V$): energia potencial por unidade de carga num ponto.

$$V = \frac{E_p}{q} \qquad \text{unidade: volt (V)} = \text{J/C}$$

- Carga puntiforme: $V = k\,\dfrac{Q}{d}$ (com o sinal de $Q$; potencial é escalar, sem direção).

**Diferença de potencial (ddp) ou tensão:** $U = V_A - V_B$. É a "ladeira" que faz as cargas andarem.

$$W = q\,U \qquad\qquad U = E \cdot d \ \ (\text{campo uniforme})$$

- $W$: trabalho da força elétrica (J); $q$: carga (C); $E$: campo (V/m = N/C); $d$: distância ao longo do campo (m)
""" + D_POT + r"""
- **Equipotenciais** (tracejado): pontos de mesmo potencial; mover uma carga sobre elas não exige trabalho.
- Valores comuns: pilha 1,5 V · bateria de carro 12 V · tomada 127 V ou 220 V.

**Exemplo.** Carga de 2 µC atravessa 12 V: $W = 2 \times 10^{-6} \cdot 12 = 2{,}4 \times 10^{-5}$ J.
"""),
  ("Quadro 2 · Raios e para-raios", r"""
## Descargas atmosféricas
""" + D_RAIO + r"""
- Nas nuvens de tempestade, choques entre gelo e granizo **separam cargas**; em geral a base da nuvem fica **negativa** e o solo, por indução, **positivo**.
- O ar é isolante até cerca de **3 milhões de V/m**. Acima disso, ele conduz: é o **raio**.
- O Brasil é o país com mais raios no mundo: cerca de 78 milhões por ano (ELAT/INPE).

**Poder das pontas:** num condutor carregado, o campo é mais intenso nas **pontas**. O **para-raios** é uma ponta metálica no alto, ligada à **terra** por um cabo: oferece um caminho seguro para a descarga.

**Segurança em tempestade:** fique em casa ou dentro de carro fechado; evite campo aberto, árvores isoladas, piscinas, rios e mar, e objetos metálicos compridos.

**Atenção:** tensão é diferença de potencial, medida **entre dois pontos** · volt = joule por coulomb.
""")],
 DUVIDAS=[
  ("Qual a diferença entre potencial e tensão?", "Potencial é de um ponto (em relação a uma referência); tensão é a **diferença** entre dois pontos. Na prática, o que importa e o que o voltímetro mede é a tensão."),
  ("Se a pilha tem 1,5 V e a tomada 127 V, a tomada dá mais choque por isso?", "Sim, a tensão maior empurra mais corrente pelo corpo, e é a corrente que causa o dano. Por isso pilhas não dão choque perceptível."),
  ("Passarinho no fio de alta tensão não leva choque. Por quê?", "Os dois pés estão no mesmo fio, praticamente no mesmo potencial: a tensão entre eles é quase zero e quase não passa corrente pelo corpo."),
  ("O para-raios atrai raios?", "Ele não cria o raio; oferece um caminho preferencial e seguro para a terra quando a descarga acontece por perto, protegendo a construção."),
  ("Dentro do carro é seguro porque o pneu isola?", "Não é o pneu. É a carroceria metálica fechada (blindagem): a corrente passa pela lataria e vai ao solo."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma carga de $3{,}0\\ \\mu$C vai de um ponto a 100 V para outro a $-20$ V. Qual o trabalho da força elétrica?",
   "$U = 100 - (-20) = 120$ V; $W = qU = 3{,}0 \\times 10^{-6} \\cdot 120 = 3{,}6 \\times 10^{-4}$ J."),
  ("Qual o potencial a 30 cm de uma carga de $2{,}0\\ \\mu$C?",
   "$V = kQ/d = 9 \\times 10^9 \\cdot 2{,}0 \\times 10^{-6}/0{,}30 = 6{,}0 \\times 10^4$ V."),
 ],
 EXPERIMENTO=dict(
  titulo="Mapa de potencial no papel",
  tempo="1 período em grupos de 4",
  pergunta="Como a tensão varia ao longo de uma faixa de grafite ligada a uma bateria? Existem pontos com a mesma tensão?",
  hipoteses="- \"A tensão é a mesma em toda a faixa.\"\n- \"Cai de forma uniforme de um lado ao outro.\"\n- \"Só tem tensão nas pontas.\"",
  materiais="Folha sulfite, lápis 6B ou 8B (grafite macia), régua, bateria de 9 V, 2 clipes, fita adesiva, multímetro na escala de 20 V DC.",
  seguranca="Use só a bateria de 9 V. Não deixe os clipes se tocarem (curto-circuito esquenta a bateria).",
  procedimento="1. Pinte bem escuro um retângulo de 4 cm × 16 cm com o lápis (várias camadas).\n2. Prenda um clipe em cada ponta curta e ligue à bateria.\n3. Encoste a ponta preta do multímetro no clipe do −. Com a ponta vermelha, meça a tensão a cada 2 cm ao longo do comprimento.\n4. Meça também pontos na mesma distância, mas em lados diferentes da largura.",
  tabela=(["Distância ao clipe − (cm)", "Tensão (V)", "Tensão no outro lado da faixa (V)"], 9),
  analise="1. Faça o gráfico tensão × distância. Que forma tem?\n2. Pontos à mesma distância têm a mesma tensão? Desenhe as equipotenciais.\n3. Calcule a variação de tensão por centímetro. Que grandeza é essa?\n4. Por que pintar mais escuro muda a corrente, mas não a forma do gráfico?",
  esperado="A tensão cresce quase linearmente do clipe − ao clipe +. Pontos à mesma distância (atravessando a largura) têm tensões iguais: as equipotenciais são linhas perpendiculares ao comprimento. A inclinação do gráfico é o campo elétrico ($E = U/d$), em V/cm.",
  retomada="- **ddp** entre dois pontos; **equipotenciais**.\n- **Campo uniforme:** $U = E\\,d$.\n- A grafite é um condutor (aula 1) com resistência (próximas aulas).",
  sem_laboratorio="Use a simulação de potencial da aula: posicione o medidor em 6 pontos sobre uma linha reta, anote os valores e localize duas equipotenciais. Compare uma carga e um par de cargas opostas.",
 ),
 PLANO_B="Use a analogia da ladeira: desenhe uma rampa com bolinhas (gravidade) ao lado das placas com cargas (Quadro 1). Depois desenhe a nuvem e o para-raios (Quadro 2) e discuta as regras de segurança com exemplos do ES (praias, campos de futebol).",
 SAIDA="\"Por que o passarinho no fio não leva choque, mas uma pessoa encostando no fio e no chão leva?\" (Só há corrente quando há diferença de potencial entre dois pontos do corpo.)",
)

D_CORR = d('0 0 330 110',
    p('M40 20H290V90H40z', 3) + pilha(40, 55) + c(290, 55, 10) + l(283, 48, 297, 62) + l(297, 48, 283, 62)
    + s(120, 12, 200, 12) + t(160, 8, 'convencional: + → −', tam=11) + s(200, 104, 120, 104) + t(160, 100, 'elétrons: − → +', tam=11), 330)
D_IT = d('0 0 330 100', eixos(40, 10, 260, 70, 't (s)', 'i (A)') + p('M40 40H200V80', 2.5) + p('M40 40H200V80H40z', 0, '#ddd') + p('M40 40H200V80', 2.5) + t(120, 66, 'área = carga'), 330)

GUIAS['corrente-eletrica'] = dict(
 OBJETIVO="Definir corrente elétrica, calcular $i = \\Delta Q/\\Delta t$, distinguir sentido real e convencional e reconhecer os efeitos da corrente.",
 PRE_REQUISITOS="Carga elétrica, condutores e ddp.",
 QUADROS=[
  ("Quadro 1 · Corrente elétrica", r"""
## Corrente elétrica

**Corrente elétrica** é o movimento **ordenado** de cargas. Nos metais, quem anda são os **elétrons livres**.

Para haver corrente é preciso: uma **ddp** (pilha, tomada) e um **circuito fechado** (caminho sem interrupção).
""" + D_CORR + r"""
$$i = \frac{\Delta Q}{\Delta t} \qquad \Delta Q = n \cdot e$$

- $i$: corrente, em ampère (A) $=$ C/s; $\Delta Q$: carga que passa (C); $\Delta t$: tempo (s)
- $1\ \text{mA} = 10^{-3}$ A · $1\ \text{h} = 3\,600$ s

**Sentido real:** dos elétrons, do polo **−** para o **+** por fora da pilha. **Sentido convencional:** do **+** para o **−** (é o usado nos desenhos de circuito). Os dois descrevem a mesma corrente.

**Exemplo.** 2,0 A durante 1 h: $\Delta Q = 2{,}0 \cdot 3\,600 = 7\,200$ C; $n = 7\,200 / 1{,}6 \times 10^{-19} = 4{,}5 \times 10^{22}$ elétrons.
"""),
  ("Quadro 2 · Gráfico, velocidade e efeitos", r"""
## Mais sobre a corrente

**Gráfico $i \times t$:** a carga que passou é a **área** sob a curva.
""" + D_IT + r"""
**Os elétrons andam devagar** (menos de 1 mm/s no fio), mas o fio já está cheio deles: ao ligar, o "empurrão" (campo elétrico) se espalha quase à velocidade da luz e a lâmpada acende na hora.

**Efeitos da corrente:**

- **Térmico** (efeito Joule): chuveiro, ferro de passar.
- **Luminoso:** lâmpadas, LED.
- **Magnético:** motores, eletroímãs.
- **Químico:** carregar bateria, eletrólise.
- **Fisiológico:** choque elétrico (perigoso no corpo).

**Corrente contínua (CC):** sempre no mesmo sentido (pilha, bateria). **Corrente alternada (CA):** muda de sentido (tomada, 60 vezes por segundo no Brasil).

**Atenção:** corrente não "se gasta" na lâmpada: a mesma corrente que entra, sai · converta horas e minutos para segundos.
""")],
 DUVIDAS=[
  ("Se os elétrons andam tão devagar, por que a luz acende na hora?", "Porque o fio já está cheio de elétrons. Ao ligar, todos começam a andar quase ao mesmo tempo, como água num cano cheio: abriu a torneira, sai água na hora."),
  ("A corrente é gasta pela lâmpada?", "Não. A corrente que entra é igual à que sai. O que a lâmpada transforma é a **energia** que as cargas carregam."),
  ("Por que usar o sentido convencional se ele está \"errado\"?", "Foi definido antes da descoberta do elétron. Como uma carga positiva andando num sentido equivale a uma negativa no sentido oposto, as contas dão o mesmo resultado."),
  ("O que mata no choque: a tensão ou a corrente?", "O dano vem da corrente que passa pelo corpo; mas é a tensão que empurra essa corrente. Com mão molhada a resistência do corpo cai e passa mais corrente."),
  ("O carregador diz 2 A. Ele empurra sempre 2 A?", "É o máximo que ele fornece. O celular pede a corrente que precisa, até esse limite."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma lâmpada é percorrida por 0,50 A durante 10 min. Quanta carga passou? Quantos elétrons?",
   "$\\Delta t = 600$ s; $\\Delta Q = 0{,}50 \\cdot 600 = 300$ C; $n = 300/1{,}6 \\times 10^{-19} \\approx 1{,}9 \\times 10^{21}$ elétrons."),
  ("A corrente num aparelho sobe de 0 a 4,0 A em 10 s, de forma linear. Quanta carga passou?",
   "Área do triângulo no gráfico $i \\times t$: $\\Delta Q = \\dfrac{10 \\cdot 4{,}0}{2} = 20$ C."),
 ],
 EXPERIMENTO=dict(
  titulo="Os efeitos da corrente",
  tempo="1 período em grupos de 4",
  pergunta="Que efeitos uma corrente produz, e eles aumentam quando usamos mais pilhas?",
  hipoteses="- \"Corrente só serve para acender lâmpada.\"\n- \"Mais pilhas, mais efeito, na mesma proporção.\"\n- \"A bússola não tem nada a ver com eletricidade.\"",
  materiais="2 baterias de 9 V (ou 4 pilhas AA em suporte), fios com garra jacaré, um LED com resistor de 330 Ω, bússola (ou aplicativo de bússola), copo com água e uma colher de sal, 2 grafites de lapiseira grossos ou 2 pregos.",
  seguranca="Só pilhas e baterias. Não toque nos fios mergulhados com a mão molhada (a bateria de 9 V dá formigamento). Não aproxime o rosto das bolhas e não cheire o gás. Descarte a água salgada na pia.",
  procedimento="1. **Luminoso:** ligue o LED com resistor a 1 bateria e depois a 2 em série. Compare o brilho.\n2. **Magnético:** passe um fio esticado sobre a bússola, alinhado com a agulha. Ligue a bateria por 3 s e anote o desvio. Inverta a ligação.\n3. **Químico:** mergulhe os dois grafites (sem se tocarem) na água com sal e ligue à bateria. Conte por 10 s as bolhas em cada grafite.\n4. Repita 2 e 3 com 2 baterias em série.",
  tabela=(["Efeito", "Com 1 bateria", "Com 2 baterias", "Ao inverter a ligação"], 4),
  analise="1. Quais efeitos você observou? Em que aparelho do dia a dia cada um aparece?\n2. Dobrar as baterias dobrou o efeito?\n3. Por que a bússola desviou para o outro lado ao inverter?\n4. Em qual grafite saíram mais bolhas? Isso tem a ver com o sentido da corrente?",
  esperado="O LED acende (mais forte com 2 baterias), a bússola desvia e inverte o desvio quando a corrente inverte, e aparecem bolhas nos dois grafites (num deles mais, gás hidrogênio). Os efeitos aumentam com a tensão, mas não exatamente na mesma proporção.",
  retomada="- Corrente precisa de **ddp** e **circuito fechado**.\n- **Efeitos** luminoso, magnético (Oersted, mais adiante) e químico.\n- O **sentido** da corrente importa nos efeitos magnético e químico.",
  sem_laboratorio="Use a simulação de corrente: ligue e desligue o circuito, compare a velocidade dos elétrons com a rapidez com que a lâmpada acende e mostre os dois sentidos. Discuta os 5 efeitos com exemplos da casa dos alunos.",
 ),
 PLANO_B="Desenhe o circuito com os dois sentidos (Quadro 1) e faça a analogia da mangueira cheia de água para explicar a deriva. Monte com a turma uma lista de aparelhos para cada efeito.",
 SAIDA="\"Uma pilha ligada a uma lâmpada: a corrente que sai da lâmpada é menor que a que entra?\" (Não; é igual. A lâmpada transforma energia, não consome corrente.)",
)

D_OHM = d('0 0 330 100',
    eixos(30, 10, 120, 70, 'i', 'U') + l(30, 80, 140, 15, 2.5) + t(90, 98, 'ôhmico: reta')
    + eixos(200, 10, 120, 70, 'i', 'U') + p('M200 80Q290 75 315 15', 2.5) + t(260, 98, 'lâmpada: curva'), 330)
D_FIO = d('0 0 330 70', p('M20 15h200v10H20z') + t(270, 24, 'R maior') + p('M20 40h90v22H20z') + t(160, 56, 'R menor') + t(120, 10, 'longo e fino', tam=10) + t(65, 36, 'curto e grosso', tam=10), 330)

GUIAS['resistores-lei-ohm'] = dict(
 OBJETIVO="Usar a 1ª lei de Ohm ($U = Ri$) e a 2ª ($R = \\rho L/A$), ler gráficos $U \\times i$ e explicar a chave verão/inverno do chuveiro.",
 PRE_REQUISITOS="Corrente e tensão.",
 QUADROS=[
  ("Quadro 1 · 1ª lei de Ohm", r"""
## Resistência elétrica

**Resistência** ($R$) é a dificuldade que um material oferece à passagem da corrente. Unidade: ohm ($\Omega$) $=$ V/A. Símbolo do **resistor**: zigue-zague.

**1ª lei de Ohm:**

$$U = R \cdot i$$

- $U$: tensão (V); $R$: resistência ($\Omega$); $i$: corrente (A)
- Para a mesma tensão, **mais resistência → menos corrente**.
""" + D_OHM + r"""
- **Resistor ôhmico:** $R$ constante; o gráfico $U \times i$ é uma **reta** que passa pela origem.
- **Não ôhmicos:** lâmpada de filamento (esquenta e $R$ aumenta), LED.

**Exemplo.** Resistor de 11 $\Omega$ ligado a 12 V: $i = U/R = 12/11 \approx 1{,}1$ A.
"""),
  ("Quadro 2 · 2ª lei de Ohm e chuveiro", r"""
## Do que depende a resistência
""" + D_FIO + r"""
$$R = \rho\,\frac{L}{A}$$

- $\rho$: resistividade do material ($\Omega\cdot$m); $L$: comprimento (m); $A$: área da seção (m²)
- **Mais comprido → $R$ maior; mais grosso → $R$ menor.** $1\ \text{mm}^2 = 10^{-6}\ \text{m}^2$.
- Cobre: $\rho \approx 1{,}7 \times 10^{-8}\ \Omega\cdot$m (fios). Nicromo: $\rho \approx 1{,}1 \times 10^{-6}\ \Omega\cdot$m (resistências).

**Exemplo.** Nicromo, 1,0 m, 0,10 mm²: $R = 1{,}1 \times 10^{-6} \cdot \dfrac{1{,}0}{1{,}0 \times 10^{-7}} = 11\ \Omega$.

**Chuveiro:** a tensão é fixa. Potência $P = U^2/R$: **menor $R$ → mais potência → água mais quente**.

- **Inverno:** usa um trecho **menor** da resistência ($R$ menor). **Verão:** trecho maior.

**Reostato:** resistor com $R$ ajustável (controle de volume antigo, dimmer).

**Atenção:** no chuveiro, $R$ menor esquenta mais (porque $U$ é fixa) · converta mm² para m².
""")],
 DUVIDAS=[
  ("Se a resistência atrapalha a corrente, por que o chuveiro esquenta mais com resistência menor?", "Porque a tensão da casa é fixa: com $R$ menor passa **mais corrente** e $P = U^2/R$ aumenta. Mais potência, mais calor."),
  ("Resistor e resistência são a mesma coisa?", "Resistor é o componente (a peça); resistência é a grandeza, medida em ohms."),
  ("Todo material segue a lei de Ohm?", "Não. Vale bem para metais em temperatura constante. Lâmpadas de filamento, LEDs e o corpo humano não têm $R$ constante."),
  ("Por que fio de chuveiro é grosso?", "Para ter **pouca resistência** e não esquentar: a corrente é alta (25 A ou mais), e fio fino esquentaria e poderia derreter a capa."),
  ("Dá para medir a resistência do corpo?", "Dá, com multímetro: é alta com a pele seca (dezenas de milhares de ohms) e cai muito com a pele molhada. Por isso não se mexe em aparelhos com as mãos molhadas."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um resistor de 220 $\\Omega$ está ligado a uma bateria de 9,0 V. Qual a corrente?",
   "$i = U/R = 9{,}0/220 \\approx 0{,}041$ A $= 41$ mA."),
  ("Qual a resistência de 10 m de fio de cobre com seção de 2,5 mm² ($\\rho = 1{,}7 \\times 10^{-8}\\ \\Omega\\cdot$m)?",
   "$A = 2{,}5 \\times 10^{-6}$ m²; $R = 1{,}7 \\times 10^{-8} \\cdot 10/2{,}5 \\times 10^{-6} \\approx 0{,}068\\ \\Omega$. Bem pequena: por isso cobre serve para fios."),
 ],
 EXPERIMENTO=dict(
  titulo="Resistor de grafite",
  tempo="1 período em grupos de 4",
  pergunta="Como a resistência de um traço de grafite depende do seu comprimento e da sua largura?",
  hipoteses="- \"O comprimento não importa.\"\n- \"Dobrar o comprimento dobra a resistência.\"\n- \"Traço mais largo resiste mais.\"",
  materiais="Folha sulfite, lápis 6B ou 8B, régua, multímetro na escala de resistência (200 kΩ ou 2 MΩ).",
  seguranca="Atividade segura (o multímetro mede resistência com bateria interna pequena).",
  procedimento="1. Pinte uma faixa de 1 cm de largura e 20 cm de comprimento, bem escura e uniforme.\n2. Encoste as pontas do multímetro na faixa com 5, 10, 15 e 20 cm de distância entre elas. Anote.\n3. Pinte faixas de 10 cm com larguras de 0,5, 1 e 2 cm e meça a resistência entre as pontas.",
  tabela=(["Comprimento (cm)", "Largura (cm)", "R medida (kΩ)", "R ÷ comprimento"], 7),
  analise="1. Faça o gráfico R × comprimento. É aproximadamente uma reta?\n2. O que acontece com R quando a largura dobra?\n3. Compare com $R = \\rho L/A$. A largura faz o papel de quê?\n4. Por que é difícil repetir o mesmo valor? (Pressão das pontas, camadas de grafite.)",
  esperado="R cresce aproximadamente em proporção ao comprimento (R ÷ comprimento quase constante) e diminui quando a largura aumenta (a faixa larga tem área de passagem maior). Os valores ficam na faixa de dezenas a centenas de kΩ e variam com a pressão das pontas.",
  retomada="- **2ª lei de Ohm:** $R \\propto L$ e $R \\propto 1/A$.\n- A grafite é **condutora**, mas com resistividade bem maior que a dos metais.\n- **Erros de medida** e por que repetir.",
  sem_laboratorio="Use a simulação de resistor: para três valores de R, varie a tensão, anote U e i, monte o gráfico U × i e calcule R pela inclinação.",
 ),
 PLANO_B="Desenhe os dois gráficos U × i (Quadro 1) e os dois fios (Quadro 2). Se houver um chuveiro desmontado ou foto da resistência, mostre os três terminais e a chave verão/inverno.",
 SAIDA="\"Por que o inverno do chuveiro usa um pedaço menor da resistência?\" (R menor, com U fixa, aumenta a corrente e a potência.)",
)

D_KWH = d('0 0 330 70', p('M20 10h110v50H20z') + p('M30 18h90v18H30z', 2) + t(75, 32, '0 0 4 7 kWh', tam=11) + c(75, 50, 5) + t(230, 30, '1 000 W × 1 h') + t(230, 52, '= 1 kWh', tam=14, peso='bold'), 330)

GUIAS['potencia-energia-eletrica'] = dict(
 OBJETIVO="Calcular potência ($P = Ui$) e energia ($E = P\\Delta t$, em kWh), estimar o consumo e o custo de aparelhos e relacionar corrente, fios e disjuntor.",
 PRE_REQUISITOS="Tensão, corrente e lei de Ohm.",
 QUADROS=[
  ("Quadro 1 · Potência e energia", r"""
## Potência elétrica

**Potência** é a energia transformada por segundo. Unidade: watt (W) $=$ J/s.

$$P = U \cdot i \qquad \text{no resistor: } P = R\,i^2 = \frac{U^2}{R}$$

- $P$: potência (W); $U$: tensão (V); $i$: corrente (A)
- A etiqueta do aparelho informa a potência: lâmpada LED 9 W, TV 100 W, chuveiro 5 500 W.

**Energia consumida:**

$$E = P \cdot \Delta t$$

- Em joule: $P$ em W e $\Delta t$ em s. Na conta de luz: $P$ em **kW** e $\Delta t$ em **h** → **kWh**.
""" + D_KWH + r"""
- $1\ \text{kWh} = 1\,000\ \text{W} \cdot 3\,600\ \text{s} = 3{,}6 \times 10^6$ J

**Exemplo.** Chuveiro de 5 500 W, 15 min por dia, 30 dias:

1. Tempo: $0{,}25\ \text{h} \cdot 30 = 7{,}5$ h
2. Energia: $5{,}5\ \text{kW} \cdot 7{,}5\ \text{h} \approx 41$ kWh
"""),
  ("Quadro 2 · Conta de luz, corrente e segurança", r"""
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
""")],
 DUVIDAS=[
  ("kWh é \"quilowatt por hora\"?", "Não: é quilowatt **vezes** hora. É uma unidade de energia: 1 kW funcionando durante 1 h."),
  ("Aparelho em 220 V gasta menos que em 127 V?", "A energia depende da potência e do tempo, não da tensão. Em 220 V a corrente é menor para a mesma potência, o que permite fios mais finos, mas o consumo é o mesmo."),
  ("O que gasta mais: chuveiro ou geladeira?", "Depende do tempo. O chuveiro tem potência alta por pouco tempo; a geladeira, potência baixa ligada o dia todo (o motor liga e desliga). Calcule $P \\cdot \\Delta t$ de cada um."),
  ("Aparelho em espera (luz vermelha) gasta?", "Gasta pouco, alguns watts, mas o dia inteiro, o mês inteiro. Somando vários aparelhos, faz diferença."),
  ("Por que o disjuntor desarma quando ligo o chuveiro e o forno juntos?", "As correntes se somam (aparelhos em paralelo). Se passar do limite do disjuntor, ele desliga para proteger os fios."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma lâmpada LED de 9 W fica acesa 6 h por dia durante 30 dias. Quanta energia gasta? Quanto custa, com tarifa ilustrativa de R$ 0,90 por kWh?",
   "$E = 9\\ \\text{W} \\cdot 180\\ \\text{h} = 1\\,620$ Wh $= 1{,}62$ kWh; custo $\\approx 1{,}62 \\cdot 0{,}90 \\approx$ R$ 1,46 no mês."),
  ("Um ferro de passar de 1 000 W é ligado em 127 V. Calcule a corrente e a resistência.",
   "$i = P/U = 1\\,000/127 \\approx 7{,}9$ A; $R = U^2/P = 127^2/1\\,000 \\approx 16\\ \\Omega$."),
 ],
 EXPERIMENTO=dict(
  titulo="Auditoria de energia",
  tempo="Coleta em casa (1 semana) + 1 período de análise em grupos",
  pergunta="Quais aparelhos mais pesam na conta de luz de uma casa? A estimativa da turma bate com a conta real?",
  hipoteses="- \"A geladeira é o que mais gasta.\"\n- \"Carregador de celular pesa muito.\"\n- \"O chuveiro é o maior consumo.\"",
  materiais="Etiquetas e manuais dos aparelhos (potência em W), uma conta de luz da família (só o consumo em kWh; não traga nome, endereço nem número de cliente), calculadora.",
  seguranca="Não abra aparelhos nem mexa em tomadas para ler etiquetas; use a etiqueta externa ou o manual. **Não traga dados pessoais** da conta: só o consumo mensal em kWh.",
  procedimento="1. Em casa, liste 8 aparelhos com a potência (W) e estime as horas de uso por dia (para geladeira, use cerca de 8 h, pois o motor liga e desliga).\n2. Calcule a energia mensal de cada um: $P \\cdot h \\cdot 30/1\\,000$ (kWh).\n3. Some e compare com o consumo da conta.\n4. Em sala, junte os dados do grupo.",
  tabela=(["Aparelho", "Potência (W)", "Horas por dia", "kWh no mês", "% do total"], 8),
  analise="1. Qual aparelho tem maior consumo? Era o de maior potência?\n2. A soma ficou perto da conta? Por que pode diferir?\n3. Proponha duas mudanças de hábito e calcule quanto economizariam em kWh.\n4. Compare os dados do grupo: o que varia de casa para casa?",
  esperado="O chuveiro elétrico costuma liderar mesmo usado pouco tempo; a geladeira vem em seguida pelo tempo de uso. Carregadores pesam pouco. A soma costuma ficar abaixo ou acima da conta por estimativas de tempo e aparelhos esquecidos.",
  retomada="- **Energia = potência × tempo**; **kWh**.\n- **Corrente** $i = P/U$ e dimensionamento de fios.\n- **Eficiência** e consumo consciente (ligação com a matriz energética).",
  sem_laboratorio="Use a calculadora de consumo da aula: monte uma casa típica com a turma, ajuste os tempos de uso e veja o efeito de reduzir o banho em 5 minutos.",
 ),
 PLANO_B="Faça a conta do chuveiro no quadro (Quadro 1) e monte com a turma uma tabela de aparelhos com potências estimadas, calculando o kWh de cada um.",
 SAIDA="\"O que consome mais energia: uma lâmpada de 100 W acesa 10 h ou um chuveiro de 5 000 W ligado 10 min?\" (Lâmpada: 1 kWh; chuveiro: cerca de 0,83 kWh. A lâmpada.)",
)

D_SERIE = d('0 0 330 100',
    p('M20 20H150V80H20z') + pilha(20, 50) + lampada(65, 20) + lampada(105, 20) + t(85, 96, 'série: um caminho')
    + p('M190 20H310V80H190zM260 20V80') + pilha(190, 50) + lampada(260, 50) + lampada(310, 50) + t(250, 96, 'paralelo: vários ramos'), 330)

GUIAS['circuitos-serie-paralelo'] = dict(
 OBJETIVO="Calcular resistência equivalente, correntes e tensões em associações em série, em paralelo e mistas, e explicar a instalação elétrica de uma casa.",
 PRE_REQUISITOS="Lei de Ohm e potência elétrica.",
 QUADROS=[
  ("Quadro 1 · Série e paralelo", r"""
## Associação de resistores
""" + D_SERIE + r"""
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
"""),
  ("Quadro 2 · Circuito misto e casa", r"""
## Resolvendo um circuito misto

**Estratégia:** troque cada parte por sua resistência equivalente, ache a corrente total e "volte" calculando cada parte.

**Exemplo.** 4 Ω em série com (6 Ω ∥ 3 Ω), bateria de 12 V.

1. Paralelo: $R_p = \dfrac{6 \cdot 3}{6 + 3} = 2\ \Omega$
2. Total: $R_{eq} = 4 + 2 = 6\ \Omega$; $i = 12/6 = 2{,}0$ A
3. Tensões: no 4 Ω: $4 \cdot 2 = 8$ V; no paralelo: $2 \cdot 2 = 4$ V
4. Ramos: $i_6 = 4/6 \approx 0{,}67$ A; $i_3 = 4/3 \approx 1{,}33$ A (soma 2,0 A ✓)

**Instalação da casa:** os aparelhos ficam **em paralelo**, todos com a mesma tensão (127 V ou 220 V). Cada aparelho ligado **soma corrente** no circuito; o **disjuntor** desliga se a corrente total passar do limite.

**Atenção:** em série, $R_{eq}$ é maior que a maior; em paralelo, menor que a menor · confira se as correntes dos ramos somam a total.
""")],
 DUVIDAS=[
  ("Por que no paralelo a resistência equivalente diminui se estou colocando mais resistores?", "Cada resistor novo abre mais um caminho para a corrente. Mais caminhos, mais fácil passar: a resistência total cai (como abrir mais caixas num supermercado)."),
  ("Em série, a primeira lâmpada brilha mais porque recebe a corrente primeiro?", "Não. A corrente é a mesma em todo o caminho. Lâmpadas iguais em série brilham igual."),
  ("Por que as tomadas de casa são em paralelo?", "Para cada aparelho receber a tensão completa e funcionar independente dos outros."),
  ("Benjamim (\"T\") com muitos aparelhos é perigoso?", "Sim: os aparelhos ficam em paralelo e as correntes se somam no mesmo fio e tomada, que podem esquentar."),
  ("Como saber se está em série ou paralelo num desenho confuso?", "Siga a corrente: se ela não tem escolha, é série; se ela se divide entre pontos comuns, é paralelo."),
 ],
 EXEMPLOS_EXTRA=[
  ("Resistores de 10, 20 e 30 Ω em série ligados a 12 V. Ache a corrente e a tensão em cada um.",
   "$R_{eq} = 60\\ \\Omega$; $i = 12/60 = 0{,}20$ A; $U_{10} = 2{,}0$ V, $U_{20} = 4{,}0$ V, $U_{30} = 6{,}0$ V (soma 12 V)."),
  ("Resistores de 6 Ω e 12 Ω em paralelo, ligados a 12 V. Ache $R_{eq}$ e as correntes.",
   "$R_{eq} = \\dfrac{6 \\cdot 12}{18} = 4{,}0\\ \\Omega$; $i_6 = 12/6 = 2{,}0$ A; $i_{12} = 12/12 = 1{,}0$ A; total $3{,}0$ A $= 12/4$ ✓."),
 ],
 EXPERIMENTO=dict(
  titulo="Pisca-pisca ou tomada?",
  tempo="1 período em grupos de 4",
  pergunta="O que acontece com o brilho das lâmpadas e com o circuito quando ligamos lâmpadas em série e em paralelo e quando uma delas é retirada?",
  hipoteses="- \"A primeira lâmpada brilha mais.\"\n- \"Em paralelo, cada lâmpada brilha menos porque divide a energia.\"\n- \"Tirar uma lâmpada apaga todas sempre.\"",
  materiais="Suporte com 2 pilhas AA, 3 lâmpadas pequenas de lanterna (3 V) com soquete, ou 3 LEDs com resistor de 100 Ω cada, fios com garra jacaré, multímetro (opcional, escala de 200 mA).",
  seguranca="Só pilhas. Não ligue os fios da pilha diretamente um no outro (curto-circuito esquenta).",
  procedimento="1. Ligue 1 lâmpada e observe o brilho (referência).\n2. Ligue 2 e depois 3 lâmpadas **em série**. Compare o brilho. Retire uma: o que acontece?\n3. Ligue 2 e depois 3 lâmpadas **em paralelo**. Compare. Retire uma.\n4. Se houver multímetro, meça a corrente que sai da pilha em cada caso.",
  tabela=(["Montagem", "Nº de lâmpadas", "Brilho (comparado a 1 sozinha)", "Ao tirar uma", "Corrente da pilha (mA)"], 5),
  analise="1. Em série, o brilho aumenta ou diminui com mais lâmpadas? Por quê?\n2. Em paralelo, o brilho de cada uma mudou? E a corrente da pilha?\n3. Qual montagem gasta a pilha mais rápido?\n4. Qual montagem é a da sua casa? E a de um pisca-pisca antigo?",
  esperado="Em série, mais lâmpadas → brilho menor (R total aumenta, corrente cai) e tirar uma apaga todas. Em paralelo, cada lâmpada mantém praticamente o brilho de uma sozinha, a corrente da pilha aumenta (soma dos ramos) e tirar uma não apaga as outras. Pilhas reais perdem um pouco de tensão com corrente alta.",
  retomada="- **Série:** mesma corrente, tensões somam, $R_{eq}$ maior.\n- **Paralelo:** mesma tensão, correntes somam, $R_{eq}$ menor.\n- **Casa** em paralelo; **disjuntor** e corrente total.",
  sem_laboratorio="Use a simulação de circuitos: monte série, paralelo e misto com as mesmas lâmpadas, registre brilho e correntes e preveja o que acontece ao queimar uma lâmpada antes de testar.",
 ),
 PLANO_B="Desenhe os dois circuitos (Quadro 1) e faça a turma \"ser\" a corrente: pergunte em cada ponto se ela tem escolha de caminho. Resolva o misto do Quadro 2 passo a passo.",
 SAIDA="\"Por que, quando uma lâmpada da sua casa queima, as outras continuam acesas?\" (Estão em paralelo: cada uma tem seu ramo.)",
)

D_GER = d('0 0 330 90', p('M30 15h120v60H30z', 1.5, 'none', '5 4') + pilha(60, 45) + zz(90, 45, 40) + t(110, 30, 'r') + t(60, 86, 'ε') + l(130, 45, 160, 45) + l(72, 45, 90, 45) + t(90, 10, 'gerador real', tam=10)
    + p('M160 45H300V80H30V75') + zz(250, 80, 40) + t(270, 70, 'R'), 330)

GUIAS['pilhas-baterias-geradores'] = dict(
 OBJETIVO="Entender força eletromotriz e resistência interna, usar $U = \\varepsilon - ri$ e $i = \\varepsilon/(R + r)$, calcular rendimento e associar pilhas.",
 PRE_REQUISITOS="Lei de Ohm, circuitos em série.",
 QUADROS=[
  ("Quadro 1 · Gerador e força eletromotriz", r"""
## Geradores elétricos

**Gerador** transforma outra energia em energia elétrica e mantém a ddp no circuito:

- Pilha e bateria: química → elétrica · usina: movimento → elétrica · painel solar: luz → elétrica.

**Força eletromotriz** ($\varepsilon$): energia que o gerador fornece por coulomb. Unidade: volt. É a tensão **sem corrente** (gerador desligado do circuito).

**Gerador real** tem **resistência interna** $r$: parte da energia vira calor dentro dele.
""" + D_GER + r"""
$$U = \varepsilon - r\,i \qquad\qquad i = \frac{\varepsilon}{R + r}$$

- $U$: tensão útil nos terminais (V); $i$: corrente (A); $R$: resistência externa ($\Omega$)
- Quanto maior a corrente, maior a "perda" $r\,i$ e menor a tensão útil.

**Rendimento:** $\eta = \dfrac{U}{\varepsilon}$ (em %).
"""),
  ("Quadro 2 · Exemplo e associação de pilhas", r"""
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
""")],
 DUVIDAS=[
  ("A pilha \"guarda\" corrente?", "Não. Ela guarda energia química e cria uma ddp. A corrente só existe quando o circuito é fechado."),
  ("Por que a pilha usada ainda marca 1,5 V no multímetro, mas não funciona no controle?", "O multímetro mede quase sem corrente ($U \\approx \\varepsilon$). Na pilha gasta, $r$ fica grande: com corrente, $U = \\varepsilon - ri$ cai muito."),
  ("Por que a bateria esquenta quando carrego ou uso muito o celular?", "Corrente passando pela resistência interna gera calor ($r\\,i^2$)."),
  ("Juntar pilhas em paralelo dobra a tensão?", "Não. Em paralelo (iguais) a tensão continua a de uma pilha; o que aumenta é quanto tempo duram. Para somar tensão, é em série."),
  ("O que é o mAh do carregador portátil?", "Carga que ele fornece. Para comparar energia de baterias diferentes, multiplique pela tensão (Wh)."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma bateria de 9,0 V com resistência interna de 1,0 Ω alimenta um resistor de 8,0 Ω. Ache $i$, $U$ e o rendimento.",
   "$i = 9{,}0/(8{,}0 + 1{,}0) = 1{,}0$ A; $U = 9{,}0 - 1{,}0 \\cdot 1{,}0 = 8{,}0$ V; $\\eta = 8/9 \\approx 89\\%$."),
  ("Qual a corrente de curto-circuito de uma bateria com $\\varepsilon = 12$ V e $r = 0{,}50\\ \\Omega$? Por que é perigoso?",
   "$i_{cc} = \\varepsilon/r = 12/0{,}50 = 24$ A. Toda a energia vira calor dentro da bateria e no fio: risco de aquecimento, vazamento e incêndio."),
 ],
 EXPERIMENTO=dict(
  titulo="Pilha de limão",
  tempo="1 período em grupos de 4",
  pergunta="Uma fruta com dois metais diferentes funciona como pilha? Como aumentar a tensão?",
  hipoteses="- \"A energia vem do limão.\"\n- \"Dois pregos iguais funcionam.\"\n- \"Mais limões em série somam tensão.\"",
  materiais="4 limões (ou batatas), 4 pregos galvanizados (zinco), 4 pedaços de fio de cobre grosso descascado (ou plaquinhas de cobre), fios com garra jacaré, multímetro (escala 20 V DC), 1 LED vermelho.",
  seguranca="Não coma os limões depois. Lave as mãos. Pregos com cuidado ao espetar.",
  procedimento="1. Espete um prego e um cobre num limão, a 2 cm um do outro. Meça a tensão.\n2. Teste com dois pregos (mesmo metal). Meça.\n3. Ligue 2, 3 e 4 limões **em série** (cobre de um no prego do outro) e meça a tensão em cada caso.\n4. Tente acender o LED com 3 e 4 limões.",
  tabela=(["Montagem", "Tensão (V)", "LED acende?"], 6),
  analise="1. Com metais iguais houve tensão? O que isso indica sobre a origem da energia?\n2. A tensão cresceu proporcionalmente ao número de limões?\n3. Por que o LED acende fraco mesmo com tensão suficiente? (Pense na resistência interna.)\n4. De onde vem a energia: do limão ou dos metais?",
  esperado="Cada limão com zinco e cobre dá cerca de 0,8 a 1,0 V; com metais iguais, quase zero. Em série, as tensões se somam (cerca de 3 V com 3 a 4 limões), o suficiente para um LED vermelho acender fraco. A corrente é pequena porque a resistência interna é alta. A energia vem da reação química entre os metais e o ácido; o zinco se desgasta.",
  retomada="- **Gerador químico** e força eletromotriz.\n- **Associação em série** soma as fem.\n- **Resistência interna** limita a corrente: $U = \\varepsilon - ri$.",
  sem_laboratorio="Use a simulação de gerador real: com R variando de 1 Ω a 20 Ω, registre i e U, faça o gráfico U × i e encontre ε (corte no eixo U) e r (inclinação).",
 ),
 PLANO_B="Desenhe o gerador real (Quadro 1) e resolva o exemplo. Traga pilhas novas e usadas e discuta por que a usada \"tem tensão mas não funciona\".",
 SAIDA="\"Uma bateria de 12 V alimenta um circuito e o voltímetro nos terminais marca 11 V. Para onde foi 1 V?\" (Perdido na resistência interna, virando calor.)",
)

D_MATRIZ = d('0 0 330 90', p('M20 30h175v28H20z', 2, '#ddd') + p('M195 30h110v28H195z') + t(107, 49, 'gerado no ES: 61,7%') + t(250, 49, 'de fora: 38,3%') + t(165, 20, 'eletricidade consumida no ES em 2025') + t(165, 80, 'fonte: ARSP', tam=10), 330)

GUIAS['matriz-energetica-es-brasil'] = dict(
 OBJETIVO="Interpretar dados da matriz elétrica do Brasil e do Espírito Santo, comparar fontes pelos impactos e calcular energia importada e gerada.",
 PRE_REQUISITOS="Potência e energia (kWh); transformações de energia (1ª série).",
 QUADROS=[
  ("Quadro 1 · Matriz elétrica do Brasil e do ES", r"""
## Matriz elétrica

**Matriz elétrica:** conjunto de fontes usadas para **gerar eletricidade** (é parte da matriz energética, que inclui combustíveis, transporte etc.).

**Brasil (2025, EPE):** hidráulica cerca de 51%, eólica 15%, solar 11%, biomassa 8%. **Renováveis: cerca de 87%** (no mundo, bem menos).

**Espírito Santo:**

- Capacidade instalada de cerca de 3 200 MW (ARSP, set. 2026).
- Maior fatia: **solar em telhados e terrenos** (geração distribuída), cerca de 43%.
- **Termelétricas** a gás e óleo: cerca de 1 260 MW. Hidrelétricas e PCHs: cerca de 530 MW.
""" + D_MATRIZ + r"""
- O ES **importa** parte da eletricidade pelo sistema interligado nacional (SIN).
"""),
  ("Quadro 2 · Impactos e cálculo", r"""
## Comparando fontes

| Fonte | Vantagem | Impacto ou limite |
|---|---|---|
| Hidrelétrica | renovável, barata | alaga áreas, afeta rios e comunidades; depende de chuva |
| Termelétrica | gera quando precisa | queima combustível, emite CO₂ e poluentes |
| Eólica | renovável, sem emissão na operação | depende do vento; ruído e impacto em aves |
| Solar | renovável, nos telhados | só de dia; precisa de baterias ou da rede |

**Exemplo.** Em 2025 o ES consumiu cerca de 13 380 GWh, e 38,3% veio de fora.

1. Importado: $0{,}383 \times 13\,380 \approx 5\,120$ GWh
2. Em kWh: $5{,}1 \times 10^9$ kWh
3. Uma casa que gasta 150 kWh/mês usa 1 800 kWh/ano: daria para cerca de 2,8 milhões de casas por um ano.

**Atenção:** potência instalada (MW) não é energia gerada (MWh): usinas não funcionam o tempo todo · GWh $= 10^6$ kWh.
""")],
 DUVIDAS=[
  ("Se o ES tem tanta solar, por que ainda importa energia?", "A solar gera só de dia e conforme o tempo. Capacidade instalada (MW) não é energia gerada ao longo do ano (MWh). À noite e em dias nublados, a rede supre a diferença."),
  ("Hidrelétrica não polui, então é perfeita?", "Não emite fumaça na operação, mas alaga grandes áreas, muda o rio, afeta peixes e comunidades, e depende de chuva."),
  ("Termelétrica é sempre ruim?", "Ela polui e emite CO₂, mas pode ser ligada quando falta chuva ou sol. Funciona como segurança do sistema."),
  ("Qual a diferença entre matriz elétrica e energética?", "A elétrica é só eletricidade. A energética inclui tudo: gasolina, diesel, gás de cozinha, lenha. No Brasil, a energética é bem menos renovável que a elétrica."),
  ("Painel solar na minha casa diminui a conta?", "Sim: a energia gerada é descontada do consumo (geração distribuída). Ainda há taxas mínimas, e o investimento leva alguns anos para se pagar."),
 ],
 EXEMPLOS_EXTRA=[
  ("Suponha que cada painel solar de uma casa gere, em média, 2,0 kWh por dia. Quantos painéis cobrem um consumo de 150 kWh por mês?",
   "Por mês, cada painel gera $2{,}0 \\cdot 30 = 60$ kWh. $150/60 = 2{,}5$: são precisos **3 painéis** (arredonda para cima)."),
  ("Uma termelétrica de 500 MW funciona 24 h. Quanta energia gera? Compare com o consumo médio diário do ES (13 380 GWh por ano).",
   "$E = 500\\ \\text{MW} \\cdot 24\\ \\text{h} = 12\\,000$ MWh $= 12$ GWh. O ES consome em média $13\\,380/365 \\approx 37$ GWh por dia: essa usina cobriria cerca de um terço."),
 ],
 EXPERIMENTO=dict(
  titulo="Onde colocar o painel solar?",
  tempo="1 período em grupos de 4, em dia de sol (ou com lâmpada forte)",
  pergunta="Como o ângulo e a sombra afetam a energia elétrica de um painel solar?",
  hipoteses="- \"Tanto faz o ângulo, se estiver no sol.\"\n- \"Um pouco de sombra tira um pouco de energia.\"\n- \"Deitado é sempre melhor.\"",
  materiais="Mini painel solar (de luminária de jardim, cerca de R$ 10) ou de calculadora, multímetro (escala 20 V DC e 200 mA), transferidor, cartolina para fazer sombra.",
  seguranca="Não olhe diretamente para o sol. Se usar lâmpada, não toque nela quente.",
  procedimento="1. Meça a tensão e a corrente do painel apontado direto para o sol (perpendicular aos raios).\n2. Incline o painel 30°, 60° e 90° em relação a essa posição e meça de novo.\n3. Com o painel direto ao sol, cubra 1/4 e 1/2 da superfície com cartolina e meça.",
  tabela=(["Situação", "Ângulo ou sombra", "Tensão (V)", "Corrente (mA)", "Potência U × i (mW)"], 7),
  analise="1. Em que posição a potência foi máxima?\n2. Como a potência caiu com o ângulo? E com a sombra?\n3. Uma sombra pequena teve efeito pequeno ou grande? (Células em série!)\n4. Que conselho você daria para quem vai instalar painéis numa casa no ES?",
  esperado="A potência é máxima com o painel perpendicular aos raios e cai com a inclinação (perto de zero a 90°). A sombra derruba a potência mais do que a fração coberta, porque as células estão em série. Conclusão prática: telhado sem sombra, voltado para o norte no Brasil, com inclinação próxima à latitude.",
  retomada="- **Transformação** luz → eletricidade; **potência** $P = Ui$.\n- **Série** de células (uma sombreada limita todas).\n- Por que a solar varia ao longo do dia e não substitui sozinha as outras fontes.",
  sem_laboratorio="Use a simulação da matriz do ES: compare a capacidade (MW) de cada fonte com a energia que ela gera, discuta por que são diferentes e calcule a energia importada para outro ano.",
 ),
 PLANO_B="Desenhe a barra 61,7% × 38,3% (Quadro 1) e monte com a turma a tabela de vantagens e impactos (Quadro 2), pedindo exemplos do ES (usinas do Rio Doce, térmicas, painéis nos bairros).",
 SAIDA="\"O ES tem mais potência solar instalada que térmica. Isso quer dizer que gera mais energia solar? Por quê?\" (Não necessariamente: a solar só gera com sol; potência não é energia.)",
)

# ======================================================================= Magnetismo
D_IMA = d('0 0 330 110', ima(130, 45, 70, 20, 'NS')
    + ''.join(p(f'M130 55C{130-40*k} {55-35*k} {200+40*k} {55-35*k} 200 55', 1.5) + p(f'M130 55C{130-40*k} {55+35*k} {200+40*k} {55+35*k} 200 55', 1.5) for k in (1, 2))
    + bussola(165, 20, 180) + bussola(165, 92, 180) + bussola(95, 55, 180) + bussola(235, 55, 180) + t(40, 108, 'linhas: saem do N e entram no S', 'start', 11), 330)

GUIAS['imas-bussola-campo-terra'] = dict(
 OBJETIVO="Descrever polos e campo magnético de ímãs, representar linhas de campo e explicar a bússola pelo campo magnético da Terra.",
 PRE_REQUISITOS="Ideia de campo (campo elétrico).",
 QUADROS=[
  ("Quadro 1 · Ímãs e campo magnético", r"""
## Ímãs

- Todo ímã tem **dois polos**: **norte (N)** e **sul (S)**.
- **Polos iguais se repelem; polos diferentes se atraem.**
- **Não existe polo isolado:** partindo um ímã, cada pedaço vira um ímã completo, com N e S.
- Ímãs atraem **ferro, níquel e cobalto** (materiais ferromagnéticos), não alumínio, cobre ou plástico.

**Campo magnético** ($\vec B$): região em volta do ímã onde outro ímã ou uma bússola sente força. Unidade: **tesla (T)**.
""" + D_IMA + r"""
- **Linhas de campo** saem do polo **N** e entram no polo **S** (por fora do ímã).
- Linhas mais juntas → campo mais forte (perto dos polos).
- A **bússola** é um pequeno ímã: sua ponta norte aponta no sentido das linhas.
"""),
  ("Quadro 2 · O campo da Terra", r"""
## A Terra é um grande ímã

- A Terra tem campo magnético, gerado por correntes de ferro líquido no núcleo externo.
- A ponta **norte** da bússola aponta para perto do **norte geográfico**. Como polos opostos se atraem, lá fica um **polo sul magnético**.
- O polo magnético não coincide com o geográfico e se move lentamente: a diferença de direção é a **declinação magnética**.
- O campo da Terra é fraco: algumas dezenas de microtesla ($1\ \mu\text{T} = 10^{-6}$ T). No Brasil, cerca de 20 a 30 µT.

**Para que serve:**

- Orientação (bússola; animais como tartarugas e aves).
- Proteção: desvia partículas carregadas vindas do Sol; perto dos polos, elas geram as **auroras**.

**Usos de ímãs:** motores, alto-falantes, fechos, geladeira, ressonância magnética, discos rígidos.

**Atenção:** o polo norte da bússola é atraído por um polo **sul** magnético · ímã não atrai qualquer metal (alumínio e cobre não).
""")],
 DUVIDAS=[
  ("Se o norte da bússola aponta para o norte, lá é o polo norte magnético?", "Não. Polos opostos se atraem: o norte da bússola aponta para um **polo sul magnético**, que fica perto do norte geográfico."),
  ("Se eu cortar o ímã bem no meio, consigo separar o N do S?", "Não. Cada pedaço vira um ímã completo. Até hoje ninguém encontrou um polo magnético isolado."),
  ("Ímã atrai qualquer metal?", "Não. Atrai ferro, níquel, cobalto e algumas ligas (aço). Alumínio, cobre, ouro e latão não são atraídos."),
  ("Por que a bússola fica maluca perto do celular ou da mesa de ferro?", "Ímãs do alto-falante e peças de ferro criam campos maiores que o da Terra ali perto; a agulha segue o campo mais forte."),
  ("O ímã perde a força?", "Pode perder, devagar, com calor, pancadas ou campos opostos fortes. Ímãs de neodímio duram muito à temperatura ambiente."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um ímã em barra é partido em 3 pedaços. Quantos polos existem no total? Desenhe.",
   "Cada pedaço tem N e S: **6 polos**, alternando N-S, N-S, N-S. Nas faces que estavam juntas, ficam polos opostos (por isso os pedaços se atraem de volta)."),
  ("Um ímã de geladeira produz perto de sua superfície um campo de cerca de 5 mT. Quantas vezes isso é maior que o campo da Terra, de cerca de 25 µT?",
   "$\\dfrac{5 \\times 10^{-3}}{25 \\times 10^{-6}} = 200$ vezes. Por isso, perto de um ímã, a bússola ignora o campo da Terra."),
 ],
 EXPERIMENTO=dict(
  titulo="Até onde vai o campo de um ímã?",
  tempo="1 período em grupos de 4",
  pergunta="A que distância um ímã começa a mexer na bússola? Essa distância muda com o número de ímãs?",
  hipoteses="- \"Dobrando os ímãs, a distância dobra.\"\n- \"O campo acaba de repente a uma certa distância.\"\n- \"O campo é igual em todas as direções.\"",
  materiais="Bússola (ou aplicativo de bússola), 3 ímãs iguais (de geladeira em barra ou pequenos de neodímio), régua de 50 cm, folha A3 ou cartolina, lápis.",
  seguranca="Ímãs de neodímio prendem os dedos e quebram se baterem um no outro. Mantenha longe de celulares (exceto se for usar o aplicativo), cartões e marca-passos.",
  procedimento="1. Longe de metais, deixe a bússola sobre a folha apontando para o norte e marque.\n2. Aproxime 1 ímã pela régua, alinhado no eixo leste-oeste da bússola, até a agulha desviar 10°. Anote a distância.\n3. Repita com 2 e 3 ímãs empilhados.\n4. Com 1 ímã no centro da folha, desloque a bússola em pequenos passos, marcando para onde a agulha aponta, e desenhe as linhas de campo.",
  tabela=(["Nº de ímãs", "Distância para desviar 10° (cm) 1ª", "2ª", "Média"], 3),
  analise="1. A distância dobrou ao dobrar os ímãs? O que isso indica sobre como o campo cai com a distância?\n2. No mapa, onde as linhas ficaram mais juntas?\n3. Por que longe do ímã a bússola volta a apontar para o norte?\n4. Compare o mapa com o desenho do Quadro 1.",
  esperado="A distância cresce menos que o número de ímãs (o campo de um ímã cai muito rápido com a distância). O mapa mostra linhas saindo de um polo e entrando no outro, mais densas perto dos polos. Longe, o campo do ímã fica menor que o da Terra e a bússola volta ao norte.",
  retomada="- **Campo magnético** e linhas de campo.\n- **Bússola** como sensor do campo.\n- **Campo da Terra** comparado com o de um ímã.",
  sem_laboratorio="Use a simulação de ímã e bússolas: mova a bússola por vários pontos, desenhe as linhas no caderno e compare um ímã com dois ímãs (polos iguais e opostos frente a frente).",
 ),
 PLANO_B="Desenhe o ímã com as linhas e as bússolas (Quadro 1) e a Terra com o polo sul magnético perto do norte geográfico (Quadro 2). Use um ímã de geladeira e clipes para mostrar atração.",
 SAIDA="\"A ponta norte da bússola aponta para um polo magnético norte ou sul? Por quê?\" (Sul: polos opostos se atraem.)",
)

D_FIO_C = d('0 0 330 100', c(80, 50, 8) + c(80, 50, 2, '', '#111') + ''.join(f'<circle cx="80" cy="50" r="{r}" stroke="#111" stroke-width="1.5" fill="none"/>' for r in (20, 34)) + s(100, 51, 100, 46) + t(80, 96, 'fio (•): campo em círculos')
    + ''.join(p(f'M{190+10*k} 25a5 25 0 1 0 0 50a5 25 0 1 0 0 -50', 2) for k in range(9)) + ''.join(s(180, 40 + 10 * k, 290, 40 + 10 * k, 1) for k in range(2)) + t(175, 54, 'S', 'end') + t(300, 54, 'N', 'start') + t(235, 96, 'solenoide: como um ímã'), 330)

GUIAS['campo-magnetico-correntes'] = dict(
 OBJETIVO="Reconhecer que corrente elétrica cria campo magnético (Oersted), calcular o campo de fio reto e de solenoide e explicar o eletroímã.",
 PRE_REQUISITOS="Ímãs e campo magnético; corrente elétrica.",
 QUADROS=[
  ("Quadro 1 · Oersted e fio reto", r"""
## Corrente cria campo magnético

**Experiência de Oersted (1820):** uma bússola perto de um fio desvia quando passa corrente. Conclusão: **toda corrente elétrica cria campo magnético**. Foi o começo do eletromagnetismo.

**Fio reto:** as linhas de campo são **círculos** em volta do fio.
""" + D_FIO_C + r"""
- **Regra da mão direita:** polegar no sentido da corrente; os dedos dobrados mostram o sentido do campo.
- Símbolos: • corrente saindo do quadro; × entrando.

$$B = \frac{\mu_0\, i}{2\pi d} \qquad \mu_0 = 4\pi \times 10^{-7}\ \text{T·m/A}$$

- $B$: campo (T); $i$: corrente (A); $d$: distância ao fio (m). Longe do fio, o campo enfraquece.

**Exemplo.** 10 A a 5 cm: $B = \dfrac{4\pi \times 10^{-7} \cdot 10}{2\pi \cdot 0{,}05} = 4{,}0 \times 10^{-5}$ T (parecido com o campo da Terra).
"""),
  ("Quadro 2 · Espira, solenoide e eletroímã", r"""
## Enrolando o fio

- **Espira** (uma volta): no centro, $B = \dfrac{\mu_0\, i}{2R}$ ($R$: raio da espira).
- **Solenoide** (bobina com muitas voltas): campo **forte e quase uniforme** dentro; por fora, parece um **ímã em barra**, com polos N e S.

$$B = \mu_0\,\frac{N\,i}{L}$$

- $N$: número de voltas; $L$: comprimento da bobina (m).

**Exemplo.** 500 voltas, 25 cm, 2 A: $B = 4\pi \times 10^{-7} \cdot \dfrac{500 \cdot 2}{0{,}25} \approx 5{,}0 \times 10^{-3}$ T.

**Eletroímã:** solenoide com **núcleo de ferro**. O ferro se imanta e o campo fica muito mais forte. Vantagem: **liga, desliga e ajusta** pela corrente.

- Usos: guindaste de ferro-velho, campainha, fechadura elétrica, relé, motor, alto-falante.

**Atenção:** as linhas do fio são círculos **em volta** dele, não apontam para o fio · dobrar $N$ e dobrar $i$ multiplica $B$ por 4.
""")],
 DUVIDAS=[
  ("Só ímã cria campo magnético?", "Não. Toda corrente cria. O magnetismo dos próprios ímãs vem do movimento dos elétrons nos átomos."),
  ("O campo do fio aponta para o fio?", "Não. As linhas são círculos em volta do fio. Uma bússola perto do fio fica tangente a esses círculos."),
  ("Por que o núcleo de ferro aumenta tanto o campo?", "O ferro é formado por pequenas regiões magnéticas que se alinham com o campo da bobina e somam o seu campo ao dela."),
  ("O fio da tomada da minha casa é um ímã?", "Cria um campo, mas fraco e alternado (muda de sentido 120 vezes por segundo), e o fio de ida e o de volta estão juntos, então os campos quase se cancelam."),
  ("Como lembrar a regra da mão direita?", "Segure o fio com a mão direita, polegar apontando a corrente: os dedos se fecham no sentido das linhas de campo."),
 ],
 EXEMPLOS_EXTRA=[
  ("Qual o campo magnético a 2,0 cm de um fio com corrente de 5,0 A?",
   "$B = \\dfrac{4\\pi \\times 10^{-7} \\cdot 5{,}0}{2\\pi \\cdot 0{,}020} = 5{,}0 \\times 10^{-5}$ T."),
  ("Um solenoide tem 300 voltas em 15 cm e corrente de 0,50 A. Qual o campo dentro dele?",
   "$B = 4\\pi \\times 10^{-7} \\cdot \\dfrac{300 \\cdot 0{,}50}{0{,}15} \\approx 1{,}3 \\times 10^{-3}$ T (cerca de 1,3 mT)."),
 ],
 EXPERIMENTO=dict(
  titulo="O eletroímã mais forte",
  tempo="1 período em grupos de 4",
  pergunta="Como o número de voltas e a corrente afetam a força de um eletroímã?",
  hipoteses="- \"Mais voltas, mais força, na mesma proporção.\"\n- \"O prego sozinho já atrai.\"\n- \"Mais pilhas não mudam nada.\"",
  materiais="Prego grande de ferro (cerca de 10 cm), 3 m de fio de cobre esmaltado fino (ou fio comum fino), 2 pilhas AA com suporte, fita adesiva, lixa (para descascar as pontas), uma caixinha de clipes.",
  seguranca="O fio esquenta: ligue só por **5 segundos** de cada vez e solte. Não use tomada. Desconecte entre as medidas.",
  procedimento="1. Teste o prego sem fio: ele atrai clipes?\n2. Enrole 10 voltas no prego, ligue a 1 pilha por 5 s e conte quantos clipes ele levanta.\n3. Repita com 20, 30 e 40 voltas (1 pilha).\n4. Com 40 voltas, use 2 pilhas em série.\n5. Desligue: os clipes caem? Algum fica preso?",
  tabela=(["Voltas", "Pilhas", "Clipes (1ª)", "Clipes (2ª)", "Média"], 6),
  analise="1. Faça o gráfico clipes × voltas. O número de clipes cresce em proporção?\n2. O que aumentar a corrente (2 pilhas) fez?\n3. Por que alguns clipes ficam presos depois de desligar? (Imantação residual do prego.)\n4. Compare com $B = \\mu_0 N i/L$.",
  esperado="Sem corrente, o prego quase não atrai. O número de clipes cresce com as voltas e com a corrente (2 pilhas), mas não exatamente em proporção (o ferro satura e as pilhas perdem tensão com a corrente). Ao desligar, quase todos caem; o prego pode ficar levemente imantado.",
  retomada="- **Corrente cria campo** (Oersted).\n- **Solenoide**: $B \\propto N\\,i$.\n- **Núcleo de ferro** e usos do eletroímã.",
  sem_laboratorio="Use a simulação de Oersted: aumente a corrente no fio e no solenoide, registre a leitura do campo para 5 correntes e verifique que $B$ é proporcional a $i$.",
 ),
 PLANO_B="Faça a experiência de Oersted com uma pilha, um fio e uma bússola sobre a mesa (ligar só por segundos). Desenhe o fio com círculos e o solenoide (Quadro 1 e 2).",
 SAIDA="\"Como transformar um prego comum num ímã que liga e desliga?\" (Enrolar fio e passar corrente: eletroímã.)",
)

D_FM = d('0 0 330 100', ''.join(t(30 + 36 * (k % 8), 20 + 26 * (k // 8), '×') for k in range(24)) + c(120, 70, 8, '+') + s(130, 70, 175, 70) + s(120, 60, 120, 25) + t(180, 74, 'v', 'start') + t(128, 30, 'F', 'start') + t(270, 96, '× B entrando'), 330)

GUIAS['forca-magnetica'] = dict(
 OBJETIVO="Calcular a força magnética em carga ($F = |q|vB\\,\\text{sen}\\,\\theta$) e em fio ($F = BiL\\,\\text{sen}\\,\\theta$), prever a direção pela mão direita e explicar motor e alto-falante.",
 PRE_REQUISITOS="Campo magnético de ímãs e correntes; força centrípeta (2ª série).",
 QUADROS=[
  ("Quadro 1 · Força na carga em movimento", r"""
## Força magnética

Uma carga **em movimento** num campo magnético sofre força **perpendicular** à velocidade e ao campo.

$$F = |q|\,v\,B\,\text{sen}\,\theta$$

- $q$: carga (C); $v$: velocidade (m/s); $B$: campo (T); $\theta$: ângulo entre $\vec v$ e $\vec B$
- **Sem força:** carga **parada** ($v = 0$) ou movendo-se **paralela** ao campo ($\theta = 0°$).
- Força máxima com $\theta = 90°$.
""" + D_FM + r"""
**Mão direita espalmada:** polegar na velocidade, demais dedos no campo; a palma empurra no sentido da força (carga **positiva**). Carga negativa: sentido oposto.

**Movimento circular:** a força é sempre perpendicular à velocidade: muda a **direção**, não a rapidez. Com $\theta = 90°$, a carga faz um círculo de raio

$$r = \frac{m\,v}{|q|\,B}$$
"""),
  ("Quadro 2 · Força no fio, motor e alto-falante", r"""
## Força num fio com corrente

$$F = B\,i\,L\,\text{sen}\,\theta$$

- $i$: corrente (A); $L$: comprimento do fio dentro do campo (m); $\theta$: ângulo entre fio e campo

**Exemplo.** Próton ($m = 1{,}67 \times 10^{-27}$ kg) a $1{,}0 \times 10^6$ m/s, perpendicular a 0,10 T:

1. $F = 1{,}6 \times 10^{-19} \cdot 10^6 \cdot 0{,}10 = 1{,}6 \times 10^{-14}$ N
2. $r = \dfrac{1{,}67 \times 10^{-27} \cdot 10^6}{1{,}6 \times 10^{-19} \cdot 0{,}10} \approx 0{,}10$ m

**Motor elétrico:** uma espira com corrente entre ímãs recebe forças opostas nos dois lados e **gira**. Um comutador inverte a corrente a cada meia volta para o giro continuar.

**Alto-falante:** a corrente do som varia numa bobina presa ao cone, perto de um ímã; a força muda junto e o cone **vibra**.

**Atenção:** a força magnética não aponta na direção do campo · ímã não atrai carga parada.
""")],
 DUVIDAS=[
  ("Por que a força não aponta na direção do campo, como na elétrica?", "É uma característica da força magnética: ela é sempre perpendicular ao campo e à velocidade. Por isso as cargas fazem curvas, não vão em direção ao polo."),
  ("Um ímã atrai uma carga elétrica parada?", "Não. Só cargas em movimento sentem força magnética."),
  ("Se a força magnética não muda a rapidez, ela faz trabalho?", "Não. Força sempre perpendicular ao movimento não realiza trabalho: só muda a direção."),
  ("Como o motor sabe para que lado girar?", "Pelo sentido da corrente e do campo. Invertendo a corrente (ou o ímã), o motor gira ao contrário."),
  ("O que isso tem a ver com auroras?", "Partículas carregadas do Sol fazem espirais em volta das linhas do campo da Terra e são guiadas para os polos, onde excitam o ar e produzem as auroras."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um elétron entra a $2{,}0 \\times 10^6$ m/s perpendicular a um campo de 0,050 T. Calcule a força e o raio ($m = 9{,}1 \\times 10^{-31}$ kg).",
   "$F = 1{,}6 \\times 10^{-19} \\cdot 2{,}0 \\times 10^6 \\cdot 0{,}050 = 1{,}6 \\times 10^{-14}$ N; $r = \\dfrac{9{,}1 \\times 10^{-31} \\cdot 2{,}0 \\times 10^6}{1{,}6 \\times 10^{-19} \\cdot 0{,}050} \\approx 2{,}3 \\times 10^{-4}$ m (0,23 mm)."),
  ("Um fio de 0,50 m com 4,0 A faz 30° com um campo de 0,20 T. Qual a força?",
   "$F = BiL\\,\\text{sen}\\,30° = 0{,}20 \\cdot 4{,}0 \\cdot 0{,}50 \\cdot 0{,}50 = 0{,}20$ N."),
 ],
 EXPERIMENTO=dict(
  titulo="O motor mais simples do mundo",
  tempo="1 período em grupos de 4",
  pergunta="Do que depende o sentido e a rapidez do giro de um motor homopolar?",
  hipoteses="- \"Gira sempre para o mesmo lado.\"\n- \"Virar o ímã não muda nada.\"\n- \"Mais ímãs, mais rápido.\"",
  materiais="Pilha AA, 1 a 3 ímãs de neodímio em disco (do diâmetro da pilha), 20 cm de fio de cobre desencapado e rígido (cerca de 1 mm), alicate, cronômetro.",
  seguranca="O fio fecha um curto na pilha e **esquenta**: deixe montado só alguns segundos por vez. Ímãs de neodímio prendem os dedos. Não use baterias de lítio.",
  procedimento="1. Encaixe a pilha em pé sobre o ímã (polo − no ímã).\n2. Dobre o fio em forma de \"coração\": o topo encosta no + da pilha e as pontas tocam de leve a lateral do ímã.\n3. Observe o sentido do giro (horário ou anti-horário, visto de cima) e conte as voltas em 10 s.\n4. Vire o ímã de cabeça para baixo e repita.\n5. Use 2 e 3 ímãs empilhados.",
  tabela=(["Montagem", "Sentido do giro", "Voltas em 10 s", "Observações"], 5),
  analise="1. O que inverteu o sentido do giro? Explique com a força magnética.\n2. Mais ímãs mudaram a rapidez? Por quê?\n3. Onde a corrente passa perpendicular ao campo no seu motor?\n4. Por que o fio esquenta?",
  esperado="Virar o ímã inverte o campo e o sentido do giro. Mais ímãs costumam aumentar a rapidez (campo maior, força maior), até o atrito e a resistência limitarem. A força aparece onde a corrente atravessa o campo do ímã, na parte de baixo do fio. O fio esquenta porque a corrente é grande (curto-circuito).",
  retomada="- **Força magnética em corrente:** $F = BiL\\,\\text{sen}\\,\\theta$.\n- **Inverter** corrente ou campo inverte a força.\n- **Motor:** eletricidade → movimento (e calor pelo efeito Joule).",
  sem_laboratorio="Use a simulação de força magnética: com cargas + e −, inverta o campo e varie a velocidade; registre o raio relativo do círculo e verifique que ele cresce com $v$ e diminui com $B$.",
 ),
 PLANO_B="Desenhe o campo com ×, a carga e a mão direita (Quadro 1). Mostre um alto-falante velho ou fone desmontado, com o ímã e a bobina.",
 SAIDA="\"Uma carga está parada entre os polos de um ímã. Ela sente força magnética? E se estiver se movendo paralela às linhas?\" (Não, nos dois casos.)",
)

D_TRANSF = d('0 0 330 100', p('M110 15h110v70H110z', 6) + ''.join(p(f'M100 {25+7*k}h20', 1.5) for k in range(8)) + ''.join(p(f'M210 {35+7*k}h20', 1.5) for k in range(4))
    + t(60, 45, 'primário') + t(60, 60, 'Np, Vp') + t(275, 45, 'secundário') + t(275, 60, 'Ns, Vs') + t(165, 98, 'núcleo de ferro'), 330)

GUIAS['geradores-transformadores-ca'] = dict(
 OBJETIVO="Explicar como um gerador produz corrente alternada, usar $V_s/V_p = N_s/N_p$ e justificar a transmissão em alta tensão.",
 PRE_REQUISITOS="Indução eletromagnética e Lei de Faraday.",
 QUADROS=[
  ("Quadro 1 · Gerador e corrente alternada", r"""
## Gerador de corrente alternada

Numa usina, a turbina (água, vapor, vento) faz **bobinas girarem num campo magnético** (ou ímãs girarem dentro de bobinas).

- O ângulo muda → o **fluxo varia** → aparece tensão por **indução** (Faraday).
- A tensão muda de sinal a cada meia volta: **corrente alternada (CA)**, em forma de senoide.
""" + d('0 0 330 80', eixos(20, 5, 290, 60, 't', 'U') + onda(20, 35, 280, 25, 140, 2.5) + t(160, 78, 'tensão alternada (senoide)'), 330) + r"""
- **CC** (pilha, bateria): sempre no mesmo sentido. **CA** (tomada): muda de sentido.
- No Brasil, a rede tem **60 Hz** (60 ciclos por segundo) e a tomada tem 127 V ou 220 V, conforme a cidade.

**Transformações de energia na usina:** hidrelétrica (potencial da água → movimento → elétrica); termelétrica (química → térmica → movimento → elétrica); eólica (vento → movimento → elétrica).
"""),
  ("Quadro 2 · Transformador e transmissão", r"""
## Transformador
""" + D_TRANSF + r"""
Duas bobinas no mesmo **núcleo de ferro**. A CA no primário cria fluxo variável, que induz tensão no secundário.

$$\frac{V_s}{V_p} = \frac{N_s}{N_p} \qquad V_p\,i_p \approx V_s\,i_s \ (\text{ideal})$$

- Mais voltas no secundário: **elevador**. Menos: **abaixador**.
- Se a tensão sobe, a corrente cai (a potência não aumenta).
- **Com corrente contínua não funciona:** o fluxo não varia.

**Exemplo.** 220 V e 1 100 voltas no primário; para 12 V: $N_s = 1\,100 \cdot 12/220 = 60$ voltas. Com 2,0 A no secundário: $i_p = 24/220 \approx 0{,}11$ A.

**Transmissão em alta tensão:** a perda nos fios é $R\,i^2$. Para a mesma potência ($P = Ui$), tensão alta → corrente baixa → **perda muito menor**. A usina eleva a tensão; subestações e postes a abaixam.

**Atenção:** transformador não cria energia · não funciona com pilha.
""")],
 DUVIDAS=[
  ("Por que a tomada é alternada e não contínua?", "Porque o gerador girando já produz CA naturalmente e porque só com CA os transformadores funcionam, permitindo transmitir em alta tensão com pouca perda."),
  ("O transformador elevador aumenta a energia?", "Não. Aumenta a tensão e diminui a corrente; a potência fica igual (no real, um pouco menor)."),
  ("O que quer dizer 60 Hz?", "A corrente muda de sentido e volta 60 vezes por segundo. A tensão completa 60 ciclos de senoide a cada segundo."),
  ("Por que o carregador de celular esquenta?", "Ele tem um conversor que abaixa a tensão e transforma CA em CC; parte da energia vira calor."),
  ("Se a alta tensão é perigosa, por que usar?", "Porque reduz muito as perdas nos fios. Por isso as linhas ficam altas, isoladas e longe das pessoas, e a tensão é abaixada antes de chegar às casas."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um transformador tem 120 voltas no primário e 1 200 no secundário. Ligado a 12 V (CA) com 2,0 A no primário, quais a tensão e a corrente no secundário (ideal)?",
   "$V_s = 12 \\cdot 1\\,200/120 = 120$ V (elevador); $i_s = 2{,}0 \\cdot 120/1\\,200 = 0{,}20$ A. Potência: 24 W nos dois lados."),
  ("Uma linha com resistência de 5,0 Ω transmite 1,0 MW. Calcule a perda nos fios a 10 kV e a 100 kV.",
   "A 10 kV: $i = 100$ A, perda $= 5{,}0 \\cdot 100^2 = 50$ kW (5%). A 100 kV: $i = 10$ A, perda $= 5{,}0 \\cdot 10^2 = 500$ W (0,05%). Tensão 10 vezes maior, perda 100 vezes menor."),
 ],
 EXPERIMENTO=dict(
  titulo="Girando um motor para gerar eletricidade",
  tempo="1 período em grupos de 4",
  pergunta="Um motor de brinquedo pode funcionar ao contrário, como gerador? A tensão depende da rapidez do giro?",
  hipoteses="- \"Motor só consome energia, não gera.\"\n- \"Girar mais rápido dá mais tensão.\"\n- \"O sentido do giro não importa.\"",
  materiais="Motor de corrente contínua de brinquedo (3 a 6 V), barbante de 50 cm enrolado no eixo (ou um carretel colado), LED vermelho, multímetro (escala 20 V DC), cronômetro.",
  seguranca="Atividade segura. Cuidado para o barbante não enroscar nos dedos.",
  procedimento="1. Ligue o multímetro aos fios do motor.\n2. Puxe o barbante devagar (cerca de 2 s) e anote a tensão máxima.\n3. Puxe em 1 s e depois o mais rápido possível. Anote.\n4. Gire no sentido contrário: o sinal da tensão muda?\n5. Troque o multímetro pelo LED e tente acendê-lo.",
  tabela=(["Puxada", "Tempo da puxada (s)", "Tensão máxima (V)", "Sinal (+ ou −)"], 6),
  analise="1. A tensão aumentou com a rapidez do giro? Relacione com $\\varepsilon = N\\,\\Delta\\Phi/\\Delta t$.\n2. Por que o sinal inverte ao girar ao contrário?\n3. O LED acende só para um lado? Por quê?\n4. Que transformações de energia aconteceram?",
  esperado="Girar mais rápido dá tensão maior (o fluxo varia mais depressa). Inverter o giro inverte o sinal. O LED só acende num sentido (deixa passar corrente num sentido só). Energia: movimento da mão → elétrica → luz e calor.",
  retomada="- **Indução** e Lei de Faraday no gerador.\n- **Motor e gerador** são a mesma máquina funcionando ao contrário.\n- **Transformações de energia** na usina.",
  sem_laboratorio="Use a simulação de gerador e transformador: veja a senoide no modo gerador; no transformador, varie Np e Ns, registre Vs para 4 combinações e confira $V_s/V_p = N_s/N_p$; troque por pilha e explique o zero.",
 ),
 PLANO_B="Desenhe a senoide e o transformador (Quadros 1 e 2) e faça com a turma a tabela da transmissão (10 kV × 100 kV), mostrando a perda cair. Uma foto de transformador de poste ajuda.",
 SAIDA="\"Por que um transformador ligado numa pilha não funciona?\" (Com corrente contínua o fluxo não varia: não há indução.)",
)

# ======================================================================= Ondas sonoras
D_SOM = d('0 0 330 90', ''.join(l(20 + k * (6 if (k // 4) % 2 == 0 else 12), 15, 20 + k * (6 if (k // 4) % 2 == 0 else 12), 55, 1.5) for k in range(0)) +
    ''.join(l(x, 15, x, 55, 1.5) for x in [20, 25, 30, 35, 40, 60, 80, 100, 105, 110, 115, 120, 140, 160, 180, 185, 190, 195, 200, 220, 240, 260, 265, 270, 275, 280, 300])
    + t(28, 72, 'compressão', 'middle', 10) + t(72, 72, 'rarefação', 'middle', 10) + s(120, 84, 220, 84) + t(170, 80, 'propagação', 'middle', 10), 330)

GUIAS['ondas-sonoras'] = dict(
 OBJETIVO="Caracterizar o som como onda mecânica longitudinal, relacionar altura, intensidade e timbre às grandezas da onda e usar $v = \\lambda f$.",
 PRE_REQUISITOS="Elementos de uma onda (2ª série): amplitude, frequência, comprimento de onda.",
 QUADROS=[
  ("Quadro 1 · O que é o som", r"""
## Som: uma onda mecânica

- O som é uma **onda mecânica**: precisa de um **meio material** (ar, água, sólidos). **Não se propaga no vácuo.**
- No ar, é **longitudinal**: as partículas oscilam na **mesma direção** da propagação, formando **compressões** e **rarefações**.
- As partículas não viajam com o som; elas vibram no lugar e passam a energia adiante.
""" + D_SOM + r"""
**Velocidade do som:** no ar, cerca de 340 m/s (a 20 °C, aproximadamente); na água, cerca de 1 500 m/s; em sólidos, ainda maior.

$$v = \lambda\,f \qquad T = \frac{1}{f}$$

- $v$: velocidade (m/s); $\lambda$: comprimento de onda (m); $f$: frequência (Hz); $T$: período (s)
- No mesmo meio, $v$ é a mesma: frequência maior → comprimento de onda menor.

**Exemplo.** $f = 425$ Hz no ar: $\lambda = 340/425 = 0{,}80$ m.
"""),
  ("Quadro 2 · Qualidades do som", r"""
## Altura, intensidade e timbre

| Qualidade | O que é | Depende de |
|---|---|---|
| **Altura** | grave ou agudo | **frequência** (maior $f$ → mais agudo) |
| **Intensidade** | forte ou fraco ("volume") | **amplitude** (energia que chega por segundo) |
| **Timbre** | o que distingue instrumentos e vozes | **forma da onda** (mistura de frequências) |

- Audição humana: de cerca de **20 Hz a 20 000 Hz**. Abaixo: **infrassom**; acima: **ultrassom** (morcegos, exames de imagem).
- Nível sonoro em **decibéis (dB)**: exposição longa acima de cerca de 85 dB pode lesar a audição (fones no máximo, shows).

**Gráfico pressão × tempo:** mostra como o som varia num ponto; não é o caminho das partículas.

**Atenção:** "alto" em Física quer dizer **agudo**, não forte · aumentar o volume muda a amplitude, não a frequência.
""")],
 DUVIDAS=[
  ("No espaço dá para ouvir uma explosão?", "Não. No vácuo não há meio para o som se propagar. Nos filmes, o barulho é acrescentado."),
  ("\"Fala mais alto\" é o mesmo que \"fala mais agudo\"?", "No dia a dia, \"alto\" quer dizer forte. Em Física, alto é **agudo** (frequência maior) e forte é **intensidade** (amplitude maior)."),
  ("O ar vai junto com o som até meu ouvido?", "Não. Cada camada de ar vibra no lugar e empurra a seguinte. O que viaja é a energia (a perturbação)."),
  ("Por que o som chega antes pelo trilho do que pelo ar?", "O som é mais rápido em sólidos: as partículas estão mais ligadas e passam a vibração mais depressa."),
  ("Por que reconheço a voz de alguém mesmo na mesma nota de outra pessoa?", "Pelo timbre: cada voz mistura frequências de um jeito próprio."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um som de 170 Hz se propaga no ar (340 m/s). Qual o comprimento de onda?",
   "$\\lambda = v/f = 340/170 = 2{,}0$ m."),
  ("Você vê um relâmpago e ouve o trovão 3,0 s depois. A que distância caiu o raio? (A luz chega quase instantaneamente.)",
   "$d = v\\,\\Delta t = 340 \\cdot 3{,}0 \\approx 1\\,000$ m, cerca de 1 km. Regra prática: cerca de 3 segundos por quilômetro."),
 ],
 EXPERIMENTO=dict(
  titulo="Garrafas musicais",
  tempo="1 período em grupos de 4",
  pergunta="Como a quantidade de água numa garrafa muda o som produzido ao soprar e ao bater nela?",
  hipoteses="- \"Mais água, sempre mais agudo.\"\n- \"Soprar e bater dão o mesmo resultado.\"\n- \"A garrafa vazia é a mais aguda.\"",
  materiais="5 garrafas de vidro iguais, água, régua, colher de metal, celular com aplicativo afinador ou analisador de frequência (gratuito; opcional).",
  seguranca="Cuidado com vidro: bata de leve, com a colher, e mantenha as garrafas na mesa. Se uma trincar, pare e avise.",
  procedimento="1. Coloque alturas de água diferentes nas garrafas (0, 5, 10, 15 e 20 cm) e meça também a altura da coluna de ar acima da água.\n2. Sopre na boca de cada garrafa e anote a frequência (aplicativo) ou ordene do mais grave ao mais agudo pelo ouvido.\n3. Bata em cada garrafa com a colher e repita.",
  tabela=(["Altura da água (cm)", "Coluna de ar (cm)", "Soprando: frequência (Hz) ou ordem", "Batendo: frequência (Hz) ou ordem"], 5),
  analise="1. Soprando, o som fica mais agudo com mais ou menos água? E batendo?\n2. Por que os dois resultados são opostos? (O que vibra em cada caso?)\n3. Soprando, faça o gráfico frequência × coluna de ar. Que relação aparece?\n4. Como um músico afinaria essas garrafas para tocar uma escala?",
  esperado="Soprando, vibra a **coluna de ar**: menos ar (mais água) → som mais agudo. Batendo, vibra o **vidro com a água**: mais água → som mais grave (mais massa vibrando). A frequência ao soprar cresce quando a coluna de ar diminui (aproximadamente inversamente proporcional).",
  retomada="- **Altura** depende da **frequência**.\n- O som é produzido por algo que **vibra** e precisa de **meio**.\n- $v = \\lambda f$: coluna de ar menor → $\\lambda$ menor → $f$ maior.",
  sem_laboratorio="Use a simulação de som da aula: varie a frequência mantendo a amplitude e depois a amplitude mantendo a frequência; registre o que muda no gráfico e na sensação (grave/agudo, forte/fraco).",
 ),
 PLANO_B="Desenhe compressões e rarefações (Quadro 1) e a tabela das qualidades (Quadro 2). Use um elástico esticado ou régua vibrando na beira da mesa para mostrar grave e agudo.",
 SAIDA="\"Se eu aumentar o volume de uma música, a nota fica mais aguda?\" (Não: muda a amplitude, não a frequência.)",
)

D_DOP = d('0 0 330 90', ''.join(c(130 + 6 * k, 45, 12 + 12 * k) for k in range(5)) + c(160, 45, 4, '', '#111') + s(160, 45, 185, 45) + t(60, 86, 'atrás: frentes espaçadas (grave)', 'middle', 10) + t(270, 86, 'na frente: juntas (agudo)', 'middle', 10), 330)

GUIAS['fenomenos-sonoros-doppler'] = dict(
 OBJETIVO="Explicar reflexão (eco), absorção, difração, interferência e ressonância do som e calcular a frequência percebida no efeito Doppler (fonte móvel).",
 PRE_REQUISITOS="Ondas sonoras e $v = \\lambda f$.",
 QUADROS=[
  ("Quadro 1 · Fenômenos sonoros", r"""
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
"""),
  ("Quadro 2 · Efeito Doppler", r"""
## Efeito Doppler

Quando a fonte se move, as frentes de onda ficam **mais juntas na frente** e **mais espaçadas atrás**.
""" + D_DOP + r"""
- **Aproximando:** o observador recebe frequência **maior** (mais agudo).
- **Afastando:** frequência **menor** (mais grave).
- A fonte **não muda de nota**: muda o intervalo de chegada das frentes.

Fonte móvel, observador parado, ar parado:

$$\text{aproximação: } f_o = f\,\frac{v}{v - v_f} \qquad \text{afastamento: } f_o = f\,\frac{v}{v + v_f}$$

- $f$: frequência emitida; $f_o$: percebida (Hz); $v$: velocidade do som (m/s); $v_f$: velocidade da fonte (m/s)

**Exemplo.** Sirene de 450 Hz se aproxima a 34 m/s ($v = 340$ m/s): $f_o = 450 \cdot \dfrac{340}{306} = 500$ Hz.

**Usos:** radar de velocidade, exames de fluxo de sangue, astronomia (galáxias se afastando).

**Atenção:** confira o resultado: aproximando, $f_o > f$ · no eco, divida o tempo por 2.
""")],
 DUVIDAS=[
  ("A sirene muda de som de verdade quando passa?", "Não. Ela emite sempre a mesma frequência. O que muda é a frequência que chega ao seu ouvido, por causa do movimento."),
  ("Por que dividir por 2 no eco?", "O tempo medido é de ida e volta. A distância até o obstáculo é só a ida."),
  ("Por que ouço a música da festa vizinha, mas só os graves?", "Os sons graves (λ grande) contornam melhor os obstáculos (difração) e são menos absorvidos pelas paredes."),
  ("Por que o banheiro faz minha voz soar melhor?", "Paredes lisas refletem muito (reverberação) e reforçam algumas frequências (ressonância do ambiente)."),
  ("O Doppler só acontece com som?", "Não. Acontece com qualquer onda: radar da polícia (ondas de rádio) e luz de galáxias, que fica mais avermelhada quando elas se afastam."),
 ],
 EXEMPLOS_EXTRA=[
  ("Você grita diante de um paredão e ouve o eco 0,50 s depois. A que distância está o paredão? ($v = 340$ m/s)",
   "$d = \\dfrac{340 \\cdot 0{,}50}{2} = 85$ m."),
  ("A mesma sirene de 450 Hz se afasta a 34 m/s. Que frequência o observador percebe?",
   "$f_o = 450 \\cdot \\dfrac{340}{340 + 34} = 450 \\cdot \\dfrac{340}{374} \\approx 409$ Hz, mais grave que 450 Hz."),
 ],
 EXPERIMENTO=dict(
  titulo="Medindo a velocidade do som com palmas",
  tempo="1 período, com a turma no pátio ou quadra (precisa de um muro grande)",
  pergunta="É possível medir a velocidade do som só com um muro, uma trena e um cronômetro?",
  hipoteses="- \"O som é instantâneo, não dá para medir.\"\n- \"Vamos achar algo perto de 340 m/s.\"\n- \"O vento muda muito o resultado.\"",
  materiais="Muro grande e plano (muro da escola, prédio), trena ou passos medidos, cronômetro do celular, caderno.",
  seguranca="Faça em área livre da escola, longe da rua. Combine sinais para não atrapalhar outras turmas.",
  procedimento="1. Fique a cerca de 50 m do muro e meça a distância $d$ (passos de 1 m ou trena).\n2. Um aluno bate palmas num ritmo que faça cada palma coincidir com o eco da anterior.\n3. Outro cronometra 20 palmas nesse ritmo.\n4. O intervalo entre palmas ($T$ = tempo total ÷ 20) é o tempo de ida e volta: $v = 2d/T$.\n5. Repita 3 vezes com alunos diferentes.",
  tabela=(["Tentativa", "Distância d (m)", "Tempo de 20 palmas (s)", "T (s)", "v = 2d/T (m/s)"], 4),
  analise="1. Calcule a média das velocidades. Ficou perto do valor de referência (cerca de 340 m/s)?\n2. Por que cronometrar 20 palmas, e não só uma?\n3. Quais são as maiores fontes de erro (ritmo, distância, reação)?\n4. O que mudaria num dia muito quente?",
  esperado="Valores entre cerca de 300 e 380 m/s, com média próxima de 340 m/s. Cronometrar várias palmas reduz o erro de reação. Erros: acertar o ritmo exato, medir a distância, eco de outras paredes. Em dias mais quentes o som é um pouco mais rápido.",
  retomada="- **Reflexão** e **eco**: $d = v\\,\\Delta t/2$.\n- O som tem **velocidade finita**, que depende do meio.\n- **Medida** com média e discussão de erros.",
  sem_laboratorio="Use a simulação de Doppler: com a fonte parada, aproximando e afastando, registre a frequência percebida para 3 velocidades e compare com a fórmula. Depois resolva o eco com o tempo do trovão (3 s por km).",
 ),
 PLANO_B="Desenhe as frentes de onda da fonte em movimento (Quadro 2) e imite uma sirene passando. Para eco, use a regra do trovão.",
 SAIDA="\"Uma ambulância passa por você. O som fica mais agudo antes ou depois de passar?\" (Antes, enquanto se aproxima.)",
)
