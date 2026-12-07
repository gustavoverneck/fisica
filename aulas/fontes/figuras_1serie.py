"""
Figuras SVG da 1ª série (estilo pôster: contorno #111, cores da paleta, setas nas cores das grandezas).
Uso numa fonte de aula:  from figuras_1serie import FIG ; SLIDES = figuras(SLIDES, {"rótulo": FIG["chave"]})
Peças em ferramentas/figuras.py; pessoas no estilo Memphis adaptado (pessoa()).
Cores: posição/deslocamento #2d5bff · velocidade #ff4f3a · aceleração #11a36a · força #111 · energia #ffd23f.
"""
from figuras import *
import math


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

FIG['independencia'] = svg('0 -6 260 186', 'Bola lançada na horizontal com marcas em tempos iguais: espaçamento horizontal constante e vertical crescente',
    '<path d="M20 160H250" stroke="#111" stroke-width="4"/><rect x="10" y="20" width="22" height="140" fill="#c9b79c" stroke="#111" stroke-width="3"/>'
    + ''.join(f'<circle cx="{40 + 40 * i}" cy="{24 + 8 * i * i:.0f}" r="8" fill="#ff4f3a" stroke="#111" stroke-width="2.5"/>'
              f'<circle cx="{40 + 40 * i}" cy="170" r="4" fill="#2d5bff"/><circle cx="20" cy="{24 + 8 * i * i:.0f}" r="4" fill="#2d5bff"/>' for i in range(5))
    + txt(250, 140, 'x: passos iguais', AZ, 12, anc='end') + txt(36, 12, 'y: passos crescentes', AZ, 12))

FIG['gravidade'] = svg('0 0 200 190', 'Bola caindo com marcas a cada intervalo igual: a distância entre marcas cresce',
    ''.join(f'<circle cx="70" cy="{20 + 5.6 * i * i:.0f}" r="10" fill="#ffd23f" stroke="#111" stroke-width="3" opacity="{.35 + .13 * i:.2f}"/>' for i in range(6))
    + seta(110, 30, 110, 80, VM, 5) + seta(140, 30, 140, 170, VM, 5) + seta(170, 120, 170, 160, VD, 5)
    + txt(98, 24, 'v', VM) + txt(128, 24, 'v', VM) + txt(160, 112, 'g', VD))

# ---------- Dinâmica ----------
FIG['segunda_lei'] = svg('0 0 260 170', 'Mesma força em carrinhos de massa m e 2m: o mais pesado acelera a metade',
    '<path d="M10 70H250M10 150H250" stroke="#555" stroke-width="5"/>'
    + bloco(110, 36, 50, 32, '#9fd4ff', 'm') + bloco(100, 110, 70, 38, '#ffb3a8', '2m')
    + seta(40, 52, 108, 52, PR, 5) + seta(30, 129, 98, 129, PR, 5)
    + seta(168, 22, 248, 22, VD, 5) + seta(178, 98, 218, 98, VD, 5)
    + txt(50, 44, 'F') + txt(42, 121, 'F') + txt(200, 16, 'a', VD) + txt(190, 92, 'a/2', VD))

FIG['terceira_lei'] = svg('0 -6 260 176', 'Duas pessoas se empurrando pelas mãos: forças iguais e opostas, cada uma num corpo',
    folha(14, 166, -30, esc=.7) + folha(236, 166, -70, '#11a36a', .7)
    + pessoa(78, 164, PELES[3], AZ, '#555', 'crespo', braco_d=(30, -4), passo=16)
    + pessoa(182, 164, PELES[0], VM, AZ, 'longo', braco_e=(-30, -4), passo=16)
    + seta(134, 22, 214, 22, PR, 5) + seta(126, 22, 46, 22, PR, 5)
    + txt(176, 14, 'A em B', anc='middle', tam=12) + txt(86, 14, 'B em A', anc='middle', tam=12))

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

