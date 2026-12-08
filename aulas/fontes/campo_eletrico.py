from montar_aula import *
from figuras_3serie import FIG as FIGS

SLUG = "campo-eletrico"
SERIE = "3-serie"
TITULO = "Campo elétrico"
DURACAO_MIN = 50
COBERTURA = """1 período (cerca de 50 min). Campo como "mapa" da força por unidade de carga (E = F/q, N/C), campo de carga puntiforme
(E = k|Q|/d²; afasta-se de +, aponta para −), linhas de campo (não são trajetórias; densidade = intensidade), campo uniforme entre
placas, blindagem eletrostática (gaiola de Faraday: carro na tempestade). EM13CNT106, EM13CNT205FISd/ES, EM13CNT307 (3ª série · 1º tri).
Pré-requisito: Lei de Coulomb."""
SCRIPTS = ["campo.js"]

SIM = r'''<div class="sim-ep" data-campo>
   <canvas class="card cena" style="height:clamp(250px,54vh,420px);touch-action:none" data-cp-cena aria-label="Linhas de campo elétrico de cargas e uma carga de prova com o vetor campo"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-cp-conf="pos">Carga +</button><button class="btn" data-cp-conf="neg">Carga −</button><button class="btn" data-cp-conf="dipolo">+ e −</button><button class="btn" data-cp-conf="duas">+ e +</button><button class="btn" data-cp-conf="placas">Placas</button></div>
    <p class="pista-leitura" data-cp-leitura></p>
    <p class="hint">Cargas de 2 µC; o quadro tem 1 m de largura. As linhas mostram a direção do campo, não o caminho de uma partícula.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 3ª série · Eletrostática", "Campo<br>elétrico", "O mapa da força elétrica em volta das cargas.",
      "EM13CNT106 · EM13CNT205FISd/ES · EM13CNT307"),

 previsao("Numa tempestade com raios, qual destes lugares é mais seguro?",
          ["Embaixo de uma árvore alta.", "Dentro de um carro fechado.", "Em pé, em campo aberto.", "Com guarda-chuva de metal."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['carro_raio'] + '</span>'),

 conceito("O que é campo elétrico",
          "Uma carga modifica o espaço em volta dela. Qualquer outra carga colocada ali sente uma força: dizemos que existe um <mark>campo elétrico</mark>.",
          ["O campo é a força por unidade de carga, medido com uma pequena carga de prova positiva.",
           "Carga positiva no campo: força no <strong>mesmo sentido</strong> do campo. Negativa: sentido <strong>oposto</strong>.",
           "Unidade: newton por coulomb (N/C)."],
          formula=("Definição", r"\(\vec{E} = \dfrac{\vec{F}}{q}\)", [(r"\(q\)", "carga de prova (C)"), (r"\(E\)", "N/C")]),
          rotulo="Conceito: campo elétrico"),

 conceito("Campo de uma carga puntiforme",
          "Combinando com a lei de Coulomb:",
          ["\\(E = k\\,|Q|/d^2\\): fica 4 vezes mais fraco quando a distância dobra.",
           "Carga positiva: o campo aponta para <strong>fora</strong> (afastando-se dela).",
           "Carga negativa: o campo aponta para <strong>dentro</strong> (para ela).",
           "Com várias cargas, os campos se somam como vetores."],
          formula=("Carga puntiforme", r"\(E = k\,\dfrac{|Q|}{d^2}\)", [(r"\(k\)", r"\(9{,}0\times10^9\) N·m²/C²")]),
          rotulo="Conceito: campo de carga puntiforme"),

 livre("Simulação", "Linhas de campo", SIM, rotulo="Simulação: linhas de campo"),

 exemplo("Campo e força",
         r"<p>Uma carga \(Q = 4\ \mu\text{C}\) está fixa. (a) Qual o campo a 20 cm dela? (b) Qual a força numa carga de \(-2\) nC colocada ali?</p>",
         [("(a)", r"\(E = 9\times10^9\cdot\dfrac{4\times10^{-6}}{0{,}20^2} = 9{,}0\times10^5\) N/C, para fora de Q"),
          ("(b)", r"\(F = |q|\,E = 2\times10^{-9}\cdot9{,}0\times10^5 = 1{,}8\times10^{-3}\) N"),
          ("Sentido:", r"a carga é negativa: força <strong>para Q</strong> (oposta ao campo)"),
          ("Leitura:", r"o campo existe com ou sem a carga de prova; ela só o \"revela\".")],
         rotulo="Exemplo resolvido: campo e força"),

 conceito("Linhas de campo e campo uniforme",
          "Linhas de campo são um desenho do campo:",
          ["Saem das cargas positivas e chegam às negativas.",
           "Em cada ponto, a linha é tangente ao campo; onde elas estão <strong>mais juntas</strong>, o campo é mais forte.",
           "Entre duas placas paralelas com cargas opostas, as linhas são paralelas: campo <strong>uniforme</strong> (mesmo valor e direção).",
           "Dentro de um condutor em equilíbrio, o campo é zero: é a <strong>blindagem eletrostática</strong> (gaiola de Faraday)."],
          rotulo="Conceito: linhas de campo"),

 mitos([("Linhas de campo são os caminhos que as cargas percorrem.",
         "Elas mostram a direção da força em cada ponto. Uma carga que se move pode sair da linha."),
        ("Sem carga de prova, não há campo.",
         "O campo existe em volta da carga; a carga de prova só serve para medi-lo.")]),

 pergunta("Sentido da força", "Num ponto, o campo elétrico aponta para a direita. Um elétron colocado ali sente força:",
          ["para a direita.", "para a esquerda.", "para cima.", "nenhuma."], 1,
          "O elétron é negativo: a força tem sentido oposto ao do campo."),

 livre("Voltando à aposta", "O carro é uma gaiola de Faraday",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> A lataria metálica é condutora: as cargas se distribuem por fora, e o campo elétrico dentro fica praticamente nulo. A descarga passa pela carroceria até o chão.</p>
    <p class="frag">O mesmo efeito explica por que o celular perde sinal dentro de elevadores metálicos.</p>
   </div><div style="max-width:240px">''' + FIGS['carro_raio'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Campo", "E = F/q: força por unidade de carga (N/C)."),
          ("Puntiforme", "E = k|Q|/d²; sai do + e entra no −."),
          ("Linhas", "Mais juntas, campo mais forte; não são trajetórias."),
          ("Blindagem", "Campo nulo dentro de condutores: gaiola de Faraday.")]),
]
