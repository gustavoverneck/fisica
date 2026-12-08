"""
Figuras de apoio da 2ª série, encaixadas pelos slides (aria-label) com ferramentas/visuais.py.
VIS = {slug: {aria-label: svg ou (svg, modo)}}; modos: '' · 'm' (acima da fórmula) · 'faixa'.
"""
from figuras import *
from visuais_3 import painel, lampada, faisca, barras_h

CEU = '#e8f1ff'
LUZ = '#ffd23f'


def raio(x1, y1, x2, y2, cor=LUZ, lw=4, anda=True):
    """Raio de luz com contorno, tracejado que anda e seta."""
    base = f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#111" stroke-width="{lw+3}" stroke-linecap="round"/>'
    meio = f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{cor}" stroke-width="{lw}" stroke-linecap="round"/>'
    if anda:
        meio += f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#fff" stroke-width="{lw*.45}" class="an-flui" opacity=".9"/>'
    a = math.atan2(y2 - y1, x2 - x1); mx, my = (x1 + x2) / 2, (y1 + y2) / 2; h = lw * 2.6
    ponta = f'<path d="M{mx+math.cos(a)*h:.1f} {my+math.sin(a)*h:.1f}L{mx-math.sin(a)*h*.6:.1f} {my+math.cos(a)*h*.6:.1f}L{mx+math.sin(a)*h*.6:.1f} {my-math.cos(a)*h*.6:.1f}z" fill="#111"/>'
    return base + meio + ponta


def senoide(x0, y0, w, amp, lam, cor=AZ, lw=4, cls='an-flui', fase=0):
    pts = []
    n = int(w / 3)
    for k in range(n + 1):
        x = x0 + w * k / n
        pts.append(f'{x:.1f} {y0 - amp*math.sin(2*math.pi*(x-x0)/lam + fase):.1f}')
    return f'<path d="M{" L".join(pts)}" fill="none" stroke="{cor}" stroke-width="{lw}" stroke-linecap="round" class="{cls}"/>'


