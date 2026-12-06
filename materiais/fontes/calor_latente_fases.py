"""Material original. Duração e blocos: docs/ia/plano-termologia.md."""
SLUG = 'calor-latente-fases'

SERIE = '2-serie'

TEMA = 'Calor latente e mudanças de fase'

CODIGOS = 'EM13CNT102FIS/ES · EM13CNT203FIS/ES (2ª Integral e Técnico · 2º tri)'

Q = [('Durante a fusão de uma substância pura em equilíbrio a pressão constante:',
  ['a temperatura precisa subir sem parar.',
   'pode haver recebimento de energia com temperatura constante.',
   'não há transferência de energia.',
   'a massa desaparece.',
   'todas as interações moleculares deixam de existir.'],
  'B',
  'A energia pode transformar a fase mantendo a temperatura de fusão enquanto coexistem as fases, nas '
  'condições indicadas.'),
 ('A energia necessária para fundir 0,20 kg de gelo já a 0 °C, adotando Lf = 334 kJ/kg, é:',
  ['1670 kJ', '0,668 kJ', '668 kJ', '66,8 kJ', '16,7 kJ'],
  'D',
  '$Q=mL_f=0{,}20(334)=66{,}8\\ \\text{kJ}$.'),
 ('A passagem direta de sólido para gás é chamada:',
  ['sublimação.', 'fusão.', 'condensação.', 'solidificação.', 'liquefação.'],
  'A',
  'Sublimação é sólido → gás; a passagem inversa pode ser chamada deposição ou ressublimação.'),
 ('No gráfico T × Q de aquecimento de substância pura a pressão constante, um patamar pode indicar:',
  ['Q = 0 durante todo o trecho.',
   'massa nula.',
   'coexistência de fases durante a transformação.',
   'temperatura absoluta nula.',
   'um erro obrigatório do instrumento.'],
  'C',
  'Recebe-se energia enquanto muda a fração de cada fase. ΔT = 0 não implica Q = 0 durante a mudança de '
  'fase.'),
 ('Para vaporizar 0,10 kg de água já a 100 °C, a 1 atm, adote Lv = 2260 kJ/kg. A energia é:',
  ['22,6 kJ', '2,26 kJ', '2260 kJ', '0,226 kJ', '226 kJ'],
  'E',
  '$Q=0{,}10(2260)=226\\ \\text{kJ}$.'),
 ('Qual afirmação sobre evaporação e ebulição é adequada?',
  ['Evaporação só ocorre a 100 °C.',
   'Evaporação pode ocorrer na superfície abaixo da temperatura de ebulição.',
   'A temperatura de ebulição independe da pressão.',
   'Ebulição não envolve bolhas.',
   'Evaporar exige congelar o líquido antes.'],
  'B',
  'Evaporação pode ocorrer abaixo da ebulição. A ebulição envolve formação de vapor no interior e depende da '
  'pressão externa.'),
 ('Se a mesma substância, na mesma transição e pressão, tiver sua massa dobrada, a energia de mudança de '
  'fase completa:',
  ['cai à metade.', 'permanece igual.', 'quadruplica.', 'dobra.', 'fica negativa em qualquer caso.'],
  'D',
  'O módulo da energia é $|Q|=mL$. O calor latente específico permanece o mesmo nas condições adotadas.'),
 ('Calcule a energia para levar 0,20 kg de gelo a −10 °C até água a 20 °C, a 1 atm, sem perdas. Adote c gelo '
  '= 2100 J/(kg·K), c água = 4200 J/(kg·K), Lf = 334 000 J/kg. Separe e nomeie as etapas.',
  None,
  None,
  'Aquecer gelo: $Q_1=0{,}20(2100)(10)=4200\\ \\text{J}$. Fundir: $Q_2=0{,}20(334000)=66800\\ \\text{J}$. '
  'Aquecer água: $Q_3=0{,}20(4200)(20)=16800\\ \\text{J}$. Total: $Q=87800\\ \\text{J}=87{,}8\\ \\text{kJ}$. '
  '**Critérios:** identificar três etapas (20%); cada energia (20% + 20% + 20%); soma com unidade (20%).'),
 ('Uma amostra de 0,10 kg de gelo está a 0 °C e recebe 16,7 kJ a 1 atm. Use Lf = 334 kJ/kg, sem perdas.\n'
  '\n'
  'a) Quanto gelo derrete?\n'
  '\n'
  'b) Que fases restam e qual a temperatura final?\n'
  '\n'
  'c) Esboce esse trecho no gráfico T × Q.',
  None,
  None,
  'a) $m_f=16{,}7/334=0{,}050\\ \\text{kg}$. b) Restam 0,050 kg de gelo e 0,050 kg de água a 0 °C. c) Trecho '
  'horizontal em T = 0 °C, de Q = 0 a 16,7 kJ; a fusão completa exigiria 33,4 kJ. **Critérios:** massa '
  'transformada (30%); massas restantes (25%); temperatura justificada (25%); gráfico com eixos/unidades '
  '(20%).'),
 ('Misturam-se 0,10 kg de gelo a 0 °C e 0,20 kg de água a 20 °C num recipiente isolado desprezível, a '
  'aproximadamente 1 atm. Adote c água = 4200 J/(kg·K), Lf = 334 000 J/kg.\n'
  '\n'
  'a) A água consegue derreter todo o gelo?\n'
  '\n'
  'b) Determine a temperatura e as massas de gelo e água no equilíbrio.',
  None,
  None,
  'a) Água ao esfriar até 0 °C cede 16800 J, menos que 33400 J necessários para fundir todo o gelo. b) Funde '
  '$16800/334000\\approx0{,}0503\\ \\text{kg}$. Restam aproximadamente 0,0497 kg de gelo e 0,2503 kg de '
  'água, a 0 °C. **Critérios:** energia disponível (25%); comparação com fusão total (25%); temperatura '
  '(20%); massas finais com conservação (30%).')]

