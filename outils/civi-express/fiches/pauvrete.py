"""Fiche express États-Unis n° 18 : La pauvreté et les inégalités (décembre 2026).

Faite à la demande du propriétaire (« fiche 18 »), le 7 décembre 2026, d'après la planche modèle validée sur la toile
(« Poverty and inequality », outils/civi-express/modele-fiche9.dc.html), revue pour ne rien reprendre des fiches 04 (New Deal :
dates de 1965 et de 1996, mot « the safety net ») et 17 (rêve américain : mobilité sociale, taxer les riches).

Faits vérifiés le 7 décembre 2026 (recherche web ; census.gov, kff.org et pbs.org sont bloqués pour les outils de la
session : liens lus dans les résultats de recherche, pas ouverts) :
- Census, Poverty in the United States: 2025 (P60-290), 15 septembre 2026 : taux officiel 10,2 % (−0,5 point), 34,5 millions
  de personnes ; mesure supplémentaire (SPM) 13,1 % ; pauvreté officielle des enfants à 13,4 %, plus bas historique.
- Census, septembre 2023 : SPM des enfants 5,2 % en 2021, 12,4 % en 2022 (plus que doublée à la fin du crédit d'impôt élargi).
- HHS, lignes directrices 2026 (Federal Register, 15 janvier 2026) : 27 320 dollars pour un foyer de trois (48 États).
- Salaire minimum fédéral : 7,25 dollars depuis le 24 juillet 2009 ; 2 080 heures par an = 15 080 dollars.
- Fed, Distributional Financial Accounts, 2e trimestre 2026 : 1 % le plus riche 32,5 % du patrimoine des ménages (record
  depuis 1989), moitié la plus pauvre 2,3 % (chiffres lus dans la presse, 24/7 Wall St, 14 novembre 2026, qui cite FRED).
- CBO : la loi du 4 juillet 2025 laisse environ 10 millions d'Américains de plus sans assurance santé en 2034 ; coupe le
  SNAP de 187 milliards de dollars (CBPP).
- SNAP interrompu à partir du 1er novembre 2025 pendant la fermeture de l'État fédéral, 42 millions de bénéficiaires, près
  de deux semaines (NPR, ABC).
- Aides renforcées de l'ACA expirées le 1er janvier 2026 ; KFF : primes payées +114 % en moyenne pour un même contrat ;
  inscrits effectifs 19,2 millions en 2026 contre 21,8 millions en 2025 (KFF, Midterm Election Update, octobre 2026).
- PBS NewsHour, 13 octobre 2026 : plus de 5 millions de personnes ont perdu le SNAP depuis la loi de 2025 (chiffre donné par
  Geoff Bennett) ; vidéo https://youtu.be/7o_6xxW-Jvo (titre et chaîne vérifiés par oEmbed).
- Roosevelt, second discours d'investiture, 20 janvier 1937 : « I see one-third of a nation ill-housed, ill-clad,
  ill-nourished. » (Miller Center, American Presidency Project).
De mémoire (histoire classique, non revérifiée en ligne) : seuil de Mollie Orshansky (1963-1965, trois fois le coût d'un
panier alimentaire) ; discours de Johnson du 8 janvier 1964 (« unconditional war on poverty ») ; « welfare queen » de Reagan
pendant la campagne de 1976 ; EITC créé par le Tax Reduction Act signé le 29 mars 1975 ; premiers versements mensuels du
crédit d'impôt pour enfant le 15 juillet 2021 (300 dollars par enfant de moins de 6 ans), derniers en décembre 2021.
"""

