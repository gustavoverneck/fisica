/* =====================================================================
   jogo-vf.js — jogo de "verdadeiro ou falso" em rodadas
   Na página: <div class="vf" data-vf="ID"> e um
   <script type="application/json" id="ID"> com as rodadas:
   [{ "afirmacao":"...", "verdade":false, "explicacao":"...",
      "criterio":"Lição de checagem que esta rodada ensina" }, ...]
   A cada resposta, o critério entra na lista "Como checar", que vai
   se montando ao lado (é a síntese da atividade).
   ===================================================================== */
document.querySelectorAll('.vf[data-vf]').forEach(box=>{
  const R=JSON.parse(document.getElementById(box.dataset.vf).textContent);
  const esc=x=>String(x).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  box.innerHTML=`<div class="vf-main card">
      <p class="vf-count"></p><p class="vf-claim"></p>
      <div class="vf-btns"><button class="btn vf-v">Verdadeiro</button><button class="btn vf-f">Falso</button></div>
      <div class="vf-res" aria-live="polite"></div>
      <div class="tl-nav"><button class="btn vf-prev">◀</button><button class="btn primary vf-next">Próxima ▶</button></div>
    </div>
    <div class="vf-side card"><h3>Como checar</h3><ol class="vf-list"></ol></div>`;
  const q=s=>box.querySelector(s), lista=q('.vf-list');
  let cur=0; const feito=new Set();
  function show(i){
    cur=Math.max(0,Math.min(R.length-1,i)); const r=R[cur];
    q('.vf-count').textContent=`Rodada ${cur+1} de ${R.length}`;
    q('.vf-claim').textContent=`"${r.afirmacao}"`;
    q('.vf-res').innerHTML=''; q('.vf-res').className='vf-res';
    box.querySelectorAll('.vf-btns .btn').forEach(b=>{b.disabled=false;b.classList.remove('chosen');});
    if(feito.has(cur)) responder(null);
  }
  function responder(escolha){
    const r=R[cur];
    box.querySelectorAll('.vf-btns .btn').forEach(b=>b.disabled=true);
    if(escolha!==null) (escolha?q('.vf-v'):q('.vf-f')).classList.add('chosen');
    const ok=escolha===null?null:(escolha===r.verdade);
    const res=q('.vf-res');
    res.className='vf-res '+(r.verdade?'is-true':'is-false');
    res.innerHTML=`<strong>${r.verdade?'VERDADEIRO':'FALSO'}${ok===null?'':ok?' · você acertou!':' · não foi desta vez'}</strong> ${esc(r.explicacao)}`;
    if(!feito.has(cur)){ feito.add(cur); const li=document.createElement('li'); li.textContent=r.criterio; lista.appendChild(li); }
  }
  q('.vf-v').onclick=()=>responder(true);
  q('.vf-f').onclick=()=>responder(false);
  q('.vf-prev').onclick=()=>show(cur-1);
  q('.vf-next').onclick=()=>show(cur+1);
  show(0);
});
