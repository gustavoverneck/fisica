/* =====================================================================
   expansao.js — expansão do Universo e lei de Hubble-Lemaître
   Galáxias espalhadas num "tecido" (a grade) que estica: todas as
   distâncias crescem na mesma proporção. A vista fica centrada na galáxia
   escolhida como "a nossa"; as setas mostram a velocidade com que cada
   outra se afasta dela (proporcional à distância). Trocando a galáxia de
   referência, o resultado é o mesmo: não há centro. O gráfico mostra
   velocidade × distância (uma reta: v = H·d). Fora de escala.
   Na página: [data-expansao] com canvas [data-ex-cena], canvas
   [data-ex-graf], botões [data-ex-ref="0".."2"], [data-ex-play] e
   [data-ex-leitura].
   ===================================================================== */
document.querySelectorAll('[data-expansao]').forEach(root=>{
  const q=s=>root.querySelector('[data-ex-'+s+']'), cv=q('cena'), gf=q('graf'), P=2*Math.PI;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const NOMES=['A','B','C'], CORES=['#ffd23f','#7ccf6a','#ff9f43'];
  let gal=[], ref=0, esc=1, run=true, last=null;
  let seed=7; const rnd=()=>{ seed=(seed*16807)%2147483647; return seed/2147483647; };
  for(let i=0;i<34;i++) gal.push({x:rnd()*2-1, y:rnd()*2-1, rot:rnd()*P});
  gal[0]={x:-.35,y:.1,rot:0,n:0}; gal[1]={x:.4,y:-.3,rot:1,n:1}; gal[2]={x:.15,y:.55,rot:2,n:2};
  function fit(c){ const r=c.getBoundingClientRect(),d=window.devicePixelRatio||1; c.width=Math.max(1,Math.round(r.width*d)); c.height=Math.max(1,Math.round(r.height*d)); const x=c.getContext('2d'); x.setTransform(d,0,0,d,0,0); return [x,r.width,r.height]; }
  function galaxia(ctx,x,y,r,rot,cor){ ctx.save(); ctx.translate(x,y); ctx.rotate(rot); ctx.strokeStyle=cor; ctx.lineWidth=2;
    ctx.beginPath(); for(let t=0;t<P*1.3;t+=.2){ const rr=r*t/(P*1.3); const px=rr*Math.cos(t), py=rr*Math.sin(t)*.6; t?ctx.lineTo(px,py):ctx.moveTo(px,py);} ctx.stroke();
    ctx.beginPath(); for(let t=0;t<P*1.3;t+=.2){ const rr=r*t/(P*1.3); const px=-rr*Math.cos(t), py=-rr*Math.sin(t)*.6; t?ctx.lineTo(px,py):ctx.moveTo(px,py);} ctx.stroke();
    ctx.fillStyle=cor; ctx.beginPath(); ctx.arc(0,0,r*.25,0,P); ctx.fill(); ctx.restore(); }
  function seta(ctx,x1,y1,x2,y2){ const a=Math.atan2(y2-y1,x2-x1), L=Math.hypot(x2-x1,y2-y1); if(L<4) return; ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x2,y2); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x2,y2); ctx.lineTo(x2-8*Math.cos(a-.4),y2-8*Math.sin(a-.4)); ctx.lineTo(x2-8*Math.cos(a+.4),y2-8*Math.sin(a+.4)); ctx.fill(); }
  function draw(){ let [ctx,w,h]=fit(cv); const fs=Math.max(12,Math.min(15,w/40)); ctx.font=`700 ${fs}px ${css('--font-body')}`;
    ctx.fillStyle='#1b1f3b'; ctx.fillRect(0,0,w,h); const S=Math.min(w,h)*.36*esc, cx=w/2, cy=h/2, R=gal[ref];
    const X=g=>cx+(g.x-R.x)*S, Y=g=>cy+(g.y-R.y)*S;
    ctx.strokeStyle='rgba(255,255,255,.12)'; ctx.lineWidth=1; for(let k=-8;k<=8;k++){ const gx=cx+(k*.25-R.x)*S, gy=cy+(k*.25-R.y)*S; ctx.beginPath(); ctx.moveTo(gx,0); ctx.lineTo(gx,h); ctx.stroke(); ctx.beginPath(); ctx.moveTo(0,gy); ctx.lineTo(w,gy); ctx.stroke(); }
    ctx.strokeStyle='rgba(255,79,58,.9)'; ctx.fillStyle='rgba(255,79,58,.9)'; ctx.lineWidth=2;
    gal.forEach((g,i)=>{ if(i===ref) return; const x=X(g), y=Y(g); seta(ctx,x,y,x+(x-cx)*.3,y+(y-cy)*.3); });
    gal.forEach((g,i)=>{ const x=X(g), y=Y(g); if(x<-20||x>w+20||y<-20||y>h+20) return; galaxia(ctx,x,y,i<3?13:8,g.rot,i<3?CORES[i]:'#c9b8ff'); });
    for(let i=0;i<3;i++){ const x=X(gal[i]), y=Y(gal[i]); ctx.fillStyle='#fff'; ctx.textAlign='center'; ctx.fillText(i===ref?NOMES[i]+' (a nossa)':NOMES[i],x,y-18); }
    ctx.textAlign='left'; ctx.fillStyle='#fff'; ctx.fillText('setas vermelhas: velocidade de afastamento vista de '+NOMES[ref],8,h-8);
    q('leitura').innerHTML=`<span>Vista a partir da galáxia <strong>${NOMES[ref]}</strong>: todas as outras se afastam.</span><span>Quanto mais longe, mais rápido. Troque a referência: o resultado é o mesmo. <strong>Não há centro.</strong></span>`;
    let [gc,gw,gh]=fit(gf); const gfs=Math.max(11,Math.min(13,gw/30)); gc.font=`700 ${gfs}px ${css('--font-body')}`; gc.clearRect(0,0,gw,gh);
    const L=14, B=gh-gfs*1.8, T=gfs+6, Rr=gw-8; gc.strokeStyle='#111'; gc.lineWidth=1.5; gc.beginPath(); gc.moveTo(L,T-2); gc.lineTo(L,B); gc.lineTo(Rr,B); gc.stroke();
    gc.fillStyle='#555'; gc.fillText('velocidade de afastamento',L+4,T-2); gc.textAlign='right'; gc.fillText('distância →',Rr,gh-2); gc.textAlign='left';
    const DM=1.6; gal.forEach((g,i)=>{ if(i===ref) return; const d=Math.hypot(g.x-R.x,g.y-R.y); if(d>DM) return; const x=L+(Rr-L)*d/DM, y=B-(B-T)*d/DM;
      gc.fillStyle=i<3?CORES[i]:'#8a7fd1'; gc.strokeStyle='#111'; gc.lineWidth=1; gc.beginPath(); gc.arc(x,y,i<3?6:4,0,P); gc.fill(); gc.stroke(); });
    gc.strokeStyle='#ff4f3a'; gc.setLineDash([5,4]); gc.beginPath(); gc.moveTo(L,B); gc.lineTo(Rr,T); gc.stroke(); gc.setLineDash([]);
    gc.fillStyle='#ff4f3a'; gc.fillText('v = H · d',L+(Rr-L)*.62,B-(B-T)*.62-6); }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts; if(run){ esc*=1+dt*.06; if(esc>2.2) esc=1; } draw(); requestAnimationFrame(loop); }
  root.querySelectorAll('[data-ex-ref]').forEach(b=>b.onclick=()=>{ ref=+b.dataset.exRef; root.querySelectorAll('[data-ex-ref]').forEach(x=>x.classList.toggle('primary',x===b)); });
  q('play').onclick=()=>{ run=!run; q('play').textContent=run?'❚❚ Pausar':'▶ Continuar'; };
  requestAnimationFrame(loop);
});
