'use strict';
/* « Entrer dans le tableau » : visite en plein écran d'une œuvre, détail par détail.
   Page de l'œuvre : <figure class="… entrable" data-tableau="<slug>"> avec le bouton .tb-entrer ; <slug>.html#tableau l'ouvre d'office.
   Images : images/tableau-<slug>-grand.webp (3840 px), -moyen (2400 px, téléphone), -petit (900 px, le temps du chargement).
   Une vue : x, y = centre du détail, w = part de la largeur du tableau à montrer (sans w : tout le tableau), rond = détail à entourer. */
{
const TABLEAUX = {
  'radeau-de-la-meduse': {
    l: 3840, h: 2621, nom: 'Le Radeau de la Méduse, de Théodore Géricault', phone: .6,
    vues: [
      { t: 'Il y a un bateau dans ce tableau.', p: 'Tu le vois ? Géricault l’a mis là exprès, presque invisible. Entre dans la toile pour le trouver.' },
      { x: .655, y: .82, w: .34, t: 'On entre par les morts.', p: 'Les corps glissent dans l’eau. Pour peindre leur peau, Géricault a dessiné des cadavres à l’hôpital Beaujon. Le radeau est d’abord un tombeau.' },
      { x: .335, y: .66, w: .27, t: 'Un vieil homme tient un jeune mort.', p: 'Il regarde dans le vide et tourne le dos à l’horizon. Derrière lui les autres espèrent, lui n’attend plus rien.' },
      { x: .16, y: .4, w: .33, t: 'Une vague énorme arrive.', p: 'Le vent gonfle la voile et tire le radeau du mauvais côté, loin des secours. La mer n’est pas cruelle : elle est indifférente.' },
      { x: .545, y: .345, w: .22, t: 'Eux, ils ont survécu pour de vrai.', p: 'Au pied du mât, Géricault a fait poser deux rescapés, Savigny et Corréard. Ce sont eux qui ont raconté le scandale à la France.' },
      { x: .715, y: .2, w: .24, t: 'Le plus haut, c’est lui.', p: 'Un homme noir, de dos, porté par les autres, agite un linge. En 1819, la société le met tout en bas. Géricault le met au sommet.' },
      { x: .822, y: .398, w: .13, t: 'Et voilà le bateau.', p: 'Cette petite tache sur l’horizon, c’est l’Argus. Les a-t-il vus ? Dans le tableau, personne ne le sait encore.', rond: [.8142, .3965] },
      { t: 'Maintenant, regarde-le en entier.', p: '147 personnes abandonnées sur un radeau, treize jours de dérive, quinze survivants. Et tout le tableau tient dans un point sur l’horizon.', copie: 'rester humain, c’est encore faire signe, même sans savoir si quelqu’un regarde.' },
    ],
  },
  guernica: {
    l: 3840, h: 1750, nom: 'Guernica, de Pablo Picasso (copie en céramique de la ville de Gernika)', phone: .5,
    vues: [
      { t: 'Il y a une fleur dans ce tableau.', p: 'Le 26 avril 1937, un jour de marché, des avions allemands et italiens bombardent la ville de Guernica. Picasso peint l’horreur, et y cache une fleur. Entre la chercher.' },
      { x: .105, y: .56, w: .25, t: 'Une mère hurle.', p: 'Son enfant est mort dans ses bras. Regarde sa langue : Picasso l’a peinte pointue, comme un couteau. On entend presque le cri.' },
      { x: .15, y: .21, w: .23, t: 'Lui, il ne bouge pas.', p: 'Le taureau : la brutalité ? l’Espagne ? le fascisme ? On a demandé à Picasso. Sa réponse : « Ce taureau est un taureau. »' },
      { x: .37, y: .1, w: .26, t: 'Un soleil, un œil ou une bombe ?', p: 'C’est une ampoule électrique. Elle éclaire tout, froidement, et peut rappeler les bombes incendiaires tombées du ciel.' },
      { x: .385, y: .36, w: .3, t: 'Au centre, un cheval agonise.', p: 'Une lance le traverse. Son corps est couvert de petits traits, comme les lignes d’un journal : c’est par la presse que Picasso a appris le massacre.' },
      { x: .6, y: .27, w: .33, t: 'Elle, elle apporte la lumière.', p: 'Une femme se penche à la fenêtre et tend une lampe. Elle ne peut sauver personne, mais elle voit. C’est le témoin, et c’est aussi le peintre.' },
      { x: .895, y: .38, w: .24, t: 'À droite, quelqu’un brûle.', p: 'Les bras au ciel, prisonnier des flammes. Cherche les coupables : il n’y a ni avion, ni pilote, ni drapeau. Picasso te laisse avec les victimes.' },
      { x: .16, y: .86, w: .32, t: 'Le seul soldat est en morceaux.', p: 'Une tête d’un côté, un bras de l’autre. Ici, il n’y a pas de héros. Suis son autre bras : au bout, sa main serre encore une épée brisée.' },
      { x: .54, y: .85, w: .17, t: 'Et voilà la fleur.', p: 'Elle pousse juste au-dessus de l’épée cassée. Presque effacée, mais debout. Au milieu des ruines, quelque chose peut encore renaître.', rond: [.5315, .805] },
      { t: 'Maintenant, regarde-le en entier.', p: 'En 2003, à l’ONU, on a caché sa copie en tapisserie sous un voile bleu avant de défendre la guerre en Irak. Ce tableau faisait encore peur.', copie: 'quand la guerre tombe du ciel, il n’y a plus de champ de bataille, seulement des victimes.', credit: 'Copie en céramique à Gernika. Photo : <a href="https://commons.wikimedia.org/wiki/File:Mural_del_%22Guernica%22_de_Picasso.jpg" target="_blank" rel="noopener">Jules Verne Times Two / julesvernex2.com</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.fr" target="_blank" rel="noopener">CC BY-SA 4.0</a>, passée en noir et blanc' },
    ],
  },
};
const fig = document.querySelector('.entrable[data-tableau]'), T = fig && TABLEAUX[fig.dataset.tableau];
if (T) {
  const slug = fig.dataset.tableau, V = T.vues, calme = matchMedia('(prefers-reduced-motion:reduce)').matches, petit = 'images/tableau-' + slug + '-petit.webp';
  const grand = 'images/tableau-' + slug + (Math.min(screen.width, screen.height) < 700 ? '-moyen' : '-grand') + '.webp';
  let d = null, n = 0, att = 0, attFin = 0, attRond = 0, img, rond, txt, av, ap, pts, tire = null, avantCible = null; const precharge = new Image();
  const insec = (h) => h.replace(/ ([:;!?»])/g, '\u00a0$1').replace(/« /g, '«\u00a0');
  const charge = () => { if (!precharge.src) precharge.src = grand; };
  function construit() {
    d = document.createElement('div'); d.className = 'tb'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); d.setAttribute('aria-label', 'Dans le tableau : ' + T.nom);
    d.innerHTML = '<img class="tb-img" alt="" draggable="false"><div class="tb-ombre"></div><div class="tb-rond"></div><div class="tb-txt" aria-live="polite"></div><div class="tb-bas"><button type="button" class="tb-av">Précédent</button><button type="button" class="tb-ap"></button><div class="tb-pts" aria-hidden="true">' + V.map(() => '<i></i>').join('') + '</div></div><button type="button" class="tb-fermer">Fermer</button>';
    const q = (s) => d.querySelector(s); img = q('.tb-img'); rond = q('.tb-rond'); txt = q('.tb-txt'); av = q('.tb-av'); ap = q('.tb-ap'); pts = [...d.querySelectorAll('.tb-pts i')];
    img.alt = T.nom; img.style.width = T.l + 'px'; img.style.height = T.h + 'px'; img.src = petit;
    charge(); precharge.decode().then(() => { img.src = grand; }).catch(() => {});
    ap.onclick = () => { if (n === V.length - 1) ferme(); else va(n + 1); }; av.onclick = () => va(n - 1); q('.tb-fermer').onclick = ferme;
    // Toucher l'image avance, glisser le doigt change de vue
    d.addEventListener('pointerdown', (e) => { tire = e.target.closest('button,a') ? null : [e.clientX, e.clientY]; });
    d.addEventListener('pointerup', (e) => { if (!tire) return; const dx = e.clientX - tire[0], dy = e.clientY - tire[1]; tire = null; if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy)) va(n + (dx < 0 ? 1 : -1)); else if (Math.hypot(dx, dy) < 12) va(n + 1); });
  }
  function place() {
    const W = d.clientWidth, H = d.clientHeight, v = V[n], large = W > 860, L = T.l, h = T.h; let s, x, y;
    if (v.w) { s = Math.max(W / (v.w * L) * (large ? .62 : .96), H * .56 / h); x = W * (large ? .6 : .5) - v.x * L * s; y = H * (large ? .4 : .32) - v.y * h * s; }
    else if (n) { const bas = txt.offsetHeight + (large ? 120 : 104); s = Math.min(W / L, (H - bas - (large ? 0 : 74)) / h); x = (W - L * s) / 2; y = large ? (H - bas - h * s) / 2 : 74 + (H - bas - 74 - h * s) / 2; }
    else { s = large ? Math.max(W / L, H / h) : H * .66 / h; x = large ? (W - L * s) / 2 : W * .5 - T.phone * L * s; y = large ? (H - h * s) * .4 : 0; }
    if (L * s >= W) x = Math.min(0, Math.max(W - L * s, x)); if (v.w || !n) y = Math.min(0, y); // sous le bas de la toile, le noir où se pose le texte
    img.style.transform = `translate(${x}px,${y}px) scale(${s})`;
    clearTimeout(attRond); rond.style.opacity = 0;
    if (v.rond) { rond.style.transform = `translate(${x + v.rond[0] * L * s}px,${y + v.rond[1] * h * s}px)`; attRond = setTimeout(() => { rond.style.opacity = 1; }, calme ? 0 : 2900); }
  }
  function va(k, tout) {
    k = Math.max(0, Math.min(V.length - 1, k)); if (k === n && !tout) return; n = k; place();
    const v = V[n], ecrit = () => { txt.innerHTML = insec('<h2>' + v.t + '</h2><p>' + v.p + '</p>' + (v.copie ? '<p class="tb-copie"><b>Pour ta copie :</b> ' + v.copie + '</p>' : '') + (v.credit ? '<p class="tb-credit">' + v.credit + '</p>' : '')); txt.classList.toggle('tb-fin', !!v.copie); if (v.copie) place(); txt.style.opacity = 1; };
    clearTimeout(att); clearTimeout(attFin); if (tout || calme) ecrit(); else { txt.style.opacity = 0; if (v.copie) attFin = setTimeout(() => { if (n === k) ecrit(); }, 420); else att = setTimeout(ecrit, 1300); }
    ap.textContent = !n ? 'Entrer' : n === V.length - 1 ? 'Lire la fiche' : 'Continuer'; av.hidden = !n; pts.forEach((b, i) => { b.className = i === n ? 'ici' : ''; });
  }
  function touche(e) {
    if (e.key === 'Escape') ferme(); else if (e.key === 'ArrowRight') va(n + 1); else if (e.key === 'ArrowLeft') va(n - 1);
    else if (e.key === 'Tab') { const b = [...d.querySelectorAll('button:not([hidden]),a')], i = b.indexOf(document.activeElement); e.preventDefault(); b[(i + (e.shiftKey ? -1 : 1) + b.length) % b.length].focus(); }
  }
  const taille = () => { img.style.transition = 'none'; place(); void img.offsetWidth; img.style.transition = ''; };
  function montre() {
    if (d && d.isConnected) return; if (!d) construit(); avantCible = document.activeElement; document.body.append(d); document.documentElement.style.overflow = 'hidden';
    img.style.transition = 'none'; va(0, true); void img.offsetWidth; img.style.transition = ''; d.classList.add('la'); ap.focus({ preventScroll: true }); addEventListener('keydown', touche); addEventListener('resize', taille);
  }
  function cache() {
    if (!d || !d.isConnected) return; removeEventListener('keydown', touche); removeEventListener('resize', taille); clearTimeout(att); clearTimeout(attRond); d.classList.remove('la'); document.documentElement.style.overflow = '';
    setTimeout(() => { if (!d.classList.contains('la')) d.remove(); }, calme ? 0 : 450); if (avantCible && avantCible.focus) avantCible.focus({ preventScroll: true });
  }
  // Le bouton « Retour » du téléphone ferme le tableau au lieu de quitter la page
  function ouvre() { history.pushState({ tableau: 1 }, '', '#tableau'); montre(); }
  function ferme() { if (history.state && history.state.tableau) history.back(); else { history.replaceState(null, '', location.pathname + location.search); cache(); } }
  addEventListener('popstate', () => { if (location.hash === '#tableau') montre(); else cache(); });
  fig.addEventListener('click', ouvre); fig.addEventListener('pointerenter', charge);
  if (location.hash === '#tableau') montre();
}
}
