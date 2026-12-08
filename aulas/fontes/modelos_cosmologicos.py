from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "modelos-cosmologicos"
SERIE = "2-serie"
TITULO = "Modelos cosmológicos"
DURACAO_MIN = 50
COBERTURA = """1 período (cerca de 50 min). Retoma a origem do Universo (1ª série) com foco nos modelos e nas evidências:
Einstein (1917, estático), Friedmann (1922) e Lemaître (1927, expansão), Hubble (1929); lei de Hubble-Lemaître v = H·d
(H ≈ 70 km/s por megaparsec ≈ 21 km/s por milhão de anos-luz; 1/H ≈ 14 bilhões de anos); Big Bang × Estado estacionário (1948)
e a radiação de fundo (descoberta publicada em 1965, 2,7 K); modelo atual (13,8 bilhões de anos, expansão acelerada).
Erro central: Big Bang como explosão num ponto; não há centro.
EM13CNT201FIS/ES, EM13CNT204FISb/ES, EM13CNT301FISc/ES (2ª série · 1º tri, Astronomia e Cosmologia)."""
SCRIPTS = ["expansao.js"]

SIM = r'''<div class="sim-ep" data-expansao>
   <canvas class="card cena" style="height:clamp(260px,56vh,430px)" data-ex-cena aria-label="Galáxias num espaço que se estica, vistas a partir de uma galáxia escolhida"></canvas>
   <div>
    <p style="margin:0 0 .2em"><strong>Escolha a "nossa" galáxia:</strong></p>
    <div class="btns"><button class="btn primary" data-ex-ref="0">A</button><button class="btn" data-ex-ref="1">B</button><button class="btn" data-ex-ref="2">C</button><button class="btn" data-ex-play>❚❚ Pausar</button></div>
    <p class="pista-leitura" data-ex-leitura></p>
    <canvas class="card graf" style="height:clamp(130px,26vh,200px)" data-ex-graf aria-label="Velocidade de afastamento pela distância: os pontos formam uma reta"></canvas>
    <p class="hint">A grade é o próprio espaço esticando. As galáxias não voam pelo espaço: a distância entre elas cresce.</p>
   </div>
  </div>'''

TABELA = r'''<table class="compare" style="font-size:.8em">
 <thead><tr><th></th><th>Big Bang</th><th>Estado estacionário</th></tr></thead>
 <tbody><tr><td>Quem defendia</td><td>Lemaître, Gamow e outros</td><td>Bondi, Gold e Hoyle (1948)</td></tr>
 <tr><td>O Universo teve começo?</td><td>Sim: era quente e denso</td><td>Não: sempre existiu</td></tr>
 <tr><td>Como lida com a expansão</td><td>Tudo se afasta e esfria</td><td>Matéria nova surge e mantém tudo igual</td></tr>
 <tr><td>Previsão testável</td><td>Restou uma radiação fria em todas as direções</td><td>Não há essa radiação</td></tr>
 <tr><td>Resultado</td><td colspan="2">Em 1965, a radiação de fundo (cerca de 2,7 K) foi detectada: vitória do Big Bang.</td></tr></tbody></table>
 <p class="frag" style="font-size:.8em;margin-top:.5em">Curiosidade: o nome "Big Bang" foi dado por Hoyle, crítico da ideia, num programa de rádio em 1949.</p>'''

