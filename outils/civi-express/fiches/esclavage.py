"""Fiche express États-Unis n° 02 : L'esclavage et la guerre de Sécession (décembre 2026).

Version française seulement, à faire valider sur la toile « Civi anglophone · fiches des États-Unis »
avant l'anglais et la page du site (TEXTE['en'] à écrire ensuite, images à enregistrer dans
`deuxieme_annee/langues/anglais/etats-unis/images/esclavage-*.webp`).

Faits vérifiés le 6 décembre 2026 (recherche web) :
- Recensement de 1860 : 3 953 760 esclaves sur 31 443 321 habitants (12,6 %) ; 1790 : 694 280.
- Coton : 61 % de la valeur des exportations américaines à la veille de la guerre (S. Beckert, Empire of Cotton ;
  American Yawp : « plus de 60 % »).
- Morts : 620 000 (estimation classique), 750 000 (J. David Hacker, Civil War History, 2011) ;
  Seconde Guerre mondiale : 405 399 morts américains.
- Soldats noirs : environ 179 000 dans l'armée de l'Union (10 %), près de 40 000 morts (National Archives).
- Lincoln, discours de Springfield, 16 juin 1858 ; Stephens, discours de la « pierre angulaire », Savannah,
  21 mars 1861.
- AP, 4 décembre 2026 : la Commission des beaux-arts approuve le retour du mémorial confédéré à Arlington
  (retiré en 2023, réinstallation prévue en 2027 sous le nom du sculpteur Moses Ezekiel).
- 18 juin 2026 : la cour d'appel du 3e circuit annule l'injonction de février et autorise le Service des parcs
  nationaux à remplacer l'exposition sur l'esclavage de la President's House (Philadelphie).
- 25 octobre 2025 (WTOP) : la statue d'Albert Pike, abattue le 19 juin 2020, est réinstallée à Washington.
- Cour suprême, Trump v. Barbara, 30 juin 2026 (6 voix contre 3) : le décret sur le droit du sol viole le
  14e amendement.
"""

