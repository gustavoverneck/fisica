"""
Figuras SVG da 3ª série (Ondulatória e som), no estilo do site.
Diagramas com contorno #111; pessoas no estilo Memphis-pôster (ferramentas/figuras.py).
"""
import math
from figuras import *

FIG = {}


def onda(x0, y0, larg, amp, ciclos, cor=AZ, lw=4, forma_onda='seno'):
    pts = []
    for i in range(241):
        t = i / 240
        fase = 2 * math.pi * ciclos * t
        if forma_onda == 'seno':
            v = math.sin(fase)
        else:   # timbre: soma de harmônicos
            v = .65 * math.sin(fase) + .3 * math.sin(2 * fase + .6) + .2 * math.sin(3 * fase)
        pts.append(f'{x0 + larg * t:.1f},{y0 - amp * v:.1f}')
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{cor}" stroke-width="{lw}" stroke-linejoin="round"/>'


def caixa_som(x, y, esc=1):
    return (forma(f'M{x} {y}h{30 * esc}v{50 * esc}h{-30 * esc}z', '#555')
            + f'<circle cx="{x + 15 * esc}" cy="{y + 32 * esc}" r="{10 * esc}" fill="#ccc" stroke="#111" stroke-width="3"/>'
            + f'<circle cx="{x + 15 * esc}" cy="{y + 12 * esc}" r="{5 * esc}" fill="#ccc" stroke="#111" stroke-width="2.5"/>')


FIG['volume_altura'] = svg('0 0 300 150', 'Duas ondas sonoras com a mesma frequência: uma com amplitude pequena (som fraco) e outra com amplitude grande (som forte)',
    caixa_som(10, 20) + onda(60, 45, 230, 10, 4) + caixa_som(10, 92) + onda(60, 117, 230, 26, 4)
    + txt(296, 22, 'fraco', AZ, 12, anc='end') + txt(296, 148, 'forte · mesma nota', AZ, 12, anc='end'))

FIG['grave_agudo'] = svg('0 0 300 150', 'Som grave com poucas oscilações por segundo e som agudo com muitas oscilações, mesma amplitude',
    onda(20, 40, 270, 22, 2.5, VM) + onda(20, 112, 270, 22, 8, AZ)
    + txt(20, 12, 'grave: frequência baixa', VM, 12, anc='start') + txt(20, 146, 'agudo: frequência alta', AZ, 12, anc='start'))

FIG['timbre'] = svg('0 0 300 150', 'A mesma nota em dois instrumentos: mesma frequência, formas de onda diferentes',
    onda(80, 40, 210, 22, 3, AZ) + onda(80, 112, 210, 26, 3, VM, forma_onda='timbre')
    + txt(40, 46, 'flauta', AZ, 13, anc='middle') + txt(40, 118, 'violão', VM, 13, anc='middle') + txt(186, 146, 'mesma frequência, formas diferentes', '#333', 11, 700, 'middle'))

FIG['duracao'] = svg('0 0 300 120', 'Um som curto e um som longo, como uma palma e uma nota sustentada',
    onda(20, 40, 50, 20, 3) + '<path d="M70 40H290" stroke="#ccc" stroke-width="3"/>' + onda(20, 84, 260, 18, 14, VM)
    + txt(20, 12, 'curto', AZ, 12, anc='start') + txt(290, 118, 'longo', VM, 12, anc='end'))

FIG['lambda'] = svg('0 0 300 150', 'Onda com o comprimento de onda marcado entre duas cristas e a amplitude marcada',
    '<path d="M10 75H290" stroke="#ccc" stroke-width="2" stroke-dasharray="5 5"/>' + onda(10, 75, 280, 40, 2.5)
    + seta(38, 22, 150, 22, PR, 3) + seta(150, 22, 38, 22, PR, 3) + txt(94, 16, 'λ', tam=18, anc='middle')
    + seta(262, 75, 262, 37, VD, 3) + txt(270, 58, 'A', VD, 15, anc='start'))

