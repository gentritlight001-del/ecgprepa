"""Cours complet « La « Global Britain » » (fiche 14 du Royaume-Uni), contenu bilingue (fr, en).

Construit par `python3 outils/civi-express/cours/bati.py globalbritain_uk`. Notes de vérification : voir CLAUDE.md.
Périmètre : la recherche d'un rôle après l'Empire, le slogan de Lancaster House (2017) et la revue stratégique de 2021, l'Indo-Pacifique et AUKUS, l'Ukraine, les accords commerciaux hors UE, le prix de la puissance (aide réduite, défense relevée).
Ne reprend ni le référendum, l'accord de May et l'accord de commerce avec l'UE (13), ni le lien avec Washington et l'accord avec Trump (15), ni le Commonwealth (16), ni la mémoire de l'Empire (17).
"""
IM = 'images/'
A = '../../../../actualites/en/images/'

META = dict(fichier='la-global-britain', dossier='royaume-uni',
  titre=("La « Global Britain » · Civilisation anglophone", "“Global Britain” · English-speaking civilisation"),
  og="La « Global Britain »", photo=IM + 'global-yokosuka-2021.webp', pays='Royaume-Uni', accent='#6b4a2a', gauche=4,
  desc=("Cours complet sur la « Global Britain » : le rôle du Royaume-Uni après le Brexit, l'Indo-Pacifique et AUKUS, l'Ukraine, "
        "les accords commerciaux et le prix de la puissance, avec 10 mots pour ta copie. En français et en anglais."))

HERO = dict(h1size=64,
  kick=('Civilisation anglophone · Royaume-Uni · Fiche 14', 'Civilisation · United Kingdom · Fiche 14'),
  h1=("La « Global Britain »", '“Global Britain”'),
  chapo=("« Global Britain » est le nom que le Royaume-Uni donne à sa place dans le monde après le Brexit : un pays qui quitte l'Union européenne mais refuse de se replier. Le slogan, lancé en 2017, a pris des formes très différentes : un virage vers l'<strong>Indo-Pacifique</strong>, une alliance sous-marine avec Washington et Canberra, un soutien massif à l'Ukraine, de nouveaux accords commerciaux. Cette ambition coûte cher, et l'aide au développement en paie une part.",
         "“Global Britain” is the name the United Kingdom gives to its place in the world after Brexit: a country that leaves the European Union but refuses to turn inwards. The slogan, launched in 2017, has taken very different forms: a tilt to the <strong>Indo-Pacific</strong>, an underwater alliance with Washington and Canberra, massive support for Ukraine, new trade agreements. This ambition is costly, and development aid pays for part of it."),
  quote=("« La Grande-Bretagne a perdu un empire et n'a pas encore trouvé de <span style=\"white-space: nowrap\">rôle. »</span>",
         "“Great Britain has lost an empire and has not yet found a <span style=\"white-space: nowrap\">role.”</span>"),
  qsrc=("Dean Acheson, ancien secrétaire d'État américain, à West Point, 5 décembre 1962 (traduit)", "Dean Acheson, former US Secretary of State, at West Point, 5 December 1962"),
  img=IM + 'global-yokosuka-2021.webp', pos='30% 50%',
  alt=("Le porte-avions britannique HMS Queen Elizabeth entre dans une baie, devant des grues de chantier naval", "The British aircraft carrier HMS Queen Elizabeth enters a bay in front of shipyard cranes"),
  cap=("Yokosuka, Japon, 4 septembre 2021 : le porte-avions HMS Queen Elizabeth entre au port pendant sa première mission en Asie.", "Yokosuka, Japan, 4 September 2021: the aircraft carrier HMS Queen Elizabeth enters port during its first mission in Asia."),
  ess=(("L'essentiel en 3 idées", 'The key points in 3 ideas'), [
    (("Un slogan pour un rôle à trouver", "A slogan for a role to find"), ("Lancé en 2017, « Global Britain » répond à l'idée que quitter l'Union ne veut pas dire quitter le monde.", "Launched in 2017, “Global Britain” answers the idea that leaving the Union does not mean leaving the world.")),
    (("La défense d'abord", "Defence first"), ("AUKUS, l'Ukraine et la sécurité de l'Europe sont devenus l'essentiel de la puissance britannique.", "AUKUS, Ukraine and European security have become the core of British power.")),
    (("Un prix élevé, des gains minces", "A high price, thin gains"), ("Les accords commerciaux rapportent peu, et l'aide au développement est réduite pour financer l'armée.", "Trade agreements bring little, and development aid is cut to finance the army.")),
  ]),
)

