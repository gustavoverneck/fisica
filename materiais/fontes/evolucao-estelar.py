"""
Fonte dos materiais de "evolucao-estelar".
Gere os PDFs com:  python3 ferramentas/gerar_materiais.py materiais/fontes/evolucao-estelar.py
"""
SLUG = "evolucao-estelar"
SERIE = "2-serie"
TEMA = "Evolução estelar"
CODIGOS = "EM13CNT201FIS/ES · EM13CNT209 · EM13CNT301FISc/ES (2ª série · Integral e Técnico · 1º tri)"

Q = [
 ("Uma estrela nasce quando:",
  ["um planeta esquenta muito.", "uma nuvem de gás e poeira se contrai pela gravidade e o centro inicia a fusão do hidrogênio.", "um buraco negro explode.", "a Lua se afasta da Terra.", "um cometa se choca com o Sol."],
  "B", "Gravidade contrai a nuvem; a fusão nuclear acende a estrela."),
 ("Durante a sequência principal, a estrela mantém o tamanho porque:",
  ["não tem gravidade.", "a pressão do gás quente equilibra a gravidade.", "gira muito rápido.", "está vazia por dentro.", "o Sol a segura."],
  "B", "Equilíbrio entre gravidade (para dentro) e pressão (para fora)."),
 ("Um corpo com menos de 0,08 massa solar, que nunca chega a fundir hidrogênio de forma estável, é:",
  ["uma anã branca.", "uma anã marrom.", "uma gigante vermelha.", "uma estrela de nêutrons.", "uma supernova."],
  "B", "Anã marrom: a \"estrela que não acendeu\"."),
 ("Comparando uma estrela de 10 massas solares com o Sol, a de 10 massas solares é:",
  ["mais fria e vive mais.", "mais quente, mais brilhante e vive menos.", "igual ao Sol.", "mais fria e mais brilhante.", "menos brilhante e vive mais."],
  "B", "Mais massa: gasta o combustível muito mais rápido."),
 ("O destino final do Sol deve ser:",
  ["buraco negro.", "estrela de nêutrons.", "anã branca.", "supernova.", "anã marrom."],
  "C", "Estrelas de até cerca de 8 massas solares terminam como anãs brancas."),
 ("Uma supernova acontece:",
  ["no fim da vida de estrelas com mais de cerca de 8 massas solares.", "no nascimento de todas as estrelas.", "quando a Lua cobre o Sol.", "em estrelas como o Sol, todos os anos.", "quando uma anã marrom acende."],
  "A", "O núcleo de ferro desaba e a estrela explode."),
 ("Ainda não existe nenhuma anã negra porque:",
  ["elas são invisíveis.", "o Universo (13,8 bilhões de anos) é jovem demais para uma anã branca esfriar tanto.", "elas viram buracos negros.", "elas explodem logo.", "só existem em outras galáxias."],
  "B", "O resfriamento leva mais tempo que a idade atual do Universo."),
 ("Use a estimativa $t \\approx 10^{10}$ anos $\\times (M/M_\\odot)^{-2,5}$.\n\na) Quanto tempo uma estrela de 4 massas solares fica na sequência principal?\n\nb) Compare com o Sol.",
  None, None,
  "a) $4^{-2,5} = 1/32$; $t \\approx 10^{10}/32 \\approx 3{,}1 \\times 10^8$ anos (cerca de 310 milhões de anos).\n\nb) O Sol fica cerca de 10 bilhões de anos: 32 vezes mais.\n\n**Critérios:** a) 60%; b) 40%."),
 ("Uma estrela de nêutrons tem massa $2{,}8 \\times 10^{30}$ kg e raio de 10 km. Calcule sua densidade ($V = \\frac{4}{3}\\pi R^3$) e compare com a da água (1 000 kg/m³).",
  None, None,
  "$V = \\frac{4}{3}\\pi (10^4)^3 \\approx 4{,}2 \\times 10^{12}$ m³; $d = 2{,}8 \\times 10^{30}/4{,}2 \\times 10^{12} \\approx 6{,}7 \\times 10^{17}$ kg/m³, cerca de $10^{14}$ vezes a da água.\n\n**Critérios:** volume (30%); densidade (50%); comparação (20%)."),
 ("Explique a frase \"somos feitos de restos de estrelas\".",
  None, None,
  "Elementos como carbono, oxigênio e ferro são produzidos por fusão dentro das estrelas; os mais pesados que o ferro surgem em supernovas e colisões de estrelas de nêutrons. Esse material é espalhado no espaço, forma novas nuvens e delas nasceram o Sol, a Terra e os seres vivos.\n\n**Critérios:** fusão produz elementos (40%); espalhamento (30%); formação do Sistema Solar e da vida (30%)."),
]

QUADRO = r"""
**Nascimento:** nuvem de gás e poeira → gravidade contrai → **protoestrela** → fusão H → He: **estrela**.
Menos de 0,08 massa solar: **anã marrom** (não acende).

**Equilíbrio:** gravidade (para dentro) × pressão do gás quente (para fora).

**Sequência principal:** fase mais longa. Mais massa → mais quente, mais brilhante, **vida mais curta**.

$t \approx 10^{10}\ \text{anos} \times (M/M_\odot)^{-2,5}$ (Sol: cerca de 10 bilhões de anos; já tem 4,6 bilhões)

**Dois caminhos:**

- até 8 M☉: gigante vermelha → nebulosa planetária → **anã branca** → anã negra (futuro)
- mais de 8 M☉: supergigante → **supernova** → estrela de nêutrons ou buraco negro

**Elementos químicos:** até o ferro, fusão nas estrelas; mais pesados, supernovas e colisões de estrelas de nêutrons.

**Exemplo:** estrela de 4 M☉ → $t \approx 10^{10}/32 \approx 310$ milhões de anos.
"""
RODAPE = "Cabe em um quadro. Desenhe o esquema dos dois caminhos."
