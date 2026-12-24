#!/usr/bin/env python3
"""Pages de la civilisation anglophone (maquettes F et Q4 validées, décembre 2026).

Écrit l'index `deuxieme_annee/langues/anglais/index.html` et la page de chaque pays
(`<pays>/index.html`) à partir de `donnees.json` (titres, descriptions, groupes, drapeaux)
et de `IMAGES` (photos du site). Une fiche écrite = son nom dans `FAITES` (lien actif) ;
les autres cartes mènent à la page 404 tant que la fiche n'existe pas.
La feuille de style est `deuxieme_annee/langues/commun/civilisation-express.css`.
Usage : python3 outils/civi-express/pages.py
"""
import json
import os
import re
import unicodedata
from html import escape

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = os.path.join(RACINE, 'deuxieme_annee', 'langues', 'anglais')
DONNEES_EN = DONNEES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'donnees.json'), encoding='utf-8'))
DOSSIER_EN = DOSSIER = {'us': 'etats-unis', 'uk': 'royaume-uni', 'ca': 'canada', 'au': 'australie', 'ie': 'irlande'}
ACT = '../../../actualites/en/images/'
CFG = {}  # configuration de la langue en cours (voir LANGUES en bas)

# Photos du site (chemin depuis le dossier `anglais/`), une par fiche quand le site en a une qui convient.
IMAGES_EN = IMAGES = {
    'us': {1: 'etats-unis/images/histoire-declaration.webp', 2: 'etats-unis/images/esclavage-fort-sumter.webp', 3: 'etats-unis/images/segregation-fontaine.webp',
           4: 'etats-unis/images/newdeal-social-security-act.webp', 5: 'etats-unis/images/guerrefroide-mur-berlin.webp',
           6: 'etats-unis/images/11s-pompiers-ground-zero.webp', 7: 'etats-unis/images/constit-we-the-people-2.webp',
           8: 'etats-unis/images/fede-capitole-texas-2.webp', 9: 'etats-unis/images/pres-nixon-depart-2.webp',
           10: 'etats-unis/images/congres-etat-union-2019.webp', 11: 'etats-unis/images/cour-salle-audience.webp',
           12: 'etats-unis/images/elec-file-brooklyn.webp', 13: 'etats-unis/images/argent-k-street.webp',
           14: 'etats-unis/images/vote-panneau-madison.webp', 15: 'etats-unis/images/polar-heros.webp', 16: 'etats-unis/images/relig-heros.webp',
           17: 'etats-unis/images/reve-americain-maison-tourbe.webp', 18: 'etats-unis/images/reve-americain-mere-migrante.webp',
           19: 'etats-unis/images/immigration-loi-1965.webp', 20: 'etats-unis/images/immigration-mur-tijuana.webp',
           21: 'etats-unis/images/minorites-torlino.webp', 22: 'etats-unis/images/droits-heros.webp', 23: 'etats-unis/images/blm-fresque.webp', 24: 'etats-unis/images/genre-heros.webp', 25: 'etats-unis/images/lgbt-heros.webp', 26: 'etats-unis/images/logement-heros.webp', 27: 'etats-unis/images/sante-heros.webp', 28: 'etats-unis/images/opio-heros.webp', 29: 'etats-unis/images/avort-heros.webp', 30: 'etats-unis/images/armes-heros.webp', 31: 'etats-unis/images/justice-heros.webp', 32: 'etats-unis/images/educ-heros.webp', 33: 'etats-unis/images/culture-heros.webp', 34: 'etats-unis/images/parole-heros.webp', 35: 'etats-unis/images/wall-heros.webp',
    36: 'etats-unis/images/douane-heros.webp',
    37: 'etats-unis/images/dette-heros.webp',
    38: 'etats-unis/images/gafam-heros.webp',
    39: 'etats-unis/images/reseaux-heros.webp',
    40: 'etats-unis/images/fausses-heros.webp',
    41: 'etats-unis/images/medias-heros.webp',
    42: 'etats-unis/images/ia-heros.webp',
    43: 'etats-unis/images/climat-heros.webp',
    44: 'etats-unis/images/energie-heros.webp',
    45: 'etats-unis/images/monde-heros.webp',
    46: 'etats-unis/images/chine-heros.webp',
    47: 'etats-unis/images/soft-heros.webp',
           29: ACT + 'abortion-usa-2026.webp',
           31: ACT + 'us-tennessee-execution-ratee-2026.webp', 32: ACT + 'us-cornell-jane-doe-2026.webp',
           34: ACT + 'pen-america-censorship.webp', 35: ACT + 'spacex-ipo-bourse-2026.webp',
           36: ACT + 'trump-tariffs-supreme-court.webp', 38: ACT + 'us-meta-amende-25-milliards-nouveau-mexique-2026.webp',
           39: ACT + 'tiktok-amende-400-millions-2026.webp', 42: ACT + 'trump-ai-summit-white-house-2026.webp',
           43: ACT + 'trump-climat-2026.webp', 44: ACT + 'us-vehicle-efficiency-standards-2026.webp',
           45: ACT + 'us-iraq-withdrawal-complete-2026.webp', 46: ACT + 'trump-xi-jinping-maison-blanche-2026.webp',
           47: ACT + 'bad-bunny-superbowl-2026.webp'},
    'uk': {1: 'royaume-uni/images/monarchie-jubile-victoria-1897.webp', 2: 'royaume-uni/images/revind-coalbrookdale-nuit.webp', 3: 'royaume-uni/images/thatcher-portrait-1983.webp', 4: 'royaume-uni/images/newlabour-blair-1997.webp',
           5: 'royaume-uni/images/systeme-westminster.webp', 6: 'royaume-uni/images/monarchie-buckingham-palace.webp',
           7: 'royaume-uni/images/systeme-lords.webp', 8: ACT + 'uk-local-elections-2026.webp',
           9: 'royaume-uni/images/ecosse-royal-mile.webp', 10: 'royaume-uni/images/galles-conwy.webp',
           11: 'royaume-uni/images/brexit-frontiere-belleek.webp', 12: 'royaume-uni/images/anglaise-kew-road-drapeaux.webp', 13: 'royaume-uni/images/brexit-foule-31-janvier-2020.webp',
           14: 'royaume-uni/images/global-yokosuka-2021.webp', 15: 'royaume-uni/images/special-windsor-2025.webp',
           16: 'royaume-uni/images/commonwealth-drapeaux-westminster.webp', 17: 'royaume-uni/images/memoire-rhodes-oriel.webp',
           18: 'royaume-uni/images/asile-heros.webp', 19: 'royaume-uni/images/racisme-carnaval.webp',
           20: 'royaume-uni/images/genre-fawcett.webp', 21: 'royaume-uni/images/trans-pride-londres-2023.webp', 22: 'royaume-uni/images/classes-harrow-1927.webp',
           23: 'royaume-uni/images/pauvrete-jarrow-1936.webp', 24: 'royaume-uni/images/welfare-affiche-beveridge-1944.webp',
           25: 'royaume-uni/images/logement-tentes-camden-2024.webp', 26: 'royaume-uni/images/nhs-affiche-1948.webp',
           27: 'royaume-uni/images/city-gherkin-eglise.webp', 28: 'royaume-uni/images/levelling-ange-du-nord.webp', 29: 'royaume-uni/images/medias-broadcasting-house.webp',
           30: ACT + 'uk-social-media-ban-under16-2026.webp', 31: ACT + 'uk-burnham-ia-point-de-bascule-cyberattaque-dwp-2026.webp',
           32: 'royaume-uni/images/pop-beatles-new-york.webp', 33: 'royaume-uni/images/climat-eolien-barrow.webp'},
    'ca': {1: 'canada/images/histoire-peres-confederation.webp', 2: 'canada/images/federalisme-chambre-des-communes.webp',
           3: 'canada/images/monarchie-charles-iii-senat-2025.webp', 4: ACT + 'canada-elections-partielles-carney-test-2026.webp',
           5: 'canada/images/quebec-chateau-frontenac.webp', 6: 'canada/images/autochtones-chandails-orange.webp',
           7: 'canada/images/immigration-pier-21.webp', 8: 'canada/images/sante-hopital-terrace.webp', 9: 'canada/images/logement-toronto-skyline.webp', 10: ACT + 'canada-lng-phase-2-pipeline-2026.webp',
           11: ACT + 'canada-incendies.webp', 12: 'canada/images/arctique-harry-dewolf-2021.webp',
           13: 'canada/images/etats-unis-pont-ambassador.webp'},
    'au': {1: 'australie/images/histoire-parlement-1901.webp', 2: 'australie/images/politique-whitlam-1975.webp', 3: 'australie/images/aborigenes-uluru.webp',
           4: 'australie/images/immigration-manus-2012.webp', 5: 'australie/images/multiculturalisme-cronulla-2005.webp',
           6: 'australie/images/logement-sydney-cbd.webp', 7: 'australie/images/societe-afl-grand-final-2017.webp', 8: 'australie/images/economie-paraburdoo.webp',
           9: 'australie/images/climat-fumee-sydney-2019.webp', 10: 'australie/images/chine-hmas-rankin.webp'},
    'ie': {1: 'irlande/images/famine-bridget-odonnel.webp', 2: 'irlande/images/independance-naissance-republique.webp', 3: 'irlande/images/brexit-frontiere-belleek.webp',
           4: 'irlande/images/reunification-cardiff.webp', 5: 'irlande/images/neutralite-soldats.webp', 6: 'irlande/images/celtic-spire.webp',
           7: 'irlande/images/eglise-heros.webp', 8: 'irlande/images/immigration-heros.webp', 9: 'irlande/images/logement-docklands.webp'},
}
# Position du cadrage (object-position) quand le sujet n'est pas au centre.
CADRAGE_EN = CADRAGE = {('us', 7): '50% 0%', ('us', 18): '50% 30%', ('us', 6): '50% 40%', ('us', 5): '50% 22%'}

