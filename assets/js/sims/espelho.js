/* =====================================================================
   espelho.js — espelho plano visto de lado
   Modo "imagem": um objeto (seta) na frente do espelho e um olho. Raios
   saem do topo do objeto, refletem no espelho (ângulos iguais) e chegam
   ao olho; os prolongamentos tracejados se cruzam na imagem, atrás do
   espelho, à mesma distância. Modo "corpo inteiro": uma pessoa na frente
   do espelho; destacado o pedaço mínimo de espelho para ela se ver
   inteira (metade da altura), que não depende da distância.
   Escala: 1 m = S px. Na página: [data-espelho] com canvas [data-ep-cena],
   botões [data-ep-modo="img"|"corpo"], range [data-ep-d] (distância, m),
   saída [data-ep-o-d] e [data-ep-leitura].
   ===================================================================== */
document.querySelectorAll('[data-espelho]').forEach(root=>{
  const q=s=>root.querySelector('[data-ep-'+s+']'), cv=q('cena'), P=2*Math.PI;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let modo='img', D=1.5;
  const fmt=x=>x.toLocaleString('pt-BR',{maximumFractionDigits:2});
  function seta(ctx,x1,y1,x2,y2,cor,lw,tr){ ctx.strokeStyle=cor; ctx.fillStyle=cor; ctx.lineWidth=lw; ctx.setLineDash(tr?[6,5]:[]); ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x2,y2); ctx.stroke(); ctx.setLineDash([]);
    if(!tr){ const a=Math.atan2(y2-y1,x2-x1); ctx.beginPath(); ctx.moveTo(x2,y2); ctx.lineTo(x2-9*Math.cos(a-.4),y2-9*Math.sin(a-.4)); ctx.lineTo(x2-9*Math.cos(a+.4),y2-9*Math.sin(a+.4)); ctx.fill(); } }
  function pessoa(ctx,x,yc,H,S,cor,alfa){ ctx.globalAlpha=alfa; ctx.strokeStyle=cor; ctx.lineWidth=5; ctx.lineCap='round';
    const yh=yc-H*S; ctx.fillStyle=cor; ctx.beginPath(); ctx.arc(x,yh+.11*S,.11*S,0,P); ctx.fill();
    ctx.beginPath(); ctx.moveTo(x,yh+.22*S); ctx.lineTo(x,yc-.85*S); ctx.moveTo(x,yc-.85*S); ctx.lineTo(x-.12*S,yc); ctx.moveTo(x,yc-.85*S); ctx.lineTo(x+.12*S,yc); ctx.moveTo(x,yh+.35*S); ctx.lineTo(x-.2*S,yc-1.0*S); ctx.moveTo(x,yh+.35*S); ctx.lineTo(x+.2*S,yc-1.0*S); ctx.stroke(); ctx.globalAlpha=1; ctx.lineCap='butt'; }
  function draw(){ const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, h=r.height, fs=Math.max(12,Math.min(15,w/44));
    ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h);
    const S=Math.min(h*.4,w/7.5), xm=w*.5, yc=h*.88; ctx.strokeStyle='#999'; ctx.lineWidth=2; ctx.beginPath(); ctx.moveTo(0,yc); ctx.lineTo(w,yc); ctx.stroke();
    ctx.fillStyle='#ccc'; ctx.fillRect(xm+2,0,w-xm-2,yc); ctx.fillStyle='#777'; ctx.fillText('atrás do espelho (a luz não chega aqui)',xm+10,fs+4);
    ctx.fillStyle='#111'; ctx.fillText('frente',10,fs+4);
    if(modo==='img'){
      const xo=xm-D*S, xi=xm+D*S, ho=.9, ye=yc-1.6*S, xe=Math.max(12,xm-2.3*S);
      ctx.strokeStyle='#9fd4ff'; ctx.lineWidth=6; ctx.beginPath(); ctx.moveTo(xm,yc-2.2*S); ctx.lineTo(xm,yc); ctx.stroke();
      seta(ctx,xo,yc,xo,yc-ho*S,'#ff4f3a',4); seta(ctx,xi,yc,xi,yc-ho*S,'rgba(255,79,58,.45)',4);
      ctx.fillStyle='#ff4f3a'; ctx.textAlign='center'; ctx.fillText('objeto',xo,yc-ho*S-10); ctx.fillText('imagem (virtual)',xi,yc-ho*S-10);
      [ye-.25*S, ye+.2*S].forEach(yo=>{ const yt=yc-ho*S; const yy=(yt*(xe<xm?(xm-xe):1)+yo*(xm-xo))/((xm-xe)+(xm-xo)); // ponto no espelho
        const ym=yt+(yo-yt)*(xm-xo)/((xm-xo)+(xm-xe)); seta(ctx,xo,yt,xm,ym,'#ffb000',2.5); seta(ctx,xm,ym,xe,yo,'#ffb000',2.5); seta(ctx,xm,ym,xi,yt,'#ffb000',1.5,true); });
      ctx.fillStyle='#fff'; ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.ellipse(xe,ye,14,9,0,0,P); ctx.fill(); ctx.stroke(); ctx.fillStyle='#11a36a'; ctx.beginPath(); ctx.arc(xe+3,ye,5,0,P); ctx.fill();
      ctx.fillStyle='#111'; ctx.fillText('olho',xe,ye+26);
      ctx.strokeStyle='#2d5bff'; ctx.lineWidth=2; [[xo,xm],[xm,xi]].forEach(([a,b])=>{ ctx.beginPath(); ctx.moveTo(a,yc+12); ctx.lineTo(b,yc+12); ctx.stroke(); });
      ctx.fillStyle='#2d5bff'; ctx.fillText(fmt(D)+' m',(xo+xm)/2,yc+12+fs+2); ctx.fillText(fmt(D)+' m',(xm+xi)/2,yc+12+fs+2); ctx.textAlign='left';
      q('leitura').innerHTML=`<span>Os raios refletem com ângulos iguais e chegam ao olho.</span><span>Os prolongamentos (tracejados) se encontram atrás do espelho: a imagem é <strong>virtual</strong>, do mesmo tamanho e a <strong>${fmt(D)} m</strong> atrás, a mesma distância do objeto.</span>`; }
    else {
      const H=1.7, he=1.6, xp=xm-D*S, xi=xm+D*S, ytop=yc-H*S, yeye=yc-he*S;
      const yA=(ytop+yeye)/2, yB=(yeye+yc)/2;
      ctx.strokeStyle='#9fd4ff'; ctx.lineWidth=6; ctx.beginPath(); ctx.moveTo(xm,yc-2.2*S); ctx.lineTo(xm,yc); ctx.stroke();
      ctx.strokeStyle='#11a36a'; ctx.lineWidth=10; ctx.beginPath(); ctx.moveTo(xm,yA); ctx.lineTo(xm,yB); ctx.stroke();
      pessoa(ctx,xp,yc,H,S,'#2d5bff',1); pessoa(ctx,xi,yc,H,S,'#2d5bff',.35);
      seta(ctx,xp,ytop,xm,yA,'#ffb000',2.5); seta(ctx,xm,yA,xp+3,yeye,'#ffb000',2.5); seta(ctx,xp,yc,xm,yB,'#ffb000',2.5); seta(ctx,xm,yB,xp+3,yeye,'#ffb000',2.5);
      seta(ctx,xp,yeye,xi,ytop,'#ffb000',1.5,true); seta(ctx,xp,yeye,xi,yc,'#ffb000',1.5,true);
      ctx.fillStyle='#11a36a'; ctx.fillText('espelho mínimo: '+fmt((yB-yA)/S)+' m',xm+12,(yA+yB)/2);
      ctx.fillStyle='#111'; ctx.textAlign='center'; ctx.fillText('pessoa: 1,70 m (olhos a 1,60 m)',xp,yc+fs+6); ctx.textAlign='left';
      q('leitura').innerHTML=`<span>Pedaço de espelho necessário (verde): <strong>${fmt(H/2)} m</strong>, metade da altura.</span><span>Borda de baixo a <strong>${fmt(he/2)} m</strong> do chão (metade da altura dos olhos).</span><span>Mude a distância: o tamanho necessário <strong>não muda</strong>.</span>`; }
    q('o-d').textContent=fmt(D)+' m'; }
  q('d').oninput=()=>{ D=+q('d').value; draw(); };
  root.querySelectorAll('[data-ep-modo]').forEach(b=>b.onclick=()=>{ modo=b.dataset.epModo; root.querySelectorAll('[data-ep-modo]').forEach(x=>x.classList.toggle('primary',x===b)); draw(); });
  new ResizeObserver(draw).observe(cv); draw();
});
