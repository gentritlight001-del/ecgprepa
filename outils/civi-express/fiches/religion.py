"""Fiche express États-Unis n° 16 : La religion et la politique (décembre 2026).

Faite le 7 décembre 2026. Ne reprend ni la Constitution et le Bill of Rights (fiche 07), ni l'avortement (fiche 25, à venir),
ni la guerre culturelle (fiche 33, à venir), ni la polarisation (fiche 15) : ici, la place de la foi dans la vie politique.

Faits vérifiés le 7 décembre 2026 (recherche web) :
- Discours de John F. Kennedy à la Greater Houston Ministerial Association, Rice Hotel, Houston, 12 septembre 1960 :
  « I believe in an America where the separation of church and state is absolute » (JFK Library, transcriptions).
- Eisenhower signe l'ajout de « under God » au serment d'allégeance le 14 juin 1954 (Flag Day).
- « In God We Trust » devise nationale : loi du 30 juillet 1956 (Public Law 84-851).
- Reagan, National Affairs Briefing, Dallas, 22 août 1980 : « I know you can't endorse me, but I want you to know that I
  endorse you ».
- Décret 14205 du 7 février 2025 : bureau de la foi à la Maison-Blanche, confié à Paula White, annoncé la veille au National
  Prayer Breakfast ; décret du 6 février 2025 sur les « préjugés antichrétiens ».
- Pew, Religious Landscape Study, 26 février 2025 : 62 % de chrétiens (78 % en 2007), 29 % sans religion.
- Pew (électeurs validés, juin 2025) : 81 % des évangéliques blancs ont voté Trump en 2024 ; 28 % des sans-religion.
  D'autres enquêtes donnent 83 % (Washington University) ou 85 % (PRRI).
- Pew, « Faith on the Hill », 2 janvier 2025 : 87 % des membres du Congrès se disent chrétiens, contre 62 % des adultes.
- Pew, 14 mai 2026 (enquête du 6 au 12 avril 2026) : 17 % veulent faire du christianisme la religion officielle (13 % en 2024),
  27 % des républicains ; 37 % pensent que la religion gagne en influence, record depuis 2002 ; 79 % refusent que les lieux de
  culte soutiennent des candidats.
- Cour d'appel du 5e circuit réunie en formation plénière, 21 avril 2026 : loi texane SB 10 sur les Dix Commandements validée
  par 9 voix contre 8 ; recours des familles devant la Cour suprême en août 2026 (PBS).
- Religion News Service, 14 octobre 2026 : 73 % des électeurs évangéliques blancs comptaient voter républicain aux midterms.
- Article du site : Mamdani et la taxation des riches (mai 2026), premier maire musulman de New York.
De mémoire (non revérifié en ligne) : lettre de Jefferson aux baptistes de Danbury, 1er janvier 1802 ; Robert Bellah et la
« religion civile » (1967) ; Moral Majority fondée en 1979 ; Kennedy v. Bremerton, 27 juin 2022, 6 voix contre 3 ; Van Orden v.
Perry et McCreary County, 27 juin 2005 ; Engel v. Vitale, 25 juin 1962 ; procès Scopes, verdict du 21 juillet 1925, amende de
100 dollars ; 16 % de sans-religion en 2007.
Photo Reagan-Falwell : bibliothèque Reagan, rouleau C13442, 15 mars 1983.
Liens des sources (RNS, PBS, Pew) non testables depuis la session (sites bloqués), pris dans les résultats de recherche. Vidéo
PBS NewsHour vérifiée par oEmbed.
"""

