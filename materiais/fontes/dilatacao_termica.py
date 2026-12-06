"""Material original. Duração e blocos: docs/ia/plano-termologia.md."""
SLUG = 'dilatacao-termica'

SERIE = '2-serie'

TEMA = 'Dilatação térmica'

CODIGOS = 'EM13CNT102FIS/ES · EM13CNT203FIS/ES (2ª Integral e Técnico · 2º tri)'

Q = [('Uma barra livre é aquecida, com coeficiente de dilatação positivo. No modelo microscópico adequado:',
  ['Os átomos aumentam de diâmetro na mesma razão do comprimento.',
   'A distância média entre partículas pode aumentar; elas não precisam aumentar de tamanho.',
   'As partículas deixam de interagir.',
   'A massa aumenta obrigatoriamente.',
   'A temperatura deve ficar constante.'],
  'B',
  'A dilatação macroscópica está ligada à mudança das distâncias médias entre partículas, associada às '
  'interações e à agitação térmica.'),
 ('Uma barra de 2,0 m tem α = 12 × 10⁻⁶ K⁻¹ e aquece 50 K. A dilatação linear é:',
  ['1,2 m', '0,12 mm', '12 mm', '1,2 mm', '120 mm'],
  'D',
  '$\\Delta L=2{,}0(12\\times10^{-6})(50)\\ \\text{m}=0{,}0012\\ \\text{m}=1{,}2\\ \\text{mm}$.'),
 ('Mantendo α e ΔT, dobra-se apenas o comprimento inicial da barra. A variação de comprimento:',
  ['dobra.', 'cai à metade.', 'permanece igual.', 'quadruplica.', 'fica negativa.'],
  'A',
  '$\\Delta L=L_0\\alpha\\Delta T$ é proporcional a $L_0$, nas hipóteses do modelo.'),
 ('Uma chapa homogênea e isotrópica com um furo circular é aquecida livremente. O furo:',
  ['fecha sempre.',
   'mantém o raio porque não contém material.',
   'cresce no mesmo modelo de expansão das dimensões da chapa.',
   'transforma-se obrigatoriamente em quadrado.',
   'cresce apenas se a chapa receber matéria.'],
  'C',
  'Imagine o furo preenchido pelo mesmo material: essa região também expandiria. As bordas se afastam nas '
  'condições do enunciado.'),
 ('Para pequenas deformações de um material isotrópico com α = 10 × 10⁻⁶ K⁻¹, o coeficiente volumétrico é '
  'aproximadamente:',
  ['α/3', 'α²', '2α', '10 × 10⁻¹² K⁻²', '30 × 10⁻⁶ K⁻¹'],
  'E',
  'No modelo de pequenas deformações, γ ≈ 3α = 30 × 10⁻⁶ K⁻¹.'),
 ('Uma peça livre esfria 20 K, com α positivo e constante. Qual sinal de ΔL é previsto?',
  ['Positivo.', 'Negativo.', 'Nulo para qualquer peça.', 'Igual ao sinal da massa.', 'Sem relação com ΔT.'],
  'B',
  'ΔT é negativo. Como L0 e α são positivos, ΔL é negativo: ocorre contração e o comprimento final permanece '
  'positivo.'),
 ('Água líquida pura, a pressão aproximadamente atmosférica, é aquecida de 0 °C a 4 °C. Seu volume tende a:',
  ['aumentar como o de todo material.',
   'dobrar.',
   'ficar exatamente fixo.',
   'diminuir, com aumento da densidade.',
   'desaparecer.'],
  'D',
  'A água possui comportamento anômalo nesse intervalo: sua densidade cresce até perto de 4 °C, e o volume '
  'de uma massa fixa diminui.'),
 ('Uma placa livre, homogênea e isotrópica tem área inicial de 2,0 m² e α = 10 × 10⁻⁶ K⁻¹. Ela aquece 50 K.\n'
  '\n'
  'a) Estime β.\n'
  '\n'
  'b) Calcule ΔA e a área final.\n'
  '\n'
  'c) Explique a hipótese usada.',
  None,
  None,
  'a) $\\beta\\approx2\\alpha=20\\times10^{-6}\\ \\text{K}^{-1}$. b) $\\Delta '
  'A\\approx2{,}0(20\\times10^{-6})(50)=0{,}0020\\ \\text{m}^2$; $A_f=2{,}0020\\ \\text{m}^2$. c) Pequenas '
  'deformações, material isotrópico e coeficiente aproximadamente constante, com expansão livre. '
  '**Critérios:** β (25%); ΔA (30%); área final (20%); hipóteses (25%).'),
 ('Um recipiente de capacidade inicial 1,0 L está cheio de um líquido. No intervalo, γ do líquido = 600 × '
  '10⁻⁶ K⁻¹ e γ do recipiente = 30 × 10⁻⁶ K⁻¹. Aquece-se 50 K. Despreze evaporação.\n'
  '\n'
  'a) Calcule a expansão do líquido.\n'
  '\n'
  'b) Calcule o aumento da capacidade.\n'
  '\n'
  'c) Estime quanto transborda.',
  None,
  None,
  'a) $\\Delta V_l=1{,}0(600\\times10^{-6})(50)=0{,}030\\ \\text{L}$. b) $\\Delta '
  'V_r=1{,}0(30\\times10^{-6})(50)=0{,}0015\\ \\text{L}$. c) $V_{trans}\\approx0{,}0285\\ \\text{L}=28{,}5\\ '
  '\\text{mL}$. **Critérios:** expansão do líquido (30%); capacidade (30%); diferença (25%); unidade em mL '
  '(15%).'),
 ('Explique por que uma ponte pode precisar de juntas de dilatação e por que não basta usar ΔL = L0αΔT para '
  'calcular a força numa peça rigidamente presa. Em seguida, descreva o que acontece com o furo de uma chapa '
  'livre aquecida.',
  None,
  None,
  'Juntas permitem acomodar mudanças de comprimento. Se a expansão estiver impedida, podem surgir tensões; '
  'calcular forças exige também um modelo mecânico, propriedades elásticas e condições de apoio. Na chapa '
  'homogênea, isotrópica e livre, com α positivo, o furo aumenta; pode ser imaginado preenchido pelo mesmo '
  'material. **Critérios:** função das juntas (30%); limites e necessidade do modelo mecânico (40%); furo e '
  'condições (30%).')]

