/* =====================================================================
   cuba.js — cuba de ondas vista de cima (difração e interferência)
   Cores: claro = crista, escuro = vale, cinza médio = água calma.
   Modo "fenda": ondas planas chegam da esquerda numa barreira com uma
   abertura; à direita, a onda se espalha (difração). Modelo de Huygens:
   cada ponto da abertura vira uma fonte. Espalha mais quando a abertura é
   da ordem do comprimento de onda.
   Modo "duas fontes": duas fontes iguais em fase. Onde crista encontra
   crista, a onda fica maior (construtiva); onde crista encontra vale, a
   água fica calma (destrutiva): faixas cinzentas.
   Na página: [data-cuba] com canvas [data-cu-cena], botões
   [data-cu-modo="fenda"|"fontes"], range [data-cu-p] (abertura da fenda
   ou distância entre fontes, em comprimentos de onda), saída
   [data-cu-o-p], range [data-cu-l] (comprimento de onda), saída
   [data-cu-o-l], botão [data-cu-play] e [data-cu-leitura].
   ===================================================================== */
document.querySelectorAll('[data-cuba]').forEach(root=>{
  const q=s=>root.querySelector('[data-cu-'+s+']'), cv=q('cena'), P=2*Math.PI;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let modo='fenda', par=1, lam=18, t=0, run=true, last=null;
  const GW=240, GH=144, off=document.createElement('canvas'); off.width=GW; off.height=GH; const oc=off.getContext('2d'), img=oc.createImageData(GW,GH);
  const fmt=(x,d=1)=>x.toLocaleString('pt-BR',{maximumFractionDigits:d});
  let cacheKey='', AR=null, AI=null, fontesC=[];
  function prepara(){ const k=P/lam, xb=GW*.32; let fontes=[], peso=1;
    if(modo==='fenda'){ const ab=Math.max(2,par*lam), n=Math.max(2,Math.round(ab/1.5)); peso=(ab/n)/Math.sqrt(lam)*1.1; for(let i=0;i<n;i++) fontes.push([xb, GH/2-ab/2+ab*(i+.5)/n]); }
    else { const s2=par*lam; fontes=[[GW*.12,GH/2-s2/2],[GW*.12,GH/2+s2/2]]; }
    AR=new Float32Array(GW*GH); AI=new Float32Array(GW*GH);
    for(let y=0;y<GH;y++) for(let x=0;x<GW;x++){ let re=0, im=0; const i=y*GW+x;
      if(modo==='fenda'){ if(x<xb){ re=Math.cos(k*x); im=Math.sin(k*x); }
        else for(const [fx,fy] of fontes){ const r=Math.hypot(x-fx,y-fy)+.5, a=peso/Math.sqrt(r), ph=k*(r+xb); re+=a*Math.cos(ph); im+=a*Math.sin(ph); } }
      else for(const [fx,fy] of fontes){ const r=Math.hypot(x-fx,y-fy)+.5, a=3/Math.sqrt(r+6), ph=k*r; re+=a*Math.cos(ph); im+=a*Math.sin(ph); }
      AR[i]=re; AI[i]=im; }
    if(modo==='fenda'){ let m=0; const x1=Math.round(xb+2*lam); for(let y=0;y<GH;y++) for(let x=x1;x<GW;x++){ const i=y*GW+x; m=Math.max(m,Math.hypot(AR[i],AI[i])); }
      const g=Math.min(4,1.1/Math.max(m,1e-6)); for(let y=0;y<GH;y++) for(let x=Math.ceil(xb);x<GW;x++){ const i=y*GW+x; AR[i]*=g; AI[i]*=g; } }
    fontesC=fontes; }
  function campo(){ const key=modo+par+'_'+lam; if(key!==cacheKey){ prepara(); cacheKey=key; }
    const wt=t*P*0.8, c=Math.cos(wt), sn=Math.sin(wt), d=img.data, xb=GW*.32, ab=par*lam;
    for(let i=0;i<GW*GH;i++){ let u=AI[i]*c-AR[i]*sn; u=Math.max(-1.7,Math.min(1.7,u)); const v=Math.round(128+60*u), j=i*4; d[j]=v*0.45; d[j+1]=v*0.75; d[j+2]=Math.min(255,v*1.25); d[j+3]=255; }
    if(modo==='fenda'){ const xb2=Math.round(xb); for(let y=0;y<GH;y++){ if(Math.abs(y-GH/2)<ab/2) continue; for(let x=xb2-1;x<=xb2+1;x++){ const j=(y*GW+x)*4; d[j]=30; d[j+1]=30; d[j+2]=30; } } }
    oc.putImageData(img,0,0); return fontesC; }
  function draw(){ const fontes=campo(); const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, h=r.height, fs=Math.max(12,Math.min(15,w/42));
    ctx.imageSmoothingEnabled=true; ctx.drawImage(off,0,0,w,h); ctx.font=`700 ${fs}px ${css('--font-body')}`; const sx=w/GW, sy=h/GH;
    ctx.fillStyle='rgba(17,17,17,.7)'; ctx.fillRect(0,0,w,fs+10); ctx.fillStyle='#fff';
    if(modo==='fenda'){ ctx.fillText('ondas chegando →',8,fs+3); ctx.fillText('barreira com abertura',GW*.32*sx+10,fs+3); }
    else { ctx.fillText('duas fontes iguais',8,fs+3); fontes.forEach(([fx,fy])=>{ ctx.fillStyle='#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.arc(fx*sx,fy*sy,7,0,P); ctx.fill(); ctx.stroke(); });
      ctx.fillStyle='#fff'; ctx.fillText('faixas cinzentas: água calma (interferência destrutiva)',8,h-8); }
    q('leitura').innerHTML=modo==='fenda'
      ?`<span>abertura = <strong>${fmt(par)} λ</strong></span><span>${par<=1.5?'Abertura do tamanho do comprimento de onda: a onda se espalha muito (difração forte).':par<=3?'Abertura um pouco maior que λ: a onda ainda se abre bastante.':'Abertura bem maior que λ: a onda passa quase reta, espalhando pouco.'}</span>`
      :`<span>distância entre as fontes = <strong>${fmt(par)} λ</strong></span><span>Claro e escuro fortes: construtiva (crista com crista). Cinza parado: destrutiva (crista com vale).</span><span>Mais distância entre as fontes: mais faixas calmas.</span>`; }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts; if(run) t+=dt; draw(); requestAnimationFrame(loop); }
  function rotulos(){ q('o-p').textContent=fmt(par)+' λ'; q('o-l').textContent=lam<15?'curto':lam<22?'médio':'longo'; }
  root.querySelectorAll('[data-cu-modo]').forEach(b=>b.onclick=()=>{ modo=b.dataset.cuModo; root.querySelectorAll('[data-cu-modo]').forEach(x=>x.classList.toggle('primary',x===b));
    q('p-rot').textContent=modo==='fenda'?'Largura da abertura':'Distância entre as fontes'; par=modo==='fenda'?1:3; q('p').value=par; rotulos(); });
  q('p').oninput=()=>{ par=+q('p').value; rotulos(); };
  q('l').oninput=()=>{ lam=+q('l').value; rotulos(); };
  q('play').onclick=()=>{ run=!run; q('play').textContent=run?'❚❚ Pausar':'▶ Continuar'; };
  rotulos(); requestAnimationFrame(loop);
});
