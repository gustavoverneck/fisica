"""
Fonte dos materiais de "notacao-cientifica".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/notacao_cientifica.py
Fórmulas: LaTeX entre $...$. Negrito: **texto**. Parágrafos: linha em branco (\n\n).
"""
SLUG = "notacao-cientifica"
SERIE = "1-serie"
TEMA = "Notação científica e ordem de grandeza"
CODIGOS = "EM13CNT301FISa/ES · EM13CNT204FISa/ES (1ª série · Integral); EM13CNT301FISa/ES (1ª série · Técnico)"

Q = [
 # (enunciado, alternativas ou None, resposta, resolução)
 ("A distância média entre a Terra e a Lua é de cerca de 384 000 km. Em notação científica, essa distância é:",
  ["$3{,}84 \\times 10^{5}$ km", "$38{,}4 \\times 10^{4}$ km", "$3{,}84 \\times 10^{-5}$ km", "$384 \\times 10^{3}$ km", "$3{,}84 \\times 10^{6}$ km"],
  "A", "A vírgula anda 5 casas para a esquerda: $384\\,000 = 3{,}84 \\times 10^{5}$. As alternativas B e D têm o mesmo valor, mas o coeficiente não está entre 1 e 10."),
 ("Uma folha de papel comum tem espessura de cerca de 0,0001 m. Em notação científica, isso é:",
  ["$1 \\times 10^{4}$ m", "$1 \\times 10^{-3}$ m", "$1 \\times 10^{-4}$ m", "$1 \\times 10^{-5}$ m", "$10 \\times 10^{-5}$ m"],
  "C", "A vírgula anda 4 casas para a direita até o algarismo 1, então o expoente é $-4$."),
 ("Qual dos números abaixo **não** está escrito em notação científica?",
  ["$2{,}5 \\times 10^{3}$", "$9{,}99 \\times 10^{-2}$", "$12 \\times 10^{4}$", "$1{,}0 \\times 10^{0}$", "$7 \\times 10^{8}$"],
  "C", "O coeficiente 12 é maior que 10. O correto seria $1{,}2 \\times 10^{5}$."),
 ("A luz viaja no vácuo a $3{,}0 \\times 10^{8}$ m/s. Como 1 km = $10^{3}$ m, essa velocidade em km/s é:",
  ["$3{,}0 \\times 10^{5}$ km/s", "$3{,}0 \\times 10^{11}$ km/s", "$3{,}0 \\times 10^{2}$ km/s", "$3{,}0 \\times 10^{6}$ km/s", "$3{,}0 \\times 10^{4}$ km/s"],
  "A", "Dividir por $10^{3}$ subtrai 3 do expoente: $3{,}0 \\times 10^{8-3} = 3{,}0 \\times 10^{5}$ km/s."),
 ("Um vírus mede cerca de $1 \\times 10^{-7}$ m, e uma célula, cerca de $1 \\times 10^{-5}$ m. Quantos vírus enfileirados teriam o tamanho de uma célula?",
  ["2", "10", "100", "1 000", "$10^{12}$"],
  "C", "$\\dfrac{10^{-5}}{10^{-7}} = 10^{-5-(-7)} = 10^{2} = 100$."),
 ("Segundo o Censo de 2022, o Brasil tem cerca de 203 milhões de habitantes. A ordem de grandeza da população brasileira é:",
  ["$10^{6}$", "$10^{7}$", "$10^{8}$", "$10^{9}$", "$10^{10}$"],
  "C", "$203\\,000\\,000 = 2{,}03 \\times 10^{8}$. Como $2{,}03 < 3{,}16$, a ordem de grandeza é $10^{8}$."),
 ("Um dia tem 86 400 segundos. A ordem de grandeza do número de segundos em um dia é:",
  ["$10^{3}$", "$10^{4}$", "$10^{5}$", "$10^{6}$", "$10^{7}$"],
  "C", "$86\\,400 = 8{,}64 \\times 10^{4}$. Como $8{,}64 \\ge 3{,}16$, arredondamos para cima: $10^{5}$."),
 ("Durante as missões Apollo, astronautas deixaram espelhos na superfície da Lua. Hoje, cientistas disparam um laser da Terra, que bate nesses espelhos e volta. A distância Terra–Lua é de cerca de $3{,}84 \\times 10^{8}$ m, e a luz viaja a $3{,}0 \\times 10^{8}$ m/s.\n\na) Quanto tempo a luz leva para ir da Terra até a Lua?\n\nb) Quanto tempo leva a viagem de ida e volta?",
  None, None,
  "a) $t = \\dfrac{d}{v} = \\dfrac{3{,}84 \\times 10^{8}}{3{,}0 \\times 10^{8}} = 1{,}28$ s.\n\nb) Ida e volta é o dobro: $2 \\times 1{,}28 = 2{,}56$ s.\n\n**Critérios:** a) usar $t = d/v$ e dividir as potências corretamente (60%); b) dobrar o tempo (40%)."),
 ("Uma pessoa em repouso respira cerca de 15 vezes por minuto.\n\na) Estime quantas vezes ela respira em um dia. Escreva o resultado em notação científica.\n\nb) Estime quantas vezes ela respira em um ano.\n\nc) Qual é a ordem de grandeza do resultado do item b?",
  None, None,
  "a) $15 \\times 60 \\times 24 = 21\\,600 = 2{,}16 \\times 10^{4}$ vezes por dia.\n\nb) $2{,}16 \\times 10^{4} \\times 365 \\approx 7{,}9 \\times 10^{6}$ vezes por ano.\n\nc) Como $7{,}9 \\ge 3{,}16$, a ordem de grandeza é $10^{7}$.\n\n**Critérios:** a) conta e notação corretas (30%); b) multiplicação por 365 com resultado entre $7 \\times 10^{6}$ e $8 \\times 10^{6}$ (40%); c) aplicar a regra do 3,16 (30%). Aceite estimativas por arredondamento coerente."),
 ("A Terceira Ponte, que liga Vitória a Vila Velha, tem cerca de 3,3 km de comprimento.\n\na) Escreva esse comprimento em metros, em notação científica.\n\nb) Escreva esse comprimento em milímetros, em notação científica (1 m = $10^{3}$ mm).\n\nc) Quantas formigas de 3 mm de comprimento, enfileiradas, seriam necessárias para atravessar a ponte?",
  None, None,
  "a) $3{,}3$ km $= 3{,}3 \\times 10^{3}$ m.\n\nb) $3{,}3 \\times 10^{3} \\times 10^{3} = 3{,}3 \\times 10^{6}$ mm.\n\nc) $\\dfrac{3{,}3 \\times 10^{6}}{3} = 1{,}1 \\times 10^{6}$, ou seja, cerca de 1,1 milhão de formigas.\n\n**Critérios:** a) conversão correta (30%); b) soma dos expoentes (30%); c) divisão e resultado em notação científica (40%)."),
]

