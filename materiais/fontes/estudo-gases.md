# Guia do professor · Estudo dos gases

**Objetivo:** Descrever o estado de um gás (p, V, T, n), aplicar a equação de Clapeyron e as transformações isotérmica, isobárica e isocórica, usando sempre temperatura absoluta.

**Pré-requisitos:** Temperatura absoluta (kelvin); pressão (força por área).

## Conteúdo de quadro · Quadro 1 · Variáveis e equação de estado (período 1)

## Gases ideais

**Modelo de gás ideal:** partículas muito pequenas, longe umas das outras, em movimento desordenado, chocando-se com as paredes.


<svg viewBox="0 0 330 100" width="330" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><path d="M40 20v70h80V20" stroke="#111" stroke-width="2" fill="none"/><path d="M44 45h72v8H44z" stroke="#111" stroke-width="1.5" fill="#555"/><path d="M80 45L80 10" stroke="#111" stroke-width="3"/><circle cx="55" cy="65" r="3" stroke="#111" stroke-width="2" fill="none"/><circle cx="70" cy="65" r="3" stroke="#111" stroke-width="2" fill="none"/><circle cx="85" cy="65" r="3" stroke="#111" stroke-width="2" fill="none"/><circle cx="100" cy="65" r="3" stroke="#111" stroke-width="2" fill="none"/><circle cx="55" cy="75" r="3" stroke="#111" stroke-width="2" fill="none"/><circle cx="70" cy="75" r="3" stroke="#111" stroke-width="2" fill="none"/><circle cx="85" cy="75" r="3" stroke="#111" stroke-width="2" fill="none"/><circle cx="100" cy="75" r="3" stroke="#111" stroke-width="2" fill="none"/><text x="80" y="98" text-anchor="middle" font-size="10" font-weight="normal">gás preso: p, V, T, n</text><path d="M180 80L310 80" stroke="#111" stroke-width="2"/><path d="M310 80L303.6 82.7L303.6 77.3z" fill="#111"/><path d="M180 80L180 10" stroke="#111" stroke-width="2"/><path d="M180 10L182.7 16.4L177.3 16.4z" fill="#111"/><text x="310" y="94" text-anchor="end" font-size="12" font-weight="normal">V</text><text x="176" y="18" text-anchor="end" font-size="12" font-weight="normal">p</text><path d="M190 15Q205 70 305 75" stroke="#111" stroke-width="2.5" fill="none"/><text x="260" y="50" text-anchor="middle" font-size="10" font-weight="normal">T constante</text></svg>


- **Pressão** ($p$): força das colisões por área, em pascal (Pa = N/m²). Pressão atmosférica ≈ 101 kPa.
- **Volume** ($V$): em m³ ($1\ \text{L} = 10^{-3}$ m³).
- **Temperatura** ($T$): **sempre em kelvin**.
- **Quantidade de matéria** ($n$): em mol.

**Equação de Clapeyron:**

$$p\,V = n\,R\,T \qquad R \approx 8{,}31\ \text{J/(mol·K)}$$

- Atalho: com $p$ em kPa e $V$ em L, a conta também fecha (1 kPa·L = 1 J).

**Exemplo.** 1,0 mol a 300 K em 10 L: $p = \dfrac{1 \cdot 8{,}31 \cdot 300}{10} \approx 249$ kPa.


## Conteúdo de quadro · Quadro 2 · Transformações (período 2)

## Transformações gasosas (n constante)

$$\frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2}$$

| Transformação | Fica constante | Lei | Exemplo |
|---|---|---|---|
| **Isotérmica** (Boyle) | $T$ | $p_1 V_1 = p_2 V_2$ | apertar a seringa tampada |
| **Isobárica** (Charles) | $p$ | $V_1/T_1 = V_2/T_2$ | balão murcho no congelador |
| **Isocórica** | $V$ | $p_1/T_1 = p_2/T_2$ | pneu esquentando ao rodar |

- Isotérmica: $V$ dobra → $p$ cai à metade. O gráfico $p \times V$ é uma **curva (hipérbole)**, não uma reta.
- Isobárica e isocórica: $V$ ou $p$ proporcional a $T$ **em kelvin**.

**Exemplo.** 10 L, 100 kPa, 300 K → 200 kPa e 450 K: $V_2 = 10 \cdot \dfrac{100}{200} \cdot \dfrac{450}{300} = 7{,}5$ L.


## Conteúdo de quadro · Quadro 3 · Pressão absoluta e energia interna (período 3)

## Cuidados e interpretação

**Pressão absoluta × manométrica:** o calibrador de pneu mede quanto a pressão está **acima** da atmosférica.

$$p_{abs} = p_{man} + p_{atm}$$

- As leis dos gases usam a pressão **absoluta**.

**Temperatura e movimento:** num gás ideal monoatômico, a energia interna é a energia de agitação das partículas:

$$U = \frac{3}{2}\,n\,R\,T$$

- Temperatura maior → partículas mais rápidas → mais colisões e mais fortes → mais pressão (se o volume não mudar).

