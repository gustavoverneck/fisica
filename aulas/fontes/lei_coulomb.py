from montar_aula import *
from figuras_3serie import FIG as FIGS

SLUG = "lei-coulomb"
SERIE = "3-serie"
TITULO = "Lei de Coulomb"
DURACAO_MIN = 50
COBERTURA = """1 período (cerca de 48 min). Força elétrica entre cargas pontuais F = k|q₁q₂|/d² (k = 9,0 × 10⁹ N·m²/C²), atração e repulsão,
ação e reação (forças iguais mesmo com cargas diferentes), inverso do quadrado da distância, comparação com a gravitação
(no átomo de hidrogênio, a elétrica é cerca de 10³⁹ vezes maior). EM13CNT106, EM13CNT205FISd/ES, EM13CNT307 (3ª série · 1º tri).
Pré-requisito: Processos de eletrização; dialoga com Gravitação universal (2ª série)."""
SCRIPTS = ["coulomb.js"]

SIM = r'''<div class="sim-ep" data-coulomb>
   <canvas class="card cena" style="height:clamp(200px,38vh,300px)" data-cl-cena aria-label="Duas cargas com as setas das forças que uma faz na outra"></canvas>
   <div>
    <div class="ctrl"><label>Carga 1 <output data-cl-o-q1></output></label><input type="range" min="-5" max="5" step="1" value="2" data-cl-q1></div>
    <div class="ctrl"><label>Carga 2 <output data-cl-o-q2></output></label><input type="range" min="-5" max="5" step="1" value="3" data-cl-q2></div>
    <div class="ctrl"><label>Distância <output data-cl-o-d></output></label><input type="range" min="10" max="100" step="5" value="30" data-cl-d></div>
    <p class="pista-leitura" data-cl-leitura></p>
    <canvas class="card graf" style="height:clamp(110px,20vh,160px)" data-cl-graf aria-label="Gráfico da força pela distância"></canvas>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 3ª série · Eletrostática", "Lei de<br>Coulomb", "Quanto uma carga empurra ou puxa a outra.",
      "EM13CNT106 · EM13CNT205FISd/ES · EM13CNT307"),

 previsao("Uma carga de 4 µC está perto de outra de 1 µC. Qual empurra mais a outra?",
          ["A de 4 µC.", "A de 1 µC.", "As duas, com forças de mesmo valor.", "Nenhuma das duas."], 2,
          texto='<span style="display:block;max-width:220px">' + FIGS['baloes'] + '</span>'),

 conceito("A lei de Coulomb",
          "No século 18, Coulomb mediu com uma balança de torção como a força entre cargas depende delas e da distância.",
          ["A força é proporcional ao produto das cargas.",
           "É inversamente proporcional ao <strong>quadrado</strong> da distância.",
           "Sinais iguais: repulsão. Sinais opostos: atração.",
           "Cada carga faz na outra uma força de mesmo valor e sentido oposto (3ª lei de Newton)."],
          formula=("Lei de Coulomb", r"\(F = k\,\dfrac{|q_1\,q_2|}{d^2}\)", [(r"\(k\)", r"\(9{,}0\times10^9\) N·m²/C² (no vácuo)"), (r"\(d\)", "distância entre as cargas (m)")]),
          rotulo="Conceito: lei de Coulomb"),

 livre("Simulação", "Duas cargas", SIM, rotulo="Simulação: lei de Coulomb"),

 exemplo("Calculando a força",
         r"<p>Duas cargas, \(q_1 = 2\ \mu\text{C}\) e \(q_2 = 3\ \mu\text{C}\), estão a 30 cm uma da outra. Qual a força entre elas?</p>",
         [("Unidades do SI:", r"\(q_1 = 2\times10^{-6}\) C; \(q_2 = 3\times10^{-6}\) C; \(d = 0{,}30\) m"),
          ("Coulomb:", r"\(F = 9\times10^9\cdot\dfrac{2\times10^{-6}\cdot3\times10^{-6}}{0{,}30^2}\)"),
          ("Conta:", r"\(F = \dfrac{5{,}4\times10^{-2}}{9\times10^{-2}} = 0{,}60\) N"),
          ("Leitura:", r"repulsão de 0,60 N em <strong>cada</strong> carga.")],
         rotulo="Exemplo resolvido: lei de Coulomb"),

 conceito("A distância manda muito",
          "Por causa do quadrado, pequenas mudanças de distância mudam muito a força.",
          ["Distância 2 vezes maior: força <strong>4 vezes</strong> menor.",
           "Distância 3 vezes maior: força <strong>9 vezes</strong> menor.",
           "Distância pela metade: força <strong>4 vezes maior</strong>.",
           "É a mesma regra do inverso do quadrado da gravitação de Newton."],
          rotulo="Conceito: inverso do quadrado"),

 conceito("Coulomb × gravitação",
          "As duas leis têm a mesma forma, mas há diferenças importantes.",
          ["A gravidade só atrai; a força elétrica atrai <strong>ou</strong> repele.",
           "Entre o próton e o elétron do átomo de hidrogênio, a força elétrica é cerca de \\(10^{39}\\) vezes maior que a gravitacional.",
           "Então por que a gravidade domina planetas e estrelas? Porque os corpos grandes são quase neutros: as forças elétricas se cancelam."],
          rotulo="Conceito: Coulomb e gravitação"),

 mitos([("A carga maior faz mais força na menor.",
         "As forças são <strong>iguais</strong> em valor e opostas, como em toda interação (ação e reação)."),
        ("Força elétrica só existe com contato.",
         "Ela age a distância, como a gravidade.")]),

 pergunta("Triplicando a distância", "Duas cargas se repelem com 9,0 N. Se a distância triplica, a força passa a ser:",
          ["27 N.", "3,0 N.", "1,0 N.", "0,33 N."], 2,
          "Força ∝ 1/d². Distância 3 vezes maior → força 9 vezes menor: 9,0/9 = 1,0 N."),

 livre("Voltando à aposta", "Forças de mesmo valor",
       r'''<div class="cols"><div>
    <p><strong>Resposta: C.</strong> Na fórmula, o produto \(q_1 q_2\) é o mesmo para as duas cargas. A de 4 µC empurra a de 1 µC exatamente com a mesma força com que é empurrada.</p>
    <p class="frag">O que muda é o efeito: se as massas forem diferentes, a de menor massa acelera mais.</p>
   </div><div style="max-width:240px">''' + FIGS['baloes'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Coulomb", "F = k|q₁q₂|/d², k = 9,0 × 10⁹ N·m²/C²."),
          ("Sinais", "Iguais repelem; opostos atraem."),
          ("Ação e reação", "Forças de mesmo valor nas duas cargas."),
          ("Distância", "Dobrar d divide F por 4.")]),
]
