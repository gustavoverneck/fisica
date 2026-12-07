/* =====================================================================
   mares.js — marés: dois "bojos" de água puxados pela Lua (e pelo Sol)
   Vista de cima, fora de escala e com os bojos exagerados. A Terra gira e
   leva a cidade (ponto vermelho) por baixo dos dois bojos: duas marés altas
   e duas baixas por dia. O Sol (à direita) faz bojos menores, cerca de
   metade. Lua nova ou cheia: efeitos somados (marés vivas). Quartos:
   efeitos em ângulo reto (marés mortas). O gráfico mostra a altura da água
   na cidade nos últimos dois dias. Simplificação: ignora o atraso diário de
   cerca de 50 min (a Lua fica parada no desenho).
   Na página: [data-mares] com canvas [data-ma-cena], canvas [data-ma-graf],
   range [data-ma-lua] (posição da Lua: 0 nova, 90 quarto, 180 cheia),
   saída [data-ma-o-lua], botão [data-ma-play] e [data-ma-leitura].
   ===================================================================== */
document.querySelectorAll('[data-mares]').forEach(root=>{
  const q=s=>root.querySelector('[data-ma-'+s+']'), cv=q('cena'), gf=q('graf'), AS=.46, P=2*Math.PI;
  let ang=0, t=0, run=true, last=null, hist=[];
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const altura=phi=>Math.cos(2*(phi-ang))+AS*Math.cos(2*phi);        // Sol na direção φ = 0
  const amp=()=>Math.hypot(Math.cos(2*ang)+AS,Math.sin(2*ang))/(1+AS); // 1 = maior possível
  function nomeLua(g){ return g<=10?'Lua nova':g>=170?'Lua cheia':Math.abs(g-90)<=10?'quarto (crescente ou minguante)':'entre as fases'; }
  function fit(c){ const r=c.getBoundingClientRect(),d=window.devicePixelRatio||1; c.width=Math.max(1,Math.round(r.width*d)); c.height=Math.max(1,Math.round(r.height*d)); const x=c.getContext('2d'); x.setTransform(d,0,0,d,0,0); return [x,r.width,r.height]; }
  function draw(){ let [ctx,w,h]=fit(cv); const fs=Math.max(12,Math.min(15,w/40)); ctx.font=`700 ${fs}px ${css('--font-body')}`;
    ctx.fillStyle='#1b1f3b'; ctx.fillRect(0,0,w,h);
    const cx=w*.4, cy=h/2, R=Math.min(w*.2,h*.22);
    // Sol
    ctx.fillStyle='#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(w+h*.12,cy,h*.24,0,P); ctx.fill(); ctx.stroke();
    ctx.fillStyle='#fff'; ctx.textAlign='right'; ctx.fillText('Sol (muito longe)',w-6,cy-h*.27);
    // água (bojos)
    ctx.fillStyle='#9fd4ff'; ctx.beginPath(); for(let i=0;i<=160;i++){ const p=i/160*P, rr=R*(1.14+.12*altura(p)); const x=cx+rr*Math.cos(p), y=cy-rr*Math.sin(p); i?ctx.lineTo(x,y):ctx.moveTo(x,y); } ctx.closePath(); ctx.fill();
    // Terra
    ctx.fillStyle='#2d5bff'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(cx,cy,R,0,P); ctx.fill(); ctx.stroke();
    ctx.fillStyle='#3fb36b'; ctx.beginPath(); ctx.ellipse(cx-R*.25,cy-R*.15,R*.35,R*.2,.5,0,P); ctx.fill(); ctx.beginPath(); ctx.ellipse(cx+R*.3,cy+R*.3,R*.22,R*.3,-.3,0,P); ctx.fill();
    // seta de rotação
    ctx.strokeStyle='#fff'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.arc(cx,cy,R*.55,-.3,-2.3,true); ctx.stroke();
    const ax=cx+R*.55*Math.cos(-2.3), ay=cy+R*.55*Math.sin(-2.3); ctx.fillStyle='#fff'; ctx.beginPath(); ctx.moveTo(ax-6,ay+2); ctx.lineTo(ax+5,ay-5); ctx.lineTo(ax+4,ay+7); ctx.fill();
    ctx.textAlign='center'; ctx.fillText('Terra gira',cx,cy+R*.1);
    // rótulos dos bojos (maré alta e baixa)
    const phiA=Math.atan2(Math.sin(2*ang),Math.cos(2*ang)+AS)/2;     // direção do bojo maior
    [[phiA,'maré alta'],[phiA+Math.PI,'maré alta'],[phiA+Math.PI/2,'maré baixa'],[phiA-Math.PI/2,'maré baixa']].forEach(([p,s])=>{
      const tw=ctx.measureText(s).width, rr=R*1.36, x=Math.max(tw/2+4,Math.min(w-tw/2-4,cx+(rr+tw/2+4)*Math.cos(p))), y=cy-(rr+fs*.7)*Math.sin(p); ctx.fillStyle=s==='maré alta'?'#9fd4ff':'rgba(255,255,255,.6)'; ctx.fillText(s,x,y+fs*.35); });
    // Lua
    const lr=R*.22, lx=cx+Math.min(R*2.6,w*.74-cx)*Math.cos(ang), ly=cy-Math.min(R*2.6,cy-lr-fs-10)*Math.sin(ang);
    ctx.fillStyle='#ddd'; ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.arc(lx,ly,lr,0,P); ctx.fill(); ctx.stroke();
    ctx.fillStyle='#fff'; ctx.fillText('Lua',lx,ly-lr-6);
    // cidade
    const phiC=t*P, px=cx+R*Math.cos(phiC), py=cy-R*Math.sin(phiC);
    ctx.fillStyle='#ff4f3a'; ctx.beginPath(); ctx.arc(px,py,7,0,P); ctx.fill(); ctx.stroke();
    const tx=cx+R*.68*Math.cos(phiC), ty=cy-R*.68*Math.sin(phiC)+fs*.35; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.strokeText('cidade',tx,ty); ctx.fillStyle='#fff'; ctx.fillText('cidade',tx,ty); ctx.textAlign='left';
    // leitura
    const g=Math.round(ang*180/Math.PI), a=amp(), hc=altura(phiC), dh=altura(phiC+.02)-hc;
    const agora=hc>.55*(1+AS)*a?'maré alta':hc<-.55*(1+AS)*a+((1-a)*0)?'maré baixa':dh>0?'maré enchendo':'maré vazando';
    const tipo=a>.9?'<strong>marés vivas</strong> (Sol e Lua alinhados: efeitos somados)':a<.5?'<strong>marés mortas</strong> (Sol e Lua em ângulo reto)':'marés intermediárias';
    q('leitura').innerHTML=`<span>Na cidade agora: <strong>${agora}</strong></span><span>${tipo}</span><span>tamanho da maré: ${Math.round(a*100)}% do máximo</span>`;
    // gráfico
    let [gc,gw,gh]=fit(gf); const gfs=Math.max(11,Math.min(13,gw/30)); gc.font=`700 ${gfs}px ${css('--font-body')}`; gc.clearRect(0,0,gw,gh);
    const L=48, Rr=gw-6, T0=gfs+6, B=gh-gfs-6, Y=v=>(T0+B)/2-v/(1+AS)*(B-T0)/2, Xt=tt=>L+(Rr-L)*(1-(t-tt)/2);
    gc.strokeStyle='#ccc'; gc.lineWidth=1; gc.beginPath(); gc.moveTo(L,(T0+B)/2); gc.lineTo(Rr,(T0+B)/2); gc.stroke();
    gc.fillStyle='#555'; gc.textAlign='right'; gc.fillText('alta',L-4,T0+gfs); gc.fillText('baixa',L-4,B);
    gc.textAlign='center'; for(let k=Math.ceil(t-2);k<=t;k++){ if(k<=0) continue; const x=Xt(k); gc.strokeStyle='#ddd'; gc.beginPath(); gc.moveTo(x,T0); gc.lineTo(x,B); gc.stroke(); gc.fillText(k+' dia'+(k>1?'s':''),x,gh-3); }
    gc.strokeStyle='#2d5bff'; gc.lineWidth=3; gc.beginPath(); let ini=true; hist.forEach(([tt,v])=>{ if(tt<t-2) return; const x=Xt(tt); ini?gc.moveTo(x,Y(v)):gc.lineTo(x,Y(v)); ini=false; }); gc.stroke();
    gc.fillStyle='#ff4f3a'; gc.beginPath(); gc.arc(Rr,Y(hc),5,0,P); gc.fill();
    gc.fillStyle='#111'; gc.textAlign='left'; gc.fillText('altura da água na cidade',L,gfs); }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts;
    if(run){ t+=dt/6; hist.push([t,altura(t*P)]); while(hist.length&&hist[0][0]<t-2.05) hist.shift(); } draw(); requestAnimationFrame(loop); }
  q('lua').oninput=()=>{ ang=+q('lua').value*Math.PI/180; q('o-lua').textContent=nomeLua(+q('lua').value); hist=[]; };
  q('play').onclick=()=>{ run=!run; q('play').textContent=run?'❚❚ Pausar':'▶ Continuar'; };
  q('o-lua').textContent=nomeLua(0); requestAnimationFrame(loop);
});
