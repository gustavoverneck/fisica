"""
Fonte dos materiais de "fake-news-ciencia".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/fake_news_ciencia.py
Fórmulas: LaTeX entre $...$. Negrito: **texto**. Parágrafos: linha em branco (\n\n).
"""
SLUG = "fake-news-ciencia"
SERIE = "1-serie"
TEMA = "Fake news na ciência"
CODIGOS = "EM13CNT201/ES · EM13CNT208/ES · EM13CNT303/ES (1ª série · Integral e Técnico)"

Q = [
 ("Uma postagem diz: \"Pesquisa comprova que beber água gelada engorda\". Não há nome de pesquisador, de instituição nem link para o estudo. A atitude mais adequada é:",
  ["acreditar, porque a palavra \"pesquisa\" indica que é científico.",
   "compartilhar, para que outras pessoas decidam se é verdade.",
   "desconfiar, porque a postagem não informa quem fez o estudo nem onde foi publicado.",
   "acreditar, se a postagem tiver muitas curtidas.",
   "ignorar qualquer informação sobre saúde."],
  "C", "Sem fonte identificada não há como conferir a evidência. Popularidade e a palavra \"pesquisa\" não são provas."),
 ("Segundo um estudo de 2018 com cerca de 126 mil histórias compartilhadas no Twitter, as notícias falsas:",
  ["se espalharam mais devagar que as verdadeiras.",
   "se espalharam mais longe e mais rápido que as verdadeiras.",
   "foram espalhadas principalmente por robôs.",
   "só se espalharam em temas de política.",
   "não tiveram diferença em relação às verdadeiras."],
  "B", "As falsas foram mais longe e mais rápido em todos os temas, e o principal motivo foram pessoas compartilhando, não robôs."),
 ("O ditado \"um raio nunca cai duas vezes no mesmo lugar\" é:",
  ["verdadeiro, porque o raio descarrega toda a energia do lugar.",
   "falso: estruturas altas, como prédios e para-raios, são atingidas muitas vezes.",
   "verdadeiro apenas em dias de chuva forte.",
   "verdadeiro, segundo os meteorologistas.",
   "impossível de verificar."],
  "B", "Medições mostram que estruturas altas são atingidas repetidamente. O Empire State, em Nova York, recebe em média mais de 20 raios por ano."),
 ("Astronautas flutuam dentro da Estação Espacial, que fica a cerca de 400 km de altura. Isso acontece porque:",
  ["lá não existe gravidade.",
   "a Estação tem ímãs que anulam o peso.",
   "eles estão em queda livre contínua, em órbita, junto com a Estação.",
   "o ar dentro da Estação é mais leve.",
   "a Terra não atrai objetos acima de 100 km."],
  "C", "A 400 km, a gravidade ainda é quase 90% da que sentimos aqui. Astronautas e Estação caem juntos ao redor da Terra, por isso flutuam uns em relação aos outros."),
 ("Em 1998, um estudo com 12 crianças sugeriu uma ligação entre uma vacina e o autismo. Em 2010, a revista retirou o artigo. Isso aconteceu porque:",
  ["o estudo era muito antigo.",
   "outros estudos, maiores, não confirmaram o resultado, e uma investigação mostrou que os dados haviam sido distorcidos.",
   "o autor pediu para retirar.",
   "a revista deixou de existir.",
   "as vacinas foram proibidas."],
  "B", "A ciência se corrige: estudos maiores não confirmaram o resultado e a investigação encontrou fraude. O autor perdeu o registro de médico."),
 ("Qual destas características é um sinal de alerta de que uma mensagem pode ser falsa?",
  ["Indicar o nome do pesquisador e da instituição.",
   "Trazer link para o estudo original.",
   "Pedir com urgência que a mensagem seja repassada para todos os contatos.",
   "Ter sido publicada por um órgão oficial.",
   "Ser confirmada por outros veículos de notícia."],
  "C", "Urgência e pedido para repassar exploram a emoção e dificultam a checagem. As outras alternativas são sinais de confiabilidade."),
 ("Uma manchete diz: \"Estudo com 15 pessoas prova que chocolate emagrece!\". O principal problema dessa manchete é:",
  ["chocolate não pode ser estudado pela ciência.",
   "15 pessoas é uma amostra pequena, e um único estudo não prova nada sozinho.",
   "o estudo deveria ter sido feito com animais.",
   "a manchete deveria estar em inglês.",
   "estudos sobre alimentos nunca são confiáveis."],
  "B", "Amostras pequenas dão resultados ao acaso com facilidade. É preciso que outros estudos, maiores e independentes, confirmem. Em 2015, um jornalista fez de propósito um estudo assim para testar a imprensa, e muitos sites publicaram sem checar."),
 ("Circula a afirmação de que a Muralha da China, com cerca de 6 m de largura, pode ser vista da Lua, que está a $3{,}84 \\times 10^{8}$ m da Terra.\n\na) Calcule a razão entre a largura da Muralha e a distância até a Lua, em notação científica.\n\nb) Um fio de cabelo tem cerca de 0,1 mm ($1 \\times 10^{-4}$ m). A que distância ele teria a mesma razão largura/distância? A afirmação faz sentido?",
  None, None,
  "a) $\\dfrac{6}{3{,}84 \\times 10^{8}} \\approx 1{,}6 \\times 10^{-8}$.\n\nb) $d = \\dfrac{1 \\times 10^{-4}}{1{,}6 \\times 10^{-8}} \\approx 6 \\times 10^{3}$ m, ou 6 km. Ver a Muralha da Lua seria como ver um fio de cabelo a 6 km: a afirmação não faz sentido.\n\n**Critérios:** a) razão em notação científica (40%); b) cálculo da distância (40%) e conclusão justificada (20%)."),
 ("Explique, com suas palavras, por que notícias falsas sobre ciência costumam se espalhar mais rápido que as verdadeiras. Cite dois motivos.",
  None, None,
  "Motivos aceitos: parecem novidade; despertam emoções fortes (medo, surpresa, raiva); têm aparência científica que passa confiança; pedem urgência para repassar; as pessoas compartilham sem checar.\n\n**Critérios:** dois motivos corretos e explicados (50% cada)."),
 ("Você recebe a mensagem: \"Cientistas descobriram que o celular carregando de noite causa queda de cabelo. Repasse!\".\n\na) Use três das perguntas de checagem vistas em aula para analisar essa mensagem.\n\nb) Que atitude você tomaria antes de compartilhar?",
  None, None,
  "a) Três entre: quem disse (nenhum cientista identificado); onde foi publicado (nenhuma fonte); outras fontes confirmam (procurar em sites de checagem); qual é a evidência (nenhum estudo citado, sem explicação física); mexe com a emoção (pede para repassar).\n\nb) Não compartilhar antes de procurar a informação em fontes confiáveis (sites de checagem, universidades, órgãos oficiais).\n\n**Critérios:** a) três perguntas aplicadas à mensagem (20% cada); b) atitude coerente (40%)."),
]