CHAPS = [
dict(
  t=("Un pays qui cherche un rôle depuis l'Empire", "A country seeking a role since the Empire"),
  subs=[
    (("Après 1945, trois cercles pour une puissance moyenne", "After 1945, three circles for a middle power"),
     ["Après 1945, l'Empire se défait et deux géants dominent le monde : les États-Unis et l'Union soviétique. Le Royaume-Uni ne peut plus agir seul, mais il refuse de se croire petit. Sa diplomatie s'organise autour de trois <strong>réseaux</strong> qui se recoupent : les liens avec ses anciennes colonies, l'alliance avec Washington et, plus tard, les relations avec l'Europe, que le pays ne veut pas laisser aux autres.",
      "After 1945 the Empire comes apart and two giants dominate the world: the United States and the Soviet Union. The United Kingdom can no longer act alone, but refuses to think itself small. Its diplomacy is organised around three overlapping <strong>networks</strong>: ties with its former colonies, the alliance with Washington and, later, relations with Europe, which the country does not want to leave to others."]),
    (("Une puissance qui garde les attributs d'une grande", "A power that keeps the attributes of a great one"),
     ["Le pays se pense comme une puissance moyenne dotée de moyens exceptionnels : une place de choix à l'ONU, une force nucléaire, une armée capable d'intervenir loin de chez elle, une langue mondiale et des institutions, comme la BBC, qui rayonnent. C'est ce que l'on appelle <strong>jouer au-dessus de sa catégorie</strong>, une idée qui revient dans presque tous les discours officiels.",
      "The country thinks of itself as a middle power with exceptional means: a leading place at the UN, a nuclear force, an army able to intervene far from home, a world language and institutions, such as the BBC, that radiate abroad. This is what is called <strong>punching above its weight</strong>, an idea that returns in almost every official speech on foreign policy, whichever party is in power."]),
    (("Le Brexit rouvre la question du rôle", "Brexit reopens the question of the role"),
     ["Pendant des décennies, l'appartenance à l'Union a servi de base à cette influence : le pays pesait à Bruxelles et se présentait à Washington comme un pont vers l'Europe. En votant pour sortir, en 2016, les Britanniques font disparaître ce <strong>point d'appui</strong>. Le gouvernement doit alors expliquer ce que le pays veut faire dans le monde, et trouve un nom pour cela : « Global Britain ».",
      "For decades membership of the Union served as the basis for this influence: the country carried weight in Brussels and presented itself in Washington as a bridge to Europe. By voting to leave in 2016, the British remove this <strong>foothold</strong>. The government must then explain what the country wants to do in the world, and finds a name for it: “Global Britain”."]),
  ],
  side=[
    ('fig', IM + 'special-churchill-truman-1946.webp', ("Winston Churchill et Harry Truman saluent depuis la plate-forme d'un train spécial", "Winston Churchill and Harry Truman wave from the platform of a special train"),
       ("Vers le 4 mars 1946 : Churchill et Truman dans le train qui les mène à Fulton.", "Around 4 March 1946: Churchill and Truman on the train taking them to Fulton.")),
    ('texte', ("Les trois cercles", "The three circles"),
       [("Dès <b>1948</b>, Churchill décrit l'Empire, l'Amérique et l'Europe comme les cercles du pays.", "As early as <b>1948</b> Churchill describes the Empire, America and Europe as the country's circles.")],
       ("Discours de Llandudno, 1948", "Llandudno speech, 1948")),
    ('texte', ("Les attributs de la puissance", "The attributes of power"),
       [("Siège permanent au Conseil de sécurité depuis <b>1945</b>, arme nucléaire depuis <b>1952</b>.", "Permanent Security Council seat since <b>1945</b>, nuclear weapon since <b>1952</b>.")],
       ("ONU, ministère de la Défense", "UN, Ministry of Defence")),
  ],
  ret=("Depuis l'Empire, le Royaume-Uni cherche un rôle à la hauteur de ses moyens, et le Brexit oblige à le redéfinir.",
       "Since the Empire, the United Kingdom has sought a role matching its means, and Brexit forces it to redefine it."),
),
dict(
  t=("Un slogan et sa revue stratégique, 2017-2021", "A slogan and its strategic review, 2017-2021"),
  subs=[
    (("Lancaster House, 17 janvier 2017", "Lancaster House, 17 January 2017"),
     ["Le 17 janvier 2017, à Lancaster House, la Première ministre Theresa May présente sa vision du Brexit. Elle veut que le pays reste « <strong>tourné vers le monde</strong> » et fasse du commerce avec tous les continents, pas seulement avec l'Europe. L'expression « Global Britain », reprise par le ministre des Affaires étrangères Boris Johnson, devient la formule officielle pour décrire cette ambition.",
      "On 17 January 2017, at Lancaster House, Prime Minister Theresa May presents her vision of Brexit. She wants the country to remain “<strong>outward-looking</strong>” and to trade with all continents, not only with Europe. The expression “Global Britain”, taken up by Foreign Secretary Boris Johnson, becomes the official formula to describe this ambition."]),
    (("Mars 2021 : une revue qui fait de l'Asie une priorité", "March 2021: a review that makes Asia a priority"),
     ["En mars 2021, le gouvernement de Boris Johnson publie sa revue stratégique, intitulée « Global Britain dans un âge de compétition ». Elle annonce un <strong>basculement</strong> vers la région Indo-Pacifique, où se joue la rivalité entre la Chine et les États-Unis, et elle relève le plafond de l'arsenal nucléaire du pays, ce qui rompt avec la politique de réduction suivie depuis la fin de la guerre froide.",
      "In March 2021 Boris Johnson's government publishes its strategic review, entitled “Global Britain in a Competitive Age”. It announces a <strong>tilt</strong> towards the Indo-Pacific region, where the rivalry between China and the United States is played out, and it raises the ceiling on the country's nuclear arsenal, which breaks with the policy of reduction followed since the end of the Cold War."]),
    (("Sept mois de mer pour un porte-avions", "Seven months at sea for an aircraft carrier"),
     ["Pour donner un corps au slogan, la marine envoie son nouveau porte-avions, le <strong>HMS Queen Elizabeth</strong>, en Asie. Parti début mai 2021, il traverse la Méditerranée, l'océan Indien et le Pacifique, fait escale au Japon et revient à Portsmouth le 9 décembre, après sept mois de mission. Des navires et des avions américains, néerlandais et d'autres alliés l'accompagnent.",
      "To give the slogan a body, the navy sends its new aircraft carrier, <strong>HMS Queen Elizabeth</strong>, to Asia. Leaving in early May 2021, it crosses the Mediterranean, the Indian Ocean and the Pacific, calls at Japan and returns to Portsmouth on 9 December, after seven months on mission. American, Dutch and other allied ships and aircraft sail with it."]),
  ],
  side=[
    ('fig', IM + 'global-lancaster-house.webp', ("La façade claire de Lancaster House, à Londres, sous un grand arbre", "The pale facade of Lancaster House in London, under a large tree"),
       ("Londres : Lancaster House, où Theresa May promet, le 17 janvier 2017, une « Global Britain » vraiment mondiale.", "London: Lancaster House, where Theresa May promises, on 17 January 2017, a truly global “Global Britain”.")),
    ('pers', IM + 'global-portrait-may.webp', ("Portrait de Theresa May", "Portrait of Theresa May"),
       ("<b>Theresa May</b>, Première ministre conservatrice de 2016 à 2019", "<b>Theresa May</b>, Conservative Prime Minister from 2016 to 2019")),
    ('lignes', ("Ogives nucléaires", "Nuclear warheads"),
       [(("Objectif de 2010", "2010 target"), ("180", "180"), 69, '#9db4de'), (("Plafond de 2021", "2021 ceiling"), ("260", "260"), 100, '#6b4a2a')],
       ("Revue stratégique, 16 mars 2021", "Integrated Review, 16 March 2021")),
  ],
  ret=("Lancé comme un mot d'ordre en 2017, « Global Britain » devient en 2021 une stratégie, tournée vers l'Indo-Pacifique.",
       "Launched as a watchword in 2017, “Global Britain” becomes a strategy in 2021, turned towards the Indo-Pacific."),
),
dict(
  t=("AUKUS : une alliance sous-marine", "AUKUS: an underwater alliance"),
  subs=[
    (("Un pacte à trois pour contenir la Chine", "A three-way pact to contain China"),
     ["En septembre 2021, les États-Unis, le Royaume-Uni et l'Australie annoncent <strong>AUKUS</strong>, un pacte de sécurité qui doit permettre à l'Australie de construire des sous-marins à propulsion nucléaire, avec l'aide de ses deux alliés. L'objectif est de renforcer la présence occidentale dans le Pacifique face à la montée en puissance de la Chine. Le Royaume-Uni y apporte sa technologie nucléaire navale.",
      "In September 2021 the United States, the United Kingdom and Australia announce <strong>AUKUS</strong>, a security pact meant to let Australia build nuclear-powered submarines, with the help of its two allies. The aim is to strengthen the Western presence in the Pacific in the face of China's rise. The United Kingdom contributes its naval nuclear technology."]),
    (("Un contrat français perdu, une crise avec Paris", "A French contract lost, a crisis with Paris"),
     ["Pour l'Australie, le pacte signifie l'abandon d'un grand contrat de sous-marins français. Paris proteste avec violence et rappelle ses ambassadeurs à Washington et à Canberra le 17 septembre 2021, geste très rare entre alliés. La <strong>crise</strong> montre que « Global Britain » peut se faire au détriment des partenaires européens, au moment même où le pays quitte l'Union.",
      "For Australia the pact means abandoning a large contract for French submarines. Paris protests violently and recalls its ambassadors to Washington and Canberra on 17 September 2021, a very rare gesture between allies. The <strong>crisis</strong> shows that “Global Britain” can be pursued at the expense of European partners, just as the country leaves the Union."]),
    (("2023 et 2026 : un plan confirmé malgré les doutes", "2023 and 2026: a plan confirmed despite doubts"),
     ["Le 13 mars 2023, à San Diego, le président Biden, le Premier ministre britannique Rishi Sunak et son homologue australien présentent le plan définitif des sous-marins. En août 2026, malgré les <strong>doutes</strong> de Washington sur le calendrier, les trois pays confirment leur alliance : une base australienne s'ouvre aux sous-marins américains, et Londres et Canberra signent un accord sur les radars.",
      "On 13 March 2023, in San Diego, President Biden, British Prime Minister Rishi Sunak and his Australian counterpart present the final submarine plan. In August 2026, despite Washington's <strong>doubts</strong> about the timetable, the three countries confirm their alliance: an Australian base opens to American submarines, and London and Canberra sign an agreement on radars."]),
  ],
  side=[
    ('fig', IM + 'global-aukus-2023.webp', ("Joe Biden, Anthony Albanese et Rishi Sunak assis autour d'une table, derrière un panneau « AUKUS »", "Joe Biden, Anthony Albanese and Rishi Sunak seated around a table, behind an “AUKUS” sign"),
       ("San Diego, 13 mars 2023 : Anthony Albanese, Joe Biden et Rishi Sunak présentent le plan des sous-marins d'AUKUS.", "San Diego, 13 March 2023: Anthony Albanese, Joe Biden and Rishi Sunak present the AUKUS submarine plan.")),
    ('pers', IM + 'partis-portrait-johnson.webp', ("Portrait de Boris Johnson", "Portrait of Boris Johnson"),
       ("<b>Boris Johnson</b>, Premier ministre au moment de l'annonce d'AUKUS", "<b>Boris Johnson</b>, Prime Minister when AUKUS was announced")),
    ('texte', ("Les mots de Paris", "Paris's words"),
       [("Le ministre Jean-Yves Le Drian parle d'un « <b>coup dans le dos</b> » et d'un « opportunisme permanent ».", "Minister Jean-Yves Le Drian speaks of a “<b>stab in the back</b>” and “constant opportunism”.")],
       ("Presse française, septembre 2021", "French press, September 2021")),
  ],
  ret=("AUKUS donne à « Global Britain » un contenu militaire, mais il fâche la France et lie le Royaume-Uni à Washington.",
       "AUKUS gives “Global Britain” a military content, but it angers France and ties the United Kingdom to Washington."),
),
dict(
  t=("L'Ukraine : le retour de la sécurité européenne", "Ukraine: the return of European security"),
  subs=[
    (("Dès 2022, un soutien sans réserve", "From 2022, support without reservation"),
     ["Avant même l'invasion russe de février 2022, le Royaume-Uni envoie en janvier des missiles antichars à l'Ukraine. Le 9 avril, Boris Johnson marche dans les rues de Kyiv à côté de Volodymyr Zelensky, six semaines après l'invasion. Ce <strong>soutien précoce</strong> reste l'héritage le plus durable de sa politique étrangère, et il rend le pays très populaire en Ukraine.",
      "Even before the Russian invasion of February 2022, the United Kingdom sends anti-tank missiles to Ukraine in January. On 9 April Boris Johnson walks the streets of Kyiv beside Volodymyr Zelensky, six weeks after the invasion. This <strong>early support</strong> remains the most lasting legacy of his foreign policy, and it makes the country very popular in Ukraine."]),
    (("Des chars, puis la formation de soldats", "Tanks, then training soldiers"),
     ["En janvier 2023, Rishi Sunak promet quatorze chars Challenger 2, ce qui fait du Royaume-Uni le premier pays occidental à promettre des <strong>chars lourds</strong>. Il lance aussi l'opération Interflex, un programme de formation qui a entraîné plus de 63 000 soldats ukrainiens, sur le sol britannique et dans d'autres pays. Le pays s'impose comme un fournisseur de savoir-faire militaire autant que d'armes.",
      "In January 2023 Rishi Sunak promises fourteen Challenger 2 tanks, which makes the United Kingdom the first Western country to promise <strong>heavy tanks</strong>. He also launches Operation Interflex, a training programme that has trained more than 63,000 Ukrainian soldiers, on British soil and in other countries. The country becomes a supplier of military know-how as much as of weapons."]),
    (("La coalition des volontaires, avec la France", "The coalition of the willing, with France"),
     ["Sous Keir Starmer, Londres et Paris prennent la tête de la « <strong>coalition des volontaires</strong> », qui rassemble des pays prêts à garantir la sécurité de l'Ukraine après un éventuel cessez-le-feu. En 2026, le pays signe aussi un traité de défense avec la Pologne, à Northolt. Après le Brexit, la sécurité du continent est devenue le domaine où le Royaume-Uni retrouve le plus de poids en Europe.",
      "Under Keir Starmer, London and Paris take the lead of the “<strong>coalition of the willing</strong>”, which gathers countries ready to guarantee Ukraine's security after a possible ceasefire. In 2026 the country also signs a defence treaty with Poland, at Northolt. After Brexit, the security of the continent has become the area where the United Kingdom regains the most weight in Europe."]),
  ],
  side=[
    ('fig', IM + 'global-kyiv-2022.webp', ("Volodymyr Zelensky, en vêtement kaki, serre la main de Boris Johnson, en costume bleu, devant un bâtiment de Kyiv", "Volodymyr Zelensky, in khaki clothing, shakes the hand of Boris Johnson, in a blue suit, outside a building in Kyiv"),
       ("Kyiv, 9 avril 2022 : Boris Johnson serre la main de Volodymyr Zelensky lors d'une visite surprise.", "Kyiv, 9 April 2022: Boris Johnson shakes Volodymyr Zelensky's hand during a surprise visit.")),
    ('pers', IM + 'asile-portrait-starmer.webp', ("Portrait de Keir Starmer", "Portrait of Keir Starmer"),
       ("<b>Keir Starmer</b>, Premier ministre travailliste de 2024 à 2026", "<b>Keir Starmer</b>, Labour Prime Minister from 2024 to 2026")),
    ('texte', ("Un traité avec Varsovie", "A treaty with Warsaw"),
       [("Le traité de Northolt avec la Pologne est signé le <b>27 mai 2026</b>.", "The Northolt treaty with Poland is signed on <b>27 May 2026</b>.")],
       ("Notes from Poland", "Notes from Poland")),
  ],
  ret=("Avec l'Ukraine, la puissance britannique retrouve son terrain de prédilection : la défense, en Europe, avec ses alliés.",
       "With Ukraine, British power rediscovers its favourite ground: defence, in Europe, with its allies."),
),
dict(
  t=("Le commerce après l'Union : des gains minces", "Trade after the Union: thin gains"),
  subs=[
    (("Reconduire d'abord, innover ensuite", "Roll over first, innovate later"),
     ["Une fois hors de l'Union, le Royaume-Uni doit signer ses propres accords de commerce. Il commence par <strong>reconduire</strong> ceux que l'Union avait déjà avec des pays tiers : le premier grand accord, signé avec le Japon en octobre 2020, reprend pour l'essentiel le texte européen. Ensuite, il négocie des accords nouveaux, par exemple avec l'Australie, qui suscitent l'inquiétude de ses éleveurs.",
      "Once outside the Union, the United Kingdom must sign its own trade agreements. It begins by <strong>rolling over</strong> those the Union already had with third countries: the first big agreement, signed with Japan in October 2020, mostly takes over the European text. It then negotiates new agreements, for example with Australia, which worry its farmers."]),
    (("Les trophées : le CPTPP et l'Inde", "The trophies: the CPTPP and India"),
     ["Le 16 juillet 2023, le pays signe son adhésion au <strong>CPTPP</strong>, un grand accord de libre-échange entre pays du Pacifique, ce qui est une première pour un pays européen. L'accord avec l'Inde, signé le 24 juillet 2025 et entré en vigueur le 15 juillet 2026, est présenté comme le plus important depuis le Brexit : il baisse beaucoup les droits sur des produits comme le whisky et facilite l'accès au marché indien.",
      "On 16 July 2023 the country signs its accession to the <strong>CPTPP</strong>, a large free-trade agreement among Pacific countries, a first for a European country. The agreement with India, signed on 24 July 2025 and in force since 15 July 2026, is presented as the most important since Brexit: it greatly lowers tariffs on products such as whisky and eases access to the Indian market."]),
    (("Des gains plus petits que prévu", "Gains smaller than expected"),
     ["Le gouvernement estime lui-même que chacun de ces accords rapporte moins d'un <strong>dixième de point</strong> de croissance. Ces gains restent très inférieurs à ce que vaudrait un meilleur accès au marché européen, tout proche, dont Andy Burnham annonce un gain bien plus élevé. Ils éclairent la question que pose la « Global Britain » : le monde peut-il remplacer l'Europe ?",
      "The government itself estimates that each of these agreements brings less than a <strong>tenth of a point</strong> of growth. These gains remain far below what better access to the nearby European market would be worth, from which Andy Burnham announces a much higher gain. They shed light on the question that “Global Britain” raises: can the world replace Europe?"]),
  ],
  side=[
    ('fig', IM + 'global-felixstowe.webp', ("Un grand porte-conteneurs est à quai, sous les grues bleues d'un port, par beau temps", "A large container ship at the quay, under the blue cranes of a port, in fine weather"),
       ("Felixstowe, 12 juillet 2017 : des porte-conteneurs à quai dans le premier port à conteneurs du pays.", "Felixstowe, 12 July 2017: container ships at the quay in the country's biggest container port.")),
    ('lignes', ("Gain de PIB attendu par accord", "Expected GDP gain by agreement"),
       [(("Australie, en 2035", "Australia, in 2035"), ("0,08 %", "0.08%"), 16, '#9db4de'), (("CPTPP", "CPTPP"), ("0,08 %", "0.08%"), 16, '#9db4de'),
        (("Inde, vers 2040", "India, around 2040"), ("0,13 %", "0.13%"), 26, '#6b4a2a'), (("UE, annoncé par Burnham", "EU, announced by Burnham"), ("0,5 %", "0.5%"), 100, '#27306b')],
       ("Estimations du gouvernement britannique", "UK government estimates")),
  ],
  ret=("Les nouveaux accords sont réels mais modestes : le grand large ne remplace pas le marché le plus proche.",
       "The new agreements are real but modest: the open sea does not replace the nearest market."),
),
dict(
  t=("Le prix de la puissance : l'aide sacrifiée à la défense", "The price of power: aid sacrificed to defence"),
  subs=[
    (("Une aide au développement à son plus bas depuis 1999", "Development aid at its lowest since 1999"),
     ["En 2020, le ministère du Développement international est absorbé par le Foreign Office : l'aide devient un outil de la diplomatie. En février 2025, le gouvernement annonce qu'il va la réduire à son niveau le plus bas depuis 1999, pour libérer de l'argent pour l'armée. D'ici 2027, la baisse atteindra environ <strong>42 %</strong> par rapport au record de 2023, selon l'organisme chargé de contrôler l'aide.",
      "In 2020 the Department for International Development is absorbed into the Foreign Office: aid becomes a tool of diplomacy. In February 2025 the government announces that it will cut it to its lowest level since 1999, to free money for the army. By 2027 the fall will reach about <strong>42%</strong> compared with the 2023 record, according to the body responsible for monitoring aid."]),
    (("La défense d'abord : un objectif relevé par étapes", "Defence first: a target raised in stages"),
     ["La défense devient la priorité du budget. Le gouvernement vise d'abord 2,5 % du revenu national en 2027, puis, avec ses alliés de l'OTAN réunis à La Haye en juin 2025, <strong>3,5 %</strong> d'ici 2035 pour la défense au sens strict. Le pays investit dans les sous-marins, les missiles et la dissuasion nucléaire, et il se présente comme l'un des plus gros contributeurs européens à l'OTAN.",
      "Defence becomes the budget's priority. The government first aims for 2.5% of national income in 2027, then, with its NATO allies gathered in The Hague in June 2025, <strong>3.5%</strong> by 2035 for defence in the strict sense. The country invests in submarines, missiles and the nuclear deterrent, and presents itself as one of the biggest European contributors to NATO."]),
    (("Puissance militaire ou puissance douce ?", "Military power or soft power?"),
     ["Cette priorité divise. Pour ses défenseurs, la sécurité de l'Europe passe avant tout, et seule une armée solide permet de peser. Pour ses critiques, réduire l'aide revient à sacrifier le <strong>soft power</strong>, c'est-à-dire l'influence par la santé, l'éducation ou l'aide d'urgence, que le Royaume-Uni a longtemps incarnée, notamment dans les catastrophes humanitaires.",
      "This priority divides opinion. For its defenders, Europe's security comes first, and only a strong army allows the country to carry weight. For its critics, cutting aid amounts to sacrificing <strong>soft power</strong>, meaning influence through health, education or emergency aid, which the United Kingdom long embodied around the world, notably in humanitarian disasters."]),
  ],
  side=[
    ('fig', IM + 'global-aide-nepal-2015.webp', ("L'intérieur d'un avion-cargo de la RAF, rempli de ballots d'aide emballés dans des filets", "The inside of an RAF cargo plane, full of aid bundles wrapped in nets"),
       ("Royaume-Uni, 27 avril 2015 : un avion de la RAF chargé d'aide britannique part pour le Népal après le séisme.", "United Kingdom, 27 April 2015: an RAF plane loaded with British aid leaves for Nepal after the earthquake.")),
    ('lignes', ("Aide et défense, en % du revenu national", "Aid and defence, % of national income"),
       [(("Aide, jusqu'en 2026", "Aid, until 2026"), ("0,5 %", "0.5%"), 14, '#9db4de'), (("Aide, en 2027", "Aid, in 2027"), ("0,3 %", "0.3%"), 9, '#9db4de'),
        (("Défense, en 2025", "Defence, in 2025"), ("2,32 %", "2.32%"), 66, '#6b4a2a'), (("Défense, objectif 2035", "Defence, 2035 target"), ("3,5 %", "3.5%"), 100, '#27306b')],
       ("OTAN, CGD", "NATO, CGD")),
  ],
  ret=("Pour financer sa défense, le Royaume-Uni réduit son aide : la puissance militaire passe avant la puissance douce.",
       "To finance its defence, the United Kingdom cuts its aid: military power comes before soft power."),
),
]

