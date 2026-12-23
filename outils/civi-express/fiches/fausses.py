"""Fiche express États-Unis n° 40 : les fausses informations (décembre 2026).

Faite à la demande du propriétaire (« fiche 40 »), le 11 décembre 2026, et mise en ligne directement comme les fiches 03 à 39.
Sixième fiche du thème « Économie, numérique, climat ».
Périmètre : le faux et la désinformation dans la vie américaine (presse jaune, protection du mensonge par le premier amendement et
diffamation, ingérence russe de 2016, rumeurs sur les vaccins, fin de la vérification des faits chez Meta et fermeture du bureau
contre la désinformation étrangère). Ne reprend pas la section 230, les algorithmes ni Trump banni de Twitter (fiche 39), le modèle
publicitaire (fiche 38), Brandenburg, Kimmel et Khalil (fiche 34), la guerre culturelle (fiche 33), la polarisation (fiche 15),
l'assaut du Capitole et la contestation de 2020 (fiche 12), les médias, Fox News et la confiance dans la presse (fiche 41),
l'intelligence artificielle (fiche 42), ni les 5 182 cas de rougeole (carte d'article de la fiche 27) ou le surgeon general
(fiche 30).

Faits vérifiés le 11 décembre 2026 (recherche web, pages lues) :
- Kellyanne Conway sur NBC (Meet the Press), 22 janvier 2017, transcription annotée de PolitiFact : « And they’re giving Sean
  Spicer, our press secretary, gave alternative facts to that. » Chuck Todd : « Look, alternative facts are not facts. They’re
  falsehoods. »
- Pew Research Center, 20 juillet 2023 : 55 % des adultes veulent que l'État restreigne le faux en ligne, contre 39 % en 2018 ;
  démocrates 70 %, républicains 39 %. Pew, 14 avril 2025 (enquête du 24 février au 2 mars 2025) : 51 % ; démocrates 58 %,
  républicains 43 % ; 60 % pour des restrictions par les entreprises du numérique.
- Facebook devant le Congrès, 31 octobre et 1er novembre 2017 : contenus de l'Internet Research Agency vus par environ 126 millions
  d'utilisateurs de Facebook (janvier 2015-août 2017, en comptant les partages) et environ 20 millions sur Instagram.
- Inculpation de 13 Russes et de 3 entités, dont l'Internet Research Agency, par le procureur spécial Mueller, 16 février 2018.
- United States v. Alvarez, 28 juin 2012, 6 voix contre 3 : le Stolen Valor Act, qui punissait le mensonge sur les décorations
  militaires, viole le premier amendement ; le mensonge n'est puni que s'il cause un tort reconnu (fraude, diffamation).
- Alex Jones : jury du Connecticut, 12 octobre 2022, 965 millions de dollars ; la juge Bellis ajoute 473 millions le
  10 novembre 2022, soit 1,44 milliard ; au Texas, 49,3 millions en août 2022 (4,1 + 45,2).
- Rudy Giuliani, 15 décembre 2023 : un jury de Washington le condamne à environ 148 millions de dollars pour avoir diffamé Ruby
  Freeman et Shaye Moss, employées électorales de Géorgie.
- USS Maine, 15 février 1898, La Havane : 266 morts ; le Journal de Hearst titre sur la « machine infernale » d'un ennemi ; la
  commission d'enquête ne prouve aucune implication espagnole ; guerre en avril 1898.
- Grand canular de la Lune : premier article du Sun de New York le 25 août 1835 (série de six), attribué à l'astronome John
  Herschel ; le journal revendique près de 20 000 exemplaires par jour.
- Pizzagate : le 4 décembre 2016, Edgar Maddison Welch entre avec un fusil AR-15 dans la pizzeria Comet Ping Pong de Washington et
  tire ; personne n'est blessé ; quatre ans de prison en juin 2017.
- Meta, 7 janvier 2025 : fin du programme de vérification par des tiers aux États-Unis, remplacé par des « notes de la
  communauté ». Décret du 20 janvier 2025 « Restoring Freedom of Speech and Ending Federal Censorship ».
- Département d'État : le Global Engagement Center ferme en décembre 2024 ; le bureau qui lui succède (R/FIMI) est fermé par
  Marco Rubio en avril 2025, au nom de la lutte contre la censure.
- Site des CDC modifié le 19 novembre 2025 : l'affirmation « les vaccins ne causent pas l'autisme » y est dite « non fondée sur des
  preuves » (AP, PBS, FactCheck.org).
- OPS, 17 novembre 2026 : les États-Unis perdent le statut d'élimination de la rougeole, acquis en 2000, une même souche
  circulant depuis plus de 12 mois (ABC News, Al Jazeera).
- FactCheck.org, 2 décembre 2026 : Trump affirme à tort que le GIEC a « démenti, retiré et supprimé » ses scénarios climatiques.
- The National News Desk (WLOS), 1er décembre 2026 : le gouvernement remet en ligne le site de l'USAID et publie 248 documents,
  plus de 2 000 pages, sur son travail contre la désinformation de 2021 à 2024.
De mémoire (non revérifié en ligne) : « presse jaune » de Hearst et Pulitzer, rivalité de tirage ; « Remember the Maine » ;
déclaration de guerre du 25 avril 1898 ; rumeurs sur les vaccins contre le Covid en 2021 ; rougeole déclarée éliminée en 2000.
Photos (Wikimedia Commons) : pancartes « Trump is fake news covfefe » et « Gimme some truth » à la Marche pour la vérité, San
Francisco, 3 juin 2017 (Pax Ahimsa Gethen, CC BY-SA 4.0) ; carte postale de l'épave du Maine à La Havane, vers 1901 (auteur
inconnu, domaine public) ; médailles d'honneur de l'Air Force, de l'armée de terre et de la Marine, 5 mai 2021
(Alexeinikolayevichromanov, CC BY-SA 4.0) ; 55, rue Savouchkina à Saint-Pétersbourg, 17 avril 2018 (Charles Maynes, Voice of
America, domaine public) ; portrait officiel de Robert F. Kennedy Jr., 2025 (département de la Santé, domaine public) ; Mark
Zuckerberg, 23 septembre 2025 (Jeff Sainlar / Meta, CC BY-SA 4.0).
"""
REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py fausses "
              "(module outils/civi-express/cours/fausses.py). Ne pas la regénérer avec fiche.py : cela effacerait le cours.")


