/* Espace « Mes thèmes d'anglais » (flashcards/themes.html), nouvelle formule (décembre 2026, maquette « Mes thèmes ·
   version retenue » validée par le propriétaire) : le thème du jour avec sa première phrase, la moyenne et sa courbe,
   ce que l'élève rate le plus (par type de faute, une couleur par type, comme dans les corrigés), les cartes gardées
   dans ses flashcards, puis les derniers thèmes (recherche, « Voir les N thèmes précédents ») et le calendrier.
   Lit themes/liste.js (ECG_THEMES) et les résultats de l'élève (D.prefs.themes, synchro.js). Les fautes sont
   recalculées en chargeant le fichier de chaque thème corrigé (themes/<langue>/<date>.js) avec le même moteur que la
   page du thème (theme-correcteur.js) : rien d'autre à enregistrer. CSS : themes-2.css. */
(function () {
  'use strict';
  var C = window.ECGThemeCorrecteur, SYNC = window.ECGFlashSync, LISTE = window.ECG_THEMES || {};
  var app = document.getElementById('app');
  var LANGUE = 'anglais', LECONS = '../premiere_annee/langues/anglais/', VISIBLES = 5;
  var TYPES = { grammaire: 'Grammaire', gallicisme: 'Gallicisme', 'faux-sens': 'Faux-sens', contresens: 'Contresens',
    barbarisme: 'Barbarisme', oubli: 'Oubli' };
  var COUL = { vert: '#7fd8ac', bleuc: '#9db4ff', orange: '#f59f5b', bleu: '#3b5bdb' };
  var MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function typo(s) { return String(s == null ? '' : s).replace(/'/g, '’').replace(/ ([:;!?»%])/g, ' $1').replace(/« /g, '« ').replace(/(\d) (\d{3})/g, '$1 $2'); }
  function t(s) { return typo(esc(s)); }
  function note(x) { return String(Math.round(x * 100) / 100).replace('.', ','); }
  function pl(n, un, plusieurs) { return n + ' ' + (n > 1 ? (plusieurs || un + 's') : un); }
  function dateObj(d) { return new Date(d + 'T12:00:00'); }
  function jour(d) { return dateObj(d).toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' }).replace(/^./, function (c) { return c.toUpperCase(); }); }
  function jourSemaine(d) { return dateObj(d).toLocaleDateString('fr-FR', { weekday: 'long' }).replace(/^./, function (c) { return c.toUpperCase(); }); }
  function iso(x) { return x.getFullYear() + '-' + ('0' + (x.getMonth() + 1)).slice(-2) + '-' + ('0' + x.getDate()).slice(-2); }
  function aujourdhui() { return iso(new Date()); }
  function couleur(n) { return n >= 15 ? COUL.vert : n >= 12 ? COUL.bleuc : COUL.orange; }

  function donnees() {
    var d = (SYNC && SYNC.charger()) || (SYNC ? SYNC.neuf() : {});
    d.prefs = d.prefs || {}; d.prefs.themes = d.prefs.themes || {}; d.srs = d.srs || {}; d.perso = d.perso || [];
    return d;
  }
  function resultat(D, date) { var R = D.prefs.themes[LANGUE + '/' + date]; return R && Array.isArray(R.r) ? R : null; }
  function connue(D, id) { var st = D.srs[LANGUE + '/' + id]; return !!(st && st.s); }

  var CHARGES = {};
  function charger(date) {
    var cle = LANGUE + '/' + date;
    if (window.ECG_THEMES_DONNEES && window.ECG_THEMES_DONNEES[cle]) return Promise.resolve(window.ECG_THEMES_DONNEES[cle]);
    if (!CHARGES[cle]) CHARGES[cle] = new Promise(function (ok) {
      var s = document.createElement('script');
      s.src = 'themes/' + LANGUE + '/' + date + '.js?v=' + Math.floor(Date.now() / 60000);
      s.onload = function () { ok((window.ECG_THEMES_DONNEES || {})[cle] || null); };
      s.onerror = function () { ok(null); };
      document.head.appendChild(s);
    });
    return CHARGES[cle];
  }

  /* Phrase française du thème, avec les mots de cartes (vert si l'élève les connaît) et les mots ou expressions difficiles (pointillés) */
  function phraseFr(D, p) {
    var k = 0;
    return typo(esc(p.fr)).replace(/\(\((.+?)\)\)|\[\[(.+?)\]\]/g, function (x, carte, aide) {
      if (carte != null) { var c = (p.cartes || [])[k++]; return '<span class="' + (c && connue(D, c.id) ? 't2-connu' : 't2-nouveau') + '">' + carte + '</span>'; }
      return '<span class="t2-nouveau">' + aide + '</span>';
    });
  }

  /* Fautes de tous les thèmes corrigés : par type (nombre et dernier exemple) et par leçon */
  function fautes(D, liste) {
    var faits = liste.filter(function (x) { return resultat(D, x.date); });
    return Promise.all(faits.map(function (x) { return charger(x.date); })).then(function (Ts) {
      var types = {}, lecons = {}, total = 0;
      Ts.forEach(function (T, k) {
        if (!T) return;
        var R = resultat(D, faits[k].date), nb = Math.max(1, Math.min(T.phrases.length, +R.nb || R.r.length));
        T.phrases.slice(0, nb).forEach(function (p, i) {
          var r = C.corrigerPhrase(p, R.r[i] || '');
          r.morceaux.forEach(function (m) {
            m.fautes.forEach(function (f) {
              total++;
              var g = types[f.type] = types[f.type] || { n: 0, ex: null };
              g.n++;
              if (!g.ex) g.ex = f;
              if (f.lecon) {
                var c = f.lecon.n + '#' + (f.lecon.ancre || '');
                var l = lecons[c] = lecons[c] || { n: 0, lecon: f.lecon, type: f.type };
                l.n++;
              }
            });
          });
        });
      });
      return { types: types, lecons: lecons, total: total, themes: faits.length };
    });
  }

  /* ─── Blocs ─── */
  function tete() {
    return '<header class="t2-tete"><div><div class="t2-lab">' + t('Anglais · 1re année') + '</div><h1>' + t('Mes thèmes d\'anglais') + '</h1>' +
      '<p>' + t('Chaque jour, des phrases de presse à traduire, corrigées et notées sur 20. Tes fautes deviennent des cartes à revoir.') + '</p></div>' +
      '<nav class="t2-onglets" aria-label="Anglais au quotidien"><a href="../premiere_annee/langues/anglais/quotidien/index.html">Le texte du jour</a>' +
      '<a href="themes.html" aria-current="page">' + t('Mes thèmes') + '</a><a href="index.html">Mes flashcards</a></nav></header>';
  }
  function nbChoisi(D, x) { return Math.max(1, Math.min(x.phrases || 5, +D.prefs.themeNb || x.phrases || 5)); }
  function choixNb(D, x) {
    var nb = nbChoisi(D, x), b = '';
    for (var c = 1; c <= (x.phrases || 5); c++) b += '<button type="button" data-nb="' + c + '" class="' + (c === nb ? 'actif' : '') + '" aria-pressed="' + (c === nb) + '">' + c + '</button>';
    return '<div class="t2-nb"><span>' + t('Combien de phrases aujourd\'hui ?') + '</span><div class="choix" role="group" aria-label="Nombre de phrases à traduire">' + b + '</div></div>';
  }
  function une(D, x, T) {
    var R = resultat(D, x.date), nb = nbChoisi(D, x), lien = 'theme.html#' + LANGUE + '/' + esc(x.date);
    var p0 = T && T.phrases[0], connus = 0, nouveaux = 0;
    if (T) T.phrases.forEach(function (p) { (p.cartes || []).forEach(function (c) { if (connue(D, c.id)) connus++; else nouveaux++; }); nouveaux += (p.aides || []).length; });
    var leg = [];
    if (connus) leg.push('<span><span class="t2-connu">' + t('souligné en vert') + '</span>' + t(' : ' + pl(connus, 'mot') + ' de tes flashcards') + '</span>');
    if (nouveaux) leg.push('<span><span class="t2-nouveau">' + t('en pointillés') + '</span>' + t(' : ' + (nouveaux > 1 ? nouveaux + ' mots ou expressions difficiles' : 'un mot ou une expression difficile') + ', avec leur traduction') + '</span>');
    if (T && T.source) leg.push('<span>' + t('Source : ' + T.source.media + (T.source.date ? ', ' + T.source.date : '')) + '</span>');
    var bas = R
      ? '<div class="t2-une-fait">' + t('Tu as fait ce thème : ') + '<b>' + t(note(R.n || 0) + ' / 20') + '</b><a class="t2-btn" href="' + lien + '">Voir ma correction</a></div>'
      : choixNb(D, x) + '<a class="t2-btn" href="' + lien + '">' + t('Faire le thème · ' + (3 * nb) + ' min') + '</a>';
    return '<section class="t2-carte t2-une" aria-label="Le thème du jour"><div class="t2-une-haut"><div class="t2-lab bleu">' +
      t((x.date === aujourdhui() ? 'Le thème du jour · ' : 'Le dernier thème · ') + jour(x.date)) + '</div><span>' +
      t(pl(x.phrases || 5, 'phrase') + ' · environ ' + 3 * (x.phrases || 5) + ' min') + '</span></div>' +
      '<h2><a href="' + lien + '" style="color:inherit">' + t(x.titre) + '</a></h2>' +
      (p0 ? '<blockquote>' + phraseFr(D, p0) + '</blockquote>' : '') +
      (leg.length ? '<div class="t2-legende">' + leg.join('') + '</div>' : '') +
      '<div class="t2-une-bas">' + bas + '</div></section>';
  }
  function courbe(D, liste) {
    var serie = liste.slice(0, 8).reverse(), w = 340, h = 180, n = serie.length;
    var pts = [], trous = '';
    serie.forEach(function (x, i) {
      var cx = n > 1 ? 20 + i * (w - 40) / (n - 1) : w / 2, R = resultat(D, x.date);
      if (R) pts.push([cx, h - 20 - ((R.n || 0) / 20) * (h - 40), R.n || 0]);
      else trous += '<circle cx="' + cx.toFixed(0) + '" cy="' + (h / 2).toFixed(0) + '" r="5" fill="none" stroke="#55555c" stroke-dasharray="2 2"></circle>';
    });
    var y10 = h / 2;
    return '<svg class="t2-courbe" viewBox="0 0 ' + w + ' ' + h + '" role="img" aria-label="' + t('Tes notes, du plus ancien au plus récent de tes ' + pl(n, 'dernier thème', 'derniers thèmes')) + '">' +
      '<line x1="0" x2="' + w + '" y1="' + y10 + '" y2="' + y10 + '" stroke="#26262b" stroke-dasharray="4 4"></line>' +
      '<text x="' + w + '" y="' + (y10 - 6) + '" fill="#55555c" font-size="11" text-anchor="end" font-family="DM Sans">10 / 20</text>' +
      (pts.length > 1 ? '<polyline points="' + pts.map(function (p) { return p[0].toFixed(0) + ',' + p[1].toFixed(0); }).join(' ') + '" fill="none" stroke="' + COUL.bleu + '" stroke-width="3" stroke-linejoin="round"></polyline>' : '') +
      pts.map(function (p) {
        return '<circle cx="' + p[0].toFixed(0) + '" cy="' + p[1].toFixed(0) + '" r="5" fill="' + couleur(p[2]) + '"></circle>' +
          '<text x="' + p[0].toFixed(0) + '" y="' + (p[1] - 12).toFixed(0) + '" fill="#c3c3ca" font-size="12" text-anchor="middle" font-family="DM Sans">' + note(p[2]) + '</text>';
      }).join('') + trous + '</svg>';
  }
  function moyenne(D, liste) {
    var faits = liste.filter(function (x) { return resultat(D, x.date); }), notes = faits.map(function (x) { return resultat(D, x.date).n || 0; });
    var html = '<section class="t2-carte" aria-label="Ma moyenne"><div class="t2-lab">Ma moyenne</div>';
    if (!notes.length) {
      return html + '<div class="t2-moy-haut"><b>–</b><span>/ 20</span></div><p class="t2-vide">' +
        t('Fais ton premier thème : ta moyenne et la courbe de tes notes s\'afficheront ici.') + '</p>' +
        '<div class="t2-deux"><div><b>0</b><div>' + t('thème fait sur ' + liste.length) + '</div></div><div><b>–</b><div>meilleure note</div></div></div></section>';
    }
    var moy = notes.reduce(function (a, b) { return a + b; }, 0) / notes.length;
    /* Évolution : moyenne des 7 derniers jours contre les 7 jours d'avant, s'il y a des notes dans les deux */
    var j0 = new Date(); j0.setHours(12, 0, 0, 0);
    function dans(x, a, b) { var d = (j0 - dateObj(x.date)) / 864e5; return d >= a && d < b; }
    var rec = faits.filter(function (x) { return dans(x, 0, 7); }).map(function (x) { return resultat(D, x.date).n || 0; });
    var anc = faits.filter(function (x) { return dans(x, 7, 14); }).map(function (x) { return resultat(D, x.date).n || 0; });
    var evo = '';
    if (rec.length && anc.length) {
      var d = Math.round((rec.reduce(function (a, b) { return a + b; }, 0) / rec.length - anc.reduce(function (a, b) { return a + b; }, 0) / anc.length) * 2) / 2;
      if (d) evo = '<em style="color:' + (d > 0 ? COUL.vert : COUL.orange) + '">' + t((d > 0 ? '+' : '') + note(d) + ' en une semaine') + '</em>';
    }
    return html + '<div class="t2-moy-haut"><b>' + note(Math.round(moy * 100) / 100) + '</b><span>/ 20</span>' + evo + '</div>' + courbe(D, liste) +
      '<div class="t2-deux"><div><b>' + faits.length + '</b><div>' + t((faits.length > 1 ? 'thèmes faits' : 'thème fait') + ' sur ' + liste.length) + '</div></div>' +
      '<div><b>' + note(Math.max.apply(null, notes)) + '</b><div>meilleure note</div></div></div></section>';
  }
  function rate(D, liste) {
    var faits = liste.filter(function (x) { return resultat(D, x.date); }).length;
    return '<section class="t2-carte t2-rate" id="t2-rate" aria-label="Ce que je rate le plus"><div class="t2-rate-haut"><div class="t2-lab">' + t('Ce que je rate le plus') + '</div>' +
      '<span>' + t(faits ? 'Calcul de tes fautes…' : 'une couleur par type, comme dans les corrigés') + '</span></div>' +
      (faits ? '' : '<p class="t2-vide">' + t('Après ton premier thème corrigé, tes fautes s\'affichent ici par type (grammaire, gallicismes, faux-sens…), avec la leçon à revoir en premier.') + '</p>') + '</section>';
  }
  function remplirRate(res) {
    var box = document.getElementById('t2-rate');
    if (!box) return;
    var haut = box.querySelector('.t2-rate-haut span');
    if (!res.total) {
      haut.textContent = typo(pl(res.themes, 'thème corrigé', 'thèmes corrigés'));
      box.insertAdjacentHTML('beforeend', '<p class="t2-vide">' + t('Aucune faute prévue dans tes thèmes corrigés : continue comme ça.') + '</p>');
      return;
    }
    haut.textContent = typo(pl(res.total, 'faute') + ' sur ' + pl(res.themes, 'thème') + ' · une couleur par type, comme dans les corrigés');
    var ordre = Object.keys(res.types).sort(function (a, b) { return res.types[b].n - res.types[a].n; });
    var max = res.types[ordre[0]].n;
    var lignes = ordre.map(function (ty) {
      var g = res.types[ty];
      return '<div class="t2-type c-' + esc(ty) + '"><span style="color:var(--c)">' + t(TYPES[ty] || ty) + '</span><i><u style="width:' + Math.round(g.n / max * 100) + '%;background:var(--c)"></u></i><b>' + g.n + '</b>' +
        '<span class="ex" lang="en"><s>' + esc(g.ex.faux) + '</s> <span style="color:#6b6f7c">→</span> <em>' + esc(g.ex.juste) + '</em></span></div>';
    }).join('');
    var L = Object.keys(res.lecons).map(function (k) { return res.lecons[k]; }).sort(function (a, b) { return b.n - a.n; })[0];
    var conseil = L ? '<p>' + t('À travailler en premier : ') + '<b class="c-' + esc(L.type) + '" style="color:var(--c)">' + t(L.lecon.titre) + '</b>' +
      t(' (' + pl(L.n, 'faute') + '). ') + '<a href="' + esc(LECONS + 'lecon' + L.lecon.n + '.html' + (L.lecon.ancre ? '#' + L.lecon.ancre : '')) + '">' + t('Revoir la leçon ' + L.lecon.n + ' →') + '</a></p>' : '';
    box.insertAdjacentHTML('beforeend', lignes + conseil);
  }
  function garde(D) {
    var q = null;
    D.perso.forEach(function (x) { if (x.id === 'theme-' + LANGUE) q = x; });
    var n = q ? (q.cartes || []).length : 0, fin = new Date(); fin.setHours(23, 59, 59, 999);
    var dues = q ? (q.cartes || []).filter(function (c) { var st = D.srs[q.id + '/' + c.i]; return !st || !st.d || st.d <= fin.getTime(); }).length : 0;
    return '<a class="t2-garde" href="' + (n ? 'index.html#paquet/theme-' + LANGUE : 'index.html') + '"><div class="t2-lab">' + t('Gardés dans mes flashcards') + '</div><b>' + n + '</b>' +
      '<span>' + t(n ? (n > 1 ? 'mots et fautes' : 'mot ou faute') + ' de mes thèmes, dans le paquet « Mes thèmes d\'anglais »' : 'Après chaque correction, tu choisis les mots et les fautes à garder : ils arrivent ici.') + '</span>' +
      (n ? '<small>' + t(dues ? 'dont ' + dues + ' à revoir aujourd\'hui' : 'rien à revoir aujourd\'hui') + '</small>' : '') +
      '<em>' + t(n ? 'Réviser →' : 'Mes flashcards →') + '</em></a>';
  }

  /* ─── Tous les thèmes et calendrier ─── */
  var tout = false, filtre = '', moisVu = null;
  function sansAccent(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  function lignes(D, liste) {
    var dernier = liste[0] && liste[0].date;
    var l = liste.filter(function (x) { return !filtre || sansAccent(x.titre + ' ' + jour(x.date) + ' ' + x.date).indexOf(sansAccent(filtre)) !== -1; });
    var montres = filtre || tout ? l : l.slice(0, VISIBLES), html = '', mois = '';
    montres.forEach(function (x) {
      var d = dateObj(x.date), m = MOIS[d.getMonth()] + ' ' + d.getFullYear();
      if (m !== mois) { mois = m; html += '<div class="t2-lab t2-mois">' + t(m) + '</div>'; }
      var R = resultat(D, x.date);
      var etat = R ? '<span class="t2-etat" style="color:' + couleur(R.n || 0) + '">' + t(note(R.n || 0) + ' / 20') + '</span>'
        : x.date === dernier ? '<span class="t2-etat afaire">' + t('À faire') + '</span>' : '<span class="t2-etat pasfait">' + t('Pas fait') + '</span>';
      html += '<a class="t2-ligne" href="theme.html#' + LANGUE + '/' + esc(x.date) + '"><span>' + d.getDate() + '</span><span><small>' + t(jourSemaine(x.date) + (x.media ? ' · ' + x.media : '')) + '</small><b>' + t(x.titre) + '</b></span>' + etat + '</a>';
    });
    if (!montres.length) html = '<p class="t2-vide" style="padding:12px 0">' + t('Aucun thème ne correspond à ta recherche.') + '</p>';
    var reste = l.length - montres.length;
    if (reste > 0) html += '<button type="button" class="t2-lien t2-plus" data-a="tout">' + t('Voir ' + (reste > 1 ? 'les ' + reste + ' thèmes précédents' : 'le thème précédent') + ' →') + '</button>';
    return html;
  }
  function calendrier(D, liste) {
    var dates = {};
    liste.forEach(function (x) { dates[x.date] = x; });
    var moisListe = {};
    liste.forEach(function (x) { moisListe[x.date.slice(0, 7)] = 1; });
    var tous = Object.keys(moisListe).sort();
    if (!moisVu || !moisListe[moisVu]) moisVu = tous[tous.length - 1];
    var a = +moisVu.slice(0, 4), m = +moisVu.slice(5, 7) - 1, premier = new Date(a, m, 1, 12), nbj = new Date(a, m + 1, 0).getDate();
    var k = tous.indexOf(moisVu), faits = 0, auj = aujourdhui(), dernier = liste[0] && liste[0].date;
    var g = 'LMMJVSD'.split('').map(function (j) { return '<span>' + j + '</span>'; }).join('');
    for (var v = 0; v < (premier.getDay() + 6) % 7; v++) g += '<span class="j"></span>';
    for (var j = 1; j <= nbj; j++) {
      var d = moisVu + '-' + ('0' + j).slice(-2), x = dates[d], R = x && resultat(D, d), cl = 'j' + (d === auj ? ' auj' : '');
      if (R) { faits++; g += '<a class="' + cl + (d === dernier ? ' dernier' : '') + '" style="background:' + couleur(R.n || 0) + '" href="theme.html#' + LANGUE + '/' + d + '" title="' + t(note(R.n || 0) + ' / 20 · ' + x.titre) + '">' + j + '</a>'; }
      else if (x) g += '<a class="' + cl + ' afaire" href="theme.html#' + LANGUE + '/' + d + '" title="' + t('À faire · ' + x.titre) + '">' + j + '</a>';
      else g += '<span class="' + cl + '">' + j + '</span>';
    }
    var nom = MOIS[m].replace(/^./, function (c) { return c.toUpperCase(); }) + ' ' + a;
    return '<aside class="t2-carte t2-cal" aria-label="Calendrier des thèmes"><div class="t2-cal-haut"><b>' + t(nom) + '</b><span>' + t(pl(faits, 'thème fait', 'thèmes faits')) + '</span>' +
      (tous.length > 1 ? '<div class="t2-cal-nav"><button type="button" data-a="mois" data-v="-1" aria-label="Mois précédent"' + (k > 0 ? '' : ' disabled') + '>‹</button>' +
        '<button type="button" data-a="mois" data-v="1" aria-label="Mois suivant"' + (k < tous.length - 1 ? '' : ' disabled') + '>›</button></div>' : '') + '</div>' +
      '<div class="t2-grille">' + g + '</div><div class="t2-cal-leg">' +
      '<span><i style="background:' + COUL.vert + '"></i>15 et plus</span><span><i style="background:' + COUL.bleuc + '"></i>' + t('12 à 15') + '</span>' +
      '<span><i style="background:' + COUL.orange + '"></i>moins de 12</span><span><i style="border:1px solid #e8c547"></i>' + t('à faire') + '</span></div></aside>';
  }

  /* ─── Page ─── */
  var LISTE_VISIBLE = [];
  function rendre() {
    var D = donnees(), liste = LISTE_VISIBLE = (LISTE[LANGUE] || []).filter(function (x) { return x.date <= aujourdhui(); });
    if (!liste.length) { app.innerHTML = tete() + '<p class="t2-vide">' + t('Pas encore de thème : le premier arrive bientôt.') + '</p>'; return; }
    var x = liste[0];
    charger(x.date).then(function (T) {
      var y = window.scrollY;
      app.innerHTML = tete() +
        '<div class="t2-r1">' + une(D, x, T) + moyenne(D, liste) + '</div>' +
        '<div class="t2-r2">' + rate(D, liste) + garde(D) + '</div>' +
        '<div class="t2-r3"><section aria-label="Tous les thèmes"><div class="t2-liste-haut"><h2>' + t('Tous les thèmes') + ' <span>' + t(pl(liste.length, 'thème')) + '</span></h2>' +
        '<label class="t2-cherche"><span aria-hidden="true">⌕</span><input type="search" id="t2-q" placeholder="' + t('Chercher un sujet, une date…') + '" value="' + esc(filtre) + '" aria-label="Chercher un thème"></label></div>' +
        '<div id="t2-lignes">' + lignes(D, liste) + '</div></section>' + calendrier(D, liste) + '</div>';
      window.scrollTo(0, y);
      if (liste.some(function (z) { return resultat(D, z.date); })) fautes(D, liste).then(remplirRate);
    });
  }
  app.addEventListener('click', function (e) {
    var b = e.target.closest('[data-a],[data-nb]');
    if (!b) return;
    var D = donnees();
    if (b.hasAttribute('data-nb')) { D.prefs.themeNb = +b.getAttribute('data-nb'); if (SYNC) SYNC.enregistrer(D); rendre(); return; }
    var a = b.getAttribute('data-a');
    if (a === 'tout') { tout = true; document.getElementById('t2-lignes').innerHTML = lignes(D, LISTE_VISIBLE); }
    else if (a === 'mois') {
      var l = {}; LISTE_VISIBLE.forEach(function (x) { l[x.date.slice(0, 7)] = 1; });
      var tous = Object.keys(l).sort(), k = tous.indexOf(moisVu) + +b.getAttribute('data-v');
      if (tous[k]) { moisVu = tous[k]; var cal = app.querySelector('.t2-cal'); cal.outerHTML = calendrier(D, LISTE_VISIBLE); }
    }
  });
  app.addEventListener('input', function (e) {
    if (e.target.id !== 't2-q') return;
    filtre = e.target.value.trim();
    document.getElementById('t2-lignes').innerHTML = lignes(donnees(), LISTE_VISIBLE);
  });

  if (SYNC) SYNC.surChangement(rendre);
  rendre();
  if (SYNC && SYNC.synchroniser) SYNC.synchroniser();
})();
