from montar_aula import *

SLUG = "forca-leis-newton-parte-1"
SERIE = "1-serie"
TITULO = "Força e as Leis de Newton · Parte 1"
COBERTURA = """Parte 1 de 2. Força como interação (vetor, newton, resultante); 1ª lei (inércia) e 2ª lei
(F_R = m·a) (EM13CNT303FISa/ES, EM13CNT205FISb/ES). A 3ª lei (ação e reação) fica para a Parte 2,
porque as três leis com exemplos e simulação passam de 50 minutos."""
SCRIPTS = ["forcas.js"]

NAVE = '''<svg class="illus" viewBox="0 0 240 160" role="img" aria-label="Nave no espaço com os motores desligados">
 <rect width="240" height="160" fill="#1b1f3b"/><g fill="#fff"><circle cx="30" cy="30" r="2"/><circle cx="200" cy="20" r="2"/><circle cx="160" cy="130" r="2"/><circle cx="60" cy="120" r="2"/><circle cx="110" cy="40" r="1.5"/></g>
 <path d="M70 80 L150 60 L180 80 L150 100z" fill="#ffd23f" stroke="#111" stroke-width="4"/><circle cx="145" cy="80" r="8" fill="#9fd4ff" stroke="#111" stroke-width="3"/>
 <path d="M70 80 L55 66 M70 80 L55 94" stroke="#111" stroke-width="4"/><text x="18" y="152" font-size="15" font-weight="800" fill="#fff">motores desligados</text>
 <path d="M190 80h34" stroke="#ff4f3a" stroke-width="6"/><path d="M232 80l-12-8v16z" fill="#ff4f3a"/></svg>'''

