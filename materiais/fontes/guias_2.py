"""
Conteúdo do guia do professor da 2ª série (ver docs/ia/05-materiais.md, seção "Guia do professor").
GUIAS[slug] = dict(QUADROS, OBJETIVO, PRE_REQUISITOS, DUVIDAS, EXEMPLOS_EXTRA, EXPERIMENTO, PLANO_B, SAIDA).
Contas conferidas rodando o cálculo.
"""
from desenhos_quadro import *

GUIAS = {}

# ======================================================================= Gravitação e astronomia
D_MODELOS = d('0 0 330 110',
    c(55, 55, 9) + t(55, 59, 'T', tam=10) + c(55, 55, 30) + c(55, 55, 45) + c(85, 55, 5) + c(85, 55, 10) + t(55, 108, 'Ptolomeu: Terra no centro')
    + c(200, 55, 10) + t(200, 59, 'S', tam=10) + c(200, 55, 28) + c(200, 55, 45) + c(228, 55, 5) + c(155, 55, 5) + t(200, 108, 'Copérnico: Sol no centro')
    + t(300, 30, 'Kepler:', 'middle', 11) + p('M270 55a30 18 0 1 0 60 0a30 18 0 1 0 -60 0', 1.5) + c(285, 55, 4, '', '#111') + t(300, 95, 'elipse', 'middle', 11), 330)
D_VENUS = d('0 0 330 90', c(165, 30, 9) + t(165, 34, 'Sol', tam=9) + c(165, 30, 26) + c(191, 30, 6) + c(139, 30, 6) + c(165, 56, 6) + c(165, 85, 7) + t(178, 88, 'Terra', 'start', 10)
    + t(20, 40, 'Vênus em volta do Sol:', 'start', 11) + t(20, 56, 'fases completas, de', 'start', 11) + t(20, 72, 'cheia a nova', 'start', 11), 330)

GUIAS['modelos-planetarios'] = dict(
 OBJETIVO="Comparar modelos planetários (Ptolomeu, Copérnico, Tycho, Kepler) e julgar cada um pelas evidências que explica ou não explica.",
 PRE_REQUISITOS="Movimento aparente do Sol e da Lua no céu (conhecimento do dia a dia).",
 QUADROS=[
  ("Quadro 1 · Modelos do céu", r"""
## Modelos planetários

**Modelo científico:** representação simplificada que **explica** o que observamos e permite **prever** novas observações. Uma mesma aparência pode ser explicada por mais de um modelo; a escolha depende das **evidências**.
""" + D_MODELOS + r"""
- **Ptolomeu** (séc. II): Terra imóvel no centro (**geocêntrico**); planetas em círculos sobre círculos (**epiciclos**). Previa bem as posições por séculos.
- **Copérnico** (séc. XVI): Sol no centro (**heliocêntrico**); a Terra gira em torno do Sol e de si mesma; ainda com círculos.
- **Tycho Brahe:** Terra imóvel, Sol gira em torno dela e os outros planetas em torno do Sol. Fez as medidas mais precisas da época, a olho nu.
- **Kepler:** com os dados de Tycho, órbitas **elípticas** com o Sol num foco.

**Movimento retrógrado de Marte:** às vezes Marte parece "voltar" no céu. No heliocêntrico, é efeito da Terra ultrapassando Marte na órbita.
"""),
  ("Quadro 2 · Evidências e ciência em construção", r"""
## O que as observações decidiram

**Galileu, com a luneta (1610):**

- **Luas de Júpiter:** nem tudo gira em torno da Terra.
- **Fases de Vênus completas:** Vênus mostra fases de cheia a nova, o que exige que gire em torno do **Sol**.
""" + D_VENUS + r"""
- As fases de Vênus **derrubam** o modelo de Ptolomeu clássico, mas **não decidem** sozinhas entre Copérnico e Tycho (os dois põem Vênus em volta do Sol).

**A ciência é construção coletiva:** astrônomos de muitas culturas contribuíram, como al-Tusi (Pérsia), que reformulou partes do modelo ptolomaico, e Maria Cunitz (Silésia), que tornou mais acessíveis os cálculos baseados em Kepler.

**Como julgar um modelo:** hipótese → previsão → comparação com dados → revisão.

**Atenção:** "Copérnico estava certo e Ptolomeu errado" é simplificar demais: cada modelo respondia às evidências de sua época.
""")],
 DUVIDAS=[
  ("Se Ptolomeu estava errado, como o modelo dele funcionou por mais de mil anos?", "Ele previa bem as posições dos planetas no céu. Um modelo pode prever bem e ainda assim ter uma ideia errada sobre como as coisas são."),
  ("Por que demorou tanto para aceitarem o Sol no centro?", "Não sentimos a Terra se mover, e não havia instrumentos para medir evidências decisivas. A luneta (1610) e as leis de Kepler e de Newton mudaram o quadro."),
  ("Movimento retrógrado quer dizer que Marte anda para trás?", "Não. É aparente: a Terra, mais rápida, ultrapassa Marte, e ele parece recuar no fundo de estrelas, como um carro mais lento visto de outro que o ultrapassa."),
  ("O modelo de Tycho era bobo?", "Não. Ele explicava as fases de Vênus e mantinha a Terra imóvel, o que parecia de acordo com a experiência. Foi superado por outras evidências e pela física de Newton."),
  ("Hoje o Sol é o centro do Universo?", "Não. O Sol é o centro do Sistema Solar; ele mesmo gira em torno do centro da nossa galáxia, que é uma entre bilhões."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um telescópio mostra Vênus quase \"cheia\" e pequena (longe). Que modelos sobrevivem a esse dado?",
   "Copérnico e Tycho (Vênus gira em torno do Sol e pode ficar do lado oposto, mostrando a face iluminada). Ptolomeu clássico não: nele Vênus fica sempre entre a Terra e o Sol e só mostraria fases finas."),
  ("Explique o movimento retrógrado de Marte com uma analogia de trânsito.",
   "Dois carros na mesma direção: quando o seu, mais rápido (Terra), ultrapassa outro (Marte), o outro parece andar para trás em relação às árvores ao fundo (estrelas). Depois volta a parecer avançar."),
 ],
 EXPERIMENTO=dict(
  titulo="As fases de Vênus na sala",
  tempo="1 período em grupos de 4 (sala escurecida)",
  pergunta="Que fases um observador na Terra veria em Vênus em cada modelo? Os desenhos de Galileu combinam com qual?",
  hipoteses="- \"Vênus muda de fase igual à Lua em qualquer modelo.\"\n- \"No modelo de Ptolomeu, Vênus aparece cheia.\"\n- \"O tamanho aparente não muda.\"",
  materiais="Uma lâmpada ou lanterna forte (Sol) no centro da mesa, uma bola de isopor branca num palito (Vênus), celular para fotografar do ponto da \"Terra\", régua.",
  seguranca="Não olhe direto para a lâmpada. Cuidado com fios no chão.",
  procedimento="1. **Modelo heliocêntrico:** Vênus gira em volta da lâmpada a 40 cm; a câmera (Terra) fica fixa a 1 m da lâmpada. Fotografe Vênus em 6 posições da órbita.\n2. **Modelo de Ptolomeu:** Vênus sempre entre a Terra e o Sol, num pequeno epiciclo. Fotografe 4 posições.\n3. Meça, nas fotos, o tamanho aparente de Vênus e anote a fase.",
  tabela=(["Modelo", "Posição", "Fase vista (nova, crescente, quarto, quase cheia)", "Tamanho aparente (mm na foto)"], 8),
  analise="1. Em qual modelo aparecem fases quase cheias?\n2. Quando Vênus aparece quase cheia, ela está grande ou pequena? Por quê?\n3. Galileu viu Vênus quase cheia e pequena. Que modelo isso elimina?\n4. Esse dado decide entre Copérnico e Tycho? Por quê?",
  esperado="No heliocêntrico aparecem todas as fases, e a fase quase cheia vem com Vênus pequena (lado oposto do Sol, longe). No ptolomaico só aparecem fases finas (crescente). O dado de Galileu elimina Ptolomeu clássico, mas não distingue Copérnico de Tycho.",
  retomada="- **Modelo** como ferramenta de previsão.\n- **Evidência** decide entre modelos; às vezes não decide sozinha.\n- Fases dependem da posição relativa Sol, astro e observador (igual à Lua).",
  sem_laboratorio="Use a simulação de modelos da aula: alterne entre geocêntrico e heliocêntrico, observe as fases de Vênus e o laço de Marte e registre o que cada modelo prevê.",
 ),
 PLANO_B="Desenhe os três arranjos (Quadro 1) e o Vênus em volta do Sol com suas fases (Quadro 2). Use uma bola e uma lanterna na frente da turma.",
 SAIDA="\"Que observação de Galileu derrubou o modelo de Ptolomeu?\" (As fases completas de Vênus.)",
)

D_MCU = d('0 0 330 110', c(80, 55, 40) + c(80, 55, 2, '', '#111') + l(80, 55, 120, 55) + t(100, 50, 'R') + c(120, 55, 5, '', '#111') + s(120, 55, 120, 15) + t(126, 22, 'v (tangente)', 'start', 10) + s(115, 55, 90, 55) + t(150, 70, 'a (centro)', 'start', 10)
    + t(250, 40, 'T: tempo de 1 volta') + t(250, 60, 'f = 1/T') + t(250, 80, 'v = 2πR/T'), 330)

GUIAS['movimento-circular'] = dict(
 OBJETIVO="Descrever o MCU (período, frequência, velocidades linear e angular), calcular a aceleração e a força centrípeta e identificar quem faz o papel dessa força.",
 PRE_REQUISITOS="Velocidade e aceleração vetoriais; 2ª lei de Newton (1ª série).",
 QUADROS=[
  ("Quadro 1 · Movimento circular uniforme", r"""
## Movimento circular uniforme (MCU)

Trajetória circular com **rapidez constante**. A **direção** da velocidade muda o tempo todo.
""" + D_MCU + r"""
- **Período** ($T$): tempo de uma volta (s). **Frequência** ($f$): voltas por segundo (Hz).

$$f = \frac{1}{T} \qquad \text{rpm} \div 60 = \text{Hz}$$

- **Velocidade linear:** $v = \dfrac{2\pi R}{T}$ (m/s), sempre **tangente** à circunferência.
- **Velocidade angular:** $\omega = \dfrac{2\pi}{T}$ (rad/s). Relação: $v = \omega R$.
- Num mesmo disco, todos os pontos têm o mesmo $T$ e $\omega$; a **borda** tem $v$ maior.

**Aceleração centrípeta:** a velocidade muda de direção, então há aceleração, apontando para o **centro**:

$$a_{cp} = \frac{v^2}{R}$$

**Exemplo.** Roda de 0,35 m com 2 voltas/s: $T = 0{,}5$ s; $\omega = 4\pi \approx 12{,}6$ rad/s; $v = \omega R \approx 4{,}4$ m/s.
"""),
  ("Quadro 2 · Força centrípeta", r"""
## Força centrípeta

Para fazer uma curva, a **resultante** das forças precisa apontar para o centro:

$$F_{cp} = \frac{m\,v^2}{R}$$

- $m$: massa (kg); $v$: velocidade (m/s); $R$: raio (m)
- **Não é uma força nova:** é o papel que uma força real cumpre.

| Situação | Quem faz o papel de força centrípeta |
|---|---|
| Carro na curva plana | atrito entre pneu e asfalto |
| Pedra girando no fio | tração do fio |
| Lua em volta da Terra | gravidade |
| Roupa na centrífuga | normal do tambor |

- **Sem força para o centro**, o corpo segue em linha reta pela **tangente** (a lama que sai da roda).

**Exemplo.** Carro de 1 000 kg, $R = 50$ m, $v = 10$ m/s: $F_{cp} = \dfrac{1\,000 \cdot 10^2}{50} = 2\,000$ N. A 20 m/s: 8 000 N (4 vezes mais).

**Atenção:** dobrar a velocidade quadruplica a força necessária · a "força centrífuga" que sentimos no carro é a nossa inércia, não uma força para fora.
""")],
 DUVIDAS=[
  ("Se a rapidez é constante, como pode ter aceleração?", "Aceleração é mudança de velocidade, e velocidade tem direção. No MCU a direção muda o tempo todo: a aceleração aponta para o centro."),
  ("O que me joga para fora na curva do ônibus?", "Nada te empurra para fora. Seu corpo tende a seguir reto (inércia) enquanto o ônibus vira; para você, parece um empurrão para fora."),
  ("Se cortar o fio, a pedra sai voando para fora (radialmente)?", "Não. Sai pela **tangente**, na direção da velocidade que tinha naquele instante."),
  ("Por que estrada com curva fechada tem limite de velocidade baixo?", "A força necessária cresce com $v^2$. Se o atrito não der conta (pista molhada), o carro sai pela tangente."),
  ("Rpm e Hz são a mesma coisa?", "Medem a mesma ideia (voltas por tempo): rpm por minuto, Hz por segundo. Divida rpm por 60 para obter Hz."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um ventilador gira a 1 200 rpm e as pás têm 0,30 m. Ache $f$, $T$ e a velocidade da ponta da pá.",
   "$f = 1\\,200/60 = 20$ Hz; $T = 0{,}05$ s; $v = 2\\pi R f = 2\\pi \\cdot 0{,}30 \\cdot 20 \\approx 38$ m/s (cerca de 136 km/h)."),
  ("Uma pedra de 0,20 kg gira presa a um fio de 0,50 m a 3,0 m/s numa mesa lisa. Qual a tração no fio?",
   "A tração faz o papel de centrípeta: $T = mv^2/R = 0{,}20 \\cdot 3{,}0^2/0{,}50 = 3{,}6$ N."),
 ],
 EXPERIMENTO=dict(
  titulo="A rolha que gira",
  tempo="1 período em grupos de 4 (no pátio ou espaço livre)",
  pergunta="Mantendo a mesma força no fio, como a velocidade da rolha depende do raio da volta?",
  hipoteses="- \"Raio maior exige girar mais devagar.\"\n- \"A velocidade não muda com o raio.\"\n- \"Raio maior, mais rápido.\"",
  materiais="Tubo de caneta vazio (liso), 1,5 m de linha de náilon, uma rolha ou bolinha de borracha, 5 arruelas iguais (ou porcas), fita colorida para marcar o raio, cronômetro, régua.",
  seguranca="Gire acima da cabeça, longe dos colegas. Use rolha ou borracha (nada duro ou pontudo).",
  procedimento="1. Amarre a rolha numa ponta da linha, passe a linha pelo tubo e pendure as arruelas na outra ponta (elas fornecem a força centrípeta).\n2. Marque com fita o raio de 30 cm na linha, logo abaixo do tubo.\n3. Gire a rolha num círculo horizontal, ajustando a rapidez até a marca ficar parada junto ao tubo.\n4. Cronometre 10 voltas. Repita para raios de 50 cm e 70 cm.",
  tabela=(["Raio R (m)", "Tempo de 10 voltas (s)", "T (s)", "v = 2πR/T (m/s)", "v²/R (m/s²)"], 3),
  analise="1. A rolha precisou girar mais rápido ou mais devagar com raio maior?\n2. A coluna $v^2/R$ ficou aproximadamente constante? Por quê? (A força, o peso das arruelas, não mudou.)\n3. Com o dobro de arruelas e o mesmo raio, o que você espera para $v$?\n4. Quem faz o papel da força centrípeta na rolha?",
  esperado="Com raio maior a rolha precisa de velocidade maior, e $v^2/R$ fica aproximadamente constante (a força das arruelas é a mesma). Diferenças vêm do atrito no tubo e de o círculo não ser exatamente horizontal. Quem faz a força centrípeta é a tração da linha.",
  retomada="- **MCU:** $v = 2\\pi R/T$.\n- **Força centrípeta** $F_{cp} = mv^2/R$ feita por uma força real (tração).\n- Medida de período por **várias voltas** (reduz erro).",
  sem_laboratorio="Use a simulação de MCU: fixe o raio e aumente a velocidade, observe a força necessária; depois solte o objeto e veja a saída pela tangente.",
 ),
 PLANO_B="Gire um balde com um pouco de água (ou uma bolinha num barbante) e desenhe as setas de velocidade e de força (Quadros 1 e 2). Discuta a curva do ônibus.",
 SAIDA="\"Se uma pedra girando no fio se solta, em que direção ela sai?\" (Pela tangente, na direção da velocidade naquele instante.)",
)

D_ELIPSE = d('0 0 330 110', p('M40 55a120 45 0 1 0 240 0a120 45 0 1 0 -240 0', 2) + c(95, 55, 7) + t(95, 80, 'Sol (foco)', 'middle', 10) + c(225, 55, 3, '', '#111') + t(225, 74, 'outro foco', 'middle', 10)
    + p('M95 55L40 55L48 30z', 1.5, '#ddd') + p('M95 55L280 55L276 42z', 1.5, '#ddd') + t(30, 20, 'perto: rápido', 'start', 10) + t(300, 20, 'longe: devagar', 'end', 10), 330)

GUIAS['leis-kepler'] = dict(
 OBJETIVO="Enunciar e aplicar as três leis de Kepler, incluindo $T^2/a^3$ constante, e relacionar velocidade orbital com a distância ao Sol.",
 PRE_REQUISITOS="Modelos planetários; elipse (noção geométrica).",
 QUADROS=[
  ("Quadro 1 · 1ª e 2ª leis", r"""
## Leis de Kepler

Kepler (início do séc. XVII) usou as medidas de Tycho Brahe para descrever **como** os planetas se movem.

**1ª lei (órbitas):** os planetas descrevem **elipses**, com o Sol em um dos **focos**.

- A maioria das órbitas é quase circular (a da Terra é pouco achatada). O desenho é exagerado.
""" + D_ELIPSE + r"""
**2ª lei (áreas):** a reta que liga o Sol ao planeta varre **áreas iguais em tempos iguais**.

- Consequência: **perto do Sol (periélio) o planeta é mais rápido; longe (afélio), mais lento.**
"""),
  ("Quadro 2 · 3ª lei", r"""
## 3ª lei (períodos)

O quadrado do período é proporcional ao cubo do raio médio da órbita:

$$\frac{T^2}{a^3} = \text{constante (para todos os planetas do Sol)}$$

- $T$: período (tempo de uma volta); $a$: raio médio (semieixo maior)
- Usando **anos** e **UA** (unidade astronômica: distância média Terra–Sol, cerca de 150 milhões de km): $T^2 = a^3$.
- **Mais longe do Sol → período muito maior** (e velocidade menor).

**Exemplo.** Asteroide a 4 UA: $T^2 = 4^3 = 64 \Rightarrow T = 8$ anos (entre Marte, 1,9 ano, e Júpiter, 11,9 anos).

| Planeta | $a$ (UA) | $T$ (anos) |
|---|---|---|
| Terra | 1,0 | 1,0 |
| Marte | 1,52 | 1,88 |
| Júpiter | 5,20 | 11,9 |

**Depois:** Newton mostrou que as três leis vêm da **gravitação universal**.

**Atenção:** as leis de Kepler valem para qualquer sistema com um astro central (luas de Júpiter, satélites da Terra), mas a constante muda de um sistema para outro.
""")],
 DUVIDAS=[
  ("A Terra está mais perto do Sol no verão?", "Não. A Terra passa mais perto do Sol no início de janeiro, que é verão no sul e inverno no norte. As estações vêm da inclinação do eixo, não da distância."),
  ("Se a órbita é elíptica, por que os desenhos parecem tão achatados?", "Para mostrar a ideia. A órbita da Terra é quase um círculo: a diferença entre a maior e a menor distância ao Sol é de poucos por cento."),
  ("Por que o planeta acelera perto do Sol?", "A gravidade puxa mais forte quando ele se aproxima e o faz ganhar velocidade, como uma bola descendo uma ladeira; ao se afastar, ele perde velocidade."),
  ("A 3ª lei vale para a Lua e os satélites?", "Vale, mas com outra constante, porque o astro central é a Terra, não o Sol."),
  ("Kepler explicou por que os planetas se movem assim?", "Não. Ele descreveu com precisão. A explicação (a gravidade) veio com Newton, décadas depois."),
 ],
 EXEMPLOS_EXTRA=[
  ("Júpiter está a 5,2 UA do Sol. Qual o seu período?",
   "$T = \\sqrt{a^3} = \\sqrt{5{,}2^3} \\approx 11{,}9$ anos."),
  ("Marte leva 1,88 ano para dar uma volta no Sol. Qual o raio médio da órbita?",
   "$a^3 = T^2 = 1{,}88^2 \\approx 3{,}53 \\Rightarrow a \\approx 1{,}52$ UA."),
 ],
 EXPERIMENTO=dict(
  titulo="A 3ª lei nos dados reais",
  tempo="1 período em grupos de 4",
  pergunta="Existe uma relação simples entre a distância de um planeta ao Sol e o tempo que ele leva para dar uma volta?",
  hipoteses="- \"O dobro da distância dá o dobro do tempo.\"\n- \"Não há relação simples.\"\n- \"Mais longe, mais tempo, mas cresce mais rápido que a distância.\"",
  materiais="Tabela de dados (abaixo), calculadora, papel quadriculado. Opcional: barbante, 2 percevejos e papelão para desenhar elipses.",
  seguranca="Atividade segura.",
  procedimento="1. Use os dados (valores médios): Mercúrio 0,387 UA e 0,241 ano; Vênus 0,723 e 0,615; Terra 1,000 e 1,000; Marte 1,524 e 1,881; Júpiter 5,203 e 11,86; Saturno 9,537 e 29,46.\n2. Faça o gráfico T × a. É uma reta?\n3. Calcule $T/a$, $T/a^2$ e $T^2/a^3$ para cada planeta.\n4. (Opcional) Desenhe elipses com barbante e dois percevejos e veja como a distância entre os focos muda o achatamento.",
  tabela=(["Planeta", "a (UA)", "T (anos)", "T/a", "T²/a³"], 6),
  analise="1. O gráfico T × a é uma reta? O que isso indica?\n2. Qual das razões fica constante?\n3. Use a regra encontrada para prever o período de um corpo a 30 UA (Netuno) e confira: cerca de 165 anos.\n4. Por que a tabela usa UA e anos?",
  esperado="O gráfico T × a é uma curva que sobe cada vez mais rápido. $T/a$ e $T/a^2$ variam; $T^2/a^3$ fica igual a 1,00 (com variação no 3º algarismo) para todos: é a 3ª lei. Para 30 UA, $T = \\sqrt{27\\,000} \\approx 164$ anos, próximo do valor de Netuno.",
  retomada="- **3ª lei de Kepler:** $T^2/a^3$ constante.\n- **Análise de dados:** testar razões e potências.\n- Mais longe → mais lento e com volta muito mais longa.",
  sem_laboratorio="A atividade já é de análise de dados. Para complementar, use a simulação de Kepler: arraste o planeta para órbitas diferentes e anote período e distância.",
 ),
 PLANO_B="Desenhe a elipse com o Sol no foco e as áreas iguais (Quadro 1). Monte a tabela dos planetas (Quadro 2) e faça a turma calcular $T^2$ e $a^3$.",
 SAIDA="\"Um planeta a 4 UA leva quantos anos para dar uma volta no Sol?\" (8 anos.)",
)

D_GRAV = d('0 0 330 80', c(80, 40, 26) + t(80, 45, 'm₁') + c(250, 40, 14) + t(250, 45, 'm₂', tam=10) + s(108, 40, 150, 40) + s(234, 40, 192, 40) + t(130, 30, 'F') + t(212, 30, 'F') + l(80, 72, 250, 72) + t(165, 68, 'd'), 330)

