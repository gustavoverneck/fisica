# Guia para IAs e colaboradores

Este é o guia principal do repositório `fisica`. Os arquivos `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md` e `.cursor/rules/` apenas apontam para cá. Vale para qualquer assistente de IA (Claude, ChatGPT/Codex, Gemini, Copilot, Cursor e outros) e para pessoas. Leia este arquivo inteiro antes de criar ou mudar qualquer coisa, e consulte os arquivos de `docs/ia/` indicados em cada etapa.

## O projeto

Site de aulas de Física do ensino médio do **professor Gustavo**, da **EEEFM Jesus Cristo Rei** (rede estadual do Espírito Santo), publicado no GitHub Pages: https://gustavoverneck.github.io/fisica/

- **Público:** alunos de 1ª, 2ª e 3ª série (14 a 18 anos), em escola pública. Muitos usam só o celular.
- **Uso em sala:** o professor projeta as aulas com projetor comum, às vezes sem internet.
- **Currículo:** Orientações Curriculares ES 2026 (SEDU-ES). Veja `docs/ia/06-curriculo.md`.
- **Ensino superior:** a área `superior/` deduz passo a passo as equações da graduação e deve virar um livro no futuro. Siga `docs/ia/09-superior.md`; as regras de site estático, tudo local, direitos autorais e física correta valem igual.
- **Idioma:** tudo em **português do Brasil**: textos, nomes de arquivos de conteúdo, comentários de código e mensagens de commit.

## Regras que nunca mudam

1. **Site estático puro:** HTML, CSS e JavaScript sem frameworks, sem build e sem instalação. Uma aula deve abrir com dois cliques no arquivo, até de um pendrive.
2. **Tudo local:** nada de CDN, fontes ou scripts da internet nas páginas. KaTeX e fontes ficam em `assets/`. O teste reprova qualquer pedido externo.
3. **Três telas:** cada aula precisa funcionar no projetor (1280×720), no computador e no celular (390 px de largura). Todo slide precisa caber na tela do projetor sem rolar.
4. **Direitos autorais:** o repositório é público. Não copie textos, figuras, exercícios ou questões de livros, apostilas ou sites. O livro de referência do professor (Ramalho, Nicolau e Toledo, *Os Fundamentos da Física*) serve só para conferir conteúdo e nível. Escreva tudo com palavras próprias e desenhe as próprias ilustrações.
5. **Nada de fotos de pessoas reais** nas aulas, nem de personalidades históricas. Use ilustrações de objetos e situações.
6. **Nada de dados de alunos:** nenhum nome, nota ou informação pessoal em lugar nenhum do repositório.
7. **Fatos conferidos:** datas, números e nomes históricos devem ser verificados em fonte confiável antes de publicar. Em dúvida, escreva de forma mais geral ou deixe de fora.
8. **Física correta:** confira toda conta (rode o cálculo, não faça de cabeça), use unidades em todas as grandezas e vírgula decimal (`3,0 × 10^8`).
9. **Sempre visual e interativa (pedido do professor):** toda aula tem ilustrações, animações e mecanismos que melhorem o aprendizado. Cada conceito ganha pelo menos uma representação visual (figura SVG com setas e rótulos, animação em passos ou simulação), e a aula usa os recursos interativos disponíveis (previsão, perguntas com retorno, fragmentos, exemplos resolvidos em passos). Slide só com texto é exceção, quando nenhum desenho ajudaria. Toda figura segue as regras de cópia, de acessibilidade e de conteúdo correto.

## Padrões pedidos pelo professor

Condensam os pedidos feitos ao longo do projeto. Valem para tudo o que for criado ou alterado.

