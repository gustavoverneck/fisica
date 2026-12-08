/* =====================================================================
   inducao.js — indução eletromagnética e Lei de Lenz
   Um ímã em barra (N à direita) se move ao longo do eixo de uma bobina
   ligada a um galvanômetro. O fluxo na bobina vem do campo no eixo de um
   dipolo (cai com a distância); a fem é proporcional a −N·dΦ/dt. Ímã
   parado: ponteiro no zero. Aproximar ou afastar: corrente em sentidos
   opostos. A face da bobina voltada para o ímã ganha um polo que se
   opõe ao movimento (Lei de Lenz). Arraste o ímã ou use os botões.
   Na página: [data-inducao] com canvas [data-in-cena], botões
   [data-in-auto] (vai e vem) e [data-in-parar], range [data-in-n]
   (voltas), saída [data-in-o-n] e [data-in-leitura].
   ===================================================================== */
document.querySelectorAll('[data-inducao]').forEach(root=>{
  const q=s=>root.querySelector('[data-in-'+s+']'), cv=q('cena'), P=2*Math.PI;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let estAlvo=0, estTxt=0, desde=0, x=.12, xAnt=.12, auto=false, t=0, arr=false, last=null, fem=0, W=1, H=1;
  const BC=.66; // centro da bobina (fração da largura)
  const fluxo=xm=>{ const d=(BC-(xm+.09))/.12; return 1/Math.pow(1+d*d,1.5); }; // ponta N do ímã em xm+.09
  function draw(){ const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, h=r.height; W=w; H=h; const fs=Math.max(12,Math.min(15,w/44)), cy=h*.42, N=+q('n').value;
    ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h); ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.textAlign='center';
    // bobina
    const bx=BC*w, bl=w*.16, R=h*.14, nv=Math.round(4+N/50);
    ctx.strokeStyle='#c68642'; ctx.lineWidth=4; for(let k=0;k<nv;k++){ const xx=bx-bl/2+bl*(k+.5)/nv; ctx.beginPath(); ctx.ellipse(xx,cy,5,R,0,0,P); ctx.stroke(); }
    // fios até o galvanômetro
    const gx=bx, gy=h*.8, gr=Math.min(w*.08,h*.13);
    ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.moveTo(bx-bl/2,cy+R); ctx.lineTo(bx-bl/2,gy); ctx.lineTo(gx-gr,gy); ctx.moveTo(bx+bl/2,cy+R); ctx.lineTo(bx+bl/2,gy); ctx.lineTo(gx+gr,gy); ctx.stroke();
    ctx.fillStyle='#fff'; ctx.beginPath(); ctx.arc(gx,gy,gr,Math.PI,0); ctx.closePath(); ctx.fill(); ctx.stroke();
    const a=Math.max(-1,Math.min(1,fem/2.5)); ctx.strokeStyle='#ff4f3a'; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(gx,gy); ctx.lineTo(gx+gr*.85*Math.sin(a*1.2),gy-gr*.85*Math.cos(a*1.2)); ctx.stroke();
    ctx.fillStyle='#111'; ctx.fillText('0',gx,gy-gr-4); ctx.fillText('galvanômetro',gx,gy+fs+4);
    // polo induzido (Lenz) na face esquerda da bobina
    const v=(x-xAnt); if(estTxt!==0){ const polo=estTxt>0?'N':'S'; ctx.fillStyle=polo==='N'?'#ff4f3a':'#2d5bff'; ctx.beginPath(); ctx.arc(bx-bl/2-18,cy-R-14,13,0,P); ctx.fill(); ctx.fillStyle='#fff'; ctx.fillText(polo,bx-bl/2-18,cy-R-9);
      ctx.fillStyle='#111'; ctx.fillText(polo==='N'?'face N: repele (freia a aproximação)':'face S: atrai (freia o afastamento)',bx-bl*.2,cy-R-34); }
    // ímã
    const mx=x*w, ml=w*.18, mh=h*.12; ctx.fillStyle='#2d5bff'; ctx.fillRect(mx-ml/2,cy-mh/2,ml/2,mh); ctx.fillStyle='#ff4f3a'; ctx.fillRect(mx,cy-mh/2,ml/2,mh); ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.strokeRect(mx-ml/2,cy-mh/2,ml,mh);
    ctx.fillStyle='#fff'; ctx.fillText('S',mx-ml/4,cy+5); ctx.fillText('N',mx+ml/4,cy+5); ctx.fillStyle='#111'; ctx.fillText('ímã (arraste)',mx,cy-mh/2-8);
    ctx.textAlign='left'; ctx.fillText(`bobina com ${N} voltas`,8,fs+4);
    const est=Math.abs(fem)<.15?0:(fem>0?1:-1); if(est!==estAlvo){ estAlvo=est; desde=performance.now(); } if(performance.now()-desde>350) estTxt=estAlvo;
    const txt=estTxt===0?(arr||auto?'Ímã quase parado: o fluxo não muda, <strong>sem corrente</strong>.':'<strong>Ímã parado: ponteiro no zero.</strong> Não há corrente, mesmo com o ímã dentro da bobina.'):
      (estTxt>0?'<strong>Aproximando:</strong> o fluxo aumenta e aparece corrente. A bobina cria um polo N de frente para o N do ímã e o empurra de volta.':'<strong>Afastando:</strong> o fluxo diminui; a corrente inverte. A bobina cria um polo S que puxa o ímã de volta.');
    q('leitura').innerHTML=`<span>${txt}</span><span>Mais rápido ou mais voltas: ponteiro vai mais longe. A corrente sempre se <strong>opõe à mudança</strong> (Lei de Lenz).</span>`;
    q('o-n').textContent=N; q('auto').classList.toggle('primary',auto); }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000)||.016; last=ts;
    if(auto){ t+=dt; x=.3+.22*Math.sin(t*1.6); }
    const N=+q('n').value, d=(fluxo(x)-fluxo(xAnt))/dt; fem=fem*.7+.3*(N/200*d*.9); draw(); xAnt=x; requestAnimationFrame(loop); }
  const pos=e=>{ const r=cv.getBoundingClientRect(); return (e.clientX-r.left)/r.width; };
  cv.addEventListener('pointerdown',e=>{ const p=pos(e); if(Math.abs(p-x)<.12){ arr=true; auto=false; cv.setPointerCapture(e.pointerId); } });
  cv.addEventListener('pointermove',e=>{ if(arr) x=Math.max(.08,Math.min(.62,pos(e))); });
  cv.addEventListener('pointerup',()=>arr=false); cv.style.touchAction='none';
  q('auto').onclick=()=>{ auto=!auto; t=Math.asin(Math.max(-1,Math.min(1,(x-.3)/.22)))/1.6; };
  q('parar').onclick=()=>{ auto=false; };
  q('n').oninput=()=>{};
  requestAnimationFrame(loop);
});