GUIAS['gravitacao-universal'] = dict(
 OBJETIVO="Aplicar a lei da gravitação universal, explicar por que a Lua não cai na Terra e relacionar o peso ao campo gravitacional $g$.",
 PRE_REQUISITOS="Leis de Kepler; força peso e 2ª lei de Newton.",
 QUADROS=[
  ("Quadro 1 · Lei da gravitação universal", r"""
## Gravitação universal (Newton)

**Toda massa atrai toda massa.** A força é sempre de **atração**, ao longo da linha que liga os centros.
""" + D_GRAV + r"""
$$F = G\,\frac{m_1\,m_2}{d^2} \qquad G = 6{,}67 \times 10^{-11}\ \text{N·m}^2/\text{kg}^2$$

- $F$: força (N); $m_1, m_2$: massas (kg); $d$: distância entre os **centros** (m)
- Forças **iguais e opostas** nas duas massas (3ª lei de Newton).
- Dobrou a distância → força $\div 4$ (inverso do quadrado).
- $G$ é minúscula: a gravidade só é perceptível quando pelo menos uma massa é enorme (planeta, estrela).

**A Lua está caindo:** a gravidade da Terra puxa a Lua para o centro (força centrípeta). Como a Lua tem velocidade lateral, ela "cai em volta" da Terra sem nunca chegar ao chão, como no canhão de Newton.
"""),
  ("Quadro 2 · Peso e campo gravitacional", r"""
## O peso é a gravitação

Na superfície de um planeta de massa $M$ e raio $R$:

$$P = m\,g \qquad g = \frac{G\,M}{R^2}$$

- $g$ é o **campo gravitacional** (N/kg = m/s²). Na Terra, $g \approx 9{,}8$ m/s² (usamos 10).
- Na Lua, $g \approx 1{,}6$ m/s²: o peso é cerca de 1/6 do da Terra; a **massa é a mesma**.
- Subindo muito (centenas de km), $g$ diminui um pouco; não chega a zero.

**Exemplo.** Duas pessoas de 60 kg a 1,0 m: $F = 6{,}67 \times 10^{-11} \cdot \dfrac{60 \cdot 60}{1{,}0^2} \approx 2{,}4 \times 10^{-7}$ N. O peso de cada uma é 600 N: cerca de 2,5 bilhões de vezes maior.

**Marés, órbitas, quedas e o formato redondo dos planetas** têm a mesma origem: a gravitação.

**Atenção:** massa (kg) não é peso (N) · $d$ é entre centros, não entre superfícies.
""")],
 DUVIDAS=[
  ("Se toda massa atrai, por que não sinto a atração do colega ao lado?", "Ela existe, mas é minúscula (cerca de $10^{-7}$ N) porque $G$ é muito pequeno. Só massas enormes, como a Terra, dão forças perceptíveis."),
  ("No espaço não tem gravidade?", "Tem. A 400 km de altura, na estação espacial, $g$ ainda é cerca de 90% do valor no chão. Os astronautas flutuam porque estão em queda livre junto com a estação."),
  ("A Terra puxa a maçã com mais força do que a maçã puxa a Terra?", "Não. As forças são iguais. A Terra quase não se move porque sua massa é gigantesca."),
  ("Por que a Lua não cai na Terra?", "Ela cai o tempo todo, mas tem velocidade lateral suficiente para \"errar\" a Terra continuamente: é uma órbita."),
  ("Peso e massa mudam na Lua?", "A massa (quantidade de matéria) não muda. O peso, que é a força da gravidade, fica cerca de 6 vezes menor."),
 ],
 EXEMPLOS_EXTRA=[
  ("Calcule a força entre a Terra ($5{,}97 \\times 10^{24}$ kg) e a Lua ($7{,}35 \\times 10^{22}$ kg), a $3{,}84 \\times 10^8$ m.",
   "$F = 6{,}67 \\times 10^{-11} \\cdot \\dfrac{5{,}97 \\times 10^{24} \\cdot 7{,}35 \\times 10^{22}}{(3{,}84 \\times 10^8)^2} \\approx 2{,}0 \\times 10^{20}$ N."),
  ("Marte tem massa $6{,}42 \\times 10^{23}$ kg e raio $3{,}39 \\times 10^6$ m. Qual o $g$ em Marte? Quanto pesaria lá uma pessoa de 60 kg?",
   "$g = GM/R^2 = 6{,}67 \\times 10^{-11} \\cdot 6{,}42 \\times 10^{23}/(3{,}39 \\times 10^6)^2 \\approx 3{,}7$ m/s². Peso: $60 \\cdot 3{,}7 \\approx 220$ N (na Terra, cerca de 590 N)."),
 ],
 EXPERIMENTO=dict(
  titulo="Medindo g com um pêndulo",
  tempo="1 período em grupos de 4",
  pergunta="É possível medir a aceleração da gravidade com um barbante, uma porca e um cronômetro?",
  hipoteses="- \"Uma porca mais pesada balança mais rápido.\"\n- \"Balançar mais aberto muda o tempo.\"\n- \"O comprimento do fio é o que mais importa.\"",
  materiais="Barbante, 2 porcas de tamanhos diferentes, fita, trena, cronômetro do celular, transferidor.",
  seguranca="Atividade segura. Prenda bem o fio (porta, mesa alta).",
  procedimento="1. Pendure a porca com 1,00 m de fio (do ponto de apoio ao centro da porca).\n2. Afaste 10° e solte. Cronometre 10 oscilações completas (ida e volta). Repita 3 vezes.\n3. Repita com 0,50 m e com 0,25 m.\n4. Com 1,00 m, troque a porca por outra mais pesada e depois solte com 20°.\n5. Calcule $g = 4\\pi^2 L/T^2$.",
  tabela=(["L (m)", "Porca", "Ângulo", "Tempo de 10 oscilações (s)", "T (s)", "g (m/s²)"], 6),
  analise="1. A massa da porca mudou o período? E o ângulo (pequeno)?\n2. O que aconteceu com T ao reduzir L para 1/4?\n3. Qual a média de g? Compare com 9,8 m/s².\n4. Quais as fontes de erro? Por que medir 10 oscilações?",
  esperado="O período quase não depende da massa nem do ângulo (se pequeno). Com L = 1,00 m, T ≈ 2,0 s; reduzir L para 1/4 reduz T à metade. Os valores de g ficam perto de 9,8 m/s², com erro de alguns por cento (reação no cronômetro, medida de L).",
  retomada="- **Gravidade** dá a todos os corpos a mesma aceleração (massa não importa).\n- $g = GM/R^2$ é o **campo gravitacional** da Terra.\n- **Medida experimental:** repetição, média e erro.",
  sem_laboratorio="Use a simulação de gravitação: varie as massas e a distância, registre a força em 4 casos e verifique o inverso do quadrado (dobrar d divide F por 4).",
 ),
 PLANO_B="Desenhe as duas massas com forças iguais (Quadro 1) e o canhão de Newton. Compare pesos na Terra, na Lua e em Marte com uma tabela no quadro.",
 SAIDA="\"Por que a Lua não cai na Terra se a Terra a atrai?\" (Ela cai o tempo todo, mas tem velocidade lateral: fica em órbita.)",
)

D_ORB = d('0 0 330 110', c(110, 55, 30) + t(110, 60, 'Terra') + c(110, 55, 50, '') + c(160, 55, 5, '', '#111') + s(160, 55, 160, 18) + s(155, 55, 135, 55) + t(166, 24, 'v', 'start') + t(150, 72, 'F', 'start')
    + t(250, 40, 'gravidade =') + t(250, 58, 'força centrípeta') + t(250, 84, 'v = √(GM/r)'), 330)

GUIAS['satelites'] = dict(
 OBJETIVO="Calcular a velocidade e o período de satélites, explicar o satélite geoestacionário e a velocidade de escape.",
 PRE_REQUISITOS="Gravitação universal, MCU e força centrípeta.",
 QUADROS=[
  ("Quadro 1 · Satélites em órbita", r"""
## Satélites

**Satélite:** corpo em órbita em volta de outro (natural, como a Lua, ou artificial).

Na órbita circular, a **gravidade faz o papel de força centrípeta**:
""" + D_ORB + r"""
$$\frac{G\,M\,m}{r^2} = \frac{m\,v^2}{r} \Rightarrow v = \sqrt{\frac{G\,M}{r}} \qquad T = \frac{2\pi r}{v}$$

- $r$: distância ao **centro** da Terra = raio da Terra (cerca de 6 370 km) + altitude
- $M$: massa da Terra; $GM \approx 3{,}99 \times 10^{14}$ m³/s²
- A massa do satélite **não importa**.
- **Mais alto → mais lento e período maior.**

**Exemplo.** Estação espacial a cerca de 400 km ($r \approx 6{,}77 \times 10^6$ m): $v = \sqrt{3{,}99 \times 10^{14}/6{,}77 \times 10^6} \approx 7{,}7$ km/s; uma volta em cerca de 92 min (umas 16 voltas por dia).
"""),
  ("Quadro 2 · Geoestacionário e escape", r"""
## Órbitas especiais

**Geoestacionário:** período de cerca de 24 h (um dia sidéreo), no plano do equador e no mesmo sentido da rotação da Terra: fica **parado em relação ao chão**, a cerca de 36 000 km de altitude. Usado em TV por satélite e meteorologia.

**Satélites de GPS:** cerca de 20 000 km de altitude, uma volta a cada 12 h.

**Imponderabilidade:** os astronautas flutuam porque **estão em queda livre** junto com a nave, e não porque "não há gravidade".

**Velocidade de escape:** velocidade mínima para sair da Terra e não voltar (sem motor):

$$v_e = \sqrt{\frac{2\,G\,M}{R}} \approx 11{,}2\ \text{km/s (Terra)}$$

- Não depende da massa do objeto. É maior em planetas de mais massa.

**Atenção:** some o raio da Terra à altitude · km/s × 3 600 = km/h.
""")],
 DUVIDAS=[
  ("Por que o satélite não cai?", "Ele cai o tempo todo, mas sua velocidade lateral é tão grande que a Terra se curva embaixo dele na mesma medida: é uma queda contínua em volta da Terra."),
  ("Satélite mais pesado precisa ir mais rápido?", "Não. Na fórmula $v = \\sqrt{GM/r}$ a massa do satélite cancela: na mesma altura, todos vão na mesma velocidade."),
  ("O geoestacionário está parado no céu?", "Parece parado para quem está no chão, mas viaja a cerca de 3 km/s, acompanhando a rotação da Terra."),
  ("Por que os astronautas flutuam se ainda há gravidade?", "Eles e a estação caem juntos com a mesma aceleração. Sem chão empurrando, não sentem o peso (imponderabilidade)."),
  ("Foguete precisa atingir 11,2 km/s para entrar em órbita?", "Não. Para órbita baixa bastam cerca de 7,8 km/s. 11,2 km/s é para escapar da Terra de vez."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um satélite geoestacionário está a $r \\approx 4{,}22 \\times 10^7$ m do centro da Terra e tem período de 86 164 s. Qual a sua velocidade?",
   "$v = 2\\pi r/T = 2\\pi \\cdot 4{,}22 \\times 10^7/86\\,164 \\approx 3{,}1 \\times 10^3$ m/s (cerca de 3,1 km/s)."),
  ("Calcule a velocidade de escape da Lua ($M = 7{,}35 \\times 10^{22}$ kg, $R = 1{,}74 \\times 10^6$ m).",
   "$v_e = \\sqrt{2 \\cdot 6{,}67 \\times 10^{-11} \\cdot 7{,}35 \\times 10^{22}/1{,}74 \\times 10^6} \\approx 2{,}4 \\times 10^3$ m/s (cerca de 2,4 km/s, bem menos que na Terra)."),
 ],
 EXPERIMENTO=dict(
  titulo="Órbitas que seguem uma regra",
  tempo="1 período em grupos de 4",
  pergunta="Satélites a alturas diferentes obedecem a uma relação entre período e distância, como os planetas?",
  hipoteses="- \"Satélites mais altos são mais rápidos.\"\n- \"Não há relação, cada um tem a sua.\"\n- \"Vale a 3ª lei de Kepler, com outra constante.\"",
  materiais="Dados (valores aproximados): estação espacial, altitude 400 km, período 92 min; GPS, 20 200 km, 11,97 h; geoestacionário, 35 786 km, 23,93 h; Lua, distância média ao centro 384 400 km, 27,3 dias. Raio da Terra: 6 371 km. Calculadora.",
  seguranca="Atividade segura.",
  procedimento="1. Calcule $r$ = raio da Terra + altitude (para a Lua já é a distância ao centro), em metros.\n2. Converta os períodos para segundos.\n3. Calcule $v = 2\\pi r/T$ para cada um.\n4. Calcule $T^2/r^3$ para cada um.",
  tabela=(["Satélite", "r (m)", "T (s)", "v (km/s)", "T²/r³ (s²/m³)"], 4),
  analise="1. Quem é mais rápido: o satélite mais baixo ou o mais alto?\n2. $T^2/r^3$ ficou constante? Compare com $4\\pi^2/GM \\approx 9{,}9 \\times 10^{-14}$ s²/m³.\n3. Por que a constante é diferente da dos planetas em volta do Sol?\n4. A que altura deveria ficar um satélite com período de 6 h?",
  esperado="Velocidades: cerca de 7,7 km/s (estação), 3,9 km/s (GPS), 3,1 km/s (geoestacionário), 1,0 km/s (Lua): mais alto, mais lento. $T^2/r^3$ fica perto de $9{,}9 \\times 10^{-14}$ s²/m³ em todos (diferenças de cerca de 1%, por arredondamentos). A constante depende da massa do astro central (Terra, não Sol).",
  retomada="- **Gravidade como força centrípeta:** $v = \\sqrt{GM/r}$.\n- **3ª lei de Kepler** vale para qualquer sistema.\n- **Análise de dados** com notação científica.",
  sem_laboratorio="A atividade já é de dados. Para complementar, use a simulação de satélites: lance com velocidades diferentes e encontre a velocidade da órbita circular e a de escape.",
 ),
 PLANO_B="Desenhe o satélite com as setas de velocidade e gravidade (Quadro 1) e o canhão de Newton. Calcule com a turma o número de voltas por dia da estação espacial.",
 SAIDA="\"Se um satélite sobe para uma órbita mais alta, ele fica mais rápido ou mais lento?\" (Mais lento, com período maior.)",
)

D_FASES = d('0 0 330 120', c(120, 55, 14) + t(120, 59, 'Terra', tam=9) + c(120, 55, 42, '')
    + ''.join(c(120 + 42 * math.cos(a), 55 + 42 * math.sin(a), 8) + p(f'M{120+42*math.cos(a):.1f} {55+42*math.sin(a)-8:.1f}a8 8 0 0 0 0 16z', 1, '#111') for a in (0, math.pi / 2, math.pi, 3 * math.pi / 2))
    + ''.join(s(320, 20 + 25 * k, 270, 20 + 25 * k, 1.5) for k in range(4)) + t(295, 112, 'luz do Sol', 'middle', 10)
    + t(176, 59, 'nova', 'start', 10) + t(64, 59, 'cheia', 'end', 10) + t(120, 116, 'parte escura: lado oposto ao Sol', 'middle', 10), 330)
D_MARE = d('0 0 330 90', p('M30 45a70 32 0 1 0 140 0a70 32 0 1 0 -140 0', 1.5) + c(100, 45, 26) + t(100, 50, 'Terra', tam=10) + c(290, 45, 9) + t(290, 70, 'Lua', 'middle', 10) + t(185, 40, 'bojo', 'middle', 10) + t(15, 40, 'bojo', 'middle', 10), 330)

GUIAS['sistema-solar-mares'] = dict(
 OBJETIVO="Explicar as fases da Lua, os eclipses e as marés a partir das posições de Sol, Terra e Lua e da gravitação.",
 PRE_REQUISITOS="Gravitação universal.",
 QUADROS=[
  ("Quadro 1 · Fases da Lua e eclipses", r"""
## Sistema Solar, Lua e eclipses

**Escala:** se o Sol fosse uma bola de 1 m, a Terra teria 9 mm e estaria a 107 m. Os desenhos **nunca** estão em escala.

**Fases da Lua:** o Sol ilumina sempre **metade** da Lua; conforme a Lua gira em volta da Terra, vemos partes diferentes dessa metade.
""" + D_FASES + r"""
- **Nova:** Lua entre o Sol e a Terra (face iluminada para o lado de lá).
- **Cheia:** Terra entre o Sol e a Lua.
- **Quartos** (crescente e minguante): metade do disco iluminada.
- Ciclo completo: cerca de **29,5 dias**. No hemisfério sul, a Lua crescente parece um "C".

**Eclipses** (alinhamento quase perfeito):

- **Solar:** a Lua (nova) passa entre o Sol e a Terra e faz sombra na Terra.
- **Lunar:** a Lua (cheia) entra na sombra da Terra.
- Não há eclipse todo mês porque a órbita da Lua é **inclinada cerca de 5°** em relação à da Terra.
"""),
  ("Quadro 2 · Marés", r"""
## Marés

**Por quê:** a atração da Lua **diminui com a distância**. Ela puxa mais o oceano do lado mais próximo, menos o centro da Terra e menos ainda o lado oposto. Resultado: **dois bojos** de água.
""" + D_MARE + r"""
- Com a rotação da Terra, cada praia passa pelos dois bojos: **duas marés altas e duas baixas** a cada cerca de **24 h 50 min**.
- Intervalo entre marés altas: cerca de **12 h 25 min** (por isso o horário muda a cada dia).

**O Sol também causa marés**, com cerca de metade do efeito da Lua:

- **Sizígia** (Lua nova ou cheia, alinhados): efeitos se somam → **marés vivas** (maiores).
- **Quadratura** (quartos): efeitos em ângulo reto → **marés mortas** (menores).

**Exemplo.** Maré alta às 6h00 → próxima por volta das 18h25 → seguinte por volta das 6h50 do dia seguinte.

**Atenção:** as fases **não** são causadas pela sombra da Terra · o bojo do lado oposto à Lua não é causado pela Lua "empurrando".
""")],
 DUVIDAS=[
  ("A fase da Lua é a sombra da Terra?", "Não. A sombra da Terra na Lua só acontece no eclipse lunar. As fases mostram quanto da metade iluminada da Lua está virada para nós."),
  ("Por que não há eclipse toda Lua nova e toda Lua cheia?", "A órbita da Lua é inclinada cerca de 5°; na maioria dos meses ela passa um pouco acima ou abaixo da linha Sol–Terra."),
  ("Se a Lua puxa a água, por que tem maré alta também do lado oposto?", "A Lua puxa o centro da Terra mais que a água do lado oposto, que fica \"para trás\". O que importa é a diferença de atração entre os lados."),
  ("Por que a maré alta não é no mesmo horário todo dia?", "Enquanto a Terra gira, a Lua anda na órbita; a praia leva cerca de 24 h 50 min para voltar à mesma posição em relação à Lua."),
  ("Lua cheia muda o comportamento das pessoas ou faz cabelo crescer?", "Não há evidência científica confiável disso. A Lua cheia só reflete mais luz para nós."),
 ],
 EXEMPLOS_EXTRA=[
  ("Hoje é Lua cheia. Daqui a quanto tempo será a próxima? E a próxima Lua nova?",
   "Próxima cheia: cerca de 29,5 dias. Lua nova: cerca de metade disso, uns 15 dias."),
  ("Numa maquete em que o Sol é uma bola de 1 m, qual o tamanho da Lua (diâmetro real 3 474 km; Sol 1 390 000 km) e a distância Terra–Lua (384 000 km)?",
   "Escala: 1 m para $1{,}39 \\times 10^6$ km. Lua: $3\\,474/1{,}39 \\times 10^6 \\approx 0{,}0025$ m = 2,5 mm. Distância: $384\\,000/1{,}39 \\times 10^6 \\approx 0{,}28$ m."),
 ],
 EXPERIMENTO=dict(
  titulo="A maré do porto de Vitória",
  tempo="1 período em grupos de 4 (dados preparados antes)",
  pergunta="Os horários e as alturas das marés seguem um padrão? Ele combina com as fases da Lua?",
  hipoteses="- \"A maré alta é sempre no mesmo horário.\"\n- \"A maré é igual todos os dias.\"\n- \"A Lua cheia dá as maiores marés.\"",
  materiais="Tábua de marés oficial do porto de Vitória (ou outro porto do ES) para 2 semanas, publicada pelo Centro de Hidrografia da Marinha (imprima ou projete), calendário das fases da Lua do mesmo período, papel quadriculado.",
  seguranca="Atividade segura.",
  procedimento="1. Para cada dia, anote os horários e alturas das marés altas e baixas.\n2. Calcule o intervalo entre marés altas sucessivas.\n3. Calcule a amplitude de cada dia (maior alta − menor baixa).\n4. Faça o gráfico amplitude × dia e marque nele as fases da Lua.",
  tabela=(["Dia", "Fase da Lua", "Horário da 1ª maré alta", "Intervalo até a próxima alta", "Amplitude (m)"], 14),
  analise="1. Qual o intervalo médio entre marés altas? Compare com 12 h 25 min.\n2. Quanto o horário da maré alta \"atrasa\" de um dia para o outro?\n3. Em que fases da Lua a amplitude foi maior? E menor?\n4. Explique com a sizígia e a quadratura.",
  esperado="Intervalo médio perto de 12 h 25 min; atraso diário de cerca de 50 min. Amplitudes maiores perto da Lua nova e da cheia (marés vivas) e menores perto dos quartos (marés mortas). Pode haver atraso de um ou dois dias entre a fase e a maior maré, por efeitos do oceano e da costa.",
  retomada="- **Marés** pela diferença de atração da Lua (e do Sol).\n- **Sizígia e quadratura**.\n- Fenômeno periódico: leitura de tabela e gráfico.",
  sem_laboratorio="A atividade usa dados, não precisa de laboratório. Sem os dados impressos, use a simulação de marés: mude a posição da Lua e do Sol e registre o tamanho da maré em %.",
 ),
 PLANO_B="Desenhe a Terra com a Lua nas 4 posições e o Sol de um lado (Quadro 1); depois os dois bojos (Quadro 2). Use uma bola e uma lanterna para as fases.",
 SAIDA="\"Na Lua cheia, onde está a Lua em relação à Terra e ao Sol?\" (Do lado oposto ao Sol: a Terra fica entre os dois.)",
)

# ======================================================================= Universo
D_EST = d('0 0 330 110', c(30, 55, 14) + t(30, 85, 'nuvem', 'middle', 10) + s(48, 55, 70, 55) + c(90, 55, 10) + t(90, 85, 'estrela', 'middle', 10) + s(104, 55, 124, 55)
    + s(124, 55, 150, 30) + s(124, 55, 150, 80) + c(170, 28, 14) + t(170, 12, 'até 8 M☉: gigante vermelha', 'start', 9) + s(186, 28, 220, 28) + c(232, 28, 4) + t(242, 32, 'anã branca', 'start', 9)
    + c(170, 82, 18) + t(170, 108, 'mais de 8 M☉: supergigante', 'middle', 9) + s(190, 82, 220, 82) + t(225, 78, 'supernova →', 'start', 9) + t(225, 92, 'nêutrons ou buraco negro', 'start', 9), 330)

