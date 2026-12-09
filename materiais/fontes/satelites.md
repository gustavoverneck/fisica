# Guia do professor · Satélites, órbitas e velocidade de escape

**Objetivo:** Calcular a velocidade e o período de satélites, explicar o satélite geoestacionário e a velocidade de escape.

**Pré-requisitos:** Gravitação universal, MCU e força centrípeta.

## Conteúdo de quadro · Quadro 1 · Satélites em órbita

## Satélites

**Satélite:** corpo em órbita em volta de outro (natural, como a Lua, ou artificial).

Na órbita circular, a **gravidade faz o papel de força centrípeta**:


<svg viewBox="0 0 330 110" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><circle cx="110" cy="55" r="30" stroke="#111" stroke-width="2" fill="none"/><text x="110" y="60" text-anchor="middle" font-size="12" font-weight="normal">Terra</text><circle cx="110" cy="55" r="50" stroke="#111" stroke-width="2" fill="none"/><circle cx="160" cy="55" r="5" stroke="#111" stroke-width="2" fill="#111"/><path d="M160 55L160 18" stroke="#111" stroke-width="2"/><path d="M160 18L162.7 24.4L157.3 24.4z" fill="#111"/><path d="M155 55L135 55" stroke="#111" stroke-width="2"/><path d="M135 55L141.4 52.3L141.4 57.7z" fill="#111"/><text x="166" y="24" text-anchor="start" font-size="12" font-weight="normal">v</text><text x="150" y="72" text-anchor="start" font-size="12" font-weight="normal">F</text><text x="250" y="40" text-anchor="middle" font-size="12" font-weight="normal">gravidade =</text><text x="250" y="58" text-anchor="middle" font-size="12" font-weight="normal">força centrípeta</text><text x="250" y="84" text-anchor="middle" font-size="12" font-weight="normal">v = √(GM/r)</text></svg>


$$\frac{G\,M\,m}{r^2} = \frac{m\,v^2}{r} \Rightarrow v = \sqrt{\frac{G\,M}{r}} \qquad T = \frac{2\pi r}{v}$$

- $r$: distância ao **centro** da Terra = raio da Terra (cerca de 6 370 km) + altitude
- $M$: massa da Terra; $GM \approx 3{,}99 \times 10^{14}$ m³/s²
- A massa do satélite **não importa**.
- **Mais alto → mais lento e período maior.**

**Exemplo.** Estação espacial a cerca de 400 km ($r \approx 6{,}77 \times 10^6$ m): $v = \sqrt{3{,}99 \times 10^{14}/6{,}77 \times 10^6} \approx 7{,}7$ km/s; uma volta em cerca de 92 min (umas 16 voltas por dia).


## Conteúdo de quadro · Quadro 2 · Geoestacionário e escape

## Órbitas especiais

**Geoestacionário:** período de cerca de 24 h (um dia sidéreo), no plano do equador e no mesmo sentido da rotação da Terra: fica **parado em relação ao chão**, a cerca de 36 000 km de altitude. Usado em TV por satélite e meteorologia.

**Satélites de GPS:** cerca de 20 000 km de altitude, uma volta a cada 12 h.

**Imponderabilidade:** os astronautas flutuam porque **estão em queda livre** junto com a nave, e não porque "não há gravidade".

**Velocidade de escape:** velocidade mínima para sair da Terra e não voltar (sem motor):

$$v_e = \sqrt{\frac{2\,G\,M}{R}} \approx 11{,}2\ \text{km/s (Terra)}$$

- Não depende da massa do objeto. É maior em planetas de mais massa.

**Atenção:** some o raio da Terra à altitude · km/s × 3 600 = km/h.


## Dúvidas comuns dos alunos

**“Por que o satélite não cai?”** Ele cai o tempo todo, mas sua velocidade lateral é tão grande que a Terra se curva embaixo dele na mesma medida: é uma queda contínua em volta da Terra.

**“Satélite mais pesado precisa ir mais rápido?”** Não. Na fórmula $v = \sqrt{GM/r}$ a massa do satélite cancela: na mesma altura, todos vão na mesma velocidade.

**“O geoestacionário está parado no céu?”** Parece parado para quem está no chão, mas viaja a cerca de 3 km/s, acompanhando a rotação da Terra.

**“Por que os astronautas flutuam se ainda há gravidade?”** Eles e a estação caem juntos com a mesma aceleração. Sem chão empurrando, não sentem o peso (imponderabilidade).

