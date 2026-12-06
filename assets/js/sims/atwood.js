/* =====================================================================
   atwood.js — máquina de Atwood e bloco na mesa puxado por um bloco pendurado
   Fio ideal e polia ideal, sem atrito; g = 10 m/s². Mostra aceleração do
   sistema, tração no fio e as forças em cada bloco.
   Modo "atwood": a = (m2 − m1)·g/(m1 + m2); T = 2·m1·m2·g/(m1 + m2).
   Modo "mesa":   a = m2·g/(m1 + m2);        T = m1·a.
   Na página: [data-atwood] contendo canvas [data-w-cena], ranges [data-w-m1],
   [data-w-m2], saídas [data-w-o-m1|o-m2], botões [data-w-modo="atwood|mesa"],
   [data-w-solta], [data-w-reset] e um elemento [data-w-leitura].
   ===================================================================== */
document.querySelectorAll('[data-atwood]').forEach(root=>{
  const q=s=>root.querySelector('[data-w-'+s+']'), cv=q('cena'), g=10;
  let m1=2,m2=3,modo='atwood',s=0,v=0,run=false,last=null;
  const fmt=n=>(Math.abs(n)<.005?0:Math.round(n*100)/100).toLocaleString('pt-BR');
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const acel=()=>modo==='atwood'?(m2-m1)*g/(m1+m2):m2*g/(m1+m2);
  const tracao=()=>modo==='atwood'?2*m1*m2*g/(m1+m2):m1*acel();
  function seta(ctx,x,y0,y1,rot,lado){ if(Math.abs(y1-y0)<3) return; const sg=Math.sign(y1-y0); ctx.strokeStyle='#111'; ctx.fillStyle='#111'; ctx.lineWidth=3.5;
    ctx.beginPath(); ctx.moveTo(x,y0); ctx.lineTo(x,y1-sg*8); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x,y1); ctx.lineTo(x-6,y1-sg*12); ctx.lineTo(x+6,y1-sg*12); ctx.fill();
    ctx.font=`800 14px ${css('--font-body')}`; ctx.textAlign=lado<0?'right':'left'; ctx.textBaseline='middle'; ctx.fillText(rot,x+lado*7,(y0+y1)/2); }
  function setaH(ctx,y,x0,x1,rot){ if(Math.abs(x1-x0)<3) return; const sg=Math.sign(x1-x0); ctx.strokeStyle='#111'; ctx.fillStyle='#111'; ctx.lineWidth=3.5;
    ctx.beginPath(); ctx.moveTo(x0,y); ctx.lineTo(x1-sg*8,y); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x1,y); ctx.lineTo(x1-sg*12,y-6); ctx.lineTo(x1-sg*12,y+6); ctx.fill();
    ctx.font=`800 14px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='bottom'; ctx.fillText(rot,(x0+x1)/2,y-6); }
  function bloco(ctx,x,y,lado,txt,cor){ ctx.fillStyle=cor; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.fillRect(x-lado/2,y,lado,lado); ctx.strokeRect(x-lado/2,y,lado,lado);
    ctx.fillStyle='#111'; ctx.font=`800 ${Math.max(11,lado*.28)}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillText(txt,x,y+lado/2); }
  function draw(){
    const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width,h=r.height; ctx.clearRect(0,0,w,h);
    const k=h*.5, l1=Math.max(26,Math.min(60,20+m1*7)), l2=Math.max(26,Math.min(60,20+m2*7)), F=Math.min(3.5,h*.0075), T=tracao();
    if(modo==='atwood'){
      const px=w*.42, py=h*.12, R=Math.min(40,w*.07); ctx.fillStyle='#555'; ctx.fillRect(px-4,0,8,py); ctx.fillStyle='#ccc'; ctx.strokeStyle='#111'; ctx.lineWidth=4; ctx.beginPath(); ctx.arc(px,py,R,0,7); ctx.fill(); ctx.stroke();
      const y1=py+h*.4-s*k, y2=py+h*.4+s*k; ctx.lineWidth=2.5; ctx.beginPath(); ctx.moveTo(px-R,py); ctx.lineTo(px-R,y1); ctx.moveTo(px+R,py); ctx.lineTo(px+R,y2); ctx.stroke();
      bloco(ctx,px-R,y1,l1,m1+' kg','#9fd4ff'); bloco(ctx,px+R,y2,l2,m2+' kg','#ffb3a8');
      seta(ctx,px-R-l1/2-14,y1+l1/2,y1+l1/2-T*F,'T',-1); seta(ctx,px-R-l1/2-14,y1+l1/2,y1+l1/2+m1*g*F,'P₁',-1);
      seta(ctx,px+R+l2/2+14,y2+l2/2,y2+l2/2-T*F,'T',1); seta(ctx,px+R+l2/2+14,y2+l2/2,y2+l2/2+m2*g*F,'P₂',1);
      ctx.fillStyle='#7ccf6a'; ctx.fillRect(0,h-10,w,10);
    } else {
      const mesaY=h*.42, borda=w*.62, R=Math.min(26,w*.05); ctx.fillStyle='#c9b79c'; ctx.strokeStyle='#111'; ctx.lineWidth=4; ctx.fillRect(0,mesaY,borda,16); ctx.strokeRect(-4,mesaY,borda+4,16);
      ctx.beginPath(); ctx.moveTo(borda*.15,mesaY+16); ctx.lineTo(borda*.15,h); ctx.moveTo(borda*.9,mesaY+16); ctx.lineTo(borda*.9,h); ctx.stroke();
      ctx.fillStyle='#ccc'; ctx.beginPath(); ctx.arc(borda+R*.3,mesaY-R+4,R,0,7); ctx.fill(); ctx.stroke();
      const bx=borda*.35+s*k, cyb=mesaY-l1; bloco(ctx,bx,cyb,l1,m1+' kg','#9fd4ff');
      const fy=mesaY-R+4-R*0+0, yfio=cyb+l1/2; ctx.lineWidth=2.5; ctx.beginPath(); ctx.moveTo(bx+l1/2,yfio); ctx.lineTo(borda+R*.3,yfio); ctx.stroke();
      const hx=borda+R*.3+R, y2=mesaY+h*.1+s*k; ctx.beginPath(); ctx.moveTo(hx,mesaY-R+4); ctx.lineTo(hx,y2); ctx.stroke(); bloco(ctx,hx,y2,l2,m2+' kg','#ffb3a8');
      setaH(ctx,cyb-10,bx,bx+T*F,'T'); seta(ctx,hx+l2/2+14,y2+l2/2,y2+l2/2-T*F,'T',1); seta(ctx,hx+l2/2+14,y2+l2/2,y2+l2/2+m2*g*F,'P₂',1);
      ctx.fillStyle='#111'; ctx.font=`700 13px ${css('--font-body')}`; ctx.textAlign='left'; ctx.textBaseline='top'; ctx.fillText('mesa sem atrito',8,mesaY+22);
    }
    const a=acel();
    q('leitura').innerHTML=`<span>a = ${fmt(a)} m/s²</span><span>T = ${fmt(T)} N</span><span>P₁ = ${fmt(m1*g)} N · P₂ = ${fmt(m2*g)} N</span><span style="color:#ff4f3a">v = ${fmt(Math.abs(v))} m/s</span>`;
  }
  function lim(){ return modo==='atwood'?.32:.38; }
  function anim(ts){ if(!run) return; if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000)/2; last=ts; v+=acel()*dt; s+=v*dt*.1;
    if(Math.abs(s)>=lim()){ s=Math.sign(s)*lim(); run=false; q('solta').textContent='▶ De novo'; } draw(); if(run) requestAnimationFrame(anim); }
  function zerar(){ run=false; last=null; s=0; v=0; q('solta').textContent='▶ Soltar'; draw(); }
  [['m1'],['m2']].forEach(([n])=>q(n).oninput=()=>{ const val=+q(n).value; if(n==='m1') m1=val; else m2=val; q('o-'+n).textContent=val+' kg'; zerar(); });
  root.querySelectorAll('[data-w-modo]').forEach(b=>b.onclick=()=>{ modo=b.dataset.wModo; root.querySelectorAll('[data-w-modo]').forEach(z=>z.classList.toggle('primary',z===b)); zerar(); });
  q('solta').onclick=()=>{ if(Math.abs(s)>=lim()) zerar(); run=true; last=null; q('solta').textContent='❚❚'; requestAnimationFrame(anim); };
  q('reset').onclick=zerar;
  window.addEventListener('resize',draw); document.addEventListener('slidechange',()=>requestAnimationFrame(draw));
  if(document.fonts) document.fonts.ready.then(draw); draw();
});
