"""Fiche express Royaume-Uni n° 26 : Le NHS (décembre 2026).

Faite le 11 décembre 2026 (Premium : seule la fiche 01 de chaque pays est gratuite). Périmètre : le service national de
santé lui-même, de sa naissance (5 juillet 1948) à sa crise : la gratuité écornée dès 1951-1952, le marché intérieur de
1990 et le PFI, le NHS devenu symbole national pendant le Covid, les listes d'attente record et les grèves des internes
depuis 2023. Ne reprend pas le rapport Beveridge ni l'État-providence de 1948 en général (fiche 24), ni la pauvreté
(23), ni le système de santé américain (fiche 27 des États-Unis : assurance liée à l'emploi, Obamacare). Carte d'article :
l'épidémie de méningite B du Kent (avril 2026), seul article du site sur le NHS.

Faits vérifiés le 11 décembre 2026 (recherche web, sources lues) :
- 5 juillet 1948 : ouverture du NHS ; Aneurin Bevan à Park Hospital, Davyhulme (Trafford), premier hôpital du NHS.
- Avril 1951 : le budget de Gaitskell fait payer les dentiers et les lunettes ; Bevan démissionne (avec Harold Wilson et
  John Freeman). 1er juin 1952 : forfait d'un shilling par ordonnance (National Health Service Act 1952).
- Forfait sur les ordonnances en Angleterre : 9,90 £ par médicament, gelé en 2025-2026 et 2026-2027 (GOV.UK, Community
  Pharmacy England) ; gratuit en Écosse, au pays de Galles et en Irlande du Nord.
- NHS and Community Care Act 1990 : sanction royale le 29 juin 1990 ; séparation acheteurs / prestataires, NHS trusts.
- Queen Elizabeth Hospital Birmingham et PFI : non utilisé dans la fiche ; le PFI décrit d'après les sources générales.
- Budget de Gordon Brown, 17 avril 2002 : +1 point de cotisations d'assurance nationale pour le NHS à partir d'avril 2003.
- Health and Social Care Act 2012 : sanction royale le 27 mars 2012 (GOV.UK, Parlement).
- Clap for Our Carers : premier hommage le jeudi 26 mars 2020 à 20 h, chaque semaine jusqu'au 28 mai 2020.
- British Social Attitudes (Nuffield Trust et King's Fund, mars 2026) : satisfaction de 70 % en 2010 (record), 21 % en
  2024 (plus bas), 26 % en 2025 ; principes fondateurs : gratuit au moment des soins 89 %, financé par l'impôt 81 %,
  ouvert à tous 74 % ; plus d'impôts pour plus de dépenses 45 %, garder le même niveau 43 %.
- BMA (analyse mise à jour le 10 décembre 2026) : en octobre 2026, 7,4 millions de soins en attente (6,26 millions de
  patients), 2,53 millions depuis plus de 18 semaines, environ 120 000 depuis plus d'un an ; attente médiane 12,1 semaines
  contre 7,6 en octobre 2019 ; 4,57 millions en février 2020, record de 7,77 millions en septembre 2023 ; objectif de
  92 % en 18 semaines d'ici mars 2029.
- Urgences en novembre 2026 : 73 % des patients pris en charge en moins de 4 heures.
- Grèves des internes (« resident doctors ») : la première vague en mars 2023, d'autres en 2025 et 2026.
- 10 Year Health Plan : 3 juillet 2025 (trois virages : de l'hôpital vers les soins de proximité, de l'analogique au
  numérique, du soin à la prévention).
- NAO, 11 décembre 2026 : la plateforme fédérée de données confiée à Palantir devrait coûter 570 M£ d'ici mars 2029, contre
  163 M£ prévus au départ.
De mémoire ou mal sourcé (à signaler) : la citation de Nigel Lawson est très souvent citée, mais le livre (The View from
No. 11, 1992) et le mot exact n'ont pas été vus dans le texte ; la sanction royale de la loi de 1946 (6 novembre 1946) ;
la norme des 95 % aux urgences en 4 heures ; la durée des contrats PFI (« des décennies ») ; le slogan « Protect the NHS ».
Photos : voir les légendes et la réponse de mise en ligne.
"""

