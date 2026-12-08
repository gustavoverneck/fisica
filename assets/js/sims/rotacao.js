/* =====================================================================
   rotacao.js — curva de rotação de uma galáxia (matéria escura)
   À esquerda: galáxia vista de cima; cada estrela gira com a velocidade
   da curva escolhida. Duas estrelas marcadas: uma perto do centro e uma na
   borda. À direita (canvas do gráfico): velocidade × distância ao centro.
   "Previsão": só a massa que vemos (estrelas e gás), concentrada no centro:
   longe dele, as estrelas deveriam ser mais lentas, como os planetas
   distantes do Sol. "Observação": as estrelas da borda giram quase tão
   rápido quanto as de dentro (curva quase plana), como mediram Vera Rubin
   e Kent Ford. Valores ilustrativos, parecidos com os da Via Láctea.
   Na página: [data-rotacao] com canvas [data-ro-cena], canvas
   [data-ro-graf], botões [data-ro-modo="prev"|"obs"] e [data-ro-leitura].
   ===================================================================== */
document.querySelectorAll('[data-rotacao]').forEach(root=>{
  const q=s=>root.querySelector('[data-ro-'+s+']'), cv=q('cena'), gf=q('graf'), P=2*Math.PI, RMAX=60;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const a=6, vvRaw=r=>Math.sqrt((1-(1+r/a)*Math.exp(-r/a))/Math.max(r,.01));
  let k=0; for(let r=.5;r<RMAX;r+=.5) k=Math.max(k,vvRaw(r)); k=200/k;
  const vVis=r=>k*vvRaw(r), vHalo=r=>180*Math.sqrt(Math.max(0,1-(10/r)*Math.atan(r/10)));
  const vObs=r=>Math.hypot(vVis(r),vHalo(r));
  let modo='prev', last=null, est=[], R1=10, R2=50;
  for(let i=0;i<420;i++){ const r=Math.min(RMAX-1,-12*Math.log(1-Math.random()*.99)+1); est.push({r, th:Math.random()*P, c:Math.random()}); }
  est.push({r:R1,th:0,m:1},{r:R2,th:0,m:2});
  const v=r=>modo==='prev'?vVis(r):vObs(r);
  function fit(c){ const r=c.getBoundingClientRect(),d=window.devicePixelRatio||1; c.width=Math.max(1,Math.round(r.width*d)); c.height=Math.max(1,Math.round(r.height*d)); const x=c.getContext('2d'); x.setTransform(d,0,0,d,0,0); return [x,r.width,r.height]; }
  function draw(){ let [ctx,w,h]=fit(cv); const fs=Math.max(12,Math.min(15,w/32)); ctx.font=`700 ${fs}px ${css('--font-body')}`;
    ctx.fillStyle='#1b1f3b'; ctx.fillRect(0,0,w,h); const cx=w/2, cy=h/2, S=Math.min(w,h)*.47/RMAX;
    const g=ctx.createRadialGradient(cx,cy,0,cx,cy,S*14); g.addColorStop(0,'rgba(255,230,160,.9)'); g.addColorStop(1,'rgba(255,230,160,0)'); ctx.fillStyle=g; ctx.beginPath(); ctx.arc(cx,cy,S*14,0,P); ctx.fill();
    est.forEach(s=>{ const x=cx+s.r*S*Math.cos(s.th), y=cy-s.r*S*Math.sin(s.th);
      if(s.m){ ctx.fillStyle=s.m===1?'#ffd23f':'#ff4f3a'; ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.arc(x,y,7,0,P); ctx.fill(); ctx.stroke(); }
      else { ctx.fillStyle=s.c<.15?'#9fc3ff':s.c<.3?'#ffb3a8':'rgba(255,255,255,.75)'; ctx.fillRect(x-1,y-1,2.2,2.2); } });
    ctx.fillStyle='#fff'; ctx.fillText('GALÁXIA VISTA DE CIMA',8,fs+4);
    ctx.fillStyle='#ffd23f'; ctx.fillText('● estrela perto do centro',8,h-fs*1.6-4); ctx.fillStyle='#ff4f3a'; ctx.fillText('● estrela da borda',8,h-6);
    const v1=Math.round(v(R1)), v2=Math.round(v(R2));
    q('leitura').innerHTML=`<span><strong>${modo==='prev'?'Previsão: só a matéria que vemos':'Observação real'}</strong></span><span>perto do centro: ${v1} km/s · borda: ${v2} km/s</span><span>${modo==='prev'?'Longe do centro há pouca massa visível: a borda deveria girar mais devagar.':'A borda gira quase tão rápido quanto o centro: tem muito mais massa do que vemos.'}</span>`;
    // gráfico
    let [gc,gw,gh]=fit(gf); const gfs=Math.max(11,Math.min(13,gw/30)); gc.font=`700 ${gfs}px ${css('--font-body')}`; gc.clearRect(0,0,gw,gh);
    const L=40, B=gh-gfs*2.4, T=gfs+8, Rr=gw-8, X=r=>L+(Rr-L)*r/RMAX, Y=vv=>B-(B-T)*vv/260;
    gc.strokeStyle='#111'; gc.lineWidth=1.5; gc.beginPath(); gc.moveTo(L,T-4); gc.lineTo(L,B); gc.lineTo(Rr,B); gc.stroke();
    gc.fillStyle='#555'; gc.textAlign='right'; [0,100,200].forEach(t=>gc.fillText(t,L-4,Y(t)+4)); gc.textAlign='center'; [0,20,40,60].forEach(t=>gc.fillText(t,X(t),B+gfs+2));
    gc.fillText('distância ao centro (mil anos-luz)',(L+Rr)/2,gh-2); gc.textAlign='left'; gc.fillText('velocidade (km/s)',L+4,T-2);
    [[vVis,'#2d5bff','prevista (só o que vemos)','prev'],[vObs,'#ff4f3a','observada','obs']].forEach(([f,c,n,m],i)=>{
      gc.strokeStyle=c; gc.lineWidth=modo===m?4:2; gc.setLineDash(m==='prev'?[7,5]:[]); gc.beginPath(); for(let r=.5;r<=RMAX;r+=.5){ const x=X(r),y=Y(f(r)); r===.5?gc.moveTo(x,y):gc.lineTo(x,y); } gc.stroke(); gc.setLineDash([]);
      gc.fillStyle=c; gc.textAlign='right'; gc.fillText(n,Rr-4,Y(m==='prev'?vVis(RMAX):vObs(RMAX))+(m==='prev'?gfs+8:-10)); gc.textAlign='left'; });
    [[R1,'#ffd23f'],[R2,'#ff4f3a']].forEach(([r,c])=>{ gc.fillStyle=c; gc.strokeStyle='#111'; gc.lineWidth=2; gc.beginPath(); gc.arc(X(r),Y(v(r)),6,0,P); gc.fill(); gc.stroke(); }); }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts;
    est.forEach(s=>{ s.th+=dt*v(s.r)/s.r*0.035; }); draw(); requestAnimationFrame(loop); }
  root.querySelectorAll('[data-ro-modo]').forEach(b=>b.onclick=()=>{ modo=b.dataset.roModo; root.querySelectorAll('[data-ro-modo]').forEach(x=>x.classList.toggle('primary',x===b)); });
  requestAnimationFrame(loop);
});
