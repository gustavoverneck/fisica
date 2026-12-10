/* derivacao.js — páginas do ensino superior: fórmulas (KaTeX local) e figuras interativas.

   Figuras: na fonte .md, um bloco ":::figura <nome> Título" vira <figure data-fig="<nome>">;
   aqui, FIGURAS[<nome>](área) desenha o SVG dentro de .fig-area. Cada figura funciona com
   mouse, toque e teclado, e tem um estado inicial que serve também para o livro em PDF. */
(function(){
  const NS = 'http://www.w3.org/2000/svg';
  const num = (x, c = 2) => x.toFixed(c).replace('-', '−').replace('.', ',');
  function el(tag, at, pai){ const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); if (pai) pai.appendChild(e); return e; }
  function txt(pai, x, y, t, at){ const e = el('text', Object.assign({x, y}, at || {}), pai); e.textContent = t; return e; }
  function seta(pai, cor, id){
    const d = el('defs', {}, pai), m = el('marker', {id, viewBox: '0 0 10 10', refX: 8.5, refY: 5, markerWidth: 6, markerHeight: 6, orient: 'auto-start-reverse'}, d);
    el('path', {d: 'M0 0L10 5L0 10z', fill: cor}, m); return `url(#${id})`;
  }


  /* controles deslizantes padronizados: defs = [{id, rotulo, min, max, passo, valor, fmt}] */
  function controles(area, defs, aoMudar){
    const ctr = document.createElement('div'); ctr.className = 'fig-ctr'; area.appendChild(ctr);
    const v = {};
    defs.forEach(d => {
      const l = document.createElement('label');
      l.innerHTML = `<span class="fig-rot">${d.rotulo}</span><input type="range" min="${d.min}" max="${d.max}" step="${d.passo || 1}" value="${d.valor}"><output></output>`;
      ctr.appendChild(l); v[d.id] = d.valor;
      const inp = l.querySelector('input'), o = l.querySelector('output');
      const fmt = () => { o.textContent = String(d.fmt ? d.fmt(v[d.id]) : num(v[d.id], 0)).replace('-', '−'); };
      inp.addEventListener('input', () => { v[d.id] = +inp.value; fmt(); aoMudar(); });
      d.set = x => { v[d.id] = x; inp.value = x; fmt(); };
      fmt();
    });
    const out = document.createElement('div'); out.className = 'fig-leitura'; out.setAttribute('aria-live', 'polite'); ctr.appendChild(out);
    return {v, out, defs};
  }
  /* eixos de um gráfico: caixa {x0, y0, x1, y1} em pixels; escala {xmin, xmax, ymin, ymax} */
  function grafico(svg, cx, es, rx, ry, tx, ty){
    const X = x => cx.x0 + (x - es.xmin) / (es.xmax - es.xmin) * (cx.x1 - cx.x0);
    const Y = y => cx.y1 - (y - es.ymin) / (es.ymax - es.ymin) * (cx.y1 - cx.y0);
    const g = el('g', {class: 'fig-eixos'}, svg);
    (tx || []).forEach(t => { el('line', {x1: X(t), y1: cx.y0, x2: X(t), y2: cx.y1, class: 'fig-grade'}, g); txt(g, X(t), Math.min(cx.y1, Y(Math.max(es.ymin, 0))) + 15, num(t, t % 1 ? 1 : 0), {'text-anchor': 'middle', class: 'fig-t fig-num'}); });
    (ty || []).forEach(t => { el('line', {x1: cx.x0, y1: Y(t), x2: cx.x1, y2: Y(t), class: 'fig-grade'}, g); txt(g, cx.x0 - 5, Y(t) + 4, num(t, t % 1 ? 1 : 0), {'text-anchor': 'end', class: 'fig-t fig-num'}); });
    const sx = seta(svg, '#111', 'ex' + (++FIGURAS._n)), y0 = Y(Math.max(es.ymin, 0));
    el('line', {x1: cx.x0, y1: y0, x2: cx.x1 + 8, y2: y0, stroke: '#111', 'stroke-width': 2, 'marker-end': sx}, g);
    el('line', {x1: cx.x0, y1: cx.y1, x2: cx.x0, y2: cx.y0 - 8, stroke: '#111', 'stroke-width': 2, 'marker-end': sx}, g);
    txt(g, cx.x1 + 6, y0 - 8, rx, {'text-anchor': 'end', class: 'fig-t'});
    txt(g, cx.x0 + 8, cx.y0 - 2, ry, {class: 'fig-t'});
    return {X, Y};
  }
  function arrasta(svg, alvo, W, mover){
    let ok = false;
    const ponto = e => { const r = svg.getBoundingClientRect(), k = W / r.width; return {x: (e.clientX - r.left) * k, y: (e.clientY - r.top) * k}; };
    alvo.addEventListener('pointerdown', e => { ok = true; alvo.setPointerCapture(e.pointerId); e.preventDefault(); });
    alvo.addEventListener('pointermove', e => { if (ok) mover(ponto(e)); });
    alvo.addEventListener('pointerup', () => { ok = false; });
  }
  const linha = (pai, a, b, at) => el('line', Object.assign({x1: a.x, y1: a.y, x2: b.x, y2: b.y}, at), pai);
  const pos = (e, p) => { e.setAttribute('x1', p[0].x); e.setAttribute('y1', p[0].y); e.setAttribute('x2', p[1].x); e.setAttribute('y2', p[1].y); };

  const FIGURAS = {
    _n: 0,

    /* Triângulo de A, B e A − B: lei dos cossenos e componentes dão o mesmo comprimento */
    triangulo(area){
      const W = 360, H = 220, O = {x: 70, y: 180}, U = 44, A = 5, B = 3.5;
      const svg = el('svg', {viewBox: `0 0 ${W} ${H}`, class: 'fig-svg', role: 'img', 'aria-label': 'Triângulo formado pelos vetores A, B e A menos B'}, area);
      const n = ++FIGURAS._n, sA = seta(svg, '#2d5bff', 'tA' + n), sB = seta(svg, '#ff4f3a', 'tB' + n), sD = seta(svg, '#11a36a', 'tD' + n);
      const tA = {x: O.x + A * U, y: O.y};
      const fundo = el('path', {fill: '#ffcc00', 'fill-opacity': .18, stroke: 'none'}, svg);
      linha(svg, O, tA, {stroke: '#2d5bff', 'stroke-width': 4, 'marker-end': sA});
      txt(svg, O.x + A * U / 2, O.y + 22, 'A', {class: 'fig-t fig-a', 'text-anchor': 'middle'});
      const vB = el('line', {stroke: '#ff4f3a', 'stroke-width': 4, 'marker-end': sB}, svg), lB = txt(svg, 0, 0, 'B', {class: 'fig-t fig-b', 'text-anchor': 'middle'});
      const vD = el('line', {stroke: '#11a36a', 'stroke-width': 4, 'marker-end': sD}, svg), lD = txt(svg, 0, 0, 'A − B', {class: 'fig-t fig-d', 'text-anchor': 'middle'});
      const arco = el('path', {fill: 'none', stroke: '#111', 'stroke-width': 1.5}, svg), lT = txt(svg, 0, 0, 'θ', {class: 'fig-t', 'text-anchor': 'middle'});
      el('circle', {cx: O.x, cy: O.y, r: 3.5, fill: '#111'}, svg);
      const alca = el('circle', {r: 13, class: 'fig-alca', fill: '#ff4f3a', 'fill-opacity': .18, stroke: '#ff4f3a', 'stroke-width': 2, tabindex: 0, 'aria-label': 'Ponta de B: arraste ou use as setas'}, svg);
      const c = controles(area, [{id: 'th', rotulo: 'Ângulo θ', min: 10, max: 170, valor: 60, fmt: x => `${x}°`}], desenha);
      function desenha(){
        const r = c.v.th * Math.PI / 180, T = {x: O.x + B * U * Math.cos(r), y: O.y - B * U * Math.sin(r)};
        pos(vB, [O, T]); alca.setAttribute('cx', T.x); alca.setAttribute('cy', T.y);
        lB.setAttribute('x', (O.x + T.x) / 2 - 14 * Math.sin(r)); lB.setAttribute('y', (O.y + T.y) / 2 - 10 * Math.cos(r) + 4);
        pos(vD, [T, tA]); lD.setAttribute('x', (T.x + tA.x) / 2 + 26); lD.setAttribute('y', (T.y + tA.y) / 2 - 6);
        fundo.setAttribute('d', `M${O.x} ${O.y}L${tA.x} ${tA.y}L${T.x} ${T.y}Z`);
        arco.setAttribute('d', `M${O.x + 24} ${O.y}A24 24 0 0 0 ${O.x + 24 * Math.cos(r)} ${O.y - 24 * Math.sin(r)}`);
        lT.setAttribute('x', O.x + 36 * Math.cos(r / 2)); lT.setAttribute('y', O.y - 36 * Math.sin(r / 2) + 5);
        const bx = B * Math.cos(r), by = B * Math.sin(r), cos = A * A + B * B - 2 * A * B * Math.cos(r), comp = (A - bx) ** 2 + by ** 2;
        c.out.innerHTML = `<span>A = (5; 0) · B = (${num(bx)}; ${num(by)})</span>`
          + `<span>lei dos cossenos: 25 + 12,25 − 2·5·3,5·cos θ = <b>${num(cos)}</b></span>`
          + `<span>componentes: (5 − ${num(bx).replace('−', '(−') + (bx < 0 ? ')' : '')})² + ${num(by)}² = <b>${num(comp)}</b></span>`
          + `<span class="fig-sinal">os dois caminhos dão o mesmo |A − B|² (passos 2 a 5)</span>`;
      }
      arrasta(svg, alca, W, p => { const a = Math.atan2(O.y - p.y, p.x - O.x) * 180 / Math.PI; c.defs[0].set(Math.round(Math.min(170, Math.max(10, a)))); desenha(); });
      alca.addEventListener('keydown', e => { const d = {ArrowLeft: 5, ArrowUp: 5, ArrowRight: -5, ArrowDown: -5}[e.key]; if (d === undefined) return; c.defs[0].set(Math.min(170, Math.max(10, c.v.th + d))); desenha(); e.preventDefault(); });
      desenha();
    },

    /* Paralelogramo de A e B: área = A B sen θ; sentido de A × B pela regra da mão direita */
    paralelogramo(area){
      const W = 430, H = 250, O = {x: 110, y: 128}, U = 34, A = 4, B = 2.8;
      const svg = el('svg', {viewBox: `0 0 ${W} ${H}`, class: 'fig-svg', role: 'img', 'aria-label': 'Paralelogramo formado por A e B e o sentido de A vetorial B'}, area);
      const n = ++FIGURAS._n, sA = seta(svg, '#2d5bff', 'pA' + n), sB = seta(svg, '#ff4f3a', 'pB' + n), sG = seta(svg, '#111', 'pG' + n);
      const tA = {x: O.x + A * U, y: O.y};
      el('line', {x1: 8, y1: O.y, x2: 340, y2: O.y, stroke: '#b9ae92', 'stroke-width': 1.5, 'stroke-dasharray': '5 5'}, svg);
      const par = el('path', {fill: '#7c4dff', 'fill-opacity': .16, stroke: '#7c4dff', 'stroke-width': 1.5, 'stroke-dasharray': '5 4'}, svg);
      const alt = el('line', {stroke: '#111', 'stroke-width': 1.5, 'stroke-dasharray': '4 4'}, svg), lH = txt(svg, 0, 0, 'B sen θ', {class: 'fig-t fig-num'});
      const reto = el('path', {fill: 'none', stroke: '#111', 'stroke-width': 1.2}, svg);
      linha(svg, O, tA, {stroke: '#2d5bff', 'stroke-width': 4, 'marker-end': sA}); txt(svg, tA.x - 6, O.y + 22, 'A', {class: 'fig-t fig-a'});
      const vB = el('line', {stroke: '#ff4f3a', 'stroke-width': 4, 'marker-end': sB}, svg), lB = txt(svg, 0, 0, 'B', {class: 'fig-t fig-b', 'text-anchor': 'middle'});
      const giro = el('path', {fill: 'none', stroke: '#111', 'stroke-width': 2, 'marker-end': sG}, svg);
      const lArea = txt(svg, 0, 0, 'área', {class: 'fig-t fig-roxo', 'text-anchor': 'middle'});
      el('circle', {cx: O.x, cy: O.y, r: 3.5, fill: '#111'}, svg);
      const simb = el('g', {}, svg), SX = 374, SY = 60;
      el('circle', {cx: SX, cy: SY, r: 18, fill: '#fff', stroke: '#111', 'stroke-width': 3}, simb);
      const ponto = el('circle', {cx: SX, cy: SY, r: 5, fill: '#111'}, simb), xis = el('path', {d: `M${SX - 10} ${SY - 10}L${SX + 10} ${SY + 10}M${SX + 10} ${SY - 10}L${SX - 10} ${SY + 10}`, stroke: '#111', 'stroke-width': 3}, simb);
      const lS = txt(svg, SX, SY + 36, '', {class: 'fig-t fig-num', 'text-anchor': 'middle'}), lS2 = txt(svg, SX, SY + 50, 'A × B', {class: 'fig-t fig-num', 'text-anchor': 'middle'});
      const alca = el('circle', {r: 13, class: 'fig-alca', fill: '#ff4f3a', 'fill-opacity': .18, stroke: '#ff4f3a', 'stroke-width': 2, tabindex: 0, 'aria-label': 'Ponta de B: arraste ou use as setas'}, svg);
      const c = controles(area, [{id: 'f', rotulo: 'Ângulo de A para B', min: -170, max: 170, valor: 55, fmt: x => `${x}°`}], desenha);
      function desenha(){
        const f = c.v.f, r = f * Math.PI / 180, T = {x: O.x + B * U * Math.cos(r), y: O.y - B * U * Math.sin(r)}, Q = {x: T.x + A * U, y: T.y};
        pos(vB, [O, T]); alca.setAttribute('cx', T.x); alca.setAttribute('cy', T.y);
        lB.setAttribute('x', T.x - 14); lB.setAttribute('y', T.y + (f >= 0 ? -6 : 18));
        par.setAttribute('d', `M${O.x} ${O.y}L${tA.x} ${tA.y}L${Q.x} ${Q.y}L${T.x} ${T.y}Z`);
        const F = {x: T.x, y: O.y}; pos(alt, [T, F]);
        const esq = T.x < O.x; lH.setAttribute('text-anchor', esq ? 'end' : 'start'); lH.setAttribute('x', T.x + (esq ? -6 : 6)); lH.setAttribute('y', (T.y + O.y) / 2 + 4);
        const q = 8, sy = f >= 0 ? -1 : 1, sx = T.x > O.x ? -1 : 1;
        reto.setAttribute('d', Math.abs(Math.abs(f) - 90) > 3 || true ? `M${F.x + sx * q} ${F.y}V${F.y + sy * q}H${F.x}` : '');
        lArea.setAttribute('x', (tA.x + Q.x) / 2 - 22); lArea.setAttribute('y', (O.y * 2 + Q.y) / 3 + 5);
        const rr = 30, fim = r * 0.92;
        giro.setAttribute('d', `M${O.x + rr} ${O.y}A${rr} ${rr} 0 0 ${f >= 0 ? 0 : 1} ${O.x + rr * Math.cos(fim)} ${O.y - rr * Math.sin(fim)}`);
        const fora = f > 0;
        ponto.style.display = fora ? '' : 'none'; xis.style.display = fora ? 'none' : '';
        lS.textContent = fora ? 'saindo da tela' : 'entrando na tela';
        const th = Math.abs(f), ar = A * B * Math.sin(th * Math.PI / 180);
        c.out.innerHTML = `<span>θ = <b>${String(th).padStart(3, ' ')}°</b></span><span>área = A B sen θ = 4 × 2,8 × sen ${th}° = <b>${num(ar)}</b></span>`
          + `<span class="fig-sinal">giro de A para B ${fora ? 'anti-horário: A × B sai da tela (+k̂)' : 'horário: A × B entra na tela (−k̂)'}</span>`;
      }
      arrasta(svg, alca, W, p => { const a = Math.atan2(O.y - p.y, p.x - O.x) * 180 / Math.PI; let v = Math.round(a); if (Math.abs(v) < 5) v = v < 0 ? -5 : 5; c.defs[0].set(Math.max(-170, Math.min(170, v))); desenha(); });
      alca.addEventListener('keydown', e => { const d = {ArrowLeft: 5, ArrowUp: 5, ArrowRight: -5, ArrowDown: -5}[e.key]; if (d === undefined) return; c.defs[0].set(Math.max(-170, Math.min(170, c.v.f + d))); desenha(); e.preventDefault(); });
      desenha();
    },

    /* Área sob v × t no MUV: retângulo v0 t + triângulo a t²/2 */
    'muv-area'(area){
      const W = 360, H = 240, cx = {x0: 46, y0: 18, x1: 330, y1: 205}, es = {xmin: 0, xmax: 6, ymin: -10, ymax: 30};
      const svg = el('svg', {viewBox: `0 0 ${W} ${H}`, class: 'fig-svg', role: 'img', 'aria-label': 'Gráfico velocidade por tempo; a área sob a reta é o deslocamento'}, area);
      const {X, Y} = grafico(svg, cx, es, 't (s)', 'v (m/s)', [1, 2, 3, 4, 5, 6], [-10, 0, 10, 20, 30]);
      const ret = el('path', {fill: '#2d5bff', 'fill-opacity': .22}, svg), tri = el('path', {fill: '#ff8a1f', 'fill-opacity': .35}, svg);
      const nc = 'cm' + (++FIGURAS._n), cp = el('clipPath', {id: nc}, el('defs', {}, svg)); el('rect', {x: cx.x0, y: cx.y0, width: cx.x1 - cx.x0, height: cx.y1 - cx.y0}, cp);
      const reta = el('line', {stroke: '#ff4f3a', 'stroke-width': 3.5, 'clip-path': `url(#${nc})`}, svg), corte = el('line', {stroke: '#111', 'stroke-width': 1.5, 'stroke-dasharray': '4 4'}, svg);
      const lR = txt(svg, 0, 0, 'v₀ t', {class: 'fig-t fig-a', 'text-anchor': 'middle'}), lT = txt(svg, 0, 0, '½ a t²', {class: 'fig-t fig-laranja', 'text-anchor': 'middle'});
      const pt = el('circle', {r: 5, fill: '#ff4f3a', stroke: '#111', 'stroke-width': 1.5}, svg);
      const c = controles(area, [
        {id: 'v0', rotulo: 'v₀ (m/s)', min: 0, max: 12, valor: 4},
        {id: 'a', rotulo: 'a (m/s²)', min: -4, max: 4, passo: 0.5, valor: 2, fmt: x => num(x, 1)},
        {id: 't', rotulo: 't (s)', min: 0.5, max: 6, passo: 0.5, valor: 4, fmt: x => num(x, 1)}], desenha);
      function desenha(){
        const {v0, a, t} = c.v, v = v0 + a * t, z = Y(0);
        ret.setAttribute('d', `M${X(0)} ${z}V${Y(v0)}H${X(t)}V${z}Z`);
        tri.setAttribute('d', `M${X(0)} ${Y(v0)}L${X(t)} ${Y(v)}L${X(t)} ${Y(v0)}Z`);
        pos(reta, [{x: X(0), y: Y(v0)}, {x: X(6), y: Y(v0 + a * 6)}]);
        pos(corte, [{x: X(t), y: z}, {x: X(t), y: Y(v)}]); pt.setAttribute('cx', X(t)); pt.setAttribute('cy', Y(v));
        lR.setAttribute('x', X(t / 2)); lR.setAttribute('y', (z + Y(v0)) / 2 + 5); lR.style.display = v0 * t > 2 ? '' : 'none';
        lT.setAttribute('x', X(t * 2 / 3)); lT.setAttribute('y', (Y(v0) * 2 + Y(v)) / 3 + 5); lT.style.display = Math.abs(a) * t * t > 8 ? '' : 'none';
        const r1 = v0 * t, r2 = a * t * t / 2;
        c.out.innerHTML = `<span>v = v₀ + a t = <b>${num(v, 1)} m/s</b></span>`
          + `<span>retângulo v₀ t = <b>${num(r1, 1)} m</b></span><span>triângulo ½ a t² = <b>${num(r2, 1)} m</b></span>`
          + `<span class="fig-sinal">Δx = área total = ${num(r1 + r2, 1)} m${v < 0 ? ' (a parte abaixo do eixo conta negativa)' : ''}</span>`;
      }
      desenha();
    },

    /* v² contra Δx numa frenagem: reta de inclinação 2a */
    frenagem(area){
      const W = 360, H = 230, cx = {x0: 56, y0: 22, x1: 330, y1: 195}, es = {xmin: 0, xmax: 200, ymin: 0, ymax: 2000};
      const svg = el('svg', {viewBox: `0 0 ${W} ${H}`, class: 'fig-svg', role: 'img', 'aria-label': 'Gráfico do quadrado da velocidade contra o deslocamento numa frenagem'}, area);
      const {X, Y} = grafico(svg, cx, es, 'Δx (m)', 'v² (m²/s²)', [40, 80, 120, 160, 200], [500, 1000, 1500, 2000]);
      const nc = 'cf' + (++FIGURAS._n), cp = el('clipPath', {id: nc}, el('defs', {}, svg)); el('rect', {x: cx.x0, y: cx.y0, width: cx.x1 - cx.x0, height: cx.y1 - cx.y0}, cp);
      const reta = el('line', {stroke: '#ff4f3a', 'stroke-width': 3.5}, svg), dobro = el('line', {stroke: '#ff4f3a', 'stroke-width': 2, 'stroke-dasharray': '6 5', 'stroke-opacity': .6, 'clip-path': `url(#${nc})`}, svg);
      const marca = el('circle', {r: 6, fill: '#ffcc00', stroke: '#111', 'stroke-width': 2}, svg), lD = txt(svg, 0, 0, '', {class: 'fig-t'});
      const lDob = txt(svg, 0, 0, 'com 2v₀', {class: 'fig-t fig-num', 'text-anchor': 'end'});
      const c = controles(area, [
        {id: 'v0', rotulo: 'v₀ (m/s)', min: 6, max: 22, valor: 20},
        {id: 'a', rotulo: 'freio |a| (m/s²)', min: 3, max: 9, passo: 0.5, valor: 5, fmt: x => num(x, 1)}], desenha);
      function desenha(){
        const {v0, a} = c.v, d = v0 * v0 / (2 * a), d2 = 4 * d;
        pos(reta, [{x: X(0), y: Y(v0 * v0)}, {x: X(d), y: Y(0)}]);
        const v2 = 4 * v0 * v0;
        pos(dobro, [{x: X(0), y: Y(v2)}, {x: X(d2), y: Y(0)}]); lDob.setAttribute('x', X(0) + 64); lDob.setAttribute('y', Y(v2) - 6);
        marca.setAttribute('cx', X(d)); marca.setAttribute('cy', Y(0)); lD.setAttribute('x', X(d) + 8); lD.setAttribute('y', Y(0) - 12); lD.textContent = `para em ${num(d, 1)} m`;
        c.out.innerHTML = `<span>Δx = v₀² / (2|a|) = ${v0}² / (2 × ${num(a, 1)}) = <b>${num(d, 1)} m</b></span>`
          + `<span>inclinação da reta: 2a = <b>${num(-2 * a, 0)} m/s²</b></span>`
          + `<span class="fig-sinal">com o dobro da velocidade, a distância fica 4 vezes maior: ${num(d2, 0)} m</span>`;
      }
      desenha();
    },

    /* Forças no pêndulo: peso decomposto ao longo do fio e ao longo do arco */
    'pendulo-forcas'(area){
      const W = 400, H = 280, P0 = {x: 200, y: 24}, L = 165;
      const svg = el('svg', {viewBox: `0 0 ${W} ${H}`, class: 'fig-svg', role: 'img', 'aria-label': 'Pêndulo com o peso decomposto em componentes tangente e ao longo do fio'}, area);
      const n = ++FIGURAS._n, sP = seta(svg, '#111', 'fP' + n), sT = seta(svg, '#d6338a', 'fT' + n), sR = seta(svg, '#11a36a', 'fR' + n), sC = seta(svg, '#2d5bff', 'fC' + n);
      el('line', {x1: P0.x - 60, y1: P0.y, x2: P0.x + 60, y2: P0.y, stroke: '#111', 'stroke-width': 4}, svg);
      linha(svg, P0, {x: P0.x, y: P0.y + L + 30}, {stroke: '#b9ae92', 'stroke-width': 1.5, 'stroke-dasharray': '5 5'});
      const arcoS = el('path', {fill: 'none', stroke: '#ffcc00', 'stroke-width': 6, 'stroke-linecap': 'round'}, svg), lS = txt(svg, 0, 0, 's = Lθ', {class: 'fig-t fig-num', 'text-anchor': 'middle'});
      const fio = el('line', {stroke: '#111', 'stroke-width': 2}, svg), lL = txt(svg, 0, 0, 'L', {class: 'fig-t', 'text-anchor': 'middle'});
      const ang = el('path', {fill: 'none', stroke: '#111', 'stroke-width': 1.5}, svg), lT = txt(svg, 0, 0, 'θ', {class: 'fig-t', 'text-anchor': 'middle'});
      const peso = el('line', {stroke: '#111', 'stroke-width': 3.5, 'marker-end': sP}, svg), lP = txt(svg, 0, 0, 'mg', {class: 'fig-t'});
      const tan = el('line', {stroke: '#11a36a', 'stroke-width': 3.5, 'marker-end': sR}, svg), lTa = txt(svg, 0, 0, 'mg sen θ', {class: 'fig-t fig-verde'});
      const rad = el('line', {stroke: '#2d5bff', 'stroke-width': 3, 'stroke-dasharray': '6 4', 'marker-end': sC}, svg);
      const tra = el('line', {stroke: '#d6338a', 'stroke-width': 3.5, 'marker-end': sT}, svg), lTr = txt(svg, 0, 0, 'T', {class: 'fig-t fig-rosa'});
      const ret1 = el('line', {stroke: '#111', 'stroke-width': 1, 'stroke-dasharray': '2 3'}, svg), ret2 = el('line', {stroke: '#111', 'stroke-width': 1, 'stroke-dasharray': '2 3'}, svg);
      const bola = el('circle', {r: 13, fill: '#ffcc00', stroke: '#111', 'stroke-width': 3}, svg);
      const c = controles(area, [{id: 'th', rotulo: 'Ângulo θ', min: -60, max: 60, valor: 30, fmt: x => `${x}°`}], desenha);
      function desenha(){
        const th = c.v.th, r = th * Math.PI / 180, s = Math.sin(r), co = Math.cos(r);
        const Bo = {x: P0.x + L * s, y: P0.y + L * co}, G = 70;
        pos(fio, [P0, Bo]); bola.setAttribute('cx', Bo.x); bola.setAttribute('cy', Bo.y);
        lL.setAttribute('x', (P0.x + Bo.x) / 2 + (th >= 0 ? -12 : 12)); lL.setAttribute('y', (P0.y + Bo.y) / 2);
        arcoS.setAttribute('d', Math.abs(th) > 1 ? `M${P0.x} ${P0.y + L}A${L} ${L} 0 0 ${th > 0 ? 0 : 1} ${Bo.x} ${Bo.y}` : '');
        const rm = r / 2; lS.setAttribute('x', P0.x + (L + 26) * Math.sin(rm)); lS.setAttribute('y', P0.y + (L + 26) * Math.cos(rm) + 4);
        ang.setAttribute('d', Math.abs(th) > 1 ? `M${P0.x} ${P0.y + 36}A36 36 0 0 ${th > 0 ? 0 : 1} ${P0.x + 36 * s} ${P0.y + 36 * co}` : '');
        lT.setAttribute('x', P0.x + 50 * Math.sin(rm)); lT.setAttribute('y', P0.y + 50 * Math.cos(rm) + 5);
        const Pf = {x: Bo.x, y: Bo.y + G}; pos(peso, [Bo, Pf]); lP.setAttribute('x', Bo.x + (th >= 0 ? 8 : -36)); lP.setAttribute('y', Bo.y + G + 4);
        const rv = {x: s, y: co}, tv = {x: -co, y: s};            /* direção do fio (para fora) e tangente (para o meio quando θ>0) */
        const Ct = {x: Bo.x + tv.x * G * s, y: Bo.y + tv.y * G * s}, Cr = {x: Bo.x + rv.x * G * co, y: Bo.y + rv.y * G * co};
        pos(tan, [Bo, Ct]); pos(rad, [Bo, Cr]); pos(ret1, [Ct, Pf]); pos(ret2, [Cr, Pf]);
        tan.style.display = lTa.style.display = Math.abs(th) > 2 ? '' : 'none';
        lTa.setAttribute('x', Ct.x + (th > 0 ? -70 : 6)); lTa.setAttribute('y', Ct.y - 6);
        const Tt = {x: Bo.x - rv.x * G * co, y: Bo.y - rv.y * G * co}; pos(tra, [Bo, Tt]); lTr.setAttribute('x', Tt.x + (th > 0 ? 8 : -14)); lTr.setAttribute('y', Tt.y + 4);
        const rad_ = Math.abs(r), sen = Math.abs(s), err = sen > 1e-6 ? (rad_ - sen) / sen * 100 : 0;
        c.out.innerHTML = `<span>θ = <b>${num(rad_, 3)} rad</b></span><span>sen θ = <b>${num(sen, 3)}</b></span>`
          + `<span>diferença entre θ e sen θ: <b>${num(err, 1)}%</b></span>`
          + `<span class="fig-leg"><i style="background:#111"></i>peso mg <i style="background:#0c7a4f"></i>mg sen θ (ao longo do arco) <i style="background:#2d5bff"></i>mg cos θ (ao longo do fio) <i style="background:#d6338a"></i>tração T</span>`
          + `<span class="fig-sinal">a componente verde sempre aponta para o ponto mais baixo: é a força restauradora</span>`;
      }
      desenha();
    },

    /* sen θ ≈ θ e o período real comparado com 2π√(L/g) */
    'seno-angulo'(area){
      const W = 360, H = 230, cx = {x0: 48, y0: 18, x1: 330, y1: 195}, es = {xmin: 0, xmax: 90, ymin: 0, ymax: 1.6};
      const svg = el('svg', {viewBox: `0 0 ${W} ${H}`, class: 'fig-svg', role: 'img', 'aria-label': 'Gráfico de theta e de seno de theta até 90 graus'}, area);
      const {X, Y} = grafico(svg, cx, es, 'θ (graus)', '', [15, 30, 45, 60, 75, 90], [0.5, 1, 1.5]);
      const pts = f => Array.from({length: 91}, (_, k) => `${k ? 'L' : 'M'}${X(k)} ${Y(f(k * Math.PI / 180))}`).join('');
      const gap = el('path', {fill: '#ffcc00', 'fill-opacity': .35}, svg);
      el('path', {d: pts(x => x), fill: 'none', stroke: '#2d5bff', 'stroke-width': 3}, svg);
      el('path', {d: pts(Math.sin), fill: 'none', stroke: '#ff4f3a', 'stroke-width': 3}, svg);
      txt(svg, X(80), Y(80 * Math.PI / 180) - 8, 'θ (rad)', {class: 'fig-t fig-a', 'text-anchor': 'end'});
      txt(svg, X(88), Y(Math.sin(88 * Math.PI / 180)) + 18, 'sen θ', {class: 'fig-t fig-b', 'text-anchor': 'end'});
      const lin = el('line', {stroke: '#111', 'stroke-width': 1.5, 'stroke-dasharray': '4 4'}, svg);
      const c = controles(area, [{id: 'th', rotulo: 'Amplitude θ₀', min: 1, max: 90, valor: 20, fmt: x => `${x}°`}], desenha);
      const K = k => { let a = 1, b = Math.sqrt(1 - k * k); for (let i = 0; i < 25; i++){ const m = (a + b) / 2; b = Math.sqrt(a * b); a = m; } return Math.PI / (2 * a); };
      function desenha(){
        const d = c.v.th, r = d * Math.PI / 180;
        gap.setAttribute('d', Array.from({length: d + 1}, (_, k) => `${k ? 'L' : 'M'}${X(k)} ${Y(k * Math.PI / 180)}`).join('')
          + Array.from({length: d + 1}, (_, k) => `L${X(d - k)} ${Y(Math.sin((d - k) * Math.PI / 180))}`).join('') + 'Z');
        pos(lin, [{x: X(d), y: Y(0)}, {x: X(d), y: Y(r)}]);
        const razao = 2 * K(Math.sin(r / 2)) / Math.PI, aprox = 1 + r * r / 16;
        c.out.innerHTML = `<span>θ₀ = <b>${num(r, 3)} rad</b></span><span>sen θ₀ = <b>${num(Math.sin(r), 3)}</b></span>`
          + `<span>período real ÷ 2π√(L/g) = <b>${num(razao, 4)}</b> (mais <b>${num((razao - 1) * 100, 2)}%</b>)</span>`
          + `<span class="fig-sinal">até uns 15°, as curvas quase se encostam e o período quase não depende da amplitude (estimativa 1 + θ₀²/16 = ${num(aprox, 4)})</span>`;
      }
      desenha();
    },

    /* Dois pêndulos: comprimento 4 vezes maior, período 2 vezes maior */
    'dois-pendulos'(area){
      const W = 360, H = 230, pivs = [{x: 110, L: 180, cor: '#2d5bff', n: '4L'}, {x: 260, L: 45, cor: '#ff4f3a', n: 'L'}], th0 = 0.35;
      const svg = el('svg', {viewBox: `0 0 ${W} ${H}`, class: 'fig-svg', role: 'img', 'aria-label': 'Dois pêndulos: o de comprimento quatro vezes maior demora o dobro do tempo para ir e voltar'}, area);
      el('line', {x1: 30, y1: 20, x2: 330, y2: 20, stroke: '#111', 'stroke-width': 4}, svg);
      const ps = pivs.map(p => ({p, fio: el('line', {x1: p.x, y1: 20, stroke: '#111', 'stroke-width': 2}, svg), bola: el('circle', {r: 11, fill: p.cor, stroke: '#111', 'stroke-width': 2.5}, svg),
        rot: txt(svg, p.x + 34, 20 + p.L / 2, p.n, {class: 'fig-t', 'text-anchor': 'middle'})}));
      const ctr = document.createElement('div'); ctr.className = 'fig-ctr'; area.appendChild(ctr);
      ctr.innerHTML = '<button type="button" class="fig-bt">▶ Soltar</button><div class="fig-leitura" aria-live="polite"></div>';
      const bt = ctr.querySelector('button'), out = ctr.querySelector('.fig-leitura');
      let t = 0, rodando = false, ult = 0;
      const T = L => 2 * Math.sqrt(L / 180) * 2;       /* 4 s para o maior, 2 s para o menor (em escala) */
      function desenha(){
        ps.forEach(({p, fio, bola}) => { const a = th0 * Math.cos(2 * Math.PI * t / T(p.L)), x = p.x + p.L * Math.sin(a), y = 20 + p.L * Math.cos(a);
          fio.setAttribute('x2', x); fio.setAttribute('y2', y); bola.setAttribute('cx', x); bola.setAttribute('cy', y); });
        out.innerHTML = `<span>idas e voltas completas: azul <b>${String(Math.floor(t / T(180))).padStart(2, ' ')}</b> · vermelho <b>${String(Math.floor(t / T(45))).padStart(2, ' ')}</b></span>`
          + '<span class="fig-sinal">o vermelho faz 2 idas e voltas para cada 1 do azul: com 1/4 do comprimento, metade do período</span>';
      }
      function quadro(ms){ if (!rodando) return; if (ult) t += Math.min(0.05, (ms - ult) / 1000); ult = ms; desenha(); requestAnimationFrame(quadro); }
      bt.addEventListener('click', () => { rodando = !rodando; bt.textContent = rodando ? '❚❚ Pausar' : '▶ Continuar'; ult = 0; if (rodando) requestAnimationFrame(quadro); });
      desenha();
    },


    /* Ciclo î → ĵ → k̂ → î: seguir a seta dá +, contra a seta dá − */
    'ciclo-versores'(area){
      const W = 360, H = 220, C = {x: 120, y: 115}, R = 70;
      const svg = el('svg', {viewBox: `0 0 ${W} ${H}`, class: 'fig-svg', role: 'img', 'aria-label': 'Ciclo dos versores i, j, k: seguindo a seta o produto é positivo'}, area);
      const sG = seta(svg, '#7c4dff', 'cv' + (++FIGURAS._n));
      const ang = [-90, 30, 150], nomes = ['î', 'ĵ', 'k̂'], P = ang.map(a => ({x: C.x + R * Math.cos(a * Math.PI / 180), y: C.y + R * Math.sin(a * Math.PI / 180)}));
      for (let k = 0; k < 3; k++){
        const a1 = (ang[k] + 22) * Math.PI / 180, a2 = (ang[(k + 1) % 3] - 22 + (k === 2 ? 360 : 0)) * Math.PI / 180;
        el('path', {d: `M${C.x + R * Math.cos(a1)} ${C.y + R * Math.sin(a1)}A${R} ${R} 0 0 1 ${C.x + R * Math.cos(a2)} ${C.y + R * Math.sin(a2)}`, fill: 'none', stroke: '#7c4dff', 'stroke-width': 3.5, 'marker-end': sG}, svg);
      }
      P.forEach((p, k) => { el('circle', {cx: p.x, cy: p.y, r: 19, fill: '#fff', stroke: '#111', 'stroke-width': 3}, svg); txt(svg, p.x, p.y + 7, nomes[k], {class: 'fig-t', 'text-anchor': 'middle', style: 'font-size:20px'}); });
      txt(svg, C.x, C.y + 6, 'sentido +', {class: 'fig-t fig-roxo', 'text-anchor': 'middle'});
      const L = [['î × ĵ = +k̂', 1], ['ĵ × k̂ = +î', 1], ['k̂ × î = +ĵ', 1], ['ĵ × î = −k̂', 0], ['k̂ × ĵ = −î', 0], ['î × k̂ = −ĵ', 0], ['î × î = 0', 2]];
      L.forEach(([t, s], k) => txt(svg, 238, 34 + k * 26, t, {class: 'fig-t ' + (s === 1 ? 'fig-verde' : s === 0 ? 'fig-rosa' : 'fig-num'), style: 'font-size:16px'}));
    },

    /* Projeção de B sobre a direção de A: A·B = A × (B cos θ) */
    projecao(area){
      const W = 360, H = 230, O = {x: 140, y: 172}, U = 42, A = 4;
      let th = 50, B = 3;
      const svg = el('svg', {viewBox: `0 0 ${W} ${H}`, class: 'fig-svg', role: 'img'}, area);
      const n = ++FIGURAS._n, sA = seta(svg, '#2d5bff', 'sA' + n), sB = seta(svg, '#ff4f3a', 'sB' + n);
      el('line', {x1: 8, y1: O.y, x2: W - 8, y2: O.y, stroke: '#b9ae92', 'stroke-width': 1.5, 'stroke-dasharray': '5 5'}, svg);
      txt(svg, W - 8, O.y + 52, 'tracejado: direção de A', {'text-anchor': 'end', class: 'fig-t fig-cinza'});
      const proj = el('rect', {height: 10, rx: 2, stroke: '#111', 'stroke-width': 1.5}, svg);
      const perp = el('line', {stroke: '#111', 'stroke-width': 1.5, 'stroke-dasharray': '4 4'}, svg);
      const reto = el('path', {fill: 'none', stroke: '#111', 'stroke-width': 1.2}, svg);
      el('line', {x1: O.x, y1: O.y, x2: O.x + A * U, y2: O.y, stroke: '#2d5bff', 'stroke-width': 4, 'marker-end': sA}, svg);
      txt(svg, O.x + A * U - 4, O.y - 10, 'A', {'text-anchor': 'end', class: 'fig-t fig-a'});
      const arco = el('path', {fill: 'none', stroke: '#111', 'stroke-width': 1.5}, svg);
      const tTh = txt(svg, 0, 0, 'θ', {class: 'fig-t', 'text-anchor': 'middle'});
      const vB = el('line', {x1: O.x, y1: O.y, stroke: '#ff4f3a', 'stroke-width': 4, 'marker-end': sB}, svg);
      const tB = txt(svg, 0, 0, 'B', {class: 'fig-t fig-b', 'text-anchor': 'middle'});
      const tP = txt(svg, 0, O.y + 36, '', {class: 'fig-t', 'text-anchor': 'middle'});
      const alca = el('circle', {r: 13, fill: '#ff4f3a', 'fill-opacity': .18, stroke: '#ff4f3a', 'stroke-width': 2, class: 'fig-alca', tabindex: 0,
        'aria-label': 'Ponta do vetor B: arraste, ou use as setas do teclado para girar'}, svg);
      el('circle', {cx: O.x, cy: O.y, r: 3.5, fill: '#111'}, svg);

      const ctr = document.createElement('div'); ctr.className = 'fig-ctr'; area.appendChild(ctr);
      ctr.innerHTML = `<label>Ângulo θ <input type="range" min="0" max="180" step="1" value="${th}"></label>
        <p class="fig-leitura" aria-live="polite"></p>`;
      const rg = ctr.querySelector('input'), out = ctr.querySelector('.fig-leitura');

      function desenha(){
        const r = th * Math.PI / 180, c = Math.cos(r), s = Math.sin(r);
        const T = {x: O.x + B * U * c, y: O.y - B * U * s}, P = {x: O.x + B * c * U, y: O.y};
        vB.setAttribute('x2', T.x); vB.setAttribute('y2', T.y);
        alca.setAttribute('cx', T.x); alca.setAttribute('cy', T.y);
        tB.setAttribute('x', T.x + 14 * c - 4 * s); tB.setAttribute('y', T.y - 14 * s - 2);
        perp.setAttribute('x1', T.x); perp.setAttribute('y1', T.y); perp.setAttribute('x2', P.x); perp.setAttribute('y2', P.y + 15);
        const pos = c >= 0, cor = Math.abs(c) < 0.01 ? '#888' : (pos ? '#11a36a' : '#d6338a');
        proj.setAttribute('x', Math.min(O.x, P.x)); proj.setAttribute('y', O.y + 5); proj.setAttribute('width', Math.max(Math.abs(P.x - O.x), 0.01));
        proj.setAttribute('fill', cor); proj.setAttribute('stroke-opacity', Math.abs(c) < 0.01 ? 0 : 1);
        const q = 9, sx = P.x < O.x ? 1 : -1;
        reto.setAttribute('d', th > 3 && th < 177 && Math.abs(c) > 0.05 ? `M${P.x + sx * q} ${O.y}V${O.y - q}H${P.x}` : '');
        const rr = 26, ax = O.x + rr * c, ay = O.y - rr * s;
        arco.setAttribute('d', th > 0.5 ? `M${O.x + rr} ${O.y}A${rr} ${rr} 0 0 0 ${ax} ${ay}` : '');
        const rm = th / 2 * Math.PI / 180; tTh.setAttribute('x', O.x + 40 * Math.cos(rm)); tTh.setAttribute('y', O.y - 40 * Math.sin(rm) + 5);
        tP.setAttribute('x', (O.x + P.x) / 2); tP.setAttribute('fill', cor);
        tP.textContent = Math.abs(c) < 0.01 ? 'projeção nula' : `B cos θ = ${num(B * c)}`;
        const pr = B * c, prod = A * pr;
        out.innerHTML = `<span>θ = <b>${String(Math.round(th)).padStart(3, ' ')}°</b></span>`
          + `<span>B cos θ = <b>${num(pr)}</b></span>`
          + `<span>A · B = A × (B cos θ) = ${A} × ${pr < 0 ? '(' + num(pr) + ')' : num(pr)} = <b>${num(prod)}</b></span>`
          + `<span class="fig-sinal">${Math.abs(c) < 0.01 ? 'perpendiculares: produto nulo' : pos ? 'mesmo sentido: produto positivo' : 'sentidos opostos: produto negativo'}</span>`;
        rg.value = Math.round(th);
      }
      rg.addEventListener('input', () => { th = +rg.value; desenha(); });
      /* arrastar a ponta de B: muda o ângulo e o módulo */
      let arr = false;
      const ponto = e => { const r = svg.getBoundingClientRect(), k = W / r.width; return {x: (e.clientX - r.left) * k, y: (e.clientY - r.top) * k}; };
      alca.addEventListener('pointerdown', e => { arr = true; alca.setPointerCapture(e.pointerId); e.preventDefault(); });
      alca.addEventListener('pointermove', e => {
        if (!arr) return; const p = ponto(e), dx = p.x - O.x, dy = O.y - p.y;
        th = Math.min(180, Math.max(0, Math.atan2(Math.max(dy, 0), dx) * 180 / Math.PI));
        B = Math.min(3.6, Math.max(1, Math.hypot(dx, Math.max(dy, 0)) / U)); desenha();
      });
      alca.addEventListener('pointerup', () => { arr = false; });
      alca.addEventListener('keydown', e => {
        const d = {ArrowLeft: 5, ArrowUp: 5, ArrowRight: -5, ArrowDown: -5}[e.key]; if (d === undefined) return;
        th = Math.min(180, Math.max(0, th + d)); desenha(); e.preventDefault();
      });
      svg.setAttribute('aria-label', 'Vetores A e B saindo do mesmo ponto; a sombra de B sobre a direção de A é a projeção B cos θ');
      desenha();
    },
  };

  document.querySelectorAll('figure[data-fig]').forEach(f => {
    const fn = f.dataset.fig !== '_n' && FIGURAS[f.dataset.fig], area = f.querySelector('.fig-area');
    if (fn && area) fn(area); else if (area) area.textContent = 'Figura indisponível: ' + f.dataset.fig;
  });

  if (window.renderMathInElement) {
    renderMathInElement(document.body, {
      delimiters:[{left:'\\[',right:'\\]',display:true},{left:'\\(',right:'\\)',display:false}],
      throwOnError:false
    });
  }
  /* Ao clicar numa referência (n), destaca a equação citada por um instante */
  document.addEventListener('click', e => {
    const a = e.target.closest('a.ref-eq'); if (!a) return;
    const alvo = document.querySelector(a.getAttribute('href')); if (!alvo) return;
    alvo.classList.remove('pisca'); void alvo.offsetWidth; alvo.classList.add('pisca');
  });
  /* Na impressão (livro em PDF), abre todas as justificativas */
  window.addEventListener('beforeprint', () => document.querySelectorAll('details').forEach(d => d.open = true));
  if (document.body.classList.contains('livro')) document.querySelectorAll('details').forEach(d => d.open = true);
  document.body.dataset.ok = 1;
})();
