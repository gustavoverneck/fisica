/* =====================================================================
   lancamento.js — lançamento horizontal e oblíquo, sem resistência do ar
   Ajuste o ângulo, a velocidade inicial e a altura de lançamento. A bola
   deixa marcas a cada 0,2 s e "sombras" nos eixos: a sombra no chão anda em
   MU; a sombra na parede sobe e desce como no lançamento vertical.
   Na página: [data-lanc] contendo canvas [data-l-cena], ranges [data-l-ang],
   [data-l-v0], [data-l-h], saídas [data-l-o-ang|o-v0|o-h], botões
   [data-l-play], [data-l-reset], [data-l-solta] e um elemento [data-l-leitura].
   g = 10 m/s². O botão "solta" larga uma segunda bola, sem velocidade, no
   mesmo instante e da mesma altura, para comparar.
   ===================================================================== */
document.querySelectorAll('[data-lanc]').forEach(root=>{
  const q=s=>root.querySelector('[data-l-'+s+']'), cv=q('cena'), g=10;
  let ang=0,v0=10,h0=10,t=0,run=false,last=null,solta=false;
  const fmt=n=>(Math.abs(n)<.005?0:Math.round(n*100)/100).toLocaleString('pt-BR',{maximumFractionDigits:2});
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const vx=()=>v0*Math.cos(ang*Math.PI/180), vy=()=>v0*Math.sin(ang*Math.PI/180);
  const tv=()=>(vy()+Math.sqrt(vy()*vy()+2*g*h0))/g;
  const X=tt=>vx()*tt, Y=tt=>h0+vy()*tt-g*tt*tt/2;
  function draw(){
    const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width,h=r.height; ctx.clearRect(0,0,w,h);
    const T=tv(), xmax=Math.max(10,X(T)*1.08), ymax=Math.max(10,h0+vy()*vy()/(2*g))*1.12;
    const L=44, B=30, k=Math.min((w-L-16)/xmax,(h-B-16)/ymax), PX=x=>L+x*k, PY=y=>h-B-y*k;
    ctx.fillStyle='#7ccf6a'; ctx.fillRect(0,h-B,w,B); ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(0,h-B); ctx.lineTo(w,h-B); ctx.stroke();
    ctx.fillStyle='#c9b79c'; ctx.fillRect(L-30,PY(h0),30,h0*k); ctx.strokeRect(L-30,PY(h0),30,h0*k);
    ctx.fillStyle='#111'; ctx.font=`600 ${Math.max(11,w/80)}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='top';
    const passo=xmax>60?20:xmax>25?10:5; for(let x=0;x<=xmax;x+=passo) ctx.fillText(x+' m',PX(x),h-B+6);
    const tt=Math.min(t,T);
    ctx.strokeStyle='rgba(17,17,17,.35)'; ctx.lineWidth=2; ctx.setLineDash([6,6]); ctx.beginPath();
    for(let i=0;i<=80;i++){ const s=tt*i/80; i?ctx.lineTo(PX(X(s)),PY(Y(s))):ctx.moveTo(PX(X(s)),PY(Y(s))); } ctx.stroke(); ctx.setLineDash([]);
    for(let s=0;s<=tt+1e-9;s+=.2){ ctx.fillStyle='#ff4f3a'; ctx.globalAlpha=.45; ctx.beginPath(); ctx.arc(PX(X(s)),PY(Y(s)),5,0,7); ctx.fill();
      ctx.fillStyle='#2d5bff'; ctx.beginPath(); ctx.arc(PX(X(s)),h-B+3,3.5,0,7); ctx.fill(); ctx.beginPath(); ctx.arc(L-36,PY(Y(s)),3.5,0,7); ctx.fill(); ctx.globalAlpha=1; }
    if(solta){ const ys=Math.max(0,h0-g*tt*tt/2); ctx.fillStyle='#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.arc(PX(0)+10,PY(ys),9,0,7); ctx.fill(); ctx.stroke(); }
    ctx.fillStyle='#ff4f3a'; ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.arc(PX(X(tt)),PY(Y(tt)),10,0,7); ctx.fill(); ctx.stroke();
    ctx.fillStyle='#2d5bff'; ctx.beginPath(); ctx.arc(PX(X(tt)),h-B+3,6,0,7); ctx.fill(); ctx.beginPath(); ctx.arc(L-36,PY(Y(tt)),6,0,7); ctx.fill();
    const vyt=vy()-g*tt;
    q('leitura').innerHTML=`<span>t = ${fmt(tt)} s</span><span>x = ${fmt(X(tt))} m</span><span>y = ${fmt(Y(tt))} m</span><span>v<sub>x</sub> = ${fmt(vx())} m/s (constante)</span><span>v<sub>y</sub> = ${fmt(vyt)} m/s</span><span><strong>tempo de voo = ${fmt(T)} s · alcance = ${fmt(X(T))} m</strong></span>`;
  }
  function anim(ts){ if(!run) return; if(last===null) last=ts; t+=Math.min(.05,(ts-last)/1000)/2; last=ts; if(t>=tv()){ t=tv(); run=false; q('play').textContent='▶ De novo'; } draw(); if(run) requestAnimationFrame(anim); }
  function zerar(){ run=false; last=null; t=0; q('play').textContent='▶ Lançar'; draw(); }
  [['ang','°'],['v0',' m/s'],['h',' m']].forEach(([n,u])=>q(n).oninput=()=>{ const val=+q(n).value; if(n==='ang') ang=val; if(n==='v0') v0=val; if(n==='h') h0=val; q('o-'+n).textContent=val+u; zerar(); });
  q('play').onclick=()=>{ if(run){ run=false; q('play').textContent='▶ Continuar'; return; } if(t>=tv()) t=0; run=true; last=null; q('play').textContent='❚❚ Pausar'; requestAnimationFrame(anim); };
  q('reset').onclick=zerar;
  q('solta').onclick=()=>{ solta=!solta; q('solta').classList.toggle('primary',solta); draw(); };
  window.addEventListener('resize',draw); document.addEventListener('slidechange',()=>requestAnimationFrame(draw));
  if(document.fonts) document.fonts.ready.then(draw); draw();
});
