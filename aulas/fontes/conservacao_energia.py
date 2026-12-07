from montar_aula import *

SLUG = "conservacao-energia"
SERIE = "1-serie"
TITULO = "Conservação da energia mecânica"
COBERTURA = """1 período (cerca de 45 min). Energia mecânica (Ec + Ep); conservação sem forças dissipativas;
com atrito, a mecânica diminui e aparece energia térmica (a energia total se conserva); a velocidade
na queda não depende da massa (EM13CNT101/ES, EM13CNT205FISa/ES, EM13CNT301FISa/ES).
Pré-requisito: Energia cinética e energia potencial."""
SCRIPTS = ["montanha.js"]

RAMPA = '''<svg class="illus" viewBox="0 0 240 160" role="img" aria-label="Duas bolas, uma pesada e uma leve, no alto de rampas iguais">
 <path d="M10 30 Q60 140 230 145" fill="none" stroke="#111" stroke-width="5"/><path d="M0 150H240" stroke="#111" stroke-width="3"/>
 <circle cx="22" cy="22" r="13" fill="#555" stroke="#111" stroke-width="3"/><circle cx="48" cy="26" r="8" fill="#ffd23f" stroke="#111" stroke-width="3"/>
 <text x="64" y="24" font-size="14" font-weight="800">pesada e leve</text><text x="140" y="130" font-size="14" font-weight="800">v = ?</text></svg>'''