# Grands sujets de l'année : fiches d'actualité (gratuites). La Coupe du monde est transversale : index seulement.
# L'intelligence artificielle et les questions de genre avaient été retirées le 6 décembre 2026 ; « L'IA sous pression » (19 décembre 2026)
# revient sous l'angle des événements de 2026 (cyberattaques, data centers, mineurs), pas de la régulation ni de la course (fiches de pays).
# Le plus récent en premier (les midterms, novembre 2026). Les 4 sujets ajoutés le 19 décembre 2026 sont à écrire (cartes data-avenir).
SUJETS_EN = SUJETS = [
    ('les-midterms-2026', 'ÉLECTION', 'Les midterms 2026', 'Les enjeux du scrutin du 3 novembre pour le Congrès.', ACT + 'us-midterms-democrats-congress-2026.webp', '#b58ae0'),
    ('l-ia-sous-pression', 'ENJEU', 'L’IA sous pression', 'Cyberattaques, data centers, mineurs : quand l’IA inquiète.', ACT + 'uk-burnham-ia-point-de-bascule-cyberattaque-dwp-2026.webp', '#8fd16a'),
    ('le-canada-de-carney-face-a-trump', 'ENJEU', 'Le Canada de Carney face à Trump', 'Libre-échange, nouvelle diplomatie, Alberta : comment le Canada se redéfinit.', ACT + 'canada-carney-trump-apec-shenzhen-accord-commercial-2026.webp', '#5fb0e8'),
    ('burnham-et-l-europe', 'POLITIQUE', 'Burnham et l’Europe', 'Un Premier ministre qui juge le Brexit perdant : vers un rapprochement ?', ACT + 'uk-burnham-retour-union-europeenne-2026.webp', '#b8c45a'),
    ('25-ans-apres-le-11-septembre', 'ANNIVERSAIRE', '25 ans après le 11 septembre', 'Mémoire et bilan de vingt-cinq ans de guerre contre la terreur.', ACT + '25-ans-11-septembre-2026.webp', '#e0525f'),
    ('les-250-ans-de-l-independance', 'ANNIVERSAIRE', 'Les 250 ans de l’indépendance', 'Les célébrations de 2026 et ce que l’on fête vraiment.', 'etats-unis/images/constitution-independence-hall.webp', '#6c9be0'),
    ('la-guerre-en-iran', 'CONFLIT', 'La guerre en Iran', 'Le Congrès peut-il arrêter une guerre lancée par le président ?', ACT + 'us-senat-pouvoirs-de-guerre-iran-2026.webp', '#e68a4a'),
    ('l-amerique-inabordable', 'ENJEU', 'L’Amérique inabordable', 'Logement, santé, études : pourquoi la vie est devenue chère.', ACT + 'fed-hausse-taux-iran-2026.webp', '#3fc0b8'),
    ('la-coupe-du-monde', 'ÉVÉNEMENT', 'La Coupe du monde 2026', 'Billets, villes hôtes, politique : ce que le tournoi dit des pays.', ACT + 'worldcup2026-prices.webp', '#d6b24a'),
]
# Sujet du moment rangé au début de la rangée de son thème (États-Unis).
SUJ_US = {'Histoire': [4, 5], 'Institutions': [0], 'Société': [7], 'Le monde': [6], 'Économie, numérique, climat': [1]}
# Autres pays : sujets du moment rangés au début de la rangée de leur thème.
SUJ_AUTRES = {('uk', 'Brexit et le monde'): [3], ('uk', 'Économie, médias, numérique'): [1], ('ca', 'Économie, environnement, monde'): [2]}
FAITES = {'le-soft-power', 'les-relations-avec-la-chine', 'la-politique-etrangere', 'l-energie', 'le-welfare-state-et-l-austerite', 'le-climat-et-la-politique', 'l-intelligence-artificielle', 'les-medias-et-la-polarisation', 'les-fausses-informations', 'les-reseaux-sociaux', 'les-geants-du-numerique-gafam', 'la-dette-publique', 'les-droits-de-douane', 'le-capitalisme-et-wall-street', 'la-liberte-d-expression', 'la-guerre-culturelle', 'black-lives-matter-et-les-violences-policieres', 'l-argent-en-politique-et-le-lobbying', 'l-avortement', 'l-ecosse-et-l-independance', 'l-education-et-les-universites', 'l-election-presidentielle-et-le-college-electoral', 'l-empire-britannique', 'l-ere-thatcher', 'l-esclavage-et-la-guerre-de-secession', 'l-identite-anglaise', 'l-immigration', 'l-immigration-et-l-asile', 'l-independance-et-les-peres-fondateurs', 'l-irlande-du-nord-et-la-frontiere', 'la-chambre-des-lords', 'la-constitution', 'la-cour-supreme', 'la-frontiere-avec-le-mexique', 'la-global-britain', 'la-guerre-froide', 'la-justice-penale', 'la-memoire-de-l-empire', 'la-monarchie', 'la-pauvrete-et-les-inegalites', 'la-polarisation-democrates-republicains', 'la-religion-et-la-politique', 'la-revolution-industrielle', 'la-city-et-l-economie', 'le-levelling-up', 'le-nhs', 'le-logement', 'la-pauvrete-et-le-cout-de-la-vie', 'l-education-et-le-systeme-de-classes', 'les-droits-trans-et-la-guerre-culturelle', 'le-racisme-et-le-multiculturalisme', 'la-segregation-jim-crow', 'la-special-relationship', 'le-11-septembre', 'le-brexit', 'le-commonwealth', 'le-congres', 'le-droit-de-vote-et-le-decoupage-des-circonscriptions', 'le-federalisme', 'le-logement-et-les-sans-abri', 'le-new-deal', 'le-pays-de-galles', 'le-reve-americain', 'le-systeme-de-sante', 'le-systeme-politique', 'les-armes-a-feu', 'les-droits-civiques', 'les-droits-lgbtq', 'les-inegalites-de-genre', 'les-minorites', 'les-opioides', 'les-partis-et-les-elections', 'les-pouvoirs-du-president', 'new-labour-et-tony-blair'}


