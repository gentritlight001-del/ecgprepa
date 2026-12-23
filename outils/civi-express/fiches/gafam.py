"""Fiche express États-Unis n° 38 : les géants du numérique (GAFAM) (décembre 2026).

Faite à la demande du propriétaire (« 38 »), le 11 décembre 2026, et mise en ligne directement comme les fiches 03 à 37.
Quatrième fiche du thème « Économie, numérique, climat ».
Périmètre : les cinq géants américains du numérique comme puissance économique et politique (écosystème de la Silicon Valley,
effets de réseau et rachats, modèle publicitaire fondé sur les données, retour de l'antitrust, rôle géopolitique face à l'Europe).
Ne reprend pas les réseaux sociaux et leurs effets (fiche 39), les fausses informations (fiche 40), les médias (fiche 41),
l'intelligence artificielle (fiche 42), Elon Musk donateur et le DOGE (fiche 13), Wall Street et la crise de 2008 (fiche 35),
les droits de douane en général (fiche 36). L'article sur l'amende de Meta au Nouveau-Mexique sert déjà à la fiche 08.

Faits vérifiés le 11 décembre 2026 (recherche web, pages lues) :
- Jugement du juge Amit Mehta, 5 août 2024 (United States v. Google) : « Google is a monopolist, and it has acted as one to
  maintain its monopoly » ; plus de 26 milliards de dollars versés en 2021 pour être moteur par défaut (Al Jazeera, TechCrunch,
  Tech Policy Press).
- 2 septembre 2025 : Mehta refuse d'imposer la vente de Chrome et d'Android, interdit les contrats exclusifs mais laisse Google
  payer Apple et les autres pour la place par défaut (NPR, Bloomberg Law, Fortune). Jugement final le 5 décembre 2025 ; appels de
  Google et du gouvernement en 2026 (Search Engine Land, PPC Land).
- 18 novembre 2025 : le juge James Boasberg donne raison à Meta contre la FTC : pas de monopole démontré aujourd'hui, Meta garde
  Instagram (racheté en 2012) et WhatsApp (2014) (NPR, PBS, NBC, Fortune).
- Commission européenne : 23 avril 2025, premières amendes du DMA, Apple 500 M€ et Meta 200 M€ (NPR, CBS, NBC) ; 5 septembre 2025,
  Google 2,95 Md€ pour ses pratiques dans la publicité en ligne ; Donald Trump juge l'amende « injuste » et menace d'une enquête
  commerciale (Irish Times, Al Jazeera, Euronews).
- 25 août 2025 : sur Truth Social, Trump menace de « droits de douane supplémentaires substantiels » les pays dont les taxes et
  règles numériques visent la tech américaine (CBS, Fox Business, Euronews).
- CBS, 26 juin 2026 : Trump menace d'un droit de douane de 100 % tout pays qui instaure une taxe sur les services numériques visant
  les entreprises américaines.
- StatCounter, novembre 2026 : Google 91,08 % des recherches en ligne dans le monde, Bing 4,68 %, Yahoo 1,17 % ; aux États-Unis,
  Google 84,58 %, Bing 10,3 %.
- The Motley Fool, mis à jour le 6 décembre 2026 (cours du 2 décembre) : capitalisations Apple 5,1 ; Alphabet 3,4 ; Microsoft 3,3 ;
  Amazon 2,7 ; Meta 1,7 milliers de milliards de dollars ; la publicité représente environ 98 % des revenus de Meta.
- Article du site : le 20 novembre 2026, Trump menace d'une « taxe énorme » les data centers d'IA construits à l'étranger ; Amazon
  recule de 4,1 % en Bourse le jour même.
De mémoire (non revérifié en ligne) : HP fondé en 1939 dans le garage du 367 Addison Avenue à Palo Alto par deux diplômés de Stanford
encouragés par leur professeur Frederick Terman ; ARPANET financé par le Pentagone (premier message le 29 octobre 1969) ; Instagram
racheté environ 1 milliard de dollars (avril 2012), WhatsApp environ 19 milliards (février 2014) ; loi californienne sur la vie
privée (CCPA) signée le 28 juin 2018, toujours pas de grande loi fédérale sur les données personnelles ; démantèlement de Standard
Oil (15 mai 1911) et d'AT&T (1er janvier 1984) ; la cour d'appel annule le démantèlement de Microsoft (28 juin 2001) ; procès de la
FTC contre Amazon prévu pour 2027 et procès du ministère de la Justice contre Apple (2024) sans date de procès (sources secondaires).
Photos (Wikimedia Commons) : panneau Google au 1600 Amphitheatre Parkway, Mountain View, 28 mai 2014 (Runner1928, CC BY-SA 3.0) ;
garage HP à Palo Alto, 11 avril 2009 (Calrosl, CC BY-SA 3.0) ; panneau du siège de Meta, 1 Hacker Way, Menlo Park, 12 mai 2022
(Nokia621, CC BY-SA 4.0) ; centre de données de Facebook près de Prineville (Oregon), 8 juillet 2014 (Gary Halvorson, Oregon State
Archives, CC BY 4.0) ; tribunal fédéral E. Barrett Prettyman à Washington, 27 octobre 2024 (Toohool, CC BY-SA 4.0) ; drapeaux
européens devant le Berlaymont à Bruxelles, 22 janvier 2009 (Hlynz, CC BY-SA 3.0).
"""
REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py gafam "
              "(module outils/civi-express/cours/gafam.py). Ne pas la regénérer avec fiche.py : cela effacerait le cours.")


