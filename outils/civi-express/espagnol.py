#!/usr/bin/env python3
"""Données de la civilisation hispanophone (listes validées le 6 décembre 2026).
`python3 outils/civi-express/espagnol.py` écrit donnees-espagnol.json, lu par pages.py."""
import json
import os

AIDE = os.path.dirname(os.path.abspath(__file__))
ACT = '../../../actualites/es/images/'
DOSSIER = {'es': 'Espagne', 'mx': 'Mexique', 'cu': 'Cuba', 'ar': 'Argentine', 'cl': 'Chili'}
DE = {'es': "l'Espagne", 'mx': 'le Mexique', 'cu': 'Cuba', 'ar': "l'Argentine", 'cl': 'le Chili'}
SPANS = {'es': 7, 'mx': 5, 'cu': 4, 'ar': 4, 'cl': 4}
K = {'es': 6, 'mx': 4}
COULEURS = {'es': ['#b3202e', '#6a0f19'], 'mx': ['#1f7a4d', '#0d4a2e'], 'cu': ['#2b4ea0', '#14286a'],
            'ar': ['#3d8fcf', '#1d5f9a'], 'cl': ['#d9822b', '#8a4a0f']}


def st5(cx, cy, r, f='#fff'):
    import math
    p = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * .4
        a = math.pi * i / 5 - math.pi / 2
        p.append(f'{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}')
    return f'<polygon points="{" ".join(p)}" fill="{f}"/>'


def drapeau(code):
    v = 'preserveAspectRatio="xMidYMid slice" width="100%" height="100%"'
    if code == 'es':
        return f'<svg viewBox="0 0 30 20" {v}><rect width="30" height="20" fill="#AA151B"/><rect y="5" width="30" height="10" fill="#F1BF00"/></svg>'
    if code == 'mx':
        return f'<svg viewBox="0 0 30 20" {v}><rect width="10" height="20" fill="#006847"/><rect x="10" width="10" height="20" fill="#fff"/><rect x="20" width="10" height="20" fill="#CE1126"/><circle cx="15" cy="10" r="2.6" fill="#8c6a2b"/></svg>'
    if code == 'cu':
        bandes = ''.join(f'<rect y="{i * 4}" width="30" height="4" fill="{"#002A8F" if i % 2 == 0 else "#fff"}"/>' for i in range(5))
        return f'<svg viewBox="0 0 30 20" {v}>{bandes}<polygon points="0,0 13,10 0,20" fill="#CF142B"/>{st5(4.3, 10, 2.6)}</svg>'
    if code == 'ar':
        return f'<svg viewBox="0 0 30 20" {v}><rect width="30" height="20" fill="#74ACDF"/><rect y="6.7" width="30" height="6.6" fill="#fff"/><circle cx="15" cy="10" r="2.1" fill="#F6B40E"/></svg>'
    return f'<svg viewBox="0 0 30 20" {v}><rect width="30" height="20" fill="#fff"/><rect y="10" width="30" height="10" fill="#D52B1E"/><rect width="10" height="10" fill="#0039A6"/>{st5(5, 5, 2.8)}</svg>'


