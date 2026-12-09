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

# ------------------------------------------------------------------ termologia (aulas escritas à mão)
QUENTE, FRIO = '#ff4f3a', '#2d5bff'

def chama(x, y, esc=1):
    return anim(f'<path d="M{x} {y}c{-14*esc} {-10*esc} {-10*esc} {-26*esc} 0 {-40*esc}c{4*esc} {14*esc} {14*esc} {16*esc} {10*esc} {30*esc}c{-2*esc} {6*esc} {-6*esc} {10*esc} {-10*esc} {10*esc}z" fill="#ff9f43" stroke="#111" stroke-width="2.5"/>', 'an-pulsa')

def termometro(x, y, h=110, nivel=.5, cor=QUENTE):
    t = y + h - 14 - (h - 30) * nivel
    return (f'<rect x="{x-8}" y="{y}" width="16" height="{h}" rx="8" fill="#fff" stroke="#111" stroke-width="2.5"/>'
            f'<circle cx="{x}" cy="{y+h}" r="13" fill="{cor}" stroke="#111" stroke-width="2.5"/>'
            + anim(f'<rect x="{x-4}" y="{t:.1f}" width="8" height="{y+h-t:.1f}" fill="{cor}"/>', 'an-sobe', '--dy:3px'))

def becker(x, y, w=70, h=80, agua=.6, cor='#9fd4ff'):
    return (f'<rect x="{x}" y="{y+h*(1-agua)}" width="{w}" height="{h*agua}" fill="{cor}"/>'
            f'<path d="M{x} {y}V{y+h}H{x+w}V{y}" fill="none" stroke="#111" stroke-width="3"/>')

def graf(x, y, w, h, xl='', yl=''):
    return (f'<path d="M{x} {y}V{y+h}H{x+w}" fill="none" stroke="#111" stroke-width="2.5"/>'
            + txt(x - 4, y + 8, yl, tam=12, anc='end') + txt(x + w, y + h + 16, xl, tam=12, anc='end'))

def pistao(x, y, w, h, pos=.5, n=10, anima=True):
    """Cilindro com êmbolo; pos = fração da altura ocupada pelo gás (de baixo)."""
    yy = y + h * (1 - pos)
    emb = f'<rect x="{x+3}" y="{yy-10:.1f}" width="{w-6}" height="10" fill="#555" stroke="#111" stroke-width="2"/><rect x="{x+w/2-4}" y="{y-14}" width="8" height="{yy-y+4:.1f}" fill="#555"/>'
    gas = ''.join(no_caminho(f'M{x+8+(k*37)%(w-16)} {y+h-6}L{x+8+(k*53)%(w-16)} {yy+4:.1f}L{x+w-8-(k*29)%(w-16)} {y+h-10}', f'<circle r="3.5" fill="{QUENTE}"/>', 1.2 + .15 * k, k * .3) for k in range(n)) if anima else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="#111" stroke-width="3"/>' + gas + emb

VIS['calor-latente-fases'] = {
 'Durante uma transição de primeira ordem': svg('0 0 320 250', 'Gelo derretendo sobre a chama: o termômetro fica parado em 0 graus enquanto há gelo e água juntos',
    painel(2, 2, 316, 246) + becker(80, 70, 120, 110, .7) + ''.join(anim(f'<rect x="{96+34*k}" y="{100+(k%2)*24}" width="26" height="22" rx="4" fill="#e9f7ff" stroke="#111" stroke-width="2"/>', f'an-sobe an-d{k+1}', '--dy:3px') for k in range(3))
    + chama(140, 226, 1) + termometro(240, 50, 130, .35, FRIO) + txt(262, 130, '0 °C', tam=15) + txt(262, 150, 'parado', tam=12)
    + txt(140, 34, 'gelo + água: T constante', tam=14, anc='middle')),
 'A energia para transformar uma massa': svg('0 0 320 250', 'Fusão e vaporização recebem energia; solidificação e condensação cedem energia',
    painel(2, 2, 316, 246) + ''.join(f'<rect x="{20+102*k}" y="100" width="76" height="50" rx="10" fill="{c}" stroke="#111" stroke-width="3"/>' + txt(58 + 102 * k, 130, t, tam=13, anc='middle')
                                    for k, (t, c) in enumerate([('sólido', '#e9f7ff'), ('líquido', '#9fd4ff'), ('gás', '#f3f3f3')]))
    + seta(96, 92, 124, 92, QUENTE, 4) + seta(198, 92, 226, 92, QUENTE, 4) + seta(124, 160, 96, 160, FRIO, 4) + seta(226, 160, 198, 160, FRIO, 4)
    + txt(110, 74, 'fusão', QUENTE, 12, anc='middle') + txt(212, 74, 'vaporização', QUENTE, 12, anc='middle')
    + txt(110, 184, 'solidificação', FRIO, 12, anc='middle') + txt(212, 204, 'condensação', FRIO, 12, anc='middle')
    + txt(160, 36, '→ recebe energia', QUENTE, 13, anc='middle') + txt(160, 236, '← cede energia', FRIO, 13, anc='middle')),
 'Quanto já mudou de fase?': svg('0 0 320 250', 'Metade da energia necessária transforma metade da massa',
    painel(2, 2, 316, 246) + txt(160, 34, 'metade da energia → metade da massa', tam=13, anc='middle')
    + '<rect x="40" y="70" width="240" height="40" fill="#fff" stroke="#111" stroke-width="3"/>' + anim(f'<rect x="40" y="70" width="120" height="40" fill="{QUENTE}"/>', 'an-pisca') + txt(160, 130, 'energia fornecida: Q', tam=12, anc='middle')
    + becker(70, 150, 180, 80, 1, '#e9f7ff') + f'<rect x="70" y="150" width="90" height="80" fill="#9fd4ff"/>' + '<path d="M70 150V230H250V150" fill="none" stroke="#111" stroke-width="3"/>'
    + txt(115, 196, 'água', tam=13, anc='middle') + txt(205, 196, 'gelo', tam=13, anc='middle')),
 'O eixo horizontal faz diferença': svg('0 0 320 250', 'Curva de aquecimento com patamares de fusão e ebulição; com potência constante, Q e tempo dão a mesma forma',
    painel(2, 2, 316, 246) + graf(46, 30, 250, 180, 'Q ou tempo', 'T')
    + f'<path d="M46 190L90 160H150L180 100H260L290 50" fill="none" stroke="{QUENTE}" stroke-width="4"/>'
    + no_caminho('M46 190L90 160H150L180 100H260L290 50', f'<circle r="6" fill="#111"/>', 6)
    + txt(120, 152, 'fusão', tam=12, anc='middle') + txt(220, 92, 'ebulição', tam=12, anc='middle') + txt(180, 238, 'Q = P · Δt', tam=13, anc='middle')),
 'Sensível mais latente numa troca': svg('0 0 320 250', 'Recipiente isolado com gelo e água: a água quente cede energia, o gelo derrete',
    painel(2, 2, 316, 246) + '<rect x="50" y="40" width="220" height="180" rx="10" fill="#ffe2b8" stroke="#111" stroke-width="3"/>' + txt(160, 236, 'recipiente isolado', tam=12, anc='middle')
    + becker(70, 70, 180, 130, .75) + ''.join(anim(f'<rect x="{110+50*k}" y="{110+(k%2)*20}" width="30" height="26" rx="4" fill="#e9f7ff" stroke="#111" stroke-width="2"/>', f'an-sobe an-d{k+1}', '--dy:3px') for k in range(2))
    + seta(96, 170, 120, 146, QUENTE, 3) + seta(220, 176, 196, 152, QUENTE, 3) + txt(160, 60, 'água cede · gelo recebe', tam=12, anc='middle')),
}

