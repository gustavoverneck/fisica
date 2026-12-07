/* =====================================================================
   fio.js — pedra presa num fio girando em movimento circular uniforme
   Visto de cima. Ajuste raio R, frequência f e massa m. Mostra a velocidade
   (vermelho, tangente) e a força centrípeta (preto, para o centro), além de
   período, frequência, velocidade angular, velocidade e força.
   "Cortar o fio": a pedra segue em linha reta pela tangente (1ª lei).
   Na página: [data-fio] com canvas [data-fi-cena], ranges [data-fi-r],
   [data-fi-f], [data-fi-m], saídas [data-fi-o-*], botões [data-fi-cortar],
   [data-fi-reset], [data-fi-rastro] e [data-fi-leitura]. Câmera lenta: 1/4.
   ===================================================================== */
document.querySelectorAll('[data-fio]').forEach(root=>{
  const q=s=>root.querySelector('[data-fi-'+s+']'), cv=q('cena'), LENTO=.25;
  let R=1,f=1,m=.5,th=0,cortado=null,last=null,rastro=false,pts=[];
  const fmt=(n,c=2)=>(Math.abs(n)<.005?0:n).toLocaleString('pt-BR',{maximumFractionDigits:c});
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  function seta(ctx,x0,y0,x1,y1,cor,lw,rot){ const a=Math.atan2(y1-y0,x1-x0),L=Math.hypot(x1-x0,y1-y0); if(L<4) return; ctx.strokeStyle=cor; ctx.fillStyle=cor; ctx.lineWidth=lw;
    ctx.beginPath(); ctx.moveTo(x0,y0); ctx.lineTo(x1-Math.cos(a)*lw*2.2,y1-Math.sin(a)*lw*2.2); ctx.stroke(); const h=lw*3.3;
    ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x1-h*Math.cos(a-.45),y1-h*Math.sin(a-.45)); ctx.lineTo(x1-h*Math.cos(a+.45),y1-h*Math.sin(a+.45)); ctx.closePath(); ctx.fill();
    if(rot){ ctx.font=`800 ${Math.max(13,lw*4)}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillText(rot,x1+Math.cos(a)*16,y1+Math.sin(a)*16); } }
  function draw(){ const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width,h=r.height; ctx.clearRect(0,0,w,h);
    const cx=w/2, cy=h/2, k=Math.min(w,h)*.46/1.5, lw=Math.max(3,Math.min(w,h)/100);
    ctx.strokeStyle=css('--sim-grid')||'#ddd'; ctx.setLineDash([6,6]); ctx.lineWidth=2; ctx.beginPath(); ctx.arc(cx,cy,R*k,0,7); ctx.stroke(); ctx.setLineDash([]);
    if(rastro&&pts.length>1){ ctx.strokeStyle='rgba(45,91,255,.5)'; ctx.lineWidth=2; ctx.beginPath(); pts.forEach((p,i)=>i?ctx.lineTo(cx+p[0]*k,cy-p[1]*k):ctx.moveTo(cx+p[0]*k,cy-p[1]*k)); ctx.stroke(); }
    const v=2*Math.PI*R*f; let px,py,tx,ty;
    if(cortado){ px=cortado.x; py=cortado.y; tx=cortado.tx; ty=cortado.ty; }
    else { px=R*Math.cos(th); py=R*Math.sin(th); tx=-Math.sin(th); ty=Math.cos(th); }
    const X=cx+px*k, Y=cy-py*k;
    ctx.fillStyle='#111'; ctx.beginPath(); ctx.arc(cx,cy,6,0,7); ctx.fill();
    if(!cortado){ ctx.strokeStyle='#8a5a2b'; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(cx,cy); ctx.lineTo(X,Y); ctx.stroke(); }
    const Lv=Math.min(k*1.1,v*k*.12), Fc=m*v*v/R;
    seta(ctx,X,Y,X+tx*Lv,Y-ty*Lv,'#ff4f3a',lw,'v');
    if(!cortado){ const LF=Math.min(R*k*.85,24+Fc*k*.03); seta(ctx,X,Y,X-px/R*LF,Y+py/R*LF,'#111',lw,'F'); }
    const rp=8+m*10; ctx.fillStyle='#999'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(X,Y,rp,0,7); ctx.fill(); ctx.stroke();
    q('leitura').innerHTML=`<span>T = ${fmt(1/f)} s</span><span>f = ${fmt(f,1)} Hz</span><span>ω = 2πf = ${fmt(2*Math.PI*f)} rad/s</span><span style="color:#ff4f3a">v = 2πR·f = ${fmt(v)} m/s</span><span>a<sub>cp</sub> = v²/R = ${fmt(v*v/R,1)} m/s²</span><span><strong>F<sub>cp</sub> = m·v²/R = ${fmt(Fc,1)} N</strong></span>`+(cortado?'<span style="color:#ff4f3a"><strong>fio cortado: segue em linha reta</strong></span>':''); }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000)*LENTO; last=ts;
    if(cortado){ const v=2*Math.PI*R*f; cortado.x+=cortado.tx*v*dt; cortado.y+=cortado.ty*v*dt; if(Math.hypot(cortado.x,cortado.y)>2.2) { reset(); } }
    else { th+=2*Math.PI*f*dt; }
    const p=cortado?[cortado.x,cortado.y]:[R*Math.cos(th),R*Math.sin(th)]; if(rastro){ pts.push(p); if(pts.length>400) pts.shift(); }
    draw(); requestAnimationFrame(loop); }
  function reset(){ cortado=null; pts=[]; }
  [['r',' m'],['f',' Hz'],['m',' kg']].forEach(([n,u])=>q(n).oninput=()=>{ const v=+q(n).value; if(n==='r')R=v; if(n==='f')f=v; if(n==='m')m=v; q('o-'+n).textContent=String(v).replace('.',',')+u; reset(); });
  q('cortar').onclick=()=>{ if(cortado) return; cortado={x:R*Math.cos(th),y:R*Math.sin(th),tx:-Math.sin(th),ty:Math.cos(th)}; };
  q('reset').onclick=reset; q('rastro').onclick=()=>{ rastro=!rastro; pts=[]; q('rastro').classList.toggle('primary',rastro); };
  requestAnimationFrame(loop);
});
