from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "fenomenos-ondulatorios"
SERIE = "2-serie"
TITULO = "Fenômenos ondulatórios"
DURACAO_MIN = 52
COBERTURA = """1 período (cerca de 52 min). Reflexão (ângulo de incidência = ângulo de reflexão; eco), refração (muda v e λ, f constante;
ondas do mar na água rasa), difração (contornar obstáculos; forte quando a abertura é da ordem de λ: ouvimos, mas não vemos atrás
do muro), interferência construtiva e destrutiva (cancelamento de ruído), polarização (só ondas transversais).
EM13CNT303FISb/ES, EM13CNT103 (2ª série · 3º tri, Ondas). Pré-requisito: Elementos e classificação das ondas."""
SCRIPTS = ["cuba.js"]

SIM = r'''<div class="sim-ep" data-cuba>
   <canvas class="card cena" style="height:clamp(240px,52vh,410px)" data-cu-cena aria-label="Cuba de ondas vista de cima: cristas claras, vales escuros"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-cu-modo="fenda">Fenda (difração)</button><button class="btn" data-cu-modo="fontes">Duas fontes (interferência)</button><button class="btn" data-cu-play>❚❚ Pausar</button></div>
    <div class="ctrl"><label><span data-cu-p-rot>Largura da abertura</span> <output data-cu-o-p></output></label><input type="range" min="0.5" max="6" step="0.5" value="1" data-cu-p></div>
    <div class="ctrl"><label>Comprimento de onda: <output data-cu-o-l></output></label><input type="range" min="10" max="26" step="4" value="18" data-cu-l></div>
    <p class="pista-leitura" data-cu-leitura></p>
    <p class="hint">Claro: crista. Escuro: vale. Cinza parado: água calma.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 2ª série · Ondas", "Fenômenos<br>ondulatórios", "Ondas batem, mudam de meio, contornam e se somam.",
      "EM13CNT303FISb/ES · EM13CNT103"),

 previsao("Duas caixas de som tocam a mesma nota, juntas. Andando pela sala, em alguns pontos o som…",
          ["fica sempre mais forte.", "pode ficar bem mais fraco.", "muda de nota.", "não muda."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['alto_falantes'] + '</span>'),

 conceito("Reflexão",
          "A onda bate num obstáculo e <mark>volta</mark> para o mesmo meio.",
          ["O ângulo de incidência é igual ao ângulo de reflexão (medidos a partir da normal).",
           "Frequência, velocidade e comprimento de onda não mudam.",
           "Exemplos: eco, sonar de navios e morcegos, luz no espelho."],
          direita=FIGS['reflexao_onda'], rotulo="Conceito: reflexão"),

 conceito("Refração",
          "A onda passa para outro meio e muda de <mark>velocidade</mark>. Por isso o comprimento de onda muda, e a direção pode mudar.",
          ["A frequência não muda: quem decide é a fonte.",
           "Ondas do mar ficam mais lentas na água rasa: as cristas se aproximam e se alinham com a praia.",
           "A luz também refrata: é o lápis \"quebrado\" no copo d'água."],
          direita=FIGS['refracao_praia'], rotulo="Conceito: refração"),

 conceito("Difração",
          "A onda <mark>contorna</mark> obstáculos e se espalha depois de passar por aberturas.",
          ["O efeito é forte quando a abertura ou o obstáculo tem tamanho parecido com o comprimento de onda.",
           "O som tem λ de centímetros a metros: contorna portas e muros. Por isso ouvimos quem está no corredor.",
           "A luz tem λ de menos de um milésimo de milímetro: quase não contorna o muro. Não vemos quem está lá."],
          rotulo="Conceito: difração"),

 livre("Simulação", "Cuba de ondas", SIM, rotulo="Simulação: cuba de ondas"),

 conceito("Interferência",
          "Quando duas ondas se encontram, elas se <mark>somam</mark> naquele ponto (superposição).",
          ["<strong>Construtiva</strong>: crista com crista; a onda fica maior.",
           "<strong>Destrutiva</strong>: crista com vale; elas se anulam.",
           "Depois do encontro, cada onda segue como se nada tivesse acontecido.",
           "Fones com cancelamento de ruído produzem um som \"invertido\" que anula o barulho de fora."],
          direita=FIGS['interferencia'], rotulo="Conceito: interferência"),

 conceito("Polarização",
          "Um <mark>filtro polarizador</mark> deixa passar só a vibração numa direção.",
          ["Só acontece com ondas <strong>transversais</strong>: a luz polariza, o som não.",
           "Óculos de sol polarizados cortam boa parte do brilho refletido na água e no asfalto.",
           "Telas de celular e de calculadora usam filtros polarizadores."],
          rotulo="Conceito: polarização"),

 mitos([("Quando duas ondas se encontram, elas se destroem.",
         "Elas se somam só no encontro. Depois, cada uma continua igual."),
        ("Ouvimos atrás do muro porque o som atravessa a parede.",
         "Em grande parte, o som <strong>contorna</strong> o muro (difração), porque seu λ é grande.")]),

 pergunta("Ouvir sem ver", "Por que você ouve uma pessoa que está do outro lado da quina de um corredor, mas não a vê?",
          ["O som é mais rápido que a luz.", "O som tem comprimento de onda muito maior e sofre mais difração.", "A luz não reflete nas paredes.", "O som é uma onda eletromagnética."], 1,
          "A difração é forte quando λ é parecido com o tamanho do obstáculo ou da abertura. O λ do som é de centímetros a metros; o da luz é minúsculo."),

 livre("Voltando à aposta", "Pontos de quase silêncio",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Em alguns pontos, as ondas das duas caixas chegam com crista encontrando vale e se anulam (interferência destrutiva). Em outros, se somam.</p>
    <p class="frag">Numa sala comum, as reflexões nas paredes misturam tudo e o efeito fica fraco. Ao ar livre, com um som de uma nota só, dá para notar.</p>
   </div><div style="max-width:240px">''' + FIGS['alto_falantes'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Reflexão", "Volta ao mesmo meio; ângulos iguais."),
          ("Refração", "Muda de meio: muda v e λ, f fica igual."),
          ("Difração", "Contorna; forte quando abertura ≈ λ."),
          ("Interferência", "Ondas se somam: construtiva ou destrutiva."),
          ("Polarização", "Só em ondas transversais.")]),
]
