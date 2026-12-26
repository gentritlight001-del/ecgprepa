/* Mon exemplier (mon-exemplier.html). Contenus : sujet/donnees.json (outils/mon-sujet.py) pour la culture générale et l'HGG,
   exemplier/donnees.json (outils/mon-exemplier.py) pour l'anglais. Classement : sujet/moteur.js. Sauvegarde : exemplier/carnet.js. */
(function () {
  'use strict';
  var app = document.getElementById('app'), CLE = 'ecg-exemplier-vue', NB = '\u00a0', M, IT = {}, X = { D: null, E: null, T: null }, S, ouv = null, vue = 'idees', edit = false, saut = {};
  var COUL = ['#e9dcc0', '#c9d8a8', '#f0b9a0', '#a9c8e0', '#f2cf6b', '#d5c0e0', '#b4d9cb', '#f1c4ce'];
  var MAT = [['cg', 'Culture générale'], ['hgg', 'HGG'], ['en', 'Anglais']];
  var TH = window.ECGExemplier.THEMES;
  function t(s) { return String(s == null ? '' : s).replace(/'/g, '’').replace(/ ([:;!?%»])/g, NB + '$1').replace(/« /g, '«' + NB).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function at(s) { return String(s).replace(/&/g, '&amp;').replace(/"/g, '&quot;'); }
  function tb(s) { return t(s).replace(/&lt;(\/?)b&gt;/g, '<$1b>'); }
  function $(s, r) { return (r || app).querySelector(s); }
  function $$(s, r) { return [].slice.call((r || app).querySelectorAll(s)); }
  function sans(s) { return String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function phr(s) { var l = String(s || '').split('\n').filter(Boolean); return l.length < 2 ? '<p class="ph">' + t(s) + '</p>' : '<ul class="ph faits">' + l.map(function (x) { return '<li>' + t(x).replace(/^([^:]{2,70}?)\u00a0:/, '<b>$1.</b>') + '</li>'; }).join('') + '</ul>'; }
  function noir(s) { return String(s).replace(/[.\s]+$/, ''); }

  /* ── Un exemple du site : { id, k, g (étiquette), t, s, i, u, v: [[ce que ça prouve, précision]], f (phrase), l (légende) } ── */
  function preparer() {
    X.D.forEach(function (d) {
      if (d.k === 'oeuvre' || d.k === 'auteur') pose(d, { g: d.k === 'auteur' ? 'Auteur' : d.g, s: d.k === 'auteur' ? d.s : d.s, v: d.idees, f: d.arg });
      else if (d.k === 'these') pose(d, { g: 'Auteur', v: [[d.a, '']], f: d.x });
      else if (d.k === 'actu') pose(d, { g: 'Actualité', v: [[d.arg, '']], f: d.acc });
      else if (d.k === 'dossier') pose(d, { g: 'Dossier', t: d.t.split(' : ')[0], v: [[d.arg, '']], f: d.acc });
      else if (d.k === 'hgg') pose(d, { g: 'Cours', v: [[d.a, '']], f: d.pts.map(function (p) { return noir(p[0]) + ' : ' + p[1]; }).join('\n') });
    });
  }
  function preparerAnglais() {
    Object.keys(X.E).forEach(function (k) { var e = X.E[k]; IT['en|' + k] = { id: 'en|' + k, k: 'en', g: e.c === 'us' ? 'États-Unis' : 'Royaume-Uni', c: e.c, t: e.t, s: e.q, i: e.i, l: e.l, ok: e.ok, an: e.an, u: e.u, v: [[e.p, e.pf]], f: e.f, r: e.r }; });
  }
  function pose(d, o) { var it = { id: d.k + '|' + d.u + (d.k === 'these' || d.k === 'hgg' ? '|' + d.t : ''), k: d.k, t: d.t, s: d.s, i: d.i, u: d.u, d: d }; for (var c in o) it[c] = o[c]; IT[it.id] = it; (d.items = d.items || []).push(it); }

  /* ── Sauvegarde : le carnet avec le compte (carnet.js), l'onglet ouvert dans ce navigateur ── */
  function lire() {
    var v = {}; try { v = JSON.parse(localStorage.getItem(CLE)) || {}; } catch (e) { /* stockage indisponible */ }
    S = { m: /^(cg|hgg|en)$/.test(v.m) ? v.m : 'cg', on: v.on || {}, t: window.ECGExemplier.lire() };
    var h = /^#(cg|hgg|en):(\w+)$/.exec(location.hash);      // arrivée depuis « Garder dans mon exemplier »
    if (h) { S.m = h[1]; S.t[h[1]].forEach(function (x, i) { if (x.id === h[2]) { S.on[h[1]] = i; ouv = x.ex.length - 1; if (h[1] === 'en') vue = 'liste'; } }); history.replaceState(null, '', location.pathname); }
  }
  function garder() { window.ECGExemplier.garder(S.t); garderVue(); }
  function garderVue() { try { localStorage.setItem(CLE, JSON.stringify({ m: S.m, on: S.on })); } catch (e) { /* stockage indisponible */ } }
  function themes() { return S.t[S.m]; }
  function theme() { var l = themes(); return l[Math.min(S.on[S.m] || 0, l.length - 1)]; }
  /* Ce qu'on affiche : l'exemple du site, plus ce que l'élève a choisi ou réécrit. */
  function vu(e) {
    var it = e.moi ? { g: 'À moi', t: e.moi.t, s: e.moi.s || '', u: e.moi.u, i: e.moi.i, v: [[e.moi.p, '']], f: e.moi.f, k: 'moi' } : IT[e.id] || { g: 'Retiré du site', t: e.t || 'Exemple', s: '', v: [[e.p || '', '']], f: e.f || '', k: 'moi' };
    var v = it.v[e.n || 0] || it.v[0], o = {}; for (var c in it) o[c] = it[c];
    if (e.idee) { o.p = e.idee[0]; o.pe = e.idee[1]; } else { o.p = v[0]; o.pe = v[1]; }
    if (e.p) { o.p = e.p; o.pe = ''; } if (e.f) o.f = e.f; return o;
  }

  /* ── Propositions, dans l'ordre d'utilité ── */
  var cache = {};
  function liste(m, q) {
    var c = m + q; if (cache[c]) return cache[c];
    if (m === 'en') {
      var w = sans(q).match(/[a-z0-9]{3,}/g) || [], stop = ' the and for that this with from are was has have not its their les des une dans pour '; w = w.filter(function (x) { return stop.indexOf(' ' + x + ' ') < 0; }).map(function (x) { return x.replace(/(ies|es|s)$/, ''); });
      return cache[c] = Object.keys(X.E).map(function (k) { var e = X.E[k], a = sans(e.t + ' ' + e.p + ' ' + e.pf), b = sans(e.f + ' ' + e.q), s = 0; w.forEach(function (x) { var r = new RegExp('\\b' + x); if (r.test(a)) s += 3; else if (r.test(b)) s += 1.5; }); return [s, IT['en|' + k]]; }).filter(function (x) { return x[0] > 1; }).sort(function (a, b) { return b[0] - a[0]; }).slice(0, 60).map(function (x) { return x[1]; });
    }
    var R = M.chercher(q).r, max = R.length ? R[0].s : 0, noms = {}, l = [], suite = [];
    R.forEach(function (x) {
      var d = x.d, ok = m === 'cg' ? /oeuvre|auteur|these|actu|dossier/.test(d.k) : /hgg|actu/.test(d.k); if (!ok || !d.items || x.s < Math.max(1, max * (d.k === 'actu' || d.k === 'dossier' ? .4 : .28))) return;
      if (d.k === 'these' || d.k === 'auteur') { var n = sans(d.t).split(' ').pop(); if (noms[n]) return; noms[n] = 1; }
      l.push(d.items[0]); suite = suite.concat(d.items.slice(1));
    });
    return cache[c] = l.concat(suite);
  }
  function famille(it) { return it.k === 'these' ? 'auteur' : it.k; }
  function prevus(th) { return S.m === 'en' && th.k && X.T ? X.T.filter(function (x) { return x.n === th.k; })[0] || null : null; }
  function idsPrevus(P) { var r = []; P.idees.forEach(function (i) { [2, 3].forEach(function (c) { i[c].forEach(function (k, n) { r.push([n, 'en|' + k, i]); }); }); }); return r.sort(function (a, b) { return a[0] - b[0]; }); }
  function reste(th) {
    var a = {}, P = prevus(th); th.ex.forEach(function (e) { a[e.id] = 1; });
    var l = P ? idsPrevus(P).map(function (x) { return IT[x[1]]; }) : liste(S.m, th.q); return l.filter(function (x) { return x && !a[x.id]; });
  }
  function ideeDe(th, id) { var P = prevus(th), r = null; if (P) idsPrevus(P).forEach(function (x) { if (x[1] === id) r = [x[2][0], x[2][1]]; }); return r; }
  /* Ce qui manque au thème : [phrase, propositions] */
  function manque(th) {
    var l = reste(th), a = {}, ordre, nom; if (!l.length) return null;
    th.ex.forEach(function (e) { var v = vu(e); if (v) a[S.m === 'en' ? v.c : famille(v)] = 1; });
    if (S.m === 'en') { ordre = ['uk', 'us']; nom = { uk: 'exemple <b>britannique</b>', us: 'exemple <b>américain</b>' }; } else if (S.m === 'hgg') { ordre = ['hgg', 'actu']; nom = { hgg: 'exemple <b>du cours</b>', actu: 'fait <b>d’actualité</b>' }; } else { ordre = ['oeuvre', 'auteur', 'actu', 'dossier']; nom = { oeuvre: 'une <b>œuvre</b>', auteur: 'un <b>auteur</b>', actu: 'un <b>fait d’actualité</b>', dossier: 'un <b>fait historique</b>' }; }
    for (var i = 0; i < ordre.length; i++) if (!a[ordre[i]]) { var c = l.filter(function (x) { return (S.m === 'en' ? x.c : famille(x)) === ordre[i]; }); if (c.length) return ['Il te manque ' + (S.m === 'cg' ? '' : 'un ') + nom[ordre[i]] + ' sur ce thème.', c]; }
    return ['Tu pourrais aussi prendre\u00a0:', l];
  }
  function trois(m, q, k) {
    var g = S.m, th = { q: q, k: k, ex: [] }, r = []; S.m = m;
    if (k) { var I = X.T.filter(function (x) { return x.n === k; })[0].idees; [[0, 2], [1, 3], [2, 2]].forEach(function (p) { var i = I[p[0]], id = i && (i[p[1]][0] || i[5 - p[1]][0]); if (id) r.push({ id: 'en|' + id }); }); }
    else { var l = liste(m, q), pris = {}; (m === 'cg' ? ['oeuvre', 'auteur', 'actu'] : m === 'hgg' ? ['hgg', 'hgg', 'actu'] : ['en', 'en', 'en']).forEach(function (f) { var x = l.filter(function (y) { return !pris[y.id] && famille(y) === f; })[0] || l.filter(function (y) { return !pris[y.id]; })[0]; if (x) { pris[x.id] = 1; r.push({ id: x.id }); } }); }
    r.forEach(function (e) { ajuster(th, e); }); S.m = g; return r;
  }
  function ajuster(th, e) { if (IT[e.id]) e.t = IT[e.id].t; var i = ideeDe(th, e.id); if (i) e.idee = i; return e; }

  /* ── Images ── */
  function im(it, cl, tout) { var po = /auteur|these/.test(it.k) ? ' po' : ''; return '<span class="' + cl + po + '">' + (it.i && (tout || it.k !== 'en' || it.ok) ? '<img src="' + adr(it.i) + '" alt="" loading="lazy" decoding="async">' : t(it.an || (it.k === 'moi' ? '✎' : (it.t.match(/\d{4}/) || [it.t.charAt(0)])[0]))) + '</span>'; }
  function images() { /* chargées par le navigateur */ }
  function adr(p) { return encodeURI(p).replace(/'/g, '%27'); }

  /* ── Écrans ── */
  function tete(actions) { return '<div class="haut"><h1>Mon exemplier</h1><div>' + (actions || '') + '</div></div><div class="mat" role="group" aria-label="Matière">' + MAT.map(function (m) { return '<button data-m="' + m[0] + '" aria-pressed="' + (m[0] === S.m) + '">' + m[1] + '</button>'; }).join('') + '</div>'; }
  function communs() { $$('.mat button').forEach(function (b) { b.onclick = function () { S.m = b.dataset.m; ouv = null; edit = false; dessiner(); }; }); }
  function dessiner() {
    document.body.className = ''; garderVue();
    if (S.m === 'en' && !X.E) {
      app.innerHTML = '<div class="tout">' + tete() + '<p style="color:#c4c0b6">Un instant…</p></div>'; communs();
      donnees('exemplier/donnees.json').then(function (x) { if (!X.E) { X.E = x.E; X.T = x.T; preparerAnglais(); cache = {}; } if (S.m === 'en') dessiner(); }).catch(panne); return;
    }
     if (!themes().length) premier(); else carnet(); }

  function premier() {
    var L = S.m === 'en' ? X.T.map(function (x) { return [x.n, '', x.n]; }) : TH[S.m], choix = {}, pris = {};
    var fig = L.map(function (x) { var l = (S.m === 'en' ? idsPrevus(X.T.filter(function (y) { return y.n === x[2]; })[0]).map(function (y) { return IT[y[1]]; }) : liste(S.m, x[1])).filter(function (y) { return y.i && !pris[y.i]; }), o = S.m === 'cg' ? l.filter(function (y) { return y.k === 'oeuvre' && y.g !== 'Musique' && !/Colonne/.test(y.t); }) : l; var y = S.m === 'en' ? IT['en|' + X.T.filter(function (y) { return y.n === x[2]; })[0].c] : o[0] || l[0]; if (y) pris[y.i] = 1; return y; });
    app.innerHTML = '<div class="tout prem">' + tete() + '<h1>Choisis tes premiers thèmes, on y met déjà trois exemples.</h1><p>' + (S.m === 'en' ? 'Des faits britanniques et américains, avec la phrase en anglais. Tu gardes, tu changes ou tu jettes.' : S.m === 'hgg' ? 'Des exemples du cours et un fait d’actualité. Tu gardes, tu changes ou tu jettes.' : 'Une œuvre, un auteur, un fait d’actualité. Tu gardes, tu changes ou tu jettes.') + '</p><div class="gth">' +
      L.map(function (x, n) { return '<button class="th" data-n="' + n + '" aria-pressed="false">' + (fig[n] ? '<img src="' + adr(fig[n].i) + '" alt="" loading="lazy" decoding="async">' : '') + '<i>✓</i><span>' + t(x[0]) + '</span></button>'; }).join('') + '</div><div class="bas"><span id="nb">Choisis-en autant que tu veux.</span><button class="bt" id="go" disabled>Ouvrir mon exemplier</button></div></div>';
    communs(); images();
    $('.prem .haut h1').remove(); $('.prem .haut').remove();
    $$('.th').forEach(function (b) { b.onclick = function () { var n = b.dataset.n; if (choix[n]) delete choix[n]; else choix[n] = 1; b.setAttribute('aria-pressed', !!choix[n]); var c = Object.keys(choix).length; $('#go').disabled = !c; $('#nb').textContent = c ? c + (c > 1 ? ' thèmes, ' : ' thème, ') + c * 3 + ' exemples pour commencer' : 'Choisis-en autant que tu veux.'; }; });
    $('#go').onclick = function () { Object.keys(choix).forEach(function (n) { var x = L[n]; themes().push({ n: x[0], q: x[1], k: x[2], ex: trois(S.m, x[1], x[2]) }); }); S.on[S.m] = 0; garder(); dessiner(); window.scrollTo(0, 0); };
  }

  function carnet() {
    var th = theme(), P = prevus(th), parIdees = P && vue === 'idees', n = themes().reduce(function (a, x) { return a + x.ex.length; }, 0);
    app.innerHTML = '<div class="tout">' + tete('<button class="bt g" id="imp"' + (th.ex.length ? '' : ' disabled') + '>Imprimer</button><button class="bt" id="tes"' + (n ? '' : ' disabled') + '>Me tester</button>') +
      '<div class="livre"><nav class="ongs" aria-label="Thèmes">' + themes().map(function (x, i) { return '<button class="ong" style="--c:' + COUL[i % COUL.length] + '" data-n="' + i + '" aria-current="' + (x === th) + '"><span>' + t(x.n) + '</span><span>' + x.ex.length + '</span></button>'; }).join('') + '<button class="ong plus" id="nt">Nouveau thème</button></nav>' + (parIdees ? idees(th, P) : double(th, P)) + '</div>' + (window.ECGExemplier.membre() ? '' : '<p class="cpt">Ton exemplier est gardé sur cet appareil seulement. <a href="login.html?next=%2Fmon-exemplier.html#inscription">Crée ton compte gratuit</a> pour le retrouver partout.</p>') + '</div>';
    communs(); images();
    $$('.ong[data-n]').forEach(function (b) { b.onclick = function () { S.on[S.m] = +b.dataset.n; ouv = null; edit = false; garderVue(); carnet(); }; });
    var ac = $('.ong[aria-current=true]'), og = $('.ongs'); if (og.scrollWidth > og.clientWidth) og.scrollLeft = ac.offsetLeft - 40;
    $('#nt').onclick = nouveau; $('#imp').onclick = imprimer; $('#tes').onclick = tester;
    $$('.vues button').forEach(function (b) { b.onclick = function () { vue = b.dataset.v; ouv = null; carnet(); }; });
    $$('[data-aj]').forEach(function (b) { b.onclick = function () { ajouter(th, b.dataset.aj); }; });
    $$('[data-au]').forEach(function (b) { b.onclick = function () { saut[b.dataset.au] = (saut[b.dataset.au] || 0) + 1; carnet(); }; });
    $$('[data-ch]').forEach(function (b) { b.onclick = function () { catalogue(th); }; });
    $$('[data-o]').forEach(function (b) { b.onclick = function () { ouv = +b.dataset.o; edit = false; if (parIdees) vue = 'liste'; carnet(); if (innerWidth <= 860) { $('.livre').classList.add('ouvert'); window.scrollTo(0, 0); } }; });
    if (!parIdees) page(th);
  }
  function vues(P) { return P ? '<div class="vues"><button data-v="idees" aria-pressed="' + (vue === 'idees') + '">Par idées</button><button data-v="liste" aria-pressed="' + (vue === 'liste') + '">Liste</button></div>' : ''; }
  function propose(m, cle, court) {
    if (!m) return ''; var l = m[1], it = l[(saut[cle] || 0) % l.length];
    return '<div class="prop"><p>' + m[0] + '</p><div>' + im(it, 'vi') + '<span><b class="fr">' + t(it.t) + '</b><span>' + t(it.v[0][0]) + '</span></span></div><div class="acte"><button class="bt n" data-aj="' + at(it.id) + '">Ajouter</button>' + (l.length > 1 ? '<button class="bt g" data-au="' + at(cle) + '">Une autre</button>' : '') + '</div></div>';
  }
  function double(th, P) {
    if (ouv == null || ouv >= th.ex.length) ouv = 0;
    return '<div class="pages"><section class="pg g1"><div class="pt"><h2>' + t(th.n) + '</h2>' + vues(P) + '</div>' + (th.ex.length ? '' : '<p style="color:#5c5340">Ce thème est vide. Prends un exemple du site, ou écris le tien.</p>') +
      th.ex.map(function (e, i) { var v = vu(e); if (!v) return ''; return '<button class="li" data-o="' + i + '" aria-current="' + (i === ouv) + '">' + im(v, 'vi') + '<span><span class="l1"><b>' + t(v.t) + '</b><small>' + t(v.g) + '</small></span><em>' + t(v.p) + '</em></span></button>'; }).join('') +
      '<button class="chercher" data-ch="1">Chercher un autre exemple</button><div class="esp"></div>' + propose(manque(th), S.m + th.n) + '</section><section class="pg g2"></section></div>';
  }
  function detail(v) { return im(v, 'gr', 1) + (v.l ? '<p class="leg">' + t(v.l) + '</p>' : ''); }
  function page(th) {
    var g = $('.g2'), e = th.ex[ouv], v = e && vu(e); if (!v) { g.innerHTML = '<p class="videp">Ton exemple s’ouvrira ici.</p>'; return; }
    var P = prevus(th), long = v.p.length > 95, h = '<button class="retour">‹ ' + t(th.n) + '</button>' + (v.k === 'moi' && !v.i ? '' : detail(v)) + '<p class="src"><b>' + t(v.t) + '</b>' + (v.s ? ', ' + t(v.s) : '') + '</p><h3>Ce que ça prouve</h3>';
    if (edit) h += '<textarea class="ed" id="ep" rows="2" aria-label="Ce que ça prouve">' + t(v.p) + '</textarea>'; else { h += '<p class="pr' + (long ? ' long' : '') + '">' + t(noir(v.p)) + '.</p>' + (v.pe ? '<p class="ex">' + t(v.pe) + '</p>' : ''); }
    if (!edit && !e.p && v.v.length > 1) h += '<div class="idees" aria-label="Il peut aussi prouver">' + v.v.map(function (x, i) { return i === (e.n || 0) ? '' : '<button data-i2="' + i + '">Plutôt\u00a0: ' + t(noir(x[0])) + '</button>'; }).join('') + '</div>';
    h += '<h3>' + (/actu|dossier/.test(v.k) ? 'Pour commencer une introduction' : v.k === 'hgg' && !e.f ? 'Les faits pour le prouver' : 'La phrase pour ta copie') + '</h3>' + (edit ? '<textarea class="ed" id="ef" rows="5" aria-label="La phrase pour ta copie">' + t(v.f) + '</textarea>' : phr(v.f));
    if (v.r && !edit) h += '<h3>Le fait précis</h3><p style="margin-top:3px">' + tb(v.r) + '</p>';
    if (edit) h += '<div class="acte"><button class="bt n" id="ok">Enregistrer</button>' + (e.p || e.f ? '<button class="bt g" id="orig">Revenir au texte du site</button>' : '') + '</div>';
    else {
      h += '<h3>Ma note</h3><textarea class="note" rows="1" placeholder="une idée à toi, un lien avec un autre exemple" aria-label="Ma note">' + t(e.note || '') + '</textarea>';
      if (P) h += '<h3>Des mots pour ce sujet</h3><ul class="mots">' + P.mots.slice((ouv * 3) % 6, (ouv * 3) % 6 + 3).map(function (m) { return '<li><span><b>' + t(m[0]) + '</b> ' + t(m[1]) + '</span></li>'; }).join('') + '</ul>';
    }
    h += '<div class="pied"><div>' + (v.u ? '<a href="' + adr(v.u) + '">' + ({ hgg: 'Ouvrir le chapitre', actu: 'Ouvrir l’article', dossier: 'Ouvrir le dossier', these: 'Ouvrir le cours', moi: 'Ouvrir la page' }[v.k] || 'Ouvrir la fiche') + '</a>' : '') + '<button id="mod">' + (edit ? 'Annuler' : 'Modifier') + '</button>' + (themes().length > 1 ? '<button id="ran">Ranger ailleurs</button>' : '') + '<button class="ret">Retirer</button></div></div>';
    g.innerHTML = h; images(g);
    $('.retour', g).onclick = function () { $('.livre').classList.remove('ouvert'); };
    var z = $('.note', g); if (z) { var haut = function () { z.style.height = 'auto'; z.style.height = z.scrollHeight + 'px'; }; haut(); z.oninput = function () { haut(); e.note = z.value; garder(); }; }
    $$('[data-i2]', g).forEach(function (b) { b.onclick = function () { e.n = +b.dataset.i2; garder(); redessine(); }; });
    $('#mod', g).onclick = function () { edit = !edit; page(th); };
    if (edit) { $('#ok', g).onclick = function () { var a = $('#ep', g).value.trim(), b = $('#ef', g).value.trim(); if (e.moi) { if (a) e.moi.p = a; e.moi.f = b; } else { if (a && a !== t(v.p)) e.p = a; if (b && b !== t(v.f)) e.f = b; } edit = false; garder(); redessine(); }; if ($('#orig', g)) $('#orig', g).onclick = function () { delete e.p; delete e.f; edit = false; garder(); redessine(); }; }
    if ($('#ran', g)) $('#ran', g).onclick = function () { fen('<h2>Ranger dans quel thème ?</h2><div class="sug">' + themes().map(function (x, i) { return x === th ? '' : '<button data-r="' + i + '">' + t(x.n) + '</button>'; }).join('') + '</div>', function (f) { $$('[data-r]', f).forEach(function (b) { b.onclick = function () { var c = themes()[+b.dataset.r]; th.ex.splice(ouv, 1); delete e.idee; c.ex.push(ajuster(c, e)); ouv = null; garder(); f.close(); carnet(); }; }); }); };
    $('.ret', g).onclick = function () { var p = ouv; th.ex.splice(p, 1); ouv = null; garder(); carnet(); oops('« ' + v.t.slice(0, 30) + ' » retiré', function () { th.ex.splice(p, 0, e); ouv = p; garder(); carnet(); }); };
  }
  function redessine() { var o = $('.livre').classList.contains('ouvert'), y = window.scrollY; carnet(); if (o) $('.livre').classList.add('ouvert'); window.scrollTo(0, y); }
  function idees(th, P) {
    var place = {}, h = '', PAYS = ['', '', 'Royaume-Uni', 'États-Unis'];
    P.idees.forEach(function (I, n) {
      h += '<div class="id0"><i>' + (n + 1) + '</i><b>' + t(I[0]) + '</b><p>' + t(I[1]) + '</p></div>';
      [2, 3].forEach(function (c) {
        h += '<div data-p="' + PAYS[c] + '">'; var dedans = 0;
        th.ex.forEach(function (e, i) { var v = vu(e); if (!v || I[c].indexOf(e.id.replace('en|', '')) < 0) return; dedans++; place[i] = 1; h += '<button class="ca" data-o="' + i + '">' + im(v, 'gr') + '<b>' + t(v.t) + '</b><em>' + t(v.f) + '</em></button>'; });
        var l = I[c].filter(function (k) { return !th.ex.some(function (e) { return e.id === 'en|' + k; }); });
        if (!dedans && l.length) { var cle = th.n + n + c, it = IT['en|' + l[(saut[cle] || 0) % l.length]]; h += '<div class="vide">Le site te propose <b>' + t(it.t) + '</b>.<br>' + t(it.f) + '<div class="acte"><button class="bt n" data-aj="' + it.id + '">Ajouter</button>' + (l.length > 1 ? '<button class="bt g" data-au="' + at(cle) + '">Une autre</button>' : '') + '</div></div>'; } else if (!dedans) h += '<p class="rien">Rien sur le site pour l’instant.</p>';
        h += '</div>';
      });
    });
    var hors = th.ex.map(function (e, i) { return place[i] ? null : [vu(e), i]; }).filter(function (x) { return x && x[0]; });
    if (hors.length) h += '<div class="id0"><b>Tes autres exemples</b></div><div style="grid-column:span 2">' + hors.map(function (x) { return '<button class="li" style="width:100%;margin:0" data-o="' + x[1] + '">' + im(x[0], 'vi') + '<span><span class="l1"><b>' + t(x[0].t) + '</b><small>' + t(x[0].g) + '</small></span><em>' + t(x[0].p) + '</em></span></button>'; }).join('') + '</div>';
    return '<div class="pages une"><section class="pg"><div class="pt"><h2>' + t(th.n) + '</h2>' + vues(P) + '</div><div class="ids"><span class="tp"></span><span class="tp">Royaume-Uni</span><span class="tp">États-Unis</span>' + h + '</div><button class="chercher" data-ch="1">Chercher un autre exemple</button></section></div>';
  }
  function ajouter(th, id) { var e = ajuster(th, { id: id }); th.ex.push(e); ouv = th.ex.length - 1; garder(); carnet(); oops('Ajouté dans ' + th.n, function () { th.ex = th.ex.filter(function (x) { return x !== e; }); ouv = null; garder(); carnet(); }); }

  /* ── Fenêtres ── */
  function fen(html, suite) { var f = document.createElement('dialog'); f.className = 'fen'; f.innerHTML = '<button class="x" aria-label="Fermer">✕</button>' + html; document.body.appendChild(f); f.showModal(); f.querySelector('.x').onclick = function () { f.close(); }; f.onclick = function (e) { if (e.target === f) { var r = f.getBoundingClientRect(); if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) f.close(); } }; f.onclose = function () { f.remove(); }; suite(f); return f; }
  function catalogue(th) {
    fen('<h2>Ajouter dans « ' + t(th.n) + ' »</h2><input type="search" aria-label="Chercher un exemple" placeholder="' + (S.m === 'en' ? 'Un mot en anglais : strike, police, Trump' : S.m === 'hgg' ? 'Un lieu, un pays, une notion' : 'Une œuvre, un auteur, une notion') + '"><button class="chercher">Écrire un exemple à moi</button><div class="res"></div>', function (f) {
      var z = $('input', f), r = $('.res', f), m = {}; th.ex.forEach(function (e) { m[e.id] = 1; });
      function voir() { var q = z.value.trim(), l = q.length > 2 ? parNom(q).concat(liste(S.m, q)) : reste(th), d = {}; l = l.filter(function (x) { return d[x.id] || m[x.id] === 1 && q.length < 3 ? 0 : d[x.id] = 1; }).slice(0, 30);
        r.innerHTML = l.map(function (x) { return '<div class="r">' + im(x, 'vi') + '<span><b>' + t(x.t) + '</b><small>' + t(x.g) + (x.s && x.k !== 'hgg' ? ', ' + t(x.s) : '') + '</small><em>' + t(x.v[0][0]) + '</em></span><button class="bt n" data-id="' + at(x.id) + '"' + (m[x.id] ? ' disabled>Déjà là' : '>Ajouter') + '</button></div>'; }).join('') || '<p style="padding:20px 0">Rien trouvé. Essaie un autre mot, ou écris ton exemple.</p>'; images(r);
        $$('[data-id]', r).forEach(function (b) { b.onclick = function () { m[b.dataset.id] = 1; th.ex.push(ajuster(th, { id: b.dataset.id })); ouv = th.ex.length - 1; garder(); b.disabled = true; b.textContent = 'Ajouté'; carnet(); }; }); }
      var tm; z.oninput = function () { clearTimeout(tm); tm = setTimeout(voir, 180); }; voir();
      $('.chercher', f).onclick = function () { f.close(); mien(th); };
    });
  }
  function parNom(q) { var s = sans(q); return Object.keys(IT).map(function (k) { return IT[k]; }).filter(function (x) { return (S.m === 'en' ? x.k === 'en' : S.m === 'hgg' ? /hgg|actu/.test(x.k) : /oeuvre|auteur|these|actu|dossier/.test(x.k)) && (sans(x.t).indexOf(s) >= 0 || x.k !== 'en' && x.k !== 'hgg' && sans(x.s || '').indexOf(s) >= 0); }).slice(0, 12); }
  function mien(th) {
    fen('<h2>Un exemple à toi</h2><label>L’exemple<input id="a" maxlength="90" placeholder="Une œuvre, un fait, un chiffre"></label><label>Ce que ça prouve<input id="b" maxlength="180" placeholder="En une phrase"></label><label>La phrase pour ta copie<textarea id="c" rows="3"></textarea></label><label>D’où ça vient<input id="d" maxlength="120" placeholder="Ton prof, un livre, un article"></label><div class="acte"><button class="bt n" id="k">Garder</button></div>', function (f) {
      $('#k', f).onclick = function () { var a = $('#a', f).value.trim(), b = $('#b', f).value.trim(); if (!a) return $('#a', f).focus(); if (!b) return $('#b', f).focus(); th.ex.push({ id: 'moi|' + Date.now(), moi: { t: a, p: b, f: $('#c', f).value.trim(), s: $('#d', f).value.trim() } }); ouv = th.ex.length - 1; if (S.m === 'en') vue = 'liste'; garder(); f.close(); carnet(); };
    });
  }
  function nouveau() {
    var L = (S.m === 'en' ? X.T.map(function (x) { return [x.n, '', x.n]; }) : TH[S.m]).filter(function (x) { return !themes().some(function (y) { return y.n === x[0]; }); });
    fen('<h2>Nouveau thème</h2><label>Écris le tien<input id="a" maxlength="40" placeholder="' + (S.m === 'en' ? 'police, religion, Trump' : S.m === 'hgg' ? 'l’Afrique, le nucléaire' : 'le rire, la peur, l’enfance') + '"></label><p id="nb" style="margin-top:10px;color:#5c5340;min-height:25px"></p><div class="acte"><button class="bt n" id="k">Créer</button></div>' + (L.length ? '<p style="margin-top:26px;font-weight:600">Ou prends-en un tout prêt</p><div class="sug">' + L.map(function (x, i) { return '<button data-n="' + i + '">' + t(x[0]) + '</button>'; }).join('') + '</div>' : ''), function (f) {
      function cree(n, q, k) { themes().push({ n: n, q: q, k: k, ex: trois(S.m, q, k) }); S.on[S.m] = themes().length - 1; ouv = null; garder(); f.close(); carnet(); }
      var z = $('#a', f); z.oninput = function () { var q = z.value.trim(), c = q.length > 2 ? liste(S.m, q).length : 0; $('#nb', f).textContent = q.length < 3 ? '' : c ? 'Le site a ' + (c > 40 ? 'plus de 40' : c) + (c > 1 ? ' exemples' : ' exemple') + ' sur ce thème.' : 'Le site n’a rien là-dessus, tu écriras tes exemples.'; };
      $('#k', f).onclick = function () { var q = z.value.trim(); if (!q) return z.focus(); cree(q.charAt(0).toUpperCase() + q.slice(1), q); };
      z.onkeydown = function (e) { if (e.key === 'Enter') $('#k', f).click(); };
      $$('[data-n]', f).forEach(function (b) { b.onclick = function () { var x = L[+b.dataset.n]; cree(x[0], x[1], x[2]); }; });
    });
  }
  var tO; function oops(m, f) { clearTimeout(tO); var o = document.querySelector('.oops'); if (o) o.remove(); o = document.createElement('div'); o.className = 'oops'; o.setAttribute('role', 'status'); o.innerHTML = t(m) + '<button>Annuler</button>'; o.lastChild.onclick = function () { o.remove(); f(); }; document.body.appendChild(o); tO = setTimeout(function () { o.remove(); }, 5000); }

  /* ── Me tester : l'idée d'abord, l'exemple ensuite. Ce qui n'est pas su revient à la fin. ── */
  function tester() {
    var z = document.querySelector('.oops'); if (z) z.remove();
    var th = theme(), l = th.ex.filter(vu), ok = 0, n = 0, faits = {}; if (!l.length) return; l = l.map(function (e) { return [e.ok || 0, Math.random(), e]; }).sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; }).map(function (x) { return x[2]; }); var tot = l.length, c = COUL[(S.on[S.m] || 0) % COUL.length], en = S.m === 'en';
    function haut() { return '<div class="l"><button id="q">Quitter</button><span>' + t(th.n) + '</span><span>' + Math.min(n + 1, tot) + ' / ' + tot + '</span></div>'; }
    function quitter() { $('#q').onclick = dessiner; }
    function question() {
      if (!l.length) { app.innerHTML = '<div class="test" style="--c:' + c + '"><div class="in"><div class="q"><h1>' + (ok === tot ? 'Tu avais ' + (tot > 1 ? 'les ' + tot + ' exemples' : 'ton exemple') + '.' : ok + ' sur ' + tot + ' du premier coup.') + '</h1><p>' + (ok === tot ? 'Ajoute-en un nouveau, ou passe à un autre thème.' : 'Les autres te seront demandés en premier la prochaine fois.') + '</p></div><div class="b"><button class="bt n" id="q">Revenir à mon exemplier</button></div></div></div>'; quitter(); garder(); return; }
      var e = l[0], v = vu(e), p = noir(v.p), cur = !!(en && e.idee && !e.p);
      app.innerHTML = '<div class="test" style="--c:' + c + '"><div class="in">' + haut() + '<div class="q"><p>' + (cur ? 'Give an example to show that' : en ? 'Which example proves this?' : 'Quel exemple peut le prouver ?') + '</p><h1' + (p.length > 90 ? ' class="long"' : '') + '>' + t(cur ? p.charAt(0).toLowerCase() + p.slice(1) : p) + '.</h1><p>' + (en ? 'Say it out loud, in one full sentence.' : 'Dis-le à voix haute, en une phrase entière.') + '</p></div><div class="b"><button class="bt n" id="v">' + (en ? 'Show my example' : 'Voir mon exemple') + '</button></div></div></div>';
      window.scrollTo(0, 0); quitter(); $('#v').onclick = function () { reponse(e, v); }; $('#v').focus({ preventScroll: true });
    }
    function reponse(e, v) {
      app.innerHTML = '<div class="test rep"><div class="in">' + haut() + '<div class="d">' + im(v, 'gr') + '<div><h1>' + t(v.t) + '</h1><p style="color:#6a614d">' + t(v.s) + '</p>' + phr(v.f) + (e.note ? '<p class="nt">' + t(e.note) + '</p>' : '') + '</div></div><div class="b"><button class="bt" id="o" style="background:#1f4d2b;color:#fff">Je l’avais</button><button class="bt g" id="p">Pas encore, redemande-le</button></div></div></div>';
      images(); window.scrollTo(0, 0); quitter();
      $('#o').onclick = function () { l.shift(); if (!faits[e.id]) { ok++; e.ok = (e.ok || 0) + 1; } faits[e.id] = 1; n++; garder(); question(); };
      $('#p').onclick = function () { faits[e.id] = 1; e.ok = 0; l.push(l.shift()); garder(); question(); };
    }
    question();
  }
  function imprimer() {
    var th = theme(), l = th.ex.map(function (e) { return [e, vu(e)]; }).filter(function (x) { return x[1]; }), d = document.querySelector('.papier') || document.body.appendChild(document.createElement('div')); d.className = 'papier';
    d.innerHTML = '<div class="t"><h1>' + t(th.n) + '</h1><small>Mon exemplier, ecg-prepa.fr</small></div>' + l.map(function (x) { var v = x[1]; return '<div class="e">' + im(v, 'vi') + '<div><b>' + t(noir(v.p)) + '</b><small>' + t(v.t) + (v.s ? ', ' + t(v.s) : '') + '</small>' + phr(v.f) + (x[0].note ? '<div class="nt">' + t(x[0].note) + '</div>' : '') + '</div></div>'; }).join('') + '<div class="lg"><small>À ajouter à la main</small><i></i><i></i><i></i><i></i></div>';
    var A = $$('img', d).map(function (i) { i.loading = 'eager'; return i.complete ? 1 : new Promise(function (f) { i.onload = i.onerror = f; setTimeout(f, 4000); }); });
    Promise.all(A).then(function () { window.print(); });
  }

  function donnees(u) { return fetch(u, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw 0; return r.json(); }); }
  function panne() { app.innerHTML = '<div class="attente"><p>La page n’a pas pu se charger. Vérifie ta connexion.</p><button type="button" class="bt" onclick="location.reload()">Réessayer</button></div>'; }
  function relire() { if (!S || document.querySelector('.test, dialog.fen[open]') || edit || document.activeElement && document.activeElement.classList.contains('note')) return; S.t = window.ECGExemplier.lire(); dessiner(); }
  function debut() {
    app.innerHTML = '<div class="attente"><p>Un instant…</p></div>';
    donnees('sujet/donnees.json').then(function (D) {
      X.D = D; M = window.MonSujet(D); preparer(); lire(); dessiner();
      window.ECGFlashSync.surChangement(relire); window.ECGFlashSync.synchroniser();
    }).catch(panne);
  }
  debut(); document.addEventListener('ecg:pret', function () { if (S) { relire(); window.ECGFlashSync.synchroniser(); } });
})();
