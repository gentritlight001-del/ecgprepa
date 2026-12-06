/* ══════════════════════════════════════════════════════════════
   Schémas interactifs des fiches de cours particuliers (dérivation, nombres, probabilités).
   <div class="fig" data-schema="secante|derivee|variations|ensembles|intervalle|diviseurs|crible|arbre|esperance|echantillons" data-titre="…"></div>
   Contrôles : 'range' (curseur, dec = décimales affichées), 'choix' (fonctions),
   'boutons' (liste de valeurs { k, q, opts: [[valeur, libellé avec \( … \)]] }).
   Le script construit le dessin (SVG), le ou les curseurs et les valeurs lues.
   Toutes les écritures mathématiques sont en KaTeX (dans le SVG par
   <foreignObject>). Les couleurs viennent du CSS (fiche.css, classes .fig …).
   ══════════════════════════════════════════════════════════════ */
(function () {
  'use strict';

  /* ─── KaTeX ─── */
  function K(tex) {
    if (window.katex) {
      try { return window.katex.renderToString(tex, { throwOnError: false }); } catch (e) { /* repli ci-dessous */ }
    }
    return tex;
  }
  /* texte français avec des \( … \) : les formules passent par KaTeX */
  function T(s) {
    return String(s).replace(/\\\((.+?)\\\)/g, function (_, m) { return K(m); });
  }
  function nb(v, n) {                       /* nombre en écriture française, pour du texte */
    if (!isFinite(v)) return '∞';
    n = n == null ? 2 : n;
    var s = (Math.round(v * Math.pow(10, n)) / Math.pow(10, n)).toFixed(n);
    return s.replace('.', ',').replace('-', '−');
  }
  function nbT(v, n) {                      /* … et pour KaTeX */
    return nb(v, n).replace(',', '{,}').replace('−', '-');
  }
  function html(tag, cls, inner) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (inner != null) e.innerHTML = inner;
    return e;
  }

  /* ─── fonctions proposées (schéma « dérivée ») ─── */
  var FUN = {
    carre:   { tex: 'x^2',  dtex: '2x',
               f: function (x) { return x * x; },     d: function (x) { return 2 * x; },
               dom: [-Infinity, Infinity], xr: [-3, 3], yr: [-1, 9], a: [-2.5, 2.5], a0: 1,
               dxr: [-3, 3], dyr: [-6.5, 6.5] },
    cube:    { tex: 'x^3',  dtex: '3x^2',
               f: function (x) { return x * x * x; }, d: function (x) { return 3 * x * x; },
               dom: [-Infinity, Infinity], xr: [-2.5, 2.5], yr: [-9, 9], a: [-2, 2], a0: 1,
               dxr: [-2.5, 2.5], dyr: [-1, 20] },
    racine:  { tex: '\\sqrt{x}', dtex: '\\dfrac{1}{2\\sqrt{x}}',
               f: function (x) { return Math.sqrt(x); }, d: function (x) { return 1 / (2 * Math.sqrt(x)); },
               dom: [0, Infinity], xr: [0, 9], yr: [-0.3, 3.6], a: [0.6, 8], a0: 2,
               dxr: [0, 9], dyr: [-0.1, 1.6] },
    inverse: { tex: '\\dfrac{1}{x}', dtex: '-\\dfrac{1}{x^2}',
               f: function (x) { return 1 / x; },    d: function (x) { return -1 / (x * x); },
               dom: [0.0001, Infinity], xr: [0, 6], yr: [-0.3, 5.5], a: [0.6, 5], a0: 1.5,
               dxr: [0, 6], dyr: [-5.5, 0.6] }
  };
  var CHOIX = [['carre', 'x^2'], ['cube', 'x^3'], ['racine', '\\sqrt{x}'], ['inverse', '\\frac{1}{x}']];

  /* ─── dessin ─── */
  var uid = 0;
  function repere(box, xr, yr) {
    return {
      x0: box[0], y0: box[1], x1: box[2], y1: box[3], cx: 'c' + (++uid),
      X: function (x) { return box[0] + (x - xr[0]) / (xr[1] - xr[0]) * (box[2] - box[0]); },
      Y: function (y) { return box[3] - (y - yr[0]) / (yr[1] - yr[0]) * (box[3] - box[1]); }
    };
  }
  function axes(r, xr, yr) {
    var ya = (yr[0] < 0 && yr[1] > 0) ? r.Y(0) : r.y1, xa = (xr[0] < 0 && xr[1] > 0) ? r.X(0) : r.x0;
    return '<line class="ax" x1="' + r.x0 + '" y1="' + ya.toFixed(1) + '" x2="' + r.x1 + '" y2="' + ya.toFixed(1) + '"/>' +
           '<line class="ax" x1="' + xa.toFixed(1) + '" y1="' + r.y1 + '" x2="' + xa.toFixed(1) + '" y2="' + r.y0 + '"/>';
  }
  function clip(r) {
    return '<clipPath id="' + r.cx + '"><rect x="' + r.x0 + '" y="' + (r.y0 - 4) + '" width="' + (r.x1 - r.x0) + '" height="' + (r.y1 - r.y0 + 8) + '"/></clipPath>';
  }
  function courbe(r, f, xr, dom, cls) {
    var pts = [], n = 240, a = Math.max(xr[0], dom[0]), b = Math.min(xr[1], dom[1]);
    for (var i = 0; i <= n; i++) {
      var x = a + (b - a) * i / n, y = f(x);
      if (isFinite(y)) pts.push(r.X(x).toFixed(1) + ',' + r.Y(y).toFixed(1));
    }
    return '<polyline class="' + (cls || 'cv') + '" points="' + pts.join(' ') + '"/>';
  }
  function droite(r, xr, a, fa, m, cls) {
    return '<line class="' + cls + '" x1="' + r.X(xr[0]).toFixed(1) + '" y1="' + r.Y(fa + m * (xr[0] - a)).toFixed(1) +
           '" x2="' + r.X(xr[1]).toFixed(1) + '" y2="' + r.Y(fa + m * (xr[1] - a)).toFixed(1) + '"/>';
  }
  function trait(r, x1, y1, x2, y2, cls) {
    return '<line class="' + cls + '" x1="' + r.X(x1).toFixed(1) + '" y1="' + r.Y(y1).toFixed(1) + '" x2="' + r.X(x2).toFixed(1) + '" y2="' + r.Y(y2).toFixed(1) + '"/>';
  }
  function point(r, x, y, cls) {
    return '<circle class="' + (cls || 'pt') + '" cx="' + r.X(x).toFixed(1) + '" cy="' + r.Y(y).toFixed(1) + '" r="8"/>';
  }
  /* étiquette KaTeX posée dans le SVG ; (x, y) = point d'ancrage, y au milieu de la ligne */
  function lbl(x, y, tex, o) {
    o = o || {};
    var w = o.w || 360, h = o.h || 48, an = o.an || 'start';
    var x0 = an === 'end' ? x - w : (an === 'middle' ? x - w / 2 : x);
    var jc = an === 'end' ? 'flex-end' : (an === 'middle' ? 'center' : 'flex-start');
    return '<foreignObject class="fo" x="' + x0.toFixed(1) + '" y="' + (y - h / 2).toFixed(1) + '" width="' + w + '" height="' + h + '">' +
           '<div class="fo-d ' + (o.cls || '') + '" style="justify-content:' + jc + '">' + K(tex) + '</div></foreignObject>';
  }

  /* ─── 1. sécante : de la pente de la sécante au nombre dérivé (f(x) = x², a = 1) ─── */
  function secante(S) {
    var h = S.h, a = 1, b = a + h, xr = [-1.6, 3.6], yr = [-1, 9];
    var f = function (x) { return x * x; };
    var r = repere([70, 24, 930, 300], xr, yr), fa = f(a), fb = f(b), m = 2 + h;
    var g = '<defs>' + clip(r) + '</defs>' + axes(r, xr, yr) + '<g clip-path="url(#' + r.cx + ')">' +
      courbe(r, f, xr, [-Infinity, Infinity]) + droite(r, xr, a, fa, 2, 'tg') + droite(r, xr, a, fa, m, 'sc') +
      trait(r, a, fa, b, fa, 'gd') + trait(r, b, fa, b, fb, 'gd') +
      point(r, a, fa, 'pt fixe') + point(r, b, fb) + '</g>' +
      lbl(r.X(a) - 16, r.Y(fa) - 26, 'A', { an: 'end', cls: 'b', w: 60 }) +
      lbl(r.X(b) + (h > 0 ? 16 : -16), r.Y(fb) - 22, 'M', { an: h > 0 ? 'start' : 'end', cls: 'o', w: 60 }) +
      lbl((r.X(a) + r.X(b)) / 2, r.Y(fa) + (Math.abs(h) < 0.25 ? 34 : -22), 'h', { an: 'middle', cls: 'g', w: 80 });
    var etat = Math.abs(h) < 0.15 ? '\\(h\\) est presque nul : la sécante se confond presque avec la tangente.'
             : 'Rapproche \\(h\\) de \\(0\\) : la sécante (orange) se rapproche de la tangente (bleue).';
    return {
      svg: g,
      infos: [
        { lab: 'Pente de la sécante (AM)', tex: '\\dfrac{f(1+h)-f(1)}{h} = 2 + h = ' + nbT(m, 3), cls: 'o' },
        { lab: 'Pente de la tangente en A', tex: "f'(1) = 2", cls: 'tgt' }
      ],
      note: etat
    };
  }

  /* ─── 2. fonction dérivée : f à gauche, f′ à droite ─── */
  function derivee(S) {
    var F = FUN[S.f], a = S.a;
    var L = repere([50, 40, 460, 300], F.xr, F.yr), R = repere([530, 40, 930, 300], F.dxr, F.dyr);
    var fa = F.f(a), d = F.d(a);
    var yAxeR = (F.dyr[0] < 0 && F.dyr[1] > 0) ? 0 : F.dyr[0];
    var g = '<defs>' + clip(L) + clip(R) + '</defs>' + axes(L, F.xr, F.yr) + axes(R, F.dxr, F.dyr) +
      '<g clip-path="url(#' + L.cx + ')">' + courbe(L, F.f, F.xr, F.dom) + droite(L, F.xr, a, fa, d, 'tg') + point(L, a, fa, 'pt fixe') + '</g>' +
      '<g clip-path="url(#' + R.cx + ')">' + courbe(R, F.d, F.dxr, F.dom, 'cv d2') + trait(R, a, d, a, yAxeR, 'gd') +
      '<circle class="pt-t" cx="' + R.X(a).toFixed(1) + '" cy="' + R.Y(d).toFixed(1) + '" r="8"/></g>' +
      lbl(60, 24, 'f(x) = ' + F.tex, { cls: 'b', w: 380 }) + lbl(540, 24, "f'(x) = " + F.dtex, { cls: 'tgt', w: 380 });
    return {
      svg: g,
      infos: [
        { lab: 'Le point choisi', tex: 'a = ' + nbT(a, 2), cls: '' },
        { lab: 'Pente de la tangente', tex: "f'(a) = " + nbT(d, 3), cls: 'tgt' }
      ],
      note: 'Le point du graphique de droite a pour hauteur la pente de la tangente tracée à gauche.'
    };
  }

  /* ─── 3. variations : f(x) = x³ − 3x, signe de f′ ─── */
  function variations(S) {
    var a = S.a, xr = [-2.3, 2.3], yr = [-4.6, 4.6];
    var f = function (x) { return x * x * x - 3 * x; }, da = 3 * a * a - 3;
    var r = repere([70, 24, 930, 250], xr, yr), fa = f(a);
    var g = '<defs>' + clip(r) + '</defs>' + axes(r, xr, yr) + '<g clip-path="url(#' + r.cx + ')">' + courbe(r, f, xr, [-Infinity, Infinity]) +
      droite(r, xr, a, fa, da, 'tg') + point(r, -1, 2, 'pt ex') + point(r, 1, -2, 'pt ex') + point(r, a, fa, 'pt fixe') + '</g>';
    g += lbl(r.X(-1) + 24, r.Y(2) - 16, '\\text{maximum : } f(-1) = 2', { cls: 'b', w: 420 });
    g += lbl(r.X(1) - 24, r.Y(-2) + 26, '\\text{minimum : } f(1) = -2', { an: 'end', cls: 'b', w: 420 });
    var ys = 276, hs = 66, X = r.X;
    [[xr[0], -1, true], [-1, 1, false], [1, xr[1], true]].forEach(function (b) {
      var x0 = X(b[0]), x1 = X(b[1]), xm = (x0 + x1) / 2;
      g += '<rect x="' + x0.toFixed(1) + '" y="' + ys + '" width="' + (x1 - x0).toFixed(1) + '" height="' + hs + '" class="' + (b[2] ? 'bd-p' : 'bd-n') + '"/>' +
           lbl(xm, ys + 20, b[2] ? "f'(x) > 0" : "f'(x) < 0", { an: 'middle', cls: 'sm', w: 260, h: 40 }) +
           lbl(xm, ys + 48, b[2] ? 'f \\nearrow' : 'f \\searrow', { an: 'middle', cls: 'g sm', w: 260, h: 40 });
    });
    g += '<line class="mk" x1="' + X(a).toFixed(1) + '" y1="' + (ys - 6) + '" x2="' + X(a).toFixed(1) + '" y2="' + (ys + hs + 6) + '"/>';
    var ph = Math.abs(da) < 0.05;
    return {
      svg: g,
      infos: [
        { lab: 'Pente de la tangente', tex: "f'(a) = 3a^2 - 3 = " + nbT(da, 2), cls: 'tgt' },
        { lab: 'Ce que ça dit de f', tex: ph ? "f'(a) = 0 \\ \\text{: tangente horizontale}" : (da > 0 ? "f'(a) > 0 \\ \\text{: } f \\text{ croît}" : "f'(a) < 0 \\ \\text{: } f \\text{ décroît}"), cls: '' }
      ],
      note: 'La tangente est horizontale aux extremums (\\(a = -1\\) et \\(a = 1\\)) : c’est là que \\(f\'\\) change de signe.'
    };
  }


  /* ─── 4. ensembles de nombres : ℕ ⊂ ℤ ⊂ 𝔻 ⊂ ℚ ⊂ ℝ ─── */
  var ENS = ['\\mathbb{N}', '\\mathbb{Z}', '\\mathbb{D}', '\\mathbb{Q}', '\\mathbb{R}'];
  var ENS_NOM = ['les entiers naturels', 'les entiers relatifs', 'les décimaux', 'les rationnels', 'les réels'];
  var NOMBRES = {
    n7:    { tex: '7', niv: 0, x: 640, y: 214, note: '\\(7\\) est un entier naturel : il est dans les cinq ensembles.' },
    rac9:  { tex: '\\sqrt{9}', niv: 0, x: 730, y: 214, note: '\\(\\sqrt{9} = 3\\) : c’est un entier naturel, même écrit avec une racine.' },
    m3:    { tex: '-3', niv: 1, x: 475, y: 190, note: '\\(-3\\) est négatif : il n’est pas dans \\(\\mathbb{N}\\), mais il est dans \\(\\mathbb{Z}\\).' },
    f124:  { tex: '-\\frac{12}{4}', niv: 1, x: 475, y: 240, note: '\\(-\\frac{12}{4} = -3\\) : c’est un entier relatif, même écrit en fraction.' },
    d025:  { tex: '0{,}25', niv: 2, x: 345, y: 190, note: '\\(0{,}25 = \\frac{25}{100}\\) : un décimal, qui n’est pas entier.' },
    tiers: { tex: '\\frac{1}{3}', niv: 3, x: 215, y: 190, note: '\\(\\frac{1}{3} = 0{,}333\\ldots\\) : un rationnel qui n’est pas décimal (démontré plus bas).' },
    rac2:  { tex: '\\sqrt{2}', niv: 4, x: 85, y: 190, note: '\\(\\sqrt{2}\\) n’est le quotient d’aucun couple d’entiers : il est irrationnel.' },
    pi:    { tex: '\\pi', niv: 4, x: 85, y: 250, note: '\\(\\pi\\) est irrationnel (démontré en 1761 par Lambert, hors programme).' }
  };
  var AUTRES = [['1{,}5', 2, 345, 250], ['-\\frac{2}{7}', 3, 215, 250], ['0', 0, 820, 214]];
  function ensembles(S) {
    var N = NOMBRES[S.x], g = '';
    var B = [[540, 136, 900, 290], [410, 104, 920, 314], [280, 72, 935, 334], [150, 42, 945, 352], [16, 12, 952, 372]];
    for (var i = 4; i >= 0; i--) {
      var b = B[i], dedans = i >= N.niv;
      g += '<rect class="en' + (dedans ? ' en-in' : '') + '" x="' + b[0] + '" y="' + b[1] + '" width="' + (b[2] - b[0]) + '" height="' + (b[3] - b[1]) + '" rx="22"/>' +
           lbl(b[0] + 16, b[1] + 24, ENS[i], { cls: dedans ? 'b' : 'g', w: 80 });
    }
    AUTRES.forEach(function (a) { g += lbl(a[2], a[3], a[0], { an: 'middle', cls: 'g', w: 120 }); });
    Object.keys(NOMBRES).forEach(function (k) {
      var m = NOMBRES[k];
      if (k === S.x) g += '<circle class="en-pt" cx="' + m.x + '" cy="' + m.y + '" r="30"/>';
      g += lbl(m.x, m.y, m.tex, { an: 'middle', cls: k === S.x ? 'o' : 'g', w: 120 });
    });
    var dans = ENS.slice(N.niv), hors = ENS.slice(0, N.niv);
    return {
      svg: g,
      infos: [
        { lab: 'Plus petit ensemble qui le contient', tex: N.tex + ' \\in ' + ENS[N.niv], cls: 'o' },
        { lab: 'Il appartient à', tex: dans.join(',\\ '), cls: '' },
        { lab: 'Il n’appartient pas à', tex: hors.length ? hors.join(',\\ ') : '\\text{(aucun : il est partout)}', cls: '' }
      ],
      note: N.note
    };
  }

  /* ─── 5. intervalle et valeur absolue : |x − a| ≤ r ─── */
  function intervalle(S) {
    var a = S.a, r = S.r, xr = [-7, 7], R = repere([40, 30, 920, 150], xr, [0, 1]), y = 120, X = R.X, g = '';
    g += '<line class="ax" x1="30" y1="' + y + '" x2="930" y2="' + y + '"/>';
    for (var k = -7; k <= 7; k++) {
      g += '<line class="ax" x1="' + X(k).toFixed(1) + '" y1="' + (y - 7) + '" x2="' + X(k).toFixed(1) + '" y2="' + (y + 7) + '"/>';
      g += lbl(X(k), y + 30, String(k).replace('-', '-'), { an: 'middle', cls: 'g sm', w: 60, h: 36 });
    }
    var g0 = X(a - r), g1 = X(a + r);
    g += '<line class="iv" x1="' + g0.toFixed(1) + '" y1="' + y + '" x2="' + g1.toFixed(1) + '" y2="' + y + '"/>';
    g += '<path class="iv-b" d="M' + (g0 + 10).toFixed(1) + ' ' + (y - 16) + 'H' + g0.toFixed(1) + 'V' + (y + 16) + 'H' + (g0 + 10).toFixed(1) + '"/>';
    g += '<path class="iv-b" d="M' + (g1 - 10).toFixed(1) + ' ' + (y - 16) + 'H' + g1.toFixed(1) + 'V' + (y + 16) + 'H' + (g1 - 10).toFixed(1) + '"/>';
    g += '<line class="iv-r" x1="' + X(a).toFixed(1) + '" y1="' + (y - 40) + '" x2="' + g1.toFixed(1) + '" y2="' + (y - 40) + '"/>';
    g += '<line class="iv-r" x1="' + g0.toFixed(1) + '" y1="' + (y - 40) + '" x2="' + X(a).toFixed(1) + '" y2="' + (y - 40) + '"/>';
    g += lbl((X(a) + g1) / 2, y - 62, 'r', { an: 'middle', cls: 'o', w: 60 }) + lbl((X(a) + g0) / 2, y - 62, 'r', { an: 'middle', cls: 'o', w: 60 });
    g += '<circle class="pt" cx="' + X(a).toFixed(1) + '" cy="' + y + '" r="8"/>' + lbl(X(a), y - 22, 'a', { an: 'middle', cls: 'o', w: 40, h: 30 });
    var I = '\\left[\\,' + nbT(a - r, 1).replace('{,}0', '') + '\\,;\\,' + nbT(a + r, 1).replace('{,}0', '') + '\\,\\right]';
    var A = nbT(a, 1).replace('{,}0', ''), Rr = nbT(r, 1).replace('{,}0', '');
    var ecart = a < 0 ? 'x + ' + nbT(-a, 1).replace('{,}0', '') : (a === 0 ? 'x' : 'x - ' + A);
    return {
      svg: g,
      infos: [
        { lab: 'Les x à distance au plus ' + nb(r, 1).replace(',0', '') + ' de ' + nb(a, 1).replace(',0', ''), tex: '\\lvert ' + ecart + ' \\rvert \\le ' + Rr, cls: 'o' },
        { lab: 'C’est l’intervalle', tex: 'x \\in ' + I, cls: '' }
      ],
      note: 'Le centre de l’intervalle est \\(a\\), son rayon \\(r\\) : on va de \\(a - r\\) à \\(a + r\\).'
    };
  }

  /* ─── 6. diviseurs : les rectangles de n carreaux ─── */
  function diviseurs(S) {
    var n = S.n, P = [], D = [], g = '';
    for (var a = 1; a * a <= n; a++) if (n % a === 0) P.push([a, n / a]);
    for (var d = 1; d <= n; d++) if (n % d === 0) D.push(d);
    var somme = P.reduce(function (s, p) { return s + p[1]; }, 0), maxA = P[P.length - 1][0];
    var c = Math.min(28, Math.floor((900 - 36 * (P.length - 1)) / somme), Math.floor(150 / maxA)), x = 30;
    var y0 = Math.max(16, Math.round((236 - (maxA * c + 48)) / 2));   /* bloc centré en hauteur */
    P.forEach(function (p) {
      var w = p[1] * c, h = p[0] * c, x0 = x;
      for (var i = 0; i < p[0]; i++) for (var j = 0; j < p[1]; j++)
        g += '<rect class="dv' + (D.length === 2 ? ' dv-p' : '') + '" x="' + (x0 + j * c + 1).toFixed(1) + '" y="' + (y0 + i * c + 1).toFixed(1) + '" width="' + (c - 2) + '" height="' + (c - 2) + '" rx="' + Math.min(4, c / 4).toFixed(1) + '"/>';
      g += lbl(x0 + w / 2, y0 + h + 26, p[0] + ' \\times ' + p[1], { an: 'middle', cls: 'b sm', w: Math.max(120, w + 20), h: 36 });
      x += w + 36;
    });
    var note = n === 1 ? '\\(1\\) n’a qu’un seul diviseur : il n’est pas premier.'
      : D.length === 2 ? 'Un seul rectangle, \\(1 \\times ' + n + '\\) : \\(' + n + '\\) n’a que deux diviseurs, \\(1\\) et lui-même. Il est premier.'
      : 'Chaque rectangle donne deux diviseurs : sa largeur et sa longueur.' + (Math.round(Math.sqrt(n)) ** 2 === n ? ' Le carré \\(' + Math.sqrt(n) + ' \\times ' + Math.sqrt(n) + '\\) n’en donne qu’un : \\(' + n + '\\) a un nombre impair de diviseurs.' : '');
    return {
      svg: g,
      infos: [
        { lab: 'Diviseurs de ' + n, tex: D.join(',\\ '), cls: 'o' },
        { lab: 'Nombre de diviseurs', tex: String(D.length) + (n === 1 ? '' : D.length === 2 ? '\\ \\text{: premier}' : '\\ \\text{: pas premier}'), cls: '' }
      ],
      note: note
    };
  }

  /* ─── 7. crible d'Ératosthène ─── */
  var CRIBLE_P = [2, 3, 5, 7];
  function crible(S) {
    var e = S.e, g = '', w = 92, h = 42, x0 = 20, y0 = 12, reste = 0;
    function plusPetit(m) { for (var d = 2; d * d <= m; d++) if (m % d === 0) return d; return m; }
    for (var m = 1; m <= 100; m++) {
      var i = Math.floor((m - 1) / 10), j = (m - 1) % 10, x = x0 + j * w, y = y0 + i * h, sp = plusPetit(m);
      var barre = m > 1 && sp !== m && CRIBLE_P.indexOf(sp) !== -1 && CRIBLE_P.indexOf(sp) < e;
      var trouve = CRIBLE_P.indexOf(m) !== -1 && CRIBLE_P.indexOf(m) < e;
      var cls = m === 1 ? 'cb-un' : barre ? 'cb-x cb' + sp : (trouve || (e === 4 && sp === m)) ? 'cb-pr' : 'cb-n';
      if (!barre && m > 1) reste++;
      g += '<rect class="cb-c ' + cls + '" x="' + (x + 2) + '" y="' + (y + 2) + '" width="' + (w - 4) + '" height="' + (h - 4) + '" rx="6"/>';
      g += '<text class="cb-t ' + cls + '" x="' + (x + w / 2) + '" y="' + (y + h / 2 + 7) + '" text-anchor="middle">' + m + '</text>';
      if (barre) g += '<line class="cb-l cb' + sp + '" x1="' + (x + 14) + '" y1="' + (y + h - 8) + '" x2="' + (x + w - 14) + '" y2="' + (y + 8) + '"/>';
    }
    var notes = [
      'On part de tous les nombres de \\(2\\) à \\(100\\) (\\(1\\) n’est pas premier). Clique sur les étapes.',
      '\\(2\\) est premier : on l’entoure et on barre tous ses multiples (\\(4, 6, 8, \\ldots\\)), qui ne sont pas premiers.',
      'Le premier nombre non barré, \\(3\\), est premier : on barre ses multiples qui restent (\\(9, 15, 21, \\ldots\\)).',
      'Puis \\(5\\) : on barre \\(25, 35, 55, \\ldots\\) (ses autres multiples étaient déjà barrés).',
      'Enfin \\(7\\) : on barre \\(49, 77, 91\\). Comme \\(11 \\times 11 = 121 > 100\\), tous les nombres qui restent sont premiers.'
    ];
    return {
      svg: g,
      infos: [
        { lab: 'Nombres encore non barrés', tex: String(reste), cls: 'o' },
        { lab: e === 4 ? 'Nombres premiers jusqu’à 100' : 'Nombres premiers déjà sûrs', tex: e === 4 ? '25' : (e ? CRIBLE_P.slice(0, e).join(',\\ ') : '\\text{aucun pour l’instant}'), cls: '' }
      ],
      note: notes[e]
    };
  }

  /* ─── 8. arbre pondéré : dépistage, probabilités totales et inversion du conditionnement ─── */
  function arbre(S) {
    var p = S.p, se = S.se, fp = S.fp;
    var vp = p * se, fn = p * (1 - se), fx = (1 - p) * fp, vn = (1 - p) * (1 - fp), t = vp + fx, inv = t > 0 ? vp / t : 0;
    var R0 = [34, 170], N1 = [[262, 82], [262, 258]], N2 = [[500, 36], [500, 128], [500, 212], [500, 304]];
    var g = '', nd = function (x, y, tex, o) {
      return '<rect class="nd' + (o ? ' nd-o' : '') + '" x="' + (x - 26) + '" y="' + (y - 22) + '" width="52" height="44" rx="10"/>' + lbl(x, y, tex, { an: 'middle', cls: o ? 'o' : 'b', w: 60 });
    };
    function br(a, b, o) { return '<line class="br' + (o ? ' o' : '') + '" x1="' + (a[0] + 28) + '" y1="' + a[1] + '" x2="' + (b[0] - 28) + '" y2="' + b[1] + '"/>'; }
    function pb(a, b, v, haut) {
      var mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
      return lbl(mx, my + (haut ? -22 : 22), nbT(v, 2), { an: 'middle', cls: 'g sm', w: 120, h: 40 });
    }
    g += br(R0, N1[0]) + br(R0, N1[1]) + br(N1[0], N2[0], 1) + br(N1[0], N2[1]) + br(N1[1], N2[2], 1) + br(N1[1], N2[3]);
    g += pb(R0, N1[0], p, 1) + pb(R0, N1[1], 1 - p, 0) + pb(N1[0], N2[0], se, 1) + pb(N1[0], N2[1], 1 - se, 0) + pb(N1[1], N2[2], fp, 1) + pb(N1[1], N2[3], 1 - fp, 0);
    g += '<circle class="pt fixe" cx="' + R0[0] + '" cy="' + R0[1] + '" r="7"/>';
    g += nd(N1[0][0], N1[0][1], 'M') + nd(N1[1][0], N1[1][1], '\\overline{M}');
    g += nd(N2[0][0], N2[0][1], 'T', 1) + nd(N2[1][0], N2[1][1], '\\overline{T}') + nd(N2[2][0], N2[2][1], 'T', 1) + nd(N2[3][0], N2[3][1], '\\overline{T}');
    [['M \\cap T', vp, 1], ['M \\cap \\overline{T}', fn, 0], ['\\overline{M} \\cap T', fx, 1], ['\\overline{M} \\cap \\overline{T}', vn, 0]].forEach(function (f, i) {
      g += lbl(546, N2[i][1], 'P(' + f[0] + ') = ' + nbT(f[1], 4), { cls: f[2] ? 'o sm' : 'g sm', w: 400, h: 44 });
    });
    /* les tests positifs : vrais positifs et faux positifs */
    var x0 = 34, L = 892, w1 = Math.max(0, L * inv), y = 364;
    g += lbl(x0, 344, '\\text{Les tests positifs :}\\ ' + (t > 0 ? '' : '\\text{aucun}'), { cls: 'b sm', w: 500, h: 36 });
    g += '<rect class="vp" x="' + x0 + '" y="' + y + '" width="' + w1.toFixed(1) + '" height="38" rx="6"/>' +
         '<rect class="fpx" x="' + (x0 + w1).toFixed(1) + '" y="' + y + '" width="' + (L - w1).toFixed(1) + '" height="38" rx="6"/>';
    if (w1 > 230) g += '<text class="w" x="' + (x0 + 14) + '" y="' + (y + 26) + '">malades ' + Math.round(inv * 100) + ' %</text>';
    if (L - w1 > 260) g += '<text class="fpt" x="' + (x0 + L - 14) + '" y="' + (y + 26) + '" text-anchor="end">non malades ' + Math.round((1 - inv) * 100) + ' %</text>';
    var note = inv < se - 0.15
      ? 'Un test positif ne prouve pas grand-chose : sur 100 tests positifs, environ ' + Math.round(inv * 100) + ' viennent de personnes malades. \\(P_T(M)\\) est bien plus petite que \\(P_M(T)\\) : ne pas les confondre.'
      : 'Ici, la plupart des tests positifs viennent de personnes malades (environ ' + Math.round(inv * 100) + ' sur 100). Baisse \\(P(M)\\) pour voir le piège des faux positifs.';
    return {
      svg: g,
      infos: [
        { lab: 'Probabilités totales : P(T)', tex: 'P(T) = ' + nbT(vp, 4) + ' + ' + nbT(fx, 4) + ' = ' + nbT(t, 4), cls: 'o' },
        { lab: 'Inversion : malade sachant le test positif', tex: 'P_T(M) = \\dfrac{P(M \\cap T)}{P(T)} \\approx ' + nbT(inv, 3), cls: 'tgt' }
      ],
      note: note
    };
  }

  /* ─── 9. espérance d'un jeu : la loi en bâtons et son point d'équilibre ─── */
  function esperance(S) {
    var a = S.a, L = [[-2, 1 / 2, '\\tfrac{1}{2}'], [0, 1 / 3, '\\tfrac{1}{3}'], [a - 2, 1 / 6, '\\tfrac{1}{6}']];
    var E = (a - 8) / 6, V = 4 / 2 + (a - 2) * (a - 2) / 6 - E * E, s = Math.sqrt(V);
    var xr = [-4, 20], r = repere([40, 40, 920, 236], xr, [0, 0.6]), y0 = r.Y(0), g = '';
    g += '<rect class="sig" x="' + r.X(Math.max(xr[0], E - s)).toFixed(1) + '" y="' + (y0 + 4) + '" width="' + (r.X(Math.min(xr[1], E + s)) - r.X(Math.max(xr[0], E - s))).toFixed(1) + '" height="14" rx="7"/>';
    g += '<line class="ax" x1="' + r.x0 + '" y1="' + y0 + '" x2="' + r.x1 + '" y2="' + y0 + '"/>';
    for (var k = -4; k <= 20; k += 2) {
      g += '<line class="ax" x1="' + r.X(k).toFixed(1) + '" y1="' + (y0 - 6) + '" x2="' + r.X(k).toFixed(1) + '" y2="' + (y0 + 6) + '"/>';
      g += '<text class="g" x="' + r.X(k).toFixed(1) + '" y="' + (y0 + 74) + '" text-anchor="middle">' + String(k).replace('-', '−') + '</text>';
    }
    L.forEach(function (b) {
      g += '<rect class="barre" x="' + (r.X(b[0]) - 15).toFixed(1) + '" y="' + r.Y(b[1]).toFixed(1) + '" width="30" height="' + (y0 - r.Y(b[1])).toFixed(1) + '" rx="4"/>';
      g += lbl(r.X(b[0]), r.Y(b[1]) - 22, b[2], { an: 'middle', cls: 'b sm', w: 80, h: 40 });
    });
    var xe = r.X(Math.max(xr[0], Math.min(xr[1], E)));
    g += '<path class="pivot" d="M' + xe.toFixed(1) + ' ' + (y0 + 2) + ' l-16 30 h32 z"/>';
    g += lbl(xe, y0 + 46, 'E(X)', { an: 'middle', cls: 'o sm', w: 100, h: 34 });
    var etat = Math.abs(E) < 1e-9 ? 'Le jeu est <b>équitable</b> : \\(E(X) = 0\\). Sur un grand nombre de parties, on ne gagne ni ne perd en moyenne.'
      : E < 0 ? 'Le jeu est <b>défavorable</b> au joueur : \\(E(X) < 0\\), il perd en moyenne \\(' + nbT(-E, 2) + '\\) € par partie. Monte le gain \\(a\\).'
      : 'Le jeu est <b>favorable</b> au joueur : \\(E(X) > 0\\), il gagne en moyenne \\(' + nbT(E, 2) + '\\) € par partie.';
    return {
      svg: g,
      infos: [
        { lab: 'Espérance (le point d’équilibre)', tex: 'E(X) = \\dfrac{' + a + ' - 8}{6} \\approx ' + nbT(E, 2), cls: 'o' },
        { lab: 'Écart type (la bande bleue)', tex: '\\sigma(X) \\approx ' + nbT(s, 2), cls: 'tgt' }
      ],
      note: etat
    };
  }

  /* ─── 10. échantillons : 100 moyennes d'échantillons de n lancers de dé ─── */
  function hasard(graine) {
    return function () {
      graine = (graine + 0x6D2B79F5) | 0;
      var t = Math.imul(graine ^ (graine >>> 15), 1 | graine);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function echantillons(S) {
    var n = S.n, mu = 3.5, sig = Math.sqrt(35 / 12), e = 2 * sig / Math.sqrt(n), R = hasard(S.s * 7919 + n * 31), N = 100, dans = 0;
    var r = repere([40, 34, 920, 290], [1, 6], [0, N]), g = '';
    g += '<rect class="bande" x="' + r.X(Math.max(1, mu - e)).toFixed(1) + '" y="' + r.y0 + '" width="' + (r.X(Math.min(6, mu + e)) - r.X(Math.max(1, mu - e))).toFixed(1) + '" height="' + (r.y1 - r.y0) + '"/>';
    g += '<line class="mu" x1="' + r.X(mu) + '" y1="' + (r.y0 - 6) + '" x2="' + r.X(mu) + '" y2="' + r.y1 + '"/>';
    for (var i = 0; i < N; i++) {
      var som = 0;
      for (var j = 0; j < n; j++) som += Math.floor(R() * 6) + 1;
      var m = som / n, ok = Math.abs(m - mu) <= e;
      if (ok) dans++;
      g += '<circle class="' + (ok ? 'pt-ok' : 'pt-ko') + '" cx="' + r.X(m).toFixed(1) + '" cy="' + r.Y(i + 0.5).toFixed(1) + '" r="5.5"/>';
    }
    g += '<line class="ax" x1="' + r.x0 + '" y1="' + r.y1 + '" x2="' + r.x1 + '" y2="' + r.y1 + '"/>';
    for (var k = 1; k <= 6; k++) {
      g += '<line class="ax" x1="' + r.X(k) + '" y1="' + (r.y1 - 6) + '" x2="' + r.X(k) + '" y2="' + (r.y1 + 6) + '"/>';
      g += '<text class="g" x="' + r.X(k) + '" y="' + (r.y1 + 32) + '" text-anchor="middle">' + k + '</text>';
    }
    g += lbl(r.X(mu) + 10, 18, '\\mu = 3{,}5', { cls: 'tgt sm', w: 160, h: 32 });
    return {
      svg: g,
      infos: [
        { lab: 'Demi-largeur de la bande', tex: '\\dfrac{2\\sigma}{\\sqrt{n}} = \\dfrac{2 \\times 1{,}71}{\\sqrt{' + n + '}} \\approx ' + nbT(e, 2), cls: 'tgt' },
        { lab: 'Moyennes dans la bande', tex: dans + '\\ \\text{sur}\\ 100', cls: 'o' }
      ],
      note: 'Chaque point est la moyenne d’un échantillon de \\(' + n + '\\) lancers de dé. Quand \\(n\\) grandit, les moyennes se resserrent autour de \\(\\mu = 3{,}5\\), et environ \\(95\\) sur \\(100\\) restent dans la bande verte.'
    };
  }

  /* ─── fabrique ─── */
  var TYPES = {
    secante: {
      etat: function () { return { h: 1.6 }; },
      ctl: function () { return [{ k: 'h', t: 'range', tex: 'h', min: -1.4, max: 2.4, step: 0.01 }]; },
      draw: secante, hauteur: 340
    },
    derivee: {
      etat: function () { return { f: 'carre', a: 1 }; },
      ctl: function (S) { var F = FUN[S.f]; return [{ t: 'choix' }, { k: 'a', t: 'range', tex: 'a', min: F.a[0], max: F.a[1], step: 0.05 }]; },
      draw: derivee, hauteur: 340
    },
    variations: {
      etat: function () { return { a: -1.7 }; },
      ctl: function () { return [{ k: 'a', t: 'range', tex: 'a', min: -2.2, max: 2.2, step: 0.05 }]; },
      draw: variations, hauteur: 350
    },
    ensembles: {
      etat: function () { return { x: 'tiers' }; },
      ctl: function () { return [{ k: 'x', t: 'boutons', q: 'Choisis un nombre', opts: Object.keys(NOMBRES).map(function (k) { return [k, '\\(' + NOMBRES[k].tex + '\\)']; }) }]; },
      draw: ensembles, hauteur: 384
    },
    intervalle: {
      etat: function () { return { a: 1, r: 2 }; },
      ctl: function () { return [{ k: 'a', t: 'range', tex: 'a', min: -4, max: 4, step: 0.5, dec: 1 }, { k: 'r', t: 'range', tex: 'r', min: 0.5, max: 3, step: 0.5, dec: 1 }]; },
      draw: intervalle, hauteur: 170
    },
    diviseurs: {
      etat: function () { return { n: 12 }; },
      ctl: function () { return [{ k: 'n', t: 'range', tex: 'n', min: 1, max: 36, step: 1, dec: 0 }]; },
      draw: diviseurs, hauteur: 236
    },
    crible: {
      etat: function () { return { e: 0 }; },
      ctl: function () { return [{ k: 'e', t: 'boutons', q: 'Les étapes du crible', opts: [[0, 'Départ'], [1, 'Multiples de 2'], [2, 'de 3'], [3, 'de 5'], [4, 'de 7']] }]; },
      draw: crible, hauteur: 446
    },
    arbre: {
      etat: function () { return { p: 0.01, se: 0.95, fp: 0.05 }; },
      ctl: function () {
        return [{ k: 'p', t: 'range', tex: 'P(M)', min: 0.01, max: 0.5, step: 0.01 },
                { k: 'se', t: 'range', tex: 'P_M(T)', min: 0.5, max: 1, step: 0.01 },
                { k: 'fp', t: 'range', tex: 'P_{\\overline{M}}(T)', min: 0, max: 0.3, step: 0.01 }];
      },
      draw: arbre, hauteur: 416
    },
    esperance: {
      etat: function () { return { a: 5 }; },
      ctl: function () { return [{ k: 'a', t: 'range', tex: 'a', min: 4, max: 20, step: 1, dec: 0 }]; },
      draw: esperance, hauteur: 330
    },
    echantillons: {
      etat: function () { return { n: 10, s: 1 }; },
      ctl: function () {
        return [{ k: 'n', t: 'range', tex: 'n', min: 5, max: 500, step: 5, dec: 0 },
                { k: 's', t: 'boutons', q: 'Refaire les 100 échantillons', opts: [[1, 'Série 1'], [2, 'Série 2'], [3, 'Série 3']] }];
      },
      draw: echantillons, hauteur: 340
    }
  };

  function monter(root) {
    var type = root.getAttribute('data-schema'), TT = TYPES[type];
    if (!TT) return;
    var S = TT.etat(), ins = {}, vals = {};
    root.innerHTML = '';
    root.classList.add('fig-i');
    var titre = root.getAttribute('data-titre');
    if (titre) root.appendChild(html('div', 'fig-titre', T(titre)));
    var zone = html('div', 'fig-svg'), infos = html('div', 'fig-info'), ctl = html('div', 'fig-ctl'), note = html('p', 'fig-note');
    root.appendChild(zone); root.appendChild(infos); root.appendChild(ctl); root.appendChild(note);

    function dessiner() {
      var d = TT.draw(S);
      zone.innerHTML = '<svg viewBox="0 0 960 ' + TT.hauteur + '" role="img" aria-label="Schéma interactif">' + d.svg + '</svg>';
      infos.innerHTML = d.infos.map(function (x) {
        return '<span class="fig-i1 ' + x.cls + '"><em>' + x.lab + '</em><b>' + K(x.tex) + '</b></span>';
      }).join('');
      note.innerHTML = T(d.note || '');
    }
    function synchroniser() {
      Object.keys(ins).forEach(function (k) {
        ins[k].value = S[k];
        if (vals[k]) vals[k].innerHTML = K(ins[k].getAttribute('data-tex') + ' = ' + nbT(+S[k], +ins[k].getAttribute('data-dec')));
      });
    }
    function maj() {
      if (S.h != null && Math.abs(S.h) < 0.005) S.h = 0.01;     /* h ≠ 0 */
      synchroniser(); dessiner();
    }
    function construire() {
      var defs = TT.ctl(S);
      ctl.innerHTML = ''; ins = {}; vals = {};
      defs.forEach(function (c) {
        if (c.t === 'choix') {
          var w = html('div', 'fig-c fig-choix', '<span class="fig-q">Choisis une fonction</span>');
          var g = html('div', 'fig-seg');
          CHOIX.forEach(function (o) {
            var bt = html('button', 'fig-chip', K('f(x) = ' + o[1]));
            bt.type = 'button';
            bt.setAttribute('aria-pressed', o[0] === S.f ? 'true' : 'false');
            bt.addEventListener('click', function () {
              S.f = o[0]; S.a = FUN[S.f].a0;
              construire(); maj();
            });
            g.appendChild(bt);
          });
          w.appendChild(g); ctl.appendChild(w);
        } else if (c.t === 'boutons') {
          var wb = html('div', 'fig-c fig-choix', '<span class="fig-q">' + (c.q || 'Choisis') + '</span>');
          var gb = html('div', 'fig-seg');
          c.opts.forEach(function (o) {
            var bt = html('button', 'fig-chip', T(o[1]));
            bt.type = 'button';
            bt.setAttribute('aria-pressed', o[0] === S[c.k] ? 'true' : 'false');
            bt.addEventListener('click', function () {
              S[c.k] = o[0];
              Array.prototype.forEach.call(gb.children, function (x) { x.setAttribute('aria-pressed', x === bt ? 'true' : 'false'); });
              maj();
            });
            gb.appendChild(bt);
          });
          wb.appendChild(gb); ctl.appendChild(wb);
        } else {
          var w2 = html('label', 'fig-c fig-range', '<span class="fig-q">Fais glisser le curseur</span><b class="fig-v"></b>');
          var inp = document.createElement('input');
          inp.type = 'range'; inp.min = c.min; inp.max = c.max; inp.step = c.step; inp.value = S[c.k];
          inp.setAttribute('data-tex', c.tex);
          inp.setAttribute('data-dec', c.dec == null ? 2 : c.dec);
          inp.setAttribute('aria-label', 'Curseur ' + c.tex);
          inp.addEventListener('input', function () { S[c.k] = +inp.value; maj(); });
          w2.appendChild(inp); ctl.appendChild(w2);
          ins[c.k] = inp; vals[c.k] = w2.querySelector('.fig-v');
        }
      });
    }
    construire(); maj();
  }

  function init() {
    var n = 0;
    function lancer() {
      Array.prototype.forEach.call(document.querySelectorAll('.fig[data-schema]'), monter);
    }
    /* KaTeX est chargé avec « defer » : on l'attend un instant si besoin */
    (function attendre() {
      if (window.katex || ++n > 100) lancer(); else setTimeout(attendre, 50);
    })();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
  window.CPSchema = { monter: monter, init: init };
})();
