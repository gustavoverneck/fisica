/* =====================================================================
   energia-formas.js — energia cinética e energias potenciais, com barras
   [data-ecin]: carro com velocidade v (km/h) e massa m. Barra de energia
     cinética (kJ) e distância de frenagem, supondo desaceleração de 7 m/s²
     (pista seca, valor escolar): d = v²/(2·7). Botão "frear" anima a parada.
     Filhos: canvas [data-k-cena], ranges [data-k-v], [data-k-m], saídas
     [data-k-o-v|o-m], botões [data-k-frear], [data-k-reset], [data-k-leitura].
   [data-epot]: caixa numa altura h (gravitacional) e mola comprimida x
     (elástica). "Soltar a caixa" mostra a energia potencial virando cinética.
     Filhos: canvas [data-p-cena], ranges [data-p-h], [data-p-m], [data-p-x],
     [data-p-k], saídas [data-p-o-*], botões [data-p-solta], [data-p-reset],
     [data-p-leitura]. g = 10 m/s².
   ===================================================================== */
(function(){
const fmt=(n,c=1)=>(Math.abs(n)<.0005?0:n).toLocaleString('pt-BR',{maximumFractionDigits:c});
const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
function fit(c){ const r=c.getBoundingClientRect(),d=window.devicePixelRatio||1; c.width=Math.max(1,Math.round(r.width*d)); c.height=Math.max(1,Math.round(r.height*d)); const ctx=c.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); return [ctx,r.width,r.height]; }
function barra(ctx,x,y0,larg,alt,frac,cor,rot,val){ ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.strokeRect(x,y0-alt,larg,alt);
  const hh=Math.max(0,Math.min(1,frac))*alt; ctx.fillStyle=cor; ctx.fillRect(x,y0-hh,larg,hh); ctx.strokeRect(x,y0-alt,larg,alt);
  ctx.fillStyle='#111'; ctx.font=`800 ${Math.max(11,larg*.3)}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='top'; ctx.fillText(rot,x+larg/2,y0+4);
  ctx.textBaseline='bottom'; ctx.font=`700 ${Math.max(10,larg*.24)}px ${css('--font-body')}`; ctx.fillText(val,x+larg/2,y0-hh-3); }

document.querySelectorAll('[data-ecin]').forEach(root=>{
  const q=s=>root.querySelector('[data-k-'+s+']'), cv=q('cena'), DES=7;
  let vk=40,m=1000,pos=0,vat=null,last=null,run=false;
  const v=()=>vk/3.6, Ec=()=>m*v()*v()/2, dfr=()=>v()*v()/(2*DES), EMAX=2000*(120/3.6)**2/2;
  function draw(){ let [ctx,w,h]=fit(cv); ctx.clearRect(0,0,w,h);
    const pw=w*.74, estr=h*.62, k=(pw-40)/90, X=d=>20+d*k;
    ctx.fillStyle='#555'; ctx.fillRect(0,estr-22,pw,44); ctx.strokeStyle='#fff'; ctx.setLineDash([12,10]); ctx.lineWidth=2; ctx.beginPath(); ctx.moveTo(0,estr); ctx.lineTo(pw,estr); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle='#111'; ctx.font=`600 ${Math.max(10,w/80)}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='top';
    for(let d=0;d<=90;d+=15) ctx.fillText(d+' m',X(d),estr+26);
    const D=dfr(); ctx.fillStyle='rgba(255,79,58,.25)'; ctx.fillRect(X(0),estr-22,Math.min(X(D),pw)-X(0),44);
    ctx.strokeStyle='#ff4f3a'; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(Math.min(X(D),pw),estr-30); ctx.lineTo(Math.min(X(D),pw),estr+22); ctx.stroke();
    ctx.fillStyle='#ff4f3a'; ctx.font=`800 ${Math.max(12,w/60)}px ${css('--font-body')}`; ctx.textBaseline='bottom'; ctx.fillText('frenagem: '+fmt(D,0)+' m',Math.min(X(D),pw-60),estr-32);
    const cx=X(pos); ctx.fillStyle=css('--sim-car')||'#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.rect(cx-30,estr-16,30,18); ctx.fill(); ctx.stroke();
    const E=vat===null?Ec():m*vat*vat/2;
    barra(ctx,w*.82,h*.86,w*.12,h*.72,E/EMAX,'#ffd23f','Ec',fmt(E/1000,0)+' kJ');
    q('leitura').innerHTML=`<span>v = ${vk} km/h = ${fmt(v())} m/s</span><span><strong>E<sub>c</sub> = m·v²/2 = ${fmt(Ec()/1000,0)} kJ</strong></span><span style="color:#ff4f3a">frenagem ≈ ${fmt(D,0)} m</span>`; }
  function anim(ts){ if(!run) return; if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts;
    vat=Math.max(0,vat-DES*dt); pos=Math.min(dfr(),pos+ (vat+DES*dt/2)*dt); if(vat<=0){ run=false; } draw(); if(run) requestAnimationFrame(anim); }
  function zerar(){ run=false; last=null; pos=0; vat=null; draw(); }
  q('v').oninput=()=>{ vk=+q('v').value; q('o-v').textContent=vk+' km/h'; zerar(); };
  q('m').oninput=()=>{ m=+q('m').value; q('o-m').textContent=m+' kg'; zerar(); };
  q('frear').onclick=()=>{ zerar(); vat=v(); run=true; requestAnimationFrame(anim); };
  q('reset').onclick=zerar;
  window.addEventListener('resize',draw); document.addEventListener('slidechange',()=>requestAnimationFrame(draw)); if(document.fonts) document.fonts.ready.then(draw); draw();
});

