"""Cours complet « L'économie, les ressources et le climat » (fiche 06 du Canada après la refonte des listes du 24 décembre 2026).

Fusion des anciennes fiches « L'économie et les ressources naturelles » (economie_ca) et « L'environnement et le climat » (climat_ca) ;
« L'Arctique et la souveraineté » (arctique_ca) n'est pas reprise.
Construit par `python3 outils/civi-express/cours/bati.py economie_climat_ca` (suffixe _ca).
"""

META = {'fichier': 'l-economie-les-ressources-et-le-climat',
 'dossier': 'canada',
 'fil': ('Canada', 'Économie, ressources et climat'),
 'titre': ("L'économie, les ressources et le climat · Civilisation anglophone", 'Economy, resources and climate · English-speaking civilisation'),
 'og': "L'économie, les ressources et le climat",
 'photo': '../../../../actualites/en/images/canada-lng-phase-2-pipeline-2026.webp',
 'pays': 'Canada',
 'accent': '#5d4037',
 'gauche': 4,
 'desc': 'Cours complet sur le Canada : une économie bâtie sur les ressources, le pétrole, le gaz et les minéraux, les grands projets de 2026, la politique climatique '
         "de Kyoto à la taxe carbone, les feux de forêt et l'abandon de la cible de Carney, avec 10 mots pour ta copie. En français et en anglais."}

HERO = {'h1size': 52,
 'kick': ('Civilisation anglophone · Canada · Fiche 06', 'Civilisation · Canada · Fiche 06'),
 'h1': ("L'économie, les ressources et le climat", 'Economy, resources and climate'),
 'chapo': ("Le Canada vit de ses ressources : pétrole, gaz, minéraux, bois, blé, presque tout vendu aux États-Unis. Ce cours explique comment cette économie s'est "
           'construite, ce que valent le pétrole et les grands projets en 2026, puis pourquoi la politique climatique du pays, de Kyoto à la taxe carbone, a toujours '
           "buté sur ses propres ressources, jusqu'à l'aveu de Mark Carney en décembre 2026.",
           'Canada lives off its resources: oil, gas, minerals, timber, wheat, almost all sold to the United States. This course explains how that economy was built, '
           'what oil and the big projects are worth in 2026, and why the country’s climate policy, from Kyoto to the carbon tax, has always run into its own resources, '
           'until Mark Carney’s admission in December 2026.'),
 'quote': ('« Tous les éléments sont là pour que le Canada <span style="white-space: nowrap">croisse. »</span>',
           '“All the elements are there for Canada to <span style="white-space: nowrap">grow.”</span>'),
 'qsrc': ('François-Philippe Champagne, ministre des Finances, à propos du budget du 5 novembre 2026 (traduit)',
          'François-Philippe Champagne, Finance Minister, on the 5 November 2026 budget'),
 'img': '../../../../actualites/en/images/canada-lng-phase-2-pipeline-2026.webp',
 'pos': '70% 50%',
 'alt': ('Vue aérienne du terminal de gaz naturel liquéfié de Kitimat, en Colombie-Britannique, avec un méthanier le long du quai',
         'Aerial view of the Kitimat liquefied natural gas terminal in British Columbia, with a tanker alongside the quay'),
 'cap': ('Le terminal de gaz naturel liquéfié de Kitimat, en Colombie-Britannique.', 'The Kitimat liquefied natural gas terminal, in British Columbia.'),
 'ess': (("L'essentiel en 3 idées", 'The key points in 3 ideas'),
         [(('Une économie de ressources', 'A resource economy'),
           ("Fourrure, blé, minéraux, pétrole : le Canada vit depuis toujours de ce qu'il tire de son sol.",
            'Fur, wheat, minerals, oil: Canada has always lived on what it draws from its soil.')),
          (('Un client dominant', 'A dominant customer'),
           ('Près des trois quarts des exportations partent vers les États-Unis, ce qui pousse Ottawa à diversifier.',
            'Nearly three quarters of exports go to the United States, which pushes Ottawa to diversify.')),
          (('Un climat sacrifié aux ressources', 'Climate sacrificed to resources'),
           ("Le Canada n'a jamais tenu ses cibles de réduction des émissions : en décembre 2026, Carney renonce à celle de 2030 et mise sur l'investissement.",
            'Canada has never met its emission targets: in December 2026 Carney gives up the 2030 one and bets on investment.'))])}

