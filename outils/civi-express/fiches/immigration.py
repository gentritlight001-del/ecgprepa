"""Fiche express États-Unis n° 19 : L'immigration (décembre 2026).

Faite à la demande du propriétaire (« fiche 19 »), le 7 décembre 2026. Périmètre : l'histoire de l'immigration, les
sans-papiers et les expulsions. La frontière avec le Mexique (mur, asile, passages) est laissée à la fiche 20, le droit du
sol à la fiche 02 (son article) et les villes sanctuaires à la fiche 08.

Faits vérifiés le 7 décembre 2026 (recherche web ; pewresearch.org, brookings.edu et aljazeera.com sont bloqués pour les
outils de la session : liens lus dans les résultats de recherche, pas ouverts) :
- Pew : 53,3 millions d'immigrés en janvier 2025 (15,8 % de la population, record), 51,9 millions en juin 2025 (15,4 %),
  première baisse depuis les années 1960.
- Pew, 21 août 2025 : 14 millions de sans-papiers en 2023 (record), contre 10,5 millions en 2021.
- Pew : en 1960, 6 % des immigrés nés au Mexique et 3 % dans le reste de l'Amérique latine (84 % en Europe, au Canada et en
  Amérique du Nord) ; en 2023, 52 % nés en Amérique latine.
- DHS, 12 novembre 2026 : 483 200 expulsions par l'ICE pendant l'exercice 2026 (record de l'agence) ; 271 484 pendant
  l'exercice 2024 ; plus de 491 000 arrestations (Al Jazeera, Boston Globe). Le TRAC en compte moins (316 312 au 24 août).
- Brookings, mise à jour de décembre 2026 : solde migratoire de −260 000 à −70 000 en 2025 et de −890 000 à −340 000 en 2026 ;
  janvier 2026 : premier solde négatif depuis au moins cinquante ans.
- Minneapolis : Renee Good tuée par un agent de l'ICE le 7 janvier 2026, Alex Pretti tué par un agent de la police des
  frontières plus tard en janvier ; Kristi Noem remplacée ensuite par Markwayne Mullin (NPR, The Hill).
- Loi Laken Riley signée le 29 janvier 2025, première loi du second mandat (NPR, CBS, Axios).
- Vidéo : Face the Nation (CBS News), « ICE announces record deportations in 2026 » (titre et chaîne vérifiés par oEmbed).
De mémoire (histoire classique, non revérifiée en ligne) : poème d'Emma Lazarus (1883), statue inaugurée le 28 octobre
1886 ; Ellis Island ouvert le 1er janvier 1892 (environ 12 millions de passages jusqu'en 1954) ; loi d'exclusion des
Chinois du 6 mai 1882 ; loi Johnson-Reed du 26 mai 1924 ; loi Hart-Celler signée le 3 octobre 1965 à Liberty Island ; loi
IRCA du 6 novembre 1986 (environ 2,7 millions de régularisés) ; DACA annoncé le 15 juin 2012 ; part des immigrés de 14,8 % en
1890 (Census).
"""

