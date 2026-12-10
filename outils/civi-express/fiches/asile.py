"""Fiche express Royaume-Uni n° 18 : L'immigration et l'asile (décembre 2026).

Faite le 10 décembre 2026 (Premium : seule la fiche 01 de chaque pays est gratuite). Périmètre : les traversées de la Manche
en petits bateaux, le plan Rwanda, l'immigration légale après le Brexit (pic puis chute du solde migratoire), l'hébergement
des demandeurs d'asile (hôtels, barge, Epping), le durcissement travailliste (réforme Mahmood, accord « un pour un » avec la
France). Ne reprend rien de la fiche 19 (Windrush, multiculturalisme, émeutes de l'été 2024), de la fiche 01 (visas BN(O)
de Hong Kong), de la fiche 13 (référendum de 2016, « take back control ») ni de la fiche 08 (élections de 2024 et 2026).

Faits vérifiés le 10 décembre 2026 (recherche web, sources lues) :
- Traversées en petits bateaux : 299 en 2018 (premiers chiffres officiels), record de 45 774 en 2022, 41 472 en 2025
  (deuxième année record) (gov.uk, Immigration system statistics ; Migration Observatory ; PA).
- Plan Rwanda : accord d'avril 2022 ; premier vol bloqué en juin 2022 après une intervention de la Cour européenne des
  droits de l'homme ; jugé illégal par la Cour suprême le 15 novembre 2023 (NPR, CBS) ; abandonné par Starmer en juillet 2024
  (« dead and buried ») ; coût de 700 millions de livres selon Yvette Cooper (22 juillet 2024) ; quatre départs, tous
  volontaires, aucune expulsion forcée (Migration Observatory, AP).
- Solde migratoire : pic révisé de 944 000 sur l'année finissant en mars 2023 (ONS, novembre 2025) ; 77 000 sur l'année
  finissant en juin 2026, le plus bas depuis 1997 hors pandémie (ONS, 26 novembre 2026).
- Demandes d'asile en attente d'une première décision : 175 457 fin juin 2023 (Home Office, IPPR).
- Hôtels : 56 018 demandeurs d'asile fin septembre 2023 (pic), 16 021 fin juin 2026 (Home Office, Evening Standard,
  27 août 2026).
- Epping : manifestations devant le Bell Hotel à partir du 11 juillet 2025 ; la Cour d'appel lève le 29 août 2025
  l'interdiction d'y loger des demandeurs d'asile (judiciary.uk, ITV).
- Réforme Mahmood, 17 novembre 2025 : protection de 30 mois, réexaminée ; 20 ans avant l'installation définitive ; modèle
  danois (gov.uk, Commons) ; applicable aux demandes déposées à partir du 2 mars 2026 (gov.uk, 2 mars 2026).
- « Un pour un » avec la France : 1 087 personnes renvoyées en France et 1 117 admises au Royaume-Uni du 4 août 2025 au
  30 juin 2026, pour 27 920 arrivées en petits bateaux sur la même période (environ 4 %) ; fin de l'accord annoncée le
  30 septembre 2026 (Euronews, Home Office).
- Starmer, 12 mai 2025, présentation du livre blanc sur l'immigration : « we risk becoming an island of strangers, not a
  nation that walks forward together » (presse : Euronews, Nation.Cymru, New Statesman ; la phrase a été retirée du
  compte rendu officiel de gov.uk et Starmer a dit la regretter).
- Pacte Farage-Bardella sur les traversées de la Manche, Birmingham, 4 septembre 2026 (article du site).
- Sources récentes : ONS, 26 novembre 2026 ; Euronews, 30 septembre 2026 ; Evening Standard, 27 août 2026.
De mémoire (non revérifié en ligne) : la fin de la libre circulation et le système à points le 1er janvier 2021 ; les
contrôles renforcés dans les ports et le tunnel qui ont poussé les passeurs vers les bateaux ; l'interdiction faite aux
aides à domicile de venir avec leur famille (2024) ; la date de l'accord avec le Rwanda (14 avril 2022) et du premier vol
annulé (14 juin 2022) ; « dead and buried » le 6 juillet 2024.
Photos : voir les légendes et la réponse de mise en ligne.
"""