def sol(x, y, r=16):
    raios = ''.join(f'<path d="M{x+math.cos(a)*(r+4):.1f} {y+math.sin(a)*(r+4):.1f}L{x+math.cos(a)*(r+11):.1f} {y+math.sin(a)*(r+11):.1f}" stroke="#111" stroke-width="3" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)])
    return anim(raios, 'an-gira') + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{LUZ}" stroke="#111" stroke-width="3"/>'


VIS = {}

# ------------------------------------------------------------------ ondas
VIS['elementos-ondas'] = {
 'Conceito: fonte e meio': svg('0 0 320 250', 'A fonte decide a frequência; ao passar de uma corda leve para uma pesada a velocidade e o comprimento de onda mudam, a frequência não',
    painel(2, 2, 316, 246) + txt(160, 26, 'mesma fonte, mesma frequência', tam=13, anc='middle')
    + anim('<rect x="10" y="84" width="16" height="44" rx="5" fill="#ffb3a8" stroke="#111" stroke-width="3"/>', 'an-sobe', '--dy:12px')
    + senoide(26, 106, 134, 22, 66, AZ, 3) + senoide(160, 106, 146, 22, 36, VM, 6)
    + '<path d="M160 60V150" stroke="#111" stroke-width="2" stroke-dasharray="4 4"/>'
    + txt(90, 162, 'corda leve', AZ, 13, anc='middle') + txt(90, 180, 'v maior, λ maior', AZ, 12, anc='middle')
    + txt(236, 162, 'corda pesada', VM, 13, anc='middle') + txt(236, 180, 'v menor, λ menor', VM, 12, anc='middle')
    + txt(160, 226, 'λ = v / f', tam=18, anc='middle')),
}

VIS['fenomenos-ondulatorios'] = {
 'Conceito: difração': svg('0 0 320 250', 'Frentes de onda passando por uma fenda estreita se espalham em semicírculos do outro lado',
    painel(2, 2, 316, 246, CEU) + ''.join(f'<path d="M{20+16*k} 30V220" stroke="{AZ}" stroke-width="3" class="an-pisca an-d{k%3+1}"/>' for k in range(6))
    + '<rect x="120" y="20" width="12" height="94" fill="#555" stroke="#111" stroke-width="2"/><rect x="120" y="136" width="12" height="94" fill="#555" stroke="#111" stroke-width="2"/>'
    + ''.join(f'<path d="M132 {125-r}A{r} {r} 0 0 1 132 {125+r}" fill="none" stroke="{AZ}" stroke-width="3" class="an-pisca an-d{k%3+1}"/>' for k, r in enumerate((20, 40, 60, 80, 100)))
    + txt(160, 244, 'a onda contorna e se espalha', tam=12, anc='middle')),

 'Conceito: polarização': svg('0 0 320 250', 'Luz vibrando em várias direções passa por um filtro polarizador e sai vibrando numa só direção; um segundo filtro girado bloqueia a luz',
    painel(2, 2, 316, 246) + txt(48, 30, 'luz comum', tam=12, anc='middle')
    + ''.join(f'<path d="M{48+30*math.cos(a):.1f} {125+30*math.sin(a):.1f}L{48-30*math.cos(a):.1f} {125-30*math.sin(a):.1f}" stroke="{LUZ}" stroke-width="4" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(4)])
    + '<rect x="96" y="60" width="22" height="130" rx="4" fill="#dfe8ff" stroke="#111" stroke-width="3"/>' + ''.join(f'<path d="M{100+5*k} 66V184" stroke="#111" stroke-width="1.5"/>' for k in range(4))
    + anim(f'<path d="M160 95V155" stroke="{LUZ}" stroke-width="5" stroke-linecap="round"/><path d="M160 95V155" stroke="#111" stroke-width="1.5"/>', 'an-pulsa')
    + txt(150, 176, 'uma', tam=12, anc='middle') + txt(150, 192, 'direção', tam=12, anc='middle')
    + '<rect x="204" y="60" width="22" height="130" rx="4" fill="#dfe8ff" stroke="#111" stroke-width="3"/>' + ''.join(f'<path d="M208 {72+22*k}H222" stroke="#111" stroke-width="1.5"/>' for k in range(6))
    + txt(272, 120, 'nada', VM, 14, anc='middle') + txt(272, 138, 'passa', VM, 14, anc='middle') + txt(215, 214, 'filtro girado', tam=12, anc='middle')),
}

VIS['espectro-eletromagnetico'] = {
 'Conceito: ondas eletromagnéticas': (svg('0 0 300 120', 'Campos elétrico e magnético oscilando juntos e se propagando',
    painel(2, 2, 296, 116) + '<path d="M16 60H284" stroke="#111" stroke-width="1.5"/>' + senoide(16, 60, 268, 34, 90, VM, 3)
    + '<g transform="translate(0 60) scale(1 .45) translate(0 -60)">' + senoide(16, 60, 268, 34, 90, AZ, 3, 'an-flui', math.pi) + '</g>'
    + txt(24, 20, 'E', VM, 14) + txt(24, 112, 'B', AZ, 14) + txt(280, 112, 'c = 3,0 × 10⁸ m/s', tam=11, anc='end')), 'm'),

 'Conceito: radiação ionizante': svg('0 0 320 250', 'Espectro do rádio aos raios gama; a partir do ultravioleta a radiação é ionizante e pode arrancar elétrons',
    painel(2, 2, 316, 246) + txt(160, 26, 'mais frequência → mais energia', tam=13, anc='middle')
    + senoide(16, 70, 140, 16, 70, '#777', 3) + senoide(156, 70, 148, 16, 18, VM, 3)
    + ''.join(f'<rect x="{16+48*k}" y="100" width="48" height="26" fill="{c}" stroke="#111" stroke-width="2"/>' + txt(40 + 48 * k, 118, t, '#111' if k < 4 else '#fff', 11, anc='middle')
              for k, (t, c) in enumerate([('rádio', '#c9e7c2'), ('micro', '#c9e7c2'), ('IV', '#ffd2b0'), ('luz', LUZ), ('UV', '#9b59ff'), ('X/γ', '#333')]))
    + '<path d="M208 94V136" stroke="#ff4f3a" stroke-width="3" stroke-dasharray="5 4"/>'
    + txt(110, 152, 'não ionizante', VD, 13, anc='middle') + txt(262, 152, 'ionizante', VM, 13, anc='middle')
    + '<circle cx="250" cy="206" r="10" fill="#ffb3a8" stroke="#111" stroke-width="2"/><ellipse cx="250" cy="206" rx="34" ry="18" fill="none" stroke="#111" stroke-width="1.5"/>'
    + no_caminho('M216 206A34 18 0 0 1 248 188L300 160', '<circle r="5" fill="#2d5bff" stroke="#111" stroke-width="1.5"/>', 2.4)
    + raio(150, 230, 214, 210, '#9b59ff', 3) + txt(110, 238, 'UV arranca elétrons', tam=12, anc='middle')),
}

# ------------------------------------------------------------------ óptica
VIS['luz-sombra-cor'] = {
 'Conceito: sombra e penumbra': svg('0 0 320 250', 'Fonte pequena faz sombra nítida; fonte grande faz sombra e penumbra',
    painel(2, 2, 316, 120) + painel(2, 128, 316, 120)
    + lampada(30, 62, True, 9) + f'<path d="M30 62L300 20M30 62L300 104" stroke="{LUZ}" stroke-width="2"/>'
    + '<circle cx="120" cy="62" r="18" fill="#555" stroke="#111" stroke-width="2"/>' + '<path d="M138 50L300 30V94L138 74z" fill="#111" opacity=".75"/>'
    + '<path d="M300 14V110" stroke="#111" stroke-width="4"/>' + txt(220, 26, 'fonte pequena: borda nítida', tam=11, anc='middle')
    + f'<rect x="16" y="160" width="26" height="56" rx="6" fill="{LUZ}" stroke="#111" stroke-width="2.5"/>'
    + '<circle cx="120" cy="188" r="18" fill="#555" stroke="#111" stroke-width="2"/>'
    + '<path d="M138 172L300 148V228L138 204z" fill="#111" opacity=".35"/><path d="M138 178L300 168V208L138 198z" fill="#111" opacity=".75"/>'
    + '<path d="M300 140V236" stroke="#111" stroke-width="4"/>' + txt(260, 162, 'penumbra', tam=11, anc='middle') + txt(258, 192, 'sombra', '#fff', 11, anc='middle')
    + txt(80, 240, 'fonte grande', tam=11, anc='middle')),

 'Conceito: cor': svg('0 0 320 250', 'Prisma separa a luz branca em cores; camisa vermelha reflete só o vermelho; telas somam vermelho, verde e azul',
    painel(2, 2, 316, 120) + raio(16, 66, 104, 60, '#fff', 4)
    + '<path d="M104 96L140 26L176 96z" fill="#dff4ff" stroke="#111" stroke-width="3"/>'
    + ''.join(f'<path d="M152 {58+k*2}L300 {30+12*k}" stroke="{c}" stroke-width="5"/>' for k, c in enumerate(['#ff3b30', '#ff9500', '#ffd23f', '#34c759', '#2d5bff', '#6b3df5']))
    + txt(240, 110, 'luz branca = mistura', tam=12, anc='middle')
    + painel(2, 128, 154, 120) + '<path d="M50 162l18-10h22l18 10-8 16h-8v44H58v-44h-8z" fill="#ff4f3a" stroke="#111" stroke-width="3"/>'
    + raio(26, 140, 56, 170, '#fff', 3) + raio(84, 176, 130, 146, '#ff3b30', 3) + txt(79, 242, 'reflete o vermelho', tam=11, anc='middle')
    + painel(164, 128, 154, 120, '#111') + ''.join(f'<circle cx="{cx}" cy="{cy}" r="30" fill="{c}" opacity=".75" style="mix-blend-mode:screen"/>' for cx, cy, c in ((222, 172, '#ff0000'), (260, 172, '#00ff00'), (241, 204, '#0000ff')))
    + txt(241, 244, 'tela: R + G + B', '#fff', 11, anc='middle')),
}

def espelho_v(x, y1, y2):
    return f'<path d="M{x} {y1}V{y2}" stroke="#7aa9ff" stroke-width="6"/>' + ''.join(f'<path d="M{x+3} {y}l8 -8" stroke="#111" stroke-width="2"/>' for y in range(int(y1) + 8, int(y2), 12))

def boneco(x, y, cor=VM, esc=1, alpha=1):
    return (f'<g opacity="{alpha}"><circle cx="{x}" cy="{y-30*esc}" r="{8*esc}" fill="{cor}" stroke="#111" stroke-width="2"/>'
            f'<path d="M{x} {y-22*esc}V{y}M{x-12*esc} {y-14*esc}H{x+12*esc}M{x} {y}l-8 {14*esc}M{x} {y}l8 {14*esc}" stroke="#111" stroke-width="3" fill="none"/></g>')

VIS['espelhos-planos'] = {
 'Conceito: imagem no espelho plano': svg('0 0 320 250', 'Raios saem do objeto, refletem no espelho e seus prolongamentos se cruzam atrás dele, onde fica a imagem virtual',
    painel(2, 2, 316, 246) + espelho_v(160, 30, 220)
    + boneco(70, 130) + boneco(250, 130, '#ffb3a8', 1, .55)
    + raio(70, 100, 160, 70, LUZ, 3) + raio(160, 70, 60, 30, LUZ, 3) + raio(70, 100, 160, 140, LUZ, 3) + raio(160, 140, 70, 200, LUZ, 3)
    + '<path d="M160 70L250 100M160 140L250 100" stroke="#111" stroke-width="2" stroke-dasharray="5 5"/>'
    + txt(70, 172, 'objeto', tam=13, anc='middle') + txt(250, 172, 'imagem virtual', tam=12, anc='middle')
    + '<path d="M70 236H160M160 236H250" stroke="#111" stroke-width="2"/>' + txt(115, 230, 'd', tam=13, anc='middle') + txt(205, 230, 'd', tam=13, anc='middle')),

 'Conceito: translação e associação': svg('0 0 320 250', 'Dois espelhos a 90 graus formam três imagens de um objeto; afastar-se 1 metro do espelho afasta a imagem 2 metros de você',
    painel(2, 2, 316, 246) + txt(110, 26, 'espelhos a 90°: 3 imagens', tam=13, anc='middle')
    + '<path d="M110 140V40M110 140H220" stroke="#7aa9ff" stroke-width="6"/>'
    + f'<circle cx="150" cy="100" r="10" fill="{VM}" stroke="#111" stroke-width="2"/>'
    + ''.join(f'<circle cx="{x}" cy="{y}" r="10" fill="{VM}" opacity=".45" stroke="#111" stroke-width="2"/>' for x, y in ((70, 100), (150, 180), (70, 180)))
    + txt(160, 214, 'afastou 1 m:', tam=13, anc='middle') + txt(160, 234, 'imagem fica 2 m mais longe de você', tam=12, anc='middle')
    + anim(boneco(262, 140, VM, .8), 'an-vaivem', '--dx:10px') + espelho_v(300, 70, 160)),
}

def espelho_curvo(x, y, h, concavo=True):
    s = -1 if concavo else 1
    return f'<path d="M{x} {y-h/2}Q{x+s*h*.35} {y} {x} {y+h/2}" fill="none" stroke="#7aa9ff" stroke-width="7"/>'

VIS['espelhos-esfericos'] = {
 'Conceito: equação de Gauss': (svg('0 0 300 120', 'Espelho côncavo com o foco F, o centro C e as distâncias p do objeto e p linha da imagem',
    painel(2, 2, 296, 116) + '<path d="M14 64H280" stroke="#111" stroke-width="1.5"/>' + espelho_curvo(270, 64, 96, True)
    + seta(60, 64, 60, 30, VM, 4) + seta(140, 64, 140, 86, VM, 3) + '<circle cx="200" cy="64" r="4" fill="#111"/><circle cx="130" cy="64" r="4" fill="#111"/>'
    + txt(200, 82, 'F', tam=13, anc='middle') + txt(124, 56, 'C', tam=13, anc='middle')
    + txt(60, 104, 'p', tam=13, anc='middle') + txt(140, 104, "p'", tam=13, anc='middle')), 'm'),

 'Conceito: aplicações': svg('0 0 320 250', 'Espelho convexo do retrovisor mostra região maior; espelho côncavo com a lâmpada no foco faz feixe paralelo no farol',
    painel(2, 2, 316, 120) + painel(2, 128, 316, 120)
    + '<path d="M210 30a50 40 0 0 1 0 74" fill="#dfe8ff" stroke="#111" stroke-width="4"/>' + ''.join(raio(20, 40 + 24 * k, 196, 50 + 12 * k, LUZ, 2.5, False) for k in range(3))
    + txt(70, 26, 'convexo: vê mais', tam=12, anc='middle') + txt(260, 112, 'retrovisor', tam=12, anc='middle')
    + '<path d="M40 150Q90 188 40 226" fill="none" stroke="#7aa9ff" stroke-width="7"/>' + lampada(68, 188, True, 9)
    + ''.join(raio(46, 160 + 14 * k, 300, 160 + 14 * k, LUZ, 2.5) for k in range(5))
    + txt(180, 242, 'côncavo: lâmpada no foco, feixe paralelo (farol)', tam=11, anc='middle')),
}

def lente(x, y, h, conv=True):
    if conv:
        return f'<path d="M{x} {y-h/2}Q{x+16} {y} {x} {y+h/2}Q{x-16} {y} {x} {y-h/2}z" fill="#cfe6ff" stroke="#111" stroke-width="3"/>'
    return f'<path d="M{x-10} {y-h/2}H{x+10}Q{x+2} {y} {x+10} {y+h/2}H{x-10}Q{x-2} {y} {x-10} {y-h/2}z" fill="#cfe6ff" stroke="#111" stroke-width="3"/>'

VIS['lentes-esfericas'] = {
 'Conceito: Gauss e vergência': (svg('0 0 300 120', 'Lente convergente junta raios paralelos no foco; divergente os espalha',
    painel(2, 2, 296, 116) + lente(80, 60, 90, True) + ''.join(raio(14, 36 + 24 * k, 80, 36 + 24 * k, LUZ, 2.5, False) for k in range(3))
    + ''.join(f'<path d="M80 {36+24*k}L130 60" stroke="{LUZ}" stroke-width="2.5"/>' for k in range(3)) + txt(130, 84, 'F', tam=13, anc='middle')
    + lente(220, 60, 90, False) + ''.join(raio(160, 36 + 24 * k, 220, 36 + 24 * k, LUZ, 2.5, False) for k in range(3))
    + ''.join(f'<path d="M220 {36+24*k}L284 {60+(k-1)*44}" stroke="{LUZ}" stroke-width="2.5"/>' for k in range(3))
    + txt(80, 114, '+ (convergente)', tam=11, anc='middle') + txt(220, 114, '− (divergente)', tam=11, anc='middle')), 'm'),

 'Conceito: aplicações de lentes': svg('0 0 320 250', 'Usos das lentes: câmera do celular, projetor, lupa e óculos',
    painel(2, 2, 154, 120) + painel(164, 2, 154, 120) + painel(2, 128, 154, 120) + painel(164, 128, 154, 120)
    + '<rect x="40" y="18" width="78" height="84" rx="12" fill="#111"/><circle cx="66" cy="44" r="14" fill="#2d5bff" stroke="#fff" stroke-width="3"/>'
    + anim('<circle cx="66" cy="44" r="5" fill="#fff"/>', 'an-pisca') + txt(79, 114, 'câmera', tam=12, anc='middle')
    + '<rect x="176" y="50" width="54" height="34" rx="6" fill="#555" stroke="#111" stroke-width="2.5"/>' + lente(236, 67, 30, True)
    + '<path d="M244 62L306 22V112L244 72z" fill="#ffd23f" opacity=".6"/>' + txt(241, 114, 'projetor', tam=12, anc='middle')
    + '<circle cx="66" cy="178" r="30" fill="#cfe6ff" stroke="#111" stroke-width="5"/><path d="M88 200l30 30" stroke="#111" stroke-width="9" stroke-linecap="round"/>'
    + anim(txt(66, 186, 'Aa', tam=24, anc='middle'), 'an-pulsa') + txt(79, 242, 'lupa', tam=12, anc='middle')
    + '<circle cx="216" cy="182" r="22" fill="#cfe6ff" stroke="#111" stroke-width="4"/><circle cx="268" cy="182" r="22" fill="#cfe6ff" stroke="#111" stroke-width="4"/><path d="M238 180q4-6 8 0" fill="none" stroke="#111" stroke-width="4"/>'
    + txt(241, 242, 'óculos', tam=12, anc='middle')),
}

VIS['refracao-snell'] = {
 'Conceito: índice de refração': (svg('0 0 300 120', 'A luz é mais lenta na água e no vidro do que no ar: n = c/v',
    painel(2, 2, 296, 116) + barras_h(80, 20, [('ar', 3.0, '#dff4ff', '≈ c'), ('água', 3.0 / 1.33, '#9fd4ff', 'c ÷ 1,33'), ('vidro', 2.0, '#cfe6ff', 'c ÷ 1,5')], 48, 22, 8, 12)), 'm'),

 'Conceito: reflexão total': svg('0 0 320 250', 'Fibra óptica: a luz fica presa no vidro refletindo totalmente nas paredes',
    painel(2, 2, 316, 246) + txt(160, 26, 'fibra óptica', tam=14, anc='middle')
    + '<path d="M20 90H300V150H20z" fill="#cfe6ff" stroke="#111" stroke-width="3"/>'
    + f'<path d="M20 120L50 92L110 148L170 92L230 148L290 92" fill="none" stroke="{LUZ}" stroke-width="5"/>'
    + no_caminho('M20 120L50 92L110 148L170 92L230 148L290 92', f'<circle r="6" fill="{VM}" stroke="#111" stroke-width="2"/>', 3)
    + txt(160, 182, 'acima do ângulo limite, a luz não sai:', tam=12, anc='middle') + txt(160, 200, 'volta toda para dentro', tam=12, anc='middle')
    + txt(160, 234, 'água 49° · vidro 42° · diamante 24°', tam=12, anc='middle')),

 'Conceito: refração no dia a dia': svg('0 0 320 250', 'Lápis parece quebrado na água; a piscina parece mais rasa; o prisma separa as cores',
    painel(2, 2, 316, 246, CEU) + '<rect x="40" y="110" width="160" height="120" fill="#9fd4ff" stroke="#111" stroke-width="3"/>'
    + '<path d="M60 40L120 110" stroke="#ff9f43" stroke-width="10" stroke-linecap="round"/><path d="M120 110L168 170" stroke="#ff9f43" stroke-width="10" stroke-linecap="round" opacity=".35"/>'
    + '<path d="M120 110L176 150" stroke="#ff9f43" stroke-width="10" stroke-linecap="round"/>'
    + txt(120, 244, 'parece quebrado', tam=12, anc='middle') + txt(150, 200, 'real', tam=11)
    + '<path d="M236 120L268 66L300 120z" fill="#dff4ff" stroke="#111" stroke-width="3"/>'
    + ''.join(f'<path d="M278 {100+k*2}L310 {108+10*k}" stroke="{c}" stroke-width="4"/>' for k, c in enumerate(['#ff3b30', '#ffd23f', '#34c759', '#2d5bff']))
    + raio(214, 104, 254, 98, '#fff', 3, False) + txt(268, 160, 'dispersão', tam=12, anc='middle')),
}

VIS['olho-defeitos-visao'] = {
 'Conceito: cuidados': svg('0 0 320 250', 'Óculos só desviam a luz para a imagem cair na retina; receita em dioptrias: negativo para miopia, positivo para hipermetropia',
    painel(2, 2, 316, 246)
    + '<circle cx="210" cy="110" r="60" fill="#fff" stroke="#111" stroke-width="3"/><path d="M152 92q-6 18 0 36" fill="none" stroke="#111" stroke-width="3"/>'
    + '<ellipse cx="166" cy="110" rx="8" ry="22" fill="#cfe6ff" stroke="#111" stroke-width="2"/><path d="M262 76q12 34 0 68" fill="none" stroke="#ff4f3a" stroke-width="5"/>'
    + txt(282, 72, 'retina', VM, 12) + lente(100, 110, 80, False)
    + ''.join(f'<path d="M14 {84+26*k}H96" stroke="{LUZ}" stroke-width="3"/>' for k in range(3))
    + f'<path d="M104 84L166 96L268 110M104 136L166 124L268 110M104 110H268" fill="none" stroke="{LUZ}" stroke-width="3"/>'
    + anim(f'<circle cx="268" cy="110" r="6" fill="{VM}"/>', 'an-pulsa')
    + txt(100, 170, 'lente', tam=12, anc='middle') + txt(160, 212, 'receita: − miopia · + hipermetropia', tam=13, anc='middle')
    + txt(160, 232, 'e presbiopia', tam=13, anc='middle')),
}

# ------------------------------------------------------------------ astronomia
def terra(x, y, r=20):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#2d7bff" stroke="#111" stroke-width="2.5"/>'
            f'<path d="M{x-r*.6} {y-r*.3}q{r*.3} {-r*.5} {r*.7} {-r*.2}q{r*.1} {r*.4} {-r*.2} {r*.6}q{-r*.4} {r*.1} {-r*.5} {-r*.4}zM{x+r*.1} {y+r*.2}q{r*.5} {-r*.1} {r*.6} {r*.3}q{-r*.2} {r*.4} {-r*.6} {r*.2}z" fill="#11a36a"/>')

def lua(x, y, r=9, fase=None):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ddd" stroke="#111" stroke-width="2"/>'

def estrela(x, y, r, cor):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{cor}" stroke="#111" stroke-width="2"/>'

def ceu(w=320, h=250):
    pts = [(23, 31), (71, 18), (140, 40), (210, 22), (282, 36), (40, 120), (300, 110), (18, 210), (120, 230), (260, 226), (190, 140), (90, 70)]
    return f'<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="12" fill="#14163a" stroke="#111" stroke-width="3"/>' + ''.join(
        f'<circle cx="{x}" cy="{y}" r="1.6" fill="#fff" class="an-pisca an-d{k%3+1}"/>' for k, (x, y) in enumerate(pts))

def txtb(x, y, t, tam=12, anc='middle', cor='#111'):
    """Texto sobre fundo escuro: plaquinha clara (o CSS força texto escuro)."""
    w = len(t) * tam * .56 + 10
    x0 = x - w / 2 if anc == 'middle' else (x - w if anc == 'end' else x - 5)
    return f'<rect x="{x0:.1f}" y="{y-tam-1}" width="{w:.1f}" height="{tam+7}" rx="4" fill="#fff4d6"/>' + txt(x, y, t, cor, tam, anc=anc)

VIS['evolucao-estelar'] = {
 'Conceito: massa e tempo de vida': (svg('0 0 300 120', 'Estrela de pouca massa: vida longa; estrela de muita massa: mais quente, mais brilhante, vida curta',
    painel(2, 2, 296, 116) + anim(estrela(70, 54, 18, '#ffb347'), 'an-pulsa') + anim(estrela(220, 54, 34, '#9fd4ff'), 'an-pulsa')
    + txt(70, 100, 'Sol: ≈ 10 bi anos', tam=12, anc='middle') + txt(220, 108, '8 M☉: ≈ 55 mi anos', tam=12, anc='middle')), 'm'),

 'Conceito: origem dos elementos': svg('0 0 320 250', 'Ciclo da matéria: estrela fabrica elementos, explode em supernova, o material forma nova nuvem, de onde nascem o Sol, a Terra e a vida',
    ceu() + anim(estrela(70, 70, 26, '#ffb347'), 'an-pulsa') + txtb(70, 120, 'fusão até o ferro')
    + anim(''.join(f'<path d="M250 70L{250+40*math.cos(a):.1f} {70+40*math.sin(a):.1f}" stroke="{LUZ}" stroke-width="4" stroke-linecap="round"/>' for a in [k * math.pi / 5 for k in range(10)]), 'an-pulsa')
    + estrela(250, 70, 10, '#fff') + txtb(250, 128, 'supernova: ouro...')
    + '<ellipse cx="250" cy="190" rx="50" ry="26" fill="#ffb3a8" opacity=".6"/>' + txtb(250, 230, 'nova nuvem')
    + terra(80, 190, 22) + estrela(124, 176, 9, LUZ) + txtb(80, 236, 'Sol, Terra, vida')
    + seta(104, 70, 210, 70, '#fff', 3) + seta(250, 134, 250, 158, '#fff', 3) + seta(196, 192, 134, 192, '#fff', 3) + seta(70, 164, 70, 100, '#fff', 3)),

 'Física hoje: estrelas de nêutrons': svg('0 0 320 250', 'Estrela de nêutrons: cerca de 20 quilômetros de diâmetro, girando rápido e emitindo feixes; um núcleo denso ainda desconhecido',
    ceu() + anim(f'<path d="M160 125L120 10H200z" fill="{LUZ}" opacity=".55"/><path d="M160 125L120 240H200z" fill="{LUZ}" opacity=".55"/>', 'an-gira')
    + '<circle cx="160" cy="125" r="34" fill="#9fd4ff" stroke="#111" stroke-width="3"/><circle cx="160" cy="125" r="16" fill="#ff4f3a" opacity=".85"/>'
    + txtb(160, 130, '?', 16) + txtb(80, 236, 'cerca de 20 km', 12) + txtb(240, 236, 'interior: ainda sem resposta', 11)),
}

VIS['fusao-fissao'] = {
 'Conceito: energia do núcleo': (svg('0 0 300 120', 'Depois da reação nuclear a massa total fica um pouco menor; a diferença vira energia',
    painel(2, 2, 296, 116) + '<path d="M40 90H120M180 90H260M80 90V100M220 90V100" stroke="#111" stroke-width="3"/>'
    + f'<rect x="54" y="40" width="52" height="50" fill="{AZ}" stroke="#111" stroke-width="2"/><rect x="194" y="46" width="52" height="44" fill="{AZ}" stroke="#111" stroke-width="2"/>'
    + anim(faisca(250, 30, 1.2), 'an-pulsa') + txt(80, 114, 'antes', tam=12, anc='middle') + txt(220, 114, 'depois: massa menor', tam=12, anc='middle')
    + seta(124, 64, 172, 64, PR, 3)), 'm'),
}

VIS['gravitacao-universal'] = {
 'Conceito: gravitação universal': (svg('0 0 300 120', 'Duas massas se atraem com forças iguais e opostas ao longo da linha entre os centros',
    painel(2, 2, 296, 116) + '<circle cx="70" cy="56" r="30" fill="#c9b79c" stroke="#111" stroke-width="3"/><circle cx="230" cy="56" r="16" fill="#9fd4ff" stroke="#111" stroke-width="3"/>'
    + anim(seta(102, 56, 140, 56, PR, 4) + seta(212, 56, 174, 56, PR, 4), 'an-pulsa') + txt(70, 62, 'm₁', tam=14, anc='middle') + txt(230, 62, 'm₂', tam=12, anc='middle')
    + '<path d="M70 98H230" stroke="#111" stroke-width="2"/>' + txt(150, 114, 'd', tam=14, anc='middle')), 'm'),

 'A Lua está caindo': (svg('0 0 300 120', 'Canhão de Newton: quanto mais rápido o lançamento, mais longe o projétil cai, até cair em volta da Terra',
    painel(2, 2, 296, 116) + terra(150, 86, 34) + '<path d="M150 52V40" stroke="#111" stroke-width="4"/>'
    + ''.join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.5" stroke-dasharray="4 4"/>' for d, c in (('M150 40Q170 40 176 62', VM), ('M150 40Q200 40 184 98', '#ff9f43'), ('M150 40A46 46 0 1 1 150 132', VD)))
    + no_caminho('M150 40A46 46 0 1 1 104 86A46 46 0 0 1 150 40', '<circle r="4" fill="#111"/>', 4) + txt(240, 30, 'rápido o bastante:', tam=11, anc='middle') + txt(240, 44, 'órbita', VD, 12, anc='middle')), 'm'),
}

ELIPSE = 'M290 125A130 80 0 0 1 30 125A130 80 0 0 1 290 125'
VIS['leis-kepler'] = {
 '2ª lei: áreas iguais': svg('0 0 320 250', 'Áreas iguais em tempos iguais: perto do Sol o planeta anda mais rápido, longe anda mais devagar',
    painel(2, 2, 316, 246) + '<ellipse cx="160" cy="125" rx="130" ry="80" fill="none" stroke="#111" stroke-width="2"/>'
    + '<path d="M57.5 125L290 125A130 80 0 0 0 281.9 97.2z" fill="#ffd23f" opacity=".7" stroke="#111" stroke-width="1.5"/>'
    + '<path d="M57.5 125L30 125A130 80 0 0 0 138.7 203.9z" fill="#ffd23f" opacity=".7" stroke="#111" stroke-width="1.5"/>'
    + sol(57.5, 125, 14)
    + '<g><circle r="8" fill="#2d7bff" stroke="#111" stroke-width="2"/><animateMotion dur="6s" repeatCount="indefinite" path="' + ELIPSE + '" keyPoints="0.0000;0.0178;0.0361;0.0560;0.0779;0.1030;0.1316;0.1645;0.2033;0.2494;0.3063;0.3817;0.5000;0.6183;0.6937;0.7506;0.7967;0.8355;0.8684;0.8970;0.9221;0.9440;0.9639;0.9822;1.0000" keyTimes="0.0000;0.0417;0.0833;0.1250;0.1667;0.2083;0.2500;0.2917;0.3333;0.3750;0.4167;0.4583;0.5000;0.5417;0.5833;0.6250;0.6667;0.7083;0.7500;0.7917;0.8333;0.8750;0.9167;0.9583;1.0000" calcMode="linear"/></g>'
    + txt(14, 40, 'perto: rápido', VM, 13) + txt(262, 60, 'longe: devagar', AZ, 13, anc='middle')
    + txt(160, 236, 'áreas amarelas: mesmo tempo', tam=13, anc='middle')),

 'Conceito: 3ª lei de Kepler': (svg('0 0 300 120', 'Órbitas maiores têm períodos mais longos: planetas internos giram mais rápido',
    painel(2, 2, 296, 116) + sol(60, 60, 10) + ''.join(f'<circle cx="60" cy="60" r="{r}" fill="none" stroke="#111" stroke-width="1.5"/>' for r in (22, 40, 58))
    + ''.join(no_caminho(f'M{60+r} 60A{r} {r} 0 1 1 {60-r} 60A{r} {r} 0 1 1 {60+r} 60', f'<circle r="5" fill="{c}" stroke="#111" stroke-width="1.5"/>', t) for r, c, t in ((22, VM, 1.6), (40, '#2d7bff', 4.3), (58, '#ff9f43', 8.1)))
    + txt(200, 54, 'T² / a³', tam=18, anc='middle') + txt(200, 80, 'igual para todos', tam=12, anc='middle')), 'm'),
}

VIS['materia-energia-escura'] = {
 'Conceito: velocidade e massa': (svg('0 0 300 120', 'No Sistema Solar, planetas longe do Sol andam mais devagar: Terra cerca de 30 km/s, Netuno cerca de 5 km/s',
    painel(2, 2, 296, 116) + '<path d="M30 100V16M30 100H284" stroke="#111" stroke-width="2"/>' + f'<path d="M40 24Q90 84 280 94" fill="none" stroke="{AZ}" stroke-width="4"/>'
    + '<circle cx="62" cy="48" r="6" fill="#2d7bff" stroke="#111" stroke-width="2"/><circle cx="270" cy="93" r="6" fill="#4cc9f0" stroke="#111" stroke-width="2"/>'
    + txt(70, 42, 'Terra 30 km/s', tam=11) + txt(270, 80, 'Netuno 5 km/s', tam=11, anc='end') + txt(24, 20, 'v', tam=12, anc='end') + txt(284, 114, 'distância', tam=11, anc='end')), 'm'),

 'Conceito: matéria escura': svg('0 0 320 250', 'Curva de rotação de galáxia: o esperado cai com a distância, o medido fica quase plano; um halo invisível envolve a galáxia',
    painel(2, 2, 316, 246) + '<path d="M40 210V30M40 210H300" stroke="#111" stroke-width="2.5"/>' + txt(34, 36, 'v', tam=14, anc='end') + txt(300, 230, 'distância ao centro', tam=12, anc='end')
    + f'<path d="M42 200Q70 60 110 80T296 170" fill="none" stroke="#999" stroke-width="3" stroke-dasharray="7 6"/>' + txt(230, 182, 'esperado (só o que brilha)', '#666', 11, anc='middle')
    + f'<path d="M42 200Q70 60 110 72T296 66" fill="none" stroke="{VM}" stroke-width="5"/>' + txt(220, 56, 'medido: quase plano', VM, 13, anc='middle')
    + anim(''.join(f'<circle cx="{110+40*k}" cy="{72-0.4*k}" r="5" fill="{VM}" stroke="#111" stroke-width="1.5"/>' for k in range(5)), 'an-pisca')
    + txt(170, 120, 'há massa invisível:', tam=12, anc='middle') + txt(170, 136, 'matéria escura', tam=13, anc='middle')),
}

VIS['modelos-cosmologicos'] = {
 'Conceito: lei de Hubble-Lemaître': (svg('0 0 300 120', 'Galáxias mais distantes se afastam mais rápido: o espaço estica',
    painel(2, 2, 296, 116) + ''.join(anim(f'<ellipse cx="{60+70*k}" cy="56" rx="10" ry="5" fill="#9b59ff" stroke="#111" stroke-width="1.5"/>', 'an-vaivem', f'--dx:{3+5*k}px') for k in range(4))
    + '<circle cx="30" cy="56" r="6" fill="#2d7bff" stroke="#111" stroke-width="2"/>' + txt(30, 82, 'nós', tam=11, anc='middle')
    + ''.join(seta(70 + 70 * k, 30, 70 + 70 * k + 8 + 12 * k, 30, VM, 2.5) for k in range(4)) + txt(150, 108, 'mais longe → mais rápido', tam=12, anc='middle')), 'm'),

 'Conceito: modelo atual': svg('0 0 320 250', 'Linha do tempo do Universo: início quente e denso há 13,8 bilhões de anos, radiação de fundo, galáxias, expansão acelerando até hoje',
    painel(2, 2, 316, 246) + '<path d="M30 140L290 70V210z" fill="#ffe7a8" stroke="#111" stroke-width="2.5"/>'
    + anim('<circle cx="30" cy="140" r="10" fill="#ff4f3a" stroke="#111" stroke-width="2"/>', 'an-pulsa')
    + '<path d="M70 111V169" stroke="#ff9f43" stroke-width="5"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="3.5" fill="#9b59ff"/>' for x, y in ((150, 120), (170, 158), (220, 100), (240, 170), (270, 140)))
    + txt(30, 176, 'início', tam=12, anc='middle') + txt(60, 106, 'radiação de fundo', tam=11) + txt(220, 236, 'hoje: 13,8 bi anos', tam=12, anc='middle')
    + txt(160, 40, 'expandindo e esfriando', tam=14, anc='middle') + txt(250, 62, 'acelerando', VM, 12, anc='middle')),
}

