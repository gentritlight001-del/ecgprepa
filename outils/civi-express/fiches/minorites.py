"""Fiche express États-Unis n° 21 : Les minorités (décembre 2026).

Faite à la demande du propriétaire (« fiche 21 »), le 7 décembre 2026. Périmètre : Amérindiens, Latinos, Asio-Américains
(description de la carte). Ne reprend ni l'esclavage, la ségrégation et le droit de vote des Noirs (fiches 02, 03, 14), ni
l'histoire de l'immigration, l'exclusion des Chinois de 1882 et les lois de 1924 et 1965 (fiche 19), ni la frontière, le
programme Bracero et la cession de 1848 (fiche 20), ni la fin de la discrimination positive (fiche 11), ni la citoyenneté des
Amérindiens de 1924 (fiche 14).

Faits vérifiés le 7 décembre 2026 (recherche web ; pewresearch.org, npr.org, archives.gov, census.gov et la plupart des sites
sont bloqués pour les outils de la session : liens lus dans les résultats de recherche, pas ouverts) :
- Census, estimations Vintage 2025 (1er juillet 2025, publiées le 25 juin 2026) : Hispaniques 20,5 % de 341,8 millions (≈ 70,1 M) ;
  Blancs non hispaniques 56,1 %.
- Pew Research Center, électeurs vérifiés (26 juin 2025) : vote hispanique pour Trump 28 % en 2016, 36 % en 2020, 48 % en 2024
  (Harris 51 %).
- Pew, 16 octobre 2026 : sondage du 28 septembre au 4 octobre, démocrates 51 %, républicains 24 % chez les Latinos inscrits.
- Midterms du 3 novembre 2026 : forte poussée démocrate chez les Latinos (UnidosUS, BSP Research, AP pour le Texas ; chiffres
  exacts non lus sur les pages d'origine, donc pas de pourcentage sur la fiche).
- Ministère de l'Intérieur, rapport du 30 juillet 2024 : 417 pensionnats fédéraux (1819-1969), au moins 973 enfants morts ;
  excuses de Joe Biden, Gila River (Arizona), 25 octobre 2024.
- Carlisle ouvre le 1er novembre 1879 ; Richard Henry Pratt, discours de 1892 à Denver (National Conference of Charities and
  Correction) : « Kill the Indian in him, and save the man » (Carlisle Indian School Digital Resource Center, Dickinson College).
- Décret 9066, 19 février 1942 ; environ 120 000 personnes d'origine japonaise, « nearly 70,000 » citoyens (National Archives).
- Civil Liberties Act signé par Reagan le 10 août 1988 : excuses et 20 000 dollars par survivant.
- William Petersen, « Success Story, Japanese-American Style », New York Times Magazine, 9 janvier 1966.
- Pew (12 juillet 2018, données de 2016) : rapport de revenus 90/10 de 10,7 chez les Asiatiques, 9,8 chez les Noirs, 7,8 chez
  les Blancs et les Hispaniques (10,7 lu dans CBS News qui cite Pew ; 9,8 et 7,8 dans le texte de Pew).
- Atlanta, 16 mars 2021 : huit morts dont six femmes d'origine asiatique.
- McGirt v. Oklahoma, 9 juillet 2020, 5 voix contre 4 : la réserve des Creeks n'a jamais été abolie.
- Lumbees : reconnaissance fédérale par la loi de programmation militaire signée le 18 décembre 2025 (Sénat, Tillis ; NPR / OPB
  du 21 décembre 2025), après une demande commencée en 1888.
- Vidéo : Associated Press, « Biden apologizes to Native Americans for ‘sin’ of a 150-year-old boarding school policy »
  (oEmbed vérifié).
De mémoire (non revérifié en ligne) : Indian Removal Act du 28 mai 1830 et « piste des larmes » (plusieurs milliers de morts
cherokees) ; 574 tribus reconnues avant les Lumbees, d'où 575 ; Korematsu v. United States (18 décembre 1944) ; occupation de
Wounded Knee du 27 février 1973, 71 jours ; « grave injustice » dans le texte de la loi de 1988.
"""

