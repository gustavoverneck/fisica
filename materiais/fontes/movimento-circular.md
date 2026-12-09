# Guia do professor · Movimento circular e força centrípeta

**Objetivo:** Descrever o MCU (período, frequência, velocidades linear e angular), calcular a aceleração e a força centrípeta e identificar quem faz o papel dessa força.

**Pré-requisitos:** Velocidade e aceleração vetoriais; 2ª lei de Newton (1ª série).

## Conteúdo de quadro · Quadro 1 · Movimento circular uniforme

## Movimento circular uniforme (MCU)

Trajetória circular com **rapidez constante**. A **direção** da velocidade muda o tempo todo.


<svg viewBox="0 0 330 110" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><circle cx="80" cy="55" r="40" stroke="#111" stroke-width="2" fill="none"/><circle cx="80" cy="55" r="2" stroke="#111" stroke-width="2" fill="#111"/><path d="M80 55L120 55" stroke="#111" stroke-width="2"/><text x="100" y="50" text-anchor="middle" font-size="12" font-weight="normal">R</text><circle cx="120" cy="55" r="5" stroke="#111" stroke-width="2" fill="#111"/><path d="M120 55L120 15" stroke="#111" stroke-width="2"/><path d="M120 15L122.7 21.4L117.3 21.4z" fill="#111"/><text x="126" y="22" text-anchor="start" font-size="10" font-weight="normal">v (tangente)</text><path d="M115 55L90 55" stroke="#111" stroke-width="2"/><path d="M90 55L96.4 52.3L96.4 57.7z" fill="#111"/><text x="150" y="70" text-anchor="start" font-size="10" font-weight="normal">a (centro)</text><text x="250" y="40" text-anchor="middle" font-size="12" font-weight="normal">T: tempo de 1 volta</text><text x="250" y="60" text-anchor="middle" font-size="12" font-weight="normal">f = 1/T</text><text x="250" y="80" text-anchor="middle" font-size="12" font-weight="normal">v = 2πR/T</text></svg>


- **Período** ($T$): tempo de uma volta (s). **Frequência** ($f$): voltas por segundo (Hz).

$$f = \frac{1}{T} \qquad \text{rpm} \div 60 = \text{Hz}$$

- **Velocidade linear:** $v = \dfrac{2\pi R}{T}$ (m/s), sempre **tangente** à circunferência.
- **Velocidade angular:** $\omega = \dfrac{2\pi}{T}$ (rad/s). Relação: $v = \omega R$.
- Num mesmo disco, todos os pontos têm o mesmo $T$ e $\omega$; a **borda** tem $v$ maior.

**Aceleração centrípeta:** a velocidade muda de direção, então há aceleração, apontando para o **centro**:

$$a_{cp} = \frac{v^2}{R}$$

**Exemplo.** Roda de 0,35 m com 2 voltas/s: $T = 0{,}5$ s; $\omega = 4\pi \approx 12{,}6$ rad/s; $v = \omega R \approx 4{,}4$ m/s.


## Conteúdo de quadro · Quadro 2 · Força centrípeta

## Força centrípeta

Para fazer uma curva, a **resultante** das forças precisa apontar para o centro:

$$F_{cp} = \frac{m\,v^2}{R}$$

- $m$: massa (kg); $v$: velocidade (m/s); $R$: raio (m)
- **Não é uma força nova:** é o papel que uma força real cumpre.

| Situação | Quem faz o papel de força centrípeta |
|---|---|
| Carro na curva plana | atrito entre pneu e asfalto |
| Pedra girando no fio | tração do fio |
| Lua em volta da Terra | gravidade |
| Roupa na centrífuga | normal do tambor |

- **Sem força para o centro**, o corpo segue em linha reta pela **tangente** (a lama que sai da roda).

**Exemplo.** Carro de 1 000 kg, $R = 50$ m, $v = 10$ m/s: $F_{cp} = \dfrac{1\,000 \cdot 10^2}{50} = 2\,000$ N. A 20 m/s: 8 000 N (4 vezes mais).

**Atenção:** dobrar a velocidade quadruplica a força necessária · a "força centrífuga" que sentimos no carro é a nossa inércia, não uma força para fora.


## Dúvidas comuns dos alunos

**“Se a rapidez é constante, como pode ter aceleração?”** Aceleração é mudança de velocidade, e velocidade tem direção. No MCU a direção muda o tempo todo: a aceleração aponta para o centro.

