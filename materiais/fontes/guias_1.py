"""
Conteúdo do guia do professor da 1ª série (ver docs/ia/05-materiais.md, seção "Guia do professor").
GUIAS[slug] = dict(QUADROS, OBJETIVO, PRE_REQUISITOS, DUVIDAS, EXEMPLOS_EXTRA, EXPERIMENTO, PLANO_B, SAIDA).
Contas conferidas rodando o cálculo.
"""
from desenhos_quadro import *

GUIAS = {}

# ======================================================================= Cinemática
D_ESTRADA = d('0 0 330 70', l(10, 40, 320, 40, 2) + ''.join(l(x, 34, x, 46, 1.5) + t(x, 62, f'km {k}', tam=10) for k, x in ((0, 20), (20, 80), (50, 170), (80, 260)))
    + s(80, 25, 260, 25, 1.5) + s(260, 15, 170, 15, 1.5) + t(170, 10, 'ida e volta', tam=9), 330)

GUIAS['referencial-repouso-movimento'] = dict(
 OBJETIVO="Reconhecer que movimento e repouso dependem do referencial, distinguir ponto material de corpo extenso e diferenciar deslocamento de distância percorrida.",
 PRE_REQUISITOS="Números negativos e reta numérica.",
 QUADROS=[("Quadro 1 · Referencial e deslocamento", r"""
## Referencial, repouso e movimento

**Referencial:** corpo ou lugar a partir do qual observamos e medimos as posições.

- **Movimento:** a posição do corpo **muda** com o tempo em relação ao referencial.
- **Repouso:** a posição **não muda** em relação ao referencial.
- Movimento e repouso são **relativos**: sempre diga "em relação a quê".

**Exemplo.** Passageiro sentado no ônibus: em repouso em relação ao ônibus; em movimento em relação à calçada.

## Trajetória

Caminho formado pelas posições sucessivas do corpo. **Também depende do referencial:** uma bola solta dentro do ônibus em movimento cai em linha reta para o passageiro e faz uma curva para quem está na calçada.

## Ponto material × corpo extenso

- **Ponto material:** o tamanho do corpo **não importa** na situação (ônibus numa viagem de 500 km).
- **Corpo extenso:** o tamanho **importa** (ônibus manobrando na garagem).

## Posição, deslocamento e distância
""" + D_ESTRADA + r"""
- **Posição** ($s$): onde o corpo está em relação à origem, com sinal (como o marco quilométrico).
- **Deslocamento:** $\Delta s = s - s_0$ (só importam o começo e o fim; pode ser negativo).
- **Distância percorrida** ($d$): tudo o que foi andado, sempre positiva.

**Exemplo.** Um carro vai do km 20 ao km 80 e volta ao km 50: $\Delta s = 50 - 20 = 30$ km; $d = 60 + 30 = 90$ km.

**Atenção:** $\Delta$ (delta) significa "final menos inicial" · deslocamento e distância só são iguais quando o corpo anda sempre no mesmo sentido.
""")],
 DUVIDAS=[
  ("Se estou sentado, estou parado?", "Depende do referencial. Em relação à sala, sim; em relação ao Sol, a Terra (e você com ela) se move a cerca de 30 km/s."),
  ("O Sol nasce e se põe porque gira em volta da Terra?", "Não. Do nosso referencial na Terra parece que o Sol se move; na verdade é a Terra que gira em torno de si mesma."),
  ("Deslocamento pode ser zero mesmo depois de andar muito?", "Sim: se você volta ao ponto de partida, $\\Delta s = 0$, mas a distância percorrida é tudo o que andou."),
  ("Ponto material é um corpo muito pequeno?", "Não necessariamente. Um planeta pode ser tratado como ponto material na órbita em torno do Sol: o que importa é o tamanho comparado às distâncias da situação."),
  ("Posição negativa quer dizer que o corpo \"está para trás\"?", "Quer dizer que está do lado negativo da origem que escolhemos. Mudando a origem, o número muda, mas o deslocamento continua o mesmo."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um estudante dá uma volta completa numa pista de 400 m. Qual a distância percorrida e o deslocamento?",
   "$d = 400$ m; como volta ao ponto de partida, $\\Delta s = 0$."),
  ("Um ônibus sai do km 120 da BR-101 e chega ao km 40. Qual o deslocamento?",
   "$\\Delta s = 40 - 120 = -80$ km: o sinal negativo indica o sentido dos marcos decrescentes; a distância é 80 km (sem voltas)."),
 ],
 EXPERIMENTO=dict(
  titulo="Que trajetória a bolinha faz?",
  tempo="1 período em grupos de 4",
  pergunta="Uma bolinha solta por alguém que anda em linha reta cai em linha reta ou em curva? Depende de quem observa?",
  hipoteses="- \"A bolinha cai sempre na vertical.\"\n- \"Ela fica para trás de quem anda.\"\n- \"Cada observador vê uma trajetória diferente.\"",
  materiais="Bolinha de papel amassado ou de tênis, celular para filmar (um por grupo, opcional), fita crepe para marcar o chão, trena ou fita métrica.",
  seguranca="Faça no pátio ou no corredor livre. Quem anda deve olhar para frente.",
  procedimento="1. Um aluno anda em linha reta em ritmo constante e, ao passar por uma marca no chão, solta a bolinha na altura do ombro.\n2. Outro aluno caminha ao lado dele (mesma velocidade) e observa. Um terceiro fica parado na lateral e observa (ou filma).\n3. Marque onde a bolinha cai em relação à marca de soltura e em relação aos pés de quem andou.\n4. Repita 3 vezes andando mais rápido.",
  tabela=(["Tentativa", "Ritmo", "Distância da queda à marca (m)", "Caiu perto dos pés de quem andou? (s/n)"], 6),
  analise="1. Desenhe a trajetória vista por quem andava junto e por quem estava parado.\n2. A bolinha caiu na marca de soltura? Por quê?\n3. Por que andando mais rápido ela cai mais longe da marca?\n4. Qual trajetória é a \"verdadeira\"?",
  esperado="A bolinha cai perto dos pés de quem andou, à frente da marca de soltura. Para quem acompanha, ela cai em linha reta; para quem está parado, faz uma curva. As duas descrições estão certas: a trajetória depende do referencial.",
  retomada="- **Referencial** e relatividade do movimento.\n- A **trajetória** depende do observador.\n- Conexão futura com **inércia** e lançamento horizontal.",
  sem_laboratorio="Use a simulação de referenciais da aula: troque entre o referencial do ônibus e o da calçada e desenhe as duas trajetórias no caderno.",
 ),
 PLANO_B="Desenhe a estrada com os marcos (Quadro) e faça a turma calcular deslocamento e distância de três trajetos inventados por ela.",
 SAIDA="\"Você dá uma volta no quarteirão e volta para casa. Seu deslocamento é zero? E a distância?\" (Deslocamento zero; distância é o perímetro andado.)",
)

GUIAS['velocidade-media'] = dict(
 OBJETIVO="Calcular a velocidade média, converter km/h e m/s e diferenciar velocidade média de instantânea.",
 PRE_REQUISITOS="Deslocamento; divisão e frações.",
 QUADROS=[("Quadro 1 · Velocidade média", r"""
## Velocidade média

$$v_m = \frac{\Delta s}{\Delta t}$$

- $\Delta s$: deslocamento (m ou km); $\Delta t$: tempo **total** da viagem, **contando as paradas** (s ou h).
- É a velocidade constante que faria a mesma viagem no mesmo tempo.
- O **velocímetro** mostra a velocidade **instantânea** (de cada momento), não a média.

## Unidades

- No Sistema Internacional: **m/s**. No dia a dia: **km/h**.
- $1\ \text{km/h} = \dfrac{1\,000\ \text{m}}{3\,600\ \text{s}} = \dfrac{1}{3{,}6}\ \text{m/s}$

$$\text{km/h} \xrightarrow{\ \div 3{,}6\ } \text{m/s} \qquad \text{m/s} \xrightarrow{\ \times 3{,}6\ } \text{km/h}$$

**Exemplos.** $72$ km/h $= 20$ m/s · $10$ m/s $= 36$ km/h · $108$ km/h $= 30$ m/s.

## Exemplo resolvido

Uma viagem tem três trechos: 60 km a 100 km/h, uma parada de 30 min e 40 km a 80 km/h.

1. Tempos: $60/100 = 0{,}6$ h; parada $= 0{,}5$ h; $40/80 = 0{,}5$ h. Total: $1{,}6$ h.
2. Deslocamento: $60 + 40 = 100$ km.
3. $v_m = \dfrac{100}{1{,}6} \approx 62{,}5$ km/h.

**Atenção:** velocidade média **não** é a média das velocidades (só seria se os tempos fossem iguais) · converta as unidades **antes** de calcular · minuto não é decimal de hora: 30 min = 0,5 h; 15 min = 0,25 h.
""")],
 DUVIDAS=[
  ("Se fui a 60 km/h e voltei a 40 km/h, a média não é 50 km/h?", "Não. A volta demora mais tempo, então pesa mais. Calcule pelo deslocamento ou distância total dividido pelo tempo total."),
  ("Por que dividir por 3,6?", "Porque 1 km tem 1 000 m e 1 h tem 3 600 s: 1 000/3 600 = 1/3,6."),
  ("A parada entra no tempo?", "Sim: a velocidade média usa o tempo total da viagem, do começo ao fim."),
  ("O radar da estrada mede velocidade média?", "O radar fixo mede a instantânea. Já alguns sistemas medem o tempo entre dois pontos e calculam a média."),
  ("Velocidade média pode ser maior que a máxima do trajeto?", "Não. A média fica sempre entre a menor e a maior velocidade do trajeto."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma viagem de 180 km dura 2 h 30 min. Qual a velocidade média em km/h e em m/s?",
   "$v_m = 180/2{,}5 = 72$ km/h; em m/s: $72/3{,}6 = 20$ m/s."),
  ("Um carro vai 120 km a 60 km/h e volta os 120 km a 40 km/h. Qual a velocidade escalar média na viagem toda?",
   "Tempos: 2 h e 3 h. Distância total 240 km em 5 h: $240/5 = 48$ km/h (não 50 km/h)."),
 ],
 EXPERIMENTO=dict(
  titulo="Qual é a nossa velocidade?",
  tempo="1 período em grupos de 4",
  pergunta="Qual a velocidade média de uma pessoa andando, andando rápido e correndo? Como medir com uma trena e um cronômetro?",
  hipoteses="- \"Andando, fazemos uns 10 km/h.\"\n- \"Correndo, dá o dobro de andar.\"\n- \"Medidas repetidas dão sempre o mesmo valor.\"",
  materiais="Trena (ou barbante de 10 m medido), fita crepe, cronômetro do celular.",
  seguranca="Use o pátio ou a quadra, sem obstáculos. A corrida é leve, sem disputa. Quem não puder correr fica como cronometrista.",
  procedimento="1. Marque um trecho reto de 20 m.\n2. Um voluntário percorre o trecho andando normal, depois andando rápido e depois correndo leve, começando antes da linha de partida (para já estar em movimento).\n3. Dois cronometristas medem cada tempo; use a média dos dois.\n4. Repita 2 vezes cada ritmo.",
  tabela=(["Ritmo", "Δs (m)", "Δt (s)", "v (m/s)", "v (km/h)"], 6),
  analise="1. Calcule as velocidades em m/s e converta para km/h.\n2. Os dois cronometristas mediram igual? De onde vem a diferença?\n3. Por que começar antes da linha?\n4. Quanto tempo você levaria para andar 1 km no ritmo normal?",
  esperado="Andar normal dá cerca de 1,2 a 1,5 m/s (4 a 5 km/h); correr leve, 3 a 4 m/s. Os cronometristas diferem por alguns décimos de segundo (tempo de reação). Começar antes evita contar a arrancada.",
  retomada="- $v_m = \\Delta s/\\Delta t$ e **conversão** de unidades.\n- **Incerteza** da medida (tempo de reação).\n- Estimativas do dia a dia.",
  sem_laboratorio="Use dados de um trajeto conhecido (casa–escola, pelo mapa do celular, e o tempo gasto) para calcular velocidades médias de a pé, de bicicleta e de ônibus, contando as paradas.",
 ),
 PLANO_B="Resolva no quadro a viagem em três trechos e peça para cada aluno estimar a velocidade média do seu caminho para a escola.",
 SAIDA="\"Converta 54 km/h para m/s.\" (15 m/s.)",
)

D_MU = d('0 0 330 90', eixos(30, 10, 120, 65, 't', 's') + l(30, 65, 140, 20, 2.5) + t(36, 70, 's₀', 'start', 10) + t(100, 30, 'v > 0', 'start', 10)
    + eixos(200, 10, 120, 65, 't', 's') + l(200, 25, 310, 65, 2.5) + t(270, 40, 'v < 0', 'start', 10), 330)

GUIAS['movimento-uniforme'] = dict(
 OBJETIVO="Usar a função horária $s = s_0 + vt$, interpretar o sinal da velocidade e o gráfico s × t, e resolver problemas de encontro.",
 PRE_REQUISITOS="Velocidade média; posição e deslocamento.",
 QUADROS=[("Quadro 1 · Movimento uniforme", r"""
## Movimento uniforme (MU)

**MU:** a velocidade é **constante** (não muda o valor nem o sentido). Em tempos iguais, deslocamentos iguais. A aceleração é **zero**.

## Sinal da velocidade (trajetória orientada)

- $v > 0$: movimento **progressivo** (posição aumenta).
- $v < 0$: movimento **retrógrado** (posição diminui). **Não** quer dizer frear.

## Função horária

$$s = s_0 + v\,t$$

- $s$: posição no instante $t$ (m); $s_0$: posição inicial, em $t = 0$ (m)
- $v$: velocidade (m/s); $t$: tempo (s). Também vale com km, h e km/h, desde que tudo esteja na mesma unidade.

## Gráfico s × t: uma reta
""" + D_MU + r"""
- A **inclinação** da reta é a velocidade: $v = \Delta s/\Delta t$.
- Onde a reta corta o eixo $s$: posição inicial $s_0$.

## Exemplo

$s_0 = 40$ m; $v = -5$ m/s; após 6 s: $s = 40 + (-5)(6) = 10$ m. $\Delta s = -30$ m; distância percorrida: 30 m.

## Encontro

Dois móveis se encontram quando estão **na mesma posição no mesmo instante**: iguale as funções, $s_A = s_B$, e ache $t$.

**Atenção:** o gráfico s × t **não** é o desenho do caminho · converta unidades antes de substituir.
""")],
 DUVIDAS=[
  ("Velocidade negativa é o carro andando de ré?", "Não. Quer dizer que ele anda no sentido contrário ao que escolhemos como positivo. Trocando o sentido da trajetória, o sinal muda."),
  ("Se o gráfico s × t é uma reta subindo, o carro está subindo uma ladeira?", "Não. O gráfico mostra como a posição muda com o tempo, não a forma da estrada."),
  ("Existe MU de verdade?", "Aproximadamente: um carro em piloto automático numa reta, uma bolha num tubo de água. É um modelo útil."),
  ("Como saber quem é mais rápido olhando o gráfico?", "A reta mais inclinada (em módulo) é a de maior velocidade."),
  ("No encontro, preciso igualar as velocidades?", "Não: iguale as posições. As velocidades podem ser bem diferentes."),
 ],
 EXEMPLOS_EXTRA=[
  ("Dois carros estão a 300 m um do outro e andam em sentidos opostos: A sai de $s = 0$ a 20 m/s e B sai de $s = 300$ m a −10 m/s. Quando e onde se encontram?",
   "$20t = 300 - 10t \\Rightarrow t = 10$ s; posição: $s = 20 \\cdot 10 = 200$ m."),
  ("Um carro a 90 km/h constantes percorre quanto em 8 s?",
   "$90$ km/h $= 25$ m/s; $\\Delta s = 25 \\cdot 8 = 200$ m."),
 ],
 EXPERIMENTO=dict(
  titulo="A bolha que anda em MU",
  tempo="1 período em grupos de 4",
  pergunta="A bolha de ar numa mangueira com água sobe com velocidade constante? A velocidade depende da inclinação?",
  hipoteses="- \"A bolha acelera enquanto sobe.\"\n- \"Quanto mais em pé o tubo, mais rápido.\"\n- \"A velocidade é constante.\"",
  materiais="Mangueira transparente de cerca de 1 m (ou garrafa PET longa) cheia de água com uma bolha, tampada nas pontas; fita crepe; régua; cronômetro; caderno como apoio para inclinar.",
  seguranca="Atividade segura. Vede bem para não molhar a sala.",
  procedimento="1. Marque na mangueira posições a cada 10 cm (0, 10, 20... 60 cm).\n2. Incline a mangueira (cerca de 30°) e vire para a bolha começar a subir.\n3. Dispare o cronômetro quando a bolha passar no 0 e anote o tempo em cada marca (use a função de volta do cronômetro).\n4. Repita com uma inclinação maior.",
  tabela=(["s (cm)", "t (s) · inclinação 1", "t (s) · inclinação 2"], 7),
  analise="1. Faça o gráfico s × t das duas inclinações. As linhas são retas?\n2. Calcule a velocidade de cada uma pela inclinação.\n3. A bolha percorre distâncias iguais em tempos iguais?\n4. Escreva a função horária $s = s_0 + vt$ de cada caso.",
  esperado="Os pontos ficam quase alinhados: a bolha sobe em MU. A velocidade muda com a inclinação (costuma ser maior em inclinações intermediárias do que em pé). Pequenos desvios vêm do tempo de reação.",
  retomada="- **MU:** deslocamentos iguais em tempos iguais.\n- **Gráfico s × t** e inclinação.\n- Função horária com dados reais.",
  sem_laboratorio="Use a simulação de MU da aula: escolha $s_0$ e $v$, anote a posição a cada 2 s, faça o gráfico e confira a inclinação.",
 ),
 PLANO_B="Desenhe os dois gráficos (Quadro) e resolva o problema de encontro com a turma, desenhando os carros na reta.",
 SAIDA="\"Escreva a função horária de um carro que parte do km 10 a 60 km/h, no sentido positivo.\" ($s = 10 + 60t$, em km e h.)",
)

D_MUV = d('0 0 330 60', l(10, 35, 320, 35, 1.5) + ''.join(c(20 + k * k * 18, 35, 5) + t(20 + k * k * 18, 55, f'{k} s', tam=9) for k in range(5)) + t(170, 15, 'distâncias crescem em tempos iguais', tam=10), 330)

