/* Le petit bouton « Défi du jour » à gauche de l'étoile, de la loupe et du compte (option C validée par le propriétaire le
   26 décembre 2026). Chargé par auth.js pour les membres, sur toutes les pages. Cinq carrés vides avant de jouer ; après,
   les carrés réussis prennent leur couleur et la note s'affiche. Sans défi du jour dans la base : aucun bouton.
   L'état est gardé dans le navigateur (ecg-defi:<e-mail>) et relu au plus toutes les 10 minutes. */
(function () {
  'use strict';
  if (window.ECGDefiBouton) return; window.ECGDefiBouton = true;
  var A = window.ECGAuth, BASE = (document.currentScript && document.currentScript.src || '/defi/bouton.js').replace(/defi\/bouton\.js.*$/, '');
  var FONCE = { 'L’Humanité': '#8fc47a', 'HGG': '#d9a441', 'ESH': '#58b7a8', 'Maths': '#6f9fe0', 'Philosophie': '#b99ae0', 'Anglais': '#e8877a', 'Espagnol': '#ef9a5a', 'Allemand': '#e6c84f' };
  var CLAIR = { 'L’Humanité': '#3f7d2c', 'HGG': '#a87412', 'ESH': '#1c7a6c', 'Maths': '#2f62ab', 'Philosophie': '#7a53b0', 'Anglais': '#c04a3b', 'Espagnol': '#b0561a', 'Allemand': '#8a6d00' };
  var u = A && A.current && A.current(); if (!u) return;
  var CLE = 'ecg-defi:' + (u.email || ''), DELAI = 10 * 60000;

  function jour() { try { return new Date().toLocaleDateString('sv-SE', { timeZone: 'Europe/Paris' }); } catch (e) { return new Date().toISOString().slice(0, 10); } }
  function lire() { try { return JSON.parse(localStorage.getItem(CLE) || 'null'); } catch (e) { return null; } }
  function garder(e) { try { localStorage.setItem(CLE, JSON.stringify({ t: Date.now(), e: e })); } catch (x) { /* stockage indisponible */ } }
  function clair(n) {   // barre claire (L'Humanité) ou sombre ?
    for (; n; n = n.parentElement) {
      var c = (getComputedStyle(n).backgroundColor.match(/[\d.]+/g) || []).map(Number);
      if (c.length >= 3 && (c.length < 4 || c[3] > .5)) return c[0] * .3 + c[1] * .59 + c[2] * .11 > 150;
    }
    return false;
  }
  function style() {
    if (document.getElementById('ecg-defi-css')) return;
    var s = document.createElement('style'); s.id = 'ecg-defi-css';
    s.textContent = '#ecg-defi{height:38px;border-radius:99px;border:1px solid #38363c;background:rgba(22,22,26,.92);color:#e9e6de;display:flex;align-items:center;gap:10px;padding:0 15px;margin-right:6px;' +
      'text-decoration:none;font:500 14.5px "DM Sans",system-ui,sans-serif;letter-spacing:0;text-transform:none;white-space:nowrap;transition:border-color .2s}' +
      '#ecg-defi:hover{border-color:#c8a96e;color:#e9e6de}#ecg-defi:focus-visible{outline:2px solid #c8a96e;outline-offset:3px}' +
      '#ecg-defi.clair{background:none;border-color:#cfc9bd;color:#17130a}#ecg-defi.clair:hover{border-color:#17130a;color:#17130a}' +
      '#ecg-defi span{display:flex;gap:4px}#ecg-defi i{display:block;width:11px;height:11px;border-radius:3px;border:1.6px solid var(--c)}#ecg-defi i.ok{background:var(--c)}#ecg-defi i.non{border-color:#807d86}' +
      '@media (max-width:640px){#ecg-defi{height:34px;padding:0 10px;margin-right:0}#ecg-defi i{width:10px;height:10px}#ecg-defi b{display:none}}#ecg-defi b{font-weight:500}' +
      '@media print{#ecg-defi{display:none}}';
    document.head.appendChild(s);
  }
  function montrer(e) {
    var b = document.getElementById('ecg-defi'), badge = document.getElementById('ecg-account-badge');
    if (!e || !e.pret || e.jour !== jour()) { if (b) b.remove(); return; }
    if (!badge) return;
    style();
    if (!b) { b = document.createElement('a'); b.id = 'ecg-defi'; b.href = BASE + 'defi.html'; badge.insertBefore(b, badge.firstChild); }
    var cl = badge.classList.contains('in-nav') && clair(badge), P = cl ? CLAIR : FONCE, rep = {}, n = 0;
    (e.reponses || []).forEach(function (r) { rep[r.rang] = r; if (r.juste) n++; });
    b.classList.toggle('clair', cl);
    b.innerHTML = '<span aria-hidden="true">' + e.matieres.map(function (m, i) { var r = rep[i + 1]; return '<i class="' + (r ? r.juste ? 'ok' : 'non' : '') + '" style="--c:' + (P[m] || (cl ? '#8a6a14' : '#e2b866')) + '"></i>'; }).join('') + '</span><b>' + (e.fini ? n + ' sur 5' : 'Défi du jour') + '</b>';
    b.setAttribute('aria-label', e.fini ? 'Défi du jour : ' + n + ' sur 5' : 'Défi du jour');
  }
  function demander() {
    return A.client().then(function (c) { return c.rpc('defi_etat'); }).then(function (r) {
      if (r.error) throw r.error;
      garder(r.data); montrer(r.data);
    }).catch(function () { garder(null); montrer(null); });
  }
  function rafraichir() {
    var l = lire(), frais = l && Date.now() - l.t < DELAI && (!l.e || l.e.jour === jour());
    if (l && l.e) montrer(l.e);
    if (!frais) demander();
  }
  document.addEventListener('ecg:defi', function (e) { garder(e.detail); montrer(e.detail); });
  document.addEventListener('visibilitychange', function () { if (!document.hidden) rafraichir(); });
  rafraichir();
})();
