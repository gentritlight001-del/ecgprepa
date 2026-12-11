"""Fiche express Royaume-Uni n° 25 : Le logement (décembre 2026).

Faite le 11 décembre 2026 (Premium : seule la fiche 01 de chaque pays est gratuite). Périmètre : le logement social bâti par
les communes (loi Addison, 1919), le Right to Buy vu par ses effets sur le parc social (1980), l'essor de la location privée
et du « buy-to-let » (1996), l'incendie de la tour Grenfell (2017), la loi sur les droits des locataires et l'objectif de
1,5 million de logements (2026). Ne reprend pas les chiffres du Right to Buy de la fiche 03 (« près d'un million » de
locataires acheteurs, le mot « the Right to Buy »), ni la « bedroom tax » de la fiche 24, ni la fiche américaine 26 (zonage,
Housing First). Carte d'article : la grève générale espagnole pour le logement (aucun article du site sur le logement au
Royaume-Uni).

Faits vérifiés le 11 décembre 2026 (recherche web, sources lues) :
- Citation : « What is our task? To make Britain a fit country for heroes to live in », Lloyd George, Wolverhampton,
  23 novembre 1918 (The Times du 25 novembre 1918, cité par Wikiquote ; Express & Star ; conseil de Wolverhampton).
- Loi Addison (Housing, Town Planning, &c. Act 1919) : sanction royale le 31 juillet 1919 ; 500 000 logements promis en
  trois ans, 213 000 construits (Wikipédia, Parlement britannique).
- Becontree : 25 000 logements construits par le London County Council de 1921 à 1934 (description de la photo de Glyn
  Baker) ; premier bloc achevé le 7 novembre 1921 (plaque du LCC).
- Housing Act 1980 : Right to Buy en vigueur le 3 octobre 1980 ; remise de 33 % après trois ans, jusqu'à 50 % (Wikipédia,
  Hansard). Part du logement social : de 31 % à 17 % (City, University of London) ; 16 % en 2025-2026 (EHS).
- Remises plafonnées depuis le 21 novembre 2024 entre 16 000 et 38 000 £ selon les communes, contre 102 400 £ (136 400 £ à
  Londres) auparavant (SI 2024/1073, GOV.UK).
- Buy-to-let : prêts lancés par l'ARLA avec quelques prêteurs, le 24 septembre 1996 selon Paragon (d'autres sources
  disent octobre 1996).
- EHS 2025-2026 (26 novembre 2026) : 65 % de propriétaires, 19 % de locataires du privé (4,8 millions de ménages), 16 % du
  social ; locataires du privé : 34 % du revenu pour le logement ; 25-34 ans : 43 % de propriétaires (48 % en 2024-2025),
  42 % de locataires du privé. EHS 2018-2019 : 59 % de propriétaires chez les 25-34 ans en 2003-2004 ; location privée
  multipliée par deux depuis 2002, vers 10 % dans les années 1980-1990.
- Grenfell : 14 juin 2017, 72 morts ; tour du borough de Kensington et Chelsea ; rapport final de l'enquête le 4 septembre
  2024 : toutes les morts étaient évitables (NPR, PBS, ITV).
- Renters' Rights Act : sanction royale le 27 octobre 2025 ; fin des expulsions « sans motif » de la section 21 le 1er mai
  2026 ; 11 millions de locataires du privé concernés (GOV.UK, 1er mai 2026).
- Housing Act 1988 : partie I (assured shorthold tenancies, section 21) en vigueur le 15 janvier 1989 (GOV.UK, Shelter).
- Housing (Homeless Persons) Act 1977 : sanction royale le 28 juillet 1977, en vigueur le 1er décembre 1977 en Angleterre et
  au pays de Galles (legislation.gov.uk, Hansard).
- « Cathy Come Home » : BBC, 16 novembre 1966, Ken Loach (Wikipédia, université de Manchester).
- Planning and Infrastructure Act 2025 : sanction royale le 18 décembre 2025 (bills.parliament.uk).
- MHCLG, 26 novembre 2026 : 203 690 logements nets ajoutés en 2025-2026 (−2 %) ; 478 500 du 9 juillet 2024 au 22 novembre
  2026, vers l'objectif de 1,5 million pendant la législature.
- Statistiques des sans-abri (26 novembre 2026) : 136 280 ménages en hébergement temporaire le 30 juin 2026, record, dont
  86 840 avec enfants.
- ONS, 26 mars 2026 : rapport prix-salaire de 7,6 en Angleterre en 2025 (plus bas depuis 2015), 10,6 à Londres, 5,0 dans le
  Nord-Est ; depuis 2021, salaires +25 %, prix +5 %.
- Shelter, 10 décembre 2026 : 403 378 personnes sans domicile en Angleterre, dont 181 355 enfants, une personne sur 146.
De mémoire (non revérifié en ligne) : l'effondrement de la construction communale après 1980 ; le rôle du téléfilm dans
l'opinion ; l'objectif implicite de 300 000 logements par an (1,5 million sur cinq ans).
Photos : voir les légendes et la réponse de mise en ligne.
"""