GUIAS['evolucao-estelar'] = dict(
 OBJETIVO="Descrever o ciclo de vida das estrelas, relacionar a massa com o tempo de vida e o destino final, e explicar a origem dos elementos químicos.",
 PRE_REQUISITOS="Gravitação; noção de energia nuclear (fusão).",
 QUADROS=[
  ("Quadro 1 · Vida de uma estrela", r"""
## Evolução estelar

**Nascimento:** uma nuvem de gás e poeira se contrai pela **gravidade** e esquenta → **protoestrela**. Quando o centro chega a milhões de graus, começa a **fusão** de hidrogênio em hélio: nasce a estrela.

- Com menos de cerca de 0,08 massa solar, a fusão de hidrogênio não acende: **anã marrom**.

**Equilíbrio:** a **gravidade** puxa para dentro; a **pressão** do gás quente empurra para fora.

**Sequência principal:** fase mais longa da vida, queimando hidrogênio. **Mais massa → mais quente, mais brilhante e vida mais curta.**

$$t \approx 10^{10}\ \text{anos} \cdot \left(\frac{M}{M_\odot}\right)^{-2{,}5}$$

- $M_\odot$: massa do Sol. O Sol vive cerca de 10 bilhões de anos e já tem 4,6 bilhões.

**Exemplo.** Estrela de 4 massas solares: $t \approx 10^{10}/4^{2{,}5} = 10^{10}/32 \approx 3 \times 10^8$ anos.
"""),
  ("Quadro 2 · O fim e a origem dos elementos", r"""
## Dois destinos
""" + D_EST + r"""
- **Até cerca de 8 massas solares** (como o Sol): **gigante vermelha** → expulsa as camadas externas (**nebulosa planetária**) → o núcleo vira **anã branca** (do tamanho da Terra), que esfria devagar.
- **Mais de 8 massas solares:** **supergigante** → explode em **supernova** → sobra uma **estrela de nêutrons** (cerca de 20 km de diâmetro, densidade enorme) ou um **buraco negro**.

**Somos feitos de poeira de estrelas:**

- Hidrogênio e hélio vieram do início do Universo.
- Elementos até o **ferro** são fabricados por fusão no interior das estrelas.
- Elementos mais pesados (como ouro e urânio) vêm de supernovas e de colisões de estrelas de nêutrons.
- O carbono do nosso corpo e o ferro do sangue foram feitos em estrelas que morreram antes do Sol nascer.

**Atenção:** estrela grande vive **menos**, não mais · o Sol não vai virar buraco negro.
""")],
 DUVIDAS=[
  ("Estrela maior tem mais combustível. Por que vive menos?", "Porque queima muito mais rápido: a gravidade maior aquece o centro e acelera a fusão. É como um carro com tanque maior, mas que gasta muito mais por quilômetro."),
  ("O Sol vai explodir em supernova?", "Não. Ele tem pouca massa para isso. Daqui a cerca de 5 bilhões de anos vai virar gigante vermelha e depois anã branca."),
  ("Estrela de nêutrons é feita só de nêutrons?", "Principalmente. A densidade é tão grande que prótons e elétrons se combinam em nêutrons. O que existe no centro ainda é pesquisa atual."),
  ("Buraco negro é um buraco no espaço?", "É uma região com tanta massa concentrada que nem a luz escapa. Não \"suga\" tudo do Universo: longe dele, a gravidade é a de qualquer massa igual."),
  ("Como sabemos do que as estrelas são feitas se nunca fomos lá?", "Pela luz: cada elemento deixa marcas (linhas) próprias no espectro. Analisando o espectro, sabemos composição e temperatura."),
 ],
 EXEMPLOS_EXTRA=[
  ("Estime o tempo de vida de uma estrela de 2 massas solares.",
   "$t \\approx 10^{10} \\cdot 2^{-2{,}5} = 10^{10}/5{,}66 \\approx 1{,}8 \\times 10^9$ anos (cerca de 1,8 bilhão de anos)."),
  ("O Sol tem 4,6 bilhões de anos e deve viver cerca de 10 bilhões na sequência principal. Que fração já passou? Quanto falta?",
   "Fração: $4{,}6/10 = 46\\%$. Faltam cerca de 5,4 bilhões de anos nessa fase."),
 ],
 EXPERIMENTO=dict(
  titulo="Espectroscópio de CD",
  tempo="1 período em grupos de 4",
  pergunta="A luz de lâmpadas diferentes se separa nas mesmas cores? O que isso tem a ver com saber do que uma estrela é feita?",
  hipoteses="- \"Toda luz branca tem as mesmas cores.\"\n- \"A lâmpada fluorescente dá um arco-íris contínuo.\"\n- \"Não dá para saber nada pela luz.\"",
  materiais="CD ou DVD velho (cortado em pedaço), caixa de sapato ou tubo de papelão, fita isolante, estilete (uso do professor), lâmpada incandescente ou halógena (se houver), lâmpada fluorescente, lâmpada LED, celular para fotografar.",
  seguranca="**Nunca** aponte para o Sol. O professor faz os cortes com estilete. O CD cortado tem bordas afiadas: cubra com fita.",
  procedimento="1. Faça uma fenda fina (1 mm) numa ponta da caixa; na outra, cole o pedaço de CD inclinado e faça um furo de visão.\n2. Aponte a fenda para cada lâmpada e observe (ou fotografe) as cores.\n3. Desenhe o espectro de cada uma: contínuo (faixa sem falhas) ou com linhas separadas?\n4. Observe também o céu claro durante o dia (sem apontar para o Sol).",
  tabela=(["Fonte de luz", "Espectro contínuo ou com linhas?", "Cores mais fortes", "Observações"], 5),
  analise="1. Quais fontes deram espectro contínuo? Quais deram linhas?\n2. Por que a lâmpada fluorescente mostra linhas brilhantes? (Gás de mercúrio excitado.)\n3. Se cada elemento tem linhas próprias, como isso permite saber a composição de uma estrela?\n4. O céu (luz do Sol espalhada) se parece mais com qual lâmpada?",
  esperado="Incandescente e céu: espectro contínuo (sólido ou gás denso quente). Fluorescente: linhas brilhantes separadas (verde, azul, laranja) do gás. LED branco: faixa azul forte e uma faixa larga amarela. Com espectroscópios melhores, o espectro do Sol mostra linhas escuras dos elementos de sua atmosfera.",
  retomada="- **Espectro** como \"impressão digital\" dos elementos.\n- Composição e **temperatura** das estrelas medidas pela luz.\n- Ligação com a **origem dos elementos** nas estrelas.",
  sem_laboratorio="Use a simulação do diagrama de estrelas: compare estrelas de massas diferentes (cor, brilho, tempo de vida) e preencha uma tabela com o destino de cada uma.",
 ),
 PLANO_B="Desenhe o ciclo de vida com os dois caminhos (Quadro 2). Calcule com a turma o tempo de vida de estrelas de 1, 2 e 10 massas solares.",
 SAIDA="\"Uma estrela de 10 massas solares vive mais ou menos que o Sol? Como ela termina?\" (Menos; supernova, deixando estrela de nêutrons ou buraco negro.)",
)

D_FUS = d('0 0 330 90', c(30, 40, 8, '+') + c(48, 40, 8, '+') + s(62, 40, 90, 40) + c(110, 40, 12) + t(110, 44, 'He', tam=9) + t(70, 80, 'fusão: leves se juntam')
    + c(190, 40, 5) + s(196, 40, 214, 40) + c(235, 40, 18) + t(235, 44, 'U', tam=10) + s(255, 40, 275, 28) + s(255, 40, 275, 52) + c(285, 25, 10) + c(285, 55, 10) + t(250, 80, 'fissão: pesado se parte'), 330)

GUIAS['fusao-fissao'] = dict(
 OBJETIVO="Diferenciar fusão e fissão nuclear, usar $E = mc^2$ e discutir vantagens e riscos da energia nuclear (Angra).",
 PRE_REQUISITOS="Modelo atômico (núcleo); evolução estelar.",
 QUADROS=[
  ("Quadro 1 · Energia do núcleo", r"""
## Energia nuclear

**Núcleo:** prótons (+) e nêutrons, presos pela **força nuclear forte** (muito intensa, mas de alcance curtíssimo).

Nas reações nucleares, a massa final é um pouco **menor** que a inicial. Essa massa "sumida" vira energia (Einstein):

$$E = m\,c^2 \qquad c = 3{,}0 \times 10^8\ \text{m/s}$$

- $E$: energia (J); $m$: massa convertida (kg). Como $c^2$ é enorme, pouca massa dá muita energia.
""" + D_FUS + r"""
**Fusão:** núcleos **leves se juntam** (hidrogênio → hélio).

- Precisa de temperaturas de milhões de graus (os núcleos são positivos e se repelem).
- É a energia do **Sol** (centro a cerca de 15 milhões de °C) e das estrelas.
- Em usinas, ainda está em pesquisa.

**Exemplo.** 1 g convertido: $E = 10^{-3} \cdot (3 \times 10^8)^2 = 9 \times 10^{13}$ J.
"""),
  ("Quadro 2 · Fissão e usinas", r"""
## Fissão nuclear

Um **nêutron** atinge um núcleo pesado (urânio-235), que se **parte** em dois núcleos menores, liberando energia e **2 ou 3 nêutrons**.

- Esses nêutrons podem partir outros núcleos: **reação em cadeia**.
- Na usina, **barras de controle** absorvem nêutrons e mantêm a reação estável (na bomba, a cadeia é descontrolada).

**Usina nuclear:** fissão → **calor** → água vira **vapor** → gira a **turbina** → **gerador** (indução). Mesmo princípio de uma termelétrica, com outro combustível.

**Brasil:** usinas de Angra dos Reis (RJ). Angra 1: cerca de 640 MW; Angra 2: cerca de 1 350 MW; juntas, cerca de 2% da eletricidade do país.

| A favor | Contra |
|---|---|
| não emite CO₂ ao funcionar | lixo radioativo que dura milhares de anos |
| gera dia e noite, com pouco combustível | risco de acidente grave |
| ocupa pouco espaço | custo alto e obras demoradas |

**Atenção:** fusão junta, fissão parte · a usina nuclear não explode como bomba (o urânio não é enriquecido o suficiente).
""")],
 DUVIDAS=[
  ("Massa vira energia mesmo? Some matéria?", "Some uma fração pequena da massa, que aparece como energia (calor e radiação). O número de prótons e nêutrons se conserva; o que muda é a energia de ligação entre eles."),
  ("Por que não usamos fusão nas usinas se é mais limpa?", "Manter um gás a milhões de graus confinado e produzir mais energia do que se gasta ainda é um desafio tecnológico. Há grandes experimentos em andamento."),
  ("Uma usina nuclear pode explodir como uma bomba atômica?", "Não. O combustível de usina tem pouco urânio-235 e a reação é controlada. Acidentes graves (como Chernobyl e Fukushima) foram de superaquecimento, incêndio e vazamento, não explosão nuclear."),
  ("A energia nuclear é renovável?", "Não: o urânio é um recurso mineral finito. Mas emite pouco CO₂ na operação, por isso entra no debate sobre clima."),
  ("Por que o Sol não explode como uma bomba?", "A própria gravidade do Sol segura o gás; a fusão acontece de forma lenta e equilibrada no centro."),
 ],
 EXEMPLOS_EXTRA=[
  ("Na fusão do hidrogênio em hélio, cerca de 0,7% da massa vira energia. Quanta energia sai da fusão de 1 kg de hidrogênio?",
   "Massa convertida: $0{,}007$ kg. $E = 0{,}007 \\cdot (3 \\times 10^8)^2 = 6{,}3 \\times 10^{14}$ J."),
  ("Angra 1 gera cerca de 640 MW de potência elétrica. A energia elétrica de um dia corresponde a quanta massa em $E = mc^2$?",
   "$E = 640 \\times 10^6 \\cdot 86\\,400 \\approx 5{,}5 \\times 10^{13}$ J; $m = E/c^2 \\approx 6 \\times 10^{-4}$ kg, cerca de 0,6 g. (A massa realmente convertida é maior, porque só parte do calor vira eletricidade.)"),
 ],
 EXPERIMENTO=dict(
  titulo="Reação em cadeia com dominós",
  tempo="1 período em grupos de 4",
  pergunta="Como a forma de arrumar as peças muda a rapidez de uma reação em cadeia? Como controlá-la?",
  hipoteses="- \"Tanto faz o arranjo, o tempo é o mesmo.\"\n- \"Se cada peça derrubar duas, tudo cai bem mais rápido.\"\n- \"Tirar algumas peças para a reação toda.\"",
  materiais="32 dominós (ou retângulos de papelão dobrado), mesa lisa, cronômetro do celular (ou vídeo em câmera lenta).",
  seguranca="Atividade segura.",
  procedimento="1. **Linha:** 16 peças em fila; derrube a primeira e cronometre até a última cair.\n2. **Árvore:** arrume 16 peças de modo que cada uma derrube duas (1, 2, 4, 8...). Cronometre.\n3. **Controle:** repita a árvore retirando algumas peças de um ramo (\"barras de controle\").\n4. Repita cada montagem 3 vezes.",
  tabela=(["Arranjo", "Peças", "Tempo 1 (s)", "Tempo 2 (s)", "Tempo 3 (s)", "Média (s)", "Peças que caíram"], 4),
  analise="1. Qual arranjo derrubou todas mais rápido? Por quê?\n2. Na árvore, quantas peças caem em cada \"geração\"? Que tipo de crescimento é esse?\n3. O que as peças retiradas representam numa usina?\n4. Qual arranjo lembra uma usina e qual lembra uma bomba?",
  esperado="Na árvore, o número de peças caindo dobra a cada etapa e o tempo total é menor que na linha (crescimento exponencial). Retirar peças interrompe ramos, como as barras de controle absorvendo nêutrons. Usina: reação mantida estável (cada fissão provoca, em média, uma nova); bomba: crescimento descontrolado.",
  retomada="- **Fissão** e **reação em cadeia** (cada fissão libera 2 ou 3 nêutrons).\n- **Barras de controle**.\n- Crescimento exponencial.",
  sem_laboratorio="Use a simulação de fissão e fusão: dispare nêutrons com e sem controle e registre quantos núcleos se partem em 5 s; na fusão, aumente a temperatura até as reações começarem.",
 ),
 PLANO_B="Desenhe fusão e fissão lado a lado (Quadro 1) e a usina (Quadro 2). Monte com a turma a tabela de prós e contras e faça um debate rápido.",
 SAIDA="\"Qual a diferença entre fusão e fissão? Qual delas acontece no Sol?\" (Fusão junta núcleos leves, fissão parte pesados; no Sol, fusão.)",
)

D_ROT = d('0 0 330 110', eixos(40, 10, 260, 80, 'distância ao centro', 'v') + p('M40 90Q70 20 110 30T300 70', 2, 'none', '6 4') + p('M40 90Q70 20 110 25T300 24', 2.5)
    + t(290, 64, 'esperado', 'end', 10) + t(290, 18, 'medido', 'end', 10), 330)

GUIAS['materia-energia-escura'] = dict(
 OBJETIVO="Explicar como a velocidade das órbitas revela a massa, interpretar a curva de rotação das galáxias como evidência de matéria escura e conhecer a energia escura.",
 PRE_REQUISITOS="Gravitação universal e satélites ($v = \\sqrt{GM/r}$).",
 QUADROS=[
  ("Quadro 1 · Pesando pela órbita", r"""
## Como \"pesar\" um astro

Para uma órbita circular, a gravidade é a força centrípeta:

$$v = \sqrt{\frac{G\,M}{r}} \qquad \Rightarrow \qquad M = \frac{v^2\,r}{G}$$

- $M$: massa **dentro** da órbita (kg); $v$: velocidade orbital (m/s); $r$: raio da órbita (m)
- Medindo $v$ e $r$, descobrimos a massa sem precisar "ver" tudo.

**Sistema Solar:** quase toda a massa está no Sol, então planetas mais distantes são **mais lentos** (Terra cerca de 30 km/s; Netuno cerca de 5 km/s).

**Exemplo.** Terra: $v = 3 \times 10^4$ m/s e $r = 1{,}5 \times 10^{11}$ m → $M = \dfrac{(3 \times 10^4)^2 \cdot 1{,}5 \times 10^{11}}{6{,}67 \times 10^{-11}} \approx 2 \times 10^{30}$ kg (a massa do Sol).
"""),
  ("Quadro 2 · Matéria escura e energia escura", r"""
## O que não vemos
""" + D_ROT + r"""
**Curva de rotação das galáxias** (Vera Rubin e Kent Ford, anos 1970): as estrelas na borda giram **quase tão rápido** quanto as do meio. Pelo que brilha, deveriam ser mais lentas. Conclusão: há **massa invisível**.

**Matéria escura:** não emite, não reflete e não absorve luz (é invisível, não "preta"). É percebida **só pela gravidade**. Outras pistas: lentes gravitacionais, aglomerados de galáxias, radiação cósmica de fundo. Ainda não se sabe do que é feita.

**Energia escura:** em 1998, medidas de supernovas mostraram que a **expansão do Universo está acelerando** (Nobel de 2011). A causa foi chamada de energia escura. Também não se sabe o que é.

**Composição do Universo:** cerca de 5% matéria comum · 27% matéria escura · 68% energia escura.

**Atenção:** matéria escura não é buraco negro nem poeira escura · "não sabemos" é uma resposta honesta e o começo de pesquisa.
""")],
 DUVIDAS=[
  ("Matéria escura é só poeira ou gás escuro?", "Não. Poeira e gás absorvem ou emitem luz em algum tipo de radiação e já foram contados. A matéria escura não interage com a luz."),
  ("Se ninguém viu, por que acreditar que existe?", "Várias medidas independentes (rotação de galáxias, lentes gravitacionais, radiação de fundo) apontam para a mesma massa extra. Mas é uma hipótese em teste: há quem proponha mudar a lei da gravidade em vez disso."),
  ("Matéria escura e energia escura são a mesma coisa?", "Não. A matéria escura atrai (gravidade) e segura galáxias. A energia escura está ligada à expansão acelerada do Universo."),
  ("A matéria escura está aqui na sala?", "Provavelmente sim, atravessando tudo sem interagir. Experimentos subterrâneos tentam detectá-la."),
  ("Os cientistas já erraram assim antes?", "Sim, dos dois jeitos: anomalias na órbita de Urano levaram à descoberta de Netuno (1846); anomalias em Mercúrio levaram a supor um planeta, Vulcano, que nunca existiu (a resposta foi uma nova teoria da gravidade)."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma estrela gira em volta do centro de uma galáxia a 220 km/s, a $2{,}5 \\times 10^{20}$ m do centro. Qual a massa dentro da órbita (em massas solares de $2 \\times 10^{30}$ kg)?",
   "$M = v^2 r/G = (2{,}2 \\times 10^5)^2 \\cdot 2{,}5 \\times 10^{20}/6{,}67 \\times 10^{-11} \\approx 1{,}8 \\times 10^{41}$ kg, cerca de $9 \\times 10^{10}$ massas solares."),
  ("Na borda de uma galáxia, $v$ é a mesma a uma distância $r$ e a $5r$. Como se compara a massa interna?",
   "$M = v^2 r/G$: com $v$ igual, $M$ é proporcional a $r$. A $5r$ há **5 vezes** mais massa, mesmo que quase não haja estrelas lá: é a matéria escura."),
 ],
 EXPERIMENTO=dict(
  titulo="A curva de rotação do Sistema Solar",
  tempo="1 período em grupos de 4",
  pergunta="Como a velocidade dos planetas cai com a distância? Como seria essa curva se houvesse massa escondida espalhada?",
  hipoteses="- \"A velocidade cai em linha reta com a distância.\"\n- \"Planetas longe são mais rápidos porque a órbita é maior.\"\n- \"Se houvesse massa escondida, ninguém perceberia.\"",
  materiais="Dados (valores médios): Mercúrio 0,39 UA, 47,4 km/s; Vênus 0,72, 35,0; Terra 1,00, 29,8; Marte 1,52, 24,1; Júpiter 5,20, 13,1; Saturno 9,54, 9,7; Urano 19,2, 6,8; Netuno 30,1, 5,4. Papel quadriculado, calculadora.",
  seguranca="Atividade segura.",
  procedimento="1. Faça o gráfico v × r com os 8 planetas.\n2. Calcule $v \\cdot \\sqrt{r}$ para cada planeta.\n3. Desenhe, no mesmo gráfico, como seria a curva se todos os planetas tivessem 30 km/s (curva \"plana\").\n4. Discuta que massa seria necessária para isso.",
  tabela=(["Planeta", "r (UA)", "v (km/s)", "√r", "v · √r"], 8),
  analise="1. A velocidade cai em linha reta? Que forma tem a curva?\n2. O produto $v\\sqrt{r}$ ficou constante? O que isso diz sobre onde está a massa?\n3. Se Netuno tivesse 30 km/s, haveria mais ou menos massa dentro da órbita dele? Quanto mais?\n4. Por que esse gráfico é diferente do de uma galáxia?",
  esperado="A velocidade cai em curva, como $1/\\sqrt{r}$: $v\\sqrt{r}$ fica perto de 30 em todos (massa concentrada no Sol). Uma curva plana exigiria massa crescendo com $r$ (para Netuno a 30 km/s, cerca de 30 vezes a massa do Sol dentro da órbita). Nas galáxias a curva é quase plana: a massa continua aumentando longe do centro, onde quase não há estrelas.",
  retomada="- $v = \\sqrt{GM/r}$ e $M = v^2 r/G$.\n- **Curva de rotação** como evidência de matéria escura.\n- Leitura de gráfico e teste de relações.",
  sem_laboratorio="A atividade é de dados. Complemente com a simulação de curva de rotação da aula: ligue e desligue o halo de matéria escura e compare as curvas.",
 ),
 PLANO_B="Desenhe as duas curvas (esperada e medida) no quadro (Quadro 2) e faça a analogia do carrossel: se a borda gira tão rápido quanto o meio, alguém está segurando.",
 SAIDA="\"Como os astrônomos sabem que existe matéria escura se ela é invisível?\" (Pela gravidade: as estrelas giram rápido demais para a massa que brilha.)",
)

D_BAL = d('0 0 330 100', c(80, 50, 30) + ''.join(c(80 + 18 * math.cos(a), 50 + 18 * math.sin(a), 2, '', '#111') for a in (0, 2, 4)) + c(80, 50, 2, '', '#111') + s(118, 50, 170, 50)
    + c(240, 50, 45) + ''.join(c(240 + 27 * math.cos(a), 50 + 27 * math.sin(a), 2, '', '#111') for a in (0, 2, 4)) + c(240, 50, 2, '', '#111') + t(165, 96, 'enchendo: todos os pontos se afastam de todos'), 330)

GUIAS['modelos-cosmologicos'] = dict(
 OBJETIVO="Interpretar a lei de Hubble-Lemaître, comparar os modelos do Big Bang e do estado estacionário pelas evidências e estimar a idade do Universo.",
 PRE_REQUISITOS="Matéria e energia escura; noção de ano-luz.",
 QUADROS=[
  ("Quadro 1 · O Universo em expansão", r"""
## Modelos cosmológicos

**Modelo cosmológico:** descrição do Universo como um todo (do que é feito, como muda, que idade tem), testada por observações.

**Lei de Hubble-Lemaître:** as galáxias se afastam de nós com velocidade **proporcional à distância**:

$$v = H_0 \cdot d$$

- $H_0 \approx 70$ km/s por megaparsec $\approx 21$ km/s a cada milhão de anos-luz
- Quem está mais longe se afasta mais rápido.
""" + D_BAL + r"""
- Não somos o centro: de **qualquer** galáxia se vê as outras se afastando. É o **espaço** que se estica (como pontos num balão enchendo).

**Linha do tempo:** 1917 Einstein (Universo estático) · 1922 Friedmann e 1927 Lemaître (Universo em expansão) · 1929 Hubble (galáxias se afastando) · 1948 modelo do estado estacionário · 1965 radiação cósmica de fundo · 1998 expansão acelerando.
"""),
  ("Quadro 2 · Big Bang e idade do Universo", r"""
## Big Bang × estado estacionário

| | Big Bang | Estado estacionário |
|---|---|---|
| Ideia | começo quente e denso, há cerca de 13,8 bilhões de anos | Universo sempre igual, sem começo |
| Expansão | sim | sim, com matéria sendo criada |
| Previu radiação de fundo? | **sim** | não |

**Radiação cósmica de fundo** (descoberta em 1965): micro-ondas vindas de todas as direções, a cerca de 2,7 K, "eco" do Universo quente do início. Foi a evidência que decidiu a favor do Big Bang.

**Idade estimada:** voltando o "filme" da expansão, $t \approx 1/H_0 \approx 14$ bilhões de anos. Medidas atuais: **13,8 bilhões de anos**.

**Exemplo.** Galáxia a 100 milhões de anos-luz: $v = 21 \cdot 100 = 2\,100$ km/s.

**Hoje:** a expansão está **acelerando** (energia escura).

**Atenção:** o Big Bang não foi uma explosão num ponto do espaço; foi a expansão do próprio espaço · "Big Bang" foi um apelido dado por um crítico do modelo.
""")],
 DUVIDAS=[
  ("Se tudo se afasta de nós, estamos no centro do Universo?", "Não. Num espaço que se estica por igual, qualquer observador vê tudo se afastando de si. Faça o teste com pontos num balão."),
  ("O que havia antes do Big Bang?", "A física atual não consegue responder: as teorias que temos deixam de valer nas condições do início. É uma pergunta em aberto."),
  ("O Big Bang foi uma explosão?", "Não como uma bomba num lugar. Foi o início da expansão do próprio espaço, que estava muito quente e denso em toda parte."),
  ("Se o Universo tem 13,8 bilhões de anos, o que está a 20 bilhões de anos-luz?", "Por causa da expansão, regiões cuja luz saiu há muito tempo estão hoje mais longe do que 13,8 bilhões de anos-luz. Distância e tempo de viagem da luz não são a mesma coisa num Universo em expansão."),
  ("Nossa galáxia está se expandindo também?", "Não. Dentro das galáxias e dos aglomerados a gravidade domina. A expansão aparece nas grandes distâncias, entre grupos de galáxias."),
 ],
 EXEMPLOS_EXTRA=[
  ("Com $H_0 \\approx 21$ km/s por milhão de anos-luz, qual a velocidade de afastamento de uma galáxia a 300 milhões de anos-luz?",
   "$v = 21 \\cdot 300 = 6\\,300$ km/s."),
  ("Uma galáxia se afasta a 7 000 km/s. A que distância ela está?",
   "$d = v/H_0 = 7\\,000/21 \\approx 330$ milhões de anos-luz."),
 ],
 EXPERIMENTO=dict(
  titulo="O balão que se expande",
  tempo="1 período em grupos de 4",
  pergunta="Num espaço que se estica por igual, como a velocidade de afastamento depende da distância?",
  hipoteses="- \"Todos os pontos se afastam com a mesma velocidade.\"\n- \"Só os pontos perto da \\\"explosão\\\" se afastam.\"\n- \"Quem está mais longe se afasta mais rápido.\"",
  materiais="Balão (bexiga) grande, caneta permanente, fita métrica de costura (ou barbante e régua), cronômetro.",
  seguranca="Não encha demais o balão (pode estourar perto do rosto).",
  procedimento="1. Encha o balão até uns 15 cm de diâmetro, sem amarrar (prenda com um prendedor).\n2. Desenhe 6 pontos (\"galáxias\") e escolha um como \"nossa galáxia\". Meça a distância (sobre a superfície) até cada outro ponto.\n3. Encha mais por 5 s e meça de novo.\n4. Calcule a \"velocidade\" de cada ponto: (distância final − inicial) ÷ 5 s.\n5. Repita escolhendo outro ponto como \"nossa galáxia\".",
  tabela=(["Ponto", "Distância inicial (cm)", "Distância final (cm)", "Velocidade (cm/s)", "v ÷ d inicial"], 5),
  analise="1. Faça o gráfico v × d. É uma reta pela origem?\n2. O valor de v ÷ d ficou constante? Que grandeza ele representa?\n3. Ao mudar a \"nossa galáxia\", o resultado mudou? O que isso diz sobre o centro?\n4. Os pontos desenhados cresceram? (Em que o modelo falha.)",
  esperado="v cresce proporcionalmente a d (reta pela origem): é a lei de Hubble, e v ÷ d é a \"constante de Hubble\" do balão. Qualquer ponto escolhido vê o mesmo padrão: não há centro na superfície. Limitação: os pontos desenhados também esticam, mas galáxias reais não.",
  retomada="- **Lei de Hubble-Lemaître:** $v = H_0\\,d$.\n- Expansão do **espaço**, sem centro.\n- **Modelos** físicos têm limites (o balão é 2D, as galáxias não crescem).",
  sem_laboratorio="Use a simulação de expansão da aula: escolha galáxias a distâncias diferentes, anote as velocidades, faça o gráfico v × d e calcule $1/H_0$ como estimativa de idade.",
 ),
 PLANO_B="Desenhe pontos num círculo pequeno e num grande (Quadro 1) e mostre que todas as distâncias aumentaram. Monte a tabela Big Bang × estado estacionário (Quadro 2).",
 SAIDA="\"Que observação de 1965 fez os cientistas preferirem o Big Bang ao estado estacionário?\" (A radiação cósmica de fundo.)",
)

