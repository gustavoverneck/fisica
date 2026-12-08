/* =====================================================================
   forcamag.js — força magnética sobre uma carga em movimento
   Campo magnético uniforme perpendicular ao quadro (× entrando ou •
   saindo). A carga (positiva ou negativa) entra pela esquerda com
   velocidade v; a força F = |q|·v·B é sempre perpendicular à velocidade,
   então a carga faz um círculo (raio r = m·v/(|q|·B), em escala
   ilustrativa). Carga parada: nenhuma força. Seta verde: força; azul:
   velocidade.
   Na página: [data-forcamag] com canvas [data-fm-cena], botões
   [data-fm-q="1"|"-1"], [data-fm-b] (inverter campo), [data-fm-lanca],
   ranges [data-fm-v] e [data-fm-bb], saídas [data-fm-o-v] e
   [data-fm-o-bb], e [data-fm-leitura].
   ===================================================================== */
document.querySelectorAll('[data-forcamag]').forEach(root=>{
  const q=s=>root.querySelector('[data-fm-'+s+']'), cv=q('cena'), P=2*Math.PI;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let sq=1, sb=1, p=null, rastro=[], last=null;
  function lanca(){ const r=cv.getBoundingClientRect(); p={x:r.width*.3,y:r.height*.62,vx:+q('v').value*40,vy:0}; rastro=[]; }
  function step(dt){ if(!p) return; const B=+q('bb').value, k=sq*sb*B*0.9; // aceleração = k·(v × ẑ) ; ẑ entrando para sb>0
    for(let n=0;n<4;n++){ const h=dt/4, ax=k*p.vy, ay=-k*p.vx; p.vx+=ax*h; p.vy+=ay*h; const m=Math.hypot(p.vx,p.vy), v0=+q('v').value*40; p.vx*=v0/m; p.vy*=v0/m; p.x+=p.vx*h; p.y+=p.vy*h; }
    rastro.push([p.x,p.y]); const r=cv.getBoundingClientRect(); if(p.x<-30||p.x>r.width+30||p.y<-30||p.y>r.height+30) lanca(); if(rastro.length>900) rastro.shift(); }
  function seta(ctx,x,y,dx,dy,cor){ const L=Math.hypot(dx,dy); if(L<2) return; ctx.strokeStyle=cor; ctx.fillStyle=cor; ctx.lineWidth=3.5; ctx.beginPath(); ctx.moveTo(x,y); ctx.lineTo(x+dx,y+dy); ctx.stroke(); const a=Math.atan2(dy,dx); ctx.beginPath(); ctx.moveTo(x+dx+8*Math.cos(a),y+dy+8*Math.sin(a)); ctx.lineTo(x+dx-6*Math.cos(a-.5),y+dy-6*Math.sin(a-.5)); ctx.lineTo(x+dx-6*Math.cos(a+.5),y+dy-6*Math.sin(a+.5)); ctx.fill(); }
  function draw(){ const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, h=r.height, fs=Math.max(12,Math.min(15,w/44)), B=+q('bb').value, v=+q('v').value;
    ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h); ctx.font=`700 ${fs}px ${css('--font-body')}`;
    if(B>0){ ctx.fillStyle='rgba(45,91,255,.45)'; ctx.textAlign='center'; for(let x=30;x<w;x+=46) for(let y=26;y<h;y+=46){ if(sb>0) ctx.fillText('×',x,y+5); else { ctx.beginPath(); ctx.arc(x,y,3,0,P); ctx.fill(); } } }
    ctx.strokeStyle='#ff9f43'; ctx.lineWidth=2; ctx.beginPath(); rastro.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y)); ctx.stroke();
    if(p){ ctx.fillStyle=sq>0?'#ff4f3a':'#2d5bff'; ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.arc(p.x,p.y,11,0,P); ctx.fill(); ctx.stroke(); ctx.fillStyle='#fff'; ctx.textAlign='center'; ctx.fillText(sq>0?'+':'−',p.x,p.y+5);
      const m=Math.hypot(p.vx,p.vy)||1; seta(ctx,p.x,p.y,p.vx/m*40,p.vy/m*40,'#2d5bff'); const k=sq*sb*B; if(k!==0) seta(ctx,p.x,p.y,Math.sign(k)*p.vy/m*36,-Math.sign(k)*p.vx/m*36,'#11a36a'); }
    ctx.textAlign='left'; ctx.fillStyle='#111'; ctx.fillText(B===0?'sem campo magnético':(sb>0?'× campo entrando no quadro':'• campo saindo do quadro'),8,fs+4); ctx.fillText('azul: velocidade · verde: força magnética',8,h-8);
    const rr=B>0&&v>0?v*40/(B*0.9):Infinity;
    q('leitura').innerHTML=!p?'<span>Clique em "Lançar a carga".</span>':v===0?'<span>Carga parada: <strong>nenhuma força magnética</strong>.</span>':B===0?'<span>Sem campo: a carga segue em linha reta.</span>':`<span>A força é sempre <strong>perpendicular</strong> à velocidade: muda a direção, não a rapidez. A carga faz um <strong>círculo</strong>.</span><span>Mais velocidade: círculo maior. Campo mais forte: círculo menor. Trocar o sinal da carga ou do campo inverte o sentido da curva.</span>`;
    q('o-v').textContent=v===0?'parada':v+' (relativa)'; q('o-bb').textContent=B===0?'zero':B+' (relativo)'; root.querySelectorAll('[data-fm-q]').forEach(b=>b.classList.toggle('primary',+b.dataset.fmQ===sq)); }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts; step(dt); draw(); requestAnimationFrame(loop); }
  q('lanca').onclick=lanca; q('b').onclick=()=>{ sb*=-1; lanca(); };
  root.querySelectorAll('[data-fm-q]').forEach(b=>b.onclick=()=>{ sq=+b.dataset.fmQ; lanca(); });
  ['v','bb'].forEach(k=>q(k).oninput=lanca);
  lanca(); requestAnimationFrame(loop);
});
