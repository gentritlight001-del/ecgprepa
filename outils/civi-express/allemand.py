#!/usr/bin/env python3
"""Données de la civilisation germanophone (listes décidées le 6 décembre 2026).
`python3 outils/civi-express/allemand.py` écrit donnees-allemand.json, lu par pages.py."""
import json
import os
import sys

AIDE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AIDE)
from espagnol import st5  # noqa: E402

ACT = '../../../actualites/de/images/'
DOSSIER = {'de': 'allemagne', 'at': 'autriche', 'ch': 'suisse'}
DE = {'de': "l'Allemagne", 'at': "l'Autriche", 'ch': 'la Suisse'}
SPANS = {'de': 7, 'at': 5, 'ch': 12}
K = {'de': 6, 'at': 4, 'ch': 6}
COULEURS = {'de': ['#d6a21a', '#7a5a08'], 'at': ['#b8283a', '#6e1220'], 'ch': ['#2f6f9f', '#173d5e']}


def drapeau(code):
    v = 'preserveAspectRatio="xMidYMid slice" width="100%" height="100%"'
    if code == 'de':
        return f'<svg viewBox="0 0 30 18" {v}><rect width="30" height="6" fill="#000"/><rect y="6" width="30" height="6" fill="#DD0000"/><rect y="12" width="30" height="6" fill="#FFCE00"/></svg>'
    if code == 'at':
        return f'<svg viewBox="0 0 30 18" {v}><rect width="30" height="18" fill="#ED2939"/><rect y="6" width="30" height="6" fill="#fff"/></svg>'
    return f'<svg viewBox="0 0 30 30" {v}><rect width="30" height="30" fill="#DA291C"/><path d="M12.5 6h5v6.5H24v5h-6.5V24h-5v-6.5H6v-5h6.5z" fill="#fff"/></svg>'


