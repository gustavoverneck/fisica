# Planejamento por tópico

Como ensinar cada conteúdo: abordagem, erros comuns que a aula deve enfrentar e a visualização ou interação principal. Use esta página na etapa de planejamento de cada aula (`04-pipeline-aula.md`). A ordem dos tópicos é a de `assets/data/conteudos.js`.

A unidade de Termologia e Termodinâmica está implementada em sete sequências. Veja o [planejamento com duração, partes e limites](plano-termologia.md) e as [fontes de conferência](fontes-termologia.md).

## Motores de simulação reutilizáveis

Construídos uma vez, cada um atende a várias aulas.

| Motor | O que mostra | Aulas que atende | Estado |
| --- | --- | --- | --- |
| Pista 1D | Móveis numa reta, marcas a cada segundo, vetores de velocidade e aceleração | Referencial, velocidade média, MU, MUV, encontro de móveis, queda livre | MU (`mu-pista.js`) e aceleração constante (`movimento-1d.js`) |
| Gráficos ligados | s × t, v × t e a × t sincronizados com o movimento, com área e inclinação | Gráficos do MU e MUV, trabalho, energia | Feito: `graficos.js` (três gráficos ligados, área sob v × t); também `mu-pista.js` e `movimento-1d.js` |
| Trajetória 2D | Lançamentos e MCU com rastro e decomposição de vetores | Vetores, lançamentos, movimento circular, órbitas | Feito: `vetores.js`, `lancamento.js`, `curva.js` |
| Corpo livre | Bloco, rampa, polia e mola com as forças e a resultante | Leis de Newton, atrito, Atwood, plano inclinado | Feito: `forcas.js`, `acao-reacao.js`, `mola.js`, `atwood.js`; plano inclinado a fazer |
| Barras de energia | Cinética, potencial e térmica em barras que mudam com o movimento | Energia, conservação, colisões, rendimento | A fazer |
| Órbitas | Corpos sob gravidade, áreas varridas, velocidade orbital | Kepler, gravitação, satélites, marés | Modelo circular cinemático para movimento relativo em `retrogrado.js`; dinâmica gravitacional a fazer |
| Partículas e laboratórios térmicos | Cenas, valores, gráficos e equações ligados; partículas esquemáticas | Todos os sete tópicos de Termologia e Termodinâmica | `termica-modelos.js` e `termica.js`: 20 modelos |
| Ondas | Corda e superfície com frequência, amplitude e superposição | Ondas, fenômenos ondulatórios, acústica | Pressão × tempo e áudio em `som-gerador.js`; frentes móveis em `doppler.js`; corda/superfície a fazer |
| Raios de luz | Espelhos e lentes com raios notáveis e imagem formada | Reflexão, espelhos, refração, lentes, visão | A fazer |
| Campos e circuitos | Cargas com linhas de campo; circuitos com corrente animada | Eletrostática, eletrodinâmica, magnetismo, indução | A fazer |
| Régua de potências de 10 | Objetos reais do próton ao universo | Notação científica, escalas da astronomia | Pronto (`potencias-de-10.js`) |
| Viagem em trechos | Carro em dois trechos com parada, painel e gráfico s × t com a reta da média | Velocidade média, gráficos do MU | Pronto (`viagem.js`) |
| Dois referenciais | Bola solta num ônibus vista da calçada e de dentro do ônibus | Referencial, trajetória, lançamento horizontal (introdução) | Pronto (`referencial.js`) |
| Linha do tempo | Eventos clicáveis com ilustração | História da ciência, modelos planetários, cosmologia | Pronto (`linha-do-tempo.js`) |
| Jogo verdadeiro ou falso | Rodadas de afirmações com explicação e critério de checagem | Fake news, concepções alternativas de qualquer tema (revisão) | Pronto (`jogo-vf.js`) |
| Calendário cósmico | A história do Universo comprimida em um ano, com zoom no último dia | Origem do Universo, evolução estelar, escalas de tempo geológico | Pronto (`calendario-cosmico.js`) |

