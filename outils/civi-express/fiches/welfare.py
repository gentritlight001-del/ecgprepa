"""Fiche express Royaume-Uni n° 24 : Le Welfare State et l'austérité (décembre 2026).

Faite le 11 décembre 2026 (Premium : seule la fiche 01 de chaque pays est gratuite). Périmètre : l'État-providence
britannique, de sa naissance à ses réformes : le rapport Beveridge (1942), le « jour désigné » du 5 juillet 1948 (loi
d'assistance nationale qui abolit la loi sur les pauvres), l'austérité de 2010, l'Universal Credit (2013), la fronde
travailliste de 2025 sur les aides aux handicapés et le rapport Timms (2026). Ne reprend rien de la fiche 23 (pauvreté :
Rowntree, banques alimentaires, limite des deux enfants, bouclier énergétique, Child Poverty Act), ni de la fiche 03
(rupture de Thatcher avec le consensus d'après-guerre), ni de la fiche 04 (salaire minimum, crédits d'impôt). Laisse la
création du NHS et Bevan à la fiche 26, le logement à la fiche 25. Carte d'article : le plan Burnham pour les jeunes NEET
(déjà carte de la fiche 22, mais seul article du site sur la réforme des aides : rapport Milburn, livre blanc de 2027).

Faits vérifiés le 11 décembre 2026 (recherche web, sources lues) :
- Rapport Beveridge (Social Insurance and Allied Services, Cmd. 6404), publié début décembre 1942 (le Cabinet décide le
  26 novembre de le publier le 2 décembre, Wikipédia) ; les cinq géants : Want, Disease, Ignorance, Squalor, Idleness ;
  la phrase « A revolutionary moment in the world's history is a time for revolutions, not for patching » (National
  Archives, Wikipédia).
- National Assistance Act 1948 : en vigueur le 5 juillet 1948 ; titre long « An Act to terminate the existing poor
  law… » ; abolit la loi sur les pauvres héritée d'Élisabeth Ire (Wikipédia).
- Budget du 22 juin 2010 (Wikipédia) : à partir de 2011, aides indexées sur l'indice CPI au lieu du RPI ; allocations
  familiales gelées trois ans ; aide au logement plafonnée à 400 £ par semaine.
- Gel de la plupart des aides en âge de travailler d'avril 2016 à mars 2020 (IFS, Welfare Reform and Work Act 2016).
- « Bedroom tax » : 1er avril 2013 ; aide au logement réduite de 14 % pour une chambre en trop, 25 % pour deux (Wikipédia).
- Plafond des aides : 26 000 £ par an à sa création en 2013 (Wikipédia) ; aujourd'hui 423,46 £ par semaine hors de
  Londres pour un couple ou un parent seul, soit 22 020 £ par an (GOV.UK).
- Welfare Reform Act 2012 : sanction royale le 9 mars 2012 ; l'Universal Credit fusionne six aides ; délai d'au moins
  cinq semaines avant le premier versement (Wikipédia) ; statistiques officielles depuis le 29 avril 2013.
- DWP, 17 novembre 2026 : 8,4 millions de personnes à l'Universal Credit en août 2026 (8 millions en août 2025) ; 37,6 %
  ont un emploi (juillet 2026). Wikipédia : 6,3 millions en décembre 2023.
- 1er juillet 2025 : deuxième lecture du projet de loi sur l'Universal Credit adoptée par 335 voix contre 260, 49
  députés travaillistes contre, après l'abandon du durcissement du PIP (LBC, Irish Times, Big Issue). Loi promulguée le
  3 septembre 2025 (bills.parliament.uk, via recherche).
- Rapport Timms, 24 novembre 2026 (GOV.UK) : le PIP doit rester une aide en espèces, sans condition de ressources ni
  impôt, ouverte à ceux qui travaillent ou non ; recommandations du comité, pas encore la politique du gouvernement.
- OBR, octobre 2026 : dépenses sociales à 11,1 % du PIB cette année, sous le pic de 12,3 % de 2012-2013 ; aides liées à
  la santé à 2,8 % du PIB en 2025-2026.
- Pension d'État complète : 241,30 £ par semaine (GOV.UK), soit +4,8 % sur les 230,25 £ de 2025-2026 ; « triple
  verrou » : hausse du plus élevé des salaires, des prix (CPI) ou 2,5 % (GOV.UK).
De mémoire (non revérifié en ligne) : loi sur l'assurance nationale de Lloyd George du 16 décembre 1911 ; « triple
verrou » annoncé par la coalition en 2010, appliqué à partir d'avril 2011 ; inflation CPI de 3,8 % en septembre 2025 ;
loi sur l'assurance nationale de 1946 ; le délai de cinq semaines vient du versement mensuel, à terme échu.
Photos : voir les légendes et la réponse de mise en ligne.
"""

