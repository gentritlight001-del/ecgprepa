/* Liste des thèmes du jour (flashcards/theme.html), du plus récent au plus ancien. Une entrée par thème, ajoutée
   EN TÊTE à chaque nouveau thème (voir CLAUDE.md, « Thème du jour ») : date, titre (le même que dans le fichier
   du thème), média des phrases (media), identifiants des cartes du paquet employées dans le thème, nombre de mots
   nouveaux (aides).
   Chargé avec ?v=<minute> (cache de Cloudflare, voir CLAUDE.md). */
window.ECG_THEMES = {
  anglais: [
    { date: "2026-12-24", titre: "Catherine Pollard nommée à la tête de l'ONU par intérim", phrases: 5, media: "franceinfo",
      cartes: ["549e320c98", "81105a6063", "df55340f75"], aides: 8 },
    { date: "2026-12-21", titre: "Thaïlande : plus de 120 migrants sur une île déserte", phrases: 5, media: "franceinfo",
      cartes: ["e64bd1705c"], aides: 8 },
    { date: "2026-12-20", titre: "Au Chili, une mine de cuivre arrêtée après une pollution", phrases: 5, media: "Le Figaro",
      cartes: [], aides: 8 },
    { date: "2026-12-19", titre: "Un militaire coupable d'avoir parié sur la chute de Maduro", phrases: 5, media: "franceinfo",
      cartes: ["ddb9b687cc", "6ada058eb0"], aides: 8 },
    { date: "2026-11-29", titre: "Refoulée par le Costa Rica, Francesca Albanese part pour le Mexique", phrases: 5, media: "Le Monde",
      cartes: ["e64bd1705c"], aides: 7 }
  ],
  espagnol: [
    { date: "2026-12-24", titre: "Pérou : au moins 61 morts dans une coulée de boue", phrases: 5, media: "Le Monde",
      cartes: [], aides: 8 }
  ],
  allemand: [
    { date: "2026-12-24", titre: "L'UE et Israël s'accordent sur une feuille de route", phrases: 5, media: "Le Monde",
      cartes: [], aides: 8 }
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
