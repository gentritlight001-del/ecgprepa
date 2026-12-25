/* Mode focus d'HGG : choix entre « Manuel » et « Atlas », gardé dans le navigateur */
(function () {
  var K = 'ecg-cours:focus-vue', B = document.body, bar = document.querySelector('#cours .fv');
  if (!bar) return;
  function regler(v, garder) {
    B.classList.toggle('f-atlas', v === 'atlas');
    bar.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.vue === v)); });
    if (garder) try { localStorage.setItem(K, v); } catch (e) {}
  }
  var v = 'manuel';
  try { if (localStorage.getItem(K) === 'atlas') v = 'atlas'; } catch (e) {}
  regler(v);
  bar.addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) regler(b.dataset.vue, true); });
  /* sommaire du chapitre : la partie de la version affichée */
  document.querySelectorAll('#cours .plan .pl-p').forEach(function (a, i) {
    a.addEventListener('click', function (e) {
      if (!B.classList.contains('focus') || !B.classList.contains('f-atlas')) return;
      var c = document.getElementById('a' + (i + 1));
      if (c) { e.preventDefault(); c.scrollIntoView({ behavior: 'smooth' }); }
    });
  });
})();
