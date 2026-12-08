"""
Fonte dos materiais de "imas-bussola-campo-terra".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/imas-bussola-campo-terra.py
"""
SLUG = "imas-bussola-campo-terra"
SERIE = "3-serie"
TEMA = "Ímãs, bússola e campo magnético da Terra"
CODIGOS = "EM13CNT103FIS/ES · EM13CNT107 · EM13CNT309FIS/ES (3ª série · Integral · 3º tri)"

Q = [
 ("Dois ímãs se aproximam pelos polos norte. Eles:",
  ["se atraem.", "se repelem.", "não interagem.", "trocam de polo.", "perdem o magnetismo."],
  "B", "Polos iguais se repelem."),
 ("Partindo um ímã ao meio, obtemos:",
  ["um polo N e um polo S isolados.", "dois ímãs, cada um com N e S.", "dois pedaços sem magnetismo.", "dois polos N.", "dois polos S."],
  "B", "Polos inseparáveis."),
 ("São atraídos fortemente por um ímã:",
  ["alumínio e cobre.", "ferro e níquel.", "plástico e vidro.", "ouro e prata.", "madeira e papel."],
  "B", "Ferromagnéticos."),
 ("Por fora de um ímã, as linhas de campo magnético:",
  ["saem do polo S e entram no N.", "saem do polo N e entram no S.", "são círculos em volta do ímã.", "não existem.", "saem dos dois polos."],
  "B", "Convenção."),
 ("A agulha de uma bússola:",
  ["é eletrizada.", "é um pequeno ímã que se alinha com o campo magnético.", "aponta sempre para o Sol.", "funciona só de dia.", "é atraída por plástico."],
  "B", "Alinha-se com o campo."),
 ("Perto do polo norte geográfico da Terra existe um polo:",
  ["norte magnético.", "sul magnético.", "elétrico.", "neutro.", "de calor."],
  "B", "Atrai o norte da agulha."),
 ("As auroras polares estão relacionadas:",
  ["à reflexão da luz na neve.", "às partículas do Sol desviadas pelo campo magnético da Terra.", "aos vulcões.", "às marés.", "aos raios."],
  "B", "O campo guia partículas para perto dos polos."),
 ("Desenhe um ímã em barra, suas linhas de campo e três bússolas em volta (uma acima, uma em cada ponta), indicando para onde aponta o norte de cada agulha.",
  None, None,
  "Linhas saindo do N e entrando no S por fora. Bússola acima do meio do ímã: norte da agulha apontando do lado N para o lado S. Na ponta N: agulha apontando para longe do ímã. Na ponta S: agulha apontando para o ímã.\n\n**Critérios:** linhas (40%); cada bússola (20%)."),
 ("Uma pessoa diz que o polo norte da agulha aponta para o polo norte magnético da Terra. Corrija a frase e explique.",
  None, None,
  "O norte da agulha aponta para o norte geográfico, onde está um polo sul magnético. Como polos diferentes se atraem, o norte da agulha é atraído por um sul magnético.\n\n**Critérios:** correção (50%); justificativa com atração de polos diferentes (50%)."),
 ("Cite dois aparelhos do dia a dia que usam ímãs e explique o que o ímã faz em um deles.",
  None, None,
  "Exemplos: alto-falante (ímã e bobina fazem o cone vibrar), motor elétrico (ímã e corrente produzem giro), fecho de porta de geladeira (atração do ímã pelo ferro), bússola (orientação).\n\n**Critérios:** dois exemplos (50%); explicação de um (50%)."),
]

QUADRO = r"""
**Ímã:** polos **N** e **S**, inseparáveis (partir → dois ímãs). Iguais repelem; diferentes atraem.

**Ferromagnéticos:** ferro, níquel, cobalto (atraídos; podem se imantar).

**Campo magnético:** linhas saem do N e entram no S (por fora); mais juntas = campo mais forte. Limalha mostra as linhas.

**Bússola:** pequeno ímã que se alinha com o campo.

**Terra:** grande ímã; polo **sul magnético** perto do **norte geográfico**; polos magnéticos se deslocam; campo desvia partículas do Sol (auroras).

**Usos:** bússola, ímãs de fecho, alto-falantes, motores, geradores, ressonância magnética.
"""
RODAPE = "Cabe em um quadro. Desenhe o ímã com as linhas e algumas bússolas."
