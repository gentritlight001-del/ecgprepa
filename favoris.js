/* ══════════════════════════════════════════════════════════
   ECG Prépa — Favoris
   Ajoute une étoile sur chaque carte (Culture Générale + Actualité)
   et, dans la barre du haut, sur chaque contenu (cours, leçons et fiches
   de langues, L'Humanité, articles). Chargé sur toutes les pages par auth.js.
   Les favoris sont enregistrés par compte et synchronisés entre appareils
   avec les flashcards (flashcards/synchro.js, D.prefs.favoris).
   ══════════════════════════════════════════════════════════ */
(function () {
  'use strict';
  if (window.ECGFav) return;

  var BASE = '';
  try {
    var me = document.currentScript && document.currentScript.src;
    if (me) BASE = new URL('.', me).href;
  } catch (e) {}

  /* ─── Stockage par utilisateur ─── */
  function currentUser() {
    return (window.ECGAuth && window.ECGAuth.current && window.ECGAuth.current()) || null;
  }
  function storeKey() {
    var u = currentUser();
    return u ? 'ecg_favoris:' + u.email : null;
  }
  function load() {
    var k = storeKey();
    if (!k) return [];
    try { return JSON.parse(localStorage.getItem(k) || '[]'); } catch (e) { return []; }
  }
  function ecrireLocal(list) {
    var k = storeKey();
    if (!k) return;
    try { localStorage.setItem(k, JSON.stringify(list)); } catch (e) {}
    document.dispatchEvent(new CustomEvent('ecg:favoris', { detail: { count: list.length } }));
  }
  function save(list) {
    ecrireLocal(list);
    var S = window.ECGFlashSync;
    if (!S || !currentUser()) return;
    try {
      var D = S.charger() || S.neuf(), o = {};
      if (!D.prefs) D.prefs = {};
      list.forEach(function (f) { o[f.id] = f; });
      D.prefs.favoris = o;
      D.prefs.favMig = 1;
      S.enregistrer(D);
    } catch (e) {}
  }
  function depuisCompte(D) {
    var o = D && D.prefs && D.prefs.favoris, l = [];
    if (o && typeof o === 'object') Object.keys(o).forEach(function (k) { if (o[k] && o[k].id) l.push(o[k]); });
    return l.sort(function (a, b) { return (a.ajoute || 0) - (b.ajoute || 0); });
  }
  /* Synchronisation : les favoris de ce navigateur rejoignent ceux du compte (une fois), puis le compte fait foi. */
  function brancherSynchro() {
    var S = window.ECGFlashSync;
    if (!S || !currentUser()) return;
    try {
      var D = S.charger() || S.neuf();
      if (!D.prefs) D.prefs = {};
      if (!D.prefs.favMig) {
        var o = D.prefs.favoris && typeof D.prefs.favoris === 'object' ? D.prefs.favoris : {};
        load().forEach(function (f) { if (f && f.id && !o[f.id]) o[f.id] = f; });
        D.prefs.favoris = o;
        D.prefs.favMig = 1;
        S.enregistrer(D);
      }
      ecrireLocal(depuisCompte(D));
      S.surChangement(function (D2) { ecrireLocal(depuisCompte(D2)); syncPageStar(); });
      S.synchroniser();
    } catch (e) {}
  }
  function chargerSynchro() {
    if (!currentUser()) return;
    if (window.ECGFlashSync) return brancherSynchro();
    var sc = document.createElement('script');
    sc.src = BASE + 'flashcards/synchro.js';
    sc.onload = brancherSynchro;
    (document.head || document.documentElement).appendChild(sc);
  }

  /* ─── Chemins relatifs à la racine du site ─── */
  function toRoot(path) {
    if (!path) return null;
    try {
      var abs = new URL(path, location.href).href;
      return abs.indexOf(BASE) === 0 ? abs.slice(BASE.length) : abs;
    } catch (e) { return path; }
  }

  /* ─── API publique ─── */
  var Fav = {
    all: load,
    count: function () { return load().length; },
    has: function (id) {
      return load().some(function (f) { return f.id === id; });
    },
    add: function (item) {
      var list = load();
      if (list.some(function (f) { return f.id === item.id; })) return list;
      item.ajoute = Date.now();
      list.push(item);
      save(list);
      return list;
    },
    remove: function (id) {
      var list = load().filter(function (f) { return f.id !== id; });
      save(list);
      return list;
    },
    toggle: function (item) {
      if (Fav.has(item.id)) { Fav.remove(item.id); return false; }
      Fav.add(item); return true;
    },
    clear: function () { save([]); }
  };
  window.ECGFav = Fav;

  /* ─── Les données de la page (ACTU_DATA ou CG_DATA) ─── */
  function pageData() {
    var items = null, section = null;
    try { if (typeof ACTU_DATA !== 'undefined' && Array.isArray(ACTU_DATA) && ACTU_DATA.length) { items = ACTU_DATA; section = 'actu'; } } catch (e) {}
    if (!items) {
      try { if (typeof CG_DATA !== 'undefined' && Array.isArray(CG_DATA) && CG_DATA.length) { items = CG_DATA; section = 'cg'; } } catch (e) {}
    }
    return items ? { items: items, section: section } : null;
  }

  /* ─── Association carte ↔ donnée, par le titre ─── */
  var decoder = document.createElement('div');
  function plain(html) {
    decoder.innerHTML = html || '';
    return decoder.textContent.replace(/\s+/g, ' ').trim().toLowerCase();
  }

  var index = null;
  function buildIndex(data) {
    index = {};
    data.items.forEach(function (a) {
      var titre = a.cardTitle || a.titre || a.title;
      if (!titre || !a.externalUrl) return;
      index[plain(titre)] = {
        id: data.section + ':' + (a.id || toRoot(a.externalUrl)),
        titre: plain(titre) ? String(titre) : '',
        url: toRoot(a.externalUrl),
        image: toRoot(a.image),
        theme: a.theme || '',
        meta: a.flag ? (a.flag + ' ' + (a.pays || '')).trim() : '',
        section: data.section
      };
    });
  }

  /* ─── Étoile ─── */
  var STAR = '<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true">' +
    '<path d="M12 2.8l2.85 5.77 6.37.93-4.61 4.49 1.09 6.35L12 17.34l-5.7 3 1.09-6.35L2.78 9.5l6.37-.93z"/></svg>';

  function injectStyles() {
    if (document.getElementById('ecg-fav-style')) return;
    var s = document.createElement('style');
    s.id = 'ecg-fav-style';
    s.textContent =
      '.ecg-fav-btn{position:absolute;top:10px;right:10px;z-index:6;width:34px;height:34px;' +
      'display:flex;align-items:center;justify-content:center;border-radius:50%;cursor:pointer;' +
      'background:rgba(13,13,15,.72);border:1px solid rgba(255,255,255,.12);color:#8a8880;' +
      'backdrop-filter:blur(8px);padding:0;transition:color .2s,border-color .2s,background .2s,transform .18s}' +
      '.ecg-fav-btn svg{fill:none;stroke:currentColor;stroke-width:1.7;stroke-linejoin:round;transition:fill .2s}' +
      '.ecg-fav-btn:hover{color:#c8a96e;border-color:rgba(200,169,110,.55);transform:scale(1.1)}' +
      '.ecg-fav-btn:focus-visible{outline:2px solid #c8a96e;outline-offset:2px}' +
      '.ecg-fav-btn.on{color:#c8a96e;border-color:rgba(200,169,110,.55);background:rgba(200,169,110,.14)}' +
      '.ecg-fav-btn.on svg{fill:currentColor}' +
      '.ecg-fav-btn.pop,#ecg-fav-page.pop{animation:ecgFavPop .35s ease}' +
      '#ecg-fav-page{width:38px;height:38px;border-radius:50%;border:1px solid #2a2a35;background:rgba(22,22,26,.92);color:#c8a96e;' +
      'display:flex;align-items:center;justify-content:center;cursor:pointer;padding:0;transition:transform .2s,border-color .2s}' +
      '#ecg-fav-page svg{fill:none;stroke:currentColor;stroke-width:1.8;stroke-linejoin:round}' +
      '#ecg-fav-page:hover{transform:scale(1.06);border-color:#c8a96e}' +
      '#ecg-fav-page.on{border-color:rgba(226,184,102,.6);background:rgba(226,184,102,.14);color:#e2b866}#ecg-fav-page.on svg{fill:currentColor}' +
      '@media (max-width:640px){#ecg-fav-page{width:34px;height:34px}}' +
      '@keyframes ecgFavPop{0%{transform:scale(1)}45%{transform:scale(1.28)}100%{transform:scale(1)}}' +
      '#ecg-fav-toast{position:fixed;left:50%;bottom:28px;transform:translate(-50%,14px);z-index:99998;' +
      'background:#16161a;border:1px solid #2a2a35;border-left:2px solid #c8a96e;border-radius:10px;' +
      'padding:12px 18px;color:#e8e6e0;font-family:"DM Sans",system-ui,sans-serif;font-size:.84rem;' +
      'box-shadow:0 16px 44px rgba(0,0,0,.5);opacity:0;visibility:hidden;transition:opacity .22s,transform .22s,visibility .22s}' +
      '#ecg-fav-toast.show{opacity:1;visibility:visible;transform:translate(-50%,0)}' +
      '@media (prefers-reduced-motion:reduce){.ecg-fav-btn,#ecg-fav-toast{transition:none}.ecg-fav-btn.pop{animation:none}}';
    document.head.appendChild(s);
  }

  var toastTimer;
  function toast(text) {
    var t = document.getElementById('ecg-fav-toast');
    if (!t) {
      t = document.createElement('div');
      t.id = 'ecg-fav-toast';
      t.setAttribute('role', 'status');
      document.body.appendChild(t);
    }
    t.textContent = text;
    requestAnimationFrame(function () { t.classList.add('show'); });
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { t.classList.remove('show'); }, 2200);
  }

  function sync(btn, on) {
    btn.classList.toggle('on', on);
    btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    btn.title = on ? 'Retirer des favoris' : 'Mettre en favoris';
    btn.setAttribute('aria-label', btn.title);
  }

  function decorate() {
    var data = pageData();
    if (!data || !currentUser()) return;
    if (!index) buildIndex(data);
    injectStyles();

    var cards = document.querySelectorAll('.actu-card:not([data-fav])');
    for (var i = 0; i < cards.length; i++) {
      var card = cards[i];
      if (card.hasAttribute('data-ecg-premium')) continue;
      var titleEl = card.querySelector('.actu-card-title');
      if (!titleEl) continue;
      var item = index[plain(titleEl.textContent)];
      if (!item) continue;

      card.setAttribute('data-fav', '1');
      if (getComputedStyle(card).position === 'static') card.style.position = 'relative';

      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'ecg-fav-btn';
      btn.innerHTML = STAR;
      sync(btn, Fav.has(item.id));

      (function (btn, item) {
        btn.addEventListener('click', function (e) {
          e.stopPropagation();
          e.preventDefault();
          var on = Fav.toggle(item);
          sync(btn, on);
          btn.classList.remove('pop');
          void btn.offsetWidth;
          btn.classList.add('pop');
          toast(on ? 'Ajouté à tes favoris' : 'Retiré de tes favoris');
        });
      })(btn, item);

      card.appendChild(btn);
    }
  }

  /* ─── Étoile de la page (barre du haut) ─── */
  var MATIERES = { maths: 'Maths', mathematiques: 'Maths', hgg: 'HGG', esh: 'ESH', philosophie: 'Philo' };
  var LANGUES = { anglais: 'Anglais', espagnol: 'Espagnol', allemand: 'Allemand' };
  var PAYS_COURTS = { 'etats-unis': 'USA', 'royaume-uni': 'UK', 'republique-dominicaine': 'Rép. dom.' };
  var RUB_HUM = { litterature: 'Littérature', cinema: 'Cinéma', art: 'Art', musique: 'Musique' };
  function joli(x) { x = String(x || '').replace(/-/g, ' '); return x.charAt(0).toUpperCase() + x.slice(1); }
  function nettoyer(t) { return String(t || '').replace(/\s+/g, ' ').trim(); }
  function titrePage() {
    /* Premier titre visible (les fiches de civilisation ont un titre par langue) ;
       un saut de ligne <br> compte comme une espace. */
    var l = document.querySelectorAll('.a-titre, .ap-title, .ch-hero h1, .fx-tete h1, main h1, h1'), h = null;
    for (var i = 0; i < l.length && !h; i++) if (l[i].getClientRects().length) h = l[i];
    h = h || l[0];
    var t = h ? nettoyer(h.innerText || h.textContent) : '';
    if (!t) t = nettoyer(document.title.split(/ [—·|] /)[0]);
    return t.length > 140 ? t.slice(0, 137) + '…' : t;
  }
  function imagePage() {
    var sel = '.a-hero-img, .ch-hero-media img, .t-photo img, .hero img, .ch-hero img, header img, main img, article img, img';
    var l = document.querySelectorAll(sel);
    for (var i = 0; i < l.length; i++) {
      var im = l[i];
      if (im.closest('nav, #ecg-account-badge')) continue;
      var src = im.currentSrc || im.getAttribute('src');
      if (!src || /^data:|\.svg(\?|$)/.test(src)) continue;
      if ((im.naturalWidth || im.width || 0) < 240) continue;
      return toRoot(src);
    }
    var og = document.querySelector('meta[property="og:image"]');
    return og ? og.getAttribute('content') : '';
  }
  function pageItem() {
    var p = decodeURIComponent(location.pathname).replace(/^\/+/, '').replace(/\.html$/, ''), m, meta, section;
    var nom = p.split('/').pop(), dossier = p.split('/').slice(-2, -1)[0] || '';
    if (/^Culture-Generale\//.test(p)) return null;                         // bouton « Favori » dans la page
    if (nom === 'index' || nom === dossier) return null;                   // pages d'index
    if ((m = p.match(/^actualites\/[a-z]+\/articles\/(.+)$/))) {
      var tag = document.querySelector('.a-tag.t0, .ap-tag');
      section = 'actu'; meta = tag ? nettoyer(tag.textContent) : 'Actualité';
      return { id: 'actu:' + m[1], section: section, meta: meta, theme: 'Actualité' };
    }
    if ((m = p.match(/^(premiere|deuxieme)_annee\/(maths|mathematiques|hgg|esh|philosophie)\/(.+)$/))) {
      if (/(^|\/)(colles|quotidien|vignettes|images)\//.test(m[3])) return null;
      var n = (nom.match(/(\d+)/) || [])[1];
      meta = MATIERES[m[2]] + ' · ' + (m[1] === 'premiere' ? '1re' : '2e') + ' année' + (n && !/etudes-de-cas/.test(m[3]) ? ' · chapitre ' + parseInt(n, 10) : '');
      if (/etudes-de-cas\//.test(m[3])) meta = 'HGG · étude de cas';
      return { id: 'cours:' + p, section: 'cours', meta: meta, theme: 'Cours' };
    }
    if ((m = p.match(/^premiere_annee\/langues\/(anglais|espagnol|allemand)\/lecon(\d+)$/)))
      return { id: 'langues:' + p, section: 'langues', meta: LANGUES[m[1]] + ' · leçon ' + parseInt(m[2], 10), theme: 'Langues' };
    if ((m = p.match(/^deuxieme_annee\/langues\/(anglais|espagnol|allemand)\/([^\/]+)\/([^\/]+)$/))) {
      if (/^(concours|commun|images)$/.test(m[2])) return null;
      meta = LANGUES[m[1]] + ' · ' + (m[2] === 'sujets' ? 'sujet de l’année' : (PAYS_COURTS[m[2].toLowerCase()] || joli(m[2])));
      return { id: 'langues:' + p, section: 'langues', meta: meta, theme: 'Langues' };
    }
    if ((m = p.match(/^humanite\/(litterature|cinema|art|musique)\/([^\/]+)$/)))
      return { id: 'hum:' + p, section: 'hum', meta: 'L’Humanité · ' + RUB_HUM[m[1]], theme: 'L’Humanité' };
    if (/^humanite\/cours-humanite\/Fiches auteurs\/[^\/]+$/.test(p) && nom !== 'fiches-auteurs')
      return { id: 'hum:' + p, section: 'hum', meta: 'L’Humanité · fiche auteur', theme: 'L’Humanité' };
    if ((m = p.match(/^humanite\/cours-humanite\/Cours\/cours(\d+)$/)))
      return { id: 'hum:' + p, section: 'hum', meta: 'L’Humanité · cours ' + m[1], theme: 'L’Humanité' };
    return null;
  }
  var pageInfo = null;
  function syncPageStar() {
    var b = document.getElementById('ecg-fav-page');
    if (b && pageInfo) sync(b, Fav.has(pageInfo.id));
  }
  function placePageStar() {
    if (document.getElementById('ecg-fav-page') || !currentUser()) return;
    var badge = document.getElementById('ecg-account-badge'), loupe = badge && badge.querySelector('#ecg-loupe');
    if (!loupe) return;
    if (pageInfo === null) pageInfo = pageItem() || false;
    if (!pageInfo) return;
    injectStyles();
    var b = document.createElement('button');
    b.type = 'button';
    b.id = 'ecg-fav-page';
    b.innerHTML = STAR;
    sync(b, Fav.has(pageInfo.id));
    b.addEventListener('click', function (e) {
      e.stopPropagation();
      var it = { id: pageInfo.id, titre: titrePage(), url: toRoot(location.pathname), image: imagePage(),
                 theme: pageInfo.theme, meta: pageInfo.meta, section: pageInfo.section };
      var on = Fav.toggle(it);
      sync(b, on);
      b.classList.remove('pop'); void b.offsetWidth; b.classList.add('pop');
      toast(on ? 'Ajouté à tes favoris' : 'Retiré de tes favoris');
    });
    badge.insertBefore(b, loupe);
  }
  document.addEventListener('ecg:favoris', syncPageStar);

  /* ─── Redécore après chaque filtre / recherche ─── */
  var pending = false;
  function schedule() {
    if (pending) return;
    pending = true;
    requestAnimationFrame(function () { pending = false; decorate(); placePageStar(); });
  }

  function start() {
    chargerSynchro();
    decorate();
    placePageStar();
    var obs = new MutationObserver(schedule);
    obs.observe(document.body, { childList: true, subtree: true });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
