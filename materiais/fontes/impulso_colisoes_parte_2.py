"""
Fonte dos materiais de "impulso-colisoes-parte-2".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/impulso_colisoes_parte_2.py
"""
SLUG = "impulso-colisoes-parte-2"
SERIE = "1-serie"
TEMA = "Quantidade de movimento e colisões · Parte 2"
CODIGOS = "EM13CNT101FIS/ES · EM13CNT205FISa/ES · EM13CNT301FISa/ES (1ª série · Integral · 2º tri)"

Q = [
 ("A quantidade de movimento total de um sistema se conserva quando:",
  ["não há forças internas.", "a resultante das forças externas é desprezível.", "a energia cinética se conserva.", "os corpos têm a mesma massa.", "não há colisão."],
  "B", "Sistema isolado: forças externas desprezíveis durante a interação."),
 ("Numa colisão em um sistema isolado, sempre se conserva:",
  ["só a energia cinética.", "a quantidade de movimento total.", "a velocidade de cada corpo.", "a energia potencial.", "a quantidade de movimento de cada corpo."],
  "B", "A soma se conserva; a de cada corpo muda."),
 ("Uma colisão é elástica quando:",
  ["os corpos grudam.", "a energia cinética total também se conserva.", "a quantidade de movimento não se conserva.", "um dos corpos para.", "há deformação permanente."],
  "B", "Na elástica, $Q$ e $E_c$ se conservam."),
 ("Um carrinho de 2 kg a 3 m/s bate num carrinho de 1 kg parado e eles grudam. A velocidade final é:",
  ["1 m/s", "2 m/s", "3 m/s", "6 m/s", "1,5 m/s"],
  "B", "$2 \\cdot 3 = 3 \\cdot v \\Rightarrow v = 2$ m/s."),
 ("Na colisão da questão anterior, a energia cinética:",
  ["se conservou (9 J).", "diminuiu de 9 J para 6 J.", "aumentou.", "zerou.", "diminuiu de 9 J para 3 J."],
  "B", "Antes: $2 \\cdot 9/2 = 9$ J. Depois: $3 \\cdot 4/2 = 6$ J."),
 ("Dois patinadores parados se empurram. O de 60 kg sai a 1 m/s. O de 40 kg sai a:",
  ["1 m/s, no mesmo sentido.", "1,5 m/s, em sentido oposto.", "0,67 m/s, em sentido oposto.", "zero.", "2,5 m/s, no mesmo sentido."],
  "B", "$0 = 60 \\cdot 1 + 40 \\cdot v \\Rightarrow v = -1{,}5$ m/s."),
 ("Um astronauta parado no espaço joga uma ferramenta para frente. Ele:",
  ["fica parado.", "vai para frente junto.", "recua, no sentido oposto.", "começa a girar sem sair do lugar.", "acelera para sempre."],
  "C", "$Q_{total} = 0$ antes e depois: ele recua."),
 ("Um vagão de 3 000 kg a 4,0 m/s engata em outro de 1 000 kg parado, e seguem juntos.\n\na) Calcule a velocidade após o engate.\n\nb) Calcule a energia cinética antes e depois.\n\nc) Para onde foi a diferença?",
  None, None,
  "a) $3\\,000 \\cdot 4{,}0 = 4\\,000 \\cdot v \\Rightarrow v = 3{,}0$ m/s.\n\nb) Antes: $3\\,000 \\cdot 16/2 = 24\\,000$ J. Depois: $4\\,000 \\cdot 9/2 = 18\\,000$ J.\n\nc) 6 000 J viraram energia térmica, som e deformação.\n\n**Critérios:** a) 35%; b) 35%; c) 30%."),
 ("Dois carrinhos de massas iguais (1 kg) colidem de forma elástica: A vem a 4 m/s e B está parado. Depois, A para e B sai a 4 m/s.\n\na) Mostre que a quantidade de movimento se conservou.\n\nb) Mostre que a energia cinética se conservou.",
  None, None,
  "a) Antes: $1 \\cdot 4 = 4$; depois: $1 \\cdot 0 + 1 \\cdot 4 = 4$ kg·m/s.\n\nb) Antes: $1 \\cdot 16/2 = 8$ J; depois: $0 + 8 = 8$ J.\n\n**Critérios:** a) 50%; b) 50%."),
 ("Explique, com a conservação da quantidade de movimento e a 3ª lei de Newton, por que, numa colisão entre um caminhão e um carro, a soma das quantidades de movimento se conserva, mas os ocupantes do carro sofrem mais.",
  None, None,
  "As forças entre os veículos são iguais e opostas e agem pelo mesmo tempo: os impulsos são iguais e opostos e a soma das quantidades de movimento não muda. Mas a mesma variação de $Q$ num carro de massa menor significa uma variação de velocidade (e aceleração) muito maior, o que fere os ocupantes.\n\n**Critérios:** impulsos opostos (50%); massa menor → maior $\\Delta v$ (50%)."),
]

QUADRO = r"""
## QUANTIDADE DE MOVIMENTO E COLISÕES (PARTE 2)

**Sistema isolado:** $\vec Q_{antes} = \vec Q_{depois}$

$m_A v_A + m_B v_B = m_A v_A' + m_B v_B'$  (sinais: sentido escolhido positivo)

## COLISÕES

| Tipo | Q | Ec |
|---|---|---|
| Elástica | conserva | conserva |
| Inelástica | conserva | diminui |
| Perfeitamente inelástica (grudam) | conserva | maior perda |

## RECUO

Começam parados: $Q = 0$ → saem em sentidos opostos ($m_A v_A = - m_B v_B$).

## EXEMPLO

Caminhão 4 000 kg a 10 m/s + carro parado 1 000 kg, grudam: $v = 8{,}0$ m/s; Ec: 200 kJ → 160 kJ.
"""
RODAPE = "Cabe em um quadro. Desenhe antes e depois com setas de velocidade."
