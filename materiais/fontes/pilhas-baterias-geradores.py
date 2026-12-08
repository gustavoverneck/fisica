"""
Fonte dos materiais de "pilhas-baterias-geradores".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/pilhas-baterias-geradores.py
"""
SLUG = "pilhas-baterias-geradores"
SERIE = "3-serie"
TEMA = "Pilhas, baterias e geradores elétricos"
CODIGOS = "EM13CNT107 · EM13CNT103FIS/ES (3ª série · Integral · 2º tri)"

Q = [
 ("Um gerador elétrico:",
  ["cria cargas elétricas.", "transforma outra forma de energia em energia elétrica.", "guarda elétrons.", "destrói energia.", "só existe em usinas."],
  "B", "Conversão de energia."),
 ("Numa pilha, a energia elétrica vem de energia:",
  ["nuclear.", "química.", "solar.", "eólica.", "magnética."],
  "B", "Reações químicas."),
 ("A tensão nos terminais de um gerador real, quando ele fornece corrente, é:",
  ["maior que a fem.", "menor que a fem.", "igual a zero sempre.", "igual à fem sempre.", "negativa."],
  "B", "$U = \\varepsilon - r\\,i$."),
 ("Em curto-circuito, a corrente num gerador de fem ε e resistência interna r vale:",
  ["zero.", "$\\varepsilon/r$.", "$\\varepsilon \\cdot r$.", "$r/\\varepsilon$.", "infinita sempre."],
  "B", "U = 0."),
 ("Duas pilhas de 1,5 V em série fornecem:",
  ["0,75 V.", "1,5 V.", "3,0 V.", "2,25 V.", "6,0 V."],
  "C", "As fem se somam."),
 ("A capacidade de uma bateria em mAh indica:",
  ["sua tensão.", "a carga que ela pode fornecer.", "sua potência máxima.", "sua resistência.", "seu peso."],
  "B", "mA × h = carga."),
 ("Pilhas e baterias usadas devem:",
  ["ir para o lixo comum.", "ser levadas a pontos de coleta.", "ser enterradas.", "ser queimadas.", "ser jogadas em rios."],
  "B", "Contêm metais poluentes."),
 ("Uma bateria tem fem de 9,0 V e resistência interna de 1,0 Ω. Ela alimenta um resistor de 8,0 Ω.\n\na) Calcule a corrente e a tensão nos terminais.\n\nb) Qual o rendimento?",
  None, None,
  "a) $i = 9/(8 + 1) = 1{,}0$ A; $U = 9 - 1 \\cdot 1 = 8{,}0$ V.\n\nb) $\\eta = 8/9 \\approx 89\\%$.\n\n**Critérios:** a) 60%; b) 40%."),
 ("Uma bateria de celular tem 3,7 V e 5 000 mAh. Estime a energia armazenada em Wh e em J.",
  None, None,
  "$E \\approx 3{,}7\\ \\text{V} \\times 5\\ \\text{Ah} = 18{,}5$ Wh $= 18{,}5 \\times 3\\,600 \\approx 6{,}7 \\times 10^4$ J.\n\n**Critérios:** Wh (60%); conversão para J (40%)."),
 ("Explique, usando a equação do gerador, por que os faróis de um carro ficam um pouco mais fracos quando se dá a partida no motor.",
  None, None,
  "A partida exige uma corrente muito grande da bateria. Pela equação $U = \\varepsilon - r\\,i$, a tensão nos terminais cai bastante quando $i$ é grande. Os faróis, ligados à mesma bateria, recebem tensão menor e brilham menos.\n\n**Critérios:** corrente alta na partida (40%); queda de U pela resistência interna (60%)."),
]

QUADRO = r"""
**Gerador:** transforma outra energia em elétrica. Pilha/bateria (química), usina (mecânica), painel (luz).

**fem** $\varepsilon$: energia por carga fornecida pelo gerador (V).

**Gerador real:** $U = \varepsilon - r\,i$.

- Aberto: $U = \varepsilon$. Curto: $i_{cc} = \varepsilon/r$, $U = 0$.
- Com carga R: $i = \dfrac{\varepsilon}{R + r}$. Rendimento: $\eta = U/\varepsilon$.

**Associação em série:** fem somam (2 × 1,5 V = 3 V).

**Capacidade:** mAh (carga); energia ≈ V × Ah (Wh). Recarregáveis: reação reversível. **Descarte em pontos de coleta.**

**Exemplo:** $\varepsilon = 12$ V, $r = 0{,}5\ \Omega$, $R = 5{,}5\ \Omega$ → $i = 2{,}0$ A, $U = 11$ V, $\eta \approx 92\%$.
"""
RODAPE = "Cabe em um quadro. Desenhe o gráfico U × i do gerador."
