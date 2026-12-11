"""Fiche express Royaume-Uni n° 20 : Les inégalités de genre (décembre 2026).

Faite le 11 décembre 2026 (Premium : seule la fiche 01 de chaque pays est gratuite). Périmètre : l'égalité entre femmes et
hommes au Royaume-Uni : le vote des femmes, l'égalité salariale (Dagenham, loi de 1970), l'écart de salaire et sa
transparence, les violences faites aux femmes (Sarah Everard), la place des femmes au Parlement. Ne reprend rien de la
fiche 25 des États-Unis (Friedan, Title IX, #MeToo, plafond de verre, pénalité de maternité) ni de la fiche 08 du
Royaume-Uni (partis et élections).

Faits vérifiés le 11 décembre 2026 (recherche web, sources lues) :
- ONS, « Gender pay gap in the UK: 2026 » (22 octobre 2026) : écart médian à temps plein 6,8 % en avril 2026 (7,2 % en
  2025, 16,4 % en 2001) ; tous salariés 12,3 %.
- ONS, violences conjugales, année close en mars 2026 (25 novembre 2026) : 11,5 % des femmes et 7,6 % des hommes, soit
  2,8 millions de femmes et 1,8 million d'hommes en Angleterre et au pays de Galles.
- Fawcett Society (20 novembre 2026) : l'Equal Pay Day recule de deux jours ; les femmes travaillent « gratuitement »
  les 42 derniers jours de l'année ; écart moyen à temps plein 11,5 %.
- Ministère de la Justice (15 novembre 2026) : grâce automatique des femmes condamnées pour avoir interrompu leur propre
  grossesse, après la dépénalisation du Crime and Policing Act 2026.
- Grève de Dagenham (juin 1968), Barbara Castle, Equal Pay Act (sanction royale le 29 mai 1970).
- Élections de 2024 : 263 femmes députées sur 650 (40 %), un record ; Rachel Reeves première femme chancelière de
  l'Échiquier.
- WASPI : indemnisation refusée en décembre 2024, puis de nouveau le 29 janvier 2026.
- Stratégie contre les violences faites aux femmes (décembre 2025) : les réduire de moitié en dix ans.
- Citation de Pankhurst (tribunal de Bow Street, octobre 1908) : vérifiée seulement sur une source secondaire.
De mémoire (non revérifié en ligne) : WSPU et « Deeds, not words », vote des femmes de plus de 30 ans en 1918 et égalité du
droit de vote en 1928 ; Sex Discrimination Act de 1975 et Equality Act de 2010 ; publication obligatoire des écarts de
salaire depuis avril 2017 (250 salariés et plus) ; démission de Carrie Gracie (janvier 2018) ; enlèvement de Sarah Everard
(3 mars 2021) par un policier de la Met et veillée de Clapham (13 mars 2021) ; 120 femmes députées en 1997 ; Abortion Act
(27 octobre 1967) ; arrêt R v R (23 octobre 1991) ; congé parental partagé (5 avril 2015) ; victoire des Lionesses à
l'Euro (31 juillet 2022) et interdiction du football féminin par la FA (1921-1971) ; statue de Millicent Fawcett (2018).
Photos : voir les légendes et la réponse de mise en ligne.
"""

