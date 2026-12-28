#!/usr/bin/env python3
"""Nouveautés du site : liste des derniers contenus mis en ligne.

    python3 outils/nouveautes.py

Écrit `nouveautes.js` (window.ECG_NOUVEAUTES), lu par l'accueil (`index.html`, section
« Les nouveautés ») et par la page `nouveautes.html` (fil complet).

Contenus suivis : articles d'actualité des cinq éditions (listes ACTU_DATA), fiches et cours de l'Humanité (cinéma, littérature, cours) et chapitres de cours
(HGG, ESH, notions de philosophie, 1re et 2e année ; jamais les maths), dossiers thématiques de langues
(2e année, DS/*.html).

La date de mise en ligne d'une page est retenue une fois pour toutes dans
`outils/nouveautes-dates.json` : date du commit qui a ajouté le fichier, ou maintenant pour
une page pas encore commitée. Relançable sans risque : à lancer avant chaque mise en ligne.
"""
import datetime, glob, html, json, os, re, subprocess, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
DATES = RACINE + 'outils/nouveautes-dates.json'
SORTIE = RACINE + 'nouveautes.js'
PAR_TYPE = 40  # entrées gardées par type dans nouveautes.js

EDITIONS = {'monde': 'Monde', 'fr': 'Français', 'en': 'Anglais', 'es': 'Espagnol', 'de': 'Allemand'}
# Pas de maths : le propriétaire ne veut pas les chapitres de maths dans les nouveautés (13 décembre 2026).
MATIERES = {'hgg': 'HGG', 'esh': 'ESH', 'philosophie': 'Philosophie'}
ANNEES = {'premiere_annee': '1re année', 'deuxieme_annee': '2e année'}


def lire(chemin):
    with open(RACINE + chemin, encoding='utf-8') as f:
        return f.read()


def js_chaine(s):
    """Décode une chaîne JS entre apostrophes (\\', \\u00a0…)."""
    return re.sub(r'\\u([0-9a-fA-F]{4})|\\(.)',
                  lambda m: chr(int(m.group(1), 16)) if m.group(1) else m.group(2), s)


def objets_js(texte, nom):
    """Objets { clé: 'valeur', … } du tableau `nom` (ACTU_DATA, CG_DATA)."""
    i = texte.find(nom)
    if i < 0:
        return []
    fin = texte.find('];', i)
    objets = []
    for bloc in re.findall(r'\{([^{}]*)\}', texte[i:fin]):
        o = {k: js_chaine(v) for k, v in re.findall(r"(\w+)\s*:\s*'((?:[^'\\]|\\.)*)'", bloc)}
        if o:
            objets.append(o)
    return objets


def titre_page(contenu):
    m = re.search(r'<title>([^<]*)</title>', contenu)
    t = html.unescape(m.group(1)).strip() if m else ''
    return re.sub(r'^ECG Prépa\s*[—-]\s*', '', t).strip()


def premiere_image(chemin, contenu):
    m = re.search(r'''(?:src="|url\(['"]?)(images/[^"')]+\.(?:webp|jpe?g|png))''', contenu)
    if not m:
        return ''
    img = os.path.join(os.path.dirname(chemin), m.group(1))
    return img if os.path.exists(RACINE + img) else ''


def image_si_existe(chemin):
    return chemin if chemin and os.path.exists(RACINE + chemin) else ''


# ─── Recensement des contenus ───

def actualites():
    for code, edition in EDITIONS.items():
        liste = 'actualites/%s/tous-%s.html' % (code, code)
        for o in objets_js(lire(liste), 'ACTU_DATA'):
            url = o.get('externalUrl', '')
            if not url.startswith('articles/'):
                continue
            chemin = 'actualites/%s/%s' % (code, url)
            if not os.path.exists(RACINE + chemin):
                continue
            titre = o.get('cardTitle') or titre_page(lire(chemin))
            image = 'actualites/%s/%s' % (code, o['image']) if o.get('image') else ''
            yield {'t': code, 'rubrique': 'Actu ' + edition, 'meta': o.get('pays', ''),
                   'titre': titre, 'url': chemin, 'image': image_si_existe(image)}


def culture_generale():
    for o in objets_js(lire('culture-generale.html'), 'CG_DATA'):
        chemin = o.get('externalUrl', '')
        if not chemin or not os.path.exists(RACINE + chemin):
            continue
        yield {'t': 'cg', 'rubrique': 'Culture générale', 'meta': o.get('theme', ''),
               'titre': o.get('titre', ''), 'url': chemin,
               'image': image_si_existe(o.get('image', ''))}


def humanite():
    for rub, nom in (('cinema', 'Cinéma'), ('litterature', 'Littérature'), ('art', 'Art'), ('musique', 'Musique')):
        for chemin in sorted(glob.glob(RACINE + 'humanite/%s/*.html' % rub)):
            chemin = chemin[len(RACINE):]
            if os.path.basename(chemin) in ('index.html', rub + '.html'):
                continue
            contenu = lire(chemin)
            titre = re.sub(r'^(Cinéma|Littérature|Art|Musique)\s*[—-]\s*', '', titre_page(contenu))
            yield {'t': 'humanite', 'rubrique': 'Humanité', 'meta': nom, 'titre': titre,
                   'url': chemin, 'image': premiere_image(chemin, contenu),
                   'portrait': rub in ('cinema', 'litterature')}  # affiches et couvertures, pas les œuvres d'art
    # cours de l'Humanité (humanite/cours-humanite/Cours/coursN.html)
    for chemin in sorted(glob.glob(RACINE + 'humanite/cours-humanite/Cours/cours[0-9]*.html')):
        chemin = chemin[len(RACINE):]
        contenu = lire(chemin)
        if 'content="noindex"' in contenu:  # ancienne adresse, page de renvoi
            continue
        num = re.search(r'cours(\d+)\.html$', chemin).group(1)
        titre = re.sub(r'^Cours Humanité\s*·\s*', '', titre_page(contenu))
        yield {'t': 'humanite', 'rubrique': 'Humanité', 'meta': 'Cours ' + num, 'titre': titre,
               'url': chemin, 'image': premiere_image(chemin, contenu)}


