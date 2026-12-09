# 07 · Publicação

O site é publicado pelo GitHub Pages a partir da branch `main`, pasta raiz. Todo commit enviado para `main` aparece no ar em 1 ou 2 minutos.

## Página inicial (`assets/data/conteudos.js`)

A página inicial é montada a partir de `window.CONTEUDOS`: séries → unidades → tópicos. Cada tópico pode ter:

| Campo | Aba | Formato |
| --- | --- | --- |
| `aula` | Aulas | `"aulas/1-serie/slug.html"` |
| `materiais` | Materiais | lista de `{ titulo, url }` (PDF, Word, página ou link de vídeo) |
| `questoes` | Banco de questões | lista de `{ titulo, url }` |
| `ref` | (interno) | capítulo do livro de referência; **não aparece no site** |

Tópico sem o campo aparece como "em breve" naquela aba. A ordem dos tópicos segue pré-requisitos (veja `06-curriculo.md`); peça confirmação ao professor antes de reordenar.

## Cache: números de versão

O GitHub Pages manda os navegadores guardarem CSS e JS por cerca de 10 minutos. Por isso todos os links para arquivos comuns levam um número de versão (`aula.css?v=N`). **Sempre que mudar um arquivo de `assets/css`, `assets/js` ou `assets/data`, aumente a versão:**

```
python3 ferramentas/atualizar_versao.py
```

O script aumenta em 1 todos os `?v=N` de `index.html` e das aulas, mantendo todos com o mesmo número. Se esquecer, o site aparece com estilo antigo ou sem estilo.

Os PDFs da página inicial recebem o mesmo número automaticamente (`index.html` copia o `?v=` de `conteudos.js` para cada link de PDF). **Depois de regerar materiais, rode o script também**, para que quem já abriu um PDF não continue vendo a versão antiga guardada no navegador.

## Commit

- Mensagem em português: uma linha de resumo e, abaixo, uma lista do que mudou.
- Um commit por tarefa (uma aula com seus materiais, uma correção de visual etc.).
- Nunca envie arquivos com dados de alunos, senhas ou provas ainda não aplicadas.

## Depois de publicar

Abra o site (https://gustavoverneck.github.io/fisica/) e a aula nova. Se algo aparecer sem estilo, recarregue com Ctrl+Shift+R; se persistir, confira os números de versão.