**Visual e animações**
- Toda definição tem uma demonstração visual, não só uma frase: a projeção de um vetor, as partículas de uma reação, a área sob um gráfico. Use setas, marcações (ângulos, tracejados, rótulos) e, quando ajudar, controles para o aluno mexer.
- Todo exemplo resolvido começa com um desenho da situação.
- As animações precisam parecer naturais e coerentes com o fenômeno (um disco de medidor gira mais rápido com mais potência, por exemplo). Nada de pulos, piscadas ou números tremendo: leituras com largura fixa, atualizadas só quando mudam.
- Textos coloridos dentro dos SVG devem aparecer com a própria cor; o CSS geral não pode sobrescrever o `fill` deles.

**Conteúdo**
- Todo tema mostra para que serve: aplicação, motivação ou problema real. Se a motivação não estiver clara, não publique; proponha ao professor primeiro.
- Confira a aplicabilidade dos exemplos: a situação precisa ser real e o modelo precisa valer nela.
- Nada de placeholders. Guia ou roteiro do professor, quadro e listas saem completos. O quadro para o caderno precisa bastar para estudar sem os slides: definições, fórmulas, desenho, exemplo resolvido, erros comuns e aplicações. Quando o tema permitir, inclua uma atividade experimental investigativa.
- Quando o pedido for "todos", faça o escopo inteiro e confira item por item antes de dizer que acabou.

**Materiais impressos**
- O cabeçalho das listas é geral, para qualquer escola e professor: Escola, Professor(a), Disciplina, Turma, Aluno(a), Data e Nota, em branco. Não traz nome de escola nem de professor, nem "Nº". Os códigos de habilidade não aparecem na lista; ficam no material do professor.
- O título da atividade cabe em uma linha.

**Site e navegação**
- O site público mostra só o nome do professor, sem o nome da escola, e sem etiquetas desnecessárias no topo.
- As escolhas são fáceis: cartões em grade, uma cor por tema ou área e o cartão inteiro clicável, não só o botão.
- O que ainda está em construção não ganha link público.
- Todo link para arquivo comum ou PDF leva `?v=N`. Depois de regerar materiais ou mudar CSS e JS, rode `ferramentas/atualizar_versao.py`, para o aluno não ver uma versão antiga guardada no navegador.
- Depois de mudar algo visual, confira nas capturas de tela (projetor e celular) antes de publicar.

## Estrutura

```
index.html                    página inicial: abas Aulas, Materiais e Banco de questões, por série
superior/                     ensino superior: derivações passo a passo (index.html, fontes/<área>/<id>.md, páginas geradas, livro)
aulas/
  modelo-de-aula.html         modelo comentado para copiar
  1-serie/ 2-serie/ 3-serie/  as aulas (um arquivo .html por tema)
atividades/<serie>/           PDFs dos materiais (lista, gabarito, quadro, fichas)
materiais/fontes/             fonte editável dos materiais (.py) e versão em Markdown (.md)
assets/
  css/aula.css                visual de todas as aulas (estilo "pôster")
  css/site.css                visual da página inicial
  js/aula.js                  motor dos slides, perguntas e LaTeX
  js/sims/                    simulações e componentes reutilizáveis
  img/ilustracoes/            ilustrações SVG no estilo do site
  data/conteudos.js           lista de séries, unidades, tópicos e materiais da página inicial
  fonts/  vendor/katex/       fontes Archivo e KaTeX (locais)
ferramentas/
  testar_aula.py              teste automático das aulas
  gerar_materiais.py          gera os PDFs a partir de materiais/fontes/
  atualizar_versao.py         aumenta o ?v= dos links (evita cache antigo)
  registrar_topico.py         liga aula e PDFs a um tópico da página inicial
  montar_aula.py              monta o HTML de uma aula a partir de aulas/fontes/<slug>.py
  montar_superior.py          gera as páginas do ensino superior e o rascunho do livro
  testar_superior.py          teste das páginas do ensino superior
docs/ia/                      guias detalhados (leia conforme a tarefa)
```

## Pipeline para criar uma aula nova

Siga as etapas em ordem. O detalhe de cada uma está em `docs/ia/04-pipeline-aula.md`.

