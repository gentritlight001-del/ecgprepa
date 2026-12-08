"""Fiche express États-Unis n° 20 : La frontière avec le Mexique (décembre 2026).

Faite à la demande du propriétaire (« Fiche 20 »), le 7 décembre 2026. Périmètre : la frontière elle-même (tracé, travail,
commerce, mur, asile). Ne reprend ni l'histoire générale de l'immigration, les sans-papiers et les expulsions par l'ICE
(fiche 19), ni l'urgence nationale de 2019 et le veto sur le mur (fiche 10, le Congrès), ni la Garde nationale à Los Angeles
(fiche 08), ni les droits de douane (fiche à venir).

Faits vérifiés le 7 décembre 2026 (recherche web ; axios.com, wola.org et pewresearch.org sont bloqués pour les outils de la
session : liens lus dans les résultats de recherche, pas ouverts) :
- Traité de Guadalupe Hidalgo (2 février 1848) : le Mexique cède 55 % de son territoire (National Archives, Library of Congress).
- Programme Bracero : accord du 4 août 1942, 4,5 à 4,6 millions de contrats jusqu'en 1964 (History.com, Stanford).
- Opération Gatekeeper, octobre 1994, San Diego : les passages repoussés vers le désert (DOJ OIG, UC Davis).
- OIM : 686 morts et disparus à la frontière en 2022, route terrestre la plus meurtrière du monde.
- Discours du 16 juin 2015 (Trump Tower) : « I will build a great, great wall on our southern border, and I will have Mexico pay
  for that wall » (Washington Times, ABC).
- Premier mandat : 453 miles de barrière, dont 52 miles là où il n'y en avait pas (PolitiFact, GAO).
- Décembre 2023 : 249 785 arrestations de la police des frontières à la frontière sud-ouest, record mensuel (CBP).
- Exercice 2022 : 2,2 millions d'arrestations ; exercice 2026 : 98 708 (chiffre provisoire du DHS), plus bas depuis 1968.
- Commerce de biens 2025 : 872,8 Md$ avec le Mexique, premier partenaire pour la 3e année ; 712,8 Md$ avec le Canada (CRS, USTR).
- Envois de fonds vers le Mexique : 64,7 Md$ en 2024 (record), 61,8 Md$ en 2025, première baisse en 11 ans (Banxico).
- Agents de la police des frontières : 4 139 en 1992 (CBP) ; près de 19 000 en 2024 (CS Monitor).
- Secure Fence Act signé le 26 octobre 2006 (Sénat 80-19), 700 miles prévus, 649 achevés en mai 2011.
- Opération « Wetback » lancée le 10 juin 1954 en Californie et en Arizona (dates de 9 au 17 juin selon les sources).
- Fin du titre 42 le 11 mai 2023.
- Big Bend : la Cour suprême autorise la reprise du chantier (AP, 9 novembre 2026) ; Axios, 17 novembre 2026 : environ 619 miles de
  mur principal restent à construire ; WOLA, novembre 2026 : les démocrates gagnent les 10 circonscriptions de la frontière.
- Vidéo : NBC News, « Supreme Court clears way for border wall construction in Big Bend area in Texas » (oEmbed vérifié).
De mémoire (non revérifié en ligne) : longueur d'environ 3 100 km ; ACEUM signé le 30 novembre 2018 à Buenos Aires ; décret sur le
mur du 25 janvier 2017 ; ALENA en vigueur le 1er janvier 1994 ; proclamation d'urgence à la frontière du 20 janvier 2025.
"""