SIM = r'''<div class="sim-ep" data-montanha>
   <canvas class="card cena" style="height:clamp(260px,56vh,440px)" data-mo-cena aria-label="Carrinho numa pista com barras de energia"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-mo-pista="u">Meia-pista</button><button class="btn" data-mo-pista="russa">Montanha-russa</button><button class="btn" data-mo-atrito>Atrito</button></div>
    <div class="ctrl"><label>Altura de partida <output data-mo-o-h>8 m</output></label><input type="range" min="2" max="9" step="1" value="8" data-mo-h></div>
    <div class="btns"><button class="btn primary" data-mo-play>▶ Soltar</button><button class="btn" data-mo-reset>↺</button></div>
    <p class="pista-leitura" data-mo-leitura></p>
    <p class="hint">Massa 50 kg; câmera lenta 2×. A linha vermelha marca a altura de partida.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 1ª série · Energia", "Conservação da<br>energia mecânica", "A energia muda de forma, mas a conta fecha.",
      "EM13CNT101/ES · EM13CNT205FISa/ES · EM13CNT301FISa/ES"),

 previsao("Uma bola pesada e uma leve descem rampas lisas iguais, da mesma altura. Lá embaixo:",
          ["A pesada está mais rápida.", "A leve está mais rápida.", "As duas têm a mesma velocidade.", "Depende do tamanho."], 2,
          texto='<span style="display:block;max-width:190px">' + RAMPA + '</span>'),

 conceito("Energia mecânica",
          "A <mark>energia mecânica</mark> é a soma da cinética com a potencial. Sem atrito nem resistência do ar, ela se <strong>conserva</strong>: o que uma perde, a outra ganha.",
          ["Descendo: a potencial vira cinética.", "Subindo: a cinética vira potencial."],
          formula=("Conservação da energia mecânica", r"\(E_{c,A} + E_{p,A} = E_{c,B} + E_{p,B}\)", [(r"\(A, B\)", "dois pontos quaisquer do movimento"), (r"\(E_p\)", "gravitacional e/ou elástica")],
                   "Vale quando só peso, normal e força elástica realizam trabalho.")),

 livre("Simulação", "Na pista", SIM, rotulo="Simulação: conservação da energia mecânica"),

 conceito("E com atrito?",
          "Com atrito (ou resistência do ar), parte da energia mecânica vira <mark>energia térmica</mark>: pista, rodas e ar esquentam um pouco.",
          ["A energia mecânica <strong>diminui</strong>; o carrinho não volta à altura inicial.",
           "A energia <strong>total</strong> (mecânica + térmica + som…) continua a mesma: energia não some, se transforma.",
           r"A energia dissipada é igual ao trabalho do atrito: \(E_{dissipada} = |W_{at}|\)."],
          direita='''<svg class="illus" viewBox="0 0 220 170" role="img" aria-label="Barras de energia: mecânica diminui e térmica aumenta, total igual"><path d="M10 150H210" stroke="#111" stroke-width="4"/><g stroke="#111" stroke-width="3"><rect x="20" y="30" width="40" height="120" fill="#ffd23f"/><rect x="90" y="70" width="40" height="80" fill="#ffd23f"/><rect x="90" y="30" width="40" height="40" fill="#bbb"/><rect x="160" y="90" width="40" height="60" fill="#ffd23f"/><rect x="160" y="30" width="40" height="60" fill="#bbb"/></g><text x="16" y="168" font-size="13" font-weight="800">início</text><text x="94" y="168" font-size="13" font-weight="800">depois</text><text x="150" y="168" font-size="13" font-weight="800">mais tarde</text><text x="66" y="22" font-size="12" font-weight="700">cinza: térmica</text></svg>'''),

 mitos([("Com atrito, a energia some.",
         "Ela se transforma em energia térmica. A energia <strong>mecânica</strong> diminui; a <strong>total</strong>, não."),
        ("Quanto mais pesado, mais rápido chega embaixo.",
         "Sem atrito, \\(m g h = \\tfrac{m v^2}{2}\\): a massa aparece dos dois lados e se cancela. \\(v = \\sqrt{2 g h}\\).")]),

 exemplo("A descida da montanha-russa",
         r"<p>Um carrinho parte do repouso no alto de uma montanha-russa, a <strong>20 m</strong> do chão. Despreze os atritos (\(g = 10\ \text{m/s}^2\)).</p>",
         [("No ponto mais baixo (h = 0):", r"<span class='m'>\(m \cdot 10 \cdot 20 = \dfrac{m v^2}{2} \Rightarrow v = \sqrt{400} = 20\ \text{m/s}\)</span>"),
          ("Num ponto a 15 m:", r"desceu 5 m: <span class='m'>\(v = \sqrt{2 \cdot 10 \cdot 5} = 10\ \text{m/s}\)</span>"),
          ("Observação:", r"a massa do carrinho não entrou na conta.")],
         rotulo="Exemplo resolvido: conservação da energia mecânica"),

 pergunta("Até onde o skate sobe?", r"Um skatista chega à base de uma rampa a 6,0 m/s. Desprezando atritos (\(g = 10\ \text{m/s}^2\)), até que altura ele sobe?",
          [r"\(0{,}6\ \text{m}\)", r"\(1{,}8\ \text{m}\)", r"\(3{,}6\ \text{m}\)", r"\(6{,}0\ \text{m}\)"], 1,
          r"Toda a cinética vira potencial: \(\tfrac{v^2}{2} = g h \Rightarrow h = \tfrac{6{,}0^2}{2 \cdot 10} = 1{,}8\ \text{m}\). Com atrito, subiria menos."),

 livre("Voltando à aposta", "Mesma velocidade",
       r'''<div class="cols"><div>
    <p><strong>Resposta: C.</strong> A bola pesada tem mais energia potencial, mas também precisa de mais energia para ter a mesma velocidade. Na conta, a massa se cancela: \(v = \sqrt{2 g h}\).</p>
    <p class="frag">Com resistência do ar, a bola leve e grande poderia chegar um pouco mais devagar, como vimos na queda livre: aí a energia mecânica <mark>não</mark> se conserva.</p>
   </div><div style="max-width:220px">''' + RAMPA + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Energia mecânica", r"\(E_{mec} = E_c + E_p\). Sem atrito: constante."),
          ("Com atrito", "A mecânica diminui; aparece energia térmica. A total se conserva."),
          ("Na queda", r"\(v = \sqrt{2 g h}\): não depende da massa.")]),
]

# Figuras (aulas/fontes/figuras_1serie.py)
from figuras_1serie import FIG
SLIDES = figuras(SLIDES, {"Energia mecânica": (FIG["emec"], "p")})
