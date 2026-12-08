"""
Fonte dos materiais de "geradores-transformadores-ca".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/geradores-transformadores-ca.py
"""
SLUG = "geradores-transformadores-ca"
SERIE = "3-serie"
TEMA = "Geradores, transformadores e corrente alternada"
CODIGOS = "EM13CNT103FIS/ES · EM13CNT107 · EM13CNT309FIS/ES (3ª série · Integral · 3º tri)"

Q = [
 ("Um gerador de usina produz energia elétrica por meio de:",
  ["reação química.", "indução eletromagnética.", "atrito entre fios.", "efeito fotoelétrico.", "pressão do vapor sobre os fios."],
  "B", "Bobinas girando em campo magnético."),
 ("A corrente da tomada no Brasil é:",
  ["contínua, de 60 Hz.", "alternada, de 60 Hz.", "alternada, de 50 Hz.", "contínua, de 12 V.", "alternada, de 1 Hz."],
  "B", "Rede de 60 Hz."),
 ("Pilhas e baterias fornecem:",
  ["corrente alternada.", "corrente contínua.", "corrente de 60 Hz.", "tensão senoidal.", "nenhuma corrente."],
  "B", "Sempre no mesmo sentido."),
 ("Um transformador com mais voltas no secundário que no primário:",
  ["abaixa a tensão.", "eleva a tensão.", "não muda a tensão.", "transforma CA em CC.", "aumenta a potência."],
  "B", "$V_s/V_p = N_s/N_p$."),
 ("Um transformador ligado a uma bateria (corrente contínua):",
  ["eleva a tensão.", "abaixa a tensão.", "não produz tensão no secundário (fora o instante de ligar).", "dobra a corrente.", "funciona melhor."],
  "C", "Fluxo constante não induz."),
 ("A energia é transmitida em alta tensão porque:",
  ["a corrente fica maior.", "a corrente fica menor e os fios perdem menos energia.", "os fios ficam mais leves sem motivo.", "a frequência aumenta.", "a energia aumenta."],
  "B", "Perda $= R\\,i^2$."),
 ("Num transformador ideal, se a tensão no secundário é 10 vezes menor que no primário, a corrente no secundário é:",
  ["10 vezes menor.", "10 vezes maior.", "igual.", "100 vezes maior.", "zero."],
  "B", "Potência conservada."),
 ("Um transformador tem 1 100 voltas no primário, ligado a 220 V.\n\na) Quantas voltas no secundário para obter 12 V?\n\nb) Se o secundário fornece 2,0 A, qual a corrente no primário (ideal)?",
  None, None,
  "a) $N_s = 1\\,100 \\cdot 12/220 = 60$ voltas.\n\nb) $P = 12 \\cdot 2{,}0 = 24$ W; $i_p = 24/220 \\approx 0{,}11$ A.\n\n**Critérios:** a) 50%; b) 50%."),
 ("Uma usina envia 100 MW. Compare a corrente nos fios transmitindo a 10 kV e a 500 kV, e diga quantas vezes a perda diminui.",
  None, None,
  "A 10 kV: $i = 10^8/10^4 = 10\\,000$ A. A 500 kV: $i = 10^8/(5 \\times 10^5) = 200$ A. Corrente 50 vezes menor; como a perda é $R\\,i^2$, ela fica $50^2 = 2\\,500$ vezes menor.\n\n**Critérios:** correntes (50%); razão das perdas (50%)."),
 ("Explique, com a indução, por que a rede elétrica usa corrente alternada.",
  None, None,
  "Os transformadores só funcionam com fluxo variável, isto é, com corrente alternada. Com eles é possível elevar a tensão para transmitir com pouca perda e abaixá-la perto do consumo. Além disso, os geradores das usinas, por girarem, já produzem tensão alternada.\n\n**Critérios:** transformador precisa de CA (50%); elevar e abaixar a tensão (30%); gerador produz CA (20%)."),
]

QUADRO = r"""
**Gerador:** bobina girando em campo magnético → fluxo varia → tensão **alternada** (senoide).

**CA x CC:** tomada = CA, 60 Hz (127 V ou 220 V); pilha e bateria = CC.

**Transformador:** primário e secundário no mesmo núcleo de ferro. Só com CA.

$$\frac{V_s}{V_p} = \frac{N_s}{N_p} \qquad V_p\,i_p \approx V_s\,i_s$$

Mais voltas no secundário: elevador. Menos: abaixador.

**Transmissão:** perda $= R\,i^2$; alta tensão → corrente baixa → menos perda.
Usina (↑ tensão) → linhas → subestação e poste (↓ tensão) → casa.

**Exemplo:** 220 V, 1 100 voltas → 60 voltas dão 12 V; 2,0 A no secundário → 0,11 A no primário.
"""
RODAPE = "Cabe em um quadro. Desenhe o transformador e o caminho da usina até a casa."
