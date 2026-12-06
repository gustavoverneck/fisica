"""Material original. Duração e blocos: docs/ia/plano-termologia.md."""
SLUG = 'estudo-gases'

SERIE = '2-serie'

TEMA = 'Estudo dos gases'

CODIGOS = 'EM13CNT301FISb/ES (2ª Integral e Técnico · 2º tri); EM13CNT102 (2ª Integral · 2º tri)'

Q = [('Ao usar pV = nRT, deve-se empregar:',
  ['temperatura Celsius e pressão apenas manométrica.',
   'temperatura absoluta e pressão absoluta.',
   'temperatura Fahrenheit sem conversão.',
   'qualquer pressão com qualquer unidade de R.',
   'volume sempre em cm³ com R em J/(mol·K).'],
  'B',
  'Usar temperatura em K e pressão absoluta, mantendo unidades compatíveis com R. Com p em kPa e V em L, '
  'kPa·L = J.'),
 ('Um mol de gás ideal está a 300 K em 10,0 L. Adote R = 8,314 J/(mol·K). Sua pressão é:',
  ['2,4942 kPa', '24,942 kPa', '2494,2 kPa', '249,42 kPa', '300 kPa'],
  'D',
  '$p=nRT/V=1(8{,}314)(300)/10=249{,}42\\ \\text{kPa}$, pois kPa·L = J.'),
 ('Um gás ideal fechado se expande isotermicamente de 5,0 L a 10,0 L. Se pi = 200 kPa, pf vale:',
  ['100 kPa', '400 kPa', '200 kPa', '50 kPa', '0 kPa'],
  'A',
  'Com n e T constantes, piVi = pfVf; pf = 200 × 5/10 = 100 kPa.'),
 ('A pressão constante, um gás ideal fechado vai de 300 K para 450 K. A razão Vf/Vi é:',
  ['2/3', '1', '1,5', '3', '0,5'],
  'C',
  'V/T é constante: Vf/Vi = Tf/Ti = 450/300 = 1,5.'),
 ('Num recipiente rígido e fechado, a temperatura de um gás ideal passa de 200 K a 400 K. A pressão:',
  ['cai à metade.', 'permanece igual.', 'quadruplica.', 'fica nula.', 'dobra.'],
  'E',
  'Com n e V fixos, p/T é constante; a temperatura absoluta dobra e a pressão também.'),
 ('Uma isobárica no gráfico p × V é representada por:',
  ['segmento horizontal.',
   'segmento vertical.',
   'hipérbole necessariamente.',
   'círculo.',
   'qualquer reta pela origem.'],
  'A',
  'p constante corresponde a uma linha horizontal nos eixos p vertical e V horizontal. Em V × T, o aspecto é '
  'outro.'),
 ('Um gás ideal fechado aquece de 20 °C a 40 °C sob pressão constante. Seu volume:',
  ['dobra porque 40/20 = 2.',
   'não muda porque a pressão é constante.',
   'diminui pela metade.',
   'aumenta cerca de 6,8%.',
   'aumenta 273,15 vezes.'],
  'D',
  'A razão é 313,15/293,15 ≈ 1,0682. As razões das leis dos gases exigem kelvin.'),
 ('Um gás ideal fechado vai do estado pi = 100 kPa, Vi = 10 L, Ti = 300 K ao estado pf = 200 kPa, Tf = 450 '
  'K.\n'
  '\n'
  'a) Calcule Vf.\n'
  '\n'
  'b) Verifique a igualdade pV/T entre os estados.\n'
  '\n'
  'c) Esses dados determinam um único caminho p × V? Justifique.',
  None,
  None,
  'a) $V_f=p_iV_iT_f/(T_ip_f)=7{,}5\\ \\text{L}$. b) $100(10)/300=200(7{,}5)/450\\approx3{,}333\\ '
  '\\text{J/K}$. c) Não: dois estados não fixam o percurso; diferentes transformações podem ligá-los, com '
  'trabalhos diferentes. **Critérios:** relação (25%); volume (25%); verificação (25%); caminho não '
  'determinado (25%).'),
 ('Um recipiente rígido contém 2,0 mol de gás ideal a 300 K e 100 kPa. A temperatura sobe a 450 K. Use R = '
  '8,314 J/(mol·K).\n'
  '\n'
  'a) Determine o volume em L.\n'
  '\n'
  'b) Determine pf.\n'
  '\n'
  'c) Se o gás for monoatômico, calcule ΔU.',
  None,
  None,
  'a) $V=nRT/p=49{,}884\\ \\text{L}$. b) $p_f=100(450/300)=150\\ \\text{kPa}$. c) $\\Delta '
  'U=\\frac32nR\\Delta T=3741{,}3\\ \\text{J}$. **Critérios:** volume (30%); pressão (30%); expressão '
  'monoatômica (20%); energia (20%).'),
 ('Um manômetro indica 150 kPa acima da pressão atmosférica de 100 kPa. Um gás ideal ocupa 8,314 L a 250 K.\n'
  '\n'
  'a) Qual pressão deve entrar em pV = nRT?\n'
  '\n'
  'b) Calcule n com R = 8,314 J/(mol·K).\n'
  '\n'
  'c) Cite duas condições em que o modelo ideal pode deixar de ser adequado.',
  None,
  None,
  'a) $p_{abs}=150+100=250\\ \\text{kPa}$. b) $n=pV/(RT)=250(8{,}314)/(8{,}314\\times250)=1{,}0\\ '
  '\\text{mol}$. c) Alta densidade e proximidade de condensação/mudança de fase, quando tamanho molecular e '
  'interações se tornam relevantes. **Critérios:** pressão absoluta (30%); expressão e n (40%); duas '
  'condições justificadas (30%).')]

