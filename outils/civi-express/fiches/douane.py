"""Fiche express États-Unis n° 36 : les droits de douane (décembre 2026).

Faite à la demande du propriétaire (« fiche 36 »), le 11 décembre 2026, et mise en ligne directement comme les fiches 03 à 35.
Deuxième fiche du thème « Économie, numérique, climat ».
Périmètre : le droit de douane dans l'histoire et la politique américaines (recette de l'État et protection de l'industrie, Smoot-Hawley,
libre-échange d'après 1945, choc chinois, arme politique de Trump et qui la paie). Ne reprend pas le pouvoir juridique du président
et la loi IEEPA ni l'arrêt du 20 février 2026 (fiches 07 et 09), la délégation du Congrès (fiche 10), le lobbying (fiche 13),
l'ALENA et l'ACEUM (fiche 20), les droits liés au fentanyl (fiche 28).

Faits vérifiés le 11 décembre 2026 (recherche web, pages lues) :
- Donald Trump, Economic Club de Chicago, 15 octobre 2024 (AP, reprise par PBS NewsHour) : « To me, the most beautiful word in
  the dictionary is tariff. It's my favorite word. »
- Tariff Act signé par Washington le 4 juillet 1789 ; de 1789 à 1862, presque toutes les recettes fédérales viennent des
  douanes (Commission du commerce international des États-Unis, histoire du centenaire, citée par la recherche).
- Rapport de Hamilton sur les manufactures remis au Congrès le 5 décembre 1791 (Britannica, Founders Online) : protection des
  industries naissantes.
- Loi Smoot-Hawley signée par Hoover le 17 juin 1930 malgré une lettre de plus de 1 000 économistes ; exportations américaines
  d'environ 7 milliards de dollars en 1929 à 2,4 milliards trois ans plus tard ; commerce mondial en recul « jusqu'aux deux
  tiers » de 1929 à 1934 ; « n'a pas causé la Grande Dépression mais l'a aggravée » (Council on Foreign Relations).
- GATT signé à Genève le 30 octobre 1947 par 23 pays, au palais des Nations (recherche web).
- Choc chinois : de 1999 à 2011, les importations chinoises ont coûté environ 2,4 millions d'emplois, dont 985 000 dans
  l'industrie, qui en a perdu 5,8 millions en tout (MIT News, 9 mars 2016, travaux d'Acemoglu, Autor, Dorn, Hanson et Price).
- 2 avril 2025 : décret 14257, droit de base de 10 % sur presque toutes les importations à partir du 5 avril (recherche web).
- Brésil : décret du 30 juillet 2025, 40 % de plus (50 % en tout), le procès de Bolsonaro cité ; Inde : 25 % de plus pour le
  pétrole russe, en vigueur le 27 août 2025 (50 % en tout) (fiche de la Maison-Blanche, presse).
- Trésor (Monthly Treasury Statement, API fiscaldata) : droits de douane nets 77,0 Md$ (année budgétaire 2024), 194,9 Md$ (2025),
  173,2 Md$ (2026, après 144,6 Md$ de remboursements) ; recettes fédérales totales 2026 environ 5 403 Md$, soit 3,2 %.
- New York Fed, Liberty Street Economics, 6 octobre 2026 : répercussion d'environ 90 % des droits de 2025-2026 sur les prix
  d'importation ; chaque point de droit en plus fait monter les prix des biens de consommation d'environ 0,25 % en un an.
- Al Jazeera, 10 décembre 2026 : Trump annonce prolonger la trêve commerciale avec la Chine qui expirait le 10 janvier.
- Morgan Lewis, 2 décembre 2026 : l'USTR propose de nouveaux droits sur le sucre brésilien et 10 % sur les avions finis.
De mémoire (non revérifié en ligne) : le Nord industriel pour la protection, le Sud exportateur de coton contre ; Chine dans l'OMC
le 11 décembre 2001 ; régions touchées par le choc chinois tournées vers les candidats protectionnistes (travaux d'Autor et
coauteurs) ; « tarif des abominations » signé le 19 mai 1828, nullification par la Caroline du Sud en 1832 ; Reciprocal Trade
Agreements Act du 12 juin 1934 ; OMC créée le 1er janvier 1995 ; droits sur l'acier de Bush (5 mars 2002, jusqu'à 30 %, levés en
décembre 2003 après une condamnation de l'OMC) ; premiers droits de 25 % sur 34 milliards de dollars de produits chinois le
6 juillet 2018, riposte chinoise sur le soja ; le port de Long Beach parmi les plus grands des États-Unis.
Photos (Wikimedia Commons) : grues du terminal Hanjin au port de Long Beach, 5 juin 2009 (Chris Valle, CC BY-SA 3.0) ; Alexander
Hamilton par John Trumbull, vers 1806 (domaine public) ; Willis Hawley et Reed Smoot, 11 avril 1929 (National Photo Company,
Bibliothèque du Congrès, domaine public) ; allée des drapeaux du palais des Nations, Genève, 18 août 2023 (Juan Sanchez Gil,
CC BY-SA 4.0) ; usine Stanley abandonnée à West End (Caroline du Nord), 7 juillet 2019 (Indy beetle, CC0) ; Trump et le tableau
des droits « réciproques », 2 avril 2025 (Daniel Torok, Maison-Blanche, domaine public).
"""
REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py douane "
              "(module outils/civi-express/cours/douane.py). Ne pas la regénérer avec fiche.py : cela effacerait le cours.")


