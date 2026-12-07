"""
Figuras SVG da 1ª série (estilo pôster: contorno #111, cores da paleta, setas nas cores das grandezas).
Uso numa fonte de aula:  from figuras_1serie import FIG ; SLIDES = figuras(SLIDES, {"rótulo": FIG["chave"]})
Cores: posição/deslocamento #2d5bff · velocidade #ff4f3a · aceleração #11a36a · força #111 · energia #ffd23f.
"""
import math

AZ, VM, VD, PR, AM = '#2d5bff', '#ff4f3a', '#11a36a', '#111', '#ffd23f'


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


def svg(vb, rotulo, corpo):
    return f'<svg class="illus" viewBox="{vb}" role="img" aria-label="{rotulo}">{corpo}</svg>'


def bloco(x, y, w, h, cor=AM, rot=''):
    r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{cor}" stroke="#111" stroke-width="4"/>'
    if rot:
        r += txt(x + w / 2, y + h / 2 + 5, rot, tam=14, anc='middle')
    return r


def carro(x, y, cor=AM, esc=1):
    w, h = 54 * esc, 22 * esc
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{cor}" stroke="#111" stroke-width="3.5"/>'
            f'<circle cx="{x + 12 * esc}" cy="{y + h}" r="{6 * esc}" fill="#111"/><circle cx="{x + w - 12 * esc}" cy="{y + h}" r="{6 * esc}" fill="#111"/>')


FIG = {}

# ---------- Cinemática ----------
FIG['vt_area'] = svg('0 0 260 170', 'Gráfico velocidade por tempo com a área pintada sob a reta',
    '<path d="M40 140 L200 60 L200 140 Z" fill="#2d5bff" opacity=".25"/>'
    '<path d="M30 10V140H240" fill="none" stroke="#111" stroke-width="4"/>'
    '<path d="M40 140 L200 60" stroke="#ff4f3a" stroke-width="6" stroke-linecap="round"/>'
    '<path d="M120 100h50v-25" fill="none" stroke="#11a36a" stroke-width="3" stroke-dasharray="6 5"/>'
    + txt(176, 96, 'a', VD) + txt(118, 128, 'área = Δs', AZ, 14) + txt(10, 22, 'v', tam=16) + txt(236, 162, 't', tam=16))

FIG['soma_vetores'] = svg('0 0 260 170', 'Soma ponta à cauda: vetores de 4 e 3 unidades formam a resultante de 5',
    seta(30, 140, 190, 140, AZ, 6) + seta(190, 140, 190, 30, VM, 6) + seta(30, 140, 190, 30, PR, 7)
    + '<path d="M176 140v-14h14" fill="none" stroke="#111" stroke-width="2.5"/>'
    + txt(100, 162, 'A = 4', AZ, anc='middle') + txt(200, 90, 'B = 3', VM) + txt(84, 76, 'R = 5', PR))

FIG['vm_vetorial'] = svg('0 0 260 170', 'Caminho em arco e o deslocamento em linha reta entre o início e o fim',
    '<path d="M40 140 A100 100 0 0 1 220 140" fill="none" stroke="#999" stroke-width="5" stroke-dasharray="9 7"/>'
    + seta(40, 140, 220, 140, AZ, 6)
    + '<circle cx="40" cy="140" r="7" fill="#111"/><circle cx="220" cy="140" r="7" fill="#111"/>'
    + txt(130, 36, 'caminho (distância)', '#666', 14, anc='middle') + txt(130, 162, 'deslocamento Δr', AZ, 14, anc='middle'))

FIG['independencia'] = svg('0 0 260 180', 'Bola lançada na horizontal com marcas em tempos iguais: espaçamento horizontal constante e vertical crescente',
    '<path d="M20 160H250" stroke="#111" stroke-width="4"/><rect x="10" y="20" width="22" height="140" fill="#c9b79c" stroke="#111" stroke-width="3"/>'
    + ''.join(f'<circle cx="{40 + 40 * i}" cy="{24 + 5 * i * i * 2.6:.0f}" r="8" fill="#ff4f3a" stroke="#111" stroke-width="2.5"/>'
              f'<circle cx="{40 + 40 * i}" cy="170" r="4" fill="#2d5bff"/><circle cx="20" cy="{24 + 5 * i * i * 2.6:.0f}" r="4" fill="#2d5bff"/>' for i in range(5))
    + txt(140, 16, 'x: passos iguais (MU)', AZ, 13) + txt(36, 150, 'y: passos crescentes', AZ, 13))

