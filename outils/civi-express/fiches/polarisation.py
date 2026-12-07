"""Fiche express États-Unis n° 15 : La polarisation démocrates / républicains (décembre 2026).

Faite le 7 décembre 2026. Ne reprend ni les médias et la polarisation (fiche 41, à venir), ni la guerre culturelle (33),
ni le shutdown (fiche 10), ni l'assaut du Capitole (fiche 12), ni le gerrymandering (fiche 14), ni Garland (fiche 11).

Faits vérifiés le 7 décembre 2026 (recherche web) :
- Pew Research Center (2014 et août 2022) : opinion « très défavorable » de l'autre parti, 17 % des républicains et 16 % des
  démocrates en 1994, 62 % et 54 % en 2022.
- Pew, août 2022 (enquête du 27 juin au 4 juillet) : 72 % des républicains jugent les démocrates plus immoraux que les
  autres Américains (47 % en 2016) ; 63 % des démocrates disent la même chose des républicains.
- Pew, 10 mars 2022 (scores DW-NOMINATE de Voteview) : environ deux douzaines de modérés au Congrès, contre plus de 160 en
  1971-1972 ; plus aucun chevauchement entre les partis à la Chambre depuis le départ de Benjamin Gilman, au Sénat depuis
  celui de Zell Miller (2004).
- Gallup, août 2025 : 93 % des républicains approuvent Trump, 1 % des démocrates ; écart de 92 points, record égalé.
- Gallup, 30 novembre 2026 (enquête du 4 au 19 novembre) : satisfaction des républicains tombée de 55 % à 39 % après les
  midterms, 5 % chez les démocrates, 18 % dans tout le pays.
- Pew, 23 juillet 2026 (enquête du 6 au 12 juillet) : 58 % des électeurs républicains préfèrent un candidat qui pousse les
  priorités du parti plutôt qu'un candidat qui cherche le compromis ; côté démocrate, 52 % contre 48 %.
- UC Davis (Violence Prevention Research Program), juin 2026 : opinions sur la violence politique presque stables depuis
  2025 ; environ 35 % jugent la violence souvent ou toujours justifiée pour au moins un des 20 objectifs proposés.
- Charlie Kirk tué par balle le 10 septembre 2025 à l'Utah Valley University d'Orem (PBS, NBC, MPR).
- Citation d'Obama, discours d'ouverture de la convention démocrate, Boston, 27 juillet 2004 (transcriptions NPR, Teaching
  American History ; l'American Presidency Project écrit « there's not »).
- Article du site : « Le dividende Trump », 9 septembre 2026.
De mémoire (non revérifié en ligne) : élection du 3 novembre 1964 (Goldwater gagne l'Arizona et cinq États du Grand Sud) ;
élections du 8 novembre 1994 (les républicains prennent la Chambre pour la première fois depuis quarante ans) ; « panier de
déplorables » d'Hillary Clinton, 9 septembre 2016 ; couleurs rouge et bleue fixées par les télévisions en 2000 ; tentative
d'assassinat de Butler, 13 juillet 2024 ; meurtre de Melissa Hortman, 14 juin 2025 ; loi sur les infrastructures signée le
15 novembre 2021 (19 sénateurs républicains) ; Obamacare promulgué le 23 mars 2010 sans voix républicaine ; mise en
accusation de Clinton le 19 décembre 1998, acquitté en février 1999 ; réforme de la Sécurité sociale signée le 20 avril 1983.
Liens des sources (Gallup, Pew, UC Davis) non testables depuis la session (sites bloqués), pris dans les résultats de
recherche. Vidéo PBS NewsHour vérifiée par oEmbed.
"""