FIG['sirene'] = svg('0 0 300 150', 'Ambulância com a sirene ligada passando por uma pessoa na calçada',
    '<path d="M2 120H298" stroke="#111" stroke-width="4"/><path d="M2 120H298v28H2z" fill="#999"/>'
    + forma('M100 74h92q14 0 18 14v28h-110z', '#fff') + forma('M100 74h40v42h-40z', '#fff') + '<path d="M120 84v20M110 94h20" stroke="#ff4f3a" stroke-width="5"/>'
    + forma('M150 62h18v12h-18z', '#ff4f3a') + '<circle cx="124" cy="120" r="10" fill="#111"/><circle cx="186" cy="120" r="10" fill="#111"/>'
    + ''.join(f'<path d="M{176 + r} {68 - r * .6} a{r} {r} 0 0 1 0 {r * 1.2}" fill="none" stroke="#2d5bff" stroke-width="2.5"/>' for r in (16, 28, 40))
    + seta(130, 52, 190, 52, VM, 4) + pessoa(266, 120, PELES[1], VD, AZ, 'coque', esc=.7))

FIG['eco'] = svg('0 0 300 150', 'Pessoa grita diante de um paredão: o som vai até a parede e volta como eco',
    forma('M250 10h46v130h-46z', '#c9b79c') + '<path d="M2 140H298" stroke="#111" stroke-width="4"/>'
    + pessoa(50, 140, PELES[3], AM, AZ, 'curto', braco_e=(-10, -20), braco_d=(18, -12), esc=.85)
    + seta(80, 70, 240, 70, AZ, 4) + seta(240, 92, 80, 92, AZ, 4, True)
    + txt(160, 62, 'vai', AZ, 12, anc='middle') + txt(160, 112, 'volta (eco)', AZ, 12, anc='middle'))

FIG['reverberacao'] = svg('0 0 300 150', 'Sala vazia: o som bate em várias paredes e chega ao ouvinte por muitos caminhos, um pouco atrasado',
    '<rect x="10" y="10" width="280" height="130" fill="#fff" stroke="#111" stroke-width="5"/>'
    + '<circle cx="50" cy="100" r="8" fill="#ff4f3a" stroke="#111" stroke-width="2.5"/><circle cx="250" cy="100" r="8" fill="#2d5bff" stroke="#111" stroke-width="2.5"/>'
    + seta(58, 100, 242, 100, PR, 3) + '<path d="M58 96L150 16L242 96" fill="none" stroke="#999" stroke-width="2.5" stroke-dasharray="6 5"/>'
    + '<path d="M58 104L120 136L190 14L242 104" fill="none" stroke="#999" stroke-width="2.5" stroke-dasharray="6 5"/>'
    + txt(50, 126, 'fala', tam=11, anc='middle') + txt(250, 126, 'ouvinte', tam=11, anc='middle'))

FIG['batimentos'] = svg('0 0 300 160', 'Duas ondas de frequências próximas e a soma delas, que fica forte e fraca alternadamente',
    onda(10, 30, 280, 14, 10, AZ, 2.5) + onda(10, 66, 280, 14, 11, VM, 2.5)
    + '<polyline points="' + ' '.join(f'{10 + 280 * i / 400:.1f},{120 - 14 * (math.sin(2 * math.pi * 10 * i / 400) + math.sin(2 * math.pi * 11 * i / 400)):.1f}' for i in range(401)) + '" fill="none" stroke="#111" stroke-width="2.5"/>'
    + txt(296, 156, 'soma: forte, fraco, forte…', tam=11, anc='end'))

FIG['ressonancia'] = svg('0 0 300 150', 'Criança no balanço: empurrões no ritmo certo fazem a oscilação crescer',
    '<path d="M40 10H260" stroke="#555" stroke-width="8"/><path d="M150 10L120 100M150 10L180 100" stroke="#111" stroke-width="3"/>'
    + forma('M112 100h76v8h-76z', '#8a5a2b') + pessoa(150, 100, PELES[2], VM, AZ, 'crespo', braco_e=(-14, -36), braco_d=(14, -36), passo=10, esc=.6)
    + '<path d="M70 60 a90 90 0 0 0 160 0" fill="none" stroke="#11a36a" stroke-width="3" stroke-dasharray="7 5"/>'
    + txt(150, 140, 'no ritmo certo, a amplitude cresce', VD, 12, anc='middle'))

