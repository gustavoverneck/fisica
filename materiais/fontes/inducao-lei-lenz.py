"""
Fonte dos materiais de "inducao-lei-lenz".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/inducao-lei-lenz.py
"""
SLUG = "inducao-lei-lenz"
SERIE = "3-serie"
TEMA = "Indução eletromagnética e Lei de Lenz"
CODIGOS = "EM13CNT103FIS/ES · EM13CNT107 · EM13CNT309FIS/ES (3ª série · Integral · 3º tri)"

Q = [
 ("Há corrente induzida numa bobina quando:",
  ["um ímã fica parado dentro dela.", "o fluxo magnético através dela varia.", "ela é de cobre.", "está perto de um ímã.", "está no escuro."],
  "B", "Faraday."),
 ("A unidade de fluxo magnético no SI é:",
  ["tesla.", "weber.", "volt.", "ampère.", "ohm."],
  "B", "Wb = T·m²."),
 ("O fluxo numa espira é zero quando:",
  ["ela está de frente para o campo.", "ela está de lado (paralela às linhas).", "o campo é forte.", "a área é grande.", "a espira é de cobre."],
  "B", "cos 90° = 0."),
 ("Segundo a Lei de Lenz, a corrente induzida:",
  ["ajuda a variação do fluxo.", "se opõe à variação do fluxo.", "não tem sentido definido.", "é sempre nula.", "só existe em ímãs."],
  "B", "Conservação da energia."),
 ("Aproximar o polo norte de um ímã de uma bobina faz a face próxima da bobina virar:",
  ["polo norte, repelindo o ímã.", "polo sul, atraindo o ímã.", "neutra.", "polo norte, atraindo o ímã.", "carregada positivamente."],
  "A", "Opõe-se à aproximação."),
 ("Um ímã cai mais devagar num cano de alumínio porque:",
  ["o alumínio é atraído pelo ímã.", "correntes induzidas no cano freiam o ímã.", "o ar dentro do cano é mais denso.", "o cano é muito estreito.", "o ímã perde magnetismo."],
  "B", "Lenz."),
 ("Qual equipamento NÃO depende de indução eletromagnética?",
  ["gerador de usina hidrelétrica.", "carregador de celular por indução.", "fogão de indução.", "lanterna de pilha com LED.", "transformador."],
  "D", "A pilha gera tensão por reação química."),
 ("Uma bobina de 200 voltas e área de 15 cm² tem o campo dentro dela variando de 0 a 0,20 T em 0,10 s. Calcule a tensão média induzida.",
  None, None,
  "$\\Delta\\Phi = 0{,}20 \\cdot 15 \\times 10^{-4} = 3{,}0 \\times 10^{-4}$ Wb; $|\\varepsilon| = 200 \\cdot 3{,}0 \\times 10^{-4}/0{,}10 = 0{,}60$ V.\n\n**Critérios:** fluxo (40%); Faraday (40%); resultado (20%)."),
 ("Uma bobina de 500 voltas e área de 20 cm² está num campo que cai de 0,40 T para 0,10 T em 0,05 s.\n\na) Calcule a tensão média induzida.\n\nb) Se a queda durasse 0,10 s, o que aconteceria com a tensão?",
  None, None,
  "a) $\\Delta\\Phi = (0{,}40 - 0{,}10) \\cdot 20 \\times 10^{-4} = 6{,}0 \\times 10^{-4}$ Wb; $|\\varepsilon| = 500 \\cdot 6{,}0 \\times 10^{-4}/0{,}05 = 6{,}0$ V.\n\nb) Cairia pela metade: 3,0 V.\n\n**Critérios:** a) 70%; b) 30%."),
 ("Um colega diz: \"se a corrente induzida ajudasse o ímã a entrar na bobina, teríamos energia de graça\". Ele está certo? Explique com a Lei de Lenz.",
  None, None,
  "Sim. Se a corrente ajudasse o movimento, o ímã aceleraria sozinho, gerando cada vez mais corrente sem gasto de energia, o que viola a conservação da energia. Por isso a corrente se opõe à variação, e é preciso fazer trabalho para gerar energia elétrica.\n\n**Critérios:** oposição (50%); conservação da energia (50%)."),
]

