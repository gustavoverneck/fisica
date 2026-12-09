# Guia do professor · Notação científica e ordem de grandeza

**Objetivo:** Escrever números em notação científica, operar com potências de 10 e estimar ordens de grandeza.

**Pré-requisitos:** Potências; multiplicação e divisão de decimais.

## Conteúdo de quadro · Quadro 1 · Notação científica

## Notação científica

$$N = a \times 10^{n} \qquad 1 \le a < 10, \ n \text{ inteiro}$$

- Conte quantas casas a vírgula andou:
  - andou para a **esquerda** → $n$ **positivo** (número grande);
  - andou para a **direita** → $n$ **negativo** (número pequeno).

**Exemplos.**

- $150\,000\,000\,000$ m $= 1{,}5 \times 10^{11}$ m (distância Terra–Sol)
- $0{,}0001$ m $= 1 \times 10^{-4}$ m (espessura de um fio de cabelo)
- $45 \times 10^{3}$ **não** está em notação científica: $= 4{,}5 \times 10^{4}$

## Operações

$$10^{m} \times 10^{n} = 10^{m+n} \qquad \frac{10^{m}}{10^{n}} = 10^{m-n}$$

- Multiplique (ou divida) os números da frente e **some** (ou subtraia) os expoentes; depois ajuste para $1 \le a < 10$.
- $(2 \times 10^{3}) \times (4 \times 10^{5}) = 8 \times 10^{8}$
- $(6 \times 10^{8}) \div (3 \times 10^{2}) = 2 \times 10^{6}$
- $(5 \times 10^{3}) \times (4 \times 10^{2}) = 20 \times 10^{5} = 2 \times 10^{6}$

## Ordem de grandeza (OG)

A potência de 10 **mais próxima** do valor. Escreva $a \times 10^n$ e compare $a$ com $\sqrt{10} \approx 3{,}16$:

- $a < 3{,}16$ → OG $= 10^{n}$
- $a \ge 3{,}16$ → OG $= 10^{n+1}$

**Exemplo.** Massa da Terra: $5{,}97 \times 10^{24}$ kg → OG $= 10^{25}$ kg.

## Régua de potências de 10 (em metros)


<svg viewBox="0 0 330 60" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><path d="M10 30L320 30" stroke="#111" stroke-width="2"/><path d="M320 30L313.6 32.7L313.6 27.3z" fill="#111"/><path d="M25 24L25 36" stroke="#111" stroke-width="1.5"/><text x="25" y="18" text-anchor="middle" font-size="10" font-weight="normal">10⁻¹⁰</text><text x="25" y="52" text-anchor="middle" font-size="9" font-weight="normal">átomo</text><path d="M90 24L90 36" stroke="#111" stroke-width="1.5"/><text x="90" y="18" text-anchor="middle" font-size="10" font-weight="normal">10⁻⁴</text><text x="90" y="52" text-anchor="middle" font-size="9" font-weight="normal">cabelo</text><path d="M150 24L150 36" stroke="#111" stroke-width="1.5"/><text x="150" y="18" text-anchor="middle" font-size="10" font-weight="normal">10⁰</text><text x="150" y="52" text-anchor="middle" font-size="9" font-weight="normal">pessoa</text><path d="M220 24L220 36" stroke="#111" stroke-width="1.5"/><text x="220" y="18" text-anchor="middle" font-size="10" font-weight="normal">10⁷</text><text x="220" y="52" text-anchor="middle" font-size="9" font-weight="normal">Terra</text><path d="M290 24L290 36" stroke="#111" stroke-width="1.5"/><text x="290" y="18" text-anchor="middle" font-size="10" font-weight="normal">10¹¹</text><text x="290" y="52" text-anchor="middle" font-size="9" font-weight="normal">Terra–Sol</text></svg>


**Exemplo.** Tempo da luz do Sol até a Terra: $t = \dfrac{1{,}5 \times 10^{11}}{3{,}0 \times 10^{8}} = 0{,}5 \times 10^{3} = 5{,}0 \times 10^{2}$ s $\approx 8$ min.

**Atenção:** $10^{-3} = 0{,}001$ é **positivo** · $10^0 = 1$ · na calculadora, "E" significa "vezes 10 elevado a".


## Dúvidas comuns dos alunos

**“Expoente negativo quer dizer número negativo?”** Não. $10^{-3} = 0{,}001$, um número positivo e pequeno. O sinal do expoente diz para que lado a vírgula andou.

**“Por que $1 \le a < 10$?”** É uma convenção: assim cada número tem um único jeito de ser escrito e fica fácil comparar tamanhos olhando o expoente.

**“Por que comparar com 3,16 para a ordem de grandeza?”** Porque 3,16 ≈ √10 é o "meio" entre $10^0$ e $10^1$ numa escala de potências: acima disso, o número está mais perto da potência seguinte.

**“Ao multiplicar, somo ou multiplico os expoentes?”** Soma: $10^3 \times 10^5 = 10^8$. Os expoentes só se multiplicam quando se eleva uma potência a outra, $(10^3)^2 = 10^6$.