FICHE = {
    'slug': 'les-droits-de-douane',
    'surligne': 'rgba(130,60,40,.18)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Droits de douane',
             'titre_fr': 'Les droits de douane · Civilisation anglophone',
             'titre_en': 'Tariffs · Civilisation anglophone',
             'description': ('Fiche express sur les droits de douane aux États-Unis : une recette qui a bâti l’État, la loi '
                             'Smoot-Hawley, le libre-échange d’après 1945, le choc chinois et l’arme commerciale de Trump. En '
                             'anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 50%'},
    'idees': [
        {'img': 'hamilton', 'cadre': '50% 30%'},
        {'img': 'smoot', 'cadre': '50% 30%'},
        {'img': 'geneve', 'cadre': '50% 50%'},
        {'img': 'usine', 'cadre': '35% 55%'},
        {'img': 'trump', 'cadre': '55% 40%'},
    ],
    'images': {
        'heros': 'images/douane-heros.webp',
        'hamilton': 'images/douane-hamilton.webp',
        'smoot': 'images/douane-smoot.webp',
        'geneve': 'images/douane-geneve.webp',
        'usine': 'images/douane-usine.webp',
        'trump': 'images/douane-trump.webp',
        'article': '../../../../actualites/en/images/us-trump-droits-douane-inde-25-2026.webp',
    },
    'mots': [
        ('a tariff', 'un droit de douane'),
        ('protectionism', 'le protectionnisme'),
        ('a trade war', 'une guerre commerciale'),
        ('a trade barrier', 'une barrière commerciale'),
        ('a trade deficit', 'un déficit commercial'),
        ('offshoring', 'les délocalisations'),
        ('an infant industry', 'une industrie naissante'),
        ('the Rust Belt', 'la « ceinture de la rouille », le vieux cœur industriel'),
        ('to pass costs on to consumers', 'répercuter les coûts sur les consommateurs'),
        ('a trade deal', 'un accord commercial'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/us-trump-droits-douane-inde-25-2026.html',
        'img': 'article',
        'alt': ('Un homme en costume sombre, les deux mains levées, derrière le pupitre présidentiel devant la façade de la '
                'Maison-Blanche'),
        'meta': 'États-Unis · novembre 2026',
        'titre': 'États-Unis : Washington propose jusqu’à 25 % de droits de douane sur les produits indiens',
    },
    'sources': [
        {'org': 'Al Jazeera', 'fond': '#fbeee4', 'coul': '#a3520f',
         'liens': [('https://aljazeera.com/news/2026/12/10/trump-says-us-will-extend-trade-truce-with-china',
                    'Al Jazeera: US will extend trade truce with China')]},
        {'org': 'Morgan Lewis', 'fond': '#e8eef8', 'coul': '#1f4e96',
         'liens': [('https://www.morganlewis.com/pubs/2026/12/us-trade-update-section-301-tariffs-brazil-measures-extended-comment-period-for-import-disclosures',
                    'Morgan Lewis: Section 301 tariffs and Brazil')]},
        {'org': 'New York Fed', 'fond': '#e6f3ec', 'coul': '#1f6b4a',
         'liens': [('https://libertystreeteconomics.newyorkfed.org/2026/10/how-fast-do-tariffs-pass-through-into-consumer-prices/',
                    'New York Fed: how fast do tariffs reach prices?')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 36 · à lire en 5 minutes',
        'maj': '11 décembre 2026',
        'titre_h1': 'Les droits<br>de douane',
        'h1_taille': 68,
        'intro': ('Un <strong>droit de douane</strong> est une taxe payée à la frontière sur un produit importé. Aux '
                  'États-Unis, il a longtemps fait vivre l’État fédéral, puis le pays est devenu, après 1945, le grand '
                  'défenseur du <strong>libre-échange</strong>. Le sujet divise à nouveau : faut-il protéger les usines et '
                  'l’emploi, ou garder des prix bas et des <strong>partenaires</strong> fidèles ?'),
        'citation': ('« Pour moi, le plus beau mot du dictionnaire, c’est droit de '
                     '<span style="white-space:nowrap">douane. »</span>'),
        'citation_src': ('Donald Trump, candidat à la présidence, Economic Club de Chicago, 15 octobre 2024 '
                         '(traduit)'),
        'heros_alt': ('De grandes grues rouges de chargement au-dessus de piles de conteneurs, dans un port, sous un ciel '
                      'bleu'),
        'heros_legende': ('Long Beach (Californie), 5 juin 2009 : grues et conteneurs au terminal de la compagnie Hanjin, '
                          'dans l’un des plus grands ports des États-Unis.'),
        'heros_credit': 'Photo : Chris Valle, CC BY-SA 3.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1791', 'repere': '5 décembre · Le rapport de Hamilton',
             'titre': 'Le droit de douane a bâti l’État fédéral et l’industrie américaine.',
             'texte': ('La première grande loi du Congrès crée des droits de douane : jusqu’à la guerre de Sécession, ils '
                       'fournissent <strong>presque toutes les recettes</strong> fédérales. Alexander Hamilton veut aussi '
                       'protéger les <strong>industries naissantes</strong> face à la Grande-Bretagne. Le Nord industriel '
                       'défend cette protection ; le <strong>Sud</strong>, qui exporte son coton, la combat.'),
             'legende': 'Vers 1806 : Alexander Hamilton, premier secrétaire au Trésor, peint par John Trumbull.',
             'credit': 'Image : John Trumbull, domaine public, via Wikimedia Commons'},
            {'annee': '1930', 'repere': '17 juin · La loi Smoot-Hawley',
             'titre': 'Le protectionnisme peut transformer une crise en catastrophe.',
             'texte': ('Malgré une lettre signée par plus de <strong>mille économistes</strong>, Hoover signe une loi qui '
                       'relève fortement les droits de douane. Les partenaires répondent par des <strong>représailles</strong> '
                       'et le commerce s’effondre. La loi n’a pas causé la Grande Dépression, mais elle l’a '
                       '<strong>aggravée</strong> : elle reste le contre-exemple favori des libre-échangistes.'),
             'legende': ('Washington, 11 avril 1929 : le représentant Willis Hawley (à gauche) et le sénateur Reed Smoot, '
                         'les auteurs de la loi.'),
             'credit': 'Photo : National Photo Company, Bibliothèque du Congrès, domaine public, via Wikimedia Commons'},
            {'annee': '1947', 'repere': '30 octobre · Le GATT',
             'titre': 'Après 1945, les États-Unis font du libre-échange la règle du monde.',
             'texte': ('À Genève, les États-Unis et 22 autres pays signent le <strong>GATT</strong>, un accord pour baisser '
                       'les droits de douane pas à pas. Pour Washington, le commerce ouvert apporte la <strong>paix</strong> '
                       'et des débouchés à son industrie, alors la première du monde. De négociation en négociation, les '
                       'droits sur les produits industriels <strong>fondent</strong>.'),
             'legende': ('Genève, 18 août 2023 : l’allée des drapeaux du palais des Nations, où le GATT est signé en '
                         '1947.'),
             'credit': 'Photo : Juan Sanchez Gil, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2001', 'repere': '11 décembre · La Chine entre à l’OMC',
             'titre': 'Le libre-échange a fait des perdants, et les perdants ont changé la politique.',
             'texte': ('Le marché américain s’ouvre grand aux produits chinois bon marché. Les <strong>consommateurs</strong> '
                       'y gagnent, mais des villes du Sud et du Midwest perdent leurs usines de meubles, de textile ou de '
                       'jouets : c’est le « <strong>choc chinois</strong> ». Ces régions se tournent vers les candidats qui '
                       'promettent de les <strong>protéger</strong>.'),
             'legende': ('West End (Caroline du Nord), 7 juillet 2019 : au fond, l’usine de meubles Stanley, '
                         'abandonnée.'),
             'credit': 'Photo : Indy beetle, CC0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '2 avril · Le « jour de la libération »',
             'titre': 'Le droit de douane est redevenu une arme politique, payée surtout par les Américains.',
             'texte': ('Trump impose un droit d’au moins <strong>10 %</strong> sur presque toutes les importations, puis '
                       's’en sert pour faire plier d’autres pays : le Brésil pour le procès de Bolsonaro, l’Inde pour ses '
                       'achats de pétrole russe. Mais ce sont les <strong>importateurs américains</strong> qui paient la '
                       'taxe, et ils en reportent une partie sur les <strong>prix</strong>.'),
             'legende': ('Washington, 2 avril 2025 : dans la roseraie de la Maison-Blanche, Donald Trump présente le tableau '
                         'de ses droits de douane « réciproques ».'),
             'credit': 'Photo : Daniel Torok, Maison-Blanche, domaine public, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Recettes des droits de douane de l’État fédéral (milliards de dollars, par année budgétaire)', 'grand': '195 Md$',
             'barres': [('2024', '77', 77, 'e'), ('2025', '195', 195, 'r'), ('2026', '173', 173, 'e')],
             'texte': ('En 2026, l’État a dû <strong>rembourser 145 Md$</strong> de droits annulés ; la douane ne fait que '
                       '<strong>3 %</strong> de ses recettes.')},
            {'etiquette': 'Exportations des États-Unis avant et après la loi Smoot-Hawley (milliards de dollars)', 'grand': '2,4 Md$',
             'barres': [('1929', '≈ 7', 7, 'e'), ('1932', '2,4', 2.4, 'r')],
             'texte': ('Crise et <strong>représailles</strong> mêlées : le commerce mondial recule jusqu’aux '
                       '<strong>deux tiers</strong> de 1929 à 1934.')},
            {'etiquette': 'Emplois perdus aux États-Unis à cause des importations chinoises (1999-2011)',
             'grand': '2,4 millions',
             'barres': [('Toute l’économie', '2,4 M', 2.4, 'r'), ('Dont l’industrie', '≈ 1 M', 0.985, 'e')],
             'texte': ('L’industrie a perdu <strong>5,8 millions</strong> d’emplois sur la période : la Chine n’explique '
                       'qu’une <strong>partie</strong> de la chute.')},
            {'etiquette': 'Part des droits de douane de 2025-2026 répercutée sur les prix d’importation', 'grand': '≈ 90 %',
             'barres': [('Payée côté américain', '≈ 90 %', 90, 'r'), ('Absorbée par l’exportateur', '≈ 10 %', 10, 'e')],
             'texte': ('Les exportateurs étrangers baissent à peine leurs prix : la taxe retombe sur les '
                       '<strong>entreprises</strong> et les <strong>clients</strong> américains.')},
        ],
        'dates_s': 'la plus récente en premier : le pays se protège-t-il ou s’ouvre-t-il ?',
        'sens': {'v': '▲ Le pays se protège', 'r': '▼ Le pays s’ouvre'},
        'dates': [
            {'date': '6 juil. 2018', 'sens': 'v', 'titre': 'La guerre commerciale avec la Chine',
             'texte': ('Washington taxe à 25 % des produits chinois ; Pékin riposte aussitôt sur le <strong>soja</strong> '
                       'américain.')},
            {'date': '5 mars 2002', 'sens': 'v', 'titre': 'Bush taxe l’acier',
             'texte': ('Des droits jusqu’à 30 % pour sauver les <strong>aciéries</strong> ; condamnés par l’OMC, ils sont '
                       'levés l’année suivante.')},
            {'date': '1er janv. 1995', 'sens': 'r', 'titre': 'La naissance de l’OMC',
             'texte': ('Le GATT devient une organisation, avec un <strong>tribunal</strong> qui tranche les conflits '
                       'commerciaux.')},
            {'date': '12 juin 1934', 'sens': 'r', 'titre': 'Les accords commerciaux réciproques',
             'texte': ('Le Congrès laisse le président <strong>négocier</strong> des baisses de droits avec chaque '
                       'pays.')},
            {'date': '19 mai 1828', 'sens': 'v', 'titre': 'Le « tarif des abominations »',
             'texte': ('Des droits très élevés indignent le <strong>Sud</strong> ; la Caroline du Sud refuse de les '
                       'appliquer en 1832.')},
        ],
        'article_resume': ('Le 25 novembre 2026, Washington propose jusqu’à <strong>25 %</strong> de droits sur les produits '
                           'indiens, 17 % si New Delhi signe un <strong>accord commercial</strong>.'),
        'sources': [
            {'date': '10 déc. 2026',
             'texte': ('Trump promet de prolonger la <strong>trêve commerciale</strong> avec la Chine, qui devait expirer '
                       'le 10 janvier.')},
            {'date': '2 déc. 2026',
             'texte': ('Washington propose de nouveaux droits sur le <strong>sucre</strong> et les avions venus du '
                       'Brésil.')},
            {'date': '6 oct. 2026',
             'texte': ('Chaque point de droit de douane en plus fait monter les prix des biens de consommation d’environ '
                       '<strong>0,25 %</strong> en un an.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 36 · 5-minute read',
        'maj': '11 December 2026',
        'titre_h1': 'America<br>and tariffs',
        'h1_taille': 68,
        'intro': ('A <strong>tariff</strong> is a tax paid at the border on an imported product. In the United States, '
                  'tariffs long kept the federal government afloat; then, after 1945, the country became the great '
                  'champion of <strong>free trade</strong>. The issue divides again: should America protect its factories '
                  'and jobs, or keep prices low and its <strong>partners</strong> loyal?'),
        'citation': ('“To me, the most beautiful word in the dictionary is '
                     '<span style="white-space:nowrap">tariff.”</span>'),
        'citation_src': 'Donald Trump, presidential candidate, Economic Club of Chicago, 15 October 2024',
        'heros_alt': 'Tall red loading cranes above stacks of shipping containers in a port, under a blue sky',
        'heros_legende': ('Long Beach, California, 5 June 2009: cranes and containers at the Hanjin terminal, in one of '
                          'the largest ports in the United States.'),
        'heros_credit': 'Photo: Chris Valle, CC BY-SA 3.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1791', 'repere': '5 December · Hamilton’s report',
             'titre': 'Tariffs built the federal government and American industry.',
             'texte': ('The first major law passed by Congress created tariffs: until the Civil War, they provided '
                       '<strong>almost all federal revenue</strong>. Alexander Hamilton also wanted to shield '
                       '<strong>infant industries</strong> from British competition. The industrial North backed this '
                       'protection; the <strong>South</strong>, which exported its cotton, fought it.'),
             'legende': 'Around 1806: Alexander Hamilton, the first Secretary of the Treasury, painted by John Trumbull.',
             'credit': 'Image: John Trumbull, public domain, via Wikimedia Commons'},
            {'annee': '1930', 'repere': '17 June · The Smoot-Hawley Act',
             'titre': 'Protectionism can turn a crisis into a disaster.',
             'texte': ('Despite a letter signed by more than <strong>a thousand economists</strong>, Hoover signed a law '
                       'that sharply raised tariffs. Trading partners hit back with <strong>retaliation</strong> and trade '
                       'collapsed. The law did not cause the Great Depression, but it made it <strong>worse</strong>: it '
                       'remains free traders’ favourite cautionary tale.'),
             'legende': ('Washington, 11 April 1929: Representative Willis Hawley (left) and Senator Reed Smoot, the authors '
                         'of the law.'),
             'credit': 'Photo: National Photo Company, Library of Congress, public domain, via Wikimedia Commons'},
            {'annee': '1947', 'repere': '30 October · The GATT',
             'titre': 'After 1945, the United States made free trade the rule of the world.',
             'texte': ('In Geneva, the United States and 22 other countries signed the <strong>GATT</strong>, an agreement '
                       'to cut tariffs step by step. For Washington, open trade brought <strong>peace</strong> and markets '
                       'for its industry, then the world’s largest. Round after round of talks, tariffs on manufactured '
                       'goods <strong>melted away</strong>.'),
             'legende': ('Geneva, 18 August 2023: the avenue of flags at the Palais des Nations, where the GATT was signed in '
                         '1947.'),
             'credit': 'Photo: Juan Sanchez Gil, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2001', 'repere': '11 December · China joins the WTO',
             'titre': 'Free trade created losers, and the losers changed politics.',
             'texte': ('The American market opened wide to cheap Chinese goods. <strong>Consumers</strong> gained, but towns '
                       'in the South and the Midwest lost their furniture, textile and toy factories: the “<strong>China '
                       'shock</strong>”. These regions turned to candidates who promised to <strong>protect</strong> '
                       'them.'),
             'legende': ('West End, North Carolina, 7 July 2019: in the background, the abandoned Stanley furniture '
                         'plant.'),
             'credit': 'Photo: Indy beetle, CC0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '2 April · “Liberation Day”',
             'titre': 'Tariffs have become a political weapon again, paid for mostly by Americans.',
             'texte': ('Trump imposed a tariff of at least <strong>10%</strong> on almost all imports, then used tariffs to '
                       'bend other countries: Brazil over Bolsonaro’s trial, India over its purchases of Russian oil. Yet '
                       'it is <strong>American importers</strong> who pay the tax, and they pass part of it on to '
                       '<strong>prices</strong>.'),
             'legende': ('Washington, 2 April 2025: in the White House Rose Garden, Donald Trump presents the chart of his '
                         '“reciprocal” tariffs.'),
             'credit': 'Photo: Daniel Torok, The White House, public domain, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Federal revenue from customs duties (billions of dollars, by fiscal year)', 'grand': '$195bn',
             'barres': [('2024', '77', 77, 'e'), ('2025', '195', 195, 'r'), ('2026', '173', 173, 'e')],
             'texte': ('In 2026, the government had to <strong>refund $145bn</strong> of struck-down tariffs; customs make up '
                       'only <strong>3%</strong> of its revenue.')},
            {'etiquette': 'U.S. exports before and after the Smoot-Hawley Act (billions of dollars)', 'grand': '$2.4bn',
             'barres': [('1929', '≈ 7', 7, 'e'), ('1932', '2.4', 2.4, 'r')],
             'texte': ('Crisis and <strong>retaliation</strong> combined: world trade fell by as much as '
                       '<strong>two-thirds</strong> from 1929 to 1934.')},
            {'etiquette': 'U.S. jobs lost because of Chinese imports (1999-2011)', 'grand': '2.4 million',
             'barres': [('Whole economy', '2.4m', 2.4, 'r'), ('Of which manufacturing', '≈ 1m', 0.985, 'e')],
             'texte': ('Manufacturing lost <strong>5.8 million</strong> jobs over the period: China explains only '
                       '<strong>part</strong> of the fall.')},
            {'etiquette': 'Share of the 2025-2026 tariffs passed on to import prices', 'grand': '≈ 90%',
             'barres': [('Paid on the U.S. side', '≈ 90%', 90, 'r'), ('Absorbed by the exporter', '≈ 10%', 10, 'e')],
             'texte': ('Foreign exporters barely cut their prices: the tax falls on American <strong>businesses</strong> and '
                       '<strong>customers</strong>.')},
        ],
        'dates_s': 'most recent first: is the country protecting itself or opening up?',
        'sens': {'v': '▲ The country protects itself', 'r': '▼ The country opens up'},
        'dates': [
            {'date': '6 July 2018', 'sens': 'v', 'titre': 'The trade war with China',
             'texte': ('Washington put 25% tariffs on Chinese goods; Beijing hit back at once on American '
                       '<strong>soybeans</strong>.')},
            {'date': '5 Mar 2002', 'sens': 'v', 'titre': 'Bush taxes steel',
             'texte': ('Tariffs of up to 30% to save <strong>steelworks</strong>; condemned by the WTO, they were lifted the '
                       'following year.')},
            {'date': '1 Jan 1995', 'sens': 'r', 'titre': 'The WTO is born',
             'texte': ('The GATT became an organisation, with a <strong>court</strong> that settles trade disputes.')},
            {'date': '12 June 1934', 'sens': 'r', 'titre': 'The reciprocal trade agreements',
             'texte': ('Congress let the president <strong>negotiate</strong> tariff cuts with each country.')},
            {'date': '19 May 1828', 'sens': 'v', 'titre': 'The “Tariff of Abominations”',
             'texte': ('Very high duties outraged the <strong>South</strong>; South Carolina refused to enforce them in '
                       '1832.')},
        ],
        'article_resume': ('On 25 November 2026, Washington proposed tariffs of up to <strong>25%</strong> on Indian goods, '
                           '17% if New Delhi signs a <strong>trade deal</strong>.'),
        'sources': [
            {'date': '10 Dec 2026',
             'texte': ('Trump pledged to extend the <strong>trade truce</strong> with China, which was due to expire on '
                       '10 January.')},
            {'date': '2 Dec 2026',
             'texte': ('Washington proposed new tariffs on <strong>sugar</strong> and aircraft from Brazil.')},
            {'date': '6 Oct 2026',
             'texte': ('Each extra point of tariffs raises consumer goods prices by about <strong>0.25%</strong> within a '
                       'year.')},
        ],
    },
}
