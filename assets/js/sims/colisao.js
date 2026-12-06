/* =====================================================================
   colisao.js — colisões em uma dimensão (dois carrinhos num trilho sem atrito)
   Ajuste massas e velocidades (positivo: para a direita) e o tipo de colisão
   pelo coeficiente de restituição e: 1 = elástica, 0 = os carrinhos grudam.
   A quantidade de movimento total se conserva sempre; a energia cinética só
   na elástica. Fórmulas: v1' = (m1v1 + m2v2 − m2·e·(v1 − v2))/(m1 + m2);
   v2' = (m1v1 + m2v2 + m1·e·(v1 − v2))/(m1 + m2).
   Na página: [data-colisao] com canvas [data-c2-cena], ranges [data-c2-m1],
   [data-c2-m2], [data-c2-v1], [data-c2-v2], [data-c2-e], saídas
   [data-c2-o-*], botões [data-c2-play], [data-c2-reset], [data-c2-leitura].
   ===================================================================== */
document.querySelectorAll('[data-colisao]').forEach(root=>{
  const q=s=>root.querySelector('[data-c2-'+s+']'), cv=q('cena');
  let m1=1,m2=1,v1=4,v2=0,e=0,x1=-3,x2=1,u1,u2,bateu=false,run=false,last=null;
  const fmt=(n,c=2)=>(Math.abs(n)<.005?0:n).toLocaleString('pt-BR',{maximumFractionDigits:c});
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  function depois(){ const S=m1*v1+m2*v2, M=m1+m2; return [(S-m2*e*(v1-v2))/M,(S+m1*e*(v1-v2))/M]; }
  function draw(){ const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width,h=r.height; ctx.clearRect(0,0,w,h);
    const k=w/12, X=x=>w/2+x*k, trilho=h*.62;
    ctx.fillStyle='#555'; ctx.fillRect(0,trilho,w,8);
    const larg=m=>Math.min(k*1.6,k*(.6+m*.25));
    const c1=[x1,m1,'#9fd4ff','A',bateu?u1:v1], c2=[x2,m2,'#ffb3a8','B',bateu?u2:v2];
    [c1,c2].forEach(([x,m,cor,n,vv],i)=>{ const L=larg(m), cx=i?X(x)+L/2:X(x)-L/2, alt=h*.18;
      ctx.fillStyle=cor; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.fillRect(cx-L/2,trilho-alt,L,alt); ctx.strokeRect(cx-L/2,trilho-alt,L,alt);
      ctx.fillStyle='#111'; ctx.font=`800 ${Math.max(12,w/60)}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillText(m+' kg',cx,trilho-alt/2);
      if(Math.abs(vv)>.01){ const Lv=vv*k*.45, yv=trilho-alt-18; ctx.strokeStyle='#ff4f3a'; ctx.fillStyle='#ff4f3a'; ctx.lineWidth=4; ctx.beginPath(); ctx.moveTo(cx,yv); ctx.lineTo(cx+Lv,yv); ctx.stroke(); ctx.beginPath(); ctx.moveTo(cx+Lv+Math.sign(Lv)*10,yv); ctx.lineTo(cx+Lv,yv-7); ctx.lineTo(cx+Lv,yv+7); ctx.fill(); } });
    const [a,b]=depois(), Qa=m1*v1+m2*v2, Qd=m1*a+m2*b, Ea=m1*v1*v1/2+m2*v2*v2/2, Ed=m1*a*a/2+m2*b*b/2;
    q('leitura').innerHTML=`<span><strong>antes:</strong> Q = ${fmt(Qa)} kg·m/s · E<sub>c</sub> = ${fmt(Ea)} J</span>`+(bateu?`<span><strong>depois:</strong> v<sub>A</sub> = ${fmt(a)} · v<sub>B</sub> = ${fmt(b)} m/s</span><span>Q = ${fmt(Qd)} kg·m/s · E<sub>c</sub> = ${fmt(Ed)} J</span><span style="color:#ff4f3a">${e===1?'energia cinética conservada':'energia cinética perdida: '+fmt(Ea-Ed)+' J'}</span>`:''); }
  function anim(ts){ if(!run) return; if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts;
    const va=bateu?u1:v1, vb=bateu?u2:v2; x1+=va*dt*.6; x2+=vb*dt*.6;
    if(!bateu && x1>=x2){ bateu=true; [u1,u2]=depois(); x1=x2; }
    if(Math.abs(x1)>7&&Math.abs(x2)>7 || x1<-7&&x2<-7 || x1>7&&x2>7 || (bateu&&Math.abs(x1)>7||bateu&&Math.abs(x2)>7)){ run=false; q('play').textContent='▶ De novo'; }
    if(!bateu && (v1-v2)<=0){ run=false; q('play').textContent='não se encontram'; }
    draw(); if(run) requestAnimationFrame(anim); }
  function zerar(){ run=false; last=null; x1=-3; x2=1; bateu=false; q('play').textContent='▶ Iniciar'; draw(); }
  [['m1',' kg'],['m2',' kg'],['v1',' m/s'],['v2',' m/s'],['e','']].forEach(([n,u])=>q(n).oninput=()=>{ const val=+q(n).value; if(n==='m1')m1=val; if(n==='m2')m2=val; if(n==='v1')v1=val; if(n==='v2')v2=val;
    if(n==='e'){ e=val; q('o-e').textContent=e===1?'elástica (e = 1)':e===0?'grudam (e = 0)':'parcial (e = '+fmt(e,1)+')'; } else q('o-'+n).textContent=val+u; zerar(); });
  q('play').onclick=()=>{ zerar(); run=true; requestAnimationFrame(anim); };
  q('reset').onclick=zerar;
  window.addEventListener('resize',draw); document.addEventListener('slidechange',()=>requestAnimationFrame(draw)); if(document.fonts) document.fonts.ready.then(draw); draw();
});