VIS['calor-sensivel'] = {
 'Calor sensível muda a temperatura': svg('0 0 320 250', 'Mesma energia: água esquenta pouco, areia esquenta mais (calor específico diferente)',
    painel(2, 2, 316, 246) + becker(40, 70, 90, 100, .8) + becker(190, 70, 90, 100, .8, '#e2c48b')
    + chama(85, 222, .8) + chama(235, 222, .8) + termometro(112, 40, 90, .35) + termometro(262, 40, 90, .8)
    + txt(85, 196, 'água', tam=13, anc='middle') + txt(235, 196, 'areia', tam=13, anc='middle')
    + txt(160, 30, 'mesmo Q, mesma massa', tam=13, anc='middle')),
 'A temperatura final não é sempre a média': svg('0 0 320 250', 'Muita água fria e pouca água quente: o equilíbrio fica mais perto da temperatura da maior massa',
    painel(2, 2, 316, 246) + becker(30, 80, 100, 110, .85, '#9fd4ff') + becker(200, 120, 60, 70, .7, '#ffb3a8')
    + txt(80, 70, 'muita água fria', FRIO, 12, anc='middle') + txt(230, 110, 'pouca quente', QUENTE, 12, anc='middle')
    + '<path d="M30 226H290" stroke="#111" stroke-width="3"/>' + ''.join(f'<path d="M{30+26*k} 220v12" stroke="#111" stroke-width="2"/>' for k in range(11))
    + txt(30, 246, '20 °C', FRIO, 11, anc='middle') + txt(290, 246, '80 °C', QUENTE, 11, anc='middle') + txt(160, 214, 'média', '#777', 11, anc='middle')
    + anim('<path d="M90 214l8 14h-16z" fill="#111"/>', 'an-pulsa') + txt(90, 208, 'final', tam=11, anc='middle')),
 'O calorímetro também participa': svg('0 0 320 250', 'Calorímetro: o recipiente também troca energia com a água',
    painel(2, 2, 316, 246) + '<rect x="60" y="50" width="200" height="170" rx="16" fill="#ddd" stroke="#111" stroke-width="3"/>'
    + becker(90, 80, 140, 120, .75) + f'<rect x="86" y="76" width="148" height="128" fill="none" stroke="{QUENTE}" stroke-width="6" class="an-pisca"/>'
    + termometro(160, 20, 100, .55) + txt(160, 238, 'o recipiente (borda vermelha) também esquenta', tam=11, anc='middle')),
}

VIS['dilatacao-termica'] = {
 'A relação linear é uma aproximação': svg('0 0 320 250', 'Barra aquecida aumenta de comprimento: ΔL proporcional a L0 e a ΔT',
    painel(2, 2, 316, 246) + f'<rect x="30" y="70" width="200" height="30" fill="#c9b79c" stroke="#111" stroke-width="3"/>' + txt(130, 60, 'L₀ (frio)', FRIO, 13, anc='middle')
    + anim(f'<rect x="30" y="140" width="230" height="30" fill="#ffb38a" stroke="#111" stroke-width="3"/>', 'an-pisca') + txt(145, 130, 'L = L₀ + ΔL (quente)', QUENTE, 13, anc='middle')
    + '<path d="M230 186V196M260 186V196M230 192H260" stroke="#111" stroke-width="2"/>' + txt(245, 214, 'ΔL', tam=13, anc='middle')
    + ''.join(chama(60 + 60 * k, 236, .6) for k in range(3))),
 'Dilatação impedida não desaparece': svg('0 0 320 250', 'Trilhos e pontes têm juntas de dilatação: folgas que absorvem a expansão',
    painel(2, 2, 316, 246, CEU) + txt(160, 30, 'junta de dilatação', tam=14, anc='middle')
    + f'<rect x="20" y="100" width="130" height="30" fill="#999" stroke="#111" stroke-width="3"/>'
    + anim(f'<rect x="166" y="100" width="134" height="30" fill="#999" stroke="#111" stroke-width="3"/>', 'an-vaivem', '--dx:-4px')
    + '<path d="M150 90V140M166 90V140" stroke="#ff4f3a" stroke-width="2" stroke-dasharray="4 3"/>' + txt(158, 160, 'folga', VM, 12, anc='middle')
    + '<path d="M20 130H300" stroke="#111" stroke-width="0"/>' + ''.join(f'<rect x="{30+40*k}" y="130" width="14" height="10" fill="#8d5524"/>' for k in range(7))
    + txt(160, 210, 'sem folga: a peça empena', tam=13, anc='middle') + '<path d="M60 234Q160 200 260 234" fill="none" stroke="#999" stroke-width="10"/>'),
 'Duas dimensões entram na área': svg('0 0 320 250', 'Chapa quadrada aquecida cresce nas duas direções: β ≈ 2α',
    painel(2, 2, 316, 246) + anim(f'<rect x="80" y="50" width="160" height="160" fill="#ffb38a" stroke="#111" stroke-width="3"/>', 'an-pulsa')
    + f'<rect x="90" y="60" width="140" height="140" fill="#c9b79c" stroke="#111" stroke-width="2" stroke-dasharray="6 5"/>'
    + seta(160, 130, 236, 130, QUENTE, 3) + seta(160, 130, 160, 206, QUENTE, 3) + txt(160, 236, 'cresce em x e em y: β ≈ 2α', tam=13, anc='middle')),
 'Volume real e expansão aparente': svg('0 0 320 250', 'Frasco cheio de líquido aquecido: o líquido dilata mais que o vidro e transborda',
    painel(2, 2, 316, 246) + '<path d="M120 50h80v30l30 40v100H90V120l30-40z" fill="#fff" stroke="#111" stroke-width="3"/>'
    + '<path d="M93 122l30-40h74l30 40v96H93z" fill="#9fd4ff"/>' + anim('<path d="M196 50q14 -6 18 10" fill="none" stroke="#2d5bff" stroke-width="5"/>', 'an-pisca')
    + chama(160, 246, .7) + txt(250, 70, 'transborda:', tam=12) + txt(250, 86, 'aparente', tam=12) + txt(160, 170, 'líquido', tam=13, anc='middle')),
}