MOTS = [('outward-looking', 'ouvert sur le monde'), ('a free trade agreement', 'un accord de libre-échange'), ('a trading bloc', 'un bloc commercial'),
        ('the Indo-Pacific tilt', "le basculement vers l'Indo-Pacifique"), ('a nuclear-powered submarine', 'un sous-marin à propulsion nucléaire'), ('an aircraft carrier', 'un porte-avions'),
        ('hard power', 'la puissance militaire, la force'), ('soft power', "la puissance douce, l'influence"), ('foreign aid', "l'aide au développement"),
        ('to punch above its weight', 'jouer au-dessus de sa catégorie')]

ARTICLE = dict(href='../../../../actualites/en/articles/aukus-2026.html', img=A + 'aukus-2026.webp',
  alt=("Un sous-marin nucléaire, symbole du pacte AUKUS entre l'Australie, le Royaume-Uni et les États-Unis", "A nuclear submarine, symbol of the AUKUS pact between Australia, the United Kingdom and the United States"),
  meta=("Australie · août 2026", "Australia · August 2026"),
  titre=("AUKUS : Washington, Londres et Canberra réaffirment leur alliance autour des sous-marins nucléaires", "AUKUS: Washington, London and Canberra reaffirm their alliance around nuclear submarines"),
  resume=("En août 2026, les trois alliés confirment leur pacte malgré les doutes de Washington : base australienne ouverte aux sous-marins américains et <strong>accord sur les radars</strong> entre Londres et Canberra.",
          "In August 2026 the three allies confirm their pact despite Washington's doubts: an Australian base opened to American submarines and a <strong>radar agreement</strong> between London and Canberra."))

