/* Espace flashcards d'ECG Prépa (flashcards/index.html).

   - Accueil : les cartes à revoir aujourd'hui et « Mes paquets ». Chaque paquet se révise à part
     (anglais seul, HGG seule…) : jamais de séance qui mélange plusieurs paquets.
   - Ajouter un paquet : paquets prêts à l'emploi lus dans donnees/catalogue.js (généré par
     outils/flashcards.py) ; les cartes d'un paquet (donnees/<id>.js) sont chargées à la demande.
     On peut aussi créer un paquet perso (cartes écrites une à une ou liste collée).
   - Révision : trois réponses. « Je ne savais pas » : la carte revient dans la même séance,
     quelques cartes plus loin. « J'ai hésité » : elle revient demain. « Je savais » : son délai
     s'allonge (1, 3, 7, 16, 37 jours…). Une carte est « acquise » à partir de 7 jours de délai.
     Les nouvelles cartes arrivent selon le rythme choisi (20, 30 ou 40 par jour, pour
     chaque paquet). « Tout parcourir » feuillette un paquet sans rien noter.
   - Tout est gardé dans le navigateur (localStorage « ecg-flashcards:v1:<e-mail> », lu aussi par
     auth.js pour la pastille du menu) et synchronisé avec le compte de l'élève (synchro.js, table
     Supabase « flashcards ») : mêmes paquets et même progression sur tous ses appareils. Sauvegarde
     et restauration en fichier en plus. Le paquet
     « À revoir » des pages du jour de langues (ecg-<langue>-quotidien-a-revoir) reste synchronisé.
   - Les cartes perso créées dans un chapitre (« + Ma carte ») rejoignent le paquet du chapitre. */
