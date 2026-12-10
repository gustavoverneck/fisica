"""
Figuras de apoio da 3ª série, encaixadas pelos slides (aria-label) com ferramentas/visuais.py.
VIS = {slug: {aria-label: svg ou (svg, modo)}}; modos: '' · 'm' (acima da fórmula) · 'faixa'.
Animações leves: classes an-* (assets/css/aula.css) e no_caminho() (SMIL).
"""
from figuras import *

CZ = '#9aa3ad'      # cinza de metal
COBRE = '#c68642'


def q(x, y, s='+', r=10):
    """Carga: círculo vermelho (+) ou azul (−)."""
    cor = VM if s == '+' else AZ
    tr = f'<path d="M{x-r*.5} {y}h{r}" stroke="#fff" stroke-width="2.4"/>'
    if s == '+':
        tr += f'<path d="M{x} {y-r*.5}v{r}" stroke="#fff" stroke-width="2.4"/>'
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{cor}" stroke="#111" stroke-width="2"/>' + tr


def qp(s='+', r=7):
    """Carga centrada em (0, 0), para no_caminho()."""
    return q(0, 0, s, r)


def bateria(x, y, h=44, vert=True):
    """Pilha em pé com + em cima. (x, y) = centro."""
    return (f'<rect x="{x-14}" y="{y-h/2}" width="28" height="{h}" rx="4" fill="{AM}" stroke="#111" stroke-width="3"/>'
            f'<rect x="{x-6}" y="{y-h/2-6}" width="12" height="6" fill="#111"/>'
            + txt(x, y - h / 2 + 16, '+', tam=15, anc='middle') + txt(x, y + h / 2 - 5, '−', tam=15, anc='middle'))


def lampada(x, y, acesa=True, r=16):
    raios = ''
    if acesa:
        raios = anim(''.join(f'<path d="M{x+math.cos(a)*(r+5):.1f} {y+math.sin(a)*(r+5):.1f}L{x+math.cos(a)*(r+13):.1f} {y+math.sin(a)*(r+13):.1f}" stroke="{AM}" stroke-width="4" stroke-linecap="round"/>'
                             for a in [-math.pi * k / 6 for k in range(1, 6)] + [0, math.pi]), 'an-pisca')
    return (raios + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{AM if acesa else "#eee"}" stroke="#111" stroke-width="3"/>'
            f'<rect x="{x-8}" y="{y+r-3}" width="16" height="10" fill="{CZ}" stroke="#111" stroke-width="2.5"/>')


def faisca(x, y, esc=1):
    d = f'M{x} {y}l{6*esc} {-8*esc}l{-2*esc} {7*esc}l{8*esc} {-6*esc}l{-5*esc} {9*esc}l{7*esc} {-2*esc}'
    return anim(f'<path d="{d}" fill="none" stroke="{AM}" stroke-width="{5*esc}" stroke-linejoin="round"/>'
                f'<path d="{d}" fill="none" stroke="#111" stroke-width="{1.5*esc}" stroke-linejoin="round"/>', 'an-pisca')


