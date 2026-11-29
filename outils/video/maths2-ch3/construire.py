#!/usr/bin/env python3
"""Vidéo « le grand tableau » du chapitre 3 de maths de 2e année (variables aléatoires à densité), parties 1 à 3.

Le tableau (tab.py, p1.py, p2.py, p3.py : les mêmes planches que la toile Design validée par le propriétaire) est posé
en entier dans la page ; une caméra le parcourt, plan par plan (plans.py : cible, bande de texte, voix off).

  python3 outils/video/maths2-ch3/construire.py
      écrit outils/video/maths2-ch3-tableau.html et outils/video/maths2-ch3-tableau-voix.txt
  python3 outils/video/voix-edge.py outils/video/maths2-ch3-tableau-voix.txt --dossier <scratchpad>/voix
  python3 outils/video/generer.py outils/video/maths2-ch3-tableau.html --controle --voix <scratchpad>/voix/voix.json
  python3 outils/video/generer.py outils/video/maths2-ch3-tableau.html <scratchpad>/v.mp4 --voix <scratchpad>/voix/voix.json
  python3 outils/video/voix.py poser outils/video/maths2-ch3-tableau.html <scratchpad>/v.mp4 <scratchpad>/v-voix.mp4 --dossier <scratchpad>/voix

Cibles (plans.py, clé c) : « genre:texte », genre = data-k du tableau (carte, doc, sous, exo, enonce, etape, concl,
piege-exo, note, entete, idee, ouverture, partie) et texte = début de data-t (« carte:Définition · fonction de densité »,
« doc:Doc. 4 », « etape:2.3 », « partie:1 » = toute la planche). Plusieurs cibles : la caméra cadre l'ensemble.
Clé l : mots de la voix qui allument, un à un, les lignes de calcul de la cible (au moment où la voix les dit).
Le MP4 n'est jamais versionné.
"""
import json, os, re, sys, tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import tab  # noqa: E402

corps = {}
def capture(titre, c, largeur=2480):
    corps[titre] = c.replace("\\'", "'")
    return ''
tab.page = capture
dossier = os.getcwd()
os.chdir(tempfile.mkdtemp())
for n in (1, 2, 3):
    sys.modules.pop(f'p{n}', None)
    __import__(f'p{n}')
os.chdir(dossier)
PG = '<div class="pg" style="width: 2480px; box-sizing: border-box; background: #fbf8f2; padding: 64px 72px 56px; display: flex; flex-direction: column; gap: 34px">'
planches = [PG + corps[f'Le grand tableau, partie {n}'] + '</div>' for n in (1, 2, 3)]
planches[0] = planches[0].replace('<div style="display: flex; gap: 60px; align-items: stretch; padding-bottom: 30px;',
                                  '<div data-k="ouverture" data-t="1" style="display: flex; gap: 60px; align-items: stretch; padding-bottom: 30px;', 1)

from plans import PLANS  # noqa: E402

voix = ['# Voix off de la vidéo « le grand tableau », chapitre 3 de maths de 2e année (parties 1 à 3).',
        '# Généré par outils/video/maths2-ch3/construire.py à partir de plans.py : ne pas modifier à la main.',
        '# Voix « Rémy » : python3 outils/video/voix-edge.py <ce fichier> --dossier <scratchpad>/voix', '']
plans_js = []
for i, p in enumerate(PLANS, 1):
    voix += [f'[{i}]', p['v'].strip(), '']
    plans_js.append({'c': p['c'] if isinstance(p['c'], list) else [p['c']], 'b': p.get('b', ''), 'l': p.get('l', []),
                     'm': len(p['v'].split()), 'z': p.get('z', 1.45)})
(ICI.parent / 'maths2-ch3-tableau-voix.txt').write_text('\n'.join(voix))

COULEURS = {1: '#1f5fa8', 2: '#b45a14', 3: '#6b4fa0'}
TITRES = {1: 'Des probabilités qui deviennent des aires', 2: 'Quatre lois à connaître par cœur', 3: "L'espérance : la moyenne, version continue"}

page = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Vidéo · Variables aléatoires à densité, le grand tableau (parties 1 à 3)</title>
<!-- Généré par outils/video/maths2-ch3/construire.py : ne pas modifier à la main. -->
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;0,8..60,700;1,8..60,400&family=JetBrains+Mono:wght@400;600&display=swap">
<link rel="stylesheet" href="../colles/.katex/katex.min.css">
<script src="../colles/.katex/katex.min.js"></script>
<script src="../colles/.katex/contrib/auto-render.min.js"></script>
<style>
{tab.CSS}
* {{ box-sizing: border-box; }}
html, body {{ width: 1920px; height: 1080px; overflow: hidden; margin: 0; background: #e9e3d6; }}
#stage {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; background: #e9e3d6; }}
#monde {{ position: absolute; left: 0; top: 0; transform-origin: 0 0; display: flex; flex-direction: column; gap: 220px; will-change: transform; }}
#monde > .pg {{ box-shadow: 0 30px 80px rgba(20,49,92,.18); }}
#spot {{ position: absolute; border-radius: 18px; border: 5px solid #b45a14; pointer-events: none; z-index: 3; }}
#haut {{ position: absolute; left: 0; top: 0; width: 1920px; height: 92px; z-index: 5; display: flex; align-items: center; gap: 22px; padding: 0 40px;
  background: linear-gradient(#e9e3d6 70%, rgba(233,227,214,0)); }}
#prog {{ position: absolute; left: 0; top: 0; height: 8px; background: #14315c; z-index: 6; }}
#puce {{ display: flex; align-items: center; gap: 14px; background: #fff; border: 1.5px solid #d9d1c2; border-radius: 999px; padding: 8px 22px 8px 8px; font: 700 21px Archivo, sans-serif; color: #14315c; }}
#puce b {{ width: 38px; height: 38px; border-radius: 50%; color: #fff; display: flex; align-items: center; justify-content: center; font-size: 20px; }}
#logo {{ margin-left: auto; font: 700 24px 'Playfair Display', Georgia, serif; color: #14315c; }}
#logo span {{ font: 600 15px Archivo, sans-serif; letter-spacing: .14em; text-transform: uppercase; color: #5b6470; margin-left: 12px; }}
#carte {{ display: flex; gap: 6px; align-items: center; width: 420px; margin-left: 30px; }}
#carte .seg {{ position: relative; height: 10px; border-radius: 5px; background: #d9d1c2; overflow: hidden; }}
#carte .seg i {{ position: absolute; left: 0; top: 0; bottom: 0; }}
#carte .seg b {{ position: absolute; left: 0; top: -22px; font: 700 13px Archivo, sans-serif; color: #5b6470; letter-spacing: .08em; }}
#bande {{ position: absolute; left: 50%; bottom: 40px; transform: translateX(-50%); width: 1460px; z-index: 5; background: rgba(20,49,92,.95); color: #fff;
  border-radius: 16px; padding: 22px 34px; font: 400 32px/1.38 'Source Serif 4', serif; box-shadow: 0 14px 40px rgba(0,0,0,.18); }}
#bande .katex {{ font-size: 1.05em; }}
.cl {{ border-radius: 6px; transition: none; }}
.cl.allume {{ background: #ffe79a; box-shadow: 0 0 0 6px #ffe79a; }}
.cl.vu {{ background: #fff6d6; box-shadow: 0 0 0 6px #fff6d6; }}
.badge-etape.fait {{ background: #2f7d4a !important; font-size: 0 !important; }}
.badge-etape.fait::after {{ content: '✓'; font-size: 24px; }}
</style>
</head>
<body>
<div id="stage">
  <div id="monde">{''.join(planches)}</div>
  <div id="spot"></div>
  <div id="haut"><div id="puce"><b>1</b><span>…</span></div><div id="carte"></div><div id="logo">ECG Prépa<span>Maths · 2e année · Chapitre 3</span></div></div>
  <div id="prog"></div>
  <div id="bande"></div>
</div>
<script>
const PLANS = {json.dumps(plans_js, ensure_ascii=False)};
const COUL = {json.dumps(COULEURS)}, TITRES = {json.dumps(TITRES, ensure_ascii=False)};
const DEPART = .4, TRANS = 1.4;
const MACROS = {{ '\\\\R': '\\\\mathbb{{R}}' }};
function rendreMaths(el) {{ renderMathInElement(el, {{ delimiters: [{{ left: '\\\\[', right: '\\\\]', display: true }}, {{ left: '\\\\(', right: '\\\\)', display: false }}], macros: MACROS, throwOnError: false }}); }}

(async function () {{
  rendreMaths(document.getElementById('monde'));
  await Promise.all(['800 50px Archivo', '700 20px Archivo', '400 20px Archivo', '400 20px "Source Serif 4"', '700 20px "Source Serif 4"',
                     'italic 400 20px "Source Serif 4"', '400 20px "JetBrains Mono"'].map(f => document.fonts.load(f, 'AÉéα')));
  await document.fonts.ready;
  const monde = document.getElementById('monde'), spot = document.getElementById('spot'), bande = document.getElementById('bande');
  const puce = document.getElementById('puce'), prog = document.getElementById('prog'), carte = document.getElementById('carte');
  const pgs = [...monde.children];
  const R0 = monde.getBoundingClientRect();
  const rel = e => {{ const r = e.getBoundingClientRect(); return {{ x: r.left - R0.left, y: r.top - R0.top, w: r.width, h: r.height }}; }};
  const erreurs = [];
  function trouve(sel) {{
    // « 2/carte:Remarques#2 » : dans la planche 2, la 2e carte dont le titre commence par « Remarques »
    let racine = monde, rang = 1, m = sel.match(/^(\\d)\\//);
    if (m) {{ racine = pgs[+m[1] - 1]; sel = sel.slice(2); }}
    m = sel.match(/#(\\d+)$/); if (m) {{ rang = +m[1]; sel = sel.slice(0, -m[0].length); }}
    const [k, t] = [sel.slice(0, sel.indexOf(':')), sel.slice(sel.indexOf(':') + 1)];
    if (k === 'partie') return pgs[+t - 1] ? [pgs[+t - 1]] : [];
    const tous = [...racine.querySelectorAll(`[data-k="${{k}}"]`)].filter(e => (e.getAttribute('data-t') || '').startsWith(t));
    return tous[rang - 1] ? [tous[rang - 1]] : [];
  }}
  const union = rs => {{ const x = Math.min(...rs.map(r => r.x)), y = Math.min(...rs.map(r => r.y));
    return {{ x, y, w: Math.max(...rs.map(r => r.x + r.w)) - x, h: Math.max(...rs.map(r => r.y + r.h)) - y }}; }};
  PLANS.forEach((p, i) => {{
    p.els = p.c.flatMap(s => {{ const e = trouve(s); if (!e.length) erreurs.push(`plan ${{i + 1}} : cible « ${{s}} » introuvable`); return e; }});
    p.r = p.els.length ? union(p.els.map(rel)) : {{ x: 0, y: 0, w: 2480, h: 1754 }};
    p.partie = 1 + pgs.findIndex(g => {{ const r = rel(g); return p.r.y >= r.y - 1 && p.r.y < r.y + r.h; }});
    const ex = p.c.find(s => /^(exo|enonce|etape|concl|piege-exo):/.test(s));
    p.exo = ex ? ex.split(':')[1].split('.')[0] : null;
    p.etape = (p.c.find(s => s.startsWith('etape:')) || '').split(':')[1] || null;
    p.lignes = [];
    if (p.l.length) {{
      const cl = [...p.els[0].querySelectorAll('.cl')];
      for (let k = 0; k + 1 < cl.length; k += 2) p.lignes.push([cl[k], cl[k + 1]]);
      if (p.lignes.length < p.l.length) erreurs.push(`plan ${{i + 1}} : ${{p.l.length}} repères pour ${{p.lignes.length}} lignes`);
    }}
    const v = (window.VOIX || {{}})[i + 1];
    p.voixDur = v || p.m / 2.6;
    p.dur = Math.max(4, DEPART + p.voixDur + .9);
    p.voix = DEPART;
    // instant de chaque repère de ligne : le mot dans la voix (mots.json), sinon réparti
    const mots = ((window.VOIX_MOTS || {{}})[i + 1] || []).map(([w, t]) => [w.toLowerCase().replace(/^(?:[ldjmnst]|qu)['’]/, '').replace(/[^a-zà-ÿ0-9]/g, ''), t]);
    let apres = -1;
    p.cues = p.l.map((w, k) => {{
      const c = w.toLowerCase().replace(/[^a-zà-ÿ0-9]/g, '');
      const m = mots.find(([x, t]) => t > apres && x.startsWith(c));
      if (m) {{ apres = m[1]; return DEPART + m[1]; }}
      if (mots.length) erreurs.push(`plan ${{i + 1}} : mot repère « ${{w}} » absent de la voix`);
      return DEPART + p.voixDur * (k + .5) / p.l.length;
    }});
  }});
  let t0 = 0; PLANS.forEach(p => {{ p.start = t0; t0 += p.dur; }});
  const duree = t0 + .5;
  // caméra
  function cam(p) {{
    const pad = 34, r = p.r, w = r.w + 2 * pad, h = r.h + 2 * pad;
    const haut = 112, bas = p.b ? 1080 - 205 : 1080 - 40, lw = 1920 - 120 - (p.r.w < 1500 ? 0 : 0);
    const s = Math.min(lw / w, (bas - haut) / h, p.z);
    return {{ s, tx: 960 - (r.x + r.w / 2) * s, ty: (haut + bas) / 2 - (r.y + r.h / 2) * s }};
  }}
  PLANS.forEach(p => {{ p.cam = cam(p); }});
  const vueGenerale = {{ s: 1080 / (rel(pgs[0]).h + 200), tx: 960 - 1240 * 1080 / (rel(pgs[0]).h + 200), ty: 0 }};
  const ease = k => k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
  const cl01 = x => Math.max(0, Math.min(1, x));
  // progression par partie
  const bornes = [1, 2, 3].map(k => {{ const q = PLANS.filter(p => p.partie === k); return q.length ? [q[0].start, q[q.length - 1].start + q[q.length - 1].dur] : [0, 0]; }});
  carte.innerHTML = bornes.map(([a, b], k) => `<div class="seg" style="flex:${{b - a}}"><i style="background:${{COUL[k + 1]}}"></i></div>`).join('');
  const segs = [...carte.querySelectorAll('.seg i')];
  let bandeTexte = null;
  window.VIDEO = {{
    duree, plans: PLANS.map(p => ({{ start: p.start, dur: p.dur, voix: p.voix }})),
    controle: () => erreurs,
    render(t) {{
      let i = PLANS.findIndex(p => t < p.start + p.dur); if (i < 0) i = PLANS.length - 1;
      const p = PLANS[i], l = t - p.start, a = i ? PLANS[i - 1].cam : vueGenerale, b = p.cam;
      const k = ease(cl01(l / TRANS));
      let s = Math.exp(Math.log(a.s) + (Math.log(b.s) - Math.log(a.s)) * k);
      // trajectoire : on passe par le point milieu sans dézoomer de plus de 25 %
      const ax = (960 - a.tx) / a.s, ay = (540 - a.ty) / a.s, bx = (960 - b.tx) / b.s, by = (540 - b.ty) / b.s;
      const cx = ax + (bx - ax) * k, cy = ay + (by - ay) * k;
      const recul = Math.sin(Math.PI * k) * Math.min(.25, Math.hypot(bx - ax, by - ay) / 6000);
      s *= 1 - recul;
      const derive = 1 + .025 * cl01((l - TRANS) / Math.max(1, p.dur - TRANS));
      const ccx = (960 - b.tx) / b.s, ccy = (540 - b.ty) / b.s;
      let tx, ty;
      if (k < 1) {{ tx = 960 - cx * s; ty = 540 - cy * s; }}
      else {{ s = b.s * derive; tx = 960 - ccx * s; ty = 540 - ccy * s; }}
      monde.style.transform = `translate(${{tx}}px, ${{ty}}px) scale(${{s}})`;
      // projecteur sur la cible
      const op = cl01((l - TRANS + .3) / .45) * (p.c[0].startsWith('partie') ? 0 : 1);
      const pd = 14;
      spot.style.left = (p.r.x * s + tx - pd) + 'px'; spot.style.top = (p.r.y * s + ty - pd) + 'px';
      spot.style.width = (p.r.w * s + 2 * pd) + 'px'; spot.style.height = (p.r.h * s + 2 * pd) + 'px';
      spot.style.opacity = op; spot.style.borderColor = COUL[p.partie] || '#14315c';
      spot.style.boxShadow = `0 0 0 4000px rgba(233,227,214,${{.62 * op}})`;
      // bande
      if (bandeTexte !== p.b) {{ bande.innerHTML = p.b; rendreMaths(bande); bandeTexte = p.b; }}
      bande.style.display = p.b ? '' : 'none';
      bande.style.opacity = cl01((l - .5) / .5);
      // lignes de calcul
      PLANS.forEach(q => q.lignes.forEach(([x, y]) => {{ x.classList.remove('allume', 'vu'); y.classList.remove('allume', 'vu'); }}));
      p.lignes.forEach(([x, y], j) => {{
        if (j >= p.cues.length || l < p.cues[j]) return;
        const cl = (j + 1 < p.cues.length && l >= p.cues[j + 1]) ? 'vu' : 'allume';
        x.classList.add(cl); y.classList.add(cl);
      }});
      // étapes déjà faites
      monde.querySelectorAll('.badge-etape.fait').forEach(e => e.classList.remove('fait'));
      if (p.etape) {{
        const [e, n] = p.etape.split('.').map(Number);
        for (let j = 1; j < n; j++) {{ const r = monde.querySelector(`[data-k="etape"][data-t="${{e}}.${{j}}"] .badge-etape`); if (r) r.classList.add('fait'); }}
      }} else if (p.c.some(s => s.startsWith('concl:') || s.startsWith('piege-exo:'))) {{
        monde.querySelectorAll(`[data-k="etape"][data-t^="${{p.exo}}."] .badge-etape`).forEach(r => r.classList.add('fait'));
      }}
      // en-tête
      puce.querySelector('b').textContent = p.exo ? 'E' + p.exo : p.partie;
      puce.querySelector('b').style.background = p.exo ? '#14315c' : COUL[p.partie];
      puce.querySelector('span').textContent = p.exo ? `Exercice ${{p.exo}} de la colle 9, pas à pas` : `Partie ${{p.partie}} · ${{TITRES[p.partie]}}`;
      prog.style.width = (1920 * Math.min(1, t / duree)) + 'px';
      segs.forEach((g, j) => {{ const [a, b] = bornes[j]; g.style.width = (100 * cl01((t - a) / Math.max(1, b - a))) + '%'; }});
    }}
  }};
  window.VIDEO.render(0);
}})();
</script>
</body>
</html>
'''
(ICI.parent / 'maths2-ch3-tableau.html').write_text(page)
print(f'{len(PLANS)} plans, {sum(len(p["v"].split()) for p in PLANS)} mots de voix (≈ {sum(len(p["v"].split()) for p in PLANS) / 2.6 / 60:.0f} min)')