**“Foguete precisa atingir 11,2 km/s para entrar em órbita?”** Não. Para órbita baixa bastam cerca de 7,8 km/s. 11,2 km/s é para escapar da Terra de vez.

## Exemplos extras

**Extra 1.** Um satélite geoestacionário está a $r \approx 4{,}22 \times 10^7$ m do centro da Terra e tem período de 86 164 s. Qual a sua velocidade?

*Resolução:* $v = 2\pi r/T = 2\pi \cdot 4{,}22 \times 10^7/86\,164 \approx 3{,}1 \times 10^3$ m/s (cerca de 3,1 km/s).

**Extra 2.** Calcule a velocidade de escape da Lua ($M = 7{,}35 \times 10^{22}$ kg, $R = 1{,}74 \times 10^6$ m).

*Resolução:* $v_e = \sqrt{2 \cdot 6{,}67 \times 10^{-11} \cdot 7{,}35 \times 10^{22}/1{,}74 \times 10^6} \approx 2{,}4 \times 10^3$ m/s (cerca de 2,4 km/s, bem menos que na Terra).

## Atividade experimental investigativa · Órbitas que seguem uma regra

*Tempo:* 1 período em grupos de 4

**Pergunta investigativa**

Satélites a alturas diferentes obedecem a uma relação entre período e distância, como os planetas?

**Hipóteses que costumam aparecer**

- "Satélites mais altos são mais rápidos."
- "Não há relação, cada um tem a sua."
- "Vale a 3ª lei de Kepler, com outra constante."

**Materiais**

Dados (valores aproximados): estação espacial, altitude 400 km, período 92 min; GPS, 20 200 km, 11,97 h; geoestacionário, 35 786 km, 23,93 h; Lua, distância média ao centro 384 400 km, 27,3 dias. Raio da Terra: 6 371 km. Calculadora.

**Segurança**

Atividade segura.

**Procedimento**

1. Calcule $r$ = raio da Terra + altitude (para a Lua já é a distância ao centro), em metros.
2. Converta os períodos para segundos.
3. Calcule $v = 2\pi r/T$ para cada um.
4. Calcule $T^2/r^3$ para cada um.

| Satélite | r (m) | T (s) | v (km/s) | T²/r³ (s²/m³) |
|---|---|---|---|---|
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |

**Análise dos dados**

1. Quem é mais rápido: o satélite mais baixo ou o mais alto?
2. $T^2/r^3$ ficou constante? Compare com $4\pi^2/GM \approx 9{,}9 \times 10^{-14}$ s²/m³.
3. Por que a constante é diferente da dos planetas em volta do Sol?
4. A que altura deveria ficar um satélite com período de 6 h?

**O que se espera encontrar**

Velocidades: cerca de 7,7 km/s (estação), 3,9 km/s (GPS), 3,1 km/s (geoestacionário), 1,0 km/s (Lua): mais alto, mais lento. $T^2/r^3$ fica perto de $9{,}9 \times 10^{-14}$ s²/m³ em todos (diferenças de cerca de 1%, por arredondamentos). A constante depende da massa do astro central (Terra, não Sol).

**Retomada dos conceitos**

- **Gravidade como força centrípeta:** $v = \sqrt{GM/r}$.
- **3ª lei de Kepler** vale para qualquer sistema.
- **Análise de dados** com notação científica.

**Sem laboratório**

A atividade já é de dados. Para complementar, use a simulação de satélites: lance com velocidades diferentes e encontre a velocidade da órbita circular e a de escape.

## Sem projetor (plano B)

Desenhe o satélite com as setas de velocidade e gravidade (Quadro 1) e o canhão de Newton. Calcule com a turma o número de voltas por dia da estação espacial.

## Pergunta de saída

"Se um satélite sobe para uma órbita mais alta, ele fica mais rápido ou mais lento?" (Mais lento, com período maior.)

---
```
EEEFM Jesus Cristo Rei
Disciplina: Física  Turma: ________  Data: ___/___/____
Professor(a): Gustavo  Aluno(a): ________________________
```

# Lista de exercícios · Satélites, órbitas e velocidade de escape

Habilidades: EM13CNT204 · EM13CNT209FIS/ES · EM13CNT302 (2ª série · Integral e Técnico · 1º tri)

**1.** Num satélite em órbita circular, a força que faz o papel de centrípeta é:

A) o empuxo dos motores.  
B) a atração gravitacional da Terra.  
C) a força centrífuga.  
D) a resistência do ar.  
E) a força magnética.  

**2.** A velocidade necessária para um satélite ficar em órbita circular:

A) aumenta com a massa do satélite.  
B) não depende da massa do satélite.  
C) é a mesma em qualquer altitude.  
D) é maior em órbitas mais altas.  
E) é zero.  

**3.** Comparando um satélite a 400 km com outro a 20 200 km de altitude, o mais alto tem:

A) maior velocidade e menor período.  
B) menor velocidade e maior período.  
C) a mesma velocidade.  
D) o mesmo período.  
E) período zero.  

**4.** Um satélite geoestacionário:

A) está parado no espaço.  
B) dá uma volta por dia, sobre o equador, acompanhando a rotação da Terra.  
C) fica a 400 km de altitude.  
D) dá 16 voltas por dia.  
E) precisa de motor sempre ligado.  

**5.** Os satélites do GPS, a cerca de 20 200 km de altitude, dão aproximadamente:

A) uma volta por dia.  
B) duas voltas por dia.  
C) 16 voltas por dia.  
D) uma volta por mês.  
E) uma volta por hora.  

**6.** A velocidade de escape da Terra (cerca de 11,2 km/s) é a velocidade mínima, a partir da superfície e sem ar, para que um objeto:

A) entre em órbita baixa.  
B) não volte mais para a Terra.  
C) chegue à Lua em um dia.  
D) pare no espaço.  
E) flutue.  

**7.** Dentro de uma estação espacial em órbita, um astronauta flutua porque:

A) a gravidade lá é zero.  
B) ele e a estação estão em queda livre juntos.  
C) o ar da estação o sustenta.  
D) a Lua o atrai para cima.  
E) a estação gira muito devagar.  

**8.** Um satélite está em órbita circular a $r = 7{,}0 \times 10^6$ m do centro da Terra ($GM = 4{,}0 \times 10^{14}$ m³/s², $\pi \approx 3{,}14$).

a) Calcule sua velocidade.

b) Calcule seu período, em minutos.

_Espaço para a resolução._

**9.** Explique por que um satélite não precisa manter o motor ligado para continuar em órbita, usando as ideias de inércia e de queda livre.

_Espaço para a resolução._

**10.** A velocidade de escape da Lua é cerca de 2,4 km/s, e a da Terra, 11,2 km/s. Explique por que é mais fácil lançar uma nave da Lua do que da Terra e cite uma consequência para missões espaciais.

_Espaço para a resolução._

---

# Gabarito e resolução · Satélites, órbitas e velocidade de escape

**1.** **B.** A gravidade aponta para o centro da Terra.

**2.** **B.** $v = \sqrt{GM/r}$: a massa do satélite se cancela.

**3.** **B.** Mais alto: gravidade menor, menor $v$ e caminho maior.

**4.** **B.** Período de 23 h 56 min, a cerca de 35 786 km de altitude.

**5.** **B.** Período de cerca de 12 h (11 h 58 min).

**6.** **B.** Energia cinética suficiente para vencer a atração gravitacional.

**7.** **B.** A 400 km a gravidade ainda é cerca de 89% da superfície.

**8.** a) $v = \sqrt{4{,}0 \times 10^{14} / 7{,}0 \times 10^6} \approx 7{,}6 \times 10^3$ m/s.

b) $T = 2\pi r / v \approx 4{,}4 \times 10^7 / 7{,}6 \times 10^3 \approx 5{,}8 \times 10^3$ s $\approx 97$ min.

**Critérios:** a) 50%; b) 50%.

**9.** Por inércia, o satélite tende a seguir em linha reta com a velocidade que tem. A gravidade o puxa continuamente para a Terra, curvando a trajetória (queda livre). Com a velocidade certa, essa queda o mantém em volta da Terra sem motor; motores só corrigem pequenos desvios.

**Critérios:** inércia (40%); gravidade como centrípeta/queda (60%).

**10.** A Lua tem massa muito menor, e a atração gravitacional na sua superfície é mais fraca; por isso a velocidade de escape é menor e é preciso menos energia (menos combustível). Consequência: naves que saem da Lua (ou bases futuras lá) precisam de foguetes bem menores que os da Terra.

**Critérios:** relação com a massa/gravidade (60%); consequência (40%).
