from montar_aula import *

SLUG = "impulso-colisoes-parte-1"
SERIE = "1-serie"
TITULO = "Impulso e quantidade de movimento · Parte 1"
COBERTURA = """Parte 1 de 2 (1 período). Quantidade de movimento (Q = m·v, vetor), impulso (I = F·Δt) e teorema do
impulso (I = ΔQ); área do gráfico F × t; segurança (airbag, capacete) (EM13CNT101FIS/ES, EM13CNT205FISa/ES,
EM13CNT301FISa/ES). Arquivos separados porque a Parte 2 muda de objetivo (conservação de Q e colisões)."""
SCRIPTS = ["impulso.js"]

AIRBAG = '''<svg class="illus" viewBox="0 0 230 160" role="img" aria-label="Motorista e airbag inflado na frente do volante">
 <rect x="10" y="20" width="210" height="120" rx="14" fill="#9fd4ff" stroke="#111" stroke-width="4"/>
 <circle cx="70" cy="64" r="16" fill="#ffd23f" stroke="#111" stroke-width="4"/><path d="M70 80v34M70 92l30 6" stroke="#111" stroke-width="5"/>
 <ellipse cx="128" cy="74" rx="26" ry="32" fill="#fff" stroke="#111" stroke-width="4"/><path d="M160 84l20 18" stroke="#111" stroke-width="6"/><circle cx="186" cy="108" r="12" fill="none" stroke="#111" stroke-width="5"/>
 <text x="104" y="136" font-size="14" font-weight="800">airbag</text></svg>'''

SIM = r'''<div class="sim-ep" data-impulso>
   <canvas class="card cena" data-i-cena aria-label="Carrinho batendo num muro rígido ou numa barreira macia"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-i-tipo="duro">Muro rígido</button><button class="btn" data-i-tipo="macio">Barreira macia</button><button class="btn primary" data-i-bate>Bater</button></div>
    <div class="ctrl"><label>Massa <output data-i-o-m>60 kg</output></label><input type="range" min="20" max="100" step="10" value="60" data-i-m></div>
    <div class="ctrl"><label>Velocidade <output data-i-o-v>10 m/s</output></label><input type="range" min="2" max="20" step="2" value="10" data-i-v></div>
    <p class="pista-leitura" data-i-leitura></p>
    <canvas class="card graf" data-i-graf aria-label="Gráfico força por tempo dos dois choques"></canvas>
    <p class="hint">Bata nos dois e compare. Tempos de contato ilustrativos: 0,02 s e 0,20 s.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Energia", "Impulso e quantidade<br>de movimento", "Parte 1: mais tempo, menos força.",
      "EM13CNT101FIS/ES · EM13CNT205FISa/ES · EM13CNT301FISa/ES"),

 previsao("Numa batida, o airbag protege o motorista porque:",
          ["Diminui a velocidade do carro antes da batida.", "Faz a parada durar mais, e a força fica menor.", "Faz o motorista não perder velocidade.", "Empurra o motorista para trás com mais força."], 1,
          texto='<span style="display:block;max-width:190px">' + AIRBAG + '</span>'),

 conceito("Quantidade de movimento",
          "A <mark>quantidade de movimento</mark> (ou momento linear) mede \"quanto movimento\" um corpo tem: junta massa e velocidade.",
          ["É um <strong>vetor</strong>: tem a direção e o sentido da velocidade.",
           "Um caminhão lento pode ter a mesma \\(Q\\) que um carro rápido.",
           "Não confunda com energia cinética: \\(Q\\) depende de \\(v\\), a energia de \\(v^2\\)."],
          formula=("Quantidade de movimento", r"\(\vec Q = m \cdot \vec v\)", [(r"\(m\)", "massa, em kg"), (r"\(\vec v\)", "velocidade, em m/s"), (r"\(Q\)", "em kg·m/s")])),

 conceito("Impulso",
          "Para mudar a quantidade de movimento, é preciso uma força agindo <mark>durante um tempo</mark>: o impulso.",
          ["O impulso tem a direção e o sentido da força.",
           "No gráfico \\(F \\times t\\), o impulso é a <strong>área</strong>.",
           "<strong>Teorema do impulso:</strong> o impulso da resultante é igual à variação da quantidade de movimento."],
          formula=("Impulso e teorema do impulso", r"\(\vec I = \vec F \cdot \Delta t = \Delta \vec Q\)", [(r"\(F\)", "força (média), em N"), (r"\(\Delta t\)", "tempo de ação, em s"), (r"\(I\)", "em N·s = kg·m/s")])),

 livre("Simulação", "Muro ou barreira macia?", SIM, rotulo="Simulação: impulso e tempo de contato"),

 mitos([("O airbag diminui o impulso da batida.",
         "O impulso é o mesmo: a pessoa tem de perder a mesma \\(Q\\). O airbag <strong>aumenta o tempo</strong>, e a <strong>força</strong> diminui."),
        ("Quantidade de movimento e energia cinética são a mesma coisa.",
         "\\(Q = mv\\) é vetor, em kg·m/s; \\(E_c = mv^2/2\\) é escalar, em J. Dobrar \\(v\\) dobra \\(Q\\) e quadruplica \\(E_c\\).")]),

 exemplo("O chute",
         r"<p>Uma bola de <strong>0,40 kg</strong>, parada, é chutada e sai a <strong>25 m/s</strong>. O pé fica em contato com ela por <strong>0,010 s</strong>.</p>",
         [("Variação de Q:", r"<span class='m'>\(\Delta Q = 0{,}40 \cdot 25 - 0 = 10\ \text{kg·m/s}\)</span>"),
          ("Impulso:", r"\(I = \Delta Q = 10\ \text{N·s}\)"),
          ("Força média:", r"<span class='m'>\(F = \dfrac{I}{\Delta t} = \dfrac{10}{0{,}010} = 1\,000\ \text{N}\)</span>")],
         rotulo="Exemplo resolvido: teorema do impulso"),

 pergunta("O ovo e a almofada", "Um ovo de 0,060 kg cai e chega a 4,0 m/s. No piso, para em 0,005 s; numa almofada, em 0,10 s. Quantas vezes a força média na almofada é menor?",
          ["2 vezes", "4 vezes", "20 vezes", "Não muda"], 2,
          r"\(\Delta Q = 0{,}060 \cdot 4{,}0 = 0{,}24\ \text{kg·m/s}\) nos dois casos. Piso: \(0{,}24/0{,}005 = 48\ \text{N}\). Almofada: \(0{,}24/0{,}10 = 2{,}4\ \text{N}\). O tempo é 20 vezes maior; a força, 20 vezes menor."),

 livre("Voltando à aposta", "Mais tempo, menos força",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> O motorista precisa parar de qualquer jeito: \(\Delta Q\) é o mesmo. O airbag estica o tempo da parada, e como \(F = \Delta Q / \Delta t\), a força média cai.</p>
    <p class="frag">A mesma ideia está no capacete, na espuma do tênis, nas zonas de deformação do carro e em dobrar os joelhos ao pular.</p>
   </div><div style="max-width:220px">''' + AIRBAG + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Quantidade de movimento", r"\(\vec Q = m \vec v\), vetor, em kg·m/s."),
          ("Impulso", r"\(\vec I = \vec F \Delta t\) = área do gráfico \(F \times t\)."),
          ("Teorema", r"\(\vec I = \Delta \vec Q\): mais tempo de contato, menos força.")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"Quantidade de movimento": (FIG["qm"], "p"), "Impulso": FIG["impulso"]})
