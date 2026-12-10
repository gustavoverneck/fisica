# 02 · Identidade visual

O site usa o estilo **"pôster colorido"**: fundo creme, bordas pretas grossas, sombras deslocadas, cores fortes e títulos em caixa alta. As variáveis ficam em `body{...}`, na seção TEMA de `assets/css/aula.css`. Mudar ali muda todas as aulas.

## Paleta

| Uso | Cor | Hex |
| --- | --- | --- |
| Fundo | Creme | `#fff4d6` |
| Texto e bordas | Preto | `#111` |
| Azul principal | Azul | `#2d5bff` |
| Destaque, botão principal | Vermelho | `#ff4f3a` |
| Marca-texto, capa | Amarelo | `#ffcc00` |
| Certo | Verde | `#11a36a` |
| Céu, fundo claro de figura | Azul-claro | `#bfe3ff` |
| Noite, espaço | Azul-escuro | `#1b2a6b` |

## Cores fixas por grandeza física

Use sempre as mesmas cores para a mesma grandeza, em todas as aulas, nos textos, figuras e simulações.

| Grandeza | Cor | Forma |
| --- | --- | --- |
| Posição e deslocamento | Azul | Seta fina, régua |
| Velocidade | Vermelho | Seta média |
| Aceleração | Verde | Seta com ponta dupla |
| Força | Preto | Seta grossa, aplicada no corpo |
| Energia | Amarelo | Barras empilhadas |
| Calor e temperatura | Vermelho (quente) e azul (frio) | Partículas e termômetro |
| Carga e campo | Vermelho (+) e azul (−) | Linhas de campo com setas |

## Tipografia

- **Títulos:** Archivo Black, caixa alta.
- **Texto:** Archivo (500, 700, 800).
- **Fórmulas:** KaTeX (LaTeX).
- Tamanho mínimo no projetor: 24 px. A base do texto se ajusta sozinha (`font-size: clamp(...)` em `aula.css`); não fixe tamanhos em px dentro dos slides.

## Ilustrações

As ilustrações são **SVG desenhados à mão no estilo do site**, nunca fotos ou figuras copiadas.

### Ícones circulares (`assets/img/ilustracoes/*.svg`)

Para objetos e situações (cartões da linha do tempo, perguntas, listas). Modelo:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" role="img" aria-label="Descrição curta">
<defs><clipPath id="c"><circle cx="60" cy="60" r="56"/></clipPath></defs>
<circle cx="60" cy="60" r="56" fill="#ffcc00"/>          <!-- fundo: uma cor da paleta -->
<g clip-path="url(#c)">
  <!-- desenho: formas simples, contorno #111 com stroke-width 4, cantos arredondados -->
</g>
<circle cx="60" cy="60" r="56" fill="none" stroke="#111" stroke-width="5"/>
</svg>
```

Regras: formas simples e reconhecíveis, contorno preto de 4 px, no máximo 3 ou 4 cores, nenhum texto dentro do ícone (o arquivo é carregado como `<img>` e não usa as fontes do site). Na página, use `<img class="icon-hero">` (grande, à direita do título) ou `<img class="icon-sm">` (pequeno, ao lado de um texto).

### Cenas com pessoas: estilo Memphis adaptado ao pôster

Quando a figura tem pessoas, use uma versão do estilo "Corporate Memphis" ajustada ao visual do site:

- **Proporções:** cabeça pequena, tronco grande e arredondado, braços e pernas longos e grossos.
- **Contorno:** preto (#111) em tudo, como no resto do site. Membros são um traço grosso colorido com contorno preto (`membro()`).
- **Cores:** chapadas, da paleta; sem degradê nem sombra.
- **Rosto:** mínimo (no máximo olhos ou óculos); a expressão vem da pose.
- **Fundo:** formas decorativas soltas (folhas, bolinhas, blobs), sem poluir.
- **Diversidade:** tons de pele variados (`PELES`), cabelos e roupas diferentes; mulheres e homens em papéis variados.
- **Pessoas reais:** nunca retratar (regra 5). Personalidades e casos reais entram em texto, com fonte; a figura mostra objetos ou pessoas genéricas.

Peças prontas em `ferramentas/figuras.py`: `pessoa()`, `membro()`, `forma()`, `cab()`, `folha()`, `bolinhas()`, além de `seta()`, `txt()`, `bloco()` e `carro()` para diagramas. Exemplo de cena completa: `ferramentas/desenhos/cientistas.py`.

Diagramas de Física (setas, gráficos, blocos) continuam simples e claros: o estilo Memphis vale para as pessoas e a decoração, nunca às custas da leitura da física.

### Figuras com texto (SVG dentro do HTML)

Para esquemas com rótulos, medidas e setas (o ônibus na rodovia, a luz do Sol até a Terra, Plutão em escala). Ficam dentro da própria aula, com `class="illus"`, para usar as fontes do site:

```html
<figure class="fig"><svg class="illus" viewBox="0 0 520 170" role="img" aria-label="O que a figura mostra">
  ... <text x="268" y="62" text-anchor="middle" font-size="21">d = 1,5 × 10¹¹ m</text> ...
</svg><figcaption>Legenda curta, se ajudar.</figcaption></figure>
```

- **Em escala quando o tamanho importa:** se a figura compara tamanhos ou distâncias, calcule as proporções com os valores reais e diga "em escala" na legenda. Se não estiver em escala, não sugira que está.
- Setas de grandezas nas cores da tabela acima.
- Texto da figura com pelo menos 16 unidades no `viewBox`, para ficar legível no projetor.

### Diagramas de etapas

Ciclos e fluxos (como o ciclo da ciência) também são SVG dentro do HTML. As caixas podem ter `class="node frag"` para aparecerem uma a uma.

## Layout

- Duas colunas (`.cols`) no projetor viram uma coluna no celular automaticamente.
- Cartões (`.card`) com borda de 3 px e sombra preta deslocada.
- A largura máxima do conteúdo é 1500 px; não crie layouts que dependam de tela larga.

## Cores das áreas do ensino superior

Cada área de `superior/` tem uma cor própria, definida no catálogo (`assets/data/superior.js`, campos `cor` e `tinta`, a cor do texto sobre ela). A cor aparece no cartão da área, na faixa dos capítulos e no topo de cada derivação.

| Área | Cor | Texto sobre ela |
| --- | --- | --- |
| Matemática para a física | amarelo `#ffcc00` | preto |
| Mecânica clássica | vermelho `#ff4f3a` | branco |
| Fluidos e ondas | ciano `#00a3b4` | branco |
| Termodinâmica e física estatística | laranja `#ff8a1f` | preto |
| Eletromagnetismo | azul `#2d5bff` | branco |
| Óptica | verde `#11a36a` | branco |
| Relatividade | roxo `#7c4dff` | branco |
| Física quântica e moderna | magenta `#d6338a` | branco |
| Astrofísica e cosmologia | azul-escuro `#1b2a6b` | branco |

## Cor do texto nas ilustrações

Nas ilustrações (`svg.illus`), o texto sem `fill` sai preto; o texto com `fill` usa a cor indicada (por exemplo branco sobre fundo escuro, amarelo no visor de um medidor). Escolha cores de texto com contraste em relação ao fundo onde ficam.