FICHE = {
    'slug': 'l-immigration-et-l-asile',
    'surligne': 'rgba(60,140,190,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/royaume-uni', 'pays': 'Royaume-Uni', 'fil': 'L’immigration et l’asile',
             'titre_fr': 'L’immigration et l’asile · Civilisation anglophone',
             'titre_en': 'Immigration and asylum · Civilisation anglophone',
             'description': ('Fiche express sur l’immigration et l’asile au Royaume-Uni : les petits bateaux de la Manche, '
                             'le plan Rwanda, le solde migratoire après le Brexit, les hôtels et le durcissement '
                             'travailliste. En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '22% 50%'},
    'idees': [
        {'img': 'bateaux', 'cadre': '50% 50%'},
        {'img': 'rwanda', 'cadre': '50% 30%'},
        {'img': 'visas', 'cadre': '50% 50%'},
        {'img': 'barge', 'cadre': '50% 50%'},
        {'img': 'mahmood', 'cadre': '55% 40%'},
    ],
    'images': {
        'heros': 'images/asile-heros.webp',
        'bateaux': 'images/asile-bateaux.webp',
        'rwanda': 'images/immigration-sunak-stop-the-boats-2024.webp',
        'visas': 'images/asile-heathrow.webp',
        'barge': 'images/asile-bibby-stockholm.webp',
        'mahmood': 'images/asile-mahmood.webp',
        'article': '../../../../actualites/en/images/uk-reformuk-rn-farage-bardella-2026.webp',
    },
    'mots': [
        ('a small boat', 'un petit bateau'),
        ('a smuggling gang', 'un réseau de passeurs'),
        ('to offshore asylum', 'externaliser l’asile'),
        ('net migration', 'le solde migratoire'),
        ('a work visa', 'un visa de travail'),
        ('the asylum backlog', 'les demandes d’asile en attente'),
        ('asylum hotels', 'les hôtels pour demandeurs d’asile'),
        ('refugee status', 'le statut de réfugié'),
        ('to deter', 'dissuader'),
        ('a returns deal', 'un accord de renvoi'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/uk-reformuk-rn-farage-bardella-2026.html',
        'img': 'article',
        'alt': 'Nigel Farage et Jordan Bardella au congrès de Reform UK à Birmingham',
        'meta': 'Royaume-Uni · septembre 2026',
        'titre': ('Reform UK x Rassemblement National : Farage et Bardella scellent un pacte anti-immigration à '
                  'Birmingham'),
    },
    'sources': [
        {'org': 'ONS', 'fond': '#e4eef8', 'coul': '#1d4f8a',
         'liens': [('https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/internationalmigration/'
                    'bulletins/longterminternationalmigrationprovisional/yearendingjune2026',
                    'ONS: long-term international migration')]},
        {'org': 'Euronews', 'fond': '#e6f3ef', 'coul': '#16674f',
         'liens': [('https://www.yahoo.com/news/world/articles/uk-ends-one-one-migrant-172858863.html',
                    'Euronews: the UK ends “one in, one out”')]},
        {'org': 'Evening Standard', 'fond': '#fbeee0', 'coul': '#9a4a0c',
         'liens': [('https://www.aol.co.uk/articles/number-asylum-seekers-hotels-down-090514000.html',
                    'Evening Standard: asylum hotels down 50%')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'Royaume-Uni · Fiche 18 · à lire en 5 minutes',
        'maj': '10 décembre 2026',
        'titre_h1': 'L’immigration<br>et l’asile',
        'intro': ('Le Royaume-Uni est une île, et ses dirigeants ont longtemps cru pouvoir choisir qui y entre. Les '
                  '<strong>petits bateaux</strong> qui traversent la Manche ont brisé cette illusion, au moment même où '
                  'l’immigration légale battait des records. <strong>Contrôler les frontières</strong> est devenu la '
                  'promesse de tous les gouvernements, et le premier argument de Reform UK.'),
        'citation': ('« Nous risquons de devenir une île d’étrangers, et non une nation qui avance '
                     '<span style="white-space:nowrap">ensemble. »</span>'),
        'citation_src': 'Keir Starmer, présentation du livre blanc sur l’immigration, 12 mai 2025 (traduit)',
        'heros_alt': 'Deux agents de la Border Force en uniforme sur le pont d’un patrouilleur, avec un canot pneumatique sur l’eau derrière eux',
        'heros_legende': 'Détroit du Pas-de-Calais, juin 2023 : des agents de la Border Force sur un patrouilleur, devant un canot d’interception.',
        'heros_credit': 'Photo : Simon Dawson / No 10 Downing Street, OGL 3',
        'idees': [
            {'annee': '2018', 'repere': 'Janvier · Les premières traversées comptées',
             'titre': 'Bloqués dans les ports, les migrants traversent désormais la Manche en canot.',
             'texte': ('Quand les contrôles des camions et du tunnel se renforcent, les <strong>passeurs</strong> se '
                       'tournent vers des canots pneumatiques surchargés. De quelques centaines de personnes en 2018, on '
                       'passe à un <strong>record de 45 774</strong> en 2022. La plupart demandent l’asile dès leur '
                       'arrivée.'),
             'legende': 'Nord de la France, février 2025 : Yvette Cooper et Bruno Retailleau devant un canot pneumatique saisi aux passeurs.',
             'credit': 'Photo : Jonathan Chen / Home Office, CC BY 2.0'},
            {'annee': '2022', 'repere': 'Avril · L’accord avec le Rwanda',
             'titre': 'Envoyer les demandeurs d’asile à l’étranger : une idée coûteuse qui a échoué.',
             'texte': ('Pour <strong>dissuader</strong> les traversées, Londres veut envoyer les demandeurs d’asile au '
                       'Rwanda. Les juges bloquent les vols, puis la Cour suprême juge le plan illégal. Abandonné en 2024, '
                       'il a coûté <strong>700 millions de livres</strong> pour quatre départs, tous volontaires.'),
             'legende': ('Londres, 22 avril 2024 : Rishi Sunak défend le plan Rwanda derrière un pupitre « Stop the '
                         'boats ».'),
             'credit': 'Photo : Simon Walker / No 10 Downing Street, OGL 3'},
            {'annee': '2023', 'repere': 'Mars · Le solde migratoire au plus haut',
             'titre': 'Après le Brexit, l’immigration légale a explosé avant d’être brutalement freinée.',
             'texte': ('La fin de la libre circulation devait réduire l’immigration. Mais les <strong>visas de '
                       'travail</strong> et d’études attirent des Indiens, des Nigérians, des aides-soignants : le solde '
                       'migratoire atteint <strong>944 000</strong>. Conservateurs puis travaillistes serrent la vis, et '
                       'il retombe.'),
             'legende': 'Aéroport de Heathrow, avril 2018 : l’entrée du contrôle des passeports de la UK Border.',
             'credit': 'Photo : Eric Fischer, CC BY 2.0'},
            {'annee': '2025', 'repere': 'Juillet · Les manifestations d’Epping',
             'titre': 'Loger les demandeurs d’asile est devenu une question locale explosive.',
             'texte': ('Les dossiers s’accumulent et l’État loge les demandeurs d’asile dans des <strong>hôtels</strong>, '
                       'des casernes, une barge. À Epping, en 2025, des habitants manifestent devant un hôtel. Le '
                       'gouvernement promet de <strong>fermer tous les hôtels</strong> : ils sont deux fois moins occupés '
                       'en 2026.'),
             'legende': 'Portland, juillet 2023 : la barge Bibby Stockholm, amarrée dans le port pour loger des demandeurs d’asile.',
             'credit': 'Photo : Ashley Smith, CC BY-SA 4.0'},
            {'annee': '2025', 'repere': '17 nov. · La réforme Mahmood',
             'titre': 'Sous la pression de Reform UK, la gauche au pouvoir durcit l’asile à son tour.',
             'texte': ('Sur le modèle danois, le <strong>statut de réfugié</strong> devient temporaire : réexaminé tous '
                       'les 30 mois, il ne permet de s’installer qu’après <strong>20 ans</strong>. Londres négocie aussi '
                       'des renvois avec la France, mais l’accord ne touche qu’une infime part des arrivées.'),
             'legende': 'Londres, 5 septembre 2025 : Shabana Mahmood arrive au Home Office, le jour de sa nomination comme ministre de l’Intérieur.',
             'credit': 'Photo : Jonathan Chen / Home Office, CC BY 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'Arrivées en petits bateaux (2022)', 'grand': '45 774',
             'barres': [('En 2018', '299', 299, 'e'), ('En 2022, le record', '45 774', 45774, 'r'),
                        ('En 2025', '41 472', 41472, 'e')],
             'texte': ('En sept ans, les canots sont devenus la <strong>première voie</strong> d’entrée irrégulière.')},
            {'etiquette': 'Solde migratoire au plus haut (mars 2023)', 'grand': '944 000',
             'barres': [('Année finie en mars 2023', '944 000', 944, 'r'), ('Année finie en juin 2026', '77 000', 77, 'e')],
             'texte': ('Un <strong>pic</strong> après le Brexit, puis le plus bas niveau depuis 1997.')},
            {'etiquette': 'Demandeurs d’asile logés à l’hôtel (juin 2026)', 'grand': '16 021',
             'barres': [('Septembre 2023, le pic', '56 018', 56018, 'e'), ('Juin 2026', '16 021', 16021, 'r')],
             'texte': ('Moins d’hôtels, mais des dossiers en <strong>appel</strong> qui s’accumulent.')},
            {'etiquette': 'Arrivées renvoyées en France (2025-2026)', 'grand': 'Environ 4 %',
             'barres': [('Arrivées en petits bateaux', '27 920', 27920, 'e'), ('Renvoyées en France', '1 087', 1087, 'r')],
             'texte': ('L’accord « <strong>un pour un</strong> » n’a pas freiné les traversées.')},
        ],
        'dates_s': 'la plus récente en premier : quand l’État durcit, quand il est freiné',
        'sens': {'v': '▲ Le durcissement freiné', 'r': '▼ Le durcissement'},
        'dates': [
            {'date': '4 sept. 2026', 'sens': 'r', 'titre': 'Le pacte Farage-Bardella',
             'texte': ('Reform UK et le Rassemblement national promettent d’<strong>empêcher tous les départs</strong> '
                       'de France.')},
            {'date': '6 juil. 2024', 'sens': 'v', 'titre': 'Le plan Rwanda abandonné',
             'texte': ('Tout juste élu, Keir Starmer le déclare « <strong>mort et enterré</strong> ».')},
            {'date': '15 nov. 2023', 'sens': 'v', 'titre': 'La Cour suprême dit non',
             'texte': ('Le Rwanda n’est pas un <strong>pays sûr</strong> : le plan est jugé illégal.')},
            {'date': '14 juin 2022', 'sens': 'v', 'titre': 'Le premier vol cloué au sol',
             'texte': ('La Cour européenne des droits de l’homme bloque le départ <strong>à la dernière minute</strong>.')},
            {'date': '1er janv. 2021', 'sens': 'r', 'titre': 'Fin de la libre circulation',
             'texte': ('Les Européens ont besoin d’un <strong>visa</strong>, comme le reste du monde.')},
        ],
        'article_resume': ('À Birmingham, Nigel Farage et Jordan Bardella signent un <strong>protocole contre les '
                           'traversées</strong> de la Manche, qu’ils promettent d’appliquer s’ils arrivent au pouvoir.'),
        'sources': [
            {'date': '26 nov. 2026',
             'texte': ('Le solde migratoire tombe à <strong>77 000</strong>, son plus bas niveau depuis 1997 hors '
                       'pandémie.')},
            {'date': '30 sept. 2026',
             'texte': ('Londres met fin à l’accord « <strong>un pour un</strong> » avec la France, faute d’accord pour le '
                       'prolonger.')},
            {'date': '27 août 2026',
             'texte': ('Le nombre de demandeurs d’asile logés à l’hôtel a <strong>baissé de moitié</strong> en un an.')},
        ],
    },
    'en': {
        'ligne': 'United Kingdom · Fiche 18 · 5-minute read',
        'maj': '10 December 2026',
        'titre_h1': 'Immigration<br>and asylum',
        'intro': ('Britain is an island, and its leaders long believed they could choose who comes in. The '
                  '<strong>small boats</strong> crossing the Channel shattered that illusion, just as legal immigration was '
                  'breaking records. <strong>Controlling the borders</strong> has become every government’s promise, and '
                  'Reform UK’s main argument.'),
        'citation': ('“We risk becoming an island of strangers, not a nation that walks forward '
                     '<span style="white-space:nowrap">together.”</span>'),
        'citation_src': 'Keir Starmer, launching the immigration white paper, 12 May 2025',
        'heros_alt': 'Two Border Force officers in uniform on the deck of a patrol vessel, with an inflatable boat on the water behind them',
        'heros_legende': 'Strait of Dover, June 2023: Border Force officers on a patrol vessel, in front of an interception boat.',
        'heros_credit': 'Photo: Simon Dawson / No 10 Downing Street, OGL 3',
        'idees': [
            {'annee': '2018', 'repere': 'January · The first crossings counted',
             'titre': 'Blocked at the ports, migrants now cross the Channel in dinghies.',
             'texte': ('As checks on lorries and the tunnel tightened, <strong>smugglers</strong> turned to overcrowded '
                       'inflatable boats. From a few hundred people in 2018, crossings rose to a <strong>record '
                       '45,774</strong> in 2022. Most claim asylum as soon as they arrive.'),
             'legende': 'Northern France, February 2025: Yvette Cooper and Bruno Retailleau beside an inflatable boat seized from smugglers.',
             'credit': 'Photo: Jonathan Chen / Home Office, CC BY 2.0'},
            {'annee': '2022', 'repere': 'April · The Rwanda deal',
             'titre': 'Sending asylum seekers abroad: a costly idea that failed.',
             'texte': ('To <strong>deter</strong> crossings, London planned to send asylum seekers to Rwanda. Judges '
                       'blocked the flights, then the Supreme Court ruled the plan unlawful. Scrapped in 2024, it cost '
                       '<strong>£700 million</strong> for four departures, all voluntary.'),
             'legende': 'London, 22 April 2024: Rishi Sunak defends the Rwanda plan behind a “Stop the boats” lectern.',
             'credit': 'Photo: Simon Walker / No 10 Downing Street, OGL 3'},
            {'annee': '2023', 'repere': 'March · Net migration at its peak',
             'titre': 'After Brexit, legal immigration soared before being sharply curbed.',
             'texte': ('The end of free movement was meant to cut immigration. But <strong>work visas</strong> and student '
                       'visas drew Indians, Nigerians and care workers: net migration reached <strong>944,000</strong>. '
                       'First the Conservatives, then Labour tightened the rules, and it fell back.'),
             'legende': 'Heathrow Airport, April 2018: the entrance to UK Border passport control.',
             'credit': 'Photo: Eric Fischer, CC BY 2.0'},
            {'annee': '2025', 'repere': 'July · The Epping protests',
             'titre': 'Housing asylum seekers has become an explosive local issue.',
             'texte': ('As cases piled up, the state housed asylum seekers in <strong>hotels</strong>, barracks and even '
                       'a barge. In Epping, in 2025, residents protested outside a hotel. The government promised to '
                       '<strong>close every hotel</strong>: by 2026 they held half as many people.'),
             'legende': 'Portland, July 2023: the Bibby Stockholm barge, moored in the port to house asylum seekers.',
             'credit': 'Photo: Ashley Smith, CC BY-SA 4.0'},
            {'annee': '2025', 'repere': '17 Nov. · The Mahmood reform',
             'titre': 'Under pressure from Reform UK, the left in power tightens asylum in turn.',
             'texte': ('On the Danish model, <strong>refugee status</strong> becomes temporary: reviewed every 30 months, '
                       'it only leads to settlement after <strong>20 years</strong>. London also agreed returns with '
                       'France, but the deal covered only a tiny share of arrivals.'),
             'legende': 'London, 5 September 2025: Shabana Mahmood arrives at the Home Office on the day she was appointed Home Secretary.',
             'credit': 'Photo: Jonathan Chen / Home Office, CC BY 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'Small boat arrivals (2022)', 'grand': '45,774',
             'barres': [('In 2018', '299', 299, 'e'), ('In 2022, the record', '45,774', 45774, 'r'),
                        ('In 2025', '41,472', 41472, 'e')],
             'texte': ('In seven years, dinghies became the <strong>main route</strong> for irregular entry.')},
            {'etiquette': 'Net migration at its peak (March 2023)', 'grand': '944,000',
             'barres': [('Year to March 2023', '944,000', 944, 'r'), ('Year to June 2026', '77,000', 77, 'e')],
             'texte': ('A <strong>peak</strong> after Brexit, then the lowest level since 1997.')},
            {'etiquette': 'Asylum seekers housed in hotels (June 2026)', 'grand': '16,021',
             'barres': [('September 2023, the peak', '56,018', 56018, 'e'), ('June 2026', '16,021', 16021, 'r')],
             'texte': ('Fewer hotels, but a growing pile of <strong>appeals</strong>.')},
            {'etiquette': 'Arrivals returned to France (2025-2026)', 'grand': 'About 4%',
             'barres': [('Small boat arrivals', '27,920', 27920, 'e'), ('Returned to France', '1,087', 1087, 'r')],
             'texte': ('The “<strong>one in, one out</strong>” deal did not slow the crossings.')},
        ],
        'dates_s': 'most recent first: when the state gets tougher, when it is held back',
        'sens': {'v': '▲ Toughening held back', 'r': '▼ Toughening'},
        'dates': [
            {'date': '4 Sept. 2026', 'sens': 'r', 'titre': 'The Farage-Bardella pact',
             'texte': ('Reform UK and the National Rally pledge to <strong>stop all departures</strong> from France.')},
            {'date': '6 July 2024', 'sens': 'v', 'titre': 'The Rwanda plan scrapped',
             'texte': ('Just elected, Keir Starmer declares it “<strong>dead and buried</strong>”.')},
            {'date': '15 Nov. 2023', 'sens': 'v', 'titre': 'The Supreme Court says no',
             'texte': ('Rwanda is not a <strong>safe country</strong>: the plan is ruled unlawful.')},
            {'date': '14 June 2022', 'sens': 'v', 'titre': 'The first flight grounded',
             'texte': ('The European Court of Human Rights blocks the departure <strong>at the last minute</strong>.')},
            {'date': '1 Jan. 2021', 'sens': 'r', 'titre': 'The end of free movement',
             'texte': ('Europeans now need a <strong>visa</strong>, like the rest of the world.')},
        ],
        'article_resume': ('In Birmingham, Nigel Farage and Jordan Bardella sign a <strong>pact against Channel '
                           'crossings</strong>, which they promise to apply if they come to power.'),
        'sources': [
            {'date': '26 Nov. 2026',
             'texte': ('Net migration falls to <strong>77,000</strong>, its lowest level since 1997 outside the '
                       'pandemic.')},
            {'date': '30 Sept. 2026',
             'texte': ('London ends the “<strong>one in, one out</strong>” deal with France after talks to extend it '
                       'fail.')},
            {'date': '27 Aug. 2026',
             'texte': ('The number of asylum seekers housed in hotels has <strong>halved</strong> in a year.')},
        ],
    },
}
