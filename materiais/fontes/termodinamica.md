# Guia do professor · Leis da Termodinâmica, máquinas térmicas e entropia

**Objetivo:** Aplicar a 1ª lei ($\Delta U = Q - W$) a transformações e ciclos, calcular rendimento de máquinas térmicas e o limite de Carnot, e interpretar a 2ª lei e a entropia.

**Pré-requisitos:** Estudo dos gases; calor sensível.

## Conteúdo de quadro · Quadro 1 · Trabalho de um gás (período 1)

## Trabalho na expansão

Um gás que **se expande** empurra o êmbolo e **realiza trabalho**. A pressão constante:

$$W = p\,\Delta V$$

- $W$: trabalho realizado **pelo gás** (J); $p$: pressão (Pa); $\Delta V$: variação de volume (m³)
- **Expansão** ($\Delta V > 0$): $W > 0$ (o gás gasta energia). **Compressão**: $W < 0$ (o gás recebe energia).
- Em geral, $W$ é a **área sob a curva** no gráfico $p \times V$.
- $1\ \text{Pa}\cdot\text{m}^3 = 1$ J; com kPa e L também dá J.

**Exemplo.** A 200 kPa, o gás vai de 2,0 L para 5,0 L: $W = 200 \cdot 3{,}0 = 600$ J.


## Conteúdo de quadro · Quadro 2 · Primeira lei (período 2)

## Conservação da energia

$$\Delta U = Q - W$$

- $Q$: calor **recebido** pelo sistema (+) ou cedido (−); $W$: trabalho **realizado pelo** sistema; $\Delta U$: variação da energia interna.
- Gás ideal monoatômico: $\Delta U = \frac{3}{2}\,n\,R\,\Delta T$ (só depende da temperatura).

| Processo | Condição | Consequência |
|---|---|---|
| Isocórico | $W = 0$ | $\Delta U = Q$ |
| Isotérmico | $\Delta U = 0$ | $Q = W$ |
| Adiabático | $Q = 0$ | $\Delta U = -W$ (comprimir esquenta) |
| Ciclo | volta ao início: $\Delta U = 0$ | $W_{líq} = Q_{líq}$ |

**Exemplo.** Recebe 600 J de calor e realiza 200 J de trabalho: $\Delta U = 600 - 200 = +400$ J (esquenta).


## Conteúdo de quadro · Quadro 3 · Máquinas térmicas (período 3)

## Motores e geladeiras


<svg viewBox="0 0 330 100" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><path d="M30 80L160 80" stroke="#111" stroke-width="2"/><path d="M160 80L153.6 82.7L153.6 77.3z" fill="#111"/><path d="M30 80L30 10" stroke="#111" stroke-width="2"/><path d="M30 10L32.7 16.4L27.3 16.4z" fill="#111"/><text x="160" y="94" text-anchor="end" font-size="12" font-weight="normal">V</text><text x="26" y="18" text-anchor="end" font-size="12" font-weight="normal">p</text><path d="M50 25H140V70H50z" stroke="#111" stroke-width="2.5" fill="none"/><path d="M95 25L110 25" stroke="#111" stroke-width="2"/><path d="M110 25L103.6 27.7L103.6 22.3z" fill="#111"/><path d="M140 50L140 62" stroke="#111" stroke-width="2"/><path d="M140 62L137.3 55.6L142.7 55.6z" fill="#111"/><text x="95" y="50" text-anchor="middle" font-size="10" font-weight="normal">área = W</text><path d="M200 10h100v20H200z" stroke="#111" stroke-width="1.5" fill="none"/><text x="250" y="24" text-anchor="middle" font-size="10" font-weight="normal">quente Tq</text><circle cx="250" cy="55" r="12" stroke="#111" stroke-width="2" fill="none"/><path d="M200 80h100v20H200z" stroke="#111" stroke-width="1.5" fill="none"/><text x="250" y="94" text-anchor="middle" font-size="10" font-weight="normal">fria Tf</text><path d="M250 30L250 43" stroke="#111" stroke-width="2"/><path d="M250 43L247.3 36.6L252.7 36.6z" fill="#111"/><path d="M250 67L250 80" stroke="#111" stroke-width="2"/><path d="M250 80L247.3 73.6L252.7 73.6z" fill="#111"/><path d="M262 55L310 55" stroke="#111" stroke-width="2"/><path d="M310 55L303.6 57.7L303.6 52.3z" fill="#111"/><text x="316" y="59" text-anchor="start" font-size="10" font-weight="normal">W</text></svg>


