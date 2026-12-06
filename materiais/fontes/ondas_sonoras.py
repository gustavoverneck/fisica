"""Questões originais sobre ondas sonoras e qualidades do som."""
SLUG='ondas-sonoras'
SERIE='3-serie'
TEMA='Ondas sonoras e qualidades do som'
CODIGOS='EM13CNT104FIS/ES (3ª série Integral, 1º trimestre; 2ª série Técnico, 3º trimestre)'
Q=[
('Uma caixa de som faz o ar vibrar numa sala. No modelo de propagação sonora no ar:', ['o som é uma onda eletromagnética.','cada partícula de ar viaja da caixa ao ouvido.','a vibração dispensa meio material.','as partículas oscilam localmente e a perturbação se propaga longitudinalmente.','o som só existe em sólidos.'],'D','O som no ar é uma onda mecânica longitudinal. A perturbação e a energia se propagam, enquanto as partículas oscilam em torno de suas posições locais.'),
('Um gerador passa de 200 Hz para 400 Hz, mantendo a amplitude relativa e as condições do meio. Qual mudança está diretamente ligada à frequência?', ['O som fica mais agudo.','O som passa a atravessar o vácuo.','O ar necessariamente dobra sua velocidade de propagação.','A duração necessariamente dobra.','A frequência fundamental não muda.'],'A','Maior frequência está ligada a maior altura percebida, isto é, som mais agudo. Isso não significa necessariamente maior intensidade nem maior velocidade no mesmo meio.'),
('Um gerador mantém a frequência de um tom puro e aumenta apenas sua amplitude. Qual afirmação é adequada?', ['A nota fica necessariamente mais grave.','A nota fica necessariamente mais aguda.','A frequência é a mesma e a intensidade aumenta, nas mesmas condições.','A velocidade dobra obrigatoriamente.','A onda deixa de ser longitudinal.'],'C','Amplitude e frequência são propriedades diferentes. No mesmo meio e na mesma frequência, maior amplitude corresponde a maior intensidade, sem alterar a altura do tom puro.'),
('Dois instrumentos tocam a mesma nota, com a mesma frequência fundamental. Uma propriedade que ajuda a distingui-los é:', ['somente a velocidade do som no ar.','o timbre, relacionado à composição e à evolução do sinal.','a existência de meio material em apenas um deles.','o fato de uma frequência fundamental poder ser negativa.','a obrigação de terem durações iguais.'],'B','Timbre envolve a composição de frequências e a evolução temporal do som. A mesma fundamental não torna iguais os sons de instrumentos diferentes.'),
('No mesmo meio e para a mesma frequência, a amplitude de uma onda sonora é duplicada. A intensidade passa a ser:', ['metade da anterior.','igual à anterior.','duas vezes a anterior.','oito vezes a anterior.','quatro vezes a anterior.'],'E',r'Como $I\propto A^2$, a razão é $(2A)^2/A^2=4$. Não significa que a sensação auditiva seja exatamente quatro vezes maior.'),
('Adote velocidade do som de 340 m/s. Um tom de 400 Hz tem comprimento de onda:', ['0,85 m','1,18 m','136 000 m','740 m','0,0012 m'],'A',r'$\lambda=v/f=\dfrac{340\ \text{m/s}}{400\ \text{s}^{-1}}=0{,}85\ \text{m}$.'),
('Um gerador mantém um tom de 200 Hz por 0,50 s. Quantos ciclos são emitidos nesse intervalo?', ['400','200','100','0,0025','0,50'],'C',r'$N=f\Delta t=(200\ \text{s}^{-1})(0{,}50\ \text{s})=100$ ciclos. Frequência conta ciclos por segundo; duração é o tempo total da emissão.'),
('Um tom de 250 Hz se propaga no ar a 340 m/s.\n\na) Calcule seu período em segundos e em milissegundos.\n\nb) Calcule o comprimento de onda.\n\nc) Se a frequência passar a 500 Hz nas mesmas condições, o que acontece com o comprimento de onda?',None,None,r'a) $T=1/f=1/(250\ \text{s}^{-1})=0{,}004\ \text{s}=4\ \text{ms}$. b) $\lambda=340/250\ \text{m}=1{,}36\ \text{m}$. c) A velocidade permanece 340 m/s; $\lambda=340/500\ \text{m}=0{,}68\ \text{m}$, metade do valor inicial. **Critérios:** período em s (20%); conversão para ms (15%); comprimento inicial (25%); velocidade constante (15%); novo comprimento e comparação (25%).'),
('Dois sinais sintéticos têm fundamental de 200 Hz, mesma duração e mesma intensidade no modelo. Um é puro; o outro inclui componentes de 400 Hz e 600 Hz.\n\na) Identifique a propriedade perceptiva que pode diferenciá-los.\n\nb) A presença de 400 Hz e 600 Hz obriga o segundo sinal a ter fundamental de 600 Hz? Explique.\n\nc) Proponha uma comparação controlada no gerador da aula.',None,None,'a) O timbre. b) Não: 400 Hz e 600 Hz são o segundo e o terceiro harmônicos de 200 Hz; a fundamental permanece 200 Hz. c) Manter frequência fundamental, amplitude relativa e duração e alternar Puro/Harmônicos. O modelo normaliza a energia média das formas; o alto-falante não é uma fonte acústica calibrada. **Critérios:** timbre (30%); fundamental e harmônicos (40%); controle das variáveis (30%).'),
('Um colega diz: “Para fazer um som ficar mais alto, aumente os hertz. E se a caixa estiver no vácuo, basta aumentar o volume”.\n\na) Explique a ambiguidade da palavra “alto” e corrija a primeira frase.\n\nb) Corrija a segunda frase usando a natureza do som.\n\nc) Explique por que o gráfico pressão × tempo não é o desenho do caminho das partículas de ar.',None,None,'a) “Alto” pode significar forte ou agudo no cotidiano. Frequência maior está ligada a som mais agudo; som mais forte envolve intensidade e percepção. b) Som precisa de meio material; aumentar a amplitude não permite propagação no vácuo. c) O gráfico representa a variação da pressão medida ao longo do tempo, não uma trajetória. As partículas do ar oscilam longitudinalmente. **Critérios:** distinguir altura/intensidade (40%); necessidade de meio (30%); interpretação do gráfico (30%).')]
QUADRO=r'''
## 1. Natureza do som
Onda mecânica: precisa de meio material. No ar é longitudinal: partículas oscilam localmente na direção da propagação. Não se propaga no vácuo.

## 2. Qualidades
- Altura: grave/agudo, ligada principalmente à frequência (Hz).
- Forte/fraco: sensação ligada à intensidade e à audição. No mesmo meio e frequência, $I\propto A^2$.
- Timbre: composição e evolução do sinal; ajuda a distinguir instrumentos.
- Duração: tempo durante o qual o sinal é emitido (s).

## 3. Relações
$v=\lambda f$; $T=1/f$. v em m/s; comprimento de onda λ em m; frequência f em Hz; período T em s.

No mesmo meio e nas mesmas condições, maior f implica menor λ, sem mudar v.

## 4. Exemplo
$v=340\ \text{m/s}$ e $f=425\ \text{Hz}$: $\lambda=340/425\ \text{m}=0{,}80\ \text{m}$.

Pressão × tempo é um gráfico do sinal, não o caminho das partículas. Aumentar apenas a amplitude não muda a frequência fundamental.
'''
RODAPE='Copie: natureza, qualidades, relações e exemplo. Esboce dois sinais com a mesma frequência e amplitudes diferentes.'
