/* Liste des thèmes du jour (flashcards/theme.html), du plus récent au plus ancien. Une entrée par thème, ajoutée
   EN TÊTE à chaque nouveau thème (voir CLAUDE.md, « Thème du jour ») : date, titre (le même que dans le fichier
   du thème), média des phrases (media), identifiants des cartes du paquet employées dans le thème, nombre de mots
   nouveaux (aides).
   Chargé avec ?v=<minute> (cache de Cloudflare, voir CLAUDE.md). */
window.ECG_THEMES = {
  anglais: [
    { date: "2026-12-31", titre: "Trump impose des droits de douane de 15 % sur le cuivre", phrases: 5, media: "franceinfo",
      cartes: ["38d67c95f5"], aides: 11 }
  ],
  espagnol: [
    { date: "2026-12-31", titre: "Espagne : Feijóo chargé de former un gouvernement", phrases: 5, media: "franceinfo",
      cartes: ["9c309f21f6"], aides: 10 }
  ],
  allemand: [
    { date: "2026-12-31", titre: "Allemagne : vers la fin des feux d'artifice du Nouvel An ?", phrases: 5, media: "franceinfo",
      cartes: [], aides: 15 }
  ]
};

/* Un thème daté d'un jour à venir n'est pas encore publié : ECG_THEMES ne garde que les thèmes du jour et des jours
   passés (date de l'appareil de l'élève), pour toutes les pages qui lisent ce fichier. La liste complète reste dans
   ECG_THEMES_TOUS (outils/theme-controle.py). Une adresse theme.html#anglais/<date> ouvre quand même un thème à venir. */
(function () {
  var d = new Date(), j = d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2);
  var tous = window.ECG_THEMES, publies = {};
  Object.keys(tous).forEach(function (k) { publies[k] = tous[k].filter(function (x) { return x.date <= j; }); });
  window.ECG_THEMES_TOUS = tous;
  window.ECG_THEMES = publies;
})();
