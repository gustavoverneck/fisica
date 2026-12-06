"""Material original. Duração e blocos: docs/ia/plano-termologia.md."""
SLUG = 'termodinamica'

SERIE = '2-serie'

TEMA = 'Leis da Termodinâmica, máquinas térmicas e entropia'

CODIGOS = 'EM13CNT301FISb/ES (2ª Integral e Técnico · 2º tri); EM13CNT102 (2ª Integral · 2º tri)'

Q = [('Um gás recebe Q = 600 J e realiza W = 200 J. Com ΔU = Q − W:',
  ['ΔU = 800 J', 'ΔU = −400 J', 'ΔU = 400 J', 'ΔU = 200 J', 'ΔU = 0'],
  'C',
  'Q entra positivo e W realizado pelo sistema é positivo: ΔU = 600 − 200 = 400 J.'),
 ('Um gás é comprimido adiabaticamente e recebe 300 J de trabalho. Na convenção W realizado pelo gás:',
  ['Q = 0, W = −300 J e ΔU = 300 J.',
   'Q = 300 J, W = 0 e ΔU = 0.',
   'Q = 0, W = 300 J e ΔU = −300 J.',
   'Q = W = ΔU = 0.',
   'Q = −300 J, W = 300 J e ΔU = 0.'],
  'A',
  'Adiabático significa Q = 0, não temperatura constante. Trabalho recebido corresponde a W = −300 J; ΔU = 0 '
  '− (−300) = 300 J.'),
 ('Uma expansão quase estática ocorre a 200 kPa de 10 L para 15 L. O trabalho realizado é:',
  ['100 J', '10 000 J', '−1000 J', '1000 J', '40 J'],
  'D',
  'W = pΔV = 200(15 − 10) = 1000 kPa·L = 1000 J.'),
 ('Um gás retorna ao mesmo estado após um ciclo. Então:',
  ['Q líquido é sempre zero.',
   'ΔU = 0 e W líquido = Q líquido.',
   'W líquido é sempre zero.',
   'a entropia de todo o universo sempre diminui.',
   'não pode trocar energia.'],
  'B',
  'U é função de estado; ΔU = 0 no ciclo. A primeira lei dá Q líquido = W líquido, sem exigir que sejam '
  'nulos.'),
 ('Uma máquina recebe 1000 J e rejeita 700 J por ciclo. O trabalho e o rendimento são:',
  ['1700 J e 170%', '700 J e 70%', '300 J e 70%', '1000 J e 100%', '300 J e 30%'],
  'E',
  'W = 1000 − 700 = 300 J; η = W/Qq = 0,30 = 30%.'),
 ('Uma máquina reversível entre 600 K e 300 K tem rendimento:',
  ['50%.', '100%.', '200%.', '25%.', '0%.'],
  'A',
  'ηC = 1 − Tf/Tq = 1 − 300/600 = 0,50. Máquina real entre as mesmas fontes não pode superar esse limite.'),
 ('Uma transferência de 600 J de um reservatório a 600 K para outro a 300 K, sem trabalho, produz:',
  ['ΔS total = 0', 'ΔS total = −1 J/K', 'ΔS total = 3 J/K', 'ΔS total = 1 J/K', 'ΔS total = −3 J/K'],
  'D',
  'Reservatório quente: −600/600 = −1 J/K; frio: 600/300 = 2 J/K; soma = +1 J/K.'),
 ('Um gás ideal monoatômico percorre um ciclo retangular horário: A(10 L,100 kPa) → B(10 L,300 kPa) → C(20 '
  'L,300 kPa) → D(20 L,100 kPa) → A. Use U = 3pV/2.\n'
  '\n'
  'a) Calcule W líquido.\n'
  '\n'
  'b) Calcule o calor total recebido nos trechos AB e BC.\n'
  '\n'
  'c) Calcule o calor total cedido nos trechos CD e DA e verifique a primeira lei no ciclo.',
  None,
  None,
  'a) $W=(300-100)(20-10)=2000\\ \\text{J}$. b) AB: ΔU = 3000 J e W = 0, Q = 3000 J; BC: ΔU = 4500 J e W = '
  '3000 J, Q = 7500 J; entrada total = 10500 J. c) CD: Q = −6000 J; DA: Q = −2500 J; saída em módulo = 8500 '
  'J. Q líquido = 10500 − 8500 = 2000 J = W; ΔU ciclo = 0. **Critérios:** trabalho/área (25%); AB e BC '
  '(30%); CD e DA (30%); verificação (15%).'),
 ('Um refrigerador retira 300 J da fonte fria a 270 K e recebe 100 J de trabalho, rejeitando energia à fonte '
  'quente a 300 K.\n'
  '\n'
  'a) Calcule Qq e COP.\n'
  '\n'
  'b) Calcule o limite reversível do COP.\n'
  '\n'
  'c) Compare e explique por que COP maior que 1 não viola conservação de energia.',
  None,
  None,
  'a) $Q_q=300+100=400\\ \\text{J}$; COP = 300/100 = 3. b) $COP_{rev}=T_f/(T_q-T_f)=270/30=9$. c) 3 < 9, '
  'abaixo do limite. COP mede calor retirado dividido pelo trabalho recebido, não fração de energia '
  'convertida em trabalho; a energia rejeitada inclui os dois aportes. **Critérios:** rejeição (20%); COP '
  '(20%); limite (25%); comparação (15%); explicação (20%).'),
 ('Um mol de gás ideal a 300 K se expande livremente para o vácuo após remover uma divisória em um '
  'recipiente rígido e isolado. O volume de equilíbrio dobra. Use R = 8,314 J/(mol·K).\n'
  '\n'
  'a) Determine Q, W, ΔU e a temperatura final.\n'
  '\n'
  'b) Calcule ΔS do gás usando nR ln(Vf/Vi).\n'
  '\n'
  'c) Por que Q = 0 não implica ΔS = 0 nesse processo?',
  None,
  None,
  'a) Q = 0 (isolado), W = 0 (expansão contra vácuo, sem trabalho externo), ΔU = 0; para gás ideal, Tf = 300 '
  'K. b) $\\Delta S=8{,}314\\ln2\\approx5{,}76\\ \\text{J/K}$. c) O processo é irreversível. ΔS é calculada '
  'por uma trajetória reversível imaginária entre os estados, não por Q real/T de qualquer processo. '
  '**Critérios:** Q e W (25%); ΔU e T (25%); entropia (25%); irreversibilidade e caminho de cálculo (25%).')]

