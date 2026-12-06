"""
Fonte dos materiais de "ciencia-construcao-humana".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/ciencia_construcao_humana.py
Fórmulas: LaTeX entre $...$. Negrito: **texto**. Parágrafos: linha em branco (\n\n).
"""
SLUG = "ciencia-construcao-humana"
SERIE = "1-serie"
TEMA = "A ciência como construção humana"
CODIGOS = "EM13CNT201/ES · EM13CNT208/ES · EM13CNT303/ES (1ª série · Integral e Técnico)"

Q = [
 ("Qual afirmação descreve melhor a ciência?",
  ["Um conjunto de verdades definitivas, que nunca mudam.",
   "Um conhecimento construído por pessoas, baseado em evidências, que pode ser revisto.",
   "A opinião dos cientistas mais famosos.",
   "Um conhecimento produzido apenas em laboratórios da Europa.",
   "Um conjunto de crenças que não podem ser testadas."],
  "B", "A ciência é construída coletivamente, apoiada em evidências, e pode ser revista quando surgem evidências novas."),
 ("Em 2006, os astrônomos reclassificaram Plutão como planeta anão. Esse episódio mostra que:",
  ["a ciência não é confiável, porque os astrônomos erraram.",
   "Plutão diminuiu de tamanho desde 1930.",
   "novas evidências e novas definições podem mudar uma classificação científica.",
   "a decisão foi uma opinião, sem nenhum critério.",
   "Plutão deixou de existir."],
  "C", "A descoberta de muitos corpos parecidos além de Netuno levou a uma definição precisa de planeta, que Plutão não cumpre. Revisar com base em evidências é a ciência funcionando."),
 ("Na linguagem científica, a palavra \"teoria\" significa:",
  ["um palpite sem nenhuma prova.",
   "uma explicação ampla, testada muitas vezes e apoiada por muitas evidências.",
   "uma ideia que ainda não foi testada.",
   "uma lei que nunca poderá mudar.",
   "a opinião pessoal de um cientista."],
  "B", "No dia a dia, teoria é palpite. Na ciência, é uma explicação bem testada, como a teoria da gravitação."),
 ("Por volta de 240 a.C., Eratóstenes estimou o tamanho da Terra comparando as sombras do Sol em duas cidades do Egito. Para isso, ele usou:",
  ["um telescópio.", "observações e raciocínio matemático.", "uma viagem ao redor da Terra.", "imagens de satélite.", "uma revelação religiosa."],
  "B", "O telescópio só seria usado na astronomia a partir de 1609. Eratóstenes usou medidas de sombras e geometria."),
 ("A primeira imagem de um buraco negro, divulgada em 2019, foi obtida por mais de 200 pesquisadores, usando radiotelescópios em vários continentes. Esse fato ilustra principalmente que:",
  ["a ciência atual é um trabalho coletivo e internacional.",
   "grandes descobertas são feitas por gênios isolados.",
   "só um país produz ciência de qualidade.",
   "a ciência não depende de tecnologia.",
   "imagens científicas são sempre montagens."],
  "A", "O resultado só foi possível com a colaboração de muitas equipes e instrumentos espalhados pelo planeta."),
 ("Um missionário francês registrou, em 1614, que os Tupinambá, no Maranhão, relacionavam as marés às fases da Lua. Sobre esse conhecimento, é correto afirmar que:",
  ["não tem valor, porque não foi produzido por cientistas europeus.",
   "resultou da observação cuidadosa e repetida da natureza, ao longo de gerações.",
   "foi copiado da obra de Isaac Newton.",
   "é apenas uma superstição sem relação com a realidade.",
   "contradiz o que a Física sabe hoje sobre as marés."],
  "B", "É conhecimento baseado em observação sistemática. A relação entre a Lua e as marés é confirmada pela Física, e a obra de Newton é de 1687, depois desse registro."),
 ("Uma notícia afirma que um único estudo, feito com 10 pessoas, mostrou que um alimento cura uma doença. Qual é a atitude mais adequada diante dessa notícia?",
  ["Acreditar e compartilhar com todos os conhecidos.",
   "Desconfiar de toda e qualquer pesquisa científica.",
   "Esperar que outros estudos, maiores e independentes, confirmem ou não o resultado.",
   "Acreditar, porque foi publicado na internet.",
   "Acreditar, se o autor for famoso nas redes sociais."],
  "C", "Um estudo pequeno e isolado é um começo, não uma conclusão. A confiança vem da repetição por outras equipes e de amostras maiores."),
 ("Marie Curie descobriu, com Pierre Curie, os elementos polônio e rádio (1898), partindo da radioatividade observada por Henri Becquerel. Recebeu dois prêmios Nobel, em Física (1903) e em Química (1911), numa época em que poucas mulheres podiam estudar ciências.\n\nExplique por que a trajetória de Marie Curie mostra a ciência como uma construção humana e coletiva. Cite pelo menos dois argumentos do texto.",
  None, None,
  "Resposta esperada: o trabalho dela partiu de uma descoberta anterior (a de Becquerel); foi feito em parceria (com Pierre Curie); e aconteceu num contexto social que dificultava a participação de mulheres, o que mostra que a ciência é feita por pessoas, em sociedades reais.\n\n**Critérios:** cita dois argumentos do texto (60%); relaciona os argumentos à ideia de construção coletiva e humana (40%)."),
 ("Em 1675, Isaac Newton escreveu numa carta: \"Se vi mais longe, foi por estar sobre os ombros de gigantes\".\n\na) Explique o que Newton quis dizer.\n\nb) Dê um exemplo, visto em aula, de cientista ou povo que se apoiou no trabalho de outros.",
  None, None,
  "a) Que suas descobertas só foram possíveis porque ele usou o conhecimento produzido antes por outras pessoas.\n\nb) Exemplos aceitos: Newton apoiado em Copérnico, Kepler e Galileu; Marie Curie partindo do trabalho de Becquerel; a equipe do buraco negro reunindo telescópios de vários países; qualquer exemplo coerente da linha do tempo.\n\n**Critérios:** a) ideia de conhecimento acumulado (50%); b) exemplo correto e explicado (50%)."),
 ("Um colega diz: \"A gravitação é só uma teoria, então pode ser que não seja verdade\".\n\na) Qual é o erro no raciocínio desse colega?\n\nb) Cite duas formas pelas quais a ciência verifica se uma explicação é confiável.",
  None, None,
  "a) Ele usa \"teoria\" no sentido do dia a dia (palpite). Na ciência, teoria é uma explicação ampla, testada muitas vezes e apoiada por muitas evidências.\n\nb) Duas entre: testes com observações e medidas; repetição por equipes independentes; revisão por pares antes da publicação; previsões que se confirmam.\n\n**Critérios:** a) distinguir os dois sentidos de teoria (50%); b) duas formas corretas (25% cada)."),
]