VIS['estudo-gases'] = {
 'A equação de estado liga grandezas': svg('0 0 320 250', 'Gás num cilindro com êmbolo: pressão, volume, temperatura e quantidade ligados por pV = nRT',
    painel(2, 2, 316, 246) + pistao(100, 60, 120, 150, .6, 10) + chama(160, 246, .7)
    + txt(250, 100, 'p', tam=18) + txt(250, 130, 'V', tam=18) + txt(250, 160, 'T', tam=18) + txt(250, 190, 'n', tam=18)
    + txt(160, 34, 'pV = nRT', tam=16, anc='middle')),
 'Boyle: uma curva, não uma reta': svg('0 0 320 250', 'Isoterma: gráfico p × V é uma hipérbole; se V dobra, p cai à metade',
    painel(2, 2, 316, 246) + graf(50, 30, 250, 180, 'V', 'p')
    + '<path d="M70 40Q100 160 280 192" fill="none" stroke="#ff4f3a" stroke-width="4"/>' + no_caminho('M70 40Q100 160 280 192', '<circle r="6" fill="#111"/>', 4)
    + '<path d="M60 52L280 196" stroke="#999" stroke-width="2" stroke-dasharray="6 5"/>' + txt(196, 120, 'não é reta', '#777', 12)
    + txt(180, 236, 'V dobra → p cai à metade', tam=13, anc='middle')),
 'Volume acompanha T absoluta': svg('0 0 320 250', 'Isobárica: aquecendo de 300 K para 450 K o êmbolo sobe e o volume aumenta 1,5 vez',
    painel(2, 2, 316, 246) + pistao(40, 70, 90, 140, .45, 6) + anim(pistao(190, 70, 90, 140, .68, 8), '') + chama(235, 246, .7)
    + txt(85, 60, '300 K', FRIO, 14, anc='middle') + txt(235, 60, '450 K', QUENTE, 14, anc='middle') + txt(160, 140, 'V × 1,5', tam=14, anc='middle')),
 'Pressão acompanha T absoluta': svg('0 0 320 250', 'Isocórica: recipiente rígido aquecido; partículas batem mais forte nas paredes e a pressão aumenta',
    painel(2, 2, 316, 246) + f'<rect x="80" y="50" width="160" height="150" rx="12" fill="#fff" stroke="#111" stroke-width="5"/>'
    + ''.join(no_caminho(f'M{90+(k*31)%140} {60+(k*47)%130}L{230-(k*23)%140} {190-(k*37)%130}L{90+(k*41)%140} {190-(k*19)%130}z', f'<circle r="4" fill="{QUENTE}"/>', .9 + .1 * k, k * .2) for k in range(10))
    + chama(160, 240, .7) + '<circle cx="280" cy="40" r="16" fill="#fff" stroke="#111" stroke-width="3"/>' + anim('<path d="M280 40L290 30" stroke="#ff4f3a" stroke-width="3"/>', 'an-balanca')
    + '<path d="M240 60H264" stroke="#111" stroke-width="3"/>' + txt(280, 76, 'p sobe', tam=12, anc='middle')),
 'Quando p, V e T mudam juntos': svg('0 0 320 250', 'Balão meteorológico sobe: a pressão de fora cai, a temperatura cai e o volume aumenta',
    painel(2, 2, 316, 246, CEU) + anim('<circle cx="160" cy="86" r="44" fill="#fff" stroke="#111" stroke-width="3"/><path d="M160 130V180" stroke="#111" stroke-width="2"/><rect x="150" y="180" width="20" height="16" fill="#ffd23f" stroke="#111" stroke-width="2"/>', 'an-sobe', '--dy:8px')
    + txt(160, 230, 'pV/T fica igual (n fixo)', tam=13, anc='middle') + txt(268, 50, 'p ↓', tam=14, anc='middle') + txt(268, 76, 'T ↓', tam=14, anc='middle') + txt(268, 102, 'V ↑', tam=14, anc='middle')),
 'Pressão absoluta não é sempre a do manômetro': svg('0 0 320 250', 'Pneu: o calibrador mede a pressão acima da atmosférica; a absoluta soma a atmosfera',
    painel(2, 2, 316, 246) + '<circle cx="100" cy="130" r="70" fill="#333" stroke="#111" stroke-width="3"/><circle cx="100" cy="130" r="32" fill="#bbb" stroke="#111" stroke-width="3"/>'
    + '<circle cx="236" cy="96" r="38" fill="#fff" stroke="#111" stroke-width="3"/>' + anim('<path d="M236 96L256 74" stroke="#ff4f3a" stroke-width="4"/>', 'an-balanca') + txt(236, 150, 'calibrador', tam=12, anc='middle')
    + txt(236, 182, 'p_abs =', tam=13, anc='middle') + txt(236, 200, 'p_man + p_atm', tam=13, anc='middle')),
 'Temperatura e energia interna': svg('0 0 320 250', 'Gás frio com partículas lentas e gás quente com partículas rápidas: U depende de T',
    painel(2, 2, 154, 246, '#e8f1ff') + painel(164, 2, 154, 246, '#ffe9e4')
    + ''.join(no_caminho(f'M{20+(k*31)%110} {40+(k*47)%150}L{130-(k*23)%110} {200-(k*37)%150}L{20+(k*41)%110} {200-(k*19)%150}z', f'<circle r="5" fill="{FRIO}"/>', 6 + k * .5, k) for k in range(8))
    + ''.join(no_caminho(f'M{182+(k*31)%110} {40+(k*47)%150}L{292-(k*23)%110} {200-(k*37)%150}L{182+(k*41)%110} {200-(k*19)%150}z', f'<circle r="5" fill="{QUENTE}"/>', 1.2 + k * .1, k * .3) for k in range(8))
    + txt(79, 236, 'T baixa: U menor', FRIO, 12, anc='middle') + txt(241, 236, 'T alta: U maior', QUENTE, 12, anc='middle')),
}

VIS['propagacao-calor'] = {
 'Da diferença de temperatura ao fluxo': svg('0 0 320 250', 'Parede com lado quente e lado frio: a energia atravessa por condução, P = kAΔT/L',
    painel(2, 2, 316, 246) + f'<rect x="2" y="2" width="110" height="246" rx="12" fill="#ffe2dc"/><rect x="208" y="2" width="110" height="246" rx="12" fill="#e2ecff"/>'
    + '<rect x="112" y="30" width="96" height="190" fill="#c9b79c" stroke="#111" stroke-width="3"/>'
    + ''.join(fluxo(f'M40 {60+40*k}H280', QUENTE, 4) for k in range(4))
    + txt(56, 30, 'quente', QUENTE, 14, anc='middle') + txt(264, 30, 'frio', FRIO, 14, anc='middle')
    + '<path d="M112 236H208M112 230V242M208 230V242" stroke="#111" stroke-width="2"/>' + txt(160, 248, 'L', tam=12, anc='middle')),
 'Mais espesso transfere menos por segundo': svg('0 0 320 250', 'Parede fina deixa passar mais energia por segundo; parede com o dobro da espessura, a metade',
    painel(2, 2, 316, 120) + painel(2, 128, 316, 120)
    + '<rect x="136" y="20" width="48" height="84" fill="#c9b79c" stroke="#111" stroke-width="3"/>' + ''.join(fluxo(f'M40 {36+22*k}H280', QUENTE, 4) for k in range(4))
    + '<rect x="112" y="146" width="96" height="84" fill="#c9b79c" stroke="#111" stroke-width="3"/>' + ''.join(fluxo(f'M40 {166+40*k}H280', QUENTE, 4) for k in range(2))
    + txt(20, 20, 'L', tam=13) + txt(20, 146, '2L: metade', tam=13)),
 'A troca líquida depende de duas temperaturas': svg('0 0 320 250', 'Corpo quente emite mais radiação do que absorve do ambiente mais frio',
    painel(2, 2, 316, 246, '#e8f1ff') + anim('<circle cx="160" cy="125" r="44" fill="#ff7a59" stroke="#111" stroke-width="3"/>', 'an-pulsa')
    + ''.join(f'<path d="M{160+52*math.cos(a):.1f} {125+52*math.sin(a):.1f}L{160+96*math.cos(a):.1f} {125+96*math.sin(a):.1f}" stroke="{QUENTE}" stroke-width="4" class="an-flui"/>' for a in [k * math.pi / 4 for k in range(8)])
    + ''.join(f'<path d="M{160+110*math.cos(a):.1f} {125+110*math.sin(a):.1f}L{160+60*math.cos(a):.1f} {125+60*math.sin(a):.1f}" stroke="{FRIO}" stroke-width="2" class="an-flui"/>' for a in [k * math.pi / 4 + .39 for k in range(8)])
    + txt(160, 130, 'T', '#fff', 16, anc='middle') + txt(160, 240, 'emite (vermelho) > absorve (azul)', tam=12, anc='middle')),
 'Uma garrafa térmica fecha vários caminhos': svg('0 0 320 250', 'Garrafa térmica: tampa, parede dupla com vácuo e superfície espelhada',
    painel(2, 2, 316, 246) + '<rect x="110" y="20" width="100" height="26" rx="8" fill="#555" stroke="#111" stroke-width="3"/>'
    + '<rect x="96" y="46" width="128" height="190" rx="18" fill="#ddd" stroke="#111" stroke-width="3"/><rect x="112" y="58" width="96" height="166" rx="12" fill="#fff" stroke="#7aa9ff" stroke-width="5"/>'
    + becker(118, 90, 84, 128, .9, '#c46a3b') + txt(250, 34, 'tampa', tam=12) + txt(232, 120, 'vácuo', tam=12) + txt(232, 160, 'espelho', tam=12)
    + anim(''.join(f'<path d="M{140+14*k} 84q-6-8 0-16" fill="none" stroke="#999" stroke-width="2.5"/>' for k in range(3)), 'an-sobe', '--dy:3px')),
 'Duas camadas em série': svg('0 0 320 250', 'Duas camadas em série: o mesmo fluxo atravessa as duas; as resistências térmicas se somam',
    painel(2, 2, 316, 246) + '<rect x="90" y="40" width="60" height="170" fill="#c9b79c" stroke="#111" stroke-width="3"/><rect x="150" y="40" width="80" height="170" fill="#ffe7a8" stroke="#111" stroke-width="3"/>'
    + ''.join(fluxo(f'M30 {70+40*k}H290', QUENTE, 4) for k in range(4))
    + txt(120, 230, 'R₁', tam=14, anc='middle') + txt(190, 230, 'R₂', tam=14, anc='middle') + txt(160, 30, 'R = R₁ + R₂', tam=14, anc='middle')),
}

