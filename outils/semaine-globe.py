#!/usr/bin/env python3
"""« La semaine autour du monde » (bannière de actualites/actualites.html).

Lit actualites/semaine/semaine.json (les cinq arrêts), vérifie chaque arrêt et écrit
actualites/semaine/pays.json (contours des seuls pays cités, Natural Earth 1:50 M).
À lancer après chaque modification de semaine.json :  python3 outils/semaine-globe.py
"""
import datetime, difflib, json, sys
from pathlib import Path

ACTU = Path(__file__).resolve().parent.parent / 'actualites'
DOSSIER = ACTU / 'semaine'
# countries-50m.json du paquet npm world-atlas 2.0.2 (Natural Earth, domaine public)
SOURCE = Path(__file__).resolve().with_name('semaine-globe-pays.json')
MAX = {'court': 30, 'titre': 58, 'chiffre': 7, 'legende': 55, 'retenir': 105, 'etiquette': 24, 'lieu': 14}


def simplifie(p, e):
    if len(p) < 3:
        return p
    (x1, y1), (x2, y2) = p[0], p[-1]
    long = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    m = k = 0
    for i in range(1, len(p) - 1):
        x, y = p[i]
        d = abs((y2 - y1) * x - (x2 - x1) * y + x2 * y1 - y2 * x1) / long if long else ((x - x1) ** 2 + (y - y1) ** 2) ** .5
        if d > m:
            m, k = d, i
    return simplifie(p[:k + 1], e)[:-1] + simplifie(p[k:], e) if m > e else [p[0], p[-1]]


def aire(r):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(r, r[1:]))) / 2


def contours(noms):
    d = json.loads(SOURCE.read_text())
    ech, dec = d['transform']['scale'], d['transform']['translate']
    arcs = []
    for a in d['arcs']:
        x = y = 0
        o = []
        for p in a:
            x += p[0]; y += p[1]
            o.append((x * ech[0] + dec[0], y * ech[1] + dec[1]))
        arcs.append(o)

    def anneau(r):
        o = []
        for i in r:
            s = arcs[i] if i >= 0 else arcs[~i][::-1]
            o += s[1:] if o else s
        return o

    geo = {g['properties']['name']: g for g in d['objects']['countries']['geometries']}
    res = {}
    for nom in noms:
        if nom not in geo:
            sys.exit(f"❌ pays inconnu : {nom!r}. Proches : {difflib.get_close_matches(nom, geo, 5, .4)}")
        g = geo[nom]
        polys = [anneau(q[0]) for q in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']])]
        grand = max(polys, key=aire)
        m = aire(grand)
        cx = sum(p[0] for p in grand) / len(grand)
        e = .1 if m > 300 else .04
        garde = []
        for p in polys:
            # petites îles écartées, territoires d'outre-mer aussi (sauf pour un très grand pays, ex. l'Alaska)
            if aire(p) < max(m * .004, .02) or (m < 300 and abs(p[0][0] - cx) > 30):
                continue
            k = len(p) // 2
            garde.append([[round(a, 2), round(b, 2)] for a, b in simplifie(p[:k + 1], e)[:-1] + simplifie(p[k:], e)])
        res[nom] = garde
    return res


def main():
    arrets = json.loads((DOSSIER / 'semaine.json').read_text())
    fautes = []
    if len(arrets) != 5:
        fautes.append(f'{len(arrets)} arrêts au lieu de 5')
    for i, a in enumerate(arrets, 1):
        dit = lambda t: fautes.append(f'arrêt {i} : {t}')
        for c in ('date', 'pays', 'lieu', 'point', 'etiquette', 'court', 'titre', 'chiffre', 'legende', 'retenir', 'article', 'image', 'credit'):
            if not a.get(c):
                dit(f'champ « {c} » vide')
        for c in ('article', 'image'):
            if not (ACTU / a.get(c, 'absent')).is_file():
                dit(f'fichier introuvable : {a.get(c)}')
        for c, n in MAX.items():
            if len(a.get(c, '')) > n:
                dit(f'« {c} » trop long ({len(a[c])} caractères, {n} au plus)')
        if '—' in json.dumps(a, ensure_ascii=False):
            dit('tiret cadratin')
    dates = [datetime.date.fromisoformat(a['date']) for a in arrets]
    if (max(dates) - min(dates)).days > 6:
        fautes.append('les dates couvrent plus de 7 jours')
    if fautes:
        sys.exit('\n'.join('❌ ' + f for f in fautes))
    res = contours(dict.fromkeys(p for a in arrets for p in a['pays']))
    (DOSSIER / 'pays.json').write_text(json.dumps(res, ensure_ascii=False, separators=(',', ':')) + '\n')
    print(f"✅ 5 arrêts, {len(res)} pays, pays.json : {(DOSSIER / 'pays.json').stat().st_size // 1000} ko")


if __name__ == '__main__':
    main()
