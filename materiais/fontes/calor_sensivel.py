"""Material original. Duração e blocos: docs/ia/plano-termologia.md."""
SLUG = 'calor-sensivel'

SERIE = '2-serie'

TEMA = 'Calor sensível'

CODIGOS = 'EM13CNT102FIS/ES · EM13CNT203FIS/ES (2ª Integral e Técnico · 2º tri)'

Q = [('Calor, em termodinâmica, designa:',
  ['a energia interna armazenada em um corpo.',
   'a temperatura medida em joules.',
   'uma substância contida em objetos quentes.',
   'a transferência de energia por diferença de temperatura.',
   'apenas energia de movimento de um corpo inteiro.'],
  'D',
  'Calor é energia em trânsito devido à diferença de temperatura. Energia interna caracteriza o estado; um '
  'corpo não armazena calor como substância.'),
 ('Duas amostras de mesma massa, na mesma fase e sem perdas, recebem a mesma energia. A de maior calor '
  'específico:',
  ['tem menor variação de temperatura.',
   'tem sempre maior temperatura final.',
   'não recebe energia.',
   'tem menor massa.',
   'precisa mudar de fase.'],
  'A',
  '$\\Delta T=Q/(mc)$: para Q e m fixos, maior c implica menor ΔT, dentro das hipóteses.'),
 ('Uma massa de 0,50 kg, com c = 4200 J/(kg·K), recebe 84 000 J sem perdas nem mudança de fase. Sua variação '
  'de temperatura é:',
  ['20 K', '10 K', '40 K', '80 K', '168 K'],
  'C',
  '$\\Delta T=84000/(0{,}50\\times4200)=40\\ \\text{K}$.'),
 ('A capacidade térmica de uma peça de 2,0 kg com c = 500 J/(kg·K) vale:',
  ['250 J/K', '1000 J/K', '500 J/K', '0,004 J/K', '1000 K/J'],
  'B',
  '$C=mc=2{,}0(500)=1000\\ \\text{J/K}$.'),
 ('No gráfico T × Q de uma amostra sem mudança de fase e com c constante, a inclinação é:',
  ['mc', 'c/m', 'Q/m', 'm/c', '1/(mc)'],
  'E',
  'De T = T0 + Q/(mc), o coeficiente angular é 1/(mc), em K/J se Q estiver em J.'),
 ('Massas iguais de água, a 80 °C e 20 °C, são misturadas em recipiente isolado de capacidade desprezível. A '
  'temperatura de equilíbrio será:',
  ['50 °C', '100 °C', '60 °C', '30 °C', '20 °C'],
  'A',
  'Como as massas e os calores específicos são iguais, Tf = (80 + 20)/2 = 50 °C, sem perdas nem mudança de '
  'fase.'),
 ('Uma amostra esfria de 60 °C a 20 °C, sem mudar de fase e com c positivo. Na convenção Q recebido '
  'positivo:',
  ['Q é sempre zero.',
   'Q é positivo porque há agitação.',
   'a massa se torna negativa.',
   'Q é negativo.',
   'ΔT é positivo.'],
  'D',
  'ΔT = −40 K; Q = mcΔT < 0. A amostra cede energia por calor.'),
 ('Um bloco de 0,80 kg, com c = 500 J/(kg·K), aquece de 20 °C a 70 °C. Sem perdas ou mudança de fase:\n'
  '\n'
  'a) calcule a capacidade térmica;\n'
  '\n'
  'b) calcule a energia recebida;\n'
  '\n'
  'c) determine o tempo se absorver potência constante de 100 W.',
  None,
  None,
  'a) $C=0{,}80(500)=400\\ \\text{J/K}$. b) $\\Delta T=50\\ \\text{K}$; $Q=400(50)=20000\\ \\text{J}$. c) '
  '$\\Delta t=Q/P=200\\ \\text{s}$. **Critérios:** capacidade (25%); variação (15%); energia (35%); tempo '
  '(25%).'),
 ('Misturam-se 0,20 kg de água a 80 °C e 0,30 kg de água a 20 °C. O sistema é isolado; despreze o '
  'recipiente, perdas e mudança de fase. Adote c = 4200 J/(kg·K).\n'
  '\n'
  'a) Escreva o balanço.\n'
  '\n'
  'b) Calcule Tf.\n'
  '\n'
  'c) Calcule Q de cada porção.',
  None,
  None,
  'a) $0{,}20c(T_f-80)+0{,}30c(T_f-20)=0$. b) $T_f=(0{,}20\\times80+0{,}30\\times20)/0{,}50=44\\ '
  '^\\circ\\text{C}$. c) $Q_q=0{,}20(4200)(44-80)=-30240\\ \\text{J}$; $Q_f=0{,}30(4200)(44-20)=30240\\ '
  '\\text{J}$. **Critérios:** balanço (30%); temperatura (30%); cada energia com sinal (20% + 20%).'),
 ('No laboratório, mantenha Q = 42 kJ e c = 4200 J/(kg·K), com T0 = 20 °C.\n'
  '\n'
  'a) Preveja ΔT e Tf para m = 1 kg e m = 2 kg.\n'
  '\n'
  'b) Compare as inclinações T × Q.\n'
  '\n'
  'c) Explique por que incluir um calorímetro de capacidade não desprezível altera o balanço.',
  None,
  None,
  'a) Para 1 kg: ΔT = 10 K e Tf = 30 °C; para 2 kg: ΔT = 5 K e Tf = 25 °C. b) A segunda inclinação é metade '
  'da primeira, pois vale 1/(mc). c) O recipiente também troca energia: incluir '
  '$Q_{cal}=C_{cal}(T_f-T_{cal,i})$ em $\\sum Q=0$ no sistema isolado. **Critérios:** quatro valores (40%); '
  'inclinação e razão (30%); balanço com recipiente (30%).')]