# ======================================================================= Ondas e óptica
D_ONDA = d('0 0 330 100', l(20, 50, 310, 50, 1, '3 3') + onda(20, 50, 290, 30, 120, 2.5) + l(50, 15, 170, 15, 1.5) + l(50, 10, 50, 20) + l(170, 10, 170, 20) + t(110, 10, 'λ')
    + s(260, 50, 260, 22, 1.5) + t(266, 38, 'A', 'start') + t(50, 96, 'crista', 'middle', 10) + t(110, 96, 'vale', 'middle', 10), 330)

GUIAS['elementos-ondas'] = dict(
 OBJETIVO="Identificar amplitude, comprimento de onda, período e frequência, usar $v = \\lambda f$ e diferenciar ondas mecânicas e eletromagnéticas, transversais e longitudinais.",
 PRE_REQUISITOS="MCU (período e frequência).",
 QUADROS=[
  ("Quadro 1 · O que é uma onda", r"""
## Ondas

**Onda** é uma perturbação que se propaga **transportando energia, sem transportar matéria**. (A rolha na água sobe e desce, mas não vai com a onda.)

**Quanto à natureza:**

- **Mecânicas:** precisam de meio material (som, ondas do mar, corda).
- **Eletromagnéticas:** propagam-se também no vácuo (luz, rádio, micro-ondas).

**Quanto à direção de vibração:**

- **Transversal:** o meio vibra **perpendicular** à propagação (corda, luz).
- **Longitudinal:** o meio vibra **na mesma direção** da propagação (som no ar, mola empurrada).
""" + D_ONDA + r"""
- **Amplitude** ($A$): altura da crista em relação ao meio. Ligada à **energia** da onda.
- **Comprimento de onda** ($\lambda$): distância entre duas cristas seguidas (m).
"""),
  ("Quadro 2 · Frequência e velocidade", r"""
## Equação fundamental

- **Período** ($T$): tempo de uma oscilação completa (s).
- **Frequência** ($f$): oscilações por segundo, em hertz (Hz). $f = 1/T$.

$$v = \lambda \cdot f$$

- $v$: velocidade de propagação (m/s)

**Quem decide o quê:**

- A **fonte** decide a **frequência** (quem balança a corda).
- O **meio** decide a **velocidade** (corda mais esticada ou mais leve → onda mais rápida).
- O comprimento de onda se ajusta: $\lambda = v/f$.
- Ao passar para outro meio, **$f$ não muda**; mudam $v$ e $\lambda$.

**Exemplo.** Rádio FM de 100 MHz: $\lambda = 3{,}0 \times 10^8 / 1{,}0 \times 10^8 = 3{,}0$ m. Som de 340 Hz no ar (340 m/s): $\lambda = 1{,}0$ m.

**Atenção:** amplitude não muda a velocidade · balançar mais rápido aumenta $f$ e diminui $\lambda$, mas não muda $v$ no mesmo meio.
""")],
 DUVIDAS=[
  ("Se eu balançar a corda mais rápido, a onda anda mais rápido?", "Não. Você aumenta a frequência; a velocidade depende da corda (tensão e massa). O que muda é o comprimento de onda, que diminui."),
  ("A onda do mar leva a água até a praia?", "Longe da praia, a água principalmente sobe e desce (e gira um pouco). O que viaja é a energia. Perto da praia a onda \"quebra\" e aí a água avança."),
  ("Qual a diferença entre amplitude e comprimento de onda?", "Amplitude é a altura (para cima e para baixo); comprimento de onda é a distância horizontal entre duas cristas."),
  ("Luz é onda igual ao som?", "As duas são ondas, mas a luz é eletromagnética (não precisa de meio, transversal) e o som é mecânica (precisa de meio, longitudinal no ar)."),
  ("Hz é o mesmo que \"por segundo\"?", "Sim: 1 Hz = 1 oscilação por segundo = 1/s."),
 ],
 EXEMPLOS_EXTRA=[
  ("Numa corda, uma onda tem frequência de 5,0 Hz e comprimento de onda de 0,40 m. Qual a velocidade?",
   "$v = \\lambda f = 0{,}40 \\cdot 5{,}0 = 2{,}0$ m/s."),
  ("Ondas do mar chegam a cada 8,0 s e a distância entre cristas é de 100 m. Ache a frequência e a velocidade.",
   "$f = 1/T = 1/8{,}0 = 0{,}125$ Hz; $v = \\lambda f = 100 \\cdot 0{,}125 = 12{,}5$ m/s (cerca de 45 km/h)."),
 ],
 EXPERIMENTO=dict(
  titulo="Ondas na mola",
  tempo="1 período em grupos de 4 (corredor ou pátio)",
  pergunta="A velocidade de uma onda depende de como a mola está esticada? E da força do movimento da mão?",
  hipoteses="- \"Mexer mais forte deixa a onda mais rápida.\"\n- \"Esticar mais a mola deixa a onda mais rápida.\"\n- \"A velocidade é sempre a mesma na mesma mola.\"",
  materiais="Mola maluca (slinky) de plástico ou metal, ou corda grossa de 5 m, fita crepe, trena, cronômetro (ou vídeo do celular).",
  seguranca="Não solte a mola esticada (ela volta com força). Faça no chão liso.",
  procedimento="1. Dois alunos esticam a mola no chão a 3,0 m. Marque as pontas com fita.\n2. Um aluno dá um pulso lateral rápido. Cronometre o tempo do pulso ir e voltar. Repita 3 vezes.\n3. Dê pulsos pequenos e grandes (amplitude). Cronometre.\n4. Estique a 4,0 m e repita.\n5. Calcule $v = 2L/t$ (ida e volta).\n6. Faça ondas contínuas com a mão, devagar e depois rápido, e conte quantas cristas cabem na mola.",
  tabela=(["Comprimento L (m)", "Amplitude", "Tempo ida e volta (s)", "v = 2L/t (m/s)"], 6),
  analise="1. A amplitude mudou a velocidade?\n2. Esticar mais mudou a velocidade? Para mais ou para menos?\n3. Com a mão mais rápida (frequência maior), o comprimento de onda aumentou ou diminuiu?\n4. Qual hipótese da turma os dados derrubaram?",
  esperado="A amplitude quase não muda a velocidade. Esticando mais (mais tensão), o pulso fica mais rápido. Aumentando a frequência da mão, cabem mais cristas: o comprimento de onda diminui, como prevê $\\lambda = v/f$.",
  retomada="- **O meio** decide a velocidade; **a fonte**, a frequência.\n- $v = \\lambda f$.\n- Onda transporta energia, não matéria (a mola não sai do lugar).",
  sem_laboratorio="Use a simulação de corda: mude frequência, amplitude e tensão, uma de cada vez, e registre o que acontece com $\\lambda$ e com a velocidade.",
 ),
 PLANO_B="Faça a \"ola\" com a turma (cada aluno levanta e senta) para mostrar que a onda anda e as pessoas ficam. Desenhe a onda com A e λ (Quadro 1).",
 SAIDA="\"Se você balançar uma corda com o dobro da frequência, o que acontece com o comprimento de onda?\" (Cai pela metade; a velocidade não muda.)",
)

D_FEN = d('0 0 330 100', ''.join(l(15 + 10 * k, 15, 15 + 10 * k, 85, 1.5) for k in range(5)) + p('M70 10h6v35h-6zM70 55h6v35h-6z', 2, '#111')
    + ''.join(p(f'M76 {50-r}a{r} {r} 0 0 1 0 {2*r}', 1.5) for r in (12, 24, 36)) + t(70, 98, 'difração na fenda', 'middle', 10)
    + c(210, 30, 3, '', '#111') + c(210, 70, 3, '', '#111') + ''.join(c(210, 30, r) + c(210, 70, r) for r in (15, 30)) + t(250, 98, 'interferência de 2 fontes', 'middle', 10), 330)

GUIAS['fenomenos-ondulatorios'] = dict(
 OBJETIVO="Reconhecer reflexão, refração, difração, interferência, ressonância e polarização em situações do dia a dia.",
 PRE_REQUISITOS="Elementos de uma onda e $v = \\lambda f$.",
 QUADROS=[
  ("Quadro 1 · Reflexão, refração e difração", r"""
## Fenômenos ondulatórios

**Reflexão:** a onda bate num obstáculo e **volta** para o mesmo meio. Ângulo de incidência = ângulo de reflexão. Ex.: eco, espelho.

**Refração:** a onda **muda de meio** e muda de **velocidade** (e muitas vezes de direção).

- A **frequência não muda**; mudam $v$ e $\lambda$.
- Ex.: ondas do mar entrando em água rasa ficam mais lentas e com cristas mais juntas.

**Difração:** a onda **contorna obstáculos** e se espalha ao passar por aberturas.

- É mais forte quando a abertura é **do tamanho do comprimento de onda** ou menor.
- Ex.: ouvimos quem está atrás da parede (som tem $\lambda$ de centímetros a metros); a luz ($\lambda$ muito pequeno) quase não contorna.
""" + D_FEN + r"""
"""),
  ("Quadro 2 · Interferência, ressonância e polarização", r"""
## Ondas que se encontram

**Interferência:** duas ondas no mesmo lugar se **somam**.

- **Construtiva:** crista com crista → amplitude maior.
- **Destrutiva:** crista com vale → as ondas se cancelam (fones com cancelamento de ruído).
- Depois de se cruzarem, cada onda segue como antes.

**Ressonância:** um sistema vibra com amplitude muito grande quando recebe estímulos na sua **frequência natural**. Ex.: empurrar o balanço no ritmo certo; taça que quebra com som; ponte que balança com o vento.

**Polarização:** só ondas **transversais** podem ser polarizadas. Um filtro polarizador deixa passar a vibração numa só direção. Ex.: óculos de sol polarizados (cortam o reflexo da água), telas de celular. O som no ar não pode ser polarizado.

**Atenção:** na refração a frequência é a mesma · difração não é "a onda dobrar por ser refletida": é a onda se espalhando ao passar pela borda.
""")],
 DUVIDAS=[
  ("Por que ouço a pessoa atrás da porta mas não a vejo?", "O som tem comprimento de onda parecido com o tamanho da porta e difrata bastante. A luz tem comprimento de onda muito menor e quase não contorna."),
  ("Duas ondas que se cancelam somem para sempre?", "Não. Elas se anulam só naquele ponto e instante. Depois de se cruzarem, cada uma continua; a energia vai para os pontos de interferência construtiva."),
  ("Por que o soldado não marcha sobre a ponte?", "Para evitar ressonância: passos no ritmo da frequência natural da ponte poderiam fazê-la oscilar muito."),
  ("Óculos polarizados escurecem tudo igual?", "Não. Eles cortam muito a luz refletida por superfícies como água e asfalto, que fica polarizada, e reduzem o ofuscamento."),
  ("Na refração a onda muda de cor (de frequência)?", "Não. A frequência é dada pela fonte e se mantém. Por isso a cor da luz não muda ao entrar na água."),
 ],
 EXEMPLOS_EXTRA=[
  ("Duas fontes em fase produzem ondas de $\\lambda = 2{,}0$ cm. Um ponto está a 10 cm de uma e a 13 cm da outra. A interferência é construtiva ou destrutiva?",
   "Diferença de caminho: 3,0 cm $= 1{,}5\\,\\lambda$ (meio comprimento a mais). Chega crista com vale: **destrutiva**."),
  ("Ondas de 4,0 Hz andam a 0,32 m/s na água funda e a 0,20 m/s na rasa. Qual o comprimento de onda em cada parte?",
   "Funda: $\\lambda = 0{,}32/4{,}0 = 0{,}080$ m (8,0 cm). Rasa: $\\lambda = 0{,}20/4{,}0 = 0{,}050$ m (5,0 cm). A frequência não mudou."),
 ],
 EXPERIMENTO=dict(
  titulo="Cuba de ondas caseira",
  tempo="1 período em grupos de 4",
  pergunta="Como o tamanho de uma abertura muda o espalhamento das ondas que passam por ela?",
  hipoteses="- \"Abertura maior espalha mais.\"\n- \"A onda só passa em linha reta.\"\n- \"Abertura pequena bloqueia a onda.\"",
  materiais="Travessa de vidro transparente, água (1 a 2 cm), folha branca embaixo, lanterna do celular por cima, régua (para gerar ondas retas), 2 réguas ou blocos para formar uma fenda, um objeto para obstáculo.",
  seguranca="Não deixe celulares perto da água. Seque a mesa ao final.",
  procedimento="1. Com a lanterna acima, veja as sombras das ondas no papel.\n2. Gere ondas retas batendo a régua na água num ritmo constante.\n3. **Reflexão:** coloque um bloco inclinado e observe a onda refletida.\n4. **Difração:** monte uma fenda com aberturas de 4 cm, 2 cm e 1 cm. Desenhe a forma das ondas depois da fenda.\n5. Bata a régua mais rápido (λ menor) com a fenda de 2 cm e compare.",
  tabela=(["Abertura (cm)", "Ritmo da régua", "Ondas depois da fenda: retas ou circulares?", "Espalham muito ou pouco?"], 6),
  analise="1. Com que abertura as ondas mais se espalharam?\n2. O que muda quando o comprimento de onda fica menor?\n3. Formule uma regra comparando abertura e comprimento de onda.\n4. Use a regra para explicar por que o som passa pela porta e a luz quase não difrata.",
  esperado="Abertura grande: as ondas passam quase retas, com bordas pouco curvas. Abertura pequena (próxima do comprimento de onda): saem quase circulares, espalhando muito. Diminuindo λ (batendo mais rápido) com a mesma fenda, espalha menos. Regra: difração forte quando a abertura é comparável ou menor que λ.",
  retomada="- **Difração** depende da razão abertura/λ.\n- **Reflexão** com ângulos iguais.\n- Por que som e luz se comportam diferente nas mesmas portas.",
  sem_laboratorio="Use a simulação de cuba de ondas: varie a largura da fenda e o comprimento de onda e registre o espalhamento; ative duas fontes e localize linhas de interferência destrutiva.",
 ),
 PLANO_B="Desenhe a fenda com ondas retas virando circulares e as duas fontes com círculos se cruzando (Quadro 1). Demonstre ressonância com dois pêndulos de barbante presos num mesmo fio.",
 SAIDA="\"Por que ouvimos alguém falando no corredor mesmo sem vê-lo?\" (O som difrata ao passar pela porta; a luz, com λ muito pequeno, quase não.)",
)

D_ESP = d('0 0 330 80', ''.join(p(f'M{20+48*k} 20h48v26h-48z', 1.5) + t(44 + 48 * k, 38, n, 'middle', 10) for k, n in enumerate(['rádio', 'micro', 'IV', 'luz', 'UV', 'X e γ']))
    + s(20, 60, 308, 60) + t(164, 76, 'frequência e energia aumentam →', 'middle', 10) + l(212, 14, 212, 52, 2, '4 3') + t(250, 10, 'ionizante', 'middle', 10), 330)

GUIAS['espectro-eletromagnetico'] = dict(
 OBJETIVO="Ordenar as faixas do espectro eletromagnético, usar $c = \\lambda f$ e distinguir radiação ionizante e não ionizante com seus usos e riscos.",
 PRE_REQUISITOS="Elementos de uma onda.",
 QUADROS=[
  ("Quadro 1 · Ondas eletromagnéticas", r"""
## Espectro eletromagnético

**Onda eletromagnética:** campos elétrico e magnético que oscilam juntos e se propagam, **inclusive no vácuo**. São ondas **transversais**.

- Todas andam no vácuo com a mesma velocidade: $c = 3{,}0 \times 10^8$ m/s (velocidade da luz).

$$c = \lambda \cdot f$$

- Frequência maior → comprimento de onda menor → **mais energia** por "pacote" de luz (fóton).
""" + D_ESP + r"""
| Faixa | Usos |
|---|---|
| Rádio | rádio, TV, celular |
| Micro-ondas | forno, wi-fi, radar |
| Infravermelho (IV) | controle remoto, câmera térmica, calor do Sol |
| Luz visível | visão (do vermelho ao violeta) |
| Ultravioleta (UV) | bronzeado, esterilização |
| Raios X e gama | radiografia, tratamento de câncer |
"""),
  ("Quadro 2 · Radiação ionizante", r"""
## Riscos e cuidados

**Radiação ionizante** (a partir do ultravioleta, especialmente raios X e gama): tem energia para **arrancar elétrons** dos átomos e pode danificar o DNA.

- **UV:** queimaduras de sol e câncer de pele → protetor solar, roupas, evitar o sol entre 10 h e 16 h.
- **Raios X:** exames com a menor dose possível; avental de chumbo; profissionais protegidos.

**Não ionizante** (rádio, micro-ondas, IV, luz): não arranca elétrons; o efeito principal é **aquecer**. Celular e wi-fi ficam nessa faixa, com potência baixa.

**Exemplo.** Forno de micro-ondas, 2,45 GHz: $\lambda = 3{,}0 \times 10^8 / 2{,}45 \times 10^9 \approx 0{,}12$ m (12 cm). Luz verde, $\lambda \approx 550$ nm: $f = 3{,}0 \times 10^8 / 5{,}5 \times 10^{-7} \approx 5{,}5 \times 10^{14}$ Hz.

**Atenção:** "radiação" não é sinônimo de perigo: a luz também é radiação · o que define o risco é a energia (frequência) e a dose.
""")],
 DUVIDAS=[
  ("O celular dá câncer por emitir radiação?", "O celular emite ondas de rádio, que são não ionizantes e de baixa potência. Os estudos não mostram relação causal clara; o efeito conhecido é um leve aquecimento."),
  ("Por que o forno de micro-ondas esquenta a comida?", "As micro-ondas fazem as moléculas de água girarem para lá e para cá; esse movimento vira calor. A grade da porta tem furos menores que o comprimento de onda e segura as micro-ondas dentro."),
  ("A luz e o raio X são a mesma coisa?", "São o mesmo tipo de onda (eletromagnética), com frequências muito diferentes. O raio X tem energia suficiente para atravessar tecidos moles e ionizar."),
  ("Por que o protetor solar é importante mesmo em dia nublado?", "Parte do ultravioleta atravessa as nuvens. A pele recebe UV mesmo sem sentir o calor."),
  ("O controle remoto emite luz?", "Emite infravermelho, que nossos olhos não veem. A câmera de muitos celulares consegue mostrar essa luz."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma rádio FM transmite em 98,1 MHz. Qual o comprimento de onda?",
   "$\\lambda = c/f = 3{,}0 \\times 10^8/98{,}1 \\times 10^6 \\approx 3{,}1$ m."),
  ("Um raio X tem $\\lambda = 1{,}0 \\times 10^{-10}$ m. Qual a frequência? Compare com a luz verde.",
   "$f = 3{,}0 \\times 10^8/1{,}0 \\times 10^{-10} = 3{,}0 \\times 10^{18}$ Hz, cerca de 5 500 vezes a frequência da luz verde ($5{,}5 \\times 10^{14}$ Hz)."),
 ],
 EXPERIMENTO=dict(
  titulo="Vendo o infravermelho",
  tempo="1 período em grupos de 4",
  pergunta="O controle remoto emite luz? Que materiais bloqueiam essa luz e quais deixam passar?",
  hipoteses="- \"O controle funciona por som.\"\n- \"O que é opaco para a luz é opaco para o infravermelho.\"\n- \"Nada bloqueia o controle.\"",
  materiais="Controle remoto de TV, câmera de celular (a frontal costuma funcionar melhor), TV ou aparelho que responda ao controle, materiais: folha de papel, saco plástico preto, papel-alumínio, copo de vidro, copo com água, tecido, mão.",
  seguranca="Atividade segura. Não aponte o controle para os olhos de perto por longo tempo.",
  procedimento="1. Olhe o LED do controle pela câmera do celular e aperte um botão: o que aparece?\n2. Coloque cada material na frente do controle e veja pela câmera se a luz passa.\n3. Teste também se a TV responde com o material na frente.\n4. Aponte o controle para uma parede ou espelho e tente acionar a TV pela reflexão.",
  tabela=(["Material", "Luz visível passa?", "IV passa (câmera)?", "TV responde?"], 8),
  analise="1. O que a câmera mostrou que o olho não vê?\n2. Algum material bloqueia a luz visível mas deixa passar o IV? Qual?\n3. O IV reflete na parede ou no espelho? Que propriedade de onda é essa?\n4. Por que o IV não faz mal, mas o UV pode fazer?",
  esperado="A câmera mostra o LED piscando (lilás ou branco). Papel-alumínio e a mão bloqueiam; vidro e plástico transparente deixam passar; o saco plástico preto pode deixar passar parte do IV mesmo sendo opaco à luz visível. O sinal reflete em paredes e espelhos (reflexão).",
  retomada="- O **espectro** vai além do que vemos.\n- Ondas eletromagnéticas **refletem** e podem ser **absorvidas** de modo diferente em cada faixa.\n- **Ionizante × não ionizante**.",
  sem_laboratorio="Use a simulação do espectro: percorra as faixas registrando λ e f de um exemplo de cada, e confira $c = \\lambda f$ em três delas.",
 ),
 PLANO_B="Desenhe a faixa do espectro com os usos (Quadro 1). Se houver controle remoto, faça só a parte da câmera do celular, na frente da turma.",
 SAIDA="\"Por que o raio X é perigoso e a onda de rádio não, se as duas são ondas eletromagnéticas?\" (O raio X tem frequência e energia muito maiores: é ionizante.)",
)

