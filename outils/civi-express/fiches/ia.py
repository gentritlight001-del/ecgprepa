"""Fiche express États-Unis n° 42 : l'intelligence artificielle (décembre 2026).

Faite à la demande du propriétaire (« 42 »), le 11 décembre 2026, et mise en ligne directement comme les fiches 03 à 41.
Huitième fiche du thème « Économie, numérique, climat ».
Périmètre : la course à l'IA menée par des entreprises privées, l'absence de loi fédérale et les lois des États, la rivalité avec
la Chine sur les puces, l'emploi des jeunes, les grèves et procès des créateurs. Ne reprend pas l'écosystème de la Silicon Valley,
les rachats ni la taxe sur les centres de données (fiche 38), les algorithmes des réseaux sociaux (fiche 39), les fausses
informations (fiche 40), les droits de douane (fiche 36), l'énergie des centres de données (fiche 44) ni la Chine en général
(fiche 46).

Faits vérifiés le 11 décembre 2026 (recherche web, pages lues) :
- J. D. Vance, sommet pour l'action sur l'IA, Paris, 11 février 2025 (transcription de la Maison-Blanche) : « The AI future is not
  going to be won by hand-wringing about safety. It will be won by building. »
- Stanford HAI, AI Index 2025 : investissement privé dans l'IA en 2024, États-Unis 109,1 milliards de dollars, Chine 9,3,
  Royaume-Uni 4,5 ; modèles marquants en 2024 : États-Unis 40, Chine 15, Europe 3 ; près de 90 % des modèles marquants viennent de
  l'industrie (60 % en 2023).
- Stanford Digital Economy Lab, 12 août 2026 (données de paie ADP jusqu'en juin 2026) : chez les 22-25 ans, l'emploi dans les deux
  quintiles de métiers les plus exposés à l'IA recule d'environ 11 % de novembre 2022 à juin 2026, contre une hausse d'environ 10 %
  dans les trois moins exposés ; pas de suppression d'emplois généralisée ; l'ajustement passe par moins d'embauches de jeunes.
- Pew Research Center : 52 % des Américains plus inquiets qu'enthousiastes face à l'IA en 2026 (enquête du 22 au 28 juin 2026),
  contre 37 % en 2021 ; rapport du 9 décembre 2026 (enquête du 12 au 18 octobre 2026) : 62 % craignent que l'État ne régule pas
  assez (58 % en 2024), démocrates 73 %, républicains 52 %.
- DeepSeek, 27 janvier 2025 : Nvidia perd 589 milliards de dollars de capitalisation en un jour (Bloomberg), record de l'histoire
  boursière américaine.
- Décret du 11 décembre 2025 « Ensuring a National Policy Framework for Artificial Intelligence » (Maison-Blanche) : un groupe du
  ministère de la Justice chargé de contester les lois des États sur l'IA.
- TrendForce, 10 décembre 2026 (rapport trimestriel de Nvidia) : Nvidia a arrêté en novembre ses livraisons de H200 à la Chine et ne
  demande pas de licence pour leur successeur.
- WilmerHale, 17 novembre 2026 : le Congrès ne devrait pas voter de loi fédérale qui prime sur les lois des États sur l'IA.
- Article du site du 3 décembre 2026 : Jensen Huang reconnaît devant la commission bancaire du Sénat des passages de puces en
  contrebande.
De mémoire (non revérifié en ligne) : ChatGPT lancé le 30 novembre 2022 ; décret de Joe Biden du 30 octobre 2023 (tests de sécurité
communiqués à l'État), annulé par Donald Trump le 20 janvier 2025 ; loi du Colorado sur l'IA signée le 17 mai 2024 (discriminations
des systèmes automatisés), remplacée en 2026 par une loi plus étroite ; loi californienne SB 53 (transparence des grands modèles)
signée en septembre 2025 ; contrôle des exportations de puces vers la Chine du 7 octobre 2022 ; Stargate annoncé à la Maison-Blanche
le 21 janvier 2025 (OpenAI, Oracle, SoftBank, jusqu'à 500 milliards de dollars) ; grève des scénaristes du 2 mai au 27 septembre
2023, avec des règles sur l'IA ; plainte du New York Times contre OpenAI et Microsoft (décembre 2023) ; Deep Blue bat Kasparov le
11 mai 1997 à New York ; atelier de Dartmouth à l'été 1956 ; TED 2025 à Vancouver.
Photos (Wikimedia Commons) : Sam Altman sur la scène de TED, 11 avril 2025 (Steve Jurvetson, CC BY 2.0) ; 1515 Third Street, San
Francisco, alors siège d'OpenAI, 15 juin 2025 (Coolcaesar, CC BY 4.0) ; Capitole du Colorado, Denver, 1er octobre 2023 (Xiquinho
Silva, CC BY 2.0) ; siège de Nvidia, Santa Clara, 4 août 2018 (Coolcaesar, CC BY-SA 4.0) ; forum de l'emploi de l'université du
Michigan, Ann Arbor, 30 janvier 2018 (University of Michigan School for Environment and Sustainability, CC BY 2.0) ; piquet de grève
des scénaristes, 21 juin 2023 (ufcw770, CC BY 2.0).
"""
REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py ia "
              "(module outils/civi-express/cours/ia.py). Ne pas la regénérer avec fiche.py : cela effacerait le cours.")


