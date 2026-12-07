"""
Fonte dos materiais de "leis-kepler".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/leis_kepler.py
"""
SLUG = "leis-kepler"
SERIE = "2-serie"
TEMA = "Leis de Kepler"
CODIGOS = "EM13CNT201FIS/ES · EM13CNT204 · EM13CNT209FIS/ES (2ª série · Integral e Técnico · 1º tri)"

Q = [
 ("Segundo a 1ª lei de Kepler, as órbitas dos planetas são:",
  ["círculos com o Sol no centro.", "elipses com o Sol num dos focos.", "elipses com o Sol no centro.", "círculos com a Terra no centro.", "retas."],
  "B", "Elipses, com o Sol num foco."),
 ("O ponto da órbita mais próximo do Sol chama-se:",
  ["afélio.", "periélio.", "perigeu.", "apogeu.", "foco."],
  "B", "Periélio (o mais distante é o afélio)."),
 ("Pela 2ª lei de Kepler, um planeta se move:",
  ["com velocidade constante.", "mais rápido no afélio.", "mais rápido no periélio.", "mais devagar perto do Sol.", "sempre na mesma distância do Sol."],
  "C", "Áreas iguais em tempos iguais: perto do Sol, anda mais para varrer a mesma área."),
 ("As estações do ano na Terra são causadas principalmente:",
  ["pela variação da distância Terra–Sol.", "pela inclinação do eixo de rotação da Terra.", "pela velocidade da Terra na órbita.", "pela Lua.", "pela excentricidade da órbita."],
  "B", "A Terra está mais perto do Sol no início de janeiro, inverno no hemisfério norte; o que importa é a inclinação."),
 ("A 3ª lei de Kepler afirma que, para todos os planetas do Sistema Solar, é constante:",
  ["$T \\cdot a$", "$T/a$", "$T^2/a^3$", "$T^3/a^2$", "$a^2/T$"],
  "C", "$T^2/a^3$ = constante."),
 ("Um planeta que está mais longe do Sol que outro tem:",
  ["período menor.", "período maior.", "o mesmo período.", "período zero.", "órbita mais achatada, sempre."],
  "B", "Pela 3ª lei, maior $a$ → maior $T$."),
 ("Kepler chegou às suas leis analisando principalmente:",
  ["fotografias de telescópio.", "as medidas da posição de Marte feitas por Tycho Brahe.", "a queda de corpos na Terra.", "o movimento da Lua.", "imagens de satélites."],
  "B", "Dados de Tycho Brahe, os mais precisos da época, sobretudo de Marte."),
 ("Um asteroide orbita o Sol a uma distância média de 9 UA.\n\na) Use a 3ª lei (em anos e UA, $T^2 = a^3$) para calcular seu período.\n\nb) Compare com o período da Terra.",
  None, None,
  "a) $T^2 = 9^3 = 729 \\Rightarrow T = 27$ anos.\n\nb) 27 vezes o período da Terra (1 ano).\n\n**Critérios:** a) 70%; b) 30%."),
 ("Use a tabela: Marte tem $a = 1{,}52$ UA e $T = 1{,}88$ ano.\n\na) Calcule $T^2$ e $a^3$.\n\nb) Os valores confirmam a 3ª lei? Explique.",
  None, None,
  "a) $T^2 = 1{,}88^2 \\approx 3{,}53$; $a^3 = 1{,}52^3 \\approx 3{,}51$.\n\nb) Sim: $T^2/a^3 \\approx 1$, o mesmo valor da Terra (1 ano, 1 UA).\n\n**Critérios:** a) 50%; b) 50%."),
 ("Um cometa tem órbita muito alongada. Explique, usando a 2ª lei de Kepler, por que ele passa pouco tempo perto do Sol e muito tempo longe.",
  None, None,
  "A linha Sol–cometa varre áreas iguais em tempos iguais. Perto do Sol, essa linha é curta, e o cometa precisa andar muito para varrer a área: passa rápido. Longe, a linha é longa, e um pequeno deslocamento já varre a área: anda devagar e fica muito tempo lá.\n\n**Critérios:** enunciado da lei (40%); aplicação (60%)."),
]

QUADRO = r"""
## LEIS DE KEPLER

Kepler (1609 e 1619), a partir das medidas de Marte feitas por Tycho Brahe.

**1ª lei:** órbitas são **elipses** com o Sol num **foco**. Periélio (mais perto) e afélio (mais longe). Planetas: quase círculos (Terra: e = 0,017).

**2ª lei:** áreas iguais em tempos iguais → **mais rápido no periélio**.

**3ª lei:** $\dfrac{T^2}{a^3}$ = constante. Em anos e UA: $T^2 = a^3$.

## CUIDADO

Estações do ano: inclinação do eixo, não a distância ao Sol.

## EXEMPLO

$a = 4$ UA: $T^2 = 64 \Rightarrow T = 8$ anos. Júpiter (5,2 UA): $T \approx 11{,}9$ anos.
"""
RODAPE = "Cabe em um quadro. Desenhe a elipse com o Sol num foco e duas áreas iguais."
