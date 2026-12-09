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
