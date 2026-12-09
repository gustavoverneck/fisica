/* derivacao.js — páginas do ensino superior: desenha as fórmulas (KaTeX local). */
(function(){
  if (window.renderMathInElement) {
    renderMathInElement(document.body, {
      delimiters:[{left:'\\[',right:'\\]',display:true},{left:'\\(',right:'\\)',display:false}],
      throwOnError:false
    });
  }
  /* Ao clicar numa referência (n), destaca a equação citada por um instante */
  document.addEventListener('click', e => {
    const a = e.target.closest('a.ref-eq'); if (!a) return;
    const alvo = document.querySelector(a.getAttribute('href')); if (!alvo) return;
    alvo.classList.remove('pisca'); void alvo.offsetWidth; alvo.classList.add('pisca');
  });
  /* Na impressão (livro em PDF), abre todas as justificativas */
  window.addEventListener('beforeprint', () => document.querySelectorAll('details').forEach(d => d.open = true));
  if (document.body.classList.contains('livro')) document.querySelectorAll('details').forEach(d => d.open = true);
  document.body.dataset.ok = 1;
})();
