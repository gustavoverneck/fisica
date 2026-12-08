/* =====================================================================
   ohm.js — resistor de fio: 2ª lei (R = ρL/A) e 1ª lei (U = R·i)
   Fonte de tensão ajustável ligada a um fio de nicromo (ρ = 1,1 × 10⁻⁶ Ω·m)
   de comprimento e espessura escolhidos. Amperímetro mostra i = U/R; o fio
   brilha conforme a potência dissipada P = U·i. Gráfico U × i: os pontos
   medidos caem numa reta de inclinação R (resistor ôhmico).
   Na página: [data-ohm] com canvas [data-oh-cena] e [data-oh-graf],
   ranges [data-oh-u] (V) e [data-oh-l] (cm), botões [data-oh-a] (mm²),
   saídas [data-oh-o-u], [data-oh-o-l] e [data-oh-leitura].
   ===================================================================== */
document.querySelectorAll('[data-ohm]').forEach(root=>{
  const q=s=>root.querySelector('[data-oh-'+s+']'), cv=q('cena'), gf=q('graf'), P=2*Math.PI, RHO=1.1e-6;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let A=0.1, pts=[];
  const fmt=(x,k=2)=>x.toLocaleString('pt-BR',{maximumFractionDigits:k});
  function fit(c){ const r=c.getBoundingClientRect(),d=window.devicePixelRatio||1; c.width=Math.max(1,Math.round(r.width*d)); c.height=Math.max(1,Math.round(r.height*d)); const x=c.getContext('2d'); x.setTransform(d,0,0,d,0,0); return [x,r.width,r.height]; }
  function draw(){ const U=+q('u').value, L=+q('l').value/100, R=RHO*L/(A*1e-6), i=U/R, Pw=U*i;
    let [ctx,w,h]=fit(cv); const fs=Math.max(12,Math.min(15,w/44)); ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h);
    const x0=w*.12, x1=w*.88, yt=h*.25, yb=h*.78; ctx.strokeStyle='#555'; ctx.lineWidth=4; ctx.beginPath(); ctx.moveTo(x0,yb); ctx.lineTo(x0,yt); ctx.lineTo(x1,yt); ctx.lineTo(x1,yb); ctx.stroke();
    // fonte
    ctx.fillStyle='#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.roundRect(x0-28,(yt+yb)/2-30,56,60,8); ctx.fill(); ctx.stroke(); ctx.fillStyle='#111'; ctx.textAlign='center'; ctx.fillText(fmt(U,1)+' V',x0,(yt+yb)/2+5);
    // amperímetro
    const ax=(x0+x1)/2; ctx.fillStyle='#fff'; ctx.beginPath(); ctx.arc(ax,yt,24,0,P); ctx.fill(); ctx.stroke(); ctx.fillStyle='#111'; ctx.fillText('A',ax,yt-6); ctx.fillText(fmt(i,2),ax,yt+12);
    // fio resistor (embaixo), comprimento proporcional
    const lw=(x1-x0)*(.25+.65*L/2), xs=(x0+x1)/2-lw/2, esp=2+A*30; ctx.strokeStyle='#555'; ctx.lineWidth=4; ctx.beginPath(); ctx.moveTo(x0,yb); ctx.lineTo(xs,yb); ctx.moveTo(xs+lw,yb); ctx.lineTo(x1,yb); ctx.stroke();
    const t=Math.min(1,Pw/40); ctx.strokeStyle=`rgb(${Math.round(120+135*t)},${Math.round(120-60*t)},${Math.round(120-100*t)})`; ctx.lineWidth=esp+4; ctx.beginPath(); ctx.moveTo(xs,yb); ctx.lineTo(xs+lw,yb); ctx.stroke();
    if(t>.05){ ctx.shadowColor='#ff9f43'; ctx.shadowBlur=20*t; ctx.stroke(); ctx.shadowBlur=0; }
    ctx.fillStyle='#111'; ctx.fillText(`fio de nicromo: ${fmt(L*100,0)} cm, ${fmt(A,2)} mm²`,(x0+x1)/2,yb+esp+fs+8); ctx.textAlign='left';
    q('o-u').textContent=fmt(U,1)+' V'; q('o-l').textContent=fmt(L*100,0)+' cm'; root.querySelectorAll('[data-oh-a]').forEach(b=>b.classList.toggle('primary',+b.dataset.ohA===A));
    q('leitura').innerHTML=`<span>R = ρL/A = <strong>${fmt(R,1)} Ω</strong></span><span>i = U/R = <strong>${fmt(i,2)} A</strong></span><span>Potência no fio: ${fmt(Pw,1)} W (o fio ${t>.5?'esquenta muito':t>.1?'esquenta':'quase não esquenta'})</span>`;
    // gráfico U x i
    const key=R.toFixed(3); pts=pts.filter(p=>p.k===key); if(!pts.some(p=>Math.abs(p.U-U)<1e-9)) pts.push({k:key,U,i});
    let [gc,gw,gh]=fit(gf); const gfs=Math.max(11,Math.min(13,gw/30)); gc.font=`700 ${gfs}px ${css('--font-body')}`; gc.clearRect(0,0,gw,gh);
    const Lg=30, B=gh-gfs*1.8, T=gfs+6, Rg=gw-8, imax=Math.max(.5,12/R), X=ii=>Lg+(Rg-Lg)*ii/imax, Y=uu=>B-(B-T)*uu/12;
    gc.strokeStyle='#111'; gc.lineWidth=1.5; gc.beginPath(); gc.moveTo(Lg,T-2); gc.lineTo(Lg,B); gc.lineTo(Rg,B); gc.stroke();
    gc.fillStyle='#555'; gc.fillText('U (V)',Lg+4,T-2); gc.textAlign='right'; gc.fillText('i (A) →',Rg,gh-2); gc.textAlign='left';
    gc.strokeStyle='#ccc'; gc.setLineDash([4,4]); gc.beginPath(); gc.moveTo(X(0),Y(0)); gc.lineTo(X(12/R),Y(12)); gc.stroke(); gc.setLineDash([]);
    pts.forEach(p=>{ gc.fillStyle=p.U===U?'#ff4f3a':'#2d5bff'; gc.beginPath(); gc.arc(X(p.i),Y(p.U),5,0,P); gc.fill(); });
    gc.fillStyle='#555'; gc.fillText('inclinação = R',X(6/R)+8,Y(6)); }
  ['u','l'].forEach(k=>q(k).oninput=draw);
  root.querySelectorAll('[data-oh-a]').forEach(b=>b.onclick=()=>{ A=+b.dataset.ohA; draw(); });
  new ResizeObserver(draw).observe(cv); draw();
});
