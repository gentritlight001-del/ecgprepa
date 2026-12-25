#!/usr/bin/env python3
"""Mode focus des chapitres d'HGG (« Le manuel », maquette M validée le 25 décembre 2026).

    python3 outils/focus-hgg/generer.py hgg1-chapitre8

Lit outils/focus-hgg/<nom>.py (PAGE, Q, PARTIES, SP, FIN) et réécrit la <section class="fc" id="focus"> de la page ;
relie la feuille commune focus-hgg.css (racine du site) et retire l'ancien CSS « .fc- » de la page.
Si outils/focus-hgg/atlas/<nom>.html existe, la version « Atlas » est ajoutée avec le choix « Manuel / Atlas » (focus-hgg.js).
{Auteur} = nom en gras, [[notion]] = notion surlignée. Espaces insécables posées ici."""
import os, re, runpy, sys
from html import escape

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.join(ICI, '..', '..')
POLICES = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bitter:wght@700'
           '&family=Source+Sans+3:wght@400;600;700{atlas}&display=swap">')


def ty(t):
    t = escape(t, quote=False).replace("'", '’')
    t = re.sub(r' ([:;!?»%])', '\u00a0\\1', t).replace('« ', '«\u00a0')
    t = re.sub(r'(\d) (\d{3}|milliards|millions|ans|morts)\b', '\\1\u00a0\\2', t)
    t = re.sub(r'\{([^}]+)\}', r'<b>\1</b>', t)
    return re.sub(r'\[\[([^\]]+)\]\]', r'<strong>\1</strong>', t)


def photo(dossier, src, alt, pos):
    if not os.path.exists(os.path.join(dossier, src)):
        sys.exit('❌ image absente : ' + src)
    return f'<img src="{src}" alt="{escape(ty(alt))}" style="object-position:{pos}" loading="lazy">'


def main(nom):
    d = runpy.run_path(os.path.join(ICI, nom + '.py'))
    page = os.path.join(RACINE, d['PAGE'])
    dos = os.path.dirname(page)
    o = ['<section class="fc fm" id="focus" aria-label="Le cours à apprendre">',
         f'<header class="fm-hd"><h2>{ty(d["Q"])}</h2></header>']
    romains = ['I', 'II', 'III', 'IV']
    for i, (titre, idee) in enumerate(d['PARTIES']):
        r = romains[i]
        o.append(f'<div class="fm-partie fm-{i + 1}" id="f{i + 1}"><header class="fm-pa"><h2>{r}. {ty(titre)}</h2><p>{ty(idee)}</p></header>')
        for s in (s for s in d['SP'] if s['n'].split('.')[0] == r):
            a = s.get('auteur')
            m = f'<div class="fm-n" aria-hidden="true">{s["n"]}</div>'
            if a:
                m += f'<div class="fm-pr">{photo(dos, a[0], a[1], "50% 22%")}<div><b>{ty(a[1])}</b><p>{ty(a[2])}</p></div></div>'
            m += (f'<div><h4>{ty(s["mot"][0])}</h4><p>{ty(s["mot"][1])}</p></div>'
                  '<div><h4>Dates à savoir</h4><ul>' + ''.join(f'<li><b>{y}</b> {ty(e)}</li>' for y, e in s['dates']) + '</ul></div>')
            src, pos, leg = s['photo']
            o.append(f'<section class="fm-sp"><aside class="fm-mg">{m}</aside><div class="fm-co">'
                     f'<h3><i>{s["n"]}</i> {ty(s["titre"])}</h3><p class="fm-th">{ty(s["idee"])}</p>'
                     f'<figure><div>{photo(dos, src, leg, pos)}</div><figcaption>{ty(leg)}</figcaption></figure>'
                     '<ul class="fm-pt">' + ''.join(f'<li><h4>{ty(h)}</h4><p>{ty(x)}</p></li>' for h, x in s['points'])
                     + '</ul></div></section>')
        o.append('</div>')
    t, cas, fin = d['FIN']
    o.append(f'<section class="fm-fn"><h2>{ty(t)}</h2><div>' + ''.join(f'<article><h3>{ty(a)}</h3><p>{ty(b)}</p></article>' for a, b in cas)
             + f'</div><p class="fm-cl">{ty(fin)}</p></section>\n</section>')
    sec = '\n'.join(o)
    f = os.path.join(ICI, 'atlas', nom + '.html')
    atlas = open(f, encoding='utf-8').read().strip() if os.path.exists(f) else ''
    if atlas:
        sec = ('<div class="fv" role="group" aria-label="Version du mode focus"><button type="button" data-vue="manuel" aria-pressed="true">Manuel</button>'
               '<button type="button" data-vue="atlas" aria-pressed="false">Atlas</button></div>\n' + sec
               + '\n<section class="fc fa" id="focus-atlas" aria-label="Le cours en cartes">\n' + atlas + '\n</section>')
    if '—' in sec:
        sys.exit('❌ tiret cadratin')
    s = open(page, encoding='utf-8').read()
    a = s.index('<div class="fv"') if '<div class="fv"' in s else re.search(r'<section[^>]*class="fc[ "]', s).start()
    b = s.rindex('</section>', a, s.index('<div class="content"', a)) + len('</section>')
    s = s[:a] + sec + s[b:]
    # ancien habillage « chiffre clé, arguments numérotés »
    s = re.sub(r'^ *(?:body\.focus )?#cours \.fc-[^\n]*\}\n', '', s, flags=re.M)
    s = re.sub(r'^@media[^\n{]*\{\n\}\n', '', s, flags=re.M)
    rac = os.path.relpath(RACINE, dos)
    s = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com/css2\?family=Bitter[^>]*>\n', '', s)
    s = re.sub(r'<link rel="stylesheet" href="[./]*focus-hgg.css">\n|<script src="[./]*focus-hgg.js"></script>\n', '', s)
    if atlas:
        s, n = re.subn(r'(<script[^>]*/editeur\.js")', lambda m: f'<script src="{rac}/focus-hgg.js"></script>\n' + m[1], s, count=1)
        if not n:
            sys.exit('❌ editeur.js introuvable dans la page')
    pol = POLICES.replace('{atlas}', '&family=Alegreya:ital,wght@0,500;0,800;1,500&family=Alegreya+Sans:wght@400;700;800' if atlas else '')
    s = s.replace('</head>', f'{pol}\n<link rel="stylesheet" href="{rac}/focus-hgg.css">\n</head>', 1)
    open(page, 'w', encoding='utf-8').write(s)
    print(f'✅ {d["PAGE"]} : {len(re.sub("<[^>]+>", " ", sec).split())} mots' + (" (manuel et atlas)" if atlas else ""))


for n in sys.argv[1:] if __name__ == '__main__' else []:
    main(n)
