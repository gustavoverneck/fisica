# Física · Prof. Gustavo

Aulas interativas de Física do ensino médio (EEEFM Jesus Cristo Rei), seguindo as Orientações Curriculares ES 2026 (SEDU-ES).

Site: https://gustavoverneck.github.io/fisica/

## Como usar em sala

- **Avançar e voltar:** setas do teclado, espaço, PageUp/PageDown (passador de slides), botões na tela ou deslizando o dedo no celular.
- **Tela cheia:** tecla `F` ou botão ⛶.
- **Sem internet:** tudo (fontes e fórmulas) está no próprio repositório. Baixe o repositório (Code → Download ZIP) e abra `index.html` no navegador, até de um pendrive.

## Estrutura

```
index.html                  página inicial, organizada por série
aulas/
  modelo-de-aula.html       modelo comentado para copiar
  1-serie/                  aulas da 1ª série
assets/
  css/aula.css              visual de todas as aulas
  css/site.css              visual da página inicial
  js/aula.js                navegação, perguntas e fórmulas
  js/sims/                  simulações reutilizáveis
  data/conteudos.js         lista de conteúdos e aulas da página inicial
  fonts/                    fontes Archivo (OFL)
  vendor/katex/             KaTeX (MIT), para as fórmulas em LaTeX
```

## Criar uma aula nova

1. Copie `aulas/modelo-de-aula.html` para a pasta da série, por exemplo `aulas/1-serie/velocidade-media.html`.
2. Corrija os caminhos: o modelo usa `../assets/`; dentro de `aulas/1-serie/` use `../../assets/`.
3. Escreva os slides. Elementos com `class="frag"` aparecem um de cada vez.
4. Em `assets/data/conteudos.js`, acrescente `aula: "aulas/1-serie/velocidade-media.html"` ao tópico.

## Ao alterar CSS ou JS

O GitHub Pages guarda os arquivos em cache por cerca de 10 minutos. Ao mudar `aula.css`, `aula.js`, `site.css` ou `conteudos.js`, aumente o número da versão nos links das páginas (por exemplo `aula.css?v=2` → `aula.css?v=3`) para os navegadores buscarem a versão nova.

## Fórmulas em LaTeX

- No meio do texto: `\( v = \dfrac{\Delta s}{\Delta t} \)`
- Em destaque: `\[ s = s_0 + v\,t \]`

## Licenças de terceiros

- KaTeX: MIT (`assets/vendor/katex/LICENSE`)
- Archivo e Archivo Black: SIL Open Font License
