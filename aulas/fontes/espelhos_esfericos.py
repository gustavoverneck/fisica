from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "espelhos-esfericos"
SERIE = "2-serie"
TITULO = "Espelhos esféricos"
DURACAO_MIN = 52
COBERTURA = """1 período (cerca de 52 min). Espelhos côncavo e convexo; vértice, foco e centro de curvatura (f = R/2); raios notáveis;
casos de imagem do côncavo (real e invertida além do foco; virtual, direita e maior entre o foco e o vértice) e do convexo (sempre
virtual, direita e menor); equação de Gauss e aumento; aplicações (maquiagem, faróis, retrovisores, garagens).
EM13CNT205FISc/ES, EM13CNT308 (2ª série · 3º tri, Óptica). Pré-requisito: Reflexão e espelhos planos."""
SCRIPTS = ["bancada.js"]

SIM = r'''<div class="sim-ep" data-bancada>
   <canvas class="card cena" style="height:clamp(250px,54vh,410px)" data-bc-cena aria-label="Espelho esférico com objeto, raios notáveis e imagem"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-bc-tipo="concavo">Côncavo</button><button class="btn" data-bc-tipo="convexo">Convexo</button></div>
    <div class="ctrl"><label>Distância do objeto (p) <output data-bc-o-p></output></label><input type="range" min="3" max="40" step="1" value="25" data-bc-p></div>
    <p class="pista-leitura" data-bc-leitura></p>
    <p class="hint">Distância focal: 10 cm. Leve o objeto para perto do espelho côncavo (menos de 10 cm) e veja a imagem mudar de lado.</p>
   </div>
  </div>'''

TABELA = r'''<table class="compare" style="font-size:.8em">
 <thead><tr><th>Objeto (espelho côncavo)</th><th>Imagem</th><th>Exemplo</th></tr></thead>
 <tbody><tr><td>Além de C</td><td>real, invertida, menor</td><td>telescópio refletor</td></tr>
 <tr><td>Sobre C</td><td>real, invertida, mesmo tamanho</td><td>—</td></tr>
 <tr><td>Entre C e F</td><td>real, invertida, maior</td><td>projeção numa parede</td></tr>
 <tr><td>Sobre F</td><td>imprópria (raios paralelos)</td><td>farol com lâmpada no foco</td></tr>
 <tr><td>Entre F e o vértice</td><td>virtual, direita, maior</td><td>espelho de maquiagem</td></tr>
 <tr><td colspan="3"><strong>Convexo</strong>: sempre virtual, direita e menor, para qualquer posição (retrovisor, garagem).</td></tr></tbody></table>'''

