"""
Fonte dos materiais de "fusao-fissao".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/fusao-fissao.py
"""
SLUG = "fusao-fissao"
SERIE = "2-serie"
TEMA = "Fusão e fissão nuclear"
CODIGOS = "EM13CNT209 · EM13CNT301FISc/ES · EM13CNT304FIS/ES (2ª série · Integral e Técnico · 1º tri)"

Q = [
 ("A energia do Sol vem principalmente:",
  ["da queima de gases.", "da fusão de núcleos de hidrogênio, formando hélio.", "da fissão do urânio.", "de reações químicas comuns.", "do magnetismo."],
  "B", "Fusão nuclear no centro do Sol."),
 ("Na fissão nuclear:",
  ["núcleos leves se juntam.", "um núcleo pesado se parte em núcleos menores, soltando nêutrons e energia.", "elétrons se juntam ao núcleo.", "não há liberação de energia.", "a massa total aumenta."],
  "B", "Ex.: urânio-235 atingido por um nêutron."),
 ("A fusão nuclear exige temperaturas altíssimas porque:",
  ["os núcleos são negativos e se atraem demais.", "os núcleos são positivos e se repelem; só muito rápidos chegam a se juntar.", "o hidrogênio precisa derreter.", "o Sol é muito grande.", "nêutrons precisam ser criados."],
  "B", "Repulsão elétrica entre cargas positivas."),
 ("Numa reação em cadeia de fissão, os nêutrons liberados:",
  ["somem imediatamente.", "podem partir outros núcleos, que liberam mais nêutrons.", "transformam-se em hélio.", "esfriam o reator.", "viram elétrons."],
  "B", "Cada fissão solta 2 ou 3 nêutrons."),
 ("Nos reatores, as barras de controle servem para:",
  ["produzir nêutrons.", "absorver nêutrons e manter a reação estável.", "aquecer a água.", "gerar eletricidade diretamente.", "fundir hidrogênio."],
  "B", "Absorvendo nêutrons, regulam a taxa de fissões."),
 ("Nas usinas de Angra dos Reis, a sequência de transformações é:",
  ["fusão → luz → painel solar.", "fissão → calor → vapor → turbina → gerador.", "queima de carvão → vapor → turbina.", "vento → turbina → gerador.", "água represada → turbina."],
  "B", "Como numa termelétrica, mas o calor vem da fissão."),
 ("Em ambas, fusão e fissão, a energia liberada vem:",
  ["da queima do oxigênio.", "de uma pequena parte da massa que vira energia ($E = mc^2$).", "da eletricidade estática.", "do atrito entre núcleos.", "da luz do Sol."],
  "B", "A massa total depois da reação é um pouco menor."),
 ("Use $E = mc^2$, com $c = 3{,}0 \\times 10^8$ m/s.\n\na) Qual a energia equivalente a 2 g de massa?\n\nb) Por quanto tempo essa energia manteria Angra 1 (640 MW) funcionando? Dê a resposta em horas.",
  None, None,
  "a) $E = 2 \\times 10^{-3} \\times 9 \\times 10^{16} = 1{,}8 \\times 10^{14}$ J.\n\nb) $t = E/P = 1{,}8 \\times 10^{14}/6{,}4 \\times 10^8 \\approx 2{,}8 \\times 10^5$ s $\\approx 78$ h.\n\n**Critérios:** a) 50%; b) 50%."),
 ("O Sol converte cerca de $4 \\times 10^9$ kg de massa em energia por segundo. Calcule a potência do Sol com $E = mc^2$.",
  None, None,
  "$P = 4 \\times 10^9 \\times (3 \\times 10^8)^2 = 3{,}6 \\times 10^{26}$ W, próximo do valor medido (cerca de $3{,}8 \\times 10^{26}$ W).\n\n**Critérios:** uso de $E = mc^2$ por segundo (60%); resultado (40%)."),
 ("Debate: a obra de Angra 3 deve ser concluída? Escreva um argumento a favor e um contra, usando conceitos da aula.",
  None, None,
  "A favor: não emite gás carbônico ao funcionar; gera continuamente, sem depender de chuva, sol ou vento; ocupa pouca área. Contra: produz rejeitos radioativos de longa duração; risco de acidentes; custo alto e obra demorada.\n\n**Critérios:** argumento a favor coerente (50%); argumento contra coerente (50%)."),
]

QUADRO = r"""
**Núcleo:** prótons (+) e nêutrons, presos pela força nuclear forte.

**Energia nuclear:** um pouco de massa vira energia: $E = mc^2$, com $c = 3{,}0 \times 10^8$ m/s.

**Fusão:** núcleos **leves se juntam** (H → He).

- Precisa de milhões de graus: os núcleos (+) se repelem.
- Sol: cerca de 15 milhões de °C; 4 milhões de toneladas de massa viram energia por segundo.
- Ainda não gera eletricidade (pesquisa).

**Fissão:** nêutron **parte** núcleo pesado (U-235) → 2 núcleos menores + 2 ou 3 nêutrons + energia.

- Reação em cadeia; barras de controle absorvem nêutrons.

**Angra (RJ):** fissão → calor → vapor → turbina → gerador. Angra 1: 640 MW; Angra 2: 1 350 MW; cerca de 2% da eletricidade do Brasil.

- A favor: sem CO₂ ao funcionar, gera dia e noite.
- Contra: lixo radioativo, risco de acidente, custo.

**Exemplo:** 1 g → $E = 10^{-3} \times 9 \times 10^{16} = 9 \times 10^{13}$ J ≈ 18 h de Angra 2.
"""
RODAPE = "Cabe em um quadro. Desenhe a fusão (dois + juntos) e a fissão (nêutron partindo o U-235)."
