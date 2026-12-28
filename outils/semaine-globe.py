#!/usr/bin/env python3
"""« La semaine autour du monde » : le globe de actualites/actualites.html.

Tous les articles d'actualité des sept derniers jours y entrent tout seuls, un arrêt par pays.
À lancer à chaque nouvel article, APRÈS outils/nouveautes.py (qui date les articles) :
    python3 outils/semaine-globe.py
Lit ACTU_DATA des cinq éditions, outils/nouveautes-dates.json, l'article et ses textes courts
(actualites/semaine/textes.json, à écrire à la main pour chaque nouvel article). Écrit
actualites/semaine/semaine.json et pays.json : ne jamais modifier ces deux fichiers à la main.
"""
import datetime, difflib, html, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouveautes import EDITIONS, objets_js

RACINE = Path(__file__).resolve().parent.parent
ACTU = RACINE / 'actualites'
DOSSIER = ACTU / 'semaine'
JOURS = 7
# countries-50m.json du paquet npm world-atlas 2.0.2 (Natural Earth, domaine public)
SOURCE = Path(__file__).resolve().with_name('semaine-globe-pays.json')
MAX = {'titre': 58, 'chiffre': 7, 'legende': 58, 'retenir': 105}
CHAMPS = set(MAX) | {'grave', 'cadrage', 'credit', 'lieu', 'point', 'pays'}

