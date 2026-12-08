from montar_aula import *
from figuras_3serie import FIG as FIGS

SLUG = "resistores-lei-ohm"
SERIE = "3-serie"
TITULO = "Resistores e Lei de Ohm"
DURACAO_MIN = 50
COBERTURA = """1 período (cerca de 50 min). Resistência elétrica (R = U/i, ohm), 1ª lei de Ohm (resistor ôhmico: gráfico U × i reta),
2ª lei de Ohm (R = ρL/A; resistividade de cobre e nicromo), chuveiro verão/inverno (com tensão fixa, resistência menor dá mais
potência), resistores não ôhmicos e reostatos. EM13CNT103FIS/ES, EM13CNT107, EM13CNT205FISd/ES (resistividade) (3ª série).
Pré-requisito: Corrente elétrica."""
SCRIPTS = ["ohm.js"]

SIM = r'''<div class="sim-ep" data-ohm>
   <canvas class="card cena" style="height:clamp(200px,38vh,300px)" data-oh-cena aria-label="Circuito com fonte, amperímetro e fio resistor que brilha quando esquenta"></canvas>
   <div>
    <div class="ctrl"><label>Tensão <output data-oh-o-u></output></label><input type="range" min="0" max="12" step="1" value="6" data-oh-u></div>
    <div class="ctrl"><label>Comprimento do fio <output data-oh-o-l></output></label><input type="range" min="50" max="200" step="10" value="100" data-oh-l></div>
    <div class="btns"><span>Espessura:</span><button class="btn" data-oh-a="0.05">fino</button><button class="btn" data-oh-a="0.1">médio</button><button class="btn" data-oh-a="0.2">grosso</button></div>
    <p class="pista-leitura" data-oh-leitura></p>
    <canvas class="card graf" style="height:clamp(110px,22vh,170px)" data-oh-graf aria-label="Gráfico U × i com os pontos medidos"></canvas>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 3ª série · Eletrodinâmica", "Resistores e<br>Lei de Ohm", "Por que o chuveiro esquenta mais no inverno?",
      "EM13CNT103FIS/ES · EM13CNT107 · EM13CNT205FISd/ES"),

 previsao("Na posição inverno, a resistência elétrica do chuveiro é…",
          ["maior que no verão.", "menor que no verão.", "igual.", "zero."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['chuveiro'] + '</span>'),

 conceito("Resistência e 1ª lei de Ohm",
          "A <mark>resistência</mark> mede quanto um material dificulta a passagem da corrente.",
          ["Para uma mesma tensão, mais resistência significa menos corrente.",
           "Unidade: ohm (Ω) = volt por ampere.",
           "Num resistor <strong>ôhmico</strong>, R é constante: o gráfico U × i é uma reta que passa pela origem."],
          formula=("1ª lei de Ohm", r"\(U = R \cdot i\)", [(r"\(U\)", "tensão (V)"), (r"\(R\)", "resistência (Ω)"), (r"\(i\)", "corrente (A)")]),
          rotulo="Conceito: 1ª lei de Ohm"),

 conceito("2ª lei de Ohm",
          "A resistência de um fio depende do material, do comprimento e da espessura.",
          ["Mais <strong>comprido</strong>: mais resistência. Mais <strong>grosso</strong>: menos resistência.",
           "Resistividade \\(\\rho\\): cobre \\(\\approx 1{,}7\\times10^{-8}\\ \\Omega\\cdot\\text{m}\\) (ótimo para fios); nicromo \\(\\approx 1{,}1\\times10^{-6}\\ \\Omega\\cdot\\text{m}\\) (resistências de chuveiro).",
           "Por isso o chuveiro pede fios grossos: menos resistência no caminho, menos aquecimento dos fios da casa."],
          formula=("2ª lei de Ohm", r"\(R = \rho\,\dfrac{L}{A}\)", [(r"\(\rho\)", "resistividade (Ω·m)"), (r"\(L\)", "comprimento (m)"), (r"\(A\)", "área da seção (m²)")]),
          rotulo="Conceito: 2ª lei de Ohm"),

 livre("Simulação", "Fio, tensão e corrente", SIM, rotulo="Simulação: lei de Ohm"),

 exemplo("Duas leis numa conta",
         r"<p>Um fio de nicromo tem 1,0 m e seção de 0,10 mm². (a) Qual sua resistência? (b) Que corrente passa com 12 V?</p>",
         [("Área em m²:", r"\(A = 0{,}10\ \text{mm}^2 = 1{,}0\times10^{-7}\ \text{m}^2\)"),
          ("(a)", r"\(R = 1{,}1\times10^{-6}\cdot\dfrac{1{,}0}{1{,}0\times10^{-7}} = 11\ \Omega\)"),
          ("(b)", r"\(i = U/R = 12/11 \approx 1{,}1\) A"),
          ("Leitura:", r"metade do comprimento daria 5,5 Ω e o dobro da corrente.")],
         rotulo="Exemplo resolvido: leis de Ohm"),

 conceito("O chuveiro: verão e inverno",
          "A tensão da casa é fixa (127 V ou 220 V). Então, quem decide a potência é a resistência.",
          ["Com U fixa, \\(i = U/R\\): resistência <strong>menor</strong>, corrente <strong>maior</strong>.",
           "A potência dissipada é \\(P = U^2/R\\): resistência menor, mais aquecimento.",
           "Na posição inverno, a corrente passa por um trecho <strong>menor</strong> do fio da resistência: R menor, água mais quente."],
          rotulo="Conceito: chuveiro"),

 conceito("Nem todo resistor é ôhmico",
          "Em muitos componentes, a resistência muda com a corrente ou com a temperatura.",
          ["Lâmpada incandescente: o filamento esquenta e sua resistência aumenta; o gráfico U × i é curvo.",
           "LEDs e diodos quase não conduzem num sentido e conduzem bem no outro.",
           "<strong>Reostatos</strong> e potenciômetros têm resistência ajustável: controle de volume, dimmer."],
          rotulo="Conceito: não ôhmicos"),

 mitos([("Mais resistência sempre esquenta mais.",
         "Com a tensão fixa (como na tomada), resistência <strong>menor</strong> dá mais corrente e mais potência."),
        ("O resistor \"consome\" corrente.",
         "A corrente que entra é a mesma que sai; o resistor transforma energia elétrica em calor.")]),

 pergunta("Comprimento e espessura", "Um fio tem resistência R. Outro, do mesmo material, tem o dobro do comprimento e o dobro da área da seção. Sua resistência é:",
          ["R/4", "R/2", "R", "2R"], 2,
          "R = ρL/A: dobrar L dobra R; dobrar A divide R por 2. Os efeitos se cancelam."),

 livre("Voltando à aposta", "Inverno: resistência menor",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Com a tensão da casa fixa, uma resistência menor deixa passar mais corrente, e a potência \(P = U^2/R\) aumenta: a água esquenta mais.</p>
    <p class="frag">Muitos alunos pensam o contrário porque, com a <strong>corrente</strong> fixa, mais resistência esquentaria mais. Na tomada, o que fica fixo é a tensão.</p>
   </div><div style="max-width:240px">''' + FIGS['chuveiro'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("1ª lei", "U = R·i; ôhmico: reta no gráfico U × i."),
          ("2ª lei", "R = ρL/A: comprido aumenta, grosso diminui."),
          ("Chuveiro", "Tensão fixa: R menor → mais corrente e mais calor."),
          ("Não ôhmicos", "Lâmpada, LED, reostato.")]),
]
