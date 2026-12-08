from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "luz-sombra-cor"
SERIE = "2-serie"
TITULO = "Introdução à óptica: luz, sombra e cor"
DURACAO_MIN = 55
COBERTURA = """1 período (cerca de 57 min). Fontes primárias e secundárias; meios transparentes, translúcidos e opacos; princípios da
óptica geométrica (propagação retilínea, independência, reversibilidade); sombra e penumbra; câmara escura (semelhança de triângulos,
imagem invertida); cor: luz branca como mistura, reflexão seletiva, mistura aditiva das telas.
EM13CNT205FISc/ES, EM13CNT308 (2ª série · 3º tri, Óptica). Abre a óptica geométrica."""
SCRIPTS = ["luzcor.js"]

SIM_SOMBRA = r'''<div class="sim-ep" data-sombra>
   <canvas class="card cena" style="height:clamp(240px,50vh,390px)" data-so-cena aria-label="Fonte de luz, objeto opaco e anteparo com sombra e penumbra"></canvas>
   <div>
    <div class="ctrl"><label>Tamanho da fonte: <output data-so-o-fonte></output></label><input type="range" min="2" max="100" step="2" value="4" data-so-fonte></div>
    <div class="ctrl"><label>Posição do objeto: <output data-so-o-obj></output></label><input type="range" min="25" max="85" step="1" value="50" data-so-obj></div>
    <p class="pista-leitura" data-so-leitura></p>
    <p class="hint">Linhas amarelas: raios que passam rente ao objeto. O anteparo mostra quanta luz chega em cada ponto.</p>
   </div>
  </div>'''

SIM_CORES = r'''<div class="sim-ep" data-cores>
   <canvas class="card cena" style="height:clamp(240px,50vh,390px)" data-cr-cena aria-label="Objetos coloridos iluminados por lâmpadas vermelha, verde e azul"></canvas>
   <div>
    <p style="margin:0 0 .2em"><strong>Liga e desliga as lâmpadas:</strong></p>
    <div class="btns"><button class="btn primary" data-cr-luz="r">Vermelha</button><button class="btn primary" data-cr-luz="g">Verde</button><button class="btn primary" data-cr-luz="b">Azul</button><button class="btn" data-cr-branca>Todas (branca)</button></div>
    <p class="pista-leitura" data-cr-leitura></p>
    <p class="hint">Modelo simples com três cores de luz, como os pontinhos de uma tela de celular.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 2ª série · Óptica", "Luz, sombra<br>e cor", "Por que a camisa vermelha é vermelha?",
      "EM13CNT205FISc/ES · EM13CNT308"),

 previsao("Uma camisa vermelha é iluminada só com luz azul. Ela vai parecer…",
          ["vermelha.", "roxa.", "preta (bem escura).", "azul."], 2,
          texto='<span style="display:block;max-width:220px">' + FIGS['palco_azul'] + '</span>'),

 conceito("Como enxergamos",
          "Vemos um objeto quando a luz que sai dele <mark>chega aos nossos olhos</mark>. O olho só recebe luz; não lança nada.",
          ["<strong>Fonte primária</strong>: produz luz (Sol, lâmpada). <strong>Secundária</strong>: só reflete (Lua, livro, você).",
           "Meios <strong>transparentes</strong> (vidro limpo), <strong>translúcidos</strong> (vidro fosco) e <strong>opacos</strong> (parede).",
           "Princípios: a luz anda em <strong>linha reta</strong> num meio uniforme; feixes se cruzam sem se atrapalhar; o caminho pode ser feito de volta."],
          direita=FIGS['como_vemos'], rotulo="Conceito: como enxergamos"),

 conceito("Sombra e penumbra",
          "Como a luz anda em linha reta, um objeto opaco deixa atrás de si uma região sem luz: a <mark>sombra</mark>.",
          ["Fonte pequena (pontual): sombra de borda nítida.",
           "Fonte grande (extensa): aparece a <strong>penumbra</strong>, onde só parte da fonte ilumina.",
           "Eclipses são sombras: a da Lua na Terra ou a da Terra na Lua."],
          rotulo="Conceito: sombra e penumbra"),

 livre("Simulação", "Sombra e penumbra", SIM_SOMBRA, rotulo="Simulação: sombra e penumbra"),

 exemplo("Câmara escura",
         r"<p>Uma caixa fechada com um furinho numa face forma, na face oposta (20 cm atrás), a imagem de um prédio de 15 m que está a 30 m do furo. Qual a altura da imagem?</p>",
         [("Raios em linha reta:", r"os raios do topo e da base cruzam no furo: a imagem fica <strong>invertida</strong>"),
          ("Semelhança de triângulos:", r"\(\dfrac{i}{o} = \dfrac{p'}{p}\)"),
          ("Conta:", r"\(i = 15\ \text{m}\times\dfrac{0{,}20\ \text{m}}{30\ \text{m}} = 0{,}10\) m"),
          ("Leitura:", r"imagem de <strong>10 cm</strong>, de cabeça para baixo.")],
         rotulo="Exemplo resolvido: câmara escura"),

 conceito("De onde vem a cor",
          "A luz branca é uma <mark>mistura de cores</mark>: um prisma a separa, como mostrou Newton no século 17.",
          ["Um objeto <strong>reflete</strong> algumas cores e <strong>absorve</strong> as outras. Vemos a cor refletida.",
           "Camisa vermelha: reflete o vermelho e absorve o resto. Papel branco: reflete todas. Preto: absorve quase todas.",
           "A cor que vemos depende do objeto <strong>e</strong> da luz que chega nele.",
           "Telas misturam luz vermelha, verde e azul: vermelho + verde dá amarelo; as três juntas dão branco."],
          rotulo="Conceito: cor"),

 livre("Simulação", "Luz colorida sobre objetos", SIM_CORES, rotulo="Simulação: luz e cor"),

 mitos([("O olho lança alguma coisa até o objeto para enxergar.",
         "O olho só recebe luz. No escuro total, ninguém enxerga nada, nem gatos."),
        ("A cor está só no objeto.",
         "A cor depende da luz que ilumina. Sob luz azul, a camisa vermelha fica escura.")]),

 pergunta("Mistura na tela", "Na tela do celular, pontinhos vermelhos e verdes acesos juntos, sem o azul, parecem:",
          ["marrons.", "amarelos.", "pretos.", "brancos."], 1,
          "Na mistura de luzes (aditiva), vermelho + verde = amarelo. Com o azul também aceso, dá branco."),

 livre("Voltando à aposta", "A camisa fica escura",
       r'''<div class="cols"><div>
    <p><strong>Resposta: C.</strong> A camisa vermelha só reflete luz vermelha. Sob luz azul, não há vermelho para refletir: ela absorve quase tudo e parece preta.</p>
    <p class="frag">É por isso que roupas mudam de cor em festas com luz colorida.</p>
   </div><div style="max-width:240px">''' + FIGS['palco_azul'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Ver", "A luz chega ao olho; ele não emite nada."),
          ("Linha reta", "Explica sombra, penumbra e câmara escura."),
          ("Cor", "O objeto reflete parte da luz; depende também da luz que chega."),
          ("Telas", "Vermelho, verde e azul se somam.")]),
]