**Máquina térmica:** recebe $Q_q$ da fonte quente, realiza trabalho $W$ e rejeita $Q_f$ para a fonte fria. $W = Q_q - Q_f$.

$$\eta = \frac{W}{Q_q} = 1 - \frac{Q_f}{Q_q} \qquad \eta_{Carnot} = 1 - \frac{T_f}{T_q}\ (\text{kelvin})$$

- **Nenhuma** máquina real supera o rendimento de Carnot, e nenhuma chega a 100%.

**Refrigerador:** usa trabalho para tirar calor do lado frio e jogar no quente: $Q_q = Q_f + W$.

$$COP = \frac{Q_f}{W}$$

- O COP pode ser maior que 1: a geladeira **transfere** calor, não o cria.

**Exemplo.** Recebe 1 000 J, rejeita 700 J: $W = 300$ J; $\eta = 30\%$.


## Conteúdo de quadro · Quadro 4 · Segunda lei e entropia (período 4)

## Por que nem tudo é possível

**2ª lei da termodinâmica:**

- O calor passa **espontaneamente** do quente para o frio, nunca o contrário (geladeira precisa de trabalho).
- Nenhuma máquina transforma **todo** o calor em trabalho: sempre há rejeição para a fonte fria.

**Entropia** ($S$): mede o número de maneiras de arrumar as partículas (a "dispersão" da energia). Numa troca reversível a temperatura constante:

$$\Delta S = \frac{Q}{T} \quad (\text{J/K}, T \text{ em kelvin})$$

- Num sistema **isolado**, a entropia total **nunca diminui**: $\Delta S_{total} \ge 0$.
- Por isso o perfume se espalha e não volta ao frasco, o café esfria e não reaquece sozinho.

**Exemplo.** 600 J passam de 600 K para 300 K: $\Delta S = -\dfrac{600}{600} + \dfrac{600}{300} = +1$ J/K (aumenta).

**Atenção:** energia sempre se conserva (1ª lei); o que a 2ª lei limita é **como** ela pode se transformar.


## Dúvidas comuns dos alunos

**“Se a energia se conserva, por que existe "crise de energia"?”** A energia não some, mas se degrada: vira calor espalhado, difícil de aproveitar. O que é escasso é energia útil (com baixa entropia).

**“Por que o motor do carro não tem rendimento de 100%?”** A 2ª lei exige rejeitar calor para a fonte fria (escapamento, radiador). Além disso, há atritos e perdas.

**“Abrir a geladeira esfria a cozinha?”** Não, esquenta um pouco: a geladeira joga atrás dela todo o calor que retira mais o trabalho do motor.

**“Comprimir um gás rapidamente esquenta por quê?”** Num processo rápido (adiabático) não há tempo de trocar calor; o trabalho feito sobre o gás vira energia interna: a bomba de bicicleta esquenta.

**“A entropia sempre aumenta, então nada pode ficar organizado?”** Pode, localmente, com gasto de energia (uma geladeira, um ser vivo). Mas a entropia total, contando o ambiente, aumenta.

## Exemplos extras

**Extra 1.** Um gás a 200 kPa expande de 2,0 L para 5,0 L recebendo 1 000 J de calor. Calcule W e ΔU.

*Resolução:* $W = 200 \cdot 3{,}0 = 600$ J; $\Delta U = Q - W = 1\,000 - 600 = 400$ J.

**Extra 2.** Qual o rendimento máximo de uma máquina entre 327 °C e 27 °C?

*Resolução:* Em kelvin: 600 K e 300 K. $\eta_C = 1 - 300/600 = 0{,}50 = 50\%$. Uma máquina real terá menos.

## Atividade experimental investigativa · Trabalho vira calor (Joule com areia)

*Tempo:* 1 período em grupos de 4 (todos sacodem, revezando)

**Pergunta investigativa**

Sacudir areia num pote aumenta a temperatura dela? O aumento depende do número de sacudidas?

**Hipóteses que costumam aparecer**

- "Sacudir não muda a temperatura."
- "O calor das mãos é que esquenta."
- "Mais sacudidas, mais aquecimento, na mesma proporção."

**Materiais**

