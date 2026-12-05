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
