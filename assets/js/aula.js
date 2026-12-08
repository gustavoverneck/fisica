/* =====================================================================
   aula.js — motor dos slides (comum a todas as aulas)
   - Navegação: setas, espaço, PageUp/PageDown (passador), Home/End,
     botões na tela e deslizar o dedo. F = tela cheia.
   - Elementos com class="frag" aparecem um de cada vez ao avançar.
   - Perguntas: <div class="quiz"> com botões .opt (o certo leva
     data-correct), um botão .reveal e a resposta em .answer.frag
   - Fórmulas em LaTeX: \( ... \) no meio do texto, \[ ... \] em destaque.
   - tex(elemento, "latex", "texto alternativo") desenha LaTeX via JS.
   ===================================================================== */

/* LaTeX: desenha todas as fórmulas da página (KaTeX local) */
window.tex = function(el, src, plain){
  if (window.katex) katex.render(src, el, {throwOnError:false});
  else el.textContent = plain || src;
};
if (window.renderMathInElement) {
  renderMathInElement(document.body, {
    delimiters:[{left:'\\[',right:'\\]',display:true},{left:'\\(',right:'\\)',display:false}],
    throwOnError:false
  });
}

/* Slides */
(function(){
  const slides=[...document.querySelectorAll('.slide')];
  const bar=document.querySelector('.progress span'), count=document.getElementById('count');
  let cur=0;
  const frags=i=>[...slides[i].querySelectorAll('.frag')];
  const fire=(name,el)=>document.dispatchEvent(new CustomEvent(name,{detail:el}));
  function show(i,fromBack){
    cur=Math.max(0,Math.min(slides.length-1,i));
    slides.forEach((s,k)=>{s.classList.toggle('active',k===cur);s.classList.toggle('past',k<cur);s.inert=(k!==cur);});
    if(fromBack) frags(cur).forEach(f=>{f.classList.add('on');fire('fragshown',f);});
    if(bar) bar.style.width=((cur+1)/slides.length*100)+'%';
    if(count) count.textContent=(cur+1)+' / '+slides.length;
    try{history.replaceState(null,'','#'+(cur+1));}catch(e){}
    fire('slidechange',slides[cur]);
  }
  function next(){
    const f=frags(cur).find(f=>!f.classList.contains('on'));
    if(f){f.classList.add('on');fire('fragshown',f);return;}
    if(cur<slides.length-1) show(cur+1);
  }
  function prev(){
    const on=frags(cur).filter(f=>f.classList.contains('on'));
    if(on.length){const f=on[on.length-1];f.classList.remove('on');fire('fraghidden',f);return;}
    if(cur>0) show(cur-1,true);
  }
  function reveal(el){ if(!el.classList.contains('on')){el.classList.add('on');fire('fragshown',el);} }
  window.deck={next,prev,show,reveal};

  document.addEventListener('keydown',e=>{
    const t=e.target;
    if(t.matches&&t.matches('input,textarea,select')) return;
    if(t.matches&&t.matches('button,a')&&(e.key===' '||e.key==='Enter')) return;
    if(['ArrowRight','ArrowDown','PageDown',' ','Enter'].includes(e.key)){e.preventDefault();next();}
    else if(['ArrowLeft','ArrowUp','PageUp','Backspace'].includes(e.key)){e.preventDefault();prev();}
    else if(e.key==='Home') show(0); else if(e.key==='End') show(slides.length-1);
    else if(e.key==='f'||e.key==='F') toggleFull();
  });
  let x0=null,y0=null;
  document.addEventListener('touchstart',e=>{
    if(e.target.closest('input,canvas,button,a')){x0=null;return;}
    x0=e.touches[0].clientX;y0=e.touches[0].clientY;},{passive:true});
  document.addEventListener('touchend',e=>{
    if(x0===null) return;
    const dx=e.changedTouches[0].clientX-x0, dy=e.changedTouches[0].clientY-y0;
    if(Math.abs(dx)>50&&Math.abs(dx)>Math.abs(dy)*1.3){dx<0?next():prev();}
    x0=null;});
  function toggleFull(){
    if(!document.fullscreenElement){const d=document.documentElement;(d.requestFullscreen||d.webkitRequestFullscreen||function(){}).call(d);}
    else document.exitFullscreen();
  }
  const on=(id,fn)=>{const b=document.getElementById(id); if(b) b.onclick=fn;};
  on('b-next',next); on('b-prev',prev); on('b-full',toggleFull);
  const h=parseInt(location.hash.slice(1));
  show(isNaN(h)?0:h-1);
})();

