/* Céu visto da Terra: .ceu-marte[data-ceu-marte], [data-ceu-canvas],
   modos habitual/completo, botões play/passo/reset, range [data-ceu-tempo],
   [data-ceu-contador] e [data-ceu-leitura].
   Modelo geométrico didático: órbitas circulares com raios 1 e 1,5,
   períodos 1 e 2, inclinação 3° e nodo 45° (parâmetros sem escala real).
   A direção Terra->Marte é projetada em longitude/latitude equiretangulares.
   Estrelas ilustrativas ficam fixas no mapa; a rotação diária é retirada.
   Leste fica à esquerda por convenção do mapa. Não é uma efeméride. */
(function(){document.querySelectorAll('[data-ceu-marte]').forEach(root=>{
 const $=n=>root.querySelector('[data-ceu-'+n+']'),canvas=$('canvas'),input=$('tempo'),play=$('play');
 const css=n=>getComputedStyle(root).getPropertyValue(n).trim();
 const rad=Math.PI/180;let modo='habitual',registro=0,rodando=false,raf=null,ultimo=null,acumulado=0;
 const limite=()=>modo==='habitual'?13:60;
 function direcao(r){
  const t=(20+r-50)/100,ae=2*Math.PI*t,am=Math.PI*t,nodo=45*rad,inc=3*rad,u=am-nodo;
  const mx=1.5*(Math.cos(nodo)*Math.cos(u)-Math.sin(nodo)*Math.sin(u)*Math.cos(inc));
  const my=1.5*(Math.sin(nodo)*Math.cos(u)+Math.cos(nodo)*Math.sin(u)*Math.cos(inc));
  const mz=1.5*Math.sin(u)*Math.sin(inc),x=mx-Math.cos(ae),y=my-Math.sin(ae);
  return {lon:Math.atan2(y,x)/rad,lat:Math.atan2(mz,Math.hypot(x,y))/rad};
 }
 function sentido(r){const delta=direcao(r+.01).lon-direcao(r-.01).lon;return Math.abs(delta)<.001?'estacionario':delta>0?'direto':'retrogrado';}
 function parar(){rodando=false;ultimo=null;acumulado=0;if(raf!==null)cancelAnimationFrame(raf);raf=null;play.textContent=registro>=limite()?'▶ Repetir':registro>0?'▶ Continuar':'▶ Iniciar';}
 function draw(){
  const p=direcao(registro),fase=sentido(registro);input.max=limite();input.value=registro;
  root.dataset.registro=registro;root.dataset.longitude=p.lon;root.dataset.latitude=p.lat;root.dataset.sentido=fase;root.dataset.modo=modo;
  $('contador').textContent='Registro '+(registro+1)+' de '+(limite()+1);
  $('leitura').textContent=fase==='direto'?'Avanço habitual: Marte se desloca para leste entre as estrelas.':fase==='retrogrado'?'Recuo aparente: Marte se desloca para oeste entre as estrelas.':'Quase estacionário: o deslocamento para leste/oeste muda de sentido.';
  const r=canvas.getBoundingClientRect(),d=devicePixelRatio||1;canvas.width=Math.max(1,Math.round(r.width*d));canvas.height=Math.max(1,Math.round(r.height*d));
  const c=canvas.getContext('2d');c.setTransform(d,0,0,d,0,0);if(r.width<10)return;
  const w=r.width,h=r.height,fs=w>600?24:16,L=fs*1.5,R=fs*1.5,T=fs*2,B=fs*1.6;
  const X=lon=>L+(w-L-R)*(20-lon)/40,Y=lat=>T+(h-T-B)*(3-lat)/15;
  c.fillStyle=css('--ceu-fundo');c.fillRect(0,0,w,h);c.font=`700 ${fs}px ${css('--font-body')}`;
  // Campo fixo e determinístico de estrelas ilustrativas, idêntico nos dois modos.
  for(let k=0;k<55;k++){
   const x=14+((k*137+53)%(Math.max(1,Math.floor(w)-28))),y=T+((k*71+17)%(Math.max(1,Math.floor(h-T-B))));
   c.fillStyle=css('--ceu-estrelas');c.globalAlpha=k%3===0?.85:.45;c.beginPath();c.arc(x,y,k%7===0?2.5:1.3,0,7);c.fill();
  }c.globalAlpha=1;
  c.fillStyle=css('--ceu-estrelas');c.textBaseline='top';c.textAlign='left';c.fillText('← Leste',14,10);c.textAlign='right';c.fillText('Oeste →',w-14,10);
  // Duas referências nomeadas facilitam a comparação entre noites.
  [[14,-10,'A'],[-11,0,'B']].forEach(([lon,lat,n])=>{const x=X(lon),y=Y(lat);c.beginPath();c.moveTo(x-5,y);c.lineTo(x+5,y);c.moveTo(x,y-5);c.lineTo(x,y+5);c.strokeStyle=css('--ceu-estrelas');c.lineWidth=2;c.stroke();c.textAlign='left';c.textBaseline='middle';c.fillText(n,x+9,y);});
  // Só as posições passadas aparecem; nunca se desenha a órbita física no céu.
  c.strokeStyle=css('--ceu-rastro');c.lineWidth=2;c.beginPath();for(let k=0;k<=registro*4;k++){const q=direcao(k/4);k?c.lineTo(X(q.lon),Y(q.lat)):c.moveTo(X(q.lon),Y(q.lat));}c.stroke();
  const intervalo=modo==='habitual'?4:15;
  for(let k=0;k<=registro;k++){
   const q=direcao(k),x=X(q.lon),y=Y(q.lat);c.fillStyle=css('--ceu-rastro');c.beginPath();c.arc(x,y,k%intervalo===0?4:2,0,7);c.fill();
   if(k%intervalo===0&&k<registro-2){c.textAlign='center';c.textBaseline='top';c.fillText(String(k+1),x,y+7);}
  }
  const x=X(p.lon),y=Y(p.lat);c.fillStyle=css('--accent2');c.strokeStyle=css('--ceu-estrelas');c.lineWidth=2;c.beginPath();c.arc(x,y,8,0,7);c.fill();c.stroke();
  c.fillStyle=css('--ceu-estrelas');c.textAlign=x>w-100?'right':'left';c.textBaseline='bottom';c.fillText('Marte',x+(x>w-100?-12:12),y-10);
  c.textAlign='left';c.textBaseline='bottom';c.font=`600 ${fs*.85}px ${css('--font-body')}`;c.fillText('A e B: estrelas de referência ilustrativas',14,h-8);
  canvas.setAttribute('aria-label',`Céu visto da Terra, estrelas alinhadas. Registro ${registro+1}; ${$('leitura').textContent} Leste à esquerda. Rastro das posições anteriores.`);
 }
 function frame(ts){if(!rodando)return;if(ultimo!==null)acumulado+=ts-ultimo;ultimo=ts;
  while(acumulado>=220&&registro<limite()){registro++;acumulado-=220;}
  draw();if(registro>=limite()){parar();return;}raf=requestAnimationFrame(frame);
 }
 root.querySelectorAll('[data-ceu-modo]').forEach(b=>b.onclick=()=>{parar();modo=b.dataset.ceuModo;registro=0;root.querySelectorAll('[data-ceu-modo]').forEach(q=>{q.classList.toggle('primary',q===b);q.setAttribute('aria-pressed',q===b);});draw();parar();});
 play.onclick=()=>{if(rodando){parar();return;}if(registro>=limite())registro=0;rodando=true;ultimo=null;play.textContent='❚❚ Pausar';raf=requestAnimationFrame(frame);};
 $('passo').onclick=()=>{parar();registro=Math.min(limite(),registro+1);draw();parar();};$('reset').onclick=()=>{parar();registro=0;draw();parar();};input.oninput=()=>{parar();registro=+input.value;draw();parar();};
 window.addEventListener('resize',draw);document.addEventListener('slidechange',()=>{if(!root.closest('.slide').classList.contains('active'))parar();requestAnimationFrame(draw);});document.addEventListener('visibilitychange',()=>{if(document.hidden)parar();});
 if(document.fonts)document.fonts.ready.then(draw);draw();
});})();
