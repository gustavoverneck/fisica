"""
Fonte dos materiais de "corrente-eletrica".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/corrente-eletrica.py
"""
SLUG = "corrente-eletrica"
SERIE = "3-serie"
TEMA = "Corrente elétrica"
CODIGOS = "EM13CNT103FIS/ES · EM13CNT107 (3ª série · Integral · 2º tri)"

Q = [
 ("Corrente elétrica é:",
  ["qualquer carga parada.", "o movimento ordenado de cargas elétricas.", "a energia da pilha.", "a tensão da tomada.", "o calor do fio."],
  "B", "Movimento ordenado."),
 ("A unidade ampere equivale a:",
  ["volt por segundo.", "coulomb por segundo.", "joule por coulomb.", "watt por volt ao quadrado.", "newton por coulomb."],
  "B", "i = ΔQ/Δt."),
 ("Para existir corrente num circuito, é preciso:",
  ["apenas um fio.", "uma ddp e um caminho fechado de condutores.", "apenas uma lâmpada.", "um ímã.", "que o fio esteja quente."],
  "B", "Condições da corrente."),
 ("O sentido convencional da corrente é:",
  ["o dos elétrons.", "do polo positivo para o negativo, por fora do gerador.", "sempre para a direita.", "do negativo para o positivo.", "aleatório."],
  "B", "Como se cargas positivas andassem."),
 ("A lâmpada acende quase instantaneamente ao ligar o interruptor porque:",
  ["os elétrons correm muito rápido.", "o campo elétrico se estabelece no fio rapidamente e todos os elétrons começam a andar juntos.", "a lâmpada guarda elétrons.", "a corrente é luz.", "o interruptor é um gerador."],
  "B", "Deriva lenta, efeito rápido."),
 ("O aquecimento da resistência do chuveiro é um exemplo de efeito:",
  ["magnético.", "térmico (Joule).", "químico.", "luminoso.", "fisiológico."],
  "B", "Efeito Joule."),
 ("Na corrente alternada das tomadas brasileiras, o sentido da corrente:",
  ["nunca muda.", "muda periodicamente, 60 vezes por segundo (60 Hz).", "muda uma vez por dia.", "depende do aparelho.", "é sempre do + para o −."],
  "B", "Frequência da rede: 60 Hz."),
 ("Uma corrente de 3,0 A passa por um fio durante 2,0 min.\n\na) Qual a carga que atravessou o fio?\n\nb) Quantos elétrons são? ($e = 1{,}6 \\times 10^{-19}$ C)",
  None, None,
  "a) $\\Delta Q = 3{,}0 \\cdot 120 = 360$ C.\n\nb) $n = 360/1{,}6 \\times 10^{-19} = 2{,}25 \\times 10^{21}$ elétrons.\n\n**Critérios:** a) 50% (conversão de minutos); b) 50%."),
 ("Num gráfico i × t, a corrente vale 4 A de 0 a 5 s e depois cai linearmente até zero em 10 s. Qual a carga total?",
  None, None,
  "Área = retângulo $4 \\times 5 = 20$ C + triângulo $(10 - 5) \\times 4/2 = 10$ C → total 30 C.\n\n**Critérios:** usar a área (50%); cálculo (50%)."),
 ("Explique, com a ideia de corrente, por que é perigoso mexer num chuveiro elétrico ligado, mesmo de chinelo de borracha, se você tocar ao mesmo tempo o cano de metal.",
  None, None,
  "Tocando o fio (ou a resistência) e o cano metálico, o corpo fecha um caminho entre pontos de potencial diferente: passa corrente pelo corpo. O chinelo não ajuda se o caminho é pelas mãos. Poucos centésimos de ampere pelo corpo já podem ser graves.\n\n**Critérios:** ddp e caminho fechado pelo corpo (60%); perigo da corrente pelo corpo (40%)."),
]

QUADRO = r"""
**Corrente elétrica:** movimento ordenado de cargas (nos metais, elétrons livres).

- Precisa de **ddp** e **circuito fechado**.
- $i = \dfrac{\Delta Q}{\Delta t}$ → ampere (A) = C/s; $\Delta Q = n\,e$.

**Sentido real:** elétrons, do − para o +. **Convencional:** do + para o − (usado nos circuitos).

**Gráfico i × t:** carga = área.

**Deriva:** elétrons andam devagar (décimos de mm/s), mas o campo se espalha rápido: a lâmpada acende na hora.

**Efeitos:** térmico, luminoso, magnético, químico, fisiológico (choque).
**CC** (pilha) × **CA** (tomada, 60 Hz no Brasil).

**Exemplo:** 2,0 A por 1 h → $\Delta Q = 2{,}0 \times 3\,600 = 7\,200$ C.
"""
RODAPE = "Cabe em um quadro. Desenhe o circuito com pilha, chave e lâmpada e os dois sentidos."
