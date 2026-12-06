/* Pista 1D reutilizável com aceleração constante (inclusive a = 0).
   Montagem: .pista-1d[data-pista], canvases [data-pista-cena/grafico],
   ranges [data-pista-s0/v0/a], outputs [data-pista-o-s0/o-v0/o-a],
   botões [data-pista-play/passo/reset] e [data-pista-leitura].
   Evolução analítica; a pista inclui extremos e o ponto de inversão.
   v em vermelho, a em verde com ponta dupla, posição em azul.
*/
(function(){
  document.querySelectorAll('[data-pista]').forEach(root=>{
    const el=n=>root.querySelector('[data-pista-'+n+']');
    const cena=el('cena'), grafico=el('grafico'), leitura=el('leitura');
    const iS=el('s0'), iV=el('v0'), iA=el('a');
    const bPlay=el('play'), bPasso=el('passo'), bReset=el('reset');
    const fim=6, fmt=n=>(Math.abs(n)<1e-8?0:n).toLocaleString('pt-BR',{maximumFractionDigits:1,minimumFractionDigits:1});
    const latex=n=>fmt(n).replace(',','{,}');
    const cor=n=>getComputedStyle(root).getPropertyValue(n).trim();
    let s0=0,v0=0,a=2,t=0,rodando=false,ultimo=null,raf=null,C={},G={};
    const pos=x=>s0+v0*x+a*x*x/2, vel=x=>v0+a*x;
    function parar(){
      rodando=false;ultimo=null;
      if(raf!==null) cancelAnimationFrame(raf);
      raf=null;bPlay.textContent=t>=fim?'▶ Repetir':t>0?'▶ Continuar':'▶ Iniciar';
    }
    function ajustar(canvas){
      const r=canvas.getBoundingClientRect(),d=window.devicePixelRatio||1;
      canvas.width=Math.max(1,Math.round(r.width*d));canvas.height=Math.max(1,Math.round(r.height*d));
      const ctx=canvas.getContext('2d');ctx.setTransform(d,0,0,d,0,0);
      return {ctx,w:r.width,h:r.height};
    }
    function redimensionar(){C=ajustar(cena);G=ajustar(grafico);desenhar();}
    function reiniciar(){
      parar();s0=+iS.value;v0=+iV.value;a=+iA.value;t=0;
      tex(el('o-s0'),latex(s0)+'\\ \\text{m}');
      tex(el('o-v0'),latex(v0)+'\\ \\text{m/s}');
      tex(el('o-a'),latex(a)+'\\ \\text{m/s}^2');
      bPlay.textContent='▶ Iniciar';desenhar();
    }
    function quadro(ts){
      if(!rodando)return;
      if(ultimo!==null)t=Math.min(fim,t+(ts-ultimo)/1000);
      ultimo=ts;desenhar();
      if(t>=fim){parar();return;}
      raf=requestAnimationFrame(quadro);
    }
    bPlay.onclick=()=>{
      if(rodando){parar();return;}
      if(t>=fim)reiniciar();
      rodando=true;ultimo=null;bPlay.textContent='❚❚ Pausar';raf=requestAnimationFrame(quadro);
    };
    bPasso.onclick=()=>{parar();t=Math.min(fim,t+1);desenhar();parar();};
    bReset.onclick=reiniciar;
    [iS,iV,iA].forEach(i=>i.addEventListener('input',reiniciar));
    function seta(ctx,x,y,valor,corSeta,rotulo,dupla,w){
      if(Math.abs(valor)<1e-8)return;
      const sinal=Math.sign(valor),margem=30;
      const alcance=sinal>0?w-margem-x:x-margem;
      const comprimento=Math.min(95,20+Math.abs(valor)*4,Math.max(14,alcance));
      const ponta=x+sinal*comprimento;
      ctx.strokeStyle=corSeta;ctx.fillStyle=corSeta;ctx.lineWidth=dupla?3:4;
      ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(ponta,y);ctx.stroke();
      for(let j=0;j<(dupla?2:1);j++){
        const q=ponta-sinal*j*8;
        ctx.beginPath();ctx.moveTo(q-sinal*8,y-5);ctx.lineTo(q,y);ctx.lineTo(q-sinal*8,y+5);ctx.stroke();
      }
      ctx.textAlign='center';ctx.textBaseline='bottom';ctx.fillText(rotulo,(x+ponta)/2,y-7);
    }
    function pista(){
      const {ctx,w,h}=C;if(!ctx||w<10||h<10)return;
      ctx.clearRect(0,0,w,h);
      const fs=w>600?24:16,font=cor('--font-body');ctx.font=`700 ${fs}px ${font}`;
      const extremos=[pos(0),pos(fim)];
      if(a!==0&&-v0/a>0&&-v0/a<fim)extremos.push(pos(-v0/a));
      const menor=Math.min(0,...extremos),maior=Math.max(10,...extremos);
      const folga=Math.max(8,(maior-menor)*.12),min=menor-folga,max=maior+folga;
      const margem=w>600?55:32,X=s=>margem+(w-2*margem)*(s-min)/(max-min);
      const y=h*.61;
      ctx.fillStyle=cor('--sim-road');ctx.fillRect(margem/2,y,w-margem,12);
      ctx.fillStyle=cor('--sim-text');ctx.textAlign='left';ctx.textBaseline='top';
      ctx.strokeStyle=cor('--sim-text');ctx.lineWidth=2;
      ctx.beginPath();ctx.moveTo(w-margem/2-12,y+1);ctx.lineTo(w-margem/2-4,y+6);ctx.lineTo(w-margem/2-12,y+11);ctx.stroke();
      // Régua com escala fixa durante cada execução.
      ctx.strokeStyle=cor('--accent');ctx.fillStyle=cor('--accent');ctx.lineWidth=2;
      ctx.textAlign='center';ctx.textBaseline='top';
      for(let k=0;k<=4;k++){
        const s=min+(max-min)*k/4,x=X(s);
        ctx.beginPath();ctx.moveTo(x,y+12);ctx.lineTo(x,y+20);ctx.stroke();
        ctx.fillText(fmt(s)+' m',x,y+23);
      }
      // Marcas no chão a cada segundo; os tempos aparecem no gráfico ligado.
      for(let k=0;k<=Math.floor(t+1e-8);k++){
        ctx.fillStyle=cor('--accent');ctx.beginPath();ctx.arc(X(pos(k)),y+6,5,0,Math.PI*2);ctx.fill();
      }
      const x=X(pos(t)),cw=w>600?44:30,ch=18;
      ctx.fillStyle=cor('--sim-car');ctx.strokeStyle=cor('--sim-text');ctx.lineWidth=2;
      ctx.beginPath();ctx.roundRect(x-cw/2,y-ch-4,cw,ch,5);ctx.fill();ctx.stroke();
      ctx.fillStyle=cor('--sim-wheel');
      [-cw*.3,cw*.3].forEach(dx=>{ctx.beginPath();ctx.arc(x+dx,y-2,4,0,Math.PI*2);ctx.fill();});
      // As duas linhas separam v e a, mesmo quando apontam no mesmo sentido.
      seta(ctx,x,y-30,vel(t),cor('--accent2'),'v',false,w);
      seta(ctx,x,y-60,a,cor('--ok'),'a',true,w);
    }
    function graf(){
      const {ctx,w,h}=G;if(!ctx||w<10||h<10)return;
      ctx.clearRect(0,0,w,h);
      const fs=w>420?24:16,L=fs*2.8,R=22,T=fs*1.7,B=fs*2.5;
      const baixo=Math.min(0,v0,vel(fim))-2,cima=Math.max(0,v0,vel(fim))+2;
      const X=u=>L+(w-L-R)*u/fim,Y=v=>T+(h-T-B)*(cima-v)/(cima-baixo);
      ctx.font=`700 ${fs}px ${cor('--font-body')}`;ctx.lineWidth=1;
      ctx.textAlign='center';ctx.textBaseline='top';
      for(let k=0;k<=fim;k++){
        const x=X(k);ctx.strokeStyle=cor('--sim-grid');ctx.beginPath();ctx.moveTo(x,T);ctx.lineTo(x,h-B);ctx.stroke();
        if(w>420||k%2===0){ctx.fillStyle=cor('--sim-text');ctx.fillText(k,x,h-B+5);}
      }
      ctx.textAlign='right';ctx.textBaseline='middle';
      for(let k=0;k<=4;k++){
        const v=baixo+(cima-baixo)*k/4,y=Y(v);ctx.strokeStyle=cor('--sim-grid');ctx.beginPath();ctx.moveTo(L,y);ctx.lineTo(w-R,y);ctx.stroke();
        ctx.fillStyle=cor('--sim-text');ctx.fillText(fmt(v),L-6,y);
      }
      ctx.strokeStyle=cor('--sim-text');ctx.lineWidth=2;
      ctx.beginPath();ctx.moveTo(L,T);ctx.lineTo(L,h-B);ctx.lineTo(w-R,h-B);ctx.stroke();
      ctx.strokeStyle=cor('--sim-muted');ctx.setLineDash([4,4]);ctx.beginPath();ctx.moveTo(L,Y(0));ctx.lineTo(w-R,Y(0));ctx.stroke();ctx.setLineDash([]);
      ctx.fillStyle=cor('--sim-text');ctx.textAlign='left';ctx.textBaseline='top';ctx.fillText('v (m/s)',L,3);
      ctx.textAlign='right';ctx.textBaseline='bottom';ctx.fillText('t (s)',w-8,h-3);
      ctx.strokeStyle=cor('--accent2');ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(X(0),Y(v0));ctx.lineTo(X(t),Y(vel(t)));ctx.stroke();
      ctx.fillStyle=cor('--accent2');
      for(let k=0;k<=Math.floor(t+1e-8);k++){ctx.beginPath();ctx.arc(X(k),Y(vel(k)),4,0,Math.PI*2);ctx.fill();}
      ctx.beginPath();ctx.arc(X(t),Y(vel(t)),6,0,Math.PI*2);ctx.fill();
    }
    function desenhar(){
      pista();graf();root.dataset.tempo=t;root.dataset.posicao=pos(t);root.dataset.velocidade=vel(t);
      // Atualiza texto e alternativas acessíveis junto das representações visuais.
      leitura.innerHTML='';
      [['t',t,'s'],['s',pos(t),'m'],['v',vel(t),'m/s']].forEach(([nome,valor,unidade])=>{
        const span=document.createElement('span');leitura.appendChild(span);
        tex(span,nome+'='+latex(valor)+'\\ \\text{'+unidade+'}');
      });
      cena.setAttribute('aria-label',`Pista: t = ${fmt(t)} s; s = ${fmt(pos(t))} m; v = ${fmt(vel(t))} m/s; a = ${fmt(a)} m/s². Marcas a cada 1 s.`);
    }
    window.addEventListener('resize',redimensionar);
    document.addEventListener('slidechange',()=>{
      if(!root.closest('.slide').classList.contains('active'))parar();
      requestAnimationFrame(redimensionar);
    });
    document.addEventListener('visibilitychange',()=>{if(document.hidden)parar();});
    if(document.fonts)document.fonts.ready.then(redimensionar);
    reiniciar();redimensionar();
  });
})();
