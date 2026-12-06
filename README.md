# Física · Prof. Gustavo

Aulas interativas de Física do ensino médio (EEEFM Jesus Cristo Rei), seguindo as Orientações Curriculares ES 2026 (SEDU-ES).

Site: https://gustavoverneck.github.io/fisica/

## Como usar em sala

- **Avançar e voltar:** setas do teclado, espaço, PageUp/PageDown (passador de slides), botões na tela ou deslizando o dedo no celular.
- **Tela cheia:** tecla `F` ou botão ⛶.
- **Sem internet:** tudo (fontes e fórmulas) está no próprio repositório. Baixe o repositório (Code → Download ZIP) e abra `index.html` no navegador, até de um pendrive.

## Estrutura

```
index.html                  página inicial: Aulas, Materiais e Banco de questões, por série
aulas/<serie>/              as aulas (um arquivo por tema) e o modelo-de-aula.html
atividades/<serie>/         PDFs: listas, gabaritos, conteúdo de quadro, fichas
materiais/fontes/           fontes editáveis dos materiais (.py e .md)
assets/                     visual (css), motor e simulações (js), ilustrações (img),
                            conteúdos da página inicial (data), fontes e KaTeX locais
ferramentas/                teste das aulas, geração de PDFs, atualização de versão
docs/ia/                    guias de didática, visual, componentes, materiais e currículo
```

## Criar uma aula nova

Siga o passo a passo de `docs/ia/04-pipeline-aula.md` (resumo em `AGENTS.md`): planejar, escrever os slides a partir de `aulas/modelo-de-aula.html`, ilustrar, gerar os materiais, testar e publicar.

## Ao alterar CSS ou JS

O GitHub Pages guarda os arquivos em cache por cerca de 10 minutos. Ao mudar algo em `assets/css`, `assets/js` ou `assets/data`, rode `python3 ferramentas/atualizar_versao.py` para os navegadores buscarem a versão nova.

## Fórmulas em LaTeX

- No meio do texto: `\( v = \dfrac{\Delta s}{\Delta t} \)`
- Em destaque: `\[ s = s_0 + v\,t \]`

## Trabalhando com IA

Este repositório tem guias para assistentes de IA (Claude, ChatGPT/Codex, Gemini, Copilot, Cursor) e para colaboradores:

- `AGENTS.md`: regras, estrutura e o pipeline de criação de aulas.
- `docs/ia/`: didática, identidade visual, componentes, materiais, currículo, publicação, checklist e o planejamento de cada tópico.
- `ferramentas/`: teste automático das aulas, geração dos PDFs e atualização de versão.

Para pedir uma aula nova a qualquer IA, basta dizer: "Siga o AGENTS.md e crie a aula de <tema> da <série>, com os materiais."

## Licenças de terceiros

- KaTeX: MIT (`assets/vendor/katex/LICENSE`)
- Archivo e Archivo Black: SIL Open Font License
