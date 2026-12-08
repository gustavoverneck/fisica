"""
figuras.py — peças para desenhar figuras SVG no estilo do site.

Dois tipos de figura (veja docs/ia/02-identidade-visual.md, "Ilustrações"):
- Diagramas de Física: formas simples, contorno #111, setas nas cores das grandezas.
- Cenas com pessoas: estilo "Corporate Memphis" adaptado ao pôster: cabeça pequena,
  tronco grande, braços e pernas longos e grossos com contorno preto, cores chapadas
  da paleta, rosto mínimo e formas decorativas (folhas, bolinhas, blobs).
  Nunca retratos de pessoas reais; tons de pele variados.

Uso numa fonte de aula (aulas/fontes/*.py, que já importa montar_aula):
    from figuras import *
    svg('0 0 260 170', 'descrição', pessoa(80, 150, pele=PELES[2]) + seta(...))
"""
import math

K = '#111'
AZ, VM, VD, PR, AM = '#2d5bff', '#ff4f3a', '#11a36a', '#111', '#ffd23f'   # posição, velocidade, aceleração, força, energia
PALETA = ['#ffd23f', '#ff4f3a', '#2d5bff', '#11a36a', '#9fd4ff', '#ffb3a8', '#7ccf6a', '#c9b79c']
PELES = ['#f1c27d', '#e0ac69', '#c68642', '#8d5524', '#5a3825']


def svg(vb, rotulo, corpo, classe='illus'):
    return f'<svg class="{classe}" viewBox="{vb}" role="img" aria-label="{rotulo}">{corpo}</svg>'


def seta(x1, y1, x2, y2, cor=PR, lw=5, trac=False):
    a = math.atan2(y2 - y1, x2 - x1)
    h = lw * 2.8
    bx, by = x2 - math.cos(a) * h, y2 - math.sin(a) * h
    p1 = (bx + math.sin(a) * h * .55, by - math.cos(a) * h * .55)
    p2 = (bx - math.sin(a) * h * .55, by + math.cos(a) * h * .55)
    d = ' stroke-dasharray="8 6"' if trac else ''
    return (f'<path d="M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}" stroke="{cor}" stroke-width="{lw}"{d} fill="none"/>'
            f'<path d="M{x2:.1f} {y2:.1f}L{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}z" fill="{cor}"/>')


def txt(x, y, t, cor=PR, tam=15, peso=800, anc='start'):
    return f'<text x="{x}" y="{y}" font-size="{tam}" font-weight="{peso}" fill="{cor}" text-anchor="{anc}">{t}</text>'


def bloco(x, y, w, h, cor=AM, rot=''):
    r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{cor}" stroke="#111" stroke-width="4"/>'
    if rot:
        r += txt(x + w / 2, y + h / 2 + 5, rot, tam=14, anc='middle')
    return r


def carro(x, y, cor=AM, esc=1):
    w, h = 54 * esc, 22 * esc
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{cor}" stroke="#111" stroke-width="3.5"/>'
            f'<circle cx="{x + 12 * esc}" cy="{y + h}" r="{6 * esc}" fill="#111"/><circle cx="{x + w - 12 * esc}" cy="{y + h}" r="{6 * esc}" fill="#111"/>')


