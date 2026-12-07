from montar_aula import *

SLUG = "impulso-colisoes-parte-2"
SERIE = "1-serie"
TITULO = "Quantidade de movimento e colisões · Parte 2"
COBERTURA = """Parte 2 de 2 (1 período). Sistema isolado e conservação da quantidade de movimento; noções de choques
mecânicos: elástico (conserva Ec), inelástico e perfeitamente inelástico (corpos grudam); recuo
(EM13CNT101FIS/ES, EM13CNT205FISa/ES, EM13CNT301FISa/ES). Pré-requisito: Parte 1 (Q, impulso)."""
SCRIPTS = ["colisao.js"]

CARRINHOS = '''<svg class="illus" viewBox="0 0 240 120" role="img" aria-label="Carrinho em movimento indo bater em outro parado">
 <path d="M0 96H240" stroke="#555" stroke-width="8"/>
 <rect x="20" y="56" width="60" height="34" fill="#9fd4ff" stroke="#111" stroke-width="4"/><rect x="150" y="56" width="60" height="34" fill="#ffb3a8" stroke="#111" stroke-width="4"/>
 <path d="M86 70h40" stroke="#ff4f3a" stroke-width="6"/><path d="M136 70l-12-8v16z" fill="#ff4f3a"/>
 <text x="30" y="46" font-size="14" font-weight="800">1 kg · 4 m/s</text><text x="150" y="46" font-size="14" font-weight="800">1 kg · parado</text></svg>'''

