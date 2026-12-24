"""Cours complet « L'économie, les mines et le climat » (fiche 04 de l'Australie après la refonte des listes du 24 décembre 2026).

Fusion des anciennes fiches « L'économie et les mines » (economie_au) et « Le climat, les incendies et le charbon » (climat_au).
Construit par `python3 outils/civi-express/cours/bati.py economie_climat_au` (suffixe _au).
"""

META = {'fichier': 'l-economie-les-mines-et-le-climat',
 'dossier': 'australie',
 'fil': ('Australie', 'Économie, mines et climat'),
 'titre': ("L'économie, les mines et le climat · Civilisation anglophone", 'Economy, mines and climate · English-speaking civilisation'),
 'og': "L'économie, les mines et le climat",
 'photo': 'images/economie-paraburdoo.webp',
 'pays': 'Australie',
 'accent': '#8a4b0f',
 'gauche': 4,
 'desc': "Cours complet sur l'Australie : un pays riche de son sous-sol, la Chine premier client, la croissance de 2026, les mines face aux terres autochtones, le "
         "climat, l'été noir, le charbon et la cible de 2035, avec 10 mots pour ta copie. En français et en anglais."}

HERO = {'h1size': 50,
 'kick': ('Civilisation anglophone · Australie · Fiche 04', 'Civilisation · Australia · Fiche 04'),
 'h1': ("L'économie, les mines et le climat", 'Economy, mines and climate'),
 'chapo': ("L'Australie est riche de son sous-sol : fer, charbon, gaz, minéraux, vendus en grande partie à la Chine. Ce cours explique comment le pays s'est enrichi et "
           "ce que coûte sa dépendance, puis pourquoi ce même pays, l'un des plus exposés au réchauffement, hésite depuis vingt ans entre le charbon et le climat, "
           "jusqu'à la cible de 2035.",
           'Australia is rich in what lies beneath its soil: iron, coal, gas, minerals, sold largely to China. This course explains how the country grew rich and what '
           'its dependence costs, and why the same country, one of the most exposed to global warming, has hesitated for twenty years between coal and the climate, up '
           'to the 2035 target.'),
 'quote': ('« L\'Australie est un pays chanceux, dirigé surtout par des gens de second rang qui partagent sa <span style="white-space: nowrap">chance. »</span>',
           '“Australia is a lucky country run mainly by second-rate people who share its <span style="white-space: nowrap">luck.”</span>'),
 'qsrc': ('Donald Horne, « The Lucky Country », 1964 (traduit)', 'Donald Horne, “The Lucky Country”, 1964'),
 'img': 'images/economie-paraburdoo.webp',
 'pos': '50% 50%',
 'alt': ("Vue aérienne de collines de terre rouge entaillées par les terrasses d'une mine de fer à ciel ouvert",
         'Aerial view of red-earth hills cut by the terraces of an open-cast iron mine'),
 'cap': ('Vue aérienne de la mine de fer de Paraburdoo, dans le Pilbara, en Australie-Occidentale.',
         'Aerial view of the Paraburdoo iron ore mine, in the Pilbara, Western Australia.'),
 'ess': (("L'essentiel en 3 idées", 'The key points in 3 ideas'),
         [(("Un géant de l'exportation", 'An export giant'),
           ("Fer, charbon et gaz rapportent environ 400 milliards de dollars par an, surtout grâce à l'Asie.",
            'Iron ore, coal and gas bring in about 400 billion dollars a year, mostly thanks to Asia.')),
          (('Une dépendance à la Chine', 'A dependence on China'),
           ("La Chine achète une part énorme du fer, et l'économie de 2026 ralentit sous l'effet des taux et d'un pétrole cher.",
            'China buys a huge share of the iron ore, and the 2026 economy slows under the effect of rates and expensive oil.')),
          (('Une politique en dents de scie', 'A zig-zag policy'),
           ('Vingt ans de querelles, puis une cible de 62 à 70 % en 2035, et une COP31 sans accord.',
            'Twenty years of quarrels, then a 62-70% target for 2035, and a COP31 without agreement.'))])}

