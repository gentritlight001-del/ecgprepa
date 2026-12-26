/* « Dans mon exemplier » pendant la lecture, pour les membres (chargé par la fin de auth.js) :
   · fiche d'œuvre ou d'auteur : un bouton à côté d'« Imprimer », puis l'élève choisit ce qu'il veut prouver ;
   · partout ailleurs (articles, chapitres, dossiers, civilisation) : il sélectionne une phrase et la garde.
   Enregistre par exemplier/carnet.js ; se relit dans mon-exemplier.html. */
(function () {
  'use strict';
  if (window.ECGGarder) return; window.ECGGarder = 1;
  var BASE = (document.currentScript && document.currentScript.src || '').replace(/exemplier\/garder\.js.*$/, ''), NB = '\u00a0';
  var CHEMIN = decodeURIComponent(location.pathname).replace(/^\/+/, ''); if (!/\.html$/.test(CHEMIN)) CHEMIN += '.html';
  var HUM = /^humanite\/(art|cinema|litterature|musique|cours-humanite\/Fiches auteurs)\//.test(CHEMIN), CIVI = /^deuxieme_annee\/langues\/anglais\//.test(CHEMIN), HGG = /\/hgg\//.test(CHEMIN), ACTU = /^actualites\/(\w+)\//.exec(CHEMIN);
  var puce = null, pan = null, prets = null;
  function t(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function script(u) { return new Promise(function (ok, non) { var s = document.createElement('script'); s.src = BASE + u; s.onload = ok; s.onerror = non; document.head.appendChild(s); }); }
  /* Le classement et les contenus ne sont chargés qu'au premier clic. */
  function charger() {
    return prets = prets || Promise.all([window.ECGFlashSync ? 1 : script('flashcards/synchro.js'), window.ECGExemplier ? 1 : script('exemplier/carnet.js'), window.MonSujet ? 1 : script('sujet/moteur.js'), fetch(BASE + 'sujet/donnees.json', { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw 0; return r.json(); })]).then(function (x) { return { D: x[3], M: window.MonSujet(x[3]) }; }).catch(function (e) { prets = null; throw e; });
  }
  function style() {
    if (document.getElementById('eg-css')) return; var s = document.createElement('style'); s.id = 'eg-css';
    s.textContent = '#eg-puce{position:absolute;z-index:9000;min-height:44px;padding:0 18px;border:0;border-radius:99px;background:#17161a;color:#f2efe8;font:600 15.5px "DM Sans",system-ui,sans-serif;box-shadow:0 10px 34px rgba(0,0,0,.4);cursor:pointer;white-space:nowrap}' +
      '#eg-pan{margin:auto;width:min(620px,100vw);max-width:none;max-height:92dvh;overflow:auto;border:0;border-radius:18px;padding:26px 30px 28px;background:#17161a;color:#f2efe8;font:400 16px/1.45 "DM Sans",system-ui,sans-serif;text-align:left}#eg-pan::backdrop{background:rgba(0,0,0,.55)}' +
      '#eg-pan,#eg-pan *{box-sizing:border-box}#eg-pan [hidden],#eg-puce[hidden]{display:none!important}#eg-pan h2{all:unset;display:block;font:600 27px/1.2 Fraunces,Georgia,serif;letter-spacing:-.02em;padding-right:40px}#eg-pan p{margin:0;color:#c9c5bb;font-size:15px}#eg-pan .lb{margin:18px 0 8px}' +
      '#eg-pan button{font:600 16px "DM Sans",system-ui,sans-serif;cursor:pointer;border:0;border-radius:99px;min-height:44px;padding:0 18px;background:none;color:#f2efe8;box-shadow:inset 0 0 0 1px #6b6860}#eg-pan button.ok{background:#e2b866;color:#14120c;box-shadow:none;padding:0 24px;min-height:48px}#eg-pan .th{display:flex;flex-wrap:wrap;gap:8px}#eg-pan .th button[aria-pressed=true]{background:#ffd95c;color:#1b1606;box-shadow:none}' +
      '#eg-pan textarea,#eg-pan input{display:block;width:100%;border:0;border-radius:10px;background:#f7f0df;color:#1f3a8a;padding:12px 16px;font:500 23px/1.25 Caveat,cursive}#eg-pan .cit{font-size:16px;color:#f2efe8;border-left:3px solid #ffd95c;padding-left:14px;margin-top:14px;max-height:7em;overflow:auto}' +
      '#eg-pan button.id{display:grid;grid-template-columns:24px 1fr;gap:14px;width:100%;text-align:left;border-radius:0;box-shadow:none;border-top:1px solid #35333a;padding:13px 0;font-weight:400}#eg-pan .id b{display:block;font:600 19px/1.25 Fraunces,Georgia,serif}#eg-pan .id span{color:#c9c5bb;font-size:15px}#eg-pan .id i{width:22px;height:22px;border-radius:50%;box-shadow:inset 0 0 0 2px #8a8780;margin-top:2px}#eg-pan .id[aria-pressed=true] i{box-shadow:inset 0 0 0 2px #ffd95c,inset 0 0 0 6px #17161a;background:#ffd95c}' +
      '#eg-pan .ac{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:24px}#eg-pan a{color:#ffd95c;margin-left:6px}#eg-pan :focus-visible,#eg-puce:focus-visible{outline:3px solid #ffd95c;outline-offset:2px}' +
      '.eg-bt{display:inline-flex;align-items:center;min-height:46px;padding:11px 20px;border:0;border-radius:999px;background:#ffd95c;color:#1b1606;font-family:inherit;font-weight:700;font-size:1rem;line-height:1.4;cursor:pointer;margin:0 0 0 8px;vertical-align:top;justify-content:center;white-space:nowrap}.hero-b .eg-bt{margin:0}' +
      '@media(max-width:640px){.fiche-pdf .eg-bt{margin:8px 0 0}#eg-pan{margin:auto 0 0;border-radius:18px 18px 0 0;padding:22px 20px 24px}}@media print{#eg-puce,.eg-bt{display:none!important}}';
    document.head.appendChild(s);
    if (![].some.call(document.querySelectorAll('link[rel=stylesheet]'), function (l) { return /fonts\/fonts\.css/.test(l.href); })) { var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = BASE + 'fonts/fonts.css'; document.head.appendChild(l); }
  }
  function fenetre(html) {
    style(); if (pan) pan.remove(); pan = document.createElement('dialog'); pan.id = 'eg-pan'; pan.innerHTML = html; document.body.appendChild(pan); pan.showModal();
    pan.onclose = function () { if (pan) pan.remove(); pan = null; }; pan.onclick = function (e) { if (e.target === pan) { var r = pan.getBoundingClientRect(); if (e.clientY < r.top || e.clientY > r.bottom || e.clientX < r.left || e.clientX > r.right) pan.close(); } };
    [].forEach.call(pan.querySelectorAll('[data-x]'), function (b) { b.onclick = function () { pan.close(); }; });
  }
  function attendre() { fenetre('<p>Un instant…</p>'); }
  function rate() { fenetre('<h2>Ça n’a pas marché</h2><p style="margin-top:8px">Vérifie ta connexion et réessaie.</p><div class="ac"><button data-x>Fermer</button></div>'); }

  /* Thèmes proposés : ceux de l'élève où cette page tombe juste, puis les thèmes de départ, puis ses autres thèmes. */
  function proposer(X, C, mats) {
    var l = [], vus = {};
    function place(m, q) { if (m === 'en') return 0; var R = X.M.chercher(q).r, max = R.length ? R[0].s : 0; for (var i = 0; i < R.length; i++) if (R[i].d.u === CHEMIN || R[i].d.u === CHEMIN + '#focus') return R[i].s >= Math.max(1, max * .28) ? R[i].s : 0; return 0; }
    mats.forEach(function (m) {
      C[m].forEach(function (th) { vus[m + th.n] = 1; l.push({ m: m, id: th.id, n: th.n, s: place(m, th.q || th.n) * 1.5 + .01 }); });
      (ECGExemplier.THEMES[m] || []).forEach(function (x) { if (vus[m + x[0]]) return; var s = place(m, x[1]); if (s) l.push({ m: m, n: x[0], q: x[1], s: s }); });
    });
    return l.sort(function (a, b) { return b.s - a.s; }).slice(0, 5);
  }
  function choixThemes(l) { return '<p class="lb">Dans quel thème ?</p><div class="th">' + l.map(function (x, i) { return '<button data-t="' + i + '" aria-pressed="' + (i === 0) + '">' + t(x.n) + '</button>'; }).join('') + '<button data-t="n" aria-pressed="' + !l.length + '">Autre thème</button></div><input id="eg-n" maxlength="40" placeholder="le nom du thème" aria-label="Nom du thème" style="margin-top:10px"' + (l.length ? ' hidden' : '') + '>'; }
  function brancherThemes(l) {
    var c = { i: l.length ? 0 : 'n' };
    [].forEach.call(pan.querySelectorAll('[data-t]'), function (b) { b.onclick = function () { c.i = b.dataset.t; [].forEach.call(pan.querySelectorAll('[data-t]'), function (x) { x.setAttribute('aria-pressed', x === b); }); var z = pan.querySelector('#eg-n'); z.hidden = c.i !== 'n'; if (!z.hidden) z.focus(); }; });
    return c;
  }
  function ranger(l, c, e, mat) {
    var C = ECGExemplier.lire(), x = c.i === 'n' ? null : l[c.i], m = x ? x.m : mat, n = x ? x.n : pan.querySelector('#eg-n').value.trim(), th; if (!n) { pan.querySelector('#eg-n').focus(); return; }
    n = n.charAt(0).toUpperCase() + n.slice(1); th = C[m].filter(function (y) { return x && x.id ? y.id === x.id : y.n === n; })[0];
    if (!th) { th = { n: n, q: x ? x.q : n, ex: [] }; C[m].push(th); }
    if (th.ex.some(function (y) { return y.id === e.id; })) return fini('Il y est déjà', n, m, th.id);
    th.ex.push(e); if (ECGExemplier.garder(C) === false) return rate(); fini('C’est gardé', n, m, th.id);
  }
  function fini(msg, n, m, id) { fenetre('<h2>' + msg + '</h2><p style="margin-top:8px;font-size:17px">Dans ton thème « ' + t(n) + ' ».</p><div class="ac"><button class="ok" data-x>Continuer ma lecture</button><a href="' + BASE + 'mon-exemplier.html#' + m + ':' + id + '">Ouvrir mon exemplier</a></div>'); }

  /* ── Œuvre ou auteur ── */
  function fiche() {
    attendre(); charger().then(function (X) {
      var d = X.D.filter(function (x) { return x.u === CHEMIN && /oeuvre|auteur/.test(x.k); })[0]; if (!d) return rate();
      var l = proposer(X, ECGExemplier.lire(), ['cg']), n = 0;
      fenetre('<h2>Tu veux t’en servir pour dire quoi ?</h2><div style="margin-top:14px">' + d.idees.map(function (x, i) { return '<button class="id" data-i="' + i + '" aria-pressed="' + (i === 0) + '"><i></i><span><b>' + t(x[0]) + '</b>' + t(x[1]) + '</span></button>'; }).join('') + '</div>' + choixThemes(l) + '<div class="ac"><button class="ok">Garder</button><button data-x>Annuler</button></div>');
      var c = brancherThemes(l); [].forEach.call(pan.querySelectorAll('[data-i]'), function (b) { b.onclick = function () { n = +b.dataset.i; [].forEach.call(pan.querySelectorAll('[data-i]'), function (x) { x.setAttribute('aria-pressed', x === b); }); }; });
      pan.querySelector('.ok').onclick = function () { ranger(l, c, { id: d.k + '|' + d.u, t: d.t, n: n }, 'cg'); };
    }).catch(rate);
  }
  function bouton() {
    var p = document.querySelector('.fiche-pdf-bouton'), h = document.querySelector('.pg .hero-b, .hero-b'); if (!p && !h) return; style();
    var b = document.createElement('button'); b.type = 'button'; b.className = 'eg-bt'; b.textContent = 'Dans mon exemplier'; b.onclick = fiche; if (p) p.insertAdjacentElement('afterend', b); else h.appendChild(b);
  }

  /* ── Une phrase sélectionnée ── */
  function choisie() {
    var s = getSelection(); if (!s || s.isCollapsed || !s.rangeCount) return null;
    var x = s.toString().replace(/\s+/g, ' ').trim(), n = s.anchorNode, e = n && (n.nodeType === 1 ? n : n.parentElement); if (x.length < 20 || x.length > 1000 || !e) return null;
    if (e.closest('nav,footer,input,textarea,button,dialog,[contenteditable=true],#ecg-menu,.rv-ov')) return null;
    return { x: x, e: e, r: s.getRangeAt(0).getBoundingClientRect() };
  }
  function montrer() {
    var c = choisie(); if (!c) { if (puce) puce.hidden = true; return; } style();
    if (!puce) { puce = document.createElement('button'); puce.id = 'eg-puce'; puce.type = 'button'; puce.textContent = 'Garder dans mon exemplier'; puce.onpointerdown = function (e) { e.preventDefault(); }; puce.onclick = function () { var k = puce.c; puce.hidden = true; if (k) phrase(k); }; document.body.appendChild(puce); }
    puce.c = c; puce.hidden = false; var L = puce.offsetWidth, g = Math.max(10, Math.min(innerWidth - L - 10, c.r.left + c.r.width / 2 - L / 2)); puce.style.left = g + scrollX + 'px'; puce.style.top = c.r.bottom + scrollY + (matchMedia('(pointer: coarse)').matches ? 46 : 12) + 'px';
  }
  function titre() { var h = [].filter.call(document.querySelectorAll('h1'), function (x) { return x.offsetParent !== null; })[0]; return (h ? h.textContent : document.title.replace(/^.*?— /, '')).replace(/\s+/g, ' ').trim(); }
  function phrase(c) {
    attendre(); charger().then(function (X) {
      var en = CIVI || ACTU && ACTU[1] === 'en' && !!c.e.closest('#ap-en-section,[lang=en]'), mat = en ? 'en' : HGG ? 'hgg' : 'cg', mats = en ? ['en'] : ACTU ? ['cg', 'hgg'] : [mat];
      var d = X.D.filter(function (x) { return (x.u === CHEMIN) && x.k !== 'hgg' && x.k !== 'these'; })[0], l = proposer(X, ECGExemplier.lire(), mats), T = d && d.k !== 'chap' && d.k !== 'notion' ? d.t : titre(), src = d ? d.k === 'actu' ? 'Article, ' + d.s : d.s || 'Cours de philosophie' : 'ECG Prépa';
      if (T.length > 88) T = T.slice(0, 85).replace(/\s\S*$/, '') + '…';
      fenetre('<h2>Garder cet exemple</h2><p class="cit">' + t(c.x) + '</p><p class="lb">Qu’est-ce que ça prouve' + NB + '?</p><textarea id="eg-p" rows="2" maxlength="220" aria-label="Qu’est-ce que ça prouve ?" placeholder="' + (en ? 'une idée, en anglais' : 'une idée, en une phrase') + '"></textarea>' + choixThemes(l) + '<p class="lb">Source, remplie toute seule</p><p style="color:#f2efe8;font-size:16px">' + t(T) + '</p><div class="ac"><button class="ok">Garder</button><button data-x>Annuler</button></div>');
      var k = brancherThemes(l), z = pan.querySelector('#eg-p'); z.focus();
      pan.querySelector('.ok').onclick = function () { var p = z.value.trim(); if (!p) return z.focus(); ranger(l, k, { id: 'moi|' + Date.now(), moi: { t: T, s: src, p: p, f: c.x, u: CHEMIN, i: d && d.i || '' } }, mat); };
    }).catch(rate);
  }
  if (HUM) bouton();
  var tm; document.addEventListener('selectionchange', function () { clearTimeout(tm); tm = setTimeout(montrer, 350); });
})();
