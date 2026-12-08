/* =====================================================================
   coulomb.js — força entre duas cargas pontuais (lei de Coulomb)
   F = k·|q1·q2|/d², k = 9,0 × 10⁹ N·m²/C². As setas sobre as duas cargas
   têm sempre o mesmo tamanho (ação e reação), apontando para fora
   (repulsão, sinais iguais) ou para dentro (atração). Comprimento da seta
   em escala logarítmica para caber na tela. Gráfico F × d com o ponto atual.
   Na página: [data-coulomb] com canvas [data-cl-cena], canvas
   [data-cl-graf], ranges [data-cl-q1], [data-cl-q2] (µC) e [data-cl-d]
   (cm), saídas [data-cl-o-q1|o-q2|o-d] e [data-cl-leitura].
   ===================================================================== */
document.querySelectorAll('[data-coulomb]').forEach(root=>{
  const q=s=>root.querySelector('[data-cl-'+s+']'), cv=q('cena'), gf=q('graf'), P=2*Math.PI, K=9e9;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const fmt=(x,k=2)=>x.toLocaleString('pt-BR',{maximumFractionDigits:k});
  function fit(c){ const r=c.getBoundingClientRect(),d=window.devicePixelRatio||1; c.width=Math.max(1,Math.round(r.width*d)); c.height=Math.max(1,Math.round(r.height*d)); const x=c.getContext('2d'); x.setTransform(d,0,0,d,0,0); return [x,r.width,r.height]; }
  function seta(ctx,x1,y,x2,cor){ ctx.strokeStyle=cor; ctx.fillStyle=cor; ctx.lineWidth=5; ctx.beginPath(); ctx.moveTo(x1,y); ctx.lineTo(x2,y); ctx.stroke(); const s=Math.sign(x2-x1)||1; ctx.beginPath(); ctx.moveTo(x2+s*10,y); ctx.lineTo(x2-s*4,y-9); ctx.lineTo(x2-s*4,y+9); ctx.fill(); }
  function draw(){ const q1=+q('q1').value, q2=+q('q2').value, d=+q('d').value/100, F=K*Math.abs(q1*q2)*1e-12/(d*d);
    let [ctx,w,h]=fit(cv); const fs=Math.max(12,Math.min(15,w/44)); ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h);
    const cy=h*.55, cx=w/2, px=Math.min(w*.62,(w*.1)+d*w*.52), x1=cx-px/2-30, x2=cx+px/2+30, r=Math.max(14,Math.min(w*.05,h*.12));
    ctx.strokeStyle='#999'; ctx.lineWidth=2; ctx.setLineDash([5,5]); ctx.beginPath(); ctx.moveTo(x1,cy+r+18); ctx.lineTo(x2,cy+r+18); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle='#111'; ctx.textAlign='center'; ctx.fillText('d = '+fmt(d*100,0)+' cm',cx,cy+r+fs+24);
    [[x1,q1],[x2,q2]].forEach(([x,qq])=>{ ctx.fillStyle=qq>0?'#ff4f3a':qq<0?'#2d5bff':'#bbb'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(x,cy,r,0,P); ctx.fill(); ctx.stroke();
      ctx.fillStyle='#fff'; ctx.font=`800 ${r}px sans-serif`; ctx.fillText(qq>0?'+':qq<0?'−':'0',x,cy+r*.35); ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.fillStyle='#111'; ctx.fillText((qq>0?'+':'')+qq+' µC',x,cy-r-10); });
    if(F>0){ const rep=q1*q2>0, gap=(x2-x1-2*r)/2-8, L=Math.max(12,Math.min(rep?w*.2:gap,30*Math.log10(1+F*100)));
      seta(ctx,x1+(rep?-r:r),cy,x1+(rep?-r-L:r+L),'#11a36a'); seta(ctx,x2+(rep?r:-r),cy,x2+(rep?r+L:-r-L),'#11a36a');
      ctx.fillStyle='#11a36a'; ctx.fillText(rep?'repulsão':'atração',cx,cy-r-fs-14); }
    ctx.textAlign='left';
    q('o-q1').textContent=(q1>0?'+':'')+q1+' µC'; q('o-q2').textContent=(q2>0?'+':'')+q2+' µC'; q('o-d').textContent=fmt(d*100,0)+' cm';
    q('leitura').innerHTML=F===0?'<span>Uma das cargas é zero: <strong>não há força</strong>.</span>':`<span>F = 9,0 × 10⁹ · ${Math.abs(q1)} × 10⁻⁶ · ${Math.abs(q2)} × 10⁻⁶ / ${fmt(d,2)}² = <strong>${F>=0.01?fmt(F,2):F.toExponential(1).replace('.',',')} N</strong></span><span>As duas setas são <strong>iguais</strong>, mesmo com cargas diferentes: ação e reação.</span>`;
    // gráfico F x d
    let [gc,gw,gh]=fit(gf); const gfs=Math.max(11,Math.min(13,gw/30)); gc.font=`700 ${gfs}px ${css('--font-body')}`; gc.clearRect(0,0,gw,gh);
    const L=14, B=gh-gfs*1.8, T=gfs+6, R=gw-8, X=dd=>L+(R-L)*(dd-0.05)/0.95, Fmax=K*Math.abs(q1*q2)*1e-12/(0.1*0.1)||1, Y=f=>B-(B-T)*Math.min(1,f/Fmax);
    gc.strokeStyle='#111'; gc.lineWidth=1.5; gc.beginPath(); gc.moveTo(L,T-2); gc.lineTo(L,B); gc.lineTo(R,B); gc.stroke();
    gc.fillStyle='#555'; gc.fillText('força',L+4,T-2); gc.textAlign='right'; gc.fillText('distância →',R,gh-2); gc.textAlign='left';
    if(F>0){ gc.strokeStyle='#11a36a'; gc.lineWidth=3; gc.beginPath(); for(let dd=0.1;dd<=1;dd+=0.01){ const f=K*Math.abs(q1*q2)*1e-12/(dd*dd); dd===0.1?gc.moveTo(X(dd),Y(f)):gc.lineTo(X(dd),Y(f)); } gc.stroke();
      gc.fillStyle='#ff4f3a'; gc.beginPath(); gc.arc(X(d),Y(F),6,0,P); gc.fill(); gc.fillStyle='#555'; gc.fillText('dobrar a distância: força 4 vezes menor',L+gw*.25,T+gfs); } }
  ['q1','q2','d'].forEach(k=>q(k).oninput=draw); new ResizeObserver(draw).observe(cv); draw();
});
