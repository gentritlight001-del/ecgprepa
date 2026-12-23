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

12 décembre 2026 : chaque idée est réécrite « comme un cours » (champ `cours`, maquette K validée par le propriétaire sur la
toile « Civi express : où placer les exemples ») : l'explication, puis les exemples racontés dans le texte, en rouge (`exm`).
Les nombres déjà montrés par « 4 chiffres » ne sont pas répétés dans le cours ; les 5 dates sont neuves (aucune n'est dans le
cours). Vérifié le 12 décembre 2026 : naufrage du 24 novembre 2021 (27 morts, le plus meurtrier de la Manche) ; cinq priorités de
Sunak, 4 janvier 2023 ; Illegal Migration Act promulgué le 20 juillet 2023 ; Safety of Rwanda Act, 25 avril 2024 ; interdiction
des proches pour les aides-soignants, 11 mars 2024 (100 000 demandes de visas d'aides-soignants et 120 000 de leurs proches
l'année précédente) ; Bibby Stockholm : premiers occupants le 7 août 2023, 39 évacués le 11 août (légionelle) ; Epping :
inculpation d'un résident pour agression sexuelle sur une adolescente de 14 ans, Cour d'appel le 29 août 2025 (138 demandeurs
d'asile autorisés à rester, PBS) ; commandement de la sécurité des frontières (Martin Hewitt, septembre 2024) ; premier renvoi
« one in, one out » le 18 septembre 2025 ; fin du visa d'aide-soignant pour les demandes venues de l'étranger le 22 juillet 2025
(gov.uk) ; Border Security, Asylum and Immigration Act promulgué le 2 décembre 2025, qui abroge le Safety of Rwanda Act (Free
Movement, Wikipédia : abrogation à confirmer sur legislation.gov.uk).
De mémoire : les camions et le tunnel avant les canots ; l'obligation de loger les demandeurs d'asile sans ressources.
"""

REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py asile_uk "
             "(module outils/civi-express/cours/asile_uk.py). Ne pas la regénérer avec fiche.py : cela effacerait le cours.")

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
        'p_sunak': 'images/asile-portrait-sunak.webp', 'p_starmer': 'images/asile-portrait-starmer.webp',
        'p_farage': 'images/asile-portrait-farage.webp', 'p_mahmood': 'images/asile-portrait-mahmood.webp',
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
        'hauteur_idees': 593,
        'ligne': 'Royaume-Uni · Fiche 18 · à lire en 10 minutes',
        'maj': '12 décembre 2026',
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
             'credit': 'Photo : Jonathan Chen / Home Office, CC BY 2.0',
             'cours': ['Pendant longtemps, les migrants qui voulaient rejoindre l’Angleterre se cachaient dans des camions ou tentaient le tunnel sous la Manche. Quand ces contrôles se renforcent, les <strong>passeurs</strong> se tournent vers des canots pneumatiques surchargés, lancés depuis les plages du Nord de la France. Les traversées se comptent bientôt par <strong>dizaines de milliers</strong> chaque année.',
                       'Le danger est extrême : le 24 novembre 2021, <b class="exm">un canot coule au large de Calais</b> et 27 personnes meurent, le pire naufrage jamais recensé dans la Manche. Le drame ne freine pourtant rien, et le sujet devient politique : en janvier 2023, le Premier ministre <b class="prs" data-p="sunak">Rishi Sunak</b> fait de <b class="exm">« Stop the boats »</b> (« arrêter les bateaux ») l’une de ses <strong>cinq priorités</strong>. Les canots deviennent le test de crédibilité du gouvernement.']},
            {'annee': '2022', 'repere': 'Avril · L’accord avec le Rwanda',
             'titre': 'Envoyer les demandeurs d’asile à l’étranger : une idée coûteuse qui a échoué.',
             'texte': ('Pour <strong>dissuader</strong> les traversées, Londres veut envoyer les demandeurs d’asile au '
                       'Rwanda. Les juges bloquent les vols, puis la Cour suprême juge le plan illégal. Abandonné en 2024, '
                       'il a coûté <strong>700 millions de livres</strong> pour quatre départs, tous volontaires.'),
             'legende': ('Londres, 22 avril 2024 : Rishi Sunak défend le plan Rwanda derrière un pupitre « Stop the '
                         'boats ».'),
             'credit': 'Photo : Simon Walker / No 10 Downing Street, OGL 3',
             'cours': ['Pour <strong>dissuader</strong> les traversées, les conservateurs veulent que le voyage ne serve à rien. En 2022, Londres signe un accord avec le Rwanda : les demandeurs d’asile arrivés en canot y seraient envoyés, sans espoir de revenir.',
                       'En 2023, <b class="exm">l’Illegal Migration Act</b> va plus loin : toute personne arrivée par bateau ne peut plus demander l’asile au Royaume-Uni. Mais les juges bloquent les vols, et la <strong>Cour suprême</strong> juge en novembre 2023 que le Rwanda n’est pas un pays sûr. Le gouvernement répond par <b class="exm">une loi qui déclare le Rwanda sûr</b>, contre l’avis des juges (le Safety of Rwanda Act, avril 2024). Résultat : quatre départs, tous volontaires, pour <strong>700 millions de livres</strong>. <b class="prs" data-p="starmer">Keir Starmer</b> abandonne le plan dès son arrivée au pouvoir, en juillet 2024.']},
            {'annee': '2023', 'repere': 'Mars · Le solde migratoire au plus haut',
             'titre': 'Après le Brexit, l’immigration légale a explosé avant d’être brutalement freinée.',
             'texte': ('La fin de la libre circulation devait réduire l’immigration. Mais les <strong>visas de '
                       'travail</strong> et d’études attirent des Indiens, des Nigérians, des aides-soignants : le solde '
                       'migratoire atteint <strong>944 000</strong>. Conservateurs puis travaillistes serrent la vis, et '
                       'il retombe.'),
             'legende': 'Aéroport de Heathrow, avril 2018 : l’entrée du contrôle des passeports de la UK Border.',
             'credit': 'Photo : Eric Fischer, CC BY 2.0',
             'cours': ['Le Brexit promettait de « reprendre le contrôle » des frontières. Paradoxe : l’immigration ne baisse pas, elle change d’origine.',
                       'Depuis le 1er janvier 2021, un Européen doit obtenir un visa comme n’importe quel étranger : c’est <b class="exm">le système à points</b>, qui récompense une offre d’emploi, un salaire, la maîtrise de l’anglais. Les <strong>visas de travail</strong> et d’études attirent alors des Indiens, des Nigérians, et surtout des <b class="exm">aides-soignants</b>, dont les maisons de retraite manquent : en un an, 100 000 visas sont demandés pour eux, et 120 000 pour leurs proches. Le solde migratoire bat <strong>tous les records</strong>. Les gouvernements serrent alors la vis : depuis mars 2024, un aide-soignant étranger ne peut plus venir avec sa famille, et le solde retombe.']},
            {'annee': '2025', 'repere': 'Juillet · Les manifestations d’Epping',
             'titre': 'Loger les demandeurs d’asile est devenu une question locale explosive.',
             'texte': ('Les dossiers s’accumulent et l’État loge les demandeurs d’asile dans des <strong>hôtels</strong>, '
                       'des casernes, une barge. À Epping, en 2025, des habitants manifestent devant un hôtel. Le '
                       'gouvernement promet de <strong>fermer tous les hôtels</strong> : ils sont deux fois moins occupés '
                       'en 2026.'),
             'legende': 'Portland, juillet 2023 : la barge Bibby Stockholm, amarrée dans le port pour loger des demandeurs d’asile.',
             'credit': 'Photo : Ashley Smith, CC BY-SA 4.0',
             'cours': ['Tant que leur dossier n’est pas tranché, l’État doit loger les demandeurs d’asile sans ressources. Comme les dossiers s’accumulent, il loue des <strong>hôtels</strong>, puis cherche des solutions moins chères.',
                       'La plus célèbre est <b class="exm">la barge Bibby Stockholm</b>, amarrée à Portland en 2023 : quatre jours après l’arrivée des premiers occupants, des traces de légionelle obligent à évacuer 39 personnes. Les hôtels coûtent alors <strong>8 millions de livres par jour</strong>, et ces sites censés être moins chers devaient finalement coûter 46 millions de plus. À <b class="exm">Epping</b>, près de Londres, l’été 2025 montre que l’hébergement peut enflammer une ville : un demandeur d’asile logé au Bell Hotel est inculpé d’agression sexuelle sur une adolescente, et les manifestations devant l’hôtel gagnent d’autres villes. Le gouvernement promet de <strong>fermer tous les hôtels</strong>.']},
            {'annee': '2025', 'repere': '17 nov. · La réforme Mahmood',
             'titre': 'Sous la pression de Reform UK, la gauche au pouvoir durcit l’asile à son tour.',
             'texte': ('Sur le modèle danois, le <strong>statut de réfugié</strong> devient temporaire : réexaminé tous '
                       'les 30 mois, il ne permet de s’installer qu’après <strong>20 ans</strong>. Londres négocie aussi '
                       'des renvois avec la France, mais l’accord ne touche qu’une infime part des arrivées.'),
             'legende': 'Londres, 5 septembre 2025 : Shabana Mahmood arrive au Home Office, le jour de sa nomination comme ministre de l’Intérieur.',
             'credit': 'Photo : Jonathan Chen / Home Office, CC BY 4.0',
             'cours': ['Les travaillistes jugeaient le plan Rwanda cher et inutile. <b class="prs" data-p="starmer">Keir Starmer</b> promet plutôt de <b class="exm">« smash the gangs »</b>, briser les réseaux de passeurs, et crée en 2024 un commandement de la sécurité des frontières. Mais les arrivées restent hautes et <strong>Reform UK</strong>, le parti de <b class="prs" data-p="farage">Nigel Farage</b>, progresse.',
                       'Le gouvernement durcit donc le ton. Avec la France, il signe l’accord <b class="exm">« one in, one out »</b> (« un qui entre, un qui sort ») : pour chaque migrant renvoyé en France, Londres accueille un réfugié venu par une voie légale. Le premier renvoi a lieu en septembre 2025, mais l’accord ne touche qu’une <strong>infime partie</strong> des arrivées, et Londres y met fin en septembre 2026. En novembre 2025, la ministre de l’Intérieur <b class="prs" data-p="mahmood">Shabana Mahmood</b> copie <b class="exm">le modèle danois</b> : le statut de réfugié devient temporaire, réexaminé tous les 30 mois.']},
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
             'texte': ('Reform UK et le Rassemblement national promettent d’<strong>empêcher tous les départs</strong> de France.')},
            {'date': '2 mars 2026', 'sens': 'r', 'titre': 'La protection temporaire en vigueur',
             'texte': ('Une demande d’asile déposée à partir de ce jour ne mène plus à une <strong>installation définitive</strong> avant vingt ans.')},
            {'date': '2 déc. 2025', 'sens': 'v', 'titre': 'La loi sur le Rwanda abrogée',
             'texte': ('La loi sur la sécurité des frontières <strong>abroge</strong> le Safety of Rwanda Act : le plan est enterré dans la loi.')},
            {'date': '29 août 2025', 'sens': 'v', 'titre': 'L’hôtel d’Epping reste ouvert',
             'texte': ('La Cour d’appel annule la décision qui obligeait ses <strong>138 occupants</strong> à partir.')},
            {'date': '22 juil. 2025', 'sens': 'r', 'titre': 'Plus d’aides-soignants recrutés à l’étranger',
             'texte': ('Le visa d’aide-soignant est <strong>fermé</strong> aux nouvelles demandes venues de l’étranger.')},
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
        'hauteur_idees': 537,
        'ligne': 'United Kingdom · Fiche 18 · 10-minute read',
        'maj': '12 December 2026',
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
             'credit': 'Photo: Jonathan Chen / Home Office, CC BY 2.0',
             'cours': ['For years, migrants trying to reach England hid in lorries or attempted the Channel Tunnel. As those checks tightened, <strong>smugglers</strong> switched to overcrowded inflatable boats launched from the beaches of northern France. Crossings soon ran into the <strong>tens of thousands</strong> a year.',
                       'The danger is extreme: on 24 November 2021, <b class="exm">a dinghy sank off Calais</b> and 27 people died, the deadliest shipwreck ever recorded in the Channel. Yet the tragedy changed nothing, and the issue became political: in January 2023, Prime Minister <b class="prs" data-p="sunak">Rishi Sunak</b> made <b class="exm">“Stop the boats”</b> one of his <strong>five priorities</strong>. The small boats became the test of the government’s credibility.']},
            {'annee': '2022', 'repere': 'April · The Rwanda deal',
             'titre': 'Sending asylum seekers abroad: a costly idea that failed.',
             'texte': ('To <strong>deter</strong> crossings, London planned to send asylum seekers to Rwanda. Judges '
                       'blocked the flights, then the Supreme Court ruled the plan unlawful. Scrapped in 2024, it cost '
                       '<strong>£700 million</strong> for four departures, all voluntary.'),
             'legende': 'London, 22 April 2024: Rishi Sunak defends the Rwanda plan behind a “Stop the boats” lectern.',
             'credit': 'Photo: Simon Walker / No 10 Downing Street, OGL 3',
             'cours': ['To <strong>deter</strong> crossings, the Conservatives wanted the journey to be pointless. In 2022, London signed a deal with Rwanda: asylum seekers who arrived by dinghy would be sent there, with no hope of coming back.',
                       'In 2023, <b class="exm">the Illegal Migration Act</b> went further: anyone arriving by boat could no longer claim asylum in the UK. But judges blocked the flights, and in November 2023 the <strong>Supreme Court</strong> ruled that Rwanda was not a safe country. The government replied with <b class="exm">a law declaring Rwanda safe</b>, overriding the judges (the Safety of Rwanda Act, April 2024). The result: four departures, all voluntary, for <strong>£700 million</strong>. <b class="prs" data-p="starmer">Keir Starmer</b> scrapped the plan as soon as he took office, in July 2024.']},
            {'annee': '2023', 'repere': 'March · Net migration at its peak',
             'titre': 'After Brexit, legal immigration soared before being sharply curbed.',
             'texte': ('The end of free movement was meant to cut immigration. But <strong>work visas</strong> and student '
                       'visas drew Indians, Nigerians and care workers: net migration reached <strong>944,000</strong>. '
                       'First the Conservatives, then Labour tightened the rules, and it fell back.'),
             'legende': 'Heathrow Airport, April 2018: the entrance to UK Border passport control.',
             'credit': 'Photo: Eric Fischer, CC BY 2.0',
             'cours': ['Brexit promised to “take back control” of the borders. The paradox: immigration did not fall, it changed origin.',
                       'Since 1 January 2021, Europeans have needed a visa like everyone else: this is <b class="exm">the points-based system</b>, which rewards a job offer, a salary and English. <strong>Work visas</strong> and student visas then drew Indians, Nigerians and, above all, <b class="exm">care workers</b>, whom care homes badly needed: in one year, 100,000 visas were requested for them and 120,000 for their families. Net migration broke <strong>every record</strong>. Governments then tightened the rules: since March 2024, foreign care workers can no longer bring their families, and the figure has fallen.']},
            {'annee': '2025', 'repere': 'July · The Epping protests',
             'titre': 'Housing asylum seekers has become an explosive local issue.',
             'texte': ('As cases piled up, the state housed asylum seekers in <strong>hotels</strong>, barracks and even '
                       'a barge. In Epping, in 2025, residents protested outside a hotel. The government promised to '
                       '<strong>close every hotel</strong>: by 2026 they held half as many people.'),
             'legende': 'Portland, July 2023: the Bibby Stockholm barge, moored in the port to house asylum seekers.',
             'credit': 'Photo: Ashley Smith, CC BY-SA 4.0',
             'cours': ['Until their claim is decided, the state must house asylum seekers who have no means of support. As cases piled up, it rented <strong>hotels</strong>, then looked for cheaper options.',
                       'The best known was <b class="exm">the Bibby Stockholm barge</b>, moored in Portland in 2023: four days after the first residents arrived, traces of legionella forced 39 people off. Hotels then cost <strong>£8 million a day</strong>, and these sites, meant to be cheaper, were set to cost £46 million more. In <b class="exm">Epping</b>, near London, the summer of 2025 showed that housing can set a town alight: an asylum seeker living at the Bell Hotel was charged with sexually assaulting a teenage girl, and protests outside the hotel spread to other towns. The government has promised to <strong>close every hotel</strong>.']},
            {'annee': '2025', 'repere': '17 Nov. · The Mahmood reform',
             'titre': 'Under pressure from Reform UK, the left in power tightens asylum in turn.',
             'texte': ('On the Danish model, <strong>refugee status</strong> becomes temporary: reviewed every 30 months, '
                       'it only leads to settlement after <strong>20 years</strong>. London also agreed returns with '
                       'France, but the deal covered only a tiny share of arrivals.'),
             'legende': 'London, 5 September 2025: Shabana Mahmood arrives at the Home Office on the day she was appointed Home Secretary.',
             'credit': 'Photo: Jonathan Chen / Home Office, CC BY 4.0',
             'cours': ['Labour saw the Rwanda plan as costly and useless. <b class="prs" data-p="starmer">Keir Starmer</b> promised instead to <b class="exm">“smash the gangs”</b> of smugglers and created a Border Security Command in 2024. But arrivals stayed high and <strong>Reform UK</strong>, <b class="prs" data-p="farage">Nigel Farage</b>’s party, kept rising.',
                       'So the government toughened its stance. With France, it signed the <b class="exm">“one in, one out”</b> deal: for every migrant returned to France, London takes in a refugee who applied through a legal route. The first return took place in September 2025, but the deal covered only a <strong>tiny share</strong> of arrivals, and London ended it in September 2026. In November 2025, Home Secretary <b class="prs" data-p="mahmood">Shabana Mahmood</b> copied <b class="exm">the Danish model</b>: refugee status became temporary, reviewed every 30 months.']},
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
            {'date': '2 March 2026', 'sens': 'r', 'titre': 'Temporary protection comes in',
             'texte': ('An asylum claim lodged from this day no longer leads to <strong>settlement</strong> before twenty years.')},
            {'date': '2 Dec. 2025', 'sens': 'v', 'titre': 'The Rwanda law repealed',
             'texte': ('The Border Security Act <strong>repeals</strong> the Safety of Rwanda Act: the plan is buried in law.')},
            {'date': '29 Aug. 2025', 'sens': 'v', 'titre': 'The Epping hotel stays open',
             'texte': ('The Court of Appeal overturns the ruling that forced its <strong>138 residents</strong> to leave.')},
            {'date': '22 July 2025', 'sens': 'r', 'titre': 'No more care workers recruited abroad',
             'texte': ('The care worker visa is <strong>closed</strong> to new applications from abroad.')},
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


# Exemples expliqués (maquette R1, décembre 2026) : une entrée par <b class="exm"> du cours, dans l'ordre.
# Chaque explication : où et quand, titre, un visuel propre à l'exemple, le récit (qui ne redit pas le visuel)
# et une phrase en anglais à réutiliser dans une copie.
def _e(quand, titre, visuel, recit, en):
    return {'quand': quand, 'titre': titre, 'visuel': visuel, 'recit': recit, 'en': en}

EXPL_FR = [
    [_e('Au large de Calais · 24 novembre 2021', 'Le naufrage du 24 novembre 2021',
        [('chiffres', [('≈ 30', 'personnes à bord', False), ('27', 'morts', True), ('2', 'survivants', False)])],
        'Sans visa, impossible de prendre le ferry : les migrants paient des <b>passeurs</b>, qui les entassent la nuit dans des canots pneumatiques bon marché. Ce soir-là, l’un d’eux se dégonfle en pleine mer ; parmi les morts, 16 Kurdes d’Irak. Le drame montre qu’en fermant les camions et le tunnel, on a rendu la traversée <b>plus dangereuse</b>, sans l’arrêter.',
        'The Channel tragedy of 24 November 2021 showed that tighter borders push migrants onto ever more dangerous routes.'),
     _e('Londres · 4 janvier 2023', '« Stop the boats », la promesse de Rishi Sunak',
        [('liste', 'Les cinq promesses de Rishi Sunak', ['Diviser l’inflation par deux', 'Relancer la croissance', 'Faire baisser la dette', 'Raccourcir l’attente à l’hôpital', 'Arrêter les bateaux'], 4)],
        'Début 2023, les conservateurs sont au pouvoir depuis treize ans et loin derrière les travaillistes dans les sondages. Sunak choisit des promesses <b>mesurables</b>, pour être jugé sur des résultats, et fait imprimer le slogan sur son pupitre. Mais les traversées dépendent des passeurs autant que de Londres : elles remontent en 2024, et il <b>perd les élections</b> de juillet.',
        'By making “Stop the boats” one of his five pledges, Rishi Sunak turned the Channel crossings into a test of his own credibility.')],
    [_e('Promulgué le 20 juillet 2023', 'L’Illegal Migration Act',
        [('duo', ('Ce que dit la loi', 'Toute personne arrivée en canot est expulsée, sans asile, sans séjour, sans nationalité, pour toujours.'),
                 ('Ce qui se passe', 'Personne n’est expulsé à ce titre : l’obligation n’entre jamais en vigueur.'))],
        'La loi veut rendre la traversée <b>inutile</b> : si arriver en canot ne mène jamais à l’asile, plus personne ne paiera un passeur. Mais elle repose sur une condition qu’elle ne peut pas remplir seule, trouver des pays prêts à reprendre les migrants. Les travaillistes en abrogent l’essentiel en 2025 : une loi qui <b>affiche la fermeté</b> sans pouvoir l’appliquer.',
        'The 2023 Illegal Migration Act barred small-boat arrivals from claiming asylum, yet its duty to remove them never came into force.'),
     _e('Promulgué le 25 avril 2024', 'Le Safety of Rwanda Act',
        [('frise', [('15 novembre 2023', 'La Cour suprême juge le plan illégal.', False), ('Décembre 2023', 'Londres signe un traité avec le Rwanda.', False),
                    ('25 avril 2024', 'La loi déclare le Rwanda sûr, contre l’avis des juges.', True), ('Juillet 2024', 'Aucun vol forcé : Keir Starmer enterre le plan.', False)])],
        'Le Royaume-Uni n’a pas de Constitution écrite au-dessus des lois : le <b>Parlement est souverain</b>, il peut voter une loi qui efface une décision de justice. La loi ne rend pas le Rwanda plus sûr, elle interdit seulement aux juges de dire le contraire. L’épisode oppose cette souveraineté à l’<b>État de droit</b>.',
        'When the Supreme Court ruled the Rwanda plan unlawful, Parliament simply passed a law declaring Rwanda safe.')],
    [_e('Depuis le 1er janvier 2021', 'Le système d’immigration à points',
        [('duo', ('Avant 2021', 'Un Européen vient vivre et travailler sans visa : c’est la libre circulation.'),
                 ('Depuis 2021', 'Européens et non-Européens passent par les mêmes critères.'))],
        'On gagne des points avec une offre d’un <b>employeur agréé</b>, un poste qualifié, un bon anglais et un salaire assez élevé. Il n’y a <b>pas de quota</b> : tant que les entreprises recrutent, les visas suivent. Le Brexit change donc l’origine des migrants plus que leur nombre : moins de Polonais et de Roumains, beaucoup plus d’Indiens et de Nigérians.',
        'Since 2021, a points-based system has applied to EU and non-EU migrants alike, so Brexit changed where migrants come from, not how many come.'),
     _e('Ouvert le 15 février 2022', 'Le visa des aides-soignants',
        [('frise', [('15 février 2022', 'Le visa de travail s’ouvre aux aides-soignants.', False), ('2022-2025', 'De faux postes vendus aux candidats : plus de 170 employeurs perdent leur agrément.', False),
                    ('22 juillet 2025', 'Fin du recrutement à l’étranger.', True)])],
        'Le métier est dur, mal payé, et depuis le Brexit les Européens qui l’occupaient ne viennent plus : les <b>maisons de retraite</b> manquent de bras. Le visa attire des candidats d’Inde, du Nigeria ou du Zimbabwe. C’est la contradiction britannique : le pays veut <b>moins d’immigration</b>, mais ses services en dépendent.',
        'Britain wants less immigration, yet its care homes depend on foreign workers recruited through the care worker visa.')],
    [_e('Port de Portland (Dorset) · 2023-2024', 'La barge Bibby Stockholm',
        [('chiffres', [('3', 'étages', False), ('500', 'hommes au plus', False), ('+ 20 M£', 'dépensés', True)])],
        'Les hôtels coûtent cher et fâchent les villes qui les accueillent : le gouvernement veut prouver qu’on peut loger les demandeurs d’asile <b>autrement</b>. Mais la légionelle, puis la mort d’un demandeur d’asile albanais à bord en décembre 2023, font de la barge un <b>symbole</b>. Les travaillistes la vident fin 2024.',
        'The Bibby Stockholm barge became the symbol of a deterrence policy that proved both controversial and costly.'),
     _e('Essex · été 2025', 'Les manifestations d’Epping',
        [('frise', [('Juillet 2025', 'Un demandeur d’asile logé au Bell Hotel agresse une adolescente de 14 ans.', False), ('Été 2025', 'Manifestations devant l’hôtel, puis dans d’autres villes.', True),
                    ('Septembre 2025', 'Il est condamné à un an de prison.', False), ('Octobre 2025', 'Libéré par erreur, retrouvé, puis expulsé en Éthiopie.', False)])],
        'Epping est une petite ville au nord-est de Londres. L’affaire la dépasse vite : les manifestations gagnent d’autres villes, et la libération par erreur de l’agresseur donne l’impression que l’État a <b>perdu le contrôle</b>. Un fait divers local devient une <b>crise nationale</b>.',
        'The Epping protests of summer 2025 showed how a single local crime could turn asylum housing into a national crisis.')],
    [_e('La promesse de Keir Starmer · 2024', '« Smash the gangs », briser les réseaux',
        [('chiffres', [('Sept. 2024', 'création du commandement des frontières', False), ('150 M£', 'sur deux ans', True)])],
        'Pour les travaillistes, le plan Rwanda punissait les migrants au lieu de viser ceux qui organisent les traversées et encaissent l’argent : les <b>passeurs</b>. Starmer promet de les traiter comme des terroristes et confie le nouveau commandement à l’ancien policier Martin Hewitt. Une loi de décembre 2025 permet même de <b>saisir les téléphones</b> des migrants pour remonter les filières.',
        'Keir Starmer promised to “smash the gangs” behind the crossings and to treat people smugglers like terrorists.'),
     _e('Signé en juillet 2025 · premier renvoi le 18 septembre', 'L’accord « un pour un » avec la France',
        [('echange', 'Royaume-Uni', 'France', '1 migrant arrivé en canot, renvoyé', '1 demandeur d’asile, venu légalement')],
        'Depuis le Brexit, Londres ne peut plus renvoyer de migrants vers l’Union européenne : il lui faut un <b>accord avec Paris</b>. L’idée est de rendre la traversée inutile, puisqu’elle peut finir par un retour en France, tout en ouvrant une <b>voie légale</b>. Mais les renvois restent trop rares pour dissuader, et Londres annonce la fin de l’accord le 30 septembre 2026.',
        'Under the “one in, one out” deal signed with France in 2025, each migrant returned is matched by a refugee admitted through a legal route.'),
     _e('Réforme Mahmood · 17 novembre 2025', 'Le modèle danois',
        [('duo', ('Danemark', 'Titres de séjour d’un ou deux ans, retour poussé dès que le pays d’origine est jugé sûr.'),
                 ('Royaume-Uni', 'Statut de réfugié temporaire, installation définitive après 20 ans.'))],
        'Au Danemark, ce n’est pas l’extrême droite mais la <b>gauche au pouvoir</b>, les sociaux-démocrates de Mette Frederiksen, qui a rendu l’asile parmi les plus durs d’Europe. En copiant ce modèle, Shabana Mahmood fait un pari : être ferme sur l’asile pour reprendre à <b>Reform UK</b> les électeurs inquiets.',
        'Shabana Mahmood’s 2025 reform copied the Danish model, making refugee status temporary rather than a path to settlement.')],
]
for _ti, _ex in zip(TEXTE['fr']['idees'], EXPL_FR):
    _ti['expl'] = _ex

# Les personnes du cours (nom en bleu, survol = qui est-ce), marquées <b class="prs" data-p="..."> dans le cours.
TEXTE['fr']['personnes'] = {
    'sunak': {'nom': 'Rishi Sunak', 'role': 'Premier ministre conservateur · 2022-2024', 'img': 'p_sunak', 'cadre': '50% 35%',
              'visuel': [('chiffres', [('2022-2024', 'à Downing Street', False), ('121', 'sièges conservateurs en 2024, leur pire score', True)])],
              'recit': 'Ministre des Finances pendant le Covid, il devient Premier ministre en octobre 2022, après la chute de Liz Truss. Il fait des petits bateaux sa <b>priorité</b> : plan Rwanda, Illegal Migration Act, slogan « Stop the boats ». En juillet 2024, il conduit les conservateurs à la <b>pire défaite</b> de leur histoire, puis laisse la tête du parti à Kemi Badenoch.',
              'en': 'Rishi Sunak staked his premiership on stopping the boats, and led the Conservatives to their worst defeat in 2024.'},
    'starmer': {'nom': 'Keir Starmer', 'role': 'Premier ministre travailliste · 2024-2026', 'img': 'p_starmer', 'cadre': '45% 30%',
                'visuel': [('chiffres', [('411', 'sièges travaillistes en 2024', False), ('22 juin 2026', 'il annonce sa démission', True)])],
                'recit': 'Ancien chef du parquet d’Angleterre, il prend la tête du Labour en 2020 et gagne largement les élections de juillet 2024. Il enterre aussitôt le plan Rwanda, puis <b>durcit le ton</b> face à Reform UK : en mai 2025, il dit craindre que le pays devienne « une île d’étrangers ». Lâché par ses députés, il démissionne en 2026 ; <b>Andy Burnham</b> lui succède le 20 juillet.',
                'en': 'Keir Starmer scrapped the Rwanda plan, then hardened his tone on immigration as Reform UK rose in the polls.'},
    'farage': {'nom': 'Nigel Farage', 'role': 'Chef de Reform UK · député depuis 2024', 'img': 'p_farage', 'cadre': '50% 30%',
               'visuel': [('chiffres', [('14 %', 'des voix pour Reform UK en 2024', False), ('5', 'députés, dont lui', True)])],
               'recit': 'Figure du Brexit avec UKIP puis le Brexit Party, il fait de l’immigration son <b>thème central</b>. En 2024, il est enfin élu député, à Clacton. Depuis, Reform UK progresse et pousse les autres partis à durcir leur politique. En septembre 2026, il signe avec Jordan Bardella un <b>pacte</b> contre les traversées de la Manche.',
               'en': 'Nigel Farage’s Reform UK has made immigration the issue that shapes British politics.'},
    'mahmood': {'nom': 'Shabana Mahmood', 'role': 'Ministre de l’Intérieur · nommée en 2025', 'img': 'p_mahmood', 'cadre': '50% 30%',
                'visuel': [('frise', [('17 novembre 2025', 'Elle présente sa réforme de l’asile.', True), ('5 septembre 2025', 'Ministre de l’Intérieur.', False),
                                      ('Juillet 2024', 'Ministre de la Justice.', False), ('2010', 'Élue députée de Birmingham Ladywood.', False)])],
                'recit': 'Avocate, fille d’immigrés venus du Pakistan, elle incarne l’aile du Labour qui veut <b>reprendre le contrôle</b> de l’immigration pour couper l’herbe sous le pied de Reform UK.',
                'en': 'Shabana Mahmood, herself the daughter of Pakistani immigrants, led Labour’s hardening of asylum policy in 2025.'},
}


EXPL_EN = [
    [_e('Off Calais · 24 November 2021', 'The shipwreck of 24 November 2021',
        [('chiffres', [('≈ 30', 'people on board', False), ('27', 'dead', True), ('2', 'survivors', False)])],
        'Without a visa, migrants cannot board a ferry: they pay <b>smugglers</b>, who cram them into cheap inflatable dinghies at night. That evening, one of them deflated in open sea; among the dead were 16 Iraqi Kurds. The tragedy showed that closing off lorries and the tunnel had made the crossing <b>more dangerous</b>, without stopping it.',
        'The Channel tragedy of 24 November 2021 showed that tighter borders push migrants onto ever more dangerous routes.'),
     _e('London · 4 January 2023', '“Stop the boats”, Rishi Sunak’s pledge',
        [('liste', 'Rishi Sunak’s five pledges', ['Halve inflation', 'Grow the economy', 'Reduce debt', 'Cut NHS waiting lists', 'Stop the boats'], 4)],
        'In early 2023, the Conservatives had been in power for thirteen years and trailed Labour far behind in the polls. Sunak chose <b>measurable</b> pledges, to be judged on results, and had the slogan printed on his lectern. But crossings depend on smugglers as much as on London: they rose again in 2024, and he <b>lost the election</b> in July.',
        'By making “Stop the boats” one of his five pledges, Rishi Sunak turned the Channel crossings into a test of his own credibility.')],
    [_e('Royal Assent on 20 July 2023', 'The Illegal Migration Act',
        [('duo', ('What the law says', 'Anyone arriving by small boat is removed, with no asylum, no right to stay, no citizenship, ever.'),
                 ('What happens', 'Nobody is removed under it: the duty never comes into force.'))],
        'The law aimed to make the crossing <b>pointless</b>: if arriving by dinghy never leads to asylum, nobody will pay a smuggler. But it relied on a condition it could not meet on its own: finding countries willing to take migrants back. Labour repealed most of it in 2025: a law that <b>looked tough</b> but could not be enforced.',
        'The 2023 Illegal Migration Act barred small-boat arrivals from claiming asylum, yet its duty to remove them never came into force.'),
     _e('Royal Assent on 25 April 2024', 'The Safety of Rwanda Act',
        [('frise', [('15 November 2023', 'The Supreme Court rules the plan unlawful.', False), ('December 2023', 'London signs a treaty with Rwanda.', False),
                    ('25 April 2024', 'The law declares Rwanda safe, against the judges.', True), ('July 2024', 'No forced flight: Keir Starmer scraps the plan.', False)])],
        'Britain has no written constitution above its laws: <b>Parliament is sovereign</b>, and it can pass a law that overturns a court ruling. The Act did not make Rwanda any safer; it simply barred judges from saying otherwise. The episode pitted that sovereignty against the <b>rule of law</b>.',
        'When the Supreme Court ruled the Rwanda plan unlawful, Parliament simply passed a law declaring Rwanda safe.')],
    [_e('Since 1 January 2021', 'The points-based immigration system',
        [('duo', ('Before 2021', 'Europeans could live and work without a visa: free movement.'),
                 ('Since 2021', 'EU and non-EU migrants meet the same criteria.'))],
        'Points come from a job offer from an <b>approved sponsor</b>, a skilled post, good English and a high enough salary. There is <b>no cap</b>: as long as employers recruit, visas follow. So Brexit changed where migrants come from more than how many come: fewer Poles and Romanians, many more Indians and Nigerians.',
        'Since 2021, a points-based system has applied to EU and non-EU migrants alike, so Brexit changed where migrants come from, not how many come.'),
     _e('Opened on 15 February 2022', 'The care worker visa',
        [('frise', [('15 February 2022', 'The work visa opens to care workers.', False), ('2022-2025', 'Fake jobs sold to applicants: over 170 employers lose their licence.', False),
                    ('22 July 2025', 'Overseas recruitment ends.', True)])],
        'The job is hard and badly paid, and since Brexit the Europeans who did it no longer come: <b>care homes</b> are short of staff. The visa drew applicants from India, Nigeria and Zimbabwe. That is the British contradiction: the country wants <b>less immigration</b>, but its services depend on it.',
        'Britain wants less immigration, yet its care homes depend on foreign workers recruited through the care worker visa.')],
    [_e('Portland harbour (Dorset) · 2023-2024', 'The Bibby Stockholm barge',
        [('chiffres', [('3', 'decks', False), ('500', 'men at most', False), ('£20m+', 'spent', True)])],
        'Hotels are costly and anger the towns that host them: the government wanted to prove that asylum seekers could be housed <b>differently</b>. But Legionella, then the death of an Albanian asylum seeker on board in December 2023, turned the barge into a <b>symbol</b>. Labour emptied it in late 2024.',
        'The Bibby Stockholm barge became the symbol of a deterrence policy that proved both controversial and costly.'),
     _e('Essex · summer 2025', 'The Epping protests',
        [('frise', [('July 2025', 'An asylum seeker housed at the Bell Hotel assaults a 14-year-old girl.', False), ('Summer 2025', 'Protests outside the hotel, then in other towns.', True),
                    ('September 2025', 'He is jailed for a year.', False), ('October 2025', 'Released by mistake, found, then deported to Ethiopia.', False)])],
        'Epping is a small town north-east of London. The affair soon went beyond it: protests spread to other towns, and the mistaken release of the attacker suggested the state had <b>lost control</b>. A local crime became a <b>national crisis</b>.',
        'The Epping protests of summer 2025 showed how a single local crime could turn asylum housing into a national crisis.')],
    [_e('Keir Starmer’s pledge · 2024', '“Smash the gangs”',
        [('chiffres', [('Sept. 2024', 'Border Security Command created', False), ('£150m', 'over two years', True)])],
        'For Labour, the Rwanda plan punished migrants instead of targeting those who organise the crossings and pocket the money: the <b>smugglers</b>. Starmer pledged to treat them like terrorists and put a former police chief, Martin Hewitt, in charge of the new command. A law of December 2025 even allows officers to <b>seize migrants’ phones</b> to trace the networks.',
        'Keir Starmer promised to “smash the gangs” behind the crossings and to treat people smugglers like terrorists.'),
     _e('Signed in July 2025 · first return on 18 September', 'The “one in, one out” deal with France',
        [('echange', 'United Kingdom', 'France', '1 migrant who came by dinghy, returned', '1 asylum seeker, arriving legally')],
        'Since Brexit, London can no longer send migrants back to the EU: it needs a <b>deal with Paris</b>. The idea was to make the crossing pointless, since it may end with a return to France, while opening a <b>legal route</b>. But returns stayed too rare to deter anyone, and London announced the end of the deal on 30 September 2026.',
        'Under the “one in, one out” deal signed with France in 2025, each migrant returned is matched by a refugee admitted through a legal route.'),
     _e('Mahmood reform · 17 November 2025', 'The Danish model',
        [('duo', ('Denmark', 'Residence permits of one or two years; return pushed as soon as the home country is judged safe.'),
                 ('United Kingdom', 'Temporary refugee status; permanent settlement only after 20 years.'))],
        'In Denmark, it was not the far right but the <b>governing left</b>, Mette Frederiksen’s Social Democrats, that made asylum one of the toughest in Europe. By copying that model, Shabana Mahmood made a bet: be tough on asylum to win back worried voters from <b>Reform UK</b>.',
        'Shabana Mahmood’s 2025 reform copied the Danish model, making refugee status temporary rather than a path to settlement.')],
]
for _ti, _ex in zip(TEXTE['en']['idees'], EXPL_EN):
    _ti['expl'] = _ex

TEXTE['en']['personnes'] = {
    'sunak': {'nom': 'Rishi Sunak', 'role': 'Conservative Prime Minister · 2022-2024', 'img': 'p_sunak', 'cadre': '50% 35%',
              'visuel': [('chiffres', [('2022-2024', 'in Downing Street', False), ('121', 'Conservative seats in 2024, their worst result', True)])],
              'recit': 'Chancellor during Covid, he became Prime Minister in October 2022, after Liz Truss fell. He made small boats his <b>priority</b>: the Rwanda plan, the Illegal Migration Act, the “Stop the boats” slogan. In July 2024, he led the Conservatives to the <b>worst defeat</b> in their history, then handed the party over to Kemi Badenoch.',
              'en': 'Rishi Sunak staked his premiership on stopping the boats, and led the Conservatives to their worst defeat in 2024.'},
    'starmer': {'nom': 'Keir Starmer', 'role': 'Labour Prime Minister · 2024-2026', 'img': 'p_starmer', 'cadre': '45% 30%',
                'visuel': [('chiffres', [('411', 'Labour seats in 2024', False), ('22 June 2026', 'he announces his resignation', True)])],
                'recit': 'A former Director of Public Prosecutions, he became Labour leader in 2020 and won a landslide in July 2024. He scrapped the Rwanda plan at once, then <b>hardened his tone</b> against Reform UK: in May 2025, he warned that Britain risked becoming “an island of strangers”. Abandoned by his MPs, he resigned in 2026; <b>Andy Burnham</b> took over on 20 July.',
                'en': 'Keir Starmer scrapped the Rwanda plan, then hardened his tone on immigration as Reform UK rose in the polls.'},
    'farage': {'nom': 'Nigel Farage', 'role': 'Reform UK leader · MP since 2024', 'img': 'p_farage', 'cadre': '50% 30%',
               'visuel': [('chiffres', [('14%', 'of the vote for Reform UK in 2024', False), ('5', 'MPs, including him', True)])],
               'recit': 'A leading Brexit figure with UKIP and then the Brexit Party, he made immigration his <b>central theme</b>. In 2024, he was finally elected MP, for Clacton. Since then, Reform UK has risen and pushed other parties to toughen their policies. In September 2026, he signed a <b>pact</b> with Jordan Bardella against Channel crossings.',
               'en': 'Nigel Farage’s Reform UK has made immigration the issue that shapes British politics.'},
    'mahmood': {'nom': 'Shabana Mahmood', 'role': 'Home Secretary · appointed in 2025', 'img': 'p_mahmood', 'cadre': '50% 30%',
                'visuel': [('frise', [('17 November 2025', 'She unveils her asylum reform.', True), ('5 September 2025', 'Home Secretary.', False),
                                      ('July 2024', 'Justice Secretary.', False), ('2010', 'Elected MP for Birmingham Ladywood.', False)])],
                'recit': 'A barrister and the daughter of Pakistani immigrants, she embodies the wing of Labour that wants to <b>regain control</b> of immigration to take the wind out of Reform UK’s sails.',
                'en': 'Shabana Mahmood, herself the daughter of Pakistani immigrants, led Labour’s hardening of asylum policy in 2025.'},
}
