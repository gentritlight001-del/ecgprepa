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
   Langue : celle du thème qui contient la phrase (window.ECG_THEMES_DONNEES, champ langue), l'anglais par défaut.
   Espagnol : nombres en lettres (sesenta y uno, mil cuatrocientos), « % » = « por ciento », pas de règles anglaises
   (EQUIV, contractions) ; un accent écrit oublié ou mal placé (Peru pour Perú, provoco pour provocó) coûte un quart de
   point (orthographe), sauf sur les mots qui existent avec et sans accent (el / él, esta / está…) ; ponctuation : pas
   d'espace avant ; : ! ? ni à l'intérieur des « », ¿ et ¡ en tête de question et d'exclamation.
   Allemand : ae oe ue ss ou une voyelle sans tréma à la place de ä ö ü ß coûtent un quart de point (orthographe, tremas ;
   la page du thème a des touches pour les taper), nombres en lettres (siebenundzwanzig), ponctuation allemande (PONCT_DE),
   un nom écrit en minuscule coûte un quart de point (orthographe).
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

  /* Langue de la phrase en cours (fixée par chaque fonction qui reçoit une phrase) */
  var LANGUE = 'anglais';
  function langueDe(phrase) {
    if (!phrase || typeof phrase !== 'object') return LANGUE;
    if (phrase._langue) return phrase._langue;
    var l = 'anglais', D = (typeof window !== 'undefined' && window.ECG_THEMES_DONNEES) || {};
    Object.keys(D).forEach(function (k) { if (D[k] && D[k].phrases && D[k].phrases.indexOf(phrase) >= 0) l = D[k].langue || l; });
    Object.defineProperty(phrase, '_langue', { value: l, enumerable: false, configurable: true });
    return l;
  }
  function fixer(phrase) { LANGUE = langueDe(phrase); return LANGUE; }

  /* Espagnol : nombres écrits en lettres (sans accents) → chiffres. « un / una / uno » seuls restent des articles. */
  var ES_N = { cero: 0, uno: 1, un: 1, una: 1, dos: 2, tres: 3, cuatro: 4, cinco: 5, seis: 6, siete: 7, ocho: 8, nueve: 9,
    diez: 10, once: 11, doce: 12, trece: 13, catorce: 14, quince: 15, dieciseis: 16, diecisiete: 17, dieciocho: 18,
    diecinueve: 19, veinte: 20, veintiuno: 21, veintiun: 21, veintiuna: 21, veintidos: 22, veintitres: 23, veinticuatro: 24,
    veinticinco: 25, veintiseis: 26, veintisiete: 27, veintiocho: 28, veintinueve: 29, treinta: 30, cuarenta: 40,
    cincuenta: 50, sesenta: 60, setenta: 70, ochenta: 80, noventa: 90, cien: 100, ciento: 100, doscientos: 200,
    doscientas: 200, trescientos: 300, trescientas: 300, cuatrocientos: 400, cuatrocientas: 400, quinientos: 500,
    quinientas: 500, seiscientos: 600, seiscientas: 600, setecientos: 700, setecientas: 700, ochocientos: 800,
    ochocientas: 800, novecientos: 900, novecientas: 900 };
  function nombresEs(s) {
    var t = s.split(' '), out = [], i = 0;
    function val(w) { return Object.prototype.hasOwnProperty.call(ES_N, w) ? ES_N[w] : null; }
    while (i < t.length) {
      var w = t[i];
      if ((val(w) === null && w !== 'mil') || ((w === 'un' || w === 'una' || w === 'uno') && t[i + 1] !== 'mil')) { out.push(w); i++; continue; }
      var total = 0, cur = 0, dernier = Infinity, j = i, pris = 0;
      while (j < t.length) {
        var x = t[j];
        if (x === 'mil') { if (total) break; cur = (cur || 1) * 1000; total = cur; cur = 0; dernier = 1000; j++; pris++; continue; }
        if (x === 'y' && cur % 100 >= 20 && cur % 10 === 0 && val(t[j + 1]) !== null && val(t[j + 1]) < 10 && val(t[j + 1]) > 0) {
          cur += val(t[j + 1]); dernier = val(t[j + 1]); j += 2; pris += 2; continue;
        }
        var v = val(x);
        if (v === null || v >= dernier || (v < 10 && cur % 10 !== 0 && cur % 100 >= 10)) break;
        cur += v; dernier = v; j++; pris++;
      }
      if (!pris) { out.push(w); i++; continue; }
      out.push(String(total + cur)); i = j;
    }
    return out.join(' ');
  }

  /* Allemand : trémas et nombres en lettres (après trema) : eins … neunzehn, zwanzig … neunzig, siebenundzwanzig */
  function trema(s) { return LANGUE === 'allemand' ? s.replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss') : s; }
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
    if (LANGUE !== 'anglais') return m;
    if (EQUIV[m]) return EQUIV[m];
    if (!GARDE[m]) {
      var r = m.match(/^([a-z]{3,})is(e|ed|es|ing|ation|ations|er|ers)$/);
      if (r) return r[1] + 'iz' + r[2];
    }
    return m;
  }
  function nombres(s) {
    if (LANGUE === 'espagnol') return nombresEs(s);
    if (LANGUE === 'allemand') return nombresDe(s);
    s = s.replace(/\b(twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)[ -](one|two|three|four|five|six|seven|eight|nine)\b/g,
      function (x, d, u) { return String(DIZAINES[d] + UNITES.indexOf(u)); });
    s = s.replace(/\b(twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)\b/g, function (x, d) { return String(DIZAINES[d]); });
    return s.replace(/\b(zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen)\b/g,
      function (x) { return String(UNITES.indexOf(x)); });
  }
  /* « one » reste un mot quand il ne compte rien (« only one neighbour » est un nombre, « one by one » aussi :
     les corrigés écrivent donc 1 dans ces cas). */
  function normaliser(s) {
    if (LANGUE === 'espagnol') return normaliserEs(s);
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
    s = nombres(s);
    return s.split(' ').map(mot).join(' ');
  }
  function sansAccents(s) {
    s = String(s || '').toLowerCase();
    return s.normalize ? s.normalize('NFD').replace(/[̀-ͯ]/g, '') : s;
  }
  function normaliserEs(s) {
    s = sansAccents(s);
    s = s.replace(/[’‘`´ʼ'“”«»"]/g, ' ');
    s = s.replace(/(\d)\s*%/g, '$1 por ciento ').replace(/%/g, ' por ciento ');
    s = s.replace(/(\d)[\s.](\d{3})\b/g, '$1$2').replace(/(\d)[\s.](\d{3})\b/g, '$1$2');
    var DEV = { '$': 'dolares', '€': 'euros', '£': 'libras' };
    s = s.replace(/([$€£])\s*(\d+(?:[.,]\d+)?)/g, function (x, d, n) { return ' ' + n + ' ' + DEV[d] + ' '; });
    s = s.replace(/(\d)\s*([€£])/g, function (x, c, d) { return c + ' ' + DEV[d] + ' '; });
    s = s.replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim();
    return nombres(s);
  }
  /* Les motifs du corrigé passent par la même mise en forme, mot à mot (la syntaxe des expressions est gardée) */
  function normaliserMotif(p) {
    var s = trema(String(p).toLowerCase());
    if (s.normalize) s = s.normalize('NFD').replace(/[̀-ͯ]/g, '');
    s = s.replace(/\[[^\]]*\]|-/g, function (x) { return x === '-' ? ' ' : x; });   // le tiret des classes [a-z] reste
    s = nombres(s);
    return s.replace(/[a-z]+/g, function (m) { return mot(m); });
  }
  var CACHE = {};
  function motif(p) {
    var k = LANGUE + '|' + p;
    if (!CACHE[k]) CACHE[k] = new RegExp('(?:^| )(?:' + normaliserMotif(p) + ")(?= |$)");
    return CACHE[k];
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
    fixer(phrase);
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

  /* Espagnol : accents écrits. Les formes accentuées du corrigé (proposition, autres, tests, motifs) servent de
     référence ; un mot de l'élève qui n'en diffère que par l'accent (ou le tilde de ñ) est une faute d'orthographe.
     Les mots qui existent avec et sans accent (el / él, esta / está…) ne sont jamais comptés. */
  var HOMOGRAPHES = ('el tu mi si se de te mas aun solo que quien quienes como cuando donde adonde cual cuales cuanto cuanta ' +
    'cuantos cuantas este esta estos estas ese esa esos esas aquel aquella aquellos aquellas o').split(' ');
  var HOMO = {};
  HOMOGRAPHES.forEach(function (m) { HOMO[m] = 1; });
  function motsBruts(s) { return String(s || '').toLowerCase().match(/[a-záéíóúüñ]+/g) || []; }
  function accentsDe(phrase) {
    if (phrase._acc) return phrase._acc;
    var acc = {};
    function ajouter(w) { var k = sansAccents(w); (acc[k] = acc[k] || {})[w] = 1; }
    [phrase.proposition].concat(phrase.autres || [], phrase.tests || []).forEach(function (t) { motsBruts(t).forEach(ajouter); });
    (phrase.morceaux || []).forEach(function (m) {
      (m.ok || []).forEach(function (p) { (String(p).toLowerCase().match(/[a-záéíóúüñ]+/g) || []).forEach(function (w) { if (/[áéíóúüñ]/.test(w)) ajouter(w); }); });
    });
    Object.defineProperty(phrase, '_acc', { value: acc, enumerable: false, configurable: true });
    return acc;
  }
  function accents(phrase, brut) {
    if (LANGUE !== 'espagnol') return [];
    var acc = accentsDe(phrase), out = [], vus = {};
    (String(brut || '').match(/[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+/g) || []).forEach(function (w0) {
      var w = w0.toLowerCase(), k = sansAccents(w), formes = acc[k];
      if (!formes || formes[w] || HOMO[k] || vus[w]) return;
      var l = Object.keys(formes);
      if (l.length !== 1) return;
      vus[w] = 1;
      var j = l[0];
      if (w0.charAt(0) !== w.charAt(0)) j = j.charAt(0).toUpperCase() + j.slice(1);
      out.push({ faux: w0, juste: j, accent: true, passage: k });
    });
    return out;
  }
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
  /* Espagnol : pas d'espace avant ; : ! ? ni à l'intérieur des guillemets, ¿ et ¡ obligatoires en tête */
  var PONCT_ES = [
    { re: /[0-9A-Za-zÀ-ÿ)”»"]+[  ]+[;:!?]/g, juste: function (x) { return x.replace(/[  ]+/, ''); },
      regle: 'En espagnol, pas d’espace avant ; : ! ? (c’est une règle du français).' },
    { re: /«[  ]+[^\s»]+|[^\s«]+[  ]+»/g, juste: function (x) { return x.replace(/[  ]+/, ''); },
      regle: 'En espagnol, les guillemets se collent au texte, sans espace à l’intérieur : «La situación es muy crítica».' },
    { re: /(?:^|[.!?»”"]\s+)[^¿.!?]*[^\s¿.!?][  ]*\?/g, juste: function (x) { var m = x.match(/^([.!?»”"]\s+)?(.*)$/); return (m[1] || '') + '¿' + m[2].replace(/[  ]+\?$/, '?'); },
      regle: 'En espagnol, une question s’ouvre par ¿ : ¿Qué ha pasado?' },
    { re: /(?:^|[.!?»”"]\s+)[^¡.!?]*[^\s¡.!?][  ]*!/g, juste: function (x) { var m = x.match(/^([.!?»”"]\s+)?(.*)$/); return (m[1] || '') + '¡' + m[2].replace(/[  ]+!$/, '!'); },
      regle: 'En espagnol, une exclamation s’ouvre par ¡ : ¡Qué tragedia!' }
  ];
  /* Allemand : point des milliers, virgule décimale, guillemets „ “ ou » «, virgule devant dass, weil, obwohl */
  var LIBRES = { so: 1, ohne: 1, als: 1, statt: 1, anstatt: 1, und: 1, oder: 1, aber: 1, auch: 1, nur: 1, sondern: 1, bis: 1, ausser: 1, außer: 1, je: 1 };
  var PONCT_DE = [
    { re: /\b\d{1,3}(?:,\d{3})+(?![.,]?\d)/g, juste: function (x) { return x.replace(/,/g, '.'); },
      regle: 'En allemand, le point sépare les milliers : 33.000 (la virgule marque la décimale).' },
    { re: /\b\d+\.\d{1,2}(?![.\d])/g, juste: function (x) { return x.replace('.', ','); },
      regle: 'En allemand, la décimale se marque par une virgule : 2,5 Prozent, pas 2.5.' },
    { re: /[\w)”'"]+[  ]+[;:!?]/g, juste: function (x) { return x.replace(/[  ]+/, ''); },
      regle: 'En allemand, pas d’espace avant ; : ! ? (c’est une règle du français).' },
    { re: /(?:^|[\s(])«|»(?=$|[\s.,;:!?)])/g, juste: function (x) { return x.replace('«', '„').replace('»', '“'); },
      regle: 'En allemand, les guillemets s’écrivent „ “ (ou » «), jamais « » à la française.' },
    { re: /[A-Za-zÄÖÜäöüß]+\s+(?:dass|weil|obwohl)\b/g, juste: function (x) { return x.replace(/\s+/, ', '); },
      garde: function (x) { return !LIBRES[x.split(/\s+/)[0].toLowerCase()]; },
      regle: 'En allemand, une virgule ouvre toujours la subordonnée : …, dass … ; …, weil …' }
  ];
  function ponctuation(brut) {
    var s = String(brut || ''), out = [];
    (LANGUE === 'espagnol' ? PONCT_ES : LANGUE === 'allemand' ? PONCT_DE : PONCT).forEach(function (p) {
      var m = s.match(p.re);
      if (m && p.garde) { m = m.filter(p.garde); if (!m.length) m = null; }
      if (m) out.push({ faux: m.map(function (x) { return x.trim(); }).join(', '), juste: m.map(function (x) { return p.juste(x).trim(); }).join(', '), regle: p.regle, passage: normaliser(m[0]) });
    });
    return out;
  }

  /* Les traductions justes du corrigé (proposition, autres, tests) */
  function justes(phrase) { return [phrase.proposition].concat(phrase.autres || [], phrase.tests || []).filter(Boolean); }
  /* Mots tels qu'écrits (ponctuation retirée), avec leur place : début de phrase ou après un guillemet */
  function motsEcrits(s) {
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
    textes.forEach(function (s) { motsEcrits(s).forEach(function (x) { var n = normaliser(x.m); if (n && !/ /.test(n) && !aff[n]) aff[n] = x.m; }); });
    return aff;
  }
  function affiche(phrase, w, brut) {
    fixer(phrase);
    if (!phrase._aff) Object.defineProperty(phrase, '_aff', { value: carteAffichage(justes(phrase)), enumerable: false });
    var eleve = brut ? carteAffichage([brut]) : {};
    return String(w || '').split(' ').map(function (x) { return eleve[x] || phrase._aff[x] || x; }).join(' ');
  }
  /* Allemand : un nom (majuscule dans toutes les traductions justes, hors début de phrase) écrit en minuscule par l'élève */
  function majuscules(phrase, brut) {
    if (LANGUE !== 'allemand') return [];
    if (!phrase._noms) {
      var maj = {}, min = {};
      justes(phrase).forEach(function (s) {
        motsEcrits(s).forEach(function (x) {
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
    motsEcrits(brut).forEach(function (x) {
      var n = normaliser(x.m);
      if (phrase._noms[n] && /^[a-zäöüß]/.test(x.m) && !vus[n] && out.length < 4) {   // 4 au plus par phrase (−1 point)
        vus[n] = 1;
        out.push({ faux: n, juste: n, affFaux: x.m, affJuste: phrase._noms[n], majuscule: true,
          regle: 'En allemand, tous les noms prennent une majuscule (et les adjectifs d’un nom propre : die Europäische Union).' });
      }
    });
    return out;
  }

  /* Allemand : ä, ö, ü et ß font partie du mot. Un mot de l'élève qui ne diffère d'un mot des traductions justes que par
     là (fuer ou fur pour für, Massnahmen pour Maßnahmen) coûte un quart de point (orthographe) ; il est remis dans sa
     bonne forme avant la comparaison, pour ne pas compter deux fois la même faute. Un mot écrit sans tréma dans une des
     traductions justes n'est jamais compté. */
  function sansTrema(w) { return w.replace(/ä/g, 'a').replace(/ö/g, 'o').replace(/ü/g, 'u').replace(/ß/g, 'ss'); }
  function enAe(w) { return w.replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss'); }
  function tremas(phrase, brut) {
    if (LANGUE !== 'allemand') return { texte: brut, ortho: [] };
    if (!phrase._tremas) {
      var formes = {}, k1 = {}, k2 = {};
      justes(phrase).forEach(function (j) {
        (String(j).match(/[A-Za-zÄÖÜäöüß]+/g) || []).forEach(function (w0) {
          var w = w0.toLowerCase(); formes[w] = 1;
          if (!/[äöüß]/.test(w)) return;
          (k1[sansTrema(w)] = k1[sansTrema(w)] || {})[w] = 1;
          (k2[enAe(w)] = k2[enAe(w)] || {})[w] = 1;
        });
      });
      Object.defineProperty(phrase, '_tremas', { value: { formes: formes, k1: k1, k2: k2 }, enumerable: false });
    }
    var D = phrase._tremas, out = [], vus = {};
    var texte = String(brut || '').replace(/[A-Za-zÄÖÜäöüß]+/g, function (w0) {
      var w = w0.toLowerCase();
      if (D.formes[w] || /[äöüß]/.test(w)) return w0;
      var c = D.k1[w] || D.k2[w];
      var l = c ? Object.keys(c) : [];
      if (l.length !== 1) return w0;
      var j = l[0];
      if (w0.charAt(0) !== w.charAt(0)) j = j.charAt(0).toUpperCase() + j.slice(1);
      if (!vus[w]) {
        vus[w] = 1;
        out.push({ faux: normaliser(w0), juste: normaliser(j), affFaux: w0, affJuste: j, trema: true,
          regle: 'En allemand, ä, ö, ü et ß font partie du mot : écrire ae, oe, ue, ss ou une voyelle sans tréma est une faute d’orthographe.' });
      }
      return j;
    });
    return { texte: texte, ortho: out };
  }

  /* Corrige une phrase. Renvoie { pts, total, morceaux: [{ etat, pts, fautes, passages }], ortho, cartes,
     passagesCartes } ; les passages (texte mis en forme) servent à surligner la traduction de l'élève. */
  function corrigerPhrase(phrase, brut) {
    fixer(phrase);
    var total = (phrase.morceaux || []).reduce(function (s, m) { return s + m.pts; }, 0);
    var tr = tremas(phrase, brut);
    brut = tr.texte;
    var texte0 = normaliser(brut);
    if (!texte0) return { pts: 0, total: total, vide: true, ortho: [], ponct: [], cartes: [],
      morceaux: phrase.morceaux.map(function () { return { etat: 'vide', pts: 0, fautes: [] }; }) };
    var cf = corrigerFrappe(phrase, texte0), texte = cf.texte;
    cf.ortho = tr.ortho.concat(cf.ortho, accents(phrase, brut), majuscules(phrase, brut));
    if (LANGUE === 'allemand') cf.ortho.forEach(function (o) { if (!o.affJuste) o.affJuste = affiche(phrase, o.juste); if (!o.affFaux) o.affFaux = affiche(phrase, o.faux, brut); });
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
    var ponct = ponctuation(brut);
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
  function texteEleve(phrase, brut) { fixer(phrase); return corrigerFrappe(phrase, normaliser(tremas(phrase, brut).texte)).texte; }
  function lexiqueMorceau(m) {
    var lex = {};
    (m.ok || []).forEach(function (p) { (normaliserMotif(p).replace(/\\[a-zA-Z]/g, ' ').match(/[a-z0-9']+/g) || []).forEach(function (y) { lex[y] = 1; }); });
    return lex;
  }
  function zone(phrase, k, brut) {
    fixer(phrase);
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
    fixer(phrase); var m = phrase.morceaux[k]; z = z || zone(phrase, k, brut);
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
    fixer(phrase);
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
    fixer(phrase);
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


  /* ─── La copie propre (31 décembre 2026) : quels mots de l'élève vont avec quel passage ───
     Les passages reconnus prennent leurs mots ; les mots restants sont partagés entre les passages faux, chacun d'un seul
     tenant, d'après le vocabulaire attendu, les virgules et l'ordre de la phrase française. Un passage sans aucun mot à lui
     est « absent ». Renvoie { mots, spans: [[début, fin] ou null, par morceau], libres: [indices sans passage] }. */
  var VIDES = {};
  ('a an the of to in on at by for from with and or as is was be it its that this which who ' +
    'el la los las un una de del al a en por para con y o que su sus se lo es ' +
    'der die das den dem des ein eine einen einem einer eines und oder zu zum zur im in am an auf von vom mit bei fuer als ist sich').split(' ').forEach(function (m) { VIDES[m] = 1; });
  function decouper(phrase, brut, r) {
    fixer(phrase);
    r = r || corrigerPhrase(phrase, brut);
    var mots = String(brut || '').split(/\s+/).filter(Boolean), n = mots.length, M = phrase.morceaux;
    var spans = M.map(function () { return null; }), proprio = mots.map(function () { return -1; });
    function prendre(k, a, b) { for (var i = a; i <= b; i++) if (proprio[i] < 0) proprio[i] = k; }
    r.morceaux.forEach(function (m, k) {
      (m.passages || []).forEach(function (t) {
        var z = situer(brut, t);
        if (!z) return;
        spans[k] = spans[k] ? [Math.min(spans[k][0], z[0]), Math.max(spans[k][1], z[1])] : z;
        prendre(k, z[0], z[1]);
      });
    });
    var inconnus = [];
    r.morceaux.forEach(function (m, k) { if (m.etat === 'inconnu') inconnus.push(k); });
    if (inconnus.length) {
      var lex = M.map(function (m) {
        var l = lexiqueMorceau(m);
        function aj(t) { normaliser(t).split(' ').forEach(function (x) { if (x) l[x] = 1; }); }
        aj(m.en);
        (m.fautes || []).forEach(function (f) { if (!f.brut) aj(f.faux); });
        return l;
      });
      var corr = {};
      (r.ortho || []).forEach(function (o) { corr[o.faux] = o.juste; });
      var indice = mots.map(function (m) {
        var x = normaliser(m).split(' ').filter(Boolean).map(function (w) { return corr[w] || w; });
        return inconnus.map(function (k) {
          return x.reduce(function (s, w) {
            var v = 0;
            if (lex[k][w]) v = 1;
            else if (w.length >= 5 && Object.keys(lex[k]).some(function (y) { return y.length >= 5 && (distance1(w, y) === 1 || y.slice(0, 5) === w.slice(0, 5)); })) v = 0.6;
            if (!v) return s;
            var partage = lex.filter(function (l) { return l[w]; }).length || 1;
            return s + (VIDES[w] ? 0.15 : 1) * v / partage;
          }, 0);
        });
      });
      /* Programmation dynamique : état = dernier passage posé, passages déjà pris, passage en cours (−1 = aucun) */
      var etats = { '-1|0|-1': { s: 0, c: null } };
      for (var i = 0; i < n; i++) {
        var suite = {}, coupe = i > 0 && /[,;:.!?)]["”»']?$/.test(mots[i - 1]);
        Object.keys(etats).forEach(function (cle) {
          var e = etats[cle], p = cle.split('|').map(Number), der = p[0], pris = p[1], cours = p[2];
          function poser(d, m, c, s) {
            var k2 = d + '|' + m + '|' + c;
            if (!suite[k2] || suite[k2].s < s) suite[k2] = { s: s, c: { avant: e.c, l: c } };
          }
          if (proprio[i] >= 0) { poser(proprio[i], pris, -1, e.s); return; }
          poser(der, pris, -1, e.s);
          inconnus.forEach(function (k, j) {
            var v = e.s + indice[i][j] + 0.05;
            if (cours === j) poser(k, pris, j, v - (coupe ? 0.3 : 0));
            else if (!(pris >> j & 1)) poser(k, pris | 1 << j, j, v - 0.1 - Math.min(0.3, 0.06 * Math.abs(k - der - 1)));
          });
        });
        etats = suite;
      }
      var best = null;
      Object.keys(etats).forEach(function (c) { if (!best || etats[c].s > best.s) best = etats[c]; });
      var lab = [], reconnu = inconnus.length < M.length;
      for (var q = best && best.c; q; q = q.avant) lab.unshift(q.l);
      inconnus.forEach(function (k, j) {
        var a = lab.indexOf(j), b = lab.lastIndexOf(j);
        if (a < 0) return;
        function vide(i) { return normaliser(mots[i]).split(' ').every(function (w) { return !w || VIDES[w]; }); }
        /* les petits mots du bord que le passage n'attend pas restent au voisin */
        while (b > a && vide(b) && !indice[b][j]) b--;
        var plein = false;
        for (var i = a; i <= b; i++) if (!vide(i)) plein = true;
        if (!plein || (!reconnu && !lab.some(function (l, i) { return l === j && indice[i][j] >= 0.3; }))) return;
        spans[k] = [a, b];
        prendre(k, a, b);
      });
    }
    var libres = [];
    proprio.forEach(function (k, i) { if (k < 0) libres.push(i); });
    return { mots: mots, spans: spans, libres: libres };
  }

  /* La phrase de l'élève où chaque passage faux est remplacé par le bon, si le résultat est vraiment juste ; sinon la
     traduction du corrigé la plus proche de la sienne. Renvoie { texte, eleve (vrai si c'est sa phrase), verts: [indices] }. */
  function phraseCorrigee(phrase, brut, r, d) {
    fixer(phrase);
    r = r || corrigerPhrase(phrase, brut); d = d || decouper(phrase, brut, r);
    var c = remplacer(phrase, brut, r, d);
    if (c) return c;
    var mien = {};
    normaliser(brut).split(' ').forEach(function (w) { if (!VIDES[w]) mien[w] = 1; });
    r.morceaux.forEach(function (m) { m.fautes.forEach(function (f) { normaliser(f.juste).split(' ').forEach(function (w) { if (!VIDES[w]) mien[w] = 1; }); }); });
    var modeles = justes(phrase), choisi = modeles[0], max = -1;
    modeles.forEach(function (m, n) {
      var w = normaliser(m).split(' ').filter(function (x) { return !VIDES[x]; });
      var s = w.filter(function (x) { return mien[x]; }).length / (w.length || 1) + (n ? 0 : 0.05);   // à égalité, la proposition
      if (s > max + 1e-9) { max = s; choisi = m; }
    });
    var verts = {}, t = normaliser(choisi);
    phrase.morceaux.forEach(function (m, k) {
      if (r.morceaux[k].etat === 'ok') return;
      var p = trouve(m.ok || [], t), z = p !== null && situer(choisi, p);
      if (z) for (var i = z[0]; i <= z[1]; i++) verts[i] = 1;
    });
    (r.ortho || []).forEach(function (o) { var z = situer(choisi, o.juste); if (z) verts[z[0]] = 1; });
    return { texte: choisi, eleve: false, verts: Object.keys(verts).map(Number) };
  }
  function remplacer(phrase, brut, r, d) {
    if ((r.ponct || []).length || d.libres.some(function (i) { return /[A-Za-z0-9À-ÿ]/.test(d.mots[i]); })) return null;
    var pos = {}, dernier = -1, bon = true, rempl = [];
    /* un passage refait en entier doit être à la même place que dans le corrigé */
    var ordre = phrase.morceaux.map(function (m) { var p = trouve(m.ok || [], normaliser(phrase.proposition)), z = p !== null && situer(phrase.proposition, p); return z ? z[0] : null; });
    r.morceaux.forEach(function (m, k) {
      if (!d.spans[k]) { bon = false; return; }
      if (m.etat === 'inconnu' && /[\/…]/.test(phrase.morceaux[k].en)) bon = false;
      else if (m.etat === 'inconnu' && k === 0 && d.spans[k][0] > 0) bon = false;
      else if (m.etat === 'inconnu') rempl.push({ a: d.spans[k][0], b: d.spans[k][1], t: phrase.morceaux[k].en });
      else if (m.etat === 'faute') bon = false;   // une forme juste ne se recolle pas toujours à la place de la fautive
    });
    if (!bon) return null;
    var parPlace = d.spans.map(function (z, k) { return k; }).sort(function (x, y) { return d.spans[x][0] - d.spans[y][0]; });
    if (rempl.length && r.morceaux.some(function (m) { return m.etat === 'inconnu'; }))
      for (var q = 0; q < parPlace.length; q++) { var o = ordre[parPlace[q]]; if (o === null || o < dernier) return null; dernier = o; }
    (r.ortho || []).forEach(function (o) {
      var z = situer(brut, o.passage || o.faux);
      if (!z) { bon = false; return; }
      if (!rempl.some(function (x) { return x.a <= z[0] && z[0] <= x.b; })) rempl.push({ a: z[0], b: z[0], t: o.affJuste || o.juste });
    });
    rempl.sort(function (x, y) { return x.a - y.a; });
    for (q = 1; q < rempl.length; q++) if (rempl[q].a <= rempl[q - 1].b) return null;
    if (!bon) return null;
    var out = [], verts = [], i = 0;
    function nu(w) { return String(w).toLowerCase().replace(/^[^a-z0-9à-ÿ]+|[^a-z0-9à-ÿ]+$/g, ''); }
    rempl.forEach(function (x) {
      while (i < x.a) out.push(d.mots[i++]);
      var t = String(x.t).split(/\s+/).filter(Boolean), avant = d.mots[x.a].match(/^["“„«'(¿¡]*/)[0], apres = d.mots[x.b].match(/[,.;:!?)"”“»]*$/)[0];
      while (t.length && out.length && nu(t[0]) === nu(out[out.length - 1]) && !/[.,;:]$/.test(out[out.length - 1])) t.shift();
      while (t.length && d.mots[x.b + 1] && nu(t[t.length - 1]) === nu(d.mots[x.b + 1])) t.pop();
      if (!t.length) return void (bon = false);
      t[0] = avant + t[0].replace(/^["“„«'(¿¡]+/, '');
      t[t.length - 1] = t[t.length - 1].replace(/[,.;:!?)"”“»]+$/, '') + apres;
      if (/^[A-ZÄÖÜÀ-Þ]/.test(d.mots[x.a]) && (!out.length || /[.!?]["”»]?$/.test(out[out.length - 1]))) t[0] = t[0].replace(/^[^A-Za-zÀ-ÿ]*[a-zà-ÿ]/, function (c) { return c.toUpperCase(); });
      t.forEach(function (w) { verts.push(out.length); out.push(w); });
      i = x.b + 1;
    });
    while (i < d.mots.length) out.push(d.mots[i++]);
    if (!bon) return null;
    for (q = 1; q < out.length; q++) if (nu(out[q]) && nu(out[q]) === nu(out[q - 1])) return null;
    var texte = out.join(' '), v = corrigerPhrase(phrase, texte);
    if (v.pts !== v.total || v.ortho.length || v.ponct.length) return null;
    return { texte: texte, eleve: true, verts: verts };
  }

  var api = { decouper: decouper, phraseCorrigee: phraseCorrigee, affiche: affiche, langue: function () { return LANGUE; }, oublis: oublis, motEnTrop: motEnTrop, manquantsPassage: manquantsPassage, normaliser: normaliser, ponctuation: ponctuation, situer: situer, normaliserMotif: normaliserMotif, corrigerPhrase: corrigerPhrase, arrondi: arrondi, FRAPPE: FRAPPE, EQUIV: EQUIV };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else racine.ECGThemeCorrecteur = api;
})(typeof window !== 'undefined' ? window : this);
