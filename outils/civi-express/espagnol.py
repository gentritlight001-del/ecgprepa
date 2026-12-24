#!/usr/bin/env python3
"""Données de la civilisation hispanophone (listes validées le 6 décembre 2026).
`python3 outils/civi-express/espagnol.py` écrit donnees-espagnol.json, lu par pages.py."""
import json
import os

AIDE = os.path.dirname(os.path.abspath(__file__))
ACT = '../../../actualites/es/images/'
DOSSIER = {'es': 'Espagne', 'mx': 'Mexique', 'cu': 'Cuba', 'ar': 'Argentine', 'cl': 'Chili',
           've': 'Venezuela', 'co': 'Colombie', 'pe': 'Perou', 'bo': 'Bolivie', 'gt': 'Guatemala', 'ni': 'Nicaragua',
           'do': 'Republique-dominicaine', 'ec': 'Equateur', 'uy': 'Uruguay', 'py': 'Paraguay', 'cr': 'Costa-Rica',
           'pa': 'Panama', 'hn': 'Honduras', 'sv': 'Salvador'}
DE = {'es': "l'Espagne", 'mx': 'le Mexique', 'cu': 'Cuba', 'ar': "l'Argentine", 'cl': 'le Chili'}
SPANS = {'es': 7, 'mx': 5, 'cu': 4, 'ar': 4, 'cl': 4, 'hn': 6, 'sv': 6}
K = {'es': 6, 'mx': 4}
COULEURS = {'es': ['#b3202e', '#6a0f19'], 'mx': ['#1f7a4d', '#0d4a2e'], 'cu': ['#2b4ea0', '#14286a'],
            'ar': ['#3d8fcf', '#1d5f9a'], 'cl': ['#d9822b', '#8a4a0f'],
            've': ['#c9a21c', '#7a5a08'], 'co': ['#d8b020', '#1f3f8f'], 'pe': ['#c0282d', '#6f1118'],
            'bo': ['#2f8f4e', '#a8202a'], 'gt': ['#4f9fd6', '#245f8f'], 'ni': ['#2a6fb8', '#102f66'],
            'do': ['#2c4a9a', '#a3202b'], 'ec': ['#e0b020', '#a02830'], 'uy': ['#5aa0d8', '#1e4f8a'],
            'py': ['#c0282d', '#1f3f8f'], 'cr': ['#1f4e96', '#b3202e'], 'pa': ['#2a5aa8', '#a3202b'],
            'hn': ['#2f7fc0', '#143f78'], 'sv': ['#2a62b0', '#0f3470']}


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
    if code == 've':
        pts = ''.join(f'<circle cx="{15 + 7.5 * __import__("math").cos(__import__("math").pi * (1 - i / 7) )}" cy="{10.6 - 5 * __import__("math").sin(__import__("math").pi * (i / 7))}" r=".55" fill="#fff"/>' for i in range(8))
        return f'<svg viewBox="0 0 30 20" {v}><rect width="30" height="6.7" fill="#FFCC00"/><rect y="6.7" width="30" height="6.6" fill="#00247D"/><rect y="13.3" width="30" height="6.7" fill="#CF142B"/>{pts}</svg>'
    if code in ('co', 'ec'):
        return f'<svg viewBox="0 0 30 20" {v}><rect width="30" height="10" fill="#FCD116"/><rect y="10" width="30" height="5" fill="#003893"/><rect y="15" width="30" height="5" fill="#CE1126"/></svg>'
    if code == 'pe':
        return f'<svg viewBox="0 0 30 20" {v}><rect width="30" height="20" fill="#D91023"/><rect x="10" width="10" height="20" fill="#fff"/></svg>'
    if code == 'bo':
        return f'<svg viewBox="0 0 30 20" {v}><rect width="30" height="6.7" fill="#D52B1E"/><rect y="6.7" width="30" height="6.6" fill="#F9E300"/><rect y="13.3" width="30" height="6.7" fill="#007934"/></svg>'
    if code == 'gt':
        return f'<svg viewBox="0 0 30 20" {v}><rect width="30" height="20" fill="#4997D0"/><rect x="10" width="10" height="20" fill="#fff"/><circle cx="15" cy="10" r="2.3" fill="#9aa86a"/></svg>'
    if code in ('ni', 'sv', 'hn'):
        extra = ''
        if code == 'hn':
            extra = st5(15, 10, 1.3, '#0073CF') + st5(11.5, 8.6, 1, '#0073CF') + st5(18.5, 8.6, 1, '#0073CF') + st5(11.5, 11.6, 1, '#0073CF') + st5(18.5, 11.6, 1, '#0073CF')
        elif code == 'ni':
            extra = '<circle cx="15" cy="10" r="2.2" fill="#c8b04a"/>'
        else:
            extra = '<circle cx="15" cy="10" r="2.2" fill="#8aa66a"/>'
        cb = '#0073CF' if code == 'hn' else '#0F47AF' if code == 'sv' else '#0067C6'
        return f'<svg viewBox="0 0 30 20" {v}><rect width="30" height="20" fill="{cb}"/><rect y="6.7" width="30" height="6.6" fill="#fff"/>{extra}</svg>'
    if code == 'do':
        return f'<svg viewBox="0 0 30 20" {v}><rect width="30" height="20" fill="#fff"/><rect width="13" height="8.5" fill="#002D62"/><rect x="17" width="13" height="8.5" fill="#CE1126"/><rect y="11.5" width="13" height="8.5" fill="#CE1126"/><rect x="17" y="11.5" width="13" height="8.5" fill="#002D62"/></svg>'
    if code == 'uy':
        r = ''.join(f'<rect y="{i * 20 / 9:.2f}" width="30" height="{20 / 9:.2f}" fill="{"#0038A8" if i % 2 else "#fff"}"/>' for i in range(9))
        return f'<svg viewBox="0 0 30 20" {v}>{r}<rect width="11" height="11.1" fill="#fff"/><circle cx="5.5" cy="5.5" r="2.4" fill="#FCD116"/></svg>'
    if code == 'py':
        return f'<svg viewBox="0 0 30 20" {v}><rect width="30" height="6.7" fill="#D52B1E"/><rect y="6.7" width="30" height="6.6" fill="#fff"/><rect y="13.3" width="30" height="6.7" fill="#0038A8"/><circle cx="15" cy="10" r="1.9" fill="none" stroke="#6a8a3a" stroke-width=".5"/></svg>'
    if code == 'cr':
        return f'<svg viewBox="0 0 30 20" {v}><rect width="30" height="20" fill="#002B7F"/><rect y="3.3" width="30" height="13.4" fill="#fff"/><rect y="6.7" width="30" height="6.6" fill="#CE1126"/></svg>'
    if code == 'pa':
        return f'<svg viewBox="0 0 30 20" {v}><rect width="30" height="20" fill="#fff"/><rect x="15" width="15" height="10" fill="#D21034"/><rect y="10" width="15" height="10" fill="#005293"/>{st5(7.5, 5, 2.6, "#005293")}{st5(22.5, 15, 2.6, "#D21034")}</svg>'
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
    ('ve', 'Venezuela', 'VE', [
        ('Histoire', [
            (1, "L'histoire du Venezuela", "De Bolívar au XXe siècle : l'indépendance, puis le pays du pétrole."),
            (2, 'Le chavisme et Hugo Chávez', 'La « révolution bolivarienne » et le culte de son chef.'),
            (3, 'Le pétrole et la rente pétrolière', 'Une richesse immense qui a rendu tout le pays dépendant.'),
        ]),
        ('Pouvoir et opposition', [
            (4, 'Nicolás Maduro et la dérive autoritaire', 'Du successeur de Chávez au pouvoir sans partage.'),
            (5, 'Répression, élections contestées et opposition', 'Scrutins controversés et opposants sous pression.'),
            (6, 'Le Venezuela après Maduro', "Dialogue, retour de l'opposition et avenir du pouvoir."),
        ]),
        ('Crise et monde', [
            (7, "La crise économique et l'hyperinflation", 'Effondrement de la production, des salaires et de la monnaie.'),
            (8, 'La crise migratoire vénézuélienne', "Des millions de départs : l'un des plus grands exodes du continent."),
            (9, "Les sanctions internationales et l'isolement", "Sanctions américaines et pétrole : un pays à l'écart."),
        ]),
    ]),
    ('co', 'Colombie', 'CO', [
        ('Conflit et paix', [
            (1, 'Le conflit armé et les FARC', "Plus d'un demi-siècle de guérilla, de paramilitaires et de violence."),
            (2, 'Le narcotrafic, d’Escobar à aujourd’hui', 'La cocaïne, les cartels et la guerre contre la drogue.'),
            (3, 'La paix de 2016 et la violence qui persiste', 'Un accord historique, des groupes armés toujours actifs.'),
        ]),
        ('Politique', [
            (4, 'Petro, le premier gouvernement de gauche', 'Une alternance historique et ses réformes contestées.'),
            (5, 'Le virage à droite de 2026', 'La sécurité redevient la priorité, l’alliance avec Washington aussi.'),
        ]),
    ]),
    ('pe', 'Pérou', 'PE', [
        ('Violence et pouvoir', [
            (1, 'Le Sentier lumineux', 'Vingt ans de guerre interne et des dizaines de milliers de morts.'),
            (2, 'Le fujimorisme', 'Un nom, deux présidences et une famille au cœur de la vie politique.'),
            (3, 'L’instabilité politique', 'Présidents destitués, Congrès tout-puissant et rue en colère.'),
        ]),
        ('Société et économie', [
            (4, 'Les inégalités entre côte, Andes et Amazonie', 'Trois Pérou qui se parlent peu.'),
            (5, 'Le cuivre, les mines et la Chine', 'Une richesse minière, des conflits locaux et le port de Chancay.'),
        ]),
    ]),
    ('bo', 'Bolivie', 'BO', [
        ('Politique et ressources', [
            (1, 'Evo Morales et les peuples indigènes', 'Le premier président indigène et la refondation du pays.'),
            (2, 'Le gaz et le lithium', 'Des ressources stratégiques et la question de leur contrôle.'),
            (3, 'La fin du MAS et le retour de la droite', "Après vingt ans de domination, l'alternance."),
        ]),
    ]),
    ('ec', 'Équateur', 'EC', [
        ('Politique et société', [
            (1, 'Correa et la « révolution citoyenne »', 'Dix ans de pouvoir et un héritage qui divise.'),
            (2, 'La violence, les gangs et Noboa', "De l'un des pays les plus sûrs à l'un des plus violents."),
            (3, 'Le pétrole, l’Amazonie et les indigènes', 'Yasuní, extraction et mobilisations indigènes.'),
        ]),
    ]),
    ('gt', 'Guatemala', 'GT', [
        ('Histoire et société', [
            (1, 'La guerre civile et le génocide maya', 'Trente-six ans de conflit et des massacres de civils.'),
            (2, 'La corruption et Arévalo', 'Une démocratie que des élites corrompues ont tenté de bloquer.'),
            (3, 'La migration vers les États-Unis', 'Pauvreté, violence et départs massifs.'),
        ]),
    ]),
    ('sv', 'Salvador', 'SV', [
        ('Violence et pouvoir', [
            (1, 'La guerre civile du Salvador', 'Douze ans de conflit et les accords de 1992.'),
            (2, 'Les maras', 'MS-13 et Barrio 18 : des gangs qui tenaient des quartiers entiers.'),
            (3, 'Bukele et le modèle sécuritaire', 'Une répression massive qui fait chuter les homicides.'),
        ]),
    ]),
    ('do', 'République dominicaine', 'DO', [
        ('Société et économie', [
            (1, 'Haïti et la frontière', 'Une île, deux pays et un mur en construction.'),
            (2, 'Le tourisme et la croissance', "L'une des économies les plus dynamiques des Caraïbes."),
            (3, 'La diaspora dominicaine', 'Des millions de Dominicains à l’étranger et leurs envois d’argent.'),
        ]),
    ]),
    ('ni', 'Nicaragua', 'NI', [
        ('Révolution et pouvoir', [
            (1, 'La révolution sandiniste', 'La chute de Somoza et la décennie des sandinistes.'),
            (2, 'Ortega, dictature et répression', "D'un héros de la révolution à un régime familial."),
        ]),
    ]),
    ('hn', 'Honduras', 'HN', [
        ('Société et politique', [
            (1, 'La violence et la migration', 'Gangs, pauvreté et caravanes vers les États-Unis.'),
            (2, 'Coups d’État et instabilité', 'Du putsch de 2009 à une démocratie fragile.'),
        ]),
    ]),
    ('pa', 'Panama', 'PA', [
        ('Canal et finance', [
            (1, 'Le canal de Panama', 'Un passage mondial entre les États-Unis et la Chine.'),
            (2, 'Le paradis fiscal', "Panama Papers : un centre financier qui attire l'argent opaque."),
        ]),
    ]),
    ('cr', 'Costa Rica', 'CR', [
        ('Une exception', [
            (1, 'Une démocratie sans armée', "L'armée abolie en 1948 et une stabilité rare."),
            (2, 'Le modèle écologique', 'Forêts protégées, énergies renouvelables et tourisme durable.'),
        ]),
    ]),
    ('uy', 'Uruguay', 'UY', [
        ('Démocratie et dictature', [
            (1, 'La dictature militaire en Uruguay', '1973-1985 : répression et prisonniers politiques.'),
            (2, 'Le modèle démocratique et social', 'Mujica, cannabis, mariage pour tous : un pays pionnier.'),
        ]),
    ]),
    ('py', 'Paraguay', 'PY', [
        ('Politique et économie', [
            (1, 'Stroessner et le parti Colorado', 'Trente-cinq ans de dictature et un parti toujours au pouvoir.'),
            (2, 'Le soja et l’énergie hydroélectrique', 'Deux richesses qui font vivre le pays.'),
        ]),
    ]),
]

