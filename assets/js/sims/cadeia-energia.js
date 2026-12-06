/* =====================================================================
   cadeia-energia.js — cadeia de transformações de energia em cada usina
   Botões trocam o tipo de usina; a cadeia aparece passo a passo (setas),
   com a fonte (renovável ou não) e impactos principais, em texto curto.
   Na página: [data-cadeia] com botões [data-u="hidro|termo|nuclear|eolica|solar"],
   [data-cad-passos] (lista), [data-cad-info] e botão [data-cad-proximo].
   Conteúdo qualitativo, sem números.
   ===================================================================== */
document.querySelectorAll('[data-cadeia]').forEach(root=>{
  const U={
    hidro:{nome:'Hidrelétrica',ren:true,passos:['Sol evapora a água','Água guardada na represa (potencial gravitacional)','Água desce e ganha energia cinética','Turbina gira (energia de rotação)','Gerador: energia elétrica'],imp:'Alaga grandes áreas, desloca comunidades e muda rios e peixes; depende das chuvas.'},
    termo:{nome:'Termelétrica (gás, carvão, óleo ou biomassa)',ren:false,passos:['Combustível (energia química)','Queima: energia térmica','Vapor ou gases em alta pressão','Turbina gira (energia de rotação)','Gerador: energia elétrica'],imp:'Emite gás carbônico e poluentes (menos com biomassa, que é renovável); grande parte da energia vira calor perdido.'},
    nuclear:{nome:'Nuclear',ren:false,passos:['Urânio (energia nuclear)','Fissão: energia térmica','Água vira vapor','Turbina gira (energia de rotação)','Gerador: energia elétrica'],imp:'Quase não emite gás carbônico ao operar, mas gera rejeitos radioativos e exige segurança rigorosa contra acidentes.'},
    eolica:{nome:'Eólica',ren:true,passos:['Sol aquece o ar de forma desigual','Vento (energia cinética do ar)','Pás e rotor giram (energia de rotação)','Gerador: energia elétrica'],imp:'Ocupa áreas extensas, faz ruído e muda a paisagem; pode afetar aves e morcegos; depende do vento.'},
    solar:{nome:'Solar fotovoltaica',ren:true,passos:['Luz do Sol (energia radiante)','Painel fotovoltaico: energia elétrica direto, sem turbina'],imp:'Só gera de dia e com sol; ocupa área; a fabricação e o descarte dos painéis exigem cuidado.'}};
  let u='hidro', n=1;
  const lista=root.querySelector('[data-cad-passos]'), info=root.querySelector('[data-cad-info]'), prox=root.querySelector('[data-cad-proximo]');
  function draw(){ const d=U[u];
    lista.innerHTML=d.passos.map((p,i)=>`<li class="card${i<n?'':' oculto'}"${i<n?'':' aria-hidden="true"'}>${p}</li>`).join('');
    info.innerHTML=`<span class="selo ${d.ren?'ren':'nren'}">${d.ren?'Fonte renovável':'Fonte não renovável'}</span> ${n>=d.passos.length?'<strong>Impactos:</strong> '+d.imp:''}`;
    prox.textContent=n>=d.passos.length?'↺ Recomeçar':'Próxima etapa ▶'; }
  root.querySelectorAll('[data-u]').forEach(b=>b.onclick=()=>{ u=b.dataset.u; n=1; root.querySelectorAll('[data-u]').forEach(z=>z.classList.toggle('primary',z===b)); draw(); });
  prox.onclick=()=>{ n=n>=U[u].passos.length?1:n+1; draw(); };
  draw();
});
