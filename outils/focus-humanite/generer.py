#!/usr/bin/env python3
"""Mode focus des cours d'Humanité (« Mots, auteurs, œuvres », maquette D2 validée le 25 décembre 2026).

    python3 outils/focus-humanite/generer.py [1 2 3]

Lit outils/focus-humanite/coursN.py (Q, MOTS, QUESTIONS, OEUVRES, FIN) et réécrit la
<section class="fc" id="focus"> de humanite/cours-humanite/Cours/coursN.html.
Un auteur ou une œuvre qui a sa fiche sur le site porte son adresse (depuis humanite/) :
le script vérifie que la fiche et l'image existent.
*mot* = mot clé en gras. Espaces insécables posées ici."""
import os, re, runpy, sys
from html import escape
from urllib.parse import quote

ICI = os.path.dirname(os.path.abspath(__file__))
HUM = os.path.join(ICI, '..', '..', 'humanite')
COURS = os.path.join(HUM, 'cours-humanite', 'Cours')


def ty(t):
    t = re.sub(r' ([:;!?»])', '\u00a0\\1', t).replace('« ', '«\u00a0')
    return re.sub(r'\*(.+?)\*', r'<strong>\1</strong>', escape(t, quote=False))


def lien(f):
    if not os.path.exists(os.path.join(HUM, f)):
        sys.exit('❌ fiche absente : ' + f)
    return '../../' + quote(f)


def photo(im, alt, pos, fiche, etiq='Voir la fiche →'):
    if not os.path.exists(os.path.join(COURS, im)):
        sys.exit('❌ image absente : ' + im)
    i = f'<img src="{quote(im)}" alt="{escape(alt)}" style="object-position:{pos or "50% 50%"}" loading="lazy">'
    if fiche:
        return f'<a class="fd-ph" href="{lien(fiche)}" data-l="{etiq}" aria-label="Voir la fiche : {escape(alt)}">{i}</a>'
    return f'<span class="fd-ph">{i}</span>'


def nom(n, fiche):
    return f'<a href="{lien(fiche)}">{ty(n)}</a>' if fiche else ty(n)


def auteur(a):
    if isinstance(a['img'], list):
        ph = '<div class="fd-trio">' + ''.join(photo(i, n, p, f, n.split()[-1] + ' →') for i, n, p, f in a['img']) + '</div>'
        n = a['nom_html']
        for _, x, _, f in a['img']:
            c = x.split()[-1]
            n = n.replace(c, f'<a href="{lien(f)}">{c}</a>')
    else:
        ph = photo(a['img'], a['nom'], a.get('pos'), a.get('fiche'))
        n = nom(a['nom'], a.get('fiche'))
    cle = f'<p class="fd-cle">{ty(a["cle"])}</p>' if a.get('cle') else ''
    return (f'<article class="fd-a">{ph}<div class="fd-t"><div class="fd-m"><b>{n}</b>{ty(a["ref"])}</div>'
            f'<h3>{ty(a["these"])}</h3><p class="fd-tx">{ty(a["texte"])}</p>{cle}</div></article>')


def main(n):
    d = runpy.run_path(os.path.join(ICI, f'cours{n}.py'))
    fiches = {}
    for q in d['QUESTIONS']:
        for a in q['auteurs']:
            fiches.setdefault(a['nom'].split(',')[0], a.get('fiche'))
    o = ['<section class="fc" id="focus" aria-label="Les mots, les auteurs, les œuvres">',
         f'<header class="fd-w fd-tete"><div class="fd-k">Mode focus · Les mots, les auteurs, les œuvres</div><h2>{ty(d["Q"]).replace("faut-il", "faut\u2011il").replace("est-il", "est\u2011il")}</h2></header>',
         '<div class="fd-mots"><div class="fd-w">' + ''.join(f'<div><h3>{ty(t)}</h3><p>{ty(x)}</p></div>' for t, x in d['MOTS']) + '</div></div>',
         '<div class="fd-w fd-auteurs">']
    for i, q in enumerate(d['QUESTIONS'], 1):
        c = 3 if len(q['auteurs']) == 3 else 2
        o.append(f'<section class="fd-q" id="f{i}"><h2>{ty(q["q"])}</h2><p class="fd-rep">{ty(q["rep"])}</p><div class="fd-g fd-g{c}">')
        o += [auteur(a) for a in q['auteurs']]
        o.append('</div></section>')
    o.append('</div>')
    nb = sum(len(r) for r in d['OEUVRES'])
    o.append(f'<div class="fd-oeuvres"><div class="fd-w"><h2>{d["NB"]} œuvres pour le montrer</h2>')
    assert d['NB'].lower() == {7: 'sept', 11: 'onze'}[nb], nb
    for r in d['OEUVRES']:
        o.append(f'<div class="fd-g fd-g{len(r)}">')
        for im, titre, ref, pos, idee, texte, avec, fiche in r:
            f = next((v for k, v in fiches.items() if k.endswith(avec)), 0)
            if f == 0:
                sys.exit('❌ « À citer avec » un auteur absent : ' + avec)
            o.append(f'<article class="fd-o">{photo(im, titre, pos, fiche)}<h3>{ty(idee)}</h3><div class="fd-m"><b>{nom(titre, fiche)}</b> · {ty(ref)}</div>'
                     f'<p class="fd-tx">{ty(texte)}</p><div class="fd-avec">À citer avec {nom(avec, f)}</div></article>')
        o.append('</div>')
    o.append('</div></div>')
    o.append(f'<div class="fd-fin"><div class="fd-w"><h2>{ty(d["FIN"][0])}</h2><p>{ty(d["FIN"][1])}</p></div></div>')
    o.append('</section>')
    sec = '\n'.join(o)
    if '—' in sec:
        sys.exit('❌ tiret cadratin')
    p = os.path.join(COURS, f'cours{n}.html')
    s = open(p, encoding='utf-8').read()
    a, b = s.index('<section class="fc" id="focus"'), s.index('<div class="content"')
    b = s.rindex('</section>', a, b) + len('</section>')
    s = s[:a] + sec + s[b:]
    if 'href="focus.css"' not in s:
        s = s.replace('</head>', '<link rel="stylesheet" href="focus.css">\n</head>', 1)
    open(p, 'w', encoding='utf-8').write(s)
    print(f'✅ cours{n}.html : {len(re.sub("<[^>]+>", " ", sec).split())} mots, {sec.count("<a class=")} photos avec fiche')


for n in sys.argv[1:] or ['1', '2', '3']:
    main(n)
