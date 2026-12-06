/* =====================================================================
   viagem.js — viagem em dois trechos com uma parada no meio
   Mostra o carro na estrada, relógio, odômetro e o gráfico s × t.
   No fim, compara a velocidade média (Δs/Δt) com a média das velocidades.
   Na página: canvas#vg-estrada, canvas#vg-grafico, inputs #vg-v1, #vg-v2,
   #vg-parada, outputs #vg-o1, #vg-o2, #vg-op, botões #vg-play, #vg-zerar,
   e #vg-relogio, #vg-odometro, #vg-resultado.
   ===================================================================== */
(function(){
  const E=document.getElementById('vg-estrada'), G=document.getElementById('vg-grafico'); if(!E) return;
  const $=id=>document.getElementById(id);
  const D1=60, D2=40, DT=D1+D2, DUR=7;                 // km, km, km, s de animação
  let v1,v2,par,T,t=0,run=false,last=null,CE={},CG={};
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const fmt=(n,c=1)=>n.toLocaleString('pt-BR',{minimumFractionDigits:c,maximumFractionDigits:c});
  function fit(c){const r=c.getBoundingClientRect(),d=window.devicePixelRatio||1;c.width=Math.max(1,Math.round(r.width*d));c.height=Math.max(1,Math.round(r.height*d));const x=c.getContext('2d');x.setTransform(d,0,0,d,0,0);return{ctx:x,w:r.width,h:r.height};}
  function ler(){ v1=+$('vg-v1').value; v2=+$('vg-v2').value; par=+$('vg-parada').value/60;
    $('vg-o1').textContent=v1+' km/h'; $('vg-o2').textContent=v2+' km/h'; $('vg-op').textContent=Math.round(par*60)+' min';
    T=D1/v1+par+D2/v2; }
  function pos(tt){ const t1=D1/v1; if(tt<=t1) return v1*tt; if(tt<=t1+par) return D1; return Math.min(DT,D1+v2*(tt-t1-par)); }
  function vel(tt){ const t1=D1/v1; if(tt<t1) return v1; if(tt<t1+par) return 0; return tt<T?v2:0; }
  function relogio(h){ const m=Math.round(h*60); return Math.floor(m/60)+'h'+String(m%60).padStart(2,'0'); }
  function zerar(){ ler(); t=0; run=false; last=null; $('vg-play').textContent='▶ Viajar'; $('vg-resultado').innerHTML='Aperte ▶ para fazer a viagem.'; draw(); }
  function passo(ts){ if(!run) return; if(last===null) last=ts; t=Math.min(T,t+(ts-last)/1000*T/DUR); last=ts;
    if(t>=T){ run=false; $('vg-play').textContent='▶ De novo'; fim(); } draw(); if(run) requestAnimationFrame(passo); }
  function fim(){ const vm=DT/T, ma=(v1+v2)/2;
    tex($('vg-resultado'), `v_m = \\dfrac{${DT}\\ \\text{km}}{${fmt(T,2).replace(',','{,}')}\\ \\text{h}} \\approx ${fmt(vm).replace(',','{,}')}\\ \\text{km/h} \\quad\\text{(média das velocidades: } ${fmt(ma).replace(',','{,}')}\\text{)}`,
      `vm = ${fmt(vm)} km/h (média das velocidades: ${fmt(ma)})`); }
  function draw(){
    // estrada
    let {ctx,w,h}=CE; if(ctx){
      ctx.clearRect(0,0,w,h); const L=Math.max(44,w*.05), X=s=>L+(w-2*L)*s/DT, y=h*.42;
      ctx.fillStyle='#555'; ctx.fillRect(L-10,y-16,w-2*L+20,32);
      ctx.strokeStyle='#fff'; ctx.lineWidth=2; ctx.setLineDash([12,10]); ctx.beginPath(); ctx.moveTo(L,y); ctx.lineTo(w-L,y); ctx.stroke(); ctx.setLineDash([]);
      const fs=Math.max(12,Math.min(16,w/60)); ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.fillStyle='#111';
      [[0,'saída'],[D1,'parada'],[DT,'chegada']].forEach(([s,l])=>{ctx.fillText(l,X(s),y+22+fs); ctx.fillText(s+' km',X(s),y+24+fs*2.1);});
      ctx.fillStyle='#ff7a1a'; ctx.beginPath(); ctx.arc(X(D1),y-26,7,0,7); ctx.fill();
      const cx=X(pos(t)); ctx.fillStyle=css('--sim-car'); ctx.strokeStyle='#111'; ctx.lineWidth=3;
      ctx.beginPath(); ctx.roundRect?ctx.roundRect(cx-22,y-14,44,22,6):ctx.rect(cx-22,y-14,44,22); ctx.fill(); ctx.stroke();
      ctx.fillStyle='#fff'; [cx-12,cx+12].forEach(x=>{ctx.beginPath();ctx.arc(x,y+9,6,0,7);ctx.fill();ctx.stroke();});
    }
    // gráfico s × t
    ({ctx,w,h}=CG); if(ctx){
      ctx.clearRect(0,0,w,h); const fs=Math.max(11,Math.min(15,w/40)), L=fs*3.4, R=14, Tp=fs*1.4, B=fs*2.6, pw=w-L-R, ph=h-Tp-B;
      const TM=Math.max(2.5,Math.ceil(T*2)/2), X=x=>L+pw*x/TM, Y=s=>Tp+ph*(1-s/DT);
      ctx.font=`600 ${fs}px ${css('--font-body')}`; ctx.strokeStyle=css('--sim-grid'); ctx.fillStyle=css('--sim-muted'); ctx.lineWidth=1;
      ctx.textAlign='center'; ctx.textBaseline='top';
      for(let x=0;x<=TM+1e-9;x+=0.5){ctx.beginPath();ctx.moveTo(X(x),Tp);ctx.lineTo(X(x),Tp+ph);ctx.stroke();ctx.fillText(fmt(x),X(x),Tp+ph+5);}
      ctx.textAlign='right'; ctx.textBaseline='middle';
      for(let s=0;s<=DT;s+=20){ctx.beginPath();ctx.moveTo(L,Y(s));ctx.lineTo(L+pw,Y(s));ctx.stroke();ctx.fillText(s,L-6,Y(s));}
      ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.moveTo(L,Tp); ctx.lineTo(L,Tp+ph); ctx.lineTo(L+pw,Tp+ph); ctx.stroke();
      ctx.fillStyle='#111'; ctx.textAlign='right'; ctx.textBaseline='bottom'; ctx.fillText('t (h)',L+pw,Tp+ph+B-2);
      ctx.textAlign='left'; ctx.textBaseline='top'; ctx.fillText('s (km)',L+6,2);
      ctx.strokeStyle=css('--sim-line'); ctx.lineWidth=4; ctx.beginPath(); const n=80;
      for(let i=0;i<=n;i++){ const tt=t*i/n; i?ctx.lineTo(X(tt),Y(pos(tt))):ctx.moveTo(X(tt),Y(pos(tt))); } ctx.stroke();
      if(t>=T){ ctx.strokeStyle='#ff4f3a'; ctx.setLineDash([8,6]); ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(X(0),Y(0)); ctx.lineTo(X(T),Y(DT)); ctx.stroke(); ctx.setLineDash([]); }
      ctx.fillStyle=css('--sim-car'); ctx.beginPath(); ctx.arc(X(t),Y(pos(t)),6,0,7); ctx.fill();
    }
    $('vg-relogio').textContent=relogio(t); $('vg-odometro').textContent=fmt(pos(t))+' km'; $('vg-velocimetro').textContent=Math.round(vel(t))+' km/h';
  }
  $('vg-play').onclick=()=>{ if(run){run=false;$('vg-play').textContent='▶ Continuar';return;} if(t>=T) zerar(); run=true; last=null; $('vg-play').textContent='❚❚ Pausar'; requestAnimationFrame(passo); };
  $('vg-zerar').onclick=zerar; ['vg-v1','vg-v2','vg-parada'].forEach(id=>$(id).oninput=zerar);
  function resize(){CE=fit(E);CG=fit(G);draw();}
  window.addEventListener('resize',resize); document.addEventListener('slidechange',()=>requestAnimationFrame(resize));
  if(document.fonts) document.fonts.ready.then(resize);
  zerar(); resize();
})();
