"""
Fonte dos materiais de "matriz-energetica" (sequência de 2 períodos, com atividade em grupo).
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/matriz_energetica.py
Dados: EPE, Balanço Energético Nacional 2026, Relatório Síntese (ano-base 2025); mundo: IEA 2023, via EPE.
"""
SLUG = "matriz-energetica"
SERIE = "1-serie"
TEMA = "Matriz energética e usinas"
CODIGOS = "EM13CNT103FIS/ES · EM13CNT107 · EM13CNT309FIS/ES · EM13CNT203 (1ª série · Integral · 2º tri)"

Q = [
 ("Na maior parte das usinas (hidrelétricas, termelétricas, nucleares e eólicas), a energia elétrica é obtida por:",
  ["reações químicas em baterias.", "um gerador girado por uma turbina.", "painéis fotovoltaicos.", "descargas elétricas da atmosfera.", "atrito entre fios."],
  "B", "A turbina gira o gerador; a exceção é a solar fotovoltaica."),
 ("Numa hidrelétrica, a sequência principal de transformações é:",
  ["química → térmica → elétrica.", "potencial gravitacional → cinética → rotação → elétrica.", "luz → elétrica.", "nuclear → térmica → elétrica.", "elétrica → potencial."],
  "B", "A água desce, ganha velocidade, gira a turbina e o gerador."),
 ("Qual destas fontes é NÃO renovável?",
  ["Vento.", "Biomassa da cana.", "Gás natural.", "Luz do Sol.", "Água dos rios."],
  "C", "Gás natural é combustível fóssil, um estoque que não se refaz."),
 ("A matriz energética de um país:",
  ["inclui só a eletricidade.", "inclui todas as fontes de energia usadas, como combustíveis, lenha e eletricidade.", "inclui só fontes renováveis.", "é igual à matriz elétrica.", "inclui só a energia das casas."],
  "B", "A matriz elétrica é a parte usada para gerar eletricidade."),
 ("Segundo a EPE, em 2025 a participação de renováveis no Brasil foi de 86,8% na matriz elétrica e cerca de 49% na matriz energética. A diferença se deve principalmente:",
  ["às hidrelétricas.", "ao uso de derivados de petróleo, sobretudo nos transportes.", "à energia solar.", "à energia eólica.", "à lenha."],
  "B", "Os transportes dependem muito de petróleo e derivados."),
 ("Sobre os impactos das fontes de energia, é correto afirmar:",
  ["fontes renováveis não têm impacto ambiental.", "toda fonte causa algum impacto, de tipos diferentes.", "só a energia nuclear tem impacto.", "a energia solar não ocupa área.", "termelétricas não emitem gases."],
  "B", "Ex.: hidrelétricas alagam áreas; eólicas e solares ocupam terra; termelétricas emitem gás carbônico."),
 ("Uma usina eólica e uma solar fotovoltaica têm em comum:",
  ["usar turbina a vapor.", "usar fontes renováveis que variam com o tempo (vento e sol).", "emitir muito gás carbônico.", "usar urânio.", "funcionar só à noite."],
  "B", "Dependem do vento e do sol, que variam ao longo do dia e do ano."),
 ("Numa hidrelétrica, 200 m³ de água (200 000 kg) descem 40 m a cada segundo ($g = 10$ m/s²).\n\na) Calcule a energia potencial liberada por segundo.\n\nb) Supondo rendimento de 90%, calcule a potência elétrica, em MW.",
  None, None,
  "a) $200\\,000 \\cdot 10 \\cdot 40 = 8{,}0 \\times 10^7$ J (por segundo).\n\nb) $0{,}90 \\cdot 8{,}0 \\times 10^7 = 7{,}2 \\times 10^7$ W $= 72$ MW.\n\n**Critérios:** a) 50%; b) 50%."),
 ("Escolha uma usina termelétrica a gás e uma usina eólica.\n\na) Escreva a cadeia de transformações de energia de cada uma.\n\nb) Compare um impacto ambiental e uma vantagem de cada.",
  None, None,
  "a) Termelétrica: química → térmica → vapor/gases em pressão → rotação da turbina → elétrica. Eólica: cinética do vento → rotação das pás → elétrica.\n\nb) Exemplos: termelétrica emite gás carbônico, mas pode gerar a qualquer hora; eólica não emite durante a operação, mas depende do vento e ocupa área.\n\n**Critérios:** cadeias (50%); comparação coerente (50%)."),
 ("\"O Brasil já resolveu sua questão energética, porque quase toda a nossa energia é renovável.\" Avalie essa afirmação usando a diferença entre matriz elétrica e matriz energética e proponha duas ações de desenvolvimento sustentável.",
  None, None,
  "A afirmação confunde as matrizes: a elétrica é cerca de 87% renovável, mas a energética só cerca de 49%, por causa do uso de petróleo e gás (transportes, indústria). Ações possíveis: ampliar etanol, biodiesel e transporte coletivo/elétrico; eficiência energética (aparelhos de maior rendimento); economia de energia; diversificar com eólica e solar.\n\n**Critérios:** distinção entre matrizes com dados (50%); duas ações coerentes (50%)."),
]