**Por que kelvin?** Em 0 K o modelo prevê agitação mínima. Dobrar a temperatura em kelvin dobra a energia média; em Celsius isso não vale (de 10 °C para 20 °C **não** é dobrar).

**Atenção:** converta °C para K **antes** de usar as fórmulas · use pressão absoluta · L e m³: $1\ \text{m}^3 = 1\,000$ L.


## Dúvidas comuns dos alunos

**“Por que tem que usar kelvin e não Celsius?”** As leis dos gases dizem que V ou p são proporcionais a T a partir do zero absoluto. Em Celsius o zero é arbitrário: 0 °C não é "sem agitação".

**“O que cria a pressão do gás?”** As colisões das partículas com as paredes. Mais partículas, mais rápidas ou num espaço menor: mais colisões por segundo, mais pressão.

**“Por que o pneu fica mais cheio depois de rodar?”** O atrito esquenta o pneu e o ar dentro; com volume quase constante, a pressão aumenta. Por isso se calibra com o pneu frio.

**“Se eu tirar o ar de uma garrafa, ela amassa. Quem amassa?”** A pressão atmosférica de fora, que não é mais equilibrada pela de dentro.

**“O gás real se comporta como o ideal?”** Em pressão baixa e temperatura não muito baixa, sim, bem aproximadamente. Perto de virar líquido, o modelo falha.

## Exemplos extras

**Extra 1.** Um pneu é calibrado a 200 kPa (manômetro) a 27 °C. Depois de rodar, o ar chega a 57 °C, volume constante. Qual a nova leitura do manômetro? ($p_{atm} = 101$ kPa)

*Resolução:* Absoluta inicial: 301 kPa; $T$: 300 K → 330 K. $p_2 = 301 \cdot 330/300 \approx 331$ kPa absoluta. Manômetro: $331 - 101 = 230$ kPa.

**Extra 2.** Quantos mols de ar há numa sala de 6 m × 8 m × 3 m a 100 kPa e 300 K?

*Resolução:* $V = 144$ m³; $n = pV/RT = 1{,}0 \times 10^5 \cdot 144/(8{,}31 \cdot 300) \approx 5{,}8 \times 10^3$ mol.

## Atividade experimental investigativa · A seringa de Boyle

*Tempo:* 1 período em grupos de 4

**Pergunta investigativa**

Ao apertar o ar preso numa seringa, como o volume depende da pressão?

**Hipóteses que costumam aparecer**

- "Dobrando a força, o volume cai pela metade."
- "O volume cai em linha reta."
- "O ar não pode ser comprimido."

**Materiais**

Seringa de 20 mL ou 60 mL sem agulha, tampa (ou cola quente na ponta), livros iguais ou pacotes de 1 kg de arroz, régua para medir o diâmetro do êmbolo, uma tábua para apoiar os pesos sobre o êmbolo.

**Segurança**

Sem agulha. Equilibre bem os livros para não caírem.

**Procedimento**

1. Puxe o êmbolo até 20 mL e tampe a ponta.
2. Meça o diâmetro do êmbolo e calcule a área A.
3. Coloque a seringa em pé, apoie a tábua sobre o êmbolo e ponha 0, 1, 2, 3 e 4 kg. Anote o volume em cada caso.
4. Calcule $p = p_{atm} + mg/A$ (use $p_{atm} \approx 101$ kPa).

| Massa (kg) | F = mg (N) | p (kPa) | V (mL) | p · V (kPa·mL) |
|---|---|---|---|---|
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |

**Análise dos dados**

1. Faça o gráfico p × V. É uma reta?
2. O produto p·V ficou aproximadamente constante?
3. Por que é preciso somar a pressão atmosférica?
4. Que fatores atrapalham (atrito do êmbolo, vazamento, temperatura)?

**O que se espera encontrar**

O volume diminui menos que proporcionalmente à massa colocada, porque a pressão já começa em cerca de 101 kPa. Somando $p_{atm}$, o produto p·V fica aproximadamente constante (variação de 5 a 10%, por atrito e vazamento): é a lei de Boyle.

**Retomada dos conceitos**

- **Isotérmica:** $pV$ constante.
- **Pressão absoluta** = manométrica + atmosférica.
- Erros: atrito e vazamento.

**Sem laboratório**

Use a simulação de gases da aula: com T fixa, registre p para 5 volumes e calcule pV; depois fixe V e varie T em kelvin.

## Sem projetor (plano B)

Desenhe o pistão com as partículas e a isoterma (Quadro 1). Faça a demonstração da garrafa PET amassando ao esfriar (ponha um pouco de água quente, tampe e deixe esfriar).

## Pergunta de saída

"Por que nas leis dos gases a temperatura precisa estar em kelvin?" (A proporção vale a partir do zero absoluto.)

---
```
EEEFM Jesus Cristo Rei
Disciplina: Física  Turma: ________  Data: ___/___/____
Professor(a): Gustavo  Aluno(a): ________________________
```

# Lista de exercícios · Estudo dos gases

Habilidades: EM13CNT301FISb/ES (2ª Integral e Técnico · 2º tri); EM13CNT102 (2ª Integral · 2º tri)