def nbsp(t):
    return re.sub(r' ([?!:;»%])', ' \\1', t.replace('« ', '« '))


def slug(t):
    s = unicodedata.normalize('NFD', t.lower().replace('’', "'")).encode('ascii', 'ignore').decode()
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', s)).strip('-')


def attr(t):
    return escape(t, quote=True)


def carte(href, img, cadre, pastille, libre, titre, desc, couleurs, num=None):
    if img:
        im = f'<img src="{img}" alt="" loading="lazy" style="object-position:{cadre}">'
        cl = 'im'
    else:
        im = f'<span class="gros">{num}</span>' if num else ''
        cl = 'im sans'
    bad = '<span class="gr">GRATUITE</span>' if libre else f'<span class="lk" title="Premium">{DONNEES["lock"]}</span>'
    pst = f'<span class="pill">{pastille}</span>'
    return (f'<a class="cx-carte" href="{href}" data-t="{attr(titre.lower())}"><div class="{cl}" style="--g1:{couleurs[0]};--g2:{couleurs[1]}">{im}'
            f'<div class="g">{pst}</div><div class="d">{bad}</div></div>'
            f'<div class="tx"><h3>{nbsp(titre)}</h3><p>{nbsp(desc)}</p></div></a>')


def rangee(titre, nb, cartes):
    long_ = nb > 4
    fl = ('<span class="fl"><button type="button" class="pr" aria-label="Précédent">←</button>'
          '<button type="button" class="sv" aria-label="Suivant">→</button></span>') if long_ else ''
    return (f'<section class="cx-rangee"><div class="cx-rt"><div><h2>{nbsp(titre)}</h2><span class="n">{nb} FICHES</span></div>{fl}</div>'
            f'<div class="cx-cartes{" long" if long_ else ""}">{cartes}</div></section>')


