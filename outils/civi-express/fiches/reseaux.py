"""Fiche express États-Unis n° 39 : les réseaux sociaux (décembre 2026).

Faite à la demande du propriétaire (« 39 »), le 11 décembre 2026, et mise en ligne directement comme les fiches 03 à 38.
Cinquième fiche du thème « Économie, numérique, climat ».
Périmètre : les réseaux sociaux dans la société et la politique américaines (section 230, économie de l'attention, Trump banni de
Twitter, loi contre TikTok, procès de l'addiction des jeunes). Ne reprend pas les fausses informations et la désinformation
(fiche 40), les médias (fiche 41), l'intelligence artificielle (fiche 42), le modèle publicitaire et les rachats d'Instagram et de
WhatsApp (fiche 38), la liberté d'expression et le premier amendement (fiche 34), le 6 janvier 2021 (fiche 12). L'article sur
l'amende de Meta au Nouveau-Mexique sert à la fiche 08.

Faits vérifiés le 11 décembre 2026 (recherche web, pages lues) :
- Frances Haugen devant la sous-commission du Sénat, 5 octobre 2021 : « I’m here today because I believe Facebook’s products harm
  children, stoke division and weaken our democracy » (Boston Globe, CBC, NPR).
- Pew Research Center, 20 novembre 2025 (5 022 adultes, février-juin 2025) : YouTube 84 %, Facebook 71 %, Instagram 50 %,
  TikTok 37 %, WhatsApp 32 %.
- Pew Research Center, 9 décembre 2025 (1 458 adolescents de 13 à 17 ans, septembre-octobre 2025) : usage quotidien TikTok 61 %,
  Instagram 55 %, Snapchat 46 %, Facebook 20 %, YouTube environ trois quarts ; environ un sur cinq sur TikTok et YouTube « presque
  en permanence » ; Facebook utilisé par 31 % des adolescents contre 71 % en 2014-2015.
- NBC News, 25 mars 2026 : un jury de Los Angeles juge Meta et YouTube négligents dans la conception de leurs plateformes (première
  affaire « test » sur l'addiction) ; 3 millions de dollars de dommages compensatoires, Meta responsable à 70 %, YouTube à 30 %, plus
  3 millions de dommages punitifs ; TikTok et Snap avaient transigé avant le procès ; appel annoncé.
- ABC News, 22-23 janvier 2026 : TikTok finalise la vente de ses activités américaines à une coentreprise ; Oracle, Silver Lake et MGX
  15 % chacun, ByteDance garde 19,9 % ; un jour avant l'entrée en vigueur de l'interdiction.
- WJLA (NBC 15), 14 octobre 2026 : la cour d'appel du 11e circuit lève le blocage de la loi de Floride HB3 (pas de compte avant
  14 ans, accord des parents à 14 et 15 ans, pour les plateformes aux fonctions addictives).
- Article du site : le 26 août 2026, Meta accepte de payer jusqu'à 17 milliards de dollars sur dix ans pour clore la plainte des
  États (déposée en octobre 2023) sur l'addiction des mineurs.
De mémoire (non revérifié en ligne) : section 230 du Communications Decency Act, dans la loi sur les télécommunications signée le
8 février 1996 ; fil d'actualité de Facebook lancé en septembre 2006 ; défilement infini et lecture automatique ; Twitter suspend
définitivement le compte de Donald Trump le 8 janvier 2021, Facebook le suspend aussi ; Truth Social lancé en 2022 ; compte réintégré
fin 2022 ; loi contre TikTok signée le 24 avril 2024, validée à l'unanimité par la Cour suprême le 17 janvier 2025 ; COPPA signé le
21 octobre 1998 ; Facebook lancé à Harvard le 4 février 2004 ; rachat de Twitter par Elon Musk achevé le 27 octobre 2022 ; arrêt
Gonzalez v. Google du 18 mai 2023 ; plainte de 41 États et de Washington contre Meta le 24 octobre 2023.
Photos (Wikimedia Commons) : écran d'iPhone ouvert sur la bibliothèque d'applications (Instagram, TikTok, Snapchat, YouTube…),
3 mai 2022 (Theresepersonne, CC BY-SA 4.0) ; Bill Clinton présente la puce V-chip, 1er mars 1996 (gouvernement fédéral, domaine
public) ; adolescente qui écrit un message sur son téléphone, 11 février 2012 (Summer Skyes 11, CC BY 2.0) ; siège de Twitter au
1355 Market Street, San Francisco, 6 mars 2015 (Runner1928, CC BY-SA 4.0) ; ancien siège de TikTok à Culver City, 26 juin 2024
(Coolcaesar, CC BY 4.0) ; palais de justice Stanley Mosk de la Cour supérieure de Los Angeles, 30 avril 2014 (Visitor7,
CC BY-SA 3.0).
"""
REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py reseaux "
              "(module outils/civi-express/cours/reseaux.py). Ne pas la regénérer avec fiche.py : cela effacerait le cours.")


