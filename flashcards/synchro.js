/* Synchronisation de l'espace flashcards entre les appareils d'un élève.

   La progression (objet D de flashcards.js : paquets, cartes perso, dates de retour…) est gardée
   dans le navigateur (localStorage « ecg-flashcards:v1:<e-mail> », lu aussi par auth.js) ET dans
   la table Supabase « flashcards » (une ligne par élève, supabase/flashcards-synchro.sql).

   Fusion clé par clé : l'objet est « aplati » (mes/<paquet>, srs/<carte>, perso/<paquet>…) et chaque
   clé garde l'heure de sa dernière modification (D.tps). À chaque synchronisation, la version la plus
   récente de chaque clé l'emporte, des deux côtés ; une suppression est une modification comme une
   autre. On peut donc réviser hors ligne sur un appareil puis sur un autre : rien ne se perd.
   Les heures sont posées par enregistrer(), qui compare l'objet à son dernier état connu : les pages
   n'ont rien d'autre à faire que d'appeler enregistrer() après chaque changement.

   ECGFlashSync.charger()        → D lu dans le navigateur (null s'il n'y en a pas)
   ECGFlashSync.neuf()           → D vide
   ECGFlashSync.enregistrer(D)   → écrit D dans le navigateur, puis l'envoie (quelques secondes après)
   ECGFlashSync.synchroniser()   → Promise : fusionne navigateur et compte tout de suite
   ECGFlashSync.surChangement(f) → f(D) quand une synchronisation a changé les données locales
   ECGFlashSync.compte           → { total, paquets: { <id>: n } } : cartes à revoir aujourd'hui (null avant calcul) ;
                                   événement « ecg:flashcards » sur document quand il change. Seul calcul du site.
   ECGFlashSync.surEtat(f)       → f(etat) : 'non-connecte', 'en-cours', 'ok', 'hors-ligne' */
