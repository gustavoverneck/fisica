/* =====================================================================
   nucleo.js — fusão e fissão nuclear (modelos simplificados)

   [data-fusao]: núcleos de hidrogênio (carga +) se movem numa caixa.
   Cargas iguais se repelem: só núcleos muito rápidos (temperatura alta)
   chegam perto o bastante para se juntar (fusão), formando um núcleo mais
   pesado e liberando energia. Simplificação: aqui 2 núcleos se juntam; no
   Sol, 4 núcleos de hidrogênio formam 1 de hélio, em várias etapas.
   Página: canvas [data-fu-cena], range [data-fu-temp] (0, 1, 2), saída
   [data-fu-o-temp], botão [data-fu-reset], [data-fu-leitura].

   [data-fissao]: núcleos de urânio-235 parados. Um nêutron que acerta um
   deles o parte em dois núcleos menores, soltando 2 ou 3 nêutrons e
   energia: reação em cadeia. Barras de controle (cinza, entram por cima)
   absorvem nêutrons. Página: canvas [data-fi-cena], range [data-fi-barras]
   (0 a 100 %), saída [data-fi-o-barras], botões [data-fi-tiro],
   [data-fi-reset] e [data-fi-leitura]. As paredes refletem os nêutrons (como o refletor de um reator); um nêutron livre some depois de alguns segundos.
   ===================================================================== */
