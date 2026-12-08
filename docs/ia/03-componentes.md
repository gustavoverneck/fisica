# 03 · Componentes dos slides

Uma aula é um único arquivo HTML que usa os arquivos comuns de `assets/`. Copie `aulas/modelo-de-aula.html` e troque o conteúdo. Abaixo, cada peça disponível. Exemplos reais: `aulas/1-serie/notacao-cientifica.html`, `movimento-uniforme.html` e `ciencia-construcao-humana.html`.

## Esqueleto da página

```html
<link rel="stylesheet" href="../../assets/fonts/fonts.css">
<link rel="stylesheet" href="../../assets/vendor/katex/katex.min.css">
<link rel="stylesheet" href="../../assets/css/aula.css?v=N">
...
<div class="progress" aria-hidden="true"><span></span></div>
<main class="deck">
  <section class="slide" aria-label="Nome do slide"><div class="inner"> ... </div></section>
  ...
</main>
<nav class="ui"> ... (copie do modelo: ⌂, ◀, contador, ▶, tela cheia) </nav>
<script src="../../assets/vendor/katex/katex.min.js"></script>
<script src="../../assets/vendor/katex/auto-render.min.js"></script>
<script src="../../assets/js/aula.js?v=N"></script>
<script src="../../assets/js/sims/<simulacao>.js?v=N"></script>   <!-- só se usar -->
```

Aulas em `aulas/<serie>/` usam caminhos `../../`. Troque N pelo número de versão atual das outras aulas (veja `07-publicacao.md`).

## Navegação e revelação

- Setas, espaço, Enter, PageUp/PageDown (passador de slides), Home/End, toque (deslizar) e os botões da barra. `F` abre tela cheia.
- `class="frag"` em qualquer elemento: ele aparece só ao avançar, um de cada vez, na ordem do HTML. Voltar esconde de novo.
- O endereço guarda o slide (`aula.html#5` abre no 5º).

## Texto e fórmulas

- `<p class="kicker">Conceito</p>` etiqueta acima do título.
- `<h2>` título do slide. `<mark>` marca-texto amarelo. `<strong>` negrito.
- LaTeX: `\( ... \)` no meio do texto e `\[ ... \]` em destaque. Use `{,}` para vírgula decimal: `\(3{,}0 \times 10^{8}\ \text{m/s}\)`.

## Tipos de slide

### Capa
```html
<section class="slide s-cover" aria-label="Capa"><div class="inner">
  <p class="kicker">Física · 1ª série · Cinemática</p>
  <h1>Movimento<br>Uniforme</h1>
  <p class="lead">Frase que resume a ideia central.</p>
  <p class="meta">Prof. Gustavo · EEEFM Jesus Cristo Rei</p>
  <p class="skills">Habilidades: EM13CNT204FISa/ES · EM13CNT301FISa/ES</p>
</div></section>
```
Títulos longos (3 linhas ou mais) não cabem: quebre em 2 linhas ou reduza com `style="font-size:3.5em"` no `h1`.

### Previsão (aposta antes de ver)
Um `.quiz` sem botão de revelar, mais o aviso: `<p class="predict-note">Anote sua aposta. A resposta vem no fim da aula.</p>`. Resolva a previsão num slide perto do fim.

### Conceito com fórmula
```html
<div class="cols">
  <div><p>Explicação curta.</p><ul class="points"><li class="frag">Ponto 1</li></ul></div>
  <div class="formula-card card">
    <p class="label">Nome da fórmula</p>
    <div class="formula">\(s = s_0 + v \cdot t\)</div>
    <dl class="legend"><div><dt>\(s\)</dt><dd>posição (m)</dd></div></dl>
  </div>
</div>
```

### "Muita gente pensa que…"
```html
<div class="myth pair">
  <div class="card wrong"><span class="tagline">Muita gente pensa</span><p>Concepção errada.</p></div>
  <div class="card right frag"><span class="tagline">Na verdade</span><p>Explicação correta.</p></div>
</div>
```
Até dois pares por slide.