FICHE = {
    'slug': 'la-frontiere-avec-le-mexique',
    'surligne': 'rgba(140,140,40,.25)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'La frontière avec le Mexique',
             'titre_fr': 'La frontière avec le Mexique · Civilisation anglophone',
             'titre_en': 'The US-Mexico border · Civilisation anglophone',
             'description': ('Fiche express sur la frontière entre les États-Unis et le Mexique : une frontière née d’une guerre, '
                             'le programme Bracero, l’ALENA et le désert, le mur, la crise de l’asile et la fermeture depuis 2025. '
                             'En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '30% 50%'},
    'idees': [
        {'img': 'borne', 'cadre': '40% 50%'},
        {'img': 'bracero', 'cadre': '50% 60%'},
        {'img': 'croix', 'cadre': '50% 50%'},
        {'img': 'prototypes', 'cadre': '50% 50%'},
        {'img': 'fermeture', 'cadre': '50% 50%'},
    ],
    'images': {
        'heros': 'images/front-heros.webp',
        'borne': 'images/front-cession-1848.webp',
        'bracero': 'images/front-bracero.webp',
        'croix': 'images/immigration-mur-tijuana.webp',
        'prototypes': 'images/front-prototypes.webp',
        'fermeture': 'images/front-2025.webp',
        'article': '../../../../actualites/es/images/mx-chapo-isidro-arrestation-2026.webp',
    },
    'mots': [
        ('the southern border', 'la frontière sud'),
        ('a port of entry', 'un poste-frontière'),
        ('the Border Patrol', 'la police des frontières'),
        ('an asylum seeker', 'un demandeur d’asile'),
        ('to seek asylum', 'demander l’asile'),
        ('a smuggler', 'un passeur'),
        ('a guest worker', 'un travailleur temporaire'),
        ('remittances', 'les fonds envoyés au pays'),
        ('free trade', 'le libre-échange'),
        ('a crackdown', 'un tour de vis'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/es/articles/mx-chapo-isidro-arrestation-2026.html',
        'img': 'article',
        'alt': 'Un homme au visage masqué d’un bandeau noir, encadré par deux soldats de l’armée mexicaine vus de dos',
        'meta': 'Mexique · novembre 2026',
        'titre': 'Mexique : l’armée capture « Chapo Isidro », l’un des dix fugitifs les plus recherchés du FBI',
    },
    'sources': [
        {'org': 'Axios', 'fond': '#fdeaea', 'coul': '#b0262c',
         'liens': [('https://www.axios.com/2026/11/17/trump-border-wall-texas-lawsuits-big-bend',
                    'Axios : Trump’s biggest project is running out of time'),
                   ('https://youtu.be/xU0GrSoTBzg', '▶ NBC News : Supreme Court clears the Big Bend wall (3 min)')]},
        {'org': 'WOLA', 'fond': '#e6f0f7', 'coul': '#1c5d8a',
         'liens': [('https://www.wola.org/2026/11/u-s-mexico-border-update-midterms-big-bend-fiscal-2026-data/',
                    'WOLA : U.S.-Mexico Border Update, November 2026')]},
        {'org': 'Pew Research Center', 'fond': '#e3f2ec', 'coul': '#16704f',
         'liens': [('https://www.pewresearch.org/short-reads/2026/02/02/migrant-encounters-at-the-us-mexico-border-are-at-'
                    'their-lowest-level-in-more-than-50-years/',
                    'Pew : Border encounters at a 50-year low')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 20 · à lire en 5 minutes',
        'maj': '7 décembre 2026',
        'titre_h1': 'La frontière avec le Mexique',
        'intro': ('La frontière entre les États-Unis et le Mexique s’étire sur environ <strong>3 100 kilomètres</strong>. '
                  'Elle sépare deux pays très inégaux mais inséparables, que travailleurs et marchandises relient chaque jour. '
                  'Le passage <strong>clandestin</strong> en a pourtant fait un sujet explosif de la vie politique américaine.'),
        'citation': ('« Je construirai un grand, un très grand mur sur notre frontière sud. Et je le ferai payer au '
                     '<span style="white-space:nowrap">Mexique. »</span>'),
        'citation_src': ('Donald Trump, discours de candidature, Trump Tower, New York, 16 juin 2015 (« I will build a great, '
                         'great wall on our southern border, and I will have Mexico pay for that wall », traduit)'),
        'heros_alt': 'La clôture frontière qui s’avance dans l’océan Pacifique, sur une plage au soleil couchant',
        'heros_legende': 'Border Field State Park (Californie), décembre 2014 : la clôture qui sépare San Diego de Tijuana s’avance jusque dans le Pacifique.',
        'heros_credit': 'Photo : Tony Webster, CC BY 2.0',
        'idees': [
            {'annee': '1848', 'repere': '2 févr. · Le traité de Guadalupe Hidalgo',
             'titre': 'La frontière est née d’une guerre : le Sud-Ouest américain a d’abord été mexicain.',
             'texte': ('Vaincu, le Mexique cède <strong>55 %</strong> de son territoire : la Californie, le Nevada, l’Utah, '
                       'l’Arizona, le Nouveau-Mexique. La frontière passe sur des habitants qui n’ont pas bougé : '
                       'l’<strong>héritage hispanique</strong> du Sud-Ouest est plus ancien que la frontière elle-même.'),
             'legende': 'En rouge, la cession mexicaine de 1848 : les terres que le Mexique cède aux États-Unis au traité de Guadalupe Hidalgo (le Texas, annexé en 1845, n’en fait pas partie).',
             'credit': 'Carte : Kballen / Wikimedia Commons, CC BY 3.0'},
            {'annee': '1942', 'repere': '4 août · Le programme Bracero',
             'titre': 'Pendant des décennies, l’Amérique ouvre la frontière quand elle a besoin de bras.',
             'texte': ('En pleine guerre, Washington fait venir des ouvriers agricoles mexicains sous contrat : '
                       '<strong>4,6 millions</strong> de contrats jusqu’en 1964. Ils récoltent sans droit de s’installer. Le '
                       'programme fermé, les besoins demeurent : l’immigration <strong>clandestine</strong> prend le relais.'),
             'legende': 'Los Angeles, 1942 : les premiers ouvriers mexicains du programme Bracero descendent du train, valises à la main.',
             'credit': 'Photo : Dorothea Lange / Farm Security Administration, domaine public'},
            {'annee': '1994', 'repere': '1er janv. · L’ALENA entre en vigueur',
             'titre': 'Depuis 1994, la frontière s’ouvre aux marchandises et se ferme aux hommes.',
             'texte': ('L’<strong>ALENA</strong> supprime les droits de douane l’année même où l’opération Gatekeeper '
                       'verrouille les passages urbains de San Diego. Les migrants traversent alors le désert : la frontière '
                       'devient la route terrestre la plus <strong>meurtrière</strong> du monde.'),
             'legende': 'Tijuana (Mexique), mai 2006 : sur le mur frontalier, des croix rappellent les migrants morts en tentant de passer ; l’une porte « No identificado ».',
             'credit': 'Photo : © Tomas Castelazo, www.tomascastelazo.com / Wikimedia Commons, CC BY-SA 4.0'},
            {'annee': '2017', 'repere': '25 janv. · Le décret sur le mur',
             'titre': 'Le mur est d’abord un symbole politique : il rassure plus qu’il n’arrête.',
             'texte': ('Promis « payé par le Mexique », il est financé par les contribuables américains, et fait surtout de '
                       '<strong>clôtures remplacées</strong>. Relancé en 2025, le chantier avance lentement. Or la drogue passe '
                       'surtout par les <strong>postes-frontières</strong>, que le mur ne ferme pas.'),
             'legende': 'Près de San Diego (Californie), 17 octobre 2017 : des ouvriers achèvent les prototypes du mur que le gouvernement va tester, le long de la frontière.',
             'credit': 'Photo : douanes et police des frontières américaines (CBP), domaine public'},
            {'annee': '2025', 'repere': '20 janv. · L’urgence à la frontière',
             'titre': 'Après la crise de l’asile, la frontière est presque fermée depuis 2025.',
             'texte': ('Fin 2023, près de <strong>250 000</strong> arrestations par mois : un record qui pèse sur l’élection '
                       'de 2024. Depuis 2025, l’<strong>asile</strong> est quasi suspendu, l’armée patrouille et les passages '
                       'tombent au plus bas depuis la fin des années 1960.'),
             'legende': 'Calexico (Californie), 4 juillet 2025 : un soldat de l’armée américaine patrouille à pied le long du mur, en appui de la police des frontières.',
             'credit': 'Photo : Dominic Atlas / armée américaine, domaine public'},
        ],
        'chiffres': [
            {'etiquette': 'Arrestations à la frontière, sur un an', 'grand': '98 700',
             'barres': [('2022', '2,2 M', 2206000, 'e'), ('2026', '98 700', 98700, 'r')],
             'texte': ('Le <strong>plus bas</strong> niveau depuis la fin des années 1960, vingt fois moins qu’en 2022, au plus '
                       'fort de la <strong>crise de l’asile</strong>.')},
            {'etiquette': 'Commerce de biens, 2025', 'grand': '873 Md$',
             'barres': [('Canada', '713 Md$', 712.8, 'e'), ('Mexique', '873 Md$', 872.8, 'r')],
             'texte': ('Le <strong>premier partenaire commercial</strong> des États-Unis depuis 2023 : voitures et pièces '
                       'détachées franchissent la frontière dans les <strong>deux sens</strong>.')},
            {'etiquette': 'Argent envoyé au Mexique par les émigrés', 'grand': '61,8 Md$',
             'barres': [('2024', '64,7 Md$', 64.7, 'e'), ('2025', '61,8 Md$', 61.8, 'r')],
             'texte': ('Une <strong>première baisse</strong> en onze ans : moins d’emplois pour les Mexicains des États-Unis et '
                       'la peur des <strong>expulsions</strong>.')},
            {'etiquette': 'Agents de la police des frontières', 'grand': '19 000',
             'barres': [('1992', '4 139', 4139, 'e'), ('2024', '≈ 19 000', 19000, 'r')],
             'texte': ('Des effectifs multipliés par <strong>plus de quatre</strong> en trente ans, appuyés par des drones, des '
                       'capteurs et, depuis 2025, des <strong>soldats</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : la frontière s’ouvre-t-elle ou se ferme-t-elle ?',
        'sens': {'v': '▲ La frontière s’ouvre', 'r': '▼ La frontière se ferme'},
        'dates': [
            {'date': 'nov. 2026', 'sens': 'r', 'titre': 'Le mur relancé à Big Bend',
             'texte': ('La Cour suprême autorise la reprise du chantier dans cette région sauvage du Texas, malgré l’opposition '
                       'd’<strong>élus</strong> et d’habitants des <strong>deux partis</strong>.')},
            {'date': '11 mai 2023', 'sens': 'v', 'titre': 'La fin du « titre 42 »',
             'texte': ('La règle sanitaire du Covid, qui permettait de <strong>refouler</strong> les migrants sans examiner leur '
                       'demande, prend fin : la procédure d’<strong>asile</strong> ordinaire reprend.')},
            {'date': '30 nov. 2018', 'sens': 'v', 'titre': 'L’ALENA devient l’ACEUM',
             'texte': ('Sous la pression de Donald Trump, les trois pays signent un nouvel accord de <strong>libre-échange</strong>, '
                       'plus exigeant pour l’<strong>automobile</strong>.')},
            {'date': '26 oct. 2006', 'sens': 'r', 'titre': 'La loi sur la clôture',
             'texte': ('George W. Bush signe une loi, votée par les <strong>deux partis</strong>, qui prévoit environ 1 100 km '
                       'de clôture : plus de <strong>1 000 km</strong> sont achevés en 2011.')},
            {'date': '10 juin 1954', 'sens': 'r', 'titre': 'L’opération « Wetback »',
             'texte': ('Sous Eisenhower, une <strong>campagne d’expulsions</strong> de Mexicains au nom injurieux commence. Le '
                       'gouvernement revendique plus d’un million d’arrestations, un chiffre <strong>contesté</strong>.')},
        ],
        'article_resume': ('Le 20 novembre 2026, l’armée mexicaine capture « Chapo Isidro », recherché par le FBI pour '
                           '<strong>narcoterrorisme</strong> : la frontière est aussi celle de la drogue et de la '
                           '<strong>coopération</strong> sécuritaire.'),
        'sources': [
            {'date': '17 nov. 2026',
             'texte': ('Le mur prend du <strong>retard</strong> : il reste environ 1 000 km de mur principal à construire, et '
                       'les <strong>procès</strong> se multiplient au Texas.')},
            {'date': 'nov. 2026',
             'texte': ('Des passages au plus bas et, aux <strong>élections de mi-mandat</strong>, les dix circonscriptions '
                       'de la frontière gagnées par les <strong>démocrates</strong>.')},
            {'date': '2 févr. 2026',
             'texte': ('Les passages à la frontière tombent à leur <strong>plus bas niveau</strong> depuis plus de '
                       '<strong>cinquante ans</strong>.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 20 · 5-minute read',
        'maj': '7 December 2026',
        'titre_h1': 'The US-Mexico border',
        'intro': ('The border between the United States and Mexico runs for about <strong>1,950 miles</strong>. It divides '
                  'two very unequal but inseparable countries, tied together every day by workers and goods. Yet '
                  '<strong>illegal</strong> crossings have made it an explosive issue in American politics.'),
        'citation': ('“I will build a great, great wall on our southern border, and I will have Mexico pay for that '
                     '<span style="white-space:nowrap">wall.”</span>'),
        'citation_src': 'Donald Trump, speech announcing his candidacy, Trump Tower, New York, 16 June 2015',
        'heros_alt': 'The border fence running into the Pacific Ocean, on a beach in the late afternoon sun',
        'heros_legende': 'Border Field State Park, California, December 2014: the fence that separates San Diego from Tijuana runs right into the Pacific.',
        'heros_credit': 'Photo: Tony Webster, CC BY 2.0',
        'idees': [
            {'annee': '1848', 'repere': '2 Feb · The Treaty of Guadalupe Hidalgo',
             'titre': 'The border was born of a war: the American Southwest was Mexican first.',
             'texte': ('Defeated, Mexico gives up <strong>55%</strong> of its territory: California, Nevada, Utah, Arizona, New '
                       'Mexico. The border moves over people who never moved: the Southwest’s <strong>Hispanic heritage</strong> '
                       'is older than the border itself.'),
             'legende': 'In red, the Mexican Cession of 1848: the land Mexico gave up to the United States in the Treaty of Guadalupe Hidalgo (Texas, annexed in 1845, is not part of it).',
             'credit': 'Map: Kballen / Wikimedia Commons, CC BY 3.0'},
            {'annee': '1942', 'repere': '4 Aug · The Bracero Program',
             'titre': 'For decades, America opened the border whenever it needed workers.',
             'texte': ('In the middle of the war, Washington brings in Mexican farm workers on contracts: <strong>4.6 '
                       'million</strong> contracts until 1964. They harvest crops with no right to settle. Once the program ends, '
                       'the demand remains: <strong>illegal</strong> immigration takes over.'),
             'legende': 'Los Angeles, 1942: the first Mexican workers of the Bracero Program step off the train, suitcases in hand.',
             'credit': 'Photo: Dorothea Lange / Farm Security Administration, public domain'},
            {'annee': '1994', 'repere': '1 Jan · NAFTA comes into force',
             'titre': 'Since 1994, the border has opened to goods and closed to people.',
             'texte': ('<strong>NAFTA</strong> removes tariffs in the very year Operation Gatekeeper seals off the urban crossings '
                       'of San Diego. Migrants then cross the desert: the border becomes the <strong>deadliest</strong> land '
                       'route in the world.'),
             'legende': 'Tijuana, Mexico, May 2006: on the border wall, crosses remember the migrants who died trying to cross; one reads “No identificado”.',
             'credit': 'Photo: © Tomas Castelazo, www.tomascastelazo.com / Wikimedia Commons, CC BY-SA 4.0'},
            {'annee': '2017', 'repere': '25 Jan · The executive order on the wall',
             'titre': 'The wall is above all a political symbol: it reassures more than it stops.',
             'texte': ('Promised as “paid for by Mexico”, it is funded by American taxpayers and mostly made of <strong>replaced '
                       'fencing</strong>. Revived in 2025, construction moves slowly. Yet drugs mostly come through <strong>ports '
                       'of entry</strong>, which a wall does not close.'),
             'legende': 'Near San Diego, California, 17 October 2017: construction crews finish the wall prototypes the government is about to test, along the border.',
             'credit': 'Photo: U.S. Customs and Border Protection (CBP), public domain'},
            {'annee': '2025', 'repere': '20 Jan · The border emergency',
             'titre': 'After the asylum crisis, the border has been all but closed since 2025.',
             'texte': ('In late 2023, nearly <strong>250,000</strong> arrests a month: a record that weighs on the 2024 election. '
                       'Since 2025, <strong>asylum</strong> has been all but suspended, the army patrols, and crossings have '
                       'fallen to their lowest level since the late 1960s.'),
             'legende': 'Calexico, California, 4 July 2025: a U.S. Army soldier patrols on foot along the wall, in support of the Border Patrol.',
             'credit': 'Photo: Dominic Atlas / U.S. Army, public domain'},
        ],
        'chiffres': [
            {'etiquette': 'Border arrests in one year', 'grand': '98,700',
             'barres': [('2022', '2.2 M', 2206000, 'e'), ('2026', '98,700', 98700, 'r')],
             'texte': ('The <strong>lowest</strong> level since the late 1960s, twenty times fewer than in 2022, at the height '
                       'of the <strong>asylum crisis</strong>.')},
            {'etiquette': 'Trade in goods, 2025', 'grand': '$873 bn',
             'barres': [('Canada', '$713 bn', 712.8, 'e'), ('Mexico', '$873 bn', 872.8, 'r')],
             'texte': ('America’s <strong>largest trading partner</strong> since 2023: cars and car parts cross the border in '
                       '<strong>both directions</strong>.')},
            {'etiquette': 'Money sent home to Mexico by emigrants', 'grand': '$61.8 bn',
             'barres': [('2024', '$64.7 bn', 64.7, 'e'), ('2025', '$61.8 bn', 61.8, 'r')],
             'texte': ('The <strong>first drop</strong> in eleven years: fewer jobs for Mexicans in the United States and the '
                       'fear of <strong>deportation</strong>.')},
            {'etiquette': 'Border Patrol agents', 'grand': '19,000',
             'barres': [('1992', '4,139', 4139, 'e'), ('2024', '≈ 19,000', 19000, 'r')],
             'texte': ('Numbers <strong>more than quadrupled</strong> in thirty years, backed by drones, sensors and, since 2025, '
                       '<strong>soldiers</strong>.')},
        ],
        'dates_s': 'the most recent first: does the border open or close?',
        'sens': {'v': '▲ The border opens', 'r': '▼ The border closes'},
        'dates': [
            {'date': 'Nov 2026', 'sens': 'r', 'titre': 'The wall revived at Big Bend',
             'texte': ('The Supreme Court lets construction resume in this wild region of Texas, despite opposition from '
                       '<strong>officials</strong> and residents of <strong>both parties</strong>.')},
            {'date': '11 May 2023', 'sens': 'v', 'titre': 'The end of “Title 42”',
             'texte': ('The Covid health rule, which allowed migrants to be <strong>turned back</strong> without their claims '
                       'being heard, ends: the normal <strong>asylum</strong> process resumes.')},
            {'date': '30 Nov 2018', 'sens': 'v', 'titre': 'NAFTA becomes the USMCA',
             'texte': ('Under pressure from Donald Trump, the three countries sign a new <strong>free trade</strong> agreement, '
                       'with tougher rules for <strong>cars</strong>.')},
            {'date': '26 Oct 2006', 'sens': 'r', 'titre': 'The Secure Fence Act',
             'texte': ('George W. Bush signs a law, passed by <strong>both parties</strong>, that plans about 700 miles of '
                       'fencing: more than <strong>640 miles</strong> are finished by 2011.')},
            {'date': '10 June 1954', 'sens': 'r', 'titre': 'Operation “Wetback”',
             'texte': ('Under Eisenhower, a <strong>deportation campaign</strong> against Mexicans, with a slur for a name, '
                       'begins. The government claims more than a million arrests, a <strong>disputed</strong> figure.')},
        ],
        'article_resume': ('On 20 November 2026, the Mexican army captures “Chapo Isidro”, wanted by the FBI for '
                           '<strong>narco-terrorism</strong>: the border is also about drugs and <strong>security '
                           'cooperation</strong>.'),
        'sources': [
            {'date': '17 Nov 2026',
             'texte': ('The wall is falling <strong>behind schedule</strong>: about 620 miles of primary wall remain to be '
                       'built, and <strong>lawsuits</strong> are piling up in Texas.')},
            {'date': 'Nov 2026',
             'texte': ('Crossings at a low and, in the <strong>midterm elections</strong>, all ten border districts won by '
                       '<strong>Democrats</strong>.')},
            {'date': '2 Feb 2026',
             'texte': ('Border crossings fall to their <strong>lowest level</strong> in more than <strong>fifty '
                       'years</strong>.')},
        ],
    },
}
