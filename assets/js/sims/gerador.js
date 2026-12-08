/* =====================================================================
   gerador.js — gerador real (fem ε e resistência interna r) com carga R
   i = ε/(R + r); tensão nos terminais U = ε − r·i; potência útil U·i;
   rendimento η = U/ε. Gráfico U × i (reta decrescente, a curva
   característica do gerador) com o ponto de funcionamento.
   Na página: [data-gerador] com canvas [data-gr-cena] e [data-gr-graf],
   range [data-gr-r] (Ω, carga), botões [data-gr-int] (r em Ω),
   saída [data-gr-o-r] e [data-gr-leitura]. ε = 12 V.
   ===================================================================== */
document.querySelectorAll('[data-gerador]').forEach(root=>{
  const q=s=>root.querySelector('[data-gr-'+s+']'), cv=q('cena'), gf=q('graf'), P=2*Math.PI, E=12;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let ri=1; const fmt=(x,k=2)=>x.toLocaleString('pt-BR',{maximumFractionDigits:k});
  function fit(c){ const r=c.getBoundingClientRect(),d=window.devicePixelRatio||1; c.width=Math.max(1,Math.round(r.width*d)); c.height=Math.max(1,Math.round(r.height*d)); const x=c.getContext('2d'); x.setTransform(d,0,0,d,0,0); return [x,r.width,r.height]; }
  function draw(){ const R=+q('r').value, i=E/(R+ri), U=E-ri*i, Pu=U*i, eta=U/E;
    let [ctx,w,h]=fit(cv); const fs=Math.max(12,Math.min(15,w/44)); ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h);
    const x0=w*.1, x1=w*.9, yt=h*.22, yb=h*.8; ctx.strokeStyle='#555'; ctx.lineWidth=4; ctx.strokeRect(x0,yt,x1-x0,yb-yt);
    // gerador: caixa com ε e r
    ctx.fillStyle='#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.roundRect(x0-36,(yt+yb)/2-50,72,100,10); ctx.fill(); ctx.stroke();
    ctx.fillStyle='#111'; ctx.textAlign='center'; ctx.fillText('ε = 12 V',x0,(yt+yb)/2-18); ctx.fillText('r = '+fmt(ri,1)+' Ω',x0,(yt+yb)/2+8); ctx.fillText('gerador',x0,(yt+yb)/2+34);
    // carga
    const xc=x1; ctx.fillStyle='#fffaf0'; ctx.fillRect(xc-14,(yt+yb)/2-40,28,80); ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(xc,(yt+yb)/2-40); for(let k=0;k<8;k++) ctx.lineTo(xc+(k%2?12:-12),(yt+yb)/2-35+k*10); ctx.lineTo(xc,(yt+yb)/2+40); ctx.stroke();
    ctx.textAlign='right'; ctx.fillStyle='#111'; ctx.fillText(R===0?'curto (R = 0)':'R = '+fmt(R,1)+' Ω',xc-20,(yt+yb)/2+5);
    // voltímetro e amperímetro
    ctx.textAlign='center'; ctx.fillStyle='#fff'; ctx.beginPath(); ctx.arc((x0+x1)/2,yt,26,0,P); ctx.fill(); ctx.stroke(); ctx.fillStyle='#111'; ctx.fillText('A',(x0+x1)/2,yt-6); ctx.fillText(fmt(i,2),(x0+x1)/2,yt+12);
    const xv=x0+(x1-x0)*.3, ym=(yt+yb)/2; ctx.strokeStyle='#555'; ctx.lineWidth=2; ctx.beginPath(); ctx.moveTo(xv,yt); ctx.lineTo(xv,yb); ctx.stroke(); ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.fillStyle='#fff'; ctx.beginPath(); ctx.arc(xv,ym,26,0,P); ctx.fill(); ctx.stroke(); ctx.fillStyle='#111'; ctx.fillText('V',xv,ym-6); ctx.fillText(fmt(U,2),xv,ym+12); ctx.font=`600 ${fs*.8}px ${css('--font-body')}`; ctx.fillText('voltímetro',xv,ym+42); ctx.font=`700 ${fs}px ${css('--font-body')}`;
    ctx.fillText('a tensão nos terminais é menor que ε quando há corrente',w/2,h-6); ctx.textAlign='left';
    q('o-r').textContent=R===0?'0 Ω (curto)':fmt(R,1)+' Ω'; root.querySelectorAll('[data-gr-int]').forEach(b=>b.classList.toggle('primary',+b.dataset.grInt===ri));
    q('leitura').innerHTML=`<span>i = ε/(R + r) = <strong>${fmt(i)} A</strong> · U = ε − r·i = <strong>${fmt(U)} V</strong></span><span>Perda dentro do gerador: r·i = ${fmt(ri*i)} V · potência útil: ${fmt(Pu,1)} W · rendimento: <strong>${fmt(eta*100,0)}%</strong></span>${R===0?'<span style="color:#ff4f3a"><strong>Curto-circuito</strong>: corrente máxima, tensão útil zero, o gerador esquenta.</span>':''}`;
    let [gc,gw,gh]=fit(gf); const gfs=Math.max(11,Math.min(13,gw/30)); gc.font=`700 ${gfs}px ${css('--font-body')}`; gc.clearRect(0,0,gw,gh);
    const L=30, B=gh-gfs*1.8, T=gfs+6, Rg=gw-8, icc=E/ri, X=ii=>L+(Rg-L)*ii/icc, Y=uu=>B-(B-T)*uu/E;
    gc.strokeStyle='#111'; gc.lineWidth=1.5; gc.beginPath(); gc.moveTo(L,T-2); gc.lineTo(L,B); gc.lineTo(Rg,B); gc.stroke();
    gc.strokeStyle='#2d5bff'; gc.lineWidth=3; gc.beginPath(); gc.moveTo(X(0),Y(E)); gc.lineTo(X(icc),Y(0)); gc.stroke();
    gc.fillStyle='#ff4f3a'; gc.beginPath(); gc.arc(X(i),Y(U),6,0,P); gc.fill();
    gc.fillStyle='#555'; gc.fillText('U (V)',L+4,T-2); gc.fillText('ε',L-14,Y(E)+4); gc.textAlign='right'; gc.fillText('i (A) →',Rg,gh-2); gc.fillText('i curto = ε/r',X(icc),B-6); gc.textAlign='left'; }
  q('r').oninput=draw; root.querySelectorAll('[data-gr-int]').forEach(b=>b.onclick=()=>{ ri=+b.dataset.grInt; draw(); });
  new ResizeObserver(draw).observe(cv); draw();
});
