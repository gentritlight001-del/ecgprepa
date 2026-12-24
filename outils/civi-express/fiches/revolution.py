"""Fiche express Royaume-Uni n° 02 : La révolution industrielle (décembre 2026).

Faite le 8 décembre 2026 (Premium : seule la fiche 01 de chaque pays est gratuite). Périmètre : pourquoi le Royaume-Uni,
l'usine et le coton, le chemin de fer, le coût humain, la désindustrialisation. Ne prend pas la place des fiches à venir
« L'ère Thatcher » (03 : pas de grève des mineurs ni de Thatcher), « Le levelling up » et « Le climat et l'énergie (net zero) ».

Faits vérifiés le 8 décembre 2026 (recherche web) :
- Part du Royaume-Uni dans la production industrielle mondiale : 1,9 % en 1750, 22,9 % en 1880 (Paul Bairoch, 1982, repris
  par N. Crafts, Warwick, et les tables de McKay, A History of Western Society).
- Part des citadins en Angleterre et au pays de Galles : 34,8 % en 1801, 50,2 % en 1851, 77,0 % en 1901 (recensements ;
  1851 : premier pays au monde à majorité urbaine, Campop, Cambridge).
- Rapport Chadwick (1842) : âge moyen au décès à Manchester, 17 ans pour les ouvriers, 38 ans pour les « professional
  persons and gentry » (mesure critiquée dès l'époque par William Farr : elle mêle la mortalité infantile).
- Charbon : 292 millions de tonnes en 1913 (287 millions de tonnes longues) ; 120 000 tonnes en 2025, consommation en baisse
  de 56 % sur un an (DESNZ, DUKES 2026, chapitre 2, publié le 29 juillet 2026).
- Industrie manufacturière : 33,4 % des actifs en 1970 (Hansard, 25 mai 1976) ; 7,2 % de l'emploi en 2023 (CIIP, Cambridge).
- Ligne Liverpool-Manchester ouverte le 15 septembre 1830, première ligne interurbaine de voyageurs et de marchandises à horaires.
- Cromford : bail pris par Arkwright en 1771, première filature de coton à succès ; Derwent Valley Mills au patrimoine mondial (2001).
- Ratcliffe-on-Soar, dernière centrale à charbon, fermée le 30 septembre 2024 (142 ans de charbon électrique depuis 1882).
- Kellingley, dernière mine de charbon profonde, fermée le 18 décembre 2015.
- British Steel nationalisé le 16 juillet 2026 (GOV.UK) ; fin de la fonte à Port Talbot en 2024 : Scunthorpe a les derniers
  hauts fourneaux du pays.
- Stratégie pour l'acier, 19 mars 2026 (GOV.UK) : jusqu'à 50 % de l'acier utilisé fabriqué au pays, contre 30 % ; fours
  électriques ; près de 40 000 emplois dans l'acier en 2024.
- Ratcliffe : Erith choisi pour la démolition, quatre ans de chantier, tours pas abattues avant 2029 (East Midlands CCA, 4 juin 2026).
- Blake, préface de Milton (page de titre datée de 1804) : « And was Jerusalem builded here / Among these dark Satanic Mills? ».
De mémoire (non revérifié en ligne, faits classiques) : brevet de Watt de 1769 ; coke d'Abraham Darby à Coalbrookdale (1709) ;
canal de Bridgewater (17 juillet 1761) et baisse de moitié du prix du charbon à Manchester ; Grande Exposition ouverte le
1er mai 1851, environ 6 millions d'entrées ; loi sur les usines de 1833 ; coton du sud des États-Unis cultivé par des esclaves ;
plus d'un million de mineurs en 1913 ; parts de 1880 des États-Unis et de l'Allemagne (Bairoch) ; heure nationale due au train.
Photos : Coalbrookdale by Night (Loutherbourg, 1801, Science Museum, domaine public) ; machine Boulton & Watt de 1786 (Tony
Hisgett, 2010, CC BY 2.0) ; tissage mécanique en 1835 (gravure d'après Thomas Allom, domaine public) ; vue coloriée de la ligne
Liverpool-Manchester, 1831 (S. G. Hughes et H. Pyall d'après T. T. Bury, domaine public) ; Over London by Rail (Gustave Doré,
1872, domaine public) ; Ratcliffe-on-Soar, 21 janvier 2011 (Malcolm Neal, Geograph, CC BY-SA 2.0).

13 décembre 2026 : chaque idée est réécrite « comme un cours » (champ `cours`, maquette K), exemples en rouge (`exm`) et
personnes en bleu (`prs`) expliqués au survol (maquette R1, modèle : asile.py). Aucun nombre des « 4 chiffres » ni aucune des
« 5 dates » n'est dans le cours (les 5 dates sont gardées telles quelles). Vérifié le 13 décembre 2026 (recherche web) :
- Newcomen : machine de Dudley (Conygree), 1712, généralement tenue pour la première réussie, pour pomper l'eau des mines de
  charbon (Wikipédia, ASME ; priorité discutée : peut-être Wolverhampton).
- Boulton & Watt : association de 1775 à Birmingham (Soho) ; 496 machines de 1775 à 1800 ; redevance d'un tiers de l'économie
  de charbon par rapport à une machine de Newcomen (Smiles, Grace's Guide) ; billet de 50 £ du 2 novembre 2011 (Banque
  d'Angleterre). Watt : maquette de Newcomen de l'université de Glasgow (1763-1764), idée du condenseur séparé en mai 1765.
- Arkwright : né à Preston le 23 décembre 1732, mort à Cromford le 3 août 1792, barbier et perruquier, brevet de 1769,
  chevalier en 1786, fortune de 500 000 £, filature de Cromford (1771), seconde en 1776, New Lanark ; deux équipes par jour,
  cloche et grilles fermées, enfants dès 7 ans, près des deux tiers des 1 150 salariés à la fin (Wikipédia) ; logements et
  école (Cromford Mill, Atlas Obscura).
- Famine du coton : environ 80 % du coton brut importé venait des États-Unis ; blocus des ports du Sud ; réunion des ouvriers au
  Free Trade Hall de Manchester le 31 décembre 1862 ; lettre de Lincoln du 19 janvier 1863 ; coton cultivé en Inde et en Égypte
  (Wikipédia, Lancashire Cotton Famine).
- Liverpool-Manchester : Rainhill, 6-14 octobre 1829, victoire de la Rocket ; mort de William Huskisson le 15 septembre 1830,
  renversé par la Rocket, accident raconté dans le monde entier ; Chat Moss, voie « flottée » sur la tourbière (Wikipédia).
- Stephenson : né à Wylam le 9 juin 1781, mort le 12 août 1848 ; père chauffeur de la pompe de la mine de Wylam ; illettré
  jusqu'à 18 ans, cours du soir ; première locomotive en 1814 (Blücher, Killingworth) ; Locomotion, 27 septembre 1825 ;
  écartement de 4 pieds 8 pouces et demi devenu la norme (Wikipédia, Network Rail, ICE).
- Heure des chemins de fer : Great Western, novembre 1840 ; London and North Western et Caledonian, 1er décembre 1847 ; loi du
  2 août 1880 ; horloge de la Bourse aux grains de Bristol à deux aiguilles des minutes, environ 10 minutes d'écart (Wikipédia,
  Atlas Obscura).
- Loi sur les usines de 1833 : pas d'enfant de moins de 9 ans (sauf soieries), 9 heures par jour et 48 par semaine avant 13 ans,
  deux heures d'école par jour, quatre inspecteurs (Parlement britannique, National Archives).
- Rapport Chadwick (1842) : publié à ses frais, le gouvernement refusant de le patronner, jusqu'à 20 000 exemplaires vendus ou
  distribués (Encyclopedia.com ; 30 000 selon The Peel Web) ; mène à la loi de santé publique de 1848.
- Engels : envoyé à Manchester en 1842 dans l'entreprise textile de son père, livre publié en allemand en 1845 ; Little Ireland,
  « horrid little slum » (Wikipédia).
- MG Rover : faillite le 8 avril 2005 après l'échec de l'accord avec SAIC, près de 6 000 emplois perdus à Longbridge (NAO),
  quelque 25 000 chez les fournisseurs ; Rover vendu 10 £ par BMW au consortium Phoenix le 9 mai 2000 (Eurofound) ; actifs
  rachetés par Nanjing Automobile.
- Ratcliffe-on-Soar : mise en service en 1967-1968, dernière livraison de charbon le 28 juin 2024, fermeture le 30 septembre
  2024, premier pays du G7 (Uniper, ITV) ; charbon : 39,2 % de l'électricité en 2012 (DUKES), environ 1 % en 2023 ; première
  centrale au charbon : Holborn Viaduct (Edison), Londres, janvier 1882.
De mémoire (non revérifié en ligne) : Boulton « fabricant de boutons et de boucles » ; Rover propriété de BMW (rachat de 1994) ;
la marque MG rachetée par un groupe chinois (Nanjing, puis SAIC) ; Chadwick partisan de la théorie des miasmes ; lois sur le
travail des enfants antérieures à 1833 (1802, 1819) ; « des milliers d'usines » en 1833 ; le choléra à plusieurs reprises ;
concurrence de l'Allemagne, du Japon puis de l'Asie ; la ligne Liverpool-Manchester « première ligne entièrement exploitée à la
vapeur » (phrase anglaise du panneau).
Portraits (Wikimedia Commons, domaine public) : Watt par Carl Fredrik von Breda, 1792 (Science Museum) ; Arkwright par Joseph
Wright of Derby, vers 1790 (Derby Museum) ; Stephenson, gravure d'après John Lucas, publiée en 1873 (Duyckinck, Portrait
Gallery) ; Engels, photographie anonyme de 1864 (Historisches Zentrum Wuppertal).
"""

REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py revolution "
              "(module outils/civi-express/cours/revolution.py). Ne pas la regénérer avec fiche.py : cela effacerait le cours.")

FICHE = {
    'slug': 'la-revolution-industrielle',
    'surligne': 'rgba(140,150,165,.28)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/royaume-uni', 'pays': 'Royaume-Uni', 'fil': 'La révolution industrielle',
             'titre_fr': 'La révolution industrielle · Civilisation anglophone',
             'titre_en': 'The Industrial Revolution · Civilisation anglophone',
             'description': ('Fiche express sur la révolution industrielle britannique : pourquoi elle naît au Royaume-Uni, '
                             'l’usine et le coton, le chemin de fer, le coût humain et la désindustrialisation. '
                             'En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '40% 50%'},
    'idees': [
        {'img': 'watt', 'cadre': '50% 45%'},
        {'img': 'tissage', 'cadre': '50% 50%'},
        {'img': 'train', 'cadre': '50% 62%'},
        {'img': 'dore', 'cadre': '50% 55%'},
        {'img': 'ratcliffe', 'cadre': '50% 50%'},
    ],
    'images': {
        'heros': 'images/revind-coalbrookdale-nuit.webp',
        'watt': 'images/revind-machine-watt-1786.webp',
        'tissage': 'images/revind-tissage-1835.webp',
        'train': 'images/revind-liverpool-manchester-1831.webp',
        'dore': 'images/revind-dore-londres-1872.webp',
        'ratcliffe': 'images/revind-ratcliffe-on-soar.webp',
        'p_watt': 'images/revind-portrait-watt.webp', 'p_arkwright': 'images/revind-portrait-arkwright.webp',
        'p_stephenson': 'images/revind-portrait-stephenson.webp', 'p_engels': 'images/revind-portrait-engels.webp',
        'article': '../../../../actualites/en/images/uk-burnham-brexit-neet-plan-jeunes-2026.webp',
    },
    'mots': [
        ('the Industrial Revolution', 'la révolution industrielle'),
        ('the steam engine', 'la machine à vapeur'),
        ('a cotton mill', 'une filature de coton'),
        ('the factory system', 'le système de l’usine'),
        ('the workshop of the world', 'l’atelier du monde'),
        ('child labour', 'le travail des enfants'),
        ('a slum', 'un taudis'),
        ('the working class', 'la classe ouvrière'),
        ('urbanisation', 'l’urbanisation'),
        ('deindustrialisation', 'la désindustrialisation'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/uk-burnham-brexit-neet-plan-jeunes-2026.html',
        'img': 'article',
        'alt': 'Un homme à lunettes, en costume sombre et cravate claire, se retourne devant une grille noire',
        'meta': 'Royaume-Uni · novembre 2026',
        'titre': 'Royaume-Uni : Burnham juge le Brexit perdant et annonce un plan pour les jeunes NEET',
    },
    'sources': [
        {'org': 'DESNZ', 'fond': '#e3f2ec', 'coul': '#16704f',
         'liens': [('https://assets.publishing.service.gov.uk/media/6a6a1c5724593dd070ba47cc/DUKES_2026_Chapter_2.pdf',
                    'DESNZ : DUKES 2026, chapter 2, solid fuels')]},
        {'org': 'East Midlands CCA', 'fond': '#efe6f7', 'coul': '#6b3fa0',
         'liens': [('https://www.eastmidlands-cca.gov.uk/news/ratcliffe-demolition-partner/',
                    'East Midlands CCA : Ratcliffe demolition partner')]},
        {'org': 'GOV.UK', 'fond': '#e6eef9', 'coul': '#1f4e96',
         'liens': [('https://www.gov.uk/government/news/uk-steel-industry-backed-by-major-new-trade-measure-and-strategy',
                    'GOV.UK : The UK steel strategy, March 2026')]},
    ],
}

TEXTE = {
    'fr': {
        'hauteur_idees': 567,
        'ligne': 'Royaume-Uni · Fiche 02 · à lire en 10 minutes',
        'maj': '13 décembre 2026',
        'titre_h1': 'La révolution<br>industrielle',
        'intro': ('La <strong>révolution industrielle</strong> commence au Royaume-Uni vers 1760 : des machines, mues par l’eau '
                  'puis par la <strong>vapeur</strong> et le charbon, remplacent le travail à la main. En un siècle, un pays de '
                  'paysans devient le premier pays d’<strong>usines</strong> et de villes au monde. Elle a fait la richesse et la '
                  'puissance britanniques, et laissé des paysages, des villes et une <strong>classe ouvrière</strong> qui '
                  'marquent encore le pays.'),
        'citation': ('« Jérusalem fut-elle bâtie ici, parmi ces sombres <span style="white-space:nowrap">moulins '
                     'sataniques ? »</span>'),
        'citation_src': ('William Blake, poète, préface de Milton, poème daté de 1804 (« And was Jerusalem builded here / Among '
                         'these dark Satanic Mills? », traduit)'),
        'heros_alt': 'Tableau : de hautes flammes orange et des fumées montent d’une fonderie dans la nuit, au-dessus de maisons, de chevaux et de charrettes',
        'heros_legende': 'Coalbrookdale (Shropshire), 1801 : les hauts fourneaux de la vallée embrasent la nuit, berceau de la sidérurgie au charbon.',
        'heros_credit': 'Tableau : Philippe-Jacques de Loutherbourg / Science Museum, domaine public',
        'idees': [
            {'annee': '1769', 'repere': 'Le brevet de James Watt',
             'titre': 'Le Royaume-Uni s’industrialise le premier : il réunit charbon, capitaux, marchés et inventeurs.',
             'texte': ('Le pays a du <strong>charbon</strong> à fleur de sol, des banques et un empire qui fournit le coton et '
                       'achète ses produits. Salaires élevés, charbon bon marché : les '
                       '<strong>machines</strong> deviennent rentables. En 1769, James Watt fait breveter une <strong>machine à '
                       'vapeur</strong> bien plus économe.'),
             'legende': 'Édimbourg, 2010 : une machine à vapeur Boulton & Watt de 1786, qui actionnait une brasserie de Londres, au National Museum of Scotland.',
             'credit': 'Photo : Tony Hisgett, CC BY 2.0',
             'cours': ['Pourquoi l’industrie naît-elle en Angleterre plutôt qu’en France ou en Chine ? Le pays a du <strong>charbon</strong> à fleur de sol, des marchands enrichis par le commerce et un empire qui fournit le coton et achète les produits finis. Surtout, les salaires y sont élevés et l’énergie bon marché : remplacer des ouvriers par des <strong>machines</strong> qui brûlent du charbon devient rentable.', 'La vapeur sort d’abord des mines : dès 1712, <b class="exm">la machine de Newcomen</b> pompe l’eau qui inonde les galeries. Elle dévore un charbon qui, sur place, ne coûte presque rien. <b class="prs" data-p="watt">James Watt</b> la rend bien plus économe, et l’industriel Matthew Boulton finance sa fabrication : <b class="exm">l’association Boulton & Watt</b>, fondée en 1775 près de Birmingham, réunit l’<strong>inventeur et le capital</strong>. La vapeur peut alors quitter la mine pour faire tourner les usines.']},
            {'annee': '1771', 'repere': 'La filature de Cromford',
             'titre': 'L’usine remplace l’atelier : le coton devient la première industrie moderne.',
             'texte': ('À Cromford, Richard Arkwright réunit sous un même toit les machines, la force de la rivière et des '
                       'ouvriers, souvent des enfants, soumis aux mêmes horaires : c’est la naissance de l’<strong>usine</strong>. '
                       'Manchester habille le monde avec un <strong>coton</strong> cultivé en grande partie par des '
                       '<strong>esclaves</strong> en Amérique.'),
             'legende': 'Angleterre, 1835 : une salle de tissage mécanique, où des ouvrières surveillent des rangées de métiers à tisser entraînés par des courroies.',
             'credit': 'Gravure d’après Thomas Allom, domaine public',
             'cours': ['Avant l’usine, on file et on tisse à domicile, au rythme de la famille, pour un marchand qui fournit la matière première. Les nouvelles <strong>machines à filer</strong>, trop grosses et trop chères pour une chaumière, imposent un autre lieu : l’<strong>usine</strong>, où l’ouvrier suit le rythme de la machine et de la cloche. Léger, bon marché et facile à mécaniser, le <strong>coton</strong> devient la première industrie de masse.', 'Le modèle naît dans le Derbyshire : <b class="exm">la filature de Cromford</b>, construite par <b class="prs" data-p="arkwright">Richard Arkwright</b>, tourne jour et nuit grâce à la force de l’eau et au travail des enfants. Mais cette réussite repose sur un coton cultivé par des <strong>esclaves</strong> dans le Sud des États-Unis. Quand la guerre de Sécession coupe les livraisons, <b class="exm">la famine du coton</b> ferme les filatures et plonge le Lancashire dans la <strong>misère</strong>.']},
            {'annee': '1830', 'repere': '15 sept. · La ligne Liverpool-Manchester',
             'titre': 'Le chemin de fer rétrécit le pays : il relie mines, usines et ports en un marché national.',
             'texte': ('La ligne Liverpool-Manchester est la première à relier deux grandes villes avec des <strong>locomotives '
                       'à vapeur</strong>, pour les voyageurs comme pour les marchandises. En vingt ans, le pays se couvre de '
                       '<strong>rails</strong>. Le train apporte le charbon aux usines et le coton aux ports, et impose partout '
                       'la même <strong>heure</strong>.'),
             'legende': 'Ligne Liverpool-Manchester, 1831 : une locomotive à vapeur et son train, entourés de voyageurs, sur une gravure coloriée.',
             'credit': 'Aquatinte : S. G. Hughes et H. Pyall d’après T. T. Bury, domaine public',
             'cours': ['Au début du XIXe siècle, les marchandises voyagent lentement, par la route ou par les canaux. Les premiers rails servent aux mines, où des chevaux tirent les wagonnets de charbon. Avec la <strong>locomotive à vapeur</strong>, le rail devient un réseau qui relie les mines aux usines et les usines aux ports : le pays devient un seul <strong>marché national</strong>.', 'Le tournant est <b class="exm">la ligne Liverpool-Manchester</b>, ouverte en 1830 entre le grand port du coton et ses filatures. Construite par <b class="prs" data-p="stephenson">George Stephenson</b>, elle transporte voyageurs et marchandises à <strong>horaires fixes</strong>, et son succès lance la construction de lignes dans tout le pays. Le train change même le temps : pour tenir leurs horaires, les compagnies imposent à toutes leurs gares <b class="exm">l’heure de Greenwich</b>, alors que chaque ville vivait à sa propre <strong>heure solaire</strong>.']},
            {'annee': '1842', 'repere': 'Le rapport Chadwick',
             'titre': 'Le progrès a un coût humain : taudis, épidémies et travail des enfants, que l’État finit par encadrer.',
             'texte': ('Les villes grandissent trop vite : les ouvriers s’entassent dans des <strong>taudis</strong> sans égouts, '
                       'où le choléra tue. Les enfants travaillent très jeunes dans les mines et les usines. Après des enquêtes, '
                       'des <strong>lois sur les usines</strong> limitent peu à peu, dès 1833, le '
                       '<strong>travail des enfants</strong>.'),
             'legende': 'Londres, 1872 : des maisons ouvrières entassées et leurs petites cours, vues depuis un viaduc de chemin de fer.',
             'credit': 'Gravure : Gustave Doré, domaine public',
             'cours': ['Les villes industrielles grandissent plus vite que leurs égouts. Les ouvriers s’entassent dans des <strong>taudis</strong> humides, autour de cours où les puits côtoient les latrines, et le choléra revient à plusieurs reprises. À l’usine comme à la mine, les journées sont longues et les <strong>enfants</strong> travaillent très jeunes. À Manchester, le jeune <b class="prs" data-p="engels">Friedrich Engels</b> décrit cette misère et y voit naître une <strong>classe ouvrière</strong>.', 'L’État, longtemps fidèle au <strong>laisser-faire</strong>, finit par intervenir, poussé par des enquêtes. <b class="exm">La loi sur les usines de 1833</b> interdit les filatures aux enfants de moins de neuf ans et crée des <strong>inspecteurs</strong> pour la faire respecter. En 1842, <b class="exm">le rapport Chadwick</b> montre que la saleté des villes tue : il conduit à la première <strong>loi de santé publique</strong>, en 1848.']},
            {'annee': '2024', 'repere': '30 sept. · La dernière centrale à charbon ferme',
             'titre': 'Premier pays industriel, le Royaume-Uni est aussi le premier à s’être désindustrialisé.',
             'texte': ('L’industrie employait <strong>un actif sur trois</strong> en 1970, moins d’un sur dix aujourd’hui. Mines, '
                       'chantiers navals et aciéries du <strong>Nord</strong>, du pays de Galles et de l’Écosse ont fermé. '
                       'Symbole : le pays qui a lancé l’âge du <strong>charbon</strong> a fermé sa dernière centrale à charbon '
                       'en 2024.'),
             'legende': 'Près de Ratcliffe-on-Soar (Nottinghamshire), 21 janvier 2011 : les tours de refroidissement de la dernière centrale à charbon du pays.',
             'credit': 'Photo : Malcolm Neal, CC BY-SA 2.0',
             'cours': ['L’industrie employait <strong>un actif sur trois</strong> en 1970, moins d’un sur dix aujourd’hui. Concurrencés par l’Allemagne, le Japon puis l’Asie, les mines, les chantiers navals, les aciéries et les usines automobiles du Nord, des Midlands, du pays de Galles et de l’Écosse ferment les uns après les autres. Le pays vit désormais surtout des <strong>services</strong>, et les anciennes <strong>régions industrielles</strong> ne s’en sont jamais tout à fait remises.', 'En 2005, <b class="exm">la chute de MG Rover</b>, dernier grand constructeur automobile aux mains de Britanniques, vide l’immense usine de Longbridge, près de Birmingham. Le symbole le plus fort vient de l’énergie : le pays qui a lancé l’âge du charbon ferme en 2024 <b class="exm">la centrale de Ratcliffe-on-Soar</b>, sa dernière centrale à charbon, <strong>142 ans</strong> après la première, ouverte par Edison à Londres en 1882.']},
        ],
        'chiffres': [
            {'etiquette': 'Part de la production industrielle mondiale', 'grand': '22,9 %',
             'barres': [('En 1750', '1,9 %', 1.9, 'e'), ('En 1880', '22,9 %', 22.9, 'r')],
             'texte': ('En 1880, le Royaume-Uni fabrique près d’<strong>un quart des produits industriels</strong> du monde : '
                       'c’est l’« <strong>atelier du monde</strong> », loin devant les États-Unis et l’Allemagne.')},
            {'etiquette': 'Citadins en Angleterre et au pays de Galles', 'grand': '77 %',
             'barres': [('En 1801', '34 %', 34, 'e'), ('En 1851', '50 %', 50, 'e'), ('En 1901', '77 %', 77, 'r')],
             'texte': ('En 1851, pour la première fois au monde, les <strong>citadins</strong> sont aussi nombreux que les ruraux ; '
                       'cinquante ans plus tard, ils sont plus des trois quarts.')},
            {'etiquette': 'Âge moyen au décès à Manchester, 1842', 'grand': '17 ans',
             'barres': [('Ouvriers', '17 ans', 17, 'r'), ('Notables', '38 ans', 38, 'e')],
             'texte': ('Tirée vers le bas par la <strong>mortalité des enfants</strong>, cette moyenne montre l’écart entre '
                       'classes : les ouvriers meurent en moyenne vingt ans plus tôt que les <strong>notables</strong>.')},
            {'etiquette': 'Charbon extrait, en millions de tonnes', 'grand': '292 Mt',
             'barres': [('En 1913', '292 Mt', 292, 'e'), ('En 2025', '0,12 Mt', 0.12, 'r')],
             'texte': ('Le charbon a été le <strong>moteur</strong> de l’industrie : plus d’un million de mineurs en 1913. '
                       'Aujourd’hui, la production a presque <strong>disparu</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : quand le pays s’industrialise, et quand il se désindustrialise',
        'sens': {'v': '▲ Le pays s’industrialise', 'r': '▼ Le pays se désindustrialise'},
        'dates': [
            {'date': '16 juil. 2026', 'sens': 'r', 'titre': 'British Steel nationalisé',
             'texte': ('L’État prend le contrôle de l’aciérie de <strong>Scunthorpe</strong>, dont les hauts fourneaux sont les '
                       'derniers du pays, pour éviter sa <strong>fermeture</strong>.')},
            {'date': '18 déc. 2015', 'sens': 'r', 'titre': 'Kellingley, dernière mine profonde',
             'texte': ('La dernière grande <strong>mine de charbon</strong> souterraine, dans le Yorkshire, ferme : deux siècles '
                       'd’histoire minière s’achèvent.')},
            {'date': '1er mai 1851', 'sens': 'v', 'titre': 'La Grande Exposition',
             'texte': ('Au <strong>Crystal Palace</strong> de Londres, le pays montre au monde ses machines : environ six millions '
                       'de visiteurs viennent voir l’« atelier du monde ».')},
            {'date': '17 juil. 1761', 'sens': 'v', 'titre': 'Le canal de Bridgewater',
             'texte': ('Un <strong>canal</strong> amène à Manchester le charbon des mines du duc de Bridgewater : son prix y est '
                       'divisé par deux.')},
            {'date': '1709', 'sens': 'v', 'titre': 'Le fer fondu au coke',
             'texte': ('À <strong>Coalbrookdale</strong>, Abraham Darby fond le fer avec du coke, tiré du charbon, au lieu du '
                       'charbon de bois : la métallurgie peut grandir sans raser les forêts.')},
        ],
        'article_resume': ('Plus d’<strong>un million</strong> de jeunes Britanniques n’ont ni emploi ni formation ; le 17 novembre '
                           '2026, le gouvernement d’Andy Burnham leur promet une <strong>garantie</strong> d’opportunités et de '
                           'soutien.'),
        'sources': [
            {'date': '29 juil. 2026',
             'texte': ('En 2025, le pays n’extrait plus que 120 000 tonnes de <strong>charbon</strong>, 99 % de moins qu’il y a '
                       'dix ans, et sa <strong>consommation</strong> a chuté de 56 % en un an.')},
            {'date': '4 juin 2026',
             'texte': ('La démolition de la centrale de <strong>Ratcliffe-on-Soar</strong> est confiée à Erith pour quatre ans ; '
                       'ses <strong>tours de refroidissement</strong> ne tomberont pas avant 2029.')},
            {'date': '19 mars 2026',
             'texte': ('La <strong>stratégie pour l’acier</strong> veut porter jusqu’à la moitié la part de l’acier fabriqué au pays, '
                       'contre 30 %, grâce aux <strong>fours électriques</strong> qui recyclent la ferraille.')},
        ],
    },
    'en': {
        'hauteur_idees': 541,
        'ligne': 'United Kingdom · Fiche 02 · 10-minute read',
        'maj': '13 December 2026',
        'titre_h1': 'The Industrial<br>Revolution',
        'intro': ('The <strong>Industrial Revolution</strong> began in Britain around 1760: machines, driven by water and then by '
                  '<strong>steam</strong> and coal, replaced work done by hand. Within a century, a nation of farmers became the '
                  'world’s first land of <strong>factories</strong> and cities. It built British wealth and power, and left '
                  'behind landscapes, towns and a <strong>working class</strong> that still shape the country.'),
        'citation': ('“And was Jerusalem builded here / Among these dark Satanic <span style="white-space:nowrap">Mills?”</span>'),
        'citation_src': 'William Blake, poet, preface to Milton, a poem dated 1804',
        'heros_alt': 'Painting: tall orange flames and smoke rise from an ironworks at night, above houses, horses and carts',
        'heros_legende': 'Coalbrookdale, Shropshire, 1801: the valley’s blast furnaces light up the night, in the cradle of coal-fired ironmaking.',
        'heros_credit': 'Painting: Philip James de Loutherbourg / Science Museum, public domain',
        'idees': [
            {'annee': '1769', 'repere': 'James Watt’s patent',
             'titre': 'Britain industrialised first because it had it all: coal, capital, markets and inventors.',
             'texte': ('Britain had <strong>coal</strong> close to the surface, banks, and an empire that supplied cotton and bought '
                       'finished goods. Wages were high and coal was cheap, so replacing workers with <strong>machines</strong> '
                       'paid off. In 1769, James Watt patented a far more efficient <strong>steam engine</strong>.'),
             'legende': 'Edinburgh, 2010: a 1786 Boulton & Watt steam engine, which once drove a London brewery, at the National Museum of Scotland.',
             'credit': 'Photo: Tony Hisgett, CC BY 2.0',
             'cours': ['Why did industry take off in England rather than in France or China? The country had <strong>coal</strong> close to the surface, merchants grown rich on trade, and an empire that supplied cotton and bought finished goods. Above all, wages were high and energy was cheap, so replacing workers with coal-burning <strong>machines</strong> paid off.', 'Steam began in the mines: from 1712, <b class="exm">the Newcomen engine</b> pumped out the water that flooded the pits. It devoured coal, but at the pithead coal cost next to nothing. <b class="prs" data-p="watt">James Watt</b> made it far more efficient, and the industrialist Matthew Boulton funded its production: <b class="exm">the Boulton & Watt partnership</b>, founded in 1775 near Birmingham, brought <strong>invention and capital</strong> together. Steam could now leave the mine and drive the mills.']},
            {'annee': '1771', 'repere': 'The Cromford mill',
             'titre': 'The factory replaced the workshop: cotton became the first modern industry.',
             'texte': ('At Cromford, Richard Arkwright brought machines, river power and workers, often children, under one roof, '
                       'all on the same hours: the <strong>factory</strong> was born. Manchester clothed the world with '
                       '<strong>cotton</strong> grown largely by <strong>enslaved people</strong> in America.'),
             'legende': 'England, 1835: a power-loom weaving shed, where women tend rows of looms driven by belts.',
             'credit': 'Engraving after Thomas Allom, public domain',
             'cours': ['Before the factory, people spun and wove at home, at the family’s pace, for a merchant who supplied the raw material. The new <strong>spinning machines</strong>, too big and too costly for a cottage, demanded a new place: the <strong>factory</strong>, where workers followed the pace of the machine and the bell. Light, cheap and easy to mechanise, <strong>cotton</strong> became the first mass industry.', 'The model was born in Derbyshire: <b class="exm">the Cromford mill</b>, built by <b class="prs" data-p="arkwright">Richard Arkwright</b>, ran day and night on water power and child labour. But this success rested on cotton grown by <strong>enslaved people</strong> in the American South. When the Civil War cut off supplies, <b class="exm">the Cotton Famine</b> shut the mills and plunged Lancashire into <strong>poverty</strong>.']},
            {'annee': '1830', 'repere': '15 Sept · The Liverpool-Manchester line',
             'titre': 'The railway shrank the country: it linked mines, factories and ports, and created a national market.',
             'texte': ('The Liverpool-Manchester line was the first to link two big cities with <strong>steam locomotives</strong>, '
                       'for passengers and goods alike. Within twenty years, <strong>tracks</strong> covered the country. Trains '
                       'brought coal to the mills and cotton to the ports, and imposed the same <strong>time</strong> '
                       'everywhere.'),
             'legende': 'Liverpool-Manchester line, 1831: a steam locomotive and its train, surrounded by passengers, in a hand-coloured print.',
             'credit': 'Aquatint: S. G. Hughes and H. Pyall after T. T. Bury, public domain',
             'cours': ['In the early nineteenth century, goods travelled slowly, by road or by canal. The first rails served the mines, where horses pulled wagons of coal. With the <strong>steam locomotive</strong>, rail became a network linking mines to mills and mills to ports: the country became a single <strong>national market</strong>.', 'The turning point was <b class="exm">the Liverpool-Manchester line</b>, opened in 1830 between the great cotton port and its mills. Built by <b class="prs" data-p="stephenson">George Stephenson</b>, it carried passengers and goods to a <strong>fixed timetable</strong>, and its success set off line-building across the country. Trains even changed time itself: to keep to their timetables, companies imposed <b class="exm">Greenwich time</b> on all their stations, whereas each town had lived by its own <strong>solar time</strong>.']},
            {'annee': '1842', 'repere': 'The Chadwick report',
             'titre': 'Progress had a human cost: slums, epidemics and child labour, which the state eventually regulated.',
             'texte': ('Towns grew too fast: workers crowded into <strong>slums</strong> with no sewers, where cholera killed. '
                       'Children worked from a very young age in mines and mills. After official inquiries, <strong>Factory '
                       'Acts</strong>, from 1833 onwards, gradually limited <strong>child labour</strong>.'),
             'legende': 'London, 1872: crowded working-class houses and their tiny yards, seen from a railway viaduct.',
             'credit': 'Engraving: Gustave Doré, public domain',
             'cours': ['Industrial towns grew faster than their sewers. Workers crowded into damp <strong>slums</strong>, around courts where wells stood next to privies, and cholera struck again and again. In mills and mines alike, the days were long and <strong>children</strong> started work very young. In Manchester, the young <b class="prs" data-p="engels">Friedrich Engels</b> described this misery and saw in it the birth of a <strong>working class</strong>.', 'The state, long faithful to <strong>laissez-faire</strong>, eventually stepped in, prompted by official inquiries. <b class="exm">The Factory Act of 1833</b> banned children under nine from textile mills and created <strong>inspectors</strong> to enforce it. In 1842, <b class="exm">the Chadwick report</b> showed that filthy towns killed: it led to the first <strong>Public Health Act</strong>, in 1848.']},
            {'annee': '2024', 'repere': '30 Sept · The last coal power station closes',
             'titre': 'The first industrial nation was also the first to deindustrialise.',
             'texte': ('Industry employed <strong>one worker in three</strong> in 1970; fewer than one in ten today. Mines, '
                       'shipyards and steelworks in the <strong>North</strong>, Wales and Scotland have closed. A '
                       'symbol: the country that launched the age of <strong>coal</strong> shut its last coal power station in '
                       '2024.'),
             'legende': 'Near Ratcliffe-on-Soar, Nottinghamshire, 21 January 2011: the cooling towers of the country’s last coal-fired power station.',
             'credit': 'Photo: Malcolm Neal, CC BY-SA 2.0',
             'cours': ['Industry employed <strong>one worker in three</strong> in 1970; fewer than one in ten today. Undercut by Germany, Japan and then Asia, the mines, shipyards, steelworks and car plants of the North, the Midlands, Wales and Scotland closed one after another. Britain now lives mainly off <strong>services</strong>, and its old <strong>industrial heartlands</strong> have never fully recovered: towns built around the pit, the mill or the car plant lost their jobs and, with them, their sense of purpose.', 'In 2005, <b class="exm">the collapse of MG Rover</b>, the last big British-owned carmaker, emptied the vast Longbridge plant near Birmingham. The strongest symbol came from energy: the country that launched the age of coal closed <b class="exm">Ratcliffe-on-Soar</b>, its last coal-fired power station, in 2024, <strong>142 years</strong> after the first, opened by Edison in London in 1882.']},
        ],
        'chiffres': [
            {'etiquette': 'Share of world manufacturing output', 'grand': '22.9%',
             'barres': [('In 1750', '1.9%', 1.9, 'e'), ('In 1880', '22.9%', 22.9, 'r')],
             'texte': ('In 1880, Britain made nearly <strong>a quarter of the world’s manufactured goods</strong>: it was the '
                       '“<strong>workshop of the world</strong>”, far ahead of the United States and Germany.')},
            {'etiquette': 'Town dwellers in England and Wales', 'grand': '77%',
             'barres': [('In 1801', '34%', 34, 'e'), ('In 1851', '50%', 50, 'e'), ('In 1901', '77%', 77, 'r')],
             'texte': ('In 1851, for the first time anywhere, <strong>town dwellers</strong> were as many as country people; fifty '
                       'years later, they made up more than three quarters.')},
            {'etiquette': 'Average age at death in Manchester, 1842', 'grand': '17 years', 'taille': 44,
             'barres': [('Labourers', '17 years', 17, 'r'), ('Gentry', '38 years', 38, 'e')],
             'texte': ('Dragged down by <strong>child mortality</strong>, this average shows the class gap: labourers died on '
                       'average twenty years earlier than the <strong>gentry</strong>.')},
            {'etiquette': 'Coal mined, in million tonnes', 'grand': '292 Mt',
             'barres': [('In 1913', '292 Mt', 292, 'e'), ('In 2025', '0.12 Mt', 0.12, 'r')],
             'texte': ('Coal was the <strong>engine</strong> of industry: over a million miners in 1913. Today, output has almost '
                       '<strong>vanished</strong>.')},
        ],
        'dates_s': 'the most recent first: when the country industrialises, and when it deindustrialises',
        'sens': {'v': '▲ The country industrialises', 'r': '▼ The country deindustrialises'},
        'dates': [
            {'date': '16 July 2026', 'sens': 'r', 'titre': 'British Steel nationalised',
             'texte': ('The state takes control of the <strong>Scunthorpe</strong> steelworks, whose blast furnaces are the last '
                       'in the country, to prevent its <strong>closure</strong>.')},
            {'date': '18 Dec 2015', 'sens': 'r', 'titre': 'Kellingley, the last deep mine',
             'texte': ('The last major underground <strong>coal mine</strong>, in Yorkshire, closes: two centuries of mining '
                       'history come to an end.')},
            {'date': '1 May 1851', 'sens': 'v', 'titre': 'The Great Exhibition',
             'texte': ('At the <strong>Crystal Palace</strong> in London, Britain shows its machines to the world: around six '
                       'million visitors come to see the “workshop of the world”.')},
            {'date': '17 July 1761', 'sens': 'v', 'titre': 'The Bridgewater Canal',
             'texte': ('A <strong>canal</strong> brings coal from the Duke of Bridgewater’s mines to Manchester: its price there '
                       'is cut by half.')},
            {'date': '1709', 'sens': 'v', 'titre': 'Iron smelted with coke',
             'texte': ('At <strong>Coalbrookdale</strong>, Abraham Darby smelts iron with coke, made from coal, instead of '
                       'charcoal: ironmaking can grow without stripping the forests.')},
        ],
        'article_resume': ('More than <strong>a million</strong> young Britons are not in work, education or training; on 17 '
                           'November 2026, Andy Burnham’s government promised them a <strong>guarantee</strong> of opportunity '
                           'and support.'),
        'sources': [
            {'date': '29 July 2026',
             'texte': ('In 2025, Britain mined just 120,000 tonnes of <strong>coal</strong>, 99% less than ten years earlier, and '
                       'its <strong>coal use</strong> fell by 56% in a year.')},
            {'date': '4 June 2026',
             'texte': ('Erith is hired for the four-year demolition of the <strong>Ratcliffe-on-Soar</strong> power station; its '
                       '<strong>cooling towers</strong> will not come down before 2029.')},
            {'date': '19 Mar 2026',
             'texte': ('The <strong>steel strategy</strong> aims to raise the share of steel made at home to up to half, from 30%, '
                       'thanks to <strong>electric arc furnaces</strong> that recycle scrap.')},
        ],
    },
}


# Exemples expliqués (maquette R1, décembre 2026) : une entrée par <b class="exm"> du cours, dans l'ordre.
# Chaque explication : où et quand, titre, un visuel propre à l'exemple, le récit (qui ne redit pas le visuel)
# et une phrase en anglais à réutiliser dans une copie.
def _e(quand, titre, visuel, recit, en):
    return {'quand': quand, 'titre': titre, 'visuel': visuel, 'recit': recit, 'en': en}

EN_EX = [
    ['The steam engine was born in the coal mines: the Newcomen engine of 1712 pumped water out of the pits, where fuel cost almost nothing.',
     'The Boulton & Watt partnership of 1775 shows that invention only became industry when it met capital and enterprise.'],
    ['Arkwright’s Cromford mill, which ran day and night with child workers, is often seen as the first modern factory.',
     'The Lancashire Cotton Famine of the 1860s revealed how deeply British industry depended on cotton picked by enslaved people.'],
    ['Opened in 1830, the Liverpool and Manchester Railway was the first intercity line worked by steam locomotives to a timetable.',
     'Railways imposed a single national time on Britain: Greenwich Mean Time became the legal time in 1880.'],
    ['The Factory Act of 1833 marked the state’s first real intervention in industry, with inspectors to enforce limits on child labour.',
     'Edwin Chadwick’s 1842 report linked disease to filthy living conditions and paved the way for the 1848 Public Health Act.'],
    ['The collapse of MG Rover in 2005 symbolised the decline of Britain’s once-mighty car industry.',
     'When Ratcliffe-on-Soar closed in 2024, Britain became the first G7 country to stop generating electricity from coal.'],
]

EXPL_FR = [
    [_e('Près de Dudley (Midlands) · 1712', 'La machine de Newcomen',
        [('duo', ('Le problème', 'Plus les mines de charbon s’enfoncent, plus elles se remplissent d’eau : chevaux et seaux ne suffisent plus.'),
                 ('La solution', 'Une machine à vapeur actionne une pompe au-dessus du puits, jour et nuit.'))],
        'La machine de Thomas Newcomen n’utilise pas la poussée de la vapeur : on remplit un cylindre de vapeur, on le refroidit d’un jet d’eau froide, et le <b>vide</b> ainsi créé fait descendre le piston qui actionne la pompe. Lente et gourmande, elle n’est rentable que là où le combustible est presque gratuit, au pied du puits. Voilà pourquoi la vapeur naît dans un <b>pays de mines</b>.',
        EN_EX[0][0]),
     _e('Birmingham · 1775', 'L’association Boulton & Watt',
        [('chiffres', [('496', 'machines construites de 1775 à 1800', True), ('1/3', 'du charbon économisé, payé aux associés', False),
                       ('2011', 'les deux hommes sur le billet de 50 £', False)])],
        'Watt a l’idée, mais pas l’argent pour fabriquer ses machines. Matthew Boulton, riche fabricant de boutons et de boucles, lui ouvre son usine de Soho, ses ouvriers qualifiés et ses clients. Leur trouvaille commerciale : le client paie selon le <b>charbon économisé</b> par rapport à une machine de Newcomen. L’association montre qu’une invention ne devient une industrie qu’avec un <b>entrepreneur</b> pour la financer et la vendre.',
        EN_EX[0][1])],
    [_e('Cromford (Derbyshire) · 1771', 'La filature de Cromford',
        [('frise', [('1769', 'Arkwright fait breveter sa machine à filer.', False), ('1771', 'Il ouvre sa filature à Cromford, mue par l’eau.', True),
                    ('1776', 'Une seconde filature, plus grande, à côté.', False), ('2001', 'La vallée de la Derwent inscrite au patrimoine mondial.', False)])],
        'Deux équipes se relaient de jour et de nuit, au son d’une cloche, et les grilles ferment à l’heure. Le patron embauche des <b>enfants</b> dès sept ans : à la fin de la vie d’Arkwright, ils forment près des deux tiers du personnel. Faute de main-d’œuvre sur place, il bâtit des maisons et une école : le <b>village ouvrier</b>, où le patron loge, éduque et surveille, est né.',
        EN_EX[1][0]),
     _e('Lancashire · 1861-1865', 'La famine du coton',
        [('chiffres', [('≈ 80 %', 'du coton brut importé venait des États-Unis', True), ('31 déc. 1862', 'les ouvriers de Manchester soutiennent le Nord', False)])],
        'Pour priver le Sud de ses revenus, la marine du Nord bloque ses ports : le coton n’arrive plus et les filatures ferment l’une après l’autre. Des familles entières vivent de la <b>charité</b>. Pourtant, réunis au Free Trade Hall, des ouvriers de Manchester choisissent de soutenir Lincoln contre l’<b>esclavage</b> ; il les en remercie par une lettre en janvier 1863. Londres pousse alors l’Inde et l’Égypte à cultiver du coton.',
        EN_EX[1][1])],
    [_e('Entre Liverpool et Manchester · 15 septembre 1830', 'La ligne Liverpool-Manchester',
        [('duo', ('Avant 1830', 'Le coton remonte lentement du port aux filatures, par la route ou par le canal.'),
                 ('Après 1830', 'Des locomotives tirent des trains à heures fixes, pour les voyageurs comme pour les marchandises.'))],
        'Pour poser les rails, Stephenson doit traverser Chat Moss, une tourbière qui semblait sans fond : il y fait littéralement <b>flotter</b> la voie. Le jour de l’inauguration, le député William Huskisson descend de son wagon et est renversé par la locomotive Rocket ; il meurt le soir même. Son accident, raconté dans le monde entier, fait aussi connaître une nouveauté : le <b>transport rapide</b> sur de longues distances.',
        EN_EX[2][0]),
     _e('Grande-Bretagne · 1840-1880', 'L’heure de Greenwich',
        [('frise', [('Novembre 1840', 'La Great Western Railway règle ses horloges sur Londres.', False),
                    ('1er décembre 1847', 'Les compagnies London and North Western et Caledonian suivent.', False),
                    ('2 août 1880', 'L’heure de Greenwich devient l’heure légale de toute la Grande-Bretagne.', True)])],
        'Avant le train, chaque ville règle ses horloges sur le soleil : midi tombe à Bristol une dizaine de minutes après Londres. Avec des trains qui traversent le pays en quelques heures, ces décalages rendent les <b>horaires</b> incompréhensibles. L’horloge de l’ancienne Bourse aux grains de Bristol porte encore deux aiguilles des minutes : l’une pour l’heure locale, l’autre pour l’heure du <b>chemin de fer</b>.',
        EN_EX[2][1])],
    [_e('Westminster · 1833', 'La loi sur les usines de 1833',
        [('liste', 'Ce que prévoit la loi', ['Pas d’enfant de moins de 9 ans dans les filatures', 'Avant 13 ans : 9 heures par jour au plus',
                                            'Deux heures d’école par jour', 'Quatre inspecteurs pour tout le pays'], 3)],
        'Des lois sur le travail des enfants existaient déjà, mais personne ne venait vérifier. La vraie nouveauté est l’<b>inspecteur</b>, qui peut entrer à tout moment dans une filature. Quatre hommes pour des milliers d’usines : la loi est souvent contournée. Mais le principe est posé : l’État a le droit de régler ce qui se passe <b>dans l’usine</b>, pour protéger les plus faibles.',
        EN_EX[3][0]),
     _e('Londres · 1842', 'Le rapport Chadwick',
        [('duo', ('Le constat', 'Eau souillée, ordures, pas d’égouts : la maladie vient de la saleté des quartiers pauvres.'),
                 ('Le remède', 'Des égouts, de l’eau propre et des autorités chargées de la santé dans les villes.'))],
        'Edwin Chadwick, haut fonctionnaire, fait enquêter dans tout le pays. Ses conclusions dérangent : le gouvernement refuse de publier le rapport en son nom, et Chadwick le publie à ses frais. Il se vend ou se distribue à quelque <b>20 000 exemplaires</b>. Chadwick croit que la maladie vient des mauvaises odeurs, une théorie fausse, mais son remède, <b>assainir les villes</b>, sauve des vies.',
        EN_EX[3][1])],
    [_e('Longbridge (Birmingham) · 8 avril 2005', 'La chute de MG Rover',
        [('chiffres', [('10 £', 'prix de vente de Rover par BMW en 2000', False), ('≈ 6 000', 'emplois perdus à Longbridge', True)])],
        'Rover, héritier de l’industrie automobile britannique, appartient à l’allemand BMW, qui s’en débarrasse en 2000. Repris par quatre hommes d’affaires, le groupe perd de l’argent ; quand un accord avec le chinois SAIC échoue, il fait <b>faillite</b>. La marque MG est rachetée par un groupe chinois, et des milliers d’emplois disparaissent aussi chez les <b>sous-traitants</b> des Midlands.',
        EN_EX[4][0]),
     _e('Nottinghamshire · 30 septembre 2024', 'La centrale de Ratcliffe-on-Soar',
        [('duo', ('En 2012', 'Le charbon produit près de 40 % de l’électricité du pays.'),
                 ('Fin 2024', 'Il n’en produit plus du tout.'))],
        'Mise en service à la fin des années 1960, la centrale a brûlé du charbon pendant plus d’un demi-siècle. Sa dernière livraison arrive en juin 2024 ; trois mois plus tard, l’ultime équipe arrête les chaudières. Le Royaume-Uni devient le premier pays du <b>G7</b> à ne plus produire d’électricité avec du charbon, là même où l’<b>âge du charbon</b> avait commencé.',
        EN_EX[4][1])],
]
for _ti, _ex in zip(TEXTE['fr']['idees'], EXPL_FR):
    _ti['expl'] = _ex

# Les personnes du cours (nom en bleu, survol = qui est-ce), marquées <b class="prs" data-p="..."> dans le cours.
TEXTE['fr']['personnes'] = {
    'watt': {'nom': 'James Watt', 'role': 'Ingénieur écossais · 1736-1819', 'img': 'p_watt', 'cadre': '50% 40%',
             'visuel': [('frise', [('1764', 'Il répare une maquette de machine de Newcomen pour l’université de Glasgow.', False),
                                   ('1765', 'Il imagine le condenseur séparé.', True), ('Aujourd’hui', 'Le watt, unité de puissance, porte son nom.', False)])],
             'recit': 'Fabricant d’instruments à l’université de Glasgow, il comprend que la machine de Newcomen gaspille son charbon à refroidir puis réchauffer sans cesse le même cylindre. Son idée : condenser la vapeur dans une <b>chambre séparée</b>, pour que le cylindre reste chaud. La machine consomme alors bien moins de charbon et peut s’installer <b>loin des mines</b>.',
             'en': 'James Watt’s separate condenser made the steam engine efficient enough to work far from the coalfields.'},
    'arkwright': {'nom': 'Richard Arkwright', 'role': 'Industriel du coton · 1732-1792', 'img': 'p_arkwright', 'cadre': '50% 45%',
                  'visuel': [('chiffres', [('Barbier', 'son premier métier', False), ('1786', 'il est fait chevalier', False), ('500 000 £', 'sa fortune à sa mort', True)])],
                  'recit': 'Né à Preston dans une famille modeste, il commence comme barbier et perruquier. Plus qu’un inventeur, c’est un <b>organisateur</b> : il réunit les machines, la force de l’eau et une main-d’œuvre disciplinée, puis reproduit le modèle de Cromford dans d’autres filatures, jusqu’à New Lanark, en Écosse. Il incarne le <b>self-made man</b> de l’industrie naissante.',
                  'en': 'Richard Arkwright was less an inventor than an organiser: he combined machines, water power and disciplined labour into the factory system.'},
    'stephenson': {'nom': 'George Stephenson', 'role': 'Ingénieur des chemins de fer · 1781-1848', 'img': 'p_stephenson', 'cadre': '50% 35%',
                   'visuel': [('frise', [('1814', 'Sa première locomotive tire le charbon d’une mine de Killingworth.', False),
                                         ('1825', 'Il conduit la Locomotion à l’ouverture de la ligne Stockton-Darlington.', False),
                                         ('1829', 'Sa Rocket, construite avec son fils Robert, gagne le concours de Rainhill.', True)])],
                   'recit': 'Fils d’un chauffeur de machine dans une mine, il ne sait pas lire jusqu’à dix-huit ans et paie des cours du soir pour apprendre. Mécanicien devenu ingénieur, il construit locomotives et lignes. L’écartement qu’il choisit pour ses rails, 1,435 mètre, devient la <b>norme</b> de la plupart des chemins de fer du monde : on le surnomme le « <b>père des chemins de fer</b> ».',
                   'en': 'George Stephenson, a self-taught miner’s son, became the “Father of Railways”: his track gauge is still the world standard.'},
    'engels': {'nom': 'Friedrich Engels', 'role': 'Penseur allemand · 1820-1895', 'img': 'p_engels', 'cadre': '50% 40%',
               'visuel': [('duo', ('Ce qu’il voit', 'Little Ireland, à Manchester : un « horrible petit taudis ».'),
                                  ('Ce qu’il en conclut', 'La misère n’est pas un accident : elle naît du système industriel lui-même.'))],
               'recit': 'Fils d’un riche industriel du textile, il est envoyé en 1842 à Manchester pour travailler dans l’entreprise de son père. Ce bourgeois parcourt les quartiers ouvriers et publie en 1845 <b>La Situation de la classe laborieuse en Angleterre</b>. Trois ans plus tard, il écrit avec Karl Marx le <b>Manifeste du Parti communiste</b> : Manchester a nourri la critique du capitalisme.',
               'en': 'Engels’s The Condition of the Working Class in England (1845) turned Manchester into the symbol of industrial misery.'},
}


EXPL_EN = [
    [_e('Near Dudley (Midlands) · 1712', 'The Newcomen engine',
        [('duo', ('The problem', 'The deeper the coal mines went, the more they flooded: horses and buckets were no longer enough.'),
                 ('The solution', 'A steam engine worked a pump above the shaft, day and night.'))],
        'Thomas Newcomen’s engine did not use the push of steam: a cylinder was filled with steam, cooled with a jet of cold water, and the <b>vacuum</b> this created pulled down the piston that worked the pump. Slow and greedy, it only paid where fuel was almost free, at the pithead. That is why steam power was born in a <b>land of mines</b>.',
        EN_EX[0][0]),
     _e('Birmingham · 1775', 'The Boulton & Watt partnership',
        [('chiffres', [('496', 'engines built from 1775 to 1800', True), ('1/3', 'of the coal saved, paid to the partners', False),
                       ('2011', 'both men on the £50 note', False)])],
        'Watt had the idea, but not the money to build his engines. Matthew Boulton, a wealthy maker of buttons and buckles, gave him his Soho works, his skilled workers and his customers. Their commercial trick: customers paid according to the <b>coal saved</b> compared with a Newcomen engine. The partnership shows that an invention only becomes an industry with an <b>entrepreneur</b> to fund and sell it.',
        EN_EX[0][1])],
    [_e('Cromford (Derbyshire) · 1771', 'The Cromford mill',
        [('frise', [('1769', 'Arkwright patents his spinning frame.', False), ('1771', 'He opens his water-powered mill at Cromford.', True),
                    ('1776', 'A second, larger mill next door.', False), ('2001', 'The Derwent Valley becomes a World Heritage Site.', False)])],
        'Two shifts took turns day and night, to the sound of a bell, and the gates shut on the hour. Arkwright hired <b>children</b> from the age of seven: by the end of his life, they made up nearly two thirds of the workforce. Short of local labour, he built houses and a school: the <b>factory village</b>, where the employer housed, taught and watched over his workers, was born.',
        EN_EX[1][0]),
     _e('Lancashire · 1861-1865', 'The Cotton Famine',
        [('chiffres', [('≈ 80%', 'of raw cotton imports came from the United States', True), ('31 Dec. 1862', 'Manchester workers back the North', False)])],
        'To starve the South of income, the Union navy blockaded its ports: cotton stopped arriving and the mills closed one after another. Whole families lived on <b>charity</b>. Yet at the Free Trade Hall, Manchester cotton workers chose to back Lincoln against <b>slavery</b>; he thanked them in a letter in January 1863. London then pushed India and Egypt to grow cotton.',
        EN_EX[1][1])],
    [_e('Between Liverpool and Manchester · 15 September 1830', 'The Liverpool-Manchester line',
        [('duo', ('Before 1830', 'Cotton moved slowly from the port to the mills, by road or by canal.'),
                 ('After 1830', 'Locomotives hauled trains to fixed times, for passengers and goods alike.'))],
        'To lay the track, Stephenson had to cross Chat Moss, a peat bog that seemed bottomless: he literally <b>floated</b> the line across it. On opening day, the MP William Huskisson stepped down from his carriage and was struck by the locomotive Rocket; he died that night. His accident, reported around the world, also made a novelty famous: <b>fast travel</b> over long distances.',
        EN_EX[2][0]),
     _e('Great Britain · 1840-1880', 'Greenwich time',
        [('frise', [('November 1840', 'The Great Western Railway sets its clocks to London time.', False),
                    ('1 December 1847', 'The London and North Western and the Caledonian follow.', False),
                    ('2 August 1880', 'Greenwich time becomes the legal time across Great Britain.', True)])],
        'Before the railway, each town set its clocks by the sun: noon came to Bristol about ten minutes after London. With trains crossing the country in a few hours, these gaps made <b>timetables</b> baffling. The clock on Bristol’s old Corn Exchange still has two minute hands: one for local time, the other for <b>railway time</b>.',
        EN_EX[2][1])],
    [_e('Westminster · 1833', 'The Factory Act of 1833',
        [('liste', 'What the Act provides', ['No child under 9 in textile mills', 'Under 13: 9 hours a day at most',
                                            'Two hours of schooling a day', 'Four inspectors for the whole country'], 3)],
        'Laws on child labour already existed, but nobody came to check. The real novelty was the <b>inspector</b>, who could enter a mill at any time. Four men for thousands of factories: the Act was often dodged. But the principle was set: the state had the right to regulate what happened <b>inside the factory</b>, to protect the weakest.',
        EN_EX[3][0]),
     _e('London · 1842', 'The Chadwick report',
        [('duo', ('The finding', 'Foul water, rubbish, no sewers: disease came from the filth of poor districts.'),
                 ('The remedy', 'Sewers, clean water and bodies in charge of public health in the towns.'))],
        'Edwin Chadwick, a senior civil servant, had conditions investigated across the country. His findings were awkward: the government refused to publish the report in its name, so Chadwick published it at his own expense. Some <b>20,000 copies</b> were sold or given away. Chadwick believed disease came from foul smells, a wrong theory, but his remedy, <b>cleaning up the towns</b>, saved lives.',
        EN_EX[3][1])],
    [_e('Longbridge (Birmingham) · 8 April 2005', 'The collapse of MG Rover',
        [('chiffres', [('£10', 'what BMW sold Rover for in 2000', False), ('≈ 6,000', 'jobs lost at Longbridge', True)])],
        'Rover, heir to the British car industry, belonged to Germany’s BMW, which offloaded it in 2000. Taken over by four businessmen, the group lost money; when a deal with China’s SAIC fell through, it went <b>bust</b>. The MG brand was bought by a Chinese group, and thousands more jobs vanished among the Midlands’ <b>suppliers</b>.',
        EN_EX[4][0]),
     _e('Nottinghamshire · 30 September 2024', 'Ratcliffe-on-Soar power station',
        [('duo', ('In 2012', 'Coal generated nearly 40% of the country’s electricity.'),
                 ('Late 2024', 'It generates none at all.'))],
        'Commissioned in the late 1960s, the station burned coal for more than half a century. Its last delivery arrived in June 2024; three months later, the final shift shut down the boilers. Britain became the first <b>G7</b> country to stop generating electricity from coal, in the very place where the <b>age of coal</b> had begun.',
        EN_EX[4][1])],
]
for _ti, _ex in zip(TEXTE['en']['idees'], EXPL_EN):
    _ti['expl'] = _ex

TEXTE['en']['personnes'] = {
    'watt': {'nom': 'James Watt', 'role': 'Scottish engineer · 1736-1819', 'img': 'p_watt', 'cadre': '50% 40%',
             'visuel': [('frise', [('1764', 'He repairs a model Newcomen engine for the University of Glasgow.', False),
                                   ('1765', 'He comes up with the separate condenser.', True), ('Today', 'The watt, the unit of power, bears his name.', False)])],
             'recit': 'An instrument maker at the University of Glasgow, he realised that the Newcomen engine wasted its coal by cooling and reheating the same cylinder over and over. His idea: condense the steam in a <b>separate chamber</b>, so that the cylinder stayed hot. The engine then burned far less coal and could be set up <b>far from the mines</b>.',
             'en': 'James Watt’s separate condenser made the steam engine efficient enough to work far from the coalfields.'},
    'arkwright': {'nom': 'Richard Arkwright', 'role': 'Cotton industrialist · 1732-1792', 'img': 'p_arkwright', 'cadre': '50% 45%',
                  'visuel': [('chiffres', [('Barber', 'his first trade', False), ('1786', 'he is knighted', False), ('£500,000', 'his fortune at his death', True)])],
                  'recit': 'Born in Preston to a modest family, he started out as a barber and wig-maker. More an <b>organiser</b> than an inventor, he brought together machines, water power and a disciplined workforce, then copied the Cromford model in other mills, as far as New Lanark, in Scotland. He embodies the <b>self-made man</b> of early industry.',
                  'en': 'Richard Arkwright was less an inventor than an organiser: he combined machines, water power and disciplined labour into the factory system.'},
    'stephenson': {'nom': 'George Stephenson', 'role': 'Railway engineer · 1781-1848', 'img': 'p_stephenson', 'cadre': '50% 35%',
                   'visuel': [('frise', [('1814', 'His first locomotive hauls coal at a Killingworth colliery.', False),
                                         ('1825', 'He drives Locomotion at the opening of the Stockton and Darlington line.', False),
                                         ('1829', 'His Rocket, built with his son Robert, wins the Rainhill trials.', True)])],
                   'recit': 'The son of a fireman at a colliery engine, he could not read until he was eighteen and paid for night classes to learn. A mine mechanic turned engineer, he built locomotives and lines. The gauge he chose for his track, 4 feet 8½ inches, became the <b>standard</b> for most of the world’s railways: he is known as the “<b>Father of Railways</b>”.',
                   'en': 'George Stephenson, a self-taught miner’s son, became the “Father of Railways”: his track gauge is still the world standard.'},
    'engels': {'nom': 'Friedrich Engels', 'role': 'German thinker · 1820-1895', 'img': 'p_engels', 'cadre': '50% 40%',
               'visuel': [('duo', ('What he saw', 'Little Ireland, in Manchester: a “horrid little slum”.'),
                                  ('What he concluded', 'Poverty is no accident: it springs from the industrial system itself.'))],
               'recit': 'The son of a wealthy textile manufacturer, he was sent to Manchester in 1842 to work in his father’s firm. This young bourgeois walked the working-class districts and in 1845 published <b>The Condition of the Working Class in England</b>. Three years later, he wrote the <b>Communist Manifesto</b> with Karl Marx: Manchester had fed the critique of capitalism.',
               'en': 'Engels’s The Condition of the Working Class in England (1845) turned Manchester into the symbol of industrial misery.'},
}