CHAPS = [{'t': ('Des richesses naturelles, de la fourrure au pétrole', 'Natural wealth, from fur to oil'),
  'subs': [(("L'économie des produits de base", 'The staples economy'),
            ["Pendant trois siècles, le Canada s'est enrichi en exportant des <strong>produits de base</strong> : la fourrure, la morue, le bois, le blé, puis les "
             "minéraux. L'historien Harold Innis a montré que chacun de ces produits a façonné les voies de transport, les villes et la politique du pays. Cette "
             "économie fondée sur l'exportation de matières premières reste, malgré l'industrie et les services, un trait durable du pays.",
             'For three centuries Canada grew rich by exporting <strong>staples</strong>: fur, cod, timber, wheat, then minerals. The historian Harold Innis showed that '
             "each of these products shaped the country's transport routes, cities and politics. This economy based on exporting raw materials remains, despite industry "
             'and services, a lasting feature of the country.']),
           (('1947 : le pétrole jaillit à Leduc', '1947: oil gushes at Leduc'),
            ["Le 13 février 1947, un puits creusé à Leduc, près d'Edmonton, fait jaillir du pétrole : c'est le début de l'ère pétrolière de l'<strong>Alberta</strong>. "
             "La province, jusque-là agricole, devient un centre de l'énergie, et son revenu par habitant dépasse bientôt celui des autres. Ottawa et l'Alberta se "
             "disputeront ensuite la gestion de cette richesse, comme le montre l'histoire du fédéralisme canadien.",
             'On 13 February 1947 a well drilled at Leduc, near Edmonton, brings in oil: it is the start of the oil age in <strong>Alberta</strong>. The province, until '
             'then agricultural, becomes an energy hub, and its income per head soon exceeds that of the others. Ottawa and Alberta will later quarrel over the '
             'management of this wealth, as the history of Canadian federalism shows.']),
           (('Un pays riche en eau, en forêts et en minéraux', 'A country rich in water, forests and minerals'),
            ["Le Canada dispose d'immenses réserves d'eau douce, de <strong>forêts</strong> et de gisements, du nickel de Sudbury à l'or, à l'uranium de la Saskatchewan "
             "et aux diamants du Nord. L'hydroélectricité fournit une grande partie de l'électricité au Québec, au Manitoba et en Colombie-Britannique. Cette abondance "
             "fait vivre des régions entières, mais elle rend l'économie sensible aux variations des prix mondiaux.",
             "Canada has immense reserves of fresh water, <strong>forests</strong> and mineral deposits, from the nickel of Sudbury to gold, Saskatchewan's uranium and "
             'the diamonds of the North. Hydroelectricity supplies much of the electricity in Quebec, Manitoba and British Columbia. This abundance supports whole '
             'regions, but it makes the economy sensitive to changes in world prices.'])],
  'side': [('fig',
            '../../../hgg/images/sables-bitumineux-athabasca.webp',
            ("Vue aérienne d'une mine de sables bitumineux, avec des bassins et des routes au milieu de la forêt boréale",
             'Aerial view of an oil sands mine, with ponds and roads in the middle of the boreal forest'),
            ('Vue aérienne de la mine de sables bitumineux de Syncrude, à Mildred Lake (Alberta).',
             'Aerial view of the Syncrude oil sands mine at Mildred Lake (Alberta).')),
           ('texte',
            ('Leduc n° 1', 'Leduc No. 1'),
            [('Le puits est foré par la société Imperial Oil, après <b>133</b> forages vides ailleurs en Alberta.',
              'The well is drilled by Imperial Oil, after <b>133</b> dry holes elsewhere in Alberta.')],
            ('Encyclopédie canadienne', 'The Canadian Encyclopedia')),
           ('texte',
            ('Les métaux du Nord', 'The metals of the North'),
            [("Le bassin de Sudbury, en Ontario, est l'un des plus grands gisements de <b>nickel</b> au monde.",
              "The Sudbury basin, in Ontario, is one of the world's largest <b>nickel</b> deposits.")],
            ('Encyclopédie canadienne', 'The Canadian Encyclopedia'))],
  'ret': ("Du castor au baril de pétrole, l'économie canadienne s'est construite sur l'exportation de matières premières.",
          'From the beaver to the barrel of oil, the Canadian economy was built on exporting raw materials.')},
 {'t': ('Le pétrole, le gaz et les minéraux : une force, une dépendance', 'Oil, gas and minerals: a strength, a dependence'),
  'ret': ('Le pétrole, le gaz et les minéraux critiques sont la force du Canada, mais presque tout part vers un seul client, les États-Unis.',
          'Oil, gas and critical minerals are Canada’s strength, but almost all goes to a single customer, the United States.'),
  'subs': [(("L'Alberta, un géant du pétrole", 'Alberta, an oil giant'),
            ["Le gros de la production vient des <strong>sables bitumineux</strong> de l'Alberta, un pétrole lourd extrait dans de grandes mines ou par injection de "
             'vapeur. Cette production a doublé en vingt ans, et le pays figure parmi les premiers producteurs mondiaux. Elle fait vivre des dizaines de milliers de '
             "travailleurs et alimente les budgets provinciaux et fédéral. Mais elle est aussi la première source d'émissions de gaz à effet de serre du Canada.",
             "Most output comes from Alberta's <strong>oil sands</strong>, a heavy oil extracted in large mines or by steam injection. This production has doubled in "
             "twenty years, and the country is among the world's leading producers. It supports tens of thousands of workers and feeds provincial and federal budgets. "
             "But it is also Canada's largest source of greenhouse gas emissions, which links the oil debate to the climate debate."]),
           (('Un client presque unique', 'An almost single customer'),
            ['En 2025, le Canada exporte 4,3 millions de barils de pétrole brut par jour, dont <strong>90 %</strong> vers les États-Unis. Pendant des décennies, les '
             "pipelines n'allaient que vers le sud, ce qui obligeait le Canada à vendre son pétrole avec une réduction. L'oléoduc Trans Mountain, agrandi et mis en "
             "service en 2024, ouvre un accès au Pacifique et aux marchés d'Asie, et réduit en partie cette dépendance.",
             'In 2025 Canada exports 4.3 million barrels of crude oil a day, of which <strong>90%</strong> go to the United States. For decades pipelines only ran '
             'south, which forced Canada to sell its oil at a discount. The Trans Mountain pipeline, expanded and put into service in 2024, opens access to the Pacific '
             'and to Asian markets, and partly reduces this dependence.']),
           (('Les minéraux critiques, un atout stratégique', 'Critical minerals, a strategic asset'),
            ['Le nickel, le lithium, le cobalt, le graphite et les terres rares sont indispensables aux batteries et aux technologies vertes. Le Canada en possède '
             "plusieurs, notamment dans le Nord de l'Ontario, où la région du <strong>Cercle de feu</strong> est une réserve encore peu exploitée. Le gouvernement fait "
             "de ces <strong>minéraux critiques</strong> une priorité, pour réduire la dépendance de l'Occident envers la Chine, qui domine leur raffinage.",
             'Nickel, lithium, cobalt, graphite and rare earths are essential for batteries and green technologies. Canada has several of them, notably in northern '
             'Ontario, where the <strong>Ring of Fire</strong> region is a barely tapped reserve. The government makes these <strong>critical minerals</strong> a '
             "priority, to reduce the West's dependence on China, which dominates their refining."])],
  'side': [('lignes',
            ('Le pétrole brut canadien, 2025', 'Canadian crude oil, 2025'),
            [(('Vers les États-Unis', 'To the United States'), ('3,9 Mb/j', '3.9 Mb/d'), 91, '#5d4037'),
             (('Vers le reste du monde', 'To the rest of the world'), ('0,4 Mb/j', '0.4 Mb/d'), 9, '#a1887f')],
            ("Régie de l'énergie du Canada", 'Canada Energy Regulator')),
           ('texte',
            ('Un enjeu mondial', 'A global issue'),
            [('La <b>Chine</b> domine le raffinage de la plupart des minéraux critiques.', '<b>China</b> dominates the refining of most critical minerals.')],
            ('Gouvernement du Canada', 'Government of Canada')),
           ('texte',
            ('Les propriétaires', 'The owners'),
            [('Shell <b>40 %</b>, Petronas <b>25 %</b>, PetroChina et Mitsubishi <b>15 %</b> chacun, KOGAS <b>5 %</b>.',
              'Shell <b>40%</b>, Petronas <b>25%</b>, PetroChina and Mitsubishi <b>15%</b> each, KOGAS <b>5%</b>.')],
            ('Presse canadienne', 'Canadian Press'))]},
 {'t': ('Les grands projets et la croissance de 2026', 'Big projects and growth in 2026'),
  'ret': ("Avec la loi C-5, Pacific Link et LNG Canada 2, Ottawa accélère les grands projets d'énergie ; la croissance de 2026 reste fragile et dépend d'un pétrole "
          'cher.',
          'With Bill C-5, Pacific Link and LNG Canada 2, Ottawa speeds up big energy projects; growth in 2026 remains fragile and depends on expensive oil.'),
  'subs': [(('La loi C-5 de 2025 : « bâtir le Canada »', 'The 2025 Bill C-5: “Building Canada”'),
            ['En 2025, le Parlement adopte la Loi visant à bâtir le Canada, issue du projet de loi C-5. Elle permet au gouvernement de désigner un projet comme étant '
             "d'<strong>intérêt national</strong>, ce qui lui ouvre des procédures d'autorisation accélérées. Le gouvernement veut ainsi rattraper des années de lenteur "
             "dans l'approbation de mines, de pipelines et de lignes électriques, qui retardaient jusqu'à dix ans certains projets.",
             'In 2025 Parliament adopts the Building Canada Act, born of Bill C-5. It lets the government designate a project as being of <strong>national '
             'interest</strong>, which opens accelerated approval procedures. The government thus wants to make up for years of slowness in approving mines, pipelines '
             'and power lines, which delayed some projects by up to ten years.']),
           (('Pacific Link et LNG Canada 2', 'Pacific Link and LNG Canada 2'),
            ['Le 1er octobre 2026, Mark Carney désigne <strong>Pacific Link</strong>, un oléoduc qui doublerait les exportations vers la côte Ouest, comme premier '
             "projet d'intérêt national. La veille, la phase 2 de LNG Canada avait reçu son feu vert. Mais aucun investisseur privé ne s'engage seul : Ottawa et "
             "l'Alberta financent les travaux préparatoires, d'environ 4 milliards, et facturent ensuite les expéditeurs.",
             'On 1 October 2026 Mark Carney designates <strong>Pacific Link</strong>, a pipeline that would increase exports to the West Coast by about a million '
             'barrels a day, as the first project of national interest. The day before, phase 2 of LNG Canada had received its green light. But no private investor '
             'commits alone: Ottawa and Alberta fund the preparatory work, about $4 billion, and then bill the shippers.']),
           (('Un pétrole cher : aubaine et risque', 'Expensive oil: windfall and risk'),
            ["La hausse du prix du <strong>pétrole</strong>, liée à la guerre au Moyen-Orient, gonfle les recettes de l'Alberta et d'Ottawa. Mais elle renchérit aussi "
             "l'essence et nourrit l'inflation, qui a poussé la Banque du Canada à relever son taux en octobre. Pour les économistes, le Canada profite donc d'une "
             'aubaine provisoire, alors que la dépendance envers les exportations reste le problème de fond.',
             'The rise in the price of <strong>oil</strong>, linked to the war in the Middle East, swells the revenues of Alberta and Ottawa. But it also raises the '
             'price of petrol and feeds the inflation that pushed the Bank of Canada to raise its rate in October. For economists Canada is therefore enjoying a '
             'temporary windfall, while dependence on exports remains the underlying problem.'])],
  'side': [('lignes',
            ('Les deux grands chantiers', 'The two big projects'),
            [(('LNG Canada, phase 2', 'LNG Canada, phase 2'), ('33 G$', '$33bn'), 100, '#5d4037'),
             (('Travaux de Pacific Link', 'Pacific Link preparatory work'), ('4 G$', '$4bn'), 12, '#a1887f')],
            ('Presse canadienne', 'Canadian Press')),
           ('lignes',
            ('PIB annualisé, 2026', 'Annualised GDP growth, 2026'),
            [(('2e trimestre', '2nd quarter'), ('4,1 %', '4.1%'), 100, '#a1887f'), (('3e trimestre', '3rd quarter'), ('2,2 %', '2.2%'), 54, '#5d4037')],
            ('Statistique Canada', 'Statistics Canada')),
           ('texte',
            ("L'acier chinois", 'Chinese steel'),
            [("Le <b>2 octobre 2026</b>, LNG Canada confirme employer de l'acier chinois, que les conservateurs contestent.",
              'LNG Canada confirms, on <b>2 October 2026</b>, the use of Chinese steel for modules, which the Conservatives judge contrary to “buy Canadian”.')],
            ('Presse canadienne', 'Canadian Press'))]},
 {'t': ('De Kyoto à la taxe carbone : des promesses, un prix', 'From Kyoto to the carbon tax: promises, a price'),
  'ret': ('Le Canada signe Kyoto puis le quitte, invente la taxe carbone dans ses provinces, la fait valider par la Cour suprême, puis la supprime : les promesses ne '
          'tiennent pas.',
          'Canada signs Kyoto then leaves it, invents the carbon tax in its provinces, has it upheld by the Supreme Court, then scraps it: the promises do not hold.'),
  'subs': [(('Kyoto : signé, ratifié, abandonné', 'Kyoto: signed, ratified, abandoned'),
            ['En 1997, le Canada signe le protocole de Kyoto, qui oblige les pays riches à réduire leurs émissions. Il le ratifie en 2002, mais ses émissions continuent '
             'de monter. En 2011, le gouvernement de Stephen Harper annonce son <strong>retrait</strong> du protocole, jugé trop coûteux sans les grands pays émergents. '
             'Le Canada reste le seul grand signataire à se retirer ainsi, ce qui ternit durablement son image.',
             'In 1997 Canada signs the Kyoto Protocol, which obliges rich countries to cut their emissions. It ratifies it in 2002, but its emissions keep rising. In '
             "2011 Stephen Harper's government announces its <strong>withdrawal</strong> from the protocol, judged too costly without the big emerging countries. Canada "
             'remains the only major signatory to withdraw in this way, which durably tarnishes its image.']),
           (('2019 : un filet fédéral validé par la Cour suprême', '2019: a federal safety net upheld by the Supreme Court'),
            ["En 2019, Ottawa impose un <strong>prix minimal</strong> du carbone aux provinces qui n'en ont pas, avec un remboursement aux ménages. Plusieurs provinces "
             "conservatrices contestent la loi. En 2021, la Cour suprême la juge valide, par six voix contre trois : le climat est une affaire d'intérêt national, et le "
             'fédéral peut fixer une norme minimale. La décision est un jalon du fédéralisme canadien.',
             'In 2019 Ottawa imposes a <strong>minimum price</strong> on carbon on the provinces that have none, with a rebate to households. Several conservative '
             'provinces challenge the law. In 2021 the Supreme Court judges it valid, by six votes to three: climate is a matter of national concern, and the federal '
             'government may set a minimum standard. The decision is a milestone of Canadian federalism.']),
           (('Avril 2025 : la taxe des consommateurs disparaît', 'April 2025: the consumer tax disappears'),
            ["La taxe sur le carbone devient très impopulaire, car son coût est visible à la pompe, alors que le remboursement l'est moins. Le chef conservateur Pierre "
             "Poilievre en fait sa cible avec le slogan « supprimons la taxe ». Mark Carney, devenu Premier ministre en mars 2025, <strong>l'abolit</strong> pour les "
             "consommateurs dès le 1er avril. Le prix du carbone pour l'industrie, lui, est maintenu.",
             'The carbon tax becomes very unpopular, because its cost is visible at the pump while the rebate is less so. Conservative leader Pierre Poilievre makes it '
             'his target with the slogan “axe the tax”. Mark Carney, who became Prime Minister in March 2025, <strong>abolishes</strong> it for consumers on 1 April. '
             'The carbon price for industry is kept, which leaves a part of the system in place.'])],
  'side': [('lignes',
            ('Les cibles pour 2030', 'Targets for 2030'),
            [(('Cible de Harper, 2015', 'Harper target, 2015'), ('30 %', '30%'), 67, '#4db6ac'),
             (('Cible de Trudeau, 2021', 'Trudeau target, 2021'), ('40 à 45 %', '40 to 45%'), 100, '#00838f')],
            ('Gouvernement du Canada', 'Government of Canada')),
           ('texte',
            ('Le vote de la Cour', "The Court's vote"),
            [('<b>Six</b> juges contre <b>trois</b> valident la loi fédérale, le <b>25 mars 2021</b>, après des recours de provinces.',
              '<b>Six</b> justices to <b>three</b> uphold the federal law, on <b>25 March 2021</b>, after challenges by provinces.')],
            ('Cour suprême du Canada', 'Supreme Court of Canada')),
           ('texte',
            ('Un slogan efficace', 'An effective slogan'),
            [('« Axe the tax » devient le cri de ralliement des conservateurs dès <b>2022</b>.',
              "“Axe the tax” becomes the Conservatives' rallying cry from <b>2022</b>.")],
            ('Presse canadienne', 'Canadian Press'))]},
 {'t': ("Des émissions qui ne baissent plus, des feux qui s'étendent", 'Emissions that no longer fall, fires that spread'),
  'ret': ("Les émissions ne baissent presque plus à cause du pétrole et du gaz, pendant que les feux de forêt rendent le réchauffement visible, d'un été record à "
          "l'autre.",
          'Emissions hardly fall any more because of oil and gas, while wildfires make warming visible, from one record summer to the next.'),
  'subs': [(('Le pétrole et le gaz pèsent le plus', 'Oil and gas weigh the most'),
            ['Le secteur du <strong>pétrole et du gaz</strong> est le premier émetteur du pays, devant les transports. Son poids a augmenté avec la hausse de la '
             "production, surtout dans l'Alberta. Le gouvernement Trudeau avait annoncé un plafond d'émissions pour ce secteur, mais cette mesure a provoqué une vive "
             "opposition de l'Alberta. Le débat sur le climat est donc aussi un débat sur le partage des richesses entre régions.",
             "The <strong>oil and gas</strong> sector is the country's largest emitter, ahead of transport. Its weight has grown with rising production, especially in "
             'Alberta. The Trudeau government had announced an emissions cap for this sector, but the measure provoked fierce opposition from Alberta. The climate '
             'debate is therefore also a debate on how wealth is shared between regions.']),
           (('2023 et 2025, deux étés records', '2023 and 2025, two record summers'),
            ["Les étés 2023 et 2025 sont les deux pires saisons d'<strong>incendies</strong> jamais enregistrées au Canada. Des millions d'hectares de forêt brûlent, "
             'des milliers de personnes doivent être évacuées, et des villes entières sont menacées. Les scientifiques relient cette hausse à la chaleur, à la '
             "sécheresse et à la longueur des saisons sèches, qui s'allongent avec le changement climatique.",
             'The summers of 2023 and 2025 are the two worst <strong>fire</strong> seasons ever recorded in Canada. Millions of hectares of forest burn, thousands of '
             'people must be evacuated, and whole towns are threatened. Scientists link this rise to heat, drought and the length of the dry seasons, which are '
             'lengthening with climate change, and many towns now plan for it.']),
           (('Un cercle vicieux', 'A vicious circle'),
            ["Les feux émettent d'énormes quantités de gaz carbonique : une grosse saison peut libérer autant qu'un pays industriel en un an. Ces émissions ne sont pas "
             "comptées dans l'<strong>inventaire</strong> national, car la loi les classe comme naturelles, mais elles accélèrent le réchauffement, qui nourrit à son "
             'tour les incendies. Les provinces dépensent chaque année des centaines de millions de dollars pour les éteindre.',
             'Fires release huge amounts of carbon dioxide: a big season can release as much as an industrial country in a year. These emissions are not counted in the '
             'national <strong>inventory</strong>, because the rules class them as natural, but they speed up warming, which in turn feeds the fires. Provinces spend '
             'hundreds of millions of dollars each year putting them out.'])],
  'side': [('fig',
            'images/climat-fort-mcmurray-2016.webp',
            ("Une énorme colonne de fumée brune s'élève au-dessus d'une route de campagne, au coucher du soleil",
             'A huge column of brown smoke rises above a country road at sunset'),
            ("Fort McMurray (Alberta), 1er mai 2016 : l'un des feux les plus coûteux du pays.",
             "Fort McMurray (Alberta), 1 May 2016: a plume of smoke from one of the costliest fires in the country's history.")),
           ('texte',
            ('Le premier secteur émetteur', 'The largest emitting sector'),
            [('Le pétrole et le gaz émettent plus que les <b>transports</b>, le deuxième secteur.',
              'Oil and gas emit more than <b>transport</b>, the second sector, in the country.')],
            ('ECCC', 'Environment and Climate Change Canada')),
           ('lignes',
            ('Surface brûlée au 18 août', 'Area burned by 18 August'),
            [(('En 2025', 'In 2025'), ('7,7 M ha', '7.7M ha'), 100, '#00838f'), (('En 2026', 'In 2026'), ('4,1 M ha', '4.1M ha'), 53, '#4db6ac')],
            ('Sécurité publique Canada', 'Public Safety Canada'))]},
 {'t': ('3 décembre 2026 : Carney renonce à la cible', '3 December 2026: Carney drops the target'),
  'subs': [(('Un aveu en vidéo', 'An admission in a video'),
            ['Le 3 décembre 2026, dans sa série de vidéos « Forward Guidance », Mark Carney reconnaît pour la première fois que le Canada <strong>manquera</strong> sa '
             "cible de 2030. Selon lui, le pays reste loin de la baisse promise. Jusque-là, Ottawa se retranchait derrière l'objectif de 2050 quand on l'interrogeait "
             'sur 2030. Le Premier ministre juge le plan de la dernière décennie « bien intentionné ».',
             'On 3 December 2026, in his video series “Forward Guidance”, Mark Carney admits for the first time that Canada will <strong>miss</strong> its 2030 target. '
             'According to him the country remains far from the promised reduction. Until then Ottawa had retreated behind the 2050 goal when asked about 2030. The '
             'Prime Minister calls the plan of the last decade “well-intentioned”.']),
           (("Investir plutôt qu'interdire", 'Investing rather than banning'),
            ["Le nouveau « Programme d'action vers la carboneutralité » remplace les <strong>interdictions</strong> par des investissements et des incitations. Mark "
             'Carney juge que le pays ne peut pas atteindre ses objectifs en interdisant les voitures à essence ou en alourdissant la facture des familles dans un '
             "contexte de chocs mondiaux. Au lieu d'une cible chiffrée, le gouvernement suivra des indicateurs annuels de progrès.",
             'The new “Action Program toward Carbon Neutrality” replaces <strong>bans</strong> with investments and incentives. Mark Carney judges that the country '
             "cannot reach its goals by banning petrol cars or by raising families' bills amid global shocks. Instead of a numerical target the government will track "
             'annual indicators of progress, which changes the way success is judged.']),
           (('Une « superpuissance énergétique » à double visage', 'An “energy superpower” with two faces'),
            ['Le Premier ministre veut faire du Canada une <strong>superpuissance énergétique</strong>, à la fois classique et propre, avec un nouveau pipeline vers le '
             "Pacifique, Pacific Link, désigné d'intérêt national le 1er octobre. Le même jour, les Communes adoptent la loi C-39 sur les grands projets. Les "
             'écologistes y voient une contradiction, puisque le pays augmente sa production de pétrole tout en parlant de climat.',
             'The Prime Minister wants to make Canada an <strong>energy superpower</strong>, both conventional and clean, with a new pipeline to the Pacific, Pacific '
             'Link, designated of national interest on 1 October. The same day the Commons passes the major projects Bill C-39. Environmentalists see a contradiction, '
             'since the country is increasing its oil production while talking about climate.'])],
  'side': [('lignes',
            ("Baisse visée d'ici 2030", 'Cut aimed at by 2030'),
            [(('Cible de Harper', 'Harper target'), ('30 %', '30%'), 67, '#4db6ac'),
             (('Cible de Trudeau', 'Trudeau target'), ('40 à 45 %', '40 to 45%'), 100, '#4db6ac'),
             (('Meilleur scénario, 2025', 'Best scenario, 2025'), ('28 %', '28%'), 62, '#00838f'),
             (('Trajectoire de Carney', "Carney's trajectory"), ('≈ 25 %', '≈ 25%'), 56, '#00838f')],
            ('CBC News ; Radio-Canada', 'CBC News; Radio-Canada')),
           ('texte',
            ('Un vote serré', 'A close vote'),
            [('Les Communes adoptent C-39 par <b>169</b> voix contre <b>153</b>.', 'The Commons passes C-39 by <b>169</b> votes to <b>153</b>.')],
            ('Presse canadienne', 'Canadian Press')),
           ('texte',
            ('Guilbeault, critique', 'A minister turned critic'),
            [("Pour lui, le plan repose sur « l'espoir et la prière ».", 'For Guilbeault the plan rests on “hope and a prayer”.')],
            ('CBC News', 'CBC News'))],
  'ret': ("Le 3 décembre 2026, Ottawa abandonne la logique des interdictions et mise sur l'investissement, sans cible chiffrée.",
          'On 3 December 2026 Ottawa drops the logic of bans and bets on investment, with no numerical target.')}]