## 1ª série · História e Filosofia da Ciência

| Tópico | Abordagem | Erros comuns | Visual e interação |
| --- | --- | --- | --- |
| A ciência como construção humana (**pronta**) | Desenhar um cientista; linha do tempo com vários povos; o caso de Plutão | Ciência como lista de verdades prontas; cientista como gênio isolado | Linha do tempo ilustrada; ciclo da ciência; Plutão em escala |
| Origem da Vida, da Terra e do Universo (**pronta**) | Narrativas iorubá e Guarani Mbyá com respeito; comparação com modelos; Big Bang, formação da Terra, Redi e Pasteur; calendário cósmico | Confundir narrativa com hipótese; achar que a ciência já sabe tudo sobre a origem da vida; Big Bang como explosão num ponto | Tabela comparativa; balão em expansão; linha do tempo do Big Bang; disco de poeira; frasco de Pasteur; calendário cósmico |
| Fake news na ciência (**pronta**) | Jogo de verdadeiro ou falso; a Física checa (Muralha da China); caso real de estudo retirado; 5 perguntas de checagem; agência de checagem em grupos | Acreditar no que tem aparência científica; achar que o que é muito compartilhado é verdade | Jogo verdadeiro ou falso com critérios; lista de checagem |

## 1ª série · Cinemática

O foco é descrever o movimento em quatro linguagens (cena, tabela, gráfico e equação) e passar de uma para outra. Vale uma aula inteira só lendo e desenhando gráficos, sem fórmulas.

| Tópico | Abordagem | Erros comuns | Visual e interação |
| --- | --- | --- | --- |
| Notação científica e ordem de grandeza (**pronta**) | Estimar antes de calcular: batimentos do coração numa vida, luz do Sol | Errar o sinal do expoente; coeficiente fora de 1 a 10 | Régua de potências de 10 |
| Referencial, repouso e movimento (**pronta**) | Aposta do passageiro; bola solta no ônibus vista de dois referenciais; ponto material; posição; deslocamento × distância | Movimento como propriedade do corpo; "parado de verdade"; confundir deslocamento com distância | Simulação de dois referenciais; rodovia com marcos; viagem de ida e volta |
| Velocidade média (**pronta**) | Aposta "metade a 60, metade a 30"; regra do 3,6; viagem com parada; Usain Bolt × ônibus | Fazer a média das velocidades; ignorar o tempo parado; confundir velocímetro com média | Simulação da viagem com relógio, odômetro e gráfico s × t |
| Movimento Uniforme (**pronta**) | Marcas a cada segundo mostram distâncias iguais em tempos iguais | Achar que velocidade constante precisa ser positiva; ler s = s0 + vt sem significado | Pista 1D com gráfico s × t sincronizado |
| Encontro de móveis (sugerido) | Dois ônibus em sentidos opostos: onde e quando se cruzam | Igualar velocidades em vez de posições | Dois móveis na pista e duas retas no gráfico |
| Aceleração e MUV (**pronta**) | Carro saindo do sinal: marcas cada vez mais afastadas | Velocidade alta = aceleração alta; aceleração negativa sempre freia | Pista 1D com vetores de velocidade e aceleração |
| Queda livre e lançamento vertical | Bola pesada e leve caem juntas? No vácuo, sim | Corpo mais pesado cai mais rápido; velocidade zero no topo = aceleração zero | Queda com e sem ar lado a lado; foto estroboscópica simulada |
| Gráficos do MU e do MUV | Ler histórias em gráficos e desenhar o gráfico de uma história | Ver o gráfico como a trajetória; confundir inclinação com altura | Gráficos ligados; área = deslocamento |
| Vetores | Barco atravessando um rio com correnteza | Somar módulos como números | Setas arrastáveis, paralelogramo e decomposição |
| Velocidade e aceleração vetoriais | Curva com velocidade de módulo constante também tem aceleração | Só existe aceleração se o velocímetro muda | Trajetória 2D com velocidade tangente e aceleração para dentro |
| Lançamento horizontal e oblíquo | Dois movimentos independentes | Bola lançada para frente cai depois da que é solta | Trajetória 2D com sombras nos eixos; ângulo de alcance máximo |

