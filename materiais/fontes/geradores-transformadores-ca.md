# Guia do professor · Geradores, transformadores e corrente alternada

**Objetivo:** Explicar como um gerador produz corrente alternada, usar $V_s/V_p = N_s/N_p$ e justificar a transmissão em alta tensão.

**Pré-requisitos:** Indução eletromagnética e Lei de Faraday.

## Conteúdo de quadro · Quadro 1 · Gerador e corrente alternada

## Gerador de corrente alternada

Numa usina, a turbina (água, vapor, vento) faz **bobinas girarem num campo magnético** (ou ímãs girarem dentro de bobinas).

- O ângulo muda → o **fluxo varia** → aparece tensão por **indução** (Faraday).
- A tensão muda de sinal a cada meia volta: **corrente alternada (CA)**, em forma de senoide.


<svg viewBox="0 0 330 80" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><path d="M20 65L310 65" stroke="#111" stroke-width="2"/><path d="M310 65L303.6 67.7L303.6 62.3z" fill="#111"/><path d="M20 65L20 5" stroke="#111" stroke-width="2"/><path d="M20 5L22.7 11.4L17.3 11.4z" fill="#111"/><text x="310" y="79" text-anchor="end" font-size="12" font-weight="normal">t</text><text x="16" y="13" text-anchor="end" font-size="12" font-weight="normal">U</text><path d="M20.0 35.0 L23.0 31.6 L26.0 28.3 L29.0 25.1 L32.0 22.1 L35.1 19.4 L38.1 16.9 L41.1 14.7 L44.1 12.9 L47.1 11.6 L50.1 10.6 L53.1 10.1 L56.1 10.0 L59.1 10.4 L62.2 11.3 L65.2 12.6 L68.2 14.2 L71.2 16.3 L74.2 18.7 L77.2 21.4 L80.2 24.4 L83.2 27.5 L86.2 30.8 L89.2 34.2 L92.3 37.5 L95.3 40.9 L98.3 44.1 L101.3 47.1 L104.3 50.0 L107.3 52.5 L110.3 54.8 L113.3 56.7 L116.3 58.1 L119.4 59.2 L122.4 59.8 L125.4 60.0 L128.4 59.7 L131.4 59.0 L134.4 57.8 L137.4 56.2 L140.4 54.2 L143.4 51.9 L146.5 49.3 L149.5 46.4 L152.5 43.3 L155.5 40.0 L158.5 36.7 L161.5 33.3 L164.5 30.0 L167.5 26.7 L170.5 23.6 L173.5 20.7 L176.6 18.1 L179.6 15.8 L182.6 13.8 L185.6 12.2 L188.6 11.0 L191.6 10.3 L194.6 10.0 L197.6 10.2 L200.6 10.8 L203.7 11.9 L206.7 13.3 L209.7 15.2 L212.7 17.5 L215.7 20.0 L218.7 22.9 L221.7 25.9 L224.7 29.1 L227.7 32.5 L230.8 35.8 L233.8 39.2 L236.8 42.5 L239.8 45.6 L242.8 48.6 L245.8 51.3 L248.8 53.7 L251.8 55.8 L254.8 57.4 L257.8 58.7 L260.9 59.6 L263.9 60.0 L266.9 59.9 L269.9 59.4 L272.9 58.4 L275.9 57.1 L278.9 55.3 L281.9 53.1 L284.9 50.6 L288.0 47.9 L291.0 44.9 L294.0 41.7 L297.0 38.4 L300.0 35.0" stroke="#111" stroke-width="2.5" fill="none"/><text x="160" y="78" text-anchor="middle" font-size="12" font-weight="normal">tensão alternada (senoide)</text></svg>


- **CC** (pilha, bateria): sempre no mesmo sentido. **CA** (tomada): muda de sentido.
- No Brasil, a rede tem **60 Hz** (60 ciclos por segundo) e a tomada tem 127 V ou 220 V, conforme a cidade.