D_SOMBRA = d('0 0 330 90', c(30, 45, 6, '', '#111') + l(30, 45, 300, 15, 1) + l(30, 45, 300, 75, 1) + c(130, 45, 12, '', '#111') + p('M142 41L300 30V60L142 49z', 1, '#555') + l(300, 10, 300, 80, 3)
    + t(30, 70, 'fonte', 'middle', 10) + t(130, 76, 'objeto', 'middle', 10) + t(265, 88, 'sombra', 'middle', 10), 330)

GUIAS['luz-sombra-cor'] = dict(
 OBJETIVO="Usar a propagação retilínea da luz para explicar sombra, penumbra, câmara escura e eclipses, e explicar a cor dos objetos.",
 PRE_REQUISITOS="Espectro eletromagnético (luz visível).",
 QUADROS=[
  ("Quadro 1 · Luz, sombra e câmara escura", r"""
## Princípios da óptica

- **Fonte primária:** produz luz (Sol, lâmpada). **Secundária:** reflete luz (Lua, mesa).
- **Propagação retilínea:** num meio homogêneo, a luz anda em **linha reta** (raio de luz).
- **Independência:** raios que se cruzam continuam sem se perturbar.
- **Meios:** transparente (vidro), translúcido (papel vegetal), opaco (madeira).
""" + D_SOMBRA + r"""
- **Sombra:** região que não recebe luz da fonte. **Penumbra:** recebe luz de **parte** da fonte (fonte grande).
- **Eclipses** são sombra e penumbra no espaço.

**Câmara escura:** caixa com um furinho. Os raios cruzam no furo e formam imagem **invertida**. Por semelhança de triângulos:

$$\frac{i}{o} = \frac{p'}{p}$$

- $i$, $o$: alturas da imagem e do objeto; $p'$, $p$: distâncias da imagem e do objeto ao furo.

**Exemplo.** Prédio de 15 m a 30 m do furo, caixa de 20 cm: $i = 15 \cdot 0{,}20/30 = 0{,}10$ m (10 cm, invertida).
"""),
  ("Quadro 2 · Cor", r"""
## Por que vemos cores

- A **luz branca** é a mistura de todas as cores (o prisma separa: vermelho, laranja, amarelo, verde, azul, anil, violeta).
- A **cor de um objeto** é a cor da luz que ele **reflete**; as outras ele absorve.
  - Camisa vermelha sob luz branca: reflete o vermelho, absorve o resto.
  - Camisa vermelha sob luz verde: não há vermelho para refletir → parece **preta**.
- **Branco** reflete todas; **preto** absorve todas (e esquenta mais ao sol).

**Telas** (celular, TV) misturam luz **vermelha, verde e azul** (RGB): vermelho + verde = amarelo; as três = branco.

**Tintas** funcionam ao contrário: cada pigmento absorve cores; misturando muitas, fica escuro.

**Atenção:** a cor não está "dentro" do objeto: depende da luz que chega · sombra não é a mesma coisa que penumbra.
""")],
 DUVIDAS=[
  ("Por que a imagem da câmara escura sai de cabeça para baixo?", "Os raios do topo descem e os da base sobem, cruzando no furinho. Por isso a imagem fica invertida."),
  ("Se eu aumentar o furo, a imagem melhora?", "Fica mais clara, mas mais borrada: cada ponto do objeto vira uma mancha do tamanho do furo."),
  ("Por que o céu é azul?", "A luz do Sol espalha nas moléculas do ar, e o azul se espalha muito mais que o vermelho. No pôr do sol, a luz atravessa mais ar e sobra o avermelhado."),
  ("Roupa preta esquenta mais por quê?", "Porque absorve todas as cores da luz (e o infravermelho), transformando em calor; a branca reflete a maior parte."),
  ("Misturar tinta azul e amarela dá verde, mas luz azul e amarela não. Por quê?", "Luz se soma (síntese aditiva). Tintas absorvem cores (síntese subtrativa): o que sobra das duas é o verde."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um poste de 6,0 m projeta uma sombra de 4,0 m. No mesmo instante, qual a sombra de uma pessoa de 1,5 m?",
   "Os raios do Sol são paralelos: triângulos semelhantes. Sombra $= 1{,}5 \\cdot 4{,}0/6{,}0 = 1{,}0$ m."),
  ("Que cor parece uma bandeira verde e amarela iluminada só por luz vermelha?",
   "O verde absorve o vermelho → parece **preto**. O amarelo reflete vermelho e verde → sob luz vermelha parece **vermelho**."),
 ],
 EXPERIMENTO=dict(
  titulo="Câmara escura de caixa de sapato",
  tempo="1 período em grupos de 4 (dia claro, perto de uma janela)",
  pergunta="Como o tamanho da imagem numa câmara escura depende da distância do objeto e do comprimento da caixa?",
  hipoteses="- \"A imagem tem sempre o mesmo tamanho.\"\n- \"Objeto mais longe, imagem menor.\"\n- \"A imagem fica de cabeça para cima.\"",
  materiais="Caixa de sapato (ou tubo de papelão), papel vegetal (tela), papel-alumínio, agulha, fita, régua, trena, um objeto iluminado (janela, lâmpada acesa ou cartaz grande com letras).",
  seguranca="Nunca aponte a câmara para o Sol. O professor faz os cortes com estilete.",
  procedimento="1. Corte uma janela num lado da caixa e cubra com papel-alumínio; faça um furinho com a agulha.\n2. Do lado oposto, cole o papel vegetal como tela e cubra a cabeça com um pano para ver a imagem.\n3. Meça a altura do objeto ($o$) e o comprimento da caixa ($p'$).\n4. Afaste-se do objeto a 2, 4 e 6 m ($p$) e meça a altura da imagem ($i$).\n5. Repita com um furo maior.",
  tabela=(["p (m)", "p' (m)", "i medida (cm)", "i prevista = o·p'/p (cm)"], 6),
  analise="1. A imagem é direita ou invertida? Por quê?\n2. Como $i$ mudou ao se afastar? Compare com a previsão.\n3. O que o furo maior fez com o brilho e a nitidez?\n4. Que relação há entre a câmara escura e o olho humano?",
  esperado="A imagem sai invertida e diminui com a distância, seguindo $i = o\\,p'/p$ com erro de alguns milímetros. Furo maior deixa a imagem mais clara e mais borrada. O olho funciona como uma câmara escura com lente: a imagem na retina também é invertida.",
  retomada="- **Propagação retilínea** e semelhança de triângulos.\n- **Imagem invertida** (raios se cruzam).\n- Ligação com o **olho** e a máquina fotográfica.",
  sem_laboratorio="Use a simulação de sombra e cor: varie o tamanho da fonte e veja a penumbra; depois ilumine objetos coloridos com luzes de cores diferentes e registre a cor percebida.",
 ),
 PLANO_B="Desenhe a fonte, o objeto e a sombra (Quadro 1). Com uma lanterna pequena e uma grande, mostre na parede a diferença entre sombra e penumbra.",
 SAIDA="\"Uma camisa azul iluminada só com luz vermelha parece de que cor? Por quê?\" (Preta: não há luz azul para ela refletir.)",
)

D_EPL = d('0 0 330 100', l(165, 10, 165, 90, 4) + c(80, 50, 8) + c(250, 50, 8) + l(80, 50, 165, 25, 1.5) + l(165, 25, 60, 10, 1.5) + l(165, 25, 250, 50, 1, '4 4')
    + t(80, 75, 'objeto', 'middle', 10) + t(250, 75, 'imagem', 'middle', 10) + l(80, 92, 165, 92, 1) + l(165, 92, 250, 92, 1) + t(122, 88, 'd', 'middle', 10) + t(208, 88, 'd', 'middle', 10), 330)

GUIAS['espelhos-planos'] = dict(
 OBJETIVO="Aplicar as leis da reflexão, construir a imagem num espelho plano e calcular o número de imagens em espelhos associados.",
 PRE_REQUISITOS="Propagação retilínea da luz.",
 QUADROS=[
  ("Quadro 1 · Reflexão e imagem", r"""
## Reflexão da luz

**Leis da reflexão:**

1. O raio incidente, o raio refletido e a **normal** (reta perpendicular ao espelho) estão no mesmo plano.
2. **Ângulo de incidência = ângulo de reflexão** (medidos a partir da normal).

- **Reflexão regular:** superfície lisa (espelho) → raios saem organizados → imagem.
- **Reflexão difusa:** superfície rugosa (papel, parede) → raios espalham → vemos o objeto, sem imagem.

**Imagem no espelho plano:**
""" + D_EPL + r"""
- **Virtual** (formada pelos prolongamentos dos raios, atrás do espelho).
- **Direita** e do **mesmo tamanho** que o objeto.
- **Simétrica:** à mesma distância do espelho que o objeto.
- **Troca esquerda e direita** (reversa): por isso "AMBULÂNCIA" vem escrito ao contrário.
"""),
  ("Quadro 2 · Translação e associação", r"""
## Espelhos em movimento e associados

**Translação:** se você se afasta $x$ do espelho, a imagem se afasta $x$ do espelho e **$2x$ de você**.

- Se o **espelho** anda $x$, a imagem anda $2x$.

**Espelho mínimo:** para se ver de corpo inteiro, basta um espelho com **metade da sua altura** (começando na metade da altura dos olhos), a qualquer distância.

**Espelhos associados** (formando um ângulo $\alpha$):

$$n = \frac{360°}{\alpha} - 1$$

- $n$: número de imagens (fórmula exata quando $360/\alpha$ é inteiro e par; nos outros casos, depende de onde está o objeto).
- Ex.: $90°$ → 3 imagens; $60°$ → 5; espelhos paralelos ($\alpha \to 0$) → infinitas imagens (provador de loja, elevador).

**Exemplo.** Pessoa de 1,70 m, olhos a 1,60 m: espelho de $1{,}65 - 0{,}80 = 0{,}85$ m, começando a 0,80 m do chão.

**Atenção:** a imagem não está "na superfície" do espelho, está atrás dele · se afastar do espelho não faz você caber mais nele.
""")],
 DUVIDAS=[
  ("Se eu me afastar do espelho, consigo me ver inteiro?", "Não muda: a imagem diminui na mesma proporção que o espelho \"parece\" diminuir. O que importa é o espelho ter metade da sua altura."),
  ("Por que o espelho troca esquerda e direita, mas não cima e baixo?", "Na verdade ele troca frente e trás (a imagem fica de frente para você). Como imaginamos a imagem como uma pessoa que se virou, chamamos isso de troca de esquerda e direita."),
  ("Onde está a imagem: na superfície do espelho?", "Atrás do espelho, à mesma distância que você está dele. Por isso é preciso focar o olho \"longe\" para ver a imagem nítida."),
  ("Por que a parede branca não forma imagem se reflete muita luz?", "A superfície é rugosa: a reflexão é difusa, os raios se espalham em todas as direções."),
  ("Por que o provador da loja mostra infinitas imagens?", "Com dois espelhos frente a frente, cada imagem vira objeto para o outro espelho, várias vezes; as imagens vão ficando mais escuras e distantes."),
 ],
 EXEMPLOS_EXTRA=[
  ("Quantas imagens se formam entre dois espelhos planos a 60°?",
   "$n = 360/60 - 1 = 5$ imagens."),
  ("Uma pessoa está a 2,0 m de um espelho e se afasta 1,0 m. A que distância ela fica da própria imagem?",
   "Fica a 3,0 m do espelho, e a imagem a 3,0 m atrás dele: distância pessoa–imagem $= 6{,}0$ m (antes era 4,0 m)."),
 ],
 EXPERIMENTO=dict(
  titulo="Espelhos que multiplicam",
  tempo="1 período em grupos de 4",
  pergunta="Como o número de imagens entre dois espelhos depende do ângulo entre eles?",
  hipoteses="- \"Ângulo menor, menos imagens.\"\n- \"O número de imagens é sempre o mesmo.\"\n- \"Há uma regra que liga ângulo e número de imagens.\"",
  materiais="2 espelhos planos pequenos (de bolsa ou ladrilho espelhado), fita adesiva (como dobradiça), transferidor desenhado numa folha, uma moeda ou boneco pequeno.",
  seguranca="Espelhos sem bordas cortantes (cubra com fita). Se quebrar, chame o professor.",
  procedimento="1. Una os espelhos pela borda com fita, formando uma dobradiça.\n2. Coloque-os de pé sobre o transferidor com ângulos de 120°, 90°, 72°, 60°, 45° e 30°.\n3. Ponha a moeda entre eles e conte as imagens.\n4. Para 90°, mude a moeda de lugar e veja se o número muda.",
  tabela=(["Ângulo α", "Imagens contadas", "360/α", "360/α − 1"], 6),
  analise="1. Compare as imagens contadas com 360/α − 1. A regra funciona?\n2. Em quais ângulos a contagem foi mais difícil? Por quê?\n3. O que aconteceria com os espelhos quase paralelos?\n4. Onde esse efeito é usado (caleidoscópio, provador)?",
  esperado="Contagens: 120° → 2; 90° → 3; 72° → 4; 60° → 5; 45° → 7; 30° → 11, de acordo com 360/α − 1. Em ângulos pequenos é difícil contar (imagens escuras e sobrepostas). Quase paralelos: muitas imagens.",
  retomada="- **Imagem** de imagem em espelhos associados.\n- **Simetria** da imagem no espelho plano.\n- Teste de uma **regra matemática** com dados.",
  sem_laboratorio="Use a simulação de espelho plano: mova o objeto e o observador e trace os raios até o olho; verifique que a imagem fica à mesma distância atrás do espelho.",
 ),
 PLANO_B="Desenhe a construção da imagem com dois raios (Quadro 1). Escreva \"AMBULÂNCIA\" invertido no quadro e peça a um aluno para ler com o espelho do celular.",
 SAIDA="\"Você está a 1 m do espelho. A que distância está da sua imagem?\" (2 m.)",
)

D_CONC = d('0 0 330 100', l(10, 55, 320, 55, 1) + p('M300 10Q280 55 300 100', 3) + c(200, 55, 3, '', '#111') + c(100, 55, 3, '', '#111') + t(200, 72, 'F', 'middle', 11) + t(100, 72, 'C', 'middle', 11) + t(300, 72, 'V', 'start', 11)
    + s(30, 55, 30, 25, 2.5) + l(30, 25, 296, 25, 1.5) + l(296, 25, 141, 73, 1.5) + s(141, 55, 141, 72, 2) + t(30, 96, 'objeto', 'middle', 10) + t(141, 96, 'imagem', 'middle', 10), 330)

GUIAS['espelhos-esfericos'] = dict(
 OBJETIVO="Construir imagens em espelhos côncavos e convexos, usar a equação de Gauss e o aumento linear, e reconhecer aplicações.",
 PRE_REQUISITOS="Reflexão e espelho plano.",
 QUADROS=[
  ("Quadro 1 · Espelhos côncavo e convexo", r"""
## Espelhos esféricos

**Côncavo:** superfície refletora "por dentro" (como uma colher olhando a parte funda). **Convexo:** "por fora" (parte de trás da colher).

**Elementos:** vértice (V), centro de curvatura (C), **foco** (F), no meio entre V e C: $f = R/2$.

**Raios notáveis:**

- Raio **paralelo** ao eixo → reflete passando pelo **foco** (côncavo) ou parecendo vir dele (convexo).
- Raio que passa pelo **foco** → reflete paralelo.
- Raio pelo **centro** → volta sobre si mesmo.
""" + D_CONC + r"""
**Côncavo:**

- Objeto **longe** (além de C): imagem **real, invertida e menor** (entre F e C).
- Objeto **entre F e o espelho:** imagem **virtual, direita e maior** (espelho de maquiagem).

**Convexo:** imagem sempre **virtual, direita e menor**, com campo de visão maior (retrovisor, espelho de garagem).
"""),
  ("Quadro 2 · Equação de Gauss", r"""
## Cálculos

$$\frac{1}{f} = \frac{1}{p} + \frac{1}{p'} \qquad A = \frac{i}{o} = -\frac{p'}{p}$$

- $f$: distância focal (**positiva** no côncavo, **negativa** no convexo)
- $p$: distância do objeto ao espelho; $p'$: da imagem (**positiva = real**, na frente; **negativa = virtual**, atrás)
- $A$: aumento (**negativo = invertida**; $|A| > 1$ = maior)

**Exemplo.** Côncavo, $f = 10$ cm:

1. $p = 30$ cm: $\dfrac{1}{p'} = \dfrac{1}{10} - \dfrac{1}{30} = \dfrac{2}{30} \Rightarrow p' = 15$ cm; $A = -0{,}5$ → real, invertida, metade do tamanho.
2. $p = 5$ cm: $\dfrac{1}{p'} = \dfrac{1}{10} - \dfrac{1}{5} \Rightarrow p' = -10$ cm; $A = +2$ → virtual, direita, duas vezes maior.

**Aplicações:** farol e lanterna (lâmpada no foco do côncavo → feixe paralelo); antena parabólica; espelho de dentista; retrovisor e espelho de loja (convexo).

**Atenção:** no convexo, $f$ entra **negativo** · confira o sinal de $p'$ antes de dizer se é real ou virtual.
""")],
 DUVIDAS=[
  ("Por que no retrovisor está escrito que os objetos estão mais perto do que parecem?", "O espelho convexo forma imagens menores, e o cérebro interpreta \"menor\" como \"mais longe\"."),
  ("Imagem real e virtual: qual a diferença na prática?", "A real é formada pelos próprios raios e pode ser projetada numa tela. A virtual é formada pelos prolongamentos: só se vê olhando o espelho."),
  ("Por que na colher eu apareço de cabeça para baixo?", "A parte funda é um espelho côncavo e você está longe do foco: a imagem é real e invertida. Pela parte de trás (convexa), aparece direita e menor."),
  ("Para que serve o sinal negativo?", "Ele carrega informação: $p'$ negativo = imagem virtual; $A$ negativo = imagem invertida; $f$ negativo = espelho convexo."),
  ("Objeto exatamente no foco do côncavo forma imagem onde?", "Os raios saem paralelos e não se encontram: a imagem fica \"no infinito\" (é o princípio do farol, ao contrário)."),
 ],
 EXEMPLOS_EXTRA=[
  ("Espelho côncavo com $f = 20$ cm e objeto a 60 cm. Ache a imagem.",
   "$\\dfrac{1}{p'} = \\dfrac{1}{20} - \\dfrac{1}{60} = \\dfrac{2}{60} \\Rightarrow p' = 30$ cm; $A = -30/60 = -0{,}5$: real, invertida, metade do tamanho."),
  ("Espelho convexo com $f = -30$ cm e objeto a 30 cm. Ache a imagem.",
   "$\\dfrac{1}{p'} = -\\dfrac{1}{30} - \\dfrac{1}{30} \\Rightarrow p' = -15$ cm; $A = +15/30 = +0{,}5$: virtual, direita, metade do tamanho."),
 ],
 EXPERIMENTO=dict(
  titulo="O foco do espelho de maquiagem",
  tempo="1 período em grupos de 4 (sala com janela iluminada ou lâmpada)",
  pergunta="A equação de Gauss prevê onde se forma a imagem real de um espelho côncavo?",
  hipoteses="- \"A imagem sempre fica no foco.\"\n- \"Objeto mais perto, imagem mais longe.\"\n- \"A imagem real é sempre invertida.\"",
  materiais="Espelho côncavo de maquiagem (lado de aumento), folha branca como tela, trena, uma lâmpada acesa (ou vela com supervisão), fita.",
  seguranca="Não reflita a luz do Sol nos olhos de ninguém nem em papel (pode queimar). Vela só com o professor.",
  procedimento="1. **Foco:** aponte o espelho para uma janela distante e mova a folha até a imagem ficar nítida. A distância espelho–folha é $f$.\n2. Coloque a lâmpada a 3 distâncias $p$ maiores que $f$ (por exemplo 2f, 3f, 4f).\n3. Para cada uma, ache a posição da tela com imagem nítida e meça $p'$.\n4. Anote se a imagem é direita ou invertida, maior ou menor.",
  tabela=(["p (cm)", "p' medido (cm)", "p' previsto por Gauss (cm)", "Imagem: invertida? maior?"], 4),
  analise="1. Compare $p'$ medido com o previsto. Qual a diferença em %?\n2. O que acontece com $p'$ quando o objeto se aproxima do foco?\n3. Por que, com o objeto entre F e o espelho, não se consegue projetar a imagem?\n4. Onde fica a lâmpada num farol de carro?",
  esperado="O foco de espelhos de maquiagem costuma ficar entre 10 e 25 cm. Os $p'$ medidos ficam a poucos centímetros do previsto. Ao aproximar o objeto do foco, a imagem se afasta e cresce; dentro do foco a imagem é virtual e não se projeta. No farol, a lâmpada fica no foco.",
  retomada="- **Equação de Gauss** e aumento.\n- **Imagem real** (projetável) × **virtual**.\n- Aplicações: farol, espelho de maquiagem.",
  sem_laboratorio="Use a simulação de banco óptico: mova o objeto ao longo do eixo do espelho côncavo e anote a natureza da imagem em 5 posições; repita com o convexo.",
 ),
 PLANO_B="Use uma colher de inox: a turma olha o próprio reflexo nos dois lados. Desenhe os raios notáveis (Quadro 1) e resolva os dois casos do Quadro 2.",
 SAIDA="\"Por que o retrovisor do lado do passageiro é convexo?\" (Mostra uma região maior; as imagens ficam menores e direitas.)",
)

D_SNELL = d('0 0 330 100', p('M10 50H320V98H10z', 1, '#ddd') + l(10, 50, 320, 50, 2) + l(165, 5, 165, 98, 1, '4 4') + s(100, 8, 165, 50, 2) + s(165, 50, 200, 95, 2)
    + t(140, 30, 'θ₁', 'middle', 11) + t(178, 80, 'θ₂', 'middle', 11) + t(260, 30, 'ar: n₁', 'middle', 11) + t(260, 80, 'água: n₂', 'middle', 11), 330)

