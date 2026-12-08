"""
Figuras SVG da 2ª série (Termologia, Termodinâmica, Modelos planetários), no estilo do site.
Diagramas com contorno #111; pessoas no estilo Memphis-pôster (ferramentas/figuras.py).
Cores: quente #ff4f3a, frio #2d5bff, energia #ffd23f.
"""
from figuras import *
import math

Q, F = '#ff4f3a', '#2d5bff'   # quente, frio
FIG = {}


def termometro(x, y, nivel, cor=Q, alt=90):
    return (f'<rect x="{x - 7}" y="{y}" width="14" height="{alt}" rx="7" fill="#fff" stroke="#111" stroke-width="3"/>'
            f'<rect x="{x - 3}" y="{y + alt - nivel}" width="6" height="{nivel}" fill="{cor}"/>'
            f'<circle cx="{x}" cy="{y + alt + 8}" r="11" fill="{cor}" stroke="#111" stroke-width="3"/>')


def particulas(x, y, w, h, n, cor, desordem=0.0, seed=1, r=6):
    import random
    rnd = random.Random(seed)
    out = ''
    cols = max(1, int((n * w / h) ** .5))
    lin = max(1, (n + cols - 1) // cols)
    k = 0
    for i in range(lin):
        for j in range(cols):
            if k >= n:
                break
            px = x + (j + .5) * w / cols + rnd.uniform(-1, 1) * desordem * w / cols
            py = y + (i + .5) * h / lin + rnd.uniform(-1, 1) * desordem * h / lin
            out += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{r}" fill="{cor}" stroke="#111" stroke-width="2"/>'
            k += 1
    return out


# ---------- Temperatura e escalas ----------
FIG['metal_madeira'] = svg('0 0 300 190', 'Mão sobre um banco com parte de metal e parte de madeira, tudo à mesma temperatura da sala',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#dfefff" stroke="#111" stroke-width="4"/>'
    + forma('M30 110h120v22H30z', '#c9b79c') + '<path d="M44 116h90M44 124h70" stroke="#8a5a2b" stroke-width="2.5"/>'
    + forma('M150 110h120v22H150z', '#ccc') + '<path d="M160 114l20 14M200 114l20 14" stroke="#fff" stroke-width="3"/>'
    + '<path d="M50 132v40M250 132v40M150 132v40" stroke="#111" stroke-width="6"/>'
    + membro('M70 50 C80 74 86 90 90 104', PELES[2], 12) + membro('M230 50 C220 74 214 90 210 104', PELES[2], 12)
    + txt(90, 34, 'madeira', tam=13, anc='middle') + txt(210, 34, 'metal', tam=13, anc='middle')
    + termometro(150, 20, 40, '#ffd23f', 56) + txt(172, 70, '25 °C', tam=12, anc='start'))

FIG['copo_piscina'] = svg('0 0 300 170', 'Um copo e uma piscina com água à mesma temperatura: a piscina tem muito mais energia interna',
    forma('M30 60h50l-6 80H36z', '#bfe3ff') + '<path d="M33 84h44" stroke="#2d5bff" stroke-width="3"/>'
    + forma('M110 90h180v60H110z', '#bfe3ff') + '<path d="M110 100h180" stroke="#2d5bff" stroke-width="3"/>'
    + termometro(56, 6, 30, '#ffd23f', 40) + termometro(140, 28, 30, '#ffd23f', 40)
    + txt(56, 160, 'copo', tam=12, anc='middle') + txt(200, 166, 'piscina', tam=12, anc='middle')
    + txt(220, 14, 'mesma temperatura', tam=13, anc='middle'))

FIG['equilibrio'] = svg('0 0 300 150', 'Bloco quente e bloco frio em contato: energia passa do quente para o frio até as temperaturas se igualarem',
    bloco(40, 40, 90, 70, Q) + bloco(170, 40, 90, 70, F) + seta(110, 75, 190, 75, AM, 7)
    + txt(85, 132, 'quente', Q, 14, anc='middle') + txt(215, 132, 'frio', F, 14, anc='middle') + txt(150, 30, 'energia', '#b38f00', 13, anc='middle'))

FIG['tres_escalas'] = svg('0 0 300 190', 'O mesmo estado lido em três termômetros: 100 °C, 212 °F e 373 K',
    ''.join(termometro(x, 20, 100, Q, 120) for x in (60, 150, 240))
    + ''.join(f'<path d="M{x - 7} 40h-10M{x - 7} 120h-10" stroke="#111" stroke-width="3"/>' for x in (60, 150, 240))
    + txt(40, 44, '100', tam=12, anc='end') + txt(40, 124, '0', tam=12, anc='end')
    + txt(130, 44, '212', tam=12, anc='end') + txt(130, 124, '32', tam=12, anc='end')
    + txt(220, 44, '373', tam=12, anc='end') + txt(220, 124, '273', tam=12, anc='end')
    + txt(60, 180, '°C', tam=15, anc='middle') + txt(150, 180, '°F', tam=15, anc='middle') + txt(240, 180, 'K', tam=15, anc='middle')
    + '<path d="M10 40H290M10 120H290" stroke="#999" stroke-width="1.5" stroke-dasharray="5 5"/>')

# ---------- Dilatação ----------
FIG['trilho_folga'] = svg('0 0 300 140', 'Trilhos com uma folga entre as barras: no calor eles se dilatam e a folga diminui',
    '<rect x="2" y="2" width="296" height="136" rx="16" fill="#fff2b8" stroke="#111" stroke-width="4"/>'
    + '<circle cx="262" cy="34" r="16" fill="#ffd23f" stroke="#111" stroke-width="3"/>'
    + ''.join(f'<rect x="{x}" y="96" width="14" height="30" fill="#8a5a2b" stroke="#111" stroke-width="2"/>' for x in range(20, 290, 40))
    + forma('M10 84h132v12H10z', '#999') + forma('M152 84h138v12H152z', '#999')
    + seta(147, 62, 147, 80, '#111', 3) + txt(147, 56, 'folga', tam=12, anc='middle'))

FIG['chapa_furo'] = svg('0 0 300 150', 'Chapa com furo antes e depois de aquecer: a chapa e o furo aumentam juntos',
    '<path d="M20 30h100v90H20z" fill="#ccc" stroke="#111" stroke-width="3.5"/><circle cx="70" cy="75" r="20" fill="#fff8e6" stroke="#111" stroke-width="3"/>'
    + '<path d="M170 22h116v106H170z" fill="#ffb3a8" stroke="#111" stroke-width="3.5"/><circle cx="228" cy="75" r="24" fill="#fff8e6" stroke="#111" stroke-width="3"/>'
    + seta(126, 75, 162, 75, Q, 5) + txt(70, 142, 'fria', F, 13, anc='middle') + txt(228, 146, 'aquecida', Q, 13, anc='middle'))

FIG['lago_4c'] = svg('0 0 300 170', 'Lago no inverno: gelo na superfície e água a 4 °C no fundo, onde os peixes ficam',
    '<path d="M10 40H290V150a14 14 0 0 1-14 14H24a14 14 0 0 1-14-14z" fill="#bfe3ff" stroke="#111" stroke-width="4"/>'
    + forma('M10 40H290v16H10z', '#fff') + '<path d="M10 120H290V150a14 14 0 0 1-14 14H24a14 14 0 0 1-14-14z" fill="#2d5bff" opacity=".45"/>'
    + txt(150, 34, 'gelo: 0 °C', tam=13, anc='middle') + txt(260, 84, '1 a 3 °C', F, 12, anc='end') + txt(260, 146, '4 °C', '#fff', 14, anc='end')
    + forma('M60 140c14-10 30-10 40 0-10 10-26 10-40 0zM100 140l12-8v16z', AM) + forma('M150 132c10-8 22-8 30 0-8 8-20 8-30 0zM180 132l10-6v12z', '#ff4f3a'))

# ---------- Propagação de calor ----------
FIG['garrafa'] = svg('0 0 200 220', 'Corte de uma garrafa térmica: paredes duplas com vácuo, superfícies espelhadas e tampa',
    forma('M60 40h80v160q0 12-12 12H72q-12 0-12-12z', '#ccc') + forma('M72 52h56v144H72z', '#fff8e6')
    + '<path d="M66 46h68v158H66z" fill="none" stroke="#999" stroke-width="3" stroke-dasharray="5 5"/>'
    + forma('M74 60h52v134H74z', Q) + forma('M64 18h72v24H64z', '#555')
    + seta(192, 124, 146, 124, '#111', 3) + txt(196, 114, 'vácuo', tam=12, anc='end')
    + seta(192, 164, 136, 164, '#111', 3) + txt(196, 154, 'espelho', tam=12, anc='end')
    + txt(100, 14, 'tampa', tam=12, anc='middle'))

FIG['tres_mecanismos'] = svg('0 0 300 200', 'Panela no fogo: condução pelo cabo, convecção na água e radiação do fogo',
    '<rect x="2" y="2" width="296" height="196" rx="18" fill="#fff8e6" stroke="#111" stroke-width="4"/>'
    + forma('M70 80h120v70q0 14-14 14H84q-14 0-14-14z', '#999') + forma('M78 92h104v56H78z', '#bfe3ff')
    + '<path d="M100 140 q-14 -22 0 -40 M100 100 q20 -6 40 0 M140 100 q14 18 0 40 M140 140 q-20 6 -40 0" fill="none" stroke="#2d5bff" stroke-width="3.5"/>'
    + '<path d="M190 96h70" stroke="#111" stroke-width="10" stroke-linecap="round"/><path d="M190 96h70" stroke="#ff4f3a" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 10"/>'
    + forma('M100 196c-10-12 0-24 6-30 2 10 10 12 8 22 8-6 6-16 4-22 14 10 16 22 8 30z', '#ff4f3a') + forma('M140 196c-8-10 0-20 6-26 2 8 10 10 6 18z', '#ffd23f')
    + '<path d="M60 176l-22 -10M60 186h-26M200 176l22 -10" stroke="#ffd23f" stroke-width="4" stroke-linecap="round"/>'
    + txt(226, 82, 'condução', tam=12, anc='middle') + txt(130, 74, 'convecção', F, 12, anc='middle') + txt(38, 158, 'radiação', '#b38f00', 12, anc='middle'))

FIG['conveccao_sala'] = svg('0 0 300 180', 'Sala com aquecedor no chão: o ar quente sobe, esfria no alto e desce do outro lado',
    '<rect x="10" y="10" width="280" height="160" fill="#fff" stroke="#111" stroke-width="4"/>'
    + forma('M30 140h50v30H30z', '#ff4f3a') + '<path d="M36 148h38M36 156h38" stroke="#111" stroke-width="2"/>'
    + '<path d="M55 130 C50 60 120 30 200 34 C260 40 270 90 262 140 C240 160 140 162 90 150" fill="none" stroke="#ff4f3a" stroke-width="4" stroke-dasharray="9 6"/>'
    + seta(250, 120, 258, 142, F, 4) + seta(60, 100, 58, 76, Q, 4) + txt(150, 60, 'ar quente sobe', Q, 12, anc='middle') + txt(190, 140, 'ar frio desce', F, 12, anc='middle'))

# ---------- Calor sensível ----------
FIG['areia_agua'] = svg('0 0 300 190', 'Praia ao meio-dia: a areia está muito quente e a água do mar mais fresca, com o mesmo sol',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#dfefff" stroke="#111" stroke-width="4"/>'
    + '<circle cx="150" cy="36" r="20" fill="#ffd23f" stroke="#111" stroke-width="3.5"/>'
    + '<path d="M2 120H150V188H18a16 16 0 0 1-16-16z" fill="#ffd23f" stroke="#111" stroke-width="3.5"/>'
    + '<path d="M150 120H298V172a16 16 0 0 1-16 16H150z" fill="#2d5bff" stroke="#111" stroke-width="3.5"/>'
    + '<path d="M170 140q10-6 20 0t20 0M220 160q10-6 20 0t20 0" stroke="#fff" stroke-width="3" fill="none"/>'
    + pessoa(70, 122, PELES[3], VM, AZ, 'crespo', braco_e=(-26, -30), braco_d=(26, -30), passo=18, esc=.7)
    + txt(40, 176, 'areia: quente!', Q, 13) + txt(224, 112, 'água: fresca', F, 13, anc='middle'))

FIG['duas_panelas'] = svg('0 0 300 150', 'Mesma chama, duas panelas: uma com pouca água esquenta rápido, outra com muita água esquenta devagar',
    forma('M30 50h90v60q0 10-10 10H40q-10 0-10-10z', '#999') + forma('M38 92h74v22H38z', '#bfe3ff')
    + forma('M180 40h100v70q0 10-10 10h-80q-10 0-10-10z', '#999') + forma('M188 56h84v58h-84z', '#bfe3ff')
    + forma('M60 146c-6-8 0-16 4-20 2 6 8 8 6 14 6-4 4-10 2-14 10 6 10 14 6 20z', Q) + forma('M220 146c-6-8 0-16 4-20 2 6 8 8 6 14 6-4 4-10 2-14 10 6 10 14 6 20z', Q)
    + txt(75, 36, 'pouca água', tam=12, anc='middle') + txt(230, 30, 'muita água', tam=12, anc='middle'))

FIG['mistura'] = svg('0 0 300 150', 'Água quente e água fria misturadas num recipiente: a temperatura final fica entre as duas',
    forma('M20 40h60l-6 70H26z', '#ffb3a8') + forma('M100 40h60l-6 70h-48z', '#bfe3ff') + seta(170, 75, 200, 75, '#111', 4)
    + forma('M210 30h80l-8 90h-64z', '#d9c7f2')
    + txt(50, 130, 'quente', Q, 12, anc='middle') + txt(130, 130, 'fria', F, 12, anc='middle') + txt(250, 138, 'entre as duas', tam=12, anc='middle'))

# ---------- Calor latente ----------
FIG['gelo_patamar'] = svg('0 0 300 170', 'Gelo derretendo na panela: recebe energia, mas o termômetro fica em 0 °C',
    forma('M60 70h140v70q0 12-12 12H72q-12 0-12-12z', '#999') + forma('M68 100h124v42H68z', '#bfe3ff')
    + forma('M86 90h26v24H86z', '#fff') + forma('M122 94h24v22h-24z', '#fff') + forma('M154 88h22v24h-22z', '#fff')
    + termometro(232, 30, 40, F, 80) + txt(256, 76, '0 °C', F, 14)
    + forma('M110 166c-8-10 0-20 6-26 2 8 10 10 6 18 6-4 4-12 2-16 12 8 12 18 6 24z', Q) + forma('M150 166c-8-10 0-20 6-26 2 8 10 10 6 18z', AM))

FIG['estados'] = svg('0 0 300 130', 'Partículas no sólido, no líquido e no gás: cada vez mais livres e afastadas',
    '<rect x="10" y="20" width="80" height="80" fill="#fff" stroke="#111" stroke-width="3"/>' + particulas(14, 24, 72, 72, 16, '#9fd4ff', 0, 1, 7)
    + '<rect x="110" y="20" width="80" height="80" fill="#fff" stroke="#111" stroke-width="3"/>' + particulas(114, 44, 72, 52, 14, '#9fd4ff', .5, 2, 7)
    + '<rect x="210" y="20" width="80" height="80" fill="#fff" stroke="#111" stroke-width="3"/>' + particulas(220, 30, 60, 60, 6, '#9fd4ff', .5, 3, 7)
    + txt(50, 120, 'sólido', tam=13, anc='middle') + txt(150, 120, 'líquido', tam=13, anc='middle') + txt(250, 120, 'gás', tam=13, anc='middle'))

FIG['pressao_ebulicao'] = svg('0 0 300 170', 'Na montanha a água ferve abaixo de 100 °C; na panela de pressão, acima',
    forma('M10 160l80-130 80 130z', '#c9b79c') + forma('M70 62l20-32 20 32-10-6-10 8-10-8z', '#fff')
    + forma('M74 118h32v20H74z', '#999') + '<path d="M80 114q4-8 0-14M92 114q4-8 0-14" stroke="#999" stroke-width="2.5" fill="none"/>'
    + txt(90, 154, '≈ 90 °C', '#fff', 12, anc='middle')
    + forma('M200 90h80v60q0 10-10 10h-60q-10 0-10-10z', '#999') + forma('M196 80h88v12h-88z', '#555') + forma('M234 64h12v16h-12z', '#ff4f3a')
    + txt(240, 126, '≈ 120 °C', '#fff', 12, anc='middle') + txt(240, 50, 'panela de pressão', tam=11, anc='middle'))

FIG['evaporar_ferver'] = svg('0 0 300 160', 'Roupa secando no varal (evaporação, a qualquer temperatura) e água fervendo na panela (bolhas por dentro)',
    '<path d="M20 40H140" stroke="#111" stroke-width="3"/>' + forma('M36 40h34v50H36z', '#ff4f3a') + forma('M86 40h40v40H86z', '#9fd4ff')
    + '<path d="M50 100q-4-8 0-14M100 92q-4-8 0-14" stroke="#2d5bff" stroke-width="2.5" fill="none"/>'
    + forma('M180 70h100v60q0 10-10 10h-80q-10 0-10-10z', '#999') + forma('M188 84h84v48h-84z', '#bfe3ff')
    + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#2d5bff" stroke-width="2"/>' for x, y, r in [(204, 120, 5), (226, 106, 6), (248, 122, 4), (260, 98, 5), (214, 94, 4)])
    + txt(80, 140, 'evaporar', tam=13, anc='middle') + txt(230, 156, 'ferver', tam=13, anc='middle'))

# ---------- Gases ----------
FIG['balao_sol'] = svg('0 0 300 170', 'Balão de festa ao sol e o mesmo balão no freezer: aquecido, o ar dentro ocupa mais volume',
    '<circle cx="34" cy="34" r="16" fill="#ffd23f" stroke="#111" stroke-width="3"/>'
    + forma('M90 100c-30 0-40-30-40-46 0-24 20-40 40-40s40 16 40 40c0 16-10 46-40 46z', '#ff4f3a') + '<path d="M90 100v50" stroke="#111" stroke-width="2"/>'
    + forma('M190 40h96v120h-96z', '#dfefff') + forma('M238 118c-20 0-26-18-26-28 0-14 12-24 26-24s26 10 26 24c0 10-6 28-26 28z', '#ff4f3a')
    + txt(90, 166, 'ao sol', Q, 13, anc='middle') + txt(238, 34, 'no freezer', F, 13, anc='middle'))

FIG['pistao'] = svg('0 0 240 200', 'Cilindro com pistão: o gás tem pressão p, volume V, temperatura T e quantidade n',
    '<path d="M40 30V180H200V30" fill="none" stroke="#111" stroke-width="5"/>'
    + forma('M44 70h152v16H44z', '#555') + '<path d="M120 70V20" stroke="#111" stroke-width="6"/>' + forma('M100 12h40v10h-40z', '#555')
    + particulas(50, 92, 140, 84, 12, '#9fd4ff', .6, 4, 6)
    + txt(120, 196, 'p, V, T e n', tam=14, anc='middle'))

FIG['pressao_choques'] = svg('0 0 260 170', 'Partículas do gás batem nas paredes do recipiente: os choques produzem a pressão',
    '<rect x="20" y="20" width="160" height="130" fill="#fff" stroke="#111" stroke-width="5"/>'
    + particulas(26, 26, 148, 118, 10, '#9fd4ff', .7, 6, 7)
    + seta(150, 60, 176, 52, VM, 3) + seta(60, 120, 26, 136, VM, 3) + seta(120, 40, 132, 24, VM, 3)
    + '<path d="M180 52l10-6M180 60l12 0M180 68l10 6" stroke="#111" stroke-width="2.5"/>' + txt(220, 64, 'choque', tam=12, anc='middle'))

FIG['tres_caminhos'] = svg('0 0 300 150', 'Três transformações: isotérmica (T constante), isobárica (p constante) e isocórica (V constante)',
    ''.join(
        f'<path d="M{x} 30V120H{x + 70}V30" fill="none" stroke="#111" stroke-width="4"/>' + forma(f'M{x + 4} {y}h62v10h-62z', '#555')
        + particulas(x + 6, y + 14, 58, 120 - y - 18, 6, '#9fd4ff', .5, x, 5) + txt(x + 35, 142, rot, tam=12, anc='middle')
        for x, y, rot in [(10, 70, 'T constante'), (115, 52, 'p constante'), (220, 64, 'V constante')])
    )

# ---------- Termodinâmica ----------
FIG['gas_q_w'] = svg('0 0 260 200', 'Gás num cilindro recebe calor Q por baixo e empurra o pistão, realizando trabalho W',
    '<path d="M50 30V160H200V30" fill="none" stroke="#111" stroke-width="5"/>' + forma('M54 66h142v14H54z', '#555')
    + particulas(58, 86, 134, 70, 10, '#ffb3a8', .6, 9, 6)
    + seta(125, 196, 125, 166, Q, 6) + txt(140, 194, 'Q', Q, 16) + seta(125, 60, 125, 18, '#111', 5) + txt(140, 30, 'W', tam=16))

FIG['primeira_lei'] = svg('0 0 300 150', 'Primeira lei: o calor que entra vira trabalho que sai mais aumento da energia interna',
    forma('M110 40h80v70h-80z', '#ffd23f') + txt(150, 80, 'ΔU', tam=18, anc='middle')
    + seta(20, 75, 106, 75, Q, 7) + txt(54, 64, 'Q', Q, 16, anc='middle') + seta(194, 75, 280, 75, '#111', 7) + txt(238, 64, 'W', tam=16, anc='middle')
    + txt(150, 140, 'Q = W + ΔU', tam=16, anc='middle'))

FIG['maquina'] = svg('0 0 240 220', 'Máquina térmica: recebe calor da fonte quente, realiza trabalho e rejeita calor para a fonte fria',
    forma('M40 10h160v36H40z', Q) + txt(120, 34, 'fonte quente', '#fff', 13, anc='middle')
    + '<circle cx="120" cy="110" r="28" fill="#ccc" stroke="#111" stroke-width="4"/>' + txt(120, 116, 'máq.', tam=13, anc='middle')
    + forma('M40 174h160v36H40z', F) + txt(120, 198, 'fonte fria', '#fff', 13, anc='middle')
    + '<path d="M120 46v30" stroke="#111" stroke-width="10"/><path d="M120 138v24" stroke="#111" stroke-width="6"/>' + seta(120, 146, 120, 172, '#111', 6) + seta(120, 50, 120, 82, '#111', 10)
    + seta(148, 110, 220, 110, '#111', 7) + txt(30, 70, 'Q quente', Q, 12) + txt(30, 160, 'Q fria', F, 12) + txt(222, 100, 'W', tam=16, anc='end'))

FIG['geladeira'] = svg('0 0 240 220', 'Refrigerador: com trabalho W, retira calor de dentro (frio) e joga calor maior para a cozinha (quente)',
    forma('M40 10h160v36H40z', Q) + txt(120, 34, 'cozinha', '#fff', 13, anc='middle')
    + '<circle cx="120" cy="110" r="28" fill="#ccc" stroke="#111" stroke-width="4"/>' + txt(120, 116, 'refrig.', tam=12, anc='middle')
    + forma('M40 174h160v36H40z', F) + txt(120, 198, 'interior', '#fff', 13, anc='middle')
    + seta(120, 172, 120, 140, '#111', 6) + seta(120, 82, 120, 50, '#111', 10)
    + seta(220, 110, 150, 110, '#111', 7) + txt(30, 70, 'Q quente', Q, 12) + txt(30, 160, 'Q fria', F, 12) + txt(222, 100, 'W', tam=16, anc='end'))

FIG['entropia'] = svg('0 0 300 140', 'Calor Q passa do corpo quente para o frio: o quente perde Q/Tq de entropia e o frio ganha Q/Tf, que é maior',
    bloco(20, 30, 90, 70, Q) + bloco(190, 30, 90, 70, F) + seta(116, 65, 184, 65, AM, 7) + txt(150, 54, 'Q', '#b38f00', 15, anc='middle')
    + txt(65, 124, '− Q/T quente', Q, 13, anc='middle') + txt(235, 124, '+ Q/T fria', F, 13, anc='middle'))

# ---------- Modelos planetários ----------
FIG['tres_modelos'] = svg('0 0 300 130', 'Três modelos: geocêntrico (Terra no centro), heliocêntrico (Sol no centro) e o de Tycho (Sol gira em torno da Terra e os planetas em torno do Sol)',
    ''.join(f'<circle cx="{cx}" cy="60" r="{r}" fill="none" stroke="#999" stroke-width="2"/>' for cx, r in [(50, 22), (50, 40), (150, 22), (150, 40)])
    + '<circle cx="50" cy="60" r="8" fill="#2d5bff" stroke="#111" stroke-width="2.5"/><circle cx="50" cy="20" r="7" fill="#ffd23f" stroke="#111" stroke-width="2.5"/><circle cx="72" cy="60" r="4" fill="#ff4f3a"/>'
    + '<circle cx="150" cy="60" r="9" fill="#ffd23f" stroke="#111" stroke-width="2.5"/><circle cx="150" cy="20" r="6" fill="#2d5bff" stroke="#111" stroke-width="2.5"/><circle cx="172" cy="60" r="4" fill="#ff4f3a"/>'
    + '<circle cx="250" cy="60" r="34" fill="none" stroke="#999" stroke-width="2"/><circle cx="250" cy="60" r="7" fill="#2d5bff" stroke="#111" stroke-width="2.5"/>'
    + '<circle cx="250" cy="26" r="8" fill="#ffd23f" stroke="#111" stroke-width="2.5"/><circle cx="250" cy="26" r="16" fill="none" stroke="#ff4f3a" stroke-width="2"/>'
    + txt(50, 120, 'Terra no centro', tam=11, anc='middle') + txt(150, 120, 'Sol no centro', tam=11, anc='middle') + txt(250, 120, 'modelo de Tycho', tam=11, anc='middle'))

FIG['telescopio_jupiter'] = svg('0 0 300 150', 'Telescópio apontado para Júpiter e suas luas, e as fases de Vênus',
    '<rect x="2" y="2" width="296" height="146" rx="16" fill="#1b1f3b" stroke="#111" stroke-width="4"/>'
    + forma('M30 120l70-50 8 12-70 50z', '#fff') + '<path d="M60 112l-10 30M60 112l14 30" stroke="#ddd" stroke-width="3"/>'
    + '<circle cx="180" cy="50" r="14" fill="#e0ac69" stroke="#111" stroke-width="2.5"/>' + bolinhas([(150, 50, 3), (206, 50, 3), (220, 50, 3), (232, 50, 3)], '#fff')
    + ''.join(f'<circle cx="{x}" cy="112" r="10" fill="#1b1f3b" stroke="#fff" stroke-width="2"/>' for x in (150, 186, 222, 258))
    + '<path d="M150 102a10 10 0 0 1 0 20z" fill="#fff"/><circle cx="186" cy="112" r="10" fill="none"/><path d="M186 102a10 10 0 0 1 0 20a5 10 0 0 0 0-20z" fill="#fff"/>'
    + '<circle cx="222" cy="112" r="10" fill="#fff"/><path d="M258 102a10 10 0 0 0 0 20a5 10 0 0 1 0-20z" fill="#fff"/>'
    + txt(190, 30, 'Júpiter e luas', '#fff', 12, anc='middle') + txt(204, 140, 'fases de Vênus', '#fff', 12, anc='middle'))

FIG['expansao_livre'] = svg('0 0 300 140', 'Expansão livre: gás num lado da caixa isolada, divisória retirada, gás ocupa os dois lados sem trocar calor nem realizar trabalho',
    '<rect x="10" y="20" width="120" height="90" fill="#fff" stroke="#111" stroke-width="5"/><path d="M70 20v90" stroke="#111" stroke-width="5"/>'
    + particulas(14, 24, 52, 82, 10, '#ffb3a8', .3, 11, 5)
    + seta(140, 65, 166, 65, '#111', 4)
    + '<rect x="172" y="20" width="120" height="90" fill="#fff" stroke="#111" stroke-width="5"/><path d="M232 20v14M232 96v14" stroke="#111" stroke-width="5"/>'
    + particulas(176, 24, 112, 82, 10, '#ffb3a8', .6, 12, 5)
    + txt(70, 132, 'antes', tam=12, anc='middle') + txt(232, 132, 'depois: Q = 0, W = 0', tam=12, anc='middle'))

# ---------- Gravitação ----------
FIG['roda_gigante'] = svg('0 0 260 220', 'Roda-gigante com uma cabine na borda e outra perto do centro, dando uma volta no mesmo tempo',
    '<rect x="2" y="2" width="256" height="216" rx="18" fill="#dfefff" stroke="#111" stroke-width="4"/>'
    + '<path d="M2 196H258" stroke="#111" stroke-width="4"/><path d="M130 100L90 196M130 100L170 196" stroke="#111" stroke-width="5"/>'
    + '<circle cx="130" cy="100" r="80" fill="none" stroke="#111" stroke-width="4"/><circle cx="130" cy="100" r="36" fill="none" stroke="#999" stroke-width="3" stroke-dasharray="6 5"/>'
    + ''.join(f'<path d="M130 100L{130 + 80 * math.cos(a):.0f} {100 + 80 * math.sin(a):.0f}" stroke="#999" stroke-width="2"/>' for a in [i * math.pi / 4 for i in range(8)])
    + forma('M196 52h26v20h-26z', VM) + forma('M150 84h22v16h-22z', AZ) + '<circle cx="130" cy="100" r="7" fill="#111"/>'
    + txt(209, 44, 'borda', VM, 12, anc='middle') + txt(161, 116, 'perto', AZ, 11, anc='middle'))

FIG['quem_faz_fcp'] = svg('0 0 320 130', 'Quem faz o papel de força centrípeta: o atrito na curva, o fio na pedra e a gravidade na Lua',
    '<path d="M20 110 A70 70 0 0 1 90 40" fill="none" stroke="#555" stroke-width="16"/>' + carro(66, 58, AM, .7) + seta(80, 70, 52, 96, PR, 4) + txt(56, 124, 'atrito', tam=12, anc='middle')
    + '<circle cx="160" cy="70" r="34" fill="none" stroke="#999" stroke-width="2" stroke-dasharray="5 5"/><circle cx="160" cy="70" r="4" fill="#111"/>'
    + '<path d="M160 70L188 52" stroke="#8a5a2b" stroke-width="3"/><circle cx="188" cy="52" r="7" fill="#999" stroke="#111" stroke-width="2.5"/>' + txt(160, 124, 'tração do fio', tam=12, anc='middle')
    + '<circle cx="262" cy="70" r="40" fill="none" stroke="#999" stroke-width="2" stroke-dasharray="5 5"/><circle cx="262" cy="70" r="13" fill="#2d5bff" stroke="#111" stroke-width="2.5"/>'
    + '<circle cx="296" cy="48" r="7" fill="#ccc" stroke="#111" stroke-width="2.5"/>' + seta(290, 52, 276, 62, PR, 3) + txt(262, 124, 'gravidade', tam=12, anc='middle'))

FIG['orbita_terra'] = svg('0 0 300 150', 'Órbita da Terra quase circular: no início de janeiro a Terra está um pouco mais perto do Sol, e mesmo assim é inverno no hemisfério norte',
    '<ellipse cx="150" cy="75" rx="120" ry="62" fill="none" stroke="#111" stroke-width="2.5" stroke-dasharray="6 5"/>'
    + '<circle cx="152" cy="75" r="16" fill="#ffd23f" stroke="#111" stroke-width="3"/>'
    + '<circle cx="30" cy="75" r="11" fill="#2d5bff" stroke="#111" stroke-width="2.5"/><path d="M24 60L36 90" stroke="#111" stroke-width="2.5"/>'
    + '<circle cx="270" cy="75" r="11" fill="#2d5bff" stroke="#111" stroke-width="2.5"/><path d="M264 60L276 90" stroke="#111" stroke-width="2.5"/>'
    + txt(30, 110, 'janeiro', tam=12, anc='middle') + txt(270, 110, 'julho', tam=12, anc='middle')
    + txt(150, 140, 'o eixo inclinado faz as estações', VM, 12, anc='middle'))

FIG['elipse'] = svg('0 0 300 150', 'Elipse com o Sol num dos focos: o periélio é o ponto mais próximo e o afélio o mais distante',
    '<ellipse cx="150" cy="75" rx="120" ry="58" fill="none" stroke="#111" stroke-width="3"/>'
    + '<circle cx="80" cy="75" r="12" fill="#ffd23f" stroke="#111" stroke-width="3"/><circle cx="220" cy="75" r="4" fill="#999"/>'
    + '<circle cx="30" cy="75" r="6" fill="#2d5bff"/><circle cx="270" cy="75" r="6" fill="#2d5bff"/>'
    + txt(34, 58, 'periélio', AZ, 12, anc='middle') + txt(266, 58, 'afélio', AZ, 12, anc='middle') + txt(80, 112, 'Sol no foco', tam=12, anc='middle') + txt(220, 64, 'outro foco', '#777', 11, anc='middle'))

FIG['observador_marte'] = svg('0 0 300 200', 'Pessoa anota noite após noite a posição de Marte no céu, com um instrumento de medir ângulos',
    '<rect x="2" y="2" width="296" height="196" rx="18" fill="#1b1f3b" stroke="#111" stroke-width="4"/>'
    + bolinhas([(30, 24, 2), (80, 40, 1.6), (200, 22, 2), (250, 50, 1.6), (130, 30, 1.6), (270, 90, 2)], '#fff')
    + ''.join(f'<circle cx="{150 + 26 * i}" cy="{70 - 14 * math.sin(i * .9)}" r="{3 if i < 4 else 6}" fill="#ff4f3a" stroke="#111" stroke-width="1.5"/>' for i in range(5))
    + '<path d="M2 170H298V184a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#2d3561"/>'
    + forma('M190 170l20-46 6 2-18 44z', '#c9b79c') + forma('M196 120a26 26 0 0 1 40 22h-40z', '#ffd23f')
    + pessoa(110, 172, PELES[2], AM, AZ, 'coque', braco_d=(40, -6), esc=1)
    + forma('M142 100h34v26h-34z', '#fff') + '<path d="M148 108h22M148 116h16" stroke="#111" stroke-width="2"/>'
    + folha(260, 172, -60, '#11a36a', .7) + txt(250, 70, 'Marte', '#ff4f3a', 12, anc='middle'))

FIG['estacao'] = svg('0 0 300 200', 'Astronauta flutuando dentro de uma estação espacial em órbita, com a Terra embaixo',
    '<rect x="2" y="2" width="296" height="196" rx="18" fill="#1b1f3b" stroke="#111" stroke-width="4"/>'
    + bolinhas([(30, 24, 2), (120, 18, 1.6), (260, 30, 2), (200, 60, 1.6)], '#fff')
    + '<path d="M2 168 Q150 130 298 168V184a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#2d5bff" stroke="#111" stroke-width="3.5"/>'
    + forma('M40 150 Q90 136 120 150 Q90 160 40 150z', '#7ccf6a')
    + forma('M60 52h180v64H60z', '#ddd') + forma('M20 70h40v28H20zM240 70h40v28h-40z', '#2d5bff') + '<path d="M28 70v28M36 70v28M44 70v28M52 70v28M248 70v28M256 70v28M264 70v28M272 70v28" stroke="#9fd4ff" stroke-width="2"/>'
    + forma('M74 62h152v44H74z', '#fff8e6')
    + '<g transform="rotate(-25 150 84)">' + pessoa(150, 120, PELES[3], '#ff4f3a', AZ, 'crespo', braco_e=(-30, -20), braco_d=(30, -24), passo=20, esc=.42) + '</g>'
    + txt(150, 186, '≈ 400 km de altura', '#fff', 12, anc='middle'))

FIG['duas_massas'] = svg('0 0 300 120', 'Duas massas se atraem com forças iguais e opostas, ao longo da linha que une os centros',
    '<circle cx="60" cy="60" r="34" fill="#9fd4ff" stroke="#111" stroke-width="4"/><circle cx="240" cy="60" r="22" fill="#ffb3a8" stroke="#111" stroke-width="4"/>'
    + seta(94, 60, 150, 60, PR, 5) + seta(218, 60, 162, 60, PR, 5) + txt(60, 66, 'm₁', tam=16, anc='middle') + txt(240, 66, 'm₂', tam=15, anc='middle')
    + '<path d="M60 104H240M60 98v12M240 98v12" stroke="#2d5bff" stroke-width="2.5"/>' + txt(150, 100, 'd', AZ, 15, anc='middle'))

FIG['antena_tv'] = svg('0 0 300 200', 'Casa com antena parabólica apontada sempre para o mesmo ponto do céu, onde está um satélite geoestacionário',
    '<rect x="2" y="2" width="296" height="196" rx="18" fill="#dfefff" stroke="#111" stroke-width="4"/>'
    + bolinhas([(40, 30, 3), (54, 22, 2)]) + '<path d="M2 170H298V184a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#7ccf6a" stroke="#111" stroke-width="3.5"/>'
    + forma('M40 120h90v50H40z', '#ffb3a8') + forma('M30 122l55-40 55 40z', VM) + forma('M74 140h22v30H74z', '#8a5a2b') + forma('M48 132h18v14H48zM104 132h18v14h-18z', '#9fd4ff')
    + forma('M120 92q14-18 30-6l-18 20z', '#fff') + '<path d="M132 98l6 10" stroke="#111" stroke-width="3"/>'
    + '<path d="M146 82L238 34" stroke="#111" stroke-width="2" stroke-dasharray="6 6"/>'
    + forma('M232 24h16v14h-16z', AM) + forma('M216 28h14v6h-14zM250 28h14v6h-14z', '#2d5bff')
    + pessoa(200, 172, PELES[4], '#11a36a', AZ, 'curto', braco_d=(20, -40), esc=.75) + folha(272, 172, -70, '#11a36a', .7)
    + txt(240, 58, 'sempre no mesmo lugar', '#333', 11, 700, 'middle'))

FIG['dois_satelites'] = svg('0 0 300 170', 'Dois satélites de tamanhos diferentes na mesma órbita em volta da Terra',
    '<rect x="2" y="2" width="296" height="166" rx="18" fill="#1b1f3b" stroke="#111" stroke-width="4"/>'
    + bolinhas([(30, 24, 2), (140, 20, 1.6), (270, 40, 2), (200, 30, 1.6)], '#fff')
    + '<circle cx="150" cy="210" r="110" fill="#2d5bff" stroke="#111" stroke-width="4"/>' + forma('M90 130q30-14 60 0q-20 16-60 0z', '#7ccf6a')
    + '<circle cx="150" cy="210" r="160" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="7 6"/>'
    + forma('M60 78h18v14H60z', AM) + forma('M44 82h14v6H44zM80 82h14v6H80z', '#9fd4ff')
    + forma('M210 60h40v28h-40z', AM) + forma('M176 68h32v12h-32zM252 68h32v12h-32z', '#9fd4ff')
    + txt(69, 112, '100 kg', '#fff', 12, anc='middle') + txt(230, 108, '5 000 kg', '#fff', 12, anc='middle'))

FIG['lua_fases_banner'] = svg('0 0 300 190', 'Pessoa observando a Lua crescente no céu da cidade ao entardecer',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#2d3561" stroke="#111" stroke-width="4"/>'
    + bolinhas([(40, 30, 2), (120, 22, 1.6), (250, 40, 2), (190, 60, 1.6)], '#fff')
    + '<circle cx="200" cy="54" r="22" fill="#333"/><path d="M200 32a22 22 0 0 0 0 44a14 22 0 0 1 0-44z" fill="#fff6c8"/>'
    + '<path d="M2 150H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#555"/>'
    + forma('M20 150v-50h34v50z', '#9fd4ff') + forma('M240 150v-70h40v70z', '#ffb3a8') + forma('M60 150v-30h26v30z', '#ffd23f')
    + pessoa(150, 152, PELES[1], VD, AZ, 'longo', braco_d=(30, -40), esc=.85))

FIG['escala_sol'] = svg('0 0 320 110', 'Sistema Solar em escala: se o Sol fosse uma bola de 1 metro, a Terra teria 9 milímetros e estaria a 107 metros',
    '<circle cx="40" cy="55" r="36" fill="#ffd23f" stroke="#111" stroke-width="3"/>' + '<circle cx="290" cy="55" r="2.5" fill="#2d5bff"/>'
    + '<path d="M80 55H284" stroke="#999" stroke-width="2" stroke-dasharray="6 6"/>'
    + txt(40, 104, 'Sol: 1 m', tam=12, anc='middle') + txt(314, 80, 'Terra: 9 mm', AZ, 12, anc='end') + txt(182, 46, '107 m', tam=13, anc='middle'))

FIG['eclipses'] = svg('0 0 210 140', 'Eclipse solar: a Lua entre o Sol e a Terra; eclipse lunar: a Terra entre o Sol e a Lua',
    '<circle cx="20" cy="40" r="16" fill="#ffd23f" stroke="#111" stroke-width="2.5"/><circle cx="110" cy="40" r="5" fill="#ccc" stroke="#111" stroke-width="2"/><circle cx="180" cy="40" r="13" fill="#2d5bff" stroke="#111" stroke-width="2.5"/>'
    + '<path d="M115 36L172 32L172 48L115 44z" fill="#000" opacity=".5"/>' + txt(100, 14, 'eclipse solar (Lua nova)', tam=12, anc='middle')
    + '<circle cx="20" cy="110" r="16" fill="#ffd23f" stroke="#111" stroke-width="2.5"/><circle cx="110" cy="110" r="13" fill="#2d5bff" stroke="#111" stroke-width="2.5"/><circle cx="180" cy="110" r="5" fill="#a33" stroke="#111" stroke-width="2"/>'
    + '<path d="M123 100L190 104L190 116L123 120z" fill="#000" opacity=".5"/>' + txt(100, 86, 'eclipse lunar (Lua cheia)', tam=12, anc='middle'))

FIG['praia_mare'] = svg('0 0 300 190', 'Praia com a maré alta cobrindo a areia e a marca da maré baixa nas pedras',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#dfefff" stroke="#111" stroke-width="4"/>'
    + '<circle cx="60" cy="40" r="14" fill="#ddd" stroke="#111" stroke-width="3"/>'
    + '<path d="M2 120 L298 150V172a16 16 0 0 1-16 16H18a16 16 0 0 1-16-16z" fill="#ffd23f" stroke="#111" stroke-width="3.5"/>'
    + '<path d="M2 104H170L298 120V60H2z" fill="none"/><path d="M2 100 Q80 92 160 102 L298 112 V 2 H2z" fill="none"/>'
    + '<path d="M2 96H298V112L180 118L2 114z" fill="#2d5bff" opacity=".85" stroke="#111" stroke-width="3"/>'
    + forma('M230 116c0-20 30-24 40-8 6 10 0 18-6 20z', '#999') + '<path d="M232 126h34" stroke="#11a36a" stroke-width="4"/>'
    + pessoa(110, 150, PELES[3], VM, AZ, 'curto', braco_d=(26, -26), esc=.7) + txt(250, 160, 'marca da maré', '#11a36a', 11, anc='middle'))

# ---------- Evolução estelar ----------
def _estrela(x, y, r, cor, tr=2.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{cor}" stroke="#111" stroke-width="{tr}"/>'

FIG['ceu_estrelas'] = svg('0 0 300 190', 'Pessoa com telescópio observando estrelas vermelhas, amarelas e azuladas no céu noturno',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#1b1f3b" stroke="#111" stroke-width="4"/>'
    + _estrela(60, 40, 9, '#ff4f3a') + _estrela(150, 30, 6, '#ffd23f') + _estrela(230, 50, 11, '#9fc3ff') + _estrela(110, 75, 4, '#fff') + _estrela(260, 95, 5, '#ff9f43')
    + bolinhas([(30, 90, 1.6), (190, 80, 1.6), (90, 20, 1.4), (275, 25, 1.6)], '#fff')
    + '<path d="M2 150H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#3a6b3f"/>'
    + '<path d="M168 150l14-34l14 34" fill="none" stroke="#111" stroke-width="4"/>'
    + forma('M160 112l52-30l8 12l-52 30z', VM)
    + pessoa(130, 152, PELES[2], AM, AZ, 'crespo', braco_d=(32, -26), esc=.8))

FIG['equilibrio_estrela'] = svg('0 0 220 200', 'Estrela em equilíbrio: a gravidade puxa para dentro e a pressão do gás quente empurra para fora',
    _estrela(110, 100, 56, '#ffd23f', 4) + '<circle cx="110" cy="100" r="18" fill="#ff9f43" stroke="#111" stroke-width="3"/>'
    + txt(110, 105, 'fusão', tam=11, anc='middle')
    + seta(110, 6, 110, 40, PR, 5) + seta(110, 194, 110, 160, PR, 5) + seta(4, 100, 50, 100, PR, 5) + seta(216, 100, 170, 100, PR, 5)
    + seta(140, 72, 158, 52, VM, 5) + seta(80, 128, 62, 148, VM, 5) + seta(140, 128, 158, 148, VM, 5) + seta(80, 72, 62, 52, VM, 5)
    + txt(6, 14, 'gravidade', PR, 13) + txt(214, 190, 'pressão', VM, 13, anc='end'))

def _no(x, y, r, cor, nome, dy=None, trac=False):
    dy = r + 14 if dy is None else dy
    d = ' stroke-dasharray="4 3"' if trac else ''
    linhas = nome.split('|')
    t = ''.join(txt(x, y + dy + 13 * i, l, tam=11, anc='middle') for i, l in enumerate(linhas))
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{cor}" stroke="#111" stroke-width="2.5"{d}/>' + t

def _sf(x1, y1, x2, y2):
    return seta(x1, y1, x2, y2, '#555', 3)

FIG['ciclo_estelar'] = svg('0 0 660 284', 'Ciclo de vida das estrelas: nuvem, protoestrela e dois caminhos conforme a massa',
    _no(34, 140, 24, '#c9b8ff', 'nuvem de|gás e poeira') + _sf(60, 140, 96, 140)
    + _no(116, 140, 14, '#ff9f43', 'proto-|estrela')
    + _sf(116, 124, 116, 58) + _no(116, 38, 9, '#8d5524', '', dy=-16)
    + txt(130, 42, 'anã marrom (menos de 0,08 massa solar)', tam=11)
    + _sf(132, 132, 186, 84) + _sf(132, 148, 186, 196)
    + txt(300, 18, 'ATÉ 8 MASSAS SOLARES (como o Sol)', AZ, 12)
    + _no(205, 72, 13, '#ffd23f', 'estrela tipo|Sol') + _sf(222, 72, 268, 72)
    + _no(300, 72, 28, '#ff4f3a', 'gigante|vermelha', dy=42) + _sf(332, 72, 372, 72)
    + _no(400, 72, 22, '#9fd4ff', 'nebulosa|planetária', trac=True) + _sf(426, 72, 476, 72)
    + _no(490, 72, 7, '#fff', 'anã|branca', dy=22) + _sf(501, 72, 556, 72)
    + _no(572, 72, 7, '#333', 'anã negra|(futuro)', dy=22, trac=True)
    + txt(160, 276, 'MAIS DE 8 MASSAS SOLARES', VM, 12)
    + _no(205, 200, 17, '#9fc3ff', 'estrela|massiva') + _sf(226, 200, 262, 200)
    + _no(300, 200, 34, '#ff4f3a', 'supergigante|vermelha', dy=48) + _sf(338, 200, 372, 200)
    + '<path d="M402 176l7 16l17-6l-9 15l15 10l-18 3l2 18l-14-12l-12 13l-2-18l-17-2l14-11l-9-15l17 6z" fill="#ffd23f" stroke="#111" stroke-width="2.5"/>'
    + txt(402, 250, 'supernova', tam=11, anc='middle')
    + _sf(432, 192, 474, 170) + _sf(432, 214, 474, 232)
    + _no(490, 166, 6, '#9fc3ff', 'estrela de nêutrons', dy=-12) + _no(490, 234, 10, '#000', 'buraco negro', dy=24))

FIG['restos'] = svg('0 0 240 200', 'Comparação de tamanhos: anã branca do tamanho da Terra e estrela de nêutrons do tamanho de uma cidade',
    '<rect x="2" y="2" width="236" height="196" rx="18" fill="#e8f0ff" stroke="#111" stroke-width="4"/>'
    + '<circle cx="60" cy="70" r="34" fill="#2d5bff" stroke="#111" stroke-width="3"/><path d="M40 60q14-14 30-4q-6 14-22 12z" fill="#3fb36b"/>'
    + '<circle cx="170" cy="70" r="34" fill="#fff" stroke="#111" stroke-width="3"/>'
    + txt(60, 124, 'Terra', PR, 13, anc='middle') + txt(170, 124, 'anã branca', PR, 13, anc='middle')
    + txt(115, 74, '≈', '#ffd23f', 26, anc='middle')
    + forma('M24 178v-16h10v-8h12v24zM50 178v-26h12v26zM66 178v-12h14v12z', '#9fd4ff')
    + '<circle cx="170" cy="168" r="6" fill="#9fc3ff" stroke="#111" stroke-width="2"/>'
    + txt(60, 194, 'cidade (~20 km)', PR, 11, anc='middle') + txt(170, 194, 'estrela de nêutrons', PR, 11, anc='middle')
    + txt(115, 172, '≈', '#ffd23f', 22, anc='middle'))

# ---------- Fusão e fissão ----------
def _nuc(x, y, r, cor, rot='', tam=12):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{cor}" stroke="#111" stroke-width="2.5"/>' + (txt(x, y + tam * .36, rot, tam=tam, anc='middle') if rot else '')

def _brilho(x, y, r=14):
    return forma(f'M{x} {y-r}l{r*.25} {r*.6}l{r*.6} {r*.05}l-{r*.5} {r*.35}l{r*.2} {r*.65}l-{r*.55}-{r*.4}l-{r*.55} {r*.4}l{r*.2}-{r*.65}l-{r*.5}-{r*.35}l{r*.6}-{r*.05}z', AM)

FIG['sol_praia'] = svg('0 0 300 190', 'Pessoa na praia sob um Sol forte',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#9fd4ff" stroke="#111" stroke-width="4"/>'
    + '<circle cx="220" cy="55" r="32" fill="#ffd23f" stroke="#111" stroke-width="4"/>'
    + ''.join(seta(220 + 44 * math.cos(a), 55 + 44 * math.sin(a), 220 + 58 * math.cos(a), 55 + 58 * math.sin(a), '#ff9f43', 3) for a in [i * math.pi / 4 for i in range(8)] if not (0.2 < a < 2.9))
    + '<path d="M2 120H298V140H2z" fill="#2d5bff"/>'
    + '<path d="M2 136H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#ffd23f" stroke="#111" stroke-width="3.5"/>'
    + forma('M50 150l30-46l30 46z', VM)
    + pessoa(140, 172, PELES[4], VD, AZ, 'coque', braco_d=(24, -34), esc=.72))

FIG['fusao_fig'] = svg('-22 0 290 110', 'Fusão: dois núcleos leves se juntam, formam um núcleo mais pesado e liberam energia',
    _nuc(24, 55, 15, VM, '+', 16) + seta(42, 55, 62, 55, '#555', 3) + seta(118, 55, 98, 55, '#555', 3) + _nuc(136, 55, 15, VM, '+', 16)
    + seta(156, 55, 186, 55, PR, 4) + _nuc(214, 55, 22, AM, 'He', 14) + _brilho(246, 24, 12)
    + txt(24, 98, 'hidrogênio', tam=11, anc='middle') + txt(136, 98, 'hidrogênio', tam=11, anc='middle') + txt(214, 98, 'mais pesado', tam=11, anc='middle'))

FIG['fissao_fig'] = svg('-14 0 284 120', 'Fissão: um nêutron atinge o urânio-235, que se parte em dois núcleos menores, solta nêutrons e libera energia',
    '<circle cx="14" cy="60" r="6" fill="#fff" stroke="#111" stroke-width="2"/>' + seta(24, 60, 54, 60, '#555', 3)
    + _nuc(82, 60, 24, AZ, 'U-235', 11) + seta(110, 60, 140, 60, PR, 4)
    + _nuc(172, 30, 15, '#7ccf6a') + _nuc(172, 92, 15, '#c9b8ff') + _brilho(178, 61, 13)
    + ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" stroke="#111" stroke-width="2"/>' + seta(x - 22, y - (y - 60) * .3, x - 9, y - (y - 60) * .1, '#555', 2.5) for x, y in [(240, 28), (246, 62), (240, 96)])
    + txt(14, 84, 'nêutron', tam=11, anc='middle') + txt(82, 106, 'urânio', tam=11, anc='middle') + txt(244, 116, 'nêutrons', tam=11, anc='middle'))

FIG['usina_nuclear'] = svg('0 0 300 190', 'Usina nuclear à beira-mar: prédio do reator em forma de cúpula, prédio da turbina e linhas de transmissão',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#dfefff" stroke="#111" stroke-width="4"/>'
    + '<path d="M2 70q40-30 80-10t90-6t126 4V130H2z" fill="#7ccf6a" stroke="#111" stroke-width="3"/>'
    + '<path d="M2 150H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#2d5bff" stroke="#111" stroke-width="3.5"/>'
    + '<path d="M2 130H298V150H2z" fill="#bbb" stroke="#111" stroke-width="3"/>'
    + forma('M40 130v-40a34 34 0 0 1 68 0v40z', '#f4f4f4') + txt(74, 120, 'reator', tam=12, anc='middle')
    + forma('M118 130v-38h70v38z', AM) + txt(153, 120, 'turbina', tam=12, anc='middle')
    + forma('M196 130v-26h30v26z', VM)
    + '<path d="M240 130l10-60l10 60M244 100h12M236 82h28" fill="none" stroke="#111" stroke-width="3"/>'
    + '<path d="M264 82q16 6 34 4" fill="none" stroke="#111" stroke-width="2"/>' + folha(276, 60, 20, esc=.8))

# ---------- Matéria e energia escura ----------
FIG['galaxia_banner'] = svg('0 0 300 190', 'Pessoa observando uma galáxia espiral no céu noturno, longe das luzes da cidade',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#1b1f3b" stroke="#111" stroke-width="4"/>'
    + '<ellipse cx="190" cy="62" rx="70" ry="26" fill="#c9b8ff" opacity=".35" transform="rotate(-15 190 62)"/>'
    + '<path d="M190 62c-30-18-62 4-40 20s52-6 30-22M190 62c30 18 62-4 40-20s-52 6-30 22" fill="none" stroke="#fff" stroke-width="3" transform="rotate(-15 190 62)" opacity=".85"/>'
    + '<circle cx="190" cy="62" r="9" fill="#ffd23f" stroke="#111" stroke-width="2"/>'
    + bolinhas([(30, 30, 1.6), (70, 60, 1.4), (110, 24, 1.6), (270, 120, 1.6), (40, 100, 1.4)], '#fff')
    + '<path d="M2 150q60-20 120-6t176-4V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#3a6b3f" stroke="#111" stroke-width="3"/>'
    + pessoa(92, 160, PELES[1], VM, AZ, 'longo', braco_d=(30, -40), esc=.78))

def _fatia(cx, cy, r, a0, a1, cor):
    x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
    x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    g = 1 if (a1 - a0) > math.pi else 0
    return f'<path d="M{cx} {cy}L{x0:.1f} {y0:.1f}A{r} {r} 0 {g} 1 {x1:.1f} {y1:.1f}z" fill="{cor}" stroke="#111" stroke-width="3"/>'

_a = [-math.pi / 2]
for f in (0.05, 0.27, 0.68):
    _a.append(_a[-1] + f * 2 * math.pi)
FIG['pizza_universo'] = svg('0 0 340 180', 'Do que é feito o Universo: cerca de 5% matéria comum, 27% matéria escura e 68% energia escura',
    _fatia(80, 90, 74, _a[0], _a[1], AM) + _fatia(80, 90, 74, _a[1], _a[2], '#c9b8ff') + _fatia(80, 90, 74, _a[2], _a[3], '#2d3561')
    + '<rect x="172" y="34" width="16" height="16" fill="#ffd23f" stroke="#111" stroke-width="2"/>' + txt(194, 47, '5% matéria comum', tam=12)
    + '<rect x="172" y="80" width="16" height="16" fill="#c9b8ff" stroke="#111" stroke-width="2"/>' + txt(194, 93, '27% matéria escura', tam=12)
    + '<rect x="172" y="126" width="16" height="16" fill="#2d3561" stroke="#111" stroke-width="2"/>' + txt(194, 139, '68% energia escura', tam=12))

FIG['lente'] = svg('-30 0 330 150', 'Lente gravitacional: a luz de uma galáxia distante é desviada pela massa de um aglomerado e chega à Terra por dois caminhos',
    '<ellipse cx="20" cy="75" rx="14" ry="8" fill="#ff9f43" stroke="#111" stroke-width="2.5"/>'
    + '<circle cx="150" cy="75" r="26" fill="#c9b8ff" stroke="#111" stroke-width="2.5" stroke-dasharray="5 4"/>'
    + bolinhas([(142, 70, 4), (156, 80, 4), (150, 66, 3)], '#ffd23f')
    + '<path d="M34 72Q150 10 272 72M34 78Q150 140 272 78" fill="none" stroke="#ffd23f" stroke-width="3"/>'
    + '<circle cx="280" cy="75" r="10" fill="#2d5bff" stroke="#111" stroke-width="2.5"/>'
    + txt(20, 102, 'galáxia distante', tam=11, anc='middle') + txt(150, 124, 'massa (com matéria escura)', tam=11, anc='middle') + txt(280, 102, 'Terra', tam=11, anc='middle'))

# ---------- Modelos cosmológicos ----------
FIG['observatorio'] = svg('0 0 300 190', 'Observatório com telescópio apontado para o céu estrelado e uma pessoa ao lado',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#1b1f3b" stroke="#111" stroke-width="4"/>'
    + bolinhas([(30, 30, 1.6), (80, 50, 1.4), (140, 22, 1.8), (260, 30, 1.6), (230, 70, 1.4), (110, 80, 1.2)], '#fff')
    + '<path d="M2 150H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#555"/>'
    + forma('M170 150v-40a46 46 0 0 1 92 0v40z', '#f4f4f4') + forma('M206 66h20v40h-20z', '#1b1f3b')
    + forma('M210 100l36-50l10 6l-36 50z', AZ)
    + pessoa(110, 152, PELES[3], AM, VM, 'bone', braco_d=(34, -30), esc=.8))

def _marco(x, ano, texto, cor, y=70, cima=True):
    ty = y - 22 if cima else y + 30
    linhas = texto.split('|')
    t = ''.join(txt(x, ty + 15 * i - (15 * (len(linhas) - 1) if cima else 0), l, tam=13, anc='middle') for i, l in enumerate(linhas))
    return (f'<circle cx="{x}" cy="{y}" r="8" fill="{cor}" stroke="#111" stroke-width="2.5"/>'
            + txt(x, y + (18 if cima else -14), ano, PR, 12, anc='middle') + t)

FIG['linha_cosmologia'] = svg('-10 0 700 160', 'Linha do tempo dos modelos cosmológicos de 1917 a 1998',
    '<path d="M20 75H660" stroke="#111" stroke-width="4"/>'
    + _marco(50, '1917', 'Einstein:|universo estático', '#c9b8ff', 75, True)
    + _marco(135, '1922', 'Friedmann: equações|permitem expansão', '#9fd4ff', 75, False)
    + _marco(220, '1927', 'Lemaître: expansão|e "átomo primordial"', AM, 75, True)
    + _marco(305, '1929', 'Hubble: galáxias|se afastam', VM, 75, False)
    + _marco(395, '1948', 'Estado estacionário|(Bondi, Gold, Hoyle)', '#ddd', 75, True)
    + _marco(490, '1965', 'Radiação de fundo|confirma o Big Bang', VD, 75, False)
    + _marco(590, '1998', 'Expansão|acelerando', '#2d3561', 75, True))

# ---------- Ondas: elementos e classificação ----------
FIG['boia_mar'] = svg('0 0 300 190', 'Mar com ondas, uma boia vermelha e uma pessoa observando da areia',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#dfefff" stroke="#111" stroke-width="4"/>'
    + '<circle cx="250" cy="40" r="18" fill="#ffd23f" stroke="#111" stroke-width="3"/>'
    + '<path d="M2 92q25-18 50 0t50 0t50 0t50 0t50 0t50 0V150H2z" fill="#2d5bff" stroke="#111" stroke-width="3"/>'
    + '<path d="M2 112q25-12 50 0t50 0t50 0t50 0t50 0t50 0" fill="none" stroke="#9fd4ff" stroke-width="3"/>'
    + '<circle cx="152" cy="84" r="12" fill="#ff4f3a" stroke="#111" stroke-width="3"/><path d="M152 72v-14" stroke="#111" stroke-width="3"/><path d="M152 58l12 5l-12 5z" fill="#ffd23f" stroke="#111" stroke-width="2"/>'
    + seta(178, 70, 178, 52, PR, 3) + seta(178, 88, 178, 106, PR, 3)
    + '<path d="M2 150H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#ffd23f" stroke="#111" stroke-width="3.5"/>'
    + pessoa(60, 178, PELES[2], VD, '#555', 'curto', braco_d=(28, -30), esc=.62))

def _torcedor(x, chao, pele, roupa, cab, alto):
    b = (-10, -46) if alto else (-16, 6)
    return pessoa(x, chao, pele, roupa, '#555', cab, esc=.52, braco_e=b, braco_d=(-b[0], b[1]))

FIG['ola'] = svg('0 0 300 150', 'Torcida fazendo a ola: cada pessoa só levanta e abaixa os braços no lugar, mas a ola percorre a arquibancada',
    '<rect x="2" y="2" width="296" height="146" rx="18" fill="#e8f0ff" stroke="#111" stroke-width="4"/>'
    + '<path d="M2 118H298" stroke="#111" stroke-width="3"/>'
    + ''.join(_torcedor(30 + 40 * i, 118 - (14 if i in (3, 4) else 0), PELES[i % 5], [AZ, VM, VD, AM, AZ, VM, VD][i], ['curto', 'crespo', 'longo', 'coque', 'bone', 'curto', 'crespo'][i], i in (3, 4)) for i in range(7))
    + seta(110, 22, 230, 22, VM, 4) + txt(170, 16, 'a ola anda', VM, 12, anc='middle') + txt(150, 142, 'as pessoas ficam no lugar', tam=12, anc='middle'))

FIG['mola_tipos'] = svg('0 0 300 196', 'Mola: sacudida para cima e para baixo faz onda transversal; empurrada para frente e para trás faz onda longitudinal',
    txt(4, 14, 'TRANSVERSAL', AZ, 13) + seta(200, 10, 280, 10, VM, 3)
    + '<path d="M20 55q20-30 40 0t40 0t40 0t40 0t40 0t40 0" fill="none" stroke="#2d5bff" stroke-width="4"/>'
    + seta(150, 92, 150, 72, PR, 3) + seta(150, 92, 150, 112, PR, 3) + txt(160, 98, 'vibra ⊥ à propagação', tam=11)
    + txt(4, 136, 'LONGITUDINAL', VM, 13) + seta(200, 132, 280, 132, VM, 3)
    + ''.join(f'<path d="M{x} 146v26" stroke="#ff4f3a" stroke-width="3"/>' for x in [20, 26, 32, 38, 60, 82, 104, 110, 116, 122, 144, 166, 188, 194, 200, 206, 228, 250, 272, 278])
    + txt(29, 188, 'compressão', tam=10, anc='middle') + txt(130, 188, 'rarefação', tam=10, anc='middle') + seta(130, 178, 92, 172, '#555', 2))

def _senoide(x0, y0, comp, amp, ciclos, cor):
    pts = ' '.join(f'{x0 + i * comp * ciclos / 80:.1f},{y0 - amp * math.sin(2 * math.pi * ciclos * i / 80):.1f}' for i in range(81))
    return f'<polyline points="{pts}" fill="none" stroke="{cor}" stroke-width="4"/>'

FIG['elementos_onda'] = svg('0 0 320 170', 'Elementos de uma onda: comprimento de onda entre duas cristas e amplitude da posição de equilíbrio até a crista',
    '<path d="M10 90H310" stroke="#999" stroke-width="2" stroke-dasharray="6 5"/>' + _senoide(10, 90, 120, 50, 2.5, AZ)
    + '<path d="M40 26H160M40 20v12M160 20v12" stroke="#11a36a" stroke-width="3"/>' + txt(100, 18, 'comprimento de onda λ', VD, 12, anc='middle')
    + '<path d="M280 90V40" stroke="#b8860b" stroke-width="3"/>' + txt(286, 70, 'A', '#b8860b', 15)
    + txt(40, 30 + 26, 'crista', tam=11, anc='middle') + txt(100, 160, 'vale', tam=11, anc='middle') + txt(312, 104, 'equilíbrio', '#777', 10, anc='end'))

# ---------- Fenômenos ondulatórios ----------
def _caixa_som(x, y):
    return (forma(f'M{x} {y}h34v56h-34z', '#555') + f'<circle cx="{x+17}" cy="{y+18}" r="9" fill="#999" stroke="#111" stroke-width="2"/>'
            + f'<circle cx="{x+17}" cy="{y+40}" r="6" fill="#999" stroke="#111" stroke-width="2"/>')

FIG['alto_falantes'] = svg('0 0 300 190', 'Sala com duas caixas de som tocando a mesma nota e uma pessoa andando entre elas',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#ffe7d6" stroke="#111" stroke-width="4"/>'
    + '<path d="M2 150H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#c68642" stroke="#111" stroke-width="3.5"/>'
    + _caixa_som(24, 94) + _caixa_som(242, 94)
    + ''.join(f'<path d="M{64+12*i} {108-6*i}q10 14 0 28" fill="none" stroke="{AZ}" stroke-width="3"/>' for i in range(3))
    + ''.join(f'<path d="M{236-12*i} {108-6*i}q-10 14 0 28" fill="none" stroke="{VM}" stroke-width="3"/>' for i in range(3))
    + pessoa(150, 152, PELES[0], AM, AZ, 'crespo', braco_e=(-24, -30), braco_d=(24, -30), esc=.72)
    + txt(150, 24, '?', PR, 22, anc='middle'))

FIG['reflexao_onda'] = svg('0 0 240 170', 'Reflexão: a onda bate na parede e volta com o mesmo ângulo',
    '<rect x="200" y="10" width="20" height="150" fill="#999" stroke="#111" stroke-width="3"/>'
    + '<path d="M196 85H40" stroke="#777" stroke-width="2" stroke-dasharray="5 4"/>'
    + seta(40, 20, 196, 82, AZ, 4) + seta(196, 88, 40, 150, VM, 4)
    + txt(120, 38, 'incidente', AZ, 12, anc='middle') + txt(110, 150, 'refletida', VM, 12, anc='middle')
    + txt(160, 76, 'i', tam=13) + txt(160, 104, 'r', tam=13) + txt(28, 90, 'normal', '#777', 10))

FIG['refracao_praia'] = svg('0 0 260 170', 'Refração: ao passar para a água rasa, a onda fica mais lenta, as cristas ficam mais próximas e a direção muda',
    '<path d="M0 0H260V80H0z" fill="#2d5bff" opacity=".85"/><path d="M0 80H260V170H0z" fill="#9fd4ff"/>'
    + ''.join(f'<path d="M{20+40*i} 6L{60+40*i} 78" stroke="#fff" stroke-width="4"/>' for i in range(6))
    + ''.join(f'<path d="M{40+22*i} 82L{50+22*i} 166" stroke="#111" stroke-width="3"/>' for i in range(9))
    + '<rect x="4" y="4" width="150" height="20" rx="6" fill="#111"/>' + txt(10, 18, 'água funda: mais rápida', '#fff', 12) + '<rect x="4" y="144" width="110" height="20" rx="6" fill="#fff"/>' + txt(10, 158, 'rasa: mais lenta', PR, 12)
    + '<path d="M0 80H260" stroke="#111" stroke-width="3"/>')

def _pulso(x0, y0, larg, alt, cor):
    return f'<path d="M{x0-larg*1.6} {y0}Q{x0} {y0-2*alt} {x0+larg*1.6} {y0}" fill="none" stroke="{cor}" stroke-width="4"/>'

FIG['interferencia'] = svg('0 0 300 200', 'Interferência: dois pulsos para cima se somam; um para cima e outro para baixo se anulam; depois cada um segue',
    txt(6, 16, 'construtiva', VD, 13) + '<path d="M6 60H294" stroke="#999" stroke-width="2"/>'
    + _pulso(50, 60, 18, 18, AZ) + seta(80, 40, 104, 40, AZ, 2.5) + _pulso(250, 60, 18, 18, VM) + seta(220, 40, 196, 40, VM, 2.5)
    + _pulso(150, 60, 18, 36, VD) + txt(150, 82, 'somam', VD, 11, anc='middle')
    + txt(6, 112, 'destrutiva', VM, 13) + '<path d="M6 156H294" stroke="#999" stroke-width="2"/>'
    + _pulso(50, 156, 18, 18, AZ) + _pulso(250, 156, 18, -18, VM)
    + '<path d="M120 156H180" stroke="#111" stroke-width="4"/>' + txt(150, 146, 'anulam no encontro', '#111', 11, anc='middle')
    + txt(150, 194, 'e depois cada pulso segue seu caminho', '#555', 11, anc='middle'))

# ---------- Espectro eletromagnético ----------
FIG['casa_ondas'] = svg('0 0 300 190', 'Sala com roteador de Wi-Fi, lâmpada acesa e uma pessoa usando o celular',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#fff3c4" stroke="#111" stroke-width="4"/>'
    + '<path d="M2 150H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#8d5524" stroke="#111" stroke-width="3.5"/>'
    + '<path d="M150 2v26" stroke="#111" stroke-width="3"/>' + forma('M136 28h28l-4 10h-20z', '#555') + '<circle cx="150" cy="48" r="11" fill="#ffd23f" stroke="#111" stroke-width="3"/>'
    + ''.join(seta(150 + 18 * math.cos(a), 48 + 18 * math.sin(a), 150 + 30 * math.cos(a), 48 + 30 * math.sin(a), '#ff9f43', 2.5) for a in (0.3, 1.2, 1.9, 2.8))
    + forma('M226 116h52v14h-52z', '#111') + '<path d="M236 116v-18M268 116v-18" stroke="#111" stroke-width="3"/>'
    + ''.join(f'<path d="M{252-8*i} {104-6*i}a{10+8*i} {10+8*i} 0 0 1 {16+16*i} 0" fill="none" stroke="{AZ}" stroke-width="3"/>' for i in range(3))
    + forma('M210 130h84v20h-84z', '#c68642')
    + pessoa(80, 152, PELES[1], VD, AZ, 'coque', braco_d=(20, -26), esc=.78) + forma('M98 94h10v16h-10z', '#111'))

# ---------- Luz, sombra e cor ----------
FIG['palco_azul'] = svg('0 0 300 190', 'Pessoa de camisa num palco iluminado só por um refletor de luz azul',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#1b1f3b" stroke="#111" stroke-width="4"/>'
    + '<path d="M150 18L80 160H220z" fill="#3f7bff" opacity=".35"/>' + forma('M136 8h28v14h-28z', '#555') + '<circle cx="150" cy="24" r="7" fill="#3f7bff" stroke="#111" stroke-width="2"/>'
    + '<path d="M2 160H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#8d5524" stroke="#111" stroke-width="3.5"/>'
    + pessoa(150, 162, PELES[2], '#333', '#222', 'curto', esc=.82, braco_e=(-26, -10), braco_d=(26, -10))
    + txt(150, 186, 'camisa vermelha sob luz azul', '#fff', 11, anc='middle'))

FIG['como_vemos'] = svg('-16 0 316 150', 'Como enxergamos: a luz sai da lâmpada, bate no livro e chega ao olho',
    '<circle cx="34" cy="34" r="20" fill="#ffd23f" stroke="#111" stroke-width="3"/>' + txt(34, 70, 'fonte primária', tam=11, anc='middle')
    + forma('M120 96h60v34h-60z', VM) + '<path d="M150 96v34" stroke="#111" stroke-width="2"/>' + txt(150, 146, 'fonte secundária (livro)', tam=11, anc='middle')
    + seta(52, 44, 138, 94, '#ff9f43', 3.5) + seta(164, 94, 246, 56, '#ff9f43', 3.5)
    + '<ellipse cx="264" cy="48" rx="22" ry="13" fill="#fff" stroke="#111" stroke-width="3"/><circle cx="258" cy="48" r="7" fill="#11a36a" stroke="#111" stroke-width="2"/>'
    + txt(264, 80, 'olho recebe', tam=11, anc='middle'))

# ---------- Reflexão e espelhos planos ----------
FIG['provador'] = svg('0 0 300 190', 'Pessoa em frente a um espelho de provador, vendo a própria imagem',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#ffe7d6" stroke="#111" stroke-width="4"/>'
    + '<path d="M2 160H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#c9b8ff" stroke="#111" stroke-width="3.5"/>'
    + forma('M170 20h90v140h-90z', '#dff3ff') + '<path d="M180 40l20-14M184 70l40-30" stroke="#fff" stroke-width="5"/>'
    + pessoa(110, 162, PELES[3], VM, AZ, 'crespo', esc=.85, braco_d=(26, -6))
    + '<g opacity=".55">' + pessoa(222, 150, PELES[3], VM, AZ, 'crespo', esc=.68, braco_e=(-22, -6)) + '</g>')

FIG['reflexao_tipos'] = svg('0 0 300 150', 'Reflexão regular num espelho liso e reflexão difusa numa superfície áspera',
    '<path d="M10 100H140" stroke="#9fd4ff" stroke-width="8"/>' + ''.join(seta(20 + 22 * i, 30, 50 + 22 * i, 96, '#ff9f43', 2.5) + seta(50 + 22 * i, 96, 80 + 22 * i, 30, '#ffb000', 2.5) for i in range(3))
    + txt(75, 126, 'regular (espelho)', tam=12, anc='middle')
    + '<path d="M160 100l10-6l10 8l10-7l10 9l10-8l10 6l10-9l10 8l10-6l10 7" fill="none" stroke="#555" stroke-width="5"/>'
    + ''.join(seta(170 + 22 * i, 30, 196 + 22 * i, 94, '#ff9f43', 2.5) for i in range(3))
    + seta(196, 94, 170, 40, '#ffb000', 2.5) + seta(218, 94, 250, 30, '#ffb000', 2.5) + seta(240, 94, 290, 60, '#ffb000', 2.5)
    + txt(225, 126, 'difusa (parede, papel)', tam=12, anc='middle'))

# ---------- Espelhos esféricos ----------
FIG['garagem'] = svg('0 0 300 190', 'Saída de garagem com espelho convexo no muro mostrando a rua, e uma pessoa olhando',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#dfefff" stroke="#111" stroke-width="4"/>'
    + forma('M2 40h140v120H2z', '#c9b8ff') + forma('M30 80h80v80H30z', '#555')
    + '<path d="M142 150H298V174a14 14 0 0 1-14 14H158a14 14 0 0 1-14-14z" fill="#777" stroke="#111" stroke-width="3"/>'
    + '<path d="M230 150v-90" stroke="#111" stroke-width="5"/>' + '<circle cx="230" cy="50" r="26" fill="#9fd4ff" stroke="#111" stroke-width="4"/>'
    + '<circle cx="230" cy="50" r="26" fill="none" stroke="#ffd23f" stroke-width="5"/>'
    + forma('M214 54h24v8h-24z', VM) + '<circle cx="219" cy="63" r="3" fill="#111"/><circle cx="233" cy="63" r="3" fill="#111"/>'
    + pessoa(176, 152, PELES[4], VD, AZ, 'curto', esc=.72, braco_d=(26, -34)))

FIG['espelhos_elementos'] = svg('0 0 300 150', 'Espelho côncavo e convexo com eixo principal, vértice V, foco F e centro de curvatura C',
    '<path d="M10 60H140" stroke="#999" stroke-width="2"/><path d="M128 10q24 50 0 100" fill="none" stroke="#2d5bff" stroke-width="5"/>'
    + ''.join(f'<circle cx="{x}" cy="60" r="4" fill="#111"/>' + txt(x, 80, n, tam=13, anc='middle') for x, n in [(136, 'V'), (86, 'F'), (36, 'C')])
    + txt(75, 130, 'côncavo (f = R/2)', tam=12, anc='middle')
    + '<path d="M160 60H290" stroke="#999" stroke-width="2"/><path d="M180 10q-24 50 0 100" fill="none" stroke="#2d5bff" stroke-width="5"/>'
    + ''.join(f'<circle cx="{x}" cy="60" r="4" fill="#111"/>' + txt(x, 80, n, tam=13, anc='middle') for x, n in [(172, 'V'), (222, 'F'), (272, 'C')])
    + txt(225, 130, 'convexo (F e C atrás)', tam=12, anc='middle'))

# ---------- Refração ----------
FIG['piscina'] = svg('0 0 300 190', 'Pessoa na borda de uma piscina olhando o fundo, que parece mais raso do que é',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#dfefff" stroke="#111" stroke-width="4"/>'
    + '<circle cx="250" cy="34" r="16" fill="#ffd23f" stroke="#111" stroke-width="3"/>'
    + forma('M2 80h80v108H16a14 14 0 0 1-14-14z', '#ffd23f') + forma('M82 80h216v94a14 14 0 0 1-14 14H82z', '#9fd4ff')
    + '<path d="M82 80H298" stroke="#2d5bff" stroke-width="4"/>' + '<path d="M90 176H290" stroke="#111" stroke-width="4"/>'
    + '<path d="M90 150H290" stroke="#555" stroke-width="2" stroke-dasharray="6 5"/>' + txt(292, 146, 'parece estar aqui', '#555', 11, anc='end')
    + pessoa(46, 82, PELES[0], VM, AZ, 'longo', esc=.62, braco_d=(26, 10)))

FIG['lapis_copo'] = svg('0 0 200 200', 'Lápis dentro de um copo de água parecendo quebrado na superfície',
    forma('M40 40h120l-10 150H50z', '#f4f8ff') + '<path d="M44 90H156L148 188H52z" fill="#9fd4ff"/>'
    + '<path d="M40 40h120l-10 150H50z" fill="none" stroke="#111" stroke-width="4"/>'
    + '<path d="M60 10L102 90" stroke="#ffd23f" stroke-width="10"/><path d="M60 10L102 90" stroke="#111" stroke-width="2" fill="none"/>'
    + '<path d="M112 90L134 170" stroke="#ffd23f" stroke-width="10"/>' + '<path d="M44 90H156" stroke="#2d5bff" stroke-width="3"/>')

# ---------- Lentes esféricas ----------
FIG['lupa_banner'] = svg('0 0 300 190', 'Pessoa usando uma lupa para ver uma joaninha numa folha',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#e9fbe6" stroke="#111" stroke-width="4"/>'
    + '<path d="M2 150H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#7ccf6a" stroke="#111" stroke-width="3.5"/>'
    + folha(220, 128, -30, esc=2.2) + '<circle cx="222" cy="122" r="9" fill="#ff4f3a" stroke="#111" stroke-width="2"/><path d="M222 113v18" stroke="#111" stroke-width="2"/>'
    + '<circle cx="200" cy="92" r="30" fill="#dff3ff" stroke="#111" stroke-width="6" opacity=".85"/><path d="M178 114l-30 30" stroke="#8d5524" stroke-width="10" stroke-linecap="round"/>'
    + '<circle cx="206" cy="96" r="17" fill="#ff4f3a" stroke="#111" stroke-width="2"/><path d="M206 79v34" stroke="#111" stroke-width="2"/><circle cx="200" cy="90" r="3" fill="#111"/><circle cx="212" cy="102" r="3" fill="#111"/>'
    + pessoa(92, 152, PELES[2], AZ, '#555', 'bone', esc=.8, braco_d=(52, -14)))

FIG['lentes_tipos'] = svg('0 0 300 160', 'Lente convergente de bordas finas e lente divergente de bordas grossas, com seus efeitos sobre raios paralelos',
    '<path d="M70 20q22 60 0 120q-22-60 0-120z" fill="#9fd4ff" stroke="#111" stroke-width="3"/>'
    + ''.join(seta(10, y, 66, y, '#ffb000', 2.5) + seta(74, y, 128, 80, '#ffb000', 2.5) for y in (40, 80, 120))
    + '<circle cx="128" cy="80" r="4" fill="#111"/>' + txt(128, 100, "F'", tam=12, anc='middle') + txt(70, 156, 'convergente (bordas finas)', tam=11, anc='middle')
    + '<path d="M205 20h20q-12 60 0 120h-20q12-60 0-120z" fill="#9fd4ff" stroke="#111" stroke-width="3"/>'
    + ''.join(seta(160, y, 210, y, '#ffb000', 2.5) + seta(220, y, 290, 80 + (y - 80) * 2.2, '#ffb000', 2.5) + f'<path d="M220 {y}L180 80" stroke="#ffb000" stroke-width="1.5" stroke-dasharray="5 4"/>' for y in (50, 110))
    + '<circle cx="180" cy="80" r="4" fill="#111"/>' + txt(180, 100, 'F', tam=12, anc='middle') + txt(220, 156, 'divergente (bordas grossas)', tam=11, anc='middle'))

# ---------- Olho humano ----------
FIG['quadro_lousa'] = svg('0 0 300 190', 'Estudante no fundo da sala apertando os olhos para ler o quadro, com o celular nítido na mão',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#fff3c4" stroke="#111" stroke-width="4"/>'
    + forma('M150 24h136v70H150z', '#3a6b3f') + '<path d="M162 44h60M162 60h90M162 76h40" stroke="#fff" stroke-width="5" opacity=".45" stroke-linecap="round"/>'
    + '<path d="M2 160H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#c68642" stroke="#111" stroke-width="3.5"/>'
    + forma('M24 128h96v10H24z', '#8d5524')
    + pessoa(72, 162, PELES[3], AM, AZ, 'crespo', esc=.78, braco_d=(30, -16)) + forma('M100 104h12v20h-12z', '#111')
    + txt(225, 120, '?', PR, 22, anc='middle'))

FIG['olho_partes'] = svg('0 0 330 170', 'Partes do olho: córnea, pupila, cristalino, retina e nervo óptico; a imagem na retina é invertida',
    '<ellipse cx="160" cy="85" rx="90" ry="72" fill="#fff" stroke="#111" stroke-width="3"/>'
    + '<path d="M70 60q-14 25 0 50" fill="none" stroke="#2d5bff" stroke-width="5"/>'
    + '<ellipse cx="92" cy="85" rx="10" ry="30" fill="#9fd4ff" stroke="#111" stroke-width="2.5"/>'
    + '<path d="M210 30q50 55 0 110" fill="none" stroke="#ff4f3a" stroke-width="6"/>' + '<path d="M248 92l40 10" stroke="#ffd23f" stroke-width="8"/>'
    + '<path d="M76 66h6M76 104h6" stroke="#111" stroke-width="5"/>'
    + txt(56, 40, 'córnea', AZ, 12, anc='middle') + txt(92, 132, 'cristalino', tam=12, anc='middle') + txt(232, 22, 'retina', VM, 12, anc='middle')
    + txt(262, 128, 'nervo óptico', tam=11, anc='middle') + txt(150, 90, 'pupila: abertura', '#777', 10, anc='middle'))
