/* Page commune « Les langues au quotidien » (premiere_annee/langues/quotidien/index.html), maquette « Hub A · Les trois
   langues côte à côte » validée par le propriétaire (décembre 2026). Une colonne par langue de l'élève (mes-langues.js) :
   le texte du jour, le thème du jour, les flashcards à revoir ; puis la régularité sur les derniers textes, les moyennes
   des thèmes et les derniers jours de toutes les langues. Rien à mettre à jour à la main : la page lit le bloc
   <script id="jours"> (window.QUOTIDIEN_JOURS) de l'index de chaque langue, flashcards/themes/liste.js et les
   données de l'élève (localStorage du texte du jour, flashcards et thèmes : synchro.js). CSS : quotidien-commun.css. */
(function () {
  'use strict';
  var ML = window.ECGMesLangues, SYNC = window.ECGFlashSync, INFO = ML.INFO;
  var R0 = '../../../';
  var app = document.getElementById('lq');
  var DONNEES = {};   /* langue → { jours: [...] } */

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function typo(s) { return String(s == null ? '' : s).replace(/'/g, '’').replace(/ ([:;!?»%])/g, ' $1').replace(/« /g, '« '); }
  function t(s) { return typo(esc(s)); }
  function note(x) { return String(Math.round(x * 100) / 100).replace('.', ','); }
  function iso(x) { return x.getFullYear() + '-' + ('0' + (x.getMonth() + 1)).slice(-2) + '-' + ('0' + x.getDate()).slice(-2); }
  function aujourdhui() { return iso(new Date()); }
  function lire(cle, def) { try { var v = JSON.parse(localStorage.getItem(cle) || 'null'); return v == null ? def : v; } catch (e) { return def; } }
  function flash() {
    var D = SYNC && SYNC.charger && SYNC.charger();
    if (!D) { try { var u = window.ECGAuth && window.ECGAuth.current && window.ECGAuth.current(); D = JSON.parse(localStorage.getItem('ecg-flashcards:v1' + (u && u.email ? ':' + u.email : '')) || 'null'); } catch (e) { D = null; } }
    D = D || {}; D.prefs = D.prefs || {}; D.prefs.themes = D.prefs.themes || {}; D.srs = D.srs || {}; D.mes = D.mes || [];
    return D;
  }
  function couleurNote(n) { return n >= 15 ? '#7fd8ac' : n >= 12 ? '#9db4ff' : '#f59f5b'; }
  function lien(l, quoi) { return R0 + 'premiere_annee/langues/' + l + '/quotidien/' + quoi; }

  /* Texte du jour : faits et étapes enregistrés par quotidien-2.js */
  function statutJour(l, date) {
    var faits = lire('ecg-' + l + '-quotidien-faits', []), etapes = lire('ecg-' + l + '-quotidien-etapes', {}) || {};
    if ((Array.isArray(faits) && faits.indexOf(date) !== -1) || etapes[date] >= 5) return { st: 'fait', e: 5 };
    return etapes[date] ? { st: 'encours', e: etapes[date] } : { st: 'afaire', e: 0 };
  }
  /* semaines de suite avec au moins un texte fait (deux textes par semaine et par langue) */
  function lundi(d) { return Math.floor((Date.parse(d + 'T12:00:00Z') / 864e5 + 3) / 7); }
  function serie(l) {
    var n = 0, prec = null, jours = (DONNEES[l] || {}).jours || [];
    (lire('ecg-' + l + '-quotidien-faits', []) || []).map(lundi).sort(function (a, b) { return a - b; }).forEach(function (w) {
      if (w === prec) return;
      n = prec !== null && w - prec === 1 ? n + 1 : 1; prec = w;
    });
    return prec === null || (jours[0] && lundi(jours[0].date) - prec > 1) ? 0 : n;
  }
  function themeDuJour(l) {
    var liste = ((window.ECG_THEMES || {})[l] || []).filter(function (x) { return x.date <= aujourdhui(); });
    return liste[0] || null;
  }
  function resultatTheme(D, l, date) { var R = D.prefs.themes[l + '/' + date]; return R && Array.isArray(R.r) ? R : null; }
  function aRevoir(l) {      // compteur commun de flashcards/synchro.js ; null : paquet pas ajouté ou pas encore compté
    var c = SYNC && SYNC.compte;
    return c && l in c.paquets ? c.paquets[l] : null;
  }

  /* ─── Blocs ─── */
  function colonne(l, D) {
    var I = INFO[l], jours = (DONNEES[l] || {}).jours || [], j = jours[0], h = '';
    var s = serie(l);
    h += '<section class="lq-col" style="--c:' + I.c + ';--cl:' + I.cl + '"><div class="lq-col-tete"><div><h2>' + I.Nom + '</h2><span>' + I.natif + '</span></div>' +
      '<small>' + (s ? t(s + (s > 1 ? ' semaines de suite' : ' semaine de suite')) : jours.length ? t('Pas de série en cours') : '') + '</small></div>';
    if (j) {
      var st = statutJour(l, j.date), href = lien(l, 'jour-' + j.date + '.html');
      h += '<a class="lq-photo" href="' + href + '"><span class="lq-photo-img" style="background-image:url(\'' + esc(R0 + j.image.replace(/^(\.\.\/)+/, '')) + '\')"></span>' +
        '<span class="lq-photo-txt"><span class="lq-lab">' + t('Le dernier texte · n° ' + j.numero) + '</span><b>' + esc(j.titre) + '</b></span></a>' +
        '<div class="lq-ligne lq-etat">' + (st.st === 'fait' ? '<span class="ok">✓ Fait</span><a class="lq-btn creux" href="' + href + '">Relire</a>'
          : st.st === 'encours' ? '<span class="ec">' + t((j.colle ? Math.min(st.e, 2) : st.e) + ' étape' + ((j.colle ? Math.min(st.e, 2) : st.e) > 1 ? 's' : '') + ' sur ' + (j.colle ? 2 : 5)) + '</span><a class="lq-btn" href="' + href + '">Reprendre</a>'
          : '<span class="af">' + t('À faire · ' + (j.colle ? 25 : 30) + ' min') + '</span><a class="lq-btn" href="' + href + '">Commencer</a>') + '</div>';
    } else {
      h += '<div class="lq-vide">' + t('Le premier texte ' + I.de + ' arrive bientôt.') + '</div>';
    }
    var x = themeDuJour(l), th = '<div class="lq-bloc"><div class="lq-lab">' + t('Le thème du jour') + '</div>';
    if (x) {
      var R = resultatTheme(D, l, x.date), hr = R0 + 'flashcards/theme.html#' + l + '/' + x.date;
      th += '<div class="lq-ligne"><a class="lq-th-titre" href="' + hr + '">' + t(x.titre) + '</a>' +
        (R ? '<b class="lq-note" style="color:' + couleurNote(R.n || 0) + '">' + note(R.n || 0) + '<small> / 20</small></b>' : '<a class="lq-btn creux" href="' + hr + '">Faire le thème</a>') + '</div>';
    } else th += '<p class="lq-gris">' + t('Pas encore de thème ' + I.de + ' : le premier arrive bientôt.') + '</p>';
    h += th + '</div>';
    var n = aRevoir(l);
    h += '<a class="lq-bloc lq-ligne lq-fc" href="' + R0 + 'flashcards/index.html#paquet/' + l + '"><span><span class="lq-lab">Mes flashcards</span><span>' +
      (n ? '<b>' + n + '</b>' + t(n > 1 ? ' cartes à revoir aujourd\'hui' : ' carte à revoir aujourd\'hui') : n === 0 ? t('Rien à revoir aujourd\'hui') : t('Les mots des textes, à garder en mémoire')) +
      '</span></span><i aria-hidden="true">→</i></a>';
    h += '<a class="lq-espace" href="' + lien(l, 'index.html') + '">' + t('Ouvrir l\'espace ' + I.de + ' →') + '</a>';
    return h + '</section>';
  }

  function journee(L, D) {
    var fait = 0, tot = 0;
    L.forEach(function (l) {
      var j = ((DONNEES[l] || {}).jours || [])[0];
      if (j) { tot++; if (statutJour(l, j.date).st === 'fait') fait++; }
      var x = themeDuJour(l);
      if (x) { tot++; if (resultatTheme(D, l, x.date)) fait++; }
    });
    if (!tot) return '';
    var r = 27, p = 2 * Math.PI * r, part = fait / tot;
    return '<div class="lq-journee"><svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="' + r + '" fill="none" stroke="#26262c" stroke-width="7"></circle>' +
      (part ? '<circle cx="32" cy="32" r="' + r + '" fill="none" stroke="#ececee" stroke-width="7" stroke-linecap="round" stroke-dasharray="' + (p * part).toFixed(1) + ' ' + p.toFixed(1) + '" transform="rotate(-90 32 32)"></circle>' : '') +
      '<text x="32" y="31" text-anchor="middle" fill="#ececee" font-size="17" font-weight="700" font-family="DM Sans">' + fait + '</text><text x="32" y="44" text-anchor="middle" fill="#8d8d96" font-size="9" font-family="DM Sans">sur ' + tot + '</text></svg>' +
      '<span><b>Où j’en suis</b><span>' + t(fait === tot ? 'Tout est fait, bravo.' : 'Derniers textes et thèmes, dans tes langues') + '</span></span></div>';
  }

  function regularite(L) {
    var h = '<span></span>', nb = 7;
    for (var k = nb; k >= 1; k--) h += '<span class="lq-rg-j">' + (k === 1 ? 'Dernier' : '') + '</span>';
    L.forEach(function (l) {
      var js = ((DONNEES[l] || {}).jours || []).slice(0, nb).reverse();
      h += '<span class="lq-rg-l"><i style="background:' + INFO[l].c + '"></i>' + INFO[l].Nom + '</span>';
      for (var v = js.length; v < nb; v++) h += '<span class="lq-rg"></span>';
      js.forEach(function (j, i) {
        var cl = statutJour(l, j.date).st === 'fait' ? 'fait' : i === js.length - 1 ? 'auj' : 'manque';
        h += '<a class="lq-rg ' + cl + '" style="--c:' + INFO[l].c + '" href="' + lien(l, 'jour-' + j.date + '.html') + '" title="' + t(INFO[l].Nom + ' · texte ' + j.numero) + '"></a>';
      });
    });
    return '<section class="lq-carte"><div class="lq-carte-tete"><h2>Ma régularité</h2><span>sur les derniers textes</span></div>' +
      '<div class="lq-rg-grille">' + h + '</div><div class="lq-leg"><span><i class="fait"></i>texte fait</span><span><i class="manque"></i>' + t('pas fait') + '</span><span><i class="auj"></i>' + t('dernier texte, à faire') + '</span></div></section>';
  }

  function themes(L, D) {
    var moy = {}, toutes = [];
    L.forEach(function (l) {
      var n = Object.keys(D.prefs.themes).filter(function (k) { return k.split('/')[0] === l && Array.isArray(D.prefs.themes[k].r); }).map(function (k) { return D.prefs.themes[k].n || 0; });
      moy[l] = n; toutes = toutes.concat(n);
    });
    var h = '<section class="lq-carte"><div class="lq-carte-tete"><h2>Mes thèmes</h2></div>';
    if (!toutes.length) {
      h += '<p class="lq-gris">' + t('Fais ton premier thème : tes moyennes, langue par langue, s\'afficheront ici.') + '</p>';
    } else {
      var m = toutes.reduce(function (a, b) { return a + b; }, 0) / toutes.length;
      h += '<div class="lq-moy"><b style="color:' + couleurNote(m) + '">' + note(Math.round(m * 4) / 4) + '<small> / 20</small></b><span>' + t((L.length > 1 ? 'Moyenne sur tes langues. ' : '') + toutes.length + (toutes.length > 1 ? ' thèmes faits' : ' thème fait') + ', meilleure note ' + note(Math.max.apply(null, toutes)) + '.') + '</span></div>' +
        L.map(function (l) {
          var n = moy[l], v = n.length ? n.reduce(function (a, b) { return a + b; }, 0) / n.length : null;
          return '<div class="lq-barre"><span><i style="background:' + INFO[l].c + '"></i>' + INFO[l].Nom + '</span><i><u style="width:' + (v == null ? 0 : Math.round(v / 20 * 100)) + '%;background:' + INFO[l].c + '"></u></i><b>' + (v == null ? '–' : note(Math.round(v * 4) / 4)) + '</b></div>';
        }).join('');
    }
    return h + '<a class="lq-plus" href="' + R0 + 'flashcards/themes.html">' + t('Tous mes thèmes →') + '</a></section>';
  }

  var filtre = '', tout = false;
  function derniers(L) {
    var l = [];
    L.forEach(function (x) { ((DONNEES[x] || {}).jours || []).forEach(function (j) { l.push({ l: x, j: j }); }); });
    l.sort(function (a, b) { return a.j.date < b.j.date ? 1 : a.j.date > b.j.date ? -1 : L.indexOf(a.l) - L.indexOf(b.l); });
    if (!l.length) return '';
    var vus = l.filter(function (x) { return !filtre || x.l === filtre; }), montres = tout ? vus : vus.slice(0, 6);
    var pills = '<div class="lq-pills" role="group" aria-label="Filtrer par langue"><button type="button" data-f="" aria-pressed="' + !filtre + '">Toutes</button>' +
      (L.length > 1 ? L.map(function (x) { return '<button type="button" data-f="' + x + '" aria-pressed="' + (filtre === x) + '"><i style="background:' + INFO[x].c + '"></i>' + INFO[x].Nom + '</button>'; }).join('') : '') + '</div>';
    var lignes = montres.map(function (x) {
      var st = statutJour(x.l, x.j.date).st;
      return '<a class="lq-jour" href="' + lien(x.l, 'jour-' + x.j.date + '.html') + '"><span class="lq-jl"><i style="background:' + INFO[x.l].c + '"></i>' + INFO[x.l].Nom + '</span>' +
        '<span class="lq-jn">Texte ' + x.j.numero + '</span><b>' + esc(x.j.titre) + '</b><span class="lq-js ' + st + '">' + (st === 'fait' ? '✓ Fait' : st === 'encours' ? 'En cours' : 'À faire') + '</span></a>';
    }).join('');
    var reste = vus.length - montres.length;
    return '<section class="lq-derniers"><div class="lq-der-tete"><h2>Les derniers textes</h2>' + pills + '</div><div class="lq-carte lq-liste">' + lignes + '</div>' +
      (reste > 0 ? '<button type="button" class="lq-voir" data-a="tout">' + t('Voir ' + (reste > 1 ? 'les ' + reste + ' textes précédents' : 'le texte précédent') + ' →') + '</button>' : '') + '</section>';
  }

  function rendre() {
    var L = ML.visibles(), D = flash();
    app.innerHTML = '<header class="lq-tete"><div><h1>Les langues au quotidien</h1><p>' + t('Deux textes d\'actualité par semaine et des thèmes, dans chacune de tes langues.') + '</p></div>' + journee(L, D) + '</header>' +
      '<div class="lq-ml">' + ML.panneau() + '</div>' +
      '<div class="lq-cols n' + L.length + '">' + L.map(function (l) { return colonne(l, D); }).join('') + '</div>' +
      '<div class="lq-deux">' + regularite(L) + themes(L, D) + '</div>' + derniers(L);
  }

  /* Chargement : index de chaque langue (bloc <script id="jours">) et liste des thèmes */
  function chargerJours(l) {
    return fetch(R0 + 'premiere_annee/langues/' + l + '/quotidien/index.html', { cache: 'no-cache' }).then(function (r) { return r.ok ? r.text() : ''; }).then(function (html) {
      var m = /<script id="jours">([\s\S]*?)<\/script>/.exec(html), w = {};
      if (m) { try { new Function('window', m[1])(w); } catch (e) { w = {}; } }
      var jours = (w.QUOTIDIEN_JOURS || []).slice().sort(function (a, b) { return a.date < b.date ? 1 : -1; });
      DONNEES[l] = { jours: jours };
    }).catch(function () { DONNEES[l] = { jours: [] }; });
  }
  function chargerThemes() {
    return new Promise(function (ok) {
      var s = document.createElement('script');
      s.src = R0 + 'flashcards/themes/liste.js?v=' + Math.floor(Date.now() / 60000);
      s.onload = s.onerror = function () { ok(); };
      document.head.appendChild(s);
    });
  }

  app.addEventListener('click', function (e) {
    var b = e.target.closest('[data-f],[data-a]');
    if (!b) return;
    if (b.hasAttribute('data-f')) { filtre = b.getAttribute('data-f'); tout = false; rendre(); }
    else if (b.getAttribute('data-a') === 'tout') { tout = true; rendre(); }
  });
  ML.brancher(app, rendre);
  app.innerHTML = '<p class="lq-gris" style="padding:40px 0">Chargement…</p>';
  Promise.all(ML.TOUTES.map(chargerJours).concat([chargerThemes()])).then(function () {
    rendre();
    if (SYNC && SYNC.surChangement) SYNC.surChangement(rendre);
    document.addEventListener('ecg:flashcards', rendre);
    if (SYNC && SYNC.synchroniser) SYNC.synchroniser();
  });
})();
