"""Fiche express Royaume-Uni n° 01 : L'Empire britannique (décembre 2026).

Faite le 8 décembre 2026, première fiche du Royaume-Uni (gratuite : `l-empire-britannique` est déjà dans
FICHES_CIVI_GRATUITES de auth.js). Périmètre : la construction de l'Empire, l'Inde, la domination, la décolonisation.
Ne prend pas la place des fiches à venir « Le Commonwealth » (16) et « La mémoire de l'Empire » (17) : pas d'idée sur
les excuses, les réparations ni les statues (seulement les sources récentes, en bas).

Faits vérifiés le 8 décembre 2026 (recherche web) :
- Churchill, discours de Mansion House, 10 novembre 1942 : « I have not become the King's First Minister in order to
  preside over the liquidation of the British Empire » (transcription de l'International Churchill Society).
- Home Office, « How many people come to the UK via safe and legal (humanitarian) routes? », publié le 26 novembre 2026 :
  189 347 visas BN(O) accordés depuis l'ouverture de la voie (31 janvier 2021) ; 58 478 titres de séjour permanent.
- Al Jazeera, 11 avril 2026 : Londres met de côté le projet de loi sur la rétrocession des Chagos, faute de soutien de Trump.
  Traité signé le 22 mai 2025 (bail de 99 ans pour Diego Garcia), non ratifié.
- YouGov, 29 janvier 2025 : 33 % jugent l'Empire plutôt source de fierté, 21 % de honte, 39 % ni l'un ni l'autre ;
  les 18-24 ans répondent d'abord « honte » (35 %).
- Armée des Indes : environ 200 000 hommes en 1939, plus de 2,5 millions en 1945, plus grande armée de volontaires de l'histoire.
- Sommet du Commonwealth d'Antigua, 3 novembre 2026 (article du site).
De mémoire (non revérifié en ligne, faits classiques) : charte de la Compagnie des Indes orientales le 31 décembre 1600 ;
révolte de 1857 et Government of India Act (1858) ; Victoria impératrice des Indes (1877) ; Amritsar, 13 avril 1919,
379 morts selon le bilan officiel britannique ; indépendance de l'Inde le 15 août 1947, partition (environ 15 millions de
déplacés, de 200 000 à 2 millions de morts selon les estimations) ; Suez, novembre 1956 ; discours de Macmillan au Cap,
3 février 1960 ; conférence de Berlin (15 novembre 1884) ; traité de Paris (10 février 1763) ; Hong Kong, 1er juillet 1997
(6,5 millions d'habitants) ; Empire en 1920 : environ 35,5 millions de km², près d'un quart des terres ; 412 millions
d'habitants en 1913 (23 % de l'humanité) pour 46 millions au Royaume-Uni ; part de l'Inde dans la production mondiale :
24 % en 1700, 4 % en 1950 (estimations d'Angus Maddison).
Photos : navires de la Compagnie des Indes à Deptford, vers 1683 (National Maritime Museum, domaine public) ; entrée
solennelle de Lord Curzon à Delhi pour le durbar de 1903 (Roderick MacKenzie, 1907, Bristol Museums, domaine public) ;
impacts de balles de Jallianwala Bagh (Adam Jones, 2014, CC BY-SA 2.0) ; colonnes de réfugiés près de Baloke, septembre
1947 (Photo Division du gouvernement indien, domaine public en Inde) ; paras et commandos à Port Said, novembre 1956
(Imperial War Museum HU 4163, domaine public) ; héros : jubilé de diamant, 22 juin 1897 (Andrew Carrick Gow, domaine public).
"""