GUIAS['aceleracao-muv'] = dict(
 OBJETIVO="Calcular aceleração média, interpretar os sinais de v e a e usar as equações do MUV, inclusive a de Torricelli.",
 PRE_REQUISITOS="Movimento uniforme; potências e raiz quadrada.",
 QUADROS=[("Quadro 1 · Aceleração e MUV", r"""
## Aceleração

$$a_m = \frac{\Delta v}{\Delta t}$$

- Quanto a velocidade muda **por segundo**. Unidade: m/s² (metros por segundo, a cada segundo).
- $a = 2$ m/s²: a velocidade muda 2 m/s a cada segundo.

## Movimento uniformemente variado (MUV)

A aceleração é **constante**. A velocidade muda igualmente em tempos iguais, mas os **deslocamentos não são iguais**.
""" + D_MUV + r"""
## Sinais (trajetória orientada)

- $v$ e $a$ com o **mesmo sinal**: o módulo da velocidade **aumenta** (acelerado).
- Sinais **opostos**: o módulo **diminui** (retardado, freando).
- Velocidade alta não significa aceleração alta: no MU, $a = 0$.

## Equações do MUV

$$v = v_0 + a\,t \qquad s = s_0 + v_0\,t + \frac{a\,t^2}{2} \qquad v^2 = v_0^2 + 2\,a\,\Delta s$$

- A terceira (Torricelli) serve quando o problema **não dá o tempo**.
- $v, v_0$ em m/s; $a$ em m/s²; $s, s_0, \Delta s$ em m; $t$ em s.

## Exemplo

Parte do repouso em $s_0 = 10$ m, com $a = 2$ m/s², durante 4 s:

- $v = 0 + 2 \cdot 4 = 8$ m/s
- $\Delta s = \dfrac{2 \cdot 4^2}{2} = 16$ m, então $s = 26$ m

**Atenção:** freando, $a$ tem sinal oposto a $v$ · $t^2$: eleve o tempo ao quadrado antes de multiplicar.
""")],
 DUVIDAS=[
  ("Aceleração negativa é sempre frear?", "Não. Só freia se v e a tiverem sinais opostos. Com v negativa e a negativa, o corpo acelera no sentido negativo."),
  ("Se a velocidade é zero, a aceleração também é?", "Não. No instante em que uma bola lançada para cima para no alto, v = 0 mas a aceleração continua sendo g."),
  ("Por que m/s²?", "Porque é variação de velocidade (m/s) por tempo (s): (m/s)/s = m/s²."),
  ("Quando uso Torricelli?", "Quando o problema não dá nem pede o tempo: por exemplo, distância de frenagem a partir da velocidade."),
  ("Um carro rápido tem aceleração grande?", "Não necessariamente. Aceleração é mudar de velocidade rápido; um carro a 100 km/h constantes tem aceleração zero."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um carro a 72 km/h freia com $a = -5$ m/s². Quanto tempo leva para parar e que distância percorre?",
   "$v_0 = 20$ m/s. $t = 20/5 = 4$ s. Torricelli: $0 = 20^2 - 2 \\cdot 5 \\cdot \\Delta s \\Rightarrow \\Delta s = 40$ m."),
  ("Uma moto vai de 0 a 30 m/s em 6 s. Qual a aceleração e o deslocamento?",
   "$a = 30/6 = 5$ m/s²; $\\Delta s = 5 \\cdot 6^2/2 = 90$ m."),
 ],
 EXPERIMENTO=dict(
  titulo="A rampa de Galileu",
  tempo="1 período em grupos de 4",
  pergunta="Uma bolinha descendo uma rampa percorre distâncias iguais em tempos iguais? Como a distância cresce com o tempo?",
  hipoteses="- \"A bolinha desce com velocidade constante.\"\n- \"A distância dobra quando o tempo dobra.\"\n- \"A distância cresce mais rápido que o tempo.\"",
  materiais="Calha (meia cana de PVC, régua de 1 m com canaleta ou trilho de cortina), bolinha de gude, livros para inclinar pouco, fita crepe, cronômetro, metrônomo de celular (opcional).",
  seguranca="Atividade segura. Uma caixa no fim da rampa para segurar a bolinha.",
  procedimento="1. Monte a rampa bem pouco inclinada (1 ou 2 livros).\n2. Solte a bolinha do repouso e meça o tempo para percorrer 25, 50, 75 e 100 cm (3 medidas para cada, use a média).\n3. Opcional: com o metrônomo a 1 batida por segundo, marque com fita onde a bolinha está em cada batida.\n4. Calcule $t^2$ para cada distância.",
  tabela=(["d (cm)", "t₁ (s)", "t₂ (s)", "t₃ (s)", "t médio (s)", "t² (s²)"], 4),
  analise="1. Faça o gráfico d × t. É uma reta?\n2. Faça o gráfico d × t². O que mudou?\n3. Use $d = a t^2/2$ para estimar a aceleração da bolinha.\n4. Se o tempo dobra, a distância fica quantas vezes maior?",
  esperado="O gráfico d × t é uma curva; d × t² fica quase reto: a distância é proporcional a t² (MUV). Dobrando o tempo, a distância fica 4 vezes maior. A aceleração é pequena (algumas dezenas de cm/s²) por causa da pouca inclinação.",
  retomada="- **MUV:** $s = s_0 + v_0 t + at^2/2$.\n- Linearização (gráfico com $t^2$).\n- Galileu e o estudo da queda com planos inclinados.",
  sem_laboratorio="Use a simulação de MUV da aula: registre a posição a cada segundo, faça os gráficos s × t e s × t² e calcule a aceleração.",
 ),
 PLANO_B="Desenhe as marcas da bolinha em tempos iguais (Quadro) e resolva o carro freando com a turma.",
 SAIDA="\"Um carro vai de 10 m/s para 30 m/s em 5 s. Qual a aceleração?\" (4 m/s².)",
)

D_GRAF = d('0 0 330 95', eixos(30, 10, 120, 65, 't', 'v') + p('M30 70L80 25H140', 2.5) + p('M30 75L80 25V75z', 1, '#ddd') + t(62, 62, 'área', tam=9)
    + t(48, 40, 'a', 'end', 10) + eixos(200, 10, 120, 65, 't', 's') + p('M200 72Q250 70 280 40T320 15', 2.5) + t(260, 90, 'curva = MUV', tam=10), 330)

GUIAS['graficos-mu-muv'] = dict(
 OBJETIVO="Ler e construir os gráficos s × t, v × t e a × t do MU e do MUV, usando inclinação e área.",
 PRE_REQUISITOS="MU e MUV; área de retângulo e triângulo.",
 QUADROS=[("Quadro 1 · Gráficos do movimento", r"""
## Gráficos do MU e do MUV

O gráfico mostra como uma grandeza muda com o **tempo**. **Não é a trajetória.**

## Posição × tempo (s × t)

- **Inclinação = velocidade.**
- Reta subindo: MU no sentido positivo · descendo: sentido negativo · horizontal: **parado**.
- Curva: **MUV** (a inclinação muda, então a velocidade muda).

## Velocidade × tempo (v × t)
""" + D_GRAF + r"""
- **Inclinação = aceleração:** $a = \dfrac{\Delta v}{\Delta t}$.
- **Área sob a linha = deslocamento:** $\Delta s = \text{área}$ (área abaixo do eixo conta negativo).
- MU: reta **horizontal** · MUV: reta **inclinada**.

## Aceleração × tempo (a × t)

- MU: $a = 0$ (sobre o eixo) · MUV: reta horizontal (a constante).
- Área sob a linha = variação da velocidade, $\Delta v$.

## Exemplo

Um carro vai de 0 a 20 m/s em 4 s e depois segue 6 s a 20 m/s.

- Aceleração no começo: $a = 20/4 = 5$ m/s².
- Deslocamento = triângulo + retângulo: $\dfrac{4 \cdot 20}{2} + 6 \cdot 20 = 40 + 120 = 160$ m.

**Atenção:** leia sempre o que está em cada eixo antes de interpretar · no gráfico v × t, uma linha cruzando o eixo $t$ significa que o corpo **inverteu** o sentido.
""")],
 DUVIDAS=[
  ("Reta horizontal significa que o corpo está parado?", "Depende do gráfico. No s × t, sim (posição não muda). No v × t, significa velocidade constante (MU)."),
  ("Por que a área do v × t dá o deslocamento?", "Porque velocidade × tempo = deslocamento; a área de cada fatia fina é v·Δt, e somando tudo dá Δs."),
  ("O gráfico subindo quer dizer que o objeto subiu?", "Não. Só quer dizer que a grandeza do eixo vertical aumentou com o tempo."),
  ("Como achar a velocidade num gráfico s × t curvo?", "Num instante, é a inclinação da reta que toca a curva naquele ponto (reta tangente)."),
  ("Se a linha do v × t passa para baixo do eixo, o que acontece?", "A velocidade ficou negativa: o corpo passou a andar no sentido contrário."),
 ],
 EXEMPLOS_EXTRA=[
  ("No gráfico v × t, a velocidade cai em linha reta de 10 m/s para 0 em 5 s. Qual a aceleração e o deslocamento?",
   "$a = (0 - 10)/5 = -2$ m/s²; área do triângulo: $\\Delta s = 5 \\cdot 10/2 = 25$ m."),
  ("No gráfico s × t, a posição vai em linha reta de 10 m para 50 m em 4 s. Qual a velocidade? Como fica o v × t?",
   "$v = 40/4 = 10$ m/s, constante: no v × t, uma reta horizontal em 10 m/s."),
 ],
 EXPERIMENTO=dict(
  titulo="Gráfico humano",
  tempo="1 período (turma toda no pátio, depois grupos de 4)",
  pergunta="Como deve andar uma pessoa para \"desenhar\" um gráfico s × t dado? E como seria o gráfico de um jeito de andar?",
  hipoteses="- \"Reta horizontal no s × t é andar devagar.\"\n- \"Curva para cima é subir uma rampa.\"\n- \"Andar para trás dá velocidade negativa.\"",
  materiais="Trena, fita crepe, cronômetro, giz para marcar o chão; cartões com 4 gráficos s × t desenhados pelo professor.",
  seguranca="Caminhada, sem corrida. Piso seco.",
  procedimento="1. Marque no chão uma reta com marcas a cada 1 m (de 0 a 10 m).\n2. Um aluno anda conforme o professor pede (devagar constante, parado, rápido, voltando, acelerando). A cada 2 s, um colega bate palma e outro anota a posição.\n3. Os grupos fazem o gráfico s × t com os dados.\n4. Depois, invertam: cada grupo recebe um cartão com um gráfico e um voluntário tenta andá-lo para a turma adivinhar.",
  tabela=(["t (s)", "s (m) · movimento 1", "s (m) · movimento 2", "s (m) · movimento 3"], 7),
  analise="1. Que trecho do gráfico mostra o aluno parado? E andando mais rápido?\n2. Como ficou o gráfico quando ele voltou?\n3. Calcule a velocidade em cada trecho reto.\n4. Esboce o gráfico v × t de um dos movimentos.",
  esperado="Parado: trecho horizontal; mais rápido: mais inclinado; voltando: reta descendo; acelerando: curva. A turma percebe que o gráfico não é o caminho no chão (a reta no chão gera gráficos bem diferentes).",
  retomada="- Inclinação do s × t = **velocidade**.\n- Gráfico ≠ **trajetória**.\n- Passagem do s × t para o v × t.",
  sem_laboratorio="Use a simulação de gráficos da aula: mova o carrinho e observe os três gráficos sendo desenhados; peça para a turma prever o gráfico antes de cada movimento.",
 ),
 PLANO_B="Desenhe os gráficos (Quadro) e resolva o exemplo com triângulo e retângulo; peça para a turma inventar uma história para um gráfico.",
 SAIDA="\"No gráfico v × t, uma reta horizontal em 5 m/s durante 10 s. Qual o deslocamento?\" (50 m, área do retângulo.)",
)

D_QL = d('0 0 330 100', l(60, 10, 60, 90, 1, '3 3') + c(60, 15, 5) + c(60, 30, 5) + c(60, 55, 5) + c(60, 90, 5) + t(75, 18, '0 s', 'start', 10) + t(75, 33, '1 s', 'start', 10) + t(75, 58, '2 s', 'start', 10) + t(75, 93, '3 s', 'start', 10)
    + s(200, 30, 200, 70) + t(210, 55, 'g = 10 m/s²', 'start', 11) + t(210, 72, 'sempre para baixo', 'start', 10), 330)

GUIAS['queda-livre'] = dict(
 OBJETIVO="Aplicar as equações do MUV à queda livre e ao lançamento vertical, interpretar o ponto mais alto e explicar o papel da resistência do ar.",
 PRE_REQUISITOS="Equações do MUV.",
 QUADROS=[("Quadro 1 · Queda livre e lançamento vertical", r"""
## Queda livre

Sem a resistência do ar, **todos os corpos caem com a mesma aceleração**, não importa a massa:

$$g \approx 9{,}8\ \text{m/s}^2 \quad (\text{nas contas: } 10\ \text{m/s}^2), \text{ sempre para baixo}$$
""" + D_QL + r"""
## Equações (eixo para cima, $a = -g$)

$$v = v_0 - g\,t \qquad h = h_0 + v_0\,t - \frac{g\,t^2}{2} \qquad v^2 = v_0^2 - 2\,g\,\Delta h$$

- **Queda livre:** solto do repouso, $v_0 = 0$.
- **Lançamento para cima:** $v_0 > 0$.

## Ponto mais alto

- Ali $v = 0$, mas a aceleração **continua** $g$, para baixo.
- Altura máxima: $h_{máx} = \dfrac{v_0^2}{2g}$. Tempo de subida: $t_s = \dfrac{v_0}{g}$.
- Subida e descida levam o **mesmo tempo**; volta à mão com a mesma velocidade (sem ar).

## Exemplo

Pedra solta de 20 m: $0 = 20 - 5t^2 \Rightarrow t = 2$ s. Chega ao chão com $v = 10 \cdot 2 = 20$ m/s.

## Resistência do ar

No dia a dia, uma folha cai mais devagar que uma pedra por causa do **ar**, não do peso. No vácuo, caem juntas.

**Atenção:** "mais pesado cai mais rápido" é falso sem ar · no ponto mais alto a velocidade é zero, a aceleração não.
""")],
 DUVIDAS=[
  ("Por que a folha cai mais devagar que a pedra?", "Por causa da resistência do ar, que é grande para a folha (muita área, pouca massa). Amassada em bolinha, a folha cai quase junto com a pedra."),
  ("No ponto mais alto a aceleração é zero?", "Não. A velocidade é zero por um instante, mas o peso continua puxando: a aceleração é g para baixo o tempo todo."),
  ("Um corpo mais pesado não cai mais rápido?", "Sem ar, não. É mais puxado (mais peso), mas também tem mais inércia (mais massa); os efeitos se compensam e a aceleração é a mesma."),
  ("Por que usamos 10 e não 9,8?", "Só para simplificar as contas. O valor medido perto da superfície é cerca de 9,8 m/s²."),
  ("Gotas de chuva caindo de quilômetros não chegariam muito rápidas?", "Sem ar, chegariam a centenas de km/h. Com o ar, atingem uma velocidade limite de alguns metros por segundo."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma bola é lançada para cima a 20 m/s. Qual a altura máxima e o tempo até voltar à mão?",
   "$t_s = 20/10 = 2$ s; $h_{máx} = 20^2/(2 \\cdot 10) = 20$ m; tempo total: 4 s."),
  ("Uma pedra solta num poço leva 3,0 s para chegar à água (despreze o tempo do som). Qual a profundidade?",
   "$h = g t^2/2 = 10 \\cdot 3^2/2 = 45$ m."),
 ],
 EXPERIMENTO=dict(
  titulo="Tempo de reação com a régua",
  tempo="1 período em duplas",
  pergunta="Dá para medir o tempo de reação de uma pessoa usando só uma régua em queda livre?",
  hipoteses="- \"Reagimos quase instantaneamente.\"\n- \"Todos têm o mesmo tempo de reação.\"\n- \"Com treino, o tempo diminui.\"",
  materiais="Régua de 30 cm (ou 50 cm), uma por dupla; caderno para anotar.",
  seguranca="Atividade segura.",
  procedimento="1. Um aluno segura a régua pela ponta, na vertical, com o zero embaixo. O outro deixa o polegar e o indicador abertos na altura do zero, sem encostar.\n2. Sem aviso, o primeiro solta a régua; o segundo pega o mais rápido possível.\n3. Anote quantos centímetros a régua caiu.\n4. Faça 5 tentativas cada um e troquem.\n5. Calcule o tempo com $t = \\sqrt{2h/g}$ (h em metros).",
  tabela=(["Tentativa", "Queda h (cm)", "h (m)", "t (s)"], 5),
  analise="1. Qual seu tempo de reação médio?\n2. As tentativas melhoraram com o treino?\n3. Por que o método funciona? Que lei do movimento ele usa?\n4. Um carro a 72 km/h anda quanto durante o seu tempo de reação?",
  esperado="Quedas típicas de 15 a 25 cm, ou seja, tempos de cerca de 0,17 a 0,23 s (20 cm dá 0,20 s). A 72 km/h (20 m/s), o carro anda cerca de 4 m antes de o motorista reagir.",
  retomada="- **Queda livre:** $h = gt^2/2$.\n- Medir tempo indiretamente por uma distância.\n- Segurança no trânsito.",
  sem_laboratorio="Use a simulação de queda livre da aula: solte corpos de massas diferentes com e sem ar e compare os tempos de queda de 20 m.",
 ),
 PLANO_B="Faça a demonstração da folha de papel e da folha amassada caindo juntas; desenhe as posições a cada segundo (Quadro).",
 SAIDA="\"No ponto mais alto de um lançamento vertical, quanto vale a velocidade? E a aceleração?\" (v = 0; a = g, para baixo.)",
)

D_VET = d('0 0 330 90', s(20, 70, 120, 70) + t(70, 85, 'A', tam=11) + s(120, 70, 120, 20) + t(132, 48, 'B', 'start', 11) + s(20, 70, 120, 20, 2.5) + t(62, 38, 'R', tam=11, peso='bold')
    + s(200, 70, 300, 30) + l(200, 70, 300, 70, 1, '3 3') + l(300, 70, 300, 30, 1, '3 3') + t(250, 85, 'Aₓ = A cos θ', tam=10) + t(305, 55, 'A sen θ', 'start', 10) + p('M225 70A25 25 0 0 0 223 61', 1.5) + t(232, 66, 'θ', 'start', 10), 330)

GUIAS['vetores'] = dict(
 OBJETIVO="Diferenciar grandezas escalares e vetoriais, somar vetores em casos simples e decompor um vetor em componentes.",
 PRE_REQUISITOS="Teorema de Pitágoras; seno e cosseno (introduzidos na aula).",
 QUADROS=[("Quadro 1 · Vetores", r"""
## Grandezas escalares e vetoriais

- **Escalar:** fica definida por um **número com unidade** (massa, tempo, temperatura, energia).
- **Vetorial:** precisa de **módulo** (tamanho), **direção** e **sentido** (deslocamento, velocidade, aceleração, força).
- Representação: uma **seta**. O comprimento indica o módulo.

## Soma de vetores (ponta de um na cauda do outro)
""" + D_VET + r"""
- **Mesmo sentido:** $R = A + B$.
- **Sentidos opostos:** $R = A - B$, no sentido do maior.
- **Perpendiculares:** $R^2 = A^2 + B^2$ (Pitágoras).
- **Sempre:** $|A - B| \le R \le A + B$.

## Decomposição

Um vetor $A$ que faz ângulo $\theta$ com a horizontal tem componentes:

$$A_x = A\cos\theta \qquad A_y = A\,\text{sen}\,\theta$$

- Valores úteis: $\cos 30° \approx 0{,}87$; $\text{sen}\,30° = 0{,}50$; $\cos 60° = 0{,}50$; $\text{sen}\,60° \approx 0{,}87$; $\cos 45° = \text{sen}\,45° \approx 0{,}71$.

## Exemplo

Barco a 4 m/s atravessando um rio cuja correnteza é 3 m/s, perpendicular: $v = \sqrt{4^2 + 3^2} = 5$ m/s.

**Atenção:** vetores não se somam como números comuns: 3 + 4 pode dar qualquer valor de 1 a 7 · o ângulo $\theta$ deve ser medido em relação ao eixo $x$ para usar as fórmulas acima.
""")],
 DUVIDAS=[
  ("Por que 3 N + 4 N pode dar 5 N?", "Porque força é vetor: se as forças forem perpendiculares, a resultante vale 5 N (Pitágoras). Só dá 7 N se tiverem o mesmo sentido."),
  ("Velocidade e rapidez são a mesma coisa?", "No dia a dia, sim. Na Física, velocidade inclui direção e sentido; a \"rapidez\" é só o módulo."),
  ("Temperatura é vetor?", "Não. Não tem direção nem sentido: 30 °C é só um número com unidade."),
  ("Como saber se uso seno ou cosseno?", "A componente do lado do ângulo (adjacente) usa cosseno; a oposta usa seno."),
  ("Dois vetores iguais em módulo podem dar resultante zero?", "Sim, se tiverem a mesma direção e sentidos opostos."),
 ],
 EXEMPLOS_EXTRA=[
  ("Duas forças perpendiculares de 6 N (leste) e 8 N (norte) puxam uma caixa. Qual a resultante?",
   "$R = \\sqrt{6^2 + 8^2} = 10$ N, inclinada entre leste e norte."),
  ("Uma bola sai do pé a 10 m/s, 60° acima do chão. Quais as componentes da velocidade?",
   "$v_x = 10 \\cdot \\cos 60° = 5{,}0$ m/s; $v_y = 10 \\cdot \\text{sen}\\,60° \\approx 8{,}7$ m/s."),
 ],
 EXPERIMENTO=dict(
  titulo="A mesa de forças com elásticos",
  tempo="1 período em grupos de 4",
  pergunta="Duas forças de 3 e 4 unidades somam sempre 7? Como o ângulo entre elas muda a resultante?",
  hipoteses="- \"A resultante é sempre a soma dos valores.\"\n- \"Quanto maior o ângulo, maior a resultante.\"\n- \"Com 90°, dá 5.\"",
  materiais="3 elásticos iguais (de dinheiro) ou 3 dinamômetros simples, 1 argola (chaveiro), papel A3 ou cartolina, transferidor, régua, percevejos ou fita.",
  seguranca="Elásticos podem escapar: estique com cuidado e longe do rosto.",
  procedimento="1. Calibre os elásticos: meça quanto cada um estica com 1, 2, 3 e 4 moedas (ou use dinamômetros). Use o esticamento como medida da força.\n2. Prenda dois elásticos na argola e puxe com forças \"3\" e \"4\", formando 0°, 60°, 90° e 120°.\n3. O terceiro elástico equilibra a argola: meça a força dele e desenhe as três forças no papel.\n4. Compare a força do terceiro com a soma geométrica das duas primeiras.",
  tabela=(["Ângulo entre F₁ e F₂", "F₁", "F₂", "F₃ medida", "R calculada"], 4),
  analise="1. Em que ângulo a resultante foi maior? E menor?\n2. A 90°, o valor ficou perto de 5?\n3. Desenhe as setas ponta com cauda. Elas fecham um triângulo?\n4. Por que dizemos que força é uma grandeza vetorial?",
  esperado="A resultante diminui conforme o ângulo aumenta: perto de 7 a 0°, cerca de 5 a 90° e menor ainda a 120°. As setas desenhadas ponta com cauda fecham aproximadamente um triângulo (equilíbrio). Desvios vêm de atrito e da leitura dos elásticos.",
  retomada="- **Soma vetorial** e regra do polígono.\n- Pitágoras para vetores perpendiculares.\n- **Equilíbrio:** resultante nula.",
  sem_laboratorio="Use a simulação de soma de vetores da aula: fixe os módulos em 3 e 4, gire um deles de 0° a 180° e anote a resultante a cada 30°.",
 ),
 PLANO_B="Desenhe no quadro os três casos de soma (Quadro) e faça o problema do barco atravessando o rio com setas.",
 SAIDA="\"Duas forças de 5 N e 12 N perpendiculares. Qual a resultante?\" (13 N.)",
)

