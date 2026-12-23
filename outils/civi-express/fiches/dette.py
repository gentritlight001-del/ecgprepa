"""Fiche express États-Unis n° 37 : la dette publique (décembre 2026).

Faite à la demande du propriétaire (« 37 »), le 11 décembre 2026, et mise en ligne directement comme les fiches 03 à 36.
Troisième fiche du thème « Économie, numérique, climat ».
Périmètre : la dette fédérale dans l'histoire et la politique américaines (dette fondatrice de Hamilton, guerres et record de
1946, déficits des deux partis depuis 2001, plafond de la dette et note AAA, charge des intérêts). Ne reprend pas les shutdowns et
le pouvoir de la bourse (fiche 10, photo du shutdown de 2013 dans la fiche 07), le portrait de Hamilton et les recettes de douane
(fiche 36), la crise de 2008 et le plan de sauvetage des banques (fiche 35), la loi budgétaire du 4 juillet 2025 (fiches 18 et 29).

Faits vérifiés le 11 décembre 2026 (recherche web, pages lues) :
- Hamilton à Robert Morris, 30 avril 1781 (The Works of Alexander Hamilton, éd. Lodge, vol. 3, texte d'Internet Archive) :
  « A national debt, if it is not excessive, will be to us a national blessing. It will be a powerful cement of our Union. »
- Dette fédérale au 1er janvier 1791 : 75,5 millions de dollars, dont 18,3 millions de dettes des États reprises ; seule année sans
  dette : Jackson solde la dette le 8 janvier 1835 (Wikipédia, d'après le Trésor).
- Dette détenue par le public : record de 106 % du PIB en 1946, plus bas d'après-guerre de 24,6 % en 1974 (CBO, cité par
  Wikipédia) ; 101 % du PIB fin 2026 contre 32 % fin 2001 (Congressional Research Service, R44383, 5 novembre 2026) ; le CBO
  prévoit de dépasser le record de 1946 vers 2030 (CRFB, Cato, Fox Business, sur les projections de février 2026).
- Trésor (Debt to the Penny, API fiscaldata) : dette totale 5 729 Md$ le 2 janvier 2001, 23 172 Md$ le 2 janvier 2020, 30 012 Md$
  le 31 janvier 2022, 40 047 Md$ le 18 août 2026 (premier jour au-dessus de 40 000 Md$), 40 789 Md$ le 9 décembre 2026.
- Trésor (Monthly Treasury Statement, tableau 9) : année budgétaire 2026, recettes 5 403 Md$, dépenses 7 396 Md$ (déficit
  1 992 Md$), intérêts nets 1 052 Md$, défense 965 Md$ ; 2024 : intérêts 882 Md$, défense 874 Md$ ; 2025 : 970 et 917 Md$.
- Trésor (TIC, tableau 5, septembre 2026) : détenteurs étrangers 9 241 Md$ ; Japon 1 063, Royaume-Uni 986, Chine 564 Md$.
- S&P retire la note AAA le 5 août 2011 (Wikipédia).
- Fortune, 9 décembre 2026, d'après le CBO : déficit de 588 Md$ en octobre et novembre 2026 ; intérêts nets 216 Md$ (+17 %),
  droits de douane 39 Md$.
- CRS, 5 novembre 2026 : intérêts nets prévus à 1 039 Md$ (3,3 % du PIB) en 2026, 4,6 % du PIB en 2036.
- PBS NewsHour (AP), 19 août 2026 : la dette dépasse 40 000 Md$, cinq mois après le cap des 39 000 Md$ (mars 2026).
- Article du site : la Fed relève son taux à 4-4,25 % le 9 décembre 2026 ; bons du Trésor à dix ans autour de 5 % en 2026.
De mémoire (non revérifié en ligne) : loi de financement du 4 août 1790 et compromis de 1790 (reprise des dettes contre une capitale
sur le Potomac), vote au Federal Hall de New York ; obligations de guerre achetées par les particuliers ; excédents budgétaires de
1998 à 2001 (le CRS confirme quatre excédents depuis 1976) ; baisses d'impôts de Bush (2001, 2003), guerres d'Afghanistan et d'Irak ;
crise du plafond de 2011, accord signé le 2 août, jour de l'échéance ; Second Liberty Bond Act du 24 septembre 1917 ; loi de Reagan
du 13 août 1981 (taux marginal le plus haut de 70 % à 50 %) ; loi de Clinton du 10 août 1993 votée de justesse ; loi CARES du
27 mars 2020 (environ 2 200 Md$) ; Fiscal Responsibility Act du 3 juin 2023 (plafond suspendu jusqu'en janvier 2025, dépenses
discrétionnaires plafonnées) ; les intérêts dépassent la défense pour la première fois en 2024 (chiffres du Trésor ci-dessus).
Photos (Wikimedia Commons) : bâtiment du Trésor à Washington, 13 février 2023 (Wisneyykarin, CC BY-SA 4.0) ; Federal Hall, Wall
Street, en 1789, gravure de Cornelius Tiebout reproduite en 1831 (domaine public) ; affiche « Let's all fight. Buy war bonds »,
1942 (domaine public, Illinois State University via DPLA) ; Bill Clinton signant des veto partiels sur la loi budgétaire,
11 août 1997 (Ralph Alswang, Maison-Blanche, domaine public) ; Barack Obama et John Boehner, 3 juillet 2011 (Pete Souza,
Maison-Blanche, domaine public) ; compteur de la dette publique à New York, 1er juillet 2010 (Matthew G. Bisanz, CC BY-SA 3.0),
posé sur un fond flou tiré de la même photo pour le cadre du carrousel.
"""
REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py dette "
              "(module outils/civi-express/cours/dette.py). Ne pas la regénérer avec fiche.py : cela effacerait le cours.")


