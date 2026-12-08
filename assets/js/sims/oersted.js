/* =====================================================================
   oersted.js — campo magnético de correntes (fio reto e solenoide)
   Fio reto visto de cima (corrente entrando ou saindo do quadro): bússolas
   em volta; sem corrente, todas apontam para o norte da Terra; com corrente
   forte, giram e formam círculos em volta do fio (regra da mão direita).
   B do fio = μ₀·i/(2π·d), somado ao campo da Terra (cerca de 2,5 × 10⁻⁵ T,
   para cima no desenho). Solenoide visto de lado: campo forte e quase
   uniforme dentro (B = μ₀·N·i/L), parecido com o de um ímã em barra fora.
   Na página: [data-oersted] com canvas [data-oe-cena], botões
   [data-oe-modo="fio"|"bobina"], [data-oe-sent], range [data-oe-i] (A),
   saída [data-oe-o-i] e [data-oe-leitura].
   ===================================================================== */
document.querySelectorAll('[data-oersted]').forEach(root=>{
  const q=s=>root.querySelector('[data-oe-'+s+']'), cv=q('cena'), P=2*Math.PI, MU=4*Math.PI*1e-7, BT=2.5e-5;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let modo='fio', sent=1;
  const sci=x=>{ if(x===0) return '0'; const e=Math.floor(Math.log10(x)), m=x/Math.pow(10,e); return m.toLocaleString('pt-BR',{maximumFractionDigits:1})+' × 10'+String(e).replace('-','⁻').replace(/\d/g,d=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[d]); };
  function agulha(ctx,x,y,a,L){ ctx.fillStyle='#fff'; ctx.strokeStyle='#111'; ctx.lineWidth=1.5; ctx.beginPath(); ctx.arc(x,y,L*1.15,0,P); ctx.fill(); ctx.stroke(); ctx.save(); ctx.translate(x,y); ctx.rotate(a); ctx.fillStyle='#ff4f3a'; ctx.beginPath(); ctx.moveTo(L,0); ctx.lineTo(0,-L*.25); ctx.lineTo(0,L*.25); ctx.fill(); ctx.fillStyle='#2d5bff'; ctx.beginPath(); ctx.moveTo(-L,0); ctx.lineTo(0,-L*.25); ctx.lineTo(0,L*.25); ctx.fill(); ctx.restore(); }
  function draw(){ const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, h=r.height, fs=Math.max(12,Math.min(15,w/44)), i=+q('i').value;
    ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h); ctx.font=`700 ${fs}px ${css('--font-body')}`; const cx=w/2, cy=h/2;
    if(modo==='fio'){ const S=w/0.4; // quadro = 40 cm
      if(i>0){ ctx.strokeStyle='rgba(45,91,255,.35)'; ctx.lineWidth=1.5; [.03,.06,.1,.15].forEach(d=>{ ctx.beginPath(); ctx.arc(cx,cy,d*S,0,P); ctx.stroke(); }); }
      [.04,.08,.13].forEach((d,k)=>{ const n=[6,10,14][k]; for(let j=0;j<n;j++){ const a=j/n*P+.2, x=cx+d*S*Math.cos(a), y=cy+d*S*Math.sin(a); if(x<15||x>w-15||y<15||y>h-15) continue;
        const bw=MU*i/(2*Math.PI*d), tx=Math.sin(a)*sent, ty=-Math.cos(a)*sent; // tangente: anti-horário na tela para corrente saindo
        const bx=bw*tx, by=bw*ty-BT; agulha(ctx,x,y,Math.atan2(by,bx),w*.018); } });
      ctx.fillStyle='#c68642'; ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.arc(cx,cy,16,0,P); ctx.fill(); ctx.stroke(); ctx.fillStyle='#111';
      if(i>0){ if(sent>0){ ctx.beginPath(); ctx.arc(cx,cy,4,0,P); ctx.fill(); } else { ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(cx-7,cy-7); ctx.lineTo(cx+7,cy+7); ctx.moveTo(cx+7,cy-7); ctx.lineTo(cx-7,cy+7); ctx.stroke(); } }
      ctx.textAlign='left'; ctx.fillText(i===0?'fio sem corrente':(sent>0?'corrente saindo do quadro (•)':'corrente entrando no quadro (×)'),8,fs+4); ctx.fillText('↑ norte (campo da Terra)',8,h-8);
      const B4=MU*i/(2*Math.PI*0.04);
      q('leitura').innerHTML=i===0?'<span>Sem corrente, todas as bússolas apontam para o norte da Terra.</span>':`<span>A 4 cm do fio: B = μ₀i/(2πd) ≈ <strong>${sci(B4)} T</strong> (Terra: cerca de 2,5 × 10⁻⁵ T).</span><span>Bússolas formam círculos em volta do fio: sentido ${sent>0?'anti-horário':'horário'} (regra da mão direita). Longe do fio, o campo da Terra volta a dominar.</span>`; }
    else { const L=w*.5, x0=cx-L/2, x1=cx+L/2, R=h*.16, N=12;
      if(i>0){ ctx.strokeStyle='rgba(45,91,255,.4)'; ctx.lineWidth=1.5; [.25,.55,.85].forEach(f=>{ const y=R*f; ctx.beginPath(); ctx.moveTo(x0-20,cy-y); ctx.lineTo(x1+20,cy-y); ctx.bezierCurveTo(x1+R*4,cy-y-R*2.6,x0-R*4,cy-y-R*2.6,x0-20,cy-y); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x0-20,cy+y); ctx.lineTo(x1+20,cy+y); ctx.bezierCurveTo(x1+R*4,cy+y+R*2.6,x0-R*4,cy+y+R*2.6,x0-20,cy+y); ctx.stroke(); }); }
      ctx.strokeStyle='#c68642'; ctx.lineWidth=5; for(let k=0;k<N;k++){ const x=x0+L*(k+.5)/N; ctx.beginPath(); ctx.ellipse(x,cy,6,R,0,0,P); ctx.stroke(); }
      const dir=sent; [[cx,cy],[cx-L*.3,cy],[x1+w*.08,cy],[x0-w*.08,cy],[cx,cy-R*2.2],[cx,cy+R*2.2]].forEach(([x,y],k)=>{ let a; if(i===0) a=-Math.PI/2; else if(k<4) a=dir>0?0:Math.PI; else a=dir>0?Math.PI:0; agulha(ctx,x,y,a,w*.022); });
      ctx.fillStyle='#111'; ctx.textAlign='center'; if(i>0){ ctx.fillText(dir>0?'S':'N',x0-w*.16,cy+5); ctx.fillText(dir>0?'N':'S',x1+w*.16,cy+5); }
      ctx.textAlign='left'; ctx.fillText('solenoide (bobina): 500 voltas em 25 cm',8,fs+4);
      const B=MU*500*i/0.25; q('leitura').innerHTML=i===0?'<span>Sem corrente, a bobina não tem campo próprio: as bússolas apontam para o norte da Terra.</span>':`<span>Dentro: B = μ₀Ni/L ≈ <strong>${sci(B)} T</strong>, forte e quase uniforme.</span><span>Por fora, o campo parece o de um ímã em barra, com polo N numa ponta e S na outra. Com núcleo de ferro, vira um <strong>eletroímã</strong> ainda mais forte.</span>`; }
    q('o-i').textContent=i.toLocaleString('pt-BR')+' A'; root.querySelectorAll('[data-oe-modo]').forEach(b=>b.classList.toggle('primary',b.dataset.oeModo===modo)); }
  q('i').oninput=draw; q('sent').onclick=()=>{ sent*=-1; draw(); };
  root.querySelectorAll('[data-oe-modo]').forEach(b=>b.onclick=()=>{ modo=b.dataset.oeModo; draw(); });
  new ResizeObserver(draw).observe(cv); draw();
});
