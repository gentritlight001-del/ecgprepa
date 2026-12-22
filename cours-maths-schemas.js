/* ══════════════════════════════════════════════════════════════
   Schémas interactifs des chapitres de maths (cours-maths.css).
   Moteur repris de cours-particuliers/schema.js (fiche « La dérivation »).
   <div class="fig" data-schema="secante|reference|trigo|pascal|telescope|produit|transposee|suites|toile|integrale|primitive|gauss|droites|venn|fleches|arbre|binomiale|racines|taylor|plan|coordonnees|repartition|densites|escalier|niveau|coupe|partielle|gradient|extremum|plantangent|direction" data-titre="…"></div>
   Le script construit le dessin (SVG), les curseurs, les boutons et les
   valeurs lues. Toutes les écritures mathématiques sont en KaTeX (dans le
   SVG par <foreignObject>). Les couleurs viennent du CSS (classes .fig …).
   Ajouter un type = une fonction de dessin et une entrée de TYPES.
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
  function T(s) {                           /* texte français avec des \( … \) */
    return String(s).split(/(\\\(.+?\\\))/).map(function (q, i) {
      return i % 2 ? K(q.slice(2, -2)) : q.replace(/ (?=[:;!?])/g, '\u00a0');      /* jamais de « : » en début de ligne */
    }).join('');
  }
  function nb(v, n) {
    if (!isFinite(v)) return '∞';
    n = n == null ? 2 : n;
    var s = (Math.round(v * Math.pow(10, n)) / Math.pow(10, n)).toFixed(n);
    if (/^-0[.,]?0*$/.test(s)) s = s.slice(1);
    return s.replace('.', ',').replace('-', '−');
  }
  function nbT(v, n) { return nb(v, n).replace(',', '{,}').replace('−', '-'); }
  function nbC(v) { return nbT(v, 2).replace(/\{,\}00$/, '').replace(/(\{,\}\d)0$/, '$1'); }   /* sans zéros inutiles */
  function html(tag, cls, inner) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (inner != null) e.innerHTML = inner;
    return e;
  }

  /* ─── dessin ─── */
  var uid = 0;
  function repere(box, xr, yr) {
    return {
      x0: box[0], y0: box[1], x1: box[2], y1: box[3], cx: 'cm' + (++uid), xr: xr, yr: yr,
      X: function (x) { return box[0] + (x - xr[0]) / (xr[1] - xr[0]) * (box[2] - box[0]); },
      Y: function (y) { return box[3] - (y - yr[0]) / (yr[1] - yr[0]) * (box[3] - box[1]); }
    };
  }
  function axes(r) {
    var xr = r.xr, yr = r.yr;
    var ya = (yr[0] < 0 && yr[1] > 0) ? r.Y(0) : r.y1, xa = (xr[0] < 0 && xr[1] > 0) ? r.X(0) : r.x0;
    return '<line class="ax" x1="' + r.x0 + '" y1="' + ya.toFixed(1) + '" x2="' + r.x1 + '" y2="' + ya.toFixed(1) + '"/>' +
           '<line class="ax" x1="' + xa.toFixed(1) + '" y1="' + r.y1 + '" x2="' + xa.toFixed(1) + '" y2="' + r.y0 + '"/>';
  }
  function clip(r) {
    return '<clipPath id="' + r.cx + '"><rect x="' + r.x0 + '" y="' + (r.y0 - 4) + '" width="' + (r.x1 - r.x0) + '" height="' + (r.y1 - r.y0 + 8) + '"/></clipPath>';
  }
  /* courbe en morceaux : coupée là où f n'est pas définie (trou en 0 pour 1/x…) */
  function courbe(r, f, dom, cls, trou) {
    var d = '', n = 400, a = Math.max(r.xr[0], dom[0]), b = Math.min(r.xr[1], dom[1]), lev = true;
    var haut = r.yr[1] + (r.yr[1] - r.yr[0]), bas = r.yr[0] - (r.yr[1] - r.yr[0]);
    for (var i = 0; i <= n; i++) {
      var x = a + (b - a) * i / n, y = f(x);
      if (trou != null && Math.abs(x - trou) < (b - a) / n * 0.6) { lev = true; continue; }
      if (!isFinite(y) || y > haut || y < bas) { lev = true; continue; }
      d += (lev ? 'M' : 'L') + r.X(x).toFixed(1) + ',' + r.Y(y).toFixed(1);
      lev = false;
    }
    return '<path class="' + (cls || 'cv') + '" d="' + d + '"/>';
  }
  function droite(r, a, fa, m, cls) {
    var xr = r.xr;
    return '<line class="' + cls + '" x1="' + r.X(xr[0]).toFixed(1) + '" y1="' + r.Y(fa + m * (xr[0] - a)).toFixed(1) +
           '" x2="' + r.X(xr[1]).toFixed(1) + '" y2="' + r.Y(fa + m * (xr[1] - a)).toFixed(1) + '"/>';
  }
  function trait(r, x1, y1, x2, y2, cls) {
    return '<line class="' + cls + '" x1="' + r.X(x1).toFixed(1) + '" y1="' + r.Y(y1).toFixed(1) + '" x2="' + r.X(x2).toFixed(1) + '" y2="' + r.Y(y2).toFixed(1) + '"/>';
  }
  function point(r, x, y, cls) {
    return '<circle class="' + (cls || 'pt') + '" cx="' + r.X(x).toFixed(1) + '" cy="' + r.Y(y).toFixed(1) + '" r="8"/>';
  }
  function lbl(x, y, tex, o) {               /* étiquette KaTeX ; (x, y) = ancrage, y au milieu de la ligne */
    o = o || {};
    var w = o.w || 360, h = o.h || 48, an = o.an || 'start';
    var x0 = an === 'end' ? x - w : (an === 'middle' ? x - w / 2 : x);
    var jc = an === 'end' ? 'flex-end' : (an === 'middle' ? 'center' : 'flex-start');
    return '<foreignObject class="fo" x="' + x0.toFixed(1) + '" y="' + (y - h / 2).toFixed(1) + '" width="' + w + '" height="' + h + '">' +
           '<div class="fo-d ' + (o.cls || '') + '" style="justify-content:' + jc + '">' + K(tex) + '</div></foreignObject>';
  }

  /* ─── 1. sécante : de la pente de la sécante au nombre dérivé (f(x) = x², x₀ = 1) ─── */
  function secante(S) {
    var h = S.h, a = 1, b = a + h;
    var f = function (x) { return x * x; };
    var r = repere([70, 24, 930, 300], [-1.6, 3.6], [-1, 9]), fa = f(a), fb = f(b), m = 2 + h;
    var g = '<defs>' + clip(r) + '</defs>' + axes(r) + '<g clip-path="url(#' + r.cx + ')">' +
      courbe(r, f, [-Infinity, Infinity]) + droite(r, a, fa, 2, 'tg') + droite(r, a, fa, m, 'sc') +
      trait(r, a, fa, b, fa, 'gd') + trait(r, b, fa, b, fb, 'gd') +
      point(r, a, fa, 'pt fixe') + point(r, b, fb) + '</g>' +
      lbl(r.X(a) - 16, r.Y(fa) - 26, 'A', { an: 'end', cls: 'b', w: 60 }) +
      lbl(r.X(b) + (h > 0 ? 16 : -16), r.Y(fb) - 22, 'M', { an: h > 0 ? 'start' : 'end', cls: 'o', w: 60 }) +
      lbl((r.X(a) + r.X(b)) / 2, r.Y(fa) + (Math.abs(h) < 0.25 ? 34 : -22), 'h', { an: 'middle', cls: 'g', w: 80 });
    return {
      svg: g,
      infos: [
        { lab: 'Pente de la sécante (AM)', tex: '\\dfrac{f(1+h)-f(1)}{h} = 2 + h = ' + nbT(m, 3), cls: 'o' },
        { lab: 'Pente de la tangente en A', tex: "f'(1) = 2", cls: 'tgt' }
      ],
      note: Math.abs(h) < 0.15 ? '\\(h\\) est presque nul : la sécante se confond presque avec la tangente.'
                               : 'Rapproche \\(h\\) de \\(0\\) : la sécante (orange) se rapproche de la tangente (verte).'
    };
  }

  /* ─── 2. courbes des fonctions de référence ─── */
  var REF = {
    exp:     { tex: 'e^x', f: Math.exp, dom: [-Infinity, Infinity], xr: [-3.2, 3.2], yr: [-1, 8], x: [-3, 2], x0: 1,
               as: [{ y: 0 }], defi: '\\mathbb{R}',
               note: 'Toujours strictement positive et strictement croissante. \\(\\lim_{x \\to -\\infty} e^x = 0\\) (asymptote \\(y = 0\\)) et \\(\\lim_{x \\to +\\infty} e^x = +\\infty\\).' },
    ln:      { tex: '\\ln x', f: Math.log, dom: [1e-6, Infinity], xr: [-0.6, 8], yr: [-3.2, 2.6], x: [0.08, 8], x0: Math.E,
               as: [{ x: 0 }], defi: ']0, +\\infty[',
               note: 'Strictement croissante, \\(\\ln 1 = 0\\) et \\(\\ln e = 1\\). \\(\\lim_{x \\to 0^+} \\ln x = -\\infty\\) (asymptote \\(x = 0\\)) et \\(\\lim_{x \\to +\\infty} \\ln x = +\\infty\\).' },
    carre:   { tex: 'x^2', f: function (x) { return x * x; }, dom: [-Infinity, Infinity], xr: [-3.2, 3.2], yr: [-1, 9], x: [-2.9, 2.9], x0: 1.5,
               as: [], defi: '\\mathbb{R}',
               note: 'Paire : la courbe est symétrique par rapport à l\'axe des ordonnées. Décroissante sur \\(]-\\infty, 0]\\), croissante sur \\([0, +\\infty[\\).' },
    inverse: { tex: '\\dfrac{1}{x}', f: function (x) { return 1 / x; }, dom: [-Infinity, Infinity], trou: 0, xr: [-4.5, 4.5], yr: [-4.5, 4.5], x: [-4, 4], x0: 1,
               as: [], defi: '\\mathbb{R}^*', interdit: 0,
               note: 'Impaire : la courbe est symétrique par rapport à l\'origine. Décroissante sur \\(]-\\infty, 0[\\) et sur \\(]0, +\\infty[\\), mais pas sur \\(\\mathbb{R}^*\\) tout entier.' },
    racine:  { tex: '\\sqrt{x}', f: Math.sqrt, dom: [0, Infinity], xr: [-0.6, 9], yr: [-0.6, 3.6], x: [0, 9], x0: 4,
               as: [], defi: '[0, +\\infty[',
               note: 'Définie en \\(0\\) mais pas dérivable en \\(0\\) : la tangente y est verticale. Croissante sur \\([0, +\\infty[\\).' },
    arctan:  { tex: '\\arctan x', f: Math.atan, dom: [-Infinity, Infinity], xr: [-7, 7], yr: [-2.1, 2.1], x: [-6.5, 6.5], x0: 1,
               as: [{ y: Math.PI / 2, tex: 'y = \\frac{\\pi}{2}' }, { y: -Math.PI / 2, tex: 'y = -\\frac{\\pi}{2}' }], defi: '\\mathbb{R}',
               note: 'Impaire, strictement croissante et bornée : \\(|\\arctan x| < \\frac{\\pi}{2}\\). Deux asymptotes horizontales, \\(y = \\frac{\\pi}{2}\\) et \\(y = -\\frac{\\pi}{2}\\).' }
  };
  var REF_CHOIX = [['exp', 'e^x'], ['ln', '\\ln x'], ['carre', 'x^2'], ['inverse', '\\frac{1}{x}'], ['racine', '\\sqrt{x}'], ['arctan', '\\arctan x']];
  function reference(S) {
    var F = REF[S.f], x = S.x;
    if (F.interdit != null && Math.abs(x - F.interdit) < 0.05) x = S.x = (x < 0 ? -0.05 : 0.05);
    var r = repere([60, 30, 930, 380], F.xr, F.yr), y = F.f(x);
    var g = '<defs>' + clip(r) + '</defs>' + axes(r) + '<g clip-path="url(#' + r.cx + ')">';
    F.as.forEach(function (a) {
      g += a.y != null ? trait(r, F.xr[0], a.y, F.xr[1], a.y, 'as') : trait(r, a.x, F.yr[0], a.x, F.yr[1], 'as');
    });
    g += courbe(r, F.f, F.dom, 'cv', F.trou);
    if (isFinite(y)) g += trait(r, x, 0, x, y, 'gd') + trait(r, 0, y, x, y, 'gd') + point(r, x, y);
    g += '</g>';
    F.as.forEach(function (a) { if (a.tex) g += lbl(r.x1 - 6, r.Y(a.y) + (a.y > 0 ? 22 : -22), a.tex, { an: 'end', cls: 'g sm', w: 200, h: 40 }); });
    g += lbl(r.x0 + 12, r.y0 + 18, 'y = ' + F.tex, { cls: 'b', w: 360 });
    return {
      svg: g,
      infos: [
        { lab: 'Définie sur', tex: F.defi, cls: '' },
        { lab: 'Le point de la courbe', tex: 'x = ' + nbT(x, 2) + ' \\quad f(x) = ' + nbT(y, 3), cls: 'o' }
      ],
      note: F.note
    };
  }

  /* ─── 3. cercle trigonométrique, et courbes de cos et sin ─── */
  var PI = Math.PI;
  function fracPi(n, d) {                    /* n π / d, réduit, en KaTeX */
    if (n === 0) return '0';
    var a = n, b = d;
    while (b) { var t = b; b = a % b; a = t; }
    n /= a; d /= a;
    var num = (n === 1 ? '' : n) + '\\pi';
    return d === 1 ? num : '\\dfrac{' + num + '}{' + d + '}';
  }
  function remarquable(t) {                  /* angle multiple de π/6 ou de π/4 ? */
    var n = Math.round(t * 12 / PI);
    if (Math.abs(t - n * PI / 12) > 1e-6 || (n % 2 && n % 3)) return null;
    return n;
  }
  function exact(v) {                        /* valeur exacte d'un cos ou sin remarquable */
    var m = Math.abs(v), s = v < -1e-9 ? '-' : '';
    var V = [[0, '0'], [0.5, '\\dfrac{1}{2}'], [Math.SQRT1_2, '\\dfrac{1}{\\sqrt{2}}'], [Math.sqrt(3) / 2, '\\dfrac{\\sqrt{3}}{2}'], [1, '1']];
    for (var i = 0; i < V.length; i++) if (Math.abs(m - V[i][0]) < 1e-9) return (V[i][0] === 0 ? '' : s) + V[i][1];
    return null;
  }
  var ANGLES = [0, 2, 3, 4, 6, 12].map(function (n) { return [n * PI / 12, fracPi(n, 12)]; });
  function trigo(S) {
    var t = S.t, c = Math.cos(t), s = Math.sin(t);
    var C = repere([30, 25, 360, 355], [-1.3, 1.3], [-1.3, 1.3]);
    var G = repere([420, 40, 940, 330], [0, 2 * PI], [-1.3, 1.3]);
    var g = axes(C) + '<circle class="cv fin" cx="' + C.X(0) + '" cy="' + C.Y(0) + '" r="' + (C.X(1) - C.X(0)).toFixed(1) + '"/>';
    /* arc de l'angle */
    var ra = 0.28, pa = [];
    for (var i = 0; i <= 40; i++) { var u = t * i / 40; pa.push(C.X(ra * Math.cos(u)).toFixed(1) + ',' + C.Y(ra * Math.sin(u)).toFixed(1)); }
    if (t > 0.02) g += '<polyline class="arc" points="' + pa.join(' ') + '"/>';
    g += trait(C, c, s, c, 0, 'gd') + trait(C, c, s, 0, s, 'gd') +
         trait(C, 0, 0, c, 0, 'seg-c') + trait(C, 0, 0, 0, s, 'seg-s') + trait(C, 0, 0, c, s, 'ray') + point(C, c, s);
    g += lbl(C.X(c * 1.13) + (c >= 0 ? 6 : -6), C.Y(s * 1.13), 'M', { an: c >= 0 ? 'start' : 'end', cls: 'o', w: 50 });
    if (Math.abs(c) > 0.18) g += lbl(C.X(c / 2), C.Y(0) + (s >= 0 ? 26 : -26), '\\cos \\theta', { an: 'middle', cls: 'o sm', w: 140, h: 40 });
    /* « sin θ » de l'autre côté de l'axe que M, loin du rayon OM */
    if (Math.abs(s) > 0.18) g += lbl(C.X(0) + (c >= 0 ? -10 : 10), C.Y(s * 0.6), '\\sin \\theta', { an: c >= 0 ? 'end' : 'start', cls: 'tgt sm', w: 140, h: 40 });
    /* courbes de cos et sin sur [0, 2π] */
    g += axes(G) + courbe(G, Math.cos, [0, 2 * PI], 'cv o2 fin') + courbe(G, Math.sin, [0, 2 * PI], 'cv d2 fin');
    [1, 2, 3, 4].forEach(function (k) {
      var xk = G.X(k * PI / 2);
      g += '<line class="ax" x1="' + xk.toFixed(1) + '" y1="' + (G.Y(0) - 6).toFixed(1) + '" x2="' + xk.toFixed(1) + '" y2="' + (G.Y(0) + 6).toFixed(1) + '"/>' +
           lbl(xk, G.Y(0) + 30, fracPi(k, 2), { an: 'middle', cls: 'g sm', w: 80, h: 46 });
    });
    g += trait(G, t, -1.3, t, 1.3, 'gd') + point(G, t, c) + point(G, t, s, 'pt-t');
    g += lbl(G.x1, G.y0 - 14, '\\color{#c2410c}{\\cos} \\quad \\color{#0f766e}{\\sin}', { an: 'end', cls: 'sm', w: 260, h: 40 });
    var n = remarquable(t), tt = n == null ? nbT(t, 2) : fracPi(n, 12);
    var ce = n == null ? null : exact(c), se = n == null ? null : exact(s);
    return {
      svg: g,
      infos: [
        { lab: 'L\'angle', tex: '\\theta = ' + tt, cls: '' },
        { lab: 'Abscisse de M', tex: '\\cos \\theta = ' + (ce || nbT(c, 3)), cls: 'o' },
        { lab: 'Ordonnée de M', tex: '\\sin \\theta = ' + (se || nbT(s, 3)), cls: 'tgt' }
      ],
      note: 'Le point \\(M\\) du cercle de rayon \\(1\\) a pour coordonnées \\((\\cos \\theta, \\sin \\theta)\\) : d\'où \\(\\cos^2 \\theta + \\sin^2 \\theta = 1\\) et \\(-1 \\leq \\cos \\theta, \\sin \\theta \\leq 1\\).'
    };
  }


  /* ─── 4. triangle de Pascal : chaque nombre est la somme des deux au-dessus ─── */
  function binom(n, k) {
    if (k < 0 || k > n) return 0;
    var r = 1;
    for (var i = 1; i <= k; i++) r = r * (n - k + i) / i;
    return Math.round(r);
  }
  var PAS_N = 7, PAS_DX = 84, PAS_DY = 52, PAS_W = 820, PAS_CX = 470;
  function pasPos(n, k) { return [PAS_CX + (k - n / 2) * PAS_DX, 34 + n * PAS_DY]; }
  function pascal(S) {
    var n = S.n, k = S.k, g = '', c = pasPos(n, k);
    var par = [[n - 1, k - 1], [n - 1, k]].filter(function (q) { return q[1] >= 0 && q[1] <= q[0]; });
    par.forEach(function (q) {
      var a = pasPos(q[0], q[1]);
      g += '<line class="sc" x1="' + a[0].toFixed(1) + '" y1="' + a[1] + '" x2="' + c[0].toFixed(1) + '" y2="' + c[1] + '"/>';
    });
    for (var i = 0; i <= PAS_N; i++) {
      for (var j = 0; j <= i; j++) {
        var p = pasPos(i, j), sel = (i === n && j === k), pa = par.some(function (q) { return q[0] === i && q[1] === j; });
        g += '<circle class="pas' + (sel ? ' sel' : pa ? ' par' : '') + '" data-clic="' + i + ',' + j + '" cx="' + p[0].toFixed(1) + '" cy="' + p[1] + '" r="23"/>' +
             lbl(p[0], p[1], String(binom(i, j)), { an: 'middle', cls: 'pas-t' + (sel ? ' sel' : pa ? ' par' : ''), w: 60, h: 40 });
      }
      g += lbl(18, pasPos(i, 0)[1], 'n = ' + i, { cls: 'g sm', w: 110, h: 40 });
    }
    var a = binom(n - 1, k - 1), b = binom(n - 1, k);
    var bord = (k === 0 || k === n);
    return {
      svg: g,
      infos: [
        { lab: 'Le nombre choisi', tex: '\\dbinom{' + n + '}{' + k + '} = ' + binom(n, k), cls: '' },
        { lab: 'Formule de Pascal', tex: '\\dbinom{' + (n - 1) + '}{' + (k - 1) + '} + \\dbinom{' + (n - 1) + '}{' + k + '} = ' + a + ' + ' + b + ' = ' + (a + b), cls: 'o' }
      ],
      note: bord ? 'Au bord du triangle, un des deux termes est un \\(\\binom{n-1}{-1}\\) ou un \\(\\binom{n-1}{n}\\), qui vaut \\(0\\) : on retrouve \\(1\\).'
                 : 'Clique sur un nombre (ou utilise les curseurs) : il est la somme des deux nombres situés au-dessus de lui.'
    };
  }

  /* ─── 5. somme télescopique : les termes du milieu s'annulent ─── */
  function telescope(S) {
    var n = S.n, g = '', y0 = 44, dy = 78, xa = 250, xb = 470;
    function frac(k) { return k === 1 ? '1' : '\\dfrac{1}{' + k + '}'; }
    for (var k = 1; k <= n; k++) {
      var y = y0 + (k - 1) * dy, premier = (k === 1), dernier = (k === n);
      g += lbl(40, y, 'k = ' + k, { cls: 'g sm', w: 120, h: 44 });
      g += lbl(xa - 70, y, '\\Big(', { an: 'middle', w: 40, h: 70 }) + lbl(xb + 70, y, '\\Big)', { an: 'middle', w: 40, h: 70 });
      g += lbl(xa, y, frac(k), { an: 'middle', cls: premier ? 'b' : 'barre', w: 90, h: 70 });
      g += lbl((xa + xb) / 2, y, '-', { an: 'middle', w: 40, h: 44 });
      g += lbl(xb, y, frac(k + 1), { an: 'middle', cls: dernier ? 'o' : 'barre', w: 90, h: 70 });
      if (!premier) g += '<line class="bar" x1="' + (xa - 26) + '" y1="' + (y - 18) + '" x2="' + (xa + 26) + '" y2="' + (y + 18) + '"/>';
      if (!dernier) {
        g += '<line class="bar" x1="' + (xb - 26) + '" y1="' + (y - 18) + '" x2="' + (xb + 26) + '" y2="' + (y + 18) + '"/>';
        g += '<line class="gd" x1="' + (xb - 36) + '" y1="' + (y + 26) + '" x2="' + (xa + 36) + '" y2="' + (y + dy - 26) + '"/>';
      }
      if (k < n) g += lbl(xb + 108, y + dy / 2, '+', { an: 'middle', cls: 'g', w: 40, h: 40 });
    }
    var yr = y0 + n * dy - 4;
    g += '<line class="ax" x1="160" y1="' + (yr - 24) + '" x2="580" y2="' + (yr - 24) + '"/>';
    g += lbl(360, yr + 10, 'S_' + n + ' = 1 - \\dfrac{1}{' + (n + 1) + '} = \\dfrac{' + n + '}{' + (n + 1) + '}', { an: 'middle', cls: 'b', w: 520, h: 60 });
    return {
      svg: g,
      hauteur: yr + 50,
      infos: [
        { lab: 'Le premier terme', tex: '1', cls: 'b' },
        { lab: 'Le dernier terme', tex: '-\\dfrac{1}{' + (n + 1) + '}', cls: 'o' }
      ],
      note: 'Chaque \\(-\\frac{1}{k+1}\\) d\'une ligne s\'annule avec le \\(+\\frac{1}{k+1}\\) de la ligne suivante (en pointillés) : il ne reste que le premier et le dernier terme.'
    };
  }


  /* ─── 6. matrices : dessin d'un tableau de coefficients ─── */
  var MCW = 66, MCH = 54;
  function matrice(M, x0, y0, o) {          /* o.on(i, j) → classe de la case ; o.clic : préfixe de data-clic */
    o = o || {};
    var n = M.length, p = M[0].length, g = '', h = n * MCH, w = p * MCW;
    for (var i = 0; i < n; i++) for (var j = 0; j < p; j++) {
      var c = o.on ? o.on(i, j) : '', x = x0 + j * MCW, y = y0 + i * MCH;
      g += '<rect class="cel ' + c + '"' + (o.clic ? ' data-clic="' + o.clic + ',' + i + ',' + j + '"' : '') + ' x="' + (x + 3) + '" y="' + (y + 3) + '" width="' + (MCW - 6) + '" height="' + (MCH - 6) + '" rx="8"/>' +
           lbl(x + MCW / 2, y + MCH / 2, String(M[i][j]).replace('-', '-'), { an: 'middle', cls: 'cel-t ' + c, w: MCW, h: MCH });
    }
    /* parenthèses */
    g += '<path class="par-m" d="M' + (x0 - 2) + ',' + (y0 + 4) + ' q-14,' + (h / 2 - 4) + ' 0,' + (h - 8) + '"/>' +
         '<path class="par-m" d="M' + (x0 + w + 2) + ',' + (y0 + 4) + ' q14,' + (h / 2 - 4) + ' 0,' + (h - 8) + '"/>';
    return g;
  }
  function signe(v) { return v < 0 ? '(' + v + ')' : String(v); }

  /* produit matriciel en tableau : B en haut, A à gauche, C = A × B dans le tableau */
  var PA = [[1, 2, 3], [0, -1, 2]], PB = [[2, 1], [0, 3], [1, -1]];
  function produit(S) {
    var i = S.i, j = S.j, r = PB.length;
    var C = PA.map(function (l) { return PB[0].map(function (_, c) { var t = 0; for (var k = 0; k < r; k++) t += l[k] * PB[k][c]; return t; }); });
    var xb = 330, yb = 46, xa = xb - 3 * MCW - 40, ya = yb + r * MCH + 34;
    var g = '';
    g += lbl(xb + 2 * MCW + 28, yb + r * MCH / 2, 'B', { cls: 'b', w: 60 });
    g += lbl(xa - 28, ya + MCH, 'A', { an: 'end', cls: 'b', w: 60 });
    g += lbl(xb + 2 * MCW + 28, ya + MCH, 'C = A \\times B', { cls: 'b', w: 220 });
    g += '<line class="as" x1="' + (xb - 20) + '" y1="' + (yb - 10) + '" x2="' + (xb - 20) + '" y2="' + (ya + 2 * MCH + 6) + '"/>' +
         '<line class="as" x1="' + (xa - 10) + '" y1="' + (ya - 17) + '" x2="' + (xb + 2 * MCW + 16) + '" y2="' + (ya - 17) + '"/>';
    g += matrice(PB, xb, yb, { on: function (a, b) { return b === j ? 'lu' : ''; } });
    g += matrice(PA, xa, ya, { on: function (a) { return a === i ? 'lu' : ''; } });
    g += matrice(C, xb, ya, { clic: 'c', on: function (a, b) { return a === i && b === j ? 'sel' : 'vide'; } });
    var termes = [], nums = [];
    for (var k = 0; k < r; k++) { termes.push('a_{' + (i + 1) + (k + 1) + '}b_{' + (k + 1) + (j + 1) + '}'); nums.push(signe(PA[i][k]) + ' \\times ' + signe(PB[k][j])); }
    return {
      svg: g,
      infos: [
        { lab: 'Le coefficient choisi', tex: 'c_{' + (i + 1) + (j + 1) + '} = ' + termes.join(' + '), cls: '' },
        { lab: 'Le calcul', tex: nums.join(' + ') + ' = ' + C[i][j], cls: 'o' }
      ],
      note: 'Clique sur une case de \\(C\\) : on la remplit avec la ligne de \\(A\\) à sa gauche et la colonne de \\(B\\) au-dessus d\'elle, terme à terme. \\(A\\) a \\(3\\) colonnes et \\(B\\) a \\(3\\) lignes : le produit est possible.'
    };
  }

  /* transposée : le coefficient (i, j) de A devient le coefficient (j, i) de tA */
  var TA = [[1, 2, 3], [4, 5, 6]];
  function transposee(S) {
    var i = S.i, j = S.j, t = TA[0].map(function (_, c) { return TA.map(function (l) { return l[c]; }); });
    var xa = 90, ya = 80, xt = 450, yt = 40, g = '';
    g += lbl(xa + 1.5 * MCW, ya - 30, 'A \\in \\mathcal{M}_{2,3}(\\mathbb{R})', { an: 'middle', cls: 'b sm', w: 300, h: 40 });
    g += lbl(xt + MCW, yt + 3 * MCH + 30, '{}^tA \\in \\mathcal{M}_{3,2}(\\mathbb{R})', { an: 'middle', cls: 'b sm', w: 300, h: 40 });
    g += '<line class="as" x1="' + (xa + 6) + '" y1="' + (ya + 6) + '" x2="' + (xa + 2 * MCW + 30) + '" y2="' + (ya + 2 * MCH + 30) + '"/>';
    g += matrice(TA, xa, ya, { clic: 'a', on: function (a, b) { return a === i && b === j ? 'sel' : (a === b ? 'diag' : ''); } });
    g += matrice(t, xt, yt, { clic: 't', on: function (a, b) { return a === j && b === i ? 'lu' : (a === b ? 'diag' : ''); } });
    g += '<path class="sc" d="M' + (xa + 3 * MCW + 26) + ',' + (ya + MCH) + ' C' + (xa + 3 * MCW + 90) + ',' + (ya + MCH - 40) + ' ' + (xt - 90) + ',' + (yt + 1.5 * MCH - 40) + ' ' + (xt - 26) + ',' + (yt + 1.5 * MCH) + '" marker-end="url(#fl-t)"/>';
    g = '<defs><marker id="fl-t" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#c2410c"/></marker></defs>' + g;
    return {
      svg: g,
      infos: [
        { lab: 'Dans A', tex: 'a_{' + (i + 1) + ',' + (j + 1) + '} = ' + TA[i][j], cls: 'b' },
        { lab: 'Dans la transposée', tex: '({}^tA)_{' + (j + 1) + ',' + (i + 1) + '} = ' + TA[i][j], cls: 'o' }
      ],
      note: 'Clique sur un coefficient : la ligne \\(' + (i + 1) + '\\) de \\(A\\) devient la colonne \\(' + (i + 1) + '\\) de \\({}^tA\\). Les coefficients diagonaux (en couleur pâle) ne bougent pas.'
    };
  }


  /* ─── 7. suites : les termes u_n pour n de 0 à 20 ─── */
  function suites(S) {
    var q = S.q, geo = S.t === 'geo', xr = [-0.8, 20.8], yr = [-3, 5];
    var r = repere([70, 20, 930, 300], xr, yr), u = [], g = '';
    u[0] = geo ? 1 : 0;
    for (var n = 1; n <= 20; n++) u[n] = geo ? u[n - 1] * q : q * u[n - 1] + 1;
    var conv = geo ? (Math.abs(q) < 1 || Math.abs(q - 1) < 1e-9) : Math.abs(q) < 1;
    var lim = geo ? (Math.abs(q - 1) < 1e-9 ? 1 : 0) : 1 / (1 - q);
    g += '<defs>' + clip(r) + '</defs>' + axes(r);
    [5, 10, 15, 20].forEach(function (k) {
      g += '<line class="ax" x1="' + r.X(k).toFixed(1) + '" y1="' + (r.Y(0) - 6).toFixed(1) + '" x2="' + r.X(k).toFixed(1) + '" y2="' + (r.Y(0) + 6).toFixed(1) + '"/>' +
           lbl(r.X(k), r.Y(0) + 26, String(k), { an: 'middle', cls: 'g sm', w: 60, h: 36 });
    });
    g += '<g clip-path="url(#' + r.cx + ')">';
    if (conv) g += trait(r, xr[0], lim, xr[1], lim, 'gd');
    for (var k = 0; k <= 20; k++) if (isFinite(u[k]) && u[k] > yr[0] - 1 && u[k] < yr[1] + 1) g += point(r, k, u[k], 'pt-s');
    g += '</g>';
    g += lbl(r.x1, r.Y(0) - 22, 'n', { an: 'end', cls: 'g sm', w: 40, h: 36 });
    if (conv && (!geo || lim !== 0)) g += lbl(r.x1 - 6, r.Y(lim) - 22, (geo ? '' : '\\ell = ') + nbT(lim, 2), { an: 'end', cls: 'b sm', w: 200, h: 36 });
    var verdict, qt = nbT(q, 2);
    if (geo) verdict = Math.abs(q - 1) < 1e-9 ? 'q = 1 : \\text{ suite constante, limite } 1' : (Math.abs(q) < 1 ? '|q| < 1 : \\text{ converge vers } 0' : (q > 1 ? 'q > 1 : \\text{ diverge vers } +\\infty' : 'q \\leq -1 : \\text{ pas de limite}'));
    else verdict = Math.abs(q) < 1 ? '|a| < 1 : \\text{ converge vers } \\ell = \\tfrac{1}{1-a} = ' + nbT(lim, 2) : (Math.abs(q - 1) < 1e-9 ? 'a = 1 : u_n = n \\text{, diverge vers } +\\infty' : (q > 1 ? 'a > 1 : \\text{ diverge vers } +\\infty' : 'a \\leq -1 : \\text{ pas de limite}'));
    return {
      svg: g,
      infos: [
        { lab: 'La suite', tex: geo ? 'u_0 = 1, \\quad u_{n+1} = ' + qt + '\\, u_n' : 'u_0 = 0, \\quad u_{n+1} = ' + qt + '\\, u_n + 1', cls: '' },
        { lab: 'Son comportement', tex: verdict, cls: conv ? 'b' : 'o' }
      ],
      note: geo ? 'Les points sont les termes \\(u_n = q^n\\). Au-delà de \\(|q| = 1\\), ils sortent vite du cadre ou oscillent sans se rapprocher d\'une valeur.'
                : 'Le pointillé est le point fixe \\(\\ell\\), solution de \\(\\ell = a\\ell + 1\\). Pour \\(|a| < 1\\), \\(u_n - \\ell\\) est géométrique de raison \\(a\\) et tend vers \\(0\\).'
    };
  }

  /* ─── 8. suite u_{n+1} = f(u_n) : l'escalier (ou l'escargot) ─── */
  var TOILE = {
    racine: { tex: '\\sqrt{x+2}', f: function (x) { return Math.sqrt(x + 2); }, dom: [-2, Infinity], xr: [-0.6, 3.4], u: [-2, 3.3], u0: 0,
              note: 'L\'escalier monte vers l\'intersection avec \\(y = x\\) : la limite vérifie \\(L = \\sqrt{L + 2}\\), d\'où \\(L^2 = L + 2\\) et \\(L = 2\\) (l\'autre solution, \\(-1\\), est négative).' },
    inverse: { tex: '1 + \\dfrac{1}{x}', f: function (x) { return 1 + 1 / x; }, dom: [0.05, Infinity], xr: [0, 3.4], u: [0.35, 3.3], u0: 0.5,
              note: 'Ici les termes tournent autour de la limite (en escargot). \\(L = 1 + \\frac{1}{L}\\) donne \\(L^2 - L - 1 = 0\\), dont la solution positive est \\(L = \\frac{1 + \\sqrt{5}}{2} \\approx 1{,}618\\).' },
    carre:  { tex: 'x^2', f: function (x) { return x * x; }, dom: [-Infinity, Infinity], xr: [-0.15, 1.7], u: [0, 1.25], u0: 0.9,
              note: '\\(L = L^2\\) a deux solutions, \\(0\\) et \\(1\\). Si \\(0 \\leq u_0 < 1\\), la suite tend vers \\(0\\) ; si \\(u_0 > 1\\), elle tend vers \\(+\\infty\\) : l\'équation donne les limites possibles, pas l\'existence.' }
  };
  var TOILE_CHOIX = [['racine', 'f(x) = \\sqrt{x+2}'], ['inverse', 'f(x) = 1 + \\frac{1}{x}'], ['carre', 'f(x) = x^2']];
  function toile(S) {
    var F = TOILE[S.f], u = S.u0, xr = F.xr;
    var r = repere([250, 16, 710, 476], xr, xr), g = '<defs>' + clip(r) + '</defs>' + axes(r) + '<g clip-path="url(#' + r.cx + ')">';
    g += trait(r, xr[0], xr[0], xr[1], xr[1], 'as') + courbe(r, F.f, F.dom);
    var d = 'M' + r.X(u).toFixed(1) + ',' + r.Y(0).toFixed(1), vals = [u];
    for (var k = 0; k < 14; k++) {
      var v = F.f(u);
      if (!isFinite(v) || v > xr[1] * 4) break;
      d += ' L' + r.X(u).toFixed(1) + ',' + r.Y(v).toFixed(1) + ' L' + r.X(v).toFixed(1) + ',' + r.Y(v).toFixed(1);
      u = v; vals.push(v);
    }
    g += '<path class="tl" d="' + d + '"/>' + point(r, vals[0], 0) + '</g>';
    g += lbl(r.X(vals[0]), r.Y(0) + 24, 'u_0', { an: 'middle', cls: 'o sm', w: 60, h: 36 });
    g += lbl(r.x1 + 8, r.Y(xr[1] * 0.96), 'y = x', { cls: 'g sm', w: 120, h: 36 });
    g += lbl(r.x1 + 8, r.y0 + 60, 'y = ' + F.tex, { cls: 'b sm', w: 240, h: 50 });
    return {
      svg: g,
      infos: vals.slice(0, 5).map(function (x, i) { return { lab: i === 0 ? 'Les premiers termes' : ' ', tex: 'u_' + i + ' \\approx ' + nbT(x, 3), cls: i === 0 ? 'o' : '' }; }),
      note: F.note
    };
  }


  /* ─── 9. intégrales : aire algébrique, primitive F(x) = ∫ f ─── */
  function aires(r, f, a, b) {               /* polygones de la partie positive et de la partie négative */
    var n = 160, lo = Math.min(a, b), hi = Math.max(a, b), pos = [], neg = [];
    for (var i = 0; i <= n; i++) {
      var x = lo + (hi - lo) * i / n, y = f(x);
      pos.push(r.X(x).toFixed(1) + ',' + r.Y(Math.max(y, 0)).toFixed(1));
      neg.push(r.X(x).toFixed(1) + ',' + r.Y(Math.min(y, 0)).toFixed(1));
    }
    var b0 = r.X(hi).toFixed(1) + ',' + r.Y(0).toFixed(1) + ' ' + r.X(lo).toFixed(1) + ',' + r.Y(0).toFixed(1);
    return '<polygon class="ai-p" points="' + pos.join(' ') + ' ' + b0 + '"/><polygon class="ai-n" points="' + neg.join(' ') + ' ' + b0 + '"/>';
  }
  var INTF = {
    carre: { tex: 't^2', Ftex: '\\frac{t^3}{3}', f: function (t) { return t * t; }, F: function (t) { return t * t * t / 3; }, xr: [-2, 2.6], yr: [-1, 5.5], a: -1, b: 2,
             note: '\\(t^2 \\geq 0\\) : l\'intégrale est l\'aire sous la courbe. Si \\(a > b\\), elle change de signe : \\(\\int_a^b = -\\int_b^a\\).' },
    sin:   { tex: '\\sin t', Ftex: '-\\cos t', f: Math.sin, F: function (t) { return -Math.cos(t); }, xr: [-1, 7], yr: [-1.6, 1.6], a: 0, b: 4.5,
             note: 'L\'aire au-dessus de l\'axe compte en plus (vert), celle au-dessous en moins (rose) : sur \\([0, 2\\pi]\\), elles se compensent et l\'intégrale est nulle.' },
    cube:  { tex: 't^3 - 3t', Ftex: '\\frac{t^4}{4} - \\frac{3t^2}{2}', f: function (t) { return t * t * t - 3 * t; }, F: function (t) { return t * t * t * t / 4 - 1.5 * t * t; }, xr: [-2.3, 2.3], yr: [-3, 3], a: -1.5, b: 1.5,
             note: 'La fonction est impaire : sur un intervalle symétrique \\([-a, a]\\), les deux aires sont égales et de signes contraires, l\'intégrale est nulle.' }
  };
  var INT_CHOIX = [['carre', 'f(t) = t^2'], ['sin', 'f(t) = \\sin t'], ['cube', 'f(t) = t^3 - 3t']];
  function integrale(S) {
    var F = INTF[S.f], a = S.a, b = S.b;
    var r = repere([60, 20, 930, 330], F.xr, F.yr), g = '<defs>' + clip(r) + '</defs>' + axes(r) + '<g clip-path="url(#' + r.cx + ')">';
    g += aires(r, F.f, a, b) + courbe(r, F.f, [-Infinity, Infinity]);
    g += trait(r, a, 0, a, F.f(a), 'gd') + trait(r, b, 0, b, F.f(b), 'gd') + '</g>';
    g += lbl(r.X(a), r.Y(0) + (F.f(a) >= 0 ? 24 : -24), 'a', { an: 'middle', cls: 'o', w: 40, h: 36 });
    g += lbl(r.X(b), r.Y(0) + (F.f(b) >= 0 ? 24 : -24), 'b', { an: 'middle', cls: 'o', w: 40, h: 36 });
    g += lbl(r.x0 + 12, r.y0 + 18, 'f(t) = ' + F.tex, { cls: 'b', w: 360 });
    var v = F.F(b) - F.F(a);
    return {
      svg: g,
      infos: [
        { lab: 'Une primitive', tex: 'F(t) = ' + F.Ftex, cls: '' },
        { lab: 'L\'intégrale', tex: '\\int_{' + nbT(a, 2) + '}^{' + nbT(b, 2) + '} f(t)\\,dt = F(b) - F(a) \\approx ' + nbT(v, 3), cls: v >= 0 ? 'b' : 'o' }
      ],
      note: F.note
    };
  }
  var PRIM = {
    cos: { tex: '\\cos t', Ftex: '\\sin x', f: Math.cos, F: Math.sin, xr: [-0.3, 6.6], yr: [-1.4, 1.4], x: [0, 6.3], x0: 1 },
    lin: { tex: '1 - t', Ftex: 'x - \\frac{x^2}{2}', f: function (t) { return 1 - t; }, F: function (t) { return t - t * t / 2; }, xr: [-0.3, 3.2], yr: [-2.3, 1.4], x: [0, 3], x0: 0.6 }
  };
  var PRIM_CHOIX = [['cos', 'f(t) = \\cos t'], ['lin', 'f(t) = 1 - t']];
  function primitive(S) {
    var P = PRIM[S.f], x = S.x;
    var L = repere([40, 40, 450, 330], P.xr, P.yr), Rr = repere([520, 40, 930, 330], P.xr, P.yr);
    var fx = P.f(x), Fx = P.F(x), g = '<defs>' + clip(L) + clip(Rr) + '</defs>' + axes(L) + axes(Rr);
    g += '<g clip-path="url(#' + L.cx + ')">' + aires(L, P.f, 0, x) + courbe(L, P.f, [-Infinity, Infinity]) + trait(L, x, 0, x, fx, 'gd') + point(L, x, fx) + '</g>';
    g += '<g clip-path="url(#' + Rr.cx + ')">' + courbe(Rr, P.F, [-Infinity, Infinity], 'cv d2') + droite(Rr, x, Fx, fx, 'sc') + trait(Rr, x, 0, x, Fx, 'gd') +
         '<circle class="pt-t" cx="' + Rr.X(x).toFixed(1) + '" cy="' + Rr.Y(Fx).toFixed(1) + '" r="8"/></g>';
    g += lbl(50, 22, 'f(t) = ' + P.tex, { cls: 'b sm', w: 380, h: 40 }) + lbl(530, 22, 'F(x) = \\int_0^x f(t)\\,dt = ' + P.Ftex, { cls: 'tgt sm', w: 420, h: 40 });
    return {
      svg: g,
      infos: [
        { lab: 'L\'aire coloriée à gauche', tex: 'F(' + nbT(x, 2) + ') \\approx ' + nbT(Fx, 3), cls: 'tgt' },
        { lab: 'La pente de la tangente à droite', tex: 'F\'(' + nbT(x, 2) + ') = f(' + nbT(x, 2) + ') \\approx ' + nbT(fx, 3), cls: 'o' }
      ],
      note: 'Quand \\(x\\) avance, l\'aire grandit à la vitesse \\(f(x)\\) : c\'est \\(F\'(x) = f(x)\\). Là où \\(f\\) est négative, l\'aire compte en moins et \\(F\\) décroît.'
    };
  }


  /* ─── 10. systèmes : le pivot de Gauss pas à pas, deux droites ─── */
  var GAUSS = [
    { L: ['x + y + z = 6', '2x + 3y + z = 11', 'x - y + 2z = 5'], piv: -1, mod: [], op: '',
      note: 'Le système de départ : trois équations, trois inconnues. On choisit \\(L_1\\) comme ligne pivot pour éliminer \\(x\\).' },
    { L: ['x + y + z = 6', 'y - z = -1', '-2y + z = -1'], piv: 0, mod: [1, 2], op: ['', 'L_2 \\leftarrow L_2 - 2L_1', 'L_3 \\leftarrow L_3 - L_1'],
      note: '\\(x\\) a disparu des lignes \\(2\\) et \\(3\\). La nouvelle ligne pivot est \\(L_2\\), pour éliminer \\(y\\) de \\(L_3\\).' },
    { L: ['x + y + z = 6', 'y - z = -1', '-z = -3'], piv: 1, mod: [2], op: ['', '', 'L_3 \\leftarrow L_3 + 2L_2'],
      note: 'Le système est triangulaire (échelonné) : il a les mêmes solutions que le système de départ.' },
    { L: ['x = 6 - y - z = 1', 'y = -1 + z = 2', 'z = 3'], piv: -1, mod: [0, 1, 2], op: ['', '', '\\text{remontée}'],
      note: 'On remonte : \\(L_3\\) donne \\(z\\), puis \\(L_2\\) donne \\(y\\), puis \\(L_1\\) donne \\(x\\). Solution unique : \\((1, 2, 3)\\).' }
  ];
  function gauss(S) {
    var E = GAUSS[S.e], g = '';
    for (var i = 0; i < 3; i++) {
      var y = 60 + i * 86, cls = E.mod.indexOf(i) >= 0 ? 'mod' : (E.piv === i ? 'piv' : '');
      g += '<rect class="ga ' + cls + '" x="60" y="' + (y - 34) + '" width="520" height="68" rx="14"/>';
      g += lbl(84, y, 'L_' + (i + 1), { cls: 'g', w: 60 });
      g += lbl(150, y, E.L[i], { cls: 'ga-t ' + cls, w: 420 });
      if (E.op && E.op[i]) g += lbl(600, y, E.op[i], { cls: 'o sm', w: 300 });
      if (E.piv === i) g += lbl(600, y, '\\text{ligne pivot}', { cls: 'b sm', w: 300 });
    }
    return {
      svg: g,
      infos: [{ lab: 'Étape ' + S.e + ' sur 3', tex: ['\\text{le système}', '\\text{on élimine } x', '\\text{on élimine } y', '\\text{on remonte}'][S.e], cls: '' }],
      note: E.note
    };
  }
  function droites(S) {
    var a = S.a, b = S.b, xr = [-3, 5], yr = [-3, 5];
    var r = repere([60, 20, 600, 420], xr, yr), g = '<defs>' + clip(r) + '</defs>' + axes(r) + '<g clip-path="url(#' + r.cx + ')">';
    var det = 2 - a, d1 = function (x) { return 2 - x; }, d2 = function (x) { return (b - a * x) / 2; };
    g += trait(r, xr[0], d1(xr[0]), xr[1], d1(xr[1]), 'cv') + trait(r, xr[0], d2(xr[0]), xr[1], d2(xr[1]), 'cv d2');
    var verdict, sol = '';
    if (Math.abs(det) > 1e-9) {
      var x = (4 - b) / det, y = 2 - x;
      if (x > xr[0] && x < xr[1] && y > yr[0] && y < yr[1]) g += point(r, x, y);
      verdict = '\\text{une seule solution}'; sol = '(x, y) = (' + nbT(x, 2) + ', ' + nbT(y, 2) + ')';
    } else if (Math.abs(b - 4) < 1e-9) { verdict = '\\text{droites confondues : une infinité de solutions}'; sol = 'x + y = 2'; }
    else { verdict = '\\text{droites parallèles : aucune solution}'; sol = '\\varnothing'; }
    g += '</g>';
    g += lbl(620, 60, 'x + y = 2', { cls: 'b', w: 330 });
    g += lbl(620, 110, nbT(a, 2) + '\\,x + 2y = ' + nbT(b, 2), { cls: 'tgt', w: 330 });
    g += lbl(620, 190, '\\det = 2 - a = ' + nbT(det, 2), { cls: 'sm', w: 340, h: 44 });
    return {
      svg: g,
      infos: [
        { lab: 'Nombre de solutions', tex: verdict, cls: Math.abs(det) > 1e-9 ? 'b' : 'o' },
        { lab: 'Solutions', tex: sol, cls: '' }
      ],
      note: 'La matrice du système est \\(\\begin{pmatrix} 1 & 1 \\\\ a & 2 \\end{pmatrix}\\) : si \\(2 - a \\neq 0\\), elle est inversible et le système a une unique solution (système de Cramer). Si \\(a = 2\\), il y en a zéro ou une infinité, selon \\(b\\).'
    };
  }


  /* ─── 11. ensembles : diagramme de Venn, applications en flèches ─── */
  var VENN = {
    inter:  { tex: 'A \\cap B', z: [2], note: 'Les éléments qui sont dans \\(A\\) <b>et</b> dans \\(B\\).' },
    union:  { tex: 'A \\cup B', z: [1, 2, 3], note: 'Les éléments qui sont dans \\(A\\) <b>ou</b> dans \\(B\\) (ou dans les deux).' },
    compA:  { tex: '\\overline{A}', z: [3, 4], note: 'Les éléments de \\(E\\) qui ne sont pas dans \\(A\\).' },
    cunion: { tex: '\\overline{A \\cup B}', z: [4], note: 'Compare avec \\(\\overline{A} \\cap \\overline{B}\\) : c\'est la même zone (loi de De Morgan).' },
    ccomp:  { tex: '\\overline{A} \\cap \\overline{B}', z: [4], note: 'Hors de \\(A\\) et hors de \\(B\\) : c\'est \\(\\overline{A \\cup B}\\) (loi de De Morgan).' },
    cinter: { tex: '\\overline{A \\cap B}', z: [1, 3, 4], note: 'Tout sauf l\'intersection : c\'est \\(\\overline{A} \\cup \\overline{B}\\) (loi de De Morgan).' }
  };
  var VENN_CHOIX = [['inter', 'A \\cap B'], ['union', 'A \\cup B'], ['compA', '\\overline{A}'], ['cunion', '\\overline{A \\cup B}'], ['ccomp', '\\overline{A} \\cap \\overline{B}'], ['cinter', '\\overline{A \\cap B}']];
  function venn(S) {
    var V = VENN[S.e], id = 'vn' + (++uid), on = function (k) { return V.z.indexOf(k) >= 0; };
    var ca = '<circle cx="300" cy="180" r="120"', cb = '<circle cx="460" cy="180" r="120"';
    var g = '<defs>' +
      '<clipPath id="' + id + 'a">' + ca + '/></clipPath><clipPath id="' + id + 'b">' + cb + '/></clipPath>' +
      '<mask id="' + id + 'na"><rect x="0" y="0" width="760" height="360" fill="#fff"/>' + ca + ' fill="#000"/></mask>' +
      '<mask id="' + id + 'nb"><rect x="0" y="0" width="760" height="360" fill="#fff"/>' + cb + ' fill="#000"/></mask>' +
      '<mask id="' + id + 'nab"><rect x="0" y="0" width="760" height="360" fill="#fff"/>' + ca + ' fill="#000"/>' + cb + ' fill="#000"/></mask></defs>';
    g += '<rect class="vn-e" x="40" y="24" width="680" height="312" rx="18"/>';
    if (on(4)) g += '<rect class="vn-on" x="40" y="24" width="680" height="312" rx="18" mask="url(#' + id + 'nab)"/>';
    if (on(1)) g += ca + ' class="vn-on" mask="url(#' + id + 'nb)"/>';
    if (on(3)) g += cb + ' class="vn-on" mask="url(#' + id + 'na)"/>';
    if (on(2)) g += ca + ' class="vn-on" clip-path="url(#' + id + 'b)"/>';
    g += ca + ' class="vn-c"/>' + cb + ' class="vn-c"/>';
    g += lbl(210, 80, 'A', { an: 'middle', cls: 'b', w: 60 }) + lbl(550, 80, 'B', { an: 'middle', cls: 'b', w: 60 }) + lbl(76, 58, 'E', { an: 'middle', cls: 'g', w: 60 });
    return { svg: g, infos: [{ lab: 'L\'ensemble colorié', tex: V.tex, cls: 'o' }], note: V.note };
  }

  var FL_PRESETS = {
    inj:  { nE: 3, nF: 4, f: [0, 1, 3] },
    surj: { nE: 4, nF: 3, f: [0, 1, 1, 2] },
    bij:  { nE: 3, nF: 3, f: [2, 0, 1] },
    rien: { nE: 3, nF: 3, f: [0, 0, 2] }
  };
  function fleches(S) {
    var nE = S.nE, nF = S.nF, f = S.f, g = '', yE = function (i) { return 200 + (i - (nE - 1) / 2) * 70; }, yF = function (j) { return 200 + (j - (nF - 1) / 2) * 70; };
    var ant = []; for (var j = 0; j < nF; j++) ant.push(0);
    f.forEach(function (v) { ant[v]++; });
    g += '<defs><marker id="fl-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker></defs>';
    g += '<ellipse class="fl-e" cx="200" cy="200" rx="90" ry="' + (nE * 40 + 30) + '"/><ellipse class="fl-e" cx="560" cy="200" rx="90" ry="' + (nF * 40 + 30) + '"/>';
    g += lbl(200, 30, 'E', { an: 'middle', cls: 'b', w: 60 }) + lbl(560, 30, 'F', { an: 'middle', cls: 'b', w: 60 });
    f.forEach(function (v, i) { g += '<line class="fl-l" x1="230" y1="' + yE(i) + '" x2="528" y2="' + yF(v) + '" marker-end="url(#fl-a)"/>'; });
    for (var i = 0; i < nE; i++) g += '<circle class="fl-p" data-clic="' + i + '" cx="200" cy="' + yE(i) + '" r="26"/>' + lbl(200, yE(i), String(i + 1), { an: 'middle', cls: 'fl-t', w: 40, h: 40 });
    for (var k = 0; k < nF; k++) {
      var c = ant[k] === 0 ? ' zero' : (ant[k] > 1 ? ' plus' : '');
      g += '<circle class="fl-q' + c + '" cx="560" cy="' + yF(k) + '" r="26"/>' + lbl(560, yF(k), 'abcd'.charAt(k), { an: 'middle', cls: 'fl-t', w: 40, h: 40 });
      if (ant[k] !== 1) g += lbl(600, yF(k), ant[k] === 0 ? '\\text{aucun antécédent}' : '\\text{' + ant[k] + ' antécédents}', { cls: 'sm' + (ant[k] === 0 ? ' o' : ' tgt'), w: 260, h: 40 });
    }
    var inj = ant.every(function (n) { return n <= 1; }), surj = ant.every(function (n) { return n >= 1; });
    var oui = function (b) { return b ? '\\text{oui}' : '\\text{non}'; };
    return {
      svg: g,
      infos: [
        { lab: 'Injective (au plus un antécédent)', tex: oui(inj), cls: inj ? 'b' : 'o' },
        { lab: 'Surjective (au moins un antécédent)', tex: oui(surj), cls: surj ? 'b' : 'o' },
        { lab: 'Bijective (exactement un)', tex: oui(inj && surj), cls: inj && surj ? 'b' : 'o' }
      ],
      note: 'Clique sur un élément de \\(E\\) pour changer son image. Chaque élément de \\(E\\) a exactement une image : c\'est ce qui fait de \\(f\\) une application.'
    };
  }


  /* ─── 12. probabilités : arbre de dépistage, loi binomiale ─── */
  function arbre(S) {
    var p = S.p, se = S.se, sp = S.sp, g = '';
    var O = [70, 200], M = [330, 100], N = [330, 300], F = [[600, 50], [600, 150], [600, 250], [600, 350]];
    var br = function (a, b, tex, cls, haut) {
      var mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2 + (haut ? -22 : 22);
      return '<line class="ar-l ' + cls + '" x1="' + (a[0] + 20) + '" y1="' + a[1] + '" x2="' + (b[0] - 22) + '" y2="' + b[1] + '"/>' + lbl(mx, my, tex, { an: 'middle', cls: 'sm ' + cls, w: 140, h: 40 });
    };
    var nd = function (c, tex, cls) { return '<circle class="ar-n ' + (cls || '') + '" cx="' + c[0] + '" cy="' + c[1] + '" r="22"/>' + lbl(c[0], c[1], tex, { an: 'middle', cls: 'b sm', w: 50, h: 40 }); };
    g += br(O, M, nbT(p, 2), '', true) + br(O, N, nbT(1 - p, 2), '', false);
    g += br(M, F[0], nbT(se, 2), 'tp', true) + br(M, F[1], nbT(1 - se, 2), '', false);
    g += br(N, F[2], nbT(1 - sp, 2), 'tp', true) + br(N, F[3], nbT(sp, 2), '', false);
    g += nd(M, 'M') + nd(N, '\\overline{M}') + nd(F[0], 'T', 'tp') + nd(F[1], '\\overline{T}') + nd(F[2], 'T', 'tp') + nd(F[3], '\\overline{T}');
    var vals = [p * se, p * (1 - se), (1 - p) * (1 - sp), (1 - p) * sp], noms = ['M \\cap T', 'M \\cap \\overline{T}', '\\overline{M} \\cap T', '\\overline{M} \\cap \\overline{T}'];
    for (var i = 0; i < 4; i++) g += lbl(640, F[i][1], '\\mathbb{P}(' + noms[i] + ') = ' + nbT(vals[i], 4), { cls: 'sm' + (i === 0 || i === 2 ? ' o' : ' g'), w: 320, h: 40 });
    var pt = vals[0] + vals[2], bay = vals[0] / pt;
    return {
      svg: g,
      infos: [
        { lab: 'Probabilités totales', tex: '\\mathbb{P}(T) = ' + nbT(vals[0], 4) + ' + ' + nbT(vals[2], 4) + ' = ' + nbT(pt, 4), cls: 'o' },
        { lab: 'Formule de Bayes', tex: '\\mathbb{P}_T(M) = \\dfrac{' + nbT(vals[0], 4) + '}{' + nbT(pt, 4) + '} \\approx ' + nbT(bay, 3), cls: 'b' }
      ],
      note: '\\(M\\) : « être malade », \\(T\\) : « le test est positif ». Quand la maladie est rare (\\(\\mathbb{P}(M)\\) petit), un test positif reste souvent un faux positif, même si le test est fiable.'
    };
  }
  function binomiale(S) {
    var n = S.n, p = S.p, P = [], mx = 0;
    for (var k = 0; k <= n; k++) { P[k] = binom(n, k) * Math.pow(p, k) * Math.pow(1 - p, n - k); mx = Math.max(mx, P[k]); }
    var r = repere([70, 30, 930, 290], [-0.8, n + 0.8], [0, Math.max(mx * 1.18, 0.05)]), g = axes(r), w = Math.min(40, (r.X(1) - r.X(0)) * 0.7);
    for (k = 0; k <= n; k++) {
      g += '<rect class="bi-b" x="' + (r.X(k) - w / 2).toFixed(1) + '" y="' + r.Y(P[k]).toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + (r.Y(0) - r.Y(P[k])).toFixed(1) + '"/>';
      if (n <= 12 || k % 2 === 0) g += lbl(r.X(k), r.Y(0) + 22, String(k), { an: 'middle', cls: 'g sm', w: 50, h: 36 });
    }
    var e = n * p;
    g += '<line class="gd" x1="' + r.X(e).toFixed(1) + '" y1="' + r.y0 + '" x2="' + r.X(e).toFixed(1) + '" y2="' + r.Y(0).toFixed(1) + '"/>';
    g += lbl(r.X(e) + 8, r.y0 + 6, '\\mathbb{E}(X) = np = ' + nbT(e, 2), { cls: 'o sm', w: 300, h: 40 });
    var km = 0; for (k = 1; k <= n; k++) if (P[k] > P[km]) km = k;
    return {
      svg: g,
      infos: [
        { lab: 'La loi', tex: 'X \\hookrightarrow \\mathcal{B}(' + n + ', ' + nbT(p, 2) + ')', cls: '' },
        { lab: 'La valeur la plus probable', tex: '\\mathbb{P}(X = ' + km + ') \\approx ' + nbT(P[km], 3), cls: 'b' },
        { lab: 'L\'espérance', tex: '\\mathbb{E}(X) = ' + n + ' \\times ' + nbT(p, 2) + ' = ' + nbT(e, 2), cls: 'o' }
      ],
      note: 'Chaque barre est \\(\\mathbb{P}(X = k) = \\binom{n}{k} p^k (1-p)^{n-k}\\) ; leur somme vaut \\(1\\). Avec \\(n = 1\\), on retrouve la loi de Bernoulli.'
    };
  }


  /* ─── 13. polynômes : racines et multiplicité, formule de Taylor ─── */
  function polMul(A, B) { var C = []; for (var i = 0; i < A.length + B.length - 1; i++) C.push(0); A.forEach(function (a, i) { B.forEach(function (b, j) { C[i + j] += a * b; }); }); return C; }
  function polDer(A) { return A.slice(1).map(function (a, i) { return a * (i + 1); }); }
  function polVal(A, x) { var v = 0; for (var i = A.length - 1; i >= 0; i--) v = v * x + A[i]; return v; }
  function racines(S) {
    var a = S.a, b = S.b, m = S.m, q = S.q, P = [1];
    for (var i = 0; i < m; i++) P = polMul(P, [-a, 1]);
    for (i = 0; i < q; i++) P = polMul(P, [-b, 1]);
    var r = repere([60, 20, 930, 330], [-3, 3.4], [-5, 5]), f = function (x) { return polVal(P, x); };
    var g = '<defs>' + clip(r) + '</defs>' + axes(r) + '<g clip-path="url(#' + r.cx + ')">' + courbe(r, f, [-Infinity, Infinity]) + point(r, a, 0) + point(r, b, 0, 'pt-t') + '</g>';
    g += lbl(r.X(a), r.Y(0) + 26, '\\alpha', { an: 'middle', cls: 'o sm', w: 60, h: 36 }) + lbl(r.X(b), r.Y(0) + 26, '\\beta', { an: 'middle', cls: 'tgt sm', w: 60, h: 36 });
    var fac = function (v, k) { var t = Math.abs(v) < 1e-9 ? 'x' : '(x ' + (v < 0 ? '+ ' + nbC(-v) : '- ' + nbC(v)) + ')'; return k > 1 ? t + '^' + k : t; };
    var D = P, vals = [];
    for (var k = 0; k <= m; k++) { var v = polVal(D, a); vals.push({ lab: k === 0 ? 'Les dérivées en \\(\\alpha\\)' : ' ', tex: 'P' + (k === 0 ? '' : '^{(' + k + ')}') + '(\\alpha) = ' + nbC(Math.abs(v) < 1e-9 ? 0 : v), cls: Math.abs(v) < 1e-9 ? 'o' : 'b' }); D = polDer(D); }
    var nom = ['', 'simple', 'double', 'triple'];
    return {
      svg: g,
      infos: [
        { lab: 'Le polynôme (degré ' + (m + q) + ')', tex: 'P(x) = ' + fac(a, m) + fac(b, q), cls: '' },
        { lab: 'Multiplicité de \\(\\alpha\\)', tex: m + ' \\; \\text{(racine ' + nom[m] + ')}', cls: 'o' }
      ].concat(vals),
      note: m === 1 ? 'Racine simple : la courbe traverse l\'axe, et \\(P\'(\\alpha) \\neq 0\\).' : (m === 2 ? 'Racine double : la courbe touche l\'axe sans le traverser (tangente horizontale), \\(P(\\alpha) = P\'(\\alpha) = 0\\) et \\(P\'\'(\\alpha) \\neq 0\\).' : 'Racine triple : la courbe traverse l\'axe en s\'aplatissant, \\(P(\\alpha) = P\'(\\alpha) = P\'\'(\\alpha) = 0\\) et \\(P^{(3)}(\\alpha) \\neq 0\\).')
    };
  }
  var TAY_P = [1, -3, 0, 1];                 /* P(x) = x^3 - 3x + 1 */
  function taylor(S) {
    var al = S.al, k = S.k, D = TAY_P, c = [], fact = 1;
    for (var j = 0; j <= 3; j++) { if (j > 0) fact *= j; c.push(polVal(D, al) / fact); D = polDer(D); }
    var T = function (x) { var v = 0; for (var j = 0; j <= k; j++) v += c[j] * Math.pow(x - al, j); return v; };
    var r = repere([60, 20, 930, 330], [-2.6, 2.6], [-4, 6]);
    var g = '<defs>' + clip(r) + '</defs>' + axes(r) + '<g clip-path="url(#' + r.cx + ')">' + courbe(r, function (x) { return polVal(TAY_P, x); }, [-Infinity, Infinity]) +
      courbe(r, T, [-Infinity, Infinity], 'cv o2 fin') + point(r, al, polVal(TAY_P, al), 'pt fixe') + '</g>';
    g += lbl(r.x0 + 12, r.y0 + 18, 'P(x) = x^3 - 3x + 1', { cls: 'b sm', w: 360, h: 40 });
    var terme = function (j) {
      var cj = c[j]; if (Math.abs(cj) < 1e-9) return '';
      var base = j === 0 ? '' : (Math.abs(al) < 1e-9 ? 'x' : '(x ' + (al < 0 ? '+ ' + nbC(-al) : '- ' + nbC(al)) + ')') + (j > 1 ? '^' + j : '');
      return (cj < 0 ? ' - ' : ' + ') + (j > 0 && Math.abs(Math.abs(cj) - 1) < 1e-9 ? '' : nbC(Math.abs(cj))) + base;
    };
    var ex = ''; for (j = 0; j <= k; j++) ex += terme(j);
    ex = ex.replace(/^ \+ /, '').replace(/^ - /, '-') || '0';
    return {
      svg: g,
      infos: [
        { lab: 'Somme de Taylor jusqu\'à l\'ordre ' + k, tex: ex, cls: 'o' },
        { lab: 'Coefficients', tex: '\\dfrac{P^{(j)}(\\alpha)}{j!} : \\quad ' + c.map(function (v) { return nbC(v); }).join(' ,\\quad '), cls: '' }
      ],
      note: k < 3 ? 'En orange, la somme des termes jusqu\'à l\'ordre ' + k + ' : elle ne colle à \\(P\\) que près de \\(\\alpha\\). Augmente l\'ordre.'
                  : 'À l\'ordre \\(3 = \\deg P\\), la somme est égale à \\(P\\) partout : c\'est la formule de Taylor, exacte pour un polynôme.'
    };
  }


  /* ─── 14. espaces vectoriels : combinaison linéaire, coordonnées dans une base ─── */
  function fleche(r, x0, y0, x1, y1, cls, mk) {
    return '<line class="' + cls + '" x1="' + r.X(x0).toFixed(1) + '" y1="' + r.Y(y0).toFixed(1) + '" x2="' + r.X(x1).toFixed(1) + '" y2="' + r.Y(y1).toFixed(1) + '" marker-end="url(#' + mk + ')"/>';
  }
  function marqueurs(id) {
    var m = function (n, c) { return '<marker id="' + id + n + '" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="' + c + '"/></marker>'; };
    return m('u', '#334155') + m('v', '#0f766e') + m('w', '#c2410c');
  }
  function plan(S) {
    var u = [2, 1], v = S.lie ? [-1, -0.5] : [-1, 1.5], l = S.l, m = S.m, id = 'ev' + (++uid);
    var w = [l * u[0] + m * v[0], l * u[1] + m * v[1]];
    var r = repere([20, 10, 620, 410], [-6, 6], [-4, 4]), g = '<defs>' + marqueurs(id) + clip(r) + '</defs>';
    for (var i = -6; i <= 6; i++) g += trait(r, i, -4, i, 4, 'qd') + (i >= -4 && i <= 4 ? trait(r, -6, i, 6, i, 'qd') : '');
    g += axes(r) + '<g clip-path="url(#' + r.cx + ')">';
    if (S.lie) g += trait(r, -6 * 2, -6, 6 * 2, 6, 'vect-d');
    else g += '<rect class="vect-p" x="' + r.x0 + '" y="' + r.y0 + '" width="' + (r.x1 - r.x0) + '" height="' + (r.y1 - r.y0) + '"/>';
    g += trait(r, l * u[0], l * u[1], w[0], w[1], 'gd') + trait(r, m * v[0], m * v[1], w[0], w[1], 'gd');
    g += fleche(r, 0, 0, l * u[0], l * u[1], 'vec-u fin', id + 'u') + fleche(r, 0, 0, m * v[0], m * v[1], 'vec-v fin', id + 'v');
    g += fleche(r, 0, 0, u[0], u[1], 'vec-u', id + 'u') + fleche(r, 0, 0, v[0], v[1], 'vec-v', id + 'v') + fleche(r, 0, 0, w[0], w[1], 'vec-w', id + 'w') + '</g>';
    g += lbl(r.X(u[0]) + 8, r.Y(u[1]) - 16, '\\vec{u}', { cls: 'b sm', w: 50, h: 40 }) + lbl(r.X(v[0]) - 8, r.Y(v[1]) - 16, '\\vec{v}', { an: 'end', cls: 'tgt sm', w: 50, h: 40 });
    g += lbl(r.X(w[0]) + (w[0] >= 0 ? 10 : -10), r.Y(w[1]) - 18, '\\vec{w}', { an: w[0] >= 0 ? 'start' : 'end', cls: 'o sm', w: 50, h: 40 });
    return {
      svg: g,
      infos: [
        { lab: 'La combinaison linéaire', tex: '\\vec{w} = ' + nbC(l) + '.\\vec{u} ' + (m < 0 ? '- ' + nbC(-m) : '+ ' + nbC(m)) + '.\\vec{v} = (' + nbC(w[0]) + ' \\,;\\, ' + nbC(w[1]) + ')', cls: 'o' },
        { lab: 'La famille \\((\\vec{u}, \\vec{v})\\)', tex: S.lie ? '\\text{liée : } \\vec{v} = -\\tfrac{1}{2}.\\vec{u}' : '\\text{libre, donc base de } \\mathbb{R}^2', cls: S.lie ? 'o' : 'b' }
      ],
      note: S.lie ? 'Les deux vecteurs sont colinéaires : toutes leurs combinaisons linéaires restent sur une droite (en couleur). \\(\\text{Vect}(\\vec{u}, \\vec{v})\\) est une droite, de dimension \\(1\\).'
                  : 'En faisant varier \\(\\lambda\\) et \\(\\mu\\), on atteint tous les points du plan : \\(\\text{Vect}(\\vec{u}, \\vec{v}) = \\mathbb{R}^2\\). Et \\((\\lambda, \\mu)\\) sont les coordonnées de \\(\\vec{w}\\) dans la base \\((\\vec{u}, \\vec{v})\\).'
    };
  }
  var BASES = {
    can: { u: [1, 0], v: [0, 1], nom: 'base canonique', tu: '\\vec{e}_1', tv: '\\vec{e}_2' },
    b1:  { u: [1, 1], v: [1, -1], nom: 'base (\\vec{u}, \\vec{v})', tu: '\\vec{u}', tv: '\\vec{v}' },
    b2:  { u: [2, 1], v: [0, 1], nom: 'base (\\vec{u}\'', tu: '\\vec{u}\'', tv: '\\vec{v}\'' }
  };
  function coordonnees(S) {
    var B = BASES[S.b], u = B.u, v = B.v, w = [3, 2], id = 'co' + (++uid);
    var det = u[0] * v[1] - u[1] * v[0], a = (w[0] * v[1] - w[1] * v[0]) / det, c = (u[0] * w[1] - u[1] * w[0]) / det;
    var r = repere([20, 10, 620, 410], [-3, 6], [-3, 4]), g = '<defs>' + marqueurs(id) + clip(r) + '</defs><g clip-path="url(#' + r.cx + ')">';
    for (var k = -12; k <= 12; k++) {
      g += trait(r, k * u[0] - 20 * v[0], k * u[1] - 20 * v[1], k * u[0] + 20 * v[0], k * u[1] + 20 * v[1], 'grille');
      g += trait(r, k * v[0] - 20 * u[0], k * v[1] - 20 * u[1], k * v[0] + 20 * u[0], k * v[1] + 20 * u[1], 'grille');
    }
    g += trait(r, a * u[0], a * u[1], w[0], w[1], 'gd') + trait(r, c * v[0], c * v[1], w[0], w[1], 'gd');
    g += fleche(r, 0, 0, u[0], u[1], 'vec-u', id + 'u') + fleche(r, 0, 0, v[0], v[1], 'vec-v', id + 'v') + fleche(r, 0, 0, w[0], w[1], 'vec-w', id + 'w') + '</g>';
    g += lbl(r.X(u[0]) + 8, r.Y(u[1]) + 18, B.tu, { cls: 'b sm', w: 60, h: 40 }) + lbl(r.X(v[0]) - 8, r.Y(v[1]) - 14, B.tv, { an: 'end', cls: 'tgt sm', w: 60, h: 40 });
    g += lbl(r.X(w[0]) + 10, r.Y(w[1]) - 16, '\\vec{w}', { cls: 'o sm', w: 60, h: 40 });
    return {
      svg: g,
      infos: [
        { lab: 'Le vecteur', tex: '\\vec{w} = (3 \\,;\\, 2)', cls: 'o' },
        { lab: 'Sa décomposition', tex: '\\vec{w} = ' + nbC(a) + '.' + B.tu + (c < 0 ? ' - ' + nbC(-c) : ' + ' + nbC(c)) + '.' + B.tv, cls: '' },
        { lab: 'Ses coordonnées dans cette base', tex: '(' + nbC(a) + ' \\,;\\, ' + nbC(c) + ')', cls: 'b' }
      ],
      note: 'Le même vecteur \\(\\vec{w}\\) a des coordonnées différentes selon la base : le quadrillage est celui de la base choisie, et les coordonnées se lisent en suivant ses lignes.'
    };
  }


  /* ─── 15. équivalents : le rapport f/g tend vers 1 ; développements limités en 0 ─── */
  function nbS(v) {                          /* 4 chiffres significatifs, puissance de 10 si besoin */
    if (v === 0) return '0';
    var a = Math.abs(v);
    if (a >= 0.001 && a < 1e6) {
      var t = (+v.toPrecision(4)).toString();
      if (t.indexOf('e') < 0) { var q = t.split('.'); q[0] = q[0].replace(/\B(?=(\d{3})+(?!\d))/g, '\\,'); return q.join('{,}'); }
    }
    var e = Math.floor(Math.log10(a)), m = +(v / Math.pow(10, e)).toFixed(2);
    return String(m).replace('.', '{,}') + ' \\times 10^{' + e + '}';
  }
  var EQV = {
    sin: { f: Math.sin, g: function (x) { return x; }, tf: '\\sin x', tg: 'x', x: [0.01, 2.5], x0: 2, en: 0 },
    ln:  { f: function (x) { return Math.log(1 + x); }, g: function (x) { return x; }, tf: '\\ln(1+x)', tg: 'x', x: [0.01, 2.5], x0: 2, en: 0, bas: -0.9 },
    cos: { f: function (x) { return 1 - Math.cos(x); }, g: function (x) { return x * x / 2; }, tf: '1 - \\cos x', tg: '\\tfrac{x^2}{2}', x: [0.01, 2.5], x0: 2.5, en: 0, centre: true },
    inf: { f: function (x) { return x * x + 10 * x; }, g: function (x) { return x * x; }, tf: 'x^2 + 10x', tg: 'x^2', x: [2, 1000], x0: 5, en: 1 }
  };
  var EQV_CHOIX = [['sin', '\\sin x \\sim x'], ['ln', '\\ln(1+x) \\sim x'], ['cos', '1 - \\cos x \\sim \\tfrac{x^2}{2}'], ['inf', 'x^2 + 10x \\underset{+\\infty}{\\sim} x^2']];
  function equivalent(S) {
    var F = EQV[S.f], x = S.x, fx = F.f(x), gx = F.g(x), xr, lo = Infinity, hi = -Infinity;
    xr = F.en ? [0, 1.25 * x] : [-1.25 * x, 1.25 * x];
    if (F.bas != null) xr[0] = Math.max(F.bas, xr[0]);
    for (var i = 0; i <= 60; i++) {
      var t = xr[0] + (xr[1] - xr[0]) * i / 60, a = F.f(t), b = F.g(t);
      lo = Math.min(lo, a, b); hi = Math.max(hi, a, b);
    }
    var pad = (hi - lo) * 0.12;
    var r = repere([60, 20, 930, 360], xr, [lo - pad, hi + pad]);
    var g = '<defs>' + clip(r) + '</defs>' + axes(r) + '<g clip-path="url(#' + r.cx + ')">' +
      courbe(r, F.g, [-Infinity, Infinity], 'cv d2 fin') + courbe(r, F.f, [F.bas != null ? -0.999 : -Infinity, Infinity], 'cv') +
      trait(r, x, Math.min(0, gx), x, Math.max(fx, gx), 'gd') + point(r, x, gx, 'pt-t') + point(r, x, fx) + '</g>';
    var lx = F.centre ? r.X(0) + 16 : r.x0 + 12;
    g += lbl(lx, r.y0 + 18, 'f(x) = ' + F.tf, { cls: 'b sm', w: 400, h: 40 }) + lbl(lx, r.y0 + 56, 'g(x) = ' + F.tg, { cls: 'tgt sm', w: 400, h: 40 });
    return {
      svg: g,
      infos: [
        { lab: 'Le point', tex: 'x = ' + nbS(x), cls: '' },
        { lab: 'Les valeurs', tex: 'f(x) = ' + nbS(fx) + ' \\quad g(x) = ' + nbS(gx), cls: '' },
        { lab: 'Le rapport \\(\\tfrac{f(x)}{g(x)}\\)', tex: nbT(fx / gx, 4), cls: 'o' },
        { lab: 'L\'écart \\(f(x) - g(x)\\)', tex: nbS(fx - gx), cls: 'tgt' }
      ],
      note: F.en ? 'Fais grandir \\(x\\) : le rapport tend vers \\(1\\), alors que l\'écart \\(f(x) - g(x) = 10x\\) tend vers \\(+\\infty\\). Deux fonctions équivalentes ne sont pas forcément proches : c\'est leur <b>rapport</b> qui tend vers \\(1\\).'
                 : 'Rapproche \\(x\\) de \\(0\\) : le cadre se resserre autour de \\(0\\), les deux courbes se confondent et le rapport \\(\\tfrac{f(x)}{g(x)}\\) tend vers \\(1\\).'
    };
  }
  var DLF = {
    exp: { f: Math.exp, c: [1, 1, 1 / 2, 1 / 6, 1 / 24, 1 / 120], t: ['1', 'x', '\\tfrac{x^2}{2}', '\\tfrac{x^3}{6}', '\\tfrac{x^4}{24}', '\\tfrac{x^5}{120}'], s: [1, 1, 1, 1, 1, 1], tex: 'e^x', xr: [-3, 3], yr: [-1.5, 8], x0: 1.5 },
    sin: { f: Math.sin, c: [0, 1, 0, -1 / 6, 0, 1 / 120], t: ['', 'x', '', '\\tfrac{x^3}{6}', '', '\\tfrac{x^5}{120}'], s: [1, 1, 1, -1, 1, 1], tex: '\\sin x', xr: [-4.5, 4.5], yr: [-2.2, 2.2], x0: 2 },
    cos: { f: Math.cos, c: [1, 0, -1 / 2, 0, 1 / 24, 0], t: ['1', '', '\\tfrac{x^2}{2}', '', '\\tfrac{x^4}{24}', ''], s: [1, 1, -1, 1, 1, 1], tex: '\\cos x', xr: [-4.5, 4.5], yr: [-2.2, 2.2], x0: 2 },
    ln:  { f: function (x) { return Math.log(1 + x); }, c: [0, 1, -1 / 2, 1 / 3, -1 / 4, 1 / 5], t: ['', 'x', '\\tfrac{x^2}{2}', '\\tfrac{x^3}{3}', '\\tfrac{x^4}{4}', '\\tfrac{x^5}{5}'], s: [1, 1, -1, 1, -1, 1], tex: '\\ln(1+x)', xr: [-0.95, 2.5], yr: [-3, 2], x0: 1, dom: [-0.999, Infinity] }
  };
  var DL_CHOIX = [['exp', 'e^x'], ['sin', '\\sin x'], ['cos', '\\cos x'], ['ln', '\\ln(1+x)']];
  function dl(S) {
    var F = DLF[S.f], n = S.n, x = S.x;
    var P = function (u) { var v = 0; for (var j = 0; j <= n; j++) v += F.c[j] * Math.pow(u, j); return v; };
    var r = repere([60, 20, 930, 360], F.xr, F.yr);
    var g = '<defs>' + clip(r) + '</defs>' + axes(r) + '<g clip-path="url(#' + r.cx + ')">' +
      courbe(r, F.f, F.dom || [-Infinity, Infinity], 'cv') + courbe(r, P, [-Infinity, Infinity], 'cv d2 fin') +
      trait(r, x, F.f(x), x, P(x), 'gd') + point(r, x, P(x), 'pt-t') + point(r, x, F.f(x)) + '</g>';
    g += lbl(r.x0 + 12, r.y0 + 18, 'y = ' + F.tex, { cls: 'b sm', w: 300, h: 40 });
    var tm = [];
    for (var j = 0; j <= n; j++) if (F.c[j] !== 0) tm.push((tm.length === 0 ? (F.s[j] < 0 ? '-' : '') : (F.s[j] < 0 ? ' - ' : ' + ')) + F.t[j]);
    tm.push(' + o(x' + (n > 1 ? '^' + n : '') + ')');
    var ex = tm.length > 4 ? '\\begin{aligned} & ' + F.tex + ' = ' + tm.slice(0, 3).join('') + ' \\\\ & \\quad ' + tm.slice(3).join('') + ' \\end{aligned}' : F.tex + ' = ' + tm.join('');
    var deg = 0; for (j = 0; j <= n; j++) if (F.c[j] !== 0) deg = j;
    return {
      svg: g,
      infos: [
        { lab: 'Le DL à l\'ordre ' + n + ' en \\(0\\)', tex: ex, cls: 'tgt' },
        { lab: 'L\'écart en \\(x = ' + nbT(x, 2) + '\\)', tex: '\\left| f(x) - P(x) \\right| = ' + nbS(Math.abs(F.f(x) - P(x))), cls: '' }
      ],
      note: deg < n ? 'Ici le polynôme est de degré \\(' + deg + '\\), mais le DL est à l\'ordre \\(' + n + '\\) : l\'ordre se lit sur le reste \\(o(x^' + n + ')\\), pas sur le degré.'
                    : 'En bleu, le polynôme du DL : il colle à la courbe près de \\(0\\), et de mieux en mieux quand l\'ordre augmente. Loin de \\(0\\), il s\'en écarte : un DL ne renseigne que près de \\(0\\).'
    };
  }


  /* ─── 16. applications linéaires : noyau, image, matrice ─── */
  var LIN = {
    iso:  { A: [[1, -1], [1, 1]], ker: null, im: null, aim: [], tex: 'f(x, y) = (x - y,\\ x + y)',
            note: 'Seul \\(\\vec{0}\\) a pour image \\(\\vec{0}\\) : \\(\\ker f = \\{\\vec{0}\\}\\) et \\(f\\) est injective. Les images remplissent tout le plan (en couleur) : \\(\\text{Im}\\, f = \\mathbb{R}^2\\). \\(f\\) est un isomorphisme.' },
    rg1:  { A: [[1, -2], [1, -2]], ker: [2, 1], im: [1, 1], aim: [Math.atan2(1, 2), Math.atan2(1, 2) + Math.PI], tex: 'f(x, y) = (x - 2y,\\ x - 2y)',
            note: 'Quand \\(\\vec{u}\\) passe sur la droite en pointillés, le noyau \\(\\text{Vect}\\big((2, 1)\\big)\\), son image est \\(\\vec{0}\\). Toutes les images tombent sur la droite en couleur, \\(\\text{Im}\\, f = \\text{Vect}\\big((1, 1)\\big)\\), engendrée par \\(f(\\vec{e}_1)\\) et \\(f(\\vec{e}_2)\\).' },
    proj: { A: [[1, 0], [0, 0]], ker: [0, 1], im: [1, 0], aim: [Math.PI / 2, 3 * Math.PI / 2], tex: 'f(x, y) = (x,\\ 0)',
            note: 'La projection sur l\'axe des abscisses : l\'axe des ordonnées (en pointillés) est écrasé sur \\(\\vec{0}\\), c\'est le noyau ; l\'image est l\'axe des abscisses (en couleur).' }
  };
  function lineaire(S) {
    var F = LIN[S.m], A = F.A, id = 'li' + (++uid), th = S.t;
    var u = [2 * Math.cos(th), 2 * Math.sin(th)], fu = [A[0][0] * u[0] + A[0][1] * u[1], A[1][0] * u[0] + A[1][1] * u[1]];
    var r = repere([20, 10, 620, 410], [-6, 6], [-4, 4]);
    var mk = function (n, c) { return '<marker id="' + id + n + '" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" style="fill:' + c + '"/></marker>'; };
    var g = '<defs>' + mk('u', '#334155') + mk('f', 'var(--vert)') + mk('e', 'var(--bleu)') + clip(r) + '</defs>';
    for (var i = -6; i <= 6; i++) g += trait(r, i, -4, i, 4, 'qd') + (i >= -4 && i <= 4 ? trait(r, -6, i, 6, i, 'qd') : '');
    g += axes(r) + '<g clip-path="url(#' + r.cx + ')">';
    if (!F.im) g += '<rect class="vect-p" x="' + r.x0 + '" y="' + r.y0 + '" width="' + (r.x1 - r.x0) + '" height="' + (r.y1 - r.y0) + '"/>';
    else g += trait(r, -9 * F.im[0], -9 * F.im[1], 9 * F.im[0], 9 * F.im[1], 'vect-d');
    if (F.ker) g += trait(r, -9 * F.ker[0], -9 * F.ker[1], 9 * F.ker[0], 9 * F.ker[1], 'ker-d');
    var e1 = [A[0][0], A[1][0]], e2 = [A[0][1], A[1][1]];
    [e1, e2].forEach(function (e) { if (Math.hypot(e[0], e[1]) > 1e-9) g += fleche(r, 0, 0, e[0], e[1], 'vec-e', id + 'e'); });
    g += fleche(r, 0, 0, u[0], u[1], 'vec-u', id + 'u');
    var nul = Math.hypot(fu[0], fu[1]) < 0.05;
    g += nul ? point(r, 0, 0) : fleche(r, 0, 0, fu[0], fu[1], 'vec-f', id + 'f');
    g += '</g>';
    var cote = function (v) { return v[0] >= 0 ? 'start' : 'end'; }, dx = function (v) { return v[0] >= 0 ? 10 : -10; };
    g += lbl(r.X(u[0]) + dx(u), r.Y(u[1]) - 16, '\\vec{u}', { an: cote(u), cls: 'sm', w: 50, h: 40 });
    if (!nul) g += lbl(r.X(fu[0]) + dx(fu), r.Y(fu[1]) + (fu[1] >= 0 ? -16 : 18), 'f(\\vec{u})', { an: cote(fu), cls: 'b sm', w: 90, h: 40 });
    [[e1, 'f(\\vec{e}_1)'], [e2, 'f(\\vec{e}_2)']].forEach(function (c) {
      var e = c[0]; if (Math.hypot(e[0], e[1]) < 1e-9) return;
      g += lbl(r.X(e[0]) + dx(e), r.Y(e[1]) + (e[1] >= 0 ? 4 : -4) + 16, c[1], { an: cote(e), cls: 'tgt sm', w: 90, h: 40 });
    });
    var lab = function (v, d, sg, tex, cls) {      /* étiquette le long de la droite Vect(v), décalée sur le côté */
      var n = Math.hypot(v[0], v[1]), x = d * v[0] / n - sg * 0.55 * v[1] / n, y = d * v[1] / n + sg * 0.55 * v[0] / n;
      return lbl(r.X(x), r.Y(y), tex, { an: 'middle', cls: cls + ' sm', w: 90, h: 40 });
    };
    if (F.ker) g += lab(F.ker, -3.3, 1, '\\ker f', 'o');
    if (F.im) g += lab(F.im, -3.3, -1, '\\text{Im}\\, f', 'b');
    var k = F.ker ? 1 : 0, rg = 2 - k;
    return {
      svg: g,
      infos: [
        { lab: 'L\'application', tex: F.tex, cls: '' },
        { lab: 'Sa matrice', tex: 'A = \\begin{pmatrix} ' + A[0][0] + ' & ' + A[0][1] + ' \\\\ ' + A[1][0] + ' & ' + A[1][1] + ' \\end{pmatrix}', cls: '' },
        { lab: 'Le vecteur', tex: '\\vec{u} = (' + nbT(u[0], 2) + ' ;\\ ' + nbT(u[1], 2) + ')', cls: '' },
        { lab: 'Son image', tex: 'f(\\vec{u}) = (' + nbT(fu[0], 2) + ' ;\\ ' + nbT(fu[1], 2) + ')', cls: 'b' },
        { lab: 'Théorème du rang', tex: '\\dim \\mathbb{R}^2 = \\dim \\ker f + \\text{rg}\\, f = ' + k + ' + ' + rg, cls: 'o' }
      ],
      note: F.note
    };
  }


  /* ─── 17. séries : termes et sommes partielles ─── */
  var FACT = [1]; for (var fi = 1; fi <= 60; fi++) FACT.push(FACT[fi - 1] * fi);
  var SER = {
    geo:  { u: function (k) { return Math.pow(0.5, k); }, k0: 0, yr: [-0.15, 2.4], lim: 2, limTex: '2', tex: 'u_k = \\left(\\tfrac{1}{2}\\right)^k', som: '\\sum_{k=0}^{+\\infty} \\left(\\tfrac{1}{2}\\right)^k = \\dfrac{1}{1 - \\frac{1}{2}} = 2',
            note: 'Série géométrique de raison \\(\\frac{1}{2}\\) : chaque terme est la moitié du précédent, et les sommes partielles montent vers \\(2\\) sans jamais le dépasser.' },
    harm: { u: function (k) { return 1 / k; }, k0: 1, yr: [-0.25, 4.8], lim: null, tex: 'u_k = \\dfrac{1}{k}', som: '\\text{diverge : } S_n \\sim \\ln n', ln: true,
            note: 'Série harmonique : \\(u_k \\to 0\\), et pourtant les sommes partielles grandissent sans limite, aussi vite que \\(\\ln n\\) (en pointillés). Un terme général qui tend vers \\(0\\) ne suffit pas.' },
    riem: { u: function (k) { return 1 / (k * k); }, k0: 1, yr: [-0.12, 2], lim: Math.PI * Math.PI / 6, limTex: '\\frac{\\pi^2}{6}', tex: 'u_k = \\dfrac{1}{k^2}', som: '\\text{converge (Riemann, } \\alpha = 2 > 1)',
            note: 'Série de Riemann avec \\(\\alpha = 2 > 1\\) : elle converge. Sa somme vaut \\(\\frac{\\pi^2}{6} \\approx 1{,}645\\) (résultat hors programme, donné pour la figure).' },
    exp:  { u: function (k) { return 1 / FACT[k]; }, k0: 0, yr: [-0.18, 3.2], lim: Math.E, limTex: 'e', tex: 'u_k = \\dfrac{1^k}{k!}', som: '\\sum_{k=0}^{+\\infty} \\dfrac{1}{k!} = e^1 = e',
            note: 'Série exponentielle en \\(x = 1\\) : les termes \\(\\frac{1}{k!}\\) s\'effondrent très vite, et quelques termes suffisent pour approcher \\(e \\approx 2{,}718\\).' },
    alt:  { u: function (k) { return (k % 2 ? 1 : -1) / k; }, k0: 1, yr: [-0.6, 1.15], lim: Math.LN2, limTex: '\\ln 2', tex: 'u_k = \\dfrac{(-1)^{k+1}}{k}', som: '\\text{converge, mais pas absolument}',
            note: 'Les termes changent de signe : les sommes partielles oscillent autour de \\(\\ln 2\\) et s\'en rapprochent. Mais \\(\\sum |u_k| = \\sum \\frac{1}{k}\\) diverge : la convergence absolue n\'est qu\'une condition suffisante.' }
  };
  var SER_CHOIX = [['geo', '\\left(\\tfrac{1}{2}\\right)^k'], ['harm', '\\tfrac{1}{k}'], ['riem', '\\tfrac{1}{k^2}'], ['exp', '\\tfrac{1}{k!}'], ['alt', '\\tfrac{(-1)^{k+1}}{k}']];
  function serie(S) {
    var F = SER[S.f], N = S.n, kmax = 40;
    var r = repere([60, 20, 930, 340], [-0.8, kmax + 1], F.yr), g = '<defs>' + clip(r) + '</defs>' + axes(r) + '<g clip-path="url(#' + r.cx + ')">';
    if (F.lim != null) g += trait(r, -1, F.lim, kmax + 2, F.lim, 'as');
    if (F.ln) g += courbe(r, function (x) { return Math.log(x); }, [1, Infinity], 'as');
    var Sk = 0, pts = '', Sn = 0, w = (r.X(1) - r.X(0)) * 0.55;
    for (var k = F.k0; k <= kmax; k++) {
      var u = F.u(k); Sk += u;
      if (k <= N) {
        var y0 = r.Y(0), y1 = r.Y(u);
        g += '<rect class="ser-u" x="' + (r.X(k) - w / 2).toFixed(1) + '" y="' + Math.min(y0, y1).toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + Math.abs(y1 - y0).toFixed(1) + '"/>';
        pts += '<circle class="pt-s" cx="' + r.X(k).toFixed(1) + '" cy="' + r.Y(Sk).toFixed(1) + '" r="' + (k === N ? 8 : 5) + '"/>';
        if (k === N) Sn = Sk;
      }
    }
    g += pts + '</g>';
    if (F.lim != null) g += lbl(r.x1 - 6, r.Y(F.lim) - 20, F.limTex, { an: 'end', cls: 'g sm', w: 120, h: 40 });
    if (F.ln) g += lbl(r.x1 - 6, r.Y(Math.log(kmax)) + 24, '\\ln n', { an: 'end', cls: 'g sm', w: 120, h: 40 });
    return {
      svg: g,
      infos: [
        { lab: 'Le terme général', tex: F.tex, cls: '' },
        { lab: 'La somme partielle', tex: 'S_{' + N + '} = ' + nbT(Sn, 4), cls: 'b' },
        { lab: 'Le dernier terme ajouté', tex: 'u_{' + N + '} = ' + nbS(F.u(N)), cls: '' },
        { lab: 'La série', tex: F.som, cls: 'o' }
      ],
      note: 'Les barres sont les termes \\(u_k\\), les points les sommes partielles \\(S_n\\). ' + F.note
    };
  }


  /* ─── 18. lois discrètes infinies : géométrique et Poisson ─── */
  function lois(S) {
    var geo = S.l === 'geo', a = S.a, kmax = geo ? 16 : 20, k0 = geo ? 1 : 0, P = [], m, v, pm = 0, fk = 1;
    for (var k = 0; k <= kmax; k++) {
      if (k > 0) fk *= k;
      var q = k < k0 ? 0 : (geo ? Math.pow(1 - a, k - 1) * a : Math.exp(-a) * Math.pow(a, k) / fk);
      P.push(q); pm = Math.max(pm, q);
    }
    m = geo ? 1 / a : a; v = geo ? (1 - a) / (a * a) : a;
    var sg = Math.sqrt(v), r = repere([60, 20, 930, 330], [-0.8, kmax + 0.8], [0, pm * 1.18]);
    var g = '<defs>' + clip(r) + '</defs><g clip-path="url(#' + r.cx + ')">';
    g += '<rect class="vect-p" x="' + r.X(Math.max(-0.8, m - sg)).toFixed(1) + '" y="' + r.y0 + '" width="' + (r.X(Math.min(kmax + 0.8, m + sg)) - r.X(Math.max(-0.8, m - sg))).toFixed(1) + '" height="' + (r.y1 - r.y0) + '"/>';
    var w = (r.X(1) - r.X(0)) * 0.62;
    for (k = k0; k <= kmax; k++) {
      var y = r.Y(P[k]);
      g += '<rect class="bi-b" x="' + (r.X(k) - w / 2).toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + (r.Y(0) - y).toFixed(1) + '"/>';
    }
    g += trait(r, m, 0, m, pm * 1.18, 'bar') + '</g>' + axes(r);
    for (k = k0; k <= kmax; k += 2) g += lbl(r.X(k), r.y1 + 16, String(k), { an: 'middle', cls: 'g sm', w: 40, h: 30 });
    g += lbl(r.X(m) + 8, r.y0 + 16, '\\mathbb{E}(X)', { cls: 'o sm', w: 120, h: 40 });
    return {
      svg: g,
      infos: [
        { lab: 'La loi', tex: geo ? '\\mathbb{P}(X = k) = (1 - p)^{k-1} p' : '\\mathbb{P}(X = k) = e^{-\\lambda} \\dfrac{\\lambda^k}{k!}', cls: '' },
        { lab: 'Espérance', tex: '\\mathbb{E}(X) = ' + (geo ? '\\dfrac{1}{p} ' : '\\lambda ') + (Math.abs(m - +m.toFixed(2)) > 1e-9 ? '\\approx ' : '= ') + nbC(+m.toFixed(2)), cls: 'o' },
        { lab: 'Variance', tex: 'V(X) = ' + (geo ? '\\dfrac{1-p}{p^2} ' : '\\lambda ') + (Math.abs(v - +v.toFixed(2)) > 1e-9 ? '\\approx ' : '= ') + nbC(+v.toFixed(2)), cls: 'b' }
      ],
      note: (geo ? 'Loi géométrique : la probabilité baisse à chaque rang, multipliée par \\(1 - p\\). Plus \\(p\\) est petit, plus on attend le premier succès longtemps.'
                 : 'Loi de Poisson : les barres montent puis redescendent, avec un sommet près de \\(\\lambda\\), qui est à la fois l\'espérance et la variance.') +
            ' La bande colorée va de \\(\\mathbb{E}(X) - \\sigma\\) à \\(\\mathbb{E}(X) + \\sigma\\). Barres affichées jusqu\'à \\(k = ' + kmax + '\\), la loi continue au-delà.'
    };
  }


  /* ─── 19. intégrales impropres : l'aire jusqu'à une borne qui s'éloigne ─── */
  var IMP = {
    inv2: { f: function (t) { return 1 / (t * t); }, tex: '\\dfrac{1}{t^2}', inf: true, a: 1, yr: [-0.08, 1.25], x: [1.5, 40], x0: 4,
            I: function (x) { return 1 - 1 / x; }, Itex: '1 - \\dfrac{1}{x}', lim: '\\int_1^{+\\infty} \\frac{dt}{t^2} = 1', conv: true,
            note: 'Riemann avec \\(\\alpha = 2 > 1\\) : l\'aire grandit mais reste sous \\(1\\). L\'intégrale converge.' },
    inv:  { f: function (t) { return 1 / t; }, tex: '\\dfrac{1}{t}', inf: true, a: 1, yr: [-0.08, 1.25], x: [1.5, 40], x0: 4,
            I: function (x) { return Math.log(x); }, Itex: '\\ln x', lim: '\\ln x \\to +\\infty : \\text{diverge}', conv: false,
            note: 'Riemann avec \\(\\alpha = 1\\) : la courbe tend vers \\(0\\), et pourtant l\'aire grandit sans limite, comme \\(\\ln x\\). L\'intégrale diverge.' },
    exp:  { f: function (t) { return Math.exp(-t); }, tex: 'e^{-t}', inf: true, a: 0, yr: [-0.08, 1.2], x: [0.5, 40], x0: 2,
            I: function (x) { return 1 - Math.exp(-x); }, Itex: '1 - e^{-x}', lim: '\\int_0^{+\\infty} e^{-t}\\,dt = 1', conv: true,
            note: 'L\'exponentielle décroît si vite que l\'aire se stabilise presque tout de suite à \\(1 = \\frac{1}{\\alpha}\\) (ici \\(\\alpha = 1\\)).' },
    rac:  { f: function (t) { return 1 / Math.sqrt(t); }, tex: '\\dfrac{1}{\\sqrt{t}}', inf: false, b: 1, yr: [-0.3, 6.5], x: [0.005, 0.9], x0: 0.3,
            I: function (x) { return 2 - 2 * Math.sqrt(x); }, Itex: '2 - 2\\sqrt{x}', lim: '\\int_0^1 \\frac{dt}{\\sqrt{t}} = 2', conv: true,
            note: 'Impropre en \\(0\\) : la courbe monte à l\'infini, mais Riemann avec \\(\\alpha = \\frac{1}{2} \\lt 1\\) converge. L\'aire tend vers \\(2\\).' },
    ln:   { f: function (t) { return Math.log(t); }, tex: '\\ln t', inf: false, b: 1, yr: [-4.6, 0.5], x: [0.005, 0.9], x0: 0.3,
            I: function (x) { return -1 - x * Math.log(x) + x; }, Itex: '-1 - x\\ln x + x', lim: '\\int_0^1 \\ln t\\,dt = -1', conv: true,
            note: 'Impropre en \\(0\\) : \\(\\ln t \\to -\\infty\\), mais l\'aire (sous l\'axe, donc négative) tend vers \\(-1\\), car \\(x \\ln x \\to 0\\).' }
  };
  var IMP_CHOIX = [['inv2', '\\tfrac{1}{t^2}'], ['inv', '\\tfrac{1}{t}'], ['exp', 'e^{-t}'], ['rac', '\\tfrac{1}{\\sqrt{t}}'], ['ln', '\\ln t']];
  function impropre(S) {
    var F = IMP[S.f], x = S.x, a = F.inf ? F.a : x, b = F.inf ? x : F.b;
    var xr = F.inf ? [-0.4, Math.max(6, x * 1.12)] : [-0.06, 1.15];
    var r = repere([60, 20, 930, 330], xr, F.yr), g = '<defs>' + clip(r) + '</defs>' + axes(r) + '<g clip-path="url(#' + r.cx + ')">';
    g += aires(r, F.f, a, b) + courbe(r, F.f, [1e-4, Infinity]);
    g += trait(r, x, 0, x, F.f(x), 'gd') + '</g>';
    g += lbl(r.X(x), r.Y(0) + (F.f(x) >= 0 ? 24 : -24), 'x', { an: 'middle', cls: 'o', w: 40, h: 36 });
    var bornes = F.inf ? '_{' + F.a + '}^{x}' : '_{x}^{1}';
    return {
      svg: g,
      infos: [
        { lab: 'La fonction', tex: 'f(t) = ' + F.tex, cls: 'b' },
        { lab: 'L\'intégrale partielle', tex: '\\int' + bornes + ' f(t)\\,dt = ' + F.Itex + ' \\approx ' + nbT(F.I(x), 3), cls: '' },
        { lab: F.inf ? 'Quand \\(x \\to +\\infty\\)' : 'Quand \\(x \\to 0\\)', tex: F.lim, cls: F.conv ? 'tgt' : 'o' }
      ],
      note: 'L\'aire colorée est l\'intégrale sur un segment ; on regarde sa limite quand \\(x\\) va vers la borne impropre. ' + F.note
    };
  }


  /* ─── 20. projecteur et symétrie associés à E = F ⊕ G ─── */
  function projecteur(S) {
    var id = 'pj' + (++uid), th = S.t, ga = S.g * Math.PI / 180, sym = S.m === 'sym';
    var fv = [2, 1], gv = [Math.cos(ga), Math.sin(ga)], u = [3 * Math.cos(th), 3 * Math.sin(th)];
    var det = fv[0] * gv[1] - fv[1] * gv[0], a = (u[0] * gv[1] - u[1] * gv[0]) / det, b = (fv[0] * u[1] - fv[1] * u[0]) / det;
    var xF = [a * fv[0], a * fv[1]], xG = [b * gv[0], b * gv[1]], su = [xF[0] - xG[0], xF[1] - xG[1]];
    var r = repere([20, 10, 620, 410], [-6, 6], [-4, 4]);
    var mk = function (n, c) { return '<marker id="' + id + n + '" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" style="fill:' + c + '"/></marker>'; };
    var g = '<defs>' + mk('u', '#334155') + mk('f', 'var(--vert)') + mk('g', 'var(--bleu)') + mk('s', '#c2410c') + clip(r) + '</defs>';
    for (var i = -6; i <= 6; i++) g += trait(r, i, -4, i, 4, 'qd') + (i >= -4 && i <= 4 ? trait(r, -6, i, 6, i, 'qd') : '');
    g += axes(r) + '<g clip-path="url(#' + r.cx + ')">';
    g += trait(r, -9 * fv[0], -9 * fv[1], 9 * fv[0], 9 * fv[1], 'vect-d');
    g += trait(r, -12 * gv[0], -12 * gv[1], 12 * gv[0], 12 * gv[1], 'g-d');
    g += trait(r, xF[0], xF[1], u[0], u[1], 'gd') + trait(r, xG[0], xG[1], u[0], u[1], 'gd');
    if (sym) g += trait(r, xF[0], xF[1], su[0], su[1], 'gd');
    if (Math.hypot(xF[0], xF[1]) > 0.05) g += fleche(r, 0, 0, xF[0], xF[1], 'vec-f', id + 'f');
    if (Math.hypot(xG[0], xG[1]) > 0.05) g += fleche(r, 0, 0, xG[0], xG[1], 'vec-e', id + 'g');
    g += fleche(r, 0, 0, u[0], u[1], 'vec-u', id + 'u');
    if (sym) g += fleche(r, 0, 0, su[0], su[1], 'vec-w', id + 's');
    g += '</g>';
    var tag = function (v, tex, cls, dy) {
      var n = Math.hypot(v[0], v[1]); if (n < 0.05) return '';
      var x = v[0] + 0.45 * v[0] / n, y = v[1] + 0.45 * v[1] / n;
      return lbl(r.X(x), r.Y(y) + (dy || 0), tex, { an: 'middle', cls: cls + ' sm', w: 110, h: 40 });
    };
    g += tag(u, '\\vec{u}', '') + tag(xF, sym ? '\\vec{x}_F' : 'p(\\vec{u}) = \\vec{x}_F', 'b') + tag(xG, '\\vec{x}_G', 'tgt');
    if (sym) g += tag(su, 's(\\vec{u})', 'o');
    g += lbl(r.X(5.3), r.Y(5.3 * fv[1] / fv[0]) - 18, 'F', { an: 'middle', cls: 'b sm', w: 40, h: 40 });
    var gl = Math.abs(gv[0]) > 0.3 ? [(-5.4) * Math.sign(gv[0]), -5.4 * Math.sign(gv[0]) * gv[1] / gv[0]] : [3.6 * gv[0] / Math.abs(gv[1]), 3.6 * Math.sign(gv[1])];
    if (Math.abs(gl[1]) > 3.6) gl = [3.6 * gl[0] / Math.abs(gl[1]), 3.6 * Math.sign(gl[1])];
    g += lbl(r.X(gl[0]) + 18, r.Y(gl[1]), 'G', { an: 'middle', cls: 'tgt sm', w: 40, h: 40 });
    var cc = function (v) { return '(' + nbT(v[0], 1) + ' ;\\ ' + nbT(v[1], 1) + ')'; };
    return {
      svg: g,
      infos: [
        { lab: 'La décomposition', tex: '\\vec{u} = \\vec{x}_F + \\vec{x}_G', cls: '' },
        { lab: 'La partie dans \\(F\\)', tex: '\\vec{x}_F = ' + cc(xF), cls: 'b' },
        { lab: 'La partie dans \\(G\\)', tex: '\\vec{x}_G = ' + cc(xG), cls: 'tgt' },
        sym ? { lab: 'La symétrie', tex: 's(\\vec{u}) = \\vec{x}_F - \\vec{x}_G = ' + cc(su), cls: 'o' }
            : { lab: 'Le projecteur', tex: 'p(\\vec{u}) = \\vec{x}_F', cls: 'b' }
      ],
      note: sym ? 'La symétrie par rapport à \\(F\\) parallèlement à \\(G\\) garde \\(\\vec{x}_F\\) et retourne \\(\\vec{x}_G\\) : \\(s = 2p - \\text{Id}_E\\). Refaire la symétrie ramène \\(\\vec{u}\\), donc \\(s \\circ s = \\text{Id}_E\\).'
                : 'La projection sur \\(F\\) parallèlement à \\(G\\) garde \\(\\vec{x}_F\\) et efface \\(\\vec{x}_G\\). Projeter une seconde fois ne change rien, donc \\(p \\circ p = p\\). Change la direction de \\(G\\) : la projection change aussi.'
    };
  }


  /* ─── 21. couple de variables : tableau de la loi conjointe ─── */
  function fr9(n) {                          /* n/9 en fraction réduite, en KaTeX */
    if (n === 0) return '0';
    var a = n, b = 9; while (b) { var t = b; b = a % b; a = t; }
    var p = n / a, q = 9 / a;
    return q === 1 ? String(p) : '\\tfrac{' + p + '}{' + q + '}';
  }
  var CPL = {
    ind: [[1, 1, 1], [1, 1, 1], [1, 1, 1]],
    max: [[1, 1, 1], [0, 2, 1], [0, 0, 3]]
  };
  function couple(S) {
    var m = S.m, T = CPL[m === 'max' ? 'max' : 'ind'], som = m === 'somme';
    var mx = T.map(function (r) { return r[0] + r[1] + r[2]; }), my = [0, 1, 2].map(function (j) { return T[0][j] + T[1][j] + T[2][j]; });
    var x0 = 20, y0 = 14, wh = 150, w = 115, hh = 52, h = 58, g = '';
    var X = function (c) { return c === 0 ? x0 : x0 + wh + (c - 1) * w; }, W = function (c) { return c === 0 ? wh : w; };
    var Y = function (l) { return l === 0 ? y0 : y0 + hh + (l - 1) * h; }, H = function (l) { return l === 0 ? hh : h; };
    var cell = function (l, c, cls, tex) {
      g += '<rect class="' + cls + '" x="' + X(c) + '" y="' + Y(l) + '" width="' + W(c) + '" height="' + H(l) + '"/>';
      if (tex) g += lbl(X(c) + W(c) / 2, Y(l) + H(l) / 2, tex, { an: 'middle', w: W(c) - 6, h: H(l) - 4, cls: /=|mathbb/.test(tex) ? 'sm' : '' });
    };
    cell(0, 0, 'tc-h', '');
    g += lbl(X(0) + wh / 2, Y(0) + hh / 2, 'X \\backslash Y', { an: 'middle', w: wh - 6, h: hh - 4, cls: 'g sm' });
    for (var j = 1; j <= 3; j++) cell(0, j, 'tc-h', 'Y = ' + j);
    cell(0, 4, 'tc-m', '\\mathbb{P}(X = i)');
    for (var i = 1; i <= 3; i++) {
      cell(i, 0, 'tc-h', 'X = ' + i);
      for (j = 1; j <= 3; j++) {
        var on = som ? (i + j === S.k) : (i === S.i && j === S.j);
        cell(i, j, on ? 'tc-s' : (T[i - 1][j - 1] ? 'tc' : 'tc tc-z'), fr9(T[i - 1][j - 1]));
      }
      cell(i, 4, (!som && i === S.i) ? 'tc-m tc-ms' : 'tc-m', fr9(mx[i - 1]));
    }
    cell(4, 0, 'tc-m', '\\mathbb{P}(Y = j)');
    for (j = 1; j <= 3; j++) cell(4, j, (!som && j === S.j) ? 'tc-m tc-ms' : 'tc-m', fr9(my[j - 1]));
    cell(4, 4, 'tc-m', '1');
    var infos, note;
    if (som) {
      var tot = 0, parts = [];
      for (i = 1; i <= 3; i++) { j = S.k - i; if (j >= 1 && j <= 3) { tot += T[i - 1][j - 1]; parts.push(fr9(T[i - 1][j - 1])); } }
      infos = [{ lab: 'Les cases où \\(X + Y = ' + S.k + '\\)', tex: '\\mathbb{P}(X + Y = ' + S.k + ') = ' + parts.join(' + ') + (parts.length > 1 ? ' = ' + fr9(tot) : ''), cls: 'b' }];
      note = 'Deux lancers indépendants d\'un dé à trois faces. Pour la loi de \\(X + Y\\), on additionne les cases de la diagonale où \\(i + j = k\\) : c\'est la formule des probabilités totales avec le s.c.e. \\(\\big((X = i)\\big)_i\\).';
    } else {
      var c = T[S.i - 1][S.j - 1], pr = mx[S.i - 1] * my[S.j - 1] / 9, eg = Math.abs(c - pr) < 1e-9;
      var frp = function (v) { var n = Math.round(v * 81), d = 81, a = n, q = d; if (n === 0) return '0'; while (q) { var t = q; q = a % q; a = t; } n /= a; d /= a; return d === 1 ? String(n) : '\\tfrac{' + n + '}{' + d + '}'; };
      infos = [
        { lab: 'La case', tex: '\\mathbb{P}(X = ' + S.i + ', Y = ' + S.j + ') = ' + fr9(c), cls: 'b' },
        { lab: 'Le produit des marges', tex: '\\mathbb{P}(X = ' + S.i + ')\\, \\mathbb{P}(Y = ' + S.j + ') = ' + frp(pr / 9), cls: 'tgt' },
        { lab: 'Comparaison', tex: eg ? '\\text{égaux}' : '\\text{différents}', cls: eg ? 'b' : 'o' }
      ];
      note = m === 'ind' ? '\\(X\\) et \\(Y\\) sont les résultats de deux lancers indépendants d\'un dé à trois faces : chaque case vaut le produit de ses marges, \\(X\\) et \\(Y\\) sont indépendantes.'
                         : '\\(X\\) est le premier lancer, \\(Y\\) le plus grand des deux. Il suffit d\'une case différente du produit de ses marges : \\(X\\) et \\(Y\\) ne sont pas indépendantes (par exemple \\(\\mathbb{P}(X = 2, Y = 1) = 0\\)).';
    }
    return { svg: g, infos: infos, note: note };
  }


  /* ─── 22. accroissements finis ; sommes de Riemann ─── */
  function accroissements(S) {
    var f = function (x) { return x * x * x - 3 * x + 1; }, fp = function (x) { return 3 * x * x - 3; };
    var a = Math.min(S.a, S.b), b = Math.max(S.a, S.b);
    if (b - a < 0.2) b = a + 0.2;
    var sl = (f(b) - f(a)) / (b - a), cs = [], q = 1 + sl / 3;
    if (q >= 0) [Math.sqrt(q), -Math.sqrt(q)].forEach(function (c) { if (c > a + 1e-6 && c < b - 1e-6 && cs.every(function (d) { return Math.abs(d - c) > 1e-6; })) cs.push(c); });
    cs.sort(function (u, v) { return u - v; });
    var r = repere([60, 20, 930, 340], [-2.6, 2.6], [-3.4, 5.4]);
    var g = '<defs>' + clip(r) + '</defs>' + axes(r) + '<g clip-path="url(#' + r.cx + ')">';
    g += courbe(r, f, [-Infinity, Infinity]);
    g += droite(r, a, f(a), sl, 'sc');
    cs.forEach(function (c) { g += droite(r, c, f(c), fp(c), 'tg') + trait(r, c, 0, c, f(c), 'gd') + point(r, c, f(c), 'pt-t'); });
    g += point(r, a, f(a), 'pt fixe') + point(r, b, f(b), 'pt fixe') + '</g>';
    g += lbl(r.X(a), r.Y(0) + 22, 'a', { an: 'middle', cls: 'g sm', w: 40, h: 34 }) + lbl(r.X(b), r.Y(0) + 22, 'b', { an: 'middle', cls: 'g sm', w: 40, h: 34 });
    cs.forEach(function (c, k) { g += lbl(r.X(c), r.Y(0) - 22, cs.length > 1 ? 'c_' + (k + 1) : 'c', { an: 'middle', cls: 'tgt sm', w: 50, h: 34 }); });
    g += lbl(r.x0 + 12, r.y0 + 18, 'f(x) = x^3 - 3x + 1', { cls: 'b sm', w: 300, h: 40 });
    var rolle = Math.abs(f(b) - f(a)) < 0.05;
    return {
      svg: g,
      infos: [
        { lab: 'Pente de la corde', tex: '\\dfrac{f(b) - f(a)}{b - a} = ' + nbT(sl, 2), cls: 'o' },
        { lab: cs.length > 1 ? 'Les points \\(c\\) trouvés' : 'Le point \\(c\\)', tex: cs.map(function (c, k) { return (cs.length > 1 ? 'c_' + (k + 1) : 'c') + ' \\approx ' + nbT(c, 2); }).join(' \\quad '), cls: 'tgt' },
        { lab: 'Et en ce point', tex: "f'(c) = " + nbT(sl, 2), cls: '' }
      ],
      note: (rolle ? 'Ici \\(f(a) = f(b)\\) : la corde est horizontale, c\'est le théorème de Rolle, \\(f\'(c) = 0\\). '
                   : '') + 'Entre \\(a\\) et \\(b\\), il existe toujours au moins un point \\(c\\) où la tangente à la courbe est parallèle à la corde (en orange) : \\(f(b) - f(a) = f\'(c)(b - a)\\). Il peut y en avoir plusieurs.'
    };
  }
  var RIEM = {
    carre: { f: function (x) { return x * x; }, tex: 'x^2', I: 1 / 3, Itex: '\\tfrac{1}{3}', yr: [-0.08, 1.15] },
    exp:   { f: Math.exp, tex: 'e^x', I: Math.E - 1, Itex: 'e - 1', yr: [-0.15, 2.95] },
    rac:   { f: Math.sqrt, tex: '\\sqrt{x}', I: 2 / 3, Itex: '\\tfrac{2}{3}', yr: [-0.08, 1.15] }
  };
  function riemann(S) {
    var F = RIEM[S.f], n = S.n, droite_ = S.c === 'T', som = 0;
    var r = repere([60, 20, 930, 330], [-0.06, 1.08], F.yr), g = '<defs>' + clip(r) + '</defs><g clip-path="url(#' + r.cx + ')">';
    for (var k = 0; k < n; k++) {
      var x0 = k / n, x1 = (k + 1) / n, h = F.f(droite_ ? x1 : x0); som += h / n;
      g += '<rect class="rie-r" x="' + r.X(x0).toFixed(1) + '" y="' + r.Y(h).toFixed(1) + '" width="' + (r.X(x1) - r.X(x0)).toFixed(1) + '" height="' + (r.Y(0) - r.Y(h)).toFixed(1) + '"/>';
    }
    g += courbe(r, F.f, [0, Infinity]) + '</g>' + axes(r);
    g += lbl(r.X(0), r.Y(0) + 20, '0', { an: 'middle', cls: 'g sm', w: 30, h: 30 }) + lbl(r.X(1), r.Y(0) + 20, '1', { an: 'middle', cls: 'g sm', w: 30, h: 30 });
    g += lbl(r.x0 + 30, r.y0 + 18, 'f(x) = ' + F.tex, { cls: 'b sm', w: 300, h: 40 });
    var nom = droite_ ? 'T_{' + n + '} = \\frac{1}{' + n + '} \\sum_{k=1}^{' + n + '} f\\big(\\tfrac{k}{' + n + '}\\big)' : 'S_{' + n + '} = \\frac{1}{' + n + '} \\sum_{k=0}^{' + (n - 1) + '} f\\big(\\tfrac{k}{' + n + '}\\big)';
    return {
      svg: g,
      infos: [
        { lab: 'La somme de Riemann', tex: nom + ' \\approx ' + nbT(som, 4), cls: 'b' },
        { lab: 'L\'intégrale', tex: '\\int_0^1 f(x)\\,dx = ' + F.Itex + ' \\approx ' + nbT(F.I, 4), cls: 'tgt' },
        { lab: 'L\'écart', tex: nbT(Math.abs(som - F.I), 4), cls: 'o' }
      ],
      note: 'Chaque rectangle a pour largeur \\(\\frac{1}{n}\\) et pour hauteur la valeur de \\(f\\) au bord ' + (droite_ ? 'droit' : 'gauche') + ' de sa tranche. Quand \\(n\\) grandit, la somme de leurs aires tend vers l\'intégrale.'
    };
  }


  /* ─── 23. réduction (2e année) : somme directe, vecteurs propres, base propre ─── */
  function mk3(id, n, c) { return '<marker id="' + id + n + '" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" style="fill:' + c + '"/></marker>'; }
  function quad(r) { var g = ''; for (var i = -6; i <= 6; i++) g += trait(r, i, -4, i, 4, 'qd') + (i >= -4 && i <= 4 ? trait(r, -6, i, 6, i, 'qd') : ''); return g; }
  function somme3(S) {
    var id = 'sd' + (++uid), trois = S.m === 'trois', th = S.t, x = [3 * Math.cos(th), 3 * Math.sin(th)];
    var c = trois ? S.c : 0, a = x[0] - c, b = x[1] - c;
    var r = repere([20, 10, 620, 410], [-6, 6], [-4, 4]);
    var g = '<defs>' + mk3(id, 'u', '#334155') + mk3(id, 'f', 'var(--vert)') + mk3(id, 'e', 'var(--bleu)') + mk3(id, 'w', '#c2410c') + clip(r) + '</defs>';
    g += quad(r) + '<g clip-path="url(#' + r.cx + ')">';
    g += trait(r, -7, 0, 7, 0, 'vect-d') + trait(r, 0, -5, 0, 5, 'g-d');
    if (trois) g += trait(r, -5, -5, 5, 5, 'ker-d');
    var A = [a, 0], B = [a, b];
    if (Math.abs(a) > 0.05) g += fleche(r, 0, 0, a, 0, 'vec-f', id + 'f');
    if (Math.abs(b) > 0.05) g += fleche(r, A[0], A[1], B[0], B[1], 'vec-e', id + 'e');
    if (trois && Math.abs(c) > 0.05) g += fleche(r, B[0], B[1], x[0], x[1], 'vec-w', id + 'w');
    g += fleche(r, 0, 0, x[0], x[1], 'vec-u', id + 'u') + '</g>';
    g += lbl(r.X(5.4), r.Y(0) - 18, 'F_1', { an: 'middle', cls: 'b sm', w: 50, h: 36 });
    g += lbl(r.X(0) + 26, r.Y(3.6), 'F_2', { an: 'middle', cls: 'tgt sm', w: 50, h: 36 });
    if (trois) g += lbl(r.X(3.4) + 26, r.Y(3.4), 'F_3', { an: 'middle', cls: 'o sm', w: 50, h: 36 });
    var n = Math.hypot(x[0], x[1]);
    g += lbl(r.X(x[0] - 0.45 * x[1] / n), r.Y(x[1] + 0.45 * x[0] / n), 'x', { an: 'middle', cls: 'sm', w: 40, h: 36 });
    var infos = [
      { lab: 'La partie dans \\(F_1\\)', tex: 'x_1 = (' + nbC(a) + ' ;\\ 0)', cls: 'b' },
      { lab: 'La partie dans \\(F_2\\)', tex: 'x_2 = (0 ;\\ ' + nbC(b) + ')', cls: 'tgt' }
    ];
    if (trois) infos.push({ lab: 'La partie dans \\(F_3\\)', tex: 'x_3 = (' + nbC(c) + ' ;\\ ' + nbC(c) + ')', cls: 'o' });
    return {
      svg: g, infos: infos,
      note: trois ? 'Fais glisser \\(c\\) : à chaque valeur, une autre écriture \\(x = x_1 + x_2 + x_3\\) du même vecteur. L\'écriture n\'est pas unique, la somme \\(F_1 + F_2 + F_3\\) n\'est pas directe, alors que les intersections deux à deux sont réduites à \\(\\{0\\}\\).'
                  : 'Avec deux droites distinctes, chaque vecteur \\(x\\) du plan s\'écrit d\'une seule façon \\(x = x_1 + x_2\\) : \\(\\mathbb{R}^2 = F_1 \\oplus F_2\\). Ajoute une troisième droite pour voir l\'unicité disparaître.'
    };
  }
  var PROP = {
    sym: { A: [[1, 2], [2, 1]], dirs: [[[1, 1], 3], [[1, -1], -1]], sp: '\\{-1,\\ 3\\}',
           note: 'Fais tourner \\(u\\) : sur les deux droites en couleur, \\(Au\\) reste sur la droite de \\(u\\). Sur \\(\\text{Vect}\\big((1, 1)\\big)\\), \\(u\\) est multiplié par \\(3\\) ; sur \\(\\text{Vect}\\big((1, -1)\\big)\\), il est retourné : \\(\\lambda = -1\\). Deux directions propres qui forment une base : \\(A\\) est diagonalisable.' },
    tri: { A: [[2, 1], [0, 1]], dirs: [[[1, 0], 2], [[1, -1], 1]], sp: '\\{1,\\ 2\\}',
           note: 'Matrice triangulaire : ses valeurs propres \\(2\\) et \\(1\\) se lisent sur la diagonale. Sur l\'axe des abscisses, \\(u\\) est doublé ; sur \\(\\text{Vect}\\big((1, -1)\\big)\\), il ne bouge pas. Deux valeurs propres distinctes en dimension \\(2\\) : diagonalisable.' },
    rot: { A: [[0, -1], [1, 0]], dirs: [], sp: '\\varnothing',
           note: 'Rotation d\'un quart de tour : \\(Ru\\) est toujours perpendiculaire à \\(u\\), jamais sur la même droite. Aucune direction n\'est conservée, \\(R\\) n\'a aucune valeur propre réelle : elle n\'est pas diagonalisable.' },
    nil: { A: [[0, 1], [0, 0]], dirs: [[[1, 0], 0]], sp: '\\{0\\}',
           note: 'Une seule direction propre, l\'axe des abscisses, où \\(Nu = 0 = 0 \\cdot u\\) (\\(\\lambda = 0\\)). Une droite ne suffit pas à faire une base du plan : \\(N\\) n\'est pas diagonalisable.' }
  };
  function angDirs(F) { var t = []; F.dirs.forEach(function (d) { var a = Math.atan2(d[0][1], d[0][0]); if (a < 0) a += 2 * Math.PI; t.push(a, (a + Math.PI) % (2 * Math.PI)); }); return t; }
  function propres(S) {
    var F = PROP[S.m], A = F.A, id = 'vp' + (++uid), th = S.t, L = S.m === 'sym' ? 1.4 : 1.8;
    var u = [L * Math.cos(th), L * Math.sin(th)], Au = [A[0][0] * u[0] + A[0][1] * u[1], A[1][0] * u[0] + A[1][1] * u[1]];
    var r = repere([20, 10, 620, 410], [-6, 6], [-4, 4]);
    var g = '<defs>' + mk3(id, 'u', '#334155') + mk3(id, 'f', 'var(--vert)') + clip(r) + '</defs>' + quad(r) + axes(r) + '<g clip-path="url(#' + r.cx + ')">';
    F.dirs.forEach(function (d) { var v = d[0], k = 9 / Math.hypot(v[0], v[1]); g += trait(r, -k * v[0], -k * v[1], k * v[0], k * v[1], 'vect-d'); });
    var nA = Math.hypot(Au[0], Au[1]), col = nA < 0.05 || Math.abs(u[0] * Au[1] - u[1] * Au[0]) < 0.04 * L * nA;
    var lam = nA < 0.05 ? 0 : (u[0] * Au[0] + u[1] * Au[1]) / (L * L);
    g += fleche(r, 0, 0, u[0], u[1], 'vec-u', id + 'u');
    g += nA < 0.05 ? point(r, 0, 0) : fleche(r, 0, 0, Au[0], Au[1], 'vec-f', id + 'f');
    g += '</g>';
    var cote = function (v) { return v[0] >= 0 ? 'start' : 'end'; }, dx = function (v) { return v[0] >= 0 ? 10 : -10; };
    var nm = S.m === 'rot' ? 'R' : (S.m === 'nil' ? 'N' : 'A');
    var memeCote = col && lam > 0;
    g += lbl(r.X(u[0]) + dx(u), r.Y(u[1]) + (memeCote ? 18 : -16), 'u', { an: cote(u), cls: 'sm', w: 40, h: 36 });
    if (nA >= 0.05) g += lbl(r.X(Au[0]) + dx(Au), r.Y(Au[1]) + (Au[1] >= 0 ? -16 : 18), nm + 'u', { an: cote(Au), cls: 'b sm', w: 60, h: 36 });
    var M = nm + ' = \\begin{pmatrix} ' + A[0][0] + ' & ' + A[0][1] + ' \\\\ ' + A[1][0] + ' & ' + A[1][1] + ' \\end{pmatrix}';
    return {
      svg: g,
      infos: [
        { lab: 'La matrice', tex: M, cls: '' },
        { lab: 'Le vecteur et son image', tex: 'u = (' + nbC(u[0]) + ' ;\\ ' + nbC(u[1]) + ') \\quad ' + nm + 'u = (' + nbC(Au[0]) + ' ;\\ ' + nbC(Au[1]) + ')', cls: 'b' },
        col ? { lab: 'Vecteur propre !', tex: nm + 'u = ' + (function (l) { return l === 1 ? 'u' : (l === -1 ? '-u' : (l === 0 ? '0' : nbC(l) + '\\, u')); })(Math.round(lam * 100) / 100) + ' \\quad (\\lambda = ' + nbC(Math.round(lam * 100) / 100) + ')', cls: 'tgt' }
            : { lab: 'Sur la même droite ?', tex: '\\text{non : } u \\text{ n\'est pas propre}', cls: 'o' },
        { lab: 'Le spectre', tex: '\\text{Sp}(' + nm + ') = ' + F.sp, cls: '' }
      ],
      note: F.note
    };
  }
  function diagbase(S) {
    var A = [[1, 1], [-2, 4]], v1 = [1, 1], v2 = [1, 2], id = 'db' + (++uid), th = S.t, prop = S.b === 'prop';
    var ca = 0.45 * Math.cos(th), cb = 0.45 * Math.sin(th), u = [ca * v1[0] + cb * v2[0], ca * v1[1] + cb * v2[1]], fu = [A[0][0] * u[0] + A[0][1] * u[1], A[1][0] * u[0] + A[1][1] * u[1]];
    var co = function (v) { return [2 * v[0] - v[1], -v[0] + v[1]]; };          /* coordonnées dans (v1, v2) : P^{-1} = (2 -1 ; -1 1) */
    var cu = co(u), cf = co(fu);
    var r = repere([20, 10, 620, 410], [-4.5, 4.5], [-3, 3]);
    var g = '<defs>' + mk3(id, 'u', '#334155') + mk3(id, 'f', 'var(--vert)') + mk3(id, 'e', 'var(--bleu)') + clip(r) + '</defs><g clip-path="url(#' + r.cx + ')">';
    if (prop) {
      for (var i = -8; i <= 8; i++) g += trait(r, i * v1[0] - 9 * v2[0], i * v1[1] - 9 * v2[1], i * v1[0] + 9 * v2[0], i * v1[1] + 9 * v2[1], 'qd') + trait(r, i * v2[0] - 9 * v1[0], i * v2[1] - 9 * v1[1], i * v2[0] + 9 * v1[0], i * v2[1] + 9 * v1[1], 'qd');
      g += trait(r, -9 * v1[0], -9 * v1[1], 9 * v1[0], 9 * v1[1], 'vect-d') + trait(r, -5 * v2[0], -5 * v2[1], 5 * v2[0], 5 * v2[1], 'vect-d');
      g += trait(r, cf[0] * v1[0], cf[0] * v1[1], fu[0], fu[1], 'gd') + trait(r, cf[1] * v2[0], cf[1] * v2[1], fu[0], fu[1], 'gd');
      g += fleche(r, 0, 0, v1[0], v1[1], 'vec-e', id + 'e') + fleche(r, 0, 0, v2[0], v2[1], 'vec-e', id + 'e');
    } else {
      for (var q = -4; q <= 4; q++) g += trait(r, q, -3, q, 3, 'qd') + (q >= -3 && q <= 3 ? trait(r, -4.5, q, 4.5, q, 'qd') : '');
      g += axes(r);
      g += trait(r, fu[0], 0, fu[0], fu[1], 'gd') + trait(r, 0, fu[1], fu[0], fu[1], 'gd');
      g += fleche(r, 0, 0, 1, 0, 'vec-e', id + 'e') + fleche(r, 0, 0, 0, 1, 'vec-e', id + 'e');
    }
    g += fleche(r, 0, 0, u[0], u[1], 'vec-u', id + 'u') + fleche(r, 0, 0, fu[0], fu[1], 'vec-f', id + 'f') + '</g>';
    var cote = function (v) { return v[0] >= 0 ? 'start' : 'end'; }, dx = function (v) { return v[0] >= 0 ? 10 : -10; };
    g += lbl(r.X(fu[0]) + dx(fu), r.Y(fu[1]) + (fu[1] >= 0 ? -16 : 18), 'f(u)', { an: cote(fu), cls: 'b sm', w: 70, h: 36 });
    if (prop) g += lbl(r.X(v1[0]) + 14, r.Y(v1[1]) + 14, 'v_1', { cls: 'tgt sm', w: 40, h: 36 }) + lbl(r.X(v2[0]) - 12, r.Y(v2[1]), 'v_2', { an: 'end', cls: 'tgt sm', w: 40, h: 36 });
    else g += lbl(r.X(1) + 4, r.Y(0) + 16, 'e_1', { cls: 'tgt sm', w: 40, h: 36 }) + lbl(r.X(0) - 8, r.Y(1), 'e_2', { an: 'end', cls: 'tgt sm', w: 40, h: 36 });
    var pc = function (v) { return '\\begin{pmatrix} ' + nbC(v[0]) + ' \\\\ ' + nbC(v[1]) + ' \\end{pmatrix}'; };
    var c1 = prop ? cu : u, c2 = prop ? cf : fu;
    return {
      svg: g,
      infos: [
        { lab: prop ? 'Dans la base \\((v_1, v_2)\\)' : 'Dans la base canonique', tex: prop ? "D = P^{-1}AP = \\begin{pmatrix} 2 & 0 \\\\ 0 & 3 \\end{pmatrix}" : 'A = \\begin{pmatrix} 1 & 1 \\\\ -2 & 4 \\end{pmatrix}', cls: '' },
        { lab: 'Coordonnées de \\(u\\)', tex: (prop ? "X' = " : 'X = ') + pc(c1), cls: '' },
        { lab: 'Coordonnées de \\(f(u)\\)', tex: (prop ? "DX' = " : 'AX = ') + pc(c2), cls: 'b' }
      ],
      note: prop ? 'Dans la base de vecteurs propres \\(v_1 = (1, 1)\\), \\(v_2 = (1, 2)\\), \\(f\\) ne fait qu\'étirer : la première coordonnée est multipliée par \\(2\\), la seconde par \\(3\\). C\'est tout l\'intérêt de diagonaliser : la matrice de \\(f\\) devient diagonale, \\(D = P^{-1}AP\\) avec \\(P = \\begin{pmatrix} 1 & 1 \\\\ 1 & 2 \\end{pmatrix}\\).'
                : 'Dans la base canonique, les coordonnées de \\(f(u)\\) mélangent celles de \\(u\\) : \\(f(x, y) = (x + y,\\ -2x + 4y)\\). Passe dans la base de vecteurs propres pour voir \\(f\\) agir coordonnée par coordonnée.'
    };
  }


  /* ─── 24. produit scalaire (2e année) : Cauchy-Schwarz, orthogonalité, Gram-Schmidt ─── */
  function grilleIso(r, xm, ym) { var g = ''; for (var i = -Math.floor(xm); i <= xm; i++) g += trait(r, i, -ym, i, ym, 'qd'); for (var j = -Math.floor(ym); j <= ym; j++) g += trait(r, -xm, j, xm, j, 'qd'); return g; }
  function etiq(r, v, tex, cls, d, w) {
    var n = Math.hypot(v[0], v[1]) || 1; d = d || 0.42;
    return lbl(r.X(v[0] + d * v[0] / n), r.Y(v[1] + d * v[1] / n), tex, { an: 'middle', cls: (cls || '') + ' sm', w: w || 70, h: 36 });
  }
  function etiqMil(r, a, b, tex, cls, sg, w) {          /* étiquette au milieu d'un segment, décalée sur le côté */
    var dx = b[0] - a[0], dy = b[1] - a[1], n = Math.hypot(dx, dy) || 1, m = [(a[0] + b[0]) / 2 - sg * 0.4 * dy / n, (a[1] + b[1]) / 2 + sg * 0.4 * dx / n];
    return lbl(r.X(m[0]), r.Y(m[1]), tex, { an: 'middle', cls: (cls || '') + ' sm', w: w || 80, h: 36 });
  }
  function angleDroit(r, d1, d2, a) {
    var n1 = Math.hypot(d1[0], d1[1]), n2 = Math.hypot(d2[0], d2[1]), p = [a * d1[0] / n1, a * d1[1] / n1], q = [a * d2[0] / n2, a * d2[1] / n2];
    return '<path class="ad" d="M' + r.X(p[0]).toFixed(1) + ',' + r.Y(p[1]).toFixed(1) + ' L' + r.X(p[0] + q[0]).toFixed(1) + ',' + r.Y(p[1] + q[1]).toFixed(1) + ' L' + r.X(q[0]).toFixed(1) + ',' + r.Y(q[1]).toFixed(1) + '"/>';
  }
  function cauchy(S) {
    var id = 'cs' + (++uid), a0 = 0.25, u = [3 * Math.cos(a0), 3 * Math.sin(a0)], t = S.t, L = 2.2;
    var v = [L * Math.cos(a0 + t), L * Math.sin(a0 + t)], ps = u[0] * v[0] + u[1] * v[1], nu = 3, nv = L;
    var r = repere([20, 10, 620, 410], [-6, 6], [-4, 4]);
    var g = '<defs>' + mk3(id, 'u', '#334155') + mk3(id, 'v', '#0f766e') + mk3(id, 'f', 'var(--vert)') + mk3(id, 'w', '#c2410c') + clip(r) + '</defs>' + grilleIso(r, 6, 4) + '<g clip-path="url(#' + r.cx + ')">';
    var infos, note, s_ = [u[0] + v[0], u[1] + v[1]], d_ = [u[0] - v[0], u[1] - v[1]];
    if (S.m === 'cs') {
      var k = ps / (nu * nu), p = [k * u[0], k * u[1]];
      g += trait(r, -9 * u[0] / nu, -9 * u[1] / nu, 9 * u[0] / nu, 9 * u[1] / nu, 'vect-d');
      g += trait(r, v[0], v[1], p[0], p[1], 'gd');
      if (Math.abs(k) > 0.02) g += fleche(r, 0, 0, p[0], p[1], 'vec-f', id + 'f');
      g += fleche(r, 0, 0, u[0], u[1], 'vec-u', id + 'u') + fleche(r, 0, 0, v[0], v[1], 'vec-v', id + 'v') + '</g>';
      g += etiq(r, u, 'u', '') + etiq(r, v, 'v', 'tgt');
      var eg = Math.abs(Math.abs(ps) - nu * nv) < 1e-6;
      infos = [
        { lab: 'Le produit scalaire', tex: '\\langle u, v\\rangle = ' + nbC(ps), cls: 'b' },
        { lab: 'Le produit des normes', tex: '\\|u\\|\\,\\|v\\| = 3 \\times 2{,}2 = 6{,}6', cls: '' },
        { lab: 'Cauchy-Schwarz', tex: eg ? '|\\langle u, v\\rangle| = \\|u\\|\\,\\|v\\|' : '|\\langle u, v\\rangle| \\lt \\|u\\|\\,\\|v\\|', cls: eg ? 'tgt' : 'o' }
      ];
      note = 'Le produit scalaire vaut \\(\\|u\\|\\) fois la mesure algébrique de la projection de \\(v\\) sur la droite de \\(u\\) (en couleur). Cette projection ne dépasse jamais \\(\\|v\\|\\) : c\'est l\'inégalité de Cauchy-Schwarz. Il y a égalité seulement quand \\(u\\) et \\(v\\) sont colinéaires.';
    } else if (S.m === 'tri') {
      g += fleche(r, 0, 0, u[0], u[1], 'vec-u', id + 'u') + fleche(r, u[0], u[1], s_[0], s_[1], 'vec-v', id + 'v') + fleche(r, 0, 0, s_[0], s_[1], 'vec-f', id + 'f') + '</g>';
      g += etiqMil(r, [0, 0], u, 'u', '', -1) + etiqMil(r, u, s_, 'v', 'tgt', -1) + etiqMil(r, [0, 0], s_, 'u + v', 'b', 1.5);
      var ns = Math.hypot(s_[0], s_[1]), eg2 = Math.abs(ns - 5.2) < 1e-6;
      infos = [
        { lab: 'Le troisième côté', tex: '\\|u + v\\| = ' + nbC(ns), cls: 'b' },
        { lab: 'La somme des deux autres', tex: '\\|u\\| + \\|v\\| = 3 + 2{,}2 = 5{,}2', cls: '' },
        { lab: 'Inégalité triangulaire', tex: eg2 ? '\\|u + v\\| = \\|u\\| + \\|v\\|' : '\\|u + v\\| \\lt \\|u\\| + \\|v\\|', cls: eg2 ? 'tgt' : 'o' }
      ];
      note = 'Dans un triangle, un côté est plus court que la somme des deux autres. L\'égalité n\'a lieu que si le triangle est aplati, avec \\(u\\) et \\(v\\) de même sens (\\(v\\) positivement lié à \\(u\\)).';
    } else {
      g += '<path class="par-p" d="M' + r.X(0) + ',' + r.Y(0) + ' L' + r.X(u[0]).toFixed(1) + ',' + r.Y(u[1]).toFixed(1) + ' L' + r.X(s_[0]).toFixed(1) + ',' + r.Y(s_[1]).toFixed(1) + ' L' + r.X(v[0]).toFixed(1) + ',' + r.Y(v[1]).toFixed(1) + ' Z"/>';
      g += fleche(r, 0, 0, u[0], u[1], 'vec-u', id + 'u') + fleche(r, 0, 0, v[0], v[1], 'vec-v', id + 'v') + fleche(r, 0, 0, s_[0], s_[1], 'vec-f', id + 'f') + fleche(r, v[0], v[1], u[0], u[1], 'vec-w', id + 'w') + '</g>';
      g += etiq(r, u, 'u', '') + etiq(r, v, 'v', 'tgt') + etiq(r, s_, 'u + v', 'b', 0.5, 80) + lbl(r.X(v[0] + 0.25 * (u[0] - v[0]) - 0.5 * (u[1] - v[1]) / Math.hypot(d_[0], d_[1])), r.Y(v[1] + 0.25 * (u[1] - v[1]) + 0.5 * (u[0] - v[0]) / Math.hypot(d_[0], d_[1])), 'u - v', { an: 'middle', cls: 'o sm', w: 80, h: 36 });
      var A = s_[0] * s_[0] + s_[1] * s_[1] + d_[0] * d_[0] + d_[1] * d_[1], rect = Math.abs(ps) < 1e-6;
      infos = [
        { lab: 'Les carrés des diagonales', tex: '\\|u + v\\|^2 + \\|u - v\\|^2 = ' + nbC(A), cls: 'b' },
        { lab: 'Les carrés des côtés', tex: '2\\big(\\|u\\|^2 + \\|v\\|^2\\big) = 2(9 + 4{,}84) = 27{,}68', cls: '' },
        rect ? { lab: 'Un rectangle !', tex: '\\|u + v\\|^2 = \\|u\\|^2 + \\|v\\|^2', cls: 'tgt' }
             : { lab: 'Le produit scalaire', tex: '\\langle u, v\\rangle = ' + nbC(ps), cls: 'o' }
      ];
      note = 'L\'identité du parallélogramme est toujours vraie : la somme des carrés des diagonales vaut la somme des carrés des quatre côtés. Amène l\'angle à \\(90^\\circ\\) : les diagonales deviennent égales, \\(\\langle u, v\\rangle = 0\\), et on retrouve Pythagore.';
    }
    return { svg: g, infos: infos, note: note };
  }
  function orthoprod(S) {
    var id = 'op' + (++uid), phi = S.p === 'phi', th = S.t, c = Math.cos(th), sn = Math.sin(th);
    var B = function (a, b) { return a[0] * b[0] + (phi ? 2 : 1) * a[1] * b[1]; };
    var n0 = Math.sqrt(B([c, sn], [c, sn])), u = [1.5 * c / n0, 1.5 * sn / n0], w = phi ? [-2 * u[1], u[0]] : [-u[1], u[0]];
    var x = [1.0, 3.0], kD = B(x, u) / B(u, u), xD = [kD * u[0], kD * u[1]], xH = [x[0] - xD[0], x[1] - xD[1]];
    var r = repere([20, 10, 620, 410], [-6, 6], [-4, 4]);
    var g = '<defs>' + mk3(id, 'u', '#334155') + mk3(id, 'f', 'var(--vert)') + mk3(id, 'e', 'var(--bleu)') + mk3(id, 'x', '#c2410c') + clip(r) + '</defs>' + grilleIso(r, 6, 4) + '<g clip-path="url(#' + r.cx + ')">';
    var pts = []; for (var i = 0; i <= 72; i++) { var a = i * Math.PI / 36; pts.push(r.X(1.5 * Math.cos(a)).toFixed(1) + ',' + r.Y(1.5 * Math.sin(a) / (phi ? Math.SQRT2 : 1)).toFixed(1)); }
    g += '<polyline class="cs-c" points="' + pts.join(' ') + '"/>';
    var nw = Math.hypot(w[0], w[1]);
    g += trait(r, -9 * u[0], -9 * u[1], 9 * u[0], 9 * u[1], 'vect-d') + trait(r, -9 * w[0] / nw, -9 * w[1] / nw, 9 * w[0] / nw, 9 * w[1] / nw, 'g-d');
    if (!phi) g += angleDroit(r, u, w, 0.45);
    g += trait(r, x[0], x[1], xD[0], xD[1], 'gd') + trait(r, x[0], x[1], xH[0], xH[1], 'gd');
    if (Math.hypot(xD[0], xD[1]) > 0.05) g += fleche(r, 0, 0, xD[0], xD[1], 'vec-f', id + 'f');
    if (Math.hypot(xH[0], xH[1]) > 0.05) g += fleche(r, 0, 0, xH[0], xH[1], 'vec-e', id + 'e');
    g += fleche(r, 0, 0, u[0], u[1], 'vec-u', id + 'u') + fleche(r, 0, 0, x[0], x[1], 'vec-w', id + 'x') + '</g>';
    g += lbl(r.X(u[0] - 0.4 * u[1] / 1.5), r.Y(u[1] + 0.4 * u[0] / 1.5), 'u', { an: 'middle', cls: 'sm', w: 40, h: 36 }) + etiq(r, x, 'x', 'o') + lbl(r.X(xD[0] + 0.45 * xD[1] / Math.hypot(xD[0], xD[1])), r.Y(xD[1] - 0.45 * xD[0] / Math.hypot(xD[0], xD[1])), 'x_D', { an: 'middle', cls: 'b sm', w: 60, h: 36 }) + etiq(r, xH, 'x_{D^\\perp}', 'tgt', 0.65, 80);
    var ps = phi ? '\\varphi(a, b) = a_1b_1 + 2a_2b_2' : '\\langle a, b\\rangle = a_1b_1 + a_2b_2';
    var autre = phi ? (u[0] * w[0] + u[1] * w[1]) : (u[0] * w[0] + 2 * u[1] * w[1]);
    return {
      svg: g,
      infos: [
        { lab: 'Le produit scalaire', tex: ps, cls: '' },
        { lab: 'Si \\(u = (a, b)\\), l\'orthogonal de \\(D = \\text{Vect}(u)\\)', tex: 'D^\\perp = \\text{Vect}\\big((' + (phi ? '-2b' : '-b') + ',\\ a)\\big)', cls: 'tgt' },
        { lab: 'Avec l\'autre produit scalaire', tex: (phi ? '\\langle u, w\\rangle' : '\\varphi(u, w)') + ' = ' + nbC(autre), cls: Math.abs(autre) < 0.005 ? 'b' : 'o' }
      ],
      note: phi ? 'Pour \\(\\varphi\\), la « sphère » des vecteurs de norme \\(1{,}5\\) est une ellipse, et \\(D^\\perp\\) n\'est plus la perpendiculaire du dessin : l\'orthogonalité dépend du produit scalaire. On a encore \\(\\mathbb{R}^2 = D \\oplus D^\\perp\\) : \\(x = x_D + x_{D^\\perp}\\).'
               : 'Pour le produit scalaire usuel, \\(D^\\perp\\) est la droite perpendiculaire à \\(D\\), et tout vecteur \\(x\\) s\'écrit de façon unique \\(x = x_D + x_{D^\\perp}\\) : \\(\\mathbb{R}^2 = D \\oplus D^\\perp\\). Passe à \\(\\varphi\\) pour voir l\'orthogonal changer.'
    };
  }
  function gram(S) {
    var id = 'gs' + (++uid), u1 = [2.4, 0.9], a = S.a, u2 = [2.6 * Math.cos(a), 2.6 * Math.sin(a)], e = S.e;
    var n1 = Math.hypot(u1[0], u1[1]), w1 = [u1[0] / n1, u1[1] / n1], c = u2[0] * w1[0] + u2[1] * w1[1], p = [c * w1[0], c * w1[1]];
    var v2 = [u2[0] - p[0], u2[1] - p[1]], n2 = Math.hypot(v2[0], v2[1]), w2 = n2 > 1e-9 ? [v2[0] / n2, v2[1] / n2] : [0, 0];
    var r = repere([20, 10, 620, 410], [-4.5, 4.5], [-3, 3]);
    var g = '<defs>' + mk3(id, 'u', '#334155') + mk3(id, 'v', '#0f766e') + mk3(id, 'f', 'var(--vert)') + mk3(id, 'w', '#c2410c') + clip(r) + '</defs>' + grilleIso(r, 4.5, 3) + '<g clip-path="url(#' + r.cx + ')">';
    var pts = []; for (var i = 0; i <= 72; i++) { var t = i * Math.PI / 36; pts.push(r.X(Math.cos(t)).toFixed(1) + ',' + r.Y(Math.sin(t)).toFixed(1)); }
    g += '<polyline class="cs-c" points="' + pts.join(' ') + '"/>';
    g += trait(r, -9 * w1[0], -9 * w1[1], 9 * w1[0], 9 * w1[1], 'vect-d');
    g += fleche(r, 0, 0, u1[0], u1[1], 'vec-u' + (e > 1 ? ' fin' : ''), id + 'u') + fleche(r, 0, 0, u2[0], u2[1], 'vec-v' + (e === 1 ? ' fin' : ''), id + 'v');
    if (e >= 2) {
      g += trait(r, u2[0], u2[1], p[0], p[1], 'gd');
      if (Math.abs(c) > 0.03) g += fleche(r, 0, 0, p[0], p[1], 'vec-w', id + 'w');
      if (n2 > 0.03) g += fleche(r, 0, 0, v2[0], v2[1], e === 3 ? 'vec-v fin' : 'vec-v', id + 'v');
    }
    g += fleche(r, 0, 0, w1[0], w1[1], 'vec-f', id + 'f');
    if (e === 3 && n2 > 1e-6) g += angleDroit(r, w1, w2, 0.3) + fleche(r, 0, 0, w2[0], w2[1], 'vec-f', id + 'f');
    g += '</g>';
    g += etiq(r, u1, 'u_1', '') + etiq(r, u2, 'u_2', 'tgt') + lbl(r.X(w1[0] - 0.3 * w1[1]), r.Y(w1[1] + 0.3 * w1[0]), 'w_1', { an: 'middle', cls: 'b sm', w: 50, h: 36 });
    if (e >= 2 && Math.abs(c) > 0.3) g += etiqMil(r, [0, 0], p, '\\langle u_2, w_1\\rangle w_1', 'o', -1, 130);
    if (e === 2 && n2 > 0.3) g += etiq(r, v2, 'v_2', 'tgt', 0.4);
    if (e === 3 && n2 > 1e-6) g += etiq(r, w2, 'w_2', 'b', 0.35, 50);
    var pc = function (q) { return '(' + nbC(q[0]) + ' ;\\ ' + nbC(q[1]) + ')'; }, infos;
    if (e === 1) infos = [{ lab: 'La norme de \\(u_1\\)', tex: '\\|u_1\\| = \\sqrt{2{,}4^2 + 0{,}9^2} \\approx ' + nbC(n1), cls: '' }, { lab: 'On norme', tex: 'w_1 = \\dfrac{u_1}{\\|u_1\\|} \\approx ' + pc(w1), cls: 'b' }];
    else if (e === 2) infos = [{ lab: 'Ce qui dépasse sur \\(w_1\\)', tex: '\\langle u_2, w_1\\rangle \\approx ' + nbC(c), cls: 'o' }, { lab: 'On le retire', tex: 'v_2 = u_2 - \\langle u_2, w_1\\rangle w_1 \\approx ' + pc(v2), cls: 'tgt' }];
    else infos = [{ lab: 'On norme', tex: 'w_2 = \\dfrac{v_2}{\\|v_2\\|} \\approx ' + pc(w2), cls: 'b' }, { lab: 'Vérification', tex: '\\langle w_1, w_2\\rangle = 0, \\ \\|w_1\\| = \\|w_2\\| = 1', cls: 'tgt' }];
    var notes = ['Étape 1 : on garde la direction de \\(u_1\\) et on la ramène sur le cercle unité. \\(\\text{Vect}(w_1) = \\text{Vect}(u_1)\\).',
                 'Étape 2 : on enlève à \\(u_2\\) ce qui « dépasse » sur \\(w_1\\), sa projection (en orange). Ce qui reste, \\(v_2\\), est orthogonal à \\(w_1\\). Il n\'est nul que si \\(u_2\\) est colinéaire à \\(u_1\\) : la famille doit être libre.',
                 'Étape 3 : on norme \\(v_2\\). La famille \\((w_1, w_2)\\) est orthonormée et engendre le même plan que \\((u_1, u_2)\\). Fais tourner \\(u_2\\) : \\(w_2\\) change de sens, mais reste orthogonal à \\(w_1\\).'];
    return { svg: g, infos: infos, note: notes[e - 1] };
  }

  /* ─── 38. densité et fonction de répartition : F_X(x) est l'aire sous f_X jusqu'à x ─── */
  function erfA(x) {                         /* Abramowitz et Stegun 7.1.26 (erreur < 1,5e-7) */
    var s = x < 0 ? -1 : 1; x = Math.abs(x);
    var t = 1 / (1 + 0.3275911 * x);
    var y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x);
    return s * y;
  }
  function Phi(x) { return 0.5 * (1 + erfA(x / Math.SQRT2)); }
  function gammaFn(z) {                      /* Lanczos, z > 0 */
    var g = 7, c = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313, -176.61502916214059, 12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7];
    if (z < 0.5) return Math.PI / (Math.sin(Math.PI * z) * gammaFn(1 - z));
    z -= 1; var x = c[0];
    for (var i = 1; i < g + 2; i++) x += c[i] / (z + i);
    var t = z + g + 0.5;
    return Math.sqrt(2 * Math.PI) * Math.pow(t, z + 0.5) * Math.exp(-t) * x;
  }
  function gammaCdf(nu, x) {                 /* P(X ≤ x) pour X de loi γ(ν), par la série de la fonction gamma incomplète */
    if (x <= 0) return 0;
    var s = 0, terme = 1 / nu, k = 0;
    while (k < 400) { s += terme; k++; terme *= x / (nu + k); if (terme < 1e-12 * s) break; }
    return Math.min(1, Math.exp(nu * Math.log(x) - x - Math.log(gammaFn(nu))) * s);
  }
  function graduer(r, pas, ys) {             /* petites graduations de l'axe des abscisses */
    var g = '', y0 = ys == null ? r.Y(0) : ys;
    for (var k = Math.ceil(r.xr[0] / pas) * pas; k <= r.xr[1] + 1e-9; k += pas) {
      if (Math.abs(k) < 1e-9) continue;
      g += '<line class="ax" x1="' + r.X(k).toFixed(1) + '" y1="' + (y0 - 5).toFixed(1) + '" x2="' + r.X(k).toFixed(1) + '" y2="' + (y0 + 5).toFixed(1) + '"/>';
      g += lbl(r.X(k), y0 + 22, nbC(k), { an: 'middle', cls: 'g sm', w: 60, h: 30 });
    }
    return g;
  }
  var REP = {
    unif: { f: function (x) { return x >= -1 && x <= 2 ? 1 / 3 : 0; }, F: function (x) { return x < -1 ? 0 : (x > 2 ? 1 : (x + 1) / 3); },
            xr: [-2.5, 3.5], fmax: 0.5, pas: 1, x0: 0.5, ftex: function (x) { return x >= -1 && x <= 2 ? 'f_X(x) = \\tfrac{1}{3}' : 'f_X(x) = 0'; },
            coins: [-1, 2], note: 'Loi uniforme sur \\([-1, 2]\\) : \\(F_X\\) monte en ligne droite sur le segment. Elle est continue partout, mais pas dérivable en \\(-1\\) et en \\(2\\), là où la densité saute : c\'est permis, en un nombre fini de points.' },
    exp:  { f: function (x) { return x < 0 ? 0 : Math.exp(-x); }, F: function (x) { return x < 0 ? 0 : 1 - Math.exp(-x); },
            xr: [-1.2, 5.5], fmax: 1.15, pas: 1, x0: 1, ftex: function (x) { return x < 0 ? 'f_X(x) = 0' : 'f_X(x) = e^{-x}'; },
            coins: [0], note: 'Loi exponentielle de paramètre 1 : \\(F_X(x) = 1 - e^{-x}\\) pour \\(x \\geq 0\\). Elle est nulle sur \\(]-\\infty, 0]\\) et tend vers \\(1\\) sans jamais l\'atteindre. Seul point anguleux : \\(0\\).' },
    norm: { f: function (x) { return Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI); }, F: Phi,
            xr: [-3.6, 3.6], fmax: 0.46, pas: 1, x0: 1, ftex: function () { return 'f_X(x) = \\tfrac{1}{\\sqrt{2\\pi}} e^{-x^2/2}'; },
            coins: [], note: 'Loi normale centrée réduite : la densité est continue sur \\(\\mathbb{R}\\), donc \\(\\Phi = F_X\\) est une primitive de \\(f_X\\), sans point anguleux. Elle vaut \\(\\frac{1}{2}\\) en \\(0\\), par symétrie.' },
    cau:  { f: function (x) { return 1 / (Math.PI * (1 + x * x)); }, F: function (x) { return Math.atan(x) / Math.PI + 0.5; },
            xr: [-7, 7], fmax: 0.36, pas: 2, x0: 1, ftex: function () { return 'f_X(x) = \\tfrac{1}{\\pi(1 + x^2)}'; },
            coins: [], note: 'La densité de l\'exemple du cours : \\(F_X(x) = \\frac{1}{\\pi}\\arctan x + \\frac{1}{2}\\). La courbe de \\(f_X\\) décroît lentement : il reste encore beaucoup d\'aire loin de \\(0\\).' }
  };
  function repartition(S) {
    var L = REP[S.l], x = S.x, Fx = L.F(x), fx = L.f(x);
    var r1 = repere([60, 20, 930, 220], L.xr, [-0.04 * L.fmax, L.fmax]);
    var r2 = repere([60, 300, 930, 500], L.xr, [-0.06, 1.12]);
    var g = '<defs>' + clip(r1) + clip(r2) + '</defs>';
    g += '<g clip-path="url(#' + r1.cx + ')">' + aires(r1, L.f, L.xr[0], x) + courbe(r1, L.f, [-Infinity, Infinity], 'cv', null) + trait(r1, x, 0, x, L.fmax, 'gd') + '</g>' + axes(r1);
    g += '<g clip-path="url(#' + r2.cx + ')">' + trait(r2, L.xr[0], 1, L.xr[1], 1, 'as') + courbe(r2, L.F, [-Infinity, Infinity], 'cv d2', null) + trait(r2, x, -0.06, x, Fx, 'gd');
    var coin = L.coins.some(function (c) { return Math.abs(x - c) < 0.04; });
    if (!coin) { var d = (L.xr[1] - L.xr[0]) * 0.08; g += trait(r2, x - d, Fx - fx * d, x + d, Fx + fx * d, 'sc'); }
    g += point(r2, x, Fx, 'pt') + '</g>' + axes(r2) + graduer(r2, L.pas);
    g += lbl(r1.x1 - 4, r1.y0 + 14, 'f_X', { an: 'end', cls: 'b', w: 80, h: 36 });
    g += lbl(r2.x1 - 4, r2.Y(1) + 22, 'F_X', { an: 'end', cls: 'tgt', w: 80, h: 36 });
    g += lbl(r2.X(0) - 10, r2.Y(1) - 16, '1', { an: 'end', cls: 'g sm', w: 30, h: 30 });
    return {
      svg: g, hauteur: 540,
      infos: [
        { lab: 'La densité en \\(x\\)', tex: L.ftex(x), cls: 'b' },
        { lab: 'L\'aire colorée', tex: 'F_X(x) = \\int_{-\\infty}^{x} f_X(t)\\,\\mathrm{d}t \\approx ' + nbT(Fx, 3), cls: 'tgt' },
        coin ? { lab: 'Point anguleux', tex: 'F_X \\text{ non dérivable en } ' + nbC(x), cls: 'o' }
             : { lab: 'La pente de \\(F_X\\) (en orange)', tex: "F_X'(x) = f_X(x) \\approx " + nbT(fx, 3), cls: 'o' }
      ],
      note: 'Fais glisser \\(x\\) : l\'aire sous la densité, à gauche de \\(x\\), est la hauteur du point sur la courbe de \\(F_X\\). ' + L.note
    };
  }


  /* ─── 42. loi discrète : diagramme en bâtons et fonction de répartition en escalier ─── */
  var ESC = {
    ber: { q: 'p', min: 0.1, max: 0.9, step: 0.05, v0: 0.3, xr: [-1.6, 2.6], x0: 0.5,
           loi: function (a) { return [[0, 1 - a], [1, a]]; },
           tex: function (a) { return 'X \\hookrightarrow \\mathscr{B}(' + nbT(a, 2) + ')'; },
           note: 'Deux valeurs, donc deux sauts : \\(1 - p\\) en \\(0\\), puis \\(p\\) en \\(1\\).' },
    de:  { xr: [-0.6, 7.6], x0: 3.5,
           loi: function () { var L = []; for (var k = 1; k <= 6; k++) L.push([k, 1 / 6]); return L; },
           tex: function () { return 'X \\hookrightarrow \\mathscr{U}([\\![1, 6]\\!])'; },
           note: 'Le dé équilibré : six marches de même hauteur \\(\\frac{1}{6}\\).' },
    bin: { q: 'p', min: 0.1, max: 0.9, step: 0.05, v0: 0.5, xr: [-0.8, 8.8], x0: 3.5,
           loi: function (a) { var L = []; for (var k = 0; k <= 8; k++) L.push([k, binom(8, k) * Math.pow(a, k) * Math.pow(1 - a, 8 - k)]); return L; },
           tex: function (a) { return 'X \\hookrightarrow \\mathscr{B}(8, ' + nbT(a, 2) + ')'; },
           note: 'Les marches les plus hautes sont autour de \\(np\\), là où la loi est la plus chargée.' },
    geo: { q: 'p', min: 0.1, max: 0.9, step: 0.05, v0: 0.3, xr: [-0.6, 12.6], x0: 3.5,
           loi: function (a) { var L = []; for (var k = 1; k <= 12; k++) L.push([k, Math.pow(1 - a, k - 1) * a]); return L; },
           tex: function (a) { return 'X \\hookrightarrow \\mathscr{G}(' + nbT(a, 2) + ')'; },
           note: 'Une infinité de marches de plus en plus petites : \\(F_X(n) = 1 - (1-p)^n\\) s\'approche de \\(1\\) sans jamais l\'atteindre (affiché jusqu\'à \\(12\\)).' }
  };
  var ESC_CHOIX = [['ber', '\\mathscr{B}(p)'], ['de', '\\mathscr{U}([\\![1, 6]\\!])'], ['bin', '\\mathscr{B}(8, p)'], ['geo', '\\mathscr{G}(p)']];
  function escalier(S) {
    var E = ESC[S.l], L = E.loi(S.a), x = S.x, pm = 0, F = 0, i;
    for (i = 0; i < L.length; i++) { pm = Math.max(pm, L[i][1]); if (L[i][0] <= x + 1e-6) F += L[i][1]; }
    var r1 = repere([60, 20, 930, 220], E.xr, [0, pm * 1.2]);
    var r2 = repere([60, 300, 930, 500], E.xr, [-0.06, 1.12]);
    var g = '<defs>' + clip(r2) + '</defs>', w = Math.min(26, (r1.X(1) - r1.X(0)) * 0.35);
    for (i = 0; i < L.length; i++) {
      var k = L[i][0], y = r1.Y(L[i][1]);
      g += '<rect class="bi-b' + (k <= x + 1e-6 ? '' : ' off') + '" x="' + (r1.X(k) - w / 2).toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + (r1.Y(0) - y).toFixed(1) + '"/>';
    }
    g += trait(r1, x, 0, x, pm * 1.2, 'gd') + axes(r1);
    g += '<g clip-path="url(#' + r2.cx + ')">' + trait(r2, E.xr[0], 1, E.xr[1], 1, 'as');
    var c = 0, bords = [E.xr[0]].concat(L.map(function (v) { return v[0]; })).concat([E.xr[1]]), hauts = [0];
    for (i = 0; i < L.length; i++) { c += L[i][1]; hauts.push(c); }
    for (i = 0; i < bords.length - 1; i++) g += trait(r2, bords[i], hauts[i], bords[i + 1], hauts[i], 'cv d2');
    for (i = 0; i < L.length; i++) {
      g += trait(r2, L[i][0], hauts[i], L[i][0], hauts[i + 1], 'as');
      g += '<circle class="pt-v" cx="' + r2.X(L[i][0]).toFixed(1) + '" cy="' + r2.Y(hauts[i]).toFixed(1) + '" r="6"/>';
      g += '<circle class="pt-t" cx="' + r2.X(L[i][0]).toFixed(1) + '" cy="' + r2.Y(hauts[i + 1]).toFixed(1) + '" r="6"/>';
    }
    g += trait(r2, x, -0.06, x, F, 'gd') + point(r2, x, F, 'pt') + '</g>' + axes(r2) + graduer(r2, 1);
    g += lbl(r1.x1 - 4, r1.y0 + 14, '\\mathbb{P}(X = k)', { an: 'end', cls: 'b sm', w: 200, h: 36 });
    g += lbl(r2.x1 - 4, r2.Y(1) + 22, 'F_X', { an: 'end', cls: 'tgt', w: 80, h: 36 });
    g += lbl(r2.X(0) - 10, r2.Y(1) - 16, '1', { an: 'end', cls: 'g sm', w: 30, h: 30 });
    var saut = null;
    for (i = 0; i < L.length; i++) if (Math.abs(x - L[i][0]) < 1e-6) saut = L[i];
    return {
      svg: g, hauteur: 540,
      infos: [
        { lab: 'La loi', tex: E.tex(S.a), cls: '' },
        { lab: 'Les bâtons à gauche de \\(x\\)', tex: 'F_X(' + nbC(x) + ') = \\sum_{k \\leq x} \\mathbb{P}(X = k) \\approx ' + nbT(F, 3), cls: 'tgt' },
        saut ? { lab: 'Saut en \\(' + saut[0] + '\\)', tex: '\\mathbb{P}(X = ' + saut[0] + ') \\approx ' + nbT(saut[1], 3), cls: 'o' }
             : { lab: 'Entre deux valeurs', tex: 'F_X \\text{ est constante}', cls: 'o' }
      ],
      note: 'Fais glisser \\(x\\) : \\(F_X(x)\\) additionne les bâtons placés à gauche de \\(x\\) (en couleur). La courbe est un escalier : elle saute de \\(\\mathbb{P}(X = k)\\) en chaque valeur \\(k\\) (point plein, continuité à droite) et reste plate entre deux valeurs. ' + E.note
    };
  }

  /* ─── 39. les lois à densité usuelles : allure, espérance et écart-type ─── */
  function simpson(f, a, b, n) { n = n || 400; var h = (b - a) / n, s = f(a) + f(b); for (var i = 1; i < n; i++) s += (i % 2 ? 4 : 2) * f(a + i * h); return s * h / 3; }
  var DEN = {
    unif: { q: 'b', min: 0.5, max: 4, step: 0.1, v0: 2, xr: [-0.6, 4.6], yr: 2.25, pas: 1,
            f: function (p) { return function (x) { return x >= 0 && x <= p ? 1 / p : 0; }; },
            E: function (p) { return p / 2; }, V: function (p) { return p * p / 12; },
            F: function (p) { return function (x) { return x < 0 ? 0 : (x > p ? 1 : x / p); }; },
            loi: function (p) { return '\\mathscr{U}([0, ' + nbC(p) + '])'; }, Etex: '\\tfrac{a + b}{2}', Vtex: '\\tfrac{(b - a)^2}{12}',
            note: 'Densité constante sur \\([a, b]\\) (ici \\(a = 0\\)), d\'autant plus basse que le segment est long, puisque l\'aire vaut \\(1\\). L\'espérance est le milieu du segment.' },
    exp:  { q: '\\alpha', min: 0.3, max: 3, step: 0.1, v0: 1, xr: [-0.6, 8.6], yr: 3.2, pas: 1,
            f: function (p) { return function (x) { return x < 0 ? 0 : p * Math.exp(-p * x); }; },
            E: function (p) { return 1 / p; }, V: function (p) { return 1 / (p * p); },
            F: function (p) { return function (x) { return x < 0 ? 0 : 1 - Math.exp(-p * x); }; },
            loi: function (p) { return '\\mathscr{E}(' + nbC(p) + ')'; }, Etex: '\\tfrac{1}{\\alpha}', Vtex: '\\tfrac{1}{\\alpha^2}',
            note: 'Grand \\(\\alpha\\) : densité haute près de \\(0\\), la variable prend surtout de petites valeurs. Petit \\(\\alpha\\) : densité basse et étalée. L\'espérance \\(\\frac{1}{\\alpha}\\) décroît quand \\(\\alpha\\) augmente.' },
    gam:  { q: '\\nu', min: 0.5, max: 6, step: 0.5, v0: 2, xr: [-0.6, 13], yr: 1.1, pas: 2,
            f: function (p) { var c = gammaFn(p); return function (x) { return x <= 0 ? 0 : Math.pow(x, p - 1) * Math.exp(-x) / c; }; },
            E: function (p) { return p; }, V: function (p) { return p; },
            F: function (p) { return function (x) { return gammaCdf(p, x); }; },
            loi: function (p) { return '\\gamma(' + nbC(p) + ')'; }, Etex: '\\nu', Vtex: '\\nu',
            note: 'Pour \\(\\nu = 1\\), c\'est la loi \\(\\mathscr{E}(1)\\). Pour \\(\\nu \\lt 1\\), la densité tend vers \\(+\\infty\\) en \\(0\\) ; pour \\(\\nu > 1\\), elle part de \\(0\\), monte puis redescend. Espérance et variance valent toutes deux \\(\\nu\\).' },
    norm: { q: '\\sigma', min: 0.3, max: 2.5, step: 0.1, v0: 1, xr: [-6, 8], yr: 1.4, pas: 2,
            f: function (p) { return function (x) { return Math.exp(-(x - 1) * (x - 1) / (2 * p * p)) / (p * Math.sqrt(2 * Math.PI)); }; },
            E: function () { return 1; }, V: function (p) { return p * p; },
            F: function (p) { return function (x) { return Phi((x - 1) / p); }; },
            loi: function (p) { return '\\mathscr{N}(1, ' + nbC(p) + '^2)'; }, Etex: '\\mu', Vtex: '\\sigma^2',
            note: 'Courbe en cloche, symétrique autour de \\(\\mu = 1\\). Petit \\(\\sigma\\) : cloche haute et étroite ; grand \\(\\sigma\\) : basse et large. La probabilité de la bande ne dépend pas de \\(\\mu\\) ni de \\(\\sigma\\) : environ \\(0{,}68\\).' }
  };
  var DEN_CHOIX = [['unif', '\\mathscr{U}([a, b])'], ['exp', '\\mathscr{E}(\\alpha)'], ['gam', '\\gamma(\\nu)'], ['norm', '\\mathscr{N}(\\mu, \\sigma^2)']];
  function vaut(v) { var r = +v.toFixed(2); return (Math.abs(v - r) > 1e-9 ? ' \\approx ' : ' = ') + nbC(r); }
  function densites(S) {
    var L = DEN[S.l], p = S.p, f = L.f(p), E = L.E(p), V = L.V(p), sg = Math.sqrt(V), F = L.F(p);
    var lo = Math.max(L.xr[0], E - sg), hi = Math.min(L.xr[1], E + sg), P = F(E + sg) - F(E - sg);
    var r = repere([60, 20, 930, 330], L.xr, [-0.04 * L.yr, L.yr]);
    var g = '<defs>' + clip(r) + '</defs><g clip-path="url(#' + r.cx + ')">' + aires(r, f, lo, hi);
    g += courbe(r, f, [-Infinity, Infinity], 'cv', null) + trait(r, E, 0, E, L.yr, 'bar') + '</g>' + axes(r) + graduer(r, L.pas);
    g += lbl(Math.min(r.X(E) + 8, r.x1 - 130), r.y0 + 16, '\\mathbb{E}(X)', { cls: 'o sm', w: 130, h: 40 });
    return {
      svg: g,
      infos: [
        { lab: 'La loi', tex: 'X \\hookrightarrow ' + L.loi(p), cls: 'b' },
        { lab: 'Espérance', tex: '\\mathbb{E}(X) = ' + L.Etex + vaut(E), cls: 'o' },
        { lab: 'Variance', tex: '\\mathbb{V}(X) = ' + L.Vtex + vaut(V), cls: '' },
        { lab: 'Aire de la bande', tex: '\\mathbb{P}(|X - \\mathbb{E}(X)| \\leq \\sigma) \\approx ' + nbT(P, 3), cls: 'tgt' }
      ],
      note: L.note + ' La bande colorée va de \\(\\mathbb{E}(X) - \\sigma(X)\\) à \\(\\mathbb{E}(X) + \\sigma(X)\\).'
    };
  }


  /* ─── fabrique ─── */

  /* ─── fonctions de deux variables : surfaces en perspective, lignes de niveau ───
     Une surface z = f(x, y) est découpée en mailles. On peint les colonnes de l'arrière vers l'avant et,
     dans une même colonne, de bas en haut : vue de dessus, c'est l'ordre exact, même avec un plan qui coupe la surface. */
  function vue3(o) {                         /* o : cx, cy, s (échelle), az (degrés), el (radians), xr, yr, zr, hz (demi-hauteur) */
    var a = o.az * PI / 180, ca = Math.cos(a), sa = Math.sin(a), e = o.el || 0.45, ce = Math.cos(e), se = Math.sin(e), hz = o.hz || 0.7;
    var N = function (v, r) { return (2 * v - r[0] - r[1]) / (r[1] - r[0]); };
    return {
      o: o, items: [],
      n: function (x, y, z) { return [N(x, o.xr), N(y, o.yr), N(z, o.zr) * hz]; },
      p: function (x, y, z) {
        var q = this.n(x, y, z), d = q[0] * ca + q[1] * sa;
        return [o.cx + o.s * (q[1] * ca - q[0] * sa), o.cy - o.s * (q[2] * ce - d * se)];
      },
      prof: function (x, y) { return N(x, o.xr) * ca + N(y, o.yr) * sa; }
    };
  }
  function pts3(V, L) { return L.map(function (q) { var p = V.p(q[0], q[1], q[2]); return p[0].toFixed(1) + ',' + p[1].toFixed(1); }).join(' '); }
  function sol3(V, tx, ty, tz) {             /* le quadrillage du plan (Oxy), en bas, et les noms des axes */
    var x = V.o.xr, y = V.o.yr, z0 = V.o.zr[0], g = '', i, u, L = function (a, b) { return '<polyline class="s-sol" points="' + pts3(V, [a, b]) + '"/>'; };
    for (i = 0; i <= 8; i++) {
      u = i / 8;
      g += L([x[0] + u * (x[1] - x[0]), y[0], z0], [x[0] + u * (x[1] - x[0]), y[1], z0]) + L([x[0], y[0] + u * (y[1] - y[0]), z0], [x[1], y[0] + u * (y[1] - y[0]), z0]);
    }
    /* côtés avant du sol : là où l'on écrit x et y */
    var ya = V.prof(0, y[0]) > V.prof(0, y[1]) ? 0 : 1, xa = V.prof(x[0], 0) > V.prof(x[1], 0) ? 0 : 1, k = 1.16;
    var cx = (x[0] + x[1]) / 2, cy = (y[0] + y[1]) / 2, px = V.p(cx, cy + (y[ya] - cy) * k, z0), py = V.p(cx + (x[xa] - cx) * k, cy, z0);
    g += lbl(px[0], px[1] + 8, tx || 'x', { an: 'middle', cls: 'g', w: 50 }) + lbl(py[0], py[1] + 8, ty || 'y', { an: 'middle', cls: 'g', w: 50 });
    /* axe vertical, au coin le plus à gauche de l'écran */
    var best = null;
    [[0, 0], [0, 1], [1, 0], [1, 1]].forEach(function (c) { var q = V.p(x[c[0]], y[c[1]], z0); if (!best || q[0] < best.q[0]) best = { q: q, c: c }; });
    var h = V.p(x[best.c[0]], y[best.c[1]], V.o.zr[1]);
    return g + '<line class="ax" x1="' + best.q[0].toFixed(1) + '" y1="' + best.q[1].toFixed(1) + '" x2="' + h[0].toFixed(1) + '" y2="' + h[1].toFixed(1) + '"/>' +
      lbl(h[0], h[1] - 18, tz || 'z', { an: 'middle', cls: 'g', w: 50 });
  }
  var MAIL = 22;
  function peindre(V, f, cls, n) {           /* ajoute les mailles de z = f(x, y) ; cls : 'surf' (ombrée) ou une classe de plan */
    n = n || MAIL;
    var x = V.o.xr, y = V.o.yr, dx = (x[1] - x[0]) / n, dy = (y[1] - y[0]) / n;
    for (var i = 0; i < n; i++) for (var j = 0; j < n; j++) {
      var x0 = x[0] + i * dx, y0 = y[0] + j * dy, x1 = x0 + dx, y1 = y0 + dy, z = [f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)];
      var m = (z[0] + z[1] + z[2] + z[3]) / 4;
      if (Math.min.apply(null, z) < V.o.zr[0] - 1e-9 || Math.max.apply(null, z) > V.o.zr[1] + 1e-9) continue;
      var st = '';
      if (cls === 'surf') {
        var A = V.n(x0, y0, z[0]), B = V.n(x1, y1, z[2]), C = V.n(x1, y0, z[1]), D = V.n(x0, y1, z[3]);
        var u = [B[0] - A[0], B[1] - A[1], B[2] - A[2]], v = [D[0] - C[0], D[1] - C[1], D[2] - C[2]];
        var w = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], nn = Math.sqrt(w[0] * w[0] + w[1] * w[1] + w[2] * w[2]);
        var lum = (0.45 * w[0] - 0.35 * w[1] + 0.82 * w[2]) / nn;
        st = ' style="fill:color-mix(in srgb, var(--vert) ' + Math.round(58 - 44 * Math.max(0, lum)) + '%, #fff)"';
      }
      V.items.push([V.prof(x0 + dx / 2, y0 + dy / 2), m, '<polygon class="' + cls + '"' + st + ' points="' + pts3(V, [[x0, y0, z[0]], [x1, y0, z[1]], [x1, y1, z[2]], [x0, y1, z[3]]]) + '"/>']);
    }
  }
  function poser(V, x, y, z, svg) {          /* un élément posé dans la colonne de mailles qui le contient, juste au-dessus de z */
    var n = MAIL, X = V.o.xr, Y = V.o.yr;
    var i = Math.max(0, Math.min(n - 1, Math.floor((x - X[0]) / (X[1] - X[0]) * n))), j = Math.max(0, Math.min(n - 1, Math.floor((y - Y[0]) / (Y[1] - Y[0]) * n)));
    V.items.push([V.prof(X[0] + (i + 0.5) * (X[1] - X[0]) / n, Y[0] + (j + 0.5) * (Y[1] - Y[0]) / n) + 0.1, z + 0.12 * (V.o.zr[1] - V.o.zr[0]), svg]);
  }
  function ligne3(V, L, cls) {               /* ligne brisée posée sur la surface */
    for (var i = 1; i < L.length; i++) {
      var a = L[i - 1], b = L[i];
      if (Math.min(a[2], b[2]) < V.o.zr[0] - 1e-9 || Math.max(a[2], b[2]) > V.o.zr[1] + 1e-9) continue;
      poser(V, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2, '<polyline class="' + cls + '" points="' + pts3(V, [a, b]) + '"/>');
    }
  }
  function rendre3(V) {
    var e = 1e-7;
    V.items.sort(function (a, b) { return Math.abs(a[0] - b[0]) > e ? a[0] - b[0] : a[1] - b[1]; });
    return V.items.map(function (q) { return q[2]; }).join('');
  }
  function pt3(V, x, y, z, cls) { var p = V.p(x, y, z); return '<circle class="' + (cls || 'pt') + '" cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="8"/>'; }
  var ISO = {};
  function iso(f, c, xr, yr, cle) {          /* ligne de niveau c : petits segments (méthode des carrés) */
    var k = cle && cle + '|' + c;
    if (k && ISO[k]) return ISO[k];
    var n = 70, R = [], dx = (xr[1] - xr[0]) / n, dy = (yr[1] - yr[0]) / n, G = [], i, j;
    for (i = 0; i <= n; i++) { G.push([]); for (j = 0; j <= n; j++) G[i].push(f(xr[0] + i * dx, yr[0] + j * dy) - c + 1e-9); }
    for (i = 0; i < n; i++) for (j = 0; j < n; j++) {
      var P = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]], S = [];
      for (var s = 0; s < 4; s++) {
        var a = P[s], b = P[(s + 1) % 4], va = G[a[0]][a[1]], vb = G[b[0]][b[1]];
        if ((va > 0) !== (vb > 0)) { var t = va / (va - vb); S.push([xr[0] + (a[0] + t * (b[0] - a[0])) * dx, yr[0] + (a[1] + t * (b[1] - a[1])) * dy]); }
      }
      for (s = 0; s + 1 < S.length; s += 2) R.push([S[s], S[s + 1]]);
    }
    if (k) ISO[k] = R;
    return R;
  }
  function isoP(r, R, cls) { return '<path class="' + cls + '" d="' + R.map(function (q) { return 'M' + r.X(q[0][0]).toFixed(1) + ',' + r.Y(q[0][1]).toFixed(1) + 'L' + r.X(q[1][0]).toFixed(1) + ',' + r.Y(q[1][1]).toFixed(1); }).join('') + '"/>'; }
  function cadre(r) { return '<rect class="nv-c" x="' + r.x0 + '" y="' + r.y0 + '" width="' + (r.x1 - r.x0) + '" height="' + (r.y1 - r.y0) + '"/>'; }
  function carteNiv(r, F) { return cadre(r) + F.niv.map(function (c) { return isoP(r, iso(F.f, c, F.xr, F.yr, F.cle), 'nv'); }).join(''); }
  function plus(v, tex) { return (v < 0 ? ' - ' : ' + ') + nbC(Math.abs(v)) + (tex || ''); }
  function coef(v, tex) {                    /* + a·tex, sans écrire 1 ni 0 */
    v = Math.round(v * 100) / 100;
    if (!v) return '';
    return (v < 0 ? ' - ' : ' + ') + (Math.abs(v) === 1 ? '' : nbC(Math.abs(v))) + tex;
  }
  function sansPlus(s) { s = s.replace(/^ \+ /, '').replace(/^ - /, '-'); return s || '0'; }
  var AZ = { k: 'az', t: 'range', tex: '\\text{angle de vue}', min: -180, max: 180, step: 1 };

  /* 26. ligne de niveau : couper la surface par le plan z = c, puis projeter */
  var NIV = {
    par: { cle: 'par', tex: 'x^2 + y^2', f: function (x, y) { return x * x + y * y; }, xr: [-2.4, 2.4], yr: [-2.4, 2.4], zr: [-1, 11.6], c: [-1, 9], c0: 3, niv: [0.5, 1, 2, 3, 4, 5, 6, 7, 8, 9],
           dit: function (c) { return c < 0 ? ['\\mathscr{L}(' + nbC(c) + ') = \\varnothing', '\\(x^2 + y^2\\) ne prend aucune valeur strictement négative : la ligne de niveau est vide.'] : c < 0.001 ? ['\\mathscr{L}(0) = \\{(0, 0)\\}', 'Le plan touche la surface en son point le plus bas : la ligne de niveau \\(0\\) est réduite à un point.'] : ['x^2 + y^2 = ' + nbC(c), 'Un cercle de centre \\((0, 0)\\) et de rayon \\(\\sqrt{c} \\approx ' + nbT(Math.sqrt(c), 2) + '\\). Plus les lignes sont serrées, plus la pente est forte.']; } },
    expo: { cle: 'expo', tex: 'y\\,e^x', f: function (x, y) { return y * Math.exp(x); }, xr: [-2, 1.2], yr: [-2, 2], zr: [-6.7, 6.7], c: [-4, 4], c0: 1, niv: [-4, -3, -2, -1, -0.5, 0, 0.5, 1, 2, 3, 4],
            dit: function (c) { return Math.abs(c) < 0.001 ? ['y = 0', 'La ligne de niveau \\(0\\) est l\'axe des abscisses, car \\(e^x\\) ne s\'annule jamais.'] : ['y = ' + (c === 1 ? '' : c === -1 ? '-' : nbC(c)) + 'e^{-x}', 'La ligne de niveau \\(c\\) est la courbe de la fonction \\(x \\mapsto c\\,e^{-x}\\).']; } },
    col: { cle: 'col', tex: 'x^2 - y^2', f: function (x, y) { return x * x - y * y; }, xr: [-2, 2], yr: [-2, 2], zr: [-4, 4], c: [-3, 3], c0: 1, niv: [-3, -2, -1, -0.4, 0, 0.4, 1, 2, 3],
           dit: function (c) { return Math.abs(c) < 0.001 ? ['x^2 = y^2', 'La ligne de niveau \\(0\\) est la réunion des deux droites \\(y = x\\) et \\(y = -x\\).'] : ['x^2 - y^2 = ' + nbC(c), 'Une réunion de deux courbes (une hyperbole) : une ligne de niveau peut être en plusieurs morceaux.']; } }
  };
  function niveau(S) {
    var F = NIV[S.f], c = S.c, R = iso(F.f, c, F.xr, F.yr);
    var V = vue3({ cx: 235, cy: 215, s: 145, az: S.az, xr: F.xr, yr: F.yr, zr: F.zr });
    var g = sol3(V) + '<g>' + R.map(function (q) { return '<polyline class="nv-s" points="' + pts3(V, [[q[0][0], q[0][1], F.zr[0]], [q[1][0], q[1][1], F.zr[0]]]) + '"/>'; }).join('') + '</g>';
    peindre(V, F.f, 'surf'); peindre(V, function () { return c; }, 'pl-c');
    R.forEach(function (q) { ligne3(V, [[q[0][0], q[0][1], c], [q[1][0], q[1][1], c]], 'nv-s'); });
    g += rendre3(V);
    var r = repere([540, 40, 920, 40 + 380 * (F.yr[1] - F.yr[0]) / (F.xr[1] - F.xr[0])], F.xr, F.yr);
    if (r.y1 > 420) r = repere([578, 40, 578 + 380 * (F.xr[1] - F.xr[0]) / (F.yr[1] - F.yr[0]), 420], F.xr, F.yr);
    g += carteNiv(r, F) + axes(r) + isoP(r, R, 'nv-s');
    if (S.f === 'par' && Math.abs(c) < 0.001) g += point(r, 0, 0);
    g += lbl(r.x1 - 6, r.Y(0) + 20, 'x', { an: 'end', cls: 'g', w: 40 }) + lbl(r.X(0) + 8, r.y0 + 16, 'y', { cls: 'g', w: 40 });
    var d = F.dit(c);
    return {
      svg: g,
      infos: [{ lab: 'La fonction', tex: 'f(x, y) = ' + F.tex, cls: '' }, { lab: 'La ligne de niveau \\(c = ' + nbC(c) + '\\)', tex: d[0], cls: 'o' }],
      note: d[1]
    };
  }

  /* 27. fonctions partielles et dérivées partielles : couper la surface par un plan vertical */
  function cloche(x, y) { return 3 * Math.exp(-(x * x + y * y) / 4); }
  function coupe3(S) {
    var x0 = S.x0, y0 = S.y0, un = S.v === 1, f0 = cloche(x0, y0), R = 3, zr = [0, 3.4];
    var g1 = un ? function (t) { return cloche(t, y0); } : function (t) { return cloche(x0, t); }, t0 = un ? x0 : y0, m = -t0 / 2 * f0;
    var V = vue3({ cx: 235, cy: 222, s: 145, az: S.az, xr: [-R, R], yr: [-R, R], zr: zr, hz: 0.6 }), g = sol3(V), i, t, L = [], n = 44;
    peindre(V, cloche, 'surf');
    var P = function (t, z) { return un ? [t, y0, z] : [x0, t, z]; };
    for (i = 0; i < MAIL; i++) {             /* le plan vertical, bande par bande */
      var a = -R + 2 * R * i / MAIL, b = a + 2 * R / MAIL, q = P((a + b) / 2, 0);
      poser(V, q[0], q[1], 3.4, '<polygon class="pl-v" points="' + pts3(V, [P(a, 0), P(b, 0), P(b, 3.4), P(a, 3.4)]) + '"/>');
    }
    for (i = 0; i <= n; i++) { t = -R + 2 * R * i / n; L.push(P(t, g1(t))); }
    for (i = 1; i < L.length; i++) poser(V, (L[i][0] + L[i - 1][0]) / 2, (L[i][1] + L[i - 1][1]) / 2, 3.6, '<polyline class="nv-s" points="' + pts3(V, [L[i - 1], L[i]]) + '"/>');
    g += rendre3(V);
    if (S.tg) { var h = 1.3; g += '<polyline class="tg" points="' + pts3(V, [P(t0 - h, f0 - h * m), P(t0 + h, f0 + h * m)]) + '"/>'; }
    var pm = V.p(x0, y0, 0);
    g += '<polyline class="gd" points="' + pts3(V, [[x0, y0, f0], [x0, y0, 0]]) + '"/>' + pt3(V, x0, y0, f0) + pt3(V, x0, y0, 0, 'pt fixe') + lbl(pm[0] + 12, pm[1] + 16, 'M_0', { w: 60, h: 40 });
    var r = repere([530, 50, 930, 380], [-R, R], [-0.5, 3.6]);
    g += '<defs>' + clip(r) + '</defs>' + axes(r) + '<g clip-path="url(#' + r.cx + ')">' + courbe(r, g1, [-R, R], 'cv o2') + (S.tg ? droite(r, t0, f0, m, 'tg') : '') + trait(r, t0, 0, t0, f0, 'gd') + point(r, t0, f0) + '</g>' +
      lbl(r.X(t0), r.Y(0) + 24, un ? 'x_0' : 'y_0', { an: 'middle', cls: 'o', w: 60 }) + lbl(r.x1, r.Y(0) + 24, un ? 'x' : 'y', { an: 'end', cls: 'g', w: 40 }) +
      lbl(r.x0, r.y0 - 18, un ? '\\text{courbe de } x \\mapsto f(x, y_0)' : '\\text{courbe de } y \\mapsto f(x_0, y)', { cls: 'o', w: 400 });
    var nom = un ? 'g_{y_0}(x) = f(x, ' + nbC(y0) + ')' : 'h_{x_0}(y) = f(' + nbC(x0) + ', y)';
    var inf = [{ lab: 'Le plan de coupe', tex: un ? 'y = ' + nbC(y0) : 'x = ' + nbC(x0), cls: '' }, { lab: 'La fonction partielle', tex: nom, cls: 'o' }];
    if (S.tg) inf.push({ lab: 'Pente de la tangente', tex: (un ? "\\partial_1 f(M_0) = g_{y_0}'(x_0)" : "\\partial_2 f(M_0) = h_{x_0}'(y_0)") + ' \\approx ' + nbT(m, 2), cls: 'tgt' });
    else inf.push({ lab: 'La hauteur au-dessus de \\(M_0\\)', tex: 'f(M_0) \\approx ' + nbT(f0, 2), cls: '' });
    return {
      svg: g, infos: inf,
      note: S.tg ? (Math.abs(m) < 0.02 ? 'Ici la tangente est horizontale : la dérivée partielle est nulle.' : un ? '\\(y_0\\) est bloqué, seul \\(x\\) varie : on dérive une fonction d\'une seule variable.' : '\\(x_0\\) est bloqué, seul \\(y\\) varie : on dérive une fonction d\'une seule variable.')
                 : 'Le plan vertical tranche la surface : la courbe orange obtenue est celle de la fonction partielle, dessinée à droite.'
    };
  }

  /* 28. gradient : orthogonal aux lignes de niveau, vers les plus grands niveaux */
  var GRA = {
    f: { cle: 'gf', nom: 'f', f: function (x, y) { return (x * x + y * y) / 4; }, d: function (x, y) { return [x / 2, y / 2]; }, niv: [0.25, 1, 2, 3, 4, 5, 6, 7, 8], tex: '\\left(\\tfrac{x_0}{2}, \\tfrac{y_0}{2}\\right)' },
    g: { cle: 'gg', nom: 'g', f: function (x, y) { return -(x * x + y * y) / 4; }, d: function (x, y) { return [-x / 2, -y / 2]; }, niv: [-0.25, -1, -2, -3, -4, -5, -6, -7, -8], tex: '\\left(-\\tfrac{x_0}{2}, -\\tfrac{y_0}{2}\\right)' },
    h: { cle: 'gh', nom: 'h', f: function (x, y) { return (x * x - y * y) / 4; }, d: function (x, y) { return [x / 2, -y / 2]; }, niv: [-5, -4, -3, -2, -1, -0.25, 0, 0.25, 1, 2, 3, 4, 5], tex: '\\left(\\tfrac{x_0}{2}, -\\tfrac{y_0}{2}\\right)' }
  };
  function gradient(S) {
    var F = GRA[S.f], x = S.x0, y = S.y0, D = F.d(x, y), c = F.f(x, y), nD = Math.sqrt(D[0] * D[0] + D[1] * D[1]), id = 'gr' + (++uid);
    var r = repere([20, 10, 620, 410], [-6, 6], [-4, 4]);
    F.xr = r.xr; F.yr = r.yr;
    var g = '<defs>' + marqueurs(id) + clip(r) + '</defs>' + carteNiv(r, F) + axes(r) + '<g clip-path="url(#' + r.cx + ')">' + isoP(r, iso(F.f, c, r.xr, r.yr), 'nv-g');
    if (nD > 0.05) {
      var u = [D[0] / nD, D[1] / nD], w = [-u[1], u[0]], k = 0.3;
      g += trait(r, x - 1.7 * w[0], y - 1.7 * w[1], x + 1.7 * w[0], y + 1.7 * w[1], 'gd');
      var q = [[x + k * u[0], y + k * u[1]], [x + k * (u[0] + w[0]), y + k * (u[1] + w[1])], [x + k * w[0], y + k * w[1]]];
      g += '<polyline class="ad" points="' + q.map(function (p) { return r.X(p[0]).toFixed(1) + ',' + r.Y(p[1]).toFixed(1); }).join(' ') + '"/>';
      g += fleche(r, x, y, x + D[0], y + D[1], 'vec-w', id + 'w');
    }
    g += point(r, x, y, 'pt fixe') + '</g>';
    if (nD > 0.05) g += lbl(r.X(x + D[0]) + (D[0] >= 0 ? 10 : -10), r.Y(y + D[1]) + (D[1] >= 0 ? -14 : 18), '\\nabla(' + F.nom + ')(M_0)', { an: D[0] >= 0 ? 'start' : 'end', cls: 'o sm', w: 160, h: 40 });
    g += lbl(r.X(x) + (D[0] >= 0 ? -12 : 12), r.Y(y) + (D[1] >= 0 ? 18 : -18), 'M_0', { an: D[0] >= 0 ? 'end' : 'start', cls: 'sm', w: 60, h: 40 });
    return {
      svg: g,
      infos: [
        { lab: 'Le gradient en \\(M_0 = (' + nbC(x) + ' ; ' + nbC(y) + ')\\)', tex: '\\nabla(' + F.nom + ')(M_0) = (' + nbC(D[0]) + ' \\,;\\, ' + nbC(D[1]) + ')', cls: 'o' },
        { lab: 'Le niveau de \\(M_0\\)', tex: F.nom + '(M_0) = ' + nbC(c), cls: 'b' }
      ],
      note: nD < 0.05 ? 'En \\((0, 0)\\), le gradient est nul : c\'est un point critique.'
        : S.f === 'g' ? 'Pour \\(g = -f\\), les lignes de niveau sont les mêmes cercles, mais le gradient change de sens : il pointe vers le centre, où \\(g\\) est la plus grande.'
        : 'Le gradient est orthogonal à la ligne de niveau de \\(M_0\\) (en couleur) et pointe vers les lignes de plus grand niveau.'
    };
  }

  /* 29. extremum local ou global : comparer f(M) et f(M0) dans le disque de rayon r */
  function bosses(x, y) { return 3 * Math.exp(-1.6 * ((x + 0.9) * (x + 0.9) + (y - 0.7) * (y - 0.7))) + 1.6 * Math.exp(-2.2 * ((x - 1) * (x - 1) + (y + 0.8) * (y + 0.8))); }
  var BO = (function () {                    /* sommet exact de la petite bosse, par montée de gradient */
    var x = 1, y = -0.8, e = 1e-4;
    for (var i = 0; i < 400; i++) { x += 0.1 * (bosses(x + e, y) - bosses(x - e, y)) / (2 * e); y += 0.1 * (bosses(x, y + e) - bosses(x, y - e)) / (2 * e); }
    return [x, y];
  })();
  var EXT = {
    max: { cle: 'emax', tex: '2 - x^2 - y^2', f: function (x, y) { return 2 - x * x - y * y; }, zr: [-6, 2.4], m: [0, 0], niv: [-5, -4, -3, -2, -1, 0, 1, 1.7], dit: ['\\text{maximum global}', 'Tous les points comparés sont plus bas que \\(M_0\\) (en bleu), quel que soit \\(r\\) : le maximum est global.'] },
    min: { cle: 'emin', tex: 'x^2 + y^2 - 2', f: function (x, y) { return x * x + y * y - 2; }, zr: [-2.4, 6], m: [0, 0], niv: [5, 4, 3, 2, 1, 0, -1, -1.7], dit: ['\\text{minimum global}', 'Tous les points comparés sont plus hauts que \\(M_0\\) (en orange), quel que soit \\(r\\) : le minimum est global.'] },
    col: { cle: 'ecol', tex: 'x^2 - y^2', f: function (x, y) { return x * x - y * y; }, zr: [-4, 4], m: [0, 0], niv: [-3, -2, -1, -0.3, 0, 0.3, 1, 2, 3], dit: ['\\text{ni maximum, ni minimum}', 'Même pour \\(r\\) très petit, il y a des points plus hauts (orange) et des points plus bas (bleus) que \\(M_0\\) : c\'est un point col (ou point selle).'] },
    loc: { cle: 'eloc', tex: '\\text{deux bosses}', f: bosses, zr: [-0.1, 3.3], m: BO, niv: [0.1, 0.4, 0.8, 1.2, 1.5, 2, 2.5, 2.9] }
  };
  function extremum(S) {
    var F = EXT[S.f], R = 2, f0 = F.f(F.m[0], F.m[1]), rr = S.r, haut = 0, bas = 0;
    F.xr = F.yr = [-R, R];
    var V = vue3({ cx: 235, cy: 215, s: 150, az: S.az, xr: F.xr, yr: F.yr, zr: F.zr }), g = sol3(V);
    peindre(V, F.f, 'surf');
    var L = [];
    for (var i = 0; i <= 60; i++) { var a = i * PI / 30, x = F.m[0] + rr * Math.cos(a), y = F.m[1] + rr * Math.sin(a); L.push(Math.abs(x) > R || Math.abs(y) > R ? null : [x, y, F.f(x, y)]); }
    for (i = 1; i < L.length; i++) if (L[i] && L[i - 1]) ligne3(V, [L[i - 1], L[i]], 'nv-s');
    var pm = V.p(F.m[0], F.m[1], f0);
    g += rendre3(V) + pt3(V, F.m[0], F.m[1], f0, 'pt fixe') + lbl(pm[0], pm[1] - 26, 'M_0', { an: 'middle', cls: '', w: 60, h: 40 });
    var r = repere([545, 35, 925, 415], F.xr, F.yr);
    g += '<defs>' + clip(r) + '</defs>' + carteNiv(r, F) + '<g clip-path="url(#' + r.cx + ')"><circle class="dsq" cx="' + r.X(F.m[0]).toFixed(1) + '" cy="' + r.Y(F.m[1]).toFixed(1) + '" r="' + (rr * (r.x1 - r.x0) / (2 * R)).toFixed(1) + '"/>';
    /* la maille de points s'adapte au rayon ; au-delà du dessin, on ne compare rien */
    var pas = rr / Math.max(4, Math.round(rr / 0.2)), N = Math.ceil(rr / pas);
    for (i = -N; i <= N; i++) for (var j = -N; j <= N; j++) {
      var dx = i * pas, dy = j * pas, X = F.m[0] + dx, Y = F.m[1] + dy;
      if ((!i && !j) || dx * dx + dy * dy >= rr * rr || Math.abs(X) > R || Math.abs(Y) > R) continue;
      var d = F.f(X, Y) - f0, c = Math.abs(d) < 1e-9 ? 'cp0' : d > 0 ? 'cph' : 'cpb';
      if (c === 'cph') haut++; if (c === 'cpb') bas++;
      g += '<circle class="' + c + '" cx="' + r.X(X).toFixed(1) + '" cy="' + r.Y(Y).toFixed(1) + '" r="' + Math.min(5, pas * 34).toFixed(1) + '"/>';
    }
    g += '</g>' + point(r, F.m[0], F.m[1], 'pt fixe');
    var D = F.dit || (haut ? ['\\text{maximum local, non global}', 'Le disque atteint maintenant la grande bosse, plus haute que \\(M_0\\) (points orange) : le maximum n\'est pas global. Diminue \\(r\\) pour les faire disparaître.'] : ['\\text{maximum local}', 'Dans ce disque, aucun point n\'est plus haut que \\(M_0\\) : \\(f\\) admet un maximum local en \\(M_0\\). Augmente \\(r\\) pour voir s\'il est global.']);
    return {
      svg: g,
      infos: [{ lab: 'La fonction', tex: F.dit ? 'f(x, y) = ' + F.tex : F.tex, cls: '' }, { lab: 'En \\(M_0\\), \\(f\\) présente', tex: D[0], cls: 'b' }],
      note: D[1]
    };
  }

  /* 30. plan tangent */
  var PLT = {
    par: { tex: '2x^2 + y^2', f: function (x, y) { return 2 * x * x + y * y; }, d: function (x, y) { return [4 * x, 2 * y]; }, zr: [-19, 12.1] },
    col: { tex: 'x^2 - y^2', f: function (x, y) { return x * x - y * y; }, d: function (x, y) { return [2 * x, -2 * y]; }, zr: [-15.5, 15.5] }
  };
  function plantangent(S) {
    var F = PLT[S.f], x0 = S.x0, y0 = S.y0, f0 = F.f(x0, y0), D = F.d(x0, y0);
    var V = vue3({ cx: 320, cy: 222, s: 170, az: S.az, el: 0.3, xr: [-2, 2], yr: [-2, 2], zr: F.zr, hz: 0.85 }), g = '';
    peindre(V, F.f, 'surf'); peindre(V, function (x, y) { return f0 + D[0] * (x - x0) + D[1] * (y - y0); }, 'pl-t');
    g += rendre3(V) + pt3(V, x0, y0, f0);
    var p = V.p(x0, y0, f0);
    g += lbl(p[0] + 12, p[1] - 20, 'A', { cls: '', w: 60, h: 40 });
    var nul = Math.abs(D[0]) < 1e-9 && Math.abs(D[1]) < 1e-9, k = f0 - D[0] * x0 - D[1] * y0;
    return {
      svg: g,
      infos: [
        { lab: 'Le point \\(M_0\\)', tex: 'M_0 = (' + nbC(x0) + ' \\,;\\, ' + nbC(y0) + ')', cls: '' },
        { lab: 'Le plan tangent', tex: 'z = ' + sansPlus(coef(D[0], 'x') + coef(D[1], 'y') + (Math.abs(k) > 0.004 ? plus(k) : '')), cls: 'o' }
      ],
      note: nul ? 'Le gradient est nul : \\(M_0\\) est un point critique, et le plan tangent est horizontal.'
        : S.f === 'par' ? 'Près du point \\(A = (x_0, y_0, f(x_0, y_0))\\), la surface et le plan se confondent presque. Fais tourner la figure pour voir le plan passer sous la surface.'
        : 'Près du point \\(A = (x_0, y_0, f(x_0, y_0))\\), la surface et le plan se confondent presque. Ici, le plan tangent traverse la surface.'
    };
  }

  /* 31. dérivée directionnelle : f(x, y) = (x² + 2y²) / 4 en M0 = (2, 1), de gradient (1, 1) */
  var DIRF = { cle: 'dir', f: function (x, y) { return (x * x + 2 * y * y) / 4; }, xr: [-1, 5], yr: [-2, 4], niv: [0.1, 0.5, 1, 1.5, 2.25, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12] };
  function direction(S) {
    var c = Math.cos(S.t), s = Math.sin(S.t), m = c + s, id = 'di' + (++uid), F = DIRF;
    if (Math.abs(m) < 1e-9) m = 0;
    var r = repere([30, 40, 400, 410], F.xr, F.yr), g = '<defs>' + marqueurs(id) + clip(r) + '</defs>' + carteNiv(r, F) + axes(r) + '<g clip-path="url(#' + r.cx + ')">' +
      isoP(r, iso(F.f, 1.5, F.xr, F.yr), 'nv-g') + trait(r, 2 - 9 * c, 1 - 9 * s, 2 + 9 * c, 1 + 9 * s, 'gd') + fleche(r, 2, 1, 3, 2, 'vec-w', id + 'w') + fleche(r, 2, 1, 2 + 1.4 * c, 1 + 1.4 * s, 'vec-u', id + 'u') + point(r, 2, 1, 'pt fixe') + '</g>';
    g += lbl(r.X(3) + 8, r.Y(2) - 14, '\\nabla(f)(M_0)', { cls: 'o sm', w: 150, h: 40 });
    if (Math.abs(S.t - PI / 4) > 0.35) g += lbl(r.X(2 + 1.3 * c + 0.42 * s), r.Y(1 + 1.3 * s - 0.42 * c), 'u', { an: 'middle', cls: 'sm', w: 40, h: 40 });
    var G = repere([500, 40, 930, 410], [-2, 2], [-0.8, 5]), gt = function (t) { return F.f(2 + t * c, 1 + t * s); };
    g += '<defs>' + clip(G) + '</defs>' + axes(G) + '<g clip-path="url(#' + G.cx + ')">' + courbe(G, gt, [-2, 2], 'cv') + droite(G, 0, 1.5, m, 'tg') + point(G, 0, 1.5, 'pt fixe') + '</g>' +
      lbl(G.x1, G.Y(0) + 24, 't', { an: 'end', cls: 'g', w: 40 }) + lbl(G.x0, G.y0 - 18, 't \\mapsto f(M_0 + tu)', { cls: 'b', w: 300 });
    var q = Math.round(S.t * 4 / PI), rem = Math.abs(S.t - q * PI / 4) < 1e-6;
    return {
      svg: g,
      infos: [
        { lab: 'Le vecteur \\(u = (\\cos \\theta, \\sin \\theta)\\)', tex: 'u ' + (rem && q % 2 === 0 ? '= ' : '\\approx ') + '(' + nbC(c) + ' \\,;\\, ' + nbC(s) + ')', cls: '' },
        { lab: 'La dérivée dans la direction \\(u\\)', tex: "f'_u(M_0) = \\cos \\theta + \\sin \\theta" + (rem && (q % 2 === 0 || m === 0) ? ' = ' : ' \\approx ') + nbC(m), cls: 'tgt' }
      ],
      note: rem && q === 1 ? '\\(u\\) a la direction et le sens du gradient : la pente est la plus forte possible, \\(\\|\\nabla(f)(M_0)\\| = \\sqrt{2}\\).'
        : rem && q === 5 ? '\\(u\\) est opposé au gradient : c\'est la plus forte descente, de pente \\(-\\sqrt{2}\\).'
        : m === 0 ? '\\(u\\) est orthogonal au gradient, donc tangent à la ligne de niveau de \\(M_0\\) : la pente est nulle.'
        : rem && (q === 0 || q === 8) ? '\\(u = (1, 0)\\) : on retrouve la dérivée partielle \\(\\partial_1 f(M_0) = 1\\).'
        : rem && q === 2 ? '\\(u = (0, 1)\\) : on retrouve la dérivée partielle \\(\\partial_2 f(M_0) = 1\\).'
        : 'Tourne \\(u\\) : dans quelle direction la pente (en couleur, à droite) est-elle la plus forte ? Et quand est-elle nulle ?'
    };
  }

  var CPV = { t: 'choix', k: 'v', q: 'Bloquer une variable', opts: [[1, 'y = y_0'], [2, 'x = x_0']] };
  var CPD = { t: 'choix', k: 'v', q: 'Choisis la dérivée partielle', opts: [[1, '\\partial_1 f'], [2, '\\partial_2 f']] };
  var CPX = { k: 'x0', t: 'range', tex: 'x_0', min: -2.4, max: 2.4, step: 0.1, aimant: [0] }, CPY = { k: 'y0', t: 'range', tex: 'y_0', min: -2.4, max: 2.4, step: 0.1, aimant: [0] };

  var TYPES = {
    niveau: {
      etat: function () { return { f: 'par', c: NIV.par.c0, az: -55 }; },
      ctl: function (S) {
        var F = NIV[S.f];
        return [{ t: 'choix', k: 'f', q: 'Choisis une fonction', opts: [['par', 'x^2 + y^2'], ['expo', 'y\\,e^x'], ['col', 'x^2 - y^2']], apres: function () { S.c = NIV[S.f].c0; return true; } },
                { k: 'c', t: 'range', tex: 'c', min: F.c[0], max: F.c[1], step: 0.1, aimant: [0] }, AZ];
      },
      norm: function (S) { S.c = Math.round(S.c * 100) / 100; },
      draw: niveau, hauteur: 440
    },
    coupe: {
      etat: function () { return { v: 1, x0: 0.8, y0: 1, az: -60, tg: false }; },
      ctl: function () { return [CPV, CPX, CPY, AZ]; },
      draw: coupe3, hauteur: 440
    },
    partielle: {
      etat: function () { return { v: 1, x0: 1, y0: 0.6, az: -60, tg: true }; },
      ctl: function () { return [CPD, CPX, CPY, AZ]; },
      draw: coupe3, hauteur: 440
    },
    gradient: {
      etat: function () { return { f: 'f', x0: 2, y0: 1.5 }; },
      ctl: function () {
        return [{ t: 'choix', k: 'f', q: 'Choisis une fonction', opts: [['f', 'f = \\tfrac{1}{4}(x^2 + y^2)'], ['g', 'g = -f'], ['h', 'h = \\tfrac{1}{4}(x^2 - y^2)']] },
                { k: 'x0', t: 'range', tex: 'x_0', min: -3.5, max: 3.5, step: 0.1, aimant: [0] }, { k: 'y0', t: 'range', tex: 'y_0', min: -2.5, max: 2.5, step: 0.1, aimant: [0] }];
      },
      draw: gradient, hauteur: 420, largeur: 640
    },
    extremum: {
      etat: function () { return { f: 'max', r: 0.8, az: -50 }; },
      ctl: function () {
        return [{ t: 'choix', k: 'f', q: 'Choisis une surface', opts: [['max', '\\text{sommet}'], ['min', '\\text{cuvette}'], ['col', '\\text{col}'], ['loc', '\\text{deux bosses}']] },
                { k: 'r', t: 'range', tex: 'r', min: 0.2, max: 3, step: 0.05 }, AZ];
      },
      draw: extremum, hauteur: 440
    },
    plantangent: {
      etat: function () { return { f: 'par', x0: 1, y0: 1, az: -60 }; },
      ctl: function () {
        return [{ t: 'choix', k: 'f', q: 'Choisis une fonction', opts: [['par', '2x^2 + y^2'], ['col', 'x^2 - y^2']] },
                { k: 'x0', t: 'range', tex: 'x_0', min: -1.2, max: 1.2, step: 0.1, aimant: [0] }, { k: 'y0', t: 'range', tex: 'y_0', min: -1.2, max: 1.2, step: 0.1, aimant: [0] }, AZ];
      },
      draw: plantangent, hauteur: 430, largeur: 640
    },
    direction: {
      etat: function () { return { t: 0 }; },
      ctl: function () { return [{ k: 't', t: 'range', tex: '\\theta', min: 0, max: 6.28, step: 0.01, aimant: [0, 1, 2, 3, 4, 5, 6, 7, 8].map(function (k) { return k * PI / 4; }) }]; },
      draw: direction, hauteur: 440
    },
    secante: {
      etat: function () { return { h: 1.6 }; },
      ctl: function () { return [{ k: 'h', t: 'range', tex: 'h', min: -1.4, max: 2.4, step: 0.01 }]; },
      draw: secante, hauteur: 340
    },
    reference: {
      etat: function () { return { f: 'exp', x: REF.exp.x0 }; },
      ctl: function (S) {
        var F = REF[S.f];
        return [{ t: 'choix', k: 'f', q: 'Choisis une fonction', opts: REF_CHOIX, apres: function () { S.x = REF[S.f].x0; return true; } },
                { k: 'x', t: 'range', tex: 'x', min: F.x[0], max: F.x[1], step: 0.01 }];
      },
      draw: reference, hauteur: 410
    },
    trigo: {
      etat: function () { return { t: PI / 3 }; },
      ctl: function () {
        return [{ t: 'choix', k: 't', q: 'Angles remarquables', opts: ANGLES },
                { k: 't', t: 'range', tex: '\\theta', min: 0, max: +(2 * PI).toFixed(2), step: 0.01, aimant: ANGLES.map(function (a) { return a[0]; }).concat([5 * PI / 6, 2 * PI / 3, 3 * PI / 4, 7 * PI / 6, 5 * PI / 4, 4 * PI / 3, 3 * PI / 2, 5 * PI / 3, 7 * PI / 4, 11 * PI / 6]) }];
      },
      draw: trigo, hauteur: 380
    },
    pascal: {
      etat: function () { return { n: 5, k: 2 }; },
      ctl: function () { return [{ k: 'n', t: 'range', tex: 'n', min: 1, max: PAS_N, step: 1 }, { k: 'k', t: 'range', tex: 'k', min: 0, max: PAS_N, step: 1 }]; },
      norm: function (S) { if (S.n < 1) S.n = 1; if (S.k > S.n) S.k = S.n; },
      clic: function (S, v) { var q = v.split(','); if (+q[0] >= 1) { S.n = +q[0]; S.k = +q[1]; } },
      draw: pascal, hauteur: 430, largeur: PAS_W
    },
    telescope: {
      etat: function () { return { n: 4 }; },
      ctl: function () { return [{ k: 'n', t: 'range', tex: 'n', min: 2, max: 6, step: 1 }]; },
      draw: telescope, hauteur: 400, largeur: 720
    },
    produit: {
      etat: function () { return { i: 0, j: 1 }; },
      ctl: function () { return []; },
      clic: function (S, v) { var q = v.split(','); S.i = +q[1]; S.j = +q[2]; },
      draw: produit, hauteur: 360, largeur: 720
    },
    transposee: {
      etat: function () { return { i: 0, j: 2 }; },
      ctl: function () { return []; },
      clic: function (S, v) { var q = v.split(','); if (q[0] === 'a') { S.i = +q[1]; S.j = +q[2]; } else { S.i = +q[2]; S.j = +q[1]; } },
      draw: transposee, hauteur: 300, largeur: 720
    },
    suites: {
      etat: function () { return { t: 'geo', q: 0.8 }; },
      ctl: function (S) {
        return [{ t: 'choix', k: 't', q: 'Choisis une suite', opts: [['geo', '\\text{géométrique}'], ['ag', '\\text{arithmético-géométrique}']], apres: function () { return true; } },
                { k: 'q', t: 'range', tex: S.t === 'geo' ? 'q' : 'a', min: -1.5, max: 1.5, step: 0.05, aimant: [-1, -0.5, 0, 0.5, 1] }];
      },
      draw: suites, hauteur: 330
    },
    toile: {
      etat: function () { return { f: 'racine', u0: 0 }; },
      ctl: function (S) {
        var F = TOILE[S.f];
        return [{ t: 'choix', k: 'f', q: 'Choisis la fonction', opts: TOILE_CHOIX, apres: function () { S.u0 = TOILE[S.f].u0; return true; } },
                { k: 'u0', t: 'range', tex: 'u_0', min: F.u[0], max: F.u[1], step: 0.01 }];
      },
      draw: toile, hauteur: 520
    },
    integrale: {
      etat: function () { return { f: 'sin', a: INTF.sin.a, b: INTF.sin.b }; },
      ctl: function (S) {
        var F = INTF[S.f];
        return [{ t: 'choix', k: 'f', q: 'Choisis une fonction', opts: INT_CHOIX, apres: function () { S.a = INTF[S.f].a; S.b = INTF[S.f].b; return true; } },
                { k: 'a', t: 'range', tex: 'a', min: F.xr[0] + 0.1, max: F.xr[1] - 0.1, step: 0.05 },
                { k: 'b', t: 'range', tex: 'b', min: F.xr[0] + 0.1, max: F.xr[1] - 0.1, step: 0.05 }];
      },
      draw: integrale, hauteur: 360
    },
    primitive: {
      etat: function () { return { f: 'cos', x: 1 }; },
      ctl: function (S) {
        var P = PRIM[S.f];
        return [{ t: 'choix', k: 'f', q: 'Choisis une fonction', opts: PRIM_CHOIX, apres: function () { S.x = PRIM[S.f].x0; return true; } },
                { k: 'x', t: 'range', tex: 'x', min: P.x[0], max: P.x[1], step: 0.02 }];
      },
      draw: primitive, hauteur: 350
    },
    gauss: {
      etat: function () { return { e: 0 }; },
      ctl: function () { return [{ t: 'choix', k: 'e', q: 'Étape', opts: [[0, '0 \\cdot \\text{départ}'], [1, '1 \\cdot \\text{éliminer } x'], [2, '2 \\cdot \\text{éliminer } y'], [3, '3 \\cdot \\text{remonter}']] }]; },
      draw: gauss, hauteur: 300
    },
    droites: {
      etat: function () { return { a: -1, b: 2 }; },
      ctl: function () { return [{ k: 'a', t: 'range', tex: 'a', min: -3, max: 5, step: 0.1, aimant: [2] }, { k: 'b', t: 'range', tex: 'b', min: -2, max: 8, step: 0.1, aimant: [4] }]; },
      draw: droites, hauteur: 440
    },
    venn: {
      etat: function () { return { e: 'inter' }; },
      ctl: function () { return [{ t: 'choix', k: 'e', q: 'Choisis un ensemble', opts: VENN_CHOIX }]; },
      draw: venn, hauteur: 360, largeur: 760
    },
    fleches: {
      etat: function () { var P = FL_PRESETS.inj; return { p: 'inj', nE: P.nE, nF: P.nF, f: P.f.slice() }; },
      ctl: function (S) {
        return [{ t: 'choix', k: 'p', q: 'Choisis une application', opts: [['inj', '\\text{injective}'], ['surj', '\\text{surjective}'], ['bij', '\\text{bijective}'], ['rien', '\\text{ni l\'une ni l\'autre}']],
                  apres: function () { var P = FL_PRESETS[S.p]; S.nE = P.nE; S.nF = P.nF; S.f = P.f.slice(); return false; } }];
      },
      clic: function (S, v) { var i = +v; S.f[i] = (S.f[i] + 1) % S.nF; S.p = ''; },
      draw: fleches, hauteur: 400, largeur: 900
    },
    arbre: {
      etat: function () { return { p: 0.02, se: 0.95, sp: 0.9 }; },
      ctl: function () {
        return [{ k: 'p', t: 'range', tex: '\\mathbb{P}(M)', min: 0.01, max: 0.5, step: 0.01 },
                { k: 'se', t: 'range', tex: '\\mathbb{P}_M(T)', min: 0.5, max: 0.99, step: 0.01 },
                { k: 'sp', t: 'range', tex: '\\mathbb{P}_{\\overline{M}}(\\overline{T})', min: 0.5, max: 0.99, step: 0.01 }];
      },
      draw: arbre, hauteur: 400
    },
    binomiale: {
      etat: function () { return { n: 10, p: 0.3 }; },
      ctl: function () { return [{ k: 'n', t: 'range', tex: 'n', min: 1, max: 20, step: 1 }, { k: 'p', t: 'range', tex: 'p', min: 0.05, max: 0.95, step: 0.05 }]; },
      draw: binomiale, hauteur: 320
    },
    racines: {
      etat: function () { return { a: -1, b: 2, m: 2, q: 1 }; },
      ctl: function () {
        return [{ t: 'choix', k: 'm', q: 'Multiplicité de \\(\\alpha\\)', opts: [[1, '1'], [2, '2'], [3, '3']] },
                { k: 'a', t: 'range', tex: '\\alpha', min: -2.5, max: 0, step: 0.1 },
                { k: 'b', t: 'range', tex: '\\beta', min: 0.5, max: 2.8, step: 0.1 }];
      },
      draw: racines, hauteur: 350
    },
    taylor: {
      etat: function () { return { al: 0.5, k: 1 }; },
      ctl: function () {
        return [{ t: 'choix', k: 'k', q: 'Ordre de la somme', opts: [[0, '0'], [1, '1'], [2, '2'], [3, '3']] },
                { k: 'al', t: 'range', tex: '\\alpha', min: -2, max: 2, step: 0.1 }];
      },
      draw: taylor, hauteur: 350
    },
    equivalent: {
      etat: function () { return { f: 'sin', x: 2 }; },
      ctl: function (S) {
        var F = EQV[S.f];
        return [{ t: 'choix', k: 'f', q: 'Choisis un équivalent', opts: EQV_CHOIX, apres: function () { S.x = EQV[S.f].x0; return true; } },
                { k: 'x', t: 'range', tex: 'x', min: F.x[0], max: F.x[1], step: F.en ? 1 : 0.01 }];
      },
      draw: equivalent, hauteur: 380
    },
    dl: {
      etat: function () { return { f: 'exp', n: 1, x: 1.5 }; },
      ctl: function (S) {
        var F = DLF[S.f];
        return [{ t: 'choix', k: 'f', q: 'Choisis une fonction', opts: DL_CHOIX, apres: function () { S.x = DLF[S.f].x0; return true; } },
                { t: 'choix', k: 'n', q: 'Ordre du DL', opts: [[1, '1'], [2, '2'], [3, '3'], [4, '4'], [5, '5']] },
                { k: 'x', t: 'range', tex: 'x', min: F.xr[0] + 0.05, max: F.xr[1] - 0.05, step: 0.05 }];
      },
      draw: dl, hauteur: 380
    },
    plan: {
      etat: function () { return { l: 1.5, m: 1, lie: false }; },
      ctl: function () {
        return [{ t: 'choix', k: 'lie', q: 'La famille', opts: [[false, '\\text{libre}'], [true, '\\text{liée}']] },
                { k: 'l', t: 'range', tex: '\\lambda', min: -2, max: 2, step: 0.1 },
                { k: 'm', t: 'range', tex: '\\mu', min: -2, max: 2, step: 0.1 }];
      },
      draw: plan, hauteur: 420, largeur: 640
    },
    accroissements: {
      etat: function () { return { a: -1.8, b: 1.2 }; },
      ctl: function () { return [{ k: 'a', t: 'range', tex: 'a', min: -2.4, max: 2.2, step: 0.05, aimant: [-1.732] }, { k: 'b', t: 'range', tex: 'b', min: -2.2, max: 2.4, step: 0.05, aimant: [1.732] }]; },
      draw: accroissements, hauteur: 360
    },
    riemann: {
      etat: function () { return { f: 'carre', c: 'S', n: 6 }; },
      ctl: function () {
        return [{ t: 'choix', k: 'f', q: 'Choisis une fonction', opts: [['carre', 'x^2'], ['exp', 'e^x'], ['rac', '\\sqrt{x}']] },
                { t: 'choix', k: 'c', q: 'Choisis la somme', opts: [['S', 'S_n \\text{ (gauche)}'], ['T', 'T_n \\text{ (droite)}']] },
                { k: 'n', t: 'range', tex: 'n', min: 1, max: 40, step: 1 }];
      },
      draw: riemann, hauteur: 360
    },
    cauchy: {
      etat: function () { return { m: 'cs', t: 1.0 }; },
      ctl: function () {
        return [{ t: 'choix', k: 'm', q: 'Choisis une inégalité', opts: [['cs', '\\text{Cauchy-Schwarz}'], ['tri', '\\text{triangulaire}'], ['par', '\\text{parallélogramme}']] },
                { k: 't', t: 'range', tex: '\\theta', min: 0, max: 6.28, step: 0.01, aimant: [0, Math.PI / 2, Math.PI, 3 * Math.PI / 2, 6.28] }];
      },
      draw: cauchy, hauteur: 420, largeur: 640
    },
    orthoprod: {
      etat: function () { return { p: 'usuel', t: 0.6 }; },
      ctl: function () {
        return [{ t: 'choix', k: 'p', q: 'Choisis le produit scalaire', opts: [['usuel', '\\text{usuel}'], ['phi', '\\varphi : a_1b_1 + 2a_2b_2']] },
                { k: 't', t: 'range', tex: '\\theta_u', min: 0, max: 3.14, step: 0.01 }];
      },
      draw: orthoprod, hauteur: 420, largeur: 640
    },
    gram: {
      etat: function () { return { e: 1, a: 1.35 }; },
      ctl: function () {
        return [{ t: 'choix', k: 'e', q: 'Choisis l\'étape', opts: [[1, '1.\\ w_1'], [2, '2.\\ v_2'], [3, '3.\\ w_2']] },
                { k: 'a', t: 'range', tex: '\\theta_{u_2}', min: 0, max: 6.28, step: 0.01 }];
      },
      draw: gram, hauteur: 420, largeur: 640
    },
    somme3: {
      etat: function () { return { m: 'trois', t: 0.9, c: -1 }; },
      ctl: function (S) {
        var c = [{ t: 'choix', k: 'm', q: 'Choisis les sous-espaces', opts: [['deux', 'F_1 + F_2'], ['trois', 'F_1 + F_2 + F_3']], apres: function () { return true; } },
                 { k: 't', t: 'range', tex: '\\theta_x', min: 0, max: 6.28, step: 0.01 }];
        if (S.m === 'trois') c.push({ k: 'c', t: 'range', tex: 'c', min: -3, max: 3, step: 0.05, aimant: [0] });
        return c;
      },
      draw: somme3, hauteur: 420, largeur: 640
    },
    propres: {
      etat: function () { return { m: 'sym', t: 0.3 }; },
      ctl: function (S) {
        return [{ t: 'choix', k: 'm', q: 'Choisis une matrice', opts: [['sym', '\\begin{pmatrix} 1 & 2 \\\\ 2 & 1 \\end{pmatrix}'], ['tri', '\\begin{pmatrix} 2 & 1 \\\\ 0 & 1 \\end{pmatrix}'], ['rot', '\\begin{pmatrix} 0 & -1 \\\\ 1 & 0 \\end{pmatrix}'], ['nil', '\\begin{pmatrix} 0 & 1 \\\\ 0 & 0 \\end{pmatrix}']], apres: function () { return true; } },
                { k: 't', t: 'range', tex: '\\theta_u', min: 0, max: 6.28, step: 0.01, aimant: angDirs(PROP[S.m]) }];
      },
      draw: propres, hauteur: 420, largeur: 640
    },
    diagbase: {
      etat: function () { return { b: 'can', t: 0.6 }; },
      ctl: function () {
        return [{ t: 'choix', k: 'b', q: 'Choisis la base', opts: [['can', '\\text{base canonique}'], ['prop', '\\text{base de vecteurs propres}']] },
                { k: 't', t: 'range', tex: 't', min: 0, max: 6.28, step: 0.01 }];
      },
      draw: diagbase, hauteur: 420, largeur: 640
    },
    couple: {
      etat: function () { return { m: 'max', i: 2, j: 1, k: 4 }; },
      ctl: function (S) {
        var c = [{ t: 'choix', k: 'm', q: 'Choisis le couple', opts: [['ind', 'Y = \\text{second lancer}'], ['max', 'Y = \\max'], ['somme', 'X + Y']], apres: function () { return true; } }];
        if (S.m === 'somme') c.push({ k: 'k', t: 'range', tex: 'k', min: 2, max: 6, step: 1 });
        else c.push({ k: 'i', t: 'range', tex: 'i', min: 1, max: 3, step: 1 }, { k: 'j', t: 'range', tex: 'j', min: 1, max: 3, step: 1 });
        return c;
      },
      draw: couple, hauteur: 330, largeur: 660
    },
    projecteur: {
      etat: function () { return { m: 'proj', t: 1.1, g: 120 }; },
      ctl: function () {
        return [{ t: 'choix', k: 'm', q: 'Choisis l\'application', opts: [['proj', '\\text{le projecteur } p'], ['sym', '\\text{la symétrie } s']] },
                { k: 't', t: 'range', tex: '\\theta_u', min: 0, max: 6.28, step: 0.01 },
                { k: 'g', t: 'range', tex: '\\theta_G \\text{ (degrés)}', min: 60, max: 170, step: 1 }];
      },
      draw: projecteur, hauteur: 420, largeur: 640
    },
    impropre: {
      etat: function () { return { f: 'inv2', x: 4 }; },
      ctl: function (S) {
        var F = IMP[S.f];
        return [{ t: 'choix', k: 'f', q: 'Choisis une fonction', opts: IMP_CHOIX, apres: function () { S.x = IMP[S.f].x0; return true; } },
                { k: 'x', t: 'range', tex: 'x', min: F.x[0], max: F.x[1], step: F.inf ? 0.5 : 0.005 }];
      },
      draw: impropre, hauteur: 360
    },
    lois: {
      etat: function () { return { l: 'geo', a: 0.3 }; },
      ctl: function (S) {
        var geo = S.l === 'geo';
        return [{ t: 'choix', k: 'l', q: 'Choisis une loi', opts: [['geo', '\\mathcal{G}(p)'], ['poi', '\\mathcal{P}(\\lambda)']], apres: function () { S.a = S.l === 'geo' ? 0.3 : 3; return true; } },
                geo ? { k: 'a', t: 'range', tex: 'p', min: 0.1, max: 0.9, step: 0.05 } : { k: 'a', t: 'range', tex: '\\lambda', min: 0.5, max: 10, step: 0.5 }];
      },
      draw: lois, hauteur: 370
    },
    serie: {
      etat: function () { return { f: 'geo', n: 6 }; },
      ctl: function () {
        return [{ t: 'choix', k: 'f', q: 'Choisis une série', opts: SER_CHOIX },
                { k: 'n', t: 'range', tex: 'n', min: 1, max: 40, step: 1 }];
      },
      norm: function (S) { if (S.n < SER[S.f].k0) S.n = SER[S.f].k0; },
      draw: serie, hauteur: 360
    },
    lineaire: {
      etat: function () { return { m: 'rg1', t: 1.2 }; },
      ctl: function (S) {
        return [{ t: 'choix', k: 'm', q: 'Choisis une application', opts: [['iso', '\\text{isomorphisme}'], ['rg1', '\\text{rang } 1'], ['proj', '\\text{projection}']], apres: function () { return true; } },
                { k: 't', t: 'range', tex: '\\theta', min: 0, max: 6.28, step: 0.01, aimant: LIN[S.m].aim }];
      },
      draw: lineaire, hauteur: 420, largeur: 640
    },
    coordonnees: {
      etat: function () { return { b: 'can' }; },
      ctl: function () { return [{ t: 'choix', k: 'b', q: 'Choisis une base', opts: [['can', '(\\vec{e}_1, \\vec{e}_2)'], ['b1', '(\\vec{u}, \\vec{v})'], ['b2', "(\\vec{u}', \\vec{v}')"]] }]; },
      draw: coordonnees, hauteur: 420, largeur: 640
    },
    repartition: {
      etat: function () { return { l: 'exp', x: REP.exp.x0 }; },
      ctl: function (S) {
        var L = REP[S.l];
        return [{ t: 'choix', k: 'l', q: 'Choisis une densité', opts: [['unif', '\\mathscr{U}([-1, 2])'], ['exp', '\\mathscr{E}(1)'], ['norm', '\\mathscr{N}(0, 1)'], ['cau', '\\tfrac{1}{\\pi(1 + x^2)}']], apres: function () { S.x = REP[S.l].x0; return true; } },
                { k: 'x', t: 'range', tex: 'x', min: L.xr[0] + 0.2, max: L.xr[1] - 0.2, step: 0.01, aimant: L.coins }];
      },
      draw: repartition, hauteur: 540
    },
    escalier: {
      etat: function () { return { l: 'de', a: 0.3, x: ESC.de.x0 }; },
      ctl: function (S) {
        var E = ESC[S.l], c = [{ t: 'choix', k: 'l', q: 'Choisis une loi', opts: ESC_CHOIX, apres: function () { S.a = ESC[S.l].v0 || 0.3; S.x = ESC[S.l].x0; return true; } }];
        if (E.q) c.push({ k: 'a', t: 'range', tex: E.q, min: E.min, max: E.max, step: E.step });
        c.push({ k: 'x', t: 'range', tex: 'x', min: E.xr[0] + 0.1, max: E.xr[1] - 0.1, step: 0.05 });
        return c;
      },
      draw: escalier, hauteur: 540
    },
    densites: {
      etat: function () { return { l: 'exp', p: 1 }; },
      ctl: function (S) {
        var L = DEN[S.l];
        return [{ t: 'choix', k: 'l', q: 'Choisis une loi', opts: DEN_CHOIX, apres: function () { S.p = DEN[S.l].v0; return true; } },
                { k: 'p', t: 'range', tex: L.q, min: L.min, max: L.max, step: L.step }];
      },
      draw: densites, hauteur: 360
    }
  };

  function monter(root) {
    var type = root.getAttribute('data-schema'), TT = TYPES[type];
    if (!TT) return;
    var S = TT.etat(), ins = {}, vals = {}, puces = [];
    root.innerHTML = '';
    root.classList.add('fig-i');
    var titre = root.getAttribute('data-titre');
    if (titre) root.appendChild(html('div', 'fig-titre', T(titre)));
    var zone = html('div', 'fig-svg'), infos = html('div', 'fig-info'), ctl = html('div', 'fig-ctl'), note = html('p', 'fig-note');
    root.appendChild(zone); root.appendChild(infos); root.appendChild(ctl); root.appendChild(note);

    function dessiner() {
      var d = TT.draw(S);
      zone.innerHTML = '<svg viewBox="0 0 ' + (TT.largeur || 960) + ' ' + (d.hauteur || TT.hauteur) + '" role="img" aria-label="Schéma interactif">' + d.svg + '</svg>';
      infos.innerHTML = d.infos.map(function (x) {
        return '<span class="fig-i1 ' + x.cls + '"><em>' + T(x.lab) + '</em><b>' + K(x.tex) + '</b></span>';
      }).join('');
      note.innerHTML = T(d.note || '');
    }
    function egal(a, b) { return typeof a === 'number' ? Math.abs(a - b) < 1e-9 : a === b; }
    function synchroniser() {
      Object.keys(ins).forEach(function (k) {
        ins[k].value = S[k];
        if (vals[k]) vals[k].innerHTML = K(ins[k].getAttribute('data-tex') + ' = ' + (+ins[k].step >= 1 ? String(S[k]) : nbT(+S[k], 2)));
      });
      puces.forEach(function (p) { p.bt.setAttribute('aria-pressed', egal(p.v, S[p.k]) ? 'true' : 'false'); });
    }
    function maj() {
      if (S.h != null && Math.abs(S.h) < 0.005) S.h = 0.01;     /* h ≠ 0 */
      if (TT.norm) TT.norm(S);
      synchroniser(); dessiner();
    }
    if (TT.clic) zone.addEventListener('click', function (e) {
      var c = e.target.closest ? e.target.closest('[data-clic]') : null;
      if (c) { TT.clic(S, c.getAttribute('data-clic')); maj(); }
    });
    function construire() {
      var defs = TT.ctl(S);
      ctl.innerHTML = ''; ins = {}; vals = {}; puces = [];
      defs.forEach(function (c) {
        if (c.t === 'choix') {
          var w = html('div', 'fig-c fig-choix', '<span class="fig-q">' + T(c.q) + '</span>');
          var g = html('div', 'fig-seg');
          c.opts.forEach(function (o) {
            var bt = html('button', 'fig-chip', K(o[1]));
            bt.type = 'button';
            bt.addEventListener('click', function () {
              S[c.k] = o[0];
              if (c.apres && c.apres()) construire();
              maj();
            });
            puces.push({ bt: bt, v: o[0], k: c.k });
            g.appendChild(bt);
          });
          w.appendChild(g); ctl.appendChild(w);
        } else {
          var w2 = html('label', 'fig-c fig-range', '<span class="fig-q">Fais glisser le curseur</span><b class="fig-v"></b>');
          var inp = document.createElement('input');
          inp.type = 'range'; inp.min = c.min; inp.max = c.max; inp.step = c.step; inp.value = S[c.k];
          inp.setAttribute('data-tex', c.tex);
          inp.setAttribute('aria-label', 'Curseur ' + c.tex);
          inp.addEventListener('input', function () {
            var v = +inp.value;
            (c.aimant || []).forEach(function (a) { if (Math.abs(v - a) < 0.035) v = a; });
            S[c.k] = v; maj();
          });
          w2.appendChild(inp); ctl.appendChild(w2);
          ins[c.k] = inp; vals[c.k] = w2.querySelector('.fig-v');
        }
      });
    }
    construire(); maj();
  }

  function init() {
    var n = 0;
    function lancer() { Array.prototype.forEach.call(document.querySelectorAll('.fig[data-schema]'), monter); }
    (function attendre() {                   /* KaTeX est chargé avec « defer » */
      if (window.katex || ++n > 100) lancer(); else setTimeout(attendre, 50);
    })();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
  window.MathSchema = { monter: monter, init: init };
})();
