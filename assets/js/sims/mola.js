/* =====================================================================
   mola.js — massa pendurada numa mola: peso, força elástica e lei de Hooke
   Escolha a massa, a mola (constante k) e o lugar (Terra, Lua, Marte).
   A mola estica até a força elástica igualar o peso: k·x = m·g.
   Cada equilíbrio vira um ponto no gráfico força × deformação.
   Na página: [data-mola] contendo canvas [data-m-cena], canvas [data-m-graf],
   range [data-m-massa], saída [data-m-o-massa], botões [data-m-k="10|25|50"],
   [data-m-g="10|1.6|3.7"], [data-m-limpa] e um elemento [data-m-leitura].
   Valores de g: Terra ≈ 10 m/s² (escolar), Lua ≈ 1,6 m/s², Marte ≈ 3,7 m/s².
   ===================================================================== */
document.querySelectorAll('[data-mola]').forEach(root=>{
  const q=s=>root.querySelector('[data-m-'+s+']'), cv=q('cena'), gf=q('graf');
  let massa=200,k=25,g=10,lugar='Terra',x=0,vx=0,last=null,pts=[];
  const fmt=(n,c=2)=>(Math.abs(n)<.005?0:n).toLocaleString('pt-BR',{maximumFractionDigits:c});
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const alvo=()=>massa/1000*g/k;
  function fit(c){ const r=c.getBoundingClientRect(),d=window.devicePixelRatio||1; c.width=Math.max(1,Math.round(r.width*d)); c.height=Math.max(1,Math.round(r.height*d)); const ctx=c.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); return [ctx,r.width,r.height]; }
  function draw(){
    let [ctx,w,h]=fit(cv); ctx.clearRect(0,0,w,h);
    const top=18, cm=(h-top-70)/45, cx=w*.42, L0=8*cm, Lx=L0+x*100*cm;
    ctx.fillStyle='#555'; ctx.fillRect(cx-60,top-10,120,10);
    ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(cx,top);
    const n=14, amp=12; for(let i=1;i<=n;i++){ ctx.lineTo(cx+(i%2?amp:-amp),top+Lx*i/(n+1)); } ctx.lineTo(cx,top+Lx); ctx.stroke();
    const lado=Math.max(26,Math.min(56,16+massa/12)), by=top+Lx;
    if(massa>0){ ctx.fillStyle='#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.fillRect(cx-lado/2,by,lado,lado); ctx.strokeRect(cx-lado/2,by,lado,lado);
      ctx.fillStyle='#111'; ctx.font=`800 ${Math.max(11,lado*.28)}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillText(massa+' g',cx,by+lado/2); }
    const rx=w*.72; ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.moveTo(rx,top+L0); ctx.lineTo(rx,top+L0+40*cm); ctx.stroke();
    ctx.font=`600 ${Math.max(10,w/34)}px ${css('--font-body')}`; ctx.fillStyle='#111'; ctx.textAlign='left'; ctx.textBaseline='middle';
    for(let c=0;c<=40;c+=5){ const y=top+L0+c*cm; ctx.beginPath(); ctx.moveTo(rx,y); ctx.lineTo(rx+(c%10?7:12),y); ctx.stroke(); if(c%10===0) ctx.fillText(c+' cm',rx+15,y); }
    ctx.strokeStyle='#2d5bff'; ctx.setLineDash([5,4]); ctx.beginPath(); ctx.moveTo(cx+lado/2+4,by); ctx.lineTo(rx,by); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle='#111'; ctx.textAlign='left'; ctx.fillText(lugar+': g = '+fmt(g,1)+' m/s²',8,h-14);
    const P=massa/1000*g, Fe=k*x, E=Math.min(28*cm, 60)/Math.max(1,5*g/10);
    if(massa>0){ const s=Math.max(1.5,cm*3.2);
      [[by+lado/2,by+lado/2+P*s,'P'],[by,by-Fe*s,'Fel']].forEach(([y0,y1,t],i)=>{ if(Math.abs(y1-y0)<3) return; const xx=cx+(i?-lado/2-16:lado/2+16), sg=Math.sign(y1-y0);
        ctx.strokeStyle='#111'; ctx.fillStyle='#111'; ctx.lineWidth=4; ctx.beginPath(); ctx.moveTo(xx,y0); ctx.lineTo(xx,y1-sg*8); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(xx,y1); ctx.lineTo(xx-7,y1-sg*12); ctx.lineTo(xx+7,y1-sg*12); ctx.fill(); ctx.font=`800 ${Math.max(13,w/26)}px ${css('--font-body')}`; ctx.textAlign=i?'right':'left'; ctx.fillText(t,xx+(i?-6:6),(y0+y1)/2); }); }
    { const _v=`<span>m = ${fmt(massa/1000,3)} kg</span><span><strong>P = m·g = ${fmt(P)} N</strong></span><span>k = ${k} N/m</span><span style="color:#2d5bff">x = ${fmt(x*100,1)} cm</span><span><strong>F<sub>el</sub> = k·x = ${fmt(Fe)} N</strong></span>`; const _n=performance.now(); if(_v!==root._lv && (_n-(root._lt||0)>250 || !root._lv)){ root._lv=_v; root._lt=_n; q('leitura').innerHTML=_v; } }
    graf();
  }
  function graf(){ if(!gf) return; let [ctx,w,h]=fit(gf); ctx.clearRect(0,0,w,h); const L=30,B=22,T=24, xm=.5, fm=5, X=v=>L+(w-L-8)*v/xm, Y=f=>h-B-(h-B-T)*f/fm;
    ctx.font=`700 ${Math.max(11,Math.min(15,w/30))}px ${css('--font-body')}`; ctx.fillStyle='#111'; ctx.textAlign='left'; ctx.textBaseline='top'; ctx.fillText('força (N) × deformação (cm)',L,2); ctx.font=`600 ${Math.max(10,Math.min(13,w/40))}px ${css('--font-body')}`;
    ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.moveTo(L,T); ctx.lineTo(L,h-B); ctx.lineTo(w-4,h-B); ctx.stroke();
    ctx.fillStyle=css('--sim-muted'); ctx.textAlign='center'; for(let c=0;c<=50;c+=10) ctx.fillText(c,X(c/100),h-B+3);
    ctx.textAlign='right'; ctx.textBaseline='middle'; for(let f=0;f<=5;f++) ctx.fillText(f,L-4,Y(f));
    const cor={10:'#11a36a',25:'#2d5bff',50:'#ff4f3a'}; pts.forEach(p=>{ if(p[0]>xm||p[1]>fm) return; ctx.fillStyle=cor[p[2]]; ctx.beginPath(); ctx.arc(X(p[0]),Y(p[1]),5,0,7); ctx.fill(); }); }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.04,(ts-last)/1000); last=ts; const xa=alvo();
    for(let i=0;i<6;i++){ const a=(-(x-xa)*60-vx*9); vx+=a*dt/6; x+=vx*dt/6; }
    if(Math.abs(x-xa)<.0005&&Math.abs(vx)<.002){ x=xa; vx=0; } draw(); requestAnimationFrame(loop); }
  function marca(){ const xa=alvo(); if(massa>0) { pts=pts.filter(p=>!(p[2]===k&&Math.abs(p[0]-xa)<1e-9)); pts.push([xa,k*xa,k]); } }
  q('massa').oninput=()=>{ massa=+q('massa').value; q('o-massa').textContent=massa+' g'; marca(); };
  root.querySelectorAll('[data-m-k]').forEach(b=>b.onclick=()=>{ k=+b.dataset.mK; root.querySelectorAll('[data-m-k]').forEach(z=>z.classList.toggle('primary',z===b)); marca(); });
  root.querySelectorAll('[data-m-g]').forEach(b=>b.onclick=()=>{ g=+b.dataset.mG; lugar=b.textContent; root.querySelectorAll('[data-m-g]').forEach(z=>z.classList.toggle('primary',z===b)); marca(); });
  if(q('limpa')) q('limpa').onclick=()=>{ pts=[]; };
  x=alvo(); marca(); requestAnimationFrame(loop);
});