FICHE = {
    'slug': 'la-polarisation-democrates-republicains',
    'surligne': 'rgba(220,60,50,.18)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'La polarisation',
             'titre_fr': 'La polarisation démocrates / républicains · Civilisation anglophone',
             'titre_en': 'Polarization: Democrats vs Republicans · Civilisation anglophone',
             'description': ('Fiche express sur la polarisation aux États-Unis : le Sud qui change de camp, un Congrès sans '
                             'modérés, la haine de l’autre parti, la fracture villes-campagnes et la violence politique. '
                             'En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '35% 50%'},
    'idees': [
        {'img': 'goldwater', 'cadre': '50% 38%'},
        {'img': 'gingrich', 'cadre': '50% 50%'},
        {'img': 'deplorable', 'cadre': '50% 35%'},
        {'img': 'carte', 'cadre': '50% 30%'},
        {'img': 'kirk', 'cadre': '50% 60%'},
    ],
    'images': {
        'heros': 'images/polar-heros.webp',
        'goldwater': 'images/polar-goldwater-1964.webp',
        'gingrich': 'images/polar-gingrich-clinton.webp',
        'deplorable': 'images/polar-deplorable-2016.webp',
        'carte': 'images/polar-carte-comtes-2024.webp',
        'kirk': 'images/polar-memorial-uvu-2025.webp',
        'article': '../../../../actualites/en/images/trump-dividende-5000-dollars-midterms-2026.webp',
    },
    'mots': [
        ('polarization', 'la polarisation'),
        ('affective polarization', 'la polarisation affective (hostilité envers l’autre camp)'),
        ('a party-line vote', 'un vote parti contre parti'),
        ('bipartisan', 'soutenu par les deux partis'),
        ('a moderate', 'un modéré'),
        ('to reach across the aisle', 'tendre la main à l’autre camp'),
        ('common ground', 'un terrain d’entente'),
        ('to demonize', 'diaboliser'),
        ('the urban-rural divide', 'la fracture villes-campagnes'),
        ('political violence', 'la violence politique'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/trump-dividende-5000-dollars-midterms-2026.html',
        'img': 'article',
        'alt': 'Donald Trump au pupitre lors d’un meeting',
        'meta': 'États-Unis · septembre 2026',
        'titre': '« Le dividende Trump » : 5 000 dollars promis à chaque Américain si les républicains gagnent les midterms',
    },
    'sources': [
        {'org': 'Gallup', 'fond': '#e6edf9', 'coul': '#1f4e96',
         'liens': [('https://news.gallup.com/poll/717371/satisfaction-drops-republicans-mood-sours.aspx',
                    'Gallup : U.S. satisfaction drops as Republicans’ mood sours')]},
        {'org': 'Pew Research', 'fond': '#fdeee6', 'coul': '#b4471a',
         'liens': [('https://www.pewresearch.org/politics/2026/07/23/should-congressional-candidates-seek-common-ground-or-push-hard-for-party-priorities/',
                    'Pew : Common ground or party priorities?'),
                   ('https://youtu.be/5cVSR8MSJvw', '▶ PBS NewsHour : Robert Putnam on how America became so polarized')]},
        {'org': 'UC Davis', 'fond': '#e0f2ef', 'coul': '#16705f',
         'liens': [('https://health.ucdavis.edu/news/headlines/attitudes-toward-political-violence-remain-steady-according-to-new-study/2026/06',
                    'UC Davis : Little shift in views on political violence')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 15 · à lire en 5 minutes',
        'maj': '7 décembre 2026',
        'titre_h1': 'La<br>polarisation',
        'intro': ('Aux États-Unis, démocrates et républicains ne s’opposent plus seulement sur des programmes : ils vivent dans '
                  'des <strong>mondes séparés</strong>, avec leurs territoires, leurs valeurs et leurs modes de vie. Au Congrès, '
                  'le <strong>compromis</strong> est devenu rare ; dans le pays, beaucoup voient l’autre camp comme une '
                  '<strong>menace</strong>. Cette fracture pèse sur toute la vie démocratique.'),
        'citation': ('« Il n’y a pas une Amérique libérale et une Amérique conservatrice ; il y a les '
                     '<span style="white-space:nowrap">États-Unis d’Amérique. »</span>'),
        'citation_src': ('Barack Obama, candidat au Sénat, discours à la convention démocrate, Boston, 27 juillet 2004 '
                         '(« There is not a liberal America and a conservative America; there is the United States of '
                         'America », traduit)'),
        'heros_alt': 'Dans une foule hérissée de drapeaux américains et d’un drapeau antifasciste, une femme crie face à une autre femme',
        'heros_legende': 'Washington, 4 mars 2017 : pendant une « marche pour Trump », partisans du président et contre-manifestants se font face, sous un drapeau antifasciste.',
        'heros_credit': 'Photo : Ted Eytan, CC BY-SA 2.0',
        'idees': [
            {'annee': '1964', 'repere': '3 nov. · Goldwater gagne le Grand Sud',
             'titre': 'Le Sud conservateur a changé de camp, et chaque parti est devenu un bloc.',
             'texte': ('Longtemps, chaque parti mêle <strong>conservateurs et progressistes</strong>. En 1964, le républicain '
                       'Goldwater, hostile à la loi sur les droits civiques, gagne cinq États du <strong>Grand Sud</strong>, fief '
                       'démocrate depuis des décennies. Le Sud blanc bascule ensuite à droite, les libéraux du Nord à gauche : '
                       'chaque parti devient un <strong>bloc</strong>.'),
             'legende': 'Burbank (Californie), 19 mars 1964 : Barry Goldwater, entouré de sa famille, salue ses partisans pendant sa campagne présidentielle.',
             'credit': 'Photo : Los Angeles Times / bibliothèque de l’UCLA, CC BY 4.0'},
            {'annee': '1994', 'repere': '8 nov. · La « révolution » Gingrich',
             'titre': 'Au Congrès, les deux partis ne se croisent plus : chacun vote avec son camp.',
             'texte': ('En 1994, les républicains de Newt <strong>Gingrich</strong> prennent la Chambre pour la première fois '
                       'depuis quarante ans, avec un style de combat : l’adversaire devient un ennemi. Depuis le milieu des '
                       'années 2000, aucun républicain ne vote plus à gauche qu’un démocrate. Les grandes lois passent '
                       '<strong>parti contre parti</strong>.'),
             'legende': 'Washington, 30 décembre 1995 : Bill Clinton et Newt Gingrich, président de la Chambre, négocient le budget à la Maison-Blanche, en plein bras de fer entre les deux partis.',
             'credit': 'Photo : Robert McNeely / Maison-Blanche, domaine public'},
            {'annee': '2016', 'repere': '9 sept. · Le « panier de déplorables »',
             'titre': 'On ne se dispute plus seulement sur des idées : on se méfie de l’autre camp, et on le méprise.',
             'texte': ('Les politologues parlent de <strong>polarisation affective</strong> : c’est l’hostilité envers l’autre '
                       'parti qui grandit. En 2016, Hillary Clinton range la moitié des électeurs de Trump dans un « panier de '
                       'déplorables » ; ils en font un <strong>badge</strong>. Beaucoup jugent l’autre camp '
                       '<strong>malhonnête</strong>, voire immoral.'),
             'legende': 'Clive (Iowa), 13 septembre 2016 : à un meeting de Donald Trump, une pancarte répond à Hillary Clinton : « Je ne suis pas “déplorable”, juste un Américain qui travaille dur et paie ses impôts ».',
             'credit': 'Photo : Max Goldberg, CC BY 2.0'},
            {'annee': '2000', 'repere': '7 nov. · L’Amérique rouge et bleue',
             'titre': 'La fracture passe par le territoire : les villes votent démocrate, les campagnes républicain.',
             'texte': ('Les Américains vivent de plus en plus entourés de gens qui votent comme eux : c’est le « <strong>grand '
                       'tri</strong> ». Les grandes villes et les diplômés penchent à gauche, les zones rurales et les '
                       'non-diplômés à droite. Depuis 2000, la carte électorale oppose une Amérique <strong>rouge</strong>, '
                       'républicaine, et une Amérique bleue.'),
             'legende': 'Présidentielle de 2024, résultats par comté : en rouge les comtés gagnés par Donald Trump, en bleu ceux de Kamala Harris, surtout des villes ; plus la couleur est foncée, plus l’écart est grand.',
             'credit': 'Carte : Born Isopod, CC BY 4.0'},
            {'annee': '2025', 'repere': '10 sept. · Charlie Kirk assassiné',
             'titre': 'La haine politique finit par tuer : la violence menace la démocratie elle-même.',
             'texte': ('En juin 2025, une élue démocrate du Minnesota est tuée chez elle. Le 10 septembre, le militant '
                       'conservateur <strong>Charlie Kirk</strong> est abattu sur un campus de l’Utah. Chaque camp accuse '
                       'l’autre d’attiser la <strong>violence</strong>, et beaucoup d’élus craignent désormais pour leur '
                       '<strong>sécurité</strong>.'),
             'legende': 'Orem (Utah), 17 septembre 2025 : fleurs, drapeaux et messages à la craie sur le campus de l’Utah Valley University, une semaine après le meurtre de Charlie Kirk.',
             'credit': 'Photo : RandomAmericanTeen, domaine public (CC0)'},
        ],
        'chiffres': [
            {'etiquette': 'Républicains qui ont une très mauvaise opinion des démocrates', 'grand': '62 %',
             'barres': [('1994', '17 %', 17, 'e'), ('2022', '62 %', 62, 'r')],
             'texte': ('Côté démocrate, la part passe de 16 % à 54 % : l’<strong>hostilité</strong> envers l’autre parti a plus '
                       'que triplé.')},
            {'etiquette': 'Élus modérés au Congrès', 'grand': '≈ 24',
             'barres': [('1971-1972', '160+', 160, 'e'), ('2022', '≈ 24', 24, 'r')],
             'texte': ('Le <strong>centre</strong> a presque disparu : il ne reste que deux douzaines d’élus entre les deux '
                       'camps.')},
            {'etiquette': 'Américains qui approuvent Trump, selon leur parti (août 2025)', 'grand': '92 points',
             'barres': [('Républicains', '93 %', 93, 'r'), ('Démocrates', '1 %', 1, 'e')],
             'texte': ('L’<strong>écart</strong> le plus large jamais mesuré par Gallup : chaque camp juge le président à '
                       'l’opposé de l’autre.')},
            {'etiquette': 'Républicains qui jugent les démocrates plus immoraux que les autres Américains', 'grand': '72 %',
             'barres': [('2016', '47 %', 47, 'e'), ('2022', '72 %', 72, 'r')],
             'texte': ('Côté démocrate, 63 % disent la même chose des républicains : on ne voit plus un '
                       '<strong>adversaire</strong>, mais un ennemi.')},
        ],
        'dates_s': 'la plus récente en premier : quand les deux camps s’entendent, et quand le fossé se creuse',
        'sens': {'v': '▲ Les deux camps s’entendent', 'r': '▼ Le fossé se creuse'},
        'dates': [
            {'date': '13 juil. 2024', 'sens': 'r', 'titre': 'Trump visé par un tireur',
             'texte': ('À Butler (Pennsylvanie), un tireur blesse <strong>Donald Trump</strong> à l’oreille pendant un meeting et '
                       'tue un spectateur ; les appels au <strong>calme</strong> durent peu.')},
            {'date': '15 nov. 2021', 'sens': 'v', 'titre': 'Une loi votée par les deux camps',
             'texte': ('Joe Biden signe la loi sur les <strong>infrastructures</strong> (routes, ponts, internet), votée au Sénat '
                       'avec 19 voix <strong>républicaines</strong>, une exception.')},
            {'date': '23 mars 2010', 'sens': 'r', 'titre': 'Obamacare sans un seul républicain',
             'texte': ('La réforme de l’<strong>assurance santé</strong> de Barack Obama est promulguée : aucun élu républicain '
                       'ne l’a votée, et le parti promet de l’<strong>abroger</strong>.')},
            {'date': '19 déc. 1998', 'sens': 'r', 'titre': 'Clinton mis en accusation',
             'texte': ('La Chambre, républicaine, met Bill Clinton en accusation presque <strong>parti contre parti</strong> ; le '
                       'Sénat l’<strong>acquitte</strong> en février 1999.')},
            {'date': '20 avr. 1983', 'sens': 'v', 'titre': 'Reagan et O’Neill sauvent les retraites',
             'texte': ('Le président républicain et le chef démocrate de la Chambre s’accordent pour sauver la <strong>Sécurité '
                       'sociale</strong> : cotisations relevées, âge de la retraite <strong>repoussé</strong>.')},
        ],
        'article_resume': ('Le 9 septembre 2026, à Dallas, Donald Trump promet <strong>5 000 dollars</strong> à chaque adulte, '
                           'mais seulement si les républicains gardent le Congrès ; les démocrates dénoncent un '
                           '<strong>achat de votes</strong>.'),
        'sources': [
            {'date': '30 nov. 2026',
             'texte': ('Après la défaite de leur parti aux midterms, la satisfaction des <strong>républicains</strong> tombe de '
                       '55 % à 39 % ; celle des démocrates reste à <strong>5 %</strong>.')},
            {'date': '23 juil. 2026',
             'texte': ('58 % des électeurs républicains préfèrent un candidat qui se bat pour son camp plutôt qu’un candidat qui '
                       'cherche le <strong>compromis</strong> ; les démocrates sont <strong>partagés</strong>.')},
            {'date': 'juin 2026',
             'texte': ('Plus d’un tiers des Américains jugent la violence justifiée pour au moins une cause politique : une part '
                       '<strong>presque stable</strong> depuis 2025, mais <strong>inquiétante</strong>.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 15 · 5-minute read',
        'maj': '7 December 2026',
        'titre_h1': 'Polarization',
        'intro': ('In the United States, Democrats and Republicans no longer just disagree on policies: they live in '
                  '<strong>separate worlds</strong>, with their own places, values and ways of life. In Congress, '
                  '<strong>compromise</strong> has become rare; across the country, many see the other side as a '
                  '<strong>threat</strong>. This divide weighs on the whole of democratic life.'),
        'citation': ('“There is not a liberal America and a conservative America; there is the United States of '
                     '<span style="white-space:nowrap">America.”</span>'),
        'citation_src': 'Barack Obama, Senate candidate, keynote address at the Democratic National Convention, Boston, 27 July 2004',
        'heros_alt': 'In a crowd bristling with American flags and an antifascist flag, a woman shouts at another woman',
        'heros_legende': 'Washington, 4 March 2017: during a “March 4 Trump”, the president’s supporters and counter-protesters face off under an antifascist flag.',
        'heros_credit': 'Photo: Ted Eytan, CC BY-SA 2.0',
        'idees': [
            {'annee': '1964', 'repere': '3 Nov · Goldwater wins the Deep South',
             'titre': 'The conservative South switched sides, and each party became a bloc.',
             'texte': ('For a long time, each party mixed <strong>conservatives and liberals</strong>. In 1964, Republican Barry '
                       'Goldwater, who opposed the Civil Rights Act, won five states of the <strong>Deep South</strong>, a '
                       'Democratic stronghold for decades. The white South then drifted right and Northern liberals left: each '
                       'party became a <strong>bloc</strong>.'),
             'legende': 'Burbank, California, 19 March 1964: Barry Goldwater, with his family, waves to supporters during his presidential campaign.',
             'credit': 'Photo: Los Angeles Times / UCLA Library, CC BY 4.0'},
            {'annee': '1994', 'repere': '8 Nov · The Gingrich “revolution”',
             'titre': 'In Congress, the two parties no longer overlap: each member votes with their side.',
             'texte': ('In 1994, Newt <strong>Gingrich</strong>’s Republicans won the House for the first time in forty years, '
                       'with a combative style: opponents became enemies. Since the mid-2000s, no Republican has voted to the '
                       'left of any Democrat. Major laws pass on a <strong>party-line</strong> vote.'),
             'legende': 'Washington, 30 December 1995: Bill Clinton and House Speaker Newt Gingrich negotiate the budget at the White House, in the middle of a standoff between the two parties.',
             'credit': 'Photo: Robert McNeely / White House, public domain'},
            {'annee': '2016', 'repere': '9 Sept · The “basket of deplorables”',
             'titre': 'It is no longer just about ideas: people distrust the other side, and despise it.',
             'texte': ('Political scientists call it <strong>affective polarization</strong>: what grows is hostility toward the '
                       'other party. In 2016, Hillary Clinton put half of Trump’s voters in a “basket of deplorables”; they '
                       'wore the word as a <strong>badge</strong>. Many see the other side as <strong>dishonest</strong>, even '
                       'immoral.'),
             'legende': 'Clive, Iowa, 13 September 2016: at a Donald Trump rally, a sign answers Hillary Clinton: “I’m not deplorable, I’m just a hard working, tax paying American”.',
             'credit': 'Photo: Max Goldberg, CC BY 2.0'},
            {'annee': '2000', 'repere': '7 Nov · Red and blue America',
             'titre': 'The divide runs through the map: cities vote Democratic, the countryside Republican.',
             'texte': ('Americans increasingly live among people who vote like them: this is the “<strong>Big Sort</strong>”. Big '
                       'cities and college graduates lean left, rural areas and voters without a degree lean right. Since 2000, '
                       'the electoral map has pitted a Republican <strong>red</strong> America against a blue one.'),
             'legende': '2024 presidential election, results by county: in red, counties won by Donald Trump; in blue, those won by Kamala Harris, mostly cities; the darker the color, the wider the margin.',
             'credit': 'Map: Born Isopod, CC BY 4.0'},
            {'annee': '2025', 'repere': '10 Sept · Charlie Kirk assassinated',
             'titre': 'Political hatred ends up killing: violence threatens democracy itself.',
             'texte': ('In June 2025, a Democratic lawmaker in Minnesota was killed at home. On 10 September, conservative activist '
                       '<strong>Charlie Kirk</strong> was shot dead on a Utah campus. Each side accuses the other of stoking '
                       '<strong>violence</strong>, and many lawmakers now fear for their <strong>safety</strong>.'),
             'legende': 'Orem, Utah, 17 September 2025: flowers, flags and chalk messages on the Utah Valley University campus, a week after Charlie Kirk’s killing.',
             'credit': 'Photo: RandomAmericanTeen, public domain (CC0)'},
        ],
        'chiffres': [
            {'etiquette': 'Republicans with a very unfavorable view of Democrats', 'grand': '62%',
             'barres': [('1994', '17%', 17, 'e'), ('2022', '62%', 62, 'r')],
             'texte': ('Among Democrats, the share rose from 16% to 54%: <strong>hostility</strong> toward the other party has '
                       'more than tripled.')},
            {'etiquette': 'Moderates in Congress', 'grand': '≈ 24',
             'barres': [('1971-1972', '160+', 160, 'e'), ('2022', '≈ 24', 24, 'r')],
             'texte': ('The <strong>center</strong> has almost vanished: only about two dozen members sit between the two '
                       'camps.')},
            {'etiquette': 'Americans who approve of Trump, by party (August 2025)', 'grand': '92 points',
             'barres': [('Republicans', '93%', 93, 'r'), ('Democrats', '1%', 1, 'e')],
             'texte': ('The widest <strong>gap</strong> Gallup has ever measured: each side judges the president the opposite '
                       'way.')},
            {'etiquette': 'Republicans who see Democrats as more immoral than other Americans', 'grand': '72%',
             'barres': [('2016', '47%', 47, 'e'), ('2022', '72%', 72, 'r')],
             'texte': ('Among Democrats, 63% say the same about Republicans: they no longer see an <strong>opponent</strong>, '
                       'but an enemy.')},
        ],
        'dates_s': 'the most recent first: when the two sides work together, and when the gap widens',
        'sens': {'v': '▲ The two sides agree', 'r': '▼ The gap widens'},
        'dates': [
            {'date': '13 July 2024', 'sens': 'r', 'titre': 'Trump targeted by a gunman',
             'texte': ('In Butler, Pennsylvania, a gunman wounds <strong>Donald Trump</strong> in the ear at a rally and kills a '
                       'spectator; calls for <strong>calm</strong> do not last.')},
            {'date': '15 Nov 2021', 'sens': 'v', 'titre': 'A law passed by both sides',
             'texte': ('Joe Biden signs the <strong>infrastructure</strong> law (roads, bridges, broadband), passed in the Senate '
                       'with 19 <strong>Republican</strong> votes, an exception.')},
            {'date': '23 Mar 2010', 'sens': 'r', 'titre': 'Obamacare without a single Republican',
             'texte': ('Barack Obama’s <strong>health insurance</strong> reform becomes law: no Republican lawmaker voted for it, '
                       'and the party vows to <strong>repeal</strong> it.')},
            {'date': '19 Dec 1998', 'sens': 'r', 'titre': 'Clinton impeached',
             'texte': ('The Republican House impeaches Bill Clinton in a near <strong>party-line</strong> vote; the Senate '
                       '<strong>acquits</strong> him in February 1999.')},
            {'date': '20 Apr 1983', 'sens': 'v', 'titre': 'Reagan and O’Neill save pensions',
             'texte': ('The Republican president and the Democratic Speaker agree to rescue <strong>Social Security</strong>: '
                       'higher payroll taxes and a later <strong>retirement age</strong>.')},
        ],
        'article_resume': ('On 9 September 2026, in Dallas, Donald Trump promised <strong>$5,000</strong> to every adult, but '
                           'only if Republicans kept Congress; Democrats denounced it as <strong>vote buying</strong>.'),
        'sources': [
            {'date': '30 Nov 2026',
             'texte': ('After their party’s midterm defeat, <strong>Republicans</strong>’ satisfaction fell from 55% to 39%; '
                       'Democrats’ stays at <strong>5%</strong>.')},
            {'date': '23 July 2026',
             'texte': ('58% of Republican voters prefer a candidate who fights for their side over one who seeks '
                       '<strong>compromise</strong>; Democrats are <strong>split</strong>.')},
            {'date': 'June 2026',
             'texte': ('More than a third of Americans see violence as justified for at least one political cause: a share '
                       '<strong>nearly unchanged</strong> since 2025, but <strong>worrying</strong>.')},
        ],
    },
}
