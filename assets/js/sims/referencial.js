/* =====================================================================
   referencial.js — a mesma queda vista de dois referenciais
   Um passageiro solta uma bola dentro de um ônibus em movimento uniforme.
   "Da calçada": o chão fica parado, o ônibus anda, a bola faz uma curva.
   "Do ônibus": o ônibus fica parado, a paisagem anda, a bola cai em linha reta.
   Na página: canvas#ref-canvas, botões #ref-chao, #ref-onibus, #ref-soltar,
   #ref-zerar e um elemento #ref-texto para a explicação.
   ===================================================================== */
(function(){
  const cv=document.getElementById('ref-canvas'); if(!cv) return;
  const bChao=document.getElementById('ref-chao'), bOnibus=document.getElementById('ref-onibus');
  const bSoltar=document.getElementById('ref-soltar'), bZerar=document.getElementById('ref-zerar'), txt=document.getElementById('ref-texto');
  const V=10, G=9.8, H=1.6, PISO=0.9, LENTO=4, BUS=12, VISTA=30;   // m/s, m/s², m, m, ×, m, m
  let vista='chao', t=0, solta=null, rodando=false, last=null, rastro=[], C={};
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  function fit(){const r=cv.getBoundingClientRect(),d=window.devicePixelRatio||1;
    cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); C={ctx,w:r.width,h:r.height};}
  const busX=tt=>3+V*tt;                       // traseira do ônibus (m), no referencial do chão
  function bola(tt){                            // posição da bola no referencial do chão
    if(solta===null) return {x:busX(tt)+BUS*0.55, y:PISO+H};
    const dt=tt-solta, y=Math.max(PISO, PISO+H-G*dt*dt/2);
    const tq=Math.sqrt(2*H/G), dtc=Math.min(dt,tq);
    return {x:busX(solta)+BUS*0.55+V*dtc + (dt>tq?V*(dt-tq):0), y};
  }
  function draw(){
    const {ctx,w,h}=C; if(!ctx) return;
    const k=w/VISTA, chaoY=h*0.82;
    const cam = vista==='chao' ? 0 : busX(t)-VISTA/2+BUS/2;       // x (m) da borda esquerda da tela
    const X=x=>(x-cam)*k, Y=y=>chaoY-y*k;
    ctx.clearRect(0,0,w,h);
    ctx.fillStyle='#bfe3ff'; ctx.fillRect(0,0,w,chaoY);
    ctx.fillStyle='#555'; ctx.fillRect(0,chaoY,w,h-chaoY);
    ctx.strokeStyle='#fff'; ctx.lineWidth=3; ctx.setLineDash([k*1.5,k*1.5]);
    ctx.lineDashOffset=cam*k; ctx.beginPath(); ctx.moveTo(0,chaoY+(h-chaoY)/2); ctx.lineTo(w,chaoY+(h-chaoY)/2); ctx.stroke(); ctx.setLineDash([]);
    // postes a cada 5 m (fixos no chão)
    for(let x=Math.floor(cam/5)*5; x<cam+VISTA+5; x+=5){
      ctx.fillStyle='#111'; ctx.fillRect(X(x)-3,Y(6),6,6*k);
      ctx.fillStyle='#ffcc00'; ctx.beginPath(); ctx.arc(X(x),Y(6),7,0,7); ctx.fill(); ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.stroke();
    }
    // observador na calçada (fixo no chão, em x = 27 m)
    const ox=X(27); ctx.fillStyle='#ff4f3a'; ctx.strokeStyle='#111'; ctx.lineWidth=3;
    ctx.beginPath(); ctx.arc(ox,Y(1.62),k*0.22,0,7); ctx.fill(); ctx.stroke();
    ctx.fillRect(ox-k*0.18,Y(1.4),k*0.36,k*0.75); ctx.strokeRect(ox-k*0.18,Y(1.4),k*0.36,k*0.75);
    ctx.beginPath(); ctx.moveTo(ox-k*0.1,Y(0.65)); ctx.lineTo(ox-k*0.12,Y(0)); ctx.moveTo(ox+k*0.1,Y(0.65)); ctx.lineTo(ox+k*0.12,Y(0)); ctx.stroke();
    // ônibus
    const bx=X(busX(t));
    ctx.fillStyle='#ffcc00'; ctx.strokeStyle='#111'; ctx.lineWidth=4;
    ctx.beginPath(); ctx.roundRect?ctx.roundRect(bx,Y(3.2),BUS*k,2.6*k,10):ctx.rect(bx,Y(3.2),BUS*k,2.6*k); ctx.fill(); ctx.stroke();
    ctx.fillStyle='rgba(255,255,255,.75)'; ctx.fillRect(bx+k*0.6,Y(2.9),BUS*k-k*1.2,k*1.2); ctx.strokeRect(bx+k*0.6,Y(2.9),BUS*k-k*1.2,k*1.2);
    ctx.fillStyle='#fff'; [2.2,BUS-2.2].forEach(dx=>{ctx.beginPath();ctx.arc(bx+dx*k,Y(0.5),k*0.5,0,7);ctx.fill();ctx.stroke();});
    // passageiro (mão em 55% do ônibus)
    const px=bx+BUS*0.55*k; ctx.fillStyle='#2d5bff'; ctx.lineWidth=3;
    ctx.beginPath(); ctx.arc(px-k*0.45,Y(2.55),k*0.2,0,7); ctx.fill(); ctx.stroke();
    ctx.fillRect(px-k*0.62,Y(2.35),k*0.34,k*0.8); ctx.strokeRect(px-k*0.62,Y(2.35),k*0.34,k*0.8);
    ctx.beginPath(); ctx.moveTo(px-k*0.3,Y(2.15)); ctx.lineTo(px,Y(PISO+H)); ctx.stroke();
    // rastro e bola
    ctx.strokeStyle=css('--sim-line')||'#111'; ctx.lineWidth=4; ctx.setLineDash([2,8]); ctx.lineCap='round';
    ctx.beginPath(); rastro.forEach((p,i)=>{const sx=vista==='chao'?X(p.x):X(p.x-busX(p.t)+busX(t)); i?ctx.lineTo(sx,Y(p.y)):ctx.moveTo(sx,Y(p.y));}); ctx.stroke(); ctx.setLineDash([]);
    const b=bola(t); ctx.fillStyle='#ff4f3a'; ctx.strokeStyle='#111'; ctx.lineWidth=3;
    ctx.beginPath(); ctx.arc(X(b.x),Y(b.y),k*0.2,0,7); ctx.fill(); ctx.stroke();
    // etiqueta da vista
    ctx.fillStyle='#111'; ctx.font=`800 ${Math.max(13,w/55)}px ${css('--font-body')}`; ctx.textBaseline='top';
    ctx.fillText(vista==='chao'?'Câmera parada na calçada':'Câmera presa dentro do ônibus',12,10);
    ctx.font=`600 ${Math.max(11,w/75)}px ${css('--font-body')}`; ctx.fillText('câmera lenta (4×)',12,10+Math.max(16,w/45));
  }
  function passo(ts){
    if(!rodando) return; if(last===null) last=ts;
    t+=(ts-last)/1000/LENTO; last=ts;
    if(armado && solta===null && t>=0.12){ solta=t; armado=false; }
    if(solta!==null){ const b=bola(t); rastro.push({x:b.x,y:b.y,t}); if(b.y<=PISO && t-solta>Math.sqrt(2*H/G)+0.15) rodando=false; }
    if(busX(t)>VISTA+2 && vista==='chao') rodando=false;
    draw(); if(rodando) requestAnimationFrame(passo);
  }
  function zerar(){ t=0; solta=null; rastro=[]; rodando=false; last=null; draw(); }
  let armado=false;
  function soltar(){ zerar(); rodando=true; armado=true; requestAnimationFrame(passo); }
  function setVista(v){ vista=v; bChao.classList.toggle('primary',v==='chao'); bOnibus.classList.toggle('primary',v==='onibus');
    txt.innerHTML = v==='chao'
      ? '<strong>Para quem está na calçada</strong>, a bola anda para a frente junto com o ônibus enquanto cai: a trajetória é uma <mark>curva</mark>.'
      : '<strong>Para quem está no ônibus</strong>, a bola cai reto, ao lado da mão do passageiro: a trajetória é uma <mark>reta vertical</mark>.';
    draw(); }
  bChao.onclick=()=>setVista('chao'); bOnibus.onclick=()=>setVista('onibus');
  bSoltar.onclick=soltar; bZerar.onclick=zerar;
  function resize(){fit();draw();}
  window.addEventListener('resize',resize);
  document.addEventListener('slidechange',()=>requestAnimationFrame(resize));
  if(document.fonts) document.fonts.ready.then(resize);
  setVista('chao'); resize();
})();
