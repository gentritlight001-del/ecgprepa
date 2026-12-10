"""Fiche express Royaume-Uni n° 17 : La mémoire de l'Empire (décembre 2026).

Faite le 10 décembre 2026 (Premium : seule la fiche 01 de chaque pays est gratuite). Périmètre : le débat d'aujourd'hui sur
le passé colonial et esclavagiste : l'abolition de 1833 qui indemnise les maîtres, la violence coloniale reconnue (Mau Mau),
les statues (Colston, Rhodes), les restitutions (bronzes du Bénin), les excuses et les réparations (Apia 2024, Burnham et
Miliband 2026). Ne reprend rien de la fiche 01 (Amritsar, partition, Suez, Chagos, sondage YouGov de janvier 2025 sur la
fierté) ni de la fiche 16 (Commonwealth : Barbade, Gabon et Togo, fin du sommet d'Antigua).

Faits vérifiés le 10 décembre 2026 (recherche web, sources lues) :
- Charles III, banquet d'État de Nairobi, 31 octobre 2023 : « The wrongdoings of the past are a cause of the greatest sorrow
  and the deepest regret », sans excuses (CBC, News24, The National).
- Loi d'abolition, 28 août 1833 : 20 millions de livres aux propriétaires d'esclaves, environ 40 % des dépenses de l'État ;
  rien aux esclaves ; emprunt finalement remboursé en 2015 (Full Fact, Trésor, 2018).
- Mau Mau : déclaration de William Hague aux Communes, 6 juin 2013 (gov.uk) : 5 228 plaignants, 19,9 millions de livres,
  « sincerely regrets », sans responsabilité juridique ; archives cachées de Hanslope Park révélées le 12 avril 2011
  (8 800 dossiers, BBC, Wikipédia).
- Colston : statue jetée dans le port de Bristol le 7 juin 2020 ; quatre accusés acquittés le 5 janvier 2022 ; statue
  exposée au M Shed (ITV, Wikipédia).
- Rhodes : Oriel College renonce le 20 mai 2021 à retirer la statue (coût, règles du patrimoine) (Euronews/Reuters, ITV).
- Bénin : pillage de Benin City en février 1897 ; le Horniman transfère au Nigeria la propriété de 72 objets le 28 novembre
  2022 (horniman.ac.uk) ; Cambridge, 116 objets, février 2026 (Museums Association) ; le British Museum en garde plus de 900
  et invoque la loi de 1963 (presse : GB News, Voice, Arts Professional ; le site du musée refuse les requêtes).
- Apia (Samoa), 26 octobre 2024 : le communiqué du Commonwealth juge que « le moment est venu » d'une conversation sur la
  justice réparatrice ; Starmer refuse de parler d'argent (Al Jazeera, NPR, ITV).
- Burnham, tribune du Guardian, 30 octobre 2026 : ouvert à des excuses, pas aux réparations (article du site).
- Ed Miliband, BBC, 4 novembre 2026 : excuses possibles « broadly speaking » d'ici le G20 de Manchester (novembre 2027),
  réparations « not feasible » (Yahoo News).
- YouGov, 4 novembre 2026 : 52 % pour des excuses officielles (37 % contre), 21 % pour des réparations (65 % contre).
- Sunak aux questions au Premier ministre, 26 avril 2023 : « No », « unpick our history » (Dawn, HuffPost).
- Blair, New Nation, 27 novembre 2006 : « deep sorrow », sans excuses (BBC, HNN).
- Brattle Group (2023, présenté par le juge Patrick Robinson) : environ 24 000 milliards de dollars pour le Royaume-Uni
  (SOAS, City St George's ; d'autres sources donnent 18 600 milliards de livres, soit 23 400 milliards de dollars).
- Sources récentes : campagne caribéenne et loi française, 6 décembre 2026 (Gleaner, CMC) ; Miliband, 4 novembre 2026
  (Yahoo News) ; Cambridge, 9 février 2026 (Museums Association).
De mémoire (non revérifié en ligne) : l'« apprentissage » imposé aux esclaves libérés jusqu'en 1838 ; le mémorial de Nairobi
prévu par l'accord de 2013 ; la politique « retain and explain » des statues (janvier 2021) ; « des milliers » d'objets
pillés à Benin City ; le PIB britannique d'environ 3 600 milliards de dollars (FMI, 2024).
Photos : voir les légendes et la réponse de mise en ligne.
"""

