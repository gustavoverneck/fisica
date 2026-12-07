from montar_aula import *

SLUG = "movimento-circular"
SERIE = "2-serie"
TITULO = "Movimento circular e força centrípeta"
PERIODOS = 2
DURACAO_MIN = 95
PARTES = ["Movimento circular uniforme", "Força centrípeta"]
COBERTURA = """Sequência de 2 períodos com pausa (a mesma ideia se aprofunda: do movimento em círculo à força que o mantém).
Bloco 1: MCU: período, frequência (Hz, rpm), velocidade linear e angular (v = 2πR/T, ω = 2π/T, v = ωR),
aceleração centrípeta (revisão da 1ª série). Bloco 2: força centrípeta como resultante (F = m·v²/R), quem faz
esse papel (atrito, tração, normal, gravidade), a "força centrífuga" como interpretação equivocada, saída pela tangente.
EM13CNT204 e EM13CNT201FIS/ES (2ª série · 1º tri, Gravitação). Abre a unidade: prepara Kepler e a gravitação universal."""
SCRIPTS = ["fio.js"]

from figuras_2serie import FIG as FIGS

SIM = r'''<div class="sim-ep" data-fio>
   <canvas class="card cena" style="height:clamp(240px,52vh,400px)" data-fi-cena aria-label="Pedra presa num fio girando, vista de cima, com setas de velocidade e força"></canvas>
   <div>
    <div class="ctrl"><label>Raio <output data-fi-o-r>1 m</output></label><input type="range" min="0.5" max="1.5" step="0.25" value="1" data-fi-r></div>
    <div class="ctrl"><label>Frequência <output data-fi-o-f>1 Hz</output></label><input type="range" min="0.5" max="3" step="0.5" value="1" data-fi-f></div>
    <div class="ctrl"><label>Massa <output data-fi-o-m>0,5 kg</output></label><input type="range" min="0.1" max="1" step="0.1" value="0.5" data-fi-m></div>
    <div class="btns"><button class="btn primary" data-fi-cortar>✂ Cortar o fio</button><button class="btn" data-fi-reset>↺</button><button class="btn" data-fi-rastro>Rastro</button></div>
    <p class="pista-leitura" data-fi-leitura></p>
    <p class="hint">Câmera lenta: 4 vezes mais devagar.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 2ª série · Gravitação", "Movimento circular<br>e força centrípeta", "O que mantém algo girando em círculo?",
      "EM13CNT204 · EM13CNT201FIS/ES"),

 # ---------- Bloco 1 ----------
 previsao("Duas cabines da roda-gigante dão a volta no mesmo tempo. Qual anda mais rápido?",
          ["A da borda.", "A de perto do centro.", "As duas iguais.", "Depende do peso das pessoas."], 0, kicker="Faça sua aposta", texto='<span style="display:block;max-width:160px">' + FIGS["roda_gigante"] + '</span>'),

 conceito("Período e frequência",
          "Num <mark>movimento circular uniforme</mark> (MCU), o corpo dá voltas iguais em tempos iguais.",
          ["<strong>Período</strong> \\(T\\): tempo de uma volta, em segundos.",
           "<strong>Frequência</strong> \\(f\\): voltas por segundo, em hertz (Hz). Também se usa rpm: rotações por minuto.",
           "Um é o inverso do outro: 2 voltas por segundo → cada volta leva 0,5 s."],
          formula=("Período e frequência", r"\(f = \dfrac{1}{T}\)", [(r"\(T\)", "período, em s"), (r"\(f\)", "frequência, em Hz"), ("rpm", "÷ 60 para obter Hz")])),

 livre("Simulação", "Girando uma pedra no fio", SIM, rotulo="Simulação: pedra girando no fio"),

 conceito("Velocidade linear e angular",
          "Numa volta, o corpo percorre a circunferência \\(2\\pi R\\) e gira um ângulo de \\(2\\pi\\) radianos (360°).",
          ["<strong>Velocidade linear</strong> \\(v\\): distância por tempo, tangente à trajetória.",
           "<strong>Velocidade angular</strong> \\(\\omega\\): ângulo por tempo, em rad/s. É a mesma para todos os pontos de um corpo que gira junto.",
           "Mais longe do centro, maior \\(v\\) para o mesmo \\(\\omega\\)."],
          formula=("Velocidades no MCU", r"\(v = \dfrac{2\pi R}{T} = \omega R\)", [(r"\(R\)", "raio, em m"), (r"\(\omega\)", r"\(= 2\pi/T\), em rad/s")])),

 mitos([("No MCU a velocidade é constante, então não há aceleração.",
         "O <strong>módulo</strong> é constante, mas a <strong>direção</strong> muda: há aceleração centrípeta, \\(a_{cp} = v^2/R\\)."),
        ("Pontos de uma roda que giram juntos têm a mesma velocidade.",
         "Têm o mesmo \\(\\omega\\) e o mesmo período. A velocidade linear \\(v = \\omega R\\) é maior na borda.")]),

 exemplo("A roda da bicicleta",
         r"<p>A roda de uma bicicleta tem raio de <strong>0,35 m</strong> e dá <strong>2 voltas por segundo</strong>.</p>",
         [("Frequência e período:", r"\(f = 2\ \text{Hz}\); \(T = 1/2 = 0{,}5\ \text{s}\)"),
          ("Velocidade angular:", r"<span class='m'>\(\omega = 2\pi f = 4\pi \approx 12{,}6\ \text{rad/s}\)</span>"),
          ("Velocidade da borda:", r"<span class='m'>\(v = \omega R \approx 12{,}6 \cdot 0{,}35 \approx 4{,}4\ \text{m/s}\)</span>"),
          ("Leitura:", r"cerca de 16 km/h: a bicicleta anda com essa velocidade.")],
         rotulo="Exemplo resolvido: MCU da roda"),

 pergunta("O ventilador", "As pás de um ventilador giram a 1 200 rpm. Qual é o período de uma volta?",
          [r"\(1\,200\ \text{s}\)", r"\(20\ \text{s}\)", r"\(0{,}05\ \text{s}\)", r"\(0{,}5\ \text{s}\)"], 2,
          r"\(1\,200\ \text{rpm} = 1\,200/60 = 20\ \text{Hz}\). Então \(T = 1/20 = 0{,}05\ \text{s}\): vinte voltas a cada segundo."),

 livre("Voltando à aposta", "A cabine da borda é mais rápida",
       r'''<div class="cols"><div>
    <p><strong>Resposta: A.</strong> As duas têm o mesmo período e o mesmo \(\omega\). Mas a da borda percorre uma circunferência maior no mesmo tempo: \(v = \omega R\) é maior.</p>
    <p class="frag">O mesmo vale para a Terra: quem está no equador gira a cerca de 1 670 km/h; perto dos polos, bem menos.</p>
   </div><div style="max-width:240px">''' + FIGS["roda_gigante"] + '</div></div>', rotulo="Voltando à aposta do bloco 1"),

 sintese([("MCU", r"\(f = 1/T\); \(v = 2\pi R/T\); \(\omega = 2\pi/T\); \(v = \omega R\)."),
          ("Aceleração", r"Sempre para o centro: \(a_{cp} = v^2/R\).")], titulo="Fechando o bloco 1"),

 # ---------- Bloco 2 ----------
 pausa("Força centrípeta", "Objetivo: identificar qual força mantém o corpo em círculo e calcular a força centrípeta.",
       r"\(v = 2\pi R/T\), \(a_{cp} = v^2/R\) e a 2ª lei: \(F_R = m a\)."),

 previsao("Você gira uma pedra presa num barbante e ele arrebenta. Para onde a pedra vai?",
          ["Para fora, na direção do barbante.", "Em linha reta, pela tangente.", "Para o centro.", "Continua girando um pouco."], 1),

 conceito("Força centrípeta",
          "Para fazer a curva, o corpo precisa de uma força <mark>resultante apontando para o centro</mark>. É a força centrípeta.",
          ["Não é uma força nova: é o nome do papel que alguma força (ou soma de forças) faz.",
           "Pela 2ª lei: \\(F_R = m \\cdot a_{cp}\\).",
           "Sem ela, o corpo segue em linha reta, pela tangente (1ª lei)."],
          formula=("Força centrípeta", r"\(F_{cp} = \dfrac{m \cdot v^2}{R}\)", [(r"\(m\)", "massa, em kg"), (r"\(v\)", "velocidade, em m/s"), (r"\(R\)", "raio da curva, em m")],
                   "Dobrar a velocidade quadruplica a força necessária.")),

 conceito("Quem faz o papel de centrípeta?",
          "Em cada situação, procure a força que aponta para o centro:",
          ["<strong>Carro na curva:</strong> o atrito dos pneus com o chão.",
           "<strong>Pedra no fio:</strong> a tração do fio.",
           "<strong>Lua em volta da Terra:</strong> a atração gravitacional.",
           "<strong>Roupa na máquina de lavar:</strong> a força normal do tambor; a água escapa pelos furos, sem força que a segure."],
          rotulo="Conceito: quem faz o papel de centrípeta"),

 mitos([("Existe uma força centrífuga que empurra o corpo para fora.",
         "No referencial do chão, não há força para fora. O corpo <strong>tende a seguir reto</strong> (inércia); quem curva é a força para o centro."),
        ("A força centrípeta deve ser desenhada como mais uma força no corpo.",
         "Ela é a <strong>resultante</strong> das forças reais (atrito, tração, normal, peso). Não some de novo.")]),

 exemplo("O carro na curva",
         r"<p>Um carro de <strong>1 000 kg</strong> faz uma curva plana de raio <strong>50 m</strong> a <strong>10 m/s</strong> (36 km/h).</p>",
         [("Força centrípeta:", r"<span class='m'>\(F_{cp} = \dfrac{1\,000 \cdot 10^2}{50} = 2\,000\ \text{N}\)</span>"),
          ("Quem faz:", r"o atrito entre pneus e asfalto: precisa chegar a 2 000 N."),
          ("A 20 m/s:", r"\(F_{cp} = 8\,000\ \text{N}\): quatro vezes mais. Se o atrito não alcança, o carro sai pela tangente.")],
         rotulo="Exemplo resolvido: força centrípeta"),

 pergunta("Mais rápido na curva", "Na mesma curva, o carro passa a andar com o triplo da velocidade. A força centrípeta necessária fica:",
          ["o triplo.", "seis vezes maior.", "nove vezes maior.", "igual."], 2,
          r"\(F_{cp}\) depende de \(v^2\): \(3^2 = 9\). Por isso as placas limitam a velocidade nas curvas."),

 livre("Voltando à aposta", "A pedra sai pela tangente",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Sem o fio, não há mais força para o centro. Pela 1ª lei, a pedra segue em linha reta com a velocidade que tinha, tangente ao círculo.</p>
    <p class="frag">Faíscas de um esmeril e água saindo de uma roda molhada mostram o mesmo: saem <mark>pela tangente</mark>.</p>
   </div></div>''', rotulo="Voltando à aposta do bloco 2"),

 sintese([("MCU", r"\(f = 1/T\), \(v = \omega R\), \(a_{cp} = v^2/R\)."),
          ("Centrípeta", r"Resultante para o centro: \(F_{cp} = m v^2/R\)."),
          ("Sem ela", "O corpo segue pela tangente. Não existe força centrífuga no referencial do chão.")]),
]

from figuras_2serie import FIG
SLIDES = figuras(SLIDES, {"Conceito: quem faz o papel de centrípeta": FIG['quem_faz_fcp']})