### Exemplo resolvido
```html
<div class="cols">
  <div class="problem card"><p>Enunciado</p><p class="hint">Avance para revelar cada passo.</p></div>
  <ol class="steps">
    <li class="frag card"><div><strong>Dados:</strong> <span class="m">\(...\)</span></div></li>
    <li class="frag card final"><div><strong>Resposta:</strong> ...</div></li>
  </ol>
</div>
```
No máximo 4 passos curtos. O último leva `final` (fundo amarelo).

### Pergunta para a turma
```html
<div class="quiz">
  <div class="opts" role="group" aria-label="Alternativas">
    <button class="opt"><b>A</b> ...</button>
    <button class="opt" data-correct><b>B</b> ...</button>
  </div>
  <button class="btn primary reveal">Revelar resposta</button>
  <div class="answer card frag"><strong>Resposta: B.</strong> Por quê, e qual erro leva às outras.</div>
</div>
```
Clicar numa alternativa a marca; ao revelar, a certa fica verde e a marcada errada, vermelha.

### Números por extenso
`<div class="bignums"><div class="card frag"><span>Descrição</span><span class="num">150 000 000 000 m</span></div></div>`

### Síntese
`<div class="summary">` com três `<div class="card"><h3>Palavra</h3><p>Frase.</p></div>`.

### Linha do tempo interativa
```html
<div class="tl" data-tl="tl-meu-tema" data-base="../../"></div>
<script type="application/json" id="tl-meu-tema">
[{"quando":"1687","onde":"Inglaterra","quem":"Isaac Newton","oque":"O que fez.","porque":"Por que importa.","img":"newton"}]
</script>
```
Requer `assets/js/sims/linha-do-tempo.js`. `img` (opcional) é o nome de um SVG em `assets/img/ilustracoes/`.

### Narrativas lado a lado
`<div class="story">` com cartões `<div class="card"><h3>Povo</h3><p class="who">Onde vive</p><p>Texto.</p></div>`. Use para narrativas de origem e outras tradições, sempre com respeito e com fontes conferidas.

### Lista numerada de checagem
`<ol class="checklist">` com `<li class="frag card"><div><strong>Pergunta?</strong> Explicação.</div></li>`. Boa para procedimentos e critérios.

### Tabela comparativa
`<table class="compare">` com `<thead>` (colunas comparadas) e linhas `<tr class="frag"><th>Critério</th><td>…</td><td>…</td></tr>`, que aparecem uma a uma.

### Figuras
Veja `02-identidade-visual.md`: ícones (`icon-hero`, `icon-sm`) e figuras com texto (`<figure class="fig"><svg class="illus">`).

## JavaScript disponível (`aula.js`)

- `deck.next()`, `deck.prev()`, `deck.show(n)`, `deck.reveal(elemento)`.
- Eventos em `document`: `slidechange`, `fragshown`, `fraghidden` (o elemento vem em `e.detail`).
- `tex(elemento, "latex", "texto alternativo")` desenha LaTeX via JS (para valores que mudam).

## Simulações (`assets/js/sims/`)

