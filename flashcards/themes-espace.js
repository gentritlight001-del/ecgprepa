/* Espace des thèmes (flashcards/themes.html). Sans ancre : l'espace commun « Mes thèmes de langues » (maquette validée par
   le propriétaire, décembre 2026 : une colonne par langue de l'élève, mes-langues.js ; sa semaine de thèmes ; en tout ;
   tous les thèmes avec un filtre par langue et un calendrier à points de couleur). Avec #anglais, #espagnol ou #allemand :
   l'espace d'une langue (maquette « Mes thèmes · version retenue », couleur de la langue) : le thème du jour avec sa première phrase, la moyenne et sa courbe,
   ce que l'élève rate le plus (par type de faute, une couleur par type, comme dans les corrigés), les cartes gardées
   dans ses flashcards, puis les derniers thèmes (recherche, « Voir les N thèmes précédents ») et le calendrier.
   Lit themes/liste.js (ECG_THEMES) et les résultats de l'élève (D.prefs.themes, synchro.js). Les fautes sont
   recalculées en chargeant le fichier de chaque thème corrigé (themes/<langue>/<date>.js) avec le même moteur que la
   page du thème (theme-correcteur.js) : rien d'autre à enregistrer. CSS : themes-2.css. */
(function () {
  'use strict';
  var C = window.ECGThemeCorrecteur, SYNC = window.ECGFlashSync, LISTE = window.ECG_THEMES || {};
  var app = document.getElementById('app');
  var LANGUES = {
    anglais: { Nom: 'Anglais', de: 'd\'anglais', lang: 'en' },
    espagnol: { Nom: 'Espagnol', de: 'd\'espagnol', lang: 'es' },
    allemand: { Nom: 'Allemand', de: 'd\'allemand', lang: 'de' }
  };
  var ACCENT = { anglais: '#3b5bdb', espagnol: '#c2333a', allemand: '#e8b931' };
  var LANGUE = 'anglais', LECONS = '../premiere_annee/langues/anglais/', VISIBLES = 5;
  function choisirLangue(l) { LANGUE = l; LECONS = '../premiere_annee/langues/' + l + '/'; COUL.bleu = ACCENT[l]; }
  var TYPES = { grammaire: 'Grammaire', gallicisme: 'Gallicisme', 'faux-sens': 'Faux-sens', contresens: 'Contresens',
    barbarisme: 'Barbarisme', oubli: 'Oubli', ponctuation: 'Ponctuation' };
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
  function resultat(D, date, l) { var R = D.prefs.themes[(l || LANGUE) + '/' + date]; return R && Array.isArray(R.r) ? R : null; }
  function connue(D, id) { var st = D.srs[LANGUE + '/' + id]; return !!(st && st.s); }

  var CHARGES = {};
  function charger(date, langue) {
    var cle = (langue || LANGUE) + '/' + date;
    if (window.ECG_THEMES_DONNEES && window.ECG_THEMES_DONNEES[cle]) return Promise.resolve(window.ECG_THEMES_DONNEES[cle]);
    if (!CHARGES[cle]) CHARGES[cle] = new Promise(function (ok) {
      var s = document.createElement('script');
      s.src = 'themes/' + cle + '.js?v=' + Math.floor(Date.now() / 60000);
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
  function fautes(D, liste, l) {
    l = l || LANGUE;
    var faits = liste.filter(function (x) { return resultat(D, x.date, l); });
    return Promise.all(faits.map(function (x) { return charger(x.date, l); })).then(function (Ts) {
      var types = {}, lecons = {}, total = 0;
      Ts.forEach(function (T, k) {
        if (!T) return;
        var R = resultat(D, faits[k].date, l), nb = Math.max(1, Math.min(T.phrases.length, +R.nb || R.r.length));
        T.phrases.slice(0, nb).forEach(function (p, i) {
          var r = C.corrigerPhrase(p, R.r[i] || '');
          (r.ponct || []).forEach(function (o) {
            total++;
            var g = types.ponctuation = types.ponctuation || { n: 0, ex: null };
            g.n++;
            if (!g.ex) g.ex = { type: 'ponctuation', faux: o.faux, juste: o.juste, regle: o.regle };
          });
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
    var I = LANGUES[LANGUE];
    return '<header class="t2-tete"><div><a class="t2-retour" href="themes.html">' + t('← Mes thèmes de langues') + '</a><h1>' + t('Mes thèmes ' + I.de) + '</h1>' +
      '<p>' + t('Chaque jour, des phrases de presse à traduire en ' + LANGUE + ', corrigées et notées sur 20. Tes fautes deviennent des cartes à revoir.') + '</p></div>' +
      '<nav class="t2-onglets" aria-label="' + t(I.Nom + ' au quotidien') + '"><a href="../premiere_annee/langues/' + LANGUE + '/quotidien/index.html">Le texte du jour</a>' +
      '<a href="themes.html#' + LANGUE + '" aria-current="page">' + t('Mes thèmes') + '</a><a href="index.html#paquet/' + LANGUE + '">Mes flashcards</a></nav></header>';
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
    return '<a class="t2-garde" href="' + (n ? 'index.html#paquet/' + LANGUE : 'index.html') + '"><div class="t2-lab">' + t('Gardés dans mes flashcards') + '</div><b>' + n + '</b>' +
      '<span>' + t(n ? (n > 1 ? 'mots et fautes' : 'mot ou faute') + ' de mes thèmes, dans le paquet « Mes thèmes ' + LANGUES[LANGUE].de + ' »' : 'Après chaque correction, tu choisis les mots et les fautes à garder : ils arrivent ici.') + '</span>' +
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
  function rendreLangue() {
    var D = donnees(), liste = LISTE_VISIBLE = (LISTE[LANGUE] || []).filter(function (x) { return x.date <= aujourdhui(); });
    if (!liste.length) { app.innerHTML = tete() + '<p class="t2-vide">' + t('Pas encore de thème ' + LANGUES[LANGUE].de + ' : le premier arrive bientôt.') + '</p>'; return; }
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

  /* ═══════════ Espace commun « Mes thèmes de langues » (sans ancre) ═══════════ */
  var ML = window.ECGMesLangues;
  var hubFiltre = '', hubTout = false, hubMois = null;
  function listeDe(l) { return (LISTE[l] || []).filter(function (x) { return x.date <= aujourdhui(); }); }
  function notesDe(D, l) { return listeDe(l).map(function (x) { var R = resultat(D, x.date, l); return R ? { date: x.date, n: R.n || 0 } : null; }).filter(Boolean); }
  function moyenneDe(ns) { return ns.length ? ns.reduce(function (a, b) { return a + b.n; }, 0) / ns.length : null; }
  function quart(x) { return note(Math.round(x * 4) / 4); }
  function spark(ns, c) {
    var w = 260, h = 54, n = ns.length;
    if (n < 2) return '';
    var pts = ns.map(function (x, i) { return [8 + i * (w - 16) / (n - 1), h - 8 - Math.max(0, Math.min(20, x.n)) / 20 * (h - 16), x.n]; });
    return '<svg class="t2h-spark" viewBox="0 0 ' + w + ' ' + h + '" aria-hidden="true"><polyline points="' + pts.map(function (p) { return p[0].toFixed(0) + ',' + p[1].toFixed(0); }).join(' ') + '" fill="none" stroke="' + c + '" stroke-width="2.5" stroke-linejoin="round"></polyline>' +
      pts.map(function (p) { return '<circle cx="' + p[0].toFixed(0) + '" cy="' + p[1].toFixed(0) + '" r="4" fill="' + couleur(p[2]) + '"></circle>'; }).join('') + '</svg>';
  }
  function hubTete(D, L) {
    var fait = 0, tot = 0, quoi = [];
    L.forEach(function (l) { var x = listeDe(l)[0]; if (x && x.date === aujourdhui()) { tot++; if (resultat(D, x.date, l)) fait++; else quoi.push(l); } });
    var r = 27, p = 2 * Math.PI * r;
    var droite = tot ? '<div class="t2h-jour"><svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="' + r + '" fill="none" stroke="#26262c" stroke-width="7"></circle>' +
      (fait ? '<circle cx="32" cy="32" r="' + r + '" fill="none" stroke="#ececee" stroke-width="7" stroke-linecap="round" stroke-dasharray="' + (p * fait / tot).toFixed(1) + ' ' + p.toFixed(1) + '" transform="rotate(-90 32 32)"></circle>' : '') +
      '<text x="32" y="31" text-anchor="middle" fill="#ececee" font-size="17" font-weight="700" font-family="DM Sans">' + fait + '</text><text x="32" y="44" text-anchor="middle" fill="#8d8d96" font-size="9" font-family="DM Sans">sur ' + tot + '</text></svg>' +
      '<span><b>' + t('Les thèmes du jour') + '</b><span>' + t(fait === tot ? 'Tous faits, bravo.' : 'À faire : ' + quoi.map(function (l) { return LANGUES[l].Nom.toLowerCase(); }).join(', ')) + '</span></span></div>' : '';
    return '<header class="t2-tete"><div><a class="t2-retour" href="../premiere_annee/langues/quotidien/index.html">' + t('← Les langues au quotidien') + '</a><h1>' + t('Mes thèmes de langues') + '</h1>' +
      '<p>' + t('Chaque jour, un thème par langue : des phrases de presse à traduire, corrigées et notées sur 20.') + '</p></div>' + droite + '</header>' +
      (ML ? '<div class="t2h-ml">' + ML.panneau() + '</div>' : '');
  }
  function hubColonne(D, l, T, fa) {
    var I = LANGUES[l], C = ML ? ML.INFO[l] : { c: '#6c8cff', cl: '#9db4ff' }, x = listeDe(l)[0];
    var h = '<section class="t2h-col" style="--c:' + C.c + ';--cl:' + C.cl + '"><div class="t2h-col-tete"><h2>' + I.Nom + '</h2><span>' + (ML ? ML.INFO[l].natif : '') + '</span></div>';
    if (!x) return h + '<p class="t2-vide t2h-pad">' + t('Pas encore de thème ' + I.de + ' : le premier arrive bientôt.') + '</p><a class="t2h-lien" href="themes.html#' + l + '">' + t('Mes thèmes ' + I.de + ' →') + '</a></section>';
    choisirLangue(l);
    var R = resultat(D, x.date, l), lien = 'theme.html#' + l + '/' + esc(x.date), p0 = T && T.phrases[0];
    h += '<div class="t2h-bloc"><div class="t2-lab" style="color:var(--cl)">' + t(x.date === aujourdhui() ? 'Le thème du jour' : 'Le dernier thème · ' + jour(x.date)) + '</div>' +
      '<h3><a href="' + lien + '">' + t(x.titre) + '</a></h3>' + (p0 ? '<blockquote>' + phraseFr(D, p0) + '</blockquote>' : '') +
      '<div class="t2h-etat">' + (R ? '<span><b style="color:' + couleur(R.n || 0) + '">' + note(R.n || 0) + '</b> / 20</span><a class="t2-btn creux" href="' + lien + '">Ma copie</a>'
        : '<span>' + t(pl(x.phrases || 5, 'phrase') + ' · environ ' + 3 * (x.phrases || 5) + ' min') + '</span><a class="t2-btn" href="' + lien + '">' + t('Faire le thème') + '</a>') + '</div></div>';
    var ns = notesDe(D, l), m = moyenneDe(ns);
    h += '<div class="t2h-bloc"><div class="t2h-ligne"><div class="t2-lab">Ma moyenne</div><b class="t2h-moy">' + (m == null ? '–' : quart(m)) + '<small> / 20</small></b></div>' +
      (ns.length > 1 ? spark(ns.slice(0, 7).reverse(), C.c) + '<span class="t2h-petit">' + t('les ' + Math.min(7, ns.length) + ' derniers thèmes') + '</span>' : '<span class="t2h-petit">' + t(ns.length ? 'Un thème fait : la courbe arrive au deuxième.' : 'Aucun thème fait pour l\'instant.') + '</span>') + '</div>';
    var tops = fa && fa.total ? Object.keys(fa.types).sort(function (a, b) { return fa.types[b].n - fa.types[a].n; }).slice(0, 2) : [];
    h += '<div class="t2h-bloc"><div class="t2-lab">' + t('Ce que je rate le plus') + '</div>' + (tops.length ? tops.map(function (ty) {
      return '<div class="t2h-ligne c-' + esc(ty) + '"><span class="t2h-type"><i></i>' + t(TYPES[ty] || ty) + '</span><span class="t2h-petit"><b>' + fa.types[ty].n + '</b>' + t(fa.types[ty].n > 1 ? ' fautes' : ' faute') + '</span></div>';
    }).join('') : '<span class="t2h-petit">' + t(ns.length ? 'Aucune faute prévue dans tes thèmes corrigés.' : 'Tes fautes s\'afficheront ici par type.') + '</span>') + '</div>';
    return h + '<a class="t2h-lien" href="themes.html#' + l + '">' + t('Mes thèmes ' + I.de + ' →') + '</a></section>';
  }
  function hubSemaine(D, L) {
    var auj = new Date(), jours = [], h = '<span></span>';
    for (var k = 6; k >= 0; k--) { var d = new Date(auj.getFullYear(), auj.getMonth(), auj.getDate() - k); jours.push(iso(d)); h += '<span class="t2h-sj">' + 'DLMMJVS'.charAt(d.getDay()) + ' ' + d.getDate() + '</span>'; }
    L.forEach(function (l) {
      var dispo = {};
      listeDe(l).forEach(function (x) { dispo[x.date] = x; });
      h += '<span class="t2h-sl"><i style="background:' + (ML ? ML.INFO[l].c : '#6c8cff') + '"></i>' + LANGUES[l].Nom + '</span>';
      jours.forEach(function (d) {
        var R = dispo[d] && resultat(D, d, l);
        if (R) h += '<a class="t2h-sc" href="theme.html#' + l + '/' + d + '" style="color:' + couleur(R.n || 0) + '">' + note(R.n || 0) + '</a>';
        else if (dispo[d]) h += '<a class="t2h-sc ' + (d === jours[6] ? 'afaire' : 'manque') + '" href="theme.html#' + l + '/' + d + '">' + (d === jours[6] ? t('à faire') : '') + '</a>';
        else h += '<span class="t2h-sc vide"></span>';
      });
    });
    return '<section class="t2-carte"><div class="t2h-ligne"><h2 class="t2h-h2">' + t('Ma semaine de thèmes') + '</h2></div><div class="t2h-sem">' + h + '</div>' +
      '<div class="t2-cal-leg"><span><i style="background:' + COUL.vert + '"></i>15 et plus</span><span><i style="background:' + COUL.bleuc + '"></i>' + t('12 à 15') + '</span><span><i style="background:' + COUL.orange + '"></i>moins de 12</span></div></section>';
  }
  function hubTotal(D, L) {
    var ns = [], cartes = 0;
    L.forEach(function (l) { ns = ns.concat(notesDe(D, l)); D.perso.forEach(function (x) { if (x.id === 'theme-' + l) cartes += (x.cartes || []).length; }); });
    var m = moyenneDe(ns), best = ns.length ? Math.max.apply(null, ns.map(function (x) { return x.n; })) : null;
    var c = [[m == null ? '–' : quart(m), 'moyenne générale'], [best == null ? '–' : note(best), 'meilleure note'], [ns.length, ns.length > 1 ? 'thèmes faits' : 'thème fait'], [cartes, cartes > 1 ? 'cartes gardées' : 'carte gardée']];
    return '<section class="t2-carte"><h2 class="t2h-h2">En tout</h2><div class="t2h-total">' + c.map(function (x) { return '<div><b>' + x[0] + '</b><span>' + t(x[1]) + '</span></div>'; }).join('') + '</div>' +
      '<a class="t2h-lien0" href="index.html">' + t('Réviser mes flashcards →') + '</a></section>';
  }
  function hubLignes(D, L) {
    var l = [];
    L.forEach(function (g) { listeDe(g).forEach(function (x) { l.push({ l: g, x: x }); }); });
    l.sort(function (a, b) { return a.x.date < b.x.date ? 1 : a.x.date > b.x.date ? -1 : L.indexOf(a.l) - L.indexOf(b.l); });
    l = l.filter(function (y) { return (!hubFiltre || y.l === hubFiltre) && (!filtre || sansAccent(y.x.titre + ' ' + jour(y.x.date) + ' ' + y.x.date + ' ' + y.l).indexOf(sansAccent(filtre)) !== -1); });
    var montres = hubTout || filtre ? l : l.slice(0, 8), html = '', mois = '';
    montres.forEach(function (y) {
      var x = y.x, d = dateObj(x.date), m = MOIS[d.getMonth()] + ' ' + d.getFullYear(), R = resultat(D, x.date, y.l);
      if (m !== mois) { mois = m; html += '<div class="t2-lab t2-mois">' + t(m) + '</div>'; }
      html += '<a class="t2-ligne t2h-l" href="theme.html#' + y.l + '/' + esc(x.date) + '"><span>' + d.getDate() + '</span><span class="t2h-ll"><i style="background:' + (ML ? ML.INFO[y.l].c : '#6c8cff') + '"></i>' + LANGUES[y.l].Nom + '</span><span><small>' + t(jourSemaine(x.date) + (x.media ? ' · ' + x.media : '')) + '</small><b>' + t(x.titre) + '</b></span>' +
        (R ? '<span class="t2-etat" style="color:' + couleur(R.n || 0) + '">' + t(note(R.n || 0) + ' / 20') + '</span>' : '<span class="t2-etat afaire">' + t(x.date === aujourdhui() ? 'À faire' : 'Pas fait') + '</span>') + '</a>';
    });
    if (!montres.length) html = '<p class="t2-vide" style="padding:12px 0">' + t(filtre ? 'Aucun thème ne correspond à ta recherche.' : 'Pas encore de thème.') + '</p>';
    var reste = l.length - montres.length;
    if (reste > 0) html += '<button type="button" class="t2-lien t2-plus" data-a="hubtout">' + t('Voir ' + (reste > 1 ? 'les ' + reste + ' thèmes précédents' : 'le thème précédent') + ' →') + '</button>';
    return html;
  }
  function hubCal(D, L) {
    var dates = {}, tous = {};
    L.forEach(function (l) { listeDe(l).forEach(function (x) { (dates[x.date] = dates[x.date] || []).push(l); tous[x.date.slice(0, 7)] = 1; }); });
    tous = Object.keys(tous).sort();
    if (!tous.length) return '';
    if (!hubMois || tous.indexOf(hubMois) === -1) hubMois = tous[tous.length - 1];
    var a = +hubMois.slice(0, 4), m = +hubMois.slice(5, 7) - 1, premier = new Date(a, m, 1, 12), nbj = new Date(a, m + 1, 0).getDate(), k = tous.indexOf(hubMois), faits = 0, auj = aujourdhui();
    var g = 'LMMJVSD'.split('').map(function (j) { return '<span>' + j + '</span>'; }).join('');
    for (var v = 0; v < (premier.getDay() + 6) % 7; v++) g += '<span class="j"></span>';
    for (var j = 1; j <= nbj; j++) {
      var d = hubMois + '-' + ('0' + j).slice(-2), ls = dates[d] || [];
      var pts = ls.map(function (l) { var R = resultat(D, d, l); if (R) faits++; var c = ML ? ML.INFO[l].c : '#6c8cff'; return '<i style="' + (R ? 'background:' + c : 'border:1.5px solid ' + c) + '"></i>'; }).join('');
      g += '<span class="j t2h-cj' + (d === auj ? ' auj' : '') + (ls.length ? ' plein' : '') + '">' + j + '<em>' + pts + '</em></span>';
    }
    var nom = MOIS[m].replace(/^./, function (c) { return c.toUpperCase(); }) + ' ' + a;
    return '<aside class="t2-carte t2-cal t2h-cal" aria-label="Calendrier des thèmes"><div class="t2-cal-haut"><b>' + t(nom) + '</b><span>' + t(pl(faits, 'thème fait', 'thèmes faits')) + '</span>' +
      (tous.length > 1 ? '<div class="t2-cal-nav"><button type="button" data-a="hubmois" data-v="-1" aria-label="Mois précédent"' + (k > 0 ? '' : ' disabled') + '>‹</button>' +
        '<button type="button" data-a="hubmois" data-v="1" aria-label="Mois suivant"' + (k < tous.length - 1 ? '' : ' disabled') + '>›</button></div>' : '') + '</div>' +
      '<div class="t2-grille">' + g + '</div><div class="t2-cal-leg">' + L.map(function (l) { return '<span><i style="background:' + (ML ? ML.INFO[l].c : '#6c8cff') + '"></i>' + LANGUES[l].Nom + '</span>'; }).join('') +
      '<span><i style="border:1.5px solid #8d8d96"></i>' + t('pas fait') + '</span></div></aside>';
  }
  function rendreHub() {
    var D = donnees(), L = ML ? ML.visibles() : ['anglais'];
    Promise.all(L.map(function (l) { var x = listeDe(l)[0]; return x ? charger(x.date, l) : null; })).then(function (Ts) {
      return Promise.all(L.map(function (l) { return notesDe(D, l).length ? fautes(D, listeDe(l), l) : null; })).then(function (Fs) {
        var y = window.scrollY;
        var pills = '<div class="t2h-pills" role="group" aria-label="Filtrer par langue"><button type="button" data-hf="" aria-pressed="' + !hubFiltre + '">Toutes</button>' +
          (L.length > 1 ? L.map(function (l) { return '<button type="button" data-hf="' + l + '" aria-pressed="' + (hubFiltre === l) + '"><i style="background:' + (ML ? ML.INFO[l].c : '#6c8cff') + '"></i>' + LANGUES[l].Nom + '</button>'; }).join('') : '') + '</div>';
        app.innerHTML = hubTete(D, L) +
          '<div class="t2h-cols n' + L.length + '">' + L.map(function (l, i) { return hubColonne(D, l, Ts[i], Fs[i]); }).join('') + '</div>' +
          '<div class="t2-r2">' + hubSemaine(D, L) + hubTotal(D, L) + '</div>' +
          '<div class="t2-r3"><section aria-label="Tous les thèmes"><div class="t2-liste-haut"><h2>' + t('Tous les thèmes') + '</h2>' + pills + '</div>' +
          '<label class="t2-cherche t2h-cherche"><span aria-hidden="true">⌕</span><input type="search" id="t2-q" placeholder="' + t('Chercher un sujet, une date…') + '" value="' + esc(filtre) + '" aria-label="Chercher un thème"></label>' +
          '<div id="t2-lignes">' + hubLignes(D, L) + '</div></section>' + hubCal(D, L) + '</div>';
        window.scrollTo(0, y);
      });
    });
  }

  /* ═══════════ Aiguillage : sans ancre l'espace commun, #<langue> l'espace d'une langue ═══════════ */
  function langueDeHash() { var h = decodeURIComponent(location.hash.replace(/^#/, '')).split('/')[0]; return LANGUES[h] ? h : null; }
  function majFil(l) {
    var f = document.getElementById('fil-langue');
    if (!f) return;
    f.innerHTML = l ? '<span class="sep">/</span><span class="current">' + LANGUES[l].Nom + '</span>' : '';
    var m = document.getElementById('fil-themes');
    if (m) { m.className = l ? '' : 'current'; m.innerHTML = l ? '<a href="themes.html">Mes thèmes</a>' : 'Mes thèmes'; }
    document.title = 'ECG Prépa — ' + (l ? 'Mes thèmes ' + LANGUES[l].de : 'Mes thèmes de langues');
  }
  function rendre() {
    var l = langueDeHash();
    app.className = 't2' + (l ? ' l-' + l : ' t2-hub');
    majFil(l);
    if (l) { choisirLangue(l); rendreLangue(); } else rendreHub();
  }
  window.addEventListener('hashchange', function () { filtre = ''; tout = false; moisVu = null; hubTout = false; rendre(); window.scrollTo(0, 0); });
  if (ML) ML.brancher(app, rendre);

  app.addEventListener('click', function (e) {
    var b = e.target.closest('[data-a],[data-nb],[data-hf]');
    if (!b) return;
    var D = donnees();
    if (b.hasAttribute('data-hf')) { hubFiltre = b.getAttribute('data-hf'); hubTout = false; rendre(); return; }
    if (b.getAttribute('data-a') === 'hubtout') { hubTout = true; document.getElementById('t2-lignes').innerHTML = hubLignes(D, ML ? ML.visibles() : ['anglais']); return; }
    if (b.getAttribute('data-a') === 'hubmois') {
      var L0 = ML ? ML.visibles() : ['anglais'], ms = {};
      L0.forEach(function (l) { listeDe(l).forEach(function (x) { ms[x.date.slice(0, 7)] = 1; }); });
      ms = Object.keys(ms).sort(); var kk = ms.indexOf(hubMois) + +b.getAttribute('data-v');
      if (ms[kk]) { hubMois = ms[kk]; app.querySelector('.t2h-cal').outerHTML = hubCal(D, L0); }
      return;
    }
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
    document.getElementById('t2-lignes').innerHTML = langueDeHash() ? lignes(donnees(), LISTE_VISIBLE) : hubLignes(donnees(), ML ? ML.visibles() : ['anglais']);
  });

  if (SYNC) SYNC.surChangement(rendre);
  rendre();
  if (SYNC && SYNC.synchroniser) SYNC.synchroniser();
})();