def barre(prof, fil):
    r = '../' * prof
    liens = ''.join(f'<a href="{h}">{t}</a><i>/</i>' for t, h in fil[:-1])
    return (f'<nav class="barre sn sn-cours sn-{CFG["sn"]}">\n  <a class="logo sn-logo" href="{r}../../../index.html">ECG Prépa</a>\n'
            f'  <div class="ariane sn-fil" aria-label="Fil d\'Ariane">\n    <a href="{r}../../../index.html">Accueil</a><i>/</i>\n'
            f'    <a href="{r}../../index.html">2e année</a><i>/</i>\n    <a href="{r}../index.html">Langues</a><i>/</i>\n    {liens}<b>{fil[-1][0]}</b>\n  </div>\n'
            f'  <div class="nav-right"></div>\n</nav>')


def tete(titre, desc, prof, canon):
    r = '../' * (prof + 3)
    return f'''<!DOCTYPE html>
<html lang="fr" data-langue="{CFG['langue']}">
<head>
<script src="{r}auth.js"></script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{titre}</title>
<meta name="description" content="{attr(desc)}">
<link rel="canonical" href="https://ecg-prepa.fr/{canon}">
<link rel="stylesheet" href="{r}fonts/fonts.css">
<link rel="stylesheet" href="{'../' * prof}../commun/civilisation-express.css">
<link rel="stylesheet" href="{r}barre-section.css">
</head>
'''


