# 01 · Didática

Cada aula parte de um fenômeno que a turma tenta prever, e só depois chega à fórmula. A matemática fecha a ideia, não a abre.

## Roteiro de uma aula de 50 minutos

| Etapa | Tempo | O que acontece | Slide típico |
| --- | --- | --- | --- |
| 1. Fenômeno ou pergunta-gatilho | 3 min | Situação real, de preferência do cotidiano capixaba, que gera dúvida | Capa + pergunta |
| 2. Previsão da turma | 5 min | Cada aluno aposta antes de ver (dedos ou cartões A/B/C/D) | Previsão (`.quiz` sem botão de revelar) |
| 3. Observação | 10 min | Simulação, demonstração ou vídeo curto que confirma ou derruba a previsão | Simulação |
| 4. Explicação e conceito | 10 min | O porquê, em palavras e desenho, antes de qualquer equação | Conceito, "Muita gente pensa que…" |
| 5. Formalização | 7 min | A fórmula aparece como resumo do que já foi visto, cada símbolo ligado à imagem | Conceito com fórmula |
| 6. Exemplo resolvido | 8 min | Passo a passo revelado por partes, unidade em cada linha | Exemplo resolvido |
| 7. Pergunta conceitual | 5 min | Votação, conversa em duplas e nova votação (instrução por pares) | Pergunta para a turma |
| 8. Síntese | 2 min | Uma frase e um desenho para o caderno | Síntese |

Um período de 50 min tem em geral de 8 a 13 slides; essa faixa é uma referência de planejamento, não um limite para o tópico inteiro. Não é preciso usar todas as etapas em toda aula: aulas de História da Ciência, por exemplo, trocam a simulação por uma linha do tempo e uma atividade em grupo.

## Dimensionar: uma aula ou mais?

Antes de escrever, e de novo antes de publicar, estime quantos períodos o tema exige e confira se está **completo**.

**Pode exigir mais de um período se** qualquer um destes for verdade:

- a soma dos tempos abaixo passa de 50 minutos;
- tem mais de 13 slides;
- apresenta mais de **duas ideias novas com fórmula** (por exemplo: 1ª e 2ª leis de Newton já são duas; a 3ª lei vai para outra aula);
- precisa de mais de uma simulação longa ou de uma simulação e uma atividade em grupo.

| Tipo de slide | Tempo de referência |
| --- | --- |
| Capa | 1 min |
| Previsão, "muita gente pensa que", conceito simples | 3 a 5 min |
| Simulação ou demonstração | 8 a 10 min |
| Exemplo resolvido | 6 a 8 min |
| Pergunta para a turma (votar, discutir, votar de novo) | 5 min |
| Atividade em grupo | 15 min |
| Síntese | 2 min |

`ferramentas/testar_aula.py` mostra uma estimativa de duração: entre 51 e 60 minutos é aviso (corte um slide ou confira); acima de 60 minutos, ou mais de 14 slides, o teste exige planejamento explícito de vários períodos, partes ou pausas. Em HTML único, declare `data-duracao-min="100" data-periodos="2"` em `.deck`, com índice `.partes` e slides `.pausa` entre blocos. A estimativa por tipo de slide é uma referência automática, não uma medida do tempo real da turma.

**Está completo se** cobre todos os objetos de conhecimento do currículo para o tópico (`06-curriculo.md`) e tudo o que está na linha do tópico em `planejamento-por-topico.md`. O que ficar de fora precisa ter destino: outra aula (diga qual) ou os materiais. Anote a cobertura num comentário no topo do HTML da aula.

**Quando dividir:** cada parte deve ter objetivos e retomada, com previsão, síntese e pergunta própria. A parte 2 abre retomando a parte 1 em um slide. Use os arquivos `<slug>-parte-1.html`, `<slug>-parte-2.html` ou mantenha um HTML com índice, pausas e duração explícita; os materiais (lista, gabarito, quadro) podem ser únicos para o tópico, com a lista cobrindo as partes em ordem. `ferramentas/registrar_topico.py` reconhece as partes sozinho.

