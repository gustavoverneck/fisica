from montar_aula import *
from figuras_2serie import FIG as FIGS

SLUG = "materia-energia-escura"
SERIE = "2-serie"
TITULO = "Matéria e energia escura"
DURACAO_MIN = 50
COBERTURA = """1 período (cerca de 50 min). Como "pesar" uma galáxia pela velocidade das órbitas (v = √(GM/r)), curva de rotação
prevista × observada (Vera Rubin e Kent Ford; Zwicky, 1933), o que significa "escura", outras evidências (lentes gravitacionais),
energia escura e a expansão acelerada (supernovas, 1998; Nobel 2011), composição do Universo (5%, 27%, 68%, NASA/Planck),
como a ciência infere o que não vê (Netuno × Vulcano), contra a ideia de "especulação sem evidência".
EM13CNT201FIS/ES, EM13CNT209, EM13CNT301FISc/ES (2ª série · 1º tri, Astronomia e Cosmologia). Pré-requisito: Gravitação universal."""
SCRIPTS = ["rotacao.js"]

SIM = r'''<div class="sim-ep" data-rotacao>
   <canvas class="card cena" style="height:clamp(260px,56vh,430px)" data-ro-cena aria-label="Galáxia vista de cima com estrelas girando e duas estrelas marcadas"></canvas>
   <div>
    <div class="btns"><button class="btn primary" data-ro-modo="prev">Previsão: só o que vemos</button><button class="btn" data-ro-modo="obs">Observação real</button></div>
    <p class="pista-leitura" data-ro-leitura></p>
    <canvas class="card graf" style="height:clamp(150px,30vh,230px)" data-ro-graf aria-label="Gráfico da velocidade das estrelas pela distância ao centro: prevista e observada"></canvas>
    <p class="hint">Valores ilustrativos, parecidos com os da nossa galáxia, a Via Láctea.</p>
   </div>
  </div>'''

