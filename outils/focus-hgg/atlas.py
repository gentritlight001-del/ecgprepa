#!/usr/bin/env python3
"""Version « Atlas » du mode focus d'HGG : écrit outils/focus-hgg/atlas/<nom>.html à partir des champs `carte` de <nom>.py.

    python3 outils/focus-hgg/atlas.py hgg1-chapitre9 --modules <dossier npm>

<dossier npm> : un dossier (du scratchpad) où « npm i world-atlas topojson-client d3-geo » a été lancé.
Vue 'monde' : carte en largeur au-dessus du texte ; vue (échelle, centre) : carte en hauteur à côté du texte.
Lancer ensuite generer.py. (Chapitre 8 : fichier fait à la main, sans champ `carte`.)"""
import json, os, runpy, subprocess, sys
from html import escape

ICI = os.path.dirname(os.path.abspath(__file__))
ty0 = runpy.run_path(os.path.join(ICI, 'generer.py'), run_name='x')['ty']
ty = lambda t: ty0(t).replace('<b>', '<b class="fa-au">')
nom, mod = sys.argv[1], os.path.abspath(sys.argv[sys.argv.index('--modules') + 1])
d = runpy.run_path(os.path.join(ICI, nom + '.py'))
SP = d['SP']
vues = [dict(vue=s['carte']['vue'], pays=s['carte'].get('pays', {}), lieux=[p[:2] for p in s['carte'].get('lieux', [])], noms=[p[:2] for p in s['carte'].get('noms', [])]) for s in SP]
r = subprocess.run(['node', os.path.join(ICI, 'cartes.mjs'), mod], input=json.dumps(vues), capture_output=True, text=True)
if r.stderr:
    sys.exit('❌ ' + r.stderr)
G = json.loads(r.stdout)


def carte(c, g):
    monde = c['vue'] == 'monde'
    o = f'<path d="{g["grille"]}" class="fa-gr"/>' if g['grille'] else ''
    o += f'<path d="{g["terre"]}" class="fa-ld"/>'
    for k, p in g['pays'].items():
        o += f'<path d="{p}" class="fa-ld" style="fill:{k}"/>'
    for (x, y), n in zip(g['noms'], c.get('noms', [])):
        o += f'<text x="{x}" y="{y}" class="fa-pays" text-anchor="middle">{n[2]}</text>'
    for (x, y), (_, _, t, a, dx, dy, pt) in zip(g['lieux'], c.get('lieux', [])):
        if pt:
            o += f'<circle cx="{x}" cy="{y}" r="7" fill="#c1272d" stroke="#fffdf6" stroke-width="2"/>'
        o += f'<text x="{x + dx}" y="{y + dy}" class="fa-lieu" text-anchor="{a}">{ty(t)}</text>'
    cle, y0 = c.get('cle', []), c.get('y', 40)
    for i, (k, t) in enumerate(cle):
        x, y = (-14, 384 + y0 - 30 * (len(cle) - 1 - i)) if monde else (92, 604 - 32 * (len(cle) - 1 - i))
        o += f'<rect x="{x}" y="{y - 16}" width="30" height="19" fill="{k}" stroke="#8a5a44"/><text x="{x + 40}" y="{y}" class="fa-lieu">{t}</text>'
    vb = f'-40 {y0} 1240 400' if monde else '0 0 560 640'
    return f'<svg class="fa-mp" viewBox="{vb}" role="img" aria-label="{escape(ty(c["alt"]))}" preserveAspectRatio="xMidYMid slice">{o}</svg>'


b = [f'<header class="fa-w fa-te"><h2 class="fa-q">{ty(d["Q"])}</h2></header>\n<div class="fa-w">']
R = ['I', 'II', 'III', 'IV']
for s, g in zip(SP, G):
    p = s['n'].split('.')
    if p[1] == '1':
        i = R.index(p[0])
        b.append(f'<header class="fa-pa" id="a{i + 1}"><h2><small>Partie {p[0]}</small>{ty(d["PARTIES"][i][0])}</h2><p>{ty(d["PARTIES"][i][1])}</p></header>')
    c = s['carte']
    n = len(s['points'])
    pts = f'<ul class="fa-pt{" fa-t3" if n == 3 else ""}">' + ''.join(f'<li><h4><span>{ty(h)}</span></h4><p>{ty(x)}</p></li>' for h, x in s['points']) + '</ul>'
    df = f'<p class="fa-df"><b>{ty(s["mot"][0])}</b> {ty(s["mot"][1])}</p>'
    fig = f'<figure class="fa-ca"><div class="fa-nt"><div class="fa-m">{carte(c, g)}</div></div><figcaption>{ty(c["leg"])}</figcaption></figure>'
    h = f'<h3><i>{s["n"]}</i>{ty(s["titre"])}</h3><p class="fa-th">{ty(s["idee"])}</p>'
    b.append(f'<section class="fa-sp fa-lg">{h}{fig}{pts}{df}</section>' if c['vue'] == 'monde' else f'<section class="fa-sp"><div class="fa-tx">{h}{pts}{df}</div>{fig}</section>')
t, cas, fin = d['FIN']
b.append(f'<section class="fa-fi"><h2>{ty(t)}</h2><div class="fa-or">' + ''.join(f'<article><h3>{ty(x)}</h3><p>{ty(y)}</p></article>' for x, y in cas) + f'</div><p class="fa-cl">{ty(fin)}</p></section>\n</div>')
f = os.path.join(ICI, 'atlas', nom + '.html')
open(f, 'w', encoding='utf-8').write('\n'.join(b) + '\n')
print(f'✅ {os.path.relpath(f)} : {os.path.getsize(f) // 1000} ko')