FICHE = {
    'slug': 'l-empire-britannique',
    'surligne': 'rgba(180,90,120,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/royaume-uni', 'pays': 'Royaume-Uni', 'fil': 'L’Empire britannique',
             'titre_fr': 'L’Empire britannique · Civilisation anglophone',
             'titre_en': 'The British Empire · Civilisation anglophone',
             'description': ('Fiche express sur l’Empire britannique : un empire né du commerce, l’Inde joyau de la Couronne, '
                             'la mission civilisatrice et la force, la partition de 1947 et la fin de la grande puissance à Suez. '
                             'En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '36% 50%'},
    'idees': [
        {'img': 'deptford', 'cadre': '50% 50%'},
        {'img': 'durbar', 'cadre': '50% 60%'},
        {'img': 'amritsar', 'cadre': '55% 40%'},
        {'img': 'partition', 'cadre': '50% 50%'},
        {'img': 'suez', 'cadre': '40% 50%'},
    ],
    'images': {
        'heros': 'images/monarchie-jubile-victoria-1897.webp',
        'deptford': 'images/empire-navires-deptford.webp',
        'durbar': 'images/empire-durbar-delhi-1903.webp',
        'amritsar': 'images/empire-amritsar-impacts.webp',
        'partition': 'images/empire-partition-refugies.webp',
        'suez': 'images/empire-suez-port-said.webp',
        'article': '../../../../actualites/en/images/commonwealth-chogm-antigua-barbuda-2026.webp',
    },
    'mots': [
        ('the British Empire', 'l’Empire britannique'),
        ('a colony', 'une colonie'),
        ('a dominion', 'un dominion (colonie autonome)'),
        ('the Raj', 'l’Inde britannique'),
        ('the jewel in the crown', 'le joyau de la Couronne'),
        ('the civilising mission', 'la mission civilisatrice'),
        ('divide and rule', 'diviser pour régner'),
        ('decolonisation', 'la décolonisation'),
        ('partition', 'la partition, le partage'),
        ('an overseas territory', 'un territoire d’outre-mer'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/commonwealth-chogm-antigua-barbuda-2026.html',
        'img': 'article',
        'alt': 'Une salle de conférence, une tribune devant une rangée de drapeaux des pays du Commonwealth et un écran « CHOGM »',
        'meta': 'Antigua-et-Barbuda · novembre 2026',
        'titre': 'Commonwealth : au sommet d’Antigua, le roi exprime sa « tristesse » sur la traite, sans excuses',
    },
    'sources': [
        {'org': 'Home Office', 'fond': '#e3f2ec', 'coul': '#16704f',
         'liens': [('https://www.gov.uk/government/statistics/immigration-system-statistics-year-ending-september-2026/how-many-people-come-to-the-uk-via-safe-and-legal-humanitarian-routes',
                    'Home Office : Safe and legal routes, Sept 2026')]},
        {'org': 'Al Jazeera', 'fond': '#fbeede', 'coul': '#a3570f',
         'liens': [('https://www.aljazeera.com/news/2026/4/11/uk-to-hold-off-on-deal-ceding-chagos-islands-amid-us-opposition',
                    'Al Jazeera : UK to hold off on Chagos deal')]},
        {'org': 'YouGov', 'fond': '#efe6f7', 'coul': '#6b3fa0',
         'liens': [('https://yougov.com/en-gb/articles/51483-british-attitudes-to-the-british-empire',
                    'YouGov : British attitudes to the Empire')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'Royaume-Uni · Fiche 01 · à lire en 5 minutes',
        'maj': '8 décembre 2026',
        'titre_h1': 'L’Empire<br>britannique',
        'intro': ('L’<strong>Empire britannique</strong> a été le plus vaste empire de l’histoire : au début des années 1920, il '
                  'couvre près d’un quart des terres du globe, du Canada à l’Inde et à l’Australie. Né du commerce et de la '
                  'puissance navale, il a fait d’une petite île la <strong>première puissance mondiale</strong>. Il s’est défait '
                  'en une génération, mais il a laissé l’anglais, le Commonwealth et des <strong>frontières</strong> encore '
                  'disputées.'),
        'citation': ('« Je ne suis pas devenu le Premier ministre du roi pour présider à la liquidation de l’Empire '
                     '<span style="white-space:nowrap">britannique. »</span>'),
        'citation_src': ('Winston Churchill, Premier ministre, discours à Mansion House (Londres), 10 novembre 1942 (« I have not '
                         'become the King’s First Minister in order to preside over the liquidation of the British Empire », '
                         'traduit)'),
        'heros_alt': 'Tableau : la reine Victoria en calèche devant les marches de la cathédrale Saint-Paul, entourée de chœurs et de soldats',
        'heros_legende': 'Londres, 22 juin 1897 : la reine Victoria devant la cathédrale Saint-Paul pour son jubilé de diamant, fête de l’Empire à son apogée.',
        'heros_credit': 'Tableau : Andrew Carrick Gow, domaine public',
        'idees': [
            {'annee': '1600', 'repere': '31 déc. · La Compagnie des Indes orientales',
             'titre': 'L’Empire naît du commerce : des compagnies privées et la Royal Navy ouvrent la voie aux conquêtes.',
             'texte': ('La reine Élisabeth Ire donne à la <strong>Compagnie des Indes orientales</strong> le monopole du commerce '
                       'avec l’Asie. Ce sont des marchands, plus que l’État, qui prennent pied outre-mer. La <strong>Royal '
                       'Navy</strong> protège leurs routes et fait de Londres le centre du <strong>commerce mondial</strong>.'),
             'legende': 'Deptford (Londres), vers 1683 : des navires de la Compagnie des Indes orientales à quai et dans le chantier naval, sur la Tamise.',
             'credit': 'Tableau : école anglaise / National Maritime Museum, domaine public'},
            {'annee': '1858', 'repere': 'La Couronne gouverne l’Inde',
             'titre': 'L’Inde, « joyau de la Couronne », est le cœur de l’Empire : un marché, une armée, un symbole.',
             'texte': ('Après la grande révolte de 1857, Londres retire l’Inde à la Compagnie et la gouverne directement : c’est '
                       'le <strong>Raj</strong>. En 1877, Victoria devient <strong>impératrice des Indes</strong>. L’Inde achète '
                       'les tissus anglais et fournit des <strong>soldats</strong> à tout l’Empire.'),
             'legende': 'Delhi, 29 décembre 1902 : le vice-roi Lord Curzon entre dans la ville à dos d’éléphant pour le durbar de 1903, devant la grande mosquée.',
             'credit': 'Tableau : Roderick MacKenzie / Bristol Museums, domaine public'},
            {'annee': '1919', 'repere': '13 avr. · Le massacre d’Amritsar',
             'titre': 'L’Empire se dit « mission civilisatrice », mais il repose aussi sur la force.',
             'texte': ('Les Britanniques disent apporter le progrès, le droit et le christianisme à des peuples jugés '
                       '<strong>inférieurs</strong>. Mais les révoltes sont réprimées. À Amritsar, des soldats tirent sur '
                       'une <strong>foule désarmée</strong> et tuent au moins 379 personnes : le massacre pousse l’Inde vers '
                       'l’<strong>indépendance</strong>.'),
             'legende': 'Amritsar (Inde), 2014 : des impacts de balles du massacre de 1919, encadrés de blanc sur un mur du jardin de Jallianwala Bagh.',
             'credit': 'Photo : Adam Jones, CC BY-SA 2.0'},
            {'annee': '1947', 'repere': '15 août · L’Inde indépendante',
             'titre': 'Ruiné par la guerre, le Royaume-Uni ne peut plus tenir l’Empire : l’Inde ouvre la voie à la décolonisation.',
             'texte': ('La guerre a vidé les caisses et les Indiens exigent leur liberté. Londres se retire vite et partage le '
                       'pays entre l’<strong>Inde</strong>, à majorité hindoue, et le <strong>Pakistan</strong>, musulman. La '
                       '<strong>partition</strong> jette sur les routes des millions de réfugiés et fait des centaines de '
                       'milliers de morts.'),
             'legende': 'Pendjab, septembre 1947 : vue d’avion de colonnes de réfugiés non musulmans, avec leurs chars à bœufs, qui fuient le Pakistan vers l’Inde.',
             'credit': 'Photo : Photo Division, gouvernement de l’Inde, domaine public'},
            {'annee': '1956', 'repere': 'Nov. · La crise de Suez',
             'titre': 'Suez révèle la fin de la grande puissance : le Royaume-Uni laisse partir ses colonies et cherche d’autres appuis.',
             'texte': ('Londres et Paris envahissent l’Égypte pour reprendre le canal de Suez, nationalisé par Nasser. Les '
                       '<strong>États-Unis</strong> les forcent à reculer : le pays ne peut plus agir seul. Dans les années 1960, '
                       'la plupart des colonies d’Afrique et des Caraïbes deviennent <strong>indépendantes</strong>.'),
             'legende': 'Port-Saïd (Égypte), novembre 1956 : des parachutistes et des commandos britanniques font leur jonction dans une ville en ruines.',
             'credit': 'Photo : Imperial War Museum, domaine public'},
        ],
        'chiffres': [
            {'etiquette': 'Part des terres du globe', 'grand': '24 %',
             'barres': [('Empire britannique, 1920', '24 %', 24, 'r'), ('Royaume-Uni seul', '0,2 %', 0.2, 'e')],
             'texte': ('Au début des années 1920, l’Empire couvre près d’<strong>un quart des terres</strong>, plus de cent fois la '
                       'superficie du Royaume-Uni.')},
            {'etiquette': 'Habitants de l’Empire en 1913', 'grand': '412 millions', 'taille': 44,
             'barres': [('Empire britannique', '412 M', 412, 'r'), ('Royaume-Uni', '46 M', 46, 'e')],
             'texte': ('Près d’<strong>un humain sur quatre</strong> vit alors sous la Couronne, neuf fois plus que dans la '
                       'métropole.')},
            {'etiquette': 'Part de l’Inde dans la production mondiale', 'grand': '4 %',
             'barres': [('En 1700', '24 %', 24, 'e'), ('En 1950', '4 %', 4, 'r')],
             'texte': ('L’Inde, géant économique avant la conquête, ne pèse presque plus rien à l’indépendance : son '
                       '<strong>textile</strong> a souffert de la concurrence anglaise pendant que l’Occident s’industrialisait.')},
            {'etiquette': 'Soldats de l’armée des Indes', 'grand': '2,5 millions', 'taille': 44,
             'barres': [('En 1939', '0,2 M', 0.2, 'e'), ('En 1945', '2,5 M', 2.5, 'r')],
             'texte': ('Pendant la Seconde Guerre mondiale, elle devient la plus grande <strong>armée de volontaires</strong> de '
                       'l’histoire : l’Empire fournit ses hommes à Londres.')},
        ],
        'dates_s': 'la plus récente en premier : quand l’Empire s’agrandit, et quand il se défait',
        'sens': {'v': '▲ L’Empire s’agrandit', 'r': '▼ L’Empire se défait'},
        'dates': [
            {'date': '22 mai 2025', 'sens': 'r', 'titre': 'Les Chagos rendues à Maurice',
             'texte': ('Londres signe un traité qui rend l’<strong>archipel des Chagos</strong> à Maurice et loue pour 99 ans la '
                       'base de Diego Garcia ; fin 2026, il n’est toujours pas <strong>ratifié</strong>.')},
            {'date': '1er juil. 1997', 'sens': 'r', 'titre': 'Hong Kong rendue à la Chine',
             'texte': ('La dernière grande colonie et ses 6,5 millions d’habitants passent sous souveraineté chinoise : pour '
                       'beaucoup, c’est la <strong>fin de l’Empire</strong>.')},
            {'date': '3 févr. 1960', 'sens': 'r', 'titre': 'Le « vent du changement »',
             'texte': ('Au Cap, le Premier ministre Harold Macmillan reconnaît la force du <strong>nationalisme africain</strong> : '
                       'les colonies d’Afrique deviennent indépendantes les unes après les autres.')},
            {'date': '15 nov. 1884', 'sens': 'v', 'titre': 'La conférence de Berlin',
             'texte': ('Les Européens se <strong>partagent l’Afrique</strong> : le Royaume-Uni y rêve d’une ligne de colonies '
                       '« du Cap au Caire ».')},
            {'date': '10 févr. 1763', 'sens': 'v', 'titre': 'Le traité de Paris',
             'texte': ('Vainqueur de la France, le Royaume-Uni gagne le <strong>Canada</strong> et domine l’Inde ; il perd pourtant '
                       'ses <strong>treize colonies</strong> d’Amérique vingt ans plus tard.')},
        ],
        'article_resume': ('Au sommet du Commonwealth, le 3 novembre 2026, Charles III dit son « horreur » de la traite négrière '
                           'sans présenter d’<strong>excuses</strong> ; le Premier ministre Andy Burnham exclut toute '
                           '<strong>réparation</strong>.'),
        'sources': [
            {'date': '26 nov. 2026',
             'texte': ('Depuis 2021, 189 347 Hongkongais ont reçu un <strong>visa BN(O)</strong>, ouvert aux anciens sujets '
                       'britanniques de la colonie ; les premiers peuvent désormais <strong>s’installer</strong> pour de bon.')},
            {'date': '11 avr. 2026',
             'texte': ('Faute du soutien de Donald Trump, Londres met de côté la loi qui devait rendre les <strong>Chagos</strong> '
                       'à Maurice : la dernière <strong>décolonisation</strong> reste en suspens.')},
            {'date': 'janv. 2025',
             'texte': ('Un Britannique sur trois voit dans l’Empire plutôt une <strong>source de fierté</strong>, un sur cinq une '
                       '<strong>source de honte</strong> ; chez les 18-24 ans, la honte l’emporte.')},
        ],
    },
    'en': {
        'ligne': 'United Kingdom · Fiche 01 · 5-minute read',
        'maj': '8 December 2026',
        'titre_h1': 'The British<br>Empire',
        'intro': ('The <strong>British Empire</strong> was the largest empire in history: in the early 1920s, it covered nearly a '
                  'quarter of the world’s land, from Canada to India and Australia. Born of trade and naval power, it turned a '
                  'small island into the <strong>world’s leading power</strong>. It came apart within a generation, but it '
                  'left behind the English language, the Commonwealth and <strong>borders</strong> that are still disputed.'),
        'citation': ('“I have not become the King’s First Minister in order to preside over the liquidation of the British '
                     '<span style="white-space:nowrap">Empire.”</span>'),
        'citation_src': 'Winston Churchill, Prime Minister, speech at the Mansion House, London, 10 November 1942',
        'heros_alt': 'Painting: Queen Victoria in an open carriage before the steps of St Paul’s Cathedral, surrounded by choirs and soldiers',
        'heros_legende': 'London, 22 June 1897: Queen Victoria outside St Paul’s Cathedral for her Diamond Jubilee, a celebration of the Empire at its height.',
        'heros_credit': 'Painting: Andrew Carrick Gow, public domain',
        'idees': [
            {'annee': '1600', 'repere': '31 Dec · The East India Company',
             'titre': 'The Empire was born of trade: private companies and the Royal Navy paved the way for conquest.',
             'texte': ('Queen Elizabeth I granted the <strong>East India Company</strong> a monopoly on trade with Asia. Merchants, '
                       'more than the state, gained a foothold overseas. The <strong>Royal Navy</strong> protected their routes '
                       'and made London the hub of <strong>world trade</strong>.'),
             'legende': 'Deptford, London, around 1683: East India Company ships moored and in the shipyard, on the Thames.',
             'credit': 'Painting: English School / National Maritime Museum, public domain'},
            {'annee': '1858', 'repere': 'The Crown takes over India',
             'titre': 'India, “the jewel in the crown”, was the heart of the Empire: a market, an army and a symbol of power.',
             'texte': ('After the great revolt of 1857, London took India away from the Company and ruled it directly: this was '
                       'the <strong>Raj</strong>. In 1877, Victoria became <strong>Empress of India</strong>. India bought '
                       'British cloth and supplied <strong>soldiers</strong> to the whole Empire.'),
             'legende': 'Delhi, 29 December 1902: the Viceroy, Lord Curzon, enters the city on an elephant for the 1903 Durbar, past the Great Mosque.',
             'credit': 'Painting: Roderick MacKenzie / Bristol Museums, public domain'},
            {'annee': '1919', 'repere': '13 Apr · The Amritsar massacre',
             'titre': 'The Empire saw itself as a “civilising mission”, but it also rested on force.',
             'texte': ('The British claimed to bring progress, law and Christianity to peoples they saw as '
                       '<strong>inferior</strong>. But every revolt was harshly put down. In Amritsar, troops fired on an '
                       '<strong>unarmed crowd</strong>, killing at least 379 people: the massacre pushed India towards '
                       '<strong>independence</strong>.'),
             'legende': 'Amritsar, India, 2014: bullet holes from the 1919 massacre, outlined in white on a wall of the Jallianwala Bagh garden.',
             'credit': 'Photo: Adam Jones, CC BY-SA 2.0'},
            {'annee': '1947', 'repere': '15 Aug · India gains independence',
             'titre': 'Drained by the war, Britain could no longer hold the Empire: India led the way to decolonisation.',
             'texte': ('The war had emptied the coffers and Indians demanded their freedom. London pulled out fast and split the '
                       'country between <strong>India</strong>, mostly Hindu, and Muslim <strong>Pakistan</strong>. '
                       '<strong>Partition</strong> drove millions of refugees onto the roads and left hundreds of thousands '
                       'dead.'),
             'legende': 'Punjab, September 1947: an aerial view of columns of non-Muslim refugees, with their bullock carts, fleeing Pakistan for India.',
             'credit': 'Photo: Photo Division, Government of India, public domain'},
            {'annee': '1956', 'repere': 'Nov · The Suez Crisis',
             'titre': 'Suez exposed the end of great-power status: Britain let its colonies go and looked for other support.',
             'texte': ('London and Paris invaded Egypt to take back the Suez Canal, nationalised by Nasser. The <strong>United '
                       'States</strong> forced them to back down: Britain could no longer act alone. In the 1960s, most colonies '
                       'in Africa and the Caribbean became <strong>independent</strong>.'),
             'legende': 'Port Said, Egypt, November 1956: British paratroopers and commandos link up in a city in ruins.',
             'credit': 'Photo: Imperial War Museum, public domain'},
        ],
        'chiffres': [
            {'etiquette': 'Share of the world’s land', 'grand': '24%',
             'barres': [('British Empire, 1920', '24%', 24, 'r'), ('United Kingdom alone', '0.2%', 0.2, 'e')],
             'texte': ('In the early 1920s, the Empire covered nearly <strong>a quarter of the world’s land</strong>, more than a '
                       'hundred times the size of the UK.')},
            {'etiquette': 'People in the Empire in 1913', 'grand': '412 million', 'taille': 44,
             'barres': [('British Empire', '412 m', 412, 'r'), ('United Kingdom', '46 m', 46, 'e')],
             'texte': ('Nearly <strong>one human in four</strong> then lived under the Crown, nine times as many as in Britain '
                       'itself.')},
            {'etiquette': 'India’s share of world output', 'grand': '4%',
             'barres': [('In 1700', '24%', 24, 'e'), ('In 1950', '4%', 4, 'r')],
             'texte': ('India, an economic giant before the conquest, counted for almost nothing at independence: its '
                       '<strong>textile industry</strong> suffered from British competition as the West industrialised.')},
            {'etiquette': 'Soldiers in the Indian Army', 'grand': '2.5 million', 'taille': 44,
             'barres': [('In 1939', '0.2 m', 0.2, 'e'), ('In 1945', '2.5 m', 2.5, 'r')],
             'texte': ('During the Second World War, it became the largest <strong>volunteer army</strong> in history: the Empire '
                       'supplied London with men.')},
        ],
        'dates_s': 'the most recent first: when the Empire grows, and when it comes apart',
        'sens': {'v': '▲ The Empire grows', 'r': '▼ The Empire comes apart'},
        'dates': [
            {'date': '22 May 2025', 'sens': 'r', 'titre': 'The Chagos handed to Mauritius',
             'texte': ('London signs a treaty returning the <strong>Chagos Islands</strong> to Mauritius and leasing back the '
                       'Diego Garcia base for 99 years; by late 2026, it has still not been <strong>ratified</strong>.')},
            {'date': '1 July 1997', 'sens': 'r', 'titre': 'Hong Kong returned to China',
             'texte': ('The last major colony and its 6.5 million people pass under Chinese sovereignty: for many, it is the '
                       '<strong>end of empire</strong>.')},
            {'date': '3 Feb 1960', 'sens': 'r', 'titre': 'The “wind of change”',
             'texte': ('In Cape Town, Prime Minister Harold Macmillan acknowledges the strength of <strong>African '
                       'nationalism</strong>: the African colonies become independent one after another.')},
            {'date': '15 Nov 1884', 'sens': 'v', 'titre': 'The Berlin Conference',
             'texte': ('The Europeans <strong>carve up Africa</strong>: Britain dreams of a chain of colonies “from the Cape to '
                       'Cairo”.')},
            {'date': '10 Feb 1763', 'sens': 'v', 'titre': 'The Treaty of Paris',
             'texte': ('Victorious over France, Britain gains <strong>Canada</strong> and dominates India; yet it loses its '
                       '<strong>thirteen American colonies</strong> twenty years later.')},
        ],
        'article_resume': ('At the Commonwealth summit on 3 November 2026, Charles III spoke of his “horror” at the slave trade '
                           'without offering an <strong>apology</strong>; Prime Minister Andy Burnham ruled out any '
                           '<strong>reparations</strong>.'),
        'sources': [
            {'date': '26 Nov 2026',
             'texte': ('Since 2021, 189,347 Hong Kongers have received a <strong>BN(O) visa</strong>, open to former British '
                       'subjects of the colony; the first can now <strong>settle</strong> for good.')},
            {'date': '11 Apr 2026',
             'texte': ('Without Donald Trump’s backing, London shelves the bill that was to return the <strong>Chagos</strong> '
                       'to Mauritius: the last <strong>decolonisation</strong> is on hold.')},
            {'date': 'Jan 2025',
             'texte': ('One Briton in three sees the Empire as more a <strong>source of pride</strong>, one in five as a '
                       '<strong>source of shame</strong>; among 18-24-year-olds, shame comes first.')},
        ],
    },
}
