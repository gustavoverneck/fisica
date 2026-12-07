# Gerador das figuras do slide "desenhe um cientista" (rode da raiz do repositório).
# As peças reutilizáveis do estilo estão em ferramentas/figuras.py.
# Gera as ilustrações de pessoas no estilo "Corporate Memphis adaptado ao pôster":
# cabeça pequena, membros longos e grossos com contorno preto, cores chapadas da paleta,
# rosto mínimo e formas decorativas (folhas, bolinhas, blobs) ao fundo.
K='#111'
def membro(d,cor,lg=13):
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{lg+7}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{cor}" stroke-width="{lg}" stroke-linecap="round" stroke-linejoin="round"/>'
def forma(d,cor): return f'<path d="{d}" fill="{cor}" stroke="{K}" stroke-width="3.5" stroke-linejoin="round"/>'
def cab(x,y,r,pele,cabelo=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{pele}" stroke="{K}" stroke-width="3.5"/>'+cabelo
def folha(x,y,rot,cor='#7ccf6a',esc=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({esc})"><path d="M0 0 C14 -30 40 -30 46 -46 C40 -10 26 4 0 0z" fill="{cor}" stroke="{K}" stroke-width="3"/><path d="M0 0 L34 -32" stroke="{K}" stroke-width="2.5"/></g>'
def bolinhas(pts,cor='#111'): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{cor}"/>' for x,y,r in pts)

def estereotipo():
    c=['<rect x="4" y="4" width="252" height="252" rx="18" fill="#eef4ff" stroke="#111" stroke-width="4"/>',
       '<path d="M190 236c10-40 50-50 62-30v50h-62z" fill="#ffd23f" stroke="#111" stroke-width="3.5"/>',
       bolinhas([(30,30,4),(46,24,3),(220,40,4),(232,56,3)]),
       # bancada e vidrarias
       forma('M150 176h96v18h-96z','#c9b79c'),
       forma('M168 176v-34h14v34z','#bfe3ff'),forma('M208 176l-12-26h24z','#bfe3ff'),forma('M212 132v18h-8v-18z','#bfe3ff'),
       '<path d="M168 160h14" stroke="#11a36a" stroke-width="7"/><path d="M200 168h16" stroke="#ff4f3a" stroke-width="6"/>',
       # pernas
       membro('M92 176 L84 236 L66 240','#555',14), membro('M118 176 L126 236 L146 240','#555',14),
       # jaleco (tronco grande)
       forma('M70 186 C66 130 82 100 106 98 C132 98 148 128 144 186 Z','#ffffff'),
       '<path d="M106 104 L104 186" stroke="#111" stroke-width="3"/>',
       # braços longos
       membro('M80 116 C60 140 60 166 74 178','#ffffff',13),
       membro('M134 116 C156 124 166 140 170 128','#ffffff',13),
       forma('M162 106 l14 4 -8 30 -14 -4z','#bfe3ff'),'<path d="M158 128l12 3" stroke="#ff4f3a" stroke-width="6"/>',
       # cabeça pequena + cabelo branco espetado
       forma('M84 78 l-10 -10 12 2 -4 -14 12 8 4 -14 8 12 10 -12 2 14 12 -6 -4 14 12 2 -12 8z','#e9e9e9'),
       cab(106,82,18,'#f1c27d'),
       '<circle cx="99" cy="82" r="5" fill="#fff" stroke="#111" stroke-width="2.5"/><circle cx="113" cy="82" r="5" fill="#fff" stroke="#111" stroke-width="2.5"/>']
    return '<svg xmlns="http://www.w3.org/2000/svg" class="illus" viewBox="0 0 260 260" role="img" aria-label="O estereótipo: um homem de jaleco e cabelo espetado, sozinho num laboratório, segurando um tubo de ensaio">'+''.join(c)+'</svg>'

def realidade():
    c=[]
    # 1. campo
    c+=['<rect x="4" y="4" width="262" height="146" rx="16" fill="#dff5d8" stroke="#111" stroke-width="4"/>',
        '<path d="M4 120c50-24 110-6 160-16s70 6 102 2v30a16 16 0 0 1-16 16H20a16 16 0 0 1-16-16z" fill="#7ccf6a" stroke="#111" stroke-width="3.5"/>',
        folha(200,118,-10,'#11a36a',1.1),folha(214,122,-40,'#7ccf6a',.9),bolinhas([(30,24,3.5),(44,34,2.5),(240,24,3.5)]),
        membro('M92 112 L70 140','#2d5bff',13),membro('M104 112 L128 140','#2d5bff',13),
        forma('M74 116 C70 76 82 58 98 58 C116 58 126 80 122 116Z','#ffd23f'),
        membro('M82 70 C62 84 70 104 80 108','#8d5524',11),
        membro('M116 70 C136 70 146 84 150 74','#8d5524',11),
        forma('M144 50 l26 6 -6 30 -26 -6z','#fff'),'<path d="M146 62l16 4M144 70l16 4" stroke="#111" stroke-width="2.5"/>',
        cab(98,44,13,'#8d5524'),'<circle cx="86" cy="34" r="9" fill="#111"/><circle cx="98" cy="28" r="10" fill="#111"/><circle cx="110" cy="34" r="9" fill="#111"/>']
    # 2. laboratório de laser
    c+=['<rect x="274" y="4" width="262" height="146" rx="16" fill="#1b1f3b" stroke="#111" stroke-width="4"/>',
        bolinhas([(300,24,2.5),(330,40,2),(520,30,2.5)],'#fff'),
        forma('M286 108h160v14h-160z','#999'),forma('M296 90h34v18h-34z','#555'),
        '<path d="M330 98h60l30-18" stroke="#ff4f3a" stroke-width="4" fill="none"/>',forma('M388 86h8v22h-8z','#bfe3ff'),forma('M418 66h10v42h-10z','#ffd23f'),
        membro('M474 112 L462 142','#ffd23f',13),membro('M490 112 L506 142','#ffd23f',13),
        forma('M458 116 C454 78 466 60 482 60 C500 60 510 82 506 116Z','#2d5bff'),
        '<path d="M470 66q12 14 24 0" fill="none" stroke="#ddd" stroke-width="3"/>',
        membro('M462 74 C440 80 430 90 420 84','#5a3825',11),
        cab(482,46,13,'#5a3825'),forma('M468 42 q2-16 16-16 q14 0 16 14z','#fff'),'<path d="M494 38h18" stroke="#111" stroke-width="5" stroke-linecap="round"/>',
        '<path d="M472 48h8M486 48h8" stroke="#111" stroke-width="4"/>']
    # 3. telescópio
    c+=['<rect x="4" y="158" width="262" height="138" rx="16" fill="#2d3561" stroke="#111" stroke-width="4"/>',
        bolinhas([(30,180,2.5),(90,172,2),(150,186,2.5),(240,176,2),(210,200,2)],'#fff'),
        '<circle cx="226" cy="190" r="12" fill="#ffd23f" stroke="#111" stroke-width="3"/>',
        '<path d="M150 270l36-56M150 270l-14 24M150 270l24 24" stroke="#ddd" stroke-width="4" fill="none"/>',
        forma('M156 214l58-42 12 16-58 42z','#fff'),
        membro('M74 262 L60 290','#11a36a',13),membro('M88 262 L104 290','#11a36a',13),
        forma('M60 266 C56 228 66 212 82 212 C98 212 108 230 104 266Z','#ff4f3a'),
        membro('M98 224 C120 220 140 214 162 212','#c68642',11),
        cab(82,196,13,'#c68642'),forma('M68 200 q-2-22 14-24 q16 2 14 24 q-4 10 -14 10 q-10 0 -14 -10z','#11a36a'),
        cab(82,198,9,'#c68642')]
    # 4. equipe com dados
    c+=['<rect x="274" y="158" width="262" height="138" rx="16" fill="#fff2b8" stroke="#111" stroke-width="4"/>',
        folha(512,284,-60,'#7ccf6a',.8),bolinhas([(296,176,3),(310,184,2)]),
        forma('M366 180h88v58h-88z','#fff'),'<path d="M376 226l18-14 14 8 16-22 20-6" fill="none" stroke="#2d5bff" stroke-width="3.5"/>',
        forma('M404 238h12v14h-12z','#999'),
        membro('M310 262 L300 290','#555',12),membro('M322 262 L332 290','#555',12),
        forma('M296 266 C292 230 302 214 316 214 C332 214 340 232 336 266Z','#9fd4ff'),
        membro('M330 226 C350 226 360 214 368 204','#f1c27d',10),
        cab(316,198,12,'#f1c27d'),forma('M302 198 q0-18 14-18 q14 0 14 18 q-4-8-14-8 q-10 0-14 8z','#8a5a2b'),'<path d="M303 200v22M329 200v20" stroke="#8a5a2b" stroke-width="5"/>',
        membro('M494 262 L486 290','#2d5bff',12),membro('M506 262 L516 290','#2d5bff',12),
        forma('M480 266 C476 230 486 214 500 214 C516 214 524 232 520 266Z','#ffb3a8'),
        membro('M484 226 C466 230 460 222 452 212','#8d5524',10),
        cab(500,198,12,'#8d5524'),forma('M488 192 q4-14 12-14 q12 0 14 14 q-6-6-14-6 q-8 0-12 6z','#111')]
    return '<svg xmlns="http://www.w3.org/2000/svg" class="illus" viewBox="0 0 540 300" role="img" aria-label="Quatro cenas de ciência: pesquisadora em campo, jovem de boné num laboratório de laser, astrônoma com telescópio e equipe analisando dados">'+''.join(c)+'</svg>'

open('assets/img/ilustracoes/cientista-estereotipo.svg','w').write(estereotipo())
open('assets/img/ilustracoes/cientistas-realidade.svg','w').write(realidade())
