#!/usr/bin/env python3
"""« Dans l'actualité » au fil d'un chapitre d'HGG : un article du site, deux au plus, photo en grand bandeau, entre deux sous-parties.

Maquette N3 validée par le propriétaire (25 décembre 2026). Les emplacements sont dans outils/actu-chapitres.json :
  "<page>": [ {"apres": "<id de la section.sp>", "suite": 0 ou 1, "articles": [{"lien", "titre", "date", "cadre" (facultatif)}, …]} ]
« {"fin": true, "articles": [6]} » remplit « Pour aller plus loin » : que de l'actualité, sans phrase, photos toutes de même taille.
« suite » saute le nombre de sections sans id qui prolongent la sous-partie (feuille trombone), « blocs » le nombre d'encadrés
pleine largeur (div.large) qui la prolongent. L'article le plus récent passe en premier.
Un article n'est retenu que s'il prolonge directement le paragraphe juste au-dessus ; sinon, pas de bloc.
« phrase » obligatoire (vérifiée dans l'article) ; « cadre » = object-position de la photo si le sujet est mal cadré.
Balises a, span, img et div seulement : l'éditeur (editeur.js) s'appuie sur le rang des p, li et h*.

  python3 outils/actu-chapitre.py            refait les blocs de toutes les pages du JSON (relançable)
"""
import html, json, os, re, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEBUT, FIN = '<!-- actu-fil:debut -->', '<!-- actu-fil:fin -->'
CSS_D, CSS_F = '/* actu-fil:debut */', '/* actu-fil:fin */'
CSS = """
.actu-fil{display:grid;gap:22px}
.actu-fil.af-2{grid-template-columns:1fr 1fr}
#cours .actu-fil a{display:block;position:relative;height:230px;overflow:hidden;background:#15171d;color:#fff;text-decoration:none}
.actu-fil img{position:absolute;top:0;right:0;width:62%;height:100%;object-fit:cover;transition:transform .4s}
#cours .actu-fil a:hover img{transform:scale(1.03)}
.actu-fil a::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#15171d 0 40%,rgba(21,23,29,.72) 50%,rgba(21,23,29,0) 72%)}
.actu-fil .af-x{position:absolute;z-index:1;left:34px;top:50%;transform:translateY(-50%);width:430px}
.actu-fil .af-k{display:block;font-family:var(--mono);font-weight:700;font-size:.8rem;letter-spacing:.08em;text-transform:uppercase;color:#ffb8bd;margin-bottom:6px}
.actu-fil .af-n{display:block;font-family:var(--cit);font-weight:600;font-size:1.75rem;line-height:1.14;text-wrap:balance}
.actu-fil .af-r{display:block;margin-top:9px;font-size:.98rem;line-height:1.5;color:#e6e8ee;text-wrap:pretty}
#cours .actu-fil a:hover .af-n{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px}
#cours .actu-fil a:focus-visible{outline:3px solid var(--a1);outline-offset:3px}
#cours .actu-fil.af-2 a{height:300px}
.actu-fil.af-2 img{width:100%;height:58%}
.actu-fil.af-2 a::after{background:linear-gradient(180deg,rgba(21,23,29,0) 26%,#15171d 58%)}
.actu-fil.af-2 .af-x{left:24px;right:24px;width:auto;top:auto;bottom:20px;transform:none}
.actu-fil.af-2 .af-n{font-size:1.4rem}
@media (max-width:860px){.actu-fil.af-2{grid-template-columns:1fr}#cours .actu-fil a,#cours .actu-fil.af-2 a{height:auto;padding-top:170px}.actu-fil img,.actu-fil.af-2 img{width:100%;height:190px}.actu-fil a::after,.actu-fil.af-2 a::after{inset:0 0 auto;height:191px;background:linear-gradient(180deg,rgba(21,23,29,0) 55%,#15171d)}.actu-fil .af-x,.actu-fil.af-2 .af-x{position:relative;display:block;left:0;right:auto;top:0;bottom:auto;transform:none;width:auto;padding:12px 18px 20px}.actu-fil .af-n,.actu-fil.af-2 .af-n{font-size:1.35rem}}
#cours .plus2.af-fin{display:block;background:none;box-shadow:none;padding:0;margin-bottom:24px}
.af-fin .af-h{display:block;margin:6px 0 18px;font-family:var(--cit);font-weight:600;font-size:1.75rem;line-height:1.1;color:var(--ink)}
.af-fin .af-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
#cours .af-fin a{display:block;position:relative;height:235px;overflow:hidden;background:#15171d;color:#fff;text-decoration:none}
.af-fin img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .4s}
#cours .af-fin a:hover img{transform:scale(1.03)}
.af-fin a::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(21,23,29,.05) 25%,rgba(21,23,29,.93) 76%)}
.af-fin .af-x{position:absolute;z-index:1;left:20px;right:20px;bottom:18px}
.af-fin .af-k{display:block;font-family:var(--mono);font-weight:700;font-size:.76rem;letter-spacing:.08em;text-transform:uppercase;color:#ffb8bd;margin-bottom:5px}
.af-fin .af-n{display:block;font-family:var(--cit);font-weight:600;font-size:1.32rem;line-height:1.16;text-wrap:balance}
#cours .af-fin a:hover .af-n{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px}
#cours .af-fin a:focus-visible{outline:3px solid var(--a1);outline-offset:3px}
@media (max-width:860px){.af-fin .af-g{grid-template-columns:1fr 1fr;gap:10px}#cours .af-fin a{height:190px}.af-fin .af-x{left:13px;right:11px;bottom:13px}.af-fin .af-k{font-size:.68rem;letter-spacing:.05em}.af-fin .af-n{font-size:1.04rem}}
@media print{.af-fin,.actu-fil{display:none!important}}
"""


