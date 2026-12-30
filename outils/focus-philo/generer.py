#!/usr/bin/env python3
"""Mode focus des chapitres de philo de 1re année (« Mots, auteurs, œuvres », même format que les cours d'Humanité,
sans aucun lien avec L'Humanité : son thème change chaque année).

    python3 outils/focus-philo/generer.py chapitre4

Lit outils/focus-philo/<chapitre>.py (IMAGES, Q, MOTS, QUESTIONS, OEUVRES, FIN) et réécrit la
<section class="fc" id="focus"> de premiere_annee/philosophie/<chapitre>.html. Espaces insécables posées ici."""
import os, re, runpy, sys
from html import escape

ICI = os.path.dirname(os.path.abspath(__file__))
PHILO = os.path.join(ICI, '..', '..', 'premiere_annee', 'philosophie')
NOMBRES = {7: 'Sept', 11: 'Onze'}


def ty(t):
    t = re.sub(r' ([:;!?»])', '\u00a0\\1', t).replace('« ', '«\u00a0')
    return re.sub(r'\*(.+?)\*', r'<strong>\1</strong>', escape(t, quote=False))


def main(nom):
    d = runpy.run_path(os.path.join(ICI, nom + '.py'))

    def photo(cle, pos, alt):
        src = d['IMAGES'][cle]
        if not os.path.exists(os.path.join(PHILO, src)):
            sys.exit('❌ image absente : ' + src)
        return (f'<span class="fd-ph"><img src="{src}" alt="{escape(alt)}" style="object-position:{pos}" '
                'loading="lazy"></span>')

    q = ty(d['Q']).replace('est-il', 'est\u2011il').replace('faut-il', 'faut\u2011il')
    o = ['<section class="fc" id="focus" aria-label="Les mots, les auteurs, les œuvres">',
         f'<header class="fd-w fd-tete"><div class="fd-k">Mode focus · Les mots, les auteurs, les œuvres</div><h2>{q}</h2></header>',
         '<div class="fd-mots"><div class="fd-w">' + ''.join(f'<div><h3>{ty(t)}</h3><p>{ty(x)}</p></div>' for t, x in d['MOTS'])
         + '</div></div>',
         '<div class="fd-w fd-auteurs">']
    auteurs = []
    for i, (question, rep, liste) in enumerate(d['QUESTIONS'], 1):
        c = 3 if len(liste) == 3 else 2
        o.append(f'<section class="fd-q" id="f{i}"><h2>{ty(question)}</h2><p class="fd-rep">{ty(rep)}</p><div class="fd-g fd-g{c}">')
        for cle, pos, qui, ref, these, texte, retenir in liste:
            auteurs.append(qui)
            o.append(f'<article class="fd-a">{photo(cle, pos, qui)}<div class="fd-t"><div class="fd-m"><b>{ty(qui)}</b>{ty(ref)}</div>'
                     f'<h3>{ty(these)}</h3><p class="fd-tx">{ty(texte)}</p><p class="fd-cle">{ty(retenir)}</p></div></article>')
        o.append('</div></section>')
    o.append('</div>')
    nb = sum(len(r) for r in d['OEUVRES'])
    o.append(f'<div class="fd-oeuvres"><div class="fd-w"><h2>{NOMBRES[nb]} œuvres pour le montrer</h2>')
    for rang in d['OEUVRES']:
        o.append(f'<div class="fd-g fd-g{len(rang)}">')
        for cle, pos, titre, ref, idee, texte, avec in rang:
            if not any(a.endswith(avec) for a in auteurs):
                sys.exit('❌ « À citer avec » un auteur absent : ' + avec)
            o.append(f'<article class="fd-o">{photo(cle, pos, titre)}<h3>{ty(idee)}</h3><div class="fd-m"><b>{ty(titre)}</b> · {ty(ref)}</div>'
                     f'<p class="fd-tx">{ty(texte)}</p><div class="fd-avec">À citer avec {ty(avec)}</div></article>')
        o.append('</div>')
    o.append('</div></div>')
    o.append(f'<div class="fd-fin"><div class="fd-w"><h2>{ty(d["FIN"][0])}</h2><p>{ty(d["FIN"][1])}</p></div></div>')
    o.append('</section>')
    sec = '\n'.join(o)
    if '—' in sec:
        sys.exit('❌ tiret cadratin')
    p = os.path.join(PHILO, nom + '.html')
    s = open(p, encoding='utf-8').read()
    a, b = s.index('<section class="fc" id="focus"'), s.index('<div class="content"')
    b = s.rindex('</section>', a, b) + len('</section>')
    s = s[:a] + sec + s[b:]
    if 'href="focus.css"' not in s:
        s = s.replace('</head>', '<link rel="stylesheet" href="focus.css">\n</head>', 1)
    open(p, 'w', encoding='utf-8').write(s)
    print(f'✅ {nom}.html : {len(re.sub("<[^>]+>", " ", sec).split())} mots')


for n in sys.argv[1:] or ['chapitre4']:
    main(n)
