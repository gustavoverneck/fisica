from montar_aula import *

SLUG = "vetores"
SERIE = "1-serie"
TITULO = "Vetores"
COBERTURA = """Grandezas escalares e vetoriais; módulo, direção e sentido; soma de vetores de mesma direção,
perpendiculares (Pitágoras) e oblíquos (regra da ponta à cauda); decomposição em componentes
(EM13CNT204FISa/ES, EM13CNT301FISa/ES, EM13CNT205FISb/ES). Velocidade e aceleração vetoriais ficam
para a aula seguinte."""
SCRIPTS = ["vetores.js"]

BARCO = '''<svg class="illus" viewBox="0 0 260 200" role="img" aria-label="Barco atravessando um rio com correnteza">
 <rect x="0" y="30" width="260" height="140" fill="#9fd4ff" stroke="#111" stroke-width="4"/>
 <rect x="0" y="0" width="260" height="30" fill="#7ccf6a"/><rect x="0" y="170" width="260" height="30" fill="#7ccf6a"/>
 <path d="M20 100h60M150 60h60M150 140h60" stroke="#fff" stroke-width="4" stroke-dasharray="10 8"/>
 <path d="M110 150l12-22 12 22z" fill="#ffd23f" stroke="#111" stroke-width="4"/>
 <path d="M122 124V60" stroke="#ff4f3a" stroke-width="6"/><path d="M122 50l-9 14h18z" fill="#ff4f3a"/>
 <path d="M140 160h56" stroke="#2d5bff" stroke-width="6"/><path d="M206 160l-14-9v18z" fill="#2d5bff"/>
 <text x="132" y="80" font-size="18" font-weight="800">4 m/s</text><text x="150" y="190" font-size="18" font-weight="800" fill="#111">3 m/s</text></svg>'''

