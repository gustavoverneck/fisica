/* =====================================================================
   eletrizacao.js — atrito, contato e indução, contando elétrons
   Cada corpo tem 10 prótons (+) e um número de elétrons (−); a carga é a
   diferença (em unidades de carga elementar, ilustrativo). Atrito: cada
   esfregada passa um elétron da lã para o balão. Contato: duas esferas
   metálicas iguais se tocam e dividem a carga total. Indução: passo a
   passo com bastão negativo e fio terra; a esfera termina positiva.
   Na página: [data-eletriza] com canvas [data-el-cena], botões
   [data-el-modo="atrito"|"contato"|"inducao"], [data-el-acao],
   [data-el-reset] e [data-el-leitura].
   ===================================================================== */
document.querySelectorAll('[data-eletriza]').forEach(root=>{
  const q=s=>root.querySelector('[data-el-'+s+']'), cv=q('cena'), P=2*Math.PI;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  let modo='atrito', st={};
  function reset(){ if(modo==='atrito') st={a:10,b:10,n:0}; else if(modo==='contato') st={a:16,b:10,junto:false,fase:0}; else st={e:10,lado:0,terra:false,bastao:false,passo:0}; draw(); }
  const ACAO={atrito:'Esfregar',contato:'Encostar',inducao:'Próximo passo'};
  function corpo(ctx,x,y,r,cor,nome,el,lado,fs){ ctx.fillStyle=cor; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(x,y,r,0,P); ctx.fill(); ctx.stroke();
    for(let i=0;i<10;i++){ const a=i/10*P, rr=r*.55; ctx.fillStyle='#ff4f3a'; ctx.font=`800 ${r*.2}px sans-serif`; ctx.textAlign='center'; ctx.fillText('+',x+rr*Math.cos(a)*.7,y+rr*Math.sin(a)*.7+r*.07); }
    for(let i=0;i<el;i++){ const a=i/Math.max(el,1)*P+.3, rr=r*.8; let ex=x+rr*Math.cos(a), ey=y+rr*Math.sin(a); if(lado){ ex=x+lado*r*.55+r*.3*Math.cos(a)*.9; ey=y+r*.7*Math.sin(a); }
      ctx.fillStyle='#2d5bff'; ctx.beginPath(); ctx.arc(ex,ey,r*.1,0,P); ctx.fill(); ctx.fillStyle='#fff'; ctx.fillText('−',ex,ey+r*.06); }
    const Q=10-el; ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.fillStyle='#111'; ctx.fillText(nome,x,y+r+fs+4); ctx.fillStyle=Q>0?'#ff4f3a':Q<0?'#2d5bff':'#111'; ctx.fillText(Q===0?'neutro':(Q>0?'+':'')+Q+' (carga)',x,y+r+2*fs+8); }
  function draw(){ const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, h=r.height, fs=Math.max(12,Math.min(15,w/44)), R=Math.min(w*.13,h*.26), cy=h*.42;
    ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h); ctx.font=`700 ${fs}px ${css('--font-body')}`; let txt='';
    if(modo==='atrito'){ corpo(ctx,w*.3,cy,R,'#ffb3a8','balão',st.a,0,fs); corpo(ctx,w*.7,cy,R,'#fff3c4','lã',st.b,0,fs);
      txt=st.n===0?'<span>Os dois começam <strong>neutros</strong>. Clique em "Esfregar".</span>':`<span>${st.n} elétron(s) passaram da lã para o balão.</span><span>Balão: <strong>${10-st.a}</strong> · lã: <strong>+${10-st.b}</strong>. Cargas <strong>iguais e opostas</strong>: o total continua zero.</span>`; }
    else if(modo==='contato'){ const dx=st.junto?R:w*.2; corpo(ctx,w*.5-dx,cy,R,'#e6e6ee','esfera A',st.a,0,fs); corpo(ctx,w*.5+dx,cy,R,'#e6e6ee','esfera B',st.b,0,fs);
      txt=st.fase===0?'<span>Esfera A com <strong>−6</strong>, esfera B neutra (metais iguais).</span>':st.fase===1?'<span>Encostadas: os elétrons se espalham pelas duas, que viram um só condutor.</span>':`<span>Separadas: cada uma com <strong>${10-st.a}</strong>. Total: −6, como antes. Mesmo sinal da esfera que estava carregada.</span>`; }
    else { const x=w*.55; if(st.bastao){ ctx.fillStyle='#9fc3ff'; ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.roundRect(w*.1,cy-R*.25,w*.2,R*.5,10); ctx.fill(); ctx.stroke(); ctx.fillStyle='#111'; ctx.textAlign='center'; ctx.fillText('− − − − −',w*.2,cy+fs*.35); ctx.fillText('bastão',w*.2,cy-R*.35); }
      corpo(ctx,x,cy,R,'#e6e6ee','esfera',st.e,st.lado,fs);
      if(st.terra){ ctx.strokeStyle='#11a36a'; ctx.lineWidth=4; ctx.beginPath(); ctx.moveTo(x+R,cy); ctx.lineTo(w*.9,cy); ctx.lineTo(w*.9,h*.85); ctx.stroke(); [0,1,2].forEach(k=>{ ctx.beginPath(); ctx.moveTo(w*.9-20+k*7,h*.85+k*7); ctx.lineTo(w*.9+20-k*7,h*.85+k*7); ctx.stroke(); }); ctx.fillStyle='#11a36a'; ctx.textAlign='center'; ctx.fillText('terra',w*.9,h*.98); }
      const T=['Esfera metálica neutra. Clique em "Próximo passo".','1. Bastão negativo perto: os elétrons da esfera fogem para o lado oposto (a esfera continua neutra, mas polarizada).','2. Ligamos a esfera à terra: elétrons repelidos escoam para a terra.','3. Desligamos a terra com o bastão ainda perto: os elétrons não voltam.','4. Afastamos o bastão: a esfera fica <strong>positiva</strong>, sinal oposto ao do bastão, sem ter tocado nele.'];
      txt=`<span>${T[st.passo]}</span>`; }
    ctx.textAlign='left'; q('leitura').innerHTML=txt; q('acao').textContent=ACAO[modo]; root.querySelectorAll('[data-el-modo]').forEach(b=>b.classList.toggle('primary',b.dataset.elModo===modo)); }
  q('acao').onclick=()=>{ if(modo==='atrito'){ if(st.b>4){ st.b--; st.a++; st.n++; } }
    else if(modo==='contato'){ if(st.fase===0){ st.junto=true; st.fase=1; const t=st.a+st.b; st.a=t/2; st.b=t/2; } else if(st.fase===1){ st.junto=false; st.fase=2; } }
    else { st.passo=Math.min(4,st.passo+1); if(st.passo===1){ st.bastao=true; st.lado=1; } if(st.passo===2){ st.terra=true; st.e=7; } if(st.passo===3){ st.terra=false; } if(st.passo===4){ st.bastao=false; st.lado=0; } }
    draw(); };
  q('reset').onclick=reset;
  root.querySelectorAll('[data-el-modo]').forEach(b=>b.onclick=()=>{ modo=b.dataset.elModo; reset(); });
  new ResizeObserver(draw).observe(cv); reset();
});
