/* =====================================================================
   linha-do-tempo.js — linha do tempo clicável (reutilizável)
   Na página: <div class="tl" data-tl="ID"> e um
   <script type="application/json" id="ID"> com a lista de eventos:
   [{ "quando":"1687", "onde":"Inglaterra", "quem":"Isaac Newton",
      "oque":"...", "porque":"..." }, ...]
   Os pontos ficam igualmente espaçados (a ordem importa, não a escala).
   Opcional: "img":"nome" mostra assets/img/ilustracoes/nome.svg no cartão;
   o caminho até assets vem de data-base na div (ex.: data-base="../../").
   ===================================================================== */
document.querySelectorAll('.tl[data-tl]').forEach(box=>{
  const dados=JSON.parse(document.getElementById(box.dataset.tl).textContent);
  const esc=x=>String(x).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  box.innerHTML=`<div class="tl-track" role="tablist">${dados.map((d,i)=>
      `<button class="tl-dot" role="tab" data-i="${i}" aria-label="${esc(d.quando+': '+d.quem)}"><i></i><span>${esc(d.quando)}</span></button>`).join('')}</div>
    <div class="tl-card card" aria-live="polite"></div>
    <div class="tl-nav"><button class="btn tl-prev">◀ Anterior</button><button class="btn primary tl-next">Próximo ▶</button></div>`;
  const dots=[...box.querySelectorAll('.tl-dot')], card=box.querySelector('.tl-card');
  let cur=0;
  function show(i){
    cur=Math.max(0,Math.min(dados.length-1,i)); const d=dados[cur];
    dots.forEach((b,k)=>{b.classList.toggle('on',k===cur); if(k===cur) b.classList.add('seen'); b.setAttribute('aria-selected',k===cur);});
    const base=box.dataset.base||'';
    card.classList.toggle('has-img',!!d.img);
    card.innerHTML=(d.img?`<img class="tl-img" src="${esc(base)}assets/img/ilustracoes/${esc(d.img)}.svg" alt="">`:'')+
      `<div class="tl-body"><span class="tl-when">${esc(d.quando)}</span><h3>${esc(d.quem)}</h3><p class="tl-where">${esc(d.onde)}</p>
      <p class="tl-what">${esc(d.oque)}</p></div>${d.porque?`<p class="tl-why">${esc(d.porque)}</p>`:''}`;
    const tr=box.querySelector('.tl-track'), b=dots[cur];
    if(tr.scrollWidth>tr.clientWidth) tr.scrollLeft=b.offsetLeft-tr.clientWidth/2+b.offsetWidth/2;
  }
  box.addEventListener('click',e=>{const b=e.target.closest('.tl-dot'); if(b) show(+b.dataset.i);});
  box.querySelector('.tl-prev').onclick=()=>show(cur-1);
  box.querySelector('.tl-next').onclick=()=>show(cur+1);
  show(0);
});