CHAPS = [{'t': ('Un pays riche de son sous-sol', 'A country rich in its subsoil'),
  'subs': [(('Du mouton au minerai', 'From sheep to ore'),
            ["Pendant un siècle, l'Australie a vécu de la laine, au point qu'on disait qu'elle « chevauchait le dos du mouton ». Tout change après la guerre : le "
             "gouvernement lève en 1960 l'interdiction d'exporter du <strong>minerai de fer</strong>, et des gisements immenses sont mis en exploitation dans le "
             "Pilbara, au nord-ouest. En quelques décennies, les mines remplacent l'élevage comme première source de devises du pays.",
             "For a century Australia lived off wool, so that it was said to “ride on the sheep's back”. Everything changes after the war: in 1960 the government lifts "
             'the ban on exporting <strong>iron ore</strong>, and huge deposits are opened up in the Pilbara, in the north-west. Within a few decades mines replace '
             "sheep farming as the country's first source of foreign currency."]),
           (('Le Pilbara, cœur du fer', 'The Pilbara, heart of iron'),
            ["Dans le Pilbara, une région chaude et presque déserte, de grandes entreprises comme <strong>BHP</strong>, Rio Tinto et Fortescue creusent d'énormes mines "
             'à ciel ouvert, comme celle de Paraburdoo. Le minerai est transporté par des trains de plusieurs kilomètres vers des ports comme Port Hedland, puis expédié '
             "vers l'Asie. Ces installations emploient de nombreux travailleurs en rotation, qui vivent sur place deux semaines puis rentrent chez eux.",
             'In the Pilbara, a hot and almost empty region, big companies such as <strong>BHP</strong>, Rio Tinto and Fortescue dig huge open-cast mines, like the one '
             'at Paraburdoo. The ore is carried by trains several kilometres long to ports such as Port Hedland, then shipped to Asia. These installations employ many '
             'fly-in fly-out workers, who live on site for two weeks and then go home.']),
           (('Charbon, gaz et minéraux', 'Coal, gas and minerals'),
            ["Le fer n'est pas seul. Le <strong>charbon</strong> du Queensland et de Nouvelle-Galles du Sud, le gaz naturel liquéfié (GNL) de l'Ouest et du Queensland, "
             "l'or, le cuivre et le lithium complètent la liste. Selon le ministère de l'Industrie, les exportations de ressources et d'énergie atteignent 403 milliards "
             "de dollars en 2025-2026, et le fer reste le premier produit, avec plus d'un quart du total.",
             'Iron is not alone. <strong>Coal</strong> from Queensland and New South Wales, liquefied natural gas (LNG) from the west and Queensland, gold, copper and '
             'lithium complete the list. According to the Department of Industry, resource and energy exports reach 403 billion dollars in 2025-26, and iron ore remains '
             'the first product, with more than a quarter of the total.'])],
  'side': [('fig',
            'images/economie-pilbara.webp',
            ('Une route de terre rouge qui traverse des collines basses, avec un panneau vert qui indique des distances',
             'A red-earth road crossing low hills, with a green sign showing distances'),
            ('Une route du Pilbara : une région chaude, vaste et presque déserte, où se trouvent les mines de fer.',
             'A Pilbara road: a hot, vast and almost empty region where the iron mines are found.')),
           ('texte',
            ('Une première en 1960', 'A first in 1960'),
            [("Le gouvernement Menzies lève l'embargo sur les exportations de fer en <b>1960</b>.",
              'The Menzies government lifts the embargo on iron ore exports in <b>1960</b>.')],
            ("Musée national d'Australie", 'National Museum of Australia')),
           ('texte',
            ('Les prix de 2026', 'The 2026 prices'),
            [('Le pétrole reste au-dessus de <b>90</b> dollars le baril début décembre, à cause du conflit au Moyen-Orient.',
              'Oil stays above <b>US$90</b> a barrel in early December, because of the Middle East conflict.')],
            ("Ministère de l'Industrie", 'Department of Industry'))],
  'ret': ("Des mines de fer du Pilbara au charbon et au gaz, le sous-sol fait de l'Australie un géant de l'exportation de ressources.",
          'From the Pilbara iron mines to coal and gas, the subsoil makes Australia a giant exporter of resources.')},
 {'t': ('Un client dominant, une croissance qui faiblit', 'A dominant customer, a growth that weakens'),
  'ret': ('La Chine achète une part énorme du fer australien ; après presque trente ans sans récession, la croissance faiblit en 2026.',
          'China buys a huge share of Australian iron ore; after almost thirty years without a recession, growth weakens in 2026.'),
  'subs': [(('Un client dominant', 'A dominant customer'),
            ["La Chine est le premier marché d'exportation de l'Australie : en 2025, elle lui achète pour environ <strong>196 milliards</strong> de dollars de biens et "
             "de services, selon le ministère des Affaires étrangères et du Commerce. Le fer vaut à lui seul 120,8 milliards, soit 18 % des exportations. L'Ouest "
             "australien envoie en Chine la quasi-totalité de son minerai, ce qui lie directement les recettes de l'État à la demande de ses aciéries.",
             "China is Australia's first export market: in 2025 it buys about <strong>196 billion</strong> dollars of goods and services, according to the Department of "
             'Foreign Affairs and Trade. Iron ore alone is worth 120.8 billion, i.e. 18% of exports. Western Australia sends almost all of its ore to China, which '
             'directly ties state revenues to the demand of its steelworks.']),
           (('Presque trois décennies sans récession', 'Almost three decades without recession'),
            ["De 1991 à 2020, l'Australie a connu l'une des plus longues périodes de croissance continue du monde développé, sans récession. Plusieurs facteurs y ont "
             "contribué : la libéralisation des années 1980, qui ouvre l'économie, la demande chinoise de matières premières, et une forte immigration qui fait croître "
             'la population. La récession de <strong>2020</strong>, due à la pandémie, y met fin, mais elle est brève.',
             'From 1991 to 2020 Australia enjoyed one of the longest periods of continuous growth in the developed world, with no recession. Several factors '
             'contributed: the liberalisation of the 1980s, which opens up the economy, Chinese demand for raw materials, and strong immigration that makes the '
             'population grow. The <strong>2020</strong> recession, caused by the pandemic, ends it, but it is brief.']),
           (('2026 : la croissance faiblit', '2026: growth weakens'),
            ["En 2026, le tableau change. Selon l'ABS, le produit intérieur brut ne progresse que de <strong>0,3 %</strong> au troisième trimestre, moins que ce "
             "qu'attendaient les économistes des grandes banques, et de 1,9 % sur un an, la plus faible hausse annuelle depuis mars 2025. La consommation des ménages "
             "reste molle, et les importations d'équipements pour centres de données pèsent sur le résultat.",
             'In 2026 the picture changes. According to the ABS gross domestic product grows by only <strong>0.3%</strong> in the third quarter, less than economists at '
             'the big banks expected, and by 1.9% over a year, the weakest annual increase since March 2025. Household consumption stays soft, and imports of '
             'data-centre equipment weigh on the result.'])],
  'side': [('texte',
            ('Une part du fer ouest-australien', 'A share of Western Australian iron'),
            [("La part de la Chine dans le fer de l'Ouest passe de <b>79 %</b> en <b>2015</b> à <b>86 %</b> en <b>2025</b>.",
              "China's share of Western iron ore goes from <b>79%</b> in <b>2015</b> to <b>86%</b> in <b>2025</b>.")],
            ("Gouvernement d'Australie-Occidentale", 'Government of Western Australia')),
           ('texte',
            ('Un indicateur de décembre', 'A December indicator'),
            [('Le Bureau de statistique publie ces chiffres le <b>2 décembre 2026</b>.', 'The Bureau of Statistics publishes these figures on <b>2 December 2026</b>.')],
            ('Bureau australien de statistique', 'Australian Bureau of Statistics')),
           ('texte',
            ('Le revenu des mines', 'Mining revenue'),
            [('Les exportations de ressources devraient atteindre <b>430 milliards</b> en 2026-2027, puis reculer à <b>397</b> milliards.',
              'Resource exports are forecast to reach <b>A$430 billion</b> in 2026-27, then fall to <b>A$397</b> billion.')],
            ("Ministère de l'Industrie", 'Department of Industry'))]},
 {'t': ('Les mines face aux terres et aux impôts', 'Mines facing land and taxes'),
  'subs': [(('Juukan Gorge, 2020 : un site détruit', 'Juukan Gorge, 2020: a site destroyed'),
            ['En mai 2020, la compagnie Rio Tinto détruit pour agrandir une mine de fer deux abris sous roche du <strong>gorge de Juukan</strong>, dans le Pilbara, '
             "occupés depuis environ 46 000 ans. L'entreprise avait un permis légal. La destruction provoque une vague d'indignation, et le directeur de Rio Tinto "
             "démissionne. L'épisode montre le conflit entre les mines et les droits des peuples aborigènes sur leur patrimoine.",
             'In May 2020 the company Rio Tinto destroys two rock shelters in the <strong>Juukan Gorge</strong>, in the Pilbara, occupied for about 46,000 years, to '
             'expand an iron mine. The company held a legal permit. The destruction provokes a wave of outrage, and the head of Rio Tinto resigns. The episode shows the '
             'conflict between mines and the rights of Aboriginal peoples over their heritage.']),
           (('Terres autochtones et indemnisation', 'Indigenous land and compensation'),
            ['Une grande partie des mines se trouve sur des terres où des peuples aborigènes détiennent un <strong>titre autochtone</strong>, comme on le voit dans la '
             "fiche sur les Aborigènes. En 2026, la justice fixe un record d'indemnisation contre l'entreprise Fortescue. Pour les compagnies, le coût du respect de ces "
             'droits devient un élément du calcul économique, et les accords avec les propriétaires traditionnels se multiplient.',
             'Much of the mining takes place on land where Aboriginal peoples hold <strong>native title</strong>, as seen in the fiche on Aboriginal peoples. In 2026 '
             'the courts set a record compensation against the company Fortescue. For the companies the cost of respecting these rights becomes an element of economic '
             'calculation, and agreements with traditional owners multiply.']),
           (("Taxer les superprofits : l'échec de 2010", 'Taxing super-profits: the 2010 failure'),
            ['En 2010, le Premier ministre travailliste Kevin Rudd propose une taxe de 40 % sur les <strong>superprofits</strong> des mines. Les compagnies minières '
             'lancent une campagne publicitaire massive, et les travaillistes remplacent Rudd par Julia Gillard en quelques semaines. Une taxe plus faible est adoptée '
             'en 2012, puis abrogée en 2014. Depuis, les gouvernements évitent de toucher directement aux profits des mines.',
             'In 2010 Labor Prime Minister Kevin Rudd proposes a 40% tax on mining <strong>super-profits</strong>. The mining companies launch a massive advertising '
             'campaign, and Labor replaces Rudd with Julia Gillard within weeks. A weaker tax is adopted in 2012, then repealed in 2014. Since then governments avoid '
             'touching mining profits directly.'])],
  'side': [('fig',
            'images/economie-hamersley.webp',
            ("Un petit cours d'eau bordé d'herbes hautes et d'arbres, au pied d'une colline couverte de buissons",
             'A small stream lined with tall grass and trees, at the foot of a bush-covered hill'),
            ("Dans la chaîne de Hamersley, au Pilbara : un paysage de roches très anciennes et de rares points d'eau.",
             'In the Hamersley Range, in the Pilbara: a landscape of very ancient rock and rare water points.')),
           ('texte',
            ('Un site vieux de 46 000 ans', 'A 46,000-year-old site'),
            [('Les abris du gorge de Juukan ont été détruits en <b>mai 2020</b>.', 'The shelters in the Juukan Gorge were destroyed in <b>May 2020</b>.')],
            ("Parlement d'Australie", 'Parliament of Australia')),
           ('texte',
            ('Une taxe éphémère', 'A short-lived tax'),
            [('La taxe de 2012 sur les superprofits est supprimée en <b>2014</b>.', 'The 2012 tax on super-profits is repealed in <b>2014</b>.')],
            ("Parlement d'Australie", 'Parliament of Australia'))],
  'ret': ("Entre droits autochtones et taxes contestées, les mines sont un sujet politique autant qu'économique.",
          'Between Indigenous rights and contested taxes, mines are a political subject as much as an economic one.')},
 {'t': ("Un continent exposé : la chaleur, le récif, l'été noir", 'An exposed continent: heat, the reef, the black summer'),
  'ret': ("L'Australie se réchauffe déjà, son récif blanchit et l'été noir de 2019-2020 a montré à tout le pays le coût du réchauffement.",
          'Australia is already warming, its reef is bleaching and the black summer of 2019-2020 showed the whole country the cost of warming.'),
  'subs': [(('Un pays déjà plus chaud', 'A country already hotter'),
            ["Le continent s'est réchauffé d'environ <strong>1,5 degré</strong> depuis 1910, selon les relevés du Bureau de météorologie et de l'organisme de recherche "
             "CSIRO. 2019 a été l'année la plus chaude et la plus sèche jamais mesurée dans le pays. Les vagues de chaleur sont plus longues et plus fréquentes, et la "
             'saison des feux commence plus tôt. Le climat était déjà rude : le réchauffement aggrave ses extrêmes.',
             'The continent has warmed by about <strong>1.5 degrees</strong> since 1910, according to the records of the Bureau of Meteorology and the CSIRO research '
             'body. 2019 was the hottest and driest year ever measured in the country. Heatwaves are longer and more frequent, and the fire season begins earlier. The '
             'climate was already harsh: warming aggravates its extremes.']),
           (('La Grande Barrière de corail en danger', 'The Great Barrier Reef in danger'),
            ["Au large du Queensland, la Grande Barrière est le plus grand récif corallien du monde. L'eau trop chaude fait <strong>blanchir</strong> les coraux, qui "
             'perdent leurs algues et peuvent mourir. Des épisodes massifs de blanchissement ont touché le récif à plusieurs reprises depuis 2016. Chaque épisode laisse '
             "moins de temps au corail pour se rétablir, ce qui inquiète les scientifiques et l'industrie du tourisme.",
             'Off Queensland the Great Barrier Reef is the largest coral reef in the world. Water that is too warm makes corals <strong>bleach</strong>, as they lose '
             'their algae and may die. Mass bleaching events have hit the reef several times since 2016. Each episode leaves the coral less time to recover, which '
             'worries scientists and the tourism industry.']),
           (('Des feux hors du commun', 'Extraordinary fires'),
            ["De septembre 2019 à mars 2020, des feux de forêt d'une ampleur inédite ravagent l'est et le sud du pays. Environ <strong>24 millions d'hectares</strong> "
             'brûlent, une surface supérieure à celle du Royaume-Uni. Les incendies détruisent environ 3 000 maisons et tuent 33 personnes directement, sans compter les '
             "centaines de morts liés à la fumée. Cet épisode est appelé « Black Summer », l'été noir.",
             'From September 2019 to March 2020 forest fires of unprecedented scale ravage the east and south of the country. About <strong>24 million hectares</strong> '
             'burn, an area larger than the United Kingdom. The fires destroy about 3,000 homes and kill 33 people directly, not counting the hundreds of deaths linked '
             'to smoke. The episode is called the “Black Summer”.'])],
  'side': [('texte',
            ('Une surface immense', 'An immense area'),
            [("Les feux ont brûlé près de <b>24 millions</b> d'hectares, dont une grande part de forêts.",
              'The fires burnt nearly <b>24 million</b> hectares, a large share of it forest.')],
            ('Commission royale sur les catastrophes naturelles', 'Royal Commission into National Natural Disaster Arrangements')),
           ('texte',
            ('Un récif qui blanchit', 'A reef that bleaches'),
            [('Des blanchissements massifs ont eu lieu en <b>2016</b>, <b>2017</b>, <b>2020</b>, <b>2022</b> et <b>2024</b>.',
              'Mass bleaching events occurred in <b>2016</b>, <b>2017</b>, <b>2020</b>, <b>2022</b> and <b>2024</b>.')],
            ('Autorité du Parc marin de la Grande Barrière', 'Great Barrier Reef Marine Park Authority')),
           ('texte',
            ('Une année record', 'A record year'),
            [("<b>2019</b> est l'année la plus chaude et la plus sèche mesurée depuis 1900 en Australie.",
              '<b>2019</b> is the hottest and driest year measured in Australia since 1900.')],
            ('Bureau de météorologie', 'Bureau of Meteorology'))]},
 {'t': ('Le charbon et les guerres du climat', 'Coal and the climate wars'),
  'ret': ("Le charbon recule au profit du solaire et de l'éolien, mais la politique climatique a changé au rythme des élections, du prix du carbone de 2012 à la loi de "
          '2022.',
          'Coal recedes in favour of solar and wind, but climate policy has changed with elections, from the 2012 carbon price to the 2022 law.'),
  'subs': [(('Les renouvelables progressent vite', 'Renewables progress fast'),
            ["Le soleil et le vent poussent. Selon l'Autorité du changement climatique, les énergies renouvelables fournissent <strong>44 %</strong> de l'électricité "
             "distribuée en 2025-2026, contre 40 % un an plus tôt, avec un record de 45 % sur le grand réseau de l'est. Les toits couverts de panneaux solaires sont "
             "courants : plus d'un foyer sur trois en possède, ce qui est l'un des taux les plus élevés du monde.",
             'Sun and wind are pushing ahead. According to the Climate Change Authority, renewables supply <strong>44%</strong> of grid electricity in 2025-26, against '
             '40% a year earlier, with a record 45% on the large eastern grid. Roofs covered with solar panels are common: more than one household in three has them, '
             'one of the highest rates in the world, thanks to falling panel prices.']),
           (('2007-2014 : le prix du carbone', '2007-2014: the carbon price'),
            ['Kevin Rudd, élu en 2007, ratifie le protocole de Kyoto dès son arrivée, mais son projet de marché du carbone échoue au Sénat. Sa successeure Julia Gillard '
             'instaure en 2012 un <strong>prix du carbone</strong>, supprimé deux ans plus tard par Tony Abbott, qui avait fait campagne contre cette « taxe ». Cette '
             'alternance, rapide et violente, montre que le climat est devenu un sujet de combat politique.',
             'Kevin Rudd, elected in 2007, ratifies the Kyoto protocol as soon as he takes office, but his carbon market plan fails in the Senate. His successor Julia '
             'Gillard introduces a <strong>carbon price</strong> in 2012, repealed two years later by Tony Abbott, who had campaigned against this “tax”. This quick and '
             'violent alternation shows that climate has become a subject of political combat.']),
           (('Le tournant de 2022 : une loi sur le climat', 'The 2022 turn: a climate law'),
            ["L'élection de mai 2022 est marquée par la poussée d'indépendants et de Verts qui font campagne sur le climat. Le gouvernement travailliste d'Anthony "
             'Albanese fait voter une <strong>loi sur le climat</strong>, qui fixe une réduction de 43 % des émissions en 2030 et la neutralité en 2050. Il réforme '
             'aussi le « Safeguard Mechanism », qui impose aux grands pollueurs de réduire leurs émissions.',
             "The May 2022 election is marked by a surge of independents and Greens campaigning on climate. Anthony Albanese's Labor government passes a <strong>climate "
             'law</strong>, which sets a 43% cut in emissions for 2030 and net zero for 2050. It also reforms the “Safeguard Mechanism”, which requires big polluters to '
             'reduce their emissions.'])],
  'side': [('fig',
            'images/climat-hazelwood.webp',
            ("Une grande centrale à charbon aux hautes cheminées, vue du ciel, au milieu de champs verts et d'un lac",
             'A large coal-fired power station with tall chimneys, seen from the sky, among green fields and a lake'),
            ("La centrale à charbon de Hazelwood, dans l'État de Victoria, vue du ciel : elle a fermé en 2017.",
             'Hazelwood coal-fired power station, in the state of Victoria, seen from the air: it closed in 2017.')),
           ('texte',
            ('Une taxe courte', 'A short-lived tax'),
            [("Le prix du carbone est en vigueur de <b>2012</b> à <b>2014</b> seulement, avant d'être abrogé par le gouvernement d'Abbott.",
              "The carbon price is in force only from <b>2012</b> to <b>2014</b>, before being repealed by Abbott's government.")],
            ("Parlement d'Australie", 'Parliament of Australia')),
           ('texte',
            ('Deux dates de fermeture', 'Two closure dates'),
            [("Yallourn doit fermer en <b>2028</b> et Eraring en <b>2029</b>, selon l'Autorité.",
              'Yallourn closes in <b>2028</b>, Eraring in <b>2029</b>, says the Authority.')],
            ('Autorité du changement climatique', 'Climate Change Authority'))]},
 {'t': ("La cible de 2035 et l'expansion du gaz", 'The 2035 target and gas expansion'),
  'subs': [(('18 septembre 2025 : 62 à 70 %', '18 September 2025: 62 to 70%'),
            ['Le 18 septembre 2025, le gouvernement dépose auprès des Nations unies son objectif pour 2035 : réduire les émissions nettes de <strong>62 à 70 %</strong> '
             "par rapport à 2005. L'Autorité du changement climatique, qui conseille l'État, recommandait de viser le haut de la fourchette. Pour les ONG, l'objectif "
             "est insuffisant, et pour les milieux d'affaires et la droite, il est trop coûteux.",
             'On 18 September 2025 the government lodges with the United Nations its goal for 2035: to cut net emissions, including land use, by <strong>62 to '
             '70%</strong> compared with 2005. The Climate Change Authority, which advises the state, had recommended aiming for the top of the range. For NGOs the goal '
             'is insufficient, and for business circles and the right it is too costly.']),
           (('Un écart avec la réalité', 'A gap with reality'),
            ["Les spécialistes du Climate Action Tracker jugent que, avec les politiques actuelles, l'Australie atteindrait à peu près son objectif de 2030, mais "
             "<strong>manquerait</strong> largement celui de 2035. Pour l'atteindre, il faudrait réformer le Safeguard Mechanism et accélérer l'électrification. Le "
             "gouvernement répond qu'il compte sur la baisse du coût des renouvelables pour combler l'écart.",
             'The experts of the Climate Action Tracker judge that, with current policies, Australia would roughly reach its 2030 target but would largely '
             '<strong>miss</strong> that of 2035. To reach it, the Safeguard Mechanism would have to be reformed and electrification accelerated. The government answers '
             'that it counts on the falling cost of renewables to bridge the gap.']),
           (('Des champs de gaz qui continuent', 'Gas fields that continue'),
            ["En même temps, l'Australie continue d'ouvrir ou de prolonger des projets fossiles. En 2025, le gouvernement approuve la prolongation jusqu'en 2070 de "
             "l'exploitation de gaz de <strong>North West Shelf</strong>, en Australie-Occidentale, par l'entreprise Woodside. Les écologistes y voient une "
             'contradiction avec la lutte contre le réchauffement, alors que le gouvernement défend la sécurité énergétique de ses voisins asiatiques.',
             'At the same time Australia continues to open or extend fossil projects. In 2025 the government approves the extension to 2070 of gas production at '
             '<strong>North West Shelf</strong>, in Western Australia, by the company Woodside. Environmentalists see a contradiction with the fight against warming, '
             'while the government defends the energy security of its Asian neighbours, which buy much of the gas.'])],
  'side': [('lignes',
            ('Climate Action Tracker : cibles et projection (%)', 'Climate Action Tracker: targets and projection (%)'),
            [(('2030, projection', '2030, projection'), ('41', '41'), 89, '#b3361b'),
             (('2030, cible', '2030, target'), ('43', '43'), 93, '#7a2410'),
             (('2035, projection', '2035, projection'), ('46', '46'), 100, '#b3361b')],
            ('Climate Action Tracker', 'Climate Action Tracker')),
           ('texte',
            ('Un avis du conseil', "The advisory body's view"),
            [("L'Autorité du changement climatique recommande de viser le <b>haut</b> de la fourchette de la cible.",
              'The Climate Change Authority recommends aiming for the <b>top</b> of the target range.')],
            ('Autorité du changement climatique', 'Climate Change Authority')),
           ('texte',
            ('Une prolongation décriée', 'A criticised extension'),
            [("Le gaz de North West Shelf pourra être exploité jusqu'en <b>2070</b>, après l'approbation de 2025.",
              'The North West Shelf gas may be produced until <b>2070</b>, after the 2025 approval.')],
            ('Presse australienne', 'Australian press'))],
  'ret': ("L'objectif de 2035 est ambitieux, mais les projections montrent un écart, et le gaz continue de s'étendre.",
          'The 2035 goal is ambitious, but projections show a gap, and gas keeps expanding.')}]