**Transformações de energia na usina:** hidrelétrica (potencial da água → movimento → elétrica); termelétrica (química → térmica → movimento → elétrica); eólica (vento → movimento → elétrica).


## Conteúdo de quadro · Quadro 2 · Transformador e transmissão

## Transformador


<svg viewBox="0 0 330 100" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><path d="M110 15h110v70H110z" stroke="#111" stroke-width="6" fill="none"/><path d="M100 25h20" stroke="#111" stroke-width="1.5" fill="none"/><path d="M100 32h20" stroke="#111" stroke-width="1.5" fill="none"/><path d="M100 39h20" stroke="#111" stroke-width="1.5" fill="none"/><path d="M100 46h20" stroke="#111" stroke-width="1.5" fill="none"/><path d="M100 53h20" stroke="#111" stroke-width="1.5" fill="none"/><path d="M100 60h20" stroke="#111" stroke-width="1.5" fill="none"/><path d="M100 67h20" stroke="#111" stroke-width="1.5" fill="none"/><path d="M100 74h20" stroke="#111" stroke-width="1.5" fill="none"/><path d="M210 35h20" stroke="#111" stroke-width="1.5" fill="none"/><path d="M210 42h20" stroke="#111" stroke-width="1.5" fill="none"/><path d="M210 49h20" stroke="#111" stroke-width="1.5" fill="none"/><path d="M210 56h20" stroke="#111" stroke-width="1.5" fill="none"/><text x="60" y="45" text-anchor="middle" font-size="12" font-weight="normal">primário</text><text x="60" y="60" text-anchor="middle" font-size="12" font-weight="normal">Np, Vp</text><text x="275" y="45" text-anchor="middle" font-size="12" font-weight="normal">secundário</text><text x="275" y="60" text-anchor="middle" font-size="12" font-weight="normal">Ns, Vs</text><text x="165" y="98" text-anchor="middle" font-size="12" font-weight="normal">núcleo de ferro</text></svg>


Duas bobinas no mesmo **núcleo de ferro**. A CA no primário cria fluxo variável, que induz tensão no secundário.

$$\frac{V_s}{V_p} = \frac{N_s}{N_p} \qquad V_p\,i_p \approx V_s\,i_s \ (\text{ideal})$$

- Mais voltas no secundário: **elevador**. Menos: **abaixador**.
- Se a tensão sobe, a corrente cai (a potência não aumenta).
- **Com corrente contínua não funciona:** o fluxo não varia.

**Exemplo.** 220 V e 1 100 voltas no primário; para 12 V: $N_s = 1\,100 \cdot 12/220 = 60$ voltas. Com 2,0 A no secundário: $i_p = 24/220 \approx 0{,}11$ A.

**Transmissão em alta tensão:** a perda nos fios é $R\,i^2$. Para a mesma potência ($P = Ui$), tensão alta → corrente baixa → **perda muito menor**. A usina eleva a tensão; subestações e postes a abaixam.

**Atenção:** transformador não cria energia · não funciona com pilha.


## Dúvidas comuns dos alunos

**“Por que a tomada é alternada e não contínua?”** Porque o gerador girando já produz CA naturalmente e porque só com CA os transformadores funcionam, permitindo transmitir em alta tensão com pouca perda.

**“O transformador elevador aumenta a energia?”** Não. Aumenta a tensão e diminui a corrente; a potência fica igual (no real, um pouco menor).

**“O que quer dizer 60 Hz?”** A corrente muda de sentido e volta 60 vezes por segundo. A tensão completa 60 ciclos de senoide a cada segundo.

**“Por que o carregador de celular esquenta?”** Ele tem um conversor que abaixa a tensão e transforma CA em CC; parte da energia vira calor.

**“Se a alta tensão é perigosa, por que usar?”** Porque reduz muito as perdas nos fios. Por isso as linhas ficam altas, isoladas e longe das pessoas, e a tensão é abaixada antes de chegar às casas.

