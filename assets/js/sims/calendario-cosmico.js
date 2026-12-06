/* =====================================================================
   calendario-cosmico.js — a história do Universo comprimida em um ano
   Na página: <div class="cc" data-cc="ID" data-idade="13.8e9"> e um
   <script type="application/json" id="ID"> com os eventos:
   [{ "nome":"Sol e Terra", "anos":4.54e9, "texto":"..." }, ...]
   O Big Bang é 1º de janeiro, 0h; hoje é 31 de dezembro, meia-noite.
   A régua de cima mostra o ano; a de baixo, um zoom no dia 31 de dezembro.
   ===================================================================== */
document.querySelectorAll('.cc[data-cc]').forEach(box=>{
  const ev=JSON.parse(document.getElementById(box.dataset.cc).textContent);
  const IDADE=+box.dataset.idade||13.8e9, ANO=365*86400;
  const MESES=['jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez'];
  const NOMES=['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'];
  const DIAS=[31,28,31,30,31,30,31,31,30,31,30,31];
  const esc=x=>String(x).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  // segundos desde 1º de janeiro, 0h
  const seg=e=>Math.max(0,(1-e.anos/IDADE)*ANO);
  function data(s){
    let d=Math.floor(s/86400), m=0; while(m<11&&d>=DIAS[m]){d-=DIAS[m];m++;}
    const r=s-Math.floor(s/86400)*86400, h=Math.floor(r/3600), mi=Math.floor(r%3600/60), se=Math.floor(r%60);
    const hora=(m===11&&d===30)?` às ${h}h${String(mi).padStart(2,'0')}${se&&h===23&&mi===59?'min'+String(se).padStart(2,'0')+'s':''}`:'';
    return `${d+1===1?'1º':d+1} de ${NOMES[m]}${hora}`;
  }
  function anosTxt(a){
    if(a>=1e9) return (a/1e9).toLocaleString('pt-BR',{maximumFractionDigits:2})+' bilhões de anos atrás';
    if(a>=1e6) return (a/1e6).toLocaleString('pt-BR',{maximumFractionDigits:0})+' milhões de anos atrás';
    if(a>=1e3) return (a/1e3).toLocaleString('pt-BR',{maximumFractionDigits:1})+' mil anos atrás';
    return a+' anos atrás';
  }
  const ultimo=86400*364;
  box.innerHTML=`
    <div class="cc-row"><span class="cc-lbl">O ano</span><div class="cc-bar cc-year">${MESES.map(m=>`<span>${m}</span>`).join('')}</div></div>
    <div class="cc-row"><span class="cc-lbl">31 de dezembro</span><div class="cc-bar cc-day">${['0h','6h','12h','18h'].map(h=>`<span>${h}</span>`).join('')}</div></div>
    <div class="cc-card card" aria-live="polite"></div>
    <div class="tl-nav"><button class="btn cc-prev">◀ Anterior</button><button class="btn primary cc-next">Próximo ▶</button></div>`;
  const yb=box.querySelector('.cc-year'), db=box.querySelector('.cc-day'), card=box.querySelector('.cc-card');
  ev.forEach((e,i)=>{
    const s=seg(e);
    const m=document.createElement('button'); m.className='cc-mk'; m.dataset.i=i; m.style.left=(s/ANO*100)+'%';
    m.setAttribute('aria-label',e.nome); yb.appendChild(m);
    if(s>=ultimo){ const k=m.cloneNode(); k.style.left=((s-ultimo)/86400*100)+'%'; db.appendChild(k); }
  });
  let cur=0;
  function show(i){
    cur=Math.max(0,Math.min(ev.length-1,i)); const e=ev[cur], s=seg(e);
    box.querySelectorAll('.cc-mk').forEach(b=>b.classList.toggle('on',+b.dataset.i===cur));
    box.querySelectorAll('.cc-mk').forEach(b=>{ if(+b.dataset.i<=cur) b.classList.add('seen'); });
    card.innerHTML=`<div class="cc-date">${esc(data(s))}</div><h3>${esc(e.nome)}</h3>
      <p class="tl-where">${esc(anosTxt(e.anos))}</p>${e.texto?`<p class="tl-what">${esc(e.texto)}</p>`:''}`;
  }
  box.addEventListener('click',ev2=>{const b=ev2.target.closest('.cc-mk'); if(b) show(+b.dataset.i);});
  box.querySelector('.cc-prev').onclick=()=>show(cur-1);
  box.querySelector('.cc-next').onclick=()=>show(cur+1);
  show(0);
});
