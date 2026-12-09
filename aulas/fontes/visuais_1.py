"""
Figuras de apoio da 1ª série: desenhos da situação nos exemplos resolvidos (dentro do cartão do enunciado).
"""
from figuras import *
from visuais_3 import painel, faisca, q
from visuais_2 import graf, termometro, chama

VIS = {}

def ex(rot, corpo):
    return svg('0 0 300 140', rot, corpo)

CHAO = '<path d="M6 120H294" stroke="#111" stroke-width="3"/>'

def setaf(x1, y1, x2, y2, cor=PR, rot='', dx=0, dy=-8):
    return seta(x1, y1, x2, y2, cor, 3.5) + (txt((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, rot, cor, 12, anc='middle') if rot else '')

EX = {
 ('aceleracao-muv', 'Exemplo resolvido de MUV'): ex('Veículo parte do repouso na posição 10 m com aceleração de 2 m/s² por 4 s',
    CHAO + ''.join(f'<path d="M{20+26*k} 114v12" stroke="#111" stroke-width="2"/>' + txt(20 + 26 * k, 138, f'{10*k}', tam=10, anc='middle') for k in range(11))
    + '<g><animateMotion dur="3s" repeatCount="indefinite" path="M46 0H180" calcMode="spline" keyTimes="0;1" keyPoints="0;1" keySplines=".6 0 1 1"/>' + carro(-27, 88, AM) + '</g>'
    + setaf(150, 60, 190, 60, VD, 'a = 2 m/s²') + txt(60, 50, 'parte do repouso', tam=12, anc='middle')),
 ('aplicacoes-newton', 'Exemplo resolvido: blocos encostados'): ex('Força de 20 N empurra o bloco A de 2 kg, que empurra o bloco B de 3 kg',
    CHAO + bloco(100, 70, 50, 50, AM, 'A') + bloco(150, 56, 64, 64, '#9fd4ff', 'B') + setaf(40, 95, 96, 95, PR, '20 N')
    + txt(125, 60, '2 kg', tam=12, anc='middle') + txt(182, 48, '3 kg', tam=12, anc='middle') + txt(250, 60, 'sem atrito', tam=12, anc='middle')),
 ('aplicacoes-newton', 'Exemplo resolvido: Máquina de Atwood'): ex('Máquina de Atwood: polia com blocos de 2 kg e 3 kg pendurados',
    '<path d="M100 10H200" stroke="#111" stroke-width="4"/><path d="M150 10V26" stroke="#111" stroke-width="3"/>'
    + anim('<circle cx="150" cy="40" r="16" fill="#ddd" stroke="#111" stroke-width="3"/><path d="M150 26V54" stroke="#111" stroke-width="2"/>', 'an-gira')
    + '<g class="an-sobe" style="--dy:6px"><path d="M134 40V70" stroke="#111" stroke-width="2"/>' + bloco(108, 70, 44, 30, AM, '2 kg') + '</g>'
    + '<g class="an-sobe" style="--dy:-6px"><path d="M166 40V84" stroke="#111" stroke-width="2"/>' + bloco(150, 84, 46, 36, VM, '3 kg') + '</g>'
    + txt(60, 80, 'g = 10 m/s²', tam=12, anc='middle')),
 ('conservacao-energia', 'Exemplo resolvido: conservação da energia mecânica'): ex('Carrinho parte do repouso a 20 m de altura numa montanha-russa sem atrito',
    '<path d="M10 20C60 20 80 120 150 120S230 60 290 70" fill="none" stroke="#111" stroke-width="4"/>'
    + no_caminho('M10 14C60 14 80 114 150 114S230 54 290 64', '<rect x="-12" y="-8" width="24" height="12" rx="3" fill="#ffd23f" stroke="#111" stroke-width="2"/>', 4)
    + '<path d="M30 24V120" stroke="#111" stroke-width="1.5" stroke-dasharray="4 4"/>' + txt(36, 80, '20 m', tam=13) + '<path d="M6 126H294" stroke="#111" stroke-width="2"/>'),
 ('energia-cinetica-potencial', 'Exemplo resolvido: teorema da energia cinética'): ex('Carro de 1 000 kg a 20 m/s freando com atrito de 8 000 N até parar',
    CHAO + '<g><animateMotion dur="3s" repeatCount="indefinite" path="M20 0H200" calcMode="spline" keyTimes="0;1" keyPoints="0;1" keySplines="0 0 .3 1"/>' + carro(-20, 84, VM, 1.3) + '</g>'
    + setaf(150, 60, 110, 60, PR, 'atrito 8 000 N') + txt(60, 40, '20 m/s → 0', tam=12, anc='middle')),
 ('energia-cinetica-potencial', 'Exemplo resolvido: energias potenciais'): ex('Pessoa sobe três andares de 9 m; mola de 400 N/m comprimida 10 cm',
    ''.join(f'<rect x="20" y="{12+36*k}" width="90" height="36" fill="#ffe7a8" stroke="#111" stroke-width="2"/>' for k in range(3))
    + pessoa(65, 118, PELES[2], AZ, '#555', 'curto', esc=.45) + seta(124, 118, 124, 14, VD, 3) + txt(140, 70, '9 m', tam=13)
    + '<path d="M180 100H200l6-12 8 24 8-24 8 24 8-24 6 12H260" fill="none" stroke="#111" stroke-width="3"/>' + bloco(260, 86, 28, 28, AZ)
    + txt(230, 70, 'k = 400 N/m', tam=11, anc='middle') + txt(230, 132, 'x = 10 cm', tam=11, anc='middle')),
 ('forca-atrito', 'Exemplo resolvido: atrito estático e cinético'): ex('Caixa de 40 kg no chão empurrada; o atrito se opõe',
    CHAO + bloco(110, 60, 80, 60, '#c9b79c', '40 kg') + setaf(40, 90, 106, 90, PR, 'F') + setaf(190, 116, 150, 116, VM, '') + txt(170, 136, 'atrito', VM, 11, anc='middle')
    + txt(250, 60, 'μe = 0,5', tam=12, anc='middle') + txt(250, 80, 'μc = 0,3', tam=12, anc='middle')),
 ('forca-leis-newton-parte-1', 'Exemplo resolvido: 2ª lei'): ex('Carrinho de 20 kg empurrado com 60 N para frente e atrito de 20 N para trás',
    CHAO + '<rect x="110" y="64" width="80" height="44" rx="6" fill="#9fd4ff" stroke="#111" stroke-width="3"/><circle cx="126" cy="112" r="7" fill="#111"/><circle cx="174" cy="112" r="7" fill="#111"/>'
    + txt(150, 92, '20 kg', tam=13, anc='middle') + setaf(196, 84, 270, 84, PR, '60 N') + setaf(104, 84, 60, 84, VM, '20 N')),
 ('forca-leis-newton-parte-2', 'Exemplo resolvido: 3ª e 2ª leis'): ex('Ana e Bruno no gelo se empurram com 150 N cada um, em sentidos opostos',
    '<path d="M6 120H294" stroke="#9fd4ff" stroke-width="8"/>' + pessoa(120, 118, PELES[1], VM, AZ, 'longo', esc=.8, braco_d=(30, 0))
    + pessoa(180, 118, PELES[4], VD, '#555', 'curto', esc=.95, braco_e=(-30, 0))
    + setaf(110, 40, 60, 40, PR, '150 N') + setaf(190, 40, 240, 40, PR, '150 N') + txt(120, 136, 'Ana 50 kg', tam=11, anc='middle') + txt(190, 136, 'Bruno 75 kg', tam=11, anc='middle')),
 ('impulso-colisoes-parte-1', 'Exemplo resolvido: teorema do impulso'): ex('Bola de 0,40 kg chutada sai a 25 m/s; contato de 0,010 s',
    CHAO + anim(f'<path d="M60 70l40 50h-24z" fill="{AZ}" stroke="#111" stroke-width="3"/>', 'an-balanca')
    + '<g><animateMotion dur="2s" repeatCount="indefinite" path="M110 104L280 50" keyPoints="0;0;1" keyTimes="0;0.3;1" calcMode="linear"/><circle r="14" fill="#fff" stroke="#111" stroke-width="3"/></g>'
    + txt(200, 120, '0,40 kg · 25 m/s', tam=12, anc='middle') + txt(80, 30, 'Δt = 0,010 s', tam=12, anc='middle')),
 ('impulso-colisoes-parte-2', 'Exemplo resolvido: colisão perfeitamente inelástica'): ex('Caminhão de 4 000 kg a 10 m/s bate num carro parado de 1 000 kg',
    CHAO + '<g class="an-vaivem" style="--dx:10px"><rect x="20" y="58" width="100" height="50" rx="4" fill="#ff9f43" stroke="#111" stroke-width="3"/><rect x="120" y="74" width="34" height="34" rx="4" fill="#ff9f43" stroke="#111" stroke-width="3"/><circle cx="44" cy="110" r="9" fill="#111"/><circle cx="134" cy="110" r="9" fill="#111"/></g>'
    + carro(200, 86, AZ, 1.2) + setaf(40, 40, 110, 40, PR, '10 m/s') + txt(70, 136, '4 000 kg', tam=11, anc='middle') + txt(232, 136, '1 000 kg parado', tam=11, anc='middle')),
 ('lancamentos', 'Exemplo resolvido: lançamento horizontal'): ex('Bola sai da mesa de 1,25 m de altura a 2,0 m/s e cai numa parábola',
    '<rect x="10" y="40" width="80" height="10" fill="#8d5524" stroke="#111" stroke-width="2"/><path d="M20 50V128M80 50V128" stroke="#111" stroke-width="4"/>' + '<path d="M6 128H294" stroke="#111" stroke-width="3"/>'
    + '<path d="M90 34Q150 34 190 122" fill="none" stroke="#ff9f43" stroke-width="2.5" stroke-dasharray="6 5"/>'
    + no_caminho('M90 34Q150 34 190 122', '<circle r="7" fill="#ff4f3a" stroke="#111" stroke-width="2"/>', 2)
    + setaf(90, 22, 130, 22, AZ, '2,0 m/s') + txt(54, 96, '1,25 m', tam=12, anc='middle') + txt(150, 110, 'x = ?', tam=12, anc='middle')),
 ('matriz-energetica', 'Exemplo resolvido: potência de uma hidrelétrica'): ex('Água cai 50 m na barragem e gira a turbina da usina',
    '<path d="M10 20H90V130H10z" fill="#9fd4ff" stroke="#111" stroke-width="2"/><path d="M90 10V130" stroke="#999" stroke-width="12"/>'
    + '<path d="M96 30C130 40 150 80 170 110" fill="none" stroke="#2d5bff" stroke-width="10"/>' + '<path d="M96 30C130 40 150 80 170 110" fill="none" stroke="#fff" stroke-width="3" class="an-flui"/>'
    + anim(''.join(f'<path d="M190 110L{190+20*math.cos(a):.1f} {110+20*math.sin(a):.1f}" stroke="#111" stroke-width="5" stroke-linecap="round"/>' for a in (0, 1.57, 3.14, 4.71)), 'an-gira-r')
    + txt(126, 72, '50 m', tam=13, anc='end') + txt(240, 50, '100 000 kg/s', tam=12, anc='middle') + txt(240, 70, 'rendimento 90%', tam=12, anc='middle')),
 ('movimento-uniforme', 'Exemplo resolvido'): ex('Veículo passa pelo km 80 a 60 km/h no sentido dos marcos menores',
    CHAO + ''.join(f'<rect x="{30+60*k}" y="92" width="34" height="18" fill="#11a36a" stroke="#111" stroke-width="2"/>' + txt(47 + 60 * k, 106, f'{60+10*k}', '#fff', 11, anc='middle') for k in range(5))
    + '<g><animateMotion dur="4s" repeatCount="indefinite" path="M250 0H70"/>' + carro(-27, 48, AM) + '</g>'
    + setaf(200, 30, 140, 30, VM, '60 km/h') + txt(270, 136, 'km', tam=11, anc='middle')),
 ('origem-vida-terra-universo', 'Voltando à aposta'): ex('Linha do Universo de 13,8 bilhões de anos: os humanos ocupam só o finzinho',
    '<rect x="10" y="50" width="280" height="30" fill="#d9c8ff" stroke="#111" stroke-width="2.5"/>' + anim('<rect x="287" y="50" width="3" height="30" fill="#ff4f3a"/>', 'an-pisca')
    + txt(10, 40, 'Big Bang', tam=12) + txt(290, 40, 'hoje', tam=12, anc='end') + txt(150, 106, '13,8 bilhões de anos', tam=13, anc='middle') + txt(290, 128, 'humanos: o tracinho', VM, 11, anc='end')),
 ('peso-normal-elastica', 'Exemplo resolvido: lei de Hooke'): ex('Mola de 200 N/m presa no teto com saco de 1,5 kg pendurado',
    '<path d="M90 8H210" stroke="#111" stroke-width="5"/>'
    + '<g class="an-sobe" style="--dy:3px"><path d="M150 8V20l-14 6 28 8-28 8 28 8-28 8 28 8-14 6V90" fill="none" stroke="#111" stroke-width="3"/>' + bloco(130, 90, 40, 34, '#c9b79c', '1,5') + '</g>'
    + txt(230, 50, 'k = 200 N/m', tam=12) + txt(230, 110, 'x = ?', tam=13) + txt(150, 136, 'kg', tam=11, anc='middle')),
 ('potencia-rendimento', 'Exemplo resolvido: potência e rendimento'): ex('Elevador de 800 kg sobe 15 m em 20 s; motor consome 8 000 W',
    '<rect x="100" y="6" width="100" height="128" fill="none" stroke="#111" stroke-width="3"/>'
    + '<g class="an-sobe" style="--dy:30px"><rect x="112" y="60" width="76" height="40" fill="#9fd4ff" stroke="#111" stroke-width="3"/>' + txt(150, 85, '800 kg', tam=12, anc='middle') + '</g>'
    + seta(222, 120, 222, 20, VD, 3) + txt(236, 70, '15 m', tam=12) + txt(236, 90, 'em 20 s', tam=12) + txt(50, 70, '8 000 W', VM, 13, anc='middle')),
 ('queda-livre', 'Exemplo resolvido: lançamento vertical'): ex('Bola lançada para cima a 20 m/s sobe, para no topo e volta',
    '<path d="M6 130H294" stroke="#11a36a" stroke-width="5"/>'
    + '<g><animateMotion dur="2.4s" repeatCount="indefinite" path="M150 120V20V120" keyPoints="0;1;0" keyTimes="0;0.5;1" calcMode="spline" keySplines="0 0 .58 1;.42 0 1 1"/><circle r="9" fill="#ff4f3a" stroke="#111" stroke-width="2"/></g>'
    + setaf(100, 110, 100, 60, AZ, '') + txt(90, 86, '20 m/s', AZ, 12, anc='end') + txt(200, 24, 'h máx = ?', tam=13)),
 ('trabalho', 'Exemplo resolvido: trabalho de várias forças'): ex('Mala puxada com 50 N a 60 graus do chão por 10 m, com atrito de 15 N',
    CHAO + '<rect x="110" y="70" width="60" height="44" rx="6" fill="#ff7a59" stroke="#111" stroke-width="3"/><circle cx="122" cy="116" r="5" fill="#111"/><circle cx="158" cy="116" r="5" fill="#111"/>'
    + setaf(170, 72, 205, 12, PR, '') + txt(222, 30, '50 N', PR, 12) + '<path d="M196 72A26 26 0 0 0 183 50" fill="none" stroke="#111" stroke-width="2"/>' + txt(210, 64, '60°', tam=11)
    + setaf(110, 108, 70, 108, VM, '') + txt(60, 100, '15 N', VM, 12, anc='end') + txt(150, 136, 'desloca 10 m →', tam=11, anc='middle')),
 ('velocidade-aceleracao-vetoriais', 'Exemplo resolvido: escalar × vetorial'): ex('Aluno dá a volta num quarteirão quadrado de 100 m de lado e volta ao portão',
    '<rect x="90" y="14" width="112" height="112" fill="#c9e7c2" stroke="#111" stroke-width="3"/>'
    + no_caminho('M90 126V14H202V126H90', '<circle r="7" fill="#ff4f3a" stroke="#111" stroke-width="2"/>', 5)
    + txt(146, 74, '100 m', tam=12, anc='middle') + txt(70, 130, 'portão', tam=11, anc='end') + txt(250, 60, '200 s', tam=13, anc='middle') + txt(250, 86, 'volta inteira', tam=11, anc='middle')),
 ('velocidade-media', 'Exemplo resolvido: viagem com parada'): ex('Viagem: 60 km a 100 km/h, parada de 30 min, 40 km a 80 km/h',
    f'<rect x="10" y="50" width="{280*.6/1.6:.0f}" height="30" fill="{AZ}" stroke="#111" stroke-width="2"/><rect x="{10+280*.6/1.6:.0f}" y="50" width="{280*.5/1.6:.0f}" height="30" fill="#ddd" stroke="#111" stroke-width="2"/><rect x="{10+280*1.1/1.6:.0f}" y="50" width="{280*.5/1.6:.0f}" height="30" fill="{VD}" stroke="#111" stroke-width="2"/>'
    + txt(63, 40, '60 km', tam=12, anc='middle') + txt(159, 40, 'parada', tam=12, anc='middle') + txt(246, 40, '40 km', tam=12, anc='middle')
    + txt(63, 104, '100 km/h', tam=11, anc='middle') + txt(159, 104, '30 min', tam=11, anc='middle') + txt(246, 104, '80 km/h', tam=11, anc='middle')
    + txt(150, 132, 'barras proporcionais ao tempo', tam=11, anc='middle')),
 ('vetores', 'Exemplo resolvido: decomposição de uma força'): ex('Força de 20 N a 30 graus acima da horizontal decomposta em Fx e Fy',
    CHAO + bloco(40, 76, 56, 44, '#c9b79c') + seta(96, 98, 236, 18, PR, 4) + '<path d="M96 98H236V18" fill="none" stroke="#111" stroke-width="2" stroke-dasharray="5 4"/>'
    + seta(96, 98, 236, 98, AZ, 3) + seta(236, 98, 236, 22, VD, 3) + txt(170, 48, '20 N', PR, 13, anc='end') + txt(166, 114, 'Fx', AZ, 13, anc='middle') + txt(250, 64, 'Fy', VD, 13)
    + '<path d="M130 98A34 34 0 0 0 126 82" fill="none" stroke="#111" stroke-width="2"/>' + txt(140, 90, '30°', tam=11)),
}
for (_slug, _rot), _svg in EX.items():
    VIS.setdefault(_slug, {})[_rot] = (_svg, 'p')
