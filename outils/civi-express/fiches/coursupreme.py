"""Fiche express États-Unis n° 11 : La Cour suprême (décembre 2026).

Faite le 7 décembre 2026, après les fiches 07 (La Constitution), 08 (Le fédéralisme), 09 (Les pouvoirs du président),
10 (Le Congrès) et 12 (L'élection présidentielle) : cette fiche-ci traite la Cour elle-même (contrôle de constitutionnalité,
nominations, majorité conservatrice, droits, crise de légitimité). Elle ne développe ni l'immunité présidentielle ni les
droits de douane (fiche 09), ni la Constitution elle-même (fiche 07) ; l'avortement, les armes à feu et le droit de vote
auront leurs fiches.

Faits vérifiés le 7 décembre 2026 (recherche web) :
- Gallup : approbation de la Cour à 33 % en juillet 2026 (enquête du 1er au 19 juillet), plus bas de la série ; 34 % en
  septembre 2026 (enquête du 1er au 17 septembre, publiée le 30 septembre), 61 % de désapprobation ; indépendants 31 % ;
  républicains de 79 % (septembre 2025) à 58 % (juillet 2026) ; 43 % jugent la Cour trop conservatrice.
- SCOTUSblog, bilan de la session 2025-2026 (juillet 2026) : 22,7 % des arrêts à 6 contre 3 selon le clivage idéologique,
  contre 9 % en 2024-2025 ; 44 % d'arrêts unanimes.
- SCOTUSblog, 23 juillet 2026 : le sénateur Sheldon Whitehouse défend son projet de mandats échelonnés de 18 ans ; d'autres
  démocrates veulent porter la Cour à 13 juges (Washington Post, août 2026, repris par la presse).
- Alito reste en fonction après les midterms de novembre 2026 : la Cour garde la composition de 2022 (photo officielle).
- PBS, 2 octobre 2026 : la nouvelle session s'ouvre avec le climat, l'immigration et les armes à feu (vidéo NBC News
  « Supreme Court to decide multiple high-profile cases in new term », vérifiée par oEmbed).
- NPR, 10 novembre 2025 : la Cour refuse d'examiner le recours de Kim Davis contre l'arrêt Obergefell (vidéo CBS Chicago
  vérifiée par oEmbed).
- Photos (Wikimedia Commons) : salle d'audience de la Cour suprême, Carol M. Highsmith, Bibliothèque du Congrès, domaine
  public ; portrait de John Marshall par Henry Inman, 1832, domaine public ; couple devant la Cour le 26 juin 2015, Elvert
  Barnes, CC BY-SA 2.0 ; cérémonie de prestation de serment d'Amy Coney Barrett, 26 octobre 2020, Maison-Blanche, domaine
  public ; photo officielle de la Cour (composition du 30 juin 2022), Cour suprême des États-Unis, domaine public ; Joe Biden
  à la bibliothèque présidentielle Lyndon B. Johnson, Austin, 29 juillet 2024, Maison-Blanche, domaine public.
De mémoire (histoire classique, non revérifiée en ligne) : arrêt Marbury v. Madison du 24 février 1803 et citation de
Marshall (« It is emphatically the province and duty of the Judicial Department to say what the law is ») ; Marshall
président de la Cour de 1801 à 1835 ; Brown v. Board (1954) ; Obergefell v. Hodges, 26 juin 2015, 5 voix contre 4 ; refus
du Sénat d'examiner Merrick Garland en 2016 ; confirmation de Barrett le 26 octobre 2020 par 52 voix contre 48, huit jours
avant l'élection, sans voix démocrate, serment constitutionnel reçu par Clarence Thomas ; votes de Scalia (98 contre 0,
1986) et de Ginsburg (96 contre 3, 1993) ; durée moyenne des fonctions de 14,9 ans (1789-1970) et de 26,1 ans pour les
juges partis depuis 1970 (Calabresi et Lindgren) ; approbation à 58 % à l'été 2020 (Gallup) ; Dobbs, 24 juin 2022 ;
SFFA v. Harvard, 29 juin 2023 ; voyages offerts à Clarence Thomas par Harlan Crow (ProPublica, avril 2023) ; code de conduite
du 13 novembre 2023, sans mécanisme de sanction ; plan de Biden du 29 juillet 2024 ; Trump v. CASA, 27 juin 2025, 6 voix
contre 3 ; Loper Bright, 28 juin 2024, qui renverse Chevron (1984) ; Cooper v. Aaron, 29 septembre 1958, signé par les
neuf juges ; plan de Roosevelt du 5 février 1937 (jusqu'à six juges de plus), enterré par le Sénat en juillet 1937.
"""

