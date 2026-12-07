/* =====================================================================
   mares.js — marés: dois "bojos" de água, puxados pela Lua (e pelo Sol)
   Vista de cima, fora de escala. O oceano forma dois bojos alinhados com a
   Lua; o Sol produz bojos menores (cerca de metade). Alinhados (lua nova ou
   cheia): sizígia, marés de maior amplitude. Em ângulo reto (quartos):
   quadratura, menor amplitude. Um ponto (a cidade) gira com a Terra; o
   gráfico mostra a altura da água ali ao longo de dois dias.
   Na página: [data-mares] com canvas [data-ma-cena], canvas [data-ma-graf],
   range [data-ma-lua] (ângulo Lua–Sol, 0–180°), saída [data-ma-o-lua],
   botão [data-ma-play] e [data-ma-leitura].
   ===================================================================== */
document.querySelectorAll('[data-mares]').forEach(root=>{
  const q=s=>root.querySelector('[data-ma-'+s+']'), cv=q('cena'), gf=q('graf'), AS=.46;
  let ang=0, t=0, run=true, last=null, hist=[];
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const altura=(phi)=>Math.cos(2*(phi-ang))+AS*Math.cos(2*(phi-0));   // Sol na direção φ = 0 (direita)
  function fit(c){ const r=c.getBoundingClientRect(),d=window.devicePixelRatio||1; c.width=Math.max(1,Math.round(r.width*d)); c.height=Math.max(1,Math.round(r.height*d)); const x=c.getContext('2d'); x.setTransform(d,0,0,d,0,0); return [x,r.width,r.height]; }
  function draw(){ let [ctx,w,h]=fit(cv); ctx.clearRect(0,0,w,h); ctx.fillStyle='#1b1f3b'; ctx.fillRect(0,0,w,h);
    const cx=w*.45, cy=h/2, R=Math.min(w,h)*.22;
    ctx.fillStyle='#ffd23f'; ctx.beginPath(); ctx.arc(w-14,cy,28,0,7); ctx.fill(); ctx.fillStyle='#fff'; ctx.font=`700 ${Math.max(11,w/60)}px ${css('--font-body')}`; ctx.textAlign='right'; ctx.fillText('Sol (longe)',w-46,cy-34);
    ctx.fillStyle='#9fd4ff'; ctx.beginPath(); for(let i=0;i<=120;i++){ const p=i/120*2*Math.PI, rr=R*(1.12+.1*altura(p)); const x=cx+rr*Math.cos(p), y=cy-rr*Math.sin(p); i?ctx.lineTo(x,y):ctx.moveTo(x,y); } ctx.closePath(); ctx.fill();
    ctx.fillStyle='#2d5bff'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(cx,cy,R,0,7); ctx.fill(); ctx.stroke();
    ctx.fillStyle='#7ccf6a'; ctx.beginPath(); ctx.ellipse(cx-R*.2,cy-R*.1,R*.35,R*.2,.5,0,7); ctx.fill();
    const lx=cx+R*2.1*Math.cos(ang), ly=cy-R*2.1*Math.sin(ang); ctx.fillStyle='#ddd'; ctx.beginPath(); ctx.arc(lx,ly,R*.22,0,7); ctx.fill(); ctx.stroke();
    ctx.fillStyle='#fff'; ctx.textAlign='center'; ctx.fillText('Lua',lx,ly-R*.3);
    const phiC=t*2*Math.PI; const px=cx+R*Math.cos(phiC), py=cy-R*Math.sin(phiC); ctx.fillStyle='#ff4f3a'; ctx.beginPath(); ctx.arc(px,py,6,0,7); ctx.fill(); ctx.stroke();
    const g=Math.round(ang*180/Math.PI), tipo=(g<20||g>160)?'sizígia: marés de maior amplitude (Lua nova ou cheia)':(g>70&&g<110)?'quadratura: marés de menor amplitude (quartos)':'situação intermediária';
    q('leitura').innerHTML=`<span><strong>${tipo}</strong></span><span>ponto vermelho: a cidade, girando com a Terra</span>`;
    let [gc,gw,gh]=fit(gf); gc.clearRect(0,0,gw,gh); const L=10, Y=v=>gh/2+9-v/(1+AS)*(gh*.36);
    gc.strokeStyle='#999'; gc.lineWidth=1; gc.beginPath(); gc.moveTo(L,gh/2+9); gc.lineTo(gw-4,gh/2+9); gc.stroke();
    gc.strokeStyle='#2d5bff'; gc.lineWidth=3; gc.beginPath(); hist.forEach((v,i)=>{ const x=L+(gw-L-4)*i/400; i?gc.lineTo(x,Y(v)):gc.moveTo(x,Y(v)); }); gc.stroke();
    gc.fillStyle='#111'; gc.font=`700 ${Math.max(11,gw/32)}px ${css('--font-body')}`; gc.textAlign='left'; gc.fillText('nível da água na cidade (2 dias)',L,14); }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts;
    if(run){ t+=dt/3; hist.push(altura(t*2*Math.PI)); if(hist.length>400) hist.shift(); } draw(); requestAnimationFrame(loop); }
  q('lua').oninput=()=>{ ang=+q('lua').value*Math.PI/180; q('o-lua').textContent=q('lua').value+'°'; hist=[]; };
  q('play').onclick=()=>{ run=!run; q('play').textContent=run?'❚❚ Pausar':'▶ Continuar'; };
  requestAnimationFrame(loop);
});
