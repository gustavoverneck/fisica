/* =====================================================================
   mu-pista.js — simulação do Movimento Uniforme
   Carrinho numa pista de 0 a 100 m, marcas a cada segundo e gráfico s × t.
   Precisa na página: canvas#track, canvas#graph, input#in-s0, input#in-v,
   output#o-s0, output#o-v, botões #b-play e #b-reset, spans #r-t, #r-s e #eq.
   ===================================================================== */
(function(){
  const track=document.getElementById('track'), graph=document.getElementById('graph');
  const iS0=document.getElementById('in-s0'), iV=document.getElementById('in-v');
  const bPlay=document.getElementById('b-play'), bReset=document.getElementById('b-reset');
  const XMAX=100, TMAX=20;
  const fmt=n=>n.toLocaleString('pt-BR',{minimumFractionDigits:1,maximumFractionDigits:1});
  let s0=+iS0.value, v=+iV.value, t=0, running=false, last=null, marks=[], path=[];
  let T={}, G={};
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  function fit(c){
    const r=c.getBoundingClientRect(), d=window.devicePixelRatio||1;
    c.width=Math.max(1,Math.round(r.width*d)); c.height=Math.max(1,Math.round(r.height*d));
    const ctx=c.getContext('2d'); ctx.setTransform(d,0,0,d,0,0);
    return {ctx,w:r.width,h:r.height};
  }
  function resize(){T=fit(track);G=fit(graph);draw();}
  const tEnd=()=> v>0?Math.min(TMAX,(XMAX-s0)/v): v<0?Math.min(TMAX,-s0/v):TMAX;
  function reset(){
    running=false;last=null;t=0;s0=+iS0.value;v=+iV.value;
    marks=[{t:0,s:s0}];path=[{t:0,s:s0}];
    document.getElementById('o-s0').textContent=s0+' m';
    document.getElementById('o-v').textContent=v+' m/s';
    tex(document.getElementById('eq'),'s = '+s0+(v<0?' - ':' + ')+Math.abs(v)+'\\,t',
        's = '+s0+(v<0?' − ':' + ')+Math.abs(v)+'·t');
    bPlay.textContent='▶ Iniciar'; draw();
  }
  function frame(ts){
    if(!running) return;
    if(last===null) last=ts;
    let nt=t+(ts-last)/1000; last=ts;
    const te=tEnd(); if(nt>=te){nt=te;running=false;}
    for(let k=Math.floor(t)+1;k<=Math.floor(nt+1e-9);k++) marks.push({t:k,s:s0+v*k});
    t=nt; path.push({t,s:s0+v*t});
    if(!running) bPlay.textContent='▶ De novo';
    draw(); if(running) requestAnimationFrame(frame);
  }
  bPlay.onclick=()=>{
    if(running){running=false;bPlay.textContent='▶ Continuar';return;}
    if(t>=tEnd()-1e-9) reset();
    running=true;last=null;bPlay.textContent='❚❚ Pausar';requestAnimationFrame(frame);
  };
  bReset.onclick=reset; iS0.oninput=reset; iV.oninput=reset;

  function draw(){ drawTrack(); drawGraph();
    tex(document.getElementById('r-t'),'t = \\mathbf{'+fmt(t).replace(',','{,}')+'}\\ \\text{s}','t = '+fmt(t)+' s');
    tex(document.getElementById('r-s'),'s = \\mathbf{'+fmt(s0+v*t).replace(',','{,}')+'}\\ \\text{m}','s = '+fmt(s0+v*t)+' m'); }

  function drawTrack(){
    const {ctx,w,h}=T; if(!ctx) return;
    const font=css('--font-body'), ink=css('--sim-text'), muted=css('--sim-muted');
    ctx.clearRect(0,0,w,h);
    const px=Math.max(24,w*.04), X=s=>px+(w-2*px)*s/XMAX;
    const roadY=h*.5, roadH=Math.max(18,h*.2);
    ctx.fillStyle=css('--sim-road'); ctx.fillRect(px-10,roadY,w-2*px+20,roadH);
    // régua
    ctx.strokeStyle=muted;ctx.fillStyle=muted;ctx.lineWidth=2;
    const fs=Math.max(11,Math.min(18,w/55)); ctx.font=`600 ${fs}px ${font}`;ctx.textAlign='center';ctx.textBaseline='top';
    for(let s=0;s<=XMAX;s+=10){ctx.beginPath();ctx.moveTo(X(s),roadY+roadH);ctx.lineTo(X(s),roadY+roadH+8);ctx.stroke();
      if(w>420||s%20===0) ctx.fillText(s+' m',X(s),roadY+roadH+11);}
    // marcas de cada segundo (estroboscópio)
    ctx.textBaseline='bottom';
    marks.forEach((m,i)=>{
      ctx.fillStyle=css('--sim-mark');ctx.beginPath();ctx.arc(X(m.s),roadY-10,Math.max(4,fs*.33),0,7);ctx.fill();
      if(Math.abs(v)*(w-2*px)/XMAX>fs*2.2||i===0){ctx.fillStyle=ink;ctx.fillText(m.t+' s',X(m.s),roadY-18);}
    });
    // carrinho
    const s=s0+v*t, cw=Math.max(34,Math.min(70,w*.07)), ch=cw*.45, cx=X(s), cy=roadY+roadH*.5-ch*.55;
    ctx.save();ctx.translate(cx,cy);if(v<0)ctx.scale(-1,1);
    ctx.fillStyle=css('--sim-car');
    ctx.beginPath();ctx.roundRect?ctx.roundRect(-cw/2,-ch/2,cw,ch,ch*.3):ctx.rect(-cw/2,-ch/2,cw,ch);ctx.fill();
    ctx.beginPath();ctx.roundRect?ctx.roundRect(-cw*.2,-ch*.95,cw*.45,ch*.55,ch*.2):ctx.rect(-cw*.2,-ch*.95,cw*.45,ch*.55);ctx.fill();
    ctx.fillStyle=css('--sim-wheel');[-cw*.28,cw*.28].forEach(x=>{ctx.beginPath();ctx.arc(x,ch/2,ch*.28,0,7);ctx.fill();});
    ctx.restore();
    // seta da velocidade
    if(v!==0){const L=Math.min(90,Math.abs(v)*9)*(v>0?1:-1), y=cy-ch*1.5;
      ctx.strokeStyle=css('--sim-line');ctx.fillStyle=css('--sim-line');ctx.lineWidth=3;
      ctx.beginPath();ctx.moveTo(cx,y);ctx.lineTo(cx+L,y);ctx.stroke();
      ctx.beginPath();ctx.moveTo(cx+L,y);ctx.lineTo(cx+L-Math.sign(L)*10,y-6);ctx.lineTo(cx+L-Math.sign(L)*10,y+6);ctx.fill();
      ctx.textAlign=v>0?'left':'right';ctx.textBaseline='middle';ctx.fillText(' v ',cx+L+(v>0?4:-4),y);}
  }

  function drawGraph(){
    const {ctx,w,h}=G; if(!ctx) return;
    const font=css('--font-body'), ink=css('--sim-text'), muted=css('--sim-muted'), grid=css('--sim-grid');
    ctx.clearRect(0,0,w,h);
    const fs=Math.max(11,Math.min(17,w/40));
    const L=fs*3.4, R=14, Tp=fs*1.4, B=fs*2.6, pw=w-L-R, ph=h-Tp-B;
    const X=t=>L+pw*t/TMAX, Y=s=>Tp+ph*(1-s/XMAX);
    ctx.font=`600 ${fs}px ${font}`;ctx.lineWidth=1;
    ctx.strokeStyle=grid;ctx.fillStyle=muted;
    ctx.textAlign='center';ctx.textBaseline='top';
    for(let tt=0;tt<=TMAX;tt+=5){ctx.beginPath();ctx.moveTo(X(tt),Tp);ctx.lineTo(X(tt),Tp+ph);ctx.stroke();ctx.fillText(tt,X(tt),Tp+ph+5);}
    ctx.textAlign='right';ctx.textBaseline='middle';
    for(let s=0;s<=XMAX;s+=20){ctx.beginPath();ctx.moveTo(L,Y(s));ctx.lineTo(L+pw,Y(s));ctx.stroke();ctx.fillText(s,L-6,Y(s));}
    ctx.strokeStyle=ink;ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(L,Tp);ctx.lineTo(L,Tp+ph);ctx.lineTo(L+pw,Tp+ph);ctx.stroke();
    ctx.fillStyle=ink;ctx.textAlign='right';ctx.textBaseline='bottom';ctx.fillText('t (s)',L+pw,Tp+ph+B-2);
    ctx.textAlign='left';ctx.textBaseline='top';ctx.fillText('s (m)',L+6,2);
    // trajetória
    ctx.strokeStyle=css('--sim-line');ctx.lineWidth=4;ctx.lineJoin='round';ctx.beginPath();
    path.forEach((p,i)=>i?ctx.lineTo(X(p.t),Y(p.s)):ctx.moveTo(X(p.t),Y(p.s)));ctx.stroke();
    ctx.fillStyle=css('--sim-mark');
    marks.forEach(m=>{ctx.beginPath();ctx.arc(X(m.t),Y(m.s),4,0,7);ctx.fill();});
    ctx.fillStyle=css('--sim-car');ctx.beginPath();ctx.arc(X(t),Y(s0+v*t),7,0,7);ctx.fill();
  }
  window.addEventListener('resize',resize);
  document.addEventListener('slidechange',()=>requestAnimationFrame(resize));
  if(document.fonts) document.fonts.ready.then(resize);
  reset(); resize();
})();