SLIDES = [
 capa("Física · 2ª série · Astronomia e Cosmologia", "Matéria e<br>energia escura", "O que não vemos, mas sabemos que está lá.",
      "EM13CNT201FIS/ES · EM13CNT209 · EM13CNT301FISc/ES"),

 previsao("Do que é feito o Universo?",
          ["Quase tudo de átomos: estrelas, planetas e gás.", "Só uns 5% de átomos; o resto, ainda não sabemos o que é.", "Metade luz, metade matéria.", "Só de espaço vazio."], 1,
          texto='<span style="display:block;max-width:230px">' + FIGS['galaxia_banner'] + '</span>'),

 conceito("Como pesar uma galáxia",
          "A velocidade de uma órbita revela a <mark>massa</mark> que está dentro dela. Foi assim que medimos a massa do Sol.",
          ["No Sistema Solar, quase toda a massa está no Sol: planetas longe dele são mais lentos.",
           "Terra: cerca de 30 km/s. Netuno, 30 vezes mais longe: cerca de 5 km/s.",
           "Numa galáxia, a luz das estrelas se concentra no centro. Então as estrelas da borda deveriam ser mais lentas."],
          formula=("Velocidade de órbita", r"\(v = \sqrt{\dfrac{G\,M}{r}}\)", [(r"\(M\)", "massa dentro da órbita"), (r"\(r\)", "raio da órbita")]),
          rotulo="Conceito: velocidade e massa"),

 livre("Simulação", "Previsão × observação", SIM, rotulo="Simulação: curva de rotação"),

 conceito("A matéria escura",
          "Nos anos 1970, <strong>Vera Rubin</strong> e <strong>Kent Ford</strong> mediram dezenas de galáxias: as estrelas da borda giram quase tão rápido quanto as de dentro.",
          ["Conclusão: há muito mais massa do que a que brilha, espalhada num enorme \"halo\" em volta da galáxia.",
           "Em 1933, Fritz Zwicky já tinha visto algo parecido: galáxias de um aglomerado rápidas demais.",
           "<strong>\"Escura\"</strong> quer dizer que ela não emite, não reflete e não absorve luz: é <mark>invisível</mark>, não preta.",
           "Até agora, só percebemos a matéria escura pela gravidade que ela faz."],
          rotulo="Conceito: matéria escura"),

 conceito("Outras pistas, independentes",
          "Se fosse só um erro numa medida, as outras pistas não concordariam. Mas concordam.",
          ["<strong>Lentes gravitacionais</strong>: a massa desvia a luz de galáxias mais distantes. O desvio medido exige mais massa do que a que vemos.",
           "<strong>Aglomerados de galáxias</strong>: as galáxias se movem rápido demais para a massa visível.",
           "<strong>Radiação de fundo</strong>: a \"luz\" mais antiga do Universo também indica a mesma quantidade."],
          direita=FIGS['lente'], rotulo="Conceito: evidências"),

 conceito("A energia escura",
          "Em 1998, duas equipes mediram supernovas muito distantes: elas eram mais fracas do que o esperado. A expansão do Universo está <mark>acelerando</mark>.",
          ["A descoberta levou ao Nobel de Física de 2011 (Perlmutter, Schmidt e Riess).",
           "<strong>Energia escura</strong> é o nome do que causa essa aceleração. Ninguém sabe ainda o que ela é.",
           "Medidas do satélite Planck indicam: cerca de 5% de matéria comum, 27% de matéria escura e 68% de energia escura."],
          direita=FIGS['pizza_universo'], rotulo="Conceito: energia escura"),

 livre("Especulação ou ciência?", "Inferir o que não se vê",
       r'''<div class="cols"><div>
    <p><strong>Netuno (1846):</strong> Urano não seguia a órbita prevista. Le Verrier calculou onde deveria estar um planeta invisível; Netuno foi encontrado muito perto do lugar previsto.</p>
    <p class="frag"><strong>Vulcano:</strong> a órbita de Mercúrio também falhava. Procuraram um planeta "Vulcano" e ele nunca apareceu: a explicação veio de uma teoria nova da gravidade, a de Einstein (1915).</p>
   </div><div>
    <p class="frag"><strong>Hoje:</strong> a matéria escura é apoiada por muitas pistas independentes, mas ainda não foi detectada diretamente. Há pesquisadores testando a outra saída: mudar a teoria da gravidade.</p>
    <p class="frag">Isso <strong>não</strong> é especulação sem evidência: é uma hipótese com provas indiretas fortes, que continua sendo testada.</p>
   </div></div>''', rotulo="Especulação ou ciência"),

 mitos([("Matéria escura é poeira ou nuvem escura, que dá para ver contra a luz.",
         "Poeira bloqueia luz e aparece nas fotos. A matéria escura não interage com a luz: é <strong>invisível</strong>."),
        ("Se ninguém viu, é invenção dos cientistas.",
         "Ela é medida pelos efeitos da gravidade, de vários jeitos que concordam entre si. O que falta descobrir é <strong>do que</strong> ela é feita.")]),

 pergunta("O que concluir?", "Num gráfico, a velocidade das estrelas fica quase constante até a borda da galáxia, mesmo onde quase não há estrelas. O que isso indica?",
          ["Que a gravidade não funciona nas galáxias.", "Que há massa invisível nas regiões externas.", "Que as estrelas da borda são mais leves.", "Que a galáxia está parada."], 1,
          "Para manter essa velocidade, é preciso massa dentro da órbita além da que brilha: a matéria escura."),

 livre("Voltando à aposta", "Só 5% de matéria comum",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Tudo o que é feito de átomos (estrelas, planetas, gás e nós) é só cerca de 5% do Universo. Os outros 95% são matéria escura e energia escura.</p>
    <p class="frag">Saber que não sabemos também é conhecimento: é aí que a pesquisa avança.</p>
   </div><div style="max-width:300px">''' + FIGS['pizza_universo'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Curva de rotação", "Estrelas da borda rápidas demais: há massa invisível."),
          ("Matéria escura", "Não interage com a luz; só a percebemos pela gravidade."),
          ("Energia escura", "Causa a expansão acelerada do Universo (1998)."),
          ("Ciência", "Hipótese com muitas pistas independentes, ainda em teste.")]),
]
