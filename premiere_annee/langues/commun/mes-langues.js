/* Mes langues : les langues que l'élève étudie (en général deux), choisies une fois et gardées avec son compte
   (D.prefs.langues, synchronisé par flashcards/synchro.js quand la page le charge ; sinon localStorage). Les langues
   non choisies sont cachées de la page commune « Les langues au quotidien » et de l'espace commun des thèmes.
   Tant que rien n'est choisi, les trois langues s'affichent et la page propose le choix. CSS : mes-langues.css. */
(function () {
  'use strict';
  var TOUTES = ['anglais', 'espagnol', 'allemand'];
  var INFO = {
    anglais: { Nom: 'Anglais', natif: 'English', de: 'd’anglais', c: '#6c8cff', cl: '#9db4ff' },
    espagnol: { Nom: 'Espagnol', natif: 'Español', de: 'd’espagnol', c: '#ef5a5f', cl: '#ff9a9d' },
    allemand: { Nom: 'Allemand', natif: 'Deutsch', de: 'd’allemand', c: '#e8b931', cl: '#f3d27a' }
  };
  var CLE = 'ecg-mes-langues';
  function propre(l) { return Array.isArray(l) ? TOUTES.filter(function (x) { return l.indexOf(x) !== -1; }) : null; }
  function sync() { return window.ECGFlashSync || null; }
  function lire() {
    var S = sync(), D = S && S.charger && S.charger(), l = D && D.prefs && propre(D.prefs.langues);
    if (l && l.length) return l;
    try { l = propre(JSON.parse(localStorage.getItem(CLE) || 'null')); } catch (e) { l = null; }
    return l && l.length ? l : null;
  }
  function ecrire(l) {
    l = propre(l) || [];
    try { localStorage.setItem(CLE, JSON.stringify(l)); } catch (e) { /* stockage indisponible */ }
    var S = sync();
    if (S && S.charger) {
      var D = S.charger() || S.neuf();
      D.prefs = D.prefs || {};
      D.prefs.langues = l;
      S.enregistrer(D);
      if (S.synchroniser) S.synchroniser();
    }
  }
  /* Langues à afficher : celles de l'élève, sinon toutes */
  function visibles() { return lire() || TOUTES.slice(); }

  var ouvert = false, brouillon = null;
  function panneau() {
    var l = lire();
    if (l && !ouvert) {
      return '<div class="ml-barre"><span>Mes langues</span>' + l.map(function (x) { return '<b style="--c:' + INFO[x].c + '"><i></i>' + INFO[x].Nom + '</b>'; }).join('') +
        '<button type="button" data-ml="ouvrir">Modifier</button></div>';
    }
    var sel = brouillon || l || [];
    return '<section class="ml-choix" aria-label="Choisir mes langues"><div class="ml-txt"><b>Quelles langues étudies-tu&nbsp;?</b>' +
      '<span>En général deux. Les autres disparaissent de ces pages&nbsp;; tu peux changer quand tu veux.</span></div>' +
      '<div class="ml-boutons" role="group" aria-label="Mes langues">' + TOUTES.map(function (x) {
        var on = sel.indexOf(x) !== -1;
        return '<button type="button" data-ml-l="' + x + '" aria-pressed="' + on + '" style="--c:' + INFO[x].c + '"><i></i>' + INFO[x].Nom + '<small>' + INFO[x].natif + '</small></button>';
      }).join('') + '</div><button type="button" class="ml-ok" data-ml="ok"' + (sel.length ? '' : ' disabled') + '>Valider</button></section>';
  }
  /* Branche les boutons du panneau dans racine ; rafraichir() redessine la page après un choix */
  function brancher(racine, rafraichir) {
    racine.addEventListener('click', function (e) {
      var b = e.target.closest('[data-ml],[data-ml-l]');
      if (!b || !racine.contains(b)) return;
      if (b.hasAttribute('data-ml-l')) {
        var x = b.getAttribute('data-ml-l');
        brouillon = (brouillon || lire() || []).slice();
        var i = brouillon.indexOf(x);
        if (i === -1) brouillon.push(x); else brouillon.splice(i, 1);
        rafraichir();
      } else if (b.getAttribute('data-ml') === 'ouvrir') { ouvert = true; brouillon = lire(); rafraichir(); }
      else if (b.getAttribute('data-ml') === 'ok') {
        var choix = brouillon || lire() || [];
        if (!choix.length) return;
        ecrire(choix); ouvert = false; brouillon = null; rafraichir();
      }
    });
  }
  window.ECGMesLangues = { TOUTES: TOUTES, INFO: INFO, lire: lire, ecrire: ecrire, visibles: visibles, panneau: panneau, brancher: brancher };
})();
