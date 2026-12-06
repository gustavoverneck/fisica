/* Doppler: [data-doppler], canvas [data-doppler-cena], ranges [data-doppler-v/f/t],
   outputs [data-doppler-o-v/o-f/o-t], [data-doppler-leitura] e botões play/passo/reset.
   Ar parado c = 340 m/s. Fonte x = -6 + vf*t; observador parado em x = 0.
   Cada círculo conserva o centro da emissão: x(te), raio c*(t-te).
   Somente o caso colinear subsônico; tempo físico indicado em ms, animação 10x lenta. */
(function(){document.querySelectorAll('[data-doppler]').forEach(root=>{
 const $=s=>root.querySelector(s),iv=$('[data-doppler-v]'),ifreq=$('[data-doppler-f]'),it=$('[data-doppler-t]'),canvas=$('[data-doppler-cena]'),play=$('[data-doppler-play]');
 const css=n=>getComputedStyle(root).getPropertyValue(n).trim(),fmt=n=>n.toLocaleString('pt-BR',{maximumFractionDigits:1});const c=340,fim=.4;let t=.1,rodando=false,raf=null,ultimo=null;
 function parar(){rodando=false;ultimo=null;if(raf!==null)cancelAnimationFrame(raf);raf=null;play.textContent=t>=fim?'▶ Repetir':t>0?'▶ Continuar':'▶ Iniciar';}
 function draw(){
  if(!rodando)play.textContent=t>=fim?'▶ Repetir':t>0?'▶ Continuar':'▶ Iniciar';
  const vf=+iv.value,f=+ifreq.value,x=-6+vf*t,passagem=Math.abs(x)<1e-7&&vf>0,chegou=t>=6/c,aproxima=vf>0&&x<0,fo=passagem?null:f*c/(c+(aproxima?-vf:vf));
  root.dataset.fonteX=x;root.dataset.tempo=t;root.dataset.recebida=chegou&&fo!==null?fo:'';root.dataset.estado=!chegou?'sem chegada':passagem?'passagem':vf===0?'fonte parada':aproxima?'aproximação':'afastamento';
  $('[data-doppler-o-v]').textContent=fmt(vf)+' m/s';$('[data-doppler-o-f]').textContent=f+' Hz';$('[data-doppler-o-t]').textContent=fmt(t*1000)+' ms';it.value=Math.round(t*1000);
  $('[data-doppler-leitura]').textContent=!chegou?'As primeiras frentes ainda não chegaram ao observador.':passagem?'Passagem ideal pela marca O; compare os instantes antes e depois.':(vf===0?'Fonte parada':aproxima?'Aproximação':'Afastamento')+': fonte emite '+f+' Hz; observador recebe '+fmt(fo)+' Hz.';
  const r=canvas.getBoundingClientRect(),d=devicePixelRatio||1;canvas.width=Math.max(1,Math.round(r.width*d));canvas.height=Math.max(1,Math.round(r.height*d));const ctx=canvas.getContext('2d');ctx.setTransform(d,0,0,d,0,0);if(r.width<10)return;
  const fs=r.width>600?24:16,min=-8,max=Math.max(10,-6+vf*fim+2),esc=(r.width-80)/(max-min),X=m=>40+(m-min)*esc,y=r.height*.46;
  ctx.font=`700 ${fs}px ${css('--font-body')}`;
  // Recorta as frentes à janela. Raios e eixos têm a mesma escala espacial.
  ctx.save();ctx.beginPath();ctx.rect(4,4,r.width-8,r.height-8);ctx.clip();ctx.strokeStyle=css('--accent');ctx.lineWidth=1.5;
  for(let k=0;k<=Math.floor(t*f+1e-9);k++){const te=k/f,centro=-6+vf*te,raio=Math.max(0,c*(t-te)*esc);if(raio>r.width*2)continue;ctx.beginPath();ctx.arc(X(centro),y,raio,0,Math.PI*2);ctx.stroke();}
  ctx.restore();ctx.strokeStyle=css('--sim-text');ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(20,y);ctx.lineTo(r.width-20,y);ctx.stroke();
  ctx.fillStyle=css('--sim-text');ctx.textAlign='center';ctx.textBaseline='top';ctx.fillText('O',X(0),y+20);ctx.beginPath();ctx.arc(X(0),y,5,0,7);ctx.fill();
  ctx.fillStyle=css('--accent2');ctx.strokeStyle=css('--sim-text');ctx.beginPath();ctx.roundRect(X(x)-14,y-15,28,12,3);ctx.fill();ctx.stroke();
  ctx.textAlign=X(x)>r.width-90?'right':'left';ctx.textBaseline='bottom';ctx.fillStyle=css('--sim-text');ctx.fillText('Fonte',X(x),y-20);
  ctx.fillStyle=css('--sim-text');ctx.textAlign='left';ctx.textBaseline='top';ctx.fillText('c = 340 m/s',14,10);ctx.fillText('Frentes: mesma fase',14,r.height-fs-14);canvas.setAttribute('aria-label',`Frentes de onda no ar parado. Fonte em x = ${fmt(x)} m, observador em x = 0 m. Tempo ${fmt(t*1000)} ms. ${root.dataset.estado}.`);
 }
 function frame(ts){if(!rodando)return;if(ultimo!==null)t=Math.min(fim,t+(ts-ultimo)/10000);ultimo=ts;draw();if(t>=fim){parar();return;}raf=requestAnimationFrame(frame);}
 play.onclick=()=>{if(rodando){parar();return;}if(t>=fim)t=0;rodando=true;ultimo=null;play.textContent='❚❚ Pausar';raf=requestAnimationFrame(frame);};
 $('[data-doppler-reset]').onclick=()=>{parar();t=0;draw();};$('[data-doppler-passo]').onclick=()=>{parar();t=Math.min(fim,t+.02);draw();};
 [iv,ifreq].forEach(i=>i.oninput=()=>{parar();t=0;draw();});it.oninput=()=>{parar();t=+it.value/1000;draw();};
 document.addEventListener('slidechange',()=>{if(!root.closest('.slide').classList.contains('active'))parar();requestAnimationFrame(draw);});document.addEventListener('visibilitychange',()=>{if(document.hidden)parar();});window.addEventListener('resize',draw);if(document.fonts)document.fonts.ready.then(draw);draw();
});})();
