/* =====================================================================
   olho.js — olho humano, acomodação e defeitos da visão (modelo simples)
   O olho é tratado como uma lente convergente única (córnea + cristalino)
   a 17 mm da retina. Olho relaxado: vergência P₀. Acomodando, o cristalino
   aumenta a vergência até P₀ + Amax. Normal: P₀ foca o infinito, Amax = 4 di
   (ponto próximo 25 cm). Míope: P₀ 2 di a mais (ponto remoto 50 cm).
   Hipermétrope: P₀ 2 di a menos. Vista cansada: P₀ normal e Amax = 1 di.
   Óculos: −2 di (míope), +2 di (hipermétrope), +3 di (leitura, vista cansada).
   O olho tenta focar; se não consegue, a imagem se forma antes ou depois
   da retina e o ponto vira uma mancha (borrado). Desenho fora de escala;
   o erro de foco aparece exagerado 8 vezes para ficar visível.
   Na página: [data-olho] com canvas [data-ol-cena], botões
   [data-ol-tipo], [data-ol-dist="6"|"0.25"], [data-ol-oculos] e
   [data-ol-leitura].
   ===================================================================== */
document.querySelectorAll('[data-olho]').forEach(root=>{
  const q=s=>root.querySelector('[data-ol-'+s+']'), cv=q('cena'), P=2*Math.PI, d=0.017, Pn=1/d;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const T={normal:{P0:Pn,A:4,lente:0,n:'olho normal'},miope:{P0:Pn+2,A:4,lente:-2,n:'olho míope'},hiper:{P0:Pn-2,A:4,lente:2,n:'olho hipermétrope'},presbi:{P0:Pn,A:1,lente:3,n:'vista cansada'}};
  let tipo='normal', u=6, oculos=false;
  const fmt=(x,k=1)=>x.toLocaleString('pt-BR',{maximumFractionDigits:k});
  function draw(){ const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, h=r.height, fs=Math.max(12,Math.min(15,w/44));
    ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h);
    const t=T[tipo], L=oculos?t.lente:0, need=1/d+1/u-L, Pe=Math.max(t.P0,Math.min(t.P0+t.A,need)), v=1/(Pe+L-1/u);
    const xL=w*.45, xR=w*.88, S=(xR-xL)/d, cy=h*.47, R=Math.min((xR-xL)*.55,h*.36);
    // olho
    ctx.fillStyle='#fff'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.ellipse((xL+xR)/2+4,cy,(xR-xL)/2+8,R,0,0,P); ctx.fill(); ctx.stroke();
    ctx.strokeStyle='#ff4f3a'; ctx.lineWidth=5; ctx.beginPath(); ctx.ellipse((xL+xR)/2+4,cy,(xR-xL)/2+8,R,0,-.75,.75); ctx.stroke();
    const acom=(Pe-t.P0)/4; ctx.fillStyle='#9fd4ff'; ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.ellipse(xL+10,cy,8+10*acom,R*.45,0,0,P); ctx.fill(); ctx.stroke();
    ctx.fillStyle='#111'; ctx.textAlign='center'; ctx.fillText('cristalino',xL+10,cy-R*.45-8); ctx.fillStyle='#ff4f3a'; ctx.fillText('retina',xR-30,cy-R*.75);
    // óculos
    if(oculos&&t.lente){ const xo=xL-w*.08; ctx.fillStyle='#c9b8ff'; ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath();
      if(t.lente>0){ ctx.ellipse(xo,cy,8,R*.55,0,0,P); } else { ctx.moveTo(xo-10,cy-R*.55); ctx.lineTo(xo+10,cy-R*.55); ctx.quadraticCurveTo(xo,cy,xo+10,cy+R*.55); ctx.lineTo(xo-10,cy+R*.55); ctx.quadraticCurveTo(xo,cy,xo-10,cy-R*.55); }
      ctx.fill(); ctx.stroke(); ctx.fillStyle='#111'; ctx.fillText('óculos '+(t.lente>0?'+':'')+t.lente+' di',xo,cy+R*.55+fs+4); }
    // raios
    const vx=d+(v-d)*8, ys=[-R*.35,0,R*.35], xv=xL+vx*S, alvo=Math.min(Math.max(xv,xL+20),w*3);
    ctx.strokeStyle='#ffb000'; ctx.lineWidth=2.5;
    ys.forEach(y0=>{ const ystart=u>1?y0:y0*.15, xs=12; ctx.beginPath(); ctx.moveTo(xs,cy+(u>1?y0:0)); ctx.lineTo(xL+10,cy+y0); ctx.stroke();
      const k=(0-y0)/(alvo-(xL+10)); const yret=y0+k*(xR-(xL+10)); ctx.beginPath(); ctx.moveTo(xL+10,cy+y0); ctx.lineTo(xR,cy+yret); ctx.stroke(); });
    if(u<=1){ ctx.fillStyle='#11a36a'; ctx.beginPath(); ctx.arc(12,cy,6,0,P); ctx.fill(); ctx.fillStyle='#111'; ctx.textAlign='left'; ctx.fillText('objeto perto (25 cm)',4,cy-14); }
    else { ctx.fillStyle='#111'; ctx.textAlign='left'; ctx.fillText('luz de um objeto longe (raios quase paralelos)',4,fs+4); }
    const erro=(v-d)*1000, nit=Math.abs(erro)<0.15;
    if(xv>xL+20&&xv<xR-2){ ctx.fillStyle='#2d5bff'; ctx.beginPath(); ctx.arc(xv,cy,5,0,P); ctx.fill(); ctx.textAlign='center'; ctx.fillText('foco',xv,cy+R*.5); }
    ctx.textAlign='center'; ctx.fillStyle=nit?'#11a36a':'#ff4f3a'; ctx.fillText(nit?'imagem nítida na retina':(v<d?'foco antes da retina: borrado':'foco depois da retina: borrado'),(xL+xR)/2,h-10); ctx.textAlign='left';
    const lim=Pe>=t.P0+t.A-1e-6&&need>t.P0+t.A, rel=Pe<=t.P0+1e-6&&need<t.P0;
    q('leitura').innerHTML=`<span><strong>${t.n}</strong>, objeto ${u>1?'longe':'perto (25 cm)'}${oculos&&t.lente?', com óculos':''}.</span><span>${nit?'O cristalino ajustou e a imagem cai na retina: <strong>nítido</strong>.':lim?'O cristalino já está no máximo e não consegue convergir mais: <strong>borrado</strong>.':rel?'Mesmo relaxado, o olho converge demais: <strong>borrado</strong>.':'Imagem fora da retina: <strong>borrado</strong>.'}</span>`;
    root.querySelectorAll('[data-ol-tipo]').forEach(b=>b.classList.toggle('primary',b.dataset.olTipo===tipo)); root.querySelectorAll('[data-ol-dist]').forEach(b=>b.classList.toggle('primary',+b.dataset.olDist===u));
    q('oculos').classList.toggle('primary',oculos); q('oculos').textContent=oculos?'Tirar os óculos':'Pôr os óculos'; q('oculos').disabled=!t.lente; }
  root.querySelectorAll('[data-ol-tipo]').forEach(b=>b.onclick=()=>{ tipo=b.dataset.olTipo; oculos=false; draw(); });
  root.querySelectorAll('[data-ol-dist]').forEach(b=>b.onclick=()=>{ u=+b.dataset.olDist; draw(); });
  q('oculos').onclick=()=>{ oculos=!oculos; draw(); };
  new ResizeObserver(draw).observe(cv); draw();
});
