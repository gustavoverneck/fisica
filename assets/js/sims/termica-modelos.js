/* Modelos matemáticos dos laboratórios térmicos. Sem dependências.
   Unidades: °C/K; kg; J (ou kJ indicado); kPa e L em gases (kPa·L = J).
   Convenção: Q entra; W é realizado pelo sistema; ΔU = Q - W.
   Exporta no navegador e no Node para conferir as mesmas equações usadas na aula. */
(function(global){
 const R=8.314,sigma=5.67e-8;
 const configs={
 escalas:{c:[['t','Temperatura',-20,100,1,20,'°C']],a:'t',inicio:-20,nota:'Mesmo estado térmico nas três escalas. Partículas esquemáticas; não há escala molecular.'},
 dilatacao:{c:[['t','Variação ΔT',0,100,1,50,'°C'],['l','Comprimento inicial',1,5,.5,2,'m'],['a','Coeficiente α',5,30,1,12,'× 10⁻⁶ K⁻¹']],a:'t',inicio:0,nota:'Material isotrópico, α constante e pequenas deformações. Dilatação no desenho ampliada 200×.'},
 sensivel:{c:[['q','Energia recebida Q',0,84,1,42,'kJ'],['m','Massa',.5,2,.1,1,'kg'],['c','Calor específico',500,4200,100,4200,'J/(kg·K)']],a:'q',inicio:0,nota:'T₀ = 20 °C; c constante; sem mudança de fase nem perdas. Q positivo aquece.'},
 equilibrio:{c:[['a','Temperatura A',20,90,1,80,'°C'],['b','Temperatura B',10,40,1,20,'°C'],['m','Massa de A',.5,2,.1,1,'kg']],a:'etapa',inicio:0,nota:'Sistema isolado, mesma substância (c = 4200 J/(kg·K)), mB = 1 kg; sem mudança de fase. Ritmo apenas ilustrativo.'},
 fases:{c:[['q','Energia recebida',0,310,1,50,'kJ'],['m','Massa',.1,.5,.1,.1,'kg']],a:'q',inicio:0,nota:'Água pura a 1 atm; início em −20 °C. Adote c gelo = 2100, c água = 4200, c vapor = 2000 J/(kg·K), Lf = 334 e Lv = 2260 kJ/kg.'},
 conducao:{c:[['k','Condutividade k',.05,1,.05,.5,'W/(m·K)'],['l','Espessura',.02,.2,.01,.1,'m'],['d','Diferença ΔT',10,50,1,20,'K']],a:'d',inicio:10,nota:'Parede plana, A = 1 m²; regime estacionário e k constante. Gráfico varia L com k, A e ΔT fixos.'},
 conveccao:{c:[['a','Região quente',30,80,1,60,'°C'],['b','Região fria',10,25,1,20,'°C']],a:'a',inicio:30,nota:'Circulação qualitativa; não resolve hidrodinâmica. A razão de densidades usa ar ideal de mesma composição e pressão.'},
 radiacao:{c:[['t','Corpo',300,600,10,400,'K'],['a','Ambiente',250,300,10,300,'K'],['e','Emissividade',.1,1,.1,.8,'']],a:'t',inicio:300,nota:'Corpo cinzento; A = 1 m²; ambiente grande e uniforme; σ = 5,67 × 10⁻⁸ W/(m²·K⁴). Há emissão e absorção; o painel mostra o fluxo líquido.'},
 gases:{c:[['t','Temperatura',200,600,10,300,'K'],['v','Volume',5,30,1,10,'L'],['n','Quantidade',.5,2,.1,1,'mol']],a:'t',inicio:200,nota:'Gás ideal. Pressão absoluta; R = 8,314 J/(mol·K). Curva p × V com n e T atuais fixos. Partículas sem escala.'},
 isoterma:{c:[['r','Razão V/V₀',.5,2,.05,1.5,''],['t','Temperatura fixa',200,600,10,300,'K']],a:'r',inicio:1,nota:'n = 1 mol; V₀ = 10 L; T constante. A varredura representa estados de equilíbrio, não velocidade real do pistão.'},
 isobara:{c:[['r','Razão T/T₀',.5,2,.05,1.5,''],['p','Pressão fixa',100,300,10,200,'kPa']],a:'r',inicio:1,nota:'n = 1 mol; T₀ = 300 K; p constante. O gráfico usa temperatura absoluta.'},
 isocora:{c:[['r','Razão T/T₀',.5,2,.05,1.5,''],['v','Volume fixo',5,20,1,10,'L']],a:'r',inicio:1,nota:'n = 1 mol; T₀ = 300 K; V constante. O volume do recipiente não muda.'},
 trabalho:{c:[['p','Pressão externa',100,300,10,200,'kPa'],['v','Volume final',5,20,.5,15,'L']],a:'v',inicio:10,nota:'Processo quase estático isobárico; V₀ = 10 L. W = pΔV; 1 kPa·L = 1 J. Expansão: W > 0; compressão: W < 0.'},
 primeira:{c:[['q','Calor Q',-500,1000,50,600,'J'],['w','Trabalho W',-500,1000,50,200,'J']],a:'q',inicio:0,nota:'Sistema fechado; U₀ = 2000 J. Q > 0 entra; W > 0 sai como trabalho. Setas mostram os sentidos das transferências; U é energia armazenada.'},
 ciclo:{c:[['p','Pressão superior',200,400,10,300,'kPa'],['v','Volume máximo',15,25,1,20,'L']],a:'etapa',inicio:0,nota:'Ciclo retangular horário de gás ideal monoatômico; p inferior = 100 kPa, V mínimo = 10 L. Calor é trocado a temperaturas variáveis ao longo dos trechos.'},
 maquina:{c:[['q','Calor recebido Qq',100,1000,50,1000,'J'],['e','Rendimento',10,45,5,30,'%']],a:'q',inicio:100,nota:'Reservatórios: Tq = 600 K e Tf = 300 K. Rendimento escolhido abaixo do limite de Carnot (50%). Valores por ciclo.'},
 carnot:{c:[['a','Reservatório quente',400,800,20,600,'K'],['b','Reservatório frio',250,350,10,300,'K']],a:'b',inicio:250,nota:'Máquina reversível ideal; Qq = 1000 J por ciclo. Limite teórico; não é rendimento garantido de máquina real.'},
 refrigerador:{c:[['q','Calor retirado Qf',100,600,50,300,'J'],['w','Trabalho recebido',100,300,25,100,'J']],a:'q',inicio:100,nota:'Tf = 270 K, Tq = 300 K. COP = Qf/W não é rendimento de máquina térmica. Os intervalos ficam abaixo do limite reversível COP = 9.'},
 entropia:{c:[['q','Calor transferido',100,1000,50,600,'J'],['a','Reservatório quente',400,700,20,600,'K'],['b','Reservatório frio',250,350,10,300,'K']],a:'q',inicio:100,nota:'Dois reservatórios grandes, temperaturas constantes; transferência sem trabalho. ΔS dos reservatórios = Q/T com o sinal de cada um.'},
 livre:{c:[['r','Razão Vf/Vi',1,3,.1,2,''],['n','Quantidade de gás',.5,2,.1,1,'mol']],a:'r',inicio:1,nota:'Expansão livre de gás ideal em recipiente isolado: Q = W = ΔU = 0. Compara estados inicial e final; não representa estados intermediários de equilíbrio.'}
 };
 function fase(q,m){const e=q*1000,a=m*2100*20,b=a+m*334000,c=b+m*4200*100,d=c+m*2260000;
  if(e<a)return{t:-20+e/(m*2100),fase:'gelo',fracao:0};if(e<b)return{t:0,fase:'fusão',fracao:(e-a)/(b-a)};if(e<c)return{t:(e-b)/(m*4200),fase:'água líquida',fracao:1};if(e<d)return{t:100,fase:'vaporização',fracao:(e-c)/(d-c)};return{t:100+(e-d)/(m*2000),fase:'vapor',fracao:1};}
 const linha=(a,b,fn)=>Array.from({length:101},(_,i)=>{const x=a+(b-a)*i/100;return[x,fn(x)];});
 function calcular(tipo,s,op={}){
  let e={},f='',ls=[],curvas=[],ponto=[0,0],dom=[0,1,0,1],eixos=['',''];const add=(nome,v,u)=>ls.push([nome,v,u]);
  if(tipo==='escalas'){e={c:s.t,k:s.t+273.15,f:1.8*s.t+32};f='T=t_C+273{,}15\\qquad t_F=1{,}8t_C+32';add('Celsius',e.c,'°C');add('Fahrenheit',e.f,'°F');add('Kelvin',e.k,'K');curvas=[linha(-20,100,x=>1.8*x+32)];ponto=[e.c,e.f];dom=[-20,100,-10,220];eixos=['tC (°C)','tF (°F)'];}
  if(tipo==='dilatacao'){const a=s.a*1e-6,j=op.geometria==='volume'?3:op.geometria==='area'?2:1,base=s.l**j;e={l0:s.l,a,dt:s.t,j,base,delta:base*j*a*s.t,final:base*(1+j*a*s.t),fator:1+200*a*s.t};f=j===1?'\\Delta L=L_0\\alpha\\Delta T':j===2?'\\Delta A\\approx A_0(2\\alpha)\\Delta T':'\\Delta V\\approx V_0(3\\alpha)\\Delta T';add(j===1?'ΔL':j===2?'ΔA':'ΔV',e.delta*1000,j===1?'mm':j===2?'× 10⁻³ m²':'× 10⁻³ m³');add('ΔT',s.t,'K');add('α',s.a,'× 10⁻⁶ K⁻¹');curvas=[linha(0,100,x=>base*j*a*x*1000)];ponto=[s.t,e.delta*1000];dom=[0,100,0,Math.max(.01,base*j*a*100*1000)];eixos=['ΔT (K)',j===1?'ΔL (mm)':j===2?'ΔA (10⁻³ m²)':'ΔV (10⁻³ m³)'];}
  if(tipo==='sensivel'){e={q:s.q*1000,m:s.m,c:s.c,dt:s.q*1000/(s.m*s.c),t:20+s.q*1000/(s.m*s.c)};f='Q=mc\\Delta T\\qquad \\Delta T=\\dfrac{Q}{mc}';add('Q',s.q,'kJ');add('ΔT',e.dt,'K');add('T final',e.t,'°C');curvas=[linha(0,84,x=>20+x*1000/(s.m*s.c))];ponto=[s.q,e.t];dom=[0,84,0,20+84000/(s.m*s.c)];eixos=['Q (kJ)','T (°C)'];}
  if(tipo==='equilibrio'){const tf=(s.m*s.a+s.b)/(s.m+1),u=s.etapa??1;e={tf,ta:s.a+(tf-s.a)*u,tb:s.b+(tf-s.b)*u,qa:s.m*4200*(tf-s.a)*u,qb:4200*(tf-s.b)*u,m:s.m};f='m_Ac(T_f-T_A)+m_Bc(T_f-T_B)=0';add('T de A',e.ta,'°C');add('T de B',e.tb,'°C');add('Tf',tf,'°C');curvas=[linha(0,1,x=>s.a+(tf-s.a)*x),linha(0,1,x=>s.b+(tf-s.b)*x)];ponto=[u,e.ta];dom=[0,1,0,100];eixos=['Etapa (ilustrativa)','T (°C)'];}
  if(tipo==='fases'){e={...fase(s.q,s.m),q:s.q*1000,m:s.m};f='Q_{sens}=mc\\Delta T\\qquad Q_{fase}=mL';add('Q',s.q,'kJ');add('T',e.t,'°C');add('Estado',e.fase,'');const pontos=[0,4.2,37.6,79.6,305.6,310].map(x=>x*s.m/.1);curvas=[pontos.map(x=>[x,fase(x,s.m).t])];ponto=[s.q,e.t];dom=[0,310*s.m/.1,-20,130];eixos=['Q (kJ)','T (°C)'];}
  if(tipo==='conducao'){e={p:s.k*s.d/s.l,k:s.k,l:s.l,dt:s.d};f='\\dfrac{Q}{\\Delta t}=P=\\dfrac{kA\\Delta T}{L}';add('P',e.p,'W');add('L',s.l,'m');add('ΔT',s.d,'K');curvas=[linha(.02,.2,x=>s.k*s.d/x)];ponto=[s.l,e.p];dom=[.02,.2,0,s.k*s.d/.02];eixos=['L (m)','P (W)'];}
  if(tipo==='conveccao'){e={ta:s.a,tb:s.b,ratio:(s.b+273.15)/(s.a+273.15)};f='\\rho=\\dfrac{m}{V}\\qquad \\dfrac{\\rho_q}{\\rho_f}=\\dfrac{T_f}{T_q}';add('T quente',s.a,'°C');add('T fria',s.b,'°C');add('ρq/ρf',e.ratio,'');curvas=[linha(30,80,x=>(s.b+273.15)/(x+273.15))];ponto=[s.a,e.ratio];dom=[30,80,.7,1];eixos=['T quente (°C)','ρq/ρf'];}
  if(tipo==='radiacao'){e={t:s.t,ta:s.a,eps:s.e,emitida:s.e*sigma*s.t**4,absorvida:s.e*sigma*s.a**4,p:s.e*sigma*(s.t**4-s.a**4)};f='P_{liq}=\\varepsilon\\sigma A(T^4-T_a^4)';add('Emite',e.emitida,'W');add('Absorve',e.absorvida,'W');add('Líquido',e.p,'W');curvas=[linha(300,600,x=>s.e*sigma*(x**4-s.a**4))];ponto=[s.t,e.p];dom=[300,600,0,Math.max(1,s.e*sigma*(600**4-s.a**4))];eixos=['T corpo (K)','P líquido (W)'];}
  if(['gases','isoterma','isobara','isocora','trabalho'].includes(tipo)){
   let n=s.n||1,t=s.t||300,v=s.v||10,p;
   if(tipo==='isoterma')v=10*s.r;
   if(tipo==='isobara'){t=300*s.r;p=s.p;v=n*R*t/p;}
   else{if(tipo==='isocora')t=300*s.r;if(tipo==='trabalho'){p=s.p;t=p*v/R;}else p=n*R*t/v;}
   e={n,t,v,p,u:1.5*n*R*t,w:tipo==='trabalho'?p*(v-10):0};
   if(tipo==='isobara'){f='\\dfrac{V}{T}=\\dfrac{nR}{p}=\\text{constante}';curvas=[linha(0,600,x=>n*R*x/p)];ponto=[t,v];dom=[0,600,0,n*R*600/p];eixos=['T (K)','V (L)'];}
   else if(tipo==='isocora'){f='\\dfrac{p}{T}=\\dfrac{nR}{V}=\\text{constante}';curvas=[linha(0,600,x=>n*R*x/v)];ponto=[t,p];dom=[0,600,0,n*R*600/v];eixos=['T (K)','p (kPa)'];}
   else if(tipo==='trabalho'){f='W=p(V_f-V_i)';curvas=[[[5,p],[20,p]]];ponto=[v,p];dom=[5,20,0,350];eixos=['V (L)','p (kPa)'];add('W',e.w,'J');}
   else{f=tipo==='isoterma'?'pV=nRT=\\text{constante}':'pV=nRT';curvas=[linha(5,30,x=>n*R*t/x)];ponto=[v,p];dom=[5,30,0,n*R*t/5];eixos=['V (L)','p (kPa)'];}
   add('p',p,'kPa');add('V',v,'L');if(tipo!=='trabalho')add('T',t,'K');
  }
  if(tipo==='primeira'){e={q:s.q,w:s.w,du:s.q-s.w,uf:2000+s.q-s.w};f='\\Delta U=Q-W';add('Q',e.q,'J');add('W',e.w,'J');add('ΔU',e.du,'J');curvas=[linha(-500,1000,x=>x-s.w)];ponto=[s.q,e.du];dom=[-500,1000,-1500,1500];eixos=['Q (J)','ΔU (J)'];}
  if(tipo==='ciclo'){const u=(s.etapa??0)*4,i=Math.min(3,Math.floor(u)),z=u-i,vi=10,vf=s.v,pi=100,pf=s.p,vertices=[[vi,pi],[vi,pf],[vf,pf],[vf,pi],[vi,pi]];const p0=vertices[i],p1=vertices[i+1];e={v:p0[0]+(p1[0]-p0[0])*z,p:p0[1]+(p1[1]-p0[1])*z,w:(pf-pi)*(vf-vi),qh:1.5*vi*(pf-pi)+2.5*pf*(vf-vi),qc:1.5*vf*(pf-pi)+2.5*pi*(vf-vi),t:0};e.t=e.p*e.v/R;f='W_{ciclo}=\\text{área interna}=Q_{entra}-Q_{sai}';add('W/ciclo',e.w,'J');add('Q entra/ciclo',e.qh,'J');add('Q sai/ciclo',e.qc,'J');curvas=[vertices];ponto=[e.v,e.p];dom=[5,30,0,450];eixos=['V (L)','p (kPa)'];}
  if(['maquina','carnot','refrigerador'].includes(tipo)){
   if(tipo==='maquina'){e={qh:s.q,eta:s.e/100,th:600,tc:300};e.w=e.qh*e.eta;e.qc=e.qh-e.w;f='Q_q=W+Q_f\\qquad\\eta=\\dfrac{W}{Q_q}';curvas=[linha(0,1000,x=>x*s.e/100)];ponto=[e.qh,e.w];dom=[0,1000,0,500];eixos=['Qq (J)','W (J)'];}
   if(tipo==='carnot'){e={qh:1000,th:s.a,tc:s.b,eta:1-s.b/s.a};e.w=e.qh*e.eta;e.qc=e.qh-e.w;f='\\eta_C=1-\\dfrac{T_f}{T_q}';curvas=[linha(200,s.a,x=>100*(1-x/s.a))];ponto=[s.b,e.eta*100];dom=[200,s.a,0,100];eixos=['Tf (K)','ηC (%)'];}
   if(tipo==='refrigerador'){e={qc:s.q,w:s.w,qh:s.q+s.w,th:300,tc:270,cop:s.q/s.w};f='Q_q=Q_f+W\\qquad COP=\\dfrac{Q_f}{W}';curvas=[linha(100,300,x=>s.q/x)];ponto=[s.w,e.cop];dom=[100,300,0,6];eixos=['W (J)','COP'];}
   add('Q quente',e.qh,'J');add('Q frio',e.qc,'J');add(tipo==='refrigerador'?'COP':'η',tipo==='refrigerador'?e.cop:e.eta*100,tipo==='refrigerador'?'':'%');
  }
  if(tipo==='entropia'){e={q:s.q,th:s.a,tc:s.b,sh:-s.q/s.a,sc:s.q/s.b,total:s.q*(1/s.b-1/s.a)};f='\\Delta S_{total}=-\\dfrac{Q}{T_q}+\\dfrac{Q}{T_f}';add('ΔS quente',e.sh,'J/K');add('ΔS frio',e.sc,'J/K');add('ΔS total',e.total,'J/K');curvas=[linha(250,350,x=>s.q*(1/x-1/s.a))];ponto=[s.b,e.total];dom=[250,350,0,Math.max(.1,s.q*(1/250-1/s.a))];eixos=['Tf (K)','ΔS total (J/K)'];}
  if(tipo==='livre'){e={r:s.r,n:s.n,t:300,v:10*s.r,ds:s.n*R*Math.log(s.r),q:0,w:0,du:0};f='\\Delta S=nR\\ln\\!\\left(\\dfrac{V_f}{V_i}\\right)\\quad(Q=W=0)';add('Vf/Vi',e.r,'');add('T final',300,'K');add('ΔS gás',e.ds,'J/K');curvas=[linha(1,3,x=>s.n*R*Math.log(x))];ponto=[s.r,e.ds];dom=[1,3,0,s.n*R*Math.log(3)];eixos=['Vf/Vi','ΔS (J/K)'];}
  return{estado:e,formula:f,leituras:ls,curvas,ponto,dominio:dom,eixos};
 }
 const api={configs,calcular,fase,R,sigma};if(typeof module!=='undefined'&&module.exports)module.exports=api;else global.TermicaModelos=api;
})(typeof window!=='undefined'?window:globalThis);
