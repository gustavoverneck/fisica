from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "olho-defeitos-visao"
SERIE = "2-serie"
TITULO = "O olho humano e os defeitos da visão"
DURACAO_MIN = 52
COBERTURA = """1 período (cerca de 52 min). O olho como sistema óptico (córnea e cristalino convergentes, pupila, retina; imagem real e
invertida), acomodação, ponto remoto e ponto próximo (cerca de 25 cm, valor convencional), miopia, hipermetropia, presbiopia
e astigmatismo, lentes corretivas e cálculo do grau da miopia (V = −1/PR). Texto sem orientação médica individual.
EM13CNT205FISc/ES, EM13CNT308 (2ª série · 3º tri, Óptica). Fecha a unidade. Pré-requisito: Lentes esféricas."""
SCRIPTS = ["olho.js"]

SIM = r'''<div class="sim-ep" data-olho>
   <canvas class="card cena" style="height:clamp(250px,52vh,400px)" data-ol-cena aria-label="Olho visto de lado com cristalino, retina e raios de luz"></canvas>
   <div>
    <div class="btns"><button class="btn" data-ol-tipo="normal">Normal</button><button class="btn" data-ol-tipo="miope">Míope</button><button class="btn" data-ol-tipo="hiper">Hipermétrope</button><button class="btn" data-ol-tipo="presbi">Vista cansada</button></div>
    <div class="btns"><button class="btn" data-ol-dist="6">Objeto longe</button><button class="btn" data-ol-dist="0.25">Objeto perto</button><button class="btn" data-ol-oculos>Pôr os óculos</button></div>
    <p class="pista-leitura" data-ol-leitura></p>
    <p class="hint">Modelo simplificado, fora de escala, com o erro de foco exagerado. O cristalino engorda quando o olho acomoda.</p>
   </div>
  </div>'''

TABELA = r'''<table class="compare" style="font-size:.78em">
 <thead><tr><th>Defeito</th><th>O que acontece</th><th>Vê mal</th><th>Correção</th></tr></thead>
 <tbody><tr><td><strong>Miopia</strong></td><td>olho converge demais (ou é mais longo): foco antes da retina</td><td>de longe</td><td>lente divergente (−)</td></tr>
 <tr><td><strong>Hipermetropia</strong></td><td>olho converge de menos (ou é mais curto): foco depois da retina</td><td>de perto</td><td>lente convergente (+)</td></tr>
 <tr><td><strong>Presbiopia</strong> (vista cansada)</td><td>com a idade, o cristalino perde a capacidade de acomodar</td><td>de perto</td><td>lente convergente para ler</td></tr>
 <tr><td><strong>Astigmatismo</strong></td><td>córnea com curvaturas diferentes: imagem distorcida</td><td>de longe e de perto</td><td>lente cilíndrica</td></tr></tbody></table>'''

SLIDES = [
 capa("Física · 2ª série · Óptica", "O olho humano e<br>os defeitos da visão", "Por que o míope vê bem de perto?",
      "EM13CNT205FISc/ES · EM13CNT308"),

 previsao("Quem tem miopia, sem óculos, enxerga bem…",
          ["de longe.", "de perto.", "de longe e de perto.", "nem de longe nem de perto."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['quadro_lousa'] + '</span>'),

 conceito("O olho é uma câmera",
          "A <mark>córnea</mark> e o <mark>cristalino</mark> formam uma lente convergente que projeta na <mark>retina</mark> uma imagem real, menor e invertida. O cérebro a desvira.",
          ["A <strong>pupila</strong> controla a entrada de luz, como o diafragma da câmera.",
           "<strong>Acomodação</strong>: músculos mudam a curvatura do cristalino para focar perto ou longe.",
           "Olho normal: ponto remoto no infinito; ponto próximo a cerca de 25 cm (valor de referência para adultos jovens)."],
          direita=FIGS['olho_partes'], rotulo="Conceito: o olho"),

 livre("Simulação", "Dentro do olho", SIM, rotulo="Simulação: olho e defeitos da visão"),

 livre("Os defeitos", "Defeitos da visão e como corrigir", TABELA, rotulo="Tabela: defeitos da visão"),

 exemplo("O grau da miopia",
         r"<p>Uma pessoa míope só enxerga nitidamente até 50 cm (seu ponto remoto). Qual lente ela deve usar?</p>",
         [("Objetivo:", r"a lente deve formar, de um objeto no infinito, uma imagem virtual a 50 cm"),
          ("Foco:", r"então \(f = -50\) cm \(= -0{,}50\) m (lente divergente)"),
          ("Vergência:", r"\(V = 1/f = 1/(-0{,}50) = -2{,}0\) di"),
          ("Leitura:", r"óculos de <strong>−2 graus</strong>.")],
         rotulo="Exemplo resolvido: grau da miopia"),

 conceito("Cuidados com a visão",
          "Alguns fatos para levar para casa:",
          ["Óculos não \"fortalecem\" nem \"enfraquecem\" o olho: só desviam a luz para a imagem cair na retina.",
           "Dificuldade para ler o quadro, dor de cabeça ou olhos apertados merecem consulta com profissional de saúde ocular.",
           "A receita mostra o grau em dioptrias: negativo para miopia, positivo para hipermetropia e presbiopia."],
          rotulo="Conceito: cuidados"),

 mitos([("Usar óculos deixa o olho \"preguiçoso\" ou o fortalece.",
         "A lente só muda o caminho da luz. Não treina nem enfraquece o olho."),
        ("Míope enxerga mal de perto.",
         "O míope enxerga <strong>bem de perto</strong> e mal de longe: o olho dele converge demais.")]),

 pergunta("Receita", "Uma receita indica +1,5 di para leitura em uma pessoa de 50 anos. O mais provável é:",
          ["miopia, com lente divergente.", "presbiopia, com lente convergente.", "astigmatismo, com lente divergente.", "visão normal."], 1,
          "Vergência positiva = lente convergente. Para leitura numa pessoa mais velha, é típico da presbiopia (vista cansada)."),

 livre("Voltando à aposta", "O míope vê bem de perto",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> O olho míope converge demais: a luz que vem de longe foca antes da retina. Objetos perto mandam raios mais abertos, que o olho consegue focar.</p>
    <p class="frag">A lente divergente "abre" um pouco os raios de longe, e o foco volta para a retina.</p>
   </div><div style="max-width:240px">''' + FIGS['quadro_lousa'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Olho", "Lente convergente: imagem real e invertida na retina."),
          ("Acomodação", "O cristalino muda para focar perto e longe."),
          ("Defeitos", "Miopia (−), hipermetropia (+), presbiopia (+ para ler), astigmatismo (cilíndrica)."),
          ("Grau", "V = 1/f; míope: V = −1/PR.")]),
]