## 1ª série · Dinâmica

O obstáculo é a ideia intuitiva de que todo movimento precisa de uma força que o sustente. Cada aula desmonta essa ideia com uma previsão que dá errado.

| Tópico | Abordagem | Erros comuns | Visual e interação |
| --- | --- | --- | --- |
| Força e as Leis de Newton | Disco no gelo, passageiro na freada, foguete empurrando gás | Movimento exige força constante; ação e reação se anulam | Corpo livre: bloco sem atrito que segue andando |
| Peso, normal e força elástica | Balança no elevador; mola com pesos | Normal é sempre igual ao peso; peso e massa são a mesma coisa | Setas proporcionais; elevador que acelera e a balança muda |
| Força de atrito | Empurrar um armário: parado, começando, andando | Atrito sempre contra o movimento e constante; depende da área | Rampa com ângulo ajustável, estático até escorregar |
| Aplicações: blocos, polias e Atwood | Montar o diagrama antes da conta | Esquecer forças ou incluir forças que não atuam no corpo | Blocos ligados; aceleração só depois do diagrama certo |

## 1ª série · Energia

O fio condutor é a contabilidade: a energia muda de forma, mas o total fecha.

| Tópico | Abordagem | Erros comuns | Visual e interação |
| --- | --- | --- | --- |
| Trabalho de uma força | Carregar caixa andando no plano: cansa, mas o trabalho do peso é zero | Trabalho = esforço; toda força realiza trabalho | Gráfico força × deslocamento com área; ângulo ajustável |
| Energia cinética e potencial | Dobrar a velocidade quadruplica a energia | Cinética proporcional à velocidade | Barras de energia; batida a 40 e 80 km/h |
| Conservação da energia mecânica | Montanha-russa: prever a velocidade lá embaixo | Energia "some" com o atrito; massa muda a velocidade final na queda | Pista desenhada pelo aluno com barras de energia |
| Impulso, quantidade de movimento e colisões | Airbag e capacete: mais tempo, menos força | Confundir quantidade de movimento com energia | Dois carrinhos colidindo, elástico ou grudando |
| Potência e rendimento | Elevador e escada: mesmo trabalho, tempos diferentes | Potência = força; rendimento acima de 100% | Fluxo de energia com larguras proporcionais |
| Matriz energética e usinas | Fechamento: de onde vem a energia do estado e do país | Renovável sem impacto; energia = eletricidade | Cadeia sol → água → turbina → gerador; dados oficiais |

## 2ª série · Gravitação

A mesma lei explica a maçã caindo, a Lua em órbita e as marés.

| Tópico | Abordagem | Erros comuns | Visual e interação |
| --- | --- | --- | --- |
| Modelos planetários na história (**pronta**) | Movimento retrógrado de Marte desafia o geocentrismo | Antigos ingênuos; Copérnico já previa melhor desde o início | Céu visto da Terra com avanço/recuo entre estrelas (`ceu-marte.js`); comparação de origens e longitude (`retrogrado.js`) |
| Movimento circular e força centrípeta | Carro na curva, roda-gigante, balde girando | Força centrífuga "empurra para fora" | Cortar o fio e ver o objeto sair pela tangente |
| Leis de Kepler | Elipses, áreas iguais, período × raio | Órbitas muito achatadas; velocidade constante na órbita | Áreas varridas pintadas; T² × R³ com planetas reais |
| Lei da Gravitação Universal | "A Lua está caindo o tempo todo" | No espaço não há gravidade | Canhão de Newton até entrar em órbita |
| Satélites, órbitas e velocidade de escape | GPS e geoestacionários | Astronautas flutuam porque não há gravidade | Altitude ajustável e período calculado |
| Sistema Solar, eclipses e marés | Maré no porto de Vitória; por que não há eclipse todo mês | Fases da Lua pela sombra da Terra; maré alta só do lado da Lua | Sol–Terra–Lua de cima e da Terra; órbita lunar inclinada |

