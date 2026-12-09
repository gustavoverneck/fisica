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
