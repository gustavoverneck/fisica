/* =====================================================================
   potencial.js — mapa de potencial elétrico ("relevo") e equipotenciais
   Cores: vermelho = potencial alto, azul = baixo, claro = perto de zero.
   Linhas finas: equipotenciais (mesmo V). Toque para mover a sonda e ler
   V ali (V = Σ kQ/d; quadro de 1 m; cargas de ±2 nC; placas a ±100 V).
   Cargas positivas soltas "descem" para potencial menor, como bolas num
   relevo; negativas "sobem".
   Na página: [data-potencial] com canvas [data-pt-cena], botões
   [data-pt-conf="pos"|"neg"|"dipolo"|"placas"] e [data-pt-leitura].
   ===================================================================== */
document.querySelectorAll('[data-potencial]').forEach(root=>{
  const q=s=>root.querySelector('[data-pt-'+s+']'), cv=q('cena'), P=2*Math.PI, K=9e9, Q0=2e-9;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let conf='pos', sonda={x:.72,y:.35}; const GW=180, GH=110, off=document.createElement('canvas'); off.width=GW; off.height=GH;
  const oc=off.getContext('2d'), img=oc.createImageData(GW,GH);
  function cargas(){ return conf==='pos'?[[.5,.5,1]]:conf==='neg'?[[.5,.5,-1]]:conf==='dipolo'?[[.32,.5,1],[.68,.5,-1]]:[]; }
  function V(x,y,H){ if(conf==='placas'){ const yy=Math.max(.25,Math.min(.75,y)); return 100-200*(yy-.25)/.5; } let v=0; cargas().forEach(([cx,cy,s])=>{ const d=Math.max(.012,Math.hypot(x-cx,(y-cy)*H)); v+=K*Q0*s/d; }); return v; }
  function draw(){ const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, h=r.height, H=h/w, fs=Math.max(12,Math.min(15,w/44)), d=img.data, Vm=conf==='placas'?100:400, step=conf==='placas'?20:Vm/8;
    for(let j=0;j<GH;j++) for(let i=0;i<GW;i++){ const x=(i+.5)/GW, y=(j+.5)/GH, v=V(x,y,H), t=Math.max(-1,Math.min(1,v/Vm)), k=(j*GW+i)*4;
      const lv=Math.abs(v/step-Math.round(v/step))<.06&&Math.abs(v)>1;
      let R,G,B; if(t>=0){ R=255; G=255-170*t; B=255-190*t; } else { R=255+200*t; G=255+150*t; B=255; } if(lv){ R*=.55; G*=.55; B*=.55; }
      d[k]=R; d[k+1]=G; d[k+2]=B; d[k+3]=255; }
    oc.putImageData(img,0,0); ctx.imageSmoothingEnabled=true; ctx.drawImage(off,0,0,w,h); ctx.font=`700 ${fs}px ${css('--font-body')}`;
    if(conf==='placas'){ [[.25,'#ff4f3a','+100 V'],[.75,'#2d5bff','−100 V']].forEach(([y,c,t])=>{ ctx.fillStyle=c; ctx.fillRect(w*.08,y*h-5,w*.84,10); ctx.fillStyle='#111'; ctx.fillText(t,w*.08,y*h-10); }); }
    cargas().forEach(([cx,cy,s])=>{ ctx.fillStyle=s>0?'#ff4f3a':'#2d5bff'; ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.arc(cx*w,cy*h,13,0,P); ctx.fill(); ctx.stroke(); ctx.fillStyle='#fff'; ctx.textAlign='center'; ctx.font='800 17px sans-serif'; ctx.fillText(s>0?'+':'−',cx*w,cy*h+6); ctx.font=`700 ${fs}px ${css('--font-body')}`; });
    const vs=V(sonda.x,sonda.y,H); ctx.fillStyle='#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.arc(sonda.x*w,sonda.y*h,8,0,P); ctx.fill(); ctx.stroke();
    ctx.fillStyle='#111'; ctx.textAlign='left'; ctx.fillText('vermelho: potencial alto · azul: baixo · linhas: equipotenciais',8,h-8);
    q('leitura').innerHTML=`<span>Potencial na sonda: <strong>${Math.round(vs).toLocaleString('pt-BR')} V</strong></span><span>${conf==='placas'?'Entre as placas, o potencial cai de maneira uniforme: equipotenciais paralelas e igualmente espaçadas.':'Perto do + o potencial é alto; perto do −, baixo. Longe das cargas, perto de zero.'}</span><span>Ao longo de uma linha equipotencial, mover uma carga não exige trabalho.</span>`;
    root.querySelectorAll('[data-pt-conf]').forEach(b=>b.classList.toggle('primary',b.dataset.ptConf===conf)); }
  cv.addEventListener('pointerdown',e=>{ const r=cv.getBoundingClientRect(); sonda={x:(e.clientX-r.left)/r.width,y:(e.clientY-r.top)/r.height}; draw(); });
  root.querySelectorAll('[data-pt-conf]').forEach(b=>b.onclick=()=>{ conf=b.dataset.ptConf; draw(); });
  new ResizeObserver(draw).observe(cv); draw();
});