D_CURVA = d('0 0 330 100', p('M40 90A90 90 0 0 1 220 90', 2) + c(130, 90, 3, '', '#111') + s(66, 27, 120, 0, 2) + t(98, 12, 'v (tangente)', 'end', 10)
    + s(66, 27, 95, 57, 2) + t(100, 52, 'acp', 'start', 10) + t(275, 40, 'acp = v² / R', 'middle', 12) + t(275, 60, 'aponta para', 'middle', 10) + t(275, 74, 'o centro', 'middle', 10), 330)

GUIAS['velocidade-aceleracao-vetoriais'] = dict(
 OBJETIVO="Diferenciar velocidade média escalar e vetorial, reconhecer a velocidade tangente à trajetória e calcular a aceleração centrípeta.",
 PRE_REQUISITOS="Vetores; velocidade média.",
 QUADROS=[("Quadro 1 · Velocidade e aceleração vetoriais", r"""
## Velocidade média: escalar × vetorial

- **Escalar:** $v_m = \dfrac{d}{\Delta t}$ (distância percorrida ÷ tempo).
- **Vetorial:** $\vec v_m = \dfrac{\Delta \vec r}{\Delta t}$ (vetor deslocamento ÷ tempo): só importam o início e o fim.
- Numa volta completa, o deslocamento é zero, então $\vec v_m = \vec 0$, mesmo andando rápido.

**Exemplo.** Andar 30 m para leste e 40 m para norte em 50 s: escalar $= 70/50 = 1{,}4$ m/s; vetorial: $|\Delta \vec r| = 50$ m, $|\vec v_m| = 1{,}0$ m/s.

## Velocidade numa curva
""" + D_CURVA + r"""
- A velocidade é sempre **tangente** à trajetória (se o barbante da funda soltar, a pedra sai pela tangente).

## Aceleração vetorial

A aceleração aparece sempre que o **vetor** velocidade muda:

- Muda o **módulo** (acelerar ou frear): aceleração **tangencial**.
- Muda a **direção** (fazer curva): aceleração **centrípeta**, apontando para o **centro** da curva.

$$a_{cp} = \frac{v^2}{R}$$

- $v$: módulo da velocidade (m/s); $R$: raio da curva (m).

**Exemplo.** Curva de raio 40 m a 20 m/s: $a_{cp} = 400/40 = 10$ m/s².

**Atenção:** um carro fazendo curva com o velocímetro parado **tem** aceleração · dobrar a velocidade quadruplica a aceleração centrípeta.
""")],
 DUVIDAS=[
  ("Se o velocímetro não muda, como pode haver aceleração?", "Porque a direção da velocidade está mudando, e velocidade é vetor. Essa é a aceleração centrípeta."),
  ("Para onde vai uma pedra solta de uma funda girando?", "Pela tangente, na direção que a velocidade tinha no instante em que foi solta, não para fora em linha radial."),
  ("A velocidade média vetorial pode ser zero com o carro andando?", "Sim, se ele voltar ao ponto de partida: o deslocamento é zero."),
  ("Por que as curvas fechadas exigem velocidade baixa?", "Com raio pequeno, $v^2/R$ fica grande; é preciso força grande para fazer a curva, e o atrito dos pneus tem limite."),
  ("A aceleração centrípeta é a mesma coisa que força centrífuga?", "Não. A aceleração centrípeta aponta para dentro. A sensação de ser jogado para fora é a inércia do seu corpo querendo seguir em linha reta."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma pessoa dá meia volta numa praça circular de raio 20 m em 30 s. Qual o módulo da velocidade média vetorial? (Use π ≈ 3,14.)",
   "Deslocamento = diâmetro = 40 m: $|\\vec v_m| = 40/30 \\approx 1{,}3$ m/s. A escalar: $\\pi \\cdot 20/30 \\approx 2{,}1$ m/s."),
  ("Um carro faz uma rotatória de raio 20 m a 10 m/s. Qual a aceleração centrípeta?",
   "$a_{cp} = 10^2/20 = 5$ m/s²."),
 ],
 EXPERIMENTO=dict(
  titulo="Para onde a bolinha escapa?",
  tempo="1 período em grupos de 4",
  pergunta="Quando uma bolinha que gira em círculo deixa de ser guiada, em que direção ela sai?",
  hipoteses="- \"Sai para fora, afastando-se do centro.\"\n- \"Continua fazendo curva.\"\n- \"Sai pela tangente.\"",
  materiais="Prato descartável de papel (ou tampa de pizza) cortado em meia-lua ou com um trecho removido, bolinha de gude, folha de papel grande, caneta, régua.",
  seguranca="Atividade segura. Faça no chão ou numa mesa com borda.",
  procedimento="1. Corte cerca de 1/4 da borda do prato.\n2. Apoie o prato sobre a folha e role a bolinha encostada na borda interna, dando voltas.\n3. Quando ela chegar ao trecho cortado, sai do prato: marque na folha o caminho que ela fez.\n4. Desenhe o círculo do prato e a reta tangente no ponto de saída. Compare.\n5. Repita girando o prato para mudar o ponto de saída.",
  tabela=(["Tentativa", "A bolinha saiu pela tangente? (s/n)", "Desvio aproximado (°)"], 5),
  analise="1. O caminho da bolinha foi reto ou curvo depois de sair?\n2. Coincidiu com a tangente ou com a linha que sai do centro?\n3. Que força fazia a bolinha curvar enquanto estava no prato? Para onde ela apontava?\n4. Por que, ao fazer uma curva de carro, parecemos ser jogados para fora?",
  esperado="A bolinha sai em linha reta, praticamente pela tangente. Enquanto está no prato, a borda empurra para o centro (força centrípeta). A sensação de \"ser jogado para fora\" é a inércia.",
  retomada="- Velocidade **tangente** à trajetória.\n- Aceleração **centrípeta** aponta para o centro.\n- Inércia (prepara as leis de Newton).",
  sem_laboratorio="Use a simulação de movimento circular da aula: veja as setas de velocidade e aceleração, varie v e R e anote $a_{cp}$.",
 ),
 PLANO_B="Desenhe a curva com as setas (Quadro) e resolva o exemplo da caminhada em L calculando as duas velocidades médias.",
 SAIDA="\"Numa curva com velocidade constante há aceleração? Para onde ela aponta?\" (Sim, centrípeta, para o centro da curva.)",
)

D_LANC = d('0 0 330 110', l(10, 30, 60, 30, 3) + l(60, 30, 60, 100, 2) + p('M60 30Q140 30 180 100', 2, 'none', '5 4') + ''.join(c(60 + 30 * k, 30 + 7 * k * k, 4) for k in range(4))
    + s(60, 22, 100, 22, 1.5) + t(80, 15, 'vₓ constante', tam=9) + l(5, 100, 320, 100, 1.5) + t(120, 108, 'alcance', tam=9)
    + p('M200 100Q255 0 310 100', 2, 'none', '5 4') + s(200, 100, 225, 70, 1.5) + t(255, 40, 'no alto: só vₓ', tam=9), 330)

GUIAS['lancamentos'] = dict(
 OBJETIVO="Analisar lançamentos horizontais e oblíquos pela independência dos movimentos: MU na horizontal e queda livre na vertical.",
 PRE_REQUISITOS="MU, queda livre e decomposição de vetores.",
 QUADROS=[("Quadro 1 · Lançamentos", r"""
## Princípio da independência

Sem resistência do ar, o movimento do projétil é a **soma de dois movimentos independentes**:

- **Horizontal:** MU ($v_x$ constante).
- **Vertical:** queda livre ($g = 10$ m/s², para baixo).
- O **tempo** é o mesmo para os dois.
""" + D_LANC + r"""
## Lançamento horizontal

$$x = v_0\,t \qquad y = \frac{g\,t^2}{2}$$

- $x$: distância horizontal (m); $y$: queda (m); $v_0$: velocidade horizontal inicial (m/s).
- O tempo de queda depende **só da altura**: uma bola lançada e outra solta da mesma altura chegam juntas ao chão.

**Exemplo.** Bola sai de uma mesa de 1,25 m a 2,0 m/s: $1{,}25 = 5t^2 \Rightarrow t = 0{,}5$ s; $x = 2{,}0 \cdot 0{,}5 = 1{,}0$ m.

## Lançamento oblíquo

$$v_x = v_0 \cos\theta \ (\text{constante}) \qquad v_{y0} = v_0\,\text{sen}\,\theta$$

- Na vertical, $v_y$ perde 10 m/s a cada segundo.
- No ponto mais alto, $v_y = 0$ e sobra só $v_x$.
- Tempo de subida: $t_s = v_{y0}/g$. Altura máxima: $h = v_{y0}^2/(2g)$. Alcance (mesmo nível): $A = v_x \cdot 2t_s$.
- Saindo e chegando no mesmo nível, o **maior alcance** é a **45°**.

**Atenção:** a velocidade no ponto mais alto **não** é zero (sobra $v_x$) · não use $v_0$ inteiro na vertical: use a componente.
""")],
 DUVIDAS=[
  ("A bola chutada para frente demora mais para cair que a solta?", "Não. Da mesma altura, as duas chegam juntas: o movimento horizontal não interfere no vertical."),
  ("No ponto mais alto a bola para?", "Só a parte vertical da velocidade é zero; a horizontal continua. Por isso a bola segue em frente."),
  ("Por que 45° dá o maior alcance?", "É o equilíbrio entre ficar mais tempo no ar (ângulos altos) e andar mais rápido na horizontal (ângulos baixos). Isso vale sem ar e com saída e chegada no mesmo nível."),
  ("Ângulos de 30° e 60° dão o mesmo alcance?", "Sim, ângulos complementares dão o mesmo alcance (sem ar), mas o de 60° sobe mais e demora mais."),
  ("Na vida real a trajetória é uma parábola perfeita?", "Não exatamente: a resistência do ar encurta o alcance, principalmente em bolas leves e rápidas."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma pedra é lançada horizontalmente a 15 m/s do alto de um prédio de 20 m. Quanto tempo leva e a que distância cai?",
   "$20 = 5t^2 \\Rightarrow t = 2{,}0$ s; $x = 15 \\cdot 2{,}0 = 30$ m. Chega com $v_y = 20$ m/s."),
  ("Uma bola é lançada a 10 m/s, 45° acima do chão. Calcule a altura máxima e o alcance ($\\cos 45° = \\text{sen}\\,45° \\approx 0{,}71$).",
   "$v_x = v_{y0} \\approx 7{,}1$ m/s. $t_s \\approx 0{,}71$ s; $h = 7{,}1^2/20 \\approx 2{,}5$ m; $A = 7{,}1 \\cdot 1{,}42 \\approx 10$ m."),
 ],
 EXPERIMENTO=dict(
  titulo="Prever onde a bolinha cai",
  tempo="1 período em grupos de 4",
  pergunta="Sabendo a altura da mesa e a velocidade da bolinha, dá para prever onde ela vai cair?",
  hipoteses="- \"Ela cai logo abaixo da borda.\"\n- \"Quanto mais rápida, mais tempo demora para cair.\"\n- \"Dá para acertar o alvo com a conta.\"",
  materiais="Rampa (calha ou régua com canaleta) apoiada na mesa, bolinha de gude, fita crepe, trena, cronômetro, papel com papel-carbono (ou farinha numa bandeja) para marcar a queda, um copo como alvo.",
  seguranca="Atividade segura. Bandeja ou caixa para segurar a bolinha.",
  procedimento="1. Solte a bolinha sempre do mesmo ponto da rampa; ela rola na mesa e sai pela borda.\n2. Meça a velocidade na mesa: tempo para percorrer os últimos 50 cm antes da borda.\n3. Meça a altura da mesa e calcule o tempo de queda e o alcance $x = v_0 t$.\n4. Coloque o copo no ponto previsto e solte a bolinha. Marque onde caiu (média de 3).\n5. Repita soltando de outro ponto da rampa.",
  tabela=(["Soltura", "v₀ (m/s)", "h (m)", "t queda (s)", "x previsto (m)", "x medido (m)"], 4),
  analise="1. Qual o erro entre previsto e medido?\n2. Dobrando v₀, o alcance dobrou? E o tempo de queda mudou?\n3. Quais as fontes de erro (cronometragem, rolamento, ar)?\n4. Desenhe a trajetória com as posições a cada 0,1 s.",
  esperado="Para mesas de 0,75 m, o tempo de queda é cerca de 0,39 s, independentemente da velocidade; o alcance é proporcional a v₀. O erro costuma ficar entre 5 e 15%, principalmente pela cronometragem.",
  retomada="- **Independência** dos movimentos.\n- Tempo de queda depende **só da altura**.\n- Previsão e teste com margem de erro.",
  sem_laboratorio="Use a simulação de lançamentos da aula: dispare com ângulos de 15° a 75° (de 15 em 15) e anote o alcance; confira os pares de mesmo alcance e o máximo a 45°.",
 ),
 PLANO_B="Faça a demonstração de soltar uma moeda e empurrar outra da borda da mesa ao mesmo tempo (o som das duas caindo junto). Desenhe as trajetórias (Quadro).",
 SAIDA="\"Uma bola é solta e outra é lançada horizontalmente da mesma altura, ao mesmo tempo. Qual chega primeiro?\" (Chegam juntas.)",
)

# ======================================================================= Dinâmica
D_BLOCO = d('0 0 330 90', l(20, 70, 310, 70, 2) + p('M130 40h60v30h-60z', 2) + s(190, 55, 250, 55, 2.5) + t(255, 50, 'F = 60 N', 'start', 10) + s(130, 55, 90, 55, 2) + t(85, 50, 'atrito 20 N', 'end', 10)
    + t(160, 60, '20 kg', tam=10) + t(165, 88, 'F_R = 40 N → a = 2 m/s²', tam=10), 330)

GUIAS['forca-leis-newton-parte-1'] = dict(
 OBJETIVO="Entender força como interação, calcular a força resultante e aplicar a 1ª lei (inércia) e a 2ª lei ($F_R = ma$).",
 PRE_REQUISITOS="Vetores (soma de forças); aceleração.",
 QUADROS=[("Quadro 1 · Força, inércia e F = ma", r"""
## Força

**Força:** interação entre dois corpos, que pode mudar o movimento ou deformar. É **vetor** (módulo, direção, sentido). Unidade: **newton (N)**.

- De contato: empurrão, atrito, normal, tração. De campo (a distância): peso, força magnética, elétrica.
- **Força resultante** $\vec F_R$: soma **vetorial** de todas as forças no corpo.

## 1ª lei de Newton (inércia)

Se $F_R = 0$, o corpo **mantém** o que estava fazendo:

- parado → continua **parado**;
- em movimento → segue em **linha reta com velocidade constante** (MU).

**Inércia:** tendência de manter o estado de movimento. Quanto **maior a massa**, maior a inércia.

**Exemplo.** No ônibus que freia, você continua indo para frente: nenhuma força te "joga", o ônibus é que para.

## 2ª lei de Newton (princípio fundamental)

$$F_R = m\,a$$

- $F_R$: força resultante (N); $m$: massa (kg); $a$: aceleração (m/s²). $1\ \text{N} = 1\ \text{kg}\cdot\text{m/s}^2$.
- A aceleração tem **a direção e o sentido da resultante**.
""" + D_BLOCO + r"""
**Exemplo.** Carrinho de 20 kg empurrado com 60 N, com atrito de 20 N: $F_R = 60 - 20 = 40$ N; $a = 40/20 = 2{,}0$ m/s².

**Atenção:** movimento **não** precisa de força para continuar; precisa de força para **mudar** · velocidade constante significa $F_R = 0$, não "força zero em tudo".
""")],
 DUVIDAS=[
  ("Se eu paro de empurrar, o carrinho para. Então precisa de força para andar?", "Ele para por causa do atrito. Sem atrito (como num disco de hóquei no gelo), continuaria andando: a força é necessária para mudar o movimento."),
  ("No ônibus que freia, que força me joga para frente?", "Nenhuma. Seu corpo tende a continuar com a velocidade que tinha (inércia); quem muda de velocidade é o ônibus."),
  ("Um carro a 100 km/h constantes tem força resultante?", "Não. Velocidade constante em linha reta significa $F_R = 0$: a força do motor equilibra atrito e resistência do ar."),
  ("Massa e peso são a mesma coisa?", "Não. Massa (kg) mede a inércia; peso (N) é a força com que a Terra puxa o corpo. Veremos isso na próxima aula."),
  ("Se a força dobra, a velocidade dobra?", "Não: a aceleração dobra. A velocidade depende de quanto tempo a força age."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um carro de 1 000 kg vai de 0 a 20 m/s em 10 s. Qual a força resultante média sobre ele?",
   "$a = 20/10 = 2{,}0$ m/s²; $F_R = 1\\,000 \\cdot 2{,}0 = 2\\,000$ N."),
  ("Uma caixa de 5,0 kg é puxada com 30 N e o atrito vale 10 N. Qual a aceleração?",
   "$F_R = 30 - 10 = 20$ N; $a = 20/5{,}0 = 4{,}0$ m/s², no sentido da força de 30 N."),
 ],
 EXPERIMENTO=dict(
  titulo="Elástico e carrinho: força, massa e aceleração",
  tempo="1 período em grupos de 4",
  pergunta="Puxando um carrinho sempre com a mesma força, como a aceleração muda quando aumentamos a massa?",
  hipoteses="- \"A massa não importa, só a força.\"\n- \"Dobrando a massa, a aceleração cai à metade.\"\n- \"Carrinho mais pesado anda mais rápido porque tem mais impulso.\"",
  materiais="Carrinho de brinquedo (ou caixa de sapato com lápis roliços como rodas), elástico de dinheiro, régua, garrafinhas de água de 200 g como carga, fita crepe, cronômetro; para inércia: copo, cartão e moeda.",
  seguranca="Atividade segura. Elástico esticado sempre longe do rosto.",
  procedimento="1. Demonstração rápida de inércia: moeda sobre um cartão em cima do copo; puxe o cartão rápido e veja a moeda cair no copo.\n2. Prenda o elástico no carrinho e puxe mantendo sempre o mesmo esticamento (por exemplo 5 cm, medido com a régua presa à mão).\n3. Meça o tempo para percorrer 1,0 m a partir do repouso. Calcule $a = 2d/t^2$.\n4. Repita com 1, 2 e 3 garrafinhas no carrinho.",
  tabela=(["Massa total (kg)", "t para 1,0 m (s)", "a = 2d/t² (m/s²)", "m · a"], 4),
  analise="1. Como a aceleração mudou com a massa?\n2. O produto m·a ficou aproximadamente constante? O que ele representa?\n3. Por que é importante manter o elástico sempre com o mesmo esticamento?\n4. Explique o truque da moeda com a 1ª lei.",
  esperado="Com mais massa, a aceleração diminui; o produto m·a fica aproximadamente constante (é a força resultante, igual em todos os casos, se o atrito for pequeno). A moeda cai no copo porque, por inércia, fica onde estava.",
  retomada="- **1ª lei:** inércia.\n- **2ª lei:** $a = F_R/m$.\n- Controle de variáveis (mesma força).",
  sem_laboratorio="Use a simulação de forças da aula: aplique a mesma força a massas diferentes e registre a aceleração; depois mantenha a massa e dobre a força.",
 ),
 PLANO_B="Faça a demonstração da moeda no copo e desenhe o bloco com as forças (Quadro), resolvendo o exemplo do carrinho.",
 SAIDA="\"Um corpo de 4 kg recebe uma força resultante de 12 N. Qual a aceleração?\" (3 m/s².)",
)

