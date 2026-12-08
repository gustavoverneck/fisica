"""
Fonte dos materiais de "olho-defeitos-visao".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/olho-defeitos-visao.py
"""
SLUG = "olho-defeitos-visao"
SERIE = "2-serie"
TEMA = "O olho humano e os defeitos da visão"
CODIGOS = "EM13CNT205FISc/ES · EM13CNT308 (2ª série · Integral · 3º tri)"

Q = [
 ("No olho humano, a imagem de um objeto distante se forma na retina e é:",
  ["virtual e direita.", "real, invertida e menor.", "real e maior.", "virtual e invertida.", "imprópria."],
  "B", "O olho funciona como uma lente convergente."),
 ("A acomodação visual é feita principalmente:",
  ["pela pupila.", "pela mudança de curvatura do cristalino.", "pelo nervo óptico.", "pela retina.", "pelas pálpebras."],
  "B", "Músculos ciliares mudam o cristalino."),
 ("Uma pessoa míope, sem óculos:",
  ["vê mal de perto.", "vê bem de perto e mal de longe.", "vê bem de longe e mal de perto.", "não vê cores.", "vê tudo distorcido."],
  "B", "O olho converge demais."),
 ("A miopia é corrigida com lentes:",
  ["convergentes.", "divergentes.", "cilíndricas apenas.", "planas.", "coloridas."],
  "B", "Vergência negativa."),
 ("A presbiopia (vista cansada) está ligada:",
  ["ao excesso de convergência.", "à perda da capacidade de acomodação com a idade.", "a uma córnea irregular.", "a falta de luz.", "ao uso de celular."],
  "B", "O cristalino fica menos flexível."),
 ("O astigmatismo é corrigido com lentes:",
  ["esféricas convergentes.", "cilíndricas.", "divergentes apenas.", "planas.", "espelhadas."],
  "B", "Compensam curvaturas diferentes da córnea."),
 ("Sobre o uso de óculos, é correto dizer que:",
  ["fortalecem o olho com o tempo.", "apenas mudam o caminho da luz para a imagem cair na retina.", "enfraquecem o olho.", "curam a miopia.", "aumentam o olho."],
  "B", "Não treinam nem enfraquecem o olho."),
 ("Uma pessoa míope enxerga nitidamente só até 40 cm.\n\na) Qual a distância focal da lente que corrige sua visão para longe?\n\nb) Qual o grau dos óculos?",
  None, None,
  "a) A lente deve formar, de objetos no infinito, imagens a 40 cm: $f = -40$ cm $= -0{,}40$ m.\n\nb) $V = 1/f = 1/(-0{,}40) = -2{,}5$ di.\n\n**Critérios:** a) 50%; b) 50%."),
 ("Óculos de leitura têm +2,5 di. Qual a distância focal e o tipo de lente?",
  None, None,
  "$f = 1/V = 1/2{,}5 = 0{,}40$ m = 40 cm; lente convergente (vergência positiva).\n\n**Critérios:** distância focal (60%); tipo de lente (40%)."),
 ("Explique, com o caminho dos raios, por que o hipermetrope tem dificuldade para ler de perto e como a lente convergente ajuda.",
  None, None,
  "No olho hipermetrope, a convergência é insuficiente: os raios de um objeto próximo, que chegam bem abertos, focariam depois da retina, mesmo com o cristalino no máximo da acomodação. A lente convergente começa a juntar os raios antes de entrarem no olho, e o foco volta para a retina.\n\n**Critérios:** foco depois da retina (50%); papel da lente convergente (50%)."),
]

QUADRO = r"""
**Olho:** córnea + cristalino = lente convergente → imagem **real, invertida e menor** na retina. Pupila = diafragma.

**Acomodação:** o cristalino muda de curvatura. Ponto remoto (normal: infinito); ponto próximo (referência: cerca de 25 cm).

**Defeitos:**

- **Miopia**: converge demais; foco antes da retina; vê mal de longe → lente **divergente** (−).
- **Hipermetropia**: converge de menos; foco depois da retina; vê mal de perto → lente **convergente** (+).
- **Presbiopia**: perde acomodação com a idade → convergente para ler.
- **Astigmatismo**: córnea irregular → lente cilíndrica.

**Grau:** $V = 1/f$ (dioptrias). Miopia: $f = -PR$.

**Exemplo:** PR = 50 cm → $f = -0{,}50$ m → $V = -2{,}0$ di.
"""
RODAPE = "Cabe em um quadro. Desenhe o olho com o foco antes e depois da retina."