VIS['temperatura-escalas'] = {
 'Converter é relacionar intervalos': svg('0 0 320 250', 'Termômetros Celsius e Fahrenheit lado a lado: 0 °C = 32 °F e 100 °C = 212 °F; 100 divisões contra 180',
    painel(2, 2, 316, 246) + termometro(110, 30, 180, .6) + termometro(210, 30, 180, .6)
    + '<path d="M80 60H240M80 186H240" stroke="#111" stroke-width="2" stroke-dasharray="5 4"/>'
    + txt(76, 64, '100 °C', tam=12, anc='end') + txt(76, 190, '0 °C', tam=12, anc='end') + txt(244, 64, '212 °F', tam=12) + txt(244, 190, '32 °F', tam=12)
    + txt(110, 240, '100 partes', tam=12, anc='middle') + txt(210, 240, '180 partes', tam=12, anc='middle')),
 'Intervalo não recebe o deslocamento 273,15': svg('0 0 320 250', 'De 20 °C a 30 °C: variação de 10 °C, que é também 10 K',
    painel(2, 2, 316, 246) + termometro(90, 40, 160, .4) + termometro(230, 40, 160, .4)
    + '<path d="M120 120V90M260 120V90" stroke="#111" stroke-width="2"/>' + seta(120, 120, 120, 92, QUENTE, 3) + seta(260, 120, 260, 92, QUENTE, 3)
    + txt(126, 110, '+10 °C', QUENTE, 13) + txt(266, 110, '+10 K', QUENTE, 13)
    + txt(90, 236, '20 → 30 °C', tam=12, anc='middle') + txt(230, 236, '293 → 303 K', tam=12, anc='middle')),
}

VIS['termodinamica'] = {
 'O sinal do trabalho tem significado': svg('0 0 320 250', 'Gás se expande e empurra o êmbolo: trabalho positivo; comprimido, trabalho negativo',
    painel(2, 2, 316, 246) + pistao(40, 70, 90, 140, .7, 8) + pistao(190, 70, 90, 140, .35, 8)
    + seta(85, 52, 85, 26, VD, 4) + seta(235, 60, 235, 94, VM, 4)
    + txt(85, 236, 'expansão: W > 0', VD, 12, anc='middle') + txt(235, 236, 'compressão: W < 0', VM, 12, anc='middle')),
 'Primeira lei: declare a convenção': svg('0 0 320 250', 'Primeira lei: o calor que entra vira trabalho realizado e aumento da energia interna',
    painel(2, 2, 316, 246) + pistao(110, 80, 100, 120, .55, 8) + chama(160, 236, .7)
    + seta(60, 160, 104, 160, QUENTE, 5) + txt(56, 150, 'Q entra', QUENTE, 13, anc='middle')
    + seta(160, 56, 160, 24, VD, 5) + txt(200, 40, 'W sai', VD, 13) + txt(250, 160, 'ΔU', tam=16) + txt(160, 236, '', tam=1)),
 'U: quando podemos usar 3nRT/2?': svg('0 0 320 250', 'Gás monoatômico: partículas simples, energia de agitação proporcional a T',
    painel(2, 2, 316, 246) + '<rect x="40" y="40" width="240" height="160" rx="12" fill="#fff" stroke="#111" stroke-width="3"/>'
    + ''.join(no_caminho(f'M{50+(k*37)%220} {50+(k*47)%140}L{270-(k*23)%220} {190-(k*37)%140}L{50+(k*41)%220} {190-(k*19)%140}z', f'<circle r="6" fill="{AZ}" stroke="#111" stroke-width="1.5"/>', 1.6 + .2 * k, k * .3) for k in range(10))
    + txt(160, 232, 'monoatômico: U = (3/2) nRT', tam=13, anc='middle')),
 'Voltar ao estado inicial zera ΔU': svg('0 0 320 250', 'Ciclo fechado no gráfico p × V: área interna é o trabalho líquido; voltar ao início zera ΔU',
    painel(2, 2, 316, 246) + graf(50, 30, 250, 180, 'V', 'p')
    + '<path d="M90 70H250V170H90z" fill="#ffd23f" opacity=".55" stroke="#111" stroke-width="3"/>'
    + no_caminho('M90 70H250V170H90z', '<circle r="7" fill="#ff4f3a" stroke="#111" stroke-width="2"/>', 5)
    + txt(170, 126, 'área = W líquido', tam=13, anc='middle') + txt(170, 238, 'horário: W > 0', tam=12, anc='middle')),
 'Kelvin é indispensável no limite de Carnot': svg('0 0 320 250', 'Máquina térmica entre fonte quente e fonte fria: parte do calor vira trabalho, o resto vai para a fonte fria',
    painel(2, 2, 316, 246) + '<rect x="90" y="14" width="140" height="40" rx="8" fill="#ff7a59" stroke="#111" stroke-width="3"/>' + txt(160, 40, 'quente: T_q (K)', tam=13, anc='middle')
    + '<rect x="90" y="196" width="140" height="40" rx="8" fill="#9fd4ff" stroke="#111" stroke-width="3"/>' + txt(160, 222, 'fria: T_f (K)', tam=13, anc='middle')
    + anim('<circle cx="160" cy="125" r="34" fill="#ddd" stroke="#111" stroke-width="3"/><path d="M140 125h40M160 105v40" stroke="#111" stroke-width="4"/>', 'an-gira')
    + fluxo('M160 56V90', QUENTE, 7) + fluxo('M160 160V194', FRIO, 5) + fluxo('M196 125H290', VD, 5) + txt(250, 116, 'W', VD, 15)),
 'COP não é rendimento térmico': svg('0 0 320 250', 'Geladeira: retira calor de dentro (frio) com trabalho do motor e joga mais calor para fora',
    painel(2, 2, 316, 246) + '<rect x="100" y="20" width="120" height="210" rx="12" fill="#fff" stroke="#111" stroke-width="3"/><path d="M100 110H220" stroke="#111" stroke-width="3"/>'
    + '<rect x="114" y="34" width="92" height="64" fill="#9fd4ff"/>' + fluxo('M160 96V130', FRIO, 5) + fluxo('M222 180H300', QUENTE, 7) + fluxo('M40 180H98', VD, 4)
    + txt(160, 70, 'Q_f', tam=15, anc='middle') + txt(60, 170, 'W', VD, 14, anc='middle') + txt(268, 170, 'Q_q', QUENTE, 14, anc='middle')
    + anim('<circle cx="160" cy="180" r="16" fill="#ddd" stroke="#111" stroke-width="3"/><path d="M150 180h20" stroke="#111" stroke-width="3"/>', 'an-gira-r')),
 'A fórmula Q/T tem condições': svg('0 0 320 250', 'Calor passando do quente para o frio: a mesma energia aumenta mais a entropia do lado frio',
    painel(2, 2, 316, 246) + '<rect x="20" y="60" width="110" height="110" rx="10" fill="#ff7a59" stroke="#111" stroke-width="3"/><rect x="190" y="60" width="110" height="110" rx="10" fill="#9fd4ff" stroke="#111" stroke-width="3"/>'
    + fluxo('M130 115H190', '#111', 5) + txt(160, 104, 'Q', tam=15, anc='middle')
    + txt(75, 200, 'ΔS = −Q/T_q', tam=13, anc='middle') + txt(245, 200, 'ΔS = +Q/T_f', tam=13, anc='middle') + txt(160, 236, 'T_f menor: o frio ganha mais S', tam=12, anc='middle')),
 'A segunda lei fala do conjunto': svg('0 0 320 250', 'Gás se espalha sozinho pela caixa, mas não volta sozinho para um canto: a entropia total aumenta',
    painel(2, 2, 316, 246) + '<rect x="30" y="40" width="260" height="150" rx="10" fill="#fff" stroke="#111" stroke-width="3"/>'
    + ''.join(no_caminho(f'M{40+(k*13)%40} {50+(k*17)%40}L{280-(k*23)%200} {180-(k*37)%120}L{40+(k*41)%240} {180-(k*19)%120}z', f'<circle r="5" fill="{AZ}"/>', 3 + .3 * k, k * .4) for k in range(12))
    + txt(160, 222, 'espalhar: sim · voltar sozinho: não', tam=13, anc='middle') + txt(160, 244, 'ΔS total ≥ 0', tam=13, anc='middle')),
}

