"""
Fonte dos materiais de "origem-vida-terra-universo".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/origem_vida_terra_universo.py
Fórmulas: LaTeX entre $...$. Negrito: **texto**. Parágrafos: linha em branco (\n\n).
"""
SLUG = "origem-vida-terra-universo"
SERIE = "1-serie"
TEMA = "Origem da Vida, da Terra e do Universo"
CODIGOS = "EM13CNT201/ES · EM13CNT208/ES · EM13CNT303/ES (1ª série · Integral e Técnico)"

Q = [
 ("Os iorubás contam que o orixá Obatalá fez surgir a terra firme sobre as águas, em Ilé-Ifẹ̀. Os Guarani Mbyá contam que Ñamandu, o Pai Primeiro, criou a palavra antes da Terra. Sobre essas narrativas de origem, é correto afirmar que:",
  ["são hipóteses científicas que já foram refutadas.",
   "são formas de conhecimento que dão sentido ao mundo e transmitem valores entre gerações.",
   "não têm nenhum valor para a sociedade atual.",
   "foram criadas para substituir a ciência.",
   "são iguais em todos os povos do mundo."],
  "B", "Narrativas de origem dão sentido ao mundo, ensinam valores e fortalecem a identidade de um povo. Respondem a perguntas diferentes das que a ciência investiga."),
 ("Qual das frases abaixo é uma hipótese científica?",
  ["O mundo foi criado por forças que jamais poderão ser observadas.",
   "Se a Terra tem bilhões de anos, as rochas mais antigas devem mostrar, pela radioatividade, idades de bilhões de anos.",
   "A Terra sempre existiu exatamente como é hoje.",
   "Não vale a pena investigar a origem do Universo.",
   "Cada pessoa pode ter a sua própria verdade sobre a idade da Terra."],
  "B", "Só a alternativa B faz uma previsão que pode ser conferida com medidas, e que poderia ter dado errado."),
 ("Em 1929, Edwin Hubble mediu que as galáxias distantes se afastam de nós, e mais rápido quanto mais longe estão. Essa observação é uma evidência de que:",
  ["a Terra está no centro do Universo.",
   "o Universo está em expansão.",
   "as galáxias estão caindo umas sobre as outras.",
   "o Universo é estático.",
   "as estrelas são eternas."],
  "B", "Se o espaço se expande, todas as galáxias se afastam de todas, e as mais distantes se afastam mais rápido. Ninguém está no centro."),
 ("Sobre o Big Bang, é correto afirmar que:",
  ["foi a explosão de uma bomba num ponto do espaço vazio.",
   "é o começo quente e denso de um Universo que se expande desde então.",
   "é o nome da formação do Sol.",
   "foi o choque entre duas galáxias.",
   "é a previsão de como o Universo vai acabar."],
  "B", "O Big Bang não foi uma explosão num ponto: o próprio espaço se expande a partir de um estado muito quente e denso, há cerca de 13,8 bilhões de anos."),
 ("Em 1965, Penzias e Wilson captaram uma radiação de micro-ondas vinda de todas as direções do céu, a radiação cósmica de fundo. Essa descoberta foi importante porque:",
  ["provou que a Terra é o centro do Universo.",
   "era prevista pelo modelo do Big Bang, mas não pelo modelo do estado estacionário.",
   "mostrou que o Universo não está em expansão.",
   "era um defeito da antena, sem significado.",
   "confirmou o modelo do estado estacionário."],
  "B", "Dois modelos competiam. A radiação cósmica de fundo era uma previsão do Big Bang, e sua descoberta fez a maioria dos cientistas abandonar o estado estacionário."),
 ("A idade da Terra, de cerca de 4,5 bilhões de anos, foi determinada principalmente:",
  ["contando as gerações descritas em documentos antigos.",
   "pela radioatividade de rochas e meteoritos, que funciona como um relógio.",
   "medindo a temperatura atual do Sol.",
   "pela altura das montanhas.",
   "por fotografias feitas do espaço."],
  "B", "Átomos radioativos se transformam em outros num ritmo conhecido. Medindo as quantidades de cada um, calcula-se há quanto tempo a rocha se formou. Em 1956, Clair Patterson aplicou esse método a meteoritos."),
 ("No experimento de Pasteur (1859 a 1862), um caldo fervido num frasco de pescoço curvo continuou limpo, mesmo com o ar entrando. Quando o pescoço foi quebrado, o caldo estragou. A conclusão foi que:",
  ["os micróbios surgem sozinhos do caldo.",
   "o ar impede o surgimento da vida.",
   "os micróbios vêm do ar, trazidos com a poeira, e não surgem sozinhos do caldo.",
   "o caldo fervido não pode estragar nunca.",
   "o formato do frasco cria micróbios."],
  "C", "A curva do pescoço segura a poeira com micróbios. Sem ela, o caldo estraga: os micróbios vêm de outros seres vivos. Vida vem de vida."),
 ("No calendário cósmico, toda a história do Universo (cerca de 13,8 bilhões de anos) é comprimida em um ano de 365 dias.\n\na) Quantos anos reais corresponde, aproximadamente, a 1 dia desse calendário? Escreva em notação científica.\n\nb) Os dinossauros desapareceram há cerca de 66 milhões de anos. Quantos dias antes do fim do ano isso aparece no calendário? Em que dia do ano cai?",
  None, None,
  "a) $\\dfrac{1{,}38 \\times 10^{10}}{365} \\approx 3{,}8 \\times 10^{7}$ anos, ou seja, cerca de 38 milhões de anos por dia.\n\nb) $\\dfrac{6{,}6 \\times 10^{7}}{3{,}8 \\times 10^{7}} \\approx 1{,}7$ dia antes do fim do ano: cai em 30 de dezembro.\n\n**Critérios:** a) divisão correta e notação científica (50%); b) razão correta (30%) e data coerente, 30 de dezembro (20%)."),
 ("Em 1668, o italiano Francesco Redi colocou pedaços de carne em frascos. Alguns ficaram abertos; outros foram cobertos com gaze, que deixa o ar passar, mas não as moscas. Apareceram larvas só na carne dos frascos abertos.\n\na) Por que Redi usou frascos abertos e frascos cobertos, em vez de um só tipo?\n\nb) Que conclusão o resultado permite tirar sobre a origem das larvas?",
  None, None,
  "a) Para comparar: a única diferença entre os frascos era o acesso das moscas. Assim, qualquer diferença no resultado se deve a esse fator (frasco de controle).\n\nb) As larvas não surgem sozinhas da carne: vêm de ovos postos pelas moscas.\n\n**Critérios:** a) ideia de comparação ou controle (50%); b) conclusão de que as larvas vêm de moscas (50%)."),
 ("a) Cite duas diferenças entre uma narrativa de origem (como a dos iorubás ou a dos Guarani Mbyá) e um modelo científico (como o Big Bang).\n\nb) Por que é importante conhecer e respeitar as narrativas de origem de diferentes povos?",
  None, None,
  "a) Duas entre: a narrativa responde ao sentido do mundo, o modelo responde a como e quando ele se formou; a narrativa vem da tradição, o modelo vem de observações e medidas; a narrativa é preservada entre gerações, o modelo muda com novas evidências; o modelo precisa fazer previsões testáveis.\n\nb) Elas fazem parte da cultura e da identidade dos povos, inclusive de povos que vivem no Brasil e no Espírito Santo; conhecê-las combate o preconceito e mostra que há diferentes formas de conhecimento.\n\n**Critérios:** a) duas diferenças corretas (25% cada); b) argumento coerente sobre cultura, identidade ou respeito (50%)."),
]