SLIDES = [
 capa("Física · 2ª série · Astronomia e Cosmologia", "Modelos<br>cosmológicos", "Como sabemos que o Universo se expande e que teve um começo.",
      "EM13CNT201FIS/ES · EM13CNT204FISb/ES · EM13CNT301FISc/ES"),

 previsao("As galáxias se afastam de nós. Estamos no centro do Universo?",
          ["Sim: tudo foge de nós.", "Não: de qualquer galáxia se vê o mesmo.", "Não: o centro é o Sol.", "Sim: o Big Bang foi aqui."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['observatorio'] + '</span>'),

 livre("História", "Modelos do Universo no século 20",
       '<div style="width:min(100%,130vh);margin:0 auto">' + FIGS['linha_cosmologia'].replace('class="illus"', 'class="illus" style="width:100%;max-width:none;max-height:none;height:auto"') + '</div>'
       + '<p class="frag" style="margin-top:.6em">Um <strong>modelo cosmológico</strong> descreve o Universo inteiro: do que é feito, como muda e qual sua idade. Cada modelo é testado com observações.</p>',
       rotulo="Linha do tempo dos modelos cosmológicos"),

 conceito("A lei de Hubble-Lemaître",
          "A luz das galáxias distantes chega \"esticada\" para o vermelho: elas estão se afastando. E quanto mais longe, mais rápido.",
          ["Lemaître previu (1927) e Hubble mediu (1929). Em 2018, a União Astronômica Internacional recomendou chamar de lei de Hubble-Lemaître.",
           "Valor atual: cerca de 70 km/s por megaparsec, ou cerca de <strong>21 km/s a cada milhão de anos-luz</strong>.",
           "Não é que as galáxias voem pelo espaço: o <mark>próprio espaço</mark> estica."],
          formula=("Lei de Hubble-Lemaître", r"\(v = H_0 \cdot d\)", [(r"\(v\)", "velocidade de afastamento"), (r"\(d\)", "distância"), (r"\(H_0\)", "constante de Hubble")]),
          rotulo="Conceito: lei de Hubble-Lemaître"),

 livre("Simulação", "O espaço se expande", SIM, rotulo="Simulação: expansão e ausência de centro"),

 exemplo("Velocidade e idade do Universo",
         r"<p>Use \(H_0 \approx 21\) km/s a cada milhão de anos-luz.</p>",
         [("Galáxia a 100 milhões de anos-luz:", r"\(v = 21\times100 \approx 2\,100\) km/s"),
          ("Voltando o filme:", r"se a velocidade fosse sempre a mesma, tudo estaria junto há \(t = d/v = 1/H_0\)"),
          (r"Com \(H_0 = 70\) km/s/Mpc:", r"\(t \approx 14\) bilhões de anos"),
          ("Leitura:", r"muito perto da idade medida hoje: <strong>13,8 bilhões de anos</strong>.")],
         rotulo="Exemplo resolvido: lei de Hubble-Lemaître e idade"),

 livre("Duas ideias em disputa", "Big Bang × Estado estacionário", TABELA, rotulo="Comparação: Big Bang e Estado estacionário"),

 conceito("O modelo aceito hoje",
          "O Universo começou muito quente e denso há cerca de <mark>13,8 bilhões de anos</mark> e vem se expandindo e esfriando desde então.",
          ["A radiação de fundo é a luz de quando o Universo ficou transparente, poucas centenas de milhares de anos após o início.",
           "A expansão está <strong>acelerando</strong> (energia escura, 1998).",
           "Se continuar assim, o Universo seguirá se expandindo e esfriando para sempre.",
           "Ainda não sabemos o que aconteceu no instante inicial: é uma pergunta em aberto."],
          rotulo="Conceito: modelo atual"),

 mitos([("O Big Bang foi uma explosão num ponto, e as galáxias voam a partir dali.",
         "Não foi uma explosão <strong>no</strong> espaço: foi a expansão <strong>do</strong> espaço, que acontece em todo lugar ao mesmo tempo."),
        ("Se tudo se afasta de nós, estamos no centro.",
         "De qualquer galáxia se vê a mesma coisa. Não há centro, assim como não há centro na superfície de um balão.")]),

 pergunta("Pão de passas", "Um pão com passas cresce no forno e dobra de tamanho. Vista de uma passa, as outras passas…",
          ["ficam paradas.", "se afastam; as mais distantes se afastam mais rápido.", "se afastam todas com a mesma velocidade.", "se aproximam."], 1,
          "Todas as distâncias dobram no mesmo tempo: quem estava mais longe percorre mais distância, logo é mais rápido. É a lei de Hubble-Lemaître."),

 livre("Voltando à aposta", "Não há centro",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Como o espaço inteiro se expande, um observador em qualquer galáxia vê as outras se afastando, as mais distantes mais rápido.</p>
    <p class="frag">A sensação de "estar no centro" aparece para todos; por isso ela não prova nada sobre um centro.</p>
   </div><div style="max-width:240px">''' + FIGS['observatorio'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Expansão", "O espaço estica; não há centro nem borda visível."),
          ("Hubble-Lemaître", "v = H₀·d; voltar o filme dá cerca de 14 bilhões de anos."),
          ("Evidência", "A radiação de fundo (1965) decidiu a favor do Big Bang."),
          ("Hoje", "13,8 bilhões de anos e expansão acelerando.")]),
]
