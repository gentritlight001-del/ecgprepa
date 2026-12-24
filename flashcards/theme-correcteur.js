/* Moteur de correction du thème du jour (flashcards/theme.html).

   Aucune IA : la traduction de l'élève est comparée, morceau par morceau, au corrigé écrit d'avance
   (flashcards/themes/<langue>/<date>.js). Chaque morceau a ses points, ses bonnes tournures (`ok`, expressions
   régulières écrites en minuscules, sans accents ni ponctuation, nombres en chiffres, orthographe américaine)
   et ses fautes prévues (`fautes`, chacune avec son explication). Pour chaque morceau :
     1. chaque faute prévue trouvée n'importe où dans la phrase retire ses points et affiche son explication
        (les motifs de fautes ne doivent donc jamais toucher une traduction juste : outils/theme-controle.py) ;
     2. sinon, une bonne tournure est trouvée → tous les points ;
     3. sinon → faux : 0 point (les bonnes tournures doivent toutes être prévues dans le corrigé).
   Avant de comparer, le texte est mis en forme commune (normaliser) : minuscules, accents, formes contractées
   développées, nombres écrits en chiffres, orthographe britannique ramenée à l'américaine (EQUIV), tirets et
   ponctuation retirés. Les fautes de frappe (une lettre de différence avec un mot du corrigé, mot de 5 lettres
   ou plus, jamais sur la terminaison) sont corrigées et coûtent un quart de point.
   Utilisable dans le navigateur (window.ECGThemeCorrecteur) et sous Node (outils/theme-controle.py). */