FIG['emec'] = svg('0 0 260 210', 'Pista em U com barras de energia em três pontos: em cima potencial, embaixo cinética, total igual',
    '<path d="M20 30 Q130 230 240 30" fill="none" stroke="#111" stroke-width="5"/>'
    '<circle cx="30" cy="40" r="9" fill="#9fd4ff" stroke="#111" stroke-width="3"/><circle cx="130" cy="128" r="9" fill="#9fd4ff" stroke="#111" stroke-width="3"/>'
    + ''.join(f'<rect x="{x}" y="{188 - a}" width="12" height="{a}" fill="#ffd23f" stroke="#111" stroke-width="2"/><rect x="{x + 13}" y="{188 - b}" width="12" height="{b}" fill="#ff4f3a" stroke="#111" stroke-width="2"/>'
              for x, a, b in [(54, 40, 1), (118, 1, 40), (182, 40, 1)])
    + txt(20, 206, 'amarelo: potencial · vermelho: cinética', '#333', 12, 700))

FIG['qm'] = svg('0 0 260 150', 'Caminhão devagar e carro rápido com a mesma quantidade de movimento',
    bloco(14, 30, 90, 40, '#9fd4ff', '10 000 kg') + seta(110, 50, 140, 50, VM, 4) + txt(146, 56, '2 m/s', VM, 13)
    + carro(14, 108, AM) + seta(74, 118, 194, 118, VM, 4) + txt(118, 108, '20 m/s', VM, 13) + txt(18, 100, '1 000 kg', tam=12)
    + txt(250, 90, 'Q = 20 000', anc='end', tam=13) + txt(250, 106, 'kg·m/s', anc='end', tam=13))

FIG['impulso'] = svg('0 0 260 160', 'Gráfico força por tempo: pulso alto e curto e pulso baixo e longo com a mesma área',
    '<path d="M30 10V140H250" fill="none" stroke="#111" stroke-width="4"/>'
    '<path d="M34 140 Q50 -10 66 140Z" fill="#111" opacity=".25" stroke="#111" stroke-width="3"/>'
    '<path d="M80 140 Q150 70 230 140Z" fill="#ff4f3a" opacity=".35" stroke="#ff4f3a" stroke-width="3"/>'
    + txt(70, 40, 'rígido', tam=13) + txt(150, 96, 'macio', VM, 13, anc='middle') + txt(10, 22, 'F', tam=14) + txt(244, 156, 't', tam=14))

FIG['conservacao_q'] = svg('0 -10 260 180', 'Dois patinadores parados se empurram e saem em sentidos opostos',
    '<path d="M4 160H256" stroke="#9fd4ff" stroke-width="10"/>'
    + pessoa(70, 156, PELES[2], AM, AZ, 'coque', braco_d=(10, -34), passo=20, esc=.85)
    + pessoa(190, 156, PELES[4], '#ffb3a8', '#555', 'curto', braco_e=(-10, -34), passo=20, esc=.92)
    + seta(40, 24, 6, 24, VM, 4) + seta(220, 24, 254, 24, VM, 4)
    + txt(130, 4, 'antes e depois: Q total = 0', tam=12, anc='middle'))

FIG['potencia'] = svg('0 0 260 150', 'Mesma escada subida em 30 s e em 10 s: mesmo trabalho, potência três vezes maior',
    '<path d="M10 140h30v-20h30v-20h30v-20h30v-20h30" fill="none" stroke="#111" stroke-width="4"/>'
    + txt(150, 30, '30 s → 240 W', tam=13) + txt(150, 52, '10 s → 720 W', VM, 13)
    + txt(150, 120, 'mesmo trabalho', '#555', 13) + txt(150, 136, 'm·g·h = 7 200 J', AM.replace('#ffd23f', '#b38f00'), 13))

FIG['rendimento'] = svg('0 0 260 150', 'Fluxo de energia: total entra, parte útil segue e parte dissipada sai como calor',
    '<rect x="10" y="40" width="90" height="60" fill="#111"/>'
    '<path d="M100 40H230V76H100Z" fill="#11a36a"/><path d="M230 34l22 24-22 24z" fill="#11a36a"/>'
    '<path d="M100 76 Q150 76 150 140 L120 140 Q120 100 100 100Z" fill="#bbb"/>'
    + bloco(92, 32, 20, 76, AM) + txt(14, 32, 'total', tam=13) + txt(150, 32, 'útil', VD, 13) + txt(160, 130, 'dissipada', '#555', 13))