def cours():
    chemins = glob.glob(RACINE + 'premiere_annee/**/*.html', recursive=True) + \
        glob.glob(RACINE + 'deuxieme_annee/**/*.html', recursive=True)
    for chemin in sorted(chemins):
        chemin = chemin[len(RACINE):]
        if not re.match(r'(chapitre-?\d+|notion-\d+)', os.path.basename(chemin)):
            continue
        parties = chemin.split('/')
        matiere = MATIERES.get(parties[1])
        if not matiere:
            continue
        contenu = lire(chemin)
        m = re.match(r'.*?(Chapitre|Notion)\s*(\d+)\s*:\s*(.+)$', titre_page(contenu))
        if not m:
            continue
        yield {'t': 'cours', 'rubrique': 'Cours',
               'meta': '%s %s · %s %s' % (matiere, ANNEES[parties[0]], m.group(1).lower(), m.group(2)),
               'titre': m.group(3).strip(), 'url': chemin,
               'image': premiere_image(chemin, contenu)}


def dossiers_langues():
    """Dossiers thématiques transversaux de langues, 2e année (DS/*.html, gabarit « Manuel »)."""
    for chemin in sorted(glob.glob(RACINE + 'deuxieme_annee/langues/*/DS/*.html')):
        chemin = chemin[len(RACINE):]
        n = re.search(r'ds(\d+)\.html$', chemin)
        contenu = lire(chemin)
        t = re.search(r'"titre":\s*\{\s*"fr":\s*"([^"]+)"', contenu)
        if not (n and t):
            continue
        img = re.search(r'"image":\s*\{\s*"src":\s*"([^"]+)"', contenu)
        image = os.path.join(os.path.dirname(chemin), img.group(1)) if img else ''
        yield {'t': 'cours', 'rubrique': 'Cours',
               'meta': '%s 2e année · dossier %s' % (chemin.split('/')[2].capitalize(), int(n.group(1))),
               'titre': t.group(1), 'url': chemin, 'image': image_si_existe(image)}


# ─── Dates de mise en ligne ───

def dates_git():
    """Chemin → date (ISO) du commit qui l'a ajouté (un fichier renommé garde sa date)."""
    try:
        if subprocess.run(['git', 'rev-parse', '--is-shallow-repository'], cwd=RACINE,
                          capture_output=True, text=True).stdout.strip() == 'true':
            subprocess.run(['git', 'fetch', '-q', '--unshallow', 'origin'], cwd=RACINE,
                           capture_output=True)
        sortie = subprocess.run(['git', '-c', 'core.quotepath=off', 'log', '--reverse', '-M',
                                 '--diff-filter=AR', '--name-status', '--format=@%aI'],
                                cwd=RACINE, capture_output=True, text=True).stdout
    except OSError:
        return {}
    dates, date = {}, None
    for ligne in sortie.splitlines():
        if ligne.startswith('@'):
            date = ligne[1:]
            continue
        champs = ligne.split('\t')
        if champs[0] == 'A' and len(champs) == 2:
            dates.setdefault(champs[1], date)
        elif champs[0].startswith('R') and len(champs) == 3:
            dates[champs[2]] = dates.get(champs[1], date)
    return dates


def main():
    # Les dossiers de culture générale ne figurent plus dans les nouveautés (choix du propriétaire,
    # novembre 2026 : leur place revient à l'édition francophone de l'actualité).
    elements = list(actualites()) + list(humanite()) + list(cours()) + list(dossiers_langues())
    try:
        with open(DATES, encoding='utf-8') as f:
            dates = json.load(f)
    except (OSError, ValueError):
        dates = {}

    manquantes = [e['url'] for e in elements if e['url'] not in dates]
    if manquantes:
        git = dates_git()
        maintenant = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()
        for url in manquantes:
            dates[url] = git.get(url) or maintenant
        with open(DATES, 'w', encoding='utf-8') as f:
            json.dump(dict(sorted(dates.items())), f, ensure_ascii=False, indent=0)
            f.write('\n')

    for e in elements:
        e['date'] = dates[e['url']]
    # Plus récent d'abord ; à date égale, l'ordre des listes du site (le premier = le plus récent).
    rang = {id(e): i for i, e in enumerate(elements)}
    elements.sort(key=lambda e: (datetime.datetime.fromisoformat(e['date']).timestamp(), -rang[id(e)]),
                  reverse=True)

    gardes, compte = [], {}
    for e in elements:
        compte[e['t']] = compte.get(e['t'], 0) + 1
        if compte[e['t']] <= PAR_TYPE:
            gardes.append(e)

    with open(SORTIE, 'w', encoding='utf-8') as f:
        f.write('/* Généré par outils/nouveautes.py — ne pas modifier à la main. */\n')
        f.write('window.ECG_NOUVEAUTES = ')
        json.dump(gardes, f, ensure_ascii=False, indent=0)
        f.write(';\n')
    print('nouveautes.js : %d contenus (%d nouvelles dates)' % (len(gardes), len(manquantes)))
    # Le globe de la page Actualité (« La semaine autour du monde ») montre les cinq actus importantes de la semaine.
    subprocess.run([sys.executable, RACINE + 'outils/semaine-globe.py'])


if __name__ == '__main__':
    main()
