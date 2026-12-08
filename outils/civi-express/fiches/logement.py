"""Fiche express États-Unis n° 26 : le logement et les sans-abri (décembre 2026).

Faite à la demande du propriétaire (« fiche 26 »), le 8 décembre 2026, et mise en ligne directement comme les fiches 03 à 25.
Périmètre : la crise du logement (zonage, logement public, locataires) et le sans-abrisme (villes chères, Housing First contre
« Treatment First »). Ne reprend ni Levittown et l'accession à la propriété (fiche 17, le rêve américain), ni la pauvreté et
la citation de Roosevelt de 1937 (fiche 18), ni le taux des crédits immobiliers du sujet « L'Amérique inabordable ».

Faits vérifiés le 8 décembre 2026 (recherche web) :
- Sotomayor, opinion dissidente, City of Grants Pass v. Johnson, 28 juin 2024 : « Sleep is a biological necessity, not a
  crime. » (texte de l'arrêt, supremecourt.gov, lu) ; arrêt rendu par 6 voix contre 3, opinion de Gorsuch : les villes peuvent
  punir le fait de camper dans l'espace public, ce n'est pas une peine « cruelle et inhabituelle ».
- Village of Euclid v. Ambler Realty Co., 22 novembre 1926 : la Cour suprême valide le zonage (séparation des usages du sol).
- New York Times, 18 juin 2019 (Badger et Bui) : dans beaucoup de villes, construire autre chose qu'une maison individuelle est
  interdit sur environ 75 % des terrains résidentiels (Los Angeles 75 %, Seattle 81 %, San José 94 %).
- Pruitt-Igoe (Saint-Louis) : premier dynamitage le 16 mars 1972 ; la photo (HUD, domaine public) montre la deuxième démolition,
  en avril 1972.
- CBPP : un seul ménage locataire éligible sur quatre reçoit une aide fédérale au loyer.
- Harvard JCHS, State of the Nation's Housing 2026 (17 juin 2026) : 22,7 millions de ménages locataires (49 %) consacrent plus de
  30 % de leurs revenus au logement en 2024, record pour la 4e année ; 83 % des locataires gagnant moins de 30 000 $ ; loyers
  29 % plus chers début 2026 qu'en 2020.
- Rent Guidelines Board de New York, 25 juin 2026 : gel des loyers voté par 7 voix contre 1, pour environ 1 million de logements
  à loyer stabilisé, du 1er octobre 2026 au 30 septembre 2027 (CNN, NY1).
- HUD : 771 480 sans-abri en janvier 2024 (record), 745 652 en janvier 2025 (266 320 dehors, soit 36 %), 698 425 en janvier 2026
  (−6,3 %, communiqué du 6 novembre 2026, qui annonce le passage du « Housing First » au « Treatment First ») ; sans-abrisme
  chronique en hausse de 1 % entre 2025 et 2026 (NAEH, via NAHRO).
- NPR et KFF Health News, 29 novembre 2026 : environ 40 milliards de dollars dépensés par la Californie depuis 2019 (bureau
  d'analyse du Parlement de l'État) ; près de 182 000 sans-abri, presque un quart du pays ; 64 % dorment dehors, le taux le plus
  élevé du pays ; sans-abrisme en hausse de 20,3 % de 2019 à 2025.
- Décret 14321 « Ending Crime and Disorder on America's Streets », 24 juillet 2025 : encourage l'internement (« civil
  commitment ») et détourne les financements du Housing First.
- Moratoire sur les expulsions : la Cour suprême y met fin le 26 août 2021 (6 voix contre 3 : le Congrès doit l'autoriser).
- Oregon, loi HB 2001 signée par Kate Brown le 8 août 2019 : première loi d'un État qui autorise les duplex dans les villes de plus
  de 10 000 habitants.
- McKinney Act, signé par Reagan le 22 juillet 1987 : première grande réponse fédérale au sans-abrisme.
- Housing Act de 1937 (Wagner-Steagall), 1er septembre 1937 : subventions fédérales aux offices locaux de logement public.
De mémoire (non revérifié en ligne) : Pruitt-Igoe, inauguré dans les années 1950, devenu le symbole de l'échec des grands ensembles
(ségrégation, abandon de l'entretien) ; les bons de logement (Section 8) créés en 1974 et les longues listes d'attente ; les taux
de sans-abrisme les plus élevés dans les villes chères plutôt que dans les États pauvres (Colburn et Aldern, « Homelessness Is a
Housing Problem », 2022) ; Newsom gouverneur depuis janvier 2019 ; le Housing First (loger d'abord, sans condition, puis soigner).
"""

