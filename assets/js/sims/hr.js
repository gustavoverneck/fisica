/* =====================================================================
   hr.js — vida de uma estrela no diagrama H-R
   Eixo x: temperatura da superfície (quente à esquerda, como os astrônomos
   desenham); eixo y: luminosidade em relação ao Sol (escala logarítmica).
   Escolha a massa inicial e veja o caminho: protoestrela, sequência
   principal, gigante e o fim (anã branca, estrela de nêutrons, buraco negro
   ou anã marrom). Trajetórias simplificadas, só para mostrar a tendência.
   Tempo na sequência principal: t ≈ 10 bilhões de anos × M^(-2,5).
   Na página: [data-hr] com canvas [data-hr-cena], botões [data-hr-m="1"]
   (massa em massas solares), [data-hr-play] e [data-hr-leitura].
   ===================================================================== */
document.querySelectorAll('[data-hr]').forEach(root=>{
  const q=s=>root.querySelector('[data-hr-'+s+']'), cv=q('cena');
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const TMAX=40000, TMIN=2500, LMIN=-4.5, LMAX=6;
  let M=1, kf=[], u=0, run=true, last=null;
  const anos=t=>t>=1e9?(t/1e9).toLocaleString('pt-BR',{maximumFractionDigits:1})+' bilhões de anos':t>=1e6?Math.round(t/1e6).toLocaleString('pt-BR')+' milhões de anos':Math.round(t).toLocaleString('pt-BR')+' anos';
  function trilha(M){
    if(M<0.08) return [{T:2900,L:-1,n:'Protoestrela',a:'nuvem se contraindo'},{T:2600,L:-3,n:'Anã marrom',a:'massa pequena demais: o hidrogênio nunca entra em fusão estável'},{T:2500,L:-4.4,n:'Anã marrom esfriando',a:'brilha fraco e esfria para sempre'}];
    const Lms=Math.log10(Math.pow(M,3.5)), Tms=5800*Math.sqrt(M), t=1e10*Math.pow(M,-2.5);
    const k=[{T:3600,L:Lms+1.2,n:'Protoestrela',a:'a nuvem se contrai e esquenta'},{T:Tms,L:Lms,n:'Sequência principal',a:'fusão de hidrogênio em hélio no núcleo',d:3,t:0},{T:Tms*0.95,L:Lms+0.25,n:'Sequência principal',a:'fim do hidrogênio no núcleo',t:t}];
    if(t>1.38e10) { k[2].n='Ainda na sequência principal'; k[2].a='vive mais que a idade atual do Universo (13,8 bilhões de anos)'; return k; }
    if(M<8) return k.concat([{T:3500,L:Math.min(Lms+3,4.3),n:'Gigante vermelha',a:'o núcleo encolhe, as camadas de fora incham e esfriam',t:t*1.1},
      {T:TMAX,L:Math.min(Lms+2.5,3.8),n:'Nebulosa planetária',a:'as camadas de fora se espalham pelo espaço',t:t*1.12},
      {T:30000,L:-1.5,n:'Anã branca',a:'núcleo do tamanho da Terra, sem fusão',t:t*1.12},
      {T:4500,L:-4.3,n:'Anã branca esfriando',a:'um dia vira anã negra (nenhuma existe ainda)',t:t*1.12+1e10}]);
    return k.concat([{T:3500,L:Lms+0.2,n:'Supergigante vermelha',a:'funde elementos cada vez mais pesados, até o ferro',t:t*1.1},
      {T:3500,L:Lms+0.2,n:'SUPERNOVA',a:'o núcleo de ferro desaba e a estrela explode',t:t*1.1,sn:1},
      {T:null,n:M<20?'Estrela de nêutrons':'Buraco negro',a:M<20?'cerca de 20 km de diâmetro, mais massa que o Sol':'nem a luz escapa (fora do diagrama)',t:t*1.1}]);
  }
  const X=(T,w)=>{ const f=(Math.log10(TMAX)-Math.log10(Math.min(TMAX,Math.max(TMIN,T))))/(Math.log10(TMAX)-Math.log10(TMIN)); return 54+f*(w-70); };
  const Y=(L,h)=>{ return 14+(LMAX-L)/(LMAX-LMIN)*(h-48); };
  const cor=T=>T>10000?'#9fc3ff':T>7500?'#ffffff':T>5200?'#ffd23f':T>3900?'#ff9f43':'#ff4f3a';
  function pos(u){ const i=Math.min(kf.length-1,Math.floor(u)), f=u-i, a=kf[i], b=kf[Math.min(kf.length-1,i+1)];
    if(!b.T||!a.T) return {T:a.T,L:a.L,k:a}; const lt=Math.log10(a.T)+(Math.log10(b.T)-Math.log10(a.T))*f; return {T:Math.pow(10,lt),L:a.L+(b.L-a.L)*f,k:f>.5?b:a}; }
  function draw(){ const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width, h=r.height, fs=Math.max(13,Math.min(16,w/42));
    ctx.fillStyle='#1b1f3b'; ctx.fillRect(0,0,w,h); ctx.font=`700 ${fs}px ${css('--font-body')}`;
    // faixa da sequência principal e regiões
    ctx.strokeStyle='rgba(255,255,255,.18)'; ctx.lineWidth=18; ctx.lineCap='round'; ctx.beginPath(); ctx.moveTo(X(36000,w),Y(5.3,h)); ctx.lineTo(X(5800,w),Y(0,h)); ctx.lineTo(X(3000,w),Y(-2.6,h)); ctx.stroke(); ctx.lineCap='butt';
    ctx.fillStyle='rgba(255,255,255,.8)'; ctx.fillText('sequência principal',X(16000,w),Y(1.2,h)); ctx.fillText('gigantes',X(4200,w),Y(3.2,h)); ctx.fillText('anãs brancas',X(30000,w),Y(-3,h));
    ctx.fillStyle='#ffd23f'; ctx.beginPath(); ctx.arc(X(5800,w),Y(0,h),5,0,7); ctx.fill(); ctx.fillText('Sol hoje',X(5800,w)+8,Y(0,h)+16);
    // eixos
    ctx.strokeStyle='#fff'; ctx.lineWidth=1.5; ctx.beginPath(); ctx.moveTo(50,10); ctx.lineTo(50,h-32); ctx.lineTo(w-10,h-32); ctx.stroke(); ctx.fillStyle='#fff';
    [[30000,'30 000 K'],[10000,'10 000 K'],[5800,'5 800 K'],[3000,'3 000 K']].forEach(([T,s])=>{ ctx.textAlign='center'; ctx.fillText(s,X(T,w),h-14); });
    ctx.textAlign='right'; [[6,'10⁶'],[4,'10⁴'],[2,'10²'],[0,'1'],[-2,'10⁻²'],[-4,'10⁻⁴']].forEach(([L,s])=>ctx.fillText(s,46,Y(L,h)+4));
    ctx.textAlign='left'; ctx.fillText('← mais quente     temperatura da superfície     mais fria →',w*.3,h-1);
    ctx.save(); ctx.translate(12,h*.7); ctx.rotate(-Math.PI/2); ctx.fillText('luminosidade (Sol = 1)',0,0); ctx.restore();
    // trilha
    ctx.strokeStyle='rgba(255,210,63,.8)'; ctx.lineWidth=2.5; ctx.setLineDash([6,4]); ctx.beginPath(); let ini=true;
    for(let s=0;s<=Math.min(u,kf.length-1);s+=.02){ const p=pos(s); if(!p.T) break; const x=X(p.T,w),y=Y(p.L,h); ini?ctx.moveTo(x,y):ctx.lineTo(x,y); ini=false; } ctx.stroke(); ctx.setLineDash([]);
    const p=pos(u), k=p.k;
    if(p.T){ const x=X(p.T,w),y=Y(p.L,h); if(k.sn){ ctx.fillStyle='rgba(255,255,255,.9)'; ctx.beginPath(); ctx.arc(x,y,26,0,7); ctx.fill(); }
      ctx.fillStyle=cor(p.T); ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.arc(x,y,9,0,7); ctx.fill(); ctx.stroke(); }
    else { ctx.fillStyle='#000'; ctx.strokeStyle='#ff4f3a'; ctx.lineWidth=3; ctx.beginPath(); const bx=w-40, by=Y(-3,h); ctx.arc(bx,by,16,0,7); ctx.fill(); ctx.stroke(); ctx.fillStyle='#fff'; ctx.textAlign='right'; ctx.fillText(k.n,bx-24,by+5); ctx.textAlign='left'; }
    q('leitura').innerHTML=`<span><strong>${k.n}</strong></span><span>${k.a}</span>`+(k.t?`<span>idade: cerca de ${anos(k.t)}</span>`:''); }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts;
    if(run && kf.length){ const i=Math.floor(u); const vel=(kf[i]&&kf[i].d)?1/kf[i].d:1/1.6; u=Math.min(kf.length-1,u+dt*vel); if(u>=kf.length-1){ run=false; q('play').textContent='↺ Recomeçar'; } }
    draw(); requestAnimationFrame(loop); }
  function escolhe(m){ M=m; kf=trilha(M); u=0; run=true; q('play').textContent='❚❚ Pausar';
    root.querySelectorAll('[data-hr-m]').forEach(b=>b.classList.toggle('primary',+b.dataset.hrM===m)); }
  root.querySelectorAll('[data-hr-m]').forEach(b=>b.onclick=()=>escolhe(+b.dataset.hrM));
  q('play').onclick=()=>{ if(u>=kf.length-1){ u=0; run=true; } else run=!run; q('play').textContent=run?'❚❚ Pausar':'▶ Continuar'; };
  escolhe(1); requestAnimationFrame(loop);
});