FICHE = {
    'slug': 'les-fausses-informations',
    'surligne': 'rgba(250,90,60,.19)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Fausses informations',
             'titre_fr': 'Les fausses informations · Civilisation anglophone',
             'titre_en': 'Fake news · Civilisation anglophone',
             'description': ('Fiche express sur les fausses informations aux États-Unis : la presse jaune, le mensonge protégé par '
                             'le premier amendement, l’ingérence russe, les rumeurs sur les vaccins et la fin de la vérification '
                             'des faits. En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '55% 40%'},
    'idees': [
        {'img': 'maine', 'cadre': '50% 60%'},
        {'img': 'medaille', 'cadre': '50% 40%'},
        {'img': 'trolls', 'cadre': '45% 45%'},
        {'img': 'kennedy', 'cadre': '50% 30%'},
        {'img': 'zuckerberg', 'cadre': '50% 30%'},
    ],
    'images': {
        'heros': 'images/fausses-heros.webp',
        'maine': 'images/fausses-maine.webp',
        'medaille': 'images/fausses-medaille.webp',
        'trolls': 'images/fausses-trolls.webp',
        'kennedy': 'images/fausses-kennedy.webp',
        'zuckerberg': 'images/fausses-zuckerberg.webp',
        'article': '../../../../actualites/en/images/uk-national-centre-information-defence-2026.webp',
    },
    'mots': [
        ('fake news', 'les fausses informations'),
        ('misinformation', 'une erreur relayée de bonne foi'),
        ('disinformation', 'la désinformation, volontaire'),
        ('a hoax', 'un canular'),
        ('a conspiracy theory', 'une théorie du complot'),
        ('defamation', 'la diffamation'),
        ('fact-checking', 'la vérification des faits'),
        ('a troll farm', 'une usine à trolls'),
        ('post-truth', 'la post-vérité'),
        ('to debunk', 'démentir, démonter'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/uk-national-centre-information-defence-2026.html',
        'img': 'article',
        'alt': 'Un drapeau britannique flotte au vent devant la tour Elizabeth de Westminster, à contre-jour',
        'meta': 'Royaume-Uni · septembre 2026',
        'titre': 'Désinformation étrangère : le Royaume-Uni crée un centre national pour la détecter et la contrer',
    },
    'sources': [
        {'org': 'FactCheck.org', 'fond': '#e6f2ec', 'coul': '#1f6b4a',
         'liens': [('https://www.factcheck.org/2026/12/trump-incorrectly-claims-extreme-climate-science-was-debunked/',
                    'FactCheck.org: Trump wrongly claims climate science was debunked')]},
        {'org': 'The National News Desk', 'fond': '#e8eef8', 'coul': '#1f4e96',
         'liens': [('https://wlos.com/news/nation-world/trump-administration-reposts-usaid-site-uploads-2000-pages-on-disinformation-work-state-department',
                    'TNND: USAID files on disinformation work posted online')]},
        {'org': 'ABC News', 'fond': '#fbeee4', 'coul': '#a3520f',
         'liens': [('https://abcnews.com/Health/story?id=138203543',
                    'ABC News: the US loses its measles elimination status')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 40 · à lire en 5 minutes',
        'maj': '11 décembre 2026',
        'titre_h1': 'Les fausses<br>informations',
        'h1_taille': 68,
        'intro': ('Une <strong>fausse information</strong> peut être une erreur répétée de bonne foi ou un '
                  '<strong>mensonge</strong> fabriqué pour tromper. Aux États-Unis, le premier amendement protège presque '
                  'toute parole, même fausse : c’est au public, pas à l’État, de trier le vrai du faux. Mais quand les '
                  'Américains ne s’accordent plus sur les <strong>faits</strong> eux-mêmes, comment débattre, voter ou se '
                  'soigner ensemble ?'),
        'citation': ('« Sean Spicer, notre porte-parole, a présenté des faits '
                     '<span style="white-space:nowrap">alternatifs. »</span>'),
        'citation_src': ('Kellyanne Conway, conseillère de Donald Trump, sur NBC, 22 janvier 2017, à propos de la foule de '
                         'l’investiture (traduit)'),
        'heros_alt': ('Dans une manifestation de rue, un homme tient une pancarte « Trump is fake news covfefe » ; plus bas, '
                      'une autre pancarte dit « Gimme some truth »'),
        'heros_legende': ('San Francisco, 3 juin 2017 : à la « Marche pour la vérité », des pancartes « Trump is fake news » et '
                          '« Gimme some truth » (« Donnez-moi un peu de vérité »).'),
        'heros_credit': 'Photo : Pax Ahimsa Gethen, CC BY-SA 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1898', 'repere': '15 févr. · L’explosion du Maine',
             'titre': 'Le faux est aussi vieux que la presse américaine.',
             'texte': ('Quand le cuirassé <strong>Maine</strong> explose dans le port de La Havane, le journal de William '
                       'Randolph Hearst accuse l’Espagne sans la moindre preuve. Cette <strong>presse jaune</strong> vend du '
                       'sensationnel pour gagner des lecteurs, et la guerre éclate deux mois plus tard. Le faux rapporte de '
                       'l’<strong>argent</strong> bien avant Internet.'),
             'legende': ('La Havane, vers 1901 : l’épave du Maine dans le port, sur une carte postale souvenir ; en médaillon, '
                         'le navire avant l’explosion.'),
             'credit': 'Image : carte postale, auteur inconnu, domaine public, via Wikimedia Commons'},
            {'annee': '2012', 'repere': '28 juin · L’arrêt Alvarez',
             'titre': 'En Amérique, mentir n’est pas un délit.',
             'texte': ('La Cour suprême annule une loi qui punissait le fait de s’inventer une <strong>médaille '
                       'militaire</strong> : le premier amendement protège même le faux. Seul le mensonge qui cause un tort '
                       'précis est sanctionné, surtout la <strong>diffamation</strong>. C’est aux victimes d’aller en '
                       '<strong>justice</strong>, pas à l’État de dire le vrai.'),
             'legende': ('Mai 2021 : les médailles d’honneur de l’Air Force, de l’armée de terre et de la Marine, la plus haute '
                         'décoration militaire américaine, dans une collection privée.'),
             'credit': 'Photo : Alexeinikolayevichromanov, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2016', 'repere': 'L’ingérence russe',
             'titre': 'Le mensonge est devenu une arme des puissances étrangères.',
             'texte': ('Pendant la présidentielle, une <strong>usine à trolls</strong> de Saint-Pétersbourg se fait passer pour '
                       'des Américains sur les réseaux sociaux. Ses faux comptes attisent les sujets qui fâchent, race, '
                       'immigration, armes, pour <strong>diviser</strong> plus que pour convaincre. Le but : faire douter les '
                       'Américains de leur propre <strong>démocratie</strong>.'),
             'legende': ('Saint-Pétersbourg, 17 avril 2018 : le 55, rue Savouchkina, ancien siège de l’Internet Research '
                         'Agency, l’« usine à trolls » russe.'),
             'credit': 'Photo : Charles Maynes, Voice of America, domaine public, via Wikimedia Commons'},
            {'annee': '2021', 'repere': 'Les rumeurs sur les vaccins',
             'titre': 'Une fausse information peut tuer.',
             'texte': ('Pendant le Covid, les rumeurs sur les <strong>vaccins</strong> se répandent plus vite que les démentis. '
                       'Depuis 2025, le doute vient de l’État lui-même : le site des CDC affirme que le lien entre vaccins et '
                       '<strong>autisme</strong> n’est pas exclu, contre toutes les grandes études. La <strong>rougeole</strong>, '
                       'éliminée en 2000, circule de nouveau.'),
             'legende': ('2025 : portrait officiel de Robert F. Kennedy Jr., ministre de la Santé depuis février 2025, devant le '
                         'drapeau de son ministère.'),
             'credit': 'Photo : département de la Santé des États-Unis, domaine public, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '7 janv. · Meta renonce aux vérificateurs',
             'titre': 'Lutter contre le faux est devenu suspect de censure.',
             'texte': ('Meta renonce aux <strong>vérificateurs</strong> professionnels et les remplace par des notes rédigées par '
                       'les utilisateurs. L’administration Trump ferme le bureau du département d’État chargé de contrer la '
                       'désinformation étrangère. Pour la droite, combattre le faux, c’est <strong>censurer</strong> ; pour la '
                       'gauche, c’est protéger la <strong>démocratie</strong>.'),
             'legende': ('23 septembre 2025 : Mark Zuckerberg, cofondateur et patron de Meta, sur un portrait diffusé par '
                         'l’entreprise.'),
             'credit': 'Photo : Jeff Sainlar / Meta, CC BY-SA 4.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Américains favorables à ce que l’État restreigne le faux en ligne (en %)', 'grand': '51 %',
             'barres': [('2018', '39', 39, 'e'), ('2023', '55', 55, 'e'), ('2025', '51', 51, 'r')],
             'texte': ('Le soutien a <strong>bondi</strong> après le Covid, puis recule quand la lutte contre le faux est '
                       'accusée de <strong>censure</strong>.')},
            {'etiquette': 'Utilisateurs touchés par les contenus russes (en millions, 2015-2017)', 'grand': '126 M',
             'barres': [('Facebook', '126', 126, 'r'), ('Instagram', '20', 20, 'e')],
             'texte': ('Un chiffre <strong>maximal</strong>, partages compris : beaucoup ont vu passer ces messages sans les '
                       'lire, mais l’ampleur a <strong>sidéré</strong> le Congrès.')},
            {'etiquette': 'Ce qu’Alex Jones doit aux familles de Sandy Hook (en millions de dollars)', 'grand': '1,44 Md$',
             'barres': [('Connecticut', '1 440', 1440, 'r'), ('Texas', '49', 49, 'e')],
             'texte': ('Il disait que la tuerie de l’école était une <strong>mise en scène</strong> : la '
                       '<strong>diffamation</strong> se paie très cher.')},
            {'etiquette': 'Favorables à ce que l’État restreigne le faux en ligne, selon le parti (en %, 2025)',
             'grand': '58 %',
             'barres': [('Démocrates', '58', 58, 'r'), ('Républicains', '43', 43, 'e')],
             'texte': ('L’écart entre les partis se <strong>resserre</strong> : 70 contre 39 deux ans plus tôt, quand '
                       'les démocrates <strong>gouvernaient</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : quand le vrai résiste, et quand le faux progresse',
        'sens': {'v': '▲ Le vrai résiste', 'r': '▼ Le faux progresse'},
        'dates': [
            {'date': '17 nov. 2026', 'sens': 'r', 'titre': 'La rougeole n’est plus éliminée',
             'texte': ('La même souche circule depuis plus d’<strong>un an</strong> : le pays perd un statut obtenu en '
                       '2000.')},
            {'date': '15 déc. 2023', 'sens': 'v', 'titre': 'Giuliani condamné pour diffamation',
             'texte': ('L’ancien avocat de Trump doit <strong>148 millions</strong> de dollars à deux employées électorales '
                       'accusées de fraude.')},
            {'date': '16 févr. 2018', 'sens': 'v', 'titre': '13 Russes inculpés',
             'texte': ('Le procureur Mueller poursuit l’<strong>usine à trolls</strong> pour ingérence dans l’élection de '
                       '2016.')},
            {'date': '4 déc. 2016', 'sens': 'r', 'titre': 'Le « Pizzagate » finit en coups de feu',
             'texte': ('Un homme armé tire dans une pizzeria de Washington pour libérer des enfants <strong>imaginaires</strong>.')},
            {'date': '25 août 1835', 'sens': 'r', 'titre': 'Des hommes sur la Lune',
             'texte': ('Le <em>Sun</em> de New York invente des créatures ailées sur la Lune, et ses <strong>ventes</strong> '
                       's’envolent.')},
        ],
        'article_resume': ('Le 22 septembre 2026, à l’ONU, le Premier ministre britannique Andy Burnham annonce un centre chargé '
                           'de <strong>détecter</strong> et de contrer la désinformation des États hostiles, à commencer par la '
                           '<strong>Russie</strong>.'),
        'sources': [
            {'date': '2 déc. 2026',
             'texte': ('Trump affirme à tort que le GIEC a <strong>retiré</strong> ses scénarios sur le climat : '
                       'les scientifiques le <strong>démentent</strong>.')},
            {'date': '1er déc. 2026',
             'texte': ('Le gouvernement publie <strong>2\u00a0000 pages</strong> sur la lutte de l’USAID contre la désinformation, '
                       'qu’il accuse de <strong>censure</strong>.')},
            {'date': '17 nov. 2026',
             'texte': ('Les États-Unis perdent le statut d’<strong>élimination</strong> de la rougeole ; Kennedy promet de le '
                       '<strong>retrouver</strong>.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 40 · 5-minute read',
        'maj': '11 December 2026',
        'titre_h1': 'Fake news<br>in America',
        'h1_taille': 68,
        'intro': ('<strong>False information</strong> can be an honest mistake passed on in good faith or a '
                  '<strong>lie</strong> made up to deceive. In the United States, the First Amendment protects almost all '
                  'speech, even false speech: it is up to the public, not the state, to sort truth from falsehood. But when '
                  'Americans no longer agree on the <strong>facts</strong> themselves, how can they argue, vote or look after '
                  'their health together?'),
        'citation': ('“Sean Spicer, our press secretary, gave alternative facts to '
                     '<span style="white-space:nowrap">that.”</span>'),
        'citation_src': ('Kellyanne Conway, adviser to Donald Trump, on NBC’s Meet the Press, 22 January 2017, about the '
                         'inauguration crowd'),
        'heros_alt': ('At a street protest, a man holds a sign reading “Trump is fake news covfefe”; lower down, another sign '
                      'reads “Gimme some truth”'),
        'heros_legende': ('San Francisco, 3 June 2017: at the March for Truth, signs reading “Trump is fake news” and “Gimme '
                          'some truth”.'),
        'heros_credit': 'Photo: Pax Ahimsa Gethen, CC BY-SA 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1898', 'repere': '15 Feb · The Maine explodes',
             'titre': 'Fake news is as old as the American press.',
             'texte': ('When the battleship <strong>Maine</strong> blows up in Havana harbor, William Randolph Hearst’s paper '
                       'blames Spain without a shred of evidence. This <strong>yellow press</strong> sells sensation to win '
                       'readers, and war breaks out two months later. Falsehood made <strong>money</strong> long before the '
                       'internet.'),
             'legende': ('Havana, around 1901: the wreck of the Maine in the harbor, on a souvenir postcard; in the inset, the '
                         'ship before the explosion.'),
             'credit': 'Image: postcard, unknown author, public domain, via Wikimedia Commons'},
            {'annee': '2012', 'repere': '28 June · The Alvarez ruling',
             'titre': 'In America, lying is not a crime.',
             'texte': ('The Supreme Court strikes down a law that punished people who invented a <strong>military '
                       'medal</strong> for themselves: the First Amendment protects even falsehood. Only a lie that causes a '
                       'specific harm is punished, above all <strong>defamation</strong>. It is up to victims to go to '
                       '<strong>court</strong>, not up to the state to say what is true.'),
             'legende': ('May 2021: the Air Force, Army and Navy Medals of Honor, the highest American military decoration, in '
                         'a private collection.'),
             'credit': 'Photo: Alexeinikolayevichromanov, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2016', 'repere': 'Russian interference',
             'titre': 'Lies have become a weapon for foreign powers.',
             'texte': ('During the presidential campaign, a <strong>troll farm</strong> in Saint Petersburg poses as Americans '
                       'on social media. Its fake accounts stoke divisive issues, race, immigration, guns, to '
                       '<strong>divide</strong> more than to persuade. The goal: to make Americans doubt their own '
                       '<strong>democracy</strong>.'),
             'legende': ('Saint Petersburg, 17 April 2018: 55 Savushkina Street, former headquarters of the Internet Research '
                         'Agency, the Russian “troll factory”.'),
             'credit': 'Photo: Charles Maynes, Voice of America, public domain, via Wikimedia Commons'},
            {'annee': '2021', 'repere': 'Rumors about vaccines',
             'titre': 'False information can kill.',
             'texte': ('During Covid, rumors about <strong>vaccines</strong> spread faster than the corrections. Since 2025, '
                       'doubt has come from the state itself: the CDC website says a link between vaccines and '
                       '<strong>autism</strong> cannot be ruled out, against all the major studies. <strong>Measles</strong>, '
                       'eliminated in 2000, is spreading again.'),
             'legende': ('2025: official portrait of Robert F. Kennedy Jr., Health Secretary since February 2025, in front of '
                         'his department’s flag.'),
             'credit': 'Photo: US Department of Health and Human Services, public domain, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '7 Jan · Meta drops its fact-checkers',
             'titre': 'Fighting falsehood is now suspected of being censorship.',
             'texte': ('Meta drops professional <strong>fact-checkers</strong> and replaces them with notes written by users. '
                       'The Trump administration shuts down the State Department office that countered foreign '
                       'disinformation. For the right, fighting falsehood means <strong>censoring</strong>; for the left, it '
                       'means protecting <strong>democracy</strong>.'),
             'legende': ('23 September 2025: Mark Zuckerberg, co-founder and head of Meta, in a portrait released by the '
                         'company.'),
             'credit': 'Photo: Jeff Sainlar / Meta, CC BY-SA 4.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Americans who want the government to restrict false information online (%)', 'grand': '51%',
             'barres': [('2018', '39', 39, 'e'), ('2023', '55', 55, 'e'), ('2025', '51', 51, 'r')],
             'texte': ('Support <strong>jumped</strong> after Covid, then fell back once fighting falsehood was accused of '
                       'being <strong>censorship</strong>.')},
            {'etiquette': 'Users reached by Russian content (millions, 2015-2017)', 'grand': '126M',
             'barres': [('Facebook', '126', 126, 'r'), ('Instagram', '20', 20, 'e')],
             'texte': ('A <strong>maximum</strong> figure, shares included: many saw these posts go by without reading them, '
                       'but the scale <strong>stunned</strong> Congress.')},
            {'etiquette': 'What Alex Jones owes the Sandy Hook families (millions of dollars)', 'grand': '$1.44bn',
             'barres': [('Connecticut', '1,440', 1440, 'r'), ('Texas', '49', 49, 'e')],
             'texte': ('He claimed the school shooting was <strong>staged</strong>: <strong>defamation</strong> comes at a '
                       'very high price.')},
            {'etiquette': 'Want the government to restrict false information online, by party (%, 2025)', 'grand': '58%',
             'barres': [('Democrats', '58', 58, 'r'), ('Republicans', '43', 43, 'e')],
             'texte': ('The gap between the parties is <strong>narrowing</strong>: 70 against 39 two years earlier, when '
                       'Democrats were in <strong>power</strong>.')},
        ],
        'dates_s': 'most recent first: when truth holds out, and when falsehood gains ground',
        'sens': {'v': '▲ Truth holds out', 'r': '▼ Falsehood gains ground'},
        'dates': [
            {'date': '17 Nov 2026', 'sens': 'r', 'titre': 'Measles is no longer eliminated',
             'texte': ('The same strain has been spreading for more than <strong>a year</strong>: the country loses a status '
                       'it won in 2000.')},
            {'date': '15 Dec 2023', 'sens': 'v', 'titre': 'Giuliani found liable for defamation',
             'texte': ('Trump’s former lawyer owes <strong>$148 million</strong> to two election workers he accused of '
                       'fraud.')},
            {'date': '16 Feb 2018', 'sens': 'v', 'titre': '13 Russians indicted',
             'texte': ('Special counsel Mueller charges the <strong>troll farm</strong> with interfering in the 2016 '
                       'election.')},
            {'date': '4 Dec 2016', 'sens': 'r', 'titre': '“Pizzagate” ends in gunfire',
             'texte': ('An armed man fires inside a Washington pizzeria to free <strong>imaginary</strong> children.')},
            {'date': '25 Aug 1835', 'sens': 'r', 'titre': 'Men on the Moon',
             'texte': ('The New York <em>Sun</em> invents winged creatures on the Moon, and its <strong>sales</strong> '
                       'soar.')},
        ],
        'article_resume': ('On 22 September 2026, at the UN, British Prime Minister Andy Burnham announces a centre to '
                           '<strong>detect</strong> and counter disinformation from hostile states, starting with '
                           '<strong>Russia</strong>.'),
        'sources': [
            {'date': '2 Dec 2026',
             'texte': ('Trump wrongly claims the IPCC <strong>withdrew</strong> its climate scenarios: scientists '
                       '<strong>deny</strong> it.')},
            {'date': '1 Dec 2026',
             'texte': ('The government posts <strong>2,000 pages</strong> on USAID’s work against disinformation, which it '
                       'calls <strong>censorship</strong>.')},
            {'date': '17 Nov 2026',
             'texte': ('The United States loses its measles <strong>elimination</strong> status; Kennedy vows to '
                       '<strong>regain</strong> it.')},
        ],
    },
}