PAYS = [
    ('es', 'Espagne', 'ES', [
        ('Histoire', [
            (1, "La Reconquista, l'Empire et le Siècle d'or", "De Grenade à l'Amérique : comment l'Espagne est devenue une puissance mondiale."),
            (2, "La guerre civile", "1936-1939 : un pays coupé en deux et une guerre qui marque encore les mémoires."),
            (3, "Le franquisme", "Quarante ans de dictature : le régime, ses piliers et ses héritages."),
            (4, "La Transition démocratique", "Comment l'Espagne est passée de la dictature à la démocratie."),
            (5, "La mémoire historique", "Fosses communes, lois de mémoire : un passé qui divise toujours."),
        ]),
        ('Institutions', [
            (6, "Le système politique", "Cortès, gouvernement, investiture : comment fonctionne le pouvoir."),
            (7, "La monarchie", "Un roi qui règne sans gouverner, dans une démocratie parlementaire."),
            (8, "Les communautés autonomes", "Un État décentralisé, des compétences partagées et des tensions."),
            (9, "Les partis et la fragmentation politique", "La fin du bipartisme et l'art des coalitions."),
            (10, "La corruption politique", "Affaires, procès et perte de confiance dans les institutions."),
        ]),
        ('Territoires', [
            (11, "Le nationalisme catalan", "De la Diada au référendum de 2017 : une crise qui continue."),
            (12, "Le Pays basque et l'ETA", "Des années de violence à la fin de l'organisation armée."),
            (13, "Les langues de l'Espagne", "Castillan, catalan, basque, galicien : une pluralité à gérer."),
            (14, "L'España vaciada", "Villages qui se vident : le défi de la population rurale."),
        ]),
        ('Société', [
            (15, "L'immigration", "D'un pays d'émigration à un pays d'accueil : la politique migratoire."),
            (16, "Ceuta, Melilla et le Maroc", "Deux villes espagnoles en Afrique, au cœur des relations avec Rabat."),
            (17, "Le féminisme et les violences de genre", "Un mouvement massif et une loi pionnière contre les violences."),
            (18, "Vox et l'extrême droite", "L'arrivée d'une droite radicale dans un paysage longtemps épargné."),
            (19, "Le chômage des jeunes", "Un des taux les plus élevés d'Europe et une génération qui s'expatrie."),
            (20, "Le logement et le tourisme de masse", "Loyers, locations touristiques et colère dans les grandes villes."),
        ]),
        ('Économie, climat, monde', [
            (21, "La crise de 2008", "L'éclatement de la bulle immobilière et ses conséquences sociales."),
            (22, "Le modèle économique", "Tourisme, agriculture, énergies renouvelables : sur quoi repose le pays."),
            (23, "La sécheresse et le climat", "Un pays exposé : eau, incendies et inondations."),
            (24, "Gibraltar", "Un rocher britannique, un contentieux vieux de trois siècles."),
            (25, "Les liens avec l'Amérique latine", "Langue, histoire, migrations : une relation singulière."),
            (26, "L'Espagne et l'Union européenne", "Quarante ans d'intégration : ce que l'Europe a changé."),
        ]),
    ]),
    ('mx', 'Mexique', 'MX', [
        ('Histoire', [
            (1, "L'histoire du Mexique", "Des Aztèques à la République : les grandes étapes."),
            (2, "L'héritage précolombien et le métissage", "Une identité nationale bâtie sur le mélange des peuples."),
            (3, "La révolution mexicaine", "1910-1920 : une révolution qui a façonné l'État moderne."),
            (4, "Le PRI et la « dictature parfaite »", "Soixante-dix ans d'un parti unique qui ne disait pas son nom."),
        ]),
        ('Société', [
            (5, "Le zapatisme et les peuples indigènes", "Le soulèvement de 1994 et la question indigène."),
            (6, "Le narcotrafic et la guerre des cartels", "Violence, corruption et réponse de l'État."),
            (7, "Les féminicides", "Une violence de genre devenue un enjeu national."),
            (8, "L'art et la culture mexicaine", "Muralisme, Frida Kahlo, fêtes : un rayonnement mondial."),
        ]),
        ('Politique et monde', [
            (9, "AMLO, Sheinbaum et la « quatrième transformation »", "Un projet politique, de López Obrador à sa successeure."),
            (10, "La frontière avec les États-Unis et le T-MEC", "Commerce, migrations et dépendance du grand voisin."),
            (11, "La migration et la diaspora", "Des millions de Mexicains aux États-Unis et ce qu'ils représentent."),
        ]),
    ]),
    ('cu', 'Cuba', 'CU', [
        ('Histoire', [
            (1, "L'histoire de Cuba", "De la colonie espagnole à l'indépendance."),
            (2, "La révolution cubaine", "1959 : la chute de Batista et l'arrivée de Castro."),
            (3, "Fidel Castro et le régime cubain", "Un système à parti unique et son fondateur."),
        ]),
        ('Régime et société', [
            (4, "La dissidence et la répression", "Opposants, prisonniers politiques et contrôle de la société."),
            (5, "L'émigration cubaine", "Des vagues de départs, de Miami aux radeaux."),
            (6, "Raúl Castro, Díaz-Canel et les réformes", "Des ouvertures économiques prudentes."),
        ]),
        ('Économie et monde', [
            (7, "L'embargo américain", "Plus de soixante ans de sanctions et leurs effets."),
            (8, "L'économie cubaine et le « periodo especial »", "La crise des années 1990 et ses séquelles."),
            (9, "Cuba aujourd'hui", "Entre ouverture et statu quo : où en est le pays."),
        ]),
    ]),
    ('ar', 'Argentine', 'AR', [
        ('Histoire', [
            (1, "L'histoire de l'Argentine", "De l'indépendance aux crises du XXe siècle."),
            (2, "Le péronisme", "Un mouvement qui structure la politique depuis 1945."),
            (3, "La dictature militaire et la guerre des Malouines", "1976-1983 : terreur d'État, défaite et retour à la démocratie."),
        ]),
        ('Société', [
            (4, "Les Mères et Grands-Mères de la place de Mai", "Un combat pour la vérité sur les disparus."),
            (5, "Les inégalités sociales et les villas miseria", "Pauvreté et fractures dans un pays riche."),
            (6, "Les droits des femmes", "Ni una menos, avortement légal : un mouvement puissant."),
        ]),
        ('Économie et politique', [
            (7, "Les crises économiques et la dette", "Inflation, défauts et recours au FMI."),
            (8, "Javier Milei et la rupture libertarienne", "Une thérapie de choc pour un pays épuisé."),
            (9, "Le Brésil et le Mercosur", "Le voisin, le partenaire commercial et le rival."),
        ]),
    ]),
    ('cl', 'Chili', 'CL', [
        ('Histoire', [
            (1, "L'histoire du Chili", "De l'indépendance à la fin du XXe siècle."),
            (2, "Salvador Allende et la voie chilienne", "Une expérience socialiste par les urnes."),
            (3, "Le coup d'État et la dictature de Pinochet", "1973-1990 : répression, exil et héritage."),
        ]),
        ('Économie et société', [
            (4, "Le modèle économique néolibéral", "Un laboratoire des réformes de marché."),
            (5, "Les inégalités sociales", "Un pays en croissance et des écarts persistants."),
            (6, "L'estallido social de 2019", "Le soulèvement qui a remis le pacte social en question."),
            (7, "Le peuple mapuche", "Terres, revendications et conflits."),
        ]),
        ('Politique', [
            (8, "La transition démocratique", "Du plébiscite de 1988 à la démocratie."),
            (9, "Le processus constitutionnel", "Deux projets de constitution rejetés par référendum."),
            (10, "De Boric à Kast : l'alternance", "Un jeune président de gauche, puis la victoire de la droite."),
        ]),
    ]),
]

