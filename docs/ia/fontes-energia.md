# Fontes e verificação: Energia (1ª série, 2º trimestre)

Decisões de duração (ver `01-didatica.md`, "Dimensionar"):

| Tópico | Formato | Por quê |
| --- | --- | --- |
| Trabalho de uma força | 1 período | Uma ideia central (W = F·d·cos θ) e um gráfico |
| Energia cinética e potencial | Sequência longa, 1 HTML, 2 períodos com pausa | A mesma ideia (energia associada ao estado do corpo) se aprofunda: cinética e teorema, depois potenciais; o bloco 2 usa o 1 |
| Conservação da energia mecânica | 1 período | Aplica o que já foi visto; uma simulação central |
| Impulso, quantidade de movimento e colisões | 2 partes, arquivos separados | Objetivos e representações diferentes (força × tempo; conservação e colisões); cada parte pode ser dada em semanas diferentes, com materiais próprios |
| Potência e rendimento | 1 período | Duas fórmulas curtas sobre a mesma ideia (rapidez e aproveitamento) |
| Matriz energética e usinas | Sequência longa, 1 HTML, 2 períodos com pausa | Mesma pergunta ("de onde vem a energia?"): usinas e transformações, depois matriz, impactos e debate em grupo |

## Trabalho de uma força

Sem fatos históricos. Valores escolares; cos 60° = 0,5. `trabalho.js`: força constante, ângulo de 0° a 180°.

## Energia cinética e energia potencial

Sem fatos históricos. Na simulação de frenagem, a desaceleração de 7 m/s² é um valor escolar para pista seca (atrito pneu-asfalto da ordem de 0,7), declarado no slide; o tempo de reação não entra. g = 10 m/s².

## Conservação da energia mecânica

Sem fatos históricos. `montanha.js`: massa 50 kg, g = 10 m/s², desaceleração de atrito constante de 0,8 m/s² (ilustrativa, não medida), câmera lenta 2×. Sem atrito, a velocidade é recalculada pela energia a cada passo para não acumular erro numérico.

## Impulso, quantidade de movimento e colisões (partes 1 e 2)

Sem fatos históricos. `impulso.js`: tempos de contato de 0,02 s (rígido) e 0,20 s (macio) são ilustrativos, declarados no slide; pulso de força modelado como meia senoide. `colisao.js`: colisão 1D com coeficiente de restituição e (0; 0,5; 1), trilho sem atrito. Airbag, capacete e zonas de deformação citados só qualitativamente.

## Potência e rendimento

Sem fatos históricos nem rendimentos de aparelhos reais (os exemplos usam valores hipotéticos declarados no enunciado). `potencia.js`: escada de 12 m, g = 10 m/s²; o fluxo usa larguras proporcionais às potências.
