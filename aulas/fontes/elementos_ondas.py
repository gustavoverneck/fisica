from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "elementos-ondas"
SERIE = "2-serie"
TITULO = "Elementos e classificação das ondas"
DURACAO_MIN = 50
COBERTURA = """1 período (cerca de 50 min). Onda transporta energia sem transportar matéria (boia, ola); classificação por natureza
(mecânica × eletromagnética), por direção de vibração (transversal × longitudinal) e por dimensões; elementos (amplitude,
comprimento de onda, período, frequência) e v = λ·f; a fonte define a frequência e o meio define a velocidade.
EM13CNT303FISb/ES, EM13CNT103 (2ª série · 3º tri, Ondas). Abre a unidade de Ondas e Óptica."""
SCRIPTS = ["corda.js"]

SIM = r'''<div class="sim-ep" data-corda>
   <canvas class="card cena" style="height:clamp(240px,50vh,400px)" data-co-cena aria-label="Onda numa corda com uma conta vermelha marcada e régua do comprimento de onda"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-co-modo="t">Transversal</button><button class="btn" data-co-modo="l">Longitudinal</button></div>
    <div class="btns"><button class="btn primary" data-co-meio="leve">Corda leve</button><button class="btn" data-co-meio="pesada">Corda pesada</button><button class="btn" data-co-play>❚❚ Pausar</button></div>
    <div class="ctrl"><label>Frequência da fonte <output data-co-o-f>1 Hz</output></label><input type="range" min="0.5" max="3" step="0.5" value="1" data-co-f></div>
    <div class="ctrl"><label>Amplitude <output data-co-o-a>20 cm</output></label><input type="range" min="5" max="40" step="5" value="20" data-co-a></div>
    <p class="pista-leitura" data-co-leitura></p>
    <p class="hint">Animação em câmera lenta (metade da velocidade).</p>
   </div>
  </div>'''

TABELA = r'''<table class="compare" style="font-size:.78em">
 <thead><tr><th>Critério</th><th>Tipos</th><th>Exemplos</th></tr></thead>
 <tbody><tr><td rowspan="2"><strong>Natureza</strong></td><td>Mecânica: precisa de um meio material</td><td>Ondas do mar, corda, som (não existe som no vácuo)</td></tr>
 <tr><td>Eletromagnética: não precisa de meio</td><td>Luz, rádio, micro-ondas: no vácuo, a \(3{,}0\times10^8\) m/s</td></tr>
 <tr><td rowspan="2"><strong>Direção da vibração</strong></td><td>Transversal: perpendicular à propagação</td><td>Corda, luz</td></tr>
 <tr><td>Longitudinal: na mesma direção</td><td>Som, mola empurrada</td></tr>
 <tr><td><strong>Dimensões</strong></td><td>Uni, bi ou tridimensional</td><td>Corda · superfície da água · som no ar</td></tr></tbody></table>'''

