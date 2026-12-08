from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "lentes-esfericas"
SERIE = "2-serie"
TITULO = "Lentes esféricas"
DURACAO_MIN = 52
COBERTURA = """1 período (cerca de 52 min). Lentes convergentes e divergentes (no ar), focos e raios notáveis; casos de imagem da
convergente (câmera e olho, projetor, lupa) e da divergente (sempre virtual, direita, menor); equação de Gauss e aumento;
vergência em dioptrias ("graus" dos óculos); cobrir metade da lente não corta a imagem.
EM13CNT205FISc/ES, EM13CNT308 (2ª série · 3º tri, Óptica). Pré-requisitos: Espelhos esféricos e Refração."""
SCRIPTS = ["bancada.js"]

SIM = r'''<div class="sim-ep" data-bancada>
   <canvas class="card cena" style="height:clamp(250px,54vh,410px)" data-bc-cena aria-label="Lente com objeto, raios notáveis e imagem"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-bc-tipo="convergente">Convergente</button><button class="btn" data-bc-tipo="divergente">Divergente</button></div>
    <div class="ctrl"><label>Distância do objeto (p) <output data-bc-o-p></output></label><input type="range" min="3" max="40" step="1" value="25" data-bc-p></div>
    <p class="pista-leitura" data-bc-leitura></p>
    <p class="hint">Distância focal: 10 cm. Aproxime o objeto da convergente até menos de 10 cm: ela vira uma lupa.</p>
   </div>
  </div>'''

TABELA = r'''<table class="compare" style="font-size:.8em">
 <thead><tr><th>Objeto (lente convergente)</th><th>Imagem</th><th>Exemplo</th></tr></thead>
 <tbody><tr><td>Muito longe (além de 2F)</td><td>real, invertida, menor</td><td>câmera do celular, olho</td></tr>
 <tr><td>Entre F e 2F</td><td>real, invertida, maior</td><td>projetor</td></tr>
 <tr><td>Sobre F</td><td>imprópria (raios paralelos)</td><td>lanterna, farol</td></tr>
 <tr><td>Entre F e a lente</td><td>virtual, direita, maior</td><td>lupa</td></tr>
 <tr><td colspan="3"><strong>Divergente</strong>: sempre virtual, direita e menor (óculos de míope, olho mágico de porta).</td></tr></tbody></table>'''

SLIDES = [
 capa("Física · 2ª série · Óptica", "Lentes<br>esféricas", "Da lupa à câmera do celular.",
      "EM13CNT205FISc/ES · EM13CNT308"),

 previsao("Uma lente projeta uma imagem na parede. Se você cobrir metade da lente, a imagem…",
          ["perde a metade.", "fica inteira, porém mais escura.", "some.", "fica de cabeça para baixo."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['lupa_banner'] + '</span>'),

 conceito("Convergentes e divergentes",
          "Lentes desviam a luz por <mark>refração</mark>. No ar, a forma diz o efeito:",
          ["<strong>Convergente</strong> (bordas finas): raios paralelos se juntam no foco F'.",
           "<strong>Divergente</strong> (bordas grossas): raios paralelos se espalham, como se viessem do foco F.",
           "Raios notáveis: paralelo ao eixo sai pelo foco; pelo centro óptico passa sem desviar; pelo foco sai paralelo."],
          direita=FIGS['lentes_tipos'], rotulo="Conceito: tipos de lente"),

 livre("Simulação", "Bancada da lente", SIM, rotulo="Simulação: lentes"),

 livre("Casos de imagem", "Onde está o objeto, como é a imagem", TABELA, rotulo="Tabela: casos de imagem em lentes"),

 conceito("Gauss e o \"grau\" dos óculos",
          "A mesma equação dos espelhos vale para as lentes delgadas.",
          ["\\(f\\) positivo na convergente e negativo na divergente; \\(p'\\) positivo: imagem real, do outro lado da lente.",
           "<strong>Vergência</strong> \\(V = 1/f\\), com \\(f\\) em metros, medida em <strong>dioptrias</strong>: é o \"grau\" dos óculos.",
           "Óculos de +2 graus: convergente com \\(f = 0{,}5\\) m. De −2 graus: divergente com \\(f = -0{,}5\\) m."],
          formula=("Lentes delgadas", r"\(\dfrac{1}{f} = \dfrac{1}{p} + \dfrac{1}{p'}\)", [(r"\(A\)", r"\(= -\dfrac{p'}{p}\)"), (r"\(V\)", r"\(= \dfrac{1}{f}\) (di)")]),
          rotulo="Conceito: Gauss e vergência"),

 exemplo("A lupa",
         r"<p>Uma lupa tem \(f = 5\) cm. Você a segura a 4 cm de uma formiga. Onde está a imagem e quanto ela aumenta?</p>",
         [("Gauss:", r"\(\tfrac{1}{p'} = \tfrac{1}{5}-\tfrac{1}{4} = -\tfrac{1}{20}\Rightarrow p' = -20\) cm"),
          ("Aumento:", r"\(A = -\tfrac{p'}{p} = \tfrac{20}{4} = 5\)"),
          ("Natureza:", r"\(p' < 0\): virtual, do mesmo lado da formiga; \(A > 0\): direita"),
          ("Leitura:", r"a formiga parece <strong>5 vezes maior</strong>, a 20 cm da lente.")],
         rotulo="Exemplo resolvido: lupa"),

 conceito("Onde usamos",
          "Lentes estão em toda parte:",
          ["<strong>Câmera do celular</strong> e <strong>olho</strong>: objeto longe, imagem real, menor e invertida no sensor ou na retina.",
           "<strong>Projetor</strong>: objeto perto do foco, imagem real e ampliada na tela.",
           "<strong>Lupa</strong>: objeto entre o foco e a lente.",
           "<strong>Óculos</strong>: convergentes ou divergentes, conforme o defeito da visão (próxima aula)."],
          rotulo="Conceito: aplicações de lentes"),

 mitos([("Cobrir metade da lente corta metade da imagem.",
         "Cada ponto da imagem recebe luz de toda a lente. Coberta pela metade, a imagem fica <strong>inteira, mais escura</strong>."),
        ("Toda lente aumenta.",
         "A divergente sempre forma imagem menor; a convergente só aumenta em certas posições.")]),

 pergunta("Grau negativo", "Óculos com lentes de −2 dioptrias têm lentes:",
          ["convergentes com f = 2 m.", "divergentes com f = −0,5 m.", "convergentes com f = 0,5 m.", "divergentes com f = −2 m."], 1,
          "V = 1/f → f = 1/(−2) = −0,5 m. Vergência negativa: lente divergente."),

 livre("Voltando à aposta", "A imagem fica inteira",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Luz de cada ponto do objeto passa por toda a lente e se junta num ponto da imagem. Cobrindo metade, cada ponto da imagem recebe só metade da luz: a imagem continua inteira, mas mais escura.</p>
    <p class="frag">Teste com uma lupa projetando uma janela numa folha de papel.</p>
   </div><div style="max-width:240px">''' + FIGS['lupa_banner'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Convergente", "Bordas finas; imagem real ou, perto do foco, virtual e maior (lupa)."),
          ("Divergente", "Bordas grossas; sempre virtual, direita e menor."),
          ("Gauss", "1/f = 1/p + 1/p'; A = −p'/p."),
          ("Grau", "V = 1/f em dioptrias: + convergente, − divergente.")]),
]