FICHE = {
    'slug': 'le-nhs',
    'surligne': 'rgba(0,114,206,.20)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/royaume-uni', 'pays': 'Royaume-Uni',
             'fil': 'Le NHS',
             'titre_fr': 'Le NHS · Civilisation anglophone',
             'titre_en': 'The NHS · Civilisation anglophone',
             'description': ('Fiche express sur le NHS, le service national de santé britannique : la gratuité promise '
                             'en 1948, les premiers forfaits, le marché intérieur de 1990, le symbole national du '
                             'Covid, les listes d’attente record et les grèves. En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 6%'},
    'idees': [
        {'img': 'bevan', 'cadre': '50% 40%'},
        {'img': 'dentiste', 'cadre': '50% 40%'},
        {'img': 'pfi', 'cadre': '50% 45%'},
        {'img': 'applaudir', 'cadre': '60% 50%'},
        {'img': 'greve', 'cadre': '50% 60%'},
    ],
    'images': {
        'heros': 'images/nhs-affiche-1948.webp',
        'bevan': 'images/sante-bevan-park-hospital-1948.webp',
        'dentiste': 'images/nhs-dentiste-rue-2009.webp',
        'pfi': 'images/nhs-bureau-pfi-manchester-2016.webp',
        'applaudir': 'images/nhs-applaudissements-2020.webp',
        'greve': 'images/nhs-greve-internes-norwich-2016.webp',
        'article': '../../../../actualites/en/images/kent-meningitis.webp',
    },
    'mots': [
        ('free at the point of use', 'gratuit au moment des soins'),
        ('a GP (general practitioner)', 'un médecin généraliste'),
        ('A&E (accident and emergency)', 'les urgences'),
        ('a waiting list', 'une liste d’attente'),
        ('a prescription charge', 'le forfait sur les ordonnances'),
        ('the internal market', 'le marché intérieur (du NHS)'),
        ('a resident doctor', 'un interne, un médecin en formation'),
        ('the postcode lottery', 'l’inégalité des soins selon le lieu'),
        ('to go private', 'se faire soigner dans le privé'),
        ('to be at breaking point', 'être au bord de la rupture'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/kent-meningitis.html',
        'img': 'article',
        'alt': ('Le soir, des jeunes font la queue devant la boîte de nuit Club Canterbury pendant que deux '
                'ambulanciers poussent un patient vers une ambulance'),
        'meta': 'Royaume-Uni · avril 2026',
        'titre': 'L\'épidémie de méningite B au Kent : quand la santé publique est mise à l\'épreuve',
    },
    'sources': [
        {'org': 'National Audit Office', 'fond': '#eef0f7', 'coul': '#3b3f8f',
         'liens': [('https://www.nao.org.uk/press-releases/nhs-makes-progress-on-integrating-digital-patient-records-but-barriers-remain/',
                    'NAO: NHS progress on digital patient records')]},
        {'org': 'British Medical Association', 'fond': '#e6f3ef', 'coul': '#16674f',
         'liens': [('https://www.bma.org.uk/advice-and-support/nhs-delivery-and-workforce/pressures/nhs-backlog-data-analysis',
                    'BMA: NHS backlog data analysis')]},
        {'org': 'Nuffield Trust', 'fond': '#fbeee4', 'coul': '#a14a12',
         'liens': [('https://www.nuffieldtrust.org.uk/research/public-satisfaction-with-the-nhs-and-social-care-in-2025-results-from-the-british-social-attitudes-survey',
                    'Nuffield Trust: satisfaction with the NHS in 2025')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'Royaume-Uni · Fiche 26 · à lire en 5 minutes',
        'maj': '11 décembre 2026',
        'titre_h1': 'Le<br>NHS',
        'intro': ('Créé en 1948, le National Health Service soigne <strong>gratuitement</strong> tous les habitants du '
                  'Royaume-Uni, grâce à l’impôt. Les Britanniques y tiennent plus qu’à toute autre institution, mais '
                  'il est à bout de souffle : <strong>listes d’attente</strong> géantes, urgences saturées, soignants '
                  'en grève. Faut-il lui donner plus d’argent, ou changer son modèle ? Le débat traverse tous les '
                  'partis.'),
        'citation': ('« Le NHS est ce que les Anglais ont de plus proche d’une religion, et ceux qui y travaillent se '
                     'voient comme son <span style="white-space:nowrap">clergé. »</span>'),
        'citation_src': 'Nigel Lawson, ancien chancelier de l’Échiquier, mémoires « The View from No. 11 », 1992 (traduit)',
        'heros_alt': ('Une annonce de presse de 1948 titrée « Your new National Health Service » : un schéma relie '
                      '« Your family doctor » à l’hôpital, au dentiste, à la maternité, aux médicaments et aux soins '
                      'des yeux'),
        'heros_legende': ('Écosse, mai 1948 : une annonce parue dans la presse présente le nouveau service de santé, '
                          'qui ouvre le 5 juillet, et invite chacun à choisir son médecin.'),
        'heros_credit': 'Document : Department of Health for Scotland (Archives nationales, INF 2/66), domaine public',
        'idees': [
            {'annee': '1948', 'repere': '5 juillet · Le NHS ouvre ses portes',
             'titre': 'Le NHS promet des soins gratuits pour tous, payés par l’impôt et non par le malade.',
             'texte': ('Le ministre <strong>Aneurin Bevan</strong> crée un service unique : médecins, hôpitaux, '
                       'dentistes et lunettes deviennent gratuits pour toute la population. L’argent vient de '
                       '<strong>l’impôt</strong>, pas d’une assurance : on se soigne selon ses besoins, et non selon '
                       'ses moyens.'),
             'legende': 'Davyhulme (près de Manchester), 5 juillet 1948 : Aneurin Bevan, ministre de la Santé, au chevet d’une patiente de Park Hospital, le premier hôpital du NHS.', 'credit': 'Photo : University of Liverpool Faculty of Health & Life Sciences, CC BY-SA 2.0'},
            {'annee': '1952', 'repere': '1er juin · Le premier forfait sur les ordonnances',
             'titre': 'La gratuité totale ne dure pas : très vite, les patients paient une partie des soins.',
             'texte': ('Le NHS coûte plus que prévu. En 1951, le gouvernement fait payer les dentiers et les '
                       'lunettes, et Bevan <strong>démissionne</strong> ; en 1952 vient un forfait d’un shilling par '
                       'ordonnance. Aujourd’hui, l’Angleterre fait payer <strong>9,90 £</strong> par médicament, '
                       'l’Écosse et le pays de Galles rien.'),
             'legende': 'Highwoods, 31 janvier 2009 : une tente de « dentiste de rue » du NHS installée devant un supermarché.', 'credit': 'Photo : Paul Farmer, CC BY-SA 2.0'},
            {'annee': '1990', 'repere': '29 juin · Le « marché intérieur »',
             'titre': 'Le NHS imite le marché : on sépare ceux qui achètent les soins de ceux qui les vendent.',
             'texte': ('La loi de 1990 transforme les hôpitaux en <strong>trusts</strong> qui vendent leurs soins à '
                       'des acheteurs publics, pour les pousser à l’efficacité. Le New Labour garde l’idée et fait '
                       'bâtir des hôpitaux par le <strong>privé</strong>, que l’État loue ensuite pendant des '
                       'décennies : c’est le PFI.'),
             'legende': 'Manchester, novembre 2016 : la plaque des bureaux du PFI d’un groupe d’hôpitaux publics, avec les logos des entreprises privées associées.', 'credit': 'Photo : Rathfelder, CC BY-SA 4.0'},
            {'annee': '2020', 'repere': '26 mars · Les applaudissements du jeudi',
             'titre': 'Pendant le Covid, le NHS devient ce que le pays a de plus sacré.',
             'texte': ('Chaque jeudi à 20 h, des millions de Britanniques applaudissent les soignants à leur '
                       'fenêtre. Le gouvernement demande de rester chez soi pour « <strong>protéger le NHS</strong> » '
                       'autant que les malades : le service est devenu un symbole de l’<strong>identité '
                       'nationale</strong>.'),
             'legende': 'Près de Swansea (pays de Galles), 21 mai 2020 : une habitante applaudit le NHS pendant l’hommage du jeudi soir.', 'credit': 'Photo : Clint Budd, CC BY 2.0'},
            {'annee': '2023', 'repere': '13 mars · Les internes en grève',
             'titre': 'Le NHS craque : des attentes record et des soignants en grève.',
             'texte': ('Les retards du Covid s’ajoutent au manque de personnel : les listes d’attente battent un '
                       '<strong>record</strong> en 2023. Les internes, dont le salaire a fondu avec l’inflation, '
                       'lancent une série de <strong>grèves</strong> qui se prolonge jusqu’en 2026.'),
             'legende': 'Norwich, 2016 : des internes manifestent contre leur nouveau contrat ; sept ans plus tard, leurs successeurs font grève pour leur salaire.', 'credit': 'Photo : Roger Blackwell, CC BY-SA 2.0'},
        ],
        'chiffres': [
            {'etiquette': 'Soins en attente en Angleterre (oct. 2026)', 'grand': '7,4 M',
             'barres': [('Févr. 2020', '4,57 M', 4.57, 'e'), ('Sept. 2023', '7,77 M', 7.77, 'e'),
                        ('Oct. 2026', '7,4 M', 7.4, 'r')],
             'texte': ('Le retard du Covid n’est pas résorbé : <strong>120 000</strong> attendent depuis plus d’un an.')},
            {'etiquette': 'Urgences : pris en charge en moins de 4 h', 'grand': '73 %',
             'barres': [('Norme officielle', '95 %', 95, 'e'), ('Nov. 2026', '73 %', 73, 'r')],
             'texte': ('Plus d’un patient sur quatre attend <strong>plus de quatre heures</strong> aux urgences.')},
            {'etiquette': 'Britanniques satisfaits du NHS', 'grand': '26 %',
             'barres': [('2010', '70 %', 70, 'e'), ('2024', '21 %', 21, 'e'), ('2025', '26 %', 26, 'r')],
             'texte': ('Après un <strong>plus bas historique</strong> en 2024, la satisfaction remonte à peine.')},
            {'etiquette': 'Attachés au principe de la gratuité', 'grand': '89 %',
             'barres': [('Gratuit pour le patient', '89 %', 89, 'r'), ('Payé par l’impôt', '81 %', 81, 'e'),
                        ('Ouvert à tous', '74 %', 74, 'e')],
             'texte': ('Mécontents du service, les Britanniques restent fidèles aux <strong>principes de 1948</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : quand l’État renforce le NHS public, quand il l’ouvre à la concurrence',
        'sens': {'v': '▲ Le NHS public est renforcé', 'r': '▼ Le NHS s’ouvre à la concurrence'},
        'dates': [
            {'date': '3 juil. 2025', 'sens': 'v', 'titre': 'Le plan à dix ans',
             'texte': ('Il veut soigner <strong>près de chez soi</strong> plutôt qu’à l’hôpital, et prévenir plutôt que guérir.')},
            {'date': '27 juil. 2012', 'sens': 'v', 'titre': 'Le NHS aux Jeux olympiques',
             'texte': ('La cérémonie d’ouverture de Londres <strong>célèbre le NHS</strong> devant le monde entier.')},
            {'date': '27 mars 2012', 'sens': 'r', 'titre': 'La loi Lansley',
             'texte': ('Elle ouvre davantage les soins du NHS à des <strong>prestataires privés</strong>.')},
            {'date': '17 avr. 2002', 'sens': 'v', 'titre': 'Un impôt pour le NHS',
             'texte': ('Gordon Brown augmente les cotisations d’<strong>un point</strong> pour financer la santé.')},
            {'date': '6 nov. 1946', 'sens': 'v', 'titre': 'La loi fondatrice',
             'texte': ('Le Parlement vote le <strong>National Health Service Act</strong>, malgré l’opposition des médecins.')},
        ],
        'article_resume': ('Au printemps 2026, une épidémie de <strong>méningite B</strong> partie d’une boîte de nuit '
                           'de Canterbury met à l’épreuve le NHS, accusé d’avoir donné l’alerte avec deux jours de retard.'),
        'sources': [
            {'date': '11 déc. 2026',
             'texte': ('La plateforme de données du NHS confiée à <strong>Palantir</strong> devrait coûter 570 M£ d’ici '
                       '2029, contre 163 M£ prévus.')},
            {'date': '10 déc. 2026',
             'texte': ('<strong>2,53 millions</strong> de soins attendent depuis plus de 18 semaines ; l’attente '
                       'médiane est de 12,1 semaines.')},
            {'date': 'Mars 2026',
             'texte': ('<strong>45 %</strong> des Britanniques veulent payer plus d’impôts pour le NHS, 43 % garder '
                       'le même niveau.')},
        ],
    },
    'en': {
        'ligne': 'United Kingdom · Fiche 26 · 5-minute read',
        'maj': '11 December 2026',
        'titre_h1': 'The<br>NHS',
        'intro': ('Founded in 1948, the National Health Service treats everyone in the UK <strong>free of '
                  'charge</strong>, paid for by taxation. Britons value it above any other institution, yet it is '
                  'running out of breath: huge <strong>waiting lists</strong>, overcrowded A&E departments, staff on '
                  'strike. Should it get more money, or should its model change? The debate cuts across every '
                  'party.'),
        'citation': ('“The National Health Service is the closest thing the English people have to a religion, with '
                     'those who practise in it regarding themselves as a <span style="white-space:nowrap">priesthood.”</span>'),
        'citation_src': 'Nigel Lawson, former Chancellor of the Exchequer, memoirs “The View from No. 11”, 1992',
        'heros_alt': ('A 1948 press advertisement headed “Your new National Health Service”: a diagram links “Your '
                      'family doctor” to hospitals, dentists, maternity, medicines and eye services'),
        'heros_legende': ('Scotland, May 1948: a newspaper advertisement introduces the new health service, which '
                          'opens on 5 July, and asks everyone to choose their doctor.'),
        'heros_credit': 'Document: Department of Health for Scotland (National Archives, INF 2/66), public domain',
        'idees': [
            {'annee': '1948', 'repere': '5 July · The NHS opens its doors',
             'titre': 'The NHS promised free care for all, paid for by taxpayers rather than by the sick.',
             'texte': ('Health minister <strong>Aneurin Bevan</strong> created a single service: doctors, hospitals, '
                       'dentists and glasses became free for the whole population. The money came from '
                       '<strong>taxation</strong>, not insurance: people were treated according to their needs, not '
                       'their means.'),
             'legende': 'Davyhulme (near Manchester), 5 July 1948: health minister Aneurin Bevan at the bedside of a patient at Park Hospital, the first NHS hospital.', 'credit': 'Photo: University of Liverpool Faculty of Health & Life Sciences, CC BY-SA 2.0'},
            {'annee': '1952', 'repere': '1 June · The first prescription charge',
             'titre': 'Completely free care did not last: patients soon paid for part of their treatment.',
             'texte': ('The NHS cost more than expected. In 1951, the government charged for dentures and glasses, '
                       'and Bevan <strong>resigned</strong>; in 1952 came a one-shilling charge per prescription. '
                       'Today, England charges <strong>£9.90</strong> per item, while Scotland and Wales charge '
                       'nothing.'),
             'legende': 'Highwoods, 31 January 2009: an NHS “street dentist” tent set up outside a supermarket.', 'credit': 'Photo: Paul Farmer, CC BY-SA 2.0'},
            {'annee': '1990', 'repere': '29 June · The “internal market”',
             'titre': 'The NHS imitated the market: those who buy care were separated from those who provide it.',
             'texte': ('The 1990 Act turned hospitals into <strong>trusts</strong> that sold their services to public '
                       'purchasers, to make them more efficient. New Labour kept the idea and had hospitals built by '
                       'the <strong>private sector</strong>, which the state then leased for decades: the PFI.'),
             'legende': 'Manchester, November 2016: the sign of the PFI offices of a group of public hospitals, with the logos of the private firms involved.', 'credit': 'Photo: Rathfelder, CC BY-SA 4.0'},
            {'annee': '2020', 'repere': '26 March · Thursday night applause',
             'titre': 'During Covid, the NHS became the most sacred thing the country has.',
             'texte': ('Every Thursday at 8 pm, millions of Britons clapped for health workers at their windows. The '
                       'government asked people to stay at home to “<strong>protect the NHS</strong>” as much as the '
                       'sick: the service had become a symbol of <strong>national identity</strong>.'),
             'legende': 'Near Swansea (Wales), 21 May 2020: a resident claps for the NHS during the Thursday evening tribute.', 'credit': 'Photo: Clint Budd, CC BY 2.0'},
            {'annee': '2023', 'repere': '13 March · Resident doctors on strike',
             'titre': 'The NHS is cracking: record waits and staff on strike.',
             'texte': ('Covid backlogs came on top of staff shortages: waiting lists hit a <strong>record</strong> in '
                       '2023. Resident doctors, whose pay had been eaten away by inflation, launched a series of '
                       '<strong>strikes</strong> that has dragged on into 2026.'),
             'legende': 'Norwich, 2016: junior doctors protest against their new contract; seven years later, their successors went on strike over pay.', 'credit': 'Photo: Roger Blackwell, CC BY-SA 2.0'},
        ],
        'chiffres': [
            {'etiquette': 'Treatments waiting in England (Oct. 2026)', 'grand': '7.4 m',
             'barres': [('Feb. 2020', '4.57 m', 4.57, 'e'), ('Sept. 2023', '7.77 m', 7.77, 'e'),
                        ('Oct. 2026', '7.4 m', 7.4, 'r')],
             'texte': ('The Covid backlog has not been cleared: <strong>120,000</strong> have waited over a year.')},
            {'etiquette': 'A&E: seen within 4 hours', 'grand': '73%',
             'barres': [('Official standard', '95%', 95, 'e'), ('Nov. 2026', '73%', 73, 'r')],
             'texte': ('More than one patient in four waits <strong>over four hours</strong> in A&E.')},
            {'etiquette': 'Britons satisfied with the NHS', 'grand': '26%',
             'barres': [('2010', '70%', 70, 'e'), ('2024', '21%', 21, 'e'), ('2025', '26%', 26, 'r')],
             'texte': ('After a <strong>record low</strong> in 2024, satisfaction is barely recovering.')},
            {'etiquette': 'Support for care free at the point of use', 'grand': '89%',
             'barres': [('Free for patients', '89%', 89, 'r'), ('Funded by taxes', '81%', 81, 'e'),
                        ('Open to everyone', '74%', 74, 'e')],
             'texte': ('Unhappy with the service, Britons remain loyal to the <strong>principles of 1948</strong>.')},
        ],
        'dates_s': 'most recent first: when the state strengthens the public NHS, when it opens it up to competition',
        'sens': {'v': '▲ The public NHS is strengthened', 'r': '▼ The NHS opens up to competition'},
        'dates': [
            {'date': '3 July 2025', 'sens': 'v', 'titre': 'The 10 Year Health Plan',
             'texte': ('It aims to treat people <strong>closer to home</strong> rather than in hospital, and to prevent rather than cure.')},
            {'date': '27 July 2012', 'sens': 'v', 'titre': 'The NHS at the Olympics',
             'texte': ('London’s opening ceremony <strong>celebrates the NHS</strong> in front of the whole world.')},
            {'date': '27 Mar. 2012', 'sens': 'r', 'titre': 'The Lansley Act',
             'texte': ('It opens NHS care further to <strong>private providers</strong>.')},
            {'date': '17 Apr. 2002', 'sens': 'v', 'titre': 'A tax for the NHS',
             'texte': ('Gordon Brown raises National Insurance by <strong>one point</strong> to fund health care.')},
            {'date': '6 Nov. 1946', 'sens': 'v', 'titre': 'The founding Act',
             'texte': ('Parliament passes the <strong>National Health Service Act</strong>, despite doctors’ opposition.')},
        ],
        'article_resume': ('In spring 2026, an outbreak of <strong>meningitis B</strong> that began in a Canterbury '
                           'nightclub put the NHS to the test; it was accused of raising the alarm two days late.'),
        'sources': [
            {'date': '11 Dec. 2026',
             'texte': ('The NHS data platform run by <strong>Palantir</strong> is set to cost £570m by 2029, against '
                       '£163m planned.')},
            {'date': '10 Dec. 2026',
             'texte': ('<strong>2.53 million</strong> treatments have been waiting over 18 weeks; the median wait '
                       'is 12.1 weeks.')},
            {'date': 'Mar. 2026',
             'texte': ('<strong>45%</strong> of Britons want to pay more tax for the NHS, 43% to keep it at the '
                       'same level.')},
        ],
    },
}