PAYS = [
    ('de', 'Allemagne', 'DE', [
        ('Histoire', [
            (1, "L'histoire de l'Allemagne", "De l'Empire aux deux guerres mondiales : les repères essentiels."),
            (2, "Weimar et le nazisme", "Une démocratie fragile, puis la dictature et ses crimes."),
            (3, "La division et la RDA", "Deux Allemagnes pendant quarante ans de guerre froide."),
            (4, "La chute du Mur et la réunification", "1989-1990 : comment un pays divisé s'est retrouvé."),
            (5, "Le travail de mémoire", "Regarder en face le passé nazi : la Vergangenheitsbewältigung."),
            (6, "L'ère Merkel", "Seize ans à la chancellerie et un style de gouvernement."),
        ]),
        ('Institutions', [
            (7, "Le système politique", "Chancelier, Bundestag, Bundesrat : comment on gouverne."),
            (8, "Le fédéralisme et les Länder", "Seize États aux compétences étendues."),
            (9, "Les partis et les coalitions", "Du bipartisme aux coalitions à plusieurs partis."),
            (10, "La Cour constitutionnelle de Karlsruhe", "Gardienne de la Loi fondamentale."),
            (11, "L'extrême droite et l'AfD", "La montée d'un parti qui bouscule le paysage politique."),
        ]),
        ('Société', [
            (12, "L'immigration et l'intégration", "Travailleurs invités, réfugiés, citoyenneté : l'accueil en débat."),
            (13, "Les fractures Est-Ouest", "Trente ans après, des écarts qui persistent."),
            (14, "L'État social allemand", "Un modèle de protection sociale sous pression."),
            (15, "Le défi démographique", "Une population qui vieillit et un besoin de main-d'œuvre."),
            (16, "Le système éducatif et la formation duale", "Entre l'école et l'entreprise : le modèle de l'apprentissage."),
            (17, "Les médias et la culture", "Presse, service public et vie culturelle."),
        ]),
        ('Économie et énergie', [
            (18, "Le modèle économique allemand", "Exportations, Mittelstand et industrie : une puissance en question."),
            (19, "L'industrie automobile", "Un pilier de l'économie face à la transition électrique."),
            (20, "La transition énergétique", "L'Energiewende : sortie du nucléaire, du charbon, renouvelables."),
            (21, "La dette et le frein à l'endettement", "Une règle budgétaire qui structure toute la politique."),
        ]),
        ('Europe et monde', [
            (22, "Le couple franco-allemand", "Le moteur historique de la construction européenne."),
            (23, "L'Allemagne dans l'Union européenne", "Premier contributeur et acteur central des décisions."),
            (24, "La défense et la Zeitenwende", "Le « tournant » de 2022 et le réarmement."),
            (25, "La politique étrangère", "Entre partenaires occidentaux, Russie et Chine."),
        ]),
    ]),
    ('at', 'Autriche', 'AT', [
        ('Histoire', [
            (1, "L'histoire de l'Autriche", "De l'Empire des Habsbourg à la république."),
            (2, "L'Anschluss et la mémoire", "1938 : l'annexion par le Reich et la question de la responsabilité."),
            (3, "La neutralité autrichienne", "Inscrite dans la Constitution depuis 1955."),
        ]),
        ('Institutions', [
            (4, "Le système politique autrichien", "Une république fédérale parlementaire."),
            (5, "Le partenariat social", "Syndicats, patronat et État : une tradition de compromis."),
            (6, "L'extrême droite et le FPÖ", "Un parti installé durablement dans le jeu politique."),
        ]),
        ('Europe, société, économie', [
            (7, "L'Autriche dans l'Union européenne", "Membre depuis 1995 et pays neutre."),
            (8, "Vienne, capitale culturelle", "Musique, café, héritage impérial : un rayonnement singulier."),
            (9, "L'immigration et la politique d'asile", "Un sujet central du débat politique."),
            (10, "L'économie autrichienne et le tourisme", "Un pays de services, de montagne et d'industrie."),
        ]),
    ]),
    ('ch', 'Suisse', 'CH', [
        ('Histoire et institutions', [
            (1, "L'histoire de la Suisse", "De la Confédération de 1291 à l'État fédéral de 1848."),
            (2, "Le fédéralisme suisse", "Vingt-six cantons et des compétences partagées."),
            (3, "La démocratie directe et les votations", "Initiatives, référendums : le peuple décide souvent."),
            (4, "La neutralité suisse", "Une tradition ancienne, un principe débattu."),
        ]),
        ('Société', [
            (5, "Le plurilinguisme suisse", "Quatre langues nationales et un équilibre à préserver."),
            (6, "L'immigration et les travailleurs frontaliers", "Un pays où les étrangers sont nombreux."),
            (7, "L'environnement et les enjeux alpins", "Glaciers, énergie, transports : une montagne sous pression."),
        ]),
        ('Économie et monde', [
            (8, "La place financière et le secret bancaire", "Banques, fin du secret et pression internationale."),
            (9, "La Suisse et l'Union européenne", "Des accords bilatéraux plutôt qu'une adhésion."),
            (10, "Le modèle économique suisse", "Précision, innovation et stabilité."),
        ]),
    ]),
]