def painel(x, y, w, h, cor='#fffaf0'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{cor}" stroke="#111" stroke-width="3"/>'


VIS = {}

# ------------------------------------------------------------------ corrente elétrica
CIRC = 'M60 40H260V200H60z'
VIS['corrente-eletrica'] = {
 'Conceito: corrente elétrica': (svg('0 0 300 120', 'Pilha ligada a uma lâmpada por um caminho fechado; a corrente circula',
    painel(2, 2, 296, 116) + '<path d="M40 30H260V95H40z" fill="none" stroke="#111" stroke-width="5"/>'
    + fluxo('M40 30H260V95H40z', VM, 2.5) + bateria(40, 62) + lampada(260, 62, r=14)
    + txt(150, 22, 'caminho fechado', tam=12, anc='middle') + txt(150, 112, 'ddp da pilha empurra as cargas', tam=11, anc='middle')), 'm'),

 'Conceito: sentido da corrente': svg('0 0 320 250', 'Circuito: elétrons andam do polo negativo ao positivo; a seta do sentido convencional vai do positivo ao negativo',
    painel(2, 2, 316, 246) + f'<path d="{CIRC}" fill="none" stroke="{COBRE}" stroke-width="9" stroke-linejoin="round"/>'
    + bateria(60, 120, 56) + lampada(260, 120, r=17)
    + ''.join(no_caminho('M60 148V200H260V40H60V92', eletron(6), 6, k * 1.0) for k in range(6))
    + seta(110, 26, 210, 26, VM, 4) + txt(160, 18, 'convencional: + → −', VM, 13, anc='middle')
    + seta(210, 222, 110, 222, AZ, 4) + txt(160, 242, 'real (elétrons): − → +', AZ, 13, anc='middle')
    + txt(160, 126, 'mesma corrente,', tam=13, anc='middle') + txt(160, 143, 'dois jeitos de contar', tam=13, anc='middle')),

 'Conceito: velocidade de deriva': svg('0 0 320 250', 'Fio cheio de elétrons: cada elétron anda devagar, mas o sinal chega rápido à lâmpada',
    painel(2, 2, 316, 246) + txt(160, 28, 'o fio já está cheio de elétrons', tam=14, anc='middle')
    + f'<rect x="20" y="70" width="280" height="44" rx="22" fill="#f3e3cf" stroke="#111" stroke-width="3"/>'
    + ''.join(no_caminho(f'M{30+k*22} {82+(k%3)*10}h22', eletron(6), 14, 0) for k in range(12))
    + txt(160, 140, 'elétrons: menos de 0,1 mm/s', AZ, 14, anc='middle')
    + fluxo('M24 176H296', VM, 6) + seta(270, 176, 300, 176, VM, 5)
    + txt(160, 206, 'o "empurrão" (campo elétrico):', VM, 14, anc='middle')
    + txt(160, 226, 'quase à velocidade da luz', VM, 14, anc='middle')),

 'Conceito: efeitos da corrente': svg('0 0 320 250', 'Quatro efeitos da corrente: térmico, luminoso, magnético e químico',
    painel(2, 2, 154, 120, '#ffe2dc') + painel(164, 2, 154, 120, '#fff4c2') + painel(2, 128, 154, 120, '#dfe8ff') + painel(164, 128, 154, 120, '#dff7e8')
    # térmico: resistência com ondas de calor
    + '<path d="M30 80l12-16 12 16 12-16 12 16 12-16 12 16 12-16" fill="none" stroke="#111" stroke-width="4"/>'
    + ''.join(anim(f'<path d="M{48+30*k} 56q-8-10 0-20t0-20" fill="none" stroke="{VM}" stroke-width="3.5"/>', f'an-sobe an-d{k+1}') for k in range(3))
    + txt(79, 110, 'térmico', tam=14, anc='middle')
    # luminoso
    + lampada(241, 58, r=20) + txt(241, 110, 'luminoso', tam=14, anc='middle')
    # magnético: bússola girando perto de bobina
    + ''.join(f'<ellipse cx="{34+k*9}" cy="182" rx="4" ry="18" fill="none" stroke="{COBRE}" stroke-width="3.5"/>' for k in range(5))
    + '<circle cx="112" cy="182" r="20" fill="#fff" stroke="#111" stroke-width="3"/>'
    + anim(f'<path d="M96 182L112 177L128 182L112 187z" fill="{VM}" stroke="#111" stroke-width="1.5"/>', 'an-balanca', '')
    + txt(79, 236, 'magnético', tam=14, anc='middle')
    # químico: bateria carregando com bolhas
    + '<rect x="200" y="152" width="44" height="64" rx="6" fill="#fff" stroke="#111" stroke-width="3"/>'
    + anim(f'<rect x="204" y="176" width="36" height="36" fill="{VD}"/>', 'an-pisca')
    + '<rect x="214" y="145" width="16" height="7" fill="#111"/>' + faisca(258, 180, .9)
    + txt(241, 236, 'químico', tam=14, anc='middle')),
}

# ------------------------------------------------------------------ carga, condutores e isolantes
def metal_barra(y, livres=True):
    corpo = f'<rect x="20" y="{y}" width="280" height="56" rx="10" fill="{CZ if livres else "#ffe7a8"}" stroke="#111" stroke-width="3"/>'
    nucleos = ''.join(q(44 + 46 * k, y + 28, '+', 7) for k in range(6))
    if livres:
        el = ''.join(no_caminho(f'M30 {y+12+(k%3)*16}H290', eletron(5), 7, k * 1.2) for k in range(6))
    else:
        el = ''.join(anim(f'<g transform="translate({44+46*k+13} {y+28})">{eletron(5)}</g>', f'an-vaivem an-d{k%3+1}', '--dx:3px') for k in range(6))
    return corpo + nucleos + el

VIS['carga-condutores-isolantes'] = {
 'Conceito: quantização': (svg('0 0 300 120', 'Régua de cargas: só existem múltiplos inteiros da carga elementar',
    painel(2, 2, 296, 116) + '<path d="M24 60H280" stroke="#111" stroke-width="3"/>'
    + ''.join(f'<path d="M{30+50*k} 50v20" stroke="#111" stroke-width="3"/>' + txt(30 + 50 * k, 90, f'{k}e' if k else '0', tam=13, anc='middle') for k in range(6))
    + anim(''.join(q(80 + 50 * k, 38, '−', 8) for k in range(4)), 'an-pulsa')
    + txt(105, 112, '1,5 e?  não existe', VM, 12, anc='middle') + '<path d="M95 66l20-12M95 54l20 12" stroke="#ff4f3a" stroke-width="3"/>'), 'm'),

 'Conceito: condutores e isolantes': svg('0 0 320 250', 'Metal com elétrons livres andando; plástico com elétrons presos que só tremem',
    painel(2, 2, 316, 246) + txt(20, 30, 'condutor (metal): elétrons livres', tam=14) + metal_barra(40, True)
    + txt(20, 140, 'isolante (plástico): elétrons presos', tam=14) + metal_barra(150, False)
    + txt(160, 236, '+ = núcleos (parados)   − = elétrons', tam=12, anc='middle')),

 'Conceito: choque na maçaneta': svg('0 0 320 250', 'Pessoa de meia no tapete fica eletrizada e leva um choque ao chegar perto da maçaneta',
    painel(2, 2, 316, 246, '#eef6ff') + f'<rect x="10" y="214" width="200" height="22" fill="{VM}" stroke="#111" stroke-width="3"/>'
    + ''.join(f'<path d="M{20+k*16} 220l8 10" stroke="#fff" stroke-width="2"/>' for k in range(12))
    + f'<rect x="232" y="30" width="80" height="206" fill="#c9b79c" stroke="#111" stroke-width="3"/>'
    + f'<circle cx="246" cy="126" r="10" fill="{CZ}" stroke="#111" stroke-width="3"/>'
    + pessoa(130, 214, PELES[1], AZ, '#555', 'curto', esc=1.15, braco_d=(64, -6))
    + ''.join(anim(q(x, y, '−', 7), f'an-pisca an-d{k%3+1}') for k, (x, y) in enumerate([(116, 120), (146, 140), (122, 168), (148, 96), (110, 190)]))
    + faisca(222, 118, 1.1) + txt(16, 28, 'corpo com elétrons a mais', AZ, 13)
    + txt(196, 96, 'faísca!', VM, 14)),
}

# ------------------------------------------------------------------ processos de eletrização
VIS['processos-eletrizacao'] = {
 'Conceito: atrito': svg('0 0 320 250', 'Pano de lã esfregado num balão: elétrons passam da lã para o balão',
    painel(2, 2, 316, 246, '#fff4f0')
    + f'<ellipse cx="220" cy="110" rx="62" ry="76" fill="{AZ}" stroke="#111" stroke-width="3"/><path d="M220 186l-8 14h16z" fill="{AZ}" stroke="#111" stroke-width="3"/>'
    + anim(f'<rect x="40" y="60" width="90" height="100" rx="16" fill="#ffb3a8" stroke="#111" stroke-width="3"/>'
           + ''.join(f'<path d="M50 {80+k*18}q20 -8 40 0t30 0" fill="none" stroke="#fff" stroke-width="3"/>' for k in range(4)), 'an-sobe', '--dy:12px')
    + ''.join(no_caminho(f'M100 {90+k*22}Q150 {70+k*22} 196 {96+k*18}', qp('−', 6), 2.4, k * .8) for k in range(3))
    + ''.join(q(70 + 22 * (k % 2), 82 + 26 * k, '+', 8) for k in range(3))
    + ''.join(q(206 + 24 * (k % 2), 70 + 26 * k, '−', 8) for k in range(4))
    + txt(85, 196, 'lã: fica +', VM, 15, anc='middle') + txt(220, 228, 'balão: fica −', AZ, 15, anc='middle')
    + txt(160, 30, 'elétrons passam de um para o outro', tam=13, anc='middle')),

 'Conceito: contato': (svg('0 0 300 120', 'Duas esferas iguais se tocam e dividem a carga: mais 8 e zero viram mais 4 e mais 4',
    painel(2, 2, 296, 116)
    + f'<circle cx="50" cy="56" r="28" fill="{CZ}" stroke="#111" stroke-width="3"/><circle cx="106" cy="56" r="28" fill="{CZ}" stroke="#111" stroke-width="3"/>'
    + txt(50, 62, '+8', VM, 16, anc='middle') + txt(106, 62, '0', tam=16, anc='middle') + txt(78, 106, 'antes', tam=12, anc='middle')
    + seta(140, 56, 170, 56, PR, 4)
    + f'<circle cx="208" cy="56" r="28" fill="{CZ}" stroke="#111" stroke-width="3"/><circle cx="264" cy="56" r="28" fill="{CZ}" stroke="#111" stroke-width="3"/>'
    + anim(txt(208, 62, '+4', VM, 16, anc='middle') + txt(264, 62, '+4', VM, 16, anc='middle'), 'an-pulsa')
    + txt(236, 106, 'depois do toque', tam=12, anc='middle')), 'm'),

 'Conceito: indução': svg('0 0 330 250', 'Indução em três passos: aproximar o bastão, ligar à terra, desligar a terra e afastar o bastão',
    ''.join(painel(2 + 110 * k, 2, 104, 246) + txt(54 + 110 * k, 26, f'{k+1}', tam=18, anc='middle') for k in range(3))
    # passo 1: polarização
    + f'<rect x="12" y="54" width="18" height="96" rx="6" fill="{VM}" stroke="#111" stroke-width="3"/>' + ''.join(q(21, 70 + 22 * k, '+', 6) for k in range(4))
    + f'<circle cx="70" cy="104" r="26" fill="{CZ}" stroke="#111" stroke-width="3"/>'
    + anim(q(54, 96, '−', 6) + q(56, 114, '−', 6), 'an-vaivem', '--dx:3px') + q(86, 96, '+', 6) + q(86, 114, '+', 6)
    + txt(54, 190, 'separa', tam=13, anc='middle') + txt(54, 206, 'as cargas', tam=13, anc='middle')
    # passo 2: terra
    + f'<rect x="122" y="54" width="18" height="96" rx="6" fill="{VM}" stroke="#111" stroke-width="3"/>' + ''.join(q(131, 70 + 22 * k, '+', 6) for k in range(4))
    + f'<circle cx="180" cy="104" r="26" fill="{CZ}" stroke="#111" stroke-width="3"/>' + q(164, 96, '−', 6) + q(166, 114, '−', 6)
    + '<path d="M196 122V160M184 160h24M188 166h16M193 172h6" stroke="#111" stroke-width="3"/>'
    + ''.join(no_caminho('M196 170V124', qp('−', 5), 1.8, k * .9) for k in range(2))
    + txt(164, 190, 'elétrons', tam=13, anc='middle') + txt(164, 206, 'sobem da terra', tam=13, anc='middle')
    # passo 3: resultado
    + f'<circle cx="274" cy="104" r="26" fill="{CZ}" stroke="#111" stroke-width="3"/>'
    + anim(q(262, 92, '−', 6) + q(286, 92, '−', 6) + q(274, 118, '−', 6), 'an-pulsa')
    + txt(274, 190, 'esfera fica', tam=13, anc='middle') + txt(274, 206, 'negativa', AZ, 13, anc='middle')
    ),

 'Conceito: atração de neutros': svg('0 0 320 250', 'Pente negativo polariza um papel neutro: o lado positivo fica mais perto e a atração vence',
    painel(2, 2, 316, 246)
    + f'<rect x="40" y="40" width="240" height="30" rx="6" fill="{PR}"/>' + ''.join(f'<rect x="{46+k*12}" y="70" width="6" height="22" fill="{PR}"/>' for k in range(20))
    + ''.join(q(70 + 45 * k, 55, '−', 7) for k in range(5))
    + anim(f'<rect x="120" y="150" width="80" height="44" fill="#fff" stroke="#111" stroke-width="3"/>'
           + q(140, 160, '+', 6) + q(180, 160, '+', 6) + q(140, 184, '−', 6) + q(180, 184, '−', 6), 'an-sobe', '--dy:8px')
    + seta(214, 160, 214, 116, VD, 5) + txt(226, 132, 'atração', VD, 13) + txt(226, 148, '(perto): maior', VD, 12)
    + seta(100, 186, 100, 214, VM, 3) + txt(20, 232, 'repulsão (longe): menor', VM, 12)
    + txt(160, 30, 'pente negativo', tam=13, anc='middle')),
}

# ------------------------------------------------------------------ lei de Coulomb
def par(x1, x2, y, s1, s2, forca, r=14):
    """Duas cargas com setas de força (atração ou repulsão), comprimento = forca (px)."""
    rep = (s1 == s2)
    a = (seta(x1 - r - 2, y, x1 - r - 2 - forca, y, PR, 4) + seta(x2 + r + 2, y, x2 + r + 2 + forca, y, PR, 4)) if rep else \
        (seta(x1 + r + 2, y, x1 + r + 2 + forca, y, PR, 4) + seta(x2 - r - 2, y, x2 - r - 2 - forca, y, PR, 4))
    return a + q(x1, y, s1, r) + q(x2, y, s2, r)

VIS['lei-coulomb'] = {
 'Conceito: lei de Coulomb': (svg('0 0 300 120', 'Duas cargas separadas pela distância d, com forças iguais e opostas',
    painel(2, 2, 296, 116) + anim(par(110, 190, 50, '+', '−', 26), 'an-pulsa')
    + '<path d="M110 84H190M110 78v12M190 78v12" stroke="#111" stroke-width="2.5"/>' + txt(150, 104, 'd', tam=15, anc='middle')
    + txt(150, 20, 'forças iguais e opostas', tam=12, anc='middle')), 'm'),

 'Conceito: inverso do quadrado': svg('0 0 320 250', 'Dobrando a distância a força fica 4 vezes menor; triplicando, 9 vezes menor',
    painel(2, 2, 316, 246)
    + ''.join(txt(20, 50 + 74 * k, f'd × {k+1}', tam=14) + par(118, 118 + 40 * (k + 1), 44 + 74 * k, '+', '+', 30 / (k + 1) ** 2 + 4, 11)
              + f'<rect x="238" y="{34+74*k}" width="{72/(k+1)**2:.1f}" height="20" fill="{VM}" stroke="#111" stroke-width="2"/>'
              + txt(238, 72 + 74 * k, ['F', 'F/4', 'F/9'][k], VM, 14) for k in range(3))
    + txt(272, 20, 'força', tam=12, anc='middle')),

 'Conceito: Coulomb e gravitação': svg('0 0 320 250', 'Átomo de hidrogênio: a força elétrica entre próton e elétron é cerca de 10 elevado a 39 vezes a gravitacional',
    painel(2, 2, 316, 246, '#f2f0ff')
    + '<ellipse cx="160" cy="112" rx="110" ry="64" fill="none" stroke="#111" stroke-width="2" stroke-dasharray="5 6"/>'
    + q(160, 112, '+', 16) + no_caminho('M270 112A110 64 0 1 1 50 112A110 64 0 1 1 270 112', qp('−', 9), 5)
    + txt(160, 30, 'átomo de hidrogênio', tam=14, anc='middle')
    + f'<rect x="24" y="196" width="272" height="16" fill="{AZ}" stroke="#111" stroke-width="2"/>' + txt(30, 192, 'elétrica: cerca de 10³⁹ vezes maior', AZ, 13)
    + f'<rect x="24" y="226" width="3" height="16" fill="{VD}"/>' + txt(34, 239, 'gravitacional (quase nada)', VD, 13)),
}

# ------------------------------------------------------------------ campo elétrico
def radial(x, y, s, r0=16, r1=52, n=8, lw=3):
    out = ''
    for k in range(n):
        a = 2 * math.pi * k / n
        x0, y0, x1, y1 = x + r0 * math.cos(a), y + r0 * math.sin(a), x + r1 * math.cos(a), y + r1 * math.sin(a)
        out += seta(x0, y0, x1, y1, VM, lw) if s == '+' else seta(x1, y1, x0, y0, AZ, lw)
    return out + q(x, y, s, 13)

VIS['campo-eletrico'] = {
 'Conceito: campo elétrico': (svg('0 0 300 120', 'Carga Q cria um campo; uma carga de prova q colocada ali sente uma força',
    painel(2, 2, 296, 116) + f'<circle cx="80" cy="60" r="48" fill="{VM}" opacity=".12"/>' + anim(f'<circle cx="80" cy="60" r="38" fill="none" stroke="{VM}" stroke-width="2"/>', 'an-pulsa')
    + q(80, 60, '+', 15) + txt(80, 112, 'Q cria o campo', tam=12, anc='middle')
    + q(200, 60, '+', 9) + seta(212, 60, 266, 60, PR, 4) + txt(200, 40, 'q', tam=14, anc='middle') + txt(238, 86, 'F = q·E', tam=13, anc='middle')), 'm'),

 'Conceito: campo de carga puntiforme': (svg('0 0 300 120', 'Campo de carga positiva aponta para fora; de carga negativa aponta para dentro',
    painel(2, 2, 296, 116) + radial(78, 58, '+', 15, 46) + radial(222, 58, '−', 15, 46)
    + txt(78, 114, 'positiva: para fora', VM, 11, anc='middle') + txt(222, 114, 'negativa: para dentro', AZ, 11, anc='middle')), 'm'),

 'Conceito: linhas de campo': svg('0 0 320 250', 'Linhas de campo de uma carga e entre duas placas paralelas, onde o campo é uniforme',
    painel(2, 2, 316, 246) + txt(80, 26, 'carga +', tam=13, anc='middle') + radial(80, 110, '+', 16, 66, 10, 2.5)
    + txt(80, 206, 'mais juntas perto:', tam=11, anc='middle') + txt(80, 222, 'campo mais forte', tam=11, anc='middle')
    + f'<rect x="176" y="40" width="14" height="170" fill="{VM}" stroke="#111" stroke-width="2.5"/><rect x="290" y="40" width="14" height="170" fill="{AZ}" stroke="#111" stroke-width="2.5"/>'
    + ''.join(fluxo(f'M192 {58+30*k}H286', VM, 3) for k in range(6))
    + txt(183, 34, '+', VM, 16, anc='middle') + txt(297, 34, '−', AZ, 16, anc='middle') + txt(240, 230, 'campo uniforme', tam=13, anc='middle')),
}

# ------------------------------------------------------------------ potencial e descargas
VIS['potencial-descargas-atmosfericas'] = {
 'Conceito: potencial elétrico': (svg('0 0 300 120', 'Analogia: bola no alto tem energia potencial; carga num campo também',
    painel(2, 2, 296, 116) + '<path d="M14 100H130M30 100V40H60" fill="none" stroke="#111" stroke-width="3"/>'
    + anim(f'<circle cx="46" cy="30" r="10" fill="{AM}" stroke="#111" stroke-width="2.5"/>', 'an-sobe', '--dy:4px') + seta(80, 40, 80, 92, VD, 3) + txt(72, 116, 'altura', tam=11, anc='middle')
    + f'<rect x="166" y="22" width="10" height="80" fill="{VM}" stroke="#111" stroke-width="2"/><rect x="276" y="22" width="10" height="80" fill="{AZ}" stroke="#111" stroke-width="2"/>'
    + q(196, 62, '+', 9) + seta(210, 62, 262, 62, VM, 3) + txt(226, 116, 'campo elétrico', tam=11, anc='middle')), 'm'),

 'Conceito: ddp': (svg('0 0 300 120', 'Ladeira de potencial: a carga positiva desce do potencial alto para o baixo',
    painel(2, 2, 296, 116) + '<path d="M14 30C110 30 170 96 286 96V112H14z" fill="#ffe7a8" stroke="#111" stroke-width="3"/>'
    + no_caminho('M30 20C110 20 170 86 270 86', qp('+', 9), 3)
    + txt(30, 52, 'V alto', VM, 13) + txt(232, 82, 'V baixo', AZ, 13) + txt(150, 30, 'U = V_A − V_B', tam=12, anc='middle')), 'm'),

 'Conceito: para-raios e segurança': svg('0 0 320 250', 'Nuvem carregada, raio caindo na ponta do para-raios e descendo pelo cabo até a terra',
    painel(2, 2, 316, 246, '#e8eefc')
    + '<path d="M40 60a26 26 0 0 1 40-26a32 32 0 0 1 58 4a24 24 0 0 1 22 40H48a22 22 0 0 1-8-18z" fill="#9aa3ad" stroke="#111" stroke-width="3"/>'
    + ''.join(q(70 + 28 * k, 70, '−', 6) for k in range(4))
    + anim('<path d="M112 82L146 112L132 118L182 136L170 142L212 130" fill="none" stroke="#111" stroke-width="9" stroke-linejoin="round"/><path d="M112 82L146 112L132 118L182 136L170 142L212 130" fill="none" stroke="#ffd23f" stroke-width="5" stroke-linejoin="round"/>', 'an-pisca')
    + f'<rect x="170" y="160" width="90" height="68" fill="#ffb3a8" stroke="#111" stroke-width="3"/>' + ''.join(f'<rect x="{184+28*(k%3)}" y="{172+26*(k//3)}" width="16" height="16" fill="#fff" stroke="#111" stroke-width="2"/>' for k in range(6))
    + '<path d="M215 160V130" stroke="#111" stroke-width="4"/><path d="M209 132l6-14 6 14z" fill="#111"/>'
    + fluxo('M215 130V160H270V228', AM, 4) + '<path d="M270 228H300M276 234h18M282 240h6" stroke="#111" stroke-width="3"/>'
    + '<path d="M2 228H316" stroke="#111" stroke-width="3"/>' + txt(226, 124, 'ponta', tam=12) + txt(276, 200, 'cabo', tam=12) + txt(250, 246, 'terra', tam=11)),
}

# ------------------------------------------------------------------ resistores e lei de Ohm
def zigue(x, y, w=60, cor='#111', n=6, h=10):
    d = f'M{x} {y}' + ''.join(f'l{w/n/2:.1f} {(-h if k%2==0 else h)}' for k in range(n * 2 - 1)) + f'l{w/n/2:.1f} 0'
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="3.5" stroke-linejoin="round"/>'

VIS['resistores-lei-ohm'] = {
 'Conceito: 1ª lei de Ohm': (svg('0 0 300 120', 'Resistor com tensão U e corrente i; no gráfico U × i de um resistor ôhmico a reta passa pela origem',
    painel(2, 2, 296, 116) + '<path d="M14 60H60M120 60H150" stroke="#111" stroke-width="3.5"/>' + zigue(60, 60) + fluxo('M14 60H150', VM, 2)
    + txt(90, 40, 'R', tam=15, anc='middle') + txt(82, 96, 'i →', VM, 13, anc='middle')
    + '<path d="M180 104V18M176 104H290" stroke="#111" stroke-width="2.5"/>' + f'<path d="M180 104L280 28" stroke="{AZ}" stroke-width="4"/>'
    + txt(170, 22, 'U', tam=12, anc='end') + txt(288, 116, 'i', tam=12, anc='end') + txt(244, 82, 'reta', AZ, 12)), 'm'),

 'Conceito: 2ª lei de Ohm': (svg('0 0 300 120', 'Fio longo e fino tem mais resistência; fio curto e grosso, menos',
    painel(2, 2, 296, 116) + f'<rect x="20" y="30" width="200" height="8" rx="4" fill="{COBRE}" stroke="#111" stroke-width="2"/>' + txt(230, 40, 'R maior', VM, 13)
    + f'<rect x="20" y="70" width="90" height="26" rx="10" fill="{COBRE}" stroke="#111" stroke-width="2"/>' + txt(120, 88, 'R menor', VD, 13)
    + txt(20, 22, 'longo e fino', tam=11) + txt(20, 112, 'curto e grosso', tam=11)), 'm'),

 'Conceito: chuveiro': svg('0 0 320 250', 'Chuveiro: no inverno a resistência é menor, a corrente maior e a água sai mais quente',
    painel(2, 2, 154, 246, '#eaf3ff') + painel(164, 2, 154, 246, '#ffe9e4')
    + ''.join(f'<rect x="{40+162*k}" y="24" width="76" height="30" rx="8" fill="{CZ}" stroke="#111" stroke-width="3"/>' for k in range(2))
    + zigue(44, 74, 68, COBRE, 9, 8) + zigue(222, 74, 40, VM, 4, 8)
    + txt(79, 104, 'R maior', tam=13, anc='middle') + txt(241, 104, 'R menor', tam=13, anc='middle')
    + ''.join(f'<path d="M{56+k*12} 120v{30}" stroke="{AZ}" stroke-width="3" class="an-flui"/>' for k in range(4))
    + ''.join(f'<path d="M{218+k*12} 120v{30}" stroke="{VM}" stroke-width="3" class="an-flui"/>' for k in range(4))
    + ''.join(anim(f'<path d="M{222+28*k} 190q-8-10 0-20t0-20" fill="none" stroke="#999" stroke-width="3"/>', f'an-sobe an-d{k+1}') for k in range(3))
    + txt(79, 186, 'verão', AZ, 17, anc='middle') + txt(79, 208, 'i menor', tam=13, anc='middle') + txt(79, 226, 'água morna', tam=13, anc='middle')
    + txt(241, 214, 'inverno', VM, 17, anc='middle') + txt(241, 236, 'i maior, mais quente', tam=12, anc='middle')),

 'Conceito: não ôhmicos': svg('0 0 320 250', 'Gráficos U × i: resistor ôhmico dá reta; lâmpada dá curva',
    painel(2, 2, 316, 246) + '<path d="M40 210V30M36 210H300" stroke="#111" stroke-width="3"/>'
    + txt(30, 36, 'U', tam=14, anc='end') + txt(300, 230, 'i', tam=14, anc='end')
    + f'<path d="M40 210L180 40" stroke="{AZ}" stroke-width="4"/>' + txt(150, 58, 'ôhmico: reta', AZ, 13, anc='end')
    + f'<path d="M40 210C150 200 230 150 290 50" fill="none" stroke="{VM}" stroke-width="4"/>'
    + no_caminho('M40 210C150 200 230 150 290 50', lampada(0, 0, True, 9), 5)
    + txt(296, 110, 'lâmpada:', VM, 13, anc='end') + txt(296, 126, 'curva', VM, 13, anc='end')),
}

# ------------------------------------------------------------------ potência e energia elétrica
def barras_h(x, y, dados, escala, alt=22, gap=10, tam=13):
    """dados = [(rótulo, valor, cor, texto do valor)]; barras horizontais."""
    out = ''
    for k, (rot, v, cor, tv) in enumerate(dados):
        yy = y + k * (alt + gap)
        out += txt(x - 8, yy + alt * .7, rot, tam=tam, anc='end') + f'<rect x="{x}" y="{yy}" width="{max(3, v*escala):.1f}" height="{alt}" fill="{cor}" stroke="#111" stroke-width="2"/>' \
            + txt(x + max(3, v * escala) + 6, yy + alt * .7, tv, tam=tam - 1)
    return out

VIS['potencia-energia-eletrica'] = {
 'Conceito: potência elétrica': (svg('0 0 300 120', 'Aparelho de maior potência transforma mais energia por segundo: lâmpada fraca e lâmpada forte',
    painel(2, 2, 296, 116) + lampada(80, 56, True, 14) + txt(80, 104, '10 W', tam=14, anc='middle')
    + '<g transform="translate(210 56) scale(1.5)">' + lampada(0, 0, True, 14) + '</g>' + txt(210, 108, '100 W', tam=14, anc='middle')
    + txt(150, 20, 'P = U · i', tam=14, anc='middle')), 'm'),

 'Conceito: energia e kWh': (svg('0 0 300 120', 'Medidor de energia girando: 1 000 W ligados por 1 hora gastam 1 kWh',
    painel(2, 2, 296, 116) + '<rect x="24" y="22" width="110" height="78" rx="10" fill="#fff" stroke="#111" stroke-width="3"/>'
    + '<rect x="36" y="34" width="86" height="24" fill="#111"/>' + txt(79, 52, '0 0 4 7 kWh', '#ffd23f', 13, anc='middle')
    + '<circle cx="79" cy="80" r="15" fill="#fff" stroke="#111" stroke-width="2.5"/>'
    + anim('<circle cx="79" cy="80" r="13" fill="#e8e1cf"/><path d="M79 80V67" stroke="#111" stroke-width="1.5"/><path d="M79 80L90.3 86.5M79 80L67.7 86.5" stroke="#111" stroke-width="1.5"/>'
           '<path d="M79 80L79 67A13 13 0 0 1 88.2 70.8Z" fill="#ff4f3a"/><circle cx="79" cy="80" r="2.5" fill="#111"/>', 'an-gira')
    + txt(112, 84, 'disco', tam=10, anc='middle')
    + txt(214, 48, '1 000 W × 1 h', tam=14, anc='middle') + txt(214, 76, '= 1 kWh', VM, 18, anc='middle')), 'm'),

 'Conceito: eficiência': svg('0 0 320 250', 'Etiqueta de eficiência com faixas de A a E e comparação de consumo: LED gasta bem menos que a incandescente',
    painel(2, 2, 150, 246) + txt(77, 26, 'etiqueta', tam=13, anc='middle')
    + ''.join(f'<path d="M16 {40+30*k}h{60+14*k}l12 12-12 12H16z" fill="{c}" stroke="#111" stroke-width="2"/>' + txt(24, 58 + 30 * k, 'ABCDE'[k], '#fff', 14)
              for k, c in enumerate(['#11a36a', '#7ccf6a', '#ffd23f', '#ff9f43', '#ff4f3a']))
    + anim('<path d="M130 52l12-8v16z" fill="#111"/>', 'an-vaivem', '--dx:4px') + txt(77, 206, 'A: mais', tam=12, anc='middle') + txt(77, 222, 'eficiente', tam=12, anc='middle')
    + painel(160, 2, 158, 246) + txt(239, 26, 'mesma luz', tam=13, anc='middle')
    + lampada(200, 70, True, 16) + lampada(278, 70, True, 16)
    + txt(200, 112, 'LED', tam=13, anc='middle') + txt(278, 112, 'comum', tam=13, anc='middle')
    + f'<rect x="188" y="{226-24}" width="24" height="24" fill="{VD}" stroke="#111" stroke-width="2"/>' + f'<rect x="266" y="{226-90}" width="24" height="90" fill="{VM}" stroke="#111" stroke-width="2"/>'
    + '<path d="M170 226H310" stroke="#111" stroke-width="2.5"/>' + txt(239, 244, 'energia gasta', tam=12, anc='middle')),

 'Conceito: disjuntor': svg('0 0 320 250', 'Mesmo chuveiro de 5 500 watts: 25 ampères em 220 volts e cerca de 43 ampères em 127 volts; o disjuntor desarma se a corrente passar do limite',
    painel(2, 2, 316, 246) + txt(160, 28, 'chuveiro de 5 500 W', tam=14, anc='middle')
    + barras_h(80, 44, [('220 V', 25, AZ, '25 A'), ('127 V', 43, VM, '≈ 43 A')], 4.2, 26, 14, 14)
    + txt(160, 132, 'corrente maior: fio mais grosso', tam=12, anc='middle')
    + '<rect x="120" y="148" width="80" height="88" rx="8" fill="#eee" stroke="#111" stroke-width="3"/>'
    + anim('<rect x="148" y="166" width="24" height="34" rx="4" fill="#111"/>', 'an-sobe', '--dy:9px')
    + txt(160, 228, 'disjuntor', tam=12, anc='middle') + txt(214, 184, 'desarma se', tam=12) + txt(214, 200, 'passar do limite', tam=12)),
}

# ------------------------------------------------------------------ circuitos
VIS['circuitos-serie-paralelo'] = {
 'Conceito: série': (svg('0 0 300 120', 'Duas lâmpadas em série: um único caminho, a mesma corrente passa pelas duas',
    painel(2, 2, 296, 116) + '<path d="M40 30H260V96H40z" fill="none" stroke="#111" stroke-width="4"/>' + fluxo('M40 30H260V96H40z', VM, 2)
    + bateria(40, 63, 40) + lampada(120, 30, True, 12) + lampada(200, 30, True, 12) + txt(160, 114, 'um caminho só', tam=12, anc='middle')), 'm'),
 'Conceito: paralelo': (svg('0 0 300 120', 'Duas lâmpadas em paralelo: cada uma num ramo, ambas com a mesma tensão',
    painel(2, 2, 296, 116) + '<path d="M40 24H240V102H40zM170 24V102" fill="none" stroke="#111" stroke-width="4"/>'
    + fluxo('M40 24H170V102H40', VM, 2) + fluxo('M170 24H240V102H170', VM, 2)
    + bateria(40, 63, 40) + lampada(170, 63, True, 12) + lampada(240, 63, True, 12) + txt(150, 116, 'cada uma no seu ramo', tam=12, anc='middle')), 'm'),
 'Conceito: instalação de casa': svg('0 0 320 250', 'Na casa, aparelhos ficam em paralelo na rede; cada aparelho ligado aumenta a corrente total',
    painel(2, 2, 316, 246) + '<path d="M30 50H300M30 200H300" stroke="#111" stroke-width="4"/>'
    + txt(30, 40, 'fase', VM, 12) + txt(30, 222, 'neutro', AZ, 12)
    + ''.join(f'<path d="M{90+70*k} 50V200" stroke="#111" stroke-width="3"/>' for k in range(3))
    + lampada(90, 110, True, 15) + f'<rect x="140" y="98" width="40" height="40" rx="6" fill="{AZ}" stroke="#111" stroke-width="3"/>' + txt(160, 124, 'TV', '#fff', 12, anc='middle')
    + f'<rect x="210" y="92" width="40" height="52" rx="6" fill="#fff" stroke="#111" stroke-width="3"/>' + anim('<rect x="216" y="100" width="28" height="10" fill="#9fd4ff"/>', 'an-pisca') + txt(258, 128, 'geladeira', tam=11)
    + fluxo('M30 50H230', VM, 2) + seta(250, 74, 290, 74, VM, 3) + txt(160, 240, 'mesma tensão em todos; a corrente total soma', tam=12, anc='middle')),
}

# ------------------------------------------------------------------ pilhas, baterias e geradores
VIS['pilhas-baterias-geradores'] = {
 'Conceito: geradores': svg('0 0 320 250', 'Geradores transformam outras energias em elétrica: pilha (química), usina (movimento), painel solar (luz)',
    painel(2, 2, 100, 246, '#fff4c2') + painel(110, 2, 100, 246, '#dfe8ff') + painel(218, 2, 100, 246, '#dff7e8')
    + bateria(52, 100, 70) + txt(52, 186, 'química', tam=13, anc='middle') + txt(52, 204, '→ elétrica', tam=12, anc='middle')
    + anim(''.join(f'<path d="M160 100L{160+38*math.cos(a):.1f} {100+38*math.sin(a):.1f}" stroke="#111" stroke-width="7" stroke-linecap="round"/>' for a in (0, 2.09, 4.19)), 'an-gira-r')
    + '<circle cx="160" cy="100" r="8" fill="#111"/><path d="M160 108V160" stroke="#111" stroke-width="4"/>'
    + txt(160, 186, 'movimento', tam=13, anc='middle') + txt(160, 204, '→ elétrica', tam=12, anc='middle')
    + anim(f'<circle cx="290" cy="36" r="14" fill="{AM}" stroke="#111" stroke-width="2.5"/>', 'an-pulsa')
    + '<path d="M232 140l20-50h54l-20 50z" fill="#2d5bff" stroke="#111" stroke-width="3"/><path d="M246 115h52M258 90l-12 50M276 90l-12 50" stroke="#9fd4ff" stroke-width="2"/>'
    + txt(268, 186, 'luz', tam=13, anc='middle') + txt(268, 204, '→ elétrica', tam=12, anc='middle')),

 'Conceito: equação do gerador': (svg('0 0 300 120', 'Gerador real: fem com resistência interna; parte da energia vira calor dentro dele',
    painel(2, 2, 296, 116) + '<rect x="30" y="24" width="150" height="74" rx="12" fill="none" stroke="#111" stroke-width="2.5" stroke-dasharray="6 5"/>'
    + bateria(64, 61, 44) + '<path d="M78 61H96" stroke="#111" stroke-width="3"/>' + zigue(96, 61, 50) + '<path d="M146 61H230" stroke="#111" stroke-width="3"/>'
    + txt(64, 112, 'ε', tam=15, anc='middle') + txt(121, 44, 'r', tam=15, anc='middle')
    + ''.join(anim(f'<path d="M{110+12*k} 86q-5-6 0-12t0-12" fill="none" stroke="{VM}" stroke-width="2.5"/>', f'an-sobe an-d{k+1}', '--dy:3px') for k in range(3))
    + txt(240, 54, 'U = ε − r·i', tam=14, anc='middle')), 'm'),

 'Conceito: baterias': svg('0 0 320 250', 'Duas pilhas de 1,5 volt em série dão 3 volts; bateria de celular de 3,7 volts e 4 000 miliampère-hora; descarte em ponto de coleta',
    painel(2, 2, 316, 120) + bateria(60, 62, 56) + bateria(104, 62, 56) + txt(82, 112, '1,5 V + 1,5 V', tam=13, anc='middle')
    + seta(140, 62, 176, 62, PR, 4) + txt(232, 70, '= 3 V', VM, 24, anc='middle')
    + painel(2, 128, 154, 120) + '<rect x="50" y="146" width="56" height="88" rx="10" fill="#111"/><rect x="56" y="156" width="44" height="66" rx="4" fill="#9fd4ff"/>'
    + anim(f'<rect x="64" y="176" width="28" height="40" fill="{VD}"/>', 'an-pisca') + '<rect x="70" y="168" width="16" height="6" fill="#111"/>'
    + txt(79, 244, '3,7 V · 4 000 mAh', tam=11, anc='middle')
    + painel(164, 128, 154, 120, '#dff7e8') + '<path d="M206 156h72l-8 76h-56z" fill="#7ccf6a" stroke="#111" stroke-width="3"/><path d="M200 150h84" stroke="#111" stroke-width="5"/>'
    + bateria(242, 196, 30) + txt(241, 244, 'ponto de coleta', tam=12, anc='middle')),
}

# ------------------------------------------------------------------ matriz energética do ES
VIS['matriz-energetica-es-brasil'] = {
 'Conceito: matriz elétrica do Brasil': svg('0 0 320 250', 'Matriz elétrica do Brasil em 2025: hidráulica 51%, eólica 15%, solar 11%, biomassa 8%, outras não renováveis cerca de 13%',
    painel(2, 2, 316, 246) + txt(160, 26, 'Brasil, 2025 (EPE)', tam=14, anc='middle')
    + barras_h(118, 40, [('hidráulica', 51, AZ, '51%'), ('eólica', 15, '#9fd4ff', '15%'), ('solar', 11, AM, '11%'), ('biomassa', 8, VD, '8%'), ('não renováveis', 13, '#777', '≈ 13%')], 3.0, 24, 12, 13)
    + txt(160, 236, 'renováveis: cerca de 87%', VD, 14, anc='middle')),

 'Conceito: o ES': svg('0 0 320 250', 'Capacidade de geração do Espírito Santo em setembro de 2026: solar em telhados e terrenos cerca de 1 373 MW, termelétricas cerca de 1 257 MW, hidrelétricas cerca de 531 MW; em 2025, 61,7% gerado no estado e 38,3% vindo de fora',
    painel(2, 2, 316, 246) + txt(160, 26, 'ES: capacidade (ARSP, set. 2026)', tam=13, anc='middle')
    + barras_h(110, 40, [('solar (telhados)', 1373, AM, '≈ 1 370 MW'), ('termelétricas', 1257, '#777', '≈ 1 260 MW'), ('hidrelétricas', 531, AZ, '≈ 530 MW')], .085, 24, 12, 13)
    + txt(160, 166, 'eletricidade consumida em 2025', tam=12, anc='middle')
    + f'<rect x="20" y="178" width="{280*.617:.0f}" height="30" fill="{VD}" stroke="#111" stroke-width="2"/><rect x="{20+280*.617:.0f}" y="178" width="{280*.383:.0f}" height="30" fill="#ffb3a8" stroke="#111" stroke-width="2"/>'
    + txt(106, 199, 'gerada no ES: 61,7%', '#fff', 12, anc='middle') + txt(247, 199, 'de fora: 38,3%', tam=12, anc='middle')
    + txt(160, 236, 'a solar já é a maior fatia', AM, 13, anc='middle')),

 'Conceito: impactos': svg('0 0 320 250', 'Cada fonte tem vantagens e impactos: termelétrica emite fumaça, hidrelétrica alaga áreas, eólica e solar dependem do vento e do sol',
    painel(2, 2, 154, 120, '#eeeeee') + painel(164, 2, 154, 120, '#dfe8ff') + painel(2, 128, 154, 120, '#e9f7ff') + painel(164, 128, 154, 120, '#fff4c2')
    + '<rect x="40" y="60" width="70" height="40" fill="#c9b79c" stroke="#111" stroke-width="3"/><rect x="88" y="30" width="14" height="30" fill="#999" stroke="#111" stroke-width="2.5"/>'
    + ''.join(anim(f'<circle cx="{98+10*k}" cy="{22-8*k}" r="{6+2*k}" fill="#777" opacity=".7"/>', f'an-sobe an-d{k+1}', '--dy:5px') for k in range(3))
    + txt(79, 116, 'térmica: emite CO₂', tam=11, anc='middle')
    + '<path d="M180 60h120v40H180z" fill="#9fd4ff" stroke="#111" stroke-width="2"/><path d="M230 40h14v66h-14z" fill="#999" stroke="#111" stroke-width="2.5"/>'
    + fluxo('M244 96H300', AZ, 3) + txt(241, 116, 'hidrelétrica: alaga áreas', tam=11, anc='middle')
    + '<path d="M79 160V232" stroke="#111" stroke-width="4"/>' + anim(''.join(f'<path d="M79 160L{79+34*math.cos(a):.1f} {160+34*math.sin(a):.1f}" stroke="#111" stroke-width="5" stroke-linecap="round"/>' for a in (0, 2.09, 4.19)), 'an-gira-r')
    + txt(79, 244, 'eólica: depende do vento', tam=11, anc='middle')
    + anim(f'<circle cx="290" cy="150" r="12" fill="{AM}" stroke="#111" stroke-width="2.5"/>', 'an-pulsa')
    + '<path d="M196 220l16-40h56l-16 40z" fill="#2d5bff" stroke="#111" stroke-width="3"/>' + txt(241, 244, 'solar: só de dia', tam=11, anc='middle')),
}

# ------------------------------------------------------------------ magnetismo
def ima(x, y, w=90, h=30, ns='NS'):
    """Ímã em barra; ns='NS' = N à esquerda."""
    c1, c2 = (VM, AZ) if ns == 'NS' else (AZ, VM)
    return (f'<rect x="{x}" y="{y}" width="{w/2}" height="{h}" fill="{c1}" stroke="#111" stroke-width="3"/>'
            f'<rect x="{x+w/2}" y="{y}" width="{w/2}" height="{h}" fill="{c2}" stroke="#111" stroke-width="3"/>'
            + txt(x + w / 4, y + h / 2 + 5, ns[0], '#fff', 14, anc='middle') + txt(x + 3 * w / 4, y + h / 2 + 5, ns[1], '#fff', 14, anc='middle'))


def agulha(x, y, ang=0, r=13, cls=''):
    """Bússola: ponta vermelha (norte) aponta no ângulo ang (graus, 0 = direita)."""
    a = f'<g transform="translate({x} {y}) rotate({ang})"><path d="M{r*.85} 0L0 {-r*.28}L0 {r*.28}z" fill="{VM}"/><path d="M{-r*.85} 0L0 {-r*.28}L0 {r*.28}z" fill="{AZ}"/></g>'
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#111" stroke-width="2"/>' + (anim(a, cls) if cls else a)


def linhas_ima(cx, cy, w, n=4, cor=AZ):
    """Linhas de campo por fora de um ímã horizontal (N à esquerda... aqui N à direita: saem da direita, entram na esquerda)."""
    out = ''
    for k in range(1, n + 1):
        hh = 18 * k
        for sgn in (-1, 1):
            d = f'M{cx+w/2} {cy}C{cx+w/2+hh*1.6} {cy+sgn*hh*1.8} {cx-w/2-hh*1.6} {cy+sgn*hh*1.8} {cx-w/2} {cy}'
            out += f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="2.2" class="an-flui"/>'
    return out

VIS['imas-bussola-campo-terra'] = {
 'Conceito: polos': svg('0 0 320 250', 'Polos iguais se repelem, polos diferentes se atraem; ímã partido continua com dois polos',
    painel(2, 2, 316, 246)
    + anim(ima(20, 30, 90, 30, 'NS'), 'an-vaivem', '--dx:5px') + ima(140, 30, 90, 30, 'NS') + txt(240, 50, 'atraem', VD, 13)
    + anim(ima(20, 96, 90, 30, 'NS'), 'an-vaivem', '--dx:-5px') + ima(140, 96, 90, 30, 'SN') + txt(240, 116, 'repelem', VM, 13)
    + txt(160, 166, 'partindo o ímã:', tam=13, anc='middle') + ima(40, 180, 70, 26, 'NS') + ima(126, 180, 70, 26, 'NS') + ima(212, 180, 70, 26, 'NS')
    + txt(160, 236, 'cada pedaço tem N e S', tam=13, anc='middle')),

 'Conceito: campo magnético': svg('0 0 320 250', 'Linhas de campo de um ímã saem do polo N e entram no polo S; bússolas se alinham com elas',
    painel(2, 2, 316, 246) + linhas_ima(160, 125, 100, 4) + ima(110, 110, 100, 30, 'SN')
    + agulha(160, 40, 180) + agulha(160, 210, 180) + agulha(250, 125, 0) + agulha(70, 125, 0)
    + txt(160, 20, 'saem do N, entram no S', tam=13, anc='middle')),

 'Conceito: usos': svg('0 0 320 250', 'Usos dos ímãs: bússola, ímã de geladeira, alto-falante e cartão',
    painel(2, 2, 154, 120) + painel(164, 2, 154, 120) + painel(2, 128, 154, 120) + painel(164, 128, 154, 120)
    + agulha(79, 54, -90, 30, 'an-balanca') + txt(79, 112, 'bússola', tam=13, anc='middle')
    + '<rect x="196" y="16" width="90" height="80" rx="6" fill="#fff" stroke="#111" stroke-width="3"/>' + f'<rect x="216" y="34" width="30" height="22" rx="4" fill="{AM}" stroke="#111" stroke-width="2"/><rect x="250" y="44" width="22" height="22" rx="11" fill="{VM}" stroke="#111" stroke-width="2"/>'
    + txt(241, 112, 'geladeira', tam=13, anc='middle')
    + '<path d="M40 160h40l30-20v80l-30-20H40z" fill="#ddd" stroke="#111" stroke-width="3"/>' + ''.join(f'<path d="M{120+12*k} 162q10 18 0 36" fill="none" stroke="{AZ}" stroke-width="3" class="an-pisca an-d{k+1}"/>' for k in range(3))
    + txt(79, 238, 'alto-falante', tam=13, anc='middle')
    + f'<rect x="196" y="150" width="96" height="60" rx="8" fill="{AZ}" stroke="#111" stroke-width="3"/><rect x="196" y="162" width="96" height="12" fill="#111"/>' + txt(241, 238, 'tarja magnética', tam=12, anc='middle')),
}

def fio_ponto(x, y, entra=False, r=12):
    mk = (f'<path d="M{x-5} {y-5}l10 10M{x+5} {y-5}l-10 10" stroke="#111" stroke-width="3"/>' if entra else f'<circle cx="{x}" cy="{y}" r="3.5" fill="#111"/>')
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{COBRE}" stroke="#111" stroke-width="3"/>' + mk

VIS['campo-magnetico-correntes'] = {
 'Conceito: Oersted': svg('0 0 320 250', 'Experiência de Oersted: com a chave aberta a bússola aponta para o norte; fechando, a agulha gira',
    painel(2, 2, 316, 246) + '<path d="M30 70H290" stroke="#111" stroke-width="5"/>' + fluxo('M30 70H290', VM, 2)
    + bateria(30, 120, 50) + '<path d="M30 145V200H290V70" fill="none" stroke="#111" stroke-width="5"/>'
    + agulha(160, 120, -90, 34, 'an-balanca') + txt(160, 180, 'bússola sob o fio', tam=13, anc='middle')
    + txt(160, 54, 'corrente no fio', VM, 13, anc='middle') + txt(160, 232, 'a agulha se mexe: corrente cria campo', tam=12, anc='middle')),

 'Conceito: fio reto': (svg('0 0 300 120', 'Fio com corrente saindo do quadro e linhas de campo circulares em volta',
    painel(2, 2, 296, 116) + ''.join(f'<circle cx="150" cy="60" r="{r}" fill="none" stroke="{AZ}" stroke-width="2" class="an-flui"/>' for r in (22, 36, 50))
    + fio_ponto(150, 60) + txt(16, 20, '• saindo', tam=12) + txt(216, 112, 'anti-horário', AZ, 12)), 'm'),

 'Conceito: espira e solenoide': (svg('0 0 300 120', 'Solenoide com corrente: campo forte dentro e polos N e S nas pontas, como um ímã',
    painel(2, 2, 296, 116) + ''.join(f'<ellipse cx="{100+12*k}" cy="60" rx="5" ry="30" fill="none" stroke="{COBRE}" stroke-width="4"/>' for k in range(9))
    + ''.join(fluxo(f'M60 {50+10*k}H250', AZ, 2) for k in range(3)) + txt(44, 66, 'S', AZ, 18, anc='middle') + txt(262, 66, 'N', VM, 18, anc='middle')), 'm'),

 'Conceito: eletroímãs': svg('0 0 320 250', 'Eletroímã: bobina com núcleo de ferro atrai clipes quando a corrente passa',
    painel(2, 2, 316, 246) + f'<rect x="60" y="60" width="200" height="40" rx="6" fill="{CZ}" stroke="#111" stroke-width="3"/>'
    + ''.join(f'<ellipse cx="{80+16*k}" cy="80" rx="6" ry="28" fill="none" stroke="{COBRE}" stroke-width="5"/>' for k in range(11))
    + bateria(160, 30, 34).replace('rotate', '') + '<path d="M146 30H40V80H60M174 30H290V80H260" fill="none" stroke="#111" stroke-width="3"/>'
    + ''.join(anim(f'<path d="M{100+40*k} 178v-18a8 8 0 0 1 16 0v26a6 6 0 0 1-12 0v-20" fill="none" stroke="#777" stroke-width="4"/>', f'an-sobe an-d{k+1}', '--dy:12px') for k in range(4))
    + txt(160, 232, 'liga a corrente: atrai; desliga: solta', tam=13, anc='middle')),
}

VIS['forca-magnetica'] = {
 'Conceito: força na carga': (svg('0 0 300 120', 'Carga positiva com velocidade para a direita num campo entrando no quadro sofre força para cima',
    painel(2, 2, 296, 116) + ''.join(txt(30 + 40 * (k % 7), 30 + 34 * (k // 7), '×', '#9fb4ff', 16, anc='middle') for k in range(21))
    + q(140, 66, '+', 11) + seta(152, 66, 210, 66, AZ, 4) + seta(140, 54, 140, 16, VD, 4)
    + txt(214, 82, 'v', AZ, 14) + txt(148, 26, 'F', VD, 14) + txt(250, 112, '× B entrando', tam=11, anc='middle')), 'm'),

 'Conceito: movimento circular': svg('0 0 320 250', 'Carga girando em círculo num campo magnético; a força aponta sempre para o centro',
    painel(2, 2, 316, 246) + ''.join(txt(30 + 44 * (k % 7), 34 + 44 * (k // 7), '×', '#b9c7ff', 18, anc='middle') for k in range(35))
    + '<circle cx="160" cy="125" r="80" fill="none" stroke="#ff9f43" stroke-width="3" stroke-dasharray="6 6"/>'
    + no_caminho('M240 125A80 80 0 1 0 80 125A80 80 0 1 0 240 125', q(0, 0, '+', 10) + seta(12, 0, 46, 0, AZ, 3) + seta(0, -12, 0, -44, VD, 3), 6, 0, True)
    + '<circle cx="160" cy="125" r="4" fill="#111"/>' + txt(160, 240, 'azul: velocidade · verde: força (para o centro)', tam=12, anc='middle')),

 'Conceito: motor e alto-falante': svg('0 0 320 250', 'Motor elétrico: espira com corrente entre ímãs gira; alto-falante: bobina presa ao cone vibra',
    painel(2, 2, 316, 140) + f'<rect x="20" y="30" width="44" height="90" fill="{VM}" stroke="#111" stroke-width="3"/><rect x="256" y="30" width="44" height="90" fill="{AZ}" stroke="#111" stroke-width="3"/>'
    + txt(42, 80, 'N', '#fff', 18, anc='middle') + txt(278, 80, 'S', '#fff', 18, anc='middle')
    + anim(f'<rect x="110" y="36" width="100" height="66" fill="none" stroke="{COBRE}" stroke-width="7"/>', 'an-vira') + '<path d="M160 26V112" stroke="#111" stroke-width="2" stroke-dasharray="4 4"/>'
    + txt(160, 132, 'motor: a espira gira', tam=12, anc='middle')
    + painel(2, 148, 316, 100) + '<path d="M60 180h40l40-24v84l-40-24H60z" fill="#ddd" stroke="#111" stroke-width="3"/>'
    + f'<rect x="64" y="186" width="30" height="28" fill="{VM}" stroke="#111" stroke-width="2"/>'
    + anim('<path d="M140 156v84" stroke="#111" stroke-width="5"/>', 'an-vaivem', '--dx:4px')
    + ''.join(f'<path d="M{170+14*k} 180q12 20 0 40" fill="none" stroke="{AZ}" stroke-width="3" class="an-pisca an-d{k+1}"/>' for k in range(3))
    + txt(232, 204, 'alto-falante:', tam=12) + txt(232, 220, 'o cone vibra', tam=12)),
}

VIS['inducao-lei-lenz'] = {
 'Conceito: fluxo': (svg('0 0 300 120', 'Espira de frente para o campo tem fluxo máximo; de lado, fluxo zero',
    painel(2, 2, 296, 116) + ''.join(fluxo(f'M{20+18*k} 104V14', AZ, 2) for k in range(15))
    + f'<ellipse cx="80" cy="60" rx="38" ry="12" fill="#ffd23f55" stroke="{VM}" stroke-width="4"/>' + f'<path d="M190 30v60" stroke="{VM}" stroke-width="5"/>'
    + txt(80, 110, 'de frente: máximo', tam=11, anc='middle') + txt(220, 110, 'de lado: zero', tam=11, anc='middle')), 'm'),

 'Conceito: Faraday': (svg('0 0 300 120', 'Ímã entrando e saindo de uma bobina faz o ponteiro do galvanômetro mexer',
    painel(2, 2, 296, 116) + ''.join(f'<ellipse cx="{170+10*k}" cy="50" rx="5" ry="24" fill="none" stroke="{COBRE}" stroke-width="4"/>' for k in range(6))
    + anim(ima(40, 36, 90, 28, 'SN'), 'an-vaivem', '--dx:22px')
    + '<path d="M210 100a22 22 0 0 1 44 0z" fill="#fff" stroke="#111" stroke-width="2.5"/>' + anim('<path d="M232 100L232 82" stroke="#ff4f3a" stroke-width="3"/>', 'an-balanca')
    + '<path d="M165 74V100H210M225 74" fill="none" stroke="#111" stroke-width="2"/>'), 'm'),

 'Conceito: Lenz': svg('0 0 320 250', 'Lei de Lenz: aproximando o polo N, a bobina cria um N que repele; afastando, cria um S que atrai',
    painel(2, 2, 316, 120) + painel(2, 128, 316, 120)
    + anim(ima(20, 48, 100, 30, 'SN'), 'an-vaivem', '--dx:8px') + seta(126, 34, 156, 34, PR, 3) + txt(60, 30, 'aproxima', tam=13)
    + ''.join(f'<ellipse cx="{196+10*k}" cy="63" rx="5" ry="30" fill="none" stroke="{COBRE}" stroke-width="4"/>' for k in range(8))
    + q(176, 30, '+', 0).replace('r="0"', 'r="0"') + f'<circle cx="182" cy="108" r="12" fill="{VM}" stroke="#111" stroke-width="2"/>' + txt(182, 113, 'N', '#fff', 12, anc='middle')
    + txt(204, 113, 'a bobina repele', VM, 12)
    + anim(ima(20, 174, 100, 30, 'SN'), 'an-vaivem', '--dx:8px') + seta(150, 160, 120, 160, PR, 3) + txt(60, 156, 'afasta', tam=13)
    + ''.join(f'<ellipse cx="{196+10*k}" cy="189" rx="5" ry="30" fill="none" stroke="{COBRE}" stroke-width="4"/>' for k in range(8))
    + f'<circle cx="182" cy="234" r="12" fill="{AZ}" stroke="#111" stroke-width="2"/>' + txt(182, 239, 'S', '#fff', 12, anc='middle') + txt(204, 239, 'a bobina puxa', AZ, 12)),

 'Conceito: aplicações': svg('0 0 320 250', 'Aplicações da indução: usina, carregador sem fio, fogão de indução e freio magnético',
    painel(2, 2, 154, 120, '#dfe8ff') + painel(164, 2, 154, 120) + painel(2, 128, 154, 120, '#ffe9e4') + painel(164, 128, 154, 120)
    + anim(''.join(f'<path d="M79 56L{79+34*math.cos(a):.1f} {56+34*math.sin(a):.1f}" stroke="#111" stroke-width="7" stroke-linecap="round"/>' for a in (0, 2.09, 4.19)), 'an-gira-r')
    + txt(79, 112, 'usina', tam=13, anc='middle')
    + '<rect x="196" y="66" width="90" height="16" rx="8" fill="#555" stroke="#111" stroke-width="2"/><rect x="214" y="22" width="54" height="40" rx="8" fill="#111"/>'
    + anim('<path d="M206 88q35 10 70 0" fill="none" stroke="#11a36a" stroke-width="3"/>', 'an-pisca') + txt(241, 112, 'carregador sem fio', tam=12, anc='middle')
    + ''.join(f'<circle cx="79" cy="184" r="{r}" fill="none" stroke="{VM}" stroke-width="2.5" class="an-pisca an-d{k+1}"/>' for k, r in enumerate((10, 22, 34)))
    + '<rect x="30" y="160" width="98" height="12" fill="#555"/>' + txt(79, 238, 'fogão de indução', tam=12, anc='middle')
    + '<path d="M180 200h120" stroke="#111" stroke-width="3"/>' + carro(200, 176, AM, 1.3) + seta(290, 160, 250, 160, VM, 3) + txt(241, 238, 'freio magnético', tam=12, anc='middle')),
}

VIS['geradores-transformadores-ca'] = {
 'Conceito: gerador': svg('0 0 320 250', 'Gerador: espira girando entre ímãs produz tensão alternada em forma de senoide',
    painel(2, 2, 316, 246) + f'<rect x="16" y="40" width="40" height="90" fill="{VM}" stroke="#111" stroke-width="3"/><rect x="144" y="40" width="40" height="90" fill="{AZ}" stroke="#111" stroke-width="3"/>'
    + txt(36, 90, 'N', '#fff', 16, anc='middle') + txt(164, 90, 'S', '#fff', 16, anc='middle')
    + anim(f'<rect x="72" y="52" width="56" height="66" fill="none" stroke="{COBRE}" stroke-width="6"/>', 'an-vira') + '<path d="M100 40V130" stroke="#111" stroke-width="2" stroke-dasharray="4 4"/>'
    + '<path d="M200 85H306M206 30V140" stroke="#111" stroke-width="2"/>'
    + f'<path d="M206 85C220 30 236 30 250 85S280 140 294 85" fill="none" stroke="{VD}" stroke-width="4" class="an-flui"/>'
    + txt(256, 160, 'tensão alternada', VD, 12, anc='middle') + txt(100, 160, 'espira girando', tam=12, anc='middle')
    + txt(160, 210, 'tomada no Brasil: 60 ciclos', tam=14, anc='middle') + txt(160, 230, 'por segundo (60 Hz)', tam=14, anc='middle')),

 'Conceito: transformador': (svg('0 0 300 120', 'Transformador: primário e secundário no mesmo núcleo de ferro',
    painel(2, 2, 296, 116) + '<rect x="90" y="18" width="120" height="84" fill="none" stroke="#555" stroke-width="12"/>'
    + ''.join(f'<ellipse cx="90" cy="{32+8*k}" rx="16" ry="4" fill="none" stroke="{VM}" stroke-width="3"/>' for k in range(8))
    + ''.join(f'<ellipse cx="210" cy="{44+8*k}" rx="16" ry="4" fill="none" stroke="{AZ}" stroke-width="3"/>' for k in range(4))
    + txt(46, 66, 'primário', VM, 12, anc='middle') + txt(256, 66, 'secundário', AZ, 12, anc='middle')
    + fluxo('M90 18H210V102H90z', '#ffd23f', 3)), 'm'),

 'Conceito: transmissão': svg('0 0 320 250', '100 megawatts a 10 quilovolts exigem 10 000 ampères; a 500 quilovolts, só 200; a perda cai 2 500 vezes',
    painel(2, 2, 316, 246) + txt(160, 28, '100 MW transmitidos', tam=14, anc='middle')
    + barras_h(84, 46, [('10 kV', 10000, VM, '10 000 A'), ('500 kV', 200, VD, '200 A')], .018, 28, 16, 14)
    + txt(160, 146, 'perda nos fios = R · i²', tam=14, anc='middle') + txt(160, 172, 'corrente 50 × menor', tam=14, anc='middle')
    + txt(160, 200, 'perda 2 500 × menor', VM, 18, anc='middle')
    + ''.join(f'<path d="M{20+100*k} 240l12-24 12 24" fill="none" stroke="#777" stroke-width="3"/>' for k in range(3)) + fluxo('M32 218H232', AM, 2.5)),
}

# ================================================================== desenhos dos exemplos resolvidos
# Vão dentro do cartão do enunciado (modo automático em slide de exemplo). viewBox 300 × 140.
def ex(rot, corpo):
    return svg('0 0 300 140', rot, corpo)

def resistor_h(x, y, w=60, rot_=''):
    return zigue(x, y, w) + (txt(x + w / 2, y - 14, rot_, tam=14, anc='middle') if rot_ else '')

EXEMPLOS_3 = {
 'campo-eletrico': ('Exemplo resolvido: campo e força', ex('Carga Q de 4 microcoulombs e, a 20 cm, uma carga negativa que é puxada para Q',
    radial(70, 70, '+', 16, 46) + txt(70, 128, 'Q = 4 µC', tam=13, anc='middle')
    + '<path d="M70 104H230" stroke="#111" stroke-width="2"/>' + txt(150, 122, '20 cm', tam=13, anc='middle')
    + q(230, 70, '−', 11) + seta(216, 70, 176, 70, PR, 4) + txt(196, 54, 'F', tam=14, anc='middle') + txt(256, 74, '−2 nC', tam=12))),
 'campo-magnetico-correntes': ('Exemplo resolvido: campo de correntes', ex('Fio com 10 A e ponto a 5 cm; solenoide de 500 voltas e 25 cm',
    ''.join(f'<circle cx="60" cy="66" r="{r}" fill="none" stroke="{AZ}" stroke-width="2" class="an-flui"/>' for r in (24, 44)) + fio_ponto(60, 66)
    + '<circle cx="104" cy="66" r="4" fill="#ff4f3a"/>' + txt(60, 128, '10 A · 5 cm', tam=12, anc='middle')
    + ''.join(f'<ellipse cx="{170+11*k}" cy="66" rx="5" ry="26" fill="none" stroke="{COBRE}" stroke-width="4"/>' for k in range(10))
    + txt(220, 116, '500 voltas', tam=12, anc='middle') + txt(220, 132, '25 cm · 2 A', tam=12, anc='middle'))),
 'carga-condutores-isolantes': ('Exemplo resolvido: número de elétrons', ex('Pessoa com carga negativa de 3,2 microcoulombs: elétrons a mais',
    pessoa(60, 132, PELES[3], VD, '#555', 'curto', esc=.9) + ''.join(anim(q(110 + 28 * (k % 6), 40 + 30 * (k // 6), '−', 9), f'an-pisca an-d{k%3+1}') for k in range(18))
    + txt(190, 134, 'Q = −3,2 µC', tam=14, anc='middle'))),
 'circuitos-serie-paralelo': ('Exemplo resolvido: circuito misto', ex('Bateria de 12 V, resistor de 4 ohms em série com 6 ohms e 3 ohms em paralelo',
    '<path d="M30 50V30H60M110 30H170M170 12V52M230 12V52M230 30H270V120H30V90" fill="none" stroke="#111" stroke-width="3"/>'
    + '<path d="M170 12H180M220 12H230M170 52H180M220 52H230" stroke="#111" stroke-width="3"/>'
    + fluxo('M270 120H30', VM, 1.5) + bateria(30, 70, 40) + txt(46, 74, '12 V', tam=11)
    + resistor_h(60, 30, 50) + txt(85, 18, '4 Ω', tam=13, anc='middle')
    + zigue(180, 12, 40) + zigue(180, 52, 40) + txt(200, 0 + 34, '6 Ω', tam=11, anc='middle') + txt(200, 74, '3 Ω', tam=11, anc='middle'))),
 'corrente-eletrica': ('Exemplo resolvido: carga e corrente', ex('Celular carregando com 2 ampères durante 1 hora',
    '<rect x="30" y="20" width="60" height="104" rx="10" fill="#111"/><rect x="36" y="30" width="48" height="84" rx="4" fill="#9fd4ff"/>'
    + anim(f'<rect x="48" y="60" width="24" height="40" fill="{VD}"/>', 'an-pisca') + '<path d="M90 100C140 100 140 70 190 70H270" fill="none" stroke="#111" stroke-width="4"/>'
    + ''.join(no_caminho('M270 70H190C140 70 140 100 90 100', eletron(5), 3, k * .75) for k in range(4))
    + txt(200, 40, 'i = 2,0 A', VM, 15, anc='middle') + txt(200, 120, 'Δt = 1 h', tam=15, anc='middle'))),
 'forca-magnetica': ('Exemplo resolvido: força magnética', ex('Próton entrando perpendicular a um campo de 0,10 tesla e fazendo um arco de círculo',
    ''.join(txt(30 + 34 * (k % 8), 28 + 30 * (k // 8), '×', '#9fb4ff', 15, anc='middle') for k in range(32))
    + '<path d="M20 120H120A70 70 0 0 0 190 50" fill="none" stroke="#ff9f43" stroke-width="3" stroke-dasharray="6 5"/>'
    + q(120, 120, '+', 9) + seta(130, 120, 166, 120, AZ, 3) + seta(120, 108, 120, 78, VD, 3) + txt(250, 132, 'B = 0,10 T', tam=12, anc='middle'))),
 'geradores-transformadores-ca': ('Exemplo resolvido: transformador', ex('Transformador: 220 V e 1 100 voltas no primário; 12 V no secundário',
    '<rect x="100" y="20" width="100" height="100" fill="none" stroke="#555" stroke-width="12"/>'
    + ''.join(f'<ellipse cx="100" cy="{30+7*k}" rx="14" ry="3.5" fill="none" stroke="{VM}" stroke-width="2.5"/>' for k in range(12))
    + ''.join(f'<ellipse cx="200" cy="{56+7*k}" rx="14" ry="3.5" fill="none" stroke="{AZ}" stroke-width="2.5"/>' for k in range(4))
    + txt(48, 60, '220 V', VM, 14, anc='middle') + txt(48, 80, '1 100 v', VM, 12, anc='middle') + txt(252, 60, '12 V', AZ, 14, anc='middle') + txt(252, 80, 'N = ?', AZ, 12, anc='middle'))),
 'inducao-lei-lenz': ('Exemplo resolvido: Faraday', ex('Ímã entra numa bobina de 200 voltas e o campo vai de 0 a 0,20 T em 0,10 s',
    ''.join(f'<ellipse cx="{170+10*k}" cy="66" rx="6" ry="32" fill="none" stroke="{COBRE}" stroke-width="4"/>' for k in range(8))
    + anim(ima(40, 52, 90, 28, 'SN'), 'an-vaivem', '--dx:16px') + txt(205, 120, '200 voltas · 15 cm²', tam=12, anc='middle')
    + txt(85, 120, '0 → 0,20 T', tam=12, anc='middle') + txt(85, 136, 'em 0,10 s', tam=12, anc='middle'))),
 'lei-coulomb': ('Exemplo resolvido: lei de Coulomb', ex('Duas cargas positivas de 2 e 3 microcoulombs a 30 cm, se repelindo',
    par(90, 210, 66, '+', '+', 30, 14) + txt(90, 40, '2 µC', tam=13, anc='middle') + txt(210, 40, '3 µC', tam=13, anc='middle')
    + '<path d="M90 100H210M90 94v12M210 94v12" stroke="#111" stroke-width="2"/>' + txt(150, 124, '30 cm', tam=13, anc='middle'))),
 'pilhas-baterias-geradores': ('Exemplo resolvido: equação do gerador', ex('Bateria de 12 V com resistência interna 0,5 ohm ligada a um resistor de 5,5 ohms',
    '<path d="M40 30H260V110H40z" fill="none" stroke="#111" stroke-width="3"/>' + '<rect x="20" y="30" width="110" height="80" rx="10" fill="none" stroke="#111" stroke-width="2" stroke-dasharray="5 4"/>'
    + bateria(40, 70, 40) + '<rect x="70" y="20" width="50" height="20" fill="#fffaf0"/>' + resistor_h(70, 30, 50) + txt(95, 56, 'r = 0,5 Ω', tam=11, anc='middle')
    + '<rect x="250" y="45" width="20" height="50" fill="#fffaf0"/>' + f'<g transform="rotate(90 260 70)">{zigue(235, 70, 50)}</g>' + txt(226, 74, '5,5 Ω', tam=12, anc='end')
    + txt(40, 132, 'ε = 12 V', tam=12, anc='middle') + fluxo('M130 30H260V110H130', VM, 1.5))),
 'potencia-energia-eletrica': ('Exemplo resolvido: consumo do chuveiro', ex('Chuveiro de 5 500 W ligado 15 minutos por dia durante 30 dias',
    f'<rect x="40" y="16" width="70" height="26" rx="8" fill="{CZ}" stroke="#111" stroke-width="3"/>' + ''.join(f'<path d="M{50+12*k} 48v40" stroke="{AZ}" stroke-width="3" class="an-flui"/>' for k in range(5))
    + txt(75, 118, '5 500 W', tam=14, anc='middle') + '<circle cx="200" cy="60" r="36" fill="#fff" stroke="#111" stroke-width="3"/><path d="M200 60V30" stroke="#111" stroke-width="3"/>'
    + anim('<path d="M200 60L224 60" stroke="#ff4f3a" stroke-width="3"/>', 'an-gira') + txt(200, 118, '15 min × 30 dias', tam=13, anc='middle'))),
 'potencial-descargas-atmosfericas': ('Exemplo resolvido: ddp', ex('Duas placas a 5,0 cm com campo uniforme de 2 000 V/m',
    f'<rect x="60" y="14" width="12" height="100" fill="{VM}" stroke="#111" stroke-width="2"/><rect x="220" y="14" width="12" height="100" fill="{AZ}" stroke="#111" stroke-width="2"/>'
    + ''.join(fluxo(f'M74 {28+24*k}H218', VM, 2.5) for k in range(4)) + '<path d="M72 124H220M72 118v12M220 118v12" stroke="#111" stroke-width="2"/>'
    + txt(146, 138, '5,0 cm', tam=12, anc='middle') + txt(146, 12, 'E = 2 000 V/m', tam=12, anc='middle'))),
 'processos-eletrizacao': ('Exemplo resolvido: contato', ex('Esferas A com mais 8, B com menos 2 e C neutra; A toca B, depois B toca C',
    ''.join(f'<circle cx="{x}" cy="60" r="28" fill="{CZ}" stroke="#111" stroke-width="3"/>' + txt(x, 66, t, c, 15, anc='middle') + txt(x, 112, n, tam=14, anc='middle')
            for x, t, c, n in ((60, '+8', VM, 'A'), (150, '−2', AZ, 'B'), (240, '0', '#111', 'C')))
    + anim(seta(92, 30, 118, 30, PR, 3), 'an-pisca') + anim(seta(182, 30, 208, 30, PR, 3), 'an-pisca an-d2') + txt(150, 134, 'valores em µC', tam=11, anc='middle'))),
 'resistores-lei-ohm': ('Exemplo resolvido: leis de Ohm', ex('Fio de nicromo de 1,0 m com seção de 0,10 mm² ligado a 12 V',
    f'<rect x="30" y="56" width="240" height="8" rx="4" fill="#9aa3ad" stroke="#111" stroke-width="2"/>' + '<path d="M30 80H270M30 74v12M270 74v12" stroke="#111" stroke-width="2"/>'
    + txt(150, 100, 'L = 1,0 m', tam=13, anc='middle') + txt(150, 40, 'nicromo · A = 0,10 mm²', tam=13, anc='middle') + txt(150, 128, 'U = 12 V', VM, 13, anc='middle'))),
 'matriz-energetica-es-brasil': ('Exemplo resolvido: importação de energia', ex('Consumo do ES em 2025: 61,7% gerado no estado e 38,3% vindo de fora',
    f'<rect x="20" y="40" width="{260*.617:.0f}" height="34" fill="{VD}" stroke="#111" stroke-width="2"/><rect x="{20+260*.617:.0f}" y="40" width="{260*.383:.0f}" height="34" fill="#ffb3a8" stroke="#111" stroke-width="2"/>'
    + txt(100, 63, '61,7%', '#fff', 14, anc='middle') + txt(230, 63, '38,3%', tam=14, anc='middle') + txt(150, 26, '13 380 GWh consumidos', tam=13, anc='middle')
    + seta(230, 110, 230, 80, PR, 3) + txt(230, 128, 'de fora: ?', VM, 13, anc='middle'))),
}
for _slug, (_rot, _svg) in EXEMPLOS_3.items():
    VIS.setdefault(_slug, {})[_rot] = (_svg, 'p')
