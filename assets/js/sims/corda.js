/* =====================================================================
   corda.js — onda numa corda (ou numa mola): elementos e classificação
   Contas presas numa corda. A fonte (mão, à esquerda) oscila com a
   frequência f e a amplitude A escolhidas; a onda anda para a direita com
   a velocidade v do meio (corda leve: mais rápida; pesada: mais lenta).
   Uma conta vermelha mostra que a matéria só oscila: a onda passa e ela
   fica. Modo transversal (sobe e desce) ou longitudinal (vai e vem, como
   o som). Régua mostra λ = v/f. Escala: 1 m = 100 px de referência.
   Na página: [data-corda] com canvas [data-co-cena], ranges [data-co-f]
   (0,5 a 3 Hz) e [data-co-a] (cm), saídas [data-co-o-f] e [data-co-o-a],
   botões [data-co-modo="t"|"l"], [data-co-meio="leve"|"pesada"],
   [data-co-play] e [data-co-leitura].
   ===================================================================== */
document.querySelectorAll('[data-corda]').forEach(root=>{
  const q=s=>root.querySelector('[data-co-'+s+']'), cv=q('cena'), P=2*Math.PI;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let f=1, A=20, modo='t', meio='leve', t=0, run=true, last=null;
  const vel=()=>meio==='leve'?2.4:1.2;              // m/s
  const fmt=(x,d=2)=>x.toLocaleString('pt-BR',{maximumFractionDigits:d});
  function desl(x){ const v=vel(), ta=t-x/v; return ta<0?0:Math.sin(P*f*ta); } // x em m
  function draw(){ const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width, h=r.height, fs=Math.max(12,Math.min(15,w/42));
    ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h);
    const x0=50, L=w-x0-14, M=4.8, S=L/M, cy=h*.5, amp=A/100*S*1.0;   // M metros visíveis
    // seta de propagação
    ctx.fillStyle='#111'; ctx.fillText('propagação da onda →',w-210,fs+4);
    // contas
    const N=modo==='t'?60:90; let px=[];
    for(let i=0;i<=N;i++){ const x=i/N*M, u=desl(x); px.push(modo==='t'?[x0+x*S, cy-u*amp]:[x0+x*S+u*Math.min(amp*1.2,S*.25), cy]); }
    if(modo==='t'){ ctx.strokeStyle='#999'; ctx.lineWidth=2; ctx.beginPath(); px.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y)); ctx.stroke(); }
    else { ctx.strokeStyle='#bbb'; ctx.lineWidth=2; px.forEach(([x])=>{ ctx.beginPath(); ctx.moveTo(x,cy-26); ctx.lineTo(x,cy+26); ctx.stroke(); }); }
    const iv=Math.round(N*0.45);
    px.forEach(([x,y],i)=>{ if(modo==='t'||i%3===0){ ctx.fillStyle=i===iv?'#ff4f3a':'#2d5bff'; ctx.strokeStyle='#111'; ctx.lineWidth=1.5; ctx.beginPath(); ctx.arc(x,y,i===iv?8:4.5,0,P); ctx.fill(); if(i===iv) ctx.stroke(); } });
    if(modo==='l'){ const [x]=px[iv]; ctx.fillStyle='#ff4f3a'; ctx.strokeStyle='#111'; ctx.beginPath(); ctx.arc(x,cy,8,0,P); ctx.fill(); ctx.stroke(); }
    const [vx,vy]=px[iv]; ctx.fillStyle='#ff4f3a'; ctx.textAlign='center'; ctx.fillText('esta conta só '+(modo==='t'?'sobe e desce':'vai e volta'),x0+iv/N*M*S,modo==='t'?cy+amp+fs*2.2:cy+52); ctx.textAlign='left';
    // mão / fonte
    const u0=desl(0); ctx.fillStyle='#f1c27d'; ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.roundRect(8,(modo==='t'?cy-u0*amp:cy)-14,34,28,8); ctx.fill(); ctx.stroke();
    ctx.fillStyle='#111'; ctx.fillText('fonte',8,h-8);
    // régua de λ e amplitude (modo transversal)
    const lam=vel()/f; if(lam<M*.95){ const xa=x0+(M-lam)*S*.5, xb=xa+lam*S, yr=h-fs*2.4;
      ctx.strokeStyle='#11a36a'; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(xa,yr); ctx.lineTo(xb,yr); ctx.moveTo(xa,yr-7); ctx.lineTo(xa,yr+7); ctx.moveTo(xb,yr-7); ctx.lineTo(xb,yr+7); ctx.stroke();
      ctx.fillStyle='#11a36a'; ctx.textAlign='center'; ctx.fillText('comprimento de onda λ = '+fmt(lam)+' m',(xa+xb)/2,yr-10); ctx.textAlign='left'; }
    if(modo==='t'){ const xA=x0+M*S*.92; ctx.strokeStyle='#ffd23f'; ctx.lineWidth=3; ctx.setLineDash([4,3]); ctx.beginPath(); ctx.moveTo(x0,cy); ctx.lineTo(w-10,cy); ctx.stroke(); ctx.setLineDash([]);
      ctx.strokeStyle='#b8860b'; ctx.beginPath(); ctx.moveTo(xA,cy); ctx.lineTo(xA,cy-amp); ctx.stroke(); ctx.fillStyle='#b8860b'; ctx.fillText('A',xA+5,cy-amp/2); }
    q('leitura').innerHTML=`<span>frequência <strong>${fmt(f,1)} Hz</strong> · período <strong>${fmt(1/f)} s</strong></span><span>velocidade (depende do meio): <strong>${fmt(vel(),1)} m/s</strong></span><span>λ = v/f = <strong>${fmt(lam)} m</strong></span><span>${modo==='t'?'Transversal: a corda vibra perpendicular à propagação.':'Longitudinal: as contas vibram na mesma direção da propagação (como o som).'}</span>`; }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts; if(run) t+=dt*.5; draw(); requestAnimationFrame(loop); }
  q('f').oninput=()=>{ f=+q('f').value; q('o-f').textContent=fmt(f,1)+' Hz'; t=0; };
  q('a').oninput=()=>{ A=+q('a').value; q('o-a').textContent=A+' cm'; };
  root.querySelectorAll('[data-co-modo]').forEach(b=>b.onclick=()=>{ modo=b.dataset.coModo; root.querySelectorAll('[data-co-modo]').forEach(x=>x.classList.toggle('primary',x===b)); t=0; });
  root.querySelectorAll('[data-co-meio]').forEach(b=>b.onclick=()=>{ meio=b.dataset.coMeio; root.querySelectorAll('[data-co-meio]').forEach(x=>x.classList.toggle('primary',x===b)); t=0; });
  q('play').onclick=()=>{ run=!run; q('play').textContent=run?'❚❚ Pausar':'▶ Continuar'; };
  requestAnimationFrame(loop);
});