FIG['renovaveis'] = svg('0 0 300 200', 'O Sol move a chuva, o vento e as plantas (renováveis); petróleo e carvão são estoques que se esgotam',
    '<rect x="2" y="2" width="296" height="196" rx="18" fill="#dfefff" stroke="#111" stroke-width="4"/>'
    '<path d="M2 150H298" stroke="#111" stroke-width="4"/><path d="M2 150H298V182a16 16 0 0 1-16 16H18a16 16 0 0 1-16-16z" fill="#c9b79c"/>'
    + '<circle cx="46" cy="44" r="22" fill="#ffd23f" stroke="#111" stroke-width="4"/>'
    + ''.join(f'<path d="M{46 + 30 * math.cos(a):.0f} {44 + 30 * math.sin(a):.0f}L{46 + 38 * math.cos(a):.0f} {44 + 38 * math.sin(a):.0f}" stroke="#111" stroke-width="4" stroke-linecap="round"/>' for a in [i * math.pi / 4 for i in range(8)])
    + forma('M110 50q4-18 22-14q8-14 26-4q18-2 18 16q-2 12-16 12h-44q-10-2-6-10z', '#fff') + '<path d="M124 76l-6 12M140 76l-6 12M156 76l-6 12" stroke="#2d5bff" stroke-width="4" stroke-linecap="round"/>'
    + '<path d="M218 150V84" stroke="#111" stroke-width="5"/>' + forma('M218 84l-5-32 10 0z', '#fff') + forma('M218 84l28 16-5 8z', '#fff') + forma('M218 84l-28 16 5 8z', '#fff')
    + folha(150, 150, -20, '#7ccf6a', 1.1) + folha(160, 150, -70, '#11a36a', .9)
    + forma('M40 168h28v26h-28z', '#555') + '<path d="M40 176h28M40 186h28" stroke="#111" stroke-width="2.5"/>'
    + forma('M84 194l10-18 12 6 10-12 12 24z', '#333')
    + txt(140, 186, 'estoques: não renováveis', VM, 12, anc='start'))

FIG['matrizes'] = svg('0 0 300 200', 'A matriz energética reúne combustíveis do transporte, gás e eletricidade; a matriz elétrica é só a parte da eletricidade',
    '<rect x="2" y="2" width="296" height="196" rx="18" fill="#fff8e6" stroke="#111" stroke-width="4"/>'
    + txt(16, 26, 'matriz energética: tudo', tam=13, anc='start')
    + carro(18, 62, VM, 1.2) + forma('M100 40h24v44h-24z', '#9fd4ff') + '<path d="M124 50h10v26" fill="none" stroke="#111" stroke-width="4"/>'
    + forma('M30 120h20v34h-20z', '#ffb3a8') + '<path d="M36 120v-6h8v6" stroke="#111" stroke-width="4"/>'
    + forma('M62 156h30l-4-10h-22z', '#8a5a2b') + forma('M77 146c-12-8-6-22 0-28 2 8 12 10 10 20-2 6-6 8-10 8z', '#ff4f3a') + forma('M77 146c-5-4-3-10 0-13 2 5 6 6 4 10z', '#ffd23f')
    + txt(64, 182, 'transporte, gás, lenha', '#555', 11, anc='middle')
    + '<rect x="152" y="40" width="134" height="146" rx="14" fill="#dff5d8" stroke="#111" stroke-width="4"/>' + txt(219, 62, 'matriz elétrica', tam=13, anc='middle')
    + forma('M200 90a20 20 0 1 1 38 0c0 12-8 16-8 26h-22c0-10-8-14-8-26z', '#ffd23f') + forma('M208 116h22v12h-22z', '#999')
    + '<path d="M219 136v20h-24v14" fill="none" stroke="#111" stroke-width="4"/>' + forma('M184 168h22v14h-22z', '#fff'))