(function () {
  'use strict';
  if (window.ECGFlashSync) return;

  var ICI = (document.currentScript && document.currentScript.src || '').replace(/[^\/]*$/, '');
  var TABLE = 'flashcards';
  var DELAI = 3000;          // envoi groupé quelques secondes après la dernière modification

  function utilisateur() {
    try { return (window.ECGAuth && window.ECGAuth.current && window.ECGAuth.current()) || null; } catch (e) { return null; }
  }
  function cle() {
    var u = utilisateur();
    return 'ecg-flashcards:v1' + (u && u.email ? ':' + u.email : '');
  }
  function neuf() {
    return { v: 1, mes: [], perso: [], srs: {}, ign: {}, hist: {}, nouv: {},
             prefs: { nouv: 30, r2: 1, parties: {}, exclues: {}, ouvertes: {}, jours: {}, sens: {}, saisie: {} } };
  }
  function objet(x) { return x && typeof x === 'object' && !Array.isArray(x); }

  /* ─── Aplatir / reconstruire ─── */
  function aplatir(D) {
    var o = {};
    if (!objet(D)) return o;
    (Array.isArray(D.mes) ? D.mes : []).forEach(function (id, k) { o['mes/' + id] = k; });
    (Array.isArray(D.perso) ? D.perso : []).forEach(function (p) { if (p && p.id) o['perso/' + p.id] = p; });
    ['srs', 'ign', 'hist'].forEach(function (n) {
      if (objet(D[n])) Object.keys(D[n]).forEach(function (k) { if (D[n][k] != null) o[n + '/' + k] = D[n][k]; });
    });
    if (objet(D.nouv)) Object.keys(D.nouv).forEach(function (j) {
      if (objet(D.nouv[j])) Object.keys(D.nouv[j]).forEach(function (p) { o['nouv/' + j + '/' + p] = D.nouv[j][p]; });
    });
    if (objet(D.prefs)) Object.keys(D.prefs).forEach(function (k) {
      var v = D.prefs[k];
      if (objet(v)) Object.keys(v).forEach(function (s) { o['po/' + k + '/' + s] = v[s]; });
      else if (v != null) o['p/' + k] = v;
    });
    return o;
  }
  function reconstruire(o) {
    var D = neuf(), mes = [];
    D.prefs = { parties: {}, exclues: {}, ouvertes: {}, jours: {}, sens: {}, saisie: {} };
    Object.keys(o).forEach(function (k) {
      var i = k.indexOf('/'), type = k.slice(0, i), reste = k.slice(i + 1), v = o[k], j;
      if (type === 'mes') mes.push([v, reste]);
      else if (type === 'perso') D.perso.push(v);
      else if (type === 'srs' || type === 'ign' || type === 'hist') D[type][reste] = v;
      else if (type === 'nouv') { j = reste.indexOf('/'); (D.nouv[reste.slice(0, j)] = D.nouv[reste.slice(0, j)] || {})[reste.slice(j + 1)] = v; }
      else if (type === 'po') { j = reste.indexOf('/'); (D.prefs[reste.slice(0, j)] = D.prefs[reste.slice(0, j)] || {})[reste.slice(j + 1)] = v; }
      else if (type === 'p') D.prefs[reste] = v;
    });
    if (D.prefs.nouv == null) D.prefs.nouv = 30;
    D.mes = mes.sort(function (a, b) { return (a[0] - b[0]) || (a[1] < b[1] ? -1 : 1); }).map(function (x) { return x[1]; });
    D.perso.sort(function (a, b) { return (b.cree || 0) - (a.cree || 0); });
    return D;
  }
  function memes(a, b) { return JSON.stringify(a) === JSON.stringify(b); }

  /* Fusion de deux versions { f: aplati, t: heures } : la plus récente gagne, clé par clé. */
  function fusionner(A, B) {
    var f = {}, t = {}, vues = {};
    [A.f, A.t, B.f, B.t].forEach(function (m) { Object.keys(m).forEach(function (k) { vues[k] = 1; }); });
    Object.keys(vues).forEach(function (k) {
      var ta = A.t[k] || 0, tb = B.t[k] || 0, ina = k in A.f, inb = k in B.f, type = k.slice(0, k.indexOf('/'));
      var tps = Math.max(ta, tb);
      if (tps) t[k] = tps;
      if (type === 'hist' && (ina || inb)) { f[k] = Math.max(+A.f[k] || 0, +B.f[k] || 0); return; }  // compteur de la série
      if (type === 'nouv' && ina && inb) { f[k] = Math.max(+A.f[k] || 0, +B.f[k] || 0); return; }    // nouvelles cartes du jour
      var cote;
      if (ta !== tb) cote = ta > tb ? 'a' : 'b';
      else if (ina && inb) {
        cote = 'a';
        if (type === 'srs') {        // anciennes données sans heure : la carte la plus révisée
          var x = A.f[k] || {}, y = B.f[k] || {};
          if ((y.n || 0) > (x.n || 0) || ((y.n || 0) === (x.n || 0) && (y.d || 0) > (x.d || 0))) cote = 'b';
        }
      } else cote = ina ? 'a' : 'b';
      if (cote === 'a' && ina) f[k] = A.f[k];
      else if (cote === 'b' && inb) f[k] = B.f[k];
    });
    return { f: f, t: t };
  }

  /* ─── Remise à zéro des langues (22 décembre 2026) ───
     Les anciens textes du jour ont été supprimés : la progression des cartes d'anglais, d'espagnol et d'allemand
     enregistrée avant RAZ est effacée, dans le navigateur comme dans le compte. Chaque clé effacée prend l'heure
     RAZ : une vieille copie sur un autre appareil ne peut pas la ramener. Rien d'autre n'est touché (autres matières,
     paquets perso, thèmes, favoris, série de jours). Renvoie true si quelque chose a été effacé. */
  var RAZ = 1797945108000, RAZ_LANGUES = { anglais: 1, espagnol: 1, allemand: 1 };
  function remettreAZero(D) {
    if (!objet(D)) return false;
    var t = objet(D.tps) ? D.tps : {}, fait = false;
    function effacer(o, k, cleTps) {
      if ((t[cleTps] || 0) >= RAZ) return;
      delete o[k]; t[cleTps] = RAZ; fait = true;
    }
    ['srs', 'ign'].forEach(function (n) {
      if (objet(D[n])) Object.keys(D[n]).forEach(function (k) {
        if (RAZ_LANGUES[k.split('/')[0]] === 1) effacer(D[n], k, n + '/' + k);
      });
    });
    if (objet(D.nouv)) Object.keys(D.nouv).forEach(function (j) {
      if (objet(D.nouv[j])) Object.keys(D.nouv[j]).forEach(function (p) {
        if (RAZ_LANGUES[p] === 1) effacer(D.nouv[j], p, 'nouv/' + j + '/' + p);
      });
    });
    if (sansDefi(D, t)) fait = true;
    if (fait) D.tps = t;
    return fait;
  }
  /* Paquet « Mes erreurs du défi », créé tout seul du 26 au 29 décembre 2026 puis supprimé à la demande du propriétaire :
     ses cartes (« <jour>-<rang> ») sont effacées partout ; une carte écrite dedans par l'élève resterait, avec le paquet. */
  function sansDefi(D, t) {
    var ID = 'defi-erreurs', auto = /^\d{4}-\d\d-\d\d-\d$/, fait = false, reste = false;
    function oter(o, k, cleTps) { delete o[k]; t[cleTps] = (t[cleTps] || 0) + 1; fait = true; }
    function dater(k) { t[k] = (t[k] || 0) + 1; fait = true; }
    if (Array.isArray(D.perso)) D.perso = D.perso.filter(function (p) {
      if (!p || p.id !== ID) return true;
      var c = Array.isArray(p.cartes) ? p.cartes : [], g = c.filter(function (x) { return x && !auto.test(x.i); });
      if (g.length !== c.length || !g.length) dater('perso/' + ID);
      p.cartes = g; reste = g.length > 0;
      return reste;
    });
    ['srs', 'ign'].forEach(function (n) {
      if (objet(D[n])) Object.keys(D[n]).forEach(function (k) {
        if (k.indexOf(ID + '/') === 0 && auto.test(k.slice(ID.length + 1))) oter(D[n], k, n + '/' + k);
      });
    });
    if (reste) return fait;
    if (Array.isArray(D.mes) && D.mes.indexOf(ID) !== -1) { D.mes = D.mes.filter(function (x) { return x !== ID; }); dater('mes/' + ID); }
    return fait;
  }

  /* ─── Navigateur ─── */
  var ETAT = { cle: null, dernier: {}, t: {} };
  function lireLocal() {
    var d;
    try { d = JSON.parse(localStorage.getItem(cle()) || 'null'); } catch (e) { return null; }
    if (!objet(d)) return null;
    if (remettreAZero(d)) {
      ecrireLocal(d);
      try { Object.keys(RAZ_LANGUES).forEach(function (l) { localStorage.removeItem('ecg-' + l + '-quotidien-a-revoir'); }); } catch (e) { /* rien */ }
    }
    return d;
  }
  function adopter(D) {        // D devient l'état de référence (rien de neuf à horodater)
    ETAT.cle = cle();
    ETAT.dernier = aplatir(D);
    ETAT.t = D && objet(D.tps) ? Object.assign({}, D.tps) : {};
  }
  function ecrireLocal(D) {
    try { localStorage.setItem(cle(), JSON.stringify(D)); recompter(); return true; } catch (e) { return false; }
  }
  function charger() {
    var D = lireLocal();
    adopter(D);
    return D;
  }
  function horodater(D) {
    if (ETAT.cle !== cle()) adopter(lireLocal());
    var f = aplatir(D), now = Date.now(), change = false;
    Object.keys(f).forEach(function (k) {
      if (!(k in ETAT.dernier) || !memes(f[k], ETAT.dernier[k])) { ETAT.t[k] = now; change = true; }
    });
    Object.keys(ETAT.dernier).forEach(function (k) { if (!(k in f)) { ETAT.t[k] = now; change = true; } });
    ETAT.dernier = f;
    D.tps = Object.assign({}, ETAT.t);
    return change;
  }
  var minuteur = 0;
  function enregistrer(D) {
    var change = horodater(D);
    var ok = ecrireLocal(D);
    if (change) { clearTimeout(minuteur); minuteur = setTimeout(synchroniser, DELAI); }
    return ok;
  }

  /* ─── Compte (Supabase) ─── */
  var ecouteurs = [], ecouteursEtat = [], etatCourant = 'en-cours';
  function annoncer(e) { etatCourant = e; ecouteursEtat.forEach(function (f) { try { f(e); } catch (x) { /* rien */ } }); }
  function client() {
    if (!window.ECGAuth || !window.ECGAuth.client) return Promise.reject(new Error('auth absente'));
    return window.ECGAuth.client();
  }
  var enCours = null, encore = false;
  function synchroniser() {
    clearTimeout(minuteur);
    if (enCours) { encore = true; return enCours; }
    if (!utilisateur()) { annoncer('non-connecte'); return Promise.resolve(null); }
    annoncer('en-cours');
    var c, uid;
    enCours = client().then(function (cl) {
      c = cl;
      return c.auth.getSession();
    }).then(function (r) {
      var s = r && r.data && r.data.session;
      if (!s || !s.user) throw new Error('non-connecte');
      uid = s.user.id;
      return c.from(TABLE).select('donnees').eq('utilisateur', uid).maybeSingle();
    }).then(function (r) {
      if (r.error) throw r.error;
      var distant = r.data && objet(r.data.donnees) ? r.data.donnees : null;
      var nettoye = remettreAZero(distant);     // à renvoyer au compte même si rien d'autre n'a changé
      var local = lireLocal();
      if (!local && !distant) return null;      // rien nulle part : pas de ligne vide à créer
      if (ETAT.cle !== cle()) adopter(local);
      var A = { f: aplatir(local), t: local && objet(local.tps) ? local.tps : {} };
      var B = { f: aplatir(distant), t: distant && objet(distant.tps) ? distant.tps : {} };
      var M = fusionner(A, B);
      var D = reconstruire(M.f);
      D.tps = M.t;
      var localChange = !local || !memes(M.f, A.f);
      var distantChange = !distant || nettoye || !memes(M.f, B.f) || !memes(M.t, B.t);
      if (localChange || !memes(M.t, A.t)) {
        if (local) Object.keys(local).forEach(function (k) { if (!(k in D)) D[k] = local[k]; });
        ecrireLocal(D);
        adopter(D);
      }
      if (localChange) ecouteurs.forEach(function (f) { try { f(D); } catch (x) { console.warn('[flashcards]', x); } });
      if (!distantChange) return null;
      var envoi = Object.assign({}, D);
      return c.from(TABLE).upsert({ utilisateur: uid, donnees: envoi, maj: new Date().toISOString() }).then(function (w) {
        if (w.error) throw w.error;
      });
    }).then(function () {
      recompter();
      annoncer('ok');
    }, function (e) {
      annoncer(e && e.message === 'non-connecte' ? 'non-connecte' : 'hors-ligne');
      if (!(e && e.message === 'non-connecte')) console.warn('[flashcards] synchronisation impossible :', e && (e.message || e));
    }).then(function () {
      enCours = null;
      if (encore) { encore = false; return synchroniser(); }
    });
    return enCours;
  }

  /* Retour sur l'onglet : on reprend ce qui a pu être fait sur un autre appareil. Départ : on envoie. */
  var dernierRetour = 0;
  document.addEventListener('visibilitychange', function () {
    if (document.visibilityState === 'hidden') { if (minuteur) synchroniser(); return; }
    if (Date.now() - dernierRetour > 15000) { dernierRetour = Date.now(); synchroniser(); }
  });
  window.addEventListener('online', function () { synchroniser(); });

  /* Paquets de langues : jours cochés (D.prefs.jours[<langue>]). Un nouveau texte n'y entre que si l'élève le
     coche (dans l'espace, ou avec le bouton sous « Mémoriser » de sa page). Conversion des anciens réglages :
     jours cochés (prefs.parties) gardés tels quels ; jours décochés (prefs.exclues, 12 novembre 2026) : les autres,
     sauf ceux sortis après ce réglage ; paquet sans réglage : tous les jours sortis avant aujourd'hui. */
  function deux(n) { return (n < 10 ? '0' : '') + n; }
  function jourCle(ms) { var d = new Date(ms == null ? Date.now() : ms); return d.getFullYear() + '-' + deux(d.getMonth() + 1) + '-' + deux(d.getDate()); }
  function migrer(d, catalogue) {
    if (!objet(d)) return d;
    if (!objet(d.prefs)) d.prefs = neuf().prefs;
    ['parties', 'exclues', 'ouvertes', 'jours'].forEach(function (k) { if (!objet(d.prefs[k])) d.prefs[k] = {}; });
    var auj = jourCle(), mes = Array.isArray(d.mes) ? d.mes : [];
    (catalogue || []).forEach(function (l) {
      var id = l.id;
      if (l.type !== 'vocabulaire' || Array.isArray(d.prefs.jours[id])) return;
      var ids = (l.parties || []).map(function (g) { return g.id; });
      var sel = d.prefs.parties[id], ex = d.prefs.exclues[id], j = null;
      if (Array.isArray(sel) && sel.length) j = sel.filter(function (g) { return ids.indexOf(g) !== -1; });
      else if (Array.isArray(ex)) {
        var t = objet(d.tps) && d.tps['po/exclues/' + id], lim = t ? jourCle(t) : null;
        j = ids.filter(function (g) { return ex.indexOf(g) === -1 && (lim ? g <= lim : g < auj); });
      } else if (mes.indexOf(id) !== -1) j = ids.filter(function (g) { return g < auj; });
      if (j) d.prefs.jours[id] = j;
      delete d.prefs.parties[id];
      delete d.prefs.exclues[id];
    });
    return d;
  }

  /* ─── Cartes à revoir aujourd'hui ───
     Même règle que la page des flashcards (stats de flashcards.js) : seulement les cartes qui existent encore, dans un
     paquet de l'élève et une partie cochée. Les cartes d'un thème comptent avec leur langue, celles
     écrites par l'élève dans un paquet prêt à l'emploi avec ce paquet. donnees/cartes.json (écrit
     par outils/flashcards.py) donne les cartes de chaque paquet. */
  var INDEX = null;
  function chargerIndex() {
    if (!INDEX) INDEX = fetch(ICI + 'donnees/cartes.json', { cache: 'no-cache' }).then(function (r) {
      if (!r.ok) throw new Error('cartes.json ' + r.status);
      return r.json();
    }).catch(function (e) { INDEX = null; throw e; });
    return INDEX;
  }
  function cartesEcrites(lien) {      // « + Ma carte » d'un chapitre
    var ids = [];
    try {
      for (var k = 0; k < localStorage.length; k++) {
        var c = localStorage.key(k);
        if (!c || c.indexOf('ecg-hl:v1:') !== 0) continue;
        var p = c.slice(10);
        try { p = decodeURIComponent(p); } catch (e) { /* tel quel */ }
        if (p.replace(/^\/+/, '').replace(/\.html$/, '') !== lien.replace(/\.html$/, '')) continue;
        var d = JSON.parse(localStorage.getItem(c) || 'null'), cs = d && d.sheet && d.sheet.cards;
        (Array.isArray(cs) ? cs : []).forEach(function (x) { if (x && x.q && x.a) ids.push('m-' + x.id); });
      }
    } catch (e) { /* stockage indisponible */ }
    return ids;
  }
  function calculer(D, index) {
    var o = { total: 0, paquets: {} };
    if (!objet(D)) return o;
    D = migrer(JSON.parse(JSON.stringify(D)), index);
    var lib = {}, fin = new Date(), srs = objet(D.srs) ? D.srs : {}, ign = objet(D.ign) ? D.ign : {};
    fin.setHours(23, 59, 59, 999); fin = fin.getTime();
    index.forEach(function (l) { lib[l.id] = l; });
    var mes = (Array.isArray(D.mes) ? D.mes : []).slice(), perso = {};
    (Array.isArray(D.perso) ? D.perso : []).forEach(function (p) {
      if (p && p.id) { perso[p.id] = p; if (mes.indexOf(p.id) === -1) mes.push(p.id); }
    });
    mes.forEach(function (id) {
      var l = lib[id], q = perso[id], parties, ex = D.prefs.exclues[id], th = /^theme-(.+)$/.exec(id), pere = th || /^ecrites-(.+)$/.exec(id), vus = {}, n = 0;
      ex = Array.isArray(ex) ? ex : [];
      if (pere && !th && mes.indexOf(pere[1]) === -1) return;     // cartes écrites dans un paquet retiré
      function hors(g) { return ex.indexOf(g.id) === -1; }
      if (l && l.type === 'vocabulaire') {
        var j = D.prefs.jours[id] || [];
        parties = l.parties.filter(function (g) { return j.indexOf(g.id) !== -1; });
      } else if (l) {
        var toutes = l.parties.concat([{ id: 'mes', c: cartesEcrites(l.lien) }]);
        var ouv = D.prefs.ouvertes[id];     // parties ouvertes ; sans ce réglage, celles déjà commencées (cartes vues)
        parties = toutes.filter(function (g) { return g.id !== 'mes' && Array.isArray(ouv) ? ouv.indexOf(g.id) !== -1 : hors(g); });
      } else if (q) {
        parties = (Array.isArray(q.cartes) ? q.cartes : []).map(function (c) {
          var m = /(\d{4})(\d{2})(\d{2})/.exec(c.i || '');
          return { id: c.th || (m ? m[1] + '-' + m[2] + '-' + m[3] : ''), c: [c.i] };
        });
        if (th && lib[th[1]]) parties = parties.filter(hors);
      } else return;
      parties.forEach(function (g) {
        g.c.forEach(function (i) {
          var k = id + '/' + i, st = srs[k];
          if (vus[i] || ign[k]) return;
          vus[i] = 1;
          if (st && st.s && st.d <= fin) n++;
        });
      });
      var cible = pere && lib[pere[1]] && mes.indexOf(pere[1]) !== -1 ? pere[1] : id;
      o.paquets[cible] = (o.paquets[cible] || 0) + n;
      o.total += n;
    });
    return o;
  }
  var attente = 0;
  function recompter() {      // regroupé : plusieurs écritures de suite ne font qu'un calcul
    clearTimeout(attente);
    attente = setTimeout(function () {
      if (!utilisateur()) return;
      chargerIndex().then(function (index) {
        var c = calculer(lireLocal(), index);
        if (memes(c, window.ECGFlashSync.compte)) return;
        window.ECGFlashSync.compte = c;
        document.dispatchEvent(new CustomEvent('ecg:flashcards', { detail: c }));
      }).catch(function (e) { console.warn('[flashcards] compteur :', e && (e.message || e)); });
    }, 50);
  }
  window.addEventListener('storage', function (e) { if (e.key === cle()) recompter(); });   // révision dans un autre onglet

  window.ECGFlashSync = {
    compte: null,
    recompter: recompter,
    _calculer: calculer,
    migrer: migrer,
    cle: cle,
    neuf: neuf,
    charger: charger,
    enregistrer: enregistrer,
    synchroniser: synchroniser,
    adopter: adopter,
    surChangement: function (f) { ecouteurs.push(f); },
    surEtat: function (f) { ecouteursEtat.push(f); f(etatCourant); },
    etat: function () { return etatCourant; },
    _fusionner: fusionner, _aplatir: aplatir, _reconstruire: reconstruire
  };
  recompter();
})();
