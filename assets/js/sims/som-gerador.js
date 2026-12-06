/* Gerador local: [data-som], ranges [data-som-f/a/d], outputs [data-som-o-f/a/d],
   canvas [data-som-grafico], [data-som-status], botões [data-timbre/ouvir/som-parar].
   Web Audio só inicia por clique. Harmônicos normalizados para a mesma energia
   média do sinal puro no modelo; amplitude relativa, sem calibração acústica. */
(function(){document.querySelectorAll('[data-som]').forEach(root=>{
 const $=s=>root.querySelector(s),f=$('[data-som-f]'),a=$('[data-som-a]'),d=$('[data-som-d]'),canvas=$('[data-som-grafico]'),status=$('[data-som-status]');
 const css=n=>getComputedStyle(root).getPropertyValue(n).trim(),fmt=n=>n.toLocaleString('pt-BR',{maximumFractionDigits:1});let tipo='puro',audio=null,voz=null,ganho=null,geracao=0,temporizador=null;
 function parar(){geracao++;if(temporizador!==null){clearTimeout(temporizador);temporizador=null;}if(voz){voz.onended=null;try{voz.stop();}catch(e){}voz.disconnect();voz=null;}if(ganho){ganho.disconnect();ganho=null;}root.dataset.tocando='false';status.textContent='Áudio parado. Compare o gráfico e clique em Ouvir.';}
 function coef(){const h=tipo==='puro'?0:1,n=Math.sqrt(1+(h*.45)**2+(h*.2)**2);return[1/n,h*.45/n,h*.2/n];}
 function draw(){
  $('[data-som-o-f]').textContent=f.value+' Hz';$('[data-som-o-a]').textContent=fmt(+a.value/100);$('[data-som-o-d]').textContent=fmt(+d.value)+' s';root.dataset.frequencia=f.value;root.dataset.amplitude=+a.value/100;root.dataset.timbre=tipo;
  const r=canvas.getBoundingClientRect(),dpi=devicePixelRatio||1;canvas.width=Math.max(1,Math.round(r.width*dpi));canvas.height=Math.max(1,Math.round(r.height*dpi));const c=canvas.getContext('2d');c.setTransform(dpi,0,0,dpi,0,0);if(r.width<10)return;
  const fs=r.width>420?24:16,L=fs*2.6,R=16,T=fs*2.7,B=fs*2.5,w=r.width-L-R,h=r.height-T-B,X=t=>L+w*t/.02,Y=p=>T+h*(1.6-p)/3.2;c.font=`700 ${fs}px ${css('--font-body')}`;c.lineWidth=1;c.fillStyle=css('--sim-text');
  [-1,0,1].forEach(p=>{c.strokeStyle=css('--sim-grid');c.beginPath();c.moveTo(L,Y(p));c.lineTo(L+w,Y(p));c.stroke();c.textAlign='right';c.textBaseline='middle';c.fillText(p,L-6,Y(p));});
  [0,5,10,15,20].forEach(ms=>{c.textAlign='center';c.textBaseline='top';c.fillText(ms,X(ms/1000),T+h+6);});
  c.strokeStyle=css('--sim-text');c.lineWidth=2;c.beginPath();c.moveTo(L,T);c.lineTo(L,T+h);c.lineTo(L+w,T+h);c.stroke();c.textAlign='left';c.textBaseline='top';c.fillText('Pressão relativa',L,3);c.textAlign='right';c.textBaseline='bottom';c.fillText('t (ms)',r.width-6,r.height-2);
  const cs=coef();c.strokeStyle=css('--accent');c.lineWidth=3;c.beginPath();for(let i=0;i<=900;i++){const t=i/900*.02,v=+a.value/100*cs.reduce((s,b,k)=>s+b*Math.sin(2*Math.PI*(k+1)*+f.value*t),0);i?c.lineTo(X(t),Y(v)):c.moveTo(X(t),Y(v));}c.stroke();canvas.setAttribute('aria-label',`Pressão relativa por tempo de 0 a 20 ms. Fundamental ${f.value} Hz; amplitude relativa ${fmt(+a.value/100)}; ${tipo}.`);
 }
 [f,a,d].forEach(i=>i.oninput=()=>{parar();draw();});root.querySelectorAll('[data-timbre]').forEach(b=>b.onclick=()=>{parar();tipo=b.dataset.timbre;root.querySelectorAll('[data-timbre]').forEach(x=>{x.classList.toggle('primary',x===b);x.setAttribute('aria-pressed',x===b);});draw();});
 $('[data-ouvir]').onclick=async()=>{parar();const id=geracao;try{
  const API=window.AudioContext||window.webkitAudioContext;if(!API){status.textContent='Áudio indisponível neste navegador. Use o gráfico para comparar.';return;}
  if(!audio)audio=new API();await audio.resume();if(id!==geracao)return;
  voz=audio.createOscillator();ganho=audio.createGain();const cs=coef(),imag=new Float32Array([0,...cs]),real=new Float32Array(4);voz.setPeriodicWave(audio.createPeriodicWave(real,imag,{disableNormalization:true}));voz.frequency.value=+f.value;const inicio=audio.currentTime,dur=+d.value,volume=.04*+a.value/100;
  ganho.gain.setValueAtTime(0,inicio);ganho.gain.linearRampToValueAtTime(volume,inicio+.015);ganho.gain.setValueAtTime(volume,inicio+dur-.02);ganho.gain.linearRampToValueAtTime(0,inicio+dur);voz.connect(ganho);ganho.connect(audio.destination);const atual=voz,saida=ganho;voz.onended=()=>{atual.disconnect();saida.disconnect();if(voz===atual){if(temporizador!==null){clearTimeout(temporizador);temporizador=null;}voz=null;ganho=null;root.dataset.tocando='false';status.textContent='Emissão concluída.';}};voz.start(inicio);voz.stop(inicio+dur+.01);temporizador=setTimeout(()=>{if(voz===atual){parar();status.textContent='Emissão concluída.';}},(dur+.05)*1000);root.dataset.tocando='true';status.textContent='Emitindo '+f.value+' Hz por '+fmt(dur)+' s.';
 }catch(e){parar();status.textContent='Não foi possível iniciar o áudio. O gráfico continua disponível.';}};
 $('[data-som-parar]').onclick=parar;document.addEventListener('slidechange',()=>{if(!root.closest('.slide').classList.contains('active'))parar();requestAnimationFrame(draw);});document.addEventListener('visibilitychange',()=>{if(document.hidden)parar();});window.addEventListener('pagehide',parar);window.addEventListener('resize',draw);if(document.fonts)document.fonts.ready.then(draw);root.dataset.tocando='false';draw();
});})();