QUADROS = [('Parte 1 de 4 · Primeira lei',
  '## Sistema fechado e sinais\n'
  '$\\Delta U=Q-W$. Q > 0 entra no sistema; W > 0 é trabalho realizado pelo sistema.\n'
  'Compressão com trabalho recebido: W < 0. U é função de estado; Q e W dependem do processo.\n'
  'Pistão quase estático isobárico: $W=p\\Delta V$; área sob a curva p × V. 1 kPa·L = 1 J.\n'
  '## Casos\n'
  'Isocórico: W = 0. Adiabático: Q = 0. Isotérmico de gás ideal: ΔU = 0, Q = W.\n'
  '600 J recebidos e 200 J realizados: ΔU = 400 J. Compressão adiabática com W = −300 J: ΔU = +300 J.'),
 ('Parte 2 de 4 · Ciclos e máquinas',
  '## Ciclo\n'
  'Retorna ao estado inicial: ΔU = 0 e Q líquido = W líquido. Em p × V, ciclo horário tem W líquido '
  'positivo; módulo = área interna.\n'
  'Retângulo entre 100/300 kPa e 10/20 L: W = 2000 J.\n'
  '## Máquina térmica\n'
  'Módulos por ciclo: $Q_q=W+Q_f$; $\\eta=W/Q_q=1-Q_f/Q_q$.\n'
  'Recebe 1000 J, rejeita 700 J: W = 300 J, η = 30%.\n'
  'Segunda lei: não existe máquina cíclica cujo único efeito seja converter integralmente em trabalho o '
  'calor retirado de uma única fonte.'),
 ('Parte 3 de 4 · Carnot e refrigeradores',
  '## Limite entre dois reservatórios\n'
  '$\\eta_C=1-T_f/T_q$, temperaturas em K. Igualdade para máquina reversível; máquina real não supera o '
  'limite.\n'
  'Ciclo de Carnot: duas isotérmicas reversíveis e duas adiabáticas reversíveis. Entre 600 K e 300 K: ηC = '
  '50%.\n'
  '## Refrigerador\n'
  'W aqui é módulo do trabalho recebido: $Q_q=Q_f+W$; $COP=Q_f/W$.\n'
  'Limite reversível: $COP_{rev}=T_f/(T_q-T_f)$.\n'
  'Retira 300 J, recebe 100 J: rejeita 400 J e COP = 3. COP não é rendimento térmico e pode ser maior que '
  '1.\n'
  'A traseira rejeita ao ambiente o calor retirado e a energia recebida como trabalho.'),
 ('Parte 4 de 4 · Entropia',
  '## Entropia e direção\n'
  'Para troca reversível isotérmica: $\\Delta S=Q_{rev}/T$. Unidade J/K. Não use Q real/T como fórmula geral '
  'para qualquer processo.\n'
  'Reservatórios a T constante: $\\Delta S_q=-Q/T_q$ e $\\Delta S_f=Q/T_f$.\n'
  '600 J de 600 K para 300 K: −1 + 2 = +1 J/K para o conjunto.\n'
  '## Segunda lei\n'
  '$\\Delta S_{total}\\ge0$ no conjunto isolado; zero no limite reversível, positiva se irreversível. Um '
  'subsistema pode ter ΔS negativa.\n'
  'Expansão livre de gás ideal isolado: Q = W = ΔU = 0; T final = T inicial; $\\Delta S=nR\\ln(V_f/V_i)>0$.\n'
  '“Desordem” é uma analogia limitada, não definição suficiente.')]

RODAPE = 'Sequência estimada: 200 min. Uma página por bloco; o professor decide onde interromper.'

