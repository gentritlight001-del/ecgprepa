"""Fiche express États-Unis n° 27 : le système de santé (décembre 2026).

Faite à la demande du propriétaire (« continue », après la fiche 26), le 8 décembre 2026, et mise en ligne directement comme
les fiches 03 à 26. Périmètre : l'assurance liée à l'emploi, l'échec de l'assurance universelle, l'Obamacare, le coût du
système, le prix des médicaments. Ne reprend ni la création de Medicare et Medicaid en 1965 (fiche 04), ni l'arrêt NFIB v.
Sebelius de 2012 (fiche 08), ni la date du 23 mars 2010 (fiche 15), ni les coupes de 2025 dans Medicaid (fiche 18), ni la fin
des crédits d'impôt renforcés et les 114 % de KFF (sujet « L'Amérique inabordable »).

Faits vérifiés le 8 décembre 2026 (recherche web) :
- Ted Kennedy, convention démocrate de Denver, 25 août 2008 (transcription PBS) : « every American […] will have decent,
  quality health care as a fundamental right and not a privilege ».
- Census, Health Insurance Coverage in the United States: 2025 (P60-291, 15 septembre 2026, page lue) : 26,7 millions de
  personnes (7,9 %) sans assurance toute l'année 2025, pas de différence significative avec 2024 ; assurance par l'emploi
  53,5 %, Medicare 20,1 %, Medicaid 17,1 % ; 16,3 % de non-assurés en 2010.
- Peterson-KFF Health System Tracker, 11 mars 2026 (page lue) : dépenses de santé de 14 775 $ par habitant aux États-Unis en
  2024, contre 7 860 $ en moyenne dans les pays riches comparables ; record de 18,7 % du PIB en 2020 (17,2 % en 2024).
- Peterson-KFF, 31 mars 2026 (page lue) : espérance de vie de 79,0 ans en 2024 (record), contre 82,7 ans dans les pays riches
  comparables ; écart ramené de 4,1 à 3,7 ans, avec moins de morts par overdose, du Covid et de maladies chroniques.
- CNBC, 30 novembre 2026 (page lue) : environ 20 millions d'assurés de l'Obamacare ont perdu les aides renforcées fin 2025 ;
  les démocrates, majoritaires au Congrès en 2027, veulent les rétablir.
- Truman propose une assurance maladie nationale le 19 novembre 1945 ; plan Clinton abandonné le 26 septembre 1994
  (annonce de George Mitchell).
- Inflation Reduction Act signé le 16 août 2022 : Medicare négocie le prix de 10 médicaments, baisses de 38 % à 79 % en
  vigueur le 1er janvier 2026 (CMS) ; accord Trump-Pfizer du 30 septembre 2025 (prix « de la nation la plus favorisée »
  pour Medicaid).
- Abrogation de l'Obamacare rejetée au Sénat le 28 juillet 2017 par 49 voix contre 51 (vote de John McCain) ; loi fiscale du
  22 décembre 2017 : amende de l'obligation d'assurance ramenée à zéro à partir de 2019 ; Medicare Modernization Act (partie D,
  médicaments) signé le 8 décembre 2003, en vigueur en 2006.
De mémoire (non revérifié en ligne) : en 1943, les avantages sociaux échappent au gel des salaires de guerre et l'assurance
offerte par l'employeur est exonérée d'impôt ; Kaiser Permanente née dans les chantiers navals Kaiser de Richmond ; l'opposition
des médecins (AMA) au plan Truman, dénoncé comme « médecine socialisée » ; l'option publique abandonnée en 2009 ; l'entrée en
vigueur des marchés d'assurance et de l'obligation de s'assurer le 1er janvier 2014 ; les États-Unis, seul pays riche sans
couverture universelle ; le poids des prix et des frais administratifs dans les dépenses ; les dettes médicales.
Photos (Wikimedia Commons) : marche « Medicare for All » à Seattle, 24 juillet 2021 (Aaron Lucas, CC BY-SA 4.0) ; chantier
naval n° 3 de Richmond, 1944 (US Navy, domaine public, faible définition) ; Hillary Clinton devant le Congrès, septembre 1993
(Maureen Keating, CQ Roll Call, Bibliothèque du Congrès, domaine public) ; Obama signe l'Affordable Care Act, 23 mars 2010
(Pete Souza, Maison-Blanche, domaine public) ; Texas Medical Center et centre de Houston, 2 juillet 2009 (UTHealth, CC BY-SA
3.0) ; Biden et des élus du Congrès le jour de la signature de l'IRA, 16 août 2022 (Maison-Blanche, domaine public).
"""

