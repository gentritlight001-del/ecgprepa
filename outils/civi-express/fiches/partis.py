"""Fiche express Royaume-Uni n° 08 : Les partis et les élections (décembre 2026).

Faite le 9 décembre 2026 (Premium : seule la fiche 01 de chaque pays est gratuite). Périmètre : le face-à-face conservateurs /
travaillistes (naissance du Labour), le scrutin majoritaire à un tour et le référendum de 2011, le vote qui ne suit plus la
classe sociale (« mur rouge » de 2019), la majorité de 2024 obtenue avec un tiers des voix, la fragmentation de 2026 (Reform
UK, Verts). Ne prend pas la place des fiches « Le système politique » (05 : fusion des pouvoirs, PMQs, chute d'un Premier
ministre sans élection, Burnham Premier ministre), « New Labour » (04 : clause IV, 1997, Parlement sans majorité de 2010),
« L'ère Thatcher » (03 : élections de 1983 et 1987 comme victoires de Thatcher), « L'Écosse » (09 : SNP), « Le Brexit » (13 :
référendum de 2016) ni « L'immigration » (18).

Faits vérifiés le 9 décembre 2026 (recherche web, sources lues) :
- Citation : Benjamin Disraeli, chancelier de l'Échiquier, Chambre des communes, 16 décembre 1852, débat sur son budget
  (Hansard historique, « Ways and means: financial statement ») : « But coalitions, although successful, have always found
  this, that their triumph has been brief. This too I know, that England does not love coalitions. »
- Élection du 4 juillet 2024 (House of Commons Library, electionresults.parliament.uk, Royaume-Uni) : Labour 411 sièges,
  33,7 % ; conservateurs 121 sièges, 23,7 % ; libéraux-démocrates 72 sièges, 12,2 % ; Reform UK 5 sièges, 14,3 %
  (4 117 610 voix) ; Verts 4 sièges, 6,4 %. 28 809 340 votes valables pour 48 224 212 inscrits, soit environ 60 %.
- 1951 : conservateurs 48,0 % et 321 sièges, Labour 48,8 % et 295 sièges (Wikipédia, plusieurs tableaux concordants).
- Labour Representation Committee fondé le 27 février 1900 au Memorial Hall de Farringdon Street, à Londres ; renommé Labour
  Party après les élections de 1906 ; Keir Hardie élu à Merthyr Tydfil en 1900.
- Premier gouvernement travailliste : Ramsay MacDonald Premier ministre le 22 janvier 1924 (blog d'histoire de GOV.UK).
- Référendum sur le vote alternatif, 5 mai 2011 : non 67,90 %, oui 32,10 %, participation 42 %.
- 2019 : les conservateurs devancent le Labour dans les catégories ouvrières C2DE (Ipsos, « How Britain voted in 2019 »).
- 1983 : Alliance SDP-libéraux 25,4 % des voix, 23 sièges ; 2015 : UKIP 12,6 %, un siège.
- Élections locales du 7 mai 2026 (Electoral Reform Society, rapport du 9 décembre 2026) : Reform UK + 1 452 sièges, Verts + 441,
  Labour − 1 498, conservateurs − 563 ; 385 quartiers où le vainqueur a moins d'un tiers des voix (22 en 2022) ; Wakefield,
  Reform UK 39,1 % des voix et 92,1 % des sièges. La Commons Library donne 1 454 sièges pour Reform (le site : « plus de 1 400 »).
- Robert Jenrick limogé par Kemi Badenoch le 15 janvier 2026, il rejoint Reform UK le jour même (ITV, Irish Times).
- YouGov, 6 et 7 décembre 2026 (publié le 8) : Labour 26 %, conservateurs 22 %, Reform UK 20 %, libéraux-démocrates 13 %,
  Verts 10 %, Restore Britain 3 %. BritPolls : Reform en tête de janvier à juillet 2026, Labour depuis août.
- Article du site : protocole Farage-Bardella, Birmingham, 4 septembre 2026.
De mémoire (non revérifié en ligne) : le « mur rouge » (sièges ouvriers du nord de l'Angleterre et des Midlands, travaillistes
depuis des décennies) ; le slogan « Get Brexit Done » ; « pire défaite de l'histoire des conservateurs » en 2024 (largement
rapporté) ; Keir Hardie premier chef du groupe travailliste aux Communes (1906) ; depuis 1945, tous les Premiers ministres sont
conservateurs ou travaillistes.
Photos : voir les légendes et la réponse de mise en ligne.
"""