**1.** Ao usar pV = nRT, deve-se empregar:

A) temperatura Celsius e pressão apenas manométrica.  
B) temperatura absoluta e pressão absoluta.  
C) temperatura Fahrenheit sem conversão.  
D) qualquer pressão com qualquer unidade de R.  
E) volume sempre em cm³ com R em J/(mol·K).  

**2.** Um mol de gás ideal está a 300 K em 10,0 L. Adote R = 8,314 J/(mol·K). Sua pressão é:

A) 2,4942 kPa  
B) 24,942 kPa  
C) 2494,2 kPa  
D) 249,42 kPa  
E) 300 kPa  

**3.** Um gás ideal fechado se expande isotermicamente de 5,0 L a 10,0 L. Se pi = 200 kPa, pf vale:

A) 100 kPa  
B) 400 kPa  
C) 200 kPa  
D) 50 kPa  
E) 0 kPa  

**4.** A pressão constante, um gás ideal fechado vai de 300 K para 450 K. A razão Vf/Vi é:

A) 2/3  
B) 1  
C) 1,5  
D) 3  
E) 0,5  

**5.** Num recipiente rígido e fechado, a temperatura de um gás ideal passa de 200 K a 400 K. A pressão:

A) cai à metade.  
B) permanece igual.  
C) quadruplica.  
D) fica nula.  
E) dobra.  

**6.** Uma isobárica no gráfico p × V é representada por:

A) segmento horizontal.  
B) segmento vertical.  
C) hipérbole necessariamente.  
D) círculo.  
E) qualquer reta pela origem.  

**7.** Um gás ideal fechado aquece de 20 °C a 40 °C sob pressão constante. Seu volume:

A) dobra porque 40/20 = 2.  
B) não muda porque a pressão é constante.  
C) diminui pela metade.  
D) aumenta cerca de 6,8%.  
E) aumenta 273,15 vezes.  

**8.** Um gás ideal fechado vai do estado pi = 100 kPa, Vi = 10 L, Ti = 300 K ao estado pf = 200 kPa, Tf = 450 K.

a) Calcule Vf.

b) Verifique a igualdade pV/T entre os estados.

c) Esses dados determinam um único caminho p × V? Justifique.

_Espaço para a resolução._

**9.** Um recipiente rígido contém 2,0 mol de gás ideal a 300 K e 100 kPa. A temperatura sobe a 450 K. Use R = 8,314 J/(mol·K).

a) Determine o volume em L.

b) Determine pf.

c) Se o gás for monoatômico, calcule ΔU.

_Espaço para a resolução._

**10.** Um manômetro indica 150 kPa acima da pressão atmosférica de 100 kPa. Um gás ideal ocupa 8,314 L a 250 K.

a) Qual pressão deve entrar em pV = nRT?

b) Calcule n com R = 8,314 J/(mol·K).

c) Cite duas condições em que o modelo ideal pode deixar de ser adequado.

_Espaço para a resolução._

---

# Gabarito e resolução · Estudo dos gases

**1.** **B.** Usar temperatura em K e pressão absoluta, mantendo unidades compatíveis com R. Com p em kPa e V em L, kPa·L = J.

**2.** **D.** $p=nRT/V=1(8{,}314)(300)/10=249{,}42\ \text{kPa}$, pois kPa·L = J.

**3.** **A.** Com n e T constantes, piVi = pfVf; pf = 200 × 5/10 = 100 kPa.

**4.** **C.** V/T é constante: Vf/Vi = Tf/Ti = 450/300 = 1,5.

**5.** **E.** Com n e V fixos, p/T é constante; a temperatura absoluta dobra e a pressão também.

**6.** **A.** p constante corresponde a uma linha horizontal nos eixos p vertical e V horizontal. Em V × T, o aspecto é outro.

**7.** **D.** A razão é 313,15/293,15 ≈ 1,0682. As razões das leis dos gases exigem kelvin.

**8.** a) $V_f=p_iV_iT_f/(T_ip_f)=7{,}5\ \text{L}$. b) $100(10)/300=200(7{,}5)/450\approx3{,}333\ \text{J/K}$. c) Não: dois estados não fixam o percurso; diferentes transformações podem ligá-los, com trabalhos diferentes. **Critérios:** relação (25%); volume (25%); verificação (25%); caminho não determinado (25%).

**9.** a) $V=nRT/p=49{,}884\ \text{L}$. b) $p_f=100(450/300)=150\ \text{kPa}$. c) $\Delta U=\frac32nR\Delta T=3741{,}3\ \text{J}$. **Critérios:** volume (30%); pressão (30%); expressão monoatômica (20%); energia (20%).

**10.** a) $p_{abs}=150+100=250\ \text{kPa}$. b) $n=pV/(RT)=250(8{,}314)/(8{,}314\times250)=1{,}0\ \text{mol}$. c) Alta densidade e proximidade de condensação/mudança de fase, quando tamanho molecular e interações se tornam relevantes. **Critérios:** pressão absoluta (30%); expressão e n (40%); duas condições justificadas (30%).