IMAGES = {
    'es': {1: 'Espagne/images/histoire-rendition-grenade.webp', 2: 'Espagne/images/franquisme-guernica-1937.webp',
           3: 'Espagne/images/franquisme-franco-juan-carlos.webp', 4: 'Espagne/images/transition-suarez-1977.webp',
           5: 'Espagne/images/memoire-exhumation-armh.webp', 6: 'Espagne/images/fragmentation-investiture-2023.webp',
           7: 'Espagne/images/monarchie-proclamation-2014.webp', 8: 'Espagne/images/autonomies-carte.webp',
           9: 'Espagne/images/fragmentation-podemos-2015.webp', 10: 'Espagne/images/corruption-audiencia-nacional.webp',
           11: 'Espagne/images/catalanisme-referendum-1o.webp', 12: 'Espagne/images/eta-hommage-miguel-angel-blanco.webp',
           14: 'Espagne/images/despoblacion-teruel-torico.webp', 15: 'Espagne/images/immigration-arguineguin-2021.webp',
           16: 'Espagne/images/ceuta-melilla-valla.webp', 17: 'Espagne/images/feminisme-8m-2018-madrid.webp',
           18: 'Espagne/images/vox-vistalegre-2018.webp', 19: 'Espagne/images/chomage-15m-democracia-real.webp',
           20: 'Espagne/images/tourisme-benidorm-2026.webp', 21: 'Espagne/images/crise-bankia-pintada.webp',
           22: 'Espagne/images/immigration-almeria-serres.webp', 23: 'Espagne/images/climat-sau-embalse.webp',
           24: 'Espagne/images/gibraltar-roca-levante.webp', 25: 'Espagne/images/america-cumbre-iberoamericana.webp'},
    'mx': {1: ACT + 'mexique-grito-independencia.webp', 6: ACT + 'mx-chapo-isidro-arrestation-2026.webp'},
    'cu': {9: ACT + 'cu-oms-tedros-visite-la-havane-2026.webp'},
    'ar': {3: 'Argentine/images/juicio-juntas.webp', 4: 'Argentine/images/madre-plaza-de-mayo.webp',
           8: ACT + 'ar-tesla-arrivee-argentine-milei-musk-2026.webp'},
    'cl': {},
}
# (adresse relative à espagnol/, étiquette, titre, description, image, couleur)
SUJETS = [
    ('../../../actualites/es/articles/espagne-elections-legislatives-29n-droite-majorite-2026.html', 'ÉLECTION', 'Les législatives du 29-N en Espagne', 'Le PP de Feijóo et Vox dépassent la majorité absolue.', ACT + 'espagne-elections-legislatives-29n-droite-majorite-2026.webp', '#e0525f'),
    ('../../../actualites/es/articles/ar-malvinas-sea-lion-tribunal-mar-2026.html', 'CONFLIT', 'Les Malouines et le projet Sea Lion', 'Le Tribunal du droit de la mer rejette la demande argentine.', ACT + 'ar-malvinas-sea-lion-tribunal-mar-2026.webp', '#6c9be0'),
    ('../../../actualites/es/articles/latam-25n-feminicides-cepal-2026.html', 'SOCIÉTÉ', 'Le 25-N et les féminicides', 'Des marches dans toute l’Amérique latine, 24 victimes par jour selon la CEPAL.', ACT + 'latam-25n-feminicides-cepal-2026.webp', '#b58ae0'),
    ('../../../actualites/es/articles/cu-oms-tedros-visite-la-havane-2026.html', 'CRISE', 'Cuba en pleine crise', 'Le directeur de l’OMS visite des hôpitaux pédiatriques de La Havane.', ACT + 'cu-oms-tedros-visite-la-havane-2026.webp', '#e68a4a'),
    ('../../../actualites/es/articles/el-salvador-bukele-candidature-troisieme-mandat-2027.html', 'ÉLECTION', 'Bukele vise un troisième mandat', 'Sa candidature pour 2027 relance le débat sur le modèle sécuritaire.', ACT + 'el-salvador-bukele-candidature-troisieme-mandat-2027.webp', '#3fc0b8'),
    ('../../../actualites/es/articles/ve-negociaciones-chavismo-oposicion-cuarta-fase-2026.html', 'DIPLOMATIE', 'Venezuela : le dialogue', 'Quatrième ronde : huit accords, mais pas de date d’élection.', ACT + 've-negociaciones-chavismo-oposicion-cuarta-fase-2026.webp', '#d6b24a'),
    ('../../../actualites/es/articles/mx-chapo-isidro-arrestation-2026.html', 'SÉCURITÉ', 'L’arrestation de « Chapo Isidro »', 'L’armée capture l’un des dix fugitifs les plus recherchés du FBI.', ACT + 'mx-chapo-isidro-arrestation-2026.webp', '#5fb0e8'),
    ('../../../actualites/es/articles/co-diez-anos-acuerdo-de-paz-2026.html', 'ANNIVERSAIRE', 'Dix ans après l’accord de paix', 'En Colombie, une paix avec les FARC toujours inachevée.', ACT + 'co-diez-anos-acuerdo-de-paz-2026.webp', '#d77bb0'),
]
SUJ_PAYS = {('es', 'Institutions'): [0], ('ar', 'Histoire'): [1], ('cu', 'Économie et monde'): [3], ('mx', 'Société'): [6]}


def donnees():
    lock = json.load(open(os.path.join(AIDE, 'donnees.json'), encoding='utf-8'))['lock']
    out = {'countries': [], 'lock': lock}
    for code, nom, label, groupes in PAYS:
        titres, descr, gr = {}, {}, []
        for g, L in groupes:
            gr.append({'nom': g, 'fiches': [n for n, t, d in L]})
            for n, t, d in L:
                titres[str(n)] = t
                descr[str(n)] = d
        out['countries'].append(dict(code=code, nom=nom, label=label, couleurs=COULEURS[code], flag=drapeau(code), groupes=gr, titres=titres, descr=descr))
    return out


if __name__ == '__main__':
    json.dump(donnees(), open(os.path.join(AIDE, 'donnees-espagnol.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('donnees-espagnol.json écrit')
