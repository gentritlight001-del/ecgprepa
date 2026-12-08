"""Fiche express États-Unis n° 24 : les inégalités de genre (décembre 2026).

Faite à la demande du propriétaire (« fiche 24 »), le 8 décembre 2026, et mise en ligne directement comme les fiches 03 à 23.
Périmètre : l'égalité entre les femmes et les hommes au travail, à l'école, dans la vie publique et au pouvoir (féminisme de
la deuxième vague, Title IX, écart de salaire et maternité, #MeToo, plafond de verre). Ne reprend ni le 19e amendement
(fiche 07), ni l'avortement et l'arrêt Dobbs (fiches 08 et 11, future fiche sur l'avortement), ni les droits LGBTQ+ (fiche à
venir).

Faits vérifiés le 8 décembre 2026 (recherche web) :
- Déclaration des sentiments, Seneca Falls, 19-20 juillet 1848 (Elizabeth Cady Stanton) : « We hold these truths to be
  self-evident; that all men and women are created equal » (texte du National Park Service, lu).
- Census, Income in the United States: 2025 (P60-289, 15 septembre 2026) : rapport des salaires médians à temps plein toute
  l'année de 83,9 % en 2025 (80,6 % en 2024, deuxième baisse de suite) ; Center for American Progress, même jour : 60 760 $
  pour les femmes, 11 620 $ de moins que les hommes (72 380 $).
- NCES, Digest, table 318.10 : licences (bachelor's) décernées à des femmes, 43,1 % en 1969-1970, 59,3 % en 2022-2023 ;
  écart refermé vers 1982 (Brookings).
- BLS, Employee Benefits in the United States, mars 2026 (25 septembre 2026) : 49 % des salariés du privé ont accès à un
  congé familial payé.
- Pew, 21 février 2025 : 28 % des sièges du 119e Congrès occupés par des femmes (150 à l'ouverture : 110 démocrates,
  40 républicaines).
- Equal Pay Act signé par Kennedy le 10 juin 1963 ; les femmes à temps plein gagnaient alors 59 cents pour un dollar (EEOC,
  NPS).
- Title IX, signé par Nixon le 23 juin 1972 (Education Amendments, loi 92-318), 37 mots écrits par Birch Bayh.
- Family and Medical Leave Act signé par Clinton le 5 février 1993 : 12 semaines de congé sans salaire (entreprises d'au
  moins 50 salariés).
- Lilly Ledbetter Fair Pay Act, 29 janvier 2009, première loi signée par Obama : le délai de 180 jours pour contester repart à
  chaque fiche de paie.
- Marche des femmes, 21 janvier 2017 : au moins 3,3 millions de participants dans plus de 500 villes (Pressman et
  Chenoweth).
- #MeToo : enquête du New York Times sur Weinstein le 5 octobre 2017, message d'Alyssa Milano le 15 octobre 2017 ; « Me Too »
  lancé par Tarana Burke en 2006.
- Cour d'appel de l'État de New York, 25 avril 2024 : condamnation de Weinstein de 2020 annulée par 4 voix contre 3, nouveau
  procès ordonné.
- Claudia Goldin, prix Nobel d'économie annoncé le 9 octobre 2023 : l'écart naît surtout au sein d'un même métier, avec le
  premier enfant.
- Sources récentes : NWLC, 4 décembre 2026 (19 000 femmes ont quitté la population active en novembre, 259 000 depuis
  janvier, contre +236 000 hommes) ; Ms. Magazine, 30 novembre 2026 (la cour d'appel du 5e circuit juge, par 9 voix contre 8,
  que le Pregnant Workers Fairness Act a été voté de façon inconstitutionnelle) ; Census, 15 septembre 2026.
- The Feminine Mystique publié par Norton le 19 février 1963, premier chapitre « The Problem That Has No Name ».
De mémoire (non revérifié en ligne) : Betty Friedan cofonde la NOW en 1966 ;
les femmes forment près de la moitié de la population active ; Hillary Clinton gagne le vote populaire en 2016 ; certains États
(Californie, New York…) ont leur propre congé payé.
"""