(function () {
  'use strict';

  var CATALOGUE = window.ECG_FC_CATALOGUE || [];
  var LIB = {};
  CATALOGUE.forEach(function (p) { LIB[p.id] = p; });

  var MATIERES = [
    { id: 'hgg', nom: 'HGG' },
    { id: 'langues', nom: 'Langues' },
    { id: 'humanite', nom: 'Humanité' },
    { id: 'philo', nom: 'Philosophie' },
    { id: 'esh', nom: 'ESH' },
    { id: 'maths', nom: 'Maths' }
  ];
  var MAT = {};
  MATIERES.forEach(function (m) { MAT[m.id] = m; });
  var ANNEE = { 0: '', 1: '1re année', 2: '2e année' };
  var RYTHMES = [[20, 'Tranquille'], [30, 'Normal'], [40, 'Intensif']];

  var JOUR = 86400000;
  var ACQUISE = 7;          // délai (jours) à partir duquel une carte est « acquise »
  var RETOUR = 4;           // une carte ratée revient après ce nombre de cartes

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }
  function typo(s) {
    return String(s == null ? '' : s).replace(/ ([:;!?%»])/g, '\u00a0$1').replace(/« /g, '«\u00a0');
  }
  function t(s) { return esc(typo(s)); }
  function paragraphes(s) {
    return String(s || '').split('\n').filter(Boolean).map(function (l) { return '<p>' + t(l) + '</p>'; }).join('');
  }
  function pl(n, un, plusieurs) { return n + '\u00a0' + (n > 1 ? (plusieurs || un + 's') : un); }
  function melanger(l) {
    for (var i = l.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var x = l[i]; l[i] = l[j]; l[j] = x; }
    return l;
  }
  function deux(n) { return (n < 10 ? '0' : '') + n; }
  function jourCle(ms) { var d = new Date(ms == null ? Date.now() : ms); return d.getFullYear() + '-' + deux(d.getMonth() + 1) + '-' + deux(d.getDate()); }
  function debutJour(ms) { var d = new Date(ms); d.setHours(0, 0, 0, 0); return d.getTime(); }
  function plusJours(ms, n) { var d = new Date(debutJour(ms)); d.setDate(d.getDate() + n); return d.getTime(); }
  function finJour(ms) { return plusJours(ms, 1) - 1; }
  function dateCourte(ms) { return new Date(ms).toLocaleDateString('fr-FR', { day: 'numeric', month: 'short' }); }
  function uid(p) { return p + Date.now().toString(36) + Math.random().toString(36).slice(2, 6); }
  function norme(s) { return String(s || '').replace(/<[^>]+>/g, '').trim().toLowerCase(); }
  function lireJSON(cle, defaut) {
    try { var v = JSON.parse(localStorage.getItem(cle) || 'null'); return v == null ? defaut : v; } catch (e) { return defaut; }
  }
  var ICO = {
    crayon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/></svg>',
    poubelle: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 6h18M8 6V4h8v2M19 6l-1 14H6L5 6"/></svg>',
    fermer: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
    plus: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>',
    jouer: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l13-7.5Z"/></svg>',
    loupe: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
  };

  /* ─── Données de l'élève ─── */
  var SYNC = window.ECGFlashSync;      // synchro.js : navigateur + compte
  var CLE = SYNC.cle();
  function neuf() { return SYNC.neuf(); }
  function lireDonnees() {
    var d = SYNC.charger(), n = neuf(), k;
    if (!d || typeof d !== 'object') return n;
    for (k in n) if (d[k] == null || typeof d[k] !== typeof n[k] || Array.isArray(d[k]) !== Array.isArray(n[k])) d[k] = n[k];
    /* Rythmes passés de 10 / 20 / 40 à 20 / 30 / 40 (novembre 2026) : chacun garde son niveau */
    if (d.prefs && !d.prefs.r2) { var r = +d.prefs.nouv || 20; d.prefs.nouv = r <= 10 ? 20 : r <= 20 ? 30 : r; d.prefs.r2 = 1; }
    for (k in n.prefs) if (d.prefs[k] == null) d.prefs[k] = n.prefs[k];
    SYNC.migrer(d, CATALOGUE);   // langues : jours cochés (synchro.js)
    /* Chapitres, ancien format (novembre 2026) : liste des parties cochées → liste des parties décochées */
    Object.keys(d.prefs.parties || {}).forEach(function (id) {
      var sel = d.prefs.parties[id], l = LIB[id];
      if (Array.isArray(sel) && sel.length && l) {
        var ex = l.parties.map(function (g) { return g.id; }).concat(['mes']).filter(function (g) { return sel.indexOf(g) === -1; });
        if (ex.length) d.prefs.exclues[id] = ex;
      }
      delete d.prefs.parties[id];
    });
    var auj = jourCle();
    for (k in d.nouv) if (k !== auj) delete d.nouv[k];
    d.mes = d.mes.filter(function (id) { return LIB[id] || d.perso.some(function (p) { return p.id === id; }); });
    d.perso.forEach(function (p) { if (d.mes.indexOf(p.id) === -1) d.mes.push(p.id); });
    return d;
  }
  var D = lireDonnees();
  function sauver() {
    if (!SYNC.enregistrer(D)) toast('Le navigateur n’a pas pu enregistrer ta progression (stockage plein ou bloqué).');
  }
  /* Une synchronisation a apporté ce qui a été fait sur un autre appareil */
  SYNC.surChangement(function () {
    D = lireDonnees();
    if (!S) rendre();
  });
  SYNC.surEtat(function (e) {
    var el = document.getElementById('fc-synchro');
    if (el) el.textContent = typo(texteSynchro(e));
  });
  function texteSynchro(e) {
    if (e === 'hors-ligne') return 'Hors ligne : ta progression est gardée sur cet appareil et rejoindra ton compte au retour du réseau.';
    if (e === 'non-connecte') return 'Ta progression est gardée dans ce navigateur.';
    return 'Ta progression est enregistrée dans ton compte : tu la retrouves sur tous tes appareils.';
  }
  window.addEventListener('storage', function (e) {
    if (e.key === CLE) { D = lireDonnees(); if (!S) rendre(); }
  });

  function perso(id) { for (var i = 0; i < D.perso.length; i++) if (D.perso[i].id === id) return D.perso[i]; return null; }
  function estMien(id) { return D.mes.indexOf(id) !== -1; }
  function paquet(id) {
    var l = LIB[id];
    if (l) {
      var p = Object.assign({ perso: false }, l);
      var mes = cartesDuChapitre(id);
      if (mes.length) p.parties = l.parties.concat([{ id: 'mes', nom: 'Mes cartes du chapitre', n: mes.length }]);
      return p;
    }
    var q = perso(id);
    if (!q) return null;
    var lt = langueDuTheme(id), parts = [];
    if (lt) {
      var vus = {};
      q.cartes.forEach(function (c) { var d = dateTheme(c); if (!vus[d]) { vus[d] = 1; parts.push(d); } });
      parts.sort().reverse();
      parts = parts.map(function (d) { return { id: d, nom: titreTheme(lt, d), n: q.cartes.filter(function (c) { return dateTheme(c) === d; }).length }; });
    }
    return { id: q.id, perso: true, titre: q.titre, court: lt ? LIB[lt].court : '', matiere: lt ? 'langues' : 'perso', type: lt ? 'theme' : 'perso', annee: 0, parties: parts, n: q.cartes.length };
  }
  function etiquette(p) {
    if (p.perso) return 'Mes cartes';
    var m = MAT[p.matiere] ? MAT[p.matiere].nom : p.matiere;
    return m + (ANNEE[p.annee] ? ' · ' + ANNEE[p.annee] : '') + (p.type === 'cours' && p.court ? ' · ' + p.court : '');
  }

  /* ─── Cartes ─── */
  var CHARGES = {};
  function chargerCartes(ids) {
    window.ECG_FC_CARTES = window.ECG_FC_CARTES || {};
    return Promise.all(ids.filter(function (id) { return LIB[id]; }).map(function (id) {
      if (!CHARGES[id]) CHARGES[id] = new Promise(function (ok) {
        if (window.ECG_FC_CARTES[id]) return ok();
        var s = document.createElement('script');
        s.src = 'donnees/' + encodeURIComponent(id) + '.js?v=' + LIB[id].v;
        s.onload = s.onerror = function () { ok(); };
        document.head.appendChild(s);
      });
      return CHARGES[id];
    }));
  }
  function charges(ids) {
    return ids.every(function (id) { return !LIB[id] || (window.ECG_FC_CARTES && window.ECG_FC_CARTES[id]); });
  }
  /* Exécute tout de suite si les cartes sont déjà là (pas de saut de la page), sinon après chargement */
  function avecCartes(ids, f) {
    if (charges(ids)) return f();
    app.innerHTML = '<p class="fc-vide">Chargement…</p>';
    chargerCartes(ids).then(f);
  }
  /* Cartes perso créées dans les chapitres (pages de cours) */
  var CHAP = null;
  function cartesDuChapitre(id) {
    var l = LIB[id];
    if (!l || l.type !== 'cours') return [];
    if (!CHAP) {
      CHAP = {};
      try {
        for (var k = 0; k < localStorage.length; k++) {
          var cle = localStorage.key(k);
          if (!cle || cle.indexOf('ecg-hl:v1:') !== 0) continue;
          var d = lireJSON(cle, null);
          var cs = d && d.sheet && Array.isArray(d.sheet.cards) ? d.sheet.cards : [];
          if (!cs.length) continue;
          var chemin = cle.slice(10);
          try { chemin = decodeURIComponent(chemin); } catch (e) { /* tel quel */ }
          chemin = chemin.replace(/^\/+/, '').replace(/\.html$/, '');
          CHAP[chemin] = (CHAP[chemin] || []).concat(cs);
        }
      } catch (e) { /* stockage indisponible */ }
    }
    return (CHAP[l.lien.replace(/\.html$/, '')] || []).filter(function (c) { return c && c.q && c.a; }).map(function (c) {
      return { i: 'm-' + c.id, r: String(c.q), v: String(c.a), x: '', g: 'mes', s: 'Ma carte' };
    });
  }
  /* Toutes les cartes d'un paquet, sans celles que l'élève avait écartées */
  function cartesDe(id) {
    var q = perso(id), cs;
    if (q) cs = q.cartes.map(function (c) { return { i: c.i, r: c.r, v: c.v, x: c.x || '', g: langueDuTheme(id) ? dateTheme(c) : '', s: '', f: c.f || '', ty: c.ty || '' }; });
    else cs = ((window.ECG_FC_CARTES || {})[id] || []).concat(cartesDuChapitre(id));
    return cs.filter(function (c) { return !D.ign[id + '/' + c.i]; });
  }
  /* Parties décochées (D.prefs.exclues) : une partie qui apparaît plus tard (le texte du jour suivant,
     une nouvelle partie de chapitre) est donc cochée d'office. */
  /* Un mot présent dans plusieurs jours a la même carte (même identifiant) dans chacun : il ne compte et ne sort
     qu'une fois (la copie du jour le plus récent parmi ceux retenus). */
  function uniques(cs) {
    var vus = {};
    return cs.filter(function (c) { if (vus[c.i]) return false; vus[c.i] = 1; return true; });
  }
  function estVocab(id) { var l = LIB[id]; return !!(l && l.type === 'vocabulaire'); }
  /* Ajouter un paquet à « Mes paquets ». Langue : seul le texte le plus récent est coché, les autres jours se
     cochent à la main (ou avec le bouton de leur page). */
  function ajouterPaquet(id) {
    if (!estMien(id)) D.mes.push(id);
    if (estVocab(id) && !Array.isArray(D.prefs.jours[id])) {
      var g = LIB[id].parties[0];
      D.prefs.jours[id] = g ? [g.id] : [];
    }
  }
  function partiesChoisies(id) {
    if (estVocab(id)) { var j = D.prefs.jours[id]; return Array.isArray(j) ? j : []; }   // langues : jours cochés
    var ex = D.prefs.exclues[id], p = paquet(id);
    if (!Array.isArray(ex) || !ex.length || !p) return null;
    var sel = p.parties.map(function (g) { return g.id; }).filter(function (g) { return ex.indexOf(g) === -1; });
    return sel.length || langueDuTheme(id) ? sel : null;
  }
  /* Cartes retenues pour réviser : limitées aux parties cochées */
  function selection(id) {
    var sel = partiesChoisies(id);
    var cs = cartesDe(id);
    if (estVocab(id)) return uniques(cs.filter(function (c) { return sel.indexOf(c.g) !== -1; }));
    if (!sel) return uniques(cs);
    if (langueDuTheme(id)) return uniques(cs.filter(function (c) { return sel.indexOf(c.g) !== -1; }));
    var dans = cs.filter(function (c) { return sel.indexOf(c.g) !== -1; });
    return uniques(dans.length ? dans : cs);
  }

  /* ─── Les cartes qui reviennent ─── */
  function etat(id, c) { return D.srs[id + '/' + c.i]; }
  function vue(st) { return !!(st && st.s); }
  function acquise(st) { return vue(st) && st.s === 2 && st.i >= ACQUISE; }
  function rythme() {
    var n = D.prefs.nouv || 30, mieux = RYTHMES[0][0];
    RYTHMES.forEach(function (r) { if (Math.abs(r[0] - n) < Math.abs(mieux - n)) mieux = r[0]; });
    return mieux;
  }
  /* Nouvelles cartes encore permises aujourd'hui dans un paquet (le rythme vaut pour chaque paquet) */
  function nouvReste(id) {
    var j = D.nouv[jourCle()] || {};
    return Math.max(0, rythme() - (j[id] || 0));
  }
  function stats(id, cartes) {
    var fin = finJour(Date.now());
    var o = { total: 0, nouv: 0, due: 0, a: 0, e: 0 };
    (cartes || selection(id)).forEach(function (c) {
      o.total++;
      var st = etat(id, c);
      if (!vue(st)) { o.nouv++; return; }
      if (st.d <= fin) o.due++;
      if (acquise(st)) o.a++; else o.e++;
    });
    return o;
  }
  /* Nouvelles cartes du jour de chaque paquet : son rythme, moins celles déjà vues aujourd'hui */
  function quota(ids, plus) {
    var q = {};
    ids.forEach(function (id) { q[id] = Math.min(stats(id).nouv, plus || nouvReste(id)); });
    return q;
  }
  /* Ordre d'arrivée des cartes jamais vues d'un paquet : d'abord celles des parties déjà commencées
     (une carte au moins vue), pour les finir, de la plus ancienne à la plus récente ; puis les parties
     neuves, dans l'ordre du paquet (langues : le jour le plus récent d'abord ; chapitres : partie I d'abord). */
  function ordreNouvelles(id) {
    var cs = selection(id), vues = {}, rang = {}, n = 0;
    cs.forEach(function (c) {
      if (!(c.g in rang)) rang[c.g] = n++;
      if (vue(etat(id, c))) vues[c.g] = 1;
    });
    var l = LIB[id], parDate = !!(l && l.type === 'vocabulaire');
    function cle(g) {
      if (!vues[g]) return [1, rang[g]];
      return [0, parDate ? -rang[g] : rang[g]];   // langues : jours rangés du plus récent au plus ancien
    }
    return cs.filter(function (c) { return !vue(etat(id, c)); })
      .map(function (c, k) { return { c: c, k: k, o: cle(c.g) }; })
      .sort(function (a, b) { return (a.o[0] - b.o[0]) || (a.o[1] - b.o[1]) || (a.k - b.k); })
      .map(function (x) { return x.c; });
  }
  /* Nouvel état d'une carte après une réponse : 1 je ne savais pas, 2 j'ai hésité, 3 je savais */
  function noter(avant, note, now) {
    var st = vue(avant) ? Object.assign({}, avant) : { s: 0, p: 0, i: 0, e: 230, n: 0, l: 0, d: 0 };
    var revision = st.s === 2, oubliee = st.s === 3, nouvelle = st.s === 0;
    st.n = (st.n || 0) + 1; st.p = 0;
    if (note === 1) {
      if (revision) { st.l = (st.l || 0) + 1; st.e = Math.max(130, st.e - 20); st.i = Math.max(1, Math.round(st.i * 0.3)); st.s = 3; }
      else if (nouvelle) st.s = 1;
      st.d = now;
      return st;
    }
    var i;
    if (note === 2) {
      if (revision) { st.e = Math.max(130, st.e - 15); i = 1; st.i = Math.max(1, Math.round(st.i * 0.6)); }
      else { i = 1; st.i = oubliee ? Math.max(1, st.i) : 1; }
      st.s = 2; st.d = plusJours(now, i);
      return st;
    }
    if (!revision) i = oubliee ? Math.max(1, st.i) : nouvelle ? 3 : 1;
    else i = st.i <= 1 ? 3 : Math.max(st.i + 1, Math.round(st.i * Math.min(st.e || 230, 280) / 100));
    st.s = 2; st.i = Math.min(365, i); st.d = plusJours(now, st.i);
    return st;
  }
  function dansJours(n) {
    if (n <= 0) return 'aujourd’hui';
    if (n === 1) return 'demain';
    if (n < 31) return 'dans ' + n + ' jours';
    if (n < 365) return 'dans ' + Math.round(n / 30) + ' mois';
    return 'dans 1 an';
  }
  function retourDe(st) {
    if (!vue(st)) return 'Pas encore vue';
    return 'Revient ' + dansJours(Math.round((debutJour(st.d) - debutJour(Date.now())) / JOUR));
  }
  function serie() {
    var n = 0, d = Date.now();
    if (!D.hist[jourCle(d)]) d = plusJours(d, -1);
    while (D.hist[jourCle(d)]) { n++; d = plusJours(d, -1); }
    return n;
  }
  /* Cartes déjà vues qui reviendront demain et après-demain */
  function prevision(ids) {
    var now = Date.now(), f0 = finJour(now), f1 = finJour(plusJours(now, 1)), f2 = finJour(plusJours(now, 2)), out = [0, 0];
    ids.forEach(function (id) {
      selection(id).forEach(function (c) {
        var st = etat(id, c);
        if (!vue(st) || st.d <= f0) return;
        if (st.d <= f1) out[0]++; else if (st.d <= f2) out[1]++;
      });
    });
    return out;
  }

  /* Paquet « À revoir » des pages du jour de langues : gardé en phase avec la révision */
  function synchroRevoir(it, note) {
    var l = LIB[it.p];
    if (!l || !l.revoir) return;
    var liste = lireJSON(l.revoir, []);
    if (!Array.isArray(liste)) liste = [];
    var cle = norme(it.c.v), dedans = liste.some(function (m) { return norme(m.en) === cle; });
    if (note === 1 && !dedans) liste.push({ en: it.c.v, fr: it.c.r, ex: it.c.x || '', date: it.c.g || '' });
    else if (note >= 3 && dedans) liste = liste.filter(function (m) { return norme(m.en) !== cle; });
    else return;
    try { localStorage.setItem(l.revoir, JSON.stringify(liste)); } catch (e) { /* stockage indisponible */ }
  }

  /* ─── Rendu général ─── */
  var app = document.getElementById('app');
  var S = null;           // séance en cours
  var vueCourante = '';
  var recherche = '', limiteListe = 12, partiesOuvertes = false;

  function rendre() {
    var h = location.hash.replace(/^#/, '');
    try { h = decodeURIComponent(h); } catch (e) { /* tel quel */ }
    var morceaux = h.split('/'), v = morceaux[0], arg = morceaux.slice(1).join('/');
    document.body.classList.toggle('etude', v === 'seance' && !!S);
    if (v !== 'seance') S = null;
    if (h !== vueCourante) { recherche = ''; limiteListe = 12; partiesOuvertes = false; filtreListe = 'toutes'; }
    vueCourante = h;
    if (LIB[v] || perso(v)) return pagePaquet(v);              // ancien lien : flashcards/#anglais
    if (v === 'paquet') return pagePaquet(arg);
    if (v === 'ajouter' || v === 'bibliotheque') return pageAjouter(arg);
    if (v === 'seance' && S) return rendreSeance();
    if (v === 'seance') { location.replace('#'); return; }
    return pageAccueil();
  }
  window.addEventListener('hashchange', function () { rendre(); window.scrollTo(0, 0); });
  function aller(h) { if (location.hash.replace(/^#/, '') === h) rendre(); else location.hash = h; }
  function fil(nom) {
    var c = document.querySelector('.breadcrumb');
    if (!c) return;
    c.innerHTML = '<a href="../index.html">Accueil</a><span class="sep">/</span>' +
      (nom ? '<a href="#">Flashcards</a><span class="sep">/</span><span class="current">' + t(nom) + '</span>' : '<span class="current">Flashcards</span>');
  }
  function jauge(s) {
    var tt = s.total || 1;
    return '<span class="jauge"><i class="a" style="width:' + (100 * s.a / tt) + '%"></i><i class="e" style="width:' + (100 * s.e / tt) + '%"></i></span>';
  }

  /* ─── Langues : les cartes gardées après un thème (paquet perso « theme-<langue> », rempli par theme.js) font partie
     du paquet de la langue : même page, même séance (maquette « Un paquet de langue », décembre 2026). ─── */
  function langueDuTheme(id) { var m = /^theme-(.+)$/.exec(id || ''); return m && LIB[m[1]] ? m[1] : ''; }
  function themeDe(id) { return estVocab(id) && perso('theme-' + id) ? 'theme-' + id : ''; }
  function groupe(id) { var th = themeDe(id); return th ? [id, th] : [id]; }
  /* Paquets montrés à l'accueil : les cartes des thèmes sont rangées dans leur langue quand elle est dans « Mes paquets » */
  function visibles() { return D.mes.filter(function (id) { var l = langueDuTheme(id); return !(l && estMien(l)); }); }
  function dateTheme(c) {
    if (c.th) return c.th;
    var m = /(\d{4})(\d{2})(\d{2})/.exec(c.i || '');
    return m ? m[1] + '-' + m[2] + '-' + m[3] : '';
  }
  function titreTheme(langue, date) {
    var l = (window.ECG_THEMES || {})[langue] || [], x = l.filter(function (y) { return y.date === date; })[0];
    return x ? x.titre : 'Thème du ' + (date ? dateCourte(new Date(date + 'T12:00:00').getTime()) : '');
  }
  function statsGroupe(id) {
    var o = { total: 0, nouv: 0, due: 0, a: 0, e: 0 };
    groupe(id).forEach(function (x) { var s = stats(x); for (var k in o) o[k] += s[k]; });
    return o;
  }
  function quotaGroupe(id) { var q = quota(groupe(id)), n = 0; for (var k in q) n += q[k]; return n; }
  /* Date de la carte la plus en retard d'un paquet (pour réviser le plus en retard en premier) */
  function retard(id) {
    var fin = finJour(Date.now()), min = Infinity;
    groupe(id).forEach(function (x) { selection(x).forEach(function (c) { var st = etat(x, c); if (vue(st) && st.d <= fin && st.d < min) min = st.d; }); });
    return min;
  }
  var COULEURS = { hgg: '#e0a458', philo: '#b18cff', humanite: '#e07a5f', esh: '#4cc3b0', maths: '#6cc0ff', perso: '#8d8d96',
                   anglais: '#6c8cff', espagnol: '#ef5a5f', allemand: '#e8b931', langues: '#6c8cff' };
  function couleur(p) { return COULEURS[p.matiere === 'langues' ? p.id : p.matiere] || '#8d8d96'; }
  function image(p, grande) { var l = LIB[p.id]; var s = l && (grande ? (l.photo || l.img) : (l.img || l.photo)); return s ? '../' + s : ''; }
  function minutes(n) { return Math.max(1, Math.round(n / 3.5)); }
  function nomCourt(p) { return p.matiere === 'langues' ? p.court : titreCourt(p.titre, 28); }
  function matiereDe(p) { return p.perso ? 'perso' : p.matiere; }
  function nomMatiere(m) { return m === 'perso' ? 'Mes propres cartes' : MAT[m] ? MAT[m].nom : m; }

  /* ─── Carte « Thème du jour » (theme.html, themes/liste.js), dans la langue choisie de l'élève ─── */
  function carteTheme() {
    var T = window.ECG_THEMES || {}, choisies = Array.isArray(D.prefs.langues) && D.prefs.langues.length ? D.prefs.langues : ['anglais', 'espagnol', 'allemand'];
    var langue = choisies.filter(function (l) { return T[l] && T[l][0]; })[0];
    if (!langue) return '';
    var x = T[langue][0], R = (D.prefs.themes || {})[langue + '/' + x.date], fait = R && R.r;
    var nom = { anglais: 'anglais', espagnol: 'espagnol', allemand: 'allemand' }[langue];
    return '<section class="fx-carte fx-theme" aria-label="Thème du jour"><span class="fx-pill" style="--c:' + COULEURS[langue] + '">' + t('Thème d’' + nom + ' · du jour') + '</span>' +
      '<b class="fx-theme-t">' + t(x.titre) + '</b>' +
      '<p>' + t('Ce que tu coches dans « Et maintenant ? » après la correction rejoint ton paquet d’' + nom + '. Les fautes reviennent dès le lendemain.') + '</p>' +
      '<a class="fx-lien" href="theme.html#' + esc(langue) + '/' + esc(x.date) + '">' + t(fait ? 'Voir ma correction · ' + String(R.n || 0).replace('.', ',') + ' / 20 →' : 'Faire le thème du jour →') + '</a></section>';
  }

  /* ─── Accueil (maquette « B2 · Par matière », décembre 2026) ─── */
  var filtreMat = '';
  function pageAccueil() {
    var ids = visibles(), tous = [];
    ids.forEach(function (id) { tous = tous.concat(groupe(id)); });
    avecCartes(tous, function () {
      fil('');
      var infos = ids.map(function (id) {
        var p = paquet(id), s = statsGroupe(id), q = quotaGroupe(id);
        return { id: id, p: p, s: s, q: q, n: s.due + q, r: retard(id), m: matiereDe(p) };
      });
      var due = 0, nouv = 0;
      infos.forEach(function (x) { due += x.s.due; nouv += x.q; });
      var aFaire = infos.filter(function (x) { return x.n; }).sort(function (a, b) { return (a.r - b.r) || (b.n - a.n); });
      var aJour = infos.filter(function (x) { return !x.n; });
      /* Menu des matières */
      var mats = MATIERES.filter(function (m) { return CATALOGUE.some(function (p) { return p.matiere === m.id; }); }).map(function (m) { return m.id; }).concat(['perso']);
      if (filtreMat && mats.indexOf(filtreMat) === -1) filtreMat = '';
      var menu = '<button type="button" class="fx-mat' + (!filtreMat ? ' actif' : '') + '" data-a="matiere" data-m=""><i style="--c:#e2b866"></i><span><b>Aujourd’hui</b></span>' + (due + nouv ? '<em>' + (due + nouv) + '</em>' : '') + '</button>' +
        mats.map(function (m) {
          var dans = infos.filter(function (x) { return x.m === m; }), n = 0;
          dans.forEach(function (x) { n += x.n; });
          var sous = dans.length ? dans.map(function (x) { return nomCourt(x.p); }).slice(0, 3).join(', ') + (dans.length > 3 ? '…' : '') : m === 'perso' ? 'aucune carte' : 'aucun paquet';
          return '<button type="button" class="fx-mat' + (filtreMat === m ? ' actif' : '') + '" data-a="matiere" data-m="' + m + '"><i style="--c:' + (COULEURS[m] || '#8d8d96') + '"></i><span><b>' + t(nomMatiere(m)) + '</b><small>' + t(sous) + '</small></span>' + (n ? '<em>' + n + '</em>' : '') + '</button>';
        }).join('');
      var milieu;
      if (!filtreMat) {
        var tete;
        if (!ids.length) {
          tete = '<div class="fx-jour"><div class="sur">' + t('Tes flashcards') + '</div><h1>' + t('Choisis tes premiers paquets') + '</h1>' +
            '<p class="hero-txt">' + t('Les chapitres que tu veux apprendre, ou le vocabulaire de tes textes du jour. Chaque jour, le site te montre les cartes à revoir : celles que tu sais reviennent de plus en plus rarement, celles que tu oublies reviennent vite.') + '</p>' +
            '<div><a class="btn plein gros" href="#ajouter">' + ICO.plus + 'Ajouter un paquet</a></div></div>';
        } else if (due + nouv) {
          var date = new Date().toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' });
          var tps = 0; aFaire.forEach(function (x) { tps += minutes(x.n); });
          var h1 = due ? pl(due, 'carte') + ' à revoir' : pl(nouv, 'nouvelle carte', 'nouvelles cartes');
          var sous = (due && nouv ? 'et ' + pl(nouv, 'nouvelle') + ', ' : '') + (aFaire.length > 1 ? 'dans ' + aFaire.length + ' paquets. ' : '') + 'Environ ' + tps + ' min.';
          var bouton = aFaire.length > 1
            ? '<button type="button" class="btn plein gros" data-a="enchainer" data-ids="' + esc(aFaire.map(function (x) { return x.id; }).join(',')) + '">' + t('Enchaîner mes ' + aFaire.length + ' paquets →') + '</button>'
            : '<button type="button" class="btn plein gros" data-a="reviser" data-id="' + esc(aFaire[0].id) + '">' + ICO.jouer + t('Réviser « ' + nomCourt(aFaire[0].p) + ' »') + '</button>';
          tete = '<div class="fx-jour"><div class="sur">' + t('Aujourd’hui · ' + date) + '</div><div class="fx-jour-l"><div><h1>' + t(h1) + '</h1><p>' + t(sous) + '</p></div>' + bouton + '</div>' +
            (aFaire.length > 1 ? '<div class="fx-ordre"><span>' + t('Dans cet ordre :') + '</span>' + aFaire.map(function (x, k) {
              return (k ? '<em aria-hidden="true">→</em>' : '') + '<span><i style="--c:' + couleur(x.p) + '"></i>' + t(nomCourt(x.p) + ' · ' + x.n) + '</span>';
            }).join('') + '</div>' : '') + '</div>';
        } else {
          var prev = prevision(tous);
          tete = '<div class="fx-jour"><div class="sur">' + t('Aujourd’hui') + '</div><h1>' + t('Tout est à jour') + '</h1><p class="hero-txt">' +
            t(prev[0] ? 'Rien d’autre à revoir aujourd’hui. Demain : ' + pl(prev[0], 'carte prévue', 'cartes prévues') + '.' : 'Rien à revoir aujourd’hui. Les cartes reviendront d’elles-mêmes au bon moment.') + '</p></div>';
        }
        milieu = tete +
          (aFaire.length ? '<div class="fx-titre"><h2>' + t('À réviser aujourd’hui') + '</h2><span>' + t('Un paquet à la fois. Le plus en retard en premier.') + '</span></div>' + aFaire.map(ligneAccueil).join('') : '') +
          (aJour.length ? '<div class="fx-titre"><h2>' + t('À jour') + '</h2><span>' + t('Rien à revoir aujourd’hui.') + '</span></div>' + aJour.map(ligneAccueil).join('') : '') +
          (ids.length ? '<a class="ajout" href="#ajouter">' + ICO.plus + 'Ajouter un paquet</a>' : '');
      } else {
        var liste = infos.filter(function (x) { return x.m === filtreMat; }).sort(function (a, b) { return (b.n ? 1 : 0) - (a.n ? 1 : 0) || (a.r - b.r); });
        milieu = '<div class="fx-titre fx-titre-mat"><h1>' + t(nomMatiere(filtreMat)) + '</h1><span>' + t(liste.length ? pl(liste.length, 'paquet') : 'Aucun paquet pour l’instant') + '</span></div>' +
          liste.map(ligneAccueil).join('') +
          (filtreMat === 'perso' ? '<button type="button" class="ajout" data-a="creer">' + ICO.plus + 'Créer un paquet de cartes</button>'
            : '<a class="ajout" href="#ajouter/' + esc(filtreMat) + '">' + ICO.plus + t('Ajouter un paquet · ' + nomMatiere(filtreMat)) + '</a>');
      }
      /* Colonne de droite */
      var s0 = { a: 0, total: 0 };
      infos.forEach(function (x) { s0.a += x.s.a; s0.total += x.s.total; });
      var ser = serie(), sem = '';
      for (var k = 6; k >= 0; k--) {
        var ms = plusJours(Date.now(), -k), fait = !!D.hist[jourCle(ms)];
        sem += '<span class="fx-j' + (fait ? ' fait' : '') + (k === 0 ? ' auj' : '') + '"><i></i>' + new Date(ms).toLocaleDateString('fr-FR', { weekday: 'narrow' }) + '</span>';
      }
      var jours = [0, 0, 0, 0, 0, 0, 0], now = Date.now();
      tous.forEach(function (x) {
        selection(x).forEach(function (c) {
          var st = etat(x, c);
          if (!vue(st)) return;
          var j = Math.max(0, Math.round((debutJour(st.d) - debutJour(now)) / JOUR));
          if (j < 7) jours[j]++;
        });
      });
      var maxJ = Math.max.apply(null, jours.concat([1]));
      var barres = jours.map(function (n, j) {
        var nomJ = j === 0 ? 'auj.' : new Date(plusJours(now, j)).toLocaleDateString('fr-FR', { weekday: 'short' });
        return '<span class="fx-b' + (j === 0 ? ' auj' : '') + '"><b>' + n + '</b><i style="height:' + Math.round(4 + 76 * n / maxJ) + 'px"></i><small>' + esc(nomJ) + '</small></span>';
      }).join('');
      var r = rythme(), pct = s0.total ? s0.a / s0.total : 0, R = 46, L = 2 * Math.PI * R;
      var droite = (ids.length ? '<section class="fx-carte"><div class="fx-acq"><svg viewBox="0 0 104 104" aria-hidden="true"><circle cx="52" cy="52" r="' + R + '" class="fond"/><circle cx="52" cy="52" r="' + R + '" class="plein" stroke-dasharray="' + (L * pct).toFixed(1) + ' ' + L.toFixed(1) + '"/></svg><b>' + s0.a + '</b>' +
          '<div><strong>' + (s0.a > 1 ? 'cartes acquises' : 'carte acquise') + '</strong><span>' + t('sur ' + s0.total + '. Une carte est acquise quand tu la sais encore une semaine après.') + '</span></div></div>' +
          '<div class="fx-sep"></div><div class="fx-sem-t"><b>Cette semaine</b><span>' + t(ser ? pl(ser, 'jour') + ' de suite' : 'Commence ta série aujourd’hui') + '</span></div><div class="fx-sem">' + sem + '</div></section>' : '') +
        carteTheme() +
        (ids.length ? '<section class="fx-carte"><b class="fx-ct">Les 7 prochains jours</b><div class="fx-barres">' + barres + '</div><p>' + t('Cartes déjà vues qui reviennent chaque jour, sans compter les nouvelles.') + '</p></section>' : '') +
        '<section class="fx-carte"><b class="fx-ct">Mon rythme</b><div class="fx-rythme" role="group" aria-label="Mon rythme">' + RYTHMES.map(function (x) {
          return '<button type="button" data-a="rythme" data-v="' + x[0] + '" class="' + (x[0] === r ? 'actif' : '') + '" aria-pressed="' + (x[0] === r) + '"><b>' + x[1] + '</b><span>' + x[0] + ' / jour</span></button>';
        }).join('') + '</div><p>' + t('Nouvelles cartes par jour, dans chaque paquet.') + '</p></section>';
      app.innerHTML = '<div class="fx-accueil"><nav class="fx-menu" aria-label="Matières"><h2 class="fx-logo">Flashcards</h2><div class="fx-mats">' + menu + '</div>' +
        '<div class="fx-menu-bas"><a class="fx-lien" href="#ajouter">' + t('+ Ajouter un paquet') + '</a><span>' + t(CATALOGUE.length + ' paquets prêts : textes du jour, chapitres d’HGG, de philo, cours d’Humanité.') + '</span>' +
        '<button type="button" class="fx-lien" data-a="creer">' + t('+ Créer mes cartes') + '</button></div></nav>' +
        '<div class="fx-milieu">' + milieu + '</div><aside class="fx-droite">' + droite + '</aside></div>' +
        '<p class="sauvegarde"><span id="fc-synchro">' + t(texteSynchro(SYNC.etat())) + '</span> <button type="button" class="lien" data-a="sauvegarde">Télécharger une sauvegarde</button> · <button type="button" class="lien" data-a="restaurer">Restaurer</button></p>';
    });
  }
  function sourcesDe(id) {
    var l = LIB[id], out = [];
    if (!l || l.type !== 'vocabulaire') return out;
    var sel = partiesChoisies(id) || [];
    l.parties.filter(function (g) { return sel.indexOf(g.id) !== -1; }).slice(0, 2).forEach(function (g) { var m = /^(Jour \d+) · (.*)$/.exec(g.nom); out.push(m ? m[1] + ' · ' + titreCourt(m[2], 22) : titreCourt(g.nom, 30)); });
    if (sel.length > 2) out.push('+ ' + (sel.length - 2) + ' jours');
    var th = themeDe(id);
    if (th) { var n = selection(th).length; if (n) out.push(pl(n, 'carte') + ' de mes thèmes'); }
    return out;
  }
  function ligneAccueil(x) {
    var p = x.p, s = x.s, img = image(p), col = couleur(p), src = sourcesDe(x.id);
    var chips = x.n ? (s.due ? '<span class="fx-chip r">' + t(s.due + ' à revoir') + '</span>' : '') + (x.q ? '<span class="fx-chip n">' + t(pl(x.q, 'nouvelle')) + '</span>' : '')
      : s.total ? '<span class="fx-chip ok">' + t('✓ À jour') + '</span>' : '';
    var prog = s.total ? jauge(s) + '<span>' + t(pl(s.a, 'acquise') + ' · ' + s.e + ' en cours · ' + s.nouv + ' pas ' + (s.nouv > 1 ? 'vues' : 'vue')) + '</span>'
      : '<span>' + t(estVocab(x.id) ? 'Aucun jour coché : ouvre le paquet pour choisir tes jours' : 'Aucune carte pour l’instant') + '</span>';
    var prochain = '';
    if (!x.n && s.total) {
      var min = Infinity;
      groupe(x.id).forEach(function (y) { selection(y).forEach(function (c) { var st = etat(y, c); if (vue(st) && st.d < min) min = st.d; }); });
      if (min < Infinity) prochain = 'revient ' + dansJours(Math.round((debutJour(min) - debutJour(Date.now())) / JOUR));
    }
    return '<div class="fx-ligne' + (x.n ? '' : ' calme') + '" style="--c:' + col + '">' +
      '<a class="fx-img" href="#paquet/' + esc(x.id) + '" aria-hidden="true" tabindex="-1"' + (img ? ' style="background-image:url(\'' + esc(img) + '\')"' : '') + '>' + (img ? '' : '<span>' + esc((p.court || p.titre).slice(0, 2)) + '</span>') + '</a>' +
      '<div class="fx-info"><a href="#paquet/' + esc(x.id) + '"><small>' + t(etiquette(p).replace(/ · (Chapitre|Cours) \d+$/, '')) + '</small><b>' + t(p.matiere === 'langues' ? p.court : p.titre) + '</b></a>' +
      ((chips || src.length) ? '<div class="fx-chips">' + chips + src.map(function (z) { return '<span class="fx-src">' + t(z) + '</span>'; }).join('') + '</div>' : '') +
      '<div class="fx-prog">' + prog + '</div></div>' +
      '<div class="fx-act">' + (x.n ? '<button type="button" class="btn clair" data-a="reviser" data-id="' + esc(x.id) + '">Réviser</button><small>' + t('environ ' + minutes(x.n) + ' min') + '</small>'
        : '<a class="btn" href="#paquet/' + esc(x.id) + '">' + (s.total ? 'Parcourir' : 'Ouvrir') + '</a>' + (prochain ? '<small>' + t(prochain) + '</small>' : '')) + '</div></div>';
  }

  /* ─── Ajouter un paquet ─── */
  function pageAjouter(matiere) {
    fil('Ajouter un paquet');
    var parMat = {};
    CATALOGUE.forEach(function (p) { (parMat[p.matiere] = parMat[p.matiere] || []).push(p); });
    if (!parMat[matiere]) matiere = (MATIERES.filter(function (m) { return parMat[m.id]; })[0] || {}).id;
    var groupes = {}, html = '';
    (parMat[matiere] || []).forEach(function (p) { (groupes[p.annee] = groupes[p.annee] || []).push(p); });
    Object.keys(groupes).sort(function (a, b) { return (+a || 9) - (+b || 9); }).forEach(function (a) {
      var ps = groupes[a], manque = ps.filter(function (p) { return !estMien(p.id); });
      var nom = matiere === 'langues' ? 'Le vocabulaire des textes du jour' : (ANNEE[a] || MAT[matiere].nom) + ' · ' + pl(ps.length, ps[0].court.indexOf('Cours') === 0 ? 'cours' : 'chapitre', ps[0].court.indexOf('Cours') === 0 ? 'cours' : 'chapitres');
      html += '<div class="groupe"><div class="groupe-tete"><h3>' + t(nom) + '</h3>' +
        (ps.length > 1 && manque.length ? '<button type="button" class="lien" data-a="tout-ajouter" data-ids="' + esc(manque.map(function (p) { return p.id; }).join(',')) + '">Tout ajouter</button>' : '') + '</div>' +
        ps.map(function (p) {
          var mien = estMien(p.id);
          return '<div class="ligne"><span class="num">' + esc(p.num || p.court.slice(0, 2).toUpperCase()) + '</span>' +
            '<a class="ligne-nom" href="#paquet/' + esc(p.id) + '"><b>' + t(p.titre) + '</b><small>' + pl(p.n, 'carte') + '</small></a>' +
            '<button type="button" class="btn ' + (mien ? 'ok' : 'plein') + '" data-a="' + (mien ? 'retirer' : 'ajouter') + '" data-id="' + esc(p.id) + '" aria-pressed="' + mien + '">' + (mien ? 'Ajouté ✓' : 'Ajouter') + '</button></div>';
        }).join('') + '</div>';
    });
    app.innerHTML = '<a class="retour" href="#">← Mes paquets</a><h1>Ajouter un paquet</h1>' +
      '<p class="hero-txt">' + t('Choisis les chapitres que tu veux apprendre. Leurs cartes entrent dans ta révision du jour.') + '</p>' +
      '<nav class="matieres" aria-label="Matières">' + MATIERES.map(function (m) {
        return parMat[m.id] ? '<a href="#ajouter/' + m.id + '" class="' + (m.id === matiere ? 'actif' : '') + '">' + m.nom + '</a>' : '<span>' + m.nom + ' · bientôt</span>';
      }).join('') + '</nav>' + html +
      '<div class="perso-bloc"><div><h3>Mes propres cartes</h3><p>' + t('Crée un paquet à toi : écris tes cartes une à une, ou colle une liste (une ligne par carte, la question puis la réponse).') + '</p></div>' +
      '<button type="button" class="btn clair" data-a="creer">Créer un paquet</button></div>';
  }

  /* ─── Page d'un paquet (maquettes « Un paquet » et « Un paquet de langue », décembre 2026) ─── */
  var filtreListe = 'toutes';
  function pagePaquet(id) {
    var l = langueDuTheme(id);
    if (l) { location.replace('#paquet/' + l); return; }     // les cartes des thèmes vivent dans le paquet de la langue
    var p = paquet(id);
    if (!p) { aller(''); return; }
    avecCartes([id], function () { dessinerPaquet(paquet(id)); });
  }
  function interrupteur(on, attrs) {
    return '<label class="fx-switch"><input type="checkbox" ' + attrs + (on ? ' checked' : '') + '><i aria-hidden="true"></i></label>';
  }
  function dessinerPaquet(p) {
    var id = p.id, ids = groupe(id), s = statsGroupe(id), q = quotaGroupe(id), n = s.due + q, vocab = estVocab(id), th = themeDe(id);
    fil(p.matiere === 'langues' ? p.court : p.titre);
    var img = image(p, true);
    var actions = '';
    if (s.total) {
      actions = (n ? '<button type="button" class="btn plein gros" data-a="reviser" data-id="' + esc(id) + '">' + t('Réviser · ' + pl(n, 'carte') + ', environ ' + minutes(n) + ' min') + '</button>'
        : s.nouv ? '<button type="button" class="btn plein gros" data-a="avance" data-id="' + esc(id) + '">Voir 10 nouvelles cartes</button>'
        : '<span class="btn gros inerte">' + t('À jour : rien à revoir aujourd’hui') + '</span>') +
        '<button type="button" class="btn gros" data-a="libre" data-id="' + esc(id) + '">Tout parcourir, sans noter</button>';
    }
    var nbParties = p.parties.length, sousTitre, tot = 0;
    ids.forEach(function (x) { tot += uniques(cartesDe(x)).length; });
    if (vocab) sousTitre = pl(tot, 'carte') + ' : les mots de tes textes du jour' + (th ? ' et ceux que tu as gardés de tes thèmes.' : '.');
    else sousTitre = pl(tot, 'carte') + (nbParties > 1 ? ' en ' + nbParties + ' parties' : '') + (p.perso ? '' : ' · tirées du cours');
    var lien = p.lien ? ' · <a href="../' + esc(p.lien) + '">' + t(p.type === 'cours' ? 'Ouvrir le chapitre →' : 'Ouvrir les textes du jour →') + '</a>' : '';
    var boite = s.total ? '<aside class="fx-ph-box"><span class="fx-lab">' + t('Aujourd’hui dans ce paquet') + '</span>' +
      '<div class="fx-ph-n"><span><b class="r">' + s.due + '</b><small>' + t((s.due > 1 ? 'cartes à revoir' : 'carte à revoir') + (vocab && th ? fautesDues(th) : '')) + '</small></span>' +
      '<span><b class="n">' + q + '</b><small>' + t(q > 1 ? 'nouvelles cartes' : 'nouvelle carte') + '</small></span></div>' + jauge(s) +
      '<span class="fx-leg"><b class="a">' + t(pl(s.a, 'acquise')) + '</b> · <b class="e">' + t(s.e + ' en cours') + '</b> · ' + t(s.nouv + ' pas encore ' + (s.nouv > 1 ? 'vues' : 'vue')) + '</span></aside>' : '';
    var haut = '<section class="fx-ph' + (img ? '' : ' sans') + '"' + (img ? ' style="--img:url(\'' + esc(img) + '\')"' : '') + '><div class="fx-ph-in"><div class="fx-ph-txt">' +
      '<a class="retour" href="#">← Mes flashcards</a><div class="sur" style="color:' + couleur(p) + '">' + t(etiquette(p)) + '</div><h1>' + t(vocab ? p.court : p.titre) + '</h1>' +
      '<p class="fx-ph-sous">' + t(sousTitre) + lien + '</p>' + (actions ? '<div class="fx-ph-act">' + actions + '</div>' : '') + '</div>' + boite + '</div></section>';
    /* Ce que je révise */
    var parties = '';
    if (vocab) {
      var sel = partiesChoisies(id) || [], brutes = cartesDe(id);
      var jours = p.parties.slice(0, partiesOuvertes ? 1000 : 6).map(function (g) {
        var on = sel.indexOf(g.id) !== -1, sg = stats(id, brutes.filter(function (c) { return c.g === g.id; }));
        return ligneSource(on, 'data-a="partie" data-id="' + esc(id) + '" data-g="' + esc(g.id) + '"', g.nom,
          (g.date ? new Date(g.date + 'T12:00:00').toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' }) + ' · ' : '') + (on ? 'dans tes révisions' : 'pas encore dans tes révisions'), pl(sg.total, 'carte'), sg);
      }).join('') + (p.parties.length > 6 && !partiesOuvertes ? '<button type="button" class="voir-plus" data-a="parties-plus">' + t('Voir les ' + (p.parties.length - 6) + ' autres jours') + '</button>' : '');
      var themes = '';
      if (th) {
        var pt = paquet(th), selT = partiesChoisies(th), bt = cartesDe(th);
        themes = pt.parties.map(function (g) {
          var on = !selT || selT.indexOf(g.id) !== -1, cs = bt.filter(function (c) { return c.g === g.id; }), sg = stats(th, cs);
          var nf = cs.filter(function (c) { return c.f; }).length;
          return ligneSource(on, 'data-a="partie" data-id="' + esc(th) + '" data-g="' + esc(g.id) + '"', g.nom,
            (g.id ? new Date(g.id + 'T12:00:00').toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' }) + ' · ' : '') + (nf ? pl(cs.length - nf, 'mot') + ' et ' + pl(nf, 'faute') : pl(cs.length, 'mot')), pl(cs.length, 'carte'), sg);
        }).join('');
      }
      if (!themes) themes = '<p class="fx-src-vide">' + t('Après la correction d’un thème, « Et maintenant ? » te propose de garder les mots utiles du texte et tes fautes de vocabulaire. Ils arrivent ici.') + '</p>';
      var langue = id;
      parties = '<section class="bloc"><div class="bloc-tete"><h2>' + t('D’où viennent mes cartes') + '</h2><p>' + t('Rien n’entre tout seul : tu choisis chaque texte et chaque mot.') + '</p></div>' +
        '<div class="fx-sources"><div class="fx-source"><div class="fx-source-t"><b><i style="--c:#9db4ff"></i>Mes textes du jour</b><span>' + t('Tout le vocabulaire d’un jour. Coche-le ici ou avec le bouton « Ajouter ce jour à mes flashcards » de sa page.') + '</span></div>' + jours + '</div>' +
        '<div class="fx-source"><div class="fx-source-t"><b><i style="--c:#d9a6f0"></i>Mes thèmes</b><span>' + t('Ce que tu as coché dans « Et maintenant ? » après la correction : les mots utiles et tes fautes de vocabulaire.') + '</span></div>' + themes +
        '<a class="fx-lien fx-source-lien" href="themes.html#' + esc(langue) + '">' + t('Mes thèmes d’' + p.court.toLowerCase() + ' →') + '</a></div></div></section>';
    } else if (nbParties > 1) {
      var selP = partiesChoisies(id), br = cartesDe(id), limite = partiesOuvertes ? 1000 : 8;
      parties = '<section class="bloc"><div class="bloc-tete"><h2>Ce que je révise</h2><p>' + t('Mets une partie en pause si tu ne l’as pas encore vue en cours.') + '</p></div><div class="fx-parties">' +
        p.parties.slice(0, limite).map(function (g, k) {
          var on = !selP || selP.indexOf(g.id) !== -1, cs = br.filter(function (c) { return c.g === g.id; }), sg = stats(id, cs);
          var num = /^(I{1,3}|IV|VI{0,3}|IX|X)$/.test(g.id) ? g.id : (k + 1);
          var nom = g.nom.replace(/^(I{1,3}|IV|VI{0,3}|IX|X)\s*[·.—-]\s*/, '');
          return '<div class="fx-partie' + (on ? '' : ' pause') + '"><span class="fx-pn" style="color:' + couleur(p) + '">' + esc(num) + '</span>' +
            '<span class="fx-pt"><b>' + t(nom) + '</b><small>' + t(pl(sg.total, 'carte') + (on ? '' : ' · en pause, ne revient pas en révision')) + '</small></span>' +
            '<span class="fx-pp">' + jauge(sg) + '<small>' + t(pl(sg.a, 'acquise') + ' · ' + sg.e + ' en cours · ' + sg.nouv + ' pas ' + (sg.nouv > 1 ? 'vues' : 'vue')) + '</small></span>' +
            '<span class="fx-pr">' + t(on ? (sg.due ? sg.due + ' à revoir' : '') : 'en pause') + '</span>' +
            interrupteur(on, 'data-a="partie" data-id="' + esc(id) + '" data-g="' + esc(g.id) + '" aria-label="' + esc(typo('Réviser « ' + nom + ' »')) + '"') + '</div>';
        }).join('') + '</div>' +
        (p.parties.length > limite ? '<button type="button" class="voir-plus" data-a="parties-plus">' + t('Voir les ' + (p.parties.length - limite) + ' autres parties') + '</button>' : '') + '</section>';
    }
    /* Points faibles : les cartes le plus souvent oubliées */
    var faibles = [];
    ids.forEach(function (x) { uniques(cartesDe(x)).forEach(function (c) { var st = etat(x, c); if (st && st.l) faibles.push({ p: x, c: c, st: st }); }); });
    faibles.sort(function (a, b) { return b.st.l - a.st.l || a.st.d - b.st.d; });
    var fb = faibles.length ? '<section class="bloc"><div class="bloc-tete"><h2>Mes points faibles</h2><p>' + t('Les cartes que tu as le plus souvent oubliées. Elles passent en premier quand elles reviennent.') + '</p></div><div class="fx-grille">' +
      faibles.slice(0, 3).map(function (x) {
        return '<div class="fx-mini"><span class="fx-mini-h"><span class="fx-lab rouge">' + t('Oubliée ' + (x.st.l > 1 ? x.st.l + ' fois' : 'une fois')) + '</span><small>' + t(retourDe(x.st).replace(/^Revient/, 'revient')) + '</small></span>' +
          '<b>' + t(x.c.r) + '</b><span>' + t(x.c.v.replace(/\n/g, ' · ')) + '</span></div>';
      }).join('') + '</div></section>' : '';
    var ajout = !p.perso ? '' :
      '<section class="bloc"><div class="bloc-tete"><h2>Ajouter une carte</h2><button type="button" class="lien" data-a="importer" data-id="' + esc(id) + '">Coller une liste</button></div>' +
      '<form class="ajout-carte" data-f="ajout" data-id="' + esc(id) + '"><div class="champ"><label for="a-r">Question</label><textarea id="a-r" name="r" rows="2" required></textarea></div>' +
      '<div class="champ"><label for="a-v">Réponse</label><textarea id="a-v" name="v" rows="2" required></textarea></div><button type="submit" class="btn plein">Ajouter</button></form></section>';
    var bas = (p.perso ? '<button type="button" class="btn" data-a="renommer" data-id="' + esc(id) + '">Renommer</button>' : '') +
      (s.total - s.nouv ? '<button type="button" class="btn" data-a="zero" data-id="' + esc(id) + '">Recommencer à zéro</button>' : '') +
      (p.perso ? '<button type="button" class="btn danger" data-a="supprimer-paquet" data-id="' + esc(id) + '">Supprimer ce paquet</button>'
        : estMien(id) ? '<button type="button" class="btn danger" data-a="retirer" data-id="' + esc(id) + '">Retirer de mes paquets</button>'
        : '<button type="button" class="btn" data-a="ajouter" data-id="' + esc(id) + '">Ajouter à mes paquets</button>');
    app.innerHTML = haut + parties + fb + ajout +
      '<section class="bloc"><div class="bloc-tete"><h2 id="titre-liste">' + (tot ? 'Toutes les cartes' : 'Aucune carte pour l’instant') + '</h2>' +
      (tot > 8 ? '<label class="chercher">' + ICO.loupe + '<input type="search" data-a="chercher" placeholder="' + (vocab ? 'Chercher un mot' : 'Chercher une carte') + '" aria-label="Chercher une carte" value="' + esc(recherche) + '"></label>' : '') + '</div>' +
      (tot ? '<div class="fx-filtres" id="filtres"></div>' : '') + '<div id="liste"></div></section>' +
      '<section class="bas">' + bas + '</section>';
    dessinerListe(p);
  }
  function fautesDues(th) {
    var fin = finJour(Date.now()), n = 0;
    selection(th).forEach(function (c) { var st = etat(th, c); if (c.f && vue(st) && st.d <= fin) n++; });
    return n ? ', dont ' + pl(n, 'faute') + ' de thème' : '';
  }
  function ligneSource(on, attrs, titre, sous, compte, sg) {
    return '<label class="fx-srow' + (on ? '' : ' off') + '"><input type="checkbox" ' + attrs + (on ? ' checked' : '') + '><i class="fx-coche" aria-hidden="true"></i>' +
      '<span class="fx-srow-t"><b>' + t(titre) + '</b><small>' + t(sous) + '</small></span><span class="fx-srow-n"><b>' + t(compte) + '</b>' + jauge(sg) + '</span></label>';
  }
  /* Toutes les cartes d'un paquet (langue : celles des textes du jour et celles des thèmes), avec leur état */
  function listeDe(p) {
    var out = [];
    groupe(p.id).forEach(function (x) { uniques(cartesDe(x)).forEach(function (c) { out.push({ p: x, c: c, st: etat(x, c) }); }); });
    return out;
  }
  function etatDe(st) {
    var fin = finJour(Date.now());
    if (!vue(st)) return 'pas';
    if (st.d <= fin) return 'revoir';
    return acquise(st) ? 'acquise' : 'cours';
  }
  var ETATS = { revoir: ['À revoir', 'r'], cours: ['En cours', 'e'], acquise: ['Acquise', 'a'], pas: ['Pas encore vue', 'p'] };
  function dessinerListe(p) {
    var box = document.getElementById('liste');
    if (!box) return;
    var id = p.id, toutes = listeDe(p), q = norme(recherche), vocab = estVocab(id) && themeDe(id);
    var filtres = [['toutes', 'Toutes', toutes]];
    if (vocab) {
      filtres.push(['textes', 'Textes du jour', toutes.filter(function (x) { return x.p === id; })]);
      filtres.push(['themes', 'Mes thèmes', toutes.filter(function (x) { return x.p !== id; })]);
    }
    [['revoir', 'À revoir'], ['cours', 'En cours'], ['acquise', 'Acquises'], ['pas', 'Pas vues']].forEach(function (f) {
      var l = toutes.filter(function (x) { return etatDe(x.st) === f[0]; });
      if (l.length) filtres.push([f[0], f[1], l]);
    });
    if (!filtres.some(function (f) { return f[0] === filtreListe; })) filtreListe = 'toutes';
    var fbox = document.getElementById('filtres');
    if (fbox) fbox.innerHTML = filtres.map(function (f) {
      return '<button type="button" data-a="filtre" data-f="' + f[0] + '" class="' + (f[0] === filtreListe ? 'actif' : '') + '" aria-pressed="' + (f[0] === filtreListe) + '">' + t(f[1] + ' · ' + f[2].length) + '</button>';
    }).join('');
    var cs = filtres.filter(function (f) { return f[0] === filtreListe; })[0][2];
    if (q) cs = cs.filter(function (x) { return norme(x.c.r + ' ' + x.c.v + ' ' + (x.c.x || '')).indexOf(q) !== -1; });
    box.className = toutes.length ? 'fx-grille' : '';
    box.innerHTML = cs.slice(0, limiteListe).map(function (x) {
      var c = x.c, e = ETATS[etatDe(x.st)], deTheme = x.p !== id;
      var g = deTheme ? 'Thème · ' + titreCourt(titreTheme(id, c.g)) : estVocab(id) ? (function () { var y = p.parties.filter(function (z) { return z.id === c.g; })[0] || { nom: '' }; return (y.nom.match(/^Jour \d+/) || [''])[0] + (y.date ? ' · ' + dateCourte(new Date(y.date + 'T12:00:00').getTime()) : ''); })() : [c.g, c.s].filter(Boolean).join(' · ');
      var etiq = deTheme && c.f && e[1] === 'r' ? 'Faute · à revoir' : deTheme && c.f && e[1] !== 'a' ? 'Faute de thème' : e[0];
      var quand = vue(x.st) ? (e[1] === 'r' ? 'aujourd’hui' : retourDe(x.st).replace(/^Revient /, 'revient ')) : 'nouvelle';
      return '<div class="fx-mini"><span class="fx-mini-h"><span class="fx-g' + (deTheme ? ' th' : '') + '">' + t(g) + '</span><span class="fx-etat ' + (deTheme && c.f && e[1] !== 'a' ? 'f' : e[1]) + '">' + t(etiq) + '</span></span>' +
        '<b>' + t(c.r) + '</b><span>' + t(c.v.replace(/\n/g, ' · ')) + '</span><small>' + t('↻ ' + quand) + '</small>' +
        (p.perso ? '<span class="outils"><button type="button" class="ico" data-a="modifier" data-id="' + esc(id) + '" data-c="' + esc(c.i) + '" aria-label="Modifier la carte">' + ICO.crayon + '</button>' +
          '<button type="button" class="ico" data-a="supprimer-carte" data-id="' + esc(id) + '" data-c="' + esc(c.i) + '" aria-label="Supprimer la carte">' + ICO.poubelle + '</button></span>' : '') + '</div>';
    }).join('') +
      (cs.length > limiteListe ? '<button type="button" class="voir-plus" data-a="plus" data-id="' + esc(id) + '">' + t('Voir les ' + pl(cs.length - limiteListe, 'autre carte', 'autres cartes')) + '</button>' : '') +
      (!cs.length && q ? '<p class="fc-vide">Aucune carte ne correspond.</p>' : '');
  }
  function titreCourt(s, n) { s = String(s || ''); n = n || 36; return s.length > n ? s.slice(0, n - 1).replace(/[\s,;:·]+\S*$/, '') + '…' : s; }

  /* ─── Séance ─── */
  var SUITE = null;     // paquets à enchaîner après celui-ci (« Enchaîner mes paquets »)
  function lancer(ids, mode, plus, parts) {
    ids = ids.filter(function (id) { return paquet(id); });
    if (mode === 'srs') ids.forEach(function (id) { if (!estMien(id)) { ajouterPaquet(id); D.mes.unshift(D.mes.pop()); sauver(); } });
    return chargerCartes(ids).then(function () {
      var fin = finJour(Date.now()), file = [];
      if (mode === 'libre') {
        ids.forEach(function (id) { selection(id).forEach(function (c) { file.push({ p: id, c: c }); }); });
      } else {
        var rev = [], nouv = [], Q = parts || quota(ids, plus);
        ids.forEach(function (id) {
          var reste = Q[id] || 0;
          selection(id).forEach(function (c) {
            var st = etat(id, c);
            if (vue(st) && st.d <= fin) rev.push({ p: id, c: c, d: debutJour(st.d) });
          });
          ordreNouvelles(id).forEach(function (c) { if (reste > 0) { nouv.push({ p: id, c: c }); reste--; } });
        });
        melanger(rev);
        rev.sort(function (a, b) { return a.d - b.d; });        // les plus en retard d'abord
        if (ids.length > 1) melanger(nouv);
        var ratio = nouv.length ? rev.length / nouv.length : 0, r = 0;
        nouv.forEach(function (x, k) { var cible = Math.floor((k + 1) * ratio); while (r < cible && r < rev.length) file.push(rev[r++]); file.push(x); });
        while (r < rev.length) file.push(rev[r++]);
      }
      if (!file.length) { SUITE = null; toast(mode === 'libre' ? 'Aucune carte dans ce paquet.' : 'Rien à revoir pour l’instant.'); return; }
      var p0 = paquet(ids[0]);
      S = { ids: ids, mode: mode, file: file, pos: 0, total: file.length, fait: 0, vues: 0, premier: 0, hesite: 0, rates: {}, vuesC: {}, debut: Date.now(),
            suite: SUITE, carte: null, retournee: false, annuler: null, titre: p0.matiere === 'langues' ? p0.court : p0.titre,
            retour: (S && S.retour) || location.hash || '#' };
      SUITE = null;
      suivante(true);
      if (location.hash !== '#seance') location.hash = 'seance'; else rendre();
    });
  }
  function suivante(silence) {
    S.carte = S.mode === 'libre' ? (S.file[S.pos] || null) : (S.file.shift() || null);
    S.retournee = false;
    if (!silence) rendreSeance();
  }
  function taille(s) { var n = s.length; return n < 50 ? 'xl' : n < 110 ? 'l' : n < 220 ? 'm' : 's'; }
  function rendreSeance() {
    document.body.classList.add('etude');
    if (!S.carte) return finSeance();
    var it = S.carte, p = paquet(it.p), c = it.c, now = Date.now(), libre = S.mode === 'libre';
    var k = it.p + '/' + c.i, st = D.srs[k];
    var num = libre ? S.pos + 1 : Math.min(S.total, S.fait + 1);
    var badge = libre ? '' : S.rates[k] ? '<span class="badge r">On la retente</span>' : !vue(st) ? '<span class="badge n">Nouvelle carte</span>'
      : '<span class="badge">' + t('Revient pour la ' + st.n + (st.n === 1 ? 're' : 'e') + ' fois') + '</span>';
    var lignes = c.v.split('\n').filter(Boolean);
    var html = '<div class="seance">' +
      '<div class="seance-haut"><button type="button" class="ico rond" data-a="quitter" title="Quitter (Échap)" aria-label="Quitter la révision">' + ICO.fermer + '</button>' +
      '<div class="seance-prog"><div><span>' + t(S.titre) + '</span><span><b>Carte ' + num + '</b> sur ' + S.total + '</span></div>' +
      '<div class="seance-jauge"><i style="width:' + Math.round(100 * (libre ? S.pos : S.fait) / S.total) + '%"></i></div></div></div>' +
      '<div class="carte' + (S.retournee ? ' retournee' : '') + '" tabindex="0" data-a="retourner" role="button" aria-label="' + (S.retournee ? 'Carte retournée' : 'Retourner la carte') + '">' +
      '<div class="carte-haut"><span>' + t(langueDuTheme(it.p) ? (c.f ? 'Faute de ton thème · ' : 'Mot de ton thème · ') + titreCourt(titreTheme(langueDuTheme(it.p), c.g)) : (c.s || p.court || '')) + '</span>' + badge + '</div>' +
      '<div class="carte-corps"><div class="recto ' + taille(c.r) + '">' + t(c.r) + '</div>' +
      (S.retournee ? '<div class="verso ' + (lignes.length > 1 || c.v.length > 90 ? 'long' : 'court') + (c.v.length > 420 ? ' tres' : '') + '">' + lignes.map(function (l) { return '<p>' + t(l) + '</p>'; }).join('') +
        (c.f ? '<p class="ex faute">' + t('Tu avais écrit ') + '<s>' + esc(c.f) + '</s></p>' : '') +
        (c.x ? '<p class="ex">' + t(c.x) + '</p>' : '') + '</div>'
        : '<div class="invite">' + t('Réponds dans ta tête, puis clique sur la carte ou appuie sur Espace') + '</div>') +
      '</div></div>';
    if (libre) {
      html += '<div class="reponses deux"><button type="button" class="rep" data-a="precedente"' + (S.pos ? '' : ' disabled') + '><b>← Précédente</b></button>' +
        '<button type="button" class="rep plein" data-a="' + (S.retournee ? 'passer' : 'retourner') + '"><b>' + (S.retournee ? 'Suivante →' : 'Voir la réponse') + '</b></button></div>';
    } else if (!S.retournee) {
      html += '<div class="reponses une"><button type="button" class="rep plein" data-a="retourner"><b>Voir la réponse</b></button></div>';
    } else {
      var apres = noter(st, 3, now);
      html += '<div class="reponses"><button type="button" class="rep n1" data-a="note" data-v="1"><b>Je ne savais pas</b><small>Elle revient dans cette séance</small></button>' +
        '<button type="button" class="rep n2" data-a="note" data-v="2"><b>J’ai hésité</b><small>Elle revient demain</small></button>' +
        '<button type="button" class="rep n3" data-a="note" data-v="3"><b>Je savais</b><small>' + t('Elle revient ' + dansJours(apres.i)) + '</small></button></div>';
    }
    html += '<div class="seance-aide"><span>' + (libre ? 'Clavier : Espace, ← et →' : S.retournee ? 'Clavier : 1, 2 ou 3' : 'Clavier : Espace') + '</span>' +
      (S.annuler ? '<button type="button" class="lien" data-a="annuler">Annuler ma dernière réponse</button>' : '') + '</div></div>';
    app.innerHTML = html;
    if (document.activeElement && document.activeElement.blur) document.activeElement.blur();
    window.scrollTo(0, 0);
  }
  function retourner() {
    if (!S || !S.carte) return;
    if (S.retournee && S.mode !== 'libre') return;
    S.retournee = !S.retournee;
    rendreSeance();
  }
  function instantane() {
    var it = S.carte, k = it.p + '/' + it.c.i, auj = jourCle(), l = LIB[it.p];
    return { it: it, k: k, srs: D.srs[k] ? Object.assign({}, D.srs[k]) : null, file: S.file.slice(), rates: Object.assign({}, S.rates),
             fait: S.fait, vues: S.vues, premier: S.premier, hesite: S.hesite, hist: D.hist[auj] || 0,
             nouv: (D.nouv[auj] || {})[it.p] || 0, revoir: l && l.revoir ? localStorage.getItem(l.revoir) : null };
  }
  function repondre(note) {
    if (!S || !S.carte || !S.retournee || S.mode === 'libre') return;
    var it = S.carte, k = it.p + '/' + it.c.i, now = Date.now(), auj = jourCle();
    S.annuler = instantane();
    var avant = D.srs[k];
    D.srs[k] = noter(avant, note, now);
    if (!vue(avant)) { D.nouv[auj] = D.nouv[auj] || {}; D.nouv[auj][it.p] = (D.nouv[auj][it.p] || 0) + 1; }
    D.hist[auj] = (D.hist[auj] || 0) + 1;
    S.vues++;
    S.vuesC[k] = it.c;
    if (note === 1) { S.rates[k] = 1; S.file.splice(Math.min(RETOUR, S.file.length), 0, it); }
    else { S.fait++; if (note === 3 && !S.rates[k]) S.premier++; if (note === 2) S.hesite++; }
    synchroRevoir(it, note);
    sauver(); suivante();
  }
  function annuler() {
    if (!S || !S.annuler) return;
    var a = S.annuler, auj = jourCle(), l = LIB[a.it.p];
    if (a.srs) D.srs[a.k] = a.srs; else delete D.srs[a.k];
    D.hist[auj] = a.hist;
    if (D.nouv[auj]) D.nouv[auj][a.it.p] = a.nouv;
    if (l && l.revoir) { try { if (a.revoir == null) localStorage.removeItem(l.revoir); else localStorage.setItem(l.revoir, a.revoir); } catch (e) { /* rien */ } }
    S.file = a.file; S.rates = a.rates; S.fait = a.fait; S.vues = a.vues; S.premier = a.premier; S.hesite = a.hesite;
    S.carte = a.it; S.retournee = true; S.annuler = null;
    sauver(); rendreSeance();
  }
  function finSeance() {
    var libre = S.mode === 'libre';
    var duree = Math.max(1, Math.round((Date.now() - S.debut) / 60000));
    if (libre) {
      app.innerHTML = '<div class="seance"><div class="fin"><h1>Tu as tout parcouru</h1><p>' + t(pl(S.total, 'carte') + ' feuilletée' + (S.total > 1 ? 's' : '') + '. Rien n’a été noté : ta révision du jour ne change pas.') + '</p>' +
        '<div class="fin-actions"><button type="button" class="btn plein gros" data-a="quitter">Terminer</button><button type="button" class="btn gros" data-a="refaire">Recommencer</button></div></div></div>';
      return;
    }
    var ser = serie(), rates = Object.keys(S.rates), nP = rates.length, nH = S.hesite || 0, nS = S.premier;
    var lesIds = []; visibles().forEach(function (x) { lesIds = lesIds.concat(groupe(x)); });
    var prevP = prevision(S.ids), encore = S.ids.some(function (x) { return stats(x).nouv > 0; });
    /* Paquet suivant : celui de la suite (« Enchaîner mes paquets »), sinon le plus en retard des autres */
    var autres = (S.suite || []).concat(visibles()).filter(function (x, k, l) { return l.indexOf(x) === k && S.ids.indexOf(x) === -1 && paquet(x); });
    var suivant = null;
    autres.some(function (x) { var n = charges(groupe(x)) ? statsGroupe(x).due + quotaGroupe(x) : 0; if (n) { suivant = { id: x, n: n }; return true; } return false; });
    var aRevoir = rates.map(function (k) { return S.vuesC[k]; }).filter(Boolean).slice(0, 4);
    var p0 = paquet(S.ids[0]);
    app.innerHTML = '<div class="seance"><div class="fx-bilan"><div class="fx-bilan-g"><span class="sur">' + t('Séance terminée · ' + duree + ' min') + '</span>' +
      '<h1>' + t(pl(S.total, 'carte revue', 'cartes revues') + '. ' + (nP <= S.total / 4 ? 'Bien joué.' : 'C’est en les ratant qu’on les retient.')) + '</h1>' +
      '<p>' + t((ser > 1 ? 'Ta série passe à ' + ser + ' jours. ' : '') + (nP ? 'Les cartes ratées reviendront en premier demain.' : 'Aucune carte ratée : elles reviendront plus tard, de plus en plus espacées.')) + '</p>' +
      '<div class="fx-bilan-act">' + (suivant ? '<button type="button" class="btn plein gros" data-a="suivant" data-id="' + esc(suivant.id) + '">' + t('Paquet suivant : ' + nomCourt(paquet(suivant.id)) + ' · ' + pl(suivant.n, 'carte')) + '</button>' : '') +
      '<button type="button" class="btn gros' + (suivant ? '' : ' plein') + '" data-a="quitter">' + t(suivant ? 'Retour à mes flashcards' : 'Terminer') + '</button>' +
      (encore ? '<button type="button" class="lien" data-a="encore">10 nouvelles cartes de plus</button>' : '') + '</div></div>' +
      '<div class="fx-bilan-d"><div class="fx-bilan-n"><span><b class="v">' + nS + '</b><small>' + t(nS > 1 ? 'sues du premier coup' : 'sue du premier coup') + '</small></span>' +
      '<span><b class="h">' + nH + '</b><small>' + t('j’ai hésité') + '</small></span><span><b class="r">' + nP + '</b><small>' + t('pas sues du premier coup') + '</small></span></div>' +
      (aRevoir.length ? '<div class="fx-sep"></div><span class="fx-lab">' + t('À retravailler') + '</span><ul class="fx-bilan-l">' + aRevoir.map(function (c) {
        return '<li><b>' + t(c.r) + '</b><span>' + t(c.v.replace(/\n/g, ' · ')) + '</span></li>';
      }).join('') + '</ul>' : '') +
      '<div class="fx-sep"></div><span class="fx-bilan-dem">' + t(prevP[0] ? 'Demain dans ' + (S.ids.length > 1 || !p0 ? 'ce paquet' : '« ' + nomCourt(p0) + ' »') + ' : ' + pl(prevP[0], 'carte') + ' à revoir.' : 'Rien de prévu demain dans ce paquet : les cartes reviendront d’elles-mêmes au bon moment.') + '</span></div></div></div>';
  }
  function quitter() {
    var retour = S ? S.retour : '#';
    S = null;
    document.body.classList.remove('etude');
    if (!retour || retour === '#' || retour === '#seance') {
      history.replaceState(null, '', location.pathname + location.search);
      rendre();
    } else location.replace(retour);
    window.scrollTo(0, 0);
  }

  /* ─── Fenêtres et notifications ─── */
  var toastEl = null, toastMinuteur = 0;
  function toast(msg, bouton, action) {
    if (!toastEl) { toastEl = document.createElement('div'); toastEl.className = 'toast'; toastEl.setAttribute('role', 'status'); document.body.appendChild(toastEl); }
    toastEl.innerHTML = t(msg) + (bouton ? '<button type="button">' + t(bouton) + '</button>' : '');
    if (bouton) toastEl.querySelector('button').onclick = function () { toastEl.classList.remove('visible'); action(); };
    toastEl.classList.add('visible');
    clearTimeout(toastMinuteur);
    toastMinuteur = setTimeout(function () { toastEl.classList.remove('visible'); }, bouton ? 6000 : 3200);
  }
  function fenetre(titre, corps, boutons, auMontage) {
    var fond = document.createElement('div');
    fond.className = 'fenetre-fond';
    fond.innerHTML = '<div class="fenetre" role="dialog" aria-modal="true" aria-label="' + esc(titre) + '"><h2>' + t(titre) + '</h2>' + corps +
      '<div class="pied">' + boutons.map(function (b, k) { return '<button type="button" class="btn ' + (b.classe || '') + '" data-k="' + k + '">' + t(b.libelle) + '</button>'; }).join('') + '</div></div>';
    var avant = document.activeElement;
    function fermer() { fond.remove(); document.removeEventListener('keydown', clavier, true); if (avant && avant.focus) avant.focus(); }
    function clavier(e) { if (e.key === 'Escape') { e.stopPropagation(); fermer(); } }
    fond.addEventListener('click', function (e) {
      if (e.target === fond) return fermer();
      var b = e.target.closest('[data-k]');
      if (!b) return;
      var f = boutons[+b.getAttribute('data-k')];
      if (!f.action || f.action(fond.querySelector('.fenetre')) !== false) fermer();
    });
    document.addEventListener('keydown', clavier, true);
    document.body.appendChild(fond);
    var champ = fond.querySelector('input, textarea, select');
    (champ || fond.querySelector('.btn')).focus();
    if (auMontage) auMontage(fond.querySelector('.fenetre'));
    return fermer;
  }
  function confirmer(titre, texte, libelle, action) {
    fenetre(titre, '<p>' + t(texte) + '</p>', [{ libelle: 'Annuler' }, { libelle: libelle, classe: 'danger', action: action }]);
  }
  function annulable(msg) {
    var avant = JSON.stringify(D);
    return function () { toast(msg, 'Annuler', function () { D = JSON.parse(avant); sauver(); rendre(); }); };
  }

  /* ─── Paquets perso ─── */
  function nommer(q) {
    fenetre(q ? 'Renommer le paquet' : 'Créer un paquet',
      '<div class="champ"><label for="f-titre">Nom du paquet</label><input id="f-titre" maxlength="80" value="' + esc(q ? q.titre : '') + '" placeholder="Ex. Dates de la guerre froide, verbes irréguliers…"></div>',
      [{ libelle: 'Annuler' }, { libelle: q ? 'Enregistrer' : 'Créer', classe: 'plein', action: function (f) {
        var titre = f.querySelector('#f-titre').value.trim();
        if (!titre) { f.querySelector('#f-titre').focus(); return false; }
        if (q) { q.titre = titre; sauver(); rendre(); return; }
        q = { id: uid('p-'), titre: titre, cree: Date.now(), cartes: [] };
        D.perso.unshift(q); D.mes.unshift(q.id);
        sauver(); aller('paquet/' + q.id);
      } }],
      function (f) {
        f.querySelector('#f-titre').addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); f.querySelector('.btn.plein').click(); } });
      });
  }
  function lireListe(texte) {
    return texte.split(/\r?\n/).map(function (l) { return l.trim(); }).filter(Boolean).map(function (l) {
      var m = l.indexOf('\t') !== -1 ? l.split('\t') : l.indexOf(';') !== -1 ? l.split(';') : l.indexOf('|') !== -1 ? l.split('|') : l.split(/ [-=:] /);
      return { r: (m[0] || '').trim(), v: (m[1] || '').trim().replace(/<br\s*\/?>/gi, '\n'), x: m.slice(2).join(' ').trim() };
    }).filter(function (c) { return c.r && c.v; });
  }
  function importer(id) {
    var q = perso(id);
    fenetre('Coller une liste',
      '<p>' + t('Une carte par ligne : la question, puis la réponse, séparées par un point-virgule, une tabulation (copier-coller depuis un tableur) ou une barre |.') + '</p>' +
      '<div class="champ"><textarea id="f-liste" rows="9" placeholder="la frontière ; the border&#10;négocier ; to negotiate"></textarea></div><p id="f-apercu">0 carte détectée</p>',
      [{ libelle: 'Annuler' }, { libelle: 'Ajouter ces cartes', classe: 'plein', action: function (f) {
        var cs = lireListe(f.querySelector('#f-liste').value);
        if (!cs.length) { f.querySelector('#f-liste').focus(); return false; }
        var annul = annulable(pl(cs.length, 'carte') + ' ajoutée' + (cs.length > 1 ? 's' : '') + '.');
        cs.forEach(function (c) { q.cartes.push({ i: uid('c-'), r: c.r, v: c.v, x: c.x }); });
        sauver(); rendre(); annul();
      } }],
      function (f) {
        var zone = f.querySelector('#f-liste'), ap = f.querySelector('#f-apercu');
        zone.addEventListener('input', function () {
          var cs = lireListe(zone.value);
          ap.innerHTML = '<b>' + pl(cs.length, 'carte') + '</b> détectée' + (cs.length > 1 ? 's' : '') + (cs[0] ? typo(' : « ') + esc(cs[0].r) + ' » → « ' + esc(cs[0].v) + typo(' »') : '');
        });
      });
  }
  function telecharger(nom, contenu, type) {
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([contenu], { type: type + ';charset=utf-8' }));
    a.download = nom;
    document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }
  function restaurer() {
    var inp = document.createElement('input');
    inp.type = 'file'; inp.accept = '.json,application/json';
    inp.onchange = function () {
      var f = inp.files && inp.files[0];
      if (!f) return;
      var r = new FileReader();
      r.onload = function () {
        var d;
        try { d = JSON.parse(r.result); } catch (e) { d = null; }
        if (!d || d.v !== 1 || !Array.isArray(d.mes) || typeof d.srs !== 'object') { toast('Ce fichier n’est pas une sauvegarde de flashcards.'); return; }
        var annul = annulable('Sauvegarde restaurée et fusionnée.');
        (d.perso || []).forEach(function (q) {
          if (!q || !q.id || !Array.isArray(q.cartes)) return;
          var ici = perso(q.id);
          if (!ici) D.perso.push(q);
          else if (q.cartes.length >= ici.cartes.length) D.perso[D.perso.indexOf(ici)] = q;
        });
        d.mes.forEach(function (id) { if (!estMien(id) && (LIB[id] || perso(id))) D.mes.push(id); });
        Object.keys(d.srs || {}).forEach(function (k) { var a = d.srs[k], b = D.srs[k]; if (a && (!b || (a.n || 0) > (b.n || 0))) D.srs[k] = a; });
        Object.keys(d.ign || {}).forEach(function (k) { D.ign[k] = d.ign[k]; });
        Object.keys(d.hist || {}).forEach(function (k) { D.hist[k] = Math.max(D.hist[k] || 0, d.hist[k] || 0); });
        sauver(); rendre(); annul();
      };
      r.readAsText(f);
    };
    inp.click();
  }

  /* ─── Actions ─── */
  app.addEventListener('click', function (e) {
    var b = e.target.closest('[data-a]');
    if (!b || b.disabled || b.tagName === 'INPUT') return;
    var a = b.getAttribute('data-a'), id = b.getAttribute('data-id'), q, annul;
    switch (a) {
      case 'reviser': lancer(groupe(id), 'srs'); break;
      case 'enchainer':
        q = b.getAttribute('data-ids').split(',').filter(function (x) { return paquet(x); });
        if (!q.length) break;
        SUITE = q.slice(1); lancer(groupe(q[0]), 'srs'); break;
      case 'suivant':
        SUITE = (S && S.suite || []).filter(function (x) { return x !== id; });
        lancer(groupe(id), 'srs'); break;
      case 'matiere': filtreMat = b.getAttribute('data-m') || ''; rendre(); window.scrollTo(0, 0); break;
      case 'filtre': filtreListe = b.getAttribute('data-f'); limiteListe = 12; q = vueCourante.split('/'); if (paquet(q.slice(1).join('/'))) dessinerListe(paquet(q.slice(1).join('/'))); break;
      case 'avance': lancer(groupe(id), 'srs', 10); break;
      case 'libre': lancer(groupe(id), 'libre'); break;
      case 'creer': nommer(null); break;
      case 'renommer': nommer(perso(id)); break;
      case 'rythme': D.prefs.nouv = +b.getAttribute('data-v'); sauver(); rendre(); break;
      case 'ajouter':
        ajouterPaquet(id);
        sauver(); rendre(); toast('« ' + paquet(id).titre + ' » ajouté à tes paquets.'); break;
      case 'tout-ajouter':
        b.getAttribute('data-ids').split(',').forEach(function (x) { if (LIB[x] && !estMien(x)) ajouterPaquet(x); });
        sauver(); rendre(); toast('Paquets ajoutés à ta révision.'); break;
      case 'retirer':
        annul = annulable('« ' + paquet(id).titre + ' » retiré de tes paquets (ta progression est gardée).');
        D.mes = D.mes.filter(function (x) { return x !== id; });
        sauver(); rendre(); annul(); break;
      case 'importer': importer(id); break;
      case 'supprimer-paquet':
        q = perso(id);
        confirmer('Supprimer « ' + q.titre + ' » ?', 'Ses ' + pl(q.cartes.length, 'carte') + ' et leur progression seront effacées.', 'Supprimer', function () {
          annul = annulable('Paquet supprimé.');
          D.perso = D.perso.filter(function (x) { return x.id !== id; });
          D.mes = D.mes.filter(function (x) { return x !== id; });
          Object.keys(D.srs).forEach(function (k) { if (k.indexOf(id + '/') === 0) delete D.srs[k]; });
          sauver(); aller(''); annul();
        });
        break;
      case 'zero':
        confirmer('Recommencer ce paquet à zéro ?', 'Toutes ses cartes redeviennent « pas encore vues ».', 'Recommencer à zéro', function () {
          annul = annulable('Progression du paquet effacée.');
          Object.keys(D.srs).forEach(function (k) { if (k.indexOf(id + '/') === 0) delete D.srs[k]; });
          sauver(); rendre(); annul();
        });
        break;
      case 'modifier':
        var cid = b.getAttribute('data-c'), carte = perso(id).cartes.filter(function (c) { return c.i === cid; })[0];
        if (!carte) break;
        fenetre('Modifier la carte',
          '<div class="champ"><label for="m-r">Question</label><textarea id="m-r" rows="2">' + esc(carte.r) + '</textarea></div>' +
          '<div class="champ"><label for="m-v">Réponse</label><textarea id="m-v" rows="3">' + esc(carte.v) + '</textarea></div>',
          [{ libelle: 'Annuler' }, { libelle: 'Enregistrer', classe: 'plein', action: function (f) {
            var r = f.querySelector('#m-r').value.trim(), v = f.querySelector('#m-v').value.trim();
            if (!r || !v) return false;
            carte.r = r; carte.v = v;
            sauver(); dessinerListe(paquet(id));
          } }]);
        break;
      case 'supprimer-carte':
        q = perso(id);
        annul = annulable('Carte supprimée.');
        q.cartes = q.cartes.filter(function (c) { return c.i !== b.getAttribute('data-c'); });
        delete D.srs[id + '/' + b.getAttribute('data-c')];
        sauver(); rendre(); annul(); break;
      case 'plus': limiteListe = 100000; dessinerListe(paquet(id)); break;
      case 'parties-plus': partiesOuvertes = true; rendre(); break;
      case 'sauvegarde':
        telecharger('flashcards-ecg-prepa-' + jourCle() + '.json', JSON.stringify(D), 'application/json');
        break;
      case 'restaurer': restaurer(); break;
      case 'retourner': retourner(); break;
      case 'note': repondre(+b.getAttribute('data-v')); break;
      case 'passer': S.pos++; suivante(); break;
      case 'precedente': if (S.pos) { S.pos--; suivante(); } break;
      case 'annuler': annuler(); break;
      case 'quitter': quitter(); break;
      case 'encore': lancer(S.ids, 'srs', 10); break;
      case 'refaire': lancer(S.ids, S.mode); break;
    }
  });
  app.addEventListener('change', function (e) {
    var b = e.target;
    if (b.getAttribute('data-a') !== 'partie') return;
    var id = b.getAttribute('data-id'), p = paquet(id);
    var g = b.getAttribute('data-g');
    if (estVocab(id)) {
      var js = (D.prefs.jours[id] || []).filter(function (x) { return x !== g; });
      if (b.checked) js.push(g);
      D.prefs.jours[id] = js;
      sauver(); rendre(); return;
    }
    var ex = (D.prefs.exclues[id] || []).filter(function (x) { return x !== g; });
    if (!b.checked) ex.push(g);
    if (ex.length >= p.parties.length && !langueDuTheme(id)) { b.checked = true; toast('Garde au moins une partie.'); return; }
    if (ex.length) D.prefs.exclues[id] = ex; else delete D.prefs.exclues[id];
    sauver(); rendre();
  });
  app.addEventListener('input', function (e) {
    if (e.target.getAttribute('data-a') === 'chercher') {
      recherche = e.target.value;
      var h = vueCourante.split('/'), id = h[0] === 'paquet' ? h.slice(1).join('/') : h[0];
      if (paquet(id)) dessinerListe(paquet(id));
    }
  });
  app.addEventListener('submit', function (e) {
    var f = e.target;
    if (f.getAttribute('data-f') !== 'ajout') return;
    e.preventDefault();
    var q = perso(f.getAttribute('data-id'));
    var r = f.r.value.trim(), v = f.v.value.trim();
    if (!r || !v) return;
    q.cartes.push({ i: uid('c-'), r: r, v: v, x: '' });
    sauver(); rendre();
    var champ = document.getElementById('a-r');
    if (champ) champ.focus();
    toast('Carte ajoutée.');
  });
  app.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey) && e.target.closest('form[data-f="ajout"]')) {
      e.preventDefault();
      var f = e.target.closest('form');
      if (f.requestSubmit) f.requestSubmit(); else f.dispatchEvent(new Event('submit', { cancelable: true }));
    }
  });
  document.addEventListener('keydown', function (e) {
    if (!S || document.querySelector('.fenetre-fond') || e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.key === 'Escape') { e.preventDefault(); quitter(); return; }
    if (/INPUT|TEXTAREA|SELECT/.test(e.target.tagName) || !S.carte) return;
    if (S.mode === 'libre') {
      if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); retourner(); }
      else if (e.key === 'ArrowRight') { e.preventDefault(); S.pos++; suivante(); }
      else if (e.key === 'ArrowLeft' && S.pos) { e.preventDefault(); S.pos--; suivante(); }
      return;
    }
    if ((e.key === 'z' || e.key === 'Backspace') && S.annuler) { e.preventDefault(); annuler(); return; }
    if (!S.retournee) {
      if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); retourner(); }
      return;
    }
    if (/^[1-3]$/.test(e.key)) { e.preventDefault(); repondre(+e.key); }
  });

  if (!CATALOGUE.length) console.warn('[flashcards] catalogue introuvable (donnees/catalogue.js)');
  rendre();
  SYNC.synchroniser();
})();
