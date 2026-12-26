"""Mon exemplier (mon-exemplier.html), partie anglais : écrit exemplier/donnees.json.

E : les exemples « expl » des fiches express de civilisation (outils/civi-express/fiches/*.py), avec leur phrase en anglais.
T : les grands sujets de outils/mon-exemplier-themes.py. À relancer après une modification de l'un ou de l'autre.
La culture générale et l'HGG viennent de sujet/donnees.json (outils/mon-sujet.py).
"""
import glob, json, os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
os.chdir(R)
TH = runpy.run_path('outils/mon-exemplier-themes.py')
E, MOTS, sans = {}, {}, []
for f in sorted(glob.glob('outils/civi-express/fiches/*.py')):
    b = os.path.basename(f)[:-3]
    m = runpy.run_path(f)
    if 'TEXTE' not in m or 'en' not in m['TEXTE'] or 'expl' not in m['TEXTE']['fr']['idees'][0]:
        continue
    F, S = m['FICHE'], m['FICHE']['site']
    MOTS[b] = [list(w)[:2] for w in F['mots'][:4]]
    d, u = S['dossier'] + '/', S['dossier'] + '/' + F['slug'] + '.html'
    if not os.path.exists(u):
        sans.append(u); u = ''
    for n, (a, e) in enumerate(zip(m['TEXTE']['fr']['idees'], m['TEXTE']['en']['idees'])):
        p = F['images'].get(F['idees'][n].get('img') if n < len(F['idees']) else None, '')
        im = next((os.path.normpath(d + q) for q in (p, p.replace('.webp', '-2.webp')) if p and os.path.exists(d + q)), '')
        for j, (x, y) in enumerate(zip(a['expl'], e['expl'])):
            k = f'{b}-{n}-{j}'
            photo = im if j == 0 and k not in TH['NON'] else ''
            an = re.findall(r'\b(1[2-9]\d\d|20[0-3]\d)\b', x['en'] + ' ' + x['quand'])
            E[k] = dict(t=y['titre'], q=x['quand'], c='us' if S['pays'] == 'États-Unis' or k == 'special-3-1' else 'uk', f=x['en'], r=x['recit'],
                        p=e['titre'], pf=a['titre'], i=photo, l=a.get('legende', '') if photo else '', u=u, an=an[0] if an else '', ok=int(k in TH['OK']))
T = []
for (nom, fiches, idees), couv in zip(TH['EN'], TH['COUV']):
    I = [[en, fr, a.split(), b.split()] for en, fr, a, b in idees]
    for x in I:
        for k in x[2] + x[3]:
            assert k in E, 'exemple inconnu : ' + k
    T.append(dict(n=nom, c=couv, mots=[w for f in fiches for w in MOTS.get(f, [])], idees=I))
json.dump({'E': E, 'T': T}, open('exemplier/donnees.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('exemplier/donnees.json :', len(E), 'exemples,', len(T), 'sujets,', os.path.getsize('exemplier/donnees.json') // 1024, 'Ko')
if sans: print('⚠️ pages absentes :', *sans, sep='\n  ')
