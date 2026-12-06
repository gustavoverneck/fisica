/* =====================================================================
   impulso.js — mesma variação da quantidade de movimento, tempos diferentes
   Um carrinho de massa m bate a v e para. Contra um muro rígido o contato
   dura pouco; contra uma barreira macia (como um airbag), dura mais.
   O gráfico força × tempo mostra pulsos com a MESMA área (impulso = ΔQ):
   quanto mais longo, menor a força. Pulso modelado como meia senoide.
   Na página: [data-impulso] com canvas [data-i-cena], canvas [data-i-graf],
   ranges [data-i-m], [data-i-v], saídas [data-i-o-m|o-v], botões
   [data-i-tipo="duro|macio"], [data-i-bate], [data-i-leitura].
   Tempos de contato ilustrativos: 0,02 s (duro) e 0,20 s (macio).
   ===================================================================== */
document.querySelectorAll('[data-impulso]').forEach(root=>{
  const q=s=>root.querySelector('[data-i-'+s+']'), cv=q('cena'), gf=q('graf'), DT={duro:.02,macio:.2};
  let m=60,v=10,tipo='duro',hist={duro:false,macio:false},t=-1,last=null,run=false;
  const fmt=(n,c=1)=>(Math.abs(n)<.0005?0:n).toLocaleString('pt-BR',{maximumFractionDigits:c});
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const Q=()=>m*v, Fmed=tp=>Q()/DT[tp], Fmax=tp=>Math.PI*Q()/(2*DT[tp]);
  function fit(c){ const r=c.getBoundingClientRect(),d=window.devicePixelRatio||1; c.width=Math.max(1,Math.round(r.width*d)); c.height=Math.max(1,Math.round(r.height*d)); const ctx=c.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); return [ctx,r.width,r.height]; }
  function draw(){ let [ctx,w,h]=fit(cv); ctx.clearRect(0,0,w,h);
    const chao=h*.72, wall=w*.8, dur=DT[tipo]; let cx, sq=0;
    if(t<0) cx=w*.25; else if(t<0.6) cx=w*.25+(wall-w*.25-40)*t/0.6; else { const tc=Math.min(dur,(t-.6)*dur/ .6); sq=(1-Math.cos(Math.PI*tc/dur))/2; cx=wall-40+ (tipo==='macio'?sq*w*.08:sq*2); }
    ctx.fillStyle='#555'; ctx.fillRect(0,chao,w,8);
    if(tipo==='duro'){ ctx.fillStyle='#999'; ctx.fillRect(wall,chao-h*.45,24,h*.45); ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.strokeRect(wall,chao-h*.45,24,h*.45); }
    else { const esp=w*.1*(1-(tipo==='macio'?sq*.8:0)); ctx.fillStyle='#ffb3a8'; ctx.beginPath(); ctx.ellipse(wall+12-esp/2+w*.05,chao-h*.2,Math.max(8,esp/2+6),h*.2,0,0,7); ctx.fill(); ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.stroke(); ctx.fillStyle='#999'; ctx.fillRect(wall+w*.08,chao-h*.45,20,h*.45); }
    ctx.fillStyle='#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.fillRect(cx-60,chao-40,60,32); ctx.strokeRect(cx-60,chao-40,60,32);
    ctx.fillStyle='#111'; ctx.beginPath(); ctx.arc(cx-46,chao-6,7,0,7); ctx.arc(cx-14,chao-6,7,0,7); ctx.fill();
    ctx.font=`800 ${Math.max(12,w/55)}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='top'; ctx.fillText(tipo==='duro'?'muro rígido':'barreira macia',wall+20,chao+12);
    q('leitura').innerHTML=`<span>Q = m·v = ${fmt(Q(),0)} kg·m/s</span><span><strong>impulso = ΔQ = ${fmt(Q(),0)} N·s</strong></span><span>Δt = ${fmt(DT[tipo],2)} s</span><span style="color:#ff4f3a"><strong>força média = ${fmt(Fmed(tipo)/1000,1)} kN</strong></span>`;
    graf(); }
  function graf(){ let [ctx,w,h]=fit(gf); ctx.clearRect(0,0,w,h); const L=44,B=24,T=22, tm=.25, fm=Fmax('duro')*1.1||1, X=s=>L+(w-L-8)*s/tm, Y=f=>h-B-(h-B-T)*f/fm;
    ctx.font=`700 ${Math.max(11,Math.min(15,w/30))}px ${css('--font-body')}`; ctx.fillStyle='#111'; ctx.textAlign='left'; ctx.textBaseline='top'; ctx.fillText('força (kN) × tempo (s): áreas iguais',L,2);
    ctx.font=`600 ${Math.max(10,Math.min(13,w/40))}px ${css('--font-body')}`; ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.moveTo(L,T); ctx.lineTo(L,h-B); ctx.lineTo(w-4,h-B); ctx.stroke();
    ctx.fillStyle=css('--sim-muted'); ctx.textAlign='center'; for(let s=0;s<=.25;s+=.05) ctx.fillText(fmt(s,2),X(s),h-B+3);
    ctx.textAlign='right'; ctx.textBaseline='middle'; ctx.fillText(fmt(fm/1000,0),L-4,Y(fm)); ctx.fillText('0',L-4,Y(0));
    [['duro','#111'],['macio','#ff4f3a']].forEach(([tp,cor])=>{ if(!hist[tp]&&!(tp===tipo&&t>=.6)) return; const dur=DT[tp], fim=(tp===tipo&&t>=.6&&t<1.2)?Math.min(dur,(t-.6)*dur/.6):dur;
      ctx.fillStyle=cor==='#111'?'rgba(17,17,17,.15)':'rgba(255,79,58,.25)'; ctx.strokeStyle=cor; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(X(0),Y(0));
      for(let i=0;i<=80;i++){ const s=fim*i/80; ctx.lineTo(X(s),Y(Fmax(tp)*Math.sin(Math.PI*s/dur))); } ctx.lineTo(X(fim),Y(0)); ctx.closePath(); ctx.fill(); ctx.stroke(); }); }
  function anim(ts){ if(!run) return; if(last===null) last=ts; t+=Math.min(.05,(ts-last)/1000); last=ts; if(t>=1.2){ run=false; hist[tipo]=true; } draw(); if(run) requestAnimationFrame(anim); }
  q('m').oninput=()=>{ m=+q('m').value; q('o-m').textContent=m+' kg'; hist={duro:false,macio:false}; t=-1; draw(); };
  q('v').oninput=()=>{ v=+q('v').value; q('o-v').textContent=v+' m/s'; hist={duro:false,macio:false}; t=-1; draw(); };
  root.querySelectorAll('[data-i-tipo]').forEach(b=>b.onclick=()=>{ tipo=b.dataset.iTipo; root.querySelectorAll('[data-i-tipo]').forEach(z=>z.classList.toggle('primary',z===b)); t=-1; draw(); });
  q('bate').onclick=()=>{ t=0; last=null; run=true; requestAnimationFrame(anim); };
  window.addEventListener('resize',draw); document.addEventListener('slidechange',()=>requestAnimationFrame(draw)); if(document.fonts) document.fonts.ready.then(draw); draw();
});
