"""Materiais originais. Gerar com ferramentas/gerar_materiais.py."""
SLUG = "aceleracao-muv"
SERIE = "1-serie"
TEMA = "Aceleração e MUV"
CODIGOS = "EM13CNT301FISa/ES (Integral e Técnico, 1º trimestre); EM13CNT204FISa/ES (Integral, 1º trimestre)"
Q = [
("Um ônibus mantém 60 km/h em um trecho reto. Nesse intervalo, sua aceleração é:",
 ["60 m/s²", "60 km/h²", "zero", "positiva porque ele anda", "negativa porque há atrito"], "C",
 "A velocidade permanece constante em valor e sentido; portanto, sua variação é zero e a aceleração também é zero. Velocidade alta não implica aceleração alta."),
("Um carrinho em linha reta passa de +2 m/s para +8 m/s em 3 s. Qual sua aceleração média?",
 ["+2 m/s²", "+6 m/s²", "+10 m/s²", "−2 m/s²", "+24 m/s²"], "A",
 r"$a_m=\dfrac{8\ \text{m/s}-2\ \text{m/s}}{3\ \text{s}}=+2\ \text{m/s}^2$. É a variação da velocidade dividida pelo intervalo de tempo."),
("Em um modelo de movimento em uma reta, a aceleração vale +3 m/s² durante todo o intervalo. Isso significa que:",
 ["a velocidade é sempre 3 m/s", "a posição aumenta 3 m a cada segundo", "o móvel percorre 3 m/s²", "a velocidade aumenta algebricamente 3 m/s a cada segundo", "o módulo da velocidade sempre diminui"], "D",
 "m/s² significa (m/s) por segundo. O acréscimo algébrico é +3 m/s em 1 s. Se v for negativa, esse acréscimo reduz seu módulo até a parada; não se pode decidir a rapidez olhando apenas a aceleração."),
("Um carrinho tem velocidade −4 m/s e mantém aceleração −2 m/s² por 1 s. Ao final, ele:",
 ["tem velocidade −2 m/s e fica mais lento", "tem velocidade −6 m/s e fica mais rápido", "tem velocidade +6 m/s e inverte o sentido", "mantém −4 m/s", "para"], "B",
 r"$v=-4\ \text{m/s}+(-2\ \text{m/s}^2)(1\ \text{s})=-6\ \text{m/s}$. O módulo aumenta de 4 m/s para 6 m/s; os sinais iguais de v e a indicam aumento da rapidez."),
("Um veículo parte do repouso, em uma rua reta, com aceleração constante de +2 m/s². Qual sua velocidade em 4 s?",
 ["2 m/s", "4 m/s", "6 m/s", "16 m/s", "8 m/s"], "E",
 r"$v=0\ \text{m/s}+(2\ \text{m/s}^2)(4\ \text{s})=8\ \text{m/s}$. O valor 16 m seria o deslocamento, não a velocidade."),
("Um carrinho parte do repouso na posição 10 m e mantém +2 m/s² por 4 s. Sua posição final é:",
 ["16 m", "18 m", "26 m", "32 m", "42 m"], "C",
 r"$\Delta s=\dfrac{(2\ \text{m/s}^2)(4\ \text{s})^2}{2}=16\ \text{m}$. A posição é $s=10\ \text{m}+16\ \text{m}=26\ \text{m}$. Não confunda posição e deslocamento."),
("Em um modelo de frenagem numa reta, um carrinho tem velocidade inicial +10 m/s e aceleração constante −2 m/s². Qual o deslocamento até parar pela primeira vez?",
 ["25 m", "5 m", "10 m", "50 m", "−25 m"], "A",
 r"Torricelli: $0=(10\ \text{m/s})^2+2(-2\ \text{m/s}^2)\Delta s$. Logo, $\Delta s=25\ \text{m}$. A aceleração é negativa, mas o deslocamento até a parada é positivo."),
("Um veículo parte do repouso na posição 5 m e mantém aceleração +2 m/s² durante 3 s.\n\na) Calcule a velocidade final.\n\nb) Determine deslocamento e posição final.\n\nc) Explique por que não podemos multiplicar a velocidade final pelo tempo para obter o deslocamento.", None, None,
 r"a) $v=0\ \text{m/s}+(2\ \text{m/s}^2)(3\ \text{s})=6\ \text{m/s}$. b) $\Delta s=\dfrac{(2\ \text{m/s}^2)(3\ \text{s})^2}{2}=9\ \text{m}$; $s=5\ \text{m}+9\ \text{m}=14\ \text{m}$. c) A velocidade cresce de 0 m/s até 6 m/s; não vale 6 m/s durante todo o intervalo. A média é 3 m/s, e $\Delta s=(3\ \text{m/s})(3\ \text{s})=9\ \text{m}$. **Critérios:** velocidade (25%); deslocamento (25%); posição (20%); explicação ou média correta (30%)."),
("Um carrinho tem os seguintes registros de velocidade: 0 s → +6 m/s; 1 s → +4 m/s; 2 s → +2 m/s; 3 s → 0 m/s; 4 s → −2 m/s. Admita aceleração constante em todo o intervalo.\n\na) Determine a aceleração e desenhe o gráfico v × t, com unidades.\n\nb) Quando ocorre a inversão do sentido?\n\nc) Em quais intervalos o módulo da velocidade diminui e aumenta?",
 None, None,
 r"a) $a=\dfrac{4\ \text{m/s}-6\ \text{m/s}}{1\ \text{s}}=-2\ \text{m/s}^2$. Gráfico: reta de (0 s; 6 m/s) a (4 s; −2 m/s), cruzando v = 0 m/s em 3 s; eixos t (s) e v (m/s). b) Em 3 s, a velocidade zera e muda de sinal; a aceleração continua −2 m/s². c) De 0 s a 3 s, o módulo diminui; de 3 s a 4 s, aumenta no sentido negativo. **Critérios:** aceleração (20%); gráfico e eixos (25%); instante e mudança de sentido (25%); interpretação dos dois intervalos (15% cada)."),
("Um carrinho parte de 30 m com velocidade inicial −2 m/s e aceleração constante −1 m/s².\n\na) Após deslocamento de −12 m, qual é o módulo da velocidade? Use uma equação que não inclua o tempo.\n\nb) Qual o sinal da velocidade nesse instante? Justifique.\n\nc) Determine a posição final e explique se o módulo da velocidade aumentou ou diminuiu.", None, None,
 r"a) $v^2=(-2\ \text{m/s})^2+2(-1\ \text{m/s}^2)(-12\ \text{m})=28\ \text{m}^2/\text{s}^2$. O módulo é $\sqrt{28}\ \text{m/s}\approx5{,}3\ \text{m/s}$. b) $v\approx-5{,}3\ \text{m/s}$: o móvel já se deslocava no sentido negativo e a aceleração tem o mesmo sinal; não há inversão. c) $s=30\ \text{m}-12\ \text{m}=18\ \text{m}$. O módulo aumentou de 2 m/s para aproximadamente 5,3 m/s. **Critérios:** Torricelli com sinais (25%); módulo (20%); sinal e justificativa (25%); posição (15%); comparação dos módulos (15%).")
]
QUADRO = r"""
## 1. Aceleração e MUV
$a_m=\Delta v/\Delta t$: variação da velocidade por intervalo de tempo. Unidade: m/s², isto é, (m/s) por segundo.

No MUV em uma reta, a aceleração é constante: $a=a_m$. Em tempos iguais, a velocidade varia igualmente; os deslocamentos não são iguais.

## 2. Sinais na reta orientada
- v e a com sinais iguais: módulo da velocidade aumenta.
- Sinais opostos: módulo diminui até parar. Se a continuar, pode haver inversão.
- Velocidade alta não implica aceleração alta. No MU em uma reta, a = 0 m/s².

## 3. Equações (aceleração constante)
$v=v_0+at$; $s=s_0+v_0t+\dfrac{at^2}{2}$.

Sem o tempo: $v^2=v_0^2+2a\Delta s$, com $\Delta s=s-s_0$.

$v,v_0$: m/s; $a$: m/s²; $s,s_0,\Delta s$: m; $t$: s desde o início.

## 4. Exemplo
$s_0=10\ \text{m}$; $v_0=0\ \text{m/s}$; $a=2\ \text{m/s}^2$; $t=4\ \text{s}$.

$v=(2\ \text{m/s}^2)(4\ \text{s})=8\ \text{m/s}$.

$\Delta s=\dfrac{(2\ \text{m/s}^2)(4\ \text{s})^2}{2}=16\ \text{m}$; $s=26\ \text{m}$.

Marcas em 0 s, 1 s, 2 s, 3 s: posições 10 m, 11 m, 14 m, 19 m.
"""
RODAPE = "Copie na ordem: definição, sinais, equações e exemplo. Desenhe uma régua com o sentido positivo."