SIM = r'''<div class="forcas" data-forcas>
   <canvas class="card" data-f-cena aria-label="Bloco no chão com as setas das forças e da velocidade"></canvas>
   <div>
    <div class="ctrl"><label>Força aplicada F <output data-f-o-F>0 N</output></label><input type="range" min="-40" max="40" step="5" value="0" data-f-F></div>
    <div class="ctrl"><label>Massa <output data-f-o-m>5 kg</output></label><input type="range" min="1" max="10" step="1" value="5" data-f-m></div>
    <div class="btns"><button class="btn" data-f-zero>Soltar (F = 0)</button><button class="btn" data-f-atrito>Atrito</button><button class="btn" data-f-pn>Peso e normal</button><button class="btn" data-f-reset>↺</button></div>
    <p class="pista-leitura" data-f-leitura></p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Dinâmica", "Força e as<br>Leis de Newton", "Parte 1: inércia e o princípio fundamental.",
      "EM13CNT303FISa/ES · EM13CNT205FISb/ES"),

 previsao("Longe de tudo, no espaço, uma nave desliga os motores. O que acontece com ela?",
          ["Vai parando aos poucos.", "Para na hora.", "Segue reto, com a mesma velocidade.", "Começa a cair."], 2,
          texto='<span style="display:block;max-width:200px">' + NAVE + '</span>'),

 conceito("O que é força?",
          "Força é uma <mark>interação</mark> entre dois corpos: um puxa ou empurra o outro, encostando ou à distância.",
          ["É um <strong>vetor</strong>: tem módulo, direção e sentido.",
           "Unidade: <strong>newton (N)</strong>. Segurar 1 kg exige cerca de 10 N.",
           "Várias forças num corpo se somam como vetores: a soma é a <strong>força resultante</strong> \\(\\vec F_R\\)."],
          direita='''<svg class="illus" viewBox="0 0 240 150" role="img" aria-label="Duas pessoas puxando uma caixa em sentidos opostos"><rect x="90" y="60" width="60" height="50" fill="#ffd23f" stroke="#111" stroke-width="4"/><path d="M0 110H240" stroke="#111" stroke-width="4"/><path d="M150 85h60" stroke="#111" stroke-width="6"/><path d="M222 85l-14-9v18z"/><path d="M90 85h-36" stroke="#111" stroke-width="6"/><path d="M42 85l14-9v18z"/><text x="180" y="72" font-size="17" font-weight="800">60 N</text><text x="40" y="72" font-size="17" font-weight="800">35 N</text><text x="70" y="140" font-size="17" font-weight="800">F_R = 25 N →</text></svg>'''.replace("F_R","F<tspan font-size='12' dy='4'>R</tspan><tspan dy='-4'></tspan>")),

 livre("Simulação", "Empurrando um bloco", SIM, rotulo="Simulação: força e movimento"),

 conceito("1ª lei: inércia",
          "Se a força resultante é <mark>zero</mark>, o corpo mantém o que está fazendo:",
          ["Parado, continua parado.",
           "Em movimento, continua em <strong>linha reta</strong> com a <strong>mesma velocidade</strong> (MU).",
           "Inércia é essa tendência de manter a velocidade. Quanto mais massa, mais inércia.",
           "No dia a dia, as coisas param porque existe <strong>atrito</strong>, que é uma força."],
          direita='''<svg class="illus" viewBox="0 0 240 160" role="img" aria-label="Ônibus freando e passageiro indo para frente"><rect x="20" y="40" width="200" height="80" rx="10" fill="#ffd23f" stroke="#111" stroke-width="4"/><circle cx="60" cy="125" r="14" fill="#555" stroke="#111" stroke-width="4"/><circle cx="180" cy="125" r="14" fill="#555" stroke="#111" stroke-width="4"/><rect x="40" y="52" width="160" height="30" fill="#9fd4ff" stroke="#111" stroke-width="3"/><circle cx="120" cy="62" r="9" fill="#ffb3a8" stroke="#111" stroke-width="3"/><path d="M120 72v24" stroke="#111" stroke-width="4"/><path d="M132 62h40" stroke="#ff4f3a" stroke-width="5"/><path d="M182 62l-12-8v16z" fill="#ff4f3a"/><text x="40" y="22" font-size="16" font-weight="800">ônibus freia → você segue</text></svg>'''),

 mitos([("Para um corpo continuar se movendo, é preciso uma força empurrando.",
         "Sem atrito, ele segue sozinho. A força é necessária para <strong>mudar</strong> a velocidade, não para mantê-la."),
        ("Se o corpo está parado, não há forças sobre ele.",
         "Pode haver várias, desde que a <strong>resultante</strong> seja zero. Um livro na mesa tem peso e normal.")]),

 conceito("2ª lei: o princípio fundamental",
          "Quando a resultante não é zero, o corpo <mark>acelera</mark>, no sentido da resultante.",
          ["Mais força, mais aceleração.", "Mais massa, menos aceleração para a mesma força."],
          formula=("2ª lei de Newton", r"\(F_R = m \cdot a\)", [(r"\(F_R\)", "força resultante, em N"), (r"\(m\)", "massa, em kg"), (r"\(a\)", "aceleração, em m/s²")],
                   "\\(1\\ \\text{N} = 1\\ \\text{kg} \\cdot \\text{m/s}^2\\).")),

 exemplo("O carrinho do supermercado",
         r"<p>Você empurra um carrinho de <strong>20 kg</strong> com <strong>60 N</strong> para frente. O atrito com o chão vale <strong>20 N</strong>, para trás. Qual é a aceleração?</p>",
         [("Resultante:", r"<span class='m'>\(F_R = 60 - 20 = 40\ \text{N}\)</span> (para frente)"),
          ("2ª lei:", r"<span class='m'>\(a = \dfrac{F_R}{m} = \dfrac{40}{20} = 2{,}0\ \text{m/s}^2\)</span>"),
          ("E se você empurrar com 20 N?", r"\(F_R = 0\): o carrinho segue com velocidade constante (1ª lei).")],
         rotulo="Exemplo resolvido: 2ª lei"),

 pergunta("Bicicleta ou caminhão?", "A mesma força resultante de 600 N age numa bicicleta com ciclista (100 kg) e num caminhão (6 000 kg). Qual é a aceleração do caminhão?",
          [r"\(6{,}0\ \text{m/s}^2\)", r"\(0{,}10\ \text{m/s}^2\)", r"\(600\ \text{m/s}^2\)", r"\(10\ \text{m/s}^2\)"], 1,
          r"\(a = 600 / 6\,000 = 0{,}10\ \text{m/s}^2\). A bicicleta: \(600/100 = 6{,}0\ \text{m/s}^2\). Mesma força, 60 vezes mais massa, 60 vezes menos aceleração."),

 livre("Voltando à aposta", "A nave segue reto",
       r'''<div class="cols"><div>
    <p><strong>Resposta: C.</strong> Longe de tudo, não há atrito nem outra força: a resultante é zero. Pela 1ª lei, a nave mantém a velocidade, em linha reta.</p>
    <p class="frag">É assim que sondas espaciais viajam anos com os motores desligados: só ligam para <mark>mudar</mark> a velocidade.</p>
   </div><div style="max-width:240px">''' + NAVE + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Força", "Interação entre corpos; vetor; newton (N). A soma é a resultante."),
          ("1ª lei", "Resultante zero: parado fica parado; em movimento segue em MU."),
          ("2ª lei", r"\(F_R = m \cdot a\). A aceleração tem o sentido da resultante.")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"2ª lei: o princípio fundamental": FIG["segunda_lei"]})