FICHE = {
    'slug': 'les-minorites',
    'surligne': 'rgba(100,140,200,.24)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Les minorités',
             'titre_fr': 'Les minorités · Civilisation anglophone',
             'titre_en': 'Minorities in America · Civilisation anglophone',
             'description': ('Fiche express sur les minorités américaines : les nations amérindiennes, les pensionnats '
                             'indiens, l’internement des Japonais-Américains, le vote latino et le mythe de la « minorité '
                             'modèle ». En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '45% 40%'},
    'idees': [
        {'img': 'deportations', 'cadre': '50% 50%'},
        {'img': 'carlisle', 'cadre': '50% 40%'},
        {'img': 'internement', 'cadre': '50% 35%'},
        {'img': 'latinos', 'cadre': '50% 50%'},
        {'img': 'haine', 'cadre': '50% 50%'},
    ],
    'images': {
        'heros': 'images/minor-heros.webp',
        'deportations': 'images/minor-deportations.webp',
        'carlisle': 'images/minorites-torlino.webp',
        'internement': 'images/minorites-mochida.webp',
        'latinos': 'images/minor-latinos.webp',
        'haine': 'images/minor-stop-asian-hate.webp',
        'article': '../../../../actualites/en/images/bad-bunny-superbowl-2026.webp',
    },
    'mots': [
        ('a reservation', 'une réserve'),
        ('tribal sovereignty', 'la souveraineté des tribus'),
        ('a treaty', 'un traité'),
        ('a boarding school', 'un pensionnat'),
        ('forced assimilation', 'l’assimilation forcée'),
        ('an internment camp', 'un camp d’internement'),
        ('redress', 'la réparation'),
        ('the model minority', 'la minorité modèle'),
        ('a hate crime', 'un crime de haine'),
        ('the Latino vote', 'le vote latino'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/bad-bunny-superbowl-2026.html',
        'img': 'article',
        'alt': 'Bad Bunny, tout de blanc vêtu, chante debout sur le toit d’un pick-up, entouré de danseurs, devant la foule du stade',
        'meta': 'États-Unis · février 2026',
        'titre': 'Bad Bunny au Super Bowl LX : la scène la plus regardée du monde devient un manifeste portoricain',
    },
    'sources': [
        {'org': 'Pew Research Center', 'fond': '#e3f2ec', 'coul': '#16704f',
         'liens': [('https://www.pewresearch.org/race-and-ethnicity/2026/10/16/how-latino-voters-are-experiencing-the-2026-'
                    'midterm-elections/',
                    'Pew : How Latino voters are experiencing the midterms')]},
        {'org': 'NPR', 'fond': '#e6edf9', 'coul': '#1f4e96',
         'liens': [('https://www.opb.org/article/2025/12/21/lumbee-tribe-gains-federal-acknowledgement-sought-since-1888',
                    'NPR : The Lumbee Tribe gains federal recognition')]},
        {'org': 'Associated Press', 'fond': '#fdeaea', 'coul': '#b0262c',
         'liens': [('https://youtu.be/wLCC9Z9kEW8', '▶ AP : Biden apologizes for the boarding schools (2 min)')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 21 · à lire en 5 minutes',
        'maj': '7 décembre 2026',
        'titre_h1': 'Les minorités',
        'intro': ('Plus de <strong>quatre Américains sur dix</strong> appartiennent aujourd’hui à une minorité. Mais le mot '
                  'range ensemble des histoires qui n’ont rien de commun : des nations conquises sur leur propre sol, des '
                  'immigrés d’Amérique latine et d’Asie, des citoyens traités en <strong>étrangers</strong> à cause de leurs '
                  'origines. Chacune a son histoire, ses <strong>blessures</strong> et ses propres combats pour l’égalité.'),
        'citation': '« Tout ce qu’il y a d’indien dans la race doit mourir. Tuer l’Indien en lui, et sauver <span style="white-space:nowrap">l’homme. »</span>',
        'citation_src': ('Richard Henry Pratt, fondateur de l’école indienne de Carlisle, discours à Denver, 1892 '
                         '(« All the Indian there is in the race should be dead. Kill the Indian in him, and save the man », traduit)'),
        'heros_alt': 'Une rangée de danseurs amérindiens en costumes de franges multicolores, coiffes de plumes et broderies de perles',
        'heros_legende': 'Washington, 12 août 2007 : des danseurs de la « grass dance » au National Pow Wow organisé par le musée national des Amérindiens.',
        'heros_credit': 'Photo : Cynthia Frankenburg / Smithsonian Institution, domaine public',
        'idees': [
            {'annee': '1830', 'repere': '28 mai · L’Indian Removal Act',
             'titre': 'Les Amérindiens ne sont pas une minorité comme les autres : ce sont des nations dépossédées.',
             'texte': ('La loi de 1830 <strong>déporte</strong> les peuples du Sud-Est à l’ouest du Mississippi : des '
                       'milliers de Cherokees meurent sur la « piste des larmes ». Mais les tribus restent des '
                       '<strong>nations</strong>, liées à Washington par des traités : 575 sont reconnues aujourd’hui.'),
             'legende': 'Les déportations des années 1830 : les routes suivies par les Cherokees, les Chickasaws, les Choctaws, les Creeks et les Séminoles jusqu’au Territoire indien, l’actuel Oklahoma.',
             'credit': 'Carte : Nikater / Wikimedia Commons, domaine public'},
            {'annee': '1879', 'repere': '1er nov. · L’école de Carlisle ouvre',
             'titre': 'Pour les assimiler, l’État a arraché des générations d’enfants à leur culture.',
             'texte': ('Dans plus de <strong>400 pensionnats</strong>, on coupe les cheveux des enfants, on leur interdit leur '
                       'langue et leur religion. Au moins <strong>973</strong> y sont morts. Le système dure '
                       'cent cinquante ans : les derniers pensionnats fédéraux ne ferment qu’en 1969.'),
             'legende': ('École indienne de Carlisle (Pennsylvanie) : Tom Torlino, Navajo, à son arrivée en 1882, puis '
                         'quelques années plus tard, cheveux coupés et en costume.'),
             'credit': 'Photos : John N. Choate, Carlisle Indian School, domaine public'},
            {'annee': '1942', 'repere': '19 févr. · Le décret 9066',
             'titre': 'En 1942, l’Amérique enferme ses propres citoyens à cause de leurs origines.',
             'texte': ('Après Pearl Harbor, les Américains d’origine <strong>japonaise</strong> de la côte Ouest sont envoyés '
                       'dans des camps, sans procès ni preuve de trahison. En 1944, la Cour suprême valide le décret : la '
                       '<strong>peur</strong> l’emporte sur la Constitution.'),
             'legende': ('Hayward (Californie), 8 mai 1942 : la famille Mochida attend le bus pour le camp, une étiquette '
                         'numérotée accrochée à chaque manteau.'),
             'credit': 'Photo : Dorothea Lange / War Relocation Authority, domaine public'},
            {'annee': '2024', 'repere': '5 nov. · Le virage latino',
             'titre': 'Les Latinos sont la première minorité du pays, mais ils ne votent pas comme un bloc.',
             'texte': ('Mexicains, Portoricains, Cubains, Salvadoriens : le mot <strong>latino</strong> recouvre des pays, des '
                       'statuts et des opinions très différents. Les démocrates croyaient leur vote acquis ; en 2024, une part '
                       'record choisit Trump, sur l’<strong>économie</strong> et l’immigration.'),
             'legende': 'New York, 9 juin 2024 : le public du défilé portoricain sur la 5e Avenue, l’une des grandes fêtes latinos du pays.',
             'credit': 'Photo : Deans Charbal / Wikimedia Commons, CC BY-SA 4.0'},
            {'annee': '1966', 'repere': '9 janv. · La « minorité modèle »',
             'titre': 'Le mythe de la « minorité modèle » cache des écarts immenses et oppose les minorités entre elles.',
             'texte': ('La presse cite les Asio-Américains en exemple de réussite par le travail. Le cliché fait oublier les '
                       '<strong>réfugiés pauvres</strong> d’Asie du Sud-Est et sert à reprocher aux Noirs leurs revendications. '
                       'Il ne protège pas de la <strong>haine</strong> : l’Asiatique reste vu comme un étranger.'),
             'legende': 'Columbia (Maryland), 24 mars 2021 : rassemblement contre la haine anti-asiatique, huit jours après la tuerie d’Atlanta.',
             'credit': 'Photo : I’mInterestedInEverything / Wikimedia Commons, CC BY-SA 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'Part des Hispaniques dans la population', 'grand': '20,5 %',
             'barres': [('2000', '12,5 %', 12.5, 'e'), ('2025', '20,5 %', 20.5, 'r')],
             'texte': ('La <strong>première minorité</strong> du pays depuis le début des années 2000 : environ '
                       '<strong>70 millions</strong> de personnes, un Américain sur cinq.')},
            {'etiquette': 'Américains d’origine japonaise internés', 'grand': '120 000',
             'barres': [('Citoyens', '≈ 70 000', 70000, 'r'), ('Non-citoyens', '≈ 50 000', 50000, 'e')],
             'texte': ('La <strong>majorité</strong> étaient des citoyens nés aux États-Unis : enfermés pour leur '
                       '<strong>origine</strong>, pas pour un acte.')},
            {'etiquette': 'Vote latino pour Donald Trump', 'grand': '48 %',
             'barres': [('2016', '28 %', 28, 'e'), ('2020', '36 %', 36, 'e'), ('2024', '48 %', 48, 'r')],
             'texte': ('Vingt points gagnés en huit ans : un électorat que les démocrates croyaient <strong>acquis</strong> '
                       'devient <strong>disputé</strong>.')},
            {'etiquette': 'Écart de revenus entre riches et pauvres', 'grand': '× 10,7',
             'barres': [('Asiatiques', '× 10,7', 10.7, 'r'), ('Noirs', '× 9,8', 9.8, 'e'), ('Blancs', '× 7,8', 7.8, 'e')],
             'texte': ('En 2016, les Asio-Américains forment le groupe le plus <strong>inégal</strong> du pays : la '
                       '« minorité modèle » est une <strong>moyenne</strong> trompeuse.')},
        ],
        'dates_s': 'la plus récente en premier : les minorités s’affirment-elles ou sont-elles visées ?',
        'sens': {'v': '▲ Les minorités s’affirment', 'r': '▼ Les minorités visées'},
        'dates': [
            {'date': '3 nov. 2026', 'sens': 'v', 'titre': 'Le retour du vote latino',
             'texte': ('Aux élections de mi-mandat, les Latinos votent en masse et largement pour les <strong>démocrates</strong>, '
                       'sur fond de colère contre les <strong>expulsions</strong> et le coût de la vie.')},
            {'date': '16 mars 2021', 'sens': 'r', 'titre': 'La tuerie d’Atlanta',
             'texte': ('Un homme tue <strong>huit personnes</strong> dans trois salons de massage, dont six femmes d’origine '
                       'asiatique : le choc relance la lutte contre la <strong>haine anti-asiatique</strong>.')},
            {'date': '9 juil. 2020', 'sens': 'v', 'titre': 'L’arrêt McGirt',
             'texte': ('La Cour suprême juge que la réserve des Creeks, en Oklahoma, n’a jamais été abolie : les '
                       '<strong>traités</strong> signés au XIXe siècle <strong>s’appliquent</strong> toujours.')},
            {'date': '10 août 1988', 'sens': 'v', 'titre': 'Les excuses du Congrès',
             'texte': ('Ronald Reagan signe la loi qui reconnaît une « grave <strong>injustice</strong> » envers les '
                       'Japonais-Américains internés et verse <strong>20 000 dollars</strong> à chaque survivant.')},
            {'date': '27 févr. 1973', 'sens': 'v', 'titre': 'L’occupation de Wounded Knee',
             'texte': ('Des militants de l’<strong>American Indian Movement</strong> tiennent 71 jours le village du massacre '
                       'de 1890, dans le Dakota du Sud, pour dénoncer les <strong>traités</strong> bafoués.')},
        ],
        'article_resume': ('Le 8 février 2026, Bad Bunny chante en <strong>espagnol</strong> à la mi-temps du Super Bowl, '
                           'devant 128 millions de téléspectateurs : la culture latino s’affiche au cœur de l’Amérique, en '
                           'pleine politique d’<strong>expulsions</strong>.'),
        'sources': [
            {'date': '16 oct. 2026',
             'texte': ('Un mois avant les midterms, les Latinos inscrits préfèrent nettement les <strong>démocrates</strong>, '
                       'deux ans après leur <strong>virage</strong> vers Trump.')},
            {'date': '21 déc. 2025',
             'texte': ('Après <strong>137 ans</strong> de démarches, les Lumbees de Caroline du Nord obtiennent la '
                       '<strong>reconnaissance fédérale</strong>.')},
            {'date': '25 oct. 2024',
             'texte': ('Joe Biden présente les <strong>excuses officielles</strong> de l’État fédéral pour les pensionnats '
                       'indiens, un « péché » qui a duré <strong>150 ans</strong>.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 21 · 5-minute read',
        'maj': '7 December 2026',
        'titre_h1': 'Minorities in America',
        'intro': ('More than <strong>four Americans in ten</strong> now belong to a minority. But the word lumps together '
                  'stories that have nothing in common: nations conquered on their own land, immigrants from Latin America '
                  'and Asia, citizens treated as <strong>foreigners</strong> because of their origins. Each has its own history, its '
                  'own <strong>wounds</strong> and its own fight for equality.'),
        'citation': '“All the Indian there is in the race should be dead. Kill the Indian in him, and save the <span style="white-space:nowrap">man.”</span>',
        'citation_src': ('Richard Henry Pratt, founder of the Carlisle Indian School, speech in Denver, 1892'),
        'heros_alt': 'A row of Native American dancers in multicoloured fringed regalia, feather headdresses and beadwork',
        'heros_legende': 'Washington, 12 August 2007: grass dancers at the National Pow Wow hosted by the National Museum of the American Indian.',
        'heros_credit': 'Photo: Cynthia Frankenburg / Smithsonian Institution, public domain',
        'idees': [
            {'annee': '1830', 'repere': '28 May · The Indian Removal Act',
             'titre': 'Native Americans are not a minority like any other: they are dispossessed nations.',
             'texte': ('The 1830 law <strong>deports</strong> the peoples of the Southeast west of the Mississippi: thousands '
                       'of Cherokees die on the “Trail of Tears”. Yet the tribes remain <strong>nations</strong>, bound to '
                       'Washington by treaties: 575 are recognised today.'),
             'legende': 'The removals of the 1830s: the routes taken by the Cherokee, Chickasaw, Choctaw, Creek and Seminole to Indian Territory, today’s Oklahoma.',
             'credit': 'Map: Nikater / Wikimedia Commons, public domain'},
            {'annee': '1879', 'repere': '1 Nov · Carlisle school opens',
             'titre': 'To assimilate them, the state tore generations of children from their culture.',
             'texte': ('In more than <strong>400 boarding schools</strong>, children have their hair cut and are banned from '
                       'speaking their language or practising their religion. At least <strong>973</strong> died there. The '
                       'system lasted 150 years: the last federal schools closed only in 1969.'),
             'legende': ('Carlisle Indian School (Pennsylvania): Tom Torlino, a Navajo, on arrival in 1882, then a few years '
                         'later, hair cut and in a suit.'),
             'credit': 'Photos: John N. Choate, Carlisle Indian School, public domain'},
            {'annee': '1942', 'repere': '19 Feb · Executive Order 9066',
             'titre': 'In 1942, America locks up its own citizens because of their origins.',
             'texte': ('After Pearl Harbor, <strong>Japanese</strong> Americans on the West Coast are sent to camps, with no '
                       'trial and no evidence of disloyalty. In 1944, the Supreme Court upholds the order: '
                       '<strong>fear</strong> trumps the Constitution.'),
             'legende': ('Hayward, California, 8 May 1942: the Mochida family waits for the bus to the camp, a numbered tag '
                         'pinned to every coat.'),
             'credit': 'Photo: Dorothea Lange / War Relocation Authority, public domain'},
            {'annee': '2024', 'repere': '5 Nov · The Latino shift',
             'titre': 'Latinos are the country’s largest minority, but they do not vote as a bloc.',
             'texte': ('Mexicans, Puerto Ricans, Cubans, Salvadorans: the word <strong>Latino</strong> covers very different '
                       'countries, statuses and opinions. Democrats took their vote for granted; in 2024, a record share chose '
                       'Trump, on the <strong>economy</strong> and immigration.'),
             'legende': 'New York, 9 June 2024: the crowd at the Puerto Rican Day Parade on Fifth Avenue, one of the country’s great Latino festivals.',
             'credit': 'Photo: Deans Charbal / Wikimedia Commons, CC BY-SA 4.0'},
            {'annee': '1966', 'repere': '9 Jan · The “model minority”',
             'titre': 'The “model minority” myth hides huge gaps and pits minorities against each other.',
             'texte': ('The press holds up Asian Americans as proof that hard work pays. The cliché ignores the '
                       '<strong>poor refugees</strong> from Southeast Asia and is used to blame Black Americans for their '
                       'demands. It offers no shield from <strong>hate</strong>: Asians are still seen as foreigners.'),
             'legende': 'Columbia, Maryland, 24 March 2021: a rally against anti-Asian hate, eight days after the Atlanta shootings.',
             'credit': 'Photo: I’mInterestedInEverything / Wikimedia Commons, CC BY-SA 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'Hispanic share of the population', 'grand': '20.5%',
             'barres': [('2000', '12.5%', 12.5, 'e'), ('2025', '20.5%', 20.5, 'r')],
             'texte': ('The country’s <strong>largest minority</strong> since the early 2000s: about '
                       '<strong>70 million</strong> people, one American in five.')},
            {'etiquette': 'Japanese Americans interned', 'grand': '120,000',
             'barres': [('Citizens', '≈ 70,000', 70000, 'r'), ('Non-citizens', '≈ 50,000', 50000, 'e')],
             'texte': ('<strong>Most</strong> were citizens born in the United States: locked up for their '
                       '<strong>origin</strong>, not for anything they did.')},
            {'etiquette': 'Latino vote for Donald Trump', 'grand': '48%',
             'barres': [('2016', '28%', 28, 'e'), ('2020', '36%', 36, 'e'), ('2024', '48%', 48, 'r')],
             'texte': ('Twenty points gained in eight years: a vote Democrats took for <strong>granted</strong> is now '
                       '<strong>up for grabs</strong>.')},
            {'etiquette': 'Income gap between rich and poor', 'grand': '× 10.7',
             'barres': [('Asians', '× 10.7', 10.7, 'r'), ('Black', '× 9.8', 9.8, 'e'), ('White', '× 7.8', 7.8, 'e')],
             'texte': ('In 2016, Asian Americans were the most <strong>unequal</strong> group in the country: the “model '
                       'minority” is a misleading <strong>average</strong>.')},
        ],
        'dates_s': 'most recent first: are minorities asserting themselves or being targeted?',
        'sens': {'v': '▲ Minorities assert themselves', 'r': '▼ Minorities targeted'},
        'dates': [
            {'date': '3 Nov 2026', 'sens': 'v', 'titre': 'The Latino vote swings back',
             'texte': ('In the midterms, Latinos turn out in large numbers and vote heavily <strong>Democratic</strong>, amid '
                       'anger at <strong>deportations</strong> and the cost of living.')},
            {'date': '16 Mar 2021', 'sens': 'r', 'titre': 'The Atlanta shootings',
             'texte': ('A man kills <strong>eight people</strong> at three massage parlours, six of them women of Asian '
                       'descent: the shock revives the fight against <strong>anti-Asian hate</strong>.')},
            {'date': '9 Jul 2020', 'sens': 'v', 'titre': 'McGirt v. Oklahoma',
             'texte': ('The Supreme Court rules that the Creek reservation in Oklahoma was never abolished: '
                       '<strong>treaties</strong> signed in the 19th century still <strong>apply</strong>.')},
            {'date': '10 Aug 1988', 'sens': 'v', 'titre': 'Congress apologises',
             'texte': ('Ronald Reagan signs the law that recognises a “grave <strong>injustice</strong>” done to interned '
                       'Japanese Americans and pays <strong>$20,000</strong> to each survivor.')},
            {'date': '27 Feb 1973', 'sens': 'v', 'titre': 'The occupation of Wounded Knee',
             'texte': ('Activists of the <strong>American Indian Movement</strong> hold the site of the 1890 massacre for '
                       '71 days, in South Dakota, to denounce broken <strong>treaties</strong>.')},
        ],
        'article_resume': ('On 8 February 2026, Bad Bunny sings in <strong>Spanish</strong> at the Super Bowl halftime show, '
                           'watched by 128 million viewers: Latino culture takes centre stage in America, in the middle of a '
                           '<strong>deportation</strong> drive.'),
        'sources': [
            {'date': '16 Oct 2026',
             'texte': ('A month before the midterms, registered Latino voters clearly prefer the <strong>Democrats</strong>, '
                       'two years after their <strong>shift</strong> towards Trump.')},
            {'date': '21 Dec 2025',
             'texte': ('After <strong>137 years</strong> of effort, the Lumbee of North Carolina win <strong>federal '
                       'recognition</strong>.')},
            {'date': '25 Oct 2024',
             'texte': ('Joe Biden offers the federal government’s <strong>formal apology</strong> for the Indian boarding '
                       'schools, a “sin” that lasted <strong>150 years</strong>.')},
        ],
    },
}
