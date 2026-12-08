from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "fusao-fissao"
SERIE = "2-serie"
TITULO = "Fusão e fissão nuclear"
DURACAO_MIN = 55
COBERTURA = """1 período (cerca de 55 min). Núcleo (prótons, nêutrons, força nuclear), E = mc² (pequena parte da massa vira energia),
fusão (núcleos leves; Sol: cerca de 600 milhões de t de H por segundo, 4 milhões de t viram energia; 15 milhões de °C),
fissão do urânio-235 e reação em cadeia controlada por barras de controle, comparação, usinas de Angra
(640 MW e 1 350 MW; Angra 3 com obras paralisadas; cerca de 2% da eletricidade em 2025), vantagens e riscos.
EM13CNT209, EM13CNT301FISc/ES, EM13CNT304FIS/ES (2ª série · 1º tri, Astronomia e Cosmologia). Pré-requisito: Evolução estelar."""
SCRIPTS = ["nucleo.js"]

SIM_FUSAO = r'''<div class="sim-ep" data-fusao>
   <canvas class="card cena" style="height:clamp(260px,54vh,420px)" data-fu-cena aria-label="Núcleos de hidrogênio se movendo numa caixa; a temperatura alta permite a fusão"></canvas>
   <div>
    <div class="ctrl"><label>Temperatura: <output data-fu-o-temp></output></label><input type="range" min="0" max="2" step="1" value="0" data-fu-temp></div>
    <div class="btns"><button class="btn" data-fu-reset>↺ Recomeçar</button></div>
    <p class="pista-leitura" data-fu-leitura></p>
    <p class="hint">Simplificado: aqui 2 núcleos se juntam. No Sol, 4 núcleos de hidrogênio formam 1 de hélio, em várias etapas.</p>
   </div>
  </div>'''

SIM_FISSAO = r'''<div class="sim-ep" data-fissao>
   <canvas class="card cena" style="height:clamp(260px,54vh,420px)" data-fi-cena aria-label="Núcleos de urânio-235, nêutrons e barras de controle: reação em cadeia"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-fi-tiro>Lançar um nêutron</button><button class="btn" data-fi-reset>↺ Recomeçar</button></div>
    <div class="ctrl"><label>Barras de controle: <output data-fi-o-barras></output></label><input type="range" min="0" max="100" step="10" value="0" data-fi-barras></div>
    <p class="pista-leitura" data-fi-leitura></p>
    <p class="hint">Teste sem barras e depois com as barras inseridas. No reator, as barras deixam a reação estável: nem cresce, nem apaga.</p>
   </div>
  </div>'''

TABELA = r'''<table class="compare" style="font-size:.82em">
 <thead><tr><th></th><th>Fusão</th><th>Fissão</th></tr></thead>
 <tbody><tr><td>O que acontece</td><td>Núcleos <strong>leves se juntam</strong></td><td>Núcleo <strong>pesado se parte</strong></td></tr>
 <tr><td>Exemplo</td><td>Hidrogênio → hélio</td><td>Urânio-235 → dois núcleos menores</td></tr>
 <tr><td>Onde ocorre</td><td>Sol e outras estrelas</td><td>Usinas nucleares (Angra)</td></tr>
 <tr><td>Condição</td><td>Temperatura altíssima</td><td>Nêutron que atinge o núcleo</td></tr>
 <tr><td>Energia elétrica hoje</td><td>Ainda não: só experimentos</td><td>Sim, desde os anos 1950</td></tr>
 <tr><td>Em comum</td><td colspan="2">Um pouco de massa some e vira muita energia: \(E = mc^2\)</td></tr></tbody></table>'''