MOTS = [('natural resources', 'les ressources naturelles'),
 ('an export', 'une exportation'),
 ('a pipeline', 'un oléoduc ou un gazoduc'),
 ('the oil sands', 'les sables bitumineux'),
 ('critical minerals', 'les minéraux critiques'),
 ('climate change', 'le changement climatique'),
 ('greenhouse gas emissions', 'les émissions de gaz à effet de serre'),
 ('a carbon tax', 'une taxe carbone'),
 ('a wildfire', 'un feu de forêt'),
 ('carbon neutrality', 'la neutralité carbone')]

ARTICLE = {'href': '../../../../actualites/en/articles/canada-lng-phase-2-pipeline-2026.html',
 'img': '../../../../actualites/en/images/canada-lng-phase-2-pipeline-2026.webp',
 'alt': ('Vue aérienne du terminal de gaz naturel liquéfié de Kitimat, en Colombie-Britannique, avec un méthanier le long du quai',
         'Aerial view of the Kitimat liquefied natural gas terminal in British Columbia, with a tanker alongside the quay'),
 'meta': ('Canada · octobre 2026', 'Canada · October 2026'),
 'titre': ("LNG Canada double sa capacité à Kitimat, Ottawa désigne le pipeline Pacific Link d'intérêt national, mais l'acier chinois fait polémique",
           'LNG Canada Doubles Its Capacity at Kitimat, Ottawa Designates the Pacific Link Pipeline of National Interest, but Chinese Steel Sparks Controversy'),
 'resume': ('Le 29 septembre 2026, les partenaires de LNG Canada décident de la <strong>phase 2</strong> (33 milliards de dollars) ; le 1er octobre, Pacific Link '
            "devient le premier projet d'intérêt national.",
            'On 29 September 2026 the LNG Canada partners decide on <strong>phase 2</strong> ($33 billion); on 1 October Pacific Link becomes the first project of '
            'national interest.')}

