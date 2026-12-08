/* =====================================================================
   corrente.js — circuito simples: deriva lenta, efeito imediato
   Bateria, fio e lâmpada num circuito retangular. Ao fechar a chave, a
   lâmpada acende na hora (o campo elétrico se estabelece no fio quase à
   velocidade da luz), mas cada elétron anda devagar (velocidade de deriva).
   Um elétron marcado mostra o quanto ele anda. Contador: carga que passou
   pela seção marcada e corrente i = ΔQ/Δt. Valores ilustrativos; a deriva
   real é ainda mais lenta (décimos de milímetro por segundo).
   Na página: [data-corrente] com canvas [data-cr2-cena], botão
   [data-cr2-chave], range [data-cr2-u] (V), saída [data-cr2-o-u],
   botões [data-cr2-sentido="real"|"conv"] e [data-cr2-leitura].
   ===================================================================== */
document.querySelectorAll('[data-corrente]').forEach(root=>{
  const q=s=>root.querySelector('[data-cr2-'+s+']'), cv=q('cena'), P=2*Math.PI;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let lig=false, U=6, sent='real', s=0, Q=0, t0=0, tl=0, last=null; const N=60, R=6;
  const per=(w,h)=>2*(w*.7+h*.6);
  function pos(u,w,h){ const x0=w*.15, y0=h*.2, W=w*.7, H=h*.6, L=2*(W+H); u=((u%L)+L)%L; if(u<W) return [x0+u,y0]; u-=W; if(u<H) return [x0+W,y0+u]; u-=H; if(u<W) return [x0+W-u,y0+H]; u-=W; return [x0,y0+H-u]; }
  function draw(){ const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, h=r.height, fs=Math.max(12,Math.min(15,w/44)), L=per(w,h);
    ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h); ctx.font=`700 ${fs}px ${css('--font-body')}`;
    const x0=w*.15, y0=h*.2, W=w*.7, H=h*.6; ctx.strokeStyle='#c68642'; ctx.lineWidth=10; ctx.strokeRect(x0,y0,W,H);
    // bateria (lado esquerdo)
    ctx.fillStyle='#fffaf0'; ctx.fillRect(x0-12,y0+H*.35,24,H*.3); ctx.strokeStyle='#111'; ctx.lineWidth=4; ctx.beginPath(); ctx.moveTo(x0-18,y0+H*.42); ctx.lineTo(x0+18,y0+H*.42); ctx.stroke(); ctx.lineWidth=7; ctx.beginPath(); ctx.moveTo(x0-10,y0+H*.58); ctx.lineTo(x0+10,y0+H*.58); ctx.stroke();
    ctx.fillStyle='#111'; ctx.textAlign='right'; ctx.fillText('+',x0-22,y0+H*.44); ctx.fillText('−',x0-22,y0+H*.62); ctx.fillText(U+' V',x0-22,y0+H*.53);
    // lâmpada (lado direito)
    const lx=x0+W, ly=y0+H/2; const brilho=lig?Math.min(1,U/12):0; if(brilho){ const g=ctx.createRadialGradient(lx,ly,4,lx,ly,60); g.addColorStop(0,`rgba(255,210,63,${brilho})`); g.addColorStop(1,'rgba(255,210,63,0)'); ctx.fillStyle=g; ctx.beginPath(); ctx.arc(lx,ly,60,0,P); ctx.fill(); }
    ctx.fillStyle=lig?'#ffd23f':'#eee'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(lx,ly,20,0,P); ctx.fill(); ctx.stroke(); ctx.textAlign='left'; ctx.fillStyle='#111'; ctx.fillText('lâmpada',lx+26,ly+5);
    // chave (topo)
    const cx=x0+W*.5; ctx.fillStyle='#fffaf0'; ctx.fillRect(cx-22,y0-8,44,16); ctx.strokeStyle='#111'; ctx.lineWidth=4; ctx.beginPath(); ctx.moveTo(cx-22,y0); ctx.lineTo(cx+(lig?22:14),lig?y0:y0-20); ctx.stroke(); ctx.textAlign='center'; ctx.fillText(lig?'chave fechada':'chave aberta',cx,y0-26);
    // seção de contagem (embaixo)
    const sx=x0+W*.5; ctx.strokeStyle='#11a36a'; ctx.lineWidth=2; ctx.setLineDash([4,3]); ctx.beginPath(); ctx.moveTo(sx,y0+H-18); ctx.lineTo(sx,y0+H+18); ctx.stroke(); ctx.setLineDash([]);
    // elétrons
    for(let i=0;i<N;i++){ const [ex,ey]=pos(i*L/N+s,w,h); ctx.fillStyle=i===7?'#ff4f3a':'#2d5bff'; ctx.beginPath(); ctx.arc(ex,ey,i===7?6:3.5,0,P); ctx.fill(); }
    // seta de sentido
    const dir=sent==='real'?1:-1; ctx.strokeStyle=sent==='real'?'#2d5bff':'#ff4f3a'; ctx.fillStyle=ctx.strokeStyle; ctx.lineWidth=3; const ay=y0+H+34, ax=x0+W*.3; ctx.beginPath(); ctx.moveTo(ax,ay); ctx.lineTo(ax+dir*60,ay); ctx.stroke(); ctx.beginPath(); ctx.moveTo(ax+dir*70,ay); ctx.lineTo(ax+dir*58,ay-7); ctx.lineTo(ax+dir*58,ay+7); ctx.fill();
    ctx.textAlign='left'; ctx.fillText(sent==='real'?'sentido real (elétrons)':'sentido convencional',ax+(dir>0?78:8),ay+5);
    const i=lig?U/6*0.5:0;
    { const _v=lig?`<span>A lâmpada acendeu <strong>na hora</strong>: todos os elétrons do fio começaram a andar juntos.</span><span>O elétron vermelho anda devagar: é a velocidade de deriva.</span><span>Carga que passou pela linha verde: <strong>${Q.toLocaleString('pt-BR',{maximumFractionDigits:1})} C</strong> em ${(tl).toLocaleString('pt-BR',{maximumFractionDigits:1})} s → i ≈ <strong>${i.toLocaleString('pt-BR',{maximumFractionDigits:2})} A</strong></span>`
      :'<span>Chave aberta: sem caminho fechado, <strong>não há corrente</strong>. Os elétrons existem no fio, mas não andam em conjunto.</span>'; const _n=performance.now(); if(_v!==root._lv && (_n-(root._lt||0)>250 || !root._lv)){ root._lv=_v; root._lt=_n; q('leitura').innerHTML=_v; } }
    q('chave').textContent=lig?'Abrir a chave':'Fechar a chave'; q('o-u').textContent=U+' V'; root.querySelectorAll('[data-cr2-sentido]').forEach(b=>b.classList.toggle('primary',b.dataset.cr2Sentido===sent)); }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts;
    if(lig){ const i=U/6*0.5; s-=dt*U*2.2; Q+=i*dt*4; tl+=dt*4; } draw(); requestAnimationFrame(loop); }
  q('chave').onclick=()=>{ lig=!lig; Q=0; tl=0; };
  q('u').oninput=()=>{ U=+q('u').value; Q=0; tl=0; };
  root.querySelectorAll('[data-cr2-sentido]').forEach(b=>b.onclick=()=>{ sent=b.dataset.cr2Sentido; });
  requestAnimationFrame(loop);
});