GUIAS['refracao-snell'] = dict(
 OBJETIVO="Calcular o índice de refração, aplicar a lei de Snell e explicar reflexão total, dispersão e efeitos do dia a dia.",
 PRE_REQUISITOS="Reflexão; velocidade da luz.",
 QUADROS=[
  ("Quadro 1 · Índice de refração e Snell", r"""
## Refração da luz

**Refração:** a luz muda de **meio** e de **velocidade**. Se entra inclinada, muda de **direção**.

**Índice de refração:**

$$n = \frac{c}{v}$$

- $c = 3{,}0 \times 10^8$ m/s (vácuo); $v$: velocidade da luz no meio. $n$ não tem unidade e é $\ge 1$.
- Ar ≈ 1,00 · água ≈ 1,33 · vidro ≈ 1,5 · diamante ≈ 2,4.
""" + D_SNELL + r"""
**Lei de Snell:**

$$n_1\,\text{sen}\,\theta_1 = n_2\,\text{sen}\,\theta_2$$

- Ângulos medidos a partir da **normal**.
- Entrando num meio **mais refringente** ($n$ maior): a luz **se aproxima da normal**. Saindo: se afasta.
- Raio perpendicular à superfície ($\theta_1 = 0$): passa sem desviar.

**Exemplo.** Ar → água, $\theta_1 = 45°$: $\text{sen}\,\theta_2 = 0{,}707/1{,}33 \approx 0{,}53 \Rightarrow \theta_2 \approx 32°$.
"""),
  ("Quadro 2 · Reflexão total e dispersão", r"""
## Efeitos da refração

**Reflexão total:** saindo de um meio **mais** refringente para um **menos** refringente, acima do **ângulo limite** a luz não sai: reflete toda.

$$\text{sen}\,L = \frac{n_{menor}}{n_{maior}}$$

- Água → ar: $L \approx 49°$ · vidro → ar: $\approx 42°$ · diamante: $\approx 24°$ (por isso brilha tanto).
- **Fibra óptica:** a luz fica presa no vidro por reflexões totais sucessivas (internet, exames de endoscopia).

**Dispersão:** cada cor tem um índice um pouco diferente → o **prisma** separa a luz branca; o **arco-íris** vem da refração e reflexão nas gotas de chuva.

**No dia a dia:**

- Lápis "quebrado" no copo; piscina parece mais rasa do que é.
- Miragem no asfalto quente (ar quente com $n$ menor desvia a luz do céu).

**Atenção:** o ângulo é com a **normal**, não com a superfície · reflexão total só acontece do meio de $n$ maior para o de $n$ menor.
""")],
 DUVIDAS=[
  ("Por que a luz muda de direção se só muda de velocidade?", "Pense num carro que sai do asfalto para a areia na diagonal: uma roda chega antes na areia e freia primeiro, e o carro vira. Com a frente de onda da luz acontece algo parecido."),
  ("A piscina parece mais rasa. Quanto?", "Olhando de cima, a profundidade aparente é a real dividida por cerca de 1,33. Uma piscina de 2,0 m parece ter cerca de 1,5 m. Por isso é perigoso pular sem conhecer a profundidade."),
  ("Por que o arco-íris aparece de costas para o Sol?", "A luz entra na gota, reflete no fundo dela e volta, separando as cores. Só vemos o arco olhando para o lado oposto ao Sol."),
  ("Índice de refração pode ser menor que 1?", "Para a luz em materiais comuns, não: nada que conhecemos deixa a luz andar mais rápido que no vácuo."),
  ("O que é a miragem na estrada?", "O ar perto do asfalto quente tem índice menor e curva a luz do céu para cima: parece uma poça refletindo o céu."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um raio passa do ar para o vidro ($n = 1{,}50$) com 30° de incidência. Qual o ângulo de refração?",
   "$1{,}00 \\cdot \\text{sen}\\,30° = 1{,}50 \\cdot \\text{sen}\\,\\theta_2 \\Rightarrow \\text{sen}\\,\\theta_2 = 0{,}50/1{,}50 \\approx 0{,}33 \\Rightarrow \\theta_2 \\approx 19{,}5°$."),
  ("Qual a velocidade da luz na água ($n = 1{,}33$)?",
   "$v = c/n = 3{,}0 \\times 10^8/1{,}33 \\approx 2{,}3 \\times 10^8$ m/s."),
 ],
 EXPERIMENTO=dict(
  titulo="A moeda que sobe",
  tempo="1 período em grupos de 4",
  pergunta="Quanto mais raso parece o fundo de um copo com água? A razão profundidade real/aparente é sempre a mesma?",
  hipoteses="- \"A água não muda a posição aparente.\"\n- \"Parece mais raso só um pouquinho.\"\n- \"A razão é igual ao índice de refração.\"",
  materiais="Copo alto transparente de lados retos (ou pote), água, moeda, régua, um clipe preso a um palito como marcador, fita.",
  seguranca="Atividade segura. Seque a mesa.",
  procedimento="1. Coloque a moeda no fundo e encha com 4 cm de água.\n2. Olhando de cima, bem na vertical, deslize o marcador por fora do copo até ele parecer estar na mesma altura da moeda (sem paralaxe: mexa a cabeça e veja se continuam alinhados).\n3. Meça a profundidade aparente (da superfície da água ao marcador) e a real (4 cm).\n4. Repita com 8 e 12 cm de água.",
  tabela=(["Profundidade real (cm)", "Profundidade aparente (cm)", "real ÷ aparente"], 3),
  analise="1. A moeda pareceu mais rasa? Quanto?\n2. A razão real ÷ aparente ficou constante? Perto de que valor?\n3. Compare com o índice de refração da água.\n4. Por que é perigoso pular de cabeça em rio ou piscina desconhecida?",
  esperado="A moeda parece mais perto da superfície. A razão real ÷ aparente fica perto de 1,3 (o índice da água, 1,33), com erro de alguns décimos pela dificuldade de alinhar. A água engana a nossa noção de profundidade.",
  retomada="- **Refração** na superfície água–ar.\n- **Profundidade aparente** ≈ real/n (olhando de cima).\n- **Medida sem paralaxe**.",
  sem_laboratorio="Use a simulação de Snell: para ar → água, varie o ângulo de incidência de 10° em 10°, anote o refratado e confira $n_1\\,\\text{sen}\\,\\theta_1 = n_2\\,\\text{sen}\\,\\theta_2$; inverta os meios e encontre o ângulo limite.",
 ),
 PLANO_B="Faça o truque da moeda no copo opaco: a turma se afasta até não ver a moeda; ao colocar água, ela \"aparece\". Desenhe os raios (Quadro 1).",
 SAIDA="\"Ao entrar na água, a luz se aproxima ou se afasta da normal? Por quê?\" (Aproxima: a água tem índice maior, a luz fica mais lenta.)",
)

D_LENTE = d('0 0 330 100', l(10, 50, 320, 50, 1) + p('M165 10Q180 50 165 90Q150 50 165 10z', 2) + c(110, 50, 3, '', '#111') + c(220, 50, 3, '', '#111') + t(110, 66, 'F', 'middle', 11) + t(220, 66, 'F', 'middle', 11)
    + s(40, 50, 40, 22, 2.5) + l(40, 22, 165, 22, 1.5) + l(165, 22, 263, 72, 1.5) + l(40, 22, 263, 72, 1, '3 3') + s(263, 50, 263, 71, 2) + t(40, 92, 'objeto', 'middle', 10) + t(263, 96, 'imagem real', 'middle', 10), 330)

GUIAS['lentes-esfericas'] = dict(
 OBJETIVO="Construir imagens em lentes convergentes e divergentes, usar Gauss e a vergência (dioptria) e reconhecer usos de lentes.",
 PRE_REQUISITOS="Refração; equação de Gauss nos espelhos.",
 QUADROS=[
  ("Quadro 1 · Lentes convergentes e divergentes", r"""
## Lentes esféricas

**Lente:** peça transparente que **refrata** a luz em duas superfícies curvas.

- **Convergente** (bordas finas, no ar): junta os raios paralelos num **foco real**. Ex.: lupa, câmera, projetor.
- **Divergente** (bordas grossas): espalha os raios; eles parecem vir de um **foco virtual**. Ex.: óculos de miopia.

**Raios notáveis:**

- Paralelo ao eixo → sai passando pelo foco (ou parecendo vir dele, na divergente).
- Pelo **centro óptico** → passa sem desviar.
- Pelo foco → sai paralelo.
""" + D_LENTE + r"""
**Convergente:** objeto além de $2f$ → imagem **real, invertida, menor** (câmera, olho). Objeto entre $f$ e a lente → imagem **virtual, direita, maior** (lupa).

**Divergente:** imagem sempre **virtual, direita, menor**.
"""),
  ("Quadro 2 · Gauss e vergência", r"""
## Cálculos

$$\frac{1}{f} = \frac{1}{p} + \frac{1}{p'} \qquad A = -\frac{p'}{p} \qquad V = \frac{1}{f}$$

- $f$: positivo na **convergente**, negativo na **divergente**
- $p' > 0$: imagem real (do outro lado da lente); $p' < 0$: virtual (do mesmo lado do objeto)
- **Vergência** $V$ em **dioptrias** (di) $=$ 1/m, com $f$ em **metros**. É o "grau" dos óculos.

**Exemplo (lupa).** $f = 5$ cm, formiga a 4 cm:

1. $\dfrac{1}{p'} = \dfrac{1}{5} - \dfrac{1}{4} = -\dfrac{1}{20} \Rightarrow p' = -20$ cm (virtual)
2. $A = -\dfrac{-20}{4} = +5$: direita e 5 vezes maior

**Exemplo (óculos).** Lente de $-2{,}0$ di: $f = 1/(-2{,}0) = -0{,}50$ m, divergente.

**Usos:** óculos e lentes de contato, câmera do celular, projetor, microscópio, luneta.

**Atenção:** dioptria exige $f$ em **metros** · lupa só aumenta com o objeto **dentro** da distância focal.
""")],
 DUVIDAS=[
  ("Lupa pode queimar papel? Por quê?", "Pode: ela concentra os raios do Sol (quase paralelos) no foco, num ponto pequeno e muito quente. Por isso não se deve deixar lupas ao sol nem fazer isso sem supervisão."),
  ("O que quer dizer \"3 graus\" nos óculos?", "É a vergência: 3 dioptrias, ou seja, distância focal de 1/3 m (cerca de 33 cm). Positivo para convergente, negativo para divergente."),
  ("Uma lente convergente sempre aumenta?", "Não. Com o objeto longe, a imagem é real e menor (é o que acontece no olho e na câmera). Só aumenta (como lupa) com o objeto entre o foco e a lente."),
  ("Por que a lente de óculos de miopia deixa os olhos da pessoa menores na foto?", "É divergente: forma imagens menores. As de hipermetropia, convergentes, aumentam os olhos."),
  ("Lente de vidro dentro da água continua convergente?", "Continua, mas fraca, porque o vidro e a água têm índices mais próximos. Por isso enxergamos mal debaixo d'água sem máscara."),
 ],
 EXEMPLOS_EXTRA=[
  ("Lente convergente com $f = 10$ cm e objeto a 30 cm. Onde fica a imagem e como ela é?",
   "$\\dfrac{1}{p'} = \\dfrac{1}{10} - \\dfrac{1}{30} \\Rightarrow p' = 15$ cm (real, do outro lado); $A = -0{,}5$: invertida e com metade do tamanho."),
  ("Uma lente tem vergência de +2,5 di. Qual a distância focal? É convergente ou divergente?",
   "$f = 1/V = 1/2{,}5 = 0{,}40$ m = 40 cm; vergência positiva: **convergente**."),
 ],
 EXPERIMENTO=dict(
  titulo="Medindo uma lupa",
  tempo="1 período em grupos de 4",
  pergunta="Qual a distância focal de uma lupa? A equação de Gauss prevê onde a imagem se forma?",
  hipoteses="- \"A imagem se forma sempre no foco.\"\n- \"Objeto mais longe, imagem mais longe.\"\n- \"Toda imagem de lupa é aumentada.\"",
  materiais="Lupa (lente convergente), folha branca como tela, trena, lâmpada acesa ou janela iluminada, fita.",
  seguranca="**Nunca** aponte a lupa para o Sol com papel ou pele no foco (queima). Não olhe o Sol pela lupa.",
  procedimento="1. **Foco:** projete na folha a imagem de uma janela distante; a distância lente–folha é $f$. Calcule a vergência em di.\n2. Coloque a lâmpada a 3 distâncias $p$ maiores que $f$ e ache $p'$ (imagem nítida na tela).\n3. Anote se a imagem é direita ou invertida, maior ou menor.\n4. Olhe um texto pela lupa com ela a menos de $f$ do papel: como é a imagem?",
  tabela=(["p (cm)", "p' medido (cm)", "p' previsto (cm)", "Imagem (invertida? maior?)"], 4),
  analise="1. Qual a vergência da sua lupa?\n2. Os valores de $p'$ batem com Gauss?\n3. Por que a imagem do texto (objeto dentro do foco) não aparece na tela?\n4. Que tipo de imagem se forma na retina do olho? E no sensor do celular?",
  esperado="Lupas comuns têm f entre 5 e 15 cm (cerca de +7 a +20 di). As imagens projetadas são reais e invertidas, com $p'$ próximo do previsto. Com o texto dentro do foco, a imagem é virtual, direita e maior: só se vê olhando pela lente. No olho e na câmera, as imagens são reais, invertidas e menores.",
  retomada="- **Gauss** e **vergência**.\n- **Imagem real × virtual**.\n- A lente do olho e da câmera.",
  sem_laboratorio="Use a simulação de banco óptico com a lente: registre a imagem para objeto em 3f, 2f, 1,5f e 0,5f; repita com a lente divergente.",
 ),
 PLANO_B="Desenhe as duas lentes com os raios (Quadro 1). Use uma garrafa PET com água como lente para mostrar texto aumentado ou invertido.",
 SAIDA="\"Óculos de −2 graus: a lente é convergente ou divergente? Qual a distância focal?\" (Divergente; 0,5 m.)",
)

D_OLHO = d('0 0 330 100', c(200, 50, 40) + p('M162 35q-6 15 0 30', 2) + p('M170 50a5 16 0 1 0 0.1 0', 1.5) + p('M238 25q10 25 0 50', 3) + t(250, 20, 'retina', 'start', 10) + t(160, 96, 'cristalino (lente)', 'middle', 10)
    + l(20, 35, 165, 35, 1) + l(20, 65, 165, 65, 1) + l(165, 35, 238, 50, 1) + l(165, 65, 238, 50, 1) + t(60, 25, 'luz', 'middle', 10), 330)

GUIAS['olho-defeitos-visao'] = dict(
 OBJETIVO="Explicar o olho como sistema óptico, a acomodação, os defeitos de visão e o tipo de lente que corrige cada um, calculando o grau.",
 PRE_REQUISITOS="Lentes esféricas e vergência.",
 QUADROS=[
  ("Quadro 1 · O olho", r"""
## O olho humano
""" + D_OLHO + r"""
- **Córnea e cristalino** funcionam como uma lente **convergente**.
- A imagem se forma na **retina**: real, invertida e menor (o cérebro "desvira").
- **Íris:** controla a abertura da **pupila** (quantidade de luz).
- **Acomodação:** músculos mudam a curvatura do cristalino para focalizar perto ou longe.
  - **Ponto remoto:** o mais longe que se vê nítido (olho normal: "infinito").
  - **Ponto próximo:** o mais perto (olho normal jovem: cerca de 25 cm).
"""),
  ("Quadro 2 · Defeitos e correção", r"""
## Defeitos de visão

| Defeito | O que acontece | Vê mal | Correção |
|---|---|---|---|
| **Miopia** | imagem se forma **antes** da retina (olho longo) | de longe | lente **divergente** ($-$) |
| **Hipermetropia** | imagem **depois** da retina (olho curto) | de perto | lente **convergente** ($+$) |
| **Presbiopia** | cristalino perde a acomodação (idade) | de perto | convergente ($+$), óculos de leitura |
| **Astigmatismo** | córnea com curvaturas diferentes | imagens distorcidas | lente cilíndrica |

**Grau da miopia:** a lente deve levar um objeto no infinito para o ponto remoto: $f = -(\text{ponto remoto})$.

**Exemplo.** Míope com ponto remoto de 50 cm: $f = -0{,}50$ m → $V = -2{,}0$ di.

**Cuidados:** exame com oftalmologista; luz adequada para ler; pausas nas telas (olhar longe a cada 20 minutos); óculos de sol com proteção UV.

**Atenção:** quem é míope usa grau **negativo** · óculos não "curam", só corrigem enquanto estão no rosto.
""")],
 DUVIDAS=[
  ("Se a imagem na retina é invertida, por que vemos tudo direito?", "O cérebro interpreta os sinais e já aprendeu a montar a imagem certa. Não há nada \"de cabeça para baixo\" para nós."),
  ("Usar óculos piora a vista?", "Não. A lente corrige o foco; a mudança de grau com o tempo vem do crescimento do olho ou da idade, não dos óculos."),
  ("Ficar muito no celular causa miopia?", "Pesquisas associam muito tempo de visão de perto e pouco tempo ao ar livre a mais miopia em crianças e jovens. Pausas e atividades ao ar livre ajudam."),
  ("Por que os mais velhos afastam o livro para ler?", "É a presbiopia: o cristalino fica menos flexível e o ponto próximo se afasta."),
  ("Óculos de outra pessoa servem?", "Não é recomendado. O grau, o astigmatismo e a distância entre os olhos variam; usar o grau errado causa dor de cabeça e cansaço."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um hipermetrope tem ponto próximo a 1,0 m e quer ler a 25 cm. Que lente precisa?",
   "A lente deve formar, de um objeto a 0,25 m, uma imagem virtual a 1,0 m: $V = \\dfrac{1}{0{,}25} - \\dfrac{1}{1{,}0} = 4 - 1 = +3{,}0$ di (convergente)."),
  ("Um míope tem ponto remoto a 2,0 m. Qual o grau da lente?",
   "$f = -2{,}0$ m → $V = 1/f = -0{,}5$ di (divergente)."),
 ],
 EXPERIMENTO=dict(
  titulo="Ponto próximo e ponto cego",
  tempo="1 período em duplas (dados juntados na turma, sem nomes)",
  pergunta="Qual é o ponto próximo dos olhos da turma? Todo mundo tem um ponto cego?",
  hipoteses="- \"Todos enxergam nítido a 10 cm.\"\n- \"O ponto próximo é igual para todos.\"\n- \"Ponto cego só existe em quem tem problema de visão.\"",
  materiais="Régua de 30 cm (ou trena), cartão com texto pequeno impresso, cartão com uma cruz e um ponto a 8 cm de distância.",
  seguranca="Atividade segura. Quem usa óculos faz com os óculos. Participação voluntária; registre os dados **sem nomes**.",
  procedimento="1. **Ponto próximo:** feche um olho e aproxime o texto até começar a borrar. O colega mede a distância até o olho. Repita 2 vezes.\n2. **Ponto cego:** feche o olho esquerdo, olhe fixo para a cruz com o direito e aproxime o cartão devagar. Meça a distância em que o ponto desaparece.\n3. Junte os dados da turma no quadro.",
  tabela=(["Dupla (número)", "Ponto próximo 1 (cm)", "Ponto próximo 2 (cm)", "Ponto cego some a (cm)", "Usa óculos? (s/n)"], 8),
  analise="1. Qual a média e a variação do ponto próximo da turma?\n2. Todos encontraram o ponto cego? Por que não o percebemos no dia a dia?\n3. Como seria o ponto próximo de um adulto de 50 anos? Por quê?\n4. Que tipo de lente ajudaria quem tem ponto próximo muito longe?",
  esperado="Em jovens, o ponto próximo costuma ficar entre 8 e 15 cm, com variação entre pessoas. Todos têm ponto cego (onde o nervo óptico sai da retina, sem células de luz); o cérebro \"preenche\" a falha e usamos os dois olhos. Com a idade o ponto próximo se afasta (presbiopia), corrigido com lente convergente.",
  retomada="- **Acomodação** e ponto próximo.\n- **Retina** e ponto cego.\n- **Presbiopia** e hipermetropia: lente convergente.",
  sem_laboratorio="A atividade não precisa de laboratório. Complemente com a simulação do olho: escolha miopia ou hipermetropia, ponha a lente certa e ajuste o grau até a imagem cair na retina.",
 ),
 PLANO_B="Desenhe o olho com a imagem antes e depois da retina e as lentes de correção (Quadros 1 e 2). Faça o teste do ponto cego com a turma usando um desenho no quadro.",
 SAIDA="\"Um míope enxerga mal de perto ou de longe? Que lente ele usa?\" (De longe; divergente, grau negativo.)",
)

# ======================================================================= Termologia (aulas de 2 a 4 períodos: 1 quadro por período)
D_TERM = d('0 0 330 110', ''.join(p(f'M{60+110*k} 10v70', 1.5) + p(f'M{52+110*k} 10h16v70a8 8 0 1 1 -16 0z', 1.5) for k in range(3))
    + ''.join(l(40, y, 290, y, 1, '4 3') for y in (25, 75)) + t(60, 104, 'Celsius', 'middle', 10) + t(170, 104, 'Fahrenheit', 'middle', 10) + t(280, 104, 'Kelvin', 'middle', 10)
    + t(80, 28, '100', 'start', 10) + t(80, 78, '0', 'start', 10) + t(190, 28, '212', 'start', 10) + t(190, 78, '32', 'start', 10) + t(300, 28, '373', 'start', 10) + t(300, 78, '273', 'start', 10), 330)

GUIAS['temperatura-escalas'] = dict(
 OBJETIVO="Diferenciar temperatura, calor e energia interna, aplicar a lei zero e converter temperaturas e variações entre Celsius, Fahrenheit e kelvin.",
 PRE_REQUISITOS="Energia cinética (1ª série); proporção.",
 QUADROS=[
  ("Quadro 1 · Temperatura e equilíbrio (período 1)", r"""
## Temperatura, calor e equilíbrio

**Temperatura** ($T$): grandeza que indica o estado térmico de um corpo ("quente" ou "frio"). Num gás, está ligada à **energia cinética média** das partículas (agitação).

**Calor** ($Q$): energia **em trânsito** de um corpo para outro **por causa da diferença de temperatura**, sempre do mais quente para o mais frio (espontaneamente). Calor não é algo que o corpo "tem".

**Energia interna** ($U$): toda a energia das partículas do corpo. Depende da temperatura **e** da quantidade de matéria.

- Uma banheira morna tem mais energia interna que uma xícara de café quente, mesmo com temperatura menor.

**Equilíbrio térmico:** corpos em contato trocam calor até ficarem com a **mesma temperatura**.

**Lei zero da termodinâmica:** se A está em equilíbrio com B, e B com C, então A está em equilíbrio com C. (É o que permite usar termômetros.)

**Tato engana:** metal e madeira na mesma temperatura parecem diferentes porque o metal tira calor da mão mais rápido.
"""),
  ("Quadro 2 · Escalas termométricas (período 2)", r"""
## Escalas e conversões
""" + D_TERM + r"""
$$\frac{t_C}{5} = \frac{t_F - 32}{9} \qquad T = t_C + 273{,}15$$

- $t_C$ em °C; $t_F$ em °F; $T$ em kelvin (K, sem "grau").
- Água pura ao nível do mar: funde a 0 °C = 32 °F = 273,15 K; ferve a 100 °C = 212 °F = 373,15 K.
- **Zero absoluto:** 0 K = −273,15 °C, menor temperatura possível (agitação mínima).

**Variações de temperatura:**

$$\Delta T\ (\text{K}) = \Delta t_C\ (°\text{C}) \qquad \Delta t_F = 1{,}8\,\Delta t_C$$

**Exemplo.** 25 °C → $t_F = 1{,}8 \cdot 25 + 32 = 77$ °F; $T = 298{,}15$ K. De 25 °C a 40 °C: $\Delta T = 15$ K.

**Atenção:** **não** some 273 a uma **variação** · 20 °C não é "o dobro do calor" de 10 °C (só em kelvin as razões têm sentido físico).
""")],
 DUVIDAS=[
  ("Calor e temperatura são a mesma coisa?", "Não. Temperatura é o estado do corpo; calor é energia passando de um corpo para outro por diferença de temperatura."),
  ("Se o metal da carteira parece mais frio que a madeira, ele está mais frio?", "Não, se estão no mesmo ambiente há tempo, estão à mesma temperatura. O metal conduz melhor e tira calor da sua mão mais depressa."),
  ("Por que kelvin não tem \"grau\"?", "Porque é a escala absoluta do Sistema Internacional, que começa no zero absoluto. Escreve-se só K (300 K)."),
  ("Dá para chegar abaixo do zero absoluto?", "Não. Zero kelvin é o limite: não há como tirar mais energia de agitação. Laboratórios chegam muito perto, mas nunca exatamente."),
  ("Por que um intervalo de 10 °C é também 10 K?", "As duas escalas têm o mesmo tamanho de grau; só a origem é diferente. Ao subtrair, o 273,15 se cancela."),
 ],
 EXEMPLOS_EXTRA=[
  ("A temperatura normal do corpo é cerca de 37 °C. Quanto é em °F e em K?",
   "$t_F = 1{,}8 \\cdot 37 + 32 = 98{,}6$ °F; $T = 37 + 273{,}15 = 310{,}15$ K."),
  ("Num dia, a temperatura em Vitória vai de 15 °C para 30 °C. Qual a variação em K e em °F?",
   "$\\Delta T = 15$ K; $\\Delta t_F = 1{,}8 \\cdot 15 = 27$ °F."),
 ],
 EXPERIMENTO=dict(
  titulo="Termômetro de garrafa",
  tempo="1 período em grupos de 4",
  pergunta="Dá para construir um termômetro que funcione? Como calibrar sua escala?",
  hipoteses="- \"O nível sobe sempre a mesma quantidade por grau.\"\n- \"Qualquer garrafa serve igual.\"\n- \"Não dá para medir sem termômetro de verdade.\"",
  materiais="Garrafa pequena de vidro ou PET, canudo transparente, massinha de modelar, água com corante, régua, 3 bacias (água gelada, ambiente e morna, até cerca de 45 °C), um termômetro de referência (culinário ou de laboratório).",
  seguranca="Água no máximo morna (cerca de 45 °C). Nada de fogo.",
  procedimento="1. Encha a garrafa com água colorida, ponha o canudo (cerca de 5 cm dentro) e vede com massinha. O nível deve subir um pouco no canudo.\n2. Coloque a garrafa na bacia gelada, espere 3 min, marque a altura no canudo e anote a temperatura do termômetro de referência.\n3. Repita na bacia ambiente e na morna.\n4. Use o seu termômetro para medir uma água de temperatura \"desconhecida\" e confira com o de referência.",
  tabela=(["Banho", "T de referência (°C)", "Altura no canudo (cm)"], 4),
  analise="1. Faça o gráfico altura × temperatura. É aproximadamente uma reta?\n2. Quantos centímetros o nível sobe por °C?\n3. Qual temperatura seu termômetro indicou para a água desconhecida? Qual o erro?\n4. Que propriedade da matéria o termômetro usa? Por que é preciso esperar alguns minutos (equilíbrio térmico)?",
  esperado="O nível sobe com a temperatura, de modo aproximadamente linear (dilatação da água e do ar preso). Com dois pontos de calibração se monta a escala; o erro na água desconhecida costuma ser de 1 a 3 °C. É preciso esperar o equilíbrio térmico (lei zero).",
  retomada="- **Termômetro:** propriedade que muda com a temperatura.\n- **Calibração** com pontos de referência (como Celsius fez com gelo e água fervente).\n- **Equilíbrio térmico** e lei zero.",
  sem_laboratorio="Use a simulação de termômetros da aula: converta 5 temperaturas entre as três escalas e confira no gráfico; discuta por que dois termômetros diferentes concordam (lei zero).",
 ),
 PLANO_B="Desenhe os três termômetros lado a lado (Quadro 2). Faça o teste do metal e da madeira com a mão (mesa e chave) e discuta sem termômetro.",
 SAIDA="\"Um aumento de 20 °C corresponde a quantos kelvin? E a quantos °F?\" (20 K; 36 °F.)",
)

