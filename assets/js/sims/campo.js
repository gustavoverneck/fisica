/* =====================================================================
   campo.js — linhas de campo elétrico e carga de prova
   Configurações de cargas fixas (largura do quadro = 1 m; cargas de
   ±2 µC; placas = fileiras de cargas). Linhas de campo traçadas a partir
   das cargas positivas (ou chegando às negativas), seguindo E passo a passo.
   Toque/clique no quadro para mover a carga de prova (+): aparece o vetor E
   ali e o valor |E| = Σ k|Q|/d² somado vetorialmente.
   Linhas de campo NÃO são trajetórias: mostram a direção da força numa
   carga positiva parada em cada ponto.
   Na página: [data-campo] com canvas [data-cp-cena], botões
   [data-cp-conf="pos"|"neg"|"dipolo"|"duas"|"placas"] e [data-cp-leitura].
   ===================================================================== */
document.querySelectorAll('[data-campo]').forEach(root=>{
  const q=s=>root.querySelector('[data-cp-'+s+']'), cv=q('cena'), P=2*Math.PI, K=9e9, Q0=2e-6;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let conf='pos', cargas=[], prova={x:.75,y:.35}, W=1, H=1;
  function montar(){ const c=[]; if(conf==='pos') c.push([.5,.5,1]); else if(conf==='neg') c.push([.5,.5,-1]); else if(conf==='dipolo'){ c.push([.32,.5,1],[.68,.5,-1]); } else if(conf==='duas'){ c.push([.32,.5,1],[.68,.5,1]); }
    else { for(let i=0;i<17;i++){ c.push([.12+.76*i/16,.3,.25],[.12+.76*i/16,.7,-.25]); } } cargas=c; }
  function E(x,y){ let ex=0,ey=0; cargas.forEach(([cx,cy,s])=>{ const dx=(x-cx)*W, dy=(y-cy)*H, r2=dx*dx+dy*dy+1e-6, r=Math.sqrt(r2), e=K*Q0*s/r2; ex+=e*dx/r; ey+=e*dy/r; }); return [ex,ey]; }
  function draw(){ const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, h=r.height, fs=Math.max(12,Math.min(15,w/44)); W=1; H=h/w;
    ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h); ctx.font=`700 ${fs}px ${css('--font-body')}`;
    const temPos=cargas.some(c=>c[2]>0), sementes=[]; cargas.forEach(([cx,cy,s])=>{ if((temPos&&s>0)||(!temPos&&s<0)){ if(conf==='placas') return; const n=16; for(let k=0;k<n;k++){ const a=k/n*P; sementes.push([cx+.03*Math.cos(a),cy+.03*Math.sin(a)*w/h,s>0?1:-1]); } } });
    if(conf==='placas') for(let i=0;i<=12;i++) sementes.push([.16+.68*i/12,.33,1]);
    ctx.strokeStyle='#2d5bff'; ctx.fillStyle='#2d5bff'; ctx.lineWidth=2;
    sementes.forEach(([x0,y0,dir])=>{ let x=x0,y=y0, pts=[[x,y]];
      for(let i=0;i<600;i++){ const [ex,ey]=E(x,y), m=Math.hypot(ex,ey); if(m===0) break; x+=dir*.006*ex/m/W; y+=dir*.006*ey/m/H; pts.push([x,y]);
        if(x<-.02||x>1.02||y<-.02||y>1.02) break; if(cargas.some(([cx,cy,s])=>Math.hypot((x-cx)*w,(y-cy)*h)<10&&s*dir<0)) break; }
      ctx.beginPath(); pts.forEach(([px,py],i)=>i?ctx.lineTo(px*w,py*h):ctx.moveTo(px*w,py*h)); ctx.stroke();
      const mI=Math.floor(pts.length*.4); if(pts.length>8){ const [ax,ay]=pts[mI], [bx,by]=pts[mI+1]; const an=Math.atan2((by-ay)*h*dir,(bx-ax)*w*dir); const X=ax*w, Y=ay*h; ctx.beginPath(); ctx.moveTo(X+8*Math.cos(an),Y+8*Math.sin(an)); ctx.lineTo(X-6*Math.cos(an-.5),Y-6*Math.sin(an-.5)); ctx.lineTo(X-6*Math.cos(an+.5),Y-6*Math.sin(an+.5)); ctx.fill(); } });
    if(conf==='placas'){ [[.3,'#ff4f3a','+'],[.7,'#2d5bff','−']].forEach(([y,c,s])=>{ ctx.fillStyle=c; ctx.fillRect(w*.1,y*h-6,w*.8,12); ctx.strokeStyle='#111'; ctx.strokeRect(w*.1,y*h-6,w*.8,12); ctx.fillStyle='#fff'; ctx.textAlign='center'; for(let i=0;i<9;i++) ctx.fillText(s,w*(.14+.72*i/8),y*h+5); }); }
    else cargas.forEach(([cx,cy,s])=>{ ctx.fillStyle=s>0?'#ff4f3a':'#2d5bff'; ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.arc(cx*w,cy*h,14,0,P); ctx.fill(); ctx.stroke(); ctx.fillStyle='#fff'; ctx.textAlign='center'; ctx.font=`800 18px sans-serif`; ctx.fillText(s>0?'+':'−',cx*w,cy*h+6); ctx.font=`700 ${fs}px ${css('--font-body')}`; });
    // carga de prova
    const [ex,ey]=E(prova.x,prova.y), m=Math.hypot(ex,ey), px=prova.x*w, py=prova.y*h, L=Math.min(70,10+12*Math.log10(1+m/1e3));
    ctx.strokeStyle='#11a36a'; ctx.fillStyle='#11a36a'; ctx.lineWidth=4; if(m>0){ const an=Math.atan2(ey,ex); ctx.beginPath(); ctx.moveTo(px,py); ctx.lineTo(px+L*Math.cos(an),py+L*Math.sin(an)); ctx.stroke(); ctx.beginPath(); ctx.moveTo(px+(L+9)*Math.cos(an),py+(L+9)*Math.sin(an)); ctx.lineTo(px+L*Math.cos(an-.5)*.9,py+L*Math.sin(an-.5)*.9); ctx.lineTo(px+L*Math.cos(an+.5)*.9,py+L*Math.sin(an+.5)*.9); ctx.fill(); }
    ctx.fillStyle='#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.arc(px,py,8,0,P); ctx.fill(); ctx.stroke();
    ctx.fillStyle='#111'; ctx.textAlign='left'; ctx.fillText('toque para mover a carga de prova',8,h-8);
    const ex10=Math.floor(Math.log10(m||1)), man=(m/Math.pow(10,ex10)).toLocaleString('pt-BR',{maximumFractionDigits:1}), sup=n=>String(n).replace(/\d/g,d=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[d]);
    q('leitura').innerHTML=`<span>Campo na carga de prova: <strong>${man} × 10${sup(ex10)} N/C</strong> (seta verde).</span><span>Linhas ${conf==='placas'?'paralelas e igualmente espaçadas entre as placas: campo <strong>uniforme</strong>.':'mais juntas onde o campo é mais forte; saem do + e chegam ao −.'}</span><span>Uma carga negativa no mesmo ponto sentiria força no sentido <strong>oposto</strong>.</span>`;
    root.querySelectorAll('[data-cp-conf]').forEach(b=>b.classList.toggle('primary',b.dataset.cpConf===conf)); }
  cv.addEventListener('pointerdown',e=>{ const r=cv.getBoundingClientRect(); prova={x:(e.clientX-r.left)/r.width,y:(e.clientY-r.top)/r.height}; draw(); });
  root.querySelectorAll('[data-cp-conf]').forEach(b=>b.onclick=()=>{ conf=b.dataset.cpConf; montar(); draw(); });
  montar(); new ResizeObserver(draw).observe(cv); draw();
});