IMAGES = {
    'de': {4: ACT + 'jour-unite-allemande-breme.webp', 5: ACT + 'allemagne-9-novembre-commemorations-steinmeier-2026.webp',
           7: ACT + 'reunion-fraction-cdu-csu.webp', 8: ACT + 'elections-regionales-mecklembourg-berlin.webp',
           9: ACT + 'allemagne-budget-2027-compromis-coalition-2026.webp', 11: ACT + 'victoire-afd-saxe-anhalt.webp',
           12: ACT + 'durcissement-migratoire-securitaire.webp', 14: ACT + 'allemagne-schweitzer-ministre-travail.webp',
           15: ACT + 'demografische-lage-nation-2045.webp', 16: ACT + 'pisa-2025-recul-education-allemande.webp',
           17: ACT + 'ouverture-oktoberfest-munich.webp', 18: ACT + 'previsions-economiques-relevees.webp',
           19: ACT + 'crise-automobile.webp', 20: ACT + 'allemagne-reserve-strategique-gaz-cabinet-2026.webp',
           21: ACT + 'allemagne-herbstprojektion-2026.webp', 22: ACT + 'allemagne-france-merz-macron-moteurs-thermiques-2026.webp',
           23: ACT + 'allemagne-sommet-ue-budget-merz-costa-2026.webp', 24: ACT + 'pistorius-defense.webp',
           25: ACT + 'allemagne-merz-asie-singapour-tokyo-seoul-2026.webp'},
    'at': {},
    'ch': {4: ACT + 'suisse-initiative-neutralite.webp', 7: ACT + 'suisse-glaciers-annee-catastrophique-2026.webp',
           9: ACT + 'suisse-bilaterales.webp'},
}
A = '../../../actualites/de/articles/'
SUJETS = [
    (A + 'allemagne-spritpreisdeckel-plafond-prix-carburants-2026.html', 'ÉCONOMIE', 'Le plafond des prix des carburants', 'Le cabinet approuve un « Spritpreisdeckel » renforcé.', ACT + 'allemagne-spritpreisdeckel-plafond-prix-carburants-2026.webp', '#e0525f'),
    (A + 'allemagne-ford-cologne-fin-production-2028.html', 'INDUSTRIE', 'Ford quitte Cologne', 'La production s\u2019arrête mi-2028 : 2\u00a0300 emplois supprimés.', ACT + 'allemagne-ford-cologne-fin-production-2028.webp', '#6c9be0'),
    (A + 'allemagne-dobrindt-schattenfront-espionnage-sabotage-2026.html', 'SÉCURITÉ', 'Le « front de l\u2019ombre »', 'Dobrindt alerte sur l\u2019espionnage et le sabotage en Allemagne.', ACT + 'allemagne-dobrindt-schattenfront-espionnage-sabotage-2026.webp', '#b58ae0'),
    (A + 'allemagne-bundestag-generaldebatte-haushalt-2027-2026.html', 'BUDGET', 'Le budget record de 2027', 'Merz admet « ne plus avoir l\u2019argent pour tout ».', ACT + 'allemagne-bundestag-generaldebatte-haushalt-2027-2026.webp', '#e68a4a'),
    (A + 'allemagne-igmetall-accord-metallurgie-4-3-2026.html', 'SOCIAL', 'L\u2019accord de la métallurgie', 'L\u2019IG Metall et les employeurs s\u2019accordent sur +4,3\u00a0% de salaires.', ACT + 'allemagne-igmetall-accord-metallurgie-4-3-2026.webp', '#3fc0b8'),
    (A + 'de-otan-assemblee-parlementaire-berlin-merz-2026.html', 'DÉFENSE', 'L\u2019OTAN à Berlin', 'Rutte promet de défendre « chaque centimètre carré ».', ACT + 'de-otan-assemblee-parlementaire-berlin-merz-2026.webp', '#d6b24a'),
    (A + 'allemagne-koalition-der-willigen-berlin-2026.html', 'DIPLOMATIE', 'La Coalition des volontaires', 'Merz la réunit à Berlin, en contrepoids au sommet de Shenzhen.', ACT + 'allemagne-koalition-der-willigen-berlin-2026.webp', '#5fb0e8'),
    (A + 'allemagne-return-hub-ruanda-2026.html', 'MIGRATION', 'Le Return Hub au Rwanda', 'L\u2019Allemagne et quatre partenaires visent un centre de retour en 2027.', ACT + 'allemagne-return-hub-ruanda-2026.webp', '#d77bb0'),
]
SUJ_PAYS = {('de', 'Économie et énergie'): [3, 0, 1, 4], ('de', 'Institutions'): [2], ('de', 'Europe et monde'): [5, 6], ('de', 'Société'): [7]}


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
    json.dump(donnees(), open(os.path.join(AIDE, 'donnees-allemand.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('donnees-allemand.json écrit')
