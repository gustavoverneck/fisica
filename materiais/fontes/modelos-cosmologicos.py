"""
Fonte dos materiais de "modelos-cosmologicos".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/modelos-cosmologicos.py
"""
SLUG = "modelos-cosmologicos"
SERIE = "2-serie"
TEMA = "Modelos cosmológicos"
CODIGOS = "EM13CNT201FIS/ES · EM13CNT204FISb/ES · EM13CNT301FISc/ES (2ª série · Integral e Técnico · 1º tri)"

Q = [
 ("Em 1917, o primeiro modelo do Universo feito com a relatividade (Einstein) descrevia um Universo:",
  ["em expansão acelerada.", "estático, sem expansão nem contração.", "com centro na Terra.", "plano como um disco.", "formado só por galáxias."],
  "B", "Einstein buscou um Universo estático."),
 ("A lei de Hubble-Lemaître afirma que:",
  ["todas as galáxias se aproximam de nós.", "a velocidade de afastamento das galáxias é proporcional à distância.", "galáxias distantes são mais lentas.", "o Universo não muda.", "o Sol é o centro do Universo."],
  "B", "$v = H_0 \\cdot d$."),
 ("A luz de galáxias distantes chega desviada para o vermelho. Isso indica que elas:",
  ["estão se aproximando.", "estão se afastando.", "são muito quentes.", "são feitas de ferro.", "estão paradas."],
  "B", "O comprimento de onda é \"esticado\"."),
 ("O Big Bang é melhor descrito como:",
  ["uma explosão num ponto do espaço vazio.", "a expansão do próprio espaço, que acontece em todo lugar.", "uma estrela que explodiu perto da Terra.", "o choque entre duas galáxias.", "uma teoria sem evidências."],
  "B", "Não há centro nem ponto de explosão."),
 ("O modelo do Estado estacionário (1948) afirmava que o Universo:",
  ["teve um começo quente e denso.", "sempre existiu e se mantém igual, com criação contínua de matéria.", "está encolhendo.", "é do tamanho do Sistema Solar.", "não se expande."],
  "B", "Bondi, Gold e Hoyle."),
 ("A observação que decidiu a disputa a favor do Big Bang foi:",
  ["as fases da Lua.", "a radiação cósmica de fundo, detectada nos anos 1960 (cerca de 2,7 K).", "a órbita de Netuno.", "os anéis de Saturno.", "a gravidade na Terra."],
  "B", "Prevista pelo Big Bang, não pelo Estado estacionário."),
 ("A idade do Universo estimada hoje é de cerca de:",
  ["6 mil anos.", "4,6 bilhões de anos.", "13,8 bilhões de anos.", "100 bilhões de anos.", "infinita."],
  "C", "4,6 bilhões de anos é a idade do Sistema Solar."),
 ("Use $H_0 \\approx 21$ km/s a cada milhão de anos-luz.\n\na) Com que velocidade se afasta uma galáxia a 300 milhões de anos-luz?\n\nb) A que distância está uma galáxia que se afasta a 4 200 km/s?",
  None, None,
  "a) $v = 21 \\times 300 = 6\\,300$ km/s.\n\nb) $d = v/H_0 = 4\\,200/21 = 200$ milhões de anos-luz.\n\n**Critérios:** a) 50%; b) 50%."),
 ("Explique, com a ideia do pão de passas (ou do balão), por que observadores em qualquer galáxia acham que estão no centro da expansão.",
  None, None,
  "Quando o pão cresce, todas as distâncias aumentam na mesma proporção. De qualquer passa, as outras se afastam, e as mais distantes se afastam mais rápido. Como todas veem o mesmo, nenhuma é o centro: não há centro da expansão.\n\n**Critérios:** distâncias crescem na mesma proporção (50%); todas veem o mesmo, sem centro (50%)."),
 ("\"O Big Bang é só uma teoria, ou seja, um palpite.\" Responda usando as evidências estudadas.",
  None, None,
  "Em ciência, teoria é um modelo testado por observações. O Big Bang previu e explica o afastamento das galáxias (lei de Hubble-Lemaître) e a radiação de fundo, detectada em 1965, que o modelo rival não previa. Ainda há perguntas abertas (como o instante inicial), mas não é um palpite.\n\n**Critérios:** sentido de teoria (30%); ao menos duas evidências (50%); reconhecer perguntas abertas (20%)."),
]

QUADRO = r"""
**Modelo cosmológico:** descrição do Universo inteiro (do que é feito, como muda, idade), testada por observações.

**Linha do tempo:** 1917 Einstein (estático) · 1922 Friedmann · 1927 Lemaître (expansão) · 1929 Hubble (galáxias se afastam) · 1948 Estado estacionário · 1965 radiação de fundo · 1998 expansão acelerando.

**Lei de Hubble-Lemaître:** $v = H_0 \cdot d$

- $H_0 \approx 70$ km/s por megaparsec ≈ 21 km/s a cada milhão de anos-luz.
- O **espaço** se estica; não há centro.

**Big Bang × Estado estacionário:** começo quente e denso × sempre igual. A radiação de fundo (cerca de 2,7 K) decidiu pelo Big Bang.

**Hoje:** 13,8 bilhões de anos; expansão acelerando (energia escura).

**Exemplo:** $d = 100$ milhões de anos-luz → $v = 21 \times 100 = 2\,100$ km/s. $1/H_0 \approx 14$ bilhões de anos.
"""
RODAPE = "Cabe em um quadro. Desenhe um balão com pontos antes e depois de encher."
