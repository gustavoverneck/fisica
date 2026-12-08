"""
Fonte dos materiais de "matriz-energetica-es-brasil".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/matriz-energetica-es-brasil.py
"""
SLUG = "matriz-energetica-es-brasil"
SERIE = "3-serie"
TEMA = "Matriz energética do ES e do Brasil"
CODIGOS = "EM13CNT309FIS/ES · EM13CNT103FIS/ES · EM13CNT107 (3ª série · Integral · 2º tri)"

Q = [
 ("A ordem correta do caminho da energia elétrica é:",
  ["distribuição → geração → transmissão.", "geração → transmissão → distribuição.", "transmissão → geração → distribuição.", "geração → distribuição → transmissão.", "só geração."],
  "B", "Da usina à tomada."),
 ("A maior parte da eletricidade gerada no Brasil em 2025 veio de:",
  ["usinas a carvão.", "hidrelétricas.", "usinas nucleares.", "derivados de petróleo.", "gás natural."],
  "B", "Cerca de 51% (EPE)."),
 ("Cerca de que fração da eletricidade gerada no Brasil em 2025 veio de fontes renováveis?",
  ["13%.", "50%.", "87%.", "100%.", "25%."],
  "C", "EPE, BEN 2026."),
 ("O Sistema Interligado Nacional permite que:",
  ["cada estado use só a própria energia.", "a energia gerada num estado seja consumida em outro.", "não haja perdas.", "as usinas fiquem paradas.", "a energia seja armazenada nos fios."],
  "B", "Linhas de transmissão ligam regiões."),
 ("Segundo a ARSP, em 2025 a parte da eletricidade consumida no ES que veio de outros estados foi de cerca de:",
  ["0%.", "38%.", "62%.", "90%.", "100%."],
  "B", "38,3% importada; 61,7% gerada no estado."),
 ("Em setembro de 2026, a maior parcela da capacidade instalada de geração elétrica no ES era de:",
  ["usinas nucleares.", "energia solar em geração distribuída.", "usinas eólicas.", "hidrelétricas grandes.", "usinas a carvão."],
  "B", "Cerca de 43% (ARSP)."),
 ("A energia é transmitida em alta tensão porque, para a mesma potência:",
  ["a corrente é maior e há menos perdas.", "a corrente é menor e há menos perdas por aquecimento.", "a energia viaja mais rápido.", "não precisa de fios.", "a frequência aumenta."],
  "B", "Perdas $= R\\,i^2$."),
 ("Uma linha transmite 100 MW. Compare a corrente com tensão de 500 kV e de 100 kV. Em qual caso a perda nos fios é maior, e quantas vezes?",
  None, None,
  "$i = P/U$: 500 kV → 200 A; 100 kV → 1 000 A. Perda $= R i^2$: com 1 000 A, $(1000/200)^2 = 25$ vezes maior.\n\n**Critérios:** correntes (50%); razão das perdas (50%)."),
 ("Em 2025, o consumo de eletricidade no ES foi de cerca de 13 380 GWh, com 38,3% importados. Calcule a energia importada e a gerada no estado.",
  None, None,
  "Importada: $0{,}383 \\times 13\\,380 \\approx 5\\,120$ GWh. Gerada: $13\\,380 - 5\\,120 \\approx 8\\,260$ GWh.\n\n**Critérios:** cada valor 50%."),
 ("Escolha duas fontes de energia elétrica presentes no ES e compare uma vantagem e um impacto de cada uma.",
  None, None,
  "Exemplos: termelétrica (vantagem: gera a qualquer hora; impacto: emissão de gás carbônico e poluentes); hidrelétrica (renovável; alaga áreas e altera rios); solar (limpa e perto do consumo; só gera de dia e exige descarte dos painéis).\n\n**Critérios:** duas fontes com vantagem e impacto corretos (25% cada item)."),
]

QUADRO = r"""
**Caminho:** geração → transmissão (alta tensão, Sistema Interligado Nacional) → distribuição (transformadores, 127/220 V). Perdas nos fios: $R\,i^2$.

**Brasil (EPE, 2025):** cerca de 87% da eletricidade é renovável. Hidráulica ≈ 51%; eólica ≈ 15%; solar ≈ 11%; biomassa ≈ 8%.

**ES (ARSP, set/2026):** cerca de 3 200 MW instalados.

- Solar distribuída ≈ 43%; termelétricas ≈ 39%; hidrelétricas (UHE + PCH) ≈ 17%.
- Em 2025: 61,7% gerada no estado; 38,3% importada (2014: 52,3% importada).

**Alta tensão:** $P = U\,i$ → U alta, i pequena, menos perda.

**Impactos:** térmica (emissões), hidrelétrica (alagamento), solar (só de dia; descarte), linhas (faixas de terra).

**Exemplo:** $0{,}383 \times 13\,380 \approx 5\,120$ GWh importados em 2025.
"""
RODAPE = "Cabe em um quadro. Desenhe o caminho usina → linha → transformador → casa."