document.querySelectorAll('[data-epot]').forEach(root=>{
  const q=s=>root.querySelector('[data-p-'+s+']'), cv=q('cena'), g=10;
  let H=4,m=2,x=.1,k=400,y=null,vy=0,last=null,run=false;
  const Epg=()=>m*g*(y===null?H:y), Epel=()=>k*x*x/2, EM=500;
  function draw(){ let [ctx,w,h]=fit(cv); ctx.clearRect(0,0,w,h);
    const base=h*.86, esc=(h*.7)/10, ax=w*.12, yy=y===null?H:y;
    ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(0,base); ctx.lineTo(w*.62,base); ctx.stroke();
    ctx.fillStyle='#111'; ctx.font=`600 ${Math.max(10,w/80)}px ${css('--font-body')}`; ctx.textAlign='right'; ctx.textBaseline='middle';
    for(let hh=0;hh<=10;hh+=2){ ctx.fillText(hh+' m',ax-8,base-hh*esc); ctx.beginPath(); ctx.moveTo(ax-4,base-hh*esc); ctx.lineTo(ax,base-hh*esc); ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(ax,base); ctx.lineTo(ax,base-10*esc); ctx.stroke();
    ctx.fillStyle='#c9b79c'; ctx.fillRect(ax+10,base-H*esc,60,6); ctx.strokeRect(ax+10,base-H*esc,60,6);
    const lado=24; ctx.fillStyle='#ffd23f'; ctx.fillRect(ax+28,base-yy*esc-lado,lado,lado); ctx.strokeRect(ax+28,base-yy*esc-lado,lado,lado);
    const mx=w*.36, comp=w*.22, natural=comp, L=natural-x*comp*2.2, my=base-14;
    ctx.fillStyle='#555'; ctx.fillRect(mx-8,my-26,8,40); ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.moveTo(mx,my-6);
    for(let i=1;i<=12;i++) ctx.lineTo(mx+L*i/13,my-6+(i%2?-10:10)); ctx.lineTo(mx+L,my-6); ctx.stroke();
    ctx.fillStyle='#9fd4ff'; ctx.fillRect(mx+L,my-20,22,28); ctx.strokeRect(mx+L,my-20,22,28);
    ctx.strokeStyle='#999'; ctx.setLineDash([4,4]); ctx.beginPath(); ctx.moveTo(mx+natural,my-34); ctx.lineTo(mx+natural,my+12); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle='#111'; ctx.textAlign='center'; ctx.textBaseline='bottom'; ctx.fillText('x = '+fmt(x*100,0)+' cm',mx+L+natural*0,my-36);
    const Ec=y===null?0:m*vy*vy/2, bw=w*.08;
    barra(ctx,w*.68,base,bw,h*.72,Epg()/EM,'#ffd23f','Epg',fmt(Epg(),0)+' J');
    barra(ctx,w*.68+bw*1.25,base,bw,h*.72,Ec/EM,'#ff4f3a','Ec',fmt(Ec,0)+' J');
    barra(ctx,w*.68+bw*2.5,base,bw,h*.72,Epel()/EM,'#11a36a','Epel',fmt(Epel(),0)+' J');
    q('leitura').innerHTML=`<span><strong>E<sub>pg</sub> = m·g·h = ${fmt(Epg(),0)} J</strong></span><span><strong>E<sub>pel</sub> = k·x²/2 = ${fmt(Epel(),1)} J</strong></span>`+(y!==null?`<span>caindo: h = ${fmt(y)} m · v = ${fmt(Math.abs(vy))} m/s</span>`:''); }
  function anim(ts){ if(!run) return; if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000)/2; last=ts; vy-=g*dt; y=Math.max(0,y+vy*dt); if(y<=0){ run=false; } draw(); if(run) requestAnimationFrame(anim); }
  function zerar(){ run=false; last=null; y=null; vy=0; draw(); }
  [['h',' m'],['m',' kg'],['x',' cm'],['k',' N/m']].forEach(([n,u])=>q(n).oninput=()=>{ const val=+q(n).value; if(n==='h')H=val; if(n==='m')m=val; if(n==='x')x=val/100; if(n==='k')k=val; q('o-'+n).textContent=val+u; zerar(); });
  q('solta').onclick=()=>{ zerar(); y=H; vy=0; run=true; requestAnimationFrame(anim); };
  q('reset').onclick=zerar;
  window.addEventListener('resize',draw); document.addEventListener('slidechange',()=>requestAnimationFrame(draw)); if(document.fonts) document.fonts.ready.then(draw); draw();
});
})();