SCRIPT = '''<script>
(function () {
  var d = document;
  d.querySelectorAll('.cx-rangee').forEach(function (r) {
    var c = r.querySelector('.cx-cartes'), p = r.querySelector('.pr'), s = r.querySelector('.sv');
    if (!p) return;
    function pas() { return c.clientWidth + 18; }
    p.onclick = function () { c.scrollBy({ left: -pas(), behavior: 'smooth' }); };
    s.onclick = function () { c.scrollBy({ left: pas(), behavior: 'smooth' }); };
  });
  var q = d.getElementById('cx-q'); if (!q) return;
  var liste = d.getElementById('cx-res'), tout = JSON.parse(d.getElementById('cx-fiches').textContent);
  function net(t) { return t.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g, ''); }
  q.addEventListener('input', function () {
    var v = net(q.value.trim());
    d.body.classList.toggle('cx-cherche', v.length > 0);
    d.querySelectorAll('.cx-rangee').forEach(function (r) {
      var n = 0;
      r.querySelectorAll('.cx-carte').forEach(function (a) {
        var ok = !v || net(a.getAttribute('data-t')).indexOf(v) > -1; a.style.display = ok ? '' : 'none'; if (ok) n++;
      });
      r.style.display = n ? '' : 'none';
    });
    if (!liste) return;
    if (!v) { liste.innerHTML = ''; return; }
    var rs = tout.filter(function (f) { return net(f.t).indexOf(v) > -1; }).slice(0, 12);
    liste.innerHTML = rs.length ? rs.map(function (f) { return '<a href="' + f.u + '"><b>' + f.t + '</b><span>' + f.p + '</span></a>'; }).join('') : '<p>Aucune fiche pour cette recherche.</p>';
  });
  d.addEventListener('keydown', function (e) { if (e.key === '/' && d.activeElement.tagName !== 'INPUT') { e.preventDefault(); q.focus(); } });
})();
</script>'''


