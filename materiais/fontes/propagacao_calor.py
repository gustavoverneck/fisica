"""Material original. Duração e blocos: docs/ia/plano-termologia.md."""
SLUG = 'propagacao-calor'

SERIE = '2-serie'

TEMA = 'Propagação do calor'

CODIGOS = 'EM13CNT102FIS/ES · EM13CNT203FIS/ES (2ª Integral e Técnico · 2º tri)'

Q = [('Através de uma região de vácuo, qual mecanismo ainda pode transferir energia?',
  ['Convecção.',
   'Condução pelas moléculas do vácuo.',
   'Radiação eletromagnética.',
   'Condução por contato entre objetos separados.',
   'Nenhum mecanismo.'],
  'C',
  'Radiação pode atravessar o vácuo. Condução e convecção dependem de matéria.'),
 ('Uma parede tem k = 0,040 W/(m·K), área 2,0 m², espessura 0,080 m e diferença de temperatura de 20 K. Em '
  'regime estacionário, a taxa de condução é:',
  ['20 W', '2 W', '200 W', '0,20 W', '40 W'],
  'A',
  '$P=kA\\Delta T/L=0{,}040(2{,}0)(20)/0{,}080=20\\ \\text{W}$.'),
 ('Se apenas a espessura da parede do item anterior for duplicada, a taxa de transferência:',
  ['dobra.', 'quadruplica.', 'permanece constante.', 'cai à metade.', 'fica negativa.'],
  'D',
  'Para k, A e ΔT fixos, $P\\propto1/L$.'),
 ('Convecção se caracteriza por:',
  ['ausência de qualquer meio material.',
   'transporte de energia pelo movimento macroscópico de um fluido.',
   'transporte exclusivo por ondas eletromagnéticas.',
   'energia imóvel em um sólido.',
   'qualquer objeto emitindo luz visível.'],
  'B',
  'Correntes no fluido transportam energia. Isso se distingue das interações microscópicas sem transporte '
  'macroscópico de matéria na condução.'),
 ('Um corpo e um ambiente grande estão à mesma temperatura, com troca apenas radiativa. O corpo:',
  ['deixa de emitir definitivamente.',
   'só absorve energia.',
   'esfria sem limite.',
   'não contém energia interna.',
   'pode continuar emitindo e absorvendo com fluxo líquido nulo.'],
  'E',
  'Equilíbrio radiativo envolve balanço de emissão e absorção, sem exigir que cada processo cesse.'),
 ('Um cobertor reduz perdas de energia de uma pessoa principalmente porque:',
  ['dificulta a transferência de energia entre a pessoa e o ambiente.',
   'cria energia térmica continuamente sem fonte.',
   'faz a temperatura absoluta ficar negativa.',
   'elimina toda radiação.',
   'tem sempre temperatura maior que a da pessoa.'],
  'A',
  'O isolamento pode reduzir taxas de transferência. A pessoa produz energia internamente; o cobertor não é, '
  'por si só, uma fonte contínua de energia.'),
 ('Por que só o vácuo entre as paredes não basta para isolar uma garrafa térmica?',
  ['Porque intensifica a convecção no vácuo.',
   'Porque torna todo material supercondutor.',
   'Porque elimina a necessidade da tampa.',
   'Porque radiação e caminhos de condução pelos suportes/tampa ainda podem existir.',
   'Porque impede a emissão de qualquer corpo.'],
  'D',
  'É necessário considerar múltiplos caminhos: radiação, condução pelos apoios e tampa e trocas pela '
  'abertura, além da região evacuada.'),
 ('Uma placa plana tem k = 0,50 W/(m·K), A = 1,0 m², L = 0,10 m e ΔT = 20 K constantes.\n'
  '\n'
  'a) Calcule P.\n'
  '\n'
  'b) Calcule a energia transferida em 2,0 min.\n'
  '\n'
  'c) Recalcule P se L passar a 0,20 m, mantendo as demais grandezas.',
  None,
  None,
  'a) $P=0{,}50(1{,}0)(20)/0{,}10=100\\ \\text{W}$. b) $\\Delta t=120\\ \\text{s}$; $Q=100(120)=12000\\ '
  '\\text{J}$. c) P = 50 W, metade. **Critérios:** taxa inicial (30%); conversão de tempo (15%); energia '
  '(30%); nova taxa e comparação (25%).'),
 ('Um corpo cinzento com ε = 0,80 e A = 1,0 m² está a 400 K num ambiente grande uniforme a 300 K. Adote σ = '
  '5,67 × 10⁻⁸ W/(m²·K⁴).\n'
  '\n'
  'a) Calcule a potência emitida e a absorvida.\n'
  '\n'
  'b) Determine a potência líquida de perda.\n'
  '\n'
  'c) O que muda se corpo e ambiente estiverem ambos a 300 K?',
  None,
  None,
  'a) $P_e=0{,}8\\sigma(400)^4=1161{,}216\\ \\text{W}$; $P_a=0{,}8\\sigma(300)^4=367{,}416\\ \\text{W}$. b) '
  '$P_{liq}=793{,}8\\ \\text{W}$, saindo do corpo. c) Emite e absorve 367,416 W cada; o líquido é zero. '
  '**Critérios:** emissão (25%); absorção (25%); líquido e sentido (25%); equilíbrio sem cessar emissão '
  '(25%).'),
 ('Proponha três recursos de uma garrafa térmica e associe cada um ao mecanismo que pretende reduzir. '
  'Explique também por que a frase “calor sempre sobe” não descreve todos os mecanismos.',
  None,
  None,
  'Região evacuada reduz condução gasosa e convecção entre paredes; superfícies de baixa emissividade '
  'reduzem troca por radiação; tampa e apoios de baixa condutividade reduzem condução e trocas pela '
  'abertura. Em convecção natural, fluido aquecido pode subir por empuxo nas condições apropriadas; calor '
  'não é uma substância que sobe, e condução/radiação podem ocorrer em outras direções. **Critérios:** três '
  'relações recurso/mecanismo (20% + 20% + 20%); explicar convecção (20%); generalização indevida (20%).')]

