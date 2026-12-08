"""
Fonte dos materiais de "campo-magnetico-correntes".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/campo-magnetico-correntes.py
"""
SLUG = "campo-magnetico-correntes"
SERIE = "3-serie"
TEMA = "Campo magnético de correntes: Oersted, espira e solenoide"
CODIGOS = "EM13CNT103FIS/ES · EM13CNT107 (3ª série · Integral · 3º tri)"

Q = [
 ("A experiência de Oersted mostrou que:",
  ["ímãs criam corrente.", "corrente elétrica cria campo magnético.", "a Terra não tem campo.", "cargas paradas criam campo magnético.", "a luz é magnética."],
  "B", "1820."),
 ("As linhas de campo magnético de um fio reto com corrente são:",
  ["retas saindo do fio.", "círculos em volta do fio.", "retas paralelas ao fio.", "inexistentes.", "espirais."],
  "B", "Concêntricas."),
 ("Se a distância a um fio reto dobra, o campo magnético:",
  ["dobra.", "cai pela metade.", "cai a um quarto.", "não muda.", "quadruplica."],
  "B", "$B \\propto 1/d$."),
 ("O campo dentro de um solenoide longo é:",
  ["nulo.", "forte e quase uniforme.", "circular.", "igual ao da Terra.", "sempre radial."],
  "B", "$B = \\mu_0 N i/L$."),
 ("Por fora, um solenoide com corrente se comporta como:",
  ["um fio sem corrente.", "um ímã em barra.", "uma pilha.", "um capacitor.", "uma lente."],
  "B", "Tem polos N e S."),
 ("Colocar um núcleo de ferro dentro de uma bobina com corrente:",
  ["anula o campo.", "aumenta muito o campo (eletroímã).", "inverte a corrente.", "não muda nada.", "esquenta a bobina sem efeito."],
  "B", "O ferro se imanta."),
 ("Uma vantagem do eletroímã sobre o ímã comum é:",
  ["não precisar de energia.", "poder ser ligado e desligado e ter a força ajustada.", "funcionar sem corrente.", "atrair alumínio.", "ser sempre mais leve."],
  "B", "Controle pela corrente."),
 ("Um fio reto conduz 20 A ($\\mu_0 = 4\\pi \\times 10^{-7}$ T·m/A).\n\na) Qual o campo magnético a 10 cm dele?\n\nb) Compare com o campo da Terra (cerca de $2{,}5 \\times 10^{-5}$ T).",
  None, None,
  "a) $B = \\mu_0 i/(2\\pi d) = 2 \\times 10^{-7} \\cdot 20/0{,}10 = 4{,}0 \\times 10^{-5}$ T.\n\nb) Cerca de 1,6 vez o da Terra: uma bússola por perto seria desviada bastante.\n\n**Critérios:** a) 60%; b) 40%."),
 ("Um solenoide tem 1 000 voltas em 0,50 m e corrente de 3,0 A. Calcule o campo dentro dele.",
  None, None,
  "$B = 4\\pi \\times 10^{-7} \\cdot 1\\,000 \\cdot 3{,}0/0{,}50 \\approx 7{,}5 \\times 10^{-3}$ T.\n\n**Critérios:** fórmula (50%); resultado (50%)."),
 ("Use a regra da mão direita: um fio vertical tem corrente para cima. Visto de cima, o campo em volta gira no sentido horário ou anti-horário? Explique.",
  None, None,
  "Polegar para cima (no sentido da corrente): os dedos dobrados giram no sentido anti-horário, visto de cima.\n\n**Critérios:** uso da regra (50%); resposta (50%)."),
]

QUADRO = r"""
**Oersted (1820):** corrente elétrica cria campo magnético.

**Fio reto:** linhas circulares; $B = \dfrac{\mu_0\,i}{2\pi d}$; regra da mão direita (polegar = corrente, dedos = campo). • saindo, × entrando.

**Espira:** $B = \dfrac{\mu_0\,i}{2R}$ no centro.

**Solenoide:** $B = \mu_0\,\dfrac{N\,i}{L}$ dentro (forte, uniforme); por fora parece ímã em barra.

**Eletroímã:** bobina + núcleo de ferro: liga, desliga e ajusta (guindaste, campainha, relé, motor).

$\mu_0 = 4\pi \times 10^{-7}$ T·m/A. Campo da Terra: algumas dezenas de microtesla.

**Exemplo:** 10 A a 5 cm → $B = 4{,}0 \times 10^{-5}$ T; solenoide 500 voltas, 25 cm, 2 A → $B \approx 5{,}0 \times 10^{-3}$ T.
"""
RODAPE = "Cabe em um quadro. Desenhe o fio com as linhas circulares e a mão direita."