# Étiquette du site | lieu écrit sur le globe | longitude | latitude | nom Natural Earth (contour)
PAYS = {l.split('|')[0]: l.split('|')[1:] for l in """\
Afghanistan|Kaboul|69.2|34.5|Afghanistan
Afrique du Sud|Pretoria|28.2|-25.7|South Africa
Albanie|Tirana|19.8|41.3|Albania
Algérie|Alger|3.1|36.8|Algeria
Allemagne|Berlin|13.4|52.5|Germany
Antigua-et-Barbuda|Saint John’s|-61.8|17.1|Antigua and Barb.
Arabie saoudite|Riyad|46.7|24.7|Saudi Arabia
Argentine|Buenos Aires|-58.4|-34.6|Argentina
Arménie|Erevan|44.5|40.2|Armenia
Australie|Canberra|149.1|-35.3|Australia
Autriche|Vienne|16.4|48.2|Austria
Azerbaïdjan|Bakou|49.9|40.4|Azerbaijan
Bangladesh|Dacca|90.4|23.8|Bangladesh
Belgique|Bruxelles|4.4|50.8|Belgium
Biélorussie|Minsk|27.6|53.9|Belarus
Birmanie|Naypyidaw|96.1|19.8|Myanmar
Bolivie|La Paz|-68.1|-16.5|Bolivia
Bosnie-Herzégovine|Sarajevo|18.4|43.9|Bosnia and Herz.
Brésil|Brasilia|-47.9|-15.8|Brazil
Bulgarie|Sofia|23.3|42.7|Bulgaria
Burkina Faso|Ouagadougou|-1.5|12.4|Burkina Faso
Cameroun|Yaoundé|11.5|3.9|Cameroon
Canada|Ottawa|-75.7|45.4|Canada
Cap-Vert|Praia|-23.5|14.9|Cabo Verde
Chili|Santiago|-70.7|-33.4|Chile
Chine|Pékin|116.4|39.9|China
Chypre|Nicosie|33.4|35.2|Cyprus
Colombie|Bogota|-74.1|4.7|Colombia
Corée du Nord|Pyongyang|125.8|39|North Korea
Corée du Sud|Séoul|127|37.6|South Korea
Costa Rica|San José|-84.1|9.9|Costa Rica
Côte d'Ivoire|Abidjan|-4|5.3|Côte d'Ivoire
Croatie|Zagreb|16|45.8|Croatia
Cuba|La Havane|-82.4|23.1|Cuba
Danemark|Copenhague|12.6|55.7|Denmark
Égypte|Le Caire|31.2|30|Egypt
El Salvador|San Salvador|-89.2|13.7|El Salvador
Émirats arabes unis|Abou Dhabi|54.4|24.5|United Arab Emirates
EAU|Abou Dhabi|54.4|24.5|United Arab Emirates
Équateur|Quito|-78.5|-0.2|Ecuador
Espagne|Madrid|-3.7|40.4|Spain
Estonie|Tallinn|24.7|59.4|Estonia
Eswatini|Mbabane|31.1|-26.3|eSwatini
États-Unis|Washington|-77|38.9|United States of America
Éthiopie|Addis-Abeba|38.7|9|Ethiopia
Finlande|Helsinki|24.9|60.2|Finland
France|Paris|2.4|48.9|France
Gambie|Banjul|-16.6|13.5|Gambia
Gaza|Gaza|34.5|31.5|Palestine
Géorgie|Tbilissi|44.8|41.7|Georgia
Ghana|Accra|-0.2|5.6|Ghana
Grèce|Athènes|23.7|38|Greece
Groenland|Nuuk|-51.7|64.2|Greenland
Guatemala|Guatemala|-90.5|14.6|Guatemala
Guinée Équatoriale|Malabo|8.8|3.8|Eq. Guinea
Guyana|Georgetown|-58.2|6.8|Guyana
Haïti|Port-au-Prince|-72.3|18.5|Haiti
Honduras|Tegucigalpa|-87.2|14.1|Honduras
Hongrie|Budapest|19|47.5|Hungary
Inde|New Delhi|77.2|28.6|India
Indonésie|Jakarta|106.8|-6.2|Indonesia
Irak|Bagdad|44.4|33.3|Iraq
Iran|Téhéran|51.4|35.7|Iran
Irlande|Dublin|-6.3|53.3|Ireland
Islande|Reykjavik|-21.9|64.1|Iceland
Israël|Jérusalem|35.2|31.8|Israel
Italie|Rome|12.5|41.9|Italy
Japon|Tokyo|139.7|35.7|Japan
Jordanie|Amman|35.9|31.9|Jordan
Kazakhstan|Astana|71.4|51.2|Kazakhstan
Kenya|Nairobi|36.8|-1.3|Kenya
Kirghizistan|Bichkek|74.6|42.9|Kyrgyzstan
Kosovo|Pristina|21.2|42.7|Kosovo
Lettonie|Riga|24.1|56.9|Latvia
Liban|Beyrouth|35.5|33.9|Lebanon
Libye|Tripoli|13.2|32.9|Libya
Lituanie|Vilnius|25.3|54.7|Lithuania
Macao|Macao|113.5|22.2|
Madagascar|Antananarivo|47.5|-18.9|Madagascar
Malaisie|Kuala Lumpur|101.7|3.1|Malaysia
Mali|Bamako|-8|12.6|Mali
Maroc|Rabat|-6.8|34|Morocco
Mexique|Mexico|-99.1|19.4|Mexico
Moldavie|Chisinau|28.8|47|Moldova
Monténégro|Podgorica|19.3|42.4|Montenegro
Mozambique|Maputo|32.6|-26|Mozambique
Myanmar|Naypyidaw|96.1|19.8|Myanmar
Népal|Katmandou|85.3|27.7|Nepal
Nicaragua|Managua|-86.3|12.1|Nicaragua
Niger|Niamey|2.1|13.5|Niger
Nigeria|Abuja|7.5|9.1|Nigeria
Norvège|Oslo|10.8|59.9|Norway
Nouvelle-Calédonie|Nouméa|166.4|-22.3|New Caledonia
Nouvelle-Zélande|Wellington|174.8|-41.3|New Zealand
ONU|New York|-74|40.7|
Ouganda|Kampala|32.6|0.3|Uganda
Pakistan|Islamabad|73|33.7|Pakistan
Palestine|Ramallah|35.2|31.9|Palestine
Panama|Panama|-79.5|9|Panama
Paraguay|Asuncion|-57.6|-25.3|Paraguay
Pays-Bas|La Haye|4.3|52.1|Netherlands
Pérou|Lima|-77|-12|Peru
Philippines|Manille|121|14.6|Philippines
Pologne|Varsovie|21|52.2|Poland
Porto Rico|San Juan|-66.1|18.4|Puerto Rico
Portugal|Lisbonne|-9.1|38.7|Portugal
Qatar|Doha|51.5|25.3|Qatar
Québec|Québec|-71.2|46.8|Canada
RDC|Kinshasa|15.3|-4.3|Dem. Rep. Congo
Rép. dominicaine|Saint-Domingue|-69.9|18.5|Dominican Rep.
Roumanie|Bucarest|26.1|44.4|Romania
Royaume-Uni|Londres|-0.1|51.5|United Kingdom
Russie|Moscou|37.6|55.8|Russia
Rwanda|Kigali|30.1|-1.9|Rwanda
Sénégal|Dakar|-17.4|14.7|Senegal
Serbie|Belgrade|20.5|44.8|Serbia
Singapour|Singapour|103.8|1.3|Singapore
Slovaquie|Bratislava|17.1|48.1|Slovakia
Slovénie|Ljubljana|14.5|46.1|Slovenia
Somalie|Mogadiscio|45.3|2|Somalia
Soudan|Khartoum|32.5|15.5|Sudan
Sri Lanka|Colombo|79.9|6.9|Sri Lanka
Suède|Stockholm|18.1|59.3|Sweden
Suisse|Berne|7.4|46.9|Switzerland
Syrie|Damas|36.3|33.5|Syria
Taïwan|Taipei|121.6|25|Taiwan
Tchad|N’Djamena|15|12.1|Chad
Tchéquie|Prague|14.4|50.1|Czechia
Thaïlande|Bangkok|100.5|13.8|Thailand
Tunisie|Tunis|10.2|36.8|Tunisia
Turquie|Ankara|32.9|39.9|Turkey
UE|Bruxelles|4.4|50.8|
Ukraine|Kiev|30.5|50.5|Ukraine
Union européenne|Bruxelles|4.4|50.8|
Uruguay|Montevideo|-56.2|-34.9|Uruguay
Vatican|Rome|12.5|41.9|
Venezuela|Caracas|-66.9|10.5|Venezuela
Vietnam|Hanoï|105.8|21|Vietnam
Yémen|Sanaa|44.2|15.4|Yemen
Zimbabwe|Harare|31|-17.8|Zimbabwe""".split('\n')}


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