VIS['movimento-circular'] = {
 'Período e frequência': (svg('0 0 300 120', 'Corpo dando voltas iguais em tempos iguais: período T é o tempo de uma volta',
    painel(2, 2, 296, 116) + '<circle cx="80" cy="60" r="40" fill="none" stroke="#111" stroke-width="2"/>' + '<circle cx="80" cy="60" r="4" fill="#111"/>'
    + no_caminho('M120 60A40 40 0 1 1 40 60A40 40 0 1 1 120 60', f'<circle r="8" fill="{VM}" stroke="#111" stroke-width="2"/>', 2.5)
    + txt(210, 50, 'T: tempo de 1 volta', tam=13, anc='middle') + txt(210, 76, 'f = 1/T (Hz)', tam=13, anc='middle')), 'm'),
 'Velocidade linear e angular': (svg('0 0 300 120', 'Velocidade linear tangente à trajetória; ângulo varrido por segundo é a velocidade angular',
    painel(2, 2, 296, 116) + '<circle cx="90" cy="60" r="44" fill="none" stroke="#111" stroke-width="2"/>'
    + no_caminho('M134 60A44 44 0 1 1 46 60A44 44 0 1 1 134 60', f'<circle r="7" fill="{VM}" stroke="#111" stroke-width="2"/>' + seta(8, 0, 36, 0, AZ, 3), 4, 0, True)
    + '<path d="M90 60L134 60" stroke="#111" stroke-width="2"/>' + txt(112, 54, 'R', tam=12, anc='middle')
    + txt(220, 50, 'v = 2πR/T', AZ, 13, anc='middle') + txt(220, 76, 'ω = 2π/T', tam=13, anc='middle')), 'm'),
}

# ================================================================== desenhos dos exemplos resolvidos (2ª série)
def ex(rot, corpo):
    return svg('0 0 300 140', rot, corpo)