SOURCES = [
  (("15 juil. 2026", "15 July 2026"), 'GOV.UK', '#e7eefb', '#1d4f9c',
   ("L'accord de libre-échange avec l'Inde entre en vigueur et doit rapporter environ <strong>4,8 milliards de livres</strong> par an à terme.",
    "The free trade agreement with India comes into force and should bring about <strong>£4.8 billion</strong> a year in the long run."),
   'https://www.gov.uk/government/news/historic-uk-india-free-trade-agreement-is-now-in-effect', ("GOV.UK : UK-India trade deal now in effect", "GOV.UK: UK-India trade deal now in effect")),
  (("16 juil. 2026", "16 July 2026"), 'ICAI', '#fdf0e1', '#a4570c',
   ("L'aide britannique va baisser d'environ <strong>42 %</strong> entre le record de 2023 et 2027-2028.",
    "UK aid is set to fall by about <strong>42%</strong> between the 2023 record and 2027-28."),
   'https://icai.independent.gov.uk/uk-aid-spending-set-to-fall-by-around-42-as-major-shifts-in-development-priorities-take-effect-watchdog-finds/', ("ICAI : UK aid set to fall by around 42%", "ICAI: UK aid set to fall by around 42%")),
  (("27 mai 2026", "27 May 2026"), 'Notes from Poland', '#f1e8f8', '#6b2fa3',
   ("Le <strong>traité de Northolt</strong> approfondit la coopération de défense et de sécurité avec la Pologne.",
    "The <strong>Northolt treaty</strong> deepens defence and security cooperation with Poland."),
   'https://notesfrompoland.com/2026/05/27/poland-and-uk-sign-treaty-deepening-defence-and-security-ties/', ("Notes from Poland : the Northolt treaty", "Notes from Poland: the Northolt treaty")),
]