D_ACAO = d('0 0 330 90', p('M40 30h40v40H40z', 2) + t(60, 55, 'A', tam=12) + p('M80 30h40v40H80z', 2) + t(100, 55, 'B', tam=12) + s(100, 20, 140, 20, 2) + t(145, 24, 'A em B', 'start', 10) + s(60, 82, 20, 82, 2) + t(70, 86, 'B em A', 'start', 10)
    + l(200, 75, 320, 75, 2) + c(250, 40, 10) + s(250, 75, 225, 75, 2.5) + t(205, 88, 'pé empurra chão', 'start', 9) + s(255, 68, 290, 68, 2.5) + t(255, 60, 'chão empurra pé', 'start', 9), 330)

GUIAS['forca-leis-newton-parte-2'] = dict(
 OBJETIVO="Aplicar a 3ª lei de Newton (ação e reação), identificar pares de forças em corpos diferentes e combinar a 3ª lei com a 2ª.",
 PRE_REQUISITOS="1ª e 2ª leis de Newton.",
 QUADROS=[("Quadro 1 · Ação e reação", r"""
## 3ª lei de Newton

Se o corpo A faz uma força em B, então B faz uma força em A:
""" + D_ACAO + r"""
$$\vec F_{A \to B} = -\,\vec F_{B \to A}$$

- mesmo **módulo** e mesma **direção**;
- **sentidos opostos**;
- **mesma natureza** (as duas de contato, ou as duas gravitacionais...);
- agem em **corpos diferentes**, por isso **não se anulam**.

## Pares de ação e reação

- Andar: o pé empurra o chão **para trás**; o chão empurra o pé **para frente**.
- Foguete: empurra os gases para baixo; os gases empurram o foguete para cima (funciona até no vácuo).
- Nadar: a mão empurra a água para trás; a água empurra o nadador para frente.
- A Terra puxa você (seu peso); você puxa a Terra com força de mesmo valor.

## Com a 2ª lei

As **forças** são iguais, mas as **acelerações** dependem das massas: $a = F/m$.

**Exemplo.** Patinadores de 50 kg e 75 kg se empurram com 150 N: $a_1 = 150/50 = 3{,}0$ m/s²; $a_2 = 150/75 = 2{,}0$ m/s², em sentidos opostos.

**Atenção:** peso e normal de um livro na mesa **não** são par de ação e reação (agem no mesmo corpo) · "ação" e "reação" acontecem ao mesmo tempo; nenhuma vem antes.
""")],
 DUVIDAS=[
  ("Se as forças são iguais e opostas, por que o cavalo consegue puxar a carroça?", "Porque as duas forças agem em corpos diferentes. Para saber se a carroça anda, olhe só as forças na carroça: a do cavalo é maior que o atrito sobre ela."),
  ("Numa batida entre um caminhão e um carro, quem faz mais força?", "Os dois fazem forças de mesmo valor. O carro sofre mais porque tem menos massa: aceleração (e estrago) maior."),
  ("Se a Terra me puxa e eu puxo a Terra, por que ela não se move?", "Move, mas a massa dela é imensa: a aceleração é tão pequena que não dá para perceber."),
  ("Peso e normal são ação e reação?", "Não. Estão no mesmo corpo. A reação do peso está na Terra (você puxa a Terra); a reação da normal está na mesa (você empurra a mesa)."),
  ("Como o foguete anda no espaço, se não tem ar para empurrar?", "Ele empurra os próprios gases para trás; os gases empurram o foguete para frente. Não precisa de ar."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma pessoa de 60 kg, num bote parado, empurra o cais com 120 N. Qual a aceleração dela (com o bote de massa desprezível)?",
   "O cais empurra a pessoa com 120 N (reação): $a = 120/60 = 2{,}0$ m/s², afastando-se do cais."),
  ("Uma bola de 0,5 kg cai e a Terra a puxa com 5 N. Com que força a bola puxa a Terra? E a aceleração da Terra ($6 \\times 10^{24}$ kg)?",
   "Também 5 N, para cima. $a = 5/(6 \\times 10^{24}) \\approx 8 \\times 10^{-25}$ m/s², imperceptível."),
 ],
 EXPERIMENTO=dict(
  titulo="O balão-foguete",
  tempo="1 período em grupos de 4",
  pergunta="O que faz o balão andar? O ar que sai empurra o ar de fora? Como mudar a distância percorrida?",
  hipoteses="- \"O balão anda porque o ar que sai empurra o ar da sala.\"\n- \"Mais ar dentro, mais longe ele vai.\"\n- \"A força no balão é para o mesmo lado que o ar sai.\"",
  materiais="Balões de festa, barbante liso de 5 m, canudo, fita adesiva, trena, 2 cadeiras.",
  seguranca="Atividade segura. Cuidado com o barbante esticado na altura das pessoas.",
  procedimento="1. Passe o barbante pelo canudo e estique-o entre duas cadeiras.\n2. Encha o balão, segure a boca, prenda-o ao canudo com fita e solte.\n3. Meça a distância percorrida.\n4. Repita enchendo o balão com 10, 15 e 20 sopros (ou medindo o diâmetro do balão). Faça 2 tentativas por enchimento.\n5. Desenhe as forças: do balão no ar que sai e do ar que sai no balão.",
  tabela=(["Enchimento (nº de sopros)", "Distância 1 (m)", "Distância 2 (m)", "Média (m)"], 3),
  analise="1. Em que sentido o ar sai? E em que sentido o balão se move?\n2. Identifique o par de ação e reação.\n3. Como a quantidade de ar influenciou a distância?\n4. O balão funcionaria no vácuo? Por quê?",
  esperado="O balão anda no sentido oposto ao do ar que sai. O par é: balão empurra o ar para trás, ar empurra o balão para frente. Mais ar dá mais tempo de empurrão e maior distância. Funcionaria no vácuo: não depende do ar de fora (é o princípio do foguete).",
  retomada="- **3ª lei:** forças em corpos diferentes.\n- Propulsão de foguetes.\n- Combinação com a 2ª lei.",
  sem_laboratorio="Use a simulação de ação e reação da aula: varie as massas dos patinadores, mantenha a força e compare as acelerações.",
 ),
 PLANO_B="Peça a dois alunos em cadeiras de rodinha (ou de skate, com cuidado) que se empurrem; desenhe os pares de forças do Quadro.",
 SAIDA="\"Quando você anda, quem empurra você para frente?\" (O chão, como reação ao pé que empurra o chão para trás.)",
)

D_FORCAS = d('0 0 330 100', l(20, 70, 140, 70, 2) + p('M55 40h50v30H55z', 2) + s(80, 55, 80, 95, 2) + t(88, 95, 'P', 'start', 11) + s(80, 55, 80, 15, 2) + t(88, 20, 'N', 'start', 11)
    + l(200, 10, 260, 10, 3) + p('M230 10v6' + ''.join(f'l{(-8 if k % 2 == 0 else 8)} 6' for k in range(8)) + 'v6', 1.8) + p('M218 70h24v18h-24z', 2) + t(255, 60, 'F = k·x', 'start', 11) + l(208, 22, 208, 70, 1, '3 3') + t(203, 48, 'x', 'end', 10), 330)

GUIAS['peso-normal-elastica'] = dict(
 OBJETIVO="Calcular peso, diferenciar massa de peso, identificar a força normal e aplicar a lei de Hooke.",
 PRE_REQUISITOS="2ª e 3ª leis de Newton.",
 QUADROS=[("Quadro 1 · Peso, normal e força elástica", r"""
## Peso

Força com que o planeta atrai o corpo, apontando para o centro do planeta (para baixo).

$$P = m\,g$$

- $P$: peso (N); $m$: massa (kg); $g$: aceleração da gravidade. Terra: $g \approx 10$ m/s²; Lua: $g \approx 1{,}6$ m/s².
- **Massa** (kg) é a quantidade de inércia: **não muda** de lugar para lugar. **Peso** (N) **muda**.
- A balança de banheiro mostra "kg", mas na verdade mede a força com que você a empurra.

## Normal
""" + D_FORCAS + r"""
Força que a superfície de apoio faz no corpo, **perpendicular** à superfície.

- Livro parado na mesa: $N = P$, porque a resultante é zero.
- Peso e normal **não** são ação e reação (agem no mesmo corpo).
- Em rampas, ou com outras forças empurrando, $N$ pode ser diferente de $P$.

## Força elástica (lei de Hooke)

$$F_{el} = k\,x$$

- $k$: constante elástica da mola (N/m), mede a "dureza" da mola; $x$: deformação (m), quanto esticou ou comprimiu.
- Gráfico $F \times x$: reta pela origem; a inclinação é $k$.
- **Dinamômetro:** mede forças pela deformação de uma mola.

**Exemplo.** Mola de 200 N/m segura um saco de 1,5 kg: $P = 15$ N; $x = 15/200 = 0{,}075$ m $= 7{,}5$ cm.

**Atenção:** "peso 60 kg" é linguagem do dia a dia; na Física, a massa é 60 kg e o peso é 600 N · use $x$ em **metros**.
""")],
 DUVIDAS=[
  ("Na Lua eu ficaria mais leve?", "Seu peso seria cerca de 6 vezes menor, mas sua massa continuaria a mesma: seria tão difícil empurrar você para os lados quanto aqui."),
  ("A balança mede massa ou peso?", "Ela mede a força de compressão (que, parado, é igual ao peso) e converte para kg usando g da Terra. Na Lua, marcaria um valor menor."),
  ("A normal é sempre igual ao peso?", "Não. Numa rampa, num elevador acelerando ou quando alguém empurra o corpo contra a mesa, a normal muda."),
  ("Se eu esticar a mola o dobro, a força dobra?", "Sim, enquanto a mola não for deformada demais (limite elástico). Passando disso, ela não volta ao normal."),
  ("Astronauta na estação espacial não tem peso?", "Tem, a gravidade lá ainda é cerca de 90% da daqui. Ele flutua porque está em queda livre junto com a estação, em órbita."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um astronauta tem 80 kg. Quanto é o peso dele na Terra e na Lua? E a massa na Lua?",
   "Terra: $80 \\cdot 10 = 800$ N; Lua: $80 \\cdot 1{,}6 = 128$ N; a massa continua 80 kg."),
  ("Uma mola estica 4,0 cm com 2,0 N. Qual o k? Quanto esticará com 5,0 N?",
   "$k = 2{,}0/0{,}040 = 50$ N/m; $x = 5{,}0/50 = 0{,}10$ m $= 10$ cm."),
 ],
 EXPERIMENTO=dict(
  titulo="Construindo e calibrando um dinamômetro",
  tempo="1 período em grupos de 4",
  pergunta="A deformação de uma mola (ou elástico) é proporcional à força? Dá para usá-la para medir o peso de objetos?",
  hipoteses="- \"Dobrando a carga, a mola estica o dobro.\"\n- \"Elástico e mola se comportam igual.\"\n- \"Funciona para qualquer carga.\"",
  materiais="Mola de caderno espiral ou de caneta (ou elástico de dinheiro), saquinhos plásticos, moedas ou pacotes de massa conhecida (por exemplo saquinhos de 50 g de arroz pesados na balança de cozinha), régua, fita, suporte (lápis entre duas carteiras).",
  seguranca="Atividade segura. Não estique além do ponto em que a mola fica deformada.",
  procedimento="1. Pendure a mola no suporte e meça o comprimento sem carga.\n2. Acrescente cargas de 50 em 50 g e meça o comprimento a cada vez. Calcule a deformação x e a força F = mg.\n3. Faça o gráfico F × x e encontre k.\n4. Pendure um objeto desconhecido (estojo, chaveiro), meça x e calcule seu peso. Confira na balança.\n5. Repita com um elástico e compare.",
  tabela=(["m (kg)", "F = mg (N)", "Comprimento (cm)", "x (m)", "F/x (N/m)"], 6),
  analise="1. O gráfico da mola é uma reta pela origem? E o do elástico?\n2. Qual o valor de k?\n3. Qual o erro ao medir o objeto desconhecido?\n4. O que aconteceria se você pendurasse uma carga muito grande?",
  esperado="A mola dá uma reta pela origem (Hooke) e mede o objeto desconhecido com erro de cerca de 10%. O elástico costuma se afastar da reta em cargas maiores. Carga excessiva deforma a mola permanentemente (limite elástico).",
  retomada="- **Lei de Hooke** e constante elástica.\n- **Peso** = massa × g.\n- Calibração de instrumentos.",
  sem_laboratorio="Use a simulação de molas da aula: pendure massas, registre x e faça o gráfico F × x para duas molas diferentes.",
 ),
 PLANO_B="Desenhe o bloco com peso e normal e a mola com a carga (Quadro); faça a turma calcular o próprio peso na Lua a partir de uma massa inventada.",
 SAIDA="\"Massa e peso: qual muda se você for para a Lua?\" (Só o peso.)",
)

D_ATR = d('0 0 330 95', eixos(30, 10, 140, 65, 'F aplicada', 'Fat') + p('M30 75L95 25L102 38H170', 2.5) + t(60, 22, 'estático', 'middle', 9) + t(140, 32, 'cinético', 'middle', 9) + l(95, 25, 95, 75, 1, '3 3') + t(95, 88, 'começa a deslizar', 'middle', 8)
    + l(210, 70, 320, 70, 2) + p('M240 40h50v30h-50z', 2) + s(290, 55, 320, 55, 2) + t(315, 48, 'F', 'start', 10) + s(240, 70, 215, 70, 2.5) + t(220, 85, 'Fat', 'middle', 10), 330)

GUIAS['forca-atrito'] = dict(
 OBJETIVO="Diferenciar atrito estático e cinético, calcular o atrito máximo e o cinético com $\\mu N$ e reconhecer situações em que o atrito é útil.",
 PRE_REQUISITOS="Força normal; 2ª lei de Newton.",
 QUADROS=[("Quadro 1 · Força de atrito", r"""
## Força de atrito

Força de contato **paralela** à superfície, **contrária ao deslizamento** (ou à tendência de deslizar). Vem das irregularidades e da adesão entre as superfícies.

Depende de dois fatores:

- dos **materiais** em contato: coeficiente de atrito $\mu$ (sem unidade);
- da força **normal** $N$ (quanto uma superfície aperta a outra).
""" + D_ATR + r"""
## Atrito estático (corpo parado)

$$0 \le F_{at} \le \mu_e\,N$$

- Vale **o necessário** para equilibrar a força aplicada, até um valor máximo $\mu_e N$.
- Passou desse máximo, o corpo começa a deslizar.

## Atrito cinético (corpo deslizando)

$$F_{at} = \mu_c\,N \qquad (\mu_c < \mu_e)$$

- É praticamente constante. Por isso é mais fácil **manter** algo deslizando do que **começar** a mover.

## Exemplo

Caixa de 40 kg no chão ($N = 400$ N), $\mu_e = 0{,}5$ e $\mu_c = 0{,}3$:

- Para começar a mover: $F > 0{,}5 \cdot 400 = 200$ N.
- Deslizando: $F_{at} = 0{,}3 \cdot 400 = 120$ N.
- Empurrando com 150 N, parada: atrito de 150 N (não 200 N!).

## Atrito útil

Andar, frear, pneus com sulcos, segurar objetos, escrever com lápis. Sem atrito, nada disso seria possível.

**Atenção:** atrito nem sempre é contra o movimento do corpo: ao andar, o atrito no pé aponta **para frente** · o atrito estático não é sempre $\mu_e N$.
""")],
 DUVIDAS=[
  ("O atrito estático é sempre μN?", "Não. μN é o máximo. Se você empurra com 10 N e a caixa não se move, o atrito vale 10 N."),
  ("Por que é mais difícil começar a empurrar do que manter?", "Porque o coeficiente estático é maior que o cinético: as superfícies paradas \"encaixam\" melhor."),
  ("Pneu careca é perigoso por quê?", "Em pista molhada, os sulcos escoam a água. Sem eles, forma-se uma película de água e o atrito cai muito (aquaplanagem)."),
  ("O atrito depende da área de contato?", "No modelo simples, não: depende dos materiais e da normal. Na prática, há pequenas variações."),
  ("O atrito é sempre ruim?", "Não. Sem atrito não conseguiríamos andar, frear ou segurar objetos. Ele é ruim quando desgasta peças e gasta energia."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um livro de 2,0 kg está sobre a mesa ($\\mu_e = 0{,}4$). Qual o atrito máximo? Se você empurra com 5,0 N, quanto vale o atrito?",
   "$N = 20$ N; máximo: $0{,}4 \\cdot 20 = 8{,}0$ N. Com 5,0 N o livro não se move e o atrito vale 5,0 N."),
  ("Uma caixa de 50 kg ($\\mu_c = 0{,}2$) é puxada no chão. Que força a mantém em velocidade constante? E com 150 N, qual a aceleração?",
   "$F_{at} = 0{,}2 \\cdot 500 = 100$ N: velocidade constante com 100 N. Com 150 N: $a = (150 - 100)/50 = 1{,}0$ m/s²."),
 ],
 EXPERIMENTO=dict(
  titulo="Do que depende o atrito?",
  tempo="1 período em grupos de 4",
  pergunta="O atrito depende do peso? Do tipo de superfície? Da área de contato?",
  hipoteses="- \"Mais peso, mais atrito.\"\n- \"Área maior, mais atrito.\"\n- \"Para começar a mover precisa de mais força.\"",
  materiais="Caixa de leite ou estojo com carga (livros pequenos ou pacotes), dinamômetro caseiro (mola calibrada) ou elástico com régua, lixa, folha de papel, tecido, fita.",
  seguranca="Atividade segura.",
  procedimento="1. Puxe a caixa devagar com o dinamômetro na mesa e anote a força no instante em que ela começa a deslizar (estático máximo) e a força para mantê-la deslizando devagar (cinético).\n2. Repita colocando 1 e 2 cargas iguais dentro (mais peso).\n3. Troque a superfície (lixa, papel, tecido) mantendo a carga.\n4. Deite a caixa de lado (área diferente) mantendo a carga.",
  tabela=(["Situação", "Peso (N)", "F para começar (N)", "F deslizando (N)", "μ = F/N"], 6),
  analise="1. Como o atrito mudou com o peso? Calcule μ em cada caso.\n2. Qual superfície tem maior atrito?\n3. A área de contato mudou muito o resultado?\n4. A força para começar foi maior que para manter? Por quê?",
  esperado="O atrito aumenta quase proporcionalmente ao peso (μ quase constante); muda bastante com a superfície; muda pouco com a área. A força para começar é maior que para manter (μe > μc).",
  retomada="- $F_{at} = \\mu N$ e dependência da **normal**.\n- **Estático × cinético.**\n- Teste de hipóteses do senso comum (área).",
  sem_laboratorio="Use a simulação de atrito da aula: aumente aos poucos a força aplicada e registre o atrito até o bloco deslizar; troque o material e repita.",
 ),
 PLANO_B="Desenhe o gráfico de atrito × força aplicada (Quadro) e faça a turma empurrar uma carteira sentindo a diferença entre começar e manter.",
 SAIDA="\"Uma caixa parada recebe um empurrão de 30 N e não se move. Quanto vale o atrito?\" (30 N.)",
)

