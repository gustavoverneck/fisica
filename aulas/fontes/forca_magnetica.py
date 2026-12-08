from montar_aula import *
from figuras_3serie import FIG as FIGS

SLUG = "forca-magnetica"
SERIE = "3-serie"
TITULO = "Força magnética"
DURACAO_MIN = 52
COBERTURA = """1 período (cerca de 52 min). Força magnética sobre carga em movimento (F = |q|vB sen θ, perpendicular a v e a B; regra da mão
direita espalmada), carga parada ou paralela ao campo não sofre força, movimento circular (r = mv/|q|B), força sobre fio com corrente
(F = BiL sen θ), motor elétrico e alto-falante. EM13CNT103FIS/ES, EM13CNT107 (3ª série · 3º tri). Pré-requisito: Campo de correntes."""
SCRIPTS = ["forcamag.js"]

SIM = r'''<div class="sim-ep" data-forcamag>
   <canvas class="card cena" style="height:clamp(250px,52vh,410px)" data-fm-cena aria-label="Carga entrando num campo magnético e fazendo uma curva"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-fm-q="1">Carga +</button><button class="btn" data-fm-q="-1">Carga −</button><button class="btn" data-fm-b>Inverter campo</button><button class="btn" data-fm-lanca>Lançar a carga</button></div>
    <div class="ctrl"><label>Velocidade: <output data-fm-o-v></output></label><input type="range" min="0" max="6" step="1" value="3" data-fm-v></div>
    <div class="ctrl"><label>Campo: <output data-fm-o-bb></output></label><input type="range" min="0" max="5" step="1" value="2" data-fm-bb></div>
    <p class="pista-leitura" data-fm-leitura></p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 3ª série · Magnetismo", "Força<br>magnética", "Do alto-falante ao motor elétrico.",
      "EM13CNT103FIS/ES · EM13CNT107"),

 previsao("Uma carga parada entre os polos de um ímã forte sente força magnética?",
          ["Sim, para o polo norte.", "Sim, para o polo sul.", "Não: só cargas em movimento sentem.", "Sim, ela é repelida pelos dois."], 2,
          texto='<span style="display:block;max-width:220px">' + FIGS['alto_falante'] + '</span>'),

 conceito("Força sobre uma carga em movimento",
          "Uma carga que se move num campo magnético sofre uma força <mark>perpendicular</mark> à velocidade e ao campo.",
          ["Carga parada ou paralela ao campo: força zero.",
           "<strong>Mão direita espalmada</strong>: polegar = velocidade, dedos = campo, palma = força (carga +). Carga −: sentido oposto."],
          formula=("Força magnética na carga", r"\(F = |q|\,v\,B\,\text{sen}\,\theta\)", [(r"\(\theta\)", "ângulo entre v e B"), (r"\(B\)", "tesla (T)")]),
          rotulo="Conceito: força na carga"),

 livre("Simulação", "Carga no campo magnético", SIM, rotulo="Simulação: força magnética"),

 conceito("Movimento circular",
          "Como a força é sempre perpendicular à velocidade, ela não muda a rapidez, só a direção: a carga faz um <mark>círculo</mark>.",
          ["A força magnética faz o papel de força centrípeta: \\(|q|vB = mv^2/r\\).",
           "Raio: \\(r = \\dfrac{mv}{|q|B}\\): mais rápido, círculo maior; campo mais forte, círculo menor.",
           "É assim que o campo da Terra desvia partículas do Sol e que aceleradores de partículas guiam feixes."],
          rotulo="Conceito: movimento circular"),

 exemplo("Próton e fio",
         r"<p>(a) Um próton (\(m = 1{,}67\times10^{-27}\) kg) entra a \(1{,}0\times10^6\) m/s, perpendicular a um campo de 0,10 T. Calcule F e r. (b) Um fio de 20 cm com 2,0 A, perpendicular a um campo de 0,50 T: qual a força?</p>",
         [("(a) Força:", r"\(F = 1{,}6\times10^{-19}\cdot10^6\cdot0{,}10 = 1{,}6\times10^{-14}\) N"),
          ("(a) Raio:", r"\(r = \dfrac{1{,}67\times10^{-27}\cdot10^6}{1{,}6\times10^{-19}\cdot0{,}10} \approx 0{,}10\) m"),
          ("(b) Fio:", r"\(F = B\,i\,L = 0{,}50\cdot2{,}0\cdot0{,}20 = 0{,}20\) N"),
          ("Leitura:", r"num fio, muitas cargas somam suas forças: a força aparece no fio inteiro.")],
         rotulo="Exemplo resolvido: força magnética"),

 conceito("Força sobre fios: motores e alto-falantes",
          "Num fio com corrente dentro de um campo magnético, a força é \\(F = B\\,i\\,L\\,\\text{sen}\\,\\theta\\).",
          ["<strong>Motor elétrico</strong>: uma espira com corrente entre ímãs sofre forças opostas nos dois lados e gira.",
           "<strong>Alto-falante</strong>: a corrente do som varia na bobina presa ao cone; a força muda junto e o cone vibra.",
           "Liquidificadores, ventiladores, carros elétricos e discos rígidos usam essa força."],
          rotulo="Conceito: motor e alto-falante"),

 mitos([("A força magnética aponta na direção do campo, como a elétrica.",
         "Ela é <strong>perpendicular</strong> ao campo e à velocidade."),
        ("Um ímã atrai qualquer carga elétrica.",
         "Carga parada não sente força magnética. Só cargas em movimento (correntes) sentem.")]),

 pergunta("Paralelo ao campo", "Um elétron se move exatamente na mesma direção das linhas de um campo magnético uniforme. A força magnética sobre ele é:",
          ["máxima.", "zero.", "metade da máxima.", "para trás."], 1,
          "F = |q|vB sen θ com θ = 0°: sen 0° = 0."),

 livre("Voltando à aposta", "Carga parada: sem força magnética",
       r'''<div class="cols"><div>
    <p><strong>Resposta: C.</strong> A força magnética depende da velocidade: com \(v = 0\), \(F = 0\). Só se a carga se mover (atravessando as linhas de campo) aparece a força.</p>
    <p class="frag">É por isso que o alto-falante só funciona com corrente: são as cargas em movimento na bobina que sentem a força.</p>
   </div><div style="max-width:240px">''' + FIGS['alto_falante'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Carga", "F = |q|vB sen θ; perpendicular a v e B."),
          ("Sem força", "Carga parada ou paralela ao campo."),
          ("Círculo", "r = mv/(|q|B)."),
          ("Fio", "F = BiL sen θ: motores e alto-falantes.")]),
]