MOTS = [('an export', 'une exportation'),
 ('iron ore', 'le minerai de fer'),
 ('a mine', 'une mine'),
 ('a boom', 'un boom'),
 ('a commodity', 'une matière première'),
 ('global warming', 'le réchauffement climatique'),
 ('a bushfire', 'un feu de brousse'),
 ('coal', 'le charbon'),
 ('renewable energy', 'les énergies renouvelables'),
 ('a target', 'un objectif')]

ARTICLE = {'href': '../../../../actualites/monde/articles/cop31-antalya-echec-energies-fossiles-2026.html',
 'img': '../../../../actualites/monde/images/cop31-antalya-echec-energies-fossiles-2026.webp',
 'alt': ('La salle plénière de la COP31 à Antalya, en novembre 2026', 'The COP31 plenary hall in Antalya, in November 2026'),
 'meta': ('Monde · novembre 2026', 'World · November 2026'),
 'titre': ("COP31 : la conférence sur le climat s'achève à Antalya sans accord final, bloquée sur les énergies fossiles",
           'COP31: the climate conference ends in Antalya without a final deal, blocked over fossil fuels'),
 'resume': ("L'Australie conduit les négociations, et la conférence se termine <strong>sans décision d'ensemble</strong> le 22 novembre 2026.",
            'Australia leads the negotiations, and the conference ends with <strong>no overall decision</strong> on 22 November 2026.')}