FIG['gravidade'] = svg('0 0 200 190', 'Bola caindo com marcas a cada intervalo igual: a distância entre marcas cresce',
    ''.join(f'<circle cx="70" cy="{20 + 7 * i * i:.0f}" r="10" fill="#ffd23f" stroke="#111" stroke-width="3" opacity="{.35 + .13 * i:.2f}"/>' for i in range(6))
    + seta(110, 30, 110, 80, VM, 5) + seta(140, 30, 140, 170, VM, 5) + seta(170, 120, 170, 160, VD, 5)
    + txt(98, 24, 'v', VM) + txt(128, 24, 'v', VM) + txt(160, 112, 'g', VD))

# ---------- Dinâmica ----------
FIG['segunda_lei'] = svg('0 0 260 170', 'Mesma força em carrinhos de massa m e 2m: o mais pesado acelera a metade',
    '<path d="M10 70H250M10 150H250" stroke="#555" stroke-width="5"/>'
    + bloco(110, 36, 50, 32, '#9fd4ff', 'm') + bloco(100, 110, 70, 38, '#ffb3a8', '2m')
    + seta(40, 52, 108, 52, PR, 5) + seta(30, 129, 98, 129, PR, 5)
    + seta(168, 22, 248, 22, VD, 5) + seta(178, 98, 218, 98, VD, 5)
    + txt(50, 44, 'F') + txt(42, 121, 'F') + txt(200, 16, 'a', VD) + txt(190, 92, 'a/2', VD))

FIG['terceira_lei'] = svg('0 0 260 150', 'Duas mãos se empurrando: forças iguais e opostas, cada uma num corpo',
    bloco(40, 50, 80, 60, '#9fd4ff', 'A') + bloco(140, 50, 80, 60, '#ffb3a8', 'B')
    + '<path d="M120 50v60M140 50v60" stroke="#111" stroke-width="2"/>'
    + seta(140, 80, 220, 80, PR, 6) + seta(120, 80, 40, 80, PR, 6)
    + txt(180, 40, 'A em B', anc='middle') + txt(80, 40, 'B em A', anc='middle') + txt(130, 140, 'mesmo módulo, corpos diferentes', '#555', 13, 700, 'middle'))

FIG['peso_massa'] = svg('0 0 260 170', 'O mesmo pacote de 1 kg pendurado num dinamômetro na Terra (10 N) e na Lua (1,6 N)',
    '<path d="M50 10v20M190 10v20" stroke="#111" stroke-width="4"/>'
    '<rect x="36" y="30" width="28" height="70" rx="5" fill="#fff" stroke="#111" stroke-width="3.5"/><rect x="176" y="30" width="28" height="70" rx="5" fill="#fff" stroke="#111" stroke-width="3.5"/>'
    '<path d="M40 82h20M180 46h20" stroke="#ff4f3a" stroke-width="4"/>'
    '<path d="M50 100v14M190 100v14" stroke="#111" stroke-width="4"/>'
    + bloco(30, 114, 40, 36, AM, '1 kg') + bloco(170, 114, 40, 36, AM, '1 kg')
    + txt(78, 70, '10 N') + txt(218, 50, '1,6 N') + txt(50, 168, 'Terra', anc='middle') + txt(190, 168, 'Lua', anc='middle'))

FIG['hooke'] = svg('0 0 260 170', 'Mola esticada x e gráfico força por deformação em linha reta',
    '<path d="M20 10H100" stroke="#555" stroke-width="8"/><path d="M60 10 l12 8 -24 10 24 10 -24 10 24 10 -24 10 12 8" fill="none" stroke="#111" stroke-width="3"/>'
    + bloco(42, 86, 36, 30, AM) + seta(92, 66, 92, 86, AZ, 3) + txt(98, 82, 'x', AZ)
    + seta(60, 120, 60, 158, PR, 4) + txt(68, 152, 'P', tam=14)
    + '<path d="M150 20V150H250" fill="none" stroke="#111" stroke-width="3.5"/><path d="M150 150L240 40" stroke="#11a36a" stroke-width="5"/>'
    + txt(156, 30, 'F', tam=14) + txt(238, 166, 'x', tam=14) + txt(206, 110, 'reta', VD, 13))

FIG['atrito_grafico'] = svg('0 0 260 170', 'Gráfico atrito por força aplicada: cresce até o máximo estático e cai para o cinético',
    '<path d="M30 10V150H250" fill="none" stroke="#111" stroke-width="4"/>'
    '<path d="M30 150L130 50L140 80H240" fill="none" stroke="#111" stroke-width="5" stroke-linejoin="round"/>'
    '<path d="M30 50H130M30 80H140" stroke="#999" stroke-width="2" stroke-dasharray="5 5"/>'
    + txt(60, 44, 'μe·N', tam=13) + txt(150, 74, 'μc·N', tam=13) + txt(52, 120, 'parado', '#555', 13) + txt(170, 104, 'deslizando', '#555', 13)
    + txt(10, 22, 'Fat', tam=13) + txt(242, 166, 'F', tam=14))