D_DIL = d('0 0 330 80', p('M20 15h220v18H20z') + t(130, 10, 'L₀ (fria)', 'middle', 10) + p('M20 45h250v18H20z', 2, '#ddd') + t(145, 76, 'L = L₀ + ΔL (quente)', 'middle', 10) + l(240, 40, 240, 68, 1, '3 3') + t(255, 40, 'ΔL', 'middle', 10), 330)

GUIAS['dilatacao-termica'] = dict(
 OBJETIVO="Calcular dilatação linear, superficial e volumétrica, explicar juntas de dilatação e o comportamento anômalo da água.",
 PRE_REQUISITOS="Temperatura e escalas.",
 QUADROS=[
  ("Quadro 1 · Dilatação linear (período 1)", r"""
## Dilatação térmica

Ao esquentar, as partículas **vibram mais** e ficam, em média, **mais afastadas**: o corpo aumenta de tamanho. (Os átomos não crescem.)
""" + D_DIL + r"""
$$\Delta L = L_0\,\alpha\,\Delta T \qquad L = L_0 + \Delta L$$

- $\Delta L$: aumento de comprimento (m); $L_0$: comprimento inicial (m); $\Delta T$: variação de temperatura (K ou °C)
- $\alpha$: **coeficiente de dilatação linear** (K⁻¹), depende do material. Aço ≈ $12 \times 10^{-6}$; alumínio ≈ $23 \times 10^{-6}$; vidro comum ≈ $9 \times 10^{-6}$ K⁻¹.
- Dobrar $L_0$, $\alpha$ ou $\Delta T$ dobra $\Delta L$. Esfriando, $\Delta L$ é negativo (contração).

**Exemplo.** Barra de aço de 2,0 m aquecida 50 K: $\Delta L = 2{,}0 \cdot 12 \times 10^{-6} \cdot 50 = 1{,}2 \times 10^{-3}$ m = 1,2 mm.

**Dilatação impedida:** se a peça não pode crescer, surgem forças enormes (trilho entortado, piso que estufa). Por isso existem **juntas de dilatação** em pontes, trilhos, calçadas e prédios.
"""),
  ("Quadro 2 · Área, volume e a água (período 2)", r"""
## Superfícies e volumes

$$\Delta A = A_0\,\beta\,\Delta T \quad (\beta \approx 2\alpha) \qquad \Delta V = V_0\,\gamma\,\Delta T \quad (\gamma \approx 3\alpha)$$

- Uma chapa cresce em duas direções; um bloco, em três.
- **Furo numa chapa** aumenta junto, como se fosse feito do mesmo material (por isso a tampa metálica emperrada solta com água quente).

**Líquidos:** dilatam mais que sólidos e precisam de recipiente. **Dilatação aparente** (o que transborda) = dilatação do líquido − dilatação do frasco.

**A água é diferente:** entre 0 °C e 4 °C, ao **aquecer** ela **contrai**. Sua densidade é máxima perto de **4 °C**.

- Consequência: em lagos muito frios, a água a 4 °C fica no fundo e o gelo (menos denso) flutua por cima, isolando: a vida no fundo sobrevive.
- Garrafa cheia de água no congelador estoura (o gelo ocupa mais volume).

**Exemplo.** Placa de 1,0 m² com $\alpha = 10 \times 10^{-6}$ K⁻¹ aquecida 50 K: $\Delta A = 1{,}0 \cdot 20 \times 10^{-6} \cdot 50 = 1{,}0 \times 10^{-3}$ m².

**Atenção:** use $\beta \approx 2\alpha$ e $\gamma \approx 3\alpha$, nunca $\alpha$ direto para área ou volume.
""")],
 DUVIDAS=[
  ("Por que os fios de luz ficam mais \"barrigudos\" no verão?", "O metal dilata com o calor, o fio fica mais comprido e cede mais entre os postes."),
  ("O furo de uma arruela diminui quando ela esquenta?", "Não, aumenta: a chapa toda se expande, inclusive em volta do furo, como uma foto ampliada."),
  ("Por que copo grosso de vidro racha com água fervente?", "A parte de dentro esquenta e dilata antes da de fora; a diferença cria tensões que trincam o vidro. Vidros de laboratório e de forno dilatam muito menos."),
  ("Por que o gelo flutua?", "Ao congelar, a água forma uma estrutura com mais espaço vazio: o gelo é menos denso que a água líquida."),
  ("O termômetro de mercúrio funciona por dilatação?", "Sim: o líquido dilata mais que o vidro e sobe no tubo fino, que amplifica a variação."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um trilho de aço de 12 m ($\\alpha = 12 \\times 10^{-6}$ K⁻¹) passa de 10 °C para 50 °C. Quanto aumenta? Que folga deixar?",
   "$\\Delta L = 12 \\cdot 12 \\times 10^{-6} \\cdot 40 \\approx 5{,}8 \\times 10^{-3}$ m, cerca de 6 mm: a junta deve ter pelo menos isso."),
  ("Uma chapa de alumínio ($\\alpha = 23 \\times 10^{-6}$ K⁻¹) tem um furo de 10,000 cm de diâmetro. Qual o diâmetro após aquecer 100 K?",
   "O diâmetro se comporta como um comprimento: $\\Delta d = 10{,}000 \\cdot 23 \\times 10^{-6} \\cdot 100 = 0{,}023$ cm. Novo diâmetro: 10,023 cm (o furo aumenta)."),
 ],
 EXPERIMENTO=dict(
  titulo="Vendo um fio crescer",
  tempo="1 período em grupos de 4",
  pergunta="É possível ver a dilatação de um fio de metal? Metais diferentes dilatam igual?",
  hipoteses="- \"Um fio aquecido com secador não muda de tamanho visível.\"\n- \"Todos os metais dilatam igual.\"\n- \"O fio volta ao tamanho ao esfriar.\"",
  materiais="Fio de cobre e fio de alumínio (cerca de 1 m cada, desencapados), 2 cadeiras ou suportes, um peso pequeno (garrafinha de água), uma agulha de costura, um canudo cortado como ponteiro, transferidor, secador de cabelo, régua.",
  seguranca="Use só **secador de cabelo** (nada de chama). O fio fica quente: não toque logo após aquecer.",
  procedimento="1. Prenda uma ponta do fio numa cadeira. A outra passa por cima da agulha (apoiada sobre uma superfície lisa) e segura o peso, mantendo o fio esticado. Uma volta do fio enrola na agulha.\n2. Cole o canudo na agulha como ponteiro e coloque o transferidor atrás.\n3. Aqueça o fio com o secador por 1 min e anote o giro do ponteiro.\n4. Desligue e veja o ponteiro voltar. Repita com o outro metal.\n5. Calcule $\\Delta L = r\\,\\theta$ ($r$: raio da agulha; $\\theta$ em radianos).",
  tabela=(["Metal", "Giro do ponteiro (°)", "ΔL estimado (mm)", "Voltou ao início?"], 4),
  analise="1. Qual metal girou mais o ponteiro? Compare com os coeficientes (cobre ≈ 17 × 10⁻⁶; alumínio ≈ 23 × 10⁻⁶ K⁻¹).\n2. Estime $\\Delta T$ do fio com $\\Delta L = L_0\\alpha\\Delta T$. É razoável para um secador?\n3. Por que usar a agulha e o ponteiro?\n4. Cite uma estrutura que precisa de junta de dilatação.",
  esperado="O ponteiro gira visivelmente, mais no alumínio (maior α). O ΔL é de décimos de milímetro, que a agulha transforma em giro visível. Ao esfriar, o ponteiro volta. Estimativas de ΔT ficam entre 20 e 60 K, compatíveis com um secador.",
  retomada="- $\\Delta L = L_0\\alpha\\Delta T$ e dependência do **material**.\n- **Amplificação** de medidas pequenas.\n- **Juntas de dilatação**.",
  sem_laboratorio="Use a simulação de dilatação da aula: varie L₀, α e ΔT, uma de cada vez, e registre ΔL; confira que dobrar qualquer um dobra ΔL.",
 ),
 PLANO_B="Desenhe a barra fria e quente (Quadro 1) e uma junta de dilatação de ponte. Mostre o truque da tampa de vidro emperrada (água quente na tampa).",
 SAIDA="\"Por que pontes e calçadas têm fendas entre as partes?\" (Juntas de dilatação: dão espaço para o material crescer com o calor.)",
)

D_CAL = d('0 0 330 90', eixos(30, 10, 120, 60, 'Q', 'T') + l(30, 70, 140, 20, 2.5) + t(100, 30, 'reta', 'start', 10)
    + p('M200 15h100v60H200z', 2) + p('M210 25h80v40h-80z', 1.5, 'none', '4 3') + t(250, 48, 'água', 'middle', 10) + t(250, 88, 'calorímetro isolado', 'middle', 10), 330)

GUIAS['calor-sensivel'] = dict(
 OBJETIVO="Calcular calor sensível ($Q = mc\\Delta T$), interpretar calor específico e capacidade térmica e resolver trocas de calor em calorímetros.",
 PRE_REQUISITOS="Temperatura, calor e equilíbrio térmico.",
 QUADROS=[
  ("Quadro 1 · Calor sensível (período 1)", r"""
## Calor sensível

**Calor sensível:** calor que **muda a temperatura** do corpo (sem mudar de fase).

$$Q = m\,c\,\Delta T$$

- $Q$: calor (J); $m$: massa (kg); $\Delta T$: variação de temperatura (K ou °C)
- $c$: **calor específico** (J/(kg·K)): energia para aquecer 1 kg em 1 K. Água: 4 200 (alto!); areia: cerca de 800; ferro: cerca de 450.
- $Q > 0$: o corpo **recebe** calor (esquenta). $Q < 0$: **cede** (esfria).

**Capacidade térmica:** $C = m\,c$ (J/K), energia para aquecer o **corpo inteiro** em 1 K.

**Por que a areia da praia queima e a água do mar não?** Com a mesma energia do Sol, a areia (c menor) esquenta mais.

**Unidade antiga:** caloria (cal), $1\ \text{cal} = 4{,}184$ J. Rótulos de alimentos usam "Calorias" = kcal.
""" + D_CAL + r"""
**Exemplo.** 0,50 kg de água recebe 84 kJ: $\Delta T = \dfrac{84\,000}{0{,}50 \cdot 4\,200} = 40$ K. De 20 °C vai a 60 °C.
"""),
  ("Quadro 2 · Calorimetria (período 2)", r"""
## Trocas de calor

Num recipiente **isolado** (calorímetro), o calor que um corpo cede é o que o outro recebe:

$$\sum Q = 0 \qquad \text{cada corpo: } Q_i = m_i\,c_i\,(T_f - T_i)$$

- Quem esfria tem $Q$ negativo; quem esquenta, positivo. Escreva $T_f - T_i$ para todos e a soma dá zero.
- Se o recipiente participa: $Q_{cal} = C_{cal}\,(T_f - T_{cal})$.

**Exemplo.** 0,20 kg de água a 80 °C + 0,30 kg de água a 20 °C (sem perdas):

$$0{,}20\,c\,(T_f - 80) + 0{,}30\,c\,(T_f - 20) = 0$$

$$0{,}50\,T_f = 16 + 6 \Rightarrow T_f = 44\ °\text{C}$$

- O resultado fica **entre** as duas temperaturas e **mais perto** da de maior massa (ou maior capacidade térmica).

**Potência:** se uma fonte fornece potência constante $P$: $Q = P\,\Delta t$.

**Atenção:** a temperatura final não é a média simples (só se as capacidades térmicas forem iguais) · calor não é algo que o corpo "contém".
""")],
 DUVIDAS=[
  ("Por que a água demora tanto para ferver?", "O calor específico da água é alto: é preciso muita energia para cada grau. Por isso ela também segura a temperatura (o mar regula o clima do litoral)."),
  ("Calor específico e capacidade térmica são a mesma coisa?", "Não. O calor específico é do material (por kg). A capacidade térmica é do corpo todo ($C = mc$): uma panela grande tem capacidade maior que uma pequena do mesmo material."),
  ("Por que a temperatura final não é a média?", "Só seria a média com quantidades e materiais iguais. Quem tem mais massa (ou c maior) \"puxa\" a temperatura final para perto da sua."),
  ("Frio passa de um corpo para outro?", "Não existe \"frio\" passando. O calor sai do corpo quente para o frio; o frio é a falta de energia térmica relativa."),
  ("Por que no deserto faz muito calor de dia e frio à noite?", "Areia e ar seco têm pouca capacidade de segurar energia e quase não há água para regular: esquentam e esfriam rápido."),
 ],
 EXEMPLOS_EXTRA=[
  ("Quanta energia é preciso para aquecer 2,0 L de água (2,0 kg) de 20 °C a 100 °C? Com uma fonte de 1 500 W, sem perdas, quanto tempo leva?",
   "$Q = 2{,}0 \\cdot 4\\,200 \\cdot 80 = 672\\,000$ J; $\\Delta t = Q/P = 672\\,000/1\\,500 = 448$ s, cerca de 7,5 min (na prática mais, por perdas)."),
  ("Misturam-se 1,0 kg de água a 20 °C e 0,50 kg de água a 50 °C. Qual a temperatura final (sem perdas)?",
   "$1{,}0\\,(T_f - 20) + 0{,}50\\,(T_f - 50) = 0 \\Rightarrow 1{,}5\\,T_f = 45 \\Rightarrow T_f = 30$ °C."),
 ],
 EXPERIMENTO=dict(
  titulo="Previsão e medida numa mistura",
  tempo="1 período em grupos de 4",
  pergunta="A equação $\\sum Q = 0$ prevê a temperatura de uma mistura de água quente e fria? De onde vem a diferença?",
  hipoteses="- \"A temperatura final é sempre a média.\"\n- \"O copo não interfere.\"\n- \"A previsão acerta exatamente.\"",
  materiais="2 copos de isopor (um dentro do outro, com tampa de papelão), termômetro culinário, copo medidor (ou balança de cozinha), água gelada e água quente da torneira ou garrafa térmica (até cerca de 60 °C).",
  seguranca="Água quente **até 60 °C**, manuseada pelo professor ou com cuidado. Copos firmes na mesa.",
  procedimento="1. Meça 100 mL (100 g) de água fria e anote a temperatura.\n2. Meça 100 mL de água quente e anote a temperatura.\n3. Preveja a temperatura final com $\\sum Q = 0$.\n4. Misture no copo de isopor, tampe, mexa e anote a temperatura após 1 min.\n5. Repita com 50 mL quente + 150 mL fria.",
  tabela=(["Mistura", "m fria (g)", "T fria (°C)", "m quente (g)", "T quente (°C)", "T prevista (°C)", "T medida (°C)"], 4),
  analise="1. A temperatura medida ficou acima ou abaixo da prevista? Por quê?\n2. Na mistura 50 + 150 mL, o resultado ficou mais perto de qual temperatura? Explique.\n3. Para onde foi a energia \"perdida\"?\n4. Como melhorar o calorímetro?",
  esperado="A medida fica 1 a 3 °C abaixo da previsão: parte do calor vai para o copo, o termômetro e o ar. Com mais água fria, o resultado fica mais perto da temperatura fria (maior capacidade térmica). Tampa e copo duplo diminuem as perdas.",
  retomada="- $\\sum Q = 0$ em sistema isolado.\n- **Capacidade térmica** decide quem \"puxa\" a temperatura final.\n- **Calorímetro** e perdas reais.",
  sem_laboratorio="Use a simulação de calorimetria da aula: misture massas e temperaturas diferentes, preveja $T_f$ antes de rodar e anote o erro de cada previsão.",
 ),
 PLANO_B="Desenhe o gráfico T × Q e o calorímetro (Quadro 1) e resolva a mistura do Quadro 2 passo a passo. Discuta areia × mar com exemplo das praias do ES.",
 SAIDA="\"Por que a areia da praia esquenta mais que a água do mar, recebendo a mesma luz do Sol?\" (A água tem calor específico muito maior.)",
)

D_FASES2 = d('0 0 330 100', eixos(30, 10, 280, 70, 'Q', 'T (°C)') + p('M30 75L70 55H150L180 30H260L290 12', 2.5) + t(110, 50, 'fusão (0 °C)', 'middle', 10) + t(220, 25, 'ebulição (100 °C)', 'middle', 10)
    + t(45, 90, 'gelo', 'middle', 9) + t(165, 90, 'água', 'middle', 9) + t(290, 90, 'vapor', 'middle', 9), 330)

GUIAS['calor-latente-fases'] = dict(
 OBJETIVO="Interpretar mudanças de fase e patamares de temperatura, calcular calor latente ($Q = mL$) e resolver processos com várias etapas.",
 PRE_REQUISITOS="Calor sensível e calorimetria.",
 QUADROS=[
  ("Quadro 1 · Mudanças de fase (período 1)", r"""
## Mudanças de fase

- Sólido → líquido: **fusão**; líquido → sólido: **solidificação**.
- Líquido → gás: **vaporização** (evaporação ou ebulição); gás → líquido: **condensação**.
- Sólido → gás: **sublimação** (gelo seco, naftalina); gás → sólido: deposição.

**Durante a mudança de fase** de uma substância pura, a pressão fixa, a **temperatura fica constante**, mesmo recebendo calor. A energia vai para **separar as partículas**, não para agitar mais.

**Calor latente:**

$$|Q| = m\,L$$

- $L$: calor latente (J/kg), energia para mudar a fase de 1 kg. Água: fusão $L_f \approx 334$ kJ/kg; vaporização $L_v \approx 2\,256$ kJ/kg.
- Fusão e vaporização **recebem** energia; solidificação e condensação **cedem** a mesma quantidade.

**Exemplo.** Derreter 0,20 kg de gelo a 0 °C: $Q = 0{,}20 \cdot 334 = 66{,}8$ kJ.
"""),
  ("Quadro 2 · Curva de aquecimento (período 2)", r"""
## Várias etapas
""" + D_FASES2 + r"""
- Trechos **inclinados**: uma fase só, $Q = m\,c\,\Delta T$.
- **Patamares**: mudança de fase, $Q = m\,L$. O comprimento do patamar é proporcional a $mL$.
- Com potência constante, $Q = P\,\Delta t$: o gráfico $T \times t$ tem a mesma forma.

**Exemplo.** 0,20 kg de gelo a −10 °C até água a 20 °C ($c_{gelo} = 2\,100$; $c_{água} = 4\,200$ J/(kg·K)):

1. Aquecer o gelo: $Q_1 = 0{,}20 \cdot 2\,100 \cdot 10 = 4\,200$ J
2. Derreter: $Q_2 = 0{,}20 \cdot 334\,000 = 66\,800$ J
3. Aquecer a água: $Q_3 = 0{,}20 \cdot 4\,200 \cdot 20 = 16\,800$ J
4. Total: $87\,800$ J ≈ 88 kJ (a fusão é a maior parte!)

**Pressão importa:** em Vitória a água ferve perto de 100 °C; em lugares altos, abaixo disso. Na panela de pressão, acima (cozinha mais rápido).

**Evaporação** acontece em qualquer temperatura, na superfície, e **esfria** quem fica (suor, moringa de barro).

**Atenção:** no patamar há calor entrando, só não há aumento de temperatura · em misturas com gelo, confira se há energia para derreter todo o gelo.
""")],
 DUVIDAS=[
  ("Se continuo esquentando a água fervendo, por que ela não passa de 100 °C?", "A energia extra vai para transformar água em vapor, não para aumentar a temperatura. Aumentar o fogo só faz ferver mais rápido."),
  ("Por que o suor refresca?", "Para evaporar, a água precisa de energia, e tira essa energia da pele. Em dias úmidos, o suor evapora menos e o alívio é menor."),
  ("Queimadura de vapor é pior que de água fervente?", "Sim. Ao condensar na pele, o vapor libera o calor latente de vaporização, além do calor sensível."),
  ("Evaporação e ebulição são a mesma coisa?", "São vaporizações. A evaporação acontece na superfície, em qualquer temperatura; a ebulição forma bolhas no líquido todo, numa temperatura que depende da pressão."),
  ("Por que colocamos sal no gelo para gelar bebidas mais rápido?", "O sal faz o gelo derreter abaixo de 0 °C; para derreter, ele tira calor das latas e do ambiente, e a mistura fica abaixo de zero."),
 ],
 EXEMPLOS_EXTRA=[
  ("Quanta energia é preciso para vaporizar 0,10 kg de água já a 100 °C ($L_v = 2\\,256$ kJ/kg)?",
   "$Q = 0{,}10 \\cdot 2\\,256 = 225{,}6$ kJ (mais de 3 vezes o necessário para derreter 0,20 kg de gelo)."),
  ("Quanto gelo a 0 °C derrete se 0,30 kg de água a 40 °C esfriar até 0 °C?",
   "Calor cedido: $0{,}30 \\cdot 4\\,200 \\cdot 40 = 50\\,400$ J. Gelo derretido: $m = 50\\,400/334\\,000 \\approx 0{,}15$ kg."),
 ],
 EXPERIMENTO=dict(
  titulo="O patamar do gelo",
  tempo="1 período em grupos de 4",
  pergunta="O que acontece com a temperatura do gelo picado enquanto ele derrete? E depois que todo o gelo derrete?",
  hipoteses="- \"A temperatura sobe o tempo todo.\"\n- \"Fica parada enquanto há gelo.\"\n- \"O gelo derrete a temperaturas diferentes conforme o tamanho.\"",
  materiais="Gelo picado (de preferência retirado do congelador na hora), copo, termômetro culinário (que meça abaixo de 0 °C), cronômetro, uma bacia com água morna (banho-maria) ou o próprio ambiente.",
  seguranca="Atividade segura. Água morna, não quente.",
  procedimento="1. Encha o copo com gelo picado e mergulhe o termômetro no meio.\n2. Anote a temperatura a cada minuto. Coloque o copo no banho-maria morno (ou deixe no ambiente).\n3. Mexa devagar. Anote quando ainda há gelo e quando todo derreteu.\n4. Continue anotando por 5 min depois de derreter tudo.",
  tabela=(["Tempo (min)", "T (°C)", "Ainda há gelo? (s/n)"], 15),
  analise="1. Faça o gráfico T × t. Identifique os trechos inclinados e o patamar.\n2. A que temperatura ficou o patamar? Por quê?\n3. O gelo começou abaixo de 0 °C? O que isso mostra?\n4. Se o banho fornece energia num ritmo constante, por que a temperatura não sobe no patamar?",
  esperado="Se o gelo sair do congelador, começa abaixo de 0 °C e sobe até 0 °C; fica num patamar perto de 0 °C enquanto há gelo e água juntos; depois de derreter todo, volta a subir. No patamar, a energia recebida vai para a fusão (calor latente).",
  retomada="- **Patamar** de mudança de fase.\n- $Q = mL$ e $Q = mc\\Delta T$ em etapas.\n- Leitura de **gráfico** T × t.",
  sem_laboratorio="Use a simulação de mudança de fase: aqueça o gelo com potência constante, registre o tempo de cada trecho e calcule a razão entre o tempo da fusão e o do aquecimento da água de 0 a 100 °C.",
 ),
 PLANO_B="Desenhe a curva de aquecimento (Quadro 2) e resolva o exemplo em etapas. Discuta o suor, a moringa e a panela de pressão.",
 SAIDA="\"Por que a temperatura da água fervendo não passa de 100 °C, mesmo com o fogo alto?\" (A energia vai para a vaporização: calor latente.)",
)