SOURCES = [(('21 déc. 2026', '21 Dec. 2026'),
  "Ministère de l'Industrie",
  '#e7eefb',
  '#25509a',
  ("La publication trimestrielle sur les <strong>ressources</strong> et l'énergie : exportations de 403 milliards en 2025-2026.",
   'The quarterly publication on <strong>resources</strong> and energy: exports of 403 billion in 2025-26.'),
  'https://www.industry.gov.au/REQDecember2026',
  ("Ministère de l'Industrie : Resources and Energy Quarterly, décembre 2026", 'Department of Industry: Resources and Energy Quarterly, December 2026')),
 (('2 déc. 2026', '2 Dec. 2026'),
  'Bureau australien de statistique',
  '#fbe9ee',
  '#a3244a',
  ('Le communiqué sur la <strong>croissance</strong> du troisième trimestre de 2026 : 0,3 %, 1,9 % sur un an.',
   'The release on third-quarter 2026 <strong>growth</strong>: 0.3%, 1.9% over a year.'),
  'https://www.abs.gov.au/media-centre/media-releases/australian-economy-grew-03-september-quarter',
  ('ABS : Australian economy grew 0.3% in the September quarter', 'ABS: Australian economy grew 0.3% in the September quarter')),
 (('8 nov. 2026', '8 Nov. 2026'),
  'Climate Action Tracker',
  '#fbe9ee',
  '#a3244a',
  ("L'évaluation de la <strong>cible de 2035</strong> de l'Australie et de l'écart avec les projections.",
   "The assessment of Australia's <strong>2035 target</strong> and the gap with projections."),
  'https://climateactiontracker.org/countries/australia/2026-11-08/2035-ndc/',
  ('Climate Action Tracker : Australia, 2035 NDC', 'Climate Action Tracker: Australia, 2035 NDC'))]
