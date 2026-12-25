/* Questionnaire de bienvenue (maquette E « Sur l'accueil, dans un coin » validée par le propriétaire, 25 décembre 2026,
   toile https://claude.ai/artifact/8EyfVw8FPPTonKxyA7JEvk) : cinq questions facultatives, posées une seule fois à chaque
   membre, anciens comptes compris. Chargé par auth.js (fin du fichier) sur les grandes pages d'accueil, ou depuis « Mon profil
   d'élève » du menu du compte. Réponses enregistrées à chaque question dans la table Supabase « questionnaire »
   (supabase/questionnaire.sql) ; totaux dans l'onglet Statistiques de admin.html (lecture-admin.js).
   « Réduire » : il reste le bouton « Personnaliser mon espace », et le questionnaire se rouvre seul 3 jours plus tard.
   Les langues règlent « Mes langues » (mes-langues.js) ; l'année place la bonne année en premier dans cours-ecg.html. */
(function () {
  'use strict';
  if (window.ECGQuestionnaire) return;
  var BASE = (document.currentScript && document.currentScript.src || '/').replace(/[^\/]*$/, '');
  var NB = '\u00a0', PAUSE = 3 * 86400000;
  var A = window.ECGAuth;

  var Q = [
    { t: 'Tu es en quelle année' + NB + '?', s: 'Les cours de ton année passeront en premier.', g: [{ k: 'annee', o: [
      ['1', '1re année'], ['2', '2e année'], ['cube', 'Cube'], ['lycee', 'Au lycée'], ['autre', 'Prof ou parent']] }] },
    { t: 'Quel est ton parcours' + NB + '?', s: 'Pour savoir quels cours ajouter en priorité.', g: [
      { k: 'maths', t: 'En maths', o: [['appro', 'Maths approfondies'], ['appli', 'Maths appliquées']] },
      { k: 'eco', t: 'Et à côté', o: [['hgg', 'HGG'], ['esh', 'ESH']] }] },
    { t: 'Quelles sont tes langues' + NB + '?', s: 'Ta LVA d’abord, puis ta LVB. Les autres disparaissent de tes révisions.', g: [{ k: 'langues', max: 2, o: [
      ['anglais', 'Anglais'], ['espagnol', 'Espagnol'], ['allemand', 'Allemand'], ['autre', 'Une autre langue']] }] },
    { t: 'Qu’est-ce que tu viens chercher' + NB + '?', s: 'Trois choix au plus.', g: [{ k: 'envies', max: 3, o: [
      ['cours', 'Des cours clairs'], ['actu', 'L’actualité expliquée'], ['langues', 'Progresser en langues'], ['flashcards', 'Des flashcards'], ['cg', 'La culture générale'], ['concours', 'Préparer les concours']] }] },
    { t: 'Comment as-tu connu le site' + NB + '?', s: 'Dernière question, pour nous aider à faire connaître ECG Prépa.', g: [{ k: 'source', o: [
      ['ami', 'Un ami de prépa'], ['prof', 'Un prof'], ['tiktok', 'TikTok'], ['instagram', 'Instagram'], ['google', 'Google'], ['ia', 'ChatGPT ou une autre IA'], ['autre', 'Autrement']] }] }
  ];

  var R = { annee: null, maths: null, eco: null, langues: [], envies: [], source: null, termine: false };
  var etape = 0, boite = null, pastille = null, langTouchees = false, erreur = '';

  function moi() { return (A && A.current && A.current()) || null; }
  function cle(n) { var u = moi(); return 'ecg-questionnaire' + n + ':' + (u ? u.id || u.email : ''); }
  function lire(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function ecrire(k, v) { try { if (v == null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { /* stockage indisponible */ } }
  function script(src) {
    return new Promise(function (ok, non) {
      var s = document.createElement('script'); s.src = BASE + src; s.onload = ok; s.onerror = non; document.head.appendChild(s);
    });
  }
  function mesLangues() { return window.ECGMesLangues ? Promise.resolve() : script('premiere_annee/langues/commun/mes-langues.js'); }

  /* ─── Compte ─── */
  function charger() {
    return A.client().then(function (c) { return c.from('questionnaire').select('annee,maths,eco,langues,envies,source,termine').maybeSingle(); })
      .then(function (r) {
        if (r.error) throw r.error;
        if (r.data) Object.keys(R).forEach(function (k) { R[k] = r.data[k] == null ? R[k] : r.data[k]; });
        return !!r.data;
      });
  }
  var file = Promise.resolve();
  function enregistrer() {
    var u = moi(), ligne = Object.assign({ utilisateur: u && u.id, maj: new Date().toISOString() }, JSON.parse(JSON.stringify(R)));
    file = file.catch(function () {}).then(function () { return A.client(); }).then(function (c) {
      return c.from('questionnaire').upsert(ligne, { onConflict: 'utilisateur' });
    }).then(function (r) { if (r.error) throw r.error; });
    return file;
  }
  function appliquer() {
    ecrire('ecg-annee', R.annee);
    trierAnnees();
    var l = R.langues.filter(function (x) { return x !== 'autre'; });
    if (langTouchees && l.length) mesLangues().then(function () { window.ECGMesLangues.ecrire(l); }).catch(function () {});
  }
  function trierAnnees() {
    var d = document.getElementById('deuxieme'), p = d && d.parentNode;
    if (p && p.classList.contains('annees')) d.style.order = /^(2|cube)$/.test(R.annee || '') ? '-1' : '';
  }

  /* ─── Affichage ─── */
  function styles() {
    if (document.getElementById('ecg-qz-css')) return;
    var s = document.createElement('style');
    s.id = 'ecg-qz-css';
    s.textContent = [
      '#ecg-qz,#ecg-qz *,#ecg-qz-p{box-sizing:border-box}',
      '#ecg-qz{position:fixed;right:28px;bottom:28px;z-index:99990;width:420px;max-width:calc(100vw - 20px);max-height:calc(100vh - 90px);overflow-y:auto;background:#17171a;border:1px solid #4a4840;border-radius:20px;padding:14px 24px 24px;box-shadow:0 18px 50px rgba(0,0,0,.6);color:#ecebe6;font:400 16px/1.5 "DM Sans",system-ui,sans-serif;text-align:left}',
      '#ecg-qz button,#ecg-qz-p{font-family:inherit;cursor:pointer;margin:0}',
      '#ecg-qz button:focus-visible,#ecg-qz-p:focus-visible{outline:2px solid #f0cf8a;outline-offset:3px}',
      '#ecg-qz .h{display:flex;justify-content:space-between;align-items:center;font-size:14px;color:#bdbbb3}',
      '#ecg-qz .li{border:0;background:none;min-height:44px;padding:0 6px;color:#bdbbb3;font-size:15px}#ecg-qz .li:hover{color:#fff}',
      '#ecg-qz .bars{display:flex;gap:6px}#ecg-qz .bars i{flex:1;height:4px;border-radius:2px;background:#34332f}#ecg-qz .bars i.on{background:#e2b866}',
      '#ecg-qz h2{font:600 25px/1.15 Fraunces,Georgia,serif;color:#fff;margin:18px 0 6px;outline:0;letter-spacing:0;text-transform:none}',
      '#ecg-qz p{margin:0 0 16px;font-size:14.5px;color:#bdbbb3}',
      '#ecg-qz .gt{font-size:15px;font-weight:600;margin:12px 0 8px}',
      '#ecg-qz .o{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}',
      '#ecg-qz .op{display:flex;align-items:center;gap:10px;min-height:48px;padding:8px 12px;border-radius:12px;border:1px solid #34332f;background:#0f0f11;color:#ecebe6;font-size:14.5px;line-height:1.25;text-align:left;transition:background .15s,border-color .15s}',
      '#ecg-qz .op:last-child:nth-child(odd){grid-column:1/-1}',
      '#ecg-qz .op:hover{border-color:#8b8a84}#ecg-qz .op[aria-pressed="true"]{border-color:#e2b866;background:#2a2417}',
      '#ecg-qz .op b{flex:none;min-width:24px;height:24px;padding:0 5px;border-radius:12px;border:1px solid #55534c;font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center;color:transparent}',
      '#ecg-qz .op[aria-pressed="true"] b{background:#e2b866;border-color:#e2b866;color:#16130b}',
      '#ecg-qz .a{display:flex;gap:10px;margin-top:18px;align-items:center}',
      '#ecg-qz .or,#ecg-qz-p{min-height:50px;padding:0 24px;border-radius:12px;border:1px solid #e2b866;background:#e2b866;color:#16130b;font-size:16px;font-weight:600}',
      '#ecg-qz .or:hover,#ecg-qz-p:hover{background:#f0cf8a;border-color:#f0cf8a}',
      '#ecg-qz .or.vi{background:none;border-color:#55534c;color:#ecebe6;font-weight:400}#ecg-qz .or.vi:hover{border-color:#ecebe6}',
      '#ecg-qz .er{color:#e8877c;margin:12px 0 0}',
      '#ecg-qz-p{position:fixed;right:28px;bottom:28px;z-index:99990;border-radius:26px;font:600 15px "DM Sans",system-ui,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.5)}',
      '@media(max-width:560px){#ecg-qz{right:10px;bottom:10px;width:calc(100vw - 20px);padding:10px 18px 18px}#ecg-qz-p{right:14px;bottom:14px}}',
      '@media(prefers-reduced-motion:no-preference){#ecg-qz.in{animation:ecg-qz .35s ease-out}@keyframes ecg-qz{from{opacity:0;transform:translateY(16px)}}}',
      '@media print{#ecg-qz,#ecg-qz-p{display:none}}'
    ].join('');
    document.head.appendChild(s);
  }
  function fermer() { if (boite) { boite.remove(); boite = null; } }
  function montrerPastille() {
    styles(); fermer();
    if (pastille) return;
    pastille = document.createElement('button');
    pastille.type = 'button'; pastille.id = 'ecg-qz-p'; pastille.textContent = 'Personnaliser mon espace';
    pastille.addEventListener('click', function () { ouvrir(true); });
    document.body.appendChild(pastille);
  }
  function ouvrir(focus) {
    styles();
    if (pastille) { pastille.remove(); pastille = null; }
    if (!boite) {
      boite = document.createElement('section');
      boite.id = 'ecg-qz'; boite.className = 'in'; boite.setAttribute('aria-label', 'Questionnaire de bienvenue');
      boite.addEventListener('click', clic);
      document.body.appendChild(boite);
    }
    dessiner(focus);
  }
  function repondu(q) { return q.g.some(function (g) { return g.max ? R[g.k].length : R[g.k]; }); }
  function dessiner(focus) {
    var h;
    if (etape >= Q.length) {
      h = '<h2 tabindex="-1">Merci' + (moi() && moi().prenom ? ' ' + esc(moi().prenom) : '') + '.</h2>' +
        '<p>C’est enregistré. Tu peux tout changer dans le menu de ton compte, à «' + NB + 'Mon profil d’élève' + NB + '».</p>' +
        '<div class="a" style="margin-top:0"><button type="button" class="or" data-a="fin">Continuer ma visite</button><button type="button" class="li" data-a="debut">Modifier</button></div>';
    } else {
      var q = Q[etape], r = repondu(q);
      h = '<div class="h"><span>Question ' + (etape + 1) + ' sur ' + Q.length + '</span><button type="button" class="li" data-a="reduire">' + (R.termine ? 'Fermer' : 'Réduire') + '</button></div>' +
        '<div class="bars" aria-hidden="true">' + Q.map(function (x, i) { return '<i' + (i <= etape ? ' class="on"' : '') + '></i>'; }).join('') + '</div>' +
        '<h2 tabindex="-1">' + q.t + '</h2><p>' + q.s + '</p>' +
        q.g.map(function (g) {
          return (g.t ? '<div class="gt">' + g.t + '</div>' : '') + '<div class="o" role="group" aria-label="' + (g.t || q.t) + '">' + g.o.map(function (o) {
            var i = g.max ? R[g.k].indexOf(o[0]) : -1, on = g.max ? i !== -1 : R[g.k] === o[0];
            return '<button type="button" class="op" data-g="' + g.k + '" data-v="' + o[0] + '" aria-pressed="' + on + '"><b aria-hidden="true">' +
              (g.k === 'langues' && on ? (i ? 'LVB' : 'LVA') : '✓') + '</b><span>' + o[1] + '</span></button>';
          }).join('') + '</div>';
        }).join('') +
        '<div class="a"><button type="button" class="or' + (r ? '' : ' vi') + '" data-a="suite">' + (r ? (etape === Q.length - 1 ? 'Terminer' : 'Continuer') : 'Passer cette question') + '</button>' +
        (etape ? '<button type="button" class="li" data-a="retour">Retour</button>' : '') + '</div>' +
        (erreur ? '<p class="er" role="alert">' + erreur + '</p>' : '');
    }
    boite.innerHTML = h;
    if (focus) { var t = boite.querySelector('h2'); if (t) t.focus({ preventScroll: true }); boite.scrollTop = 0; }
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  function clic(e) {
    var b = e.target.closest('button');
    if (!b) return;
    var a = b.getAttribute('data-a'), k = b.getAttribute('data-g');
    if (k) {
      var v = b.getAttribute('data-v'), g = Q[etape].g.filter(function (x) { return x.k === k; })[0];
      if (g.max) {
        var l = R[k].slice(), i = l.indexOf(v);
        if (i !== -1) l.splice(i, 1); else { if (l.length >= g.max) l.pop(); l.push(v); }
        R[k] = l;
      } else R[k] = R[k] === v ? null : v;
      if (k === 'langues') langTouchees = true;
      dessiner();
      var meme = boite.querySelector('[data-g="' + k + '"][data-v="' + v + '"]');
      if (meme) meme.focus({ preventScroll: true });
      return;
    }
    if (a === 'reduire') {
      if (R.termine) { enregistrer().then(appliquer, function () {}); return fermer(); }
      ecrire(cle('-pause'), String(Date.now()));
      return montrerPastille();
    }
    if (a === 'retour') { etape--; erreur = ''; return dessiner(true); }
    if (a === 'debut') { etape = 0; return dessiner(true); }
    if (a === 'fin') return fermer();
    if (a === 'suite') {
      erreur = '';
      if (etape < Q.length - 1) { enregistrer().catch(function () {}); etape++; return dessiner(true); }
      var avant = R.termine;
      R.termine = true; b.disabled = true;
      enregistrer().then(function () {
        ecrire(cle(''), 'fait'); ecrire(cle('-pause'), null);
        appliquer(); etape = Q.length; dessiner(true);
      }, function () {
        R.termine = avant;
        erreur = 'Tes réponses n’ont pas pu être enregistrées. Vérifie ta connexion, puis réessaie.'; dessiner();
      });
    }
  }

  window.ECGQuestionnaire = {
    /* Arrivée sur une page d'accueil : rien si c'est déjà fait. */
    proposer: function () {
      if (!moi() || lire(cle('')) === 'fait' || boite || pastille) return;
      charger().then(function () {
        if (R.termine) { ecrire(cle(''), 'fait'); ecrire('ecg-annee', R.annee); return trierAnnees(); }
        if (boite || pastille) return;
        reprendre();
        if (Date.now() - (+lire(cle('-pause')) || 0) < PAUSE) montrerPastille(); else ouvrir();
      }).catch(function () { /* hors ligne : on redemandera à la prochaine visite */ });
    },
    /* « Mon profil d'élève » du menu du compte */
    ouvrir: function () {
      if (!moi()) return;
      charger().catch(function () {}).then(function () { etape = 0; if (!R.termine) reprendre(); ouvrir(true); });
    }
  };
  /* Questionnaire commencé puis laissé : première question sans réponse. */
  function reprendre() {
    etape = 0;
    while (etape < Q.length - 1 && repondu(Q[etape])) etape++;
  }
})();
