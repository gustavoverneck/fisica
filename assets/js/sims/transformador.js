/* =====================================================================
   transformador.js — gerador de corrente alternada e transformador
   Modo "gerador": espira girando entre ímãs; a tensão sai senoidal
   (ε ∝ sen ωt) e o gráfico vai sendo traçado; frequência ajustável
   (no Brasil, a rede usa 60 Hz; aqui a rotação é mostrada bem lenta).
   Modo "transformador": primário com Np voltas e secundário com Ns
   voltas no mesmo núcleo; Vs = Vp·Ns/Np com corrente alternada. Botão
   "pilha" troca a fonte por corrente contínua: sem variação de fluxo,
   saída zero (fora o instante de ligar).
   Na página: [data-transf] com canvas [data-tr-cena], botões
   [data-tr-modo="gerador"|"transf"] e [data-tr-fonte], ranges
   [data-tr-np] e [data-tr-ns], saídas [data-tr-o-np], [data-tr-o-ns]
   e [data-tr-leitura].
   ===================================================================== */
document.querySelectorAll('[data-transf]').forEach(root=>{
  const q=s=>root.querySelector('[data-tr-'+s+']'), cv=q('cena'), P=2*Math.PI;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let modo='gerador', ca=true, t=0, last=null, hist=[];
  const VP=127;
  function bob(ctx,x,y,n,h,cor){ ctx.strokeStyle=cor; ctx.lineWidth=3.5; const k=Math.max(3,Math.min(14,Math.round(n/40))); for(let i=0;i<k;i++){ const yy=y-h/2+h*(i+.5)/k; ctx.beginPath(); ctx.ellipse(x,yy,22,5,0,0,P); ctx.stroke(); } }
  function graf(ctx,x0,y0,gw,gh,serie,cor,rot,amp){ ctx.strokeStyle='#111'; ctx.lineWidth=1.5; ctx.strokeRect(x0,y0,gw,gh); ctx.beginPath(); ctx.moveTo(x0,y0+gh/2); ctx.lineTo(x0+gw,y0+gh/2); ctx.stroke();
    ctx.strokeStyle=cor; ctx.lineWidth=2.5; ctx.beginPath(); serie.forEach((v,i)=>{ const x=x0+gw*i/200, y=y0+gh/2-v/amp*gh*.42; i?ctx.lineTo(x,y):ctx.moveTo(x,y); }); ctx.stroke(); ctx.fillStyle='#111'; ctx.textAlign='left'; ctx.fillText(rot,x0+4,y0-5); }
  function draw(){ const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, h=r.height, fs=Math.max(12,Math.min(15,w/44));
    ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h); ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.textAlign='center';
    const Np=+q('np').value, Ns=+q('ns').value;
    if(modo==='gerador'){ const cx=w*.26, cy=h*.48, s=Math.min(w*.15,h*.36), a=t*1.2;
      ctx.fillStyle='#ff4f3a'; ctx.fillRect(cx-s*1.25,cy-s*.4,s*.35,s*.8); ctx.fillStyle='#2d5bff'; ctx.fillRect(cx+s*.9,cy-s*.4,s*.35,s*.8); ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.strokeRect(cx-s*1.25,cy-s*.4,s*.35,s*.8); ctx.strokeRect(cx+s*.9,cy-s*.4,s*.35,s*.8);
      ctx.fillStyle='#fff'; ctx.fillText('N',cx-s*1.07,cy+5); ctx.fillText('S',cx+s*1.07,cy+5);
      const lx=s*.75*Math.cos(a); ctx.strokeStyle='#c68642'; ctx.lineWidth=5; ctx.beginPath(); ctx.moveTo(cx-lx,cy-s*.55); ctx.lineTo(cx+lx,cy-s*.55); ctx.lineTo(cx+lx,cy+s*.55); ctx.lineTo(cx-lx,cy+s*.55); ctx.closePath(); ctx.stroke();
      ctx.fillStyle='#111'; ctx.fillText('espira girando',cx,cy+s*.55+fs+8);
      graf(ctx,w*.52,h*.2,w*.44,h*.6,hist,'#11a36a','tensão no tempo (senoide)',1);
      q('leitura').innerHTML='<span>Girando, o fluxo na espira aumenta e diminui sem parar: a tensão muda de sinal a cada meia volta. É a <strong>corrente alternada</strong>.</span><span>No Brasil, a rede usa <strong>60 Hz</strong>: 60 ciclos por segundo (aqui, bem mais devagar).</span>'; }
    else { const nx=w*.3, ny=h*.45, nl=w*.22, nh=h*.5;
      ctx.strokeStyle='#555'; ctx.lineWidth=14; ctx.strokeRect(nx-nl/2,ny-nh/2,nl,nh); ctx.fillStyle='#111'; ctx.fillText('núcleo de ferro',nx,ny-nh/2-14);
      bob(ctx,nx-nl/2,ny,Np,nh*.7,'#ff4f3a'); bob(ctx,nx+nl/2,ny,Ns,nh*.7,'#2d5bff');
      ctx.fillText(`primário: ${Np} voltas`,nx-nl/2,ny+nh/2+fs+6); ctx.fillText(`secundário: ${Ns} voltas`,nx+nl/2,ny+nh/2+fs*2+10);
      ctx.fillText(ca?'tomada (CA)':'pilha (CC)',nx-nl/2-w*.06,ny-nh/2-14);
      const Vs=VP*Ns/Np; const hp=[], hs=[]; for(let i=0;i<=200;i++){ const tt=t*1.2-i*.06; hp.push(ca?Math.sin(tt):(i<200?1:1)); hs.push(ca?Ns/Np*Math.sin(tt):0); }
      const amp=Math.max(1,Ns/Np); graf(ctx,w*.6,h*.12,w*.36,h*.32,hp,'#ff4f3a',ca?'primário: '+VP+' V':'primário: CC',amp); graf(ctx,w*.6,h*.58,w*.36,h*.32,hs,'#2d5bff','secundário',amp);
      q('leitura').innerHTML=ca?`<span>Vs = Vp · Ns/Np: ${VP} V × ${Ns}/${Np} ≈ <strong>${Vs.toLocaleString('pt-BR',{maximumFractionDigits:1})} V</strong> (${Ns>Np?'elevador':Ns<Np?'abaixador':'mesma tensão'}).</span><span>A potência quase não muda: se a tensão sobe, a corrente cai.</span>`:'<span><strong>Com pilha (corrente contínua), o secundário fica em 0 V.</strong> O fluxo no núcleo não varia, então não há indução.</span>'; }
    root.querySelectorAll('[data-tr-modo]').forEach(b=>b.classList.toggle('primary',b.dataset.trModo===modo)); q('fonte').textContent=ca?'Trocar por pilha (CC)':'Voltar para tomada (CA)';
    q('fonte').style.display=modo==='transf'?'':'none'; root.querySelectorAll('.tr-transf').forEach(e=>e.style.display=modo==='transf'?'':'none');
    q('o-np').textContent=Np; q('o-ns').textContent=Ns; }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts; t+=dt; hist.push(Math.sin(t*1.2)); if(hist.length>201) hist.shift(); draw(); requestAnimationFrame(loop); }
  root.querySelectorAll('[data-tr-modo]').forEach(b=>b.onclick=()=>{ modo=b.dataset.trModo; });
  q('fonte').onclick=()=>{ ca=!ca; };
  requestAnimationFrame(loop);
});
