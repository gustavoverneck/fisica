from montar_aula import *

SLUG = "forca-leis-newton-parte-2"
SERIE = "1-serie"
TITULO = "Força e as Leis de Newton · Parte 2"
COBERTURA = """Parte 2 de 2. 3ª lei (ação e reação): forças em pares, em corpos diferentes, mesmo módulo,
mesma direção e sentidos opostos; por que não se anulam; consequência com a 2ª lei (EM13CNT303FISa/ES,
EM13CNT205FISb/ES). Revisão rápida das leis 1 e 2 na abertura. Prepara a aula de peso e normal
(peso e normal não são par de ação e reação)."""
SCRIPTS = ["acao-reacao.js"]

BATIDA = '''<svg class="illus" viewBox="0 0 260 150" role="img" aria-label="Caminhão e carro se chocando">
 <path d="M0 128H260" stroke="#111" stroke-width="4"/>
 <rect x="10" y="40" width="110" height="70" fill="#9fd4ff" stroke="#111" stroke-width="4"/><rect x="120" y="62" width="10" height="48" fill="#9fd4ff" stroke="#111" stroke-width="4"/>
 <circle cx="35" cy="116" r="12" fill="#555" stroke="#111" stroke-width="4"/><circle cx="100" cy="116" r="12" fill="#555" stroke="#111" stroke-width="4"/>
 <rect x="134" y="72" width="80" height="38" rx="8" fill="#ffd23f" stroke="#111" stroke-width="4"/>
 <circle cx="152" cy="116" r="10" fill="#555" stroke="#111" stroke-width="4"/><circle cx="198" cy="116" r="10" fill="#555" stroke="#111" stroke-width="4"/>
 <path d="M126 40l6 12 8-14 4 14" fill="none" stroke="#ff4f3a" stroke-width="4"/></svg>'''

