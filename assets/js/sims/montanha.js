/* =====================================================================
   montanha.js — conservação da energia mecânica numa pista (skate ou carrinho)
   Escolha a pista (meia-pista em U ou montanha-russa), a altura de partida e
   se há atrito. Barras: energia potencial gravitacional, cinética, térmica
   (dissipada pelo atrito) e a total. Sem atrito, a mecânica se conserva.
   Física: movimento ao longo da curva y(x); aceleração tangencial = −g·sen α,
   menos uma desaceleração constante de atrito (0,8 m/s², valor ilustrativo).
   Massa de 50 kg; g = 10 m/s²; câmera lenta 2×.
   Na página: [data-montanha] com canvas [data-mo-cena], range [data-mo-h],
   saída [data-mo-o-h], botões [data-mo-pista="u|russa"], [data-mo-atrito],
   [data-mo-play], [data-mo-reset] e [data-mo-leitura].
   ===================================================================== */
document.querySelectorAll('[data-montanha]').forEach(root=>{
  const q=s=>root.querySelector('[data-mo-'+s+']'), cv=q('cena'), g=10, M=50, FAT=.8;
  const PISTAS={u:[[0,9.5],[10,0],[20,9.5]], russa:[[0,9.5],[8,0],[16,5],[22,1],[30,9.5]]};
  let tipo='u',H=8,atr=false,x=0,v=0,term=0,run=false,last=null;
  const pts=()=>PISTAS[tipo], L=()=>pts()[pts().length-1][0];
  function y(xx){ const p=pts(); for(let i=0;i<p.length-1;i++){ const [x0,y0]=p[i],[x1,y1]=p[i+1]; if(xx<=x1||i===p.length-2){ const t=Math.max(0,Math.min(1,(xx-x0)/(x1-x0))); return y0+(y1-y0)*(1-Math.cos(Math.PI*t))/2; } } return 0; }
  const dy=xx=>(y(xx+1e-3)-y(xx-1e-3))/2e-3;
  function xPartida(){ const [x0,y0]=pts()[0],[x1,y1]=pts()[1]; let a=x0,b=x1; for(let i=0;i<40;i++){ const m=(a+b)/2; if(y(m)>H) a=m; else b=m; } return (a+b)/2; }
  const fmt=n=>(Math.abs(n)<.05?0:Math.round(n*10)/10).toLocaleString('pt-BR');
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  function barra(ctx,bx,base,bw,alt,val,max,cor,rot){ const hh=Math.max(0,val/max)*alt; ctx.fillStyle=cor; ctx.fillRect(bx,base-hh,bw,hh); ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.strokeRect(bx,base-alt,bw,alt);
    ctx.fillStyle='#111'; ctx.font=`800 ${Math.max(10,bw*.28)}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='top'; ctx.fillText(rot,bx+bw/2,base+4);
    ctx.textBaseline='bottom'; ctx.font=`700 ${Math.max(9,bw*.22)}px ${css('--font-body')}`; ctx.fillText(Math.round(val/100)/10+' kJ',bx+bw/2,base-hh-2); }
  function draw(){
    const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width,h=r.height; ctx.clearRect(0,0,w,h);
    const pw=w*.68, base=h*.88, k=Math.min((pw-30)/L(), (h*.78)/10), X=xx=>15+xx*k, Y=yy=>base-yy*k;
    ctx.strokeStyle=css('--sim-grid'); ctx.lineWidth=1; ctx.fillStyle=css('--sim-muted'); ctx.font=`600 ${Math.max(10,w/90)}px ${css('--font-body')}`; ctx.textAlign='left'; ctx.textBaseline='bottom';
    for(let hh=0;hh<=10;hh+=2){ ctx.beginPath(); ctx.moveTo(X(0),Y(hh)); ctx.lineTo(X(L()),Y(hh)); ctx.stroke(); ctx.fillText(hh+' m',X(L())+4,Y(hh)+5); }
    ctx.beginPath(); ctx.moveTo(X(0),Y(0)-0); for(let i=0;i<=200;i++){ const xx=L()*i/200; ctx.lineTo(X(xx),Y(y(xx))); } ctx.lineTo(X(L()),base+10); ctx.lineTo(X(0),base+10); ctx.closePath();
    ctx.fillStyle=atr?'#c9b79c':'#cfe9ff'; ctx.fill(); ctx.strokeStyle='#111'; ctx.lineWidth=4; ctx.beginPath(); for(let i=0;i<=200;i++){ const xx=L()*i/200; i?ctx.lineTo(X(xx),Y(y(xx))):ctx.moveTo(X(xx),Y(y(xx))); } ctx.stroke();
    ctx.strokeStyle='#ff4f3a'; ctx.setLineDash([6,5]); ctx.lineWidth=2; ctx.beginPath(); ctx.moveTo(X(0),Y(H)); ctx.lineTo(X(L()),Y(H)); ctx.stroke(); ctx.setLineDash([]);
    const ang=Math.atan(dy(x)), px=X(x), py=Y(y(x)); ctx.save(); ctx.translate(px,py); ctx.rotate(-ang);
    ctx.fillStyle='#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.rect(-14,-20,28,16); ctx.fill(); ctx.stroke();
    ctx.fillStyle='#111'; ctx.beginPath(); ctx.arc(-8,-3,3.5,0,7); ctx.arc(8,-3,3.5,0,7); ctx.fill(); ctx.restore();
    const Ep=M*g*y(x), Ec=M*v*v/2, E0=M*g*H, bw=(w-pw-30)/4.6, bx=pw+14, alt=h*.7;
    barra(ctx,bx,base,bw,alt,Ep,E0,'#ffd23f','Epg'); barra(ctx,bx+bw*1.15,base,bw,alt,Ec,E0,'#ff4f3a','Ec');
    barra(ctx,bx+bw*2.3,base,bw,alt,term,E0,'#bbb','Térm.'); barra(ctx,bx+bw*3.45,base,bw,alt,Ep+Ec,E0,'#111','Mec.');
    q('leitura').innerHTML=`<span>altura = ${fmt(y(x))} m</span><span style="color:#ff4f3a">v = ${fmt(Math.abs(v))} m/s</span><span>E<sub>mec</sub> = ${fmt((Ep+Ec)/1000)} kJ</span>`+(atr?`<span>térmica = ${fmt(term/1000)} kJ</span>`:'')+`<span>total = ${fmt((Ep+Ec+term)/1000)} kJ</span>`;
  }
  function passo(dt){ const s=dy(x), cs=1/Math.sqrt(1+s*s), sn=s*cs; let a=-g*sn;
    if(atr){ if(Math.abs(v)>1e-3) a-=FAT*Math.sign(v); else if(Math.abs(g*sn)<=FAT){ v=0; return; } else a-=FAT*Math.sign(-sn); }
    const v1=v+a*dt; if(atr && v!==0 && Math.sign(v1)!==Math.sign(v)) { v=0; } else v=v1;
    const dx=v*cs*dt; term+= atr? M*FAT*Math.abs(v*dt):0; x=Math.max(0,Math.min(L(),x+dx));
    if(!atr){ const Ev=M*g*(H-y(x)); if(Ev>=0) v=Math.sign(v||1)*Math.sqrt(2*Ev/M); } }
  function anim(ts){ if(!run) return; if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000)/2; last=ts; for(let i=0;i<10;i++) passo(dt/10);
    if(atr && Math.abs(v)<1e-3 && Math.abs(dy(x))<.08 && term>0){ run=false; q('play').textContent='▶ De novo'; } draw(); if(run) requestAnimationFrame(anim); }
  function zerar(){ run=false; last=null; x=xPartida(); v=0; term=0; q('play').textContent='▶ Soltar'; draw(); }
  q('h').oninput=()=>{ H=+q('h').value; q('o-h').textContent=H+' m'; zerar(); };
  root.querySelectorAll('[data-mo-pista]').forEach(b=>b.onclick=()=>{ tipo=b.dataset.moPista; root.querySelectorAll('[data-mo-pista]').forEach(z=>z.classList.toggle('primary',z===b)); zerar(); });
  q('atrito').onclick=()=>{ atr=!atr; q('atrito').classList.toggle('primary',atr); zerar(); };
  q('play').onclick=()=>{ if(run){ run=false; q('play').textContent='▶ Continuar'; return; } if(q('play').textContent.includes('De novo')) zerar(); run=true; last=null; q('play').textContent='❚❚ Pausar'; requestAnimationFrame(anim); };
  q('reset').onclick=zerar;
  window.addEventListener('resize',draw); document.addEventListener('slidechange',()=>{ run=false; q('play').textContent='▶ Continuar'; requestAnimationFrame(draw); });
  if(document.fonts) document.fonts.ready.then(zerar); zerar();
});
