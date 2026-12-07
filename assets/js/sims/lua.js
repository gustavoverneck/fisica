/* =====================================================================
   lua.js — fases da Lua e eclipses (Sol–Terra–Lua)
   Vista de cima (polo norte): luz do Sol vindo da esquerda. A Lua gira em
   sentido anti-horário; metade dela está sempre iluminada. No detalhe, a
   Lua como é vista do Brasil (hemisfério sul: a crescente aparece como um "C").
   Abaixo, vista de lado: a órbita da Lua é inclinada cerca de 5° em relação
   à da Terra. Eclipse só ocorre se a Lua estiver nova ou cheia E perto da
   linha dos nós (cruzando o plano). Escala de distâncias fora de proporção.
   Na página: [data-lua] com canvas [data-lu-cena], range [data-lu-no]
   (direção dos nós, 0–180°), saída [data-lu-o-no], botões [data-lu-play],
   [data-lu-passo] e [data-lu-leitura].
   ===================================================================== */
document.querySelectorAll('[data-lua]').forEach(root=>{
  const q=s=>root.querySelector('[data-lu-'+s+']'), cv=q('cena'), INC=5.1*Math.PI/180;
  let th=Math.PI/2, no=0, run=true, last=null;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  function fase(){ let e=((th-Math.PI)%(2*Math.PI)+2*Math.PI)%(2*Math.PI); return e; }  // 0 = nova; π = cheia (anti-horário)
  function nome(e){ const g=e*180/Math.PI; const n=['Lua nova','Lua crescente','Quarto crescente','Crescente gibosa','Lua cheia','Minguante gibosa','Quarto minguante','Lua minguante'];
    return n[Math.floor(((g+22.5)%360)/45)]; }
  function desenhaFase(ctx,x,y,r,e){ // e: 0 nova … π cheia; hemisfério sul: crescente iluminada à esquerda
    ctx.fillStyle='#333'; ctx.beginPath(); ctx.arc(x,y,r,0,7); ctx.fill();
    const lit=(1-Math.cos(e))/2, cresc=e<Math.PI, lado=cresc?-1:1;  // -1: lado esquerdo iluminado
    ctx.fillStyle='#fff6c8'; ctx.beginPath(); ctx.arc(x,y,r,-Math.PI/2,Math.PI/2,lado<0); // meio disco do lado iluminado
    const t=Math.cos(e); // terminador: elipse com semi-eixo r*|t|
    ctx.ellipse(x,y,Math.abs(t)*r,r,0,Math.PI/2,-Math.PI/2,(t>0)!==(lado<0)); ctx.fill();
    ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.arc(x,y,r,0,7); ctx.stroke(); return lit; }
  function draw(){ const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width,h=r.height; ctx.clearRect(0,0,w,h);
    ctx.fillStyle='#1b1f3b'; ctx.fillRect(0,0,w,h);
    const topH=h*.66, ex=w*.42, ey=topH*.52, R=Math.min(w*.3,topH*.4), fs=Math.max(11,w/70);
    ctx.strokeStyle='rgba(255,210,63,.35)'; ctx.lineWidth=2; for(let i=0;i<6;i++){ const y=topH*(.1+i*.16); ctx.beginPath(); ctx.moveTo(8,y); ctx.lineTo(40,y); ctx.stroke(); }
    ctx.fillStyle='#ffd23f'; ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.fillText('luz do Sol →',10,14);
    ctx.strokeStyle='rgba(255,255,255,.35)'; ctx.setLineDash([5,5]); ctx.beginPath(); ctx.arc(ex,ey,R,0,7); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle='#2d5bff'; ctx.beginPath(); ctx.arc(ex,ey,R*.2,0,7); ctx.fill(); ctx.fillStyle='rgba(0,0,0,.45)'; ctx.beginPath(); ctx.arc(ex,ey,R*.2,-Math.PI/2,Math.PI/2); ctx.fill();
    ctx.fillStyle='#000'; ctx.globalAlpha=.35; ctx.fillRect(ex,ey-R*.2,R*1.4,R*.4); ctx.globalAlpha=1;
    const mx=ex+R*Math.cos(th), my=ey-R*Math.sin(th), mr=R*.09;
    ctx.fillStyle='#555'; ctx.beginPath(); ctx.arc(mx,my,mr,0,7); ctx.fill(); ctx.fillStyle='#fff6c8'; ctx.beginPath(); ctx.arc(mx,my,mr,Math.PI/2,-Math.PI/2); ctx.fill();
    ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.arc(mx,my,mr,0,7); ctx.stroke();
    // linha dos nós
    ctx.strokeStyle='rgba(255,79,58,.8)'; ctx.setLineDash([3,4]); ctx.beginPath(); ctx.moveTo(ex-R*1.15*Math.cos(no),ey+R*1.15*Math.sin(no)); ctx.lineTo(ex+R*1.15*Math.cos(no),ey-R*1.15*Math.sin(no)); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle='#ff4f3a'; ctx.fillText('linha dos nós',ex+R*1.15*Math.cos(no)+4,ey-R*1.15*Math.sin(no));
    // detalhe da fase
    const e=fase(), fx=w*.85, fy=topH*.42, fr=Math.min(w*.1,topH*.25); desenhaFase(ctx,fx,fy,fr,e);
    ctx.fillStyle='#fff'; ctx.textAlign='center'; ctx.fillText('vista do Brasil',fx,fy+fr+16); ctx.textAlign='left';
    // vista de lado
    const sy=topH+(h-topH)*.5, x0=w*.08, x1=w*.92; ctx.strokeStyle='#ffd23f'; ctx.lineWidth=1.5; ctx.beginPath(); ctx.moveTo(x0,sy); ctx.lineTo(x1,sy); ctx.stroke();
    const beta=INC*Math.sin(th-no), sx=w/2+(w*.38)*Math.cos(th), syy=sy-beta*(h-topH)*4.2;
    ctx.fillStyle='#2d5bff'; ctx.beginPath(); ctx.arc(w/2,sy,7,0,7); ctx.fill(); ctx.fillStyle='#ddd'; ctx.beginPath(); ctx.arc(sx,syy,5,0,7); ctx.fill();
    ctx.fillStyle='#fff'; ctx.fillText('de lado: a Lua passa acima ou abaixo do plano da órbita da Terra',x0,topH+14);
    const eg=e*180/Math.PI, perto=Math.abs(beta)*180/Math.PI<1.0;
    let ecl=''; if(perto&&(eg<8||eg>352)) ecl='☀ ECLIPSE SOLAR'; else if(perto&&Math.abs(eg-180)<8) ecl='🌑 ECLIPSE LUNAR';
    q('leitura').innerHTML=`<span><strong>${nome(e)}</strong></span><span>parte iluminada visível: ${Math.round((1-Math.cos(e))/2*100)}%</span>`+(ecl?`<span style="color:#ff4f3a"><strong>${ecl}</strong></span>`:'<span>sem eclipse agora</span>'); }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts; if(run) th+=dt*2*Math.PI/14; draw(); requestAnimationFrame(loop); }
  q('no').oninput=()=>{ no=+q('no').value*Math.PI/180; q('o-no').textContent=q('no').value+'°'; };
  q('play').onclick=()=>{ run=!run; q('play').textContent=run?'❚❚ Pausar':'▶ Girar'; };
  q('passo').onclick=()=>{ run=false; q('play').textContent='▶ Girar'; th+=Math.PI/4; };
  requestAnimationFrame(loop);
});
