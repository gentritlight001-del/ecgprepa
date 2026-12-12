"""Fiche express Royaume-Uni n° 28 : Le « levelling up » (décembre 2026).

Faite le 12 décembre 2026 (Premium). Périmètre : l'écart entre Londres et le reste du pays et les politiques pour le
réduire : loi sur les Special Areas (1934), « Northern Powerhouse » (2014), livre blanc du levelling up (2022), HS2 coupée
au nord de Birmingham (2023), plan « Pride in Place » (2025). Ne reprend rien de la fiche 02 (désindustrialisation),
de la fiche 03 (Thatcher, mineurs), de la fiche 08 (« mur rouge » de 2019), de la fiche 12 (identité anglaise), de la
fiche 23 (marche de Jarrow) ni de la fiche 27 (la City). Carte d'article : les élections locales de mai 2026.

Faits vérifiés le 12 décembre 2026 (recherche web, sources lues) :
- Citation : Boris Johnson, discours sur le levelling up, 15 juillet 2021 (transcription de gov.uk, lue) : « there is no
  intrinsic reason why one part of this country should be fated to decline or indeed fated to succeed ». Lieu (Coventry,
  UK Battery Industrialisation Centre) d'après la presse (ITV).
- Special Areas (Development and Improvement) Act 1934 : deux commissaires (Angleterre et pays de Galles, Écosse),
  2 millions de livres, Tyneside, Durham, Cumberland, pays de Galles du Sud (Wikipédia, Hansard). Team Valley (Gateshead) :
  chantier commencé en octobre 1936, financé par les Special Areas (Hansard 1937, Tyne and Wear Sitelines).
- Northern Powerhouse : discours de George Osborne, 23 juin 2014, Power Hall du musée des Sciences et de l'Industrie de
  Manchester (gov.uk, lu : « The cities of the north are individually strong, but collectively not strong enough », maire
  pour le Grand Manchester, ligne rapide Manchester-Leeds).
- Livre blanc du 2 février 2022 : 12 missions chiffrées pour 2030 (gov.uk) ; Institute for Government : 4 missions sur 12
  claires, ambitieuses et bien mesurées.
- NAO, 13 novembre 2023 : 10,6 Md£ annoncés (Towns Fund, Levelling Up Fund, UK Shared Prosperity Fund) ; environ 0,9 Md£
  dépensés en mars 2023 (New Statesman, d'après le NAO).
- HS2 : Rishi Sunak annule le tronçon Birmingham-Manchester le 4 octobre 2023 au congrès conservateur de Manchester ;
  36 Md£ réaffectés (« Network North »).
- 8 juillet 2024 : le ministère redevient le MHCLG, « levelling up » qualifié de slogan (presse, LabourList).
- Pride in Place : 25 septembre 2025, jusqu'à 5 Md£ sur dix ans, 339 quartiers (gov.uk).
- ONS, 23 septembre 2026 : PIB par habitant 2024, Londres 72 201 £, Nord-Est 29 957 £ (le plus bas) ; croissance réelle
  2024 : Nord-Est et Nord-Ouest +1,6 %, Londres +1,3 %.
- Ofsted, rapport annuel du 3 décembre 2026 : 61 % des écoles de Londres notées « solides » ou « exceptionnelles » pour
  l'inclusion, contre 32 % dans le reste de l'Angleterre ; 91 % des services de l'enfance de Londres bons ou excellents,
  contre la moitié dans le Nord-Ouest.
- Loi sur la décentralisation anglaise (English Devolution and Community Empowerment Act) : sanction royale le 29 avril
  2026 (gov.uk). Livre blanc sur la décentralisation : 16 décembre 2024 (gov.uk).
- Premiers maires de métropole : 4 mai 2017, six autorités (Bibliothèque de la Chambre des communes). Suppression des
  neuf agences de développement régional annoncée le 29 juin 2010 (gov.uk), fermées en mars 2012. Agences créées le
  1er avril 1999 (Hansard, CLES). Référendum du Nord-Est, 4 novembre 2004 : 77,9 % de non.
De mémoire (non revérifié) : les accords de décentralisation conditionnés à un maire élu (accord du Grand Manchester,
novembre 2014).
"""