**“O que me joga para fora na curva do ônibus?”** Nada te empurra para fora. Seu corpo tende a seguir reto (inércia) enquanto o ônibus vira; para você, parece um empurrão para fora.

**“Se cortar o fio, a pedra sai voando para fora (radialmente)?”** Não. Sai pela **tangente**, na direção da velocidade que tinha naquele instante.

**“Por que estrada com curva fechada tem limite de velocidade baixo?”** A força necessária cresce com $v^2$. Se o atrito não der conta (pista molhada), o carro sai pela tangente.

**“Rpm e Hz são a mesma coisa?”** Medem a mesma ideia (voltas por tempo): rpm por minuto, Hz por segundo. Divida rpm por 60 para obter Hz.

## Exemplos extras

**Extra 1.** Um ventilador gira a 1 200 rpm e as pás têm 0,30 m. Ache $f$, $T$ e a velocidade da ponta da pá.

*Resolução:* $f = 1\,200/60 = 20$ Hz; $T = 0{,}05$ s; $v = 2\pi R f = 2\pi \cdot 0{,}30 \cdot 20 \approx 38$ m/s (cerca de 136 km/h).

**Extra 2.** Uma pedra de 0,20 kg gira presa a um fio de 0,50 m a 3,0 m/s numa mesa lisa. Qual a tração no fio?

*Resolução:* A tração faz o papel de centrípeta: $T = mv^2/R = 0{,}20 \cdot 3{,}0^2/0{,}50 = 3{,}6$ N.

## Atividade experimental investigativa · A rolha que gira

*Tempo:* 1 período em grupos de 4 (no pátio ou espaço livre)

**Pergunta investigativa**

Mantendo a mesma força no fio, como a velocidade da rolha depende do raio da volta?

**Hipóteses que costumam aparecer**

- "Raio maior exige girar mais devagar."
- "A velocidade não muda com o raio."
- "Raio maior, mais rápido."

**Materiais**

Tubo de caneta vazio (liso), 1,5 m de linha de náilon, uma rolha ou bolinha de borracha, 5 arruelas iguais (ou porcas), fita colorida para marcar o raio, cronômetro, régua.

**Segurança**

Gire acima da cabeça, longe dos colegas. Use rolha ou borracha (nada duro ou pontudo).

**Procedimento**

1. Amarre a rolha numa ponta da linha, passe a linha pelo tubo e pendure as arruelas na outra ponta (elas fornecem a força centrípeta).
2. Marque com fita o raio de 30 cm na linha, logo abaixo do tubo.
3. Gire a rolha num círculo horizontal, ajustando a rapidez até a marca ficar parada junto ao tubo.
4. Cronometre 10 voltas. Repita para raios de 50 cm e 70 cm.

| Raio R (m) | Tempo de 10 voltas (s) | T (s) | v = 2πR/T (m/s) | v²/R (m/s²) |
|---|---|---|---|---|
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |

**Análise dos dados**

1. A rolha precisou girar mais rápido ou mais devagar com raio maior?
2. A coluna $v^2/R$ ficou aproximadamente constante? Por quê? (A força, o peso das arruelas, não mudou.)
3. Com o dobro de arruelas e o mesmo raio, o que você espera para $v$?
4. Quem faz o papel da força centrípeta na rolha?

**O que se espera encontrar**

Com raio maior a rolha precisa de velocidade maior, e $v^2/R$ fica aproximadamente constante (a força das arruelas é a mesma). Diferenças vêm do atrito no tubo e de o círculo não ser exatamente horizontal. Quem faz a força centrípeta é a tração da linha.

**Retomada dos conceitos**

- **MCU:** $v = 2\pi R/T$.
- **Força centrípeta** $F_{cp} = mv^2/R$ feita por uma força real (tração).
- Medida de período por **várias voltas** (reduz erro).

**Sem laboratório**

Use a simulação de MCU: fixe o raio e aumente a velocidade, observe a força necessária; depois solte o objeto e veja a saída pela tangente.

## Sem projetor (plano B)

Gire um balde com um pouco de água (ou uma bolinha num barbante) e desenhe as setas de velocidade e de força (Quadros 1 e 2). Discuta a curva do ônibus.

## Pergunta de saída

"Se uma pedra girando no fio se solta, em que direção ela sai?" (Pela tangente, na direção da velocidade naquele instante.)

---
```
EEEFM Jesus Cristo Rei
Disciplina: Física  Turma: ________  Data: ___/___/____
Professor(a): Gustavo  Aluno(a): ________________________
```

