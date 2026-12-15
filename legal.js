/* Pages légales (maquette validée par le propriétaire, 15 décembre 2026) : numéros des articles en pastille,
   sommaire à gauche (#lg-sommaire), ligne « N articles · M min de lecture » (#lg-meta), article en cours surligné.
   Les onglets entre documents sont écrits dans la page. */
(function () {
  'use strict';
  var article = document.querySelector('.lg-page article');
  if (!article) return;
  var titres = Array.prototype.slice.call(article.querySelectorAll('h2'));
  var som = document.getElementById('lg-sommaire');

  titres.forEach(function (h, i) {
    if (!h.id) h.id = 'article-' + (i + 1);
    var m = /^\s*(\d+)\.\s*/.exec(h.textContent);
    var n = m ? m[1] : String(i + 1);
    if (m) h.innerHTML = h.innerHTML.replace(/^\s*\d+\.\s*/, '');
    h.dataset.n = n;
    var s = document.createElement('span');
    s.className = 'lg-n';
    s.textContent = (n.length < 2 ? '0' : '') + n;
    h.insertBefore(s, h.firstChild);
  });

  var mots = (article.textContent || '').trim().split(/\s+/).length;
  var meta = document.getElementById('lg-meta');
  if (meta) meta.textContent = (titres.length ? titres.length + ' article' + (titres.length > 1 ? 's' : '') + ' · ' : '') +
    Math.max(1, Math.round(mots / 220)) + ' min de lecture';

  if (!som || titres.length < 2) { if (som) som.style.display = 'none'; return; }
  som.innerHTML = '<div class="m">Sommaire</div>';
  var liens = titres.map(function (h) {
    var a = document.createElement('a');
    a.href = '#' + h.id;
    var t = h.cloneNode(true);
    var n = t.querySelector('.lg-n');
    if (n) n.parentNode.removeChild(n);
    a.innerHTML = '<i>' + (h.dataset.n.length < 2 ? '0' : '') + h.dataset.n + '</i><span></span>';
    a.lastChild.textContent = t.textContent.trim();
    som.appendChild(a);
    return a;
  });

  function suivre() {
    var cur = 0;
    titres.forEach(function (h, i) { if (h.getBoundingClientRect().top < 140) cur = i; });
    liens.forEach(function (a, i) { a.classList.toggle('cur', i === cur); });
  }
  window.addEventListener('scroll', suivre, { passive: true });
  suivre();
})();