Garrafa PET de 600 mL ou pote plástico com tampa, 300 g de areia seca, termômetro culinário (de preferência digital com 0,1 °C), luvas ou pano (para isolar das mãos), cronômetro.

**Segurança**

Atividade segura. Tampa bem fechada para a areia não espalhar.

**Procedimento**

1. Deixe a areia no pote em equilíbrio com o ambiente e meça a temperatura.
2. Segurando o pote com o pano (para não aquecer com a mão), sacuda vigorosamente 100 vezes (ida e volta de cerca de 30 cm).
3. Abra, meça a temperatura rápido e feche.
4. Repita até 400 sacudidas. Faça também um controle: segure o pote o mesmo tempo sem sacudir.

| Nº de sacudidas | T (°C) | ΔT acumulado (°C) |
|---|---|---|
|   |   |   |
|   |   |   |
|   |   |   |
|   |   |   |
|   |   |   |

**Análise dos dados**

1. A temperatura subiu? Quanto por 100 sacudidas?
2. O controle (sem sacudir) mudou a temperatura? O que isso descarta?
3. Estime a energia: cada queda de 30 cm dá $mgh$ por sacudida. Compare com $Q = mc\Delta T$ ($c_{areia} \approx 800$ J/(kg·K)).
4. Por que é fácil transformar trabalho em calor e difícil fazer o contrário?

**O que se espera encontrar**

A areia esquenta pouco, algumas décimas de grau a cerca de 1 °C depois de algumas centenas de sacudidas, de forma aproximadamente proporcional. O controle quase não muda, descartando o calor das mãos. A estimativa com $mgh$ dá a mesma ordem de grandeza, com perdas para o pote e o ar. Trabalho vira calor com facilidade; o contrário exige máquina e rejeição de calor (2ª lei).

**Retomada dos conceitos**

- **1ª lei:** trabalho e calor são formas de transferir energia.
- **Equivalência** trabalho–calor (experiência de Joule).
- **2ª lei:** a conversão inversa é limitada.

**Sem laboratório**

Use a simulação de ciclo da aula: monte um ciclo retangular no gráfico p × V, calcule o trabalho pela área e o rendimento; compare com Carnot para as mesmas temperaturas.

## Sem projetor (plano B)

Desenhe o ciclo p × V e o esquema da máquina térmica (Quadro 3). Use a bomba de bicicleta esquentando como exemplo de compressão adiabática.

## Pergunta de saída

"Por que nenhum motor tem rendimento de 100%?" (A 2ª lei obriga a rejeitar calor para uma fonte fria.)

---
```
EEEFM Jesus Cristo Rei
Disciplina: Física  Turma: ________  Data: ___/___/____
Professor(a): Gustavo  Aluno(a): ________________________
```

# Lista de exercícios · Leis da Termodinâmica, máquinas térmicas e entropia

Habilidades: EM13CNT301FISb/ES (2ª Integral e Técnico · 2º tri); EM13CNT102 (2ª Integral · 2º tri)

**1.** Um gás recebe Q = 600 J e realiza W = 200 J. Com ΔU = Q − W:

A) ΔU = 800 J  
B) ΔU = −400 J  
C) ΔU = 400 J  
D) ΔU = 200 J  
E) ΔU = 0  

**2.** Um gás é comprimido adiabaticamente e recebe 300 J de trabalho. Na convenção W realizado pelo gás:

A) Q = 0, W = −300 J e ΔU = 300 J.  
B) Q = 300 J, W = 0 e ΔU = 0.  
C) Q = 0, W = 300 J e ΔU = −300 J.  
D) Q = W = ΔU = 0.  
E) Q = −300 J, W = 300 J e ΔU = 0.  

**3.** Uma expansão quase estática ocorre a 200 kPa de 10 L para 15 L. O trabalho realizado é:

A) 100 J  
B) 10 000 J  
C) −1000 J  
D) 1000 J  
E) 40 J  

**4.** Um gás retorna ao mesmo estado após um ciclo. Então:

A) Q líquido é sempre zero.  
B) ΔU = 0 e W líquido = Q líquido.  
C) W líquido é sempre zero.  
D) a entropia de todo o universo sempre diminui.  
E) não pode trocar energia.  

**5.** Uma máquina recebe 1000 J e rejeita 700 J por ciclo. O trabalho e o rendimento são:

A) 1700 J e 170%  
B) 700 J e 70%  
C) 300 J e 70%  
D) 1000 J e 100%  
E) 300 J e 30%  

