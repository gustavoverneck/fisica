/* =====================================================================
   graficos.js — gráficos ligados: s × t, v × t e a × t ao mesmo tempo
   Escolha uma "história" (parado, MU para frente, MU para trás, acelerando,
   freando) e veja o carro e os três gráficos se formarem juntos.
   No v × t, a área até o instante atual fica pintada: é o deslocamento.
   Na página: [data-graficos] contendo canvas [data-g-pista], [data-g-s],
   [data-g-v], [data-g-a], botões [data-historia="..."], [data-g-play],
   [data-g-reset] e um elemento [data-g-leitura].
   ===================================================================== */
document.querySelectorAll('[data-graficos]').forEach(root=>{
  const q=s=>root.querySelector('[data-g-'+s+']'), T=6;
  const H={parado:{s0:20,v0:0,a:0,nome:'Parado'},frente:{s0:0,v0:6,a:0,nome:'MU para frente'},
           tras:{s0:40,v0:-6,a:0,nome:'MU para trás'},acelera:{s0:0,v0:0,a:2,nome:'Acelerando'},
           freia:{s0:0,v0:12,a:-2,nome:'Freando até parar'}};
  let h=H.frente,t=0,run=false,last=null,C={};
  const s=x=>h.s0+h.v0*x+h.a*x*x/2, v=x=>h.v0+h.a*x;
  const fmt=n=>(Math.abs(n)<1e-9?0:n).toLocaleString('pt-BR',{maximumFractionDigits:1});
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  function fit(c){const r=c.getBoundingClientRect(),d=window.devicePixelRatio||1;c.width=Math.max(1,Math.round(r.width*d));c.height=Math.max(1,Math.round(r.height*d));const x=c.getContext('2d');x.setTransform(d,0,0,d,0,0);return{ctx:x,w:r.width,h:r.height};}
  function eixos(o,titulo,ymin,ymax,f,cor,area){
    const {ctx,w,h:H2}=o; if(!ctx) return; ctx.clearRect(0,0,w,H2);
    const fs=Math.max(11,Math.min(14,w/26)), L=fs*2.6, R=8, Tp=fs*1.5, B=fs*1.6, pw=w-L-R, ph=H2-Tp-B;
    const X=x=>L+pw*x/T, Y=y=>Tp+ph*(1-(y-ymin)/(ymax-ymin));
    ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.fillStyle='#111'; ctx.textAlign='left'; ctx.textBaseline='top'; ctx.fillText(titulo,L,2);
    ctx.strokeStyle=css('--sim-grid'); ctx.lineWidth=1; ctx.fillStyle=css('--sim-muted'); ctx.font=`600 ${fs*.85}px ${css('--font-body')}`;
    const passo=(ymax-ymin)/4; ctx.textAlign='right'; ctx.textBaseline='middle';
    for(let k=0;k<=4;k++){const y=ymin+k*passo; ctx.beginPath(); ctx.moveTo(L,Y(y)); ctx.lineTo(L+pw,Y(y)); ctx.stroke(); ctx.fillText(fmt(y),L-4,Y(y));}
    ctx.textAlign='center'; ctx.textBaseline='top'; for(let x=0;x<=T;x+=2) ctx.fillText(x+' s',X(x),Tp+ph+3);
    ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.moveTo(L,Tp); ctx.lineTo(L,Tp+ph); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(L,Y(0)); ctx.lineTo(L+pw,Y(0)); ctx.stroke();
    if(area&&t>0){ ctx.fillStyle='rgba(45,91,255,.22)'; ctx.beginPath(); ctx.moveTo(X(0),Y(0));
      for(let i=0;i<=60;i++){const x=t*i/60; ctx.lineTo(X(x),Y(f(x)));} ctx.lineTo(X(t),Y(0)); ctx.closePath(); ctx.fill(); }
    ctx.strokeStyle=cor; ctx.lineWidth=4; ctx.lineJoin='round'; ctx.beginPath();
    for(let i=0;i<=80;i++){const x=t*i/80; i?ctx.lineTo(X(x),Y(f(x))):ctx.moveTo(X(x),Y(f(x)));} ctx.stroke();
    ctx.fillStyle=cor; ctx.beginPath(); ctx.arc(X(t),Y(f(t)),5,0,7); ctx.fill();
  }
  function draw(){
    const p=C.p; if(p&&p.ctx){ const {ctx,w,h:H2}=p; ctx.clearRect(0,0,w,H2); const L=20, X=x=>L+(w-2*L)*x/40, y=H2*.55;
      ctx.fillStyle='#555'; ctx.fillRect(0,y-14,w,28); ctx.strokeStyle='#fff'; ctx.setLineDash([10,8]); ctx.lineWidth=2; ctx.beginPath(); ctx.moveTo(0,y); ctx.lineTo(w,y); ctx.stroke(); ctx.setLineDash([]);
      ctx.fillStyle='#111'; ctx.font=`700 ${Math.max(11,w/70)}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='top';
      for(let k=0;k<=40;k+=10) ctx.fillText(k+' m',X(k),y+18);
      const cx=X(s(t)); ctx.fillStyle=css('--sim-car'); ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.rect(cx-16,y-12,32,16); ctx.fill(); ctx.stroke();
      if(Math.abs(v(t))>1e-9){ const L2=Math.sign(v(t))*Math.min(60,8+Math.abs(v(t))*5); ctx.strokeStyle='#ff4f3a'; ctx.lineWidth=4; ctx.beginPath(); ctx.moveTo(cx,y-22); ctx.lineTo(cx+L2,y-22); ctx.stroke(); } }
    eixos(C.s,'posição s (m)',0,40,s,'#2d5bff');
    eixos(C.v,'velocidade v (m/s)',-12,12,v,'#ff4f3a',true);
    eixos(C.a,'aceleração a (m/s²)',-4,4,()=>h.a,'#11a36a');
    q('leitura').innerHTML=`<span><strong>${h.nome}</strong></span><span>t = ${fmt(t)} s</span><span>s = ${fmt(s(t))} m</span><span>v = ${fmt(v(t))} m/s</span><span>a = ${fmt(h.a)} m/s²</span><span>área azul = Δs = ${fmt(s(t)-h.s0)} m</span>`;
  }
  function anim(ts){ if(!run) return; if(last===null) last=ts; t=Math.min(T,t+(ts-last)/1000); last=ts; if(t>=T){run=false;q('play').textContent='▶ De novo';} draw(); if(run) requestAnimationFrame(anim); }
  function zerar(){ t=0; run=false; last=null; q('play').textContent='▶ Iniciar'; draw(); }
  root.querySelectorAll('[data-historia]').forEach(b=>b.onclick=()=>{ h=H[b.dataset.historia]; root.querySelectorAll('[data-historia]').forEach(x=>x.classList.toggle('primary',x===b)); zerar(); });
  q('play').onclick=()=>{ if(run){run=false;q('play').textContent='▶ Continuar';return;} if(t>=T) t=0; run=true; last=null; q('play').textContent='❚❚ Pausar'; requestAnimationFrame(anim); };
  q('reset').onclick=zerar;
  function resize(){ C={p:fit(q('pista')),s:fit(q('s')),v:fit(q('v')),a:fit(q('a'))}; draw(); }
  window.addEventListener('resize',resize); document.addEventListener('slidechange',()=>requestAnimationFrame(resize));
  if(document.fonts) document.fonts.ready.then(resize);
  root.querySelector('[data-historia="frente"]').classList.add('primary'); resize();
});