FIG['atwood'] = svg('0 0 220 180', 'Polia com dois blocos: em cada um, tração para cima e peso para baixo',
    '<path d="M110 0v20" stroke="#555" stroke-width="7"/><circle cx="110" cy="34" r="24" fill="#ccc" stroke="#111" stroke-width="4"/>'
    '<path d="M86 34v66M134 34v40" stroke="#111" stroke-width="3"/>'
    + bloco(66, 100, 40, 36, '#9fd4ff', 'm₁') + bloco(112, 74, 46, 42, '#ffb3a8', 'm₂')
    + seta(52, 118, 52, 78, PR, 4) + seta(52, 118, 52, 156, PR, 4) + seta(172, 96, 172, 56, PR, 4) + seta(172, 96, 172, 166, PR, 4)
    + txt(30, 84, 'T') + txt(30, 160, 'P₁') + txt(180, 62, 'T') + txt(180, 160, 'P₂'))

# ---------- Energia ----------
FIG['trabalho'] = svg('0 0 260 160', 'Caixa puxada por força inclinada de ângulo θ ao longo do deslocamento d',
    '<path d="M10 120H250" stroke="#111" stroke-width="4"/>' + bloco(60, 80, 54, 40, AM)
    + seta(114, 100, 200, 40, PR, 5) + seta(114, 100, 186, 100, VD, 4, True)
    + '<path d="M140 100 a26 26 0 0 0 -4 -16" fill="none" stroke="#111" stroke-width="2.5"/>'
    + seta(60, 140, 220, 140, AZ, 4) + txt(204, 40, 'F') + txt(146, 92, 'θ', tam=14) + txt(140, 118, 'F·cos θ', VD, 13) + txt(140, 158, 'd', AZ, anc='middle'))

FIG['ec_v2'] = svg('0 0 260 160', 'Carros a 40 e 80 km/h com barras de energia cinética: a segunda é quatro vezes maior',
    carro(14, 40) + carro(14, 116) + seta(74, 50, 104, 50, VM, 4) + seta(74, 126, 134, 126, VM, 4)
    + '<rect x="170" y="44" width="16" height="16" fill="#ffd23f" stroke="#111" stroke-width="2.5"/>'
    + ''.join(f'<rect x="{170 + 18 * i}" y="120" width="16" height="16" fill="#ffd23f" stroke="#111" stroke-width="2.5"/>' for i in range(4))
    + txt(110, 40, 'v') + txt(140, 116, '2v') + txt(170, 36, 'Ec', tam=13) + txt(170, 112, '4 Ec', tam=13))

FIG['tec'] = svg('0 0 260 150', 'Trabalho total entrando como energia cinética: barra antes, trabalho e barra depois',
    '<rect x="30" y="80" width="40" height="50" fill="#ffd23f" stroke="#111" stroke-width="3"/>'
    '<rect x="190" y="30" width="40" height="100" fill="#ffd23f" stroke="#111" stroke-width="3"/>'
    '<path d="M190 80h40" stroke="#111" stroke-width="2" stroke-dasharray="4 4"/>'
    + seta(84, 90, 176, 60, PR, 5) + txt(130, 60, 'W', anc='middle') + txt(50, 148, 'antes', tam=13, anc='middle') + txt(210, 148, 'depois', tam=13, anc='middle') + txt(238, 58, 'ΔEc', tam=13))

FIG['epg'] = svg('0 0 220 170', 'Livro numa prateleira a altura h acima do nível de referência no chão',
    '<path d="M10 150H210" stroke="#111" stroke-width="4"/><path d="M10 150H210" stroke="#2d5bff" stroke-width="2" stroke-dasharray="6 5" transform="translate(0,6)"/>'
    '<rect x="90" y="56" width="110" height="10" fill="#c9b79c" stroke="#111" stroke-width="3"/>'
    + bloco(120, 32, 50, 24, '#ff4f3a') + seta(70, 150, 70, 60, AZ, 4) + seta(70, 60, 70, 150, AZ, 4)
    + txt(46, 110, 'h', AZ, 18) + txt(20, 168, 'nível de referência (h = 0)', AZ, 12, 700))