FICHE = {
    'slug': 'l-intelligence-artificielle',
    'surligne': 'rgba(0,210,200,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Intelligence artificielle',
             'titre_fr': 'L’intelligence artificielle · Civilisation anglophone',
             'titre_en': 'Artificial intelligence · Civilisation anglophone',
             'description': ('Fiche express sur l’intelligence artificielle aux États-Unis : la course menée par les entreprises '
                             'privées, les lois des États, les puces et la Chine, l’emploi des jeunes, la grève des scénaristes. '
                             'En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 30%'},
    'idees': [
        {'img': 'openai', 'cadre': '40% 50%'},
        {'img': 'colorado', 'cadre': '50% 45%'},
        {'img': 'nvidia', 'cadre': '55% 50%'},
        {'img': 'emploi', 'cadre': '40% 50%'},
        {'img': 'greve', 'cadre': '50% 40%'},
    ],
    'images': {
        'heros': 'images/ia-heros.webp',
        'openai': 'images/ia-openai.webp',
        'colorado': 'images/ia-colorado.webp',
        'nvidia': 'images/ia-nvidia.webp',
        'emploi': 'images/ia-emploi.webp',
        'greve': 'images/ia-greve.webp',
        'article': '../../../../actualites/en/images/us-jensen-huang-senat-puces-nvidia-contrebande-2026.webp',
    },
    'mots': [
        ('the AI race', 'la course à l’IA'),
        ('a large language model', 'un grand modèle de langage'),
        ('a chatbot', 'un agent conversationnel'),
        ('a data center', 'un centre de données'),
        ('a semiconductor', 'un semi-conducteur, une puce'),
        ('export controls', 'le contrôle des exportations'),
        ('to automate', 'automatiser'),
        ('an entry-level job', 'un emploi de débutant'),
        ('copyright infringement', 'la violation du droit d’auteur'),
        ('a safeguard', 'un garde-fou'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/us-jensen-huang-senat-puces-nvidia-contrebande-2026.html',
        'img': 'article',
        'alt': 'Jensen Huang, patron de Nvidia, en costume bleu marine, parle devant un micro, sur fond de boiseries sombres',
        'meta': 'États-Unis · décembre 2026',
        'titre': 'États-Unis : Jensen Huang admet devant le Sénat que des puces Nvidia sont passées en contrebande',
    },
    'sources': [
        {'org': 'TrendForce', 'fond': '#e6f2ec', 'coul': '#1f6b4a',
         'liens': [('https://www.trendforce.com/news/2026/12/10/news-nvidias-delayed-10-q-h200-china-shipments-halted-successor-licenses-not-being-pursued-key-takeaways/',
                    'TrendForce: Nvidia halts H200 shipments to China')]},
        {'org': 'Pew Research Center', 'fond': '#e8eef8', 'coul': '#1f4e96',
         'liens': [('https://www.pewresearch.org/internet/2026/12/09/americans-views-of-ai-turned-more-negative-in-2026/',
                    'Pew: Americans’ views of AI turned more negative in 2026')]},
        {'org': 'WilmerHale', 'fond': '#fbeee4', 'coul': '#a3520f',
         'liens': [('https://www.wilmerhale.com/en/insights/client-alerts/20261117-the-2026-midterms-and-ai',
                    'WilmerHale: the 2026 midterms and AI')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 42 · à lire en 5 minutes',
        'maj': '11 décembre 2026',
        'titre_h1': 'L’intelligence<br>artificielle',
        'h1_taille': 68,
        'intro': ('En quelques années, l’<strong>intelligence artificielle</strong> est devenue la grande affaire de l’économie '
                  'américaine : ses entreprises conçoivent les modèles les plus puissants et couvrent le pays de centres de '
                  'calcul. Mais cette technologie bouscule le <strong>travail</strong>, la création et la sécurité nationale. '
                  'Faut-il la laisser filer pour gagner la course contre la Chine, ou l’<strong>encadrer</strong> pour protéger '
                  'les Américains ?'),
        'citation': ('« L’avenir de l’IA ne se gagnera pas en se tordant les mains d’inquiétude pour la sécurité. Il se gagnera en '
                     '<span style="white-space:nowrap">construisant. »</span>'),
        'citation_src': 'J. D. Vance, vice-président, sommet pour l’action sur l’IA, Paris, 11 février 2025 (traduit)',
        'heros_alt': 'Sam Altman, en pull gris et jean, assis dans un fauteuil sur une scène éclairée en bleu',
        'heros_legende': ('Vancouver (Canada), 11 avril 2025 : Sam Altman, patron d’OpenAI, l’entreprise de ChatGPT, sur la scène '
                          'de la conférence TED.'),
        'heros_credit': 'Photo : Steve Jurvetson, CC BY 2.0, via Wikimedia Commons',
        'idees': [
            {'annee': '2022', 'repere': '30 nov. · Le lancement de ChatGPT',
             'titre': 'Ce sont des entreprises privées qui mènent la course à l’IA.',
             'texte': ('L’IA d’aujourd’hui n’est pas née dans un laboratoire d’État, mais dans des <strong>start-up</strong> comme '
                       'OpenAI, financées par les géants du numérique et le <strong>capital-risque</strong>. Le succès de ChatGPT '
                       'lance une course aux <strong>centres de calcul</strong> géants. Près de neuf modèles marquants sur dix '
                       'viennent désormais de l’industrie.'),
             'legende': ('San Francisco, 15 juin 2025 : l’immeuble du 1515 Third Street, dans le quartier de Mission Bay, alors '
                         'siège d’OpenAI.'),
             'credit': 'Photo : Coolcaesar, CC BY 4.0, via Wikimedia Commons'},
            {'annee': '2024', 'repere': '17 mai · La loi du Colorado',
             'titre': 'Faute de loi fédérale, ce sont les États qui encadrent l’IA.',
             'texte': ('Le Congrès n’a voté aucune grande <strong>loi</strong> sur l’IA, et Donald Trump a annulé dès janvier 2025 '
                       'le décret de Joe Biden qui imposait des tests de sécurité. Les <strong>États</strong> prennent le relais : '
                       'le Colorado contre les discriminations des algorithmes, la Californie pour la '
                       '<strong>transparence</strong> des grands modèles.'),
             'legende': 'Denver, 1er octobre 2023 : le Capitole du Colorado, où siège le parlement de l’État.',
             'credit': 'Photo : Xiquinho Silva, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '27 janv. · Le choc DeepSeek',
             'titre': 'Face à la Chine, la course à l’IA se joue sur les puces.',
             'texte': ('Washington interdit de vendre à la Chine les <strong>puces</strong> les plus avancées, celles de Nvidia, '
                       'pour garder son avance. Mais le chinois DeepSeek présente un modèle presque aussi bon, conçu à bas coût : '
                       'Nvidia perd <strong>589 milliards</strong> de dollars en Bourse en un jour. La '
                       '<strong>contrebande</strong> de puces montre aussi les limites de ces barrières.'),
             'legende': ('Santa Clara (Californie), 4 août 2018 : le siège de Nvidia, l’entreprise qui conçoit les puces les plus '
                         'utilisées pour l’IA.'),
             'credit': 'Photo : Coolcaesar, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2026', 'repere': 'Moins d’embauches de débutants',
             'titre': 'L’IA frappe d’abord les jeunes qui entrent sur le marché du travail.',
             'texte': ('Il n’y a pas de <strong>chômage de masse</strong> dû à l’IA. Mais les entreprises embauchent moins de '
                       '<strong>débutants</strong> dans les métiers que l’IA sait faire, comme la programmation ou le service '
                       'client. L’IA prend les premières tâches d’une carrière, celles où l’on <strong>apprenait</strong> le '
                       'métier.'),
             'legende': ('Ann Arbor (Michigan), 30 janvier 2018 : des étudiants rencontrent des recruteurs lors d’un forum de '
                         'l’emploi de l’université du Michigan.'),
             'credit': 'Photo : University of Michigan SEAS, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2023', 'repere': 'Mai · Les scénaristes en grève',
             'titre': 'Créateurs et salariés se battent pour ne pas être remplacés.',
             'texte': ('Les <strong>scénaristes</strong> d’Hollywood font grève près de cinq mois et obtiennent que l’IA ne puisse '
                       'pas écrire un scénario à leur place. Le New York Times poursuit OpenAI pour avoir entraîné ses modèles sur '
                       'ses articles sans payer : le <strong>droit d’auteur</strong> devient l’un des grands '
                       '<strong>procès</strong> de l’IA.'),
             'legende': ('Californie, 21 juin 2023 : un piquet de grève des scénaristes, soutenus par le syndicat des acteurs '
                         '(SAG-AFTRA).'),
             'credit': 'Photo : ufcw770, CC BY 2.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Investissement privé dans l’IA en 2024 (en milliards de dollars)', 'grand': '109 Md$',
             'barres': [('États-Unis', '109,1', 109.1, 'r'), ('Chine', '9,3', 9.3, 'e'), ('Royaume-Uni', '4,5', 4.5, 'e')],
             'texte': ('Les États-Unis investissent <strong>douze fois plus</strong> que la Chine : l’argent privé fait leur '
                       '<strong>avance</strong>.')},
            {'etiquette': 'Modèles d’IA marquants sortis en 2024', 'grand': '40',
             'barres': [('États-Unis', '40', 40, 'r'), ('Chine', '15', 15, 'e'), ('Europe', '3', 3, 'e')],
             'texte': ('L’Amérique produit <strong>la majorité</strong> des modèles qui comptent, mais la Chine <strong>réduit '
                       'l’écart</strong> de performance.')},
            {'etiquette': 'Américains plus inquiets qu’enthousiastes face à l’IA (en %)', 'grand': '52 %',
             'barres': [('2021', '37', 37, 'e'), ('2026', '52', 52, 'r')],
             'texte': ('L’<strong>inquiétude</strong> progresse, surtout chez les <strong>jeunes</strong>, qui craignent pour leur '
                       'emploi.')},
            {'etiquette': 'Emploi des 22-25 ans, de fin 2022 à mi-2026 (évolution en %)', 'grand': '−11 %',
             'barres': [('Très exposés à l’IA', '−11', 11, 'r'), ('Peu exposés', '+10', 10, 'e')],
             'texte': ('Dans les métiers que l’IA sait faire, l’emploi des <strong>jeunes</strong> recule, alors qu’il '
                       '<strong>progresse</strong> ailleurs.')},
        ],
        'dates_s': 'la plus récente en premier : les percées techniques, et les décisions de l’État',
        'sens': {'v': '▲ Une percée technique', 'r': '▼ L’État s’en mêle'},
        'dates': [
            {'date': '11 déc. 2025', 'sens': 'r', 'titre': 'Un décret contre les lois des États',
             'texte': ('Donald Trump charge le ministère de la Justice de <strong>contester</strong> les lois des États qui '
                       'encadrent l’IA.')},
            {'date': '21 janv. 2025', 'sens': 'r', 'titre': 'Stargate, 500 milliards annoncés',
             'texte': ('À la Maison-Blanche, OpenAI, Oracle et SoftBank promettent jusqu’à 500 milliards de dollars de '
                       '<strong>centres de données</strong>.')},
            {'date': '7 oct. 2022', 'sens': 'r', 'titre': 'Les puces avancées réservées',
             'texte': ('Washington restreint la vente à la Chine des puces les plus puissantes et des <strong>machines</strong> '
                       'pour les fabriquer.')},
            {'date': '11 mai 1997', 'sens': 'v', 'titre': 'Deep Blue bat Kasparov',
             'texte': ('À New York, l’ordinateur d’IBM bat le <strong>champion du monde</strong> d’échecs, une première.')},
            {'date': 'Été 1956', 'sens': 'v', 'titre': 'Naissance d’une discipline',
             'texte': ('À l’université de Dartmouth, un atelier de chercheurs lance un champ baptisé « <strong>intelligence '
                       'artificielle</strong> ».')},
        ],
        'article_resume': ('Le 3 décembre 2026, le patron de <strong>Nvidia</strong> reconnaît devant le Sénat que des ordinateurs '
                           'contenant ses puces sont passés en <strong>contrebande</strong>, alors qu’il le niait en 2025.'),
        'sources': [
            {'date': '10 déc. 2026',
             'texte': ('Nvidia a <strong>arrêté</strong> de livrer ses puces H200 à la Chine et ne demande pas de licence pour '
                       'leur <strong>successeur</strong>.')},
            {'date': '9 déc. 2026',
             'texte': ('<strong>62 %</strong> des Américains craignent que l’État ne régule <strong>pas assez</strong> '
                       'l’IA.')},
            {'date': '17 nov. 2026',
             'texte': ('Le Congrès ne devrait pas voter de loi fédérale qui prime sur les <strong>lois des États</strong> sur '
                       'l’IA.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 42 · 5-minute read',
        'maj': '11 December 2026',
        'titre_h1': 'Artificial<br>intelligence',
        'h1_taille': 68,
        'intro': ('In just a few years, <strong>artificial intelligence</strong> has become the big story of the American '
                  'economy: its companies design the most powerful models and are covering the country with data centers. '
                  'But the technology is shaking up <strong>work</strong>, creative jobs and national security. Should it be '
                  'left to run free to win the race against China, or <strong>regulated</strong> to protect Americans?'),
        'citation': ('“The AI future is not going to be won by hand-wringing about safety. It will be won by '
                     '<span style="white-space:nowrap">building.”</span>'),
        'citation_src': 'J. D. Vance, Vice President, AI Action Summit, Paris, 11 February 2025',
        'heros_alt': 'Sam Altman, in a grey sweater and jeans, sitting in an armchair on a stage lit in blue',
        'heros_legende': ('Vancouver, Canada, 11 April 2025: Sam Altman, head of OpenAI, the company behind ChatGPT, on stage at '
                          'the TED conference.'),
        'heros_credit': 'Photo: Steve Jurvetson, CC BY 2.0, via Wikimedia Commons',
        'idees': [
            {'annee': '2022', 'repere': '30 Nov · ChatGPT is launched',
             'titre': 'Private companies are leading the AI race.',
             'texte': ('Today’s AI was not born in a government lab, but in <strong>start-ups</strong> such as OpenAI, funded by '
                       'tech giants and <strong>venture capital</strong>. The success of ChatGPT starts a race for giant '
                       '<strong>computing centers</strong>. Nearly nine notable models in ten now come from industry.'),
             'legende': ('San Francisco, 15 June 2025: the building at 1515 Third Street, in the Mission Bay district, then '
                         'OpenAI’s headquarters.'),
             'credit': 'Photo: Coolcaesar, CC BY 4.0, via Wikimedia Commons'},
            {'annee': '2024', 'repere': '17 May · The Colorado law',
             'titre': 'With no federal law, the states are regulating AI.',
             'texte': ('Congress has passed no major AI <strong>law</strong>, and in January 2025 Donald Trump revoked Joe '
                       'Biden’s executive order requiring safety tests. The <strong>states</strong> are stepping in: Colorado '
                       'against discrimination by algorithms, California for the <strong>transparency</strong> of large '
                       'models.'),
             'legende': 'Denver, 1 October 2023: the Colorado State Capitol, home of the state legislature.',
             'credit': 'Photo: Xiquinho Silva, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '27 Jan · The DeepSeek shock',
             'titre': 'Against China, the AI race is fought over chips.',
             'texte': ('Washington bans the sale of the most advanced <strong>chips</strong>, Nvidia’s, to China to keep its '
                       'lead. But China’s DeepSeek unveils a model almost as good, built at low cost: Nvidia loses '
                       '<strong>$589 billion</strong> in market value in one day. Chip <strong>smuggling</strong> also shows '
                       'the limits of these barriers.'),
             'legende': ('Santa Clara, California, 4 August 2018: the headquarters of Nvidia, the company that designs the chips '
                         'most used for AI.'),
             'credit': 'Photo: Coolcaesar, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2026', 'repere': 'Fewer entry-level hires',
             'titre': 'AI hits young people entering the job market first.',
             'texte': ('There is no <strong>mass unemployment</strong> caused by AI. But companies are hiring fewer '
                       '<strong>beginners</strong> in jobs that AI can do, such as coding or customer service. AI takes over '
                       'the first tasks of a career, the ones where people used to <strong>learn</strong> the trade.'),
             'legende': ('Ann Arbor, Michigan, 30 January 2018: students meet recruiters at a University of Michigan career '
                         'fair.'),
             'credit': 'Photo: University of Michigan SEAS, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2023', 'repere': 'May · Screenwriters go on strike',
             'titre': 'Creators and workers are fighting not to be replaced.',
             'texte': ('Hollywood <strong>screenwriters</strong> strike for nearly five months and win a guarantee that AI cannot '
                       'write a script in their place. The New York Times sues OpenAI for training its models on its articles '
                       'without paying: <strong>copyright</strong> becomes one of the great <strong>legal battles</strong> of '
                       'AI.'),
             'legende': ('California, 21 June 2023: a screenwriters’ picket line, backed by the actors’ union (SAG-AFTRA).'),
             'credit': 'Photo: ufcw770, CC BY 2.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Private investment in AI in 2024 ($ billion)', 'grand': '$109bn',
             'barres': [('United States', '109.1', 109.1, 'r'), ('China', '9.3', 9.3, 'e'), ('United Kingdom', '4.5', 4.5, 'e')],
             'texte': ('The United States invests <strong>twelve times more</strong> than China: private money drives its '
                       '<strong>lead</strong>.')},
            {'etiquette': 'Notable AI models released in 2024', 'grand': '40',
             'barres': [('United States', '40', 40, 'r'), ('China', '15', 15, 'e'), ('Europe', '3', 3, 'e')],
             'texte': ('America produces <strong>most</strong> of the models that matter, but China is <strong>closing the '
                       'gap</strong> in performance.')},
            {'etiquette': 'Americans more concerned than excited about AI (%)', 'grand': '52%',
             'barres': [('2021', '37', 37, 'e'), ('2026', '52', 52, 'r')],
             'texte': ('<strong>Concern</strong> is rising, especially among the <strong>young</strong>, who fear for their '
                       'jobs.')},
            {'etiquette': 'Employment of 22 to 25-year-olds, late 2022 to mid-2026 (% change)', 'grand': '−11%',
             'barres': [('Highly exposed to AI', '−11', 11, 'r'), ('Less exposed', '+10', 10, 'e')],
             'texte': ('In jobs that AI can do, employment of the <strong>young</strong> is falling, while it is '
                       '<strong>growing</strong> elsewhere.')},
        ],
        'dates_s': 'most recent first: technical breakthroughs, and government decisions',
        'sens': {'v': '▲ A technical breakthrough', 'r': '▼ The government steps in'},
        'dates': [
            {'date': '11 Dec 2025', 'sens': 'r', 'titre': 'An order against state laws',
             'texte': ('Donald Trump tells the Justice Department to <strong>challenge</strong> state laws that regulate '
                       'AI.')},
            {'date': '21 Jan 2025', 'sens': 'r', 'titre': 'Stargate: $500 billion announced',
             'texte': ('At the White House, OpenAI, Oracle and SoftBank pledge up to $500 billion in <strong>data '
                       'centers</strong>.')},
            {'date': '7 Oct 2022', 'sens': 'r', 'titre': 'Advanced chips held back',
             'texte': ('Washington restricts sales to China of the most powerful chips and the <strong>machines</strong> that '
                       'make them.')},
            {'date': '11 May 1997', 'sens': 'v', 'titre': 'Deep Blue beats Kasparov',
             'texte': ('In New York, IBM’s computer beats the world chess <strong>champion</strong>, a first.')},
            {'date': 'Summer 1956', 'sens': 'v', 'titre': 'A field is born',
             'texte': ('At Dartmouth College, a workshop of researchers launches a field called “<strong>artificial '
                       'intelligence</strong>”.')},
        ],
        'article_resume': ('On 3 December 2026, the head of <strong>Nvidia</strong> admits before the Senate that computers '
                           'containing his chips have been <strong>smuggled</strong>, after denying it in 2025.'),
        'sources': [
            {'date': '10 Dec 2026',
             'texte': ('Nvidia has <strong>halted</strong> H200 shipments to China and is not seeking licenses for their '
                       '<strong>successor</strong>.')},
            {'date': '9 Dec 2026',
             'texte': ('<strong>62%</strong> of Americans fear the government will <strong>not go far enough</strong> in '
                       'regulating AI.')},
            {'date': '17 Nov 2026',
             'texte': ('Congress is unlikely to pass a federal law overriding <strong>state laws</strong> on AI.')},
        ],
    },
}
