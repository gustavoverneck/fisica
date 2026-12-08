/* =====================================================================
   kepler.js — órbita elíptica com áreas varridas em tempos iguais (2ª lei)
   O Sol fica num foco. Ajuste a excentricidade e. O planeta se move de
   acordo com a equação de Kepler (M = E − e·sen E); a cada 1/12 do período
   o setor varrido é pintado, com cores alternadas: todos têm a mesma área.
   Na página: [data-kepler] com canvas [data-k2-cena], range [data-k2-e],
   saída [data-k2-o-e], botões [data-k2-areas], [data-k2-reset] e
   [data-k2-leitura]. Um período dura 12 s na tela.
   ===================================================================== */
document.querySelectorAll('[data-kepler]').forEach(root=>{
  const q=s=>root.querySelector('[data-k2-'+s+']'), cv=q('cena'), TT=12, N=12;
  let e=.5,t=0,last=null,areas=true;
  const fmt=(n,c=2)=>n.toLocaleString('pt-BR',{maximumFractionDigits:c});
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  function pos(tt){ const M=2*Math.PI*((tt/TT)%1); let E=M; for(let i=0;i<30;i++) E=E-(E-e*Math.sin(E)-M)/(1-e*Math.cos(E)); const b=Math.sqrt(1-e*e); return [Math.cos(E)-e, b*Math.sin(E)]; }
  function draw(){ const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width,h=r.height; ctx.clearRect(0,0,w,h);
    const b=Math.sqrt(1-e*e), k=Math.min((w-40)/2,(h-40)/(2*b))*.95, cx=w/2+e*k, cy=h/2, X=x=>cx+x*k, Y=y=>cy-y*k;
    if(areas){ const cores=['rgba(255,210,63,.75)','rgba(45,91,255,.35)']; const kk=Math.floor(t/TT*N);
      for(let i=0;i<Math.min(kk,N);i++){ ctx.fillStyle=cores[i%2]; ctx.beginPath(); ctx.moveTo(X(0),Y(0)); for(let j=0;j<=30;j++){ const p=pos((i+j/30)*TT/N); ctx.lineTo(X(p[0]),Y(p[1])); } ctx.closePath(); ctx.fill(); } }
    ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); for(let j=0;j<=200;j++){ const p=pos(j/200*TT); j?ctx.lineTo(X(p[0]),Y(p[1])):ctx.moveTo(X(p[0]),Y(p[1])); } ctx.closePath(); ctx.stroke();
    ctx.fillStyle='#ccc'; ctx.beginPath(); ctx.arc(X(-2*e),Y(0),4,0,7); ctx.fill();
    ctx.fillStyle='#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(X(0),Y(0),Math.max(10,k*.08),0,7); ctx.fill(); ctx.stroke();
    const p=pos(t), p2=pos(t+.01), vx=(p2[0]-p[0])/.01, vy=(p2[1]-p[1])/.01, vv=Math.hypot(vx,vy);
    ctx.strokeStyle='#ff4f3a'; ctx.fillStyle='#ff4f3a'; ctx.lineWidth=3; const L=vv*k*.9; const ang=Math.atan2(-vy,vx);
    ctx.beginPath(); ctx.moveTo(X(p[0]),Y(p[1])); ctx.lineTo(X(p[0])+Math.cos(ang)*L,Y(p[1])+Math.sin(ang)*L); ctx.stroke();
    ctx.fillStyle='#2d5bff'; ctx.strokeStyle='#111'; ctx.beginPath(); ctx.arc(X(p[0]),Y(p[1]),9,0,7); ctx.fill(); ctx.stroke();
    ctx.fillStyle='#111'; ctx.font=`700 ${Math.max(11,w/70)}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.fillText('Sol (foco)',X(0),Y(0)+k*.08+18);
    const dist=Math.hypot(p[0],p[1]);
    { const _v=`<span>e = ${fmt(e)}</span><span>distância ao Sol: ${fmt(dist)} a</span><span style="color:#ff4f3a">velocidade: ${fmt(vv/(2*Math.PI/TT))} × a média</span><span>periélio ÷ afélio = ${fmt((1-e)/(1+e))}</span>`; const _n=performance.now(); if(_v!==root._lv && (_n-(root._lt||0)>250 || !root._lv)){ root._lv=_v; root._lt=_n; q('leitura').innerHTML=_v; } } }
  function loop(ts){ if(last===null) last=ts; t+=Math.min(.05,(ts-last)/1000); last=ts; if(t>=TT) t=0; draw(); requestAnimationFrame(loop); }
  q('e').oninput=()=>{ e=+q('e').value; q('o-e').textContent=String(e).replace('.',','); t=0; };
  q('areas').onclick=()=>{ areas=!areas; q('areas').classList.toggle('primary',areas); };
  q('reset').onclick=()=>{ t=0; };
  q('areas').classList.add('primary'); requestAnimationFrame(loop);
});
