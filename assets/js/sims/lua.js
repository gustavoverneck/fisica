/* =====================================================================
   lua.js — fases da Lua e eclipses (Sol, Terra e Lua)
   Em cima: vista de cima. O Sol fica à esquerda; a Terra tem lado dia e
   lado noite; a Lua gira em volta dela, sempre com metade iluminada.
   À direita: a Lua como é vista do Brasil (hemisfério sul).
   Embaixo: vista de lado. A órbita da Lua é inclinada (5°, exagerada no
   desenho): quase sempre a Lua passa acima ou abaixo da sombra. A posição
   dessa inclinação muda um pouco a cada mês; algumas vezes por ano o
   alinhamento é exato e há eclipse. Distâncias e tamanhos fora de escala.
   Na página: [data-lua] com canvas [data-lu-cena], botões [data-lu-play],
   [data-lu-passo] e [data-lu-leitura].
   ===================================================================== */
document.querySelectorAll('[data-lua]').forEach(root=>{
  const q=s=>root.querySelector('[data-lu-'+s+']'), cv=q('cena'), P=2*Math.PI;
  let th=P/4, no=P*0.35, run=true, last=null, mes=1;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const fase=()=>((th-Math.PI)%P+P)%P;            // 0 = nova; π = cheia
  const NOMES=['Lua nova','Lua crescente','Quarto crescente','Crescente gibosa','Lua cheia','Minguante gibosa','Quarto minguante','Lua minguante'];
  const nome=e=>NOMES[Math.floor(((e*180/Math.PI+22.5)%360)/45)];
  const altura=()=>Math.sin(th-no);                // -1 a 1: abaixo ou acima do plano
  function eclipse(){ const e=fase()*180/Math.PI, perto=Math.abs(altura())<0.12;
    if(perto&&(e<10||e>350)) return 'solar'; if(perto&&Math.abs(e-180)<10) return 'lunar'; return ''; }
  function terra(ctx,x,y,r){
    ctx.fillStyle='#2d5bff'; ctx.beginPath(); ctx.arc(x,y,r,0,P); ctx.fill();
    ctx.save(); ctx.beginPath(); ctx.arc(x,y,r,0,P); ctx.clip(); ctx.fillStyle='#3fb36b';
    [[-.35,-.3,.38,.22,.6],[.25,.15,.3,.42,-.4],[-.1,.55,.25,.14,0],[.45,-.5,.2,.12,.3]].forEach(([a,b,c,d,rot])=>{ ctx.beginPath(); ctx.ellipse(x+a*r,y+b*r,c*r,d*r,rot,0,P); ctx.fill(); });
    ctx.fillStyle='rgba(10,12,40,.62)'; ctx.fillRect(x,y-r,r,2*r); ctx.restore();       // lado noite (longe do Sol)
    ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.arc(x,y,r,0,P); ctx.stroke(); }
  function lua(ctx,x,y,r,escura){ ctx.fillStyle='#555'; ctx.beginPath(); ctx.arc(x,y,r,0,P); ctx.fill();
    ctx.fillStyle=escura?'#a33':'#fff6c8'; ctx.beginPath(); ctx.arc(x,y,r,Math.PI/2,-Math.PI/2); ctx.fill();
    ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.beginPath(); ctx.arc(x,y,r,0,P); ctx.stroke(); }
  function desenhaFase(ctx,x,y,r,e,ecl){   // hemisfério sul: crescente iluminada à esquerda
    ctx.fillStyle='#333'; ctx.beginPath(); ctx.arc(x,y,r,0,P); ctx.fill();
    if(ecl==='lunar'){ ctx.fillStyle='#a33'; ctx.beginPath(); ctx.arc(x,y,r,0,P); ctx.fill(); }
    else if(ecl!=='solar'){ const esq=e<Math.PI, t=Math.cos(e); ctx.fillStyle='#fff6c8'; ctx.beginPath();
      ctx.arc(x,y,r,-Math.PI/2,Math.PI/2,esq); ctx.ellipse(x,y,Math.abs(t)*r,r,0,Math.PI/2,-Math.PI/2,(t>0)!==esq); ctx.fill(); }
    ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.beginPath(); ctx.arc(x,y,r,0,P); ctx.stroke(); }
  function sol(ctx,x,y,r,rotulo,fs){ ctx.fillStyle='#ffd23f'; ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(x,y,r,0,P); ctx.fill(); ctx.stroke();
    ctx.fillStyle='#111'; ctx.textAlign='center'; ctx.fillText(rotulo,x+r-fs*1.6,y+fs*.35); ctx.textAlign='left'; }
  function draw(){ const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width,h=r.height, fs=Math.max(12,Math.min(16,w/48));
    ctx.clearRect(0,0,w,h); ctx.fillStyle='#1b1f3b'; ctx.fillRect(0,0,w,h); ctx.font=`700 ${fs}px ${css('--font-body')}`;
    const topH=h*.64, ecl=eclipse(), e=fase();
    // ---- vista de cima
    ctx.fillStyle='#fff'; ctx.fillText('VISTA DE CIMA',10,fs+4);
    const R=Math.min(w*.24,topH*.36), ex=w*.4, ey=topH*.55;
    sol(ctx,-topH*.18,ey,topH*.4,'Sol',fs);
    ctx.strokeStyle='rgba(255,210,63,.5)'; ctx.lineWidth=2; for(let i=-2;i<=2;i++){ const y=ey+i*R*.45; ctx.beginPath(); ctx.moveTo(topH*.26,y); ctx.lineTo(topH*.26+28,y); ctx.stroke(); }
    ctx.strokeStyle='rgba(255,255,255,.4)'; ctx.setLineDash([5,5]); ctx.beginPath(); ctx.arc(ex,ey,R,0,P); ctx.stroke(); ctx.setLineDash([]);
    const re=R*.3; terra(ctx,ex,ey,re); ctx.fillStyle='#fff'; ctx.textAlign='center'; ctx.fillText('Terra',ex,ey+re+fs+2);
    const mx=ex+R*Math.cos(th), my=ey-R*Math.sin(th), mr=Math.max(7,R*.11); lua(ctx,mx,my,mr,ecl==='lunar');
    ctx.fillStyle='#fff'; ctx.fillText('Lua',mx,my-mr-6); ctx.textAlign='left';
    // ---- como vemos do Brasil
    const fx=w*.84, fy=topH*.5, fr=Math.min(w*.1,topH*.27); ctx.fillStyle='#fff'; ctx.textAlign='center';
    ctx.fillText('Como vemos',fx,fy-fr-fs*1.6); ctx.fillText('do Brasil',fx,fy-fr-fs*.4); desenhaFase(ctx,fx,fy,fr,e,ecl);
    ctx.fillStyle='#ffd23f'; ctx.fillText(nome(e),fx,fy+fr+fs+4); ctx.textAlign='left';
    // ---- vista de lado
    ctx.fillStyle='rgba(255,255,255,.06)'; ctx.fillRect(0,topH,w,h-topH); ctx.strokeStyle='rgba(255,255,255,.3)'; ctx.beginPath(); ctx.moveTo(0,topH); ctx.lineTo(w,topH); ctx.stroke();
    ctx.fillStyle='#fff'; ctx.fillText('VISTA DE LADO (inclinação exagerada) · faixa escura: sombra da Terra',10,topH+fs+4);
    const sy=topH+(h-topH)*.6, sh=(h-topH)*.24, cx=w*.55, L=w*.2, rt=Math.min(14,sh*.6);
    sol(ctx,-sh*1.2,sy,sh*2,'',fs);
    ctx.fillStyle='rgba(0,0,0,.45)'; ctx.beginPath(); ctx.moveTo(cx,sy-rt); ctx.lineTo(cx+L*1.35,sy-rt*.4); ctx.lineTo(cx+L*1.35,sy+rt*.4); ctx.lineTo(cx,sy+rt); ctx.fill();
    terra(ctx,cx,sy,rt);
    const lx=cx+L*Math.cos(th), ly=sy-altura()*sh, lr=Math.max(5,rt*.45);
    if(ecl==='solar'){ ctx.fillStyle='rgba(0,0,0,.6)'; ctx.beginPath(); ctx.moveTo(lx,ly-lr); ctx.lineTo(cx,sy-2); ctx.lineTo(cx,sy+2); ctx.lineTo(lx,ly+lr); ctx.fill(); }
    lua(ctx,lx,ly,lr,ecl==='lunar'); ctx.fillStyle='#fff'; ctx.textAlign='center'; ctx.fillText('Lua',lx,ly-lr-5); ctx.fillText('Terra',cx,sy-rt-5); ctx.textAlign='left';
    // texto
    const status=ecl==='solar'?'<span style="color:#ff4f3a"><strong>ECLIPSE SOLAR</strong>: a sombra da Lua cai sobre a Terra</span>'
      :ecl==='lunar'?'<span style="color:#ff4f3a"><strong>ECLIPSE LUNAR</strong>: a Lua entra na sombra da Terra</span>'
      :(e<0.35||e>P-0.35||Math.abs(e-Math.PI)<0.35)?'<span>Sem eclipse: a Lua passou '+(altura()>0?'acima':'abaixo')+' do alinhamento</span>':'<span>Sem alinhamento: sem eclipse</span>';
    q('leitura').innerHTML=`<span><strong>${nome(e)}</strong> · mês ${mes}</span>`+status; }
  function loop(ts){ if(last===null) last=ts; const dt=Math.min(.05,(ts-last)/1000); last=ts;
    if(run){ const ant=fase(); th+=dt*P/12; no-=dt*P/12*0.085; if(fase()<ant) mes++; } draw(); requestAnimationFrame(loop); }
  q('play').onclick=()=>{ run=!run; q('play').textContent=run?'❚❚ Pausar':'▶ Girar'; };
  q('passo').onclick=()=>{ run=false; q('play').textContent='▶ Girar'; const ant=fase(); th+=P/8; no-=P/8*0.085; if(fase()<ant) mes++; };
  requestAnimationFrame(loop);
});
