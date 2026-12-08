/* =====================================================================
   bancada.js — banco óptico: espelhos esféricos e lentes delgadas
   Tipos: "concavo", "convexo" (espelhos) e "convergente", "divergente"
   (lentes). O objeto (seta vermelha) fica à esquerda, a uma distância p.
   Raios notáveis: paralelo ao eixo, pelo vértice/centro e pelo foco.
   Todos os raios refletidos/refratados passam pela imagem (ou seus
   prolongamentos, tracejados, quando a imagem é virtual).
   Equação de Gauss: 1/f = 1/p + 1/p'; aumento A = −p'/p.
   Convenção: f > 0 para côncavo e convergente; f < 0 para convexo e
   divergente; p' > 0 imagem real. |f| = 10 cm.
   Na página: [data-bancada] com canvas [data-bc-cena], botões
   [data-bc-tipo], range [data-bc-p] (cm), saída [data-bc-o-p] e
   [data-bc-leitura].
   ===================================================================== */
document.querySelectorAll('[data-bancada]').forEach(root=>{
  const q=s=>root.querySelector('[data-bc-'+s+']'), cv=q('cena'), P=2*Math.PI;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let tipo=(root.querySelector('[data-bc-tipo]')||{dataset:{bcTipo:'concavo'}}).dataset.bcTipo, p=25;
  const F0=10, h=5, fmt=x=>x.toLocaleString('pt-BR',{maximumFractionDigits:1});
  const espelho=()=>tipo==='concavo'||tipo==='convexo', fsinal=()=>(tipo==='concavo'||tipo==='convergente')?F0:-F0;
  function seta(ctx,x1,y1,x2,y2,cor,lw,tr){ ctx.strokeStyle=cor; ctx.fillStyle=cor; ctx.lineWidth=lw; ctx.setLineDash(tr?[6,5]:[]); ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x2,y2); ctx.stroke(); ctx.setLineDash([]);
    const a=Math.atan2(y2-y1,x2-x1); ctx.beginPath(); ctx.moveTo(x2,y2); ctx.lineTo(x2-10*Math.cos(a-.45),y2-10*Math.sin(a-.45)); ctx.lineTo(x2-10*Math.cos(a+.45),y2-10*Math.sin(a+.45)); ctx.fill(); }
  function linha(ctx,x1,y1,x2,y2,cor,lw,tr){ ctx.strokeStyle=cor; ctx.lineWidth=lw; ctx.setLineDash(tr?[6,5]:[]); ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x2,y2); ctx.stroke(); ctx.setLineDash([]); }
  function draw(){ const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, hh=r.height, fs=Math.max(12,Math.min(15,w/44));
    ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,hh);
    const f=fsinal(), x0=espelho()?w*.7:w*.5, cy=hh*.55, S=Math.min((x0-16)/42,hh*.045), X=x=>x0+x*S, Y=y=>cy-y*S;
    linha(ctx,0,cy,w,cy,'#999',1.5);
    // elemento
    ctx.strokeStyle='#2d5bff'; ctx.lineWidth=5; const H=hh*.42;
    if(espelho()){ const c=tipo==='concavo'?1:-1; ctx.beginPath(); ctx.moveTo(x0-c*12,cy-H); ctx.quadraticCurveTo(x0+c*12,cy,x0-c*12,cy+H); ctx.stroke();
      ctx.fillStyle='#555'; ctx.fillText(tipo==='concavo'?'espelho côncavo':'espelho convexo',x0+16,cy-H+fs); }
    else { ctx.fillStyle='#555'; ctx.fillText(tipo==='convergente'?'lente convergente':'lente divergente',x0+16,cy-H+fs); }
    ctx.strokeStyle='#2d5bff'; ctx.lineWidth=5;
    if(!espelho()){
      ctx.beginPath(); ctx.moveTo(x0,cy-H); ctx.lineTo(x0,cy+H); ctx.stroke(); const s=tipo==='convergente'?1:-1;
      [[cy-H,-1],[cy+H,1]].forEach(([y,d])=>{ ctx.beginPath(); ctx.moveTo(x0-10,y-d*10*s); ctx.lineTo(x0,y); ctx.lineTo(x0+10,y-d*10*s); ctx.stroke(); }); }
    // focos
    const pts=espelho()?[[-f,'F'],[-2*f,'C']]:[[-f,'F'],[f,"F'"],[-2*f,'2F'],[2*f,"2F'"]];
    pts.forEach(([x,n])=>{ if(Math.abs(X(x)-w/2)>w/2) return; ctx.fillStyle='#111'; ctx.beginPath(); ctx.arc(X(x),cy,4,0,P); ctx.fill(); ctx.textAlign='center'; ctx.fillText(n,X(x),cy+fs+6); }); ctx.textAlign='left';
    // objeto
    seta(ctx,X(-p),cy,X(-p),Y(h),'#ff4f3a',4); ctx.fillStyle='#ff4f3a'; ctx.textAlign='center'; ctx.fillText('objeto',X(-p),Y(h)-10); ctx.textAlign='left';
    const inf=Math.abs(p-f)<0.05;
    const pl=inf?Infinity:1/(1/f-1/p), A=inf?Infinity:-pl/p, xi=espelho()?-pl:pl, yi=A*h;
    const hits=[h, 0, -h*f/(p-f)], cores=['#ffb000','#11a36a','#c94fd6'];
    hits.forEach((yh,k)=>{ if(!isFinite(yh)||Math.abs(yh*S)>H*1.6) return;
      const ox=X(-p), oy=Y(h), hx=X(0), hy=Y(yh); linha(ctx,ox,oy,hx,hy,cores[k],2.5);
      let dx,dy;
      if(inf){ dx=(espelho()?-p:p)*S; dy=h*S; }
      else if(pl>0){ dx=X(xi)-hx; dy=Y(yi)-hy; }
      else { dx=hx-X(xi); dy=hy-Y(yi); linha(ctx,hx,hy,X(xi),Y(yi),cores[k],1.5,true); }
      const L=Math.hypot(dx,dy)||1, ext=w*1.2; const ex=hx+dx/L*ext, ey=hy+dy/L*ext; linha(ctx,hx,hy,ex,ey,cores[k],2.5); });
    let txt;
    if(inf){ txt=`<span>Objeto no foco: os raios saem <strong>paralelos</strong> e não se encontram. Imagem no infinito (imprópria).</span>`; }
    else { if(Math.abs(X(xi))<w*3) { seta(ctx,X(xi),cy,X(xi),Y(yi),pl>0?'#ff4f3a':'rgba(255,79,58,.45)',4); ctx.fillStyle='#ff4f3a'; ctx.textAlign='center'; ctx.fillText(pl>0?'imagem real':'imagem virtual',X(xi),(yi>0?Y(yi)-10:Y(yi)+fs+6)); ctx.textAlign='left'; }
      const nat=pl>0?'real':'virtual', ori=A>0?'direita':'invertida', tam=Math.abs(Math.abs(A)-1)<0.05?'do mesmo tamanho':Math.abs(A)>1?'maior':'menor';
      txt=`<span>p = ${fmt(p)} cm · p' = ${fmt(pl)} cm · A = ${fmt(A)}</span><span>Imagem <strong>${nat}</strong>, <strong>${ori}</strong> e <strong>${tam}</strong>.</span><span>${pl>0?(espelho()?'Fica na frente do espelho: pode ser projetada numa tela.':'Fica do outro lado da lente: pode ser projetada numa tela.'):(espelho()?'Fica "atrás" do espelho: só vista olhando nele.':'Fica do mesmo lado do objeto: só vista olhando pela lente.')}</span>`; }
    ctx.fillStyle='#555'; ctx.fillText('raios: paralelo ao eixo (laranja), '+(espelho()?'pelo vértice':'pelo centro')+' (verde), pelo foco (roxo)',8,fs+4);
    q('leitura').innerHTML=txt; q('o-p').textContent=fmt(p)+' cm'; }
  q('p').oninput=()=>{ p=+q('p').value; draw(); };
  root.querySelectorAll('[data-bc-tipo]').forEach(b=>b.onclick=()=>{ tipo=b.dataset.bcTipo; root.querySelectorAll('[data-bc-tipo]').forEach(x=>x.classList.toggle('primary',x===b)); draw(); });
  new ResizeObserver(draw).observe(cv); draw();
});
