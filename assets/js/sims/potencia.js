/* =====================================================================
   potencia.js — potência (escada) e rendimento (fluxo de energia)
   Modo "escada": uma pessoa de massa m sobe h = 12 m num tempo t.
     O trabalho contra o peso (m·g·h) não depende do tempo; a potência
     média (m·g·h/t) depende. g = 10 m/s².
   Modo "fluxo": uma máquina recebe a potência total; o rendimento η
     separa a parte útil da dissipada (larguras proporcionais).
   Na página: [data-potencia] com canvas [data-po-cena], botões
   [data-po-modo="escada|fluxo"], ranges [data-po-m], [data-po-t],
   [data-po-pt], [data-po-eta] (cada um dentro de .po-escada ou .po-fluxo),
   saídas [data-po-o-*], botão [data-po-play] e [data-po-leitura].
   ===================================================================== */
document.querySelectorAll('[data-potencia]').forEach(root=>{
  const q=s=>root.querySelector('[data-po-'+s+']'), cv=q('cena'), g=10, H=12;
  let modo='escada',m=60,T=30,Pt=1000,eta=.6,prog=1,run=false,last=null;
  const fmt=(n,c=0)=>(Math.abs(n)<.0005?0:n).toLocaleString('pt-BR',{maximumFractionDigits:c});
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  function draw(){ const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width,h=r.height; ctx.clearRect(0,0,w,h);
    root.querySelectorAll('.po-escada').forEach(e=>e.hidden=modo!=='escada'); root.querySelectorAll('.po-fluxo').forEach(e=>e.hidden=modo!=='fluxo');
    if(modo==='escada'){
      const n=12, base=h*.9, topo=h*.1, sx=w*.1, larg=w*.55/n, alt=(base-topo)/n;
      ctx.fillStyle='#c9b79c'; ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.moveTo(sx,base);
      for(let i=0;i<n;i++){ ctx.lineTo(sx+i*larg,base-(i+1)*alt); ctx.lineTo(sx+(i+1)*larg,base-(i+1)*alt); } ctx.lineTo(sx+n*larg,base); ctx.closePath(); ctx.fill(); ctx.stroke();
      const i=prog*n, px=sx+i*larg, py=base-Math.min(n,Math.ceil(i-1e-9)+0)*alt;
      ctx.fillStyle='#9fd4ff'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(px,py-alt*2.2,alt*.45,0,7); ctx.fill(); ctx.stroke(); ctx.fillRect(px-alt*.35,py-alt*1.75,alt*.7,alt*1.2); ctx.strokeRect(px-alt*.35,py-alt*1.75,alt*.7,alt*1.2);
      ctx.fillStyle='#111'; ctx.font=`700 ${Math.max(11,w/60)}px ${css('--font-body')}`; ctx.textAlign='left'; ctx.textBaseline='middle'; ctx.fillText('12 m',sx+n*larg+8,(base+topo)/2);
      const W=m*g*H, P=W/T, bw=w*.09, bx=w*.78, bh=h*.75, Pm=100*g*H/10;
      [[W*prog,m*g*H*1.0,'#ffd23f','Trabalho',fmt(W*prog/1000,1)+' kJ',bx],[P,Pm,'#ff4f3a','Potência',fmt(P)+' W',bx+bw*1.25]].forEach(([v,mx,c,rot,txt,x])=>{
        const hh=Math.min(1,v/mx)*bh; ctx.fillStyle=c; ctx.fillRect(x,base-hh,bw,hh); ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.strokeRect(x,base-bh,bw,bh);
        ctx.fillStyle='#111'; ctx.textAlign='center'; ctx.textBaseline='top'; ctx.font=`800 ${Math.max(10,bw*.2)}px ${css('--font-body')}`; ctx.fillText(rot,x+bw/2,base+3); ctx.textBaseline='bottom'; ctx.fillText(txt,x+bw/2,base-hh-2); });
      q('leitura').innerHTML=`<span>trabalho contra o peso = m·g·h = ${fmt(W)} J</span><span>tempo = ${T} s</span><span style="color:#ff4f3a"><strong>potência média = ${fmt(P)} W</strong></span>`;
    } else {
      const x0=w*.08, x1=w*.42, x2=w*.92, yc=h*.42, esc=(h*.5)/1000, lt=Pt*esc, lu=Pt*eta*esc, ld=lt-lu;
      ctx.fillStyle='#111'; ctx.fillRect(x0,yc-lt/2,x1-x0,lt);
      ctx.fillStyle='#11a36a'; ctx.beginPath(); ctx.moveTo(x1,yc-lt/2); ctx.lineTo(x2-20,yc-lt/2); ctx.lineTo(x2-20,yc-lt/2+lu); ctx.lineTo(x1,yc-lt/2+lu); ctx.fill();
      ctx.beginPath(); ctx.moveTo(x2-20,yc-lt/2-6); ctx.lineTo(x2,yc-lt/2+lu/2); ctx.lineTo(x2-20,yc-lt/2+lu+6); ctx.fill();
      const xc=x1+40, yb=h*.97; ctx.fillStyle='#bbb'; ctx.beginPath(); ctx.moveTo(x1,yc-lt/2+lu); ctx.quadraticCurveTo(xc+ld,yc-lt/2+lu,xc+ld,yb); ctx.lineTo(xc,yb); ctx.quadraticCurveTo(xc,yc+lt/2,x1,yc+lt/2); ctx.closePath(); ctx.fill();
      ctx.fillStyle='#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.fillRect(x1-22,yc-lt/2-14,44,lt+28); ctx.strokeRect(x1-22,yc-lt/2-14,44,lt+28);
      ctx.font=`800 ${Math.max(12,w/55)}px ${css('--font-body')}`; ctx.textBaseline='bottom'; ctx.textAlign='left'; ctx.fillStyle='#111';
      ctx.fillText('total: '+fmt(Pt)+' W',x0,yc-lt/2-6); ctx.fillStyle='#11a36a'; ctx.fillText('útil: '+fmt(Pt*eta)+' W',x1+30,yc-lt/2-6);
      ctx.fillStyle='#555'; ctx.textBaseline='middle'; ctx.fillText('dissipada (calor, som): '+fmt(Pt*(1-eta))+' W',x1+60+ld,h*.9);
      q('leitura').innerHTML=`<span>P<sub>total</sub> = ${fmt(Pt)} W</span><span style="color:#11a36a">P<sub>útil</sub> = ${fmt(Pt*eta)} W</span><span>P<sub>dissipada</sub> = ${fmt(Pt*(1-eta))} W</span><span><strong>η = P<sub>útil</sub>/P<sub>total</sub> = ${fmt(eta*100)}%</strong></span>`;
    } }
  function anim(ts){ if(!run) return; if(last===null) last=ts; prog=Math.min(1,prog+(ts-last)/1000/T*6); last=ts; if(prog>=1) run=false; draw(); if(run) requestAnimationFrame(anim); }
  root.querySelectorAll('[data-po-modo]').forEach(b=>b.onclick=()=>{ modo=b.dataset.poModo; root.querySelectorAll('[data-po-modo]').forEach(z=>z.classList.toggle('primary',z===b)); draw(); });
  [['m',' kg'],['t',' s'],['pt',' W'],['eta','%']].forEach(([n,u])=>{ const el=q(n); if(!el) return; el.oninput=()=>{ const v=+el.value; if(n==='m')m=v; if(n==='t')T=v; if(n==='pt')Pt=v; if(n==='eta')eta=v/100; q('o-'+n).textContent=v+u; draw(); }; });
  q('play').onclick=()=>{ prog=0; last=null; run=true; requestAnimationFrame(anim); };
  window.addEventListener('resize',draw); document.addEventListener('slidechange',()=>requestAnimationFrame(draw)); if(document.fonts) document.fonts.ready.then(draw); draw();
});
