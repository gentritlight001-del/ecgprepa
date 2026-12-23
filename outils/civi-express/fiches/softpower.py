"""Fiche express États-Unis n° 47 : le soft power (décembre 2026).

Faite à la demande du propriétaire (« 47 »), le 11 décembre 2026, et mise en ligne directement comme les fiches 03 à 46.
Troisième et dernière fiche du thème « Le monde », dernière fiche de la liste des États-Unis.
Périmètre : l'influence par l'attraction (le concept de Joseph Nye, la culture de masse, la diplomatie culturelle de la guerre
froide, les échanges universitaires, l'érosion de 2025-2026). Ne reprend pas le plan Marshall (fiche 05), les géants du numérique
(fiche 38), les étudiants étrangers et les chiffres d'Open Doors (fiches 32 et 46), le rêve américain (fiche 17), la grève des
scénaristes (fiche 42), la politique étrangère et l'OTAN (fiche 45) ni la Chine en général (fiche 46).

Faits vérifiés le 11 décembre 2026 (recherche web, pages lues) :
- Joseph Nye, Soft Power: The Means to Success in World Politics (PublicAffairs, 2004) : « It is the ability to get what you want
  through attraction rather than coercion or payments » (cité par le Belfer Center de Harvard et la revue American Diplomacy de
  l'université de Caroline du Nord) ; le mot est forgé en 1990 (Belfer Center).
- Brand Finance, Global Soft Power Index 2026 (20 janvier 2026, Davos) : États-Unis premiers avec 74,9 sur 100 (- 4,6 points, la
  plus forte baisse des 193 pays, donc 79,5 en 2025), Chine deuxième avec 73,5 (72,8 en 2025, China Daily) ; réputation des
  États-Unis tombée au 26e rang.
- Pew Research Center, 23 juin 2026 (36 pays, 8 février au 13 mai 2026) : médiane de 37 % d'opinions favorables aux États-Unis ;
  série française (topline) : 63 % en 2002, 31 % en mars 2003, 74 % en 2009, 65 % en 2021, 46 % en 2024, 36 % en 2025, 27 % en
  2026, le plus bas de la série. Rapport du 15 juillet 2026 : la Chine vue plus favorablement que les États-Unis dans la plupart des
  36 pays (CFR, 27 juillet 2026 ; Boston Globe, 16 juillet 2026 : 25 pays sur 36).
- CNC, estimations de fin d'année 2025 (communiqué du 30 décembre 2025) : films français 37,7 % des entrées, films américains
  35,8 %, autres films 26,5 % par différence.
- Marco Rubio, 10 mars 2025 : 83 % des programmes de l'USAID annulés, le reste confié au département d'État (NPR, CBS, Al Jazeera).
- Loi Fulbright signée par Harry Truman le 1er août 1946 ; plus de 400 000 « Fulbrighters » (site du programme). Démission de onze
  des douze membres du conseil Fulbright le 11 juin 2025, pour ingérence du gouvernement (NPR).
- Tournée de Dizzy Gillespie pour le département d'État, de mars à mai 1956, commencée à Abadan (Iran) (Meridian, NPR).
- Euro Disney ouvert le 12 avril 1992 à Marne-la-Vallée ; Ariane Mnouchkine associée au mot « Tchernobyl culturel » (elle dit
  l'avoir prononcé en privé, Time).
- USIA créée le 1er août 1953 (plan de réorganisation n° 8 d'Eisenhower) et supprimée le 1er octobre 1999 (Archives nationales) ;
  USAID créée par le décret 10973 de Kennedy du 3 novembre 1961 (American Presidency Project).
- Voix de l'Amérique : le juge Lamberth annule le 7 mars 2026 les décisions de Kari Lake et ordonne le 17 mars le retour des
  émissions (NPR) ; le 10 novembre 2026, une cour d'appel juge illégal le licenciement de son directeur Michael Abramowitz, renvoyé
  en août 2025 (Washington Post, repris par l'Anchorage Daily News).
- Carnegie Endowment, 29 septembre 2026 : « Squandering Attraction », des dégâts « qui pourraient ne pas être réparés avant des
  décennies ».
- Article du site (novembre 2026) : GTA VI, environ 3,79 milliards de dollars de ventes en un jour, le 19 novembre 2026.
De mémoire (non revérifié en ligne) : la notion d'« exception culturelle » défendue par la France dans les négociations du GATT
(1993) ; Louis Armstrong renonce en septembre 1957 à une tournée en URSS après la crise de Little Rock ; Benny Goodman en tournée
en URSS en 1962 ; la tournée européenne des All Stars d'Armstrong à l'automne 1949.
Photos (Wikimedia Commons) : Times Square la nuit, 26 juillet 2019 (Nkon21, CC BY-SA 4.0) ; Joseph Nye à Chatham House, 10 mai
2011 (Chatham House, CC BY 2.0) ; entrée de Frontierland à Euro Disney, 10 novembre 1992 (Yolanl, CC BY 4.0) ; Louis Armstrong à
l'aéroport de Schiphol, 12 octobre 1949 (Joop van Bilsen / Anefo, Archives nationales des Pays-Bas, CC0) ; J. William Fulbright en
1960 (Bachrach, domaine public, droits non renouvelés) ; enseigne de l'USAID recouverte de ruban adhésif, Washington, 7 février
2025 (G. Edward Johnson, CC BY 4.0). Les photos d'Armstrong au Ghana (1956) ont été écartées : licence incertaine.
"""

REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py softpower "
              "(module outils/civi-express/cours/softpower.py). Ne pas la regénérer avec fiche.py : cela effacerait le cours.")


FICHE = {
    'slug': 'le-soft-power',
    'surligne': 'rgba(255,105,180,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Soft power',
             'titre_fr': 'Le soft power · Civilisation anglophone',
             'titre_en': 'Soft power · Civilisation anglophone',
             'description': ('Fiche express sur le soft power américain : le concept de Joseph Nye, la culture de masse, le '
                             'jazz de la guerre froide, les échanges universitaires et le recul de 2025-2026. En anglais, avec '
                             'une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 50%'},
    'idees': [
        {'img': 'nye', 'cadre': '50% 30%'},
        {'img': 'eurodisney', 'cadre': '50% 50%'},
        {'img': 'armstrong', 'cadre': '60% 35%'},
        {'img': 'fulbright', 'cadre': '50% 30%'},
        {'img': 'usaid', 'cadre': '45% 45%'},
    ],
    'images': {
        'heros': 'images/soft-heros.webp',
        'nye': 'images/soft-nye.webp',
        'eurodisney': 'images/soft-eurodisney.webp',
        'armstrong': 'images/soft-armstrong.webp',
        'fulbright': 'images/soft-fulbright.webp',
        'usaid': 'images/soft-usaid.webp',
        'article': '../../../../actualites/monde/images/gta-vi-lancement-record-2026.webp',
    },
    'mots': [
        ('the power of attraction', 'le pouvoir d’attraction'),
        ('smart power', 'la puissance « intelligente »'),
        ('cultural exports', 'les exportations culturelles'),
        ('a blockbuster', 'un film à grand succès'),
        ('cultural imperialism', 'l’impérialisme culturel'),
        ('public diplomacy', 'la diplomatie publique'),
        ('a propaganda tool', 'un instrument de propagande'),
        ('an exchange program', 'un programme d’échange'),
        ('development aid', 'l’aide au développement'),
        ('global standing', 'le prestige international'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/monde/articles/gta-vi-lancement-record-2026.html',
        'img': 'article',
        'alt': ('Une immense affiche publicitaire de Grand Theft Auto VI, avec la date du 19 novembre 2026, sur un immeuble de '
                'Leipzig, au-dessus d’un tramway rouge'),
        'meta': 'États-Unis · novembre 2026',
        'titre': 'GTA VI : record historique, 3,79 milliards de dollars de ventes en un jour selon Take-Two',
    },
    'sources': [
        {'org': 'The Washington Post', 'fond': '#e6f2ec', 'coul': '#1f6b4a',
         'liens': [('https://adn.com/nation-world/2026/11/10/appeals-court-says-voice-of-america-director-was-fired-illegally-by-former-head-kari-lake',
                    'Washington Post: VOA director was fired illegally')]},
        {'org': 'Carnegie Endowment', 'fond': '#e8eef8', 'coul': '#1f4e96',
         'liens': [('https://carnegieendowment.org/research/2026/09/squandering-attraction-how-the-second-trump-administration-is-undermining-american-soft-power',
                    'Carnegie: Squandering attraction')]},
        {'org': 'CFR', 'fond': '#fbeee4', 'coul': '#a3520f',
         'liens': [('https://www.cfr.org/articles/china-now-outranks-the-united-states-in-global-favorability-what-happened',
                    'CFR: China now outranks the U.S. in favorability')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 47 · à lire en 5 minutes',
        'maj': '11 décembre 2026',
        'titre_h1': 'Le soft<br>power',
        'h1_taille': 68,
        'intro': ('La puissance ne se mesure pas seulement en <strong>soldats</strong> et en dollars. Une grande part de '
                  'l’influence américaine tient à ce que le reste du monde regarde, écoute et désire : films, musique, '
                  'marques, universités, valeurs. Cette <strong>séduction</strong> ouvre des portes que la force ne peut pas '
                  'enfoncer ; mais elle dépend de l’image que le pays donne de lui-même, et elle se perd plus vite qu’elle '
                  'ne se <strong>gagne</strong>.'),
        'citation': ('« C’est la capacité d’obtenir ce que l’on veut par l’attraction plutôt que par la contrainte ou '
                     'l’<span style="white-space:nowrap">argent. »</span>'),
        'citation_src': 'Joseph Nye, Soft Power: The Means to Success in World Politics, 2004 (traduit)',
        'heros_alt': ('Times Square la nuit, à New York : une foule sur la place, entourée d’immeubles couverts d’écrans '
                      'publicitaires lumineux'),
        'heros_legende': ('New York, 26 juillet 2019 : Times Square et ses écrans publicitaires géants, une nuit d’été.'),
        'heros_credit': 'Photo : Nkon21, CC BY-SA 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1990', 'repere': 'Joseph Nye invente le mot',
             'titre': 'La puissance ne se réduit pas à la force : un pays peut aussi séduire.',
             'texte': ('Le politologue Joseph Nye forge l’expression <strong>soft power</strong> en 1990 : obtenir des autres '
                       'ce que l’on veut parce qu’ils <strong>admirent</strong> votre culture, vos valeurs et votre politique. '
                       'Ce n’est pas le contraire de la force : savoir mêler les deux, c’est le « <strong>smart '
                       'power</strong> ».'),
             'legende': ('Londres, 10 mai 2011 : le politologue Joseph Nye lors d’une conférence à Chatham House.'),
             'credit': 'Photo : Chatham House, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '1992', 'repere': '12 avril · Euro Disney ouvre près de Paris',
             'titre': 'La culture de masse exporte un mode de vie, sans que l’État s’en mêle.',
             'texte': ('Films, séries, musique, jeux vidéo, marques : le <strong>marché</strong> fait plus pour l’image du pays '
                       'que n’importe quel ministère. Cette culture fait rêver mais irrite : à l’ouverture d’Euro Disney, Ariane '
                       'Mnouchkine parle d’un « <strong>Tchernobyl culturel</strong> ». L’Europe se défend au nom de '
                       'l’<strong>exception culturelle</strong>.'),
             'legende': ('Marne-la-Vallée, 10 novembre 1992 : des visiteurs en ciré jaune entrent à Frontierland, à Euro Disney, '
                         'sept mois après son ouverture.'),
             'credit': 'Photo : Yolanl, CC BY 4.0, via Wikimedia Commons'},
            {'annee': '1956', 'repere': 'Mars · Dizzy Gillespie en tournée officielle',
             'titre': 'Pendant la guerre froide, l’État fait de la culture une arme contre le communisme.',
             'texte': ('Washington finance radios, bibliothèques et expositions, et envoie ses jazzmen jouer de l’Iran à '
                       'l’Union soviétique : ces <strong>ambassadeurs du jazz</strong> incarnent la liberté face à Moscou. '
                       'Paradoxe : des musiciens noirs représentent un pays encore <strong>ségrégué</strong>, et Louis Armstrong '
                       'renonce en 1957 à une tournée en URSS après <strong>Little Rock</strong>.'),
             'legende': ('Amsterdam, 12 octobre 1949 : Louis Armstrong joue de la trompette à son arrivée à l’aéroport de '
                         'Schiphol.'),
             'credit': 'Photo : Joop van Bilsen / Anefo, Archives nationales des Pays-Bas, CC0, via Wikimedia Commons'},
            {'annee': '1946', 'repere': '1er août · La loi Fulbright',
             'titre': 'Les universités et les échanges attachent à l’Amérique une partie des élites du monde.',
             'texte': ('La loi du sénateur Fulbright finance des <strong>bourses d’échange</strong> avec le monde entier : plus '
                       'de <strong>400 000 personnes</strong> en ont profité. Les étudiants étrangers devenus ministres, patrons '
                       'ou chercheurs gardent un lien avec l’Amérique : une influence de <strong>long terme</strong>, qui se '
                       'construit sur une génération.'),
             'legende': ('Washington, 1960 : portrait du sénateur de l’Arkansas J. William Fulbright, qui a donné son nom au '
                         'programme d’échanges.'),
             'credit': 'Photo : Bachrach, domaine public, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '7 févr. · L’enseigne de l’USAID masquée',
             'titre': 'Le soft power s’use vite quand l’Amérique se replie sur elle-même.',
             'texte': ('En 2025, le gouvernement démantèle l’agence d’<strong>aide au développement</strong>, réduit au silence '
                       'la Voix de l’Amérique et intervient dans le choix des boursiers. L’<strong>image</strong> du pays '
                       's’effondre : au printemps 2026, la Chine est vue plus favorablement que les États-Unis dans la '
                       '<strong>plupart</strong> des pays sondés.'),
             'legende': ('Washington, 7 février 2025 : une enseigne de l’Agence des États-Unis pour le développement '
                         'international (USAID) est recouverte de ruban adhésif, à l’entrée de ses bureaux.'),
             'credit': 'Photo : G. Edward Johnson, CC BY 4.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Classement mondial du soft power (note sur 100)', 'grand': '1er',
             'barres': [('États-Unis, 2025', '79,5', 79.5, 'e'), ('États-Unis, 2026', '74,9', 74.9, 'r'),
                        ('Chine, 2026', '73,5', 73.5, 'e')],
             'texte': ('Toujours <strong>premiers</strong>, les États-Unis subissent la plus forte <strong>baisse</strong> du '
                       'classement ; la Chine n’est plus qu’à 1,4 point.')},
            {'etiquette': 'Français qui ont une bonne opinion des États-Unis (en %)', 'grand': '27 %',
             'barres': [('2002', '63', 63, 'e'), ('Mars 2003', '31', 31, 'e'), ('2009', '74', 74, 'e'), ('2021', '65', 65, 'e'),
                        ('2026', '27', 27, 'r')],
             'texte': ('L’image suit les <strong>actes</strong> : guerre d’Irak, élection d’Obama, retour de Trump. Elle n’a '
                       '<strong>jamais</strong> été aussi basse.')},
            {'etiquette': 'Part des entrées dans les cinémas en France en 2025 (en %)', 'grand': '36 %',
             'barres': [('Films français', '37,7', 37.7, 'e'), ('Films américains', '35,8', 35.8, 'r'),
                        ('Autres films', '26,5', 26.5, 'e')],
             'texte': ('Malgré une politique de <strong>soutien</strong> au cinéma national, Hollywood fait <strong>plus d’une '
                       'entrée sur trois</strong>.')},
            {'etiquette': 'Programmes de l’USAID après la revue de 2025 (en %)', 'grand': '83 %',
             'barres': [('Supprimés', '83', 83, 'r'), ('Maintenus', '17', 17, 'e')],
             'texte': ('Plus de <strong>huit programmes sur dix</strong> disparaissent ; les autres passent sous la tutelle du '
                       '<strong>département d’État</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : les outils de l’influence se renforcent ou s’affaiblissent',
        'sens': {'v': '▲ L’influence se renforce', 'r': '▼ L’influence s’affaiblit'},
        'dates': [
            {'date': '10 nov. 2026', 'sens': 'v', 'titre': 'La justice protège la Voix de l’Amérique',
             'texte': ('Une cour d’appel juge <strong>illégal</strong> le licenciement du directeur de la radio publique '
                       'internationale.')},
            {'date': '11 juin 2025', 'sens': 'r', 'titre': 'Le conseil Fulbright démissionne',
             'texte': ('Onze de ses douze membres dénoncent l’<strong>ingérence</strong> du gouvernement dans le choix des '
                       'boursiers.')},
            {'date': '1er oct. 1999', 'sens': 'r', 'titre': 'L’agence d’information disparaît',
             'texte': ('La guerre froide finie, l’USIA est <strong>absorbée</strong> par le département d’État.')},
            {'date': '3 nov. 1961', 'sens': 'v', 'titre': 'Kennedy crée l’USAID',
             'texte': ('L’aide au <strong>développement</strong> devient un outil de la rivalité avec Moscou.')},
            {'date': '1er août 1953', 'sens': 'v', 'titre': 'Eisenhower crée l’USIA',
             'texte': ('Une agence fédérale est chargée de <strong>raconter</strong> l’Amérique au reste du monde.')},
        ],
        'article_resume': ('Le 19 novembre 2026, <strong>Grand Theft Auto VI</strong> rapporte environ 3,79 milliards de '
                           'dollars en un jour, un record pour le divertissement selon son éditeur.'),
        'sources': [
            {'date': '10 nov. 2026',
             'texte': ('Une cour d’appel juge <strong>illégal</strong> le renvoi du directeur de la Voix de l’Amérique, '
                       'licencié en <strong>août 2025</strong>.')},
            {'date': '29 sept. 2026',
             'texte': ('Le démantèlement de l’USAID et de la Voix de l’Amérique cause des dégâts qui pourraient durer des '
                       '<strong>décennies</strong>.')},
            {'date': '27 juil. 2026',
             'texte': ('Pour la première fois, la Chine est vue plus favorablement que les États-Unis dans la '
                       '<strong>plupart</strong> des 36 pays sondés.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 47 · 5-minute read',
        'maj': '11 December 2026',
        'titre_h1': 'Soft<br>power',
        'h1_taille': 68,
        'intro': ('Power is not measured only in <strong>soldiers</strong> and dollars. Much of America’s influence comes from '
                  'what the rest of the world watches, listens to and wants: films, music, brands, universities, values. This '
                  '<strong>appeal</strong> opens doors that force cannot break down; but it depends on the image the country '
                  'gives of itself, and it is lost faster than it is <strong>won</strong>.'),
        'citation': ('“It is the ability to get what you want through attraction rather than coercion or '
                     '<span style="white-space:nowrap">payments.”</span>'),
        'citation_src': 'Joseph Nye, Soft Power: The Means to Success in World Politics, 2004',
        'heros_alt': ('Times Square at night in New York: a crowd on the square, surrounded by buildings covered in bright '
                      'advertising screens'),
        'heros_legende': ('New York, 26 July 2019: Times Square and its giant advertising screens on a summer night.'),
        'heros_credit': 'Photo: Nkon21, CC BY-SA 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1990', 'repere': 'Joseph Nye coins the term',
             'titre': 'Power is not just force: a country can also attract.',
             'texte': ('Political scientist Joseph Nye coined the phrase <strong>soft power</strong> in 1990: getting what you '
                       'want from others because they <strong>admire</strong> your culture, your values and your policies. It '
                       'is not the opposite of force: knowing how to combine the two is “<strong>smart power</strong>”.'),
             'legende': ('London, 10 May 2011: political scientist Joseph Nye at a conference at Chatham House.'),
             'credit': 'Photo: Chatham House, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '1992', 'repere': '12 April · Euro Disney opens near Paris',
             'titre': 'Mass culture exports a way of life, without the state getting involved.',
             'texte': ('Films, series, music, video games, brands: the <strong>market</strong> does more for the country’s image '
                       'than any ministry. This culture makes people dream but also irritates them: when Euro Disney opened, '
                       'Ariane Mnouchkine spoke of a “<strong>cultural Chernobyl</strong>”. Europe defends itself in the name of '
                       'the <strong>cultural exception</strong>.'),
             'legende': ('Marne-la-Vallée, 10 November 1992: visitors in yellow raincoats walk into Frontierland, at Euro '
                         'Disney, seven months after it opened.'),
             'credit': 'Photo: Yolanl, CC BY 4.0, via Wikimedia Commons'},
            {'annee': '1956', 'repere': 'March · Dizzy Gillespie on an official tour',
             'titre': 'During the Cold War, the state turned culture into a weapon against communism.',
             'texte': ('Washington funded radio stations, libraries and exhibitions, and sent its jazz musicians to play from '
                       'Iran to the Soviet Union: these <strong>jazz ambassadors</strong> embodied freedom against Moscow. The '
                       'paradox: Black musicians represented a country that was still <strong>segregated</strong>, and Louis '
                       'Armstrong called off a tour of the USSR in 1957 after <strong>Little Rock</strong>.'),
             'legende': ('Amsterdam, 12 October 1949: Louis Armstrong plays the trumpet on his arrival at Schiphol airport.'),
             'credit': 'Photo: Joop van Bilsen / Anefo, National Archives of the Netherlands, CC0, via Wikimedia Commons'},
            {'annee': '1946', 'repere': '1 August · The Fulbright Act',
             'titre': 'Universities and exchanges bind part of the world’s elites to America.',
             'texte': ('Senator Fulbright’s law funds <strong>exchange scholarships</strong> with the whole world: more than '
                       '<strong>400,000 people</strong> have benefited. Foreign students who become ministers, business leaders '
                       'or researchers keep a link with America: a <strong>long-term</strong> influence, built over a '
                       'generation.'),
             'legende': ('Washington, 1960: portrait of Arkansas Senator J. William Fulbright, who gave his name to the '
                         'exchange program.'),
             'credit': 'Photo: Bachrach, public domain, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '7 Feb · The USAID sign covered up',
             'titre': 'Soft power wears out fast when America turns inward.',
             'texte': ('In 2025, the government dismantled its <strong>development aid</strong> agency, silenced the Voice of '
                       'America and interfered in the choice of scholars. The country’s <strong>image</strong> collapsed: in '
                       'spring 2026, China was viewed more favorably than the United States in <strong>most</strong> of the '
                       'countries surveyed.'),
             'legende': ('Washington, 7 February 2025: a sign of the U.S. Agency for International Development (USAID) is '
                         'covered with tape at the entrance to its offices.'),
             'credit': 'Photo: G. Edward Johnson, CC BY 4.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Global soft power ranking (score out of 100)', 'grand': '1st',
             'barres': [('United States, 2025', '79.5', 79.5, 'e'), ('United States, 2026', '74.9', 74.9, 'r'),
                        ('China, 2026', '73.5', 73.5, 'e')],
             'texte': ('Still <strong>first</strong>, the United States suffers the steepest <strong>fall</strong> in the '
                       'ranking; China is now only 1.4 points behind.')},
            {'etiquette': 'French people with a favorable view of the U.S. (%)', 'grand': '27%',
             'barres': [('2002', '63', 63, 'e'), ('March 2003', '31', 31, 'e'), ('2009', '74', 74, 'e'), ('2021', '65', 65, 'e'),
                        ('2026', '27', 27, 'r')],
             'texte': ('The image follows <strong>actions</strong>: the Iraq war, Obama’s election, Trump’s return. It has '
                       '<strong>never</strong> been so low.')},
            {'etiquette': 'Share of cinema admissions in France in 2025 (%)', 'grand': '36%',
             'barres': [('French films', '37.7', 37.7, 'e'), ('American films', '35.8', 35.8, 'r'),
                        ('Other films', '26.5', 26.5, 'e')],
             'texte': ('Despite a policy of <strong>support</strong> for national cinema, Hollywood makes up <strong>more than '
                       'one ticket in three</strong>.')},
            {'etiquette': 'USAID programs after the 2025 review (%)', 'grand': '83%',
             'barres': [('Cut', '83', 83, 'r'), ('Kept', '17', 17, 'e')],
             'texte': ('More than <strong>eight programs in ten</strong> disappear; the rest move under the '
                       '<strong>State Department</strong>.')},
        ],
        'dates_s': 'most recent first: the tools of influence grow stronger or weaker',
        'sens': {'v': '▲ Influence grows', 'r': '▼ Influence weakens'},
        'dates': [
            {'date': '10 Nov 2026', 'sens': 'v', 'titre': 'The courts protect the Voice of America',
             'texte': ('An appeals court rules the firing of the director of the international public broadcaster '
                       '<strong>illegal</strong>.')},
            {'date': '11 June 2025', 'sens': 'r', 'titre': 'The Fulbright board resigns',
             'texte': ('Eleven of its twelve members denounce government <strong>interference</strong> in the choice of '
                       'scholars.')},
            {'date': '1 Oct 1999', 'sens': 'r', 'titre': 'The information agency disappears',
             'texte': ('With the Cold War over, the USIA is <strong>absorbed</strong> into the State Department.')},
            {'date': '3 Nov 1961', 'sens': 'v', 'titre': 'Kennedy creates USAID',
             'texte': ('<strong>Development</strong> aid becomes a tool of the rivalry with Moscow.')},
            {'date': '1 Aug 1953', 'sens': 'v', 'titre': 'Eisenhower creates the USIA',
             'texte': ('A federal agency is given the job of <strong>telling</strong> America’s story to the rest of the '
                       'world.')},
        ],
        'article_resume': ('On 19 November 2026, <strong>Grand Theft Auto VI</strong> took about $3.79 billion in a single day: '
                           'a record for entertainment, according to its publisher.'),
        'sources': [
            {'date': '10 Nov 2026',
             'texte': ('An appeals court rules the dismissal of the Voice of America’s director <strong>illegal</strong>; '
                       'he was fired in <strong>August 2025</strong>.')},
            {'date': '29 Sept 2026',
             'texte': ('Dismantling USAID and the Voice of America is causing damage that could last for '
                       '<strong>decades</strong>.')},
            {'date': '27 July 2026',
             'texte': ('For the first time, China is viewed more favorably than the United States in <strong>most</strong> '
                       'of the 36 countries surveyed.')},
        ],
    },
}
