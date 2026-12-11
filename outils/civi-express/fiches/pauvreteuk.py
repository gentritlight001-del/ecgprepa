"""Fiche express Royaume-Uni n° 23 : La pauvreté et le coût de la vie (décembre 2026).

Faite le 11 décembre 2026 (Premium : seule la fiche 01 de chaque pays est gratuite). Périmètre : la pauvreté au
Royaume-Uni et la crise du coût de la vie : la mesure de la pauvreté (Booth, Rowntree), la pauvreté des enfants devenue
le test des gouvernements (promesse de Blair en 1999), la pauvreté des travailleurs, les banques alimentaires, la crise
de 2022, la fin de la limite des deux enfants (2026). Ne reprend rien de la fiche 18 des États-Unis (seuil américain,
Roosevelt, « Migrant Mother », 1965 et 1996), ni de la fiche 22 (repas scolaires gratuits de 2026), ni de la fiche 04
(salaire minimum de 1999). Laisse à la fiche 24 (Welfare State et austérité) Beveridge, Attlee, le crédit universel et
l'austérité, à la fiche 25 le logement, à la fiche 26 le NHS.

Faits vérifiés le 11 décembre 2026 (recherche web, sources lues) :
- Citation : Marcus Rashford, lettre ouverte aux députés sur les repas scolaires, 15 juin 2020 : « This is not about
  politics; this is about humanity » (citée par Daily Maverick, Bustle, New Statesman ; les sites du PFA et de
  Manchester United refusent les requêtes automatiques).
- DWP, HBAI, 26 mars 2026 : en 2024-2025, 27 % des enfants en pauvreté relative après coût du logement, 20 % de la
  population (rupture de série : données administratives).
- GOV.UK, 19 mars 2026 : Universal Credit (Removal of Two Child Limit) Act, sanction royale le 18 mars 2026, effet le
  6 avril 2026 ; 450 000 enfants sortis de la pauvreté d'ici 2029-2030 ; « près de trois enfants pauvres sur quatre
  (72 %) vivent dans un foyer qui travaille ».
- DWP, 17 novembre 2026 : en mai 2026, 301 720 enfants de moins en pauvreté relative après coût du logement grâce à la
  fin de la limite (Grande-Bretagne).
- Stratégie contre la pauvreté des enfants publiée le 5 décembre 2025 (550 000 enfants d'ici 2030).
- Blair, conférence Beveridge à Toynbee Hall, 18 mars 1999 : mettre fin à la pauvreté des enfants en vingt ans
  (Hansard, 3 mai 2000 ; transcription de l'université de Bristol).
- Rowntree, Poverty: A Study of Town Life (1901), enquête de 1899 à York : 27,84 % de la population sous le seuil
  (Wikipédia ; près de 10 % en pauvreté primaire selon Taylor & Francis).
- ONS : inflation de 11,1 % sur un an en octobre 2022, la plus forte depuis octobre 1981.
- GOV.UK : Energy Price Guarantee, facture type ramenée à environ 2 500 £ par an en Grande-Bretagne à partir du
  1er octobre 2022.
- National Living Wage créé en avril 2016 ; 12,71 £ de l'heure depuis le 1er avril 2026 (GOV.UK).
- Trussell : 61 468 colis en 2010-2011 (Wikipédia), 3 121 404 en 2023-2024 (record, fiche de Trussell), plus de
  2,6 millions en 2025 (−12 %, 11 mars 2026), 1 671 lieux de distribution ; première banque alimentaire à Salisbury
  en 2000 (Wikipédia).
- JRF, UK Poverty 2026 (27 janvier 2026) : 6,8 millions de personnes en pauvreté très profonde en 2023-2024, un record.
De mémoire (non revérifié en ligne) : la pauvreté des enfants recule sous les travaillistes grâce aux crédits d'impôt
puis remonte après 2010 ; la limite des deux enfants entrée en vigueur le 6 avril 2017 ; Child Poverty Act du
25 mars 2010 (objectif 2020), abandonné en 2016 ; demi-tour du gouvernement sur les repas d'été le 16 juin 2020 ;
« banques chaudes » de l'hiver 2022 ; les ménages modestes consacrent une plus grande part de leur budget à l'énergie
et à l'alimentation ; couleurs de la carte de Booth (jaune pour les riches, noir pour les plus pauvres).
Photos : voir les légendes et la réponse de mise en ligne.
"""

