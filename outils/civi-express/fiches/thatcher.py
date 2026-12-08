"""Fiche express Royaume-Uni n° 03 : L'ère Thatcher (décembre 2026).

Faite le 8 décembre 2026 (Premium : seule la fiche 01 de chaque pays est gratuite). Périmètre : la rupture de 1979, les
Malouines, la grève des mineurs, les privatisations et le « capitalisme populaire », la poll tax et la chute. Ne prend pas la
place des fiches « New Labour et Tony Blair » (04), « Le Brexit » (13), « Le Welfare State et l'austérité » (24), « Le logement »
(25), « La City et l'économie » (27 : pas de Big Bang) ni de la fiche 02 (désindustrialisation, Ratcliffe).

Faits vérifiés le 8 décembre 2026 (recherche web) :
- Citation : « To those waiting with bated breath for that favourite media catchphrase, the 'U-turn', I have only one thing to
  say: 'You turn if you want to. The lady's not for turning!' », congrès conservateur, Brighton, 10 octobre 1980 (texte de la
  Margaret Thatcher Foundation, repris par Wikipédia ; phrase écrite par Ronald Millar).
- Chômeurs indemnisés : 3 223 000 le 8 novembre 1984, soit 2 004 000 de plus qu'en mai 1979 (Hansard, 1984), donc environ
  1,2 million en mai 1979.
- Inflation (indice des prix de détail) : 21,9 % sur un an en mai 1980, 3,7 % en mai 1983 (Hansard, 1982 et 7 juillet 1983).
- Syndiqués : pic de 13,2 millions en 1979 (chiffres déclarés par les syndicats, Grande-Bretagne) ; 6,6 millions de salariés
  syndiqués en 2025, 22,4 %, + 192 000 en un an (DBT, bulletin du 28 mai 2026, enquête emploi : mesure différente).
- Indice de Gini : 0,25 en 1979, 0,34 en 1991 (IFS).
- Right to Buy : environ 970 000 locataires de logements communaux d'Angleterre ont acheté leur logement entre octobre 1980 et
  mars 1990 (Hansard, 23 juillet 1990).
- British Gas (décembre 1986) : plus de 5 millions de demandes, plus de 2 millions de nouveaux actionnaires (Hansard, déc. 1986).
- Malouines : invasion argentine le 2 avril 1982, reddition le 14 juin, 255 morts britanniques, 649 argentins (IWM, NMRN).
- Grève des mineurs : mars 1984 à mars 1985 ; Orgreave, 18 juin 1984.
- Poll tax : émeute de Trafalgar Square le 31 mars 1990, veille de l'entrée en vigueur en Angleterre et au pays de Galles.
- Chute : défi de Heseltine (14 novembre 1990), retrait le 22 novembre, départ de Downing Street le 28 novembre 1990.
- Élections : 9 juin 1983 (majorité de 144 sièges), 11 juin 1987 (102 sièges, troisième victoire de suite).
- Discours de Bruges, 20 septembre 1988 (Collège d'Europe).
- Employment Rights Act 2025 : sanction royale le 18 décembre 2025 ; le 18 février 2026, fin du seuil de soutien de 40 % pour
  les grèves du secteur public, mandats de grève portés de 6 à 12 mois (BMA, 18 février 2026).
- Livre blanc sur l'eau « A new vision for water », 20 janvier 2026 (GOV.UK, Defra) : Ofwat remplacé par un régulateur unique,
  « la plus grande réforme du secteur depuis la privatisation » (GOV.UK, juillet 2025).
- Article du site : élections locales du 7 mai 2026 (Reform UK plus de 1 400 sièges, Labour plus de 1 100 perdus).
De mémoire (non revérifié en ligne, faits classiques) : « hiver du mécontentement » de 1978-1979 ; victoire du 3 mai 1979 ;
élue cheffe du parti le 11 février 1975 ; privatisation de British Telecom en 1984 et de l'eau en 1989 ; mort le 8 avril 2013,
obsèques solennelles et fêtes dans d'anciennes villes minières ; la plus longue durée continue au pouvoir du XXe siècle ;
date exacte de la photo de Camp David (novembre 1986).
Photos : portrait de Thatcher, 19 septembre 1983 (Rob Bogaerts / Anefo, Nationaal Archief, CC0) ; Thatcher et Reagan à
Camp David, 1986 (Maison-Blanche, domaine public) ; marins du HMS Cardiff sur l'île Pebble, juin 1982 (Ken Griffiths,
CC BY-SA 4.0) ; défilé de soutien aux mineurs, Londres, 1984 (Nick, Bristol, Flickr, CC BY 2.0) ; station satellite de British
Telecom à North Woolwich, novembre 1984 (sludgegulper, Flickr, CC BY-SA 2.0) ; Trafalgar Square, 31 mars 1990 (James Bourne,
CC BY-SA 4.0, 960 px seulement).
"""