QUADRO = r"""
## NOTAÇÃO CIENTÍFICA

$N = a \times 10^{n}$, com $1 \le a < 10$ e $n$ inteiro

- Vírgula andou para a **esquerda** → $n$ positivo (número grande)
- Vírgula andou para a **direita** → $n$ negativo (número pequeno)

Exemplos:

- $150\,000\,000\,000 \text{ m} = 1{,}5 \times 10^{11} \text{ m}$ (Terra–Sol)
- $0{,}0001 \text{ m} = 1 \times 10^{-4} \text{ m}$ (fio de cabelo)

Cuidado: $10^{-3} = 0{,}001$ é **positivo**; $45 \times 10^{3}$ **não** está em notação científica ($= 4{,}5 \times 10^{4}$)

## OPERAÇÕES

$10^{m} \times 10^{n} = 10^{m+n}$  e  $10^{m} \div 10^{n} = 10^{m-n}$

Exemplo: $(2 \times 10^{3}) \times (4 \times 10^{5}) = 8 \times 10^{8}$

## ORDEM DE GRANDEZA (OG)

Escreva $a \times 10^{n}$ e compare $a$ com $\sqrt{10} \approx 3{,}16$:

- $a < 3{,}16$ → OG $= 10^{n}$
- $a \ge 3{,}16$ → OG $= 10^{n+1}$

Exemplo: massa da Terra $5{,}97 \times 10^{24}$ kg → OG $= 10^{25}$ kg

## ESQUEMA: RÉGUA DE POTÊNCIAS DE 10 (em metros)

átomo $10^{-10}$ · cabelo $10^{-4}$ · pessoa $10^{0}$ · Terra $10^{7}$ · Terra–Sol $10^{11}$

## EXEMPLO RÁPIDO

Luz do Sol até a Terra: $t = \dfrac{1{,}5 \times 10^{11}}{3{,}0 \times 10^{8}} = 5{,}0 \times 10^{2} \text{ s} \approx 8 \text{ min}$
"""

RODAPE = "Cabe em um quadro. Copie na ordem: definição, operações, ordem de grandeza, esquema e exemplo."