FICHE = {
    'slug': 'les-inegalites-de-genre',
    'surligne': 'rgba(110,40,140,.18)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/royaume-uni', 'pays': 'Royaume-Uni',
             'fil': 'Les inégalités de genre',
             'titre_fr': 'Les inégalités de genre au Royaume-Uni · Civilisation anglophone',
             'titre_en': 'Gender inequality in the UK · Civilisation anglophone',
             'description': ('Fiche express sur les inégalités de genre au Royaume-Uni : les suffragettes, la loi sur '
                             'l’égalité salariale de 1970, l’écart de salaire, les violences faites aux femmes, les femmes '
                             'au Parlement. En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 30%'},
    'idees': [
        {'img': 'suffragettes', 'cadre': '50% 40%'},
        {'img': 'castle', 'cadre': '50% 22%'},
        {'img': 'gracie', 'cadre': '30% 35%'},
        {'img': 'everard', 'cadre': '55% 45%'},
        {'img': 'communes', 'cadre': '45% 60%'},
    ],
    'images': {
        'heros': 'images/genre-fawcett.webp',
        'suffragettes': 'images/genre-suffragettes-1908.webp',
        'castle': 'images/genre-castle.webp',
        'gracie': 'images/genre-gracie.webp',
        'everard': 'images/genre-everard.webp',
        'communes': 'images/genre-communes-2024.webp',
        'article': '../../../../actualites/en/images/1abortion-usa-2026.webp',
    },
    'mots': [
        ('a suffragette', 'une suffragette'),
        ('women’s suffrage', 'le droit de vote des femmes'),
        ('sex discrimination', 'la discrimination fondée sur le sexe'),
        ('to close the gap', 'réduire l’écart'),
        ('pay transparency', 'la transparence salariale'),
        ('shared parental leave', 'le congé parental partagé'),
        ('childcare costs', 'le coût de la garde d’enfants'),
        ('domestic abuse', 'les violences conjugales'),
        ('coercive control', 'le contrôle coercitif'),
        ('gender parity', 'la parité'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/abortion-usa-2026.html',
        'img': 'article',
        'alt': ('Des manifestantes lèvent des pancartes pour le droit à l’avortement devant une grande banderole, aux '
                'États-Unis'),
        'meta': 'États-Unis · avril 2026',
        'titre': 'La question de l’avortement aux États-Unis : de Roe v. Wade à l’ère post-Dobbs',
    },
    'sources': [
        {'org': 'ONS', 'fond': '#e4eef8', 'coul': '#1d4f8a',
         'liens': [('https://www.ons.gov.uk/peoplepopulationandcommunity/crimeandjustice/articles/'
                    'domesticabuseprevalenceandtrendsenglandandwales/yearendingmarch2026',
                    'ONS: domestic abuse in England and Wales, 2026')]},
        {'org': 'Fawcett Society', 'fond': '#f1e6f6', 'coul': '#6e2a8c',
         'liens': [('https://www.fawcettsociety.org.uk/news/press-release-equal-pay-day-moves-backwards-as-gender-pay-'
                    'gap-widens',
                    'Fawcett Society: Equal Pay Day moves backwards')]},
        {'org': 'Ministry of Justice', 'fond': '#e6f3ef', 'coul': '#16674f',
         'liens': [('https://www.gov.uk/government/news/women-pardoned-for-abortion-offences-relating-to-their-own-'
                    'pregnancy',
                    'Ministry of Justice: women pardoned for abortion offences')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'Royaume-Uni · Fiche 20 · à lire en 5 minutes',
        'maj': '11 décembre 2026',
        'titre_h1': 'Les inégalités<br>de genre',
        'intro': ('Au Royaume-Uni, les femmes ont conquis le vote, l’égalité devant la loi et une place record au '
                  'Parlement. Pourtant, elles <strong>gagnent moins</strong> que les hommes, assurent l’essentiel de la '
                  'garde des enfants et restent les premières victimes de <strong>violences</strong>. L’égalité est '
                  'écrite dans la loi : elle reste à faire dans les salaires, les foyers et la rue.'),
        'citation': ('« Nous sommes ici non parce que nous enfreignons la loi, mais parce que nous voulons '
                     '<span style="white-space:nowrap">la faire. »</span>'),
        'citation_src': 'Emmeline Pankhurst, tribunal de Bow Street, Londres, octobre 1908 (traduit)',
        'heros_alt': ('La statue de bronze de Millicent Fawcett, qui tient une pancarte « Courage calls to courage '
                      'everywhere », sur la place du Parlement'),
        'heros_legende': ('Londres, mai 2018 : la statue de la suffragiste Millicent Fawcett, première statue de femme '
                          'sur la place du Parlement.'),
        'heros_credit': 'Photo : Anthony O’Neil, CC BY-SA 2.0',
        'idees': [
            {'annee': '1918', 'repere': 'Février · Le vote des femmes',
             'titre': 'Le droit de vote a été arraché par la lutte, pas accordé.',
             'texte': ('Les <strong>suffragettes</strong> d’Emmeline Pankhurst choisissent l’action : « des actes, pas '
                       'des mots », vitrines brisées, grèves de la faim en prison. En 1918, les femmes de plus de 30 ans '
                       'votent ; en 1928, elles votent <strong>comme les hommes</strong>, dès 21 ans.'),
             'legende': ('Hyde Park, 21 juin 1908 : Emmeline Pankhurst (au centre) en tête du grand défilé des '
                         'suffragettes, le « Women’s Sunday ».'),
             'credit': 'Photo : auteur inconnu, domaine public'},
            {'annee': '1970', 'repere': '29 mai · La loi sur l’égalité salariale',
             'titre': 'L’égalité devant la loi est venue des ouvrières, puis du Parlement.',
             'texte': ('En 1968, les couturières de Ford à Dagenham se mettent en grève : on les paie moins que les '
                       'hommes. La ministre Barbara Castle fait voter l’<strong>Equal Pay Act</strong>, suivi en 1975 de '
                       'la loi contre la <strong>discrimination sexiste</strong>, puis de l’Equality Act en 2010.'),
             'legende': ('1965 : Barbara Castle, alors ministre du Développement outre-mer, lors d’une rencontre avec le '
                         'ministre des Finances du Malawi.'),
             'credit': 'Photo : Archives nationales du Malawi, CC BY-SA 4.0'},
            {'annee': '2017', 'repere': 'Avril · Les salaires publiés',
             'titre': 'L’écart de salaire se joue moins sur la fiche de paie que sur la maternité.',
             'texte': ('Depuis 2017, les entreprises de 250 salariés publient leur <strong>écart de salaire</strong>. '
                       'À poste égal, la différence est faible ; elle naît surtout après le premier enfant : temps partiel, '
                       'carrière ralentie, et une <strong>garde d’enfants</strong> parmi les plus chères d’Europe.'),
             'legende': ('2019 : Carrie Gracie, journaliste de la BBC qui a quitté son poste de rédactrice en chef Chine '
                         'pour dénoncer l’écart de salaire avec ses collègues masculins.'),
             'credit': 'Image : AGEMI, extrait vidéo, CC BY 3.0'},
            {'annee': '2021', 'repere': '3 mars · Le meurtre de Sarah Everard',
             'titre': 'Les violences faites aux femmes sont devenues une question politique.',
             'texte': ('Sarah Everard, 33 ans, est enlevée et tuée à Londres par un <strong>policier</strong> en service. '
                       'Les veillées qui suivent dénoncent l’insécurité des femmes dans la rue. En 2025, le gouvernement '
                       'promet de réduire de moitié ces <strong>violences</strong> en dix ans.'),
             'legende': ('Sheffield, 13 mars 2021 : une femme dépose des fleurs à la veillée en mémoire de Sarah '
                         'Everard.'),
             'credit': 'Photo : Tim Dennell, CC BY 2.0'},
            {'annee': '2024', 'repere': '4 juillet · Un Parlement record',
             'titre': 'Les femmes n’ont jamais été aussi nombreuses au pouvoir, sans atteindre la parité.',
             'texte': ('Aux élections, <strong>263 femmes</strong> entrent aux Communes, 40 % des députés. Rachel Reeves '
                       'devient la première femme chancelière de l’Échiquier. Trois Premières ministres sont déjà '
                       'passées, mais la <strong>parité</strong> reste à atteindre.'),
             'legende': ('Chambre des communes, 6 mars 2024 : sur le banc de l’opposition travailliste, Rachel Reeves '
                         '(en bleu) et Angela Rayner, quatre mois avant la victoire.'),
             'credit': 'Photo : UK Parliament / Maria Unger, CC BY 3.0'},
        ],
        'chiffres': [
            {'etiquette': 'Écart de salaire à temps plein (2026)', 'grand': '6,8 %',
             'barres': [('En 2001', '16,4 %', 16.4, 'e'), ('En 2026', '6,8 %', 6.8, 'r')],
             'texte': ('Salaire horaire médian : l’écart a été <strong>divisé par plus de deux</strong> en 25 ans.')},
            {'etiquette': 'Écart de salaire, tous salariés (2026)', 'grand': '12,3 %',
             'barres': [('Temps plein', '6,8 %', 6.8, 'e'), ('Tous salariés', '12,3 %', 12.3, 'r')],
             'texte': ('Avec le <strong>temps partiel</strong>, surtout féminin, l’écart presque double.')},
            {'etiquette': 'Victimes de violences conjugales (2026)', 'grand': '2,8 millions',
             'taille': 44,
             'barres': [('Femmes', '2,8 M', 2.8, 'r'), ('Hommes', '1,8 M', 1.8, 'e')],
             'texte': ('En un an, en Angleterre et au pays de Galles : <strong>plus d’une femme sur dix</strong>.')},
            {'etiquette': 'Femmes élues aux Communes', 'grand': '263',
             'barres': [('En 1997', '120', 120, 'e'), ('En 2024', '263', 263, 'r')],
             'texte': ('Un record, mais seulement <strong>40 %</strong> des 650 sièges.')},
        ],
        'dates_s': 'la plus récente en premier : quand l’égalité avance, quand elle est freinée',
        'sens': {'v': '▲ L’égalité avance', 'r': '▼ L’égalité freinée'},
        'dates': [
            {'date': '29 janv. 2026', 'sens': 'r', 'titre': 'Pas d’indemnité pour les femmes WASPI',
             'texte': ('Les femmes dont l’âge de la retraite a été relevé sans les prévenir <strong>n’auront rien</strong>.')},
            {'date': '31 juil. 2022', 'sens': 'v', 'titre': 'Les Lionesses championnes d’Europe',
             'texte': ('À Wembley, un sport <strong>interdit aux femmes</strong> par la fédération de 1921 à 1971.')},
            {'date': '5 avril 2015', 'sens': 'r', 'titre': 'Le congé parental partagé',
             'texte': ('Les pères peuvent le prendre, mais <strong>très peu</strong> le font.')},
            {'date': '23 oct. 1991', 'sens': 'v', 'titre': 'Le viol conjugal reconnu',
             'texte': ('Les juges des Lords mettent fin à l’<strong>immunité du mari</strong>.')},
            {'date': '27 oct. 1967', 'sens': 'v', 'titre': 'La loi sur l’avortement',
             'texte': ('L’IVG devient légale en Grande-Bretagne, <strong>sous conditions</strong>.')},
        ],
        'article_resume': ('Depuis la fin de Roe en 2022, l’avortement dépend de chaque État américain : un contraste '
                           'avec le Royaume-Uni, qui a cessé en 2026 de <strong>poursuivre</strong> les femmes pour leur propre avortement.'),
        'sources': [
            {'date': '25 nov. 2026',
             'texte': ('<strong>2,8 millions</strong> de femmes victimes de violences conjugales en un an, un chiffre en '
                       'hausse.')},
            {'date': '20 nov. 2026',
             'texte': ('L’Equal Pay Day recule : les femmes travaillent « <strong>gratuitement</strong> » les 42 derniers '
                       'jours de l’année.')},
            {'date': '15 nov. 2026',
             'texte': ('Les femmes condamnées pour avoir mis fin à leur grossesse sont <strong>graciées</strong>.')},
        ],
    },
    'en': {
        'ligne': 'United Kingdom · Fiche 20 · 5-minute read',
        'maj': '11 December 2026',
        'titre_h1': 'Gender<br>inequality',
        'intro': ('In Britain, women have won the vote, equality before the law and a record place in Parliament. Yet '
                  'they still <strong>earn less</strong> than men, do most of the childcare and remain the main victims '
                  'of <strong>violence</strong>. Equality is written into the law: it has yet to be achieved in pay, in '
                  'the home and on the street.'),
        'citation': ('“We are here not because we are law-breakers; we are here in our efforts to become '
                     '<span style="white-space:nowrap">law-makers.”</span>'),
        'citation_src': 'Emmeline Pankhurst, Bow Street Police Court, London, October 1908',
        'heros_alt': ('The bronze statue of Millicent Fawcett, holding a banner reading “Courage calls to courage '
                      'everywhere”, in Parliament Square'),
        'heros_legende': ('London, May 2018: the statue of the suffragist Millicent Fawcett, the first statue of a woman '
                          'in Parliament Square.'),
        'heros_credit': 'Photo: Anthony O’Neil, CC BY-SA 2.0',
        'idees': [
            {'annee': '1918', 'repere': 'February · Votes for women',
             'titre': 'The right to vote was won through struggle, not granted.',
             'texte': ('Emmeline Pankhurst’s <strong>suffragettes</strong> chose action: “deeds, not words”, smashed '
                       'windows, hunger strikes in prison. In 1918, women over 30 got the vote; in 1928, they voted '
                       '<strong>on equal terms</strong> with men, from 21.'),
             'legende': ('Hyde Park, 21 June 1908: Emmeline Pankhurst (centre) at the head of the great suffragette '
                         'procession, “Women’s Sunday”.'),
             'credit': 'Photo: unknown author, public domain'},
            {'annee': '1970', 'repere': '29 May · The Equal Pay Act',
             'titre': 'Legal equality came from women workers, then from Parliament.',
             'texte': ('In 1968, the sewing machinists at Ford’s Dagenham plant went on strike: they were paid less than '
                       'men. The minister Barbara Castle passed the <strong>Equal Pay Act</strong>, followed in 1975 by the '
                       'law against <strong>sex discrimination</strong>, then the Equality Act in 2010.'),
             'legende': ('1965: Barbara Castle, then Minister of Overseas Development, meeting Malawi’s Minister of '
                         'Finance.'),
             'credit': 'Photo: National Archives of Malawi, CC BY-SA 4.0'},
            {'annee': '2017', 'repere': 'April · Pay published',
             'titre': 'The pay gap is less about the payslip than about motherhood.',
             'texte': ('Since 2017, firms with 250 staff have published their <strong>gender pay gap</strong>. For the '
                       'same job, the difference is small; it opens up after the first child: part-time work, slower '
                       'careers, and some of the most expensive <strong>childcare</strong> in Europe.'),
             'legende': ('2019: Carrie Gracie, the BBC journalist who left her post as China editor to protest at the pay '
                         'gap with her male colleagues.'),
             'credit': 'Image: AGEMI, video still, CC BY 3.0'},
            {'annee': '2021', 'repere': '3 March · The murder of Sarah Everard',
             'titre': 'Violence against women has become a political issue.',
             'texte': ('Sarah Everard, 33, was abducted and killed in London by a serving <strong>police officer</strong>. '
                       'The vigils that followed denounced women’s lack of safety on the street. In 2025, the government '
                       'pledged to halve this <strong>violence</strong> within ten years.'),
             'legende': 'Sheffield, 13 March 2021: a woman lays flowers at the vigil in memory of Sarah Everard.',
             'credit': 'Photo: Tim Dennell, CC BY 2.0'},
            {'annee': '2024', 'repere': '4 July · A record Parliament',
             'titre': 'Women have never held so much power, yet parity is still out of reach.',
             'texte': ('At the election, <strong>263 women</strong> entered the Commons, 40% of MPs. Rachel Reeves became '
                       'the first female Chancellor of the Exchequer. Three women have already been Prime Minister, but '
                       '<strong>parity</strong> has yet to be reached.'),
             'legende': ('House of Commons, 6 March 2024: on the Labour opposition bench, Rachel Reeves (in blue) and '
                         'Angela Rayner, four months before victory.'),
             'credit': 'Photo: UK Parliament / Maria Unger, CC BY 3.0'},
        ],
        'chiffres': [
            {'etiquette': 'Full-time gender pay gap (2026)', 'grand': '6.8%',
             'barres': [('In 2001', '16.4%', 16.4, 'e'), ('In 2026', '6.8%', 6.8, 'r')],
             'texte': ('Median hourly pay: the gap has been <strong>more than halved</strong> in 25 years.')},
            {'etiquette': 'Pay gap, all employees (2026)', 'grand': '12.3%',
             'barres': [('Full-time', '6.8%', 6.8, 'e'), ('All employees', '12.3%', 12.3, 'r')],
             'texte': ('With <strong>part-time work</strong>, mostly done by women, the gap almost doubles.')},
            {'etiquette': 'Victims of domestic abuse (2026)', 'grand': '2.8 million',
             'taille': 44,
             'barres': [('Women', '2.8m', 2.8, 'r'), ('Men', '1.8m', 1.8, 'e')],
             'texte': ('In one year, in England and Wales: <strong>more than one woman in ten</strong>.')},
            {'etiquette': 'Women elected to the Commons', 'grand': '263',
             'barres': [('In 1997', '120', 120, 'e'), ('In 2024', '263', 263, 'r')],
             'texte': ('A record, but only <strong>40%</strong> of the 650 seats.')},
        ],
        'dates_s': 'most recent first: when equality moves forward, when it stalls',
        'sens': {'v': '▲ Equality moves forward', 'r': '▼ Equality stalls'},
        'dates': [
            {'date': '29 Jan. 2026', 'sens': 'r', 'titre': 'No compensation for WASPI women',
             'texte': ('Women whose pension age was raised without warning <strong>will get nothing</strong>.')},
            {'date': '31 July 2022', 'sens': 'v', 'titre': 'The Lionesses win the Euros',
             'texte': ('At Wembley, in a sport the FA <strong>banned for women</strong> from 1921 to 1971.')},
            {'date': '5 April 2015', 'sens': 'r', 'titre': 'Shared parental leave',
             'texte': ('Fathers can take it, but <strong>very few</strong> do.')},
            {'date': '23 Oct. 1991', 'sens': 'v', 'titre': 'Marital rape recognised',
             'texte': ('The Law Lords end the <strong>husband’s immunity</strong>.')},
            {'date': '27 Oct. 1967', 'sens': 'v', 'titre': 'The Abortion Act',
             'texte': ('Abortion becomes legal in Great Britain, <strong>under conditions</strong>.')},
        ],
        'article_resume': ('Since the end of Roe in 2022, abortion has depended on each American state: a contrast with '
                           'Britain, which in 2026 stopped <strong>prosecuting</strong> women for their own abortion.'),
        'sources': [
            {'date': '25 Nov. 2026',
             'texte': ('<strong>2.8 million</strong> women suffered domestic abuse in one year, a rising figure.')},
            {'date': '20 Nov. 2026',
             'texte': ('Equal Pay Day moves earlier: women effectively work <strong>for free</strong> for the last 42 '
                       'days of the year.')},
            {'date': '15 Nov. 2026',
             'texte': ('Women convicted for ending their own pregnancy are <strong>pardoned</strong>.')},
        ],
    },
}