SLIDES = [
 capa("Física · 2ª série · Óptica", "Espelhos<br>esféricos", "Do espelho de maquiagem ao espelho da garagem.",
      "EM13CNT205FISc/ES · EM13CNT308"),

 previsao("Toda imagem de espelho é virtual (não dá para projetar)?",
          ["Sim, sempre.", "Não: o espelho côncavo pode formar imagem real.", "Só o convexo forma imagem real.", "Espelhos não formam imagens."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['garagem'] + '</span>'),

 conceito("Côncavo e convexo",
          "São pedaços de uma esfera espelhada: <mark>côncavo</mark> reflete do lado de dentro; <mark>convexo</mark>, do lado de fora.",
          ["Elementos: vértice (V), centro de curvatura (C) e foco (F). A distância focal é metade do raio: \\(f = R/2\\).",
           "Raio paralelo ao eixo reflete passando pelo foco (no convexo, parece vir do foco atrás).",
           "Raio pelo foco reflete paralelo. Raio pelo centro C volta sobre si mesmo."],
          direita=FIGS['espelhos_elementos'], rotulo="Conceito: côncavo e convexo"),

 livre("Simulação", "Bancada do espelho", SIM, rotulo="Simulação: espelhos esféricos"),

 livre("Casos de imagem", "Onde está o objeto, como é a imagem", TABELA, rotulo="Tabela: casos de imagem"),

 conceito("Equação de Gauss",
          "A posição e o tamanho da imagem podem ser calculados.",
          ["\\(p\\): distância do objeto; \\(p'\\): distância da imagem (positiva se real, negativa se virtual).",
           "\\(f\\) positivo no côncavo e negativo no convexo.",
           "Aumento \\(A = -p'/p\\): negativo, imagem invertida; positivo, direita; \\(|A| > 1\\), maior."],
          formula=("Equação dos pontos conjugados", r"\(\dfrac{1}{f} = \dfrac{1}{p} + \dfrac{1}{p'}\)", [(r"\(A\)", r"\(= -\dfrac{p'}{p} = \dfrac{i}{o}\)")]),
          rotulo="Conceito: equação de Gauss"),

 exemplo("Espelho côncavo de 10 cm",
         r"<p>Um espelho côncavo tem \(f = 10\) cm. Encontre a imagem para (a) \(p = 30\) cm e (b) \(p = 5\) cm.</p>",
         [("(a)", r"\(\tfrac{1}{p'} = \tfrac{1}{10}-\tfrac{1}{30} = \tfrac{2}{30}\Rightarrow p' = 15\) cm; \(A = -0{,}5\)"),
          ("Leitura (a):", r"real, invertida, metade do tamanho"),
          ("(b)", r"\(\tfrac{1}{p'} = \tfrac{1}{10}-\tfrac{1}{5} = -\tfrac{1}{10}\Rightarrow p' = -10\) cm; \(A = +2\)"),
          ("Leitura (b):", r"virtual, direita, <strong>duas vezes maior</strong>: espelho de maquiagem.")],
         rotulo="Exemplo resolvido: equação de Gauss"),

 conceito("Onde usamos",
          "Cada tipo de espelho resolve um problema.",
          ["<strong>Convexo</strong>: mostra uma região maior, com imagens menores. Retrovisores externos, garagens, ônibus e lojas.",
           "Por isso alguns retrovisores avisam que os objetos estão mais perto do que parecem.",
           "<strong>Côncavo</strong>: aumenta quando o rosto fica perto (maquiagem, barbear, dentista).",
           "Com a lâmpada no foco, gera feixe paralelo (lanternas, faróis); concentra a luz do Sol (fornos solares)."],
          rotulo="Conceito: aplicações"),

 mitos([("Toda imagem de espelho é virtual.",
         "O côncavo forma imagem <strong>real</strong> quando o objeto está além do foco: dá para projetar numa parede."),
        ("O espelho convexo aumenta as coisas.",
         "Ele sempre forma imagens <strong>menores</strong>, mas mostra um campo de visão maior.")]),

 pergunta("Retrovisor", "Por que o espelho da saída de garagem é convexo?",
          ["Porque aumenta os carros.", "Porque mostra uma região maior da rua.", "Porque forma imagem real.", "Porque concentra a luz."], 1,
          "O convexo forma imagens menores, mas cabe muito mais coisa nele: um campo visual maior."),

 livre("Voltando à aposta", "O côncavo forma imagem real",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Com o objeto além do foco de um espelho côncavo, os raios refletidos se cruzam de verdade na frente do espelho: a imagem é real e pode aparecer numa folha de papel.</p>
    <p class="frag">Teste: com uma colher bem polida (lado de dentro), olhe de longe: você aparece de cabeça para baixo.</p>
   </div><div style="max-width:240px">''' + FIGS['garagem'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Côncavo", "Real e invertida (objeto além de F); virtual e maior (entre F e V)."),
          ("Convexo", "Sempre virtual, direita e menor: campo visual amplo."),
          ("Gauss", "1/f = 1/p + 1/p'; A = −p'/p."),
          ("Usos", "Maquiagem, faróis, retrovisores, garagens.")]),
]
