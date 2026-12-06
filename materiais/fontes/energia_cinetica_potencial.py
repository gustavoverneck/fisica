"""
Fonte dos materiais de "energia-cinetica-potencial" (sequência de 2 períodos).
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/energia_cinetica_potencial.py
"""
SLUG = "energia-cinetica-potencial"
SERIE = "1-serie"
TEMA = "Energia cinética e energia potencial"
CODIGOS = "EM13CNT101/ES · EM13CNT205FISa/ES · EM13CNT301FISa/ES (1ª série · Integral · 2º tri)"

Q = [
 ("Um corpo de 4 kg se move a 3 m/s. Sua energia cinética é:",
  ["6 J", "12 J", "18 J", "36 J", "24 J"],
  "C", "$E_c = 4 \\cdot 3^2 / 2 = 18$ J."),
 ("Se a velocidade de um carro triplica, sua energia cinética fica multiplicada por:",
  ["3", "6", "9", "1/3", "27"],
  "C", "$E_c \\propto v^2$: $3^2 = 9$."),
 ("Uma bola de 0,5 kg recebe trabalho total de 25 J, partindo do repouso. Sua velocidade final é:",
  ["5 m/s", "10 m/s", "50 m/s", "12,5 m/s", "100 m/s"],
  "B", "$25 = 0{,}5 \\cdot v^2 / 2 \\Rightarrow v^2 = 100 \\Rightarrow v = 10$ m/s."),
 ("Pelo teorema da energia cinética, quando o trabalho total sobre um corpo é negativo:",
  ["a velocidade aumenta.", "a velocidade diminui.", "a velocidade não muda.", "a massa diminui.", "a energia potencial aumenta sempre."],
  "B", "$\\Delta E_c < 0$: o corpo perde energia cinética."),
 ("Um vaso de 2 kg está numa janela a 5 m do chão ($g = 10$ m/s²). Em relação ao chão, sua energia potencial gravitacional é:",
  ["10 J", "25 J", "50 J", "100 J", "1 000 J"],
  "D", "$E_{pg} = 2 \\cdot 10 \\cdot 5 = 100$ J."),
 ("A energia potencial gravitacional de um corpo depende do nível de referência escolhido. Isso significa que:",
  ["ela não tem valor físico.", "só as diferenças de energia potencial têm significado físico.", "ela é sempre zero no chão.", "ela não depende da altura.", "ela depende da velocidade."],
  "B", "Mudar a referência soma a mesma constante a todos os valores; as diferenças não mudam."),
 ("Uma mola de constante 200 N/m é esticada 20 cm. A energia potencial elástica armazenada é:",
  ["4 J", "20 J", "40 J", "2 J", "4 000 J"],
  "A", "$E_{pel} = 200 \\cdot 0{,}20^2 / 2 = 4$ J."),
 ("Um ônibus de 10 000 kg, a 10 m/s, freia até parar.\n\na) Calcule sua energia cinética inicial.\n\nb) Qual o trabalho total das forças de frenagem?\n\nc) Se a força média de frenagem é 25 000 N, qual a distância de frenagem?",
  None, None,
  "a) $E_c = 10\\,000 \\cdot 10^2 / 2 = 500\\,000$ J.\n\nb) $W = \\Delta E_c = -500\\,000$ J.\n\nc) $25\\,000 \\cdot d = 500\\,000 \\Rightarrow d = 20$ m.\n\n**Critérios:** a) 30%; b) teorema (30%); c) 40%."),
 ("Explique, usando a fórmula da energia cinética, por que reduzir a velocidade de 60 km/h para 30 km/h perto de escolas diminui muito o risco de acidentes graves.",
  None, None,
  "A energia cinética depende do quadrado da velocidade: reduzir à metade a velocidade reduz a energia a um quarto. Com menos energia, a distância de frenagem cai (para a mesma força, a um quarto) e o impacto, se ocorrer, transfere muito menos energia.\n\n**Critérios:** $v^2$ e fator 4 (50%); relação com frenagem/impacto (50%)."),
 ("Um estilingue tem constante elástica de 500 N/m.\n\na) Calcule a energia armazenada quando ele é esticado 10 cm e 20 cm.\n\nb) Compare os resultados e explique.",
  None, None,
  "a) $500 \\cdot 0{,}10^2/2 = 2{,}5$ J; $500 \\cdot 0{,}20^2/2 = 10$ J.\n\nb) Dobrando a deformação, a energia quadruplica, porque depende de $x^2$.\n\n**Critérios:** a) 60%; b) 40%."),
]

QUADROS = [
 ("Bloco 1 · Energia cinética", r"""
## ENERGIA CINÉTICA

Energia do movimento:  $E_c = \dfrac{m \cdot v^2}{2}$  (J; $v$ em m/s)

Dobrar a velocidade → energia **4 vezes** maior.

## TEOREMA DA ENERGIA CINÉTICA

$W_{total} = \Delta E_c = E_{c,final} - E_{c,inicial}$

## EXEMPLO

Carro de 1 000 kg a 20 m/s: $E_c = 200\,000$ J. Freando com 8 000 N: $d = 200\,000 / 8\,000 = 25$ m.

A 40 m/s: $E_c$ ×4 → $d = 100$ m.
"""),
 ("Bloco 2 · Energias potenciais", r"""
## ENERGIA POTENCIAL GRAVITACIONAL

$E_{pg} = m \cdot g \cdot h$  ($h$ a partir de um nível de referência)

Só as **diferenças** de $E_{pg}$ têm significado físico.

## ENERGIA POTENCIAL ELÁSTICA

$E_{pel} = \dfrac{k \cdot x^2}{2}$  (área do gráfico $F \times x$)

Dobrar a deformação → energia **4 vezes** maior.

## EXEMPLOS

Pessoa de 60 kg sobe 9 m: $E_{pg} = 5\,400$ J.

Mola de 400 N/m comprimida 0,10 m: $E_{pel} = 2{,}0$ J.
"""),
]
RODAPE = "Um quadro por bloco (período)."