QUADROS = [
 ("Bloco 1 · Usinas e transformações", r"""
## USINAS: CADEIAS DE TRANSFORMAÇÃO

- **Hidrelétrica:** potencial gravitacional → cinética → rotação (turbina) → elétrica (gerador)
- **Termelétrica:** química → térmica → vapor → turbina → gerador
- **Nuclear:** nuclear → térmica → vapor → turbina → gerador
- **Eólica:** cinética do vento → rotação → gerador
- **Solar fotovoltaica:** luz → elétrica (sem turbina)

Rendimento sempre < 100%.

## FONTES

**Renováveis:** água, vento, Sol, biomassa. **Não renováveis:** petróleo, gás, carvão, urânio.

Renovável ≠ sem impacto.

## EXEMPLO

100 000 kg de água descem 50 m por segundo: $5{,}0 \times 10^7$ W = 50 MW; com 90%: 45 MW.
"""),
 ("Bloco 2 · Matriz e impactos", r"""
## MATRIZ ENERGÉTICA × ELÉTRICA

**Energética:** todas as fontes (combustíveis, lenha, eletricidade…).

**Elétrica:** só a geração de eletricidade.

## BRASIL 2025 (EPE, BEN 2026)

- Elétrica: **86,8%** renovável (hidráulica ~52%, eólica ~15%, solar ~11%).
- Energética: **cerca de 49%** renovável (petróleo e derivados ~34%).
- Mundo (2023, IEA): 14,5% renovável na matriz energética.

## IMPACTOS

Ambientais (emissões, alagamento, uso de terra, rejeitos) · sociais (comunidades, saúde, empregos) · econômicos (custo, disponibilidade).

Sustentabilidade: diversificar fontes, eficiência e economia.
"""),
]
RODAPE = "Um quadro por bloco (período)."

FICHA_TITULO = "Ficha do grupo · Conselho de energia"
FICHA = r"""
**Fonte defendida pelo grupo:** ..................................................................

Uma cidade precisa de uma nova usina. Defendam a sua fonte com argumentos físicos e dados.

**1.** Cadeia de transformações de energia da usina (da fonte até a eletricidade):

......................................................................................................................

**2.** Duas vantagens (com argumento ou dado):

a) ......................................................................................................................

b) ......................................................................................................................

**3.** Dois impactos (diga se é ambiental, social ou econômico):

a) ......................................................................................................................

b) ......................................................................................................................

**4.** A usina gera o tempo todo ou depende de condições (chuva, vento, sol, combustível)?

......................................................................................................................

**5.** Em que situação a sua fonte é a melhor escolha? Em qual não é?

......................................................................................................................

**Apresentação:** 1 minuto. Depois, a turma vota na melhor proposta para a cidade.
"""
FICHA_GABARITO = r"""
**Orientação para o professor (respostas esperadas, resumidas):**

- **Hidrelétrica:** potencial gravitacional → cinética → turbina → gerador. Vantagens: renovável, grande potência, baixo custo de operação. Impactos: alagamento, deslocamento de comunidades, efeito nos peixes; depende das chuvas.
- **Termelétrica a gás:** química → térmica → turbina → gerador. Vantagens: gera a qualquer hora, rápida de ligar. Impactos: emite gás carbônico, combustível não renovável e com custo variável.
- **Nuclear:** nuclear → térmica → vapor → turbina → gerador. Vantagens: gera o tempo todo, quase sem emissão ao operar. Impactos: rejeitos radioativos, risco de acidentes, custo alto.
- **Eólica:** cinética do vento → rotação → gerador. Vantagens: renovável, sem emissão ao operar. Impactos: área, ruído, aves; depende do vento.
- **Solar fotovoltaica:** luz → elétrica. Vantagens: renovável, pode ficar no telhado. Impactos: só de dia, área, descarte de painéis.

Avalie: cadeia correta, vantagens e impactos com argumento, reconhecimento de que nenhuma fonte é perfeita.
"""