D_ATW = d('0 0 330 110', c(80, 20, 12) + l(68, 20, 68, 70, 1.5) + l(92, 20, 92, 50, 1.5) + p('M58 70h20v20H58z', 2) + t(68, 84, '1', tam=10) + p('M82 50h20v30H82z', 2) + t(92, 69, '2', tam=10) + t(80, 106, 'Atwood', tam=10)
    + l(160, 60, 270, 60, 2) + p('M190 40h40v20h-40z', 2) + t(210, 54, 'm₁', tam=10) + l(230, 50, 270, 50, 1.5) + c(275, 55, 7) + l(282, 55, 282, 85, 1.5) + p('M272 85h20v20h-20z', 2) + t(282, 99, 'm₂', tam=10) + s(240, 42, 262, 42, 1.5) + t(250, 35, 'T', tam=10), 330)

GUIAS['aplicacoes-newton'] = dict(
 OBJETIVO="Resolver sistemas de corpos com as leis de Newton: blocos encostados, mesa com polia, máquina de Atwood e elevador.",
 PRE_REQUISITOS="Leis de Newton; peso, normal e atrito.",
 QUADROS=[("Quadro 1 · Aplicações das leis de Newton", r"""
## Método

1. **Isole** cada corpo e desenhe **todas** as forças nele.
2. Escolha o **sentido positivo** (o do movimento esperado).
3. Escreva $F_R = m\,a$ para **cada** corpo.
4. Corpos ligados por fio ou encostados têm a **mesma aceleração**. Fio ideal (leve, não estica): **mesma tração** $T$ nas pontas.
5. Resolva o sistema (somar as equações costuma eliminar $T$).

## Blocos encostados (sem atrito)

$$a = \frac{F}{m_A + m_B} \qquad F_{AB} = m_B\,a$$

## Mesa e polia (sem atrito)
""" + D_ATW + r"""
$$a = \frac{m_2\,g}{m_1 + m_2} \qquad T = m_1\,a$$

## Máquina de Atwood ($m_2 > m_1$)

$$P_2 - T = m_2\,a \qquad T - P_1 = m_1\,a \quad\Rightarrow\quad a = \frac{(m_2 - m_1)\,g}{m_1 + m_2}$$

**Exemplo.** 2 kg e 3 kg: $a = \dfrac{1 \cdot 10}{5} = 2{,}0$ m/s²; $T = 20 + 2 \cdot 2{,}0 = 24$ N.

## Elevador

Pessoa de massa $m$ sobre a balança: $N - P = m\,a$ (positivo para cima).

- Acelerando para cima: $N > P$ ("mais pesado"). Para baixo: $N < P$. Velocidade constante: $N = P$.

**Atenção:** a tração **não** é igual ao peso do bloco pendurado quando há aceleração · desenhe as forças **antes** de escrever qualquer conta.
""")],
 DUVIDAS=[
  ("A tração no fio é sempre o peso do bloco pendurado?", "Só se o sistema estiver parado ou em velocidade constante. Acelerando, a tração é menor que o peso do bloco que desce."),
  ("Por que os corpos ligados têm a mesma aceleração?", "Porque o fio não estica: se um anda 10 cm, o outro também anda 10 cm no mesmo tempo."),
  ("No elevador, meu peso muda?", "Não. Muda a normal (o que a balança marca). Seu peso continua sendo mg."),
  ("Para que serve a polia?", "Muda a direção da força do fio sem mudar seu valor (polia ideal)."),
  ("Por que somar as equações?", "Porque as trações aparecem com sinais opostos e se cancelam, sobrando só a aceleração."),
 ],
 EXEMPLOS_EXTRA=[
  ("Dois blocos encostados, de 3,0 kg e 2,0 kg, são empurrados por 20 N numa mesa sem atrito (força no de 3,0 kg). Calcule a aceleração e a força entre eles.",
   "$a = 20/5{,}0 = 4{,}0$ m/s²; o bloco de 2,0 kg recebe $F = 2{,}0 \\cdot 4{,}0 = 8{,}0$ N."),
  ("Uma pessoa de 60 kg está sobre uma balança num elevador que sobe acelerando a 2,0 m/s². Quanto a balança marca?",
   "$N - 600 = 60 \\cdot 2{,}0 \\Rightarrow N = 720$ N; a balança indica o equivalente a 72 kg."),
 ],
 EXPERIMENTO=dict(
  titulo="Máquina de Atwood de garrafinhas",
  tempo="1 período em grupos de 4",
  pergunta="Com duas cargas penduradas numa polia, como a aceleração depende da diferença entre as massas?",
  hipoteses="- \"Com massas iguais, o sistema não se move.\"\n- \"A aceleração depende só da diferença de massas.\"\n- \"O lado mais pesado cai em queda livre.\"",
  materiais="Carretel de linha ou roldana de varal fixada a um suporte alto (ou cabo de vassoura entre duas carteiras), barbante, 2 garrafinhas de 500 mL com água em volumes diferentes (balança de cozinha), trena, cronômetro.",
  seguranca="Prenda bem o suporte. Coloque um pano no chão sob a garrafa que desce.",
  procedimento="1. Passe o barbante pela polia e prenda uma garrafinha em cada ponta.\n2. Com massas iguais, empurre levemente: o que acontece?\n3. Deixe uma garrafa com 50 g a mais. Solte do repouso e meça o tempo para descer 1,0 m. Calcule $a = 2d/t^2$.\n4. Repita com diferenças de 100 g e 150 g (mantendo a massa total aproximadamente igual).\n5. Compare com $a = (m_2 - m_1)g/(m_1 + m_2)$.",
  tabela=(["m₁ (kg)", "m₂ (kg)", "t (s)", "a medida (m/s²)", "a prevista (m/s²)"], 4),
  analise="1. Com massas iguais, o sistema ficou parado ou em movimento constante?\n2. Dobrando a diferença de massas, a aceleração dobrou?\n3. A medida ficou maior ou menor que a prevista? Por quê (atrito da polia)?\n4. Por que a aceleração é bem menor que g?",
  esperado="Com massas iguais o sistema fica parado ou mantém o movimento (1ª lei). A aceleração cresce proporcionalmente à diferença de massas e fica um pouco abaixo da prevista por causa do atrito na polia. Ela é menor que g porque o peso extra precisa acelerar as duas massas.",
  retomada="- Isolar corpos e $F_R = ma$ em cada um.\n- **Tração** e aceleração comum.\n- Atwood: medir g \"em câmera lenta\".",
  sem_laboratorio="Use a simulação da máquina de Atwood da aula: varie as massas e registre a aceleração e a tração; confira que, com massas iguais, a tração é igual ao peso.",
 ),
 PLANO_B="Desenhe a máquina de Atwood e a mesa com polia (Quadro) e resolva o exemplo isolando cada bloco com cores diferentes de giz.",
 SAIDA="\"Num elevador que sobe com velocidade constante, a balança marca mais, menos ou o mesmo que parado?\" (O mesmo: N = P.)",
)

# ======================================================================= Energia e quantidade de movimento
D_TRAB = d('0 0 330 90', l(20, 70, 300, 70, 2) + p('M60 45h50v25H60z', 2) + s(110, 57, 170, 25, 2.5) + t(175, 22, 'F', 'start', 11) + l(110, 57, 175, 57, 1, '3 3') + p('M135 57A25 25 0 0 0 132 46', 1.5) + t(140, 53, 'θ', 'start', 10)
    + s(60, 82, 240, 82, 1.5) + t(150, 78, 'd', tam=10), 330)

GUIAS['trabalho'] = dict(
 OBJETIVO="Calcular o trabalho de uma força ($W = Fd\\cos\\theta$), interpretar seu sinal e usar a área do gráfico F × d.",
 PRE_REQUISITOS="Forças; decomposição de vetores.",
 QUADROS=[("Quadro 1 · Trabalho de uma força", r"""
## Trabalho

**Trabalho:** energia transferida por uma força quando o corpo se **desloca**.
""" + D_TRAB + r"""
$$W = F\,d\,\cos\theta$$

- $W$: trabalho (joule, J; $1\ \text{J} = 1\ \text{N}\cdot\text{m}$); $F$: força (N); $d$: deslocamento (m)
- $\theta$: ângulo entre a **força** e o **deslocamento**. Só a parte da força **na direção do movimento** realiza trabalho.

## Sinal do trabalho

- **Motor** ($W > 0$, $\theta < 90°$): força a favor do movimento; dá energia ao corpo.
- **Resistente** ($W < 0$, $\theta > 90°$): força contra o movimento (atrito, freio); tira energia.
- **Nulo** ($W = 0$): força perpendicular ao deslocamento (peso e normal num chão plano) ou sem deslocamento.

## Trabalho do peso

- Descendo uma altura $h$: $W_P = +m\,g\,h$. Subindo: $W_P = -m\,g\,h$.
- Não depende do caminho: só da diferença de altura.

## Gráfico F × d

A **área** sob a linha do gráfico força × deslocamento é o trabalho (vale mesmo para força variável).

## Exemplo

Uma mala é puxada 10 m com 50 N a 60° do chão ($\cos 60° = 0{,}5$), com atrito de 15 N:

- Força: $W = 50 \cdot 10 \cdot 0{,}5 = 250$ J.
- Atrito: $W = -15 \cdot 10 = -150$ J.
- Total: $W = 100$ J.

**Atenção:** segurar um peso parado cansa, mas o trabalho físico é **zero** (sem deslocamento) · trabalho não é vetor.
""")],
 DUVIDAS=[
  ("Segurar uma mochila parada não é trabalho?", "Na Física, não: sem deslocamento, $W = 0$. O cansaço vem dos músculos que se contraem e relaxam o tempo todo, gastando energia do corpo."),
  ("Carregar a mochila andando no plano tem trabalho?", "A força que você faz é para cima e o deslocamento é horizontal: o trabalho dessa força é zero (θ = 90°)."),
  ("Trabalho negativo existe?", "Sim: quando a força é contra o movimento, como o atrito. Ela retira energia do corpo."),
  ("Subir uma rampa dá menos trabalho que subir na vertical?", "A força é menor, mas a distância é maior: o trabalho contra o peso é o mesmo (mgh). A rampa só facilita."),
  ("Trabalho e energia têm a mesma unidade?", "Sim, joule. Trabalho é justamente energia sendo transferida."),
 ],
 EXEMPLOS_EXTRA=[
  ("Que trabalho é feito para levantar uma mochila de 5,0 kg do chão até 1,2 m de altura, devagar?",
   "$W = m g h = 5{,}0 \\cdot 10 \\cdot 1{,}2 = 60$ J."),
  ("Uma caixa é arrastada 5,0 m por uma força horizontal de 40 N. Qual o trabalho dessa força? E do peso?",
   "Força: $40 \\cdot 5{,}0 = 200$ J. Peso: zero (perpendicular ao deslocamento)."),
 ],
 EXPERIMENTO=dict(
  titulo="A rampa economiza trabalho?",
  tempo="1 período em grupos de 4",
  pergunta="Levantar uma carga pela rampa exige menos força. Exige também menos trabalho?",
  hipoteses="- \"Pela rampa o trabalho é menor.\"\n- \"A força é menor, mas a distância é maior.\"\n- \"O trabalho é o mesmo.\"",
  materiais="Tábua ou pasta rígida (rampa de cerca de 1 m), livros para apoiar, carrinho de brinquedo ou estojo com rodinhas carregado, dinamômetro caseiro (mola calibrada) ou elástico com régua, trena.",
  seguranca="Atividade segura. Rampa firme.",
  procedimento="1. Meça o peso da carga com o dinamômetro (levantando na vertical).\n2. Monte a rampa até uma altura de 20 cm. Puxe a carga rampa acima devagar e com velocidade constante, paralelo à rampa, e anote a força e o comprimento da rampa.\n3. Repita com rampas mais inclinadas (mesma altura de 20 cm, rampa mais curta) e mais suaves.\n4. Calcule o trabalho em cada caso ($F \\cdot d$) e compare com $P \\cdot h$.",
  tabela=(["Comprimento da rampa d (m)", "Força (N)", "W = F·d (J)", "P·h (J)"], 4),
  analise="1. A força foi menor nas rampas mais longas?\n2. O trabalho F·d ficou parecido com P·h?\n3. Por que o trabalho medido costuma ser um pouco maior que P·h?\n4. Onde usamos rampas para facilitar o esforço?",
  esperado="A força diminui com rampas mais longas, mas F·d fica próximo de P·h (um pouco maior, por causa do atrito). A rampa troca força por distância: não economiza trabalho.",
  retomada="- $W = F d \\cos\\theta$.\n- Trabalho do peso: **não depende do caminho**.\n- Máquinas simples e atrito.",
  sem_laboratorio="Use a simulação de trabalho da aula: puxe o bloco com ângulos de 0°, 30°, 60° e 90° e anote o trabalho; explique por que a 90° ele é nulo.",
 ),
 PLANO_B="Desenhe a mala com a força inclinada (Quadro) e resolva o exemplo com as três contas; peça exemplos de trabalho motor, resistente e nulo na sala.",
 SAIDA="\"Você carrega a mochila andando no chão plano. A força que você faz para segurá-la realiza trabalho?\" (Não: é perpendicular ao deslocamento.)",
)

D_EC = d('0 0 330 85', eixos(30, 10, 120, 60, 'v', 'Ec') + p('M30 70Q90 68 150 15', 2.5) + t(95, 82, 'parábola: v dobra, Ec × 4', tam=9)
    + l(190, 70, 320, 70, 2) + p('M220 20h30v15h-30z', 2) + l(205, 35, 265, 35, 1, '3 3') + s(285, 70, 285, 35, 1.5) + t(290, 55, 'h', 'start', 11) + t(235, 15, 'm', tam=10), 330)

GUIAS['energia-cinetica-potencial'] = dict(
 OBJETIVO="Calcular energia cinética, potencial gravitacional e potencial elástica e aplicar o teorema da energia cinética.",
 PRE_REQUISITOS="Trabalho; potências (elevar ao quadrado).",
 QUADROS=[
  ("Quadro 1 · Energia cinética (período 1)", r"""
## Energia

**Energia:** capacidade de realizar trabalho, de provocar mudanças. Unidade: joule (J). Ela **se transforma**, mas não some.

## Energia cinética

Energia associada ao **movimento**:

$$E_c = \frac{m\,v^2}{2}$$

- $m$: massa (kg); $v$: velocidade (m/s); $E_c$ em J.
""" + D_EC + r"""
- Dobrar a massa → $E_c$ dobra. Dobrar a **velocidade** → $E_c$ fica **4 vezes** maior.
- Corpo parado: $E_c = 0$.

## Teorema da energia cinética

$$W_{total} = \Delta E_c = E_{c,final} - E_{c,inicial}$$

- O trabalho de **todas** as forças é igual à variação da energia cinética.

**Exemplo.** Carro de 1 000 kg a 20 m/s: $E_c = \dfrac{1\,000 \cdot 20^2}{2} = 200\,000$ J. Para parar com força de freio de 8 000 N: $8\,000 \cdot d = 200\,000 \Rightarrow d = 25$ m.

A 40 m/s, a energia fica 4 vezes maior e a distância de frenagem também: 100 m.

**Atenção:** eleve a velocidade ao quadrado **antes** de multiplicar · converta km/h para m/s.
"""),
  ("Quadro 2 · Energias potenciais (período 2)", r"""
## Energia potencial gravitacional

Energia "guardada" pela **posição** de um corpo em relação ao chão (ou a outro nível de referência):

$$E_{pg} = m\,g\,h$$

- $h$: altura acima do nível de referência (m). O nível zero é escolhido por nós; só as **diferenças** de energia têm significado físico.

**Exemplo.** Pessoa de 60 kg sobe 9 m de escada: $E_{pg} = 60 \cdot 10 \cdot 9 = 5\,400$ J.

## Energia potencial elástica

Energia guardada numa mola ou elástico **deformado**:

$$E_{pel} = \frac{k\,x^2}{2}$$

- $k$: constante elástica (N/m); $x$: deformação (m).
- É a **área** do gráfico $F \times x$ (triângulo).
- Dobrar a deformação → energia **4 vezes** maior.

**Exemplo.** Mola de 400 N/m comprimida 0,10 m: $E_{pel} = \dfrac{400 \cdot 0{,}10^2}{2} = 2{,}0$ J.

## Resumo

| Energia | Depende de | Fórmula |
|---|---|---|
| Cinética | massa e velocidade | $mv^2/2$ |
| Potencial gravitacional | massa e altura | $mgh$ |
| Potencial elástica | constante e deformação | $kx^2/2$ |

**Atenção:** use $x$ em metros (10 cm = 0,10 m) · energia é escalar: não tem direção.
""")],
 DUVIDAS=[
  ("Por que a velocidade conta mais que a massa?", "Porque aparece ao quadrado. Por isso pequenos aumentos de velocidade no trânsito aumentam muito a energia de uma batida e a distância de frenagem."),
  ("Um livro no chão tem energia potencial zero?", "Depende do nível de referência. Se o zero for o chão da sala, sim; se for o térreo e você estiver no 2º andar, não. As diferenças é que importam."),
  ("Energia cinética pode ser negativa?", "Não: massa é positiva e v² também. Já a variação ΔEc pode ser negativa (o corpo freia)."),
  ("Energia e força são a mesma coisa?", "Não. Força é uma interação (N); energia é uma grandeza que se transforma e se transfere (J). Força realizando trabalho transfere energia."),
  ("Onde fica a energia da mola esticada?", "Na deformação do material: as partículas ficam fora da posição de equilíbrio e tendem a voltar."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma bola de 0,40 kg chutada a 10 m/s tem que energia cinética? E a 20 m/s?",
   "$E_c = 0{,}40 \\cdot 10^2/2 = 20$ J; a 20 m/s: $0{,}40 \\cdot 400/2 = 80$ J (4 vezes mais)."),
  ("Um estilingue tem k = 200 N/m e é esticado 0,20 m. Qual a energia armazenada?",
   "$E_{pel} = 200 \\cdot 0{,}20^2/2 = 4{,}0$ J."),
 ],
 EXPERIMENTO=dict(
  titulo="Crateras na farinha",
  tempo="1 período em grupos de 4",
  pergunta="Uma bolinha solta de alturas diferentes faz crateras diferentes. Como a profundidade depende da altura e da massa?",
  hipoteses="- \"Dobrando a altura, a cratera dobra.\"\n- \"A bolinha mais pesada faz cratera maior.\"\n- \"A massa não importa, só a altura.\"",
  materiais="Bandeja ou caixa de sapato com 5 cm de farinha (ou areia fina) alisada, 2 bolinhas de mesmo tamanho e massas diferentes (gude e bolinha de pingue-pongue com massinha, por exemplo), trena, palito e régua para medir a profundidade.",
  seguranca="Atividade segura. Forre a mesa com jornal.",
  procedimento="1. Alise a farinha. Solte a bolinha de 20 cm de altura e meça a profundidade e o diâmetro da cratera.\n2. Repita para 40, 60, 80 e 100 cm (alisando a cada vez).\n3. Repita a série com a outra bolinha.\n4. Calcule a energia potencial inicial $mgh$ de cada soltura (massa na balança de cozinha).",
  tabela=(["h (m)", "mgh bolinha 1 (J)", "Profundidade 1 (cm)", "mgh bolinha 2 (J)", "Profundidade 2 (cm)"], 5),
  analise="1. A profundidade aumentou com a altura? Dobrou quando a altura dobrou?\n2. Faça o gráfico profundidade × energia (mgh) das duas bolinhas juntas. Os pontos se alinham?\n3. Para onde foi a energia da bolinha?\n4. Por que a energia potencial vira cinética na queda?",
  esperado="A cratera cresce com a altura e com a massa, mas não proporcionalmente (dobrar a altura aumenta menos que o dobro). Colocando no gráfico contra mgh, as duas bolinhas ficam numa mesma tendência: o que importa é a energia. A energia vira deformação, calor e som na farinha.",
  retomada="- $E_{pg} = mgh$ e conversão em $E_c$.\n- O efeito depende da **energia**.\n- Gráficos para comparar variáveis.",
  sem_laboratorio="Use a simulação de energias da aula: varie massa, altura e velocidade e registre cada energia; confira que dobrar v quadruplica Ec.",
 ),
 PLANO_B="Desenhe o gráfico Ec × v e o bloco na altura h (Quadro 1); calcule a distância de frenagem a 20 e 40 m/s e discuta velocidade no trânsito.",
 SAIDA="\"Se um carro dobra a velocidade, o que acontece com a energia cinética?\" (Fica 4 vezes maior.)",
)

