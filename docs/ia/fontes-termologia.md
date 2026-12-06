# Conferência da unidade de Termologia e Termodinâmica

Conteúdo, questões, esquemas SVG e motores Canvas originais. Referências usadas para conferir conceitos, relações e hipóteses; nenhuma figura ou questão foi reproduzida. Fontes consultadas em 6 de dezembro de 2026.

## Referência aberta

OpenStax, *University Physics, Volume 2*:

- [Temperatura e equilíbrio térmico](https://openstax.org/books/university-physics-volume-2/pages/1-1-temperature-and-thermal-equilibrium): temperatura e lei zero.
- [Termômetros e escalas](https://openstax.org/books/university-physics-volume-2/pages/1-2-thermometers-and-temperature-scales): conversões Celsius, Fahrenheit e kelvin.
- [Dilatação térmica](https://openstax.org/books/university-physics-volume-2/pages/1-3-thermal-expansion): coeficientes, expansão de cavidades e água.
- [Calor específico e calorimetria](https://openstax.org/books/university-physics-volume-2/pages/1-4-heat-transfer-specific-heat-and-calorimetry): balanços de energia.
- [Mudanças de fase](https://openstax.org/books/university-physics-volume-2/pages/1-5-phase-changes): calor latente e curvas de aquecimento.
- [Mecanismos de transferência](https://openstax.org/books/university-physics-volume-2/pages/1-6-mechanisms-of-heat-transfer): condução, convecção e radiação.
- [Modelo molecular de gás ideal](https://openstax.org/books/university-physics-volume-2/pages/2-1-molecular-model-of-an-ideal-gas): equação de estado e limites do modelo.
- [Primeira lei](https://openstax.org/books/university-physics-volume-2/pages/3-3-first-law-of-thermodynamics): convenção de trabalho e energia interna.
- [Processos reversíveis e irreversíveis](https://openstax.org/books/university-physics-volume-2/pages/4-1-reversible-and-irreversible-processes): expansão livre.
- [Máquinas térmicas](https://openstax.org/books/university-physics-volume-2/pages/4-2-heat-engines), [refrigeradores](https://openstax.org/books/university-physics-volume-2/pages/4-3-refrigerators-and-heat-pumps), [Carnot](https://openstax.org/books/university-physics-volume-2/pages/4-5-the-carnot-cycle) e [entropia](https://openstax.org/books/university-physics-volume-2/pages/4-6-entropy): balanços, limites e direção dos processos.

## Valores e escolhas didáticas

- R = 8,314 J/(mol·K); σ = 5,67 × 10⁻⁸ W/(m²·K⁴); 1 cal = 4,184 J. Arredondamentos explicitados.
- Água pura a aproximadamente 1 atm: fusão 0 °C, ebulição 100 °C; c gelo = 2100, água = 4200 e vapor = 2000 J/(kg·K); Lf = 334 e Lv = 2260 kJ/kg. Constantes aproximadas para o exercício, não tabelas universais.
- Curva de aquecimento inicia em gelo a −20 °C. Trechos de aquecimento com c constante; patamares de equilíbrio a pressão fixa. No gráfico T × Q, variar a massa muda a energia necessária.
- Dilatação livre isotrópica e pequena, coeficientes constantes. Ampliação gráfica da variação linear de 200 vezes; números e gráficos não ampliados.
- Equilíbrio entre duas porções da mesma substância, isoladas do exterior, sem fase nova. A interpolação conserva energia; a escala “etapa” não é uma lei de evolução no tempo.
- Radiação: corpo cinzento diante de ambiente grande uniforme, fator geométrico unitário e emissividade igual à absortividade no modelo. Emissão e absorção persistem no equilíbrio.
- Convecção qualitativa. A razão de densidades usa gás ideal à mesma pressão/composição; não resolve equações de escoamento.
- Gás ideal com pressão absoluta e T em K. U = 3nRT/2 somente para gás monoatômico. Desenhos de partículas são esquemáticos; não calculam pressão por colisões.
- Trabalho W positivo realizado pelo gás; ΔU = Q − W. No refrigerador, W representa explicitamente o módulo do trabalho recebido.
- Ciclo retangular horário monoatômico: Q dos quatro trechos vem de ΔU + W. Sua troca de calor ocorre a temperaturas variáveis; não se confunde com Carnot entre dois reservatórios fixos.
- Esquema p × V de Carnot original: isotermas e adiabáticas com γ = 5/3, Th = 600 K, Tc = 300 K e 1 mol; os quatro estados são compatíveis com as curvas.
- Expansão livre: recipiente externo rígido e isolado, divisória removida e vácuo inicial. São comparados estados de equilíbrio; Q = W = ΔU = 0 para gás ideal, mas ΔS = nR ln(Vf/Vi).
- Entropia de cada reservatório: Q/T com a temperatura constante e o sinal correspondente. Para processos gerais, usa-se uma trajetória reversível de cálculo; ΔS não é Q real/T arbitrário.

## Validação reproduzível

`node ferramentas/testar_termica.cjs` verifica os extremos dos controles, conservação de energia, pontos nos gráficos, limites de máquinas/refrigeradores e continuidade da curva de fases. `ferramentas/testar_aula.py` verifica projetor/celular, JavaScript, KaTeX e recursos locais. Revisar também equações abertas, controles e animações no navegador e todas as páginas dos PDFs.
