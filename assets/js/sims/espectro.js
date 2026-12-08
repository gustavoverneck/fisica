/* =====================================================================
   espectro.js — espectro eletromagnético com cursor
   Faixa em escala logarítmica de frequência (10⁴ a 10²⁰ Hz). O cursor
   (range) escolhe uma frequência; a leitura mostra o comprimento de onda
   (λ = c/f), a faixa, um uso e se a radiação é ionizante. Acima, uma onda
   desenhada fica mais "apertada" quanto maior a frequência (desenho
   ilustrativo, não em escala). A faixa visível aparece ampliada embaixo.
   Limites entre faixas são aproximados.
   Na página: [data-espectro] com canvas [data-es-cena], range [data-es-f]
   (expoente de 4 a 20) e [data-es-leitura]; botões [data-es-ir="exp"].
   ===================================================================== */
document.querySelectorAll('[data-espectro]').forEach(root=>{
  const q=s=>root.querySelector('[data-es-'+s+']'), cv=q('cena'), P=2*Math.PI, C=3e8;
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const F=[{n:'Ondas de rádio',a:4,b:9,c:'#c9b8ff',u:'rádio AM e FM, TV, celular',ion:false},
           {n:'Micro-ondas',a:9,b:11.5,c:'#9fd4ff',u:'forno de micro-ondas, Wi-Fi, radar',ion:false},
           {n:'Infravermelho',a:11.5,b:14.6,c:'#ff9f43',u:'controle remoto, câmera térmica, calor do Sol',ion:false},
           {n:'Luz visível',a:14.6,b:14.88,c:'#ffd23f',u:'tudo o que enxergamos',ion:false},
           {n:'Ultravioleta',a:14.88,b:16.5,c:'#b36bff',u:'bronzeado e queimadura, esterilização',ion:true},
           {n:'Raios X',a:16.5,b:19,c:'#7d8cff',u:'radiografia, aeroportos',ion:true},
           {n:'Raios gama',a:19,b:20,c:'#ff4f3a',u:'tratamento de câncer, núcleos radioativos',ion:true}];
  let e=8;
  const sup=n=>String(n).replace(/-/g,'⁻').replace(/\d/g,d=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[d]);
  function lamTxt(l){ if(l>=1) return l.toLocaleString('pt-BR',{maximumSignificantDigits:2})+' m'; if(l>=1e-2) return (l*100).toLocaleString('pt-BR',{maximumSignificantDigits:2})+' cm'; if(l>=1e-3) return (l*1000).toLocaleString('pt-BR',{maximumSignificantDigits:2})+' mm';
    if(l>=1e-6) return (l*1e6).toLocaleString('pt-BR',{maximumSignificantDigits:2})+' µm'; if(l>=1e-9) return (l*1e9).toLocaleString('pt-BR',{maximumSignificantDigits:3})+' nm'; return (l*1e12).toLocaleString('pt-BR',{maximumSignificantDigits:2})+' pm'; }
  function corVis(nm){ const h=nm<=440?270-(nm-380)/60*30:nm<=490?240-(nm-440)/50*60:nm<=580?180-(nm-490)/90*120:nm<=645?60-(nm-580)/65*60:0; return `hsl(${Math.max(0,h)},95%,55%)`; }
  function draw(){ const r=cv.getBoundingClientRect(), d=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*d)); cv.height=Math.max(1,Math.round(r.height*d));
    const ctx=cv.getContext('2d'); ctx.setTransform(d,0,0,d,0,0); const w=r.width, h=r.height, fs=Math.max(11,Math.min(14,w/52));
    ctx.font=`700 ${fs}px ${css('--font-body')}`; ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h);
    const L=12, R=w-12, X=x=>L+(R-L)*(x-4)/16, yb=h*.42, hb=h*.16;
    // onda ilustrativa
    const cyc=1.5+(e-4)/16*30; ctx.strokeStyle='#2d5bff'; ctx.lineWidth=3; ctx.beginPath(); for(let i=0;i<=600;i++){ const x=L+(R-L)*i/600, y=h*.17-h*.09*Math.sin(P*cyc*i/600); i?ctx.lineTo(x,y):ctx.moveTo(x,y); } ctx.stroke();
    ctx.fillStyle='#555'; ctx.fillText('onda ilustrativa: mais frequência, cristas mais juntas (fora de escala)',L,h*.32);
    // faixas
    F.forEach(b=>{ ctx.fillStyle=b.c; ctx.fillRect(X(b.a),yb,X(b.b)-X(b.a),hb); });
    const gv=ctx.createLinearGradient(X(14.6),0,X(14.88),0); [[0,'#ff2020'],[.2,'#ff9f20'],[.4,'#ffee20'],[.6,'#30d040'],[.8,'#3070ff'],[1,'#8a2be2']].forEach(([o,c])=>gv.addColorStop(o,c)); ctx.fillStyle=gv; ctx.fillRect(X(14.6),yb,X(14.88)-X(14.6),hb);
    ctx.strokeStyle='#111'; ctx.lineWidth=2.5; ctx.strokeRect(L,yb,R-L,hb);
    ctx.fillStyle='#111'; ctx.textAlign='center'; const rot=[['rádio',6.5],['micro-ondas',10.25],['infraverm.',13],['UV',15.7],['raio X',17.75],['gama',19.5]];
    rot.forEach(([s,x])=>ctx.fillText(s,X(x),yb+hb/2+fs*.35));
    [4,8,12,16,20].forEach(x=>{ ctx.fillText('10'+sup(x)+' Hz',X(x)-(x===4?-16:x===20?22:0),yb+hb+fs+4); });
    ctx.fillText('← menor frequência, maior λ',X(7),yb-8); ctx.fillText('maior frequência, menor λ →',X(17),yb-8);
    // zoom do visível
    const zy=h*.8, zh=h*.1, zx0=X(10.5), zx1=X(18.5); ctx.strokeStyle='#999'; ctx.lineWidth=1.5; ctx.beginPath(); ctx.moveTo(X(14.6),yb+hb); ctx.lineTo(zx0,zy); ctx.moveTo(X(14.88),yb+hb); ctx.lineTo(zx1,zy); ctx.stroke();
    for(let i=0;i<=200;i++){ const nm=700-i*(300/200); ctx.fillStyle=corVis(nm); ctx.fillRect(zx0+(zx1-zx0)*i/200,zy,(zx1-zx0)/200+1,zh); }
    ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.strokeRect(zx0,zy,zx1-zx0,zh); ctx.fillStyle='#111'; ctx.fillText('700 nm',zx0,zy+zh+fs+2); ctx.fillText('400 nm',zx1,zy+zh+fs+2); ctx.fillText('luz visível ampliada',(zx0+zx1)/2,zy+zh+fs+2);
    // cursor
    const xc=X(e); ctx.strokeStyle='#111'; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(xc,yb-2); ctx.lineTo(xc,yb+hb+2); ctx.stroke(); ctx.fillStyle='#111'; ctx.beginPath(); ctx.moveTo(xc,yb-2); ctx.lineTo(xc-7,yb-14); ctx.lineTo(xc+7,yb-14); ctx.fill(); ctx.textAlign='left';
    const f=Math.pow(10,e), lam=C/f, b=F.find(x=>e>=x.a&&e<x.b)||F[F.length-1];
    q('leitura').innerHTML=`<span><strong>${b.n}</strong></span><span>frequência: 10${sup(Math.round(e*10)/10===Math.round(e)?Math.round(e):e.toFixed(1))} Hz · λ ≈ <strong>${lamTxt(lam)}</strong></span><span>uso: ${b.u}</span><span>${b.ion?'<strong style="color:#ff4f3a">ionizante</strong>: pode arrancar elétrons e danificar células; exige proteção e dose controlada':'<strong>não ionizante</strong>: o efeito principal é aquecer'}</span>`; }
  q('f').oninput=()=>{ e=+q('f').value; draw(); };
  root.querySelectorAll('[data-es-ir]').forEach(bt=>bt.onclick=()=>{ e=+bt.dataset.esIr; q('f').value=e; draw(); });
  new ResizeObserver(draw).observe(cv); draw();
});
