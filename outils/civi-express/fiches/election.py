"""Fiche express États-Unis n° 12 : L'élection présidentielle et le collège électoral (décembre 2026).

Faite le 6 décembre 2026, en même temps que les fiches 07 (Constitution), 08 (fédéralisme), 09 (pouvoirs du président),
10 (Congrès) et 11 (Cour suprême). Ne traite ni le droit de vote ni le redécoupage (fiche 14), ni l'argent des campagnes
(fiche 13), ni la polarisation (fiche 15), ni les pouvoirs du président (fiche 09).

Faits vérifiés le 6 décembre 2026 (recherche web) :
- Hamilton, Le Fédéraliste n° 68, 12 mars 1788 (Independent Journal ; 14 mars dans le New York Packet) : « if the manner
  of it be not perfect, it is at least excellent » (fragment confirmé par plusieurs copies du texte ; Avalon et Founders
  Online inaccessibles depuis la session, phrase entière non relue).
- 2024 : 312 grands électeurs pour Trump, 226 pour Harris, 270 pour gagner sur 538 (Archives nationales, Ballotpedia) ;
  vote populaire 77,3 millions (49,8 %) contre 75,0 millions (48,3 %) ; premier républicain à gagner le vote populaire
  depuis 2004. 312 / 538 = 58 %.
- Grands électeurs réunis dans chaque État le 17 décembre 2024 (Ballotpedia, secrétaires d'État).
- 2024 : 246 des 262 meetings de campagne (94 %) dans les 7 États pivots, entre les conventions et le scrutin
  (National Popular Vote, d'après FairVote : source militante pour le vote populaire).
- Pacte national du vote populaire : la Virginie y entre le 13 avril 2026 (loi signée par Abigail Spanberger) ; 18 États
  et Washington, 222 grands électeurs ; entrée en vigueur à 270 (NPR, 14 avril et 21 novembre 2026).
- 2000 : Bush gagne la Floride de 537 voix ; Gore a 543 895 voix de plus dans le pays ; 271 grands électeurs contre 266 ;
  arrêt Bush v. Gore le 12 décembre 2000 (Britannica, NPR).
- 2016 : 304 grands électeurs contre 227, sept défections le 19 décembre 2016 (deux républicains, cinq démocrates) ;
  Clinton 65,85 millions de voix contre 62,98 millions (FEC, Archives nationales, NPR).
- 1992 : Ross Perot, 18,9 % des voix, aucun grand électeur (Britannica).
- 9 février 1825 : la Chambre élit John Quincy Adams (History, Chambre des représentants).
- 14 décembre 2020 : faux grands électeurs républicains dans sept États perdus par Trump (rapport de la commission du
  6-Janvier, PolitiFact).
- Chiafalo v. Washington, 6 juillet 2020, 9 voix contre 0 : les États peuvent sanctionner les grands électeurs infidèles.
- Loi de réforme du décompte électoral (2022) : rôle « uniquement ministériel » du vice-président ; objection recevable
  seulement si elle est signée par un cinquième de chaque chambre (Ballotpedia, sénatrice Collins).
- 6 janvier 2025 : Harris préside la certification de la victoire de Trump, aucune objection (Bloomberg Government).
- 15 août 2026 : la DNC adopte le calendrier de 2028, Caroline du Sud en tête (22 janvier 2028), puis Nevada,
  New Hampshire, Nouveau-Mexique, Michigan, Virginie ; l'Iowa n'en fait plus partie (CS Monitor, Ballotpedia).
De mémoire (non revérifié en ligne) : date de signature de la loi de 2022 (29 décembre 2022, dans la loi de finances ;
Ballotpedia dit 23 décembre, jour du vote) ; primaires devenues décisives après la réforme McGovern-Fraser (années 1970) ;
Maine et Nebraska qui répartissent leurs grands électeurs par circonscription ; pression de Trump sur Pence en 2021 ;
la première certification sous la loi de 2022 est celle du 6 janvier 2025 ; Jackson en tête en voix en 1824.
Liens des sources (NPR, CS Monitor, Bloomberg Government) non testables depuis la session (sites bloqués), pris dans les
résultats de recherche. Vidéo WSET ABC 13 vérifiée par oEmbed.
Photos (Wikimedia Commons, chacune regardée) : « 2008 voting line in Brooklyn.jpg » (April Sikorski, CC BY-SA 2.0) ;
« 2020 presidential election US electoral college certificates.jpg » (bureau du sénateur Jeff Merkley, domaine public) ;
« Kamala Harris rally at Alliant Energy Center (October 30, 2024) IMG 9940.jpg » (SecretName101, CC BY 4.0) ;
« First debate 3244.jpg » (Bibliothèque présidentielle George Bush, PD-USGov, Saint-Louis, 11 octobre 1992) ;
« AllWeAreSaying.ElectionProtest.SupremeCourt.WDC.11December2000 (2284767039).jpg » (Elvert Barnes, CC BY-SA 2.0 ;
la description dit dimanche 3 décembre 2000) ; « 2021 United States Capitol VOA 2.jpg » (Voice of America, domaine public).
"""

