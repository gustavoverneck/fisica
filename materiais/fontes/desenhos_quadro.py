"""
Desenhos de traço simples para o conteúdo de quadro do guia do professor.
Pensados para o aluno copiar no caderno: só preto, poucas linhas, rótulos curtos.
Uso: from desenhos_quadro import *  ;  QUADROS = [(titulo, texto com DES['nome'] colado)]
"""
import math


def d(vb, corpo, w=320):
    """Envolve o desenho num SVG centralizado (largura w px no PDF)."""
    return ('\n\n<svg viewBox="' + vb + '" width="' + str(w) + '" style="display:block;margin:4px auto" '
            'xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12">' + corpo + '</svg>\n\n')


def t(x, y, s, anc='middle', tam=12, peso='normal'):
    return f'<text x="{x}" y="{y}" text-anchor="{anc}" font-size="{tam}" font-weight="{peso}">{s}</text>'


def l(x1, y1, x2, y2, lw=2, tr=''):
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#111" stroke-width="{lw}"' + (f' stroke-dasharray="{tr}"' if tr else '') + '/>'


def p(dd, lw=2, fill='none', tr=''):
    return f'<path d="{dd}" stroke="#111" stroke-width="{lw}" fill="{fill}"' + (f' stroke-dasharray="{tr}"' if tr else '') + '/>'


def s(x1, y1, x2, y2, lw=2):
    """Seta."""
    a = math.atan2(y2 - y1, x2 - x1); h = 7
    return (l(x1, y1, x2, y2, lw) + f'<path d="M{x2} {y2}L{x2-h*math.cos(a-.4):.1f} {y2-h*math.sin(a-.4):.1f}L{x2-h*math.cos(a+.4):.1f} {y2-h*math.sin(a+.4):.1f}z" fill="#111"/>')


def c(x, y, r=10, sinal='', fill='none'):
    """Círculo com sinal + ou − dentro."""
    out = f'<circle cx="{x}" cy="{y}" r="{r}" stroke="#111" stroke-width="2" fill="{fill}"/>'
    if sinal:
        out += t(x, y + 4.5, sinal, tam=14, peso='bold')
    return out


def zz(x, y, w=50, n=5, h=8):
    """Resistor em zigue-zague horizontal."""
    dd = f'M{x} {y}' + ''.join(f'l{w/n/2:.1f} {(-h if k % 2 == 0 else h)}' for k in range(n * 2 - 1)) + f'l{w/n/2:.1f} 0'
    return p(dd)


def pilha(x, y):
    """Símbolo de gerador (traço longo +, curto −) vertical, centrado em (x, y)."""
    return l(x - 12, y - 4, x + 12, y - 4, 2.5) + l(x - 6, y + 4, x + 6, y + 4, 4) + t(x + 18, y - 2, '+', 'start') + t(x + 18, y + 10, '−', 'start')


def lampada(x, y, r=9):
    return c(x, y, r) + l(x - 6, y - 6, x + 6, y + 6) + l(x + 6, y - 6, x - 6, y + 6)


def ima(x, y, w=60, h=20, ns='SN'):
    return p(f'M{x} {y}h{w}v{h}h{-w}z') + l(x + w / 2, y, x + w / 2, y + h) + t(x + w / 4, y + h - 5, ns[0]) + t(x + 3 * w / 4, y + h - 5, ns[1])


def bussola(x, y, ang=-90, r=10):
    a = math.radians(ang)
    return (c(x, y, r) + f'<path d="M{x+r*.8*math.cos(a):.1f} {y+r*.8*math.sin(a):.1f}L{x-r*.25*math.sin(a):.1f} {y+r*.25*math.cos(a):.1f}L{x+r*.25*math.sin(a):.1f} {y-r*.25*math.cos(a):.1f}z" fill="#111"/>')


def onda(x0, y0, w, amp, lam, lw=2):
    pts = []
    n = int(w / 3)
    for k in range(n + 1):
        x = x0 + w * k / n
        pts.append(f'{x:.1f} {y0 - amp * math.sin(2 * math.pi * (x - x0) / lam):.1f}')
    return p('M' + ' L'.join(pts), lw)


def eixos(x, y, w, h, xl='', yl=''):
    """Eixos de gráfico com origem em (x, y+h)."""
    return s(x, y + h, x + w, y + h) + s(x, y + h, x, y) + t(x + w, y + h + 14, xl, 'end') + t(x - 4, y + 8, yl, 'end')
