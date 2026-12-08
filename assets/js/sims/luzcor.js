/* =====================================================================
   luzcor.js — sombra e penumbra; cor dos objetos

   [data-sombra]: fonte de luz (à esquerda), objeto opaco e anteparo.
   Para cada ponto do anteparo, calcula que fração da fonte está visível
   (amostrando a fonte). Fonte pequena: sombra nítida. Fonte grande:
   sombra + penumbra. Na página: canvas [data-so-cena], ranges
   [data-so-fonte] e [data-so-obj], saídas [data-so-o-fonte] e
   [data-so-o-obj], [data-so-leitura].

   [data-cores]: lâmpadas vermelha, verde e azul (liga/desliga) iluminam
   objetos. Cada objeto reflete algumas cores e absorve as outras; a cor
   vista é a parte da luz que ele reflete (modelo simples em três cores).
   Na página: canvas [data-cr-cena], botões [data-cr-luz="r"|"g"|"b"],
   [data-cr-branca], [data-cr-leitura].
   ===================================================================== */
(function(){
const P=2*Math.PI, css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
function prep(cv){ const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d)); const c=cv.getContext('2d'); c.setTransform(d,0,0,d,0,0); return [c,r.width,r.height]; }

document.querySelectorAll('[data-sombra]').forEach(root=>{
  const q=s=>root.querySelector('[data-so-'+s+']'), cv=q('cena');
  function draw(){ const [ctx,w,h]=prep(cv), fs=Math.max(12,Math.min(15,w/42)); ctx.font=`700 ${fs}px ${css('--font-body')}`;
    ctx.fillStyle='#1b1f3b'; ctx.fillRect(0,0,w,h);
    const F=+q('fonte').value, ox=+q('obj').value, cy=h/2, xs=w*.08, xa=w*.9, xo=xs+(xa-xs)*ox/100, rs=Math.max(2,F/100*h*.22), ro=h*.12;
    ctx.fillStyle='#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.arc(xs,cy,rs,0,P); ctx.fill(); ctx.stroke();
    // brilho no anteparo
    const N=60; let bri=[];
    for(let y=0;y<=h;y+=2){ let vis=0; for(let i=0;i<N;i++){ const sy=cy-rs+2*rs*(i+.5)/N; const yAt=sy+(y-sy)*(xo-xs)/(xa-xs); if(Math.abs(yAt-cy)>ro) vis++; } bri.push([y,vis/N]); }
    // raios extremos
    ctx.strokeStyle='rgba(255,210,63,.45)'; ctx.lineWidth=1.5; [[cy-rs,cy-ro],[cy+rs,cy+ro],[cy-rs,cy+ro],[cy+rs,cy-ro]].forEach(([a,b])=>{ const k=(b-a)/(xo-xs); ctx.beginPath(); ctx.moveTo(xs,a); ctx.lineTo(xa,a+k*(xa-xs)); ctx.stroke(); });
    ctx.fillStyle='#555'; ctx.strokeStyle='#111'; ctx.beginPath(); ctx.arc(xo,cy,ro,0,P); ctx.fill(); ctx.stroke();
    bri.forEach(([y,b])=>{ const v=Math.round(40+215*b); ctx.fillStyle=`rgb(${v},${v},${Math.round(v*.85)})`; ctx.fillRect(xa,y,w*.06,2); });
    ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.strokeRect(xa,0,w*.06,h);
    let um=bri.filter(([,b])=>b<=0.001), pen=bri.filter(([,b])=>b>0.001&&b<0.999);
    ctx.fillStyle='#fff'; ctx.textAlign='center'; ctx.fillText('fonte',xs+Math.max(rs,10)+16,cy-rs-8>fs?cy-rs-8:fs+4); ctx.fillText('objeto',xo,cy+ro+fs+4); ctx.textAlign='right'; ctx.fillText('anteparo',xa-6,fs+4);
    if(um.length){ const y0=um[0][0], y1=um[um.length-1][0]; ctx.fillText('sombra',xa-6,(y0+y1)/2+fs*.35); }
    if(pen.length){ const y=pen[0][0]; ctx.fillText('penumbra',xa-6,Math.max(fs+fs+8,y+(um.length?(um[0][0]-y)/2:6))); }
    ctx.textAlign='left';
    q('o-fonte').textContent=F<=8?'pontual':F<=50?'média':'grande'; q('o-obj').textContent=ox<40?'perto da fonte':ox<70?'no meio':'perto do anteparo';
    q('leitura').innerHTML=`<span>${um.length?'Há <strong>sombra</strong> (nenhuma luz chega)':'Não há sombra total: só penumbra'}${pen.length>2?' e <strong>penumbra</strong> (parte da fonte ilumina)':''}.</span><span>${F<=8?'Fonte pontual: borda da sombra nítida.':'Fonte extensa: a borda vira uma faixa de penumbra.'}</span>`; }
  ['fonte','obj'].forEach(k=>q(k).oninput=draw); new ResizeObserver(draw).observe(cv); draw();
});

