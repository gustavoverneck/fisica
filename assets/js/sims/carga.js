/* =====================================================================
   carga.js — condutor × isolante na presença de um bastão carregado
   Duas placas: metal (elétrons livres, que andam pela placa toda) e
   plástico (cada elétron preso ao seu átomo; só se desloca um pouco).
   Um bastão carregado (negativo ou positivo) fica à esquerda. No metal,
   os elétrons livres migram (repelidos ou atraídos) e as pontas ficam
   com cargas opostas; no plástico, cada átomo só se polariza. O total
   continua neutro: nada é criado. Modelo qualitativo.
   Na página: [data-carga] com canvas [data-ca-cena], botões
   [data-ca-bastao="0"|"-1"|"1"] e [data-ca-leitura].
   ===================================================================== */
document.querySelectorAll('[data-carga]').forEach(root=>{
  const q=s=>root.querySelector('[data-ca-'+s+']'), cv=q('cena'), P=2*Math.PI;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let b=0, last=null, ele=[], ions=[];
  for(let i=0;i<8;i++) for(let j=0;j<4;j++) ions.push({fx:(i+.5)/8, fy:(j+.5)/4});
  ions.forEach(io=>ele.push({x:io.fx+(Math.random()-.5)*.1, y:io.fy+(Math.random()-.5)*.1, vx:(Math.random()-.5)*.3, vy:(Math.random()-.5)*.3}));
  function step(dt){ ele.forEach(e=>{ e.vx+=(Math.random()-.5)*dt*3 + (b===0?0:-b*dt*1.5*(1-e.x*.3)); e.vy+=(Math.random()-.5)*dt*3; e.vx*=.97; e.vy*=.97;
      const mean=0.5-b*0; e.x+=e.vx*dt; e.y+=e.vy*dt; if(e.x<.03){e.x=.03;e.vx=Math.abs(e.vx);} if(e.x>.97){e.x=.97;e.vx=-Math.abs(e.vx);} if(e.y<.05){e.y=.05;e.vy=Math.abs(e.vy);} if(e.y>.95){e.y=.95;e.vy=-Math.abs(e.vy);} });
    if(b===0){ ele.forEach(e=>{ e.vx+=(.5-e.x)*dt*.4; }); } }
  function draw(){ const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, h=r.height, fs=Math.max(12,Math.min(15,w/44));
    ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h);
    // bastão
    const bx=w*.03, bw=w*.07; ctx.fillStyle=b===0?'#ddd':b<0?'#9fc3ff':'#ffb3a8'; ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.roundRect(bx,h*.12,bw,h*.76,10); ctx.fill(); ctx.stroke();
    ctx.fillStyle='#111'; ctx.textAlign='center'; if(b!==0) for(let k=0;k<6;k++) ctx.fillText(b<0?'−':'+',bx+bw/2,h*.2+k*h*.11);
    ctx.fillText('bastão',bx+bw/2,h*.96);
    const placas=[['METAL (condutor)',w*.16,true],['PLÁSTICO (isolante)',w*.59,false]], pw=w*.36, ph=h*.66, py=h*.18;
    placas.forEach(([nome,px,metal])=>{ ctx.fillStyle=metal?'#e6e6ee':'#fff3c4'; ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.fillRect(px,py,pw,ph); ctx.strokeRect(px,py,pw,ph);
      ctx.fillStyle='#111'; ctx.textAlign='center'; ctx.fillText(nome,px+pw/2,py-8);
      const R=Math.min(pw/22,ph/12);
      ions.forEach((io,i)=>{ const x=px+io.fx*pw, y=py+io.fy*ph; ctx.fillStyle='#ff4f3a'; ctx.beginPath(); ctx.arc(x,y,R,0,P); ctx.fill(); ctx.fillStyle='#fff'; ctx.fillText('+',x,y+fs*.35);
        if(!metal){ const ex=x+R*1.8*(b===0?Math.cos(performance.now()/300+i):-b*1.3+.3*Math.cos(performance.now()/300+i)), ey=y+R*1.8*Math.sin(performance.now()/300+i)*(b===0?1:.4);
          ctx.fillStyle='#2d5bff'; ctx.beginPath(); ctx.arc(ex,ey,R*.6,0,P); ctx.fill(); ctx.fillStyle='#fff'; ctx.fillText('−',ex,ey+fs*.33); } });
      if(metal) ele.forEach(e=>{ const x=px+e.x*pw, y=py+e.y*ph; ctx.fillStyle='#2d5bff'; ctx.beginPath(); ctx.arc(x,y,R*.6,0,P); ctx.fill(); ctx.fillStyle='#fff'; ctx.fillText('−',x,y+fs*.33); });
    });
    ctx.textAlign='left'; ctx.fillStyle='#555'; ctx.fillText('vermelho (+): núcleo do átomo · azul (−): elétron',w*.16,h-6);
    const esq=ele.filter(e=>e.x<.5).length;
    q('leitura').innerHTML=b===0?'<span>Sem bastão: elétrons espalhados; as duas placas estão <strong>neutras</strong>.</span><span>No metal, os elétrons livres passeiam pela placa toda.</span>'
      :`<span>Bastão ${b<0?'negativo: repele':'positivo: atrai'} os elétrons.</span><span>Metal: os elétrons livres ${b<0?'fogem para a direita':'correm para a esquerda'} (${esq} de ${ele.length} na metade esquerda). As pontas ficam com cargas opostas.</span><span>Plástico: cada elétron só se desloca um pouco perto do seu átomo.</span><span>Total de cada placa: continua <strong>neutro</strong>.</span>`; }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts; step(dt); draw(); requestAnimationFrame(loop); }
  root.querySelectorAll('[data-ca-bastao]').forEach(bt=>bt.onclick=()=>{ b=+bt.dataset.caBastao; root.querySelectorAll('[data-ca-bastao]').forEach(x=>x.classList.toggle('primary',x===bt)); });
  requestAnimationFrame(loop);
});
