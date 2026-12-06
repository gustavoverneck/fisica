"""Material original. Duração e blocos: docs/ia/plano-termologia.md."""
SLUG = 'temperatura-escalas'

SERIE = '2-serie'

TEMA = 'Temperatura e escalas termométricas'

CODIGOS = 'EM13CNT102FIS/ES · EM13CNT203FIS/ES (2ª Integral e Técnico · 2º tri)'

Q = [('Metal e madeira estão há horas na mesma sala em equilíbrio térmico. Ao tocar, o metal parece mais frio. A '
  'melhor interpretação é:',
  ['O metal está necessariamente abaixo de 0 °C.',
   'A madeira armazena calor como substância.',
   'A sensação depende da transferência de energia e pode diferir mesmo com temperaturas iguais.',
   'Temperaturas iguais exigem massas iguais.',
   'O tato mede diretamente a energia interna.'],
  'C',
  'O metal pode retirar energia da mão mais rapidamente. A sensação não é um termômetro confiável e não '
  'prova diferença de temperatura entre os objetos.'),
 ('A lei zero permite concluir que, se A está em equilíbrio térmico com B e B com C:',
  ['A e C têm a mesma temperatura.',
   'A, B e C têm energias internas iguais.',
   'A e C têm a mesma massa.',
   'A contém o dobro do calor de C.',
   'B deve estar a 0 °C.'],
  'A',
  'Equilíbrio térmico é transitivo: as temperaturas de A e C são iguais. Energia interna e massa podem ser '
  'diferentes.'),
 ('Uma medida de 25 °C corresponde a:',
  ['25 K e 25 °F', '248,15 K e 45 °F', '298,15 K e 57 °F', '298,15 K e 77 °F', '273,15 K e 32 °F'],
  'D',
  '$T=25+273{,}15=298{,}15\\ \\text{K}$; $t_F=1{,}8(25)+32=77\\ ^\\circ\\text{F}$.'),
 ('A temperatura sobe de 10 °C para 40 °C. A variação em kelvin é:',
  ['313,15 K', '30 K', '283,15 K', '50 K', '−30 K'],
  'B',
  'Um intervalo de 1 °C tem o mesmo tamanho que um intervalo de 1 K. Logo, ΔT = 40 − 10 = 30 K. Não se soma '
  '273,15 a uma variação.'),
 ('Um termômetro marca 68 °F. A temperatura em Celsius é:',
  ['36 °C', '0 °C', '100 °C', '10 °C', '20 °C'],
  'E',
  '$t_C=(68-32)/1{,}8=20\\ ^\\circ\\text{C}$.'),
 ('Uma escala X linear marca 10 °X em 0 °C e 60 °X em 100 °C. Em 40 °C, indica:',
  ['30 °X', '20 °X', '50 °X', '70 °X', '40 °X'],
  'A',
  'A relação é x = 10 + 0,5tC; em 40 °C resulta 30 °X.'),
 ('Sobre temperatura e energia interna, qual afirmação é adequada?',
  ['A temperatura mede o total de energia interna de qualquer corpo.',
   'O corpo de maior massa sempre tem maior temperatura.',
   'No equilíbrio térmico não há agitação molecular.',
   'Corpos à mesma temperatura podem ter energias internas diferentes.',
   '0 °C equivale a ausência completa de energia interna.'],
  'D',
  'Energia interna depende também da quantidade de matéria e da substância. A temperatura caracteriza o '
  'estado térmico, sem determinar sozinha a energia interna total.'),
 ('Uma amostra aquece de −10 °C até 50 °C.\n'
  '\n'
  'a) Converta as temperaturas inicial e final para kelvin.\n'
  '\n'
  'b) Calcule a variação em °C, K e °F.',
  None,
  None,
  'a) $T_i=263{,}15\\ \\text{K}$ e $T_f=323{,}15\\ \\text{K}$. b) $\\Delta t_C=60\\ ^\\circ\\text{C}$; '
  '$\\Delta T=60\\ \\text{K}$; $\\Delta t_F=1{,}8(60)=108\\ ^\\circ\\text{F}$. **Critérios:** cada '
  'temperatura absoluta (20% + 20%); variação em Celsius (20%); em kelvin (20%); em Fahrenheit (20%).'),
 ('Uma escala Y linear indica −20 °Y em 0 °C e 180 °Y em 100 °C.\n'
  '\n'
  'a) Obtenha a relação entre y e tC.\n'
  '\n'
  'b) Qual a indicação em 30 °C?\n'
  '\n'
  'c) A quantos °C correspondem 100 °Y?',
  None,
  None,
  'a) A inclinação é $(180+20)/100=2$; $y=2t_C-20$. b) $y=40\\ ^\\circ\\text{Y}$. c) $t_C=(100+20)/2=60\\ '
  '^\\circ\\text{C}$. **Critérios:** inclinação (25%); relação com origem (25%); indicação (25%); conversão '
  'inversa (25%).'),
 ('Um aluno diz: “Uma banheira a 30 °C tem menos energia interna que uma colher a 60 °C, e o metal sempre '
  'está mais frio que a madeira”. Explique os dois problemas e proponha uma forma de comparar as '
  'temperaturas dos objetos.',
  None,
  None,
  'A temperatura maior da colher não basta para comparar energias internas totais: importam quantidade de '
  'matéria, substância e estado. A sensação no metal também depende da taxa de transferência para a mão. '
  'Usar um termômetro em bom contato e esperar equilíbrio térmico fornece uma comparação, respeitando o modo '
  'de uso e a faixa do instrumento. **Critérios:** distinguir energia interna/temperatura (40%); explicar '
  'sensação (30%); procedimento com equilíbrio (30%).')]

