/* L'anglais au quotidien : construit la page du jour à partir de window.JOUR
   (bloc <script id="donnees"> de chaque page) et gère les exercices.
   Sur l'index, marque les jours terminés et remplit les compteurs. */
(function () {
  'use strict';

  /* Langues : leçons de grammaire de 1re année (../lecon<N>.html) et sens des cartes.
     La langue se lit dans l'adresse : premiere_annee/langues/<langue>/quotidien/… */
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
  /* Couleur d'un point de grammaire (pc1 … pc6 dans quotidien.css) */
  function couleur(n) { return ((n - 1) % 6) + 1; }

  /* Durée de chaque étape (minutes) ; le total affiché en tête en est la somme */
  var DUREES = { texte: 5, grammaire: 10, vocabulaire: 6, traduction: 7, bilan: 2 };
  var CLE_FAITS = 'ecg-' + LANGUE + '-quotidien-faits';
  var CLE_REVOIR = 'ecg-' + LANGUE + '-quotidien-a-revoir';  /* mots ratés, gardés d'un jour à l'autre */

  function lireFaits() {
    try { return JSON.parse(localStorage.getItem(CLE_FAITS) || '[]') || []; } catch (e) { return []; }
  }
  function ecrireFaits(l) {
    try { localStorage.setItem(CLE_FAITS, JSON.stringify(l)); } catch (e) { /* stockage indisponible */ }
  }

  function lireRevoir() {
    try { return JSON.parse(localStorage.getItem(CLE_REVOIR) || '[]') || []; } catch (e) { return []; }
  }

  /* Typographie française : espace insécable avant : ; ! ? % » et après « */
  function typo(s) {
    return String(s == null ? '' : s)
      .replace(/ ([:;!?%»])/g, ' $1')
      .replace(/« /g, '« ');
  }
  function normaliser(s) {
    return String(s).toLowerCase().replace(/[’‘]/g, "'").replace(/\s+/g, ' ').trim();
  }
  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }
  function flash(e) {
    e.classList.add('flash');
    setTimeout(function () { e.classList.remove('flash'); }, 1600);
  }

  /* Exercice à trous : items [{p: 'phrase avec ___', r: ['réponse', …], e: 'explication'}] */
  function exercice(ex) {
    var box = el('div', 'exo');
    box.appendChild(el('div', 'exo-consigne', typo(ex.consigne)));
    var ol = el('ol');
    var champs = [];
    ex.items.forEach(function (it) {
      var li = el('li');
      var morceaux = it.p.split('___');
      li.insertAdjacentHTML('beforeend', morceaux[0]);
      var inp = el('input', 'trou');
      inp.type = 'text';
      inp.setAttribute('autocomplete', 'off');
      inp.setAttribute('autocapitalize', 'off');
      inp.setAttribute('spellcheck', 'false');
      inp.setAttribute('aria-label', 'Réponse');
      inp.size = Math.max(6, (it.r[0] || '').length + 2);
      li.appendChild(inp);
      li.insertAdjacentHTML('beforeend', morceaux.slice(1).join('___'));
      li.appendChild(el('span', 'solution', '→ ' + it.r[0]));
      if (it.e) li.appendChild(el('span', 'expl', typo(it.e)));
      champs.push({ inp: inp, r: it.r.map(normaliser) });
      inp.addEventListener('keydown', function (ev) { if (ev.key === 'Enter') verifier(); });
      ol.appendChild(li);
    });
    box.appendChild(ol);
    var actions = el('div', 'exo-actions');
    var bV = el('button', 'bouton plein', 'Vérifier'); bV.type = 'button';
    var bC = el('button', 'bouton', 'Voir la correction'); bC.type = 'button';
    var score = el('span', 'score');
    function verifier() {
      var ok = 0;
      champs.forEach(function (c) {
        var v = normaliser(c.inp.value);
        var juste = v && c.r.indexOf(v) !== -1;
        c.inp.classList.toggle('juste', !!juste);
        c.inp.classList.toggle('faux', !juste && !!v);
        if (juste) ok++;
      });
      score.textContent = ok + ' / ' + champs.length + (ok === champs.length ? ' — parfait !' : '');
    }
    bV.addEventListener('click', verifier);
    bC.addEventListener('click', function () {
      var vue = box.classList.toggle('corrige');
      bC.textContent = vue ? 'Masquer la correction' : 'Voir la correction';
    });
    actions.appendChild(bV); actions.appendChild(bC); actions.appendChild(score);
    box.appendChild(actions);
    return box;
  }

  function enteteBloc(id, num, titre, duree) {
    var s = el('section', 'bloc'); s.id = id;
    s.appendChild(el('div', 'bloc-tete',
      '<span class="bloc-num">' + num + '</span><h2 class="bloc-titre">' + typo(titre) + '</h2>' +
      (duree ? '<span class="bloc-duree">' + duree + ' min</span>' : '')));
    return s;
  }

  function listeVocab(titre, mots) {
    var b = el('div', 'liste-vocab');
    b.appendChild(el('div', 'liste-tete', '<b>' + typo(titre) + '</b><span>' + mots.length + ' mots</span>'));
    b.appendChild(el('div', 'liste-mots', mots.map(function (m) {
      return '<div class="mot"><div class="en">' + m.en + '</div><div class="fr">' + typo(m.fr) + '</div></div>';
    }).join('')));
    return b;
  }

  function construireJour(J) {
    var total = Object.keys(DUREES).reduce(function (t, k) { return t + DUREES[k]; }, 0);
    var date = new Date(J.date + 'T12:00:00');
    var dateTxt = date.toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
    dateTxt = dateTxt.charAt(0).toUpperCase() + dateTxt.slice(1);

    /* En-tête : photo de l'article en plein cadre, assombrie vers le bas (maquette validée, novembre 2026) */
    var hero = document.getElementById('hero');
    hero.classList.toggle('sans-image', !J.image);
    hero.innerHTML =
      (J.image ? '<img class="hero-fond" src="' + J.image + '" alt="' + (J.alt || '').replace(/"/g, '&quot;') + '"><div class="hero-voile"></div>' : '') +
      '<div class="hero-txt"><div class="hero-sur mono"><span>Jour ' + J.numero + '</span><span class="point">·</span><span>' + dateTxt +
      '</span><span class="point">·</span><span>' + total + ' min</span></div>' +
      '<h1 lang="' + CODE + '">' + J.titre + '</h1>' +
      '<p>' + typo(J.chapo) + '</p></div>';

    var main = document.getElementById('jour');
    var nbG = J.grammaire.length;
    var cartesG = [];
    var s2 = null;

    /* 1. Le texte : chaque point de grammaire a sa couleur (pc1 … pc6) et sa pastille numérotée */
    var s1 = enteteBloc('texte', '1', 'Lire le texte', DUREES.texte);
    var outils = el('div', 'outils');
    var bRep = el('button', 'bouton on', 'Repères de grammaire'); bRep.type = 'button';
    var bGlo = el('button', 'bouton on', 'Aide au vocabulaire'); bGlo.type = 'button';
    outils.appendChild(bRep); outils.appendChild(bGlo);
    outils.appendChild(el('span', 'outils-note', typo('Chaque couleur = un point de grammaire, expliqué juste après.')));
    s1.appendChild(outils);
    var papier = el('article', 'texte reperes');
    papier.appendChild(el('div', 't-titre', J.texte.titre));
    papier.appendChild(el('div', 't-source', typo('Texte adapté de notre article : ') + '<a href="' + J.texte.url + '">' + typo(J.texte.article) + '</a>'));
    J.texte.paragraphes.forEach(function (p) {
      var para = el('p', null, p
        .replace(/\{([^{}|]+)\|([^{}]+)\}/g, '<span class="v" tabindex="0">$1<span class="bulle">$2</span></span>')
        .replace(/\[(\d+)\|([^\]]+)\]/g, function (m, n, txt) {
          return '<span class="g pc' + couleur(+n) + '" data-g="' + n + '"><button type="button" class="g-num" aria-label="Voir le point de grammaire ' + n + '">' + n + '</button>' + txt + '</span>';
        }));
      para.lang = CODE;
      papier.appendChild(para);
    });
    s1.appendChild(papier);
    bRep.addEventListener('click', function () { bRep.classList.toggle('on', papier.classList.toggle('reperes')); });
    bGlo.addEventListener('click', function () { bGlo.classList.toggle('on', !papier.classList.toggle('sans-gloses')); });
    papier.addEventListener('click', function (ev) {
      var v = ev.target.closest('.v');
      papier.querySelectorAll('.v.ouvert').forEach(function (o) { if (o !== v) o.classList.remove('ouvert'); });
      if (v) { v.classList.toggle('ouvert'); return; }
      var g = ev.target.closest('.g');
      if (g && papier.classList.contains('reperes')) aller(+g.getAttribute('data-g'));
    });
    main.appendChild(s1);

    /* 2. Comprendre la grammaire : un point à la fois, à la couleur du texte.
       Format complet (regle, blocs, declic, etapes, cas, pieges, retenir) ; les anciens jours (rappel, piege) gardent leur texte. */
    s2 = enteteBloc('grammaire', '2', 'Comprendre la grammaire', DUREES.grammaire);
    var onglets2 = el('div', 'g-onglets'); onglets2.setAttribute('role', 'tablist');
    s2.appendChild(onglets2);
    function ouvrir(i) {
      cartesG.forEach(function (x, k) {
        x.carte.classList.toggle('ouvert', k === i);
        x.onglet.setAttribute('aria-selected', k === i ? 'true' : 'false');
      });
    }
    function aller(n) {
      var i = Math.min(Math.max(n - 1, 0), nbG - 1);
      ouvrir(i);
      s2.scrollIntoView({ behavior: 'smooth', block: 'start' });
      flash(cartesG[i].carte);
    }
    J.grammaire.forEach(function (g, i) {
      var n = i + 1;
      var riche = !!g.regle;
      var c = el('article', 'g-carte pc' + couleur(n)); c.id = 'g' + n;
      var court = riche ? g.titre : g.titre.split(' : ')[0];
      var onglet = el('button', 'g-onglet pc' + couleur(n), '<i>' + n + '</i><span>' + typo(court) + '</span>');
      onglet.type = 'button'; onglet.setAttribute('role', 'tab'); onglet.title = g.titre.replace(/<[^>]+>/g, '');
      onglet.addEventListener('click', function () { ouvrir(i); });
      onglets2.appendChild(onglet);
      cartesG.push({ carte: c, onglet: onglet });

      var tete = el('div', 'g-tete');
      var haut = el('div', 'g-haut', '<span class="g-lbl">Point ' + n + ' sur ' + nbG + '</span>');
      var liens = el('div', 'liens-lecon');
      (g.liens || [{ lecon: g.lecon, ancre: g.ancre }]).forEach(function (l) {
        var a = el('a', 'lien-lecon', 'Revoir la leçon ' + l.lecon + ' · ' + typo(l.libelle || LECONS[l.lecon]) + ' →');
        a.href = '../lecon' + l.lecon + '.html' + (l.ancre ? '#' + l.ancre : '');
        liens.appendChild(a);
      });
      haut.appendChild(liens);
      tete.appendChild(haut);
      tete.appendChild(el('h3', 'g-titre', typo(g.titre)));
      if (riche) tete.appendChild(el('div', 'g-regle', '<span class="g-regle-t">La règle</span><p>' + typo(g.regle) + '</p>'));
      var cit = el('div', 'citation', '<span class="g-lbl">Dans le texte</span><div class="cit-txt" lang="' + CODE + '">' + g.citation + '</div>');
      var vers = el('button', 'vers-texte', '↑ dans le texte'); vers.type = 'button';
      vers.addEventListener('click', function () {
        var span = papier.querySelector('.g[data-g="' + n + '"]');
        if (!span) return;
        span.scrollIntoView({ behavior: 'smooth', block: 'center' }); flash(span);
      });
      cit.appendChild(vers);
      tete.appendChild(cit);
      if (!riche && g.rappel) tete.appendChild(el('div', 'rappel', typo(g.rappel)));
      c.appendChild(tete);

      if (riche && g.blocs && g.blocs.length) {
        c.appendChild(el('div', 'g-part g-construit', '<span class="g-lbl">Comment c’est construit</span><div class="g-blocs">' +
          g.blocs.map(function (b) {
            return '<span class="g-bloc"><b lang="' + CODE + '">' + b[0] + '</b><small>' + typo(b[1]) + '</small></span>';
          }).join('') + '</div>'));
      }
      if (riche && (g.declic || (g.etapes && g.etapes.length))) {
        var duo = el('div', 'g-part g-duo');
        if (g.declic) {
          var d = g.declic;
          duo.appendChild(el('div', 'g-declic', '<span class="g-lbl">Du français à l’' + LANGUE + '</span>' +
            '<div class="g-ligne"><span>' + typo(d.de || 'En français') + '</span><span class="g-de">' + typo(d.fr) + '</span></div>' +
            '<div class="g-fleche" aria-hidden="true">↓</div>' +
            '<div class="g-ligne"><span>' + typo(d.vers || 'En ' + LANGUE) + '</span><span class="g-vers" lang="' + CODE + '">' + d.en + '</span></div>' +
            (d.note ? '<p>' + typo(d.note) + '</p>' : '')));
        }
        if (g.etapes && g.etapes.length) {
          duo.appendChild(el('div', 'g-etapes', '<span class="g-lbl">Pas à pas</span><ol>' +
            g.etapes.map(function (t, k) { return '<li><i>' + (k + 1) + '</i><span>' + typo(t) + '</span></li>'; }).join('') + '</ol>'));
        }
        c.appendChild(duo);
      }
      if (riche && g.cas && g.cas.length) {
        c.appendChild(el('div', 'g-part g-cas', '<span class="g-lbl">Les cas à connaître</span>' +
          g.cas.map(function (x) {
            return '<div class="g-cas-l"><b>' + typo(x[0]) + '</b><span class="g-cas-ex" lang="' + CODE + '">' + x[1] + '</span><span>' + typo(x[2]) + '</span></div>';
          }).join('')));
      }
      if (riche && g.pieges && g.pieges.length) {
        c.appendChild(el('div', 'g-part g-pieges', '<span class="g-lbl">Le piège du francophone</span><div class="g-pieges-l">' +
          g.pieges.map(function (x) {
            return '<div class="g-piege"><div class="g-faux" lang="' + CODE + '"><b aria-label="Faux">✗</b><s>' + x[0] + '</s></div>' +
              '<div class="g-juste" lang="' + CODE + '"><b aria-label="Juste">✓</b><span>' + x[1] + '</span></div><p>' + typo(x[2]) + '</p></div>';
          }).join('') + '</div>'));
      } else if (g.piege) {
        c.appendChild(el('div', 'g-part g-pieges', '<span class="g-lbl">Le piège du francophone</span><div class="g-piege seul">' + typo(g.piege) + '</div>'));
      }
      var pied = el('div', 'g-pied' + (riche && g.retenir ? '' : ' sans-retenir'),
        riche && g.retenir ? '<p><b>À retenir.</b> ' + typo(g.retenir) + '</p>' : '');
      var nav = el('div', 'g-nav');
      var bP = el('button', 'g-prec', '← Précédent'); bP.type = 'button';
      var bS = el('button', 'g-suiv', n === nbG ? 'Revenir au point 1' : 'Point suivant →'); bS.type = 'button';
      bP.addEventListener('click', function () { aller(i === 0 ? nbG : i); });
      bS.addEventListener('click', function () { aller(n === nbG ? 1 : n + 1); });
      nav.appendChild(bP); nav.appendChild(bS);
      pied.appendChild(nav);
      c.appendChild(pied);
      s2.appendChild(c);
    });
    ouvrir(0);
    if (J.aussi && J.aussi.length) {
      var aussi = el('div', 'aussi', '<span class="g-lbl">Et aussi dans le texte</span>');
      var grille = el('div', 'aussi-grille');
      J.aussi.forEach(function (a) {
        var it = el('div', 'aussi-it');
        var h = el('div', 'aussi-haut', '<span>' + typo(a.cat || '') + '</span>');
        if (a.lecon) {
          var l = el('a', 'a-lecon', 'Leçon ' + a.lecon + ' →');
          l.href = '../lecon' + a.lecon + '.html' + (a.ancre ? '#' + a.ancre : '');
          l.title = 'Leçon ' + a.lecon + ' : ' + LECONS[a.lecon];
          h.appendChild(l);
        }
        it.appendChild(h);
        it.appendChild(el('div', 'a-ext', a.ext));
        it.appendChild(el('div', 'a-regle', typo(a.regle) + (a.ex ? '<span class="a-ex">' + a.ex + '</span>' : '')));
        it.lastChild.previousSibling.lang = CODE;
        grille.appendChild(it);
      });
      aussi.appendChild(grille);
      s2.appendChild(aussi);
    }
    main.appendChild(s2);

    /* 3. Le vocabulaire : les deux listes, puis l'ajout à l'espace flashcards (plus de module « Mémoriser » sur la page) */
    var s3 = enteteBloc('vocabulaire', '3', 'Le vocabulaire à retenir', DUREES.vocabulaire);
    var listes = el('div', 'listes-vocab');
    var titreTheme = J.vocabulaire.theme.titre;
    listes.appendChild(listeVocab('Les essentiels', J.vocabulaire.essentiels));
    listes.appendChild(listeVocab(titreTheme.charAt(0).toUpperCase() + titreTheme.slice(1), J.vocabulaire.theme.mots));
    s3.appendChild(listes);
    s3.appendChild(ajoutFlashcards(J));
    main.appendChild(s3);

    /* 4. La traduction : onglets Version / Thème */
    var s4 = enteteBloc('traduction', '4', 'Traduire', DUREES.traduction);
    function panneau(items, sens, prefixe) {
      var p = el('div', 'panneau');
      items.forEach(function (t, i) {
        var b = el('div', 'trad');
        var src = sens === 'version' ? t.en : typo(t.fr);
        b.appendChild(el('div', 'trad-source', '<span class="t-num">' + prefixe + (i + 1) + '</span><div>' + src + '</div>'));
        if (t.indice && sens === 'version') b.appendChild(el('div', 'trad-indice', typo('Indice : ' + t.indice)));
        var lab = el('label', null, 'Votre traduction');
        var ta = el('textarea'); ta.rows = 2;
        lab.appendChild(ta);
        b.appendChild(lab);
        var modele = sens === 'version' ? typo(t.fr) : t.en;
        var notes = (t.notes || []).map(function (n) { return '<li>' + typo(n) + '</li>'; }).join('');
        // autres : 1 ou 2 traductions tout aussi justes, seulement quand la phrase en admet vraiment plusieurs
        var autres = (t.autres || []).map(function (a) { return '<li>' + (sens === 'version' ? typo(a) : a) + '</li>'; }).join('');
        var r = el('div', 'encadre proposition', '<div class="encadre-titre">' + (autres ? 'Propositions' : 'Proposition') + '</div><div class="modele">' + modele + '</div>' +
          (autres ? '<div class="autres"><div class="autres-titre">Aussi juste</div><ul>' + autres + '</ul></div>' : '') +
          (notes ? '<ul>' + notes + '</ul>' : ''));
        var bv = el('button', 'devoiler', 'Voir la proposition'); bv.type = 'button';
        bv.addEventListener('click', function () {
          var vue = r.classList.toggle('vue');
          bv.textContent = vue ? 'Masquer la proposition' : 'Voir la proposition';
        });
        var act = el('div', 'trad-actions');
        act.appendChild(bv);
        act.appendChild(r);
        b.appendChild(act);
        p.appendChild(b);
      });
      return p;
    }
    var onglets = el('div', 'onglets');
    onglets.setAttribute('role', 'tablist');
    var pV = panneau(J.version, 'version', 'V');
    var pT = panneau(J.theme, 'theme', 'T');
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
    s4.appendChild(onglets);
    s4.appendChild(pV);
    s4.appendChild(pT);
    main.appendChild(s4);

    /* 5. Bilan */
    var s5 = enteteBloc('bilan', '5', 'Ce que je retiens', DUREES.bilan);
    s5.appendChild(el('ul', 'bilan', J.bilan.map(function (b) { return '<li><span>' + typo(b) + '</span></li>'; }).join('')));
    var fin = el('div', 'fin');
    var bT = el('button', 'termine'); bT.type = 'button';
    function majBouton() {
      var f = lireFaits().indexOf(J.date) !== -1;
      bT.classList.toggle('fait', f);
      bT.textContent = f ? 'Jour terminé ✓' : 'J’ai terminé ce jour';
    }
    bT.addEventListener('click', function () {
      var l = lireFaits(), i = l.indexOf(J.date);
      if (i === -1) l.push(J.date); else l.splice(i, 1);
      ecrireFaits(l); majBouton();
    });
    majBouton();
    fin.appendChild(bT);
    var ret = el('a', 'retour', '← Tous les jours'); ret.href = 'index.html';
    fin.appendChild(ret);
    s5.appendChild(fin);
    main.appendChild(s5);
  }

  /* Bouton sous « Mémoriser » : coche ce jour dans le paquet de la langue de l'espace flashcards (et ajoute le
     paquet à « Mes paquets » s'il n'y est pas). Un nouveau texte n'entre jamais tout seul dans la révision :
     c'est ce bouton, ou la case du jour dans l'espace, qui l'y fait entrer. Données synchronisées avec le compte
     (flashcards/synchro.js) ; le catalogue sert à convertir les anciens réglages (ECGFlashSync.migrer). */
  var RACINE = '../../../../';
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
        ? '<div class="fc-ajout-texte"><b>' + typo(juste ? 'Jour ' + J.numero + ' ajouté à vos flashcards' : 'Le jour ' + J.numero + ' est dans vos flashcards') + '</b>' +
          '<span>' + typo('Ses mots reviendront au bon moment dans votre révision d’' + LANGUE + ', sur tous vos appareils.') + '</span></div>' +
          '<a class="fc-ajout-btn" href="' + lien + '">' + typo('Réviser mes flashcards →') + '</a>'
        : '<div class="fc-ajout-texte"><b>' + typo('Garder ces mots en mémoire') + '</b>' +
          '<span>' + typo('Ajoutez les mots du jour ' + J.numero + ' à vos flashcards : ils reviendront au bon moment dans votre révision d’' + LANGUE + '.') + '</span></div>' +
          '<button type="button" class="fc-ajout-btn">' + typo('Ajouter ce jour à mes flashcards') + '</button>';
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

  /* Index : jours terminés, compteurs, carte « Demain » */
  function construireIndex() {
    var faits = lireFaits();
    var cartes = document.querySelectorAll('.jour-card[data-date]');
    cartes.forEach(function (c) { if (faits.indexOf(c.getAttribute('data-date')) !== -1) c.classList.add('fait'); });
    var nf = document.getElementById('nb-faits');
    if (nf) {
      var n = faits.length;
      nf.querySelector('b').textContent = n;
      nf.querySelector('span').textContent = n > 1 ? 'jours terminés' : 'jour terminé';
    }
    var nr = document.getElementById('nb-revoir');
    if (nr) {
      var r = lireRevoir().length;
      nr.querySelector('b').textContent = r;
      nr.querySelector('span').textContent = (r > 1 ? 'mots à revoir' : 'mot à revoir') + ' →';
      nr.href = '../../../../flashcards/index.html#' + LANGUE;
    }
    var grille = document.querySelector('.jours-grid');
    if (grille && cartes.length) {
      grille.appendChild(el('div', 'jour-card a-venir', '<span class="j-num">' + (cartes.length + 1) + '</span><span>Demain, un nouveau texte</span>'));
    }
    calendrier(faits, cartes);
  }

  /* Index : calendrier du mois du dernier texte, série de jours de suite et record */
  function calendrier(faits, cartes) {
    var cote = document.getElementById('cote');
    if (!cote || !cartes.length) return;
    var dispo = {};
    cartes.forEach(function (c) { dispo[c.getAttribute('data-date')] = c.getAttribute('href'); });
    var dates = Object.keys(dispo).sort();
    var dernier = dates[dates.length - 1];
    var an = +dernier.slice(0, 4), mois = +dernier.slice(5, 7);
    var nbJours = new Date(an, mois, 0).getDate();
    var decal = (new Date(an, mois - 1, 1).getDay() + 6) % 7;  /* semaine du lundi au dimanche */
    var nomMois = new Date(an, mois - 1, 1).toLocaleDateString('fr-FR', { month: 'long', year: 'numeric' });
    var nbFaitsMois = 0;
    var h = ['L', 'M', 'M', 'J', 'V', 'S', 'D'].map(function (j) { return '<div class="sem">' + j + '</div>'; }).join('');
    for (var i = 0; i < decal; i++) h += '<div class="cal-j vide"></div>';
    for (var d = 1; d <= nbJours; d++) {
      var iso = an + '-' + ('0' + mois).slice(-2) + '-' + ('0' + d).slice(-2);
      var f = faits.indexOf(iso) !== -1;
      if (f) nbFaitsMois++;
      var cls = 'cal-j' + (f ? ' fait' : dispo[iso] ? ' dispo' : '') + (iso === dernier ? ' dernier' : '');
      h += dispo[iso] ? '<a class="' + cls + '" href="' + dispo[iso] + '" aria-label="Jour du ' + d + '">' + d + '</a>' : '<div class="' + cls + '">' + d + '</div>';
    }
    /* série : jours terminés sur des dates qui se suivent */
    var suite = faits.slice().sort(), record = 0, run = 0, prec = null, serie = 0;
    suite.forEach(function (iso) {
      var t = Date.parse(iso + 'T12:00:00Z');
      run = (prec !== null && Math.round((t - prec) / 86400000) === 1) ? run + 1 : 1;
      if (run > record) record = run;
      prec = t;
      serie = run;
    });
    if (suite.length) {
      var ecart = Math.round((Date.parse(dernier + 'T12:00:00Z') - prec) / 86400000);
      if (ecart > 1) serie = 0;
    }
    cote.innerHTML =
      '<div class="cal"><div class="cal-tete"><b>' + nomMois + '</b><span class="mono">' + nbFaitsMois + ' terminé' + (nbFaitsMois > 1 ? 's' : '') + '</span></div>' +
      '<div class="cal-grille">' + h + '</div>' +
      '<div class="cal-leg"><span><i style="background:var(--accent3)"></i>Terminé</span><span><i style="border:1px solid var(--text-faint)"></i>À faire</span></div></div>' +
      '<div class="serie"><div><b>' + serie + '</b><span>' + (serie > 1 ? 'jours de suite' : 'jour de suite') + '</span></div><div><b>' + record + '</b><span>record</span></div></div>';
  }

  function demarrer() {
    if (window.JOUR && document.getElementById('jour')) construireJour(window.JOUR);
    else if (document.querySelector('.jours-grid')) construireIndex();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', demarrer);
  else demarrer();
})();