FIG['doppler_frentes'] = svg('0 0 300 150', 'Fonte sonora se movendo para a direita: as frentes de onda ficam mais juntas à frente e mais afastadas atrás',
    ''.join(f'<circle cx="{120 + 14 * i}" cy="75" r="{70 - 16 * i}" fill="none" stroke="#2d5bff" stroke-width="2.5"/>' for i in range(4))
    + '<circle cx="178" cy="75" r="8" fill="#ff4f3a" stroke="#111" stroke-width="2.5"/>' + seta(190, 75, 222, 75, VM, 4)
    + pessoa(282, 140, PELES[0], VD, AZ, 'curto', esc=.45) + pessoa(20, 140, PELES[4], AM, AZ, 'coque', esc=.45)
    + txt(250, 20, 'mais agudo', AZ, 12, anc='middle') + txt(50, 20, 'mais grave', AZ, 12, anc='middle'))

# ---------- Eletrostática ----------
FIG['macaneta'] = svg('0 0 300 190', 'Pessoa de meias sobre um tapete tocando a maçaneta de metal e levando um pequeno choque',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#ffe7d6" stroke="#111" stroke-width="4"/>'
    + forma('M190 14h90v150h-90z', '#c68642') + '<circle cx="204" cy="94" r="9" fill="#ddd" stroke="#111" stroke-width="3"/>'
    + '<path d="M2 160H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#c9b8ff" stroke="#111" stroke-width="3.5"/>'
    + forma('M30 156h130v8H30z', VM)
    + pessoa(110, 160, PELES[1], VD, AZ, 'longo', esc=.82, braco_d=(78, -8))
    + forma('M190 88l-8 4l6 2l-8 6l12-4l-5-2l7-5z', AM)
    + txt(80, 30, '− − −', AZ, 18))

FIG['atomo'] = svg('0 0 200 180', 'Átomo: núcleo com prótons (+) e nêutrons, e elétrons (−) em volta',
    '<ellipse cx="100" cy="90" rx="80" ry="34" fill="none" stroke="#999" stroke-width="2"/><ellipse cx="100" cy="90" rx="80" ry="34" fill="none" stroke="#999" stroke-width="2" transform="rotate(60 100 90)"/><ellipse cx="100" cy="90" rx="80" ry="34" fill="none" stroke="#999" stroke-width="2" transform="rotate(-60 100 90)"/>'
    + ''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}" stroke="#111" stroke-width="2"/>' for x, y, c in [(94, 84, VM), (106, 84, '#ccc'), (100, 96, VM), (90, 96, '#ccc'), (110, 96, VM), (100, 74, '#ccc')])
    + ''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="{AZ}" stroke="#111" stroke-width="2"/>' + txt(x, y + 5, '−', '#fff', 14, anc='middle') for x, y in [(180, 90), (60, 160), (140, 20)])
    + txt(100, 176, 'núcleo: prótons (+) e nêutrons', tam=11, anc='middle'))

FIG['pente_papel'] = svg('0 0 300 190', 'Pessoa aproximando um pente de pedacinhos de papel sobre a mesa, que pulam até o pente',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#e8f0ff" stroke="#111" stroke-width="4"/>'
    + '<path d="M2 150H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#c68642" stroke="#111" stroke-width="3.5"/>'
    + forma('M150 100h90v12h-90z', AZ) + ''.join(f'<path d="M{154+8*i} 112v12" stroke="#111" stroke-width="3"/>' for i in range(11))
    + ''.join(forma(f'M{x} {y}l10 -3l2 8l-10 3z', '#fff') for x, y in [(170, 140), (196, 144), (222, 138), (186, 126), (210, 130)])
    + pessoa(84, 152, PELES[0], VM, '#555', 'coque', esc=.8, braco_d=(64, -30)))