FICHE = {
    'slug': 'la-memoire-de-l-empire',
    'surligne': 'rgba(150,100,40,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/royaume-uni', 'pays': 'Royaume-Uni', 'fil': 'La mémoire de l’Empire',
             'titre_fr': 'La mémoire de l’Empire · Civilisation anglophone',
             'titre_en': 'The memory of Empire · Civilisation anglophone',
             'description': ('Fiche express sur la mémoire de l’Empire britannique : les indemnités de 1833, les Mau Mau, '
                             'la statue de Colston, les bronzes du Bénin, les excuses et les réparations. '
                             'En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 40%'},
    'idees': [
        {'img': 'emancipation', 'cadre': '50% 30%'},
        {'img': 'maumau', 'cadre': '60% 40%'},
        {'img': 'colston', 'cadre': '35% 50%'},
        {'img': 'benin', 'cadre': '50% 40%'},
        {'img': 'marche', 'cadre': '60% 55%'},
    ],
    'images': {
        'heros': 'images/memoire-rhodes-oriel.webp',
        'emancipation': 'images/memoire-emancipation-1834.webp',
        'maumau': 'images/memoire-mau-mau-nairobi.webp',
        'colston': 'images/memoire-colston-m-shed.webp',
        'benin': 'images/memoire-bronzes-benin.webp',
        'marche': 'images/memoire-marche-reparations.webp',
        'article': '../../../../actualites/en/images/uk-burnham-excuses-traite-esclaves-2026.webp',
    },
    'mots': [
        ('a formal apology', 'des excuses officielles'),
        ('reparatory justice', 'la justice réparatrice'),
        ('to compensate', 'indemniser'),
        ('the slave trade', 'la traite négrière'),
        ('to topple a statue', 'déboulonner une statue'),
        ('to loot', 'piller'),
        ('restitution', 'la restitution'),
        ('to acknowledge', 'reconnaître'),
        ('to come to terms with the past', 'assumer son passé'),
        ('to rewrite history', 'réécrire l’histoire'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/uk-burnham-excuses-traite-esclaves-2026.html',
        'img': 'article',
        'alt': 'Andy Burnham, Premier ministre britannique',
        'meta': 'Royaume-Uni · novembre 2026',
        'titre': ('Andy Burnham se dit ouvert à des excuses pour la traite négrière, mais exclut toute '
                  'réparation'),
    },
    'sources': [
        {'org': 'Gleaner', 'fond': '#e6f3e8', 'coul': '#1f6b35',
         'liens': [('https://jamaica-gleaner.com/article/news/20261206/caribbean-campaign-urges-uk-follow-france-slavery-reparations',
                    'Gleaner : urging the UK to follow France')]},
        {'org': 'Yahoo News', 'fond': '#efe7f8', 'coul': '#5b2a9a',
         'liens': [('https://ca.news.yahoo.com/slavery-reparations-not-feasible-uk-111351774.html',
                    'Yahoo News : reparations “not feasible”')]},
        {'org': 'Museums Association', 'fond': '#fbeee0', 'coul': '#9a4a0c',
         'liens': [('https://www.museumsassociation.org/museums-journal/news/2026/02/cambridge-university-transfers-ownership-of-116-benin-bronzes-to-nigeria/',
                    'Museums Journal : Cambridge and the Benin bronzes')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'Royaume-Uni · Fiche 17 · à lire en 5 minutes',
        'maj': '10 décembre 2026',
        'titre_h1': 'La mémoire<br>de l’Empire',
        'intro': ('Le Royaume-Uni s’est enrichi par la <strong>traite négrière</strong> et la colonisation, et il en '
                  'débat aujourd’hui plus que jamais. Faut-il en être fier ou honteux ? Statues, musées, '
                  '<strong>excuses</strong> et réparations : chaque trace du passé devient une question politique, entre '
                  'ceux qui veulent regarder l’histoire en face et ceux qui refusent de la « réécrire ».'),
        'citation': ('« Les torts du passé sont une source de la plus grande tristesse et du plus profond '
                     '<span style="white-space:nowrap">regret. »</span>'),
        'citation_src': 'Charles III, banquet d’État à Nairobi, Kenya, 31 octobre 2023 (traduit)',
        'heros_alt': ('La statue de Cecil Rhodes dans une niche de la façade d’Oriel College, au-dessus d’une inscription '
                      'latine à son nom'),
        'heros_legende': ('Oxford, mai 2017 : la statue de Cecil Rhodes sur la façade d’Oriel College, cible du mouvement '
                          'Rhodes Must Fall.'),
        'heros_credit': 'Photo : Christopher Hilton, CC BY-SA 2.0',
        'idees': [
            {'annee': '1833', 'repere': '28 août · La loi d’abolition de l’esclavage',
             'titre': 'L’abolition a dédommagé les maîtres, pas les esclaves : c’est là que naît la dette.',
             'texte': ('En abolissant l’esclavage, Londres verse <strong>20 millions de livres</strong> aux propriétaires '
                       'd’esclaves. Les esclaves libérés ne reçoivent rien et doivent encore travailler des années comme '
                       '« apprentis ». L’emprunt contracté pour payer les maîtres n’a été soldé qu’en '
                       '<strong>2015</strong>.'),
             'legende': ('« Aux amis de l’émancipation des Noirs » : gravure de David Lucas, d’après Alexander Rippingille, '
                         'qui célèbre l’abolition de l’esclavage dans l’Empire.'),
             'credit': 'Gravure : National Maritime Museum, domaine public'},
            {'annee': '2013', 'repere': '6 juin · Les Mau Mau indemnisés',
             'titre': 'La violence coloniale, longtemps cachée, a fini par être reconnue devant la justice.',
             'texte': ('Dans les années 1950, des milliers de Kényans liés à la révolte Mau Mau sont détenus et '
                       '<strong>torturés</strong> dans des camps. Poursuivi par d’anciens détenus, Londres indemnise '
                       '<strong>5 228 victimes</strong> et exprime ses regrets, sans reconnaître sa responsabilité.'),
             'legende': ('Nairobi, février 2025 : le mémorial aux victimes de la torture à l’époque coloniale (1952-1960), '
                         'prévu par l’accord de 2013.'),
             'credit': 'Photo : Francis Akuka / Wikimedia Foundation, CC0'},
            {'annee': '2020', 'repere': '7 juin · La statue de Colston jetée à l’eau',
             'titre': 'Les statues sont devenues le champ de bataille de la mémoire.',
             'texte': ('Pendant une manifestation <strong>Black Lives Matter</strong>, la statue du marchand d’esclaves '
                       'Edward Colston est jetée dans le port de Bristol. Partout, statues et noms de rues sont contestés. '
                       'Le gouvernement répond « <strong>garder et expliquer</strong> » : la plupart restent, avec un '
                       'panneau.'),
             'legende': 'Bristol, juin 2021 : la statue de Colston, couverte de peinture, couchée au musée M Shed.',
             'credit': 'Photo : Adrian Boliston, CC BY 2.0'},
            {'annee': '2022', 'repere': '28 nov. · Le Horniman rend ses bronzes',
             'titre': 'Les musées rendent peu à peu le butin colonial, mais le British Museum ne le peut pas.',
             'texte': ('En 1897, les troupes britanniques <strong>pillent</strong> Benin City et rapportent des milliers '
                       'de bronzes. Le Horniman Museum, puis Cambridge, rendent les leurs au Nigeria. Le British Museum, '
                       'qui en a le plus, en est empêché par une <strong>loi de 1963</strong> : il ne propose que des '
                       'prêts.'),
             'legende': 'Londres, 2010 : les plaques du palais royal du Bénin exposées au British Museum.',
             'credit': 'Photo : Mike Peel, CC BY-SA 4.0'},
            {'annee': '2024', 'repere': '26 oct. · Le sommet d’Apia',
             'titre': 'Londres s’approche d’excuses officielles, mais refuse de payer des réparations.',
             'texte': ('Les Caraïbes réclament une <strong>justice réparatrice</strong> : excuses, allègement de dettes, '
                       'aide au développement. Au sommet du Commonwealth de 2024, Londres accepte d’en parler. En 2026, '
                       'Andy Burnham se dit ouvert à des excuses, mais exclut tout <strong>versement d’argent</strong>.'),
             'legende': ('Londres, 1er août 2017 : la marche annuelle pour les réparations, le jour de l’émancipation, sur '
                         'Kennington Road.'),
             'credit': 'Photo : Jordiferrer, CC BY-SA 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'Indemnités versées à l’abolition (1833)', 'grand': '20 millions £', 'taille': 44,
             'barres': [('Aux propriétaires d’esclaves', '20 M £', 20, 'r'), ('Aux esclaves libérés', '0 £', 0, 'e')],
             'texte': ('Une somme égale à <strong>40 % des dépenses</strong> de l’État cette année-là.')},
            {'etiquette': 'Objets du Bénin au British Museum', 'grand': 'Plus de 900', 'taille': 44,
             'barres': [('Gardés par le British Museum', '900', 900, 'r'), ('Rendus par Cambridge (2026)', '116', 116, 'e'),
                        ('Rendus par le Horniman (2022)', '72', 72, 'e')],
             'texte': ('Les petits musées rendent, le grand <strong>musée national</strong> garde.')},
            {'etiquette': 'Britanniques pour des excuses officielles (2026)', 'grand': '52 %',
             'barres': [('Pour des excuses', '52 %', 52, 'r'), ('Pour des réparations', '21 %', 21, 'e')],
             'texte': ('L’opinion accepte de <strong>demander pardon</strong>, pas de payer.')},
            {'etiquette': 'Réparations estimées pour le Royaume-Uni (2023)', 'grand': '24 000 Md $', 'taille': 44,
             'barres': [('Estimation pour la traite (Md $)', '24 000', 24000, 'r'),
                        ('PIB britannique annuel (Md $)', '3 600', 3600, 'e')],
             'texte': ('Une somme hors d’atteinte : Londres refuse de <strong>parler d’argent</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : quand le passé est reconnu, quand il est défendu',
        'sens': {'v': '▲ Le passé est reconnu', 'r': '▼ Le passé est défendu'},
        'dates': [
            {'date': '26 avril 2023', 'sens': 'r', 'titre': 'Sunak refuse de s’excuser',
             'texte': ('Vouloir « <strong>défaire notre histoire</strong> » n’est pas la bonne voie, répond le Premier '
                       'ministre à une députée.')},
            {'date': '5 janv. 2022', 'sens': 'v', 'titre': 'Les « quatre de Colston » acquittés',
             'texte': ('Un jury de Bristol acquitte les quatre personnes jugées pour avoir <strong>abattu</strong> la '
                       'statue.')},
            {'date': '20 mai 2021', 'sens': 'r', 'titre': 'Rhodes reste à Oxford',
             'texte': ('Oriel College renonce à retirer la statue, invoquant le <strong>coût</strong> et les règles du '
                       'patrimoine.')},
            {'date': '12 avril 2011', 'sens': 'v', 'titre': 'Des archives cachées révélées',
             'texte': ('Le Foreign Office reconnaît détenir <strong>8 800 dossiers</strong> coloniaux secrets, dont ceux '
                       'du Kenya.')},
            {'date': '27 nov. 2006', 'sens': 'v', 'titre': 'Le « profond chagrin » de Blair',
             'texte': ('Le Premier ministre exprime sa tristesse pour la traite, sans présenter d’<strong>excuses</strong>.')},
        ],
        'article_resume': ('Dans une tribune, le Premier ministre se dit <strong>ouvert à des excuses</strong> officielles '
                           'pour la traite, mais refuse les réparations et propose une initiative sur la dette.'),
        'sources': [
            {'date': '6 déc. 2026',
             'texte': ('Une campagne caribéenne presse Londres de suivre la France, qui vote une loi sur les '
                       '<strong>réparations</strong>.')},
            {'date': '4 nov. 2026',
             'texte': ('Ed Miliband juge des <strong>excuses officielles</strong> possibles d’ici le G20 de 2027, mais pas '
                       'les réparations.')},
            {'date': '9 févr. 2026',
             'texte': ('Cambridge transfère au Nigeria la propriété de <strong>116 bronzes du Bénin</strong> pillés en '
                       '1897.')},
        ],
    },
    'en': {
        'ligne': 'United Kingdom · Fiche 17 · 5-minute read',
        'maj': '10 December 2026',
        'titre_h1': 'The memory<br>of Empire',
        'intro': ('Britain grew rich through the <strong>slave trade</strong> and colonisation, and it is debating that '
                  'past more than ever. Should the country be proud or ashamed? Statues, museums, '
                  '<strong>apologies</strong> and reparations: every trace of the past becomes a political question, between '
                  'those who want to face history and those who refuse to “rewrite” it.'),
        'citation': ('“The wrongdoings of the past are a cause of the greatest sorrow and the deepest '
                     '<span style="white-space:nowrap">regret.”</span>'),
        'citation_src': 'Charles III, state banquet in Nairobi, Kenya, 31 October 2023',
        'heros_alt': ('The statue of Cecil Rhodes in a niche on the façade of Oriel College, above a Latin inscription '
                      'bearing his name'),
        'heros_legende': ('Oxford, May 2017: the statue of Cecil Rhodes on the façade of Oriel College, target of the '
                          'Rhodes Must Fall movement.'),
        'heros_credit': 'Photo: Christopher Hilton, CC BY-SA 2.0',
        'idees': [
            {'annee': '1833', 'repere': '28 Aug. · The Slavery Abolition Act',
             'titre': 'Abolition compensated the masters, not the enslaved: that is where the debt begins.',
             'texte': ('When it abolished slavery, London paid <strong>£20 million</strong> to slave owners. The freed '
                       'people received nothing and still had to work for years as “apprentices”. The loan raised to pay '
                       'the owners was only paid off in <strong>2015</strong>.'),
             'legende': ('“To the Friends of Negro Emancipation”: an engraving by David Lucas, after Alexander Rippingille, '
                         'celebrating the abolition of slavery in the Empire.'),
             'credit': 'Engraving: National Maritime Museum, public domain'},
            {'annee': '2013', 'repere': '6 June · The Mau Mau compensated',
             'titre': 'Colonial violence, long hidden, was finally acknowledged in court.',
             'texte': ('In the 1950s, thousands of Kenyans suspected of backing the Mau Mau revolt were detained and '
                       '<strong>tortured</strong> in camps. Sued by former detainees, London compensated '
                       '<strong>5,228 victims</strong> and expressed regret, but denied any legal liability.'),
             'legende': ('Nairobi, February 2025: the memorial to the victims of torture in the colonial era (1952-1960), '
                         'provided for by the 2013 settlement.'),
             'credit': 'Photo: Francis Akuka / Wikimedia Foundation, CC0'},
            {'annee': '2020', 'repere': '7 June · Colston’s statue in the harbour',
             'titre': 'Statues have become the battleground of memory.',
             'texte': ('During a <strong>Black Lives Matter</strong> protest, the statue of the slave trader Edward Colston '
                       'was thrown into Bristol harbour. Everywhere, statues and street names were challenged. The '
                       'government’s answer was “<strong>retain and explain</strong>”: most stay, with a plaque.'),
             'legende': 'Bristol, June 2021: Colston’s statue, covered in paint, lying in the M Shed museum.',
             'credit': 'Photo: Adrian Boliston, CC BY 2.0'},
            {'annee': '2022', 'repere': '28 Nov. · The Horniman returns its bronzes',
             'titre': 'Museums are slowly returning colonial loot, but the British Museum cannot.',
             'texte': ('In 1897, British troops <strong>looted</strong> Benin City and brought back thousands of bronzes. '
                       'The Horniman Museum, then Cambridge, returned theirs to Nigeria. The British Museum, which holds '
                       'the most, is barred by a <strong>1963 law</strong>: it only offers loans.'),
             'legende': 'London, 2010: plaques from the royal palace of Benin on display at the British Museum.',
             'credit': 'Photo: Mike Peel, CC BY-SA 4.0'},
            {'annee': '2024', 'repere': '26 Oct. · The Apia summit',
             'titre': 'London is edging towards a formal apology, but still refuses to pay reparations.',
             'texte': ('The Caribbean calls for <strong>reparatory justice</strong>: an apology, debt relief, development '
                       'aid. At the 2024 Commonwealth summit, London agreed to talk about it. In 2026, Andy Burnham said he '
                       'was open to an apology, but ruled out <strong>paying money</strong>.'),
             'legende': ('London, 1 August 2017: the yearly reparations march on Emancipation Day, along Kennington '
                         'Road.'),
             'credit': 'Photo: Jordiferrer, CC BY-SA 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'Compensation paid at abolition (1833)', 'grand': '£20 million', 'taille': 44,
             'barres': [('To slave owners', '£20m', 20, 'r'), ('To the freed people', '£0', 0, 'e')],
             'texte': ('A sum equal to <strong>40% of state spending</strong> that year.')},
            {'etiquette': 'Benin objects at the British Museum', 'grand': 'Over 900', 'taille': 44,
             'barres': [('Kept by the British Museum', '900', 900, 'r'), ('Returned by Cambridge (2026)', '116', 116, 'e'),
                        ('Returned by the Horniman (2022)', '72', 72, 'e')],
             'texte': ('Small museums give back; the great <strong>national museum</strong> keeps.')},
            {'etiquette': 'Britons in favour of a formal apology (2026)', 'grand': '52%',
             'barres': [('For an apology', '52%', 52, 'r'), ('For reparations', '21%', 21, 'e')],
             'texte': ('The public will accept <strong>saying sorry</strong>, not paying.')},
            {'etiquette': 'Estimated reparations owed by the UK (2023)', 'grand': '$24 trillion', 'taille': 44,
             'barres': [('Estimate for the slave trade', '$24tn', 24000, 'r'),
                        ('UK annual GDP', '$3.6tn', 3600, 'e')],
             'texte': ('An unreachable sum: London refuses to <strong>talk about money</strong>.')},
        ],
        'dates_s': 'most recent first: when the past is acknowledged, when it is defended',
        'sens': {'v': '▲ The past is acknowledged', 'r': '▼ The past is defended'},
        'dates': [
            {'date': '26 April 2023', 'sens': 'r', 'titre': 'Sunak refuses to apologise',
             'texte': ('Trying to “<strong>unpick our history</strong>” is not the right way forward, the Prime Minister '
                       'tells an MP.')},
            {'date': '5 Jan. 2022', 'sens': 'v', 'titre': 'The “Colston Four” acquitted',
             'texte': ('A Bristol jury clears the four people tried for <strong>pulling down</strong> the statue.')},
            {'date': '20 May 2021', 'sens': 'r', 'titre': 'Rhodes stays in Oxford',
             'texte': ('Oriel College gives up removing the statue, citing the <strong>cost</strong> and heritage '
                       'rules.')},
            {'date': '12 April 2011', 'sens': 'v', 'titre': 'Hidden archives revealed',
             'texte': ('The Foreign Office admits holding <strong>8,800 secret colonial files</strong>, including those on '
                       'Kenya.')},
            {'date': '27 Nov. 2006', 'sens': 'v', 'titre': 'Blair’s “deep sorrow”',
             'texte': ('The Prime Minister expresses sorrow for the slave trade, without offering an '
                       '<strong>apology</strong>.')},
        ],
        'article_resume': ('In an op-ed, the Prime Minister says he is <strong>open to a formal apology</strong> for the '
                           'slave trade, but rules out reparations and proposes a debt initiative.'),
        'sources': [
            {'date': '6 Dec. 2026',
             'texte': ('A Caribbean campaign urges London to follow France, which is voting a law on '
                       '<strong>reparations</strong>.')},
            {'date': '4 Nov. 2026',
             'texte': ('Ed Miliband says a <strong>formal apology</strong> is possible by the 2027 G20, but not '
                       'reparations.')},
            {'date': '9 Feb. 2026',
             'texte': ('Cambridge transfers to Nigeria the ownership of <strong>116 Benin bronzes</strong> looted in '
                       '1897.')},
        ],
    },
}