QUADRO = r"""
## FAKE NEWS NA CIÊNCIA

**Fake news científica:** informação falsa feita para parecer ciência, ou pesquisa verdadeira contada de forma distorcida.

## POR QUE SE ESPALHA?

- Aparência científica: jaleco, gráficos, "estudo comprova"
- Emoção: medo, raiva, surpresa
- Novidade: falsas se espalham mais rápido que verdadeiras (estudo de 2018, cerca de 126 mil histórias)

## ANTES DE COMPARTILHAR, PERGUNTE

1. **Quem disse?** É especialista?
2. **Onde foi publicado?** Revista científica, universidade, órgão oficial?
3. **Outras fontes confirmam?** Sites de checagem.
4. **Qual é a evidência?** Quantas pessoas? É um estudo só? Faz sentido fisicamente?
5. **Mexe com a minha emoção?** Urgência e "repasse" são alertas.

## A CIÊNCIA SE CORRIGE

Estudo de 1998 (12 crianças) sobre vacina e autismo: não confirmado por estudos maiores, fraude descoberta, artigo retirado em 2010.

## A FÍSICA CHECA

Muralha da China vista da Lua: $\dfrac{6\ \text{m}}{3{,}84 \times 10^{8}\ \text{m}} \approx 1{,}6 \times 10^{-8}$, como um fio de cabelo visto a 6 km.
"""

RODAPE = "Cabe em um quadro. Copie na ordem: definição, por que se espalha, as 5 perguntas, a ciência se corrige e a Física checa."

FICHA_TITULO = "Ficha da atividade em grupos: agência de checagem"
FICHA = r"""
**Atenção:** as manchetes abaixo foram **inventadas para este exercício**. Algumas imitam o jeito de fake news de propósito.

Para cada manchete, use as 5 perguntas (quem disse, onde foi publicado, outras fontes confirmam, qual é a evidência, mexe com a emoção) e dê um selo: **confiável**, **enganosa** ou **falsa**. Justifique com pelo menos dois critérios.

1. "URGENTE: médico revela que tomar banho gelado cura gripe em 1 hora. Os laboratórios não querem que você saiba!"
2. "Universidade federal publica estudo com 3 mil estudantes: dormir menos de 6 horas piora o desempenho em provas."
3. "Estudo com 8 pessoas mostra que ouvir música clássica aumenta a inteligência em 50%."
4. "Instituto de meteorologia alerta: previsão de chuva forte no litoral do ES neste fim de semana."
5. "Cientistas comprovam: a Lua vai parar de girar em 2030. Compartilhe antes que apaguem!"
6. "Influenciador com 2 milhões de seguidores garante: a Terra é plana e as fotos do espaço são montagens."

**Pergunta final para a turma:** qual sinal de alerta apareceu mais vezes?
"""

FICHA_GABARITO = r"""
1. **Falsa.** Médico sem nome, promessa milagrosa, tom de conspiração ("não querem que você saiba"), nenhuma evidência.
2. **Confiável** (conferir). Instituição identificada e amostra grande. Ainda assim, vale procurar o estudo original.
3. **Enganosa.** Amostra muito pequena (8 pessoas) e número exagerado; um estudo só não prova.
4. **Confiável.** Órgão oficial e informação verificável no site do instituto.
5. **Falsa.** Urgência, pedido para compartilhar e afirmação sem sentido físico e sem fonte.
6. **Falsa.** Seguidores não são evidência. A Terra é esférica: a sombra dela na Lua, nos eclipses, é sempre redonda; navios somem no horizonte a partir do casco; há voltas ao mundo e fotos de várias agências espaciais.
"""