QUADROS = [('Mudanças e patamares · bloco 1 de 2',
  '## Transições\n'
  'Sólido ↔ líquido: fusão/solidificação. Líquido ↔ gás: vaporização/condensação. Sólido ↔ gás: '
  'sublimação/deposição.\n'
  'Substância pura em equilíbrio, pressão constante: pode mudar de fase com T constante.\n'
  '## Calor latente\n'
  '$|Q|=mL$; L em J/kg; m em kg; Q em J. Aquecer/fundir/vaporizar recebe energia; solidificar/condensar cede '
  'energia nas condições usuais.\n'
  '## Exemplo\n'
  '0,20 kg de gelo já a 0 °C, a 1 atm: Q = 0,20 × 334 kJ/kg = 66,8 kJ para fusão completa.\n'
  'Patamar em T × Q não significa Q = 0. A extensão horizontal é proporcional a mL.'),
 ('Curvas e processos combinados · bloco 2 de 2',
  '## Separe etapas\n'
  'Uma fase: $Q=mc\\Delta T$. Transição: $|Q|=mL$. Some energias de cada etapa com os sinais adequados.\n'
  'Exemplo, 0,20 kg de gelo a −10 °C até água a 20 °C:\n'
  'Q1 = 4,2 kJ; Q2 = 66,8 kJ; Q3 = 16,8 kJ; total = 87,8 kJ.\n'
  '## Curva e tempo\n'
  'T × Q: trechos inclinados e patamares. Se P absorvida é constante e sem perdas, $Q=P\\Delta t$ permite '
  'relacionar Q e tempo.\n'
  '## Cuidados\n'
  'A pressão altera a ebulição. Evaporação pode ocorrer na superfície abaixo da ebulição.\n'
  'Misturas com gelo: confira se a energia disponível funde todo o gelo antes de supor Tf > 0 °C.')]

RODAPE = 'Sequência estimada: 100 min. Uma página por bloco; o professor decide onde interromper.'