QUADROS = [('Estado térmico · bloco 1 de 2',
  '## Temperatura e equilíbrio\n'
  'Temperatura caracteriza o estado térmico. Em contato, a transferência espontânea por diferença de '
  'temperatura vai de maior para menor T.\n'
  'Lei zero: A em equilíbrio com B e B com C implica A em equilíbrio com C.\n'
  'Equilíbrio significa mesma temperatura, não mesma energia interna. O tato depende da transferência de '
  'energia.\n'
  '## Medir\n'
  'Termômetros relacionam uma propriedade mensurável à temperatura. Espere equilíbrio; respeite faixa e '
  'calibração.\n'
  'No gás ideal, temperatura absoluta se relaciona à energia cinética média molecular. Não é a velocidade de '
  'uma única partícula.\n'
  '## Verificação\n'
  'Metal e madeira podem ter mesma T e sensações diferentes. Banheira e colher não têm necessariamente a '
  'mesma U se tiverem mesma T.'),
 ('Escalas e conversões · bloco 2 de 2',
  '## Temperaturas absolutas\n'
  '$T=t_C+273{,}15$ (T em K; tC em °C).\n'
  '$t_F=1{,}8t_C+32$ (tF em °F).\n'
  'Água pura a 1 atm: fusão em 0 °C = 32 °F = 273,15 K; ebulição em 100 °C = 212 °F = 373,15 K.\n'
  '## Variações\n'
  '$\\Delta T(\\text{K})=\\Delta t_C(^\\circ\\text{C})$; $\\Delta t_F=1{,}8\\Delta t_C$.\n'
  'Não some 273,15 a um intervalo. Não use razões entre valores Celsius como razões termodinâmicas.\n'
  '## Exemplo\n'
  '25 °C = 298,15 K = 77 °F. De 25 °C a 40 °C: ΔT = 15 K.\n'
  'Escala linear nova: determine inclinação e origem usando dois pontos.')]

RODAPE = 'Sequência estimada: 100 min. Uma página por bloco; o professor decide onde interromper.'

