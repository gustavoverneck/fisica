from montar_aula import *
from figuras_3serie import FIG as FIGS

SLUG = "campo-magnetico-correntes"
SERIE = "3-serie"
TITULO = "Campo magnético de correntes: Oersted, espira e solenoide"
DURACAO_MIN = 52
COBERTURA = """1 período (cerca de 52 min). Experiência de Oersted (1820): corrente gera campo magnético; fio reto (B = μ₀i/2πd, linhas circulares,
regra da mão direita), espira (B = μ₀i/2R), solenoide (B = μ₀Ni/L, campo uniforme dentro, polos como um ímã), eletroímã.
μ₀ = 4π × 10⁻⁷ T·m/A. EM13CNT103FIS/ES, EM13CNT107 (3ª série · 3º tri). Pré-requisito: Ímãs e bússola."""
SCRIPTS = ["oersted.js"]

SIM = r'''<div class="sim-ep" data-oersted>
   <canvas class="card cena" style="height:clamp(250px,52vh,410px)" data-oe-cena aria-label="Bússolas em volta de um fio com corrente ou de uma bobina"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-oe-modo="fio">Fio reto</button><button class="btn" data-oe-modo="bobina">Solenoide</button><button class="btn" data-oe-sent>Inverter corrente</button></div>
    <div class="ctrl"><label>Corrente <output data-oe-o-i></output></label><input type="range" min="0" max="20" step="1" value="0" data-oe-i></div>
    <p class="pista-leitura" data-oe-leitura></p>
    <p class="hint">Comece com corrente zero e aumente devagar, como na experiência de Oersted.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 3ª série · Magnetismo", "Campo magnético<br>de correntes", "Oersted, espira, solenoide e eletroímã.",
      "EM13CNT103FIS/ES · EM13CNT107"),

 previsao("O guindaste do ferro-velho levanta sucata e depois a solta. Como?",
          ["Usa um ímã comum muito grande.", "Usa um eletroímã: liga e desliga a corrente.", "Usa cola.", "Usa vácuo."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['eletroima'] + '</span>'),

 conceito("A experiência de Oersted",
          "Em 1820, Oersted percebeu que a agulha de uma bússola se movia perto de um fio com corrente.",
          ["Conclusão: <mark>corrente elétrica cria campo magnético</mark>.",
           "Foi o início do eletromagnetismo: eletricidade e magnetismo estão ligados.",
           "Sem corrente, a bússola volta a apontar para o norte da Terra."],
          rotulo="Conceito: Oersted"),

 conceito("Fio reto",
          "Em volta de um fio reto, as linhas de campo são <mark>círculos</mark> centrados no fio.",
          ["<strong>Regra da mão direita</strong>: polegar no sentido da corrente; os dedos dobrados mostram o sentido do campo.",
           "O campo diminui com a distância ao fio.",
           "Símbolos: • corrente saindo do quadro; × corrente entrando."],
          formula=("Fio reto", r"\(B = \dfrac{\mu_0\, i}{2\pi d}\)", [(r"\(\mu_0\)", r"\(4\pi\times10^{-7}\) T·m/A"), (r"\(B\)", "tesla (T)")]),
          rotulo="Conceito: fio reto"),

 livre("Simulação", "Bússolas e correntes", SIM, rotulo="Simulação: campo de correntes"),

 conceito("Espira e solenoide",
          "Enrolando o fio, os campos se somam.",
          ["<strong>Espira</strong> (uma volta): campo no centro \\(B = \\mu_0 i/(2R)\\).",
           "<strong>Solenoide</strong> (bobina com muitas voltas): campo forte e quase uniforme dentro.",
           "Por fora, o solenoide se comporta como um ímã em barra, com polos N e S.",
           "Com um núcleo de ferro dentro, o campo fica muito mais forte: é o <strong>eletroímã</strong>."],
          formula=("Solenoide", r"\(B = \mu_0\,\dfrac{N\,i}{L}\)", [(r"\(N\)", "número de voltas"), (r"\(L\)", "comprimento (m)")]),
          rotulo="Conceito: espira e solenoide"),

 exemplo("Fio e bobina",
         r"<p>(a) Qual o campo a 5 cm de um fio com 10 A? (b) E dentro de um solenoide de 500 voltas, 25 cm de comprimento, com 2 A?</p>",
         [("(a)", r"\(B = \dfrac{4\pi\times10^{-7}\cdot10}{2\pi\cdot0{,}05} = 4{,}0\times10^{-5}\) T"),
          ("Comparação:", r"parecido com o campo da Terra (algumas dezenas de microtesla)"),
          ("(b)", r"\(B = 4\pi\times10^{-7}\cdot\dfrac{500\cdot2}{0{,}25} \approx 5{,}0\times10^{-3}\) T"),
          ("Leitura:", r"a bobina concentra o campo: mais de 100 vezes maior.")],
         rotulo="Exemplo resolvido: campo de correntes"),

 conceito("Eletroímãs no dia a dia",
          "Um eletroímã pode ser ligado, desligado e ter a força ajustada pela corrente.",
          ["Guindastes de ferro-velho e separação de metais na reciclagem.",
           "Campainhas, fechaduras elétricas, relés e motores.",
           "Alto-falantes e trens de levitação magnética."],
          rotulo="Conceito: eletroímãs"),

 mitos([("Só ímãs criam campo magnético.",
         "Toda corrente elétrica cria campo magnético. O magnetismo dos ímãs também vem de cargas em movimento nos átomos."),
        ("O campo em volta do fio aponta para o fio ou para longe dele.",
         "As linhas são círculos <strong>em volta</strong> do fio, não radiais.")]),

 pergunta("Dobrando", "Num solenoide, você dobra a corrente e também dobra o número de voltas (mesmo comprimento). O campo dentro fica:",
          ["igual.", "2 vezes maior.", "4 vezes maior.", "pela metade."], 2,
          "B = μ₀Ni/L: dobrar N e dobrar i multiplica B por 4."),

 livre("Voltando à aposta", "Um eletroímã",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> O guindaste tem uma grande bobina com núcleo de ferro. Com corrente, vira um ímã forte e levanta a sucata; desligando a corrente, o campo some e a carga cai.</p>
    <p class="frag">Um ímã comum não "desliga": seria difícil soltar a sucata.</p>
   </div><div style="max-width:240px">''' + FIGS['eletroima'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Oersted", "Corrente cria campo magnético (1820)."),
          ("Fio", "Círculos em volta; B = μ₀i/(2πd); mão direita."),
          ("Solenoide", "B = μ₀Ni/L; parece um ímã em barra."),
          ("Eletroímã", "Bobina com ferro: liga, desliga, ajusta.")]),
]