FIG['custos'] = svg('0 0 300 200', 'Balança: de um lado o ambiente (árvore e água), do outro o custo (moedas); uma pessoa avalia ao lado de uma turbina eólica',
    '<rect x="2" y="2" width="296" height="196" rx="18" fill="#fff2b8" stroke="#111" stroke-width="4"/>'
    '<path d="M2 170H298" stroke="#111" stroke-width="4"/>'
    '<path d="M256 170V74" stroke="#111" stroke-width="5"/>' + forma('M256 74l-6-40 12 0z', '#fff') + forma('M256 74l34 20-6 10z', '#fff') + forma('M256 74l-34 20 6 10z', '#fff')
    + '<path d="M150 168V70" stroke="#111" stroke-width="6"/>' + forma('M134 170h32l-4-10h-24z', '#555')
    + '<path d="M80 74H220" stroke="#111" stroke-width="6" stroke-linecap="round"/><path d="M84 74l-18 46M84 74l18 46M216 74l-18 46M216 74l18 46" stroke="#111" stroke-width="2.5"/>'
    + forma('M58 120h52q-4 16-26 16t-26-16z', '#c9b79c') + forma('M190 120h52q-4 16-26 16t-26-16z', '#c9b79c')
    + '<path d="M78 120v-16" stroke="#111" stroke-width="5"/>' + forma('M64 106c-8-18 18-30 28-12 12-2 12 14 0 14z', '#7ccf6a') + forma('M98 120c-6-6-4-14 2-20 6 6 8 14 2 20z', '#9fd4ff')
    + ''.join(forma(f'M{200 + i * 10} {118 - j * 7}h22v6h-22z', '#ffd23f') for i, j in [(0, 0), (1, 0), (2, 0), (.5, 1), (1.5, 1), (1, 2)])
    + pessoa(34, 168, PELES[0], VM, AZ, 'longo', braco_e=(-10, 30), braco_d=(24, -22), esc=.72)
    + txt(84, 160, 'ambiente', tam=12, anc='middle') + txt(216, 156, 'custo', tam=12, anc='middle'))

# ---------- Aulas escritas à mão: notação, HFC, referencial, velocidade, MU, MUV ----------
FIG['nc_passos'] = svg('0 0 300 120', 'O número 300 000 000 vira 3,0 × 10⁸: a vírgula anda 8 casas',
    txt(150, 78, '3 0 0 0 0 0 0 0 0', tam=26, anc='middle')
    + ''.join(f'<path d="M{70 + i * 21} 50 q10 -22 21 0" fill="none" stroke="#2d5bff" stroke-width="3"/>' for i in range(8))
    + txt(150, 22, '8 casas', AZ, 14, anc='middle') + txt(150, 112, '= 3,0 × 10⁸', VM, 20, anc='middle'))
FIG['nc_soma'] = svg('0 0 300 120', 'Na multiplicação, somam-se os expoentes: 10³ × 10⁵ = 10⁸',
    txt(150, 70, '10³ × 10⁵ = 10⁸', tam=30, anc='middle')
    + '<path d="M84 32 q66 -26 128 0" fill="none" stroke="#11a36a" stroke-width="3.5"/>' + txt(150, 18, '3 + 5 = 8', VD, 15, anc='middle')
    + txt(150, 106, 'divisão: subtrai os expoentes', '#555', 13, 700, 'middle'))
FIG['og_escala'] = svg('0 0 320 150', 'Régua de potências de 10 com formiga, pessoa, prédio e montanha',
    '<path d="M20 110H300" stroke="#111" stroke-width="4"/>'
    + ''.join(f'<path d="M{20 + i * 70} 104v12" stroke="#111" stroke-width="3"/>' + txt(20 + i * 70, 136, f'10<tspan dy="-7" font-size="11">{e}</tspan>', tam=15, anc='middle') for i, e in enumerate(['−3', '0', '2', '4', '']) if e)
    + forma('M14 98a6 4 0 1 0 12 0a6 4 0 1 0 -12 0z', '#8a5a2b')
    + pessoa(90, 104, PELES[2], VM, AZ, 'curto', esc=.5)
    + forma('M150 104V40h22v64z', '#9fd4ff') + '<path d="M155 50h4M163 50h4M155 62h4M163 62h4M155 74h4M163 74h4" stroke="#111" stroke-width="3"/>'
    + forma('M196 104l34-74 16 24 12-14 32 64z', '#c9b79c') + forma('M224 44l6-14 7 11-5 6z', '#fff')
    + txt(20, 24, 'tamanhos na escala de potências de 10', '#555', 12, 700))