def sujet_href(slg):
    return slg if slg.startswith('..') or slg.endswith('.html') else f'sujets/{slg}.html'


def fiches_pays(c):
    """[(groupe, [(n, titre, desc, href, img, cadre, libre)])] avec les sujets du moment (États-Unis)."""
    code = c['code']
    out = []
    for g in c['groupes']:
        lignes = []
        for i in CFG['suj_pays'].get((code, g['nom']), []):
            s = SUJETS[i]
            lignes.append(('ACTU', s[2], s[3], '../' + sujet_href(s[0]), s[4], '50% 40%', True, None))
        for n in g['fiches']:
            t = c['titres'][str(n)]
            img = IMAGES[code].get(n)
            lignes.append((f'{n:02d}', t, c['descr'][str(n)], f'{slug(t)}.html', img, CADRAGE.get((code, n), '50% 40%'), n == 1, n))
        out.append((g['nom'], lignes))
    return out


def page_pays(c):
    code = c['code']
    dos = DOSSIER[code]
    total = sum(len(g['fiches']) for g in c['groupes'])
    g1, g2 = c['couleurs']
    rows = ''
    for nom, lignes in fiches_pays(c):
        cartes = ''
        for pst, t, ds, href, img, cadre, libre, n in lignes:
            im = None if not img else ('../' + img)
            if href.startswith('../../../'):
                href = href  # sujet vers un article : déjà relatif à la langue
            cartes += carte(href, im, cadre, pst, libre, t, ds, c['couleurs'], pst if pst != 'ACTU' else None)
        rows += rangee(nom, len(lignes), cartes)
    first = CFG['une'].get(code, 1)
    t1 = c['titres'][str(first)]
    img1 = IMAGES[code].get(first)
    lab = 'NOUVELLE FICHE · LA PLUS RÉCENTE' if code in CFG['une'] else 'COMMENCER ICI · FICHE GRATUITE'
    bg = f'<img src="../{img1}" alt="" style="object-position:{CADRAGE.get((code, first), "50% 40%")}">' if img1 else ''
    nom_recherche = CFG['de'].get(code, c['nom'])
    fiches = [{'t': t, 'u': slug(t) + '.html', 'p': c['nom']} for t in c['titres'].values()]
    fil = [('Civilisation', '../index.html'), (c['nom'], '')]
    corps = f'''<body class="cx cx-pays">
{barre(1, fil)}
<main class="cx-in">
<div class="cx-banniere" style="--g1:{g1};--g2:{g2}"><div class="drap">{c['flag']}</div>
<div class="h"><span class="m">{c['label']}</span></div>
<div class="b"><span class="nb">{total}</span><div><h1>{c['nom']}</h1><p>{total} fiches de 5 minutes, rangées par grand thème.</p></div></div></div>
<div class="cx-recherche"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><input id="cx-q" type="search" placeholder="Chercher une fiche sur {nom_recherche}…" aria-label="Chercher une fiche" autocomplete="off"></div>
<a class="cx-une" href="{slug(t1)}.html"><div class="ph">{bg}</div><div class="vo"></div><div class="tt"><span class="m">{lab}</span><h2>{nbsp(t1)}</h2><span class="btn">Lire la fiche →</span></div></a>
{rows}
</main>
<script type="application/json" id="cx-fiches">{json.dumps(fiches, ensure_ascii=False)}</script>
{SCRIPT}
</body>
</html>
'''
    html = tete(f'{c["nom"]} · {CFG["titre"]}', f'{CFG["titre"]} : {total} fiches de 5 minutes sur {nom_recherche}, rangées par grand thème (histoire, institutions, société, économie).', 1, f'deuxieme_annee/langues/{CFG["langue"]}/{dos}/index.html') + corps
    open(os.path.join(BASE, dos, 'index.html'), 'w', encoding='utf-8').write(html)


