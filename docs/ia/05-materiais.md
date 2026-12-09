# 05 · Materiais impressos

Cada tema tem, no mínimo, três materiais em PDF na aba **Materiais** do site: guia do professor (que inclui o conteúdo de quadro), lista de exercícios e gabarito. Atividades em grupo ganham também uma ficha.

## Regras gerais

- Questões **contextualizadas** (situações reais, de preferência do Espírito Santo) e em **dificuldade crescente**.
- Fórmulas em LaTeX entre `$...$`, vírgula decimal (`$3{,}0 \times 10^{8}$`), unidade em toda grandeza.
- Nenhum nome, nota ou dado de aluno.
- Texto e questões originais: não copie de livros, provas ou sites.
- Toda conta do gabarito conferida rodando o cálculo.

## Cabeçalho (gerado automaticamente)

```
Escola: __________________________________________        [ Nota ]
Professor(a): ____________________  Disciplina: Física  Turma: ______
Aluno(a): ________________________________  Data: ___/___/______
```

O cabeçalho é **geral**, para qualquer escola e professor: não traga o nome da escola nem do professor. Na ficha de grupo, "Aluno(a)" vira "Grupo". A lista **não mostra os códigos de habilidade** (eles ficam no guia do professor). O título ("Lista de exercícios · Tema") fica numa única linha: o gerador reduz a fonte até caber.

## Modelos

| Material | Conteúdo | Arquivo gerado |
| --- | --- | --- |
| Lista de exercícios | Tema, códigos e 10 questões em ordem crescente (7 objetivas com 5 alternativas, 3 discursivas com espaço para resposta) | `<slug>-lista.pdf` |
| Gabarito | Resposta e resolução de todas as questões; critérios de correção das discursivas, com peso de cada parte | `<slug>-gabarito.pdf` |
| Guia do professor | Visão geral, roteiro slide a slide (automático), **conteúdo de quadro completo para o caderno**, exemplos (dos slides e extras), dúvidas comuns, perguntas de checagem (automático), atividade experimental investigativa, plano B e pergunta de saída | `<slug>-guia.pdf` |
| Ficha de atividade em grupo | Instruções, perguntas com espaço e cartões para recortar | `<slug>-ficha-grupos.pdf` |

Outros modelos, quando o professor pedir:

- **Avaliação/prova:** valor total e de cada questão, 10 questões (8 objetivas no estilo Enem e 2 discursivas); gabarito, resolução e critérios em separado. **Não publique provas no site** antes de serem aplicadas.
- **Roteiro de experimento:** objetivo, materiais de baixo custo, segurança, procedimento numerado, tabela de dados, perguntas de análise e conclusão, com uma alternativa sem laboratório.
- **Material adaptado:** linguagem simplificada, frases curtas, menos itens, um conceito por vez, apoio visual e um exemplo antes de cada tipo de questão. Mantém o objetivo de aprendizagem.

## Arquivo-fonte

Os materiais nascem de um arquivo Python em `materiais/fontes/<slug_com_underline>.py`. Exemplo mínimo:

```python
SLUG = "velocidade-media"          # nome usado nos PDFs
SERIE = "1-serie"                  # pasta em atividades/
TEMA = "Velocidade média"
CODIGOS = "EM13CNT301FISa/ES · EM13CNT204FISa/ES (1ª série · Integral)"

Q = [
  # (enunciado, alternativas ou None, letra certa ou None, resolução)
  ("Enunciado com $v = \\dfrac{\\Delta s}{\\Delta t}$.",
   ["alt A", "alt B", "alt C", "alt D", "alt E"], "B", "Resolução curta."),
  ("Discursiva.\n\na) item a\n\nb) item b", None, None,
   "a) ...\n\nb) ...\n\n**Critérios:** a) ... (50%); b) ... (50%)."),
]

QUADRO = r"""
## TÍTULO DA SEÇÃO

Definição, fórmula $...$ e exemplo.
"""

RODAPE = "Cabe em um quadro. Copie na ordem: ..."    # opcional
FICHA_TITULO = "Ficha da atividade em grupos"       # opcional
FICHA = r"""..."""                                   # opcional
FICHA_GABARITO = r"""..."""                          # opcional: respostas da ficha, vão para o gabarito
```

- Dentro de strings normais, a barra do LaTeX é dupla (`\\times`). Em strings `r"""..."""`, simples.
- Parágrafos: linha em branco (`\n\n`). Negrito: `**texto**`. Listas: `- item`.
- Não use sequências de `____` no Markdown (viram itálico); para linhas de preencher, use pontos (`......`).

## Gerar

```
python3 ferramentas/gerar_materiais.py materiais/fontes/velocidade_media.py
```

Gera os PDFs em `atividades/<SERIE>/` e a versão completa em Markdown em `materiais/fontes/<SLUG>.md` (para o professor editar). Depois, liste os PDFs no tópico em `assets/data/conteudos.js`:

```js
materiais: [
  { titulo: "Lista de exercícios", url: "atividades/1-serie/velocidade-media-lista.pdf" },
  { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/velocidade-media-gabarito.pdf" },
  { titulo: "Conteúdo de quadro", url: "atividades/1-serie/velocidade-media-quadro.pdf" }
]
```

## Quadros para temas extensos

Além do campo tradicional `QUADRO`, pode-se definir `QUADROS = [("Parte 1 · título", r"..."), ...]`. O gerador cria uma página por bloco, com cabeçalho e borda próprios, no mesmo PDF de quadro. Cada página precisa caber num quadro e estar ligada a uma pausa/parte da aula. A versão Markdown preserva todos os blocos. Mantenha no mínimo 10 questões por tópico, distribuídas pelos objetivos de suas partes; inclua exemplos e checagens em cada bloco da aula.


## Guia do professor

O guia substitui o antigo PDF de quadro. O conteúdo próprio de cada aula fica em `materiais/fontes/guias_<série>.py`
(`GUIAS[slug] = dict(...)`) ou na própria fonte da aula; o gerador junta os dois. Campos:

- `QUADROS`: lista de (título, texto). **O caderno precisa bastar para estudar sem os slides:** definições em frases
  completas, cada símbolo com significado e unidade, um desenho de traço simples para copiar
  (`materiais/fontes/desenhos_quadro.py`), exemplo resolvido passo a passo, linha "Atenção" com erros comuns e
  aplicações. Em geral 2 quadros por período; o guia mostra o tempo estimado de cópia (cerca de 15 palavras por minuto).
- `OBJETIVO`, `PRE_REQUISITOS`, `NOTAS` (dicas extras por slide, pelo aria-label).
- `DUVIDAS`: 5 ou 6 pares (pergunta como o aluno faz, resposta curta para o professor).
- `EXEMPLOS_EXTRA`: 2 exemplos novos com resolução (contas rodadas).
- `EXPERIMENTO`: atividade experimental investigativa (Competência Específica 3 da BNCC): `titulo`, `tempo`,
  `pergunta`, `hipoteses`, `materiais` (baixo custo), `seguranca`, `procedimento`, `tabela=(colunas, linhas)`,
  `analise`, `esperado`, `retomada`, `sem_laboratorio`.
- `PLANO_B` (sem projetor) e `SAIDA` (pergunta de saída com resposta esperada).

Roteiro, exemplos dos slides, perguntas de checagem e ideias erradas são lidos da aula pronta: gere o guia depois de montar a aula.