1. **Localizar o tema:** ache o tópico em `assets/data/conteudos.js` e a abordagem planejada em `docs/ia/planejamento-por-topico.md`. Pegue os códigos de habilidade em `docs/ia/06-curriculo.md` (nunca invente códigos).
2. **Planejar e dimensionar:** objetivo, fenômeno de abertura, concepções alternativas a enfrentar e a simulação ou ilustração principal. Estime quantos períodos de 50 minutos são necessários e confira a cobertura do currículo; escolha partes ou uma sequência longa com pausas (`docs/ia/01-didatica.md`, seção "Dimensionar").
3. **Escrever os slides:** descreva a aula em `aulas/fontes/<slug>.py` e rode `python3 ferramentas/montar_aula.py aulas/fontes/<slug>.py` (ou copie `aulas/modelo-de-aula.html` e escreva o HTML à mão). Use o roteiro por período e indique a duração total, as partes e as pausas; use os componentes de `docs/ia/03-componentes.md`.
4. **Ilustrar:** desenhe as figuras em SVG no estilo do site (`docs/ia/02-identidade-visual.md`).
5. **Produzir os materiais:** lista de exercícios, gabarito, conteúdo de quadro e, se houver atividade em grupo, a ficha (`docs/ia/05-materiais.md`).
6. **Testar:** `python3 ferramentas/testar_aula.py aulas/<serie>/<slug>.html --fotos /tmp/fotos` e olhe as capturas. Só siga com "RESULTADO: tudo certo" e com duração total planejada e indicada.
7. **Revisar:** passe pela lista de `docs/ia/08-checklist-revisao.md` e registre as fontes de verificação em `docs/ia/fontes-<unidade>.md`.
8. **Publicar:** `python3 ferramentas/registrar_topico.py "<tópico>" <slug> <serie>`, depois `python3 ferramentas/atualizar_versao.py` e o commit (`docs/ia/07-publicacao.md`).

## Duração e extensão dos temas

Um tópico não precisa caber em um único período de 50 minutos. Estime o tempo para observar, discutir, formalizar e praticar; não corte conceitos ou reduza a fonte para atingir uma quantidade fixa de slides. Escolha entre uma sequência mais longa com pausas sugeridas e partes explicitamente identificadas quando houver objetivos ou pré-requisitos distintos. A decisão deve aparecer na capa, no planejamento e no material de quadro. O professor decide o ritmo e onde interromper. Cada slide continua obrigado a caber no projetor. Veja `01-didatica.md` e `04-pipeline-aula.md`.

## Guias detalhados

| Arquivo | Quando ler |
| --- | --- |
| `docs/ia/01-didatica.md` | Antes de planejar qualquer aula |
| `docs/ia/02-identidade-visual.md` | Antes de desenhar, mudar cores ou criar ilustrações |
| `docs/ia/03-componentes.md` | Ao escrever slides e simulações |
| `docs/ia/04-pipeline-aula.md` | Passo a passo completo de uma aula |
| `docs/ia/05-materiais.md` | Ao fazer listas, gabaritos, quadro e fichas |
| `docs/ia/06-curriculo.md` | Para códigos de habilidade e ordem dos conteúdos |
| `docs/ia/07-publicacao.md` | Antes de publicar (cache, versões, commit) |
| `docs/ia/08-checklist-revisao.md` | Antes de dar uma tarefa por concluída |
| `docs/ia/planejamento-por-topico.md` | Abordagem, erros comuns e visual de cada tópico |
| `docs/ia/09-superior.md` | Ensino superior: catálogo, como escrever uma derivação e o livro |

## Como trabalhar com o professor

- Mostre o resultado, não o processo. Ao terminar, diga em poucas linhas o que foi feito e onde está.
- Peça confirmação antes de mudar a estrutura do site, o visual geral ou a ordem dos conteúdos.
- Quando uma escolha for pedagógica e não óbvia, proponha e explique em uma frase.
- Com o professor, a conversa pode ser técnica; os slides e materiais são para alunos do ensino médio.
