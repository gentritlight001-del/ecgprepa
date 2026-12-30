/* Page « Mes langues » (maquette D2 validée par le propriétaire, décembre 2026) : premiere_annee/langues/index.html
   (1re année, grammaire) et deuxieme_annee/langues/index.html (2e année, civilisation), choisies par <body data-annee>.
   Une carte par langue choisie (ECGMesLangues ; sans choix, les trois), les autres langues en lignes discrètes.
   Tout est lu dans l'index de chaque langue : rien à mettre à jour à la main.
   1re année : texte du jour (.ci-jour), leçons (.chapter-item / .ci-nom), « Reprendre ma leçon » puis les 3 suivantes.
   2e année : grand sujet de l'année (premier .cx-sujet, sauf UNE ci-dessous), pays (.cx-tuile), « Reprendre ma fiche »,
   sinon la première fiche du premier pays (gratuite).
   La dernière leçon ou fiche ouverte est notée par auth.js (localStorage « ecg-langues-reprendre ») ; cette page la
   recopie dans les données synchronisées du compte (D.prefs.reprendre de flashcards/synchro.js) et lit la plus récente. */
(function () {
  'use strict';
  var ANNEE = document.body.getAttribute('data-annee') === '2' ? 2 : 1;
  var R = '../../';
  var CLE = 'ecg-langues-reprendre';
  /* Grand sujet affiché en haut de la carte (2e année), choisi par le propriétaire. Sinon, le premier du carrousel de l'index. */
  var UNE = { anglais: 'sujets/le-royaume-desuni.html', espagnol: 'sujets/l-amerique-latine-face-au-climat.html' };
  var INFO = {
    anglais: { nom: 'Anglais', natif: 'English', lang: 'en', c: '#6c8cff', cb: '#6c8cff', ci: '#0a0a0b' },
    espagnol: { nom: 'Espagnol', natif: 'Español', lang: 'es', c: '#ef5a5f', cb: '#c2333a', ci: '#ffffff' },
    allemand: { nom: 'Allemand', natif: 'Deutsch', lang: 'de', c: '#e8b931', cb: '#e8b931', ci: '#14120a' }
  };
  var TOUTES = ['anglais', 'espagnol', 'allemand'];
  var ML = window.ECGMesLangues;
  var racine = document.getElementById('la-racine');
  var donnees = {}, MAXP = 5;

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function txt(el) { return el ? el.textContent.replace(/\s+/g, ' ').trim() : ''; }
  function abs(rel, base) { try { return new URL(rel, base).href; } catch (e) { return rel; } }
  function nn(n) { n = parseInt(n, 10); return isNaN(n) ? '' : (n < 10 ? '0' : '') + n; }

  /* ─── Reprendre : localStorage + compte ─── */
  function lireLocal() { try { return JSON.parse(localStorage.getItem(CLE) || '{}') || {}; } catch (e) { return {}; } }
  function reprises() {
    var loc = lireLocal(), S = window.ECGFlashSync, D = S && S.charger && S.charger(), cpt = (D && D.prefs && D.prefs.reprendre) || {};
    var out = {}, change = false;
    Object.keys(loc).concat(Object.keys(cpt)).forEach(function (k) {
      var a = loc[k], b = cpt[k], r = (a && (!b || (a.d || 0) > (b.d || 0))) ? a : b;
      out[k] = r;
      if (r === a && a && (!b || b.d !== a.d)) change = true;
    });
    if (change && S && S.enregistrer) {
      D = D || S.neuf(); D.prefs = D.prefs || {}; D.prefs.reprendre = Object.assign({}, D.prefs.reprendre || {});
      Object.keys(out).forEach(function (k) { D.prefs.reprendre[k] = out[k]; });
      S.enregistrer(D);
    }
    return out;
  }

  /* ─── Lecture de l'index d'une langue ─── */
  function charger(l) {
    var url = abs(l + '/index.html', location.href);
    return fetch(url, { cache: 'no-cache' }).then(function (r) { return r.ok ? r.text() : ''; }).then(function (h) {
      var d = new DOMParser().parseFromString(h, 'text/html'), o = { url: url };
      if (ANNEE === 1) {
        o.lecons = [].map.call(d.querySelectorAll('a.chapter-item'), function (a) {
          var href = a.getAttribute('href') || '', m = href.match(/lecon(\d+)/);
          return { n: m ? +m[1] : 0, t: txt(a.querySelector('.ci-nom')) || txt(a), u: abs(href, url) };
        }).filter(function (x) { return x.n; });
        var j = d.querySelector('a.ci-jour:not(#ci-theme)');
        if (j) {
          var bg = j.querySelector('.ci-jour-img'), m2 = bg && (bg.getAttribute('style') || '').match(/url\(['"]?([^'")]+)/);
          o.jour = { u: abs(j.getAttribute('href'), url), img: m2 ? abs(m2[1], url) : '', titre: txt(j.querySelector('.ci-jour-titre')),
            tag: txt(j.querySelector('.ci-jour-tag')), sous: txt(j.querySelector('.ci-jour-sous')) };
        }
        return o;
      }
      var suj = [].slice.call(d.querySelectorAll('a.cx-sujet')), s = null;
      if (UNE[l]) s = suj.filter(function (a) { return a.getAttribute('href') === UNE[l]; })[0];
      /* La carte montre la photo et le titre d'un grand sujet (de préférence déjà écrit) et mène à la liste des grands sujets. */
      s = s || suj.filter(function (a) { return !a.hasAttribute('data-avenir'); })[0] || suj[0];
      if (s) {
        var im = s.querySelector('img');
        o.sujet = { u: url + '#sujets', img: im ? abs(im.getAttribute('src'), url) : '', titre: txt(s.querySelector('h3')) };
      }
      o.pays = [].map.call(d.querySelectorAll('a.cx-tuile'), function (a) {
        var dr = a.querySelector('.drap');
        return { u: abs(a.getAttribute('href'), url), nom: txt(a.querySelector('h2')), nb: txt(a.querySelector('.nb')), drap: dr ? dr.innerHTML : '' };
      });
      if (!o.pays.length) return o;
      /* Première fiche du premier pays, pour « Commencer ici » */
      return fetch(o.pays[0].u, { cache: 'no-cache' }).then(function (r) { return r.ok ? r.text() : ''; }).then(function (h2) {
        var d2 = new DOMParser().parseFromString(h2, 'text/html'), cs = [].slice.call(d2.querySelectorAll('a.cx-carte')), c = cs.filter(function (x) { return /^0*1$/.test(txt(x.querySelector('.pill'))); })[0] || cs.filter(function (x) { return /^\d+$/.test(txt(x.querySelector('.pill'))); })[0] || cs[0];
        if (c) o.premiere = { u: abs(c.getAttribute('href'), o.pays[0].u), n: txt(c.querySelector('.pill')), t: txt(c.querySelector('h3')), p: o.pays[0].nom };
        return o;
      }).catch(function () { return o; });
    }).catch(function () { return { url: url }; });
  }

  /* ─── Dessin ─── */
  function carte(l, o, rep) {
    var I = INFO[l], h = '', haut, rp, liste, outils;
    if (ANNEE === 1) {
      var ls = o.lecons || [], j = o.jour || {}, r = rep && rep.n ? rep : null, cur = null;
      if (r) cur = ls.filter(function (x) { return x.n === r.n; })[0] || { n: r.n, t: r.t, u: abs(r.u, location.href) };
      var deb = cur || ls[0], suite = ls.filter(function (x) { return deb && x.n > deb.n; }).slice(0, 3);
      haut = { u: j.u || o.url, img: j.img, tag: j.tag ? j.tag.replace(/\s*·\s*(Jour|n°)\s*\d+/, '') + (j.sous ? ' · ' + j.sous.split(' · ')[0] : '') : 'Le dernier texte',
        titre: j.titre || '', badge: ls.length ? ls.length + ' leçons' : '', lang: I.lang };
      rp = deb ? { u: deb.u, n: nn(deb.n), k: cur ? 'Reprendre ma leçon' : 'Pour commencer', t: deb.t, b: cur ? 'Reprendre' : 'Commencer' } : null;
      liste = '<div class="la-tete"><span>Ensuite</span><a href="' + esc(o.url) + '">Les ' + ls.length + ' leçons →</a></div>' +
        suite.map(function (x) { return '<a class="la-ligne" href="' + esc(x.u) + '"><span class="la-n">' + nn(x.n) + '</span><span>' + esc(x.t) + '</span></a>'; }).join('');
      outils = [[R + 'flashcards/themes.html#' + l, 'Le thème du jour', '5 phrases de presse, notées sur 20'],
                [R + 'flashcards/index.html#' + l, 'Mes flashcards', 'Le vocabulaire de mes textes']];
    } else {
      var s = o.sujet || {}, p = o.pays || [], r2 = rep && rep.u ? rep : null;
      haut = { u: s.u || o.url, img: s.img, tag: 'Grand sujet de l’année', titre: s.titre || '', badge: 'Civilisation', lang: '' };
      if (r2) {
        /* Nom du pays en français, d'après le dossier de la fiche (la page de la fiche est bilingue) */
        var dos = (r2.u.match(/\/([^\/]+)\/[^\/]+$/) || [])[1], pp = p.filter(function (x) { return dos && x.u.indexOf('/' + dos + '/index.html') !== -1; })[0];
        var pn = pp ? pp.nom : r2.p;
        rp = { u: abs(r2.u, location.href), n: nn(r2.n), k: 'Reprendre ma fiche' + (pn ? ' · ' + pn : ''), t: r2.t, b: 'Reprendre' };
      }
      else if (o.premiere) rp = { u: o.premiere.u, n: nn(o.premiere.n), k: 'Commencer ici · ' + o.premiere.p + ' · gratuite', t: o.premiere.t, b: 'Commencer' };
      var max = MAXP, vus = p.length > max ? p.slice(0, max - 1) : p;
      liste = '<div class="la-tete"><span>Les fiches par pays</span><a href="' + esc(o.url) + '">' + (p.length > 1 ? 'Les ' + p.length + ' pays' : 'Toutes les fiches') + ' →</a></div>' +
        '<div class="la-pays" style="--n:' + Math.min(p.length, max) + '">' + vus.map(function (x) {
          return '<a class="la-tuile" href="' + esc(x.u) + '"><span class="la-drap" aria-hidden="true">' + x.drap + '</span><span class="la-voile"></span>' +
            '<span class="la-tt"><b>' + esc(x.nom) + '</b><small>' + esc(x.nb) + ' fiches</small></span></a>';
        }).join('') + (p.length > max ? '<a class="la-tuile la-plus" href="' + esc(o.url) + '"><b>+' + (p.length - max + 1) + '</b><small>autres pays</small></a>' : '') + '</div>';
      outils = [[o.url + '#sujets', 'Les grands sujets de l’année', 'L’actualité à connaître pour le concours'],
                [R + 'flashcards/index.html', 'Mes flashcards', 'Les mots gardés dans mes fiches']];
    }
    h += '<section class="la-carte" style="--c:' + I.c + ';--cb:' + I.cb + ';--ci:' + I.ci + '">';
    h += '<a class="la-photo" href="' + esc(haut.u) + '">' + (haut.img ? '<img src="' + esc(haut.img) + '" alt="" loading="lazy">' : '') + '<span class="la-voile"></span>' +
      '<span class="la-nom"><span><b>' + I.nom + '</b> <i lang="' + I.lang + '">' + I.natif + '</i></span>' + (haut.badge ? '<small>' + esc(haut.badge) + '</small>' : '') + '</span>' +
      '<span class="la-une"><small>' + esc(haut.tag) + '</small><b' + (haut.lang ? ' lang="' + haut.lang + '"' : '') + '>' + esc(haut.titre) + '</b></span></a>';
    h += '<div class="la-corps">';
    if (rp) h += '<a class="la-reprise" href="' + esc(rp.u) + '"><span class="la-gros">' + esc(rp.n) + '</span><span class="la-rt"><small>' + esc(rp.k) + '</small><b>' + esc(rp.t) + '</b></span><span class="la-btn">' + rp.b + ' →</span></a>';
    h += '<div class="la-liste">' + liste + '</div>';
    h += '<div class="la-outils">' + outils.map(function (x) { return '<a href="' + esc(x[0]) + '"><b>' + x[1] + '</b><span>' + x[2] + '</span></a>'; }).join('') + '</div>';
    return h + '</div></section>';
  }

  function dessiner() {
    var choix = ML && ML.lire ? ML.lire() : null, mes = choix || TOUTES, autres = TOUTES.filter(function (l) { return mes.indexOf(l) === -1; });
    var rep = reprises(), h = '';
    MAXP = (mes.length === 3 && window.innerWidth > 1100) || window.innerWidth <= 640 ? 3 : 5;
    h += '<div class="la-entete"><div><p class="la-sur">' + (ANNEE === 1 ? 'Première année · grammaire' : 'Deuxième année · civilisation') + '</p>' +
      '<h1>' + (choix ? 'Mes langues' : 'Langues') + '</h1></div><div class="la-choix">' + (ML ? ML.panneau() : '') + '</div></div>';
    h += '<div class="la-grille n' + mes.length + '">' + mes.map(function (l) { return carte(l, donnees[l] || {}, rep[ANNEE + '-' + l]); }).join('') + '</div>';
    h += '<div class="la-bas">';
    if (ANNEE === 1) h += '<a class="la-large" href="quotidien/index.html"><span class="la-points">' + mes.map(function (l) { return '<i style="background:' + INFO[l].c + '"></i>'; }).join('') + '</span><span><b>Au quotidien</b><small>Le texte et le thème du jour de mes langues, ma régularité</small></span><span aria-hidden="true">→</span></a>';
    else h += '<a class="la-large" href="' + R + 'actualites/actualites.html"><span class="la-points">' + mes.map(function (l) { return '<i style="background:' + INFO[l].c + '"></i>'; }).join('') + '</span><span><b>L’actualité de mes langues</b><small>Les éditions du site, avec la fiche de chaque article</small></span><span aria-hidden="true">→</span></a>';
    autres.forEach(function (l) {
      var o = donnees[l] || {}, n = ANNEE === 1 ? (o.lecons ? o.lecons.length + ' leçons' : '') : (o.pays ? o.pays.length + ' pays' : '');
      h += '<a class="la-autre" href="' + l + '/index.html" style="--c:' + INFO[l].c + '"><i></i><span><b>' + INFO[l].nom + '</b><small>' + (n ? n + ' · ' : '') + 'voir quand même</small></span><span aria-hidden="true">→</span></a>';
    });
    racine.innerHTML = h + '</div>';
  }

  if (!racine) return;
  if (ML && ML.brancher) ML.brancher(racine, dessiner);
  /* Affichage immédiat, sans attendre la lecture des trois index : les données de la dernière visite (localStorage),
     sinon celles écrites dans la page à la mise en ligne (<script id="la-donnees">, outils/statiques.py). */
  var CACHE = 'ecg-langues-accueil:' + ANNEE;
  function relatives(o) {
    var t = JSON.stringify(o).replace(/"\/(premiere_annee|deuxieme_annee|flashcards|actualites)\//g, function (m, d) { return '"' + location.origin + '/' + d + '/'; });
    return JSON.parse(t);
  }
  try {
    var c = JSON.parse(localStorage.getItem(CACHE) || 'null'), el = document.getElementById('la-donnees');
    if (!c && el) c = relatives(JSON.parse(el.textContent));
    if (c && typeof c === 'object') { donnees = c; dessiner(); }
  } catch (e) { /* cache illisible */ }
  Promise.all(TOUTES.map(function (l) { return charger(l).then(function (o) { donnees[l] = o; }); })).then(function () {
    document.body.classList.add('la-pret');
    try { localStorage.setItem(CACHE, JSON.stringify(donnees)); } catch (e) { /* stockage plein */ }
    window.ECGLanguesDonnees = donnees;
    dessiner();
    var S = window.ECGFlashSync;
    if (S && S.surChangement) S.surChangement(dessiner);
    if (S && S.synchroniser) { try { var pr = S.synchroniser(); if (pr && pr.catch) pr.catch(function () {}); } catch (e) { /* hors ligne */ } }
  });
})();