FICHE = {
    'slug': 'le-systeme-de-sante',
    'surligne': 'rgba(80,190,180,.26)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Système de santé',
             'titre_fr': 'Le système de santé · Civilisation anglophone',
             'titre_en': 'The health care system · Civilisation anglophone',
             'description': ('Fiche express sur le système de santé aux États-Unis : assurance liée à l’emploi, échec de '
                             'l’assurance universelle, Obamacare, coût record, prix des médicaments. En anglais, avec une '
                             'version française.')},
    'heros': {'img': 'heros', 'cadre': '40% 50%'},
    'idees': [
        {'img': 'emploi', 'cadre': '50% 50%'},
        {'img': 'clinton', 'cadre': '60% 40%'},
        {'img': 'aca', 'cadre': '72% 45%'},
        {'img': 'hopital', 'cadre': '50% 60%'},
        {'img': 'ira', 'cadre': '50% 45%'},
    ],
    'images': {
        'heros': 'images/sante-heros.webp',
        'emploi': 'images/sante-emploi.webp',
        'clinton': 'images/sante-clinton.webp',
        'aca': 'images/sante-aca.webp',
        'hopital': 'images/sante-hopital.webp',
        'ira': 'images/sante-ira.webp',
        'article': '../../../../actualites/en/images/us-rougeole-cdc-5182-cas-2026.webp',
    },
    'mots': [
        ('health insurance', 'l’assurance santé'),
        ('employer-sponsored coverage', 'l’assurance fournie par l’employeur'),
        ('the uninsured', 'les non-assurés'),
        ('a deductible', 'une franchise'),
        ('a pre-existing condition', 'une maladie préexistante'),
        ('universal coverage', 'la couverture universelle'),
        ('socialized medicine', 'la médecine étatisée'),
        ('a single-payer system', 'un système à payeur unique'),
        ('the individual mandate', 'l’obligation de s’assurer'),
        ('prescription drugs', 'les médicaments sur ordonnance'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/us-rougeole-cdc-5182-cas-2026.html',
        'img': 'article',
        'alt': 'Une affiche du département de la Santé de Pennsylvanie annonçant une séance de vaccination contre la rougeole',
        'meta': 'États-Unis · novembre 2026',
        'titre': 'États-Unis : les CDC recensent 5 182 cas de rougeole en 2026, le plus haut niveau depuis 1991',
    },
    'sources': [
        {'org': 'CNBC', 'fond': '#e6eef9', 'coul': '#1f4e96',
         'liens': [('https://www.cnbc.com/2026/11/30/obamacare-aca-subsidies-democrats-trump-republicans-2027.html',
                    'CNBC : Obamacare subsidies could return in 2027')]},
        {'org': 'Census', 'fond': '#e7f0ea', 'coul': '#1f6b4a',
         'liens': [('https://www.census.gov/library/publications/2026/demo/p60-291.html',
                    'Census : Health Insurance Coverage in the U.S., 2025')]},
        {'org': 'KFF', 'fond': '#e0f2f1', 'coul': '#0f766e',
         'liens': [('https://www.healthsystemtracker.org/chart-collection/u-s-life-expectancy-compare-countries/',
                    'KFF : How does U.S. life expectancy compare?')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 27 · à lire en 5 minutes',
        'maj': '8 décembre 2026',
        'titre_h1': 'Le système de santé',
        'h1_taille': 62,
        'intro': ('Les États-Unis consacrent à la santé plus d’argent que n’importe quel autre pays, mais ils n’ont jamais '
                  'créé d’assurance maladie pour tous. La plupart des Américains sont assurés par leur '
                  '<strong>employeur</strong>, les plus âgés et les plus pauvres par l’État, et des millions ne le sont pas '
                  'du tout. Une question divise le pays : la santé est-elle un <strong>droit</strong> que l’État doit '
                  'garantir, ou un <strong>service</strong> qu’on achète ?'),
        'citation': ('« Chaque Américain […] aura des soins de qualité, comme un droit fondamental et non un '
                     '<span style="white-space:nowrap">privilège. »</span>'),
        'citation_src': ('Ted Kennedy, sénateur du Massachusetts, discours à la convention démocrate de Denver, 25 août 2008 '
                         '(traduit)'),
        'heros_alt': ('Une rue du centre de Seattle au soleil : au fond, un cortège de manifestants avec des pancartes'),
        'heros_legende': ('Seattle, 24 juillet 2021 : une marche pour « Medicare for All », l’assurance maladie publique pour '
                          'tous, remonte une rue du centre-ville.'),
        'heros_credit': 'Photo : Aaron Lucas, CC BY-SA 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1943', 'repere': 'Les avantages sociaux échappent au gel des salaires',
             'titre': 'Aux États-Unis, l’assurance santé dépend d’abord de l’emploi.',
             'texte': ('Pendant la guerre, les salaires sont gelés : pour attirer les ouvriers, les entreprises offrent une '
                       '<strong>assurance santé</strong>, sans impôt à payer dessus. Le modèle est resté : perdre son '
                       'travail, c’est souvent <strong>perdre sa couverture</strong>.'),
             'legende': ('Richmond (Californie), 1944 : vue d’avion du chantier naval n° 3 de Kaiser, dont les ouvriers '
                         'recevaient une assurance santé de l’entreprise.'),
             'credit': 'Photo : US Navy, domaine public, via Wikimedia Commons'},
            {'annee': '1945', 'repere': '19 nov. · Le plan Truman',
             'titre': 'L’assurance maladie pour tous a toujours échoué face à la peur de la « médecine socialisée ».',
             'texte': ('Truman propose une <strong>assurance nationale</strong> ; les médecins la dénoncent comme du '
                       'socialisme. Le plan de Bill et Hillary Clinton échoue à son tour dans les années 1990 : le pays '
                       'reste le seul riche <strong>sans couverture universelle</strong>.'),
             'legende': ('Washington, septembre 1993 : Hillary Clinton, chargée par son mari de la réforme de la santé, '
                         'devant une commission du Congrès.'),
             'credit': 'Photo : Maureen Keating, CQ Roll Call, domaine public, via la Bibliothèque du Congrès'},
            {'annee': '2014', 'repere': '1er janv. · L’Obamacare entre en vigueur',
             'titre': 'L’Obamacare a réduit de moitié le nombre de non-assurés, sans créer d’assurance publique pour tous.',
             'texte': ('La loi oblige les assureurs à couvrir les <strong>malades déjà atteints</strong>, aide à payer les '
                       'contrats et élargit Medicaid aux plus modestes. Mais l’<strong>option publique</strong> a été '
                       'abandonnée : on reste assuré par des compagnies privées.'),
             'legende': ('Washington, 23 mars 2010 : Barack Obama signe la loi sur la santé, l’Affordable Care Act, entouré '
                         'd’élus démocrates et de Joe Biden.'),
             'credit': 'Photo : Pete Souza, Maison-Blanche, domaine public, via Wikimedia Commons'},
            {'annee': '2020', 'repere': 'Record : 18,7 % du PIB pour la santé',
             'titre': 'Le pays dépense le plus au monde pour sa santé, sans soigner mieux.',
             'texte': ('La facture vient surtout des <strong>prix</strong> : hôpitaux, médecins et médicaments coûtent bien '
                       'plus cher qu’ailleurs, et la paperasse des assureurs pèse lourd. Beaucoup de malades '
                       '<strong>renoncent aux soins</strong> ou s’endettent pour se soigner.'),
             'legende': ('Houston (Texas), 2 juillet 2009 : au premier plan, les tours du Texas Medical Center, l’un des plus '
                         'grands complexes hospitaliers du monde ; au fond, le centre-ville.'),
             'credit': 'Photo : UTHealth, CC BY-SA 3.0, via Wikimedia Commons'},
            {'annee': '2022', 'repere': '16 août · Medicare peut négocier',
             'titre': 'Le prix des médicaments est devenu un combat des deux partis.',
             'texte': ('Pour la première fois, Medicare <strong>négocie</strong> le prix de dix médicaments, en baisse depuis '
                       'janvier 2026. Trump, lui, signe des accords avec les laboratoires pour s’aligner sur les prix de '
                       'l’étranger : chaque camp veut se montrer <strong>plus dur avec les laboratoires</strong>.'),
             'legende': ('Washington, 16 août 2022 : à la Maison-Blanche, Joe Biden pose avec des élus démocrates du Congrès, '
                         'le jour où il signe la loi qui permet à Medicare de négocier.'),
             'credit': 'Photo : Maison-Blanche, domaine public, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Américains sans assurance', 'grand': '7,9 %',
             'barres': [('2010', '16,3 %', 16.3, 'r'), ('2025', '7,9 %', 7.9, 'e')],
             'texte': ('La part des <strong>non-assurés</strong> a été <strong>divisée par deux</strong>, mais 26,7 millions '
                       'de personnes restent sans couverture.')},
            {'etiquette': 'Dépenses de santé par habitant, 2024', 'grand': '14 775 $', 'taille': 44,
             'barres': [('États-Unis', '14 775 $', 14775, 'r'), ('Pays riches comparables', '7 860 $', 7860, 'e')],
             'texte': ('Presque <strong>deux fois plus</strong> que les autres pays riches, surtout parce que les '
                       '<strong>prix</strong> y sont plus élevés.')},
            {'etiquette': 'Espérance de vie à la naissance, 2024', 'grand': '79 ans',
             'barres': [('Pays riches comparables', '82,7 ans', 82.7, 'e'), ('États-Unis', '79,0 ans', 79.0, 'r')],
             'texte': ('Plus de dépenses, mais une vie <strong>plus courte de près de quatre ans</strong> : '
                       'overdoses, obésité et <strong>inégalités d’accès</strong> aux soins pèsent lourd.')},
            {'etiquette': 'Comment les Américains sont assurés, 2025', 'grand': '53,5 %',
             'barres': [('Par l’employeur', '53,5 %', 53.5, 'r'), ('Medicare (65 ans et plus)', '20,1 %', 20.1, 'e'),
                        ('Medicaid (revenus modestes)', '17,1 %', 17.1, 'e')],
             'texte': ('Plus d’un Américain sur deux est assuré <strong>par son travail</strong> ; l’État couvre surtout les '
                       '<strong>personnes âgées</strong> et les plus modestes.')},
        ],
        'dates_s': 'la plus récente en premier : l’accès aux soins progresse-t-il ?',
        'sens': {'v': '▲ L’accès aux soins progresse', 'r': '▼ La réforme échoue ou recule'},
        'dates': [
            {'date': '30 sept. 2025', 'sens': 'v', 'titre': 'L’accord Trump-Pfizer',
             'texte': ('Pfizer promet de vendre ses médicaments à Medicaid au <strong>prix le plus bas</strong> des autres pays '
                       'riches : le premier d’une série d’accords avec les <strong>laboratoires</strong>.')},
            {'date': '22 déc. 2017', 'sens': 'r', 'titre': 'Plus d’amende pour les non-assurés',
             'texte': ('La réforme fiscale de Trump ramène à <strong>zéro</strong>, à partir de 2019, l’amende de ceux qui '
                       'ne s’assurent pas : l’Obamacare est <strong>affaibli</strong>.')},
            {'date': '28 juil. 2017', 'sens': 'v', 'titre': 'L’Obamacare sauvé de justesse',
             'texte': ('Le pouce baissé du républicain <strong>John McCain</strong> fait échouer l’abrogation de la loi au '
                       'Sénat, par <strong>49 voix contre 51</strong>.')},
            {'date': '8 déc. 2003', 'sens': 'v', 'titre': 'Medicare paie les médicaments',
             'texte': ('George W. Bush signe la plus grande extension de Medicare : à partir de 2006, les retraités sont aidés '
                       'pour payer leurs <strong>médicaments</strong>.')},
            {'date': '26 sept. 1994', 'sens': 'r', 'titre': 'Le plan Clinton enterré',
             'texte': ('Faute de majorité au Congrès, les démocrates <strong>renoncent</strong> à la réforme, combattue par '
                       'les <strong>assureurs</strong> et les républicains.')},
        ],
        'article_resume': ('En 2026, la rougeole atteint son plus haut niveau depuis 1991 : <strong>5 182 cas</strong> début '
                           'novembre, et le pays risque de perdre son statut de pays où elle est <strong>éliminée</strong>.'),
        'sources': [
            {'date': '30 nov. 2026',
             'texte': ('Environ <strong>20 millions</strong> d’assurés ont perdu les aides renforcées de l’Obamacare : les '
                       'démocrates veulent les rétablir en 2027.')},
            {'date': '15 sept. 2026',
             'texte': ('En 2025, la part des Américains <strong>sans assurance</strong> ne recule plus : elle reste au même '
                       'niveau qu’en 2024.')},
            {'date': '31 mars 2026',
             'texte': ('L’écart d’<strong>espérance de vie</strong> avec les pays riches se réduit un peu, avec moins de '
                       'morts par <strong>overdose</strong> et du Covid.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 27 · 5-minute read',
        'maj': '8 December 2026',
        'titre_h1': 'The health care system',
        'h1_taille': 62,
        'intro': ('The United States spends more money on health than any other country, yet it has never created health '
                  'insurance for everyone. Most Americans are insured through their <strong>employer</strong>, the elderly and '
                  'the poorest by the state, and millions are not insured at all. One question divides the country: is '
                  'health care a <strong>right</strong> the state must guarantee, or a <strong>service</strong> you buy?'),
        'citation': ('“Every American […] will have decent, quality health care as a fundamental right and not a '
                     '<span style="white-space:nowrap">privilege.”</span>'),
        'citation_src': 'Ted Kennedy, senator from Massachusetts, speech to the Democratic convention in Denver, 25 August 2008',
        'heros_alt': 'A sunny downtown street in Seattle: in the background, a march of protesters with signs',
        'heros_legende': ('Seattle, 24 July 2021: a march for “Medicare for All”, public health insurance for everyone, moves '
                          'up a downtown street.'),
        'heros_credit': 'Photo: Aaron Lucas, CC BY-SA 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1943', 'repere': 'Fringe benefits escape the wage freeze',
             'titre': 'In the United States, health insurance depends first on your job.',
             'texte': ('During the war, wages were frozen: to attract workers, companies offered <strong>health '
                       'insurance</strong>, with no tax to pay on it. The model stuck: losing your job often means '
                       '<strong>losing your coverage</strong>.'),
             'legende': ('Richmond, California, 1944: aerial view of Kaiser’s Shipyard No. 3, whose workers received health '
                         'insurance from the company.'),
             'credit': 'Photo: US Navy, public domain, via Wikimedia Commons'},
            {'annee': '1945', 'repere': '19 Nov. · The Truman plan',
             'titre': 'Health insurance for all has always failed against the fear of “socialized medicine”.',
             'texte': ('Truman proposed <strong>national insurance</strong>; doctors denounced it as socialism. Bill and Hillary '
                       'Clinton’s plan failed in turn in the 1990s: the country remains the only rich one <strong>without '
                       'universal coverage</strong>.'),
             'legende': ('Washington, September 1993: Hillary Clinton, put in charge of health reform by her husband, before a '
                         'congressional committee.'),
             'credit': 'Photo: Maureen Keating, CQ Roll Call, public domain, via the Library of Congress'},
            {'annee': '2014', 'repere': '1 Jan. · Obamacare takes effect',
             'titre': 'Obamacare halved the number of uninsured, without creating public insurance for all.',
             'texte': ('The law forces insurers to cover <strong>people who are already sick</strong>, helps pay for plans and '
                       'expands Medicaid to the poorest. But the <strong>public option</strong> was dropped: people are still '
                       'insured by private companies.'),
             'legende': ('Washington, 23 March 2010: Barack Obama signs the health law, the Affordable Care Act, surrounded by '
                         'Democratic lawmakers and Joe Biden.'),
             'credit': 'Photo: Pete Souza, White House, public domain, via Wikimedia Commons'},
            {'annee': '2020', 'repere': 'Record: 18.7% of GDP on health',
             'titre': 'The country spends the most in the world on health, without better care.',
             'texte': ('The bill comes mostly from <strong>prices</strong>: hospitals, doctors and drugs cost far more than '
                       'elsewhere, and insurers’ paperwork weighs heavily. Many patients <strong>go without care</strong> or '
                       'fall into debt to get treated.'),
             'legende': ('Houston, Texas, 2 July 2009: in the foreground, the towers of the Texas Medical Center, one of the '
                         'largest hospital complexes in the world; in the background, downtown.'),
             'credit': 'Photo: UTHealth, CC BY-SA 3.0, via Wikimedia Commons'},
            {'annee': '2022', 'repere': '16 Aug. · Medicare can negotiate',
             'titre': 'Drug prices have become a fight for both parties.',
             'texte': ('For the first time, Medicare <strong>negotiates</strong> the price of ten drugs, lower since January '
                       '2026. Trump, for his part, signs deals with drugmakers to match prices abroad: each side wants to look '
                       '<strong>tougher on drug companies</strong>.'),
             'legende': ('Washington, 16 August 2022: at the White House, Joe Biden poses with Democratic members of Congress on '
                         'the day he signs the law that lets Medicare negotiate.'),
             'credit': 'Photo: The White House, public domain, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Americans without health insurance', 'grand': '7.9%',
             'barres': [('2010', '16.3%', 16.3, 'r'), ('2025', '7.9%', 7.9, 'e')],
             'texte': ('The share of the <strong>uninsured</strong> has been <strong>cut in half</strong>, but 26.7 million '
                       'people still have no coverage.')},
            {'etiquette': 'Health spending per person, 2024', 'grand': '$14,775', 'taille': 44,
             'barres': [('United States', '$14,775', 14775, 'r'), ('Comparable rich countries', '$7,860', 7860, 'e')],
             'texte': ('Almost <strong>twice as much</strong> as other rich countries, mostly because <strong>prices</strong> '
                       'are higher.')},
            {'etiquette': 'Life expectancy at birth, 2024', 'grand': '79 years',
             'barres': [('Comparable rich countries', '82.7 years', 82.7, 'e'), ('United States', '79.0 years', 79.0, 'r')],
             'texte': ('More spending, but a life <strong>almost four years shorter</strong>: overdoses, obesity and '
                       '<strong>unequal access</strong> to care weigh heavily.')},
            {'etiquette': 'How Americans are insured, 2025', 'grand': '53.5%',
             'barres': [('Through an employer', '53.5%', 53.5, 'r'), ('Medicare (65 and over)', '20.1%', 20.1, 'e'),
                        ('Medicaid (low income)', '17.1%', 17.1, 'e')],
             'texte': ('More than one American in two is insured <strong>through work</strong>; the state mostly covers the '
                       '<strong>elderly</strong> and the poorest.')},
        ],
        'dates_s': 'most recent first: is access to care improving?',
        'sens': {'v': '▲ Access to care improves', 'r': '▼ Reform fails or goes backward'},
        'dates': [
            {'date': '30 Sept. 2025', 'sens': 'v', 'titre': 'The Trump-Pfizer deal',
             'texte': ('Pfizer promises to sell its drugs to Medicaid at the <strong>lowest price</strong> paid in other rich '
                       'countries: the first of a series of deals with <strong>drugmakers</strong>.')},
            {'date': '22 Dec. 2017', 'sens': 'r', 'titre': 'No more penalty for the uninsured',
             'texte': ('Trump’s tax reform cuts to <strong>zero</strong>, from 2019, the penalty for not buying insurance: '
                       'Obamacare is <strong>weakened</strong>.')},
            {'date': '28 July 2017', 'sens': 'v', 'titre': 'Obamacare narrowly saved',
             'texte': ('The thumbs-down of Republican <strong>John McCain</strong> sinks the repeal of the law in the Senate, by '
                       '<strong>49 votes to 51</strong>.')},
            {'date': '8 Dec. 2003', 'sens': 'v', 'titre': 'Medicare pays for drugs',
             'texte': ('George W. Bush signs the largest expansion of Medicare: from 2006, retirees get help paying for their '
                       '<strong>prescription drugs</strong>.')},
            {'date': '26 Sept. 1994', 'sens': 'r', 'titre': 'The Clinton plan is buried',
             'texte': ('Lacking a majority in Congress, Democrats <strong>give up</strong> on the reform, fought by '
                       '<strong>insurers</strong> and Republicans.')},
        ],
        'article_resume': ('In 2026, measles reaches its highest level since 1991: <strong>5,182 cases</strong> in early November, '
                           'and the country may lose its status as a place where the disease is <strong>eliminated</strong>.'),
        'sources': [
            {'date': '30 Nov. 2026',
             'texte': ('About <strong>20 million</strong> enrollees lost Obamacare’s enhanced subsidies: Democrats want to '
                       'restore them in 2027.')},
            {'date': '15 Sept. 2026',
             'texte': ('In 2025, the share of Americans <strong>without insurance</strong> stops falling: it stays at the same '
                       'level as in 2024.')},
            {'date': '31 Mar. 2026',
             'texte': ('The <strong>life expectancy</strong> gap with rich countries narrows a little, with fewer deaths from '
                       '<strong>overdoses</strong> and Covid.')},
        ],
    },
}