def carte(page, a, etiquette, phrase=True):
    """Un article : lien, photo, étiquette, titre et, dans un bandeau, sa phrase."""
    rel = os.path.relpath(RACINE, os.path.dirname(os.path.join(RACINE, page)))
    dossier, slug = os.path.split(a['lien'])
    img = a.get('image') or f"{os.path.dirname(dossier)}/images/{slug.replace('.html', '.webp')}"
    for f in (a['lien'], img):
        if not os.path.exists(os.path.join(RACINE, f)):
            sys.exit(f'❌ introuvable : {f}')
    cadre = f' style="object-position:{a["cadre"]}"' if a.get('cadre') else ''
    r = f'<span class="af-r">{html.escape(a["phrase"], quote=False)}</span>' if phrase else ''
    return (f'<a href="{rel}/{a["lien"]}"><img loading="lazy" src="{rel}/{img}" alt=""{cadre}><span class="af-x">'
            f'<span class="af-k">{etiquette}</span><span class="af-n">{html.escape(a["titre"], quote=False)}</span>{r}</span></a>')


def bloc(page, articles):
    out = [carte(page, a, f"Dans l'actualité · {a['date']}") for a in articles]
    return f'{DEBUT}<div class="actu-fil{" af-2" if len(out) == 2 else ""}">{"".join(out)}</div>{FIN}\n'


def bloc_fin(page, articles):
    """« Pour aller plus loin » : six articles, toutes les photos de la même taille."""
    cartes = ''.join(carte(page, a, a['date'], phrase=False) for a in articles)
    return f'<section class="plus2 nf af-fin"><span class="af-h">Pour aller plus loin</span><div class="af-g">{cartes}</div></section>'


def fin_section(t, i):
    """Position juste après le </section> qui ferme la section ouverte en i."""
    n = 0
    for m in re.finditer(r'<section\b|</section>', t[i:]):
        n += 1 if m[0] != '</section>' else -1
        if n == 0:
            return i + m.end()
    raise ValueError('section non fermée')


def fin_bloc(t, p):
    """Position juste après le <div class="large …"> qui suit directement p (encadré pleine largeur rattaché à la sous-partie)."""
    m = re.compile(r'\s*<div class="large\b').match(t, p)
    if not m:
        sys.exit('❌ « blocs » : pas d\'encadré pleine largeur juste après la section')
    n = 0
    for d in re.finditer(r'<div\b|</div>', t[p:]):
        n += 1 if d[0] != '</div>' else -1
        if n == 0:
            return p + d.end()
    raise ValueError('encadré non fermé')


def main():
    config = json.load(open(os.path.join(RACINE, 'outils/actu-chapitres.json'), encoding='utf-8'))
    for page, lieux in config.items():
        f = os.path.join(RACINE, page)
        t = open(f, encoding='utf-8').read()
        t = re.sub(re.escape(DEBUT) + r'.*?' + re.escape(FIN) + r'\n?', '', t, flags=re.S)
        t = re.sub(re.escape(CSS_D) + r'.*?' + re.escape(CSS_F) + r'\n?', '', t, flags=re.S)
        vus = [a['lien'] for l in lieux for a in l['articles']]
        doublons = {v for v in vus if vus.count(v) > 1}
        if doublons:
            sys.exit(f'❌ article en double : {doublons}')
        for l in lieux:
            if l.get('fin'):
                t, n = re.subn(r'<section class="plus2.*?</section>', lambda m: bloc_fin(page, l['articles']), t, flags=re.S)
                if n != 1:
                    sys.exit(f'❌ {page} : « Pour aller plus loin » introuvable')
                continue
            m = re.search(r'<section\b[^>]*\bid="' + re.escape(l['apres']) + '"', t)
            if not m:
                sys.exit(f"❌ {page} : section {l['apres']} introuvable")
            p = fin_section(t, m.start())
            for _ in range(l.get('suite', 0)):
                p = fin_section(t, t.index('<section', p))
            for _ in range(l.get('blocs', 0)):
                p = fin_bloc(t, p)
            t = t[:p] + '\n' + bloc(page, l['articles']).rstrip('\n') + t[p:]
        k = t.index('</style>')
        t = t[:k] + CSS_D + CSS + CSS_F + '\n' + t[k:]
        open(f, 'w', encoding='utf-8').write(t)
        print(f'✅ {page} : {len(lieux)} emplacements')


if __name__ == '__main__':
    main()
