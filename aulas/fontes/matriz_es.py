from montar_aula import *
from figuras_3serie import FIG as FIGS

SLUG = "matriz-energetica-es-brasil"
SERIE = "3-serie"
TITULO = "Matriz energética do ES e do Brasil"
DURACAO_MIN = 50
COBERTURA = """1 período (cerca de 50 min). Caminho da energia elétrica (geração, transmissão em alta tensão no sistema interligado,
distribuição), matriz elétrica do Brasil (EPE, BEN 2026: cerca de 87% renovável), capacidade instalada no ES por fonte e participação
da importação (ARSP, Informações Energéticas jul–set 2026), geração distribuída solar, impactos das fontes.
EM13CNT309FIS/ES, EM13CNT103FIS/ES, EM13CNT107 (3ª série · 2º tri). Complementa a aula de matriz energética da 1ª série."""
SCRIPTS = ["matriz-es.js"]

SIM = r'''<div data-matriz-es>
   <div class="btns"><button class="btn primary" data-me-vista="capacidade">Capacidade no ES</button><button class="btn" data-me-vista="origem">Gerada × importada</button><button class="btn" data-me-vista="brasil">Brasil por fonte</button></div>
   <canvas class="card" style="width:100%;height:clamp(220px,44vh,340px)" data-me-cena aria-label="Gráfico de barras com dados oficiais de energia elétrica do ES e do Brasil"></canvas>
   <p class="pista-leitura" data-me-leitura></p>
  </div>'''

SLIDES = [
 capa("Física · 3ª série · Eletrodinâmica", "Matriz energética<br>do ES e do Brasil", "De onde vem a eletricidade da sua casa?",
      "EM13CNT309FIS/ES · EM13CNT103FIS/ES · EM13CNT107"),

 previsao("Toda a eletricidade usada no ES é gerada no estado?",
          ["Sim, toda.", "Não: parte vem de outros estados.", "Não: vem toda de Itaipu.", "Não: vem de outro país."], 1,
          texto='<span style="display:block;max-width:220px">' + FIGS['transmissao'] + '</span>'),

 conceito("Da usina à tomada",
          "A energia elétrica percorre um longo caminho:",
          ["<strong>Geração</strong>: usinas transformam outra energia em elétrica.",
           "<strong>Transmissão</strong>: linhas de alta tensão levam a energia por centenas de quilômetros. Quase todo o país está ligado no <mark>Sistema Interligado Nacional</mark>.",
           "<strong>Distribuição</strong>: transformadores baixam a tensão, e a distribuidora entrega 127 V ou 220 V nas casas.",
           "Em cada etapa há perdas, principalmente por aquecimento dos fios."],
          direita=FIGS['transmissao'], rotulo="Conceito: geração, transmissão, distribuição"),

 conceito("A matriz elétrica do Brasil",
          "Em 2025, cerca de <mark>87%</mark> da eletricidade gerada no Brasil veio de fontes renováveis (EPE).",
          ["Hidráulica: cerca de 51%. Eólica: cerca de 15%. Solar: cerca de 11%. Biomassa: cerca de 8%.",
           "Gás natural, carvão, nuclear e petróleo somam pouco mais de 13%.",
           "No mundo, a maior parte da eletricidade ainda vem de combustíveis fósseis."],
          rotulo="Conceito: matriz elétrica do Brasil"),

 livre("Painel", "Dados oficiais", SIM, rotulo="Simulação: painel de energia do ES e do Brasil"),

 conceito("O Espírito Santo",
          "Segundo a ARSP, o estado tinha, em setembro de 2026, cerca de <mark>3 200 MW</mark> de capacidade instalada de geração elétrica.",
          ["A maior fatia já é a <strong>solar em telhados e terrenos</strong> (geração distribuída): mais de 110 mil sistemas.",
           "Depois vêm as <strong>termelétricas</strong> (como Viana, Povoação 1 e Luiz Oscar Rodrigues de Melo) e as hidrelétricas.",
           "Em 2025, 61,7% da eletricidade consumida foi gerada no estado; 38,3% veio de outros estados. Em 2014, a importação passava da metade."],
          rotulo="Conceito: o ES"),

 exemplo("Quanto o ES importa?",
         r"<p>Em 2025, o consumo de eletricidade no ES (clientes cativos e livres) foi de cerca de 13 380 GWh, e 38,3% veio de fora. Quanto foi importado?</p>",
         [("Conta:", r"\(0{,}383\times13\,380 \approx 5\,120\) GWh"),
          ("Em kWh:", r"\(5{,}1\times10^9\) kWh"),
          ("Comparação:", r"uma casa que gasta 150 kWh por mês usa 1 800 kWh por ano"),
          ("Leitura:", r"a energia importada daria para cerca de 2,8 milhões de casas assim durante um ano.")],
         rotulo="Exemplo resolvido: importação de energia"),

 conceito("Escolhas e impactos",
          "Nenhuma fonte é perfeita; cada uma tem custos e vantagens.",
          ["<strong>Termelétricas</strong>: geram a qualquer hora, mas emitem gás carbônico e poluentes.",
           "<strong>Hidrelétricas</strong>: renováveis, mas alagam áreas e mudam rios e a vida dos peixes.",
           "<strong>Solar</strong>: limpa e perto do consumo, mas só de dia; os painéis precisam de descarte correto.",
           "Linhas de transmissão ocupam faixas de terra e perdem energia pelo caminho."],
          rotulo="Conceito: impactos"),

 mitos([("Toda a energia que o estado usa é gerada nele.",
         "O ES gera a maior parte, mas cerca de 38% veio de outros estados em 2025, pelo sistema interligado."),
        ("A eletricidade do Brasil vem principalmente do petróleo.",
         "A maior parte vem de hidrelétricas, seguidas de eólica e solar. O petróleo pesa muito nos transportes, não na eletricidade.")]),

 pergunta("Alta tensão", "Por que a energia é transmitida em tensões muito altas?",
          ["Porque é mais bonito.", "Para a mesma potência, a corrente fica menor e se perde menos energia aquecendo os fios.", "Porque a alta tensão viaja mais rápido.", "Para ninguém roubar energia."], 1,
          "P = U·i: com U alta, i é pequena. A perda nos fios é R·i², que cai muito. Transformadores sobem e baixam a tensão."),

 livre("Voltando à aposta", "Parte vem de fora",
       r'''<div class="cols"><div>
    <p><strong>Resposta: B.</strong> Em 2025, cerca de 62% da eletricidade consumida no ES foi gerada aqui e 38% chegou de outros estados pelo Sistema Interligado Nacional (ARSP).</p>
    <p class="frag">Com o crescimento da energia solar nos telhados, o estado depende cada vez menos de energia importada.</p>
   </div><div style="max-width:240px">''' + FIGS['transmissao'] + '</div></div>', rotulo="Voltando à aposta"),

 sintese([("Caminho", "Geração → transmissão em alta tensão → distribuição."),
          ("Brasil", "Cerca de 87% da eletricidade é renovável; hidráulica lidera."),
          ("ES", "3 200 MW instalados; solar distribuída, térmicas e hidrelétricas; 38% importado em 2025."),
          ("Impactos", "Toda fonte tem vantagens e custos.")]),
]