VIS['satelites'] = {
 'Velocidade para ficar em órbita': (svg('0 0 300 120', 'Satélite em órbita circular: a gravidade aponta para o centro e faz o papel de força centrípeta',
    painel(2, 2, 296, 116) + terra(110, 60, 28) + '<circle cx="110" cy="60" r="50" fill="none" stroke="#111" stroke-width="1.5" stroke-dasharray="4 4"/>'
    + no_caminho('M160 60A50 50 0 1 1 60 60A50 50 0 1 1 160 60', '<rect x="-6" y="-4" width="12" height="8" fill="#ddd" stroke="#111" stroke-width="1.5"/>' + seta(0, -8, 0, -24, AZ, 2.5) + seta(-8, 0, -24, 0, VD, 2.5), 5, 0, True)
    + txt(236, 50, 'verde: gravidade', VD, 11, anc='middle') + txt(236, 68, 'azul: velocidade', AZ, 11, anc='middle')), 'm'),

 'Velocidade de escape': (svg('0 0 300 120', 'Lançado devagar volta; a 11,2 km/s não volta mais',
    painel(2, 2, 296, 116) + '<path d="M2 104H298" stroke="#11a36a" stroke-width="6"/>'
    + no_caminho('M60 100Q60 30 60 100', '<circle r="5" fill="#ff4f3a" stroke="#111" stroke-width="1.5"/>', 2.5)
    + no_caminho('M200 100L200 0', '<circle r="5" fill="#11a36a" stroke="#111" stroke-width="1.5"/>', 2)
    + txt(80, 40, 'devagar: volta', VM, 12) + txt(212, 40, '11,2 km/s:', VD, 12) + txt(212, 56, 'não volta', VD, 12)), 'm'),
}