def page_index():
    cs = DONNEES['countries']
    us = cs[0]
    # sujets du moment
    sj = ''
    for slg, tag, t, ds, img, ac in SUJETS:
        im = f'<img src="{img}" alt="" loading="lazy">' if img else ''
        fait = slg.startswith('..') or os.path.exists(os.path.join(BASE, sujet_href(slg)))
        sj += (f'<a class="cx-sujet" href="{sujet_href(slg)}"{"" if fait else " data-avenir"} style="--ac:{ac}" data-t="{attr(t.lower())}"><div class="im{"" if img else " sans"}" style="--g1:#2a2f3d;--g2:#12151c">{im}'
               f'</div><div class="tx"><h3>{nbsp(t)}</h3><p>{nbsp(ds)}</p><span class="v">Voir la fiche <b>→</b></span></div></a>')
    # à la une
    une = ''
    if CFG.get('une_index'):
        cu = CFG.get('une_code', 'us')  # pays de la dernière fiche faite
        n1 = CFG['une'][cu]
        t1 = next(c for c in cs if c['code'] == cu)['titres'][str(n1)]
        une = (f'<a class="cx-une cx-une-i" href="{DOSSIER[cu]}/{slug(t1)}.html"><div class="ph"><img src="{IMAGES[cu][n1]}" alt="" style="object-position:{CADRAGE.get((cu, n1), "50% 40%")}"></div><div class="vo"></div>'
               f'<div class="tt"><span class="m">À LA UNE · NOUVELLE FICHE</span><h2>{nbsp(t1)}</h2><p>{CFG["une_texte"]}</p><span class="btn">Lire la fiche →</span></div></a>')
    spans = CFG['spans']
    tiles = ''
    allf = []
    for c in cs:
        code = c['code']
        total = sum(len(g['fiches']) for g in c['groupes'])
        ordre = [n for g in c['groupes'] for n in g['fiches']]
        k = CFG['k'].get(code, 5)
        pv = ''.join(f'<div class="pv"><span>{n:02d}</span>{nbsp(c["titres"][str(n)])}</div>' for n in ordre[:k])
        for n in ordre:
            allf.append({'t': c['titres'][str(n)], 'u': f'{DOSSIER[code]}/{slug(c["titres"][str(n)])}.html', 'p': c['nom']})
        tiles += (f'<a class="cx-tuile s{spans.get(code, 4)}" href="{DOSSIER[code]}/index.html" style="--g1:{c["couleurs"][0]};--g2:{c["couleurs"][1]}"><div class="drap">{c["flag"]}</div>'
                  f'<div class="h"><span class="m">{c["label"]}</span><span class="m">{total} FICHES</span></div>'
                  f'<div class="b"><span class="nb">{total}</span><h2>{c["nom"]}</h2></div><div class="m pc">POUR COMMENCER</div><div class="pvs{" deux" if k > 5 else ""}">{pv}</div>'
                  f'<span class="btn">Voir les {total} fiches →</span></a>')
    for s in SUJETS:
        allf.append({'t': s[2], 'u': sujet_href(s[0]), 'p': 'Grand sujet de l\u2019année'})
    corps = f'''<body class="cx cx-index">
{barre(0, [('Civilisation', '')])}
<main class="cx-in">
<header class="cx-titre"><span class="m">{CFG['sur']}</span><h1>{CFG['titre']}</h1><p>Une fiche, un sujet, cinq minutes : les idées à retenir, les chiffres, les dates et le vocabulaire.</p></header>
<div class="cx-recherche"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><input id="cx-q" type="search" placeholder="Chercher un sujet…" aria-label="Chercher un sujet" autocomplete="off"></div>
<div id="cx-res" class="cx-res"></div>
<section class="cx-rangee cx-sujets" id="sujets"><div class="cx-rt"><div><span class="m or">L'ACTUALITÉ QUI PEUT TOMBER AU CONCOURS</span><h2>Les grands sujets de l’année</h2></div><span class="fl"><button type="button" class="pr" aria-label="Précédent">←</button><button type="button" class="sv" aria-label="Suivant">→</button></span></div><div class="cx-cartes long">{sj}</div></section>
{une}
<section class="cx-pays"><span class="m or">LES FICHES PAR PAYS</span><div class="cx-bento">{tiles}</div></section>
</main>
<script type="application/json" id="cx-fiches">{json.dumps(allf, ensure_ascii=False)}</script>
{SCRIPT}
</body>
</html>
'''
    html = tete(f'{CFG["titre"]} · {CFG["matiere"]} 2e année', CFG['desc_index'], 0, f'deuxieme_annee/langues/{CFG["langue"]}/index.html') + corps
    open(os.path.join(BASE, 'index.html'), 'w', encoding='utf-8').write(html)