FICHE = {
    'slug': 'l-election-presidentielle-et-le-college-electoral',
    'surligne': 'rgba(110,160,40,.22)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'L’élection présidentielle',
             'titre_fr': 'L’élection présidentielle et le collège électoral · Civilisation anglophone',
             'titre_en': 'The presidential election and the Electoral College · Civilisation anglophone',
             'description': ('Fiche express sur l’élection présidentielle américaine : le collège électoral, les États pivots, '
                             'les primaires et le bipartisme, les présidents élus avec moins de voix, la certification '
                             'contestée et les projets de réforme. En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 50%'},
    'idees': [
        {'img': 'coffrets', 'cadre': '50% 50%'},
        {'img': 'madison', 'cadre': '15% 50%'},
        {'img': 'debat', 'cadre': '62% 50%'},
        {'img': 'recomptage', 'cadre': '50% 50%'},
        {'img': 'capitole', 'cadre': '50% 50%'},
    ],
    'images': {
        'heros': 'images/elec-file-brooklyn.webp',
        'coffrets': 'images/elec-coffrets-acajou.webp',
        'madison': 'images/elec-meeting-madison.webp',
        'debat': 'images/elec-debat-perot.webp',
        'recomptage': 'images/elec-manifestation-2000.webp',
        'capitole': 'images/elec-capitole-2021.webp',
        'article': '../../../../actualites/en/images/us-midterms-trump-meetings-bastions-republicains-2026.webp',
    },
    'mots': [
        ('the Electoral College', 'le collège électoral'),
        ('an elector', 'un grand électeur'),
        ('winner-take-all', 'le vainqueur rafle tout'),
        ('a swing state', 'un État pivot'),
        ('the popular vote', 'le vote populaire'),
        ('a primary', 'une primaire'),
        ('a nominating convention', 'une convention d’investiture'),
        ('a third-party candidate', 'un candidat hors des deux partis'),
        ('to concede', 'reconnaître sa défaite'),
        ('to certify the results', 'certifier les résultats'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/us-midterms-trump-meetings-bastions-republicains-2026.html',
        'img': 'article',
        'alt': 'Donald Trump parle à un pupitre frappé du sceau présidentiel, devant un grand drapeau américain',
        'meta': 'États-Unis · octobre 2026',
        'titre': 'Midterms : Trump multiplie les meetings en terrain républicain, alors que les courses se resserrent',
    },
    'sources': [
        {'org': 'NPR', 'fond': '#e6edf9', 'coul': '#1f4e96',
         'liens': [('https://www.kunc.org/npr-news/2026-11-21/an-effort-to-circumvent-the-electoral-college-may-be-within-reach-but-hurdles-remain',
                    'NPR : Bypassing the Electoral College may be within reach'),
                   ('https://youtu.be/8okbW1c7suc', '▶ WSET : Virginia signs into national popular vote pact')]},
        {'org': 'CS Monitor', 'fond': '#e0f2ef', 'coul': '#16705f',
         'liens': [('https://csmonitor.com/USA/2026/0815/Democrats-2028-presidential-calendar',
                    'CS Monitor : Democrats put South Carolina first for 2028')]},
        {'org': 'Bloomberg', 'fond': '#efe8f7', 'coul': '#5b3a8f',
         'liens': [('https://news.bloomberglaw.com/bloomberg-government-news/trump-declared-election-winner-in-ceremony-four-years-after-riot',
                    'Bloomberg : Trump declared winner four years after riot')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 12 · à lire en 5 minutes',
        'maj': '7 décembre 2026',
        'titre_h1': 'L’élection<br>présidentielle',
        'intro': ('Tous les quatre ans, le premier mardi après le premier lundi de novembre, les Américains votent pour un '
                  'président. Mais leur bulletin ne l’élit pas directement : il désigne des <strong>grands électeurs</strong>, '
                  'État par État, selon des règles fixées en 1787 et à peine retouchées depuis. Ce mode de scrutin <strong>indirect</strong> '
                  'façonne la campagne, les partis et la <strong>légitimité</strong> du vainqueur.'),
        'citation': '« Si le mode d’élection n’est pas parfait, il est du moins <span style="white-space:nowrap">excellent. »</span>',
        'citation_src': ('Alexander Hamilton, <em>Le Fédéraliste</em> n° 68, New York, 12 mars 1788 (« if the manner of it be '
                         'not perfect, it is at least excellent », traduit)'),
        'heros_alt': 'Une longue file d’électeurs sur un trottoir de Brooklyn, derrière un panneau « Vote here, vote aquí »',
        'heros_legende': 'Brooklyn (New York), 4 novembre 2008 : une file d’électeurs devant un bureau de vote signalé en anglais, en espagnol, en chinois et en coréen, le jour de l’élection présidentielle.',
        'heros_credit': 'Photo : April Sikorski, CC BY-SA 2.0',
        'idees': [
            {'annee': '2024', 'repere': '17 déc. · Le vote des grands électeurs',
             'titre': 'Le président n’est pas élu par le peuple mais par 538 grands électeurs, désignés État par État.',
             'texte': ('Chaque État en reçoit autant qu’il a d’élus au Congrès, et il en faut <strong>270</strong> pour gagner. '
                       'Dans 48 États, le candidat arrivé en tête <strong>rafle tous</strong> les grands électeurs, même avec une '
                       'voix d’avance ; seuls le Maine et le Nebraska les <strong>répartissent</strong>.'),
             'legende': ('Washington, 6 janvier 2021 : les coffrets d’acajou qui contiennent les votes des grands électeurs, '
                         'mis à l’abri par des employés du Sénat pendant l’assaut du Capitole.'),
             'credit': 'Photo : bureau du sénateur Jeff Merkley, domaine public'},
            {'annee': '2024', 'repere': '5 nov. · Sept États font l’élection',
             'titre': 'La campagne ne se joue pas dans tout le pays, mais dans une poignée d’États pivots.',
             'texte': ('La plupart des États votent toujours pour le même parti : les candidats y passent à peine. Ils '
                       'concentrent meetings et publicités sur les <strong>swing states</strong>, comme la Pennsylvanie ou le '
                       'Wisconsin. Un électeur de Californie pèse donc <strong>bien moins</strong> qu’un électeur du Michigan.'),
             'legende': ('Madison (Wisconsin), 30 octobre 2024 : la foule d’un meeting de Kamala Harris sous les banderoles « Vote early », '
                         'dans l’un des sept États pivots de l’élection.'),
             'credit': 'Photo : SecretName101, CC BY 4.0'},
            {'annee': '1992', 'repere': '11 oct. · Trois candidats au débat',
             'titre': 'Les primaires désignent les candidats, et le scrutin enferme le pays dans le bipartisme.',
             'texte': ('Ce sont les électeurs des <strong>primaires</strong> qui choisissent le candidat ; la convention du parti '
                       'ne fait plus que l’introniser. Avec la règle du vainqueur qui prend tout, un troisième candidat n’a aucune '
                       'chance : en 1992, <strong>Ross Perot</strong> obtient près de 19 % des voix et <strong>aucun</strong> grand '
                       'électeur.'),
             'legende': ('Saint-Louis (Missouri), 11 octobre 1992 : George Bush (de dos), Ross Perot (au fond) et Bill Clinton à leurs pupitres, '
                         'lors du premier débat présidentiel à trois.'),
             'credit': 'Photo : Bibliothèque présidentielle George Bush, domaine public'},
            {'annee': '2000', 'repere': '12 déc. · La Cour suprême tranche',
             'titre': 'Le collège électoral peut élire le candidat arrivé second en voix, ce qui fragilise la légitimité du président.',
             'texte': ('En 2000, George W. Bush gagne grâce à la <strong>Floride</strong>, emportée de quelques centaines de voix '
                       'après l’arrêt du recomptage, alors qu’Al Gore a plus de voix dans le pays. En 2016, Hillary Clinton devance '
                       'Donald Trump de près de <strong>3 millions</strong> de voix, et perd. Le vainqueur est alors accusé de '
                       'gouverner <strong>sans majorité</strong>.'),
             'legende': ('Washington, 3 décembre 2000 : devant la Cour suprême, une pancarte demande « qu’on laisse compter les '
                         'voix », une autre lance : « Al, n’abandonne pas ».'),
             'credit': 'Photo : Elvert Barnes, CC BY-SA 2.0'},
            {'annee': '2021', 'repere': '6 janv. · L’assaut du Capitole',
             'titre': 'La certification, longtemps une simple formalité, est devenue le point faible de l’élection.',
             'texte': ('Début janvier, le Congrès compte les votes des grands électeurs et proclame le vainqueur. En 2021, Donald '
                       'Trump presse son vice-président de <strong>rejeter</strong> des résultats, et ses partisans envahissent le '
                       '<strong>Capitole</strong> pour bloquer la séance. La victoire de Biden est certifiée dans la nuit, mais la '
                       'procédure doit être <strong>verrouillée</strong>.'),
             'legende': ('Washington, 6 janvier 2021 : un drapeau pro-Trump flotte devant le Capitole, le jour où le Congrès '
                         'certifie la victoire de Joe Biden.'),
             'credit': 'Photo : Voice of America, domaine public'},
        ],
        'chiffres': [
            {'etiquette': 'Grands électeurs obtenus en 2024', 'grand': '312',
             'barres': [('Donald Trump', '312', 312, 'r'), ('Majorité requise', '270', 270, 'c'),
                        ('Kamala Harris', '226', 226, 'e')],
             'texte': ('Trump gagne aussi le <strong>vote populaire</strong>, avec 49,8 % des voix contre 48,3 % : une première '
                       'pour un républicain depuis <strong>2004</strong>.')},
            {'etiquette': 'Trump en 2024 : voix et grands électeurs', 'grand': '58 %',
             'barres': [('Part des voix', '49,8 %', 49.8, 'e'), ('Part des grands électeurs', '58 %', 58, 'r')],
             'texte': ('La règle du <strong>vainqueur qui prend tout</strong> grossit la victoire : un point et demi d’avance en '
                       'voix devient une <strong>large majorité</strong> de grands électeurs.')},
            {'etiquette': 'Meetings de 2024 tenus dans les 7 États pivots', 'grand': '94 %',
             'barres': [('7 États pivots', '246', 246, 'r'), ('43 autres États et Washington', '16', 16, 'e')],
             'texte': ('Après les conventions, presque tous les <strong>meetings</strong> des deux camps ont lieu dans sept États ; '
                       'les autres sont <strong>délaissés</strong>.')},
            {'etiquette': 'Grands électeurs des États du pacte du vote populaire', 'grand': '222',
             'barres': [('États membres du pacte', '222', 222, 'r'), ('Seuil d’entrée en vigueur', '270', 270, 'e')],
             'texte': ('Ces États promettent leurs grands électeurs au <strong>vainqueur national</strong>, mais seulement quand '
                       'ils seront assez nombreux pour <strong>décider</strong> de l’élection.')},
        ],
        'dates_s': 'la plus récente en premier : quand le collège électoral se grippe, et comment on le répare',
        'sens': {'v': '▲ Les règles se précisent', 'r': '▼ Le résultat contesté'},
        'dates': [
            {'date': '29 déc. 2022', 'sens': 'v', 'titre': 'La loi de réforme du décompte électoral',
             'texte': ('Le vice-président n’a plus qu’un rôle <strong>cérémoniel</strong>, et il faut un <strong>cinquième</strong> '
                       'de chaque chambre pour contester les votes d’un État.')},
            {'date': '14 déc. 2020', 'sens': 'r', 'titre': 'De faux grands électeurs',
             'texte': ('Dans sept États gagnés par Biden, des républicains signent de <strong>faux certificats</strong> donnant '
                       'leurs voix à Trump, pour semer le doute au <strong>Congrès</strong>.')},
            {'date': '6 juil. 2020', 'sens': 'v', 'titre': 'Les grands électeurs « infidèles » sanctionnés',
             'texte': ('À l’unanimité, la Cour suprême autorise les États à <strong>punir</strong> un grand électeur qui ne vote pas '
                       'pour le candidat <strong>promis</strong>.')},
            {'date': '19 déc. 2016', 'sens': 'r', 'titre': 'Sept grands électeurs font défection',
             'texte': ('Deux républicains et cinq démocrates votent pour <strong>d’autres noms</strong> que celui de leur parti, '
                       'sans changer le <strong>résultat</strong>.')},
            {'date': '9 févr. 1825', 'sens': 'r', 'titre': 'La Chambre choisit le président',
             'texte': ('Aucun candidat n’ayant la majorité des grands électeurs, les représentants élisent <strong>John Quincy '
                       'Adams</strong>, devancé en voix par <strong>Andrew Jackson</strong>.')},
        ],
        'article_resume': ('À une semaine des élections du 3 novembre 2026, Donald Trump enchaîne les <strong>meetings</strong> dans '
                           'sept États qu’il a gagnés en 2024, jusqu’au <strong>Kansas</strong>, bastion républicain où ses '
                           'candidats sont menacés.'),
        'sources': [
            {'date': '21 nov. 2026',
             'texte': ('Avec l’entrée de la <strong>Virginie</strong>, le pacte du vote populaire réunit 222 grands électeurs ; '
                       'à 270, il serait aussitôt attaqué en <strong>justice</strong>.')},
            {'date': '15 août 2026',
             'texte': ('Les démocrates confient la première primaire de 2028 à la <strong>Caroline du Sud</strong>, plus diverse, '
                       'et retirent l’<strong>Iowa</strong> des premiers États.')},
            {'date': '6 janv. 2025',
             'texte': ('Sous les <strong>nouvelles règles</strong>, le Congrès certifie la victoire de Trump sans aucune objection, '
                       'Kamala Harris présidant la <strong>séance</strong>.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 12 · 5-minute read',
        'maj': '7 December 2026',
        'titre_h1': 'Electing the<br>president',
        'intro': ('Every four years, on the first Tuesday after the first Monday in November, Americans vote for a president. '
                  'But their ballot does not elect him directly: it chooses <strong>electors</strong>, state by state, under rules '
                  'set in 1787 and barely changed since. This <strong>indirect</strong> system shapes the campaign, the parties and '
                  'the <strong>legitimacy</strong> of the winner.'),
        'citation': '“If the manner of it be not perfect, it is at least <span style="white-space:nowrap">excellent.”</span>',
        'citation_src': 'Alexander Hamilton, <em>The Federalist</em> No. 68, New York, 12 March 1788',
        'heros_alt': 'A long line of voters on a Brooklyn sidewalk, behind a “Vote here, vote aquí” sign',
        'heros_legende': 'Brooklyn, New York, 4 November 2008: a line of voters outside a polling station signposted in English, Spanish, Chinese and Korean, on presidential election day.',
        'heros_credit': 'Photo: April Sikorski, CC BY-SA 2.0',
        'idees': [
            {'annee': '2024', 'repere': '17 Dec · The electors vote',
             'titre': 'The president is not elected by the people but by 538 electors, chosen state by state.',
             'texte': ('Each state gets as many electors as it has members of Congress, and a candidate needs <strong>270</strong> to '
                       'win. In 48 states, whoever comes first <strong>takes all</strong> the electors, even by a single vote; only '
                       'Maine and Nebraska <strong>split</strong> them.'),
             'legende': ('Washington, 6 January 2021: the mahogany boxes holding the electors’ votes, carried to safety by Senate '
                         'staff during the attack on the Capitol.'),
             'credit': 'Photo: office of Senator Jeff Merkley, public domain'},
            {'annee': '2024', 'repere': '5 Nov · Seven states decide',
             'titre': 'The campaign is not fought across the country, but in a handful of swing states.',
             'texte': ('Most states always vote for the same party, so candidates barely visit them. They pour their rallies and ads '
                       'into the <strong>swing states</strong>, such as Pennsylvania or Wisconsin. A voter in California therefore '
                       'counts for <strong>far less</strong> than a voter in Michigan.'),
             'legende': ('Madison, Wisconsin, 30 October 2024: the crowd at a Kamala Harris rally under “Vote early” banners, in one of '
                         'the seven swing states of the election.'),
             'credit': 'Photo: SecretName101, CC BY 4.0'},
            {'annee': '1992', 'repere': '11 Oct · Three candidates on stage',
             'titre': 'Primaries pick the nominees, and the voting system locks the country into a two-party system.',
             'texte': ('<strong>Primary</strong> voters choose the nominee; the party convention merely crowns them. With winner-take-all, '
                       'a third candidate stands no chance: in 1992, <strong>Ross Perot</strong> won nearly 19% of the vote and '
                       '<strong>not a single</strong> elector.'),
             'legende': ('St. Louis, Missouri, 11 October 1992: George Bush (seen from behind), Ross Perot (in the background) and Bill Clinton at their '
                         'podiums during the first three-way presidential debate.'),
             'credit': 'Photo: George Bush Presidential Library, public domain'},
            {'annee': '2000', 'repere': '12 Dec · The Supreme Court decides',
             'titre': 'The Electoral College can elect the runner-up in the popular vote, which weakens the president’s legitimacy.',
             'texte': ('In 2000, George W. Bush won thanks to <strong>Florida</strong>, carried by a few hundred votes after the recount '
                       'was stopped, while Al Gore had more votes nationwide. In 2016, Hillary Clinton led Donald Trump by nearly '
                       '<strong>3 million</strong> votes, and lost. The winner is then accused of governing <strong>without a '
                       'majority</strong>.'),
             'legende': ('Washington, 3 December 2000: outside the Supreme Court, one sign asks to “let the votes count”, another '
                         'says “Al don’t give up”.'),
             'credit': 'Photo: Elvert Barnes, CC BY-SA 2.0'},
            {'annee': '2021', 'repere': '6 Jan · The attack on the Capitol',
             'titre': 'Certification, long a mere formality, has become the weak point of the election.',
             'texte': ('In early January, Congress counts the electors’ votes and declares the winner. In 2021, Donald Trump pressed his '
                       'vice president to <strong>reject</strong> some results, and his supporters stormed the <strong>Capitol</strong> '
                       'to stop the session. Biden’s victory was certified that night, but the process had to be '
                       '<strong>locked down</strong>.'),
             'legende': ('Washington, 6 January 2021: a pro-Trump flag flies outside the Capitol, on the day Congress certified Joe '
                         'Biden’s victory.'),
             'credit': 'Photo: Voice of America, public domain'},
        ],
        'chiffres': [
            {'etiquette': 'Electoral votes won in 2024', 'grand': '312',
             'barres': [('Donald Trump', '312', 312, 'r'), ('Majority needed', '270', 270, 'c'),
                        ('Kamala Harris', '226', 226, 'e')],
             'texte': ('Trump also won the <strong>popular vote</strong>, with 49.8% against 48.3%: a first for a Republican since '
                       '<strong>2004</strong>.')},
            {'etiquette': 'Trump in 2024: votes and electors', 'grand': '58%',
             'barres': [('Share of the vote', '49.8%', 49.8, 'e'), ('Share of the electors', '58%', 58, 'r')],
             'texte': ('<strong>Winner-take-all</strong> inflates the victory: a lead of one and a half points in votes becomes a '
                       '<strong>large majority</strong> of electors.')},
            {'etiquette': '2024 rallies held in the 7 swing states', 'grand': '94%',
             'barres': [('7 swing states', '246', 246, 'r'), ('43 other states and DC', '16', 16, 'e')],
             'texte': ('After the conventions, almost all the <strong>rallies</strong> of both campaigns took place in seven states; '
                       'the rest were <strong>ignored</strong>.')},
            {'etiquette': 'Electoral votes of the popular vote compact states', 'grand': '222',
             'barres': [('Member states', '222', 222, 'r'), ('Threshold to take effect', '270', 270, 'e')],
             'texte': ('These states pledge their electors to the <strong>national winner</strong>, but only once they are numerous '
                       'enough to <strong>decide</strong> the election.')},
        ],
        'dates_s': 'the most recent first: when the Electoral College breaks down, and how it is fixed',
        'sens': {'v': '▲ The rules are tightened', 'r': '▼ The result is contested'},
        'dates': [
            {'date': '29 Dec 2022', 'sens': 'v', 'titre': 'The Electoral Count Reform Act',
             'texte': ('The vice president’s role becomes purely <strong>ceremonial</strong>, and objecting to a state’s votes now '
                       'takes <strong>one fifth</strong> of each chamber.')},
            {'date': '14 Dec 2020', 'sens': 'r', 'titre': 'Fake electors',
             'texte': ('In seven states won by Biden, Republicans sign <strong>fake certificates</strong> giving their votes to Trump, '
                       'to sow doubt in <strong>Congress</strong>.')},
            {'date': '6 July 2020', 'sens': 'v', 'titre': '“Faithless” electors can be punished',
             'texte': ('The Supreme Court unanimously allows states to <strong>punish</strong> an elector who does not vote for the '
                       '<strong>pledged</strong> candidate.')},
            {'date': '19 Dec 2016', 'sens': 'r', 'titre': 'Seven electors defect',
             'texte': ('Two Republicans and five Democrats vote for <strong>other names</strong> than their party’s, without changing '
                       'the <strong>result</strong>.')},
            {'date': '9 Feb 1825', 'sens': 'r', 'titre': 'The House chooses the president',
             'texte': ('With no candidate holding a majority of electors, the House elects <strong>John Quincy Adams</strong>, who '
                       'trailed <strong>Andrew Jackson</strong> in votes.')},
        ],
        'article_resume': ('A week before the 3 November 2026 elections, Donald Trump holds <strong>rally</strong> after rally in seven '
                           'states he won in 2024, even in <strong>Kansas</strong>, a Republican stronghold where his candidates are '
                           'under threat.'),
        'sources': [
            {'date': '21 Nov 2026',
             'texte': ('With <strong>Virginia</strong> on board, the popular vote compact has 222 electoral votes; at 270, it would '
                       'immediately face <strong>legal challenges</strong>.')},
            {'date': '15 Aug 2026',
             'texte': ('Democrats give the first 2028 primary to <strong>South Carolina</strong>, a more diverse state, and drop '
                       '<strong>Iowa</strong> from the early states.')},
            {'date': '6 Jan 2025',
             'texte': ('Under the <strong>new rules</strong>, Congress certifies Trump’s victory without a single objection, with '
                       'Kamala Harris presiding over the <strong>session</strong>.')},
        ],
    },
}