FICHE = {
    'slug': 'la-dette-publique',
    'surligne': 'rgba(100,80,160,.18)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Dette publique',
             'titre_fr': 'La dette publique · Civilisation anglophone',
             'titre_en': 'The national debt · Civilisation anglophone',
             'description': ('Fiche express sur la dette publique des États-Unis : la dette fondatrice de Hamilton, les guerres, '
                             'les déficits des deux partis, le plafond de la dette et la charge des intérêts. En anglais, avec '
                             'une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 50%'},
    'idees': [
        {'img': 'hall', 'cadre': '50% 45%'},
        {'img': 'bonds', 'cadre': '35% 50%'},
        {'img': 'clinton', 'cadre': '45% 40%'},
        {'img': 'obama', 'cadre': '50% 55%'},
        {'img': 'clock', 'cadre': '50% 50%'},
    ],
    'images': {
        'heros': 'images/dette-heros.webp',
        'hall': 'images/dette-federalhall.webp',
        'bonds': 'images/dette-bonds.webp',
        'clinton': 'images/dette-clinton.webp',
        'obama': 'images/dette-obama.webp',
        'clock': 'images/dette-clock.webp',
        'article': '../../../../actualites/en/images/us-fed-warsh-hausse-taux-4-25-2026.webp',
    },
    'mots': [
        ('the national debt', 'la dette publique'),
        ('a budget deficit', 'un déficit budgétaire'),
        ('a budget surplus', 'un excédent budgétaire'),
        ('to borrow', 'emprunter'),
        ('a Treasury bond', 'une obligation du Trésor'),
        ('interest payments', 'la charge des intérêts'),
        ('the debt ceiling', 'le plafond de la dette'),
        ('to default', 'faire défaut, ne plus rembourser'),
        ('a credit rating', 'une note de crédit'),
        ('a tax cut', 'une baisse d’impôts'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/us-fed-warsh-hausse-taux-4-25-2026.html',
        'img': 'article',
        'alt': ('Kevin Warsh, en costume bleu et cravate bleu marine, s’exprime derrière un pupitre aux armes du Conseil des '
                'gouverneurs de la Réserve fédérale, devant deux drapeaux américains'),
        'meta': 'États-Unis · décembre 2026',
        'titre': 'Fed : malgré Trump, Warsh relève son taux à 4,00-4,25 % et défend l’indépendance de la banque',
    },
    'sources': [
        {'org': 'Fortune', 'fond': '#fbeee4', 'coul': '#a3520f',
         'liens': [('https://fortune.com/2026/12/09/america-budget-deficit-interest-national-debt-tariffs-costs/',
                    'Fortune: interest costs and the deficit')]},
        {'org': 'CRS', 'fond': '#e8eef8', 'coul': '#1f4e96',
         'liens': [('https://www.everycrsreport.com/reports/R44383.html',
                    'CRS: deficits, debt and the economy')]},
        {'org': 'PBS NewsHour', 'fond': '#efe9f7', 'coul': '#5b3f99',
         'liens': [('https://pbs.org/newshour/economy/the-u-s-national-debt-now-stands-at-40-trillion',
                    'PBS: the national debt passes $40 trillion')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 37 · à lire en 5 minutes',
        'maj': '11 décembre 2026',
        'titre_h1': 'La dette<br>publique',
        'h1_taille': 68,
        'intro': ('La <strong>dette publique</strong>, c’est l’argent que l’État fédéral a emprunté en vendant des '
                  '<strong>obligations du Trésor</strong> aux Américains, aux banques et aux pays étrangers, et qu’il doit '
                  'rembourser avec intérêts. Elle dépasse désormais tout ce que le pays produit en un an. Faut-il s’en '
                  'alarmer, ou le pays le plus riche du monde peut-il vivre à <strong>crédit</strong> sans perdre la '
                  'confiance de ses prêteurs ?'),
        'citation': ('« Une dette nationale, si elle n’est pas excessive, sera pour nous une bénédiction nationale. Elle '
                     'sera un puissant ciment de notre <span style="white-space:nowrap">Union. »</span>'),
        'citation_src': 'Alexander Hamilton, lettre à Robert Morris, 30 avril 1781 (traduit)',
        'heros_alt': ('La façade à colonnes d’un grand bâtiment officiel, éclairée de l’intérieur au crépuscule, derrière une '
                      'grille, avec une statue de bronze au premier plan'),
        'heros_legende': ('Washington, 13 février 2023 : le bâtiment du Trésor, le ministère qui émet les obligations par '
                          'lesquelles l’État emprunte.'),
        'heros_credit': 'Photo : Wisneyykarin, CC BY-SA 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1790', 'repere': '4 août · L’État reprend les dettes',
             'titre': 'La dette publique a fondé la nation américaine.',
             'texte': ('Hamilton fait reprendre par l’État fédéral les <strong>dettes de guerre</strong> des treize États, en '
                       'échange d’une capitale sur le Potomac. Rembourser fidèlement donne au jeune pays du '
                       '<strong>crédit</strong>, et les créanciers ont intérêt à la survie de l’Union. Une seule fois, en '
                       '1835, l’État n’a plus aucune dette.'),
             'legende': ('Wall Street, en 1789 : le Federal Hall, où siège le premier Congrès, qui vote la reprise des '
                         'dettes. Gravure de Cornelius Tiebout, reproduite en 1831.'),
             'credit': 'Image : Cornelius Tiebout, domaine public, via Wikimedia Commons'},
            {'annee': '1946', 'repere': 'Un record après la guerre',
             'titre': 'Les guerres font exploser la dette, la croissance la fait fondre.',
             'texte': ('Pour payer la Seconde Guerre mondiale, l’État emprunte partout, jusqu’aux petits épargnants qui '
                       'achètent des <strong>obligations de guerre</strong>. En 1946, la dette atteint <strong>106 %</strong> '
                       'du PIB. Elle n’est jamais vraiment remboursée : la <strong>croissance</strong> et l’inflation la '
                       'rendent légère en une génération.'),
             'legende': ('Affiche de 1942 : « Combattons tous. Achetez des obligations de guerre. » Un soldat charge, les '
                         'ouvriers des usines derrière lui.'),
             'credit': 'Affiche : domaine public, via Wikimedia Commons'},
            {'annee': '2001', 'repere': 'La fin des derniers excédents',
             'titre': 'Démocrates et républicains creusent la dette, chacun à sa manière.',
             'texte': ('Clinton laisse <strong>quatre années d’excédents</strong>. Puis viennent les baisses d’impôts de '
                       'Bush, les guerres d’Afghanistan et d’Irak, la crise de 2008, le Covid et les baisses d’impôts de '
                       'Trump. Les républicains baissent les <strong>impôts</strong>, les démocrates augmentent les '
                       '<strong>dépenses</strong> : personne ne paie l’addition.'),
             'legende': ('Bureau ovale, 11 août 1997 : Bill Clinton annule par veto partiel des dépenses de la loi '
                         'budgétaire, celle qui prépare le retour des excédents.'),
             'credit': 'Photo : Ralph Alswang, Maison-Blanche, domaine public, via Wikimedia Commons'},
            {'annee': '2011', 'repere': '5 août · Le pays perd son triple A',
             'titre': 'Le plafond de la dette est devenu une arme de chantage politique.',
             'texte': ('Le Congrès fixe un <strong>plafond</strong> à la dette : le relever ne crée aucune dépense, il '
                       'permet de payer celles déjà votées. En 2011, les républicains de la Chambre exigent des coupes en '
                       'échange ; l’accord arrive le jour même de l’échéance, et le pays perd sa note <strong>AAA</strong>. '
                       'Le même <strong>bras de fer</strong> revient sans cesse.'),
             'legende': ('Maison-Blanche, 3 juillet 2011 : Barack Obama et John Boehner, président de la Chambre, '
                         'négocient le relèvement du plafond de la dette.'),
             'credit': 'Photo : Pete Souza, Maison-Blanche, domaine public, via Wikimedia Commons'},
            {'annee': '2026', 'repere': 'Les intérêts dépassent 1\u00a0000 milliards',
             'titre': 'La dette n’est plus gratuite : les intérêts dévorent le budget.',
             'texte': ('Pendant des années, des taux très bas ont rendu l’emprunt presque <strong>gratuit</strong>, et le '
                       'dollar, monnaie du monde, attire toujours les acheteurs. Depuis la remontée des taux, les intérêts '
                       'absorbent <strong>un dollar sur cinq</strong> de recettes fédérales : autant d’argent en moins pour '
                       'l’école, les routes ou la <strong>recherche</strong>.'),
             'legende': ('New York, 1er juillet 2010 : le compteur de la dette publique affiche 13\u00a0165 milliards de dollars. '
                         'Fin 2026, la dette a triplé.'),
             'credit': 'Photo : Matthew G. Bisanz, CC BY-SA 3.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Dette fédérale totale (milliers de milliards de dollars)', 'grand': '40,8',
             'barres': [('2001', '5,7', 5.7, 'e'), ('2020', '23,2', 23.2, 'e'), ('2026', '40,8', 40.8, 'r')],
             'texte': ('Multipliée par <strong>sept</strong> en vingt-cinq ans, elle a gagné <strong>10\u00a0000 '
                       'milliards</strong> en quatre ans et demi.')},
            {'etiquette': 'Dette détenue par le public (en % du PIB)', 'grand': '101 %',
             'barres': [('1946', '106', 106, 'e'), ('1974', '25', 24.6, 'e'), ('2026', '101', 101, 'r')],
             'texte': ('Au rythme actuel, le record de <strong>1946</strong> devrait tomber vers '
                       '<strong>2030</strong>, sans guerre mondiale.')},
            {'etiquette': 'Intérêts de la dette et budget de la défense en 2026 (milliards de dollars)', 'grand': '1 052',
             'barres': [('Intérêts', '1 052', 1052, 'r'), ('Défense', '965', 965, 'e')],
             'texte': ('Depuis <strong>2024</strong>, les intérêts coûtent plus cher que l’armée, sans rien '
                       '<strong>financer</strong> de nouveau.')},
            {'etiquette': 'Premiers détenteurs étrangers de bons du Trésor (milliards de dollars, sept. 2026)',
             'grand': '1 063',
             'barres': [('Japon', '1 063', 1063, 'r'), ('Royaume-Uni', '986', 986, 'e'), ('Chine', '564', 564, 'e')],
             'texte': ('Les étrangers en détiennent <strong>9\u00a0200 milliards</strong> ; la Chine, qui vend, n’est plus que '
                       '<strong>troisième</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : quand Washington freine la dette, et quand il la creuse',
        'sens': {'v': '▲ La dette est freinée', 'r': '▼ La dette se creuse'},
        'dates': [
            {'date': '3 juin 2023', 'sens': 'v', 'titre': 'Un plafond suspendu contre des économies',
             'texte': ('Le plafond est suspendu jusqu’en 2025 en échange d’un <strong>gel</strong> de certaines '
                       'dépenses.')},
            {'date': '27 mars 2020', 'sens': 'r', 'titre': 'Le plan contre le Covid',
             'texte': ('La loi CARES verse environ <strong>2\u00a0200 milliards</strong> de dollars d’aides en pleine '
                       'pandémie.')},
            {'date': '10 août 1993', 'sens': 'v', 'titre': 'Clinton augmente les impôts',
             'texte': ('Votée de justesse, la loi relève les impôts des plus aisés et prépare le retour des '
                       '<strong>excédents</strong>.')},
            {'date': '13 août 1981', 'sens': 'r', 'titre': 'Les baisses d’impôts de Reagan',
             'texte': ('Le taux le plus haut de l’impôt sur le revenu passe de 70 % à 50 % : les <strong>déficits</strong> '
                       'se creusent.')},
            {'date': '24 sept. 1917', 'sens': 'v', 'titre': 'Naissance du plafond de la dette',
             'texte': ('Pour financer la guerre, le Trésor peut emprunter seul, mais dans une <strong>limite</strong> fixée '
                       'par la loi.')},
        ],
        'article_resume': ('Le 9 décembre 2026, la Fed relève son taux à <strong>4-4,25 %</strong> malgré Trump : pour '
                           'l’État, chaque hausse rend la <strong>dette</strong> plus chère à financer.'),
        'sources': [
            {'date': '9 déc. 2026',
             'texte': ('En octobre et novembre, les <strong>intérêts</strong> de la dette coûtent cinq fois plus que ce que '
                       'rapportent les <strong>droits de douane</strong>.')},
            {'date': '5 nov. 2026',
             'texte': ('Les intérêts devraient passer de 3,3 % à <strong>4,6 % du PIB</strong> d’ici '
                       '<strong>2036</strong>.')},
            {'date': '19 août 2026',
             'texte': ('La dette dépasse <strong>40\u00a0000 milliards</strong> de dollars, cinq mois après le cap des '
                       '<strong>39\u00a0000 milliards</strong>.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 37 · 5-minute read',
        'maj': '11 December 2026',
        'titre_h1': 'America’s<br>national debt',
        'h1_taille': 68,
        'intro': ('The <strong>national debt</strong> is the money the federal government has borrowed by selling '
                  '<strong>Treasury bonds</strong> to Americans, banks and foreign countries, and must pay back with '
                  'interest. It now exceeds everything the country produces in a year. Should America worry, or can the '
                  'richest country in the world live on <strong>credit</strong> without losing the trust of its lenders?'),
        'citation': ('“A national debt, if it is not excessive, will be to us a national blessing. It will be a powerful '
                     'cement of our <span style="white-space:nowrap">Union.”</span>'),
        'citation_src': 'Alexander Hamilton, letter to Robert Morris, 30 April 1781',
        'heros_alt': ('The columned front of a large government building, lit from inside at dusk, behind railings, with a '
                      'bronze statue in the foreground'),
        'heros_legende': ('Washington, 13 February 2023: the Treasury Building, home of the department that issues the '
                          'bonds through which the government borrows.'),
        'heros_credit': 'Photo: Wisneyykarin, CC BY-SA 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1790', 'repere': '4 August · Washington takes on the debts',
             'titre': 'Public debt helped found the American nation.',
             'texte': ('Hamilton has the federal government take over the thirteen states’ <strong>war debts</strong>, in '
                       'exchange for a capital on the Potomac. Paying faithfully gives the young country '
                       '<strong>credit</strong>, and lenders have a stake in the Union’s survival. Only once, in 1835, has '
                       'the government owed nothing at all.'),
             'legende': ('Wall Street in 1789: Federal Hall, where the first Congress met and voted to take on the debts. '
                         'Engraving by Cornelius Tiebout, reprinted in 1831.'),
             'credit': 'Image: Cornelius Tiebout, public domain, via Wikimedia Commons'},
            {'annee': '1946', 'repere': 'A post-war record',
             'titre': 'Wars make the debt explode; growth makes it melt away.',
             'texte': ('To pay for the Second World War, the government borrows from everyone, down to small savers buying '
                       '<strong>war bonds</strong>. In 1946 the debt reaches <strong>106%</strong> of GDP. It is never really '
                       'paid back: <strong>growth</strong> and inflation make it light within a generation.'),
             'legende': ('A 1942 poster: “Let’s all fight. Buy war bonds.” A soldier charges, with factory workers behind '
                         'him.'),
             'credit': 'Poster: public domain, via Wikimedia Commons'},
            {'annee': '2001', 'repere': 'The last surpluses end',
             'titre': 'Democrats and Republicans both deepen the debt, each in their own way.',
             'texte': ('Clinton leaves <strong>four years of surpluses</strong>. Then come Bush’s tax cuts, the wars in '
                       'Afghanistan and Iraq, the 2008 crisis, Covid and Trump’s tax cuts. Republicans cut '
                       '<strong>taxes</strong>, Democrats raise <strong>spending</strong>: nobody pays the bill.'),
             'legende': ('Oval Office, 11 August 1997: Bill Clinton uses his line-item veto to cancel spending in the budget '
                         'law that paved the way for the surpluses.'),
             'credit': 'Photo: Ralph Alswang, The White House, public domain, via Wikimedia Commons'},
            {'annee': '2011', 'repere': '5 August · America loses its AAA',
             'titre': 'The debt ceiling has become a weapon of political blackmail.',
             'texte': ('Congress sets a <strong>ceiling</strong> on the debt: raising it creates no new spending, it pays '
                       'for spending already voted. In 2011, House Republicans demand cuts in return; the deal comes on the '
                       'very day of the deadline, and the country loses its <strong>AAA</strong> rating. The same '
                       '<strong>standoff</strong> keeps coming back.'),
             'legende': ('The White House, 3 July 2011: Barack Obama and House Speaker John Boehner negotiate raising the '
                         'debt ceiling.'),
             'credit': 'Photo: Pete Souza, The White House, public domain, via Wikimedia Commons'},
            {'annee': '2026', 'repere': 'Interest tops $1 trillion',
             'titre': 'Debt is no longer free: interest is eating the budget.',
             'texte': ('For years, very low rates made borrowing almost <strong>free</strong>, and the dollar, the world’s '
                       'currency, still draws buyers. Since rates rose again, interest has swallowed <strong>one dollar in '
                       'five</strong> of federal revenue: that much less for schools, roads or '
                       '<strong>research</strong>.'),
             'legende': ('New York, 1 July 2010: the National Debt Clock shows $13,165 billion. By the end of 2026, the '
                         'debt had tripled.'),
             'credit': 'Photo: Matthew G. Bisanz, CC BY-SA 3.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Total federal debt (trillions of dollars)', 'grand': '40.8',
             'barres': [('2001', '5.7', 5.7, 'e'), ('2020', '23.2', 23.2, 'e'), ('2026', '40.8', 40.8, 'r')],
             'texte': ('Multiplied by <strong>seven</strong> in twenty-five years, it grew by <strong>$10 '
                       'trillion</strong> in four and a half years.')},
            {'etiquette': 'Debt held by the public (% of GDP)', 'grand': '101%',
             'barres': [('1946', '106', 106, 'e'), ('1974', '25', 24.6, 'e'), ('2026', '101', 101, 'r')],
             'texte': ('At the current pace, the <strong>1946</strong> record should fall around <strong>2030</strong>, '
                       'with no world war.')},
            {'etiquette': 'Interest on the debt and the defence budget in 2026 (billions of dollars)', 'grand': '1,052',
             'barres': [('Interest', '1,052', 1052, 'r'), ('Defence', '965', 965, 'e')],
             'texte': ('Since <strong>2024</strong>, interest has cost more than the military, without '
                       '<strong>funding</strong> anything new.')},
            {'etiquette': 'Largest foreign holders of Treasury bonds (billions of dollars, Sept. 2026)', 'grand': '1,063',
             'barres': [('Japan', '1,063', 1063, 'r'), ('United Kingdom', '986', 986, 'e'), ('China', '564', 564, 'e')],
             'texte': ('Foreigners hold <strong>$9.2 trillion</strong>; China, a seller, is now only '
                       '<strong>third</strong>.')},
        ],
        'dates_s': 'most recent first: when Washington slows the debt, and when it deepens it',
        'sens': {'v': '▲ The debt is reined in', 'r': '▼ The debt deepens'},
        'dates': [
            {'date': '3 June 2023', 'sens': 'v', 'titre': 'A suspended ceiling in return for savings',
             'texte': 'The ceiling is suspended until 2025 in exchange for a <strong>freeze</strong> on some spending.'},
            {'date': '27 Mar 2020', 'sens': 'r', 'titre': 'The Covid relief plan',
             'texte': 'The CARES Act pays out about <strong>$2.2 trillion</strong> in aid in the middle of the pandemic.'},
            {'date': '10 Aug 1993', 'sens': 'v', 'titre': 'Clinton raises taxes',
             'texte': ('Passed by a whisker, the law raises taxes on the wealthiest and paves the way for '
                       '<strong>surpluses</strong>.')},
            {'date': '13 Aug 1981', 'sens': 'r', 'titre': 'Reagan’s tax cuts',
             'texte': 'The top income tax rate falls from 70% to 50%: <strong>deficits</strong> widen.'},
            {'date': '24 Sept 1917', 'sens': 'v', 'titre': 'The debt ceiling is born',
             'texte': ('To pay for the war, the Treasury may borrow on its own, but within a <strong>limit</strong> set by '
                       'law.')},
        ],
        'article_resume': ('On 9 December 2026 the Fed raised its rate to <strong>4-4.25%</strong> despite Trump: for the '
                           'government, every hike makes the <strong>debt</strong> more costly to finance.'),
        'sources': [
            {'date': '9 Dec 2026',
             'texte': ('In October and November, <strong>interest</strong> on the debt cost five times what '
                       '<strong>tariffs</strong> brought in.')},
            {'date': '5 Nov 2026',
             'texte': 'Net interest is expected to rise from 3.3% to <strong>4.6% of GDP</strong> by <strong>2036</strong>.'},
            {'date': '19 Aug 2026',
             'texte': ('The debt passes <strong>$40 trillion</strong>, five months after crossing <strong>$39 '
                       'trillion</strong>.')},
        ],
    },
}