## 2ª série · Astronomia e Cosmologia

O desafio visual é a escala: tamanhos e distâncias que não cabem na intuição.

| Tópico | Abordagem | Erros comuns | Visual e interação |
| --- | --- | --- | --- |
| Evolução estelar | A massa decide o destino da estrela | Estrelas eternas e iguais; o Sol vai virar buraco negro | Diagrama H-R: escolher a massa e ver o caminho |
| Fusão e fissão nuclear | Fusão no Sol; fissão em Angra | Fusão e fissão são a mesma coisa | Núcleos se juntando e se partindo |
| Matéria e energia escura | Galáxias giram rápido demais | "Escura" = preta; especulação sem evidência | Curva de rotação prevista × observada |
| Modelos cosmológicos | O espaço se expande; não há centro | Big Bang como explosão num ponto | Balão com pontos se afastando; linha do tempo do universo |

Uma aula especial sobre pesquisa atual (por exemplo, estrelas de nêutrons) mostra como se faz ciência hoje.

## 2ª série · Termologia e Termodinâmica

O eixo é o modelo de partículas: temperatura é agitação, calor é energia em trânsito. A mesma animação de partículas aparece em todas as aulas.

| Tópico | Abordagem | Erros comuns | Visual e interação |
| --- | --- | --- | --- |
| Temperatura e escalas | Por que o metal parece mais frio que a madeira? | Calor e temperatura como sinônimos; "frio" que entra | Partículas mais agitadas; escalas lado a lado |
| Dilatação térmica | Juntas de dilatação na Terceira Ponte | Átomos crescem; furo na chapa diminui | Partículas que se afastam; furo que aumenta |
| Calor sensível | Areia esquenta mais rápido que a água | Corpo "tem" calor | Mesma energia, curvas de aquecimento diferentes |
| Calor latente e mudanças de fase | Panela fervendo: a temperatura para | Na fervura a temperatura sobe | Curva com patamares ligada às partículas |
| Propagação do calor | Garrafa térmica | Cobertor "esquenta"; vácuo conduz calor | Condução, convecção e radiação; brisa marítima |
| Estudo dos gases | Pneu calibrado de manhã e depois de rodar | Pressão como "força do ar" | Pistão com partículas; volume e temperatura ajustáveis |
| Leis da Termodinâmica, máquinas e entropia | Motor e geladeira: a mesma máquina ao contrário | Máquina com 100% de rendimento; geladeira produz frio | Ciclo p × V com área; fluxo de energia |

## 2ª série · Ondas e Óptica

