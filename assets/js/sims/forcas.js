/* =====================================================================
   forcas.js — um bloco no chão: força aplicada, atrito, resultante e 2ª lei
   Ajuste a força aplicada F e a massa m; ligue ou desligue o atrito.
   O chão "corre" embaixo do bloco (a câmera acompanha). Setas de força em
   preto; a resultante aparece tracejada. Com o atrito ligado: parado, o
   atrito estático iguala F até o limite μe·N; em movimento, vale μc·N.
   Na página: [data-forcas] (opcional data-mue="0,4" data-muc="0,3") contendo
   canvas [data-f-cena], ranges [data-f-F], [data-f-m], saídas [data-f-o-F],
   [data-f-o-m], botões [data-f-atrito], [data-f-pn], [data-f-zero],
   [data-f-reset], elemento [data-f-leitura] e, se quiser, canvas
   [data-f-graf] (gráfico atrito × força aplicada). g = 10 m/s².
   ===================================================================== */
document.querySelectorAll('[data-forcas]').forEach(root=>{
  const q=s=>root.querySelector('[data-f-'+s+']'), cv=q('cena'), gf=q('graf'), g=10;
  const num=s=>parseFloat(String(s).replace(',','.'));
  const mue=num(root.dataset.mue||'0.4'), muc=num(root.dataset.muc||'0.3');
  let F=0,m=5,atr=false,pn=false,x=0,v=0,last=null,fat=0,pts=[];
  const fmt=n=>(Math.abs(n)<.005?0:Math.round(n*10)/10).toLocaleString('pt-BR');
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  function seta(ctx,x0,y0,x1,y1,lw,rot,trac){ const a=Math.atan2(y1-y0,x1-x0),L=Math.hypot(x1-x0,y1-y0); if(L<4) return;
    ctx.strokeStyle='#111'; ctx.fillStyle='#111'; ctx.lineWidth=lw; ctx.setLineDash(trac?[9,7]:[]);
    ctx.beginPath(); ctx.moveTo(x0,y0); ctx.lineTo(x1-Math.cos(a)*lw*2.4,y1-Math.sin(a)*lw*2.4); ctx.stroke(); ctx.setLineDash([]); const h=lw*3.4;
    ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x1-h*Math.cos(a-.45),y1-h*Math.sin(a-.45)); ctx.lineTo(x1-h*Math.cos(a+.45),y1-h*Math.sin(a+.45)); ctx.closePath(); ctx.fill();
    if(rot){ ctx.font=`800 ${Math.max(14,lw*4.5)}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillText(rot,x1+Math.cos(a)*18,y1+Math.sin(a)*18-(Math.abs(Math.sin(a))<.3?14:0)); } }
  function forcas(){ const N=m*g;
    if(!atr) return {fat:0,tipo:''};
    if(Math.abs(v)<1e-6){ if(Math.abs(F)<=mue*N+1e-9) return {fat:-F,tipo:'estático'}; return {fat:-Math.sign(F)*muc*N,tipo:'cinético'}; }
    return {fat:-Math.sign(v)*muc*N,tipo:'cinético'}; }
  function passo(dt){ const fr=forcas(); fat=fr.fat; let a=(F+fat)/m; const v1=v+a*dt;
    if(atr && v!==0 && Math.sign(v1)!==Math.sign(v)){ v=0; } else v=v1;
    if(atr && Math.abs(v)<1e-6){ v=0; const f2=forcas(); fat=f2.fat; }
    v=Math.max(-30,Math.min(30,v)); x+=v*dt; }
  function draw(){
    const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width,h=r.height; ctx.clearRect(0,0,w,h);
    const chao=h*.72, k=w/16, off=((x*k)%(2*k)+2*k)%(2*k);
    ctx.fillStyle=atr?'#c9b79c':'#cfe9ff'; ctx.fillRect(0,chao,w,h-chao); ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(0,chao); ctx.lineTo(w,chao); ctx.stroke();
    ctx.strokeStyle='rgba(0,0,0,.35)'; ctx.lineWidth=2; for(let px=-off;px<w+2*k;px+=2*k){ ctx.beginPath(); ctx.moveTo(px,chao); ctx.lineTo(px-18,h); ctx.stroke(); }
    ctx.fillStyle='#111'; ctx.font=`700 ${Math.max(12,w/60)}px ${css('--font-body')}`; ctx.textAlign='left'; ctx.textBaseline='top';
    ctx.fillText(atr?'chão com atrito':'gelo: sem atrito',10,chao+8);
    const bw=Math.min(w*.16,130), bh=bw*.75, bx=w/2-bw/2, by=chao-bh, cx=w/2, cy=by+bh/2, lw=Math.max(3,w/240), E=Math.min(4.5,(w*.42)/40);
    ctx.fillStyle='#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=4; ctx.fillRect(bx,by,bw,bh); ctx.strokeRect(bx,by,bw,bh);
    ctx.fillStyle='#111'; ctx.font=`800 ${bw*.2}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillText(m+' kg',cx,cy);
    if(F) seta(ctx,F>0?bx+bw:bx,cy,(F>0?bx+bw:bx)+F*E,cy,lw,'F');
    if(fat) seta(ctx,F>0||(F===0&&v>0)?bx:bx+bw,chao-6,(F>0||(F===0&&v>0)?bx:bx+bw)+fat*E,chao-6,lw,'Fat');
    if(pn){ const Lp=Math.min(h*.3,m*g*E*.6); seta(ctx,cx-bw*.2,cy,cx-bw*.2,cy+Lp,lw,'P'); seta(ctx,cx+bw*.2,cy,cx+bw*.2,cy-Lp,lw,'N'); }
    const FR=F+fat; if(Math.abs(FR)>1e-6) seta(ctx,cx,h*.2,cx+FR*E,h*.2,lw*1.1,'FR',true);
    if(Math.abs(v)>.05){ ctx.strokeStyle='#ff4f3a'; ctx.lineWidth=lw; const L=Math.sign(v)*Math.min(w*.2,Math.abs(v)*8); const yv=h*.08; ctx.beginPath(); ctx.moveTo(cx,yv); ctx.lineTo(cx+L,yv); ctx.stroke(); ctx.fillStyle='#ff4f3a'; ctx.beginPath(); ctx.moveTo(cx+L+Math.sign(v)*10,yv); ctx.lineTo(cx+L,yv-7); ctx.lineTo(cx+L,yv+7); ctx.fill(); ctx.font=`800 ${Math.max(14,lw*4.5)}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillText('v',cx+L+26*Math.sign(v),yv); }
    const fr=forcas();
    q('leitura').innerHTML=`<span>F = ${fmt(F)} N</span>`+(atr?`<span>atrito = ${fmt(Math.abs(fat))} N${fr.tipo?' ('+fr.tipo+')':''}</span>`:'')+`<span><strong>F<sub>R</sub> = ${fmt(FR)} N</strong></span><span style="color:#11a36a"><strong>a = F<sub>R</sub>/m = ${fmt(FR/m)} m/s²</strong></span><span style="color:#ff4f3a">v = ${fmt(v)} m/s</span>`+(pn?`<span>P = N = ${fmt(m*g)} N</span>`:'');
    if(gf) grafico();
  }
  function grafico(){ const r=gf.getBoundingClientRect(), d=window.devicePixelRatio||1; gf.width=Math.max(1,Math.round(r.width*d)); gf.height=Math.max(1,Math.round(r.height*d));
    const ctx=gf.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width,h=r.height, L=40,B=28,T=22, N=m*g, mx=60, my=Math.max(30,mue*N*1.2);
    const X=f=>L+(w-L-10)*f/mx, Y=a=>h-B-(h-B-T)*a/my; ctx.clearRect(0,0,w,h);
    ctx.font=`700 ${Math.max(11,w/28)}px ${css('--font-body')}`; ctx.fillStyle='#111'; ctx.textAlign='left'; ctx.textBaseline='top'; ctx.fillText('atrito (N) × força aplicada (N)',L,2);
    ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.moveTo(L,T); ctx.lineTo(L,h-B); ctx.lineTo(w-6,h-B); ctx.stroke();
    ctx.fillStyle=css('--sim-muted'); ctx.textAlign='center'; for(let f=0;f<=mx;f+=20) ctx.fillText(f,X(f),h-B+4);
    ctx.textAlign='right'; ctx.textBaseline='middle'; [mue*N,muc*N].forEach(a=>{ ctx.fillText(fmt(a),L-4,Y(a)); ctx.strokeStyle=css('--sim-grid'); ctx.beginPath(); ctx.moveTo(L,Y(a)); ctx.lineTo(w-6,Y(a)); ctx.stroke(); });
    ctx.fillStyle='#111'; pts.forEach(p=>{ ctx.beginPath(); ctx.arc(X(p[0]),Y(p[1]),4.5,0,7); ctx.fill(); }); }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts; for(let i=0;i<4;i++) passo(dt/4); draw(); requestAnimationFrame(loop); }
  function marca(){ if(!gf||!atr||F<0) return; const fr=forcas(); const p=[F,Math.abs(fr.fat)]; if(!pts.some(z=>z[0]===p[0]&&Math.abs(z[1]-p[1])<1e-6)) pts.push(p); }
  q('F').oninput=()=>{ F=+q('F').value; q('o-F').textContent=F+' N'; marca(); };
  q('m').oninput=()=>{ m=+q('m').value; q('o-m').textContent=m+' kg'; pts=[]; };
  q('atrito').onclick=()=>{ atr=!atr; q('atrito').classList.toggle('primary',atr); pts=[]; };
  if(q('pn')) q('pn').onclick=()=>{ pn=!pn; q('pn').classList.toggle('primary',pn); };
  q('zero').onclick=()=>{ F=0; q('F').value=0; q('o-F').textContent='0 N'; marca(); };
  q('reset').onclick=()=>{ F=0; v=0; x=0; q('F').value=0; q('o-F').textContent='0 N'; pts=[]; };
  if(root.hasAttribute('data-atrito-ligado')){ atr=true; q('atrito').classList.add('primary'); }
  requestAnimationFrame(loop);
});
