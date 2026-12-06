/* Invariantes físicos dos mesmos modelos usados no navegador. node ferramentas/testar_termica.cjs */
const assert=require('node:assert/strict');
const M=require('../assets/js/sims/termica-modelos.js');
const perto=(a,b)=>assert.ok(Math.abs(a-b)<1e-8*Math.max(1,Math.abs(a),Math.abs(b)),`${a} != ${b}`);
let casos=0;
for(const [tipo,cfg] of Object.entries(M.configs)){
 // Todos os cantos do espaço de controles, incluindo início e fim dos processos.
 for(let mask=0;mask<2**cfg.c.length;mask++)for(const etapa of [0,.25,.5,.75,1]){
  const s={etapa};cfg.c.forEach((c,i)=>s[c[0]]=c[(mask>>i)&1?3:2]);
  const d=M.calcular(tipo,s),e=d.estado;
  for(const x of [...Object.values(e),...d.curvas.flat(2),...d.dominio,...d.ponto])if(typeof x==='number')assert.ok(Number.isFinite(x),tipo);
  const [xmin,xmax,ymin,ymax]=d.dominio;assert.ok(xmin<xmax&&ymin<ymax,tipo);
  assert.ok(d.ponto[0]>=xmin-1e-8&&d.ponto[0]<=xmax+1e-8&&d.ponto[1]>=ymin-1e-8&&d.ponto[1]<=ymax+1e-8,tipo+' ponto fora do gráfico');
  if(tipo==='escalas'){perto((e.f-32)*5/9,e.c);perto(e.k-e.c,273.15);}
  if(tipo==='sensivel')perto(e.q,e.m*e.c*(e.t-20));
  if(tipo==='equilibrio'){perto(e.qa+e.qb,0);assert.ok(e.tf>=Math.min(s.a,s.b)&&e.tf<=Math.max(s.a,s.b));if(etapa===1)perto(e.ta,e.tb);}
  if(['gases','isoterma','isobara','isocora','trabalho'].includes(tipo))perto(e.p*e.v,e.n*M.R*e.t);
  if(tipo==='primeira')perto(e.uf-2000,e.q-e.w);
  if(['ciclo','maquina','carnot','refrigerador'].includes(tipo)){perto(e.qh-e.qc,e.w);assert.ok(e.qh>=e.qc&&e.w>=0);}
  if(tipo==='maquina')assert.ok(e.eta<=1-e.tc/e.th);
  if(tipo==='refrigerador')assert.ok(e.cop<=e.tc/(e.th-e.tc));
  if(tipo==='entropia'){perto(e.sh+e.sc,e.total);assert.ok(e.total>0);}
  if(tipo==='livre'){perto(e.q-e.w,e.du);assert.ok(e.ds>=0);if(s.r===1)perto(e.ds,0);}
  if(tipo==='radiacao'){perto(e.emitida-e.absorvida,e.p);if(s.t===s.a)perto(e.p,0);}
  casos++;
 }
}
// Continuidade da curva de aquecimento e proporcionalidade com a massa.
for(const m of [.1,.2,.5])for(const q of [4.2,37.6,79.6,305.6]){
 const x=q*m/.1,a=M.fase(x-1e-8,m),b=M.fase(x+1e-8,m);
 assert.ok(Math.abs(a.t-b.t)<1e-5,'descontinuidade de temperatura');
}
perto(M.calcular('dilatacao',{t:50,l:2,a:12}).estado.delta,.0012);
perto(M.calcular('livre',{r:2,n:1}).estado.ds,5.762825659175385);
console.log(`OK: ${casos} estados, 20 modelos, conservação de energia, limites e continuidade.`);