document.querySelectorAll('[data-cores]').forEach(root=>{
  const q=s=>root.querySelector('[data-cr-'+s+']'), cv=q('cena');
  const L={r:1,g:1,b:1};
  const OBJ=[{n:'camisa vermelha',rf:[1,0,0],t:'camisa'},{n:'folha verde',rf:[0,1,0],t:'folha'},{n:'bola azul',rf:[0,0,1],t:'bola'},{n:'banana amarela',rf:[1,1,0],t:'banana'},{n:'papel branco',rf:[1,1,1],t:'papel'},{n:'sapato preto',rf:[0,0,0],t:'sapato'}];
  const rgb=([r,g,b])=>`rgb(${Math.round(25+225*r)},${Math.round(25+225*g)},${Math.round(25+225*b)})`;
  const nome=([r,g,b])=>{ const k=''+r+g+b; return {'100':'vermelho','010':'verde','001':'azul','110':'amarelo','101':'magenta','011':'ciano','111':'branco','000':'preto (escuro)'}[k]; };
  function forma(ctx,t,x,y,s,cor){ ctx.fillStyle=cor; ctx.strokeStyle='#bbb'; ctx.lineWidth=2.5; ctx.beginPath();
    if(t==='camisa'){ ctx.moveTo(x-s,y-s*.6); ctx.lineTo(x-s*.4,y-s); ctx.lineTo(x+s*.4,y-s); ctx.lineTo(x+s,y-s*.6); ctx.lineTo(x+s*.7,y-s*.2); ctx.lineTo(x+s*.5,y-s*.35); ctx.lineTo(x+s*.5,y+s); ctx.lineTo(x-s*.5,y+s); ctx.lineTo(x-s*.5,y-s*.35); ctx.lineTo(x-s*.7,y-s*.2); ctx.closePath(); }
    else if(t==='folha'){ ctx.ellipse(x,y,s*.5,s,.6,0,P); }
    else if(t==='bola'){ ctx.arc(x,y,s*.8,0,P); }
    else if(t==='banana'){ ctx.moveTo(x-s,y-s*.3); ctx.quadraticCurveTo(x,y+s*1.2,x+s,y-s*.3); ctx.quadraticCurveTo(x,y+s*.5,x-s,y-s*.3); }
    else if(t==='papel'){ ctx.rect(x-s*.7,y-s,s*1.4,s*2); }
    else { ctx.ellipse(x,y+s*.4,s,s*.45,0,0,P); }
    ctx.fill(); ctx.stroke(); }
  function draw(){ const [ctx,w,h]=prep(cv), fs=Math.max(12,Math.min(15,w/44)); ctx.font=`700 ${fs}px ${css('--font-body')}`;
    const luz=[L.r,L.g,L.b]; ctx.fillStyle='#24242e'; ctx.fillRect(0,0,w,h);
    const lamp=[['r','#ff4f3a',w*.3],['g','#3fd06b',w*.5],['b','#3f7bff',w*.7]];
    lamp.forEach(([k,c,x])=>{ ctx.fillStyle=L[k]?c:'#333'; ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.arc(x,h*.1,h*.05,0,P); ctx.fill(); ctx.stroke();
      if(L[k]){ ctx.globalCompositeOperation='lighter'; const g=ctx.createRadialGradient(x,h*.1,0,x,h*.55,h*.6); g.addColorStop(0,c+'55'); g.addColorStop(1,c+'00'); ctx.fillStyle=g; ctx.beginPath(); ctx.moveTo(x,h*.1); ctx.lineTo(x-w*.3,h); ctx.lineTo(x+w*.3,h); ctx.fill(); ctx.globalCompositeOperation='source-over'; } });
    const s=Math.min(w/16,h*.13), y=h*.62;
    OBJ.forEach((o,i)=>{ const x=w*(i+.5)/OBJ.length, v=o.rf.map((r,j)=>r*luz[j]); forma(ctx,o.t,x,y,s,rgb(v)); ctx.fillStyle='#fff'; ctx.textAlign='center';
      o.n.split(' ').forEach((p,k)=>ctx.fillText(p,x,y+s*1.35+fs+k*(fs+2))); });
    ctx.textAlign='left'; ctx.fillStyle='#fff'; ctx.fillText('luz que chega: '+nome(luz),8,h*.22);
    const cam=OBJ[0].rf.map((r,j)=>r*luz[j]);
    q('leitura').innerHTML=`<span>Luz: <strong>${nome(luz)}</strong></span><span>A camisa vermelha reflete só o vermelho. Com essa luz, ela parece <strong>${nome(cam)}</strong>.</span><span>O objeto não "tem" a cor sozinho: depende da luz que chega e do que ele reflete.</span>`;
    root.querySelectorAll('[data-cr-luz]').forEach(b=>b.classList.toggle('primary',!!L[b.dataset.crLuz])); }
  root.querySelectorAll('[data-cr-luz]').forEach(b=>b.onclick=()=>{ const k=b.dataset.crLuz; L[k]=L[k]?0:1; draw(); });
  q('branca').onclick=()=>{ L.r=L.g=L.b=1; draw(); };
  new ResizeObserver(draw).observe(cv); draw();
});
})();