QUADRO = r"""
**Fluxo:** $\Phi = B\,A\,\cos\theta$ (Wb). Mede quantas linhas atravessam a espira.

**Faraday (1831):** fluxo **variando** gera tensão e corrente. Ímã parado: nada.

$$\varepsilon = -N\,\frac{\Delta\Phi}{\Delta t}$$

Mais rápido ou mais voltas → mais tensão.

**Lenz:** a corrente induzida se opõe à variação (aproximar N → bobina cria N e repele). Conservação da energia.

**Usos:** usinas, carregador e fogão por indução, freio magnético, transformador.

**Exemplo:** 200 voltas, 15 cm², 0 → 0,20 T em 0,10 s → $|\varepsilon| = 0{,}60$ V.
"""
RODAPE = "Cabe em um quadro. Desenhe o ímã, a bobina e o galvanômetro nos três casos: aproximando, parado, afastando."

# ------------------------------------------------------------------ guia do professor
OBJETIVO = "Reconhecer que só a **variação** do fluxo magnético gera corrente, calcular a tensão média com $\\varepsilon = N\\,\\Delta\\Phi/\\Delta t$ e prever o sentido da corrente pela Lei de Lenz."
PRE_REQUISITOS = "Campo de correntes (solenoide como ímã) e força magnética. Retome em 1 min: corrente cria campo; ímã tem polos N e S."

NOTAS = {
 "Simulação: indução": "Peça a um aluno para arrastar o ímã. Pare o ímã **dentro** da bobina e pergunte: \"e agora?\". Depois aumente as voltas e repita na mesma rapidez.",
 "Conceito: Lenz": "Faça a pergunta antes do texto: \"se a corrente ajudasse o ímã a entrar, o que aconteceria?\" Leve a turma até a ideia de energia de graça.",
}

DUVIDAS = [
 ("Se eu deixar o ímã parado dentro da bobina, a corrente continua?",
  "Não. O que gera corrente é o fluxo **mudando**. Parado, o fluxo é grande mas constante, e o ponteiro fica no zero. Mostre na simulação."),
 ("Para que serve o sinal de menos na fórmula?",
  "Ele indica o **sentido** (Lei de Lenz): a tensão se opõe à variação. Nas contas do ensino médio usamos o módulo e decidimos o sentido pela regra de Lenz."),
 ("Mexer a bobina em vez do ímã também funciona?",
  "Sim. O que conta é o movimento de um em relação ao outro, ou qualquer coisa que mude o fluxo: campo, área ou ângulo."),
 ("Weber e tesla são a mesma coisa?",
  "Não. Tesla mede o campo; weber mede o fluxo, que é campo vezes área: $1\\ \\text{Wb} = 1\\ \\text{T}\\cdot\\text{m}^2$."),
 ("Por que o ímã cai devagar no cano de alumínio se o alumínio não gruda no ímã?",
  "O alumínio conduz corrente. O ímã em movimento induz correntes no cano, e o campo delas se opõe à queda. Num cano de plástico, que não conduz, o ímã cai normalmente."),
 ("Girar uma espira num campo constante gera corrente?",
  "Gera: o ângulo muda, então $\\Phi = BA\\cos\\theta$ muda. É assim que funcionam os geradores das usinas (próxima aula)."),
]

EXEMPLOS_EXTRA = [
 ("Uma espira de área 0,010 m² está de frente para um campo de 0,50 T. Ela gira 90° (fica de lado) em 0,020 s. Qual a tensão média induzida?",
  "$\\Phi_i = 0{,}50 \\cdot 0{,}010 = 5{,}0 \\times 10^{-3}$ Wb e $\\Phi_f = 0$. $|\\varepsilon| = 5{,}0 \\times 10^{-3}/0{,}020 = 0{,}25$ V. Leitura: só girar já muda o fluxo."),
 ("Uma bobina de 100 voltas e 20 cm² está num campo de 0,30 T, que cai a zero em 0,050 s. A bobina tem resistência de 4,0 Ω. Calcule a tensão e a corrente médias.",
  "$\\Delta\\Phi = 0{,}30 \\cdot 20 \\times 10^{-4} = 6{,}0 \\times 10^{-4}$ Wb; $|\\varepsilon| = 100 \\cdot 6{,}0 \\times 10^{-4}/0{,}050 = 1{,}2$ V; $i = 1{,}2/4{,}0 = 0{,}30$ A."),
]