QUADROS = [('Comprimento e modelo · bloco 1 de 2',
  '## Dilatação linear livre\n'
  '$\\Delta L=L_0\\alpha\\Delta T$; $L_f=L_0+\\Delta L$.\n'
  'L e ΔL em m; α em K⁻¹; ΔT em K ou °C (intervalos iguais).\n'
  'Material e faixa de temperatura importam. Modelo de pequenas deformações e α constante.\n'
  '## Relações\n'
  'Dobrar L0, α ou ΔT, mantendo os outros, dobra ΔL. Esfriar com α positivo dá ΔL negativo.\n'
  '## Exemplo\n'
  'L0 = 2 m; α = 12 × 10⁻⁶ K⁻¹; ΔT = 50 K: ΔL = 1,2 mm.\n'
  'Os átomos não crescem. Mudam as distâncias médias. Peças presas podem desenvolver tensões: expansão livre '
  'não calcula sozinha essas forças.'),
 ('Área, volume e exceções · bloco 2 de 2',
  '## Material isotrópico, pequenas deformações\n'
  '$\\Delta A\\approx A_0\\beta\\Delta T$; $\\beta\\approx2\\alpha$.\n'
  '$\\Delta V\\approx V_0\\gamma\\Delta T$; $\\gamma\\approx3\\alpha$.\n'
  'Coeficientes em K⁻¹. Áreas em m²; volumes em m³ (ou unidades consistentes).\n'
  'Furos de chapas livres se expandem como uma região preenchida pelo mesmo material.\n'
  '## Expansão aparente de líquido\n'
  'Recipiente inicialmente cheio: $\\Delta V_{apar}\\approx V_0(\\gamma_l-\\gamma_r)\\Delta T$. Considere os '
  'dois materiais.\n'
  '## Água\n'
  'Perto de 1 atm, a densidade da água líquida é máxima em torno de 4 °C. De 0 °C a 4 °C, aquecer pode '
  'reduzir o volume.')]

RODAPE = 'Sequência estimada: 100 min. Uma página por bloco; o professor decide onde interromper.'