FICHE = {
    'slug': 'le-levelling-up',
    'surligne': 'rgba(205,120,40,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/royaume-uni', 'pays': 'Royaume-Uni',
             'fil': 'Le « levelling up »',
             'titre_fr': 'Le « levelling up » · Civilisation anglophone',
             'titre_en': 'Levelling up · Civilisation anglophone',
             'description': ('Fiche express sur le « levelling up » et le fossé entre Londres et les régions : les '
                             'Special Areas de 1934, la « Northern Powerhouse », le livre blanc de 2022, la HS2 '
                             'coupée et le plan « Pride in Place ». En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '12% 50%'},
    'idees': [
        {'img': 'team', 'cadre': '50% 50%'},
        {'img': 'power', 'cadre': '50% 50%'},
        {'img': 'ministere', 'cadre': '60% 45%'},
        {'img': 'hs2', 'cadre': '45% 50%'},
        {'img': 'blackpool', 'cadre': '50% 60%'},
    ],
    'images': {
        'heros': 'images/levelling-ange-du-nord.webp',
        'team': 'images/levelling-team-valley.webp',
        'power': 'images/levelling-power-hall.webp',
        'ministere': 'images/levelling-ministere-wolverhampton.webp',
        'hs2': 'images/levelling-hs2-viaduc.webp',
        'blackpool': 'images/levelling-blackpool.webp',
        'article': '../../../../actualites/en/images/uk-local-elections-2026.webp',
    },
    'mots': [
        ('the North-South divide', 'le fossé Nord-Sud'),
        ('left-behind towns', 'les villes laissées pour compte'),
        ('to level up', 'mettre à niveau, rattraper'),
        ('regional inequality', 'les inégalités régionales'),
        ('a trading estate', 'une zone d’activités'),
        ('a metro mayor', 'un maire de métropole'),
        ('a devolution deal', 'un accord de décentralisation'),
        ('pork-barrel politics', 'le clientélisme électoral'),
        ('a flagship project', 'un projet phare'),
        ('a high street', 'une rue commerçante'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/uk-local-elections-2026.html',
        'img': 'article',
        'alt': 'Les élections locales de mai 2026 au Royaume-Uni',
        'meta': 'Royaume-Uni · mai 2026',
        'titre': 'Séisme électoral au Royaume-Uni : Reform UK en tête, Labour en crise',
    },
    'sources': [
        {'org': 'Ofsted', 'fond': '#f3e8f6', 'coul': '#6b2d7a',
         'liens': [('https://www.gov.uk/government/news/ofsted-annual-report-inequality-of-opportunity-disengagement-and-illegal-provision-holding-some-children-back',
                    'Ofsted: annual report 2025/26')]},
        {'org': 'ONS', 'fond': '#e6eef9', 'coul': '#1f4e96',
         'liens': [('https://www.ons.gov.uk/economy/grossdomesticproductgdp/bulletins/regionaleconomicactivitybygrossdomesticproductuk/1998to2024',
                    'ONS: regional GDP, 1998 to 2024')]},
        {'org': 'MHCLG', 'fond': '#e6f3ef', 'coul': '#16674f',
         'liens': [('https://www.gov.uk/government/news/english-devolution-bill-receives-royal-assent',
                    'MHCLG: English Devolution Bill receives Royal Assent')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'Royaume-Uni · Fiche 28 · à lire en 5 minutes',
        'maj': '12 décembre 2026',
        'titre_h1': 'Le « levelling<br>up »',
        'intro': ('« Level up », c’est mettre à niveau. Le mot désigne la promesse de réduire l’écart entre '
                  '<strong>Londres et le Sud-Est</strong>, riches, et le reste du pays, surtout les anciennes '
                  'régions industrielles du Nord et des Midlands. Peu de pays développés sont aussi '
                  '<strong>déséquilibrés</strong> : l’endroit où l’on naît pèse sur les revenus, la santé et les '
                  'études, et nourrit le sentiment d’être <strong>oublié par Westminster</strong>.'),
        'citation': ('« … il n’y a aucune raison profonde pour qu’une partie de ce pays soit condamnée au déclin, ou '
                     'au contraire au <span style="white-space:nowrap">succès. »</span>'),
        'citation_src': ('Boris Johnson, Premier ministre, discours sur le levelling up, Coventry, '
                         '15 juillet 2021 (traduit)'),
        'heros_alt': ('La grande sculpture d’acier rouillé de l’Ange du Nord, aux bras en forme d’ailes d’avion, sur '
                      'une colline herbeuse sous un ciel bleu'),
        'heros_legende': ('Gateshead, août 2010 : l’Ange du Nord, sculpture d’Antony Gormley devenue le symbole du '
                          'Nord-Est.'),
        'heros_credit': 'Photo : saw2th, CC BY-SA 2.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1934', 'repere': 'La loi sur les « Special Areas »',
             'titre': 'Le fossé entre Londres et les vieilles régions industrielles est ancien.',
             'texte': ('Pendant la crise, le chômage écrase les bassins du charbon et des chantiers navals. L’État '
                       'confie <strong>2 millions de livres</strong> à deux commissaires pour ces « zones '
                       'spéciales » : c’est la <strong>première politique régionale</strong>. Depuis, chaque '
                       'gouvernement a eu son plan.'),
             'legende': 'Gateshead, octobre 2011 : la zone d’activités de Team Valley, aménagée à partir de 1936 avec l’argent des Special Areas.',
             'credit': 'Photo : wfmillar, CC BY-SA 2.0, via Wikimedia Commons (Geograph)'},
            {'annee': '2014', 'repere': '23 juin · La « Northern Powerhouse »',
             'titre': 'Pour rattraper Londres, les villes du Nord doivent faire bloc.',
             'texte': ('George Osborne veut relier Manchester, Leeds, Liverpool ou Sheffield par des '
                       '<strong>trains rapides</strong> pour en faire une seule grande métropole. En échange d’un '
                       '<strong>maire élu</strong>, les villes reçoivent des pouvoirs sur les transports, le logement '
                       'ou la formation.'),
             'legende': 'Manchester, juillet 2012 : la Power Hall du musée des Sciences et de l’Industrie, où George Osborne a lancé la « Northern Powerhouse ».',
             'credit': 'Photo : David Dixon, CC BY-SA 2.0, via Wikimedia Commons (Geograph)'},
            {'annee': '2022', 'repere': '2 février · Le livre blanc du levelling up',
             'titre': 'Le « levelling up » fixe de grands objectifs, mais l’argent arrive au compte-gouttes.',
             'texte': ('Élu en promettant de « mettre à niveau » les régions oubliées, Boris Johnson fixe '
                       '<strong>12 missions pour 2030</strong> : salaires, transports, santé, écoles. Mais l’argent '
                       'passe par des <strong>appels à projets</strong> où les villes se font concurrence, et les '
                       'chantiers prennent du retard.'),
             'legende': 'Wolverhampton, janvier 2024 : l’enseigne du ministère du Levelling Up, installé en partie hors de Londres.',
             'credit': 'Photo : Rwendland, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2023', 'repere': '4 octobre · La HS2 s’arrête à Birmingham',
             'titre': 'Les grands projets du Nord sont les premiers sacrifiés.',
             'texte': ('Face à l’explosion des coûts, Rishi Sunak annule la <strong>ligne à grande vitesse</strong> '
                       'entre Birmingham et Manchester, à Manchester même. L’argent ira à des projets plus '
                       'modestes : le Nord y voit la preuve que <strong>Londres passe toujours en premier</strong>.'),
             'legende': 'Colne Valley, à l’ouest de Londres, janvier 2023 : le chantier du viaduc de la HS2, sur le tronçon Londres-Birmingham, maintenu.',
             'credit': 'Photo : OtisVR, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '25 septembre · Le plan « Pride in Place »',
             'titre': 'Le mot disparaît, la question des villes oubliées demeure.',
             'texte': ('En 2024, les travaillistes rayent « levelling up » du nom du ministère : un simple '
                       '<strong>slogan</strong>. Mais face à la poussée de Reform UK, ils lancent un plan de '
                       '<strong>5 milliards de livres</strong> sur dix ans pour 339 quartiers délaissés : rues '
                       'commerçantes, parcs, lieux de rencontre.'),
             'legende': 'Blackpool, février 2010 : une rangée de commerces fatigués au sud du centre-ville, dont un fermé.',
             'credit': 'Photo : Mark Nightingale, CC BY-SA 2.0, via Wikimedia Commons (Geograph)'},
        ],
        'chiffres': [
            {'etiquette': 'PIB par habitant (2024)', 'grand': '2,4 fois',
             'barres': [('Londres', '72 201 £', 72201, 'r'), ('Nord-Est', '29 957 £', 29957, 'e')],
             'texte': ('Londres produit <strong>2,4 fois plus</strong> par habitant que la région la plus pauvre du pays.')},
            {'etiquette': 'Fonds du levelling up (mars 2023)', 'grand': '0,9 Md£',
             'barres': [('Annoncés', '10,6 Md£', 10.6, 'e'), ('Dépensés', '0,9 Md£', 0.9, 'r')],
             'texte': ('À peine <strong>un dixième</strong> de l’argent promis aux villes avait été dépensé.')},
            {'etiquette': 'Missions du livre blanc jugées solides', 'grand': '4 sur 12',
             'barres': [('Au total', '12', 12, 'e'), ('Claires et ambitieuses', '4', 4, 'r')],
             'texte': ('La plupart des objectifs étaient <strong>flous ou trop modestes</strong> pour changer grand-chose.')},
            {'etiquette': 'Écoles bien notées pour l’inclusion (2025-2026)', 'grand': '61 %',
             'barres': [('Londres', '61 %', 61, 'r'), ('Reste de l’Angleterre', '32 %', 32, 'e')],
             'texte': ('Les écoles de Londres font <strong>deux fois mieux</strong> pour les élèves défavorisés ou handicapés.')},
        ],
        'dates_s': 'la plus récente en premier : quand le pouvoir descend vers les régions, quand il remonte à Londres',
        'sens': {'v': '▲ Les régions gagnent du pouvoir', 'r': '▼ Le pouvoir remonte à Londres'},
        'dates': [
            {'date': '16 déc. 2024', 'sens': 'v', 'titre': 'Le livre blanc sur la décentralisation',
             'texte': ('Le gouvernement veut des <strong>autorités régionales</strong>, avec un maire, dans toute l’Angleterre.')},
            {'date': '4 mai 2017', 'sens': 'v', 'titre': 'Les premiers maires de métropole',
             'texte': ('Six grandes régions urbaines, dont Manchester, <strong>élisent un maire</strong>.')},
            {'date': '29 juin 2010', 'sens': 'r', 'titre': 'La fin des agences régionales',
             'texte': ('Le gouvernement Cameron annonce la <strong>suppression des neuf agences</strong> de développement régional.')},
            {'date': '4 nov. 2004', 'sens': 'r', 'titre': 'Le Nord-Est dit non',
             'texte': ('78 % des électeurs refusent une assemblée élue : <strong>les assemblées régionales</strong> anglaises sont enterrées.')},
            {'date': '1er avr. 1999', 'sens': 'v', 'titre': 'Les agences de développement régional',
             'texte': ('Huit agences sont créées pour <strong>soutenir l’économie</strong> des régions anglaises.')},
        ],
        'article_resume': ('Le 7 mai 2026, <strong>Reform UK</strong> conquiert plus de 1 400 sièges de conseillers en '
                           'Angleterre et le Labour en perd plus de 1 100, ce qui ouvre une crise autour de Keir '
                           'Starmer.'),
        'sources': [
            {'date': '3 déc. 2026',
             'texte': ('Les services de l’enfance sont <strong>bons ou excellents</strong> dans 91 % des collectivités '
                       'de Londres, contre la moitié dans le Nord-Ouest.')},
            {'date': '23 sept. 2026',
             'texte': ('En 2024, le Nord-Est et le Nord-Ouest ont connu la <strong>plus forte croissance</strong> '
                       '(+1,6 %), devant Londres (+1,3 %).')},
            {'date': '29 avr. 2026',
             'texte': ('La loi sur la décentralisation anglaise donne aux <strong>maires élus</strong> plus de '
                       'pouvoirs sur les transports et l’urbanisme.')},
        ],
    },
    'en': {
        'ligne': 'United Kingdom · Fiche 28 · 5-minute read',
        'maj': '12 December 2026',
        'titre_h1': 'Levelling<br>up',
        'intro': ('To “level up” is to bring up to the same level. The phrase stands for the promise to close the gap '
                  'between <strong>London and the South East</strong>, which are rich, and the rest of the country, '
                  'above all the old industrial regions of the North and the Midlands. Few developed countries are so '
                  '<strong>unbalanced</strong>: where you are born shapes your income, your health and your '
                  'education, and feeds the feeling of being <strong>forgotten by Westminster</strong>.'),
        'citation': ('“… there is no intrinsic reason why one part of this country should be fated to decline or '
                     'indeed fated to <span style="white-space:nowrap">succeed.”</span>'),
        'citation_src': 'Boris Johnson, Prime Minister, levelling up speech, Coventry, 15 July 2021',
        'heros_alt': ('The huge rusted steel sculpture of the Angel of the North, with arms shaped like aircraft '
                      'wings, on a grassy hill under a blue sky'),
        'heros_legende': ('Gateshead, August 2010: the Angel of the North, Antony Gormley’s sculpture, which has '
                          'become the symbol of the North East.'),
        'heros_credit': 'Photo: saw2th, CC BY-SA 2.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1934', 'repere': 'The Special Areas Act',
             'titre': 'The gap between London and the old industrial regions is nothing new.',
             'texte': ('During the Depression, unemployment crushed the coalfields and shipbuilding towns. The state '
                       'gave <strong>£2 million</strong> to two commissioners for these “special areas”: it was the '
                       '<strong>first regional policy</strong>. Every government since has had its own plan.'),
             'legende': 'Gateshead, October 2011: the Team Valley Trading Estate, built from 1936 with Special Areas money.',
             'credit': 'Photo: wfmillar, CC BY-SA 2.0, via Wikimedia Commons (Geograph)'},
            {'annee': '2014', 'repere': '23 June · The Northern Powerhouse',
             'titre': 'To catch up with London, the cities of the North must join forces.',
             'texte': ('George Osborne wanted to link Manchester, Leeds, Liverpool or Sheffield with <strong>fast '
                       'trains</strong> to turn them into a single great metropolis. In exchange for an '
                       '<strong>elected mayor</strong>, cities were given powers over transport, housing or skills.'),
             'legende': 'Manchester, July 2012: the Power Hall of the Museum of Science and Industry, where George Osborne launched the Northern Powerhouse.',
             'credit': 'Photo: David Dixon, CC BY-SA 2.0, via Wikimedia Commons (Geograph)'},
            {'annee': '2022', 'repere': '2 February · The Levelling Up White Paper',
             'titre': 'Levelling up set grand goals, but the money only trickled in.',
             'texte': ('Elected on a promise to “level up” forgotten regions, Boris Johnson set <strong>12 missions '
                       'for 2030</strong>: pay, transport, health, schools. But the money went through '
                       '<strong>competitive bids</strong> in which towns fought each other, and projects fell '
                       'behind schedule.'),
             'legende': 'Wolverhampton, January 2024: the sign of the Department for Levelling Up, partly based outside London.',
             'credit': 'Photo: Rwendland, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2023', 'repere': '4 October · HS2 stops at Birmingham',
             'titre': 'The North’s big projects are the first to be sacrificed.',
             'texte': ('Faced with soaring costs, Rishi Sunak scrapped the <strong>high-speed line</strong> between '
                       'Birmingham and Manchester, in Manchester itself. The money would go to smaller projects: '
                       'the North saw it as proof that <strong>London always comes first</strong>.'),
             'legende': 'Colne Valley, west of London, January 2023: building the HS2 viaduct on the London to Birmingham section, which was kept.',
             'credit': 'Photo: OtisVR, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '25 September · Pride in Place',
             'titre': 'The phrase is gone, but the question of forgotten towns remains.',
             'texte': ('In 2024, Labour struck “levelling up” from the department’s name: a mere '
                       '<strong>slogan</strong>. But as Reform UK surged, it launched a <strong>£5 billion</strong> '
                       'ten-year plan for 339 neglected neighbourhoods: high streets, parks, places to meet.'),
             'legende': 'Blackpool, February 2010: a row of run-down shops south of the town centre, one of them closed.',
             'credit': 'Photo: Mark Nightingale, CC BY-SA 2.0, via Wikimedia Commons (Geograph)'},
        ],
        'chiffres': [
            {'etiquette': 'GDP per head (2024)', 'grand': '2.4 times',
             'barres': [('London', '£72,201', 72201, 'r'), ('North East', '£29,957', 29957, 'e')],
             'texte': ('London produces <strong>2.4 times more</strong> per head than the country’s poorest region.')},
            {'etiquette': 'Levelling up funds (March 2023)', 'grand': '£0.9bn',
             'barres': [('Announced', '£10.6bn', 10.6, 'e'), ('Spent', '£0.9bn', 0.9, 'r')],
             'texte': ('Barely <strong>a tenth</strong> of the money promised to towns had been spent.')},
            {'etiquette': 'White Paper missions judged sound', 'grand': '4 of 12',
             'barres': [('In total', '12', 12, 'e'), ('Clear and ambitious', '4', 4, 'r')],
             'texte': ('Most targets were <strong>vague or too modest</strong> to change much.')},
            {'etiquette': 'Schools rated well for inclusion (2025-26)', 'grand': '61%',
             'barres': [('London', '61%', 61, 'r'), ('Rest of England', '32%', 32, 'e')],
             'texte': ('London’s schools do <strong>twice as well</strong> for disadvantaged or disabled pupils.')},
        ],
        'dates_s': 'most recent first: when power moves down to the regions, when it goes back to London',
        'sens': {'v': '▲ The regions gain power', 'r': '▼ Power goes back to London'},
        'dates': [
            {'date': '16 Dec. 2024', 'sens': 'v', 'titre': 'The English Devolution White Paper',
             'texte': ('The government wants <strong>strategic authorities</strong>, with a mayor, across England.')},
            {'date': '4 May 2017', 'sens': 'v', 'titre': 'The first metro mayors',
             'texte': ('Six city regions, including Manchester, <strong>elect a mayor</strong>.')},
            {'date': '29 June 2010', 'sens': 'r', 'titre': 'The end of the regional agencies',
             'texte': ('The Cameron government announces the <strong>abolition of the nine</strong> regional development agencies.')},
            {'date': '4 Nov. 2004', 'sens': 'r', 'titre': 'The North East says no',
             'texte': ('78% of voters reject an elected assembly: <strong>regional assemblies</strong> in England are buried.')},
            {'date': '1 Apr. 1999', 'sens': 'v', 'titre': 'Regional development agencies',
             'texte': ('Eight agencies are set up to <strong>support the economy</strong> of the English regions.')},
        ],
        'article_resume': ('On 7 May 2026, <strong>Reform UK</strong> won more than 1,400 council seats in England '
                           'and Labour lost more than 1,100, sparking a crisis around Keir Starmer.'),
        'sources': [
            {'date': '3 Dec. 2026',
             'texte': ('Children’s services are rated <strong>good or outstanding</strong> in 91% of London councils, '
                       'against half in the North West.')},
            {'date': '23 Sept. 2026',
             'texte': ('In 2024, the North East and the North West saw the <strong>fastest growth</strong> '
                       '(+1.6%), ahead of London (+1.3%).')},
            {'date': '29 Apr. 2026',
             'texte': ('The English Devolution Act gives <strong>elected mayors</strong> more powers over transport '
                       'and planning.')},
        ],
    },
}
