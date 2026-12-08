from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "refracao-snell"
SERIE = "2-serie"
TITULO = "Refração e Lei de Snell"
DURACAO_MIN = 52
COBERTURA = """1 período (cerca de 52 min). Índice de refração (n = c/v; ar 1,00, água 1,33, vidro 1,5, diamante 2,42), lei de Snell
(aproxima ou afasta da normal), ângulo limite e reflexão total (fibra óptica, brilho do diamante), profundidade aparente,
lápis "quebrado", dispersão e arco-íris.
EM13CNT205FISc/ES, EM13CNT308 (2ª série · 3º tri, Óptica). Pré-requisito: Fenômenos ondulatórios (refração de ondas)."""
SCRIPTS = ["snell.js"]

SIM = r'''<div class="sim-ep" data-snell>
   <canvas class="card cena" style="height:clamp(250px,54vh,410px)" data-sn-cena aria-label="Raio de luz passando de um meio para outro, com a normal e os ângulos"></canvas>
   <div>
    <p style="margin:0">Meio de cima:</p>
    <div class="btns"><button class="btn" data-sn-m1="ar">Ar</button><button class="btn" data-sn-m1="agua">Água</button><button class="btn" data-sn-m1="vidro">Vidro</button><button class="btn" data-sn-m1="diamante">Diamante</button></div>
    <p style="margin:0">Meio de baixo:</p>
    <div class="btns"><button class="btn" data-sn-m2="ar">Ar</button><button class="btn" data-sn-m2="agua">Água</button><button class="btn" data-sn-m2="vidro">Vidro</button><button class="btn" data-sn-m2="diamante">Diamante</button></div>
    <div class="ctrl"><label>Ângulo de incidência <output data-sn-o-a></output></label><input type="range" min="0" max="85" step="1" value="45" data-sn-a></div>
    <p class="pista-leitura" data-sn-leitura></p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 2ª série · Óptica", "Refração e<br>Lei de Snell", "Por que o lápis parece quebrado no copo d'água?",
      "EM13CNT205FISc/ES · EM13CNT308"),

 previsao("Vista de fora, uma piscina de 2 m de profundidade parece…",
          ["mais funda.", "mais rasa.", "igual.", "depende da cor do fundo."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['piscina'] + '</span>'),

 conceito("Índice de refração",
          "A luz é mais lenta em meios materiais. O <mark>índice de refração</mark> diz quantas vezes ela é mais lenta que no vácuo.",
          ["Ar: cerca de 1,00 · água: 1,33 · vidro: cerca de 1,5 · diamante: 2,42.",
           "Na água, a luz anda a cerca de 225 mil km/s.",
           "Meio com n maior é chamado de \"mais refringente\"."],
          formula=("Índice de refração", r"\(n = \dfrac{c}{v}\)", [(r"\(c\)", r"\(3{,}0\times10^8\) m/s (vácuo)"), (r"\(v\)", "velocidade no meio")]),
          rotulo="Conceito: índice de refração"),

 conceito("Lei de Snell",
          "Ao passar obliquamente de um meio para outro, a luz muda de velocidade e de <mark>direção</mark>.",
          ["Para um meio de n maior (ar → água): o raio se <strong>aproxima</strong> da normal.",
           "Para um meio de n menor (água → ar): o raio se <strong>afasta</strong> da normal.",
           "Incidência perpendicular (θ = 0): muda a velocidade, mas não a direção."],
          formula=("Lei de Snell-Descartes", r"\(n_1 \,\text{sen}\,\theta_1 = n_2 \,\text{sen}\,\theta_2\)", [(r"\(\theta\)", "ângulo com a normal")]),
          figura=FIGS['lapis_copo'], rotulo="Conceito: lei de Snell"),

 livre("Simulação", "Raio de luz entre dois meios", SIM, rotulo="Simulação: lei de Snell"),

 exemplo("Do ar para a água",
         r"<p>Um raio de luz passa do ar (\(n = 1{,}00\)) para a água (\(n = 1{,}33\)) com ângulo de incidência de 45°. Qual o ângulo de refração?</p>",
         [("Snell:", r"\(1{,}00\cdot\text{sen}\,45^\circ = 1{,}33\cdot\text{sen}\,\theta_2\)"),
          ("Conta:", r"\(\text{sen}\,\theta_2 = 0{,}707/1{,}33 \approx 0{,}53\)"),
          ("Ângulo:", r"\(\theta_2 \approx 32^\circ\)"),
          ("Leitura:", r"de 45° para 32°: o raio se aproximou da normal ao entrar na água.")],
         rotulo="Exemplo resolvido: lei de Snell"),

 conceito("Reflexão total",
          "Saindo de um meio de n maior para um de n menor, acima de um certo ângulo, o <mark>ângulo limite</mark>, a luz não sai: volta toda.",
          ["\\(\\text{sen}\\,L = n_{menor}/n_{maior}\\). Água → ar: cerca de 49°. Vidro → ar: cerca de 42°. Diamante → ar: cerca de 24°.",
           "<strong>Fibras ópticas</strong>: a luz fica presa no vidro, refletindo totalmente, e leva internet por milhares de quilômetros.",
           "O ângulo limite pequeno faz a luz \"rodar\" dentro do diamante: daí o brilho."],
          rotulo="Conceito: reflexão total"),

 conceito("Refração no dia a dia",
          "Nosso cérebro supõe que a luz sempre andou em linha reta, e isso engana.",
          ["<strong>Lápis \"quebrado\"</strong> e <strong>piscina mais rasa</strong>: a luz que sai da água se afasta da normal; parece vir de um ponto mais alto.",
           "Olhando de cima, profundidade aparente ≈ profundidade real ÷ 1,33.",
           "<strong>Dispersão</strong>: cada cor tem um índice um pouco diferente; o prisma e as gotas de chuva separam as cores (arco-íris)."],
          rotulo="Conceito: refração no dia a dia"),

 mitos([("Ao refratar, a luz sempre se aproxima da normal.",
         "Só quando vai para um meio de índice maior. Saindo da água para o ar, ela se afasta."),
        ("Na refração, a cor (a frequência) da luz muda.",
         "Mudam a velocidade e o comprimento de onda; a frequência, que define a cor, fica igual.")]),

 pergunta("Fibra óptica", "Por que a luz não escapa pelas laterais de uma fibra óptica?",
          ["Porque a fibra é pintada por fora.", "Por reflexão total: ela incide acima do ângulo limite.", "Porque a luz é absorvida.", "Porque a fibra é um espelho plano."], 1,
          "A luz bate na parede da fibra com ângulo maior que o limite e reflete totalmente, presa no vidro."),

 livre("Voltando à aposta", "A piscina parece mais rasa",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> A luz do fundo sai da água se afastando da normal. O cérebro prolonga os raios em linha reta e "vê" o fundo mais alto: cerca de \(2{,}0/1{,}33 \approx 1{,}5\) m, olhando de cima.</p>
    <p class="frag">Por isso é perigoso pular em águas que você não conhece: elas são mais fundas do que parecem.</p>
   </div><div style="max-width:240px">''' + FIGS['piscina'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Índice", "n = c/v: água 1,33; vidro 1,5; diamante 2,42."),
          ("Snell", "n₁ sen θ₁ = n₂ sen θ₂: aproxima ou afasta da normal."),
          ("Reflexão total", "Do n maior para o menor, acima do ângulo limite."),
          ("Dia a dia", "Piscina mais rasa, lápis quebrado, fibras, arco-íris.")]),
]