(function(){
const P=2*Math.PI, css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
function fit(c){ const r=c.getBoundingClientRect(),d=window.devicePixelRatio||1; c.width=Math.max(1,Math.round(r.width*d)); c.height=Math.max(1,Math.round(r.height*d)); const x=c.getContext('2d'); x.setTransform(d,0,0,d,0,0); return [x,r.width,r.height]; }
function bola(ctx,x,y,r,cor,rot,fs){ ctx.fillStyle=cor; ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.arc(x,y,r,0,P); ctx.fill(); ctx.stroke();
  if(rot){ ctx.fillStyle='#111'; ctx.font=`800 ${fs}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.fillText(rot,x,y+fs*.36); ctx.textAlign='left'; } }
function clarao(ctx,x,y,t){ ctx.fillStyle=`rgba(255,210,63,${Math.max(0,1-t)})`; ctx.beginPath(); ctx.arc(x,y,8+40*t,0,P); ctx.fill(); }

/* ---------------- FUSÃO ---------------- */
document.querySelectorAll('[data-fusao]').forEach(root=>{
  const q=s=>root.querySelector('[data-fu-'+s+']'), cv=q('cena');
  const TEMPS=[{n:'baixa (como na Terra)',v:40},{n:'alta (milhares de graus)',v:120},{n:'muito alta (núcleo do Sol: 15 milhões de °C)',v:260}];
  let ps=[], fl=[], fus=0, ti=0, last=null, W=600, H=300;
  const VCRIT=330;
  function reset(){ ps=[]; fl=[]; fus=0; for(let i=0;i<16;i++) ps.push({x:40+Math.random()*(W-80),y:40+Math.random()*(H-80),a:Math.random()*P,s:1,k:'H'}); vel(); }
  function vel(){ const v=TEMPS[ti].v; ps.forEach(p=>{ const sp=v*(0.4+Math.random()*1.2)/Math.sqrt(p.k==='H'?1:2); const a=Math.random()*P; p.vx=sp*Math.cos(a); p.vy=sp*Math.sin(a); }); }
  function passo(dt){ const R=W/40;
    ps.forEach(p=>{ p.x+=p.vx*dt; p.y+=p.vy*dt; const r=p.k==='H'?R:R*1.5;
      if(p.x<r&&p.vx<0||p.x>W-r&&p.vx>0) p.vx*=-1; if(p.y<r&&p.vy<0||p.y>H-r&&p.vy>0) p.vy*=-1; });
    for(let i=0;i<ps.length;i++) for(let j=i+1;j<ps.length;j++){ const a=ps[i], b=ps[j]; const dx=b.x-a.x, dy=b.y-a.y, d=Math.hypot(dx,dy);
      const ra=a.k==='H'?R:R*1.5, rb=b.k==='H'?R:R*1.5; if(d>=ra+rb||d===0) continue;
      const nx=dx/d, ny=dy/d, vr=(a.vx-b.vx)*nx+(a.vy-b.vy)*ny; if(vr<=0) continue;
      if(a.k==='H'&&b.k==='H'&&vr>VCRIT){ a.x=(a.x+b.x)/2; a.y=(a.y+b.y)/2; a.vx=(a.vx+b.vx)/2; a.vy=(a.vy+b.vy)/2; a.k='He'; fl.push({x:a.x,y:a.y,t:0}); ps.splice(j,1); fus++; j--; continue; }
      a.vx-=vr*nx; a.vy-=vr*ny; b.vx+=vr*nx; b.vy+=vr*ny; } }
  function draw(){ let ctx,w,h; [ctx,w,h]=fit(cv); if(Math.abs(w-W)>2||Math.abs(h-H)>2){ const sx=w/W, sy=h/H; ps.forEach(p=>{p.x*=sx;p.y*=sy;}); W=w; H=h; }
    const fs=Math.max(11,Math.min(15,w/45)), R=W/40; ctx.fillStyle='#1b1f3b'; ctx.fillRect(0,0,w,h);
    fl.forEach(f=>clarao(ctx,f.x,f.y,f.t));
    ps.forEach(p=>bola(ctx,p.x,p.y,p.k==='H'?R:R*1.5,p.k==='H'?'#ff4f3a':'#ffd23f',p.k==='H'?'+':'He',p.k==='H'?R*1.3:R*.9));
    ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.fillStyle='#fff';
    ctx.fillText('● vermelho (+): núcleo de hidrogênio    ● amarelo: núcleo mais pesado (hélio)',8,fs+4);
    const nH=ps.filter(p=>p.k==='H').length;
    q('leitura').innerHTML=`<span>fusões: <strong>${fus}</strong> · energia liberada em cada clarão</span><span>${fus===0?(ti===0?'Lentos demais: as cargas positivas se repelem e os núcleos não se juntam.':'Ainda raro: poucos núcleos são rápidos o bastante.'):(ti===2?'Muitas fusões: é o que acontece no centro do Sol.':'Algumas fusões, mas poucas.')}</span><span>restam ${nH} núcleos de hidrogênio</span>`; }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.03,(ts-last)/1000); last=ts; passo(dt); fl.forEach(f=>f.t+=dt*1.5); fl=fl.filter(f=>f.t<1); draw(); requestAnimationFrame(loop); }
  q('temp').oninput=()=>{ ti=+q('temp').value; q('o-temp').textContent=TEMPS[ti].n; vel(); };
  q('reset').onclick=reset;
  const r0=cv.getBoundingClientRect(); W=r0.width||600; H=r0.height||300; q('o-temp').textContent=TEMPS[0].n; reset(); requestAnimationFrame(loop);
});

/* ---------------- FISSÃO ---------------- */
document.querySelectorAll('[data-fissao]').forEach(root=>{
  const q=s=>root.querySelector('[data-fi-'+s+']'), cv=q('cena');
  let us=[], ns=[], fr=[], fl=[], fis=0, barras=0, last=null, W=600, H=300, pico=0;
  function reset(){ us=[]; ns=[]; fr=[]; fl=[]; fis=0; pico=0; const cols=12, rows=6;
    for(let i=0;i<cols;i++) for(let j=0;j<rows;j++) us.push({fx:(i+.9+(Math.random()-.5)*.3)/(cols+.8), fy:(j+.8+(Math.random()-.5)*.3)/(rows+1.2)}); }
  const BX=[.27,.5,.73];
  function tiro(){ const alvo=us.length?us.reduce((a,u)=>u.fx<a.fx+.02&&Math.abs(u.fy-.45)<Math.abs(a.fy-.45)?u:a,us[0]):{fx:.5,fy:.5}; const y=alvo.fy*H; ns.push({x:4,y:y,vx:160,vy:0}); }
  function passo(dt){ const R=Math.min(W/38,H/18), bw=W*.035, bh=H*barras;
    ns.forEach(n=>{ n.x+=n.vx*dt; n.y+=n.vy*dt; if(n.x>W-3&&n.vx>0||n.x<3&&n.vx<0&&n.t>0) n.vx*=-1; if(n.y>H-3&&n.vy>0||n.y<3&&n.vy<0) n.vy*=-1; n.t=(n.t||0)+dt; }); const novos=[];
    ns=ns.filter(n=>{ if(n.t>6) return false;
      if(BX.some(b=>Math.abs(n.x-b*W)<bw/2&&n.y<bh)) return false;
      for(let k=0;k<us.length;k++){ const u=us[k], ux=u.fx*W, uy=u.fy*H;
        if(Math.hypot(n.x-ux,n.y-uy)<R*1.5){ us.splice(k,1); fis++; fl.push({x:ux,y:uy,t:0});
          const a=Math.random()*P; fr.push({x:ux,y:uy,vx:30*Math.cos(a),vy:30*Math.sin(a),t:0,c:'#7ccf6a'},{x:ux,y:uy,vx:-30*Math.cos(a),vy:-30*Math.sin(a),t:0,c:'#c9b8ff'});
          const m=Math.random()<.5?2:3; for(let i=0;i<m;i++){ const b=Math.random()*P; novos.push({x:ux+R*Math.cos(b),y:uy+R*Math.sin(b),vx:150*Math.cos(b),vy:150*Math.sin(b)}); }
          return false; } }
      return true; }).concat(novos);
    fr.forEach(f=>{ f.x+=f.vx*dt; f.y+=f.vy*dt; f.t+=dt; }); fr=fr.filter(f=>f.t<2.5); fl.forEach(f=>f.t+=dt*1.6); fl=fl.filter(f=>f.t<1); pico=Math.max(pico,ns.length); }
  function draw(){ let ctx,w,h; [ctx,w,h]=fit(cv); W=w; H=h; const fs=Math.max(11,Math.min(15,w/45)), R=Math.min(W/38,H/18);
    ctx.fillStyle='#1b1f3b'; ctx.fillRect(0,0,w,h);
    us.forEach(u=>bola(ctx,u.fx*W,u.fy*H,R,'#2d5bff','U',R*.9));
    fl.forEach(f=>clarao(ctx,f.x,f.y,f.t));
    fr.forEach(f=>{ ctx.globalAlpha=Math.max(0,1-f.t/2.5); bola(ctx,f.x,f.y,R*.65,f.c,'',0); ctx.globalAlpha=1; });
    ns.forEach(n=>{ ctx.fillStyle='#fff'; ctx.beginPath(); ctx.arc(n.x,n.y,Math.max(3,R*.3),0,P); ctx.fill(); });
    const bw=W*.035; ctx.fillStyle='#999'; ctx.strokeStyle='#111'; ctx.lineWidth=2; BX.forEach(b=>{ ctx.fillRect(b*W-bw/2,0,bw,H*barras); ctx.strokeRect(b*W-bw/2,0,bw,H*barras); });
    ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.fillStyle='#fff';
    ctx.fillText('● azul: urânio-235   ● branco: nêutron   ● verde/lilás: pedaços (núcleos menores)',8,h-8);
    if(barras>0){ ctx.fillStyle='#ddd'; ctx.fillText('barras de controle',BX[0]*W+bw,fs+4); }
    let st='Lance um nêutron para começar.';
    if(fis>0&&ns.length===0) st=fis>=us.length+fis-1?'Todo o urânio foi partido.':'A reação parou: os nêutrons foram absorvidos ou escaparam.';
    else if(ns.length>12) st='Reação em cadeia crescendo depressa: cada fissão solta mais nêutrons.';
    else if(fis>0) st='Reação em andamento.';
    q('leitura').innerHTML=`<span>fissões: <strong>${fis}</strong> · nêutrons livres agora: ${ns.length}</span><span>${st}</span>`; }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.03,(ts-last)/1000); last=ts; passo(dt); draw(); requestAnimationFrame(loop); }
  q('barras').oninput=()=>{ barras=+q('barras').value/100; q('o-barras').textContent=barras===0?'retiradas':barras<.6?'metade inseridas':'inseridas'; };
  q('tiro').onclick=tiro; q('reset').onclick=reset;
  q('o-barras').textContent='retiradas'; reset(); requestAnimationFrame(loop);
});
})();