SIM = r'''<div class="acao" data-acao>
   <canvas class="card" data-a-cena aria-label="Dois patinadores no gelo se empurrando"></canvas>
   <div>
    <div class="ctrl"><label>Massa de A <output data-a-o-m1>50 kg</output></label><input type="range" min="30" max="100" step="5" value="50" data-a-m1></div>
    <div class="ctrl"><label>Massa de B <output data-a-o-m2>75 kg</output></label><input type="range" min="30" max="100" step="5" value="75" data-a-m2></div>
    <div class="ctrl"><label>Força do empurrão <output data-a-o-F>150 N</output></label><input type="range" min="50" max="300" step="25" value="150" data-a-F></div>
    <div class="btns"><button class="btn primary" data-a-empurra>Empurrar</button><button class="btn" data-a-reset>↺</button></div>
    <p class="pista-leitura" data-a-leitura></p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Dinâmica", "Força e as<br>Leis de Newton", "Parte 2: ação e reação.",
      "EM13CNT303FISa/ES · EM13CNT205FISb/ES"),

 previsao("Um caminhão bate de frente num carro. Durante a batida, qual faz mais força no outro?",
          ["O caminhão.", "O carro.", "Os dois fazem forças iguais.", "Só o caminhão faz força."], 2,
          texto='<span style="display:block;max-width:210px">' + BATIDA + '</span>'),

 livre("Lembrando", "As duas primeiras leis",
       r'''<div class="cols" style="grid-template-columns:1fr 1fr"><div class="card" style="padding:1em 1.2em"><h3>1ª lei · inércia</h3><p>Resultante zero: o corpo fica parado ou segue em MU.</p></div>
   <div class="card" style="padding:1em 1.2em"><h3>2ª lei · princípio fundamental</h3><p>\(F_R = m \cdot a\): a resultante muda a velocidade.</p></div></div>
   <p class="frag" style="margin-top:1em">Hoje: <mark>de onde vêm as forças</mark>? Sempre de outro corpo. E esse outro corpo também recebe uma força.</p>''',
       rotulo="Revisão das leis 1 e 2"),

 livre("Simulação", "Patinadores no gelo", SIM, rotulo="Simulação: ação e reação"),

 conceito("3ª lei: ação e reação",
          "Se A faz força em B, então B faz força em A. As duas forças formam um <mark>par</mark>:",
          ["Mesmo <strong>módulo</strong> e mesma <strong>direção</strong>.",
           "<strong>Sentidos opostos</strong>.",
           "Agem em <strong>corpos diferentes</strong>: uma em A, outra em B.",
           "Nascem juntas, da mesma interação: nenhuma vem \"antes\"."],
          formula=("3ª lei de Newton", r"\(\vec F_{A \to B} = -\,\vec F_{B \to A}\)", [(r"\(\vec F_{A \to B}\)", "força que A faz em B"), (r"\(\vec F_{B \to A}\)", "força que B faz em A")],
                   "O sinal de menos indica sentido oposto.")),

 mitos([("Ação e reação se anulam, então nada se mexe.",
         "Elas agem em <strong>corpos diferentes</strong>. Só se anulam forças no <strong>mesmo</strong> corpo."),
        ("O mais forte (ou maior) faz mais força.",
         "As forças do par são <strong>iguais</strong>. O efeito é que muda: quem tem menos massa acelera mais (2ª lei).")]),

 conceito("Onde estão os pares?",
          "Para achar a reação, troque os nomes: <mark>\"A empurra B\"</mark> vira <mark>\"B empurra A\"</mark>.",
          ["<strong>Andar:</strong> o pé empurra o chão para trás; o chão empurra o pé para frente.",
                      "<strong>Foguete:</strong> empurra os gases para baixo; os gases empurram o foguete para cima.",
           "<strong>Peso:</strong> a Terra puxa você para baixo; você puxa a Terra para cima."],
          direita='''<svg class="illus" viewBox="0 0 260 210" role="img" aria-label="Foguete empurrando os gases para baixo e os gases empurrando o foguete para cima"><g transform="translate(30,0)"><path d="M100 20c30 30 30 90 26 110H74C70 110 70 50 100 20z" fill="#fff" stroke="#111" stroke-width="5"/><circle cx="100" cy="70" r="12" fill="#9fd4ff" stroke="#111" stroke-width="4"/><path d="M80 130l-20 28h24zM120 130l20 28h-24z" fill="#ff4f3a" stroke="#111" stroke-width="4"/><path d="M84 136c4 30 8 40 16 54 8-14 12-24 16-54z" fill="#ffd23f" stroke="#111" stroke-width="4"/></g><path d="M220 120V60" stroke="#111" stroke-width="6"/><path d="M220 46l-9 15h18z"/><path d="M40 130v50" stroke="#111" stroke-width="6"/><path d="M40 194l-9-15h18z"/><text x="200" y="140" font-size="13" font-weight="800">gases</text><text x="194" y="156" font-size="13" font-weight="800">no foguete</text><text x="14" y="108" font-size="13" font-weight="800">foguete</text><text x="8" y="124" font-size="13" font-weight="800">nos gases</text></svg>'''),

 exemplo("Os patinadores",
         r"<p>Ana (<strong>50 kg</strong>) e Bruno (<strong>75 kg</strong>) estão parados no gelo e se empurram com <strong>150 N</strong>. Qual a aceleração de cada um durante o empurrão?</p>",
         [("Força em cada um:", r"150 N, em sentidos opostos (3ª lei)."),
          ("Ana:", r"<span class='m'>\(a = \dfrac{150}{50} = 3{,}0\ \text{m/s}^2\)</span>"),
          ("Bruno:", r"<span class='m'>\(a = \dfrac{150}{75} = 2{,}0\ \text{m/s}^2\)</span>"),
          ("Conclusão:", r"mesma força, mas Ana sai mais rápido porque tem menos massa.")],
         rotulo="Exemplo resolvido: 3ª e 2ª leis"),

 pergunta("Qual é o par?", "Um livro está parado sobre a mesa. A Terra puxa o livro para baixo (peso). Qual é a reação a essa força?",
          ["A força da mesa no livro, para cima.", "O livro puxando a Terra para cima.", "O livro empurrando a mesa para baixo.", "Não há reação."], 1,
          "Trocando os nomes: \"a Terra puxa o livro\" vira \"o livro puxa a Terra\". A força da mesa no livro (normal) também é para cima, mas vem de <strong>outra</strong> interação: veremos na próxima aula."),

 livre("Voltando à aposta", "As forças são iguais",
       r'''<div class="cols"><div>
    <p><strong>Resposta: C.</strong> A força do caminhão no carro e a do carro no caminhão formam um par de ação e reação: têm o mesmo módulo.</p>
    <p class="frag">Então por que o carro sofre mais? Porque tem <mark>menos massa</mark>: a mesma força produz nele uma aceleração muito maior. E é a aceleração que machuca os ocupantes.</p>
   </div><div style="max-width:250px">''' + BATIDA + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("3ª lei", "Forças sempre em pares: mesmo módulo e direção, sentidos opostos."),
          ("Corpos diferentes", "Ação e reação não se anulam: agem em corpos diferentes."),
          ("Com a 2ª lei", "Mesma força, menos massa: mais aceleração.")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"3ª lei: ação e reação": (FIG["terceira_lei"], "p")})
