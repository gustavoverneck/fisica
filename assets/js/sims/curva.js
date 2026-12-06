/* =====================================================================
   curva.js — carro numa pista circular: velocidade e aceleração vetoriais
   Mostra a velocidade (vermelho, tangente à pista), a aceleração (verde)
   e o deslocamento desde a largada (azul). Compara a velocidade média
   escalar (distância ÷ tempo) com a vetorial (|deslocamento| ÷ tempo).
   Na página: [data-curva] contendo canvas [data-c-cena], range [data-c-v],
   saída [data-c-o-v], botões [data-c-modo="constante|acelerando"],
   [data-c-play], [data-c-reset] e um elemento [data-c-leitura].
   Pista de raio 50 m. No modo "acelerando", o módulo cresce 1 m/s a cada s.
   ===================================================================== */
document.querySelectorAll('[data-curva]').forEach(root=>{
  const q=s=>root.querySelector('[data-c-'+s+']'), cv=q('cena'), R=50;
  let v0=10,v=10,s=0,t=0,modo='constante',run=false,last=null;
  const fmt=n=>(Math.round(n*10)/10).toLocaleString('pt-BR');
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  function seta(ctx,x0,y0,x1,y1,cor,lw){ const a=Math.atan2(y1-y0,x1-x0),L=Math.hypot(x1-x0,y1-y0); if(L<3) return; ctx.strokeStyle=cor; ctx.fillStyle=cor; ctx.lineWidth=lw;
    ctx.beginPath(); ctx.moveTo(x0,y0); ctx.lineTo(x1-Math.cos(a)*lw*2.4,y1-Math.sin(a)*lw*2.4); ctx.stroke(); const h=lw*3.4;
    ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x1-h*Math.cos(a-.45),y1-h*Math.sin(a-.45)); ctx.lineTo(x1-h*Math.cos(a+.45),y1-h*Math.sin(a+.45)); ctx.closePath(); ctx.fill(); }
  function draw(){
    const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width,h=r.height; ctx.clearRect(0,0,w,h);
    const k=Math.min(w,h)*.36/R, cx=w/2, cy=h/2, lw=Math.max(3,Math.min(w,h)/90);
    ctx.strokeStyle='#555'; ctx.lineWidth=R*k*.28; ctx.beginPath(); ctx.arc(cx,cy,R*k,0,7); ctx.stroke();
    ctx.strokeStyle='#fff'; ctx.lineWidth=2; ctx.setLineDash([10,8]); ctx.beginPath(); ctx.arc(cx,cy,R*k,0,7); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle='#111'; ctx.beginPath(); ctx.arc(cx,cy,4,0,7); ctx.fill();
    const th=s/R, P=[cx+R*k*Math.cos(th), cy-R*k*Math.sin(th)], S=[cx+R*k, cy];
    ctx.fillStyle='#fff'; ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.fillRect(S[0]-R*k*.14,S[1]-2,R*k*.28,4);
    if(t>0) seta(ctx,S[0],S[1],P[0],P[1],'#2d5bff',lw*.9);
    const tx=-Math.sin(th), ty=-Math.cos(th), L=Math.min(w,h)*.02;
    seta(ctx,P[0],P[1],P[0]+tx*v*L,P[1]+ty*v*L,'#ff4f3a',lw);
    const acp=v*v/R, at=modo==='acelerando'?1:0, nx=(cx-P[0]), ny=(cy-P[1]), nn=Math.hypot(nx,ny), La=Math.min(w,h)*.035;
    const ax=(nx/nn)*acp+tx*at, ay=(ny/nn)*acp+ty*at;
    seta(ctx,P[0],P[1],P[0]+ax*La,P[1]+ay*La,'#11a36a',lw);
    ctx.save(); ctx.translate(P[0],P[1]); ctx.rotate(Math.atan2(ty,tx)); ctx.fillStyle=css('--sim-car')||'#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=3;
    ctx.beginPath(); ctx.rect(-14,-9,28,18); ctx.fill(); ctx.stroke(); ctx.restore();
    const fs=Math.max(13,Math.min(w,h)/26); ctx.font=`800 ${fs}px ${css('--font-body')}`; ctx.textBaseline='middle';
    ctx.fillStyle='#ff4f3a'; ctx.fillText('v',P[0]+tx*v*L+6,P[1]+ty*v*L-8); ctx.fillStyle='#11a36a'; ctx.fillText('a',P[0]+ax*La+6,P[1]+ay*La);
    const dr=Math.hypot(P[0]-S[0],P[1]-S[1])/k;
    q('leitura').innerHTML=`<span>t = ${fmt(t)} s</span><span>v = ${fmt(v)} m/s</span><span>distância = ${fmt(s)} m</span><span style="color:#2d5bff">|Δr| = ${fmt(dr)} m</span>`+
      (t>0?`<span>v<sub>m</sub> escalar = ${fmt(s/t)} m/s</span><span style="color:#2d5bff">v<sub>m</sub> vetorial = ${fmt(dr/t)} m/s</span>`:'')+`<span style="color:#11a36a">a<sub>cp</sub> = v²/R = ${fmt(acp)} m/s²</span>`;
  }
  function anim(ts){ if(!run) return; if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts;
    if(modo==='acelerando') v=Math.min(25,v+dt); s+=v*dt; t+=dt; draw(); requestAnimationFrame(anim); }
  function zerar(){ run=false; last=null; s=0; t=0; v=v0; q('play').textContent='▶ Iniciar'; draw(); }
  q('v').oninput=()=>{ v0=+q('v').value; q('o-v').textContent=v0+' m/s'; zerar(); };
  root.querySelectorAll('[data-c-modo]').forEach(b=>b.onclick=()=>{ modo=b.dataset.cModo; root.querySelectorAll('[data-c-modo]').forEach(x=>x.classList.toggle('primary',x===b)); zerar(); });
  q('play').onclick=()=>{ run=!run; last=null; q('play').textContent=run?'❚❚ Pausar':'▶ Continuar'; if(run) requestAnimationFrame(anim); };
  q('reset').onclick=zerar;
  window.addEventListener('resize',draw); document.addEventListener('slidechange',()=>{ run=false; q('play').textContent='▶ Continuar'; requestAnimationFrame(draw); });
  if(document.fonts) document.fonts.ready.then(draw); draw();
});