FICHE = {
    'slug': 'le-logement',
    'surligne': 'rgba(70,140,160,.24)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/royaume-uni', 'pays': 'Royaume-Uni',
             'fil': 'Le logement',
             'titre_fr': 'Le logement au Royaume-Uni · Civilisation anglophone',
             'titre_en': 'Housing in the UK · Civilisation anglophone',
             'description': ('Fiche express sur le logement au Royaume-Uni : les council houses de 1919, le Right to Buy, '
                             'la génération locataire, l’incendie de la tour Grenfell et la fin des expulsions sans motif '
                             'en 2026. En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 60%'},
    'idees': [
        {'img': 'becontree', 'cadre': '50% 50%'},
        {'img': 'alverthorpe', 'cadre': '50% 50%'},
        {'img': 'panneaux', 'cadre': '40% 40%'},
        {'img': 'grenfell', 'cadre': '75% 40%'},
        {'img': 'chantier', 'cadre': '50% 50%'},
    ],
    'images': {
        'heros': 'images/logement-tentes-camden-2024.webp',
        'becontree': 'images/logement-becontree-dagenham.webp',
        'alverthorpe': 'images/logement-alverthorpe-1959.webp',
        'panneaux': 'images/logement-panneaux-streatham-2026.webp',
        'grenfell': 'images/logement-grenfell.webp',
        'chantier': 'images/logement-chantier-coxhoe-2024.webp',
        'article': '../../../../actualites/es/images/espagne-greve-generale-logement-11n-2026.webp',
    },
    'mots': [
        ('council housing', 'les logements sociaux des communes'),
        ('a council estate', 'une cité de logements sociaux'),
        ('a housing association', 'un organisme de logement social'),
        ('a tower block', 'une tour d’habitation'),
        ('cladding', 'le revêtement de façade'),
        ('buy-to-let', 'l’achat d’un logement pour le louer'),
        ('Generation Rent', 'la « génération locataire »'),
        ('a no-fault eviction', 'une expulsion sans motif'),
        ('temporary accommodation', 'l’hébergement temporaire'),
        ('to get on the property ladder', 'devenir propriétaire'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/es/articles/espagne-greve-generale-logement-11n-2026.html',
        'img': 'article',
        'alt': ('Une manifestante crie en brandissant une banderole orange « 11/11 Cerrado por huelga general », '
                'entourée de personnes qui lèvent des clés'),
        'meta': 'Espagne · novembre 2026',
        'titre': 'Espagne : grève générale pour le logement et les salaires, la première depuis 14 ans',
    },
    'sources': [
        {'org': 'Shelter', 'fond': '#fbe9ee', 'coul': '#a3244a',
         'liens': [('https://england.shelter.org.uk/media/press_release/403378_people_homeless_in_england_today_',
                    'Shelter: 403,378 people homeless in England today')]},
        {'org': 'Ministry of Housing (MHCLG)', 'fond': '#e7eefb', 'coul': '#25509a',
         'liens': [('https://www.gov.uk/government/statistics/housing-supply-net-additional-dwellings-england-2025-to-2026/housing-supply-net-additional-dwellings-england-2025-to-2026',
                    'GOV.UK: net additional dwellings, 2025 to 2026')]},
        {'org': 'Office for National Statistics', 'fond': '#e6f3ef', 'coul': '#16674f',
         'liens': [('https://www.ons.gov.uk/peoplepopulationandcommunity/housing/bulletins/housingaffordabilityinenglandandwales/2025',
                    'ONS: housing affordability in England and Wales, 2025')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'Royaume-Uni · Fiche 25 · à lire en 5 minutes',
        'maj': '11 décembre 2026',
        'titre_h1': 'Le<br>logement',
        'intro': ('Au Royaume-Uni, le logement est au cœur de la crise du coût de la vie : acheter coûte près de '
                  '<strong>huit années de salaire</strong>, les locataires du privé y laissent un tiers de leur revenu, '
                  'et des milliers de familles sans toit attendent dans des <strong>hébergements temporaires</strong>. '
                  'Une question divise le pays : l’État doit-il redevenir bâtisseur, ou laisser faire le marché ?'),
        'citation': ('« Quelle est notre tâche ? Faire de la Grande-Bretagne un pays digne des héros qui '
                     '<span style="white-space:nowrap">l’habitent. »</span>'),
        'citation_src': 'David Lloyd George, discours de Wolverhampton, 23 novembre 1918 (traduit)',
        'heros_alt': ('Une rangée de tentes vertes et bleues sur un trottoir mouillé de Londres, devant des vitrines et '
                      'un mur couvert de graffitis'),
        'heros_legende': ('Londres, 4 avril 2024 : des tentes de sans-abri alignées sur le trottoir de Tottenham Court '
                          'Road, dans le quartier de Camden.'),
        'heros_credit': 'Photo : Jim Osley, CC BY-SA 2.0',
        'idees': [
            {'annee': '1919', 'repere': '31 juillet · La loi Addison',
             'titre': 'Après 1918, l’État devient bâtisseur : les communes construisent et louent des logements.',
             'texte': ('Pour loger les soldats revenus du front, la loi Addison finance des <strong>council '
                       'houses</strong>, bâties et louées par les communes. Sur 500 000 promises, 213 000 sortent de '
                       'terre ; à la fin des années 1970, le logement social abrite <strong>près d’un tiers</strong> '
                       'des ménages.'),
             'legende': 'Dagenham (Londres), 2005 : des maisons du lotissement de Becontree, bâti par le London County Council de 1921 à 1934 pour les « héros » de la guerre.', 'credit': 'Photo : Glyn Baker, CC BY-SA 2.0'},
            {'annee': '1980', 'repere': '3 octobre · Le Right to Buy',
             'titre': 'Le Right to Buy vend le logement social à ses locataires, sans le remplacer.',
             'texte': ('La loi de 1980 permet aux locataires des communes d’acheter leur logement avec une remise de '
                       '<strong>33 à 50 %</strong>. Beaucoup deviennent propriétaires, mais les communes reconstruisent '
                       'peu : la part du logement social tombe de 31 % à <strong>16 %</strong> des ménages.'),
             'legende': 'Alverthorpe (Wakefield), 1959 : un lotissement de maisons communales ; leurs locataires peuvent les acheter à partir de 1980.', 'credit': 'Photo : Euchiasmus, CC BY-SA 2.0'},
            {'annee': '1996', 'repere': 'Septembre · Le premier prêt « buy-to-let »',
             'titre': 'La location privée redevient un placement, et toute une génération reste locataire.',
             'texte': ('Des prêts conçus pour acheter un logement et le louer font des particuliers des '
                       '<strong>bailleurs</strong>. La location privée double depuis 2002 et loge 19 % des ménages. '
                       'Les jeunes en paient le prix : un locataire du privé consacre <strong>34 %</strong> de son '
                       'revenu à se loger.'),
             'legende': 'Streatham (Londres), 20 juillet 2026 : des panneaux d’agences immobilières, « Let By » (loué par) et « Sold » (vendu), devant une résidence.', 'credit': 'Photo : Matt From London, CC BY 4.0'},
            {'annee': '2017', 'repere': '14 juin · L’incendie de la tour Grenfell',
             'titre': 'L’incendie de Grenfell révèle combien les locataires du logement social ont été mal protégés.',
             'texte': ('Dans cette tour communale de Kensington, l’un des quartiers les plus riches de Londres, un '
                       '<strong>revêtement de façade</strong> inflammable propage le feu : 72 morts. En 2024, l’enquête '
                       'publique conclut que toutes ces morts étaient <strong>évitables</strong>.'),
             'legende': 'Londres, juin 2017 : la tour Grenfell, noircie par l’incendie, vue depuis les maisons d’un quartier voisin.', 'credit': 'Photo : Matt Brown, CC BY 2.0'},
            {'annee': '2026', 'repere': '1er mai · La fin des expulsions sans motif',
             'titre': 'L’État revient : il protège les locataires et promet 1,5 million de logements neufs.',
             'texte': ('La loi sur les droits des locataires interdit aux bailleurs de chasser un locataire '
                       '<strong>sans motif</strong> : 11 millions de personnes sont concernées. Mais la construction '
                       'piétine : environ <strong>200 000</strong> logements par an, loin des 300 000 visés.'),
             'legende': 'Coxhoe (comté de Durham), 17 février 2024 : le chantier d’un lotissement de maisons neuves.', 'credit': 'Photo : David Robinson, CC BY-SA 2.0'},
        ],
        'chiffres': [
            {'etiquette': 'Prix d’un logement en années de salaire (2025)', 'grand': '7,6 ans',
             'barres': [('Nord-Est', '5,0', 5.0, 'e'), ('Angleterre', '7,6', 7.6, 'r'), ('Londres', '10,6', 10.6, 'e')],
             'texte': ('À Londres, un logement moyen coûte <strong>plus de dix ans</strong> de salaire.')},
            {'etiquette': 'Propriétaires parmi les 25-34 ans', 'grand': '43 %',
             'barres': [('2003-2004', '59 %', 59, 'e'), ('2025-2026', '43 %', 43, 'r')],
             'texte': ('La propriété recule chez les jeunes : <strong>42 %</strong> louent dans le privé.')},
            {'etiquette': 'Ménages en hébergement temporaire (juin 2026)', 'grand': '136 280',
             'barres': [('Tous les ménages', '136 280', 136280, 'r'), ('Avec enfants', '86 840', 86840, 'e')],
             'texte': ('Un <strong>record</strong> : ces familles attendent un vrai logement en foyer ou à l’hôtel.')},
            {'etiquette': 'Logements neufs depuis juillet 2024 (Angleterre)', 'grand': '478 500',
             'barres': [('Objectif d’ici 2029', '1,5 M', 1500000, 'e'), ('Fait en nov. 2026', '478 500', 478500, 'r')],
             'texte': ('Après deux ans et demi, environ <strong>un tiers</strong> de l’objectif est atteint.')},
        ],
        'dates_s': 'la plus récente en premier : quand l’État protège ou construit, quand le marché prend la main',
        'sens': {'v': '▲ L’État protège ou construit', 'r': '▼ Le marché prend la main'},
        'dates': [
            {'date': '18 déc. 2025', 'sens': 'v', 'titre': 'La loi sur l’urbanisme',
             'texte': ('Elle doit <strong>accélérer les permis</strong> pour les logements et les grands équipements.')},
            {'date': '21 nov. 2024', 'sens': 'v', 'titre': 'Le Right to Buy freiné',
             'texte': ('Les remises sont plafonnées entre <strong>16 000 et 38 000 £</strong>, contre 136 400 £ à Londres.')},
            {'date': '15 janv. 1989', 'sens': 'r', 'titre': 'Les baux courts',
             'texte': ('Avec la section 21, un bailleur peut reprendre son logement <strong>sans motif</strong>.')},
            {'date': '1er déc. 1977', 'sens': 'v', 'titre': 'Le devoir de loger',
             'texte': ('Les communes doivent loger les <strong>sans-abri prioritaires</strong>, comme les familles.')},
            {'date': '16 nov. 1966', 'sens': 'v', 'titre': '« Cathy Come Home »',
             'texte': ('Ce téléfilm de Ken Loach sur une famille à la rue <strong>bouleverse</strong> le pays.')},
        ],
        'article_resume': ('Le 11 novembre 2026, l’Espagne connaît sa première <strong>grève générale</strong> depuis '
                           '2012, contre la crise du logement : le loyer moyen y frôle le salaire d’un jeune.'),
        'sources': [
            {'date': '10 déc. 2026',
             'texte': ('<strong>403 378</strong> personnes sont sans domicile en Angleterre, dont 181 355 enfants : '
                       'une personne sur 146.')},
            {'date': '26 nov. 2026',
             'texte': ('<strong>203 690</strong> logements ont été ajoutés en 2025-2026, 2 % de moins que l’année '
                       'précédente.')},
            {'date': '26 mars 2026',
             'texte': ('Depuis 2021, les salaires ont augmenté de 25 % et les prix de 5 % : le logement redevient '
                       'un peu <strong>plus abordable</strong>.')},
        ],
    },
    'en': {
        'ligne': 'United Kingdom · Fiche 25 · 5-minute read',
        'maj': '11 December 2026',
        'titre_h1': 'Housing<br>in Britain',
        'intro': ('In the UK, housing lies at the heart of the cost-of-living crisis: buying a home costs nearly '
                  '<strong>eight years’ pay</strong>, private renters spend a third of their income on it, and '
                  'thousands of homeless families wait in <strong>temporary accommodation</strong>. One question '
                  'divides the country: should the state become a builder again, or leave it to the market?'),
        'citation': ('“What is our task? To make Britain a fit country for heroes to '
                     '<span style="white-space:nowrap">live in.”</span>'),
        'citation_src': 'David Lloyd George, speech in Wolverhampton, 23 November 1918',
        'heros_alt': ('A row of green and blue tents on a wet London pavement, in front of shop windows and a wall '
                      'covered in graffiti'),
        'heros_legende': ('London, 4 April 2024: homeless people’s tents lined up on the pavement of Tottenham Court '
                          'Road, in Camden.'),
        'heros_credit': 'Photo: Jim Osley, CC BY-SA 2.0',
        'idees': [
            {'annee': '1919', 'repere': '31 July · The Addison Act',
             'titre': 'After 1918, the state became a builder: councils built homes and rented them out.',
             'texte': ('To house soldiers back from the front, the Addison Act funded <strong>council houses</strong>, '
                       'built and let by local authorities. Of the 500,000 promised, 213,000 were built; by the late '
                       '1970s, social housing was home to <strong>nearly a third</strong> of households.'),
             'legende': 'Dagenham (London), 2005: houses on the Becontree estate, built by the London County Council from 1921 to 1934 for the war’s “heroes”.', 'credit': 'Photo: Glyn Baker, CC BY-SA 2.0'},
            {'annee': '1980', 'repere': '3 October · The Right to Buy',
             'titre': 'The Right to Buy sold social housing to its tenants without replacing it.',
             'texte': ('The 1980 Act let council tenants buy their homes at a discount of <strong>33 to 50%</strong>. '
                       'Many became owners, but councils built few new homes: the share of social housing fell from '
                       '31% to <strong>16%</strong> of households.'),
             'legende': 'Alverthorpe (Wakefield), 1959: an estate of council houses; from 1980, their tenants could buy them.', 'credit': 'Photo: Euchiasmus, CC BY-SA 2.0'},
            {'annee': '1996', 'repere': 'September · The first buy-to-let loan',
             'titre': 'Private renting became an investment again, and a whole generation stayed tenants.',
             'texte': ('Loans designed to buy a home and let it out turned ordinary people into '
                       '<strong>landlords</strong>. Private renting has doubled since 2002 and houses 19% of '
                       'households. The young pay the price: private renters spend <strong>34%</strong> of their '
                       'income on housing.'),
             'legende': 'Streatham (London), 20 July 2026: estate agents’ boards, “Let By” and “Sold”, outside a housing development.', 'credit': 'Photo: Matt From London, CC BY 4.0'},
            {'annee': '2017', 'repere': '14 June · The Grenfell Tower fire',
             'titre': 'The Grenfell fire showed how poorly social housing tenants had been protected.',
             'texte': ('In this council tower in Kensington, one of London’s richest boroughs, flammable '
                       '<strong>cladding</strong> spread the fire: 72 people died. In 2024, the public inquiry concluded '
                       'that every one of those deaths was <strong>avoidable</strong>.'),
             'legende': 'London, June 2017: Grenfell Tower, blackened by the fire, seen from the houses of a nearby street.', 'credit': 'Photo: Matt Brown, CC BY 2.0'},
            {'annee': '2026', 'repere': '1 May · The end of no-fault evictions',
             'titre': 'The state is back: it protects renters and promises 1.5 million new homes.',
             'texte': ('The Renters’ Rights Act bans landlords from evicting a tenant <strong>without a '
                       'reason</strong>: 11 million people are covered. But building is stalling: about '
                       '<strong>200,000</strong> homes a year, far from the 300,000 needed.'),
             'legende': 'Coxhoe (County Durham), 17 February 2024: a building site for an estate of new houses.', 'credit': 'Photo: David Robinson, CC BY-SA 2.0'},
        ],
        'chiffres': [
            {'etiquette': 'House prices in years of earnings (2025)', 'grand': '7.6 years',
             'barres': [('North East', '5.0', 5.0, 'e'), ('England', '7.6', 7.6, 'r'), ('London', '10.6', 10.6, 'e')],
             'texte': ('In London, an average home costs <strong>over ten years</strong> of earnings.')},
            {'etiquette': 'Homeowners among 25 to 34-year-olds', 'grand': '43%',
             'barres': [('2003-04', '59%', 59, 'e'), ('2025-26', '43%', 43, 'r')],
             'texte': ('Ownership is falling among the young: <strong>42%</strong> rent privately.')},
            {'etiquette': 'Households in temporary accommodation (June 2026)', 'grand': '136,280',
             'barres': [('All households', '136,280', 136280, 'r'), ('With children', '86,840', 86840, 'e')],
             'texte': ('A <strong>record</strong>: these families wait for a real home in hostels or hotels.')},
            {'etiquette': 'New homes since July 2024 (England)', 'grand': '478,500',
             'barres': [('Target by 2029', '1.5 m', 1500000, 'e'), ('Done by Nov. 2026', '478,500', 478500, 'r')],
             'texte': ('After two and a half years, about <strong>a third</strong> of the target has been met.')},
        ],
        'dates_s': 'most recent first: when the state protects or builds, when the market takes over',
        'sens': {'v': '▲ The state protects or builds', 'r': '▼ The market takes over'},
        'dates': [
            {'date': '18 Dec. 2025', 'sens': 'v', 'titre': 'The planning law',
             'texte': ('It is meant to <strong>speed up planning permission</strong> for homes and infrastructure.')},
            {'date': '21 Nov. 2024', 'sens': 'v', 'titre': 'The Right to Buy curbed',
             'texte': ('Discounts are capped at <strong>£16,000 to £38,000</strong>, down from £136,400 in London.')},
            {'date': '15 Jan. 1989', 'sens': 'r', 'titre': 'Short tenancies',
             'texte': ('With section 21, a landlord can take back a home <strong>without a reason</strong>.')},
            {'date': '1 Dec. 1977', 'sens': 'v', 'titre': 'The duty to house',
             'texte': ('Councils must house <strong>homeless people in priority need</strong>, such as families.')},
            {'date': '16 Nov. 1966', 'sens': 'v', 'titre': '“Cathy Come Home”',
             'texte': ('Ken Loach’s TV play about a family made homeless <strong>shocks</strong> the country.')},
        ],
        'article_resume': ('On 11 November 2026, Spain held its first <strong>general strike</strong> since 2012, '
                           'against the housing crisis: the average rent there is close to a young person’s wage.'),
        'sources': [
            {'date': '10 Dec. 2026',
             'texte': ('<strong>403,378</strong> people are homeless in England, including 181,355 children: one '
                       'person in 146.')},
            {'date': '26 Nov. 2026',
             'texte': ('<strong>203,690</strong> homes were added in 2025-26, 2% fewer than the year before.')},
            {'date': '26 Mar. 2026',
             'texte': ('Since 2021, earnings have risen by 25% and prices by 5%: housing is becoming a little '
                       '<strong>more affordable</strong>.')},
        ],
    },
}
