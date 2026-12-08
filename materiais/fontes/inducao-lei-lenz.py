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