SOURCES = [(('2026', '2026'),
  "Régie de l'énergie du Canada",
  '#e7eefb',
  '#25509a',
  ("En 2025, les exportations d'énergie vers les États-Unis représentent <strong>20,2 %</strong> des exportations canadiennes de marchandises.",
   'In 2025 energy exports to the United States represent <strong>20.2%</strong> of Canadian goods exports.'),
  'https://www.cer-rec.gc.ca/en/data-analysis/energy-markets/market-snapshots/2026/market-snapshot-overview-of-2025-canada-us-energy-trade.html',
  ("Régie de l'énergie du Canada : le commerce d'énergie Canada-États-Unis en 2025", 'Canada Energy Regulator: Canada-U.S. energy trade in 2025')),
 (('30 nov. 2026', '30 Nov. 2026'),
  'BNN Bloomberg (Presse canadienne)',
  '#fbe9ee',
  '#a3244a',
  ("L'économie croît de <strong>2,2 %</strong> en rythme annualisé au troisième trimestre, malgré un recul en septembre.",
   'The economy grows <strong>2.2%</strong> annualised in the third quarter, despite a September decline.'),
  'https://bnnbloomberg.ca/business/economics/2026/11/30/economy-grew-2-2-annualized-in-q3-despite-september-decline-statcan/',
  ('BNN Bloomberg : Economy grew 2.2% annualized in Q3', 'BNN Bloomberg: Economy grew 2.2% annualized in Q3')),
 (('3 déc. 2026', '3 Dec. 2026'),
  'CP24 (Presse canadienne)',
  '#e7eefb',
  '#25509a',
  ("Carney reconnaît que le Canada n'atteindra pas sa cible de 2030 et présente un plan fondé sur l'<strong>investissement</strong>.",
   'Carney acknowledges that Canada will not reach its 2030 target and presents a plan based on <strong>investment</strong>.'),
  'https://cp24.com/news/canada/2026/12/03/pm-carneys-climate-plan-released-via-video-address',
  ("CP24 : PM Carney's climate plan released via video address", "CP24: PM Carney's climate plan released via video address"))]