FICHE = {
    'slug': 'les-geants-du-numerique-gafam',
    'surligne': 'rgba(66,133,244,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Géants du numérique',
             'titre_fr': 'Les géants du numérique (GAFAM) · Civilisation anglophone',
             'titre_en': 'Big Tech · Civilisation anglophone',
             'description': ('Fiche express sur les géants américains du numérique : la Silicon Valley, les effets de réseau, '
                             'le modèle publicitaire, le retour de l’antitrust et le bras de fer avec l’Europe. En anglais, '
                             'avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 30%'},
    'idees': [
        {'img': 'garage', 'cadre': '50% 45%'},
        {'img': 'meta', 'cadre': '50% 50%'},
        {'img': 'datacenter', 'cadre': '45% 50%'},
        {'img': 'tribunal', 'cadre': '50% 45%'},
        {'img': 'bruxelles', 'cadre': '40% 50%'},
    ],
    'images': {
        'heros': 'images/gafam-heros.webp',
        'garage': 'images/gafam-garage.webp',
        'meta': 'images/gafam-meta.webp',
        'datacenter': 'images/gafam-datacenter.webp',
        'tribunal': 'images/gafam-tribunal.webp',
        'bruxelles': 'images/gafam-bruxelles.webp',
        'article': '../../../../actualites/en/images/us-trump-taxe-data-centers-etranger-2026.webp',
    },
    'mots': [
        ('a tech giant', 'un géant de la tech'),
        ('a start-up', 'une jeune pousse, une start-up'),
        ('venture capital', 'le capital-risque'),
        ('a network effect', 'un effet de réseau'),
        ('to buy out a rival', 'racheter un concurrent'),
        ('personal data', 'les données personnelles'),
        ('targeted advertising', 'la publicité ciblée'),
        ('antitrust law', 'le droit de la concurrence'),
        ('to break up a company', 'démanteler une entreprise'),
        ('market capitalization', 'la capitalisation boursière'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/us-trump-taxe-data-centers-etranger-2026.html',
        'img': 'article',
        'alt': ('Donald Trump, bras ouverts, parle derrière un pupitre au sceau présidentiel, devant un panneau « Deals in the '
                'Indo-Pacific » et un drapeau américain'),
        'meta': 'États-Unis · novembre 2026',
        'titre': 'États-Unis : Trump menace d’une « taxe énorme » les data centers d’IA construits à l’étranger',
    },
    'sources': [
        {'org': 'The Motley Fool', 'fond': '#e6f2ec', 'coul': '#1f6b4a',
         'liens': [('https://www.fool.com/research/largest-companies-by-market-cap/',
                    'Motley Fool: the largest companies by market cap')]},
        {'org': 'StatCounter', 'fond': '#e8eef8', 'coul': '#1f4e96',
         'liens': [('https://gs.statcounter.com/search-engine-market-share',
                    'StatCounter: search engine market share')]},
        {'org': 'CBS News', 'fond': '#fbeee4', 'coul': '#a3520f',
         'liens': [('https://www.cbsnews.com/news/trump-digital-services-tax-tariff-europe/',
                    'CBS: Trump threatens a 100% tariff over digital taxes')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 38 · à lire en 5 minutes',
        'maj': '11 décembre 2026',
        'titre_h1': 'Les géants<br>du numérique',
        'h1_taille': 68,
        'intro': ('Apple, Microsoft, Alphabet (Google), Amazon et Meta (Facebook) : les cinq <strong>géants du '
                  'numérique</strong> équipent les téléphones, les ordinateurs et les recherches de milliards de personnes. '
                  'Chacun vaut en Bourse plus que la richesse produite en un an par la plupart des pays. Sont-ils la preuve '
                  'du génie <strong>innovant</strong> de l’Amérique, ou des <strong>monopoles</strong> qu’il faudrait '
                  'enfin briser ?'),
        'citation': ('« Google est en situation de monopole, et il a agi comme tel pour conserver son '
                     '<span style="white-space:nowrap">monopole. »</span>'),
        'citation_src': 'Amit Mehta, juge fédéral, jugement United States v. Google, 5 août 2024 (traduit)',
        'heros_alt': ('Un panneau blanc au logo Google, avec l’adresse « 1600 Amphitheatre » et des flèches vers les '
                      'bâtiments B40, B41 et B42, entre des haies'),
        'heros_legende': ('Mountain View (Californie), 28 mai 2014 : à l’entrée du Googleplex, le siège de Google, au cœur '
                          'de la Silicon Valley.'),
        'heros_credit': 'Photo : Runner1928, CC BY-SA 3.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1939', 'repere': 'Un garage à Palo Alto',
             'titre': 'La Silicon Valley est née de l’université, de l’État et du capital-risque.',
             'texte': ('Le mythe du garage cache un <strong>écosystème</strong> : en 1939, deux diplômés de Stanford fondent '
                       'HP à Palo Alto, poussés par leur professeur. La guerre froide apporte les <strong>commandes du '
                       'Pentagone</strong>, qui finance aussi l’ancêtre d’Internet. Le <strong>capital-risque</strong> mise '
                       'ensuite sur des milliers de jeunes pousses pour trouver quelques géants.'),
             'legende': ('Palo Alto, 11 avril 2009 : le garage où William Hewlett et David Packard ont fondé HP, '
                         'aujourd’hui monument historique.'),
             'credit': 'Photo : Calrosl, CC BY-SA 3.0, via Wikimedia Commons'},
            {'annee': '2012', 'repere': 'Facebook rachète Instagram',
             'titre': 'Sur Internet, le gagnant rafle presque tout.',
             'texte': ('Un réseau vaut d’autant plus qu’il compte d’utilisateurs : c’est l’<strong>effet de réseau</strong>, '
                       'qui pousse vers un seul vainqueur. Une fois en tête, le géant <strong>rachète ses rivaux</strong> '
                       'avant qu’ils ne grandissent : Facebook s’offre Instagram en 2012, puis WhatsApp en 2014, avec '
                       'l’accord des <strong>autorités</strong> de l’époque.'),
             'legende': ('Menlo Park (Californie), 12 mai 2022 : le panneau du siège de Meta, le nouveau nom du groupe '
                         'Facebook, au 1 Hacker Way.'),
             'credit': 'Photo : Nokia621, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2018', 'repere': 'La Californie protège les données',
             'titre': 'Le service est gratuit parce que l’utilisateur est le produit.',
             'texte': ('Google et Meta vivent surtout de la <strong>publicité ciblée</strong> : environ 98 % des revenus de '
                       'Meta. Elle se nourrit des <strong>données personnelles</strong> des utilisateurs. Les États-Unis '
                       'n’ont toujours pas de grande <strong>loi fédérale</strong> sur la vie privée : la Californie a voté '
                       'la sienne en 2018, et les juges sanctionnent au cas par cas.'),
             'legende': ('Près de Prineville (Oregon), 8 juillet 2014 : un centre de données de Facebook, où sont stockées '
                         'les informations des utilisateurs.'),
             'credit': 'Photo : Gary Halvorson, Oregon State Archives, CC BY 4.0, via Wikimedia Commons'},
            {'annee': '2024', 'repere': '5 août · Google jugé en monopole',
             'titre': 'L’antitrust est de retour, mais il punit sans démanteler.',
             'texte': ('Après vingt ans de laisser-faire, Washington attaque en justice <strong>Google, Meta, Amazon et '
                       'Apple</strong>, sous Biden comme sous Trump. En 2024, un juge déclare Google <strong>en '
                       'monopole</strong> sur la recherche en ligne. Mais les juges d’aujourd’hui hésitent à briser des '
                       'entreprises qui innovent : ils imposent des <strong>règles</strong> plutôt qu’un démantèlement.'),
             'legende': ('Washington, 27 octobre 2024 : le tribunal fédéral E. Barrett Prettyman, où Google a été jugé pour '
                         'monopole.'),
             'credit': 'Photo : Toohool, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '25 août · Trump défend la tech',
             'titre': 'Les géants du numérique sont devenus une arme de la puissance américaine.',
             'texte': ('Leurs services équipent le monde entier, ce qui en fait un <strong>atout géopolitique</strong> face '
                       'à la Chine. Quand l’Union européenne les <strong>régule</strong> et les met à l’amende, Donald Trump '
                       'menace de <strong>droits de douane</strong> les pays qui taxent ou encadrent la tech américaine.'),
             'legende': ('Bruxelles, 22 janvier 2009 : les drapeaux européens devant le Berlaymont, siège de la Commission, '
                         'qui sanctionne les géants américains.'),
             'credit': 'Photo : Hlynz, CC BY-SA 3.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Part des recherches en ligne dans le monde (en %, novembre 2026)', 'grand': '91 %',
             'barres': [('Google', '91,1', 91.1, 'r'), ('Bing', '4,7', 4.7, 'e'), ('Yahoo', '1,2', 1.2, 'e')],
             'texte': ('Plus de <strong>neuf recherches sur dix</strong> passent par Google, loin devant tous ses '
                       '<strong>concurrents</strong> réunis.')},
            {'etiquette': 'Prix des rachats d’Instagram et de WhatsApp par Facebook (milliards de dollars)', 'grand': '19',
             'barres': [('Instagram, 2012', '1', 1, 'e'), ('WhatsApp, 2014', '19', 19, 'r')],
             'texte': ('Facebook a payé cher pour avaler ses <strong>futurs rivaux</strong> avant qu’ils ne le '
                       '<strong>menacent</strong>.')},
            {'etiquette': 'Capitalisation boursière (milliers de milliards de dollars, décembre 2026)', 'grand': '5,1',
             'barres': [('Apple', '5,1', 5.1, 'r'), ('Alphabet', '3,4', 3.4, 'e'), ('Microsoft', '3,3', 3.3, 'e'),
                        ('Amazon', '2,7', 2.7, 'e'), ('Meta', '1,7', 1.7, 'e')],
             'texte': ('À eux cinq, ils pèsent plus de <strong>16 000 milliards</strong> de dollars, plus de quatre fois '
                       'le PIB de la <strong>France</strong>.')},
            {'etiquette': 'Amendes de l’Union européenne en 2025 (millions d’euros)', 'grand': '2 950',
             'barres': [('Google', '2 950', 2950, 'r'), ('Apple', '500', 500, 'e'), ('Meta', '200', 200, 'e')],
             'texte': ('Bruxelles <strong>sanctionne</strong>, Washington y voit une attaque contre ses '
                       '<strong>entreprises</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : quand l’État brise les géants, et quand ils lui résistent',
        'sens': {'v': '▲ L’État démantèle', 'r': '▼ Les géants résistent'},
        'dates': [
            {'date': '18 nov. 2025', 'sens': 'r', 'titre': 'Meta garde Instagram et WhatsApp',
             'texte': ('Un juge estime que la FTC n’a pas prouvé que Meta est <strong>aujourd’hui</strong> en '
                       'monopole.')},
            {'date': '2 sept. 2025', 'sens': 'r', 'titre': 'Google garde Chrome',
             'texte': ('Le juge interdit les contrats <strong>exclusifs</strong> mais refuse d’imposer la vente du '
                       'navigateur.')},
            {'date': '28 juin 2001', 'sens': 'r', 'titre': 'Microsoft échappe au démantèlement',
             'texte': ('La cour d’appel confirme l’abus de <strong>monopole</strong> mais annule la scission en deux '
                       'entreprises.')},
            {'date': '1er janv. 1984', 'sens': 'v', 'titre': 'AT&T coupé en morceaux',
             'texte': ('Le géant du <strong>téléphone</strong> est séparé de ses compagnies régionales après un procès de '
                       'l’État.')},
            {'date': '15 mai 1911', 'sens': 'v', 'titre': 'La fin de Standard Oil',
             'texte': ('La Cour suprême brise le trust pétrolier de Rockefeller en <strong>34 sociétés</strong>.')},
        ],
        'article_resume': ('Le 20 novembre 2026, Donald Trump menace d’une « taxe énorme » les géants de la tech qui '
                           'construisent leurs <strong>data centers</strong> à l’étranger : Amazon perd <strong>4 %</strong> '
                           'en Bourse le jour même.'),
        'sources': [
            {'date': '6 déc. 2026',
             'texte': ('<strong>Apple</strong> reste l’entreprise la plus chère du monde, à plus de <strong>5 000 '
                       'milliards</strong> de dollars.')},
            {'date': 'nov. 2026',
             'texte': ('<strong>Google</strong> traite encore plus de <strong>91 %</strong> des recherches en ligne dans '
                       'le monde.')},
            {'date': '26 juin 2026',
             'texte': ('Trump menace d’un droit de douane de <strong>100 %</strong> tout pays qui <strong>taxe</strong> '
                       'les services numériques américains.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 38 · 5-minute read',
        'maj': '11 December 2026',
        'titre_h1': 'America’s<br>tech giants',
        'h1_taille': 68,
        'intro': ('Apple, Microsoft, Alphabet (Google), Amazon and Meta (Facebook): the five <strong>tech giants</strong> '
                  'power the phones, computers and searches of billions of people. Each is worth more on the stock market '
                  'than most countries produce in a year. Are they proof of America’s <strong>innovative</strong> genius, '
                  'or <strong>monopolies</strong> that should finally be broken up?'),
        'citation': ('“Google is a monopolist, and it has acted as one to maintain its '
                     '<span style="white-space:nowrap">monopoly.”</span>'),
        'citation_src': 'Amit Mehta, federal judge, ruling in United States v. Google, 5 August 2024',
        'heros_alt': ('A white sign with the Google logo, the address “1600 Amphitheatre” and arrows to buildings B40, B41 '
                      'and B42, between hedges'),
        'heros_legende': ('Mountain View, California, 28 May 2014: at the entrance of the Googleplex, Google’s headquarters, '
                          'in the heart of Silicon Valley.'),
        'heros_credit': 'Photo: Runner1928, CC BY-SA 3.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1939', 'repere': 'A garage in Palo Alto',
             'titre': 'Silicon Valley was born of universities, the state and venture capital.',
             'texte': ('The garage myth hides an <strong>ecosystem</strong>: in 1939, two Stanford graduates founded HP in '
                       'Palo Alto, urged on by their professor. The Cold War brought <strong>Pentagon contracts</strong>, '
                       'which also funded the ancestor of the internet. <strong>Venture capital</strong> then bet on '
                       'thousands of start-ups to find a few giants.'),
             'legende': ('Palo Alto, 11 April 2009: the garage where William Hewlett and David Packard founded HP, now a '
                         'historic landmark.'),
             'credit': 'Photo: Calrosl, CC BY-SA 3.0, via Wikimedia Commons'},
            {'annee': '2012', 'repere': 'Facebook buys Instagram',
             'titre': 'Online, the winner takes almost everything.',
             'texte': ('A network is worth more the more users it has: this <strong>network effect</strong> pushes towards '
                       'a single winner. Once on top, the giant <strong>buys out its rivals</strong> before they grow: '
                       'Facebook bought Instagram in 2012, then WhatsApp in 2014, with the approval of the '
                       '<strong>regulators</strong> of the day.'),
             'legende': ('Menlo Park, California, 12 May 2022: the sign at the headquarters of Meta, the new name of the '
                         'Facebook group, at 1 Hacker Way.'),
             'credit': 'Photo: Nokia621, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2018', 'repere': 'California protects data',
             'titre': 'The service is free because the user is the product.',
             'texte': ('Google and Meta live mainly on <strong>targeted advertising</strong>: about 98% of Meta’s revenue. '
                       'It feeds on users’ <strong>personal data</strong>. America still has no comprehensive '
                       '<strong>federal law</strong> on privacy: California passed its own in 2018, and judges punish '
                       'abuses case by case.'),
             'legende': ('Near Prineville, Oregon, 8 July 2014: a Facebook data center, where users’ information is '
                         'stored.'),
             'credit': 'Photo: Gary Halvorson, Oregon State Archives, CC BY 4.0, via Wikimedia Commons'},
            {'annee': '2024', 'repere': '5 Aug · Google ruled a monopoly',
             'titre': 'Antitrust is back, but it punishes without breaking up.',
             'texte': ('After twenty years of laissez-faire, Washington took <strong>Google, Meta, Amazon and Apple</strong> '
                       'to court, under Biden as under Trump. In 2024, a judge ruled that Google holds a '
                       '<strong>monopoly</strong> in online search. But today’s judges are reluctant to break up companies '
                       'that innovate: they impose <strong>rules</strong> rather than a breakup.'),
             'legende': ('Washington, 27 October 2024: the E. Barrett Prettyman federal courthouse, where Google was tried '
                         'for monopoly.'),
             'credit': 'Photo: Toohool, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '25 Aug · Trump defends Big Tech',
             'titre': 'The tech giants have become a weapon of American power.',
             'texte': ('Their services run the whole world, which makes them a <strong>geopolitical asset</strong> against '
                       'China. When the European Union <strong>regulates</strong> and fines them, Donald Trump threatens '
                       '<strong>tariffs</strong> on countries that tax or restrict American tech.'),
             'legende': ('Brussels, 22 January 2009: European flags in front of the Berlaymont, headquarters of the '
                         'Commission, which fines the American giants.'),
             'credit': 'Photo: Hlynz, CC BY-SA 3.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Share of online searches worldwide (%, November 2026)', 'grand': '91%',
             'barres': [('Google', '91.1', 91.1, 'r'), ('Bing', '4.7', 4.7, 'e'), ('Yahoo', '1.2', 1.2, 'e')],
             'texte': ('More than <strong>nine searches out of ten</strong> go through Google, far ahead of all its '
                       '<strong>competitors</strong> combined.')},
            {'etiquette': 'Price Facebook paid for Instagram and WhatsApp (billions of dollars)', 'grand': '19',
             'barres': [('Instagram, 2012', '1', 1, 'e'), ('WhatsApp, 2014', '19', 19, 'r')],
             'texte': ('Facebook paid a high price to swallow its <strong>future rivals</strong> before they could '
                       '<strong>threaten</strong> it.')},
            {'etiquette': 'Market capitalization (trillions of dollars, December 2026)', 'grand': '5.1',
             'barres': [('Apple', '5.1', 5.1, 'r'), ('Alphabet', '3.4', 3.4, 'e'), ('Microsoft', '3.3', 3.3, 'e'),
                        ('Amazon', '2.7', 2.7, 'e'), ('Meta', '1.7', 1.7, 'e')],
             'texte': ('Together the five are worth more than <strong>$16 trillion</strong>, more than four times '
                       '<strong>France’s</strong> GDP.')},
            {'etiquette': 'European Union fines in 2025 (millions of euros)', 'grand': '2,950',
             'barres': [('Google', '2,950', 2950, 'r'), ('Apple', '500', 500, 'e'), ('Meta', '200', 200, 'e')],
             'texte': ('Brussels <strong>punishes</strong>; Washington sees it as an attack on its '
                       '<strong>companies</strong>.')},
        ],
        'dates_s': 'most recent first: when the state breaks up the giants, and when they resist',
        'sens': {'v': '▲ The state breaks up', 'r': '▼ The giants resist'},
        'dates': [
            {'date': '18 Nov 2025', 'sens': 'r', 'titre': 'Meta keeps Instagram and WhatsApp',
             'texte': ('A judge finds the FTC failed to prove that Meta holds a monopoly <strong>today</strong>.')},
            {'date': '2 Sept 2025', 'sens': 'r', 'titre': 'Google keeps Chrome',
             'texte': ('The judge bans <strong>exclusive</strong> contracts but refuses to order the sale of the '
                       'browser.')},
            {'date': '28 June 2001', 'sens': 'r', 'titre': 'Microsoft escapes a breakup',
             'texte': ('The appeals court upholds the <strong>monopoly</strong> abuse but overturns the split into two '
                       'companies.')},
            {'date': '1 Jan 1984', 'sens': 'v', 'titre': 'AT&T is broken up',
             'texte': ('The <strong>telephone</strong> giant is separated from its regional companies after a government '
                       'lawsuit.')},
            {'date': '15 May 1911', 'sens': 'v', 'titre': 'The end of Standard Oil',
             'texte': ('The Supreme Court breaks Rockefeller’s oil trust into <strong>34 companies</strong>.')},
        ],
        'article_resume': ('On 20 November 2026, Donald Trump threatened a “huge tax” on tech giants that build their '
                           '<strong>data centers</strong> abroad: Amazon lost <strong>4%</strong> on the stock market the '
                           'same day.'),
        'sources': [
            {'date': '6 Dec 2026',
             'texte': ('<strong>Apple</strong> remains the world’s most valuable company, at more than <strong>$5 '
                       'trillion</strong>.')},
            {'date': 'Nov 2026',
             'texte': ('<strong>Google</strong> still handles more than <strong>91%</strong> of online searches '
                       'worldwide.')},
            {'date': '26 June 2026',
             'texte': ('Trump threatens a <strong>100%</strong> tariff on any country that <strong>taxes</strong> '
                       'American digital services.')},
        ],
    },
}
