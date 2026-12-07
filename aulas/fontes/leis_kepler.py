from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "leis-kepler"
SERIE = "2-serie"
TITULO = "Leis de Kepler"
COBERTURA = """1 período (cerca de 48 min). As três leis de Kepler: órbitas elípticas com o Sol num foco (excentricidade
pequena dos planetas), áreas iguais em tempos iguais (mais rápido no periélio), T²/a³ constante (dados reais do
Sistema Solar, NASA). Contexto: dados de Tycho Brahe; publicação em 1609 e 1619. Estações do ano não vêm da
distância ao Sol. EM13CNT201FIS/ES, EM13CNT204, EM13CNT209FIS/ES (2ª série · 1º tri).
Pré-requisitos: Modelos planetários; Movimento circular."""
SCRIPTS = ["kepler.js"]

SIM = r'''<div class="sim-ep" data-kepler>
   <canvas class="card cena" style="height:clamp(240px,52vh,400px)" data-k2-cena aria-label="Órbita elíptica com o Sol num foco e as áreas varridas em tempos iguais"></canvas>
   <div>
    <div class="ctrl"><label>Excentricidade <output data-k2-o-e>0,5</output></label><input type="range" min="0" max="0.8" step="0.1" value="0.5" data-k2-e></div>
    <div class="btns"><button class="btn" data-k2-areas>Áreas</button><button class="btn" data-k2-reset>↺ Recomeçar a volta</button></div>
    <p class="pista-leitura" data-k2-leitura></p>
    <p class="hint">Cada setor colorido é varrido no mesmo tempo (1/12 do período). A excentricidade da Terra é 0,017: a órbita parece um círculo.</p>
   </div>
  </div>'''

TABELA = r'''<table class="compare" style="font-size:.75em;margin-top:.4em">
 <thead><tr><th>Planeta</th><th>a (UA)</th><th>T (anos)</th><th>T²/a³</th></tr></thead>
 <tbody><tr><td>Mercúrio</td><td>0,387</td><td>0,241</td><td>1,00</td></tr><tr><td>Vênus</td><td>0,723</td><td>0,615</td><td>1,00</td></tr>
 <tr><td>Terra</td><td>1,000</td><td>1,000</td><td>1,00</td></tr><tr><td>Marte</td><td>1,524</td><td>1,881</td><td>1,00</td></tr>
 <tr><td>Júpiter</td><td>5,20</td><td>11,86</td><td>1,00</td></tr><tr><td>Saturno</td><td>9,57</td><td>29,4</td><td>0,99</td></tr></tbody></table>
 <p class="hint" style="margin:.2em 0 0">Fonte: NASA, Planetary Fact Sheet. UA: distância média Terra–Sol.</p>'''

