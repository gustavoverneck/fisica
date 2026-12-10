/* superior-indice.js — página central do ensino superior (superior/index.html).
   Lê window.SUPERIOR (assets/data/superior.js) e mostra áreas, capítulos e derivações. */
(function(){
  const A = window.SUPERIOR || [], BASE = '../';
  const NIV = {1:'Básico', 2:'Intermediário', 3:'Avançado'};
  const $ = id => document.getElementById(id);
  const esc = x => String(x).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const semAcento = s => String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
  const todos = [];
  A.forEach(a => a.capitulos.forEach(c => c.itens.forEach(i => todos.push({i, a, c}))));
  const titulo = Object.fromEntries(todos.map(x => [x.i.id, x.i.titulo]));
  let est = {area: A[0] && A[0].id, nivel: 0, pub: false, q: ''};

  function cartao(i){
    const pub = !!i.pagina;
    const pre = (i.pre || []).map(p => titulo[p]).filter(Boolean);
    return `<li class="item${pub ? ' pub' : ''}">
      ${pub ? `<a class="t" href="${BASE + esc(i.pagina)}">${esc(i.titulo)}</a>` : `<span class="t">${esc(i.titulo)}</span>`}
      <div class="f" data-tex="${esc(i.resultado)}"></div>
      ${pre.length ? `<small class="pre-l">Antes: ${pre.map(esc).join(' · ')}</small>` : ''}
      <div class="tags"><span class="nivel n${i.nivel}">${NIV[i.nivel]}</span>
        ${i.em ? `<a class="tag em" href="${BASE + esc(i.em)}" title="Aula do ensino médio sobre o tema">Ensino médio</a>` : ''}
        ${pub ? `<a class="tag abrir" href="${BASE + esc(i.pagina)}">Ler derivação</a>` : '<span class="tag breve">em breve</span>'}</div>
    </li>`;
  }
  function passa(x){
    if (est.nivel && x.i.nivel !== est.nivel) return false;
    if (est.pub && !x.i.pagina) return false;
    if (est.q){ const alvo = semAcento(x.i.titulo + ' ' + x.c.titulo + ' ' + x.a.titulo + ' ' + x.i.resultado);
      return semAcento(est.q).split(/\s+/).every(p => alvo.includes(p)); }
    return x.a.id === est.area;
  }
  const conta = a => { const it = a.capitulos.flatMap(c => c.itens); return [it.length, it.filter(i => i.pagina).length]; };
  function render(){
    [...$('areas').children].forEach(b => b.setAttribute('aria-selected', String(!est.q && b.dataset.id === est.area)));
    [...$('filtro').children].forEach(b => b.setAttribute('aria-pressed', String(b.dataset.n === String(est.nivel) || (b.dataset.n === 'pub' && est.pub))));
    const vis = todos.filter(passa);
    const a = A.find(x => x.id === est.area);
    if (a && !est.q){ document.body.style.setProperty('--cor', a.cor); document.body.style.setProperty('--tinta', a.tinta); }
    $('atual').innerHTML = est.q ? '<h2>Resultados da busca</h2>'
      : `<h2>${esc(a.titulo)}</h2><a class="trocar" href="#escolha">Trocar de área ↑</a>`;
    $('desc').textContent = est.q ? `Busca em todas as áreas: ${vis.length} ${vis.length === 1 ? 'resultado' : 'resultados'}.` : (a ? a.descricao : '');
    const grupos = [];
    vis.forEach(x => { let g = grupos.find(g => g.c === x.c); if (!g) grupos.push(g = {a: x.a, c: x.c, it: []}); g.it.push(x.i); });
    $('caps').innerHTML = grupos.length ? grupos.map(g => {
      const n = g.c.itens.length, p = g.c.itens.filter(i => i.pagina).length;
      return `<section class="cap" id="cap-${grupos.indexOf(g)}" style="--cor:${g.a.cor};--tinta:${g.a.tinta}"><h2>${est.q ? esc(g.a.titulo) + ' · ' : ''}${esc(g.c.titulo)}<small>${p} de ${n} ${n === 1 ? 'publicada' : 'publicadas'}</small></h2>
        <ul class="itens">${g.it.map(cartao).join('')}</ul></section>`;
    }).join('') : '<p class="vazio">Nenhuma derivação com esses filtros.</p>';
    $('atalhos').innerHTML = grupos.length > 1 ? grupos.map((g, k) => `<a href="#cap-${k}">${esc(g.c.titulo)}</a>`).join('') : '';
    document.querySelectorAll('.f[data-tex]').forEach(el => {
      const t = el.dataset.tex.includes('\\qquad') ? '\\begin{gathered}' + el.dataset.tex.split('\\qquad').join('\\\\') + '\\end{gathered}' : el.dataset.tex;
      if (window.katex) katex.render(t, el, {displayMode: true, throwOnError: false});
      else el.textContent = el.dataset.tex;
    });
    if (!est.q) try { history.replaceState(null, '', '#' + est.area); } catch(e) {}
  }
  const tot = todos.length, pubs = todos.filter(x => x.i.pagina).length;
  $('contagem').textContent = `${tot} derivações planejadas em ${A.length} áreas · ${pubs} já ${pubs === 1 ? 'publicada' : 'publicadas'}.`;
  $('areas').innerHTML = A.map(a => { const [n, p] = conta(a);
    return `<button class="area-b" role="tab" data-id="${a.id}" style="--cor:${a.cor};--tinta:${a.tinta}">
      <span class="area-n">${esc(a.titulo)}</span>
      <span class="area-c">${a.capitulos.length} capítulos · ${n} derivações${p ? ` · <b>${p} ${p === 1 ? 'pronta' : 'prontas'}</b>` : ''}</span></button>`; }).join('');
  $('filtro').innerHTML = [['0','Todos os níveis'],['1','Básico'],['2','Intermediário'],['3','Avançado'],['pub','Só publicadas']]
    .map(([n, t]) => `<button type="button" data-n="${n}">${t}</button>`).join('');
  $('areas').addEventListener('click', e => { const b = e.target.closest('.area-b'); if (!b) return;
    est.area = b.dataset.id; est.q = ''; $('busca').value = ''; render();
    $('painel').scrollIntoView({behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start'}); });
  $('atalhos').addEventListener('click', e => { const l = e.target.closest('a'); if (!l) return; e.preventDefault();
    const alvo = document.querySelector(l.getAttribute('href')); if (alvo) alvo.scrollIntoView({block: 'start'}); });
  $('filtro').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.n === 'pub') est.pub = !est.pub; else est.nivel = +b.dataset.n; render(); });
  /* O cartão inteiro de uma derivação publicada abre a página (exceto ao clicar noutro link, como "Ensino médio") */
  $('caps').addEventListener('click', e => {
    if (e.target.closest('a') || (getSelection && String(getSelection()))) return;
    const c = e.target.closest('.item.pub'); if (!c) return;
    const l = c.querySelector('a.t'); if (!l) return;
    if (e.ctrlKey || e.metaKey) window.open(l.href, '_blank'); else location.href = l.href;
  });
  $('busca').addEventListener('input', e => { est.q = e.target.value.trim(); render(); });
  const h = location.hash.slice(1); if (A.some(a => a.id === h)) est.area = h;
  render();
})();