FICHE = {
    'slug': 'l-immigration',
    'surligne': 'rgba(230,120,60,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'L’immigration',
             'titre_fr': 'L’immigration · Civilisation anglophone',
             'titre_en': 'Immigration · Civilisation anglophone',
             'description': ('Fiche express sur l’immigration aux États-Unis : la nation d’immigrés, une porte toujours '
                             'sélective, la loi de 1965, les sans-papiers et les Dreamers, les expulsions massives depuis 2025. '
                             'En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '45% 60%'},
    'idees': [
        {'img': 'ellis', 'cadre': '50% 50%'},
        {'img': 'chinois', 'cadre': '50% 40%'},
        {'img': 'loi1965', 'cadre': '50% 60%'},
        {'img': 'dreamers', 'cadre': '50% 30%'},
        {'img': 'ice', 'cadre': '50% 50%'},
    ],
    'images': {
        'heros': 'images/immig-heros.webp',
        'ellis': 'images/immig-ellis-island.webp',
        'chinois': 'images/immig-exclusion-chinoise.webp',
        'loi1965': 'images/immigration-loi-1965.webp',
        'dreamers': 'images/immig-dreamers.webp',
        'ice': 'images/immig-ice.webp',
        'article': '../../../../actualites/en/images/ice-smart-glasses.webp',
    },
    'mots': [
        ('a nation of immigrants', 'une nation d’immigrés'),
        ('the melting pot', 'le creuset'),
        ('a quota', 'un quota'),
        ('a green card', 'une carte de résident permanent'),
        ('naturalization', 'la naturalisation'),
        ('undocumented immigrants', 'les sans-papiers'),
        ('a Dreamer', 'un jeune arrivé enfant sans papiers'),
        ('to deport', 'expulser'),
        ('mass deportations', 'les expulsions de masse'),
        ('nativism', 'le rejet des étrangers'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/ice-smart-glasses-2026.html',
        'img': 'article',
        'alt': 'Veste d’un agent de l’ICE : inscription « Police ICE » et insignes dorés',
        'meta': 'États-Unis · mai 2026',
        'titre': 'L’ICE équipé de lunettes intelligentes de reconnaissance faciale : la surveillance biométrique s’invite dans la rue',
    },
    'sources': [
        {'org': 'Brookings', 'fond': '#e6edf9', 'coul': '#1f4e96',
         'liens': [('https://www.brookings.edu/articles/macroeconomic-implications-of-immigration-flows-2025-2028-december-2026-update/',
                    'Brookings : Immigration flows, December 2026 update')]},
        {'org': 'Al Jazeera', 'fond': '#fbeede', 'coul': '#a3570f',
         'liens': [('https://www.aljazeera.com/news/2026/11/13/us-reports-record-number-of-deportations-and-arrests-in-2026',
                    'Al Jazeera : US reports record deportations'),
                   ('https://youtu.be/9VNmjB6WxFc', '▶ CBS News : ICE announces record deportations (2 min)')]},
        {'org': 'Pew Research Center', 'fond': '#e3f2ec', 'coul': '#16704f',
         'liens': [('https://www.pewresearch.org/short-reads/2025/08/21/key-findings-about-us-immigrants/',
                    'Pew : Key findings about U.S. immigrants')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 19 · à lire en 5 minutes',
        'maj': '7 décembre 2026',
        'titre_h1': 'L’immigration',
        'intro': ('Les États-Unis se racontent comme une <strong>nation d’immigrés</strong> : presque tous les Américains '
                  'descendent de gens venus d’ailleurs, de gré ou de force. Mais le pays n’a jamais cessé de débattre de '
                  'qui peut entrer et rester. Ce débat parle d’économie, et plus encore d’<strong>identité</strong> : '
                  'qu’est-ce qu’être américain ?'),
        'citation': ('« Donnez-moi vos pauvres, vos exténués, vos masses entassées qui aspirent à respirer '
                     '<span style="white-space:nowrap">librement. »</span>'),
        'citation_src': ('Emma Lazarus, poème « The New Colossus », 1883, gravé au pied de la statue de la Liberté '
                         '(« Give me your tired, your poor, / Your huddled masses yearning to breathe free », traduit)'),
        'heros_alt': 'Une foule d’immigrants serrés sur le pont d’un paquebot transatlantique',
        'heros_legende': 'Sur l’Atlantique, vers 1906 : des centaines d’immigrants, hommes, femmes et enfants, entassés sur le pont d’un paquebot.',
        'heros_credit': 'Photo : Edwin Levick / Bibliothèque du Congrès, domaine public',
        'idees': [
            {'annee': '1892', 'repere': 'Ellis Island ouvre ses portes',
             'titre': 'L’immigration est au cœur du récit national : l’Amérique se pense comme une terre d’accueil.',
             'texte': ('Environ <strong>12 millions</strong> d’immigrés passent par Ellis Island, à New York, jusqu’en 1954. '
                       'Irlandais, Italiens, Juifs d’Europe de l’Est y deviennent américains. Le mythe du '
                       '<strong>melting pot</strong>, le creuset où les origines se fondent, naît de ces vagues.'),
             'legende': 'Ellis Island (New York), 1902 : des immigrants, ballots à la main, débarquent sur l’île devant les bâtiments d’accueil.',
             'credit': 'Photo : auteur inconnu / Bibliothèque du Congrès, domaine public'},
            {'annee': '1882', 'repere': 'Les Chinois sont exclus',
             'titre': 'Mais la porte a toujours été sélective : chaque vague a fait peur, et l’on a trié selon l’origine.',
             'texte': ('En 1882, la première loi d’exclusion vise les <strong>Chinois</strong>. En 1924, des '
                       '<strong>quotas par pays</strong> ferment presque la porte aux Européens du Sud et de l’Est et '
                       'excluent les Asiatiques. Ce rejet des étrangers, le <strong>nativisme</strong>, revient à chaque '
                       'grande vague.'),
             'legende': 'États-Unis, 1882 : « The Only One Barred Out », caricature du Frank Leslie’s Illustrated Newspaper ; la porte de la Liberté est ouverte à tous, sauf aux Chinois.',
             'credit': 'Image : Bibliothèque du Congrès, domaine public'},
            {'annee': '1965', 'repere': '3 oct. · La loi Hart-Celler',
             'titre': 'La loi de 1965 met fin aux quotas par origine et change le visage du pays.',
             'texte': ('Signée au pied de la statue de la Liberté, elle privilégie le <strong>regroupement familial</strong> et '
                       'les qualifications. Les immigrés viennent désormais surtout d’<strong>Amérique latine</strong> et '
                       'd’<strong>Asie</strong>, et non plus d’Europe. Personne ne l’avait prévu.'),
             'legende': 'Liberty Island (New York), 3 octobre 1965 : Lyndon Johnson signe la loi Hart-Celler, entouré notamment des sénateurs Edward et Robert Kennedy.',
             'credit': 'Photo : Yoichi Okamoto / Bibliothèque LBJ, domaine public'},
            {'annee': '2012', 'repere': '15 juin · Les « Dreamers » protégés',
             'titre': 'Depuis 1986, le Congrès ne réforme plus : des millions de sans-papiers vivent dans l’entre-deux.',
             'texte': ('La dernière grande <strong>régularisation</strong> date de 1986. Depuis, chaque réforme échoue au Congrès. '
                       'En 2012, Barack Obama protège seulement par décret les <strong>Dreamers</strong>, arrivés enfants '
                       'sans papiers : une protection <strong>provisoire</strong>, sans droit à la nationalité.'),
             'legende': 'San Francisco, 5 septembre 2017 : le jour où Donald Trump annonce la fin du DACA, des manifestants défendent les Dreamers, en anglais et en espagnol.',
             'credit': 'Photo : Pax Ahimsa Gethen, CC BY-SA 4.0'},
            {'annee': '2025', 'repere': 'Les expulsions de masse commencent',
             'titre': 'Depuis 2025, Washington mise sur les expulsions de masse, au prix de fortes tensions.',
             'texte': ('Donald Trump promet la plus grande <strong>campagne d’expulsions</strong> de l’histoire. Les agents de '
                       'l’ICE, la police de l’immigration, multiplient les arrestations dans les villes, jusqu’aux '
                       '<strong>morts de Minneapolis</strong> en janvier 2026. Pour la première fois depuis un demi-siècle, '
                       'il sort plus de migrants qu’il n’en entre.'),
             'legende': 'Minneapolis, 23 janvier 2026 : manifestation contre l’ICE par un froid glacial ; une pancarte proclame « ICE out! Fuera ICE! ».',
             'credit': 'Photo : Fibonacci Blue, CC BY 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'Part des immigrés dans la population', 'grand': '15,8 %',
             'barres': [('1890', '14,8 %', 14.8, 'e'), ('Janvier 2025', '15,8 %', 15.8, 'r')],
             'texte': ('<strong>53,3 millions</strong> d’immigrés début 2025, un record : leur part dépasse celle de '
                       'l’<strong>âge d’Ellis Island</strong>. Elle recule depuis, pour la première fois depuis les années 1960.')},
            {'etiquette': 'Immigrés nés en Amérique latine', 'grand': '52 %',
             'barres': [('1960', '9 %', 9, 'e'), ('2023', '52 %', 52, 'r')],
             'texte': ('En 1960, <strong>84 %</strong> des immigrés venaient d’Europe ou du Canada. La loi de 1965 a '
                       '<strong>renversé</strong> l’origine des arrivants.')},
            {'etiquette': 'Sans-papiers', 'grand': '14 millions',
             'barres': [('2021', '10,5 M', 10.5, 'e'), ('2023', '14 M', 14, 'r')],
             'texte': ('Un <strong>record</strong> en 2023, soit 4 % de la population et plus d’un immigré sur quatre. Ils '
                       'travaillent souvent dans l’<strong>agriculture</strong>, le bâtiment et les services.')},
            {'etiquette': 'Expulsions par l’ICE, sur un an', 'grand': '483 200',
             'barres': [('2024', '271 484', 271484, 'e'), ('2026', '483 200', 483200, 'r')],
             'texte': ('Un <strong>record</strong> pour l’agence, annoncé par le gouvernement ; des chercheurs indépendants en '
                       'comptent moins. L’objectif affiché reste d’<strong>un million</strong> par an.')},
        ],
        'dates_s': 'la plus récente en premier : le pays ouvre-t-il ou ferme-t-il sa porte ?',
        'sens': {'v': '▲ La porte s’ouvre', 'r': '▼ La porte se ferme'},
        'dates': [
            {'date': '7 janv. 2026', 'sens': 'r', 'titre': 'Une femme tuée par l’ICE à Minneapolis',
             'texte': ('La mort de Renee Good, puis d’Alex Pretti, tués par des agents fédéraux, déclenche des '
                       '<strong>manifestations</strong> dans tout le pays et coûte son poste à la ministre Kristi Noem.')},
            {'date': '29 janv. 2025', 'sens': 'r', 'titre': 'La loi Laken Riley',
             'texte': ('Première loi du second mandat de Donald Trump : les sans-papiers <strong>inculpés</strong> d’un simple '
                       'vol doivent être <strong>détenus</strong> jusqu’à leur expulsion, même sans condamnation.')},
            {'date': '6 nov. 1986', 'sens': 'v', 'titre': 'La grande régularisation',
             'texte': ('Ronald Reagan signe une loi qui régularise environ <strong>2,7 millions</strong> de sans-papiers et '
                       'sanctionne les employeurs qui en embauchent. La dernière de cette <strong>ampleur</strong>.')},
            {'date': '26 mai 1924', 'sens': 'r', 'titre': 'Les quotas par origine',
             'texte': ('La loi Johnson-Reed limite chaque nationalité selon sa part dans la population de 1890 : les '
                       '<strong>Italiens</strong> et les Juifs d’Europe de l’Est sont visés, les Asiatiques <strong>exclus</strong>.')},
            {'date': '28 oct. 1886', 'sens': 'v', 'titre': 'La statue de la Liberté',
             'texte': ('Offerte par la France, elle est inaugurée à l’entrée du port de New York et devient le '
                       '<strong>premier visage</strong> de l’Amérique pour des millions d’<strong>arrivants</strong>.')},
        ],
        'article_resume': ('Des documents budgétaires révèlent en avril 2026 un projet de <strong>lunettes à reconnaissance '
                           'faciale</strong> pour les agents de l’ICE : la crainte d’une <strong>surveillance de masse</strong> '
                           'qui dépasse l’immigration.'),
        'sources': [
            {'date': 'déc. 2026',
             'texte': ('Le solde migratoire est <strong>négatif</strong> en 2025 et le serait plus encore en 2026 : jusqu’à '
                       '<strong>890 000</strong> départs de plus que d’arrivées.')},
            {'date': '13 nov. 2026',
             'texte': ('Le gouvernement annonce un record de <strong>483 200 expulsions</strong> et plus de 491 000 '
                       '<strong>arrestations</strong> en un an.')},
            {'date': '21 août 2025',
             'texte': ('Le nombre de sans-papiers atteint un <strong>record</strong> de 14 millions en 2023, avant la '
                       '<strong>baisse</strong> amorcée en 2025.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 19 · 5-minute read',
        'maj': '7 December 2026',
        'titre_h1': 'Immigration',
        'intro': ('The United States tells its story as a <strong>nation of immigrants</strong>: nearly all Americans descend '
                  'from people who came from elsewhere, by choice or by force. Yet the country has never stopped arguing '
                  'over who may come in and stay. The debate is about the economy, and even more about '
                  '<strong>identity</strong>: what does it mean to be American?'),
        'citation': ('“Give me your tired, your poor, / Your huddled masses yearning to breathe '
                     '<span style="white-space:nowrap">free.”</span>'),
        'citation_src': 'Emma Lazarus, “The New Colossus”, 1883, engraved at the foot of the Statue of Liberty',
        'heros_alt': 'A crowd of immigrants packed on the deck of a transatlantic liner',
        'heros_legende': 'On the Atlantic, around 1906: hundreds of immigrants, men, women and children, crowded on the deck of a liner.',
        'heros_credit': 'Photo: Edwin Levick / Library of Congress, public domain',
        'idees': [
            {'annee': '1892', 'repere': 'Ellis Island opens',
             'titre': 'Immigration is at the heart of the national story: America sees itself as a land of welcome.',
             'texte': ('About <strong>12 million</strong> immigrants passed through Ellis Island, in New York, until 1954. '
                       'Irish, Italians and Eastern European Jews became Americans there. The myth of the '
                       '<strong>melting pot</strong>, where origins blend, was born of these waves.'),
             'legende': 'Ellis Island, New York, 1902: immigrants carrying bundles land on the island in front of the reception buildings.',
             'credit': 'Photo: unknown author / Library of Congress, public domain'},
            {'annee': '1882', 'repere': 'The Chinese are excluded',
             'titre': 'Yet the door has always been selective: each wave caused fear, and newcomers were sorted by origin.',
             'texte': ('In 1882 the first exclusion law targeted the <strong>Chinese</strong>. In 1924 <strong>national '
                       'quotas</strong> almost shut the door on Southern and Eastern Europeans and barred Asians. This '
                       'hostility to foreigners, <strong>nativism</strong>, returns with every great wave.'),
             'legende': 'United States, 1882: “The Only One Barred Out”, a cartoon from Frank Leslie’s Illustrated Newspaper; the gate of Liberty is open to all except the Chinese.',
             'credit': 'Image: Library of Congress, public domain'},
            {'annee': '1965', 'repere': '3 Oct · The Hart-Celler Act',
             'titre': 'The 1965 law ended quotas by origin and changed the face of the country.',
             'texte': ('Signed at the foot of the Statue of Liberty, it favoured <strong>family reunification</strong> and '
                       'skills. Immigrants now came mostly from <strong>Latin America</strong> and <strong>Asia</strong>, '
                       'no longer from Europe. Nobody had foreseen it.'),
             'legende': 'Liberty Island, New York, 3 October 1965: Lyndon Johnson signs the Hart-Celler Act, with Senators Edward and Robert Kennedy among those around him.',
             'credit': 'Photo: Yoichi Okamoto / LBJ Library, public domain'},
            {'annee': '2012', 'repere': '15 June · “Dreamers” protected',
             'titre': 'Since 1986 Congress has failed to reform: millions of undocumented people live in limbo.',
             'texte': ('The last major <strong>amnesty</strong> dates from 1986. Since then every reform has failed in '
                       'Congress. In 2012 Barack Obama protected, by executive action only, the <strong>Dreamers</strong> '
                       'brought in as children: a <strong>temporary</strong> shield, with no path to citizenship.'),
             'legende': 'San Francisco, 5 September 2017: on the day Donald Trump announces the end of DACA, protesters defend the Dreamers, in English and Spanish.',
             'credit': 'Photo: Pax Ahimsa Gethen, CC BY-SA 4.0'},
            {'annee': '2025', 'repere': 'Mass deportations begin',
             'titre': 'Since 2025 Washington has bet on mass deportations, at the cost of sharp tensions.',
             'texte': ('Donald Trump promised the largest <strong>deportation campaign</strong> in history. Agents of ICE, the '
                       'immigration police, stepped up arrests in cities, up to the <strong>deaths in Minneapolis</strong> '
                       'in January 2026. For the first time in half a century, more migrants leave than arrive.'),
             'legende': 'Minneapolis, 23 January 2026: a protest against ICE in freezing cold; one sign reads “ICE out! Fuera ICE!”.',
             'credit': 'Photo: Fibonacci Blue, CC BY 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'Immigrants’ share of the population', 'grand': '15.8%',
             'barres': [('1890', '14.8%', 14.8, 'e'), ('January 2025', '15.8%', 15.8, 'r')],
             'texte': ('<strong>53.3 million</strong> immigrants in early 2025, a record: their share topped that of the '
                       '<strong>Ellis Island era</strong>. It has fallen since, for the first time since the 1960s.')},
            {'etiquette': 'Immigrants born in Latin America', 'grand': '52%',
             'barres': [('1960', '9%', 9, 'e'), ('2023', '52%', 52, 'r')],
             'texte': ('In 1960 <strong>84%</strong> of immigrants came from Europe or Canada. The 1965 law '
                       '<strong>reversed</strong> where newcomers come from.')},
            {'etiquette': 'Undocumented immigrants', 'grand': '14 million',
             'barres': [('2021', '10.5 M', 10.5, 'e'), ('2023', '14 M', 14, 'r')],
             'texte': ('A <strong>record</strong> in 2023: 4% of the population and more than one immigrant in four. Many work '
                       'in <strong>farming</strong>, construction and services.')},
            {'etiquette': 'ICE deportations, in one year', 'grand': '483,200',
             'barres': [('2024', '271,484', 271484, 'e'), ('2026', '483,200', 483200, 'r')],
             'texte': ('A <strong>record</strong> for the agency, announced by the government; independent researchers count '
                       'fewer. The stated goal remains <strong>one million</strong> a year.')},
        ],
        'dates_s': 'the most recent first: does the country open or close its door?',
        'sens': {'v': '▲ The door opens', 'r': '▼ The door closes'},
        'dates': [
            {'date': '7 Jan 2026', 'sens': 'r', 'titre': 'A woman killed by ICE in Minneapolis',
             'texte': ('The deaths of Renee Good, then Alex Pretti, shot by federal agents, spark <strong>protests</strong> '
                       'across the country and cost Secretary Kristi Noem her job.')},
            {'date': '29 Jan 2025', 'sens': 'r', 'titre': 'The Laken Riley Act',
             'texte': ('The first law of Donald Trump’s second term: undocumented immigrants <strong>charged</strong> with mere '
                       'theft must be <strong>detained</strong> until deportation, even without a conviction.')},
            {'date': '6 Nov 1986', 'sens': 'v', 'titre': 'The great amnesty',
             'texte': ('Ronald Reagan signs a law that legalizes about <strong>2.7 million</strong> undocumented immigrants and '
                       'penalizes employers who hire them. The last one on this <strong>scale</strong>.')},
            {'date': '26 May 1924', 'sens': 'r', 'titre': 'Quotas by origin',
             'texte': ('The Johnson-Reed Act caps each nationality by its share of the 1890 population: '
                       '<strong>Italians</strong> and Eastern European Jews are targeted, Asians <strong>barred</strong>.')},
            {'date': '28 Oct 1886', 'sens': 'v', 'titre': 'The Statue of Liberty',
             'texte': ('A gift from France, it is unveiled at the entrance to New York harbour and becomes America’s '
                       '<strong>first face</strong> for millions of <strong>newcomers</strong>.')},
        ],
        'article_resume': ('Budget documents revealed in April 2026 a plan for <strong>facial-recognition glasses</strong> for '
                           'ICE agents, raising fears of <strong>mass surveillance</strong> that goes beyond immigration.'),
        'sources': [
            {'date': 'Dec 2026',
             'texte': ('Net migration was <strong>negative</strong> in 2025 and is set to be even more so in 2026: up to '
                       '<strong>890,000</strong> more departures than arrivals.')},
            {'date': '13 Nov 2026',
             'texte': ('The government announces a record <strong>483,200 deportations</strong> and more than 491,000 '
                       '<strong>arrests</strong> in one year.')},
            {'date': '21 Aug 2025',
             'texte': ('The undocumented population hit a <strong>record</strong> 14 million in 2023, before the '
                       '<strong>decline</strong> that began in 2025.')},
        ],
    },
}
