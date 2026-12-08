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