QUADRO = r"""
## DE ONDE VIEMOS?

**Narrativas de origem** (iorubá, Guarani Mbyá e de muitos povos): dão sentido ao mundo, vêm da tradição, são preservadas entre gerações.

**Modelos científicos:** explicam como e quando o mundo se formou, vêm de observações e medidas, mudam com novas evidências. Uma hipótese científica precisa fazer **previsões testáveis**.

## UNIVERSO · cerca de 13,8 bilhões de anos

- O Universo está em **expansão** (o espaço se estica, como um balão).
- Big Bang: começo quente e denso, **não** uma explosão num ponto.
- Evidências: galáxias se afastando (Hubble, 1929) e radiação cósmica de fundo (1965).

## TERRA · cerca de 4,5 bilhões de anos

- Formou-se de um **disco de gás e poeira** em volta do Sol jovem.
- Idade medida pela **radioatividade** de rochas e meteoritos.

## VIDA

- **Vida vem de vida:** Redi (1668) e Pasteur (1859 a 1862) derrubaram a geração espontânea.
- Fósseis mais antigos: cerca de 3,5 bilhões de anos.
- A origem da primeira vida ainda é **pergunta em aberto**.

## CALENDÁRIO CÓSMICO (Universo = 1 ano)

Big Bang: 1º jan · Terra: início de set · vida: fim de set · dinossauros extintos: 30 dez · seres humanos: 31 dez, 23h48
"""

RODAPE = "Cabe em um quadro. Copie na ordem: narrativas e modelos, Universo, Terra, Vida e o calendário."

FICHA_TITULO = "Ficha da atividade em grupos: narrativas e modelos"
FICHA = r"""
**Cartões recebidos:** ..................................................................

Cada grupo recebe **dois cartões**: uma narrativa de origem e um modelo científico. Preencham para cada cartão e, no fim, comparem com a turma.

1. Que pergunta essa explicação responde?
2. De onde vem esse conhecimento?
3. Como ele é transmitido ou testado?
4. Ele pode mudar? Por quê?

## Cartões (recortar)

- **Narrativa iorubá:** com a permissão de Olodumare, o orixá Obatalá desce do céu sobre as águas e faz surgir a terra firme em Ilé-Ifẹ̀, onde o mundo começa. Em algumas versões, quem cria a terra é Odudua. Tradição da África Ocidental, presente no Brasil pelo candomblé.
- **Narrativa Guarani Mbyá:** Ñamandu, o Pai Primeiro, surge por si mesmo no meio da escuridão original e, antes da Terra, cria a palavra. Povo que vive no Brasil (inclusive em Aracruz, ES), no Paraguai e na Argentina.
- **Modelo do Big Bang:** o Universo começou quente e denso há cerca de 13,8 bilhões de anos e se expande desde então. Evidências: galáxias se afastando e radiação cósmica de fundo.
- **Formação da Terra:** a Terra se formou há cerca de 4,5 bilhões de anos, num disco de gás e poeira em volta do Sol jovem. A idade é medida pela radioatividade de rochas e meteoritos.
- **Vida vem de vida:** os experimentos de Redi (1668) e Pasteur (1859 a 1862) mostraram que larvas e micróbios não surgem sozinhos, mas de outros seres vivos.
- **A primeira vida:** fósseis de micróbios de cerca de 3,5 bilhões de anos e experimentos como o de Miller e Urey (1953) dão pistas, mas a origem da primeira vida ainda é investigada.

**Pergunta final para a turma:** o que as narrativas e os modelos científicos têm de diferente, e o que têm em comum?
"""
