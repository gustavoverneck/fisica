from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "espelhos-planos"
SERIE = "2-serie"
TITULO = "Reflexão e espelhos planos"
DURACAO_MIN = 50
COBERTURA = """1 período (cerca de 48 min). Leis da reflexão (i = r; raios e normal no mesmo plano), reflexão regular × difusa,
imagem no espelho plano (virtual, direita, mesmo tamanho, simétrica, troca esquerda e direita), espelho mínimo para se ver de
corpo inteiro (metade da altura, independe da distância), translação do espelho, associação de espelhos (N = 360°/α − 1).
EM13CNT205FISc/ES, EM13CNT308 (2ª série · 3º tri, Óptica)."""
SCRIPTS = ["espelho.js"]

SIM = r'''<div class="sim-ep" data-espelho>
   <canvas class="card cena" style="height:clamp(250px,54vh,410px)" data-ep-cena aria-label="Espelho plano visto de lado, com objeto, raios, olho e imagem atrás do espelho"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-ep-modo="img">Onde fica a imagem</button><button class="btn" data-ep-modo="corpo">Corpo inteiro</button></div>
    <div class="ctrl"><label>Distância até o espelho <output data-ep-o-d></output></label><input type="range" min="0.5" max="2.5" step="0.25" value="1.5" data-ep-d></div>
    <p class="pista-leitura" data-ep-leitura></p>
    <p class="hint">Linhas cheias: luz de verdade. Tracejadas: prolongamentos que o cérebro "enxerga".</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 2ª série · Óptica", "Reflexão e<br>espelhos planos", "Onde está a imagem que você vê no espelho?",
      "EM13CNT205FISc/ES · EM13CNT308"),

 previsao("Para se ver de corpo inteiro, o espelho precisa ter, no mínimo:",
          ["a sua altura.", "metade da sua altura.", "depende da distância.", "um quarto da sua altura."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['provador'] + '</span>'),

 conceito("Leis da reflexão",
          "Quando a luz reflete, o <mark>ângulo de incidência é igual ao ângulo de reflexão</mark>, medidos a partir da normal (reta perpendicular à superfície).",
          ["O raio incidente, o refletido e a normal ficam no mesmo plano.",
           "<strong>Regular</strong>: superfície lisa (espelho, água parada): os raios saem organizados e formam imagem.",
           "<strong>Difusa</strong>: superfície áspera (parede, papel): a luz se espalha. É por ela que vemos os objetos de qualquer lugar."],
          direita=FIGS['reflexao_tipos'], rotulo="Conceito: leis da reflexão"),

 conceito("A imagem no espelho plano",
          "Os raios refletidos parecem vir de um ponto <mark>atrás do espelho</mark>. Ali o cérebro \"vê\" a imagem.",
          ["<strong>Virtual</strong>: formada pelos prolongamentos dos raios; não dá para projetar numa tela.",
           "<strong>Mesmo tamanho</strong> e <strong>direita</strong> (não fica de cabeça para baixo).",
           "<strong>Simétrica</strong>: tão atrás do espelho quanto o objeto está na frente.",
           "Troca esquerda e direita: por isso \"AMBULÂNCIA\" é escrito ao contrário na frente do carro."],
          rotulo="Conceito: imagem no espelho plano"),

 livre("Simulação", "Espelho plano", SIM, rotulo="Simulação: espelho plano"),

 exemplo("Espelho para o corpo inteiro",
         r"<p>Pessoa de 1,70 m, olhos a 1,60 m do chão. Qual o menor espelho para se ver inteira? A que altura ele começa?</p>",
         [("Topo da cabeça:", r"reflete no meio entre cabeça e olhos: 1,65 m"),
          ("Pés:", r"reflete na metade da altura dos olhos: 0,80 m"),
          ("Tamanho:", r"\(1{,}65 - 0{,}80 = 0{,}85\) m, metade de 1,70 m"),
          ("Leitura:", r"85 cm de espelho, começando a 80 cm do chão, <strong>a qualquer distância</strong>.")],
         rotulo="Exemplo resolvido: espelho mínimo"),

 conceito("Mais sobre espelhos planos",
          "Algumas consequências da simetria:",
          ["Se você se afasta 1 m do espelho, a distância até a sua imagem aumenta 2 m.",
           "Dois espelhos formando um ângulo α produzem \\(N = \\dfrac{360^\\circ}{\\alpha} - 1\\) imagens (quando a conta dá inteiro). Com 90°, são 3; com 60°, são 5.",
           "Caleidoscópios usam espelhos em ângulo; periscópios usam dois espelhos paralelos inclinados a 45°."],
          rotulo="Conceito: translação e associação"),

 mitos([("A imagem fica na superfície do espelho.",
         "Ela parece estar <strong>atrás</strong>, à mesma distância que você está na frente. Por isso a câmera do celular precisa \"focar\" lá atrás."),
        ("Afastando-se do espelho, você consegue ver mais do seu corpo.",
         "O pedaço de espelho necessário é sempre metade da sua altura, a qualquer distância.")]),

 pergunta("AMBULÂNCIA", "Por que a palavra AMBULÂNCIA é pintada ao contrário na frente do veículo?",
          ["Por um erro de fábrica.", "Para ser lida corretamente pelo retrovisor de quem vai à frente.", "Para chamar mais atenção.", "Porque espelhos aumentam as letras."], 1,
          "O espelho troca esquerda e direita. Escrita ao contrário, a palavra aparece certa no retrovisor."),

 livre("Voltando à aposta", "Metade da sua altura",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Os raios do topo da cabeça e dos pés refletem nos pontos médios entre eles e os olhos. O pedaço útil do espelho é metade da altura, a qualquer distância.</p>
    <p class="frag">Faça o teste em casa: marque com fita até onde você se vê e depois mude de distância.</p>
   </div><div style="max-width:240px">''' + FIGS['provador'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Reflexão", "Ângulo de incidência = ângulo de reflexão."),
          ("Imagem", "Virtual, direita, mesmo tamanho, simétrica, troca esquerda e direita."),
          ("Corpo inteiro", "Espelho com metade da altura, a qualquer distância."),
          ("Associação", "N = 360°/α − 1 imagens.")]),
]
