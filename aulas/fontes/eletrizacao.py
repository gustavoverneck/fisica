from montar_aula import *
from figuras_3serie import FIG as FIGS

SLUG = "processos-eletrizacao"
SERIE = "3-serie"
TITULO = "Processos de eletrização"
DURACAO_MIN = 52
COBERTURA = """1 período (cerca de 52 min). Eletrização por atrito (cargas iguais e opostas), por contato (divisão da carga entre condutores;
esferas iguais dividem igualmente) e por indução (polarização, ligação à terra, carga de sinal oposto), atração de corpos neutros
por polarização (pente e papel), eletroscópio. EM13CNT106, EM13CNT205FISd/ES, EM13CNT307 (3ª série · 1º tri, Eletrostática).
Pré-requisito: Carga elétrica, condutores e isolantes."""
SCRIPTS = ["eletrizacao.js"]

SIM = r'''<div class="sim-ep" data-eletriza>
   <canvas class="card cena" style="height:clamp(240px,50vh,390px)" data-el-cena aria-label="Corpos com prótons e elétrons em atrito, contato ou indução"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-el-modo="atrito">Atrito</button><button class="btn" data-el-modo="contato">Contato</button><button class="btn" data-el-modo="inducao">Indução</button></div>
    <div class="btns"><button class="btn primary" data-el-acao>Esfregar</button><button class="btn" data-el-reset>↺ Recomeçar</button></div>
    <p class="pista-leitura" data-el-leitura></p>
    <p class="hint">Cargas em unidades ilustrativas: cada "−" é um elétron.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 3ª série · Eletrostática", "Processos de<br>eletrização", "Atrito, contato e indução.",
      "EM13CNT106 · EM13CNT205FISd/ES · EM13CNT307"),

 previsao("Um pente esfregado no cabelo atrai pedacinhos de papel neutros. Por quê?",
          ["O papel já tinha carga.", "O pente separa as cargas do papel, e a atração vence.", "O papel é de metal.", "O pente tem um ímã."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['pente_papel'] + '</span>'),

 conceito("Eletrização por atrito",
          "Ao esfregar dois materiais diferentes, elétrons passam de um para o outro.",
          ["Um fica <strong>negativo</strong> (ganhou elétrons) e o outro <strong>positivo</strong> (perdeu), com cargas de mesmo valor.",
           "Quem ganha e quem perde depende dos materiais; listas chamadas <strong>séries triboelétricas</strong> mostram essa tendência.",
           "Exemplos: balão no cabelo, pente, roupa sintética saindo da secadora."],
          rotulo="Conceito: atrito"),

 conceito("Eletrização por contato",
          "Um condutor carregado encosta em outro: a carga se espalha pelos dois.",
          ["Depois da separação, os dois ficam com carga de <strong>mesmo sinal</strong>.",
           "Esferas metálicas iguais dividem a carga total igualmente.",
           "A carga total se conserva."],
          formula=("Esferas iguais em contato", r"\(Q_{final} = \dfrac{Q_A + Q_B}{2}\)", [(r"\(Q_A, Q_B\)", "cargas antes do contato")]),
          rotulo="Conceito: contato"),

 conceito("Eletrização por indução",
          "Sem encostar: um corpo carregado (o <mark>indutor</mark>) se aproxima de um condutor neutro.",
          ["As cargas do condutor se separam (polarização): elétrons vão para um lado.",
           "Ligando o condutor à <strong>terra</strong>, parte dos elétrons escoa (ou chega).",
           "Desliga-se a terra e afasta-se o indutor: o condutor fica com carga de <strong>sinal oposto</strong> ao do indutor."],
          rotulo="Conceito: indução"),

 livre("Simulação", "Contando elétrons", SIM, rotulo="Simulação: processos de eletrização"),

 exemplo("Três esferas",
         r"<p>Três esferas metálicas iguais: A com \(+8\ \mu\text{C}\), B com \(-2\ \mu\text{C}\) e C neutra. A toca B; depois B toca C. Qual a carga final de cada uma?</p>",
         [("A toca B:", r"\((+8-2)/2 = +3\ \mu\text{C}\) para cada uma"),
          ("B toca C:", r"\((+3+0)/2 = +1{,}5\ \mu\text{C}\) para cada uma"),
          ("Final:", r"A \(= +3\), B \(= +1{,}5\), C \(= +1{,}5\ \mu\text{C}\)"),
          ("Confira:", r"total \(= 6\ \mu\text{C}\), igual ao início \((8 - 2 + 0)\).")],
         rotulo="Exemplo resolvido: contato"),

 conceito("Atraindo corpos neutros",
          "Um corpo carregado atrai até objetos <mark>neutros</mark>, por polarização.",
          ["Perto do pente negativo, as cargas do papel se reorganizam: o lado positivo fica mais perto.",
           "A atração (mais perto) vence a repulsão (mais longe), porque a força elétrica diminui com a distância.",
           "O <strong>eletroscópio</strong> usa isso: suas folhas se abrem quando um corpo carregado se aproxima."],
          rotulo="Conceito: atração de neutros"),

 mitos([("Corpo neutro não tem carga nenhuma.",
         "Ele tem muitas cargas positivas e negativas, em quantidades iguais."),
        ("Só o atrito eletriza.",
         "Também eletrizamos por contato e por indução, esta sem encostar.")]),

 pergunta("Indução", "Uma esfera metálica neutra é eletrizada por indução com um bastão positivo. A esfera fica:",
          ["positiva.", "negativa.", "neutra.", "com carga dupla."], 1,
          "Na indução, o induzido fica com carga de sinal oposto ao do indutor: elétrons vêm da terra, atraídos pelo bastão positivo."),

 livre("Voltando à aposta", "O pente polariza o papel",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> O papel continua neutro, mas suas cargas se reorganizam: o lado de sinal oposto ao pente fica mais perto. Como a força elétrica é mais forte a curta distância, a atração vence.</p>
    <p class="frag">Teste: um balão esfregado no cabelo gruda na parede pelo mesmo motivo.</p>
   </div><div style="max-width:240px">''' + FIGS['pente_papel'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Atrito", "Materiais diferentes: cargas iguais e opostas."),
          ("Contato", "Mesmo sinal; esferas iguais dividem a carga."),
          ("Indução", "Sem tocar, com terra: sinal oposto ao do indutor."),
          ("Neutros", "São atraídos por polarização.")]),
]
