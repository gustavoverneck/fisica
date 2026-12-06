"""Questões originais sobre fenômenos sonoros e Doppler."""
SLUG='fenomenos-sonoros-doppler'
SERIE='3-serie'
TEMA='Fenômenos sonoros e efeito Doppler'
CODIGOS='EM13CNT104FIS/ES (3ª série Integral, 1º trimestre; 2ª série Técnico, 3º trimestre)'
Q=[
('Uma pessoa emite um som diante de uma parede distante e ouve um retorno separado. O fenômeno principal é:', ['refração.','reflexão.','ressonância obrigatória.','efeito Doppler.','mudança da frequência da fonte.'],'B','O som refletido retorna ao ouvinte. A percepção de eco separado depende do atraso e das condições de escuta.'),
('Um emissor e um receptor estão juntos diante de uma superfície. Adote c = 340 m/s. Um pulso retorna 0,20 s após a emissão. Qual é a distância até a superfície?', ['17 m','68 m','170 m','34 m','340 m'],'D',r'O percurso é de ida e volta: $d=c\Delta t/2=(340\ \text{m/s})(0{,}20\ \text{s})/2=34\ \text{m}$.'),
('Uma conversa é percebida mesmo quando a fonte está atrás de uma abertura na parede. O espalhamento das ondas ao passar pela abertura é chamado de:', ['difração.','polarização obrigatória do som no ar.','efeito Doppler.','ressonância.','mudança de frequência na fonte.'],'A','Difração é o espalhamento de ondas por aberturas ou ao contornar obstáculos. A intensidade e a geometria do que se ouve dependem das condições do ambiente.'),
('Numa sala, muitas reflexões próximas no tempo prolongam os sons e prejudicam a clareza da fala. Qual descrição é adequada?', ['É Doppler causado pelas paredes paradas.','É sempre um único eco separado.','É reverberação; materiais absorventes podem reduzir as reflexões.','É aumento obrigatório da frequência emitida.','É propagação de som no vácuo.'],'C','A reverberação envolve a persistência de sons por múltiplas reflexões. Absorção reduz parte da energia refletida; isso não equivale automaticamente a isolar a sala de ambientes vizinhos.'),
('Duas fontes emitem 440 Hz e 444 Hz, produzindo batimentos. Qual é a frequência dos batimentos?', ['884 Hz','442 Hz','440 Hz','444 Hz','4 Hz'],'E',r'$f_b=|f_1-f_2|=|440-444|\ \text{Hz}=4\ \text{Hz}$. É a frequência da alternância de amplitude, não a substituição das duas frequências emitidas por uma única nota de 4 Hz.'),
('Uma fonte de frequência constante se aproxima, em linha reta, de um observador parado. O ar está parado e a fonte é subsônica. Qual descrição do Doppler é correta?', ['A fonte necessariamente aumenta a frequência emitida.','O observador recebe mais frentes por segundo; a frequência recebida é maior.','O som passa a se propagar no ar a c mais a velocidade da fonte.','O observador recebe frequência zero.','Toda mudança de intensidade comprova Doppler.'],'B','O movimento da fonte reduz a separação das frentes à frente dela. No ar parado, cada frente continua se propagando a c; muda a frequência recebida, mesmo com emissão constante.'),
('Uma fonte emite 450 Hz e se aproxima a 34 m/s de um observador parado. Adote c = 340 m/s e movimento colinear. A frequência recebida é:', ['409,1 Hz','450 Hz','484 Hz','500 Hz','306 Hz'],'D',r'$f_o=f\dfrac{c}{c-v_f}=450\ \text{Hz}\,\dfrac{340\ \text{m/s}}{306\ \text{m/s}}=500\ \text{Hz}$. Aproximação exige frequência recebida maior que a emitida.'),
('Em um ensaio de eco, emissor e receptor estão juntos. O retorno demora 0,50 s e c = 340 m/s.\n\na) Determine o percurso total do pulso e a distância até a superfície.\n\nb) Por que não se deve atribuir toda a distância percorrida à separação entre o receptor e a superfície?\n\nc) Diferencie eco e reverberação.',None,None,r'a) Percurso total: $c\Delta t=(340\ \text{m/s})(0{,}50\ \text{s})=170\ \text{m}$; distância até a superfície: $170/2\ \text{m}=85\ \text{m}$. b) O tempo inclui ida e volta. c) Eco é um retorno percebido separadamente; reverberação é a persistência por reflexões próximas no tempo, sem separação nítida. **Critérios:** percurso (20%); distância (25%); ida e volta (20%); distinção dos fenômenos (35%).'),
('Uma onda de 500 Hz atravessa uma interface parada entre regiões onde sua velocidade vale 340 m/s e 300 m/s.\n\na) A frequência muda nessa interface? Explique.\n\nb) Calcule o comprimento de onda em cada região.\n\nc) Diferencie refração e difração.',None,None,r'a) A frequência se mantém em 500 Hz: a interface é parada e as oscilações são transmitidas com a frequência da fonte. b) $\lambda_1=340/500\ \text{m}=0{,}68\ \text{m}$; $\lambda_2=300/500\ \text{m}=0{,}60\ \text{m}$. c) Refração envolve mudança da propagação em regiões com velocidades distintas e pode mudar a direção; difração é o espalhamento em aberturas ou obstáculos. **Critérios:** frequência e justificativa (30%); cada comprimento (20% cada); distinção (30%).'),
('Um observador parado recebe 500 Hz de uma fonte que emite 450 Hz. O ar está parado, c = 340 m/s, e o movimento é colinear e subsônico.\n\na) A fonte se aproxima ou se afasta? Justifique.\n\nb) Usando a relação de Doppler, determine o módulo da velocidade da fonte.\n\nc) Na mesma velocidade, qual frequência seria recebida no afastamento?',None,None,r'a) Aproxima-se: $f_o>f$. b) $500=450\cdot340/(340-v_f)$, usando frequências em Hz e velocidades em m/s. Portanto, $340\ \text{m/s}-v_f=306\ \text{m/s}$ e $v_f=34\ \text{m/s}$. c) $f_o=450\ \text{Hz}\cdot340/(340+34)\approx409{,}1\ \text{Hz}$. A fonte mantém 450 Hz. **Critérios:** aproximação e justificativa (20%); equação (25%); velocidade com unidade (25%); afastamento com sinal correto e resultado (30%).')]
QUADRO=r'''
## 1. Fenômenos
- Reflexão: retorno; eco separado ou reverberação por muitas reflexões.
- Absorção: parte da energia passa ao material.
- Difração: espalhamento em aberturas e obstáculos.
- Refração: propagação em regiões com velocidades diferentes; f se mantém em interface parada.
- Interferência: superposição. Batimentos: $f_b=|f_1-f_2|$ (Hz).
- Ressonância: resposta favorecida perto de uma frequência natural.

## 2. Eco
Emissor e receptor juntos: $d=c\Delta t/2$. d em m; c em m/s; Δt em s (ida e volta).

## 3. Doppler (caso desta aula)
Fonte móvel subsônica, observador parado, ar parado e movimento colinear:

Aproximação: $f_o=f\dfrac{c}{c-v_f}$. Afastamento: $f_o=f\dfrac{c}{c+v_f}$.

$f_o,f$: frequências recebida e emitida (Hz). c: velocidade do som no ar (m/s); $v_f$: módulo da velocidade da fonte (m/s).

## 4. Exemplo e checagem
$f=450\ \text{Hz}$, $v_f=34\ \text{m/s}$, $c=340\ \text{m/s}$.

Aproximação: $f_o=450\cdot340/306\ \text{Hz}=500\ \text{Hz}$, maior que 450 Hz.

A fonte não precisa trocar de nota; o movimento altera os intervalos de chegada das frentes.
'''
RODAPE='Copie: fenômenos, eco, condições do Doppler e exemplo. Não aplique estas fórmulas a observador móvel sem adaptar o modelo.'
