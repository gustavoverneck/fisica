/* =====================================================================
   consumo.js — calculadora de consumo de energia de uma casa
   Para cada aparelho: potência típica (W) e tempo de uso por dia (h).
   Energia por mês: E = P·t·30 (kWh). Custo com tarifa ajustável
   (valor ilustrativo; a real está na conta de luz). Barras mostram a
   parte de cada aparelho no total. Potências típicas, aproximadas:
   confira a etiqueta do aparelho.
   Na página: [data-consumo] com [data-cs-lista] (tabela gerada), range
   [data-cs-tarifa] (centavos por kWh), saída [data-cs-o-tarifa] e
   [data-cs-leitura].
   ===================================================================== */
document.querySelectorAll('[data-consumo]').forEach(root=>{
  const q=s=>root.querySelector('[data-cs-'+s+']');
  const AP=[{n:'Chuveiro elétrico',p:5500,h:.5,max:2,st:.25},{n:'Geladeira (média)',p:40,h:24,max:24,st:24},{n:'TV',p:100,h:4,max:12,st:1},{n:'Lâmpadas LED (5 × 9 W)',p:45,h:5,max:12,st:1},
    {n:'Ferro de passar',p:1000,h:.25,max:2,st:.25},{n:'Micro-ondas',p:1200,h:.25,max:2,st:.25},{n:'Carregador de celular',p:10,h:3,max:12,st:1}];
  const fmt=(x,k=1)=>x.toLocaleString('pt-BR',{minimumFractionDigits:k,maximumFractionDigits:k});
  q('lista').innerHTML='<table class="compare" style="font-size:.64em"><thead><tr><th>Aparelho</th><th>Potência</th><th>Horas por dia</th><th>kWh/mês</th></tr></thead><tbody>'
    +AP.map((a,i)=>`<tr><td>${a.n}</td><td>${a.p.toLocaleString('pt-BR')} W</td><td>${a.st===24?'24 h (liga e desliga sozinha)':`<input type="range" min="0" max="${a.max}" step="${a.st}" value="${a.h}" data-i="${i}" style="width:7em;vertical-align:middle"> <output data-o="${i}"></output>`}</td><td data-k="${i}"></td></tr>`).join('')+'</tbody></table>';
  function calc(){ const tar=+q('tarifa').value/100; let tot=0; const ks=AP.map(a=>a.p*a.h*30/1000); ks.forEach(k=>tot+=k);
    AP.forEach((a,i)=>{ const o=root.querySelector(`[data-o="${i}"]`); if(o) o.textContent=fmt(a.h,a.h%1?2:0)+' h'; const td=root.querySelector(`[data-k="${i}"]`);
      td.innerHTML=`<span style="display:inline-block;height:.7em;width:${Math.round(ks[i]/Math.max(tot,1)*60)}px;background:#ff4f3a;border:1px solid #111;margin-right:.3em"></span>${fmt(ks[i])}`; });
    const maior=AP[ks.indexOf(Math.max(...ks))].n;
    q('o-tarifa').textContent='R$ '+fmt(tar,2)+' por kWh';
    q('leitura').innerHTML=`<span>Total: <strong>${fmt(tot)} kWh por mês</strong> · custo aproximado: <strong>R$ ${fmt(tot*tar,2)}</strong></span><span>Quem mais pesa: <strong>${maior}</strong>. Potência alta com pouco tempo pode gastar mais que potência baixa o dia todo, ou menos.</span>`; }
  root.addEventListener('input',e=>{ if(e.target.dataset.i!==undefined) AP[+e.target.dataset.i].h=+e.target.value; calc(); });
  calc();
});