def texte(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()


def lire_article(contenu):
    """Repli quand textes.json n'a rien : titre, premier chiffre court, premier point de l'essentiel."""
    corps = contenu[contenu.find('</style>'):]
    def un(motif):
        m = re.search(motif, corps, re.S)
        return texte(m[1]) if m else ''
    n = [texte(x) for x in re.findall(r'class="a-chiffre(?: rouge)?"[^>]*>(.*?)</div>', corps, re.S)]
    l = [texte(x) for x in re.findall(r'class="a-chiffre-txt"[^>]*>(.*?)</div>', corps, re.S)]
    court = next(((a, b) for a, b in zip(n, l) if len(a) <= MAX['chiffre']), ('', ''))
    return {'titre': un(r'class="[^"]*a-titre[^"]*"[^>]*>(.*?)</h1>'), 'chiffre': court[0], 'legende': court[1],
            'retenir': un(r'class="a-rond">1</span>\s*<p>(.*?)</p>'),
            'credit': re.sub(r'^Photo\s*:\s*', '', un(r'class="a-hero-credit">(.*?)</'))}


def main():
    dates = json.loads((RACINE / 'outils/nouveautes-dates.json').read_text())
    textes = json.loads((DOSSIER / 'textes.json').read_text())
    tous = []
    for code in EDITIONS:
        for o in objets_js((ACTU / code / f'tous-{code}.html').read_text(), 'ACTU_DATA'):
            url = f"{code}/{o.get('externalUrl', '')}"
            date = dates.get('actualites/' + url)
            if url.endswith('.html') and date:
                tous.append((date, url, code, o))
    dernier = datetime.date.fromisoformat(max(tous, key=lambda t: t[0])[0][:10])
    debut = (dernier - datetime.timedelta(days=JOURS - 1)).isoformat()
    semaine, fautes, avis = [], [], []
    for date, url, code, o in sorted(tous, key=lambda t: t[0], reverse=True):
        if date[:10] < debut:
            continue
        slug = Path(url).stem
        ecrit = textes.get(slug, {})
        if not ecrit:
            avis.append(f'{slug} : pas de textes courts dans textes.json (repris de l\'article, trop longs)')
        for c in set(ecrit) - CHAMPS:
            fautes.append(f'{slug} : champ inconnu « {c} »')
        a = {**lire_article((ACTU / url).read_text()), **ecrit}
        for c, n in MAX.items():
            if not a.get(c):
                fautes.append(f'{slug} : « {c} » vide, à écrire dans textes.json')
            elif ecrit and len(a[c]) > n:
                fautes.append(f'{slug} : « {c} » trop long ({len(a[c])} caractères, {n} au plus)')
        if '—' in json.dumps(ecrit, ensure_ascii=False):
            fautes.append(f'{slug} : tiret cadratin')
        parts = [p.strip() for p in re.split(r'\s*(?:/|–|—)\s*', o.get('pays', ''))]
        chez = PAYS.get(parts[0])
        if not chez and not (a.get('lieu') and a.get('point')):
            fautes.append(f"{slug} : pays « {o.get('pays')} » inconnu, ajouter « lieu » et « point » [longitude, latitude] dans textes.json")
            continue
        image = f"{code}/{o.get('image', '')}"
        if not (ACTU / image).is_file():
            fautes.append(f'{slug} : image introuvable ({image})')
        contour = a.get('pays') or [PAYS[p][3] for p in parts if p in PAYS and PAYS[p][3]]
        semaine.append({'date': date[:10], 'etiquette': o['pays'], 'pays': contour,
                        'lieu': a.get('lieu') or chez[0], 'point': a.get('point') or [float(chez[1]), float(chez[2])],
                        **{c: a[c] for c in MAX}, 'article': url, 'image': image,
                        'cadrage': a.get('cadrage', '50% 35%'), 'credit': a.get('credit') or 'crédit inconnu',
                        **({'grave': True} if a.get('grave') or re.search(r'tué|mort|victime|bless', a['legende']) else {})})
    res = contours(dict.fromkeys(p for a in semaine for p in a['pays']))
    # une ligne par article : deux articles ajoutés en même temps se fusionnent mieux
    (DOSSIER / 'semaine.json').write_text('[\n' + ',\n'.join(json.dumps(a, ensure_ascii=False) for a in semaine) + '\n]\n')
    (DOSSIER / 'pays.json').write_text(json.dumps(res, ensure_ascii=False, separators=(',', ':')) + '\n')
    for t in avis:
        print('⚠️ ', t)
    for t in fautes:
        print('❌', t)
    print(f"{'❌' if fautes else '✅'} {len(semaine)} articles depuis le {debut}, {len({a['etiquette'] for a in semaine})} pays, "
          f"pays.json : {(DOSSIER / 'pays.json').stat().st_size // 1000} ko")
    sys.exit(1 if fautes else 0)


if __name__ == '__main__':
    main()