FIG['baloes'] = svg('0 0 300 190', 'Dois balões esfregados no cabelo, pendurados por fios, se afastando um do outro',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#e8f0ff" stroke="#111" stroke-width="4"/>'
    + '<path d="M40 14H260" stroke="#555" stroke-width="5"/>'
    + '<path d="M150 14L104 110M150 14L196 110" stroke="#111" stroke-width="2.5"/>'
    + '<ellipse cx="98" cy="128" rx="26" ry="32" fill="#ff4f3a" stroke="#111" stroke-width="3"/><ellipse cx="202" cy="128" rx="26" ry="32" fill="#2d5bff" stroke="#111" stroke-width="3"/>'
    + txt(98, 134, '− −', '#fff', 16, anc='middle') + txt(202, 134, '− −', '#fff', 16, anc='middle')
    + seta(70, 128, 40, 128, VD, 4) + seta(230, 128, 260, 128, VD, 4))

FIG['carro_raio'] = svg('0 0 300 190', 'Carro na estrada durante uma tempestade com raio; as pessoas dentro do carro ficam protegidas',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#2d3561" stroke="#111" stroke-width="4"/>'
    + forma('M40 30q20-20 50-6q20-14 46 0q30-4 30 20H40z', '#999')
    + forma('M120 46l-22 44h18l-16 40l40-54h-20l16-30z', AM)
    + '<path d="M2 150H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#555" stroke="#111" stroke-width="3.5"/>'
    + forma('M150 150v-24l20-24h70l20 24v24z', VM) + forma('M176 106h56l14 18h-84z', '#9fd4ff')
    + '<circle cx="176" cy="152" r="12" fill="#111"/><circle cx="246" cy="152" r="12" fill="#111"/>'
    + '<circle cx="200" cy="114" r="6" fill="#c68642" stroke="#111" stroke-width="2"/>')

FIG['passaros_fio'] = svg('0 0 300 190', 'Passarinhos pousados num fio de alta tensão entre dois postes',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#dfefff" stroke="#111" stroke-width="4"/>'
    + '<circle cx="250" cy="40" r="18" fill="#ffd23f" stroke="#111" stroke-width="3"/>'
    + '<path d="M30 188V40M270 188V40" stroke="#8d5524" stroke-width="10"/><path d="M14 50h32M254 50h32" stroke="#555" stroke-width="6"/>'
    + '<path d="M30 54Q150 110 270 54" fill="none" stroke="#111" stroke-width="4"/>'
    + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="9" fill="{c}" stroke="#111" stroke-width="2.5"/><circle cx="{x+9}" cy="{y-6}" r="6" fill="{c}" stroke="#111" stroke-width="2"/><path d="M{x+15} {y-6}l6 2l-6 2z" fill="#ff9f43"/>' for x, y, c in [(110, 66, VM), (150, 70, AZ), (188, 68, AM)])
    + '<path d="M2 168H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#7ccf6a"/>')

FIG['nuvem_raio'] = svg('0 0 290 190', 'Nuvem de tempestade com a base negativa, o solo com carga positiva induzida e um raio entre eles',
    forma('M30 60q10-40 60-30q20-30 60-10q50-10 60 30q20 10 10 30H30q-20-10 0-20z', '#999')
    + ''.join(txt(x, 82, '−', '#1b1f3b', 22, anc='middle') for x in (60, 100, 140, 180, 220)) + ''.join(txt(x, 40, '+', VM, 16, anc='middle') for x in (90, 130, 170))
    + forma('M120 92l-18 36h14l-12 34l32-46h-16l12-24z', AM)
    + '<path d="M0 170H260" stroke="#3a6b3f" stroke-width="10"/>' + ''.join(txt(x, 160, '+', VM, 16, anc='middle') for x in (40, 90, 150, 210))
    + '<path d="M220 170v-60" stroke="#555" stroke-width="4"/><path d="M220 110l-6 10h12z" fill="#555"/>' + txt(232, 128, 'para-raios', tam=10))

