/* Movimento retrógrado: [data-retrogrado], canvases [data-orbitas/longitude],
   [data-tempo], [data-etapa], [data-retro-leitura], botões [data-origem].
   Círculos didáticos: raios 1 e 1,5; períodos 1 e 2 (unidades do modelo).
   Terra na origem é uma transformação de coordenadas, não o sistema ptolomaico. */
(function(){document.querySelectorAll('[data-retrogrado]').forEach(root=>{
 const $=s=>root.querySelector(s),scene=$('[data-orbitas]'),plot=$('[data-longitude]'),input=$('[data-tempo]');let origem='sol';
 const css=n=>getComputedStyle(root).getPropertyValue(n).trim(),fmt=n=>n.toLocaleString('pt-BR',{maximumFractionDigits:1});
 const pontos=i=>{const t=(i-50)/100,a=2*Math.PI*t,b=Math.PI*t;return {e:{x:Math.cos(a),y:Math.sin(a)},m:{x:1.5*Math.cos(b),y:1.5*Math.sin(b)}};};
 const ang=i=>{const p=pontos(i);return Math.atan2(p.m.y-p.e.y,p.m.x-p.e.x)*180/Math.PI;};
 function fit(c){const r=c.getBoundingClientRect(),d=devicePixelRatio||1;c.width=Math.max(1,Math.round(r.width*d));c.height=Math.max(1,Math.round(r.height*d));const ctx=c.getContext('2d');ctx.setTransform(d,0,0,d,0,0);return {ctx,w:r.width,h:r.height};}
 function draw(){
  const etapa=+input.value,p=pontos(etapa),retro=ang(etapa+.01)<ang(etapa-.01);root.dataset.longitude=ang(etapa);root.dataset.retrogrado=retro;
  $('[data-etapa]').textContent=etapa+' / 100';$('[data-retro-leitura]').textContent='Longitude aparente: '+fmt(ang(etapa))+'°. '+(retro?'Recuo aparente: a longitude diminui.':'Avanço aparente: a longitude aumenta.');
  const {ctx,w,h}=fit(scene);if(w>10){
   const fs=w>420?24:16,cx=w/2,cy=h/2,esc=Math.min(w,h)/(origem==='sol'?3.9:5.9);ctx.font=`700 ${fs}px ${css('--font-body')}`;
   const xy=q=>[cx+q.x*esc,cy-q.y*esc];
   function trace(lista,cor){ctx.strokeStyle=cor;ctx.lineWidth=2;ctx.beginPath();lista.forEach((q,i)=>{const [x,y]=xy(q);i?ctx.lineTo(x,y):ctx.moveTo(x,y);});ctx.stroke();}
   if(origem==='sol'){
    [1,1.5].forEach(r=>{ctx.strokeStyle=css('--sim-grid');ctx.lineWidth=2;ctx.beginPath();ctx.arc(cx,cy,r*esc,0,7);ctx.stroke();});
   }else{trace(Array.from({length:201},(_,i)=>{const q=pontos(i/2);return{x:q.m.x-q.e.x,y:q.m.y-q.e.y};}),css('--accent2'));}
   const ref=origem==='terra'?p.e:{x:0,y:0},sol={x:-ref.x,y:-ref.y},terra={x:p.e.x-ref.x,y:p.e.y-ref.y},marte={x:p.m.x-ref.x,y:p.m.y-ref.y};
   const [ex,ey]=xy(terra),[mx,my]=xy(marte);ctx.strokeStyle=css('--accent');ctx.setLineDash([5,5]);ctx.beginPath();ctx.moveTo(ex,ey);ctx.lineTo(mx,my);ctx.stroke();ctx.setLineDash([]);
   [[sol,'Sol','--mark-bg'],[terra,'Terra','--accent'],[marte,'Marte','--accent2']].forEach(([q,n,c])=>{const [x,y]=xy(q);ctx.fillStyle=css(c);ctx.strokeStyle=css('--sim-text');ctx.beginPath();ctx.arc(x,y,n==='Sol'?10:7,0,7);ctx.fill();ctx.stroke();ctx.fillStyle=css('--sim-text');ctx.textAlign=x>w-85?'right':'left';ctx.textBaseline=n==='Terra'?'top':'bottom';ctx.fillText(n,x+(x>w-85?-12:12),y+(n==='Terra'?12:-9));});
  }
  const g=fit(plot),c=g.ctx;if(g.w>10){
   const fs=g.w>420?24:16,L=fs*2.5,R=32,T=fs*2,B=fs*2.7,X=i=>L+(g.w-L-R)*i/100,Y=a=>T+(g.h-T-B)*(80-a)/160;c.font=`700 ${fs}px ${css('--font-body')}`;
   c.strokeStyle=css('--sim-grid');c.fillStyle=css('--sim-text');c.lineWidth=1;
   [-60,0,60].forEach(a=>{c.beginPath();c.moveTo(L,Y(a));c.lineTo(g.w-R,Y(a));c.stroke();c.textAlign='right';c.textBaseline='middle';c.fillText(a+'°',L-5,Y(a));});
   [0,50,100].forEach(i=>{c.textAlign='center';c.textBaseline='top';c.fillText(i,X(i),g.h-B+7);});
   c.strokeStyle=css('--sim-text');c.lineWidth=2;c.beginPath();c.moveTo(L,T);c.lineTo(L,g.h-B);c.lineTo(g.w-R,g.h-B);c.stroke();c.textAlign='left';c.textBaseline='top';c.fillText('Longitude aparente',L,3);c.textAlign='right';c.textBaseline='bottom';c.fillText('Etapa',g.w-8,g.h-2);
   c.strokeStyle=css('--accent');c.lineWidth=3;c.beginPath();for(let i=0;i<=100;i++){i?c.lineTo(X(i),Y(ang(i))):c.moveTo(X(i),Y(ang(i)));}c.stroke();c.fillStyle=css('--accent2');c.beginPath();c.arc(X(etapa),Y(ang(etapa)),7,0,7);c.fill();
  }
 }
 root.querySelectorAll('[data-origem]').forEach(b=>b.onclick=()=>{origem=b.dataset.origem;root.querySelectorAll('[data-origem]').forEach(x=>{const ativo=x===b;x.classList.toggle('primary',ativo);x.setAttribute('aria-pressed',ativo);});draw();});
 input.oninput=draw;window.addEventListener('resize',draw);document.addEventListener('slidechange',()=>requestAnimationFrame(draw));if(document.fonts)document.fonts.ready.then(draw);draw();
});})();