D_PROP = d('0 0 330 100', p('M20 30h80v50H20z', 1.5) + s(30, 55, 95, 55, 1.5) + t(60, 95, 'condução', 'middle', 10) + t(60, 22, 'contato', 'middle', 9)
    + p('M130 80h80', 1.5) + p('M150 75q-10-20 0-40q10-20 0-30', 1.5) + p('M190 75q10-20 0-40q-10-20 0-30', 1.5) + s(170, 70, 170, 25, 1.5) + t(170, 95, 'convecção', 'middle', 10) + t(170, 18, 'fluido se move', 'middle', 9)
    + c(250, 50, 12) + ''.join(s(266, 50 + 10 * k, 310, 50 + 18 * k, 1.5) for k in (-1, 0, 1)) + t(285, 95, 'radiação', 'middle', 10) + t(285, 18, 'até no vácuo', 'middle', 9), 330)

GUIAS['propagacao-calor'] = dict(
 OBJETIVO="Explicar condução, convecção e radiação, calcular o fluxo de calor por condução e analisar isolantes térmicos e a garrafa térmica.",
 PRE_REQUISITOS="Temperatura e calor.",
 QUADROS=[
  ("Quadro 1 · Três processos (período 1)", r"""
## Propagação do calor
""" + D_PROP + r"""
**Condução:** a energia passa de partícula em partícula, **por contato**, sem o material se deslocar. Boa em metais; ruim em ar, isopor, lã (isolantes).

$$P = \frac{Q}{\Delta t} = \frac{k\,A\,\Delta T}{L}$$

- $P$: fluxo de calor (W); $k$: condutividade térmica (W/(m·K)); $A$: área (m²); $\Delta T$: diferença de temperatura entre as faces (K); $L$: espessura (m)
- Parede **mais grossa** ou material de $k$ **menor** → menos calor por segundo.

**Exemplo.** Isolante com $k = 0{,}04$, $A = 2{,}0$ m², $\Delta T = 20$ K, $L = 0{,}08$ m: $P = \dfrac{0{,}04 \cdot 2{,}0 \cdot 20}{0{,}08} = 20$ W.
"""),
  ("Quadro 2 · Convecção, radiação e isolamento (período 2)", r"""
## Mais dois processos

**Convecção:** o próprio **fluido** (líquido ou gás) se move: a parte quente, menos densa, **sobe**; a fria **desce**, formando correntes.

- Ex.: água fervendo na panela, brisa do mar, ar-condicionado no alto da parede, congelador em cima na geladeira.

**Radiação:** energia por **ondas eletromagnéticas** (infravermelho). **Não precisa de meio**: é assim que o calor do Sol chega pelo espaço.

- Todo corpo emite radiação; quanto mais quente, mais emite.
- Superfícies **escuras** absorvem e emitem mais; **claras e espelhadas** refletem.

**Garrafa térmica** fecha os três caminhos:

- **Tampa:** impede convecção e evaporação.
- **Vácuo** entre as paredes: impede condução e convecção.
- Paredes **espelhadas:** reduzem a radiação.

**Atenção:** agasalho não "dá" calor: diminui a perda · condução precisa de contato; radiação não.
""")],
 DUVIDAS=[
  ("O cobertor esquenta?", "Não produz calor. Ele é isolante: segura o ar parado e diminui a perda do calor do seu corpo."),
  ("Por que o ar-condicionado fica no alto e o aquecedor embaixo?", "Ar frio é mais denso e desce; ar quente sobe. Assim a convecção espalha o ar pelo ambiente."),
  ("Por que casas no litoral do ES costumam ter cores claras?", "Superfícies claras refletem mais radiação do Sol e esquentam menos."),
  ("Como o calor do Sol chega se no espaço não há ar?", "Por radiação: ondas eletromagnéticas atravessam o vácuo."),
  ("Por que o piso frio parece mais frio que o tapete na mesma temperatura?", "A cerâmica conduz melhor e tira calor do pé mais rápido; o tapete, com ar preso, é isolante."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma janela de vidro ($k = 0{,}8$ W/(m·K)) tem 1,5 m² e 4 mm de espessura. Dentro faz 10 K a mais que fora. Qual o fluxo de calor?",
   "$P = 0{,}8 \\cdot 1{,}5 \\cdot 10/0{,}004 = 3\\,000$ W. Muito! Por isso vidro duplo (com ar no meio) isola bem melhor."),
  ("Uma parede de tijolo ($k \\approx 0{,}7$) com 10 m², 15 cm de espessura e 10 K de diferença: qual o fluxo?",
   "$P = 0{,}7 \\cdot 10 \\cdot 10/0{,}15 \\approx 470$ W."),
 ],
 EXPERIMENTO=dict(
  titulo="Qual material isola melhor?",
  tempo="1 período em grupos de 4 (ou 2 grupos de dados combinados)",
  pergunta="Que material mantém a água quente por mais tempo?",
  hipoteses="- \"Papel-alumínio isola melhor porque é brilhante.\"\n- \"Jornal não isola nada.\"\n- \"Lã é a melhor porque é quente.\"",
  materiais="5 latas ou copos iguais, materiais para envolver: jornal (várias folhas), papel-alumínio, lã ou tecido grosso, isopor, nada (controle); água quente da garrafa térmica (cerca de 60 °C), termômetro culinário, cronômetro, elástico.",
  seguranca="Água quente até cerca de 60 °C, servida pelo professor. Não segure a lata sem proteção.",
  procedimento="1. Envolva cada lata com um material, mesma espessura aproximada; deixe uma sem nada.\n2. Coloque o mesmo volume de água quente em cada uma e tampe com papelão.\n3. Meça a temperatura a cada 3 min por 21 min.\n4. Calcule a queda total de temperatura de cada uma.",
  tabela=(["Material", "T inicial (°C)", "T após 9 min", "T após 21 min", "Queda total (°C)"], 5),
  analise="1. Ordene os materiais do melhor ao pior isolante.\n2. Por que a lata sem nada é importante (controle)?\n3. O que lã, jornal e isopor têm em comum? (Ar preso.)\n4. Por que o papel-alumínio ajuda pouco sozinho, mas é usado na garrafa térmica?",
  esperado="Isopor, lã e várias folhas de jornal costumam reduzir bem a queda de temperatura (prendem ar, que conduz pouco). Papel-alumínio sozinho ajuda pouco (é condutor; só reduz a radiação). A lata sem nada esfria mais rápido.",
  retomada="- **Condução** e materiais isolantes ($k$ baixo).\n- **Radiação** e superfícies espelhadas.\n- **Controle experimental** e variável única.",
  sem_laboratorio="Use a simulação de condução da aula: varie k, A, ΔT e L, uma de cada vez, e registre P; confira que dobrar L divide P pela metade.",
 ),
 PLANO_B="Desenhe os três processos (Quadro 1) e a garrafa térmica (Quadro 2). Peça para a turma classificar 10 situações do dia a dia como condução, convecção ou radiação.",
 SAIDA="\"Por que o cobertor nos mantém aquecidos se ele não produz calor?\" (É isolante: diminui a perda de calor do corpo.)",
)

D_PIST = d('0 0 330 100', p('M40 20v70h80V20', 2) + p('M44 45h72v8H44z', 1.5, '#555') + l(80, 45, 80, 10, 3) + ''.join(c(55 + 15 * (k % 4), 65 + 10 * (k // 4), 3) for k in range(8))
    + t(80, 98, 'gás preso: p, V, T, n', 'middle', 10) + eixos(180, 10, 130, 70, 'V', 'p') + p('M190 15Q205 70 305 75', 2.5) + t(260, 50, 'T constante', 'middle', 10), 330)

GUIAS['estudo-gases'] = dict(
 OBJETIVO="Descrever o estado de um gás (p, V, T, n), aplicar a equação de Clapeyron e as transformações isotérmica, isobárica e isocórica, usando sempre temperatura absoluta.",
 PRE_REQUISITOS="Temperatura absoluta (kelvin); pressão (força por área).",
 QUADROS=[
  ("Quadro 1 · Variáveis e equação de estado (período 1)", r"""
## Gases ideais

**Modelo de gás ideal:** partículas muito pequenas, longe umas das outras, em movimento desordenado, chocando-se com as paredes.
""" + D_PIST + r"""
- **Pressão** ($p$): força das colisões por área, em pascal (Pa = N/m²). Pressão atmosférica ≈ 101 kPa.
- **Volume** ($V$): em m³ ($1\ \text{L} = 10^{-3}$ m³).
- **Temperatura** ($T$): **sempre em kelvin**.
- **Quantidade de matéria** ($n$): em mol.

**Equação de Clapeyron:**

$$p\,V = n\,R\,T \qquad R \approx 8{,}31\ \text{J/(mol·K)}$$

- Atalho: com $p$ em kPa e $V$ em L, a conta também fecha (1 kPa·L = 1 J).

**Exemplo.** 1,0 mol a 300 K em 10 L: $p = \dfrac{1 \cdot 8{,}31 \cdot 300}{10} \approx 249$ kPa.
"""),
  ("Quadro 2 · Transformações (período 2)", r"""
## Transformações gasosas (n constante)

$$\frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2}$$

| Transformação | Fica constante | Lei | Exemplo |
|---|---|---|---|
| **Isotérmica** (Boyle) | $T$ | $p_1 V_1 = p_2 V_2$ | apertar a seringa tampada |
| **Isobárica** (Charles) | $p$ | $V_1/T_1 = V_2/T_2$ | balão murcho no congelador |
| **Isocórica** | $V$ | $p_1/T_1 = p_2/T_2$ | pneu esquentando ao rodar |

- Isotérmica: $V$ dobra → $p$ cai à metade. O gráfico $p \times V$ é uma **curva (hipérbole)**, não uma reta.
- Isobárica e isocórica: $V$ ou $p$ proporcional a $T$ **em kelvin**.

**Exemplo.** 10 L, 100 kPa, 300 K → 200 kPa e 450 K: $V_2 = 10 \cdot \dfrac{100}{200} \cdot \dfrac{450}{300} = 7{,}5$ L.
"""),
  ("Quadro 3 · Pressão absoluta e energia interna (período 3)", r"""
## Cuidados e interpretação

**Pressão absoluta × manométrica:** o calibrador de pneu mede quanto a pressão está **acima** da atmosférica.

$$p_{abs} = p_{man} + p_{atm}$$

- As leis dos gases usam a pressão **absoluta**.

**Temperatura e movimento:** num gás ideal monoatômico, a energia interna é a energia de agitação das partículas:

$$U = \frac{3}{2}\,n\,R\,T$$

- Temperatura maior → partículas mais rápidas → mais colisões e mais fortes → mais pressão (se o volume não mudar).

**Por que kelvin?** Em 0 K o modelo prevê agitação mínima. Dobrar a temperatura em kelvin dobra a energia média; em Celsius isso não vale (de 10 °C para 20 °C **não** é dobrar).

**Atenção:** converta °C para K **antes** de usar as fórmulas · use pressão absoluta · L e m³: $1\ \text{m}^3 = 1\,000$ L.
""")],
 DUVIDAS=[
  ("Por que tem que usar kelvin e não Celsius?", "As leis dos gases dizem que V ou p são proporcionais a T a partir do zero absoluto. Em Celsius o zero é arbitrário: 0 °C não é \"sem agitação\"."),
  ("O que cria a pressão do gás?", "As colisões das partículas com as paredes. Mais partículas, mais rápidas ou num espaço menor: mais colisões por segundo, mais pressão."),
  ("Por que o pneu fica mais cheio depois de rodar?", "O atrito esquenta o pneu e o ar dentro; com volume quase constante, a pressão aumenta. Por isso se calibra com o pneu frio."),
  ("Se eu tirar o ar de uma garrafa, ela amassa. Quem amassa?", "A pressão atmosférica de fora, que não é mais equilibrada pela de dentro."),
  ("O gás real se comporta como o ideal?", "Em pressão baixa e temperatura não muito baixa, sim, bem aproximadamente. Perto de virar líquido, o modelo falha."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um pneu é calibrado a 200 kPa (manômetro) a 27 °C. Depois de rodar, o ar chega a 57 °C, volume constante. Qual a nova leitura do manômetro? ($p_{atm} = 101$ kPa)",
   "Absoluta inicial: 301 kPa; $T$: 300 K → 330 K. $p_2 = 301 \\cdot 330/300 \\approx 331$ kPa absoluta. Manômetro: $331 - 101 = 230$ kPa."),
  ("Quantos mols de ar há numa sala de 6 m × 8 m × 3 m a 100 kPa e 300 K?",
   "$V = 144$ m³; $n = pV/RT = 1{,}0 \\times 10^5 \\cdot 144/(8{,}31 \\cdot 300) \\approx 5{,}8 \\times 10^3$ mol."),
 ],
 EXPERIMENTO=dict(
  titulo="A seringa de Boyle",
  tempo="1 período em grupos de 4",
  pergunta="Ao apertar o ar preso numa seringa, como o volume depende da pressão?",
  hipoteses="- \"Dobrando a força, o volume cai pela metade.\"\n- \"O volume cai em linha reta.\"\n- \"O ar não pode ser comprimido.\"",
  materiais="Seringa de 20 mL ou 60 mL sem agulha, tampa (ou cola quente na ponta), livros iguais ou pacotes de 1 kg de arroz, régua para medir o diâmetro do êmbolo, uma tábua para apoiar os pesos sobre o êmbolo.",
  seguranca="Sem agulha. Equilibre bem os livros para não caírem.",
  procedimento="1. Puxe o êmbolo até 20 mL e tampe a ponta.\n2. Meça o diâmetro do êmbolo e calcule a área A.\n3. Coloque a seringa em pé, apoie a tábua sobre o êmbolo e ponha 0, 1, 2, 3 e 4 kg. Anote o volume em cada caso.\n4. Calcule $p = p_{atm} + mg/A$ (use $p_{atm} \\approx 101$ kPa).",
  tabela=(["Massa (kg)", "F = mg (N)", "p (kPa)", "V (mL)", "p · V (kPa·mL)"], 5),
  analise="1. Faça o gráfico p × V. É uma reta?\n2. O produto p·V ficou aproximadamente constante?\n3. Por que é preciso somar a pressão atmosférica?\n4. Que fatores atrapalham (atrito do êmbolo, vazamento, temperatura)?",
  esperado="O volume diminui menos que proporcionalmente à massa colocada, porque a pressão já começa em cerca de 101 kPa. Somando $p_{atm}$, o produto p·V fica aproximadamente constante (variação de 5 a 10%, por atrito e vazamento): é a lei de Boyle.",
  retomada="- **Isotérmica:** $pV$ constante.\n- **Pressão absoluta** = manométrica + atmosférica.\n- Erros: atrito e vazamento.",
  sem_laboratorio="Use a simulação de gases da aula: com T fixa, registre p para 5 volumes e calcule pV; depois fixe V e varie T em kelvin.",
 ),
 PLANO_B="Desenhe o pistão com as partículas e a isoterma (Quadro 1). Faça a demonstração da garrafa PET amassando ao esfriar (ponha um pouco de água quente, tampe e deixe esfriar).",
 SAIDA="\"Por que nas leis dos gases a temperatura precisa estar em kelvin?\" (A proporção vale a partir do zero absoluto.)",
)

D_CICLO = d('0 0 330 100', eixos(30, 10, 130, 70, 'V', 'p') + p('M50 25H140V70H50z', 2.5) + s(95, 25, 110, 25) + s(140, 50, 140, 62) + t(95, 50, 'área = W', 'middle', 10)
    + p('M200 10h100v20H200z', 1.5) + t(250, 24, 'quente Tq', 'middle', 10) + c(250, 55, 12) + p('M200 80h100v20H200z', 1.5) + t(250, 94, 'fria Tf', 'middle', 10)
    + s(250, 30, 250, 43) + s(250, 67, 250, 80) + s(262, 55, 310, 55) + t(316, 59, 'W', 'start', 10), 330)

GUIAS['termodinamica'] = dict(
 OBJETIVO="Aplicar a 1ª lei ($\\Delta U = Q - W$) a transformações e ciclos, calcular rendimento de máquinas térmicas e o limite de Carnot, e interpretar a 2ª lei e a entropia.",
 PRE_REQUISITOS="Estudo dos gases; calor sensível.",
 QUADROS=[
  ("Quadro 1 · Trabalho de um gás (período 1)", r"""
## Trabalho na expansão

Um gás que **se expande** empurra o êmbolo e **realiza trabalho**. A pressão constante:

$$W = p\,\Delta V$$

- $W$: trabalho realizado **pelo gás** (J); $p$: pressão (Pa); $\Delta V$: variação de volume (m³)
- **Expansão** ($\Delta V > 0$): $W > 0$ (o gás gasta energia). **Compressão**: $W < 0$ (o gás recebe energia).
- Em geral, $W$ é a **área sob a curva** no gráfico $p \times V$.
- $1\ \text{Pa}\cdot\text{m}^3 = 1$ J; com kPa e L também dá J.

**Exemplo.** A 200 kPa, o gás vai de 2,0 L para 5,0 L: $W = 200 \cdot 3{,}0 = 600$ J.
"""),
  ("Quadro 2 · Primeira lei (período 2)", r"""
## Conservação da energia

$$\Delta U = Q - W$$

- $Q$: calor **recebido** pelo sistema (+) ou cedido (−); $W$: trabalho **realizado pelo** sistema; $\Delta U$: variação da energia interna.
- Gás ideal monoatômico: $\Delta U = \frac{3}{2}\,n\,R\,\Delta T$ (só depende da temperatura).

| Processo | Condição | Consequência |
|---|---|---|
| Isocórico | $W = 0$ | $\Delta U = Q$ |
| Isotérmico | $\Delta U = 0$ | $Q = W$ |
| Adiabático | $Q = 0$ | $\Delta U = -W$ (comprimir esquenta) |
| Ciclo | volta ao início: $\Delta U = 0$ | $W_{líq} = Q_{líq}$ |

**Exemplo.** Recebe 600 J de calor e realiza 200 J de trabalho: $\Delta U = 600 - 200 = +400$ J (esquenta).
"""),
  ("Quadro 3 · Máquinas térmicas (período 3)", r"""
## Motores e geladeiras
""" + D_CICLO + r"""
**Máquina térmica:** recebe $Q_q$ da fonte quente, realiza trabalho $W$ e rejeita $Q_f$ para a fonte fria. $W = Q_q - Q_f$.

$$\eta = \frac{W}{Q_q} = 1 - \frac{Q_f}{Q_q} \qquad \eta_{Carnot} = 1 - \frac{T_f}{T_q}\ (\text{kelvin})$$

- **Nenhuma** máquina real supera o rendimento de Carnot, e nenhuma chega a 100%.

**Refrigerador:** usa trabalho para tirar calor do lado frio e jogar no quente: $Q_q = Q_f + W$.

$$COP = \frac{Q_f}{W}$$

- O COP pode ser maior que 1: a geladeira **transfere** calor, não o cria.

**Exemplo.** Recebe 1 000 J, rejeita 700 J: $W = 300$ J; $\eta = 30\%$.
"""),
  ("Quadro 4 · Segunda lei e entropia (período 4)", r"""
## Por que nem tudo é possível

**2ª lei da termodinâmica:**

- O calor passa **espontaneamente** do quente para o frio, nunca o contrário (geladeira precisa de trabalho).
- Nenhuma máquina transforma **todo** o calor em trabalho: sempre há rejeição para a fonte fria.

**Entropia** ($S$): mede o número de maneiras de arrumar as partículas (a "dispersão" da energia). Numa troca reversível a temperatura constante:

$$\Delta S = \frac{Q}{T} \quad (\text{J/K}, T \text{ em kelvin})$$

- Num sistema **isolado**, a entropia total **nunca diminui**: $\Delta S_{total} \ge 0$.
- Por isso o perfume se espalha e não volta ao frasco, o café esfria e não reaquece sozinho.

**Exemplo.** 600 J passam de 600 K para 300 K: $\Delta S = -\dfrac{600}{600} + \dfrac{600}{300} = +1$ J/K (aumenta).

**Atenção:** energia sempre se conserva (1ª lei); o que a 2ª lei limita é **como** ela pode se transformar.
""")],
 DUVIDAS=[
  ("Se a energia se conserva, por que existe \"crise de energia\"?", "A energia não some, mas se degrada: vira calor espalhado, difícil de aproveitar. O que é escasso é energia útil (com baixa entropia)."),
  ("Por que o motor do carro não tem rendimento de 100%?", "A 2ª lei exige rejeitar calor para a fonte fria (escapamento, radiador). Além disso, há atritos e perdas."),
  ("Abrir a geladeira esfria a cozinha?", "Não, esquenta um pouco: a geladeira joga atrás dela todo o calor que retira mais o trabalho do motor."),
  ("Comprimir um gás rapidamente esquenta por quê?", "Num processo rápido (adiabático) não há tempo de trocar calor; o trabalho feito sobre o gás vira energia interna: a bomba de bicicleta esquenta."),
  ("A entropia sempre aumenta, então nada pode ficar organizado?", "Pode, localmente, com gasto de energia (uma geladeira, um ser vivo). Mas a entropia total, contando o ambiente, aumenta."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um gás a 200 kPa expande de 2,0 L para 5,0 L recebendo 1 000 J de calor. Calcule W e ΔU.",
   "$W = 200 \\cdot 3{,}0 = 600$ J; $\\Delta U = Q - W = 1\\,000 - 600 = 400$ J."),
  ("Qual o rendimento máximo de uma máquina entre 327 °C e 27 °C?",
   "Em kelvin: 600 K e 300 K. $\\eta_C = 1 - 300/600 = 0{,}50 = 50\\%$. Uma máquina real terá menos."),
 ],
 EXPERIMENTO=dict(
  titulo="Trabalho vira calor (Joule com areia)",
  tempo="1 período em grupos de 4 (todos sacodem, revezando)",
  pergunta="Sacudir areia num pote aumenta a temperatura dela? O aumento depende do número de sacudidas?",
  hipoteses="- \"Sacudir não muda a temperatura.\"\n- \"O calor das mãos é que esquenta.\"\n- \"Mais sacudidas, mais aquecimento, na mesma proporção.\"",
  materiais="Garrafa PET de 600 mL ou pote plástico com tampa, 300 g de areia seca, termômetro culinário (de preferência digital com 0,1 °C), luvas ou pano (para isolar das mãos), cronômetro.",
  seguranca="Atividade segura. Tampa bem fechada para a areia não espalhar.",
  procedimento="1. Deixe a areia no pote em equilíbrio com o ambiente e meça a temperatura.\n2. Segurando o pote com o pano (para não aquecer com a mão), sacuda vigorosamente 100 vezes (ida e volta de cerca de 30 cm).\n3. Abra, meça a temperatura rápido e feche.\n4. Repita até 400 sacudidas. Faça também um controle: segure o pote o mesmo tempo sem sacudir.",
  tabela=(["Nº de sacudidas", "T (°C)", "ΔT acumulado (°C)"], 5),
  analise="1. A temperatura subiu? Quanto por 100 sacudidas?\n2. O controle (sem sacudir) mudou a temperatura? O que isso descarta?\n3. Estime a energia: cada queda de 30 cm dá $mgh$ por sacudida. Compare com $Q = mc\\Delta T$ ($c_{areia} \\approx 800$ J/(kg·K)).\n4. Por que é fácil transformar trabalho em calor e difícil fazer o contrário?",
  esperado="A areia esquenta pouco, algumas décimas de grau a cerca de 1 °C depois de algumas centenas de sacudidas, de forma aproximadamente proporcional. O controle quase não muda, descartando o calor das mãos. A estimativa com $mgh$ dá a mesma ordem de grandeza, com perdas para o pote e o ar. Trabalho vira calor com facilidade; o contrário exige máquina e rejeição de calor (2ª lei).",
  retomada="- **1ª lei:** trabalho e calor são formas de transferir energia.\n- **Equivalência** trabalho–calor (experiência de Joule).\n- **2ª lei:** a conversão inversa é limitada.",
  sem_laboratorio="Use a simulação de ciclo da aula: monte um ciclo retangular no gráfico p × V, calcule o trabalho pela área e o rendimento; compare com Carnot para as mesmas temperaturas.",
 ),
 PLANO_B="Desenhe o ciclo p × V e o esquema da máquina térmica (Quadro 3). Use a bomba de bicicleta esquentando como exemplo de compressão adiabática.",
 SAIDA="\"Por que nenhum motor tem rendimento de 100%?\" (A 2ª lei obriga a rejeitar calor para uma fonte fria.)",
)