# ---------- Eletrodinâmica ----------
FIG['interruptor'] = svg('0 0 300 190', 'Pessoa apertando o interruptor e a lâmpada do teto acendendo no mesmo instante',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#fff3c4" stroke="#111" stroke-width="4"/>'
    + '<path d="M200 2v30" stroke="#111" stroke-width="3"/><circle cx="200" cy="44" r="13" fill="#ffd23f" stroke="#111" stroke-width="3"/>'
    + ''.join(seta(200 + 18 * math.cos(a), 44 + 18 * math.sin(a), 200 + 30 * math.cos(a), 44 + 30 * math.sin(a), '#ff9f43', 2.5) for a in (0.3, 1.2, 1.9, 2.8))
    + forma('M44 84h20v30h-20z', '#fff') + forma('M49 92h10v14h-10z', '#ddd')
    + '<path d="M54 84V14H180" fill="none" stroke="#c68642" stroke-width="3" stroke-dasharray="5 4"/>'
    + '<path d="M2 160H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#c68642" stroke="#111" stroke-width="3.5"/>'
    + pessoa(100, 162, PELES[4], VD, AZ, 'coque', esc=.8, braco_e=(-40, -46)))

FIG['chuveiro'] = svg('0 0 300 190', 'Chuveiro elétrico com a chave de verão e inverno e água saindo',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#dfefff" stroke="#111" stroke-width="4"/>'
    + '<path d="M150 2v26" stroke="#999" stroke-width="10"/>' + forma('M110 28h80l-8 40h-64z', '#f4f4f4')
    + forma('M172 40h28v14h-28z', '#ffd23f') + txt(214, 38, 'verão', tam=11) + txt(214, 62, 'inverno', VM, 11)
    + ''.join(f'<path d="M{122+10*i} 72l{-4+i} 70" stroke="#2d5bff" stroke-width="3" stroke-dasharray="8 6"/>' for i in range(6))
    + ''.join(f'<path d="M{80+30*i} 120q6-10 0-20q-6-10 0-20" fill="none" stroke="#bbb" stroke-width="3"/>' for i in (0, 5))
    + '<path d="M2 160H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#e8f0ff" stroke="#111" stroke-width="3.5"/>')

FIG['conta_luz'] = svg('0 0 300 190', 'Pessoa lendo a conta de luz, com o consumo em kWh destacado',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#e9fbe6" stroke="#111" stroke-width="4"/>'
    + forma('M150 30h110v130H150z', '#fff') + '<path d="M162 50h86M162 66h60M162 82h70" stroke="#bbb" stroke-width="5" stroke-linecap="round"/>'
    + forma('M160 100h90v30h-90z', AM) + txt(205, 121, '180 kWh', tam=16, anc='middle') + '<path d="M162 146h50" stroke="#bbb" stroke-width="5" stroke-linecap="round"/>'
    + '<path d="M2 166H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#c68642"/>'
    + pessoa(90, 168, PELES[2], AZ, '#555', 'curto', esc=.8, braco_d=(56, -40)))

FIG['casa_lampadas'] = svg('0 0 300 190', 'Casa vista em corte com três cômodos: duas lâmpadas acesas e uma queimada',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#dfefff" stroke="#111" stroke-width="4"/>'
    + forma('M40 60L150 14L260 60z', VM) + forma('M50 60h200v110H50z', '#fff3c4')
    + '<path d="M116 60v110M184 60v110" stroke="#111" stroke-width="3"/>'
    + ''.join(f'<path d="M{x} 60v14" stroke="#111" stroke-width="2"/><circle cx="{x}" cy="82" r="9" fill="{c}" stroke="#111" stroke-width="2.5"/>' for x, c in [(83, AM), (150, '#999'), (217, AM)])
    + ''.join(seta(x + 12 * math.cos(a), 82 + 12 * math.sin(a), x + 22 * math.cos(a), 82 + 22 * math.sin(a), '#ff9f43', 2) for x in (83, 217) for a in (0.5, 1.6, 2.6))
    + '<path d="M144 76l12 12M156 76l-12 12" stroke="#ff4f3a" stroke-width="3"/>'
    + '<path d="M2 170H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#7ccf6a"/>'
    + pessoa(150, 170, PELES[1], AZ, '#555', 'curto', esc=.55, braco_d=(16, -24)))