QUADRO = r"""
## A CIÊNCIA COMO CONSTRUÇÃO HUMANA

**Ciência:** forma de conhecer o mundo baseada em **evidências**, feita por **pessoas**, de forma **coletiva** e **revisável**.

## COMO FUNCIONA (ciclo)

Pergunta → Hipótese → Previsão → Teste → Conclusão → Crítica e revisão → (nova pergunta)

Uma ideia só vale se puder ser **testada**.

## TRÊS CARACTERÍSTICAS

- **Coletiva:** cada pessoa se apoia em outras. Ex.: imagem do buraco negro (2019), mais de 200 pesquisadores.
- **Revisável:** novas evidências mudam o que sabemos. Ex.: Plutão vira planeta anão (2006).
- **Diversa:** muitos povos contribuíram. Ex.: Babilônia, Índia (o zero), Ibn al-Haytham, Tupinambá, Marie Curie, César Lattes.

## TEORIA ≠ PALPITE

No dia a dia, teoria é palpite. Na ciência, é uma **explicação testada muitas vezes e apoiada por muitas evidências**.

## POR QUE CONFIAR?

Evidências · repetição por outras equipes · revisão por pares · honestidade sobre o que ainda não se sabe.
"""

FICHA_TITULO = "Ficha da atividade em grupos"
FICHA = r"""
**Evento sorteado:** ..................................................................

Leiam o cartão do seu evento e respondam em grupo. Depois, apresentem em 1 minuto.

1. Onde e quando aconteceu?
2. Que pergunta essas pessoas tentavam responder?
3. Que evidências usaram?
4. Em quem se apoiaram, e quem continuou o trabalho?

## Cartões dos eventos (recortar)

- **Osso de Ishango (c. 20 000 anos atrás, África Central):** osso com riscos organizados em grupos, que pode ser um dos registros de contagem mais antigos conhecidos.
- **Astrônomos babilônios (c. 1800 a.C., atual Iraque):** registraram o céu por séculos em tábuas de argila e calculavam em base 60, origem dos 60 minutos da hora.
- **Eratóstenes (c. 240 a.C., Alexandria, Egito):** comparou as sombras do Sol em duas cidades e calculou o tamanho da Terra.
- **Brahmagupta (628, Índia):** escreveu regras para fazer contas com o zero como número.
- **Ibn al-Haytham (c. 1011 a 1021, Cairo, Egito):** no Livro de Óptica, mostrou que a luz vai dos objetos aos olhos e defendeu testar ideias com experimentos.
- **Os Tupinambá (registro de 1614, Maranhão):** relacionavam as marés às fases da Lua, a partir de gerações de observação.
- **Isaac Newton (1687, Inglaterra):** reuniu as ideias de Copérnico, Kepler e Galileu numa lei que vale para o céu e a Terra.
- **Marie e Pierre Curie (1898, Paris):** descobriram o polônio e o rádio, partindo da radioatividade observada por Becquerel.
- **César Lattes (1947, Bristol e monte Chacaltaya, Bolívia):** físico brasileiro que participou da descoberta do méson pi, com raios cósmicos registrados nos Andes, e ajudou a fundar o CBPF.
- **Event Horizon Telescope (2019):** mais de 200 pesquisadores combinaram radiotelescópios em vários continentes e obtiveram a primeira imagem de um buraco negro.

**Pergunta final para a turma:** o que todos esses casos têm em comum?
"""

RODAPE = "Cabe em um quadro. Copie na ordem: definição, ciclo, três características, teoria e confiança."