**6.** Uma máquina reversível entre 600 K e 300 K tem rendimento:

A) 50%.  
B) 100%.  
C) 200%.  
D) 25%.  
E) 0%.  

**7.** Uma transferência de 600 J de um reservatório a 600 K para outro a 300 K, sem trabalho, produz:

A) ΔS total = 0  
B) ΔS total = −1 J/K  
C) ΔS total = 3 J/K  
D) ΔS total = 1 J/K  
E) ΔS total = −3 J/K  

**8.** Um gás ideal monoatômico percorre um ciclo retangular horário: A(10 L,100 kPa) → B(10 L,300 kPa) → C(20 L,300 kPa) → D(20 L,100 kPa) → A. Use U = 3pV/2.

a) Calcule W líquido.

b) Calcule o calor total recebido nos trechos AB e BC.

c) Calcule o calor total cedido nos trechos CD e DA e verifique a primeira lei no ciclo.

_Espaço para a resolução._

**9.** Um refrigerador retira 300 J da fonte fria a 270 K e recebe 100 J de trabalho, rejeitando energia à fonte quente a 300 K.

a) Calcule Qq e COP.

b) Calcule o limite reversível do COP.

c) Compare e explique por que COP maior que 1 não viola conservação de energia.

_Espaço para a resolução._

**10.** Um mol de gás ideal a 300 K se expande livremente para o vácuo após remover uma divisória em um recipiente rígido e isolado. O volume de equilíbrio dobra. Use R = 8,314 J/(mol·K).

a) Determine Q, W, ΔU e a temperatura final.

b) Calcule ΔS do gás usando nR ln(Vf/Vi).

c) Por que Q = 0 não implica ΔS = 0 nesse processo?

_Espaço para a resolução._

---

# Gabarito e resolução · Leis da Termodinâmica, máquinas térmicas e entropia

**1.** **C.** Q entra positivo e W realizado pelo sistema é positivo: ΔU = 600 − 200 = 400 J.

**2.** **A.** Adiabático significa Q = 0, não temperatura constante. Trabalho recebido corresponde a W = −300 J; ΔU = 0 − (−300) = 300 J.

**3.** **D.** W = pΔV = 200(15 − 10) = 1000 kPa·L = 1000 J.

**4.** **B.** U é função de estado; ΔU = 0 no ciclo. A primeira lei dá Q líquido = W líquido, sem exigir que sejam nulos.

**5.** **E.** W = 1000 − 700 = 300 J; η = W/Qq = 0,30 = 30%.

**6.** **A.** ηC = 1 − Tf/Tq = 1 − 300/600 = 0,50. Máquina real entre as mesmas fontes não pode superar esse limite.

**7.** **D.** Reservatório quente: −600/600 = −1 J/K; frio: 600/300 = 2 J/K; soma = +1 J/K.

**8.** a) $W=(300-100)(20-10)=2000\ \text{J}$. b) AB: ΔU = 3000 J e W = 0, Q = 3000 J; BC: ΔU = 4500 J e W = 3000 J, Q = 7500 J; entrada total = 10500 J. c) CD: Q = −6000 J; DA: Q = −2500 J; saída em módulo = 8500 J. Q líquido = 10500 − 8500 = 2000 J = W; ΔU ciclo = 0. **Critérios:** trabalho/área (25%); AB e BC (30%); CD e DA (30%); verificação (15%).

**9.** a) $Q_q=300+100=400\ \text{J}$; COP = 300/100 = 3. b) $COP_{rev}=T_f/(T_q-T_f)=270/30=9$. c) 3 < 9, abaixo do limite. COP mede calor retirado dividido pelo trabalho recebido, não fração de energia convertida em trabalho; a energia rejeitada inclui os dois aportes. **Critérios:** rejeição (20%); COP (20%); limite (25%); comparação (15%); explicação (20%).

**10.** a) Q = 0 (isolado), W = 0 (expansão contra vácuo, sem trabalho externo), ΔU = 0; para gás ideal, Tf = 300 K. b) $\Delta S=8{,}314\ln2\approx5{,}76\ \text{J/K}$. c) O processo é irreversível. ΔS é calculada por uma trajetória reversível imaginária entre os estados, não por Q real/T de qualquer processo. **Critérios:** Q e W (25%); ΔU e T (25%); entropia (25%); irreversibilidade e caminho de cálculo (25%).
