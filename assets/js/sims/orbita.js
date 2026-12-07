/* =====================================================================
   orbita.js — satélite em órbita circular: altitude, velocidade e período
   v = √(GM/r), T = 2πr/v, com GM = 3,986×10¹⁴ m³/s² e R = 6 371 km.
   Desenho em escala (a Terra encolhe quando a órbita é grande).
   Botões prontos: Estação espacial (≈ 400 km), GPS (≈ 20 200 km) e
   geoestacionário (≈ 35 786 km). Animação acelerada: 1 volta ≈ 6 s.
   Na página: [data-orbita] com canvas [data-or-cena], range [data-or-h]
   (escala logarítmica, valor 0–100), saída [data-or-o-h], botões
   [data-or-pre="400|20200|35786"] e [data-or-leitura].
   ===================================================================== */
document.querySelectorAll('[data-orbita]').forEach(root=>{
  const q=s=>root.querySelector('[data-or-'+s+']'), cv=q('cena'), GM=3.986e14, R=6.371e6, HMIN=200e3, HMAX=40000e3;
  let h=400e3, fase=0, last=null;
  const fmt=(n,c=1)=>n.toLocaleString('pt-BR',{maximumFractionDigits:c});
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const deSlider=s=>HMIN*Math.pow(HMAX/HMIN,s/100), paraSlider=x=>100*Math.log(x/HMIN)/Math.log(HMAX/HMIN);
  function per(){ const r=R+h, v=Math.sqrt(GM/r); return [v,2*Math.PI*r/v]; }
  function tempo(s){ return s<5400?fmt(s/60,0)+' min':Math.floor(s/3600)+' h '+String(Math.round(s%3600/60)).padStart(2,'0')+' min'; }
  function draw(){ const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width,hh=r.height; ctx.clearRect(0,0,w,hh);
    ctx.fillStyle='#1b1f3b'; ctx.fillRect(0,0,w,hh);
    const ro=R+h, k=Math.min(w,hh)*.44/ro, cx=w/2, cy=hh/2;
    ctx.strokeStyle='rgba(255,255,255,.5)'; ctx.setLineDash([6,6]); ctx.lineWidth=2; ctx.beginPath(); ctx.arc(cx,cy,ro*k,0,7); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle='#2d5bff'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(cx,cy,Math.max(3,R*k),0,7); ctx.fill(); ctx.stroke();
    const x=cx+ro*k*Math.cos(fase), y=cy-ro*k*Math.sin(fase);
    ctx.fillStyle='#ffd23f'; ctx.fillRect(x-7,y-5,14,10); ctx.fillStyle='#9fd4ff'; ctx.fillRect(x-17,y-3,8,6); ctx.fillRect(x+9,y-3,8,6);
    ctx.strokeStyle='#ff4f3a'; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(x,y); ctx.lineTo(x-Math.sin(fase)*30,y-Math.cos(fase)*30); ctx.stroke();
    ctx.fillStyle='#fff'; ctx.font=`700 ${Math.max(11,w/70)}px ${css('--font-body')}`; ctx.textAlign='left'; ctx.fillText('Terra e órbita em escala',10,hh-12);
    const [v,T]=per();
    q('leitura').innerHTML=`<span>altitude: ${fmt(h/1000,0)} km</span><span style="color:#ff4f3a"><strong>v = ${fmt(v/1000,2)} km/s</strong></span><span><strong>período: ${tempo(T)}</strong></span><span>escape daí: ${fmt(Math.SQRT2*v/1000,1)} km/s</span>`; }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts; fase+=2*Math.PI*dt/6; draw(); requestAnimationFrame(loop); }
  function setH(x){ h=x; q('h').value=paraSlider(x); q('o-h').textContent=fmt(x/1000,0)+' km'; }
  q('h').oninput=()=>{ const x=deSlider(+q('h').value); h=Math.round(x/1e4)*1e4; q('o-h').textContent=fmt(h/1000,0)+' km'; };
  root.querySelectorAll('[data-or-pre]').forEach(b=>b.onclick=()=>setH(+b.dataset.orPre*1000));
  setH(400e3); requestAnimationFrame(loop);
});