/* Perguntas para a turma */
document.querySelectorAll('.quiz').forEach(q=>{
  const opts=[...q.querySelectorAll('.opt')], ans=q.querySelector('.answer');
  opts.forEach(o=>o.addEventListener('click',()=>{
    if(ans&&ans.classList.contains('on')) return;
    opts.forEach(x=>x.classList.remove('picked')); o.classList.add('picked');
  }));
  const mark=v=>opts.forEach(o=>{
    o.classList.toggle('right',v&&o.hasAttribute('data-correct'));
    o.classList.toggle('wrong',v&&o.classList.contains('picked')&&!o.hasAttribute('data-correct'));
  });
  const btn=q.querySelector('.reveal'); if(btn&&ans) btn.addEventListener('click',()=>deck.reveal(ans));
  document.addEventListener('fragshown',e=>{ if(e.detail===ans) mark(true); });
  document.addEventListener('fraghidden',e=>{ if(e.detail===ans) mark(false); });
});

/* ===== Leituras estáveis nas simulações =====
   As simulações reescrevem o texto de leitura enquanto rodam. Quando o texto encolhe e cresce,
   tudo o que vem abaixo pula (e, se a coluna é centralizada, até os botões acima). Aqui a altura
   de cada leitura só cresce enquanto o slide está aberto, então nada mais pula. */
(function(){
  const SEL='.pista-leitura,.readout,[data-leitura]';
  const max=new WeakMap();
  function fixa(el){ const h=el.scrollHeight; const m=max.get(el)||0; if(h>m+1){ max.set(el,h); el.style.minHeight=h+'px'; } }
  function zera(){ document.querySelectorAll(SEL).forEach(el=>{ max.delete(el); el.style.minHeight=''; }); document.querySelectorAll('.slide .btn').forEach(b=>{ if(larg.has(b)){ larg.delete(b); b.style.minWidth=''; } }); }
  const obs=new MutationObserver(ms=>{ const vistos=new Set(); ms.forEach(m=>{ let n=m.target.nodeType===1?m.target:m.target.parentElement; const el=n&&n.closest(SEL); if(el&&!vistos.has(el)){ vistos.add(el); fixa(el); } }); });
  // botões que trocam de rótulo (▶ Iniciar ↔ ❚❚ Pausar): a largura só cresce, para os vizinhos não andarem
  const larg=new WeakMap();
  const PLAY=['❚❚ Pausar','▶ Continuar','↺ Recomeçar','▶ Iniciar','▶ Animar'];
  function larguraPlay(b){ const t=b.textContent.trim(); if(!/^[▶❚↺⏸⏵]/.test(t)) return 0; let m=0;
    PLAY.forEach(r=>{ const c=b.cloneNode(false); c.textContent=r; c.style.cssText='position:absolute;visibility:hidden;min-width:0'; b.parentNode.appendChild(c); m=Math.max(m,c.getBoundingClientRect().width); c.remove(); }); return m; }
  function fixaBtn(b){ const w=Math.max(b.getBoundingClientRect().width, b.getBoundingClientRect().width?larguraPlay(b):0); if(!w) return; const m=larg.get(b)||0; if(w>m+.5){ larg.set(b,w); b.style.minWidth=w+'px'; } }
  const obsB=new MutationObserver(ms=>ms.forEach(m=>{ const n=m.target.nodeType===1?m.target:m.target.parentElement; const b=n&&n.closest('.btn'); if(b) fixaBtn(b); }));
  function liga(){ document.querySelectorAll(SEL).forEach(el=>{ obs.observe(el,{childList:true,subtree:true,characterData:true}); fixa(el); });
    document.querySelectorAll('.slide .btn').forEach(b=>{ obsB.observe(b,{childList:true,subtree:true,characterData:true}); }); }
  window.addEventListener('resize',()=>{ zera(); liga(); });
  window.addEventListener('load',()=>{ const sl=document.querySelector('.slide.active'); if(sl) sl.querySelectorAll('.btn').forEach(fixaBtn); });
  document.addEventListener('slidechange',e=>{ zera(); requestAnimationFrame(()=>{ const sl=e.detail||document.querySelector('.slide.active'); if(sl) sl.querySelectorAll('.btn').forEach(fixaBtn); }); });
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',liga); else liga();
})();