FICHE = {
    'slug': 'les-reseaux-sociaux',
    'surligne': 'rgba(29,161,242,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Réseaux sociaux',
             'titre_fr': 'Les réseaux sociaux · Civilisation anglophone',
             'titre_en': 'Social media · Civilisation anglophone',
             'description': ('Fiche express sur les réseaux sociaux aux États-Unis : la section 230, l’économie de '
                             'l’attention, Trump banni de Twitter, la loi contre TikTok et les procès de l’addiction des '
                             'jeunes. En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 40%'},
    'idees': [
        {'img': 'clinton', 'cadre': '40% 40%'},
        {'img': 'ado', 'cadre': '50% 60%'},
        {'img': 'twitter', 'cadre': '50% 40%'},
        {'img': 'tiktok', 'cadre': '50% 50%'},
        {'img': 'tribunal', 'cadre': '50% 50%'},
    ],
    'images': {
        'heros': 'images/reseaux-heros.webp',
        'clinton': 'images/reseaux-clinton.webp',
        'ado': 'images/reseaux-ado.webp',
        'twitter': 'images/reseaux-twitter.webp',
        'tiktok': 'images/reseaux-tiktok.webp',
        'tribunal': 'images/reseaux-tribunal.webp',
        'article': '../../../../actualites/en/images/meta-amende-addiction-reseaux-2026.webp',
    },
    'mots': [
        ('social media', 'les réseaux sociaux'),
        ('a newsfeed', 'un fil d’actualité'),
        ('an algorithm', 'un algorithme'),
        ('to scroll', 'faire défiler'),
        ('screen time', 'le temps d’écran'),
        ('addictive design', 'une conception addictive'),
        ('a whistleblower', 'un lanceur d’alerte'),
        ('content moderation', 'la modération des contenus'),
        ('to deplatform', 'bannir d’une plateforme'),
        ('mental health', 'la santé mentale'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/meta-amende-addiction-reseaux-2026.html',
        'img': 'article',
        'alt': 'Deux grands panneaux lumineux au logo de Meta, sur fond sombre',
        'meta': 'États-Unis · août 2026',
        'titre': 'Addiction des jeunes aux réseaux sociaux : Meta accepte de payer jusqu’à 17 milliards de dollars',
    },
    'sources': [
        {'org': 'WJLA', 'fond': '#e6f2ec', 'coul': '#1f6b4a',
         'liens': [('https://wjla.com/news/nation-world/appeals-court-lifts-block-on-florida-law-restricting-minors-social-media-accounts',
                    'WJLA: Florida may enforce its law on minors’ accounts')]},
        {'org': 'NBC News', 'fond': '#e8eef8', 'coul': '#1f4e96',
         'liens': [('https://www.nbcnews.com/tech/tech-news/verdict-reached-landmark-social-media-addiction-trial-rcna263421',
                    'NBC: jury finds Meta and YouTube negligent')]},
        {'org': 'ABC News', 'fond': '#fbeee4', 'coul': '#a3520f',
         'liens': [('https://abcnews.com/Business/tiktok-finalizes-deal-operating-us/story?id=129475609',
                    'ABC: TikTok finalizes deal to keep operating in the US')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 39 · à lire en 5 minutes',
        'maj': '11 décembre 2026',
        'titre_h1': 'Les réseaux<br>sociaux',
        'h1_taille': 68,
        'intro': ('Facebook, Instagram, YouTube, X ou TikTok : les <strong>réseaux sociaux</strong> sont devenus le lieu '
                  'où les Américains s’informent, débattent et font campagne, et où les adolescents passent des heures '
                  'chaque jour. Presque tous sont nés aux États-Unis. Sont-ils un formidable espace de <strong>liberté</strong>, '
                  'qui donne la parole à chacun, ou une machine à capter l’<strong>attention</strong> qui abîme les jeunes '
                  'et la démocratie ?'),
        'citation': ('« Je suis ici aujourd’hui parce que je crois que les produits de Facebook nuisent aux enfants, '
                     'attisent les divisions et affaiblissent notre <span style="white-space:nowrap">démocratie. »</span>'),
        'citation_src': 'Frances Haugen, ancienne employée de Facebook, devant le Sénat, 5 octobre 2021 (traduit)',
        'heros_alt': ('Une main tient un iPhone ouvert sur la bibliothèque d’applications : Instagram, TikTok, Snapchat, '
                      'YouTube, Netflix'),
        'heros_legende': ('Mai 2022 : un téléphone ouvert sur ses applications, Instagram, TikTok, Snapchat et YouTube en '
                          'tête.'),
        'heros_credit': 'Photo : Theresepersonne, CC BY-SA 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1996', 'repere': 'Naissance de la section 230',
             'titre': 'Les plateformes ne répondent pas de ce que publient leurs utilisateurs.',
             'texte': ('Une loi de 1996 dit qu’un site n’est pas l’<strong>éditeur</strong> des messages de ses '
                       'utilisateurs : on ne peut pas le poursuivre pour eux. Elle l’autorise aussi à '
                       '<strong>modérer</strong> sans perdre cette protection. Cette <strong>immunité</strong> a permis '
                       'l’essor des réseaux, et tout le monde veut la réformer, chacun pour une raison opposée.'),
             'legende': ('Washington, 1er mars 1996 : Bill Clinton présente la puce V-chip, prévue par la loi sur les '
                         'télécommunications qui contient aussi la section 230.'),
             'credit': 'Photo : gouvernement fédéral des États-Unis, domaine public, via Wikimedia Commons'},
            {'annee': '2006', 'repere': 'Le fil d’actualité de Facebook',
             'titre': 'Les réseaux sont conçus pour capter le plus d’attention possible.',
             'texte': ('Plus l’utilisateur reste, plus la plateforme gagne : c’est l’<strong>économie de '
                       'l’attention</strong>. Fil d’actualité sans fin, notifications, vidéos qui s’enchaînent : tout '
                       'pousse à revenir. Un <strong>algorithme</strong> choisit ce que chacun voit, en mettant en avant ce '
                       'qui fait <strong>réagir</strong>, l’indignation comme l’émotion.'),
             'legende': ('Février 2012 : une adolescente écrit un message sur son téléphone, posé sur ses genoux.'),
             'credit': 'Photo : Summer Skyes 11, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2021', 'repere': '8 janv. · Trump banni de Twitter',
             'titre': 'Les réseaux sont devenus l’arène politique, et leurs patrons les arbitres.',
             'texte': ('Donald Trump gouverne par <strong>tweets</strong> et parle directement à ses électeurs, sans passer '
                       'par les journalistes. En 2021, Twitter et Facebook <strong>suspendent</strong> son compte : une '
                       'entreprise privée fait taire un président. Il fonde son propre réseau et revient sur Twitter fin '
                       '2022 : les règles dépendent de qui <strong>possède</strong> la plateforme.'),
             'legende': ('San Francisco, 6 mars 2015 : le siège de Twitter, au 1355 Market Street. Le réseau s’appelle X '
                         'depuis 2023.'),
             'credit': 'Photo : Runner1928, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2024', 'repere': '24 avril · La loi contre TikTok',
             'titre': 'Les réseaux sociaux sont aussi une affaire de sécurité nationale.',
             'texte': ('TikTok appartient au groupe chinois <strong>ByteDance</strong> : Washington craint que Pékin accède '
                       'aux données des Américains ou oriente ce qu’ils voient. En 2024, le Congrès vote, des deux partis, '
                       'une loi qui impose de <strong>vendre</strong> ou d’être interdit. La Cour suprême la valide, et '
                       'TikTok passe en 2026 sous contrôle d’<strong>investisseurs américains</strong>.'),
             'legende': ('Culver City (Californie), 26 juin 2024 : l’immeuble qui a abrité le siège américain de TikTok.'),
             'credit': 'Photo : Coolcaesar, CC BY 4.0, via Wikimedia Commons'},
            {'annee': '2026', 'repere': '25 mars · Meta et YouTube jugés',
             'titre': 'La santé des jeunes est devenue le procès des réseaux sociaux.',
             'texte': ('Anxiété, dépression, sommeil perdu : parents et médecins accusent les réseaux d’abîmer les '
                       '<strong>adolescents</strong>. En 2026, un jury de Los Angeles juge Meta et YouTube '
                       '<strong>négligents</strong> : on leur reproche la conception de leurs applications, pas les messages '
                       'publiés. Les États votent des lois sur l’<strong>âge minimum</strong>.'),
             'legende': ('Los Angeles, 30 avril 2014 : le palais de justice Stanley Mosk, siège de la Cour supérieure du '
                         'comté, la juridiction qui a jugé Meta et YouTube.'),
             'credit': 'Photo : Visitor7, CC BY-SA 3.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Adultes qui utilisent chaque plateforme (en %, 2025)', 'grand': '84 %',
             'barres': [('YouTube', '84', 84, 'r'), ('Facebook', '71', 71, 'e'), ('Instagram', '50', 50, 'e'),
                        ('TikTok', '37', 37, 'e')],
             'texte': ('<strong>YouTube</strong> touche presque tout le pays ; TikTok, arrivé tard, conquiert surtout les '
                       '<strong>jeunes</strong>.')},
            {'etiquette': 'Adolescents de 13 à 17 ans qui s’y connectent chaque jour (en %, 2025)', 'grand': '61 %',
             'barres': [('TikTok', '61', 61, 'r'), ('Instagram', '55', 55, 'e'), ('Snapchat', '46', 46, 'e'),
                        ('Facebook', '20', 20, 'e')],
             'texte': ('Environ <strong>un adolescent sur cinq</strong> dit être sur TikTok ou YouTube « presque en '
                       '<strong>permanence</strong> ».')},
            {'etiquette': 'Adolescents qui utilisent Facebook (en %)', 'grand': '31 %',
             'barres': [('2014-2015', '71', 71, 'e'), ('2025', '31', 31, 'r')],
             'texte': ('Facebook est devenu le réseau des <strong>parents</strong> : les jeunes sont partis vers les '
                       '<strong>vidéos</strong> courtes.')},
            {'etiquette': 'Parts du nouveau TikTok américain (en %, 2026)', 'grand': '19,9 %',
             'barres': [('ByteDance', '19,9', 19.9, 'r'), ('Oracle', '15', 15, 'e'), ('Silver Lake', '15', 15, 'e'),
                        ('MGX', '15', 15, 'e')],
             'texte': ('Le groupe chinois reste le <strong>premier actionnaire</strong>, mais sous le seuil de '
                       '<strong>20 %</strong> fixé par la loi.')},
        ],
        'dates_s': 'la plus récente en premier : quand Washington encadre les réseaux, et quand ils s’imposent',
        'sens': {'v': '▲ Washington encadre', 'r': '▼ Les plateformes s’imposent'},
        'dates': [
            {'date': '24 oct. 2023', 'sens': 'v', 'titre': '41 États attaquent Meta',
             'texte': ('Ils l’accusent d’avoir rendu Instagram et Facebook <strong>addictifs</strong> pour les mineurs.')},
            {'date': '18 mai 2023', 'sens': 'r', 'titre': 'La Cour suprême épargne la section 230',
             'texte': ('Saisie dans une affaire de terrorisme contre Google, elle refuse de <strong>restreindre</strong> '
                       'l’immunité des plateformes.')},
            {'date': '27 oct. 2022', 'sens': 'r', 'titre': 'Elon Musk achète Twitter',
             'texte': ('Le milliardaire paie <strong>44 milliards</strong> de dollars et allège la modération.')},
            {'date': '4 févr. 2004', 'sens': 'r', 'titre': 'Facebook naît à Harvard',
             'texte': ('Mark Zuckerberg lance un annuaire en ligne pour les <strong>étudiants</strong>, ouvert à tous en '
                       '2006.')},
            {'date': '21 oct. 1998', 'sens': 'v', 'titre': 'Une loi protège les moins de 13 ans',
             'texte': ('Il faut l’accord des <strong>parents</strong> pour collecter leurs données : d’où l’âge minimum de '
                       '13 ans.')},
        ],
        'article_resume': ('Le 26 août 2026, en plein procès, Meta accepte de verser jusqu’à <strong>17 milliards</strong> '
                           'de dollars aux États qui l’accusaient d’avoir rendu ses applications <strong>addictives</strong> '
                           'pour les mineurs.'),
        'sources': [
            {'date': '14 oct. 2026',
             'texte': ('La <strong>Floride</strong> peut appliquer sa loi : pas de compte avant <strong>14 ans</strong>, '
                       'l’accord des parents à 14 et 15 ans.')},
            {'date': '25 mars 2026',
             'texte': ('Un jury juge Meta et YouTube <strong>négligents</strong>, Meta étant responsable à '
                       '<strong>70 %</strong>.')},
            {'date': '22 janv. 2026',
             'texte': ('TikTok passe sous le contrôle d’<strong>investisseurs américains</strong> ; ByteDance garde '
                       '<strong>19,9 %</strong>.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 39 · 5-minute read',
        'maj': '11 December 2026',
        'titre_h1': 'Social media<br>in America',
        'h1_taille': 68,
        'intro': ('Facebook, Instagram, YouTube, X or TikTok: <strong>social media</strong> have become the place where '
                  'Americans get their news, argue and campaign, and where teenagers spend hours every day. Almost all of '
                  'them were born in the United States. Are they a wonderful space of <strong>freedom</strong> that gives '
                  'everyone a voice, or a machine for capturing <strong>attention</strong> that harms the young and '
                  'democracy?'),
        'citation': ('“I’m here today because I believe Facebook’s products harm children, stoke division and weaken our '
                     '<span style="white-space:nowrap">democracy.”</span>'),
        'citation_src': 'Frances Haugen, former Facebook employee, before the Senate, 5 October 2021',
        'heros_alt': 'A hand holding an iPhone open on its app library: Instagram, TikTok, Snapchat, YouTube, Netflix',
        'heros_legende': 'May 2022: a phone open on its apps, with Instagram, TikTok, Snapchat and YouTube at the top.',
        'heros_credit': 'Photo: Theresepersonne, CC BY-SA 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1996', 'repere': 'Section 230 is born',
             'titre': 'Platforms are not liable for what their users post.',
             'texte': ('A 1996 law says that a website is not the <strong>publisher</strong> of its users’ posts: it cannot '
                       'be sued over them. It also allows it to <strong>moderate</strong> without losing that protection. '
                       'This <strong>immunity</strong> made the rise of social media possible, and everyone wants to reform '
                       'it, each for opposite reasons.'),
             'legende': ('Washington, 1 March 1996: Bill Clinton presents the V-chip, required by the telecommunications law '
                         'that also contains Section 230.'),
             'credit': 'Photo: United States federal government, public domain, via Wikimedia Commons'},
            {'annee': '2006', 'repere': 'Facebook’s News Feed',
             'titre': 'Social media are designed to capture as much attention as possible.',
             'texte': ('The longer users stay, the more the platform earns: this is the <strong>attention '
                       'economy</strong>. An endless feed, notifications, videos that play one after another: everything '
                       'pushes people to come back. An <strong>algorithm</strong> picks what each user sees, promoting what '
                       'makes people <strong>react</strong>, outrage as much as emotion.'),
             'legende': 'February 2012: a teenage girl types a message on the phone resting on her lap.',
             'credit': 'Photo: Summer Skyes 11, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2021', 'repere': '8 Jan · Trump banned from Twitter',
             'titre': 'Social media have become the political arena, and their owners the referees.',
             'texte': ('Donald Trump governed by <strong>tweet</strong> and spoke straight to his voters, bypassing '
                       'journalists. In 2021, Twitter and Facebook <strong>suspended</strong> his account: a private company '
                       'silenced a president. He founded his own network and returned to Twitter in late 2022: the rules '
                       'depend on who <strong>owns</strong> the platform.'),
             'legende': ('San Francisco, 6 March 2015: Twitter’s headquarters at 1355 Market Street. The network has been '
                         'called X since 2023.'),
             'credit': 'Photo: Runner1928, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2024', 'repere': '24 April · The TikTok law',
             'titre': 'Social media are also a matter of national security.',
             'texte': ('TikTok belongs to the Chinese group <strong>ByteDance</strong>: Washington fears that Beijing could '
                       'reach Americans’ data or steer what they see. In 2024, Congress passed, with both parties, a law '
                       'forcing it to <strong>sell</strong> or be banned. The Supreme Court upheld it, and in 2026 TikTok '
                       'came under the control of <strong>American investors</strong>.'),
             'legende': 'Culver City, California, 26 June 2024: the building that housed TikTok’s American headquarters.',
             'credit': 'Photo: Coolcaesar, CC BY 4.0, via Wikimedia Commons'},
            {'annee': '2026', 'repere': '25 March · Meta and YouTube on trial',
             'titre': 'Young people’s health has put social media on trial.',
             'texte': ('Anxiety, depression, lost sleep: parents and doctors accuse social media of harming '
                       '<strong>teenagers</strong>. In 2026, a Los Angeles jury found Meta and YouTube '
                       '<strong>negligent</strong>: the charge was the design of their apps, not the posts on them. States '
                       'are passing laws on a <strong>minimum age</strong>.'),
             'legende': ('Los Angeles, 30 April 2014: the Stanley Mosk Courthouse, home of the county Superior Court, the court '
                         'that tried Meta and YouTube.'),
             'credit': 'Photo: Visitor7, CC BY-SA 3.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Adults who use each platform (%, 2025)', 'grand': '84%',
             'barres': [('YouTube', '84', 84, 'r'), ('Facebook', '71', 71, 'e'), ('Instagram', '50', 50, 'e'),
                        ('TikTok', '37', 37, 'e')],
             'texte': ('<strong>YouTube</strong> reaches almost the whole country; TikTok, a latecomer, mostly wins over the '
                       '<strong>young</strong>.')},
            {'etiquette': 'Teens aged 13 to 17 who use it every day (%, 2025)', 'grand': '61%',
             'barres': [('TikTok', '61', 61, 'r'), ('Instagram', '55', 55, 'e'), ('Snapchat', '46', 46, 'e'),
                        ('Facebook', '20', 20, 'e')],
             'texte': ('About <strong>one teen in five</strong> says they are on TikTok or YouTube “almost '
                       '<strong>constantly</strong>”.')},
            {'etiquette': 'Teens who use Facebook (%)', 'grand': '31%',
             'barres': [('2014-2015', '71', 71, 'e'), ('2025', '31', 31, 'r')],
             'texte': ('Facebook has become the network of <strong>parents</strong>: the young have moved to short '
                       '<strong>videos</strong>.')},
            {'etiquette': 'Stakes in the new American TikTok (%, 2026)', 'grand': '19.9%',
             'barres': [('ByteDance', '19.9', 19.9, 'r'), ('Oracle', '15', 15, 'e'), ('Silver Lake', '15', 15, 'e'),
                        ('MGX', '15', 15, 'e')],
             'texte': ('The Chinese group remains the <strong>largest shareholder</strong>, but below the '
                       '<strong>20%</strong> cap set by the law.')},
        ],
        'dates_s': 'most recent first: when Washington reins social media in, and when they win out',
        'sens': {'v': '▲ Washington reins them in', 'r': '▼ The platforms win out'},
        'dates': [
            {'date': '24 Oct 2023', 'sens': 'v', 'titre': '41 states sue Meta',
             'texte': ('They accuse it of making Instagram and Facebook <strong>addictive</strong> for minors.')},
            {'date': '18 May 2023', 'sens': 'r', 'titre': 'The Supreme Court spares Section 230',
             'texte': ('In a terrorism case against Google, it declines to <strong>narrow</strong> the platforms’ '
                       'immunity.')},
            {'date': '27 Oct 2022', 'sens': 'r', 'titre': 'Elon Musk buys Twitter',
             'texte': ('The billionaire pays <strong>$44 billion</strong> and loosens moderation.')},
            {'date': '4 Feb 2004', 'sens': 'r', 'titre': 'Facebook is born at Harvard',
             'texte': ('Mark Zuckerberg launches an online directory for <strong>students</strong>, opened to everyone in '
                       '2006.')},
            {'date': '21 Oct 1998', 'sens': 'v', 'titre': 'A law protects under-13s',
             'texte': ('Collecting their data requires <strong>parental</strong> consent: hence the minimum age of 13.')},
        ],
        'article_resume': ('On 26 August 2026, in the middle of a trial, Meta agreed to pay up to <strong>$17 '
                           'billion</strong> to the states that accused it of making its apps <strong>addictive</strong> for '
                           'minors.'),
        'sources': [
            {'date': '14 Oct 2026',
             'texte': ('<strong>Florida</strong> may enforce its law: no account before <strong>14</strong>, parental '
                       'consent at 14 and 15.')},
            {'date': '25 Mar 2026',
             'texte': ('A jury finds Meta and YouTube <strong>negligent</strong>, with Meta <strong>70%</strong> '
                       'responsible.')},
            {'date': '22 Jan 2026',
             'texte': ('TikTok comes under the control of <strong>American investors</strong>; ByteDance keeps '
                       '<strong>19.9%</strong>.')},
        ],
    },
}