FICHE = {
    'slug': 'le-logement-et-les-sans-abri',
    'surligne': 'rgba(170,120,90,.22)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Logement et sans-abri',
             'titre_fr': 'Le logement et les sans-abri · Civilisation anglophone',
             'titre_en': 'Housing and homelessness · Civilisation anglophone',
             'description': ('Fiche express sur le logement et les sans-abri aux États-Unis : zonage, logement public, '
                             'loyers, sans-abrisme dans les villes chères, Housing First contre punition. En anglais, avec une '
                             'version française.')},
    'heros': {'img': 'heros', 'cadre': '48% 50%'},
    'idees': [
        {'img': 'zonage', 'cadre': '50% 50%'},
        {'img': 'pruitt', 'cadre': '50% 50%'},
        {'img': 'loyers', 'cadre': '45% 50%'},
        {'img': 'sf', 'cadre': '35% 50%'},
        {'img': 'campement', 'cadre': '60% 60%'},
    ],
    'images': {
        'heros': 'images/logement-heros.webp',
        'zonage': 'images/logement-zonage.webp',
        'pruitt': 'images/logement-pruitt.webp',
        'loyers': 'images/logement-loyers.webp',
        'sf': 'images/logement-sf.webp',
        'campement': 'images/logement-campement.webp',
        'article': '../../../../actualites/en/images/mamdani-taxation-riches-2026.webp',
    },
    'mots': [
        ('homelessness', 'le sans-abrisme'),
        ('a homeless shelter', 'un centre d’hébergement'),
        ('an encampment', 'un campement'),
        ('to be evicted', 'être expulsé de son logement'),
        ('a tenant', 'un locataire'),
        ('a landlord', 'un propriétaire bailleur'),
        ('zoning', 'le zonage'),
        ('public housing', 'le logement public'),
        ('a housing voucher', 'une aide au loyer'),
        ('NIMBY (not in my backyard)', 'le refus des riverains'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/mamdani-taxation-riches-2026.html',
        'img': 'article',
        'alt': 'Zohran Mamdani, maire de New York',
        'meta': 'États-Unis · mai 2026',
        'titre': 'Mamdani et la taxation des riches : New York teste le socialisme démocratique',
    },
    'sources': [
        {'org': 'NPR', 'fond': '#e6eef9', 'coul': '#1f4e96',
         'liens': [('https://www.npr.org/2026/11/29/nx-s1-6053126/gov-gavin-newsom-homelessness-californias-crisis',
                    'NPR : California’s homelessness crisis remains')]},
        {'org': 'HUD', 'fond': '#f5ebe1', 'coul': '#7b4a26',
         'liens': [('https://www.hud.gov/news/hud-no-26-090',
                    'HUD : The largest decrease in homelessness on record')]},
        {'org': 'CNN', 'fond': '#fbe9ea', 'coul': '#b3282d',
         'liens': [('https://www.cnn.com/2026/06/25/us/new-york-city-rent-board-approves-freeze',
                    'CNN : New York freezes the rent on 1 million apartments')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 26 · à lire en 5 minutes',
        'maj': '8 décembre 2026',
        'titre_h1': 'Le logement et les sans-abri',
        'h1_taille': 62,
        'intro': ('Dans le pays le plus riche du monde, se loger est devenu le premier poste de dépense et la première '
                  'angoisse de millions de ménages. Les loyers flambent dans les grandes villes, et des '
                  '<strong>campements de tentes</strong> s’installent au pied des gratte-ciel. Une question divise le pays : '
                  'le sans-abrisme est-il un problème de <strong>prix du logement</strong> ou de drogue, faut-il '
                  '<strong>loger</strong> ou punir ?'),
        'citation': '« Le sommeil est une nécessité biologique, pas un <span style="white-space:nowrap">crime. »</span>',
        'citation_src': ('Sonia Sotomayor, juge à la Cour suprême, opinion dissidente, arrêt City of Grants Pass v. Johnson, '
                         '28 juin 2024 (« Sleep is a biological necessity, not a crime », traduit)'),
        'heros_alt': ('Un homme assis dans sa tente et une femme sur une chaise pliante, sur un trottoir de Skid Row, à Los Angeles'),
        'heros_legende': ('Los Angeles, 8 juillet 2018 : à Skid Row, dans le centre-ville, un homme et une femme sans abri '
                          'près de leur tente, sur le trottoir.'),
        'heros_credit': 'Photo : Russ Allison Loar, CC BY-SA 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1926', 'repere': '22 nov. · L’arrêt Euclid v. Ambler',
             'titre': 'La pénurie de logements est fabriquée par les règles locales.',
             'texte': ('Depuis 1926, chaque ville décide de ce qu’on peut bâtir sur son sol. Dans beaucoup d’entre elles, '
                       'environ <strong>trois quarts</strong> des terrains résidentiels sont réservés aux maisons '
                       'individuelles. Les riverains bloquent les immeubles : on construit trop peu, et les '
                       '<strong>prix montent</strong>.'),
             'legende': ('Chandler (Arizona), 19 août 2007 : vue d’avion d’un lotissement de maisons individuelles dans la '
                         'banlieue de Phoenix.'),
             'credit': 'Photo : Chris J, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '1972', 'repere': '16 mars · Pruitt-Igoe dynamité',
             'titre': 'L’État a renoncé à construire des logements et n’aide qu’une minorité à payer son loyer.',
             'texte': ('Les grands ensembles publics, mal entretenus et <strong>ségrégués</strong>, deviennent le symbole '
                       'de l’échec : à Saint-Louis, Pruitt-Igoe est rasé. Washington préfère alors aider à payer un loyer '
                       'privé, sans plus <strong>construire</strong> assez pour les plus modestes.'),
             'legende': ('Saint-Louis (Missouri), avril 1972 : un immeuble de Pruitt-Igoe s’effondre, dynamité, quelques '
                         'semaines après la première démolition du 16 mars.'),
             'credit': 'Photo : ministère du Logement (HUD), domaine public, via Wikimedia Commons'},
            {'annee': '2026', 'repere': '25 juin · New York gèle les loyers',
             'titre': 'Les locataires paient la crise : le loyer dévore leur budget.',
             'texte': ('Les loyers ont augmenté de <strong>29 %</strong> entre 2020 et 2026, plus vite que les salaires. Le '
                       'logement devient un <strong>enjeu électoral</strong> : à New York, le maire Mamdani, élu sur cette '
                       'promesse, obtient le gel des loyers d’un million de logements.'),
             'legende': ('Boston, 6 mai 2023 : « Rent control now! » (« L’encadrement des loyers, maintenant ! »), une banderole '
                         'de l’association de locataires City Life/Vida Urbana, accrochée à une grille.'),
             'credit': 'Photo : Scott Edmunds, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2019', 'repere': 'Newsom gouverneur de Californie',
             'titre': 'Le sans-abrisme est d’abord un problème de prix du logement, pas seulement de drogue.',
             'texte': ('Les sans-abri sont les plus nombreux dans les <strong>villes les plus chères</strong>, pas dans les '
                       'États les plus pauvres. La Californie a dépensé environ <strong>40 milliards de dollars</strong> '
                       'depuis 2019, sans enrayer la crise : sans logements abordables, l’argent ne suffit pas.'),
             'legende': ('San Francisco, 9 juin 2022 : dans le quartier de Mission, une personne sans abri devant une Tesla '
                         'garée.'),
             'credit': 'Photo : CarmenEsparzaAmoux, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '24 juil. · Le décret contre le « désordre »',
             'titre': 'Deux réponses s’affrontent : loger d’abord, ou soigner et punir d’abord.',
             'texte': ('Le <strong>Housing First</strong> donne un toit sans condition, puis soigne. Trump le juge coupable de '
                       'la crise : il pousse à démanteler les campements et à <strong>soigner de force</strong> les malades. '
                       'En 2026, le nombre de sans-abri recule, et chaque camp s’en attribue le mérite.'),
             'legende': ('Los Angeles, 25 septembre 2012 : dans le quartier de Highland Park, un campement de sans-abri '
                         'presque vide après une évacuation.'),
             'credit': 'Photo : Levi Clancy, CC BY-SA 4.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Sans-abri une nuit de janvier', 'grand': '698 425', 'taille': 44,
             'barres': [('2024 (record)', '771 480', 771480, 'r'), ('2026', '698 425', 698425, 'e')],
             'texte': ('Un recul de <strong>6 %</strong> en un an, mais le pays reste <strong>proche du record</strong> '
                       'de 2024.')},
            {'etiquette': 'Locataires qui consacrent plus de 30 % de leurs revenus au logement', 'grand': '49 %',
             'barres': [('Tous les locataires', '49 %', 49, 'e'), ('Revenus < 30 000 $', '83 %', 83, 'r')],
             'texte': ('Un <strong>record</strong> pour la quatrième année : les plus <strong>modestes</strong> sont '
                       'étranglés.')},
            {'etiquette': 'Ménages éligibles qui reçoivent une aide au loyer', 'grand': '1 sur 4',
             'barres': [('Aidés', '25 %', 25, 'e'), ('Sans aide', '75 %', 75, 'r')],
             'texte': ('L’aide fédérale n’est <strong>pas un droit</strong> : faute de crédits, la plupart restent '
                       '<strong>sur liste d’attente</strong>.')},
            {'etiquette': 'Sans-abri qui dorment dehors, 2025', 'grand': '64 %',
             'barres': [('Californie', '64 %', 64, 'r'), ('États-Unis', '36 %', 36, 'e')],
             'texte': ('La Californie, où le logement est le plus cher, compte près d’<strong>un quart</strong> des '
                       'sans-abri du pays, et le plus de <strong>tentes</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : l’État aide-t-il à se loger ?',
        'sens': {'v': '▲ L’État aide à se loger', 'r': '▼ L’État se retire ou punit'},
        'dates': [
            {'date': '28 juin 2024', 'sens': 'r', 'titre': 'L’arrêt Grants Pass',
             'texte': ('Par <strong>6 voix contre 3</strong>, la Cour suprême autorise les villes à <strong>punir</strong> '
                       'ceux qui dorment dehors, même faute de place en foyer.')},
            {'date': '26 août 2021', 'sens': 'r', 'titre': 'Fin du moratoire sur les expulsions',
             'texte': ('La Cour suprême met fin à la <strong>suspension des expulsions</strong> décidée pendant le Covid : '
                       'seul le Congrès pouvait la prolonger.')},
            {'date': '8 août 2019', 'sens': 'v', 'titre': 'L’Oregon autorise les duplex',
             'texte': ('Premier État à interdire le zonage <strong>réservé aux maisons individuelles</strong> dans ses '
                       'villes de plus de 10 000 habitants.')},
            {'date': '22 juil. 1987', 'sens': 'v', 'titre': 'Le McKinney Act',
             'texte': ('Reagan signe, à contrecœur, la première grande <strong>loi fédérale</strong> d’aide aux sans-abri : '
                       'foyers, soins, <strong>accueil d’urgence</strong>.')},
            {'date': '1er sept. 1937', 'sens': 'v', 'titre': 'Le Housing Act',
             'texte': ('Washington finance pour la première fois des <strong>logements publics</strong>, bâtis et gérés par '
                       'les <strong>villes</strong>.')},
        ],
        'article_resume': ('Maire de New York depuis janvier 2026, Zohran Mamdani a promis une ville <strong>abordable</strong> '
                           'et le <strong>gel des loyers</strong>, financés en taxant les ultra-riches.'),
        'sources': [
            {'date': '29 nov. 2026',
             'texte': ('Après huit ans et environ <strong>40 milliards de dollars</strong>, Gavin Newsom quitte le pouvoir : '
                       'la crise des sans-abri de Californie reste entière.')},
            {'date': '6 nov. 2026',
             'texte': ('Le ministère du Logement annonce une <strong>baisse record</strong> du nombre de sans-abri et '
                       'remplace le Housing First par le « Treatment First ».')},
            {'date': '25 juin 2026',
             'texte': ('À New York, les loyers d’un <strong>million de logements</strong> sont gelés pour un an, comme '
                       'l’avait promis le maire Mamdani.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 26 · 5-minute read',
        'maj': '8 December 2026',
        'titre_h1': 'Housing and homelessness',
        'h1_taille': 62,
        'intro': ('In the richest country in the world, housing has become the biggest expense and the biggest worry of '
                  'millions of households. Rents are soaring in big cities, and <strong>tent encampments</strong> spring up '
                  'at the foot of skyscrapers. One question divides the country: is homelessness a problem of '
                  '<strong>housing costs</strong> or of drugs, and should people be <strong>housed</strong> or punished?'),
        'citation': '“Sleep is a biological necessity, not a <span style="white-space:nowrap">crime.”</span>',
        'citation_src': ('Sonia Sotomayor, Supreme Court justice, dissenting opinion in City of Grants Pass v. Johnson, '
                         '28 June 2024'),
        'heros_alt': 'A man sits in his tent and a woman on a folding chair, on a sidewalk in Skid Row, Los Angeles',
        'heros_legende': ('Los Angeles, 8 July 2018: in Skid Row, downtown, a homeless man and woman by their tent, on the sidewalk.'),
        'heros_credit': 'Photo: Russ Allison Loar, CC BY-SA 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1926', 'repere': '22 Nov. · Euclid v. Ambler',
             'titre': 'The housing shortage is made by local rules.',
             'texte': ('Since 1926, each city has decided what can be built on its land. In many of them, about '
                       '<strong>three quarters</strong> of residential land is reserved for detached houses. Neighbors block '
                       'apartment buildings: too little gets built, and <strong>prices rise</strong>.'),
             'legende': ('Chandler, Arizona, 19 August 2007: aerial view of a subdivision of detached houses outside Phoenix.'),
             'credit': 'Photo: Chris J, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '1972', 'repere': '16 March · Pruitt-Igoe demolished',
             'titre': 'The state stopped building homes and only helps a minority pay the rent.',
             'texte': ('Public housing projects, poorly maintained and <strong>segregated</strong>, become the symbol of '
                       'failure: in St. Louis, Pruitt-Igoe is torn down. Washington then prefers to help pay private rents, '
                       'without <strong>building</strong> enough for the poorest.'),
             'legende': ('St. Louis, Missouri, April 1972: a Pruitt-Igoe building collapses, dynamited, a few weeks after the '
                         'first demolition on 16 March.'),
             'credit': 'Photo: U.S. Department of Housing and Urban Development, public domain, via Wikimedia Commons'},
            {'annee': '2026', 'repere': '25 June · New York freezes rents',
             'titre': 'Renters pay for the crisis: rent eats up their budget.',
             'texte': ('Rents rose by <strong>29%</strong> between 2020 and 2026, faster than wages. Housing becomes an '
                       '<strong>election issue</strong>: in New York, Mayor Mamdani, elected on that promise, gets the rent '
                       'frozen for a million apartments.'),
             'legende': ('Boston, 6 May 2023: “Rent control now!”, a banner of the tenants’ group City Life/Vida Urbana, hung on a '
                         'fence.'),
             'credit': 'Photo: Scott Edmunds, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2019', 'repere': 'Newsom becomes governor of California',
             'titre': 'Homelessness is first a problem of housing costs, not just of drugs.',
             'texte': ('Homeless people are most numerous in the <strong>most expensive cities</strong>, not in the poorest '
                       'states. California has spent about <strong>$40 billion</strong> since 2019 without ending the crisis: '
                       'without affordable homes, money is not enough.'),
             'legende': ('San Francisco, 9 June 2022: in the Mission District, a homeless person in front of a parked Tesla.'),
             'credit': 'Photo: CarmenEsparzaAmoux, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '24 July · The order against “disorder”',
             'titre': 'Two answers clash: housing first, or treatment and punishment first.',
             'texte': ('<strong>Housing First</strong> provides a home with no strings attached, then treatment. Trump blames it '
                       'for the crisis: he pushes to clear encampments and to <strong>treat the sick by force</strong>. In '
                       '2026, homelessness falls, and each side claims the credit.'),
             'legende': ('Los Angeles, 25 September 2012: in Highland Park, a homeless encampment almost empty after a sweep.'),
             'credit': 'Photo: Levi Clancy, CC BY-SA 4.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Homeless people on one January night', 'grand': '698,425', 'taille': 44,
             'barres': [('2024 (record)', '771,480', 771480, 'r'), ('2026', '698,425', 698425, 'e')],
             'texte': ('A <strong>6%</strong> drop in a year, but the country remains <strong>close to the record</strong> '
                       'of 2024.')},
            {'etiquette': 'Renters spending over 30% of income on housing', 'grand': '49%',
             'barres': [('All renters', '49%', 49, 'e'), ('Income < $30,000', '83%', 83, 'r')],
             'texte': ('A <strong>record</strong> for the fourth year running: the <strong>poorest</strong> are being '
                       'squeezed.')},
            {'etiquette': 'Eligible households receiving rental assistance', 'grand': '1 in 4',
             'barres': [('Helped', '25%', 25, 'e'), ('No help', '75%', 75, 'r')],
             'texte': ('Federal help is <strong>not a right</strong>: for lack of funds, most stay <strong>on a '
                       'waiting list</strong>.')},
            {'etiquette': 'Homeless people sleeping outside, 2025', 'grand': '64%',
             'barres': [('California', '64%', 64, 'r'), ('United States', '36%', 36, 'e')],
             'texte': ('California, where housing costs the most, has nearly <strong>a quarter</strong> of the nation’s '
                       'homeless, and the most <strong>tents</strong>.')},
        ],
        'dates_s': 'most recent first: does the state help people find a home?',
        'sens': {'v': '▲ The state helps people find a home', 'r': '▼ The state pulls back or punishes'},
        'dates': [
            {'date': '28 June 2024', 'sens': 'r', 'titre': 'City of Grants Pass v. Johnson',
             'texte': ('By <strong>6 votes to 3</strong>, the Supreme Court lets cities <strong>punish</strong> people who '
                       'sleep outside, even when shelters are full.')},
            {'date': '26 Aug. 2021', 'sens': 'r', 'titre': 'The end of the eviction moratorium',
             'texte': ('The Supreme Court ends the <strong>pause on evictions</strong> ordered during Covid: only Congress '
                       'could extend it.')},
            {'date': '8 Aug. 2019', 'sens': 'v', 'titre': 'Oregon legalizes duplexes',
             'texte': ('The first state to ban zoning <strong>reserved for detached houses</strong> in its cities of more '
                       'than 10,000 people.')},
            {'date': '22 July 1987', 'sens': 'v', 'titre': 'The McKinney Act',
             'texte': ('Reagan reluctantly signs the first major <strong>federal law</strong> to help the homeless: shelters, '
                       'health care, <strong>emergency aid</strong>.')},
            {'date': '1 Sept. 1937', 'sens': 'v', 'titre': 'The Housing Act',
             'texte': ('For the first time, Washington funds <strong>public housing</strong>, built and run by '
                       '<strong>cities</strong>.')},
        ],
        'article_resume': ('Mayor of New York since January 2026, Zohran Mamdani has promised an <strong>affordable</strong> '
                           'city and a <strong>rent freeze</strong>, paid for by taxing the ultra-rich.'),
        'sources': [
            {'date': '29 Nov. 2026',
             'texte': ('After eight years and about <strong>$40 billion</strong>, Gavin Newsom leaves office: California’s '
                       'homelessness crisis is still there.')},
            {'date': '6 Nov. 2026',
             'texte': ('The Housing Department announces a <strong>record drop</strong> in homelessness and replaces Housing '
                       'First with “Treatment First”.')},
            {'date': '25 June 2026',
             'texte': ('In New York, rents on <strong>a million apartments</strong> are frozen for a year, as Mayor Mamdani had '
                       'promised.')},
        ],
    },
}
