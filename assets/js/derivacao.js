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

  const FIGURAS = {
    _n: 0,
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