FICHE = {
    'slug': 'la-religion-et-la-politique',
    'surligne': 'rgba(120,70,190,.18)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'La religion et la politique',
             'titre_fr': 'La religion et la politique · Civilisation anglophone',
             'titre_en': 'Religion and politics · Civilisation anglophone',
             'description': ('Fiche express sur la religion et la politique aux États-Unis : le mur de séparation, la religion '
                             'civile, la droite religieuse, le fossé de Dieu dans les urnes et le nationalisme chrétien. '
                             'En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 40%'},
    'idees': [
        {'img': 'amendement', 'cadre': '50% 70%'},
        {'img': 'serment', 'cadre': '45% 55%'},
        {'img': 'falwell', 'cadre': '50% 40%'},
        {'img': 'eglise', 'cadre': '50% 8%'},
        {'img': 'priere', 'cadre': '58% 50%'},
    ],
    'images': {
        'heros': 'images/relig-heros.webp',
        'amendement': 'images/relig-premier-amendement.webp',
        'serment': 'images/relig-serment-meeting.webp',
        'falwell': 'images/relig-reagan-falwell.webp',
        'eglise': 'images/relig-eglise-a-vendre.webp',
        'priere': 'images/relig-prayer-breakfast-2025.webp',
        'article': '../../../../actualites/en/images/mamdani-taxation-riches-2026.webp',
    },
    'mots': [
        ('the separation of church and state', 'la séparation de l’Église et de l’État'),
        ('the Establishment Clause', 'la clause qui interdit une religion officielle'),
        ('religious freedom', 'la liberté religieuse'),
        ('civil religion', 'la religion civile'),
        ('an evangelical', 'un évangélique'),
        ('the religious right', 'la droite religieuse'),
        ('a churchgoer', 'un pratiquant'),
        ('the “nones”', 'les sans-religion'),
        ('Christian nationalism', 'le nationalisme chrétien'),
        ('school prayer', 'la prière à l’école'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/mamdani-taxation-riches-2026.html',
        'img': 'article',
        'alt': 'Zohran Mamdani devant 220 Central Park South',
        'meta': 'États-Unis · mai 2026',
        'titre': 'Mamdani et la taxation des riches : New York teste le socialisme démocratique',
    },
    'sources': [
        {'org': 'Religion News Service', 'fond': '#efe8f8', 'coul': '#6a3fa0',
         'liens': [('https://religionnews.com/2026/10/14/pew-midterm-report-religious-voters-worry-about-economy-evangelicals-stick-with-gop/',
                    'RNS : Evangelicals stick with the GOP')]},
        {'org': 'PBS NewsHour', 'fond': '#e6edf9', 'coul': '#1f4e96',
         'liens': [('https://www.pbs.org/newshour/nation/supreme-court-asked-to-review-texas-law-requiring-the-ten-commandments-in-public-schools',
                    'PBS : Ten Commandments law sent to the Supreme Court'),
                   ('https://youtu.be/uiO6TxtGxbA', '▶ PBS NewsHour : Why Trump’s evangelical coalition could be fraying')]},
        {'org': 'Pew Research', 'fond': '#fdeee6', 'coul': '#b4471a',
         'liens': [('https://www.pewresearch.org/religion/2026/05/14/how-americans-feel-about-religions-influence-in-government-and-public-life/',
                    'Pew : Religion’s influence in public life')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 16 · à lire en 5 minutes',
        'maj': '7 décembre 2026',
        'titre_h1': 'La religion<br>et la politique',
        'intro': ('Aux États-Unis, la Constitution interdit toute <strong>religion officielle</strong>, mais Dieu est partout dans '
                  'la vie publique : prières d’investiture, « God bless America » en fin de discours, candidats qui parlent '
                  'de leur foi. Le pays reste l’un des plus <strong>croyants</strong> des pays riches, et la religion pèse sur '
                  'l’école ou l’avortement. Elle est devenue une <strong>ligne de partage</strong> entre les deux camps.'),
        'citation': ('« Je crois en une Amérique où la séparation de l’Église et de l’État est '
                     '<span style="white-space:nowrap">absolue. »</span>'),
        'citation_src': ('John F. Kennedy, candidat catholique à la présidence, discours aux pasteurs protestants de Houston, '
                         '12 septembre 1960 (« I believe in an America where the separation of church and state is absolute », '
                         'traduit)'),
        'heros_alt': 'Un monument de granit en forme de tables de la Loi, gravé des Dix Commandements, sur une pelouse',
        'heros_legende': 'Austin (Texas), 30 août 2018 : le monument des Dix Commandements offert en 1961 par une association, sur les terrains du Capitole de l’État.',
        'heros_credit': 'Photo : Another Believer, CC BY-SA 4.0',
        'idees': [
            {'annee': '1802', 'repere': '1er janv. · Le « mur de séparation » de Jefferson',
             'titre': 'Pas de religion d’État, mais une foi libre : la séparation protège autant les Églises que l’État.',
             'texte': ('Le <strong>premier amendement</strong> interdit au Congrès d’établir une religion officielle et garantit '
                       'le libre exercice des cultes. En 1802, Jefferson parle d’un « <strong>mur de séparation</strong> ». '
                       'À la différence de la laïcité française, ce mur protège d’abord les Églises : sans religion d’État, '
                       'elles se multiplient et se font <strong>concurrence</strong>.'),
             'legende': 'Washington, 22 septembre 2013 : le texte du premier amendement gravé sur la façade du Newseum, musée de la presse aujourd’hui fermé.',
             'credit': 'Photo : Smuconlaw, CC BY-SA 4.0'},
            {'annee': '1954', 'repere': '14 juin · « Under God » entre dans le serment',
             'titre': 'Une « religion civile » soude la nation autour de Dieu et du drapeau.',
             'texte': ('Le sociologue Robert Bellah parle de <strong>religion civile</strong> : un Dieu sans Église précise, '
                       'invoqué par tous les présidents. En pleine guerre froide, l’Amérique croyante se pose face à l’URSS '
                       '<strong>athée</strong> : en 1954, Eisenhower ajoute « under God » au <strong>serment au drapeau</strong> '
                       'que les élèves récitent chaque matin.'),
             'legende': 'Merrimack (New Hampshire), 4 juin 2019 : à un meeting de Joe Biden, deux enfants récitent le serment d’allégeance devant le drapeau.',
             'credit': 'Photo : Marc Nozell, CC BY 2.0'},
            {'annee': '1980', 'repere': '22 août · Reagan devant les pasteurs de Dallas',
             'titre': 'Depuis 1980, la droite religieuse fait des évangéliques blancs la base du Parti républicain.',
             'texte': ('En 1979, le pasteur Jerry Falwell fonde la <strong>Moral Majority</strong> contre l’avortement et la fin '
                       'de la prière à l’école. En 1980, Reagan lance aux pasteurs : « Vous ne pouvez pas me soutenir, mais moi, '
                       'je vous soutiens. » Depuis, les <strong>évangéliques blancs</strong> votent massivement '
                       '<strong>républicain</strong>.'),
             'legende': 'Washington, 15 mars 1983 : dans le Bureau ovale, Ronald Reagan reçoit le pasteur Jerry Falwell, fondateur de la Moral Majority.',
             'credit': 'Photo : Maison-Blanche / bibliothèque Reagan, domaine public'},
            {'annee': '2024', 'repere': '5 nov. · Le « fossé de Dieu » dans les urnes',
             'titre': 'La foi est devenue une ligne de fracture : les pratiquants votent à droite, les sans-religion à gauche.',
             'texte': ('Plus un Américain va à l’église, plus il a de chances de voter républicain : c’est le « <strong>God '
                       'gap</strong> ». En face, les « <strong>nones</strong> », sans religion, sont le groupe qui grandit le '
                       'plus, surtout chez les jeunes, et votent surtout démocrate. Dans bien des villes, des églises vidées '
                       'sont <strong>vendues</strong>.'),
             'legende': 'Columbus (Ohio), 2006 : un panneau « À vendre » devant la First Baptist Church.',
             'credit': 'Photo : RCallender, domaine public'},
            {'annee': '2025', 'repere': '7 févr. · Un bureau de la foi à la Maison-Blanche',
             'titre': 'Le nationalisme chrétien fait de la foi une identité politique, jusqu’au sommet de l’État.',
             'texte': ('Pour le <strong>nationalisme chrétien</strong>, les États-Unis sont une nation chrétienne, et leurs lois '
                       'doivent le refléter. De retour au pouvoir, Donald Trump crée en 2025 un <strong>bureau de la '
                       'foi</strong> à la Maison-Blanche, confié à une pasteure. Ses adversaires y voient une brèche dans le '
                       '<strong>mur de séparation</strong>.'),
             'legende': 'Washington, 6 février 2025 : Donald Trump au National Prayer Breakfast, le petit-déjeuner de prière où il annonce ce bureau.',
             'credit': 'Photo : Molly Riley / Maison-Blanche, domaine public'},
        ],
        'chiffres': [
            {'etiquette': 'Adultes américains sans religion', 'grand': '29 %',
             'barres': [('2007', '16 %', 16, 'e'), ('2024', '29 %', 29, 'r')],
             'texte': ('Les chrétiens passent de 78 % à 62 % : l’Amérique reste croyante, mais se '
                       '<strong>sécularise</strong>.')},
            {'etiquette': 'Électeurs qui ont voté Trump en 2024', 'grand': '81 %',
             'barres': [('Évangéliques blancs', '81 %', 81, 'r'), ('Sans religion', '28 %', 28, 'e')],
             'texte': ('Les deux groupes votent presque à l’inverse : la <strong>foi</strong> trace une frontière entre les '
                       'partis.')},
            {'etiquette': 'Part de chrétiens (2025)', 'grand': '87 %',
             'barres': [('Congrès', '87 %', 87, 'r'), ('Adultes', '62 %', 62, 'e')],
             'texte': ('Le Congrès est bien plus <strong>chrétien</strong> que le pays : les sans-religion y sont presque '
                       'absents.')},
            {'etiquette': 'Pour un christianisme religion officielle', 'grand': '17 %',
             'barres': [('2024', '13 %', 13, 'e'), ('2026', '17 %', 17, 'r')],
             'texte': ('Chez les républicains, c’est 27 % : une idée longtemps <strong>marginale</strong> qui gagne du '
                       'terrain.')},
        ],
        'dates_s': 'la plus récente en premier : quand la religion avance dans l’espace public, et quand le mur de séparation se renforce',
        'sens': {'v': '▲ La religion avance', 'r': '▼ Le mur se renforce'},
        'dates': [
            {'date': '21 avr. 2026', 'sens': 'v', 'titre': 'Les Dix Commandements en classe',
             'texte': ('Par 9 voix contre 8, une cour d’appel fédérale valide la loi du <strong>Texas</strong> qui impose les '
                       'Dix Commandements dans chaque classe ; la <strong>Cour suprême</strong> est saisie.')},
            {'date': '27 juin 2022', 'sens': 'v', 'titre': 'Un entraîneur peut prier sur le terrain',
             'texte': ('Dans <strong>Kennedy v. Bremerton</strong>, la Cour suprême donne raison à un entraîneur de lycée écarté '
                       'pour avoir <strong>prié</strong> sur le terrain après les matchs.')},
            {'date': '27 juin 2005', 'sens': 'v', 'titre': 'Le monument d’Austin peut rester',
             'texte': ('La Cour suprême juge <strong>conforme</strong> le monument des Dix Commandements d’Austin, mais condamne '
                       'ceux affichés dans des <strong>tribunaux</strong> du Kentucky.')},
            {'date': '25 juin 1962', 'sens': 'r', 'titre': 'Fin de la prière officielle à l’école',
             'texte': ('Dans <strong>Engel v. Vitale</strong>, la Cour suprême interdit la prière rédigée par l’État de New York '
                       'et récitée dans les <strong>écoles publiques</strong>.')},
            {'date': '21 juil. 1925', 'sens': 'v', 'titre': 'Le « procès du singe »',
             'texte': ('Au Tennessee, le professeur John <strong>Scopes</strong> est condamné à 100 dollars d’amende pour avoir '
                       'enseigné l’<strong>évolution</strong>, interdite par une loi de l’État.')},
        ],
        'article_resume': ('Le 1er janvier 2026, <strong>Zohran Mamdani</strong> devient le premier maire musulman de New York ; '
                           'socialiste démocrate, il veut <strong>taxer les ultra-riches</strong> pour rendre la ville '
                           'abordable.'),
        'sources': [
            {'date': '14 oct. 2026',
             'texte': ('Avant les midterms, 73 % des électeurs <strong>évangéliques blancs</strong> comptent voter républicain, '
                       'même si l’<strong>économie</strong> les inquiète.')},
            {'date': 'août 2026',
             'texte': ('Des familles demandent à la <strong>Cour suprême</strong> d’examiner la loi texane qui affiche les '
                       '<strong>Dix Commandements</strong> à l’école.')},
            {'date': '14 mai 2026',
             'texte': ('37 % des Américains pensent que la religion <strong>gagne en influence</strong>, un record depuis 2002 ; '
                       '79 % refusent que les églises <strong>soutiennent</strong> des candidats.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 16 · 5-minute read',
        'maj': '7 December 2026',
        'titre_h1': 'Religion<br>and politics',
        'intro': ('In the United States, the Constitution bans any <strong>official religion</strong>, yet God is everywhere in '
                  'public life: inaugural prayers, “God bless America” to close speeches, candidates talking about their '
                  'faith. The country remains one of the most <strong>religious</strong> rich nations, and faith weighs on '
                  'schools and abortion. It has become a <strong>dividing line</strong> between the two camps.'),
        'citation': ('“I believe in an America where the separation of church and state is '
                     '<span style="white-space:nowrap">absolute.”</span>'),
        'citation_src': ('John F. Kennedy, Catholic presidential candidate, address to the Greater Houston Ministerial '
                         'Association, 12 September 1960'),
        'heros_alt': 'A granite monument shaped like the tablets of the Law, engraved with the Ten Commandments, on a lawn',
        'heros_legende': 'Austin, Texas, 30 August 2018: the Ten Commandments monument donated in 1961 by a civic group, on the grounds of the State Capitol.',
        'heros_credit': 'Photo: Another Believer, CC BY-SA 4.0',
        'idees': [
            {'annee': '1802', 'repere': '1 Jan · Jefferson’s “wall of separation”',
             'titre': 'No state church, but free faith: separation protects the churches as much as the state.',
             'texte': ('The <strong>First Amendment</strong> bars Congress from establishing an official religion and protects '
                       'the free exercise of faith. In 1802, Jefferson spoke of a “<strong>wall of separation</strong>”. '
                       'Unlike French laïcité, this wall protects the churches first: with no state church, they multiply and '
                       '<strong>compete</strong>.'),
             'legende': 'Washington, 22 September 2013: the text of the First Amendment carved on the façade of the Newseum, a news museum now closed.',
             'credit': 'Photo: Smuconlaw, CC BY-SA 4.0'},
            {'annee': '1954', 'repere': '14 June · “Under God” enters the Pledge',
             'titre': 'A “civil religion” binds the nation together around God and the flag.',
             'texte': ('Sociologist Robert Bellah called it <strong>civil religion</strong>: a God with no particular church, '
                       'invoked by every president. In the Cold War, religious America defined itself against the '
                       '<strong>atheist</strong> USSR: in 1954, Eisenhower added “under God” to the <strong>Pledge of '
                       'Allegiance</strong> that pupils recite every morning.'),
             'legende': 'Merrimack, New Hampshire, 4 June 2019: at a Joe Biden campaign event, two children recite the Pledge of Allegiance by the flag.',
             'credit': 'Photo: Marc Nozell, CC BY 2.0'},
            {'annee': '1980', 'repere': '22 Aug · Reagan addresses pastors in Dallas',
             'titre': 'Since 1980, the religious right has made white evangelicals the base of the Republican Party.',
             'texte': ('In 1979, pastor Jerry Falwell founded the <strong>Moral Majority</strong> against abortion and the end of '
                       'school prayer. In 1980, Reagan told pastors: “I know you can’t endorse me, but I want you to know that I '
                       'endorse you.” Since then, <strong>white evangelicals</strong> have voted overwhelmingly '
                       '<strong>Republican</strong>.'),
             'legende': 'Washington, 15 March 1983: in the Oval Office, Ronald Reagan meets pastor Jerry Falwell, founder of the Moral Majority.',
             'credit': 'Photo: White House / Reagan Library, public domain'},
            {'annee': '2024', 'repere': '5 Nov · The “God gap” at the polls',
             'titre': 'Faith has become a fault line: churchgoers vote right, the nonreligious vote left.',
             'texte': ('The more often Americans go to church, the more likely they are to vote Republican: this is the '
                       '“<strong>God gap</strong>”. On the other side, the “<strong>nones</strong>”, with no religion, are the '
                       'fastest-growing group, especially among the young, and lean Democratic. In many cities, emptied '
                       'churches are <strong>sold</strong>.'),
             'legende': 'Columbus, Ohio, 2006: a “For sale” sign in front of the First Baptist Church.',
             'credit': 'Photo: RCallender, public domain'},
            {'annee': '2025', 'repere': '7 Feb · A faith office in the White House',
             'titre': 'Christian nationalism turns faith into a political identity, all the way to the top.',
             'texte': ('For <strong>Christian nationalism</strong>, the United States is a Christian nation, and its laws should '
                       'reflect it. Back in power, Donald Trump created a <strong>White House Faith Office</strong> in 2025, '
                       'led by a pastor. His opponents see it as a breach in the <strong>wall of separation</strong>.'),
             'legende': 'Washington, 6 February 2025: Donald Trump at the National Prayer Breakfast, where he announced the new office.',
             'credit': 'Photo: Molly Riley / White House, public domain'},
        ],
        'chiffres': [
            {'etiquette': 'American adults with no religion', 'grand': '29%',
             'barres': [('2007', '16%', 16, 'e'), ('2024', '29%', 29, 'r')],
             'texte': ('Christians fell from 78% to 62%: America remains a believing nation, but it is '
                       '<strong>secularizing</strong>.')},
            {'etiquette': 'Voters who chose Trump in 2024', 'grand': '81%',
             'barres': [('White evangelicals', '81%', 81, 'r'), ('No religion', '28%', 28, 'e')],
             'texte': ('The two groups vote almost the opposite way: <strong>faith</strong> draws a border between the '
                       'parties.')},
            {'etiquette': 'Share of Christians (2025)', 'grand': '87%',
             'barres': [('Congress', '87%', 87, 'r'), ('Adults', '62%', 62, 'e')],
             'texte': ('Congress is far more <strong>Christian</strong> than the country: the nonreligious are almost absent '
                       'from it.')},
            {'etiquette': 'For Christianity as the official religion', 'grand': '17%',
             'barres': [('2024', '13%', 13, 'e'), ('2026', '17%', 17, 'r')],
             'texte': ('Among Republicans, the figure is 27%: a long <strong>marginal</strong> idea that is gaining '
                       'ground.')},
        ],
        'dates_s': 'the most recent first: when religion gains ground in public life, and when the wall of separation grows stronger',
        'sens': {'v': '▲ Religion gains ground', 'r': '▼ The wall holds'},
        'dates': [
            {'date': '21 Apr 2026', 'sens': 'v', 'titre': 'The Ten Commandments in class',
             'texte': ('By 9 votes to 8, a federal appeals court upholds the <strong>Texas</strong> law requiring the Ten '
                       'Commandments in every classroom; the <strong>Supreme Court</strong> is asked to step in.')},
            {'date': '27 June 2022', 'sens': 'v', 'titre': 'A coach may pray on the field',
             'texte': ('In <strong>Kennedy v. Bremerton</strong>, the Supreme Court sides with a high school coach removed for '
                       '<strong>praying</strong> on the field after games.')},
            {'date': '27 June 2005', 'sens': 'v', 'titre': 'The Austin monument can stay',
             'texte': ('The Supreme Court finds the Austin Ten Commandments monument <strong>constitutional</strong>, but strikes '
                       'down displays in Kentucky <strong>courthouses</strong>.')},
            {'date': '25 June 1962', 'sens': 'r', 'titre': 'No more official school prayer',
             'texte': ('In <strong>Engel v. Vitale</strong>, the Supreme Court bans the prayer written by New York State and '
                       'recited in <strong>public schools</strong>.')},
            {'date': '21 July 1925', 'sens': 'v', 'titre': 'The “Monkey Trial”',
             'texte': ('In Tennessee, teacher John <strong>Scopes</strong> is fined $100 for teaching '
                       '<strong>evolution</strong>, banned by a state law.')},
        ],
        'article_resume': ('On 1 January 2026, <strong>Zohran Mamdani</strong> became New York’s first Muslim mayor; a democratic '
                           'socialist, he wants to <strong>tax the ultra-rich</strong> to make the city affordable.'),
        'sources': [
            {'date': '14 Oct 2026',
             'texte': ('Ahead of the midterms, 73% of <strong>white evangelical</strong> voters planned to vote Republican, even '
                       'though the <strong>economy</strong> worries them.')},
            {'date': 'Aug 2026',
             'texte': ('Families ask the <strong>Supreme Court</strong> to review the Texas law that puts the <strong>Ten '
                       'Commandments</strong> in schools.')},
            {'date': '14 May 2026',
             'texte': ('37% of Americans think religion is <strong>gaining influence</strong>, a high since 2002; 79% oppose '
                       'churches <strong>endorsing</strong> candidates.')},
        ],
    },
}
