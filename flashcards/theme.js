/* Thème du jour (flashcards/theme.html) : 5 phrases de presse en français à traduire, choisies par le propriétaire,
   puis corrigées et notées sur 20 dans le navigateur (theme-correcteur.js). Nouvelle formule (décembre 2026, maquette
   « Thème du jour · version retenue » validée par le propriétaire, CSS themes-2.css) : photo de l'article dans
   l'en-tête (champ image du thème), feuille du texte, une carte par phrase ; corrigé en copie annotée, chaque faute
   soulignée à la couleur de son type et expliquée dans la marge ; « Et maintenant ? » : les mots utiles du texte à
   gauche, les seules fautes de vocabulaire à droite.

   Adresse : theme.html#anglais (le plus récent) ou #anglais/AAAA-MM-JJ.
   Données : themes/liste.js (ECG_THEMES, chargé par la page) et themes/<langue>/<date>.js (chargé ici).
   S'adapte à l'élève à partir de ses flashcards (synchro.js) : un mot dont il a déjà vu la carte est souligné en
   vert, sans aide ; les mots et expressions difficiles ont une traduction cachée, à révéler. Une seule correction par
   thème : réponses et note sont gardées dans D.prefs.themes["<langue>/<date>"], donc
   synchronisés avec le compte ; l'historique et la progression sont dans themes.html (themes-espace.js). Les cartes choisies après la correction vont dans un paquet perso
   « Mes thèmes d'<langue> » (id theme-<langue>) ; celles des fautes reviennent dès le lendemain. */