FIG['revisao'] = svg('0 0 300 200', 'Duas pesquisadoras conferem um gráfico com lupa e marcam um ponto para revisar',
    '<rect x="2" y="2" width="296" height="196" rx="18" fill="#dff5d8" stroke="#111" stroke-width="4"/>'
    + folha(30, 190, -40, '#11a36a', .8) + bolinhas([(250, 24, 4), (264, 34, 3)])
    + forma('M110 40h90v70h-90z', '#fff') + '<path d="M120 96l18-14 14 8 16-22 22-6" fill="none" stroke="#2d5bff" stroke-width="3.5"/>'
    + '<circle cx="168" cy="68" r="12" fill="none" stroke="#ff4f3a" stroke-width="4"/>'
    + pessoa(62, 190, PELES[3], AM, AZ, 'crespo', braco_d=(40, -40), esc=1)
    + pessoa(246, 190, PELES[1], '#9fd4ff', '#555', 'coque', braco_e=(-34, -44), esc=1)
    + '<circle cx="204" cy="66" r="14" fill="#bfe3ff" stroke="#111" stroke-width="4"/><path d="M214 76l12 12" stroke="#111" stroke-width="6" stroke-linecap="round"/>')
FIG['terra_lua'] = svg('0 0 320 120', 'Terra e Lua em escala de distância: a Terra vista da Lua é pequena e a muralha seria invisível',
    '<rect x="2" y="2" width="316" height="116" rx="14" fill="#1b1f3b" stroke="#111" stroke-width="4"/>'
    + bolinhas([(60, 20, 1.6), (120, 96, 1.6), (200, 30, 1.6), (250, 90, 1.6)], '#fff')
    + '<circle cx="40" cy="60" r="16" fill="#2d5bff" stroke="#111" stroke-width="3"/><path d="M30 54q8 -6 14 2q-6 6-14-2z" fill="#7ccf6a"/>'
    + '<circle cx="290" cy="60" r="5" fill="#ccc" stroke="#111" stroke-width="2"/>'
    + '<path d="M60 60H280" stroke="#fff" stroke-width="2" stroke-dasharray="6 6"/>' + txt(170, 50, '3,84 × 10⁸ m', '#fff', 14, anc='middle')
    + txt(170, 100, 'muralha: 6 m de largura', '#ffd23f', 12, 700, 'middle'))
FIG['celular'] = svg('0 0 240 220', 'Pessoa pensando antes de compartilhar uma mensagem no celular',
    '<rect x="2" y="2" width="236" height="216" rx="18" fill="#fff2b8" stroke="#111" stroke-width="4"/>'
    + bolinhas([(24, 26, 4), (36, 18, 3)]) + folha(206, 212, -70, '#7ccf6a', .8)
    + pessoa(96, 206, PELES[4], VM, '#555', 'bone', braco_d=(30, -34), esc=1.15)
    + forma('M136 70h28v48h-28z', '#111') + '<rect x="140" y="76" width="20" height="34" fill="#9fd4ff"/>'
    + forma('M150 24h70v34h-46l-10 10v-10h-14z', '#fff') + txt(185, 46, 'é real?', tam=14, anc='middle'))