(function (racine) {
  'use strict';

  /* Orthographe britannique → américaine, mot à mot (à compléter au fil des thèmes) */
  var EQUIV = {
    aluminium: 'aluminum', neighbour: 'neighbor', neighbours: 'neighbors', neighbouring: 'neighboring',
    labour: 'labor', favour: 'favor', favourable: 'favorable', behaviour: 'behavior', colour: 'color',
    honour: 'honor', harbour: 'harbor', rumour: 'rumor', rumours: 'rumors', endeavour: 'endeavor',
    defence: 'defense', offence: 'offense', licence: 'license', centre: 'center', centres: 'centers',
    metre: 'meter', metres: 'meters', litre: 'liter', theatre: 'theater', programme: 'program', programmes: 'programs',
    travelling: 'traveling', travelled: 'traveled', cancelled: 'canceled', cancelling: 'canceling',
    labelled: 'labeled', modelling: 'modeling', fuelled: 'fueled', signalled: 'signaled',
    catalogue: 'catalog', dialogue: 'dialog', analyse: 'analyze', analysed: 'analyzed', analysing: 'analyzing',
    cheque: 'check', tyre: 'tire', tyres: 'tires', grey: 'gray', judgement: 'judgment', ageing: 'aging',
    enrol: 'enroll', fulfil: 'fulfill', practise: 'practice', sceptical: 'skeptical', communique: 'communique',
    whilst: 'while', amongst: 'among', towards: 'toward', afterwards: 'afterward', percent: 'percent'
  };
  /* -ise / -isation → -ize / -ization, sauf les mots qui s'écrivent toujours en -ise */
  var ISE_GARDES = ('rise arise arisen arising wise otherwise likewise clockwise promise promised promising compromise ' +
    'compromised surprise surprised surprising exercise exercised advise advised adviser advertise advertised ' +
    'advertising comprise comprised comprising enterprise enterprises premise premises praise praised raise raised ' +
    'raising noise poise cruise bruise despise despised devise devised revise revised supervise supervised supervisor ' +
    'televise televised franchise merchandise chastise disguise disguised expertise concise precise precisely incise ' +
    'excise demise paradise treatise reprise rises arises promises surprises exercises advises raises noises').split(' ');
  var GARDE = {};
  ISE_GARDES.forEach(function (m) { GARDE[m] = 1; });

  var UNITES = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve',
    'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
  var DIZAINES = { twenty: 20, thirty: 30, forty: 40, fifty: 50, sixty: 60, seventy: 70, eighty: 80, ninety: 90 };

  /* Allemand : ä ö ü ß valent ae oe ue ss (un clavier sans trémas donne la même chose), pour toutes les langues */
  function trema(s) { return s.replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss'); }
  /* Nombres allemands écrits en lettres (après trema) : eins … neunzehn, zwanzig … neunzig, siebenundzwanzig */
  var DE_UNITES = ['', 'eins', 'zwei', 'drei', 'vier', 'fuenf', 'sechs', 'sieben', 'acht', 'neun', 'zehn', 'elf', 'zwoelf',
    'dreizehn', 'vierzehn', 'fuenfzehn', 'sechzehn', 'siebzehn', 'achtzehn', 'neunzehn'];
  var DE_DIZ = { zwanzig: 20, dreissig: 30, vierzig: 40, fuenfzig: 50, sechzig: 60, siebzig: 70, achtzig: 80, neunzig: 90 };
  var DE_U = { ein: 1, zwei: 2, drei: 3, vier: 4, fuenf: 5, sechs: 6, sieben: 7, acht: 8, neun: 9 };
  function nombresDe(s) {
    s = s.replace(/\b(ein|zwei|drei|vier|fuenf|sechs|sieben|acht|neun)und(zwanzig|dreissig|vierzig|fuenfzig|sechzig|siebzig|achtzig|neunzig)\b/g,
      function (x, u, d) { return String(DE_DIZ[d] + DE_U[u]); });
    s = s.replace(/\b(zwanzig|dreissig|vierzig|fuenfzig|sechzig|siebzig|achtzig|neunzig)\b/g, function (x, d) { return String(DE_DIZ[d]); });
    return s.replace(/\b(eins|zwei|drei|vier|fuenf|sechs|sieben|acht|neun|zehn|elf|zwoelf|dreizehn|vierzehn|fuenfzehn|sechzehn|siebzehn|achtzehn|neunzehn)\b/g,
      function (x) { return String(DE_UNITES.indexOf(x)); });
  }

  function mot(m) {
    if (EQUIV[m]) return EQUIV[m];
    if (!GARDE[m]) {
      var r = m.match(/^([a-z]{3,})is(e|ed|es|ing|ation|ations|er|ers)$/);
      if (r) return r[1] + 'iz' + r[2];
    }
    return m;
  }
  function nombres(s) {
    s = s.replace(/\b(twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)[ -](one|two|three|four|five|six|seven|eight|nine)\b/g,
      function (x, d, u) { return String(DIZAINES[d] + UNITES.indexOf(u)); });
    s = s.replace(/\b(twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)\b/g, function (x, d) { return String(DIZAINES[d]); });
    return s.replace(/\b(zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen)\b/g,
      function (x) { return String(UNITES.indexOf(x)); });
  }
  function tousNombres(s) { return nombresDe(nombres(s)); }
  /* « one » reste un mot quand il ne compte rien (« only one neighbour » est un nombre, « one by one » aussi :
     les corrigés écrivent donc 1 dans ces cas). */
  function normaliser(s) {
    s = trema(String(s || '').toLowerCase());
    if (s.normalize) s = s.normalize('NFD').replace(/[̀-ͯ]/g, '');
    s = s.replace(/[’‘`´ʼ]/g, "'").replace(/[“”«»„‚]/g, ' ');
    s = s.replace(/(\d)\s*%/g, '$1 percent ').replace(/%/g, ' percent ').replace(/\bper ?cent\b/g, 'percent');
    s = s.replace(/(\d)[\s,.](\d{3})\b/g, '$1$2');
    /* Symboles de devise : « $33,000 » vaut « 33,000 dollars », « €383,000 » ou « 383 000 € » vaut « 383,000 euros » */
    var DEV = { '$': 'dollars', '€': 'euros', '£': 'pounds' };
    s = s.replace(/(?:\bus ?)?([$€£])\s*(\d+(?:[.,]\d+)?(?:\s*(?:million|billion|thousand|trillion)\b)?)/g,
      function (x, d, n) { return ' ' + n + ' ' + DEV[d] + ' '; });
    s = s.replace(/(\d)\s*([€£])/g, function (x, c, d) { return c + ' ' + DEV[d] + ' '; });
    s = s.replace(/\bwon't\b/g, 'will not').replace(/\bcan't\b/g, 'can not').replace(/\bcannot\b/g, 'can not')
      .replace(/\bshan't\b/g, 'shall not').replace(/\bain't\b/g, 'is not').replace(/n't\b/g, ' not')
      .replace(/'ve\b/g, ' have').replace(/'re\b/g, ' are').replace(/'ll\b/g, ' will').replace(/\bi'm\b/g, 'i am')
      .replace(/'s been\b/g, ' has been').replace(/\b(it|he|she|that|there|what|who|here|where)'s\b/g, '$1 is');
    s = s.replace(/[^a-z0-9' ]+/g, ' ');
    /* L'apostrophe ne reste que dans le génitif (Carney's, the leaders') */
    s = s.replace(/'/g, function (x, k, t) {
      var avant = t.charAt(k - 1), apres = t.charAt(k + 1), apres2 = t.charAt(k + 2);
      if (/[a-z]/.test(avant) && apres === 's' && !/[a-z0-9]/.test(apres2)) return "'";
      if (avant === 's' && !/[a-z0-9]/.test(apres)) return "'";
      return ' ';
    });
    s = s.replace(/\s+/g, ' ').trim();
    s = tousNombres(s);
    return s.split(' ').map(mot).join(' ');
  }
  /* Les motifs du corrigé passent par la même mise en forme, mot à mot (la syntaxe des expressions est gardée) */
  function normaliserMotif(p) {
    var s = trema(String(p).toLowerCase());
    if (s.normalize) s = s.normalize('NFD').replace(/[̀-ͯ]/g, '');
    s = s.replace(/\[[^\]]*\]|-/g, function (x) { return x === '-' ? ' ' : x; });   // le tiret des classes [a-z] reste
    s = tousNombres(s);
    return s.replace(/[a-z]+/g, function (m) { return mot(m); });
  }
  var CACHE = {};
  function motif(p) {
    if (!CACHE[p]) CACHE[p] = new RegExp('(?:^| )(?:' + normaliserMotif(p) + ")(?= |$)");
    return CACHE[p];
  }
  /* Renvoie le passage trouvé (sans l'espace de tête), ou null */
  function trouve(listes, texte) {
    for (var i = 0; i < listes.length; i++) {
      var m = motif(listes[i]).exec(texte);
      if (m) return m[0].replace(/^ /, '');
    }
    return null;
  }

  /* Faute lue sur le texte tel que l'élève l'a tapé (ponctuation d'un dialogue…) : motifs sensibles à la casse près */
  function trouveBrut(listes, brut) {
    for (var i = 0; i < listes.length; i++) {
      var m = new RegExp(listes[i], 'i').exec(String(brut || ''));
      if (m) return normaliser(m[0]);
    }
    return null;
  }

  /* Distance d'édition limitée (0, 1 ou 2 = « plus de 1 ») */
  function distance1(a, b) {
    if (a === b) return 0;
    var la = a.length, lb = b.length;
    if (Math.abs(la - lb) > 1) return 2;
    var i = 0, j = 0, diff = 0;
    while (i < la && j < lb) {
      if (a[i] === b[j]) { i++; j++; continue; }
      if (++diff > 1) return 2;
      if (la > lb) i++;
      else if (lb > la) j++;
      else if (i + 1 < la && a[i] === b[j + 1] && a[i + 1] === b[j]) { i += 2; j += 2; }  // lettres inversées
      else { i++; j++; }
    }
    return diff + (la - i) + (lb - j) > 1 ? 2 : 1;
  }
  /* Différence sur la fin du mot (agrees / agreed, minute / minutes) : c'est une faute de grammaire, pas de frappe */
  function surLaFin(a, b) {
    var n = Math.min(a.length, b.length), k = 0;
    while (k < n && a[k] === b[k]) k++;
    return k >= n - 1;
  }
  function lexique(phrase) {
    if (phrase._lex) return phrase._lex;
    var lex = {};
    function ajouter(p) { (normaliserMotif(p).replace(/\\[a-zA-Z]/g, ' ').match(/[a-z']+/g) || []).forEach(function (m) { lex[m.replace(/'/g, '')] = 1; lex[m] = 1; }); }
    (phrase.morceaux || []).forEach(function (m) {
      (m.ok || []).forEach(ajouter);
      (m.fautes || []).forEach(function (f) { (f.re || []).forEach(ajouter); });
    });
    [phrase.proposition].concat(phrase.autres || []).forEach(function (s) { if (s) normaliser(s).split(' ').forEach(function (m) { lex[m] = 1; }); });
    Object.defineProperty(phrase, '_lex', { value: lex, enumerable: false });
    return lex;
  }
  function corrigerFrappe(phrase, texte) {
    var lex = lexique(phrase), mots = Object.keys(lex).filter(function (m) { return m.length >= 5 && !/'/.test(m); });
    var ortho = [];
    var out = texte.split(' ').map(function (t) {
      if (t.length < 5 || lex[t] || /\d|'/.test(t)) return t;
      var c = mots.filter(function (m) { return distance1(t, m) === 1 && !surLaFin(t, m); });
      if (c.length !== 1) return t;
      ortho.push({ faux: t, juste: c[0] });
      return c[0];
    });
    return { texte: out.join(' '), ortho: ortho };
  }

  var FRAPPE = 0.25;
  function arrondi(x) { return Math.round(x * 4) / 4; }

  /* Ponctuation (faute à part, 0,25 point par règle enfreinte dans la phrase) : lue sur le texte tapé, avant la mise en forme.
     Règles de l'anglais ; une faute de ponctuation propre à un thème (dialogue…) s'écrit dans ses fautes avec
     type « ponctuation » et brut: true (motif lu sur le texte tel quel). */
  var PONCT = [
    { re: /\b\d{1,3}(?:\.\d{3})+(?![.,]?\d)/g, juste: function (x) { return x.replace(/\./g, ','); },
      regle: 'En anglais, la virgule sépare les milliers : 33,000. Avec un point, 33.000 se lit « trente-trois virgule zéro ».' },
    { re: /\b\d{1,3}(?:[  ]\d{3})+(?![.,]?\d)/g, juste: function (x) { return x.replace(/[  ]/g, ','); },
      regle: 'En anglais, les milliers se séparent par une virgule, pas par une espace : 409,000.' },
    { re: /\b\d+,\d{1,2}(?!\d)/g, juste: function (x) { return x.replace(',', '.'); },
      regle: 'En anglais, la décimale se marque par un point : 2.5 percent, pas 2,5.' },
    { re: /[\w)”'"]+[  ]+[;:!?]/g, juste: function (x) { return x.replace(/[  ]+/, ''); },
      regle: 'En anglais, pas d’espace avant ; : ! ? (c’est une règle du français).' },
    { re: /\d[  ]+%/g, juste: function (x) { return x.replace(/[  ]+/, ''); },
      regle: 'En anglais, le signe % se colle au nombre : 25%.' },
    { re: /[«»]/g, juste: function (x) { return x === '«' ? '“' : '”'; },
      regle: 'En anglais, les guillemets s’écrivent “ ” (ou ' + "' ')" + ', jamais « ».' }
  ];
  /* Allemand : point des milliers, virgule décimale, guillemets „ “ ou » «, virgule devant dass, weil, obwohl */
  var LIBRES = { so: 1, ohne: 1, als: 1, statt: 1, anstatt: 1, und: 1, oder: 1, aber: 1, auch: 1, nur: 1, sondern: 1, bis: 1, ausser: 1, außer: 1, je: 1 };
  var PONCT_DE = [
    { re: /\b\d{1,3}(?:,\d{3})+(?![.,]?\d)/g, juste: function (x) { return x.replace(/,/g, '.'); },
      regle: 'En allemand, le point sépare les milliers : 33.000 (la virgule marque la décimale).' },
    { re: /\b\d+\.\d{1,2}(?![.\d])/g, juste: function (x) { return x.replace('.', ','); },
      regle: 'En allemand, la décimale se marque par une virgule : 2,5 Prozent, pas 2.5.' },
    PONCT[3],
    { re: /(?:^|[\s(])«|»(?=$|[\s.,;:!?)])/g, juste: function (x) { return x.replace('«', '„').replace('»', '“'); },
      regle: 'En allemand, les guillemets s’écrivent „ “ (ou » «), jamais « » à la française.' },
    { re: /[A-Za-zÄÖÜäöüß]+\s+(?:dass|weil|obwohl)\b/g, juste: function (x) { return x.replace(/\s+/, ', '); },
      garde: function (x) { return !LIBRES[x.split(/\s+/)[0].toLowerCase()]; },
      regle: 'En allemand, une virgule ouvre toujours la subordonnée : …, dass … ; …, weil …' }
  ];
  function ponctuation(brut, langue) {
    var s = String(brut || ''), out = [];
    (langue === 'allemand' ? PONCT_DE : PONCT).forEach(function (p) {
      var m = s.match(p.re);
      if (m && p.garde) { m = m.filter(p.garde); if (!m.length) m = null; }
      if (m) out.push({ faux: m.map(function (x) { return x.trim(); }).join(', '), juste: m.map(function (x) { return p.juste(x).trim(); }).join(', '), regle: p.regle, passage: normaliser(m[0]) });
    });
    return out;
  }

  /* Les traductions justes du corrigé (proposition, autres, tests) */
  function justes(phrase) { return [phrase.proposition].concat(phrase.autres || [], phrase.tests || []).filter(Boolean); }
  /* Découpe un texte en mots tels qu'écrits (ponctuation retirée), avec leur place : début de phrase ou après un guillemet */
  function motsBruts(s) {
    var out = [], debut = true;
    String(s || '').split(/\s+/).forEach(function (tok) {
      if (!tok) return;
      var ouvre = /^[„“"«»‚'(]/.test(tok), nu = tok.replace(/^[„“”"«»‚‘’'(\[]+|[„“”"«»‚‘’'),.;:!?\]]+$/g, '');
      nu.split('-').forEach(function (x, j) { if (x) out.push({ m: x, tete: (debut || ouvre) && j === 0 }); });
      debut = /[.!?:]["“”»«]?$/.test(tok);
    });
    return out;
  }
  /* Forme écrite d'un mot mis en forme (« zugang » → « Zugang », « fuer » → « für ») : d'abord les mots de l'élève, puis le corrigé */
  function carteAffichage(textes) {
    var aff = {};
    textes.forEach(function (s) { motsBruts(s).forEach(function (x) { var n = normaliser(x.m); if (n && !/ /.test(n) && !aff[n]) aff[n] = x.m; }); });
    return aff;
  }
  function affiche(phrase, w, brut) {
    if (!phrase._aff) Object.defineProperty(phrase, '_aff', { value: carteAffichage(justes(phrase)), enumerable: false });
    var eleve = brut ? carteAffichage([brut]) : {};
    return String(w || '').split(' ').map(function (x) { return eleve[x] || phrase._aff[x] || x; }).join(' ');
  }
  /* Allemand : un nom (majuscule dans toutes les traductions justes, hors début de phrase) écrit en minuscule par l'élève */
  function majuscules(phrase, brut) {
    if (!phrase._noms) {
      var maj = {}, min = {};
      justes(phrase).forEach(function (s) {
        motsBruts(s).forEach(function (x) {
          var n = normaliser(x.m);
          if (!n || / /.test(n) || /^\d/.test(x.m)) return;
          if (/^[a-zäöüß]/.test(x.m)) min[n] = 1;
          else if (!x.tete && /^[A-ZÄÖÜ]/.test(x.m)) maj[n] = maj[n] || x.m;
        });
      });
      Object.keys(min).forEach(function (n) { delete maj[n]; });
      Object.defineProperty(phrase, '_noms', { value: maj, enumerable: false });
    }
    var out = [], vus = {};
    motsBruts(brut).forEach(function (x) {
      var n = normaliser(x.m);
      if (phrase._noms[n] && /^[a-zäöüß]/.test(x.m) && !vus[n] && out.length < 4) {   // 4 au plus par phrase (−1 point)
        vus[n] = 1;
        out.push({ faux: n, juste: n, affFaux: x.m, affJuste: phrase._noms[n], majuscule: true,
          regle: 'En allemand, tous les noms prennent une majuscule (et les adjectifs d’un nom propre : die Europäische Union).' });
      }
    });
    return out;
  }

  /* Corrige une phrase. Renvoie { pts, total, morceaux: [{ etat, pts, fautes, passages }], ortho, cartes,
     passagesCartes } ; les passages (texte mis en forme) servent à surligner la traduction de l'élève. */
  function corrigerPhrase(phrase, brut) {
    var total = (phrase.morceaux || []).reduce(function (s, m) { return s + m.pts; }, 0);
    var texte0 = normaliser(brut);
    if (!texte0) return { pts: 0, total: total, vide: true, ortho: [], ponct: [], cartes: [],
      morceaux: phrase.morceaux.map(function () { return { etat: 'vide', pts: 0, fautes: [] }; }) };
    var cf = corrigerFrappe(phrase, texte0), texte = cf.texte;
    var morceaux = phrase.morceaux.map(function (m) {
      /* Les fautes prévues passent d'abord : « the scientists estimate » contient la bonne tournure
         « scientists estimate », mais c'est bien la faute qu'il faut signaler. */
      var fs = [], passages = [];
      (m.fautes || []).forEach(function (f) {
        var t = f.brut ? trouveBrut(f.re || [], brut) : trouve(f.re || [], texte);
        if (t !== null) { fs.push(f); passages.push(t); }
      });
      if (fs.length) {
        var perte = fs.reduce(function (s, f) { return s + f.pts; }, 0);
        return { etat: 'faute', pts: Math.max(0, m.pts - perte), fautes: fs, passages: passages };
      }
      var ok = trouve(m.ok || [], texte);
      if (ok !== null) return { etat: 'ok', pts: m.pts, fautes: [], passages: [ok] };
      return { etat: 'inconnu', pts: 0, fautes: [], passages: [] };
    });
    var ponct = ponctuation(brut, phrase.langue);
    if (phrase.langue === 'allemand') cf.ortho = cf.ortho.concat(majuscules(phrase, brut));
    cf.ortho.forEach(function (o) { if (!o.affJuste) o.affJuste = affiche(phrase, o.juste); if (!o.affFaux) o.affFaux = affiche(phrase, o.faux, brut); });
    var pts = morceaux.reduce(function (s, m) { return s + m.pts; }, 0) - FRAPPE * (cf.ortho.length + ponct.length);
    var cartes = [], passagesCartes = [];
    (phrase.cartes || []).forEach(function (c) {
      var t = c.re ? trouve([c.re], texte) : null;
      if (t !== null) { cartes.push(c.id); passagesCartes.push(t); }
    });
    return { pts: arrondi(Math.max(0, pts)), total: total, morceaux: morceaux, ortho: cf.ortho, ponct: ponct, cartes: cartes, passagesCartes: passagesCartes };
  }

  /* Repère, dans le texte d'origine de l'élève, les mots qui correspondent à un passage mis en forme.
     Renvoie [début, fin] (indices de mots du découpage par espaces), ou null. */
  function situer(brut, passage) {
    var mots = String(brut || '').split(/\s+/).filter(Boolean), plat = [];
    mots.forEach(function (m, i) { normaliser(m).split(' ').filter(Boolean).forEach(function (x) { plat.push({ m: mot(x), i: i }); }); });
    var cible = String(passage || '').split(' ').filter(Boolean);
    if (!cible.length) return null;
    for (var a = 0; a + cible.length <= plat.length; a++) {
      var bon = true;
      for (var b = 0; b < cible.length && bon; b++) if (plat[a + b].m !== cible[b] && distance1(plat[a + b].m, cible[b]) > 1) bon = false;
      if (bon) return [plat[a].i, plat[a + cible.length - 1].i];
    }
    return null;
  }

  /* Pour la note d'un passage faux (theme.js) : mot de trop et mots vraiment absents, cherchés dans la zone de la phrase de
     l'élève où devrait être le passage (entre les passages voisins reconnus). */
  function texteEleve(phrase, brut) { return corrigerFrappe(phrase, normaliser(brut)).texte; }
  function lexiqueMorceau(m) {
    var lex = {};
    (m.ok || []).forEach(function (p) { (normaliserMotif(p).replace(/\\[a-zA-Z]/g, ' ').match(/[a-z0-9']+/g) || []).forEach(function (y) { lex[y] = 1; }); });
    return lex;
  }
  function zone(phrase, k, brut) {
    var mots = texteEleve(phrase, brut).split(' ').filter(Boolean), r = corrigerPhrase(phrase, brut);
    function pos(pass) {
      var c = String(pass || '').split(' ').filter(Boolean);
      for (var a = 0; c.length && a + c.length <= mots.length; a++) {
        var b = 0; while (b < c.length && mots[a + b] === c[b]) b++;
        if (b === c.length) return [a, a + c.length];
      }
      return null;
    }
    var deb = 0, fin = mots.length, x, y;
    for (x = k - 1; x >= 0; x--) { var p1 = (r.morceaux[x].passages || [])[0], q1 = p1 && pos(p1); if (q1) { deb = q1[1]; break; } }
    for (y = k + 1; y < r.morceaux.length; y++) { var p2 = (r.morceaux[y].passages || [])[0], q2 = p2 && pos(p2); if (q2) { fin = q2[0]; break; } }
    if (deb > fin) { deb = 0; fin = mots.length; }
    return { mots: mots, deb: deb, fin: fin, r: r };
  }
  /* Un mot dont le retrait suffit à rendre le passage juste (« nearly » dans « nearly more than ») ; d'abord les mots que
     le passage ne connaît pas. */
  function motEnTrop(phrase, k, brut, z) {
    var m = phrase.morceaux[k]; z = z || zone(phrase, k, brut);
    var fautes = [], lex = lexiqueMorceau(m), cands = [];
    (m.fautes || []).forEach(function (f) { if (!f.brut) fautes = fautes.concat(f.re || []); });
    for (var i = z.deb; i < z.fin; i++) cands.push(i);
    cands.sort(function (a, b) { return (lex[z.mots[a]] ? 1 : 0) - (lex[z.mots[b]] ? 1 : 0); });
    for (var n = 0; n < cands.length; n++) {
      var i2 = cands[n], t = z.mots.slice(0, i2).concat(z.mots.slice(i2 + 1)).join(' ');
      if (trouve(m.ok || [], t) !== null && trouve(fautes, t) === null) return z.mots[i2];
    }
    return null;
  }
  /* Mots qui manquent à l'élève pour atteindre la tournure acceptée la plus proche de sa phrase (groupes facultatifs
     ignorés, synonymes acceptés reconnus) ; [] si tous les mots y sont (c'est alors l'ordre ou la forme). */
  function manquantsPassage(phrase, k, brut) {
    var m = phrase.morceaux[k], z = zone(phrase, k, brut), eleve = {};
    for (var i = z.deb; i < z.fin; i++) eleve[z.mots[i]] = 1;
    /* un mot en trop d'un autre passage n'appartient pas à celui-ci */
    z.r.morceaux.forEach(function (mm, j) { if (j !== k && mm.etat === 'inconnu') { var t = motEnTrop(phrase, j, brut); if (t) delete eleve[t]; } });
    function mots(a) { return (a.replace(/⟦\d+⟧/g, ' ').match(/[a-z0-9']+/g) || []); }
    function manque(p) {
      var s = normaliserMotif(p).replace(/\\[a-zA-Z]/g, ' ').replace(/\[[^\]]*\]/g, ' ').replace(/\{\d*,?\d*\}/g, ' '),
        lab = [], g;
      while ((g = /\((?:\?:)?([^()]*)\)(\??)/.exec(s))) {
        var rep = ' ';
        if (!g[2]) {
          var alts = g[1].split('|');
          var ok = alts.some(function (a) { return !/⟦/.test(a) && mots(a).every(function (y) { return eleve[y]; }); });
          if (!ok) {
            var a0 = alts[0], l = mots(a0).filter(function (y) { return !eleve[y]; });
            (a0.match(/⟦(\d+)⟧/g) || []).forEach(function (q) { l = l.concat(lab[+q.slice(1, -1)]); });
            lab.push(l.length ? l : mots(a0)); rep = ' ⟦' + (lab.length - 1) + '⟧ ';
          }
        }
        s = s.slice(0, g.index) + rep + s.slice(g.index + g[0].length);
      }
      var out = mots(s).filter(function (y) { return !eleve[y]; });
      (s.match(/⟦(\d+)⟧/g) || []).forEach(function (q) { out.push(lab[+q.slice(1, -1)].join(' ')); });
      return out.filter(function (x, n, t) { return x && t.indexOf(x) === n; });
    }
    var best = null;
    (m.ok || []).forEach(function (p) { var l = manque(p); if (!best || l.length < best.length) best = l; });
    return best || [];
  }

  /* Mots oubliés (un ou deux) : ceux dont l'ajout, à un endroit de la zone du passage, rend le passage juste. Renvoie
     [{ mots, apres }] : « apres » = les mots de l'élève (mis en forme) juste avant l'endroit où il manquent ('' = au début). */
  function oublis(phrase, k, brut) {
    var m = phrase.morceaux[k], z = zone(phrase, k, brut), fautes = [];
    (m.fautes || []).forEach(function (f) { if (!f.brut) fautes = fautes.concat(f.re || []); });
    var manque = manquantsPassage(phrase, k, brut);
    if (!manque.length || manque.length > 2) return [];
    function ok(t) { return trouve(m.ok || [], t) !== null && trouve(fautes, t) === null; }
    function apres(i) { return z.mots.slice(Math.max(0, i - 3), i).join(' '); }
    var a, b;
    if (manque.length === 1) {
      for (a = z.deb; a <= z.fin; a++)
        if (ok(z.mots.slice(0, a).concat([manque[0]], z.mots.slice(a)).join(' '))) return [{ mots: manque[0], apres: apres(a) }];
      return [];
    }
    for (var o = 0; o < 2; o++) {
      var w1 = manque[o], w2 = manque[1 - o];
      for (a = z.deb; a <= z.fin; a++) for (b = a; b <= z.fin; b++) {
        var t = z.mots.slice(0, a).concat([w1], z.mots.slice(a, b), [w2], z.mots.slice(b)).join(' ');
        if (ok(t)) return a === b ? [{ mots: w1 + ' ' + w2, apres: apres(a) }] : [{ mots: w1, apres: apres(a) }, { mots: w2, apres: apres(b) }];
      }
    }
    return [];
  }

  /* Les mots de la phrase de l'élève où devrait être le passage k (entre les passages voisins reconnus), pour le souligner */
  function zonePassage(phrase, k, brut) { var z = zone(phrase, k, brut); return z.mots.slice(z.deb, z.fin).join(' '); }

  var api = { affiche: affiche, oublis: oublis, zonePassage: zonePassage, lexiqueMorceau: lexiqueMorceau, motEnTrop: motEnTrop, manquantsPassage: manquantsPassage, normaliser: normaliser, ponctuation: ponctuation, situer: situer, normaliserMotif: normaliserMotif, corrigerPhrase: corrigerPhrase, arrondi: arrondi, FRAPPE: FRAPPE, EQUIV: EQUIV };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else racine.ECGThemeCorrecteur = api;
})(typeof window !== 'undefined' ? window : this);
