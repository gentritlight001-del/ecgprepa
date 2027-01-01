/* Espace flashcards d'ECG Prépa (flashcards/index.html).

   - Accueil : le paquet à réviser en premier, puis les autres. Chaque paquet se révise à part
     (anglais seul, HGG seule…), d'une traite (autant de cartes que le rythme choisi, ou la fin du paquet) : jamais de séance qui mélange plusieurs paquets.
   - Un paquet est fait de petits paquets (partie de chapitre, texte du jour, thème) que l'élève ouvre quand il
     les a travaillés ; fermé, un petit paquet ne donne aucune carte.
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
    return { id: q.id, perso: true, titre: q.titre, court: lt ? LIB[lt].court : parentEcrites(id) ? 'Ma carte' : '', matiere: lt || estVocab(parentEcrites(id)) ? 'langues' : 'perso', type: lt ? 'theme' : 'perso', annee: 0, parties: parts, n: q.cartes.length };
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
  /* Petits paquets ouverts d'un paquet (null : paquet perso, sans petits paquets). Langue : jours choisis. Thèmes : tous sauf
     ceux refermés. Chapitre : D.prefs.ouvertes ; tant que l'élève n'y a pas touché, les parties où il a déjà vu une carte. */
  function partiesChoisies(id) {
    if (estVocab(id)) { var j = D.prefs.jours[id]; return Array.isArray(j) ? j : []; }
    var p = paquet(id), ex = D.prefs.exclues[id], ouv = D.prefs.ouvertes[id];
    if (!p || !p.parties.length) return null;
    ex = Array.isArray(ex) ? ex : [];
    var vues = {};
    if (LIB[id] && !Array.isArray(ouv)) cartesDe(id).forEach(function (c) { if (vue(etat(id, c))) vues[c.g] = 1; });
    return p.parties.map(function (g) { return g.id; }).filter(function (g) {
      if (!LIB[id] || g === 'mes') return ex.indexOf(g) === -1;
      return Array.isArray(ouv) ? ouv.indexOf(g) !== -1 : ex.indexOf(g) === -1 && !!vues[g];
    });
  }
  function ouvrirPartie(id, g, oui) {
    var th = langueDuTheme(id), sans = function (l) { return (Array.isArray(l) ? l : []).filter(function (x) { return x !== g; }); };
    if (th || g === 'mes') {
      var ex = sans(D.prefs.exclues[id]);
      if (!oui) ex.push(g);
      if (ex.length) D.prefs.exclues[id] = ex; else delete D.prefs.exclues[id];
    } else {
      var l = sans(partiesChoisies(id)).filter(function (x) { return x !== 'mes'; });
      if (oui) l.push(g);
      D.prefs[estVocab(id) ? 'jours' : 'ouvertes'][id] = l;
    }
    if (oui && LIB[id] && !estMien(id)) D.mes.unshift(id);
  }
  /* Cartes retenues pour réviser : celles des petits paquets ouverts (ou d'un seul, g) */
  function selection(id, g) {
    var sel = partiesChoisies(id);
    return uniques(cartesDe(id).filter(function (c) { return (!sel || sel.indexOf(c.g) !== -1) && (g == null || c.g === g); }));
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
  function quota(ids, plus, g) {
    var q = {};
    ids.forEach(function (id) { q[id] = Math.min(stats(id, selection(id, g)).nouv, plus || nouvReste(id)); });
    return q;
  }
  /* Ordre d'arrivée des cartes jamais vues d'un paquet : d'abord celles des parties déjà commencées
     (une carte au moins vue), pour les finir, de la plus ancienne à la plus récente ; puis les parties
     neuves, dans l'ordre du paquet (langues : le jour le plus récent d'abord ; chapitres : partie I d'abord). */
  function ordreNouvelles(id, g) {
    var cs = selection(id, g), vues = {}, rang = {}, n = 0;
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
  var recherche = '', limiteListe = 12, partiesOuvertes = false, ecrire = false;

  function rendre() {
    var h = location.hash.replace(/^#/, '');
    try { h = decodeURIComponent(h); } catch (e) { /* tel quel */ }
    var morceaux = h.split('/'), v = morceaux[0], arg = morceaux.slice(1).join('/');
    document.body.classList.toggle('etude', v === 'seance' && !!S);
    if (v !== 'seance') S = null;
    if (h !== vueCourante) { recherche = ''; limiteListe = 12; partiesOuvertes = false; ecrire = false; filtreListe = 'toutes'; }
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
  /* ─── Langues : les cartes gardées après un thème (paquet perso « theme-<langue> », rempli par theme.js) font partie
     du paquet de la langue : même page, même séance (maquette « Un paquet de langue », décembre 2026). ─── */
  function langueDuTheme(id) { var m = /^theme-(.+)$/.exec(id || ''); return m && LIB[m[1]] ? m[1] : ''; }
  function themeDe(id) { return estVocab(id) && perso('theme-' + id) ? 'theme-' + id : ''; }
  /* Cartes écrites par l'élève dans un paquet prêt à l'emploi : paquet perso « ecrites-<paquet> », montré et révisé avec lui. */
  function parentEcrites(id) { var m = /^ecrites-(.+)$/.exec(id || ''); return m && LIB[m[1]] ? m[1] : ''; }
  function parentDe(id) { return langueDuTheme(id) || parentEcrites(id); }
  function groupe(id) { return [id].concat(themeDe(id) || [], LIB[id] && perso('ecrites-' + id) ? 'ecrites-' + id : []); }
  /* Paquets montrés à l'accueil : les cartes des thèmes sont rangées dans leur langue quand elle est dans « Mes paquets » */
  function visibles() { return D.mes.filter(function (id) { var l = langueDuTheme(id); return !parentEcrites(id) && !(l && estMien(l)); }); }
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
  /* ─── Les paquets dessinés comme des paquets de cartes (maquettes de décembre 2026) ─── */
  function image(p, grande) { var l = LIB[p.id]; var s = l && (grande ? (l.photo || l.img) : (l.img || l.photo)); return s ? '../' + s : ''; }
  function minutes(n) { return Math.max(1, Math.round(n / 3.5)); }
  function nomCourt(p) { return p.matiere === 'langues' ? p.court : titreCourt(p.titre, 28); }
  function matiereDe(p) { return p.perso ? 'perso' : p.matiere; }
  function nomMatiere(m) { return m === 'perso' ? 'Mes cartes' : MAT[m] ? MAT[m].nom : m; }
  /* Tranches de cartes sous un paquet : plus il y a de cartes à réviser, plus il est épais */
  function tranches(n) {
    var k = Math.max(2, Math.min(7, Math.round(n / 7))), o = [];
    for (var i = 1; i <= k; i++) o.push(i * 3 + 'px ' + i * 3 + 'px 0 ' + (i % 2 ? '#cfcab8' : '#e9e5d6'));
    return ' style="box-shadow:' + o.join(',') + '"';
  }
  function visuel(src, texte) {
    return src ? '<img src="' + esc(src) + '" alt="" loading="lazy">' : '<span class="pq-sans" aria-hidden="true">' + esc(texte) + '</span>';
  }
  /* Un paquet sans rien d'ouvert : que faire ? */
  function aOuvrir(id) { return !!LIB[id] && !statsGroupe(id).total; }

  /* ─── Accueil (maquette « Le paquet du moment ») ─── */
  function suggestions(n) {
    var an = {}, choisies = Array.isArray(D.prefs.langues) && D.prefs.langues.length ? D.prefs.langues : null;
    D.mes.forEach(function (id) { var l = LIB[id]; if (l && l.type === 'cours' && l.annee) an[l.annee] = (an[l.annee] || 0) + 1; });
    var annee = (an[2] || 0) > (an[1] || 0) ? 2 : 1, rang = {};
    return CATALOGUE.filter(function (p) {
      return !estMien(p.id) && (p.type !== 'vocabulaire' || !choisies || choisies.indexOf(p.id) !== -1);
    }).map(function (p, k) {
      var loin = p.type === 'cours' && p.annee && p.annee !== annee ? 1 : 0, c = p.matiere + loin;
      rang[c] = (rang[c] || 0) + 1;
      return { p: p, o: loin * 1000 + rang[c] * 50 + k / 100 };       // une matière après l'autre, l'année de l'élève d'abord
    }).sort(function (a, b) { return a.o - b.o; }).slice(0, n).map(function (x) { return x.p; });
  }
  function petitPaquet(x) {
    var p = x.p, vide = !x.n && aOuvrir(x.id);
    return '<a class="pq" href="#paquet/' + esc(x.id) + '"' + tranches(x.n) + '>' + visuel(image(p), (p.court || p.titre).slice(0, 2)) +
      '<b>' + t(p.matiere === 'langues' ? p.court : p.titre) + '</b><span class="pq-bas"><small>' + t(nomMatiere(matiereDe(p))) + '</small>' +
      (x.n ? '<em>' + x.n + '</em>' : '<small class="' + (vide ? 'go' : '') + '">' + (vide ? 'à ouvrir' : x.s.total ? 'à jour' : 'vide') + '</small>') + '</span></a>';
  }
  function propose(p) {
    return '<div class="pq pq-off"><a href="#paquet/' + esc(p.id) + '">' + visuel(image(p), p.court.slice(0, 2)) + '<b>' + t(p.matiere === 'langues' ? p.court : p.titre) + '</b></a>' +
      '<span class="pq-bas"><small>' + t(pl(p.n, 'carte')) + '</small><button type="button" data-a="ajouter" data-ouvrir="1" data-id="' + esc(p.id) + '" aria-label="' + esc(typo('Ajouter « ' + p.titre + ' »')) + '">' + ICO.plus + '</button></span></div>';
  }
  /* La carte la plus oubliée de tous les paquets ; tant qu'il n'y en a pas, une carte pour essayer */
  function carteOubliee(tous, essai) {
    var pire = null, lab = 'Celle que tu oublies le plus', droite = '';
    tous.forEach(function (x) {
      selection(x).forEach(function (c) { var st = etat(x, c); if (st && st.l && (!pire || st.l > pire.l)) pire = { c: c, l: st.l }; });
    });
    if (pire) droite = 'oubliée ' + (pire.l > 1 ? pire.l + ' fois' : 'une fois');
    else {
      var cs = essai ? cartesDe(essai).filter(function (c) { return c.r.length < 70 && c.v.length < 110; }) : [];
      if (!cs.length) return '';
      pire = { c: cs[Math.floor(debutJour(Date.now()) / JOUR) % cs.length] };
      lab = 'Une carte pour essayer'; droite = nomMatiere(matiereDe(paquet(essai)));
    }
    return '<section class="ac-carte ac-oubli"><div class="ac-haut"><span>' + lab + '</span><span>' + t(droite) + '</span></div>' +
      '<b class="ac-q">' + t(pire.c.r) + '</b><p class="ac-r" hidden>' + t(pire.c.v.replace(/\n/g, ' · ')) + '</p><button type="button" data-a="vu">Voir la réponse</button></section>';
  }
  function pageAccueil() {
    var ids = visibles(), tous = [], sug = suggestions(5);
    ids.forEach(function (id) { tous = tous.concat(groupe(id)); });
    var deCours = function (id) { return LIB[id] && LIB[id].type === 'cours'; };
    var essai = ids.filter(deCours)[0] || sug.map(function (p) { return p.id; }).filter(deCours)[0] || ids.filter(function (id) { return LIB[id]; })[0];
    avecCartes(essai ? tous.concat([essai]) : tous, function () {
      fil('');
      var infos = ids.map(function (id) {
        var s = statsGroupe(id), q = quotaGroupe(id);
        return { id: id, p: paquet(id), s: s, n: s.due + q, r: retard(id) };
      });
      var aFaire = infos.filter(function (x) { return x.n; }).sort(function (a, b) { return a.r === b.r ? b.n - a.n : a.r - b.r; });
      var reste = infos.filter(function (x) { return !x.n; }).sort(function (a, b) { return (aOuvrir(b.id) ? 1 : 0) - (aOuvrir(a.id) ? 1 : 0); });
      var rang = aFaire.concat(reste), un = rang[0], autres = rang.slice(1), total = 0, acq = 0;
      infos.forEach(function (x) { total += x.n; acq += x.s.a; });
      /* Le paquet du moment */
      var g;
      if (!un) {
        g = { img: image(LIB['humanite-cours1'] || CATALOGUE[0], true), k: 'Tes flashcards', h: 'Choisis tes premiers paquets', n: 20,
          p: 'Un chapitre à apprendre, ou les mots de tes textes de langue. Ce que tu sais revient de plus en plus rarement, ce que tu oublies revient vite.',
          b: '<a class="btn plein gros" href="#ajouter">' + t('Voir les ' + CATALOGUE.length + ' paquets') + '</a>' };
      } else {
        var p = un.p, lien = 'href="#paquet/' + esc(un.id) + '"';
        g = { img: image(p, true), init: (p.court || p.titre).slice(0, 2), h: p.matiere === 'langues' ? p.court : p.titre, n: un.n, k: un.n ? 'À réviser en premier' : etiquette(p) };
        if (un.n) { g.p = pl(un.n, 'carte') + ', environ ' + pl(minutes(un.n), 'minute'); g.b = '<button type="button" class="btn plein gros" data-a="reviser" data-id="' + esc(un.id) + '">Réviser ce paquet</button>'; }
        else if (aOuvrir(un.id)) {
          g.p = estVocab(un.id) ? 'Aucun texte choisi pour l’instant. Prends ceux que tu as travaillés, leurs mots entrent dans tes révisions.' : 'Aucune partie ouverte pour l’instant. Prends celles que tu as vues en cours, leurs cartes entrent dans tes révisions.';
          g.b = '<a class="btn plein gros" ' + lien + '>' + (estVocab(un.id) ? 'Choisir mes textes' : 'Choisir mes parties') + '</a>';
        } else if (!un.s.total) { g.p = 'Ce paquet est encore vide.'; g.b = '<a class="btn plein gros" ' + lien + '>Écrire mes cartes</a>'; }
        else { g.p = 'Rien à réviser aujourd’hui : tout est à jour.'; g.b = '<a class="btn gros" ' + lien + '>Ouvrir ce paquet</a>'; }
      }
      var droite = autres.slice(0, 4), manque = 4 - droite.length;
      if (!un) sug = sug.slice(0, 4);
      var haut = '<section class="ac-haut2"><div class="ac-un"><span class="pq-gros"' + tranches(g.n) + '>' + visuel(g.img, g.init) + '</span>' +
        '<div class="ac-txt"><span class="ac-k">' + t(g.k) + '</span><h1' + (g.h.length > 60 ? ' class="long"' : '') + '>' + t(g.h) + '</h1><p>' + t(g.p) + '</p><div>' + g.b + '</div></div></div>' +
        '<div class="ac-quatre">' + droite.map(petitPaquet).join('') + sug.slice(0, manque).map(propose).join('') + '</div></section>' +
        (autres.length > 4 ? '<div class="ac-suite">' + autres.slice(4).map(petitPaquet).join('') + '</div>' : '');
      /* La semaine */
      var ser = serie(), sem = '';
      for (var k = 6; k >= 0; k--) {
        var ms = plusJours(Date.now(), -k), fait = !!D.hist[jourCle(ms)];
        sem += '<span class="' + (fait ? 'fait' : k ? '' : 'auj') + '"><i></i>' + new Date(ms).toLocaleDateString('fr-FR', { weekday: 'narrow' }) + '</span>';
      }
      var r = rythme();
      app.innerHTML = '<div class="ac">' + haut +
        '<div class="ac-ligne"><span>' + t(total ? pl(total, 'carte') + ' aujourd’hui' + (infos.length > 1 ? ' dans tes ' + infos.length + ' paquets' : '') : 'Rien à réviser aujourd’hui') + '</span>' +
        '<span><a href="#ajouter">Ajouter un paquet</a><button type="button" data-a="creer">Créer mes cartes</button></span></div>' +
        '<div class="ac-bas"><section class="ac-carte"><div class="ac-ct"><h2>' + t(ser > 1 ? ser + ' jours de suite' : 'Cette semaine') + '</h2><span>' + t(acq ? pl(acq, 'carte acquise', 'cartes acquises') : 'aucune carte acquise') + '</span></div><div class="ac-sem">' + sem + '</div></section>' +
        carteOubliee(tous, essai) +
        '<section class="ac-carte"><div class="ac-ct"><h2>Mon rythme</h2><span>' + t('nouvelles cartes par jour') + '</span></div><div class="ac-rythme" role="group" aria-label="Mon rythme">' + RYTHMES.map(function (x) {
          return '<button type="button" data-a="rythme" data-v="' + x[0] + '" aria-pressed="' + (x[0] === r) + '"><b>' + x[1] + '</b><span>' + x[0] + '</span></button>';
        }).join('') + '</div></section></div></div>' +
        '<p class="sauvegarde"><span id="fc-synchro">' + t(texteSynchro(SYNC.etat())) + '</span> <button type="button" class="lien" data-a="sauvegarde">Télécharger une sauvegarde</button> · <button type="button" class="lien" data-a="restaurer">Restaurer</button></p>';
    });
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
      var nom = matiere === 'langues' ? 'Le vocabulaire des textes d’actualité' : (ANNEE[a] || MAT[matiere].nom) + ' · ' + pl(ps.length, ps[0].court.indexOf('Cours') === 0 ? 'cours' : 'chapitre', ps[0].court.indexOf('Cours') === 0 ? 'cours' : 'chapitres');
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
      '<p class="hero-txt">' + t('Choisis les chapitres que tu veux apprendre, puis ouvre leurs parties au fur et à mesure du cours.') + '</p>' +
      '<nav class="matieres" aria-label="Matières">' + MATIERES.map(function (m) {
        return parMat[m.id] ? '<a href="#ajouter/' + m.id + '" class="' + (m.id === matiere ? 'actif' : '') + '">' + m.nom + '</a>' : '<span>' + m.nom + ' · bientôt</span>';
      }).join('') + '</nav>' + html +
      '<div class="perso-bloc"><div><h3>Mes propres cartes</h3><p>' + t('Crée un paquet à toi : écris tes cartes une à une, ou colle une liste (une ligne par carte, la question puis la réponse).') + '</p></div>' +
      '<button type="button" class="btn clair" data-a="creer">Créer un paquet</button></div>';
  }

  /* ─── Page d'un paquet : un paquet fait de petits paquets (décembre 2026) ───
     Un petit paquet par partie de chapitre, par texte du jour ou par thème. L'élève l'ouvre quand il l'a travaillé ;
     fermé, il ne donne aucune carte à réviser. */
  var filtreListe = 'toutes';
  function pagePaquet(id) {
    var l = parentDe(id);
    if (l) { location.replace('#paquet/' + l); return; }     // cartes des thèmes, cartes écrites : dans leur paquet
    var p = paquet(id);
    if (!p) { aller(''); return; }
    avecCartes([id], function () { dessinerPaquet(paquet(id)); });
  }
  /* Cartes du jour rangées par petit paquet : la somme fait le total du paquet */
  function duJour(id) {
    var o = {}, fin = finJour(Date.now());
    selection(id).forEach(function (c) { var st = etat(id, c); if (vue(st) && st.d <= fin) o[c.g] = (o[c.g] || 0) + 1; });
    ordreNouvelles(id).slice(0, nouvReste(id)).forEach(function (c) { o[c.g] = (o[c.g] || 0) + 1; });
    return o;
  }
  function petit(id, g, ouvert, cs, n, img, mot) {
    var s = stats(id, cs), attrs = ' data-id="' + esc(id) + '" data-g="' + esc(g.id) + '"', titre = '<b>' + t(g.titre) + '</b>';
    var haut = img ? visuel(img) : g.sous ? '<span class="pt-num">' + t(g.sous) + '</span>' : '';
    if (!ouvert) return '<div class="pt"><div class="pt-c pt-off' + (img ? '' : ' sans') + '">' + haut + titre + '<span class="pt-bas"><small>' + t(pl(s.total, mot) + ', pas encore dans tes révisions') + '</small></span></div>' +
      '<div class="pt-act"><button type="button" class="btn" data-a="ouvrir"' + attrs + ' aria-label="' + esc(typo('Ouvrir « ' + g.titre + ' »')) + '">Ouvrir ce petit paquet</button></div></div>';
    var acq = mot === 'mot' ? 'acquis' : s.a > 1 ? 'acquises' : 'acquise';
    return '<div class="pt"><div class="pt-c' + (img ? '' : ' sans') + '"' + tranches(n || 7) + '>' + haut + titre + '<span class="pt-bas"><small>' + s.a + ' ' + acq + '<br>sur ' + s.total + '</small>' +
      (n ? '<span><em>' + n + '</em><small>à réviser</small></span>' : '<small>' + (s.nouv === s.total ? 'à commencer' : 'à jour') + '</small>') + '</span></div>' +
      '<div class="pt-act">' + (n || s.nouv ? '<button type="button" class="pt-rev" data-a="reviser-petit"' + attrs + '>Réviser ce petit paquet</button>' : '<span></span>') +
      '<button type="button" class="pt-ref" data-a="refermer"' + attrs + ' aria-label="' + esc(typo('Refermer « ' + g.titre + ' »')) + '">Refermer</button></div></div>';
  }
  function dessinerPaquet(p) {
    var id = p.id, ids = groupe(id), s = statsGroupe(id), n = s.due + quotaGroupe(id), vocab = estVocab(id), th = themeDe(id), mot = vocab ? 'mot' : 'carte', tot = 0;
    ids.forEach(function (x) { tot += uniques(cartesDe(x)).length; });
    fil(p.matiere === 'langues' ? p.court : p.titre);
    /* En-tête */
    var serieN = Math.min(rythme(), n), act = '', dit;
    if (n) {
      act = '<button type="button" class="btn plein gros" data-a="reviser" data-id="' + esc(id) + '">Réviser une série</button><small>' + t(pl(serieN, mot) + ', environ ' + minutes(serieN) + ' min') + '</small>';
      dit = pl(n, mot) + ' à réviser aujourd’hui';
    } else if (!s.total) dit = !tot ? 'Aucune carte pour l’instant' : vocab ? 'Ouvre les textes que tu as travaillés : leurs mots entrent dans tes révisions.' : 'Ouvre les parties que tu as vues en cours : leurs cartes entrent dans tes révisions.';
    else if (s.nouv) {
      act = '<button type="button" class="btn plein gros" data-a="avance" data-id="' + esc(id) + '">Prendre un peu d’avance</button><small>' + t(pl(Math.min(rythme(), s.nouv), 'nouvelle carte', 'nouvelles cartes')) + '</small>';
      dit = 'C’est tout pour aujourd’hui';
    } else dit = 'À jour : rien à réviser aujourd’hui';
    var lien = p.lien ? ' <a href="../' + esc(p.lien) + '">' + (p.type === 'cours' ? 'Ouvrir le cours' : 'Ouvrir les textes') + '</a>' : '';
    var haut = '<a class="retour pa-retour" href="#">← Mes paquets</a><section class="pa-tete"><span class="pq-gros"' + tranches(tot / 4) + '>' + visuel(image(p, true), (p.court || p.titre).slice(0, 2)) + '</span>' +
      '<div class="ac-txt"><span class="ac-k">' + t(etiquette(p).replace('Chapitre', 'chapitre').replace('· Cours', '· cours')) + '</span><h1' + (p.titre.length > 60 && !vocab ? ' class="long"' : '') + '>' + t(vocab ? p.court : p.titre) + '</h1><p>' + t(dit) + lien + '</p></div>' +
      (act ? '<div class="pa-act">' + act + '</div>' : '') + '</section>';
    /* Les petits paquets */
    var bloc = '', limite = partiesOuvertes ? 1000 : 6, ouvertes = partiesChoisies(id), jour = duJour(id), brutes = cartesDe(id);
    if (p.parties.length) {
      var avecImg = p.parties.some(function (g) { return g.img; });
      bloc = '<section class="bloc"><div class="bloc-tete"><h2>Les petits paquets</h2><p>' + t(vocab ? 'Un par texte. Ouvre ceux que tu as travaillés.' : 'Ouvre une partie quand tu l’as vue en cours.') + '</p></div><div class="pt-grille">' +
        p.parties.slice(0, limite).map(function (g) {
          var m = /^(I{1,3}|IV|VI{0,3}|IX|X)\s*[·.—-]\s*(.*)$/.exec(g.nom);
          var titre = vocab ? g.nom.replace(/^(Jour|Texte) \d+ · /, '') : m ? m[1] + '. ' + m[2] : g.nom;
          var img = g.img ? '../' + g.img : avecImg && g.id !== 'mes' ? image(p, true) : '';
          return petit(id, { id: g.id, titre: titre }, ouvertes.indexOf(g.id) !== -1, brutes.filter(function (c) { return c.g === g.id; }), jour[g.id] || 0, img, mot);
        }).join('') + '</div>' +
        (p.parties.length > limite ? '<button type="button" class="voir-plus" data-a="parties-plus">' + t('Voir les ' + (p.parties.length - limite) + ' autres') + '</button>' : '') + '</section>';
    }
    if (vocab) {
      var liste = '';
      if (th) {
        var pt = paquet(th), selT = partiesChoisies(th), bt = cartesDe(th), jt = duJour(th);
        liste = '<div class="pt-grille">' + pt.parties.map(function (g) {
          var cs = bt.filter(function (c) { return c.g === g.id; }), nf = cs.filter(function (c) { return c.f; }).length;
          return petit(th, { id: g.id, titre: g.nom, sous: nf ? pl(cs.length - nf, 'mot') + ' et ' + pl(nf, 'faute') : pl(cs.length, 'mot') }, !selT || selT.indexOf(g.id) !== -1, cs, jt[g.id] || 0, '', 'mot');
        }).join('') + '</div>';
      }
      bloc += '<section class="bloc"><div class="bloc-tete"><h2>Mes thèmes</h2><a class="pa-lien" href="themes.html#' + esc(id) + '">' + t('Tous mes thèmes d’' + p.court.toLowerCase()) + '</a></div>' +
        (liste || '<p class="pa-note">' + t('Les mots et les fautes que tu gardes après la correction d’un thème arrivent ici.') + '</p>') + '</section>';
    }
    var form = '<section class="bloc" id="ecrire"' + (p.perso || ecrire ? '' : ' hidden') + '><div class="bloc-tete"><h2>' + (vocab ? 'Écrire un mot' : 'Écrire une carte') + '</h2>' + (p.perso ? '<button type="button" class="lien" data-a="importer" data-id="' + esc(id) + '">Coller une liste</button>' : '') + '</div>' +
      '<form class="ajout-carte" data-f="ajout" data-id="' + esc(id) + '"><div class="champ"><label for="a-r">' + (vocab ? 'En français' : 'Question') + '</label><textarea id="a-r" name="r" rows="2" required></textarea></div>' +
      '<div class="champ"><label for="a-v">' + (vocab ? 'En ' + esc(p.court.toLowerCase()) : 'Réponse') + '</label><textarea id="a-v" name="v" rows="2" required></textarea></div><button type="submit" class="btn plein">Ajouter</button></form></section>';
    var bas = (p.perso ? '<button type="button" class="btn" data-a="renommer" data-id="' + esc(id) + '">Renommer</button>' : '') +
      (s.total - s.nouv ? '<button type="button" class="btn" data-a="zero" data-id="' + esc(id) + '">Recommencer à zéro</button>' : '') +
      (p.perso ? '<button type="button" class="btn danger" data-a="supprimer-paquet" data-id="' + esc(id) + '">Supprimer ce paquet</button>'
        : estMien(id) ? '<button type="button" class="btn danger" data-a="retirer" data-id="' + esc(id) + '">Retirer de mes paquets</button>'
        : '<button type="button" class="btn" data-a="ajouter" data-id="' + esc(id) + '">Ajouter à mes paquets</button>');
    app.innerHTML = '<div class="pa">' + haut + bloc + form +
      '<section class="bloc"><div class="bloc-tete"><h2 id="titre-liste">' + (tot ? (vocab ? 'Les mots' : 'Les cartes') : 'Aucune carte pour l’instant') + '</h2>' +
      (tot > 8 ? '<label class="chercher">' + ICO.loupe + '<input type="search" data-a="chercher" placeholder="' + (vocab ? 'Chercher un mot' : 'Chercher une carte') + '" aria-label="Chercher une carte" value="' + esc(recherche) + '"></label>' : '') + '</div>' +
      (tot ? '<div class="pa-outils"><div class="fx-filtres" id="filtres"></div><span>' + (s.total ? '<button type="button" class="pa-lien" data-a="libre" data-id="' + esc(id) + '">Parcourir sans noter</button>' : '') +
        (p.perso ? '' : '<button type="button" class="pa-lien" data-a="ecrire">' + (vocab ? 'Écrire un mot' : 'Écrire une carte') + '</button>') + '</span></div>' : '') + '<div id="liste"></div></section>' +
      '<section class="bas">' + bas + '</section></div>';
    dessinerListe(p);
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
    var id = p.id, toutes = listeDe(p), q = norme(recherche), vocab = estVocab(id) && themeDe(id), vocabId = estVocab(id);
    var filtres = [['toutes', 'Toutes', toutes]];
    var oubli = toutes.filter(function (x) { return x.st && x.st.l; }).sort(function (a, b) { return b.st.l - a.st.l; });
    if (vocab) {
      filtres.push(['textes', 'Textes d’actualité', toutes.filter(function (x) { return x.p === id; })]);
      filtres.push(['themes', 'Mes thèmes', toutes.filter(function (x) { return langueDuTheme(x.p); })]);
    }
    [['revoir', 'À revoir'], ['cours', 'En cours'], ['acquise', 'Acquises'], ['pas', 'Pas vues']].forEach(function (f) {
      var l = toutes.filter(function (x) { return etatDe(x.st) === f[0]; });
      if (l.length) filtres.push([f[0], f[1], l]);
    });
    if (oubli.length) filtres.push(['oubli', vocabId ? 'Ceux que j’oublie' : 'Celles que j’oublie', oubli]);
    if (!filtres.some(function (f) { return f[0] === filtreListe; })) filtreListe = 'toutes';
    var fbox = document.getElementById('filtres');
    if (fbox) fbox.innerHTML = filtres.map(function (f) {
      return '<button type="button" data-a="filtre" data-f="' + f[0] + '" class="' + (f[0] === filtreListe ? 'actif' : '') + '" aria-pressed="' + (f[0] === filtreListe) + '">' + t(f[1] + ' · ' + f[2].length) + '</button>';
    }).join('');
    var cs = filtres.filter(function (f) { return f[0] === filtreListe; })[0][2];
    if (q) cs = cs.filter(function (x) { return norme(x.c.r + ' ' + x.c.v + ' ' + (x.c.x || '')).indexOf(q) !== -1; });
    box.className = toutes.length ? 'fx-grille' : '';
    box.innerHTML = cs.slice(0, limiteListe).map(function (x) {
      var c = x.c, e = ETATS[etatDe(x.st)], deTheme = !!langueDuTheme(x.p), ecrite = !!parentEcrites(x.p);
      var g = ecrite ? (vocabId ? 'Mon mot' : 'Ma carte') : deTheme ? 'Thème · ' + titreCourt(titreTheme(id, c.g)) : estVocab(id) ? (function () { var y = p.parties.filter(function (z) { return z.id === c.g; })[0] || { nom: '' }; return (y.nom.match(/^Jour \d+/) || [''])[0] + (y.date ? ' · ' + dateCourte(new Date(y.date + 'T12:00:00').getTime()) : ''); })() : [c.g, c.s].filter(Boolean).join(' · ');
      var etiq = deTheme && c.f && e[1] === 'r' ? 'Faute · à revoir' : deTheme && c.f && e[1] !== 'a' ? 'Faute de thème' : e[0];
      var quand = vue(x.st) ? (e[1] === 'r' ? 'aujourd’hui' : retourDe(x.st).replace(/^Revient /, 'revient ')) : 'nouvelle';
      return '<div class="fx-mini"><span class="fx-mini-h"><span class="fx-g' + (deTheme ? ' th' : '') + '">' + t(g) + '</span><span class="fx-etat ' + (deTheme && c.f && e[1] !== 'a' ? 'f' : e[1]) + '">' + t(etiq) + '</span></span>' +
        '<b>' + t(c.r) + '</b><span>' + t(c.v.replace(/\n/g, ' · ')) + '</span><small>' + t('↻ ' + quand) + '</small>' +
        (p.perso || ecrite ? '<span class="outils"><button type="button" class="ico" data-a="modifier" data-id="' + esc(x.p) + '" data-c="' + esc(c.i) + '" aria-label="Modifier la carte">' + ICO.crayon + '</button>' +
          '<button type="button" class="ico" data-a="supprimer-carte" data-id="' + esc(x.p) + '" data-c="' + esc(c.i) + '" aria-label="Supprimer la carte">' + ICO.poubelle + '</button></span>' : '') + '</div>';
    }).join('') +
      (cs.length > limiteListe ? '<button type="button" class="voir-plus" data-a="plus" data-id="' + esc(id) + '">' + t('Voir les ' + pl(cs.length - limiteListe, 'autre carte', 'autres cartes')) + '</button>' : '') +
      (!cs.length && q ? '<p class="fc-vide">Aucune carte ne correspond.</p>' : '');
  }
  function titreCourt(s, n) { s = String(s || ''); n = n || 36; return s.length > n ? s.slice(0, n - 1).replace(/[\s,;:·]+\S*$/, '') + '…' : s; }

  /* ─── Séance ─── */
  /* Une série : autant de cartes que le rythme choisi (20, 30 ou 40), ou la fin du paquet. plus : nouvelles cartes en avance ; g : un seul petit paquet. */
  function lancer(ids, mode, plus, g) {
    ids = ids.filter(function (id) { return paquet(id); });
    if (mode === 'srs') ids.forEach(function (id) { if (!estMien(id)) { ajouterPaquet(id); D.mes.unshift(D.mes.pop()); sauver(); } });
    return chargerCartes(ids).then(function () {
      var fin = finJour(Date.now()), file = [];
      if (mode === 'libre') {
        ids.forEach(function (id) { selection(id).forEach(function (c) { file.push({ p: id, c: c }); }); });
      } else {
        var rev = [], nouv = [], Q = quota(ids, plus, g);
        ids.forEach(function (id) {
          var reste = Q[id] || 0;
          selection(id, g).forEach(function (c) {
            var st = etat(id, c);
            if (vue(st) && st.d <= fin) rev.push({ p: id, c: c, d: debutJour(st.d) });
          });
          ordreNouvelles(id, g).forEach(function (c) { if (reste > 0) { nouv.push({ p: id, c: c }); reste--; } });
        });
        melanger(rev);
        rev.sort(function (a, b) { return a.d - b.d; });        // les plus en retard d'abord
        if (ids.length > 1) melanger(nouv);
        var ratio = nouv.length ? rev.length / nouv.length : 0, r = 0;
        nouv.forEach(function (x, k) { var cible = Math.floor((k + 1) * ratio); while (r < cible && r < rev.length) file.push(rev[r++]); file.push(x); });
        while (r < rev.length) file.push(rev[r++]);
        file = file.slice(0, rythme());
      }
      if (!file.length) { toast(mode === 'libre' ? 'Aucune carte dans ce paquet.' : 'Rien à revoir pour l’instant.'); return; }
      var p0 = paquet(ids[0]);
      S = { ids: ids, mode: mode, file: file, pos: 0, total: file.length, fait: 0, vues: 0, premier: 0, hesite: 0, rates: {}, vuesC: {}, debut: Date.now(),
            g: g, carte: null, retournee: false, annuler: null, titre: p0.matiere === 'langues' ? p0.court : p0.titre,
            retour: (S && S.retour) || location.hash || '#' };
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
    var prevP = prevision(S.ids), reste = 0, nouvelles = 0;
    S.ids.forEach(function (x) { var sx = stats(x, selection(x, S.g)); reste += sx.due + Math.min(sx.nouv, nouvReste(x)); nouvelles += sx.nouv; });
    /* Ce paquet est fini pour aujourd'hui : on propose le suivant */
    var autres = reste ? [] : visibles().filter(function (x) { return S.ids.indexOf(x) === -1 && paquet(x); });
    var suivant = null;
    autres.some(function (x) { var n = charges(groupe(x)) ? statsGroupe(x).due + quotaGroupe(x) : 0; if (n) { suivant = { id: x, n: n }; return true; } return false; });
    var aRevoir = rates.map(function (k) { return S.vuesC[k]; }).filter(Boolean).slice(0, 4);
    var p0 = paquet(S.ids[0]);
    app.innerHTML = '<div class="seance"><div class="fx-bilan"><div class="fx-bilan-g"><span class="sur">' + t('Série terminée · ' + duree + ' min') + '</span>' +
      '<h1>' + t(pl(S.total, 'carte revue', 'cartes revues') + '. ' + (nP <= S.total / 4 ? 'Bien joué.' : 'C’est en les ratant qu’on les retient.')) + '</h1>' +
      '<p>' + t((ser > 1 ? 'Ta série passe à ' + ser + ' jours. ' : '') + (nP ? 'Les cartes ratées reviendront en premier demain.' : 'Aucune carte ratée : elles reviendront plus tard, de plus en plus espacées.')) + '</p>' +
      '<div class="fx-bilan-act">' + (reste ? '<button type="button" class="btn plein gros" data-a="refaire">' + t(reste >= rythme() ? 'Encore ' + rythme() + ' cartes' : 'Les ' + (reste > 1 ? reste + ' dernières cartes' : 'dernière carte')) + '</button>' : suivant ? '<button type="button" class="btn plein gros" data-a="suivant" data-id="' + esc(suivant.id) + '">' + t('Paquet suivant : ' + nomCourt(paquet(suivant.id)) + ' · ' + pl(suivant.n, 'carte')) + '</button>' : '') +
      '<button type="button" class="btn gros' + (reste || suivant ? '' : ' plein') + '" data-a="quitter">' + t(reste || suivant ? 'M’arrêter là' : 'Terminer') + '</button>' +
      (!reste && nouvelles ? '<button type="button" class="lien" data-a="encore">' + t(pl(Math.min(rythme(), nouvelles), 'nouvelle carte', 'nouvelles cartes') + ' de plus') + '</button>' : '') + '</div></div>' +
      '<div class="fx-bilan-d"><div class="fx-bilan-n"><span><b class="v">' + nS + '</b><small>' + t(nS > 1 ? 'sues du premier coup' : 'sue du premier coup') + '</small></span>' +
      '<span><b class="h">' + nH + '</b><small>' + t('j’ai hésité') + '</small></span><span><b class="r">' + nP + '</b><small>' + t('pas sues du premier coup') + '</small></span></div>' +
      (aRevoir.length ? '<div class="fx-sep"></div><span class="fx-lab">' + t('À retravailler') + '</span><ul class="fx-bilan-l">' + aRevoir.map(function (c) {
        return '<li><b>' + t(c.r) + '</b><span>' + t(c.v.replace(/\n/g, ' · ')) + '</span></li>';
      }).join('') + '</ul>' : '') +
      '<div class="fx-sep"></div><span class="fx-bilan-dem">' + t(reste ? 'Encore ' + pl(reste, 'carte') + ' aujourd’hui ' + (S.g != null ? 'dans ce petit paquet.' : 'dans ce paquet.') : prevP[0] ? 'Demain dans ' + (S.ids.length > 1 || !p0 ? 'ce paquet' : '« ' + nomCourt(p0) + ' »') + ' : ' + pl(prevP[0], 'carte') + ' à revoir.' : 'Rien de prévu demain dans ce paquet : les cartes reviendront d’elles-mêmes au bon moment.') + '</span></div></div></div>';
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
      case 'suivant':
        lancer(groupe(id), 'srs'); break;
      case 'reviser-petit':
        q = b.getAttribute('data-g');
        lancer([id], 'srs', stats(id, selection(id, q)).due + quota([id], 0, q)[id] ? 0 : rythme(), q); break;
      case 'ouvrir': case 'refermer':
        ouvrirPartie(id, b.getAttribute('data-g'), a === 'ouvrir'); sauver(); rendre();
        q = [].filter.call(app.querySelectorAll('.pt-act [data-g]'), function (x) { return x.getAttribute('data-id') === id && x.getAttribute('data-g') === b.getAttribute('data-g'); })[0];
        if (q) q.focus({ preventScroll: true });
        break;
      case 'vu':
        q = b.parentNode.querySelector('.ac-r'); q.hidden = !q.hidden;
        b.parentNode.querySelector('.ac-q').hidden = !q.hidden;
        b.textContent = q.hidden ? 'Voir la réponse' : 'Revoir la question'; break;
      case 'ecrire':
        ecrire = true; q = document.getElementById('ecrire'); q.hidden = false; q.scrollIntoView({ block: 'center' }); document.getElementById('a-r').focus({ preventScroll: true }); break;
      case 'filtre': filtreListe = b.getAttribute('data-f'); limiteListe = 12; q = vueCourante.split('/'); if (paquet(q.slice(1).join('/'))) dessinerListe(paquet(q.slice(1).join('/'))); break;
      case 'avance': lancer(groupe(id), 'srs', rythme()); break;
      case 'libre': lancer(groupe(id), 'libre'); break;
      case 'creer': nommer(null); break;
      case 'renommer': nommer(perso(id)); break;
      case 'rythme': D.prefs.nouv = +b.getAttribute('data-v'); sauver(); rendre(); break;
      case 'ajouter':
        ajouterPaquet(id);
        sauver(); if (b.getAttribute('data-ouvrir')) aller('paquet/' + id); else rendre();
        toast('« ' + paquet(id).titre + ' » ajouté.' + (estVocab(id) ? '' : ' Ouvre les parties que tu as vues en cours.')); break;
      case 'tout-ajouter':
        b.getAttribute('data-ids').split(',').forEach(function (x) { if (LIB[x] && !estMien(x)) ajouterPaquet(x); });
        sauver(); rendre(); toast('Paquets ajoutés. Ouvre leurs parties quand tu les as vues en cours.'); break;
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
          if (LIB[id] && !estVocab(id)) D.prefs.ouvertes[id] = partiesChoisies(id).filter(function (x) { return x !== 'mes'; });   // les parties restent ouvertes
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
            sauver(); rendre();
          } }]);
        break;
      case 'supprimer-carte':
        q = perso(id);
        annul = annulable('Carte supprimée.');
        q.cartes = q.cartes.filter(function (c) { return c.i !== b.getAttribute('data-c'); });
        if (!q.cartes.length && parentEcrites(id)) { D.perso.splice(D.perso.indexOf(q), 1); D.mes = D.mes.filter(function (x) { return x !== id; }); }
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
      case 'encore': lancer(S.ids, 'srs', rythme(), S.g); break;
      case 'refaire': lancer(S.ids, S.mode, 0, S.g); break;
    }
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
    var id = f.getAttribute('data-id'), q = perso(id) || perso('ecrites-' + id);
    var r = f.r.value.trim(), v = f.v.value.trim();
    if (!r || !v) return;
    if (!q) {       // première carte écrite dans un paquet prêt à l'emploi
      q = { id: 'ecrites-' + id, titre: 'Mes cartes · ' + LIB[id].titre, cree: Date.now(), cartes: [] };
      D.perso.push(q); D.mes.push(q.id);
      if (!estMien(id)) D.mes.unshift(id);
    }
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