SIM = r'''<div class="vetores" data-vetores>
   <div class="btns">
    <button class="btn" data-v-preset="mesmo">Mesmo sentido</button><button class="btn" data-v-preset="oposto">Opostos</button>
    <button class="btn" data-v-preset="perp">Perpendiculares</button><button class="btn" data-v-preset="obliquo">Oblíquos</button>
    <button class="btn" data-v-comp>Componentes x e y</button>
   </div>
   <canvas class="card" data-v-cena aria-label="Malha com os vetores A, B e a resultante R; arraste as pontas"></canvas>
   <p class="pista-leitura" data-v-leitura style="margin:0"></p>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Cinemática", "Vetores", "Quando só o número não basta.",
      "EM13CNT204FISa/ES · EM13CNT301FISa/ES · EM13CNT205FISb/ES"),

 previsao("Barco a 4 m/s rumo à outra margem, rio a 3 m/s. Qual a velocidade vista da margem?",
          ["7 m/s", "1 m/s", "5 m/s", "3,5 m/s"], 2, texto='<span style="display:block;max-width:190px">' + BARCO + '</span>'),

 conceito("Escalar ou vetorial?",
          "Algumas grandezas ficam completas com um número e a unidade. Outras precisam dizer <mark>para onde</mark>.",
          ["<strong>Escalares</strong>: massa, tempo, temperatura, energia. Ex.: 2 kg, 30 s.",
           "<strong>Vetoriais</strong>: deslocamento, velocidade, aceleração, força.",
           "Um vetor tem <strong>módulo</strong> (o tamanho), <strong>direção</strong> (a reta: horizontal, vertical…) e <strong>sentido</strong> (para que lado da reta)."],
          direita='''<svg class="illus" viewBox="0 0 240 170" role="img" aria-label="Vetor com módulo, direção e sentido"><path d="M20 130 L190 50" stroke="#ccc" stroke-width="3" stroke-dasharray="8 6"/><path d="M40 121 L170 60" stroke="#111" stroke-width="7"/><path d="M190 50 l-26 -2 l10 22z" fill="#111"/><text x="60" y="160" font-size="17">direção: a reta</text><text x="120" y="40" font-size="17">sentido: a ponta</text><text x="40" y="95" font-size="17">módulo: o tamanho</text></svg>'''),

 livre("Simulação", "Somando vetores", SIM, rotulo="Simulação: soma de vetores"),

 conceito("Como somar vetores",
          "Coloque o início de um na <mark>ponta do outro</mark>. A resultante vai do começo do primeiro até a ponta do último.",
          ["<strong>Mesmo sentido</strong>: soma os módulos (3 + 2 = 5).",
           "<strong>Sentidos opostos</strong>: subtrai, e R fica no sentido do maior (5 − 2 = 3).",
           "<strong>Perpendiculares</strong>: forma um triângulo retângulo; use Pitágoras."],
          formula=("Vetores perpendiculares", r"\(R^2 = A^2 + B^2\)", [(r"\(A, B\)", "módulos dos vetores"), (r"\(R\)", "módulo da resultante")],
                   "Em geral, \\(|R| \\le |A| + |B|\\): só é igual quando têm o mesmo sentido.")),

 mitos([("3 + 4 sempre dá 7, com vetores também.",
         "Depende do ângulo: a resultante de 3 e 4 pode ser de <strong>1 até 7</strong>. Perpendiculares dão 5."),
        ("Vetor é só um número com sinal.",
         "O sinal só basta numa reta. No plano, é preciso dizer a <strong>direção</strong> também.")]),

 conceito("Decompor: separar em x e y",
          "Todo vetor inclinado pode ser trocado por <mark>dois vetores</mark>, um horizontal e um vertical.",
          [r"Componente horizontal: \(A_x = A \cdot \cos\theta\).",
           r"Componente vertical: \(A_y = A \cdot \operatorname{sen}\theta\).",
           r"\(\theta\) é o ângulo com o eixo horizontal. Use a tabela: \(\cos 30° \approx 0{,}87\), \(\operatorname{sen} 30° = 0{,}50\)."],
          direita='''<svg class="illus" viewBox="0 0 240 180" role="img" aria-label="Vetor decomposto em componentes x e y"><path d="M30 150H200M30 150V20" stroke="#999" stroke-width="3"/><path d="M30 150H190" stroke="#11a36a" stroke-width="6" stroke-dasharray="10 6"/><path d="M190 150V50" stroke="#11a36a" stroke-width="6" stroke-dasharray="10 6"/><path d="M30 150L180 56" stroke="#111" stroke-width="7"/><path d="M194 47l-26 2 12 20z" fill="#111"/><path d="M70 150a40 40 0 0 0 -6 -22" fill="none" stroke="#111" stroke-width="3"/><text x="74" y="138" font-size="18">θ</text><text x="95" y="174" font-size="18" fill="#11a36a" font-weight="800">A<tspan font-size="12" dy="4">x</tspan></text><text x="198" y="105" font-size="18" fill="#11a36a" font-weight="800">A<tspan font-size="12" dy="4">y</tspan></text><text x="90" y="88" font-size="18">A</text></svg>'''),

 exemplo("Puxando a caixa pela corda",
         r"<p>Uma corda puxa uma caixa com força de <strong>20 N</strong>, inclinada <strong>30°</strong> acima da horizontal. Quanto dessa força puxa a caixa para frente e quanto puxa para cima?</p>",
         [("Para frente (x):", r"<span class='m'>\(F_x = 20 \cdot \cos 30° \approx 20 \cdot 0{,}87 \approx 17\ \text{N}\)</span>"),
          ("Para cima (y):", r"<span class='m'>\(F_y = 20 \cdot \operatorname{sen} 30° = 20 \cdot 0{,}50 = 10\ \text{N}\)</span>"),
          ("Conferindo:", r"<span class='m'>\(\sqrt{17{,}3^2 + 10^2} \approx 20\ \text{N}\)</span>"),
          ("Resposta:", r"cerca de 17 N para frente e 10 N para cima.")],
         rotulo="Exemplo resolvido: decomposição de uma força"),

 pergunta("Andando no bairro", "Você anda 6 quarteirões para o leste e depois 8 para o norte. Qual é o módulo do seu deslocamento, em quarteirões?",
          ["14", "2", "10", "48"], 2,
          r"Os deslocamentos são perpendiculares: \(R = \sqrt{6^2 + 8^2} = \sqrt{100} = 10\). Você <strong>andou</strong> 14 quarteirões, mas ficou a 10 do ponto de partida."),

 livre("Voltando à aposta", "O barco anda a 5 m/s",
       r'''<div class="cols"><div>
    <p><strong>Resposta: C.</strong> As velocidades são perpendiculares: \(v = \sqrt{4^2 + 3^2} = \sqrt{25} = 5\ \text{m/s}\).</p>
    <p class="frag">O barco não chega bem em frente: ele desce o rio enquanto atravessa. Para chegar em frente, o barqueiro precisa <mark>apontar um pouco contra a correnteza</mark>.</p>
   </div><div style="max-width:260px">''' + BARCO + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Vetor", "Módulo, direção e sentido. Escalar: só número e unidade."),
          ("Soma", r"Ponta à cauda. Mesmo sentido: soma. Opostos: subtrai. Perpendiculares: \(R^2 = A^2 + B^2\)."),
          ("Decomposição", r"\(A_x = A\cos\theta\), \(A_y = A\operatorname{sen}\theta\).")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"Como somar vetores": FIG["soma_vetores"]})
