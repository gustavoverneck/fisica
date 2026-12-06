/* =====================================================================
   queda.js — dois objetos caem (ou são lançados para cima) lado a lado
   Com ar: resistência proporcional a v² (velocidade terminal diferente
   para cada objeto). No vácuo: os dois têm a mesma aceleração g.
   Marcas a cada 0,2 s (foto estroboscópica). Altura inicial 20 m.
   Na página: .queda[data-queda] contendo canvas[data-q-cena],
   input[data-q-v0], output[data-q-o-v0], botões [data-q-ar], [data-q-vacuo],
   [data-q-play], [data-q-reset] e um elemento [data-q-leitura].
   Modelo didático: velocidades terminais (60 m/s e 2 m/s) são aproximadas.
   ===================================================================== */
document.querySelectorAll('[data-queda]').forEach(root=>{
  const q=s=>root.querySelector('[data-q-'+s+']');
  const cv=q('cena'), iV=q('v0'), oV=q('o-v0'), leitura=q('leitura');
  const G=9.8, H0=20, DT=0.002, MARCA=0.2, LENTO=2;
  const OBJ=[{nome:'bola de boliche',vt:60,cor:'#2d5bff',r:.55},{nome:'folha de papel',vt:2,cor:'#fff',r:.45}];
  let ar=false, est=[], t=0, run=false, last=null, C={};
  const fmt=(n,c=1)=>n.toLocaleString('pt-BR',{minimumFractionDigits:c,maximumFractionDigits:c});
  function zerar(){ const v0=+iV.value; oV.textContent=v0+' m/s';
    est=OBJ.map(o=>({y:H0,v:v0,marcas:[{y:H0}],chao:null,ymax:H0})); t=0; run=false; last=null;
    q('play').textContent='▶ Soltar'; ler(); draw(); }
  function passo(dt){ est.forEach((e,i)=>{ if(e.chao!==null) return;
      const k=ar?G/(OBJ[i].vt**2):0, a=-G-k*e.v*Math.abs(e.v);
      e.v+=a*dt; e.y+=e.v*dt; e.ymax=Math.max(e.ymax,e.y);
      if(e.y<=0){ e.y=0; e.chao=t; } }); }
  function anim(ts){ if(!run) return; if(last===null) last=ts;
    let real=(ts-last)/1000/LENTO; last=ts;
    while(real>0){ const d=Math.min(DT,real); const antes=Math.floor(t/MARCA); t+=d; passo(d); real-=d;
      if(Math.floor(t/MARCA)>antes) est.forEach(e=>{ if(e.chao===null) e.marcas.push({y:e.y}); }); }
    if(est.every(e=>e.chao!==null) || t>12){ run=false; q('play').textContent='▶ De novo'; }
    ler(); draw(); if(run) requestAnimationFrame(anim); }
  function ler(){ leitura.innerHTML=est.map((e,i)=>`<span><strong>${OBJ[i].nome}:</strong> ${e.chao!==null?'chegou em '+fmt(e.chao,2)+' s':'t = '+fmt(t,2)+' s'} · v = ${fmt(Math.abs(e.v))} m/s</span>`).join(''); }
  function fit(){const r=cv.getBoundingClientRect(),d=window.devicePixelRatio||1;cv.width=Math.max(1,Math.round(r.width*d));cv.height=Math.max(1,Math.round(r.height*d));const x=cv.getContext('2d');x.setTransform(d,0,0,d,0,0);C={ctx:x,w:r.width,h:r.height};}
  function draw(){ const {ctx,w,h}=C; if(!ctx) return;
    const topo=Math.max(H0,...est.map(e=>e.ymax))+2, k=(h-34)/topo, Y=y=>h-24-y*k;
    ctx.clearRect(0,0,w,h); ctx.fillStyle=ar?'#bfe3ff':'#1b2a6b'; ctx.fillRect(0,0,w,h-24);
    ctx.fillStyle='#8a826f'; ctx.fillRect(0,h-24,w,24);
    const font=getComputedStyle(document.body).getPropertyValue('--font-body');
    ctx.font=`700 ${Math.max(12,w/60)}px ${font}`; ctx.textBaseline='middle';
    ctx.fillStyle=ar?'#111':'#fff4d6'; ctx.textAlign='right'; ctx.fillText(ar?'Com ar':'No vácuo',w-10,16);
    ctx.strokeStyle=ar?'rgba(0,0,0,.25)':'rgba(255,255,255,.3)'; ctx.lineWidth=1;
    for(let y=0;y<=topo;y+=5){ ctx.beginPath(); ctx.moveTo(42,Y(y)); ctx.lineTo(w-10,Y(y)); ctx.stroke(); ctx.fillText(y+' m',6,Y(y)); }
    est.forEach((e,i)=>{ const x=w*(i?0.7:0.4), o=OBJ[i], r=Math.max(7,o.r*k);
      e.marcas.forEach(m=>{ ctx.globalAlpha=.35; ctx.fillStyle=o.cor; ctx.beginPath(); ctx.arc(x,Y(m.y),r,0,7); ctx.fill(); ctx.globalAlpha=1; });
      ctx.fillStyle=o.cor; ctx.strokeStyle='#111'; ctx.lineWidth=3;
      if(i){ ctx.beginPath(); ctx.rect(x-r*1.3,Y(e.y)-r*.35,r*2.6,r*.7); ctx.fill(); ctx.stroke(); }
      else { ctx.beginPath(); ctx.arc(x,Y(e.y),r,0,7); ctx.fill(); ctx.stroke(); }
      ctx.fillStyle=ar?'#111':'#fff4d6'; ctx.textAlign='center'; ctx.fillText(o.nome,x,h-12); }); }
  q('ar').onclick=()=>{ar=true;q('ar').classList.add('primary');q('vacuo').classList.remove('primary');zerar();};
  q('vacuo').onclick=()=>{ar=false;q('vacuo').classList.add('primary');q('ar').classList.remove('primary');zerar();};
  q('play').onclick=()=>{ if(run){run=false;q('play').textContent='▶ Continuar';return;} if(est.every(e=>e.chao!==null)) zerar(); run=true; last=null; q('play').textContent='❚❚ Pausar'; requestAnimationFrame(anim); };
  q('reset').onclick=zerar; iV.oninput=zerar;
  function resize(){fit();draw();}
  window.addEventListener('resize',resize); document.addEventListener('slidechange',()=>requestAnimationFrame(resize));
  if(document.fonts) document.fonts.ready.then(resize);
  q('ar').click(); resize();
});
