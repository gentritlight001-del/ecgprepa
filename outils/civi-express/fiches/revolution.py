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
"""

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
        'ligne': 'Royaume-Uni · Fiche 02 · à lire en 5 minutes',
        'maj': '8 décembre 2026',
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
             'credit': 'Photo : Tony Hisgett, CC BY 2.0'},
            {'annee': '1771', 'repere': 'La filature de Cromford',
             'titre': 'L’usine remplace l’atelier : le coton devient la première industrie moderne.',
             'texte': ('À Cromford, Richard Arkwright réunit sous un même toit les machines, la force de la rivière et des '
                       'ouvriers, souvent des enfants, soumis aux mêmes horaires : c’est la naissance de l’<strong>usine</strong>. '
                       'Manchester habille le monde avec un <strong>coton</strong> cultivé en grande partie par des '
                       '<strong>esclaves</strong> en Amérique.'),
             'legende': 'Angleterre, 1835 : une salle de tissage mécanique, où des ouvrières surveillent des rangées de métiers à tisser entraînés par des courroies.',
             'credit': 'Gravure d’après Thomas Allom, domaine public'},
            {'annee': '1830', 'repere': '15 sept. · La ligne Liverpool-Manchester',
             'titre': 'Le chemin de fer rétrécit le pays : il relie mines, usines et ports en un marché national.',
             'texte': ('La ligne Liverpool-Manchester est la première à relier deux grandes villes avec des <strong>locomotives '
                       'à vapeur</strong>, pour les voyageurs comme pour les marchandises. En vingt ans, le pays se couvre de '
                       '<strong>rails</strong>. Le train apporte le charbon aux usines et le coton aux ports, et impose partout '
                       'la même <strong>heure</strong>.'),
             'legende': 'Ligne Liverpool-Manchester, 1831 : une locomotive à vapeur et son train, entourés de voyageurs, sur une gravure coloriée.',
             'credit': 'Aquatinte : S. G. Hughes et H. Pyall d’après T. T. Bury, domaine public'},
            {'annee': '1842', 'repere': 'Le rapport Chadwick',
             'titre': 'Le progrès a un coût humain : taudis, épidémies et travail des enfants, que l’État finit par encadrer.',
             'texte': ('Les villes grandissent trop vite : les ouvriers s’entassent dans des <strong>taudis</strong> sans égouts, '
                       'où le choléra tue. Les enfants travaillent très jeunes dans les mines et les usines. Après des enquêtes, '
                       'des <strong>lois sur les usines</strong> limitent peu à peu, dès 1833, le '
                       '<strong>travail des enfants</strong>.'),
             'legende': 'Londres, 1872 : des maisons ouvrières entassées et leurs petites cours, vues depuis un viaduc de chemin de fer.',
             'credit': 'Gravure : Gustave Doré, domaine public'},
            {'annee': '2024', 'repere': '30 sept. · La dernière centrale à charbon ferme',
             'titre': 'Premier pays industriel, le Royaume-Uni est aussi le premier à s’être désindustrialisé.',
             'texte': ('L’industrie employait <strong>un actif sur trois</strong> en 1970, moins d’un sur dix aujourd’hui. Mines, '
                       'chantiers navals et aciéries du <strong>Nord</strong>, du pays de Galles et de l’Écosse ont fermé. '
                       'Symbole : le pays qui a lancé l’âge du <strong>charbon</strong> a fermé sa dernière centrale à charbon '
                       'en 2024.'),
             'legende': 'Près de Ratcliffe-on-Soar (Nottinghamshire), 21 janvier 2011 : les tours de refroidissement de la dernière centrale à charbon du pays.',
             'credit': 'Photo : Malcolm Neal, CC BY-SA 2.0'},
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
        'ligne': 'United Kingdom · Fiche 02 · 5-minute read',
        'maj': '8 December 2026',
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
             'credit': 'Photo: Tony Hisgett, CC BY 2.0'},
            {'annee': '1771', 'repere': 'The Cromford mill',
             'titre': 'The factory replaced the workshop: cotton became the first modern industry.',
             'texte': ('At Cromford, Richard Arkwright brought machines, river power and workers, often children, under one roof, '
                       'all on the same hours: the <strong>factory</strong> was born. Manchester clothed the world with '
                       '<strong>cotton</strong> grown largely by <strong>enslaved people</strong> in America.'),
             'legende': 'England, 1835: a power-loom weaving shed, where women tend rows of looms driven by belts.',
             'credit': 'Engraving after Thomas Allom, public domain'},
            {'annee': '1830', 'repere': '15 Sept · The Liverpool-Manchester line',
             'titre': 'The railway shrank the country: it linked mines, factories and ports, and created a national market.',
             'texte': ('The Liverpool-Manchester line was the first to link two big cities with <strong>steam locomotives</strong>, '
                       'for passengers and goods alike. Within twenty years, <strong>tracks</strong> covered the country. Trains '
                       'brought coal to the mills and cotton to the ports, and imposed the same <strong>time</strong> '
                       'everywhere.'),
             'legende': 'Liverpool-Manchester line, 1831: a steam locomotive and its train, surrounded by passengers, in a hand-coloured print.',
             'credit': 'Aquatint: S. G. Hughes and H. Pyall after T. T. Bury, public domain'},
            {'annee': '1842', 'repere': 'The Chadwick report',
             'titre': 'Progress had a human cost: slums, epidemics and child labour, which the state eventually regulated.',
             'texte': ('Towns grew too fast: workers crowded into <strong>slums</strong> with no sewers, where cholera killed. '
                       'Children worked from a very young age in mines and mills. After official inquiries, <strong>Factory '
                       'Acts</strong>, from 1833 onwards, gradually limited <strong>child labour</strong>.'),
             'legende': 'London, 1872: crowded working-class houses and their tiny yards, seen from a railway viaduct.',
             'credit': 'Engraving: Gustave Doré, public domain'},
            {'annee': '2024', 'repere': '30 Sept · The last coal power station closes',
             'titre': 'The first industrial nation was also the first to deindustrialise.',
             'texte': ('Industry employed <strong>one worker in three</strong> in 1970; fewer than one in ten today. Mines, '
                       'shipyards and steelworks in the <strong>North</strong>, Wales and Scotland have closed. A '
                       'symbol: the country that launched the age of <strong>coal</strong> shut its last coal power station in '
                       '2024.'),
             'legende': 'Near Ratcliffe-on-Soar, Nottinghamshire, 21 January 2011: the cooling towers of the country’s last coal-fired power station.',
             'credit': 'Photo: Malcolm Neal, CC BY-SA 2.0'},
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