VIS['sistema-solar-mares'] = {
 'As fases da Lua': svg('0 0 320 250', 'Lua em quatro posições em volta da Terra, com o Sol à direita; a metade iluminada sempre voltada para o Sol',
    ceu() + sol(296, 125, 14) + ''.join(raio(260, 30 + 60 * k, 236, 30 + 60 * k, LUZ, 2, False) for k in range(4))
    + terra(130, 125, 18) + '<circle cx="130" cy="125" r="80" fill="none" stroke="#fff" stroke-width="1.5" stroke-dasharray="4 5"/>'
    + ''.join(f'<circle cx="{x}" cy="{y}" r="13" fill="#444" stroke="#111" stroke-width="2"/><path d="M{x} {y-13}A13 13 0 0 1 {x} {y+13}z" fill="#eee"/>' for x, y in ((210, 125), (130, 45), (50, 125), (130, 205)))
    + txtb(210, 156, 'nova', 11) + txtb(160, 42, 'crescente', 11, 'start') + txtb(50, 156, 'cheia', 11) + txtb(160, 214, 'minguante', 11, 'start')
    + txtb(130, 236, 'ciclo: cerca de 29,5 dias', 12)),

 'Por que existem marés?': svg('0 0 320 250', 'A Lua puxa mais o lado próximo da Terra e menos o lado oposto: formam-se dois bojos de água',
    painel(2, 2, 316, 246, CEU) + anim('<ellipse cx="120" cy="125" rx="86" ry="62" fill="#9fd4ff" stroke="#111" stroke-width="2.5"/>', 'an-pulsa')
    + terra(120, 125, 56) + lua(290, 125, 14) + txt(290, 160, 'Lua', tam=12, anc='middle')
    + seta(176, 125, 206, 125, VM, 5) + seta(132, 104, 150, 104, VM, 3.5) + seta(66, 125, 74, 125, VM, 2.5)
    + txt(212, 110, 'puxa mais', VM, 11) + txt(30, 40, 'puxa menos', VM, 11) + txt(120, 230, 'dois bojos de água', tam=13, anc='middle')),

 'Sizígia e quadratura': svg('0 0 320 250', 'Sizígia: Sol, Terra e Lua alinhados, marés maiores; quadratura: Lua em ângulo reto, marés menores',
    painel(2, 2, 316, 120) + painel(2, 128, 316, 120)
    + sol(30, 62, 12) + '<ellipse cx="160" cy="62" rx="44" ry="26" fill="#9fd4ff" stroke="#111" stroke-width="2"/>' + terra(160, 62, 20) + lua(250, 62, 9)
    + txt(160, 112, 'alinhados: marés vivas (maiores)', VD, 12, anc='middle')
    + sol(30, 188, 12) + '<ellipse cx="160" cy="188" rx="30" ry="30" fill="#9fd4ff" stroke="#111" stroke-width="2"/>' + terra(160, 188, 20) + lua(160, 146, 9)
    + txt(236, 192, 'ângulo reto:', tam=12, anc='middle') + txt(236, 208, 'marés mortas', AZ, 12, anc='middle') + txt(236, 224, '(menores)', AZ, 12, anc='middle')),
}
