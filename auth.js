/* ══════════════════════════════════════════════════════════════════
   ECG Prépa — Système de comptes (v3, base de données Supabase)
   Inclus dans TOUTES les pages du site (dans <head>).

   - Authentification réelle : les comptes vivent dans une base
     partagée, pas dans le navigateur.
   - Protège les pages, gère l'inscription, la connexion, la
     déconnexion, et le badge utilisateur.
   - Un administrateur voit tous les comptes, toutes les sessions
     ouvertes, et peut bloquer / déconnecter / supprimer à distance.
   ══════════════════════════════════════════════════════════════════ */
(function () {
  'use strict';

  /* ══════════════════════════════════════════════════════════════
     ★ À CONFIGURER — Supabase → Project Settings → API ★
     ══════════════════════════════════════════════════════════════ */
  var SUPABASE_URL = 'https://oeityryyejvrawjqiesm.supabase.co';
  var SUPABASE_ANON_KEY = 'sb_publishable_WMbiOSphqsGlOaAaGvmpfQ_hbOzAD_z';
  /* La clé « publishable » (sb_publishable_…) est publique par nature :
     ce sont les règles RLS de supabase-schema.sql qui protègent les données.
     ⚠ Ne mets JAMAIS ici une clé « sb_secret_… » ou « service_role ». */

  /* Client Supabase servi depuis le site lui-même (vendor/supabase.js,
     version 2.116.0 figée) : plus d'aller-retour vers un CDN externe à
     chaque page. Pour mettre à jour : remplacer ce fichier par
     node_modules/@supabase/supabase-js/dist/umd/supabase.js. */
  var SUPABASE_LIB = 'vendor/supabase.js';

  /* ─── Chemin de base du site (déduit de l'URL de ce script) ─── */
  var BASE = '';
  try {
    var me = document.currentScript && document.currentScript.src;
    if (me) BASE = new URL('.', me).href;
  } catch (e) { BASE = ''; }

  var LOGIN_URL = BASE + 'login.html';
  var HOME_URL  = BASE + 'index.html';
  var ACCUEIL_URL = BASE + 'accueil.html';
  var ADMIN_URL = BASE + 'admin.html';

  /* ─── Service worker : mise en cache, mode hors-ligne ──────────
     Enregistré une seule fois, depuis ce script commun à toutes les
     pages. Sans effet si le navigateur ne le supporte pas, si le
     site tourne en http:// non sécurisé, ou en ouvrant un fichier
     en local (file://) : aucun de ces cas ne casse quoi que ce soit,
     le site fonctionne alors simplement sans mise en cache. */
  try {
    if ('serviceWorker' in navigator && location.protocol.indexOf('http') === 0) {
      window.addEventListener('load', function () {
        navigator.serviceWorker.register(BASE + 'sw.js', { updateViaCache: 'none' }).then(function (reg) {
          /* Vérifie tout de suite s'il existe une version plus récente. */
          try { reg.update().catch(function () {}); } catch (e) {}
        }).catch(function () {
          /* Échec silencieux : pas de mode hors-ligne, mais le site
             continue de fonctionner normalement en ligne. */
        });
      });
    }
  } catch (e) {}

  /* ─── Recherche dans tout le site (recherche.js) ─────────────
     Fenêtre ouverte par la loupe du menu, Ctrl+K ou « / » ; mots
     cherchés surlignés à l'arrivée sur un résultat. */
  try {
    var scriptRecherche = document.createElement('script');
    scriptRecherche.src = BASE + 'recherche.js';
    scriptRecherche.async = true;
    (document.head || document.documentElement).appendChild(scriptRecherche);
  } catch (e) {}

  /* ─── Favoris (favoris.js) : étoile dans la barre du haut de chaque contenu,
     favoris synchronisés avec le compte. Le script ne se lance qu'une fois. */
  try {
    var scriptFavoris = document.createElement('script');
    scriptFavoris.src = BASE + 'favoris.js';
    scriptFavoris.async = true;
    (document.head || document.documentElement).appendChild(scriptFavoris);
  } catch (e) {}

  /* ─── Drapeaux emoji sous Windows ────────────────────────────
     La police d'emoji de Windows n'a pas de drapeaux : Chrome, Edge,
     Opera y affichent « GB » à la place de 🇬🇧. Dans ce cas seulement,
     on charge une police qui ne contient que les drapeaux
     (fonts/TwemojiCountryFlags.woff2, Twemoji, licence CC-BY 4.0) et
     chaque drapeau du texte passe dans un <span class="emoji-drapeau">,
     y compris dans le contenu ajouté ensuite par les scripts.
     Mac, iPhone, Android et Firefox ne téléchargent rien. */
  (function drapeaux() {
    try {
      var POLICES_EMOJI = '"Twemoji Mozilla","Apple Color Emoji","Segoe UI Emoji",' +
        '"Segoe UI Symbol","Noto Color Emoji","EmojiOne Color","Android Emoji",sans-serif';
      /* Un emoji en couleur garde sa couleur quel que soit fillStyle. */
      var enCouleur = function (txt) {
        var c = document.createElement('canvas');
        c.width = c.height = 1;
        var ctx = c.getContext('2d', { willReadFrequently: true });
        ctx.textBaseline = 'top';
        ctx.font = '100px ' + POLICES_EMOJI;
        ctx.scale(0.01, 0.01);
        var pixel = function (couleur) {
          ctx.clearRect(0, 0, 100, 100);
          ctx.fillStyle = couleur;
          ctx.fillText(txt, 0, 0);
          return ctx.getImageData(0, 0, 1, 1).data.join(',');
        };
        var noir = pixel('#000');
        return noir === pixel('#fff') && noir.indexOf('0,0,0,') !== 0;
      };
      if (!enCouleur('\u{1F60A}') || enCouleur('\u{1F1E8}\u{1F1ED}')) return;

      var st = document.createElement('style');
      st.textContent =
        '@font-face{font-family:"Twemoji Country Flags";font-display:swap;' +
        'src:url("' + BASE + 'fonts/TwemojiCountryFlags.woff2") format("woff2");' +
        'unicode-range:U+1F1E6-1F1FF,U+1F3F4,U+E0062-E0063,U+E0065,U+E0067,' +
        'U+E006C,U+E006E,U+E0073-E0074,U+E0077,U+E007F}' +
        '.emoji-drapeau{font-family:"Twemoji Country Flags","Segoe UI Emoji",sans-serif;' +
        'font-style:normal;letter-spacing:0;font-variant-ligatures:normal}';
      (document.head || document.documentElement).appendChild(st);

      var DRAPEAU = /[\u{1F1E6}-\u{1F1FF}]{2}|\u{1F3F4}[\u{E0061}-\u{E007A}]+\u{E007F}/gu;
      var INDICE = /\uD83C[\uDDE6-\uDDFF\uDFF4]/;
      var EXCLUS = /^(SCRIPT|STYLE|TEXTAREA|OPTION|SELECT|TITLE|NOSCRIPT)$/;
      var XHTML = 'http://www.w3.org/1999/xhtml';

      var remplacer = function (t) {
        var p = t.parentNode;
        if (!p || p.namespaceURI !== XHTML || EXCLUS.test(p.nodeName) ||
            p.isContentEditable || p.classList.contains('emoji-drapeau')) return;
        var s = t.nodeValue, frag = document.createDocumentFragment(), fin = 0, m;
        DRAPEAU.lastIndex = 0;
        while ((m = DRAPEAU.exec(s))) {
          if (m.index > fin) frag.appendChild(document.createTextNode(s.slice(fin, m.index)));
          var sp = document.createElement('span');
          sp.className = 'emoji-drapeau';
          sp.textContent = m[0];
          frag.appendChild(sp);
          fin = DRAPEAU.lastIndex;
        }
        if (!fin) return;
        if (fin < s.length) frag.appendChild(document.createTextNode(s.slice(fin)));
        p.replaceChild(frag, t);
      };
      var traiter = function (racine) {
        if (racine.nodeType === 3) {
          if (INDICE.test(racine.nodeValue)) remplacer(racine);
          return;
        }
        if (racine.nodeType !== 1 || !INDICE.test(racine.textContent)) return;
        var w = document.createTreeWalker(racine, NodeFilter.SHOW_TEXT), n, liste = [];
        while ((n = w.nextNode())) if (INDICE.test(n.nodeValue)) liste.push(n);
        liste.forEach(remplacer);
      };

      var demarrer = function () {
        traiter(document.body);
        new MutationObserver(function (mutations) {
          mutations.forEach(function (mu) {
            if (mu.type === 'characterData') traiter(mu.target);
            else for (var i = 0; i < mu.addedNodes.length; i++) traiter(mu.addedNodes[i]);
          });
        }).observe(document.body, { childList: true, subtree: true, characterData: true });
      };
      if (document.body) demarrer();
      else document.addEventListener('DOMContentLoaded', demarrer);
    } catch (e) {}
  })();

  /* ─── Navigation rapide entre les pages ──────────────────────
     1. Transition en fondu entre deux pages (Chrome, Edge, Safari
        récents ; ignoré ailleurs, sans rien casser).
     2. Préchargement : dès que la souris survole un lien (ou qu'un
        doigt le touche), la page visée est téléchargée en avance et
        rangée par le service worker. Au clic, elle s'affiche
        instantanément. Marche aussi pour les cartes cliquables en
        onclick="location.href='…'". */
  (function navRapide() {
    try {
      var st = document.createElement('style');
      st.textContent =
        '@view-transition{navigation:auto}' +
        '::view-transition-old(root),::view-transition-new(root){animation-duration:.16s}' +
        '@media (prefers-reduced-motion:reduce){@view-transition{navigation:none}}';
      (document.head || document.documentElement).appendChild(st);
    } catch (e) {}

    var eco = navigator.connection && (navigator.connection.saveData ||
      /2g/.test(navigator.connection.effectiveType || ''));
    if (eco || !window.fetch || location.protocol.indexOf('http') !== 0) return;

    var deja = {}, n = 0, MAX = 40, minuteur = null;
    var RE_ONCLICK = /location\.href\s*=\s*['"]([^'"]+)['"]/;

    function cible(el) {
      if (!el || !el.closest) return null;
      var lien = el.closest('a[href],[onclick]');
      if (!lien) return null;
      if (lien.tagName === 'A') {
        if (lien.target === '_blank' || lien.hasAttribute('download')) return null;
        return lien.getAttribute('href');
      }
      var m = RE_ONCLICK.exec(lien.getAttribute('onclick') || '');
      return m ? m[1] : null;
    }

    function precharger(href) {
      if (!href || n >= MAX) return;
      var u;
      try { u = new URL(href, location.href); } catch (e) { return; }
      if (u.origin !== location.origin) return;
      u.hash = '';
      if (u.href === location.href.split('#')[0]) return;
      if (!/(\.html?|\/)$/i.test(u.pathname)) return;
      if (deja[u.href]) return;
      deja[u.href] = 1; n++;
      fetch(u.href, { credentials: 'same-origin', headers: { 'Accept': 'text/html' } })
        .catch(function () { delete deja[u.href]; });
    }

    document.addEventListener('mouseover', function (e) {
      var href = cible(e.target);
      clearTimeout(minuteur);
      if (href) minuteur = setTimeout(function () { precharger(href); }, 65);
    }, { passive: true });
    document.addEventListener('mouseout', function () { clearTimeout(minuteur); }, { passive: true });
    document.addEventListener('touchstart', function (e) { precharger(cible(e.target)); }, { passive: true });
    document.addEventListener('focusin', function (e) { precharger(cible(e.target)); });
  })();

  var K_PROFIL = 'ecg_profil';   // miroir local, pour un accès synchrone
  var K_NL_ATTENTE = 'ecg_newsletter_attente'; // choix fait à l'inscription
  var K_SID    = 'ecg_sid';      // identifiant de la session ouverte
  var K_VERIF  = 'ecg_verif_t';  // date de la dernière vérification réussie
  var SITE_URL_MAIL = 'https://ecg-prepa.fr';
  var K_PREMIUM = 'ecg_premium';  // miroir local du statut Premium (affichage seulement)
  /* Si la session a été vérifiée il y a moins de VERIF_OK_MS, la page
     s'affiche tout de suite ; la vérification continue en arrière-plan
     et renvoie vers la connexion si elle échoue. */
  var VERIF_OK_MS = 10 * 60 * 1000;
  var EN_LIGNE_MS = 5 * 60 * 1000;

  /* ─── Les six rubriques de la lettre d'information ───────────
     L'identifiant (id) est ce qui est stocké en base : ne le change
     pas une fois le site en ligne, sinon les abonnements existants
     ne correspondront plus. Le libellé, lui, est libre. */
  var RUBRIQUES = [
    { id: 'monde',      titre: 'Actualité mondiale',    detail: 'Toutes les semaines.' },
    { id: 'en',         titre: 'Actualité anglophone',  detail: 'Toutes les semaines.' },
    { id: 'es',         titre: 'Actualité hispanophone', detail: 'Toutes les semaines.' },
    { id: 'de',         titre: 'Actualité germanophone', detail: 'Toutes les semaines.' },
    { id: 'fr',         titre: 'Actualité francophone', detail: 'Toutes les semaines.' },
    { id: 'nouveautes', titre: 'Nouveautés du site',    detail: 'Être au courant des nouveautés du site.' }
  ];

  /* ─── Toutes les rubriques verrouillables du site ──────────────
     Trois niveaux, imbriqués : verrouiller une grande section (ex.
     Culture Générale) verrouille tout ce qu'elle contient ; une
     matière peut aussi être verrouillée seule, sans toucher au
     reste de son année.
       niveau 1 → les 4 sections de la page d'accueil
       niveau 2 → les 2 années, à l'intérieur de Cours ECG
       niveau 3 → les 5 matières de chaque année
     « motifs » repère automatiquement toute page qui vit sous l'un
     de ces chemins, pour bloquer l'accès direct (pas seulement
     griser la carte). « retour » est la page proposée quand un
     membre est arrêté. Ne pas changer les id une fois en ligne : ce
     sont eux qui sont stockés dans la table « rubriques_verrouillage »
     côté Supabase. */
  var RUBRIQUES_SITE = [
    /* Niveau 1 — page d'accueil */
    { id: 'cours-ecg',        niveau: 1, nom: 'Cours ECG',         groupe: 'Page d\u2019accueil', motifs: ['cours-ecg.html', 'premiere_annee/', 'deuxieme_annee/'], retour: 'index.html' },
    { id: 'culture-generale', niveau: 1, nom: 'Culture Générale',  groupe: 'Page d\u2019accueil', motifs: ['culture-generale.html', 'culture-generale/'], retour: 'index.html' },
    { id: 'humanite',         niveau: 1, nom: 'Humanité',          groupe: 'Page d\u2019accueil', motifs: ['humanite.html', 'humanite/'], retour: 'index.html' },
    { id: 'actualites',       niveau: 1, nom: 'Actualités',        groupe: 'Page d\u2019accueil', motifs: ['actualites/'], retour: 'index.html' },
    { id: 'concours',         niveau: 1, nom: 'Concours',          groupe: 'Page d\u2019accueil', motifs: ['concours.html', 'concours/'], retour: 'index.html' },

    /* Niveau 2 — les deux années, dans Cours ECG */
    { id: 'premiere-annee',   niveau: 2, nom: 'Première année',    groupe: 'Cours ECG', motifs: ['premiere_annee/'], retour: 'cours-ecg.html' },
    { id: 'deuxieme-annee',   niveau: 2, nom: 'Deuxième année',    groupe: 'Cours ECG', motifs: ['deuxieme_annee/'], retour: 'cours-ecg.html' },

    /* Niveau 3 — les matières, dans chaque année */
    { id: 'p1-mathematiques', niveau: 3, nom: 'Mathématiques', groupe: '1ère année', motifs: ['premiere_annee/mathematiques/'], retour: 'premiere_annee/index.html' },
    { id: 'p1-esh',           niveau: 3, nom: 'ESH',            groupe: '1ère année', motifs: ['premiere_annee/esh/'], retour: 'premiere_annee/index.html' },
    { id: 'p1-hgg',           niveau: 3, nom: 'HGG',            groupe: '1ère année', motifs: ['premiere_annee/hgg/'], retour: 'premiere_annee/index.html' },
    { id: 'p1-philosophie',   niveau: 3, nom: 'Philosophie',    groupe: '1ère année', motifs: ['premiere_annee/philosophie/'], retour: 'premiere_annee/index.html' },
    { id: 'p1-langues',       niveau: 3, nom: 'Langues',        groupe: '1ère année', motifs: ['premiere_annee/langues/'], retour: 'premiere_annee/index.html' },
    { id: 'p2-mathematiques', niveau: 3, nom: 'Mathématiques', groupe: '2ème année', motifs: ['deuxieme_annee/maths/'], retour: 'deuxieme_annee/index.html' },
    { id: 'p2-esh',           niveau: 3, nom: 'ESH',            groupe: '2ème année', motifs: ['deuxieme_annee/esh/'], retour: 'deuxieme_annee/index.html' },
    { id: 'p2-hgg',           niveau: 3, nom: 'HGG',            groupe: '2ème année', motifs: ['deuxieme_annee/hgg/'], retour: 'deuxieme_annee/index.html' },
    { id: 'p2-philosophie',   niveau: 3, nom: 'Philosophie',    groupe: '2ème année', motifs: ['deuxieme_annee/philosophie/'], retour: 'deuxieme_annee/index.html' },
    { id: 'p2-langues',       niveau: 3, nom: 'Langues',        groupe: '2ème année', motifs: ['deuxieme_annee/langues/'], retour: 'deuxieme_annee/index.html' }
  ];

  /* ─── Offres Premium : prix AFFICHÉS sur le site ────────────────
     ★ À garder IDENTIQUES aux prix créés dans Stripe ★ (c'est Stripe
     qui encaisse ; ces montants ne servent qu'à l'affichage, sur
     tarifs.html et dans l'onglet Premium de l'admin). Les « id »
     correspondent aux secrets STRIPE_PRIX_MENSUEL / STRIPE_PRIX_ANNUEL
     des fonctions Edge : ne pas les changer. */
  var OFFRES_PREMIUM = [
    { id: 'mensuel', nom: 'Mensuel', prix: 1.99,  unite: '/ mois', mois: 1,  detail: 'Sans engagement, résiliable à tout moment.' },
    { id: 'annuel',  nom: 'Annuel',  prix: 15.00, unite: '/ an',   mois: 12, detail: 'Une année de prépa, payée une fois.', etiquette: true }
  ];

  /* Repère TOUTES les rubriques (le cas échéant, plusieurs niveaux
     à la fois) sous lesquelles vit la page actuelle, à partir de son
     chemin dans l'URL. Une page de chapitre de maths 1ère année
     répond par ex. à la fois à « p1-mathematiques », « premiere-annee »
     et « cours-ecg » : verrouiller n'importe lequel des trois suffit
     à la bloquer. Fonctionne quelle que soit la profondeur de la
     page et quel que soit le sous-dossier d'hébergement du site. */
  function detecterRubriques() {
    var chemin = '';
    try { chemin = decodeURIComponent(location.pathname).toLowerCase(); } catch (e) { chemin = location.pathname.toLowerCase(); }
    var trouve = [];
    if (chemin.slice(-1) !== '/' && chemin.split('/').pop().indexOf('.') === -1) chemin += '.html';
    RUBRIQUES_SITE.forEach(function (r) {
      for (var i = 0; i < r.motifs.length; i++) {
        if (chemin.indexOf('/' + r.motifs[i].toLowerCase()) !== -1) { trouve.push(r); return; }
      }
    });
    return trouve;
  }
  var rubriquesActuelles = detecterRubriques();

  /* Résout n'importe quelle URL (absolue ou relative à la page en
     cours) en un chemin relatif à la racine du site — utilisé pour
     reconnaître automatiquement, à partir de son lien, N'IMPORTE
     QUELLE carte cliquable du site (chapitre, leçon, fiche…), sans
     avoir à poser data-rubrique à la main sur chacune. */
  function cheminRelatifAuSite(urlAbsolue) {
    try {
      var basePath = decodeURIComponent(new URL(BASE).pathname).toLowerCase();
      var p = decodeURIComponent(urlAbsolue.pathname).toLowerCase();
      if (p.indexOf(basePath) === 0) return p.slice(basePath.length);
      return p.replace(/^\//, '');
    } catch (e) { return null; }
  }
  /* Le chemin de la page actuelle elle-même (pas celui d'un lien) :
     permet de verrouiller une page précise (un chapitre, une leçon…)
     individuellement, sans qu'elle corresponde à aucun motif de
     RUBRIQUES_SITE ci-dessus. */
  /* Cloudflare sert /index.html sous « / » : une adresse vide est la racine. */
  function cheminActuelBrut() {
    try {
      var c = cheminRelatifAuSite(new URL(location.href));
      if (c === null) return null;
      return (c === '' || c.slice(-1) === '/') && c.indexOf('/') === -1 ? 'index.html' : c;
    } catch (e) { return null; }
  }
  var cheminActuel = (function () {
    try {
      var c = cheminRelatifAuSite(new URL(location.href));
      /* Cloudflare retire « .html » des adresses : on le remet. */
      if (c && c.slice(-1) !== '/' && c.split('/').pop().indexOf('.') === -1) c += '.html';
      return c;
    } catch (e) { return null; }
  })();


  /* Pages consultables sans compte (vitrine publique, référencement).
     Toutes les autres pages exigent une session valide. */
  var PAGES_PUBLIQUES = ['login.html', 'accueil.html', 'newsletters.html', 'contact.html', 'mentions-legales.html', 'cgu.html', 'cgv.html', 'tarifs.html', 'confidentialite.html', '404.html', 'desinscription.html', 'hors-ligne.html'];

  /* Cours, actualités et culture générale : consultables sans compte.
     Un visiteur non connecté n'est pas renvoyé vers la connexion ; en
     revanche, une page verrouillée ou Premium reste fermée pour lui.
     Un membre connecté suit le parcours normal (badge, verrous). */
  var DOSSIERS_OUVERTS = ['index.html', 'humanite.html', 'humanite/', 'cours-ecg.html', 'concours.html', 'concours/', 'defi.html', 'defi-classement.html', 'mon-sujet.html', 'mon-exemplier.html', 'culture-generale.html', 'premiere_annee/', 'deuxieme_annee/', 'actualites/', 'culture-generale/'];
  var pageOuverte = (function () {
    var c = cheminActuelBrut();
    if (c === null) return false;
    /* Cloudflare retire « .html » des adresses : on le remet pour comparer. */
    if (c.slice(-1) !== '/' && c.split('/').pop().indexOf('.') === -1) c += '.html';
    for (var i = 0; i < DOSSIERS_OUVERTS.length; i++) {
      if (c.indexOf(DOSSIERS_OUVERTS[i]) === 0) return true;
    }
    return false;
  })();

  /* Page de présentation de l'offre Premium (publique). */
  var TARIFS_URL = BASE + 'tarifs.html';

  /* Pages réservées aux administrateurs : un membre connecté qui
     connaît l'adresse est arrêté et renvoyé vers l'accueil. */
  var PAGES_ADMIN = ['admin.html', 'idees-articles.html', 'mes-newsletters.html', 'mes-themes.html', 'mes-defis.html'];

  var file = (location.pathname.split('/').pop() || 'index.html').toLowerCase();
  if (file.indexOf('.') === -1) file = file + '.html';
  var pageLogin = file === 'login.html';
  var pagePublique = PAGES_PUBLIQUES.indexOf(file) !== -1 || window.ECG_PAGE_404 === true;
  var pageAdmin = file === 'admin.html';
  var pageReserveeAdmin = PAGES_ADMIN.indexOf(file) !== -1;

  /* Espace de cours particuliers de maths (cours-particuliers.html et
     tout le dossier cours-particuliers/) : réservé aux élèves autorisés
     depuis mes-eleves.html (table cp_eleves, supabase/cours-particuliers.sql)
     et au seul propriétaire du site (cp_est_admin : pas les autres
     administrateurs). Tout autre visiteur, avec ou sans compte, voit la page
     404 du site, comme si l'espace n'existait pas. */
  var pageParticuliers = file === 'cours-particuliers.html' || file === 'mes-eleves.html' ||
    /\/cours-particuliers\//.test(location.pathname);
  function introuvable() { location.replace(BASE + '404.html'); }

  /* ─── Petit stockage local (miroir seulement) ─── */
  function lire(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function ecrire(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function effacer(k) { try { localStorage.removeItem(k); } catch (e) {} }

  function profilLocal() {
    try { return JSON.parse(lire(K_PROFIL) || 'null'); } catch (e) { return null; }
  }
  function memoriser(p) {
    if (p) { ecrire(K_PROFIL, JSON.stringify(p)); ecrire(K_VERIF, String(Date.now())); }
    else { effacer(K_PROFIL); effacer(K_VERIF); effacer(K_PREMIUM); }
  }

  /* ─── Voile anti-clignotement sur les pages protégées ─── */
  var voile = null;
  function poserVoile() {
    if (pagePublique || voile) return;
    voile = document.createElement('style');
    voile.textContent =
      'html{visibility:hidden!important}' +
      'html::after{content:"ECG Prépa";visibility:visible;position:fixed;inset:0;z-index:2147483646;background:#0d0d0f;' +
      'color:#c8a96e;display:flex;align-items:center;justify-content:center;padding-bottom:84px;' +
      'font:700 1.6rem "Playfair Display",Georgia,serif}' +
      'html::before{content:"";visibility:visible;position:fixed;left:50%;top:50%;width:28px;height:28px;margin:-2px 0 0 -14px;' +
      'z-index:2147483647;border:3px solid #2a2a35;border-top-color:#c8a96e;border-radius:50%;animation:ecgtourne 1s linear infinite}' +
      '@keyframes ecgtourne{to{transform:rotate(360deg)}}' +
      '@media (prefers-reduced-motion:reduce){html::before{animation:none}}';
    (document.head || document.documentElement).appendChild(voile);
    setTimeout(leverVoile, 8000); /* filet de sécurité : jamais de page blanche définitive */
  }
  function leverVoile() {
    if (voile && voile.parentNode) voile.parentNode.removeChild(voile);
    voile = null;
  }
  /* Affichage immédiat si le compte a été vérifié récemment.
     Les pages réservées à l'admin (et l'espace de cours particuliers)
     gardent toujours le voile. */
  var verifRecente = (function () {
    if (pagePublique || pageReserveeAdmin || pageParticuliers) return false;
    var p = profilLocal();
    var t = +lire(K_VERIF) || 0;
    return !!(p && p.email && Date.now() - t < VERIF_OK_MS);
  })();
  if (!verifRecente) poserVoile();

  /* Information sur le stockage local, une seule fois par appareil. Le site n'utilise ni
     cookies publicitaires ni traceurs (voir confidentialite.html) : c'est une information,
     pas une demande de consentement. */
  function infoCookies() {
    var CLE = 'ecg_info_cookies';
    try { if (localStorage.getItem(CLE)) return; } catch (e) { return; }
    function poser() {
      if (document.getElementById('ecg-cookies')) return;
      var css = document.createElement('style');
      css.textContent =
        '#ecg-cookies{position:fixed;left:20px;bottom:20px;z-index:99998;width:380px;max-width:calc(100vw - 40px);' +
        'box-sizing:border-box;background:#1e1e24;border:1px solid #3a3a46;border-radius:18px;padding:22px 24px;' +
        'display:flex;flex-direction:column;gap:14px;box-shadow:0 18px 50px rgba(0,0,0,.5);color:#e8e6e0;' +
        'font-family:"DM Sans",system-ui,sans-serif}' +
        '#ecg-cookies b{font:700 1.25rem "Playfair Display",Georgia,serif}' +
        '#ecg-cookies p{margin:0;font-size:.88rem;line-height:1.6;font-weight:300;color:#a9a79f}' +
        '#ecg-cookies a{color:#c8a96e;text-decoration:underline}' +
        '#ecg-cookies button{align-self:flex-start;cursor:pointer;border:0;border-radius:999px;background:#c8a96e;color:#0d0d0f;' +
        'font:500 .88rem "DM Sans",system-ui,sans-serif;padding:12px 24px;min-height:44px}';
      document.head.appendChild(css);
      var d = document.createElement('div');
      d.id = 'ecg-cookies';
      d.setAttribute('role', 'region');
      d.setAttribute('aria-label', 'Information sur les cookies');
      d.innerHTML = '<b>Un mot sur les cookies</b>' +
        '<p>Ce site n\'utilise ni cookies publicitaires ni traceurs tiers : seulement le stockage nécessaire pour te garder connecté·e, retrouver tes favoris et compter les visites de façon anonyme. ' +
        '<a href="' + BASE + 'confidentialite.html">En savoir plus</a></p>' +
        '<button type="button">J\'ai compris</button>';
      d.querySelector('button').addEventListener('click', function () {
        try { localStorage.setItem(CLE, '1'); } catch (e) {}
        d.parentNode.removeChild(d);
      });
      document.body.appendChild(d);
    }
    if (document.body) poser(); else document.addEventListener('DOMContentLoaded', poser);
  }
  infoCookies();

  function alerteReseau(texte) {
    leverVoile();
    if (document.getElementById('ecg-alerte')) return;
    var poser = function () {
      var d = document.createElement('div');
      d.id = 'ecg-alerte';
      d.textContent = texte;
      d.style.cssText = 'position:fixed;top:0;left:0;right:0;z-index:2147483646;background:#3a2626;' +
        'color:#e8b0b0;font:400 .82rem/1.5 "DM Sans",system-ui,sans-serif;padding:11px 18px;text-align:center';
      document.body.appendChild(d);
    };
    if (document.body) poser();
    else document.addEventListener('DOMContentLoaded', poser);
  }

  /* ─── Chargement du client Supabase (une seule fois) ─── */
  var _sb = null;
  var _sessionActive = null; /* page de connexion : promesse « vraie session ? » */
  function chargerLib() {
    if (window.supabase && window.supabase.createClient) return Promise.resolve(window.supabase);
    return new Promise(function (ok, ko) {
      var s = document.createElement('script');
      s.src = BASE + SUPABASE_LIB;
      s.async = true;
      s.onload = function () {
        if (window.supabase && window.supabase.createClient) ok(window.supabase);
        else ko(new Error('supabase.js chargé mais inutilisable'));
      };
      s.onerror = function () { ko(new Error('supabase.js introuvable')); };
      (document.head || document.documentElement).appendChild(s);
    });
  }

  function sb() {
    if (_sb) return _sb;
    _sb = chargerLib().then(function (m) {
      return m.createClient(SUPABASE_URL, SUPABASE_ANON_KEY, {
        auth: {
          persistSession: true,
          autoRefreshToken: true,
          detectSessionInUrl: true,
          storageKey: 'ecg_auth'
        }
      });
    });
    return _sb;
  }

  /* ─── Abonnement Premium ──────────────────────────────────────
     La base (fonction « mon_abonnement ») est la seule source de
     vérité ; le miroir local ne sert qu'à afficher vite le badge.
     En cas d'erreur (réseau, table pas encore créée), le membre est
     considéré comme non abonné. */
  var _premium = null;
  function premiumLocal() {
    try { return JSON.parse(lire(K_PREMIUM) || 'null'); } catch (e) { return null; }
  }
  function statutPremium(forcer) {
    if (_premium && !forcer) return _premium;
    _premium = sb().then(function (c) {
      return c.rpc('mon_abonnement');
    }).then(function (r) {
      var d = (r && !r.error && r.data) ? r.data : { premium: false };
      d.premium = !!d.premium;
      ecrire(K_PREMIUM, JSON.stringify(d));
      return d;
    }).catch(function () {
      return { premium: false };
    });
    return _premium;
  }

  /* ─── Verrouillage universel de TOUTES les cartes cliquables ────
     Repère automatiquement, sur n'importe quelle page, chaque carte
     qui mène quelque part : celles marquées data-rubrique="…" (les
     16 grandes rubriques), et TOUTES les autres (.chapter-item,
     .choice-card, .home-card) — chapitres, leçons de langue,
     sous-choix — en déduisant leur identifiant depuis leur propre
     lien. Aucune modification de page n'est donc nécessaire pour
     qu'un nouveau chapitre ajouté plus tard soit lui aussi
     verrouillable : ça marche tout seul.
     Pour un membre : carte grisée, cadenas, clic neutralisé.
     Pour un administrateur : pas de grisage (il garde l'accès), mais
     un petit bouton apparaît directement sur la carte pour
     verrouiller/déverrouiller en un clic, sans passer par l'admin. */
  function resoudreDestination(el) {
    var href = (el.tagName === 'A') ? el.getAttribute('href') : null;
    if (!href) href = el.getAttribute('data-href'); /* cartes d'articles, construites en JS */
    if (!href) {
      var m = /location\.href\s*=\s*['"]([^'"]+)['"]/.exec(el.getAttribute('onclick') || '');
      if (m) href = m[1];
    }
    if (!href) return null;
    try { return cheminRelatifAuSite(new URL(href, location.href)); } catch (e) { return null; }
  }

  /* ─── Actualités : seul l'article le plus récent de chaque édition
     est gratuit, les autres sont Premium. L'article le plus récent est
     le premier de ACTU_DATA dans actualites/<code>/tous-<code>.html.
     Même règle pour la culture générale (dernière entrée de CG_DATA)
     et pour les espaces « au quotidien » (voir infoActu).
     Un réglage manuel (ligne dans rubriques_verrouillage, posée par les
     boutons ✦ de l'admin) l'emporte toujours sur cette règle. ─── */
  var _dernierActu = {};
  /* Cours de langues de 2e année (leçons de civilisation, DS) : Premium
     par défaut, tant qu'aucun réglage manuel n'existe pour la page. Les
     pages d'accueil de chaque langue restent ouvertes. */
  var FICHES_CIVI_GRATUITES = [
    'l-independance-et-les-peres-fondateurs', 'l-empire-britannique', 'canada/le-federalisme-et-les-institutions', 'australie/le-systeme-politique',
    'la-grande-famine-et-la-diaspora', 'la-reconquista-l-empire-et-le-siecle-d-or', 'la-revolution-mexicaine-et-le-pri', 'la-revolution-et-fidel-castro',
    'le-peronisme', 'allende-et-la-dictature-de-pinochet', 'le-chavisme-et-hugo-chavez', 'le-conflit-arme-et-les-farc',
    'le-sentier-lumineux', 'evo-morales-et-les-peuples-indigenes', 'la-guerre-civile-et-le-genocide-maya',
    'la-revolution-sandiniste', 'haiti-et-la-frontiere', 'correa-et-la-revolution-citoyenne', 'la-dictature-militaire-en-uruguay',
    'stroessner-et-le-parti-colorado', 'une-democratie-sans-armee', 'le-canal-de-panama', 'la-violence-et-la-migration', 'la-guerre-civile-du-salvador',
    'weimar-et-le-nazisme', 'autriche/le-systeme-politique', 'suisse/la-democratie-directe-et-le-federalisme'
  ];
  function estCoursLangue2(id) {
    /* Première leçon de chaque pays (civi-xx-1) : gratuite. */
    if (/\/civi-[a-z]+-1\.html$/.test(id || '')) return false;
    /* Fiches d'actualité (sujets du moment) : gratuites. */
    if (/^deuxieme_annee\/langues\/[^/]+\/sujets\//.test(id || '')) return false;
    /* Fiches express : la première fiche de chaque pays est gratuite (liste de
       outils/civi-express, fiche n° 1 de chaque pays). */
    /* Une entrée « pays/fiche » ne vise que ce pays : « le-systeme-politique » existe aussi au Royaume-Uni. */
    var m1 = /^deuxieme_annee\/langues\/[^/]+\/([^/]+)\/([^/]+)\.html$/.exec(id || '');
    if (m1 && (FICHES_CIVI_GRATUITES.indexOf(m1[2]) !== -1 || FICHES_CIVI_GRATUITES.indexOf(m1[1] + '/' + m1[2]) !== -1)) return false;
    return /^deuxieme_annee\/langues\/[^/]+\/[^/]+\/.+/.test(id || '') ||
           /^deuxieme_annee\/langues\/[^/]+\/(?!index\.html$)[^/]+\.html$/.test(id || '');
  }
  /* Fiches auteurs du cours d'Humanité : Premium par défaut, sauf la
     fiche d'Aristote, gratuite (choix du propriétaire, novembre 2026).
     Un réglage manuel de l'admin l'emporte toujours. */
  function estFicheAuteur(id) {
    var m = /^humanite\/cours-humanite\/fiches auteurs\/([^/]+?)(?:\.html)?$/.exec(id || '');
    return !!m && !/\.pdf$/.test(m[1]) && m[1] !== 'fiches-auteurs' && m[1] !== 'aristote' && m[1] !== 'index';
  }
  function infoActu(id) {
    var m = /^actualites\/(en|es|de|fr|monde)\/articles\/([^/]+?)(?:\.html)?$/.exec(id || '');
    if (m) return { code: m[1], slug: m[2] };
    /* Espaces « au quotidien » (langues de 1re année) : seul le dernier
       jour est gratuit, celui vers lequel pointe la carte du haut (.une)
       de l'index de l'espace. */
    var q = /^premiere_annee\/(langues\/[^/]+)\/quotidien\/([^/]+?)(?:\.html)?$/.exec(id || '');
    if (q && q[2] !== 'index') {
      return { code: 'q-' + q[1], slug: q[2], quotidien: 'jour',
               dossier: 'premiere_annee/' + q[1] + '/quotidien/' };
    }
    /* Culture générale : un dossier par fiche, la dernière ajoutée
       est la dernière entrée de CG_DATA. */
    var c = /^culture-generale\/([^/]+?)(?:\.html)?$/.exec(id || '');
    return c ? { code: 'cg', slug: c[1] } : null;
  }
  function dernierActu(code) {
    if (!_dernierActu[code] && code.indexOf('q-') === 0) {
      _dernierActu[code] = fetch(BASE + 'premiere_annee/' + code.slice(2) + '/quotidien/index.html', { cache: 'no-cache' })
        .then(function (r) { return r.ok ? r.text() : ''; })
        .then(function (t) {
          var m = /class="(?:i-)?une(?:\s[^"]*)?"\s+href="([^"\/]+?)(?:\.html)?"/.exec(t);
          return m ? m[1] : null;
        })
        .catch(function () { return null; });
    }
    if (!_dernierActu[code]) {
      var cg = code === 'cg';
      _dernierActu[code] = fetch(BASE + (cg ? 'culture-generale.html' : 'actualites/' + code + '/tous-' + code + '.html'), { cache: 'no-cache' })
        .then(function (r) { return r.ok ? r.text() : ''; })
        .then(function (t) {
          if (cg) {
            var re = /^\s*externalUrl:\s*'Culture-Generale\/([^'\/]+?)\.html'/gm, m2, dernier = null;
            while ((m2 = re.exec(t))) dernier = m2[1].toLowerCase();
            return dernier;
          }
          var m = /externalUrl:\s*'articles\/([^']+?)\.html'/.exec(t);
          return m ? m[1] : null;
        })
        .catch(function () { return null; });
    }
    return _dernierActu[code];
  }
  /* Complète « prem » : pour chaque article sans réglage manuel
     (absent de « lignes »), Premium s'il n'est pas le plus récent. */
  function appliquerRegleActu(prem, lignes, ids) {
    ids.forEach(function (id) { if (!lignes[id] && (estCoursLangue2(id) || estFicheAuteur(id))) prem[id] = true; });
    var codes = {};
    ids.forEach(function (id) { var m = infoActu(id); if (m && !lignes[id]) codes[m.code] = 1; });
    return Promise.all(Object.keys(codes).map(function (c) {
      return dernierActu(c).then(function (s) { codes[c] = s; });
    })).then(function () {
      ids.forEach(function (id) {
        var m = infoActu(id);
        if (m && !lignes[id] && codes[m.code]) prem[id] = (m.slug !== codes[m.code]);
      });
    });
  }

  function collecterNoeudsVerrouillables() {
    var noeuds = [];
    document.querySelectorAll('[data-rubrique], .chapter-item, .choice-card, .home-card, .actu-card, .civi-card, a.matiere').forEach(function (el) {
      var id = el.getAttribute('data-rubrique') || resoudreDestination(el);
      if (!id) return; /* carte décorative ou déjà figée « à venir » : on n'y touche pas */
      noeuds.push({ el: el, id: id });
    });
    return noeuds;
  }

  function ajouterCadenas(el) {
    if (el.querySelector('.ecg-cadenas')) return;
    if (getComputedStyle(el).position === 'static') el.style.position = 'relative';
    var b = document.createElement('span');
    b.className = 'ecg-cadenas';
    b.textContent = '🔒';
    b.style.cssText = 'position:absolute;top:10px;right:12px;font-size:.95rem;line-height:1;z-index:3;pointer-events:none';
    el.appendChild(b);
  }

  /* Carte d'une rubrique Premium, vue par un membre non abonné :
     elle reste visible (on voit ce qu'on rate) et porte un badge ;
     elle mène au contenu, qui propose de le débloquer. */
  function marquerPremium(el) {
    if (el.querySelector('.ecg-badge-premium')) return;
    if (getComputedStyle(el).position === 'static') el.style.position = 'relative';
    el.setAttribute('data-ecg-premium', '1');
    /* Le badge occupe la place de l'étoile des favoris : on la retire. */
    if (!document.getElementById('ecg-premium-css')) {
      var st = document.createElement('style');
      st.id = 'ecg-premium-css';
      st.textContent = '[data-ecg-premium] .ecg-fav-btn{display:none!important}';
      document.head.appendChild(st);
    }
    var b = document.createElement('span');
    b.className = 'ecg-badge-premium';
    b.textContent = '✦ Premium';
    b.style.cssText = 'position:absolute;top:10px;right:12px;z-index:3;pointer-events:none;' +
      'font:500 .6rem/1 "DM Mono",monospace;letter-spacing:.14em;text-transform:uppercase;' +
      'color:#12120f;background:#c8a96e;padding:4px 8px;border-radius:20px';
    el.appendChild(b);
  }
  /* Le clic sur une carte Premium suit son lien : la page du contenu
     propose elle-même de le débloquer (membre) ou de créer un compte
     (visiteur). Plus de renvoi vers les tarifs (Premium pas encore ouvert). */

  /* PDF des chapitres (liens « download ») : réservés aux abonnés Premium
     et à l'administrateur. Les autres sont envoyés vers les tarifs. */
  var _pdfOuvert = (function () {
    var p = profilLocal(), l = premiumLocal();
    return !!((p && p.role === 'admin') || (l && l.premium));
  })();
  function liensPdf() { return document.querySelectorAll('a[download][href$=".pdf"]'); }
  function marquerPdf() {
    liensPdf().forEach(function (a) {
      if (_pdfOuvert) { a.removeAttribute('data-ecg-pdf'); return; }
      a.setAttribute('data-ecg-pdf', '1');
      a.title = 'PDF réservé aux abonnés Premium';
    });
  }
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest && e.target.closest('a[download][href$=".pdf"]');
    if (!a || _pdfOuvert) return;
    e.preventDefault();
    e.stopPropagation();
    location.href = TARIFS_URL + '?depuis=' + encodeURIComponent(location.pathname);
  }, true);
  function initPdf() {
    if (!liensPdf().length) return;
    marquerPdf();
    var p = profilLocal();
    if (p && p.role === 'admin') { _pdfOuvert = true; marquerPdf(); return; }
    statutPremium().then(function (st) { _pdfOuvert = !!(st && st.premium); marquerPdf(); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initPdf);
  else initPdf();

  function griserPourMembre(el) {
    el.style.opacity = '0.45';
    el.style.pointerEvents = 'none';
    el.style.cursor = 'default';
    ajouterCadenas(el);
  }

  /* Bouton discret, toujours présent sur une carte reconnue, pour
     qu'un administrateur bascule son état sans quitter la page. */
  function ajouterBoutonAdmin(el, id, verrouille, premium) {
    if (getComputedStyle(el).position === 'static') el.style.position = 'relative';
    if (verrouille) ajouterCadenas(el);
    ajouterBoutonPremium(el, id, premium);
    var ancien = el.querySelector('.ecg-bouton-verrou');
    if (ancien) ancien.parentNode.removeChild(ancien);
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'ecg-bouton-verrou';
    btn.textContent = verrouille ? '🔓' : '🔒';
    btn.title = verrouille ? 'Déverrouiller' : 'Verrouiller';
    btn.setAttribute('aria-label', btn.title);
    btn.style.cssText = 'position:absolute;bottom:10px;right:10px;z-index:5;border:0;border-radius:50%;' +
      'width:28px;height:28px;display:flex;align-items:center;justify-content:center;' +
      'font-size:.85rem;line-height:1;cursor:pointer;pointer-events:auto;' +
      'opacity:.94;background:' + (verrouille ? '#9ecba0' : '#e08a8a');
    btn.addEventListener('click', function (e) {
      e.preventDefault(); e.stopPropagation();
      btn.disabled = true; btn.textContent = '…';
      Auth.admin.verrouillerRubrique(id, !verrouille, premium)
        .then(function () { nettoyerCartes(); appliquerVerrouillageCartes(); })
        .catch(function () { btn.disabled = false; btn.textContent = verrouille ? '🔓' : '🔒'; btn.title = verrouille ? 'Déverrouiller' : 'Verrouiller'; });
    });
    el.appendChild(btn);
  }

  /* Second bouton admin, à gauche du cadenas : bascule Premium.
     Doré = rubrique réservée aux abonnés ; gris = gratuite. */
  function ajouterBoutonPremium(el, id, premium) {
    var ancien = el.querySelector('.ecg-bouton-premium');
    if (ancien) ancien.parentNode.removeChild(ancien);
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'ecg-bouton-premium';
    btn.textContent = '✦';
    btn.title = premium ? 'Premium — rendre gratuit' : 'Gratuit — passer en Premium';
    btn.setAttribute('aria-label', btn.title);
    btn.style.cssText = 'position:absolute;bottom:10px;right:44px;z-index:5;border:0;border-radius:50%;' +
      'width:28px;height:28px;display:flex;align-items:center;justify-content:center;' +
      'font-size:.85rem;line-height:1;cursor:pointer;pointer-events:auto;opacity:.94;' +
      (premium ? 'background:#c8a96e;color:#12120f' : 'background:#3a3a44;color:#8a8880');
    btn.addEventListener('click', function (e) {
      e.preventDefault(); e.stopPropagation();
      btn.disabled = true; btn.textContent = '…';
      Auth.admin.definirPremium(id, !premium)
        .then(function () { nettoyerCartes(); appliquerVerrouillageCartes(); })
        .catch(function (err) {
          btn.disabled = false; btn.textContent = '✦';
          alert(String((err && err.message) || err));
        });
    });
    el.appendChild(btn);
  }

  /* Retire cadenas, boutons et badges posés sur les cartes : permet de
     ré-appliquer l'état sans recharger la page. */
  function nettoyerCartes() {
    document.querySelectorAll('.ecg-cadenas, .ecg-bouton-verrou, .ecg-bouton-premium, .ecg-badge-premium')
      .forEach(function (n) { n.parentNode && n.parentNode.removeChild(n); });
    document.querySelectorAll('[data-ecg-premium]').forEach(function (n) { n.removeAttribute('data-ecg-premium'); });
  }

  function appliquerVerrouillageCartes() {
    var noeuds = collecterNoeudsVerrouillables();
    if (!noeuds.length) return;
    var admin = (function () { var p = profilLocal(); return !!p && p.role === 'admin'; })();
    /* select('*') : fonctionne avant comme après l'ajout de la
       colonne « premium » (supabase/premium.sql). */
    sb().then(function (c) {
      return c.from('rubriques_verrouillage').select('*');
    }).then(function (r) {
      if (!r || r.error) return;
      var etat = {}, prem = {}, lignes = {}, auMoinsUnPremium = false;
      (r.data || []).forEach(function (x) {
        etat[x.id] = !!x.verrouille;
        prem[x.id] = !!x.premium;
        lignes[x.id] = true;
        if (x.premium) auMoinsUnPremium = true;
      });
      return appliquerRegleActu(prem, lignes, noeuds.map(function (n) { return n.id; })).then(function () {
      for (var k in prem) if (prem[k]) auMoinsUnPremium = true;
      var abonne = (admin || !auMoinsUnPremium) ? Promise.resolve({ premium: true }) : statutPremium();
      return abonne.then(function (st) {
        /* Contenus déjà débloqués par ce membre : pas de badge Premium. */
        var ouverts = (!admin && !st.premium && profilLocal())
          ? Deblocages.etat().then(function (e) { return (e && e.pages) || []; }, function () { return []; })
          : Promise.resolve([]);
        return ouverts.then(function (pages) {
        noeuds.forEach(function (n) {
          var v = !!etat[n.id], p = !!prem[n.id];
          if (admin) ajouterBoutonAdmin(n.el, n.id, v, p);
          else if (v) griserPourMembre(n.el);
          else if (p && !st.premium && pages.indexOf(String(n.id).toLowerCase()) === -1) marquerPremium(n.el);
        });
        });
      });
      });
    }).catch(function () { /* silencieux : les cartes gardent leur état par défaut (déverrouillé) */ });
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', appliquerVerrouillageCartes);
  } else {
    appliquerVerrouillageCartes();
  }
  /* Les listes d'actualités se reconstruisent à chaque filtre : on
     remet badges et boutons sur les nouvelles cartes. */
  document.addEventListener('DOMContentLoaded', function () {
    var grille = document.querySelector('.actu-grid, #cg-grid');
    if (!grille || !window.MutationObserver) return;
    var t = null;
    new MutationObserver(function (muts) {
      var neuf = muts.some(function (m) {
        return Array.prototype.some.call(m.addedNodes, function (n) {
          return n.nodeType === 1 && n.classList &&
            (n.classList.contains('actu-card') || !!(n.querySelector && n.querySelector('.actu-card')));
        });
      });
      if (!neuf) return;
      clearTimeout(t);
      t = setTimeout(appliquerVerrouillageCartes, 120);
    }).observe(grille, { childList: true, subtree: true });
  });

  function agent() { return (navigator.userAgent || '').slice(0, 400); }
  function plateforme() { return (navigator.platform || '').slice(0, 80); }

  function noter(type, email, detail) {
    return sb().then(function (c) {
      return c.rpc('noter', {
        p_type: type, p_email: email || '', p_detail: detail || '', p_agent: agent()
      });
    }).catch(function () {});
  }

  var MOTIFS = {
    bloque: 'Ton compte a été désactivé par l\'administrateur.',
    attente: 'Ton compte attend la validation de l\'administrateur.',
    supprime: 'Ton compte a été supprimé.',
    session_fermee: 'Ta session a été fermée : ton compte a été ouvert sur un autre appareil, ou fermé par l\'administrateur.',
    anonyme: 'Ta session a expiré.'
  };

  function versLogin(raison) {
    memoriser(null); effacer(K_SID);
    var url = LOGIN_URL + (raison ? '?raison=' + encodeURIComponent(raison) : '');
    location.replace(url);
  }

  /* ══════════════════════════════════════════════════════════════
     API publique — mêmes noms qu'avant, pour ne rien casser
     ══════════════════════════════════════════════════════════════ */
  var Auth = {
    /* Donne accès au client Supabase déjà authentifié.
       Utilisé par mails.js pour appeler la fonction d'envoi. */
    client: function () { return sb(); },

    /* Questionnaire de bienvenue (questionnaire.js) : 'proposer' (une fois par membre) ou 'ouvrir' (menu du compte). */
    questionnaire: function (action) {
      if (window.ECGQuestionnaire) return window.ECGQuestionnaire[action]();
      var s = document.createElement('script');
      s.src = BASE + 'questionnaire.js';
      s.onload = function () { if (window.ECGQuestionnaire) window.ECGQuestionnaire[action](); };
      document.head.appendChild(s);
    },

    isValidEmail: function (email) {
      return /^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(String(email || '').trim());
    },

    passwordScore: function (pw) {
      pw = pw || '';
      var s = 0;
      if (pw.length >= 8) s++;
      if (pw.length >= 12) s++;
      if (/[a-z]/.test(pw) && /[A-Z]/.test(pw)) s++;
      if (/\d/.test(pw)) s++;
      if (/[^\w\s]/.test(pw)) s++;
      return Math.min(s, 4);
    },

    /* Profil du visiteur connecté — lecture synchrone du miroir local.
       Champs : id, email, prenom, nom, role, statut. */
    current: function () { return profilLocal(); },

    estAdmin: function () {
      var p = profilLocal();
      return !!p && p.role === 'admin';
    },

    loginUrl: LOGIN_URL,
    homeUrl: HOME_URL,
    adminUrl: ADMIN_URL,
    enLigneMs: EN_LIGNE_MS,

    /* ─── Inscription ─── */
    signup: function (prenom, nom, email, password) {
      email = String(email || '').trim().toLowerCase();
      prenom = String(prenom || '').trim();
      nom = String(nom || '').trim();

      if (!prenom) return Promise.reject('Indique ton prénom.');
      if (!Auth.isValidEmail(email)) return Promise.reject('Cette adresse e-mail n\'est pas valide.');
      if (password.length < 8) return Promise.reject('Le mot de passe doit faire au moins 8 caractères.');

      return sb().then(function (c) {
        return c.auth.signUp({
          email: email,
          password: password,
          options: { data: { prenom: prenom, nom: nom } }
        });
      }).then(function (r) {
        if (r.error) {
          var m = String(r.error.message || '');
          if (/inscriptions_fermees/.test(m)) throw 'Les inscriptions sont fermées pour le moment.';
          if (/already registered|already been registered|User already/i.test(m)) throw 'Un compte existe déjà avec cette adresse.';
          if (/Password should be/i.test(m)) throw 'Le mot de passe doit faire au moins 8 caractères.';
          if (/rate limit|too many/i.test(m)) throw 'Trop de tentatives. Réessaie dans quelques minutes.';
          throw 'Inscription impossible : ' + m;
        }
        Stats.evenement('inscription');
        return { email: email, prenom: prenom, nom: nom };
      }, function (e) { throw typeof e === 'string' ? e : 'Connexion au serveur impossible.'; });
    },

    /* ─── Connexion ───
       Toujours rejetée avec une phrase en français (jamais un objet
       Error ni un message technique en anglais). Le client Supabase
       peut échouer sur son verrou interne quand plusieurs onglets du
       site sont ouverts (« lock … timed out ») : on réessaie une fois. */
    login: function (email, password) {
      email = String(email || '').trim().toLowerCase();
      var client;
      var RESEAU = 'Connexion au serveur impossible. Vérifie ta connexion internet et réessaie.';
      var estReseau = function (m) { return /fetch|network|load failed|timed? ?out|lock/i.test(m); };
      var connecter = function (essai) {
        return client.auth.signInWithPassword({ email: email, password: password }).catch(function (e) {
          if (essai === 0) return new Promise(function (ok) { setTimeout(ok, 800); }).then(function () { return connecter(1); });
          throw e;
        });
      };
      return sb().then(function (c) {
        client = c;
        return connecter(0);
      }).then(function (r) {
        if (r.error) {
          var m = String(r.error.message || '');
          if (/Invalid login credentials/i.test(m)) {
            noter('refus', email, 'identifiants incorrects');
            throw 'Adresse e-mail ou mot de passe incorrect.';
          }
          if (/Email not confirmed/i.test(m)) throw 'Confirme d\'abord ton adresse e-mail (vérifie tes courriels).';
          if (/rate limit|too many/i.test(m) || r.error.status === 429) throw 'Trop de tentatives. Réessaie dans quelques minutes.';
          if (!m || estReseau(m) || !r.error.status) throw RESEAU;
          throw 'Connexion impossible : ' + m;
        }
        return client.rpc('demarrer_session', { p_agent: agent(), p_plateforme: plateforme() });
      }).then(function (r) {
        var d = r && r.data;
        if (!d || !d.ok) {
          /* Erreur de la requête elle-même (réseau) : ce n'est pas un refus du compte. */
          var motif = (r && r.error) ? RESEAU : (MOTIFS[(d && d.statut) || 'anonyme'] || 'Connexion refusée.');
          return client.auth.signOut().catch(function () {}).then(function () { throw motif; });
        }
        memoriser(d.profil);
        ecrire(K_SID, d.session);
        return d.profil;
      }).catch(function (e) {
        if (typeof e === 'string') throw e;
        throw RESEAU;
      });
    },

    /* La page de connexion demande s'il existe déjà une vraie session
       (pas seulement le profil gardé en mémoire dans le navigateur). */
    sessionActive: function () { return _sessionActive || Promise.resolve(false); },

    /* ─── Déconnexion ─── */
    logout: function () {
      var sid = lire(K_SID);
      return sb().then(function (c) {
        return c.rpc('terminer_session', { p_session: sid }).catch(function () {})
          .then(function () { return c.auth.signOut(); });
      }).catch(function () {}).then(function () {
        memoriser(null); effacer(K_SID);
        location.href = LOGIN_URL;
      });
    },

    /* ─── Suppression de son propre compte ─── */
    deleteAccount: function () {
      return sb().then(function (c) {
        /* Un compte ne peut pas se supprimer lui-même côté client sans clé
           secrète : on le désactive, l'administrateur finalise ensuite. */
        return c.from('profils').update({ statut: 'bloque' }).eq('id', (profilLocal() || {}).id);
      }).then(function () { return Auth.logout(); });
    },

    /* ─── Lettre d'information : les choix du membre ───────────
       Six rubriques indépendantes ; on peut n'en cocher aucune. */
    newsletter: {

      /* La liste des rubriques proposées (copie, non modifiable). */
      rubriques: function () {
        return RUBRIQUES.map(function (r) {
          return { id: r.id, titre: r.titre, detail: r.detail };
        });
      },

      /* Les rubriques auxquelles le membre connecté est abonné.
         Renvoie un tableau d'identifiants : ['monde','culture'] */
      mes: function () {
        var moi = profilLocal();
        if (!moi || !moi.id) return Promise.resolve([]);
        return sb().then(function (c) {
          return c.from('newsletter_abonnements')
                  .select('rubrique')
                  .eq('utilisateur', moi.id);
        }).then(function (r) {
          if (r.error) throw new Error(r.error.message);
          return (r.data || []).map(function (x) { return x.rubrique; });
        });
      },

      /* Enregistre la sélection complète : ce qui n'est pas dans
         la liste est désabonné, ce qui est nouveau est ajouté. */
      definir: function (liste) {
        var moi = profilLocal();
        if (!moi || !moi.id) return Promise.reject('Connecte-toi pour choisir tes rubriques.');

        var connues = RUBRIQUES.map(function (r) { return r.id; });
        var voulues = [].concat(liste || []).filter(function (x) {
          return connues.indexOf(x) !== -1;
        });

        var client;
        return sb().then(function (c) {
          client = c;
          return c.from('newsletter_abonnements').select('rubrique').eq('utilisateur', moi.id);
        }).then(function (r) {
          if (r.error) throw new Error(r.error.message);
          var actuelles = (r.data || []).map(function (x) { return x.rubrique; });

          var aRetirer = actuelles.filter(function (x) { return voulues.indexOf(x) === -1; });
          var aAjouter = voulues.filter(function (x) { return actuelles.indexOf(x) === -1; });

          var travaux = [];
          if (aRetirer.length) {
            travaux.push(client.from('newsletter_abonnements')
              .delete().eq('utilisateur', moi.id).in('rubrique', aRetirer));
          }
          if (aAjouter.length) {
            travaux.push(client.from('newsletter_abonnements').insert(
              aAjouter.map(function (x) { return { utilisateur: moi.id, rubrique: x }; })
            ));
          }
          return Promise.all(travaux);
        }).then(function (res) {
          (res || []).forEach(function (r) {
            if (r && r.error) throw new Error(r.error.message);
          });
          return voulues;
        });
      },

      /* Mémorise un choix fait avant d'avoir une session ouverte
         (case cochée sur le formulaire d'inscription). Il sera
         appliqué tout seul à la première connexion réussie. */
      differer: function (liste) {
        try { ecrire(K_NL_ATTENTE, JSON.stringify(liste || [])); } catch (e) {}
      }
    },

    /* ─── Abonnement Premium ────────────────────────────────────
       Le paiement est confié à Stripe : le site ne voit jamais de
       numéro de carte. Ces méthodes ne font qu'ouvrir les pages
       Stripe via les fonctions Edge « stripe-paiement » et
       « stripe-portail ». */
    premium: {
      tarifsUrl: TARIFS_URL,

      /* Copie des offres affichées (voir OFFRES_PREMIUM). */
      offres: function () {
        return OFFRES_PREMIUM.map(function (o) { var c = {}; for (var k in o) c[k] = o[k]; return c; });
      },

      /* { premium, statut, offre, fin_periode, annulation_prevue }
         forcer = true pour ignorer le résultat déjà en mémoire. */
      statut: function (forcer) { return statutPremium(forcer); },

      /* Lecture synchrone du dernier statut connu (affichage). */
      local: function () { return premiumLocal(); },

      /* Redirige vers la page de paiement Stripe.
         offre : 'mensuel' | 'annuel'
         renonciation : true si le membre a coché la case de
         renonciation au délai de rétractation (obligatoire). */
      payer: function (offre, renonciation) {
        return appelerFonction('stripe-paiement', { offre: offre, renonciation: renonciation === true })
          .then(function (d) { location.href = d.url; return d; });
      },

      /* Code d'accès offert par l'administrateur. Si c'est le bon,
         la base ouvre le Premium à ce membre (statut « offert »). */
      utiliserCode: function (code) {
        return sb().then(function (c) {
          return c.rpc('utiliser_code_acces', { p_code: String(code || '') });
        }).then(function (r) {
          if (r.error) {
            /* Le détail technique aide à diagnostiquer (fonction absente, droits…). */
            throw new Error('Vérification impossible pour le moment (' + (r.error.message || r.error.code || 'erreur serveur') + ').');
          }
          var d = r.data || {};
          if (d.ok) { _premium = null; return true; }
          throw new Error({
            connexion: 'Connecte-toi avec un compte actif pour utiliser un code.',
            trop_de_tentatives: 'Trop d\'essais. Réessaie dans une heure.',
            inactif: 'Aucun code d\'accès n\'est valable en ce moment.',
            mauvais_code: 'Ce code n\'est pas le bon.',
            code_desactive: 'Ce code n\'est plus valable.',
            code_epuise: 'Ce code a déjà été utilisé par le nombre maximum de personnes.',
            deja_abonne: 'Tu as déjà un abonnement Premium en cours : garde-le, ou résilie-le avant d\'utiliser un code.'
          }[d.raison] || 'Code refusé.');
        });
      },

      /* Ouvre le portail client Stripe (carte, factures, résiliation). */
      gerer: function () {
        return appelerFonction('stripe-portail', {})
          .then(function (d) { location.href = d.url; return d; });
      }
    },

    /* Permet aux autres scripts d'attendre que la base soit prête */
    pret: function () { return sb(); },
    client: sb
  };

  /* Appel d'une fonction Edge qui renvoie { url } ou { erreur }.
     Les messages d'erreur sont rédigés côté serveur, en français. */
  function appelerFonction(nom, corps) {
    return sb().then(function (c) {
      return c.functions.invoke(nom, { body: corps });
    }).then(function (r) {
      if (r.error) {
        /* Réponse d'erreur de la fonction : on récupère son message. */
        var ctx = r.error.context;
        if (ctx && typeof ctx.json === 'function') {
          return ctx.json().catch(function () { return {}; }).then(function (d) {
            throw new Error((d && d.erreur) || 'Service de paiement indisponible pour le moment.');
          });
        }
        throw new Error('Service de paiement indisponible pour le moment.');
      }
      if (!r.data || r.data.erreur || !r.data.url) {
        throw new Error((r.data && r.data.erreur) || 'Réponse inattendue du service de paiement.');
      }
      return r.data;
    });
  }

  window.ECGAuth = Auth;

  /* ══════════════════════════════════════════════════════════════
     Statistiques de fréquentation (onglet « Statistiques » de l'admin)
     Une ligne par page ouverte, y compris les pages publiques et par
     les visiteurs sans compte : chemin, titre, téléphone ou
     ordinateur, système, temps de lecture actif (onglet visible et
     geste dans les 90 dernières secondes), part de la page parcourue,
     source de la visite (Google, Instagram, direct…).
     Le visiteur est reconnu par un identifiant tiré au hasard et gardé
     dans le navigateur (ecg_visiteur, 13 mois), jamais par son compte :
     on compte des navigateurs sans savoir à qui ils sont. Une visite =
     des pages sans pause de plus de 30 minutes (ecg_visite).
     Événements : mur Premium, clic « payer », inscription, recherche.
     L'administrateur n'est pas compté. Base :
     supabase/statistiques-lecture.sql
     ══════════════════════════════════════════════════════════════ */
  var Stats = (function () {
    var K_VISITEUR = 'ecg_visiteur', K_VISITE = 'ecg_visite';
    var nouveau = false;
    function hasard() {
      return (window.crypto && crypto.randomUUID) ? crypto.randomUUID()
        : 'xxxxxxxx-xxxx-4xxx-8xxx-xxxxxxxxxxxx'.replace(/x/g, function () { return (Math.random() * 16 | 0).toString(16); });
    }
    function estAdmin() { var p = profilLocal(); return !!(p && p.role === 'admin'); }
    var visiteur = (function () {
      try {
        var v = JSON.parse(localStorage.getItem(K_VISITEUR) || 'null');
        if (v && v.id && Date.now() - v.t < 395 * 864e5) return v.id;
        v = { id: hasard(), t: Date.now() };
        localStorage.setItem(K_VISITEUR, JSON.stringify(v));
        nouveau = true;
        return v.id;
      } catch (e) { return hasard(); }
    })();
    function visite() {
      var v = null, entree = false;
      /* Gardée dans localStorage (et plus sessionStorage) : un lien ouvert
         dans un nouvel onglet continue la même visite au lieu d'en
         compter une nouvelle venue du « Lien du site ». */
      try { v = JSON.parse(localStorage.getItem(K_VISITE) || sessionStorage.getItem(K_VISITE) || 'null'); } catch (e) {}
      if (!v || !v.id || Date.now() - v.t > 30 * 60000) { v = { id: hasard() }; entree = true; }
      v.t = Date.now();
      try { localStorage.setItem(K_VISITE, JSON.stringify(v)); } catch (e) {}
      return { id: v.id, entree: entree };
    }
    function source() {
      try {
        /* utm_source (ChatGPT ajoute « utm_source=chatgpt.com ») : lu comme
           une adresse, pour tomber dans la même famille que le référent. */
        var u = new URLSearchParams(location.search).get('utm_source');
        var h = u ? u.replace(/^https?:\/\//, '').split('/')[0].replace(/^www\./, '').toLowerCase()
          : document.referrer ? new URL(document.referrer).hostname.replace(/^www\./, '').toLowerCase() : '';
        if (!h) return 'Accès direct';
        if (!u && h === location.hostname.replace(/^www\./, '').toLowerCase()) return 'Lien du site';
        var R = [[/(^|\.)google\./, 'Google'], [/bing\.com$/, 'Bing'], [/(duckduckgo|qwant|ecosia|yahoo|brave)\./, 'Autre moteur'],
                 [/instagram\.com$/, 'Instagram'], [/tiktok\.com$/, 'TikTok'], [/(facebook\.com|fb\.com)$/, 'Facebook'],
                 [/(^|\.)(t\.co|twitter\.com|x\.com)$/, 'X (Twitter)'], [/(youtube\.com|youtu\.be)$/, 'YouTube'],
                 [/linkedin\.com$|lnkd\.in$/, 'LinkedIn'], [/snapchat\.com$/, 'Snapchat'], [/discord(app)?\.com$/, 'Discord'],
                 [/(whatsapp\.com|wa\.me)$/, 'WhatsApp'], [/reddit\.com$/, 'Reddit'], [/(chatgpt\.com|openai\.com|perplexity\.ai|claude\.ai)$/, 'Assistant IA'],
                 [/(mail\.|outlook\.|gmail\.)/, 'E-mail'], [/^(chatgpt|openai|perplexity|claude|copilot|gemini)\b/, 'Assistant IA'],
                 [/^(google)$/, 'Google'], [/^(instagram|ig)$/, 'Instagram'], [/^(newsletter|email|mail)$/, 'E-mail']];
        for (var i = 0; i < R.length; i++) if (R[i][0].test(h)) return R[i][1];
        return (u || h).slice(0, 60);
      } catch (e) { return 'Inconnue'; }
    }
    function systeme() {
      var ua = navigator.userAgent || '';
      if (/iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1)) return 'iOS';
      if (/Android/.test(ua)) return 'Android';
      if (/CrOS/.test(ua)) return 'ChromeOS';
      if (/Windows/.test(ua)) return 'Windows';
      if (/Macintosh|Mac OS X/.test(ua)) return 'macOS';
      if (/Linux/.test(ua)) return 'Linux';
      return 'Autre';
    }
    function cheminPage() {
      var page = cheminActuelBrut();
      if (!page) return null;
      if (page.slice(-1) === '/') page += 'index.html';
      else if (page.split('/').pop().indexOf('.') === -1) page += '.html';
      return page.slice(0, 300);
    }

    /* Robots déclarés : navigateur piloté par un programme
       (navigator.webdriver) ou nom de robot dans l'agent. Ils ne sont
       pas mesurés du tout. Les autres robots sont écartés en base :
       aucun geste (défilement, toucher, clic, souris, clavier). */
    function estRobot() {
      try {
        if (navigator.webdriver) return true;
        return /bot\b|bot\/|crawl|spider|slurp|headless|lighthouse|pagespeed|prerender|preview|facebookexternalhit|embedly|quora|pinterest|vkshare|w3c_validator|whatsapp|telegram|discord|skype|gtmetrix|pingdom|uptime|monitor|curl|wget|python|java\/|go-http|axios|node-fetch|phantom|selenium|puppeteer|playwright/i
          .test(navigator.userAgent || '');
      } catch (e) { return false; }
    }

    var lancee = false;
    function mesurer() {
      if (lancee || estAdmin() || estRobot()) return;
      lancee = true;
      try {
        var page = cheminPage();
        if (!page) return;
        var titre = window.ECG_PAGE_404 === true ? 'Page introuvable'
          : (document.title || '').replace(/^\s*ECG Pr[ée]pa\s*[—–·|-]\s*/i, '').replace(/\s*[—–·|-]\s*ECG Pr[ée]pa\s*$/i, '').trim();
        var mobile = (window.matchMedia && matchMedia('(max-width: 760px)').matches) ||
          /Mobi|Android|iPhone|iPad/i.test(navigator.userAgent || '');
        var appli = !!((window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone);
        var vis = visite();
        var cle = hasard();
        var id = null, actif = 0, geste = Date.now(), defil = 0, envoye = '', aBouge = false;

        var mesurerDefil = function () {
          var h = document.documentElement.scrollHeight || 1;
          var vu = Math.round(((window.scrollY || 0) + window.innerHeight) / h * 100);
          if (vu > defil) defil = Math.min(100, vu);
        };
        var bouger = function (e) {
          geste = Date.now();
          /* Un vrai geste : le défilement automatique du chargement
             (ancre, restauration) n'en est pas un. */
          if (!aBouge && (!e || e.isTrusted !== false) && Date.now() - debut > 400) { aBouge = true; envoyer(); }
        };
        var debut = Date.now();
        ['scroll', 'mousemove', 'keydown', 'touchstart', 'click'].forEach(function (t) {
          window.addEventListener(t, bouger, { passive: true });
        });
        window.addEventListener('scroll', mesurerDefil, { passive: true });
        setTimeout(mesurerDefil, 1500);
        setInterval(function () {
          if (!document.hidden && Date.now() - geste < 90000) actif += 5;
        }, 5000);

        /* Requête « simple » (texte brut, clé dans l'adresse) : pas de
           vérification préalable, donc elle part même quand l'élève
           quitte la page (sendBeacon). */
        var envoyer = function () {
          var corps = id + ';' + cle + ';' + actif + ';' + defil + ';' + (aBouge ? 1 : 0);
          if (!id || envoye === corps) return;
          envoye = corps;
          var url = SUPABASE_URL + '/rest/v1/rpc/finir_vue_texte?apikey=' + encodeURIComponent(SUPABASE_ANON_KEY);
          try {
            if (navigator.sendBeacon && navigator.sendBeacon(url, new Blob([corps], { type: 'text/plain;charset=UTF-8' }))) return;
            fetch(url, { method: 'POST', keepalive: true, headers: { 'Content-Type': 'text/plain;charset=UTF-8' }, body: corps })
              .catch(function () {});
          } catch (e) {}
        };
        document.addEventListener('visibilitychange', function () { if (document.hidden) envoyer(); });
        window.addEventListener('pagehide', envoyer);
        /* Filet de sécurité : la fermeture n'est pas toujours signalée
           (téléphone mis en veille, navigateur tué) ; on perd au plus 30 s. */
        setInterval(function () { if (!document.hidden) envoyer(); }, 30000);

        sb().then(function (c) {
          return c.rpc('noter_page', { p: {
            page: page, titre: titre.slice(0, 200), appareil: mobile ? 'mobile' : 'ordinateur',
            cle: cle, visiteur: visiteur, visite: vis.id, entree: vis.entree,
            source: vis.entree ? source() : null, nouveau: nouveau, systeme: systeme(), appli: appli
          } });
        }).then(function (r) {
          id = (r && !r.error && r.data) || null;
          if (aBouge) envoyer();
        }).catch(function () {});
      } catch (e) {}
    }

    /* Événement : type parmi mur_premium, clic_payer, inscription,
       recherche. Renvoie une promesse qui ne échoue jamais. */
    function evenement(type, detail, nombre, page) {
      /* Robots exclus ici aussi : ils déclenchaient 9 murs Premium sur 10. */
      if (estAdmin() || estRobot()) return Promise.resolve();
      return sb().then(function (c) {
        return c.rpc('noter_evenement', { p: {
          type: type, page: page || cheminPage(), detail: detail == null ? null : String(detail).slice(0, 120),
          nombre: nombre == null ? null : nombre, visiteur: visiteur
        } });
      }).catch(function () {});
    }

    return { mesurer: mesurer, evenement: evenement };
  })();
  Auth.stat = Stats.evenement;
  function mesurerLecture() { Stats.mesurer(); }
  /* Pages publiques : la mesure attend la fin du chargement, pour ne
     rien retarder à l'affichage. */
  function mesurerPlusTard() {
    var go = function () { setTimeout(mesurerLecture, 300); };
    if (document.readyState === 'complete') go(); else window.addEventListener('load', go);
  }

  /* ══════════════════════════════════════════════════════════════
     API d'administration — utilisée par admin.html
     Tout est en plus verrouillé côté base par les règles RLS :
     un membre qui appellerait ces méthodes n'obtiendrait rien.
     ══════════════════════════════════════════════════════════════ */
  function T(promesse) {
    return promesse.then(function (r) {
      if (r && r.error) throw new Error(traduire(r.error.message));
      return r ? r.data : null;
    });
  }
  function traduire(m) {
    m = String(m || '');
    if (/dernier_admin/.test(m)) return 'Impossible : il doit rester au moins un administrateur.';
    if (/non_autorise/.test(m))  return 'Action réservée aux administrateurs.';
    if (/soi_meme/.test(m))      return 'Tu ne peux pas supprimer ton propre compte ici.';
    if (/introuvable/.test(m))   return 'Compte introuvable.';
    if (/row-level security|violates/.test(m)) return 'Action refusée par la base de données.';
    return m;
  }

  Auth.admin = {
    enLigneMs: EN_LIGNE_MS,

    utilisateurs: function () {
      return sb().then(function (c) {
        return T(c.from('profils').select('*').order('cree_le', { ascending: false }));
      });
    },

    sessions: function () {
      return sb().then(function (c) {
        return T(c.from('sessions').select('*').order('vu', { ascending: false }));
      });
    },

    journal: function (limite) {
      return sb().then(function (c) {
        return T(c.from('journal').select('*').order('t', { ascending: false }).limit(limite || 300));
      });
    },

    config: function () {
      return sb().then(function (c) {
        return T(c.from('reglages').select('*').eq('id', 1).single());
      });
    },

    definirConfig: function (patch) {
      return sb().then(function (c) {
        return T(c.from('reglages').update(patch).eq('id', 1))
          .then(function () { return noter('reglage', (profilLocal() || {}).email, JSON.stringify(patch)); });
      });
    },

    /* statut : 'actif' | 'attente' | 'bloque' */
    definirStatut: function (id, statut, email) {
      return sb().then(function (c) {
        return T(c.from('profils').update({ statut: statut }).eq('id', id)).then(function () {
          if (statut !== 'actif') return T(c.from('sessions').delete().eq('utilisateur', id));
        }).then(function () {
          return noter(statut === 'bloque' ? 'blocage' : 'validation', email,
                       'par ' + (profilLocal() || {}).email);
        });
      });
    },

    /* ─── Verrouillage des rubriques (site entier) ──────────────
       Métadonnées fixes (nom, niveau, groupe d'affichage) : ne
       viennent pas de la base, juste de la liste ci-dessus. */
    listeRubriques: function () {
      return RUBRIQUES_SITE.map(function (r) {
        return { id: r.id, nom: r.nom, niveau: r.niveau, groupe: r.groupe };
      });
    },

    /* État réel (verrouillé ou non) stocké dans Supabase. Renvoie
       toujours un tableau, y compris avant que la table existe :
       une erreur ici ne doit jamais casser tout le tableau de bord. */
    rubriques: function () {
      return sb().then(function (c) {
        return c.from('rubriques_verrouillage').select('*');
      }).then(function (r) {
        return (r && !r.error && r.data) ? r.data : [];
      }).catch(function () { return []; });
    },

    verrouillerRubrique: function (id, verrouille, premium) {
      return sb().then(function (c) {
        var ligne = { id: id, verrouille: !!verrouille, maj_le: new Date().toISOString() };
        if (premium != null) ligne.premium = !!premium; /* garde l'état Premium effectif */
        return T(c.from('rubriques_verrouillage').upsert(ligne))
          .then(function () {
            var meta = RUBRIQUES_SITE.filter(function (r) { return r.id === id; })[0];
            var libelle = meta ? meta.nom + (meta.niveau === 3 ? ' (' + meta.groupe + ')' : '') : id;
            return noter('reglage', (profilLocal() || {}).email, libelle + (verrouille ? ' verrouillée' : ' déverrouillée'));
          });
      });
    },

    /* Réserve (ou non) une rubrique aux abonnés Premium.
       N'a aucun effet sur son verrouillage éventuel. */
    definirPremium: function (id, premium) {
      return sb().then(function (c) {
        return c.from('rubriques_verrouillage')
          .upsert({ id: id, premium: !!premium, maj_le: new Date().toISOString() });
      }).then(function (r) {
        if (r && r.error) {
          if (/premium/.test(r.error.message || '')) {
            throw new Error('La colonne « premium » n\'existe pas encore : lance supabase/premium.sql.');
          }
          throw new Error(traduire(r.error.message));
        }
        var meta = RUBRIQUES_SITE.filter(function (x) { return x.id === id; })[0];
        var libelle = meta ? meta.nom + (meta.niveau === 3 ? ' (' + meta.groupe + ')' : '') : id;
        return noter('reglage', (profilLocal() || {}).email, libelle + (premium ? ' → Premium' : ' → gratuite'));
      });
    },

    /* Codes d'accès au Premium : liste avec, pour chacun, { id, code, libelle,
       actif, limite, cree_le, utilisations, en_cours, derniere, membres[] } */
    statsLecture: function (jours, public_) {
      return sb().then(function (c) { return T(c.rpc('stats_lecture', { p_jours: jours || 30, p_public: public_ || 'tous' })); });
    },

    /* Statistiques de l'onglet et de la vue d'ensemble : visiteurs,
       lectures, temps de lecture (supabase/statistiques-site.sql). */
    statsSite: function (jours, public_) {
      return sb().then(function (c) { return T(c.rpc('stats_site', { p_jours: jours || 7, p_public: public_ || 'tous' })); });
    },

    /* Statistiques par contenu et par compte, sans nom (supabase/statistiques-comptes.sql). */
    statsContenus: function (jours, public_) {
      return sb().then(function (c) { return T(c.rpc('stats_contenus', { p_jours: jours || 30, p_public: public_ || 'tous' })); });
    },

    /* Questionnaire de bienvenue : seulement des totaux (supabase/questionnaire.sql). */
    statsQuestionnaire: function () {
      return sb().then(function (c) { return T(c.rpc('stats_questionnaire')); });
    },

    codesAcces: function () {
      return sb().then(function (c) { return T(c.rpc('codes_acces_admin')); })
        .then(function (d) { return d || []; });
    },

    /* Nouveau code : libelle (facultatif) et limite (nombre de personnes, 0 ou vide = sans limite) */
    creerCode: function (code, libelle, limite) {
      return sb().then(function (c) {
        return T(c.rpc('creer_code_acces', {
          p_code: String(code || ''), p_libelle: libelle ? String(libelle) : null,
          p_limite: limite ? parseInt(limite, 10) || null : null
        }));
      }).then(function (d) {
        if (d && d.ok === false) throw new Error(d.raison === 'doublon'
          ? 'Ce code existe déjà.' : 'Choisis un code d\'au moins 6 caractères.');
        noter('reglage', (profilLocal() || {}).email, 'code d\'accès créé' + (libelle ? ' (' + libelle + ')' : ''));
        return d;
      });
    },

    /* Champs à changer : { actif, libelle, limite } (limite 0 = sans limite) ; un champ absent ne change pas */
    modifierCode: function (id, champs) {
      champs = champs || {};
      return sb().then(function (c) {
        return T(c.rpc('modifier_code_acces', {
          p_id: id,
          p_actif: typeof champs.actif === 'boolean' ? champs.actif : null,
          p_libelle: champs.libelle == null ? null : String(champs.libelle),
          p_limite: champs.limite == null ? null : (parseInt(champs.limite, 10) || 0)
        }));
      }).then(function () {
        if (typeof champs.actif === 'boolean')
          noter('reglage', (profilLocal() || {}).email, 'code d\'accès ' + (champs.actif ? 'activé' : 'désactivé'));
      });
    },

    /* Supprime un code : les accès déjà ouverts avec lui restent. */
    supprimerCode: function (id) {
      return sb().then(function (c) { return T(c.rpc('supprimer_code_acces', { p_id: id })); })
        .then(function () { return noter('reglage', (profilLocal() || {}).email, 'code d\'accès supprimé'); });
    },

    /* Offre le Premium à un membre (sans date de fin). Ne touche jamais
       un abonnement payant en cours. */
    offrirPremium: function (u, apresMail) {
      return sb().then(function (c) {
        return T(c.rpc('offrir_acces_premium', { p_utilisateur: u.id }));
      }).then(function (d) {
        if (d && d.ok === false) throw new Error(d.raison === 'deja_abonne'
          ? 'Ce membre a déjà un abonnement payant en cours.' : 'Impossible d\'offrir le Premium.');
        noter('reglage', u.email, 'accès Premium offert par l\'administrateur');
        /* Mail automatique au membre (fonction « envoyer-mail ») : un échec
           d'envoi n'annule pas le cadeau, on le signale seulement. */
        var prenom = (u.prenom || '').trim();
        var corps = (prenom ? 'Bonjour ' + prenom : 'Bonjour') + ',\n\n' +
          'Bonne nouvelle : l\u2019administrateur d\u2019ECG Prépa t\u2019offre l\u2019abonnement Premium, sans date de fin.\n\n' +
          'Tu as désormais accès à tous les contenus réservés aux abonnés : cours de langues, actualités, culture générale et plus encore. ' +
          'Il te suffit de te connecter pour en profiter.\n\n' + SITE_URL_MAIL + '\n\nBonne révision !\nECG Prépa';
        /* Envoi en arrière-plan : le cadeau est déjà fait, le résultat du
           mail est rendu à part via « apresMail(true|false) ». */
        try {
          Promise.resolve(Auth.admin.envoyerMail([{ id: u.id, email: u.email, prenom: u.prenom, nom: u.nom }],
              'Ton abonnement Premium ECG Prépa est offert ✦', corps, 'libre'))
            .then(function (d) {
                    if (!apresMail) return;
                    if (d && d.echecs && d.echecs.length) apresMail(false, String((d.echecs[0] && d.echecs[0].erreur) || d.echecs[0]));
                    else apresMail(true);
                  },
                  function (err) { if (apresMail) apresMail(false, String((err && err.message) || err)); });
        } catch (e) { if (apresMail) apresMail(false); }
        return { ok: true };
      });
    },

    /* Retire un accès offert (ne touche jamais un abonnement payant). */
    retirerAccesOffert: function (id, email) {
      return sb().then(function (c) {
        return T(c.rpc('retirer_acces_offert', { p_utilisateur: id }));
      }).then(function () { return noter('reglage', email, 'accès Premium offert retiré'); });
    },

    /* Tous les abonnés (actuels et passés), avec nom et adresse. */
    abonnes: function () {
      return sb().then(function (c) {
        return T(c.rpc('abonnes_premium'));
      });
    },

    definirRole: function (id, role, email) {
      return sb().then(function (c) {
        return T(c.from('profils').update({ role: role }).eq('id', id))
          .then(function () { return noter('role', email, 'devient ' + role); });
      });
    },

    supprimer: function (id) {
      return sb().then(function (c) {
        return T(c.rpc('supprimer_utilisateur', { p_id: id }));
      });
    },

    /* Ferme une session : l'appareil concerné est renvoyé vers la
       page de connexion en moins d'une minute. */
    revoquerSession: function (sid, email) {
      return sb().then(function (c) {
        return T(c.from('sessions').delete().eq('id', sid))
          .then(function () { return noter('revocation', email, 'session fermée par un administrateur'); });
      });
    },

    deconnecterUtilisateur: function (id, email) {
      return sb().then(function (c) {
        return T(c.from('sessions').delete().eq('utilisateur', id).select('id'))
          .then(function (lignes) {
            noter('revocation', email, 'toutes les sessions fermées');
            return (lignes || []).length;
          });
      });
    },

    /* Envoie à l'utilisateur un courriel de réinitialisation.
       (Changer directement le mot de passe d'autrui exigerait la clé
        secrète, qui n'a pas sa place dans une page web.) */
    envoyerReinitialisation: function (email) {
      return sb().then(function (c) {
        return T(c.auth.resetPasswordForEmail(email, { redirectTo: LOGIN_URL }))
          .then(function () { return noter('mot-de-passe', email, 'lien de réinitialisation envoyé'); });
      });
    },

    definirNote: function (id, note) {
      return sb().then(function (c) {
        return T(c.from('profils').update({ note: String(note || '') }).eq('id', id));
      });
    },

    viderJournal: function () {
      return sb().then(function (c) {
        return T(c.from('journal').delete().gt('id', 0));
      });
    },

    /* ─── Courriels ─────────────────────────────────────────────
       Les modèles vivent dans la table « modeles_mail ».
       L'envoi passe par la fonction Edge « envoyer-mail », qui
       seule détient la clé du service d'expédition. */

    modelesMail: function () {
      return sb().then(function (c) {
        return T(c.from('modeles_mail').select('*').order('ordre', { ascending: true }));
      });
    },

    enregistrerModele: function (modele) {
      return sb().then(function (c) {
        return T(c.from('modeles_mail').upsert({
          id: modele.id,
          titre: modele.titre,
          objet: modele.objet,
          corps: modele.corps,
          ordre: modele.ordre || 100,
          maj_le: new Date().toISOString()
        }).select());
      });
    },

    supprimerModele: function (id) {
      return sb().then(function (c) {
        return T(c.from('modeles_mail').delete().eq('id', id));
      });
    },

    /* destinataires : [{ email, prenom, nom, id }]
       Renvoie { envoyes: n, echecs: [{ email, erreur }] } */
    envoyerMail: function (destinataires, objet, corps, modele) {
      return sb().then(function (c) {
        return c.functions.invoke('envoyer-mail', {
          body: {
            destinataires: destinataires,
            objet: objet,
            corps: corps,
            modele: modele || 'libre'
          }
        });
      }).then(function (r) {
        /* Une réponse non-2xx cache le vrai message dans r.error.context :
           on le lit pour afficher la cause exacte (ex. refus de Brevo). */
        if (r.error && r.error.context && typeof r.error.context.json === 'function') {
          return r.error.context.json().then(function (j) {
            if (j && j.erreur) throw new Error(j.erreur + (j.echecs && j.echecs[0] ? ' — ' + (j.echecs[0].erreur || '') : ''));
            return r;
          }, function () { return r; });
        }
        return r;
      }).then(function (r) {
        if (r.error) {
          var m = String(r.error.message || r.error);
          if (/Failed to send|not found|404|Failed to fetch/i.test(m)) {
            throw new Error('fonction_absente');
          }
          throw new Error(traduire(m));
        }
        if (r.data && r.data.erreur) throw new Error(r.data.erreur);
        return r.data;
      });
    },

    /* ─── Lettre d'information ──────────────────────────────────
       Le PDF est déposé dans le bucket « newsletters », puis la
       fonction Edge « envoyer-newsletter » se charge du reste :
       elle retrouve elle-même les adresses côté serveur. */

    rubriquesNewsletter: function () { return Auth.newsletter.rubriques(); },

    /* Combien d'abonnés actifs par rubrique : { monde: 12, en: 4, … } */
    effectifsNewsletter: function () {
      return sb().then(function (c) {
        return c.rpc('newsletter_effectifs');
      }).then(function (r) {
        if (r.error) throw new Error(traduire(r.error.message));
        var out = {};
        RUBRIQUES.forEach(function (x) { out[x.id] = 0; });
        (r.data || []).forEach(function (l) { out[l.rubrique] = l.abonnes; });
        return out;
      });
    },

    /* Les destinataires réels d'un envoi (comptes actifs seulement). */
    destinatairesNewsletter: function (rubriques) {
      return sb().then(function (c) {
        return c.rpc('newsletter_destinataires', { p_rubriques: [].concat(rubriques || []) });
      }).then(function (r) {
        if (r.error) throw new Error(traduire(r.error.message));
        return r.data || [];
      });
    },

    /* Dépose le PDF et renvoie { chemin, lien, taille }.
       Le lien signé reste valable un an. */
    /* Dépose un ou plusieurs PDF et renvoie un tableau
       [{ chemin, lien, taille, nom }, …], dans l'ordre de dépôt.
       Les liens signés restent valables un an. */
    televerserNewsletter: function (fichiers) {
      var liste = [].concat(fichiers || []).filter(Boolean);
      if (!liste.length) return Promise.reject(new Error('Aucun fichier choisi.'));

      var intrus = liste.filter(function (f) {
        return !/pdf$/i.test(f.name) && f.type !== 'application/pdf';
      });
      if (intrus.length) {
        return Promise.reject(new Error('Seuls des PDF sont acceptés (« ' + intrus[0].name + ' » n\'en est pas un).'));
      }

      var d = new Date();
      var horodatage = d.toISOString().slice(0, 10) + '-' +
                       String(d.getHours()).padStart(2, '0') +
                       String(d.getMinutes()).padStart(2, '0');

      /* Le numéro d'ordre évite que deux fichiers portant le même
         nom, déposés dans la même minute, s'écrasent l'un l'autre. */
      function cheminDe(fichier, rang) {
        var propre = String(fichier.name).toLowerCase()
          .normalize('NFD').replace(/[\u0300-\u036f]/g, '')
          .replace(/[^a-z0-9.-]+/g, '-').replace(/-+/g, '-').replace(/^-|-$/g, '');
        return d.getFullYear() + '/' + horodatage + '-' + (rang + 1) + '-' + propre;
      }

      var client;
      return sb().then(function (c) {
        client = c;

        /* Un dépôt à la fois : plus lent qu'en parallèle, mais on
           sait exactement quel fichier a posé problème. */
        return liste.reduce(function (chaine, fichier, rang) {
          return chaine.then(function (acquis) {
            var chemin = cheminDe(fichier, rang);
            return client.storage.from('newsletters').upload(chemin, fichier, {
              contentType: 'application/pdf',
              upsert: false
            }).then(function (r) {
              if (r.error) {
                var m = String(r.error.message || '');
                if (/Bucket not found/i.test(m)) throw new Error('Le dossier « newsletters » n\'existe pas encore : lance supabase-newsletter.sql.');
                if (/row-level security|not authorized/i.test(m)) throw new Error('Dépôt refusé : vérifie les règles du bucket « newsletters ».');
                throw new Error('« ' + fichier.name + ' » : ' + m);
              }
              return client.storage.from('newsletters').createSignedUrl(chemin, 60 * 60 * 24 * 365);
            }).then(function (r) {
              if (r.error) throw new Error(r.error.message);
              acquis.push({
                chemin: chemin,
                lien: r.data.signedUrl,
                taille: fichier.size,
                nom: fichier.name
              });
              return acquis;
            });
          });
        }, Promise.resolve([]));
      });
    },

    /* Redonne un lien de téléchargement pour une lettre déjà envoyée. */
    lienNewsletter: function (chemin, jours) {
      return sb().then(function (c) {
        return c.storage.from('newsletters')
                .createSignedUrl(chemin, 60 * 60 * 24 * (jours || 365));
      }).then(function (r) {
        if (r.error) throw new Error(r.error.message);
        return r.data.signedUrl;
      });
    },

    /* L'envoi lui-même.
       envoi = { rubriques, objet, corps, titre, chemin, lien, nomFichier, joindre }
       Renvoie { destinataires, envoyes, echecs: [{ email, erreur }] } */
    envoyerNewsletter: function (envoi) {
      return sb().then(function (c) {
        return c.functions.invoke('envoyer-newsletter', { body: envoi });
      }).then(function (r) {
        if (r.error) {
          var m = String(r.error.message || r.error);
          if (/Failed to send|not found|404|Failed to fetch/i.test(m)) {
            throw new Error('fonction_absente');
          }
          throw new Error(traduire(m));
        }
        if (r.data && r.data.erreur) throw new Error(r.data.erreur);
        return r.data;
      });
    },

    historiqueNewsletters: function (limite) {
      return sb().then(function (c) {
        return T(c.from('newsletters_envoyees').select('*')
                  .order('t', { ascending: false }).limit(limite || 60));
      });
    },

    historiqueMails: function (limite) {
      return sb().then(function (c) {
        return T(c.from('mails_envoyes').select('*').order('t', { ascending: false }).limit(limite || 200));
      });
    },

    exporter: function () {
      return Promise.all([Auth.admin.utilisateurs(), Auth.admin.sessions(), Auth.admin.journal(1000), Auth.admin.config()])
        .then(function (r) {
          return JSON.stringify({
            exporte: new Date().toISOString(),
            utilisateurs: r[0], sessions: r[1], journal: r[2], reglages: r[3]
          }, null, 2);
        });
    }
  };

  /* ══════════════════════════════════════════════════════════════
     Réinitialisation du mot de passe (retour depuis le courriel)
     ══════════════════════════════════════════════════════════════ */
  function estRetourRecuperation() {
    return /type=recovery/.test(location.hash) || /type=recovery/.test(location.search);
  }

  function formulaireNouveauMotDePasse() {
    leverVoile();
    var d = document.createElement('div');
    d.style.cssText = 'position:fixed;inset:0;z-index:2147483647;background:rgba(13,13,15,.96);' +
      'display:flex;align-items:center;justify-content:center;padding:24px;' +
      'font-family:"DM Sans",system-ui,sans-serif;color:#e8e6e0';
    d.innerHTML =
      '<div style="max-width:380px;width:100%;background:#16161a;border:1px solid #2a2a35;border-radius:16px;padding:32px">' +
      '<h2 style="font-family:\'Playfair Display\',serif;font-size:1.6rem;margin:0 0 8px">Nouveau mot de passe</h2>' +
      '<p style="color:#8a8880;font-size:.84rem;margin:0 0 20px">Choisis un mot de passe d\'au moins 8 caractères.</p>' +
      '<input type="password" id="ecg-np" placeholder="Nouveau mot de passe" ' +
      'style="width:100%;background:#1e1e24;border:1px solid #2a2a35;border-radius:9px;color:#e8e6e0;' +
      'font:400 .9rem/1 inherit;padding:12px 14px;outline:none;margin-bottom:12px">' +
      '<div id="ecg-nm" style="color:#e08a8a;font-size:.8rem;min-height:20px;margin-bottom:8px"></div>' +
      '<button id="ecg-nb" style="width:100%;background:#c8a96e;border:0;border-radius:9px;color:#12120f;' +
      'font:500 .88rem inherit;padding:12px;cursor:pointer">Enregistrer</button></div>';
    document.body.appendChild(d);

    var champ = d.querySelector('#ecg-np'), msg = d.querySelector('#ecg-nm'), btn = d.querySelector('#ecg-nb');
    champ.focus();
    btn.addEventListener('click', function () {
      if (champ.value.length < 8) { msg.textContent = '8 caractères minimum.'; return; }
      btn.disabled = true; btn.textContent = 'Enregistrement…';
      sb().then(function (c) { return c.auth.updateUser({ password: champ.value }); })
        .then(function (r) {
          if (r.error) throw r.error;
          msg.style.color = '#9ecba0';
          msg.textContent = 'Mot de passe mis à jour. Reconnecte-toi.';
          return sb().then(function (c) { return c.auth.signOut(); });
        })
        .then(function () { setTimeout(function () { location.href = LOGIN_URL; }, 1400); })
        .catch(function (e) {
          msg.textContent = String(e.message || e);
          btn.disabled = false; btn.textContent = 'Enregistrer';
        });
    });
    champ.addEventListener('keydown', function (e) { if (e.key === 'Enter') btn.click(); });
  }

  /* ══════════════════════════════════════════════════════════════
     Page de connexion
     ══════════════════════════════════════════════════════════════ */
  if (pageLogin) {
    var afficherRaison = function () {
      var raison = new URLSearchParams(location.search).get('raison');
      if (!raison) return;
      var el = document.getElementById('msg');
      if (el) { el.textContent = raison; el.className = 'msg show err'; }
    };
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', afficherRaison);
    else afficherRaison();

    /* Gère le retour depuis un courriel de réinitialisation, sinon
       regarde s'il existe une vraie session : si oui (et un profil
       connu), la page renvoie vers le site (Auth.sessionActive) ;
       sinon, le profil gardé en mémoire est périmé et on l'efface.
       Avant, la page se fiait au seul profil en mémoire : avec une
       session expirée, « Se connecter » renvoyait aussitôt à l'accueil. */
    _sessionActive = sb().then(function (c) {
      if (estRetourRecuperation()) {
        if (document.readyState === 'loading') {
          document.addEventListener('DOMContentLoaded', formulaireNouveauMotDePasse);
        } else formulaireNouveauMotDePasse();
        return false;
      }
      return c.auth.getSession().then(function (r) {
        if (r && r.data && r.data.session && profilLocal()) return true;
        memoriser(null); effacer(K_SID);
        return false;
      });
    }).catch(function () {
      alerteReseau('Impossible de joindre le serveur de comptes. Vérifie ta connexion.');
      return false;
    });
    mesurerPlusTard();
    return;
  }

  /* ══════════════════════════════════════════════════════════════
     Autres pages publiques (vitrine) : aucune vérification, aucun
     appel réseau. window.ECGAuth reste disponible pour lire le
     profil éventuellement mis en cache (bouton « continuer »).
     ══════════════════════════════════════════════════════════════ */
  if (pagePublique) { mesurerPlusTard(); return; }

  /* ══════════════════════════════════════════════════════════════
     Pages protégées : vérification, puis badge utilisateur
     ══════════════════════════════════════════════════════════════ */
  var client = null;

  /* Mode rapide : on monte tout de suite le badge avec le profil en
     cache ; la vérification ci-dessous tourne en arrière-plan. */
  if (verifRecente) demarrerBadge(profilLocal());

  sb()
    .then(function (c) { client = c; return c.auth.getSession(); })
    .then(function (r) {
      if (!r.data || !r.data.session) {
        if (pageParticuliers) { introuvable(); return Promise.reject('redirige'); }
        if (pageOuverte) { return visiteur(); }
        versLogin();
        return Promise.reject('redirige');
      }
      return client.rpc('battement', { p_session: lire(K_SID) || null });
    })
    .then(function (r) {
      var d = r && r.data;

      /* Session valide côté base mais aucun identifiant local
         (nouvel onglet, session restaurée) : on en ouvre une. */
      if (d && !d.ok && d.raison === 'session_fermee' && !lire(K_SID)) {
        return client.rpc('demarrer_session', { p_agent: agent(), p_plateforme: plateforme() })
          .then(function (r2) {
            var d2 = r2 && r2.data;
            if (!d2 || !d2.ok) { versLogin(MOTIFS[(d2 && d2.statut) || 'anonyme']); return Promise.reject('redirige'); }
            ecrire(K_SID, d2.session);
            return d2.profil;
          });
      }

      if (!d || !d.ok) {
        var raison = (d && d.raison) || 'anonyme';
        return client.auth.signOut().catch(function () {}).then(function () {
          versLogin(MOTIFS[raison] || 'Accès refusé.');
          return Promise.reject('redirige');
        });
      }
      return d.profil;
    })
    .then(function (profil) {
      memoriser(profil);
      appliquerNewsletterEnAttente();
      if (pageReserveeAdmin && profil.role !== 'admin') { refuserAcces(profil); return; }

      function terminer() {
        leverVoile();
        demarrerBadge(profil);
        battreRegulierement();
        mesurerLecture(profil);
        document.dispatchEvent(new CustomEvent('ecg:pret', { detail: profil }));
      }

      /* Cette page peut être concernée à trois niveaux à la fois :
         une ou plusieurs grandes rubriques imbriquées (motifs de
         RUBRIQUES_SITE, ex. une matière ET son année ET sa section),
         et/ou son propre chemin verrouillé individuellement (un
         chapitre ou une leçon précise, verrouillée depuis sa carte).
         Un administrateur passe toujours, mais voit un bandeau de
         rappel si l'une d'elles est fermée. */
      if (pageParticuliers) {
        /* mes-eleves.html : le propriétaire seulement ; le reste : ses élèves aussi. */
        var verif = (file === 'mes-eleves.html' || profil.role === 'admin') ? 'cp_est_admin' : 'cp_est_eleve';
        return client.rpc(verif).then(function (r) {
          if (r && r.data === true) terminer(); else introuvable();
        }, introuvable);
      }

      if (rubriquesActuelles.length || cheminActuel) {
        /* select('*') : marche avant comme après l'ajout de la
           colonne « premium » (supabase/premium.sql). */
        return client.from('rubriques_verrouillage').select('*')
          .then(function (r) {
            var etat = {}, prem = {}, lignes = {};
            (r && r.data || []).forEach(function (x) { etat[x.id] = !!x.verrouille; prem[x.id] = !!x.premium; lignes[x.id] = true; });

            /* Le chemin exact de la page est le cas le plus précis
               possible : une leçon verrouillée individuellement ne
               correspond à aucun motif de RUBRIQUES_SITE. */
            if (cheminActuel && etat[cheminActuel]) {
              var fin = { id: cheminActuel, niveau: 4, nom: null, groupe: null,
                          retour: cheminActuel.replace(/[^/]*$/, 'index.html') };
              if (profil.role !== 'admin') { refuserRubrique(fin); return; }
              terminer();
              bandeauRubriqueAdmin(fin);
              return;
            }

            var verrouillees = rubriquesActuelles.filter(function (rb) { return !!etat[rb.id]; });
            if (!verrouillees.length) {
              return appliquerRegleActu(prem, lignes, [cheminActuel]).then(function () {
                return verifierPremium(prem, profil, terminer);
              });
            }
            /* La plus précise d'abord (matière > année > section),
               pour un message le plus utile possible. */
            verrouillees.sort(function (a, b) { return b.niveau - a.niveau; });
            var laPlusPrecise = verrouillees[0];
            if (profil.role !== 'admin') { refuserRubrique(laPlusPrecise); return; }
            terminer();
            bandeauRubriqueAdmin(laPlusPrecise);
          })
          .catch(function () { terminer(); /* table absente ou réseau capricieux : on n'empêche pas l'accès */ });
      }

      terminer();
    })
    .catch(function (e) {
      if (e === 'redirige') return;
      /* Panne réseau ou CDN injoignable : on affiche quand même la
         page, avec un avertissement, plutôt qu'un écran noir figé.
         Une page réservée aux administrateurs reste fermée. */
      var p = profilLocal();
      if (pageReserveeAdmin && (!p || p.role !== 'admin')) { refuserAcces(p); return; }
      if (pageParticuliers) { introuvable(); return; }
      leverVoile();
      alerteReseau('Serveur de comptes injoignable — affichage hors ligne, certaines fonctions sont indisponibles.');
      if (p) demarrerBadge(p);
    });

  /* Visiteur sans compte sur une page ouverte : on la montre, sauf si
     elle (ou une rubrique qui la contient) est verrouillée ou Premium.
     Si la table des verrous est illisible, on laisse passer, comme
     pour un membre. */
  function visiteur() {
    if (pageParticuliers) { introuvable(); return Promise.reject('redirige'); }
    /* Plus de session : le profil gardé en mémoire est périmé (session
       expirée, déconnexion dans un autre onglet…). On l'efface, sinon le
       site croit le membre connecté : pas de bouton « Se connecter », et
       la page de connexion le renvoyait aussitôt à l'accueil. */
    if (profilLocal()) {
      memoriser(null); effacer(K_SID);
      var ancienBadge = document.getElementById('ecg-account-badge');
      if (ancienBadge) ancienBadge.parentNode.removeChild(ancienBadge);
    }
    document.dispatchEvent(new CustomEvent('ecg:visiteur'));
    return client.from('rubriques_verrouillage').select('*')
      .then(function (r) {
        var etat = {}, prem = {}, lignes = {};
        (r && r.data || []).forEach(function (x) { etat[x.id] = !!x.verrouille; prem[x.id] = !!x.premium; lignes[x.id] = true; });
        var ids = rubriquesActuelles.map(function (rb) { return rb.id; });
        if (cheminActuel) ids.push(cheminActuel);
        var ferme = ids.some(function (id) { return etat[id]; });
        if (ferme) { versLogin(); return; }
        return appliquerRegleActu(prem, lignes, [cheminActuel]).then(function () {
          var payant = ids.some(function (id) { return prem[id]; });
          if (payant) {
            Stats.evenement('mur_premium');
            Deblocages.ecranVisiteur();
            return;
          }
          leverVoile();
          mesurerLecture(null);
          Deblocages.inviter();
        });
      })
      .catch(function () { leverVoile(); })
      .then(function () { return Promise.reject('redirige'); });
  }

  /* Page non verrouillée : est-elle réservée aux abonnés ? Elle
     l'est si son propre chemin, ou l'une des rubriques qui la
     contiennent, est marqué « premium ». Un administrateur passe
     toujours (avec un bandeau de rappel). En cas de doute (réseau,
     base pas à jour), statutPremium() répond « non abonné » : on
     ne montre jamais un contenu payant par erreur. */
  function verifierPremium(prem, profil, terminer) {
    var rubPremium = null;
    if (cheminActuel && prem[cheminActuel]) {
      var ia = infoActu(cheminActuel);
      rubPremium = { id: cheminActuel, niveau: 4, nom: null, groupe: null,
                     retour: ia ? (ia.quotidien ? ia.dossier + 'index.html'
                                 : ia.code === 'cg' ? 'culture-generale.html' : 'actualites/' + ia.code + '/tous-' + ia.code + '.html')
                                : cheminActuel.replace(/[^/]*$/, 'index.html') };
    } else {
      var p = rubriquesActuelles.filter(function (rb) { return !!prem[rb.id]; });
      p.sort(function (a, b) { return b.niveau - a.niveau; });
      rubPremium = p[0] || null;
    }
    if (!rubPremium) { terminer(); return; }
    if (profil.role === 'admin') { terminer(); bandeauPremiumAdmin(rubPremium); return; }
    return statutPremium(true).then(function (st) {
      if (st.premium) { terminer(); return; }
      return Deblocages.etat().then(function (e) {
        if (e && cheminActuel && (e.pages || []).indexOf(cheminActuel) !== -1) { terminer(); return; }
        Deblocages.ecranMembre(rubPremium, e, terminer);
      }, function () { Deblocages.ecranMembre(rubPremium, null, terminer); });
    });
  }

  /* ══════════════════════════════════════════════════════════════
     Refus d'accès à une page réservée
     Le contenu reste masqué : on remplace l'affichage par un écran
     d'explication, sans jamais lever le voile.
     ══════════════════════════════════════════════════════════════ */
  /* Écran plein cadre générique : accès admin refusé, ou rubrique
     verrouillée, partagent la même présentation. */
  /* Les deux offres (OFFRES_PREMIUM) en petites tuiles, dans l'écran Premium. */
  function offresHtml() {
    var h = OFFRES_PREMIUM.map(function (o) {
      return '<div class="offre' + (o.etiquette ? ' best' : '') + '">' +
        (o.etiquette ? '<em>Le plus avantageux</em>' : '') +
        '<b>' + o.prix.toFixed(2).replace('.', ',').replace(',00', '') + ' € <small>' + o.unite + '</small></b>' +
        '<span>' + o.nom + '</span></div>';
    }).join('');
    return '<div class="offres">' + h + '</div>';
  }

  function ecranRefus(titre, texte, sousTexte, urlRetour, libelleBouton, secondaire, premium) {
    var css = document.createElement('style');
    css.id = 'ecg-refus-css';
    css.textContent =
      'html{visibility:hidden!important}' +
      '#ecg-refus,#ecg-refus *{visibility:visible!important}' +
      '#ecg-refus{position:fixed;inset:0;z-index:2147483647;background:#0d0d0f;display:flex;' +
      'align-items:center;justify-content:center;padding:24px;text-align:center;' +
      'font-family:"DM Sans",system-ui,sans-serif;color:#e8e6e0}' +
      '#ecg-refus .boite{max-width:400px}' +
      '#ecg-refus .cle{font-size:2rem;margin-bottom:18px;opacity:.75}' +
      '#ecg-refus h1{font-family:"Playfair Display",Georgia,serif;font-size:1.7rem;font-weight:700;margin:0 0 12px}' +
      '#ecg-refus p{color:#8a8880;font-size:.88rem;line-height:1.6;margin:0 0 8px}' +
      '#ecg-refus .qui{font-family:"DM Mono",monospace;font-size:.72rem;color:#4a4845;margin:14px 0 24px;word-break:break-all}' +
      '#ecg-refus button{background:#c8a96e;border:0;border-radius:9px;color:#12120f;' +
      'font:500 .88rem "DM Sans",system-ui,sans-serif;padding:11px 22px;cursor:pointer}' +
      '#ecg-refus button.second{background:none;border:1px solid #2a2a35;color:#8a8880;margin-left:10px}' +
      '#ecg-refus button.second:hover{border-color:#c8a96e;color:#c8a96e}' +
      /* Variante Premium : faux article flouté (décor, aucun vrai contenu)
         derrière une carte avec un bouton « Débloquer ». */
      '#ecg-refus.prem{padding:0;display:block;overflow:hidden}' +
      '#ecg-refus .fond{position:absolute;inset:0;filter:blur(7px);opacity:.55;pointer-events:none}' +
      '#ecg-refus .fond .bande{height:64px;background:#b5131f}' +
      '#ecg-refus .fond .page{max-width:900px;margin:0 auto;padding:40px 48px;display:flex;flex-direction:column;gap:18px}' +
      '#ecg-refus .fond i{display:block;height:14px;background:#a9a79f;border-radius:4px}' +
      '#ecg-refus .voile{position:absolute;inset:0;background:rgba(13,13,15,.6);display:flex;align-items:center;justify-content:center;padding:24px;overflow:auto}' +
      '#ecg-refus .carte-p{width:100%;max-width:520px;background:#16161a;border:1px solid #3a3a46;border-radius:24px;padding:44px 40px;' +
      'display:flex;flex-direction:column;align-items:center;text-align:center;gap:16px}' +
      '#ecg-refus .carte-p .cle{width:56px;height:56px;border-radius:50%;background:#c8a96e;color:#12120f;display:flex;align-items:center;justify-content:center;font-size:1.6rem;font-weight:700;margin:0;opacity:1}' +
      '#ecg-refus .carte-p .eyebrow{font-family:"DM Mono",monospace;font-size:.75rem;letter-spacing:.2em;text-transform:uppercase;color:#c8a96e}' +
      '#ecg-refus .carte-p h1{font-size:2.1rem;font-weight:900;line-height:1.12;margin:0}' +
      '#ecg-refus .carte-p p{color:#a9a79f;font-size:.95rem;font-weight:300;line-height:1.65;margin:0}' +
      '#ecg-refus .carte-p .actions{display:flex;flex-direction:column;gap:12px;width:100%;margin-top:10px}' +
      '#ecg-refus .carte-p button{width:100%;min-height:44px;border-radius:999px;padding:15px;font-size:1rem;margin:0}' +
      '#ecg-refus .carte-p button.second{background:none;border:1px solid #3a3a46;color:#e8e6e0}' +
      '#ecg-refus .carte-p .petit{font-size:.82rem;color:#8a8880}' +
      '#ecg-refus .carte-p .avantages{list-style:none;margin:6px 0 0;padding:0;display:grid;gap:8px;text-align:left;width:100%}' +
      '#ecg-refus .carte-p .avantages li{color:#a9a79f;font-size:.92rem;line-height:1.5;padding-left:26px;position:relative}' +
      '#ecg-refus .carte-p .avantages li::before{content:"\\2713";position:absolute;left:0;color:#c8a96e;font-weight:700}' +
      '#ecg-refus .carte-p .offres{display:flex;flex-wrap:wrap;gap:10px;width:100%}' +
      '#ecg-refus .carte-p .offre{flex:1 1 150px;border:1px solid #3a3a46;border-radius:14px;padding:14px 16px;text-align:left;position:relative}' +
      '#ecg-refus .carte-p .offre.best{border-color:#c8a96e}' +
      '#ecg-refus .carte-p .offre b{display:block;font-family:"Playfair Display",Georgia,serif;font-size:1.5rem;font-weight:700;color:#e8e6e0}' +
      '#ecg-refus .carte-p .offre b small{font:400 .8rem "DM Sans",system-ui,sans-serif;color:#a9a79f}' +
      '#ecg-refus .carte-p .offre span{font-size:.8rem;color:#8a8880}' +
      '#ecg-refus .carte-p .offre em{position:absolute;top:-10px;left:14px;background:#c8a96e;color:#12120f;font:700 .66rem "DM Sans",system-ui,sans-serif;font-style:normal;letter-spacing:.06em;text-transform:uppercase;padding:3px 10px;border-radius:999px}';
    (document.head || document.documentElement).appendChild(css);

    var poser = function () {
      if (document.getElementById('ecg-refus')) return;
      var d = document.createElement('div');
      d.id = 'ecg-refus';
      if (premium) {
        d.className = 'prem';
        d.setAttribute('role', 'dialog');
        d.setAttribute('aria-label', 'Contenu Premium');
        d.innerHTML =
          '<div class="fond" aria-hidden="true"><div class="bande"></div><div class="page">' +
          '<i style="height:36px;width:70%;background:#e8e6e0;border-radius:6px"></i>' +
          '<i style="height:300px;background:#2a2a35;border-radius:14px"></i>' +
          '<i></i><i style="width:92%"></i><i style="width:96%"></i><i style="width:60%"></i><i></i><i style="width:88%"></i>' +
          '</div></div>' +
          '<div class="voile"><div class="carte-p">' +
          '<div class="cle">✦</div>' +
          '<div class="eyebrow">Contenu Premium</div>' +
          '<h1>' + titre + '</h1>' +
          '<p>' + texte + '</p>' +
          '<ul class="avantages"><li>Tous les cours, colles et dossiers</li><li>Les actualités des quatre éditions</li><li>Résiliable à tout moment</li></ul>' +
          offresHtml() +
          '<div class="actions"><button type="button">' + libelleBouton + '</button>' +
          (secondaire ? '<button type="button" class="second">' + secondaire.libelle + '</button>' : '') +
          '</div>' +
          (sousTexte ? '<div class="petit">' + sousTexte + '</div>' : '') +
          '</div></div>';
        d.querySelector('button').addEventListener('click', function () { location.replace(urlRetour); });
        if (secondaire) {
          d.querySelector('button.second').addEventListener('click', function () { location.replace(secondaire.url); });
        }
        document.body.appendChild(d);
        return;
      }
      d.innerHTML =
        '<div class="boite">' +
        '<div class="cle">&#128274;</div>' +
        '<h1>' + titre + '</h1>' +
        '<p>' + texte + '</p>' +
        (sousTexte ? '<div class="qui">' + sousTexte + '</div>' : '') +
        '<button type="button">' + libelleBouton + '</button>' +
        (secondaire ? '<button type="button" class="second">' + secondaire.libelle + '</button>' : '') +
        '</div>';
      d.querySelector('button').addEventListener('click', function () { location.replace(urlRetour); });
      if (secondaire) {
        d.querySelector('button.second').addEventListener('click', function () { location.replace(secondaire.url); });
      }
      document.body.appendChild(d);
    };
    if (document.body) poser();
    else document.addEventListener('DOMContentLoaded', poser);
  }

  /* ══════════════════════════════════════════════════════════════
     3 contenus Premium au choix par mois (maquettes validées par le
     propriétaire, novembre 2026 ; supabase/deblocages.sql)
     • Visiteur sans compte qui ouvre un contenu gratuit : fenêtre « Crée
       ton compte gratuit et débloque 3 contenus Premium chaque mois »,
       juste après l'arrivée (une fois par visite, « Continuer sans
       compte » la cache 7 jours).
     • Visiteur sans compte sur un contenu Premium : écran « Crée ton
       compte et débloque » (plus de renvoi vers la page Tarifs).
     • Membre sans abonnement sur un contenu Premium : déblocages
       disponibles et bouton « Débloquer ce contenu » ; Premium payant
       pas encore ouvert (site en version bêta, formulaire de contact).
     • Membre sans abonnement, à chaque connexion ou au 1er du mois :
       encadré « N contenus Premium à débloquer ».
     Chaque compte reçoit 3 déblocages par mois, cumulés sans plafond ;
     un contenu débloqué reste ouvert pour toujours. Tout est compté par
     la base (mes_deblocages, debloquer), jamais dans le navigateur.
     ══════════════════════════════════════════════════════════════ */
  var Deblocages = (function () {
    var K_PLUS_TARD = 'ecg-invite-plus-tard';
    var K_VUE = 'ecg-invite-vue';
    var K_CARTE = 'ecg-deblocages-carte';
    var CONTACT_URL = BASE + 'contact.html';

    function esc(t) {
      return String(t == null ? '' : t).replace(/[&<>"']/g, function (c) {
        return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
      });
    }
    function estContenu(c) {
      c = String(c || '').toLowerCase();
      if (/^actualites\/[^/]+\/articles\/[^/]+\.html$/.test(c)) return true;
      if (/^culture-generale\/[^/]+\.html$/.test(c)) return true;
      if (/^humanite\/.+\.html$/.test(c)) return !/\/(art|cinema|litterature|musique|cours|cours-humanite|fiches-auteurs|index)\.html$/.test(c);
      if (/^(premiere|deuxieme)_annee\/.+\.html$/.test(c)) return !/(^|\/)index\.html$/.test(c) && c.indexOf('/flashcards/') === -1;
      return false;
    }
    function genre(c) {
      c = String(c || '').toLowerCase();
      if (/^actualites\//.test(c)) return 'Article en accès libre';
      if (/^culture-generale\//.test(c)) return 'Dossier en accès libre';
      if (/\/quotidien\/jour-/.test(c)) return 'Dernier texte en accès libre';
      if (/^humanite\//.test(c)) return 'Fiche en accès libre';
      return 'Chapitre en accès libre';
    }
    function titrePage() {
      var t = String(document.title || '').replace(/\s+[—|·–-]\s+ECG Prépa\s*$/i, '').replace(/^ECG Prépa\s+[—|·–-]\s+/i, '').trim();
      return t || 'Ce contenu';
    }
    function versInscription() { return LOGIN_URL + '?next=' + encodeURIComponent(location.pathname + location.search) + '#inscription'; }
    function versConnexion() { return LOGIN_URL + '?next=' + encodeURIComponent(location.pathname + location.search); }
    function retour() {
      var ia = cheminActuel && infoActu(cheminActuel);
      var r = ia ? (ia.quotidien ? ia.dossier + 'index.html' : ia.code === 'cg' ? 'culture-generale.html' : 'actualites/' + ia.code + '/tous-' + ia.code + '.html')
                 : String(cheminActuel || '').replace(/[^/]*$/, 'index.html');
      return BASE + (r || 'index.html');
    }
    /* « Retour » : la page d'où l'on vient (liste, index…) si elle est
       sur le site ; sinon la liste de la rubrique (actualités, culture
       générale, textes du jour) ou le premier index qui existe vraiment en
       remontant les dossiers (les chapitres sont parfois dans un
       sous-dossier, et certains dossiers ont des majuscules). */
    function allerRetour(ev) {
      if (ev) { ev.preventDefault(); ev.stopPropagation(); }
      try {
        var r = document.referrer ? new URL(document.referrer) : null;
        if (r && r.origin === location.origin && r.pathname !== location.pathname &&
            !/\/login(\.html)?$/.test(r.pathname) && history.length > 1) { history.back(); return; }
      } catch (e) { /* on calcule une adresse */ }
      if (cheminActuel && infoActu(cheminActuel)) { location.href = retour(); return; }
      var base = new URL(BASE || '/', location.href).pathname;
      var dossiers = location.pathname.replace(/[^/]*$/, '');
      var essais = [];
      while (dossiers.length > base.length && dossiers.indexOf(base) === 0) {
        essais.push(dossiers + 'index.html');
        dossiers = dossiers.replace(/[^/]*\/$/, '');
      }
      var c = String(cheminActuel || '');
      essais.push(location.origin + base + (/^humanite\//.test(c) ? 'humanite.html' : /_annee\//.test(c) ? 'cours-ecg.html' : 'index.html'));
      (function suivant(i) {
        if (i >= essais.length - 1) { location.href = essais[essais.length - 1]; return; }
        fetch(essais[i], { method: 'HEAD', cache: 'no-cache' })
          .then(function (x) { if (x.ok) location.href = essais[i]; else suivant(i + 1); },
                function () { suivant(i + 1); });
      })(0);
    }
    function nomMois(decalage) {
      var d = new Date(); d.setDate(1); d.setMonth(d.getMonth() + (decalage || 0));
      return d.toLocaleDateString('fr-FR', { month: 'long' });
    }
    function detail(e) {
      var n = e.disponibles || 0, r = e.reportes || 0;
      if (!r) return n === (e.mensuel || 3) ? 'les 3 de ' + nomMois(0) : 'il t’en reste ' + n + ' sur les 3 de ' + nomMois(0);
      return (n - r) + ' de ' + nomMois(0) + ' + ' + r + ' reporté' + (r > 1 ? 's' : '') + ' des mois précédents';
    }

    function etat() {
      return sb().then(function (c) { return c.rpc('mes_deblocages'); }).then(function (r) {
        if (!r || r.error) throw (r && r.error) || new Error('mes_deblocages');
        return r.data;
      });
    }
    function debloquer(page) {
      return sb().then(function (c) { return c.rpc('debloquer', { p_page: page }); }).then(function (r) {
        if (!r || r.error) throw (r && r.error) || new Error('debloquer');
        return r.data;
      });
    }

    /* Habillage commun (fenêtre, écrans, encadré). */
    function poserStyles() {
      if (document.getElementById('ecg-deb-css')) return;
      var s = document.createElement('style');
      s.id = 'ecg-deb-css';
      s.textContent =
        '.ecg-deb{font-family:"DM Sans",system-ui,sans-serif;color:#f1efe9;box-sizing:border-box}' +
        '.ecg-deb *{box-sizing:border-box}' +
        '.ecg-deb .k{font-family:"DM Mono",monospace;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#e2c48a;font-weight:500}' +
        '.ecg-deb .x{width:36px;height:36px;border-radius:50%;border:1px solid #33302a;background:none;color:#b9b6ad;font-size:15px;cursor:pointer;flex:none}' +
        '.ecg-deb .x:hover{color:#f1efe9;border-color:#6a6860}' +
        '.ecg-deb .b1{display:flex;align-items:center;justify-content:center;width:100%;min-height:50px;border-radius:999px;border:0;background:#e2c48a;color:#111113;font:600 16px/1.25 "DM Sans",system-ui,sans-serif;cursor:pointer;text-align:center;text-decoration:none;padding:10px 18px}' +
        '.ecg-deb .b1:hover{background:#ecd3a1}' +
        '.ecg-deb .b1[disabled]{opacity:.6;cursor:wait}' +
        '.ecg-deb .b2{display:flex;align-items:center;justify-content:center;width:100%;min-height:46px;border-radius:999px;border:1px solid #3a3a46;background:none;color:#e8e6e0;font:500 15px/1.25 "DM Sans",system-ui,sans-serif;cursor:pointer;text-align:center;text-decoration:none;padding:10px 16px}' +
        '.ecg-deb .b2:hover{border-color:#e2c48a;color:#e2c48a}' +
        '.ecg-deb .lien{color:#e2c48a;font-weight:600;text-decoration:none}' +
        '.ecg-deb .lien:hover{text-decoration:underline}' +
        '.ecg-deb .petit{font-size:13px;color:#b9b6ad}' +
        /* Fenêtre de fin de lecture (visiteur) */
        '#ecg-invite{position:fixed;inset:0;z-index:2147483600;background:rgba(10,10,11,.62);display:flex;align-items:center;justify-content:center;padding:24px;opacity:0;transition:opacity .25s}' +
        '#ecg-invite.on{opacity:1}' +
        '#ecg-invite .boite{position:relative;width:100%;max-width:560px;max-height:calc(100vh - 32px);overflow:auto;padding:32px;border-radius:22px;background:#111113;box-shadow:0 30px 90px rgba(0,0,0,.5);display:flex;flex-direction:column;gap:16px;text-align:left}' +
        '#ecg-invite .boite>.x{position:absolute;right:18px;top:18px}' +
        '#ecg-invite h2{margin:0;font-family:"Playfair Display",Georgia,serif;font-size:32px;font-weight:700;line-height:1.1;color:#f1efe9;padding-right:36px}' +
        '#ecg-invite p{margin:0;font-size:15px;color:#c9c6be;line-height:1.5}' +
        '#ecg-invite .tuiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}' +
        '#ecg-invite .tuile{padding:14px;border-radius:14px;background:#1c1b1e;display:flex;flex-direction:column;gap:6px}' +
        '#ecg-invite .tuile svg{color:#e2c48a}' +
        '#ecg-invite .tuile b{font-size:14px;font-weight:600;color:#f1efe9}' +
        '#ecg-invite .tuile span{font-size:13px;color:#b9b6ad}' +
        '#ecg-invite .bas{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}' +
        '#ecg-invite .bas button{background:none;border:0;padding:0;color:#b9b6ad;font:400 13px "DM Sans",system-ui,sans-serif;cursor:pointer}' +
        '#ecg-invite .bas button:hover{color:#f1efe9}' +
        '@media(max-width:640px){#ecg-invite{align-items:flex-end;padding:0}' +
          '#ecg-invite .boite{max-width:none;border-radius:20px 20px 0 0;padding:24px 18px 22px;border-top:2px solid #d8b878}' +
          '#ecg-invite h2{font-size:25px}#ecg-invite .tuiles{grid-template-columns:1fr}' +
          '#ecg-invite .tuile{flex-direction:row;align-items:center;gap:12px;padding:10px 12px}#ecg-invite .tuile span{display:none}}' +
        /* Encart de déblocage dans l'écran Premium (membre) */
        '#ecg-refus .voile{align-items:flex-start}#ecg-refus .carte-p{margin:auto}' +
        '#ecg-refus .carte-p .deb{width:100%;margin-top:4px;padding:18px;border-radius:16px;background:#1f1c16;border:1px solid #4a3f2a;display:flex;flex-direction:column;gap:12px;text-align:left}' +
        '#ecg-refus .carte-p .deb .n{display:flex;align-items:center;gap:16px}' +
        '#ecg-refus .carte-p .deb .n b{font-family:"Playfair Display",Georgia,serif;font-size:44px;line-height:1;color:#e2c48a;display:inline}' +
        '#ecg-refus .carte-p .deb .n strong{display:block;font-size:16px;font-weight:600;color:#f1efe9}' +
        '#ecg-refus .carte-p .deb .n span{font-size:13px;color:#a9a79f}' +
        '#ecg-refus .carte-p .deb p{margin:0;font-size:14px;color:#c9c6be;text-align:left}' +
        '#ecg-refus .carte-p .ou{width:100%;display:flex;align-items:center;gap:12px;color:#6a6860;font-size:13px}' +
        '#ecg-refus .carte-p .ou::before,#ecg-refus .carte-p .ou::after{content:"";flex:1;height:1px;background:#2a2a35}' +
        '#ecg-refus .carte-p .beta{width:100%;padding:14px 16px;border-radius:14px;border:1px dashed #3a3a46;font-size:14px;color:#c9c6be;line-height:1.55;text-align:left}' +
        '#ecg-refus .carte-p .beta b{color:#f1efe9}' +
        '#ecg-refus .carte-p ul.av{list-style:none;margin:4px 0 0;padding:0;display:grid;gap:8px;text-align:left;width:100%}' +
        '#ecg-refus .carte-p ul.av li{color:#a9a79f;font-size:14px;line-height:1.5;padding-left:24px;position:relative}' +
        '#ecg-refus .carte-p ul.av li::before{content:"\\2713";position:absolute;left:0;color:#c8a96e;font-weight:700}' +
        '#ecg-refus .carte-p .ecg-deb{width:100%;display:flex;flex-direction:column;gap:12px;align-items:center}' +
        /* Encadré de connexion (membre) */
        '#ecg-deb-carte{position:fixed;right:18px;top:76px;z-index:99998;width:380px;max-width:calc(100vw - 24px);padding:22px;border-radius:18px;background:#16161a;border:1px solid #4a3f2a;box-shadow:0 24px 60px rgba(0,0,0,.5);display:flex;flex-direction:column;gap:14px;opacity:0;transform:translateY(-6px);transition:opacity .25s,transform .25s}' +
        '#ecg-deb-carte.on{opacity:1;transform:none}' +
        '#ecg-deb-carte .h{display:flex;justify-content:space-between;align-items:flex-start;gap:12px}' +
        '#ecg-deb-carte .n{display:flex;align-items:center;gap:16px}' +
        '#ecg-deb-carte .n b{font-family:"Playfair Display",Georgia,serif;font-size:56px;line-height:1;color:#e2c48a}' +
        '#ecg-deb-carte h2{margin:0;font:600 18px/1.25 "DM Sans",system-ui,sans-serif;color:#f1efe9}' +
        '#ecg-deb-carte .n span{font-size:13px;color:#a9a79f}' +
        '#ecg-deb-carte p{margin:0;font-size:14px;color:#c9c6be;line-height:1.55}' +
        '#ecg-deb-carte .bt{display:flex;gap:8px}' +
        '#ecg-deb-carte .bt>*{flex:1;min-height:44px;font-size:14px;padding:8px 12px}' +
        '#ecg-deb-carte .liste{display:flex;flex-direction:column;gap:2px;max-height:220px;overflow:auto}' +
        '#ecg-deb-carte .liste a{display:block;padding:8px 0;border-top:1px solid #2a2a35;color:#e8e6e0;font-size:14px;text-decoration:none}' +
        '#ecg-deb-carte .liste a:hover{color:#e2c48a}' +
        '@media(max-width:640px){#ecg-deb-carte{top:auto;bottom:0;right:0;left:0;width:auto;max-width:none;border-radius:20px 20px 0 0;border-width:2px 0 0;border-color:#d8b878;padding:18px 16px 20px}' +
          '#ecg-deb-carte .n b{font-size:44px}}';
      (document.head || document.documentElement).appendChild(s);
    }

    var IC = {
      cle: 'M5 11h14v10H5zM8 11V7a4 4 0 0 1 7.5-2',
      cartes: 'M4 6h12v12H4zM8 3h12v12',
      lettre: 'M3 5h18v14H3zM3 6l9 7 9-7'
    };
    function svg(d) {
      return '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="' + d + '"/></svg>';
    }
    var AVANTAGES =
      '<li>Le contenu débloqué reste ouvert pour toi, et les déblocages non utilisés s’ajoutent au mois suivant</li>' +
      '<li>Tes flashcards et tes favoris sur tous tes appareils</li>' +
      '<li>Newsletters et Actualités : les éditions que tu choisis</li>';
    var BETA = '<div class="beta"><b>Premium n’est pas encore disponible :</b> le site est en version bêta. ' +
      'Pour avoir plus d’accès, écris-nous via le <a class="lien" href="' + CONTACT_URL + '">formulaire de contact</a>.</div>';

    /* ─── Visiteur sans compte : fenêtre dès l'ouverture d'un contenu gratuit ─── */
    function inviter() {
      if (!cheminActuel || !estContenu(cheminActuel)) return;
      try {
        if (sessionStorage.getItem(K_VUE)) return;
        var t = +localStorage.getItem(K_PLUS_TARD) || 0;
        if (t && Date.now() < t) return;
      } catch (e) { return; }
      setTimeout(ouvrir, 1200);
    }
    function ouvrir() {
      if (document.getElementById('ecg-invite') || document.getElementById('ecg-refus') || profilLocal()) return;
      try { sessionStorage.setItem(K_VUE, '1'); } catch (e) {}
      poserStyles();
      var d = document.createElement('div');
      d.id = 'ecg-invite';
      d.className = 'ecg-deb';
      d.innerHTML =
        '<section class="boite" role="dialog" aria-modal="true" aria-labelledby="ecg-invite-t">' +
          '<button type="button" class="x" data-fermer aria-label="Fermer">✕</button>' +
          '<span class="k">' + genre(cheminActuel) + '</span>' +
          '<h2 id="ecg-invite-t">Crée ton compte gratuit et débloque 3 contenus Premium chaque mois</h2>' +
          '<p>Les anciens articles, dossiers et textes de langue sont réservés aux abonnés. Avec un compte, tu en choisis 3 par mois, gratuitement : ils restent ouverts pour toi.</p>' +
          '<div class="tuiles">' +
            '<div class="tuile">' + svg(IC.cle) + '<b>3 contenus Premium</b><span>Au choix, chaque mois</span></div>' +
            '<div class="tuile">' + svg(IC.cartes) + '<b>Flashcards et favoris</b><span>Sur tous tes appareils</span></div>' +
            '<div class="tuile">' + svg(IC.lettre) + '<b>Newsletters et Actualités</b><span>Les éditions que tu choisis</span></div>' +
          '</div>' +
          '<a class="b1" href="' + esc(versInscription()) + '">Créer mon compte gratuit</a>' +
          '<div class="bas"><span class="petit">Déjà un compte ? <a class="lien" href="' + esc(versConnexion()) + '">Se connecter</a></span>' +
            '<button type="button" data-plus-tard>Continuer sans compte</button></div>' +
        '</section>';
      var avant = document.activeElement;
      function fermer(plusTard) {
        if (plusTard) { try { localStorage.setItem(K_PLUS_TARD, String(Date.now() + 7 * 86400000)); } catch (e) {} }
        document.removeEventListener('keydown', clavier);
        d.classList.remove('on');
        setTimeout(function () { if (d.parentNode) d.parentNode.removeChild(d); }, 250);
        if (avant && avant.focus) avant.focus();
      }
      function clavier(e) { if (e.key === 'Escape') fermer(true); }
      d.addEventListener('click', function (e) {
        if (e.target === d || e.target.closest('[data-fermer]') || e.target.closest('[data-plus-tard]')) fermer(true);
      });
      document.addEventListener('keydown', clavier);
      document.body.appendChild(d);
      requestAnimationFrame(function () { d.classList.add('on'); var b = d.querySelector('.b1'); if (b) b.focus(); });
    }

    /* ─── Écran Premium : visiteur sans compte ─── */
    function ecranVisiteur() {
      ecranRefus(esc(titrePage()),
        'Crée ton compte gratuit et débloque-le tout de suite : <b style="color:#e2c48a">3 contenus Premium au choix chaque mois</b>, sans payer.',
        '', versInscription(), 'Créer mon compte et débloquer', { libelle: 'Retour', url: retour() }, true);
      var poser = function () {
        var c = document.querySelector('#ecg-refus .carte-p'); if (!c) return setTimeout(poser, 50);
        poserStyles();
        var av = c.querySelector('.avantages'); if (av) { av.className = 'av'; av.innerHTML = AVANTAGES; }
        var of = c.querySelector('.offres'); if (of) of.parentNode.removeChild(of);
        var pt = c.querySelector('.petit'); if (pt) pt.parentNode.removeChild(pt);
        var r2 = c.querySelector('button.second');
        if (r2) { var r3 = r2.cloneNode(true); r2.parentNode.replaceChild(r3, r2); r3.addEventListener('click', allerRetour); }
        var q = document.createElement('div');
        q.className = 'petit';
        q.innerHTML = 'Déjà un compte ? <a href="' + esc(versConnexion()) + '" style="color:#c8a96e;font-weight:600;text-decoration:none">Se connecter</a>';
        c.appendChild(q);
      };
      poser();
    }

    /* ─── Écran Premium : membre sans abonnement ─── */
    function ecranMembre(rub, e, terminer) {
      Stats.evenement('mur_premium');
      ecranRefus(esc(titrePage()), '', '', retour(), 'Retour', null, true);
      var poser = function () {
        var c = document.querySelector('#ecg-refus .carte-p'); if (!c) return setTimeout(poser, 50);
        poserStyles();
        ['.avantages', '.offres', '.actions', '.petit'].forEach(function (sel) { var x = c.querySelector(sel); if (x) x.parentNode.removeChild(x); });
        var p0 = c.querySelector('p'); if (p0) p0.parentNode.removeChild(p0);
        var z = document.createElement('div');
        z.className = 'ecg-deb';
        var h = '';
        if (e && e.disponibles > 0) {
          h += '<div class="deb"><div class="n"><b>' + e.disponibles + '</b><div><strong>déblocage' + (e.disponibles > 1 ? 's' : '') + ' disponible' + (e.disponibles > 1 ? 's' : '') + '</strong>' +
            '<span>' + esc(detail(e)) + '</span></div></div>' +
            '<p>Le contenu débloqué reste ouvert pour toi. Tu en reçois 3 de plus le 1er de chaque mois.</p>' +
            '<button type="button" class="b1" data-debloquer>Débloquer ce contenu</button></div>';
        } else if (e) {
          h += '<div class="deb"><p><b style="color:#f1efe9">Tu as utilisé tous tes déblocages.</b> 3 nouveaux le 1er ' + esc(nomMois(1)) + '.</p></div>';
        }
        h += (e ? '<div class="ou">ou</div>' : '') + BETA +
          '<a class="b2" href="' + CONTACT_URL + '">Écrire via le formulaire de contact</a>' +
          '<a class="petit lien" data-retour style="font-weight:400;color:#8a8880" href="' + esc(retour()) + '">← Retour</a>';
        z.innerHTML = h;
        c.appendChild(z);
        z.querySelector('[data-retour]').addEventListener('click', allerRetour);
        var b = z.querySelector('[data-debloquer]');
        if (b) b.addEventListener('click', function () {
          b.disabled = true; b.textContent = 'Déblocage…';
          debloquer(cheminActuel).then(function (r) {
            if (r && r.ok) {
              var f = document.getElementById('ecg-refus'), s = document.getElementById('ecg-refus-css');
              if (f) f.parentNode.removeChild(f);
              if (s) s.parentNode.removeChild(s);
              terminer();
              return;
            }
            b.textContent = r && r.raison === 'epuise' ? 'Plus de déblocage disponible ce mois-ci' : 'Déblocage impossible, réessaie';
          }).catch(function () { b.disabled = false; b.textContent = 'Déblocage impossible, réessaie'; });
        });
      };
      if (document.body) poser(); else document.addEventListener('DOMContentLoaded', poser);
    }

    /* ─── Encadré de connexion (membre sans abonnement) ─── */
    function carteConnexion(forcer) {
      if (document.getElementById('ecg-refus') || document.getElementById('ecg-deb-carte')) return;
      var cle = (lire(K_SID) || 'session') + '|' + new Date().toISOString().slice(0, 7);
      if (!forcer && lire(K_CARTE) === cle) return;
      statutPremium().then(function (st) {
        if (st && st.premium) return;
        return etat().then(function (e) {
          if (!e || !(e.disponibles > 0) || document.getElementById('ecg-refus') || document.getElementById('ecg-refus-css')) return;
          ecrire(K_CARTE, cle);
          poserStyles();
          var n = e.disponibles;
          var d = document.createElement('aside');
          d.id = 'ecg-deb-carte';
          d.className = 'ecg-deb';
          d.setAttribute('aria-labelledby', 'ecg-deb-t');
          d.innerHTML =
            '<div class="h"><span class="k">' + esc(nomMois(0).charAt(0).toUpperCase() + nomMois(0).slice(1)) + ' · ton compte</span>' +
              '<button type="button" class="x" data-fermer aria-label="Fermer">✕</button></div>' +
            '<div class="n"><b>' + n + '</b><div><h2 id="ecg-deb-t">contenu' + (n > 1 ? 's' : '') + ' Premium à débloquer</h2><span>' + esc(detail(e)) + '</span></div></div>' +
            '<p>Chaque mois, ton compte en reçoit 3. Ceux que tu n’utilises pas s’ajoutent au mois suivant, et un contenu débloqué reste ouvert pour toi.</p>' +
            '<div class="bt"><button type="button" class="b1" data-fermer>J’ai compris</button>' +
              ((e.pages || []).length ? '<button type="button" class="b2" data-liste aria-expanded="false">Mes contenus débloqués</button>' : '') + '</div>' +
            '<div class="liste" hidden></div>';
          function fermer() {
            d.classList.remove('on');
            setTimeout(function () { if (d.parentNode) d.parentNode.removeChild(d); }, 250);
          }
          d.addEventListener('click', function (ev) {
            if (ev.target.closest('[data-fermer]')) return fermer();
            var l = ev.target.closest('[data-liste]');
            if (!l) return;
            var z = d.querySelector('.liste');
            z.hidden = !z.hidden;
            l.setAttribute('aria-expanded', z.hidden ? 'false' : 'true');
            if (z.hidden || z.dataset.pret) return;
            z.dataset.pret = '1';
            fetch(BASE + 'recherche-index.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).catch(function () { return {}; }).then(function (j) {
              var t = {}, o = {};
              (j.pages || []).forEach(function (x) { var k = String(x[0] || '').toLowerCase(); t[k] = x[1]; o[k] = x[0]; });
              z.innerHTML = e.pages.map(function (p) {
                return '<a href="' + esc(BASE + (o[p] || p)) + '">' + esc(t[p] || p.split('/').pop().replace(/\.html$/, '').replace(/-/g, ' ')) + '</a>';
              }).join('');
            });
          });
          document.body.appendChild(d);
          requestAnimationFrame(function () { d.classList.add('on'); });
        });
      }).catch(function () { /* table absente ou réseau : pas d'encadré */ });
    }

    return { etat: etat, debloquer: debloquer, detail: detail, inviter: inviter, ecranVisiteur: ecranVisiteur, ecranMembre: ecranMembre, carteConnexion: carteConnexion };
  })();
  /* Lu par abonnement.html (nombre de déblocages, contenus débloqués). */
  Auth.deblocages = { etat: Deblocages.etat, detail: Deblocages.detail };


  function refuserAcces(profil) {
    ecranRefus('Accès réservé', 'Cette page est réservée aux administrateurs du site.',
      (profil && profil.email) || 'session non identifiée', ACCUEIL_URL, 'Retour à l\'accueil');
  }

  /* Rubrique verrouillée par un administrateur : le membre est
     arrêté ici, sans jamais voir le contenu. « rub.nom » est absent
     quand c'est une page précise (chapitre, leçon…) qui a été
     verrouillée individuellement depuis sa carte, plutôt qu'une des
     16 grandes rubriques : le message reste alors générique. */
  function refuserRubrique(rub) {
    var urlRetour = BASE + rub.retour;
    if (!rub.nom) {
      ecranRefus('Contenu verrouillé', 'Ce contenu n\'est pas encore disponible.',
        'Un administrateur peut le déverrouiller depuis cette carte.', urlRetour, 'Retour');
      return;
    }
    var suffixe = rub.niveau === 3 ? ' (' + rub.groupe + ')' : '';
    ecranRefus('Rubrique verrouillée',
      'La rubrique « ' + rub.nom + suffixe + ' » n\'est pas encore disponible.',
      'Un administrateur peut la déverrouiller depuis l\'espace admin.', urlRetour, 'Retour');
  }

  /* Contenu réservé aux abonnés : même écran, mais le bouton
     principal mène à l'offre plutôt qu'en arrière. */
  function refuserPremium(rub) {
    Stats.evenement('mur_premium');
    var prix = (OFFRES_PREMIUM[0] && OFFRES_PREMIUM[0].prix || 1.99).toFixed(2).replace('.', ',') + ' €';
    var actu = !rub.nom && infoActu(cheminActuel);
    var quot = actu && actu.quotidien;
    var titre = rub.nom
      ? 'La rubrique « ' + rub.nom + (rub.niveau === 3 ? ' (' + rub.groupe + ')' : '') + ' » est réservée aux abonnés'
      : quot ? 'Ce texte est réservé aux abonnés'
      : (actu ? 'Cet article est réservé aux abonnés' : 'Ce contenu est réservé aux abonnés');
    var texte = quot
      ? 'Seul le dernier texte est gratuit. Avec Premium, tu retrouves tous les textes précédents, à partir de ' + prix + ' par mois.'
      : actu
      ? 'Seul l\u2019article le plus récent est gratuit. Avec Premium, tu lis tous les autres, à partir de ' + prix + ' par mois.'
      : 'Avec Premium, tu accèdes à tous les contenus réservés, à partir de ' + prix + ' par mois.';
    ecranRefus(titre, texte,
      'Déjà abonné·e ? Recharge la page dans un instant.',
      TARIFS_URL + '?depuis=' + encodeURIComponent(location.pathname), 'Débloquer avec Premium',
      { libelle: quot ? 'Retour aux textes' : actu ? 'Retour aux articles' : 'Retour',
        url: BASE + rub.retour }, true);
  }

  /* Croix pour fermer le bandeau admin ; il reste fermé sur cette
     page jusqu'à la fin de la session du navigateur. */
  var K_BANDEAU_FERME = 'ecg-bandeau-admin-ferme:';
  function bandeauAdminFerme() {
    try { return sessionStorage.getItem(K_BANDEAU_FERME + location.pathname) === '1'; } catch (e) { return false; }
  }
  function croixBandeauAdmin(d) {
    var b = document.createElement('button');
    b.type = 'button';
    b.textContent = '\u00d7';
    b.title = 'Masquer ce bandeau';
    b.setAttribute('aria-label', 'Masquer ce bandeau');
    b.style.cssText = 'position:absolute;top:50%;right:10px;transform:translateY(-50%);width:28px;height:28px;' +
      'border:0;border-radius:50%;background:transparent;color:#c8a96e;font:400 20px/28px system-ui,sans-serif;cursor:pointer;padding:0';
    b.onmouseover = function () { b.style.background = 'rgba(200,169,110,.15)'; };
    b.onmouseout = function () { b.style.background = 'transparent'; };
    b.onclick = function () {
      try { sessionStorage.setItem(K_BANDEAU_FERME + location.pathname, '1'); } catch (e) {}
      if (d.parentNode) d.parentNode.removeChild(d);
    };
    d.appendChild(b);
  }

  function bandeauPremiumAdmin(rub) {
    if (document.getElementById('ecg-verrou-admin') || bandeauAdminFerme()) return;
    var quoi = rub.nom ? ('« ' + rub.nom + (rub.niveau === 3 ? ' (' + rub.groupe + ')' : '') + ' »') : 'Cette page';
    var poser = function () {
      var d = document.createElement('div');
      d.id = 'ecg-verrou-admin';
      d.textContent = '✦ ' + quoi + ' est réservée aux abonnés Premium — visible parce que tu es administrateur.';
      d.style.cssText = 'position:fixed;top:0;left:0;right:0;z-index:2147483646;background:#2a2416;color:#c8a96e;' +
        'font:500 .8rem/1.5 "DM Sans",system-ui,sans-serif;padding:10px 44px;text-align:center';
      croixBandeauAdmin(d);
      document.body.appendChild(d);
    };
    if (document.body) poser();
    else document.addEventListener('DOMContentLoaded', poser);
  }

  /* Bandeau discret pour un administrateur qui consulte une
     rubrique verrouillée : lui seul continue d'y avoir accès, mais
     autant qu'il n'oublie pas qu'elle est fermée aux membres. */
  function bandeauRubriqueAdmin(rub) {
    if (document.getElementById('ecg-verrou-admin') || bandeauAdminFerme()) return;
    var quoi = rub.nom ? ('« ' + rub.nom + (rub.niveau === 3 ? ' (' + rub.groupe + ')' : '') + ' »') : 'Cette page';
    var poser = function () {
      var d = document.createElement('div');
      d.id = 'ecg-verrou-admin';
      d.textContent = '🔒 ' + quoi + ' est verrouillée pour les membres — visible uniquement parce que tu es administrateur.';
      d.style.cssText = 'position:fixed;top:0;left:0;right:0;z-index:2147483646;background:#2a2416;color:#c8a96e;' +
        'font:500 .8rem/1.5 "DM Sans",system-ui,sans-serif;padding:10px 44px;text-align:center';
      /* Bouton « Déverrouiller » : rouvre la rubrique (ou la page) pour
         tout le monde, sans toucher à son réglage Premium. Utile pour les
         rubriques qui n'ont pas de carte où poser le cadenas (ex.
         « Langues (2e année) », dont la ligne de cours-ecg.html n'est
         pas une carte verrouillable). */
      var ouvrir = document.createElement('button');
      ouvrir.type = 'button';
      ouvrir.textContent = 'Déverrouiller';
      ouvrir.style.cssText = 'margin-left:12px;padding:3px 12px;border:1px solid #c8a96e;border-radius:999px;background:transparent;' +
        'color:#c8a96e;font:600 .75rem/1.4 "DM Sans",system-ui,sans-serif;cursor:pointer';
      ouvrir.onclick = function () {
        ouvrir.disabled = true;
        ouvrir.textContent = 'Déverrouillage…';
        Auth.admin.verrouillerRubrique(rub.id, false).then(function () {
          d.textContent = '🔓 ' + quoi + ' est déverrouillée pour tout le monde.';
          setTimeout(function () { if (d.parentNode) d.parentNode.removeChild(d); }, 3000);
        }).catch(function (e) {
          ouvrir.disabled = false;
          ouvrir.textContent = 'Échec : ' + ((e && e.message) || 'réessayer');
        });
      };
      d.appendChild(ouvrir);
      croixBandeauAdmin(d);
      document.body.appendChild(d);
    };
    if (document.body) poser();
    else document.addEventListener('DOMContentLoaded', poser);
  }

  function battreRegulierement() {
    setInterval(function () {
      if (document.hidden) return;
      client.rpc('battement', { p_session: lire(K_SID) || null }).then(function (r) {
        var d = r && r.data;
        if (!d) return;
        if (!d.ok) {
          var raison = d.raison || 'anonyme';
          client.auth.signOut().catch(function () {}).then(function () {
            versLogin(MOTIFS[raison] || 'Ton accès a été retiré.');
          });
        } else {
          memoriser(d.profil);
        }
      }).catch(function () {});
    }, 45000);
  }

  /* ══════════════════════════════════════════════════════════════
     Badge utilisateur
     ══════════════════════════════════════════════════════════════ */
  function initiales(p) {
    return ((p.prenom || p.email || '?').charAt(0) + (p.nom || '').charAt(0)).toUpperCase();
  }

  /* Le membre a coché des rubriques au moment de s'inscrire : on les
     enregistre dès qu'une session est réellement ouverte. */
  function appliquerNewsletterEnAttente() {
    var brut = lire(K_NL_ATTENTE);
    if (!brut) return;
    var liste;
    try { liste = JSON.parse(brut); } catch (e) { effacer(K_NL_ATTENTE); return; }
    effacer(K_NL_ATTENTE);
    if (!liste || !liste.length) return;
    Auth.newsletter.definir(liste).catch(function () {
      /* Table absente ou réseau capricieux : sans importance,
         le membre pourra choisir depuis « Ma newsletter ». */
    });
  }

  /* Espace de cours particuliers dans le menu du compte : « Mes cours de
     maths » pour un élève (cp_est_eleve), « Mes élèves » pour le seul
     propriétaire du site (cp_est_admin), jamais pour les autres membres ni
     les autres administrateurs. Vérifié une fois par visite, gardé en
     mémoire pour les pages suivantes. */
  function menuParticuliers(wrap, s, admin) {
    var cle = 'ecg_cp' + (admin ? '_admin:' : ':') + (s.email || s.id);
    function poser(oui) {
      var b = wrap.querySelector('#ecg-cp');
      if (oui && !b) {
        var t = document.createElement('div');
        t.innerHTML = item('ecg-cp', 'maths', admin ? 'Mes élèves' : 'Mes cours de maths', admin ? '' : 'Cours particuliers');
        b = t.firstChild;
        b.addEventListener('click', function () { location.href = BASE + (admin ? 'mes-eleves.html' : 'cours-particuliers.html'); });
        var ref = admin ? wrap.querySelector('#ecg-admin') : wrap.querySelector('#ecg-langues');
        ref.parentNode.insertBefore(b, ref.nextSibling);
      } else if (!oui && b) b.parentNode.removeChild(b);
    }
    poser(lire(cle) === '1');
    var vu = null;
    try { vu = sessionStorage.getItem(cle); } catch (e) {}
    if (vu) return;
    sb().then(function (c) { return c.rpc(admin ? 'cp_est_admin' : 'cp_est_eleve'); }).then(function (r) {
      if (!r || r.error) return;
      var oui = r.data === true;
      ecrire(cle, oui ? '1' : '0');
      try { sessionStorage.setItem(cle, '1'); } catch (e) {}
      poser(oui);
    }).catch(function () {});
  }

  function demarrerBadge(profil) {
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', function () { monterBadge(profil); });
    } else monterBadge(profil);
  }

  /* Menu du compte (maquette validée, décembre 2026) : icône, libellé, ligne d'aide, pastille. */
  var ICONES_MENU = {
    exe: '<path d="M12 6c-2-1.6-4.6-2-8-2v14c3.4 0 6 .4 8 2 2-1.6 4.6-2 8-2V4c-3.4 0-6 .4-8 2z"/><path d="M12 6v14"/>',
    suj: '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
    fc: '<rect x="3" y="6" width="14" height="14" rx="2"/><path d="M7 3h12a2 2 0 0 1 2 2v12"/>',
    fav: '<path d="M12 3l2.6 5.4 5.9.9-4.3 4.1 1 5.9L12 16.5l-5.2 2.8 1-5.9L3.5 9.3l5.9-.9z"/>',
    lan: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
    maths: '<path d="M4 6h16M4 12h10M4 18h7"/><circle cx="18" cy="16" r="3"/>',
    nl: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    ab: '<path d="M6 3h12l3 5-9 13L3 8z"/><path d="M3 8h18"/>',
    pr: '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    ct: '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
    adm: '<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/>',
    idee: '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0 0 12 3z"/>',
    out: '<path d="M15 4h4a1 1 0 0 1 1 1v14a1 1 0 0 1-1 1h-4M10 17l5-5-5-5M15 12H3"/>'
  };
  function item(id, ic, texte, aide, apres, cls) {
    return '<button type="button" class="it' + (cls ? ' ' + cls : '') + '" id="' + id + '" role="menuitem">' +
      '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + ICONES_MENU[ic] + '</svg>' +
      '<span class="tx">' + texte + (aide ? '<small>' + aide + '</small>' : '') + '</span>' + (apres || '') + '</button>';
  }
  function mesLangues() {
    var NOMS = { anglais: 'Anglais', espagnol: 'Espagnol', allemand: 'Allemand' }, l = null;
    try {
      var u = Auth.current && Auth.current(), d = u && JSON.parse(localStorage.getItem('ecg-flashcards:v1:' + u.email) || 'null');
      if (d && d.prefs && Array.isArray(d.prefs.langues)) l = d.prefs.langues;
    } catch (e) {}
    if (!l) try { l = JSON.parse(localStorage.getItem('ecg-mes-langues') || 'null'); } catch (e) {}
    l = Array.isArray(l) ? l.filter(function (x) { return NOMS[x]; }).map(function (x) { return NOMS[x]; }) : [];
    if (!l.length) return 'Choisir mes langues';
    return l.length === 1 ? l[0] : l.slice(0, -1).join(', ') + ' et ' + l[l.length - 1].toLowerCase();
  }

  function monterBadge(s) {
    if (!s || document.getElementById('ecg-account-badge')) return;
    var admin = s.role === 'admin';

    var css = document.createElement('style');
    css.textContent =
      '#ecg-account-badge{position:fixed;top:14px;right:18px;z-index:99999;font-family:"DM Sans",system-ui,sans-serif}' +
      '#ecg-account-badge.in-nav{position:relative;top:auto;right:auto;margin-left:18px;flex:0 0 auto}' +
      '#ecg-account-badge{display:flex;align-items:center;gap:8px}' +
      '#ecg-loupe{width:38px;height:38px;border-radius:50%;border:1px solid #2a2a35;background:rgba(22,22,26,.92);' +
      'backdrop-filter:blur(10px);color:#c8a96e;display:flex;align-items:center;justify-content:center;cursor:pointer;padding:0;' +
      'transition:transform .2s,border-color .2s,box-shadow .2s}' +
      '#ecg-loupe:hover{transform:scale(1.06);border-color:#c8a96e;box-shadow:0 6px 22px rgba(0,0,0,.45)}' +
      '#ecg-loupe:focus-visible{outline:2px solid #c8a96e;outline-offset:3px}' +
      '#ecg-account-badge *{box-sizing:border-box}' +
      '#ecg-avatar{width:38px;height:38px;border-radius:50%;border:1px solid rgba(200,169,110,.45);' +
      'background:rgba(22,22,26,.92);backdrop-filter:blur(10px);color:#c8a96e;font-size:.78rem;font-weight:600;' +
      'letter-spacing:.04em;display:flex;align-items:center;justify-content:center;cursor:pointer;' +
      'transition:transform .2s,border-color .2s,box-shadow .2s;padding:0;position:relative}' +
      '#ecg-avatar:hover{transform:scale(1.06);border-color:#c8a96e;box-shadow:0 6px 22px rgba(0,0,0,.45)}' +
      '#ecg-avatar:focus-visible{outline:2px solid #c8a96e;outline-offset:3px}' +
      '#ecg-avatar.deb::after{content:"";position:absolute;top:-1px;right:-1px;width:9px;height:9px;border-radius:50%;background:#e2b866;border:2px solid #16161a}' +
      '#ecg-avatar.admin::after{content:"";position:absolute;top:-1px;right:-1px;width:9px;height:9px;' +
      'border-radius:50%;background:#9ecba0;border:2px solid #16161a}' +
      '#ecg-menu{position:absolute;top:48px;right:0;width:340px;max-width:calc(100vw - 20px);max-height:calc(100vh - 80px);overflow-y:auto;background:#141416;' +
      'border:1px solid #2a2a2f;border-radius:18px;padding:10px;box-shadow:0 24px 60px rgba(0,0,0,.6);' +
      'opacity:0;visibility:hidden;transform:translateY(-6px);transition:opacity .18s,transform .18s,visibility .18s}' +
      '#ecg-menu.open{opacity:1;visibility:visible;transform:translateY(0)}' +
      '#ecg-menu .ecg-who{display:flex;align-items:center;gap:12px;padding:10px 12px 10px}' +
      '#ecg-menu .ecg-who .av{flex:0 0 44px;width:44px;height:44px;border-radius:50%;background:#e2b866;color:#16130b;font-weight:700;font-size:.9rem;display:flex;align-items:center;justify-content:center}' +
      '#ecg-menu .ecg-who.admin .av{background:#c97c9e}' +
      '#ecg-menu .ecg-who b{display:block;color:#ecebe6;font-size:.95rem;font-weight:600}' +
      '#ecg-menu .ecg-who .st{display:block;color:#8b8a84;font-size:.8rem;margin-top:1px}' +
      '#ecg-menu .ecg-who .st.prem{color:#e2b866}' +
      '#ecg-menu .ecg-deb{display:none;align-items:center;gap:12px;width:100%;margin:4px 0 6px;padding:12px 14px;border-radius:12px;text-align:left;cursor:pointer;' +
      'background:rgba(226,184,102,.1);border:1px solid rgba(226,184,102,.35);color:#ecebe6;font-family:inherit}' +
      '#ecg-menu .ecg-deb.on{display:flex}' +
      '#ecg-menu .ecg-deb:hover{background:rgba(226,184,102,.16)}' +
      '#ecg-menu .ecg-deb > b{font-family:Fraunces,Georgia,serif;font-size:1.65rem;color:#e2b866;line-height:1;font-weight:600}' +
      '#ecg-menu .ecg-deb span{font-size:.84rem;line-height:1.35}#ecg-menu .ecg-deb span b{display:block;font-weight:600}#ecg-menu .ecg-deb span i{font-style:normal;color:#a9a8a1}' +
      '#ecg-menu .titre{padding:12px 12px 4px;font-family:"IBM Plex Mono","DM Mono",monospace;font-size:.66rem;letter-spacing:.12em;text-transform:uppercase;color:#6f6e68}' +
      '#ecg-menu .titre.admin{color:#c97c9e}' +
      '#ecg-menu button.it{display:flex;align-items:center;gap:12px;width:100%;text-align:left;background:none;border:0;color:#ecebe6;' +
      'font-family:inherit;font-size:.9rem;font-weight:500;padding:9px 12px;min-height:44px;border-radius:10px;cursor:pointer;transition:background .15s}' +
      '#ecg-menu button.it:hover{background:#1e1e23}' +
      '#ecg-menu button.it svg{flex:0 0 18px;stroke:#a9a8a1}' +
      '#ecg-menu button.it .tx{flex:1;min-width:0}' +
      '#ecg-menu button.it small{display:block;font-size:.75rem;color:#8b8a84;font-weight:400;margin-top:1px}' +
      '#ecg-menu button.it.danger{color:#e8877c}#ecg-menu button.it.danger svg{stroke:#e8877c}' +
      '#ecg-menu .sep{height:1px;background:#25252a;margin:8px 4px}' +
      '#ecg-fav-count,#ecg-fc-count,#ecg-menu .pas{display:none;flex:0 0 auto;font-size:.72rem;font-weight:600;padding:2px 9px;border-radius:999px;background:#2a2924;color:#cfcdc6}' +
      '#ecg-fc-count{background:#e2b866;color:#16130b}' +
      '@media (max-width:640px){#ecg-account-badge{top:10px;right:10px;gap:6px}#ecg-avatar,#ecg-loupe{width:34px;height:34px;font-size:.72rem}}' +
      '@media (prefers-reduced-motion:reduce){#ecg-avatar,#ecg-loupe,#ecg-menu{transition:none}}';
    document.head.appendChild(css);

    var wrap = document.createElement('div');
    wrap.id = 'ecg-account-badge';
    wrap.innerHTML =
      '<button type="button" id="ecg-loupe" aria-label="Rechercher dans le site" title="Rechercher (Ctrl+K)">' +
      '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></button>' +
      '<button id="ecg-avatar" class="' + (admin ? 'admin' : '') + '" aria-haspopup="true" aria-expanded="false" title="Mon compte">' + initiales(s) + '</button>' +
      '<div id="ecg-menu" role="menu">' +
      '<div class="ecg-who' + (admin ? ' admin' : '') + '"><span class="av">' + initiales(s) + '</span><span><b></b><span class="st">' + (admin ? 'Administrateur' : 'Compte gratuit') + '</span></span></div>' +
      (admin ? '' : '<button type="button" class="ecg-deb" id="ecg-deb" role="menuitem"><b></b><span><b></b><i></i></span></button>') +
      '<div class="titre">Mes révisions</div>' +
      item('ecg-flashcards', 'fc', 'Mes flashcards', '', '<span id="ecg-fc-count" title="Cartes à réviser aujourd\'hui"></span>') +
      item('ecg-mon-sujet', 'suj', 'Mon sujet', 'De quoi remplir ta dissertation') +
      item('ecg-mon-exemplier', 'exe', 'Mon exemplier', 'Tes exemples, rangés par thème') +
      item('ecg-favoris', 'fav', 'Mes favoris', '', '<span id="ecg-fav-count"></span>') +
      item('ecg-langues', 'lan', 'Mes langues', mesLangues()) +
      (admin ? '<div class="titre admin">Administration</div>' +
        item('ecg-admin', 'adm', 'Espace administrateur') +
        item('ecg-idees', 'idee', 'Idées pour le site') +
        item('ecg-mes-nl', 'nl', 'Mes newsletters') +
        item('ecg-mes-themes', 'nl', 'Mes thèmes') +
        item('ecg-mes-defis', 'idee', 'Mes défis') : '') +
      '<div class="titre">Mon compte</div>' +
      item('ecg-profil-eleve', 'pr', 'Mon profil d’élève', 'Année, parcours, langues') +
      item('ecg-newsletter', 'nl', 'Ma newsletter') +
      item('ecg-abonnement', 'ab', 'Mon abonnement', admin ? '' : 'Gratuit · Premium bientôt') +
      item('ecg-contact', 'ct', 'Contact') +
      '<div class="sep"></div>' +
      item('ecg-logout', 'out', 'Se déconnecter', '', '', 'danger') +
      '</div>';

    var navRight = document.querySelector('nav .nav-right');
    var nav = document.querySelector('nav');
    if (navRight) {
      wrap.classList.add('in-nav');
      navRight.appendChild(wrap);
    } else if (nav && getComputedStyle(nav).display.indexOf('flex') === 0) {
      wrap.classList.add('in-nav');
      nav.appendChild(wrap);
    } else {
      document.body.appendChild(wrap);
    }

    wrap.querySelector('.ecg-who b').textContent = ((s.prenom || '') + ' ' + (s.nom || '')).trim() || s.email;
    wrap.querySelector('.ecg-who').title = s.email;

    var btn = wrap.querySelector('#ecg-avatar');
    var menu = wrap.querySelector('#ecg-menu');
    function basculer(ouvert) {
      menu.classList.toggle('open', ouvert);
      btn.setAttribute('aria-expanded', ouvert ? 'true' : 'false');
    }
    btn.addEventListener('click', function (e) { e.stopPropagation(); basculer(!menu.classList.contains('open')); });
    document.addEventListener('click', function () { basculer(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') basculer(false); });
    menu.addEventListener('click', function (e) { e.stopPropagation(); });

    wrap.querySelector('#ecg-loupe').addEventListener('click', function (e) {
      e.stopPropagation();
      basculer(false);
      if (window.ECGRecherche) window.ECGRecherche.ouvrir();
    });
    wrap.querySelector('#ecg-langues').addEventListener('click', function () { location.href = BASE + 'premiere_annee/langues/index.html'; });
    wrap.querySelector('#ecg-mon-sujet').addEventListener('click', function () { location.href = BASE + 'mon-sujet.html'; });
    wrap.querySelector('#ecg-mon-exemplier').addEventListener('click', function () { location.href = BASE + 'mon-exemplier.html'; });
    wrap.querySelector('#ecg-favoris').addEventListener('click', function () { location.href = BASE + 'favoris.html'; });
    wrap.querySelector('#ecg-flashcards').addEventListener('click', function () { location.href = BASE + 'flashcards/index.html'; });
    wrap.querySelector('#ecg-profil-eleve').addEventListener('click', function () { basculer(false); Auth.questionnaire('ouvrir'); });
    wrap.querySelector('#ecg-newsletter').addEventListener('click', function () { location.href = BASE + 'newsletter.html'; });
    wrap.querySelector('#ecg-abonnement').addEventListener('click', function () { location.href = BASE + 'abonnement.html'; });

    /* Pastille « Premium » sous le nom, d'après le dernier statut
       connu, puis confirmée par la base. */
    function pastillePremium(st) {
      var p = !!(st && st.premium), stEl = wrap.querySelector('.ecg-who .st'), ab = wrap.querySelector('#ecg-abonnement small');
      if (!admin) { stEl.textContent = p ? '✦ Premium' : 'Compte gratuit'; stEl.classList.toggle('prem', p); }
      if (ab) ab.textContent = p ? 'Premium' : 'Gratuit · Premium bientôt';
      if (p) { var dbt = wrap.querySelector('#ecg-deb'); if (dbt) dbt.classList.remove('on'); }
    }
    pastillePremium(premiumLocal());
    statutPremium().then(function (st) {
      pastillePremium(st);
      var dbt = wrap.querySelector('#ecg-deb');
      if (!dbt || (st && st.premium)) return;
      /* Déblocages du mois : en haut du menu (au lieu de l'encadré qui s'ouvrait à la connexion). */
      Deblocages.etat().then(function (e) {
        var n = e && e.disponibles;
        if (!(n > 0)) return;
        dbt.querySelector(':scope > b').textContent = n;
        dbt.querySelector('span b').textContent = 'contenu' + (n > 1 ? 's' : '') + ' Premium à débloquer';
        dbt.querySelector('span i').textContent = 'ce mois-ci · voir le détail';
        dbt.classList.add('on');
        var nb = wrap.querySelector('#ecg-avatar');
        nb.classList.add('deb');
      }).catch(function () {});
      dbt.addEventListener('click', function () { basculer(false); Deblocages.carteConnexion(true); });
    });
    wrap.querySelector('#ecg-contact').addEventListener('click', function () { location.href = BASE + 'contact.html'; });
    if (admin) wrap.querySelector('#ecg-admin').addEventListener('click', function () { location.href = ADMIN_URL; });
    if (admin) wrap.querySelector('#ecg-idees').addEventListener('click', function () { location.href = BASE + 'idees-articles.html'; });
    if (admin) wrap.querySelector('#ecg-mes-nl').addEventListener('click', function () { location.href = BASE + 'mes-newsletters.html'; });
    if (admin) wrap.querySelector('#ecg-mes-themes').addEventListener('click', function () { location.href = BASE + 'mes-themes.html'; });
    if (admin) wrap.querySelector('#ecg-mes-defis').addEventListener('click', function () { location.href = BASE + 'mes-defis.html'; });
    menuParticuliers(wrap, s, admin);
    wrap.querySelector('#ecg-logout').addEventListener('click', function () { Auth.logout(); });

    var compteur = wrap.querySelector('#ecg-fav-count');
    function rafraichir() {
      var n = 0;
      try { n = JSON.parse(localStorage.getItem('ecg_favoris:' + s.email) || '[]').length; } catch (e) {}
      compteur.textContent = n ? String(n) : '';
      compteur.style.display = n ? 'inline-block' : 'none';
    }
    rafraichir();
    document.addEventListener('ecg:favoris', rafraichir);

    /* Pastille « Mes flashcards » : cartes à revoir aujourd'hui, comptées par flashcards/synchro.js (chargé par
       favoris.js), qui prévient à chaque synchronisation et à chaque carte révisée. */
    var pastilleFc = wrap.querySelector('#ecg-fc-count');
    function aReviser() {
      var c = window.ECGFlashSync && window.ECGFlashSync.compte, n = c ? c.total : 0;
      pastilleFc.textContent = n ? n + ' à revoir' : '';
      pastilleFc.style.display = n ? 'inline-block' : 'none';
    }
    aReviser();
    document.addEventListener('ecg:flashcards', aReviser);
    btn.addEventListener('click', function () {      // ouverture du menu : ce qui a été fait sur un autre appareil
      var S = window.ECGFlashSync;
      if (S) { S.recompter(); S.synchroniser(); }
    });
  }
})();

/* « Reprendre » de la page Mes langues (premiere_annee/langues/commun/langues-accueil.js) : note la dernière leçon de
   grammaire (1re année, lecon<N>.html) et la dernière fiche de civilisation (2e année, <pays>/<fiche>.html) ouvertes,
   par langue, dans localStorage « ecg-langues-reprendre ». La page Mes langues les recopie dans le compte. */
(function () {
  'use strict';
  try {
    var p = decodeURIComponent(location.pathname);
    var m1 = p.match(/\/premiere_annee\/langues\/(anglais|espagnol|allemand)\/lecon(\d+)(\.html)?$/);
    var m2 = p.match(/\/deuxieme_annee\/langues\/(anglais|espagnol|allemand)\/([^\/]+)\/([^\/]+?)(\.html)?$/);
    if (m2 && (m2[2] === 'sujets' || m2[2] === 'concours' || m2[3] === 'index')) m2 = null;
    if (!m1 && !m2) return;
    var noter = function () {
      var t = document.title || '', o;
      if (m1) {
        var tm = t.match(/—\s*(.*?)\s*(\||$)/);
        o = { n: +m1[2], t: tm ? tm[1] : t, u: p };
      } else {
        var corps = document.body ? document.body.textContent : '', fm = corps.match(/([A-ZÉÈÀÂÎÔÛ][^·\n]{1,40}?)\s*·\s*Fiche\s+(\d+)/);
        if (!fm) return;
        o = { n: +fm[2], t: t.split(' · ')[0].replace(/^ECG Prépa\s*[—-]\s*/, ''), u: p, p: fm[1].trim() };
      }
      o.d = Date.now();
      var cle = 'ecg-langues-reprendre', tout = {};
      try { tout = JSON.parse(localStorage.getItem(cle) || '{}') || {}; } catch (e) { tout = {}; }
      tout[(m1 ? '1-' : '2-') + (m1 || m2)[1]] = o;
      localStorage.setItem(cle, JSON.stringify(tout));
    };
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', noter); else noter();
  } catch (e) { /* stockage indisponible */ }
})();

/* « Reprendre où j'en étais » de l'index des cours (cours-ecg.html) : note les dernières pages ouvertes dans les
   dossiers de maths, d'ESH, d'HGG et de philosophie des deux années, les leçons de langues (1re année) et les fiches de
   civilisation (2e année), dans localStorage « ecg-cours-reprendre ». cours-ecg.html ne garde que celles qui figurent dans
   l'index de leur dossier (chapitre, leçon ou fiche). */
(function () {
  'use strict';
  try {
    var p = decodeURIComponent(location.pathname).replace(/\.html$/, '');
    var ok = (/^\/(premiere|deuxieme)_annee\/(mathematiques|maths|esh|hgg|philosophie)\/./.test(p) &&
        !/\/index$|\/(colles|quotidien|etudes-de-cas)\//.test(p)) ||
      /^\/premiere_annee\/langues\/(anglais|espagnol|allemand)\/lecon\d+$/.test(p) ||
      (/^\/deuxieme_annee\/langues\/(anglais|espagnol|allemand)\/[^\/]+\/[^\/]+$/.test(p) &&
        !/\/(concours|commun|images)\/|\/index$/.test(p));
    if (!ok) return;
    var cle = 'ecg-cours-reprendre', l = [];
    try { l = JSON.parse(localStorage.getItem(cle) || '[]') || []; } catch (e) { l = []; }
    if (!Array.isArray(l)) l = [];
    l = l.filter(function (x) { return x && x.u !== p; });
    l.unshift({ u: p, d: Date.now() });
    localStorage.setItem(cle, JSON.stringify(l.slice(0, 12)));
  } catch (e) { /* stockage indisponible */ }
})();

/* Pied de page commun (pied.css, posé par outils/pied-de-page.py) : pour un membre connecté, montre « Mon abonnement »,
   « Mes newsletters », « Mes favoris » à la place de « Créer un compte », « Se connecter », « Les newsletters » ;
   « Signale-la » emporte l'adresse de la page à signaler vers contact.html. */
(function () {
  'use strict';
  function pied() {
    var f = document.querySelector('footer.pied');
    if (!f) return;
    var membre = false;
    try { membre = !!(window.ECGAuth && ECGAuth.current && ECGAuth.current()); } catch (e) {}
    f.querySelectorAll('[data-invite]').forEach(function (a) { a.hidden = membre; });
    f.querySelectorAll('[data-membre]').forEach(function (a) { a.hidden = !membre; });
    var s = f.querySelector('[data-signaler]');
    if (s && !/\/contact\.html$/.test(location.pathname)) s.href = '/contact.html?motif=erreur&page=' + encodeURIComponent(location.pathname);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', pied); else pied();
})();

/* Questionnaire de bienvenue (questionnaire.js, table Supabase « questionnaire ») : proposé une fois à chaque membre, sur les
   grandes pages d'accueil seulement (jamais pendant la lecture d'un cours ou d'un article). ecg-annee : l'année de l'élève,
   qui passe en premier dans cours-ecg.html. */
(function () {
  'use strict';
  var p = decodeURIComponent(location.pathname).toLowerCase().replace(/\.html$/, '').replace(/\/index$/, '/');
  if (!/^\/(|cours-ecg|concours|humanite|culture-generale|actualites\/actualites|favoris|nouveautes)$/.test(p)) return;
  document.addEventListener('ecg:pret', function () { if (window.ECGAuth && ECGAuth.questionnaire) ECGAuth.questionnaire('proposer'); });
  if (p !== '/cours-ecg') return;
  var trier = function () {
    try { var d = document.getElementById('deuxieme'); if (d && /^(2|cube)$/.test(localStorage.getItem('ecg-annee') || '') && ECGAuth.current()) d.style.order = '-1'; } catch (e) { /* stockage indisponible */ }
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', trier); else trier();
})();

/* Défi du jour (defi.html, supabase/defi.sql) : petit bouton à gauche de la loupe, sur toutes les pages, pour les membres
   (defi/bouton.js). Rien ne s'affiche tant qu'il n'y a pas de défi dans la base. */
(function () {
  'use strict';
  var base = (document.currentScript && document.currentScript.src || '/auth.js').replace(/auth\.js.*$/, '');
  function charger() {
    if (document.getElementById('ecg-defi-js')) return;
    var s = document.createElement('script'); s.id = 'ecg-defi-js'; s.src = base + 'defi/bouton.js'; document.head.appendChild(s);
  }
  document.addEventListener('ecg:pret', function () {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', charger); else charger();
  });
})();

/* « Dans mon exemplier » (exemplier/garder.js) : pour un membre, sur les pages de contenu, garder une œuvre ou une phrase
   dans son carnet d'exemples (mon-exemplier.html). */
(function () {
  'use strict';
  var base = (document.currentScript && document.currentScript.src || '/auth.js').replace(/auth\.js.*$/, ''), p = decodeURIComponent(location.pathname).toLowerCase().replace(/\.html$/, '');
  if (!/^\/(humanite\/(art|cinema|litterature|musique)\/|humanite\/cours-humanite\/(cours|fiches auteurs)\/|actualites\/\w+\/articles\/|culture-generale\/|(premiere|deuxieme)_annee\/(hgg|esh|philosophie)\/|deuxieme_annee\/langues\/anglais\/[^\/]+\/)/.test(p) ||
    /\/(index|cours|fiches-auteurs|art|cinema|litterature|musique)$/.test(p)) return;
  function charger() {
    if (document.getElementById('ecg-garder-js')) return;
    try { if (!ECGAuth.current()) return; } catch (e) { return; }
    var s = document.createElement('script'); s.id = 'ecg-garder-js'; s.src = base + 'exemplier/garder.js'; document.head.appendChild(s);
  }
  document.addEventListener('ecg:pret', function () { if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', charger); else charger(); });
})();