FICHE = {
    'slug': 'les-partis-et-les-elections',
    'surligne': 'rgba(18,170,190,.22)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/royaume-uni', 'pays': 'Royaume-Uni', 'fil': 'Les partis et les élections',
             'titre_fr': 'Les partis et les élections · Civilisation anglophone',
             'titre_en': 'Parties and elections · Civilisation anglophone',
             'description': ('Fiche express sur les partis et les élections au Royaume-Uni : conservateurs et travaillistes, '
                             'le scrutin majoritaire à un tour, le « mur rouge », la majorité de 2024 et la percée de Reform UK. '
                             'En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 50%'},
    'idees': [
        {'img': 'hardie', 'cadre': '50% 30%'},
        {'img': 'av', 'cadre': '50% 50%'},
        {'img': 'johnson', 'cadre': '60% 30%'},
        {'img': 'starmer', 'cadre': '40% 40%'},
        {'img': 'farage', 'cadre': '50% 22%'},
    ],
    'images': {
        'heros': 'images/partis-bureau-de-vote-2024.webp',
        'hardie': 'images/partis-keir-hardie.webp',
        'av': 'images/partis-vote-alternatif-2011.webp',
        'johnson': 'images/partis-johnson-2019.webp',
        'starmer': 'images/partis-starmer-2024.webp',
        'farage': 'images/partis-farage-2024.webp',
        'article': '../../../../actualites/en/images/uk-reformuk-rn-farage-bardella-2026.webp',
    },
    'mots': [
        ('first past the post', 'le scrutin majoritaire à un tour'),
        ('a constituency', 'une circonscription'),
        ('a two-party system', 'le bipartisme'),
        ('a safe seat', 'un siège acquis d’avance'),
        ('the Red Wall', 'le « mur rouge », bastions ouvriers du Labour'),
        ('a tactical vote', 'un vote utile'),
        ('proportional representation', 'la représentation proportionnelle'),
        ('a by-election', 'une élection partielle'),
        ('to defect', 'changer de parti'),
        ('a polling station', 'un bureau de vote'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/uk-reformuk-rn-farage-bardella-2026.html',
        'img': 'article',
        'alt': 'Nigel Farage et Jordan Bardella sur la scène du congrès de Reform UK à Birmingham',
        'meta': 'Royaume-Uni · septembre 2026',
        'titre': 'Reform UK x Rassemblement National : Farage et Bardella scellent un pacte anti-immigration à Birmingham',
    },
    'sources': [
        {'org': 'Electoral Reform Society', 'fond': '#fdeee6', 'coul': '#b4471a',
         'liens': [('https://electoral-reform.org.uk/latest-news-and-research/publications/good-votes-in-every-postcode-the-2026-english-local-elections/',
                    'ERS : Good Votes in Every Postcode? The 2026 local elections')]},
        {'org': 'YouGov', 'fond': '#efe6f7', 'coul': '#6a2c91',
         'liens': [('https://yougov.com/en-gb/articles/56128-voting-intention-6-7-december-2026-lab-26-con-22-ref-20-ld-13-grn-10',
                    'YouGov : Voting intention, 6-7 December 2026')]},
        {'org': 'Commons Library', 'fond': '#e3f2ec', 'coul': '#16704f',
         'liens': [('https://electionresults.parliament.uk/general-elections/6',
                    'Commons Library : Results of the 4 July 2024 general election')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'Royaume-Uni · Fiche 08 · à lire en 5 minutes',
        'maj': '9 décembre 2026',
        'titre_h1': 'Les partis<br>et les élections',
        'intro': ('Le Royaume-Uni élit ses 650 députés au <strong>scrutin majoritaire à un tour</strong> : dans chaque '
                  'circonscription, le candidat arrivé en tête gagne le siège, même sans majorité. Ce système a longtemps '
                  'réservé le pouvoir à <strong>deux partis</strong>, les conservateurs et les travaillistes, qui se '
                  'succèdent à Downing Street. Mais ce face-à-face <strong>s’effrite</strong> : jamais les électeurs '
                  'n’ont autant dispersé leurs voix.'),
        'citation': ('« Les coalitions, même victorieuses, ont toujours découvert que leur triomphe était bref. Cela aussi, '
                     'je le sais : l’Angleterre n’aime pas les <span style="white-space:nowrap">coalitions. »</span>'),
        'citation_src': 'Benjamin Disraeli, chancelier de l’Échiquier, Chambre des communes, 16 décembre 1852 (traduit)',
        'heros_alt': 'Un panneau « Polling Station » fixé devant un bureau de vote, le jour d’une élection',
        'heros_legende': 'Hull, 4 juillet 2024 : un panneau « Polling Station » signale un bureau de vote de Holderness Road, le jour des élections législatives.',
        'heros_credit': 'Photo : Hullian111, CC BY-SA 4.0',
        'idees': [
            {'annee': '1900', 'repere': 'Février · Naissance du Labour',
             'titre': 'Deux grands partis se partagent le pouvoir : la droite conservatrice et la gauche travailliste.',
             'texte': ('Le Parti conservateur (les <strong>tories</strong>) défend l’ordre, la propriété et l’Union. En '
                       '1900, les <strong>syndicats</strong> fondent le Labour pour envoyer des ouvriers au Parlement ; il '
                       'supplante les libéraux. Depuis 1945, chaque Premier ministre est soit '
                       '<strong>conservateur</strong>, soit <strong>travailliste</strong>.'),
             'legende': 'Portrait de 1909 : Keir Hardie, l’un des fondateurs du Labour, premier chef de ses députés aux Communes.',
             'credit': 'Photo : George Grantham Bain, domaine public'},
            {'annee': '2011', 'repere': '5 mai · Le non au vote alternatif',
             'titre': 'Le scrutin majoritaire récompense le premier et écrase les petits partis.',
             'texte': ('Un seul tour dans chaque <strong>circonscription</strong> : le premier gagne le siège, les voix des '
                       'autres sont <strong>perdues</strong>. Un parti dont les électeurs sont dispersés n’obtient presque '
                       'rien. Les Britanniques gardent pourtant ce système : en 2011, 67,9 % rejettent le <strong>vote '
                       'alternatif</strong> par référendum.'),
             'legende': 'Londres, avril 2011 : un bulletin du référendum sur le mode de scrutin, coché « oui » au vote alternatif.',
             'credit': 'Photo : CGP Grey, CC BY 2.0'},
            {'annee': '2019', 'repere': '12 déc. · Le « mur rouge » tombe',
             'titre': 'On vote moins selon sa classe sociale que selon ses valeurs.',
             'texte': ('En 2019, Boris Johnson promet de « <strong>réaliser le Brexit</strong> » et conquiert le « '
                       '<strong>mur rouge</strong> », des bastions ouvriers du nord de l’Angleterre fidèles au Labour depuis '
                       'des décennies. Les conservateurs devancent alors les travaillistes chez les '
                       '<strong>ouvriers</strong>. L’âge, le diplôme et le Brexit divisent désormais plus que le salaire.'),
             'legende': 'Londres, 13 décembre 2019 : Boris Johnson s’exprime devant Downing Street, au lendemain de sa victoire.',
             'credit': 'Photo : gouvernement britannique, OGL 3.0'},
            {'annee': '2024', 'repere': '4 juillet · Le raz-de-marée travailliste',
             'titre': 'Le scrutin fabrique d’énormes majorités avec un tiers des voix.',
             'texte': ('En 2024, le Labour de Keir Starmer gagne près des <strong>deux tiers des sièges</strong> avec un '
                       'tiers des voix seulement. Les conservateurs subissent la pire défaite de leur histoire. Mais à peine '
                       '<strong>six électeurs sur dix</strong> ont voté : la majorité est large, l’<strong>adhésion</strong> '
                       'faible.'),
             'legende': 'Londres, 5 juillet 2024 : Keir Starmer prononce son premier discours de Premier ministre devant Downing Street, entouré de partisans.',
             'credit': 'Photo : Parrot of Doom, CC BY-SA 4.0'},
            {'annee': '2026', 'repere': '7 mai · Reform UK en tête',
             'titre': 'Le bipartisme se fragmente : cinq partis pèsent désormais dans les urnes.',
             'texte': ('En mai 2026, <strong>Reform UK</strong>, le parti populiste de Nigel Farage, gagne plus de 1 400 '
                       'sièges de conseillers ; les <strong>Verts</strong> font leur meilleur score. Avec cinq partis entre '
                       '10 % et 30 %, le scrutin majoritaire devient une <strong>loterie</strong> : de petits écarts de voix '
                       'peuvent tout renverser.'),
             'legende': 'Trago Mills (Devon), 24 juin 2024 : Nigel Farage, chef de Reform UK, sur la scène d’un meeting de campagne.',
             'credit': 'Photo : Owain Davies, CC BY-SA 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'Voix des deux grands partis', 'grand': '57 %',
             'barres': [('1951', '96,8 %', 96.8, 'e'), ('2024', '57,4 %', 57.4, 'r')],
             'texte': ('En 1951, presque tous les électeurs votent conservateur ou travailliste. En 2024, plus de '
                       '<strong>quatre sur dix</strong> votent pour un <strong>autre parti</strong>.')},
            {'etiquette': 'Labour, juillet 2024', 'grand': '63 %',
             'barres': [('Part des voix', '33,7 %', 33.7, 'e'), ('Part des sièges', '63 %', 63, 'r')],
             'texte': ('411 sièges sur 650 : c’est la <strong>prime au vainqueur</strong> du scrutin '
                       '<strong>majoritaire</strong>.')},
            {'etiquette': 'Sièges gagnés en 2024', 'grand': '5 sièges',
             'barres': [('Lib-dém (12,2 %)', '72', 72, 'e'), ('Reform UK (14,3 %)', '5', 5, 'r')],
             'texte': ('Les voix des libéraux-démocrates sont <strong>concentrées</strong> ; celles de Reform, '
                       '<strong>dispersées</strong>, ne rapportent presque rien. Il a fallu environ 820 000 voix pour '
                       'élire un député Reform, moins de <strong>50 000</strong> pour un libéral-démocrate.')},
            {'etiquette': 'Intentions de vote, décembre 2026', 'grand': '26 %',
             'barres': [('Labour', '26 %', 26, 'r'), ('Conservateurs', '22 %', 22, 'e'), ('Reform UK', '20 %', 20, 'e'),
                        ('Lib-dém', '13 %', 13, 'e'), ('Verts', '10 %', 10, 'e')],
             'texte': ('Cinq partis à <strong>10 % ou plus</strong> : le premier n’atteint même pas '
                       '<strong>un tiers</strong> des voix.')},
        ],
        'dates_s': 'la plus récente en premier : quand deux partis dominent, quand les autres percent',
        'sens': {'v': '▲ Deux partis dominent', 'r': '▼ Les autres partis percent'},
        'dates': [
            {'date': '15 janv. 2026', 'sens': 'r', 'titre': 'Jenrick passe chez Reform',
             'texte': ('Limogé par Kemi Badenoch, le conservateur Robert Jenrick rejoint aussitôt '
                       '<strong>Reform UK</strong>.')},
            {'date': '7 mai 2015', 'sens': 'r', 'titre': 'UKIP, un seul député',
             'texte': ('Le parti anti-UE obtient 12,6 % des voix, mais un seul <strong>siège</strong>.')},
            {'date': '9 juin 1983', 'sens': 'r', 'titre': 'L’Alliance à 25 %',
             'texte': ('Libéraux et sociaux-démocrates réunissent 25,4 % des voix, mais seulement <strong>23 '
                       'sièges</strong>.')},
            {'date': '25 oct. 1951', 'sens': 'v', 'titre': 'Moins de voix, plus de sièges',
             'texte': ('Le Labour a plus de voix, mais les conservateurs gagnent plus de <strong>sièges</strong> : '
                       'Churchill revient.')},
            {'date': '22 janv. 1924', 'sens': 'v', 'titre': 'Le premier gouvernement travailliste',
             'texte': ('Ramsay MacDonald devient Premier ministre : le Labour supplante les <strong>libéraux</strong>.')},
        ],
        'article_resume': ('Le 4 septembre 2026, au congrès de <strong>Reform UK</strong> à Birmingham, Nigel Farage et '
                           'Jordan Bardella signent un accord contre les traversées de la <strong>Manche</strong>.'),
        'sources': [
            {'date': '9 déc. 2026',
             'texte': ('En mai 2026, dans 385 quartiers, le vainqueur l’a emporté avec <strong>moins d’un tiers</strong> '
                       'des voix.')},
            {'date': '8 déc. 2026',
             'texte': ('Labour 26 %, conservateurs 22 %, Reform UK 20 % : <strong>cinq partis</strong> à 10 % ou plus.')},
            {'date': '4 juil. 2024',
             'texte': ('Labour : <strong>411 sièges</strong> avec 33,7 % des voix ; Reform UK : 5 sièges avec 14,3 %.')},
        ],
    },
    'en': {
        'ligne': 'United Kingdom · Fiche 08 · 5-minute read',
        'maj': '9 December 2026',
        'titre_h1': 'Parties<br>and elections',
        'intro': ('The United Kingdom elects its 650 MPs by <strong>first past the post</strong>: in each constituency, the '
                  'candidate who comes first wins the seat, even without a majority. For a long time this system kept power '
                  'in the hands of <strong>two parties</strong>, the Conservatives and Labour, who take turns in Downing '
                  'Street. But this duel is <strong>crumbling</strong>: voters have never spread their votes so widely.'),
        'citation': ('“Coalitions, although successful, have always found this, that their triumph has been brief. This too I '
                     'know, that England does not love <span style="white-space:nowrap">coalitions.”</span>'),
        'citation_src': 'Benjamin Disraeli, Chancellor of the Exchequer, House of Commons, 16 December 1852',
        'heros_alt': 'A “Polling Station” sign outside a polling place on election day',
        'heros_legende': 'Hull, 4 July 2024: a “Polling Station” sign points to a polling place on Holderness Road, on general election day.',
        'heros_credit': 'Photo: Hullian111, CC BY-SA 4.0',
        'idees': [
            {'annee': '1900', 'repere': 'February · Labour is born',
             'titre': 'Two big parties share power: the Conservative right and the Labour left.',
             'texte': ('The Conservative Party, or <strong>Tory</strong> party, stands for order, property and the Union. In '
                       '1900, the <strong>trade unions</strong> founded Labour to send working men to Parliament; it soon '
                       'replaced the Liberals. Since 1945, every Prime Minister has been either <strong>Conservative</strong> '
                       'or <strong>Labour</strong>.'),
             'legende': 'Portrait, 1909: Keir Hardie, one of Labour’s founders and the first leader of its MPs in the Commons.',
             'credit': 'Photo: George Grantham Bain, public domain'},
            {'annee': '2011', 'repere': '5 May · No to the Alternative Vote',
             'titre': 'First past the post rewards the winner and crushes small parties.',
             'texte': ('One round in each <strong>constituency</strong>: the winner takes the seat, the other votes are '
                       '<strong>wasted</strong>. A party whose voters are spread thinly wins almost nothing. Yet the British '
                       'kept the system: in 2011, 67.9% rejected the <strong>Alternative Vote</strong> in a referendum.'),
             'legende': 'London, April 2011: a ballot paper for the referendum on the voting system, marked Yes to the Alternative Vote.',
             'credit': 'Photo: CGP Grey, CC BY 2.0'},
            {'annee': '2019', 'repere': '12 Dec. · The Red Wall falls',
             'titre': 'People vote less by social class than by values.',
             'texte': ('In 2019, Boris Johnson promised to “<strong>get Brexit done</strong>” and won the “<strong>Red '
                       'Wall</strong>”, working-class seats in the north of England loyal to Labour for decades. The '
                       'Conservatives then led Labour among <strong>working-class</strong> voters. Age, education and Brexit '
                       'now divide more than income.'),
             'legende': 'London, 13 December 2019: Boris Johnson speaks outside Downing Street, the day after his victory.',
             'credit': 'Photo: UK Government, OGL 3.0'},
            {'annee': '2024', 'repere': '4 July · Labour’s landslide',
             'titre': 'The system turns a third of the vote into a huge majority.',
             'texte': ('In 2024, Keir Starmer’s Labour won nearly <strong>two thirds of the seats</strong> with only a third '
                       'of the vote. The Conservatives suffered the worst defeat in their history. But barely <strong>six '
                       'voters in ten</strong> turned out: the majority is large, the <strong>support</strong> thin.'),
             'legende': 'London, 5 July 2024: Keir Starmer gives his first speech as Prime Minister outside Downing Street, surrounded by supporters.',
             'credit': 'Photo: Parrot of Doom, CC BY-SA 4.0'},
            {'annee': '2026', 'repere': '7 May · Reform UK comes first',
             'titre': 'The two-party system is breaking up: five parties now count at the ballot box.',
             'texte': ('In May 2026, <strong>Reform UK</strong>, Nigel Farage’s populist party, won more than 1,400 council '
                       'seats; the <strong>Greens</strong> had their best result ever. With five parties between 10% and 30%, '
                       'first past the post becomes a <strong>lottery</strong>: small shifts in votes can overturn '
                       'everything.'),
             'legende': 'Trago Mills (Devon), 24 June 2024: Nigel Farage, leader of Reform UK, on stage at a campaign rally.',
             'credit': 'Photo: Owain Davies, CC BY-SA 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'Votes for the two big parties', 'grand': '57%',
             'barres': [('1951', '96.8%', 96.8, 'e'), ('2024', '57.4%', 57.4, 'r')],
             'texte': ('In 1951, almost every voter chose Conservative or Labour. In 2024, more than <strong>four in '
                       'ten</strong> voted for <strong>another party</strong>.')},
            {'etiquette': 'Labour, July 2024', 'grand': '63%',
             'barres': [('Share of votes', '33.7%', 33.7, 'e'), ('Share of seats', '63%', 63, 'r')],
             'texte': ('411 seats out of 650: the <strong>winner’s bonus</strong> of a <strong>majoritarian</strong> '
                       'system.')},
            {'etiquette': 'Seats won in 2024', 'grand': '5 seats',
             'barres': [('Lib Dems (12.2%)', '72', 72, 'e'), ('Reform UK (14.3%)', '5', 5, 'r')],
             'texte': ('Lib Dem votes are <strong>concentrated</strong>; Reform’s, <strong>spread thinly</strong>, bring '
                       'almost nothing. It took about 820,000 votes to elect a Reform MP, fewer than <strong>50,000</strong> '
                       'for a Lib Dem.')},
            {'etiquette': 'Voting intention, December 2026', 'grand': '26%',
             'barres': [('Labour', '26%', 26, 'r'), ('Conservatives', '22%', 22, 'e'), ('Reform UK', '20%', 20, 'e'),
                        ('Lib Dems', '13%', 13, 'e'), ('Greens', '10%', 10, 'e')],
             'texte': ('Five parties at <strong>10% or more</strong>: the leader does not even reach <strong>a '
                       'third</strong> of the vote.')},
        ],
        'dates_s': 'most recent first: when two parties dominate, when the others break through',
        'sens': {'v': '▲ Two parties dominate', 'r': '▼ Other parties break through'},
        'dates': [
            {'date': '15 Jan. 2026', 'sens': 'r', 'titre': 'Jenrick joins Reform',
             'texte': ('Sacked by Kemi Badenoch, the Conservative Robert Jenrick immediately joins <strong>Reform '
                       'UK</strong>.')},
            {'date': '7 May 2015', 'sens': 'r', 'titre': 'UKIP, a single MP',
             'texte': ('The anti-EU party wins 12.6% of the vote, but only one <strong>seat</strong>.')},
            {'date': '9 June 1983', 'sens': 'r', 'titre': 'The Alliance at 25%',
             'texte': ('Liberals and Social Democrats win 25.4% of the vote, but only <strong>23 seats</strong>.')},
            {'date': '25 Oct. 1951', 'sens': 'v', 'titre': 'Fewer votes, more seats',
             'texte': ('Labour wins more votes, but the Conservatives win more <strong>seats</strong>: Churchill returns.')},
            {'date': '22 Jan. 1924', 'sens': 'v', 'titre': 'The first Labour government',
             'texte': ('Ramsay MacDonald becomes Prime Minister: Labour overtakes the <strong>Liberals</strong>.')},
        ],
        'article_resume': ('On 4 September 2026, at the <strong>Reform UK</strong> conference in Birmingham, Nigel Farage '
                           'and Jordan Bardella signed a pact against small-boat crossings of the <strong>Channel</strong>.'),
        'sources': [
            {'date': '9 Dec. 2026',
             'texte': ('In May 2026, in 385 wards, the winner was elected with <strong>less than a third</strong> of the '
                       'vote.')},
            {'date': '8 Dec. 2026',
             'texte': ('Labour 26%, Conservatives 22%, Reform UK 20%: <strong>five parties</strong> at 10% or more.')},
            {'date': '4 July 2024',
             'texte': ('Labour: <strong>411 seats</strong> on 33.7% of the vote; Reform UK: 5 seats on 14.3%.')},
        ],
    },
}
