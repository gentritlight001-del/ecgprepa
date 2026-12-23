"""Fiche express États-Unis n° 45 : la politique étrangère (décembre 2026).

Faite à la demande du propriétaire (« 45 »), le 11 décembre 2026, et mise en ligne directement comme les fiches 03 à 44.
Première fiche du thème « Le monde ».
Périmètre : les grandes orientations de la politique étrangère (repli ou engagement, garantie de l'OTAN, gendarme du monde après la
guerre froide, Amérique latine, « America First » et l'Ukraine), le Moyen-Orient en quelques dates. Ne reprend pas la guerre froide
(fiche 05 : doctrine Truman, Cuba, Vietnam, chute du Mur), le 11 septembre, l'Afghanistan et l'Irak (fiche 06), les pouvoirs de
guerre du président (fiche 09 : Corée, loi de 1973), la résolution du Tonkin et le traité de Versailles (fiche 10), les droits de
douane (fiche 36), la guerre en Iran (fiche d'actualité « La guerre en Iran »), la Chine (fiche 46) ni le soft power (fiche 47).

Faits vérifiés le 11 décembre 2026 (recherche web, pages lues) :
- George Washington, Message d'adieu, 19 septembre 1796 (Avalon Project, Yale) : « It is our true policy to steer clear of permanent
  alliances with any portion of the foreign world ».
- SIPRI, avril 2026 : dépenses militaires 2025, États-Unis 954 milliards de dollars (33 % du total mondial, - 7,5 %, aucune nouvelle
  aide militaire à l'Ukraine votée dans l'année), Chine 336, Russie 190 ; monde 2 887.
- Anadolu (estimations de l'OTAN, 7 juillet 2026) : dépenses de défense des 32 alliés en 2026, plus de 1 800 milliards ; États-Unis
  1 030 milliards (environ 57 %), Allemagne 147, Royaume-Uni 110, France 80 ; objectif de La Haye (2025) : 5 % du PIB d'ici 2035.
- Chicago Council, enquête de juillet 2026 (rapport du 1er octobre 2026 et tableau des réponses) : 58 % pour un rôle actif dans le
  monde (67 % en 1974, 71 % en 2002, 56 % en 2024) ; 65 % pour un leadership partagé, 25 % dominant (45 % des républicains), 10 % aucun ;
  la plupart des Américains jugent que la politique étrangère de Trump nuit à l'image du pays.
- Kiel Institute (août 2026) : l'Europe premier donateur d'aide militaire à l'Ukraine, et elle achète des armes américaines
  (au moins 3 milliards d'euros de janvier à juin 2026).
- AP (PBS), 3 janvier 2026 : capture de Nicolás Maduro et de sa femme à Caracas par les forces américaines ; article du site
  (octobre 2026) : procès à New York.
- Stars and Stripes, 2 décembre 2026 : à la réunion de l'OTAN à Bruxelles, Marco Rubio avertit que la guerre en Ukraine risque de
  s'étendre ; RFE/RL, 1er décembre 2026 : incertitude sur la présence militaire américaine en Europe.
- Al Jazeera, 27 novembre 2026 : Trump dit avoir pressé Poutine, en Chine, de cesser toute agression militaire en Europe.
De mémoire (non revérifié en ligne) : lois de neutralité des années 1930 et comité « America First » (1940) ; Pearl Harbor le
7 décembre 1941 ; traité de l'Atlantique Nord signé le 4 avril 1949, entré en vigueur le 24 août 1949 ; article 5 ; Tempête du désert
lancée le 17 janvier 1991 avec une coalition d'une trentaine de pays ; interventions en Bosnie (1995) et au Kosovo (1999) ; coups
d'État au Guatemala (1954) et au Chili (1973) soutenus par Washington ; doctrine Monroe du 2 décembre 1823 ; États-Unis premier
donateur d'aide militaire à l'Ukraine sous Biden ; altercation du Bureau ovale le 28 février 2025 ; accords de Camp David du
17 septembre 1978 ; accords d'Abraham du 15 septembre 2020 ; sommet de Charm el-Cheikh le 13 octobre 2025 ; sortie de l'OMS effective
le 22 janvier 2026.
Photos (Wikimedia Commons) : soldats du 2e régiment de cavalerie à Bemowo Piskie (Pologne), 5 mai 2020 (Sgt. Timothy Hamlin, US Army,
domaine public) ; explosion de l'USS Shaw à Pearl Harbor, 7 décembre 1941 (US Navy, State Archives of North Carolina, « no known
copyright restrictions » ; date de la photo déduite du sujet) ; Truman signe le document qui fait entrer en vigueur le traité de
l'Atlantique Nord, 24 août 1949 (Abbie Rowe, Archives nationales, domaine public) ; chasseurs F-16, F-15C et F-15E au-dessus des puits
incendiés du Koweït, 1991 (US Air Force, domaine public) ; caricature « The Big Stick in the Caribbean Sea » de William Allen Rogers,
1904 (domaine public ; on ne sait pas si la couleur est d'origine) ; Trump, Vance et Zelensky dans le Bureau ovale, 28 février 2025
(Maison-Blanche, image tirée d'une vidéo, domaine public). La photo de Maduro capturé, sous les yeux bandés, a été écartée.
"""
REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py politique "
              "(module outils/civi-express/cours/politique.py). Ne pas la regénérer avec fiche.py : cela effacerait le cours.")


