# Fontes de verificação: modelos planetários e acústica

As aulas e questões foram redigidas originalmente. Estas referências foram usadas para conferir fatos e conceitos, não para copiar textos, questões ou imagens. Os diagramas e simulações são próprios e todos os recursos carregados pelas aulas são locais.

## Modelos planetários ao longo da história

- [NASA: Planetary Motion — The History of an Idea](https://science.nasa.gov/earth/earth-observatory/planetary-motion/): publicação de Copérnico em 1543; observações de Galileu; modelo de Tycho; uso dos dados de Tycho por Kepler.
- [NASA/APOD: Mars in the Loop (30/05/2025)](https://science.nasa.gov/image-article/apod-2025-may-30-mars-in-the-loop/): avanço e recuo aparentes entre estrelas, ligados à ultrapassagem da Terra; a figura do site não foi copiada.
- [NASA: Orbits and Kepler’s Laws](https://science.nasa.gov/solar-system/orbits-and-keplers-laws/): sistema ptolomaico, sistema tychônico, círculos copernicanos e elipses de Kepler.
- [Max Planck Institute / ISMI: biografia de al-Tusi por F. Jamil Ragep](https://ismi.mpiwg-berlin.mpg.de/biography/Tusi_BEA.htm): crítica e reformulação da astronomia ptolomaica; atuação em Maragha e circulação dos conhecimentos.
- [University of Oklahoma Libraries: The Generous Muse of the Heavens](https://galileo.ou.edu/exhibits/generous-muse-heavens.html): Urania propitia, Maria Cunitz, 1650 e adoção da astronomia de Kepler.
- [University of St Andrews / MacTutor: Maria Cunitz](https://mathshistory.st-andrews.ac.uk/Biographies/Cunitz/): simplificação de cálculos baseados nas tabelas de Kepler.

- [University of Oxford: The phases of Venus, 1610–23](https://www.cabinet.ox.ac.uk/node/6093): limites das fases de Vênus como teste entre Ptolomeu, Copérnico e Tycho.
- [Stanford Encyclopedia of Philosophy: Nicolaus Copernicus](https://plato.stanford.edu/entries/copernicus/): complexidade das construções matemáticas, círculos e contexto da substituição dos modelos.

Cuidados didáticos: as fases de Vênus contradizem o arranjo ptolomaico clássico, mas são compatíveis com o sistema tychônico; não são prova isolada do movimento da Terra. A mudança de origem na simulação é uma transformação de coordenadas de um modelo circular didático, não uma reconstrução integral de Ptolomeu. Raios e períodos do modelo são parâmetros didáticos, não dados astronômicos. Em `retrogrado.js`, o modelo é plano: o gráfico mostra somente longitude aparente. Em `ceu-marte.js`, a direção Terra–Marte de um modelo circular com inclinação didática é projetada em longitude e latitude para mostrar o avanço, o recuo e a retomada do avanço diante de estrelas fixas no mapa. A inclinação (3°), o nodo (45°), os raios e os períodos são parâmetros escolares, não uma efeméride. Os registros comparam noites e retiram a rotação diária; não mostram Marte dando uma volta em poucos segundos de observação real. As estrelas A e B são referências ilustrativas, sem identificar constelações reais. Leste fica à esquerda por convenção cartográfica. A linha do tempo representa a ordem dos episódios e não seus intervalos em escala. Não foram usados retratos de pessoas.

## Ondas sonoras e qualidades do som

- [OpenStax: Sound Waves](https://openstax.org/books/university-physics-volume-1/pages/17-1-sound-waves): natureza mecânica, compressões/rarefações e propagação longitudinal no ar.
- [OpenStax: Speed of Sound, Frequency, and Wavelength](https://openstax.org/books/physics/pages/14-1-speed-of-sound-frequency-and-wavelength): relação v = λf e dependência da velocidade em relação ao meio.
- [OpenStax: Sound Intensity and Sound Level](https://openstax.org/books/physics/pages/14-2-sound-intensity-and-sound-level): altura, intensidade, timbre e faixa auditiva aproximada.

Cuidados didáticos: altura e intensidade não são sinônimos; percepção de som forte/fraco não se reduz a uma medida única. O gráfico é pressão relativa × tempo, e não uma trajetória de partículas. A amplitude do gerador não é calibrada em pascais ou decibéis. As formas pura e com harmônicos são normalizadas para a mesma energia média matemática; a resposta do dispositivo de áudio não é calibrada. O áudio só inicia após clique, tem duração limitada e para ao sair do slide.

## Fenômenos sonoros e efeito Doppler

- [OpenStax: Wave Interaction — Superposition and Interference](https://openstax.org/books/physics/pages/13-3-wave-interaction-superposition-and-interference): reflexão, refração, superposição e distinções entre fenômenos.
- [OpenStax: Sources of Musical Sound](https://openstax.org/books/university-physics-volume-1/pages/17-5-sources-of-musical-sound): ressonâncias em instrumentos.
- [OpenStax: Beats](https://openstax.org/books/university-physics-volume-1/pages/17-6-beats): frequência dos batimentos.
- [OpenStax: The Doppler Effect](https://openstax.org/books/university-physics-volume-1/pages/17-7-the-doppler-effect): distinção entre frequência emitida e recebida; frentes centradas no ponto de emissão; casos de fonte móvel e observador parado.

Cuidados didáticos: o modelo de Doppler aqui é colinear, subsônico, com observador e ar parados. A velocidade da fonte não é somada à velocidade de propagação no ar. As frentes são desenhadas com centros nas posições de emissão; a animação é dez vezes mais lenta que o tempo físico, indicado em ms. Antes da chegada da primeira frente não se apresenta frequência recebida. No instante da passagem ideal pela marca do observador, o painel convida a comparar antes/depois em vez de aplicar um dos casos nessa singularidade. O eco usa ida e volta quando emissor e receptor estão juntos; não se impõe um limiar universal de percepção de ecos.