FIG['epel'] = svg('0 0 240 160', 'Gráfico força por deformação de uma mola: a área do triângulo é a energia potencial elástica',
    '<path d="M40 130L200 30L200 130Z" fill="#11a36a" opacity=".3"/>'
    '<path d="M30 10V130H230" fill="none" stroke="#111" stroke-width="4"/><path d="M40 130L200 30" stroke="#111" stroke-width="5"/>'
    + txt(140, 112, 'área = kx²/2', VD, 14, anc='middle') + txt(200, 150, 'x', tam=14, anc='middle') + txt(206, 34, 'kx', tam=14) + txt(8, 22, 'F', tam=14))

FIG['emec'] = svg('0 0 260 170', 'Pista em U com barras de energia em três pontos: em cima potencial, embaixo cinética, total igual',
    '<path d="M20 30 Q130 230 240 30" fill="none" stroke="#111" stroke-width="5"/>'
    '<circle cx="30" cy="40" r="9" fill="#9fd4ff" stroke="#111" stroke-width="3"/><circle cx="130" cy="128" r="9" fill="#9fd4ff" stroke="#111" stroke-width="3"/>'
    + ''.join(f'<rect x="{x}" y="{150 - a}" width="12" height="{a}" fill="#ffd23f" stroke="#111" stroke-width="2"/><rect x="{x + 13}" y="{150 - b}" width="12" height="{b}" fill="#ff4f3a" stroke="#111" stroke-width="2"/>'
              for x, a, b in [(54, 40, 1), (118, 1, 40), (182, 40, 1)])
    + txt(20, 168, 'amarelo: potencial · vermelho: cinética', '#333', 12, 700))

FIG['qm'] = svg('0 0 260 150', 'Caminhão devagar e carro rápido com a mesma quantidade de movimento',
    bloco(14, 30, 90, 40, '#9fd4ff', '10 000 kg') + seta(110, 50, 140, 50, VM, 4) + txt(146, 56, '2 m/s', VM, 13)
    + carro(14, 108, AM) + seta(74, 118, 194, 118, VM, 4) + txt(118, 108, '20 m/s', VM, 13) + txt(18, 100, '1 000 kg', tam=12)
    + txt(250, 90, 'Q = 20 000', anc='end', tam=13) + txt(250, 106, 'kg·m/s', anc='end', tam=13))

FIG['impulso'] = svg('0 0 260 160', 'Gráfico força por tempo: pulso alto e curto e pulso baixo e longo com a mesma área',
    '<path d="M30 10V140H250" fill="none" stroke="#111" stroke-width="4"/>'
    '<path d="M34 140 Q50 -10 66 140Z" fill="#111" opacity=".25" stroke="#111" stroke-width="3"/>'
    '<path d="M80 140 Q150 70 230 140Z" fill="#ff4f3a" opacity=".35" stroke="#ff4f3a" stroke-width="3"/>'
    + txt(70, 40, 'rígido', tam=13) + txt(150, 96, 'macio', VM, 13, anc='middle') + txt(10, 22, 'F', tam=14) + txt(244, 156, 't', tam=14))

FIG['conservacao_q'] = svg('0 0 260 160', 'Dois patinadores parados se empurram e saem em sentidos opostos',
    txt(130, 20, 'antes: Q = 0', tam=13, anc='middle')
    + '<circle cx="110" cy="44" r="10" fill="#9fd4ff" stroke="#111" stroke-width="3"/><circle cx="150" cy="44" r="10" fill="#ffb3a8" stroke="#111" stroke-width="3"/>'
    '<path d="M110 54v20M150 54v20M118 62l14 0" stroke="#111" stroke-width="4"/>'
    + txt(130, 100, 'depois: Q = 0', tam=13, anc='middle')
    + '<circle cx="60" cy="122" r="10" fill="#9fd4ff" stroke="#111" stroke-width="3"/><circle cx="200" cy="122" r="12" fill="#ffb3a8" stroke="#111" stroke-width="3"/>'
    '<path d="M60 132v20M200 134v20" stroke="#111" stroke-width="4"/>'
    + seta(46, 142, 6, 142, VM, 4) + seta(214, 142, 244, 142, VM, 4))

FIG['potencia'] = svg('0 0 260 150', 'Mesma escada subida em 30 s e em 10 s: mesmo trabalho, potência três vezes maior',
    '<path d="M10 140h30v-20h30v-20h30v-20h30v-20h30" fill="none" stroke="#111" stroke-width="4"/>'
    + txt(190, 50, '30 s → 240 W', tam=13) + txt(190, 74, '10 s → 720 W', VM, 13)
    + txt(150, 120, 'mesmo trabalho', '#555', 13) + txt(150, 136, 'm·g·h = 7 200 J', AM.replace('#ffd23f', '#b38f00'), 13))