QUADROS = [('Parte 1 de 3 · Estado do gás',
  '## Grandezas e modelo\n'
  'Pressão absoluta p, volume V, temperatura absoluta T e quantidade de matéria n.\n'
  '$pV=nRT$; R = 8,314 J/(mol·K).\n'
  'SI: p em Pa, V em m³. Também funciona p em kPa e V em L, pois 1 kPa·L = 1 J. n em mol; T em K.\n'
  '$p_{abs}=p_{man}+p_{atm}$.\n'
  '## Exemplo\n'
  '1 mol, 300 K, 10 L: p = 249,42 kPa.\n'
  'Pressão relaciona-se às colisões com paredes. Partículas e movimentos dos desenhos são esquemáticos.'),
 ('Parte 2 de 3 · Transformações',
  '## Quantidade de gás fixa\n'
  'Isotérmica: T constante; pV = constante; curva hiperbólica em p × V.\n'
  'Isobárica: p constante; V/T = constante; horizontal em p × V.\n'
  'Isocórica: V constante; p/T = constante; vertical em p × V.\n'
  '## Comparações\n'
  'Em 300 K → 450 K, a pressão constante, Vf/Vi = 1,5.\n'
  'Se V dobra a T constante, p cai à metade. Se T dobra em K a V constante, p dobra.\n'
  'Sempre identifique os eixos. Em V × T, isobárica é uma reta; a extrapolação para T = 0 é matemática e '
  'ultrapassa a validade física do gás ideal real.'),
 ('Parte 3 de 3 · Estados e gráficos',
  '## Dois estados de gás fechado ideal\n'
  '$p_iV_i/T_i=p_fV_f/T_f$. Isso não determina sozinho o caminho.\n'
  'Exemplo: 100 kPa, 10 L, 300 K → 200 kPa, 450 K: Vf = 7,5 L.\n'
  '## Energia interna\n'
  'Somente para gás ideal monoatômico no modelo: $U=\\frac32nRT$ e $\\Delta U=\\frac32nR\\Delta T$.\n'
  '## Limites\n'
  'Alta densidade e proximidade de mudanças de fase podem invalidar a aproximação ideal. Não dobre valores '
  'Celsius: 20 °C → 40 °C corresponde a 293,15 K → 313,15 K, razão aproximada 1,068.')]

RODAPE = 'Sequência estimada: 150 min. Uma página por bloco; o professor decide onde interromper.'