**“Para que serve isso fora da Física?”** Em química (quantidade de partículas), biologia (tamanho de células), informática (bytes), economia (orçamentos de bilhões).

## Exemplos extras

**Extra 1.** Escreva em notação científica: 0,00045 m e 384 000 km.

*Resolução:* $4{,}5 \times 10^{-4}$ m; $3{,}84 \times 10^{5}$ km.

**Extra 2.** Estime a ordem de grandeza do número de batidas do coração em 70 anos, a 70 batidas por minuto.

*Resolução:* $70 \cdot 60 \cdot 24 \cdot 365 \cdot 70 \approx 2{,}6 \times 10^{9}$; como 2,6 < 3,16, OG $= 10^{9}$ (cerca de bilhões de batidas).

## Atividade experimental investigativa · Medindo o que a régua não mede

*Tempo:* 1 período em grupos de 4

**Pergunta investigativa**

Como medir a espessura de uma folha de papel, se ela é muito menor que o menor traço da régua?

**Hipóteses que costumam aparecer**

- "Não dá para medir com régua."
- "Uma folha tem uns 0,1 mm."
- "Medir muitas folhas juntas dá um resultado melhor."

**Materiais**

Pacote de folhas sulfite (resma de 500 folhas, com a gramatura na embalagem), livro grosso, régua, grãos de arroz, linha de costura, lápis.

**Segurança**

Atividade segura.

**Procedimento**

1. Meça a espessura de 100 folhas apertadas e divida por 100. Repita com 200 e com a resma inteira (500).
2. Faça o mesmo com as páginas de um livro (conte as folhas, não as páginas).
3. Enfileire 20 grãos de arroz encostados, meça e divida por 20.
4. Enrole a linha 20 voltas num lápis, bem juntinhas, meça a largura e calcule a espessura da linha.
5. Escreva todos os resultados em metros e em notação científica.

| Objeto | Medida do conjunto (mm) | Nº de unidades | Medida de 1 (m) | Notação científica |
|---|---|---|---|---|
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |

**Análise dos dados**

1. Por que medir muitas folhas juntas melhora a medida?
2. As medidas com 100, 200 e 500 folhas deram o mesmo valor por folha?
3. Qual a ordem de grandeza da espessura de uma folha? E de um grão de arroz?
4. Quantas folhas seriam necessárias para atingir a altura da sua sala?

**O que se espera encontrar**

Uma folha sulfite comum tem cerca de 0,1 mm = 1 × 10⁻⁴ m (OG 10⁻⁴ m); o arroz, alguns milímetros (OG 10⁻² m). Medir o conjunto divide o erro da régua pelo número de unidades. Para 3 m de altura, cerca de 3 × 10⁴ folhas.

**Retomada dos conceitos**

- **Notação científica** e unidades.
- **Ordem de grandeza** e estimativas.
- Reduzir o erro de medida.

**Sem laboratório**

Use a régua de potências de 10 da aula: posicione 8 objetos (bactéria, celular, prédio, estádio, Lua...) e escreva a ordem de grandeza de cada um.

## Sem projetor (plano B)

Desenhe a régua de potências de 10 (Quadro) e faça um jogo de estimativas: a turma estima e depois calcula (número de grãos num quilo de arroz, segundos num ano).

## Pergunta de saída

"Escreva 0,0072 em notação científica e dê sua ordem de grandeza." ($7{,}2 \times 10^{-3}$; OG $10^{-2}$.)

---
```
EEEFM Jesus Cristo Rei
Disciplina: Física  Turma: ________  Data: ___/___/____
Professor(a): Gustavo  Aluno(a): ________________________
```

# Lista de exercícios · Notação científica e ordem de grandeza

Habilidades: EM13CNT301FISa/ES · EM13CNT204FISa/ES (1ª série · Integral); EM13CNT301FISa/ES (1ª série · Técnico)

**1.** A distância média entre a Terra e a Lua é de cerca de 384 000 km. Em notação científica, essa distância é:

A) $3{,}84 \times 10^{5}$ km  
B) $38{,}4 \times 10^{4}$ km  
C) $3{,}84 \times 10^{-5}$ km  
D) $384 \times 10^{3}$ km  
E) $3{,}84 \times 10^{6}$ km  

**2.** Uma folha de papel comum tem espessura de cerca de 0,0001 m. Em notação científica, isso é:

A) $1 \times 10^{4}$ m  
B) $1 \times 10^{-3}$ m  
C) $1 \times 10^{-4}$ m  
D) $1 \times 10^{-5}$ m  
E) $10 \times 10^{-5}$ m  

**3.** Qual dos números abaixo **não** está escrito em notação científica?

A) $2{,}5 \times 10^{3}$  
B) $9{,}99 \times 10^{-2}$  
C) $12 \times 10^{4}$  
D) $1{,}0 \times 10^{0}$  
E) $7 \times 10^{8}$  

**4.** A luz viaja no vácuo a $3{,}0 \times 10^{8}$ m/s. Como 1 km = $10^{3}$ m, essa velocidade em km/s é:

A) $3{,}0 \times 10^{5}$ km/s  
B) $3{,}0 \times 10^{11}$ km/s  
C) $3{,}0 \times 10^{2}$ km/s  
D) $3{,}0 \times 10^{6}$ km/s  
E) $3{,}0 \times 10^{4}$ km/s  

**5.** Um vírus mede cerca de $1 \times 10^{-7}$ m, e uma célula, cerca de $1 \times 10^{-5}$ m. Quantos vírus enfileirados teriam o tamanho de uma célula?

A) 2  
B) 10  
C) 100  
D) 1 000  
E) $10^{12}$  

**6.** Segundo o Censo de 2022, o Brasil tem cerca de 203 milhões de habitantes. A ordem de grandeza da população brasileira é:

A) $10^{6}$  
B) $10^{7}$  
C) $10^{8}$  
D) $10^{9}$  
E) $10^{10}$  

**7.** Um dia tem 86 400 segundos. A ordem de grandeza do número de segundos em um dia é:

A) $10^{3}$  
B) $10^{4}$  
C) $10^{5}$  
D) $10^{6}$  
E) $10^{7}$  

**8.** Durante as missões Apollo, astronautas deixaram espelhos na superfície da Lua. Hoje, cientistas disparam um laser da Terra, que bate nesses espelhos e volta. A distância Terra–Lua é de cerca de $3{,}84 \times 10^{8}$ m, e a luz viaja a $3{,}0 \times 10^{8}$ m/s.

a) Quanto tempo a luz leva para ir da Terra até a Lua?

b) Quanto tempo leva a viagem de ida e volta?

_Espaço para a resolução._

**9.** Uma pessoa em repouso respira cerca de 15 vezes por minuto.

a) Estime quantas vezes ela respira em um dia. Escreva o resultado em notação científica.

b) Estime quantas vezes ela respira em um ano.

c) Qual é a ordem de grandeza do resultado do item b?

_Espaço para a resolução._

**10.** A Terceira Ponte, que liga Vitória a Vila Velha, tem cerca de 3,3 km de comprimento.

a) Escreva esse comprimento em metros, em notação científica.

b) Escreva esse comprimento em milímetros, em notação científica (1 m = $10^{3}$ mm).

c) Quantas formigas de 3 mm de comprimento, enfileiradas, seriam necessárias para atravessar a ponte?

_Espaço para a resolução._

---

# Gabarito e resolução · Notação científica e ordem de grandeza

**1.** **A.** A vírgula anda 5 casas para a esquerda: $384\,000 = 3{,}84 \times 10^{5}$. As alternativas B e D têm o mesmo valor, mas o coeficiente não está entre 1 e 10.

**2.** **C.** A vírgula anda 4 casas para a direita até o algarismo 1, então o expoente é $-4$.

**3.** **C.** O coeficiente 12 é maior que 10. O correto seria $1{,}2 \times 10^{5}$.

**4.** **A.** Dividir por $10^{3}$ subtrai 3 do expoente: $3{,}0 \times 10^{8-3} = 3{,}0 \times 10^{5}$ km/s.

**5.** **C.** $\dfrac{10^{-5}}{10^{-7}} = 10^{-5-(-7)} = 10^{2} = 100$.

**6.** **C.** $203\,000\,000 = 2{,}03 \times 10^{8}$. Como $2{,}03 < 3{,}16$, a ordem de grandeza é $10^{8}$.

**7.** **C.** $86\,400 = 8{,}64 \times 10^{4}$. Como $8{,}64 \ge 3{,}16$, arredondamos para cima: $10^{5}$.

**8.** a) $t = \dfrac{d}{v} = \dfrac{3{,}84 \times 10^{8}}{3{,}0 \times 10^{8}} = 1{,}28$ s.

b) Ida e volta é o dobro: $2 \times 1{,}28 = 2{,}56$ s.

**Critérios:** a) usar $t = d/v$ e dividir as potências corretamente (60%); b) dobrar o tempo (40%).

**9.** a) $15 \times 60 \times 24 = 21\,600 = 2{,}16 \times 10^{4}$ vezes por dia.

b) $2{,}16 \times 10^{4} \times 365 \approx 7{,}9 \times 10^{6}$ vezes por ano.

c) Como $7{,}9 \ge 3{,}16$, a ordem de grandeza é $10^{7}$.

**Critérios:** a) conta e notação corretas (30%); b) multiplicação por 365 com resultado entre $7 \times 10^{6}$ e $8 \times 10^{6}$ (40%); c) aplicar a regra do 3,16 (30%). Aceite estimativas por arredondamento coerente.

**10.** a) $3{,}3$ km $= 3{,}3 \times 10^{3}$ m.

b) $3{,}3 \times 10^{3} \times 10^{3} = 3{,}3 \times 10^{6}$ mm.

c) $\dfrac{3{,}3 \times 10^{6}}{3} = 1{,}1 \times 10^{6}$, ou seja, cerca de 1,1 milhão de formigas.

**Critérios:** a) conversão correta (30%); b) soma dos expoentes (30%); c) divisão e resultado em notação científica (40%).
