/* =====================================================================
   ima.js — ímãs, linhas de campo e bússolas
   Cada ímã é modelado como duas "cargas magnéticas" nas pontas (polo N e
   polo S), só para desenhar o campo (polos isolados não existem). Uma
   grade de bússolas mostra a direção do campo: a ponta vermelha (norte da
   agulha) aponta no sentido do campo, que por fora do ímã vai do N para o S.
   Configurações: um ímã, dois ímãs atraindo (N diante de S), repelindo
   (N diante de N) e o ímã partido ao meio (dois ímãs menores, cada um com
   N e S). Toque para mover a bússola grande.
   Na página: [data-ima] com canvas [data-im-cena], botões
   [data-im-conf="um"|"atrai"|"repele"|"partido"] e [data-im-leitura].
   ===================================================================== */
document.querySelectorAll('[data-ima]').forEach(root=>{
  const q=s=>root.querySelector('[data-im-'+s+']'), cv=q('cena'), P=2*Math.PI;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let conf='um', bus={x:.5,y:.2};
  function imas(){ if(conf==='um') return [[.38,.62,.5]]; if(conf==='atrai') return [[.12,.36,.5],[.54,.78,.5]]; if(conf==='repele') return [[.12,.36,.5],[.78,.54,.5]]; return [[.26,.46,.5],[.54,.74,.5]]; }
  function polos(H){ const p=[]; imas().forEach(([xs,xn,y])=>{ p.push([xn,y,1],[xs,y,-1]); }); return p; } // [x,y,+1 N / −1 S]
  function B(x,y,H){ let bx=0,by=0; polos(H).forEach(([px,py,s])=>{ const dx=x-px, dy=(y-py)*H, r=Math.hypot(dx,dy)+1e-3, f=s/(r*r*r); bx+=f*dx; by+=f*dy; }); return [bx,by]; }
  function agulha(ctx,x,y,a,L){ ctx.save(); ctx.translate(x,y); ctx.rotate(a); ctx.fillStyle='#ff4f3a'; ctx.beginPath(); ctx.moveTo(L,0); ctx.lineTo(0,-L*.22); ctx.lineTo(0,L*.22); ctx.fill(); ctx.fillStyle='#2d5bff'; ctx.beginPath(); ctx.moveTo(-L,0); ctx.lineTo(0,-L*.22); ctx.lineTo(0,L*.22); ctx.fill(); ctx.restore(); }
  function draw(){ const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, h=r.height, H=h/w, fs=Math.max(12,Math.min(15,w/44));
    ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h); ctx.font=`700 ${fs}px ${css('--font-body')}`;
    // linhas de campo a partir dos polos N
    ctx.strokeStyle='rgba(45,91,255,.45)'; ctx.lineWidth=1.6;
    polos(H).filter(p=>p[2]>0).forEach(([px,py])=>{ for(let k=0;k<14;k++){ const a=k/14*P; let x=px+.02*Math.cos(a), y=py+.02*Math.sin(a)/H; ctx.beginPath(); ctx.moveTo(x*w,y*h);
      for(let s=0;s<500;s++){ const [bx,by]=B(x,y,H), m=Math.hypot(bx,by); x+=.005*bx/m; y+=.005*by/m/H; ctx.lineTo(x*w,y*h); if(x<-.05||x>1.05||y<-.05||y>1.05) break; if(polos(H).some(([qx,qy,s2])=>s2<0&&Math.hypot((x-qx)*w,(y-qy)*h)<8)) break; } ctx.stroke(); } });
    // grade de bússolas
    for(let i=1;i<12;i++) for(let j=1;j<7;j++){ const x=i/12, y=j/7; if(imas().some(([a,b,yy])=>x>Math.min(a,b)-.02&&x<Math.max(a,b)+.02&&Math.abs(y-yy)<.1)) continue; const [bx,by]=B(x,y,H); agulha(ctx,x*w,y*h,Math.atan2(by,bx),w*.016); }
    // ímãs
    imas().forEach(([xs,xn,y])=>{ const x0=Math.min(xs,xn)*w, x1=Math.max(xs,xn)*w, hh=h*.1, xm=(x0+x1)/2, nDir=xn>xs;
      ctx.fillStyle='#ff4f3a'; ctx.fillRect(nDir?xm:x0,y*h-hh/2,(x1-x0)/2,hh); ctx.fillStyle='#2d5bff'; ctx.fillRect(nDir?x0:xm,y*h-hh/2,(x1-x0)/2,hh);
      ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.strokeRect(x0,y*h-hh/2,x1-x0,hh); ctx.fillStyle='#fff'; ctx.textAlign='center'; ctx.font=`800 ${fs*1.3}px ${css('--font-body')}`;
      ctx.fillText('N',xn*w+(nDir?-1:1)*(x1-x0)*.18,y*h+fs*.45); ctx.fillText('S',xs*w+(nDir?1:-1)*(x1-x0)*.18,y*h+fs*.45); ctx.font=`700 ${fs}px ${css('--font-body')}`; });
    // bússola grande
    const [bx,by]=B(bus.x,bus.y,H); ctx.fillStyle='#fff'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(bus.x*w,bus.y*h,w*.045,0,P); ctx.fill(); ctx.stroke(); agulha(ctx,bus.x*w,bus.y*h,Math.atan2(by,bx),w*.038);
    ctx.fillStyle='#111'; ctx.textAlign='left'; ctx.fillText('ponta vermelha: norte da agulha · toque para mover a bússola',8,h-8);
    const T={um:'Por fora do ímã, as linhas saem do polo N e entram no polo S. As bússolas se alinham com elas.',atrai:'Polo N diante de polo S: as linhas passam de um ímã para o outro. Os ímãs se <strong>atraem</strong>.',repele:'Polo N diante de polo N: as linhas se afastam e quase não há campo entre eles. Os ímãs se <strong>repelem</strong>.',partido:'Partindo um ímã ao meio, surgem dois ímãs completos, cada um com N e S. Não existe polo isolado.'};
    q('leitura').innerHTML=`<span>${T[conf]}</span>`; root.querySelectorAll('[data-im-conf]').forEach(b=>b.classList.toggle('primary',b.dataset.imConf===conf)); }
  cv.addEventListener('pointerdown',e=>{ const r=cv.getBoundingClientRect(); bus={x:(e.clientX-r.left)/r.width,y:(e.clientY-r.top)/r.height}; draw(); });
  root.querySelectorAll('[data-im-conf]').forEach(b=>b.onclick=()=>{ conf=b.dataset.imConf; draw(); });
  new ResizeObserver(draw).observe(cv); draw();
});
