/* =====================================================================
   matriz-es.js — painel com dados oficiais de energia elétrica (ES e Brasil)
   Três vistas em barras horizontais:
   - "capacidade": capacidade instalada de geração elétrica no ES, por tipo
     (ARSP, Informações Energéticas jul–set 2026, p. 2; total 3 207 MW).
   - "origem": de onde veio a eletricidade consumida no ES (geração local
     × importação do sistema interligado), 2014 e 2025 (ARSP, mesmo boletim,
     p. 12).
   - "brasil": geração elétrica no Brasil por fonte em 2025 (EPE, BEN 2026,
     Relatório Síntese, p. 36).
   Capacidade (MW) e geração (energia) são grandezas diferentes: o painel
   avisa isso. Na página: [data-matriz-es] com canvas [data-me-cena], botões
   [data-me-vista] e [data-me-leitura].
   ===================================================================== */
document.querySelectorAll('[data-matriz-es]').forEach(root=>{
  const q=s=>root.querySelector('[data-me-'+s+']'), cv=q('cena');
  const css=n=>getComputedStyle(document.body).getPropertyValue(n).trim();
  const V={
    capacidade:{t:'Capacidade instalada no ES (set/2026, ARSP)',u:'MW',d:[['Solar (geração distribuída, telhados)',1373.1+0,'#ffd23f'],['Termelétricas',1257.0,'#555'],['Hidrelétricas grandes (UHE)',313.3,'#2d5bff'],['Pequenas hidrelétricas (PCH e CGH)',227.3,'#9fd4ff'],['Solar (usinas registradas)',36.2,'#ffb000']],
      n:'Total: 3 207 MW. A solar em telhados e terrenos (geração distribuída) já é a maior fatia da capacidade, mas só gera de dia.'},
    origem:{t:'Eletricidade consumida no ES: gerada aqui ou importada? (ARSP)',u:'%',d:[['2014: gerada no ES',47.7,'#11a36a'],['2014: importada',52.3,'#ff4f3a'],['2025: gerada no ES',61.7,'#11a36a'],['2025: importada',38.3,'#ff4f3a']],
      n:'O ES recebe parte da energia de outros estados pelas linhas de transmissão do sistema interligado nacional.'},
    brasil:{t:'Geração elétrica no Brasil por fonte, 2025 (EPE)',u:'%',d:[['Hidráulica',51.2,'#2d5bff'],['Eólica',14.9,'#7ccf6a'],['Solar',11.4,'#ffd23f'],['Biomassa',8.4,'#8d5524'],['Gás natural',7.5,'#999'],['Carvão',2.2,'#333'],['Nuclear',2.0,'#c9b8ff'],['Derivados de petróleo',1.5,'#555']],
      n:'Cerca de 87% da eletricidade gerada no Brasil vem de fontes renováveis.'}};
  let vista='capacidade';
  function draw(){ const r=cv.getBoundingClientRect(), dp=window.devicePixelRatio||1; cv.width=Math.max(1,Math.round(r.width*dp)); cv.height=Math.max(1,Math.round(r.height*dp));
    const ctx=cv.getContext('2d'); ctx.setTransform(dp,0,0,dp,0,0); const w=r.width, h=r.height, fs=Math.max(11,Math.min(14,w/50)), v=V[vista];
    ctx.fillStyle='#fffaf0'; ctx.fillRect(0,0,w,h); ctx.font=`800 ${fs+1}px ${css('--font-body')}`; ctx.fillStyle='#111'; ctx.fillText(v.t,10,fs+8);
    const max=Math.max(...v.d.map(x=>x[1])), L=Math.min(w*.42,260), top=fs*2.6, bh=Math.min(30,(h-top-10)/v.d.length-8);
    ctx.font=`700 ${fs}px ${css('--font-body')}`;
    v.d.forEach(([n,val,c],k)=>{ const y=top+k*(bh+8), bw=(w-L-100)*val/max; ctx.fillStyle='#111'; ctx.textAlign='right'; ctx.fillText(n,L-8,y+bh*.68);
      ctx.fillStyle=c; ctx.strokeStyle='#111'; ctx.lineWidth=2; ctx.fillRect(L,y,bw,bh); ctx.strokeRect(L,y,bw,bh);
      ctx.fillStyle='#111'; ctx.textAlign='left'; ctx.fillText(val.toLocaleString('pt-BR',{maximumFractionDigits:1})+' '+v.u,L+bw+6,y+bh*.68); });
    q('leitura').innerHTML=`<span>${v.n}</span>${vista!=='origem'?'<span>Atenção: capacidade (MW) é o máximo que as usinas podem entregar; geração é a energia realmente produzida.</span>':''}`;
    root.querySelectorAll('[data-me-vista]').forEach(b=>b.classList.toggle('primary',b.dataset.meVista===vista)); }
  root.querySelectorAll('[data-me-vista]').forEach(b=>b.onclick=()=>{ vista=b.dataset.meVista; draw(); });
  new ResizeObserver(draw).observe(cv); draw();
});
