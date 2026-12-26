/* Les langues au quotidien, nouvelle formule (maquettes validées par le propriétaire, décembre 2026 :
   toile « Anglais au quotidien · refonte », planches Espace et Jour A4).
   - Page du jour : window.JOUR (bloc <script id="donnees">, champ modele: 2) → texte annoté, un point de grammaire
     à la fois (onglets, schéma propre à chaque point), vocabulaire, traduction expliquée passage par passage, bilan.
   - Texte de colle (champ modele: 3, maquette A validée en décembre 2026, toile « Le texte du jour en mode colle ») :
     construireColle → trois onglets, Décortiquer (grammaire), Résumer, Commenter. CSS : quotidien-3.css.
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
  var ETAPES_COLLE = [['decortiquer', 'Décortiquer', 10], ['resumer', 'Résumer', 8], ['commenter', 'Commenter', 7]];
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

  /* ═══════════ Texte de colle : décortiquer, résumer, commenter (modele: 3) ═══════════ */
  function construireColle(J) {
    document.body.classList.add('q2', 'q3', 'l-' + LANGUE);
    var G = J.grammaire, K = ETAPES_COLLE, CLE = 'ecg-' + LANGUE + '-colle:' + J.date;
    var sauve = lire(CLE, {}) || {}, point = 0, mode = 0, etroit = window.matchMedia('(max-width: 900px)');
    function garder(k, v) { sauve[k] = v; ecrire(CLE, sauve); }
    function min() { return K.reduce(function (t, e) { return t + e[2]; }, 0); }
    function brut(p) { return apos(p.replace(/\[\d+\|([^\]]+)\]/g, '$1').replace(/\{([^|}]+)\|[^}]+\}/g, '$1')); }
    function par(n) { return '<b class="q3-par p' + n + '">§' + n + '</b>'; }
    function bascule(voir, cacher) { return '<span class="q3-bas"><i>' + voir + '</i><i>' + cacher + '</i></span>'; }

    var hero = document.getElementById('hero');
    hero.className = 'q3-tete';
    hero.innerHTML = '<div class="q3-photo">' + (J.image ? '<img src="' + J.image + '" alt="' + esc(J.alt || '') + '">' : '') + '</div><div class="q3-titre"><span class="q3-sur">Texte ' + J.numero + ' · ' + dateLongue(J.date) + '</span><h1 lang="' + CODE + '">' + apos(J.titre) + '</h1>' +
      '<p>' + fr('Un texte de colle, travaillé comme en colle : on le décortique, on le résume, puis on le commente. Compte ' + min() + ' minutes.') + '</p></div>';

    var main = document.getElementById('jour');
    main.className = 'q3-page'; main.innerHTML = '';
    var sous = ['La grammaire', 'Le compte rendu', 'La problématique'];
    var onglets = el('div', 'q3-onglets'); onglets.setAttribute('role', 'tablist');
    K.forEach(function (k, i) {
      var b = el('button', null, '<b>' + k[1] + '</b><span>' + fr(sous[i]) + '</span>');
      b.type = 'button'; b.id = 'onglet-' + k[0]; b.setAttribute('role', 'tab');
      b.addEventListener('click', function () { choisir(i); });
      onglets.appendChild(b);
    });
    var corps = el('div', 'q3-corps'), feuille = el('section', 'q3-feuille'), panneau = el('section', 'q3-panneau'), dessous = el('div', 'q3-dessous');
    feuille.setAttribute('aria-label', 'Le texte'); panneau.setAttribute('role', 'tabpanel');
    main.appendChild(onglets); main.appendChild(corps); main.appendChild(dessous);

    var consignes = ['Six tournures à savoir refaire. Touche un passage pour l\'ouvrir.'.replace('Six', ['', '', '', '', 'Quatre', 'Cinq', 'Six', 'Sept'][G.length] || G.length),
      'Ce qui compte reste en noir, une phrase par paragraphe. Le reste est du détail.',
      J.commentaire.pistes.length > 1 ? 'Deux phrases font débat : chacune peut ouvrir un commentaire.' : 'Une phrase fait débat : c\'est elle qui ouvre le commentaire.'];

    function texte() {
      var h = '<p class="q3-consigne">' + fr(consignes[mode]) + '</p>';
      J.texte.paragraphes.forEach(function (p, i) {
        var n = i + 1, t;
        if (mode === 0) {
          t = apos(p).replace(/\[(\d+)\|([^\]]+)\]/g, function (m, k, x) { return '<button type="button" class="q3-m c' + k + (k - 1 === point ? ' on' : '') + '" data-p="' + k + '" aria-pressed="' + (k - 1 === point) + '">' + x + '</button>'; })
            .replace(/\{([^|}]+)\|([^}]+)\}/g, function (m, w, tr) { return '<span class="q2-glose" tabindex="0" data-tr="' + esc(typo(tr)) + '">' + w + '</span>'; });
        } else {
          t = brut(p);
          (mode === 1 ? J.resume.idees : J.commentaire.pistes).forEach(function (x) {
            if (x.par === n) t = t.replace(apos(x.phrase), function (f) { return '<mark class="p' + n + '">' + f + '</mark>'; });
          });
        }
        h += '<div class="q3-p" data-n="' + n + '"><span class="q3-n' + (mode ? ' p' + n : '') + '">§' + n + '</span><p lang="' + CODE + '">' + t + '</p></div>';
      });
      var mots = [];
      J.texte.paragraphes.forEach(function (p) { p.replace(/\{([^|}]+)\|([^}]+)\}/g, function (m, w, tr) { mots.push('<span><b lang="' + CODE + '">' + apos(w) + '</b> ' + fr(tr) + '</span>'); }); });
      h += '<div class="q3-mots"><h2>Les mots du texte</h2><div>' + mots.join('') + '</div></div>';
      if (J.texte.article) h += '<p class="q3-source">Texte adapté de notre article <a href="' + J.texte.url + '">« ' + fr(J.texte.article) + ' »</a></p>';
      feuille.className = 'q3-feuille mode' + mode;
      feuille.innerHTML = h;
    }

    function vueGrammaire() {
      var g = G[point], pg = g.pieges[0], l = (g.liens || [{ lecon: g.lecon, ancre: g.ancre, libelle: g.libelle }]);
      panneau.className = 'q3-panneau c' + (point + 1);
      panneau.innerHTML = '<div class="q3-nums">' + G.map(function (x, i) { return '<button type="button" class="c' + (i + 1) + (i === point ? ' on' : '') + '" data-p="' + (i + 1) + '" aria-label="' + esc(fr('Tournure ' + (i + 1) + ' : ' + x.titre)) + '" aria-pressed="' + (i === point) + '">' + (i + 1) + '</button>'; }).join('') + '</div>' +
        '<h2>' + fr(g.titre) + '</h2><p class="q3-regle">' + fr(g.regle) + '</p>' +
        '<div class="q3-phrase">' + g.blocs.map(function (b) { return '<div><b lang="' + CODE + '">' + apos(b[0]) + '</b><span>' + fr(b[1]) + '</span></div>'; }).join('') + '</div>' +
        '<div class="q3-faute"><h3>La faute à éviter</h3><p lang="' + CODE + '"><s>' + apos(pg[0]) + '</s><b>' + apos(pg[1]) + '</b></p><p>' + fr(pg[2]) + '</p></div>' +
        '<div class="q3-suite"><span>' + l.map(function (x) { return lecon(x.lecon, x.ancre, x.libelle); }).join('') + '</span><button type="button" class="q3-btn" data-a="suite">' + (point < G.length - 1 ? 'Point suivant' : 'Passer au résumé') + ' →</button></div>';
      return '<section class="q3-aussi"><h2>Et aussi dans le texte</h2><div>' + J.aussi.map(function (x) {
        return '<div><b lang="' + CODE + '">' + apos(x.ext).replace(/<(\/?)mark>/g, '<$1em>') + '</b><span>' + fr(x.regle) + ' <a href="../lecon' + x.lecon + '.html' + (x.ancre ? '#' + x.ancre : '') + '">Leçon ' + x.lecon + ' →</a></span></div>';
      }).join('') + '</div></section>';
    }

    function vueResume() {
      var V = J.resume;
      panneau.className = 'q3-panneau';
      panneau.innerHTML = '<h2>Dis l’essentiel avec tes mots</h2><p class="q3-regle">' + fr('En colle, le résumé montre que tu as compris. Parle 2 minutes : regroupe les idées qui vont ensemble, sans forcément suivre l\'ordre du texte. Affirme-les directement, sans « l\'auteur explique que ».') + '</p>' +
        V.idees.map(function (x, i) { return '<details class="q3-idee"' + (i ? '' : ' open') + '><summary>' + par(x.par) + '<span>' + fr(x.role) + '</span>' + bascule('Voir', 'Cacher') + '</summary><p lang="' + CODE + '">' + apos(x.garde) + '</p></details>'; }).join('') +
        '<label class="q3-lab" for="q3-r">Ton résumé</label><textarea id="q3-r" rows="13" lang="' + CODE + '" placeholder="' + esc(apos(V.debut)) + '"></textarea>' +
        '<div class="q3-suite"><span id="q3-nb"></span><button type="button" class="q3-btn" data-a="modele" aria-expanded="false">Voir le résumé possible</button></div>';
      var ta = panneau.querySelector('textarea'), nb = panneau.querySelector('#q3-nb');
      function compter() { var n = (ta.value.match(/\S+/g) || []).length; nb.textContent = fr(n + (n > 1 ? ' mots' : ' mot') + ' · vise 220 à 250, soit 2 minutes à l\'oral'); }
      ta.value = sauve.r || ''; compter();
      ta.addEventListener('input', function () { garder('r', ta.value); compter(); });
      return '<section class="q3-modele" hidden><h2>Un résumé possible</h2>' + V.modele.map(function (bloc) {
        var vus = []; bloc.forEach(function (x) { if (vus.indexOf(x[2]) === -1) vus.push(x[2]); });
        return '<div class="q3-bloc"><div>' + vus.map(par).join('') + '</div><p lang="' + CODE + '">' + bloc.map(function (x) { return (x[0] ? '<b>' + apos(x[0]) + '</b> ' : '') + '<span class="p' + x[2] + '">' + apos(x[1]) + '</span>'; }).join(' ') + '</p></div>';
      }).join('') + '<p class="q3-leg">' + fr('Chaque couleur renvoie à un paragraphe du texte. En blanc, les mots de liaison à garder pour toutes tes colles.') + '</p></section>';
    }

    function vueCommentaire() {
      var C = J.commentaire, P = C.pistes, deux = P.length > 1;
      function etape(n, titre, corps) { return '<li><b class="q3-et">' + n + '</b><div><h3>' + fr(titre) + '</h3>' + corps + '</div></li>'; }
      panneau.className = 'q3-panneau';
      panneau.innerHTML = '<h2>Arrive à la bonne question</h2><p class="q3-regle">' + fr('Une problématique ne se devine pas : on part du texte et on resserre.') + '</p><ol class="q3-etapes">' +
        etape(1, 'Le sujet', '<p class="en" lang="' + CODE + '">' + apos(C.sujet[0]) + '</p><p>' + fr(C.sujet[1]) + '</p>') +
        etape(2, deux ? 'Ce qui coince : deux pistes' : 'Ce qui coince', P.map(function (x, i) { return '<div class="q3-piste p' + x.par + '"><span>' + (deux ? 'Piste ' + (i + 1) + ' · ' : '') + '§' + x.par + '</span><p class="en" lang="' + CODE + '">' + fr('« ' + x.phrase + ' »') + '</p><p>' + fr(x.note) + '</p></div>'; }).join('')) +
        etape(3, deux ? 'Choisis une piste et écris ta question' : 'Écris ta question', '<textarea id="q3-q" rows="3" lang="' + CODE + '" aria-label="Ta question" placeholder="' + esc(fr('En ' + LANGUE + ', en opposant deux idées si tu peux')) + '"></textarea>') +
        etape(4, 'Les trois pièges : la tienne y tombe-t-elle ?', C.pieges.map(function (x, i) { return '<details class="q3-piege"' + (i ? '' : ' open') + '><summary><span>' + fr(x[0]) + '</span>' + bascule('Exemple', 'Replier') + '</summary><p class="en" lang="' + CODE + '">' + apos(x[1]) + '</p><p>' + fr(x[2]) + '</p></details>'; }).join('')) +
        '</ol><div class="q3-suite"><span></span><button type="button" class="q3-btn" data-a="modele" aria-expanded="false">Comparer avec la mienne</button></div>';
      var ta = panneau.querySelector('textarea');
      ta.value = sauve.q || '';
      ta.addEventListener('input', function () { garder('q', ta.value); });
      return '<section class="q3-modele" hidden><h2>' + (deux ? 'Deux questions qui tiennent' : 'Une question qui tient') + '</h2><div class="q3-questions">' + P.map(function (x, i) {
        return '<div class="p' + x.par + '"><span>' + (deux ? 'Piste ' + (i + 1) + ' · ' : '') + '§' + x.par + '</span><p class="en" lang="' + CODE + '">' + apos(x.question) + '</p><p>' + fr(x.pourquoi) + '</p></div>';
      }).join('') + '</div></section>';
    }

    /* Ordinateur : texte à gauche, travail à droite. Téléphone : l'explication s'ouvre sous le paragraphe touché ;
       pour résumer et commenter, le travail d'abord et le texte derrière un bouton. */
    function placer() {
      corps.innerHTML = '';
      if (!etroit.matches) { feuille.hidden = false; corps.appendChild(feuille); corps.appendChild(panneau); if (mode === 0) panneau.appendChild(dessous); return; }
      if (mode === 0) {
        feuille.hidden = false; corps.appendChild(feuille);
        var m = feuille.querySelector('.q3-m.on'); (m ? m.closest('.q3-p') : feuille.lastChild).insertAdjacentElement('afterend', panneau);
        return;
      }
      var b = el('button', 'q3-relire', 'Relire le texte'); b.type = 'button'; b.setAttribute('aria-expanded', 'false');
      b.addEventListener('click', function () { feuille.hidden = !feuille.hidden; b.textContent = feuille.hidden ? 'Relire le texte' : 'Replier le texte'; b.setAttribute('aria-expanded', String(!feuille.hidden)); });
      corps.appendChild(panneau); corps.appendChild(dessous); corps.appendChild(b); feuille.hidden = true; corps.appendChild(feuille);
    }
    function dessiner() {
      if (panneau.parentNode) panneau.parentNode.removeChild(panneau);
      texte();
      dessous.innerHTML = [vueGrammaire, vueResume, vueCommentaire][mode]();
      main.insertBefore(dessous, fin);
      placer();
    }
    function choisir(i, sansBouger) {
      mode = i;
      onglets.querySelectorAll('button').forEach(function (b, k) { b.setAttribute('aria-selected', String(k === i)); });
      noterEtape(J.date, i + 1);
      dessiner();
      if (!sansBouger) { try { history.replaceState(null, '', '#' + K[i][0]); } catch (e) { /* page ouverte en local */ } onglets.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    }
    main.addEventListener('click', function (ev) {
      var p = ev.target.closest('button[data-p]'), a = ev.target.closest('[data-a]');
      if (p) { point = +p.getAttribute('data-p') - 1; dessiner(); }
      else if (a && a.getAttribute('data-a') === 'suite') {
        if (point < G.length - 1) { point++; dessiner(); if (etroit.matches) panneau.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
        else choisir(1);
      } else if (a) {
        var m = dessous.querySelector('.q3-modele'); m.hidden = !m.hidden; a.setAttribute('aria-expanded', String(!m.hidden));
        a.textContent = mode === 1 ? (m.hidden ? 'Voir le résumé possible' : 'Cacher le résumé possible') : (m.hidden ? 'Comparer avec la mienne' : 'Cacher les questions');
        if (!m.hidden) m.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      }
    });

    /* Bas de page : tout le vocabulaire, l'ajout aux flashcards, « J'ai terminé » */
    var fin = el('section', 'q3-fin'), V = J.vocabulaire, tt = V.theme.titre;
    var voc = el('details', 'q3-voc', '<summary><span>' + (V.essentiels.length + V.theme.mots.length) + ' mots à retenir de ce texte</span>' + bascule('Voir', 'Cacher') + '</summary>');
    var listes = el('div', 'listes-vocab');
    listes.appendChild(listeVocab('Les essentiels', V.essentiels));
    listes.appendChild(listeVocab(tt.charAt(0).toUpperCase() + tt.slice(1), V.theme.mots));
    voc.appendChild(listes); fin.appendChild(voc); fin.appendChild(ajoutFlashcards(J));
    var pied = el('div', 'q2-fin'), bT = el('button', 'termine'); bT.type = 'button';
    function majBouton() { var f = lireFaits().indexOf(J.date) !== -1; bT.classList.toggle('fait', f); bT.textContent = f ? 'Texte terminé ✓' : 'J’ai terminé ce texte'; }
    bT.addEventListener('click', function () { var l = lireFaits(), i = l.indexOf(J.date); if (i === -1) l.push(J.date); else l.splice(i, 1); ecrire(CLE_FAITS, l); majBouton(); });
    majBouton();
    pied.appendChild(bT); pied.appendChild(el('a', 'retour', '← Tous les textes')).href = 'index.html';
    fin.appendChild(pied); main.appendChild(fin);

    var i0 = K.map(function (k) { return '#' + k[0]; }).indexOf(location.hash);
    choisir(i0 > 0 ? i0 : 0, true);
    if (etroit.addEventListener) etroit.addEventListener('change', dessiner);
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
    function coche(D) {
      var j = D && D.prefs && D.prefs.jours && D.prefs.jours[LANGUE];
      return !!(D && Array.isArray(D.mes) && D.mes.indexOf(LANGUE) !== -1 && Array.isArray(j) && j.indexOf(J.date) !== -1);
    }
    function afficher(ajoute, juste) {
      box.classList.toggle('fait', ajoute);
      box.innerHTML = ajoute
        ? '<div class="fc-ajout-texte"><b>' + typo(juste ? 'Mots ajoutés à vos flashcards' : 'Les mots de ce texte sont dans vos flashcards') + '</b>' +
          '<span>' + typo('Ses mots reviendront au bon moment dans votre révision d’' + LANGUE + ', sur tous vos appareils.') + '</span></div>' +
          '<a class="fc-ajout-btn" href="' + lien + '">' + typo('Réviser mes flashcards →') + '</a>'
        : '<div class="fc-ajout-texte"><b>' + typo('Garder ces mots en mémoire') + '</b>' +
          '<span>' + typo('Ajoutez les mots de ce texte à vos flashcards : ils reviendront au bon moment dans votre révision d’' + LANGUE + '.') + '</span></div>' +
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
      var d = une.getAttribute('data-date'), fini = statut(d) === 'fait', e = etapes[d] || 0;
      var jd = JOURS.filter(function (j) { return j.date === d; })[0] || {}, ET = jd.colle ? ETAPES_COLLE : ETAPES, NE = ET.length;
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