| Arquivo | O que faz | Elementos que a página precisa |
| --- | --- | --- |
| `ceu-marte.js` | Céu visto da Terra com estrelas fixas, registros de noites, avanço habitual e sequência com recuo; iniciar, pausar e avançar | `.ceu-marte[data-ceu-marte]`, canvas e controles `data-ceu-*`; slide 2 de `aulas/2-serie/modelos-planetarios.html`. Mapa alinhado pelas estrelas; sem rotação diária ou datas reais. |
| `retrogrado.js` | Duas origens para o mesmo modelo orbital didático e longitude aparente ligada | `[data-retrogrado]`, `[data-orbitas]`, `[data-longitude]`, `[data-tempo]`, `[data-etapa]`, `[data-retro-leitura]`, botões `[data-origem]`; modelo em `aulas/2-serie/modelos-planetarios.html` |
| `som-gerador.js` | Gerador local de tom puro/harmônicos, amplitude, frequência, duração e pressão × tempo | `[data-som]` com ranges/outputs `data-som-*`, `[data-som-grafico]`, `[data-som-status]` e botões `data-timbre`, `data-ouvir`, `data-som-parar`; modelo em `aulas/3-serie/ondas-sonoras.html`. Áudio somente por clique e interrompido ao sair. |
| `doppler.js` | Frentes de fonte móvel, observador parado e frequência recebida, com ar parado | `[data-doppler]`, canvas, ranges e outputs `data-doppler-*`, leitura e botões play/passo/reset; modelo em `aulas/3-serie/fenomenos-sonoros-doppler.html`. Caso colinear subsônico, tempo em ms e animação 10× lenta. |
| `movimento-1d.js` | Pista com aceleração constante (inclui a = 0), marcas de 1 s, setas v/a e gráfico v × t; passo, pausa e reinício | `.pista-1d[data-pista]` e filhos `data-pista-*`; modelo em `aulas/1-serie/aceleracao-muv.html` |
| `mu-pista.js` | Carrinho em MU, marcas a cada segundo e gráfico s × t | `canvas#track`, `canvas#graph`, `input#in-s0`, `input#in-v`, `output#o-s0`, `output#o-v`, `#b-play`, `#b-reset`, `#r-t`, `#r-s`, `#eq` |
| `potencias-de-10.js` | Régua de potências de 10 com 15 objetos reais | `canvas#ruler`, `input#in-obj`, `#b-menor`, `#b-maior`, `#s-nome`, `#s-valor`, `#s-og`, `#s-razao` |
| `linha-do-tempo.js` | Linha do tempo clicável | `div.tl[data-tl]` + JSON |
| `viagem.js` | Viagem de 100 km em dois trechos com parada; relógio, odômetro, velocímetro e gráfico s × t | `canvas#vg-estrada`, `canvas#vg-grafico`, `#vg-v1`, `#vg-v2`, `#vg-parada`, `#vg-o1`, `#vg-o2`, `#vg-op`, `#vg-play`, `#vg-zerar`, `#vg-relogio`, `#vg-odometro`, `#vg-velocimetro`, `#vg-resultado` (painel: `.painel`) |
| `referencial.js` | A mesma queda vista de dois referenciais (calçada e ônibus) | `canvas#ref-canvas`, `#ref-chao`, `#ref-onibus`, `#ref-soltar`, `#ref-zerar`, `#ref-texto` |
| `jogo-vf.js` | Jogo de verdadeiro ou falso em rodadas; cada resposta acrescenta um critério à lista "Como checar" | `div.vf[data-vf]` + JSON `[{"afirmacao","verdade","explicacao","criterio"}]` |
| `queda.js` | Queda de bola de boliche e folha, com ar ou no vácuo, marcas a cada 0,2 s, lançamento vertical opcional | `[data-queda]` com `data-q-*` (cena, v0, ar, vácuo, play, reset, leitura); modelo em `aulas/1-serie/queda-livre.html` |
| `graficos.js` | Cinco histórias de movimento com carro na pista e gráficos s × t, v × t (área pintada) e a × t ligados | `[data-graficos]` com `data-g-*` e botões `data-historia`; modelo em `aulas/1-serie/graficos-mu-muv.html` |
| `vetores.js` | Dois vetores com pontas arrastáveis na malha, resultante, comparação \|A\|+\|B\| e componentes x e y | `[data-vetores]` com `data-v-*` e `data-v-preset`; modelo em `aulas/1-serie/vetores.html` |
| `curva.js` | Carro em pista circular: velocidade tangente, aceleração (centrípeta e tangencial), deslocamento e médias escalar × vetorial | `[data-curva]` com `data-c-*`; modelo em `aulas/1-serie/velocidade-aceleracao-vetoriais.html` |
| `lancamento.js` | Lançamento horizontal e oblíquo (ângulo, v0, altura), marcas a cada 0,2 s, sombras nos eixos e bola solta para comparar | `[data-lanc]` com `data-l-*`; modelo em `aulas/1-serie/lancamentos.html` |
| `forcas.js` | Bloco no chão (gelo ou com atrito): força aplicada, massa, setas F, Fat, P, N e resultante, 2ª lei; gráfico atrito × força opcional | `[data-forcas]` (opcional `data-mue`, `data-muc`, `data-atrito-ligado`, classe `com-graf`) com `data-f-*`; modelos em `forca-leis-newton-parte-1.html` e `forca-atrito.html` |
| `acao-reacao.js` | Dois patinadores no gelo se empurram: forças iguais e opostas, acelerações e velocidades diferentes | `[data-acao]` com `data-a-*`; modelo em `aulas/1-serie/forca-leis-newton-parte-2.html` |
| `mola.js` | Massa pendurada em mola (k escolhido), Terra/Lua/Marte, régua em cm e gráfico F × x | `[data-mola]` com `data-m-*`; modelo em `aulas/1-serie/peso-normal-elastica.html` |
| `atwood.js` | Máquina de Atwood e bloco na mesa com polia: aceleração, tração e forças | `[data-atwood]` com `data-w-*`; modelo em `aulas/1-serie/aplicacoes-newton.html` |
| `trabalho.js` | Caixa arrastada por força inclinada (0° a 180°), componentes, W = F·d·cos θ e área do gráfico Fx × d | `[data-trabalho]` com `data-t-*`; modelo em `aulas/1-serie/trabalho.html` |
| `energia-formas.js` | `[data-ecin]`: carro, energia cinética e frenagem; `[data-epot]`: caixa na altura e mola, barras Epg, Ec, Epel | filhos `data-k-*` e `data-p-*`; modelo em `aulas/1-serie/energia-cinetica-potencial.html` |
| `montanha.js` | Meia-pista e montanha-russa com barras Epg, Ec, térmica e mecânica; atrito opcional | `[data-montanha]` com `data-mo-*`; modelo em `aulas/1-serie/conservacao-energia.html` |
| `impulso.js` | Carrinho contra muro rígido ou barreira macia; gráfico F × t com áreas iguais | `[data-impulso]` com `data-i-*`; modelo em `aulas/1-serie/impulso-colisoes-parte-1.html` |
| `colisao.js` | Dois carrinhos num trilho, coeficiente de restituição; Q e Ec antes e depois | `[data-colisao]` com `data-c2-*`; modelo em `aulas/1-serie/impulso-colisoes-parte-2.html` |
| `potencia.js` | Escada (trabalho × potência) e fluxo de energia com rendimento | `[data-potencia]` com `data-po-*`, blocos `.po-escada` e `.po-fluxo`; modelo em `aulas/1-serie/potencia-rendimento.html` |
| `cadeia-energia.js` | Cadeia de transformações de cada tipo de usina, passo a passo, com selo renovável e impactos | `[data-cadeia]` com botões `data-u`, `data-cad-*`; modelo em `aulas/1-serie/matriz-energetica.html` |
| `calendario-cosmico.js` | História do Universo comprimida em um ano, com zoom em 31 de dezembro | `div.cc[data-cc][data-idade]` + JSON `[{"nome","anos","texto"}]` |
| `fio.js` | Pedra presa a um fio em MCU; corte o fio e veja a saída pela tangente | `[data-fio]`; modelo em `aulas/2-serie/movimento-circular.html` |
| `kepler.js` | Órbita elíptica com áreas iguais em tempos iguais e tabela T²/a³ | `[data-kepler]`; modelo em `aulas/2-serie/leis-kepler.html` |
| `canhao.js` | Canhão de Newton: velocidade de lançamento, queda, órbita ou escape | `[data-canhao]`; modelo em `aulas/2-serie/gravitacao-universal.html` |
| `orbita.js` | Satélite em órbita circular em escala; altitude, velocidade e período | `[data-orbita]` com `data-or-*`; modelo em `aulas/2-serie/satelites.html` |
| `lua.js` | Fases da Lua (vista de cima e do Brasil) e eclipses (vista de lado, inclinação de 5°) | `[data-lua]` com `data-lu-*`; modelo em `aulas/2-serie/sistema-solar-mares.html` |
| `mares.js` | Bojos de maré, posição da Lua e do Sol, nível da água numa cidade | `[data-mares]` com `data-ma-*`; mesma aula |
| `hr.js` | Diagrama H-R: caminho da estrela conforme a massa inicial | `[data-hr]` com `data-hr-m`; modelo em `aulas/2-serie/evolucao-estelar.html` |
| `nucleo.js` | `[data-fusao]` (temperatura e fusão) e `[data-fissao]` (reação em cadeia e barras de controle) | filhos `data-fu-*` e `data-fi-*`; modelo em `aulas/2-serie/fusao-fissao.html` |
| `rotacao.js` | Curva de rotação de galáxia: prevista (só matéria visível) × observada | `[data-rotacao]` com `data-ro-*`; modelo em `aulas/2-serie/materia-energia-escura.html` |
| `expansao.js` | Espaço que se expande, vista a partir da galáxia escolhida; gráfico v × d | `[data-expansao]` com `data-ex-*`; modelo em `aulas/2-serie/modelos-cosmologicos.html` |
| `corda.js` | Onda numa corda: transversal/longitudinal, f, A, meio, régua de λ, conta marcada | `[data-corda]` com `data-co-*`; modelo em `aulas/2-serie/elementos-ondas.html` |
| `cuba.js` | Cuba de ondas: difração em fenda e interferência de duas fontes | `[data-cuba]` com `data-cu-*`; modelo em `aulas/2-serie/fenomenos-ondulatorios.html` |
| `espectro.js` | Espectro eletromagnético com cursor, λ, uso, ionizante ou não, visível ampliado | `[data-espectro]` com `data-es-*`; modelo em `aulas/2-serie/espectro-eletromagnetico.html` |
| `luzcor.js` | `[data-sombra]` (sombra e penumbra) e `[data-cores]` (luzes RGB sobre objetos) | filhos `data-so-*` e `data-cr-*`; modelo em `aulas/2-serie/luz-sombra-cor.html` |
| `espelho.js` | Espelho plano de lado: posição da imagem e espelho mínimo para o corpo inteiro | `[data-espelho]` com `data-ep-*`; modelo em `aulas/2-serie/espelhos-planos.html` |
| `bancada.js` | Banco óptico: espelhos côncavo/convexo e lentes convergente/divergente, raios notáveis, Gauss | `[data-bancada]` com botões `data-bc-tipo`; modelos em `espelhos-esfericos.html` e `lentes-esfericas.html` |
| `snell.js` | Raio entre dois meios, ângulos, ângulo limite e reflexão total | `[data-snell]` com `data-sn-*`; modelo em `aulas/2-serie/refracao-snell.html` |
| `olho.js` | Olho com acomodação, miopia, hipermetropia, vista cansada e óculos | `[data-olho]` com `data-ol-*`; modelo em `aulas/2-serie/olho-defeitos-visao.html` |
| `carga.js` | Condutor e isolante recebendo carga extra (espalha ou fica no lugar) | `[data-...]`; modelo em `aulas/3-serie/carga-condutores-isolantes.html` |
| `eletrizacao.js` | Eletrização por atrito, contato e indução, passo a passo | `[data-...]`; modelo em `aulas/3-serie/processos-eletrizacao.html` |
| `coulomb.js` | Duas cargas com sinais e distância ajustáveis; setas da força | `[data-...]`; modelo em `aulas/3-serie/lei-coulomb.html` |
| `campo.js` | Linhas de campo de cargas e placas; carga de prova com valor de E | `[data-...]`; modelo em `aulas/3-serie/campo-eletrico.html` |
| `potencial.js` | Mapa de potencial e equipotenciais | `[data-...]`; modelo em `aulas/3-serie/potencial-descargas-atmosfericas.html` |
| `corrente.js` | Elétrons andando no fio; sentido real e convencional | `[data-...]`; modelo em `aulas/3-serie/corrente-eletrica.html` |
| `ohm.js` | Resistor com tensão ajustável e gráfico U × i | `[data-...]`; modelo em `aulas/3-serie/resistores-lei-ohm.html` |
| `consumo.js` | Calculadora de consumo de aparelhos (kWh e custo ilustrativo) | `[data-...]`; modelo em `aulas/3-serie/potencia-energia-eletrica.html` |
| `circuito.js` | Lâmpadas em série, paralelo e misto | `[data-...]`; modelo em `aulas/3-serie/circuitos-serie-paralelo.html` |
| `gerador.js` | Gerador real com resistência interna e voltímetro em paralelo | `[data-...]`; modelo em `aulas/3-serie/pilhas-baterias-geradores.html` |
| `matriz-es.js` | Matriz elétrica do ES e do Brasil (dados ARSP e EPE) | `[data-...]`; modelo em `aulas/3-serie/matriz-energetica-es-brasil.html` |
| `ima.js` | Ímã com bússolas em volta e linhas de campo | `[data-...]`; modelo em `aulas/3-serie/imas-bussola-campo-terra.html` |
| `oersted.js` | Bússolas em volta de fio reto e solenoide com corrente ajustável | `[data-...]`; modelo em `aulas/3-serie/campo-magnetico-correntes.html` |
| `forcamag.js` | Carga em campo magnético fazendo círculo (sinal da carga e do campo) | `[data-...]`; modelo em `aulas/3-serie/forca-magnetica.html` |
| `inducao.js` | Ímã arrastável numa bobina com galvanômetro e polo induzido (Lenz) | `[data-...]`; modelo em `aulas/3-serie/inducao-lei-lenz.html` |
| `transformador.js` | Gerador com senoide e transformador com voltas ajustáveis (CA e pilha) | `[data-...]`; modelo em `aulas/3-serie/geradores-transformadores-ca.html` |