FICHE = {
    'slug': 'la-cour-supreme',
    'surligne': 'rgba(170,50,170,.18)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'La Cour suprême',
             'titre_fr': 'La Cour suprême · Civilisation anglophone',
             'titre_en': 'The Supreme Court · Civilisation anglophone',
             'description': ('Fiche express sur la Cour suprême des États-Unis : le contrôle de constitutionnalité depuis '
                             'Marbury, les juges nommés à vie et les batailles de nomination, la majorité conservatrice, les '
                             'droits qu’elle a fait avancer et sa crise de légitimité. En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 50%'},
    'idees': [
        {'img': 'marshall', 'cadre': '50% 22%'},
        {'img': 'obergefell', 'cadre': '50% 35%'},
        {'img': 'barrett', 'cadre': '50% 50%'},
        {'img': 'juges', 'cadre': '50% 45%'},
        {'img': 'biden', 'cadre': '50% 50%'},
    ],
    'images': {
        'heros': 'images/cour-salle-audience.webp',
        'marshall': 'images/cour-marshall.webp',
        'obergefell': 'images/cour-obergefell-2015.webp',
        'barrett': 'images/cour-barrett-2020.webp',
        'juges': 'images/cour-juges-2022.webp',
        'biden': 'images/cour-biden-2024.webp',
        'article': '../../../../actualites/en/images/1abortion-usa-2026.webp',
    },
    'mots': [
        ('a justice', 'un juge de la Cour suprême'),
        ('a landmark ruling', 'un arrêt historique'),
        ('to overturn a precedent', 'renverser une jurisprudence'),
        ('a lifetime appointment', 'une nomination à vie'),
        ('to confirm a nominee', 'confirmer un candidat'),
        ('a conservative majority', 'une majorité conservatrice'),
        ('a dissenting opinion', 'une opinion dissidente'),
        ('court-packing', 'l’élargissement partisan de la Cour'),
        ('a binding code of ethics', 'un code de déontologie contraignant'),
        ('legitimacy', 'la légitimité'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/abortion-usa-2026.html',
        'img': 'article',
        'alt': ('Des manifestantes lèvent des pancartes pour le droit à l’avortement devant une grande banderole « Legal '
                'abortion on demand », dans une rue bordée de palmiers et de tours'),
        'meta': 'États-Unis · avril 2026',
        'titre': 'La question de l’avortement aux États-Unis : de Roe v. Wade à l’ère post-Dobbs',
    },
    'sources': [
        {'org': 'PBS', 'fond': '#efe8f7', 'coul': '#6b3fa0',
         'liens': [('https://www.pbs.org/newshour/politics/supreme-court-ready-to-tackle-climate-immigration-and-gun-rights-here-are-5-cases-to-watch',
                    'PBS : Supreme Court ready to tackle climate, immigration, guns'),
                   ('https://youtu.be/gWs0Zn9kB00', '▶ NBC News : Supreme Court cases in the new term')]},
        {'org': 'Gallup', 'fond': '#e0f2ef', 'coul': '#16705f',
         'liens': [('https://news.gallup.com/poll/715022/supreme-court-begins-term-historically-low-ratings.aspx',
                    'Gallup : Supreme Court begins term with low ratings')]},
        {'org': 'NPR', 'fond': '#fdeee6', 'coul': '#b4471a',
         'liens': [('https://www.npr.org/2025/11/10/nx-s1-5604293/scotus-rejects-gay-marriage-appeal',
                    'NPR : Supreme Court rejects gay marriage appeal'),
                   ('https://youtu.be/OY2f-nUvngI', '▶ CBS Chicago : Court rejects Kim Davis appeal')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 11 · à lire en 5 minutes',
        'maj': '6 décembre 2026',
        'titre_h1': 'La Cour<br>suprême',
        'intro': ('Neuf juges, nommés à vie, siègent au sommet de la justice fédérale. Chaque année, ils ne retiennent que '
                  '<strong>quelques dizaines d’affaires</strong> parmi des milliers de requêtes, mais leurs arrêts s’imposent '
                  'à tout le pays. Avortement, armes à feu, élections, pouvoirs du président : ils ont le <strong>dernier '
                  'mot</strong>. Dans un pays qui vénère sa Constitution, ceux qui l’interprètent détiennent un '
                  '<strong>pouvoir immense</strong>.'),
        'citation': ('« C’est assurément le domaine et le devoir du pouvoir judiciaire de dire ce qu’est le '
                     '<span style="white-space:nowrap">droit. »</span>'),
        'citation_src': ('John Marshall, président de la Cour suprême, arrêt Marbury contre Madison, 24 février 1803 (« It is '
                         'emphatically the province and duty of the Judicial Department to say what the law is », traduit)'),
        'heros_alt': ('La salle d’audience de la Cour suprême, vue depuis l’allée centrale : un tapis rouge mène au banc des '
                      'juges, une rangée de fauteuils noirs devant des rideaux rouges et des colonnes de marbre'),
        'heros_legende': ('Washington : la salle d’audience de la Cour suprême. Les neuf juges siègent sur les fauteuils du '
                          'fond, devant les rideaux rouges.'),
        'heros_credit': 'Photo : Carol M. Highsmith, Bibliothèque du Congrès, domaine public',
        'idees': [
            {'annee': '1803', 'repere': '24 févr. · Marbury contre Madison',
             'titre': 'La Cour s’est donné elle-même le pouvoir de censurer les lois votées par le Congrès.',
             'texte': ('La Constitution ne le prévoit nulle part. En 1803, le juge John Marshall pose qu’elle est la '
                       '<strong>loi suprême</strong> : une loi qui la contredit est nulle, et c’est aux juges de le dire. Ce '
                       '<strong>contrôle de constitutionnalité</strong> fait de la Cour un véritable <strong>contre-pouvoir'
                       '</strong>.'),
             'legende': ('Portrait de John Marshall, président de la Cour suprême de 1801 à 1835, peint par Henry Inman en '
                         '1832.'),
             'credit': 'Image : Henry Inman, domaine public'},
            {'annee': '2015', 'repere': '26 juin · L’arrêt Obergefell',
             'titre': 'La Cour a parfois fait avancer les droits plus vite que les élus.',
             'texte': ('En 1954, l’arrêt Brown interdit la <strong>ségrégation scolaire</strong>. En 2015, par 5 voix contre 4, '
                       'l’arrêt Obergefell ouvre le <strong>mariage aux couples de même sexe</strong> dans tout le pays. Ses '
                       'adversaires dénoncent un « <strong>gouvernement des juges</strong> » : neuf juges non élus tranchent à '
                       'la place des citoyens.'),
             'legende': ('Washington, 26 juin 2015 : devant la Cour suprême, un couple de femmes brandit le texte de l’arrêt '
                         'Obergefell et un drapeau américain, le jour de la décision.'),
             'credit': 'Photo : Elvert Barnes, CC BY-SA 2.0'},
            {'annee': '2020', 'repere': '26 oct. · Barrett confirmée',
             'titre': 'Nommés à vie, les juges sont devenus l’enjeu de batailles politiques acharnées.',
             'texte': ('Un siège peut orienter la jurisprudence pendant <strong>une génération</strong>. En 2016, le Sénat '
                       'républicain refuse d’examiner Merrick Garland, choisi par Obama, au nom de l’<strong>année électorale'
                       '</strong>. En 2020, il confirme pourtant Amy Coney Barrett <strong>huit jours avant</strong> le '
                       'scrutin.'),
             'legende': ('Washington, 26 octobre 2020 : sur la pelouse sud de la Maison-Blanche, Donald Trump présente Amy Coney '
                         'Barrett, aux côtés de son mari ; à droite, le juge Clarence Thomas, qui lui fait prêter serment.'),
             'credit': 'Photo : Maison-Blanche, domaine public'},
            {'annee': '2023', 'repere': '29 juin · Fin de la discrimination positive',
             'titre': 'Avec six juges sur neuf, la majorité conservatrice défait des jurisprudences vieilles de plusieurs décennies.',
             'texte': ('En 2022, l’arrêt Dobbs supprime le <strong>droit fédéral à l’avortement</strong>. En 2023, la Cour '
                       'interdit aux universités de tenir compte de la race dans leurs admissions : c’est la fin de la '
                       '<strong>discrimination positive</strong>. Les trois juges nommés par Trump font <strong>basculer'
                       '</strong> la Cour.'),
             'legende': ('Washington, 2022 : la photo officielle des neuf juges ; au premier rang, au centre, le président de la '
                         'Cour, John Roberts.'),
             'credit': 'Photo : Cour suprême des États-Unis, domaine public'},
            {'annee': '2024', 'repere': '29 juil. · Biden veut réformer la Cour',
             'titre': 'Cadeaux cachés et confiance au plus bas : la Cour traverse une crise de légitimité.',
             'texte': ('En 2023, la presse révèle que le juge Clarence Thomas a accepté des <strong>voyages offerts</strong> '
                       'par un milliardaire sans les déclarer. La Cour adopte alors un <strong>code de conduite</strong>, mais '
                       'sans sanction. Biden propose de limiter la durée des mandats ; d’autres démocrates veulent '
                       '<strong>ajouter des juges</strong>.'),
             'legende': ('Austin (Texas), 29 juillet 2024 : à la bibliothèque présidentielle Lyndon B. Johnson, Joe Biden '
                         'présente son projet de réforme de la Cour suprême, pour les 60 ans de la loi sur les droits civiques.'),
             'credit': 'Photo : Maison-Blanche, domaine public'},
        ],
        'chiffres': [
            {'etiquette': 'Sénateurs qui votent pour le juge nommé', 'grand': '52',
             'barres': [('Scalia, 1986', '98', 98, 'e'), ('Ginsburg, 1993', '96', 96, 'e'), ('Barrett, 2020', '52', 52, 'r')],
             'texte': ('Hier, les juges étaient confirmés <strong>presque à l’unanimité</strong>. Barrett passe sans <strong>aucune '
                       'voix démocrate</strong> : chaque nomination est devenue un vote de camp.')},
            {'etiquette': 'Années passées à la Cour, en moyenne', 'grand': '26 ans',
             'barres': [('Juges partis de 1789 à 1970', '15 ans', 14.9, 'e'), ('Juges partis depuis 1970', '26 ans', 26.1, 'r')],
             'texte': ('Les juges vivent plus longtemps et sont nommés <strong>plus jeunes</strong> : un président marque la Cour '
                       'pour des décennies, d’où l’idée de <strong>mandats limités</strong>.')},
            {'etiquette': 'Arrêts à 6 contre 3, conservateurs contre progressistes', 'grand': '23 %',
             'barres': [('Session 2024-2025', '9 %', 9, 'e'), ('Session 2025-2026', '23 %', 22.7, 'r')],
             'texte': ('La Cour reste souvent d’accord : <strong>44 % des arrêts</strong> sont unanimes. Mais sur les grands '
                       'sujets, le <strong>clivage</strong> se creuse.')},
            {'etiquette': 'Américains qui approuvent la Cour', 'grand': '33 %',
             'barres': [('Été 2020', '58 %', 58, 'e'), ('Juillet 2026', '33 %', 33, 'r')],
             'texte': ('Le <strong>plus bas</strong> jamais mesuré. Même les <strong>républicains</strong> décrochent : 79 % '
                       'd’approbation en 2025, 58 % en juillet 2026.')},
        ],
        'dates_s': 'la plus récente en premier : une Cour entre puissance et contestation',
        'sens': {'v': '▲ La Cour affirme son pouvoir', 'r': '▼ Les juges freinés'},
        'dates': [
            {'date': '23 juil. 2026', 'sens': 'r', 'titre': 'Les démocrates relancent les mandats limités',
             'texte': ('Le sénateur Sheldon Whitehouse défend des <strong>mandats de 18 ans</strong>, un nouveau juge tous les '
                       'deux ans ; d’autres démocrates préfèrent <strong>agrandir la Cour</strong>.')},
            {'date': '27 juin 2025', 'sens': 'r', 'titre': 'L’arrêt Trump v. CASA',
             'texte': ('Par <strong>6 voix contre 3</strong>, la Cour interdit aux juges fédéraux de bloquer une mesure du président '
                       'pour <strong>tout le pays</strong> : leur décision ne vaut plus que pour les plaignants.')},
            {'date': '28 juin 2024', 'sens': 'v', 'titre': 'L’arrêt Loper Bright',
             'texte': ('La Cour renverse une jurisprudence de 1984 : ce sont désormais les <strong>juges</strong>, et non les '
                       '<strong>agences fédérales</strong>, qui tranchent le sens d’une loi floue.')},
            {'date': '29 sept. 1958', 'sens': 'v', 'titre': 'L’arrêt Cooper v. Aaron',
             'texte': ('L’Arkansas refuse de déségréger les écoles de Little Rock. Unanimes, les neuf juges répondent que leur '
                       'lecture de la Constitution <strong>s’impose à tous les États</strong>.')},
            {'date': '5 févr. 1937', 'sens': 'r', 'titre': 'Roosevelt veut agrandir la Cour',
             'texte': ('Face à des juges qui censurent le <strong>New Deal</strong>, il propose jusqu’à <strong>six juges de plus'
                       '</strong>. Le Sénat enterre le plan, mais la Cour cesse de bloquer ses réformes.')},
        ],
        'article_resume': ('En juin 2022, l’arrêt Dobbs met fin au <strong>droit fédéral à l’avortement</strong>, garanti depuis '
                           'près de cinquante ans : chaque État fixe désormais ses règles, et le pays devient un '
                           '<strong>patchwork</strong> de lois opposées.'),
        'sources': [
            {'date': '2 oct. 2026',
             'texte': ('La Cour ouvre sa nouvelle session avec le <strong>climat</strong>, l’<strong>immigration</strong> et le '
                       'port d’armes au programme : les arrêts tomberont d’ici juin 2027.')},
            {'date': '30 sept. 2026',
             'texte': ('À l’ouverture de la session, la Cour n’obtient que <strong>34 % d’approbation</strong> ; '
                       '<strong>43 %</strong> des Américains la jugent trop conservatrice.')},
            {'date': '10 nov. 2025',
             'texte': ('La Cour refuse d’examiner le recours de <strong>Kim Davis</strong> contre l’arrêt Obergefell : le '
                       '<strong>mariage homosexuel</strong> reste protégé.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 11 · 5-minute read',
        'maj': '6 December 2026',
        'titre_h1': 'The Supreme<br>Court',
        'intro': ('Nine justices, appointed for life, sit at the top of the federal judiciary. Each year they take only '
                  '<strong>a few dozen cases</strong> out of thousands of petitions, yet their rulings bind the whole country. '
                  'Abortion, guns, elections, presidential power: they have the <strong>final say</strong>. In a country that '
                  'reveres its Constitution, those who interpret it hold <strong>immense power</strong>.'),
        'citation': ('“It is emphatically the province and duty of the Judicial Department to say what the law '
                     '<span style="white-space:nowrap">is.”</span>'),
        'citation_src': 'Chief Justice John Marshall, Marbury v. Madison, Supreme Court, 24 February 1803',
        'heros_alt': ('The courtroom of the Supreme Court, seen from the central aisle: a red carpet leads to the justices’ bench, '
                      'a row of black chairs in front of red curtains and marble columns'),
        'heros_legende': ('Washington: the courtroom of the Supreme Court. The nine justices sit in the chairs at the back, in '
                          'front of the red curtains.'),
        'heros_credit': 'Photo: Carol M. Highsmith, Library of Congress, public domain',
        'idees': [
            {'annee': '1803', 'repere': '24 Feb · Marbury v. Madison',
             'titre': 'The Court gave itself the power to strike down laws passed by Congress.',
             'texte': ('The Constitution says so nowhere. In 1803, Chief Justice John Marshall held that it is the '
                       '<strong>supreme law</strong>: a law that contradicts it is void, and judges must say so. This '
                       '<strong>power of review</strong> makes the Court a true <strong>check on the other branches</strong>.'),
             'legende': ('Portrait of John Marshall, Chief Justice of the United States from 1801 to 1835, painted by Henry Inman '
                         'in 1832.'),
             'credit': 'Image: Henry Inman, public domain'},
            {'annee': '2015', 'repere': '26 June · Obergefell v. Hodges',
             'titre': 'The Court has sometimes advanced rights faster than elected officials.',
             'texte': ('In 1954, Brown v. Board banned <strong>school segregation</strong>. In 2015, by 5 votes to 4, Obergefell '
                       'opened <strong>marriage to same-sex couples</strong> nationwide. Critics denounce “<strong>government '
                       'by judges</strong>”: nine unelected justices deciding in place of the voters.'),
             'legende': ('Washington, 26 June 2015: outside the Supreme Court, two women hold up the text of the Obergefell ruling '
                         'and an American flag on the day of the decision.'),
             'credit': 'Photo: Elvert Barnes, CC BY-SA 2.0'},
            {'annee': '2020', 'repere': '26 Oct · Barrett confirmed',
             'titre': 'Appointed for life, justices have become the prize of fierce political battles.',
             'texte': ('One seat can shape the law for <strong>a generation</strong>. In 2016, the Republican Senate refused to '
                       'consider Merrick Garland, Obama’s pick, because it was an <strong>election year</strong>. In 2020, it '
                       'confirmed Amy Coney Barrett <strong>eight days before</strong> the vote.'),
             'legende': ('Washington, 26 October 2020: on the South Lawn of the White House, Donald Trump presents Amy Coney '
                         'Barrett, next to her husband; on the right, Justice Clarence Thomas, who swears her in.'),
             'credit': 'Photo: White House, public domain'},
            {'annee': '2023', 'repere': '29 June · Affirmative action ends',
             'titre': 'With six seats out of nine, the conservative majority is undoing decades-old precedents.',
             'texte': ('In 2022, Dobbs ended the <strong>federal right to abortion</strong>. In 2023, the Court barred universities '
                       'from considering race in admissions: the end of <strong>affirmative action</strong>. The three justices '
                       'appointed by Trump <strong>tipped the balance</strong>.'),
             'legende': ('Washington, 2022: the official photograph of the nine justices; front row, centre, Chief Justice John '
                         'Roberts.'),
             'credit': 'Photo: Supreme Court of the United States, public domain'},
            {'annee': '2024', 'repere': '29 July · Biden’s reform plan',
             'titre': 'Hidden gifts and record-low trust: the Court faces a crisis of legitimacy.',
             'texte': ('In 2023, the press revealed that Justice Clarence Thomas had accepted <strong>luxury trips</strong> from a '
                       'billionaire without disclosing them. The Court then adopted a <strong>code of conduct</strong>, but with '
                       'no enforcement. Biden proposed term limits; other Democrats want to <strong>add seats</strong>.'),
             'legende': ('Austin, Texas, 29 July 2024: at the Lyndon B. Johnson Presidential Library, Joe Biden presents his plan '
                         'to reform the Supreme Court, at the 60th anniversary of the Civil Rights Act.'),
             'credit': 'Photo: White House, public domain'},
        ],
        'chiffres': [
            {'etiquette': 'Senators voting for the nominee', 'grand': '52',
             'barres': [('Scalia, 1986', '98', 98, 'e'), ('Ginsburg, 1993', '96', 96, 'e'), ('Barrett, 2020', '52', 52, 'r')],
             'texte': ('Justices used to be confirmed <strong>almost unanimously</strong>. Barrett won <strong>no Democratic '
                       'votes</strong>: every nomination is now a party-line vote.')},
            {'etiquette': 'Average years on the Court', 'grand': '26 years', 'taille': 44,
             'barres': [('Justices who left, 1789-1970', '15 years', 14.9, 'e'), ('Justices who left since 1970', '26 years', 26.1, 'r')],
             'texte': ('Justices live longer and are appointed <strong>younger</strong>: one president shapes the Court for decades, '
                       'hence the idea of <strong>term limits</strong>.')},
            {'etiquette': '6-3 rulings, conservatives against liberals', 'grand': '23%',
             'barres': [('2024-2025 term', '9%', 9, 'e'), ('2025-2026 term', '23%', 22.7, 'r')],
             'texte': ('The justices still often agree: <strong>44% of rulings</strong> are unanimous. But on the big issues, the '
                       '<strong>divide</strong> is deepening.')},
            {'etiquette': 'Americans who approve of the Court', 'grand': '33%',
             'barres': [('Summer 2020', '58%', 58, 'e'), ('July 2026', '33%', 33, 'r')],
             'texte': ('The <strong>lowest</strong> ever measured. Even <strong>Republicans</strong> are turning away: 79% '
                       'approval in 2025, 58% in July 2026.')},
        ],
        'dates_s': 'the most recent first: a Court between power and protest',
        'sens': {'v': '▲ The Court asserts its power', 'r': '▼ Judges reined in'},
        'dates': [
            {'date': '23 July 2026', 'sens': 'r', 'titre': 'Democrats revive term limits',
             'texte': ('Senator Sheldon Whitehouse pushes for <strong>18-year terms</strong>, with a new justice every two years; '
                       'other Democrats would rather <strong>expand the Court</strong>.')},
            {'date': '27 June 2025', 'sens': 'r', 'titre': 'Trump v. CASA',
             'texte': ('By <strong>6 votes to 3</strong>, the Court bars federal judges from blocking a presidential policy '
                       '<strong>nationwide</strong>: their rulings now protect only the plaintiffs.')},
            {'date': '28 June 2024', 'sens': 'v', 'titre': 'Loper Bright',
             'texte': ('The Court overturns a 1984 precedent: <strong>judges</strong>, not <strong>federal agencies</strong>, now '
                       'decide what an unclear law means.')},
            {'date': '29 Sept 1958', 'sens': 'v', 'titre': 'Cooper v. Aaron',
             'texte': ('Arkansas refuses to desegregate the schools of Little Rock. Unanimously, the nine justices reply that their '
                       'reading of the Constitution <strong>binds every state</strong>.')},
            {'date': '5 Feb 1937', 'sens': 'r', 'titre': 'Roosevelt’s court-packing plan',
             'texte': ('Faced with justices striking down the <strong>New Deal</strong>, he proposes up to <strong>six extra '
                       'justices</strong>. The Senate buries the plan, but the Court stops blocking his reforms.')},
        ],
        'article_resume': ('In June 2022, the Dobbs ruling ended the <strong>federal right to abortion</strong>, protected for '
                           'nearly fifty years: each state now sets its own rules, and the country has become a '
                           '<strong>patchwork</strong> of opposing laws.'),
        'sources': [
            {'date': '2 Oct 2026',
             'texte': ('The Court opens its new term with <strong>climate</strong>, <strong>immigration</strong> and gun rights '
                       'on the docket: rulings are due by June 2027.')},
            {'date': '30 Sept 2026',
             'texte': ('As the term opens, only <strong>34% approve</strong> of the Court; <strong>43%</strong> of Americans say it '
                       'is too conservative.')},
            {'date': '10 Nov 2025',
             'texte': ('The Court refuses to hear <strong>Kim Davis</strong>’s challenge to Obergefell: <strong>same-sex '
                       'marriage</strong> remains protected.')},
        ],
    },
}