SLIDES = [
 capa("Física · 2ª série · Gravitação", "Leis de<br>Kepler", "Três regras que os dados de Marte revelaram.",
      "EM13CNT201FIS/ES · EM13CNT204 · EM13CNT209FIS/ES"),

 previsao("Ao longo da órbita, um planeta anda sempre com a mesma velocidade?",
          ["Sim, a velocidade é constante.", "Não: é mais rápido perto do Sol.", "Não: é mais rápido longe do Sol.", "Depende do tamanho do planeta."], 1,
          texto='<span style="display:block;max-width:230px">' + FIGS["observador_marte"] + '</span>'),

 conceito("1ª lei: órbitas elípticas",
          "Kepler analisou as medidas de Marte feitas por <mark>Tycho Brahe</mark>, as mais precisas da época, e viu que nenhuma combinação de círculos se ajustava a elas.",
          ["As órbitas são <strong>elipses</strong>, com o Sol num dos <strong>focos</strong>.",
           "<strong>Periélio</strong>: ponto mais próximo do Sol. <strong>Afélio</strong>: o mais distante.",
           "Para os planetas, as elipses são quase círculos: a da Terra tem excentricidade 0,017.",
           "Publicada em 1609, junto com a 2ª lei."],
          direita=FIGS['elipse']),

 livre("Simulação", "Áreas iguais em tempos iguais", SIM, rotulo="Simulação: órbita e áreas varridas"),

 conceito("2ª lei: áreas iguais",
          "A linha que liga o Sol ao planeta varre <mark>áreas iguais em tempos iguais</mark>.",
          ["Perto do Sol, a linha é curta: para varrer a mesma área, o planeta precisa andar <strong>mais rápido</strong>.",
           "Longe do Sol, anda mais devagar.",
           "A Terra é um pouco mais rápida no início de janeiro (periélio) do que no início de julho (afélio)."]),

 mitos([("É verão quando a Terra está mais perto do Sol.",
         "A Terra fica mais perto do Sol no início de <strong>janeiro</strong>, inverno no hemisfério norte. As estações vêm da <strong>inclinação do eixo</strong>."),
        ("As órbitas dos planetas são elipses bem achatadas.",
         "São quase circulares. Os desenhos dos livros exageram a elipse para mostrar a ideia.")]),

 conceito("3ª lei: o período e o tamanho da órbita",
          "Quanto maior a órbita, mais longo o período, numa relação exata, publicada por Kepler em 1619:",
          [r"\(T^2/a^3\) tem o <strong>mesmo valor</strong> para todos os planetas do Sistema Solar.",
           "Em anos e unidades astronômicas (UA), esse valor é 1."],
          formula=("3ª lei de Kepler", r"\(\dfrac{T^2}{a^3} = \text{constante}\)", [(r"\(T\)", "período da órbita"), (r"\(a\)", "semieixo maior (distância média ao Sol)")]),
          rotulo="Conceito: 3ª lei de Kepler"),

 livre("Dados reais", "A 3ª lei nos planetas", '<div class="cols"><div>' + TABELA + r'''</div><div>
   <p>Mercúrio dá a volta em 88 dias; Saturno, em quase 30 anos. Mesmo assim, \(T^2/a^3\) dá praticamente o mesmo número.</p>
   <p class="frag"><mark>Uma regra simples por trás de números tão diferentes</mark> pedia uma explicação. Ela veio com Newton e a gravitação universal (próxima aula).</p></div></div>''',
       rotulo="Tabela: a 3ª lei nos planetas"),

 exemplo("Um planeta a 4 UA",
         r"<p>Um asteroide gira em torno do Sol a uma distância média de <strong>4 UA</strong>. Qual é o seu período?</p>",
         [("3ª lei em anos e UA:", r"\(T^2 = a^3\)"),
          ("Conta:", r"<span class='m'>\(T^2 = 4^3 = 64 \Rightarrow T = 8\ \text{anos}\)</span>"),
          ("Conferindo:", r"está entre Marte (1,9 ano) e Júpiter (11,9 anos), como a distância.")],
         rotulo="Exemplo resolvido: 3ª lei"),

 pergunta("Júpiter", r"Júpiter está a cerca de 5,2 UA do Sol. Pela 3ª lei, seu período é de aproximadamente:",
          ["5,2 anos", "12 anos", "27 anos", "140 anos"], 1,
          r"\(T = \sqrt{5{,}2^3} \approx \sqrt{141} \approx 11{,}9\) anos. O valor medido é 11,86 anos."),

 livre("Voltando à aposta", "Mais rápido perto do Sol",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Pela 2ª lei, perto do Sol o planeta varre a mesma área andando mais: sua velocidade é maior no periélio.</p>
    <p class="frag">Cometas, com órbitas bem alongadas, passam rapidíssimo perto do Sol e passam a maior parte do tempo longe dele, devagar.</p>
   </div><div style="max-width:300px">''' + FIGS['orbita_terra'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("1ª lei", "Órbitas elípticas, com o Sol num foco. Para os planetas, quase círculos."),
          ("2ª lei", "Áreas iguais em tempos iguais: mais rápido perto do Sol."),
          ("3ª lei", r"\(T^2/a^3\) é igual para todos os planetas.")]),
]
