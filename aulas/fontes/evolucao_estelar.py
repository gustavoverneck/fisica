from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "evolucao-estelar"
SERIE = "2-serie"
TITULO = "Evolução estelar"
DURACAO_MIN = 55
COBERTURA = """1 período (cerca de 55 min; o slide "Física hoje" é opcional). Nascimento (nuvem, protoestrela, anã marrom),
equilíbrio gravidade × pressão, sequência principal, a massa decide cor, brilho e tempo de vida (t ≈ 10 bi anos × M^-2,5),
dois caminhos (até 8 M☉: gigante vermelha, nebulosa planetária, anã branca, anã negra; acima: supergigante, supernova,
estrela de nêutrons ou buraco negro), densidade da estrela de nêutrons, origem dos elementos químicos.
EM13CNT201FIS/ES, EM13CNT209, EM13CNT301FISc/ES (2ª série · 1º tri, Astronomia e Cosmologia)."""
SCRIPTS = ["hr.js"]

SIM = r'''<div class="sim-ep" data-hr>
   <canvas class="card cena" style="height:clamp(300px,60vh,460px)" data-hr-cena aria-label="Diagrama H-R com o caminho da estrela escolhida"></canvas>
   <div>
    <p style="margin:0 0 .2em"><strong>Massa inicial da estrela</strong> (Sol = 1):</p>
    <div class="btns"><button class="btn" data-hr-m="0.05">0,05</button><button class="btn" data-hr-m="0.5">0,5</button><button class="btn" data-hr-m="1">1 (Sol)</button><button class="btn" data-hr-m="3">3</button><button class="btn" data-hr-m="12">12</button><button class="btn" data-hr-m="25">25</button></div>
    <div class="btns"><button class="btn" data-hr-play>❚❚ Pausar</button></div>
    <p class="pista-leitura" data-hr-leitura></p>
    <p class="hint">Cada ponto do gráfico é uma estrela: à esquerda as mais quentes (azuladas), em cima as mais brilhantes. Caminhos simplificados.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 2ª série · Astronomia e Cosmologia", "Evolução<br>estelar", "Estrelas nascem, vivem e morrem. A massa decide como.",
      "EM13CNT201FIS/ES · EM13CNT209 · EM13CNT301FISc/ES"),

 previsao("Daqui a alguns bilhões de anos, o Sol vai virar…",
          ["um buraco negro.", "uma anã branca.", "uma supernova.", "nada: ele vai brilhar para sempre."], 1,
          texto='<span style="display:block;max-width:230px">' + FIGS['ceu_estrelas'] + '</span>'),

 conceito("Como nasce uma estrela",
          "Uma nuvem de gás (quase só hidrogênio) e poeira se contrai pela <mark>gravidade</mark>. O centro esquenta até começar a <mark>fusão nuclear</mark>: hidrogênio vira hélio e libera energia.",
          ["<strong>Protoestrela</strong>: a bola de gás que ainda se contrai e esquenta.",
           "<strong>Estrela</strong>: a fusão começou. A gravidade puxa para dentro e a pressão do gás quente empurra para fora: equilíbrio.",
           "<strong>Anã marrom</strong>: com menos de 0,08 massa solar, a fusão do hidrogênio nunca \"acende\"."],
          direita=FIGS['equilibrio_estrela'], rotulo="Conceito: nascimento e equilíbrio"),

 conceito("A massa decide tudo",
          "Na maior parte da vida, a estrela funde hidrogênio no núcleo: é a <mark>sequência principal</mark>.",
          ["Mais massa: mais quente, mais brilhante e <strong>vida mais curta</strong>.",
           "Sol: cerca de <strong>10 bilhões de anos</strong> nessa fase; já tem 4,6 bilhões.",
           "8 massas solares: cerca de 55 milhões de anos."],
          formula=("Tempo de vida (estimativa)", r"\(t \approx 10^{10}\ \text{anos}\times\left(\dfrac{M}{M_\odot}\right)^{-2{,}5}\)", [(r"\(M\)", "massa da estrela"), (r"\(M_\odot\)", "massa do Sol")], "Regra aproximada, só para comparar estrelas."), rotulo="Conceito: massa e tempo de vida"),

 livre("Simulação", "A vida de uma estrela no diagrama H-R", SIM, rotulo="Simulação: diagrama H-R"),

 livre("Os dois caminhos", "O destino depende da massa",
       '<div class="ciclo" style="width:min(100%,128vh);margin:0 auto">' + FIGS['ciclo_estelar'].replace('class="illus"','class="illus" style="width:100%;max-width:none;max-height:none;height:auto"') + '</div>', rotulo="Ciclo de vida das estrelas"),

 conceito("Os restos das estrelas",
          "Quando a fusão termina, a gravidade espreme o que sobrou do núcleo.",
          ["<strong>Anã branca</strong> (estrelas como o Sol): do tamanho da Terra; uma colher de chá dela pesa mais que uma caminhonete.",
           "<strong>Anã negra</strong>: anã branca que esfriou de vez. Ainda não existe nenhuma: o Universo, com 13,8 bilhões de anos, é jovem demais.",
           "<strong>Estrela de nêutrons</strong> (após supernova): mais massa que o Sol em cerca de 20 km de diâmetro.",
           "<strong>Buraco negro</strong>: núcleos ainda mais massivos colapsam tanto que nem a luz escapa."],
          direita='<div style="max-width:min(100%,46vh);margin:0 auto">' + FIGS['restos'] + '</div>', rotulo="Conceito: os restos das estrelas"),

 exemplo("Quanto pesa uma colher de estrela de nêutrons?",
         r"<p>Massa: \(2{,}8\times10^{30}\) kg (1,4 Sol). Raio: 10 km. Colher de chá: 5 mL \(=5\times10^{-6}\) m³.</p>",
         [("Volume:", r"\(V=\tfrac{4}{3}\pi R^3\approx4{,}2\times10^{12}\) m³"),
          ("Densidade:", r"\(d=M/V\approx6{,}7\times10^{17}\) kg/m³"),
          ("Colher:", r"\(m=d\cdot V_c\approx3\times10^{12}\) kg"),
          ("Leitura:", r"<strong>3 bilhões de toneladas</strong> numa colher. Água: 1 000 kg/m³.")],
         rotulo="Exemplo resolvido: densidade de estrela de nêutrons"),

 conceito("Somos feitos de restos de estrelas",
          "Os elementos químicos do nosso corpo e da Terra foram fabricados em estrelas.",
          ["Hidrogênio e hélio vieram do começo do Universo.",
           "Carbono, oxigênio e outros, até o <strong>ferro</strong>, são produzidos por fusão dentro das estrelas.",
           "Elementos mais pesados que o ferro, como o ouro, surgem em supernovas e em colisões de estrelas de nêutrons.",
           "Esse material espalhado forma novas nuvens, de onde nasceram o Sol, a Terra e a vida."],
          rotulo="Conceito: origem dos elementos"),

 mitos([("As estrelas são eternas e todas iguais.",
         "Estrelas nascem, mudam e morrem; diferem em massa, cor, brilho e tempo de vida."),
        ("O Sol vai virar um buraco negro.",
         "O Sol tem massa pequena demais: vai virar gigante vermelha e terminar como <strong>anã branca</strong>."),
        ]),

 pergunta("Quem morre primeiro?", "Duas estrelas nascem juntas: uma com 1 massa solar e outra com 20. Qual termina a vida primeiro?",
          ["A de 1 massa solar.", "A de 20 massas solares.", "As duas juntas.", "Nenhuma: estrelas não morrem."], 1,
          "A de 20 massas solares gasta o combustível muito mais rápido: vive alguns milhões de anos, contra cerca de 10 bilhões da outra."),

 conceito("Física hoje: estrelas de nêutrons",
          "O interior de uma estrela de nêutrons é matéria mais densa que qualquer coisa possível num laboratório. Ninguém sabe ainda exatamente do que é feito o centro.",
          ["Em 2017, detectores de <strong>ondas gravitacionais</strong> registraram a colisão de duas estrelas de nêutrons, também observada com telescópios.",
           "Pesquisadores, inclusive no Brasil, comparam essas observações com modelos calculados em supercomputadores.",
           "É ciência em construção: as perguntas ainda estão abertas."],
          kicker="Pesquisa atual (opcional)", rotulo="Física hoje: estrelas de nêutrons"),

 livre("Voltando à aposta", "O Sol vai virar uma anã branca",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Daqui a cerca de 5 bilhões de anos, o Sol vira gigante vermelha, solta as camadas de fora (nebulosa planetária) e o núcleo fica como anã branca.</p>
    <p class="frag">Supernova e buraco negro são destinos de estrelas com mais de cerca de 8 massas solares.</p>
   </div><div style="max-width:250px">''' + FIGS['ceu_estrelas'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Nascimento", "Nuvem se contrai; a fusão de hidrogênio acende a estrela."),
          ("Massa", "Mais massa: mais quente, mais brilhante, vida mais curta."),
          ("Fim", "Até 8 M☉: anã branca. Acima: supernova, estrela de nêutrons ou buraco negro."),
          ("Nós", "Os elementos químicos foram feitos dentro de estrelas.")]),
]