SLIDES = [
 capa("Física · 2ª série · Ondas", "Elementos e classificação<br>das ondas", "A onda passa, a boia fica.",
      "EM13CNT303FISb/ES · EM13CNT103"),

 previsao("Uma boia está no mar, longe da praia. Quando as ondas passam, a boia…",
          ["é levada até a praia.", "sobe e desce, quase no mesmo lugar.", "afunda.", "fica completamente parada."], 1,
          texto='<span style="display:block;max-width:230px">' + FIGS['boia_mar'] + '</span>'),

 conceito("O que é uma onda",
          "Onda é uma perturbação que se propaga transportando <mark>energia</mark>, sem transportar matéria.",
          ["Na ola do estádio, cada torcedor só levanta e abaixa os braços; quem anda é a ola.",
           "Na corda, cada pedaço só sobe e desce; o pulso viaja.",
           "Som, luz, terremotos e ondas do mar: todos levam energia de um lugar a outro."],
          direita=FIGS['ola'], rotulo="Conceito: o que é onda"),

 livre("Classificação", "Como classificar ondas", '<div class="cols" style="grid-template-columns:1.6fr 1fr;align-items:center"><div>' + TABELA + '</div><div>' + FIGS['mola_tipos'] + '</div></div>',
       rotulo="Classificação das ondas"),

 livre("Simulação", "Onda numa corda", SIM, rotulo="Simulação: onda numa corda"),

 conceito("Elementos de uma onda",
          "Cada onda periódica tem medidas que a descrevem:",
          ["<strong>Amplitude (A)</strong>: altura da crista em relação ao equilíbrio. Ligada à energia.",
           "<strong>Comprimento de onda (λ)</strong>: distância entre duas cristas seguidas.",
           "<strong>Período (T)</strong>: tempo de uma oscilação completa. <strong>Frequência (f)</strong>: oscilações por segundo, em hertz (Hz); \\(f = 1/T\\).",
           ],
          formula=("Equação fundamental", r"\(v = \lambda \cdot f\)", [(r"\(v\)", "velocidade (m/s)"), (r"\(\lambda\)", "comprimento de onda (m)"), (r"\(f\)", "frequência (Hz)")]),
          rotulo="Conceito: elementos da onda"),

 exemplo("Rádio e som",
         r"<p>Calcule o comprimento de onda: (1) de uma rádio FM de 100 MHz; (2) de um som de 340 Hz no ar (som no ar: cerca de 340 m/s).</p>",
         [("Rádio:", r"\(\lambda = v/f = 3{,}0\times10^8 / 1{,}0\times10^8 = 3{,}0\) m"),
          ("Som:", r"\(\lambda = 340/340 = 1{,}0\) m"),
          ("Som mais agudo (3 400 Hz):", r"\(\lambda = 0{,}10\) m: mais frequência, comprimento menor"),
          ("Leitura:", r"no mesmo meio, a velocidade não muda; quem muda é \(\lambda\).")],
         rotulo="Exemplo resolvido: v = λf"),

 conceito("Quem decide o quê",
          "Duas regras que resolvem muitos problemas:",
          ["A <mark>fonte</mark> decide a frequência: quem sacode a corda, a corda do violão, a antena da rádio.",
           "O <mark>meio</mark> decide a velocidade: corda leve ou pesada, ar ou água.",
           "O comprimento de onda se ajusta: \\(\\lambda = v/f\\).",
           "Quando a onda passa de um meio para outro, a frequência não muda."],
          rotulo="Conceito: fonte e meio"),

 mitos([("A onda do mar carrega a água (e a boia) até a praia.",
         "A água sobe, desce e dá pequenas voltas no lugar. O que viaja até a praia é a energia."),
        ("Frequência maior faz a onda andar mais rápido.",
         "No mesmo meio, a velocidade é a mesma. Aumentar a frequência deixa o comprimento de onda menor.")]),

 pergunta("Dobrando a frequência", "Na mesma corda, você passa a sacudir com o dobro da frequência. O que acontece?",
          ["A velocidade dobra.", "O comprimento de onda cai pela metade.", "O comprimento de onda dobra.", "A amplitude dobra."], 1,
          "O meio é o mesmo, então v não muda. Como v = λf, se f dobra, λ cai pela metade."),

 livre("Voltando à aposta", "A boia sobe e desce",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> A onda leva energia, não a água. A boia sobe e desce (e balança um pouco) quase no mesmo lugar.</p>
    <p class="frag">Perto da praia, as ondas "quebram" e aí, sim, a água avança na areia. Correntes e vento também podem arrastar objetos, mas isso não é a onda.</p>
   </div><div style="max-width:250px">''' + FIGS['boia_mar'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Onda", "Leva energia, não leva matéria."),
          ("Classificação", "Mecânica × eletromagnética; transversal × longitudinal."),
          ("Elementos", "A, λ, T e f = 1/T; v = λ·f."),
          ("Regra", "A fonte define f; o meio define v.")]),
]
SLIDES = figuras(SLIDES, {"Conceito: elementos da onda": (FIGS['elementos_onda'], 'p')})
