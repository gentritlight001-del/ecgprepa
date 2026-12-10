"""Fiche express Royaume-Uni n° 13 : Le Brexit (décembre 2026).

Faite le 10 décembre 2026 (Premium : seule la fiche 01 de chaque pays est gratuite). Périmètre : un Européen à reculons
(entrée en 1973, référendum de 1975, rabais, hors de l'euro et de Schengen), le référendum de 2016 et ses raisons, les
trois ans d'impasse (accord de May rejeté, reports), l'accord de commerce de 2021 et le retour des contrôles, le regret et
le rapprochement de 2025-2026 (sommet, European Partnership Bill, lignes rouges). Ne prend pas la place des fiches « Les
partis et les élections » (08 : « Get Brexit done », mur rouge de 2019), « L'Irlande du Nord et la frontière » (11 :
protocole, cadre de Windsor, accord sanitaire pour l'Irlande du Nord), « L'identité anglaise » (12 : résultats par nation),
« Global Britain » (14 : accords commerciaux hors UE) ni « L'immigration et l'asile » (18).

Faits vérifiés le 10 décembre 2026 (recherche web, sources lues) :
- Citation : déclaration de David Cameron devant Downing Street, 24 juin 2016 (GOV.UK, « EU referendum outcome: PM
  statement ») : « I do not think it would be right for me to try to be the captain that steers our country to its next
  destination. »
- Référendum du 23 juin 2016 : départ 17 410 742 voix (51,89 %), maintien 16 141 241 (48,11 %), écart d'environ
  1,27 million.
- Sondage Lord Ashcroft du jour du vote (12 369 personnes) : 73 % des 18-24 ans et 62 % des 25-34 ans pour le maintien ;
  57 % des 55-64 ans et 60 % des 65 ans et plus pour le départ.
- OBR (prévisions, repris par la presse ; obr.uk refuse les requêtes automatiques) : l'accord de commerce réduit la
  productivité de long terme de 4 % par rapport au maintien, exportations et importations environ 15 % plus faibles.
- 15 janvier 2019 : accord de May rejeté par 432 voix contre 202 (230 d'écart), plus lourde défaite d'un gouvernement
  depuis plus d'un siècle (PBS, Brookings, Statista).
- 1975 : référendum du 5 juin, 67,2 % de oui (Wikipédia) ; discours de Bloomberg le 23 janvier 2013 ; article 50 déclenché
  le 29 mars 2017 ; accord de commerce appliqué depuis le 1er janvier 2021 (sans droits de douane ni quotas).
- CER, Peter Kellner, « Ten years after the Brexit referendum: A change of heart » (22 juin 2026) : 29 % jugent que partir
  était juste, 58 % que c'était une erreur (YouGov).
- YouGov, « Rejoin referendum: the terms of a deal make a big difference » (17 novembre 2026) : question simple 52 % pour
  revenir, 27 % contre ; avec le rabais et sans euro ni Schengen, 56 % contre 26 % ; euro obligatoire et sans rabais,
  35-36 % contre 43 % ; écart de +33 à -8 points selon les 18 scénarios.
- GOV.UK, « European Partnership Bill: explainer » (26 novembre 2026) : la loi applique les accords sanitaire et
  phytosanitaire (SPS) et sur le marché du carbone (ETS) conclus au sommet, avec les lignes rouges du programme écrites
  dans le texte : pas de libre circulation, pas de marché unique, pas d'union douanière.
- Deuxième lecture du 7 décembre 2026 : 397 voix contre 116 (une seule source lue en résultats de recherche :
  Express & Star, page refusée aux requêtes automatiques).
- Andy Burnham : le Brexit a fait « plus de mal que de bien » (conférence du Labour, septembre 2026 ; article du site).
De mémoire (non revérifié en ligne) : deux vetos français (1963 et 1967) ; rabais obtenu par Thatcher en 1984 ; élargissement
de 2004 et immigration d'Europe de l'Est comme thème de campagne ; trois reports de la date de sortie ; sortie le
31 janvier 2020 à 23 h, heure de Londres ; entrée le 1er janvier 1973 avec l'Irlande et le Danemark ; l'UE premier
partenaire commercial du pays.
Photos : voir les légendes et la réponse de mise en ligne.
"""

