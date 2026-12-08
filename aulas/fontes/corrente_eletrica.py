from montar_aula import *
from figuras_3serie import FIG as FIGS

SLUG = "corrente-eletrica"
SERIE = "3-serie"
TITULO = "Corrente elétrica"
DURACAO_MIN = 50
COBERTURA = """1 período (cerca de 50 min). Corrente como movimento ordenado de cargas (i = ΔQ/Δt; ampere), condições (ddp e circuito
fechado), sentido real e convencional, velocidade de deriva lenta × efeito imediato (o campo se estabelece rápido), área do
gráfico i × t, corrente contínua e alternada, efeitos da corrente (térmico, luminoso, magnético, químico, fisiológico).
EM13CNT103FIS/ES, EM13CNT107 (3ª série · 2º tri, Eletrodinâmica). Pré-requisito: Potencial elétrico."""
SCRIPTS = ["corrente.js"]

SIM = r'''<div class="sim-ep" data-corrente>
   <canvas class="card cena" style="height:clamp(250px,52vh,400px)" data-cr2-cena aria-label="Circuito com bateria, chave e lâmpada, com elétrons no fio"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-cr2-chave>Fechar a chave</button></div>
    <div class="ctrl"><label>Tensão da bateria <output data-cr2-o-u></output></label><input type="range" min="3" max="12" step="3" value="6" data-cr2-u></div>
    <div class="btns"><button class="btn primary" data-cr2-sentido="real">Sentido real</button><button class="btn" data-cr2-sentido="conv">Sentido convencional</button></div>
    <p class="pista-leitura" data-cr2-leitura></p>
    <p class="hint">Valores ilustrativos. Num fio real, os elétrons andam ainda mais devagar: décimos de milímetro por segundo.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 3ª série · Eletrodinâmica", "Corrente<br>elétrica", "A lâmpada acende na hora. E os elétrons?",
      "EM13CNT103FIS/ES · EM13CNT107"),

 previsao("A lâmpada acende na hora. Os elétrons do fio andam…",
          ["quase à velocidade da luz.", "a uns 300 km/h.", "bem devagar: menos de 1 mm/s.", "não andam."], 2,
          texto='<span style="display:block;max-width:220px">' + FIGS['interruptor'] + '</span>'),

 conceito("O que é corrente elétrica",
          "Corrente elétrica é o movimento <mark>ordenado</mark> de cargas elétricas. Nos metais, são os elétrons livres.",
          ["Para haver corrente: uma <strong>ddp</strong> (pilha, tomada) e um <strong>caminho fechado</strong> de condutores.",
           "Intensidade: carga que atravessa uma seção do fio por segundo.",
           "Unidade: ampere (A) = coulomb por segundo (C/s)."],
          formula=("Intensidade da corrente", r"\(i = \dfrac{\Delta Q}{\Delta t}\)", [(r"\(i\)", "ampere (A)"), (r"\(\Delta Q\)", r"carga (C) \(= n\cdot e\)")]),
          rotulo="Conceito: corrente elétrica"),

 conceito("Sentido real e convencional",
          "Nos fios, os elétrons vão do polo <strong>negativo</strong> para o <strong>positivo</strong>: é o sentido real.",
          ["Por tradição, os circuitos são desenhados com o <mark>sentido convencional</mark>: do + para o −, como se cargas positivas andassem.",
           "Os dois descrevem a mesma corrente; o convencional é o usado nos exercícios e nos aparelhos.",
           "Em soluções (como na bateria) e em gases, íons positivos e negativos se movem."],
          rotulo="Conceito: sentido da corrente"),

 livre("Simulação", "Circuito simples", SIM, rotulo="Simulação: corrente elétrica"),

 exemplo("Carregando o celular",
         r"<p>Um carregador fornece 2,0 A durante 1 hora. Quanta carga passou? Quantos elétrons são isso?</p>",
         [("Tempo em segundos:", r"\(\Delta t = 3\,600\) s"),
          ("Carga:", r"\(\Delta Q = i\,\Delta t = 2{,}0\cdot3\,600 = 7\,200\) C"),
          ("Elétrons:", r"\(n = \Delta Q/e = 7\,200/1{,}6\times10^{-19} = 4{,}5\times10^{22}\)"),
          ("Gráfico i × t:", r"a carga é a <strong>área</strong> sob a linha: \(2{,}0\times3\,600\).")],
         rotulo="Exemplo resolvido: carga e corrente"),

 conceito("Devagar e rápido ao mesmo tempo",
          "Num fio de cobre com 1 A, os elétrons avançam menos de um décimo de milímetro por segundo.",
          ["Mas o fio já está <strong>cheio</strong> de elétrons livres. Ao fechar o circuito, o campo elétrico se espalha pelo fio quase à velocidade da luz.",
           "Todos os elétrons começam a andar quase juntos: por isso a lâmpada acende na hora.",
           "Parece uma mangueira já cheia de água: abriu a torneira, a água sai na ponta imediatamente."],
          rotulo="Conceito: velocidade de deriva"),

 conceito("Efeitos da corrente",
          "A corrente elétrica produz efeitos que usamos (ou evitamos) todo dia:",
          ["<strong>Térmico</strong> (efeito Joule): chuveiro, ferro de passar. <strong>Luminoso</strong>: lâmpadas, LEDs.",
           "<strong>Magnético</strong>: motores, eletroímãs. <strong>Químico</strong>: carregar baterias, eletrólise.",
           "<strong>Fisiológico</strong>: o choque. Correntes de poucos centésimos de ampere passando pelo corpo já podem ser graves.",
           "<strong>Contínua</strong> (pilhas, sentido fixo) × <strong>alternada</strong> (tomada, sentido muda 60 vezes por segundo no Brasil)."],
          rotulo="Conceito: efeitos da corrente"),

 mitos([("A corrente é \"gasta\" na lâmpada.",
         "A corrente que entra é a mesma que sai. O que a lâmpada transforma é <strong>energia</strong>."),
        ("Os elétrons viajam pelo fio quase à velocidade da luz.",
         "Quem se espalha rápido é o campo elétrico; os elétrons andam devagar.")]),

 pergunta("Área do gráfico", "Uma corrente constante de 0,50 A passa durante 10 s. Qual carga atravessou o fio?",
          ["0,05 C", "5,0 C", "20 C", "50 C"], 1,
          "ΔQ = i·Δt = 0,50 × 10 = 5,0 C (a área do retângulo no gráfico i × t)."),

 livre("Voltando à aposta", "Elétrons lentos, efeito rápido",
       r'''<div class="cols"><div>
    <p><strong>Resposta: C.</strong> Cada elétron anda devagar, mas todos começam a andar quase ao mesmo tempo, porque o campo elétrico se estabelece no fio inteiro rapidamente.</p>
    <p class="frag">Na tomada (corrente alternada), os elétrons nem viajam: só vão e voltam, 60 vezes por segundo.</p>
   </div><div style="max-width:240px">''' + FIGS['interruptor'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Corrente", "i = ΔQ/Δt (A = C/s); precisa de ddp e circuito fechado."),
          ("Sentidos", "Real: elétrons do − ao +. Convencional: do + ao −."),
          ("Deriva", "Elétrons lentos; o campo se espalha rápido."),
          ("Efeitos", "Térmico, luminoso, magnético, químico e fisiológico.")]),
]