SIM = r'''<div class="sim-ep" data-colisao>
   <canvas class="card cena" data-c2-cena aria-label="Dois carrinhos num trilho antes e depois da colisão"></canvas>
   <div>
    <div class="ctrl"><label>Massa de A <output data-c2-o-m1>1 kg</output></label><input type="range" min="1" max="5" step="1" value="1" data-c2-m1></div>
    <div class="ctrl"><label>Massa de B <output data-c2-o-m2>1 kg</output></label><input type="range" min="1" max="5" step="1" value="1" data-c2-m2></div>
    <div class="ctrl"><label>Velocidade de A <output data-c2-o-v1>4 m/s</output></label><input type="range" min="0" max="6" step="1" value="4" data-c2-v1></div>
    <div class="ctrl"><label>Velocidade de B <output data-c2-o-v2>0 m/s</output></label><input type="range" min="-4" max="4" step="1" value="0" data-c2-v2></div>
    <div class="ctrl"><label>Tipo de colisão <output data-c2-o-e>grudam (e = 0)</output></label><input type="range" min="0" max="1" step="0.5" value="0" data-c2-e></div>
    <div class="btns"><button class="btn primary" data-c2-play>▶ Iniciar</button><button class="btn" data-c2-reset>↺</button></div>
    <p class="pista-leitura" data-c2-leitura></p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Energia", "Quantidade de<br>movimento e colisões", "Parte 2: o que se conserva numa batida.",
      "EM13CNT101FIS/ES · EM13CNT205FISa/ES · EM13CNT301FISa/ES"),

 livre("Retomando a parte 1", "Impulso e quantidade de movimento",
       r'''<div class="cols" style="grid-template-columns:1fr 1fr"><div class="card" style="padding:1em 1.2em"><h3>Quantidade de movimento</h3><p>\(\vec Q = m \vec v\), em kg·m/s.</p></div>
   <div class="card" style="padding:1em 1.2em"><h3>Teorema do impulso</h3><p>\(\vec F \Delta t = \Delta \vec Q\): para mudar \(Q\), é preciso força durante um tempo.</p></div></div>
   <p class="frag" style="margin-top:1em">Hoje: numa batida, cada corpo recebe um impulso do outro. O que acontece com a <mark>soma</mark> das quantidades de movimento?</p>''',
       rotulo="Retomada da parte 1"),

 previsao("Um carrinho de 1 kg a 4 m/s bate num igual, parado, e os dois grudam. Com que velocidade seguem juntos?",
          ["4 m/s", "2 m/s", "1 m/s", "Param."], 1,
          texto='<span style="display:block;max-width:200px">' + CARRINHOS + '</span>'),

 conceito("Conservação da quantidade de movimento",
          "Num <mark>sistema isolado</mark> (forças externas desprezíveis durante a interação), a quantidade de movimento <strong>total</strong> não muda. Vale para batidas, empurrões e explosões.",
          ["Por quê? Pela 3ª lei, A e B trocam forças iguais e opostas pelo mesmo tempo: os impulsos se cancelam na soma.",
           "Cuidado: é uma soma de <strong>vetores</strong>; velocidades para a esquerda entram com sinal negativo."],
          formula=("Sistema isolado", r"\(\vec Q_{antes} = \vec Q_{depois}\)", [(r"\(m_A v_A + m_B v_B\)", r"\(= m_A v_A' + m_B v_B'\)")])),

 livre("Simulação", "Batidas no trilho", SIM, rotulo="Simulação: colisões"),

 conceito("Tipos de colisão",
          "A quantidade de movimento se conserva em <strong>toda</strong> colisão. A energia cinética, não:",
          ["<strong>Elástica:</strong> a energia cinética também se conserva (bolas de bilhar, aproximadamente).",
           "<strong>Inelástica:</strong> parte da energia cinética vira térmica, som e deformação.",
           "<strong>Perfeitamente inelástica:</strong> os corpos <strong>grudam</strong> e seguem juntos; é a que mais perde energia cinética."],
          direita='''<svg class="illus" viewBox="0 0 220 170" role="img" aria-label="Antes e depois de uma colisão em que os carrinhos grudam"><path d="M0 70H220M0 150H220" stroke="#555" stroke-width="6"/><rect x="20" y="40" width="40" height="26" fill="#9fd4ff" stroke="#111" stroke-width="3"/><rect x="120" y="40" width="40" height="26" fill="#ffb3a8" stroke="#111" stroke-width="3"/><path d="M64 52h30" stroke="#ff4f3a" stroke-width="5"/><path d="M102 52l-10-7v14z" fill="#ff4f3a"/><rect x="90" y="120" width="40" height="26" fill="#9fd4ff" stroke="#111" stroke-width="3"/><rect x="130" y="120" width="40" height="26" fill="#ffb3a8" stroke="#111" stroke-width="3"/><path d="M174 132h20" stroke="#ff4f3a" stroke-width="5"/><path d="M202 132l-10-7v14z" fill="#ff4f3a"/><text x="4" y="24" font-size="14" font-weight="800">antes</text><text x="4" y="110" font-size="14" font-weight="800">depois (grudados)</text></svg>'''),

 mitos([("Numa batida, a energia cinética sempre se conserva.",
         "Quem sempre se conserva (no sistema isolado) é a <strong>quantidade de movimento</strong>. A energia cinética só na colisão elástica."),
        ("Se a quantidade de movimento total é zero, nada se move.",
         "Dois patinadores parados se empurram: \\(Q_{total} = 0\\) antes e depois, mas os dois se movem, em <strong>sentidos opostos</strong>.")]),

 exemplo("Caminhão contra carro parado",
         r"<p>Um caminhão de <strong>4 000 kg</strong> a <strong>10 m/s</strong> bate num carro parado de <strong>1 000 kg</strong>, e os dois seguem grudados.</p>",
         [("Conservação de Q:", r"<span class='m'>\(4\,000 \cdot 10 + 0 = 5\,000 \cdot v\)</span>"),
          ("Velocidade final:", r"<span class='m'>\(v = 40\,000 / 5\,000 = 8{,}0\ \text{m/s}\)</span>"),
          ("Energia cinética:", r"antes \(200\ \text{kJ}\); depois \(\tfrac{5\,000 \cdot 8^2}{2} = 160\ \text{kJ}\)"),
          ("Conclusão:", r"40 kJ viraram deformação, calor e som; \(Q\) se conservou.")],
         rotulo="Exemplo resolvido: colisão perfeitamente inelástica"),

 pergunta("O recuo da patinadora", "Uma patinadora de 40 kg, parada no gelo, arremessa uma bola de 2,0 kg para frente a 10 m/s. Com que velocidade ela recua?",
          [r"\(0{,}50\ \text{m/s}\)", r"\(2{,}0\ \text{m/s}\)", r"\(5{,}0\ \text{m/s}\)", r"\(10\ \text{m/s}\)"], 0,
          r"\(Q_{antes} = 0\). Depois: \(2{,}0 \cdot 10 + 40 \cdot v = 0 \Rightarrow v = -0{,}50\ \text{m/s}\): ela recua, no sentido oposto ao da bola."),

 livre("Voltando à aposta", "Seguem a 2 m/s",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Antes: \(Q = 1 \cdot 4 = 4\ \text{kg·m/s}\). Depois, 2 kg juntos: \(2 \cdot v = 4 \Rightarrow v = 2\ \text{m/s}\).</p>
    <p class="frag">A energia cinética caiu de 8 J para 4 J: metade virou deformação e calor. A quantidade de movimento, essa, <mark>não mudou</mark>.</p>
   </div><div style="max-width:230px">''' + CARRINHOS + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Conservação", r"Sistema isolado: \(\vec Q_{antes} = \vec Q_{depois}\)."),
          ("Colisões", "Q sempre se conserva. Ec: só na elástica."),
          ("Grudam", "Perfeitamente inelástica: seguem juntos; maior perda de energia cinética.")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"Conservação da quantidade de movimento": (FIG["conservacao_q"], "pp")})
