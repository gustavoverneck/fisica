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