QUADROS = [('Condução e convecção · bloco 1 de 2',
  '## Condução\n'
  'Transferência por interações microscópicas, sem transporte macroscópico de matéria.\n'
  'Parede plana em regime estacionário: $P=Q/\\Delta t=kA\\Delta T/L$.\n'
  'P em W; k em W/(m·K); A em m²; L em m; ΔT em K. Com outros fatores fixos: P cresce com k, A e ΔT e '
  'diminui com L.\n'
  'Exemplo: k = 0,04; A = 2 m²; ΔT = 20 K; L = 0,08 m: P = 20 W.\n'
  '## Convecção\n'
  'Movimento macroscópico do fluido transporta energia. Na convecção natural, diferenças de densidade e '
  'empuxo podem estabelecer correntes. “Calor sobe” não é uma regra geral.'),
 ('Radiação e isolamento · bloco 2 de 2',
  '## Radiação térmica\n'
  'Ondas eletromagnéticas; pode atravessar o vácuo. Emissão e absorção podem ocorrer simultaneamente.\n'
  'Corpo cinzento em ambiente grande uniforme:\n'
  '$P_{liq}=\\varepsilon\\sigma A(T^4-T_a^4)$; temperaturas em K.\n'
  'σ ≈ 5,67 × 10⁻⁸ W/(m²·K⁴); 0 < ε ≤ 1. Em T = Ta, fluxo líquido zero, com emissão e absorção.\n'
  '## Isolamento\n'
  'Garrafa térmica combina: região evacuada, baixa emissividade, tampa e apoios de baixa condutividade. '
  'Nenhum recurso elimina sozinho todos os caminhos.\n'
  'Cobertor dificulta perdas, não cria energia por si só. Resistências térmicas em série: some L/(kA) nas '
  'hipóteses de condução estacionária.')]

RODAPE = 'Sequência estimada: 100 min. Uma página por bloco; o professor decide onde interromper.'

