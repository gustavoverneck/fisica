# 09 · Ensino superior: derivações passo a passo

A área de ensino superior (`superior/`) deduz, de forma explícita, as equações da física da graduação. O público agora é o estudante universitário (ou o aluno do médio curioso): pode haver cálculo, mas **nenhum passo é pulado**. Este conteúdo foi pensado para, no futuro, virar um **livro**: por isso o texto fica em fontes Markdown e as páginas são geradas.

## Organização

```
assets/data/superior.js        catálogo: ÁREA → CAPÍTULO → DERIVAÇÃO (= sumário do livro)
superior/index.html            página central (grade de áreas, atalhos de capítulo, busca, filtro por nível)
superior/fontes/<área>/<id>.md fonte de cada derivação (o que se edita)
superior/<área>/<id>.html      página gerada (não editar à mão)
superior/livro.html (.pdf)     rascunho do livro com todas as derivações publicadas
assets/css/superior.css        visual da área (mesma identidade do site, texto corrido)
assets/js/superior-indice.js   página central
assets/js/derivacao.js         páginas de derivação (KaTeX, destaque de equação citada)
ferramentas/montar_superior.py gera páginas e livro (--pdf também gera o PDF)
ferramentas/testar_superior.py teste no computador e no celular
```

- **Áreas:** Matemática para a física, Mecânica clássica, Fluidos e ondas, Termodinâmica e física estatística, Eletromagnetismo, Óptica, Relatividade, Física quântica e moderna, Astrofísica e cosmologia. A ordem segue a de um curso de bacharelado.
- **Capítulos:** a ordem interna faz cada derivação se apoiar nas anteriores. O catálogo é a única fonte de título, equação final, nível, pré-requisitos e ordem; a fonte `.md` não repete esses dados.
- **Níveis:** 1 Básico (Física I a IV), 2 Intermediário (disciplinas de meio de curso), 3 Avançado (Mecânica analítica, Quântica, Relatividade geral).
- **Pré-requisitos (`pre`):** ids de outras derivações; o montador recusa id inexistente. As páginas mostram "Antes, convém ler" e, ao contrário, "Onde este resultado é usado".
- **Ponte com o ensino médio (`em`):** caminho da aula do médio sobre o mesmo tema. A página da derivação e o cartão no catálogo ganham o selo "Ensino médio".
- Derivação sem `pagina` aparece como "em breve". Para publicar, escreva a fonte e acrescente `P("<área>", "<id>")` no catálogo.

## Como escrever uma derivação

Estrutura obrigatória da fonte (`superior/fontes/<área>/<id>.md`):

```
---
id: <id>
---

Parágrafo curto: o que vamos mostrar e qual é a ideia central.

## Hipóteses

- Lista explícita de tudo o que é suposto (sistema, simplificações, condições iniciais).

## Derivação

:::passo Título curto do passo
Texto do passo. Cada equação importante é numerada:

$$v = v_0 + a\,t$$ {#v-t}

Por quê: justificativa do passo (definição, lei física, teorema matemático, aproximação e o seu erro).
:::

(mais passos; cite equações com @v-t, que vira "(2)" com link)

:::confere Conferências
- Unidades de cada termo.
- Casos-limite ou particulares que recuperam resultados conhecidos.
- Um exemplo numérico, conferido rodando o cálculo.
- Validade da aproximação, quando houver.
:::

## Ponte com o ensino médio      (se houver)
```

Regras:

1. **Um passo, uma ideia.** Se um passo usa duas leis, divida em dois. Álgebra longa aparece, linha a linha; "após algumas manipulações" não existe.
2. **Todo passo tem "Por quê:"**, dizendo qual definição, lei ou teorema foi usado e onde entra cada hipótese.
3. **Aproximações com o tamanho do erro** (por exemplo, $\text{sen}\,\theta \approx \theta$ com erro relativo de cerca de $\theta^2/6$).
4. **Conferir com o computador:** rode a álgebra (sympy) e os números antes de publicar, como nas aulas. Resultados numéricos não triviais (integrais elípticas, constantes) também são calculados.
5. **Notação** consistente no site inteiro: vetores com seta, derivada temporal com ponto, $\text{sen}$ em português, vírgula decimal nos números ($9{,}81$), unidades do SI.
6. **Equações que cabem no celular:** quebre igualdades longas em linhas com `\begin{aligned} ... \end{aligned}` (alinhando no `=`), ou em duas equações. O teste reprova fórmula mais larga que 390 px. No catálogo, separe resultados diferentes com `\qquad`: na página e no cartão, cada um vai para uma linha.
9. **Justificativa:** escreva "Por quê:" seguido do texto; o montador põe a primeira letra em maiúscula dentro do "Por que este passo vale?".
7. **Direitos autorais:** as derivações são clássicas, mas o texto, a ordem dos passos e os exemplos são escritos com palavras próprias; não copie livros-texto. Fatos históricos seguem a regra 7 do AGENTS.md.
10. **Figuras e exemplos visuais, sempre que possível** (pedido do professor): toda ideia geométrica, gráfico, decomposição de forças, área sob curva ou aproximação ganha uma figura com setas, marcações (ângulos, ângulo reto, alturas tracejadas) e, quando ajudar, controles para o leitor mexer. Use as cores fixas: $\vec A$ azul, $\vec B$ vermelho, resultado verde ou roxo; leituras numéricas embaixo da figura; legenda de cores na leitura quando houver muitas setas. Na fonte, escreva um bloco `:::figura <nome> Título` com a legenda dentro; o desenho é a função `FIGURAS.<nome>` em `assets/js/derivacao.js` (SVG, com arrastar, controle deslizante e teclado; leituras com números de largura fixa). O estado inicial da figura é o que sai no livro em PDF. Figuras já prontas: `projecao`, `triangulo`, `paralelogramo`, `ciclo-versores`, `muv-area`, `frenagem`, `pendulo-forcas`, `seno-angulo`, `dois-pendulos`. Para uma nova, comece copiando a mais parecida; use os auxiliares `controles`, `grafico`, `arrasta` e `seta`.
8. Mais de um caminho para o mesmo resultado é bem-vindo quando ensina algo (ver `torricelli.md`: eliminar o tempo, regra da cadeia e energia).

## Publicar

```
python3 ferramentas/montar_superior.py          # gera as páginas e superior/livro.html
python3 ferramentas/montar_superior.py --pdf    # idem, mais superior/livro.pdf
python3 ferramentas/testar_superior.py --fotos /tmp/sup
python3 ferramentas/atualizar_versao.py         # se mudou CSS, JS ou o catálogo
```

Só publique com "RESULTADO: tudo certo". O teste reprova erro do KaTeX, rolagem horizontal da página, fórmula mais larga que o celular, link quebrado e qualquer pedido para fora do site.

## Rumo ao livro

O livro segue a ordem do catálogo: cada área é uma parte, cada capítulo um capítulo, cada derivação uma seção numerada; as equações recebem o número da seção, por exemplo (3.4). `superior/livro.html` já é esse rascunho, com sumário, e `--pdf` gera o PDF em A4. **Por decisão do professor, o rascunho ainda não tem link no site:** não acrescente link para ele na página central nem nas derivações até ele pedir. Como o texto está em Markdown com LaTeX, ele também pode ser convertido para LaTeX (por exemplo com pandoc) quando chegar a hora de diagramar o livro de verdade.