FICHE = {
    'slug': 'l-ere-thatcher',
    'surligne': 'rgba(20,50,120,.18)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/royaume-uni', 'pays': 'Royaume-Uni', 'fil': 'L’ère Thatcher',
             'titre_fr': 'L’ère Thatcher · Civilisation anglophone',
             'titre_en': 'The Thatcher Years · Civilisation anglophone',
             'description': ('Fiche express sur l’ère Thatcher (1979-1990) : la rupture avec le consensus d’après-guerre, '
                             'les Malouines, la grève des mineurs, les privatisations et la poll tax. '
                             'En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 30%'},
    'idees': [
        {'img': 'reagan', 'cadre': '50% 22%'},
        {'img': 'malouines', 'cadre': '50% 55%'},
        {'img': 'mineurs', 'cadre': '60% 45%'},
        {'img': 'bt', 'cadre': '55% 50%'},
        {'img': 'polltax', 'cadre': '40% 55%'},
    ],
    'images': {
        'heros': 'images/thatcher-portrait-1983.webp',
        'reagan': 'images/thatcher-reagan-camp-david.webp',
        'malouines': 'images/thatcher-malouines-1982.webp',
        'mineurs': 'images/thatcher-mineurs-londres-1984.webp',
        'bt': 'images/thatcher-british-telecom-1984.webp',
        'polltax': 'images/thatcher-poll-tax-1990.webp',
        'article': '../../../../actualites/en/images/uk-local-elections-2026.webp',
    },
    'mots': [
        ('Thatcherism', 'le thatchérisme'),
        ('the postwar consensus', 'le consensus d’après-guerre'),
        ('monetarism', 'le monétarisme'),
        ('a U-turn', 'un revirement'),
        ('the Iron Lady', 'la Dame de fer'),
        ('a picket line', 'un piquet de grève'),
        ('union power', 'le pouvoir des syndicats'),
        ('to privatise', 'privatiser'),
        ('popular capitalism', 'le capitalisme populaire'),
        ('the Right to Buy', 'le droit d’acheter son logement social'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/uk-local-elections-2026.html',
        'img': 'article',
        'alt': 'Nigel Farage sourit devant des militants de Reform UK qui brandissent des pancartes',
        'meta': 'Royaume-Uni · mai 2026',
        'titre': 'Séisme électoral au Royaume-Uni : Reform UK en tête, Labour en crise',
    },
    'sources': [
        {'org': 'DBT', 'fond': '#e6eef9', 'coul': '#1f4e96',
         'liens': [('https://www.gov.uk/government/statistics/trade-union-statistics-2025/'
                    'trade-union-membership-uk-1995-to-2025-statistical-bulletin',
                    'DBT : Trade union membership, 1995 to 2025')]},
        {'org': 'BMA', 'fond': '#efe6f7', 'coul': '#6b3fa0',
         'liens': [('https://bma.org.uk/news-and-opinion/employment-rights-reform-takes-effect',
                    'BMA : Employment rights reform takes effect')]},
        {'org': 'Defra', 'fond': '#e3f2ec', 'coul': '#16704f',
         'liens': [('https://www.gov.uk/government/publications/a-new-vision-for-water-white-paper',
                    'Defra : A new vision for water, white paper')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'Royaume-Uni · Fiche 03 · à lire en 5 minutes',
        'maj': '8 décembre 2026',
        'titre_h1': 'L’ère<br>Thatcher',
        'intro': ('Margaret Thatcher, première femme à diriger le gouvernement britannique, est Première ministre de 1979 à 1990, '
                  'plus longtemps que quiconque au XXe siècle. Le <strong>thatchérisme</strong> désigne sa politique : '
                  '<strong>moins d’État</strong>, plus de marché, des syndicats affaiblis et un pays fier de sa puissance. '
                  'Admirée par les uns, détestée par les autres, elle a <strong>transformé le pays</strong> plus que tout autre '
                  'dirigeant depuis 1945.'),
        'citation': ('« Faites demi-tour si vous voulez. La dame n’est pas du genre à <span style="white-space:nowrap">'
                     'tourner. »</span>'),
        'citation_src': ('Margaret Thatcher, congrès du Parti conservateur, Brighton, 10 octobre 1980 (« You turn if you want '
                         'to. The lady’s not for turning! », traduit)'),
        'heros_alt': 'Portrait en noir et blanc de Margaret Thatcher, cheveux coiffés en volume, boucles d’oreilles et foulard noué',
        'heros_legende': 'Pays-Bas, 19 septembre 1983 : Margaret Thatcher, réélue trois mois plus tôt avec une large majorité.',
        'heros_credit': 'Photo : Rob Bogaerts / Anefo, Nationaal Archief, CC0',
        'idees': [
            {'annee': '1979', 'repere': '3 mai · Thatcher arrive au pouvoir',
             'titre': 'Thatcher rompt avec le consensus d’après-guerre : moins d’État, plus de marché.',
             'texte': ('Depuis 1945, les deux grands partis partageaient un <strong>consensus</strong> : État-providence, '
                       'entreprises nationalisées, dialogue avec les syndicats. Après les grèves de l’« hiver du mécontentement » '
                       '(1978-1979), Thatcher choisit le <strong>marché</strong> : priorité à l’<strong>inflation</strong>, '
                       'baisse des impôts et des dépenses.'),
             'legende': 'Camp David (États-Unis), 1986 : Margaret Thatcher et Ronald Reagan, deux dirigeants qui font le même choix du marché.',
             'credit': 'Photo : Maison-Blanche, domaine public'},
            {'annee': '1982', 'repere': '14 juin · L’Argentine capitule',
             'titre': 'La guerre des Malouines fait d’une Première ministre impopulaire une cheffe victorieuse.',
             'texte': ('Le 2 avril 1982, l’Argentine envahit les <strong>Malouines</strong>, archipel britannique de l’Atlantique '
                       'Sud. Thatcher envoie une flotte, qui reprend les îles en dix semaines (255 morts britanniques). La '
                       'victoire fait d’elle la <strong>« Dame de fer »</strong> et lui offre un triomphe en 1983.'),
             'legende': 'Île Pebble (Malouines), juin 1982 : des marins du destroyer HMS Cardiff débarqués sur l’île.',
             'credit': 'Photo : Ken Griffiths, CC BY-SA 4.0'},
            {'annee': '1984', 'repere': 'Mars · La grève des mineurs commence',
             'titre': 'La grève des mineurs, perdue après un an, brise la puissance des syndicats.',
             'texte': ('Contre la fermeture de puits, les <strong>mineurs</strong> font grève de mars 1984 à mars 1985. Le '
                       'gouvernement tient bon, la police affronte les <strong>piquets de grève</strong>, et les mineurs '
                       'reprennent le travail sans rien obtenir. De nouvelles lois encadrent les grèves : les '
                       '<strong>syndicats</strong> ne pèseront plus jamais autant.'),
             'legende': 'Londres, 1984 : un défilé de soutien aux grévistes, avec des pancartes « Solidarity with the miners ».',
             'credit': 'Photo : Nick (Bristol), CC BY 2.0'},
            {'annee': '1986', 'repere': 'Déc. · British Gas en Bourse',
             'titre': 'Les privatisations font des Britanniques des actionnaires et des propriétaires.',
             'texte': ('L’État vend ses grandes entreprises : <strong>British Telecom</strong> en 1984, British Gas en 1986, l’eau '
                       'en 1989. C’est le <strong>« capitalisme populaire »</strong> : des millions de particuliers achètent des '
                       'actions, et près d’<strong>un million</strong> de locataires achètent leur logement social.'),
             'legende': 'North Woolwich (Londres), novembre 1984 : la station satellite de British Telecom, l’année de sa privatisation.',
             'credit': 'Photo : sludgegulper, CC BY-SA 2.0'},
            {'annee': '1990', 'repere': '22 nov. · Thatcher se retire',
             'titre': 'Un impôt jugé injuste provoque sa chute, et son héritage divise encore le pays.',
             'texte': ('La <strong>poll tax</strong>, un impôt local du même montant pour chaque adulte, riche ou pauvre, provoque '
                       'une émeute à Londres. Son parti la pousse au départ en novembre 1990. Pour les uns, elle a '
                       '<strong>modernisé</strong> l’économie ; pour les autres, elle a <strong>sacrifié</strong> les régions '
                       'ouvrières.'),
             'legende': 'Londres, Trafalgar Square, 31 mars 1990 : des manifestants contre la poll tax, assis face à des policiers casqués.',
             'credit': 'Photo : James Bourne, CC BY-SA 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'Chômeurs indemnisés', 'grand': '3,2 M',
             'barres': [('Mai 1979', '1,2 M', 1.2, 'e'), ('Nov. 1984', '3,2 M', 3.2, 'r')],
             'texte': ('La lutte contre l’inflation passe par une dure <strong>récession</strong> : le nombre de chômeurs est '
                       'presque <strong>multiplié par trois</strong> en cinq ans.')},
            {'etiquette': 'Hausse des prix sur un an', 'grand': '3,7 %',
             'barres': [('Mai 1980', '21,9 %', 21.9, 'e'), ('Mai 1983', '3,7 %', 3.7, 'r')],
             'texte': ('Le <strong>monétarisme</strong>, qui freine la création de monnaie, fait tomber l’inflation en trois ans : '
                       'c’est la grande <strong>victoire</strong> dont se réclame Thatcher.')},
            {'etiquette': 'Syndiqués, en millions', 'grand': '6,6 M',
             'barres': [('En 1979', '13,2 M', 13.2, 'e'), ('En 2025', '6,6 M', 6.6, 'r')],
             'texte': ('Les syndicats ont perdu <strong>la moitié</strong> de leurs membres depuis leur sommet de 1979 : la chute '
                       'commence dans les <strong>années 1980</strong>.')},
            {'etiquette': 'Inégalités de revenus (indice de Gini)', 'grand': '0,34',
             'barres': [('En 1979', '0,25', 0.25, 'e'), ('En 1991', '0,34', 0.34, 'r')],
             'texte': ('Plus l’indice est proche de 1, plus le pays est <strong>inégalitaire</strong> : les écarts de revenus '
                       'se creusent fortement pendant les <strong>années Thatcher</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : quand le thatchérisme s’impose, et quand il est contesté',
        'sens': {'v': '▲ Le thatchérisme s’impose', 'r': '▼ Le thatchérisme contesté'},
        'dates': [
            {'date': '8 avr. 2013', 'sens': 'r', 'titre': 'La mort de Thatcher',
             'texte': ('Obsèques <strong>solennelles</strong> à Londres, fêtes dans d’anciennes villes minières : sa mort montre un '
                       'pays toujours <strong>divisé</strong> sur son héritage.')},
            {'date': '20 sept. 1988', 'sens': 'v', 'titre': 'Le discours de Bruges',
             'texte': ('Thatcher refuse qu’un <strong>super-État européen</strong> reprenne les pouvoirs que son gouvernement a '
                       'retirés à l’État britannique.')},
            {'date': '11 juin 1987', 'sens': 'v', 'titre': 'Une troisième victoire',
             'texte': ('Les conservateurs gagnent une <strong>troisième élection</strong> de suite, avec 102 sièges de majorité : '
                       'les privatisations continuent.')},
            {'date': '9 juin 1983', 'sens': 'v', 'titre': 'Le triomphe électoral',
             'texte': ('Portée par la victoire des Malouines et une gauche divisée, Thatcher obtient une majorité de '
                       '<strong>144 sièges</strong>, la plus large depuis 1945.')},
            {'date': '11 févr. 1975', 'sens': 'v', 'titre': 'Cheffe des conservateurs',
             'texte': ('Thatcher devient la première <strong>femme</strong> à diriger un grand parti britannique, avec un '
                       'programme de rupture.')},
        ],
        'article_resume': ('Le 7 mai 2026, <strong>Reform UK</strong> conquiert plus de 1 400 sièges de conseillers locaux en '
                           'Angleterre ; le <strong>Labour</strong> en perd plus de 1 100, et Keir Starmer entre dans une crise '
                           'de leadership.'),
        'sources': [
            {'date': '28 mai 2026',
             'texte': ('Les syndicats regagnent du terrain : <strong>6,6 millions</strong> de salariés syndiqués en 2025, soit '
                       '<strong>22,4 %</strong>, 192 000 de plus en un an.')},
            {'date': '18 févr. 2026',
             'texte': ('La loi sur les droits des salariés supprime le <strong>seuil de 40 %</strong> pour les grèves du secteur '
                       'public et porte les <strong>mandats de grève</strong> de 6 à 12 mois.')},
            {'date': '20 janv. 2026',
             'texte': ('Le livre blanc sur l’<strong>eau</strong>, privatisée en 1989, prévoit de remplacer Ofwat par un '
                       '<strong>régulateur unique</strong> : la plus grande réforme depuis la privatisation.')},
        ],
    },
    'en': {
        'ligne': 'United Kingdom · Fiche 03 · 5-minute read',
        'maj': '8 December 2026',
        'titre_h1': 'The Thatcher<br>Years',
        'intro': ('Margaret Thatcher, the first woman to lead a British government, was Prime Minister from 1979 to 1990, longer '
                  'than anyone else in the 20th century. <strong>Thatcherism</strong> means her policies: <strong>less '
                  'state</strong>, more market, weaker unions and a country proud of its power. Admired by some and hated by '
                  'others, she <strong>transformed the country</strong> more than any other leader since 1945.'),
        'citation': ('“You turn if you want to. The lady’s not for <span style="white-space:nowrap">turning!”</span>'),
        'citation_src': 'Margaret Thatcher, Conservative Party Conference, Brighton, 10 October 1980',
        'heros_alt': 'Black and white portrait of Margaret Thatcher, with styled hair, earrings and a knotted scarf',
        'heros_legende': 'The Netherlands, 19 September 1983: Margaret Thatcher, re-elected three months earlier with a large majority.',
        'heros_credit': 'Photo: Rob Bogaerts / Anefo, Nationaal Archief, CC0',
        'idees': [
            {'annee': '1979', 'repere': '3 May · Thatcher comes to power',
             'titre': 'Thatcher broke with the postwar consensus: less state, more market.',
             'texte': ('Since 1945, the two main parties had shared a <strong>consensus</strong>: a welfare state, nationalised '
                       'industries and talks with the unions. After the “Winter of Discontent”, a wave of strikes in 1978-79, '
                       'Thatcher chose the <strong>market</strong>: fighting <strong>inflation</strong> first, cutting taxes '
                       'and spending.'),
             'legende': 'Camp David, United States, 1986: Margaret Thatcher and Ronald Reagan, two leaders who made the same choice of the market.',
             'credit': 'Photo: The White House, public domain'},
            {'annee': '1982', 'repere': '14 June · Argentina surrenders',
             'titre': 'The Falklands War turned an unpopular Prime Minister into a victorious leader.',
             'texte': ('On 2 April 1982, Argentina invaded the <strong>Falkland Islands</strong>, a British territory in the South '
                       'Atlantic. Thatcher sent a task force: within ten weeks the islands were retaken, at the cost of 255 '
                       'British lives. Victory made her the <strong>“Iron Lady”</strong> and won her a landslide in 1983.'),
             'legende': 'Pebble Island, Falklands, June 1982: sailors from the destroyer HMS Cardiff ashore on the island.',
             'credit': 'Photo: Ken Griffiths, CC BY-SA 4.0'},
            {'annee': '1984', 'repere': 'March · The miners’ strike begins',
             'titre': 'The miners’ strike, lost after a year, broke the power of the unions.',
             'texte': ('To fight pit closures, the <strong>miners</strong> went on strike from March 1984 to March 1985. The '
                       'government held firm, police clashed with <strong>picket lines</strong>, and the miners went back to '
                       'work with nothing. New laws curbed strikes: the <strong>unions</strong> would never be as strong '
                       'again.'),
             'legende': 'London, 1984: a march in support of the strikers, with “Solidarity with the miners” placards.',
             'credit': 'Photo: Nick (Bristol), CC BY 2.0'},
            {'annee': '1986', 'repere': 'Dec · British Gas floated',
             'titre': 'Privatisation turned Britons into shareholders and homeowners.',
             'texte': ('The state sold off its big companies: <strong>British Telecom</strong> in 1984, British Gas in 1986, '
                       'water in 1989. This was <strong>“popular capitalism”</strong>: millions of ordinary people bought '
                       'shares, and nearly <strong>a million</strong> tenants bought their council homes.'),
             'legende': 'North Woolwich, London, November 1984: British Telecom’s satellite station, in the year of its privatisation.',
             'credit': 'Photo: sludgegulper, CC BY-SA 2.0'},
            {'annee': '1990', 'repere': '22 Nov · Thatcher steps down',
             'titre': 'A tax seen as unfair brought her down, and her legacy still divides the country.',
             'texte': ('The <strong>poll tax</strong>, a local tax of the same amount for every adult, rich or poor, sparked a '
                       'riot in London. Her party forced her out in November 1990. To some, she <strong>modernised</strong> '
                       'the economy; to others, she <strong>sacrificed</strong> working-class regions.'),
             'legende': 'London, Trafalgar Square, 31 March 1990: poll tax protesters sitting in front of police in riot helmets.',
             'credit': 'Photo: James Bourne, CC BY-SA 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'People claiming unemployment benefit', 'grand': '3.2 m',
             'barres': [('May 1979', '1.2 m', 1.2, 'e'), ('Nov 1984', '3.2 m', 3.2, 'r')],
             'texte': ('The fight against inflation came with a harsh <strong>recession</strong>: the number of unemployed '
                       'nearly <strong>tripled</strong> in five years.')},
            {'etiquette': 'Rise in prices over a year', 'grand': '3.7%',
             'barres': [('May 1980', '21.9%', 21.9, 'e'), ('May 1983', '3.7%', 3.7, 'r')],
             'texte': ('<strong>Monetarism</strong>, which slows the growth of money, brought inflation down in three years: the '
                       'great <strong>victory</strong> Thatcher claimed.')},
            {'etiquette': 'Union members, in millions', 'grand': '6.6 m',
             'barres': [('In 1979', '13.2 m', 13.2, 'e'), ('In 2025', '6.6 m', 6.6, 'r')],
             'texte': ('Unions have lost <strong>half</strong> of their members since their 1979 peak: the fall began in the '
                       '<strong>1980s</strong>.')},
            {'etiquette': 'Income inequality (Gini index)', 'grand': '0.34',
             'barres': [('In 1979', '0.25', 0.25, 'e'), ('In 1991', '0.34', 0.34, 'r')],
             'texte': ('The closer the index is to 1, the more <strong>unequal</strong> the country: income gaps widened sharply '
                       'in the <strong>Thatcher years</strong>.')},
        ],
        'dates_s': 'the most recent first: when Thatcherism wins, and when it is challenged',
        'sens': {'v': '▲ Thatcherism wins', 'r': '▼ Thatcherism challenged'},
        'dates': [
            {'date': '8 Apr 2013', 'sens': 'r', 'titre': 'Thatcher’s death',
             'texte': ('A <strong>ceremonial</strong> funeral in London, street parties in former mining towns: her death shows '
                       'a country still <strong>divided</strong> over her legacy.')},
            {'date': '20 Sept 1988', 'sens': 'v', 'titre': 'The Bruges speech',
             'texte': ('Thatcher rejects a <strong>European superstate</strong> taking back the powers her government had taken '
                       'away from the British state.')},
            {'date': '11 June 1987', 'sens': 'v', 'titre': 'A third victory',
             'texte': ('The Conservatives win a <strong>third election</strong> in a row, with a majority of 102 seats: '
                       'privatisation goes on.')},
            {'date': '9 June 1983', 'sens': 'v', 'titre': 'The landslide',
             'texte': ('Carried by the Falklands victory and a divided left, Thatcher wins a majority of <strong>144 '
                       'seats</strong>, the largest since 1945.')},
            {'date': '11 Feb 1975', 'sens': 'v', 'titre': 'Leader of the Conservatives',
             'texte': ('Thatcher becomes the first <strong>woman</strong> to lead a major British party, with a programme of '
                       'radical change.')},
        ],
        'article_resume': ('On 7 May 2026, <strong>Reform UK</strong> won more than 1,400 local council seats in England; '
                           '<strong>Labour</strong> lost more than 1,100, and Keir Starmer faced a leadership crisis.'),
        'sources': [
            {'date': '28 May 2026',
             'texte': ('Unions are winning back ground: <strong>6.6 million</strong> employees were union members in 2025, or '
                       '<strong>22.4%</strong>, up 192,000 in a year.')},
            {'date': '18 Feb 2026',
             'texte': ('The Employment Rights Act scraps the <strong>40% threshold</strong> for public sector strikes and extends '
                       '<strong>strike mandates</strong> from 6 to 12 months.')},
            {'date': '20 Jan 2026',
             'texte': ('The white paper on <strong>water</strong>, privatised in 1989, plans to replace Ofwat with a <strong>single '
                       'regulator</strong>: the biggest reform since privatisation.')},
        ],
    },
}