D_RUSSA = d('0 0 330 106', p('M20 20C60 20 70 80 110 80S160 40 180 40S230 75 260 75S300 55 320 55', 2.5) + c(22, 14, 5) + t(22, 6, 'A', tam=10) + t(110, 101, 'Ec máx (ponto mais baixo)', tam=9) + t(180, 32, 'B', tam=10)
    + l(10, 86, 320, 86, 1, '3 3') + t(260, 18, 'Ec + Ep = constante', tam=11) + t(260, 32, '(sem atrito)', tam=9), 330)

GUIAS['conservacao-energia'] = dict(
 OBJETIVO="Aplicar a conservação da energia mecânica em quedas, rampas e montanhas-russas e calcular a energia dissipada quando há atrito.",
 PRE_REQUISITOS="Energia cinética e potencial.",
 QUADROS=[("Quadro 1 · Conservação da energia", r"""
## Energia mecânica

$$E_{mec} = E_c + E_p$$

## Sem atrito nem resistência do ar

A energia mecânica **se conserva**: só troca de forma.

$$E_{c,A} + E_{p,A} = E_{c,B} + E_{p,B}$$
""" + D_RUSSA + r"""
- **Descendo:** potencial → cinética (ganha velocidade).
- **Subindo:** cinética → potencial (perde velocidade).

**Queda ou rampa lisa a partir do repouso:**

$$m\,g\,h = \frac{m\,v^2}{2} \quad\Rightarrow\quad v = \sqrt{2\,g\,h}$$

- A velocidade final **não depende da massa** nem da forma da rampa, só da altura.

**Exemplo.** Carrinho de montanha-russa solto a 20 m de altura: embaixo, $v = \sqrt{2 \cdot 10 \cdot 20} = 20$ m/s. A 15 m de altura: $v = \sqrt{2 \cdot 10 \cdot 5} = 10$ m/s.

## Com atrito

- A energia **mecânica diminui**: parte vira energia **térmica** (aquecimento) e som.
- A energia **total** continua conservada:

$$E_{dissipada} = E_{mec,inicial} - E_{mec,final}$$

**Atenção:** "conservar" não é "ficar parado": as formas mudam, a soma fica · energia não "acaba", ela se transforma em formas menos aproveitáveis.
""")],
 DUVIDAS=[
  ("Se a energia se conserva, por que o balanço para sozinho?", "A energia mecânica vira térmica (atrito no eixo e resistência do ar). A energia total continua existindo, só não está mais na forma de movimento."),
  ("Um corpo mais pesado chega mais rápido no fim da rampa?", "Sem atrito, não: $v = \\sqrt{2gh}$ não depende da massa."),
  ("Por que o primeiro morro da montanha-russa é o mais alto?", "Porque o carrinho só tem a energia que ganhou ao ser levado até lá. Sem motor, não pode passar de uma altura maior que a inicial."),
  ("A forma da rampa muda a velocidade final?", "Sem atrito, não: só a altura importa. Muda o tempo do percurso."),
  ("Energia térmica é energia perdida?", "Não se perdeu: só deixou de ser útil para o movimento. A energia total do sistema é a mesma."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma bola cai de 5,0 m de altura, sem resistência do ar. Com que velocidade chega ao chão?",
   "$v = \\sqrt{2 \\cdot 10 \\cdot 5{,}0} = 10$ m/s."),
  ("Um carrinho de 2,0 kg é solto de 5,0 m e chega embaixo a 8,0 m/s. Quanta energia foi dissipada?",
   "Inicial: $2{,}0 \\cdot 10 \\cdot 5{,}0 = 100$ J. Final: $2{,}0 \\cdot 8{,}0^2/2 = 64$ J. Dissipada: 36 J."),
 ],
 EXPERIMENTO=dict(
  titulo="Altura e velocidade no pé da rampa",
  tempo="1 período em grupos de 4",
  pergunta="A velocidade no fim da rampa segue $v = \\sqrt{2gh}$? Quanto da energia se perde?",
  hipoteses="- \"Dobrando a altura, a velocidade dobra.\"\n- \"A bolinha chega com a velocidade prevista.\"\n- \"Uma bolinha mais pesada chega mais rápido.\"",
  materiais="Calha ou trilho com uma parte inclinada e um trecho plano de 50 cm no fim, bolinha de gude (e uma de aço ou maior), livros, trena, cronômetro (ou vídeo em câmera lenta do celular).",
  seguranca="Atividade segura. Caixa no fim do trilho para segurar a bolinha.",
  procedimento="1. Solte a bolinha do repouso de uma altura h = 5 cm (medida na vertical).\n2. Meça o tempo que ela leva para percorrer os 50 cm planos e calcule v.\n3. Repita para h = 10, 20 e 40 cm (3 medidas cada).\n4. Compare com $v = \\sqrt{2gh}$ e calcule a fração de energia que chegou: $v_{medida}^2/v_{prevista}^2$.\n5. Repita uma altura com a outra bolinha.",
  tabela=(["h (m)", "t nos 50 cm (s)", "v medida (m/s)", "v prevista (m/s)", "Fração de energia"], 4),
  analise="1. Quadruplicando a altura, a velocidade dobrou?\n2. A velocidade medida ficou menor que a prevista? Quanto?\n3. Para onde foi a energia que faltou?\n4. A massa da bolinha mudou o resultado?",
  esperado="Quadruplicar a altura dobra a velocidade, como prevê $\\sqrt{2gh}$. A velocidade medida fica uns 10 a 20% abaixo, porque parte da energia vai para o giro da bolinha e para o atrito. Bolinhas de massas diferentes chegam com velocidades parecidas.",
  retomada="- $mgh = mv^2/2$ e independência da massa.\n- Energia **dissipada** e rotação.\n- Comparação entre modelo e medida.",
  sem_laboratorio="Use a simulação de montanha-russa da aula: veja as barras de energia, ligue o atrito e calcule a energia dissipada em uma volta.",
 ),
 PLANO_B="Faça um pêndulo com um estojo preso num barbante: solte encostado no nariz de um voluntário (sem empurrar) e mostre que ele não volta mais alto. Desenhe a montanha-russa (Quadro).",
 SAIDA="\"Uma bola é solta de 20 m de altura. Com que velocidade chega ao chão, sem ar?\" (20 m/s.)",
)

GUIAS['potencia-rendimento'] = dict(
 OBJETIVO="Calcular potência como rapidez de transferência de energia, usar o kWh e calcular rendimento de máquinas.",
 PRE_REQUISITOS="Trabalho e energia.",
 QUADROS=[("Quadro 1 · Potência e rendimento", r"""
## Potência

Quanto de energia é transferida (ou quanto trabalho é feito) **por segundo**:

$$P = \frac{W}{\Delta t} = \frac{E}{\Delta t}$$

- Unidade: **watt** (W): $1\ \text{W} = 1\ \text{J/s}$; $1\ \text{kW} = 1\,000$ W.
- Mesmo trabalho em **menos tempo** → **mais potência**.

## Energia elétrica e kWh

$$E = P\,\Delta t$$

- Na conta de luz, a energia vem em **quilowatt-hora**: $1\ \text{kWh} = 1\,000\ \text{W} \cdot 3\,600\ \text{s} = 3{,}6 \times 10^6$ J.
- **Exemplo.** Chuveiro de 5 500 W ligado 15 min por dia: $5{,}5\ \text{kW} \cdot 0{,}25\ \text{h} \approx 1{,}4$ kWh por dia.

## Rendimento

Nenhuma máquina aproveita tudo o que recebe:

$$P_{total} = P_{útil} + P_{dissipada} \qquad \eta = \frac{P_{útil}}{P_{total}}$$

- $\eta$ (eta) sem unidade, em geral em %: **sempre menor que 100%**.
- A parte dissipada vira calor, ruído, vibração (atrito, resistência elétrica).

## Exemplo

Elevador de 800 kg sobe 15 m em 20 s: $P_{útil} = \dfrac{800 \cdot 10 \cdot 15}{20} = 6\,000$ W. O motor consome 8 000 W: $\eta = 6\,000/8\,000 = 75\%$; dissipa 2 000 W.

**Atenção:** kW é potência; kWh é **energia** · rendimento maior que 100% é impossível (criaria energia do nada).
""")],
 DUVIDAS=[
  ("kW e kWh são a mesma coisa?", "Não. kW é potência (rapidez); kWh é energia (potência × tempo). A conta de luz cobra kWh."),
  ("Um aparelho de potência maior gasta mais energia?", "Por segundo, sim. Mas a energia total depende também do tempo ligado: o chuveiro tem grande potência, mas a geladeira fica ligada o dia todo."),
  ("Lâmpada LED gasta menos por quê?", "Ela tem rendimento maior: transforma mais da energia elétrica em luz e menos em calor. Para a mesma luz, precisa de menos potência."),
  ("Existe máquina com 100% de rendimento?", "Não. Sempre há perdas por atrito, aquecimento e outras transformações."),
  ("O cavalo-vapor ainda é usado?", "Sim, em motores de carro (cv). 1 cv equivale a cerca de 735 W."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma pessoa de 50 kg sobe uma escada de 3,0 m de altura em 4,0 s. Qual a potência útil?",
   "$P = 50 \\cdot 10 \\cdot 3{,}0/4{,}0 = 375$ W, quase meio cavalo-vapor."),
  ("Um motor recebe 2 000 W e tem rendimento de 80%. Qual a potência útil e a dissipada?",
   "Útil: $0{,}80 \\cdot 2\\,000 = 1\\,600$ W; dissipada: 400 W."),
 ],
 EXPERIMENTO=dict(
  titulo="O rendimento da chaleira elétrica",
  tempo="1 período (demonstração do professor com análise em grupos de 4)",
  pergunta="Que fração da energia elétrica de uma chaleira vai de fato para a água?",
  hipoteses="- \"Toda a energia vai para a água.\"\n- \"Metade se perde.\"\n- \"A chaleira com tampa é mais eficiente.\"",
  materiais="Chaleira ou ebulidor elétrico com potência na etiqueta, 0,50 L de água (medida com copo medidor), termômetro culinário, cronômetro. Dado: a água precisa de cerca de 4 200 J para aquecer 1 kg em 1 °C.",
  seguranca="Somente o professor manuseia a chaleira e a água quente. Aqueça só até cerca de **60 °C**. Mantenha a turma afastada da tomada e do fio.",
  procedimento="1. Anote a potência da etiqueta e a temperatura inicial da água.\n2. Ligue a chaleira e dispare o cronômetro.\n3. Desligue quando a água chegar a cerca de 60 °C, mexa e anote a temperatura e o tempo.\n4. Calcule a energia que entrou: $E = P \\cdot \\Delta t$.\n5. Calcule a energia útil (aquecer a água): $E_{útil} = 0{,}50 \\cdot 4\\,200 \\cdot \\Delta T$.\n6. Repita com a tampa aberta, se possível.",
  tabela=(["Situação", "P (W)", "Δt (s)", "E fornecida (J)", "ΔT (°C)", "E útil (J)", "η (%)"], 2),
  analise="1. Qual o rendimento da chaleira?\n2. Para onde foi a energia que não aqueceu a água?\n3. Por que a tampa muda o resultado?\n4. Quanto custaria aquecer essa água se 1 kWh custa cerca de R$ 1,00?",
  esperado="Rendimentos típicos de 70 a 90%: a energia restante aquece a própria chaleira e o ar. Sem tampa, o rendimento cai (mais perda para o ar). O custo é de poucos centavos.",
  retomada="- $P = E/\\Delta t$ e kWh.\n- **Rendimento** sempre menor que 100%.\n- Economia de energia em casa.",
  sem_laboratorio="Use as etiquetas de potência de aparelhos (fotos ou a tabela da aula): calcule o consumo mensal em kWh de chuveiro, geladeira, TV e carregador de celular e compare.",
 ),
 PLANO_B="Resolva o exemplo do elevador e calcule com a turma o consumo mensal do chuveiro; discuta a etiqueta do Procel.",
 SAIDA="\"Dois guindastes levantam a mesma carga à mesma altura; um em 10 s, outro em 20 s. Qual tem maior potência?\" (O de 10 s, o dobro.)",
)

D_IMP = d('0 0 330 100', eixos(30, 10, 150, 70, 't', 'F') + p('M30 80Q60 0 90 80', 2.5) + t(60, 72, 'área = I', tam=9) + p('M30 80Q105 50 180 80', 2, 'none', '5 4') + t(180, 34, 'mais tempo,', 'end', 9) + t(180, 46, 'menos força', 'end', 9)
    + c(240, 45, 12) + s(254, 45, 305, 45, 2.5) + t(280, 38, 'v', tam=11) + t(270, 75, 'Q = m·v (vetor)', tam=11), 330)

GUIAS['impulso-colisoes-parte-1'] = dict(
 OBJETIVO="Calcular quantidade de movimento e impulso e usar o teorema do impulso para explicar airbags, capacetes e amortecimento.",
 PRE_REQUISITOS="2ª lei de Newton; vetores.",
 QUADROS=[("Quadro 1 · Impulso e quantidade de movimento", r"""
## Quantidade de movimento

$$\vec Q = m\,\vec v$$

- Grandeza **vetorial**, com a direção e o sentido da velocidade. Unidade: kg·m/s.
- Mede o "quanto de movimento" o corpo tem: um caminhão lento pode ter mais $Q$ que uma bola rápida.

## Impulso

$$\vec I = \vec F\,\Delta t$$

- Força agindo durante um intervalo de tempo. Unidade: N·s (= kg·m/s).
- Força variável: o impulso é a **área** do gráfico $F \times t$.
""" + D_IMP + r"""
## Teorema do impulso

$$\vec I = \Delta \vec Q = m\,\vec v_f - m\,\vec v_i \qquad F_{média} = \frac{\Delta Q}{\Delta t}$$

- Para a mesma variação $\Delta Q$, **mais tempo** de contato → **menos força**.
- É por isso que existem **airbag**, capacete com espuma, colchão no salto em altura e que dobramos os joelhos ao pular.

**Exemplo.** Bola de 0,40 kg chutada do repouso a 25 m/s, contato de 0,010 s: $\Delta Q = 0{,}40 \cdot 25 = 10$ kg·m/s; $F = 10/0{,}010 = 1\,000$ N.

**Atenção:** $Q = mv$ (vetor) não é energia cinética ($mv^2/2$, escalar) · se o corpo **volta**, a variação de velocidade soma os módulos (de +10 m/s para −10 m/s: $\Delta v = -20$ m/s).
""")],
 DUVIDAS=[
  ("O airbag diminui a energia da batida?", "Não diminui a variação de quantidade de movimento, que é a mesma. Ele aumenta o tempo da parada, e assim a força sobre a pessoa fica muito menor."),
  ("Por que dobramos os joelhos ao cair de um pulo?", "Aumenta o tempo de desaceleração e reduz a força nas articulações."),
  ("Quantidade de movimento e energia cinética são a mesma coisa?", "Não. Q é vetor (mv) e pode ser cancelada por outra em sentido oposto; Ec é escalar (mv²/2) e nunca é negativa."),
  ("Uma bola que bate e volta sofre mais impulso que uma que para?", "Sim. Se volta com a mesma velocidade, a variação de Q é o dobro da que teria se só parasse."),
  ("Por que o vidro do celular quebra no chão e não no tapete?", "No tapete o tempo da parada é maior, então a força é menor."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma pessoa de 60 kg a 10 m/s para em 0,10 s ao bater num airbag. Qual a força média? E se parasse em 0,010 s, sem airbag?",
   "$\\Delta Q = 600$ kg·m/s. Com airbag: $600/0{,}10 = 6\\,000$ N. Sem: $600/0{,}010 = 60\\,000$ N, dez vezes mais."),
  ("Uma bola de 0,50 kg bate na parede a 10 m/s e volta a 10 m/s. O contato dura 0,020 s. Qual a força média?",
   "$\\Delta Q = 0{,}50 \\cdot (10 - (-10)) = 10$ kg·m/s; $F = 10/0{,}020 = 500$ N."),
 ],
 EXPERIMENTO=dict(
  titulo="Desafio do ovo",
  tempo="1 período em grupos de 4 (montagem 20 min, testes 20 min, conclusão 10 min)",
  pergunta="Que embalagem faz um ovo sobreviver a uma queda de 2 m? O que ela precisa fazer, fisicamente?",
  hipoteses="- \"Basta uma caixa dura.\"\n- \"O importante é algo macio para o ovo parar devagar.\"\n- \"Um paraquedas resolve tudo.\"",
  materiais="Por grupo: 1 ovo cru (em saquinho plástico fechado), 10 canudos, 1 folha de jornal, 30 cm de fita crepe, 2 balões, 1 copo plástico. Trena e lona ou sacos de lixo no chão.",
  seguranca="Ovo sempre dentro de saquinho fechado. Quem tem alergia a ovo não manuseia. Faça a queda de uma cadeira firme, segurada por colegas, ou de uma janela do térreo.",
  procedimento="1. Antes de montar, cada grupo escreve sua hipótese: o que fará o ovo sobreviver?\n2. Montem a embalagem em 20 min com os materiais dados.\n3. Soltem de 1 m. Se o ovo sobreviver, soltem de 2 m.\n4. Anotem o resultado e, se possível, filmem para estimar o tempo de parada.",
  tabela=(["Grupo", "Estratégia principal", "1 m (sobreviveu?)", "2 m (sobreviveu?)"], 6),
  analise="1. O que as embalagens vencedoras têm em comum?\n2. Use o teorema do impulso para explicar: o ΔQ do ovo muda com a embalagem? O que muda?\n3. Por que caixas duras costumam falhar?\n4. Cite três aplicações do mesmo princípio na vida real.",
  esperado="Embalagens que deformam aos poucos (canudos dobrando, balões, jornal amassado) aumentam o tempo de parada e diminuem a força no ovo. O ΔQ é o mesmo para a mesma altura; o que muda é o Δt. Caixas duras param o ovo de repente.",
  retomada="- $F = \\Delta Q/\\Delta t$.\n- **Amortecimento:** airbag, capacete, zona de deformação dos carros.\n- Projeto, teste e melhoria (engenharia).",
  sem_laboratorio="Use a simulação de impulso da aula: mantenha a variação de velocidade e aumente o tempo de contato; anote a força média e faça o gráfico F × Δt.",
 ),
 PLANO_B="Jogue um ovo cru (em saquinho) num lençol esticado segurado por dois alunos: ele não quebra. Desenhe o gráfico F × t (Quadro).",
 SAIDA="\"Por que o capacete tem espuma por dentro?\" (Aumenta o tempo de parada da cabeça e reduz a força do impacto.)",
)

D_COL = d('0 0 330 80', c(50, 30, 12) + t(50, 34, 'A', tam=10) + s(64, 30, 100, 30, 2) + c(150, 30, 12) + t(150, 34, 'B', tam=10) + t(100, 60, 'antes: B parado', tam=10)
    + c(220, 30, 12) + t(220, 34, 'A', tam=10) + c(244, 30, 12) + t(244, 34, 'B', tam=10) + s(258, 30, 290, 30, 2) + t(255, 60, 'grudam: v menor', tam=10) + l(185, 10, 185, 70, 1, '3 3'), 330)

