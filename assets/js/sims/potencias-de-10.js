/* =====================================================================
   potencias-de-10.js — "Do próton ao universo"
   Régua logarítmica com objetos reais. Precisa na página:
   canvas#ruler, input#in-obj, botões #b-menor e #b-maior,
   e os campos #s-nome, #s-valor, #s-og e #s-razao.
   ===================================================================== */
(function(){
  const ruler=document.getElementById('ruler'); if(!ruler) return;
  // valor = a × 10^n (tamanho típico, em metros)
  const OBJ=[
    {nome:'Próton', a:1.7, n:-15, o:'diâmetro'},
    {nome:'Átomo de hidrogênio', a:1, n:-10, o:'diâmetro'},
    {nome:'Vírus da gripe', a:1, n:-7, o:'diâmetro'},
    {nome:'Hemácia', a:7, n:-6, o:'diâmetro'},
    {nome:'Fio de cabelo', a:1, n:-4, o:'espessura'},
    {nome:'Formiga', a:3, n:-3, o:'comprimento'},
    {nome:'Pessoa', a:1.7, n:0, o:'altura'},
    {nome:'Campo de futebol', a:1, n:2, o:'comprimento'},
    {nome:'Terceira Ponte', a:3.3, n:3, o:'comprimento'},
    {nome:'Planeta Terra', a:1.27, n:7, o:'diâmetro'},
    {nome:'Terra até a Lua', a:3.84, n:8, o:'distância'},
    {nome:'Terra até o Sol', a:1.5, n:11, o:'distância'},
    {nome:'Ano-luz', a:9.46, n:15, o:'distância'},
    {nome:'Via Láctea', a:1, n:21, o:'diâmetro'},
    {nome:'Universo observável', a:8.8, n:26, o:'diâmetro'}
  ];
  const inp=document.getElementById('in-obj');
  inp.max=OBJ.length-1;
  const fmtA=a=>a.toLocaleString('pt-BR',{maximumFractionDigits:2}).replace(',', '{,}');
  const og=o=>o.a<Math.sqrt(10)?o.n:o.n+1;
  const lg=o=>Math.log10(o.a)+o.n;
  let i=+inp.value, C={};
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  function fit(){const r=ruler.getBoundingClientRect(),d=window.devicePixelRatio||1;
    ruler.width=Math.max(1,Math.round(r.width*d));ruler.height=Math.max(1,Math.round(r.height*d));
    const ctx=ruler.getContext('2d');ctx.setTransform(d,0,0,d,0,0);C={ctx,w:r.width,h:r.height};}
  function draw(){
    const {ctx,w,h}=C; if(!ctx) return;
    ctx.clearRect(0,0,w,h);
    const L=Math.max(24,w*.04), N0=-16, N1=28, X=v=>L+(w-2*L)*(v-N0)/(N1-N0), y=h*.55;
    const font=css('--font-body'), ink=css('--sim-text'), muted=css('--sim-muted');
    const fs=Math.max(12,Math.min(20,w/42)), step=w<520?10:5;
    ctx.fillStyle=css('--sim-road'); ctx.fillRect(L-8,y-10,w-2*L+16,20);
    ctx.strokeStyle=ink; ctx.fillStyle=muted; ctx.lineWidth=2; ctx.textAlign='center'; ctx.textBaseline='top';
    for(let n=(step===10?-10:-15);n<=25;n+=step){
      ctx.beginPath();ctx.moveTo(X(n),y+10);ctx.lineTo(X(n),y+20);ctx.stroke();
      ctx.font=`700 ${fs}px ${font}`; const base='10', ex=String(n).replace('-','−');
      const bw=ctx.measureText(base).width; ctx.font=`700 ${fs*.7}px ${font}`; const ew=ctx.measureText(ex).width;
      const x0=X(n)-(bw+ew)/2;
      ctx.textAlign='left'; ctx.font=`700 ${fs}px ${font}`; ctx.fillText(base,x0,y+24);
      ctx.font=`700 ${fs*.7}px ${font}`; ctx.fillText(ex,x0+bw,y+20); ctx.textAlign='center';
    }
    ctx.font=`600 ${fs}px ${font}`; ctx.textAlign='left'; ctx.fillStyle=muted; ctx.fillText('metros (escala de potências de 10)',L,y+24+fs*1.6);
    OBJ.forEach((o,k)=>{
      const cur=k===i; ctx.fillStyle=cur?css('--sim-car'):css('--sim-mark');
      ctx.beginPath(); ctx.arc(X(lg(o)),y,cur?11:6,0,7); ctx.fill();
      if(cur){ ctx.strokeStyle=ink; ctx.lineWidth=3; ctx.stroke(); }
    });
    const o=OBJ[i], x=X(lg(o));
    ctx.font=`800 ${fs*1.3}px ${font}`; ctx.fillStyle=ink; ctx.textBaseline='bottom';
    ctx.textAlign= x<w*.2?'left':x>w*.8?'right':'center';
    ctx.fillText(o.nome,x,y-18);
  }
  function update(){
    i=+inp.value; const o=OBJ[i];
    document.getElementById('s-nome').textContent=o.nome;
    tex(document.getElementById('s-valor'),`${o.o === 'distância' ? 'd' : 'L'} \\approx ${fmtA(o.a)} \\times 10^{${o.n}}\\ \\text{m}`, `${o.a} × 10^${o.n} m`);
    tex(document.getElementById('s-og'),`\\text{Ordem de grandeza: } 10^{${og(o)}}\\ \\text{m}`, `OG: 10^${og(o)} m`);
    const r=document.getElementById('s-razao');
    if(i>0){ const prev=OBJ[i-1], f=Math.round(lg(o)-lg(prev));
      tex(r,`\\text{cerca de } 10^{${f}} \\text{ vezes o anterior (${prev.nome.toLowerCase()})}`, `cerca de 10^${f} vezes o anterior`); }
    else r.textContent='O menor objeto da lista.';
    draw();
  }
  inp.addEventListener('input',update);
  document.getElementById('b-menor').onclick=()=>{inp.value=Math.max(0,i-1);update();};
  document.getElementById('b-maior').onclick=()=>{inp.value=Math.min(OBJ.length-1,i+1);update();};
  function resize(){fit();draw();}
  window.addEventListener('resize',resize);
  document.addEventListener('slidechange',()=>requestAnimationFrame(resize));
  if(document.fonts) document.fonts.ready.then(resize);
  update(); resize();
})();