FICHE = {
    'slug': 'la-pauvrete-et-les-inegalites',
    'surligne': 'rgba(0,120,110,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Pauvreté et inégalités',
             'titre_fr': 'La pauvreté et les inégalités · Civilisation anglophone',
             'titre_en': 'Poverty and inequality · Civilisation anglophone',
             'description': ('Fiche express sur la pauvreté et les inégalités aux États-Unis : un seuil de pauvreté daté, le '
                             'crédit d’impôt de 2021, l’État-providence caché, les travailleurs pauvres et le filet social qui '
                             'rétrécit depuis 2025. En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 35%'},
    'idees': [
        {'img': 'johnson', 'cadre': '50% 50%'},
        {'img': 'biden', 'cadre': '72% 45%'},
        {'img': 'ebt', 'cadre': '60% 40%'},
        {'img': 'fight15', 'cadre': '45% 50%'},
        {'img': 'obbba', 'cadre': '50% 40%'},
    ],
    'images': {
        'heros': 'images/reve-americain-mere-migrante.webp',
        'johnson': 'images/pauv-johnson-tournee.webp',
        'biden': 'images/pauv-biden-rescue-plan.webp',
        'ebt': 'images/pauv-bons-alimentaires.webp',
        'fight15': 'images/pauv-fight-for-15.webp',
        'obbba': 'images/pauv-loi-budget-2025.webp',
        'article': '../../../../actualites/en/images/mamdani-deficit-budget-2026.webp',
    },
    'mots': [
        ('the poverty line', 'le seuil de pauvreté'),
        ('income inequality', 'les inégalités de revenus'),
        ('means-tested', 'sous conditions de ressources'),
        ('an entitlement', 'une prestation de plein droit'),
        ('welfare', 'l’aide sociale (souvent péjoratif)'),
        ('food stamps', 'les bons alimentaires'),
        ('the working poor', 'les travailleurs pauvres'),
        ('to make ends meet', 'joindre les deux bouts'),
        ('work requirements', 'les obligations de travail'),
        ('to lift out of poverty', 'sortir de la pauvreté'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/mamdani-deficit-budget-2026.html',
        'img': 'article',
        'alt': 'Zohran Mamdani, maire de New York, s’exprime en public',
        'meta': 'États-Unis · mai 2026',
        'titre': 'New York : Zohran Mamdani comble un déficit de 12 milliards, test du socialisme démocratique',
    },
    'sources': [
        {'org': 'PBS NewsHour', 'fond': '#efe8f7', 'coul': '#5b3a8f',
         'liens': [('https://www.pbs.org/newshour/show/cuts-to-snap-benefits-push-many-americans-to-seek-help-from-food-banks',
                    'PBS : SNAP cuts push Americans to food banks'),
                   ('https://youtu.be/7o_6xxW-Jvo', '▶ PBS NewsHour : SNAP cuts and food banks (5 min)')]},
        {'org': 'KFF', 'fond': '#e0f2f1', 'coul': '#0f6e66',
         'liens': [('https://www.kff.org/elections/midterm-election-update-the-affordable-care-act-marketplaces/',
                    'KFF : Midterm Election Update, ACA Marketplaces')]},
        {'org': 'U.S. Census Bureau', 'fond': '#e6edf9', 'coul': '#1f4e96',
         'liens': [('https://www.census.gov/library/publications/2026/demo/p60-290.html',
                    'Census : Poverty in the United States, 2025')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 18 · à lire en 5 minutes',
        'maj': '7 décembre 2026',
        'titre_h1': 'La pauvreté et<br>les inégalités',
        'intro': ('Les États-Unis sont l’un des <strong>pays les plus riches</strong> du monde, et pourtant environ un Américain '
                  'sur dix vit sous le seuil officiel de pauvreté. Qui est pauvre, qui mérite d’être aidé, qui doit payer : '
                  'ces questions divisent le pays. Elles portent moins sur l’argent que sur ce que l’on <strong>attend de '
                  'l’État</strong>.'),
        'citation': ('« Je vois un tiers de la nation mal logé, mal vêtu, mal '
                     '<span style="white-space:nowrap">nourri. »</span>'),
        'citation_src': ('Franklin D. Roosevelt, second discours d’investiture, 20 janvier 1937 (« I see one-third of a nation '
                         'ill-housed, ill-clad, ill-nourished », traduit)'),
        'heros_alt': 'Une mère au visage inquiet, la main près du menton, entourée de ses enfants qui se cachent contre elle',
        'heros_legende': 'Nipomo (Californie), mars 1936 : une mère, cueilleuse de petits pois, et ses enfants, dans un camp de travailleurs agricoles.',
        'heros_credit': 'Photo : Dorothea Lange / Farm Security Administration, domaine public',
        'idees': [
            {'annee': '1963', 'repere': 'Le seuil de pauvreté est calculé',
             'titre': 'Le seuil officiel de pauvreté est daté : il ignore le coût du logement et l’effet des aides.',
             'texte': ('Il est fixé dans les années 1960 à <strong>trois fois le coût d’un panier alimentaire</strong>, puis '
                       'seulement relevé de l’inflation. Il ne compte que les <strong>revenus en argent</strong>, sans les '
                       'impôts, les loyers ni les aides. Une famille locataire à New York a le <strong>même seuil</strong> '
                       'qu’une famille propriétaire dans l’Ohio rural.'),
             'legende': 'Comté de Nash (Caroline du Nord), 7 mai 1964 : Lyndon Johnson chez le métayer William David Marlow et sa famille, pendant sa tournée contre la pauvreté.',
             'credit': 'Image : film de l’US Naval Photographic Center, domaine public'},
            {'annee': '2021', 'repere': 'Le crédit d’impôt pour enfant est élargi',
             'titre': 'La pauvreté n’est pas une fatalité : quand l’État verse de l’argent, elle recule.',
             'texte': ('En 2021, le <strong>crédit d’impôt pour enfant</strong> élargi verse chaque mois de l’argent aux '
                       'familles, même sans emploi. La pauvreté des enfants tombe à un <strong>plus bas historique</strong>. '
                       'L’aide s’arrête : elle double dès l’année suivante. Mêmes familles, même pays, seule la '
                       '<strong>politique</strong> a changé.'),
             'legende': 'Washington, 11 mars 2021 : Joe Biden signe l’American Rescue Plan, qui élargit le crédit d’impôt pour enfant, sous le regard de Kamala Harris.',
             'credit': 'Photo : Maison-Blanche, domaine public'},
            {'annee': '1976', 'repere': 'Reagan dénonce la « welfare queen »',
             'titre': 'L’aide à tous est un droit, l’aide aux pauvres un soupçon : c’est l’État-providence caché.',
             'texte': ('La retraite et Medicare, versées à tous, sont des <strong>droits</strong> que personne n’appelle '
                       '« assistance ». Medicaid ou les bons alimentaires sont <strong>sous conditions de ressources</strong> : '
                       'il faut prouver sa pauvreté. Depuis la « reine de l’aide sociale » de Reagan, ces aides visibles '
                       'attirent le <strong>soupçon</strong>.'),
             'legende': 'Septembre 2010 : sur un marché de producteurs, une famille paie ses achats ; photo du ministère de l’Agriculture pour encourager l’usage des bons alimentaires sur ces marchés.',
             'credit': 'Photo : USDA, CC BY 2.0'},
            {'annee': '2009', 'repere': 'Dernière hausse du salaire minimum fédéral',
             'titre': 'La pauvreté américaine touche d’abord des gens qui travaillent.',
             'texte': ('Bas salaires, horaires irréguliers, pas de <strong>congés maladie payés</strong>, garde d’enfants hors de '
                       'prix : un emploi ne suffit souvent pas pour <strong>joindre les deux bouts</strong>. Ces '
                       '<strong>travailleurs pauvres</strong> démentent le cliché du pauvre qui ne veut pas travailler.'),
             'legende': 'Saint Paul (Minnesota), 14 avril 2016 : des employés de la restauration rapide en grève devant un McDonald’s réclament 15 dollars de l’heure et des jours de congé maladie.',
             'credit': 'Photo : Fibonacci Blue, CC BY 2.0'},
            {'annee': '2025', 'repere': '4 juil. · La loi budgétaire de Trump',
             'titre': 'Depuis 2025, l’État recule : moins d’aide santé et alimentaire, plus d’obligations de travail.',
             'texte': ('La loi budgétaire de juillet 2025 coupe surtout dans <strong>Medicaid</strong> et les bons alimentaires, '
                       'et impose des <strong>obligations de travail</strong> pour les garder. Selon les prévisions, environ '
                       '<strong>10 millions</strong> d’Américains de plus seront sans assurance santé en 2034.'),
             'legende': 'Washington, 4 juillet 2025 : Donald Trump signe la loi budgétaire, dite « One Big Beautiful Bill », sur la pelouse de la Maison-Blanche.',
             'credit': 'Photo : Daniel Torok / Maison-Blanche, domaine public'},
        ],
        'chiffres': [
            {'etiquette': 'Taux officiel de pauvreté, 2025', 'grand': '10,2 %',
             'barres': [('Mesure officielle', '10,2 %', 10.2, 'e'), ('Avec aides et frais', '13,1 %', 13.1, 'r')],
             'texte': ('<strong>34,5 millions</strong> d’Américains sous le seuil officiel. La mesure supplémentaire, qui compte '
                       'les aides, les impôts et les <strong>frais de santé</strong>, donne 13,1 %.')},
            {'etiquette': 'Salaire minimum fédéral, de l’heure', 'grand': '7,25 $',
             'barres': [('Plein temps payé au minimum', '≈ 15 000 $', 15080, 'r'),
                        ('Seuil fédéral, famille de 3', '27 320 $', 27320, 'e')],
             'texte': ('<strong>Inchangé depuis 2009</strong>, il perd chaque année de sa valeur. Un plein temps rapporte environ '
                       '15 000 dollars par an, <strong>loin du seuil</strong> d’une famille de trois.')},
            {'etiquette': 'Pauvreté des enfants, 2021 puis 2022', 'grand': '5,2 % → 12,4 %',
             'barres': [('2021', '5,2 %', 5.2, 'e'), ('2022', '12,4 %', 12.4, 'r')],
             'texte': ('<strong>Plus bas historique</strong> en 2021, l’année du crédit d’impôt élargi (mesure supplémentaire). '
                       'Le taux fait <strong>plus que doubler</strong> l’année suivante, quand l’aide s’arrête.')},
            {'etiquette': 'Part du patrimoine des ménages, 2026', 'grand': '32,5 %',
             'barres': [('Le 1 % le plus riche', '32,5 %', 32.5, 'r'), ('La moitié la plus pauvre', '2,3 %', 2.3, 'e')],
             'texte': ('Un <strong>record</strong> depuis le début de la série, en 1989 : le 1 % le plus riche possède '
                       '<strong>quatorze fois plus</strong> que la moitié du pays.')},
        ],
        'dates_s': 'la plus récente en premier : l’État intervient-il, ou se retire-t-il ?',
        'sens': {'v': '▲ L’État intervient', 'r': '▼ L’État se retire'},
        'dates': [
            {'date': '1er janv. 2026', 'sens': 'r', 'titre': 'Fin des aides renforcées à l’assurance santé',
             'texte': ('Créées en 2021 pour ceux qui achètent eux-mêmes leur assurance, elles ne sont pas prolongées : les '
                       'primes payées <strong>font plus que doubler</strong> en moyenne pour un <strong>même contrat</strong>.')},
            {'date': '1er nov. 2025', 'sens': 'r', 'titre': 'L’aide alimentaire suspendue',
             'texte': ('Pendant la plus longue <strong>fermeture de l’État fédéral</strong>, les bons alimentaires ne sont plus '
                       'versés pendant près de deux semaines : <strong>42 millions</strong> d’Américains concernés.')},
            {'date': '15 juil. 2021', 'sens': 'v', 'titre': 'Les chèques mensuels pour les enfants',
             'texte': ('Premier versement du crédit d’impôt élargi : jusqu’à <strong>300 dollars par mois</strong> et par enfant, '
                       'même pour les familles <strong>sans revenu</strong>. Il s’arrête en décembre.')},
            {'date': '29 mars 1975', 'sens': 'v', 'titre': 'Un crédit d’impôt pour les travailleurs pauvres',
             'texte': ('Le <strong>EITC</strong> complète par l’impôt le revenu des salariés modestes. Il devient l’une des plus '
                       'grandes aides aux pauvres, <strong>réservée à ceux qui travaillent</strong>.')},
            {'date': '8 janv. 1964', 'sens': 'v', 'titre': 'La « guerre contre la pauvreté »',
             'texte': ('Lyndon Johnson déclare une « <strong>guerre inconditionnelle</strong> » à la pauvreté. Suivent les bons '
                       'alimentaires, la Head Start pour les jeunes enfants et l’<strong>aide aux écoles</strong> pauvres.')},
        ],
        'article_resume': ('Le 12 mai 2026, le maire de New York boucle un budget de 124,7 milliards <strong>sans couper les '
                           'services</strong>, avec la <strong>garde d’enfants gratuite</strong> pour les enfants de 2 ans : un '
                           'test du socialisme démocratique.'),
        'sources': [
            {'date': '13 oct. 2026',
             'texte': ('Plus de <strong>5 millions</strong> d’Américains ont perdu leurs bons alimentaires depuis la loi de 2025, '
                       'et les <strong>banques alimentaires</strong> ne suivent pas.')},
            {'date': 'oct. 2026',
             'texte': ('Les inscrits à l’assurance santé de l’ACA reculent pour la première fois en sept ans : '
                       '<strong>19,2 millions</strong> en 2026, contre 21,8 millions en 2025.')},
            {'date': '15 sept. 2026',
             'texte': ('La pauvreté officielle des enfants tombe à <strong>13,4 %</strong>, un plus bas historique, mais la '
                       'mesure qui compte les aides et les frais reste à <strong>13,1 %</strong> pour tous.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 18 · 5-minute read',
        'maj': '7 December 2026',
        'titre_h1': 'Poverty and<br>inequality',
        'intro': ('The United States is one of the <strong>richest countries</strong> in the world, yet about one American in '
                  'ten lives below the official poverty line. Who counts as poor, who deserves help and who should pay for '
                  'it: these questions divide the country. They are less about money than about <strong>what people expect '
                  'from the state</strong>.'),
        'citation': ('“I see one-third of a nation ill-housed, ill-clad, '
                     '<span style="white-space:nowrap">ill-nourished.”</span>'),
        'citation_src': 'Franklin D. Roosevelt, second inaugural address, 20 January 1937',
        'heros_alt': 'A worried mother, her hand near her chin, with her children hiding against her',
        'heros_legende': 'Nipomo, California, March 1936: a pea-picker and her children in a farm workers’ camp.',
        'heros_credit': 'Photo: Dorothea Lange / Farm Security Administration, public domain',
        'idees': [
            {'annee': '1963', 'repere': 'The poverty line is calculated',
             'titre': 'The official poverty line is outdated: it ignores housing costs and the effect of benefits.',
             'texte': ('It was set in the 1960s at <strong>three times the cost of a basic food basket</strong>, then only '
                       'raised with inflation. It counts <strong>cash income</strong> only, ignoring taxes, rent and '
                       'benefits. A family renting in New York has the <strong>same threshold</strong> as a homeowner in '
                       'rural Ohio.'),
             'legende': 'Nash County, North Carolina, 7 May 1964: Lyndon Johnson with sharecropper William David Marlow and his family, during his poverty tour.',
             'credit': 'Image: US Naval Photographic Center film, public domain'},
            {'annee': '2021', 'repere': 'The child tax credit is expanded',
             'titre': 'Poverty is not a fate: when the state sends money, it falls.',
             'texte': ('In 2021 the expanded <strong>child tax credit</strong> sent monthly payments to families, even without '
                       'a job. Child poverty fell to a <strong>record low</strong>. When the credit ended, it doubled the '
                       'next year. Same families, same country: only the <strong>policy</strong> changed.'),
             'legende': 'Washington, 11 March 2021: Joe Biden signs the American Rescue Plan, which expanded the child tax credit, as Kamala Harris looks on.',
             'credit': 'Photo: White House, public domain'},
            {'annee': '1976', 'repere': 'Reagan attacks the “welfare queen”',
             'titre': 'Help for all is a right, help for the poor a suspicion: this is the hidden welfare state.',
             'texte': ('Social Security and Medicare, paid to everyone, are <strong>entitlements</strong> that nobody calls '
                       'welfare. Medicaid and food stamps are <strong>means-tested</strong>: you must prove you are poor. '
                       'Since Reagan’s “welfare queen”, this visible aid has attracted <strong>suspicion</strong>.'),
             'legende': 'September 2010: a family pays at a farm stand; a Department of Agriculture photo promoting the use of food stamps at farmers’ markets.',
             'credit': 'Photo: USDA, CC BY 2.0'},
            {'annee': '2009', 'repere': 'Last rise of the federal minimum wage',
             'titre': 'American poverty mostly hits people who work.',
             'texte': ('Low wages, irregular hours, no <strong>paid sick leave</strong>, costly childcare: a job is often not '
                       'enough to <strong>make ends meet</strong>. These <strong>working poor</strong> answer the cliché that '
                       'the poor do not want to work.'),
             'legende': 'Saint Paul, Minnesota, 14 April 2016: striking fast-food workers outside a McDonald’s demand $15 an hour and paid sick days.',
             'credit': 'Photo: Fibonacci Blue, CC BY 2.0'},
            {'annee': '2025', 'repere': '4 July · Trump’s budget law',
             'titre': 'Since 2025, the state has pulled back: less health and food aid, more work requirements.',
             'texte': ('The July 2025 budget law cuts mostly from <strong>Medicaid</strong> and food stamps, and adds '
                       '<strong>work requirements</strong> to keep them. About <strong>10 million</strong> more Americans are '
                       'expected to be uninsured by 2034.'),
             'legende': 'Washington, 4 July 2025: Donald Trump signs the budget law known as the “One Big Beautiful Bill” on the White House lawn.',
             'credit': 'Photo: Daniel Torok / White House, public domain'},
        ],
        'chiffres': [
            {'etiquette': 'Official poverty rate, 2025', 'grand': '10.2%',
             'barres': [('Official measure', '10.2%', 10.2, 'e'), ('With benefits and costs', '13.1%', 13.1, 'r')],
             'texte': ('<strong>34.5 million</strong> Americans below the official line. The supplemental measure, which counts '
                       'benefits, taxes and <strong>medical costs</strong>, gives 13.1%.')},
            {'etiquette': 'Federal minimum wage, per hour', 'grand': '$7.25',
             'barres': [('Full time at the minimum', '≈ $15,000', 15080, 'r'),
                        ('Federal line, family of 3', '$27,320', 27320, 'e')],
             'texte': ('<strong>Unchanged since 2009</strong>, it loses value every year. Full-time work pays about $15,000 a '
                       'year, <strong>far below the line</strong> for a family of three.')},
            {'etiquette': 'Child poverty, 2021 then 2022', 'grand': '5.2% → 12.4%',
             'barres': [('2021', '5.2%', 5.2, 'e'), ('2022', '12.4%', 12.4, 'r')],
             'texte': ('<strong>Lowest ever</strong> in 2021, the year of the expanded tax credit (supplemental measure). The rate '
                       '<strong>more than doubled</strong> the next year, when the credit ended.')},
            {'etiquette': 'Share of household wealth, 2026', 'grand': '32.5%',
             'barres': [('Richest 1%', '32.5%', 32.5, 'r'), ('Poorest half', '2.3%', 2.3, 'e')],
             'texte': ('A <strong>record</strong> since the series began in 1989: the richest 1% own <strong>fourteen times '
                       'more</strong> than half the country.')},
        ],
        'dates_s': 'the most recent first: does the state step in, or pull back?',
        'sens': {'v': '▲ The state steps in', 'r': '▼ The state pulls back'},
        'dates': [
            {'date': '1 Jan 2026', 'sens': 'r', 'titre': 'Enhanced health subsidies expire',
             'texte': ('Created in 2021 for people who buy their own insurance, they are not renewed: premiums paid '
                       '<strong>more than double</strong> on average for the <strong>same plan</strong>.')},
            {'date': '1 Nov 2025', 'sens': 'r', 'titre': 'Food aid suspended',
             'texte': ('During the longest <strong>government shutdown</strong>, food stamps stop for nearly two weeks: '
                       '<strong>42 million</strong> Americans are affected.')},
            {'date': '15 July 2021', 'sens': 'v', 'titre': 'Monthly checks for children',
             'texte': ('First payment of the expanded tax credit: up to <strong>$300 a month</strong> per child, even for '
                       'families with <strong>no income</strong>. It ends in December.')},
            {'date': '29 Mar 1975', 'sens': 'v', 'titre': 'A tax credit for the working poor',
             'texte': ('The <strong>EITC</strong> tops up low earners’ income through the tax system. It becomes one of the '
                       'largest anti-poverty programmes, <strong>only for those who work</strong>.')},
            {'date': '8 Jan 1964', 'sens': 'v', 'titre': 'The war on poverty',
             'texte': ('Lyndon Johnson declares an “<strong>unconditional war</strong> on poverty”. Food stamps, Head Start for '
                       'young children and <strong>aid to poor schools</strong> follow.')},
        ],
        'article_resume': ('On 12 May 2026, New York’s mayor closed a $124.7 billion budget <strong>without cutting services</strong>, '
                           'including <strong>free childcare</strong> for two-year-olds: a test of democratic socialism.'),
        'sources': [
            {'date': '13 Oct 2026',
             'texte': ('More than <strong>5 million</strong> Americans have lost food stamps since the 2025 law, and '
                       '<strong>food banks</strong> cannot keep up.')},
            {'date': 'Oct 2026',
             'texte': ('ACA marketplace enrolment falls for the first time in seven years: <strong>19.2 million</strong> in '
                       '2026, against 21.8 million in 2025.')},
            {'date': '15 Sept 2026',
             'texte': ('Official child poverty falls to <strong>13.4%</strong>, a record low, but the measure that counts '
                       'benefits and costs stays at <strong>13.1%</strong> for everyone.')},
        ],
    },
}
