/* =====================================================================
   canhao.js — o canhão de Newton: quanto mais rápido, mais longe cai…
   até "cair em volta" da Terra (órbita). Gravidade real: GM = 3,986×10¹⁴
   m³/s², raio 6 371 km; o canhão está numa "montanha" exagerada de 600 km.
   Disparo horizontal com velocidade v (km/s). Trajetórias ficam desenhadas.
   Na página: [data-canhao] com canvas [data-cn-cena], range [data-cn-v],
   saída [data-cn-o-v], botões [data-cn-fogo], [data-cn-limpa], [data-cn-leitura].
   ===================================================================== */
document.querySelectorAll('[data-canhao]').forEach(root=>{
  const q=s=>root.querySelector('[data-cn-'+s+']'), cv=q('cena'), GM=3.986e14, RT=6.371e6, H=6e5, ACEL=900;
  let v=5, tiros=[], ativo=null, last=null;
  const cores=['#ff4f3a','#11a36a','#2d5bff','#b38f00','#9b59b6','#555'];
  const fmt=(n,c=1)=>n.toLocaleString('pt-BR',{maximumFractionDigits:c});
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  function draw(){ const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width,h=r.height; ctx.clearRect(0,0,w,h);
    ctx.fillStyle='#1b1f3b'; ctx.fillRect(0,0,w,h);
    const k=Math.min(w,h)*.47/(RT*2.2), cx=w/2, cy=h/2, X=x=>cx+x*k, Y=y=>cy-y*k;
    ctx.fillStyle='#2d5bff'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(cx,cy,RT*k,0,7); ctx.fill(); ctx.stroke();
    ctx.fillStyle='#7ccf6a'; ctx.beginPath(); ctx.ellipse(cx-RT*k*.3,cy-RT*k*.2,RT*k*.35,RT*k*.22,.4,0,7); ctx.fill();
    ctx.fillStyle='#c9b79c'; ctx.beginPath(); ctx.moveTo(cx-RT*k*.25,cy-RT*k*.97); ctx.lineTo(cx,Y(RT+H)); ctx.lineTo(cx+RT*k*.25,cy-RT*k*.97); ctx.fill(); ctx.stroke();
    tiros.forEach(t=>{ ctx.strokeStyle=t.cor; ctx.lineWidth=2.5; ctx.beginPath(); t.pts.forEach((p,i)=>i?ctx.lineTo(X(p[0]),Y(p[1])):ctx.moveTo(X(p[0]),Y(p[1]))); ctx.stroke(); });
    if(ativo){ const p=ativo.pts[ativo.pts.length-1]; ctx.fillStyle='#fff'; ctx.beginPath(); ctx.arc(X(p[0]),Y(p[1]),5,0,7); ctx.fill(); }
    ctx.fillStyle='#fff'; ctx.font=`700 ${Math.max(11,w/70)}px ${css('--font-body')}`; ctx.textAlign='left'; ctx.fillText('montanha exagerada: 600 km',10,h-12); }
  function passo(t,dt){ const r=Math.hypot(t.x,t.y), a=-GM/(r*r*r); t.vx+=a*t.x*dt; t.vy+=a*t.y*dt; t.x+=t.vx*dt; t.y+=t.vy*dt; t.tt+=dt; }
  function loop(ts){ if(last===null) last=ts; const dtr=Math.min(.05,(ts-last)/1000); last=ts;
    if(ativo){ const n=60, dt=dtr*ACEL/n; for(let i=0;i<n;i++){ passo(ativo,dt); const r=Math.hypot(ativo.x,ativo.y);
        if(r<RT){ ativo.fim='caiu de volta na Terra'; break; } if(r>RT*3.2){ const E=(ativo.vx*ativo.vx+ativo.vy*ativo.vy)/2-GM/r; ativo.fim=E>=0?'escapou da Terra (não volta)':'órbita muito alongada: ainda vai voltar'; break; }
        if(ativo.tt>600&&Math.hypot(ativo.x,ativo.y-(RT+H))<RT*.05&&ativo.x>0){ ativo.fim='deu a volta: órbita'; break; } }
      ativo.pts.push([ativo.x,ativo.y]);
      if(ativo.fim){ q('leitura').innerHTML=`<span>v = ${fmt(ativo.v)} km/s</span><span><strong>${ativo.fim}</strong></span><span>tempo: ${fmt(ativo.tt/60,0)} min</span>`; ativo=null; }
      else q('leitura').innerHTML=`<span>v = ${fmt(ativo.v)} km/s</span><span>tempo: ${fmt(ativo.tt/60,0)} min</span><span>altura: ${fmt((Math.hypot(ativo.x,ativo.y)-RT)/1000,0)} km</span>`; }
    draw(); requestAnimationFrame(loop); }
  q('v').oninput=()=>{ v=+q('v').value; q('o-v').textContent=String(v).replace('.',',')+' km/s'; };
  q('fogo').onclick=()=>{ if(ativo) return; const t={x:0,y:RT+H,vx:v*1000,vy:0,tt:0,v,cor:cores[tiros.length%cores.length],pts:[[0,RT+H]]}; tiros.push(t); ativo=t; };
  q('limpa').onclick=()=>{ tiros=[]; ativo=null; q('leitura').innerHTML=''; };
  requestAnimationFrame(loop);
});