(function () {
  'use strict';
  var C = window.ECGThemeCorrecteur, SYNC = window.ECGFlashSync;
  var LISTE = window.ECG_THEMES || {};
  var app = document.getElementById('app');
  var LANGUES = {
    anglais: { nom: 'anglais', Nom: 'Anglais', titrePerso: 'Mes thèmes d’anglais', lecons: '../premiere_annee/langues/anglais/', lang: 'en' },
    espagnol: { nom: 'espagnol', Nom: 'Espagnol', titrePerso: 'Mes thèmes d’espagnol', lecons: '../premiere_annee/langues/espagnol/', lang: 'es' },
    allemand: { nom: 'allemand', Nom: 'Allemand', titrePerso: 'Mes thèmes d’allemand', lecons: '../premiere_annee/langues/allemand/', lang: 'de' }
  };
  var TYPES = {
    grammaire: 'Grammaire', 'faux-sens': 'Faux-sens', contresens: 'Contresens', gallicisme: 'Gallicisme',
    barbarisme: 'Barbarisme', oubli: 'Oubli', orthographe: 'Orthographe', ponctuation: 'Ponctuation'
  };

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; });
  }
  /* Typographie française (texte français seulement, jamais l'anglais) */
  function typo(s) {
    return String(s == null ? '' : s).replace(/'/g, '’').replace(/ ([:;!?»%])/g, ' $1').replace(/« /g, '« ')
      .replace(/(\d) (\d{3})/g, '$1 $2');
  }
  function t(s) { return typo(esc(s)); }
  /* Explications du corrigé : HTML écrit par nous (<b>), typographie appliquée hors des balises */
  function h(s) { return String(s || '').split(/(<[^>]+>)/).map(function (x) { return x.charAt(0) === '<' ? x : typo(x); }).join(''); }
  function note(x) { return String(Math.round(x * 100) / 100).replace('.', ','); }
  function pl(n, un, plusieurs) { return n + ' ' + (n > 1 ? (plusieurs || un + 's') : un); }
  function dateCourte(d) { return new Date(d + 'T12:00:00').toLocaleDateString('fr-FR', { day: 'numeric', month: 'long' }); }
  function dateLongue(d) {
    var x = new Date(d + 'T12:00:00');
    return x.toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' }).replace(/^./, function (c) { return c.toUpperCase(); });
  }
  function norme(s) { return String(s || '').trim().toLowerCase(); }
  function sansReperes(s) { return String(s || '').replace(/\(\(|\)\)|\[\[|\]\]/g, ''); }
  function lire(k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } }
  function ecrire(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* stockage bloqué */ } }

  /* ─── Données de l'élève (flashcards) ─── */
  var D = null;
  function donnees() {
    var d = (SYNC && SYNC.charger()) || (SYNC ? SYNC.neuf() : { mes: [], perso: [], srs: {}, prefs: {} });
    if (!d.prefs || typeof d.prefs !== 'object') d.prefs = {};
    if (!d.prefs.themes || typeof d.prefs.themes !== 'object') d.prefs.themes = {};
    if (!Array.isArray(d.mes)) d.mes = [];
    if (!Array.isArray(d.perso)) d.perso = [];
    if (!d.srs || typeof d.srs !== 'object') d.srs = {};
    return d;
  }
  function sauver() { if (SYNC) SYNC.enregistrer(D); }
  function connue(langue, id) { var st = D.srs[langue + '/' + id]; return !!(st && st.s); }
  function persoDe(langue) {
    for (var i = 0; i < D.perso.length; i++) if (D.perso[i].id === 'theme-' + langue) return D.perso[i];
    return null;
  }
  function connecte() { return !!(SYNC && SYNC.etat && SYNC.etat() !== 'non-connecte'); }

  /* ─── Navigation ─── */
  var CHARGES = {};
  function charger(langue, date) {
    var cle = langue + '/' + date;
    if (window.ECG_THEMES_DONNEES && window.ECG_THEMES_DONNEES[cle]) return Promise.resolve(window.ECG_THEMES_DONNEES[cle]);
    if (!CHARGES[cle]) CHARGES[cle] = new Promise(function (ok, ko) {
      var s = document.createElement('script');
      s.src = 'themes/' + langue + '/' + date + '.js?v=' + Math.floor(Date.now() / 60000);
      s.onload = function () { var T = window.ECG_THEMES_DONNEES && window.ECG_THEMES_DONNEES[cle]; if (T) ok(T); else ko(); };
      s.onerror = function () { delete CHARGES[cle]; ko(); };
      document.head.appendChild(s);
    });
    return CHARGES[cle];
  }
  var courant = null;      // { T, langue, cle }
  var reveles = {};        // aides révélées, par thème
  function route() {
    var h0 = decodeURIComponent(location.hash.replace(/^#/, '')), p = h0.split('/');
    var langue = LANGUES[p[0]] ? p[0] : 'anglais';
    app.className = 't2 t2-th l-' + langue;
    var liste = LISTE[langue] || [];
    var date = p[1] || (liste[0] && liste[0].date);
    D = donnees();
    if (!date) { app.innerHTML = '<p class="t2-vide">' + t('Pas encore de thème pour cette langue.') + '</p>'; return; }
    app.innerHTML = '<p class="fc-vide">Chargement du thème…</p>';
    charger(langue, date).then(function (T) {
      courant = { T: T, langue: langue, date: date, cle: langue + '/' + date };
      rendre();
    }, function () {
      app.innerHTML = '<p class="fc-vide">' + t('Ce thème n’a pas pu être chargé. Vérifie ta connexion, puis recharge la page.') + '</p>';
    });
  }
  window.addEventListener('hashchange', function () { route(); window.scrollTo(0, 0); });
  if (SYNC) SYNC.surChangement(function () { if (courant) { D = donnees(); rendre(true); } });

  function fil(nom) {
    var c = document.querySelector('.breadcrumb .current');
    if (c) c.textContent = nom;
  }
  function rendre(garderDefilement) {
    var y = window.scrollY;
    var R = D.prefs.themes[courant.cle];
    if (R && Array.isArray(R.r)) pageCorrige(R); else pageTheme();
    if (garderDefilement) window.scrollTo(0, y);
  }

  /* ─── En-tête (photo de l'article à droite, si le thème en a une) ─── */
  function enTete(T, sur, sous) {
    var I = T.image;
    return '<div class="t2-th-tete' + (I ? '' : ' sans-photo') + '"><header><div class="t2-lab bleu">' + t(sur) + '</div><h1>' + t(T.titre) + '</h1>' +
      (sous ? '<p>' + t(sous) + '</p>' : '') + ligneSource(T) + blocDifficulte(T) + '</header>' +
      (I ? '<figure><img src="../' + esc(I.src) + '" alt="' + t(I.alt || '') + '" loading="eager">' +
        (I.legende || I.credit ? '<figcaption>' + t((I.legende || '') + (I.credit ? ' Photo : ' + I.credit : '')) + '</figcaption>' : '') + '</figure>' : '') + '</div>';
  }
  function separateur(s) { return '<div class="t2-sep"><span>' + t(s) + '</span><i></i></div>'; }
  /* Source des phrases (thème fait à partir d'un article de presse) : titre de l'article en lien */
  function ligneSource(T) {
    var S = T.source;
    if (!S || !S.url) return '';
    return '<p class="t2-source">' + t('Source : ' + S.media + ', ') + '<a href="' + esc(S.url) + '" target="_blank" rel="noopener">' +
      t('« ' + S.titre + ' »') + '</a>' + (S.date ? t(', ' + S.date) : '') + '</p>';
  }

  /* Difficulté du thème sur 5 étoiles (champ `difficulte` : { note: 1 à 5, texte: ce qui rend le thème facile ou dur }) */
  var NIVEAUX = ['', 'Facile', 'Abordable', 'Moyen', 'Difficile', 'Très difficile'];
  function blocDifficulte(T) {
    var D = T.difficulte;
    if (!D || !D.note) return '';
    var n = Math.max(1, Math.min(5, Math.round(D.note))), et = '';
    for (var i = 1; i <= 5; i++) et += '<i class="' + (i <= n ? 'on' : '') + '">★</i>';
    return '<div class="t2-diff" aria-label="' + t('Difficulté : ' + n + ' sur 5') + '"><div class="t2-diff-l"><span class="t2-lab">' +
      t('Difficulté') + '</span><span class="t2-etoiles">' + et + '</span><b>' + t(NIVEAUX[n]) + '</b></div>' +
      (D.texte ? '<p>' + t(D.texte) + '</p>' : '') + '</div>';
  }

  /* ─── Le thème à traduire ─── */
  function texteFr(p, langue) {
    var k = 0;
    return typo(esc(p.fr)).replace(/\(\((.+?)\)\)|\[\[(.+?)\]\]/g, function (x, carte, aide) {
      if (carte != null) {
        var c = (p.cartes || [])[k++];
        return '<span class="' + (c && connue(langue, c.id) ? 't2-connu' : 't2-nouveau') + '">' + carte + '</span>';
      }
      return '<span class="t2-nouveau">' + aide + '</span>';
    });
  }
  function aidesDe(p, langue) {
    var l = (p.aides || []).map(function (x) { return { fr: x.fr, en: x.en }; });
    (p.cartes || []).forEach(function (c) { if (!connue(langue, c.id)) l.push({ fr: c.fr, en: c.en }); });
    return l;
  }
  /* Nombre de phrases choisi par l'élève (1 à 5, gardé dans ses réglages : D.prefs.themeNb, synchronisé) */
  function nbChoisi() {
    var n = +D.prefs.themeNb || courant.T.phrases.length;
    return Math.max(1, Math.min(courant.T.phrases.length, n));
  }
  function nbDe(R) { return Math.max(1, Math.min(courant.T.phrases.length, +R.nb || R.r.length || courant.T.phrases.length)); }
  function minutes(nb) { return nb * 3; }
  function aide(a, id, rev, L) {
    return rev[id] ? '<span class="t2-aide vue">' + t(a.fr) + ' <b lang="' + L.lang + '">' + esc(a.en) + '</b></span>'
      : '<button type="button" class="t2-aide" data-a="reveler" data-id="' + id + '">' + t(a.fr) + ' · <span>voir en ' + L.nom + '</span></button>';
  }
  function compteEcrites() {
    var z = app.querySelectorAll('.t2-ph textarea'), n = 0;
    z.forEach(function (x) { var e = !!x.value.trim(); if (e) n++; x.closest('.t2-ph').classList.toggle('ecrite', e); });
    var s = document.getElementById('t2-ecrites');
    if (s) s.textContent = typo((n > 1 ? n + ' phrases écrites' : n + ' phrase écrite') + ' sur ' + z.length + ' · tu peux corriger quand tu veux');
  }
  function pageTheme() {
    var T = courant.T, L = LANGUES[courant.langue], brouillon = lire('ecg-theme-brouillon:' + courant.cle) || [];
    var nb = nbChoisi(), choix = '';
    for (var c = 1; c <= T.phrases.length; c++) choix += '<button type="button" data-a="nb" data-v="' + c + '" class="' + (c === nb ? 'actif' : '') + '" aria-pressed="' + (c === nb) + '">' + c + '</button>';
    var rev = reveles[courant.cle] = reveles[courant.cle] || {};
    var aConnus = false, aNouveaux = false;
    T.phrases.forEach(function (p) {
      (p.cartes || []).forEach(function (c) { if (connue(courant.langue, c.id)) aConnus = true; else aNouveaux = true; });
      if ((p.aides || []).length) aNouveaux = true;
    });
    fil('Thème du ' + dateCourte(T.date));
    document.title = 'ECG Prépa — Thème : ' + sansReperes(T.titre);
    var sur = 'Thème du jour · ' + L.Nom + ' · ' + dateLongue(T.date) + ' · ' + (nb > 1 ? nb + ' phrases' : '1 phrase') + ' · ' + minutes(nb) + ' min';
    var sous = (nb > 1 ? nb + ' phrases' : 'Une phrase') + (T.source ? ' de presse' : '') + ' à traduire, ' + (nb > 1 ? 'corrigées et notées' : 'corrigée et notée') + ' sur 20.';
    var S = T.source;
    var html = enTete(T, sur, sous) + separateur('1 · Pendant le thème') +
      '<div class="t2-nb-ligne"><div class="t2-nb"><span>' + t('Combien de phrases aujourd\'hui ?') + '</span><div class="choix" role="group" aria-label="Nombre de phrases à traduire">' + choix + '</div></div>' +
      '<small>' + t('La note reste sur 20, quel que soit le nombre de phrases.') + '</small></div>' +
      '<section class="t2-feuille" aria-label="Le texte"><div class="t2-lab">' + t('Le texte' + (S ? ' · ' + S.media + (S.date ? ', ' + S.date : '') : '')) + '</div>' +
      '<p>' + T.phrases.map(function (p, i) { return '<span' + (i < nb ? '' : ' class="hors"') + '><b class="n">' + (i + 1) + '</b>' + texteFr(p, courant.langue) + '</span>'; }).join(' ') + '</p>' +
      (nb < T.phrases.length ? '<small>' + t('Les phrases en gris complètent l\'article : tu ne les traduis pas aujourd\'hui.') + '</small>' : '') + '</section>' +
      '<div class="t2-legende">' + (aConnus ? '<span><span class="t2-connu">' + t('souligné en vert') + '</span>' + t(' : un mot de tes flashcards') + '</span>' : '') +
      (aNouveaux ? '<span><span class="t2-nouveau">' + t('en pointillés') + '</span>' + t(' : un mot ou une expression difficile, sa traduction se découvre') + '</span>' : '') + '</div>' +
      '<h2 class="t2-h2">Ta traduction</h2>' +
      T.phrases.slice(0, nb).map(function (p, i) {
        var aides = aidesDe(p, courant.langue), pts = p.morceaux.reduce(function (s, m) { return s + m.pts; }, 0);
        return '<div class="t2-ph' + ((brouillon[i] || '').trim() ? ' ecrite' : '') + '"><div class="t2-ph-g"><div class="t2-ph-n"><b aria-hidden="true">' + (i + 1) + '</b>' + t('Phrase ' + (i + 1) + ' · ' + note(pts) + ' points') + '</div>' +
          '<p class="t2-ph-fr">' + texteFr(p, courant.langue) + '</p>' +
          (aides.length ? '<div class="t2-aides">' + aides.map(function (a, k) { return aide(a, i + '-' + k, rev, L); }).join('') + '</div>' : '') + '</div>' +
          '<label for="th-r' + i + '">' + t('Ta traduction') + '<textarea id="th-r' + i + '" data-i="' + i + '" rows="4" lang="' + L.lang + '" spellcheck="false" autocomplete="off" autocapitalize="sentences" placeholder="Écris ta traduction…">' + esc(brouillon[i] || '') + '</textarea>' + touches(courant.langue) + '</label></div>';
      }).join('') +
      '<div class="t2-envoi"><span id="t2-ecrites"></span><button type="button" class="t2-btn" data-a="corriger">Corriger mon thème</button></div>' +
      '<p class="t2-vide" style="font-size:13px;margin-top:-10px">' + t('Une seule correction : relis-toi avant. Ta note est gardée ' + (connecte() ? 'dans ton compte.' : 'dans ce navigateur.')) + '</p>' +
      precedents();
    app.innerHTML = html;
    compteEcrites();
    /* Touches des lettres propres à la langue : le caractère s'écrit là où est le curseur, sans quitter la case */
    app.querySelectorAll('.t2-touches button').forEach(function (b) {
      b.addEventListener('mousedown', function (e) { e.preventDefault(); });
      b.addEventListener('click', function (e) {
        e.preventDefault();
        var z = b.closest('.t2-ph').querySelector('textarea');
        var d = z.selectionStart != null ? z.selectionStart : z.value.length, f = z.selectionEnd != null ? z.selectionEnd : d;
        z.focus();
        z.setRangeText(b.getAttribute('data-car'), d, f, 'end');
        z.dispatchEvent(new Event('input', { bubbles: true }));
      });
    });
    app.querySelectorAll('textarea').forEach(function (z) {
      z.addEventListener('input', function () {
        var b = lire('ecg-theme-brouillon:' + courant.cle) || [];
        b[+z.getAttribute('data-i')] = z.value;
        ecrire('ecg-theme-brouillon:' + courant.cle, b);
        compteEcrites();
      });
    });
  }

  /* Lettres et signes qu'un clavier français n'a pas : une rangée de touches sous chaque case (allemand). Une lettre tapée
     sans tréma est une faute d'orthographe (theme-correcteur.js, tremas). */
  var TOUCHES = { allemand: ['ä', 'ö', 'ü', 'ß', 'Ä', 'Ö', 'Ü', '„', '“'] };
  function touches(langue) {
    var l = TOUCHES[langue];
    if (!l) return '';
    return '<span class="t2-touches" role="group" aria-label="' + t('Lettres allemandes') + '">' +
      l.map(function (c) { return '<button type="button" data-car="' + esc(c) + '" aria-label="' + t('Écrire ' + c) + '">' + esc(c) + '</button>'; }).join('') + '</span>';
  }

  /* ─── Correction ─── */
  /* Un passage qui ne correspond à aucune bonne tournure prévue est faux (choix du propriétaire : les tournures justes
     sont toutes prévues dans le corrigé) : 0 point, avec la traduction attendue. */
  function resultats(R) {
    var T = courant.T;
    return T.phrases.slice(0, nbDe(R)).map(function (p, i) { return C.corrigerPhrase(p, R.r[i] || ''); });
  }
  function corriger() {
    var T = courant.T, r = [], nb = nbChoisi();
    T.phrases.slice(0, nb).forEach(function (p, i) { var z = document.getElementById('th-r' + i); r.push(z ? z.value.trim() : ''); });
    var vides = r.filter(function (x) { return !x; }).length;
    if (vides === r.length) { var z0 = document.getElementById('th-r0'); if (z0) z0.focus(); return; }
    if (vides && !window.confirm(typo((vides > 1 ? vides + ' phrases ne sont pas traduites' : 'Une phrase n’est pas traduite') + ' : elles compteront zéro. Corriger quand même ?'))) return;
    var R = { r: r, nb: nb, t: Date.now() };
    R.n = total(resultats(R));
    D.prefs.themes[courant.cle] = R;
    sauver();
    try { localStorage.removeItem('ecg-theme-brouillon:' + courant.cle); } catch (e) { /* rien */ }
    rendre();
    window.scrollTo(0, 0);
  }
  /* Note sur 20, quel que soit le nombre de phrases traduites */
  function total(res) {
    var pts = res.reduce(function (s, r) { return s + r.pts; }, 0), sur = res.reduce(function (s, r) { return s + r.total; }, 0) || 1;
    return C.arrondi(pts / sur * 20);
  }

  /* La traduction de l'élève, chaque faute soulignée à la couleur de son type et numérotée comme dans la marge.
     zones : { passage, c (type, ou « bien » pour une carte remployée), n (numéro, facultatif) } */
  function surligner(brut, zones, p) {
    var mots = String(brut || '').split(/(\s+)/), zoneDe = {};
    zones.forEach(function (z, k) {
      var r = C.situer(brut, z.passage);
      if (!r) return;
      for (var a = r[0]; a <= r[1]; a++) if (zoneDe[a] == null || zones[zoneDe[a]].c === 'bien') zoneDe[a] = k;
    });
    /* Passage faux : les mots qui n'ont rien à faire là sont entourés, le mot en trop est entouré et barré */
    function marque(z, m) {
      if (!z.lex) return esc(m);
      var toks = C.normaliser(m).split(' ').filter(Boolean);
      if (!toks.length) return esc(m);
      if (z.trop && toks.join(' ') === z.trop) return '<span class="trop">' + esc(m) + '</span>';
      var etranger = toks.some(function (x) { return !z.lex[x]; });
      return etranger ? '<span class="entoure">' + esc(m) + '</span>' : esc(m);
    }
    /* Mots oubliés : un signe d'insertion et le mot, à l'endroit où il manque (après le mot d'indice « apres » ; -1 = au début) */
    var ajouts = {};
    zones.forEach(function (z) {
      (z.oublis || []).forEach(function (o) {
        var i = -1;
        if (o.apres) { var r = C.situer(brut, o.apres); if (!r) return; i = r[1]; }
        (ajouts[i] = ajouts[i] || []).push('<span class="oubli c-' + esc(z.c) + '" title="Mot oublié">' + esc(p && C.affiche ? C.affiche(p, o.mots) : o.mots) + '</span>');
      });
    });
    var out = (ajouts[-1] || []).join(' ') + ((ajouts[-1] || []).length ? ' ' : ''), ouvert = null, k = 0;
    function fermer() {
      if (ouvert == null) return;
      var z = zones[ouvert], espace = /\u0001$/.test(out);
      if (espace) out = out.slice(0, -1);
      out += '</mark>' + (z.n ? '<sup>' + z.n + '</sup>' : '') + '</span>' + (espace ? ' ' : '');
      ouvert = null;
    }
    mots.forEach(function (m) {
      if (!m) return;
      if (/^\s+$/.test(m)) { if (ouvert == null) out += ' '; else out += '\u0001'; return; }
      var z = zoneDe[k++];
      if (z !== ouvert) {
        fermer();
        if (z != null) { var c = zones[z].c; out += '<span class="c-' + esc(c) + '"><mark' + (c === 'bien' ? ' class="bien"' : '') + '>'; ouvert = z; }
      }
      out += z != null ? marque(zones[z], m) : esc(m);
      if (ajouts[k - 1]) out += ' ' + ajouts[k - 1].join(' ');
    });
    fermer();
    return out.replace(/\u0001/g, ' ');
  }
  function lienLecon(L, l) {
    if (!l) return '';
    return '<a href="' + esc(L.lecons + 'lecon' + l.n + '.html' + (l.ancre ? '#' + l.ancre : '')) + '">' + t('Leçon ' + l.n + ' · ' + l.titre) + ' →</a>';
  }
  /* Les mots mêmes de l'élève qui ont déclenché la faute (sinon la forme fautive prévue) */
  function motsEleve(brut, passage, f) {
    var r = passage != null ? C.situer(brut, passage) : null;
    if (!r) return f.faux;
    var mots = String(brut || '').split(/\s+/).filter(Boolean).slice(r[0], r[1] + 1).join(' ');
    return mots.replace(/^[«"“(]+|[,;:.!?»"”)]+$/g, '') || f.faux;
  }
  function noteMarge(L, n, type, nom, pts, corr, regle, pourquoi, lien) {
    return '<div class="t2-note c-' + esc(type) + '"><div class="t2-note-t"><b>' + n + '</b><strong>' + t(nom) + '</strong><span>' + t('−' + note(pts)) + '</span></div>' +
      '<div class="t2-note-c">' + corr + '</div>' + (regle ? '<p>' + regle + '</p>' : '') +
      (pourquoi ? '<details><summary>Pourquoi ?</summary>' + pourquoi + '</details>' : '') + (lien || '') + '</div>';
  }
  /* Où sont passés les points : nombre de fautes et points perdus par type */
  function parTypes(res) {
    var T = courant.T, ty = {};
    function aj(c, pts) { var x = ty[c] = ty[c] || { n: 0, pts: 0 }; x.n++; x.pts += pts; }
    res.forEach(function (r, i) {
      var p = T.phrases[i];
      r.morceaux.forEach(function (m, k) {
        if (m.etat === 'inconnu') aj('faux', p.morceaux[k].pts);
        if (m.etat === 'faute') {
          var perdu = p.morceaux[k].pts - m.pts, tot = m.fautes.reduce(function (a, f) { return a + f.pts; }, 0) || 1;
          m.fautes.forEach(function (f) { aj(f.type, perdu * f.pts / tot); });
        }
      });
      r.ortho.forEach(function () { aj('orthographe', C.FRAPPE); });
      (r.ponct || []).forEach(function () { aj('ponctuation', C.FRAPPE); });
    });
    return ty;
  }
  var NOMS = { faux: 'Passage faux', orthographe: 'Orthographe', ponctuation: 'Ponctuation' };
  function nomType(c) { return NOMS[c] || TYPES[c] || c; }
  function pageCorrige(R) {
    var T = courant.T, L = LANGUES[courant.langue], res = resultats(R), n = total(res);
    if (R.n !== n) { R.n = n; sauver(); }
    fil('Thème du ' + dateCourte(T.date) + ' · Corrigé');
    document.title = 'ECG Prépa — Corrigé : ' + sansReperes(T.titre);
    var ty = parTypes(res), ramene = 20 / (res.reduce(function (s, r) { return s + r.total; }, 0) || 20);
    var ordre = Object.keys(ty).sort(function (a, b) { return ty[b].pts - ty[a].pts; });
    var nFautes = ordre.reduce(function (a, c) { return a + ty[c].n; }, 0), vides = res.filter(function (r) { return r.vide; }).length;
    var phrase = n >= 17 ? 'Excellent thème.' : n >= 14 ? 'Très bon thème.' : n >= 11 ? 'Bon thème.' : n >= 8 ? 'Thème correct, avec des points à reprendre.' : 'Thème difficile : reprends les explications une à une, elles sont faites pour ça.';
    if (nFautes) phrase += ' Tu perds ' + note(C.arrondi((20 - n))) + ' point' + (20 - n > 1 ? 's' : '') + ' sur ' + pl(nFautes, 'faute') + (vides ? ' et ' + pl(vides, 'phrase non traduite', 'phrases non traduites') : '') +
      ', surtout ' + ({ grammaire: 'en grammaire', faux: 'sur des passages mal traduits', orthographe: 'en orthographe', ponctuation: 'en ponctuation', 'faux-sens': 'en faux-sens', contresens: 'en contresens', gallicisme: 'en gallicismes', barbarisme: 'en barbarismes', oubli: 'en oublis' }[ordre[0]] || '') + '.';
    else if (vides) phrase += ' Tu perds ' + note(C.arrondi(20 - n)) + ' points sur ' + pl(vides, 'phrase non traduite', 'phrases non traduites') + '.';
    else phrase += ' Aucune faute : rien à reprendre.';
    var legende = ordre.map(function (c) {
      return '<span class="c-' + esc(c) + '"><i style="background:var(--c)"></i><b style="color:var(--c)">' + t(nomType(c)) + '</b>' + t(ty[c].n + ' · −' + note(C.arrondi(ty[c].pts * ramene))) + '</span>';
    }).join('');
    var num = 0;
    var rangs = res.map(function (r, i) { var o = rang(T.phrases[i], r, i, R, L, num); num = o.num; return o.html; }).join('');
    var html = enTete(T, 'Thème du jour · Corrigé · ' + dateLongue(T.date) + ' · ' + (res.length > 1 ? res.length + ' phrases' : '1 phrase'), '') +
      separateur('Le corrigé : ta copie annotée') +
      '<section class="t2-copie" aria-label="Ta copie corrigée"><div class="t2-copie-haut"><div><div class="t2-lab">' + t('Ta copie, corrigée') + '</div><p>' + t(phrase) + '</p>' +
      (legende ? '<div class="t2-types">' + legende + '</div>' : '') + '</div>' +
      '<div class="t2-tampon" role="img" aria-label="' + t('Note : ' + note(n) + ' sur 20') + '"><b>' + note(n) + '</b><span>/ 20</span></div></div>' +
      '<div class="t2-cols"><span></span><div class="t2-lab">Ta traduction</div><div class="t2-lab">' + t('Dans la marge, le correcteur') + '</div></div>' + rangs + '</section>' +
      apres(res, L) + precedents();
    app.innerHTML = html;
  }
  /* Passage non reconnu : seul le mot en trop est nommé ; le reste se lit sur la copie (passage souligné, mots entourés) */
  function manquants(p, k, brut, L) {
    var trop = C.motEnTrop(p, k, brut), oub = C.oublis(p, k, brut);
    if (!trop && oub.length) return t(oub.length > 1 || / /.test(oub[0].mots) ? 'Mots oubliés : ' : 'Mot oublié : ') +
      oub.map(function (o) { return '<b lang="' + L.lang + '">' + esc(C.affiche ? C.affiche(p, o.mots) : o.mots) + '</b>'; }).join(', ') + t(', ajouté en rouge dans ta copie.');
    return trop ? t('Mot en trop : ') + '<b lang="' + L.lang + '">' + esc(C.affiche ? C.affiche(p, trop, brut) : trop) + '</b>' + t(', barré dans ta copie. Sans lui, ton passage serait juste.') : '';
  }
  function rang(p, r, i, R, L, num) {
    var brut = R.r[i] || '', zones = [], notes = [];
    r.morceaux.forEach(function (m, k) {
      var mc = p.morceaux[k];
      if (m.etat === 'faute') {
        m.fautes.forEach(function (f, j) {
        num++;
        zones.push({ passage: m.passages[j], c: f.type, n: num });
        notes.push(noteMarge(L, num, f.type, nomType(f.type), f.pts,
          '<s lang="' + L.lang + '">' + esc(motsEleve(brut, m.passages[j], f)) + '</s> → <em lang="' + L.lang + '">' + esc(f.juste) + '</em>',
          h(f.regle),
          '<p>' + h(f.pourquoi) + '</p>' + (f.ex ? '<p><span class="ex" lang="' + L.lang + '">' + esc(f.ex) + '</span> (' + t(f.exfr) + ')</p>' : ''),
          lienLecon(L, f.lecon)));
        });
      } else if (m.etat === 'inconnu' && !r.vide) {
        num++;
        var zp = C.zonePassage(p, k, brut), lex = C.lexiqueMorceau(mc), trop = C.motEnTrop(p, k, brut), der = zones[zones.length - 1];
        /* deux passages faux voisins sans passage reconnu entre eux partagent la même zone : un seul soulignement, deux numéros */
        var oub = C.oublis(p, k, brut);
        if (der && der.c === 'faux' && der.passage === zp) {
          der.oublis = (der.oublis || []).concat(oub);
          der.n += ', ' + num;
          Object.keys(lex).forEach(function (x) { der.lex[x] = 1; });
          der.trop = der.trop || trop;
        } else if (zp) zones.push({ passage: zp, c: 'faux', n: String(num), lex: lex, trop: trop, oublis: oub });
        notes.push(noteMarge(L, num, 'faux', nomType('faux'), mc.pts,
          t('« ' + mc.fr + ' »') + ' → <em lang="' + L.lang + '">' + esc(mc.en) + '</em>', manquants(p, k, brut, L),
          mc.pourquoi ? '<p>' + h(mc.pourquoi) + '</p>' : '', ''));
      }
    });
    r.ortho.forEach(function (o) {
      num++;
      zones.push({ passage: o.passage || o.juste, c: 'orthographe', n: num });
      notes.push(noteMarge(L, num, 'orthographe', nomType('orthographe'), C.FRAPPE,
        '<s lang="' + L.lang + '">' + esc(o.affFaux || o.faux) + '</s> → <em lang="' + L.lang + '">' + esc(o.affJuste || o.juste) + '</em>',
        t(o.regle || (o.accent ? 'Accent oublié ou mal placé : en espagnol, il fait partie du mot et peut en changer le sens (provoco, « je provoque » ; provocó, « il a provoqué »).'
          : 'Une lettre de trop, de moins ou inversée : le correcteur d’un concours la compte comme une faute d’orthographe.')), '', ''));
    });
    (r.ponct || []).forEach(function (o) {
      num++;
      if (o.passage) zones.push({ passage: o.passage, c: 'ponctuation', n: num });
      notes.push(noteMarge(L, num, 'ponctuation', nomType('ponctuation'), C.FRAPPE,
        '<s lang="' + L.lang + '">' + esc(o.faux) + '</s> → <em lang="' + L.lang + '">' + esc(o.juste) + '</em>', t(o.regle), '', ''));
    });
    (r.passagesCartes || []).forEach(function (x, k) {
      if (!connue(courant.langue, r.cartes[k])) return;
      zones.push({ passage: x, c: 'bien' });
      var c = (p.cartes || []).filter(function (y) { return y.id === r.cartes[k]; })[0];
      if (c) notes.push('<div class="t2-note bienvu"><span><strong>Bien vu</strong> · <b lang="' + L.lang + '">' + esc(c.en) + '</b>' + t(' : la carte de tes flashcards est bien remployée.') + '</span></div>');
    });
    var parfait = !r.vide && r.pts === r.total && !r.ortho.length && !(r.ponct || []).length;
    if (r.vide) notes.unshift('<div class="t2-note c-faux"><div class="t2-note-t"><strong>' + t('Pas traduite') + '</strong><span>' + t('−' + note(r.total)) + '</span></div></div>');
    else if (parfait) notes.unshift('<div class="t2-note ok">' + t('Parfait, rien à reprendre.') + '</div>');
    return {
      num: num,
      html: '<div class="t2-rang"><div class="t2-score"><b' + (parfait ? ' class="plein"' : '') + '>' + note(r.pts) + '</b><span>' + t('/ ' + note(r.total)) + '</span></div>' +
        '<div class="t2-rang-txt"><small>' + (i + 1) + ' · ' + t(sansReperes(p.fr)) + '</small>' +
        (r.vide ? '<p class="t2-eleve vide">' + t('Pas traduite.') + '</p>' : '<p class="t2-eleve" lang="' + L.lang + '">' + surligner(brut, zones, p) + '</p>') +
        '<details class="t2-prop"' + (i === 0 ? ' open' : '') + '><summary>La proposition</summary><p lang="' + L.lang + '">' + esc(p.proposition) + '</p>' +
        ((p.autres || []).length ? p.autres.map(function (a) { return '<p class="aussi">' + t('Aussi juste : ') + '<span lang="' + L.lang + '">' + esc(a) + '</span></p>'; }).join('') : '') + '</details></div>' +
        '<div class="t2-marge">' + notes.join('') + '</div></div>'
    };
  }

  /* ─── Et maintenant : à gauche les mots utiles du texte, à droite seulement les fautes de vocabulaire
     (choix du propriétaire, décembre 2026 : pas de grammaire ni de conjugaison, elles restent expliquées dans la copie) ─── */
  var VOCAB = { 'faux-sens': 1, contresens: 1, gallicisme: 1, barbarisme: 1 };
  function candidats(res) {
    var T = courant.T, q = persoDe(courant.langue), deja = {}, vus = {}, mots = [], fautes = [];
    (q ? q.cartes : []).forEach(function (c) { deja[norme(c.v)] = 1; });
    res.forEach(function (r) {
      r.morceaux.forEach(function (m) {
        m.fautes.forEach(function (f) {
          if (!f.carte || !VOCAB[f.type]) return;
          var k = norme(f.carte.en);
          if (!vus[k]) { vus[k] = 1; fautes.push({ r: f.carte.fr, v: f.carte.en, x: f.ex || '', faute: true, type: f.type, f: f, deja: !!deja[k] }); }
        });
      });
    });
    T.phrases.slice(0, res.length).forEach(function (p) {
      (p.cartes || []).forEach(function (c) {
        var k = norme(c.en);
        if (!vus[k]) { vus[k] = 1; mots.push({ r: c.fr, v: c.en, x: '', faute: false, carte: connue(courant.langue, c.id), deja: !!deja[k] }); }
      });
      (p.aides || []).forEach(function (a) {
        var k = norme(a.en);
        if (!vus[k]) { vus[k] = 1; mots.push({ r: a.fr, v: a.en, x: '', faute: false, deja: !!deja[k] }); }
      });
    });
    return { mots: mots, fautes: fautes };
  }
  var choix = {};
  function apres(res, L) {
    var R = D.prefs.themes[courant.cle], c = candidats(res), lien = 'index.html#paquet/' + courant.langue;
    if (R.aj) {
      return '<section class="t2-carte t2-apres" aria-label="Et maintenant"><h2>Et maintenant&nbsp;?</h2><p>' +
        t(R.aj > 0 ? pl(R.aj, 'carte ajoutée', 'cartes ajoutées') + ' à ton paquet « ' + L.Nom + ' » de flashcards, avec le vocabulaire de tes textes du jour. Les cartes de tes fautes reviennent dès demain.' : 'Aucune carte ajoutée cette fois.') +
        '</p><div class="t2-boutons"><a class="t2-btn" href="' + lien + '">' + t('Réviser mes flashcards →') + '</a></div></section>';
    }
    var tous = c.mots.concat(c.fautes);
    if (!tous.length) return '';
    var sel = choix[courant.cle] = choix[courant.cle] || {};
    function coche(x, k) {
      return '<input type="checkbox" class="t2-coche" data-a="choisir" data-k="' + k + '"' + (sel[k] !== false ? ' checked' : '') + ' aria-label="' + t('Garder « ' + x.r + ' »') + '">';
    }
    var gauche = c.mots.map(function (x, k) {
      var fin = x.carte ? '<span class="t2-deja">' + t('✓ dans tes cartes') + '</span>' : x.deja ? '<span class="t2-deja">' + t('✓ déjà gardé') + '</span>' : coche(x, k);
      return '<label class="t2-mot"><span><b lang="' + L.lang + '">' + esc(x.v) + '</b><small>' + t(x.r) + '</small></span>' + fin + '</label>';
    }).join('');
    var droite = c.fautes.map(function (x, j) {
      var k = c.mots.length + j;
      return '<label class="t2-fv c-' + esc(x.type) + '"><span class="t2-fv-t"><span class="t2-pill">' + t(TYPES[x.type] || x.type) + '</span>' +
        (x.deja ? '<span class="t2-deja">' + t('✓ déjà gardé') + '</span>' : coche(x, k)) + '</span>' +
        '<small>' + t(x.r) + '</small><span class="t2-fv-c" lang="' + L.lang + '"><s>' + esc(x.f.faux) + '</s> <span style="color:#6b6f7c">→</span> <em>' + esc(x.v) + '</em></span></label>';
    }).join('');
    var nb = nbCoches(c);
    return '<section class="t2-carte t2-apres" aria-label="Et maintenant"><h2>Et maintenant&nbsp;?</h2>' +
      '<p>' + t('Garde les mots du texte dans tes flashcards : décoche ceux que tu connais déjà. Rien n’entre sans ton accord.') + '</p>' +
      '<div class="t2-apres-g"><div><div class="t2-lab">' + t('Les mots utiles du texte · ' + c.mots.length) + '</div><div class="t2-mots">' + gauche + '</div></div>' +
      '<div><div class="t2-lab rouge">' + t('Les mots où tu t’es trompé · ' + c.fautes.length) + '</div>' +
      (droite || '<p class="t2-vide" style="font-size:14px">' + t('Aucune faute de vocabulaire : bravo.') + '</p>') +
      '<p class="note">' + t('Seulement le vocabulaire : les fautes de grammaire et de conjugaison restent expliquées dans ta copie, plus haut.') + '</p></div></div>' +
      '<div class="t2-boutons"><button type="button" class="t2-btn" data-a="ajouter"' + (nb ? '' : ' disabled') + '>' + libelle(nb) + '</button>' +
      '<button type="button" class="t2-lien" data-a="rien">Ne rien ajouter</button></div></section>';
  }
  function gardables(c) { return c.mots.concat(c.fautes).map(function (x) { return !x.deja && !x.carte; }); }
  function nbCoches(c) {
    var sel = choix[courant.cle] || {};
    return gardables(c).filter(function (g, k) { return g && sel[k] !== false; }).length;
  }
  function libelle(nb) { return nb ? 'Garder ' + (nb > 1 ? 'les ' + nb + ' cartes cochées' : 'la carte cochée') : 'Aucune carte cochée'; }
  function ajouter(rien) {
    var R = D.prefs.themes[courant.cle], res = resultats(R), c = candidats(res), tous = c.mots.concat(c.fautes);
    var sel = choix[courant.cle] || {}, L = LANGUES[courant.langue], n = 0;
    if (!rien) {
      var q = persoDe(courant.langue), demain = new Date(); demain.setHours(0, 0, 0, 0); demain.setDate(demain.getDate() + 1);
      if (!q) { q = { id: 'theme-' + courant.langue, titre: L.titrePerso, cree: Date.now(), cartes: [] }; D.perso.push(q); }
      if (D.mes.indexOf(q.id) === -1) D.mes.push(q.id);
      if (D.mes.indexOf(courant.langue) === -1) D.mes.push(courant.langue);   // les cartes des thèmes vivent dans le paquet de la langue
      tous.forEach(function (x, k) {
        if (x.deja || x.carte || sel[k] === false) return;
        var i = 'th-' + courant.cle.replace(/[^a-z0-9]/gi, '') + '-' + k;
        q.cartes.push(x.faute ? { i: i, r: x.r, v: x.v, x: x.x, f: x.f.faux, ty: x.type, th: courant.date } : { i: i, r: x.r, v: x.v, x: x.x, th: courant.date });
        if (x.faute) D.srs[q.id + '/' + i] = { s: 2, p: 0, i: 1, e: 230, n: 1, l: 0, d: demain.getTime() };
        n++;
      });
    }
    R.aj = n || -1;
    sauver();
    rendre(true);
  }

  /* ─── Vers l'espace des thèmes ─── */
  function precedents() {
    var l = LISTE[courant.langue] || [];
    var faits = l.filter(function (x) { var R = D.prefs.themes[courant.langue + '/' + x.date]; return R && R.r; }).length;
    return '<a class="t2-vers" href="themes.html#' + courant.langue + '"><span><b>' + t((LANGUES[courant.langue] || LANGUES.anglais).titrePerso) + '</b><small>' +
      t(pl(l.length, 'thème', 'thèmes') + ' · ' + pl(faits, 'fait', 'faits') + ' · ta moyenne et ce que tu rates le plus') + '</small></span><span aria-hidden="true">→</span></a>';
  }

  /* ─── Actions ─── */
  app.addEventListener('click', function (e) {
    var b = e.target.closest('[data-a]');
    if (!b || b.tagName === 'INPUT') return;
    var a = b.getAttribute('data-a');
    if (a === 'reveler') {
      reveles[courant.cle][b.getAttribute('data-id')] = 1;
      var L = LANGUES[courant.langue], id = b.getAttribute('data-id').split('-');
      var x = aidesDe(courant.T.phrases[+id[0]], courant.langue)[+id[1]];
      var s = document.createElement('span');
      s.innerHTML = aide(x, 'v', { v: 1 }, L);
      b.replaceWith(s.firstChild);
    } else if (a === 'corriger') corriger();
    else if (a === 'nb') {
      D.prefs.themeNb = +b.getAttribute('data-v');
      sauver();
      rendre(true);
    }
    else if (a === 'ajouter') ajouter(false);
    else if (a === 'rien') ajouter(true);
  });
  app.addEventListener('change', function (e) {
    var i = e.target;
    if (i.getAttribute('data-a') !== 'choisir') return;
    var sel = choix[courant.cle] = choix[courant.cle] || {};
    sel[i.getAttribute('data-k')] = i.checked;
    var c = candidats(resultats(D.prefs.themes[courant.cle])), nb = nbCoches(c), bt = app.querySelector('[data-a="ajouter"]');
    if (bt) { bt.disabled = !nb; bt.textContent = libelle(nb); }
  });

  route();
  if (SYNC && SYNC.synchroniser) SYNC.synchroniser();
})();
