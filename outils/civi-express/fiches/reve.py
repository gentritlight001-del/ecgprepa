"""Fiche express États-Unis n° 17 : Le rêve américain (décembre 2026).

Faite le 7 décembre 2026. Ne reprend ni l'indépendance et la Déclaration (fiche 01), ni le New Deal (fiche 04), ni la
pauvreté et les inégalités (fiche 18, à venir : la photo « Migrant Mother » de Lange lui est réservée), ni l'immigration
(fiche 19, à venir), ni le sujet d'actualité « L'Amérique inabordable » : ici, la promesse d'ascension sociale et ce qu'il
en reste.

Faits vérifiés le 7 décembre 2026 (recherche web) :
- Chetty et al., « The Fading American Dream », NBER décembre 2016 (communiqué de Stanford du 8 décembre 2016), Science 2017 :
  92 % des enfants nés en 1940 gagnent plus que leurs parents à 30 ans, 50 % de ceux nés en 1984 ; cause principale :
  la montée des inégalités ; recul le plus fort dans le Midwest industriel (Michigan, Illinois).
- Chetty (conférence Lampman 2015, résumé de l'IRP du Wisconsin) : 7,5 % des enfants nés parmi les 20 % les plus pauvres
  atteignent les 20 % les plus riches aux États-Unis, 13,5 % au Canada, 11,7 % au Danemark.
- Sondage AP-NORC « America 250 » (16-20 avril 2026, publié le 8 juin 2026) : la moitié disent que le rêve a existé mais plus
  maintenant ; 46 % des 60 ans et plus y croient encore, 22 % des 18-29 ans ; 57 % des républicains, 17 % des démocrates.
  WSJ-NORC (juillet 2025) : 31 % pensent que le rêve tient toujours.
- NAR, Profile of Home Buyers and Sellers 2026 (novembre 2026) : 22 % de primo-accédants (21 % en 2025, record bas), environ
  40 % avant 2008 ; âge médian du premier achat : 40 ans, record.
- Trump accounts : 1 000 dollars de l'État pour les enfants nés de 2025 à 2028, comptes ouverts aux versements le 4 juillet
  2026 (jusqu'à 5 000 dollars par an) ; présentation à l'auditorium Mellon de Washington le 28 janvier 2026 (photo de la
  Maison-Blanche, slogan « Jumpstart the American Dream »).
- Levittown (Long Island) : premiers travaux le 1er juillet 1947, environ 17 000 maisons ; les baux réservaient l'occupation
  aux « membres de la race caucasienne ».
- Article du site : « Le dividende Trump », Dallas, 9 septembre 2026.
- Citation : seule la fin de la phrase d'Adams est citée (« with opportunity for each according to ability or achievement »),
  identique dans toutes les sources ; le début varie selon les citations (« for every man » ou « for everyone »), le texte de
  1931 n'a pas pu être lu (archive.org bloqué depuis la session).
De mémoire (non revérifié en ligne) : Horatio Alger, Ragged Dick (1868) ; Homestead Act du 20 mai 1862 (160 acres après cinq ans
de culture) ; GI Bill du 22 juin 1944 ; Fair Housing Act du 11 avril 1968 ; faillite de Lehman Brothers le 15 septembre 2008 ;
Biden v. Nebraska, 30 juin 2023 ; l'idée que les Américains tolèrent davantage les inégalités que les Européens parce qu'ils
croient à la mobilité (travaux d'Alesina).
Photos : soupe populaire de Chicago, février 1931 (NARA 541927, domaine public) ; maison de tourbe d'Isadore Haumont, 1886
(Solomon Butcher, Bibliothèque du Congrès) ; cireur de Lewis Hine, 1910 (Bibliothèque du Congrès) ; Levittown (Pennsylvanie),
vers 1959 (domaine public, auteur inconnu) ; usine Packard de Detroit, 25 octobre 2009 (Albert duce, CC BY-SA 3.0) ; Trump
accounts, 28 janvier 2026 (Daniel Torok, Maison-Blanche).
Liens des sources (NAR, AP-NORC, IRS) non testables depuis la session, pris dans les résultats de recherche. Vidéo CBC News
vérifiée par oEmbed.
"""

