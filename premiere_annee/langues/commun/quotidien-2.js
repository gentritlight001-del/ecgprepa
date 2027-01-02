/* Les langues au quotidien, nouvelle formule (maquettes validées par le propriétaire, décembre 2026 :
   toile « Anglais au quotidien · refonte », planches Espace et Jour A4).
   - Page du jour : window.JOUR (bloc <script id="donnees">, champ modele: 2) → texte annoté, un point de grammaire
     à la fois (onglets, schéma propre à chaque point), vocabulaire, traduction expliquée passage par passage, bilan.
   - Texte de colle (champ modele: 3, « le bristol », validé le 29 décembre 2026) : construireColle → chaque paragraphe se
     décortique, se relie au précédent (connecteurs, LIENS) et se résume tout de suite sur la fiche, puis on commente. CSS : quotidien-3.css.
   - Index de l'espace : window.QUOTIDIEN_JOURS (bloc <script id="jours"> de index.html) → reprise du jour,
     régularité, points de grammaire, thème du jour, flashcards, derniers jours, liste de tous les jours, calendrier.
   La langue se lit dans l'adresse : premiere_annee/langues/<langue>/quotidien/… */
(function () {
  'use strict';

  var LANGUES = {
    anglais: {
      sens: 'Français → anglais',
      lecons: {
        1: 'Le présent simple', 2: "L'impératif", 3: 'Les pronoms', 4: 'Les articles', 5: 'Le génitif',
        6: 'Les quantifieurs', 7: "L'accord sujet-verbe", 8: "L'ordre des mots", 9: 'Les prépositions de lieu et de temps',
        10: 'La ponctuation', 11: 'Nombres, dates et mesures', 12: 'Les verbes irréguliers', 13: 'Le prétérit',
        14: 'Le present perfect', 15: 'Since / For', 16: 'Le past perfect', 17: 'Le futur', 18: 'Les modaux',
        19: 'Les modaux du passé', 20: 'Le conditionnel', 21: "L'hypothèse", 22: 'Comparatifs et superlatifs',
        23: 'Le gérondif', 24: 'Les verbes de perception', 25: 'La voix passive', 26: 'Les propositions relatives',
        27: 'Les conjonctions de subordination', 28: 'Le discours indirect', 29: 'Les structures emphatiques',
        30: 'Les connecteurs logiques'
      }
    },
    espagnol: {
      sens: 'Français → espagnol',
      lecons: {
        1: 'Le présent', 2: 'Ser / Estar', 3: 'Les pronoms personnels', 4: 'La négation', 5: "L'impératif",
        6: 'Le gérondif', 7: "L'obligation", 8: 'Comparatifs et superlatifs', 9: 'Le passé composé',
        10: 'Le passé simple', 11: "L'imparfait", 12: 'Le plus-que-parfait', 13: 'Le futur', 14: 'Le conditionnel',
        15: "L'expression du temps écoulé", 16: 'La traduction de « devenir »', 17: 'La traduction de « on »',
        18: 'Le subjonctif présent', 19: 'Le subjonctif à la place du futur', 20: 'Le subjonctif imparfait',
        21: 'Le plus-que-parfait du subjonctif', 22: 'La phrase conditionnelle', 23: 'Les subordonnées de concession',
        24: 'Avoir beau', 25: 'Les tournures emphatiques', 26: 'Les propositions corrélatives', 27: 'La traduction de « dont »'
      }
    },
    allemand: {
      sens: 'Français → allemand',
      lecons: {
        1: 'Le présent', 2: 'Les verbes forts et irréguliers', 3: 'La place du verbe',
        4: 'Genre, pluriel et déclinaison des noms', 5: "Les cas et la déclinaison de l'article",
        6: 'Les pronoms personnels et réfléchis', 7: 'La négation', 8: 'Les verbes de modalité', 9: "L'impératif",
        10: 'Les verbes à particule', 11: "La déclinaison de l'adjectif", 12: 'Les prépositions',
        13: 'Les verbes à rection prépositionnelle', 14: 'Comparatifs et superlatifs', 15: 'Les participes I et II',
        16: 'Le parfait', 17: 'Le prétérit', 18: 'Le plus-que-parfait', 19: 'Le futur', 20: 'Les subordonnées',
        21: "L'expression du temps", 22: 'Les propositions relatives', 23: "L'infinitive avec « zu »",
        24: 'La voix passive', 25: 'Le subjonctif II', 26: "L'hypothèse", 27: 'Le subjonctif I et le discours indirect',
        28: 'La traduction de « on »', 29: 'Les connecteurs logiques', 30: 'Les nombres et les variations chiffrées'
      }
    }
  };
  var LANGUE = (location.pathname.match(/langues\/([^\/]+)\/quotidien\//) || [])[1] || 'anglais';
  if (!LANGUES[LANGUE]) LANGUE = 'anglais';
  var LECONS = LANGUES[LANGUE].lecons;
  var CODE = { anglais: 'en', espagnol: 'es', allemand: 'de' }[LANGUE] || 'en';
  var RACINE = '../../../../';

  /* Durée de chaque étape (minutes) ; le total affiché en tête en est la somme */
  var ETAPES = [['texte', 'Lire le texte', 5], ['grammaire', 'Comprendre la grammaire', 10], ['vocabulaire', 'Le vocabulaire à retenir', 6], ['traduction', 'Traduire', 7], ['bilan', 'Ce que je retiens', 2]];
  var ETAPES_COLLE = [['paragraphes', 'Lire et résumer', 23], ['commenter', 'Commenter', 7]];
  var TOTAL = ETAPES.reduce(function (t, e) { return t + e[2]; }, 0);
  var CLE_FAITS = 'ecg-' + LANGUE + '-quotidien-faits';
  var CLE_ETAPES = 'ecg-' + LANGUE + '-quotidien-etapes';   /* { date: dernière étape atteinte (1 à 5) } */

  /* Couleurs des points de grammaire (dans l'ordre du texte) et des autres passages de la traduction */
  var PC = ['#6c8cff', '#f59f5b', '#4cc38a', '#b18cff', '#f06d9b', '#e8c547'];
  var PCL = ['#9db4ff', '#f8b783', '#7fd8ac', '#c8adff', '#f59abb', '#f0d77a'];
  var AUTRES = ['#5ec8d8', '#ff7b6b', '#b5d86a', '#d9b98a', '#8fb4ff', '#f0b46a', '#7fd8ac', '#c3a6ff', '#c9ccd6'];

  function lire(cle, def) { try { var v = JSON.parse(localStorage.getItem(cle) || 'null'); return v == null ? def : v; } catch (e) { return def; } }
  function ecrire(cle, v) { try { localStorage.setItem(cle, JSON.stringify(v)); } catch (e) { /* stockage indisponible */ } }
  function lireFaits() { var l = lire(CLE_FAITS, []); return Array.isArray(l) ? l : []; }
  function etapeDe(date) { var o = lire(CLE_ETAPES, {}); return (o && o[date]) || 0; }
  function noterEtape(date, n) { var o = lire(CLE_ETAPES, {}); if (!o || typeof o !== 'object') o = {}; if ((o[date] || 0) < n) { o[date] = n; ecrire(CLE_ETAPES, o); } }

  /* Typographie française : espace insécable avant : ; ! ? % » et après « ; apostrophe typographique hors balises */
  function typo(s) {
    return String(s == null ? '' : s).replace(/ ([:;!?%»])/g, ' $1').replace(/« /g, '« ');
  }
  function apos(s) { return String(s == null ? '' : s).replace(/'(?![^<]*>)/g, '’'); }
  function fr(s) { return typo(apos(s)); }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }
  function dateLongue(iso, avecAn) {
    var d = new Date(iso + 'T12:00:00');
    var t = d.toLocaleDateString('fr-FR', avecAn === false ? { weekday: 'long', day: 'numeric', month: 'long' } : { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
    return t.charAt(0).toUpperCase() + t.slice(1);
  }
  function lecon(n, ancre, libelle) {
    return '<a href="../lecon' + n + '.html' + (ancre ? '#' + ancre : '') + '">Leçon ' + n + ' · ' + fr(libelle || LECONS[n] || '') + ' →</a>';
  }
  function entete(id, num, titre, min) {
    var s = el('section', 'q2-bloc'); s.id = id;
    s.appendChild(el('div', 'q2-bloc-tete', '<span class="q2-num">' + num + '</span><h2>' + fr(titre) + '</h2><span class="q2-trait"></span>' +
      (min ? '<span class="q2-min">' + min + ' min</span>' : '')));
    return s;
  }
  function proche(a, b) {
    var x = [1, 3, 5].map(function (i) { return parseInt(a.slice(i, i + 2), 16); }), y = [1, 3, 5].map(function (i) { return parseInt(b.slice(i, i + 2), 16); });
    return Math.sqrt(Math.pow(x[0] - y[0], 2) + Math.pow(x[1] - y[1], 2) + Math.pow(x[2] - y[2], 2)) < 90;
  }

  /* ═══════════ Schémas des points de grammaire (un type par forme ; un nouveau type = une fonction de plus) ═══════════ */
  var SCHEMAS = {
    /* frise : points sur une ligne du temps (x en %), liens entre deux points (plein au-dessus, tirets en dessous) */
    frise: function (s) {
      var h = '<div class="q2-frise">';
      s.points.forEach(function (p) {
        h += '<span class="q2-fr-pt ' + (p.style || 'plein') + '" style="left:' + p.x + '%"></span>' +
          '<span class="q2-fr-lab" style="left:' + p.x + '%"><b>' + fr(p.date) + '</b><br>' + fr(p.txt) + '</span>';
      });
      s.liens.forEach(function (l) {
        var a = s.points[l.de].x, b = s.points[l.a].x;
        h += '<span class="q2-fr-lien ' + (l.style || 'plein') + '" style="left:' + a + '%;width:' + (b - a) + '%"></span>' +
          '<span class="q2-fr-txt ' + (l.style || 'plein') + '" style="left:' + a + '%;width:' + (b - a) + '%">' + fr(l.txt) + '</span>';
      });
      h += '</div><div class="q2-frise-v">';
      s.points.forEach(function (p, i) {
        h += '<div class="q2-fv-pt"><span class="q2-fr-pt ' + (p.style || 'plein') + '"></span><span><b>' + fr(p.date) + '</b> · ' + fr(p.txt) + '</span></div>';
        s.liens.forEach(function (l) {
          if (l.de === i) h += '<div class="q2-fv-lien ' + (l.style || 'plein') + '"><span class="q2-fv-trait"></span><span class="q2-fv-txt">' + fr(l.txt) + '</span></div>';
        });
      });
      return h + '</div>';
    },
    /* colonnes : deux familles de mots, chacune avec un exemple */
    colonnes: function (s) {
      return '<div class="q2-cols">' + s.cols.map(function (c) {
        return '<div class="q2-col' + (c.fort ? ' fort' : '') + '"><b>' + fr(c.titre) + '</b><div class="q2-chips">' +
          c.mots.map(function (m) { return '<span>' + m + '</span>'; }).join('') + '</div><span class="q2-ex">' + apos(c.ex) + '</span></div>';
      }).join('') + '</div>' + (s.note ? '<p class="q2-sch-note">' + fr(s.note) + '</p>' : '');
    },
    /* branches : une forme française qui se sépare en deux traductions */
    branches: function (s) {
      return '<div class="q2-branches"><div class="q2-br-src"><b>' + fr(s.source.titre) + '</b><span>' + fr(s.source.sous) + '</span></div><div class="q2-br-liste">' +
        s.branches.map(function (b) { return '<div class="q2-br' + (b.fort ? ' fort' : '') + '"><b>' + fr(b.titre) + '</b><span class="q2-ex">' + apos(b.ex) + '</span></div>'; }).join('') +
        '</div></div>' + (s.note ? '<p class="q2-sch-note">' + fr(s.note) + '</p>' : '');
    },
    /* barres : comparaison de grandeurs, puis les formes à connaître */
    barres: function (s) {
      return '<div class="q2-barres">' + s.lignes.map(function (l) {
        return '<span class="q2-ba-lab' + (l.fort ? ' fort' : l.egal ? ' egal' : '') + '">' + fr(l.label) + '</span><span class="q2-ba"><i class="' + (l.fort ? 'fort' : l.egal ? 'egal' : '') + '" style="width:' + l.val + '%"></i></span>';
      }).join('') + '</div>' + (s.cas ? '<div class="q2-ba-cas">' + s.cas.map(function (c) { return '<div' + (c[2] ? ' class="fort"' : '') + '><b>' + c[0] + '</b><span>' + fr(c[1]) + '</span></div>'; }).join('') + '</div>' : '') +
        (s.note ? '<p class="q2-sch-note">' + fr(s.note) + '</p>' : '');
    },
    /* intensite : des barres qui montent vers une conclusion qui ne change pas */
    intensite: function (s) {
      return '<div class="q2-intens"><div class="q2-in-barres">' + s.lignes.map(function (l, i) {
        return '<div><i style="width:' + l.val + '%;opacity:' + (l.fort ? 1 : 0.35 + 0.3 * i) + '"></i><span' + (l.fort ? ' class="fort"' : '') + '>' + fr(l.label) + '</span></div>';
      }).join('') + '</div><span class="q2-in-fleche" aria-hidden="true">→</span><div class="q2-in-concl"><b>' + fr(s.conclusion.titre) + '</b><span>' + fr(s.conclusion.sous) + '</span></div></div>' +
        (s.note ? '<p class="q2-sch-note">' + fr(s.note) + '</p>' : '');
    },
    /* remplace : un mot barré, remplacé par un autre (pronom, reprise) */
    remplace: function (s) {
      return '<div class="q2-remp">' + apos(s.avant) + ' <b>' + apos(s.nom) + '</b>' + apos(s.milieu) + ' <span class="q2-remp-x"><s>' + apos(s.nom) + '</s><span>' + apos(s.par) + '</span></span></div>' +
        (s.cas ? '<div class="q2-remp-cas">' + s.cas.map(function (c) { return '<div' + (c.fort ? ' class="fort"' : '') + '><b>' + fr(c.titre) + '</b><span>' + fr(c.txt) + '</span></div>'; }).join('') + '</div>' : '') +
        (s.note ? '<p class="q2-sch-note">' + fr(s.note) + '</p>' : '');
    },
    /* html : schéma écrit à la main (dernier recours) */
    html: function (s) { return s.html; }
  };

  /* ═══════════ Page du jour ═══════════ */
  function construireJour(J) {
    document.body.classList.add('q2', 'l-' + LANGUE);
    var G = J.grammaire, nbG = G.length;
    var date = dateLongue(J.date);

    /* En-tête : photo de l'article en plein cadre, assombrie vers le bas */
    var hero = document.getElementById('hero');
    hero.className = 'q2-hero' + (J.image ? '' : ' sans-image');
    hero.innerHTML = (J.image ? '<img src="' + J.image + '" alt="' + esc(J.alt || '') + '"><div class="q2-voile"></div>' : '') +
      '<div class="q2-hero-txt"><div class="q2-sur">Texte ' + J.numero + ' · ' + date + ' · ' + TOTAL + ' min</div>' +
      '<h1 lang="' + CODE + '">' + apos(J.titre) + '</h1><p>' + fr(J.chapo) + '</p></div>';

    var main = document.getElementById('jour');
    main.className = 'q2-jour';
    main.innerHTML = '';
    var ouvrir;   /* ouvre un point de grammaire (défini plus bas) */

    /* 1. Lire : le texte, la note de chaque point juste à côté (deux lignes, le détail est plus bas) */
    var s1 = entete('texte', 1, ETAPES[0][1], ETAPES[0][2]);
    s1.appendChild(el('p', 'q2-intro', fr('Chaque passage surligné est un point de grammaire : clique sur sa note pour l\'ouvrir plus bas. Les mots soulignés en pointillés sont traduits quand on les survole ou qu\'on les touche.')));
    var lireG = el('div', 'q2-lire');
    J.texte.paragraphes.forEach(function (p) {
      var ids = [];
      var html = apos(p)
        .replace(/\[(\d+)\|([^\]]+)\]/g, function (m, n, t) { if (ids.indexOf(+n) === -1) ids.push(+n); return '<span class="q2-m" data-p="' + n + '" style="--c:' + PC[(n - 1) % 6] + '"><b>' + n + '</b>' + t + '</span>'; })
        .replace(/\{([^|}]+)\|([^}]+)\}/g, function (m, w, t) { return '<span class="q2-glose" tabindex="0" data-tr="' + esc(typo(t)) + '">' + w + '</span>'; });
      lireG.appendChild(el('p', 'q2-par', html));
      lireG.appendChild(el('div', 'q2-notes', ids.map(function (n) {
        var g = G[n - 1] || {};
        return '<button type="button" class="q2-note" data-p="' + n + '" style="--c:' + PC[(n - 1) % 6] + ';--cl:' + PCL[(n - 1) % 6] + '"><b>' + n + ' · ' + fr(g.court || g.titre) + '</b>' +
          (g.memo ? '<span>' + fr(g.memo) + ' <i>↓</i></span>' : '') + '</button>';
      }).join('')));
    });
    s1.appendChild(lireG);
    if (J.texte.article) s1.appendChild(el('div', 'q2-source', 'Texte adapté de notre article <a href="' + (J.texte.url || '#') + '">« ' + fr(J.texte.article) + ' »</a>'));
    lireG.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-p]');
      if (b && ouvrir) { ouvrir(+b.getAttribute('data-p') - 1); document.getElementById('grammaire').scrollIntoView({ behavior: 'smooth' }); }
    });
    main.appendChild(s1);

    /* 2. Grammaire : une rangée d'onglets, un point à la fois */
    var s2 = entete('grammaire', 2, ETAPES[1][1], ETAPES[1][2]);
    s2.appendChild(el('p', 'q2-intro', fr('Un point à la fois, dans l\'ordre du texte : choisis-le dans la rangée, ou clique sur sa note à côté du texte.')));
    var tabs = el('div', 'q2-tabs'); tabs.setAttribute('role', 'tablist');
    var panneaux = [];
    G.forEach(function (g, i) {
      var c = PC[i % 6], cl = PCL[i % 6];
      var t = el('button', 'q2-tab', '<span>Point ' + (i + 1) + '</span><b>' + fr(g.court || g.titre) + '</b>');
      t.type = 'button'; t.setAttribute('role', 'tab'); t.style.setProperty('--c', c); t.style.setProperty('--cl', cl);
      t.addEventListener('click', function () { ouvrir(i); });
      tabs.appendChild(t);

      var a = el('article', 'q2-point'); a.style.setProperty('--c', c); a.style.setProperty('--cl', cl); a.setAttribute('role', 'tabpanel');
      var liens = (g.liens || [{ lecon: g.lecon, ancre: g.ancre }]).map(function (l) { return lecon(l.lecon, l.ancre, l.libelle); }).join('');
      var h = '<div class="q2-pt-tete"><div class="q2-pt-sur"><span>Point ' + (i + 1) + ' sur ' + nbG + '</span><span class="q2-pt-lecons">' + liens + '</span></div>' +
        '<h3>' + fr(g.titre) + '</h3><p class="q2-regle">' + fr(g.regle) + '</p>' +
        (g.citation ? '<div class="q2-cit"><span>Dans le texte</span>' + apos(g.citation).replace(/<mark>/g, '<span class="q2-cit-m">').replace(/<\/mark>/g, '</span>') + '</div>' : '') + '</div>';
      if (g.schema && SCHEMAS[g.schema.type]) h += '<div class="q2-pt-zone"><div class="q2-lab">Le schéma : ' + fr(g.schema.titre) + '</div><div class="q2-sch">' + SCHEMAS[g.schema.type](g.schema) + '</div></div>';
      var d = g.declic || {}, declic;
      if (d.morceaux) {
        declic = '<div class="q2-lab">Du français à l’' + LANGUE + ', morceau par morceau</div><div class="q2-morc">' +
          d.morceaux.map(function (m, k) { return '<span class="m' + (k % 4) + '">' + fr(m[0]) + '</span>'; }).join('') + '</div><div class="q2-morc-fl">↓</div><div class="q2-morc en">' +
          d.morceaux.map(function (m, k) { return '<span class="m' + (k % 4) + '">' + apos(m[1]) + '</span>'; }).join('') + '</div>';
      } else {
        declic = '<div class="q2-lab">Le déclic</div><div class="q2-declic"><span>' + fr(d.de || 'En français') + '</span><span class="q2-d-fr">' + apos(d.fr || '') + '</span><span>' +
          fr(d.vers || 'En ' + LANGUE) + '</span><span class="q2-d-en">' + apos(d.en || '') + '</span></div>';
      }
      if (d.note) declic += '<p class="q2-d-note">' + fr(d.note) + '</p>';
      var etapes = (g.etapes || []).length ? '<div class="q2-lab">Pas à pas</div><ol class="q2-etapes">' + g.etapes.map(function (e, k) { return '<li><b>' + (k + 1) + '</b><span>' + fr(e) + '</span></li>'; }).join('') + '</ol>' : '';
      h += '<div class="q2-pt-zone q2-deux"><div>' + declic + '</div><div>' + etapes + '</div></div>';
      if ((g.cas || []).length) h += '<div class="q2-pt-zone"><div class="q2-lab">Les cas à connaître</div><div class="q2-cas">' +
        g.cas.map(function (x) { return '<div><b>' + fr(x[0]) + '</b><span class="q2-cas-ex">' + apos(x[1]) + '</span><span>' + fr(x[2]) + '</span></div>'; }).join('') + '</div></div>';
      if ((g.pieges || []).length) h += '<div class="q2-pieges"><div class="q2-lab">Les fautes qu’on fait le plus</div><div class="q2-pg">' +
        g.pieges.map(function (x) { return '<div><s>✕ ' + apos(x[0]) + '</s><b>✓ ' + apos(x[1]) + '</b><span>' + fr(x[2]) + '</span></div>'; }).join('') + '</div></div>';
      h += '<div class="q2-retenir"><p><b>À retenir.</b> ' + fr(g.retenir || '') + '</p>' +
        (i < nbG - 1 ? '<button type="button" class="q2-suivant" style="--c2:' + PC[(i + 1) % 6] + '">Point ' + (i + 2) + ' : ' + fr(G[i + 1].court || '') + ' →</button>' : '') + '</div>';
      a.innerHTML = h;
      var bs = a.querySelector('.q2-suivant');
      if (bs) bs.addEventListener('click', function () { ouvrir(i + 1); tabs.scrollIntoView({ behavior: 'smooth', block: 'start' }); });
      panneaux.push(a);
    });
    ouvrir = function (i) {
      panneaux.forEach(function (p, k) { p.hidden = k !== i; });
      tabs.querySelectorAll('.q2-tab').forEach(function (t, k) { t.setAttribute('aria-selected', k === i ? 'true' : 'false'); if (k === i) t.scrollIntoView({ block: 'nearest', inline: 'nearest' }); });
    };
    s2.appendChild(tabs);
    panneaux.forEach(function (p) { s2.appendChild(p); });
    ouvrir(0);
    if ((J.aussi || []).length) {
      s2.appendChild(el('div', 'q2-aussi', '<div class="q2-lab">Et aussi dans le texte</div><div class="q2-aussi-g">' + J.aussi.map(function (x) {
        return '<div><div class="q2-au-tete"><span>' + fr(x.cat) + '</span><a href="../lecon' + x.lecon + '.html' + (x.ancre ? '#' + x.ancre : '') + '">Leçon ' + x.lecon + ' →</a></div>' +
          '<span class="q2-au-ext">' + apos(x.ext).replace(/<mark>/g, '<b>').replace(/<\/mark>/g, '</b>') + '</span><span class="q2-au-r">' + fr(x.regle) + ' <i>' + apos(x.ex) + '</i></span></div>';
      }).join('') + '</div>'));
    }
    main.appendChild(s2);

    /* 3. Vocabulaire : comme avant, deux listes et l'ajout aux flashcards */
    var s3 = entete('vocabulaire', 3, ETAPES[2][1], ETAPES[2][2]);
    var listes = el('div', 'listes-vocab');
    var tt = J.vocabulaire.theme.titre;
    listes.appendChild(listeVocab('Les essentiels', J.vocabulaire.essentiels));
    listes.appendChild(listeVocab(tt.charAt(0).toUpperCase() + tt.slice(1), J.vocabulaire.theme.mots));
    s3.appendChild(listes);
    s3.appendChild(ajoutFlashcards(J));
    main.appendChild(s3);

    /* 4. Traduire : onglets Version / Thème, proposition expliquée passage par passage */
    var s4 = entete('traduction', 4, ETAPES[3][1], ETAPES[3][2]);
    var tour = 0;
    function panneau(items, sens, prefixe) {
      var p = el('div', 'panneau');
      items.forEach(function (t, i) {
        var source = sens === 'version' ? apos(t.en) : fr(t.fr), modele = sens === 'version' ? fr(t.fr) : apos(t.en);
        var P = t.passages || [];
        var pris = [], cols = P.map(function (x) { return x.lien && x.lien.point ? PCL[(x.lien.point - 1) % 6] : null; });
        cols.forEach(function (c) { if (c) pris.push(c); });
        cols = cols.map(function (c) {
          if (c) return c;
          var n = 0; do { c = AUTRES[tour++ % AUTRES.length]; n++; } while (n < 20 && pris.some(function (q) { return proche(q, c); }));
          pris.push(c); return c;
        });
        var cle = sens === 'version' ? ['src', 'trad'] : ['src', 'trad'];
        var b = el('div', 'trad');
        b.appendChild(el('div', 'trad-source', '<span class="t-num">' + prefixe + (i + 1) + '</span><div>' + marquer(source, P.map(function (x) { return x[cle[0]].map(sens === 'version' ? apos : fr); }), cols) + '</div>'));
        var lab = el('label', null, 'Votre traduction'), ta = el('textarea'); ta.rows = 2; lab.appendChild(ta); b.appendChild(lab);
        var act = el('div', 'trad-actions'), bv = el('button', 'devoiler', 'Voir la proposition'); bv.type = 'button';
        act.appendChild(bv); b.appendChild(act);
        var autres = (t.autres || []).map(function (a) { return '<div class="q2-aussi-juste"><span>Aussi juste</span>' + (sens === 'version' ? fr(a) : apos(a)) + '</div>'; }).join('');
        var lignes = P.map(function (x, k) {
          var lien = '';
          if (x.lien && x.lien.point) lien = '<button type="button" class="q2-pa-lien" data-p="' + x.lien.point + '" style="color:' + PCL[(x.lien.point - 1) % 6] + '">Revoir le point ' + x.lien.point + ' ↑</button>';
          else if (x.lien && x.lien.lecon) lien = '<span class="q2-pa-lecon">' + lecon(x.lien.lecon, x.lien.ancre, x.lien.libelle) + '</span>';
          var vS = sens === 'version' ? apos : fr, vT = sens === 'version' ? fr : apos;
          return '<div class="q2-pa-ligne" style="--c:' + cols[k] + '"><b class="q2-pa-n">' + (k + 1) + '</b><div><div class="q2-pa-haut"><span class="q2-pa-src">' + x.src.map(vS).join(' … ') +
            '</span><span class="q2-pa-fl">→</span><b class="q2-pa-trad">' + x.trad.map(vT).join(' … ') + '</b><span class="q2-pa-type t-' + String(x.type).toLowerCase().replace(/\s+/g, '-') + '">' + x.type + '</span></div>' +
            '<p>' + fr(x.pourquoi) + '</p>' + lien + '</div></div>';
        }).join('');
        var notes = (!P.length && (t.notes || []).length) ? '<ul class="q2-notes-anc">' + t.notes.map(function (n) { return '<li>' + fr(n) + '</li>'; }).join('') + '</ul>' : '';
        var prop = el('div', 'q2-prop', '<div class="q2-prop-g"><div class="q2-lab vert">La proposition</div><div class="q2-modele">' +
          marquer(modele, P.map(function (x) { return x[cle[1]].map(sens === 'version' ? fr : apos); }), cols) + '</div>' + autres +
          (P.length ? '<p class="q2-prop-aide">' + fr('Compare ta phrase passage par passage : les numéros sont ceux qu\'il faut vérifier en premier. Un passage à la couleur d\'un point de grammaire du jour applique ce point.') + '</p>' : notes) + '</div>' +
          (P.length ? '<div class="q2-prop-d"><div class="q2-lab">Passage par passage</div>' + lignes + '</div>' : ''));
        prop.hidden = true;
        b.appendChild(prop);
        bv.addEventListener('click', function () {
          var vue = b.classList.toggle('vue'); prop.hidden = !vue;
          bv.textContent = vue ? 'Masquer la proposition' : 'Voir la proposition';
        });
        prop.addEventListener('click', function (ev) {
          var x = ev.target.closest('.q2-pa-lien');
          if (x) { ouvrir(+x.getAttribute('data-p') - 1); document.getElementById('grammaire').scrollIntoView({ behavior: 'smooth' }); }
        });
        p.appendChild(b);
      });
      return p;
    }
    var onglets = el('div', 'onglets'); onglets.setAttribute('role', 'tablist');
    var pV = panneau(J.version, 'version', 'V'), pT = panneau(J.theme, 'theme', 'T');
    [['Version', pV, J.version.length], ['Thème', pT, J.theme.length]].forEach(function (o, i) {
      var b = el('button', 'onglet' + (i === 0 ? ' actif' : ''), o[0] + ' · ' + o[2] + ' phrases');
      b.type = 'button'; b.setAttribute('role', 'tab'); b.setAttribute('aria-selected', i === 0 ? 'true' : 'false');
      b.addEventListener('click', function () {
        onglets.querySelectorAll('.onglet').forEach(function (x) { x.classList.toggle('actif', x === b); x.setAttribute('aria-selected', x === b ? 'true' : 'false'); });
        pV.hidden = o[1] !== pV; pT.hidden = o[1] !== pT;
      });
      onglets.appendChild(b);
    });
    pT.hidden = true;
    s4.appendChild(onglets); s4.appendChild(pV); s4.appendChild(pT);
    main.appendChild(s4);

    /* 5. Bilan */
    var s5 = entete('bilan', 5, ETAPES[4][1], ETAPES[4][2]);
    s5.appendChild(el('ol', 'q2-bilan', J.bilan.map(function (b, k) { return '<li><span class="q2-bi-n" style="color:' + PCL[k % 6] + '">0' + (k + 1) + '</span><span>' + fr(b) + '</span></li>'; }).join('')));
    var fin = el('div', 'q2-fin'), bT = el('button', 'termine'); bT.type = 'button';
    function majBouton() {
      var f = lireFaits().indexOf(J.date) !== -1;
      bT.classList.toggle('fait', f);
      bT.textContent = f ? 'Texte terminé ✓' : 'J’ai terminé ce texte';
    }
    bT.addEventListener('click', function () {
      var l = lireFaits(), i = l.indexOf(J.date);
      if (i === -1) { l.push(J.date); noterEtape(J.date, 5); } else l.splice(i, 1);
      ecrire(CLE_FAITS, l); majBouton();
    });
    majBouton();
    fin.appendChild(bT);
    fin.appendChild(el('a', 'retour', '← Tous les textes')).href = 'index.html';
    s5.appendChild(fin);
    main.appendChild(s5);

    /* Étape atteinte (pour « Reprendre » sur l'index) : la plus avancée dont le haut est passé à l'écran */
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          if (!e.isIntersecting) return;
          var k = ETAPES.map(function (x) { return x[0]; }).indexOf(e.target.id);
          if (k > -1) noterEtape(J.date, k + 1);
        });
      }, { rootMargin: '0px 0px -60% 0px' });
      main.querySelectorAll('.q2-bloc').forEach(function (s) { io.observe(s); });
    }
  }

  /* ═══════════ Texte de colle : le bristol (modele: 3) ═══════════
     D'abord lire chaque paragraphe à voix haute, au chrono, et dire aussitôt ce qu'on en a retenu (J.lecture). Puis, paragraphe par paragraphe : décortiquer (questions à choix), dire ce qu'il fait (par rapport au précédent à partir du 2e), le résumer directement sur la fiche ;
     puis commenter, jusqu'à la problématique. Réponses gardées dans localStorage (ecg-<langue>-bristol:<date>). */
  var ROLES = ['Un fait', 'Une cause', 'Des conséquences', 'Des mesures', 'Un exemple', 'Un enjeu', 'Une thèse'];
  /* Connecteurs, par langue : [mot, ce qui suit, exemple, nuance, virgule après le mot, motif d'une faute, ce qu'il faut écrire].
     Mêmes six liens dans le même ordre pour toutes les langues. En allemand, jamais de virgule après le mot : le verbe suit. */
  var NOMS_LIENS = { ajoute: 'Il ajoute une idée', consequence: 'Il donne la conséquence', oppose: 'Il s\'oppose ou il nuance', cause: 'Il donne la cause', exemple: 'Il illustre', insiste: 'Il va à l\'essentiel' };
  var V2 = ',?\\s+(der|die|das|ein|eine|er|sie|es|wir|man|ich|viele|alle)\\s|^[^ ,]+,';
  var LIENS_LANGUE = {
    anglais: {
      ajoute: [
        ['On top of that', '+ virgule + phrase', 'On top of that, food is short.', 'un problème de plus', 1],
        ['Moreover', '+ virgule + phrase', 'Moreover, exports are falling.', 'plus soutenu', 1],
        ['Besides', '+ nom ou verbe en -ing', 'Besides hurting people, the drought hurts trade.', 'en plus de', 0, '^besides,|^besides [^,]+$|^besides [^,]*\\b(is|are|was|were|has|have|had|can|will|must)\\b', 'Besides + nom ou verbe en -ing : « Besides hurting people, … »']],
      consequence: [
        ['As a result', '+ virgule + phrase', 'As a result, schools are closing.', 'le plus simple', 1],
        ['Therefore', '+ virgule + phrase', 'Therefore, choices must be made.', 'pour conclure un raisonnement', 1],
        ['That is why', '+ phrase, sans virgule', 'That is why hospitals come first.', 'c\'est pourquoi', 0, '^that is why,', 'Pas de virgule après « that is why ».']],
      oppose: [
        ['However', '+ virgule + phrase', 'However, this help is not free.', 'cependant', 1],
        ['Although', '+ phrase, + phrase', 'Although help is coming, it has a price.', 'bien que', 0, '^although,|^although [^,]+$', '« Although » relie deux phrases, avec une virgule au milieu.'],
        ['Despite', '+ nom ou verbe en -ing', 'Despite this help, islands remain weak.', 'malgré', 0, '^despite (of|that)\\b|^despite (?!the fact)[^,]*\\b(is|are|was|were|has|have|had|can|will|must)\\b', 'Despite + nom, jamais « despite of » ni une phrase.']],
      cause: [
        ['This is because', '+ phrase', 'This is because winds are weaker.', 'cela vient de ce que', 0, '^this is because of', 'Avec « of », il faut un nom. Ici, une phrase entière.'],
        ['Due to', '+ nom', 'Due to weaker winds, rain moves east.', 'à cause de', 0, '^due to (?!the fact)[^,]*\\b(is|are|was|were|has|have|had|can|will|must)\\b', 'Due to + nom, jamais une phrase.'],
        ['Since', '+ phrase, + phrase', 'Since winds are weaker, rain moves east.', 'puisque', 0, '^since [^,]+$', '« Since » relie deux phrases, avec une virgule au milieu.']],
      exemple: [
        ['For instance', '+ virgule + phrase', 'For instance, Samoa has no water.', 'par exemple', 1],
        ['Take', '+ nom', 'Take Samoa: it has no water.', 'pour raconter un cas', 0]],
      insiste: [
        ['Above all', '+ virgule + phrase', 'Above all, islands must get ready.', 'surtout', 1],
        ['More importantly', '+ virgule + phrase', 'More importantly, this will last.', 'plus important encore', 1],
        ['In the end', '+ virgule + phrase', 'In the end, aid is not enough.', 'pour finir', 1]]
    },
    espagnol: {
      ajoute: [
        ['Además', '+ virgule + phrase', 'Además, faltan médicos.', 'de plus', 1],
        ['Asimismo', '+ virgule + phrase', 'Asimismo, suben los precios.', 'plus soutenu', 1],
        ['Además de', '+ nom ou infinitif', 'Además de los precios, suben los impuestos.', 'en plus de', 0, '^además de [^,]+$', '« Además de » + nom ou infinitif, puis une virgule et la phrase.']],
      consequence: [
        ['Por lo tanto', '+ virgule + phrase', 'Por lo tanto, hay que ahorrar.', 'par conséquent', 1],
        ['Por eso', '+ phrase, sans virgule', 'Por eso protesta la gente.', 'c\'est pourquoi', 0, '^por eso,', 'Ici, pas de virgule après « por eso ».'],
        ['De ahí que', '+ subjonctif', 'De ahí que la gente proteste.', 'd\'où le fait que', 0, '^de ahí que,', 'Pas de virgule après « de ahí que », et le verbe est au subjonctif.']],
      oppose: [
        ['Sin embargo', '+ virgule + phrase', 'Sin embargo, el plan tiene límites.', 'cependant', 1],
        ['Aunque', '+ phrase, + phrase', 'Aunque el plan es claro, faltan detalles.', 'bien que', 0, '^aunque,|^aunque [^,]+$', '« Aunque » relie deux phrases, avec une virgule au milieu.'],
        ['A pesar de', '+ nom ou infinitif', 'A pesar de las críticas, el plan sigue.', 'malgré', 0, '^a pesar de (el|que)\\b|^a pesar de,', 'A pesar de + nom ou infinitif. « De + el » devient « del ».']],
      cause: [
        ['Esto se debe a que', '+ phrase', 'Esto se debe a que falta dinero.', 'cela vient de ce que', 0, '^esto se debe a que,', 'Pas de virgule après « a que ».'],
        ['Debido a', '+ nom', 'Debido a la crisis, falta dinero.', 'à cause de', 0, '^debido a (el|que)\\b', 'Debido a + nom. « A + el » devient « al ».'],
        ['Como', '+ phrase, + phrase', 'Como falta dinero, el Estado recorta.', 'comme, puisque', 0, '^como [^,]+$', '« Como » relie deux phrases, avec une virgule au milieu.']],
      exemple: [
        ['Por ejemplo', '+ virgule + phrase', 'Por ejemplo, cierran dos hospitales.', 'par exemple', 1],
        ['Es el caso de', '+ nom', 'Es el caso de Perú, que no tiene agua.', 'pour citer un cas', 0, '^es el caso de el\\b', '« De + el » devient « del ».']],
      insiste: [
        ['Sobre todo', '+ virgule + phrase', 'Sobre todo, falta tiempo.', 'surtout', 1],
        ['En el fondo', '+ virgule + phrase', 'En el fondo, es una cuestión política.', 'au fond', 1],
        ['Al fin y al cabo', '+ virgule + phrase', 'Al fin y al cabo, decide el pueblo.', 'en fin de compte', 1]]
    },
    allemand: {
      ajoute: [
        ['Außerdem', '+ verbe + sujet', 'Außerdem steigen die Preise.', 'de plus', 0, '^außerdem' + V2, 'Après « außerdem », pas de virgule : le verbe d\'abord, puis le sujet.'],
        ['Zudem', '+ verbe + sujet', 'Zudem fehlen Ärzte.', 'plus soutenu', 0, '^zudem' + V2, 'Après « zudem », pas de virgule : le verbe d\'abord, puis le sujet.'],
        ['Hinzu kommt, dass', '+ phrase, verbe à la fin', 'Hinzu kommt, dass Ärzte fehlen.', 'à cela s\'ajoute que', 0]],
      consequence: [
        ['Deshalb', '+ verbe + sujet', 'Deshalb protestieren viele Menschen.', 'c\'est pourquoi', 0, '^deshalb' + V2, 'Après « deshalb », pas de virgule : le verbe d\'abord, puis le sujet.'],
        ['Daher', '+ verbe + sujet', 'Daher muss der Staat sparen.', 'de ce fait', 0, '^daher' + V2, 'Après « daher », pas de virgule : le verbe d\'abord, puis le sujet.'],
        ['Die Folge ist, dass', '+ phrase, verbe à la fin', 'Die Folge ist, dass die Preise steigen.', 'la conséquence est que', 0]],
      oppose: [
        ['Allerdings', '+ verbe + sujet', 'Allerdings hat der Plan Grenzen.', 'cependant', 0, '^allerdings' + V2, 'Après « allerdings », pas de virgule : le verbe d\'abord, puis le sujet.'],
        ['Trotzdem', '+ verbe + sujet', 'Trotzdem bleibt die Lage schwierig.', 'malgré tout', 0, '^trotzdem' + V2, 'Après « trotzdem », pas de virgule : le verbe d\'abord, puis le sujet.'],
        ['Obwohl', '+ phrase, verbe à la fin, + verbe', 'Obwohl der Plan klar ist, fehlen Details.', 'bien que', 0, '^obwohl,|^obwohl [^,]+$', '« Obwohl » relie deux phrases : verbe à la fin de la première, puis une virgule.']],
      cause: [
        ['Der Grund dafür ist, dass', '+ phrase, verbe à la fin', 'Der Grund dafür ist, dass Geld fehlt.', 'la raison en est que', 0],
        ['Wegen', '+ nom au génitif + verbe', 'Wegen des Krieges fehlt Öl.', 'à cause de', 0, '^wegen (dass|dem|den)\\b', 'À l\'écrit, « wegen » + génitif : wegen des Krieges, wegen der Krise.'],
        ['Da', '+ phrase, verbe à la fin, + verbe', 'Da Geld fehlt, spart der Staat.', 'comme, puisque', 0, '^da [^,]+$', '« Da » relie deux phrases : verbe à la fin de la première, puis une virgule.']],
      exemple: [
        ['Zum Beispiel', '+ verbe + sujet', 'Zum Beispiel schließen zwei Fabriken.', 'par exemple', 0, '^zum beispiel,', 'Pas de virgule après « zum Beispiel » : le verbe suit.'],
        ['So', '+ verbe + sujet', 'So verkauft Ford ein Werk.', 'c\'est ainsi que', 0, '^so,', 'Pas de virgule après « so » : le verbe suit.']],
      insiste: [
        ['Vor allem', '+ verbe + sujet', 'Vor allem fehlt die Zeit.', 'surtout', 0, '^vor allem,', 'Pas de virgule après « vor allem » : le verbe suit.'],
        ['Entscheidend ist, dass', '+ phrase, verbe à la fin', 'Entscheidend ist, dass Geld fehlt.', 'le point décisif', 0],
        ['Letztlich', '+ verbe + sujet', 'Letztlich entscheiden die Wähler.', 'au bout du compte', 0, '^letztlich' + V2, 'Après « letztlich », pas de virgule : le verbe d\'abord, puis le sujet.']]
    }
  };
  var LIENS = {};
  Object.keys(NOMS_LIENS).forEach(function (k) { LIENS[k] = [NOMS_LIENS[k], (LIENS_LANGUE[LANGUE] || LIENS_LANGUE.anglais)[k]]; });
  /* Un connecteur de la fiche corrigée suivi de sa virgule, s'il en prend une */
  function avecVirgule(mot) {
    var c = null;
    Object.keys(LIENS).forEach(function (k) { LIENS[k][1].forEach(function (x) { if (x[0] === mot) c = x; }); });
    return mot + (c && !c[4] ? '' : ',');
  }
  var CLES_LIENS = Object.keys(LIENS);
  /* le même lien, en deux mots, dans la marge de la fiche */
  var MARGE = { ajoute: 'Une idée de plus', consequence: 'Une conséquence', oppose: 'Une opposition', cause: 'Une cause', exemple: 'Un exemple', insiste: 'L\'essentiel' };
  function construireColle(J) {
    document.body.classList.add('q2', 'q3', 'l-' + LANGUE);
    if (J.teinte != null) document.body.style.setProperty('--teinte', J.teinte);
    var P = J.texte.paragraphes, NP = P.length, D = J.decortiquer, I = J.resume.idees, C = J.commentaire, CLE = 'ecg-' + LANGUE + '-bristol:' + J.date;
    var DE_LANGUE = { anglais: 'en anglais', espagnol: 'en espagnol', allemand: 'en allemand' }[LANGUE];
    var S = lire(CLE, null);
    var LU = J.lecture, DEPART = LU ? -1 : 0;   /* étape -1 : lire le texte à voix haute, au chrono */
    function neuf() { return { k: DEPART, e: LU ? 'lire' : 'g0', r: {}, t: {}, co: {}, z: {}, c: {}, pi: C.pistes.length > 1 ? -1 : 0, q: '', zq: false, fin: false }; }
    if (!S || typeof S !== 'object' || !S.r) S = neuf();
    if (!S.co) S.co = {};
    var aide = {};   /* exemples dévoilés (non gardés) */
    function garder() { ecrire(CLE, S); }
    function plein(s) { return String(s || '').trim(); }
    /* Le connecteur choisi pour le paragraphe i, et ce que l'élève a écrit après lui */
    function con(i) { var c = S.co[i]; return c ? LIENS[c[0]][1][c[1]] : null; }
    function debut(i) { var c = con(i); return c ? c[0] + (c[4] ? ', ' : ' ') : ''; }
    function commence(i) { var c = con(i); return !!c && plein(S.t[i]).toLowerCase().indexOf(c[0].toLowerCase()) === 0; }
    function reste(i) { var v = plein(S.t[i]); return commence(i) ? v.slice(con(i)[0].length).replace(/^[\s,]+/, '') : v; }
    /* Ce que fait le paragraphe : son rôle pour le premier, son lien avec le précédent pour les autres */
    function fonction(i) { return I[i].lien ? MARGE[S.co[i] ? S.co[i][0] : I[i].lien[0]] : I[i].role; }
    function dite(i) { return S.r[(I[i].lien ? 'l-' : 'o-') + i] !== undefined; }
    function possible(i) { return (I[i].liaison ? avecVirgule(I[i].liaison) + ' ' : '') + I[i].garde; }
    function brut(p) { return p.replace(/\{([^|}]+)\|[^}]+\}/g, '$1'); }
    function txt(s) { return esc(String(s == null ? '' : s)); }

    /* ── Étapes ── */
    function etapesPar(i) { return D[i].map(function (x, n) { return 'g' + n; }).concat([I[i].lien ? 'l' : 'o', 's']); }
    var COMMENTER = ['tri'].concat(C.pistes.length > 1 ? ['piste'] : [], ['cotes', 'choix', 'question']);
    function faite(k, e) {
      if (k < 0) return !!S.lu;
      if (k < NP) return e === 'l' ? !!S.co[k] : e === 's' ? !!reste(k) : S.r[e + '-' + k] !== undefined;
      return e === 'tri' ? C.tri.every(function (x, n) { return S.r['d' + n] !== undefined; }) : e === 'piste' ? S.pi >= 0 : e === 'cotes' ? !!S.cok : e === 'choix' ? S.r.b !== undefined : !!plein(S.q);
    }
    function etapes(k) { return k < 0 ? ['lire'] : k < NP ? etapesPar(k) : COMMENTER; }
    function premiere(k) { var l = etapes(k); for (var n = 0; n < l.length; n++) if (!faite(k, l[n])) return l[n]; return l[l.length - 1]; }
    if (!(S.k >= DEPART && S.k <= NP)) S.k = DEPART;
    if (S.e !== 'fin' && etapes(S.k).indexOf(S.e) < 0) S.e = premiere(S.k);

    /* ── Page ── */
    var hero = document.getElementById('hero');
    hero.className = 'br-tete';
    hero.innerHTML = (J.image ? '<figure><img src="' + J.image + '" alt="' + esc(J.alt || '') + '">' + (J.lieu ? '<figcaption>' + fr(J.lieu) + '</figcaption>' : '') + '</figure>' : '') +
      '<div><p>Texte ' + J.numero + ' · ' + dateLongue(J.date) + ' · ' + ETAPES_COLLE.reduce(function (t, e) { return t + e[2]; }, 0) + ' min</p><h1 lang="' + CODE + '">' + apos(J.titre) + '</h1></div>';
    var main = document.getElementById('jour');
    main.className = 'br-page'; main.innerHTML = '';
    var onglets = el('div', 'br-onglets'), carte = el('section', 'br-carte'), fiche = el('section', 'br-fiche'), corr = el('section', 'br-fiche corrigee'), bas = el('section', 'br-bas');
    onglets.setAttribute('aria-label', 'Les étapes'); onglets.setAttribute('role', 'group');
    carte.setAttribute('aria-label', 'À faire'); fiche.setAttribute('aria-label', 'Ma fiche de colle'); corr.setAttribute('aria-label', 'La fiche corrigée');
    [onglets, carte, fiche, corr, bas].forEach(function (x) { main.appendChild(x); });

    /* ── Lire à voix haute, au chrono, puis dire ce qu'on a retenu (J.lecture ; maquette A validée le 1er janvier 2027) ── */
    var L = null, horloge = 0;
    var NBMOTS = P.map(function (p) { return brut(p).split(/\s+/).length; }), TOUT = NBMOTS.reduce(function (a, b) { return a + b; }, 0);
    var RYTHME = LANGUE === 'allemand' ? [95, 135] : [120, 170];   /* mots par minute : lent en dessous, trop vite au-dessus ; les mots allemands sont plus longs */
    function mmss(t) { t = Math.round(t); return Math.floor(t / 60) + ':' + ('0' + t % 60).slice(-2); }
    function duree(mpm) { var t = Math.round(TOUT / mpm * 4) * 15; return Math.floor(t / 60) + ' min' + (t % 60 ? ' ' + t % 60 : ''); }
    function somme(l) { return l.reduce(function (a, b) { return a + b; }, 0); }
    function juste(n, r) { return r[n] === LU.retenu[n][1]; }
    function neufLecture() { clearInterval(horloge); L = { e: S.lu ? 'apres' : 'avant' }; }
    function barreLecture(l) { return '<div class="br-pas" aria-hidden="true">' + l.map(function (c) { return '<i class="' + c + '"></i>'; }).join('') + '</div>'; }
    function carteLire() {
      var par = function (n) { return '<span>Paragraphe ' + (n + 1) + ' sur ' + NP + '</span>'; };
      var pas = function () { return barreLecture(P.map(function (p, n) { return L.r[n] === undefined ? (n === L.k ? 'ici' : '') : juste(n, L.r) ? 'bon' : 'faux'; })); };
      if (L.e === 'pendant') return '<div class="br-chrono"><b role="timer">' + mmss(somme(L.tours)) + '</b>' + par(L.k) + '</div>' + pas() +
        '<p class="br-texte br-lu" lang="' + CODE + '">' + apos(brut(P[L.k])) + '</p><div class="br-act"><button type="button" class="br-btn" data-lec="suivant">J’ai fini ce paragraphe</button></div>';
      if (L.e === 'retenu') {
        var q = LU.retenu[L.k], rep = L.r[L.k], on = rep !== undefined, ok = on && juste(L.k, L.r);
        return '<div class="br-chrono"><h2 tabindex="-1">' + fr('Qu’as-tu retenu ?') + '</h2>' + par(L.k) + '</div>' + pas() +
          '<p class="br-court" role="status">' + fr(!on ? 'Le chrono est en pause. Quelle phrase dit ce que tu viens de lire ?' : ok ? 'Oui, c’est bien ça.' : 'Non. La bonne phrase est en vert.') + '</p><div class="br-choix col">' +
          q[0].map(function (t, n) { var c = on && n === q[1] ? 'bon' : on && n === rep ? 'faux' : ''; return '<button type="button" class="' + c + '" lang="' + CODE + '" data-lec="r' + n + '"' + (on ? ' disabled' : '') + '>' + (c ? '<i aria-hidden="true">' + (c === 'bon' ? '✓' : '✗') + '</i> ' : '') + apos(t) + '</button>'; }).join('') + '</div>' +
          (on ? '<div class="br-act"><button type="button" class="br-btn" data-lec="apres-r">' + (L.k < NP - 1 ? 'Lire le paragraphe ' + (L.k + 2) : 'Voir mon bilan') + '</button></div>' : '');
      }
      if (L.e === 'apres') {
        var B = S.lu, T = somme(B.tours), mpm = Math.round(TOUT / Math.max(T, 1) * 60), bons = P.filter(function (p, n) { return juste(n, B.r); }).length, max = Math.max.apply(null, B.tours);
        var vit = B.tours.map(function (t, n) { return NBMOTS[n] / Math.max(t, .1); }), lent = vit.indexOf(Math.min.apply(null, vit)), rate = P.map(function (p, n) { return n; }).filter(function (n) { return !juste(n, B.r); });
        var ec = B.avant ? Math.round(B.avant) - Math.round(T) : 0;
        var verdict = bons <= NP / 2 ? (mpm > RYTHME[0] ? 'Tu as lu trop vite pour retenir' : 'Tu n’as pas assez retenu') : mpm > RYTHME[1] ? 'Trop vite : on ne te suit plus' : mpm < RYTHME[0] ? 'Encore un peu lent' : 'Bon rythme, on te suit bien';
        var conseil = rate.length === 1 ? 'Relis le paragraphe ' + (rate[0] + 1) + ' : tu ne l’as pas bien retenu.' : rate.length ? 'Relis les paragraphes marqués ✗, puis recommence.' : mpm > RYTHME[1] ? 'Ralentis aux virgules et aux points, et articule la fin des mots.' : 'Tu as ralenti au paragraphe ' + (lent + 1) + '. Relis-le une fois tout seul avant de recommencer.';
        return '<div class="br-total"><b>' + mmss(T) + '</b><span>' + (mpm > 400 ? 'plus de 400' : mpm) + ' mots par minute</span><span>' + bons + ' sur ' + NP + ' retenus</span>' + (ec ? '<span class="' + (ec > 0 ? 'mieux' : '') + '">' + Math.abs(ec) + ' s de ' + (ec > 0 ? 'moins' : 'plus') + ' que la dernière fois</span>' : '') + '</div><h2 tabindex="-1">' + fr(verdict) + '</h2><ul class="br-barres">' +
          B.tours.map(function (t, n) { var o = juste(n, B.r); return '<li><span><span class="mot">Paragraphe </span>' + (n + 1) + '</span><i aria-hidden="true"><i style="width:' + Math.max(3, Math.round(t / max * 100)) + '%"></i></i><b>' + mmss(t) + '</b><em class="' + (o ? 'oui' : 'non') + '">' + (o ? '✓' : '✗') + '<span class="mot"> ' + (o ? 'retenu' : 'à relire') + '</span></em></li>'; }).join('') + '</ul><p class="br-court">' + fr(conseil) + '</p>' +
          '<div class="br-act"><button type="button" class="br-btn" data-a="suite">Passer au paragraphe 1</button><button type="button" class="br-pl" data-lec="partir">Relire pour faire mieux</button></div>';
      }
      return '<h2 class="haut" tabindex="-1">Lis le texte à voix haute, au chrono</h2><p class="br-court">' + fr(TOUT + ' mots, un paragraphe à la fois. Un bon rythme, c’est entre ' + duree(RYTHME[1]) + ' et ' + duree(RYTHME[0]) + '. Après chaque paragraphe, le texte disparaît, le chrono s’arrête et tu dis ce que tu as retenu.') + '</p>' +
        '<p class="br-dire-t">' + LU.dire.length + ' mots à savoir dire avant de commencer</p><div class="br-dire">' + LU.dire.map(function (m, n) {
          return '<button type="button" data-lec="dire' + n + '" aria-label="Écouter ' + esc(m[0]) + '"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9H4z"/><path d="M17 9a4 4 0 0 1 0 6"/></svg><span><b lang="' + CODE + '">' + apos(m[0]) + '</b><small>' + fr(m[1]) + '</small></span></button>';
        }).join('') + '</div><div class="br-act"><button type="button" class="br-btn" data-lec="partir">Démarrer le chrono</button><button type="button" class="br-pl" data-a="suite">Passer cette étape</button></div>';
    }
    function prononcer(m) {
      try {
        var u = new SpeechSynthesisUtterance(m), c = { anglais: 'en-GB', espagnol: 'es-ES', allemand: 'de-DE' }[LANGUE], v = speechSynthesis.getVoices().filter(function (x) { return x.lang.replace('_', '-') === c; })[0];
        u.lang = c; u.rate = .85; if (v) u.voice = v;
        speechSynthesis.cancel(); speechSynthesis.speak(u);
      } catch (e) { /* navigateur sans voix : la prononciation reste écrite */ }
    }
    /* le temps de lecture seul : le chrono s'arrête pendant les questions */
    function afficherChrono() { var c = carte.querySelector('[role=timer]'); if (c) c.textContent = mmss(Math.floor(somme(L.tours) + (Date.now() - L.t) / 1000)); }
    function lecture(x) {
      if (x.indexOf('dire') === 0) return prononcer(LU.dire[+x.slice(4)][0]);
      if (x === 'partir') {
        L = { e: 'pendant', k: 0, tours: [], r: [], t: Date.now() };
        clearInterval(horloge); horloge = setInterval(afficherChrono, 250);
      } else if (x === 'suivant') {
        L.tours.push((Date.now() - L.t) / 1000); L.e = 'retenu';
      } else if (x === 'apres-r') {
        if (L.k < NP - 1) { L.k++; L.e = 'pendant'; L.t = Date.now(); }
        else { S.lu = { tours: L.tours, r: L.r, avant: S.lu ? somme(S.lu.tours) : 0 }; garder(); neufLecture(); }
      } else { if (L.r[L.k] !== undefined) return; L.r[L.k] = +x.slice(1); }
      dessiner();
      var n = document.querySelector('nav.sn'), y = onglets.getBoundingClientRect().top - (n ? n.offsetHeight : 60) - 20;
      if (x.charAt(0) !== 'r' && (y < 0 || L.e !== 'apres')) window.scrollTo(0, Math.max(0, window.pageYOffset + y));
      var f = L.e === 'pendant' || L.r && L.r[L.k] !== undefined ? carte.querySelector('.br-btn') : carte.querySelector('h2');
      if (f) f.focus({ preventScroll: true });
    }

    /* ── Questions à choix ── */
    function choix(id, noms, bon, opts) {
      var r = S.r[id], on = r !== undefined;
      return '<div class="br-choix' + (opts && opts.col ? ' col' : '') + '">' + noms.map(function (n, k) {
        var c = on && k === bon ? 'bon' : on && k === r ? 'faux' : '';
        return '<button type="button" class="' + c + '" data-c="' + id + '" data-k="' + k + '"' + (opts && opts.col ? ' lang="' + CODE + '"' : '') + ' aria-pressed="' + (r === k) + '">' + (c ? '<i aria-hidden="true">' + (c === 'bon' ? '✓' : '✗') + '</i> ' : '') + (opts && opts.col ? apos(n) : fr(n)) + '</button>';
      }).join('') + '</div>';
    }
    function corrige(nomFaux, pourquoiFaux, nomBon, pourquoiBon, presque) {
      return '<div class="br-corrige" role="status">' + (nomFaux ? '<p class="' + (presque ? 'presque' : 'non') + '"><b>' + fr(presque ? 'Presque : ' + nomFaux.charAt(0).toLowerCase() + nomFaux.slice(1) : nomFaux + ' : non') + '</b><span>' + fr(pourquoiFaux) + '</span></p>' : '') +
        '<p class="oui"><b>' + fr(nomBon) + '</b><span>' + fr(pourquoiBon) + '</span></p></div>';
    }
    /* x.choix : [forme, nom, pourquoi, 1 si elle est presque juste] */
    function crochets(x, id, actif) {
      var r = S.r[id];
      return '<span class="br-cro' + (actif ? '' : ' plus-tard') + '"' + (actif ? ' role="group" aria-label="Formes au choix"' : '') + '>' + x.choix.map(function (y, k) {
        var av = k ? '' : '<i>[</i>', ap = k < x.choix.length - 1 ? '<i>/</i>' : '<i>]</i>';   /* un crochet ne se sépare jamais de sa forme */
        if (!actif) return '<span>' + av + apos(y[0]) + ap + '</span>';
        var c = r === undefined ? '' : k === x.bon ? 'bon' : k === r ? 'faux' : 'non-pris';
        return '<span>' + av + '<button type="button" class="' + c + '" data-c="' + id + '" data-k="' + k + '" aria-pressed="' + (r === k) + '">' + apos(y[0]) + '</button>' + ap + '</span>';
      }).join(' ') + '</span>';
    }
    function court(ok, t) { return '<p class="br-court" role="status"><b class="' + (ok ? 'oui' : 'non') + '">' + (ok ? 'Exact.' : 'Non.') + '</b> ' + fr(t) + '</p>'; }
    var SUITE = '<button type="button" class="br-btn" data-a="suite">Continuer</button>';
    function fleche(t) { return '<p class="br-main fleche">' + fr(t) + ' <svg width="20" height="24" viewBox="0 0 20 24" aria-hidden="true"><path d="M10 2v18M3 13l7 8 7-8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></p>'; }

    function carteParagraphe(i) {
      var e = S.e, n = e.charAt(0) === 'g' ? +e.slice(1) : -1, x = n >= 0 ? D[i][n] : null, id = e + '-' + i, r = S.r[id], h;
      var t = apos(P[i]);
      /* les formes au choix, entre crochets dans le texte : la réponse n'y est jamais écrite d'avance */
      if (x) D[i].forEach(function (y, k) { if (k >= n) t = t.replace(apos(y.passage), '\u0001' + k + '\u0002'); });
      t = t.replace(/\{([^|}]+)\|([^}]+)\}/g, '<span class="br-w">$1</span>').replace(/\u0001(\d)\u0002/g, function (m, k) { return crochets(D[i][k], 'g' + k + '-' + i, +k === n); });
      var mots = []; P[i].replace(/\{([^|}]+)\|([^}]+)\}/g, function (m, w, tr) { mots.push('<span><b lang="' + CODE + '">' + apos(w) + '</b> ' + fr(tr) + '</span>'); });
      var noms = ['Décortiquer', I[i].lien ? 'Relier' : 'Dire ce qu\'il fait', 'Résumer'], ou = n >= 0 ? 0 : e === 's' ? 2 : 1;
      h = '<ol class="br-ou">' + noms.map(function (y, k) { return '<li class="' + (k === ou ? 'ici' : k < ou ? 'fait' : '') + '"' + (k === ou ? ' aria-current="step"' : '') + '>' + (k < ou ? '✓ ' : '') + fr(y) + '</li>'; }).join('') + '</ol>';
      h += (x ? '<h2 class="haut" tabindex="-1">' + fr(x.question || 'Choisis la bonne forme entre les crochets') + '</h2>' : '') + '<p class="br-texte" lang="' + CODE + '">' + t + '</p>' + (mots.length ? '<p class="br-gloses">' + mots.join('') + '</p>' : '');
      var faits = D[i].map(function (y, k) { return (n >= 0 ? k < n : true) ? '<li><b aria-hidden="true">✓</b> <span lang="' + CODE + '">' + apos(y.passage) + '</span> <small>' + fr(y.choix[y.bon][1]) + '</small></li>' : ''; }).join('') +
        (e === 's' && dite(i) ? '<li><b aria-hidden="true">✓</b> Ce paragraphe donne <small>' + fr(fonction(i).toLowerCase()) + '</small></li>' : '');
      if (faits) h += '<ul class="br-faits">' + faits + '</ul>';
      if (x) {
        var nom = function (k) { return '« ' + x.choix[k][0] + ' », ' + x.choix[k][1].charAt(0).toLowerCase() + x.choix[k][1].slice(1); };
        if (r !== undefined) h += corrige(r !== x.bon && nom(r), r !== x.bon && x.choix[r][2], nom(x.bon), x.choix[x.bon][2], !!x.choix[r][3]) +
          '<div class="br-act">' + SUITE + (x.lecon ? '<a class="br-lien" href="../lecon' + x.lecon + '.html' + (x.ancre ? '#' + x.ancre : '') + '">' + fr('Leçon ' + x.lecon + ' : ' + (LECONS[x.lecon] || '')) + '</a>' : '') + '</div>';
      } else if (e === 'l') h += carteLien(i);
      else if (e === 'o') {
        var b = ROLES.indexOf(I[i].role), pr = r !== undefined && r !== b && (I[i].presque || {})[ROLES[r]];
        h += '<h2 tabindex="-1">' + fr('Que fait ce paragraphe ? Il donne…') + '</h2>' + choix(id, ROLES, b);
        if (r !== undefined) h += corrige(r !== b && ROLES[r], pr || 'Ce n\'est pas ce qu\'il fait surtout.', ROLES[b], I[i].pourquoi, !!pr) + '<div class="br-act">' + SUITE + '</div>';
      } else h += '<h2 tabindex="-1">Résume-le en une ou deux phrases, avec tes mots</h2>' + (con(i) ? '<p class="br-rap"><b lang="' + CODE + '">' + con(i)[0] + '</b> <span>' + fr(con(i)[1]) + '</span><button type="button" class="br-pl" data-a="changer">Changer</button></p>' : '') + fleche('Écris directement sur ta fiche');
      return h;
    }

    /* Une seule question par paragraphe à partir du 2e : ce qu'il fait par rapport au précédent, puis quel mot (un mot déjà sur la fiche ne se reprend pas) */
    function carteLien(i) {
      var id = 'l-' + i, r = S.r[id], bon = CLES_LIENS.indexOf(I[i].lien[0]), autres = I[i].lien[2] || {}, pr = r !== undefined && r !== bon && autres[CLES_LIENS[r]];
      var h = '<div class="br-avant"><p><small>' + fr('Paragraphe ' + i + ', sur ta fiche') + '</small><span class="br-main" lang="' + CODE + '">' + txt(apos(plein(S.t[i - 1]) || possible(i - 1))) + '</span></p></div>' +
        '<h2 tabindex="-1">' + fr('Que fait ce paragraphe par rapport au précédent ?') + '</h2>' + choix(id, CLES_LIENS.map(function (c) { return LIENS[c][0]; }), pr ? r : bon);
      if (r === undefined) return h;
      h += pr ? '<p class="br-court" role="status"><b class="oui">Ça marche aussi.</b> ' + fr(pr) + '</p>' : court(r === bon, I[i].lien[1]);
      var fam = CLES_LIENS[pr ? r : bon];
      return h + '<h2 tabindex="-1">Choisis ton connecteur</h2><div class="br-con">' + LIENS[fam][1].map(function (c, k) {
        var pris = Object.keys(S.co).filter(function (j) { return +j !== i && con(j)[0] === c[0]; })[0], ici = S.co[i] && S.co[i][0] === fam && S.co[i][1] === k;
        return '<button type="button" data-con="' + fam + '-' + k + '"' + (pris !== undefined ? ' disabled' : '') + ' aria-pressed="' + !!ici + '"><b lang="' + CODE + '">' + c[0] + '</b><span class="c">' + fr(c[1]) + '</span><i lang="' + CODE + '">' + apos(c[2]) + '</i><small>' + fr(pris !== undefined ? 'Déjà au paragraphe ' + (+pris + 1) + ' : varie' : c[3]) + '</small></button>';
      }).join('') + '</div>';
    }

    function carteCommenter() {
      var e = S.e, pi = C.pistes[Math.max(0, S.pi)];
      if (e === 'tri') return '<h2 tabindex="-1">Un commentaire part d’une phrase qui se discute. Trie ces phrases.</h2><ul class="br-tri">' + C.tri.map(function (x, n) {
        var b = x[1] === 'debat' ? 1 : 0, r = S.r['d' + n];
        return '<li><p lang="' + CODE + '">' + apos(x[0]) + '</p>' + choix('d' + n, ['Fait', 'Se discute'], b) + (r !== undefined ? court(r === b, x[2]) : '') + '</li>';
      }).join('') + '</ul>' + (faite(NP, 'tri') ? '<div class="br-act">' + SUITE + '</div>' : '');
      if (e === 'piste') return '<h2 tabindex="-1">' + fr('Laquelle as-tu envie de discuter ?') + '</h2><div class="br-pistes">' + C.pistes.map(function (x, n) {
        return '<button type="button" data-piste="' + n + '" aria-pressed="' + (S.pi === n) + '"><span lang="' + CODE + '">' + apos(x.phrase) + '</span><small>' + fr(x.note) + '</small></button>';
      }).join('') + '</div>' + (S.pi >= 0 ? '<div class="br-act"><button type="button" class="br-btn" data-a="suite">Je prends celle-ci</button></div>' : '');
      if (e === 'cotes') return '<h2 tabindex="-1">Trouve une réponse de chaque côté</h2><p class="br-cite" lang="' + CODE + '">' + apos(pi.phrase) + '</p>' + fleche('Si tu en trouves deux, tu tiens un vrai débat. Écris-les sur ta fiche');
      if (e === 'choix') {
        /* la bonne question en deuxième, entre les trois pièges */
        var l = [C.pieges[0], null, C.pieges[1], C.pieges[2]], r = S.r.b;
        return '<h2 tabindex="-1">' + fr('Quelle question ferait une bonne problématique ?') + '</h2>' + choix('b', l.map(function (x) { return x ? x[1] : pi.question; }), 1, { col: true }) +
          (r !== undefined ? court(r === 1, r === 1 ? 'Le texte n\'y répond pas, on peut défendre deux réponses, et elle parle bien de ce texte. Ce sont les trois critères à garder.' : l[r][2] + ' Regarde celle en vert.') + '<div class="br-act"><button type="button" class="br-btn" data-a="suite">Écrire la mienne</button></div>' : '');
      }
      return '<h2 tabindex="-1">À toi. Écris ta problématique</h2><p class="br-court">' + fr('Oppose tes deux réponses : elles sont sur ta fiche.') + '</p>' + fleche('Écris-la sur ta fiche');
    }

    function carteFin() {
      return '<h2 tabindex="-1">Ta fiche est prête</h2><p class="br-court">' + fr('Compare-la avec la fiche corrigée, puis lis-la à voix haute, avec les mots en vert pour enchaîner.') + '</p>' +
        '<div class="br-act"><button type="button" class="br-pl" data-a="recommencer">Recommencer</button></div>' +
        '<details class="br-det"><summary>Voir un compte rendu possible</summary>' + J.resume.modele.map(function (b) { return '<p lang="' + CODE + '">' + b.map(function (x) { return (x[0] ? '<b>' + apos(x[0]) + '</b> ' : '') + apos(x[1]); }).join(' ') + '</p>'; }).join('') + '</details>';
    }

    /* ── Vérifications (repérage de mots : elles ne comprennent pas la phrase) ── */
    function motsDe(t) { return t.toLowerCase().replace(/’/g, '\'').replace(/[^\wà-ÿß' ]+/g, ' ').split(/\s+/).filter(Boolean); }
    function verifier(i) {
      var t = plein(S.t[i]), n = t.split(/[.!?]+(?:\s|$)/).filter(plein).length, w = motsDe(t), p = ' ' + motsDe(brut(P[i])).join(' ') + ' ', c = '';
      for (var a = 0; a < w.length; a++) for (var b = a + 5; b <= w.length; b++) { var m = w.slice(a, b).join(' '); if (p.indexOf(' ' + m + ' ') !== -1) { if (m.length > c.length) c = m; } else break; }
      return [[n <= 2, n > 2 ? n + ' phrases : coupe, deux au maximum.' : n > 1 ? 'Deux phrases, c\'est bon.' : 'Une phrase, c\'est bon.'],
        [!c, c ? 'Tu recopies le texte : « ' + c + ' ». Reformule.' : 'Ce sont tes mots, pas ceux du texte.']].concat(verifierLien(i), I[i].cles.map(function (k) {
        var ok = new RegExp(k[1], 'i').test(t.replace(/’/g, '\''));
        return [ok, (ok ? 'Bien vu : ' : 'Il manque peut-être : ') + k[0] + '.'];
      }));
    }
    function verifierLien(i) {
      var c = con(i), t = plein(S.t[i]); if (!c) return [];
      if (!commence(i)) return [[false, 'Commence par ton connecteur : « ' + c[0] + ' ».']];
      if (c[4] && t.charAt(c[0].length) !== ',') return [[false, 'Il manque la virgule : « ' + c[0] + ', … »']];
      if (c[5] && new RegExp(c[5], 'i').test(t.split(/[.!?]/)[0])) return [[false, c[6]]];
      return [[true, 'Bien relié avec « ' + c[0] + ' ».']];
    }
    function verifierQuestion() {
      var q = plein(S.q), a = /\?$/.test(q), b = new RegExp(C.mots, 'i').test(q), c = new RegExp(C.ouverte, 'i').test(q);
      return [[a, a ? 'C\'est bien une question.' : 'Termine par un point d\'interrogation.'], [b, b ? 'Elle parle de ce texte.' : 'Nomme le pays, la région ou le sujet du texte.'], [c, c ? 'On peut y répondre de deux façons.' : 'Fais entendre deux réponses qui s\'opposent.']];
    }
    function encre(l) { return l.map(function (x) { return '<li class="' + (x[0] ? 'oui' : 'non') + '"><b aria-hidden="true">' + (x[0] ? '✓' : '✗') + '</b><span>' + txt(fr(x[1])) + '</span></li>'; }).join(''); }
    function bouton(l) { return l.every(function (x) { return x[0]; }) ? 'C’est bon, je continue' : 'Garder quand même'; }

    /* ── La fiche ── */
    function zone(id, lab, ph, val, n) { return '<textarea id="' + id + '" rows="' + n + '" lang="' + CODE + '" aria-label="' + esc(fr(lab)) + '" placeholder="' + esc(fr(ph)) + '">' + txt(val) + '</textarea>'; }
    function exemple(t) { return '<p class="br-crayon">' + fr('Par exemple : ') + '<span lang="' + CODE + '">' + apos(t) + '</span></p>'; }
    function rangParagraphe(i) {
      var ecrit = S.k === i && S.e === 's' && !fin(), v = ecrit ? reste(i) : reste(i) && plein(S.t[i]), h = '';
      if (ecrit) {
        h = zone('br-t', 'Ton résumé du paragraphe ' + (i + 1), DE_LANGUE.charAt(0).toUpperCase() + DE_LANGUE.slice(1) + ', sans recopier', S.t[i], 3) + '<ul class="br-encre" aria-live="polite">' + (S.z[i] && v ? encre(verifier(i)) : '') + '</ul>' +
          (aide['s' + i] ? exemple(possible(i)) : '') + '<div class="br-act"><button type="button" class="br-btn encre" data-a="verifier">' + (S.z[i] && v ? bouton(verifier(i)) : 'Vérifier') + '</button>' + (aide['s' + i] ? '' : '<button type="button" class="br-pl" data-a="aide">Voir un exemple</button>') + '</div>';
      } else if (v) h = '<p class="br-main" lang="' + CODE + '">' + (commence(i) ? '<em>' + txt(apos(plein(S.t[i]).slice(0, con(i)[0].length))) + '</em>' + txt(apos(plein(S.t[i]).slice(con(i)[0].length))) : (fin() && I[i].liaison && !con(i) ? '<em>' + apos(I[i].liaison) + '…</em> ' : '') + txt(apos(v))) + '</p>' + (fin() ? stylo(verifier(i), 'L\'idée y est.') : '');
      else if (S.k === i) h = '<p class="br-vide">Tu écriras ici ton résumé</p>';
      else if (i < S.k) h = '<button type="button" class="br-pl petit" data-k-par="' + i + '">Résumer ce paragraphe</button>';
      return '<li' + (ecrit ? ' class="actif"' : '') + '><div><b><span class="br-cache">Paragraphe </span>' + (i + 1) + '</b>' + (dite(i) ? '<small>' + fr(fonction(i)) + '</small>' : '') + '</div><div>' + h + '</div></li>';
    }
    function rangsCommentaire() {
      var ec = S.k === NP && S.e === 'cotes' && !fin(), eq = S.k === NP && S.e === 'question' && !fin(), h = '';
      if (ec || S.cok) h += C.pistes[Math.max(0, S.pi)].cotes.map(function (x, n) {
        var v = plein(S.c[n]);
        return '<li' + (ec ? ' class="actif"' : '') + '><div><small class="enc">' + fr(x[0]) + '</small></div><div>' + (ec
          ? zone('br-c' + n, x[0], 'Une phrase, ' + DE_LANGUE, S.c[n], 2) + (aide.cotes ? exemple(x[1]) : '') + (n ? '<div class="br-act"><button type="button" class="br-btn encre" data-a="cotes">Continuer</button>' + (aide.cotes ? '' : '<button type="button" class="br-pl" data-a="aide">Voir deux exemples</button>') + '</div>' : '')
          : v ? '<p class="br-main" lang="' + CODE + '">' + txt(apos(v)) + '</p>' : '') + '</div></li>';
      }).join('');
      var q = plein(S.q);
      return h + '<li class="maq' + (eq ? ' actif' : '') + '"><div><small class="enc">Ma question</small></div><div>' + (eq
        ? zone('br-q', 'Ta problématique', C.debut || '', S.q, 2) + '<ul class="br-encre" aria-live="polite">' + (S.zq && q ? encre(verifierQuestion()) : '') + '</ul><div class="br-act"><button type="button" class="br-btn encre" data-a="question">' + (S.zq && q ? bouton(verifierQuestion()).replace('continue', 'termine') : 'Vérifier') + '</button></div>'
        : q ? '<p class="br-main" lang="' + CODE + '">' + txt(apos(q)) + '</p>' + (fin() ? stylo(verifierQuestion(), 'Une question ouverte, sur ce texte.') : '') : '') + '</div></li>';
    }
    /* À la fin : le stylo rouge du correcteur sur la fiche de l'élève, puis la fiche corrigée */
    function stylo(l, bien) {
      var ko = l.filter(function (x) { return !x[0]; });
      return '<ul class="br-encre">' + encre(ko.length ? ko : [[true, bien]]) + '</ul>';
    }
    function ficheCorrigee() {
      var pi = C.pistes[Math.max(0, S.pi)];
      function rang(g, t, l, c) { return '<li' + (c ? ' class="' + c + '"' : '') + '><div>' + g + '</div><div><p class="br-main" lang="' + CODE + '">' + (l ? '<em>' + apos(l) + '</em>' + avecVirgule(l).slice(l.length) + ' ' : '') + apos(t) + '</p></div></li>'; }
      return '<header><h2>La fiche corrigée</h2><span>' + fr('Une réponse possible') + '</span></header><ul>' + I.map(function (x, i) {
        return rang('<b><span class="br-cache">Paragraphe </span>' + (i + 1) + '</b><small>' + fr(x.lien ? MARGE[x.lien[0]] : x.role) + '</small>', x.garde, x.liaison);
      }).join('') + pi.cotes.map(function (x) { return rang('<small class="enc">' + fr(x[0]) + '</small>', x[1]); }).join('') + rang('<small class="enc">La question</small>', pi.question, '', 'maq') + '</ul>';
    }
    function fin() { return S.e === 'fin'; }

    function dessiner() {
      main.classList.toggle('prete', fin());
      main.classList.toggle('lire', S.k < 0);
      document.body.classList.toggle('q3-lit', S.k < 0 && (L.e === 'pendant' || L.e === 'retenu'));
      onglets.innerHTML = (LU ? '<button type="button" data-k-par="-1"' + (S.k < 0 ? ' aria-current="step"' : '') + ' class="' + (S.lu ? 'fait' : '') + '">' + (S.lu && S.k >= 0 ? '<i aria-hidden="true">✓ </i>' : '') + 'Lire</button>' : '') + P.map(function (p, i) { var ok = !!reste(i); return '<button type="button" data-k-par="' + i + '"' + (S.k === i ? ' aria-current="step"' : '') + ' aria-label="Paragraphe ' + (i + 1) + (ok ? ', fait' : '') + '" class="' + (ok ? 'fait' : '') + '">' + (ok && S.k !== i ? '<i aria-hidden="true">✓ </i>' : '') + (i + 1) + '</button>'; }).join('') +
        '<button type="button" data-k-par="' + NP + '"' + (S.k === NP ? ' aria-current="step"' : '') + '>Commenter</button>';
      carte.innerHTML = fin() ? carteFin() : S.k < 0 ? carteLire() : S.k < NP ? carteParagraphe(S.k) : carteCommenter();
      if (fin()) carte.querySelector('.br-act').insertAdjacentElement('afterend', ajoutFlashcards(J));
      fiche.innerHTML = '<header><h2>Ma fiche de colle</h2><span>' + dateLongue(J.date).replace(/^\S+ /, '') + '</span></header><ul>' + P.map(function (p, i) { return rangParagraphe(i); }).join('') + rangsCommentaire() + '</ul>';
      corr.hidden = !fin(); corr.innerHTML = fin() ? ficheCorrigee() : '';
    }
    function aller(k, e) {
      if (LU) neufLecture();
      S.k = k; S.e = e || premiere(k); garder();
      noterEtape(J.date, k < NP ? 1 : 2);
      if (S.e === 'fin') { var l = lireFaits(); if (l.indexOf(J.date) === -1) { l.push(J.date); ecrire(CLE_FAITS, l); } }
      dessiner();
      /* le haut de l'étape sous la barre du site, et le titre de l'étape annoncé */
      var nav = document.querySelector('nav.sn'), marge = (nav ? nav.offsetHeight : 60) + 20, haut = fin() ? fiche : onglets, zt = fiche.querySelector('textarea');
      var y = haut.getBoundingClientRect().top, dy = y < marge - 20 || y > window.innerHeight * 0.4 ? y - marge : 0;
      if (zt) dy = Math.max(dy, zt.getBoundingClientRect().bottom + 90 - window.innerHeight);   /* pour écrire : la zone de la fiche entière à l'écran */
      if (dy) window.scrollTo({ top: window.pageYOffset + dy, behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
      var h = carte.querySelector('h2'); if (h) h.focus({ preventScroll: true });
    }
    function suite() {
      var l = etapes(S.k), n = l.indexOf(S.e);
      if (n < l.length - 1) return aller(S.k, l[n + 1]);
      if (S.k < NP) return aller(S.k + 1);
      aller(NP, 'fin');
    }

    main.addEventListener('click', function (ev) {
      var b = ev.target.closest('button'); if (!b) return;
      if (b.getAttribute('data-lec')) return lecture(b.getAttribute('data-lec'));
      var c = b.getAttribute('data-c'), a = b.getAttribute('data-a'), k = b.getAttribute('data-k-par'), p = b.getAttribute('data-piste');
      if (c) {
        if (S.r[c] !== undefined && S.r[c] === +b.getAttribute('data-k')) return;
        S.r[c] = +b.getAttribute('data-k'); garder(); dessiner();
        var m = carte.querySelector('[data-c="' + c + '"][data-k="' + S.r[c] + '"]'); if (m) m.focus({ preventScroll: true });
      } else if (k !== null) aller(+k);
      else if (p !== null) {
        if (S.pi !== +p) { S.pi = +p; S.c = {}; S.cok = false; delete S.r.b; }
        garder(); dessiner(); carte.querySelector('[data-piste="' + p + '"]').focus({ preventScroll: true });
      } else if (b.getAttribute('data-con')) {
        var q = b.getAttribute('data-con').split('-'), i = S.k, texte = reste(i);
        S.co[i] = [q[0], +q[1]]; S.t[i] = debut(i) + texte; suite();
        var z = fiche.querySelector('textarea'); if (z) { z.focus({ preventScroll: true }); z.setSelectionRange(z.value.length, z.value.length); }
      } else if (a === 'changer') aller(S.k, 'l');
      else if (a === 'suite') suite();
      else if (a === 'aide') { aide[S.k < NP ? 's' + S.k : 'cotes'] = true; dessiner(); fiche.querySelector('textarea').focus({ preventScroll: true }); }
      else if (a === 'verifier') { if (!reste(S.k)) return fiche.querySelector('textarea').focus(); if (S.z[S.k]) return suite(); S.z[S.k] = true; garder(); relire(); }
      else if (a === 'cotes') { S.cok = true; suite(); }
      else if (a === 'question') { if (!plein(S.q)) return fiche.querySelector('textarea').focus(); if (S.zq) return suite(); S.zq = true; garder(); relire(); }
      else if (a === 'recommencer' && window.confirm('Effacer ta fiche et recommencer ce texte ?')) { S = neuf(); aide = {}; aller(DEPART); }
    });
    /* La correction suit la frappe, sans redessiner la zone de texte */
    function relire() {
      var par = S.k < NP, v = par ? reste(S.k) : plein(S.q), on = (par ? S.z[S.k] : S.zq) && v, l = on ? (par ? verifier(S.k) : verifierQuestion()) : [];
      var u = fiche.querySelector('.br-encre'), b = fiche.querySelector('.actif .br-btn');
      if (u) u.innerHTML = encre(l);
      if (b) b.textContent = on ? (par ? bouton(l) : bouton(l).replace('continue', 'termine')) : 'Vérifier';
    }
    main.addEventListener('input', function (ev) {
      var id = ev.target.id, v = ev.target.value;
      if (id === 'br-t') S.t[S.k] = v; else if (id === 'br-q') S.q = v; else if (/^br-c\d$/.test(id)) S.c[+id.slice(4)] = v; else return;
      garder(); if (id.indexOf('br-c') !== 0) relire();
    });

    /* ── Bas de page : mots, article d'origine ── */
    var V = J.vocabulaire, tt = V.theme.titre, dm = el('details', 'br-det', '<summary>Les ' + (V.essentiels.length + V.theme.mots.length) + ' mots à retenir de ce texte</summary>'), lv = el('div', 'listes-vocab');
    lv.appendChild(listeVocab('Les essentiels', V.essentiels)); lv.appendChild(listeVocab(tt.charAt(0).toUpperCase() + tt.slice(1), V.theme.mots));
    dm.appendChild(lv); dm.appendChild(ajoutFlashcards(J)); bas.appendChild(dm);
    bas.appendChild(el('p', 'br-pied', (J.texte.article ? '<span>Texte adapté de notre article <a href="' + J.texte.url + '">« ' + fr(J.texte.article) + ' »</a></span>' : '') + '<a href="index.html">← Tous les textes</a>'));

    if (LU) neufLecture();
    noterEtape(J.date, 1);
    dessiner();
  }

  /* Surligne dans un texte brut les passages (groupes de morceaux), avec un numéro après le dernier morceau */
  function marquer(texte, groupes, cols) {
    var plages = [];
    groupes.forEach(function (morceaux, k) {
      morceaux.forEach(function (m, j) {
        var depuis = 0, i;
        do { i = texte.indexOf(m, depuis); depuis = i + 1; } while (i > -1 && plages.some(function (p) { return i < p.b && i + m.length > p.a; }));
        if (i > -1) plages.push({ a: i, b: i + m.length, k: k, num: j === morceaux.length - 1 });
      });
    });
    plages.sort(function (x, y) { return x.a - y.a; });
    var h = '', pos = 0;
    plages.forEach(function (p) {
      h += texte.slice(pos, p.a) + '<span class="q2-pa" style="--c:' + cols[p.k] + '">' + texte.slice(p.a, p.b) + (p.num ? '<sup>' + (p.k + 1) + '</sup>' : '') + '</span>';
      pos = p.b;
    });
    return h + texte.slice(pos);
  }

  function listeVocab(titre, mots) {
    var b = el('div', 'liste-vocab');
    b.appendChild(el('div', 'liste-tete', '<b>' + fr(titre) + '</b><span>' + mots.length + ' mots</span>'));
    b.appendChild(el('div', 'liste-mots', mots.map(function (m) {
      return '<div class="mot"><div class="en">' + apos(m.en) + '</div><div class="fr">' + fr(m.fr) + '</div></div>';
    }).join('')));
    return b;
  }

  var syncPret = null;
  function charger(src) {
    return new Promise(function (ok, ko) {
      var s = document.createElement('script');
      s.src = src; s.onload = ok; s.onerror = ko;
      document.head.appendChild(s);
    });
  }
  function chargerSync() {
    if (!syncPret) syncPret = Promise.all([
      window.ECGFlashSync ? null : charger(RACINE + 'flashcards/synchro.js'),
      window.ECG_FC_CATALOGUE ? null : charger(RACINE + 'flashcards/donnees/catalogue.js?v=' + Math.floor(Date.now() / 60000))
    ]).then(function () {
      if (!window.ECGFlashSync) throw new Error('synchro.js');
      return window.ECGFlashSync;
    }, function (e) { syncPret = null; throw e; });
    return syncPret;
  }
  function ajoutFlashcards(J) {
    var lien = RACINE + 'flashcards/index.html#paquet/' + LANGUE;
    var box = el('div', 'fc-ajout');
    var tu = J.modele === 3, vos = tu ? 'tes' : 'vos', votre = tu ? 'ta' : 'votre';
    function coche(D) {
      var j = D && D.prefs && D.prefs.jours && D.prefs.jours[LANGUE];
      return !!(D && Array.isArray(D.mes) && D.mes.indexOf(LANGUE) !== -1 && Array.isArray(j) && j.indexOf(J.date) !== -1);
    }
    function afficher(ajoute, juste) {
      box.classList.toggle('fait', ajoute);
      box.innerHTML = ajoute
        ? '<div class="fc-ajout-texte"><b>' + typo(juste ? 'Mots ajoutés à ' + vos + ' flashcards' : 'Les mots de ce texte sont dans ' + vos + ' flashcards') + '</b>' +
          '<span>' + typo('Ses mots reviendront au bon moment dans ' + votre + ' révision d’' + LANGUE + ', sur tous ' + vos + ' appareils.') + '</span></div>' +
          '<a class="fc-ajout-btn" href="' + lien + '">' + typo('Réviser mes flashcards →') + '</a>'
        : '<div class="fc-ajout-texte"><b>' + typo('Garder ces mots en mémoire') + '</b>' +
          '<span>' + typo((tu ? 'Ajoute' : 'Ajoutez') + ' les mots de ce texte à ' + vos + ' flashcards : ils reviendront au bon moment dans ' + votre + ' révision d’' + LANGUE + '.') + '</span></div>' +
          '<button type="button" class="fc-ajout-btn">' + typo('Ajouter à mes flashcards') + '</button>';
      var b = box.querySelector('button');
      if (b) b.addEventListener('click', function () {
        b.disabled = true;
        chargerSync().then(function (S) {
          var D = S.charger() || S.neuf();
          S.migrer(D, window.ECG_FC_CATALOGUE || []);
          if (!Array.isArray(D.mes)) D.mes = [];
          if (D.mes.indexOf(LANGUE) === -1) D.mes.push(LANGUE);
          var j = Array.isArray(D.prefs.jours[LANGUE]) ? D.prefs.jours[LANGUE] : [];
          if (J.date && j.indexOf(J.date) === -1) j.push(J.date);
          D.prefs.jours[LANGUE] = j;
          S.enregistrer(D);
          S.synchroniser();
          afficher(true, true);
        }).catch(function () {
          b.disabled = false;
          b.textContent = 'Réessayer';
        });
      });
    }
    var D0 = null;
    try {
      var u = window.ECGAuth && window.ECGAuth.current && window.ECGAuth.current();
      D0 = JSON.parse(localStorage.getItem('ecg-flashcards:v1' + (u && u.email ? ':' + u.email : '')) || 'null');
    } catch (e) { D0 = null; }
    afficher(coche(D0), false);
    return box;
  }

  /* ═══════════ Index de l'espace ═══════════ */
  function construireIndex() {
    document.body.classList.add('q2', 'l-' + LANGUE);
    var JOURS = (window.QUOTIDIEN_JOURS || []).slice().sort(function (a, b) { return a.date < b.date ? 1 : -1; });
    var faits = lireFaits(), etapes = lire(CLE_ETAPES, {}) || {};
    function statut(d) { return faits.indexOf(d) !== -1 || etapes[d] >= 5 ? 'fait' : etapes[d] ? 'encours' : 'afaire'; }
    var nFaits = JOURS.filter(function (j) { return statut(j.date) === 'fait'; }).length;

    /* Le jour en cours : où l'élève s'est arrêté */
    var une = document.querySelector('.q2-une');
    if (une) {
      var d = une.getAttribute('data-date'), fini = statut(d) === 'fait', e;
      var jd = JOURS.filter(function (j) { return j.date === d; })[0] || {}, ET = jd.colle ? ETAPES_COLLE : ETAPES, NE = ET.length;
      e = Math.min(etapes[d] || 0, NE);
      var prog = une.querySelector('.q2-une-prog'), btn = une.querySelector('.q2-une-btn');
      if (fini) {
        prog.innerHTML = '<div class="q2-up-l"><span>Texte terminé</span><b>' + NE + ' étapes sur ' + NE + '</b></div><div class="q2-up-b"><i style="width:100%"></i></div>';
        btn.textContent = 'Relire le texte';
      } else if (e > 0) {
        var reste = ET.slice(e - 1).reduce(function (t, x) { return t + x[2]; }, 0);
        prog.innerHTML = '<div class="q2-up-l"><span>' + fr('Tu t\'es arrêté à : ' + ET[e - 1][1].toLowerCase()) + '</span><b>' + e + ' étape' + (e > 1 ? 's' : '') + ' sur ' + NE + '</b></div><div class="q2-up-b"><i style="width:' + Math.round(e / NE * 100) + '%"></i></div>';
        btn.textContent = 'Reprendre · ' + reste + ' min restantes';
      } else {
        prog.innerHTML = '<div class="q2-up-l"><span>Pas encore commencé</span><b>0 étape sur ' + NE + '</b></div><div class="q2-up-b"><i style="width:0"></i></div>';
        btn.textContent = 'Commencer · ' + ET.reduce(function (t, x) { return t + x[2]; }, 0) + ' min';
      }
    }

    /* Ma régularité : anneau des jours faits, série et record */
    var reg = document.getElementById('regularite');
    if (reg) {
      /* deux textes par semaine : on compte les semaines où au moins un texte a été fait */
      var lundi = function (iso) { var t = Date.parse(iso + 'T12:00:00Z'); return Math.floor((t / 86400000 + 3) / 7); };
      var record = 0, run = 0, prec = null, serie = 0;
      faits.map(lundi).sort(function (a, b) { return a - b; }).forEach(function (w) {
        if (w === prec) return;
        run = prec !== null && w - prec === 1 ? run + 1 : 1;
        if (run > record) record = run;
        prec = w; serie = run;
      });
      if (prec !== null && JOURS.length && lundi(JOURS[0].date) - prec > 1) serie = 0;
      var tot = JOURS.length || 1, r = 64, per = 2 * Math.PI * r, part = Math.min(1, nFaits / tot);
      reg.innerHTML = '<div class="q2-lab">Ma régularité</div><div class="q2-anneau"><svg viewBox="0 0 160 160" aria-hidden="true"><circle cx="80" cy="80" r="' + r + '" fill="none" stroke="#24252c" stroke-width="12"></circle>' +
        (part > 0 ? '<circle cx="80" cy="80" r="' + r + '" fill="none" stroke="var(--acc)" stroke-width="12" stroke-linecap="round" stroke-dasharray="' + (per * part).toFixed(1) + ' ' + per.toFixed(1) + '" transform="rotate(-90 80 80)"></circle>' : '') + '</svg>' +
        '<div><b>' + nFaits + '</b><span>texte' + (nFaits > 1 ? 's' : '') + ' sur ' + JOURS.length + '</span></div></div>' +
        '<div class="q2-reg-chiffres"><div><b>' + serie + '</b><span>' + (serie > 1 ? 'semaines de suite' : 'semaine de suite') + '</span></div><div><b>' + record + '</b><span>record</span></div></div>' + semaine();
    }

    /* Les 7 derniers textes : fait, commencé ou à faire */
    function semaine() {
      var h = JOURS.slice(0, 7).reverse().map(function (j) {
        return '<a href="jour-' + j.date + '.html" class="q2-rs ' + statut(j.date) + '" title="' + esc('Texte ' + j.numero + ' · ' + dateLongue(j.date, false)) + '"><i></i><span>' + j.numero + '</span></a>';
      }).join('');
      return '<div class="q2-reg-sem"><div class="q2-lab">Les derniers textes</div><div class="q2-rs-l">' + h + '</div></div>';
    }

    /* Les points de grammaire des textes : les leçons qui reviennent le plus */
    var pv = document.getElementById('points-vus');
    if (pv) {
      var cpt = {};
      JOURS.forEach(function (j) { (j.lecons || []).forEach(function (n) { cpt[n] = (cpt[n] || 0) + 1; }); });
      var top = Object.keys(cpt).sort(function (a, b) { return cpt[b] - cpt[a] || a - b; }).slice(0, 5), max = top.length ? cpt[top[0]] : 1;
      pv.innerHTML = '<div class="q2-pv-tete"><div class="q2-lab">La grammaire des textes</div><span>sur ' + JOURS.length + ' texte' + (JOURS.length > 1 ? 's' : '') + '</span></div>' +
        top.map(function (n) {
          return '<a class="q2-pv" href="../lecon' + n + '.html"><span>' + fr(LECONS[n] || 'Leçon ' + n) + '</span><i><u style="width:' + Math.round(cpt[n] / max * 100) + '%"></u></i><b>' + cpt[n] + '</b></a>';
        }).join('') + '<p class="q2-pv-bas">Chaque point renvoie à sa leçon de 1re année.</p>';
    }

    /* Flashcards : cartes de la langue à revoir aujourd'hui (compteur commun de flashcards/synchro.js), sinon le nombre de mots */
    var fc = document.getElementById('fc-carte');
    if (fc) {
      var mots = JOURS.reduce(function (t, j) { return t + (j.mots || 0); }, 0);
      fc.href = RACINE + 'flashcards/index.html#paquet/' + LANGUE;
      var carteFc = function () {
        var c = window.ECGFlashSync && window.ECGFlashSync.compte, n = (c && c.paquets[LANGUE]) || 0;
        fc.innerHTML = '<div class="q2-lab clair">Flashcards</div>' + (n
          ? '<b>' + n + '</b><span>carte' + (n > 1 ? 's' : '') + ' à revoir aujourd’hui</span>'
          : '<b>' + mots + '</b><span>mots dans les textes, à garder en mémoire</span>') + '<em>Réviser →</em>';
      };
      carteFc();
      document.addEventListener('ecg:flashcards', carteFc);
    }

    /* Le thème du jour (flashcards/themes/liste.js) */
    var tj = document.getElementById('theme-jour');
    if (tj) {
      var s = document.createElement('script');
      s.src = RACINE + 'flashcards/themes/liste.js?v=' + Math.floor(Date.now() / 60000);
      s.onload = function () {
        var l = window.ECG_THEMES && window.ECG_THEMES[LANGUE], x = l && l[0];
        if (!x) return;
        var R = null;
        try {
          var u = window.ECGAuth && window.ECGAuth.current && window.ECGAuth.current();
          var D2 = JSON.parse(localStorage.getItem('ecg-flashcards:v1' + (u && u.email ? ':' + u.email : '')) || 'null');
          R = D2 && D2.prefs && D2.prefs.themes && D2.prefs.themes[LANGUE + '/' + x.date];
        } catch (er) { R = null; }
        tj.innerHTML = '<div class="q2-lab">Le thème du jour</div><div class="q2-tj-titre">' + fr(x.titre) + '</div>' +
          (R && R.r ? '<div class="q2-tj-note">Ta note <b>' + String(R.n || 0).replace('.', ',') + ' / 20</b></div>' : '<p class="q2-tj-p">De 1 à 5 phrases à traduire, corrigées et notées sur 20.</p>') +
          '<div class="q2-tj-act"><a class="q2-tj-btn" href="' + RACINE + 'flashcards/theme.html#' + LANGUE + '/' + x.date + '">' + (R && R.r ? 'Voir la correction' : 'Faire le thème') + '</a><a href="' + RACINE + 'flashcards/themes.html#' + LANGUE + '">Tous mes thèmes →</a></div>';
        tj.hidden = false;
      };
      document.head.appendChild(s);
    }

    /* Les derniers jours (7 au plus), quand il y en a plusieurs */
    var sem = document.getElementById('semaine');
    if (sem && JOURS.length > 1) {
      sem.innerHTML = '<div class="q2-ix-h"><h2>Les derniers textes</h2></div><div class="q2-sem">' + JOURS.slice(0, 7).map(function (j) {
        var st = statut(j.date);
        return '<a class="q2-sem-c" href="jour-' + j.date + '.html"><span class="q2-sem-img" style="background-image:url(\'' + j.image + '\')"><span>Texte ' + j.numero + '</span>' +
          (st === 'fait' ? '<i class="ok">✓</i>' : st === 'encours' ? '<i class="ec">À finir</i>' : '') + '</span><b>' + apos(j.titre) + '</b></a>';
      }).join('') + '</div>';
    } else if (sem) sem.hidden = true;

    /* Tous les jours : recherche, liste par mois, calendrier */
    var liste = document.getElementById('tous-liste'), rech = document.getElementById('tous-recherche'), plus = 8, voirTout = false;
    function rendreListe() {
      var q = (rech && rech.value || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').trim();
      var l = JOURS.filter(function (j) { return !q || (j.titre + ' ' + j.date + ' texte ' + j.numero).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').indexOf(q) !== -1; });
      var vus = voirTout || q ? l : l.slice(0, plus), h = '', mois = '';
      vus.forEach(function (j) {
        var m = new Date(j.date + 'T12:00:00').toLocaleDateString('fr-FR', { month: 'long', year: 'numeric' });
        if (m !== mois) { h += '<div class="q2-tl-mois">' + m + '</div>'; mois = m; }
        var st = statut(j.date);
        h += '<a class="q2-tl" href="jour-' + j.date + '.html"><span class="q2-tl-j">' + (+j.date.slice(8)) + '</span><span class="q2-tl-img" style="background-image:url(\'' + j.image + '\')"></span>' +
          '<span class="q2-tl-t"><span>Texte ' + j.numero + '</span><b>' + apos(j.titre) + '</b></span><span class="q2-tl-st ' + st + '">' + (st === 'fait' ? 'Terminé' : st === 'encours' ? 'En cours' : 'À faire') + '</span></a>';
      });
      if (!l.length) h = '<p class="q2-tl-vide">Aucun texte ne correspond à cette recherche.</p>';
      if (!voirTout && !q && l.length > plus) h += '<button type="button" class="q2-tl-plus">Voir les ' + (l.length - plus) + ' textes précédents →</button>';
      liste.innerHTML = h;
      var bp = liste.querySelector('.q2-tl-plus');
      if (bp) bp.addEventListener('click', function () { voirTout = true; rendreListe(); });
    }
    if (liste) { rendreListe(); if (rech) rech.addEventListener('input', rendreListe); }
    var tete = document.getElementById('tous-nb');
    if (tete) tete.textContent = JOURS.length + ' texte' + (JOURS.length > 1 ? 's' : '');
    calendrier(JOURS, statut);
  }

  function calendrier(JOURS, statut) {
    var cote = document.getElementById('cote');
    if (!cote || !JOURS.length) return;
    var dispo = {};
    JOURS.forEach(function (j) { dispo[j.date] = 'jour-' + j.date + '.html'; });
    var dernier = JOURS[0].date, an = +dernier.slice(0, 4), mois = +dernier.slice(5, 7);
    var nbJ = new Date(an, mois, 0).getDate(), decal = (new Date(an, mois - 1, 1).getDay() + 6) % 7;
    var nom = new Date(an, mois - 1, 1).toLocaleDateString('fr-FR', { month: 'long', year: 'numeric' });
    var nf = 0, h = ['L', 'M', 'M', 'J', 'V', 'S', 'D'].map(function (j) { return '<span class="q2-cal-s">' + j + '</span>'; }).join('');
    for (var i = 0; i < decal; i++) h += '<span></span>';
    for (var d = 1; d <= nbJ; d++) {
      var iso = an + '-' + ('0' + mois).slice(-2) + '-' + ('0' + d).slice(-2), st = dispo[iso] ? statut(iso) : '';
      if (st === 'fait') nf++;
      h += dispo[iso] ? '<a class="q2-cal-j ' + st + (iso === dernier ? ' dernier' : '') + '" href="' + dispo[iso] + '" aria-label="Texte du ' + d + '">' + d + '</a>' : '<span class="q2-cal-j">' + d + '</span>';
    }
    cote.innerHTML = '<div class="q2-cal-tete"><b>' + nom.charAt(0).toUpperCase() + nom.slice(1) + '</b><span>' + nf + ' texte' + (nf > 1 ? 's' : '') + ' fait' + (nf > 1 ? 's' : '') + '</span></div>' +
      '<div class="q2-cal">' + h + '</div><div class="q2-cal-leg"><span><i class="fait"></i>fait</span><span><i class="afaire"></i>à faire</span></div>';
  }

  function demarrer() {
    if (window.JOUR && document.getElementById('jour')) (window.JOUR.modele === 3 ? construireColle : construireJour)(window.JOUR);
    else if (document.getElementById('q2-index')) construireIndex();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', demarrer);
  else demarrer();
})();