FICHE = {
    'slug': 'les-inegalites-de-genre',
    'surligne': 'rgba(240,110,180,.22)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Inégalités de genre',
             'titre_fr': 'Les inégalités de genre · Civilisation anglophone',
             'titre_en': 'Gender inequality · Civilisation anglophone',
             'description': ('Fiche express sur les inégalités de genre aux États-Unis : le féminisme de Betty Friedan, Title IX, '
                             'l’écart de salaire et la maternité, #MeToo et le plafond de verre. En anglais, avec une version '
                             'française.')},
    'heros': {'img': 'heros', 'cadre': '46% 40%'},
    'idees': [
        {'img': 'friedan', 'cadre': '50% 25%'},
        {'img': 'ncaa', 'cadre': '50% 50%'},
        {'img': 'goldin', 'cadre': '60% 30%'},
        {'img': 'metoo', 'cadre': '50% 50%'},
        {'img': 'harris', 'cadre': '50% 60%'},
    ],
    'images': {
        'heros': 'images/genre-heros.webp',
        'friedan': 'images/genre-friedan.webp',
        'ncaa': 'images/genre-ncaa.webp',
        'goldin': 'images/genre-goldin.webp',
        'metoo': 'images/genre-metoo.webp',
        'harris': 'images/genre-harris.webp',
        'article': '../../../../actualites/en/images/1abortion-usa-2026.webp',
    },
    'mots': [
        ('the gender pay gap', 'l’écart salarial femmes-hommes'),
        ('equal pay for equal work', 'à travail égal, salaire égal'),
        ('the glass ceiling', 'le plafond de verre'),
        ('the motherhood penalty', 'la pénalité de maternité'),
        ('a breadwinner', 'un soutien de famille'),
        ('a stay-at-home mother', 'une mère au foyer'),
        ('a working mother', 'une mère qui travaille'),
        ('paid family leave', 'le congé familial payé'),
        ('sexual harassment', 'le harcèlement sexuel'),
        ('second-wave feminism', 'le féminisme de la deuxième vague'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/abortion-usa-2026.html',
        'img': 'article',
        'alt': ('Des manifestantes lèvent des pancartes pour le droit à l’avortement devant une grande banderole « Legal '
                'abortion on demand », dans une rue bordée de palmiers et de tours'),
        'meta': 'États-Unis · avril 2026',
        'titre': 'La question de l’avortement aux États-Unis : de Roe v. Wade à l’ère post-Dobbs',
    },
    'sources': [
        {'org': 'NWLC', 'fond': '#fbe6f0', 'coul': '#a3245e',
         'liens': [('https://nwlc.org/press-release/november-jobs-women-continue-to-leave-the-laborforce-totaling-nearly-260k-in-2026/',
                    'NWLC : Women continue to leave the labor force')]},
        {'org': 'Ms. Magazine', 'fond': '#efe8f7', 'coul': '#5b3a8f',
         'liens': [('https://msmagazine.com/2026/11/30/war-on-women-report-november-2026-midterm-elections-abortion-rights-pregnant-workers-sexual-harassment/',
                    'Ms. : A court strikes at the Pregnant Workers Fairness Act')]},
        {'org': 'U.S. Census Bureau', 'fond': '#e6eef9', 'coul': '#1f4e96',
         'liens': [('https://www.census.gov/library/publications/2026/demo/p60-289.html',
                    'Census : Income in the United States: 2025')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 24 · à lire en 5 minutes',
        'maj': '8 décembre 2026',
        'titre_h1': 'Les inégalités de genre',
        'h1_taille': 64,
        'intro': ('Les Américaines sont <strong>majoritaires à l’université</strong> et forment près de la moitié des actifs. '
                  'Pourtant, elles gagnent moins que les hommes, restent rares au sommet du pouvoir, et aucune loi fédérale '
                  'ne leur garantit un <strong>congé maternité payé</strong>. Une question divise le pays : l’égalité '
                  'est-elle acquise dans le droit, ou bute-t-elle encore sur la <strong>maternité</strong> et le pouvoir ?'),
        'citation': '« Tous les hommes et toutes les femmes sont créés <span style="white-space:nowrap">égaux. »</span>',
        'citation_src': ('Elizabeth Cady Stanton, Déclaration des sentiments, convention de Seneca Falls, 19-20 juillet 1848 '
                         '(« all men and women are created equal », traduit)'),
        'heros_alt': ('Foule de manifestantes en bonnets roses, pancartes levées, dont une « Amazons Rise » ornée d’un poing '
                      'dans le symbole féminin'),
        'heros_legende': ('Washington, 21 janvier 2017 : pendant la Marche des femmes, au lendemain de l’investiture de Donald '
                          'Trump, des manifestantes en bonnets roses lèvent leurs pancartes.'),
        'heros_credit': 'Photo : S Pakhrin, CC BY 2.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1963', 'repere': '19 févr. · The Feminine Mystique',
             'titre': 'Le féminisme américain moderne est né d’une révolte contre le modèle de la femme au foyer.',
             'texte': ('Betty Friedan décrit le « <strong>problème sans nom</strong> » : l’ennui de femmes diplômées enfermées '
                       'à la maison. Le livre lance le <strong>féminisme de la deuxième vague</strong>, qui réclame l’égalité '
                       'au travail, et non plus seulement le droit de vote.'),
             'legende': 'New York, 1960 : Betty Friedan, journaliste, trois ans avant la parution de The Feminine Mystique.',
             'credit': 'Photo : Fred Palumbo, New York World-Telegram, domaine public, via Wikimedia Commons'},
            {'annee': '1972', 'repere': '23 juin · Title IX',
             'titre': 'L’école a été la première conquête : dans l’éducation, l’égalité est faite, et même dépassée.',
             'texte': ('Une loi de <strong>37 mots</strong> interdit toute discrimination sexuelle dans l’enseignement financé par '
                       'l’État fédéral. Elle ouvre aux filles les grandes universités et le <strong>sport</strong>. '
                       'Aujourd’hui, les femmes sont plus diplômées que les hommes.'),
             'legende': ('Cleveland (Ohio), avril 2024 : la Rocket Mortgage FieldHouse, comble, pendant le Final Four du '
                         'championnat universitaire féminin de basket.'),
             'credit': 'Photo : Erik Drost, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2023', 'repere': '9 oct. · Le Nobel de Claudia Goldin',
             'titre': 'L’écart de salaire ne vient plus surtout d’une discrimination ouverte : il naît avec le premier enfant.',
             'texte': ('Avant les enfants, femmes et hommes gagnent presque autant. Puis les mères réduisent leurs heures ou '
                       'prennent des postes plus souples, tandis que le salaire des pères grimpe : c’est la '
                       '<strong>pénalité de maternité</strong>, aggravée par l’absence de <strong>congé payé</strong>.'),
             'legende': ('Stockholm, 9 décembre 2023 : Claudia Goldin (à droite), prix Nobel d’économie, pose pour un selfie à la '
                         'réception des lauréats américains, à l’ambassade des États-Unis.'),
             'credit': 'Photo : US Embassy Sweden, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2017', 'repere': '15 oct. · #MeToo',
             'titre': '#MeToo a fait du harcèlement sexuel une question publique, et non plus une affaire privée.',
             'texte': ('Après les révélations sur le producteur Harvey Weinstein, des millions de femmes répondent « me too » sur '
                       'les réseaux. Des hommes puissants tombent ; le mouvement montre que le <strong>harcèlement</strong> '
                       'est un abus de <strong>pouvoir</strong>, présent partout.'),
             'legende': ('New York, 4 octobre 2018 : manifestation #MeToo devant la Trump Tower, pendant la bataille sur la '
                         'nomination du juge Brett Kavanaugh, accusé d’agression sexuelle.'),
             'credit': 'Photo : Mario A. P., CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2024', 'repere': '5 nov. · La défaite de Kamala Harris',
             'titre': 'Au sommet, le plafond de verre tient : aucune femme n’a encore été élue présidente.',
             'texte': ('Hillary Clinton en 2016, puis Kamala Harris en 2024 : les deux candidates perdent face à Donald Trump. '
                       'Au Congrès, les femmes occupent un siège sur quatre : la <strong>représentation</strong> progresse, '
                       'mais le pouvoir reste <strong>masculin</strong>.'),
             'legende': ('Washington, 6 novembre 2024 : à l’université Howard, la scène dressée devant le Memorial Hall, entre '
                         'les drapeaux, pour le discours de défaite de Kamala Harris.'),
             'credit': 'Photo : Ted Eytan, CC BY-SA 2.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Salaire médian à temps plein, 2025', 'grand': '84 %',
             'barres': [('Hommes', '72 380 $', 72380, 'e'), ('Femmes', '60 760 $', 60760, 'r')],
             'texte': ('Une femme gagne <strong>84 cents</strong> quand un homme gagne un dollar : l’écart se resserre en 2025, '
                       'après <strong>deux ans de recul</strong>.')},
            {'etiquette': 'Licences universitaires décernées à des femmes', 'grand': '59 %',
             'barres': [('1970', '43 %', 43, 'e'), ('2023', '59 %', 59, 'r')],
             'texte': ('À l’université, l’écart s’est <strong>inversé</strong> : les diplômées sont plus nombreuses que les '
                       'diplômés depuis le <strong>début des années 1980</strong>.')},
            {'etiquette': 'Sièges du Congrès occupés par des femmes', 'grand': '28 %',
             'barres': [('Femmes', '28 %', 28, 'r'), ('Hommes', '72 %', 72, 'e')],
             'texte': ('Un <strong>record</strong>, mais loin de la parité ; et les élues sont surtout '
                       '<strong>démocrates</strong> : 110 sur 150.')},
            {'etiquette': 'Salariés du privé ayant un congé familial payé', 'grand': '49 %',
             'barres': [('Avec', '49 %', 49, 'r'), ('Sans', '51 %', 51, 'e')],
             'texte': ('Sans loi fédérale, le congé payé dépend de l’<strong>employeur</strong> et de l’État où l’on vit : un '
                       'salarié sur deux <strong>n’y a pas droit</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : l’égalité avance-t-elle ?',
        'sens': {'v': '▲ L’égalité avance', 'r': '▼ L’égalité recule'},
        'dates': [
            {'date': '25 avr. 2024', 'sens': 'r', 'titre': 'La condamnation de Weinstein annulée',
             'texte': ('La plus haute cour de l’État de New York annule, par <strong>4 voix contre 3</strong>, sa condamnation '
                       'de 2020 et ordonne un <strong>nouveau procès</strong>.')},
            {'date': '21 janv. 2017', 'sens': 'v', 'titre': 'La Marche des femmes',
             'texte': ('Au lendemain de l’investiture de Trump, au moins <strong>3,3 millions</strong> d’Américains défilent '
                       'dans plus de <strong>500 villes</strong>.')},
            {'date': '29 janv. 2009', 'sens': 'v', 'titre': 'La loi Lilly Ledbetter',
             'texte': ('Première loi signée par Obama : une salariée peut contester une <strong>inégalité de salaire</strong> '
                       'même découverte des années plus tard.')},
            {'date': '5 févr. 1993', 'sens': 'v', 'titre': 'Un congé familial, mais sans salaire',
             'texte': ('Bill Clinton signe le FMLA : <strong>12 semaines</strong> de congé pour une naissance ou un proche '
                       'malade, <strong>non payées</strong>.')},
            {'date': '10 juin 1963', 'sens': 'v', 'titre': 'L’Equal Pay Act',
             'texte': ('Kennedy interdit de payer moins une femme pour le <strong>même travail</strong> ; elle gagne alors '
                       '<strong>59 cents</strong> pour un dollar.')},
        ],
        'article_resume': ('Depuis la fin du droit fédéral à l’avortement, tout dépend du <strong>lieu de résidence</strong> : '
                           '12 États l’interdisent totalement, mais les électeurs l’ont protégé dans <strong>7 des 10 '
                           'États</strong> qui ont voté en 2024.'),
        'sources': [
            {'date': '4 déc. 2026',
             'texte': ('Depuis janvier, <strong>259 000 femmes</strong> ont quitté le marché du travail, alors que les hommes '
                       'actifs sont 236 000 de plus.')},
            {'date': '30 nov. 2026',
             'texte': ('Une cour d’appel fédérale juge que la loi qui protège les <strong>salariées enceintes</strong> a été '
                       'votée de façon inconstitutionnelle.')},
            {'date': '15 sept. 2026',
             'texte': ('En 2025, une femme à temps plein gagne <strong>83,9 %</strong> du salaire d’un homme, contre 80,6 % '
                       'un an plus tôt.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 24 · 5-minute read',
        'maj': '8 December 2026',
        'titre_h1': 'Gender inequality',
        'h1_taille': 64,
        'intro': ('American women are <strong>a majority on campus</strong> and make up almost half of the workforce. Yet they '
                  'earn less than men, remain rare at the top, and no federal law guarantees them <strong>paid maternity '
                  'leave</strong>. One question divides the country: has equality been won in law, or does it still stumble '
                  'over <strong>motherhood</strong> and power?'),
        'citation': '“All men and women are created <span style="white-space:nowrap">equal.”</span>',
        'citation_src': 'Elizabeth Cady Stanton, Declaration of Sentiments, Seneca Falls Convention, 19-20 July 1848',
        'heros_alt': 'A crowd of women in pink hats holding up signs, one reading “Amazons Rise” with a fist in the female symbol',
        'heros_legende': ('Washington, 21 January 2017: during the Women’s March, the day after Donald Trump’s inauguration, '
                          'protesters in pink hats hold up their signs.'),
        'heros_credit': 'Photo: S Pakhrin, CC BY 2.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1963', 'repere': '19 Feb. · The Feminine Mystique',
             'titre': 'Modern American feminism was born as a revolt against the housewife ideal.',
             'texte': ('Betty Friedan describes “<strong>the problem that has no name</strong>”: the boredom of educated women '
                       'shut away at home. The book launches <strong>second-wave feminism</strong>, which demands equality at '
                       'work, not just the right to vote.'),
             'legende': 'New York, 1960: Betty Friedan, a journalist, three years before The Feminine Mystique came out.',
             'credit': 'Photo: Fred Palumbo, New York World-Telegram, public domain, via Wikimedia Commons'},
            {'annee': '1972', 'repere': '23 June · Title IX',
             'titre': 'School was the first victory: in education, equality has been reached, and even overtaken.',
             'texte': ('A law of <strong>37 words</strong> bans sex discrimination in any federally funded education. It opens '
                       'top universities and <strong>sports</strong> to girls. Today, women hold more degrees than men.'),
             'legende': ('Cleveland, Ohio, April 2024: a packed Rocket Mortgage FieldHouse during the Final Four of the college '
                         'women’s basketball championship.'),
             'credit': 'Photo: Erik Drost, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2023', 'repere': '9 Oct. · Claudia Goldin’s Nobel',
             'titre': 'The pay gap no longer comes mostly from open discrimination: it starts with the first child.',
             'texte': ('Before children, women and men earn almost the same. Then mothers cut their hours or take more flexible '
                       'jobs, while fathers’ pay rises: this is the <strong>motherhood penalty</strong>, made worse by the '
                       'lack of <strong>paid leave</strong>.'),
             'legende': ('Stockholm, 9 December 2023: Claudia Goldin (right), winner of the Nobel Prize in economics, poses for a '
                         'selfie at the reception for the American laureates at the US embassy.'),
             'credit': 'Photo: US Embassy Sweden, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2017', 'repere': '15 Oct. · #MeToo',
             'titre': '#MeToo turned sexual harassment into a public issue, no longer a private matter.',
             'texte': ('After the revelations about producer Harvey Weinstein, millions of women reply “me too” online. '
                       'Powerful men fall; the movement shows that <strong>harassment</strong> is an abuse of '
                       '<strong>power</strong>, found everywhere.'),
             'legende': ('New York, 4 October 2018: a #MeToo protest outside Trump Tower, during the fight over the nomination '
                         'of Justice Brett Kavanaugh, accused of sexual assault.'),
             'credit': 'Photo: Mario A. P., CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2024', 'repere': '5 Nov. · Kamala Harris’s defeat',
             'titre': 'At the top, the glass ceiling holds: no woman has yet been elected president.',
             'texte': ('Hillary Clinton in 2016, then Kamala Harris in 2024: both candidates lose to Donald Trump. In Congress, '
                       'women hold one seat in four: <strong>representation</strong> is growing, but power remains '
                       '<strong>male</strong>.'),
             'legende': ('Washington, 6 November 2024: at Howard University, the stage set up in front of Memorial Hall, among '
                         'the flags, for Kamala Harris’s concession speech.'),
             'credit': 'Photo: Ted Eytan, CC BY-SA 2.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Median full-time earnings, 2025', 'grand': '84%',
             'barres': [('Men', '$72,380', 72380, 'e'), ('Women', '$60,760', 60760, 'r')],
             'texte': ('A woman earns <strong>84 cents</strong> for every dollar a man earns: the gap narrows in 2025, after '
                       '<strong>two years of decline</strong>.')},
            {'etiquette': 'Bachelor’s degrees awarded to women', 'grand': '59%',
             'barres': [('1970', '43%', 43, 'e'), ('2023', '59%', 59, 'r')],
             'texte': ('On campus, the gap has <strong>reversed</strong>: women graduates have outnumbered men since the '
                       '<strong>early 1980s</strong>.')},
            {'etiquette': 'Seats in Congress held by women', 'grand': '28%',
             'barres': [('Women', '28%', 28, 'r'), ('Men', '72%', 72, 'e')],
             'texte': ('A <strong>record</strong>, but far from parity; and the women elected are mostly '
                       '<strong>Democrats</strong>: 110 out of 150.')},
            {'etiquette': 'Private-sector workers with paid family leave', 'grand': '49%',
             'barres': [('With', '49%', 49, 'r'), ('Without', '51%', 51, 'e')],
             'texte': ('With no federal law, paid leave depends on the <strong>employer</strong> and the state you live in: '
                       'one worker in two <strong>has no access</strong>.')},
        ],
        'dates_s': 'most recent first: is equality moving forward?',
        'sens': {'v': '▲ Equality advances', 'r': '▼ Equality retreats'},
        'dates': [
            {'date': '25 Apr. 2024', 'sens': 'r', 'titre': 'Weinstein’s conviction overturned',
             'texte': ('New York’s highest court overturns his 2020 conviction by <strong>4 votes to 3</strong> and orders a '
                       '<strong>new trial</strong>.')},
            {'date': '21 Jan. 2017', 'sens': 'v', 'titre': 'The Women’s March',
             'texte': ('The day after Trump’s inauguration, at least <strong>3.3 million</strong> Americans march in more than '
                       '<strong>500 cities</strong>.')},
            {'date': '29 Jan. 2009', 'sens': 'v', 'titre': 'The Lilly Ledbetter Act',
             'texte': ('Obama’s first law: a woman can challenge <strong>unequal pay</strong> even if she finds out years '
                       'later.')},
            {'date': '5 Feb. 1993', 'sens': 'v', 'titre': 'Family leave, but unpaid',
             'texte': ('Bill Clinton signs the FMLA: <strong>12 weeks</strong> of leave for a birth or a sick relative, '
                       '<strong>without pay</strong>.')},
            {'date': '10 June 1963', 'sens': 'v', 'titre': 'The Equal Pay Act',
             'texte': ('Kennedy bans paying a woman less for the <strong>same work</strong>; she then earns '
                       '<strong>59 cents</strong> on the dollar.')},
        ],
        'article_resume': ('Since the end of the federal right to abortion, everything depends on <strong>where you '
                           'live</strong>: 12 states ban it outright, but voters protected it in <strong>7 of the 10 '
                           'states</strong> that voted in 2024.'),
        'sources': [
            {'date': '4 Dec. 2026',
             'texte': ('Since January, <strong>259,000 women</strong> have left the labor force, while the male labor force '
                       'has grown by 236,000.')},
            {'date': '30 Nov. 2026',
             'texte': ('A federal appeals court rules that the law protecting <strong>pregnant workers</strong> was passed '
                       'unconstitutionally.')},
            {'date': '15 Sept. 2026',
             'texte': ('In 2025, a woman working full time earns <strong>83.9%</strong> of a man’s pay, up from 80.6% a year '
                       'earlier.')},
        ],
    },
}