Ondas transportam energia sem transportar matéria. Na óptica, tudo sai de duas regras: luz em linha reta e mudança de direção ao mudar de meio. Combine cada simulação com demonstração barata (laser, copo d'água, lupa, colher).

| Tópico | Abordagem | Erros comuns | Visual e interação |
| --- | --- | --- | --- |
| Elementos e classificação das ondas | A onda passa, a bola fica | A onda carrega a água; frequência maior = mais rápida | Corda com partícula pintada; frequência e amplitude |
| Fenômenos ondulatórios | Ondas contornando o píer; alto-falantes que se anulam | Ondas que se encontram se destroem | Cuba de ondas com fenda e duas fontes |
| Espectro eletromagnético | Rádio, micro-ondas, luz, raio X | Radiação sempre perigosa; rádio é som | Faixa do espectro com zoom |
| Luz, sombra e cor | Por que a camisa vermelha é vermelha | O olho emite algo; cor está só no objeto | Luz colorida sobre objetos; sombra e penumbra |
| Reflexão e espelhos planos | Espelho para se ver de corpo inteiro | Imagem na superfície do espelho | Raios até o olho; imagem atrás do espelho |
| Espelhos esféricos | Espelho de garagem e de maquiagem | Toda imagem de espelho é virtual | Objeto arrastável, imagem real ou virtual |
| Refração e Lei de Snell | Lápis "quebrado"; piscina mais rasa | Luz sempre se aproxima da normal | Ângulo ajustável até a reflexão total |
| Lentes esféricas | Lupa; câmera do celular | Cobrir metade da lente corta a imagem | Lentes convergente e divergente |
| O olho e os defeitos da visão | Por que o míope vê bem de perto | Óculos "fortalecem" o olho | Cristalino ajustável e lente que corrige |

## 3ª série · Acústica, Eletricidade e Magnetismo

Eletricidade é invisível: a visualização é a própria aula. Analogia que atravessa tudo: diferença de potencial como desnível, corrente como vazão, resistência como estreitamento do cano. Na 3EFF, cada tópico pode virar roteiro de bancada.

| Tópico | Abordagem | Erros comuns | Visual e interação |
| --- | --- | --- | --- |
| Ondas sonoras e qualidades do som (**pronta**) | Mesma nota no violão e no piano | Alto = agudo; som no vácuo | Gerador de som com forma de onda |
| Fenômenos sonoros e Doppler (**pronta**) | Sirene que muda ao passar | A fonte muda a frequência emitida | Frentes de onda de fonte em movimento |
| Carga, condutores e isolantes | Choque na maçaneta | Cargas positivas se movem; eletrizar cria carga | Elétrons livres no metal, presos no plástico |
| Processos de eletrização | Pente atraindo papel | Corpo neutro sem carga; só o atrito eletriza | Atrito, contato e indução contando elétrons |
| Lei de Coulomb | Comparar com a gravitação | A carga maior faz mais força | Duas cargas com forças iguais e opostas |
| Campo elétrico | Mapa do que uma carga sentiria | Linhas de campo são trajetórias | Linhas redesenhadas ao vivo |
| Potencial e descargas atmosféricas | Raios e para-raios | Potencial = carga | Relevo de potencial |
| Corrente elétrica | Lâmpada acende na hora, elétrons andam devagar | Corrente "gasta" na lâmpada | Deriva lenta e efeito rápido |
| Resistores e Lei de Ohm | Chuveiro verão e inverno | Mais resistência sempre esquenta mais | Resistor ajustável e gráfico U × i |
| Potência e energia elétrica | Conta de luz e selo Procel | kWh é unidade de potência | Calculadora de consumo da casa |
| Circuitos série, paralelo e misto | Por que as lâmpadas de casa não apagam juntas | Em série, a primeira brilha mais | Montar circuitos; brilho proporcional |
| Pilhas, baterias e geradores | Bateria do celular | A pilha guarda elétrons | Tensão caindo com a corrente |
| Matriz energética do ES e do Brasil | Geração, transmissão e consumo | Toda energia do estado é gerada nele | Mapa da geração com dados oficiais |
| Ímãs, bússola e campo da Terra | Partir um ímã ao meio | Polos são cargas | Limalha virtual; bússolas que giram |
| Campo magnético de correntes | Oersted; eletroímã | Só ímãs criam campo | Fio, espira e solenoide com bússolas |
| Força magnética | Motor e alto-falante | Força na direção do campo | Carga fazendo curva no campo |
| Indução e Lei de Lenz | Ímã caindo devagar no cano de alumínio | Ímã parado gera corrente | Ímã arrastável numa bobina |
| Geradores, transformadores e corrente alternada | Da usina à tomada | Transformador funciona com pilha | Gerador com senoide; espiras ajustáveis |
