/* =====================================================================
   trabalho.js — trabalho de uma força constante: W = F·d·cos θ
   Uma caixa anda d metros para a direita. A força F faz o ângulo θ com o
   deslocamento (0° a 180°): aparece a componente que "ajuda" (ou atrapalha)
   e o gráfico Fx × d, com a área igual ao trabalho (positiva ou negativa).
   Peso e normal são perpendiculares ao deslocamento: trabalho zero.
   Na página: [data-trabalho] com canvas [data-t-cena], canvas [data-t-graf],
   ranges [data-t-F], [data-t-ang], [data-t-d], saídas [data-t-o-F|o-ang|o-d],
   botões [data-t-play], [data-t-reset], [data-t-pn] e [data-t-leitura].
   ===================================================================== */
document.querySelectorAll('[data-trabalho]').forEach(root=>{
  const q=s=>root.querySelector('[data-t-'+s+']'), cv=q('cena'), gf=q('graf');
  let F=40,ang=0,D=6,x=0,run=false,last=null,pn=false;
  const fmt=n=>(Math.abs(n)<.05?0:Math.round(n*10)/10).toLocaleString('pt-BR');
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const Fx=()=>F*Math.cos(ang*Math.PI/180);
  function fit(c){ const r=c.getBoundingClientRect(),d=window.devicePixelRatio||1; c.width=Math.max(1,Math.round(r.width*d)); c.height=Math.max(1,Math.round(r.height*d)); const ctx=c.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); return [ctx,r.width,r.height]; }
  function seta(ctx,x0,y0,x1,y1,cor,lw,rot,trac){ const a=Math.atan2(y1-y0,x1-x0),L=Math.hypot(x1-x0,y1-y0); if(L<4) return; ctx.strokeStyle=cor; ctx.fillStyle=cor; ctx.lineWidth=lw; ctx.setLineDash(trac?[7,6]:[]);
    ctx.beginPath(); ctx.moveTo(x0,y0); ctx.lineTo(x1-Math.cos(a)*lw*2.2,y1-Math.sin(a)*lw*2.2); ctx.stroke(); ctx.setLineDash([]); const h=lw*3.3;
    ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x1-h*Math.cos(a-.45),y1-h*Math.sin(a-.45)); ctx.lineTo(x1-h*Math.cos(a+.45),y1-h*Math.sin(a+.45)); ctx.closePath(); ctx.fill();
    if(rot){ ctx.font=`800 ${Math.max(13,lw*4)}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillText(rot,x1+Math.cos(a)*16,y1+Math.sin(a)*16); } }
  function draw(){
    let [ctx,w,h]=fit(cv); ctx.clearRect(0,0,w,h);
    const chao=h*.74, L=30, k=(w-2*L-60)/10, X=v=>L+30+v*k, lw=Math.max(3,w/240);
    ctx.fillStyle='#c9b79c'; ctx.fillRect(0,chao,w,h-chao); ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(0,chao); ctx.lineTo(w,chao); ctx.stroke();
    ctx.fillStyle='#111'; ctx.font=`600 ${Math.max(11,w/70)}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='top';
    for(let m=0;m<=10;m+=2) ctx.fillText(m+' m',X(m),chao+6);
    ctx.strokeStyle='#2d5bff'; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(X(0),chao+30); ctx.lineTo(X(D),chao+30); ctx.stroke();
    ctx.fillStyle='#2d5bff'; ctx.beginPath(); ctx.moveTo(X(D)+10,chao+30); ctx.lineTo(X(D),chao+24); ctx.lineTo(X(D),chao+36); ctx.fill(); ctx.fillText('d = '+D+' m',X(D/2),chao+34);
    const bw=Math.min(70,w*.1), bh=bw*.8, cx=X(x), cy=chao-bh/2;
    ctx.fillStyle='#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.fillRect(cx-bw/2,chao-bh,bw,bh); ctx.strokeRect(cx-bw/2,chao-bh,bw,bh);
    const E=Math.min(2.6,(h*.62)/100), a=ang*Math.PI/180, fx=Math.cos(a)*F*E, fy=Math.sin(a)*F*E;
    if(F>0){ seta(ctx,cx,cy,cx+fx,cy-fy,'#111',lw,'F'); if(ang%180!==0&&ang!==90){ ctx.strokeStyle='#999'; ctx.setLineDash([4,4]); ctx.lineWidth=1.5; ctx.beginPath(); ctx.moveTo(cx+fx,cy-fy); ctx.lineTo(cx+fx,cy); ctx.stroke(); ctx.setLineDash([]); }
      seta(ctx,cx,cy+3,cx+fx,cy+3,'#11a36a',lw*.9,'Fx',true);
      if(ang>0&&ang<180){ ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.arc(cx,cy,26,-a,0); ctx.stroke(); ctx.fillStyle='#111'; ctx.font=`700 13px ${css('--font-body')}`; ctx.textAlign='left'; ctx.fillText(ang+'°',cx+30,cy-22); } }
    if(pn){ const Lp=h*.11; seta(ctx,cx-bw*.25,cy,cx-bw*.25,cy+Lp,'#111',lw,'P'); seta(ctx,cx+bw*.25,cy,cx+bw*.25,cy-Lp,'#111',lw,'N'); }
    const W=Fx()*x;
    q('leitura').innerHTML=`<span>F<sub>x</sub> = F·cos θ = ${fmt(Fx())} N</span><span>deslocamento = ${fmt(x)} m</span><span><strong>W<sub>F</sub> = ${fmt(W)} J</strong> ${W>0.05?'(motor)':W<-0.05?'(resistente)':'(nulo)'}</span>`+(pn?`<span>W<sub>P</sub> = W<sub>N</sub> = 0</span>`:'');
    graf();
  }
  function graf(){ let [ctx,w,h]=fit(gf); ctx.clearRect(0,0,w,h); const Lm=40,B=24,T=22, X=v=>Lm+(w-Lm-8)*v/10, ym=(h-B+T)/2, Y=f=>ym-(h-B-T)/2*f/100;
    ctx.font=`700 ${Math.max(11,Math.min(15,w/30))}px ${css('--font-body')}`; ctx.fillStyle='#111'; ctx.textAlign='left'; ctx.textBaseline='top'; ctx.fillText('Fx (N) × deslocamento (m)',Lm,2);
    ctx.font=`600 ${Math.max(10,Math.min(13,w/40))}px ${css('--font-body')}`;
    ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.moveTo(Lm,T); ctx.lineTo(Lm,h-B); ctx.moveTo(Lm,ym); ctx.lineTo(w-4,ym); ctx.stroke();
    ctx.fillStyle=css('--sim-muted'); ctx.textAlign='right'; ctx.textBaseline='middle'; [-100,0,100].forEach(f=>ctx.fillText(f,Lm-4,Y(f)));
    ctx.textAlign='center'; ctx.textBaseline='top'; for(let m=2;m<=10;m+=2) ctx.fillText(m,X(m),ym+3);
    const f=Fx(); ctx.fillStyle=f>=0?'rgba(17,163,106,.3)':'rgba(255,79,58,.3)'; ctx.fillRect(X(0),Math.min(Y(f),ym),X(x)-X(0),Math.abs(Y(f)-ym));
    ctx.strokeStyle='#11a36a'; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(X(0),Y(f)); ctx.lineTo(X(x),Y(f)); ctx.stroke(); }
  function anim(ts){ if(!run) return; if(last===null) last=ts; x=Math.min(D,x+(ts-last)/1000*1.5); last=ts; if(x>=D){ run=false; q('play').textContent='▶ De novo'; } draw(); if(run) requestAnimationFrame(anim); }
  function zerar(){ run=false; last=null; x=0; q('play').textContent='▶ Arrastar'; draw(); }
  [['F',' N'],['ang','°'],['d',' m']].forEach(([n,u])=>q(n).oninput=()=>{ const v=+q(n).value; if(n==='F')F=v; if(n==='ang')ang=v; if(n==='d'){D=v; x=Math.min(x,D);} q('o-'+n).textContent=v+u; draw(); });
  q('play').onclick=()=>{ if(x>=D) x=0; run=true; last=null; q('play').textContent='Arrastando…'; requestAnimationFrame(anim); };
  q('reset').onclick=zerar; q('pn').onclick=()=>{ pn=!pn; q('pn').classList.toggle('primary',pn); draw(); };
  window.addEventListener('resize',draw); document.addEventListener('slidechange',()=>requestAnimationFrame(draw));
  if(document.fonts) document.fonts.ready.then(draw); draw();
});