FIG['pilhas'] = svg('0 0 300 190', 'Controle remoto aberto com duas pilhas e uma pessoa trocando as pilhas',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#fff3c4" stroke="#111" stroke-width="4"/>'
    + forma('M160 40h56v120h-56z', '#333') + ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#999"/>' for x in (176, 200) for y in (60, 80, 100))
    + forma('M230 70h20v56h-20z', VD) + forma('M236 64h8v6h-8z', '#999') + forma('M256 70h20v56h-20z', VM) + forma('M262 64h8v6h-8z', '#999')
    + txt(240, 104, '+', '#fff', 12, anc='middle') + txt(266, 104, '+', '#fff', 12, anc='middle')
    + '<path d="M2 170H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#c68642"/>'
    + pessoa(90, 172, PELES[0], AZ, '#555', 'longo', esc=.8, braco_d=(66, -40)))

FIG['transmissao'] = svg('0 0 300 190', 'Da usina à casa: usina, torre de transmissão de alta tensão, transformador e casa',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#dfefff" stroke="#111" stroke-width="4"/>'
    + '<path d="M2 150H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#7ccf6a" stroke="#111" stroke-width="3.5"/>'
    + forma('M14 150v-54h44v54z', '#999') + forma('M24 96v-30h10v30z', '#555') + txt(36, 166, 'usina', tam=11, anc='middle')
    + '<path d="M120 150l14-96l14 96M124 120h20M128 90h12M110 64h48" fill="none" stroke="#111" stroke-width="3"/>' + txt(134, 166, 'transmissão', tam=11, anc='middle')
    + '<path d="M58 80Q90 70 112 64M156 64Q190 70 214 92" fill="none" stroke="#111" stroke-width="2"/>'
    + forma('M206 92h18v22h-18z', AM) + '<path d="M215 114v36" stroke="#8d5524" stroke-width="6"/>' + txt(215, 86, 'transformador', tam=10, anc='middle')
    + forma('M240 150v-34l22-18l22 18v34z', VM) + '<path d="M224 100Q236 104 248 112" fill="none" stroke="#111" stroke-width="2"/>' + txt(262, 166, 'casa', tam=11, anc='middle'))

# ---------- Magnetismo ----------
FIG['ima_partido'] = svg('0 0 300 190', 'Pessoa partindo um ímã ao meio: cada pedaço vira um ímã com polo norte e polo sul',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#fff3c4" stroke="#111" stroke-width="4"/>'
    + forma('M150 40h40v22h-40z', VM) + forma('M190 40h40v22h-40z', AZ) + txt(170, 56, 'N', '#fff', 14, anc='middle') + txt(210, 56, 'S', '#fff', 14, anc='middle')
    + '<path d="M190 34v34" stroke="#111" stroke-width="3" stroke-dasharray="4 3"/>'
    + forma('M140 110h26v20h-26z', VM) + forma('M166 110h26v20h-26z', AZ) + forma('M204 110h26v20h-26z', VM) + forma('M230 110h26v20h-26z', AZ)
    + ''.join(txt(x, 125, t, '#fff', 12, anc='middle') for x, t in [(153, 'N'), (179, 'S'), (217, 'N'), (243, 'S')])
    + seta(190, 74, 190, 100, PR, 3)
    + '<path d="M2 166H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#c68642"/>'
    + pessoa(80, 168, PELES[3], VD, AZ, 'crespo', esc=.8, braco_d=(64, -70)))

FIG['terra_ima'] = svg('0 0 240 200', 'A Terra como um grande ímã: o polo sul magnético fica perto do polo norte geográfico',
    '<circle cx="120" cy="100" r="62" fill="#2d5bff" stroke="#111" stroke-width="3"/><path d="M80 80q20-20 40 0t30 10" fill="#7ccf6a"/>'
    + ''.join(f'<path d="M120 40C{120+k} {40-k*.5} {120+k} {160+k*.5} 120 160" fill="none" stroke="#999" stroke-width="1.5"/><path d="M120 40C{120-k} {40-k*.5} {120-k} {160+k*.5} 120 160" fill="none" stroke="#999" stroke-width="1.5"/>' for k in (80, 110))
    + forma('M112 70h16v24h-16z', AZ) + forma('M112 94h16v24h-16z', VM) + txt(120, 88, 'S', '#fff', 11, anc='middle') + txt(120, 112, 'N', '#fff', 11, anc='middle')
    + txt(120, 26, 'norte geográfico', tam=11, anc='middle') + txt(120, 184, 'sul geográfico', tam=11, anc='middle'))

