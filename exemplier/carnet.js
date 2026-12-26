/* Le carnet de « Mon exemplier » : thèmes de départ et sauvegarde. Utilisé par mon-exemplier.html et exemplier/garder.js.

   Gardé avec les flashcards (flashcards/synchro.js), dans D.prefs.exemplier, une clé par thème et une clé par exemple pour
   que deux appareils ne s'écrasent pas :
     « t:<matière>:<thème> »            → { n: nom, q: mots cherchés, k: thème d'anglais tout prêt, o: ordre }
     « e:<matière>:<thème>:<exemple> »  → { id, n: idée choisie, p / f: textes réécrits, note, moi: exemple de l'élève, o: ordre… }

   ECGExemplier.lire() → { cg: [thème], hgg: [], en: [] }, thème = { id, n, q, k, ex: [exemple] } ; .garder(carnet) enregistre. */
(function () {
  'use strict';
  if (window.ECGExemplier) return;
  var MATS = ['cg', 'hgg', 'en'];
  var THEMES = { cg: [['La guerre', 'guerre'], ['La technique et l’IA', 'technique machine'], ['L’État et le pouvoir', 'état pouvoir'], ['La justice', 'justice'], ['La liberté', 'liberté'], ['Le bonheur', 'bonheur'], ['Le travail', 'travail'], ['L’art', 'art'], ['La mémoire et l’oubli', 'mémoire'], ['La mort', 'mort'], ['L’amour et les autres', 'amour'], ['L’animal et la nature', 'animal nature'], ['Le corps', 'corps'], ['Le racisme et l’égalité', 'racisme égalité'], ['Le mensonge et la vérité', 'vérité mensonge'], ['Le langage', 'langage']],
    hgg: [['La puissance', 'puissance'], ['Les mers', 'mers détroit'], ['Les frontières', 'frontières'], ['La guerre aujourd’hui', 'guerre conflits'], ['La mondialisation', 'mondialisation'], ['L’énergie', 'énergie pétrole'], ['Le développement', 'développement inégalités'], ['Les migrations', 'migrations'], ['La Chine et les États-Unis', 'Chine États-Unis'], ['Démocraties et dictatures', 'démocratie dictature'], ['Le climat et l’eau', 'climat eau'], ['L’Europe', 'Europe']] };
  var INVITE = 'ecg-flashcards:v1';
  function membre() { try { return !!(window.ECGAuth && ECGAuth.current && ECGAuth.current()); } catch (e) { return false; } }
  function donnees() { var S = window.ECGFlashSync; return S ? S.charger() || S.neuf() : null; }
  /* Un visiteur qui crée son compte retrouve le carnet commencé sans compte. */
  function reprendre(D) {
    if (!membre() || D.prefs && D.prefs.exemplier && Object.keys(D.prefs.exemplier).length) return;
    try {
      var A = JSON.parse(localStorage.getItem(INVITE) || 'null'), o = A && A.prefs && A.prefs.exemplier;
      if (!o || !Object.keys(o).length) return;
      D.prefs = D.prefs || {}; D.prefs.exemplier = o; window.ECGFlashSync.enregistrer(D);
      delete A.prefs.exemplier; localStorage.setItem(INVITE, JSON.stringify(A));
    } catch (e) { /* stockage indisponible */ }
  }
  function lire() {
    var r = { cg: [], hgg: [], en: [] }, D = donnees(), par = {}; if (!D) return r; reprendre(D);
    var o = D.prefs && D.prefs.exemplier || {}, ks = Object.keys(o);
    ks.forEach(function (k) { var m = k.match(/^t:(cg|hgg|en):([^:]+)$/), v = o[k]; if (!m || !v) return; var th = { id: m[2], n: v.n, q: v.q, k: v.k, o: v.o || 0, ex: [] }; par[m[1] + ':' + m[2]] = th; r[m[1]].push(th); });
    ks.forEach(function (k) { var m = k.match(/^e:(cg|hgg|en):([^:]+):/), th = m && par[m[1] + ':' + m[2]]; if (th && o[k]) th.ex.push(Object.assign({}, o[k])); });
    MATS.forEach(function (m) { r[m].sort(ordre); r[m].forEach(function (th) { th.ex.sort(ordre); }); });
    return r;
  }
  function ordre(a, b) { return (a.o || 0) - (b.o || 0); }
  function garder(C) {
    var S = window.ECGFlashSync, D = donnees(), o = {}; if (!D) return false;
    MATS.forEach(function (m) { C[m].forEach(function (th) {
      if (!th.id) th.id = nouvelId(); if (!th.o) th.o = Date.now() + C[m].indexOf(th);
      o['t:' + m + ':' + th.id] = propre({ n: th.n, q: th.q, k: th.k, o: th.o });
      th.ex.forEach(function (e, i) { if (!e.o) e.o = Date.now() + i; o['e:' + m + ':' + th.id + ':' + e.id] = propre(e); });
    }); });
    D.prefs = D.prefs || {}; D.prefs.exemplier = o; return S.enregistrer(D);
  }
  function propre(x) { return JSON.parse(JSON.stringify(x)); }
  function nouvelId() { return Date.now().toString(36) + Math.random().toString(36).slice(2, 6); }
  window.ECGExemplier = { THEMES: THEMES, lire: lire, garder: garder, membre: membre, nouvelId: nouvelId };
})();
