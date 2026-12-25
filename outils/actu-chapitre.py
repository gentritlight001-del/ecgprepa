#!/usr/bin/env python3
"""« Dans l'actualité » au fil d'un chapitre d'HGG : un article du site, deux au plus, avec leur photo, entre deux sous-parties.

Maquette M1 validée par le propriétaire (25 décembre 2026). Les emplacements sont dans outils/actu-chapitres.json :
  "<page>": [ {"apres": "<id de la section.sp>", "suite": 0 ou 1, "articles": [{"lien", "titre", "date", "cadre" (facultatif)}, …]} ]
« suite » saute le nombre de sections sans id qui prolongent la sous-partie (feuille trombone). L'article le plus récent passe en premier.
Un article n'est retenu que s'il prolonge directement le paragraphe juste au-dessus ; sinon, pas de bloc.
Article seul : « phrase » obligatoire (version S1 : photo plus grande, une phrase vérifiée dans l'article ; masquée sur téléphone).
Balises a, span, img et div seulement : l'éditeur (editeur.js) s'appuie sur le rang des p, li et h*.

  python3 outils/actu-chapitre.py            refait les blocs de toutes les pages du JSON (relançable)
"""
import html, json, os, re, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEBUT, FIN = '<!-- actu-fil:debut -->', '<!-- actu-fil:fin -->'
CSS_D, CSS_F = '/* actu-fil:debut */', '/* actu-fil:fin */'
CSS = """
.actu-fil{display:block}
.actu-fil .af-t{display:block;font-family:var(--mono);font-weight:700;font-size:1rem;letter-spacing:.1em;text-transform:uppercase;color:var(--a3);border-bottom:1px dashed var(--rule);padding-bottom:8px;margin-bottom:28px}
.actu-fil .af-g{display:grid;grid-template-columns:1fr 1fr;gap:44px}
#cours .actu-fil a{display:grid;grid-template-columns:178px minmax(0,1fr);gap:22px;align-items:center;text-decoration:none;color:var(--ink)}
.actu-fil .af-p{position:relative;display:block;background:#fff;padding:7px;box-shadow:0 4px 9px rgba(27,30,38,.2);transform:rotate(-1.6deg)}
.actu-fil a+a .af-p{transform:rotate(1.4deg)}
.actu-fil .af-p::after{content:"";position:absolute;top:-10px;left:calc(50% - 33px);width:66px;height:19px;background:#f3db8a;transform:rotate(-4deg)}
.actu-fil a+a .af-p::after{background:#a9d7e6;transform:rotate(4deg)}
.actu-fil img{display:block;width:100%;height:104px;object-fit:cover}
.actu-fil .af-n{display:block;font-family:var(--cit);font-weight:600;font-size:1.31rem;line-height:1.2;text-wrap:balance}
#cours .actu-fil a:hover .af-n{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}
#cours .actu-fil a:focus-visible{outline:2px solid var(--a1);outline-offset:6px}
.actu-fil .af-d{display:block;margin-top:5px;font-size:.88rem;color:var(--dimC)}
.actu-fil .af-1{grid-template-columns:1fr}
#cours .actu-fil .af-1 a{grid-template-columns:270px minmax(0,1fr);gap:34px}
.actu-fil .af-1 img{height:158px}
.actu-fil .af-1 .af-n{font-size:1.75rem;line-height:1.15}
.actu-fil .af-r{display:block;margin-top:10px;font-family:var(--cit);font-size:1.12rem;line-height:1.5;color:#3a3f4c;text-wrap:pretty}
.actu-fil .af-1 .af-d{margin-top:10px}
@media (max-width:860px){.actu-fil .af-g{grid-template-columns:1fr;gap:28px}.actu-fil .af-t{font-size:.94rem;margin-bottom:24px}#cours .actu-fil a,#cours .actu-fil .af-1 a{grid-template-columns:128px minmax(0,1fr);gap:17px}.actu-fil img,.actu-fil .af-1 img{height:88px}.actu-fil .af-n,.actu-fil .af-1 .af-n{font-size:1.19rem;line-height:1.2}.actu-fil .af-r{display:none}.actu-fil .af-1 .af-d{margin-top:5px}}
@media print{.actu-fil{display:none!important}}
"""


def bloc(page, articles):
    rel = os.path.relpath(RACINE, os.path.dirname(os.path.join(RACINE, page)))
    out = []
    for a in articles:
        dossier, slug = os.path.split(a['lien'])
        img = a.get('image') or f"{os.path.dirname(dossier)}/images/{slug.replace('.html', '.webp')}"
        for f in (a['lien'], img):
            if not os.path.exists(os.path.join(RACINE, f)):
                sys.exit(f'❌ introuvable : {f}')
        cadre = f' style="object-position:{a["cadre"]}"' if a.get('cadre') else ''
        phrase = f'<span class="af-r">{html.escape(a["phrase"], quote=False)}</span>' if len(articles) == 1 else ''
        out.append(f'<a href="{rel}/{a["lien"]}"><span class="af-p"><img loading="lazy" src="{rel}/{img}" alt=""{cadre}></span>'
                   f'<span><span class="af-n">{html.escape(a["titre"], quote=False)}</span>{phrase}<span class="af-d">{a["date"]}</span></span></a>')
    return f'{DEBUT}<div class="actu-fil"><span class="af-t">Dans l\'actualité</span><div class="af-g{" af-1" if len(out) == 1 else ""}">{"".join(out)}</div></div>{FIN}\n'


def fin_section(t, i):
    """Position juste après le </section> qui ferme la section ouverte en i."""
    n = 0
    for m in re.finditer(r'<section\b|</section>', t[i:]):
        n += 1 if m[0] != '</section>' else -1
        if n == 0:
            return i + m.end()
    raise ValueError('section non fermée')


def main():
    config = json.load(open(os.path.join(RACINE, 'outils/actu-chapitres.json'), encoding='utf-8'))
    for page, lieux in config.items():
        f = os.path.join(RACINE, page)
        t = open(f, encoding='utf-8').read()
        t = re.sub(re.escape(DEBUT) + r'.*?' + re.escape(FIN) + r'\n?', '', t, flags=re.S)
        t = re.sub(re.escape(CSS_D) + r'.*?' + re.escape(CSS_F) + r'\n?', '', t, flags=re.S)
        for l in lieux:
            m = re.search(r'<section\b[^>]*\bid="' + re.escape(l['apres']) + '"', t)
            if not m:
                sys.exit(f"❌ {page} : section {l['apres']} introuvable")
            p = fin_section(t, m.start())
            for _ in range(l.get('suite', 0)):
                p = fin_section(t, t.index('<section', p))
            t = t[:p] + '\n' + bloc(page, l['articles']).rstrip('\n') + t[p:]
        k = t.index('</style>')
        t = t[:k] + CSS_D + CSS + CSS_F + '\n' + t[k:]
        open(f, 'w', encoding='utf-8').write(t)
        print(f'✅ {page} : {len(lieux)} emplacements')


if __name__ == '__main__':
    main()