FIG['eletroima'] = svg('0 0 300 190', 'Guindaste de ferro-velho com eletroímã levantando sucata',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#dfefff" stroke="#111" stroke-width="4"/>'
    + '<path d="M2 160H298V174a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="#8d5524" stroke="#111" stroke-width="3.5"/>'
    + forma('M30 160v-110h18v110z', AM) + forma('M30 50l180-20v14l-180 20z', AM) + '<path d="M196 40v50" stroke="#111" stroke-width="3"/>'
    + forma('M170 90h52v18h-52z', '#555') + ''.join(f'<path d="M{174+8*k} 90v18" stroke="#c68642" stroke-width="3"/>' for k in range(6))
    + forma('M176 112l10 8l-6 10l12-2l8 8l4-10l10 2l-4-12z', '#999') + forma('M60 160l20-14l24 6l10 8z', '#999') + forma('M230 160l10-18l26 4l8 14z', '#999')
    + pessoa(130, 162, PELES[2], VM, AZ, 'bone', esc=.7, braco_d=(28, -30)))

FIG['alto_falante'] = svg('0 0 300 190', 'Caixa de som aberta mostrando o ímã, a bobina e o cone que vibra',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#e8f0ff" stroke="#111" stroke-width="4"/>'
    + forma('M60 50h80l40-30v150l-40-30H60z', '#ddd') + forma('M60 70h50v50H60z', VM) + txt(85, 100, 'ímã', '#fff', 12, anc='middle')
    + ''.join(f'<path d="M{112+6*k} 72v46" stroke="#c68642" stroke-width="4"/>' for k in range(4))
    + ''.join(f'<path d="M{200+18*k} 60q12 35 0 70" fill="none" stroke="{AZ}" stroke-width="3"/>' for k in range(3))
    + txt(150, 180, 'corrente na bobina + ímã = força que vibra o cone', tam=11, anc='middle'))

FIG['cano_ima'] = svg('0 0 300 190', 'Ímã caindo devagar dentro de um cano de alumínio, comparado com um ímã caindo livre',
    '<rect x="2" y="2" width="296" height="186" rx="18" fill="#fff4d6" stroke="#111" stroke-width="4"/>'
    + forma('M150 20h40v150h-40z', '#cfd8dc') + forma('M160 70h20v24h-20z', VM) + txt(170, 87, 'N', '#fff', 12, anc='middle')
    + seta(205, 70, 205, 92, VD, 3) + txt(232, 84, 'devagar', tam=12)
    + forma('M70 40h20v24H70z', VM) + txt(80, 57, 'N', '#fff', 12, anc='middle') + seta(80, 70, 80, 150, VM, 3) + txt(80, 172, 'rápido (fora)', tam=12, anc='middle')
    + txt(170, 185, 'cano de alumínio', tam=11, anc='middle'))

FIG['usina_casa'] = svg('0 0 320 170', 'Caminho da energia: usina, transformador elevador, linha de alta tensão, transformador do poste e casa',
    '<rect x="2" y="2" width="316" height="166" rx="18" fill="#e9fbe9" stroke="#111" stroke-width="4"/>'
    + forma('M14 120h50v-40h-50z', '#ddd') + forma('M22 80l10-20 10 20z', AZ) + txt(39, 138, 'usina', tam=11, anc='middle')
    + forma('M74 100h22v20H74z', AM) + txt(85, 138, '↑ tensão', tam=10, anc='middle')
    + forma('M128 120l12-80 12 80z', '#999') + forma('M218 120l12-80 12 80z', '#999') + '<path d="M96 100L140 48L230 48L262 92" fill="none" stroke="#111" stroke-width="2.5"/>'
    + txt(185, 40, 'alta tensão', tam=11, anc='middle') + forma('M254 92h16v14h-16z', AM) + txt(262, 138, '↓ tensão', tam=10, anc='middle')
    + forma('M276 120v-24l16-14 16 14v24z', VM) + '<path d="M270 100h6" stroke="#111" stroke-width="2"/>' + txt(292, 155, 'casa', tam=11, anc='middle'))
