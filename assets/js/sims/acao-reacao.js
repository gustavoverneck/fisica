/* =====================================================================
   acao-reacao.js — dois patinadores no gelo se empurram (3ª lei de Newton)
   Durante o empurrão (0,5 s), cada um recebe a mesma força, em sentidos
   opostos. Quem tem menos massa ganha mais aceleração e sai mais rápido.
   Na página: [data-acao] contendo canvas [data-a-cena], ranges [data-a-m1],
   [data-a-m2], [data-a-F], saídas [data-a-o-m1|o-m2|o-F], botões
   [data-a-empurra], [data-a-reset] e um elemento [data-a-leitura].
   Gelo sem atrito: depois do empurrão, cada um segue em MU.
   ===================================================================== */
document.querySelectorAll('[data-acao]').forEach(root=>{
  const q=s=>root.querySelector('[data-a-'+s+']'), cv=q('cena'), TP=.5;
  let m1=50,m2=75,F=150,t=-1,x1=-.45,x2=.45,v1=0,v2=0,last=null;
  const fmt=n=>(Math.abs(n)<.005?0:Math.round(n*100)/100).toLocaleString('pt-BR');
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  function seta(ctx,x0,y0,x1,lw,rot){ const s=Math.sign(x1-x0); if(Math.abs(x1-x0)<4) return; ctx.strokeStyle='#111'; ctx.fillStyle='#111'; ctx.lineWidth=lw;
    ctx.beginPath(); ctx.moveTo(x0,y0); ctx.lineTo(x1-s*lw*2.4,y0); ctx.stroke(); const h=lw*3.4; ctx.beginPath(); ctx.moveTo(x1,y0); ctx.lineTo(x1-s*h,y0-h*.5); ctx.lineTo(x1-s*h,y0+h*.5); ctx.closePath(); ctx.fill();
    ctx.font=`800 ${Math.max(13,lw*4.2)}px ${css('--font-body')}`; ctx.textAlign=s<0?'right':'left'; ctx.textBaseline='middle'; ctx.fillText(rot,x1+s*8,y0); }
  function pessoa(ctx,cx,base,alt,cor,massa){ const r=alt*.13; ctx.strokeStyle='#111'; ctx.lineWidth=4; ctx.fillStyle=cor;
    ctx.beginPath(); ctx.arc(cx,base-alt+r,r,0,7); ctx.fill(); ctx.stroke();
    const larg=alt*.16*(0.7+massa/150); ctx.beginPath(); ctx.rect(cx-larg/2,base-alt+2*r,larg,alt*.45); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(cx-larg*.3,base-alt*.29); ctx.lineTo(cx-larg*.4,base); ctx.moveTo(cx+larg*.3,base-alt*.29); ctx.lineTo(cx+larg*.4,base); ctx.stroke();
    ctx.fillStyle='#111'; ctx.font=`800 ${Math.max(11,alt*.075)}px ${css('--font-body')}`; ctx.textAlign='center'; ctx.textBaseline='bottom'; ctx.fillText(massa+' kg',cx,base-alt-4); }
  function draw(){
    const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width,h=r.height; ctx.clearRect(0,0,w,h);
    const chao=h*.82, k=w/8, X=x=>w/2+x*k, alt=h*.6, lw=Math.max(3,w/240);
    ctx.fillStyle='#dff1ff'; ctx.fillRect(0,chao,w,h-chao); ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(0,chao); ctx.lineTo(w,chao); ctx.stroke();
    ctx.fillStyle='#111'; ctx.font=`700 ${Math.max(12,w/60)}px ${css('--font-body')}`; ctx.textAlign='left'; ctx.textBaseline='top'; ctx.fillText('gelo: sem atrito · setas vermelhas: velocidade',10,h-18);
    pessoa(ctx,X(x1),chao,alt,'#9fd4ff',m1); pessoa(ctx,X(x2),chao,alt,'#ffb3a8',m2);
    if(t>=0&&t<TP){ const L=F*Math.min(.5,w/1400), y=chao-alt*.62; seta(ctx,X(x1),y,X(x1)-L,lw,'B em A'); seta(ctx,X(x2),y,X(x2)+L,lw,'A em B'); }
    [[x1,v1,'#2d5bff'],[x2,v2,'#2d5bff']].forEach(([xx,vv])=>{ if(Math.abs(vv)<.01) return; const L=vv*k*.9, y=chao+(h-chao)/2, s=Math.sign(L); ctx.strokeStyle='#ff4f3a'; ctx.fillStyle='#ff4f3a'; ctx.lineWidth=lw; ctx.beginPath(); ctx.moveTo(X(xx),y); ctx.lineTo(X(xx)+L,y); ctx.stroke(); ctx.beginPath(); ctx.moveTo(X(xx)+L+s*10,y); ctx.lineTo(X(xx)+L,y-7); ctx.lineTo(X(xx)+L,y+7); ctx.fill(); });
    const a1=F/m1,a2=F/m2;
    q('leitura').innerHTML=`<span>força em A = força em B = <strong>${F} N</strong></span><span>a<sub>A</sub> = ${F}/${m1} = ${fmt(a1)} m/s²</span><span>a<sub>B</sub> = ${F}/${m2} = ${fmt(a2)} m/s²</span><span style="color:#ff4f3a">v<sub>A</sub> = ${fmt(Math.abs(v1))} m/s · v<sub>B</sub> = ${fmt(Math.abs(v2))} m/s</span>`;
  }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000)/2; last=ts;
    if(t>=0){ if(t<TP){ v1-=F/m1*dt; v2+=F/m2*dt; } t+=dt; x1+=v1*dt; x2+=v2*dt; }
    draw(); requestAnimationFrame(loop); }
  function zerar(){ t=-1; x1=-.45; x2=.45; v1=0; v2=0; }
  [['m1',' kg'],['m2',' kg'],['F',' N']].forEach(([n,u])=>q(n).oninput=()=>{ const val=+q(n).value; if(n==='m1') m1=val; if(n==='m2') m2=val; if(n==='F') F=val; q('o-'+n).textContent=val+u; zerar(); });
  q('empurra').onclick=()=>{ zerar(); t=0; };
  q('reset').onclick=zerar;
  requestAnimationFrame(loop);
});