## Exemplos extras

**Extra 1.** Um transformador tem 120 voltas no primário e 1 200 no secundário. Ligado a 12 V (CA) com 2,0 A no primário, quais a tensão e a corrente no secundário (ideal)?

*Resolução:* $V_s = 12 \cdot 1\,200/120 = 120$ V (elevador); $i_s = 2{,}0 \cdot 120/1\,200 = 0{,}20$ A. Potência: 24 W nos dois lados.

**Extra 2.** Uma linha com resistência de 5,0 Ω transmite 1,0 MW. Calcule a perda nos fios a 10 kV e a 100 kV.

*Resolução:* A 10 kV: $i = 100$ A, perda $= 5{,}0 \cdot 100^2 = 50$ kW (5%). A 100 kV: $i = 10$ A, perda $= 5{,}0 \cdot 10^2 = 500$ W (0,05%). Tensão 10 vezes maior, perda 100 vezes menor.

## Atividade experimental investigativa · Girando um motor para gerar eletricidade

*Tempo:* 1 período em grupos de 4

**Pergunta investigativa**

Um motor de brinquedo pode funcionar ao contrário, como gerador? A tensão depende da rapidez do giro?

**Hipóteses que costumam aparecer**

- "Motor só consome energia, não gera."
- "Girar mais rápido dá mais tensão."
- "O sentido do giro não importa."

**Materiais**

Motor de corrente contínua de brinquedo (3 a 6 V), barbante de 50 cm enrolado no eixo (ou um carretel colado), LED vermelho, multímetro (escala 20 V DC), cronômetro.

**Segurança**

Atividade segura. Cuidado para o barbante não enroscar nos dedos.

**Procedimento**

1. Ligue o multímetro aos fios do motor.
2. Puxe o barbante devagar (cerca de 2 s) e anote a tensão máxima.
3. Puxe em 1 s e depois o mais rápido possível. Anote.
4. Gire no sentido contrário: o sinal da tensão muda?
5. Troque o multímetro pelo LED e tente acendê-lo.

| Puxada | Tempo da puxada (s) | Tensão máxima (V) | Sinal (+ ou −) |
|---|---|---|---|
|   |   |   |   |
|   |   |   |   |
|   |   |   |   |
|   |   |   |   |
|   |   |   |   |
|   |   |   |   |

**Análise dos dados**

1. A tensão aumentou com a rapidez do giro? Relacione com $\varepsilon = N\,\Delta\Phi/\Delta t$.
2. Por que o sinal inverte ao girar ao contrário?
3. O LED acende só para um lado? Por quê?
4. Que transformações de energia aconteceram?

**O que se espera encontrar**

Girar mais rápido dá tensão maior (o fluxo varia mais depressa). Inverter o giro inverte o sinal. O LED só acende num sentido (deixa passar corrente num sentido só). Energia: movimento da mão → elétrica → luz e calor.

**Retomada dos conceitos**

- **Indução** e Lei de Faraday no gerador.
- **Motor e gerador** são a mesma máquina funcionando ao contrário.
- **Transformações de energia** na usina.

**Sem laboratório**

Use a simulação de gerador e transformador: veja a senoide no modo gerador; no transformador, varie Np e Ns, registre Vs para 4 combinações e confira $V_s/V_p = N_s/N_p$; troque por pilha e explique o zero.

## Sem projetor (plano B)

Desenhe a senoide e o transformador (Quadros 1 e 2) e faça com a turma a tabela da transmissão (10 kV × 100 kV), mostrando a perda cair. Uma foto de transformador de poste ajuda.

## Pergunta de saída

"Por que um transformador ligado numa pilha não funciona?" (Com corrente contínua o fluxo não varia: não há indução.)

---
```
EEEFM Jesus Cristo Rei
Disciplina: Física  Turma: ________  Data: ___/___/____
Professor(a): Gustavo  Aluno(a): ________________________
```