def configurer(nom):
    global BASE, DONNEES, DOSSIER, IMAGES, SUJETS, CADRAGE, CFG
    if nom == 'anglais':
        BASE = os.path.join(RACINE, 'deuxieme_annee', 'langues', 'anglais')
        DONNEES = DONNEES_EN
        DOSSIER, IMAGES, SUJETS, CADRAGE = DOSSIER_EN, IMAGES_EN, SUJETS_EN, CADRAGE_EN
        CFG = dict(langue='anglais', sn='anglais', matiere='Anglais', sur='ANGLAIS · 2E ANNÉE', titre='Civilisation anglophone',
                   suj_pays={**{('us', k): v for k, v in SUJ_US.items()}, **SUJ_AUTRES}, une={'us': 47, 'uk': 28, 'ca': 13, 'au': 10, 'ie': 9}, une_index=True,
                   # une_code : pays de la dernière fiche faite, « À la une » de l'index (une_texte décrit cette fiche).
                   une_code='ie',
                   une_texte='Six chapitres et dix mots pour comprendre la crise du logement en Irlande : la pénurie, le record de construction de 2025, les loyers et les sans-abri.',
                   de={'us': 'les États-Unis'}, spans={'us': 7, 'uk': 5, 'ca': 4, 'au': 4, 'ie': 4}, k={'us': 6, 'uk': 4},
                   desc_index='Civilisation anglophone : des fiches de 5 minutes sur les États-Unis, le Royaume-Uni, le Canada, l\u2019Australie et l\u2019Irlande, et les grands sujets de l\u2019année pour l\u2019épreuve d\u2019anglais.')
    elif nom == 'allemand':
        import allemand as E
        BASE = os.path.join(RACINE, 'deuxieme_annee', 'langues', 'allemand')
        DONNEES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'donnees-allemand.json'), encoding='utf-8'))
        DOSSIER, IMAGES, SUJETS, CADRAGE = E.DOSSIER, E.IMAGES, E.SUJETS, {}
        CFG = dict(langue='allemand', sn='allemand', matiere='Allemand', sur='ALLEMAND · 2E ANNÉE', titre='Civilisation germanophone',
                   suj_pays=E.SUJ_PAYS, une={}, une_index=False, de=E.DE, spans=E.SPANS, k=E.K,
                   desc_index='Civilisation germanophone : des fiches de 5 minutes sur l\u2019Allemagne, l\u2019Autriche et la Suisse, et les grands sujets de l\u2019année pour l\u2019épreuve d\u2019allemand.')
    else:
        import espagnol as E
        BASE = os.path.join(RACINE, 'deuxieme_annee', 'langues', 'espagnol')
        DONNEES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'donnees-espagnol.json'), encoding='utf-8'))
        DOSSIER, IMAGES, SUJETS, CADRAGE = E.DOSSIER, E.IMAGES, E.SUJETS, getattr(E, 'CADRAGE', {})
        CFG = dict(langue='espagnol', sn='espagnol', matiere='Espagnol', sur='ESPAGNOL · 2E ANNÉE', titre='Civilisation hispanophone',
                   suj_pays=E.SUJ_PAYS, une={'es': 26, 'mx': 11, 'cu': 9, 'ar': 9, 'cl': 10, 've': 9, 'co': 5, 'pe': 5, 'bo': 3}, une_index=False, de=E.DE, spans=E.SPANS, k=E.K,
                   desc_index='Civilisation hispanophone : des fiches de 5 minutes sur l\u2019Espagne, le Mexique, Cuba, l\u2019Argentine et le Chili, et les grands sujets de l\u2019année pour l\u2019épreuve d\u2019espagnol.')


def ecrire(nom):
    configurer(nom)
    for c in DONNEES['countries']:
        os.makedirs(os.path.join(BASE, DOSSIER[c['code']]), exist_ok=True)
        page_pays(c)
    page_index()


if __name__ == '__main__':
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    for nom in (sys.argv[1:] or ['anglais', 'espagnol', 'allemand']):
        ecrire(nom)
    print('pages écrites')
