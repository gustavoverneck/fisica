/* Laboratórios térmicos reutilizáveis. Requer termica-modelos.js e aula.js.
   Montagem: <div data-termico="tipo" data-opcoes='{"inicial":{},"geometria":"area"}'></div>.
   Equação, leituras, cena e gráfico usam o mesmo estado. Partículas esquemáticas.
   Animação varre um controle em 5 s (não é taxa física); pausa ao sair do slide. */
(function(){
 const M=window.TermicaModelos,fmt=n=>typeof n==='string'?n:n.toLocaleString('pt-BR',{maximumFractionDigits:2});
 document.querySelectorAll('[data-termico]').forEach(root=>{
  const tipo=root.dataset.termico,cfg=M.configs[tipo],op=JSON.parse(root.dataset.opcoes||'{}');if(!cfg)return;
  const s={etapa:0};cfg.c.forEach(c=>s[c[0]]=op.inicial?.[c[0]]??c[5]);
  root.classList.add('termico');root.innerHTML=`<div class="th-paineis"><canvas class="card th-cena" data-th-cena role="img" aria-label="Esquema térmico"></canvas><canvas class="card th-grafico" data-th-grafico role="img" aria-label="Gráfico ligado ao estado"></canvas></div><div class="th-leituras" data-th-leituras></div><div class="th-controles">${cfg.c.map(c=>`<label>${c[1]} <output data-th-output="${c[0]}"></output><input type="range" data-th-param="${c[0]}" min="${c[2]}" max="${c[3]}" step="${c[4]}" value="${s[c[0]]}" aria-label="${c[1]} (${c[6]||'sem unidade'})"></label>`).join('')}</div><div class="btns"><button class="btn primary" data-th-play>▶ Animar relação</button><button class="btn" data-th-passo>+ Etapa</button><button class="btn" data-th-reset>Reiniciar</button><button class="btn" data-th-equacao>Mostrar equação</button></div><div class="th-formula card" data-th-formula hidden></div><p class="th-nota">${cfg.nota}</p>`;
  const $=n=>root.querySelector('[data-th-'+n+']'),scene=$('cena'),grafico=$('grafico'),play=$('play');let ativo=false,raf=null,ultimo=null,u=0,tempo=0,alvo=null,mostra=!!op.equacao,cache='',formulaCache='';
  const cor=n=>getComputedStyle(root).getPropertyValue(n).trim();
  function parar(){ativo=false;ultimo=null;if(raf!==null)cancelAnimationFrame(raf);raf=null;play.textContent='▶ Animar relação';}
  function fit(c){const r=c.getBoundingClientRect(),d=devicePixelRatio||1;c.width=Math.max(1,Math.round(r.width*d));c.height=Math.max(1,Math.round(r.height*d));const ctx=c.getContext('2d');ctx.setTransform(d,0,0,d,0,0);return{ctx,w:r.width,h:r.height};}
  function texto(c,str,x,y,align='center',color='--ink',size=null){c.fillStyle=cor(color);c.textAlign=align;c.textBaseline='middle';if(size)c.font=`700 ${size}px ${cor('--font-body')}`;c.fillText(str,x,y);}
  function caixa(c,x,y,w,h,fill){c.fillStyle=cor(fill);c.strokeStyle=cor('--ink');c.lineWidth=2;c.beginPath();c.roundRect(x,y,w,h,7);c.fill();c.stroke();}
  function seta(c,x1,y1,x2,y2,color,width=4){if(width<=0)return;c.strokeStyle=cor(color);c.fillStyle=cor(color);c.lineWidth=width;c.beginPath();c.moveTo(x1,y1);c.lineTo(x2,y2);c.stroke();const a=Math.atan2(y2-y1,x2-x1),l=8+width/3;c.beginPath();c.moveTo(x2,y2);c.lineTo(x2-l*Math.cos(a-.55),y2-l*Math.sin(a-.55));c.lineTo(x2-l*Math.cos(a+.55),y2-l*Math.sin(a+.55));c.closePath();c.fill();}
  function particulas(c,x,y,w,h,t,n=20,solid=false){const v=Math.sqrt(Math.max(1,t)/300),tri=z=>1-Math.abs((z%2+2)%2-1);for(let k=0;k<n;k++){let px=solid?(k%5+.5)/5:tri(k*.617+tempo*.22*v),py=solid?(Math.floor(k/5)+.5)/Math.ceil(n/5):tri(k*.371+tempo*.17*v);if(solid){px+=.013*Math.sin(tempo*5*v+k);py+=.013*Math.cos(tempo*4*v+k);}c.fillStyle=cor(k%2?'--th-quente':'--th-frio');c.beginPath();c.arc(x+8+px*Math.max(1,w-16),y+8+py*Math.max(1,h-16),3,0,7);c.fill();}}
  function cena(d){const {ctx:c,w,h}=fit(scene);if(w<10)return;const e=d.estado,fs=w>450?24:16;c.font=`700 ${fs}px ${cor('--font-body')}`;
   if(tipo==='escalas'){
    const nomes=['°C','°F','K'],vals=[e.c,e.f,e.k],q=(e.c+20)/120;
    nomes.forEach((n,i)=>{const x=w*(.18+i*.3),top=32,base=h-35;caixa(c,x-12,top,24,base-top,'--bg');c.fillStyle=cor('--th-quente');c.fillRect(x-7,base-(base-top-8)*q,14,(base-top-8)*q);texto(c,fmt(vals[i])+' '+n,x,h-14,'center','--ink',fs);});
   }else if(tipo==='dilatacao'){
    const x=22,y=50,l=w*.36*(s.l/5+.4),novo=l*e.fator;
    if(e.j===1){caixa(c,x,y,l,35,'--th-frio');c.globalAlpha=.65;caixa(c,x,y+52,Math.min(w-x-20,novo),35,'--th-quente');c.globalAlpha=1;texto(c,'Frio → aquecido (ampliação 200×)',w/2,h-16,'center','--ink',fs);}
    else{const z=Math.min(h*.40,w*.26),cx=w*.5,cy=h*.47,f=e.fator;c.strokeStyle=cor('--th-frio');c.lineWidth=3;c.strokeRect(cx-z/2,cy-z/2,z,z);c.strokeStyle=cor('--th-quente');c.strokeRect(cx-z*f/2,cy-z*f/2,z*f,z*f);c.beginPath();c.arc(cx,cy,z*.17,0,7);c.strokeStyle=cor('--th-frio');c.stroke();c.beginPath();c.arc(cx,cy,z*.17*f,0,7);c.strokeStyle=cor('--th-quente');c.stroke();if(e.j===3){c.beginPath();c.moveTo(cx+z*f/2,cy-z*f/2);c.lineTo(cx+z*f*.7,cy-z*f*.7);c.lineTo(cx-z*f*.3,cy-z*f*.7);c.lineTo(cx-z*f/2,cy-z*f/2);c.stroke();}texto(c,e.j===2?'A borda e o furo se expandem':'Todas as dimensões se expandem',w/2,h-16,'center','--ink',fs);}
   }else if(['sensivel','fases'].includes(tipo)){
    const t=e.t+273.15;caixa(c,w*.1,30,w*.45,h-60,'--th-fundo');if(tipo!=='fases')particulas(c,w*.1,30,w*.45,h-60,t,Math.round(12+e.m*15));else{
     const x=w*.1,bw=w*.45,bh=h-60,y=30,total=30,vapor=e.fase==='vapor'?1:e.fase==='vaporização'?e.fracao:0,gelo=e.fase==='gelo'?1:e.fase==='fusão'?1-e.fracao:0,ng=Math.round(total*gelo),nv=Math.round(total*vapor),nl=total-ng-nv;
     if(nl){c.fillStyle=cor('--th-frio');c.globalAlpha=.2;c.fillRect(x+3,y+bh*.48,bw-6,bh*.5-3);c.globalAlpha=1;particulas(c,x,y+bh*.5,bw,bh*.5,t,nl);}
     if(ng)particulas(c,x+3,y+bh*.46,bw*.48,bh*.5,t,ng,true);if(nv)particulas(c,x,y,bw,bh,t,nv);
    }seta(c,w*.78,h*.5,w*.59,h*.5,'--th-quente',10);texto(c,'Q entra',w*.79,h*.3,'center','--th-quente',fs);texto(c,tipo==='fases'?e.fase:fmt(e.t)+' °C',w*.33,h-14,'center','--ink',fs);
   }else if(tipo==='equilibrio'){
    caixa(c,18,32,w*.32,h-65,'--th-fundo');caixa(c,w*.64,32,w*.32,h-65,'--th-fundo');particulas(c,18,32,w*.32,h-65,e.ta+273.15,18);particulas(c,w*.64,32,w*.32,h-65,e.tb+273.15,18);const a=e.ta>=e.tb;seta(c,w*(a?.4:.6),h*.5,w*(a?.6:.4),h*.5,'--th-quente',Math.abs(e.ta-e.tb)>.01?5:0);texto(c,'A',w*.18,15,'center','--ink',fs);texto(c,'B',w*.8,15,'center','--ink',fs);
   }else if(tipo==='conducao'){
    caixa(c,20,25,w*.18,h-50,'--th-quente');caixa(c,w*.8,25,w*.16,h-50,'--th-frio');const largura=50+s.l/.2*w*.25;caixa(c,w*.5-largura/2,35,largura,h-70,'--th-fundo');for(let j=0;j<3;j++)seta(c,w*.26,55+j*(h-100)/2,w*.76,55+j*(h-100)/2,'--th-quente',3);texto(c,'L',w/2,h-12,'center','--ink',fs);texto(c,'Quente',w*.12,12,'center','--ink',fs);texto(c,'Frio',w*.88,12,'center','--ink',fs);
   }else if(tipo==='conveccao'){
    caixa(c,w*.2,25,w*.6,h-50,'--th-fundo');seta(c,w*.5,h*.77,w*.5,h*.27,'--th-quente',7);seta(c,w*.32,h*.3,w*.32,h*.73,'--th-frio',5);seta(c,w*.68,h*.3,w*.68,h*.73,'--th-frio',5);for(let k=0;k<9;k++){const y=35+((k*19+tempo*20)%(h-75));c.fillStyle=cor('--th-quente');c.beginPath();c.arc(w*.5+Math.sin(k)*10,h-y,3,0,7);c.fill();}texto(c,'Aquecimento embaixo',w/2,h-12,'center','--ink',fs);
   }else if(tipo==='radiacao'){
    caixa(c,15,25,w*.23,h-50,'--th-quente');caixa(c,w*.76,25,w*.21,h-50,'--th-frio');const max=M.sigma*600**4;seta(c,w*.28,h*.36,w*.72,h*.36,'--th-quente',18*e.emitida/max);seta(c,w*.72,h*.65,w*.28,h*.65,'--th-frio',18*e.absorvida/max);texto(c,'Emissão',w*.49,h*.2,'center','--th-quente',fs);texto(c,'Absorção',w*.49,h*.83,'center','--th-frio',fs);
   }else if(['gases','isoterma','isobara','isocora','trabalho','ciclo'].includes(tipo)){
    const width=w*.2+w*.6*(e.v/(tipo==='isobara'?50:30)),x=20,y=30,hh=h-65;caixa(c,x,y,width,hh,'--th-fundo');particulas(c,x,y,width,hh,e.t,Math.round(16*(e.n||1)));c.strokeStyle=cor('--ink');c.lineWidth=7;c.beginPath();c.moveTo(x+width,y-8);c.lineTo(x+width,y+hh+8);c.stroke();seta(c,x+width*.3,h-15,x+width*.8,h-15,'--accent',3);texto(c,tipo==='livre'?'Estado final; expansão para o vácuo':'Pistão e partículas (esquemático)',w/2,12,'center','--ink',fs);
   }else if(tipo==='livre'){
    const x=20,y=35,bw=w-40,bh=h-80;caixa(c,x,y,bw,bh,'--th-fundo');particulas(c,x,y,bw,bh,300,Math.round(20*e.n));c.strokeStyle=cor('--ink');c.lineWidth=2;c.setLineDash([7,5]);c.beginPath();c.moveTo(x+bw/e.r,y);c.lineTo(x+bw/e.r,y+bh);c.stroke();c.setLineDash([]);texto(c,'Recipiente rígido e isolado',w/2,14,'center','--ink',fs);texto(c,'Divisória removida · estado final',w/2,h-14,'center','--ink',fs);
   }else if(tipo==='primeira'){
    caixa(c,w*.28,h*.2,w*.44,h*.6,'--th-fundo');texto(c,'U = '+fmt(e.uf)+' J',w/2,h/2,'center','--ink',fs);const q=e.q>=0,ww=e.w>=0;seta(c,w*(q?.04:.26),h*.35,w*(q?.26:.04),h*.35,'--th-quente',8);seta(c,w*(ww?.74:.96),h*.65,w*(ww?.96:.74),h*.65,'--ink',8);texto(c,'Q',w*.13,h*.18,'center','--th-quente',fs);texto(c,'W',w*.86,h*.83,'center','--ink',fs);
   }else if(['maquina','carnot','refrigerador'].includes(tipo)){
    const inv=tipo==='refrigerador',cx=w*.48,cy=h*.48;caixa(c,cx-46,cy-24,92,48,'--th-fundo');texto(c,inv?'Bomba':'Motor',cx,cy,'center','--ink',fs);const max=e.qh;
    caixa(c,20,10,w*.2,35,'--th-quente');caixa(c,20,h-45,w*.2,35,'--th-frio');
    if(inv){seta(c,w*.24,h-33,cx-50,cy+12,'--th-frio',24*e.qc/max);seta(c,cx-45,cy-15,w*.22,37,'--th-quente',24);seta(c,w*.95,cy,cx+50,cy,'--ink',24*e.w/max);}
    else{seta(c,w*.24,38,cx-50,cy-12,'--th-quente',24);seta(c,cx-45,cy+15,w*.22,h-38,'--th-frio',24*e.qc/max);seta(c,cx+50,cy,w*.95,cy,'--ink',24*e.w/max);}
    texto(c,'Qq',w*.33,38,'center','--th-quente',fs);texto(c,'Qf',w*.33,h-30,'center','--th-frio',fs);texto(c,'W = '+fmt(e.w)+' J',w*.8,cy-25,'center','--ink',fs);
   }else if(tipo==='entropia'){
    caixa(c,18,25,w*.3,h-50,'--th-quente');caixa(c,w*.66,25,w*.3,h-50,'--th-frio');seta(c,w*.34,h*.48,w*.63,h*.48,'--th-quente',10);texto(c,fmt(e.th)+' K',w*.17,h/2,'center','--ink',fs);texto(c,fmt(e.tc)+' K',w*.81,h/2,'center','--ink',fs);texto(c,'ΔS total > 0',w/2,h-12,'center','--ink',fs);
   }
  }
  function graf(d){const {ctx:c,w,h}=fit(grafico);if(w<10)return;const fs=w>450?24:16;c.font=`600 ${fs}px ${cor('--font-body')}`;const [xmin,xmax,ymin,ymax]=d.dominio,L=Math.max(fs*3,...[ymin,(ymin+ymax)/2,ymax].map(v=>c.measureText(fmt(v)).width+12)),R=Math.max(22,...[xmin,xmax].map(v=>c.measureText(fmt(v)).width/2+8)),T=fs*1.6,B=fs*2.3,X=x=>L+(w-L-R)*(x-xmin)/(xmax-xmin),Y=y=>T+(h-T-B)*(ymax-y)/(ymax-ymin),steps=w>450?2:1;c.lineWidth=1;
   for(let i=0;i<=steps;i++){const x=xmin+(xmax-xmin)*i/steps,y=ymin+(ymax-ymin)*i/steps;c.strokeStyle=cor('--sim-grid');c.beginPath();c.moveTo(X(x),T);c.lineTo(X(x),h-B);c.moveTo(L,Y(y));c.lineTo(w-R,Y(y));c.stroke();texto(c,fmt(x),X(x),h-B+fs*.7,'center','--ink',fs);texto(c,fmt(y),L-7,Y(y),'right','--ink',fs);}
   c.strokeStyle=cor('--ink');c.lineWidth=2;c.beginPath();c.moveTo(L,T);c.lineTo(L,h-B);c.lineTo(w-R,h-B);c.stroke();texto(c,d.eixos[1],L,fs*.6,'left','--ink',fs);texto(c,d.eixos[0],w-5,h-fs*.45,'right','--ink',fs);
   if(tipo==='trabalho'){c.fillStyle=cor('--th-energia');c.globalAlpha=.35;c.fillRect(X(Math.min(10,d.estado.v)),Y(d.estado.p),Math.abs(X(d.estado.v)-X(10)),Y(0)-Y(d.estado.p));c.globalAlpha=1;}
   if(tipo==='ciclo'){c.fillStyle=cor('--th-energia');c.globalAlpha=.3;c.beginPath();d.curvas[0].forEach((p,i)=>i?c.lineTo(X(p[0]),Y(p[1])):c.moveTo(X(p[0]),Y(p[1])));c.fill();c.globalAlpha=1;}
   d.curvas.forEach((serie,k)=>{c.strokeStyle=cor(k?'--th-frio':tipo==='equilibrio'?'--th-quente':'--accent');c.lineWidth=3;c.beginPath();serie.forEach((p,i)=>i?c.lineTo(X(p[0]),Y(p[1])):c.moveTo(X(p[0]),Y(p[1])));c.stroke();});c.fillStyle=cor('--th-quente');c.beginPath();c.arc(X(d.ponto[0]),Y(d.ponto[1]),6,0,7);c.fill();
  }
  function draw(){const d=M.calcular(tipo,s,op);root.dataset.estado=JSON.stringify(d.estado);root.dataset.parametros=JSON.stringify(s);root.querySelectorAll('[data-th-param]').forEach(i=>{i.value=s[i.dataset.thParam];const spec=cfg.c.find(c=>c[0]===i.dataset.thParam);root.querySelector('[data-th-output="'+spec[0]+'"]').textContent=fmt(s[spec[0]])+' '+spec[6];});const txt=JSON.stringify(d.leituras);if(txt!==cache){$('leituras').innerHTML=d.leituras.map(([n,v,un])=>`<span><b>${n}:</b> ${fmt(v)} ${un}</span>`).join('');cache=txt;}
   $('formula').hidden=!mostra;$('equacao').textContent=mostra?'Ocultar equação':'Mostrar equação';if(mostra&&formulaCache!==d.formula){tex($('formula'),d.formula);formulaCache=d.formula;}cena(d);graf(d);scene.setAttribute('aria-label',cfg.nota+' '+d.leituras.map(x=>x[0]+': '+fmt(x[1])+' '+x[2]).join('; '));
  }
  function frame(ts){if(!ativo)return;const dt=ultimo===null?0:Math.min(.1,(ts-ultimo)/1000);ultimo=ts;tempo+=dt;u=Math.min(1,u+dt/5);const key=cfg.a;s[key]=alvo.inicio+(alvo.fim-alvo.inicio)*u;draw();if(u>=1){parar();return;}raf=requestAnimationFrame(frame);}
  play.onclick=()=>{if(ativo){parar();return;}const spec=cfg.c.find(c=>c[0]===cfg.a);alvo={inicio:cfg.inicio,fim:cfg.a==='etapa'?1:(s[cfg.a]===cfg.inicio?spec[3]:s[cfg.a])};u=0;s[cfg.a]=alvo.inicio;ativo=true;ultimo=null;play.textContent='❚❚ Pausar';draw();raf=requestAnimationFrame(frame);};
  $('passo').onclick=()=>{parar();if(cfg.a==='etapa')s.etapa=Math.min(1,s.etapa+.1);else{const c=cfg.c.find(c=>c[0]===cfg.a);s[c[0]]=Math.min(c[3],s[c[0]]+c[4]);}draw();};
  $('reset').onclick=()=>{parar();cfg.c.forEach(c=>s[c[0]]=op.inicial?.[c[0]]??c[5]);s.etapa=0;draw();};$('equacao').onclick=()=>{mostra=!mostra;draw();};
  root.querySelectorAll('[data-th-param]').forEach(i=>i.oninput=()=>{parar();s[i.dataset.thParam]=+i.value;draw();});document.addEventListener('slidechange',()=>{if(!root.closest('.slide').classList.contains('active'))parar();requestAnimationFrame(draw);});document.addEventListener('visibilitychange',()=>{if(document.hidden)parar();});window.addEventListener('resize',draw);if(document.fonts)document.fonts.ready.then(draw);draw();
 });
})();