# ---------- Peças do estilo Memphis ----------
def membro(d, cor, lg=13):
    """Braço ou perna: traço grosso colorido com contorno preto."""
    return (f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{lg + 7}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{lg}" stroke-linecap="round" stroke-linejoin="round"/>')


def forma(d, cor):
    return f'<path d="{d}" fill="{cor}" stroke="{K}" stroke-width="3.5" stroke-linejoin="round"/>'


def cab(x, y, r, pele):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{pele}" stroke="{K}" stroke-width="3.5"/>'


def folha(x, y, rot=0, cor='#7ccf6a', esc=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({esc})"><path d="M0 0 C14 -30 40 -30 46 -46 C40 -10 26 4 0 0z" fill="{cor}" stroke="{K}" stroke-width="3"/>'
            f'<path d="M0 0 L34 -32" stroke="{K}" stroke-width="2.5"/></g>')


def bolinhas(pts, cor='#111'):
    return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{cor}"/>' for x, y, r in pts)


CABELOS = {
    'curto': lambda x, y, r: forma(f'M{x - r} {y - 1} q0 {-r * 1.3} {r} {-r * 1.3} q{r} 0 {r} {r * 1.3} q{-r * .4} {-r * .6} {-r} {-r * .6} q{-r * .6} 0 {-r} {r * .6}z', K),
    'crespo': lambda x, y, r: ''.join(f'<circle cx="{x + dx * r}" cy="{y + dy * r}" r="{r * .72:.1f}" fill="{K}"/>' for dx, dy in [(-.8, -.7), (0, -1.1), (.8, -.7)]),
    'longo': lambda x, y, r: forma(f'M{x - r} {y - 1} q0 {-r * 1.3} {r} {-r * 1.3} q{r} 0 {r} {r * 1.3} q{-r * .4} {-r * .6} {-r} {-r * .6} q{-r * .6} 0 {-r} {r * .6}z', '#8a5a2b'),
    'coque': lambda x, y, r: f'<circle cx="{x}" cy="{y - r * 1.25}" r="{r * .55:.1f}" fill="{K}"/>' + CABELOS['curto'](x, y, r),
    'bone': lambda x, y, r: forma(f'M{x - r} {y - 2} q2 {-r * 1.2} {r} {-r * 1.2} q{r} 0 {r} {r * 1.1}z', '#fff') + f'<path d="M{x + r * .6} {y - r * .45}h{r * 1.2}" stroke="#111" stroke-width="5" stroke-linecap="round"/>',
    '': lambda x, y, r: '',
}


def pessoa(x, chao, pele=PELES[0], roupa=AZ, calca='#555', cabelo='curto', esc=1.0,
           braco_e=(-26, 30), braco_d=(26, 30), passo=12):
    """Pessoa em pé no estilo Memphis. (x, chao) = ponto entre os pés.
    braco_e / braco_d = (dx, dy) da mão em relação ao ombro (dy positivo = para baixo).
    passo = abertura das pernas. Devolve o SVG; a altura total é cerca de 130 × esc."""
    s = esc
    quadril = chao - 46 * s
    ombro = chao - 96 * s
    pe = (f'M{x - 6 * s} {quadril} L{x - passo * s} {chao - 4 * s} l{-8 * s} 0',
          f'M{x + 6 * s} {quadril} L{x + passo * s} {chao - 4 * s} l{8 * s} 0')
    out = membro(pe[0], calca, 13 * s) + membro(pe[1], calca, 13 * s)
    tronco = f'M{x - 22 * s} {quadril + 4 * s} C{x - 26 * s} {ombro + 18 * s} {x - 14 * s} {ombro} {x} {ombro} C{x + 16 * s} {ombro} {x + 26 * s} {ombro + 18 * s} {x + 22 * s} {quadril + 4 * s}Z'
    out += forma(tronco, roupa)
    for lado, (dx, dy) in ((-1, braco_e), (1, braco_d)):
        ox, oy = x + lado * 16 * s, ombro + 10 * s
        out += membro(f'M{ox} {oy} Q{ox + dx * .5 * s + lado * 6 * s} {oy + dy * .6 * s} {ox + dx * s} {oy + dy * s}', pele, 10 * s)
    r = 12 * s
    cy = ombro - 14 * s
    if cabelo == 'longo':   # cabelo comprido fica atrás da cabeça
        out += f'<rect x="{x - r * 1.2}" y="{cy - r * 1.1}" width="{r * 2.4}" height="{r * 2.9}" rx="{r * 1.1}" fill="#8a5a2b" stroke="#111" stroke-width="3.5"/>'
    out += cab(x, cy, r, pele) + CABELOS.get(cabelo, CABELOS[''])(x, cy, r)
    return out


# ---------- Animações leves (classes em assets/css/aula.css; desligam com "reduzir movimento") ----------
def anim(corpo, classe, extra=''):
    """Envolve peças num grupo animado: an-gira, an-gira-r, an-pulsa, an-pisca, an-vaivem (--dx), an-sobe (--dy), an-balanca."""
    return f'<g class="{classe}" style="{extra}">{corpo}</g>'


def fluxo(d, cor=AZ, lw=4, rev=False):
    """Traço tracejado que "anda" ao longo do caminho: corrente, raio de luz, calor, linhas de campo."""
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{lw}" stroke-linecap="round" class="{"an-flui-r" if rev else "an-flui"}"/>'


def no_caminho(d, peca, dur=4, atraso=0, gira=False):
    """Peça que percorre o caminho d em loop (SMIL animateMotion). A peça deve estar centrada em (0, 0).
    gira=True: a peça vira junto com o caminho (eixo x local = sentido do movimento)."""
    r = ' rotate="auto"' if gira else ''
    return f'<g>{peca}<animateMotion dur="{dur}s" begin="{-atraso}s" repeatCount="indefinite" path="{d}"{r}/></g>'


def eletron(r=6):
    return f'<circle r="{r}" fill="{AZ}" stroke="#111" stroke-width="1.5"/><path d="M{-r*.5} 0h{r}" stroke="#fff" stroke-width="1.6"/>'
