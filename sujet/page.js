/* Mon sujet : la page (mon-sujet.html). Données : sujet/donnees.json, écrites par outils/mon-sujet.py ; moteur : sujet/moteur.js.
   Le sujet est dans l'adresse (?q=…&m=hgg) : le bouton retour du navigateur ramène aux résultats. */
(function () {
  'use strict';
  var app = document.getElementById('app'), M = null, NB = '\u00a0', mode = 'auto';
  var EX = ['La technique nous rend-elle plus humains ?', 'Faut-il oublier le passé ?', 'Les frontières ont-elles encore un sens ?', 'La maîtrise des mers, enjeu de puissance'];
  function t(s) { return String(s == null ? '' : s).replace(/'/g, '’').replace(/ ([:;!?%»])/g, NB + '$1').replace(/« /g, '«' + NB).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function $(s, r) { return (r || app).querySelector(s); }
  function $$(s, r) { return [].slice.call((r || app).querySelectorAll(s)); }
  function im(d, alt) { return d.i ? '<img src="' + lien(d.i) + '" alt="' + t(alt || '') + '" loading="lazy" decoding="async">' : '<img alt="">'; }
  function chap(s) { return s.replace(/^HGG\s*Chapitre \d+\s*:\s*/, ''); }
  function noAcc(s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }

  function accueil(q) {
    document.title = 'Mon sujet';
    app.innerHTML = '<div class="debut"><h1>Tu as quoi comme sujet ?</h1><p>Le site te sort tout ce qui peut servir&nbsp;: une accroche, des auteurs, des œuvres, des faits récents.</p><form class="copie"><label for="q">Ton sujet de dissertation</label><textarea id="q" rows="2" maxlength="200" placeholder="Écris ton sujet ici" enterkeyhint="search"></textarea><div class="bas"><div class="modes" role="group" aria-label="Matière">' +
      [['auto', 'Toutes les matières'], ['cg', 'Philo et culture générale'], ['hgg', 'HGG']].map(function (x) { return '<button type="button" class="pil" data-m="' + x[0] + '" aria-pressed="' + (x[0] === mode) + '">' + x[1] + '</button>'; }).join('') + '</div><button class="go">Trouver</button></div></form><div class="idees gris">Essaie avec' + EX.map(function (x) { return '<button type="button">' + t(x) + '</button>'; }).join('') + '</div></div>';
    var z = $('#q'); z.value = q || '';
    function haut() { z.style.height = 'auto'; z.style.height = z.scrollHeight + 'px'; } haut(); z.oninput = haut;
    z.onkeydown = function (e) { if (e.key === 'Enter') { e.preventDefault(); aller(); } };
    $$('.modes button').forEach(function (b) { b.onclick = function () { mode = b.dataset.m; $$('.modes button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); }; });
    $$('.idees button').forEach(function (b) { b.onclick = function () { z.value = b.textContent; aller(); }; });
    $('form').onsubmit = function (e) { e.preventDefault(); aller(); };
    function aller() { var v = z.value.trim(); if (v) { history.pushState(null, '', '?q=' + encodeURIComponent(v) + (mode === 'auto' ? '' : '&m=' + mode)); resultats(v); } else z.focus(); }
    if (matchMedia('(pointer: fine)').matches) z.focus();
  }

  function resultats(q) {
    var R = M.trier(q, mode), liste = [];
    document.title = q + ' | Mon sujet';
    function ref(d) { return liste.push(d) - 1; }
    function sec(titre, sous, html) { return html ? '<section><h2>' + titre + '</h2><p>' + sous + '</p>' + html + '</section>' : ''; }
    var cles = R.notions.filter(function (n) { return n.connu && n.p >= .5; }).map(function (n) { return n.r; });
    var titre = q.split(/([\s'’,;:?!.()«»-]+)/).map(function (m) { var a = noAcc(m); return a.length > 2 && cles.some(function (r) { return a.indexOf(r) === 0 && a.length - r.length < 6; }) ? '<mark>' + t(m) + '</mark>' : t(m); }).join('').replace(/ ([?!:;])/g, NB + '$1');
    function ordre(a, b) { return R.geo ? b + a : a + b; }
    var cours = R.cours.length ? '<div class="cours' + (R.cours.length < 2 ? ' un' : '') + '">' + R.cours.map(function (d) { return '<a href="' + lien(d.u) + '">' + im(d) + '<span><small>' + (d.k === 'notion' ? 'Cours de philosophie' : t(d.s)) + '</small><b class="fr">' + t(chap(d.t)) + '</b>' + t(d.d) + '</span></a>'; }).join('') + '</div>' : '';
    var acc = R.accroches.length ? '<div class="accs">' + R.accroches.map(function (d) { return '<div class="acc"><p>' + t(d.acc) + '</p><div><span>' + t(source(d)) + '</span><button class="cop">Copier</button></div></div>'; }).join('') + '</div>' : '';
    var aut = R.auteurs.length ? '<div class="auts">' + R.auteurs.map(function (d) { return '<button class="aut" data-n="' + ref(d) + '">' + im(d, '') + '<span><b class="fr">' + t(d.t) + '</b><small>' + t(d.k === 'these' ? d.s : d.s) + '</small><em>' + t(d.a) + '</em></span></button>'; }).join('') + '</div>' : '';
    var oeu = R.oeuvres.length ? '<div class="oeus">' + R.oeuvres.map(function (d) { return '<button class="oeu" data-n="' + ref(d) + '">' + im(d, '') + '<b class="fr">' + t(d.t) + '</b><small>' + t(d.g + ', ' + d.s) + '</small><em>' + t(d.a) + '</em></button>'; }).join('') + '</div>' : '';
    var hgg = R.hgg.length ? '<div class="hggs">' + R.hgg.map(function (d) { return '<button class="hg" data-n="' + ref(d) + '">' + im(d) + '<span><small>' + t(d.s.replace('HGG ', '')) + '</small><b class="fr">' + t(d.t) + '</b><em>' + t(d.a) + '</em></span></button>'; }).join('') + '</div>' : '';
    var act = R.actu.concat(R.dossiers); act = act.length ? '<div class="acts">' + act.map(function (d) { return '<button class="act" data-n="' + ref(d) + '">' + im(d) + '<span><small>' + t(d.s) + '</small><b class="fr">' + t(d.t) + '</b><em>' + t(d.arg) + '</em></span></button>'; }).join('') + '</div>' : '';
    var corps = sec('Commence par là', R.cours.length > 1 ? 'Les deux cours les plus proches de ton sujet.' : 'Le cours le plus proche de ton sujet.', cours) +
      sec('Pour ton introduction', 'Des accroches déjà écrites. Change la dernière phrase pour arriver à ton sujet.', acc) +
      ordre(sec('Des auteurs', 'Touche un auteur pour voir son raisonnement.', aut) + sec('Des œuvres à citer', 'Touche une œuvre pour savoir quoi en dire dans ta copie.', oeu), sec(R.geo ? 'Des arguments du cours' : 'Du côté de l’HGG', 'Une idée, et les exemples datés pour la prouver.', hgg)) +
      sec('Des exemples récents', 'Ce que chaque fait permet de défendre.', act);
    var perdu = R.notions.filter(function (n) { return !n.connu; }).map(function (n) { return '« ' + n.mot + ' »'; });
    app.innerHTML = '<div class="tete"><div><h1>' + titre + '</h1><div class="b"><button class="pil" id="ch">Changer de sujet</button><button class="pil n" id="im">Imprimer</button></div></div></div><div class="res">' + (corps || '<div class="vide"><h2>Je n’ai rien trouvé pour ce sujet.</h2><p class="gris">Essaie avec les mots importants seulement, par exemple « mémoire et oubli » ou « frontières ».</p></div>') +
      (corps ? '<p class="note">' + (perdu.length ? 'Je n’ai rien sur ' + t(perdu.join(', ')) + '. ' : '') + 'Ces pistes ne font pas un plan. Choisis-en trois ou quatre, et demande-toi pour chacune&nbsp;: est-ce qu’elle dit oui, non, ou autre chose&nbsp;?</p>' : '') + '</div>';
    window.scrollTo(0, 0);
    $('#ch').onclick = function () { history.pushState(null, '', location.pathname); accueil(q); window.scrollTo(0, 0); }; $('#im').onclick = function () { window.print(); };
    $$('.cop').forEach(function (b) { b.onclick = function () { var x = b.closest('.acc').querySelector('p').textContent; navigator.clipboard.writeText(x).then(function () { b.textContent = 'Copié'; setTimeout(function () { b.textContent = 'Copier'; }, 1800); }).catch(function () { var s = getSelection(), g = document.createRange(); g.selectNodeContents(b.closest('.acc').querySelector('p')); s.removeAllRanges(); s.addRange(g); }); }; });
    $$('[data-n]').forEach(function (b) { b.onclick = function () { fiche(liste[+b.dataset.n]); }; });
  }
  function source(d) { return d.k === 'actu' ? 'Actualité, ' + d.s.split(', ').pop() : d.k === 'dossier' ? d.t.split(' : ')[0] : d.t; }
  function lien(u) { return encodeURI(u).replace(/'/g, '%27'); }
  function fiche(d) {
    var f = document.createElement('dialog'), h = function (x, y) { return y ? '<h3>' + x + '</h3><p>' + t(y) + '</p>' : ''; }, li = function (l) { return '<ul>' + l.map(function (x) { return '<li><b>' + t(x[0]) + (/[?!.]$/.test(x[0]) ? '' : '.') + '</b> ' + t(x[1]) + '</li>'; }).join('') + '</ul>'; }, c = '';
    if (d.k === 'these') c = '<p class="th">' + t(d.a) + '</p><h3>Son raisonnement</h3><p>' + t(d.x) + '</p>';
    else if (d.k === 'hgg') c = '<p class="th">' + t(d.a) + '</p><h3>Pour le prouver</h3>' + li(d.pts) + (d.mot && d.mot.length ? '<h3>Le mot à définir</h3>' + li([d.mot]) : '') + (d.aut && d.aut.length ? '<h3>L’auteur à citer</h3>' + li([d.aut]) : '');
    else if (d.k === 'actu' || d.k === 'dossier') c = h('Ce que ça permet de défendre', d.arg) + h('Une accroche', d.acc) + (d.piege ? h('Le piège', d.piege) : '');
    else c = '<p class="th">' + t(d.a) + '</p>' + h('À écrire dans ta copie', d.arg) + '<h3>Trois idées à en tirer</h3>' + li(d.idees) + h('Pour commencer une introduction', d.acc);
    f.innerHTML = '<div class="fi"><button class="f" aria-label="Fermer">✕</button><div class="h">' + im(d) + '<div><small>' + t(d.k === 'hgg' ? d.s : d.k === 'oeuvre' ? d.g + ', ' + d.s : d.s) + '</small><h2>' + t(d.t) + '</h2></div></div>' + c + '<a class="go" href="' + lien(d.u) + '">' + { these: 'Lire le cours', hgg: 'Lire le chapitre', actu: 'Lire l’article', dossier: 'Lire le dossier', auteur: 'Lire la fiche', oeuvre: 'Lire la fiche' }[d.k] + '</a></div>';
    f.className = 'ms-fiche'; document.body.appendChild(f); f.showModal(); f.scrollTop = 0;
    f.onclick = function (e) { if (e.target === f || e.target.closest('.f')) f.close(); }; f.onclose = function () { f.remove(); };
  }
  /* L'adresse décide de l'écran affiché. La place dans les résultats est gardée quand on part lire une fiche. */
  function lire() {
    var a = new URLSearchParams(location.search), q = (a.get('q') || '').trim().slice(0, 200), m = a.get('m');
    mode = m === 'cg' || m === 'hgg' ? m : 'auto';
    $$dialogues(); if (q) resultats(q); else accueil();
  }
  function $$dialogues() { [].forEach.call(document.querySelectorAll('dialog.ms-fiche'), function (d) { d.close(); }); }
  function cle() { return 'ecg-mon-sujet:' + location.search; }
  window.addEventListener('popstate', lire);
  window.addEventListener('pagehide', function () { try { sessionStorage.setItem(cle(), String(window.scrollY)); } catch (e) {} });
  app.innerHTML = '<p class="attente">Un instant…</p>';
  fetch('sujet/donnees.json', { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (D) {
    M = window.MonSujet(D); lire();
    var nav = performance.getEntriesByType && performance.getEntriesByType('navigation')[0], y = 0;
    try { y = +sessionStorage.getItem(cle()) || 0; } catch (e) {}
    if (y && nav && nav.type === 'back_forward') window.scrollTo(0, y);
  }).catch(function () { app.innerHTML = '<div class="attente"><p>La page n’a pas pu se charger. Vérifie ta connexion.</p><button type="button" class="pil" onclick="location.reload()">Réessayer</button></div>'; });
})();