FIG['onibus'] = svg('0 0 300 170', 'Passageiro sentado num ônibus em movimento e uma pessoa parada na calçada observando',
    '<rect x="2" y="2" width="296" height="166" rx="18" fill="#dfefff" stroke="#111" stroke-width="4"/>'
    '<path d="M2 136H298" stroke="#111" stroke-width="4"/><path d="M2 136H298v16a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#999"/>'
    + forma('M20 70h170q14 0 14 14v44H20z', AM) + forma('M32 80h40v26H32zM82 80h40v26H82zM132 80h40v26h-40z', '#9fd4ff')
    + '<circle cx="104" cy="90" r="7" fill="#8d5524" stroke="#111" stroke-width="2.5"/><path d="M98 104q6-8 12 0" fill="#2d5bff" stroke="#111" stroke-width="2.5"/>'
    + '<circle cx="54" cy="134" r="12" fill="#111"/><circle cx="160" cy="134" r="12" fill="#111"/>'
    + seta(120, 50, 180, 50, VM, 5) + txt(150, 42, 'ônibus', VM, 12, anc='middle')
    + pessoa(252, 136, PELES[0], VD, AZ, 'longo', esc=.75)
    + txt(104, 64, '?', tam=18, anc='middle'))
FIG['trem_bola'] = svg('0 0 300 170', 'Bola solta num trem em movimento: para o passageiro cai em linha reta, para quem está fora descreve uma curva',
    '<path d="M10 150H290" stroke="#111" stroke-width="4"/>'
    + forma('M20 50h120v90H20z', '#ffb3a8') + forma('M160 50h120v90H160z', '#ffb3a8')
    + '<path d="M80 60V130" stroke="#2d5bff" stroke-width="4" stroke-dasharray="7 5"/><circle cx="80" cy="60" r="7" fill="#ffd23f" stroke="#111" stroke-width="2.5"/>'
    + '<path d="M180 60 Q240 64 260 130" fill="none" stroke="#2d5bff" stroke-width="4" stroke-dasharray="7 5"/><circle cx="180" cy="60" r="7" fill="#ffd23f" stroke="#111" stroke-width="2.5"/>'
    + txt(80, 38, 'quem está no trem', tam=12, anc='middle') + txt(220, 38, 'quem está fora', tam=12, anc='middle') + seta(170, 164, 230, 164, VM, 3))
FIG['ponto_mapa'] = svg('0 0 200 110', 'No mapa da viagem, o carro é só um ponto',
    '<rect x="4" y="4" width="192" height="102" rx="10" fill="#dff5d8" stroke="#111" stroke-width="3"/>'
    '<path d="M20 90 C60 30 120 100 180 24" fill="none" stroke="#999" stroke-width="6"/>' + '<circle cx="104" cy="66" r="7" fill="#ff4f3a" stroke="#111" stroke-width="2.5"/>')
FIG['corpo_garagem'] = svg('0 0 200 110', 'Na garagem, o tamanho do carro importa',
    '<rect x="4" y="4" width="192" height="102" rx="10" fill="#eee" stroke="#111" stroke-width="3"/>'
    '<path d="M30 96V30h140v66" fill="none" stroke="#111" stroke-width="4"/>' + carro(52, 58, AM, 1.8)
    + '<path d="M44 52v-10M154 52v-10M44 47h110" stroke="#2d5bff" stroke-width="2.5"/>')
FIG['viagem'] = svg('0 0 300 150', 'Estrada de 120 km: 60 km a 60 km/h e 60 km a 30 km/h',
    '<path d="M10 100H290" stroke="#555" stroke-width="24"/><path d="M10 100H290" stroke="#fff" stroke-width="2" stroke-dasharray="10 8"/>'
    + '<path d="M150 80v40" stroke="#111" stroke-width="4"/>' + carro(26, 66, AM)
    + txt(80, 140, '60 km a 60 km/h', VM, 13, anc='middle') + txt(220, 140, '60 km a 30 km/h', VM, 13, anc='middle')
    + txt(150, 40, 'v média = ?', tam=20, anc='middle'))
FIG['kmh_ms'] = svg('0 0 300 110', 'Para passar de km/h para m/s, divida por 3,6; para voltar, multiplique',
    '<rect x="14" y="30" width="96" height="50" rx="10" fill="#fff" stroke="#111" stroke-width="4"/><rect x="190" y="30" width="96" height="50" rx="10" fill="#fff" stroke="#111" stroke-width="4"/>'
    + txt(62, 62, 'km/h', tam=20, anc='middle') + txt(238, 62, 'm/s', tam=20, anc='middle')
    + seta(118, 44, 182, 44, VM, 4) + seta(182, 68, 118, 68, AZ, 4) + txt(150, 34, '÷ 3,6', VM, 14, anc='middle') + txt(150, 96, '× 3,6', AZ, 14, anc='middle'))
