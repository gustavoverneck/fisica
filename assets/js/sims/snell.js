/* =====================================================================
   snell.js — refração na fronteira entre dois meios (lei de Snell)
   O raio de luz vem do meio de cima e atinge a fronteira no centro.
   n₁·sen θ₁ = n₂·sen θ₂. Mostra o raio refratado (abaixo), o refletido
   (fraco) e a normal com os ângulos. Se n₁ > n₂ e θ₁ passa do ângulo
   limite (sen L = n₂/n₁), não há refração: reflexão total.
   Na página: [data-snell] com canvas [data-sn-cena], botões
   [data-sn-m1="ar"...] e [data-sn-m2="..."], range [data-sn-a] (graus),
   saída [data-sn-o-a] e [data-sn-leitura].
   ===================================================================== */
document.querySelectorAll('[data-snell]').forEach(root=>{
  const q=s=>root.querySelector('[data-sn-'+s+']'), cv=q('cena'), P=2*Math.PI, R=Math.PI/180;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const M={ar:{n:1.00,nome:'ar',c:'#f4f8ff'},agua:{n:1.33,nome:'água',c:'#9fd4ff'},vidro:{n:1.50,nome:'vidro',c:'#c8f0e0'},diamante:{n:2.42,nome:'diamante',c:'#e6dcff'}};
  let m1='ar', m2='agua', a=45;
  const fmt=(x,d=1)=>x.toLocaleString('pt-BR',{maximumFractionDigits:d});
  function arco(ctx,x,y,r,a0,a1,cor){ ctx.strokeStyle=cor; ctx.lineWidth=2; ctx.beginPath(); ctx.arc(x,y,r,a0,a1,a1<a0); ctx.stroke(); }
  function raio(ctx,x1,y1,x2,y2,cor,lw,alfa){ ctx.globalAlpha=alfa; ctx.strokeStyle=cor; ctx.fillStyle=cor; ctx.lineWidth=lw; ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x2,y2); ctx.stroke();
    const xm=(x1+x2)/2, ym=(y1+y2)/2, an=Math.atan2(y2-y1,x2-x1); ctx.beginPath(); ctx.moveTo(xm+9*Math.cos(an),ym+9*Math.sin(an)); ctx.lineTo(xm-6*Math.cos(an-.6),ym-6*Math.sin(an-.6)); ctx.lineTo(xm-6*Math.cos(an+.6),ym-6*Math.sin(an+.6)); ctx.fill(); ctx.globalAlpha=1; }
  function draw(){ const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, h=r.height, fs=Math.max(12,Math.min(15,w/44));
    ctx.font=`700 ${fs}px ${css('--font-body')}`; const A=M[m1], B=M[m2], cx=w/2, cy=h/2, L=Math.min(w,h)*.46;
    ctx.fillStyle=A.c; ctx.fillRect(0,0,w,cy); ctx.fillStyle=B.c; ctx.fillRect(0,cy,w,h-cy); ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.moveTo(0,cy); ctx.lineTo(w,cy); ctx.stroke();
    ctx.fillStyle='#111'; ctx.fillText(`${A.nome} (n = ${fmt(A.n,2)})`,10,fs+6); ctx.fillText(`${B.nome} (n = ${fmt(B.n,2)})`,10,h-10);
    ctx.setLineDash([6,5]); ctx.strokeStyle='#555'; ctx.beginPath(); ctx.moveTo(cx,cy-L); ctx.lineTo(cx,cy+L); ctx.stroke(); ctx.setLineDash([]); ctx.fillStyle='#555'; ctx.fillText('normal',cx+6,cy-L+fs);
    const t1=a*R, s2=A.n*Math.sin(t1)/B.n, tot=s2>1;
    const xi=cx-L*Math.sin(t1), yi=cy-L*Math.cos(t1); raio(ctx,xi,yi,cx,cy,'#ff4f3a',4,1);
    const xr=cx+L*Math.sin(t1), yr=cy-L*Math.cos(t1); raio(ctx,cx,cy,xr,yr,'#ff4f3a',tot?4:2,tot?1:.35);
    arco(ctx,cx,cy,44,-Math.PI/2,-Math.PI/2-t1,'#111'); ctx.fillStyle='#111'; ctx.fillText('θ₁ = '+fmt(a)+'°',cx-L*.62*Math.sin(t1/2)-60,cy-56);
    if(!tot){ const t2=Math.asin(s2), xt=cx+L*Math.sin(t2), yt=cy+L*Math.cos(t2); raio(ctx,cx,cy,xt,yt,'#ff4f3a',4,1); arco(ctx,cx,cy,44,Math.PI/2,Math.PI/2-t2,'#111');
      ctx.fillText('θ₂ = '+fmt(t2/R)+'°',cx+14+44*Math.sin(t2/2),cy+60);
      const dir=Math.abs(t2-t1)<1e-3?'não muda de direção':t2<t1?'se <strong>aproxima</strong> da normal':'se <strong>afasta</strong> da normal';
      q('leitura').innerHTML=`<span>${fmt(A.n,2)} · sen ${fmt(a)}° = ${fmt(B.n,2)} · sen θ₂ → <strong>θ₂ = ${fmt(t2/R)}°</strong></span><span>A luz fica ${B.n>A.n?'mais lenta':B.n<A.n?'mais rápida':'com a mesma velocidade'} (${fmt(3e5/B.n,0)} km/s no ${B.nome}) e ${dir}.</span>${A.n>B.n?`<span>Ângulo limite: ${fmt(Math.asin(B.n/A.n)/R)}°. Passe dele para ver a reflexão total.</span>`:''}`; }
    else { ctx.fillStyle='#ff4f3a'; ctx.fillText('REFLEXÃO TOTAL: nenhuma luz passa',cx+10,cy+fs+12);
      q('leitura').innerHTML=`<span><strong>Reflexão total!</strong> θ₁ = ${fmt(a)}° é maior que o ângulo limite (${fmt(Math.asin(B.n/A.n)/R)}°).</span><span>Toda a luz volta para o ${A.nome}. É assim que a luz fica presa numa fibra óptica.</span>`; }
    q('o-a').textContent=fmt(a)+'°'; root.querySelectorAll('[data-sn-m1]').forEach(b=>b.classList.toggle('primary',b.dataset.snM1===m1)); root.querySelectorAll('[data-sn-m2]').forEach(b=>b.classList.toggle('primary',b.dataset.snM2===m2)); }
  q('a').oninput=()=>{ a=+q('a').value; draw(); };
  root.querySelectorAll('[data-sn-m1]').forEach(b=>b.onclick=()=>{ m1=b.dataset.snM1; draw(); });
  root.querySelectorAll('[data-sn-m2]').forEach(b=>b.onclick=()=>{ m2=b.dataset.snM2; draw(); });
  new ResizeObserver(draw).observe(cv); draw();
});