# Lista de exercícios · Geradores, transformadores e corrente alternada

Habilidades: EM13CNT103FIS/ES · EM13CNT107 · EM13CNT309FIS/ES (3ª série · Integral · 3º tri)

**1.** Um gerador de usina produz energia elétrica por meio de:

A) reação química.  
B) indução eletromagnética.  
C) atrito entre fios.  
D) efeito fotoelétrico.  
E) pressão do vapor sobre os fios.  

**2.** A corrente da tomada no Brasil é:

A) contínua, de 60 Hz.  
B) alternada, de 60 Hz.  
C) alternada, de 50 Hz.  
D) contínua, de 12 V.  
E) alternada, de 1 Hz.  

**3.** Pilhas e baterias fornecem:

A) corrente alternada.  
B) corrente contínua.  
C) corrente de 60 Hz.  
D) tensão senoidal.  
E) nenhuma corrente.  

**4.** Um transformador com mais voltas no secundário que no primário:

A) abaixa a tensão.  
B) eleva a tensão.  
C) não muda a tensão.  
D) transforma CA em CC.  
E) aumenta a potência.  

**5.** Um transformador ligado a uma bateria (corrente contínua):

A) eleva a tensão.  
B) abaixa a tensão.  
C) não produz tensão no secundário (fora o instante de ligar).  
D) dobra a corrente.  
E) funciona melhor.  

**6.** A energia é transmitida em alta tensão porque:

A) a corrente fica maior.  
B) a corrente fica menor e os fios perdem menos energia.  
C) os fios ficam mais leves sem motivo.  
D) a frequência aumenta.  
E) a energia aumenta.  

**7.** Num transformador ideal, se a tensão no secundário é 10 vezes menor que no primário, a corrente no secundário é:

A) 10 vezes menor.  
B) 10 vezes maior.  
C) igual.  
D) 100 vezes maior.  
E) zero.  

**8.** Um transformador tem 1 100 voltas no primário, ligado a 220 V.

a) Quantas voltas no secundário para obter 12 V?

b) Se o secundário fornece 2,0 A, qual a corrente no primário (ideal)?

_Espaço para a resolução._

**9.** Uma usina envia 100 MW. Compare a corrente nos fios transmitindo a 10 kV e a 500 kV, e diga quantas vezes a perda diminui.

_Espaço para a resolução._

**10.** Explique, com a indução, por que a rede elétrica usa corrente alternada.

_Espaço para a resolução._

---

# Gabarito e resolução · Geradores, transformadores e corrente alternada

**1.** **B.** Bobinas girando em campo magnético.

**2.** **B.** Rede de 60 Hz.

**3.** **B.** Sempre no mesmo sentido.

**4.** **B.** $V_s/V_p = N_s/N_p$.

**5.** **C.** Fluxo constante não induz.

**6.** **B.** Perda $= R\,i^2$.

**7.** **B.** Potência conservada.

**8.** a) $N_s = 1\,100 \cdot 12/220 = 60$ voltas.

b) $P = 12 \cdot 2{,}0 = 24$ W; $i_p = 24/220 \approx 0{,}11$ A.

**Critérios:** a) 50%; b) 50%.

**9.** A 10 kV: $i = 10^8/10^4 = 10\,000$ A. A 500 kV: $i = 10^8/(5 \times 10^5) = 200$ A. Corrente 50 vezes menor; como a perda é $R\,i^2$, ela fica $50^2 = 2\,500$ vezes menor.

**Critérios:** correntes (50%); razão das perdas (50%).

**10.** Os transformadores só funcionam com fluxo variável, isto é, com corrente alternada. Com eles é possível elevar a tensão para transmitir com pouca perda e abaixá-la perto do consumo. Além disso, os geradores das usinas, por girarem, já produzem tensão alternada.

**Critérios:** transformador precisa de CA (50%); elevar e abaixar a tensão (30%); gerador produz CA (20%).