# Cadrage (object-position) des images qui coupent une tête avec le cadrage par défaut « 50% 40% ».
CADRAGE = {('co', 5): '40% 12%', ('ni', 2): '50% 8%', ('cr', 1): '50% 78%'}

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
    'mx': {1: 'Mexique/images/histoire-heros.webp', 2: 'Mexique/images/meta-heros.webp', 3: 'Mexique/images/rev-heros.webp', 4: 'Mexique/images/pri-heros.webp', 5: 'Mexique/images/zap-heros.webp', 6: 'Mexique/images/narco-heros.webp', 7: 'Mexique/images/fem-heros.webp', 8: 'Mexique/images/cult-heros.webp', 9: 'Mexique/images/4t-heros.webp', 10: 'Mexique/images/frontiere-heros.webp', 11: 'Mexique/images/diaspora-heros.webp'},
    'cu': {1: 'Cuba/images/histoire-heros.webp', 2: 'Cuba/images/revolution-heros.webp', 3: 'Cuba/images/fidel-heros.webp',
           4: 'sujets/images/cuba-11j-la-havane-2021.webp', 5: 'Cuba/images/emigration-heros.webp', 6: 'Cuba/images/raul-heros.webp',
           7: ACT + 'cuba-onu-vote-blocus-34e-2026.webp', 8: ACT + 'cuba-sanctions-petrole-materiel-militaire-2026.webp',
           9: ACT + 'cuba-crise-aout-2026.webp'},
    'ar': {1: 'Argentine/images/histoire-heros.webp', 2: 'Argentine/images/peronisme-heros.webp', 3: 'Argentine/images/dictature-heros.webp', 4: 'Argentine/images/madre-plaza-de-mayo.webp', 5: 'Argentine/images/inegalites-heros.webp', 6: 'Argentine/images/femmes-heros.webp', 7: 'Argentine/images/crises-heros.webp', 8: 'Argentine/images/milei-heros.webp', 9: 'Argentine/images/mercosur-heros.webp'},
    'cl': {1: 'Chili/images/histoire-heros.webp', 2: 'Chili/images/allende-partisans.webp', 3: 'Chili/images/dictature-heros.webp', 4: 'Chili/images/modele-heros.webp', 5: 'Chili/images/inegalites-heros.webp', 6: 'Chili/images/estallido-heros.webp', 7: 'Chili/images/mapuche-heros.webp', 8: 'Chili/images/transition-heros.webp', 9: 'Chili/images/constitution-heros.webp', 10: 'Chili/images/boric-heros.webp'},
    've': {1: 'Venezuela/images/histoire-heros.webp', 2: 'Venezuela/images/chavisme-heros-2.webp', 3: 'Venezuela/images/petrole-heros.webp', 4: 'Venezuela/images/maduro-heros.webp', 5: 'Venezuela/images/repression-heros.webp', 6: 'Venezuela/images/apres-heros.webp', 7: 'Venezuela/images/crise-heros.webp', 8: 'Venezuela/images/migration-heros.webp', 9: 'Venezuela/images/sanctions-heros.webp'},
    'co': {1: 'Colombie/images/conflit-heros.webp', 2: 'Colombie/images/narco-heros.webp', 3: 'Colombie/images/paix-heros.webp', 4: 'Colombie/images/petro-heros.webp', 5: 'Colombie/images/virage-heros.webp'},
    'pe': {1: 'Perou/images/sendero-memorial.webp', 2: 'Perou/images/fuji-heros.webp', 3: 'Perou/images/crise-heros.webp',
           4: 'Perou/images/ineg-heros.webp', 5: 'Perou/images/mines-heros.webp'},
    'bo': {1: 'Bolivie/images/evo-visage.webp', 2: 'Bolivie/images/gaz-heros.webp', 3: 'Bolivie/images/mas-heros.webp'},
    'gt': {1: 'Guatemala/images/guerre-heros.webp', 2: 'Guatemala/images/corruption-investiture.webp', 3: 'Guatemala/images/migration-heros.webp'},
    'do': {1: 'Republique-dominicaine/images/haiti-heros.webp', 2: 'Republique-dominicaine/images/tourisme-heros.webp', 3: 'Republique-dominicaine/images/diaspora-heros.webp'},
    'ec': {1: 'Equateur/images/correa-carte.webp', 2: 'Equateur/images/violence-heros.webp', 3: 'Equateur/images/petrole-heros.webp'},
    'pa': {1: 'Panama/images/canal-heros.webp', 2: 'Panama/images/fisc-heros.webp'},
    'ni': {1: 'Nicaragua/images/rev-heros.webp', 2: 'Nicaragua/images/ortega-anniversaire.webp'},
    'hn': {1: 'Honduras/images/viol-heros.webp', 2: 'Honduras/images/coup-manifestation.webp'},
    'cr': {1: 'Costa-Rica/images/armee-heros.webp', 2: 'Costa-Rica/images/eco-heros.webp'}, 'uy': {1: 'Uruguay/images/dict-heros.webp', 2: 'Uruguay/images/mod-heros.webp'}, 'py': {1: 'Paraguay/images/str-partage.webp', 2: 'Paraguay/images/soja-partage.webp'},
    'sv': {1: 'Salvador/images/guerre-heros.webp', 2: 'Salvador/images/maras-heros.webp', 3: 'Salvador/images/bukele-candidature.webp'},
}
# (adresse relative à espagnol/, étiquette, titre, description, image, couleur)
SUJETS = [
    ('les-legislatives-du-29-n', 'ÉLECTION', 'Les législatives du 29-N', 'La droite gagne, Feijóo a besoin de Vox pour gouverner.', ACT + 'espagne-elections-legislatives-29n-droite-majorite-2026.webp', '#e0525f'),
    ('la-droitisation-de-l-amerique-latine', 'POLITIQUE', 'La droitisation de l’Amérique latine', 'Milei, Kast, De la Espriella : pourquoi la droite gagne partout.', ACT + 'chili-escudo-americas.webp', '#6c9be0'),
    ('la-crise-migratoire', 'SOCIÉTÉ', 'La crise migratoire en Espagne', 'Régularisation, Canaries, Ceuta et législatives du 29-N.', ACT + 'espagne-el-hierro-urgence-sociale-cayucos-2026.webp', '#0e7490'),
    ('le-venezuela-apres-maduro', 'CRISE', 'Le Venezuela après Maduro', 'Maduro capturé, le chavisme reste : une transition sans date.', ACT + 'venezuela-maduro-immunite-refusee-2026.webp', '#d6b24a'),
    ('la-tentation-bukele', 'SÉCURITÉ', 'La tentation Bukele', 'Le modèle sécuritaire du Salvador et ses imitateurs.', ACT + 'salvador-juicio-masivo-barrio-18-cecot-2026.webp', '#9aa6b8'),
    ('la-crise-du-logement-en-espagne', 'SOCIÉTÉ', 'La crise du logement en Espagne', 'Loyers, tourisme, fonds : pourquoi se loger est devenu si dur.', 'sujets/images/logement-pah-pancarte.webp', '#d77bb0'),
    ('cuba-a-bout-de-souffle', 'CRISE', 'Cuba à bout de souffle', 'Coupures, pénuries, exode : un régime en panne.', ACT + 'cuba-sanctions-petrole-materiel-militaire-2026.webp', '#e68a4a'),
    ('l-amerique-latine-face-a-trump', 'DIPLOMATIE', 'L’Amérique latine face à Trump', 'Force, droits de douane, alliés : le retour de la doctrine Monroe.', ACT + 'perou-escudo-americas.webp', '#b58ae0'),
]
SUJ_PAYS = {('es', 'Institutions'): [0], ('es', 'Société'): [5, 2], ('ve', 'Pouvoir et opposition'): [3], ('sv', 'Violence et pouvoir'): [4], ('cu', 'Régime et société'): [6]}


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