# Lista de exercícios · Movimento circular e força centrípeta

Habilidades: EM13CNT204 · EM13CNT201FIS/ES (2ª série · Integral e Técnico · 1º tri)

**1.** Uma roda dá 4 voltas por segundo. Seu período é:

A) 4 s  
B) 0,25 s  
C) 0,4 s  
D) 2 s  
E) 40 s  

**2.** Um disco gira a 45 rpm. Sua frequência, em hertz, é:

A) 45 Hz  
B) 0,75 Hz  
C) 2 700 Hz  
D) 1,33 Hz  
E) 7,5 Hz  

**3.** Dois pontos de um mesmo disco que gira, um na borda e outro perto do centro, têm:

A) mesma velocidade linear e mesmo período.  
B) mesmo período e a mesma velocidade angular; a velocidade linear é maior na borda.  
C) mesma velocidade linear e velocidades angulares diferentes.  
D) períodos diferentes.  
E) velocidade zero no centro e na borda.  

**4.** No movimento circular uniforme:

A) não há aceleração.  
B) a aceleração aponta para fora da curva.  
C) há aceleração centrípeta, apontando para o centro.  
D) a velocidade é constante em módulo e direção.  
E) a força resultante é nula.  

**5.** Num carro fazendo uma curva plana, a força que faz o papel de centrípeta é:

A) o peso.  
B) a normal.  
C) o atrito entre os pneus e o asfalto.  
D) a força centrífuga.  
E) a resistência do ar.  

**6.** Um corpo de 2 kg gira num círculo de raio 0,5 m com velocidade de 3 m/s. A força centrípeta é:

A) 3 N  
B) 12 N  
C) 36 N  
D) 18 N  
E) 6 N  

**7.** Uma pedra gira presa a um fio, que arrebenta. Logo depois, a pedra:

A) vai para fora, na direção do fio.  
B) vai para o centro.  
C) segue pela tangente à trajetória.  
D) continua girando.  
E) para imediatamente.  

**8.** A Terra gira em torno do seu eixo com período de cerca de 24 h. Considere o raio de 6 400 km ($\pi \approx 3{,}14$).

a) Calcule a velocidade de um ponto do equador, em km/h.

b) Explique por que um ponto perto do polo tem velocidade menor, com o mesmo período.

_Espaço para a resolução._

**9.** Um carro de 1 200 kg faz uma curva plana de raio 40 m a 12 m/s.

a) Calcule a força centrípeta necessária.

b) Que força faz esse papel?

c) O que acontece se a pista estiver molhada e essa força não puder ser tão grande?

_Espaço para a resolução._

**10.** Numa máquina de lavar, na centrifugação, a água sai da roupa e passa pelos furos do tambor. Explique o que acontece sem usar a ideia de "força centrífuga".

_Espaço para a resolução._

---

# Gabarito e resolução · Movimento circular e força centrípeta

**1.** **B.** $T = 1/f = 1/4 = 0{,}25$ s.

**2.** **B.** $45/60 = 0{,}75$ Hz.

**3.** **B.** Giram juntos: mesmo $T$ e $\omega$; $v = \omega R$ cresce com $R$.

**4.** **C.** A direção da velocidade muda: $a_{cp} = v^2/R$, para o centro.

**5.** **C.** O atrito lateral aponta para o centro da curva.

**6.** **C.** $F = 2 \cdot 3^2 / 0{,}5 = 36$ N.

**7.** **C.** Sem força para o centro, segue em linha reta com a velocidade que tinha (1ª lei).

**8.** a) $v = 2\pi R / T = 2 \cdot 3{,}14 \cdot 6\,400 / 24 \approx 1\,670$ km/h.

b) O ponto perto do polo está mais perto do eixo: o raio do seu círculo é menor, e $v = \omega R$ diminui (o $\omega$ é o mesmo).

**Critérios:** a) 50%; b) 50%.

**9.** a) $F = 1\,200 \cdot 144 / 40 = 4\,320$ N.

b) O atrito entre os pneus e o asfalto.

c) O carro não consegue completar a curva: segue numa trajetória mais aberta, saindo pela tangente.

**Critérios:** a) 40%; b) 30%; c) 30%.

**10.** O tambor empurra a roupa para o centro (força normal), fazendo-a girar. A água não fica presa: onde há furos, nada a empurra para o centro, e ela segue em linha reta, pela tangente, saindo do tambor.

**Critérios:** papel da normal como centrípeta (50%); água segue pela tangente por inércia (50%).