FICHE = {
    'slug': 'la-pauvrete-et-le-cout-de-la-vie',
    'surligne': 'rgba(230,140,110,.3)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/royaume-uni', 'pays': 'Royaume-Uni',
             'fil': 'La pauvreté et le coût de la vie',
             'titre_fr': 'La pauvreté et le coût de la vie au Royaume-Uni · Civilisation anglophone',
             'titre_en': 'Poverty and the cost of living in the UK · Civilisation anglophone',
             'description': ('Fiche express sur la pauvreté au Royaume-Uni : Rowntree et la mesure de la pauvreté, la '
                             'pauvreté des enfants, les travailleurs pauvres, les banques alimentaires, la crise du coût '
                             'de la vie de 2022 et la fin de la limite des deux enfants. En anglais, avec une version '
                             'française.')},
    'heros': {'img': 'heros', 'cadre': '55% 50%'},
    'idees': [
        {'img': 'booth', 'cadre': '40% 50%'},
        {'img': 'toynbee', 'cadre': '50% 50%'},
        {'img': 'banque', 'cadre': '50% 50%'},
        {'img': 'greve', 'cadre': '50% 40%'},
        {'img': 'crise', 'cadre': '50% 40%'},
    ],
    'images': {
        'heros': 'images/pauvrete-jarrow-1936.webp',
        'booth': 'images/pauvrete-carte-booth.webp',
        'toynbee': 'images/pauvrete-toynbee-hall.webp',
        'greve': 'images/pauvrete-greve-fast-food-2018.webp',
        'banque': 'images/pauvrete-banque-alimentaire.webp',
        'crise': 'images/pauvrete-manifestation-2022.webp',
        'article': '../../../../actualites/en/images/uk-burnham-ia-point-de-bascule-cyberattaque-dwp-2026.webp',
    },
    'mots': [
        ('child poverty', 'la pauvreté des enfants'),
        ('in-work poverty', 'la pauvreté des travailleurs'),
        ('a food bank', 'une banque alimentaire'),
        ('a food parcel', 'un colis alimentaire'),
        ('to heat or eat', 'se chauffer ou manger'),
        ('fuel poverty', 'la précarité énergétique'),
        ('soaring prices', 'la flambée des prix'),
        ('a zero-hours contract', 'un contrat zéro heure'),
        ('on the breadline', 'au seuil de la misère'),
        ('the two-child limit', 'la limite des deux enfants'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/uk-burnham-ia-point-de-bascule-cyberattaque-dwp-2026.html',
        'img': 'article',
        'alt': 'Andy Burnham en gros plan, lunettes à monture d’écaille et costume sombre, sur fond noir',
        'meta': 'Royaume-Uni · décembre 2026',
        'titre': 'Cyberattaque du DWP : Burnham met en garde contre un « point de bascule » de l’IA',
    },
    'sources': [
        {'org': 'Department for Work and Pensions', 'fond': '#e6f3ef', 'coul': '#16674f',
         'liens': [('https://www.gov.uk/government/statistics/statistics-on-the-impact-of-removing-the-2-child-limit-from-universal-credit-may-2026',
                    'GOV.UK: removing the two-child limit, May 2026')]},
        {'org': 'Trussell', 'fond': '#fbeee4', 'coul': '#a14d12',
         'liens': [('https://www.trussell.org.uk/news-and-research/news/food-banks-provide-over-2.6-million-food-parcels',
                    'Trussell: over 2.6 million food parcels in 2025')]},
        {'org': 'Joseph Rowntree Foundation', 'fond': '#eef0fb', 'coul': '#3b3f9a',
         'liens': [('https://www.jrf.org.uk/understanding-poverty/uk-poverty-2026-the-essential-guide-to-understanding-poverty-in-the-uk',
                    'JRF: UK Poverty 2026')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'Royaume-Uni · Fiche 23 · à lire en 5 minutes',
        'maj': '11 décembre 2026',
        'titre_h1': 'La pauvreté et<br>le coût de la vie',
        'intro': ('Au Royaume-Uni, être pauvre, c’est vivre avec moins de <strong>60 % du revenu médian</strong>, une '
                  'fois le loyer payé. Le pays est l’un des plus riches du monde, mais plus d’un enfant sur quatre y '
                  'grandit pauvre. Depuis la flambée des prix de 2022, la question revient sans cesse : qui doit payer '
                  'le <strong>coût de la vie</strong>, les familles, la charité ou l’État ?'),
        'citation': ('« Il ne s’agit pas de politique ; il s’agit '
                     '<span style="white-space:nowrap">d’humanité. »</span>'),
        'citation_src': 'Marcus Rashford, lettre ouverte aux députés sur les repas scolaires, 15 juin 2020 (traduit)',
        'heros_alt': ('Une douzaine d’hommes en casquette et costume de travail, insigne au revers, marchent sur une '
                      'route de campagne avec un chien en laisse'),
        'heros_legende': ('Octobre 1936 : des chômeurs de Jarrow, ville des chantiers navals du nord-est de l’Angleterre, '
                          'marchent jusqu’à Londres pour réclamer du travail.'),
        'heros_credit': 'Photo : auteur inconnu, National Media Museum, sans restriction de droits connue',
        'idees': [
            {'annee': '1901', 'repere': 'Rowntree enquête à York',
             'titre': 'Le Royaume-Uni a inventé la mesure de la pauvreté.',
             'texte': ('Après Charles Booth à Londres, Seebohm Rowntree calcule le budget minimum d’une famille pour se nourrir, se loger et se vêtir : '
                       'c’est le premier <strong>seuil de pauvreté</strong>. À York, près de 28 % des habitants vivent en '
                       'dessous, souvent parce que les <strong>salaires sont trop bas</strong>, et non par paresse.'),
             'legende': 'Londres, 2023 : exposée à Toynbee Hall, la carte de la pauvreté de Charles Booth (1889) colore chaque rue de l’East End selon la richesse de ses habitants.', 'credit': 'Photo : Nizzan Cohen, domaine public (CC0)'},
            {'annee': '1999', 'repere': '18 mars · La promesse de Blair',
             'titre': 'La pauvreté des enfants est devenue le test de chaque gouvernement.',
             'texte': ('Tony Blair promet d’y <strong>mettre fin en vingt ans</strong>. Les crédits d’impôt la font '
                       'reculer, puis elle remonte après 2010. Depuis, chaque gouvernement est jugé sur ce chiffre, et '
                       'la promesse n’a jamais été <strong>tenue</strong>.'),
             'legende': 'Londres, juillet 2020 : Toynbee Hall, centre d’action sociale de l’East End, où Tony Blair s’engage le 18 mars 1999 à en finir avec la pauvreté des enfants.', 'credit': 'Photo : Jim Osley, geograph.org.uk, CC BY-SA 2.0'},
            {'annee': '2000', 'repere': 'Salisbury · La première banque alimentaire',
             'titre': 'Les banques alimentaires sont devenues un recours ordinaire.',
             'texte': ('Née à Salisbury, l’œuvre caritative Trussell distribue aujourd’hui ses colis dans '
                       '<strong>1 671 lieux</strong>. Ces colis d’urgence sont le signe le plus visible d’une pauvreté qui '
                       'empêche de <strong>se nourrir</strong> : là où l’aide publique ne suffit pas, la charité prend le '
                       'relais.'),
             'legende': 'St Ives (Cornouailles), octobre 2026 : dans l’église St Ia, une caisse de dons pour la banque alimentaire, avec conserves, paquets et vêtements.', 'credit': 'Photo : Mutney, CC BY 4.0'},
            {'annee': '2016', 'repere': '1er avril · Le « National Living Wage »',
             'titre': 'Avoir un emploi ne protège plus de la pauvreté.',
             'texte': ('Le salaire minimum monte chaque année, jusqu’à <strong>12,71 £ de l’heure</strong> en 2026. Mais '
                       'le temps partiel, les contrats « zéro heure » et les loyers pèsent : la plupart des pauvres vivent '
                       'dans un <strong>foyer qui travaille</strong>.'),
             'legende': 'Londres, 4 octobre 2018 : à Leicester Square, des salariés de la restauration rapide en grève réclament de meilleurs salaires, au même taux quel que soit l’âge.', 'credit': 'Photo : Garry Knight, domaine public (CC0)'},
            {'annee': '2022', 'repere': 'Octobre · La flambée des prix',
             'titre': 'La crise du coût de la vie a frappé d’abord les plus pauvres.',
             'texte': ('Avec la guerre en Ukraine, l’énergie et l’alimentation flambent. Les ménages modestes, qui y '
                       'consacrent une plus grande part de leur budget, doivent <strong>choisir entre manger et se '
                       'chauffer</strong>. L’hiver, des « <strong>banques chaudes</strong> » ouvrent pour les accueillir.'),
             'legende': 'Londres, 12 février 2022 : des manifestants contre la vie chère défilent près de la place du Parlement derrière une banderole « Cut Energy Bills ».', 'credit': 'Photo : Alisdare Hickson, CC BY-SA 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'Enfants pauvres (2024-2025)', 'grand': '27 %',
             'barres': [('Toute la population', '20 %', 20, 'e'), ('Enfants', '27 %', 27, 'r')],
             'texte': ('Une fois le loyer payé, la pauvreté frappe d’abord les <strong>familles avec enfants</strong>.')},
            {'etiquette': 'Enfants pauvres dans un foyer qui travaille', 'grand': '72 %',
             'barres': [('Foyer sans emploi', '28 %', 28, 'e'), ('Foyer qui travaille', '72 %', 72, 'r')],
             'texte': ('Le travail ne suffit plus : les <strong>bas salaires</strong> et le temps partiel pèsent.')},
            {'etiquette': 'Colis d’urgence de Trussell par an', 'grand': '3,1 millions',
             'barres': [('2010-2011', '61 468', 0.061, 'e'), ('2023-2024', '3,1 M', 3.12, 'r')],
             'texte': ('Un <strong>record</strong> en 2023-2024 ; encore 2,6 millions de colis en 2025.')},
            {'etiquette': 'Inflation au plus haut (octobre 2022)', 'grand': '11,1 %',
             'barres': [('Objectif de la Banque d’Angleterre', '2 %', 2, 'e'), ('Octobre 2022', '11,1 %', 11.1, 'r')],
             'texte': ('Du jamais vu <strong>depuis 1981</strong> : l’énergie et l’alimentation tirent les prix.')},
        ],
        'dates_s': 'la plus récente en premier : quand l’État protège, quand il recule',
        'sens': {'v': '▲ L’État protège', 'r': '▼ L’État recule'},
        'dates': [
            {'date': '6 avril 2026', 'sens': 'v', 'titre': 'La fin de la limite des deux enfants',
             'texte': ('Les aides comptent de nouveau <strong>tous les enfants</strong> : 450 000 doivent sortir de la '
                       'pauvreté d’ici 2030.')},
            {'date': '1er oct. 2022', 'sens': 'v', 'titre': 'Un bouclier sur l’énergie',
             'texte': ('La facture d’un ménage type est plafonnée à environ <strong>2 500 £</strong> par an.')},
            {'date': '16 juin 2020', 'sens': 'v', 'titre': 'Rashford fait reculer le gouvernement',
             'texte': ('Les enfants pauvres gardent leurs <strong>repas</strong> pendant les vacances d’été.')},
            {'date': '6 avril 2017', 'sens': 'r', 'titre': 'La limite des deux enfants',
             'texte': ('Plus d’aide pour un <strong>troisième enfant</strong> né après cette date.')},
            {'date': '25 mars 2010', 'sens': 'v', 'titre': 'La loi sur la pauvreté des enfants',
             'texte': ('Objectif inscrit dans la loi : l’éliminer <strong>d’ici 2020</strong> ; il est abandonné en '
                       '2016.')},
        ],
        'article_resume': ('Une cyberattaque ferme les services en ligne du ministère qui verse les <strong>prestations '
                           'sociales</strong> ; ses 2,5 millions de paiements par jour continuent.'),
        'sources': [
            {'date': '17 nov. 2026',
             'texte': ('En mai 2026, <strong>301 720 enfants</strong> de moins vivent dans la pauvreté grâce à la fin de '
                       'la limite des deux enfants.')},
            {'date': '11 mars 2026',
             'texte': ('<strong>2,6 millions</strong> de colis d’urgence en 2025, 12 % de moins qu’en 2024, avec le recul '
                       'de l’inflation.')},
            {'date': '27 janv. 2026',
             'texte': ('<strong>6,8 millions</strong> de personnes vivent dans une pauvreté très profonde, un record.')},
        ],
    },
    'en': {
        'ligne': 'United Kingdom · Fiche 23 · 5-minute read',
        'maj': '11 December 2026',
        'titre_h1': 'Poverty and<br>the cost of living',
        'intro': ('In Britain, being poor means living on less than <strong>60% of median income</strong> once the rent '
                  'is paid. The country is one of the richest in the world, yet more than one child in four grows up '
                  'poor. Since prices soared in 2022, the same question keeps coming back: who should bear the '
                  '<strong>cost of living</strong>, families, charities or the state?'),
        'citation': ('“This is not about politics; this is about '
                     '<span style="white-space:nowrap">humanity.”</span>'),
        'citation_src': 'Marcus Rashford, open letter to MPs on free school meals, 15 June 2020',
        'heros_alt': 'A dozen men in flat caps and working suits, badges on their lapels, walk along a country road with a dog on a lead',
        'heros_legende': ('October 1936: unemployed men from Jarrow, a shipbuilding town in north-east England, march to '
                          'London to demand work.'),
        'heros_credit': 'Photo: unknown author, National Media Museum, no known copyright restrictions',
        'idees': [
            {'annee': '1901', 'repere': 'Rowntree surveys York',
             'titre': 'Britain invented the measurement of poverty.',
             'texte': ('After Charles Booth in London, Seebohm Rowntree worked out the minimum a family needed for food, rent and clothing: the first '
                       '<strong>poverty line</strong>. In York, nearly 28% of people lived below it, mostly because '
                       '<strong>wages were too low</strong>, not because of idleness.'),
             'legende': 'London, 2023: on display at Toynbee Hall, Charles Booth’s poverty map (1889) colours every East End street by the wealth of its residents.', 'credit': 'Photo: Nizzan Cohen, public domain (CC0)'},
            {'annee': '1999', 'repere': '18 March · Blair’s pledge',
             'titre': 'Child poverty became the test of every government.',
             'texte': ('Tony Blair promised to <strong>end it within twenty years</strong>. Tax credits pushed it down, '
                       'then it rose again after 2010. Every government has since been judged on that figure, and the '
                       'pledge was never <strong>kept</strong>.'),
             'legende': 'London, July 2020: Toynbee Hall, a social action centre in the East End, where Tony Blair pledged on 18 March 1999 to end child poverty.', 'credit': 'Photo: Jim Osley, geograph.org.uk, CC BY-SA 2.0'},
            {'annee': '2000', 'repere': 'Salisbury · The first food bank',
             'titre': 'Food banks have become an everyday lifeline.',
             'texte': ('Born in Salisbury, the charity Trussell now hands out parcels at <strong>1,671 sites</strong>. '
                       'These emergency parcels are the most visible sign of a poverty that stops people from '
                       '<strong>feeding themselves</strong>: where state help falls short, charity steps in.'),
             'legende': 'St Ives (Cornwall), October 2026: in St Ia’s Church, a donation box for the food bank, with tins, packets and clothes.', 'credit': 'Photo: Mutney, CC BY 4.0'},
            {'annee': '2016', 'repere': '1 April · The National Living Wage',
             'titre': 'Having a job no longer protects you from poverty.',
             'texte': ('The minimum wage rises every year, to <strong>£12.71 an hour</strong> in 2026. But part-time work, '
                       'zero-hours contracts and rents weigh heavily: most poor people live in a <strong>working '
                       'household</strong>.'),
             'legende': 'London, 4 October 2018: striking fast-food workers in Leicester Square demand better pay, at the same rate whatever their age.', 'credit': 'Photo: Garry Knight, public domain (CC0)'},
            {'annee': '2022', 'repere': 'October · Prices soar',
             'titre': 'The cost-of-living crisis hit the poorest first.',
             'texte': ('With the war in Ukraine, energy and food prices soared. Low-income households, which spend a larger '
                       'share of their budget on them, had to <strong>choose between eating and heating</strong>. In '
                       'winter, “<strong>warm banks</strong>” opened to take them in.'),
             'legende': 'London, 12 February 2022: cost-of-living protesters march near Parliament Square behind a “Cut Energy Bills” banner.', 'credit': 'Photo: Alisdare Hickson, CC BY-SA 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'Children in poverty (2024-25)', 'grand': '27%',
             'barres': [('Whole population', '20%', 20, 'e'), ('Children', '27%', 27, 'r')],
             'texte': ('Once rent is paid, poverty hits <strong>families with children</strong> hardest.')},
            {'etiquette': 'Poor children in a working household', 'grand': '72%',
             'barres': [('Workless household', '28%', 28, 'e'), ('Working household', '72%', 72, 'r')],
             'texte': ('Work is no longer enough: <strong>low pay</strong> and part-time jobs weigh heavily.')},
            {'etiquette': 'Trussell emergency parcels a year', 'grand': '3.1 million',
             'barres': [('2010-11', '61,468', 0.061, 'e'), ('2023-24', '3.1 m', 3.12, 'r')],
             'texte': ('A <strong>record</strong> in 2023-24; still 2.6 million parcels in 2025.')},
            {'etiquette': 'Inflation at its peak (October 2022)', 'grand': '11.1%',
             'barres': [('Bank of England target', '2%', 2, 'e'), ('October 2022', '11.1%', 11.1, 'r')],
             'texte': ('The highest <strong>since 1981</strong>: energy and food drove prices up.')},
        ],
        'dates_s': 'most recent first: when the state protects, when it pulls back',
        'sens': {'v': '▲ The state protects', 'r': '▼ The state pulls back'},
        'dates': [
            {'date': '6 April 2026', 'sens': 'v', 'titre': 'The end of the two-child limit',
             'texte': ('Benefits count <strong>every child</strong> again: 450,000 should be lifted out of poverty by '
                       '2030.')},
            {'date': '1 Oct. 2022', 'sens': 'v', 'titre': 'A shield on energy bills',
             'texte': ('A typical household bill is capped at about <strong>£2,500</strong> a year.')},
            {'date': '16 June 2020', 'sens': 'v', 'titre': 'Rashford forces a U-turn',
             'texte': ('Poor children keep their <strong>meals</strong> over the summer holidays.')},
            {'date': '6 April 2017', 'sens': 'r', 'titre': 'The two-child limit',
             'texte': ('No more support for a <strong>third child</strong> born after that date.')},
            {'date': '25 March 2010', 'sens': 'v', 'titre': 'The Child Poverty Act',
             'texte': ('A goal written into law: end it <strong>by 2020</strong>; it is dropped in 2016.')},
        ],
        'article_resume': ('A cyber attack shuts the online services of the department that pays <strong>welfare '
                           'benefits</strong>; its 2.5 million daily payments continue.'),
        'sources': [
            {'date': '17 Nov. 2026',
             'texte': ('In May 2026, <strong>301,720 fewer children</strong> lived in poverty thanks to the end of the '
                       'two-child limit.')},
            {'date': '11 March 2026',
             'texte': ('<strong>2.6 million</strong> emergency parcels in 2025, 12% fewer than in 2024 as inflation eased.')},
            {'date': '27 Jan. 2026',
             'texte': ('<strong>6.8 million</strong> people live in very deep poverty, a record.')},
        ],
    },
}