FIG['mu_volta'] = svg('0 0 300 130', 'Carrinho em 40 m numa pista com sentido positivo para a direita, andando para a esquerda',
    '<path d="M10 90H290" stroke="#111" stroke-width="4"/>'
    + ''.join(f'<path d="M{30 + i * 50} 84v12" stroke="#111" stroke-width="3"/>' + txt(30 + i * 50, 116, f'{i * 10} m', tam=12, anc='middle') for i in range(6))
    + carro(206, 64, AM) + seta(200, 50, 130, 50, VM, 5) + txt(166, 40, '5 m a cada s', VM, 12, anc='middle')
    + seta(220, 20, 280, 20, AZ, 3) + txt(250, 14, '+', AZ, 14, anc='middle'))
FIG['mu_marcas'] = svg('0 0 300 120', 'Movimento uniforme: posições a cada segundo igualmente espaçadas',
    '<path d="M10 84H290" stroke="#555" stroke-width="20"/>'
    + ''.join(f'<rect x="{14 + i * 60}" y="62" width="30" height="14" rx="4" fill="#ffd23f" stroke="#111" stroke-width="2.5" opacity="{.4 + .15 * i:.2f}"/>' + txt(29 + i * 60, 52, f'{i} s', tam=12, anc='middle') for i in range(5))
    + ''.join(seta(46 + i * 60, 110, 72 + i * 60, 110, AZ, 3) for i in range(4)) + txt(150, 30, 'distâncias iguais em tempos iguais', AZ, 13, anc='middle'))
FIG['mu_s0'] = svg('0 0 300 110', 'Função horária: começa em s₀ e anda v metros a cada segundo',
    '<path d="M10 70H290" stroke="#111" stroke-width="4"/>' + '<path d="M60 62v16" stroke="#111" stroke-width="3"/>' + txt(60, 98, 's₀', AZ, 16, anc='middle')
    + carro(50, 44, AM) + seta(112, 34, 182, 34, VM, 5) + txt(150, 24, 'v · t', VM, 15, anc='middle')
    + '<path d="M60 86H210" stroke="#2d5bff" stroke-width="3"/>' + '<path d="M210 62v16" stroke="#111" stroke-width="3"/>' + txt(220, 98, 's = s₀ + v·t', AZ, 14))
FIG['muv_previsao'] = svg('0 0 300 120', 'Carro parado no início da rua e uma câmera que tira uma foto a cada segundo',
    '<path d="M10 90H290" stroke="#555" stroke-width="20"/>' + carro(18, 66, AM)
    + forma('M220 20h40v28h-40z', '#555') + '<circle cx="240" cy="34" r="8" fill="#9fd4ff" stroke="#111" stroke-width="3"/>' + forma('M228 14h12v6h-12z', '#555')
    + txt(240, 66, '1 foto/s', tam=12, anc='middle') + txt(150, 50, '? ? ?', '#555', 20, anc='middle'))
FIG['torricelli'] = svg('0 0 300 130', 'Carro acelera de v₀ para v num trecho Δs, sem precisar saber o tempo',
    '<path d="M10 90H290" stroke="#555" stroke-width="20"/>' + carro(20, 66, AM) + carro(220, 66, AM)
    + seta(76, 56, 106, 56, VM, 4) + seta(276, 56, 296, 56, VM, 4) + txt(90, 48, 'v₀', VM, 14) + txt(280, 48, 'v', VM, 14)
    + seta(40, 116, 240, 116, AZ, 3) + txt(140, 112, 'Δs', AZ, 14, anc='middle')
    + '<circle cx="150" cy="30" r="14" fill="#fff" stroke="#111" stroke-width="3"/><path d="M150 22v8l6 4" stroke="#111" stroke-width="2.5" fill="none"/><path d="M136 16l28 28" stroke="#ff4f3a" stroke-width="4"/>')
