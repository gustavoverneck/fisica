from montar_aula import *
from figuras_3serie import FIG as FIGS

SLUG = "carga-condutores-isolantes"
SERIE = "3-serie"
TITULO = "Carga elétrica, condutores e isolantes"
DURACAO_MIN = 50
COBERTURA = """1 período (cerca de 50 min). Carga no átomo (prótons e elétrons), corpo neutro e eletrizado (excesso ou falta de elétrons),
atração e repulsão, quantização Q = n·e (e = 1,6 × 10⁻¹⁹ C) e conservação da carga, condutores (elétrons livres) e isolantes,
choque na maçaneta. EM13CNT106, EM13CNT205FISd/ES, EM13CNT307 (3ª série · 1º tri, Eletrostática)."""
SCRIPTS = ["carga.js"]

SIM = r'''<div class="sim-ep" data-carga>
   <canvas class="card cena" style="height:clamp(240px,50vh,390px)" data-ca-cena aria-label="Placa de metal e placa de plástico com núcleos e elétrons, perto de um bastão carregado"></canvas>
   <div>
    <p style="margin:0 0 .2em"><strong>Bastão:</strong></p>
    <div class="btns"><button class="btn primary" data-ca-bastao="0">Neutro</button><button class="btn" data-ca-bastao="-1">Negativo</button><button class="btn" data-ca-bastao="1">Positivo</button></div>
    <p class="pista-leitura" data-ca-leitura></p>
    <p class="hint">Modelo qualitativo: os núcleos (+) ficam parados; quem se move são os elétrons.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 3ª série · Eletrostática", "Carga elétrica,<br>condutores e isolantes", "Por que a maçaneta dá choque?",
      "EM13CNT106 · EM13CNT205FISd/ES · EM13CNT307"),

 previsao("Às vezes levamos um choquinho ao tocar a maçaneta. Por quê?",
          ["A maçaneta guarda eletricidade.", "Nosso corpo acumulou carga, que escoa pelo metal.", "A maçaneta está ligada à tomada.", "O metal cria cargas."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['macaneta'] + '</span>'),

 conceito("A carga está nos átomos",
          "Toda matéria tem <mark>prótons</mark> (carga positiva, no núcleo) e <mark>elétrons</mark> (carga negativa, em volta).",
          ["Corpo <strong>neutro</strong>: mesmo número de prótons e de elétrons.",
           "Corpo <strong>eletrizado</strong>: ganhou elétrons (fica negativo) ou perdeu elétrons (fica positivo). Os prótons não saem do núcleo.",
           "Cargas de mesmo sinal se <strong>repelem</strong>; de sinais opostos se <strong>atraem</strong>."],
          direita=FIGS['atomo'], rotulo="Conceito: carga no átomo"),

 conceito("Carga em pacotes",
          "A carga de qualquer corpo é sempre um número inteiro de <mark>cargas elementares</mark>.",
          ["Carga elementar: \\(e = 1{,}6\\times10^{-19}\\) C (coulomb).",
           "Num sistema isolado, a carga total se <strong>conserva</strong>: eletrizar é transferir elétrons, não criar carga.",
           "1 C é muita carga: são cerca de \\(6\\times10^{18}\\) elétrons."],
          formula=("Quantização da carga", r"\(Q = n \cdot e\)", [(r"\(n\)", "número de elétrons a mais ou a menos"), (r"\(e\)", r"\(1{,}6\times10^{-19}\) C")]),
          rotulo="Conceito: quantização"),

 exemplo("Quantos elétrons?",
         r"<p>Depois de andar no tapete, uma pessoa fica com carga \(Q = -3{,}2\ \mu\text{C}\). Quantos elétrons a mais ela tem?</p>",
         [("Converta:", r"\(3{,}2\ \mu\text{C} = 3{,}2\times10^{-6}\) C"),
          (r"Use \(n = Q/e\):", r"\(n = 3{,}2\times10^{-6}/1{,}6\times10^{-19}\)"),
          ("Resultado:", r"\(n = 2\times10^{13}\) elétrons"),
          ("Leitura:", r"20 trilhões de elétrons a mais, e ainda assim uma carga pequena.")],
         rotulo="Exemplo resolvido: número de elétrons"),

 conceito("Condutores e isolantes",
          "A diferença está em quão presos os elétrons ficam.",
          ["<strong>Condutores</strong>: têm elétrons livres, que andam pelo material. Metais, grafite, corpo humano, água com sais (como a da torneira).",
           "<strong>Isolantes</strong>: elétrons presos aos átomos. Plástico, borracha, vidro, madeira seca, ar seco.",
           "Num condutor, a carga se espalha; num isolante, fica onde foi colocada.",
           "Por isso fios são de cobre e capas de fio são de plástico."],
          rotulo="Conceito: condutores e isolantes"),

 livre("Simulação", "Metal × plástico", SIM, rotulo="Simulação: condutores e isolantes"),

 conceito("O choque na maçaneta",
          "Andando de meia ou de chinelo num tapete, o atrito transfere elétrons entre o calçado e o tapete: o corpo fica <mark>eletrizado</mark>.",
          ["Como somos condutores, a carga se espalha pelo corpo.",
           "Ao chegar perto do metal, que também é condutor, a carga salta de uma vez: a faísca e o choquinho.",
           "Em dias secos acontece mais: o ar úmido ajuda a carga a escapar aos poucos."],
          rotulo="Conceito: choque na maçaneta"),

 mitos([("Nos metais, quem se move são as cargas positivas.",
         "Os núcleos (+) ficam no lugar. Quem anda são os <strong>elétrons</strong>."),
        ("Eletrizar um corpo cria carga.",
         "A carga é transferida de um corpo para outro; a carga total se conserva.")]),

 pergunta("Perdeu elétrons", "Um corpo neutro perde \\(5\\times10^{12}\\) elétrons. Sua carga fica:",
          ["\\(-0{,}8\\ \\mu\\text{C}\\)", "\\(+0{,}8\\ \\mu\\text{C}\\)", "zero", "\\(+5\\times10^{12}\\) C"], 1,
          "Perdeu elétrons: fica positivo. Q = 5 × 10¹² × 1,6 × 10⁻¹⁹ = 8 × 10⁻⁷ C = 0,8 µC."),

 livre("Voltando à aposta", "A carga estava em você",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> O atrito com o tapete deixou seu corpo com elétrons a mais (ou a menos). Ao tocar o metal, essa carga escoa de repente.</p>
    <p class="frag">A maçaneta não "guarda" eletricidade: ela só oferece o caminho, por ser condutora.</p>
   </div><div style="max-width:240px">''' + FIGS['macaneta'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Carga", "Prótons (+) e elétrons (−); eletrizar = ganhar ou perder elétrons."),
          ("Pacotes", "Q = n·e, com e = 1,6 × 10⁻¹⁹ C; a carga se conserva."),
          ("Condutor", "Elétrons livres: metais, corpo, água com sais."),
          ("Isolante", "Elétrons presos: plástico, borracha, vidro.")]),
]
