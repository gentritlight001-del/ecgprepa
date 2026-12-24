"""Fiche express États-Unis n° 35 : le capitalisme et Wall Street (décembre 2026).

Faite à la demande du propriétaire (« fiche 35 »), le 10 décembre 2026, et mise en ligne directement comme les fiches 03 à 34.
Première fiche du thème « Économie, numérique, climat ».
Périmètre : la place de la Bourse dans le modèle américain (financement par les marchés, primauté de l'actionnaire, épargne
retraite placée en actions, sauvetages publics, inégalités de patrimoine). Ne reprend pas la crise de 1929 ni la discipline de la
finance par le New Deal (fiche 04), la date de la crise des subprimes (15 septembre 2008, fiche 17), la part du patrimoine des
ménages (fiche 18) ; laisse les droits de douane (36), la dette publique (37) et les géants du numérique (38) aux fiches suivantes.

Faits vérifiés le 10 décembre 2026 (recherche web, pages lues) :
- Calvin Coolidge, discours à l'American Society of Newspaper Editors, Washington, 17 janvier 1925 : « After all, the chief
  business of the American people is business. » (Calvin Coolidge Presidential Foundation, texte intégral).
- Accord de Buttonwood signé par 24 courtiers le 17 mai 1792 ; New York Stock & Exchange Board créé le 8 mars 1817 (NYSE).
- SIFMA, 2026 Capital Markets Fact Book (19 août 2026) : les États-Unis font 43,7 % de la capitalisation boursière mondiale en
  2025 (68 900 milliards de dollars sur 157 800), 4,4 fois la Chine ; actions et obligations assurent 81,2 % du financement des
  entreprises non financières.
- Federal Reserve, Distributional Financial Accounts (mise à jour du 18 septembre 2026, fichier téléchargé) : actions et parts de
  fonds détenues par les ménages au 2e trimestre 2026, 1 % les plus riches 50,9 %, 10 % les plus riches 88,1 %, moitié la moins
  riche 0,6 % ; 1 % les plus riches 42,8 % au 3e trimestre 1989.
- Gallup (page mise à jour le 5 mai 2025) : 62 % des Américains possèdent des actions en 2025 ; 62 % en 2007 ; 52 % en 2013.
  (Une enquête d'avril 2026 donnerait 58 %, d'après des sites qui la citent : non lue chez Gallup.)
- Business Roundtable, 19 août 2019 : 181 patrons signent une déclaration sur la raison d'être de l'entreprise qui s'éloigne de la
  « primauté de l'actionnaire ».
- PBS NewsHour, 12 août 2026 : Scott Bessent déclare finie l'économie « en K » ; des économistes répondent que la hausse de la
  Bourse profite surtout aux hauts revenus.
- Revenue Act signé par Jimmy Carter le 6 novembre 1978, qui crée la section 401(k) du code des impôts.
- Emergency Economic Stabilization Act signé le 3 octobre 2008 (700 milliards de dollars) ; Gramm-Leach-Bliley Act signé le
  12 novembre 1999, qui abroge une grande partie de la loi Glass-Steagall de 1933 (son rôle dans la crise de 2008 est discuté :
  la fiche ne dit pas qu'il l'a causée).
- Occupy Wall Street : début le 17 septembre 2011, parc Zuccotti évacué le 15 novembre 2011.
- Rachats d'actions du S&P 500 : 942,5 milliards de dollars en 2024 (record annuel) ; 1 020 milliards sur les douze mois à fin
  septembre 2025 (communiqué de S&P Dow Jones Indices du 18 décembre 2025, lu par ses reprises : le site de S&P refuse les
  requêtes automatiques).
De mémoire (non revérifié en ligne) : article de Milton Friedman dans le New York Times Magazine du 13 septembre 1970 ; règle 10b-18
de la SEC (17 novembre 1982) qui facilite les rachats d'actions (vue dans une recherche, non citée) ; les entreprises européennes
se financent davantage auprès des banques ; le 401(k) remplace peu à peu les pensions garanties par l'employeur ; Silicon Valley
Bank, 16e banque du pays, fermée le 10 mars 2023, dépôts garantis par l'État ; GameStop, 28 janvier 2021 ; loi Dodd-Frank signée
le 21 juillet 2010 ; loi Sarbanes-Oxley signée le 30 juillet 2002 après Enron ; « lundi noir » du 19 octobre 1987, Dow Jones
−22,6 %.
Photos (Wikimedia Commons) : façade de la Bourse de New York avec un drapeau, 21 septembre 2012 (Balon Greyjoy, CC0) ; Wall Street
vers 1902, gravure d'un livre (Internet Archive Book Images, domaine public) ; Milton Friedman, 1976 (UPI, domaine public) ; tour
du Nasdaq à Times Square, 19 septembre 2021 (Ajay Suresh, CC BY 2.0) ; siège de Lehman Brothers, 12 août 2007 (David Shankbone,
CC BY-SA 3.0) ; parc Zuccotti, 9 octobre 2011 (Phineas Azcuy, compte Flickr hardtopeel, CC BY-SA 2.0).
"""

REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py wallstreet "
              "(ne pas régénérer l'ancienne version).")

FICHE = {
    'slug': 'le-capitalisme-et-wall-street',
    'surligne': 'rgba(60,200,90,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Wall Street',
             'titre_fr': 'Le capitalisme et Wall Street · Civilisation anglophone',
             'titre_en': 'Capitalism and Wall Street · Civilisation anglophone',
             'description': ('Fiche express sur le capitalisme américain et Wall Street : la Bourse au cœur du modèle, '
                             'l’actionnaire roi, la retraite placée en actions, les sauvetages de 2008 et les inégalités. En '
                             'anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 50%'},
    'idees': [
        {'img': 'rue1902', 'cadre': '50% 40%'},
        {'img': 'friedman', 'cadre': '50% 35%'},
        {'img': 'nasdaq', 'cadre': '40% 50%'},
        {'img': 'lehman', 'cadre': '50% 50%'},
        {'img': 'occupy', 'cadre': '35% 55%'},
    ],
    'images': {
        'heros': 'images/wall-heros.webp',
        'rue1902': 'images/wall-1902.webp',
        'friedman': 'images/wall-friedman.webp',
        'nasdaq': 'images/wall-nasdaq.webp',
        'lehman': 'images/wall-lehman.webp',
        'occupy': 'images/wall-occupy.webp',
        'article': '../../../../actualites/en/images/spacex-ipo-bourse-2026.webp',
    },
    'mots': [
        ('a share', 'une action'),
        ('a shareholder', 'un actionnaire'),
        ('the stock exchange', 'la Bourse'),
        ('a bull market', 'un marché haussier'),
        ('a stock market crash', 'un krach boursier'),
        ('a stock buyback', 'un rachat d’actions'),
        ('a retirement account', 'un compte d’épargne retraite'),
        ('deregulation', 'la déréglementation'),
        ('too big to fail', 'trop gros pour faire faillite'),
        ('Main Street', 'l’économie réelle, les Américains ordinaires'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/spacex-ipo-bourse-2026.html',
        'img': 'article',
        'alt': 'Le logo SpaceX sur la façade blanche d’un bâtiment, sous un ciel bleu',
        'meta': 'États-Unis · mai 2026',
        'titre': 'SpaceX entre en Bourse : la plus grande IPO de l’histoire du capitalisme américain',
    },
    'sources': [
        {'org': 'Federal Reserve', 'fond': '#e8eef8', 'coul': '#1f4e96',
         'liens': [('https://www.federalreserve.gov/releases/z1/dataviz/dfa/distribute/table/',
                    'Federal Reserve: who owns U.S. wealth')]},
        {'org': 'SIFMA', 'fond': '#e6f3ec', 'coul': '#1f6b4a',
         'liens': [('https://www.sifma.org/news/blog/2026-capital-markets-fact-book-key-findings',
                    'SIFMA: 2026 Capital Markets Fact Book')]},
        {'org': 'PBS', 'fond': '#efe8f6', 'coul': '#5b3a8c',
         'liens': [('https://www.pbs.org/newshour/economy/bessent-said-the-k-shaped-economy-is-over-heres-what-financial-experts-say',
                    'PBS: is the K-shaped economy over?')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 35 · à lire en 5 minutes',
        'maj': '10 décembre 2026',
        'titre_h1': 'Le capitalisme et Wall Street',
        'h1_taille': 68,
        'intro': ('Wall Street, une petite rue du sud de Manhattan, a donné son nom à toute la <strong>finance '
                  'américaine</strong>. Aux États-Unis, les entreprises trouvent leur argent sur les marchés et les ménages '
                  'placent leur épargne en <strong>actions</strong> : la Bourse est au centre de la vie économique. Admirée '
                  'comme le moteur de la prospérité, elle est aussi accusée d’enrichir une <strong>minorité</strong> et de '
                  'faire payer ses crises à tout le pays.'),
        'citation': ('« Après tout, l’affaire principale du peuple américain, ce sont les '
                     '<span style="white-space:nowrap">affaires. »</span>'),
        'citation_src': ('Calvin Coolidge, président des États-Unis, discours aux directeurs de journaux, Washington, '
                         '17 janvier 1925 (traduit)'),
        'heros_alt': ('La façade à colonnes de la Bourse de New York, couverte d’un immense drapeau américain'),
        'heros_legende': ('New York, 21 septembre 2012 : un immense drapeau américain couvre la façade de la Bourse de New '
                          'York, sur Wall Street.'),
        'heros_credit': 'Photo : Balon Greyjoy, CC0, via Wikimedia Commons',
        'idees': [
            {'annee': '1792', 'repere': '17 mai · L’accord du platane',
             'titre': 'Wall Street naît presque avec le pays : le marché est au cœur du modèle américain.',
             'texte': ('En 1792, vingt-quatre courtiers fixent sous un platane les règles du commerce des titres : c’est '
                       'l’ancêtre de la <strong>Bourse de New York</strong>. Aujourd’hui encore, les entreprises américaines '
                       'se financent d’abord sur les <strong>marchés</strong>, quand celles d’Europe passent surtout par les '
                       '<strong>banques</strong>.'),
             'legende': ('New York, vers 1902 : Wall Street pavoisée, avec au fond le clocher de l’église de la Trinité ; '
                         'gravure tirée d’un livre de l’époque.'),
             'credit': 'Image : Internet Archive Book Images, domaine public, via Wikimedia Commons'},
            {'annee': '1970', 'repere': '13 septembre · La doctrine Friedman',
             'titre': 'L’entreprise américaine sert d’abord ses actionnaires.',
             'texte': ('Pour l’économiste <strong>Milton Friedman</strong>, la seule responsabilité sociale d’une entreprise '
                       'est d’augmenter ses <strong>profits</strong>. L’idée s’impose dans les années 1980 : les dirigeants '
                       'sont jugés sur le <strong>cours de l’action</strong>. En 2019, 181 grands patrons promettent de servir '
                       'aussi salariés et clients ; beaucoup y voient une promesse surtout symbolique.'),
             'legende': '1976 : l’économiste Milton Friedman, l’année de son prix Nobel d’économie.',
             'credit': 'Photo : UPI, domaine public, via Wikimedia Commons'},
            {'annee': '1978', 'repere': '6 novembre · Naissance du 401(k)',
             'titre': 'Les Américains sont un peuple d’actionnaires : leur retraite dépend de la Bourse.',
             'texte': ('Une loi fiscale crée le <strong>401(k)</strong>, un compte d’épargne retraite que le salarié alimente '
                       'et place lui-même. Il remplace peu à peu les pensions garanties par l’employeur : la retraite de '
                       'millions d’Américains suit désormais les hauts et les bas de <strong>Wall Street</strong>, et un krach '
                       'peut effacer des années d’<strong>épargne</strong>.'),
             'legende': ('New York, 19 septembre 2021 : la tour du Nasdaq, la Bourse des valeurs technologiques, à Times '
                         'Square.'),
             'credit': 'Photo : Ajay Suresh, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2008', 'repere': '3 octobre · Le plan de sauvetage',
             'titre': 'Quand la finance s’effondre, c’est l’État qui la sauve.',
             'texte': ('En 1999, une loi lève la séparation entre banques de dépôt et <strong>banques d’affaires</strong>, '
                       'héritée de 1933. En 2008, après la faillite de Lehman Brothers, le Congrès vote <strong>700 milliards '
                       'de dollars</strong> pour sauver des banques « <strong>trop grosses pour faire faillite</strong> » : les '
                       'profits restent privés, les pertes deviennent publiques.'),
             'legende': ('New York, 12 août 2007 : le siège de la banque Lehman Brothers, près de Times Square, un an avant '
                         'sa faillite.'),
             'credit': 'Photo : David Shankbone, CC BY-SA 3.0, via Wikimedia Commons'},
            {'annee': '2011', 'repere': '17 septembre · Occupy Wall Street',
             'titre': 'La Bourse enrichit surtout les plus riches : Wall Street est devenue le symbole des inégalités.',
             'texte': ('Des manifestants campent deux mois près de Wall Street au cri de « <strong>Nous sommes les '
                       '99 %</strong> ». Le mouvement s’éteint, mais son slogan reste : les plus riches possèdent l’essentiel '
                       'des <strong>actions</strong>, si bien que chaque record de la Bourse creuse l’écart avec ceux qui '
                       'n’ont que leur <strong>salaire</strong>.'),
             'legende': ('New York, 9 octobre 2011 : dans le parc Zuccotti, une manifestante tient une pancarte « We are the '
                         '99 % » (« Nous sommes les 99 % »).'),
             'credit': 'Photo : Phineas Azcuy, CC BY-SA 2.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Part des États-Unis dans la valeur de toutes les Bourses du monde (2025)', 'grand': '43,7 %',
             'barres': [('États-Unis', '43,7 %', 43.7, 'r'), ('Chine', '≈ 10 %', 9.9, 'e')],
             'texte': ('La Bourse américaine pèse <strong>4,4 fois</strong> celle de la Chine, la <strong>deuxième</strong> '
                       'du monde.')},
            {'etiquette': 'Américains qui possèdent des actions, en direct ou par un plan d’épargne', 'grand': '62 %',
             'barres': [('2007', '62 %', 62, 'e'), ('2013', '52 %', 52, 'e'), ('2025', '62 %', 62, 'r')],
             'texte': ('La crise de 2008 avait fait fuir les <strong>petits épargnants</strong> ; ils sont revenus avec la '
                       '<strong>hausse</strong> des marchés.')},
            {'etiquette': 'Part des actions et des fonds détenus en direct par les ménages (2026)', 'grand': '50,9 %',
             'barres': [('Les 1 % les plus riches', '50,9 %', 50.9, 'r'), ('La moitié la moins riche', '0,6 %', 0.6, 'e')],
             'texte': ('En 1989, les 1 % en détenaient <strong>42,8 %</strong> : la <strong>concentration</strong> '
                       'augmente.')},
            {'etiquette': 'Rachats de leurs propres actions par les 500 plus grandes entreprises cotées, sur un an',
             'grand': '1\u00a0020 Md$',
             'barres': [('2024', '942 Md$', 942.5, 'e'), ('Fin septembre 2025', '1\u00a0020 Md$', 1020, 'r')],
             'texte': ('Un <strong>record</strong> : racheter ses actions fait monter leur cours, au profit des '
                       '<strong>actionnaires</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : l’État encadre-t-il la finance ?',
        'sens': {'v': '▲ L’État encadre la finance', 'r': '▼ La finance s’emballe ou chute'},
        'dates': [
            {'date': '10 mars 2023', 'sens': 'r', 'titre': 'La faillite de Silicon Valley Bank',
             'texte': ('Une grande banque de la tech s’effondre en deux jours ; l’État garantit tous ses '
                       '<strong>dépôts</strong> pour éviter la panique.')},
            {'date': '28 janv. 2021', 'sens': 'r', 'titre': 'La fièvre GameStop',
             'texte': ('Des petits porteurs réunis sur Reddit font flamber l’action d’un vendeur de jeux vidéo et piègent '
                       'des <strong>fonds spéculatifs</strong>.')},
            {'date': '21 juil. 2010', 'sens': 'v', 'titre': 'La loi Dodd-Frank',
             'texte': ('Obama signe la plus grande réforme de la finance depuis les années 1930 : contrôles renforcés et '
                       'protection des <strong>consommateurs</strong>.')},
            {'date': '30 juil. 2002', 'sens': 'v', 'titre': 'La loi Sarbanes-Oxley',
             'texte': ('Après la faillite frauduleuse d’<strong>Enron</strong>, les patrons doivent certifier eux-mêmes '
                       'les comptes de leur entreprise.')},
            {'date': '19 oct. 1987', 'sens': 'r', 'titre': 'Le « lundi noir »',
             'texte': ('Le Dow Jones perd <strong>22,6 %</strong> en une seule journée, sa pire chute de '
                       'l’histoire.')},
        ],
        'article_resume': ('Le 20 mai 2026, <strong>SpaceX</strong> annonce son entrée en Bourse sur le Nasdaq, valorisée '
                           'jusqu’à 2 000 milliards de dollars, malgré plus de 37 milliards de <strong>pertes</strong> '
                           'cumulées.'),
        'sources': [
            {'date': '18 sept. 2026',
             'texte': ('Les <strong>1 % les plus riches</strong> détiennent la moitié des actions des ménages ; la moitié '
                       'la moins riche, 0,6 %.')},
            {'date': '19 août 2026',
             'texte': ('Actions et obligations assurent <strong>81 %</strong> du financement des entreprises '
                       'américaines.')},
            {'date': '12 août 2026',
             'texte': ('Selon des économistes, la hausse de la Bourse profite surtout aux <strong>hauts revenus</strong>, '
                       'malgré l’optimisme du gouvernement.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 35 · 5-minute read',
        'maj': '10 December 2026',
        'titre_h1': 'Capitalism and Wall Street',
        'h1_taille': 68,
        'intro': ('Wall Street, a narrow street in Lower Manhattan, has given its name to all of <strong>American '
                  'finance</strong>. In the United States, companies raise money on the markets and households invest '
                  'their savings in <strong>stocks</strong>: the stock exchange sits at the centre of economic life. '
                  'Admired as the engine of prosperity, it is also accused of enriching a <strong>few</strong> and of making '
                  'the whole country pay for its crises.'),
        'citation': ('“After all, the chief business of the American people is '
                     '<span style="white-space:nowrap">business.”</span>'),
        'citation_src': ('Calvin Coolidge, President of the United States, address to the American Society of Newspaper '
                         'Editors, Washington, 17 January 1925'),
        'heros_alt': ('The columned facade of the New York Stock Exchange, covered by a huge American flag'),
        'heros_legende': ('New York, 21 September 2012: a huge American flag covers the facade of the New York Stock '
                          'Exchange, on Wall Street.'),
        'heros_credit': 'Photo: Balon Greyjoy, CC0, via Wikimedia Commons',
        'idees': [
            {'annee': '1792', 'repere': '17 May · The Buttonwood Agreement',
             'titre': 'Wall Street was born almost with the nation: the market is at the heart of the American model.',
             'texte': ('In 1792, twenty-four brokers set the rules for trading securities under a buttonwood tree: the '
                       'forerunner of the <strong>New York Stock Exchange</strong>. Today, American companies still raise '
                       'money mainly on the <strong>markets</strong>, while European firms rely mostly on '
                       '<strong>banks</strong>.'),
             'legende': ('New York, around 1902: Wall Street decked with flags, with the steeple of Trinity Church in the '
                         'background; an engraving from a book of the time.'),
             'credit': 'Image: Internet Archive Book Images, public domain, via Wikimedia Commons'},
            {'annee': '1970', 'repere': '13 September · The Friedman doctrine',
             'titre': 'American companies serve their shareholders first.',
             'texte': ('For the economist <strong>Milton Friedman</strong>, the only social responsibility of business is to '
                       'increase its <strong>profits</strong>. The idea took hold in the 1980s: executives are judged on the '
                       '<strong>share price</strong>. In 2019, 181 top CEOs pledged to serve workers and customers too; many '
                       'saw it as a largely symbolic promise.'),
             'legende': '1976: the economist Milton Friedman, the year of his Nobel Prize in economics.',
             'credit': 'Photo: UPI, public domain, via Wikimedia Commons'},
            {'annee': '1978', 'repere': '6 November · The 401(k) is born',
             'titre': 'Americans are a nation of shareholders: their retirement depends on the stock market.',
             'texte': ('A tax law created the <strong>401(k)</strong>, a retirement account that employees pay into and '
                       'invest themselves. It has gradually replaced pensions guaranteed by the employer: the retirement of '
                       'millions of Americans now follows the ups and downs of <strong>Wall Street</strong>, and a crash can '
                       'wipe out years of <strong>savings</strong>.'),
             'legende': ('New York, 19 September 2021: the Nasdaq tower, home of the tech stock exchange, in Times '
                         'Square.'),
             'credit': 'Photo: Ajay Suresh, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2008', 'repere': '3 October · The bailout',
             'titre': 'When finance collapses, the state comes to the rescue.',
             'texte': ('In 1999, a law lifted the wall between deposit banks and <strong>investment banks</strong> dating '
                       'from 1933. In 2008, after the collapse of Lehman Brothers, Congress voted <strong>$700 '
                       'billion</strong> to rescue banks deemed “<strong>too big to fail</strong>”: profits stay private, '
                       'losses become public.'),
             'legende': ('New York, 12 August 2007: the headquarters of Lehman Brothers, near Times Square, a year before '
                         'the bank went bust.'),
             'credit': 'Photo: David Shankbone, CC BY-SA 3.0, via Wikimedia Commons'},
            {'annee': '2011', 'repere': '17 September · Occupy Wall Street',
             'titre': 'The stock market mostly enriches the rich: Wall Street has become the symbol of inequality.',
             'texte': ('Protesters camped for two months near Wall Street, chanting “<strong>We are the 99%</strong>”. The '
                       'movement faded, but its slogan stuck: the richest own most <strong>stocks</strong>, so every market '
                       'record widens the gap with those who only have their <strong>wages</strong>.'),
             'legende': ('New York, 9 October 2011: in Zuccotti Park, a protester holds a sign reading “We are the '
                         '99%”.'),
             'credit': 'Photo: Phineas Azcuy, CC BY-SA 2.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'U.S. share of the value of all the world’s stock markets (2025)', 'grand': '43.7%',
             'barres': [('United States', '43.7%', 43.7, 'r'), ('China', '≈ 10%', 9.9, 'e')],
             'texte': ('The U.S. market is <strong>4.4 times</strong> the size of China’s, the world’s '
                       '<strong>second-largest</strong>.')},
            {'etiquette': 'Americans who own stock, directly or through a savings plan', 'grand': '62%',
             'barres': [('2007', '62%', 62, 'e'), ('2013', '52%', 52, 'e'), ('2025', '62%', 62, 'r')],
             'texte': ('The 2008 crisis drove <strong>small savers</strong> away; they came back as markets '
                       '<strong>rose</strong>.')},
            {'etiquette': 'Share of stocks and funds held directly by households (2026)', 'grand': '50.9%',
             'barres': [('The richest 1%', '50.9%', 50.9, 'r'), ('The bottom half', '0.6%', 0.6, 'e')],
             'texte': ('In 1989, the top 1% held <strong>42.8%</strong>: <strong>concentration</strong> keeps rising.')},
            {'etiquette': 'Share buybacks by the 500 largest listed companies, over twelve months', 'grand': '$1.02tn',
             'barres': [('2024', '$942bn', 942.5, 'e'), ('To end of Sept. 2025', '$1,020bn', 1020, 'r')],
             'texte': ('A <strong>record</strong>: buying back shares pushes up their price, to the benefit of '
                       '<strong>shareholders</strong>.')},
        ],
        'dates_s': 'most recent first: does the state rein in finance?',
        'sens': {'v': '▲ The state reins in finance', 'r': '▼ Finance runs wild or crashes'},
        'dates': [
            {'date': '10 Mar 2023', 'sens': 'r', 'titre': 'Silicon Valley Bank collapses',
             'texte': ('A major tech lender fell in two days; the government guaranteed all its <strong>deposits</strong> to '
                       'stop a panic.')},
            {'date': '28 Jan 2021', 'sens': 'r', 'titre': 'The GameStop frenzy',
             'texte': ('Small investors gathered on Reddit sent a video game retailer’s stock soaring and trapped '
                       '<strong>hedge funds</strong>.')},
            {'date': '21 July 2010', 'sens': 'v', 'titre': 'The Dodd-Frank Act',
             'texte': ('Obama signed the biggest overhaul of finance since the 1930s: tighter oversight and '
                       '<strong>consumer</strong> protection.')},
            {'date': '30 July 2002', 'sens': 'v', 'titre': 'The Sarbanes-Oxley Act',
             'texte': ('After the fraudulent collapse of <strong>Enron</strong>, CEOs must personally certify their '
                       'company’s accounts.')},
            {'date': '19 Oct 1987', 'sens': 'r', 'titre': '“Black Monday”',
             'texte': ('The Dow Jones lost <strong>22.6%</strong> in a single day, its worst fall ever.')},
        ],
        'article_resume': ('On 20 May 2026, <strong>SpaceX</strong> announced its listing on the Nasdaq, valued at up to $2 '
                           'trillion, despite more than $37 billion in accumulated <strong>losses</strong>.'),
        'sources': [
            {'date': '18 Sept 2026',
             'texte': ('The <strong>richest 1%</strong> hold half of households’ stocks; the bottom half, 0.6%.')},
            {'date': '19 Aug 2026',
             'texte': ('Stocks and bonds provide <strong>81%</strong> of the financing of American companies.')},
            {'date': '12 Aug 2026',
             'texte': ('Economists say rising stock prices mostly benefit <strong>high earners</strong>, despite the '
                       'government’s optimism.')},
        ],
    },
}