### Laboratórios térmicos

Carregue `termica-modelos.js` e `termica.js` depois de `aula.js`. Um `<div data-termico="sensivel"></div>` cria esquema, gráfico, leituras e controles ligados ao mesmo estado. `data-opcoes='{"inicial":{"m":2},"equacao":false}'` define condições iniciais; dilatação aceita `"geometria":"area"` ou `"volume"`.

Os 20 modelos e suas grandezas fixas estão em `TermicaModelos.configs`; equações são reveladas por botão. Animação, passo e reinício servem à comparação; a varredura de cinco segundos não é um tempo físico. O motor pausa ao sair do slide e ao ocultar a página. Veja as sete aulas de `aulas/2-serie/` e os [limites de cada modelo](fontes-termologia.md).

Para sequências longas, prefira `montar_aula.py` com `PERIODOS`, `DURACAO_MIN`, `PARTES` e `pausa(...)`: ele monta o índice e os atributos. À mão, use `.partes` na capa com links que chamem `deck.show(indice)`, e slides `.pausa` para retomadas. A contagem visual começa em 1 e o índice de `deck.show` em 0.

### Como escrever uma simulação nova

1. Um arquivo em `assets/js/sims/<nome>.js`, com o código dentro de `(function(){ ... })();` e um comentário no topo listando os elementos que a página precisa.
2. Desenhe em `<canvas>` ajustado ao `devicePixelRatio`, e redimensione em `resize` e no evento `slidechange` (o canvas só tem tamanho quando o slide aparece).
3. Leia as cores das variáveis CSS (`--sim-road`, `--sim-car`, `--sim-mark`, `--sim-line`, `--sim-grid`, `--sim-text`, `--sim-muted`), nunca fixe cores no JS.
4. Controles grandes (mínimo 44 px de altura) e funcionando com toque. Deslizar sobre `input`, `canvas` e botões não troca de slide.
5. Valores mostrados com `tex()` e vírgula decimal (`toLocaleString('pt-BR')`).
6. Prefira motores reutilizáveis (pista 1D, gráficos, trajetória 2D, corpo livre, barras de energia, órbitas, partículas, ondas, raios de luz, campos e circuitos). A lista com as aulas atendidas por cada um está em `planejamento-por-topico.md`.