FICHE = {
    'slug': 'le-welfare-state-et-l-austerite',
    'surligne': 'rgba(200,160,60,.26)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/royaume-uni', 'pays': 'Royaume-Uni',
             'fil': 'Le Welfare State et l’austérité',
             'titre_fr': 'Le Welfare State et l’austérité au Royaume-Uni · Civilisation anglophone',
             'titre_en': 'The welfare state and austerity in the UK · Civilisation anglophone',
             'description': ('Fiche express sur l’État-providence britannique : le rapport Beveridge, la fin de la loi '
                             'sur les pauvres en 1948, l’austérité de 2010, l’Universal Credit et la fronde de 2025 sur '
                             'les aides aux handicapés. En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 40%'},
    'idees': [
        {'img': 'beveridge', 'cadre': '50% 30%'},
        {'img': 'attlee', 'cadre': '50% 30%'},
        {'img': 'marche', 'cadre': '50% 50%'},
        {'img': 'jobcentre', 'cadre': '50% 50%'},
        {'img': 'pip', 'cadre': '50% 35%'},
    ],
    'images': {
        'heros': 'images/welfare-affiche-beveridge-1944.webp',
        'beveridge': 'images/welfare-beveridge-1943.webp',
        'attlee': 'images/welfare-attlee-george-vi-1945.webp',
        'marche': 'images/welfare-marche-alternative-2011.webp',
        'jobcentre': 'images/welfare-jobcentre-cardiff-2026.webp',
        'pip': 'images/welfare-crips-against-cuts-2025.webp',
        'article': '../../../../actualites/en/images/uk-burnham-brexit-neet-plan-jeunes-2026.webp',
    },
    'mots': [
        ('the welfare state', 'l’État-providence'),
        ('from the cradle to the grave', 'du berceau à la tombe'),
        ('national insurance', 'l’assurance nationale (les cotisations)'),
        ('austerity', 'l’austérité'),
        ('spending cuts', 'les coupes budgétaires'),
        ('a benefit claimant', 'un allocataire'),
        ('the benefit cap', 'le plafonnement des aides'),
        ('the five-week wait', 'le délai de cinq semaines'),
        ('a disability benefit', 'une allocation pour handicap'),
        ('the triple lock', 'le « triple verrou » des retraites'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/uk-burnham-brexit-neet-plan-jeunes-2026.html',
        'img': 'article',
        'alt': 'Andy Burnham, Premier ministre britannique, prononce un discours',
        'meta': 'Royaume-Uni · novembre 2026',
        'titre': 'Royaume-Uni : Burnham juge le Brexit perdant et annonce un plan pour les jeunes NEET',
    },
    'sources': [
        {'org': 'The Timms Review', 'fond': '#f3ecfb', 'coul': '#6a3a9a',
         'liens': [('https://www.gov.uk/government/publications/the-timms-review-final-report',
                    'GOV.UK: final report of the Timms Review')]},
        {'org': 'Department for Work and Pensions', 'fond': '#e6f3ef', 'coul': '#16674f',
         'liens': [('https://www.gov.uk/government/statistics/universal-credit-statistics-29-april-2013-to-13-august-2026',
                    'GOV.UK: Universal Credit statistics to August 2026')]},
        {'org': 'Office for Budget Responsibility', 'fond': '#fbf1dc', 'coul': '#8a5a00',
         'liens': [('https://obr.uk/box/trends-in-welfare-spending/',
                    'OBR: trends in welfare spending')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'Royaume-Uni · Fiche 24 · à lire en 5 minutes',
        'maj': '11 décembre 2026',
        'titre_h1': 'Le Welfare State<br>et l’austérité',
        'intro': ('Le <strong>Welfare State</strong>, c’est l’ensemble des aides par lesquelles l’État protège chacun '
                  '« du berceau à la tombe » : contre la maladie, le chômage, le handicap et la vieillesse. Il absorbe '
                  'environ <strong>11 % de la richesse nationale</strong>, d’abord pour les retraites. Depuis 2010, une '
                  'question divise le pays : faut-il le resserrer pour réduire la dette, ou le défendre comme un '
                  'filet de sécurité ?'),
        'citation': ('« Un moment révolutionnaire de l’histoire du monde est un temps pour les révolutions, non pour '
                     'le <span style="white-space:nowrap">rapiéçage. »</span>'),
        'citation_src': 'William Beveridge, rapport sur l’assurance sociale, décembre 1942 (traduit)',
        'heros_alt': ('Affiche en noir et blanc titrée « Demand the Beveridge Plan », avec une liste des prestations '
                      'promises sur des panneaux en forme de flèches'),
        'heros_legende': ('1944 : affiche de la Social Security League, reproduite dans un recueil de discours de Beveridge, '
                          'qui demande d’appliquer son plan et énumère les aides promises.'),
        'heros_credit': 'Image : « Beveridge on Beveridge » (Londres, 1944), Flickr Commons, sans restriction de droits connue',
        'idees': [
            {'annee': '1942', 'repere': 'Décembre · Le rapport Beveridge',
             'titre': 'L’État-providence naît d’un plan : vaincre cinq fléaux par une assurance pour tous.',
             'texte': ('En pleine guerre, William Beveridge veut abattre cinq « géants » : le besoin, la maladie, '
                       'l’ignorance, le taudis et l’oisiveté. Chaque travailleur verse une <strong>cotisation</strong> ; '
                       'en échange, il est protégé contre la maladie, le chômage et la vieillesse : c’est une '
                       '<strong>assurance</strong>, pas une charité.'),
             'legende': 'Oxford, 1943 : William Beveridge dans son bureau d’University College, devant une caricature de David Low sur son rapport.', 'credit': 'Photo : ministère de l’Information, domaine public'},
            {'annee': '1948', 'repere': '5 juillet · Le « jour désigné »',
             'titre': 'Le gouvernement Attlee bâtit un État-providence universel, qui remplace la charité par des droits.',
             'texte': ('Élus en 1945, les travaillistes appliquent le plan. Le 5 juillet 1948, l’assurance nationale et '
                       'l’assistance nationale entrent en vigueur : la <strong>loi sur les pauvres</strong>, héritée '
                       'd’Élisabeth Ire, disparaît. L’aide devient un <strong>droit</strong> du citoyen.'),
             'legende': 'Palais de Buckingham, 26 juillet 1945 : Clement Attlee aux côtés du roi George VI, le jour de la victoire travailliste aux élections.', 'credit': 'Photo : gouvernement britannique, domaine public'},
            {'annee': '2010', 'repere': '22 juin · Le budget d’urgence',
             'titre': 'Après la crise de 2008, l’austérité fait des aides sociales la première source d’économies.',
             'texte': ('Pour réduire le déficit, George Osborne indexe les aides sur un indice des prix plus bas, gèle les '
                       'allocations familiales, puis <strong>toutes les aides</strong> des actifs de 2016 à 2020. Les '
                       'retraités, eux, sont épargnés : l’austérité <strong>frappe d’abord les familles</strong>.'),
             'legende': 'Londres, 26 mars 2011 : des manifestants remontent Whitehall lors de la « Marche pour l’alternative » contre les coupes budgétaires.', 'credit': 'Photo : celesteh, CC BY 2.0'},
            {'annee': '2013', 'repere': '29 avril · Le premier Universal Credit',
             'titre': 'L’Universal Credit fusionne six aides en une, mais le premier versement se fait attendre.',
             'texte': ('Une seule aide mensuelle, demandée en ligne, doit <strong>simplifier</strong> le système et '
                       'inciter à reprendre un travail. Mais il faut attendre au moins <strong>cinq semaines</strong> '
                       'le premier versement. En 2026, 8,4 millions de personnes la touchent.'),
             'legende': 'Cardiff, 25 août 2026 : l’intérieur d’une agence Jobcentre Plus, où les allocataires de l’Universal Credit rencontrent leur conseiller.', 'credit': 'Photo : Sleepytimecat, CC BY 4.0'},
            {'annee': '2025', 'repere': '1er juillet · La fronde travailliste',
             'titre': 'Couper dans les aides aux malades et aux handicapés reste politiquement explosif.',
             'texte': ('Keir Starmer veut durcir l’accès au <strong>PIP</strong>, l’aide aux personnes handicapées. '
                       'Face à la révolte de ses députés, il recule : 49 votent quand même contre. En novembre 2026, le '
                       'rapport Timms demande de garder une <strong>aide en espèces</strong> pour tous.'),
             'legende': 'Portsmouth, 5 avril 2025 : manifestation du collectif Crips Against Cuts ; une pancarte dit « Toujours pas assez handicapé pour le PIP ».', 'credit': 'Photo : Tim Sheerman-Chase, CC BY 2.0'},
        ],
        'chiffres': [
            {'etiquette': 'Dépenses sociales (part du PIB)', 'grand': '11,1 %',
             'barres': [('Pic de 2012-2013', '12,3 %', 12.3, 'e'), ('2026-2027', '11,1 %', 11.1, 'r')],
             'texte': ('Un niveau élevé, mais sous le <strong>pic</strong> du début de l’austérité.')},
            {'etiquette': 'Allocataires de l’Universal Credit', 'grand': '8,4 millions',
             'barres': [('Décembre 2023', '6,3 M', 6.3, 'e'), ('Août 2026', '8,4 M', 8.4, 'r')],
             'texte': ('Les anciennes aides y passent ; <strong>37,6 %</strong> des allocataires ont un emploi.')},
            {'etiquette': 'Plafond des aides par an (couple, hors Londres)', 'grand': '22 020 £',
             'barres': [('En 2013', '26 000 £', 26000, 'e'), ('En 2026', '22 020 £', 22020, 'r')],
             'texte': ('Plus bas qu’en 2013, <strong>malgré l’inflation</strong> : le plafond a été abaissé.')},
            {'etiquette': 'Hausse de la pension d’État (avril 2026)', 'grand': '+4,8 %',
             'barres': [('Garantie minimale', '2,5 %', 2.5, 'e'), ('Hausse des prix', '3,8 %', 3.8, 'e'),
                        ('Hausse accordée', '4,8 %', 4.8, 'r')],
             'texte': ('Le « <strong>triple verrou</strong> » retient le plus haut des salaires, des prix ou 2,5 %.')},
        ],
        'dates_s': 'la plus récente en premier : quand l’État-providence s’étend, quand il se resserre',
        'sens': {'v': '▲ L’État-providence s’étend', 'r': '▼ L’État-providence se resserre'},
        'dates': [
            {'date': '24 nov. 2026', 'sens': 'v', 'titre': 'Le rapport Timms',
             'texte': ('Le PIP doit rester une aide en espèces, <strong>sans condition de ressources</strong>.')},
            {'date': 'Avril 2016', 'sens': 'r', 'titre': 'Le gel des aides',
             'texte': ('Les aides des actifs restent au même montant <strong>pendant quatre ans</strong>.')},
            {'date': '1er avril 2013', 'sens': 'r', 'titre': 'La « taxe sur les chambres »',
             'texte': ('L’aide au logement baisse de <strong>14 %</strong> pour une chambre en trop, de 25 % pour deux.')},
            {'date': 'Avril 2011', 'sens': 'v', 'titre': 'Le « triple verrou » des retraites',
             'texte': ('La pension d’État suit le plus haut des <strong>salaires, des prix ou 2,5 %</strong>.')},
            {'date': '16 déc. 1911', 'sens': 'v', 'titre': 'La première assurance nationale',
             'texte': ('Lloyd George crée une assurance <strong>maladie et chômage</strong> financée par les cotisations.')},
        ],
        'article_resume': ('Le rapport Milburn propose une <strong>allocation jeunesse</strong> à la place des aides '
                           'santé des 16-24 ans ; un livre blanc sur les aides est attendu début 2027.'),
        'sources': [
            {'date': '24 nov. 2026',
             'texte': ('Le rapport Timms recommande de garder le PIP en <strong>espèces</strong>, sans condition de '
                       'ressources, pour ceux qui travaillent ou non.')},
            {'date': '17 nov. 2026',
             'texte': ('<strong>8,4 millions</strong> de personnes touchent l’Universal Credit en août 2026, contre 8 '
                       'millions un an plus tôt.')},
            {'date': 'Oct. 2026',
             'texte': ('Les aides liées à la <strong>santé</strong> atteignent 2,8 % du PIB et devraient encore '
                       'augmenter d’ici 2032.')},
        ],
    },
    'en': {
        'ligne': 'United Kingdom · Fiche 24 · 5-minute read',
        'maj': '11 December 2026',
        'titre_h1': 'The welfare state<br>and austerity',
        'intro': ('The <strong>welfare state</strong> is the set of benefits through which the state protects everyone '
                  '“from the cradle to the grave”: against sickness, unemployment, disability and old age. It takes '
                  'about <strong>11% of national income</strong>, mostly for pensions. Since 2010, one question has '
                  'divided the country: should it be cut back to reduce the debt, or defended as a safety net?'),
        'citation': ('“A revolutionary moment in the world’s history is a time for revolutions, not for '
                     '<span style="white-space:nowrap">patching.”</span>'),
        'citation_src': 'William Beveridge, report on social insurance, December 1942',
        'heros_alt': ('Black-and-white poster headed “Demand the Beveridge Plan”, listing the promised benefits on '
                      'arrow-shaped signposts'),
        'heros_legende': ('1944: a Social Security League poster, reproduced in a collection of Beveridge’s speeches, urging '
                          'that his plan be carried out and listing the benefits it promised.'),
        'heros_credit': 'Image: “Beveridge on Beveridge” (London, 1944), Flickr Commons, no known copyright restrictions',
        'idees': [
            {'annee': '1942', 'repere': 'December · The Beveridge Report',
             'titre': 'The welfare state was born from a plan: defeat five evils through insurance for all.',
             'texte': ('In the middle of the war, William Beveridge set out to slay five “giants”: Want, Disease, '
                       'Ignorance, Squalor and Idleness. Every worker pays a <strong>contribution</strong>; in return, '
                       'they are covered against sickness, unemployment and old age: it is <strong>insurance</strong>, '
                       'not charity.'),
             'legende': 'Oxford, 1943: William Beveridge in his study at University College, in front of a David Low cartoon about his report.', 'credit': 'Photo: Ministry of Information, public domain'},
            {'annee': '1948', 'repere': '5 July · The “appointed day”',
             'titre': 'The Attlee government built a universal welfare state that replaced charity with rights.',
             'texte': ('Elected in 1945, Labour put the plan into practice. On 5 July 1948, national insurance and '
                       'national assistance came into force: the <strong>Poor Law</strong>, dating back to Elizabeth I, '
                       'was abolished. Help became a citizen’s <strong>right</strong>.'),
             'legende': 'Buckingham Palace, 26 July 1945: Clement Attlee beside King George VI on the day of Labour’s election victory.', 'credit': 'Photo: British Government, public domain'},
            {'annee': '2010', 'repere': '22 June · The emergency Budget',
             'titre': 'After the 2008 crash, austerity made welfare the first source of savings.',
             'texte': ('To cut the deficit, George Osborne linked benefits to a lower price index, froze child benefit, '
                       'then froze <strong>all working-age benefits</strong> from 2016 to 2020. Pensioners were spared: '
                       'austerity <strong>hit families first</strong>.'),
             'legende': 'London, 26 March 2011: protesters march up Whitehall in the “March for the Alternative” against spending cuts.', 'credit': 'Photo: celesteh, CC BY 2.0'},
            {'annee': '2013', 'repere': '29 April · The first Universal Credit',
             'titre': 'Universal Credit merged six benefits into one, but the first payment is slow to come.',
             'texte': ('A single monthly payment, claimed online, was meant to <strong>simplify</strong> the system and '
                       'make work pay. But claimants wait at least <strong>five weeks</strong> for their first payment. '
                       'In 2026, 8.4 million people receive it.'),
             'legende': 'Cardiff, 25 August 2026: inside a Jobcentre Plus office, where Universal Credit claimants meet their work coach.', 'credit': 'Photo: Sleepytimecat, CC BY 4.0'},
            {'annee': '2025', 'repere': '1 July · The Labour revolt',
             'titre': 'Cutting benefits for sick and disabled people remains politically explosive.',
             'texte': ('Keir Starmer wanted to tighten access to <strong>PIP</strong>, the disability benefit. Faced '
                       'with a revolt by his MPs, he backed down, yet 49 still voted against. In November 2026, the '
                       'Timms Review called for PIP to stay a <strong>cash benefit</strong> for all.'),
             'legende': 'Portsmouth, 5 April 2025: a Crips Against Cuts protest; one placard reads “Still not disabled enough for PIP”.', 'credit': 'Photo: Tim Sheerman-Chase, CC BY 2.0'},
        ],
        'chiffres': [
            {'etiquette': 'Welfare spending (share of GDP)', 'grand': '11.1%',
             'barres': [('2012-13 peak', '12.3%', 12.3, 'e'), ('2026-27', '11.1%', 11.1, 'r')],
             'texte': ('High, but below the <strong>peak</strong> at the start of austerity.')},
            {'etiquette': 'People on Universal Credit', 'grand': '8.4 million',
             'barres': [('December 2023', '6.3 m', 6.3, 'e'), ('August 2026', '8.4 m', 8.4, 'r')],
             'texte': ('Old benefits are moving onto it; <strong>37.6%</strong> of claimants are in work.')},
            {'etiquette': 'Benefit cap a year (couple, outside London)', 'grand': '£22,020',
             'barres': [('In 2013', '£26,000', 26000, 'e'), ('In 2026', '£22,020', 22020, 'r')],
             'texte': ('Lower than in 2013, <strong>despite inflation</strong>: the cap was cut.')},
            {'etiquette': 'State pension rise (April 2026)', 'grand': '+4.8%',
             'barres': [('Minimum guarantee', '2.5%', 2.5, 'e'), ('Price rise', '3.8%', 3.8, 'e'),
                        ('Rise granted', '4.8%', 4.8, 'r')],
             'texte': ('The “<strong>triple lock</strong>” takes the highest of earnings, prices or 2.5%.')},
        ],
        'dates_s': 'most recent first: when the welfare state grows, when it shrinks',
        'sens': {'v': '▲ The welfare state grows', 'r': '▼ The welfare state shrinks'},
        'dates': [
            {'date': '24 Nov. 2026', 'sens': 'v', 'titre': 'The Timms Review',
             'texte': ('PIP should stay a cash benefit, <strong>not means-tested</strong>.')},
            {'date': 'April 2016', 'sens': 'r', 'titre': 'The benefit freeze',
             'texte': ('Working-age benefits stay at the same cash level <strong>for four years</strong>.')},
            {'date': '1 April 2013', 'sens': 'r', 'titre': 'The “bedroom tax”',
             'texte': ('Housing benefit falls by <strong>14%</strong> for one spare bedroom, 25% for two.')},
            {'date': 'April 2011', 'sens': 'v', 'titre': 'The pensions “triple lock”',
             'texte': ('The state pension follows the highest of <strong>earnings, prices or 2.5%</strong>.')},
            {'date': '16 Dec. 1911', 'sens': 'v', 'titre': 'The first national insurance',
             'texte': ('Lloyd George creates <strong>health and unemployment</strong> insurance funded by contributions.')},
        ],
        'article_resume': ('The Milburn review proposes a <strong>youth allowance</strong> instead of health benefits '
                           'for 16 to 24-year-olds; a white paper on benefits is due in early 2027.'),
        'sources': [
            {'date': '24 Nov. 2026',
             'texte': ('The Timms Review recommends keeping PIP as <strong>cash</strong>, not means-tested, for people '
                       'in and out of work.')},
            {'date': '17 Nov. 2026',
             'texte': ('<strong>8.4 million</strong> people were on Universal Credit in August 2026, up from 8 million a '
                       'year earlier.')},
            {'date': 'Oct. 2026',
             'texte': ('<strong>Health-related</strong> benefits have reached 2.8% of GDP and are set to keep rising to '
                       '2032.')},
        ],
    },
}
