/* =====================================================================
   circuito.js — três lâmpadas iguais em série, em paralelo ou misto
   Lâmpadas tratadas como resistores de 10 Ω (simplificação: R constante).
   Toque numa lâmpada para "queimá-la" (circuito aberto naquele ramo) ou
   trocá-la. Brilho proporcional à potência P = R·i². Mostra corrente e
   tensão em cada lâmpada e a corrente total da bateria.
   Na página: [data-circuito] com canvas [data-ci-cena], botões
   [data-ci-tipo="serie"|"paralelo"|"misto"], range [data-ci-u] (V),
   saída [data-ci-o-u] e [data-ci-leitura].
   ===================================================================== */
document.querySelectorAll('[data-circuito]').forEach(root=>{
  const q=s=>root.querySelector('[data-ci-'+s+']'), cv=q('cena'), P=2*Math.PI, R=10;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let tipo='serie', U=12, ok=[true,true,true], posL=[];
  const fmt=(x,k=2)=>x.toLocaleString('pt-BR',{maximumFractionDigits:k});
  function resolve(){ const i=[0,0,0], u=[0,0,0]; let it=0;
    if(tipo==='serie'){ if(ok.every(Boolean)){ it=U/(3*R); i.fill(it); u.fill(it*R); } }
    else if(tipo==='paralelo'){ ok.forEach((o,k)=>{ if(o){ i[k]=U/R; u[k]=U; it+=U/R; } }); }
    else { if(ok[0]){ const ram=[1,2].filter(k=>ok[k]); if(ram.length){ const Rp=R/ram.length; it=U/(R+Rp); i[0]=it; u[0]=it*R; ram.forEach(k=>{ u[k]=it*Rp; i[k]=u[k]/R; }); } } }
    return {i,u,it}; }
  function lamp(ctx,x,y,k,res,fs){ const p=R*res.i[k]**2, b=Math.min(1,p/(U*U/R)); if(b>0.001){ const g=ctx.createRadialGradient(x,y,4,x,y,58); g.addColorStop(0,`rgba(255,210,63,${.25+.75*b})`); g.addColorStop(1,'rgba(255,210,63,0)'); ctx.fillStyle=g; ctx.beginPath(); ctx.arc(x,y,58,0,P); ctx.fill(); }
    ctx.fillStyle=ok[k]?(b>0.001?`rgb(255,${Math.round(240-60*(1-b))},${Math.round(120*(1-b))})`:'#eee'):'#999'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(x,y,18,0,P); ctx.fill(); ctx.stroke();
    if(!ok[k]){ ctx.strokeStyle='#ff4f3a'; ctx.beginPath(); ctx.moveTo(x-12,y-12); ctx.lineTo(x+12,y+12); ctx.moveTo(x+12,y-12); ctx.lineTo(x-12,y+12); ctx.stroke(); }
    ctx.fillStyle='#111'; ctx.textAlign='center'; ctx.fillText('L'+(k+1),x,y+5); ctx.font=`600 ${fs*.85}px ${css('--font-body')}`; ctx.fillText(ok[k]?`${fmt(res.i[k])} A · ${fmt(res.u[k],1)} V`:'queimada',x,y+36); ctx.font=`700 ${fs}px ${css('--font-body')}`; posL[k]=[x,y]; }
  function fio(ctx,pts){ ctx.strokeStyle='#555'; ctx.lineWidth=4; ctx.beginPath(); pts.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y)); ctx.stroke(); }
  function draw(){ const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, h=r.height, fs=Math.max(12,Math.min(15,w/46));
    ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h); ctx.font=`700 ${fs}px ${css('--font-body')}`; const res=resolve();
    const x0=w*.1, x1=w*.9, yt=h*.2, yb=h*.85, xb=x0;
    if(tipo==='serie'){ fio(ctx,[[xb,yb],[xb,yt],[x1,yt],[x1,yb],[xb,yb]]); [0,1,2].forEach(k=>lamp(ctx,x0+(x1-x0)*(k+1)/4,yt,k,res,fs)); }
    else if(tipo==='paralelo'){ fio(ctx,[[xb,yb],[xb,yt],[x1,yt],[x1,yb],[xb,yb]]); const xs=[.35,.6,.85].map(f=>x0+(x1-x0)*f); xs.forEach(x=>fio(ctx,[[x,yt],[x,yb]])); xs.forEach((x,k)=>lamp(ctx,x,(yt+yb)/2,k,res,fs)); }
    else { fio(ctx,[[xb,yb],[xb,yt],[x1,yt],[x1,yb],[xb,yb]]); const xm=x0+(x1-x0)*.62, xn=x0+(x1-x0)*.88; fio(ctx,[[xm,yt],[xm,yb]]); fio(ctx,[[xn,yt],[xn,yb]]);
      ctx.fillStyle='#fffaf0'; ctx.fillRect(x1-3,yt+3,6,yb-yt-6); lamp(ctx,x0+(x1-x0)*.3,yt,0,res,fs); lamp(ctx,xm,(yt+yb)/2,1,res,fs); lamp(ctx,xn,(yt+yb)/2,2,res,fs); }
    // bateria
    ctx.fillStyle='#fffaf0'; ctx.fillRect(xb-14,(yt+yb)/2-22,28,44); ctx.strokeStyle='#111'; ctx.lineWidth=4; ctx.beginPath(); ctx.moveTo(xb-18,(yt+yb)/2-8); ctx.lineTo(xb+18,(yt+yb)/2-8); ctx.stroke(); ctx.lineWidth=7; ctx.beginPath(); ctx.moveTo(xb-10,(yt+yb)/2+8); ctx.lineTo(xb+10,(yt+yb)/2+8); ctx.stroke();
    ctx.fillStyle='#111'; ctx.textAlign='left'; ctx.fillText(U+' V',xb+22,(yt+yb)/2+5); ctx.fillText('toque numa lâmpada para queimá-la ou trocá-la',8,h-6);
    const Req=res.it>0?U/res.it:Infinity;
    q('leitura').innerHTML=`<span>Corrente total na bateria: <strong>${fmt(res.it)} A</strong>${isFinite(Req)?` · resistência equivalente: <strong>${fmt(Req,1)} Ω</strong>`:''}</span><span>${tipo==='serie'?'Série: a mesma corrente passa por todas; a tensão se divide. Uma queimada apaga todas.':tipo==='paralelo'?'Paralelo: todas ficam com a tensão da bateria; as correntes se somam. Uma queimada não apaga as outras.':'Misto: L1 em série com o par L2–L3, que está em paralelo.'}</span>`;
    q('o-u').textContent=U+' V'; root.querySelectorAll('[data-ci-tipo]').forEach(b=>b.classList.toggle('primary',b.dataset.ciTipo===tipo)); }
  cv.addEventListener('pointerdown',e=>{ const r=cv.getBoundingClientRect(), x=e.clientX-r.left, y=e.clientY-r.top; posL.forEach(([lx,ly],k)=>{ if(Math.hypot(x-lx,y-ly)<26) ok[k]=!ok[k]; }); draw(); });
  q('u').oninput=()=>{ U=+q('u').value; draw(); };
  root.querySelectorAll('[data-ci-tipo]').forEach(b=>b.onclick=()=>{ tipo=b.dataset.ciTipo; ok=[true,true,true]; draw(); });
  new ResizeObserver(draw).observe(cv); draw();
});