FICHE = {
    'slug': 'le-reve-americain',
    'surligne': 'rgba(240,200,0,.3)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Le rêve américain',
             'titre_fr': 'Le rêve américain · Civilisation anglophone',
             'titre_en': 'The American Dream · Civilisation anglophone',
             'description': ('Fiche express sur le rêve américain : l’égalité des chances, le mythe du self-made man, la maison '
                             'en banlieue, l’ascenseur social qui ralentit et un rêve auquel les jeunes ne croient plus. '
                             'En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '62% 50%'},
    'idees': [
        {'img': 'soupe', 'cadre': '50% 50%'},
        {'img': 'cireur', 'cadre': '45% 45%'},
        {'img': 'levittown', 'cadre': '50% 50%'},
        {'img': 'packard', 'cadre': '50% 50%'},
        {'img': 'trump', 'cadre': '50% 40%'},
    ],
    'images': {
        'heros': 'images/reve-americain-maison-tourbe.webp',
        'soupe': 'images/reve-americain-soupe-populaire.webp',
        'cireur': 'images/reve-cireur-hine.webp',
        'levittown': 'images/reve-levittown.webp',
        'packard': 'images/reve-packard-detroit.webp',
        'trump': 'images/reve-trump-accounts.webp',
        'article': '../../../../actualites/en/images/trump-dividende-5000-dollars-midterms-2026.webp',
    },
    'mots': [
        ('the American Dream', 'le rêve américain'),
        ('equal opportunity', 'l’égalité des chances'),
        ('upward mobility', 'l’ascension sociale'),
        ('a self-made man', 'un homme parti de rien'),
        ('rags to riches', 'de la misère à la fortune'),
        ('the middle class', 'la classe moyenne'),
        ('a suburb', 'une banlieue résidentielle'),
        ('homeownership', 'l’accession à la propriété'),
        ('a first-time buyer', 'un primo-accédant'),
        ('the cost of living', 'le coût de la vie'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/trump-dividende-5000-dollars-midterms-2026.html',
        'img': 'article',
        'alt': 'Donald Trump, les bras écartés, derrière un pupitre présidentiel devant des drapeaux américains',
        'meta': 'États-Unis · septembre 2026',
        'titre': '« Le dividende Trump » : 5 000 dollars promis à chaque Américain si les républicains gagnent les midterms',
    },
    'sources': [
        {'org': 'National Association of Realtors', 'fond': '#e3f2ec', 'coul': '#16704f',
         'liens': [('https://www.nar.realtor/newsroom/first-time-home-buyer-share-inches-up-to-22-median-age-remains-at-record-high-of-40',
                    'NAR : First-time buyers, median age 40')]},
        {'org': 'IRS', 'fond': '#fbeede', 'coul': '#a3570f',
         'liens': [('https://www.irs.gov/trumpaccounts', 'IRS : Trump Accounts'),
                   ('https://youtu.be/VOvSmNyOZ5U', '▶ CBC News : Will Trump Accounts make kids millionaires?')]},
        {'org': 'AP-NORC', 'fond': '#e6edf9', 'coul': '#1f4e96',
         'liens': [('https://apnorc.org/projects/ap-norc-america-250-poll/', 'AP-NORC : America 250 Poll')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 17 · à lire en 5 minutes',
        'maj': '7 décembre 2026',
        'titre_h1': 'Le rêve<br>américain',
        'intro': ('Le <strong>rêve américain</strong>, c’est la promesse qu’aux États-Unis chacun peut réussir par son travail, '
                  'quelle que soit sa naissance. Ce récit fonde l’identité du pays, attire les immigrés et nourrit les discours '
                  'des présidents. Il se mesure à des choses concrètes : une maison, des études, un <strong>meilleur niveau de '
                  'vie</strong> que ses parents. Et de moins en moins d’Américains y <strong>croient</strong>.'),
        'citation': ('« … avec, pour chacun, des chances à la mesure de ses capacités ou de ses '
                     '<span style="white-space:nowrap">mérites. »</span>'),
        'citation_src': ('James Truslow Adams, historien, The Epic of America, 1931, le livre qui popularise l’expression '
                         '« American dream » (« with opportunity for each according to ability or achievement », traduit)'),
        'heros_alt': 'Une famille et deux chiens posent devant une grande maison de tourbe à deux étages, dans la prairie',
        'heros_legende': 'Comté de Custer (Nebraska), 1886 : la famille d’Isadore Haumont devant sa maison de tourbe à deux étages, dans la prairie des pionniers.',
        'heros_credit': 'Photo : Solomon Butcher / Bibliothèque du Congrès, domaine public',
        'idees': [
            {'annee': '1931', 'repere': 'Le « rêve américain » reçoit son nom',
             'titre': 'Le rêve américain n’est pas la fortune : c’est l’égalité des chances, la promesse que chacun peut s’élever.',
             'texte': ('L’expression naît en 1931, en pleine <strong>Grande Dépression</strong>, chez l’historien James Truslow '
                       'Adams. Le rêve n’est pas de devenir riche, mais d’avoir sa <strong>chance</strong>, quelle que soit sa '
                       'naissance. Il prolonge la « <strong>recherche du bonheur</strong> » promise par la Déclaration '
                       'd’indépendance.'),
             'legende': 'Chicago, février 1931 : des chômeurs font la queue devant une soupe populaire qui leur offre soupe, café et beignets.',
             'credit': 'Photo : US Information Agency / Archives nationales, domaine public'},
            {'annee': '1868', 'repere': '« Ragged Dick », le petit cireur qui réussit',
             'titre': 'Le mythe du self-made man fait de la réussite, et de l’échec, une affaire de volonté individuelle.',
             'texte': ('Dans les romans d’Horatio Alger, un petit <strong>cireur de chaussures</strong> s’élève par le travail et '
                       'l’honnêteté : c’est le « <strong>rags to riches</strong> ». Revers du mythe : si chacun peut réussir, '
                       'celui qui échoue est <strong>responsable</strong>. D’où une plus grande tolérance des Américains aux '
                       'inégalités.'),
             'legende': 'New York, 1910 : un jeune cireur au travail au coin de la 3e Avenue et de la 9e Rue, photographié par Lewis Hine pour dénoncer le travail des enfants.',
             'credit': 'Photo : Lewis Hine / Bibliothèque du Congrès, domaine public'},
            {'annee': '1947', 'repere': 'Levittown sort de terre',
             'titre': 'Après 1945, le rêve devient un mode de vie : une maison en banlieue, achetée à crédit avec l’aide de l’État.',
             'texte': ('Grâce aux prêts garantis par l’État, des millions de familles de la <strong>classe moyenne</strong> '
                       'deviennent propriétaires. Levittown, sur Long Island, aligne à partir de 1947 des milliers de '
                       '<strong>maisons identiques</strong>. Mais ce rêve est <strong>réservé aux Blancs</strong> : les baux y '
                       'interdisent l’occupation par des familles noires.'),
             'legende': 'Levittown (Pennsylvanie), vers 1959 : vue aérienne de la deuxième ville bâtie par les Levitt, des milliers de maisons presque semblables.',
             'credit': 'Photo : auteur inconnu, domaine public'},
            {'annee': '2016', 'repere': '8 déc. · « Le rêve américain s’efface »',
             'titre': 'L’ascenseur social ralentit : faire mieux que ses parents est devenu un pile ou face.',
             'texte': ('Une grande étude le montre en 2016 : presque tous les enfants nés en 1940 ont gagné <strong>plus que '
                       'leurs parents</strong>, mais seulement la moitié de ceux nés dans les années 1980. La cause principale est '
                       'la montée des <strong>inégalités</strong>. Le recul est le plus fort dans le <strong>Midwest '
                       'industriel</strong>, où les usines ont fermé.'),
             'legende': 'Detroit (Michigan), 25 octobre 2009 : l’ancienne usine automobile Packard, laissée à l’abandon.',
             'credit': 'Photo : Albert duce, CC BY-SA 3.0'},
            {'annee': '2026', 'repere': '28 janv. · « Relancer le rêve américain »',
             'titre': 'Aujourd’hui, le rêve se heurte au coût de la vie : les jeunes n’y croient plus, et chaque camp promet de le relancer.',
             'texte': ('Une maison, des études, un salaire qui suit les prix : pour beaucoup, tout cela est devenu '
                       '<strong>inabordable</strong>, et les jeunes ne croient plus guère au rêve. Donald Trump crée des comptes '
                       'placés en <strong>Bourse</strong> pour chaque bébé ; la gauche promet de <strong>taxer les '
                       'riches</strong> pour rendre la vie abordable.'),
             'legende': 'Washington, 28 janvier 2026 : Donald Trump présente les « Trump accounts » sous le slogan « Jumpstart the American Dream » (relancer le rêve américain).',
             'credit': 'Photo : Daniel Torok / Maison-Blanche, domaine public'},
        ],
        'chiffres': [
            {'etiquette': 'Enfants qui gagnent plus que leurs parents', 'grand': '50 %',
             'barres': [('Nés en 1940', '92 %', 92, 'e'), ('Nés en 1984', '50 %', 50, 'r')],
             'texte': ('Revenus comparés à 30 ans, après inflation : en quarante ans, la <strong>promesse</strong> a perdu près '
                       'de la moitié de sa force.')},
            {'etiquette': 'Enfants pauvres qui deviennent riches', 'grand': '7,5 %',
             'barres': [('États-Unis', '7,5 %', 7.5, 'r'), ('Canada', '13,5 %', 13.5, 'e')],
             'texte': ('Nés parmi les 20 % les plus pauvres, ils rejoignent les 20 % les plus riches : l’<strong>ascension</strong> '
                       'est presque deux fois plus rare qu’au Canada.')},
            {'etiquette': 'Croient encore au rêve américain (2026)', 'grand': '22 %',
             'barres': [('60 ans et plus', '46 %', 46, 'e'), ('18-29 ans', '22 %', 22, 'r')],
             'texte': ('Les jeunes y croient <strong>deux fois moins</strong> que leurs aînés ; chez les démocrates, c’est '
                       '17 %.')},
            {'etiquette': 'Primo-accédants parmi les acheteurs', 'grand': '22 %',
             'barres': [('Avant 2008', '40 %', 40, 'e'), ('2026', '22 %', 22, 'r')],
             'texte': ('L’âge médian du premier achat atteint <strong>40 ans</strong>, un record : la maison, cœur du rêve, '
                       'arrive de plus en plus tard.')},
        ],
        'dates_s': 'la plus récente en premier : quand l’État ouvre une porte vers le rêve, et quand elle se referme',
        'sens': {'v': '▲ L’État ouvre une porte', 'r': '▼ La porte se referme'},
        'dates': [
            {'date': '30 juin 2023', 'sens': 'r', 'titre': 'La dette étudiante reste due',
             'texte': ('Dans <strong>Biden v. Nebraska</strong>, la Cour suprême bloque l’effacement de jusqu’à 10 000 dollars de '
                       '<strong>dette étudiante</strong> par emprunteur, promis par Joe Biden.')},
            {'date': '15 sept. 2008', 'sens': 'r', 'titre': 'La crise des subprimes',
             'texte': ('La faillite de <strong>Lehman Brothers</strong> fait éclater la crise : des millions de familles modestes, '
                       'poussées à emprunter, perdent leur <strong>maison</strong>.')},
            {'date': '11 avr. 1968', 'sens': 'v', 'titre': 'Le logement ouvert à tous',
             'texte': ('Une semaine après l’assassinat de Martin Luther King, le <strong>Fair Housing Act</strong> interdit la '
                       'discrimination raciale dans la vente et la <strong>location</strong> de logements.')},
            {'date': '22 juin 1944', 'sens': 'v', 'titre': 'Le GI Bill',
             'texte': ('Les anciens soldats reçoivent des bourses pour l’<strong>université</strong> et des prêts pour acheter une '
                       '<strong>maison</strong> ; dans le Sud, les Noirs en sont souvent écartés.')},
            {'date': '20 mai 1862', 'sens': 'v', 'titre': 'Le Homestead Act',
             'texte': ('Tout colon qui cultive une terre de l’Ouest pendant <strong>cinq ans</strong> en devient '
                       '<strong>propriétaire</strong> : 160 acres, soit 65 hectares, presque gratuits.')},
        ],
        'article_resume': ('Le 9 septembre 2026, à Dallas, Donald Trump promet <strong>5 000 dollars</strong> à chaque adulte si '
                           'les républicains gardent le Congrès ; les démocrates y voient un <strong>achat de voix</strong>.'),
        'sources': [
            {'date': 'nov. 2026',
             'texte': ('Les primo-accédants ne font que 22 % des achats de logements, et leur <strong>âge médian</strong> reste à '
                       '40 ans, un <strong>record</strong>.')},
            {'date': '4 juil. 2026',
             'texte': ('Les familles peuvent verser jusqu’à 5 000 dollars par an sur les <strong>« Trump accounts »</strong> de '
                       'leurs enfants, ouverts ce <strong>jour de fête nationale</strong>.')},
            {'date': 'juin 2026',
             'texte': ('À l’approche des 250 ans du pays, la moitié des Américains pensent que le <strong>rêve américain</strong> '
                       'a existé mais a <strong>disparu</strong>.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 17 · 5-minute read',
        'maj': '7 December 2026',
        'titre_h1': 'The American<br>Dream',
        'intro': ('The <strong>American Dream</strong> is the promise that in the United States anyone can succeed through hard '
                  'work, whatever their background. This story shapes the nation’s identity, draws immigrants and runs '
                  'through presidential speeches. It is measured in concrete things: a house, an education, a <strong>better '
                  'standard of living</strong> than one’s parents. And fewer and fewer Americans <strong>believe</strong> in it.'),
        'citation': ('“… with opportunity for each according to ability or '
                     '<span style="white-space:nowrap">achievement.”</span>'),
        'citation_src': ('James Truslow Adams, historian, The Epic of America, 1931, the book that popularized the phrase '
                         '“American dream”'),
        'heros_alt': 'A family and two dogs pose in front of a large two-storey sod house on the prairie',
        'heros_legende': 'Custer County, Nebraska, 1886: Isadore Haumont’s family in front of their two-storey sod house, on the pioneers’ prairie.',
        'heros_credit': 'Photo: Solomon Butcher / Library of Congress, public domain',
        'idees': [
            {'annee': '1931', 'repere': 'The “American Dream” gets its name',
             'titre': 'The American Dream is not about wealth: it is about equal opportunity, the promise that anyone can rise.',
             'texte': ('The phrase was born in 1931, in the depths of the <strong>Great Depression</strong>, with historian James '
                       'Truslow Adams. The dream is not to get rich, but to get a <strong>chance</strong>, whatever your birth. '
                       'It extends the “<strong>pursuit of happiness</strong>” promised by the Declaration of Independence.'),
             'legende': 'Chicago, February 1931: unemployed men queue outside a soup kitchen offering them free soup, coffee and doughnuts.',
             'credit': 'Photo: US Information Agency / National Archives, public domain'},
            {'annee': '1868', 'repere': '“Ragged Dick”, the bootblack who makes good',
             'titre': 'The myth of the self-made man turns success, and failure, into a matter of individual will.',
             'texte': ('In Horatio Alger’s novels, a young <strong>bootblack</strong> rises through hard work and honesty: from '
                       '“<strong>rags to riches</strong>”. The myth has a flip side: if anyone can succeed, those who fail are '
                       '<strong>to blame</strong>. It helps explain why Americans accept more inequality than Europeans.'),
             'legende': 'New York, 1910: a young bootblack at work on the corner of 3rd Avenue and 9th Street, photographed by Lewis Hine to expose child labour.',
             'credit': 'Photo: Lewis Hine / Library of Congress, public domain'},
            {'annee': '1947', 'repere': 'Levittown rises from the fields',
             'titre': 'After 1945, the dream becomes a way of life: a house in the suburbs, bought on credit with state help.',
             'texte': ('Thanks to government-backed loans, millions of <strong>middle-class</strong> families became homeowners. '
                       'From 1947, Levittown, on Long Island, lined up thousands of <strong>identical houses</strong>. But this '
                       'dream was <strong>for whites only</strong>: leases banned occupancy by Black families.'),
             'legende': 'Levittown, Pennsylvania, around 1959: an aerial view of the second town built by the Levitts, thousands of near-identical houses.',
             'credit': 'Photo: unknown author, public domain'},
            {'annee': '2016', 'repere': '8 Dec · “The Fading American Dream”',
             'titre': 'The social ladder is slowing down: doing better than your parents has become a coin flip.',
             'texte': ('A major study showed it in 2016: almost all children born in 1940 earned <strong>more than their '
                       'parents</strong>, but only half of those born in the 1980s. The main cause is rising '
                       '<strong>inequality</strong>. The decline is steepest in the <strong>industrial Midwest</strong>, where '
                       'factories closed.'),
             'legende': 'Detroit, Michigan, 25 October 2009: the former Packard car plant, left to decay.',
             'credit': 'Photo: Albert duce, CC BY-SA 3.0'},
            {'annee': '2026', 'repere': '28 Jan · “Jumpstart the American Dream”',
             'titre': 'Today, the dream runs into the cost of living: the young have lost faith, and each side vows to revive it.',
             'texte': ('A house, college, wages that keep up with prices: for many, all of it has become '
                       '<strong>unaffordable</strong>, and the young barely believe in the dream anymore. Donald Trump creates '
                       '<strong>stock market</strong> accounts for every baby; the left promises to <strong>tax the '
                       'rich</strong> to make life affordable.'),
             'legende': 'Washington, 28 January 2026: Donald Trump presents the “Trump Accounts” under the slogan “Jumpstart the American Dream”.',
             'credit': 'Photo: Daniel Torok / White House, public domain'},
        ],
        'chiffres': [
            {'etiquette': 'Children who out-earn their parents', 'grand': '50%',
             'barres': [('Born in 1940', '92%', 92, 'e'), ('Born in 1984', '50%', 50, 'r')],
             'texte': ('Incomes compared at age 30, after inflation: in forty years, the <strong>promise</strong> has lost almost '
                       'half its strength.')},
            {'etiquette': 'Poor children who become rich', 'grand': '7.5%',
             'barres': [('United States', '7.5%', 7.5, 'r'), ('Canada', '13.5%', 13.5, 'e')],
             'texte': ('Born in the poorest 20%, they reach the richest 20%: <strong>moving up</strong> is almost twice as rare as in '
                       'Canada.')},
            {'etiquette': 'Still believe in the American Dream (2026)', 'grand': '22%',
             'barres': [('Aged 60 and over', '46%', 46, 'e'), ('Aged 18-29', '22%', 22, 'r')],
             'texte': ('The young believe in it <strong>half as much</strong> as their elders; among Democrats, the figure is '
                       '17%.')},
            {'etiquette': 'First-time buyers among home buyers', 'grand': '22%',
             'barres': [('Before 2008', '40%', 40, 'e'), ('2026', '22%', 22, 'r')],
             'texte': ('The median age of first-time buyers has hit <strong>40</strong>, a record: the house, heart of the dream, '
                       'comes later and later.')},
        ],
        'dates_s': 'the most recent first: when the state opens a door to the dream, and when it closes',
        'sens': {'v': '▲ The state opens a door', 'r': '▼ The door closes'},
        'dates': [
            {'date': '30 June 2023', 'sens': 'r', 'titre': 'Student debt stays due',
             'texte': ('In <strong>Biden v. Nebraska</strong>, the Supreme Court blocks Joe Biden’s plan to cancel up to $10,000 of '
                       '<strong>student debt</strong> per borrower.')},
            {'date': '15 Sept 2008', 'sens': 'r', 'titre': 'The subprime crisis',
             'texte': ('The collapse of <strong>Lehman Brothers</strong> sets off the crisis: millions of low-income families, '
                       'pushed to borrow, lose their <strong>homes</strong>.')},
            {'date': '11 Apr 1968', 'sens': 'v', 'titre': 'Housing open to all',
             'texte': ('A week after Martin Luther King’s assassination, the <strong>Fair Housing Act</strong> bans racial '
                       'discrimination in the sale and <strong>rental</strong> of housing.')},
            {'date': '22 June 1944', 'sens': 'v', 'titre': 'The GI Bill',
             'texte': ('Veterans receive grants for <strong>college</strong> and loans to buy a <strong>home</strong>; in the South, '
                       'Black veterans are often shut out.')},
            {'date': '20 May 1862', 'sens': 'v', 'titre': 'The Homestead Act',
             'texte': ('Any settler who farms land in the West for <strong>five years</strong> becomes its <strong>owner</strong>: '
                       '160 acres, almost free.')},
        ],
        'article_resume': ('On 9 September 2026, in Dallas, Donald Trump promised <strong>$5,000</strong> to every adult if '
                           'Republicans kept Congress; Democrats called it <strong>vote-buying</strong>.'),
        'sources': [
            {'date': 'Nov 2026',
             'texte': ('First-time buyers make up just 22% of home purchases, and their <strong>median age</strong> stays at 40, '
                       'a <strong>record</strong>.')},
            {'date': '4 July 2026',
             'texte': ('Families can now pay up to $5,000 a year into their children’s <strong>“Trump Accounts”</strong>, '
                       'opened on <strong>Independence Day</strong>.')},
            {'date': 'June 2026',
             'texte': ('As the country nears its 250th birthday, half of Americans say the <strong>American Dream</strong> once '
                       'held true but has <strong>faded</strong>.')},
        ],
    },
}
