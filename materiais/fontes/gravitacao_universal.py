"""
Fonte dos materiais de "gravitacao-universal".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/gravitacao_universal.py
"""
SLUG = "gravitacao-universal"
SERIE = "2-serie"
TEMA = "Lei da Gravitação Universal"
CODIGOS = "EM13CNT201FIS/ES · EM13CNT204 · EM13CNT209FIS/ES (2ª série · Integral e Técnico · 1º tri)"

Q = [
 ("Pela lei da gravitação universal, a força entre dois corpos é:",
  ["proporcional à distância.", "proporcional ao produto das massas e inversamente proporcional ao quadrado da distância.", "independente das massas.", "inversamente proporcional à distância.", "sempre igual ao peso."],
  "B", "$F = G m_1 m_2 / d^2$."),
 ("Se a distância entre dois corpos dobra, a força gravitacional:",
  ["dobra.", "cai à metade.", "fica 4 vezes menor.", "fica 4 vezes maior.", "não muda."],
  "C", "$1/2^2 = 1/4$."),
 ("Se a massa de um dos corpos dobra (mesma distância), a força:",
  ["dobra.", "quadruplica.", "cai à metade.", "não muda.", "fica 8 vezes maior."],
  "A", "$F$ é proporcional a cada massa."),
 ("A força que a Terra faz numa maçã e a força que a maçã faz na Terra:",
  ["a da Terra é muito maior.", "a da maçã é zero.", "têm o mesmo módulo e sentidos opostos.", "têm o mesmo sentido.", "só existem quando a maçã cai."],
  "C", "Par de ação e reação."),
 ("Os astronautas flutuam dentro de uma estação espacial em órbita porque:",
  ["não há gravidade no espaço.", "estão longe demais da Terra.", "eles e a estação estão em queda livre em volta da Terra.", "o ar da estação os empurra.", "a Lua os atrai."],
  "C", "A gravidade a 400 km ainda é cerca de 89% da da superfície; todos caem juntos."),
 ("No canhão de Newton, um projétil lançado com velocidade suficiente entra em órbita porque:",
  ["deixa de sentir a gravidade.", "cai continuamente, mas a superfície curva da Terra \"foge\" na mesma medida.", "a gravidade empurra para fora.", "flutua no ar.", "a Terra para de girar."],
  "B", "Órbita é queda contínua em volta da Terra."),
 ("O valor de $G$ é $6{,}67 \\times 10^{-11}$ N·m²/kg². Isso explica por que:",
  ["a gravidade só existe nos planetas.", "a atração entre objetos comuns é imperceptível.", "a Terra não atrai a Lua.", "o peso não depende da massa.", "a força aumenta com a distância."],
  "B", "Sem massas enormes, a força é minúscula."),
 ("Calcule a força gravitacional entre dois caminhões de 10 000 kg cada, com centros a 10 m ($G = 6{,}67 \\times 10^{-11}$ N·m²/kg²). Compare com o peso de um deles ($g = 10$ m/s²).",
  None, None,
  "$F = 6{,}67 \\times 10^{-11} \\cdot 10^8 / 100 = 6{,}67 \\times 10^{-5}$ N. Peso: $10^5$ N, cerca de $1{,}5 \\times 10^9$ vezes maior.\n\n**Critérios:** cálculo (60%); comparação (40%)."),
 ("A massa de Marte é cerca de 0,11 vez a da Terra e seu raio é cerca de 0,53 vez o da Terra.\n\na) Use $g = GM/R^2$ para estimar a gravidade em Marte em relação à da Terra.\n\nb) Com $g_{Terra} = 9{,}8$ m/s², quanto vale $g_{Marte}$?",
  None, None,
  "a) $g_M/g_T = 0{,}11/0{,}53^2 \\approx 0{,}11/0{,}28 \\approx 0{,}39$.\n\nb) $g_M \\approx 0{,}39 \\cdot 9{,}8 \\approx 3{,}8$ m/s² (o valor medido é 3,7 m/s²).\n\n**Critérios:** a) 60%; b) 40%."),
 ("Explique, com o canhão de Newton, por que dizemos que \"a Lua está caindo o tempo todo\" sem nunca chegar à Terra.",
  None, None,
  "A gravidade puxa a Lua para a Terra, desviando sua trajetória de uma linha reta. Como a Lua tem grande velocidade lateral, enquanto cai ela avança, e a superfície curva da Terra fica sempre \"para trás\": a queda vira uma órbita.\n\n**Critérios:** gravidade como força centrípeta/queda (50%); velocidade lateral e curvatura (50%)."),
]

QUADRO = r"""
## LEI DA GRAVITAÇÃO UNIVERSAL (Newton, 1687)

Toda massa atrai toda massa:

$F = G\,\dfrac{m_1 \cdot m_2}{d^2}$   ·   $G = 6{,}67 \times 10^{-11}$ N·m²/kg²

- Par de ação e reação (iguais e opostas).
- **Inverso do quadrado:** $d$ × 2 → $F$ ÷ 4; $d$ × 3 → $F$ ÷ 9.
- $G$ minúsculo: só massas enormes dão forças grandes. Cavendish (1798): medida no laboratório.

## ÓRBITA = QUEDA CONTÍNUA

Canhão de Newton: rápido o bastante, o projétil "cai em volta" da Terra.

**Na superfície:** $g = \dfrac{G M}{R^2} \approx 9{,}8$ m/s². A 400 km: $\approx 8{,}7$ m/s².

Astronautas flutuam porque estão em queda livre junto com a estação, não por falta de gravidade.
"""
RODAPE = "Cabe em um quadro. Desenhe o canhão de Newton com três trajetórias."
