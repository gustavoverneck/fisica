"""
Fonte dos materiais de "materia-energia-escura".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/materia-energia-escura.py
"""
SLUG = "materia-energia-escura"
SERIE = "2-serie"
TEMA = "Matéria e energia escura"
CODIGOS = "EM13CNT201FIS/ES · EM13CNT209 · EM13CNT301FISc/ES (2ª série · Integral e Técnico · 1º tri)"

Q = [
 ("A velocidade de um corpo em órbita circular depende:",
  ["só da massa do corpo que orbita.", "da massa que está dentro da órbita e do raio da órbita.", "da cor do corpo.", "da luz que o corpo emite.", "de nada: é sempre a mesma."],
  "B", "$v = \\sqrt{GM/r}$."),
 ("Se quase toda a massa de uma galáxia estivesse no centro, as estrelas da borda deveriam:",
  ["girar mais rápido que as do centro.", "girar mais devagar que as de perto do centro.", "ficar paradas.", "girar com a mesma velocidade.", "sair voando em linha reta."],
  "B", "Como planetas distantes do Sol, que são mais lentos."),
 ("O que Vera Rubin e Kent Ford observaram nas galáxias espirais?",
  ["Estrelas da borda muito lentas.", "Estrelas da borda girando quase tão rápido quanto as de dentro.", "Galáxias sem rotação.", "Galáxias se contraindo.", "Planetas em volta de todas as estrelas."],
  "B", "Curvas de rotação quase planas."),
 ("A matéria escura é chamada de \"escura\" porque:",
  ["é preta como carvão.", "não emite, não reflete e não absorve luz.", "só existe à noite.", "é feita de poeira.", "é muito fria."],
  "B", "É invisível; só percebemos sua gravidade."),
 ("Qual destas observações também indica matéria escura?",
  ["As fases da Lua.", "A luz de galáxias distantes desviada por aglomerados (lentes gravitacionais) mais do que a massa visível explica.", "O arco-íris.", "As marés.", "A cor azul do céu."],
  "B", "Lente gravitacional exige mais massa que a visível."),
 ("A energia escura foi proposta para explicar:",
  ["a rotação das galáxias.", "a expansão acelerada do Universo.", "o brilho do Sol.", "as estações do ano.", "a formação dos planetas."],
  "B", "Descoberta em 1998 com supernovas distantes (Nobel 2011)."),
 ("Segundo as medidas atuais (satélite Planck), a matéria comum, feita de átomos, corresponde a cerca de:",
  ["95% do Universo.", "68% do Universo.", "27% do Universo.", "5% do Universo.", "0% do Universo."],
  "D", "Matéria escura cerca de 27% e energia escura cerca de 68%."),
 ("A Terra orbita o Sol a cerca de 30 km/s, a uma distância $r$. Netuno está a cerca de $30r$.\n\na) Use $v = \\sqrt{GM/r}$ para estimar a velocidade de Netuno.\n\nb) Compare com o valor medido (cerca de 5,4 km/s).",
  None, None,
  "a) $v \\propto 1/\\sqrt{r}$: $v_N = 30/\\sqrt{30} \\approx 5{,}5$ km/s.\n\nb) Muito próximo do valor medido: no Sistema Solar, a massa visível (o Sol) explica as órbitas.\n\n**Critérios:** a) 60%; b) 40%."),
 ("Numa galáxia, uma estrela a 50 mil anos-luz do centro gira a 200 km/s, mesma velocidade de outra a 10 mil anos-luz. Pela fórmula $M = v^2 r / G$, quantas vezes maior é a massa dentro da órbita mais externa? O que isso indica, se quase não há estrelas entre as duas órbitas?",
  None, None,
  "Mesma $v$: $M \\propto r$, então a massa interna à órbita de 50 mil anos-luz é 5 vezes maior. Como entre as órbitas quase não há estrelas, essa massa extra é invisível: matéria escura.\n\n**Critérios:** razão 5 (50%); interpretação (50%)."),
 ("Um colega diz: \"Matéria escura é só invenção, porque ninguém nunca viu.\" Responda usando o caso de Netuno e as evidências da aula.",
  None, None,
  "Netuno foi previsto em 1846 pelos desvios na órbita de Urano, antes de ser visto. Do mesmo modo, a matéria escura é inferida por efeitos gravitacionais medidos de jeitos independentes (curvas de rotação, lentes gravitacionais, aglomerados, radiação de fundo) que concordam entre si. Ainda não sabemos do que é feita, e a hipótese continua sendo testada, mas não é invenção sem evidência.\n\n**Critérios:** analogia com Netuno (40%); ao menos duas evidências (40%); reconhecer o que ainda é desconhecido (20%)."),
]

QUADRO = r"""
**Pesar pela órbita:** $v = \sqrt{GM/r}$. Mais massa dentro da órbita → mais rápido.

- Sistema Solar: massa no Sol → planetas longe são lentos (Terra 30 km/s; Netuno 5 km/s).

**Curva de rotação das galáxias** (Vera Rubin e Kent Ford, anos 1970):

- previsto: borda mais lenta;
- observado: borda quase tão rápida quanto o centro → **massa invisível**.

**Matéria escura:** não emite, não reflete, não absorve luz (invisível, não preta). Percebida pela gravidade.

- Outras pistas: lentes gravitacionais, aglomerados (Zwicky, 1933), radiação de fundo.

**Energia escura:** expansão do Universo **acelerando** (supernovas, 1998; Nobel 2011). Não se sabe o que é.

**Universo:** 5% matéria comum · 27% matéria escura · 68% energia escura.

**Ciência:** Netuno (1846) foi previsto antes de ser visto; Vulcano nunca existiu (nova teoria). Hipóteses são testadas.

**Exemplo:** $v$ igual em $r$ e $5r$ → massa interna 5 vezes maior ($M = v^2 r/G$).
"""
RODAPE = "Cabe em um quadro. Desenhe o gráfico velocidade × distância com as curvas prevista e observada."