GUIAS['impulso-colisoes-parte-2'] = dict(
 OBJETIVO="Aplicar a conservação da quantidade de movimento em colisões e recuos e classificar colisões pela conservação da energia cinética.",
 PRE_REQUISITOS="Quantidade de movimento e impulso (parte 1).",
 QUADROS=[("Quadro 1 · Conservação e colisões", r"""
## Sistema isolado

Se as forças externas são desprezíveis (ou se anulam), a quantidade de movimento total **se conserva**:

$$\vec Q_{antes} = \vec Q_{depois}$$

$$m_A\,v_A + m_B\,v_B = m_A\,v_A' + m_B\,v_B'$$

- Escolha um sentido positivo; velocidades no sentido contrário entram **negativas**.
- As forças entre os corpos são internas (ação e reação): não mudam o total.
""" + D_COL + r"""
## Tipos de colisão

| Tipo | Q total | Ec total |
|---|---|---|
| Elástica | conserva | conserva |
| Inelástica | conserva | diminui |
| Perfeitamente inelástica (grudam) | conserva | maior perda |

- Na perfeitamente inelástica: $m_A v_A + m_B v_B = (m_A + m_B)\,v'$.
- A energia "perdida" vira deformação, calor e som.

## Recuo (explosão)

Começam juntos e parados: $Q = 0$ antes, então depois $m_A v_A' = -\,m_B v_B'$: saem em **sentidos opostos**. Ex.: arma que recua, patinadores que se empurram.

**Exemplo.** Caminhão de 4 000 kg a 10 m/s bate num carro parado de 1 000 kg e eles grudam: $40\,000 = 5\,000\,v' \Rightarrow v' = 8{,}0$ m/s. Energia cinética: 200 kJ antes, 160 kJ depois (40 kJ viraram deformação e calor).

**Atenção:** Q sempre se conserva em colisões de sistema isolado; Ec **nem sempre** · cuidado com o sinal das velocidades.
""")],
 DUVIDAS=[
  ("Se a energia cinética diminui, a quantidade de movimento não deveria diminuir também?", "Não. São grandezas diferentes. A Q é vetor e se conserva em sistemas isolados; a Ec pode virar outras formas de energia (calor, deformação)."),
  ("Por que a espingarda dá um coice?", "Antes do tiro, Q = 0. A bala sai para frente com Q; a arma precisa ganhar Q igual para trás."),
  ("Na sinuca, a bola branca para e a outra sai com a mesma velocidade. Por quê?", "Colisão quase elástica entre massas iguais: as velocidades se trocam."),
  ("Atrito com o chão não estraga a conservação?", "Durante a colisão, que é muito curta, as forças internas são muito maiores que o atrito; por isso o modelo funciona bem nesse instante."),
  ("Colisão perfeitamente elástica existe?", "Quase: bolas de sinuca e de aço chegam perto. Entre átomos, pode ser exata."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma arma de 4,0 kg dispara uma bala de 0,010 kg a 400 m/s. Qual a velocidade de recuo da arma?",
   "$0 = 0{,}010 \\cdot 400 + 4{,}0\\,v \\Rightarrow v = -1{,}0$ m/s: 1,0 m/s para trás."),
  ("Um carrinho de 2,0 kg a 3,0 m/s bate em outro de 1,0 kg parado e eles grudam. Qual a velocidade final e a perda de energia?",
   "$6{,}0 = 3{,}0\\,v' \\Rightarrow v' = 2{,}0$ m/s. Ec: 9,0 J antes, 6,0 J depois; perda de 3,0 J."),
 ],
 EXPERIMENTO=dict(
  titulo="Colisões de bolinhas de gude",
  tempo="1 período em grupos de 4",
  pergunta="O que acontece com as velocidades quando uma bolinha bate em outra parada? E quando elas grudam?",
  hipoteses="- \"As duas saem juntas com metade da velocidade.\"\n- \"A primeira para e a segunda sai.\"\n- \"Se grudarem, a velocidade cai pela metade.\"",
  materiais="Régua com canaleta (ou duas réguas paralelas formando um trilho), bolinhas de gude iguais e uma maior, massinha de modelar, livros para uma pequena rampa, celular para filmar (opcional), fita crepe.",
  seguranca="Atividade segura. Cuidado com bolinhas no chão (escorregão).",
  procedimento="1. Monte uma pequena rampa que solta a bolinha A sempre com a mesma velocidade no trilho.\n2. Coloque a bolinha B parada no trilho e solte A. Observe (filme se possível) quem se move depois e meça a distância que cada uma percorre em 1 s (ou o tempo em 30 cm).\n3. Repita com 2 bolinhas paradas encostadas, depois com uma bolinha maior parada.\n4. Cole massinha na frente de B (para grudarem) e repita.",
  tabela=(["Situação", "v de A antes", "v de A depois", "v de B depois", "Q antes", "Q depois"], 4),
  analise="1. Com bolinhas iguais, o que aconteceu com A? E com B?\n2. A soma m·v antes ficou parecida com a soma depois?\n3. Quando grudaram, qual foi a velocidade final comparada com a inicial?\n4. Em qual caso houve mais perda de energia cinética?",
  esperado="Bolinhas iguais quase trocam de velocidade (A quase para, B sai). Com massinha, saem juntas com cerca de metade da velocidade (massas iguais): Q se conserva, mas metade da Ec se perde. As somas m·v antes e depois ficam próximas.",
  retomada="- **Conservação de Q** em sistemas isolados.\n- Colisão **elástica** × **perfeitamente inelástica**.\n- Energia dissipada na deformação.",
  sem_laboratorio="Use a simulação de colisões da aula: compare uma colisão elástica e uma perfeitamente inelástica com as mesmas massas e anote Q e Ec antes e depois.",
 ),
 PLANO_B="Faça a demonstração das moedas: numa mesa lisa, uma moeda deslizando bate numa fila de moedas encostadas e a última sai. Desenhe o antes e depois (Quadro).",
 SAIDA="\"Dois patinadores parados se empurram. A soma das quantidades de movimento depois é quanto?\" (Zero: saem em sentidos opostos.)",
)

D_USINA = d('0 0 330 70', ''.join(p(f'M{10+80*k} 20h65v30h-65z', 1.5) for k in range(4)) + t(42, 39, 'água no alto', tam=9) + t(122, 39, 'água rápida', tam=9) + t(202, 39, 'turbina gira', tam=9) + t(282, 39, 'gerador', tam=9)
    + ''.join(s(75 + 80 * k, 35, 90 + 80 * k, 35, 1.5) for k in range(3)) + t(42, 64, 'potencial', tam=9) + t(122, 64, 'cinética', tam=9) + t(202, 64, 'rotação', tam=9) + t(282, 64, 'elétrica', tam=9), 330)

GUIAS['matriz-energetica'] = dict(
 OBJETIVO="Descrever as cadeias de transformação de energia nas usinas, diferenciar matriz energética e elétrica e avaliar impactos e sustentabilidade das fontes.",
 PRE_REQUISITOS="Formas de energia; potência e rendimento.",
 QUADROS=[
  ("Quadro 1 · Usinas e transformações (período 1)", r"""
## Usinas: cadeias de transformação

Quase toda usina faz uma **turbina girar** um **gerador**, que transforma energia de rotação em energia elétrica.
""" + D_USINA + r"""
- **Hidrelétrica:** potencial gravitacional da água → cinética → rotação → elétrica.
- **Termelétrica:** química do combustível (carvão, gás, óleo, bagaço) → térmica → vapor → turbina → gerador.
- **Nuclear:** energia nuclear (fissão do urânio) → térmica → vapor → turbina → gerador.
- **Eólica:** cinética do vento → rotação das pás → gerador.
- **Solar fotovoltaica:** luz → elétrica diretamente, **sem turbina**.

Em toda transformação, parte da energia é dissipada: o rendimento é **sempre menor que 100%**.

## Fontes

- **Renováveis:** se repõem na escala de tempo humana (água, vento, Sol, biomassa).
- **Não renováveis:** reservas que se esgotam (petróleo, gás natural, carvão, urânio).
- Renovável **não** significa sem impacto.

**Exemplo.** Numa hidrelétrica, 100 000 kg de água descem 50 m a cada segundo: $P = \dfrac{m g h}{\Delta t} = \dfrac{100\,000 \cdot 10 \cdot 50}{1} = 5{,}0 \times 10^7$ W $= 50$ MW. Com 90% de rendimento: 45 MW.
"""),
  ("Quadro 2 · Matriz e impactos (período 2)", r"""
## Matriz energética × matriz elétrica

- **Matriz energética:** **todas** as fontes de energia usadas por um país (combustíveis dos carros, lenha, gás de cozinha, eletricidade...).
- **Matriz elétrica:** só as fontes usadas para **gerar eletricidade**.

## Brasil em 2025 (EPE, Balanço Energético Nacional 2026)

- Matriz **elétrica:** **86,8%** renovável (hidráulica cerca de 52%, eólica cerca de 15%, solar cerca de 11%).
- Matriz **energética:** cerca de **49%** renovável (petróleo e derivados cerca de 34%).
- No mundo (2023, IEA): cerca de 14,5% de renováveis na matriz energética.

## Impactos

| Tipo | Exemplos |
|---|---|
| Ambientais | emissão de gases, alagamento de áreas, uso de terra, rejeitos radioativos |
| Sociais | comunidades deslocadas, saúde, empregos |
| Econômicos | custo, disponibilidade, dependência de importação |

## Sustentabilidade

- **Diversificar** as fontes (não depender de uma só).
- **Eficiência:** aparelhos com melhor rendimento, menos desperdício.
- **Economia:** usar só o necessário.

**Atenção:** matriz elétrica e energética são diferentes: o Brasil tem eletricidade muito renovável, mas ainda usa muito petróleo nos transportes.
""")],
 DUVIDAS=[
  ("Se a eletricidade do Brasil é quase toda renovável, por que dizem que usamos muito petróleo?", "Porque a matriz energética inclui os transportes (gasolina, diesel), que usam muito petróleo. A matriz elétrica é só uma parte."),
  ("Hidrelétrica não polui, então não tem impacto?", "Quase não emite gases na operação, mas alaga grandes áreas, muda rios, afeta peixes e pode deslocar comunidades."),
  ("Por que não usamos só energia solar?", "Ela só gera de dia e varia com nuvens; precisa de armazenamento ou de outras fontes junto. Por isso se diversifica a matriz."),
  ("Usina nuclear pode explodir como bomba?", "Não da mesma forma. O combustível de usina não tem a concentração de uma bomba. Os riscos são vazamento de radiação e o destino dos rejeitos."),
  ("Energia renovável é infinita?", "A fonte se renova, mas a quantidade que podemos captar num lugar e momento é limitada (vento, sol, chuvas)."),
 ],
 EXEMPLOS_EXTRA=[
  ("Uma hidrelétrica recebe 200 m³ de água por segundo ($2{,}0 \\times 10^5$ kg/s), que cai 100 m. Qual a potência disponível? E com 90% de rendimento?",
   "$P = 2{,}0 \\times 10^5 \\cdot 10 \\cdot 100 = 2{,}0 \\times 10^8$ W $= 200$ MW; útil: 180 MW."),
  ("Um painel solar de 2,0 m² recebe 1 000 W/m² de luz e tem rendimento de 20%. Que potência gera? Quanta energia em 5 h?",
   "$P = 0{,}20 \\cdot 2{,}0 \\cdot 1\\,000 = 400$ W; $E = 0{,}40\\ \\text{kW} \\cdot 5\\ \\text{h} = 2{,}0$ kWh."),
 ],
 EXPERIMENTO=dict(
  titulo="De onde vem e para onde vai a energia de casa?",
  tempo="1 período em grupos de 4 (análise de dados)",
  pergunta="Quais aparelhos mais consomem energia elétrica numa casa típica? Que fonte gerou essa energia?",
  hipoteses="- \"A geladeira é a que mais consome.\"\n- \"O carregador de celular gasta muito.\"\n- \"O chuveiro é o vilão da conta.\"",
  materiais="Tabela com potências típicas de aparelhos (chuveiro, geladeira, TV, ferro, lâmpadas LED, ventilador, carregador), uma conta de luz modelo (sem dados pessoais) mostrando kWh e tarifa, calculadora, dados da matriz elétrica (Quadro 2).",
  seguranca="Atividade segura. Não traga contas com nome ou endereço; use o modelo do professor.",
  procedimento="1. Para cada aparelho, estime o tempo de uso diário numa casa típica (discussão no grupo).\n2. Calcule o consumo mensal: $E = P \\cdot t$ (kWh) e o custo com a tarifa da conta modelo.\n3. Ordene os aparelhos do maior para o menor consumo.\n4. Use a matriz elétrica para estimar quantos kWh do total vieram de fonte hidráulica, eólica e solar.\n5. Proponha duas mudanças de hábito e calcule a economia.",
  tabela=(["Aparelho", "P (W)", "Uso por dia (h)", "kWh por mês", "Custo (R$)"], 7),
  analise="1. Qual aparelho mais consumiu? Era o que vocês esperavam?\n2. Por que a geladeira, de potência menor que o chuveiro, também pesa na conta?\n3. Quantos kWh do consumo mensal vieram de fontes renováveis?\n4. Qual mudança de hábito dá mais economia?",
  esperado="O chuveiro elétrico costuma liderar (grande potência), seguido da geladeira (ligada o tempo todo); o carregador de celular consome muito pouco. Cerca de 87% da energia veio de fontes renováveis. Reduzir o tempo de banho é a medida de maior impacto.",
  retomada="- Energia = potência × tempo (kWh).\n- Matriz elétrica brasileira.\n- Eficiência e economia como sustentabilidade.",
  sem_laboratorio="Esta atividade já funciona sem laboratório; com projetor, use o painel da matriz elétrica da aula para comparar com outros países.",
 ),
 PLANO_B="Desenhe a cadeia da hidrelétrica (Quadro 1) e peça para a turma montar as cadeias de outras usinas; monte no quadro a tabela de impactos.",
 SAIDA="\"Qual a diferença entre matriz energética e matriz elétrica?\" (A energética inclui todas as fontes; a elétrica, só as usadas para gerar eletricidade.)",
)

# ======================================================================= Ciência, notação e origens
D_REGUA = d('0 0 330 60', s(10, 30, 320, 30, 2) + ''.join(l(x, 24, x, 36, 1.5) + t(x, 18, e, tam=10) + t(x, 52, n, tam=9) for x, e, n in ((25, '10⁻¹⁰', 'átomo'), (90, '10⁻⁴', 'cabelo'), (150, '10⁰', 'pessoa'), (220, '10⁷', 'Terra'), (290, '10¹¹', 'Terra–Sol'))), 330)

GUIAS['notacao-cientifica'] = dict(
 OBJETIVO="Escrever números em notação científica, operar com potências de 10 e estimar ordens de grandeza.",
 PRE_REQUISITOS="Potências; multiplicação e divisão de decimais.",
 QUADROS=[("Quadro 1 · Notação científica", r"""
## Notação científica

$$N = a \times 10^{n} \qquad 1 \le a < 10, \ n \text{ inteiro}$$

- Conte quantas casas a vírgula andou:
  - andou para a **esquerda** → $n$ **positivo** (número grande);
  - andou para a **direita** → $n$ **negativo** (número pequeno).

**Exemplos.**

- $150\,000\,000\,000$ m $= 1{,}5 \times 10^{11}$ m (distância Terra–Sol)
- $0{,}0001$ m $= 1 \times 10^{-4}$ m (espessura de um fio de cabelo)
- $45 \times 10^{3}$ **não** está em notação científica: $= 4{,}5 \times 10^{4}$

## Operações

$$10^{m} \times 10^{n} = 10^{m+n} \qquad \frac{10^{m}}{10^{n}} = 10^{m-n}$$

- Multiplique (ou divida) os números da frente e **some** (ou subtraia) os expoentes; depois ajuste para $1 \le a < 10$.
- $(2 \times 10^{3}) \times (4 \times 10^{5}) = 8 \times 10^{8}$
- $(6 \times 10^{8}) \div (3 \times 10^{2}) = 2 \times 10^{6}$
- $(5 \times 10^{3}) \times (4 \times 10^{2}) = 20 \times 10^{5} = 2 \times 10^{6}$

## Ordem de grandeza (OG)

A potência de 10 **mais próxima** do valor. Escreva $a \times 10^n$ e compare $a$ com $\sqrt{10} \approx 3{,}16$:

- $a < 3{,}16$ → OG $= 10^{n}$
- $a \ge 3{,}16$ → OG $= 10^{n+1}$

**Exemplo.** Massa da Terra: $5{,}97 \times 10^{24}$ kg → OG $= 10^{25}$ kg.

## Régua de potências de 10 (em metros)
""" + D_REGUA + r"""
**Exemplo.** Tempo da luz do Sol até a Terra: $t = \dfrac{1{,}5 \times 10^{11}}{3{,}0 \times 10^{8}} = 0{,}5 \times 10^{3} = 5{,}0 \times 10^{2}$ s $\approx 8$ min.

**Atenção:** $10^{-3} = 0{,}001$ é **positivo** · $10^0 = 1$ · na calculadora, "E" significa "vezes 10 elevado a".
""")],
 DUVIDAS=[
  ("Expoente negativo quer dizer número negativo?", "Não. $10^{-3} = 0{,}001$, um número positivo e pequeno. O sinal do expoente diz para que lado a vírgula andou."),
  ("Por que $1 \\le a < 10$?", "É uma convenção: assim cada número tem um único jeito de ser escrito e fica fácil comparar tamanhos olhando o expoente."),
  ("Por que comparar com 3,16 para a ordem de grandeza?", "Porque 3,16 ≈ √10 é o \"meio\" entre $10^0$ e $10^1$ numa escala de potências: acima disso, o número está mais perto da potência seguinte."),
  ("Ao multiplicar, somo ou multiplico os expoentes?", "Soma: $10^3 \\times 10^5 = 10^8$. Os expoentes só se multiplicam quando se eleva uma potência a outra, $(10^3)^2 = 10^6$."),
  ("Para que serve isso fora da Física?", "Em química (quantidade de partículas), biologia (tamanho de células), informática (bytes), economia (orçamentos de bilhões)."),
 ],
 EXEMPLOS_EXTRA=[
  ("Escreva em notação científica: 0,00045 m e 384 000 km.",
   "$4{,}5 \\times 10^{-4}$ m; $3{,}84 \\times 10^{5}$ km."),
  ("Estime a ordem de grandeza do número de batidas do coração em 70 anos, a 70 batidas por minuto.",
   "$70 \\cdot 60 \\cdot 24 \\cdot 365 \\cdot 70 \\approx 2{,}6 \\times 10^{9}$; como 2,6 < 3,16, OG $= 10^{9}$ (cerca de bilhões de batidas)."),
 ],
 EXPERIMENTO=dict(
  titulo="Medindo o que a régua não mede",
  tempo="1 período em grupos de 4",
  pergunta="Como medir a espessura de uma folha de papel, se ela é muito menor que o menor traço da régua?",
  hipoteses="- \"Não dá para medir com régua.\"\n- \"Uma folha tem uns 0,1 mm.\"\n- \"Medir muitas folhas juntas dá um resultado melhor.\"",
  materiais="Pacote de folhas sulfite (resma de 500 folhas, com a gramatura na embalagem), livro grosso, régua, grãos de arroz, linha de costura, lápis.",
  seguranca="Atividade segura.",
  procedimento="1. Meça a espessura de 100 folhas apertadas e divida por 100. Repita com 200 e com a resma inteira (500).\n2. Faça o mesmo com as páginas de um livro (conte as folhas, não as páginas).\n3. Enfileire 20 grãos de arroz encostados, meça e divida por 20.\n4. Enrole a linha 20 voltas num lápis, bem juntinhas, meça a largura e calcule a espessura da linha.\n5. Escreva todos os resultados em metros e em notação científica.",
  tabela=(["Objeto", "Medida do conjunto (mm)", "Nº de unidades", "Medida de 1 (m)", "Notação científica"], 5),
  analise="1. Por que medir muitas folhas juntas melhora a medida?\n2. As medidas com 100, 200 e 500 folhas deram o mesmo valor por folha?\n3. Qual a ordem de grandeza da espessura de uma folha? E de um grão de arroz?\n4. Quantas folhas seriam necessárias para atingir a altura da sua sala?",
  esperado="Uma folha sulfite comum tem cerca de 0,1 mm = 1 × 10⁻⁴ m (OG 10⁻⁴ m); o arroz, alguns milímetros (OG 10⁻² m). Medir o conjunto divide o erro da régua pelo número de unidades. Para 3 m de altura, cerca de 3 × 10⁴ folhas.",
  retomada="- **Notação científica** e unidades.\n- **Ordem de grandeza** e estimativas.\n- Reduzir o erro de medida.",
  sem_laboratorio="Use a régua de potências de 10 da aula: posicione 8 objetos (bactéria, celular, prédio, estádio, Lua...) e escreva a ordem de grandeza de cada um.",
 ),
 PLANO_B="Desenhe a régua de potências de 10 (Quadro) e faça um jogo de estimativas: a turma estima e depois calcula (número de grãos num quilo de arroz, segundos num ano).",
 SAIDA="\"Escreva 0,0072 em notação científica e dê sua ordem de grandeza.\" ($7{,}2 \\times 10^{-3}$; OG $10^{-2}$.)",
)

