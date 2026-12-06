# Fontes de verificação: Cinemática e Dinâmica (1ª série)

As aulas, questões, figuras e simulações são próprias. As referências abaixo serviram para conferir fatos e valores, não para copiar textos, questões ou imagens.

## Queda livre e lançamento vertical

- [NASA: The Apollo 15 Hammer-Feather Drop](https://nssdc.gsfc.nasa.gov/planetary/lunar/apollo_15_feather_drop.html): em 1971, na Lua, um martelo e uma pena soltos juntos chegaram juntos ao chão.
- Valor de g: cerca de 9,8 m/s² na superfície da Terra; nas contas escolares, 10 m/s².

Cuidados didáticos: em `queda.js`, a resistência do ar é proporcional a v², com velocidades terminais escolhidas para a didática (60 m/s para a bola de boliche e 2 m/s para a folha), não medidas. A animação é 2 vezes mais lenta que o tempo físico. As marcas são a cada 0,2 s.

## Gráficos do MU e do MUV

Conteúdo conceitual (inclinação e área), sem fatos históricos. Em `graficos.js`, as cinco histórias usam valores escolares (por exemplo, freada de 12 m/s com a = −2 m/s²) e o intervalo de 6 s.

## Vetores

Conteúdo matemático, sem fatos históricos. Valores trigonométricos usados: cos 30° ≈ 0,87, sen 30° = 0,50, cos 60° = 0,50; e os valores escolares aproximados cos 37° = 0,80 e sen 37° = 0,60 (triângulo 3-4-5), informados no enunciado.

## Velocidade e aceleração vetoriais

Conteúdo conceitual, sem fatos históricos. Em `curva.js`, pista de raio 50 m, rapidez de 5 a 20 m/s e, no modo "acelerando", aceleração tangencial de 1 m/s² (limite de 25 m/s). A seta verde mostra a aceleração total (centrípeta + tangencial).

## Lançamento horizontal e oblíquo

Sem fatos históricos na aula (a independência dos movimentos é apresentada sem atribuição). `lancamento.js` usa g = 10 m/s², sem ar, câmera lenta 2×, marcas a cada 0,2 s. Alcance máximo a 45° vale apenas para saída e chegada no mesmo nível, sem ar: o slide diz isso.

## Força e as Leis de Newton (partes 1 e 2)

- Dividida em duas aulas pela regra de dimensionamento: as três leis com simulações e exemplos passam de 50 min.
- Nenhuma data histórica nos slides. "Segurar 1 kg exige cerca de 10 N" usa g ≈ 10 m/s² (9,8 m/s² no valor padrão).
- `forcas.js`: g = 10 m/s²; μe = 0,4 e μc = 0,3 por padrão (ajustáveis por data-mue e data-muc). `acao-reacao.js`: empurrão de 0,5 s, gelo sem atrito.

## Peso, normal e força elástica

- Gravidade na superfície da Lua ≈ 1,62 m/s² e de Marte ≈ 3,7 m/s² (média 3,73; NASA, fichas planetárias "Moon Fact Sheet" e "Mars Fact Sheet", nssdc.gsfc.nasa.gov). Nos slides: 1,6 e 3,7; Terra 10 (escolar; padrão 9,80665).
- `mola.js`: molas de 10, 25 e 50 N/m; massas até 500 g; o gráfico só guarda pontos de equilíbrio.

## Força de atrito

Sem fatos históricos. Coeficientes são valores escolares ilustrativos (μe = 0,4 e μc = 0,3 na simulação; μc = 0,7 para pneu em asfalto seco na lista, ordem de grandeza usual). A menção ao ABS é qualitativa: roda sem travar usa atrito estático, maior que o cinético.

## Aplicações: blocos, polias e Máquina de Atwood

A frase "a máquina foi usada para estudar a queda em câmera lenta" é geral e não cita datas: a máquina leva o nome de George Atwood, que a descreveu em "A Treatise on the Rectilinear Motion and Rotation of Bodies" (Cambridge, 1784) para demonstrar as leis de Newton (Caltech Archives; MacTutor, St Andrews). `atwood.js`: fio e polia ideais, sem atrito, g = 10 m/s².