SLIDES = [
 capa("Física · 2ª série · Astronomia e Cosmologia", "Fusão e<br>fissão nuclear", "Juntar ou partir núcleos: a energia do Sol e de Angra.",
      "EM13CNT209 · EM13CNT301FISc/ES · EM13CNT304FIS/ES"),

 previsao("De onde vem a energia do Sol?",
          ["De gás queimando, como numa fogueira.", "De núcleos de hidrogênio se juntando.", "De urânio se partindo.", "De eletricidade."], 1,
          texto='<span style="display:block;max-width:230px">' + FIGS['sol_praia'] + '</span>'),

 conceito("A energia do núcleo",
          "O núcleo do átomo tem <mark>prótons</mark> (carga +) e <mark>nêutrons</mark>, presos pela força nuclear forte. Rearranjar núcleos libera muita energia.",
          ["Depois da reação, a massa total fica um pouco <strong>menor</strong>.",
           "Essa massa \"perdida\" virou energia, como Einstein previu.",
           "Por isso uma reação nuclear libera milhões de vezes mais energia que uma queima química com a mesma massa."],
          formula=("Equivalência massa-energia", r"\(E = m\,c^2\)", [(r"\(m\)", "massa que vira energia (kg)"), (r"\(c\)", r"velocidade da luz \(\approx 3{,}0\times10^8\) m/s")]),
          rotulo="Conceito: energia do núcleo"),

 conceito("Fusão: juntar núcleos leves",
          "Na <mark>fusão</mark>, núcleos leves se juntam e formam um núcleo mais pesado. É a fonte de energia do Sol: não é queima, é fusão.",
          ["Os núcleos têm carga positiva e se repelem: só se juntam se estiverem muito rápidos, a <strong>milhões de graus</strong>.",
           "No centro do Sol (cerca de 15 milhões de °C), 4 núcleos de hidrogênio formam 1 de hélio.",
           "A cada segundo, o Sol funde cerca de 600 milhões de toneladas de hidrogênio; cerca de 4 milhões de toneladas de massa viram energia."],
          direita=FIGS['fusao_fig'], kicker="Conceito · resposta da aposta: B", rotulo="Conceito: fusão"),

 livre("Simulação", "Fusão: a temperatura importa", SIM_FUSAO, rotulo="Simulação: fusão"),

 conceito("Fissão: partir núcleos pesados",
          "Na <mark>fissão</mark>, um nêutron atinge um núcleo pesado, como o urânio-235, que se parte em dois núcleos menores.",
          ["Cada fissão solta energia e <strong>2 ou 3 nêutrons</strong>.",
           "Esses nêutrons podem partir outros núcleos: é a <strong>reação em cadeia</strong>.",
           "No reator, <strong>barras de controle</strong> absorvem nêutrons e mantêm a reação estável."],
          direita=FIGS['fissao_fig'], rotulo="Conceito: fissão"),

 livre("Simulação", "Fissão e reação em cadeia", SIM_FISSAO, rotulo="Simulação: fissão"),

 conceito("Usinas nucleares de Angra dos Reis (RJ)",
          "A fissão aquece água, o vapor gira uma <mark>turbina</mark> e a turbina gira um gerador: como numa termelétrica, mas sem queimar combustível.",
          ["Angra 1: cerca de 640 MW. Angra 2: cerca de 1 350 MW. Angra 3: obras paralisadas.",
           "Em 2025, a energia nuclear gerou cerca de <strong>2%</strong> da eletricidade do Brasil.",
           "<strong>A favor</strong>: não emite gás carbônico ao funcionar e gera dia e noite.",
           "<strong>Contra</strong>: lixo radioativo que dura milhares de anos, risco de acidente e custo alto."],
          direita=FIGS['usina_nuclear'], rotulo="Conceito: usinas de Angra"),

 exemplo("Quanta energia há em 1 grama?",
         r"<p>Se 1 g de massa virasse totalmente energia, quanto tempo Angra 2 (1 350 MW) levaria para gerar essa energia?</p>",
         [("Massa:", r"\(m = 1\ \text{g} = 1\times10^{-3}\ \text{kg}\)"),
          ("Energia:", r"\(E = mc^2 = 10^{-3}\times(3\times10^8)^2 = 9\times10^{13}\ \text{J}\)"),
          ("Tempo:", r"\(t = E/P = 9\times10^{13}/1{,}35\times10^9 \approx 6{,}7\times10^4\ \text{s}\)"),
          ("Leitura:", r"cerca de <strong>18 horas</strong> de usina a plena potência, a partir de 1 grama.")],
         rotulo="Exemplo resolvido: E = mc²"),

 mitos([("Fusão e fissão são a mesma coisa.",
         "Fusão <strong>junta</strong> núcleos leves (Sol); fissão <strong>parte</strong> núcleos pesados (usinas)."),
        ("Uma usina nuclear pode explodir como uma bomba atômica.",
         "O combustível do reator tem pouco urânio-235 e não explode como uma bomba. O risco real é vazamento de material radioativo.")]),

 pergunta("Qual processo?", "Nas usinas de Angra dos Reis, a energia vem de:",
          ["fusão de hidrogênio.", "fissão do urânio.", "queima de carvão.", "energia solar."], 1,
          "Angra usa a fissão do urânio-235 para aquecer água e gerar vapor."),

 sintese([("E = mc²", "Nas reações nucleares, um pouco de massa vira muita energia."),
          ("Fusão", "Núcleos leves se juntam; precisa de milhões de graus. Sol e estrelas; ainda não gera eletricidade."),
          ("Fissão", "Nêutron parte o urânio; reação em cadeia controlada por barras. Usinas de Angra."),
          ("Debate", "Sem CO₂ ao funcionar, mas com lixo radioativo e riscos.")]),
]
