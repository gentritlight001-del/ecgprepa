"""Fiche express États-Unis n° 41 : les médias et la polarisation (décembre 2026).

Faite à la demande du propriétaire (« 41 »), le 11 décembre 2026, et mise en ligne directement comme les fiches 03 à 40.
Septième fiche du thème « Économie, numérique, climat ».
Périmètre : la fin d'une information commune et l'essor de médias qui parlent chacun à son camp (les grandes chaînes et Cronkite,
fin de la doctrine d'équité et talk radio, Fox News, l'affaire Dominion, la fin des fonds publics pour NPR et PBS, la confiance dans
la presse, la presse locale). Ne reprend pas la liberté de la presse, le classement de RSF, les agressions de journalistes, Kimmel,
le Pentagone ni l'interdiction de CNN à la Maison-Blanche (fiche 34), la polarisation des partis (fiche 15), la guerre culturelle
(fiche 33), les réseaux sociaux (fiche 39), les fausses informations, Giuliani et Alex Jones (fiche 40), l'IA (fiche 42).

Faits vérifiés le 11 décembre 2026 (recherche web, pages lues) :
- Jefferson à Edward Carrington, Paris, 16 janvier 1787 (transcription de l'université de Groningue) : « were it left to me to
  decide whether we should have a government without newspapers, or newspapers without a government, I should not hesitate a
  moment to prefer the latter. »
- Gallup (tableau 1972-2025, 2 octobre 2025) : confiance dans les médias 68 % en 1972, 69 % en 1974, 72 % en 1976, 28 % en 2025
  (record bas ; républicains 8 %, démocrates 51 %). Gallup, enquête du 1er au 17 septembre 2026 (TheDesk, 1er octobre 2026) :
  33 % ; démocrates 50 %, indépendants 31 %, républicains 22 %.
- Pew Research Center, 2 novembre 2026 (enquête du 14 au 20 septembre 2026) : confiance dans l'information des médias nationaux,
  républicains 50 % (44 % en 2025), démocrates 73 % (69 %) ; médias locaux 69 % et 81 %.
- Audiences 2025 en soirée (Adweek, Nielsen) : Fox News 2,652 millions, MS NOW (ex-MSNBC) 915 000, CNN 573 000.
- Medill, State of Local News 2025 (20 octobre 2025) : près de 3 500 journaux disparus depuis 2005, 213 comtés sans média local
  (« déserts d'information »), contre environ 150 il y a vingt ans ; 136 fermetures dans l'année.
- Doctrine d'équité : veto de Reagan à la loi qui voulait l'inscrire dans la loi (19 juin 1987) ; la FCC l'abandonne en août 1987 ;
  Rush Limbaugh lance son émission nationale depuis WABC en 1988.
- CNN lancée le 1er juin 1980 ; MSNBC le 15 juillet 1996 ; Fox News le 7 octobre 1996 (Roger Ailes, Rupert Murdoch).
- Cronkite, émission spéciale du 27 février 1968 : la guerre du Vietnam « enlisée » (« mired in stalemate ») ; « l'homme le plus
  digne de confiance d'Amérique » selon un sondage de 1972.
- Fox News et Dominion, 18 avril 2023 : accord à 787,5 millions de dollars au moment du procès (Delaware) ; les échanges internes
  montrent que Murdoch, la direction et les présentateurs doutaient des accusations de fraude (NPR, Al Jazeera).
- Congrès, juillet 2025 : suppression de 1,1 milliard de dollars de crédits de la Corporation for Public Broadcasting (vote de la
  Chambre 216 contre 213) ; le conseil de la CPB vote sa dissolution le 5 janvier 2026.
- Paramount accepte de payer 16 millions de dollars pour clore la plainte de Trump contre « 60 Minutes », annoncé le 1er juillet
  2025 (NPR, CBS, Axios).
- Washington Post : licenciement d'environ un tiers des salariés annoncé le 4 février 2026 (CBS News).
- Skydance (Paramount) achève le rachat de Warner Bros. Discovery le 6 octobre 2026 : CNN et CBS chez le même propriétaire
  (Boston Globe, Axios).
- Press Forward, 7 septembre 2023 : 22 fondations promettent plus de 500 millions de dollars en cinq ans pour la presse locale
  (NPR, MacArthur).
De mémoire (non revérifié en ligne) : doctrine d'équité adoptée en 1949 ; trois grandes chaînes (CBS, NBC, ABC) ; Fox en tête des
chaînes d'information depuis le début des années 2000 ; Fox craignait de perdre son public au profit de chaînes plus radicales
(révélé par les pièces du procès) ; démission de Nixon le 9 août 1974 après les révélations du Washington Post ; les républicains
accusent NPR et PBS de pencher à gauche.
Photos (Wikimedia Commons) : kiosque à journaux de la gare de Grand Central, New York, 11 mai 2011 (André-Pierre du Plessis,
CC BY 2.0) ; Walter Cronkite, photo de promotion de CBS pour la soirée électorale, 11 octobre 1974 (CBS, domaine public) ; Rush
Limbaugh à la tribune du Congrès, 4 février 2020 (D. Myles Cullen, Maison-Blanche, domaine public) ; siège de Fox News, 6e Avenue,
décembre 2009 (Jim Henderson, CC0) ; palais de justice Leonard L. Williams de Wilmington, 28 juin 2025 (Farragutful, CC BY-SA 4.0) ;
micro de NPR au siège de Washington, 27 février 2018 (Ted Eytan, CC BY-SA 2.0).
"""
REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py medias "
              "(module outils/civi-express/cours/medias.py). Ne pas la regénérer avec fiche.py : cela effacerait le cours.")