**Quando juntar:** um tema curto pode ser combinado com outro bloco da mesma sequência; alterar a ordem ou reunir entradas diferentes do site continua dependendo de autorização do professor.

## Princípios

- **Prever, observar, explicar:** a previsão errada é o melhor momento da aula. O aluno se compromete com uma resposta e depois reconcilia o que viu. Quando possível, volte à previsão no fim da aula e resolva-a com o conteúdo aprendido.
- **Concepções alternativas na frente:** cada tópico enfrenta de propósito os erros mais comuns, com um slide "Muita gente pensa que…". A lista de erros de cada tópico está em `planejamento-por-topico.md`.
- **Várias representações ligadas:** a mesma grandeza aparece na cena, no diagrama, no gráfico e na equação, sempre com a mesma cor (veja `02-identidade-visual.md`). Numa simulação, mexer numa representação atualiza as outras.
- **Uma ideia por slide:** texto curto na tela. A explicação longa é a fala do professor. Detalhes aparecem por partes (`class="frag"`).
- **Estimar antes de calcular:** pedir a ordem de grandeza antes da conta cria o hábito de checar se o resultado faz sentido.
- **Contexto local:** BR-101, Terceira Ponte, porto de Vitória, praias, Mestre Álvaro, usinas e indústrias do estado, sempre que encaixar sem forçar.
- **Diversidade:** ao contar a história da ciência, inclua contribuições de vários povos, de mulheres e de cientistas brasileiros, sempre com fatos verificados.

## Linguagem dos slides

- Frases curtas, voz ativa, palavras do dia a dia. Termo técnico novo vem com explicação na primeira vez.
- Títulos em forma de pergunta ou afirmação clara ("Por que Plutão deixou de ser planeta?", "Contas ficam mais fáceis").
- Números sempre com unidade e vírgula decimal. Notação científica com ×, nunca com "e" (escreva `3{,}0 \times 10^{8}`).
- Nada de "como vimos", "é fácil ver que" ou "obviamente".

## Perguntas para a turma

- Alternativas plausíveis: cada errada representa um erro real de raciocínio, e a explicação diz qual erro leva a ela ("Quem marcou D esqueceu de dividir por 5").
- Uma só correta, marcada com `data-correct`.
- Preferir perguntas conceituais a contas longas.

## Avaliação e materiais

Toda aula tem, no mínimo: lista de exercícios, gabarito com critérios e conteúdo de quadro. Veja `05-materiais.md`.

## Um tópico pode exigir vários períodos

50 min é a duração de um período, não a duração obrigatória de um conteúdo. Planeje o tempo real necessário para previsão, manipulação das representações, explicação, exemplos, discussão e prática. Use mais slides curtos em vez de condensar texto ou equações.

- **Sequência longa com pausas:** adequada quando a mesma ideia continua sendo aprofundada; indique duração estimada e pontos de retomada, sem obrigar o professor a parar exatamente ali.
- **Partes identificadas:** preferíveis quando mudam os objetivos, os pré-requisitos ou o tipo de representação (por exemplo, leis dos gases → transformações → trabalho; primeira lei → máquinas → refrigeradores → entropia).
- O tópico pode continuar em um único HTML, com índice de partes e links internos. Isso preserva a entrada única no site e permite ao professor escolher a divisão.
- Cada bloco deve ter objetivo, checagem de compreensão e síntese/retomada. O conteúdo de quadro deve caber em um quadro por bloco; o PDF pode ter várias páginas identificadas.
- Em animações, a equação, os valores, o esquema e o gráfico devem responder aos mesmos controles. Diga o que é mantido constante, quais unidades são usadas e os limites do modelo. Ampliações gráficas e movimentos desacelerados precisam ser indicados.
