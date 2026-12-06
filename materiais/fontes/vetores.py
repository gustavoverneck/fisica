"""
Fonte dos materiais de "vetores".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/vetores.py
"""
SLUG = "vetores"
SERIE = "1-serie"
TEMA = "Vetores"
CODIGOS = "EM13CNT204FISa/ES · EM13CNT301FISa/ES · EM13CNT205FISb/ES (1ª série · Integral); EM13CNT301FISa/ES (1ª série · Técnico)"

Q = [
 ("Qual destas grandezas é vetorial?",
  ["Massa", "Tempo", "Temperatura", "Velocidade", "Energia"],
  "D", "A velocidade precisa de módulo, direção e sentido."),
 ("Um vetor fica totalmente descrito quando se informam:",
  ["só o módulo.", "módulo e unidade.", "módulo, direção e sentido.", "direção e sentido.", "só o sinal."],
  "C", "São as três características de um vetor."),
 ("Duas forças de 8 N e 5 N, de mesma direção e mesmo sentido, atuam num objeto. A resultante vale:",
  ["3 N", "5 N", "8 N", "13 N", "40 N"],
  "D", "Mesmo sentido: $8 + 5 = 13$ N."),
 ("Duas pessoas puxam uma caixa em sentidos opostos, com 30 N e 18 N. A resultante tem módulo:",
  ["48 N, no sentido da força de 30 N.", "12 N, no sentido da força de 30 N.", "12 N, no sentido da força de 18 N.", "zero.", "24 N."],
  "B", "Opostos: $30 - 18 = 12$ N, no sentido da maior."),
 ("Dois vetores perpendiculares têm módulos 9 e 12. O módulo da resultante é:",
  ["21", "3", "15", "108", "10,5"],
  "C", "$R = \\sqrt{9^2 + 12^2} = \\sqrt{225} = 15$."),
 ("Dois vetores de módulos 6 e 4 podem ter resultante de módulo:",
  ["entre 2 e 10, conforme o ângulo entre eles.", "sempre 10.", "sempre 2.", "qualquer valor acima de 10.", "sempre 7,2."],
  "A", "O mínimo é com sentidos opostos (2) e o máximo com mesmo sentido (10)."),
 ("Uma força de 40 N faz 60° com a horizontal ($\\cos 60° = 0{,}50$). Sua componente horizontal vale:",
  ["40 N", "20 N", "34,6 N", "80 N", "10 N"],
  "B", "$F_x = 40 \\cdot \\cos 60° = 40 \\cdot 0{,}50 = 20$ N."),
 ("Um entregador de bicicleta anda 300 m para o norte e depois 400 m para o leste.\n\na) Qual a distância percorrida?\n\nb) Qual o módulo do deslocamento?\n\nc) Por que os dois valores são diferentes?",
  None, None,
  "a) $300 + 400 = 700$ m.\n\nb) $\\sqrt{300^2 + 400^2} = 500$ m.\n\nc) A distância soma todo o caminho; o deslocamento é o vetor do início ao fim, e os trechos são perpendiculares.\n\n**Critérios:** a) 25%; b) 45%; c) 30%."),
 ("Um avião voa para o norte a 240 km/h em relação ao ar, e o vento sopra para o leste a 70 km/h.\n\na) Faça o desenho dos vetores e da resultante.\n\nb) Calcule a velocidade do avião em relação ao solo.",
  None, None,
  "a) Vetor de 240 para cima, de 70 para a direita (ponta à cauda) e resultante inclinada.\n\nb) $\\sqrt{240^2 + 70^2} = \\sqrt{62\\,500} = 250$ km/h.\n\n**Critérios:** a) desenho com ponta à cauda (40%); b) cálculo (60%)."),
 ("Uma criança puxa um carrinho com uma corda, com força de 50 N, inclinada 37° acima da horizontal ($\\cos 37° = 0{,}80$; $\\operatorname{sen} 37° = 0{,}60$).\n\na) Calcule a componente horizontal da força.\n\nb) Calcule a componente vertical.\n\nc) Qual delas faz o carrinho andar para frente?",
  None, None,
  "a) $F_x = 50 \\cdot 0{,}80 = 40$ N.\n\nb) $F_y = 50 \\cdot 0{,}60 = 30$ N.\n\nc) A horizontal (40 N). A vertical só alivia o apoio do carrinho no chão.\n\n**Critérios:** a) 35%; b) 35%; c) 30%."),
]

QUADRO = r"""
## VETORES

**Escalar:** número + unidade (massa, tempo, temperatura).

**Vetorial:** módulo + direção + sentido (deslocamento, velocidade, força).

## SOMA DE VETORES (ponta à cauda)

- Mesmo sentido: $R = A + B$
- Sentidos opostos: $R = A - B$ (no sentido do maior)
- Perpendiculares: $R^2 = A^2 + B^2$
- Sempre: $|A - B| \le R \le A + B$

## DECOMPOSIÇÃO

$A_x = A \cdot \cos\theta$  ·  $A_y = A \cdot \operatorname{sen}\theta$  ($\theta$: ângulo com a horizontal)

## EXEMPLO

Barco a 4 m/s atravessando, rio a 3 m/s: $v = \sqrt{4^2 + 3^2} = 5$ m/s.
"""
RODAPE = "Cabe em um quadro. Desenhe as setas ponta à cauda ao lado de cada caso."