FICHE = {
    'slug': 'le-brexit',
    'surligne': 'rgba(0,51,153,.17)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/royaume-uni', 'pays': 'Royaume-Uni', 'fil': 'Le Brexit',
             'titre_fr': 'Le Brexit · Civilisation anglophone',
             'titre_en': 'Brexit · Civilisation anglophone',
             'description': ('Fiche express sur le Brexit : un Européen à reculons, le référendum de 2016, trois ans '
                             'd’impasse, le retour des contrôles et le rapprochement de 2026. En anglais, avec une '
                             'version française.')},
    'heros': {'img': 'heros', 'cadre': '66% 40%'},
    'idees': [
        {'img': 'heath', 'cadre': '45% 45%'},
        {'img': 'cameron', 'cadre': '55% 30%'},
        {'img': 'marche', 'cadre': '50% 40%'},
        {'img': 'douvres', 'cadre': '40% 50%'},
        {'img': 'sommet', 'cadre': '55% 45%'},
    ],
    'images': {
        'heros': 'images/brexit-foule-31-janvier-2020.webp',
        'heath': 'images/brexit-heath-1972.webp',
        'cameron': 'images/brexit-cameron-2016.webp',
        'marche': 'images/brexit-peoples-vote-2019.webp',
        'douvres': 'images/brexit-douvres-2024.webp',
        'sommet': 'images/brexit-sommet-2025.webp',
        'article': '../../../../actualites/en/images/uk-burnham-retour-union-europeenne-2026.webp',
    },
    'mots': [
        ('Eurosceptic', 'eurosceptique, hostile à l’intégration européenne'),
        ('an opt-out', 'une exemption, une dérogation'),
        ('to take back control', 'reprendre le contrôle'),
        ('the single market', 'le marché unique'),
        ('the customs union', 'l’union douanière'),
        ('free movement', 'la libre circulation des personnes'),
        ('a withdrawal agreement', 'un accord de retrait'),
        ('red tape', 'la paperasserie, les formalités'),
        ('a Remainer', 'un partisan du maintien dans l’UE'),
        ('to rejoin', 'rejoindre de nouveau, réintégrer'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/uk-burnham-retour-union-europeenne-2026.html',
        'img': 'article',
        'alt': 'Andy Burnham sourit devant un fond rouge, à la conférence du Labour',
        'meta': 'Royaume-Uni · septembre 2026',
        'titre': 'Brexit : le Premier ministre Andy Burnham n’exclut plus un retour du Royaume-Uni dans l’UE',
    },
    'sources': [
        {'org': 'GOV.UK', 'fond': '#e7eefb', 'coul': '#1d4f9c',
         'liens': [('https://www.gov.uk/government/publications/european-partnership-bill/european-partnership-bill-explainer-html',
                    'GOV.UK : European Partnership Bill explainer')]},
        {'org': 'YouGov', 'fond': '#fbe7ea', 'coul': '#a3122c',
         'liens': [('https://yougov.com/en-gb/articles/55989-rejoin-referendum-the-terms-of-a-deal-make-a-big-difference-to-voting-intention',
                    'YouGov : the terms of a rejoin deal')]},
        {'org': 'CER', 'fond': '#eef3e2', 'coul': '#4d6b12',
         'liens': [('https://www.cer.eu/node/12130',
                    'CER : Ten years after the Brexit referendum')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'Royaume-Uni · Fiche 13 · à lire en 5 minutes',
        'maj': '10 décembre 2026',
        'titre_h1': 'Le<br>Brexit',
        'intro': ('Le <strong>Brexit</strong>, c’est la sortie du Royaume-Uni de l’Union européenne, votée par référendum '
                  'en 2016 et effective en 2020, après près d’un demi-siècle d’adhésion. Il a coûté leur poste à deux '
                  'Premiers ministres, opposé les <strong>générations</strong> et rétabli des contrôles avec le continent. '
                  'Dix ans après le vote, la question a changé : comment <strong>vivre à côté</strong> de l’Europe ?'),
        'citation': ('« Je ne pense pas qu’il serait juste que je sois le capitaine qui conduit notre pays vers sa '
                     'prochaine <span style="white-space:nowrap">destination. »</span>'),
        'citation_src': 'David Cameron, devant Downing Street, 24 juin 2016 (traduit)',
        'heros_alt': 'Une foule nocturne agite des Union Jacks sur Parliament Square, devant l’abbaye de Westminster',
        'heros_legende': ('Parliament Square, Londres, 31 janvier 2020 : des partisans du Brexit fêtent la sortie de '
                          'l’Union européenne.'),
        'heros_credit': 'Photo : Andrew Davidson, CC BY-SA 4.0',
        'idees': [
            {'annee': '1975', 'repere': '5 juin · 67 % de oui',
             'titre': 'Le Royaume-Uni a toujours été un Européen à reculons.',
             'texte': ('Entré dans la CEE après deux vetos français, le pays confirme son choix par référendum en 1975. '
                       'Mais il y voit surtout un <strong>grand marché</strong>, pas un projet politique : il obtient un '
                       '<strong>rabais</strong> sur sa contribution et reste hors de l’euro et de Schengen.'),
             'legende': 'Bruxelles, 22 janvier 1972 : le Premier ministre Edward Heath signe le traité d’adhésion du Royaume-Uni aux Communautés européennes.',
             'credit': 'Photo : Parlement européen, © Union européenne'},
            {'annee': '2016', 'repere': '23 juin · Le vote du départ',
             'titre': 'Le Brexit a gagné en promettant de « reprendre le contrôle ».',
             'texte': ('David Cameron organise le référendum pour calmer l’aile <strong>eurosceptique</strong> de son parti, '
                       'sûr de le gagner. Le camp du départ fait campagne sur la <strong>souveraineté</strong> et sur '
                       'l’immigration venue d’Europe de l’Est. Battu, Cameron démissionne le lendemain.'),
             'legende': 'Londres, 24 juin 2016 : David Cameron annonce sa démission devant le 10 Downing Street, au lendemain du référendum.',
             'credit': 'Photo : Tom Evans / gouvernement britannique, Open Government Licence'},
            {'annee': '2019', 'repere': '15 janv. · 230 voix d’écart',
             'titre': 'Voter le départ était simple, l’organiser a paralysé le pays.',
             'texte': ('Les députés rejettent <strong>trois fois</strong> l’accord de retrait de Theresa May, la première par '
                       'une défaite record. La <strong>frontière irlandaise</strong> bloque tout et des centaines de milliers '
                       'de manifestants réclament un second référendum. La date de sortie est repoussée à trois reprises.'),
             'legende': 'Londres, 23 mars 2019 : la foule de la « People’s Vote March », qui réclame un second référendum, sous les drapeaux européens.',
             'credit': 'Photo : Philipjohn21, CC BY-SA 4.0'},
            {'annee': '2021', 'repere': '1er janv. · L’accord de commerce',
             'titre': 'Sortir du marché unique a fait revenir les frontières.',
             'texte': ('L’accord de commerce garde <strong>zéro droit de douane</strong>, mais rétablit contrôles, '
                       'certificats et déclarations à chaque passage. La <strong>libre circulation</strong> des personnes '
                       'prend fin. Les échanges avec le premier partenaire du pays en pâtissent durablement.'),
             'legende': 'Douvres, 4 juillet 2024 : des poids lourds attendent sur le port, principale porte d’entrée des marchandises venues du continent.',
             'credit': 'Photo : DS Pugh, CC BY-SA 2.0'},
            {'annee': '2026', 'repere': 'Dix ans après · Le regret',
             'titre': 'Dix ans après, le pays regrette, mais le retour reste lointain.',
             'texte': ('Une nette majorité juge désormais que partir était une <strong>erreur</strong>. Londres se rapproche '
                       'de l’Union sur l’agriculture et le marché du carbone, mais garde ses <strong>lignes rouges</strong> : '
                       'ni marché unique, ni union douanière, ni libre circulation.'),
             'legende': 'Londres, 19 mai 2025 : le ministre des Affaires étrangères David Lammy reçoit Kaja Kallas, vice-présidente de la Commission, au premier sommet entre le Royaume-Uni et l’UE.',
             'credit': 'Photo : Michael Peat / FCDO, CC BY 2.0'},
        ],
        'chiffres': [
            {'etiquette': 'Référendum du 23 juin 2016', 'grand': '51,9 %',
             'barres': [('Partir', '51,9 %', 51.9, 'r'), ('Rester', '48,1 %', 48.1, 'e')],
             'texte': ('Environ <strong>1,3 million</strong> de voix d’écart : 17,4 millions contre 16,1 millions.')},
            {'etiquette': 'Vote pour rester, selon l’âge', 'grand': '73 %',
             'barres': [('18-24 ans', '73 %', 73, 'r'), ('25-34 ans', '62 %', 62, 'e'), ('55-64 ans', '43 %', 43, 'e'),
                        ('65 ans et plus', '40 %', 40, 'e')],
             'texte': ('Les jeunes ont voté pour <strong>rester</strong>, les plus âgés pour partir.')},
            {'etiquette': 'Coût à long terme, face au maintien', 'grand': '-4 %',
             'barres': [('Productivité', '-4 %', 4, 'r'), ('Exportations et importations', '-15 %', 15, 'e')],
             'texte': ('Moins d’échanges, donc moins de <strong>concurrence</strong> et d’investissement.')},
            {'etiquette': 'Voter pour revenir, selon les conditions', 'grand': '56 %',
             'barres': [('Rabais gardé, sans euro', '56 %', 56, 'r'), ('Euro obligatoire, sans rabais', '35 %', 35, 'e')],
             'texte': ('Sans conditions précisées, <strong>52 %</strong> voteraient pour revenir et 27 % contre '
                       '(novembre 2026).')},
        ],
        'dates_s': 'la plus récente en premier : quand le lien avec l’Europe se resserre, quand il se défait',
        'sens': {'v': '▲ Le lien se resserre', 'r': '▼ Le lien se défait'},
        'dates': [
            {'date': '7 déc. 2026', 'sens': 'v', 'titre': 'Les députés suivent Burnham',
             'texte': ('Par <strong>397 voix contre 116</strong>, ils adoptent en deuxième lecture la loi qui applique les '
                       'accords avec l’UE.')},
            {'date': '31 janv. 2020', 'sens': 'r', 'titre': 'La sortie',
             'texte': ('À 23 h, heure de Londres, le Royaume-Uni quitte l’Union après <strong>47 ans</strong> '
                       'd’adhésion.')},
            {'date': '29 mars 2017', 'sens': 'r', 'titre': 'L’article 50 déclenché',
             'texte': ('Theresa May lance la procédure de sortie : <strong>deux ans</strong> pour négocier le divorce.')},
            {'date': '23 janv. 2013', 'sens': 'r', 'titre': 'La promesse de Cameron',
             'texte': ('Dans son discours de Bloomberg, il promet un <strong>référendum</strong> sur le maintien dans '
                       'l’UE.')},
            {'date': '1er janv. 1973', 'sens': 'v', 'titre': 'L’entrée dans la CEE',
             'texte': ('Avec l’Irlande et le Danemark, le Royaume-Uni rejoint la <strong>Communauté '
                       'européenne</strong>.')},
        ],
        'article_resume': ('À la conférence du Labour, Andy Burnham juge que le Brexit a fait <strong>plus de mal que de '
                           'bien</strong> et n’exclut plus, à terme, un retour dans l’Union.'),
        'sources': [
            {'date': '26 nov. 2026',
             'texte': ('La loi qui applique les accords avec l’UE inscrit les <strong>lignes rouges</strong> : ni libre '
                       'circulation, ni marché unique, ni union douanière.')},
            {'date': '17 nov. 2026',
             'texte': ('Selon les conditions d’un retour, l’écart entre le oui et le non va de <strong>+33 à -8 '
                       'points</strong>.')},
            {'date': '22 juin 2026',
             'texte': ('Dix ans après le vote, <strong>58 %</strong> des électeurs jugent que partir était une erreur, '
                       '29 % le contraire.')},
        ],
    },
    'en': {
        'ligne': 'United Kingdom · Fiche 13 · 5-minute read',
        'maj': '10 December 2026',
        'titre_h1': 'Brexit',
        'intro': ('<strong>Brexit</strong> is the United Kingdom’s exit from the European Union, voted for in a referendum '
                  'in 2016 and completed in 2020, after nearly half a century of membership. It cost two Prime Ministers '
                  'their jobs, pitted the <strong>generations</strong> against each other and brought back checks with the '
                  'continent. Ten years on, the question has changed: how to <strong>live alongside</strong> Europe?'),
        'citation': ('“I do not think it would be right for me to try to be the captain that steers our country to its '
                     'next <span style="white-space:nowrap">destination.”</span>'),
        'citation_src': 'David Cameron, outside Downing Street, 24 June 2016',
        'heros_alt': 'A crowd at night waves Union Jacks in Parliament Square, in front of Westminster Abbey',
        'heros_legende': ('Parliament Square, London, 31 January 2020: Brexit supporters celebrate leaving the European '
                          'Union.'),
        'heros_credit': 'Photo: Andrew Davidson, CC BY-SA 4.0',
        'idees': [
            {'annee': '1975', 'repere': '5 June · 67% vote yes',
             'titre': 'Britain has always been a reluctant European.',
             'texte': ('Having joined the EEC after two French vetoes, the country confirmed its choice in a 1975 '
                       'referendum. But it saw Europe mainly as a <strong>big market</strong>, not a political project: it '
                       'won a <strong>rebate</strong> on its contribution and stayed out of the euro and Schengen.'),
             'legende': 'Brussels, 22 January 1972: Prime Minister Edward Heath signs the treaty of accession of the United Kingdom to the European Communities.',
             'credit': 'Photo: European Parliament, © European Union'},
            {'annee': '2016', 'repere': '23 June · The vote to leave',
             'titre': 'Brexit won by promising to “take back control”.',
             'texte': ('David Cameron called the referendum to calm the <strong>Eurosceptic</strong> wing of his party, sure '
                       'that he would win it. The Leave camp campaigned on <strong>sovereignty</strong> and on immigration '
                       'from Eastern Europe. Defeated, Cameron resigned the next day.'),
             'legende': 'London, 24 June 2016: David Cameron announces his resignation outside 10 Downing Street, the day after the referendum.',
             'credit': 'Photo: Tom Evans / UK government, Open Government Licence'},
            {'annee': '2019', 'repere': '15 Jan. · Lost by 230 votes',
             'titre': 'Voting to leave was simple; delivering it paralysed the country.',
             'texte': ('MPs rejected Theresa May’s withdrawal agreement <strong>three times</strong>, the first time by a '
                       'record margin. The <strong>Irish border</strong> blocked everything, and hundreds of thousands of '
                       'marchers demanded a second referendum. The exit date was pushed back three times.'),
             'legende': 'London, 23 March 2019: the crowd at the People’s Vote March, calling for a second referendum, under European flags.',
             'credit': 'Photo: Philipjohn21, CC BY-SA 4.0'},
            {'annee': '2021', 'repere': '1 Jan. · The trade deal',
             'titre': 'Leaving the single market brought borders back.',
             'texte': ('The trade deal kept <strong>zero tariffs</strong>, but brought back checks, certificates and '
                       'declarations at every crossing. <strong>Free movement</strong> of people came to an end. Trade with '
                       'the country’s largest partner has suffered lastingly.'),
             'legende': 'Dover, 4 July 2024: lorries wait at the port, the main gateway for goods from the continent.',
             'credit': 'Photo: DS Pugh, CC BY-SA 2.0'},
            {'annee': '2026', 'repere': 'Ten years on · Regret',
             'titre': 'Ten years on, the country has regrets, but rejoining is a distant prospect.',
             'texte': ('A clear majority now thinks leaving was a <strong>mistake</strong>. London is moving closer to the '
                       'EU on farming and the carbon market, but keeps its <strong>red lines</strong>: no single market, no '
                       'customs union, no free movement.'),
             'legende': 'London, 19 May 2025: Foreign Secretary David Lammy meets Kaja Kallas, Vice-President of the Commission, at the first UK-EU summit.',
             'credit': 'Photo: Michael Peat / FCDO, CC BY 2.0'},
        ],
        'chiffres': [
            {'etiquette': 'Referendum of 23 June 2016', 'grand': '51.9%',
             'barres': [('Leave', '51.9%', 51.9, 'r'), ('Remain', '48.1%', 48.1, 'e')],
             'texte': ('A gap of about <strong>1.3 million</strong> votes: 17.4 million against 16.1 million.')},
            {'etiquette': 'Voting Remain, by age', 'grand': '73%',
             'barres': [('18-24', '73%', 73, 'r'), ('25-34', '62%', 62, 'e'), ('55-64', '43%', 43, 'e'),
                        ('65 and over', '40%', 40, 'e')],
             'texte': ('The young voted to <strong>remain</strong>, the oldest to leave.')},
            {'etiquette': 'Long-term cost, compared with remaining', 'grand': '-4%',
             'barres': [('Productivity', '-4%', 4, 'r'), ('Exports and imports', '-15%', 15, 'e')],
             'texte': ('Less trade means less <strong>competition</strong> and less investment.')},
            {'etiquette': 'Voting to rejoin, depending on the terms', 'grand': '56%',
             'barres': [('Rebate kept, no euro', '56%', 56, 'r'), ('Euro required, no rebate', '35%', 35, 'e')],
             'texte': ('With no terms specified, <strong>52%</strong> would vote to rejoin and 27% against '
                       '(November 2026).')},
        ],
        'dates_s': 'most recent first: when the link with Europe tightens, when it comes undone',
        'sens': {'v': '▲ The link tightens', 'r': '▼ The link comes undone'},
        'dates': [
            {'date': '7 Dec. 2026', 'sens': 'v', 'titre': 'MPs back Burnham',
             'texte': ('By <strong>397 votes to 116</strong>, they pass at second reading the bill that implements the '
                       'agreements with the EU.')},
            {'date': '31 Jan. 2020', 'sens': 'r', 'titre': 'The exit',
             'texte': ('At 11 pm London time, the UK leaves the Union after <strong>47 years</strong> of '
                       'membership.')},
            {'date': '29 Mar. 2017', 'sens': 'r', 'titre': 'Article 50 triggered',
             'texte': ('Theresa May starts the exit procedure: <strong>two years</strong> to negotiate the divorce.')},
            {'date': '23 Jan. 2013', 'sens': 'r', 'titre': 'Cameron’s promise',
             'texte': ('In his Bloomberg speech, he promises a <strong>referendum</strong> on staying in the EU.')},
            {'date': '1 Jan. 1973', 'sens': 'v', 'titre': 'Joining the EEC',
             'texte': ('Along with Ireland and Denmark, the UK joins the <strong>European Community</strong>.')},
        ],
        'article_resume': ('At the Labour conference, Andy Burnham said Brexit had done <strong>more harm than '
                           'good</strong> and no longer ruled out rejoining the Union one day.'),
        'sources': [
            {'date': '26 Nov. 2026',
             'texte': ('The bill implementing the agreements with the EU writes in the <strong>red lines</strong>: no free '
                       'movement, no single market, no customs union.')},
            {'date': '17 Nov. 2026',
             'texte': ('Depending on the terms of a return, the gap between yes and no ranges from <strong>+33 to -8 '
                       'points</strong>.')},
            {'date': '22 June 2026',
             'texte': ('Ten years after the vote, <strong>58%</strong> of voters think leaving was a mistake, 29% the '
                       'opposite.')},
        ],
    },
}