FICHE = {
    'slug': 'les-medias-et-la-polarisation',
    'surligne': 'rgba(255,60,140,.17)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Médias et polarisation',
             'titre_fr': 'Les médias et la polarisation · Civilisation anglophone',
             'titre_en': 'The media and polarization · Civilisation anglophone',
             'description': ('Fiche express sur les médias et la polarisation aux États-Unis : l’époque de Cronkite, la fin de la '
                             'doctrine d’équité, Fox News, l’affaire Dominion, NPR et PBS privées de fonds publics. En anglais, '
                             'avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 40%'},
    'idees': [
        {'img': 'cronkite', 'cadre': '30% 30%'},
        {'img': 'limbaugh', 'cadre': '50% 35%'},
        {'img': 'fox', 'cadre': '60% 40%'},
        {'img': 'tribunal', 'cadre': '50% 50%'},
        {'img': 'npr', 'cadre': '40% 50%'},
    ],
    'images': {
        'heros': 'images/medias-heros.webp',
        'cronkite': 'images/medias-cronkite.webp',
        'limbaugh': 'images/medias-limbaugh.webp',
        'fox': 'images/medias-fox.webp',
        'tribunal': 'images/medias-tribunal.webp',
        'npr': 'images/medias-npr.webp',
        'article': '../../../../actualites/en/images/late-show-colbert-fin.webp',
    },
    'mots': [
        ('the news media', 'les médias d’information'),
        ('an anchor', 'un présentateur de journal'),
        ('a cable news channel', 'une chaîne d’information du câble'),
        ('talk radio', 'la radio de débats'),
        ('a pundit', 'un commentateur politique'),
        ('an echo chamber', 'une chambre d’écho'),
        ('media bias', 'la partialité des médias'),
        ('public broadcasting', 'l’audiovisuel public'),
        ('a news desert', 'un désert d’information'),
        ('a ratings war', 'une guerre des audiences'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/late-show-colbert-fin.html',
        'img': 'article',
        'alt': 'Stephen Colbert, en costume et cravate, assis à son bureau sur le plateau du Late Show',
        'meta': 'États-Unis · mai 2026',
        'titre': 'La fin du Late Show : quand CBS éteint la dernière grande émission de late night américaine',
    },
    'sources': [
        {'org': 'Pew Research Center', 'fond': '#e6f2ec', 'coul': '#1f6b4a',
         'liens': [('https://www.pewresearch.org/short-reads/2026/11/02/americans-trust-in-information-from-news-organizations-has-risen-in-the-past-year/',
                    'Pew: trust in news organizations has risen in the past year')]},
        {'org': 'Boston Globe', 'fond': '#e8eef8', 'coul': '#1f4e96',
         'liens': [('https://www.bostonglobe.com/2026/10/06/business/skydance-paramount-warner-bros-deal-complete/',
                    'Boston Globe: the Paramount and Warner Bros. deal is complete')]},
        {'org': 'Gallup', 'fond': '#fbeee4', 'coul': '#a3520f',
         'liens': [('https://thedesk.net/2026/10/gallup-trust-in-media-poll-2026/',
                    'The Desk: Gallup finds trust in the media up to 33%')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 41 · à lire en 5 minutes',
        'maj': '11 décembre 2026',
        'titre_h1': 'Les médias et<br>la polarisation',
        'h1_taille': 68,
        'intro': ('Pendant des décennies, les Américains regardaient les mêmes journaux télévisés et lisaient leur journal '
                  'local. Aujourd’hui, chacun choisit des <strong>médias</strong> qui partagent ses opinions : Fox News à '
                  'droite, MS NOW à gauche, des radios et des podcasts pour chaque camp. La presse est-elle encore le '
                  '<strong>socle commun</strong> du débat démocratique, ou une arme de plus dans la guerre des '
                  '<strong>partis</strong> ?'),
        'citation': ('« S’il m’appartenait de décider si nous devons avoir un gouvernement sans journaux ou des journaux sans '
                     'gouvernement, je n’hésiterais pas un instant à préférer la seconde <span style="white-space:nowrap">'
                     'solution. »</span>'),
        'citation_src': 'Thomas Jefferson, lettre à Edward Carrington, 16 janvier 1787 (traduit)',
        'heros_alt': ('Un kiosque à journaux et à magazines, sous un bandeau lumineux rouge qui fait défiler les titres de '
                      'l’actualité'),
        'heros_legende': ('New York, 11 mai 2011 : un kiosque à journaux de la gare de Grand Central, sous un bandeau lumineux '
                          'qui fait défiler l’actualité.'),
        'heros_credit': 'Photo : André-Pierre du Plessis, CC BY 2.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1968', 'repere': '27 févr. · Cronkite et le Vietnam',
             'titre': 'Longtemps, les Américains ont partagé les mêmes informations.',
             'texte': ('Trois grandes chaînes, CBS, NBC et ABC, font l’actualité du soir pour tout le pays. Quand le présentateur '
                       'Walter Cronkite juge la guerre du Vietnam enlisée, une partie de l’opinion bascule avec lui. Les '
                       'Américains se disputent sur les <strong>opinions</strong>, mais partagent les mêmes '
                       '<strong>faits</strong> et font confiance à leur <strong>presse</strong>.'),
             'legende': ('Octobre 1974 : Walter Cronkite, présentateur du journal du soir de CBS, sur une photo de promotion de la '
                         'soirée électorale.'),
             'credit': 'Photo : CBS, domaine public, via Wikimedia Commons'},
            {'annee': '1987', 'repere': 'Fin de la doctrine d’équité',
             'titre': 'La fin de l’obligation d’équilibre a ouvert la voie aux médias partisans.',
             'texte': ('Depuis 1949, radios et télévisions devaient présenter les <strong>points de vue opposés</strong> sur les '
                       'grandes questions. Le régulateur abandonne cette règle en 1987. Dès 1988, l’animateur conservateur '
                       'Rush Limbaugh triomphe à la radio dans tout le pays : la <strong>talk radio</strong> devient la voix de '
                       'la <strong>droite</strong>.'),
             'legende': ('Washington, 4 février 2020 : Rush Limbaugh lève le pouce à la tribune du Congrès, après avoir reçu la '
                         'médaille présidentielle de la Liberté pendant le discours sur l’état de l’Union.'),
             'credit': 'Photo : D. Myles Cullen, Maison-Blanche, domaine public, via Wikimedia Commons'},
            {'annee': '1996', 'repere': '7 oct. · Naissance de Fox News',
             'titre': 'Chaque camp a désormais sa chaîne d’information.',
             'texte': ('Rupert Murdoch lance Fox News, une chaîne d’information en continu au regard '
                       '<strong>conservateur</strong> ; MSNBC, née la même année, devient peu à peu celle de la gauche. Chacun '
                       'peut regarder un journal qui <strong>confirme</strong> ses opinions. Fox domine les chaînes '
                       'd’information depuis le début des années 2000.'),
             'legende': ('New York, décembre 2009 : le siège de Fox News, sur la 6e Avenue, avec son bandeau lumineux '
                         'd’actualité.'),
             'credit': 'Photo : Jim Henderson, CC0, via Wikimedia Commons'},
            {'annee': '2023', 'repere': '18 avril · L’accord avec Dominion',
             'titre': 'Une chaîne partisane dit à son public ce qu’il veut entendre.',
             'texte': ('Après 2020, Fox laisse dire à l’antenne que les machines de vote de Dominion ont volé l’élection, alors '
                       'que ses dirigeants n’y croient pas : elle craint de perdre son <strong>public</strong> au profit de '
                       'chaînes plus radicales. Poursuivie pour <strong>diffamation</strong>, elle paie '
                       '<strong>787,5 millions</strong> de dollars pour éviter le procès.'),
             'legende': ('Wilmington (Delaware), 28 juin 2025 : le palais de justice Leonard L. Williams, où devait se tenir le '
                         'procès de Fox News.'),
             'credit': 'Photo : Farragutful, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': 'Juillet · NPR et PBS privées de fonds',
             'titre': 'Même les médias publics sont devenus un enjeu partisan.',
             'texte': ('Les républicains accusent NPR et PBS de pencher <strong>à gauche</strong>. En 2025, le Congrès supprime '
                       '1,1 milliard de dollars de crédits, et l’organisme qui finançait radios et télévisions publiques vote sa '
                       '<strong>dissolution</strong> en janvier 2026. Les petites stations <strong>locales</strong> sont les plus '
                       'menacées.'),
             'legende': ('Washington, 27 février 2018 : un micro au logo de NPR, dans un studio du siège de la radio publique.'),
             'credit': 'Photo : Ted Eytan, CC BY-SA 2.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Américains qui font confiance aux médias (en %)', 'grand': '33 %',
             'barres': [('1976', '72', 72, 'e'), ('2025', '28', 28, 'e'), ('2026', '33', 33, 'r')],
             'texte': ('Après un <strong>plus bas historique</strong> en 2025, la confiance remonte un peu, mais reste loin des '
                       'années du <strong>Watergate</strong>.')},
            {'etiquette': 'Confiance dans les médias selon le parti (en %, 2026)', 'grand': '50 %',
             'barres': [('Démocrates', '50', 50, 'r'), ('Indépendants', '31', 31, 'e'), ('Républicains', '22', 22, 'e')],
             'texte': ('Les démocrates font <strong>deux fois plus</strong> confiance aux médias que les républicains : la presse '
                       'est devenue un <strong>marqueur</strong> de camp.')},
            {'etiquette': 'Téléspectateurs des chaînes d’information en soirée (en millions, 2025)', 'grand': '2,65 M',
             'barres': [('Fox News', '2,65', 2.65, 'r'), ('MS NOW', '0,92', 0.92, 'e'), ('CNN', '0,57', 0.57, 'e')],
             'texte': ('Fox News réunit <strong>plus de téléspectateurs</strong> que ses deux rivales ensemble : la droite a sa '
                       'chaîne de <strong>référence</strong>.')},
            {'etiquette': 'Comtés sans aucun média local, ou « déserts d’information »', 'grand': '213',
             'barres': [('2005', '150', 150, 'e'), ('2025', '213', 213, 'r')],
             'texte': ('En vingt ans, près de <strong>3 500 journaux</strong> ont fermé : sans presse locale, on s’informe '
                       'auprès des médias <strong>nationaux</strong>, plus partisans.')},
        ],
        'dates_s': 'la plus récente en premier : quand le journalisme résiste, et quand le pouvoir et l’argent pèsent',
        'sens': {'v': '▲ Le journalisme résiste', 'r': '▼ Le pouvoir et l’argent pèsent'},
        'dates': [
            {'date': '6 oct. 2026', 'sens': 'r', 'titre': 'CNN et CBS chez le même propriétaire',
             'texte': ('Skydance, le groupe de David Ellison, achève le rachat de Warner Bros. Discovery : CNN rejoint '
                       '<strong>CBS News</strong>.')},
            {'date': '4 févr. 2026', 'sens': 'r', 'titre': 'Le Washington Post licencie',
             'texte': ('Le journal de Jeff Bezos supprime environ <strong>un tiers</strong> de ses emplois et réduit ses '
                       'correspondants à l’étranger.')},
            {'date': '1er juil. 2025', 'sens': 'r', 'titre': 'Paramount paie Donald Trump',
             'texte': ('Le groupe verse <strong>16 millions</strong> de dollars pour clore la plainte de Trump contre « 60 '
                       'Minutes ».')},
            {'date': '7 sept. 2023', 'sens': 'v', 'titre': '500 millions pour la presse locale',
             'texte': ('Vingt-deux fondations s’unissent pour financer les <strong>journaux locaux</strong> pendant cinq '
                       'ans.')},
            {'date': '9 août 1974', 'sens': 'v', 'titre': 'Le Watergate fait tomber Nixon',
             'texte': ('Révélé par deux journalistes du <strong>Washington Post</strong>, le scandale pousse le président à la '
                       'démission.')},
        ],
        'article_resume': ('Le 21 mai 2026, Stephen Colbert présente son dernier <strong>Late Show</strong> : CBS invoque des '
                           'raisons financières, en pleine fusion de Paramount et après un accord avec <strong>Donald '
                           'Trump</strong>.'),
        'sources': [
            {'date': '2 nov. 2026',
             'texte': ('La confiance dans les médias nationaux <strong>remonte</strong> : 73 % des démocrates et '
                       '<strong>50 %</strong> des républicains.')},
            {'date': '6 oct. 2026',
             'texte': ('CNN et CBS passent sous le même <strong>propriétaire</strong>, alors que Trump attaque régulièrement '
                       '<strong>CNN</strong>.')},
            {'date': '1er oct. 2026',
             'texte': ('Gallup : <strong>33 %</strong> des Américains font confiance aux médias, une hausse due surtout aux '
                       '<strong>républicains</strong>.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 41 · 5-minute read',
        'maj': '11 December 2026',
        'titre_h1': 'The media and<br>polarization',
        'h1_taille': 68,
        'intro': ('For decades, Americans watched the same evening news and read their local paper. Today, everyone picks '
                  '<strong>media</strong> that share their views: Fox News on the right, MS NOW on the left, radio shows and '
                  'podcasts for each camp. Is the press still the <strong>common ground</strong> of democratic debate, or '
                  'one more weapon in the war between the <strong>parties</strong>?'),
        'citation': ('“Were it left to me to decide whether we should have a government without newspapers, or newspapers '
                     'without a government, I should not hesitate a moment to prefer the '
                     '<span style="white-space:nowrap">latter.”</span>'),
        'citation_src': 'Thomas Jefferson, letter to Edward Carrington, 16 January 1787',
        'heros_alt': 'A newspaper and magazine stand, under a red electronic ticker scrolling the news headlines',
        'heros_legende': ('New York, 11 May 2011: a newsstand in Grand Central station, under an electronic ticker scrolling '
                          'the news.'),
        'heros_credit': 'Photo: André-Pierre du Plessis, CC BY 2.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1968', 'repere': '27 Feb · Cronkite and Vietnam',
             'titre': 'For a long time, Americans shared the same news.',
             'texte': ('Three big networks, CBS, NBC and ABC, set the evening news for the whole country. When anchor Walter '
                       'Cronkite calls the Vietnam War a stalemate, part of public opinion turns with him. Americans argue '
                       'about <strong>opinions</strong>, but share the same <strong>facts</strong> and trust their '
                       '<strong>press</strong>.'),
             'legende': 'October 1974: Walter Cronkite, CBS evening news anchor, in a publicity photo for election night.',
             'credit': 'Photo: CBS, public domain, via Wikimedia Commons'},
            {'annee': '1987', 'repere': 'The Fairness Doctrine ends',
             'titre': 'The end of the duty of balance opened the way to partisan media.',
             'texte': ('Since 1949, radio and television had to present <strong>opposing views</strong> on major issues. The '
                       'regulator drops the rule in 1987. By 1988, conservative host Rush Limbaugh is a nationwide radio '
                       'hit: <strong>talk radio</strong> becomes the voice of the <strong>right</strong>.'),
             'legende': ('Washington, 4 February 2020: Rush Limbaugh gives a thumbs-up from the House gallery after receiving the '
                         'Presidential Medal of Freedom during the State of the Union.'),
             'credit': 'Photo: D. Myles Cullen, White House, public domain, via Wikimedia Commons'},
            {'annee': '1996', 'repere': '7 Oct · Fox News is born',
             'titre': 'Each camp now has its own news channel.',
             'texte': ('Rupert Murdoch launches Fox News, a 24-hour news channel with a <strong>conservative</strong> outlook; '
                       'MSNBC, born the same year, gradually becomes the channel of the left. Everyone can watch news that '
                       '<strong>confirms</strong> their views. Fox has led cable news since the early 2000s.'),
             'legende': 'New York, December 2009: Fox News headquarters on Sixth Avenue, with its electronic news ticker.',
             'credit': 'Photo: Jim Henderson, CC0, via Wikimedia Commons'},
            {'annee': '2023', 'repere': '18 April · The Dominion settlement',
             'titre': 'A partisan channel tells its audience what it wants to hear.',
             'texte': ('After 2020, Fox lets guests claim on air that Dominion voting machines stole the election, though its '
                       'bosses do not believe it: it fears losing its <strong>audience</strong> to more radical channels. Sued '
                       'for <strong>defamation</strong>, it pays <strong>$787.5 million</strong> to avoid trial.'),
             'legende': ('Wilmington, Delaware, 28 June 2025: the Leonard L. Williams Justice Center, where the Fox News trial was '
                         'due to be held.'),
             'credit': 'Photo: Farragutful, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': 'July · NPR and PBS lose federal money',
             'titre': 'Even public media have become a partisan issue.',
             'texte': ('Republicans accuse NPR and PBS of leaning <strong>left</strong>. In 2025, Congress cuts $1.1 billion in '
                       'funding, and the body that financed public radio and television votes to <strong>dissolve</strong> in '
                       'January 2026. Small <strong>local</strong> stations are the most at risk.'),
             'legende': 'Washington, 27 February 2018: a microphone with the NPR logo, in a studio at the public radio’s headquarters.',
             'credit': 'Photo: Ted Eytan, CC BY-SA 2.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Americans who trust the media (%)', 'grand': '33%',
             'barres': [('1976', '72', 72, 'e'), ('2025', '28', 28, 'e'), ('2026', '33', 33, 'r')],
             'texte': ('After a <strong>record low</strong> in 2025, trust is rising a little, but remains far below the '
                       '<strong>Watergate</strong> years.')},
            {'etiquette': 'Trust in the media by party (%, 2026)', 'grand': '50%',
             'barres': [('Democrats', '50', 50, 'r'), ('Independents', '31', 31, 'e'), ('Republicans', '22', 22, 'e')],
             'texte': ('Democrats are <strong>twice as likely</strong> as Republicans to trust the media: the press has become a '
                       'partisan <strong>marker</strong>.')},
            {'etiquette': 'Prime-time viewers of cable news channels (millions, 2025)', 'grand': '2.65M',
             'barres': [('Fox News', '2.65', 2.65, 'r'), ('MS NOW', '0.92', 0.92, 'e'), ('CNN', '0.57', 0.57, 'e')],
             'texte': ('Fox News draws <strong>more viewers</strong> than its two rivals combined: the right has its '
                       '<strong>reference</strong> channel.')},
            {'etiquette': 'Counties with no local news outlet, or “news deserts”', 'grand': '213',
             'barres': [('2005', '150', 150, 'e'), ('2025', '213', 213, 'r')],
             'texte': ('In twenty years, nearly <strong>3,500 newspapers</strong> have closed: without a local paper, people '
                       'turn to <strong>national</strong> media, which are more partisan.')},
        ],
        'dates_s': 'most recent first: when journalism holds out, and when power and money weigh in',
        'sens': {'v': '▲ Journalism holds out', 'r': '▼ Power and money weigh in'},
        'dates': [
            {'date': '6 Oct 2026', 'sens': 'r', 'titre': 'CNN and CBS under one owner',
             'texte': ('Skydance, David Ellison’s group, completes its takeover of Warner Bros. Discovery: CNN joins '
                       '<strong>CBS News</strong>.')},
            {'date': '4 Feb 2026', 'sens': 'r', 'titre': 'The Washington Post lays off staff',
             'texte': ('Jeff Bezos’s paper cuts about <strong>a third</strong> of its jobs and shrinks its foreign '
                       'coverage.')},
            {'date': '1 July 2025', 'sens': 'r', 'titre': 'Paramount pays Donald Trump',
             'texte': ('The group pays <strong>$16 million</strong> to settle Trump’s lawsuit against 60 Minutes.')},
            {'date': '7 Sept 2023', 'sens': 'v', 'titre': '$500 million for local news',
             'texte': ('Twenty-two foundations join forces to fund <strong>local newspapers</strong> for five years.')},
            {'date': '9 Aug 1974', 'sens': 'v', 'titre': 'Watergate brings down Nixon',
             'texte': ('Exposed by two <strong>Washington Post</strong> reporters, the scandal forces the president to '
                       'resign.')},
        ],
        'article_resume': ('On 21 May 2026, Stephen Colbert hosts his last <strong>Late Show</strong>: CBS cites financial '
                           'reasons, in the middle of the Paramount merger and after a settlement with <strong>Donald '
                           'Trump</strong>.'),
        'sources': [
            {'date': '2 Nov 2026',
             'texte': ('Trust in national news is <strong>rising</strong>: 73% of Democrats and <strong>50%</strong> of '
                       'Republicans.')},
            {'date': '6 Oct 2026',
             'texte': ('CNN and CBS come under the same <strong>owner</strong>, while Trump regularly attacks '
                       '<strong>CNN</strong>.')},
            {'date': '1 Oct 2026',
             'texte': ('Gallup: <strong>33%</strong> of Americans trust the media, a rise driven mostly by '
                       '<strong>Republicans</strong>.')},
        ],
    },
}