FICHE = {
    'slug': 'la-politique-etrangere',
    'surligne': 'rgba(90,160,230,.22)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Politique étrangère',
             'titre_fr': 'La politique étrangère · Civilisation anglophone',
             'titre_en': 'Foreign policy · Civilisation anglophone',
             'description': ('Fiche express sur la politique étrangère des États-Unis : le repli ou l’engagement, l’OTAN, le '
                             'gendarme du monde, l’Amérique latine, « America First » et l’Ukraine. En anglais, avec une version '
                             'française.')},
    'heros': {'img': 'heros', 'cadre': '50% 30%'},
    'idees': [
        {'img': 'pearl', 'cadre': '50% 50%'},
        {'img': 'otan', 'cadre': '50% 40%'},
        {'img': 'golfe', 'cadre': '50% 50%'},
        {'img': 'caraibes', 'cadre': '50% 40%'},
        {'img': 'zelensky', 'cadre': '50% 40%'},
    ],
    'images': {
        'heros': 'images/monde-heros.webp',
        'pearl': 'images/monde-pearl.webp',
        'otan': 'images/monde-otan.webp',
        'golfe': 'images/monde-golfe.webp',
        'caraibes': 'images/monde-caraibes.webp',
        'zelensky': 'images/monde-zelensky.webp',
        'article': '../../../../actualites/es/images/venezuela-hegseth-caracas-cooperacion-militar-2026.webp',
    },
    'mots': [
        ('isolationism', 'l’isolationnisme'),
        ('interventionism', 'l’interventionnisme'),
        ('an alliance', 'une alliance'),
        ('collective defense', 'la défense collective'),
        ('burden sharing', 'le partage du fardeau'),
        ('the world’s policeman', 'le gendarme du monde'),
        ('a sphere of influence', 'une zone d’influence'),
        ('military aid', 'l’aide militaire'),
        ('a peace deal', 'un accord de paix'),
        ('a security guarantee', 'une garantie de sécurité'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/es/articles/venezuela-hegseth-caracas-cooperacion-militar-2026.html',
        'img': 'article',
        'alt': 'Pete Hegseth, en costume sombre, face à Delcy Rodríguez, en veste blanche, dans un salon du palais présidentiel',
        'meta': 'Venezuela · novembre 2026',
        'titre': 'Venezuela : Hegseth signe à Caracas un accord militaire et relance la coopération rompue en 2005',
    },
    'sources': [
        {'org': 'Stars and Stripes', 'fond': '#e6f2ec', 'coul': '#1f6b4a',
         'liens': [('https://www.stripes.com/theaters/europe/2026-12-02/rubio-ukraine-nato-security-23639740.html',
                    'Stars and Stripes: Rubio warns the war could spread')]},
        {'org': 'Al Jazeera', 'fond': '#e8eef8', 'coul': '#1f4e96',
         'liens': [('https://www.aljazeera.com/news/2026/11/27/zelenskyy-warns-of-major-russian-attack-as-trump-urges-putin-to-pull-back',
                    'Al Jazeera: Trump urges Putin to pull back')]},
        {'org': 'Chicago Council', 'fond': '#fbeee4', 'coul': '#a3520f',
         'liens': [('https://globalaffairs.org/research/public-opinion-survey/americans-foreign-policy-and-2026-midterms',
                    'Chicago Council: foreign policy and the midterms')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 45 · à lire en 5 minutes',
        'maj': '11 décembre 2026',
        'titre_h1': 'La politique<br>étrangère',
        'h1_taille': 68,
        'intro': ('Depuis 1945, les États-Unis sont la première <strong>puissance militaire</strong> du monde, avec des bases '
                  'sur presque tous les continents et des alliés de l’Europe au Japon. Leur politique étrangère hésite pourtant '
                  'entre deux tentations : défendre un <strong>ordre mondial</strong> dont ils profitent, ou se replier sur leurs '
                  'propres intérêts. Chaque grande crise, en Europe, au Moyen-Orient ou en Amérique latine, pose la même '
                  'question : jusqu’où l’Amérique doit-elle <strong>s’engager</strong> ?'),
        'citation': ('« Notre vraie politique est de nous tenir à l’écart de toute alliance permanente avec quelque partie que ce '
                     'soit du monde <span style="white-space:nowrap">étranger. »</span>'),
        'citation_src': 'George Washington, Message d’adieu, Philadelphie, 19 septembre 1796 (traduit)',
        'heros_alt': 'Deux soldats américains casqués, en treillis, armes à la main, accroupis dans une forêt',
        'heros_legende': ('Bemowo Piskie (Pologne), 5 mai 2020 : des soldats américains du 2e régiment de cavalerie à l’exercice, '
                          'au sein du bataillon de l’OTAN déployé en Pologne.'),
        'heros_credit': 'Photo : Sgt. Timothy Hamlin, armée de terre des États-Unis, domaine public, via Wikimedia Commons',
        'idees': [
            {'annee': '1941', 'repere': '7 déc. · L’attaque de Pearl Harbor',
             'titre': 'L’Amérique hésite toujours entre le repli et l’engagement.',
             'texte': ('Dans les années 1930, le Congrès vote des lois de <strong>neutralité</strong> et le comité « America '
                       'First » combat toute entrée en guerre. L’attaque japonaise sur Pearl Harbor fait basculer le pays, qui ne '
                       'quittera plus la <strong>scène mondiale</strong>. Le slogan « America First » revient pourtant avec '
                       '<strong>Donald Trump</strong>.'),
             'legende': ('Pearl Harbor (Hawaï), 7 décembre 1941 : le destroyer USS Shaw explose pendant l’attaque '
                         'japonaise.'),
             'credit': 'Photo : marine des États-Unis, State Archives of North Carolina, sans restriction de droits connue, via Wikimedia Commons'},
            {'annee': '1949', 'repere': '4 avril · Le traité de l’Atlantique Nord',
             'titre': 'Depuis 1949, la sécurité de l’Europe repose sur la garantie américaine.',
             'texte': ('Avec l’<strong>OTAN</strong>, les États-Unis promettent pour la première fois de défendre des alliés '
                       'hors de leur continent : une attaque contre l’un est une attaque contre <strong>tous</strong>. Washington '
                       'juge pourtant que l’Europe profite de sa protection. En 2025, Donald Trump obtient que les alliés '
                       'promettent de consacrer <strong>5 %</strong> de leur richesse à la défense d’ici 2035.'),
             'legende': ('Washington, 24 août 1949 : dans le Bureau ovale, Harry Truman signe le document qui fait entrer en '
                         'vigueur le traité de l’Atlantique Nord.'),
             'credit': 'Photo : Abbie Rowe, Archives nationales des États-Unis, domaine public, via Wikimedia Commons'},
            {'annee': '1991', 'repere': '17 janv. · L’opération Tempête du désert',
             'titre': 'Après la guerre froide, l’Amérique se veut le gendarme du monde.',
             'texte': ('Seule grande puissance restante, elle prend la tête d’une <strong>coalition</strong> d’une trentaine de '
                       'pays pour chasser l’armée irakienne du Koweït. Elle intervient ensuite en <strong>Bosnie</strong> puis au '
                       'Kosovo, au nom des droits humains. Mais les guerres longues qui suivent <strong>lassent</strong> '
                       'l’opinion : le gendarme fatigue.'),
             'legende': ('Koweït, 1991 : des chasseurs américains F-16, F-15C et F-15E survolent des puits de pétrole incendiés '
                         'par l’armée irakienne en retraite.'),
             'credit': 'Photo : armée de l’air des États-Unis, domaine public, via Wikimedia Commons'},
            {'annee': '2026', 'repere': '3 janv. · Nicolás Maduro capturé',
             'titre': 'L’Amérique latine reste l’arrière-cour de Washington.',
             'texte': ('Depuis la doctrine <strong>Monroe</strong>, les États-Unis refusent toute puissance rivale sur leur '
                       'continent. Pendant la guerre froide, ils soutiennent des <strong>coups d’État</strong>, au Guatemala en '
                       '1954 ou au Chili en 1973. En janvier 2026, des commandos américains capturent à Caracas le président '
                       'vénézuélien Nicolás Maduro pour le <strong>juger</strong> à New York.'),
             'legende': ('Caricature de William Allen Rogers, 1904 : Theodore Roosevelt, son « gros bâton » sur l’épaule, arpente '
                         'la mer des Caraïbes, suivi de navires de guerre.'),
             'credit': 'Dessin : William Allen Rogers, domaine public, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '28 févr. · Zelensky dans le Bureau ovale',
             'titre': 'Avec « America First », Washington n’est plus un protecteur mais un négociateur.',
             'texte': ('Sous Joe Biden, les États-Unis étaient le premier soutien militaire de l’<strong>Ukraine</strong>. Donald '
                       'Trump rudoie Volodymyr Zelensky devant les caméras, ne fait plus voter d’aide et pousse Kiev à '
                       '<strong>négocier</strong> avec Moscou. Les Européens prennent le relais et <strong>achètent</strong> des '
                       'armes américaines pour l’Ukraine.'),
             'legende': ('Washington, 28 février 2025 : dans le Bureau ovale, Donald Trump et J. D. Vance face à Volodymyr '
                         'Zelensky, lors d’un échange tendu filmé en direct.'),
             'credit': 'Photo : Maison-Blanche, domaine public, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Dépenses militaires en 2025 (en milliards de dollars)', 'grand': '954 Md $',
             'barres': [('États-Unis', '954', 954, 'r'), ('Chine', '336', 336, 'e'), ('Russie', '190', 190, 'e')],
             'texte': ('À eux seuls, les États-Unis font <strong>un tiers</strong> des dépenses militaires du '
                       '<strong>monde</strong>.')},
            {'etiquette': 'Dépenses de défense prévues dans l’OTAN en 2026 (en milliards de dollars)', 'grand': '57 %',
             'barres': [('États-Unis', '1 030', 1030, 'r'), ('Allemagne', '147', 147, 'e'), ('Royaume-Uni', '110', 110, 'e'),
                        ('France', '80', 80, 'e')],
             'texte': ('Les États-Unis paient encore plus de <strong>la moitié</strong> de la défense de l’Alliance, même si les '
                       'Européens <strong>dépensent</strong> davantage.')},
            {'etiquette': 'Américains favorables à un rôle actif de leur pays dans le monde (en %)', 'grand': '58 %',
             'barres': [('1974', '67', 67, 'e'), ('2002', '71', 71, 'e'), ('2024', '56', 56, 'e'), ('2026', '58', 58, 'r')],
             'texte': ('Une <strong>majorité</strong> veut encore que le pays s’engage, mais bien moins qu’après le '
                       '<strong>11 septembre</strong>.')},
            {'etiquette': 'Rôle que les Américains souhaitent pour leur pays en 2026 (en %)', 'grand': '65 %',
             'barres': [('Un leader parmi d’autres', '65', 65, 'r'), ('Le leader dominant', '25', 25, 'e'),
                        ('Aucun rôle de leader', '10', 10, 'e')],
             'texte': ('Les Américains veulent <strong>partager</strong> le leadership ; les <strong>républicains</strong> sont '
                       'les plus nombreux à vouloir dominer (45 %).')},
        ],
        'dates_s': 'la plus récente en premier : quand Washington s’engage, et quand il se retire',
        'sens': {'v': '▲ Washington s’engage', 'r': '▼ Washington se retire'},
        'dates': [
            {'date': '22 janv. 2026', 'sens': 'r', 'titre': 'Les États-Unis quittent l’OMS',
             'texte': ('Un an après le décret de Donald Trump, le pays sort de l’<strong>Organisation mondiale de la '
                       'santé</strong>.')},
            {'date': '13 oct. 2025', 'sens': 'v', 'titre': 'Le sommet de Charm el-Cheikh',
             'texte': ('Donald Trump fait signer un plan qui impose un <strong>cessez-le-feu</strong> à Gaza et la libération '
                       'des otages.')},
            {'date': '15 sept. 2020', 'sens': 'v', 'titre': 'Les accords d’Abraham',
             'texte': ('À la Maison-Blanche, Israël normalise ses relations avec les <strong>Émirats arabes unis</strong> et '
                       'Bahreïn.')},
            {'date': '17 sept. 1978', 'sens': 'v', 'titre': 'Les accords de Camp David',
             'texte': ('Jimmy Carter réunit l’Égypte et Israël, qui signent la <strong>paix</strong> l’année suivante.')},
            {'date': '2 déc. 1823', 'sens': 'v', 'titre': 'La doctrine Monroe',
             'texte': ('Le président James Monroe déclare le continent fermé à toute nouvelle <strong>colonisation</strong> '
                       'européenne.')},
        ],
        'article_resume': ('Le 18 novembre 2026, dix mois après la capture de Maduro, Pete Hegseth signe à Caracas un '
                           '<strong>accord militaire</strong> avec la présidente par intérim Delcy Rodríguez.'),
        'sources': [
            {'date': '2 déc. 2026',
             'texte': ('Devant l’OTAN, Marco Rubio avertit que la guerre en Ukraine risque de <strong>s’étendre</strong> à '
                       'd’autres <strong>pays</strong>.')},
            {'date': '27 nov. 2026',
             'texte': ('Donald Trump dit avoir pressé Vladimir Poutine de cesser toute <strong>agression</strong> militaire en '
                       '<strong>Europe</strong>.')},
            {'date': '1er oct. 2026',
             'texte': ('<strong>58 %</strong> des Américains veulent un rôle actif dans le monde, mais la plupart jugent que la '
                       'politique de Trump nuit à l’<strong>image</strong> du pays.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 45 · 5-minute read',
        'maj': '11 December 2026',
        'titre_h1': 'Foreign<br>policy',
        'h1_taille': 68,
        'intro': ('Since 1945, the United States has been the world’s leading <strong>military power</strong>, with bases on '
                  'almost every continent and allies from Europe to Japan. Yet its foreign policy wavers between two '
                  'temptations: defending a <strong>world order</strong> it benefits from, or retreating into its own interests. '
                  'Every major crisis, in Europe, the Middle East or Latin America, raises the same question: how far should '
                  'America <strong>get involved</strong>?'),
        'citation': ('“It is our true policy to steer clear of permanent alliances with any portion of the foreign '
                     '<span style="white-space:nowrap">world.”</span>'),
        'citation_src': 'George Washington, Farewell Address, Philadelphia, 19 September 1796',
        'heros_alt': 'Two American soldiers in helmets and camouflage, weapons in hand, crouching in a forest',
        'heros_legende': ('Bemowo Piskie, Poland, 5 May 2020: American soldiers of the 2nd Cavalry Regiment on exercise, as part '
                          'of the NATO battle group deployed in Poland.'),
        'heros_credit': 'Photo: Sgt. Timothy Hamlin, US Army, public domain, via Wikimedia Commons',
        'idees': [
            {'annee': '1941', 'repere': '7 Dec · The attack on Pearl Harbor',
             'titre': 'America always hesitates between retreat and engagement.',
             'texte': ('In the 1930s, Congress passes <strong>neutrality</strong> laws and the America First Committee fights '
                       'any entry into the war. The Japanese attack on Pearl Harbor tips the country over, and it never leaves '
                       'the <strong>world stage</strong> again. Yet the “America First” slogan returns with <strong>Donald '
                       'Trump</strong>.'),
             'legende': ('Pearl Harbor, Hawaii, 7 December 1941: the destroyer USS Shaw explodes during the Japanese '
                         'attack.'),
             'credit': 'Photo: US Navy, State Archives of North Carolina, no known copyright restrictions, via Wikimedia Commons'},
            {'annee': '1949', 'repere': '4 April · The North Atlantic Treaty',
             'titre': 'Since 1949, Europe’s security has rested on an American guarantee.',
             'texte': ('With <strong>NATO</strong>, the United States promises for the first time to defend allies beyond its '
                       'own continent: an attack on one is an attack on <strong>all</strong>. Yet Washington feels that Europe '
                       'is free-riding on its protection. In 2025, Donald Trump gets the allies to pledge <strong>5%</strong> of '
                       'their GDP to defense by 2035.'),
             'legende': ('Washington, 24 August 1949: in the Oval Office, Harry Truman signs the document that brings the North '
                         'Atlantic Treaty into force.'),
             'credit': 'Photo: Abbie Rowe, US National Archives, public domain, via Wikimedia Commons'},
            {'annee': '1991', 'repere': '17 Jan · Operation Desert Storm',
             'titre': 'After the Cold War, America wants to be the world’s policeman.',
             'texte': ('As the only great power left, it leads a <strong>coalition</strong> of some thirty countries to drive the '
                       'Iraqi army out of Kuwait. It then intervenes in <strong>Bosnia</strong> and Kosovo, in the name of human '
                       'rights. But the long wars that follow <strong>wear out</strong> public opinion: the policeman grows '
                       'tired.'),
             'legende': ('Kuwait, 1991: American F-16, F-15C and F-15E fighters fly over oil wells set on fire by the retreating '
                         'Iraqi army.'),
             'credit': 'Photo: US Air Force, public domain, via Wikimedia Commons'},
            {'annee': '2026', 'repere': '3 Jan · Nicolás Maduro captured',
             'titre': 'Latin America remains Washington’s backyard.',
             'texte': ('Since the <strong>Monroe</strong> Doctrine, the United States has refused any rival power on its '
                       'continent. During the Cold War, it backs <strong>coups</strong>, in Guatemala in 1954 or Chile in 1973. In '
                       'January 2026, American commandos capture Venezuelan president Nicolás Maduro in Caracas to put him '
                       '<strong>on trial</strong> in New York.'),
             'legende': ('Cartoon by William Allen Rogers, 1904: Theodore Roosevelt, his “big stick” on his shoulder, strides '
                         'across the Caribbean Sea, followed by warships.'),
             'credit': 'Drawing: William Allen Rogers, public domain, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '28 Feb · Zelensky in the Oval Office',
             'titre': 'With “America First”, Washington is no longer a protector but a deal-maker.',
             'texte': ('Under Joe Biden, the United States was <strong>Ukraine</strong>’s biggest military backer. Donald Trump '
                       'berates Volodymyr Zelensky in front of the cameras, passes no new aid and pushes Kyiv to '
                       '<strong>negotiate</strong> with Moscow. The Europeans take over and <strong>buy</strong> American weapons '
                       'for Ukraine.'),
             'legende': ('Washington, 28 February 2025: in the Oval Office, Donald Trump and J. D. Vance face Volodymyr '
                         'Zelensky during a tense exchange broadcast live.'),
             'credit': 'Photo: The White House, public domain, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Military spending in 2025 (billion dollars)', 'grand': '$954bn',
             'barres': [('United States', '954', 954, 'r'), ('China', '336', 336, 'e'), ('Russia', '190', 190, 'e')],
             'texte': ('On its own, the United States accounts for <strong>a third</strong> of the <strong>world</strong>’s '
                       'military spending.')},
            {'etiquette': 'Planned NATO defense spending in 2026 (billion dollars)', 'grand': '57%',
             'barres': [('United States', '1,030', 1030, 'r'), ('Germany', '147', 147, 'e'), ('United Kingdom', '110', 110, 'e'),
                        ('France', '80', 80, 'e')],
             'texte': ('The United States still pays <strong>more than half</strong> of the Alliance’s defense, even as Europeans '
                       '<strong>spend</strong> more.')},
            {'etiquette': 'Americans who want their country to play an active part in the world (%)', 'grand': '58%',
             'barres': [('1974', '67', 67, 'e'), ('2002', '71', 71, 'e'), ('2024', '56', 56, 'e'), ('2026', '58', 58, 'r')],
             'texte': ('A <strong>majority</strong> still wants the country involved, but far fewer than after <strong>9/11</strong>.')},
            {'etiquette': 'The role Americans want for their country in 2026 (%)', 'grand': '65%',
             'barres': [('A shared leader', '65', 65, 'r'), ('The dominant leader', '25', 25, 'e'),
                        ('No leadership role', '10', 10, 'e')],
             'texte': ('Americans want to <strong>share</strong> leadership; <strong>Republicans</strong> are the most likely to '
                       'want to dominate (45%).')},
        ],
        'dates_s': 'most recent first: when Washington steps in, and when it pulls back',
        'sens': {'v': '▲ Washington steps in', 'r': '▼ Washington pulls back'},
        'dates': [
            {'date': '22 Jan 2026', 'sens': 'r', 'titre': 'The US leaves the WHO',
             'texte': ('A year after Donald Trump’s executive order, the country leaves the <strong>World Health '
                       'Organization</strong>.')},
            {'date': '13 Oct 2025', 'sens': 'v', 'titre': 'The Sharm el-Sheikh summit',
             'texte': ('Donald Trump gets a plan signed that imposes a <strong>ceasefire</strong> in Gaza and the release of the '
                       'hostages.')},
            {'date': '15 Sept 2020', 'sens': 'v', 'titre': 'The Abraham Accords',
             'texte': ('At the White House, Israel normalizes relations with the <strong>United Arab Emirates</strong> and '
                       'Bahrain.')},
            {'date': '17 Sept 1978', 'sens': 'v', 'titre': 'The Camp David Accords',
             'texte': ('Jimmy Carter brings together Egypt and Israel, which sign a <strong>peace</strong> treaty the following '
                       'year.')},
            {'date': '2 Dec 1823', 'sens': 'v', 'titre': 'The Monroe Doctrine',
             'texte': ('President James Monroe declares the Americas closed to any new European <strong>colonization</strong>.')},
        ],
        'article_resume': ('On 18 November 2026, ten months after Maduro’s capture, Pete Hegseth signs a <strong>military '
                           'agreement</strong> in Caracas with interim president Delcy Rodríguez.'),
        'sources': [
            {'date': '2 Dec 2026',
             'texte': ('At NATO, Marco Rubio warns that the war in Ukraine could <strong>spread</strong> to other '
                       '<strong>countries</strong>.')},
            {'date': '27 Nov 2026',
             'texte': ('Donald Trump says he pressed Vladimir Putin to stop all military <strong>aggression</strong> in '
                       '<strong>Europe</strong>.')},
            {'date': '1 Oct 2026',
             'texte': ('<strong>58%</strong> of Americans want an active role in the world, but most think Trump’s policy hurts the '
                       'country’s <strong>standing</strong>.')},
        ],
    },
}