EXPERIMENTO = dict(
 titulo="O ímã que cai devagar",
 tempo="1 período (50 min) em grupos de 4; ou 25 min como demonstração com a turma medindo",
 pergunta="Um ímã leva o mesmo tempo para atravessar canos iguais de materiais diferentes? Do que depende esse tempo?",
 hipoteses="- \"Cai igual em todos: o ímã não gruda no alumínio.\"\n- \"Cai mais devagar no metal porque o ímã é atraído.\"\n- \"Depende do peso do ímã.\"\n\nAnote as hipóteses no quadro antes de medir; elas voltam na análise.",
 materiais="Ímã de neodímio pequeno (cilíndrico); cano de alumínio ou cobre de cerca de 1 m; cano de PVC do mesmo tamanho; cronômetro do celular; régua ou trena. Opcional: um segundo cano de metal com um corte no comprimento, ou um parafuso de ferro do tamanho do ímã.",
 seguranca="Ímãs de neodímio prendem a pele com força entre si; manuseie um de cada vez. Mantenha longe de celulares, cartões e marca-passos.",
 procedimento="1. Meça o comprimento do cano.\n2. Segure o cano na vertical sobre uma mochila (para amortecer).\n3. Um aluno solta o ímã na boca do cano; outro cronometra do momento em que solta até ele sair embaixo.\n4. Repita 5 vezes em cada cano e anote.\n5. Se houver, repita com o parafuso de ferro (que não é ímã) no cano de metal.",
 tabela=(["Cano / objeto", "t₁ (s)", "t₂ (s)", "t₃ (s)", "t₄ (s)", "t₅ (s)", "Média (s)"], 4),
 analise="1. Calcule a média de cada cano. Por que repetir 5 vezes em vez de medir uma só?\n2. Compare as médias: a diferença é maior que a variação entre as tentativas?\n3. Qual hipótese da turma os dados derrubam? Qual sobrevive?\n4. O parafuso de ferro (sem ímã) também cai devagar no metal? O que isso indica?\n5. Para onde vai a energia que o ímã \"deixa de ganhar\" ao cair devagar?",
 esperado="No PVC, o ímã cai quase livre (fração de segundo). No alumínio ou cobre, cai várias vezes mais devagar, em movimento quase uniforme. O parafuso de ferro cai normal nos dois: o efeito exige **ímã + condutor**, não atração. Num cano cortado no comprimento o efeito diminui, porque as correntes em volta do cano são interrompidas.",
 retomada="- **Faraday:** o ímã em queda muda o fluxo em cada anel do cano, induzindo correntes.\n- **Lenz:** o campo dessas correntes se opõe ao movimento: repele por baixo e atrai por cima.\n- **Energia:** a energia potencial vira calor no cano (efeito Joule), não energia cinética.\n- **Aplicação:** freios magnéticos de trens e montanhas-russas.",
 sem_laboratorio="Use a simulação da aula (slide 5) como experimento: com a mesma rapidez de vai e vem, registre a deflexão máxima do ponteiro para 50, 100, 200 e 400 voltas, monte a tabela voltas × deflexão e discuta a proporcionalidade com $\\varepsilon = N\\,\\Delta\\Phi/\\Delta t$.",
)

PLANO_B = """Desenhe no quadro três quadros lado a lado (ímã aproximando, parado, afastando), com a bobina e o ponteiro do galvanômetro em cada um. Peça à turma para prever o ponteiro antes de você desenhar. Use a demonstração do cano se houver material."""

SAIDA = "Em um papel: \"Por que um ímã parado dentro de uma bobina não acende uma lâmpada, mas um ímã balançando acende?\" (Resposta esperada: só o fluxo variando gera tensão.)"