GUIAS['fake-news-ciencia'] = dict(
 OBJETIVO="Reconhecer características de desinformação científica, aplicar perguntas de checagem a fontes e usar estimativas físicas para avaliar afirmações.",
 PRE_REQUISITOS="Notação científica (para as estimativas).",
 QUADROS=[("Quadro 1 · Fake news na ciência", r"""
## O que é

**Fake news científica:** informação falsa feita para parecer ciência, ou uma pesquisa verdadeira contada de forma **distorcida** (exagero, conclusão errada, fora de contexto).

## Por que se espalha?

- **Aparência científica:** jaleco, gráficos, "estudo comprova", termos difíceis.
- **Emoção:** medo, raiva, surpresa fazem compartilhar sem pensar.
- **Novidade:** um estudo de 2018, com cerca de 126 mil histórias no Twitter, mostrou que as falsas se espalhavam mais rápido e mais longe que as verdadeiras.

## Antes de compartilhar, pergunte

1. **Quem disse?** É especialista no assunto? Tem interesse em vender algo?
2. **Onde foi publicado?** Revista científica, universidade, órgão oficial, ou só redes sociais?
3. **Outras fontes confirmam?** Procure em sites de checagem e em veículos diferentes.
4. **Qual é a evidência?** Quantas pessoas no estudo? É um estudo só? **Faz sentido fisicamente?**
5. **Mexe com a minha emoção?** Urgência, "repasse a todos" e "a mídia esconde" são sinais de alerta.

## A ciência se corrige

Um estudo de 1998, com só 12 crianças, ligou vacina a autismo. Estudos muito maiores não confirmaram, descobriu-se fraude e o artigo foi **retirado** em 2010. A correção faz parte da ciência.

## A Física checa

"A Muralha da China é vista da Lua a olho nu." Largura de cerca de 6 m vista a $3{,}84 \times 10^{8}$ m:

$$\frac{6}{3{,}84 \times 10^{8}} \approx 1{,}6 \times 10^{-8}$$

É como enxergar um fio de cabelo a cerca de 6 km de distância: **impossível** a olho nu.

**Atenção:** ser publicado na internet não é ser científico · um único estudo pequeno não prova nada sozinho.
""")],
 DUVIDAS=[
  ("Se um médico ou cientista falou, é verdade?", "Não necessariamente. Vale a evidência apresentada e se outros especialistas confirmam. Um especialista fora da sua área, ou com interesse em vender algo, pode errar."),
  ("A ciência muda de ideia; então não dá para confiar?", "Mudar com novas evidências é justamente o que a torna confiável. O que tem muitas evidências acumuladas raramente muda por inteiro."),
  ("Se muita gente compartilhou, deve ser verdade?", "Não. Quantidade de compartilhamentos mede alcance, não veracidade; notícias falsas costumam se espalhar até mais rápido."),
  ("Como saber se um site é confiável?", "Veja quem assina, se cita fontes verificáveis, se é de universidade, órgão oficial ou veículo com correções públicas; desconfie de sites que só existem para viralizar."),
  ("Agência de checagem também pode errar?", "Pode, por isso elas mostram as fontes usadas. Compare mais de uma e veja o raciocínio, não só o selo \"falso\"."),
 ],
 EXEMPLOS_EXTRA=[
  ("Um vídeo diz que um asteroide \"passará a 400 mil km da Terra e pode atingir o planeta\". O que a distância indica?",
   "$4 \\times 10^{5}$ km é mais que a distância da Lua ($3{,}84 \\times 10^{5}$ km): passa longe. A manchete usa um número real para causar medo."),
  ("Uma postagem anuncia um \"gerador que produz mais energia do que consome, sem combustível\". Que princípio físico ele contraria?",
   "A conservação da energia: nenhuma máquina tira energia do nada nem tem rendimento acima de 100%. É sinal claro de golpe ou erro."),
 ],
 EXPERIMENTO=dict(
  titulo="Investigação de manchetes",
  tempo="1 período em grupos de 4",
  pergunta="Usando as perguntas de checagem e uma estimativa física, conseguimos decidir se uma manchete é confiável?",
  hipoteses="- \"Dá para saber só pelo título.\"\n- \"Se tem números, é científico.\"\n- \"Com as 5 perguntas, sempre se chega a uma conclusão.\"",
  materiais="Cartões com 6 manchetes preparadas pelo professor (3 verdadeiras, 3 falsas ou distorcidas, todas com números conferíveis), celular com internet por grupo (opcional), calculadora, roteiro das 5 perguntas.",
  seguranca="Não compartilhe nas redes os conteúdos analisados. Não use manchetes que exponham pessoas reais da comunidade.",
  procedimento="1. Cada grupo recebe 2 manchetes e escreve, antes de pesquisar, se acha verdadeira ou falsa e por quê.\n2. Aplique as 5 perguntas de checagem (quem, onde, outras fontes, evidência, emoção).\n3. Faça uma estimativa física para testar o número principal da manchete (ordem de grandeza, conservação da energia, distância, tempo).\n4. Dê o veredito (confiável, enganosa, falsa, sem evidência suficiente) e apresente em 2 min.",
  tabela=(["Manchete", "Palpite inicial", "Pergunta que mais ajudou", "Estimativa física", "Veredito"], 6),
  analise="1. Quantos palpites iniciais estavam certos?\n2. Que sinal de alerta apareceu mais nas falsas?\n3. A estimativa física foi suficiente sozinha? Quando não foi?\n4. Escreva uma regra pessoal para antes de compartilhar.",
  esperado="Os palpites iniciais erram com frequência; as perguntas de checagem e as estimativas resolvem a maioria dos casos. Alguns casos ficam como \"sem evidência suficiente\", o que também é uma conclusão válida.",
  retomada="- Critérios de **fonte confiável** (CE3: comunicar e avaliar informações).\n- **Estimativa** física como ferramenta de checagem.\n- Ciência como processo que se corrige.",
  sem_laboratorio="A atividade funciona com cartões impressos ou escritos no quadro, sem internet: a checagem se apoia nas perguntas e nas contas.",
 ),
 PLANO_B="Escreva no quadro as 5 perguntas e faça a conta da Muralha da China com a turma; depois, cada aluno inventa uma manchete falsa e o colega aponta o sinal de alerta.",
 SAIDA="\"Cite duas perguntas que você deve fazer antes de compartilhar uma notícia científica.\" (Quem disse? Onde foi publicado? Outras fontes confirmam? Qual a evidência?)",
)

D_CICLO = d('0 0 330 90', ''.join(p(f'M{x-32} {y-11}h64v22h-64z', 1.5) + t(x, y + 4, n, tam=9) for x, y, n in ((45, 20, 'pergunta'), (165, 20, 'hipótese'), (285, 20, 'previsão'), (285, 70, 'teste'), (165, 70, 'conclusão'), (45, 70, 'revisão')))
    + s(77, 20, 133, 20, 1.5) + s(197, 20, 253, 20, 1.5) + s(285, 31, 285, 59, 1.5) + s(253, 70, 197, 70, 1.5) + s(133, 70, 77, 70, 1.5) + s(45, 59, 45, 31, 1.5), 330)

GUIAS['ciencia-construcao-humana'] = dict(
 OBJETIVO="Compreender a ciência como atividade humana, coletiva, diversa e revisável, baseada em evidências testáveis, e diferenciar teoria científica de palpite.",
 PRE_REQUISITOS="Nenhum.",
 QUADROS=[("Quadro 1 · A ciência como construção humana", r"""
## O que é ciência

Forma de conhecer o mundo baseada em **evidências**, feita por **pessoas**, de forma **coletiva** e **revisável**.

## Como funciona
""" + D_CICLO + r"""
- Uma ideia só é científica se puder ser **testada**: precisa fazer previsões que poderiam dar errado.
- Um resultado só é aceito depois de **criticado** por outros pesquisadores e **repetido** por outras equipes.

## Três características

- **Coletiva:** cada pessoa se apoia no trabalho de outras. Ex.: a primeira imagem de um buraco negro (2019) envolveu mais de 200 pesquisadores de vários países.
- **Revisável:** novas evidências mudam o que sabemos. Ex.: em 2006, Plutão foi reclassificado como planeta anão.
- **Diversa:** muitos povos contribuíram. Ex.: astronomia da Babilônia, o zero dos matemáticos da Índia, os estudos de óptica de Ibn al-Haytham, a astronomia dos Tupinambá, Marie Curie (radioatividade), César Lattes (méson pi).

## Teoria × palpite

- No dia a dia, "teoria" é um **palpite**.
- Na ciência, **teoria** é uma explicação **testada muitas vezes** e apoiada por **muitas evidências** (teoria da gravitação, teoria da evolução).

## Por que confiar?

Evidências · repetição por outras equipes · revisão por pares · honestidade sobre o que **ainda não se sabe**.

**Atenção:** ciência não é uma lista de verdades prontas: é um método de perguntar e testar · errar e corrigir faz parte do processo.
""")],
 DUVIDAS=[
  ("Se a ciência muda, como pode ser confiável?", "Ela muda quando aparecem evidências melhores, e o que já foi muito testado tende a permanecer, com ajustes. Saber que pode corrigir-se é uma força, não uma fraqueza."),
  ("\"É só uma teoria\" quer dizer que não foi provado?", "Não. Na ciência, teoria é o nível mais alto de explicação, apoiado por muitas evidências. Não é um palpite."),
  ("Ciência é só coisa de europeus?", "Não. Povos da Mesopotâmia, Índia, China, mundo árabe, África e Américas produziram conhecimentos fundamentais. A história contada costuma esquecer muitos deles."),
  ("Um cientista sozinho pode descobrir algo?", "Pode ter uma ideia nova, mas ela só é aceita depois de ser testada e confirmada por outros. Toda descoberta se apoia em trabalhos anteriores."),
  ("Tudo que não pode ser testado é mentira?", "Não. Só está fora do que a ciência consegue avaliar. Crenças, valores e arte têm outros critérios."),
 ],
 EXEMPLOS_EXTRA=[
  ("Por volta de 240 a.C., Eratóstenes notou que, num mesmo dia ao meio-dia, a sombra no Egito fazia um ângulo de cerca de 7,2° numa cidade e nenhum em outra. Se as cidades distam cerca de 800 km, qual a volta da Terra?",
   "7,2° é 1/50 de 360°; a volta é cerca de $50 \\cdot 800 = 40\\,000$ km, muito perto do valor atual, com observação e geometria."),
  ("Uma pessoa diz: \"meu amuleto me dá sorte, mas só funciona quando ninguém está testando\". Essa ideia é científica?",
   "Não, porque foi feita para não poder ser testada: nenhum resultado poderia mostrar que está errada."),
 ],
 EXPERIMENTO=dict(
  titulo="A caixa-preta",
  tempo="1 período em grupos de 4",
  pergunta="Sem abrir, dá para descobrir o que há dentro de uma caixa fechada? Como o grupo chega a um modelo e o defende?",
  hipoteses="- \"Sem abrir, é impossível saber.\"\n- \"Basta sacudir para descobrir.\"\n- \"Grupos diferentes chegarão ao mesmo modelo.\"",
  materiais="Caixas de sapato fechadas com fita, preparadas pelo professor, com objetos e divisórias de papelão dentro (uma bolinha, um clipe, um ímã, uma moeda; uma parede no meio); ímã, régua e balança de cozinha disponíveis para \"testes\".",
  seguranca="Não abra nem rasgue as caixas. Nada cortante dentro delas.",
  procedimento="1. Observe a caixa sem abrir: incline, sacuda devagar, escute, pese, aproxime o ímã.\n2. Registre cada observação e o que ela sugere.\n3. Desenhe um modelo do interior e escreva uma previsão testável (\"se inclinarmos para a esquerda, vamos ouvir...\").\n4. Teste a previsão e ajuste o modelo.\n5. Troque de caixa com outro grupo e compare modelos. Ao final, o professor decide se abre ou não as caixas (na ciência, nem sempre se pode \"abrir\").",
  tabela=(["Teste feito", "O que observamos", "O que isso sugere"], 6),
  analise="1. Qual foi o modelo final do grupo? Ele mudou durante a atividade?\n2. Os dois grupos que analisaram a mesma caixa concordaram? Como resolveram as diferenças?\n3. Quais partes do modelo têm mais evidências? Quais são suposições?\n4. Que relação essa atividade tem com o estudo do átomo ou do interior da Terra?",
  esperado="Os grupos conseguem modelos parciais e os revisam com novos testes. Grupos diferentes podem chegar a modelos diferentes, e a discussão das evidências aproxima as conclusões. É assim que a ciência estuda o que não se pode ver diretamente (átomo, núcleo da Terra).",
  retomada="- **Hipótese, previsão e teste.**\n- **Modelo** científico e revisão.\n- Ciência coletiva: comparar e criticar resultados.",
  sem_laboratorio="Faça a caixa-preta com uma única caixa demonstrada pelo professor: a turma propõe testes, o professor executa e todos discutem o modelo.",
 ),
 PLANO_B="Desenhe o ciclo da investigação (Quadro) e discuta o caso de Plutão: que evidência levou à mudança? Monte com a turma uma lista de contribuições de diferentes povos.",
 SAIDA="\"Qual a diferença entre teoria científica e palpite?\" (Teoria é explicação testada muitas vezes e apoiada por evidências.)",
)

D_BALAO = d('0 0 330 105', c(70, 45, 22) + c(62, 38, 2, '', '#111') + c(80, 50, 2, '', '#111') + t(70, 100, 'antes', tam=10)
    + s(110, 45, 150, 45, 2) + c(230, 45, 40) + c(214, 31, 3, '', '#111') + c(250, 59, 3, '', '#111') + l(214, 31, 250, 59, 1, '3 3') + t(230, 100, 'depois: tudo se afastou', tam=10), 330)

GUIAS['origem-vida-terra-universo'] = dict(
 OBJETIVO="Comparar narrativas de origem e modelos científicos e descrever as evidências da expansão do Universo, da idade da Terra e da origem da vida.",
 PRE_REQUISITOS="Ciência como construção humana; notação científica.",
 QUADROS=[("Quadro 1 · De onde viemos?", r"""
## Narrativas e modelos

- **Narrativas de origem** (iorubá, Guarani Mbyá e de muitos povos): dão sentido ao mundo, vêm da tradição e são preservadas entre gerações. Têm valor cultural.
- **Modelos científicos:** explicam **como e quando** o mundo se formou, a partir de observações e medidas; **mudam** com novas evidências e precisam fazer **previsões testáveis**.

## Universo: cerca de 13,8 bilhões de anos

- O Universo está em **expansão**: o próprio espaço se estica, e as galáxias distantes se afastam umas das outras.
""" + D_BALAO + r"""
- **Big Bang:** o Universo começou muito **quente e denso** e vem se expandindo e esfriando. **Não** foi uma explosão num ponto do espaço.
- **Evidências:** galáxias se afastando (Hubble, 1929) e a **radiação cósmica de fundo** (descoberta em 1965), o "eco" do Universo jovem.

## Terra: cerca de 4,5 bilhões de anos

- Formou-se de um **disco de gás e poeira** em volta do Sol jovem.
- A idade é medida pela **radioatividade** de rochas e meteoritos (relógios atômicos naturais).

## Vida

- **Vida vem de vida:** Redi (1668) e Pasteur (1859 a 1862) derrubaram a ideia de geração espontânea.
- Os fósseis mais antigos têm cerca de 3,5 bilhões de anos.
- **Como** surgiu a primeira vida ainda é uma **pergunta em aberto** da ciência.

## Calendário cósmico (toda a história do Universo = 1 ano)

Big Bang: 1º de janeiro · Terra: início de setembro · primeira vida: fim de setembro · extinção dos dinossauros: 30 de dezembro · seres humanos: 31 de dezembro, por volta das 23h48.

**Atenção:** "Big Bang" não é explosão num lugar: é a expansão do próprio espaço · "não sabemos ainda" é uma resposta científica honesta.
""")],
 DUVIDAS=[
  ("Se o Universo se expande, para onde ele se expande?", "No modelo científico, não existe um \"fora\": é o próprio espaço que se estica, aumentando as distâncias entre as galáxias."),
  ("O Big Bang foi uma explosão?", "Não no sentido comum. Não houve um centro nem um espaço vazio em volta: o Universo todo estava quente e denso e foi se expandindo."),
  ("Como sabem a idade de uma rocha se ninguém estava lá?", "Elementos radioativos se transformam num ritmo conhecido. Medindo quanto se transformou, calcula-se há quanto tempo a rocha se formou."),
  ("A ciência e as narrativas de origem brigam entre si?", "Respondem a perguntas diferentes. A ciência explica como e quando, com evidências; as narrativas tratam do sentido e da identidade de um povo. Dá para respeitar as duas."),
  ("Se ninguém sabe como surgiu a vida, a ciência falhou?", "Não. Admitir o que não se sabe é parte da ciência. Há hipóteses sendo testadas em laboratório."),
 ],
 EXEMPLOS_EXTRA=[
  ("No calendário cósmico, toda a história do Universo (13,8 bilhões de anos) cabe em 1 ano. Quantos anos reais vale 1 dia do calendário?",
   "$13{,}8 \\times 10^{9}/365 \\approx 3{,}8 \\times 10^{7}$ anos: cerca de 38 milhões de anos por dia."),
  ("A luz da galáxia de Andrômeda leva cerca de 2,5 milhões de anos para chegar até nós. O que isso significa para quem a observa hoje?",
   "Vemos Andrômeda como ela era há 2,5 milhões de anos: olhar longe no espaço é olhar para o passado."),
 ],
 EXPERIMENTO=dict(
  titulo="O Universo no balão",
  tempo="1 período em grupos de 4",
  pergunta="Num balão que enche, como as distâncias entre pontos desenhados mudam? Os pontos mais distantes se afastam mais rápido?",
  hipoteses="- \"Todos os pontos se afastam igual.\"\n- \"Existe um ponto que fica no centro, parado.\"\n- \"Os mais distantes se afastam mais.\"",
  materiais="Balões grandes, caneta permanente, fita métrica de costura (ou barbante e régua).",
  seguranca="Atividade segura. Não encha demais o balão.",
  procedimento="1. Encha o balão um pouco e desenhe 6 pontos (\"galáxias\"). Escolha um como \"nossa galáxia\" (A).\n2. Meça com a fita a distância de A até cada ponto, sobre a superfície.\n3. Encha mais o balão (alguns sopros) e meça de novo.\n4. Calcule quanto cada distância aumentou.\n5. Repita escolhendo outro ponto como \"nossa galáxia\".",
  tabela=(["Ponto", "Distância antes (cm)", "Distância depois (cm)", "Aumento (cm)", "Aumento ÷ distância antes"], 5),
  analise="1. Quais pontos se afastaram mais de A?\n2. O aumento dividido pela distância inicial ficou parecido para todos? O que isso significa?\n3. Escolhendo outro ponto como referência, o resultado mudou?\n4. Onde fica o \"centro\" da expansão na superfície do balão?",
  esperado="Os pontos mais distantes se afastam mais (aumento proporcional à distância, como na lei de Hubble). Qualquer ponto escolhido vê os outros se afastando do mesmo jeito: não há centro na superfície. O modelo tem limites: o balão tem um \"dentro\", o Universo não.",
  retomada="- **Expansão do Universo** e afastamento das galáxias.\n- Não há centro da expansão.\n- Limites de um **modelo**.",
  sem_laboratorio="Use a animação de expansão da aula: escolha uma galáxia, meça a distância a outras em dois instantes e confira que as mais distantes se afastam mais.",
 ),
 PLANO_B="Desenhe o calendário cósmico numa linha ocupando todo o quadro e peça para a turma localizar os eventos antes de revelar.",
 SAIDA="\"Cite uma evidência de que o Universo está em expansão.\" (Galáxias se afastando ou radiação cósmica de fundo.)",
)