Layout comum das simulações de energia: `.sim-ep` (cena `canvas.cena` + painel; gráfico opcional `canvas.graf`). Gráfico de barras estático em HTML: `.barras` com `.linha`, `.barra` (`--cor`) e `.val`.

### Figuras nos slides montados por `montar_aula.py`

No fim da fonte da aula: `from figuras_1serie import FIG` e `SLIDES = figuras(SLIDES, {"rótulo do slide": FIG["chave"]})`.
- Slide sem fórmula: a figura ocupa a coluna da direita.
- Slide com fórmula: a figura vai para o fim da coluna de texto (`.fig-esq`, até 30vh). Se o slide não couber, use `(FIG["x"], "p")` (24vh) ou `"pp"` (18vh); `"m"` põe uma miniatura acima da fórmula. Antes de encolher demais, prefira enxugar o texto sem perder conceito.

### Figuras em aulas escritas à mão

`ferramentas/inserir_figura.py` põe um SVG num slide pelo `aria-label` (modos `esq`, `lado`, `cartoes`). Para várias aulas de uma vez, escreva um plano como `ferramentas/desenhos/plano_2serie.py` e rode `python3 ferramentas/desenhos/ilustrar.py <plano>`: ele parte do HTML registrado no git, insere e reduz a figura até o slide caber no projetor (ou desiste e avisa). Não ponha figura em slide que já tem simulação (`data-termico`, `data-som`…). Figuras de cada série: `aulas/fontes/figuras_1serie.py`, `figuras_2serie.py`, `figuras_3serie.py`.

