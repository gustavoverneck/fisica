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

## Matriz energética e usinas

- Matriz elétrica brasileira 2025: 86,8% renovável; eólica + solar 26,4% da geração (EPE, notícia "EPE publica o Relatório Síntese do Balanço Energético Nacional 2026", epe.gov.br). Fatias por fonte (hidráulica 51,2% + importação 0,9%; eólica 14,9%; solar 11,4%; biomassa 8,4%; gás natural 7,5%; carvão 2,2%; nuclear 2,0%; derivados de petróleo 1,5%): EPE, BEN 2026 Relatório Síntese, p. 36. O livro do BEN (dashboard.epe.gov.br) dá hidráulica 52,2% e renováveis 86,6% no relatório final: a aula usa os números da Síntese e arredonda no texto.
- Matriz energética brasileira 2025 (Síntese, p. 17): petróleo e derivados 33,7%; biomassa da cana 15,8%; hidráulica 10,7%; gás natural 10,3%; outras renováveis 8,9%; lenha e carvão vegetal 8,3%; eólica e solar 5,7%; carvão mineral 4,5%; urânio e outras 2,1%. Renováveis: 49,4% na Síntese e 49,5% na página "Matriz Energética e Elétrica" da EPE; a aula diz "cerca de 49%".
- Mundo 2023: 14,5% de renováveis na matriz energética (IEA, citado pela EPE na página "Matriz Energética e Elétrica").
- Ano anterior, para conferência: BEN 2025 (ano-base 2024) dava 88,2% (elétrica) e 50% (energética) (Agência Gov/MME, 29/05/2025).
- Impactos de cada usina: descrição qualitativa geral, sem números. Rendimento de 90% da hidrelétrica no exemplo é hipótese declarada no enunciado.
- Atualizar os gráficos quando sair o BEN seguinte (publicado anualmente no fim do 1º semestre).
