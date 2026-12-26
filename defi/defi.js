/* Le défi du jour : defi.html (jeu, résultat) et defi-classement.html (<body data-page="classement">).
   Tout vient de la base (supabase/defi.sql) : une question à la fois, corrigée par le serveur. Rien ne permet de lire une
   réponse avant d'avoir joué. Types de question et format des données : voir CLAUDE.md, « Défi du jour ».
   Une forme de question = une entrée de FORMES : { jouer(q, zone, valider), corriger(q, r, zone) }. */
(function () {
  'use strict';
  var A = window.ECGAuth, app = document.getElementById('app'), NB = '\u00a0', ENCRE = '#17130a';
  var COULEURS = { 'L’Humanité': '#8fc47a', 'HGG': '#d9a441', 'ESH': '#58b7a8', 'Maths': '#6f9fe0', 'Philosophie': '#b99ae0', 'Anglais': '#e8877a', 'Espagnol': '#ef9a5a', 'Allemand': '#e6c84f', 'Culture générale': '#e79ab8', 'Actualité': '#c3c8d0' };
  var E = null;   // état du jour (defi_etat)

  /* ─── Outils ─── */
  function t(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function insec(s) { return s.replace(/ ([:;!?%»])/g, NB + '$1').replace(/« /g, '«' + NB); }
  function tex(s, bloc) { return window.katex ? window.katex.renderToString(s, { throwOnError: false, displayMode: !!bloc }) : t(s); }
  /* Texte des questions : **gras**, _italique_, \( formule \). */
  function f(s) {
    return String(s == null ? '' : s).split(/(\\\(.*?\\\))/).map(function (x, i) {
      if (i % 2) return tex(x.slice(2, -2));
      return insec(t(x)).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/(^|[\s(«\u00a0’'])_(.+?)_(?=$|[\s).,;:!?»\u00a0])/g, '$1<i>$2</i>');
    }).join('');
  }
  function nf(n) { return Number(n).toLocaleString('fr-FR').replace(/\u202f/g, NB); }
  function el(html) { var d = document.createElement('div'); d.innerHTML = html; return d.firstElementChild; }
  function $(s, r) { return (r || app).querySelector(s); }
  function $$(s, r) { return [].slice.call((r || app).querySelectorAll(s)); }
  function coul(m) { return COULEURS[m] || '#d9a441'; }
  function pts(n) { return nf(n) + NB + 'point' + (n > 1 ? 's' : ''); }
  function eme(n) { return n + (n === 1 ? 'er' : 'e'); }
  function dateFr(j) { return new Date(j + 'T12:00:00').toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' }).replace(' 1 ', ' 1er '); }
  function img(o, cls) {
    /* { src, alt, cadre: [x, y, largeur, hauteur] en fraction de l'image, ratio } : cadre = un détail de l'image. */
    if (!o) return '';
    if (!o.cadre) return '<img class="' + (cls || 'image') + '" src="' + t(o.src) + '" alt="' + t(o.alt || '') + '"' + (o.ratio ? ' style="aspect-ratio:' + (+o.ratio) + '"' : '') + '>';
    var c = o.cadre;
    return '<div class="cadre" style="aspect-ratio:' + (+o.ratio || 1.4) + '"><img src="' + t(o.src) + '" alt="' + t(o.alt || '') + '" style="width:' + 100 / c[2] + '%;left:' + -100 * c[0] / c[2] + '%;top:' + -100 * c[1] / c[3] + '%"></div>';
  }
  function script(src) {
    return new Promise(function (ok, non) { var s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = non; document.head.appendChild(s); });
  }
  function besoins(q) {
    var l = [], j = JSON.stringify(q);
    if (q.type === 'carte' && !window.MONDE) l.push(script('defi/monde.js'));
    if ((q.type === 'erreur' || j.indexOf('\\\\(') !== -1) && !window.katex) {
      var c = document.createElement('link'); c.rel = 'stylesheet'; c.href = 'https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css'; document.head.appendChild(c);
      l.push(script('https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js').catch(function () { /* formules en texte */ }));
    }
    return Promise.all(l);
  }
  function rpc(nom, args) {
    return A.client().then(function (c) { return c.rpc(nom, args || {}); }).then(function (r) {
      if (r.error) throw r.error;
      if (r.data && r.data.erreur) { var e = new Error(r.data.erreur); e.code = r.data.erreur; throw e; }
      return r.data;
    });
  }
  function poser(html, jeu, c) {
    document.body.classList.toggle('jeu', !!jeu);
    if (jeu) document.body.style.setProperty('--m', c);
    app.innerHTML = html;
    window.scrollTo(0, 0);
    var h = $('h1'); if (h) { h.tabIndex = -1; h.focus({ preventScroll: true }); }
  }
  function tete() { return '<div class="tete"><a href="index.html">ECG Prépa</a></div>'; }
  function panne(e) {
    var minuit = e && (e.code === 'ordre' || e.code === 'pas_pret');
    poser('<div class="ecran">' + tete() + '<h1 class="titre">' + (minuit ? 'Ce défi est terminé.' : 'La connexion a coupé.') + '</h1><p class="texte gris">' +
      (minuit ? 'Il est passé minuit' + NB + ': un nouveau défi t’attend.' : 'Tes réponses déjà données sont enregistrées.') + '</p><div class="fin-bas"><button class="bt" id="re">' + (minuit ? 'Voir le défi du jour' : 'Réessayer') + '</button></div></div>');
    $('#re').onclick = demarrer;
  }

  /* ─── Les formes de questions ─── */
  function carteSvg(zone, c, clic) {
    var d3 = window.d3, W = zone.clientWidth || 390, H = zone.clientHeight || 420;
    var p = d3.geoMercator().center(c.centre).scale((c.echelle || 700) * W / 390).translate([W / 2, H / 2]).clipExtent([[-5, -5], [W + 5, H + 5]]);
    var g = d3.geoPath(p), M = window.MONDE;
    zone.innerHTML = '<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Carte muette"><path d="' + (g(M.land) || '') + '" fill="#fbf4e2"/><path d="' + (g(M.bord) || '') + '" fill="none" stroke="#b08a45"/><g></g></svg>';
    return { p: p, g: zone.querySelector('g'), W: W, H: H };
  }
  function epingle(x, y, c, nom, W) {
    var an = x < 90 ? 'start' : x > W - 90 ? 'end' : 'middle';
    return '<circle cx="' + x + '" cy="' + y + '" r="9" fill="' + c + '" stroke="#fff" stroke-width="3"/>' + (nom ? '<text x="' + x + '" y="' + (y < 40 ? y + 30 : y - 17) + '" text-anchor="' + an + '">' + t(nom) + '</text>' : '');
  }
  function km(a, b) { return window.d3.geoDistance([a.lon, a.lat], [b.lon, b.lat]) * 6371; }

  var NOMS = { offre: 'Offre', demande: 'Demande' };
  function graphe(q, opt) {
    /* offre : montante ; demande : descendante. dx : décalage horizontal de chaque courbe. */
    var dx = opt.dx || {}, c = q.contenu, out = '';
    function ligne(n, d, cl, w, tirets) {
      var y1 = n === 'offre' ? 252 : 58, y2 = n === 'offre' ? 58 : 252;
      return '<path class="t" d="M' + (70 + d) + ' ' + y1 + 'L' + (300 + d) + ' ' + y2 + '" stroke="' + cl + '" stroke-width="' + w + '" stroke-linecap="round" fill="none"' + (tirets ? ' stroke-dasharray="3 9" opacity=".6"' : '') + '/>';
    }
    ['demande', 'offre'].forEach(function (n) {
      var d = dx[n] || 0, nom = c[n] || NOMS[n];
      if (opt.rep && d) out += ligne(n, 0, ENCRE, 3, true) + '<g>' + ligne(n, d, '#b3202f', 6).replace('<path', '<path clip-path="inset(0 0 0 ' + Math.max(0, 38 - (70 + d)) + 'px)"') + '</g>';
      else out += '<g class="c" data-c="' + n + '"' + (opt.rep ? '' : ' tabindex="0" role="slider" aria-label="Courbe ' + t(nom.toLowerCase()) + ', à déplacer avec les flèches" aria-valuenow="0" aria-valuemin="-60" aria-valuemax="60"') + '>' +
        (opt.rep ? '' : ligne(n, 0, 'transparent', 44)) + ligne(n, 0, ENCRE, 5) + '</g>';
    });
    out += '<text x="' + (n2(dx.offre) + 304) + '" y="50" text-anchor="end" fill="' + (opt.rep && dx.offre ? '#b3202f' : ENCRE) + '">' + t(c.offre || 'Offre') + '</text><text x="' + Math.min(338, n2(dx.demande) + 304) + '" y="276" text-anchor="end" fill="' + (opt.rep && dx.demande ? '#b3202f' : ENCRE) + '">' + t(c.demande || 'Demande') + '</text>';
    if (opt.rep) {
      var a = eq(0, 0), b = eq(n2(dx.offre), n2(dx.demande));
      out += '<path d="M34 ' + a[1] + 'H' + a[0] + 'V286M34 ' + b[1] + 'H' + b[0] + 'V286" fill="none" stroke="' + ENCRE + '" stroke-width="1.5" stroke-dasharray="4 5"/><circle cx="' + a[0] + '" cy="' + a[1] + '" r="7" fill="#8a8374" stroke="#fff" stroke-width="3"/><circle cx="' + b[0] + '" cy="' + b[1] + '" r="9" fill="#b3202f" stroke="#fff" stroke-width="3"/>';
    }
    return '<svg class="courbes" viewBox="0 0 342 312"' + (opt.rep ? ' role="img" aria-label="Le graphique après le déplacement de la courbe"' : '') + '><path d="M34 14V286H338" fill="none" stroke="' + ENCRE + '" stroke-width="2.5" stroke-linecap="round"/><text x="44" y="24">' + t(c.y || 'prix') + '</text><text x="338" y="306" text-anchor="end">' + t(c.x || 'quantité') + '</text>' + out + '</svg>';
  }
  function n2(x) { return x || 0; }
  function eq(o, d) { var x = 185 + (o + d) / 2; return [x, 58 + (x - d - 70) * 194 / 230]; }

  function bouton(txt, id) { return '<button class="bt" id="' + (id || 'ok') + '"' + (id ? '' : ' disabled') + '>' + txt + '</button>'; }
  function titre(q, gros) { return '<h1' + (gros ? ' class="gros"' : '') + '>' + f(q.contenu.question) + '</h1>' + (q.contenu.aide ? '<p class="sous">' + f(q.contenu.aide) + '</p>' : ''); }

  var FORMES = {
    choix: {
      jouer: function (q, z, ok) {
        var c = q.contenu, vis = c.choix.every(function (x) { return x.img; });
        z.innerHTML = img(c.image) + titre(q) + '<div class="choix' + (vis ? ' visages' : '') + '">' + c.choix.map(function (x, i) {
          return '<button data-i="' + i + '">' + (vis ? '<img src="' + t(x.img) + '" alt=""><span>' + t(x.t) + '</span>' : f(x.t || x)) + '</button>';
        }).join('') + '</div>';
        $$('.choix button', z).forEach(function (b) { b.onclick = function () { ok(+b.dataset.i); }; });
      },
      corriger: function (q, r) {
        var l = q.contenu.choix, b = l[r.reponse.bon], a = l[r.valeur];
        return { img: q.explication && q.explication.image || r.explication.image || q.contenu.image, bon: b && (b.t || b), tien: a && (a.t || a) };
      }
    },
    carte: {
      jouer: function (q, z, ok) {
        z.innerHTML = titre(q) + '<div class="carte" tabindex="0" role="application" aria-label="Carte muette. Déplace l’épingle avec les flèches."></div><div class="fin-bas" style="padding-top:18px">' + bouton('Valider') + '</div>';
        var k = $('.carte', z), m = carteSvg(k, q.contenu), pos = null;
        function mettre(x, y) {
          pos = [Math.max(6, Math.min(m.W - 6, x)), Math.max(6, Math.min(m.H - 6, y))];
          m.g.innerHTML = epingle(pos[0], pos[1], ENCRE); $('#ok', z).disabled = false;
        }
        function de(e) { var b = k.getBoundingClientRect(); mettre((e.clientX - b.left) * m.W / b.width, (e.clientY - b.top) * m.H / b.height); }
        k.onpointerdown = function (e) { k.setPointerCapture(e.pointerId); de(e); };
        k.onpointermove = function (e) { if (k.hasPointerCapture(e.pointerId)) de(e); };
        k.onkeydown = function (e) {
          var d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]; if (!d) return;
          e.preventDefault(); var pas = e.shiftKey ? 2 : 10, p = pos || [m.W / 2, m.H / 2]; mettre(p[0] + d[0] * pas, p[1] + d[1] * pas);
        };
        $('#ok', z).onclick = function () { var g = m.p.invert(pos); ok({ lon: +g[0].toFixed(3), lat: +g[1].toFixed(3) }); };
      },
      corriger: function (q, r) {
        var R = r.reponse, d = r.km != null ? +r.km : km(r.valeur, R), pres = null;
        (R.lieux || []).forEach(function (l) { var x = km(r.valeur, l); if (x < (l.rayon || 300) && (!pres || x < pres.x)) pres = { x: x, n: l.nom }; });
        return {
          titre: r.juste ? null : 'Raté, de ' + nf(d < 100 ? Math.round(d) : Math.round(d / 50) * 50) + ' km.', avant: pres && !r.juste ? 'Tu as montré **' + pres.n + '**.' : '',
          html: '<div class="carte rep"></div>',
          apres: function (z) {
            var m = carteSvg($('.carte', z), q.contenu), a = m.p([r.valeur.lon, r.valeur.lat]), b = m.p([R.lon, R.lat]);
            m.g.innerHTML = (r.juste ? '' : '<path d="M' + a + 'L' + b + '" stroke="' + ENCRE + '" stroke-width="2" stroke-dasharray="5 6"/>' + epingle(a[0], a[1], '#b3202f', pres && pres.n, m.W)) + epingle(b[0], b[1], '#1f6b3a', R.nom, m.W);
          }
        };
      }
    },
    erreur: {
      jouer: function (q, z, ok) {
        z.innerHTML = titre(q) + '<div class="depart">' + tex(q.contenu.depart, true) + '</div><div class="lignes">' + q.contenu.lignes.map(function (l, i) {
          return '<button data-i="' + i + '" aria-label="Ligne ' + (i + 1) + '"><b>' + (i + 1) + '</b><span>' + tex(l) + '</span></button>';
        }).join('') + '</div>';
        $$('.lignes button', z).forEach(function (b) { b.onclick = function () { ok(+b.dataset.i); }; });
      },
      corriger: function (q, r) {
        var b = r.reponse.bon, l = q.contenu.lignes;
        return {
          titre: r.juste ? 'Bien vu, ligne ' + (b + 1) + NB + '!' : 'Non, c’est la ligne ' + (b + 1) + '.',
          html: '<div class="lignes">' + l.map(function (x, i) {
            if (i > b) return '';
            if (i < b - 1 && i !== r.valeur) return '';
            return '<div class="' + (i === b ? 'faux' : i === r.valeur ? 'tienne' : '') + '"><b>' + (i + 1) + '</b><span>' + tex(x) + '</span></div>';
          }).join('') + '<div class="bon"><b>✓</b><span>' + r.reponse.correction.map(function (x) { return '<div>' + tex(x) + '</div>'; }).join('') + '</span></div></div>'
        };
      }
    },
    ordre: {
      jouer: function (q, z, ok) {
        z.innerHTML = titre(q) + '<ol class="ordre">' + q.contenu.elements.map(function (x, i) { return '<li tabindex="0" data-i="' + i + '" aria-label="' + t(x) + '. Flèches haut et bas pour déplacer."><span>' + f(x) + '</span></li>'; }).join('') + '</ol><div class="fin-bas">' + bouton('Valider', 'va') + '</div>';
        var ol = $('.ordre', z), pris = null, y0 = 0;
        ol.onpointerdown = function (e) { var li = e.target.closest('li'); if (!li) return; pris = li; y0 = e.clientY; li.classList.add('pris'); ol.setPointerCapture(e.pointerId); };
        ol.onpointermove = function (e) {
          if (!pris) return;
          var dy = e.clientY - y0, v = dy < 0 ? pris.previousElementSibling : pris.nextElementSibling;
          if (v) {
            var avant = pris.offsetTop;
            if (Math.abs(dy) > v.offsetHeight / 2 + 6) { ol.insertBefore(pris, dy < 0 ? v : v.nextSibling); y0 += pris.offsetTop - avant; dy = e.clientY - y0; }
          }
          pris.style.transform = 'translateY(' + dy + 'px)';
        };
        ol.onpointerup = ol.onpointercancel = function () { if (pris) { pris.classList.remove('pris'); pris.style.transform = ''; pris = null; } };
        ol.onkeydown = function (e) {
          var li = e.target.closest('li'), h = e.key === 'ArrowUp', b = e.key === 'ArrowDown'; if (!li || !(h || b)) return;
          e.preventDefault(); var v = h ? li.previousElementSibling : li.nextElementSibling; if (v) { ol.insertBefore(li, h ? v : v.nextSibling); li.focus(); }
        };
        $('#va', z).onclick = function () { ok($$('li', ol).map(function (x) { return +x.dataset.i; })); };
      },
      corriger: function (q, r) {
        var n = r.reponse.ordre.filter(function (x, i) { return x === r.valeur[i]; }).length;
        return { titre: r.juste ? null : n ? n + ' sur ' + r.reponse.ordre.length + ' à leur place.' : 'Tout est à revoir.', html: '<ol class="ordre rep">' + r.reponse.ordre.map(function (x, i) { return '<li><b>' + t((r.reponse.dates || [])[i] || i + 1) + '</b><span>' + f(q.contenu.elements[x]) + '</span></li>'; }).join('') + '</ol>' };
      }
    },
    nombre: {
      jouer: function (q, z, ok) {
        var c = q.contenu, d = c.depart != null ? c.depart : (c.min + c.max) / 2;
        z.innerHTML = titre(q) + '<div class="nombre"><output></output><p>' + f(c.unite) + '</p><input type="range" aria-label="Ton estimation" min="' + (+c.min) + '" max="' + (+c.max) + '" step="' + (+c.pas || 1) + '" value="' + (+d) + '"><div><span>' + (c.annee ? c.min : nf(c.min)) + '</span><span>' + (c.annee ? c.max : nf(c.max)) + '</span></div></div><div class="fin-bas">' + bouton('Valider') + '</div>';
        var i = $('input', z);
        function voir() { $('output', z).textContent = (c.annee ? i.value : nf(i.value)); i.style.setProperty('--p', (i.value - c.min) / (c.max - c.min) * 100 + '%'); }
        i.oninput = function () { voir(); $('#ok', z).disabled = false; }; voir();
        $('#ok', z).onclick = function () { ok(+i.value); };
      },
      corriger: function (q, r) {
        return { titre: r.juste ? null : Math.abs(r.valeur - r.reponse.valeur) < r.reponse.valeur * 2.5 * r.reponse.tolerance ? 'Pas loin.' : r.valeur > r.reponse.valeur ? 'Beaucoup moins.' : 'Beaucoup plus.',
          html: '<div class="nombre" style="margin:0;text-align:left;padding:14px 0 0"><output>' + (q.contenu.annee ? r.reponse.valeur : nf(r.reponse.valeur)) + '</output><p>' + f(q.contenu.unite) + '</p></div>', avant: 'Tu avais dit ' + (q.contenu.annee ? r.valeur : nf(r.valeur)) + '.' };
      }
    },
    mot: {
      jouer: function (q, z, ok) {
        var c = q.contenu, L = c.longueurs, tot = L.reduce(function (a, b) { return a + b; }, 0), k = 0;
        z.innerHTML = '<p class="sous" style="margin-top:22px">' + f(c.consigne || 'Traduis en anglais') + '</p>' + titre(q, true) + (c.phrase ? '<p class="sous" lang="' + t(c.lang || 'en') + '">' + f(c.phrase) + '</p>' : '') +
          '<div class="mot"><input type="text" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="done" lang="' + t(c.lang || 'en') + '" aria-label="Ta réponse, ' + tot + ' lettres">' + L.map(function (n) { var s = ''; while (n--) s += '<i data-k="' + k++ + '"></i>'; return '<div class="rang" aria-hidden="true">' + s + '</div>'; }).join('') + '</div><div class="fin-bas" style="margin-top:18px;padding:0">' + bouton('Valider') + '</div>';
        var i = $('input', z);
        function lettres() { return i.value.replace(/[^\p{L}\p{N}]/gu, '').slice(0, tot); }
        function voir() {
          var l = lettres();
          $$('.rang i', z).forEach(function (x, n) { x.textContent = l[n] || ''; x.classList.toggle('plein', n < l.length); x.classList.toggle('ici', n === l.length); });
          $('#ok', z).disabled = l.length < 2;
        }
        function mot() { var l = lettres(), o = [], p = 0; L.forEach(function (n) { o.push(l.slice(p, p + n)); p += n; }); return o.join(' ').trim(); }
        i.oninput = function () { if (lettres().length === tot) i.value = lettres(); voir(); };
        i.onkeydown = function (e) { if (e.key === 'Enter' && !$('#ok', z).disabled) ok(mot()); };
        $('#ok', z).onclick = function () { ok(mot()); }; voir();
        try { i.focus({ preventScroll: true }); } catch (e) { /* rien */ }
      },
      corriger: function (q, r) { return { bon: r.reponse.affiche || r.reponse.accepte[0], tien: r.valeur, avant: '« ' + q.contenu.question + ' » : **' + (r.reponse.affiche || r.reponse.accepte[0]) + '**.' }; }
    },
    trou: {
      jouer: function (q, z, ok) {
        var c = q.contenu, s = null;
        z.innerHTML = '<p class="sous" style="margin-top:22px;font-weight:600">' + f(c.question) + '</p><h1 class="phrase">' + c.phrase.split('___').map(f).join('<span class="trou">&nbsp;</span>') + '</h1><div class="mots">' + c.mots.map(function (m, i) { return '<button data-i="' + i + '" aria-pressed="false">' + f(m) + '</button>'; }).join('') + '</div><div class="fin-bas">' + bouton('Valider') + '</div>';
        $$('.mots button', z).forEach(function (b) { b.onclick = function () {
          s = +b.dataset.i; $$('.mots button', z).forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
          var h = $('.trou', z); h.innerHTML = f(c.mots[s]); h.classList.add('plein'); $('#ok', z).disabled = false;
        }; });
        $('#ok', z).onclick = function () { ok(s); };
      },
      corriger: function (q, r) { return { tien: q.contenu.mots[r.valeur], html: '<p class="phrase" style="margin:0">' + q.contenu.phrase.split('___').map(f).join('<span class="trou plein" style="min-width:0">' + f(q.contenu.mots[r.reponse.bon]) + '</span>') + '</p>' }; }
    },
    courbe: {
      jouer: function (q, z, ok) {
        z.innerHTML = titre(q) + graphe(q, {}) + '<p class="sous" style="font-weight:600;text-align:center;margin-top:20px">Attrape la bonne courbe et fais-la glisser.</p><div class="fin-bas">' + bouton('Valider') + '</div>';
        var svg = $('svg', z), dx = { offre: 0, demande: 0 }, pris = null, x0 = 0;
        function bouger(n, v) {
          dx.offre = dx.demande = 0; dx[n] = Math.max(-60, Math.min(60, v));
          $$('.c', svg).forEach(function (g) { var d = dx[g.dataset.c]; g.setAttribute('transform', 'translate(' + d + ')'); g.setAttribute('aria-valuenow', Math.round(d)); $$('.t', g).pop().setAttribute('stroke', d ? '#b3202f' : ENCRE); });
          $('#ok', z).disabled = Math.abs(dx[n]) < 14;
        }
        function ux(e) { return (e.clientX - svg.getBoundingClientRect().left) * 342 / svg.clientWidth; }
        svg.onpointerdown = function (e) {
          /* La courbe la plus proche du doigt : au croisement, celle dont il s'approche le plus. */
          var b = svg.getBoundingClientRect(), X = ux(e), Y = (e.clientY - b.top) * 312 / svg.clientHeight, m = null;
          ['offre', 'demande'].forEach(function (n) { var x = n === 'offre' ? 70 + (252 - Y) * 230 / 194 : 70 + (Y - 58) * 230 / 194, d = Math.abs(X - x - dx[n]); if (d < 46 && (!m || d < m.d)) m = { n: n, d: d }; });
          if (!m) return; pris = m.n; x0 = X - dx[pris]; svg.setPointerCapture(e.pointerId);
        };
        svg.onpointermove = function (e) { if (pris) bouger(pris, ux(e) - x0); };
        svg.onpointerup = svg.onpointercancel = function () { pris = null; };
        svg.onkeydown = function (e) { var g = e.target.closest('.c'), s = { ArrowLeft: -20, ArrowRight: 20 }[e.key]; if (!g || !s) return; e.preventDefault(); bouger(g.dataset.c, dx[g.dataset.c] + s); };
        $('#ok', z).onclick = function () { var n = dx.offre ? 'offre' : 'demande'; ok({ courbe: n, sens: dx[n] < 0 ? 'gauche' : 'droite' }); };
      },
      corriger: function (q, r) {
        var d = {}; d[r.reponse.courbe] = r.reponse.sens === 'gauche' ? -56 : 38;
        var n = (q.contenu[r.valeur.courbe] || NOMS[r.valeur.courbe]).toLowerCase();
        return { html: graphe(q, { rep: true, dx: d }), avant: r.juste ? '' : 'Tu as déplacé la courbe « ' + n + ' » vers la ' + r.valeur.sens + '.' };
      }
    }
  };

  /* ─── Partie ─── */
  function haut(q, i) {
    var b = ''; for (var k = 1; k <= 5; k++) b += '<i class="' + (k < i ? 'on' : k === i ? 'ici' : '') + '"></i>';
    return '<div class="avance"><div class="barres" aria-hidden="true">' + b + '</div><button class="quitter" aria-label="Quitter le défi"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button></div><div class="ou"><span>' + t(q.matiere) + '</span><b id="pts" aria-hidden="true"></b><span>' + i + ' sur 5</span></div>';
  }
  /* Les points encore à gagner, qui baissent avec le temps. Même calcul que defi_note (supabase/defi.sql), seul le serveur compte. */
  var horloge;
  function compter(q) {
    clearInterval(horloge);
    if (!q.temps) return;
    var debut = performance.now() - (q.passe || 0) * 1000;
    function voir() {
      var e = $('#pts'); if (!e) return clearInterval(horloge);
      var x = Math.min(1, Math.max(0, (performance.now() - debut) / 1000 / q.temps));
      e.textContent = Math.round(100 - 50 * x) + NB + 'pts'; if (x === 1) clearInterval(horloge);
    }
    voir(); horloge = setInterval(voir, 200);
  }
  function sortir() { if (document.referrer && new URL(document.referrer).origin === location.origin && !/\/defi/.test(document.referrer)) history.back(); else location.href = 'index.html'; }
  function question(i, revoir) {
    rpc('defi_question', { p_rang: i }).then(function (q) { var recu = performance.now(); return besoins(q).then(function () { q.passe = (q.passe || 0) + (performance.now() - recu) / 1000; }).then(function () { return q; }); }).then(function (q) {
      if (q.jouee) return corrige(q, q.jouee, revoir);
      poser('<div class="ecran entre">' + haut(q, i) + '<div id="z" style="display:contents"></div></div>', true, coul(q.matiere));
      $('.quitter').onclick = sortir;
      var envoye = false; compter(q);
      FORMES[q.type].jouer(q, $('#z'), function (v) {
        if (envoye) return; envoye = true; clearInterval(horloge); $('#z').inert = true;
        envoyer(i, v, 0).then(function (r) {
          E.reponses = E.reponses.filter(function (x) { return x.rang !== i; }).concat([{ rang: i, juste: r.juste, points: r.points }]);
          if (!r.juste && r.explication.carte) retenir(q, r);
          corrige(q, r);
        }).catch(panne);
      });
      var h = $('h1'); if (h && q.type !== 'mot') { h.tabIndex = -1; h.focus({ preventScroll: true }); }
    }).catch(panne);
  }
  /* Une coupure de réseau ne fait pas perdre la réponse : trois essais (le serveur ne garde que la première). */
  function envoyer(i, v, n) {
    return rpc('defi_repondre', { p_rang: i, p_valeur: v }).catch(function (e) {
      if (e.code || n >= 2) throw e;
      return new Promise(function (ok) { setTimeout(ok, 900 * (n + 1)); }).then(function () { return envoyer(i, v, n + 1); });
    });
  }
  function corrige(q, r, revoir) {
    var x = r.explication || {}, k = FORMES[q.type].corriger(q, r) || {}, i = q.rang;
    var ti = r.juste ? (x.oui || k.titre || 'Bien vu !') : (x.non || k.titre || (k.bon ? 'Raté : ' + String(k.bon).replace(/^(Un|Une|Le|La|Les|Des|Du|L’)(?=[ ])/, function (m) { return m.toLowerCase(); }) + '.' : 'Raté.'));
    if (ti.length > 46 && !x.non) ti = r.juste ? 'Bien vu !' : 'Raté.';
    var suite = revoir ? 'Revenir au résultat' : i < 5 ? 'Question suivante' : 'Voir mon résultat';
    poser('<div class="ecran entre">' + haut(q, i) + (q.type === 'choix' && k.img ? img(k.img) : '') + '<h1' + (ti.length < 22 ? ' class="gros"' : '') + '>' + f(ti) + '</h1>' + (k.html || '') +
      (k.avant ? '<p class="texte">' + f(k.avant) + '</p>' : '') + (Array.isArray(x.texte) ? x.texte : [x.texte]).filter(Boolean).map(function (p) { return '<p class="texte">' + f(p) + '</p>'; }).join('') +
      (r.trouve != null ? '<p class="trouve">' + r.trouve + NB + '% des élèves ont trouvé.</p>' : '') +
      '<div class="fin-bas">' + (x.lien ? '<a class="lien" href="' + t(x.lien.url) + '" target="_blank" rel="noopener">' + f(x.lien.t) + '</a>' : '') + '<button class="bt" id="su">' + suite + '</button></div></div>', true, coul(q.matiere));
    if (k.apres) k.apres(app);
    if (r.juste && r.points) { $('#pts').textContent = '+' + r.points + NB + 'pts'; $('#pts').className = 'gagne'; $('#pts').removeAttribute('aria-hidden'); }
    $('.quitter').onclick = sortir;
    $('#su').onclick = function () { if (revoir || i === 5) fin(); else question(i + 1); };
  }

  /* L'erreur revient dès demain dans « Mes flashcards », paquet « Mes erreurs du défi ». */
  function retenir(q, r) {
    var pret = window.ECGFlashSync ? Promise.resolve() : script('flashcards/synchro.js');
    pret.then(function () {
      var S = window.ECGFlashSync, D = S.charger() || S.neuf(), id = 'defi-erreurs', i = q.jour + '-' + q.rang, p = D.perso.filter(function (x) { return x.id === id; })[0];
      if (!p) { p = { id: id, titre: 'Mes erreurs du défi', cree: Date.now(), cartes: [] }; D.perso.push(p); }
      if (p.cartes.some(function (c) { return c.i === i; })) return;
      if (D.mes.indexOf(id) === -1) D.mes.push(id);
      p.cartes.push({ i: i, r: r.explication.carte.r, v: r.explication.carte.v });
      var d = new Date(); d.setHours(0, 0, 0, 0); d.setDate(d.getDate() + 1);
      D.srs[id + '/' + i] = { s: 2, p: 0, i: 1, e: 230, n: 1, l: 0, d: d.getTime() };
      S.enregistrer(D);
    }).catch(function () { /* flashcards indisponibles : le défi continue */ });
  }

  /* ─── Résultat ─── */
  function fin() {
    Promise.all([rpc('defi_etat'), rpc('defi_classement', { p_filtre: 'tous' })]).then(function (l) {
      E = l[0]; var C = l[1];
      if (!E.fini) return question(E.reponses.length + 1);
      var n = E.reponses.filter(function (r) { return r.juste; }).length, a = C.aujourdhui, m = C.moi, rate = 5 - n, P = E.reponses.reduce(function (s, r) { return s + (r.points || 0); }, 0), avec = E.reponses[0].points != null;
      try { document.dispatchEvent(new CustomEvent('ecg:defi', { detail: E })); } catch (e) { /* rien */ }
      var cent = m && m.place > 100 && C.premiers[99] ? C.premiers[99].points - m.points + 1 : 0;
      poser('<div class="ecran entre">' + tete() + '<p class="gris">Défi du ' + dateFr(E.jour) + '</p><h1 class="score"><b>' + (avec ? P : n) + '</b><span>' + (avec ? P > 1 ? 'points' : 'point' : 'sur 5') + '</span></h1><div class="carres">' + E.reponses.map(function (r, i) {
        return '<a href="#" data-r="' + r.rang + '" class="' + (r.juste ? '' : 'non') + '" style="--c:' + coul(E.matieres[i]) + '" aria-label="' + t(E.matieres[i]) + (r.juste ? ', juste' + (r.points ? ', ' + pts(r.points) : '') : ', raté') + '. Revoir la correction">' + (r.juste ? r.points || '✓' : '0') + '</a>'; }).join('') + '</div>' +
        '<p class="texte">' + (rate && n ? n + (n > 1 ? ' bonnes réponses' : ' bonne réponse') + ' sur 5. ' : '') + (E.serie > 1 ? 'Ton ' + eme(E.serie) + ' jour d’affilée. ' : 'Reviens demain, le prochain défi arrive à minuit. ') + (rate ? 'Ce que tu as raté revient demain dans tes flashcards.' : 'Un sans-faute.') + '</p>' +
        '<div class="trait">' + (a ? '<h2 style="font-size:30px;line-height:1.1">' + eme(a.place) + ' sur ' + nf(a.total) + ' aujourd’hui</h2><p class="gris" style="margin-top:8px">' + (m ? 'Cette semaine, tu es ' + eme(m.place) + '. ' + (cent > 0 && cent <= 100 ? 'Encore ' + cent + ' point' + (cent > 1 ? 's' : '') + ' pour entrer dans les 100 premiers.' : '') : '') + '</p>'
          : '<h2 style="font-size:26px;line-height:1.15">Tu joues sans être classé</h2><p class="gris" style="margin-top:8px"><a href="#" id="reg">Choisir un pseudo pour entrer dans le classement</a></p>') + '</div>' +
        '<div class="fin-bas"><a class="bt" href="defi-classement.html">Voir le classement</a>' + (a ? '<a href="#" id="reg" class="gris" style="text-align:center;padding:8px;font-size:15.5px">Changer mon pseudo ou mes matières</a>' : '') + '</div></div>');
      $$('.carres a').forEach(function (x) { x.onclick = function (e) { e.preventDefault(); question(+x.dataset.r, true); }; });
      $('#reg').onclick = function (e) { e.preventDefault(); inscription(fin); };
    }).catch(panne);
  }

  /* ─── Avant le premier défi, ou pour changer ─── */
  function inscription(suite) {
    var j = E.joueur || {}, k = E.connu || {}, lg = j.langues || k.langues || [], op = j.option || k.option, an = j.annee || k.annee, change = !!E.joueur;
    function radio(nom, v, lib, coche, c) { return '<label style="--c:' + c + '"><input type="radio" name="' + nom + '" value="' + v + '"' + (coche ? ' checked' : '') + '>' + lib + '</label>'; }
    poser('<div class="ecran entre">' + tete() + '<h1 class="titre">' + (change ? 'Mes réglages' : 'Avant ton premier défi') + '</h1>' +
      '<label class="lab" for="ps" style="margin-top:28px">Ton nom dans le classement</label><input class="champ" id="ps" maxlength="20" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="Un pseudo" value="' + t(j.pseudo || '') + '"><p class="aide">Un pseudo, pas ton vrai nom. Personne ne voit ton adresse.</p><p class="erreur" role="alert" hidden></p>' +
      '<span class="lab">Ta matière</span><fieldset class="deux" aria-label="Ta matière">' + radio('op', 'hgg', 'HGG', op === 'hgg', coul('HGG')) + radio('op', 'esh', 'ESH', op === 'esh', coul('ESH')) + '</fieldset><p class="aide">La question 2 change selon ta matière.</p>' +
      '<span class="lab">Tes langues</span><fieldset class="deux trois" aria-label="Tes langues, deux au plus">' + [['anglais', 'Anglais'], ['espagnol', 'Espagnol'], ['allemand', 'Allemand']].map(function (x) {
        return '<label style="--c:' + coul(x[1]) + '"><input type="checkbox" name="lg" value="' + x[0] + '"' + (lg.indexOf(x[0]) !== -1 ? ' checked' : '') + '>' + x[1] + '<small></small></label>'; }).join('') + '</fieldset><p class="aide" id="lgt" aria-live="polite"></p>' +
      '<span class="lab">Ton année</span><fieldset class="deux" aria-label="Ton année">' + radio('an', '1', 'ECG1', an === '1', '#e2b866') + radio('an', '2', 'ECG2', an === '2', '#e2b866') + '</fieldset>' +
      '<div class="fin-bas"><button class="bt" id="jo">' + (change ? 'Enregistrer' : 'Jouer') + '</button><button class="bt vide" id="sans">' + (change ? 'Ne plus être classé' : 'Jouer sans être classé') + '</button></div></div>');
    function dire(m) { var e = $('.erreur'); e.textContent = m; e.hidden = false; e.scrollIntoView({ block: 'center' }); }
    // La première langue choisie est la LVA, la seconde la LVB ; une troisième remplace la LVB.
    var noms = { anglais: 'l’anglais', espagnol: 'l’espagnol', allemand: 'l’allemand' }; lg = lg.filter(function (x) { return noms[x]; }).slice(0, 2);
    function langues() {
      $$('[name=lg]').forEach(function (x) { var n = lg.indexOf(x.value); x.checked = n !== -1; $('small', x.parentNode).textContent = ['', 'LVA', 'LVB'][n + 1]; });
      $('#lgt').textContent = lg.length === 2 ? 'Question 5 : ' + noms[lg[0]] + ' le premier jour, ' + noms[lg[1]] + ' le deuxième, et ainsi de suite.' : lg.length ? 'Touche ta LVB si tu en as une.' : 'Touche d’abord ta LVA, puis ta LVB.';
    }
    $$('[name=lg]').forEach(function (x) { x.onchange = function () { lg = x.checked ? lg.slice(0, 1).concat(x.value) : lg.filter(function (y) { return y !== x.value; }); langues(); }; });
    langues();
    function aller(classe) {
      var o = $('[name=op]:checked'), a = $('[name=an]:checked'), p = $('#ps').value.trim();
      if (classe && p.length < 3) return dire('Choisis un pseudo d’au moins 3 lettres.');
      if (!o) return dire('Choisis ta matière, HGG ou ESH.');
      if (!lg.length) return dire('Choisis ta LVA, puis ta LVB.');
      var I = { p_pseudo: classe ? p : null, p_option: o.value, p_annee: a ? a.value : 'autre', p_classe: classe, p_langues: lg };
      rpc('defi_inscrire', I).catch(function (e) {
        if (e.code !== 'PGRST202') throw e;   // base pas encore à jour : inscription sans les langues
        delete I.p_langues; return rpc('defi_inscrire', I);
      }).then(function () { return rpc('defi_etat'); }).then(function (e) { E = e; suite(); })
        .catch(function (e) { var m = { pseudo_pris: 'Ce pseudo est déjà pris.', pseudo_refuse: 'Ce pseudo n’est pas possible. Lettres, chiffres, point, tiret et espace seulement, 20 au plus.', pseudo_vide: 'Choisis un pseudo.' }[e.code]; if (m) dire(m); else panne(e); });
    }
    $('#jo').onclick = function () { aller(true); };
    $('#sans').onclick = function () { aller(false); };
  }

  /* ─── Classement ─── */
  function classement(filtre, sansAnim) {
    rpc('defi_classement', { p_filtre: filtre || 'tous' }).then(function (C) {
      var m = C.moi, l = C.premiers.slice(), coupe = m && m.place > 100;
      if (coupe) l = l.slice(0, 5).concat([null], C.voisins);
      var k = -1; l.forEach(function (x, n) { if (x && x.moi) k = n; });
      function li(x) { return x ? '<li class="' + (x.moi ? 'moi' : '') + (x.place < 4 ? ' p' + x.place : '') + '"><span class="fr">' + nf(x.place) + '</span><span>' + (x.moi ? 'Toi' : t(x.pseudo)) + '</span><b>' + nf(x.points) + '</b></li>' : '<li class="saut" aria-hidden="true">…</li>'; }
      app.innerHTML = '<div class="cl">' + tete() + '<h1 class="titre">Le classement</h1><p class="gris" id="bilan">' +
        (m ? 'Tu es ' + eme(m.place) + ' sur ' + nf(C.total) + ', avec ' + pts(m.points) + ' cette semaine.' : 'Semaine du ' + new Date(C.lundi + 'T12:00:00').toLocaleDateString('fr-FR', { day: 'numeric', month: 'long' }).replace(/^1 /, '1er ') + '.') + '</p><div class="filtres">' +
        [['tous', 'Tout le site'], ['1', 'ECG1'], ['2', 'ECG2']].map(function (x) { return '<button data-f="' + x[0] + '" aria-pressed="' + (x[0] === (filtre || 'tous')) + '">' + x[1] + '</button>'; }).join('') + '</div>' +
        (l.length ? (m ? '' : '<a class="bt" style="margin-top:20px" href="defi.html">Jouer pour entrer dans le classement</a>') + '<ol class="rangs">' + l.map(li).join('') + '</ol>'
          : '<div style="padding:50px 0"><h2 style="font-size:32px;line-height:1.15">Personne n’a encore joué cette semaine.</h2><p class="gris" style="margin:10px 0 24px">La première place est libre.</p><a class="bt" href="defi.html">Jouer</a></div>') +
        '<p class="gris regle">Une bonne réponse rapporte jusqu’à 100 points, et plus tu réponds vite, plus tu en gagnes. On repart de zéro chaque lundi.</p></div>';
      $$('[data-f]').forEach(function (b) { b.onclick = function () { classement(b.dataset.f, true); }; });
      if (k !== -1 && !sansAnim) monter(l, k);
    }).catch(function (e) { panne(e); $('#re').onclick = function () { location.reload(); }; });
  }
  /* L'élève part du bas de la liste et dépasse les autres un par un. La liste est déjà dans le bon ordre : on ne déplace que l'affichage.
     Un geste de défilement rend la main à l'élève. */
  function monter(l, k) {
    var L = $$('.rangs li'), moi = L[k], fin = L.length - 1, debut = coupeA(), depart = null, main = false, dernier = fin;
    if (fin <= k || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    function coupeA() { var c = 0; l.forEach(function (x, n) { if (!x) c = n + 1; }); return c; }   // après « … », on ne dépasse que ses voisins
    var H = L[debut + 1].offsetTop - L[debut].offsetTop, duree = Math.min(4200, 1300 + 260 * (fin - k)), place = $('.fr', moi), total = $('b', moi);
    var gestes = ['wheel', 'touchstart', 'keydown', 'pointerdown'];
    function rendre() { main = true; gestes.forEach(function (g) { removeEventListener(g, rendre); }); }
    gestes.forEach(function (g) { addEventListener(g, rendre, { passive: true }); });
    // tant qu'il n'est pas dépassé, un joueur est une ligne plus haut et a une place de mieux
    for (var j = k + 1; j <= fin; j++) { L[j].style.transform = 'translateY(' + -H + 'px)'; if (l[j].place > l[k].place) $('.fr', L[j]).textContent = nf(l[j].place - 1); }
    moi.classList.add('monte');
    function pas(x) {   // x : rang affiché, du bas (fin) vers k, avec des décimales
      moi.style.transform = 'translateY(' + (x - k) * H + 'px) scale(1.035)';
      var r = Math.round(x), b = Math.min(fin, Math.ceil(x)), a = Math.floor(x);
      while (dernier > r) { L[dernier].style.transform = ''; L[dernier].classList.add('passe'); $('.fr', L[dernier]).textContent = nf(l[dernier].place); dernier--; }
      place.textContent = nf(l[r].place);
      total.textContent = nf(x >= fin ? 0 : Math.round(l[b].points + (l[a].points - l[b].points) * (b - x)));
      if (!main) window.scrollTo(0, Math.max(0, moi.offsetTop + (x - k) * H - innerHeight * .5));
    }
    pas(fin);
    requestAnimationFrame(function image(h) {
      if (depart === null) depart = h + 450;
      var q = Math.min(1, Math.max(0, (h - depart) / duree)), e = q < .5 ? 2 * q * q : 1 - Math.pow(-2 * q + 2, 2) / 2;
      pas(fin - (fin - k) * e);
      if (q < 1 && moi.isConnected) return requestAnimationFrame(image);
      moi.style.transform = ''; total.textContent = nf(l[k].points); moi.classList.remove('monte'); moi.classList.add('arrive'); rendre();
    });
  }

  /* ─── Démarrage ─── */
  function invitation() {
    poser('<div class="ecran entre">' + tete() + '<div class="carres" aria-hidden="true">' + ['L’Humanité', 'HGG', 'Maths', 'Philosophie', 'Anglais'].map(function (m) { return '<a style="--c:' + coul(m) + '"></a>'; }).join('') + '</div><h1 class="titre" style="margin-top:30px">Le défi du jour</h1><p class="texte gris">Cinq questions, deux minutes, les mêmes pour tout le monde. Une œuvre à reconnaître, un détroit à placer, une erreur de calcul à trouver. Et le classement de tout le site.</p><div class="fin-bas"><a class="bt" href="login.html?next=%2Fdefi.html#inscription">Créer mon compte gratuit</a><a class="bt vide" href="login.html?next=%2Fdefi.html">J’ai déjà un compte</a></div></div>');
  }
  function demarrer() {
    rpc('defi_etat').then(function (e) {
      E = e;
      if (!E.pret) return poser('<div class="ecran entre">' + tete() + '<h1 class="titre">Pas de défi aujourd’hui.</h1><p class="texte gris">Le prochain arrive bientôt.</p><div class="fin-bas"><a class="bt" href="index.html">Retour à l’accueil</a></div></div>');
      if (E.fini) return fin();
      function jouer() { question(E.reponses.length + 1); }
      if (!E.joueur) return inscription(jouer);
      jouer();
    }).catch(panne);
  }
  var parti = false;
  function lancer() { if (parti) return; parti = true; if (document.body.dataset.page === 'classement') classement('tous'); else demarrer(); }
  if (!app) parti = true;   // mes-defis.html : seulement l'aperçu des questions
  else if (A.current && A.current()) lancer();
  document.addEventListener('ecg:pret', lancer);
  document.addEventListener('ecg:visiteur', function () { if (!parti) { parti = true; invitation(); } });
  window.ECGDefi = { formes: Object.keys(FORMES), apercu: function (q, zone, corr) {   // mes-defis.html : aperçu d'une question
    app = zone; return besoins(q).then(function () {
      var c = coul(q.matiere), valeurs = { carte: { lon: q.reponse.lon, lat: q.reponse.lat }, ordre: q.reponse.ordre, nombre: q.reponse.valeur, mot: (q.reponse.accepte || [])[0], courbe: q.reponse };
      if (!corr) { zone.innerHTML = '<div class="ecran" style="min-height:0">' + haut(q, q.rang) + '<div id="z" style="display:contents"></div></div>'; FORMES[q.type].jouer(q, zone.querySelector('#z'), function () {}); }
      else { var s = window.scrollY; corrige(q, { juste: true, valeur: q.type in valeurs ? valeurs[q.type] : q.reponse.bon, reponse: q.reponse, explication: q.explication || {} }); window.scrollTo(0, s); document.body.classList.remove('jeu'); }
      zone.style.background = c; zone.style.setProperty('--m', c);
    });
  } };
})();