## Figuras de apoio nos slides de conceito (`ferramentas/visuais.py`)

Slide de conceito não fica só com texto: a coluna da direita nunca fica vazia. As figuras de apoio ficam em
`aulas/fontes/visuais_2.py` e `visuais_3.py`, num dicionário `VIS = {slug: {aria-label do slide: svg ou (svg, modo)}}`.

- `montar_aula.py` encaixa as figuras sozinho ao montar a aula. Nas aulas escritas à mão, rode
  `python3 ferramentas/visuais.py <slug>` (pode rodar de novo: a figura antiga é trocada, não duplicada).
- Onde entra: coluna vazia → ocupa a coluna; slide com fórmula → fim da coluna de texto (ou modo `'m'`, pequena acima
  da fórmula); slide sem colunas → o texto vai para a esquerda e a figura para a direita. Slide já cheio: não põe nada.
- Tamanhos: figura de coluna com `viewBox="0 0 320 250"`; figura `'m'` com `viewBox="0 0 300 120"`. Texto de no mínimo 11.
- Sempre rode o teste: se o slide passar a rolar no projetor, tire a figura ou encurte o texto.

### Animações leves nas figuras

Classes em `aula.css` (todas param com "reduzir movimento" do sistema). Use com `anim(svg, classe, estilo)` de `figuras.py`:
`an-gira` (devagar), `an-gira-r` (rápido), `an-vira` (espira girando vista de lado), `an-pulsa`, `an-pisca`,
`an-vaivem` (`--dx`), `an-sobe` (`--dy`), `an-balanca` (agulha), atrasos `an-d1`…`an-d3`.
`fluxo(d, cor)` desenha um tracejado que anda (corrente, luz, calor, campo). `no_caminho(d, peça, dur, atraso, gira)`
leva uma peça por um caminho (elétron no fio, planeta na órbita); com `gira=True` a peça vira junto (setas de v e F).
Movimento lento e contínuo; nada que pisque rápido.

## Leituras e botões estáveis

`aula.js` impede que a tela pule: a altura das leituras (`.pista-leitura`, `.readout`, `[data-leitura]`) só cresce
enquanto o slide está aberto, e botões que trocam de rótulo (▶ Iniciar ↔ ❚❚ Pausar) guardam a maior largura.
Nas simulações novas: não reescreva a leitura a cada quadro se o texto não mudou; números que mudam o tempo todo,
no máximo 4 vezes por segundo; textos de estado (aproximando/parado) só trocam depois de o estado durar ~0,3 s.