def caixa_txt(x, y, w, h, t, cor='#fff', tam=12, tc='#111'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{cor}" stroke="#111" stroke-width="2.5"/>' + txt(x + w / 2, y + h / 2 + tam * .35, t, tc, tam, anc='middle')

def gelo(x, y, s=22):
    return f'<rect x="{x}" y="{y}" width="{s}" height="{s*.85:.0f}" rx="4" fill="#e9f7ff" stroke="#111" stroke-width="2"/>'

EXEMPLOS_2 = {
 ('calor-latente-fases', 'Derreter gelo a 0 °C'): ex('0,20 kg de gelo a 0 °C sobre a chama, derretendo',
    becker(90, 30, 120, 80, .5) + ''.join(anim(gelo(104 + 34 * k, 50 + (k % 2) * 8), f'an-sobe an-d{k+1}', '--dy:2px') for k in range(3)) + chama(150, 136, .7)
    + txt(250, 60, '0,20 kg', tam=13, anc='middle') + txt(250, 80, 'a 0 °C', FRIO, 13, anc='middle') + txt(40, 60, 'L_f =', tam=12, anc='middle') + txt(40, 76, '334 kJ/kg', tam=11, anc='middle')),
 ('calor-latente-fases', 'Do gelo frio à água aquecida'): ex('Três etapas: aquecer o gelo de −10 a 0 °C, derreter, aquecer a água até 20 °C',
    graf(30, 14, 250, 100, 'Q', 'T') + f'<path d="M30 104L80 80H200L270 34" fill="none" stroke="{QUENTE}" stroke-width="4"/>'
    + no_caminho('M30 104L80 80H200L270 34', '<circle r="5" fill="#111"/>', 4)
    + txt(55, 132, 'Q₁', tam=13, anc='middle') + txt(140, 132, 'Q₂ (fusão)', tam=13, anc='middle') + txt(235, 132, 'Q₃', tam=13, anc='middle')
    + txt(22, 108, '−10', tam=10, anc='end') + txt(22, 84, '0', tam=10, anc='end') + txt(22, 38, '20', tam=10, anc='end')),
 ('calor-sensivel', 'Aquecer meio quilograma de água'): ex('0,50 kg de água recebendo 84 kJ',
    becker(100, 20, 100, 90, .75) + chama(150, 136, .7) + termometro(230, 10, 90, .6) + txt(150, 76, '0,50 kg', tam=13, anc='middle') + seta(60, 90, 96, 90, QUENTE, 4) + txt(56, 80, '84 kJ', QUENTE, 13, anc='middle')),
 ('calor-sensivel', 'Mistura de água num recipiente ideal'): ex('0,20 kg de água a 80 °C misturada com 0,30 kg a 20 °C',
    becker(20, 40, 70, 70, .6, '#ffb3a8') + txt(55, 30, '0,20 kg · 80 °C', QUENTE, 11, anc='middle') + txt(110, 80, '+', tam=22, anc='middle')
    + becker(130, 30, 80, 80, .7) + txt(170, 22, '0,30 kg · 20 °C', FRIO, 11, anc='middle') + seta(220, 80, 246, 80, PR, 3)
    + becker(250, 40, 40, 70, .8, '#d9c8ff') + txt(270, 128, 'T_f = ?', tam=12, anc='middle')),
 ('dilatacao-termica', 'Quanto uma barra cresce?'): ex('Barra de 2,0 m aquecida em 50 K',
    f'<rect x="20" y="50" width="240" height="22" fill="#c9b79c" stroke="#111" stroke-width="2.5"/>' + anim(f'<rect x="260" y="50" width="12" height="22" fill="{QUENTE}" stroke="#111" stroke-width="2"/>', 'an-pisca')
    + '<path d="M20 90H260M20 84v12M260 84v12" stroke="#111" stroke-width="2"/>' + txt(140, 110, 'L₀ = 2,0 m', tam=13, anc='middle') + txt(270, 40, 'ΔL?', QUENTE, 13, anc='middle')
    + txt(140, 34, 'ΔT = 50 K', QUENTE, 13, anc='middle')),
 ('dilatacao-termica', 'Área de uma placa'): ex('Placa de 1,0 m² aquecida em 50 K: cresce nas duas direções',
    anim(f'<rect x="96" y="14" width="108" height="108" fill="#ffb38a" stroke="#111" stroke-width="2.5"/>', 'an-pulsa') + f'<rect x="100" y="18" width="100" height="100" fill="#c9b79c" stroke="#111" stroke-width="2" stroke-dasharray="5 4"/>'
    + txt(150, 74, '1,0 m²', tam=14, anc='middle') + txt(250, 60, 'ΔT = 50 K', QUENTE, 12, anc='middle') + txt(250, 80, 'β ≈ 2α', tam=12, anc='middle')),
 ('elementos-ondas', 'Exemplo resolvido: v = λf'): ex('Onda de rádio FM e onda sonora; comprimento de onda λ entre duas cristas',
    senoide(20, 60, 260, 26, 90, AZ, 3) + '<path d="M42 24V100M132 24V100" stroke="#111" stroke-width="1.5" stroke-dasharray="4 4"/>'
    + seta(42, 108, 132, 108, PR, 2.5) + seta(132, 108, 42, 108, PR, 2.5) + txt(87, 128, 'λ', tam=16, anc='middle') + txt(220, 124, 'λ = v / f', tam=14, anc='middle')),
 ('espectro-eletromagnetico', 'Exemplo resolvido: c = λf'): ex('Forno de micro-ondas de 2,45 GHz e luz verde de 550 nm',
    '<rect x="20" y="30" width="110" height="74" rx="8" fill="#ddd" stroke="#111" stroke-width="3"/><rect x="30" y="40" width="70" height="54" fill="#333"/>'
    + anim('<rect x="36" y="46" width="58" height="42" fill="#ffd23f" opacity=".35"/>', 'an-pisca') + txt(75, 124, '2,45 GHz', tam=12, anc='middle')
    + senoide(150, 66, 130, 18, 10, '#34c759', 3) + txt(215, 124, 'luz verde: 550 nm', '#11a36a', 12, anc='middle')),
 ('espelhos-esfericos', 'Exemplo resolvido: equação de Gauss'): ex('Espelho côncavo com foco a 10 cm; objeto a 30 cm forma imagem real e invertida a 15 cm, entre F e C',
    '<path d="M10 70H280" stroke="#111" stroke-width="1.5"/>' + espelho_curvo(270, 70, 110, True) + seta(60, 70, 60, 30, VM, 4) + seta(165, 70, 165, 90, VM, 3)
    + '<circle cx="200" cy="70" r="3.5" fill="#111"/><circle cx="130" cy="70" r="3.5" fill="#111"/>' + txt(200, 62, 'F', tam=12, anc='middle') + txt(130, 62, 'C', tam=12, anc='middle')
    + raio(60, 30, 268, 30, LUZ, 2, False) + f'<path d="M268 30L165 91" stroke="{LUZ}" stroke-width="2.5"/>' + f'<path d="M60 30L165 91" stroke="{LUZ}" stroke-width="2" stroke-dasharray="1 0"/>'
    + '<path d="M60 112H270" stroke="#111" stroke-width="1.5"/>' + txt(165, 132, 'p = 30 cm · f = 10 cm', tam=12, anc='middle')),
 ('espelhos-planos', 'Exemplo resolvido: espelho mínimo'): ex('Pessoa de 1,70 m diante de espelho: o menor espelho tem metade da altura',
    '<path d="M10 132H290" stroke="#111" stroke-width="2.5"/>' + boneco(80, 104, VM, 2.2) + espelho_v(200, 45, 89)
    + f'<path d="M84 44L200 46L84 25M84 44L200 89L80 132" fill="none" stroke="{LUZ}" stroke-width="2.5"/>' + '<circle cx="84" cy="44" r="3" fill="#111"/>'
    + txt(240, 50, '1,65 m', tam=12) + txt(240, 92, '0,80 m', tam=12) + txt(40, 30, '1,70 m', tam=12, anc='middle')),
 ('estudo-gases', 'Pressão num recipiente de 10 L'): ex('1,0 mol de gás a 300 K num recipiente rígido de 10 L',
    f'<rect x="90" y="16" width="120" height="110" rx="12" fill="#fff" stroke="#111" stroke-width="4"/>'
    + ''.join(no_caminho(f'M{100+(k*31)%100} {26+(k*47)%90}L{200-(k*23)%100} {116-(k*37)%90}L{100+(k*41)%100} {116-(k*19)%90}z', f'<circle r="4" fill="{QUENTE}"/>', 1 + .1 * k, k * .2) for k in range(8))
    + txt(40, 50, '10 L', tam=14, anc='middle') + txt(40, 74, '300 K', tam=14, anc='middle') + txt(40, 98, '1,0 mol', tam=14, anc='middle') + txt(256, 74, 'p = ?', tam=16, anc='middle')),
 ('estudo-gases', 'Dobrar o volume sem mudar T'): ex('Gás ocupa 5,0 L a 200 kPa e passa a 10,0 L com temperatura constante',
    pistao(30, 40, 80, 90, .45, 6) + pistao(180, 40, 80, 90, .9, 6) + seta(122, 86, 168, 86, PR, 3)
    + txt(70, 26, '5,0 L · 200 kPa', tam=12, anc='middle') + txt(220, 26, '10,0 L · p = ?', tam=12, anc='middle')),
 ('estudo-gases', 'Volume com aquecimento e compressão'): ex('Gás de 10 L, 100 kPa e 300 K vai para 200 kPa e 450 K',
    pistao(30, 30, 80, 100, .8, 6) + pistao(180, 30, 80, 100, .6, 8) + chama(220, 140, .5) + seta(122, 80, 168, 80, PR, 3)
    + txt(70, 18, '10 L · 100 kPa · 300 K', tam=10, anc='middle') + txt(220, 18, 'V = ? · 200 kPa · 450 K', tam=10, anc='middle')),
 ('evolucao-estelar', 'Exemplo resolvido: densidade de estrela de nêutrons'): ex('Estrela de nêutrons de 10 km de raio comparada a uma colher de chá',
    '<rect x="2" y="2" width="296" height="136" rx="10" fill="#14163a"/>' + anim('<circle cx="90" cy="70" r="40" fill="#9fd4ff" stroke="#111" stroke-width="3"/>', 'an-pulsa')
    + txtb(90, 130, 'R = 10 km · 1,4 Sol', 11) + '<ellipse cx="226" cy="64" rx="34" ry="14" fill="#ccc" stroke="#111" stroke-width="2"/><path d="M190 64H150" stroke="#ccc" stroke-width="6"/>'
    + txtb(214, 116, 'colher: 5 mL', 11)),
 ('fusao-fissao', 'Exemplo resolvido: E = mc²'): ex('1 grama de massa convertida em energia comparado com uma usina de 1 350 MW',
    '<circle cx="50" cy="70" r="12" fill="#ffd23f" stroke="#111" stroke-width="2"/>' + txt(50, 110, '1 g', tam=14, anc='middle')
    + seta(74, 70, 120, 70, PR, 3) + anim(faisca(130, 80, 1.4), 'an-pulsa') + txt(150, 110, 'E = mc²', tam=13, anc='middle')
    + '<rect x="200" y="40" width="80" height="60" fill="#c9b79c" stroke="#111" stroke-width="3"/><path d="M220 40v-24h16v24" fill="#ddd" stroke="#111" stroke-width="2"/>'
    + txt(240, 118, '1 350 MW', tam=12, anc='middle') + txt(240, 134, 'quanto tempo?', tam=11, anc='middle')),
 ('gravitacao-universal', 'Exemplo resolvido: gravitação universal'): ex('Duas pessoas de 60 kg a 1,0 m uma da outra',
    pessoa(90, 118, PELES[1], VM, AZ, 'curto', esc=.8) + pessoa(210, 118, PELES[4], VD, '#555', 'longo', esc=.8)
    + anim(seta(110, 60, 130, 60, PR, 2) + seta(190, 60, 170, 60, PR, 2), 'an-pulsa') + '<path d="M90 130H210" stroke="#111" stroke-width="2"/>'
    + txt(150, 140, '1,0 m · 60 kg cada', tam=11, anc='middle')),
 ('leis-kepler', 'Exemplo resolvido: 3ª lei'): ex('Asteroide a 4 UA do Sol, entre Marte e Júpiter',
    sol(30, 70, 10) + ''.join(f'<path d="M30 {70-r}A{r} {r} 0 0 1 30 {70+r}" fill="none" stroke="#111" stroke-width="1.5" stroke-dasharray="3 4"/>' for r in (40, 64, 105, 200))
    + no_caminho('M30 -35A105 105 0 0 1 30 175', '<circle r="5" fill="#999" stroke="#111" stroke-width="1.5"/>', 6)
    + txt(70, 22, 'Terra 1 UA', tam=10) + txt(96, 132, 'Marte', tam=10) + txt(140, 60, 'asteroide: 4 UA', tam=12) + txt(232, 132, 'Júpiter', tam=10)),
 ('lentes-esfericas', 'Exemplo resolvido: lupa'): ex('Lupa com foco de 5 cm a 4 cm de uma formiga: imagem virtual ampliada',
    '<path d="M10 80H290" stroke="#111" stroke-width="1.5"/>' + lente(200, 80, 110, True) + '<circle cx="150" cy="80" r="3.5" fill="#111"/>' + txt(150, 98, 'F', tam=12, anc='middle')
    + f'<g transform="translate(160 74)"><ellipse rx="5" ry="3" fill="#111"/><ellipse cx="6" rx="4" ry="3" fill="#111"/></g>'
    + f'<g opacity=".45" transform="translate(70 66) scale(5)"><ellipse rx="5" ry="3" fill="#111"/><ellipse cx="6" rx="4" ry="3" fill="#111"/></g>'
    + txt(160, 124, '4 cm', tam=11, anc='middle') + txt(60, 124, 'imagem virtual', tam=11, anc='middle') + anim(seta(260, 50, 222, 70, VM, 2.5), 'an-pisca') + txt(268, 44, 'olho', tam=11)),
 ('luz-sombra-cor', 'Exemplo resolvido: câmara escura'): ex('Câmara escura: prédio de 15 m a 30 m do furo forma imagem invertida a 20 cm',
    f'<rect x="20" y="20" width="40" height="100" fill="#ffb3a8" stroke="#111" stroke-width="2.5"/>' + '<rect x="200" y="40" width="80" height="60" fill="#555" stroke="#111" stroke-width="3"/><rect x="198" y="66" width="4" height="8" fill="#fffaf0"/>'
    + f'<path d="M40 20L200 70L276 92M40 120L200 70L276 48" fill="none" stroke="{LUZ}" stroke-width="2.5"/>' + seta(276, 50, 276, 90, VM, 3)
    + txt(40, 136, '15 m', tam=12, anc='middle') + txt(130, 136, '30 m', tam=12, anc='middle') + txt(240, 120, '20 cm', tam=12, anc='middle')),
 ('modelos-cosmologicos', 'Exemplo resolvido: lei de Hubble-Lemaître e idade'): ex('Galáxia a 100 milhões de anos-luz se afastando',
    '<circle cx="30" cy="70" r="7" fill="#2d7bff" stroke="#111" stroke-width="2"/>' + txt(30, 98, 'nós', tam=11, anc='middle')
    + anim('<ellipse cx="220" cy="70" rx="26" ry="10" fill="#9b59ff" stroke="#111" stroke-width="2"/>', 'an-vaivem', '--dx:8px')
    + '<path d="M40 110H220" stroke="#111" stroke-width="1.5"/>' + txt(130, 130, '100 milhões de anos-luz', tam=12, anc='middle') + seta(250, 70, 290, 70, VM, 3) + txt(268, 50, 'v?', VM, 13, anc='middle')),
 ('movimento-circular', 'Exemplo resolvido: MCU da roda'): ex('Roda de bicicleta de raio 0,35 m dando 2 voltas por segundo',
    anim('<circle cx="90" cy="70" r="56" fill="none" stroke="#111" stroke-width="7"/>' + ''.join(f'<path d="M90 70L{90+54*math.cos(a):.1f} {70+54*math.sin(a):.1f}" stroke="#777" stroke-width="2"/>' for a in [k * math.pi / 6 for k in range(12)])
         + '<circle cx="146" cy="70" r="6" fill="#ff4f3a" stroke="#111" stroke-width="2"/>', 'an-gira-r')
    + txt(214, 60, 'R = 0,35 m', tam=13, anc='middle') + txt(214, 86, '2 voltas/s', tam=13, anc='middle')),
 ('movimento-circular', 'Exemplo resolvido: força centrípeta'): ex('Carro de 1 000 kg numa curva de raio 50 m a 10 m/s; o atrito aponta para o centro',
    '<path d="M20 130A120 120 0 0 1 140 10" fill="none" stroke="#555" stroke-width="22"/>' + '<circle cx="140" cy="130" r="4" fill="#111"/>'
    + no_caminho('M20 130A120 120 0 0 1 140 10', '<rect x="-12" y="-7" width="24" height="14" rx="4" fill="#ffd23f" stroke="#111" stroke-width="2"/>' + seta(0, 9, 0, 34, VD, 3), 3, 0, True)
    + txt(220, 50, 'R = 50 m', tam=13, anc='middle') + txt(220, 74, '10 m/s', tam=13, anc='middle') + txt(220, 98, '1 000 kg', tam=13, anc='middle') + txt(220, 124, 'verde: atrito', VD, 11, anc='middle')),
 ('olho-defeitos-visao', 'Exemplo resolvido: grau da miopia'): ex('Míope enxerga nítido até 50 cm; a lente divergente faz o objeto distante parecer estar a 50 cm',
    '<circle cx="250" cy="70" r="34" fill="#fff" stroke="#111" stroke-width="2.5"/><ellipse cx="222" cy="70" rx="5" ry="14" fill="#cfe6ff" stroke="#111" stroke-width="1.5"/>'
    + lente(190, 70, 70, False) + ''.join(f'<path d="M20 {50+20*k}H186" stroke="{LUZ}" stroke-width="2.5"/>' for k in range(3))
    + '<path d="M190 50L60 70M190 90L60 70" stroke="#111" stroke-width="1.5" stroke-dasharray="4 4"/>' + '<circle cx="60" cy="70" r="4" fill="#ff4f3a"/>'
    + txt(60, 100, 'ponto remoto: 50 cm', VM, 11, anc='middle')),
 ('propagacao-calor', 'Uma camada isolante'): ex('Placa isolante de 8 cm e 2,0 m² com 20 K de diferença entre as faces',
    '<rect x="2" y="2" width="110" height="136" rx="10" fill="#ffe2dc"/><rect x="188" y="2" width="110" height="136" rx="10" fill="#e2ecff"/>'
    + '<rect x="112" y="14" width="76" height="110" fill="#ffe7a8" stroke="#111" stroke-width="3"/>' + ''.join(fluxo(f'M40 {40+30*k}H260', QUENTE, 3) for k in range(3))
    + txt(150, 136, 'L = 8 cm', tam=11, anc='middle') + txt(56, 24, '+20 K', QUENTE, 12, anc='middle') + txt(150, 76, '2,0 m²', tam=12, anc='middle')),
 ('refracao-snell', 'Exemplo resolvido: lei de Snell'): ex('Raio de luz entra na água com 45 graus e se aproxima da normal',
    '<rect x="2" y="70" width="296" height="68" fill="#9fd4ff"/><path d="M150 10V134" stroke="#111" stroke-width="1.5" stroke-dasharray="5 4"/>'
    + raio(90, 10, 150, 70, LUZ, 3) + raio(150, 70, 190, 134, LUZ, 3) + txt(128, 40, '45°', tam=12, anc='middle') + txt(176, 110, 'θ₂?', tam=12, anc='middle')
    + txt(240, 40, 'ar: 1,00', tam=12, anc='middle') + txt(240, 110, 'água: 1,33', tam=12, anc='middle')),
 ('satelites', 'Exemplo resolvido: órbita da estação espacial'): ex('Estação espacial em órbita a 400 km de altitude',
    terra(90, 70, 50) + '<circle cx="90" cy="70" r="62" fill="none" stroke="#111" stroke-width="1.5" stroke-dasharray="4 4"/>'
    + no_caminho('M152 70A62 62 0 1 1 28 70A62 62 0 1 1 152 70', '<rect x="-9" y="-3" width="18" height="6" fill="#ddd" stroke="#111" stroke-width="1.5"/><rect x="-3" y="-8" width="6" height="16" fill="#2d5bff"/>', 4)
    + txt(220, 56, '400 km de altura', tam=12, anc='middle') + txt(220, 80, 'v = ?  T = ?', tam=13, anc='middle')),
 ('sistema-solar-mares', 'Exemplo resolvido: horários das marés'): ex('Relógios: maré alta às 6h00, a próxima 12 h 25 min depois',
    ''.join(f'<circle cx="{x}" cy="62" r="34" fill="#fff" stroke="#111" stroke-width="3"/>' + f'<path d="M{x} 62V36" stroke="#111" stroke-width="3"/>' + f'<path d="M{x} 62L{x+dx} {62+dy}" stroke="#ff4f3a" stroke-width="3"/>' + txt(x, 118, t, tam=13, anc='middle')
            for x, dx, dy, t in ((70, 0, 24, '6h00'), (230, -12, 20, '18h25')))
    + seta(112, 62, 188, 62, PR, 3) + txt(150, 50, '+12 h 25 min', tam=11, anc='middle')),
 ('temperatura-escalas', 'Quanto vale 25 °C?'): ex('Termômetro marcando 25 °C: quanto em Fahrenheit e em kelvin',
    termometro(150, 10, 100, .35) + txt(110, 70, '25 °C', QUENTE, 16, anc='end') + txt(190, 50, '? °F', tam=16) + txt(190, 90, '? K', tam=16)),
 ('temperatura-escalas', 'Uma escala inventada'): ex('Escala X: 10 X em 0 °C e 60 X em 100 °C',
    termometro(100, 10, 110, .4) + termometro(200, 10, 110, .4) + '<path d="M60 26H240M60 106H240" stroke="#111" stroke-width="1.5" stroke-dasharray="4 4"/>'
    + txt(56, 30, '100 °C', tam=11, anc='end') + txt(56, 110, '0 °C', tam=11, anc='end') + txt(244, 30, '60 X', tam=11) + txt(244, 110, '10 X', tam=11) + txt(150, 138, '40 °C → ? X', tam=12, anc='middle')),
 ('termodinamica', 'Calor recebido e trabalho realizado'): ex('Gás recebe 600 J de calor e realiza 200 J de trabalho',
    pistao(110, 30, 80, 90, .55, 6) + seta(40, 90, 104, 90, QUENTE, 4) + txt(70, 80, 'Q = 600 J', QUENTE, 12, anc='middle')
    + seta(150, 26, 150, 4, VD, 4) + txt(200, 20, 'W = 200 J', VD, 12) + txt(240, 90, 'ΔU = ?', tam=14, anc='middle')),
 ('termodinamica', 'Uma máquina recebe 1000 J'): ex('Máquina recebe 1000 J da fonte quente, rejeita 700 J e realiza trabalho',
    caixa_txt(100, 4, 100, 26, 'quente', '#ff7a59') + caixa_txt(100, 110, 100, 26, 'fria', '#9fd4ff') + anim('<circle cx="150" cy="70" r="22" fill="#ddd" stroke="#111" stroke-width="3"/>', 'an-pulsa')
    + fluxo('M150 30V48', QUENTE, 6) + fluxo('M150 92V110', FRIO, 5) + fluxo('M172 70H250', VD, 4)
    + txt(110, 44, '1000 J', QUENTE, 12, anc='end') + txt(110, 104, '700 J', FRIO, 12, anc='end') + txt(262, 66, 'W?', VD, 13)),
 ('termodinamica', 'Tirar 300 J de um compartimento'): ex('Refrigerador retira 300 J do lado frio com 100 J de trabalho',
    caixa_txt(100, 4, 100, 26, 'ambiente', '#ff7a59') + caixa_txt(100, 110, 100, 26, 'lado frio', '#9fd4ff') + anim('<circle cx="150" cy="70" r="22" fill="#ddd" stroke="#111" stroke-width="3"/>', 'an-gira')
    + fluxo('M150 108V92', FRIO, 5) + fluxo('M150 48V30', QUENTE, 6) + fluxo('M50 70H128', VD, 4)
    + txt(110, 104, '300 J', FRIO, 12, anc='end') + txt(110, 44, '? J', QUENTE, 12, anc='end') + txt(40, 62, '100 J', VD, 12, anc='middle')),
 ('termodinamica', '600 J da fonte quente para a fria'): ex('600 J passam de um reservatório a 600 K para outro a 300 K',
    caixa_txt(20, 40, 100, 60, '600 K', '#ff7a59', 15) + caixa_txt(180, 40, 100, 60, '300 K', '#9fd4ff', 15) + fluxo('M120 70H180', '#111', 5) + txt(150, 58, '600 J', tam=12, anc='middle')
    + txt(150, 128, 'ΔS total = ?', tam=13, anc='middle')),
}
for (_slug, _rot), _svg in EXEMPLOS_2.items():
    VIS.setdefault(_slug, {})[_rot] = (_svg, 'p')
