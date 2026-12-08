from montar_aula import *
from figuras_3serie import FIG as FIGS

SLUG = "inducao-lei-lenz"
SERIE = "3-serie"
TITULO = "Indução eletromagnética e Lei de Lenz"
DURACAO_MIN = 52
COBERTURA = """1 período (cerca de 52 min). Fluxo magnético (Φ = BA cos θ), indução (Faraday, 1831): só há corrente quando o fluxo varia;
fem média ε = −N ΔΦ/Δt; Lei de Lenz (a corrente se opõe à variação); exemplos: ímã no cano de alumínio, freio magnético, carregador por
indução. EM13CNT103FIS/ES, EM13CNT107, EM13CNT309FIS/ES (3ª série · 3º tri). Pré-requisitos: Campo de correntes e Força magnética."""
SCRIPTS = ["inducao.js"]

SIM = r'''<div class="sim-ep" data-inducao>
   <canvas class="card cena" style="height:clamp(250px,52vh,410px)" data-in-cena aria-label="Ímã que pode ser arrastado perto de uma bobina ligada a um galvanômetro"></canvas>
   <div>
    <div class="btns"><button class="btn" data-in-auto>Vai e vem</button><button class="btn" data-in-parar>Parar</button></div>
    <div class="ctrl"><label>Voltas da bobina: <output data-in-o-n></output></label><input type="range" min="50" max="400" step="50" value="200" data-in-n></div>
    <p class="pista-leitura" data-in-leitura></p>
    <p class="hint">Arraste o ímã para dentro e para fora da bobina. Depois deixe-o parado dentro dela.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 3ª série · Magnetismo", "Indução<br>eletromagnética", "Fluxo que muda gera corrente: Faraday e Lenz.",
      "EM13CNT103FIS/ES · EM13CNT107 · EM13CNT309FIS/ES"),

 previsao("Um ímã cai dentro de um cano de alumínio (que não é atraído por ímãs). Ele cai:",
          ["como fora do cano.", "bem mais devagar.", "mais rápido.", "e fica grudado."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['cano_ima'] + '</span>'),

 conceito("Fluxo magnético",
          "O fluxo mede <mark>quantas linhas de campo atravessam</mark> uma superfície, como uma espira.",
          ["Aumenta com o campo mais forte e com a área maior.",
           "Depende do ângulo: máximo com a espira de frente para o campo, zero com ela de lado.",
           "Unidade: weber (Wb) = T·m²."],
          formula=("Fluxo", r"\(\Phi = B\,A\,\cos\theta\)", [(r"\(\theta\)", "ângulo entre B e a reta perpendicular à espira")]),
          rotulo="Conceito: fluxo"),

 conceito("A descoberta de Faraday",
          "Em 1831, Faraday mostrou: aparece corrente numa bobina <mark>quando o fluxo através dela varia</mark>.",
          ["Ímã aproximando ou afastando, bobina girando, corrente ligando ou desligando: o fluxo varia.",
           "Ímã parado dentro da bobina: o fluxo não varia, <strong>sem corrente</strong>.",
           "Mudança mais rápida e mais voltas: tensão maior."],
          formula=("Lei de Faraday (fem média)", r"\(\varepsilon = -N\,\dfrac{\Delta\Phi}{\Delta t}\)", [(r"\(N\)", "número de voltas"), (r"\(\varepsilon\)", "volt (V)")]),
          rotulo="Conceito: Faraday"),

 livre("Simulação", "Ímã e bobina", SIM, rotulo="Simulação: indução"),

 conceito("Lei de Lenz",
          "A corrente induzida tem o sentido que <mark>se opõe à variação</mark> que a criou. O sinal negativo da Lei de Faraday indica isso.",
          ["Aproximar o N do ímã: a bobina cria um N na face próxima e repele o ímã.",
           "Afastar: a bobina cria um S e puxa o ímã de volta.",
           "É a conservação da energia: para gerar corrente, alguém precisa fazer trabalho."],
          rotulo="Conceito: Lenz"),

 exemplo("Tensão induzida",
         r"<p>Uma bobina de 200 voltas tem área de 15 cm². Um ímã leva o campo dentro dela de 0 a 0,20 T em 0,10 s. Qual a tensão média induzida?</p>",
         [("Fluxo final:", r"\(\Phi = 0{,}20\cdot15\times10^{-4} = 3{,}0\times10^{-4}\) Wb"),
          ("Variação:", r"\(\Delta\Phi = 3{,}0\times10^{-4}\) Wb em \(0{,}10\) s"),
          ("Faraday:", r"\(|\varepsilon| = 200\cdot\dfrac{3{,}0\times10^{-4}}{0{,}10} = 0{,}60\) V"),
          ("Leitura:", r"fazendo o mesmo em 0,05 s, a tensão dobra: 1,2 V.")],
         rotulo="Exemplo resolvido: Faraday"),

 conceito("Indução no dia a dia",
          "Quase toda a energia elétrica que usamos vem da indução.",
          ["<strong>Usinas</strong>: turbinas giram bobinas entre ímãs (ou ímãs dentro de bobinas).",
           "<strong>Carregador por indução</strong> e fogão de indução: corrente variável numa bobina induz corrente em outra peça.",
           "<strong>Freio magnético</strong> de trens e montanhas-russas: correntes induzidas no metal freiam sem atrito.",
           "Leitores de cartão por aproximação e detectores de metal."],
          rotulo="Conceito: aplicações"),

 mitos([("Um ímã parado dentro da bobina gera corrente.",
         "Só a <strong>variação</strong> do fluxo gera corrente. Parado, o ponteiro fica no zero."),
        ("A corrente induzida ajuda o movimento do ímã.",
         "Ela sempre <strong>se opõe</strong> à variação (Lenz). Se ajudasse, teríamos energia de graça.")]),

 pergunta("Mais rápido", "Você aproxima um ímã de uma bobina com o dobro da rapidez (mesmo ímã, mesma bobina). A tensão induzida média:",
          ["fica igual.", "dobra.", "cai pela metade.", "fica zero."], 1,
          "Mesma ΔΦ em metade do tempo: ε = N ΔΦ/Δt dobra."),

 livre("Voltando à aposta", "O cano freia o ímã",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Enquanto o ímã cai, o fluxo em cada pedaço do cano muda. Aparecem correntes induzidas no alumínio que, pela Lei de Lenz, criam campos que se opõem ao movimento: o ímã cai bem devagar.</p>
    <p class="frag">O alumínio não é atraído pelo ímã parado; o efeito só existe com movimento.</p>
   </div><div style="max-width:240px">''' + FIGS['cano_ima'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Fluxo", "Φ = BA cos θ (Wb)."),
          ("Faraday", "Fluxo variando gera tensão: ε = −N ΔΦ/Δt."),
          ("Lenz", "A corrente se opõe à variação."),
          ("Usos", "Usinas, carregadores, freios magnéticos.")]),
]
