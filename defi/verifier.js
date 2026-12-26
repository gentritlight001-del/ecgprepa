/* Contrôle d'une question du défi avant son enregistrement (mes-defis.html, et node). Renvoie la liste des problèmes. */
(function (g) {
  'use strict';
  function txt(x) { return typeof x === 'string' && x.trim() !== ''; }
  function num(x) { return typeof x === 'number' && isFinite(x); }
  g.ECGDefiVerifier = function (q) {
    var p = [], c = q.contenu || {}, r = q.reponse || {}, x = q.explication || {}, n;
    function si(k, m) { if (k) p.push(m); }
    function bon(l) { si(!(Number.isInteger(r.bon) && r.bon >= 0 && r.bon < (l || []).length), 'La bonne réponse n’existe pas dans la liste.'); }
    si(!(q.rang >= 1 && q.rang <= 5), 'Numéro de question incorrect.');
    si(q.option && !(q.rang === 2 && /^(hgg|esh)$/.test(q.option)) && !(q.rang === 5 && /^(espagnol|allemand)$/.test(q.option)), 'Version inconnue : hgg ou esh à la question 2, espagnol ou allemand à la question 5.');
    si(!txt(q.matiere), 'Matière manquante.');
    si(!txt(c.question), 'Question vide.');
    si(!txt(Array.isArray(x.texte) ? x.texte.join('') : x.texte), 'Explication vide.');
    si(x.carte && !(txt(x.carte.r) && txt(x.carte.v)), 'Carte de révision incomplète.');
    si(/\u2014/.test(JSON.stringify(q)), 'Tiret cadratin dans le texte.');
    [c.image, x.image].forEach(function (i) { si(i && !(txt(i.src) && txt(i.alt)), 'Image sans adresse ou sans description.'); });
    if (q.type === 'choix') { si(!(Array.isArray(c.choix) && c.choix.length >= 2 && c.choix.length <= 5), 'Il faut 2 à 5 choix.'); bon(c.choix); }
    else if (q.type === 'carte') { si(!(num(r.lon) && num(r.lat) && num(r.rayon) && txt(r.nom)), 'Lieu incomplet.'); si(!(Array.isArray(c.centre) && c.centre.length === 2 && num(c.echelle)), 'Cadrage de la carte incomplet.'); }
    else if (q.type === 'erreur') { si(!(txt(c.depart) && Array.isArray(c.lignes) && c.lignes.length >= 2), 'Calcul incomplet.'); bon(c.lignes); si(!(Array.isArray(r.correction) && r.correction.length), 'Correction manquante.'); }
    else if (q.type === 'ordre') { n = (c.elements || []).length; si(n < 3 || n > 5, 'Il faut 3 à 5 éléments.'); si((r.ordre || []).slice().sort().join() !== Array.apply(null, Array(n)).map(function (_, i) { return i; }).join(), 'Ordre incorrect.'); si((r.ordre || []).every(function (v, i) { return v === i; }), 'Les éléments sont déjà dans le bon ordre.'); si(r.dates && r.dates.length !== n, 'Une date par élément.'); }
    else if (q.type === 'nombre') { si(!(num(c.min) && num(c.max) && num(r.valeur) && num(r.tolerance)), 'Nombres manquants.'); si(!(r.valeur > c.min && r.valeur < c.max), 'La réponse sort de la réglette.'); si(num(c.pas) && Math.abs(Math.round((r.valeur - c.min) / c.pas) * c.pas + c.min - r.valeur) > Math.abs(r.valeur) * r.tolerance + 1e-9, 'La réglette ne peut pas tomber sur une réponse juste.'); si(num(c.depart) && Math.abs(c.depart - r.valeur) <= Math.abs(r.valeur) * r.tolerance, 'La réglette part déjà sur la réponse.'); }
    else if (q.type === 'mot') { si(!(Array.isArray(r.accepte) && r.accepte.length), 'Réponse manquante.'); var t = (c.longueurs || []).join(); si(!(r.accepte || []).some(function (a) { return a.split(/\s+/).map(function (m) { return m.replace(/[^\p{L}\p{N}]/gu, '').length; }).join() === t; }), 'Le nombre de cases ne correspond à aucune réponse.'); }
    else if (q.type === 'trou') { si(!txt(c.phrase) || c.phrase.split('___').length !== 2, 'La phrase doit contenir ___ une fois.'); bon(c.mots); }
    else if (q.type === 'courbe') si(['offre', 'demande'].indexOf(r.courbe) === -1 || ['gauche', 'droite'].indexOf(r.sens) === -1, 'Courbe ou sens manquant.');
    else p.push('Forme de question inconnue.');
    return p;
  };
})(typeof window !== 'undefined' ? window : globalThis);