FIG['rendimento'] = svg('0 0 260 150', 'Fluxo de energia: total entra, parte útil segue e parte dissipada sai como calor',
    '<rect x="10" y="40" width="90" height="60" fill="#111"/>'
    '<path d="M100 40H230V76H100Z" fill="#11a36a"/><path d="M230 34l22 24-22 24z" fill="#11a36a"/>'
    '<path d="M100 76 Q150 76 150 140 L120 140 Q120 100 100 100Z" fill="#bbb"/>'
    + bloco(92, 32, 20, 76, AM) + txt(14, 32, 'total', tam=13) + txt(150, 32, 'útil', VD, 13) + txt(160, 130, 'dissipada', '#555', 13))

FIG['renovaveis'] = svg('0 0 260 160', 'O Sol alimenta chuva, vento e plantas; petróleo e carvão são estoques antigos',
    '<circle cx="40" cy="40" r="22" fill="#ffd23f" stroke="#111" stroke-width="4"/>'
    + seta(70, 40, 110, 26, AM.replace('#ffd23f', '#c9a400'), 3) + seta(70, 46, 110, 56, '#c9a400', 3) + seta(66, 58, 104, 86, '#c9a400', 3)
    + '<path d="M120 20q10-10 22 0q10-8 18 4q-4 10-18 6q-12 6-22-10z" fill="#bfe3ff" stroke="#111" stroke-width="3"/><path d="M128 32l-4 8M140 32l-4 8" stroke="#2d5bff" stroke-width="3"/>'
    '<path d="M118 56h40M126 64h30" stroke="#111" stroke-width="3"/>'
    '<path d="M118 100v-16q8-10 12 0v16" fill="#7ccf6a" stroke="#111" stroke-width="3"/>'
    + txt(170, 34, 'chuva', tam=12) + txt(170, 62, 'vento', tam=12) + txt(170, 96, 'plantas', tam=12)
    + '<rect x="20" y="118" width="24" height="32" rx="4" fill="#555" stroke="#111" stroke-width="3"/><path d="M60 150l10-20 14 6 10-10 8 24z" fill="#333" stroke="#111" stroke-width="3"/>'
    + txt(116, 142, 'estoques: não renováveis', VM, 12))

FIG['matrizes'] = svg('0 0 260 160', 'Matriz energética inclui combustível de veículos, gás e eletricidade; a matriz elétrica só a eletricidade',
    '<rect x="6" y="10" width="248" height="140" rx="12" fill="#fff8e6" stroke="#111" stroke-width="3"/>'
    + txt(16, 30, 'matriz energética', tam=13)
    + carro(20, 50, '#ff4f3a') + '<rect x="90" y="46" width="22" height="30" rx="3" fill="#9fd4ff" stroke="#111" stroke-width="3"/><path d="M96 46v-6h10v6" stroke="#111" stroke-width="3"/>'
    + txt(18, 100, 'transporte, gás, lenha…', '#555', 12, 700)
    + '<rect x="140" y="40" width="104" height="96" rx="10" fill="#dff5d8" stroke="#111" stroke-width="3"/>' + txt(148, 58, 'matriz elétrica', tam=12)
    + '<rect x="176" y="72" width="34" height="44" rx="6" fill="#fff" stroke="#111" stroke-width="3"/><circle cx="187" cy="90" r="4" fill="#111"/><circle cx="199" cy="90" r="4" fill="#111"/>')

FIG['custos'] = svg('0 0 260 150', 'Três critérios para escolher uma usina: ambiente, pessoas e custo',
    '<circle cx="50" cy="60" r="34" fill="#dff5d8" stroke="#111" stroke-width="4"/><path d="M50 84V58M50 66l-12-12M50 62l12-10" stroke="#11a36a" stroke-width="5" stroke-linecap="round"/>'
    '<circle cx="130" cy="60" r="34" fill="#ffe1dc" stroke="#111" stroke-width="4"/><circle cx="120" cy="52" r="7" fill="#111"/><circle cx="142" cy="52" r="7" fill="#111"/><path d="M110 78q10-14 20 0M132 78q10-14 20 0" stroke="#111" stroke-width="4" fill="none"/>'
    '<circle cx="210" cy="60" r="34" fill="#fff2b8" stroke="#111" stroke-width="4"/>'
    + txt(210, 70, 'R$', tam=26, anc='middle') + txt(50, 120, 'ambiente', tam=13, anc='middle') + txt(130, 120, 'pessoas', tam=13, anc='middle') + txt(210, 120, 'custo', tam=13, anc='middle'))