QUADROS = [('Q, massa e temperatura · bloco 1 de 2',
  '## Calor sensível\n'
  'Calor é transferência de energia por diferença de temperatura; não é energia armazenada.\n'
  '$Q=mc\\Delta T$; $C=mc$; $Q=C\\Delta T$.\n'
  'Q em J; m em kg; c em J/(kg·K); C em J/K; ΔT em K ou °C.\n'
  'Sem mudança de fase, com c aproximadamente constante. Q > 0 aquece; Q < 0 esfria nesse modelo.\n'
  '## Gráfico T × Q\n'
  '$T=T_0+Q/(mc)$. Inclinação = 1/(mc). Mesma Q: maior m ou c, menor ΔT.\n'
  '## Exemplo\n'
  '0,50 kg, c = 4200 J/(kg·K), Q = 84 kJ: ΔT = 40 K. Se T0 = 20 °C, Tf = 60 °C.'),
 ('Calorimetria · bloco 2 de 2',
  '## Balanço no sistema isolado\n'
  '$\\sum Q=0$. Para cada corpo: $Q_i=m_ic_i(T_f-T_i)$.\n'
  'Quem esfria tem Q negativo; quem aquece, positivo. Não some módulos sem analisar sinais.\n'
  'Recipiente: $Q_{cal}=C_{cal}(T_f-T_{cal,i})$. Se houver perdas, inclua o ambiente.\n'
  '## Exemplo\n'
  '0,20 kg de água a 80 °C + 0,30 kg a 20 °C, recipiente desprezível:\n'
  '$0{,}20c(T_f-80)+0{,}30c(T_f-20)=0$; Tf = 44 °C.\n'
  '## Energia e potência\n'
  '$Q=P\\Delta t$ se P absorvida for constante. 1 cal = 4,184 J. Se houver mudança de fase, separe as '
  'etapas.')]

RODAPE = 'Sequência estimada: 100 min. Uma página por bloco; o professor decide onde interromper.'