FICHE = {
    'slug': 'l-esclavage-et-la-guerre-de-secession',
    'surligne': 'rgba(40,100,170,.22)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'L’esclavage et la guerre de Sécession',
             'titre_fr': 'L’esclavage et la guerre de Sécession · Civilisation anglophone',
             'titre_en': 'Slavery and the Civil War · Civilisation anglophone',
             'description': ('Fiche express sur l’esclavage et la guerre de Sécession : économie du coton, extension vers l’Ouest, '
                             'sécession du Sud, émancipation, mémoire de la guerre. En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 30%'},
    'idees': [
        {'img': 'edisto', 'cadre': '40% 60%'},
        {'img': 'carte', 'cadre': '50% 55%'},
        {'img': 'sumter', 'cadre': '55% 50%'},
        {'img': 'usct', 'cadre': '50% 60%'},
        {'img': 'arlington', 'cadre': '50% 45%'},
    ],
    'images': {
        'heros': 'images/esclavage-lincoln.webp',
        'edisto': 'images/esclavage-edisto.webp',
        'carte': 'images/esclavage-carte-1856.webp',
        'sumter': 'images/esclavage-fort-sumter.webp',
        'usct': 'images/esclavage-usct.webp',
        'arlington': 'images/esclavage-arlington.webp',
        'article': '../../../../actualites/en/images/trump-birthright-citizenship-2026.webp',
    },
    'mots': [
        ('slavery', 'l’esclavage'),
        ('an enslaved person', 'une personne réduite en esclavage'),
        ('a plantation', 'une plantation'),
        ('an abolitionist', 'un abolitionniste'),
        ('to secede', 'faire sécession'),
        ('the Confederacy', 'la Confédération (le Sud)'),
        ('the Union', 'l’Union (le Nord)'),
        ('the Emancipation Proclamation', 'la proclamation d’émancipation'),
        ('Reconstruction', 'la Reconstruction (1865-1877)'),
        ('the Lost Cause', 'la « Cause perdue »'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/trump-birthright-citizenship-2026.html',
        'img': 'article',
        'alt': 'Donald Trump dans le Bureau ovale',
        'meta': 'États-Unis · août 2026',
        'titre': 'Citoyenneté par naissance : Trump signe de nouvelles mesures pour restreindre le birthright citizenship',
    },
    'sources': [
        {'org': 'Associated Press', 'fond': '#e6edf9', 'coul': '#1f4e96',
         'liens': [('https://wsbtv.com/news/national/fine-arts-commission/CYSW527544ZGTLXSAXFX6JFEQE',
                    'AP : Fine Arts Commission backs returning Confederate Memorial to Arlington'),
                   ('https://youtu.be/IKbJgU3Cd3o', '▶ NBC4 Washington : Plans advance to return Confederate memorial to Arlington')]},
        {'org': 'WHYY', 'fond': '#fdeedd', 'coul': '#9a4a08',
         'liens': [('https://whyy.org/articles/philadelphia-presidents-house-court-ruling-replace-exhibit-trump/',
                    'WHYY : Trump administration wins appeal in President’s House slavery exhibit case'),
                   ('https://youtu.be/QjJ9aKJ8LX8', '▶ CBS Philadelphia : Trump administration can replace slavery exhibit')]},
        {'org': 'WTOP', 'fond': '#e4f1e6', 'coul': '#2a6b39',
         'liens': [('https://wtop.com/dc/2025/10/dcs-only-outdoor-statue-of-a-confederate-general-is-back-in-a-judiciary-square-park/',
                    'WTOP : DC’s only outdoor statue of a Confederate general is back'),
                   ('https://youtu.be/8S8zmCf3xtE', '▶ WUSA9 : Statue of Confederate general Albert Pike is standing once again')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 02 · à lire en 5 minutes',
        'maj': '6 décembre 2026',
        'titre_h1': 'L’esclavage et la<br>guerre de Sécession',
        'intro': ('De <strong>1619</strong>, quand les premiers Africains sont débarqués en Virginie, à <strong>1865</strong>, l’esclavage '
                  'façonne les États-Unis : il enrichit le Sud et coupe le pays en deux, jusqu’à la <strong>guerre de Sécession</strong>, '
                  'la plus meurtrière de son histoire. La victoire du Nord abolit l’esclavage sans régler la <strong>question raciale</strong>, '
                  'et le souvenir de cette guerre divise encore les Américains.'),
        'citation': '« Une maison divisée contre elle-même ne peut pas <span style="white-space:nowrap">tenir debout. »</span>',
        'citation_src': ('Abraham Lincoln, discours de Springfield (Illinois), 16 juin 1858 '
                         '(« A house divided against itself cannot stand », traduit)'),
        'heros_alt': 'Portrait photographique d’Abraham Lincoln en 1863',
        'heros_legende': '8 novembre 1863 : Abraham Lincoln photographié par Alexander Gardner à Washington, onze jours avant le discours de Gettysburg.',
        'heros_credit': 'Photo : Alexander Gardner, Bibliothèque du Congrès, domaine public',
        'idees': [
            {'annee': '1793', 'repere': 'L’égreneuse à coton',
             'titre': 'L’esclavage n’est pas un archaïsme : il fait la richesse du pays.',
             'texte': ('Avec l’égreneuse inventée en 1793, le <strong>coton</strong> cultivé par des esclaves gagne tout le Sud et devient la '
                       '<strong>première exportation</strong> des États-Unis. Il profite aussi aux banques du Nord et aux filatures anglaises : '
                       'l’esclavage est un <strong>système économique</strong> moderne, au cœur de la croissance américaine.'),
             'legende': ('Edisto Island (Caroline du Sud), mai 1862 : sur la plantation Hopkinson, passée sous le contrôle de l’armée du Nord, '
                         'd’anciens esclaves plantent des patates douces.'),
             'credit': 'Photo : Henry P. Moore, Bibliothèque du Congrès, domaine public'},
            {'annee': '1857', 'repere': '6 mars · arrêt Dred Scott',
             'titre': 'Le pays se déchire sur l’extension de l’esclavage vers l’Ouest.',
             'texte': ('Chaque nouveau territoire pose la même question : sera-t-il <strong>libre ou esclavagiste</strong> ? Les compromis ne font '
                       'que repousser la crise. En 1857, la Cour suprême juge qu’un Noir ne peut pas être <strong>citoyen</strong> et que le '
                       'Congrès ne peut pas interdire l’esclavage dans les territoires : le Nord y voit une <strong>menace pour sa liberté</strong>.'),
             'legende': ('1856 : la carte politique de Reynolds oppose les États libres (en rouge), les États esclavagistes (en gris) et les '
                         'territoires de l’Ouest désormais ouverts à l’esclavage (en vert).'),
             'credit': 'Carte : William C. Reynolds et J. C. Jones, Bibliothèque du Congrès, domaine public'},
            {'annee': '1861', 'repere': '12 avr. · Fort Sumter',
             'titre': 'Le Sud fait sécession pour défendre l’esclavage, pas les « droits des États ».',
             'texte': ('Après l’élection de Lincoln, hostile à l’extension de l’esclavage, <strong>onze États</strong> du Sud quittent l’Union '
                       'et forment la <strong>Confédération</strong>. Son vice-président fait de l’esclavage sa « <strong>pierre angulaire</strong> ». '
                       'La « Cause perdue », qui parle d’une guerre pour la liberté des États, est une <strong>réécriture</strong> d’après-guerre.'),
             'legende': ('12 avril 1861 : les canons confédérés bombardent Fort Sumter, dans le port de Charleston, premier combat de la guerre '
                         '(lithographie de Currier & Ives, 1861).'),
             'credit': 'Domaine public'},
            {'annee': '1863', 'repere': '1er janv. · l’émancipation',
             'titre': 'La guerre pour sauver l’Union devient une guerre pour la liberté.',
             'texte': ('Lincoln veut d’abord <strong>sauver l’Union</strong>, pas abolir l’esclavage. Mais le 1er janvier 1863, sa '
                       '<strong>proclamation d’émancipation</strong> libère les esclaves des États rebelles et ouvre l’armée aux '
                       '<strong>soldats noirs</strong>. Deux ans plus tard, le <strong>13e amendement</strong> abolit l’esclavage dans tout le pays.'),
             'legende': ('Fort Lincoln (Washington), entre 1863 et 1866 : la compagnie E du 4e régiment d’infanterie de couleur de l’armée '
                         'du Nord.'),
             'credit': 'Photo : William Morris Smith, Bibliothèque du Congrès, domaine public'},
            {'annee': '2023', 'repere': '20 déc. · Arlington',
             'titre': 'Plus de 160 ans après, la mémoire de la guerre divise toujours.',
             'texte': ('Après le massacre de Charleston en 2015 et la mort de George Floyd en 2020, de nombreux <strong>monuments confédérés</strong> '
                       'sont retirés. Le second mandat de Trump inverse le mouvement : des bases militaires retrouvent leurs '
                       '<strong>anciens noms</strong>, des statues reviennent. Se souvenir, c’est choisir entre <strong>réconciliation</strong> '
                       'et <strong>vérité sur l’esclavage</strong>.'),
             'legende': ('20 décembre 2023 : au cimetière national d’Arlington, des ouvriers démontent le mémorial confédéré, que l’armée '
                         'prévoit de réinstaller en 2027.'),
             'credit': 'Photo : Elizabeth Fraser, Arlington National Cemetery, domaine public'},
        ],
        'chiffres': [
            {'etiquette': 'Esclaves recensés aux États-Unis en 1860', 'grand': '3 953 760', 'taille': 44,
             'barres': [('1790', '0,7 M', 694280, 'e'), ('1860', '3,95 M', 3953760, 'r')],
             'texte': ('Malgré l’interdiction de la <strong>traite</strong> en 1808, leur nombre est <strong>multiplié par près de six</strong> '
                       'en soixante-dix ans : un habitant sur huit est esclave en 1860.')},
            {'etiquette': 'Part du coton dans les exportations, 1860', 'grand': '61 %',
             'barres': [('Coton', '61 %', 61, 'r'), ('Tout le reste', '39 %', 39, 'e')],
             'texte': ('D’où la certitude des sudistes que le monde ne pourra pas <strong>se passer de leur coton</strong> : c’est la doctrine '
                       'du « <strong>roi Coton</strong> ».')},
            {'etiquette': 'Morts de la guerre de Sécession', 'grand': '750 000',
             'barres': [('Estimation classique', '620 000', 620000, 'e'), ('Estimation de 2011', '750 000', 750000, 'r'),
                        ('Seconde Guerre mondiale', '405 000', 405000, 'c')],
             'texte': ('La guerre <strong>la plus meurtrière</strong> de l’histoire américaine : plus de morts qu’en 1941-1945, dans un pays '
                       '<strong>quatre fois moins peuplé</strong>.')},
            {'etiquette': 'Soldats noirs dans l’armée du Nord', 'grand': '179 000',
             'barres': [('Soldats noirs', '10 %', 10, 'r'), ('Autres soldats', '90 %', 90, 'e')],
             'texte': ('Souvent d’anciens esclaves, ils se battent pour la <strong>liberté de leur peuple</strong> et pour leur place de '
                       '<strong>citoyens</strong>. Près de 40 000 meurent au combat ou de maladie.')},
        ],
        'dates_s': 'la plus récente en premier : de la division du pays à l’abolition',
        'sens': {'v': '▲ Vers la liberté', 'r': '▼ Le pays se divise'},
        'dates': [
            {'date': '6 déc. 1865', 'sens': 'v', 'titre': 'Le 13e amendement abolit l’esclavage',
             'texte': ('Ratifié par les trois quarts des États, il <strong>interdit l’esclavage</strong> dans tout le pays. Quatre millions de '
                       'personnes sont libres, mais <strong>sans terre</strong> ni droits garantis.')},
            {'date': '9 avr. 1865', 'sens': 'v', 'titre': 'La reddition de Lee à Appomattox',
             'texte': ('En Virginie, le général sudiste Lee se rend au général Grant : la <strong>Confédération s’effondre</strong>. Cinq jours '
                       'plus tard, Lincoln est <strong>assassiné</strong> à Washington.')},
            {'date': '19 nov. 1863', 'sens': 'v', 'titre': 'Le discours de Gettysburg',
             'texte': ('Sur un champ de bataille, Lincoln promet en quelques minutes une « <strong>nouvelle naissance de la liberté</strong> » : '
                       'la guerre devient le combat pour l’idéal d’<strong>égalité</strong> de 1776.')},
            {'date': '20 déc. 1860', 'sens': 'r', 'titre': 'La Caroline du Sud fait sécession',
             'texte': ('Six semaines après l’élection de Lincoln, elle est le <strong>premier État</strong> à quitter l’Union. Dix autres la '
                       'suivent et forment la <strong>Confédération</strong>.')},
            {'date': '6 mars 1820', 'sens': 'r', 'titre': 'Le compromis du Missouri',
             'texte': ('Le Missouri entre dans l’Union comme État esclavagiste, le Maine comme État libre, et l’esclavage est interdit '
                       '<strong>au nord d’une ligne</strong> : le pays est <strong>coupé en deux</strong>.')},
        ],
        'article_resume': ('Le <strong>14e amendement</strong>, voté après la guerre pour faire des anciens esclaves des <strong>citoyens</strong>, '
                           'protège toujours le droit du sol : la Cour suprême l’a rappelé le <strong>30 juin 2026</strong>.'),
        'sources': [
            {'date': '4 déc. 2026',
             'texte': ('La commission des beaux-arts approuve le <strong>retour du mémorial confédéré</strong> au cimetière d’Arlington, '
                       'retiré en 2023 : l’armée veut le réinstaller en <strong>2027</strong>.')},
            {'date': '18 juin 2026',
             'texte': ('Une cour d’appel fédérale autorise le gouvernement à <strong>remplacer les panneaux</strong> sur les '
                       '<strong>neuf esclaves de George Washington</strong> à Philadelphie, retirés en janvier par le service des parcs nationaux.')},
            {'date': '25 oct. 2025',
             'texte': ('Abattue par des manifestants le jour de <strong>Juneteenth 2020</strong>, la statue du général confédéré '
                       '<strong>Albert Pike</strong> est réinstallée à Washington.')},
        ],
    },
}
