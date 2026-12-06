/* =====================================================================
   vetores.js — soma e decomposição de vetores, arrastando as pontas
   Arraste a ponta de A (azul) e de B (vermelho). A resultante R = A + B
   aparece em preto (ponta com cauda). Botões ligam componentes x e y.
   Na página: [data-vetores] contendo canvas [data-v-cena], botões
   [data-v-comp], [data-v-preset="..."] e um elemento [data-v-leitura].
   Malha: 1 quadradinho = 1 unidade; as pontas encaixam em números inteiros.
   ===================================================================== */
document.querySelectorAll('[data-vetores]').forEach(root=>{
  const q=s=>root.querySelector('[data-v-'+s+']'), cv=q('cena');
  const P={mesmo:[[3,0],[2,0]],oposto:[[5,0],[-2,0]],perp:[[4,0],[0,3]],obliquo:[[3,2],[1,3]]};
  let A=[4,0],B=[0,3],comp=false,arr=null,G={};
  const fmt=n=>(Math.round(n*10)/10).toLocaleString('pt-BR');
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  function seta(ctx,x0,y0,x1,y1,cor,lw,trac){ const ang=Math.atan2(y1-y0,x1-x0), L=Math.hypot(x1-x0,y1-y0); if(L<2) return;
    ctx.strokeStyle=cor; ctx.fillStyle=cor; ctx.lineWidth=lw; ctx.setLineDash(trac?[8,6]:[]);
    ctx.beginPath(); ctx.moveTo(x0,y0); ctx.lineTo(x1-Math.cos(ang)*lw*2.5,y1-Math.sin(ang)*lw*2.5); ctx.stroke(); ctx.setLineDash([]);
    const h=lw*3.6; ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x1-h*Math.cos(ang-.45),y1-h*Math.sin(ang-.45)); ctx.lineTo(x1-h*Math.cos(ang+.45),y1-h*Math.sin(ang+.45)); ctx.closePath(); ctx.fill(); }
  function draw(){
    const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width,h=r.height;
    const u=Math.min(w/16,h/8.5), ox=w/2-u*1.5, oy=h-u*2.2; G={u,ox,oy};
    const X=x=>ox+x*u, Y=y=>oy-y*u;
    ctx.clearRect(0,0,w,h); ctx.strokeStyle=css('--sim-grid'); ctx.lineWidth=1;
    for(let i=-10;i<=10;i++){ ctx.beginPath(); ctx.moveTo(X(i),0); ctx.lineTo(X(i),h); ctx.stroke(); ctx.beginPath(); ctx.moveTo(0,Y(i)); ctx.lineTo(w,Y(i)); ctx.stroke(); }
    ctx.strokeStyle='#999'; ctx.lineWidth=2; ctx.beginPath(); ctx.moveTo(0,oy); ctx.lineTo(w,oy); ctx.moveTo(ox,0); ctx.lineTo(ox,h); ctx.stroke();
    const R=[A[0]+B[0],A[1]+B[1]], lw=Math.max(3,u*.13);
    seta(ctx,X(A[0]),Y(A[1]),X(R[0]),Y(R[1]),'#ff4f3a',lw*.6,true);
    seta(ctx,X(B[0]),Y(B[1]),X(R[0]),Y(R[1]),'#2d5bff',lw*.6,true);
    if(comp){ seta(ctx,X(0),Y(0),X(R[0]),Y(0),'#11a36a',lw*.8); seta(ctx,X(R[0]),Y(0),X(R[0]),Y(R[1]),'#11a36a',lw*.8); }
    seta(ctx,X(0),Y(0),X(A[0]),Y(A[1]),'#2d5bff',lw); seta(ctx,X(0),Y(0),X(B[0]),Y(B[1]),'#ff4f3a',lw);
    seta(ctx,X(0),Y(0),X(R[0]),Y(R[1]),'#111',lw*1.15);
    const fs=Math.max(13,u*.5); ctx.font=`800 ${fs}px ${css('--font-body')}`; ctx.textBaseline='middle';
    [[A,'A','#2d5bff'],[B,'B','#ff4f3a'],[R,'R','#111']].forEach(([v,n,c])=>{ ctx.fillStyle=c; ctx.fillText(n,X(v[0])+8,Y(v[1])-12); });
    ctx.fillStyle='#fff'; ctx.strokeStyle='#111'; ctx.lineWidth=2; [A,B].forEach(v=>{ ctx.beginPath(); ctx.arc(X(v[0]),Y(v[1]),Math.max(7,u*.22),0,7); ctx.fill(); ctx.stroke(); });
    const m=v=>Math.hypot(v[0],v[1]);
    q('leitura').innerHTML=`<span style="color:#2d5bff">|A| = ${fmt(m(A))}</span><span style="color:#ff4f3a">|B| = ${fmt(m(B))}</span><span><strong>|R| = ${fmt(m(R))}</strong></span><span>|A| + |B| = ${fmt(m(A)+m(B))}</span>`+(comp?`<span style="color:#11a36a">Rx = ${fmt(R[0])} · Ry = ${fmt(R[1])}</span>`:'');
  }
  function pos(e){ const r=cv.getBoundingClientRect(); return [(e.clientX-r.left-G.ox)/G.u,(G.oy-(e.clientY-r.top))/G.u]; }
  cv.addEventListener('pointerdown',e=>{ const p=pos(e), dA=Math.hypot(p[0]-A[0],p[1]-A[1]), dB=Math.hypot(p[0]-B[0],p[1]-B[1]);
    arr=Math.min(dA,dB)<1.2?(dA<=dB?A:B):null; if(arr){ cv.setPointerCapture(e.pointerId); e.preventDefault(); } });
  cv.addEventListener('pointermove',e=>{ if(!arr) return; const p=pos(e); arr[0]=Math.max(-6,Math.min(8,Math.round(p[0]))); arr[1]=Math.max(-3,Math.min(6,Math.round(p[1]))); draw(); });
  cv.addEventListener('pointerup',()=>arr=null);
  q('comp').onclick=()=>{ comp=!comp; q('comp').classList.toggle('primary',comp); draw(); };
  root.querySelectorAll('[data-v-preset]').forEach(b=>b.onclick=()=>{ const p=P[b.dataset.vPreset]; A=[...p[0]]; B=[...p[1]]; draw(); });
  window.addEventListener('resize',draw); document.addEventListener('slidechange',()=>requestAnimationFrame(draw));
  if(document.fonts) document.fonts.ready.then(draw); draw();
});
