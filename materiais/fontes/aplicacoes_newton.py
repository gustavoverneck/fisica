"""
Fonte dos materiais de "aplicacoes-newton".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/aplicacoes_newton.py
"""
SLUG = "aplicacoes-newton"
SERIE = "1-serie"
TEMA = "Aplicações das Leis de Newton: blocos, polias e Máquina de Atwood"
CODIGOS = "EM13CNT303FISa/ES · EM13CNT205FISb/ES (1ª série · Integral)"

Q = [
 ("Num fio ideal que passa por uma polia ideal, a tração:",
  ["é maior do lado do corpo mais pesado.", "é a mesma nas duas pontas.", "é sempre igual ao maior peso.", "é sempre zero.", "depende só da polia."],
  "B", "Fio e polia ideais: a mesma tração em todo o fio."),
 ("Dois corpos ligados por um fio esticado têm:",
  ["sempre a mesma massa.", "a mesma aceleração (em módulo).", "o mesmo peso.", "acelerações opostas e diferentes.", "aceleração zero."],
  "B", "O fio não estica: os dois andam juntos."),
 ("Dois blocos encostados, de 4 kg e 6 kg, são empurrados num piso sem atrito por uma força de 30 N. A aceleração é:",
  ["3 m/s²", "5 m/s²", "7,5 m/s²", "300 m/s²", "0,33 m/s²"],
  "A", "$a = 30 / (4 + 6) = 3$ m/s²."),
 ("No caso anterior (força aplicada no bloco de 4 kg), a força que o bloco de 4 kg faz no de 6 kg é:",
  ["30 N", "12 N", "18 N", "10 N", "6 N"],
  "C", "$F = 6 \\cdot 3 = 18$ N."),
 ("Numa Máquina de Atwood com massas de 4 kg e 6 kg ($g = 10$ m/s²), a aceleração é:",
  ["10 m/s²", "5 m/s²", "2 m/s²", "1 m/s²", "0"],
  "C", "$a = (6 - 4) \\cdot 10 / 10 = 2$ m/s²."),
 ("Numa Máquina de Atwood com massas iguais, soltas do repouso:",
  ["o sistema acelera com g.", "o sistema fica em repouso.", "o lado esquerdo sempre desce.", "a tração é zero.", "a tração é o dobro do peso de um bloco."],
  "B", "$m_2 - m_1 = 0 \\Rightarrow a = 0$; parado, continua parado."),
 ("Um bloco de 3 kg numa mesa sem atrito é puxado por um bloco pendurado de 2 kg ($g = 10$ m/s²). A aceleração é:",
  ["2 m/s²", "4 m/s²", "6,7 m/s²", "10 m/s²", "5 m/s²"],
  "B", "$a = 2 \\cdot 10 / (3 + 2) = 4$ m/s²."),
 ("Na Máquina de Atwood, as massas são 3 kg e 7 kg ($g = 10$ m/s²).\n\na) Desenhe as forças em cada bloco.\n\nb) Calcule a aceleração.\n\nc) Calcule a tração no fio.",
  None, None,
  "a) Em cada bloco: peso para baixo e tração para cima.\n\nb) $a = (7 - 3) \\cdot 10 / 10 = 4$ m/s².\n\nc) No bloco de 3 kg (sobe): $T - 30 = 3 \\cdot 4 \\Rightarrow T = 42$ N. Conferindo no de 7 kg: $70 - 42 = 28 = 7 \\cdot 4$.\n\n**Critérios:** a) 25%; b) 35%; c) 40%."),
 ("Um bloco A de 8 kg está numa mesa sem atrito, ligado por um fio (pela polia na borda) a um bloco B de 2 kg pendurado ($g = 10$ m/s²).\n\na) Calcule a aceleração.\n\nb) Calcule a tração.\n\nc) Explique por que a tração é menor que o peso de B.",
  None, None,
  "a) $a = 20 / 10 = 2$ m/s².\n\nb) $T = 8 \\cdot 2 = 16$ N.\n\nc) B desce acelerando, então a resultante nele aponta para baixo: $P_B - T = m_B a > 0$, logo $T < P_B$ (16 N < 20 N).\n\n**Critérios:** a) 35%; b) 35%; c) 30%."),
 ("Explique o método para resolver problemas com vários corpos ligados e aplique-o a uma situação inventada por você (com valores), mostrando os cálculos.",
  None, None,
  "Método: isolar cada corpo; desenhar todas as forças; escolher o sentido positivo; escrever $F_R = ma$ para cada corpo; usar a mesma aceleração (e a mesma tração, para fio ideal); resolver o sistema.\n\nA aplicação deve ter valores coerentes e contas corretas.\n\n**Critérios:** método completo (50%); aplicação correta (50%)."),
]

QUADRO = r"""
## APLICAÇÕES DAS LEIS DE NEWTON

## MÉTODO

1. Isole cada corpo e desenhe **todas** as forças.
2. Escolha o sentido positivo; escreva $F_R = m \cdot a$ para cada corpo.
3. Corpos ligados por fio: **mesma aceleração**. Fio ideal: **mesma tração** $T$.

## BLOCOS ENCOSTADOS (sem atrito)

$a = \dfrac{F}{m_A + m_B}$  ·  contato: $F_{AB} = m_B \cdot a$

## MÁQUINA DE ATWOOD

$P_2 - T = m_2 a$ e $T - P_1 = m_1 a$  →  $a = \dfrac{(m_2 - m_1)\, g}{m_1 + m_2}$

## MESA E POLIA (sem atrito)

$a = \dfrac{m_2\, g}{m_1 + m_2}$  ·  $T = m_1 \cdot a$

## EXEMPLO

Atwood 2 kg e 3 kg: $a = 2{,}0$ m/s²; $T = 24$ N.
"""
RODAPE = "Cabe em um quadro. Desenhe a polia com os dois blocos e as setas T e P."
