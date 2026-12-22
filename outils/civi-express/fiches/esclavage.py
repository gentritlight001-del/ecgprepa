"""Fiche express États-Unis n° 02 : L'esclavage et la guerre de Sécession (décembre 2026).

Version française validée sur la toile le 6 décembre 2026, version anglaise écrite ensuite ; en ligne le 6 décembre 2026.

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

15 décembre 2026 : chaque idée est réécrite « comme un cours » (champ `cours`, maquette K) avec ses exemples en rouge
(`exm`) expliqués au survol (maquette R1, EXPL_FR / EXPL_EN) et cinq personnes en bleu (Brown, Lincoln, Stephens, Douglass,
Tubman ; portraits `esclavage-portrait-*.webp`). Dates écartées du cours (elles sont dans les 5 dates) : compromis du Missouri,
sécession de la Caroline du Sud, Gettysburg, Appomattox, 13e amendement. Chiffres écartés du cours (ils sont dans les 4
chiffres) : recensement de 1860, coton 61 %, morts, soldats noirs.
Vérifié le 15 décembre 2026 (recherche web) : discours de la « pierre angulaire » de Stephens, Savannah, 21 mars 1861
(Wikipédia, Encyclopedia Virginia, Teaching American History) ; déclaration du Mississippi adoptée le 9 janvier 1861,
« Our position is thoroughly identified with the institution of slavery, the greatest material interest of the world »
(NPS, Yale Avalon) ; 54e du Massachusetts : 10 $ par mois au lieu de 13 $ promis, solde refusée, y compris le complément de
l'État de novembre 1863, loi de juin 1864, solde versée en septembre 1864, environ dix-huit mois (Commonwealth Museum du
Massachusetts, New England Historical Society) ; Fort Monroe, Butler et les trois fugitifs Baker, Mallory et Townsend vers
le 23-24 mai 1861, « Contraband Decision » (NPS, Saturday Evening Post ; l'identification des trois hommes repose sur la
tradition orale) ; raid de la Combahee, 1er-2 juin 1863, colonel James Montgomery, plus de 700 personnes libérées (selon les
sources, de 700 à 800) (NMAAHC, History.com) ; Fort Bragg : Camp Bragg en 1918, Fort Bragg en 1922, Fort Liberty en juin
2023, retour le 10 février 2025 sous le nom du soldat Roland L. Bragg, Silver Star et Purple Heart de la bataille des
Ardennes (Army.mil, NPR) ; mémorial d'Arlington de Moses Ezekiel inauguré en 1914, Ezekiel enterré à son pied en 1921,
femme noire en « mammy » avec l'enfant d'un officier blanc et homme noir suivant son maître, retiré en 2023 sur
recommandation de la Naming Commission, retour prévu (Arlington National Cemetery, WJLA).
De mémoire (non revérifié en ligne, faits classiques) : égreneuse inventée en 1793 en Géorgie par Eli Whitney, diplômé de
Yale devenu précepteur, brevet de 1794 facile à contourner ; tabac qui épuise les sols de la Virginie et du Maryland ;
Nouvelle-Orléans premier marché d'esclaves du pays ; loi Kansas-Nebraska (1854, Stephen Douglas, souveraineté populaire),
pillage de Lawrence (21 mai 1856), meurtres de Pottawatomie (24-25 mai 1856) ; Dred Scott suivant un chirurgien militaire
en Illinois et dans le territoire du Wisconsin, procès de 1846, arrêt du président de la Cour Roger Taney (« no rights which
the white man was bound to respect » : propos sur l'opinion des fondateurs) ; Lincoln absent du bulletin dans dix États du
Sud, lettre à Horace Greeley du 22 août 1862, investiture du 4 mars 1861 ; déclaration du Texas de février 1861 ; Stephens
opposé à la sécession en 1860, mort en 1883 gouverneur de la Géorgie ; John Brown, Harpers Ferry du 16 au 18 octobre 1859,
repris par des troupes sous Robert E. Lee, pendu à Charles Town le 2 décembre 1859 ; Douglass né esclave dans le Maryland,
évadé en 1838, appel « Men of Color, to Arms! » du 2 mars 1863, fils Lewis et Charles dans le 54e, rencontre avec Lincoln en
août 1863 ; Tubman née vers 1822, morte en 1913 ; monuments confédérés surtout érigés entre 1890 et 1920 ; autres bases
renommées d'après des homonymes en 2025.
Portraits : Lincoln par Mathew Brady, février 1860 (domaine public, Commons « Abraham Lincoln 1860.jpg ») ; Stephens,
photographie de la collection Brady-Handy, NARA 528288 (domaine public) ; Douglass vers 1879, George Kendall Warren
(domaine public) ; Tubman, carte de visite de H. Seymour Squyer, vers 1868-1869 (domaine public, Commons « Harriet Tubman
c1868-69 (cropped).jpg ») ; John Brown, 1859, atelier de Martin M. Lawrence (domaine public, Commons « John Brown portrait,
1859-face crop.jpg »). Le portrait de Stephens est recadré à 400 px sur la vignette de 960 px : définition modeste.
"""

# Fiche refaite en « cours complet » le 22 décembre 2026, écrite à la main : voir outils/civi-express/cours/esclavage.py
REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py esclavage "
             "(ne pas régénérer l'ancienne version).")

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
        'p_brown': 'images/esclavage-portrait-brown.webp', 'p_lincoln': 'images/esclavage-portrait-lincoln.webp',
        'p_stephens': 'images/esclavage-portrait-stephens.webp', 'p_douglass': 'images/esclavage-portrait-douglass.webp',
        'p_tubman': 'images/esclavage-portrait-tubman.webp',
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
        'alt': 'Une manifestante brandit une pancarte « Birthright Citizenship » devant la Cour suprême',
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
        'hauteur_idees': 589,
        'ligne': 'États-Unis · Fiche 02 · à lire en 10 minutes',
        'maj': '15 décembre 2026',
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
    'en': {
        'hauteur_idees': 589,
        'ligne': 'United States · Fiche 02 · 10-minute read',
        'maj': '15 December 2026',
        'titre_h1': 'Slavery and<br>the Civil War',
        'intro': ('From <strong>1619</strong>, when the first Africans were landed in Virginia, to <strong>1865</strong>, slavery shaped '
                  'the United States: it made the South rich and split the country in two, until the <strong>Civil War</strong>, '
                  'the deadliest in its history. The North’s victory abolished slavery without settling the <strong>race question</strong>, '
                  'and the memory of that war still divides Americans.'),
        'citation': '“A house divided against itself cannot <span style="white-space:nowrap">stand.”</span>',
        'citation_src': 'Abraham Lincoln, speech in Springfield, Illinois, 16 June 1858',
        'heros_alt': 'Photographic portrait of Abraham Lincoln in 1863',
        'heros_legende': '8 November 1863: Abraham Lincoln photographed by Alexander Gardner in Washington, eleven days before the Gettysburg Address.',
        'heros_credit': 'Photo: Alexander Gardner, Library of Congress, public domain',
        'idees': [
            {'annee': '1793', 'repere': 'The cotton gin',
             'titre': 'Slavery was no relic of the past: it made the country rich.',
             'texte': ('With the gin invented in 1793, <strong>cotton</strong> grown by enslaved people spread across the South and became the '
                       'United States’ <strong>leading export</strong>. It also enriched Northern banks and English mills: slavery was a modern '
                       '<strong>economic system</strong>, at the heart of American growth.'),
             'legende': ('Edisto Island, South Carolina, May 1862: on the Hopkinson plantation, now under the control of the Union army, '
                         'formerly enslaved people plant sweet potatoes.'),
             'credit': 'Photo: Henry P. Moore, Library of Congress, public domain'},
            {'annee': '1857', 'repere': '6 March · Dred Scott ruling',
             'titre': 'The country was torn apart by the spread of slavery to the West.',
             'texte': ('Each new territory raised the same question: would it be <strong>free or slave</strong>? Compromises only put off the '
                       'crisis. In 1857, the Supreme Court ruled that a Black man could not be a <strong>citizen</strong> and that Congress '
                       'could not ban slavery in the territories: the North saw it as a <strong>threat to its own freedom</strong>.'),
             'legende': ('1856: Reynolds’s political map contrasts the free states (in red), the slave states (in grey) and the Western '
                         'territories now open to slavery (in green).'),
             'credit': 'Map: William C. Reynolds and J. C. Jones, Library of Congress, public domain'},
            {'annee': '1861', 'repere': '12 April · Fort Sumter',
             'titre': 'The South seceded to defend slavery, not “states’ rights”.',
             'texte': ('After the election of Lincoln, who opposed the spread of slavery, <strong>eleven states</strong> of the South left the '
                       'Union and formed the <strong>Confederacy</strong>. Its vice-president called slavery its “<strong>cornerstone</strong>”. '
                       'The “Lost Cause”, which speaks of a war for states’ freedom, is a post-war <strong>rewriting</strong>.'),
             'legende': ('12 April 1861: Confederate guns bombard Fort Sumter, in Charleston harbour, the first battle of the war '
                         '(lithograph by Currier & Ives, 1861).'),
             'credit': 'Public domain'},
            {'annee': '1863', 'repere': '1 Jan · Emancipation',
             'titre': 'The war to save the Union became a war for freedom.',
             'texte': ('At first Lincoln wanted to <strong>save the Union</strong>, not to abolish slavery. But on 1 January 1863, his '
                       '<strong>Emancipation Proclamation</strong> freed the slaves in the rebel states and opened the army to '
                       '<strong>Black soldiers</strong>. Two years later, the <strong>Thirteenth Amendment</strong> abolished slavery across the country.'),
             'legende': 'Fort Lincoln, Washington, between 1863 and 1866: Company E of the 4th U.S. Colored Infantry, Union army.',
             'credit': 'Photo: William Morris Smith, Library of Congress, public domain'},
            {'annee': '2023', 'repere': '20 Dec · Arlington',
             'titre': 'More than 160 years on, the memory of the war still divides.',
             'texte': ('After the Charleston church massacre in 2015 and the killing of George Floyd in 2020, many <strong>Confederate monuments</strong> '
                       'were taken down. Trump’s second term reversed the trend: military bases got back their <strong>old names</strong>, '
                       'statues returned. Remembering means choosing between <strong>reconciliation</strong> and '
                       '<strong>the truth about slavery</strong>.'),
             'legende': ('20 December 2023: at Arlington National Cemetery, workers take down the Confederate Memorial, which the army '
                         'plans to reinstall in 2027.'),
             'credit': 'Photo: Elizabeth Fraser, Arlington National Cemetery, public domain'},
        ],
        'chiffres': [
            {'etiquette': 'Enslaved people counted in the U.S. in 1860', 'grand': '3,953,760', 'taille': 44,
             'barres': [('1790', '0.7m', 694280, 'e'), ('1860', '3.95m', 3953760, 'r')],
             'texte': ('Despite the ban on the <strong>slave trade</strong> in 1808, their number was <strong>multiplied by almost six</strong> '
                       'in seventy years: one inhabitant in eight was enslaved in 1860.')},
            {'etiquette': 'Cotton’s share of exports, 1860', 'grand': '61%',
             'barres': [('Cotton', '61%', 61, 'r'), ('Everything else', '39%', 39, 'e')],
             'texte': ('Hence Southerners’ certainty that the world could not <strong>do without their cotton</strong>: the doctrine of '
                       '“<strong>King Cotton</strong>”.')},
            {'etiquette': 'Deaths in the Civil War', 'grand': '750,000',
             'barres': [('Traditional estimate', '620,000', 620000, 'e'), ('2011 estimate', '750,000', 750000, 'r'),
                        ('Second World War', '405,000', 405000, 'c')],
             'texte': ('The <strong>deadliest war</strong> in American history: more deaths than in 1941-1945, in a country '
                       '<strong>four times less populous</strong>.')},
            {'etiquette': 'Black soldiers in the Union army', 'grand': '179,000',
             'barres': [('Black soldiers', '10%', 10, 'r'), ('Other soldiers', '90%', 90, 'e')],
             'texte': ('Often formerly enslaved, they fought for the <strong>freedom of their people</strong> and for their place as '
                       '<strong>citizens</strong>. Nearly 40,000 died in battle or of disease.')},
        ],
        'dates_s': 'the most recent first: from a divided country to abolition',
        'sens': {'v': '▲ Towards freedom', 'r': '▼ The country divides'},
        'dates': [
            {'date': '6 Dec 1865', 'sens': 'v', 'titre': 'The Thirteenth Amendment abolishes slavery',
             'texte': ('Ratified by three quarters of the states, it <strong>bans slavery</strong> throughout the country. Four million people '
                       'are free, but <strong>without land</strong> or guaranteed rights.')},
            {'date': '9 Apr 1865', 'sens': 'v', 'titre': 'Lee surrenders at Appomattox',
             'texte': ('In Virginia, the Southern general Lee surrenders to General Grant: the <strong>Confederacy collapses</strong>. Five days '
                       'later, Lincoln is <strong>assassinated</strong> in Washington.')},
            {'date': '19 Nov 1863', 'sens': 'v', 'titre': 'The Gettysburg Address',
             'texte': ('On a battlefield, Lincoln promises in a few minutes “a <strong>new birth of freedom</strong>”: the war becomes the fight '
                       'for the ideal of <strong>equality</strong> of 1776.')},
            {'date': '20 Dec 1860', 'sens': 'r', 'titre': 'South Carolina secedes',
             'texte': ('Six weeks after Lincoln’s election, it becomes the <strong>first state</strong> to leave the Union. Ten others follow '
                       'and form the <strong>Confederacy</strong>.')},
            {'date': '6 Mar 1820', 'sens': 'r', 'titre': 'The Missouri Compromise',
             'texte': ('Missouri joins the Union as a slave state, Maine as a free state, and slavery is banned <strong>north of a line</strong>: '
                       'the country is <strong>cut in two</strong>.')},
        ],
        'article_resume': ('The <strong>Fourteenth Amendment</strong>, passed after the war to make formerly enslaved people '
                           '<strong>citizens</strong>, still protects birthright citizenship: the Supreme Court said so on <strong>30 June 2026</strong>.'),
        'sources': [
            {'date': '4 Dec 2026',
             'texte': ('The Commission of Fine Arts backs the <strong>return of the Confederate Memorial</strong> to Arlington National Cemetery, '
                       'removed in 2023: the army wants to reinstall it in <strong>2027</strong>.')},
            {'date': '18 June 2026',
             'texte': ('A federal appeals court allows the government to <strong>replace the panels</strong> on <strong>George Washington’s nine '
                       'enslaved people</strong> in Philadelphia, removed in January by the National Park Service.')},
            {'date': '25 Oct 2025',
             'texte': ('Pulled down by protesters on <strong>Juneteenth 2020</strong>, the statue of Confederate general <strong>Albert Pike</strong> '
                       'is reinstalled in Washington.')},
        ],
    },
}


# ---------------------------------------------------------------------------------------------------------------
# Idées écrites « comme un cours » (champ `cours`, maquette K) : deux paragraphes par idée.
COURS_FR = [
    ['À la fin du XVIIIe siècle, certains espèrent que l’esclavage s’éteindra de lui-même : le tabac, qui épuise les sols de la Virginie et du Maryland, rapporte de moins en moins. Tout change avec le <strong>coton</strong>. Celui du Sud profond pousse bien dans la chaleur, mais ses graines collent aux fibres et les trier à la main est interminable. Quand on sait le trier vite, les filatures de Grande-Bretagne et de Nouvelle-Angleterre en réclament toujours plus : le coton fait la <strong>fortune du Sud</strong>, mais aussi celle des banques et des armateurs du Nord.',
     'En 1793, <b class="exm">l’égreneuse d’Eli Whitney</b> règle le tri, mais pas la cueillette, qui reste manuelle : plus on plante, plus il faut de bras. Les planteurs de Virginie, dont les terres s’épuisent, vendent alors leurs esclaves à ceux du Sud profond. C’est <b class="exm">le commerce intérieur d’esclaves</b> : des centaines de milliers de personnes sont envoyées, à pied, en bateau ou enchaînées, vers l’Alabama, le Mississippi et la Louisiane.'],
    ['À chaque nouveau territoire de l’Ouest, il faut décider s’il sera libre ou esclavagiste, et chaque camp veut l’emporter au <strong>Sénat</strong>, où chaque État pèse autant. Le Sud craint d’y passer en minorité et de ne plus pouvoir <strong>protéger son système</strong>, le Nord refuse de le voir gagner du terrain. Chaque camp a donc intérêt à <strong>peupler</strong> les territoires de ses partisans. Les compromis successifs ne règlent rien : ils retardent seulement le moment du choix.',
     'Quand le Congrès laisse les colons du Kansas voter eux-mêmes, le territoire devient <b class="exm">le « Kansas sanglant »</b>, où des milices s’affrontent et où <b class="prs" data-p="brown">John Brown</b> passe à la violence. Un peu plus tard, <b class="exm">l’affaire Dred Scott</b> montre que les tribunaux ne calmeront pas non plus la querelle : un esclave demande sa liberté et la plus haute juridiction du pays lui répond non. Pour beaucoup de Nordistes, c’est la preuve que l’esclavage peut aller <strong>partout</strong>.'],
    ['La sécession n’est pas un coup de tête : le Sud a compris que l’esclavage cesse de progresser. <b class="prs" data-p="lincoln">Abraham Lincoln</b> a promis de ne pas y toucher là où il existe, seulement de l’empêcher de s’étendre. Il est pourtant élu sans que son nom figure sur le bulletin dans dix États du Sud. Pour les planteurs, cela suffit : si le pays peut choisir un président hostile, leur <strong>propriété</strong> n’est plus à l’abri.',
     'Les États qui partent le disent eux-mêmes. <b class="exm">La déclaration du Mississippi</b> qualifie l’esclavage de « plus grand intérêt matériel du monde », et d’autres États, comme le Texas, écrivent des textes semblables. En mars, <b class="prs" data-p="stephens">Alexander Stephens</b>, vice-président de la Confédération, fait de l’inégalité des races la base du nouveau pays. Dès avril, quelques coups de canon sur Fort Sumter suffisent à déclencher la guerre. L’argument des « <strong>droits des États</strong> » ne vient qu’après la défaite.'],
    ['Au début, la guerre n’est pas menée pour libérer les esclaves, et Lincoln avance avec prudence : il ne veut pas perdre les États esclavagistes restés dans l’Union. Mais les esclaves, eux, n’attendent pas la permission. Ils s’enfuient vers les lignes du Nord et l’armée doit décider quoi en faire. Peu à peu, il devient clair que l’esclavage <strong>fait tenir le Sud</strong> : libérer ses esclaves l’affaiblit et donne des soldats à l’Union.',
     'Tout commence à <b class="exm">Fort Monroe</b>, en Virginie, où un général refuse de rendre des fugitifs à leur maître. Le mouvement s’amplifie jusqu’à la proclamation d’émancipation, puis le Nord ouvre son armée aux Noirs. <b class="prs" data-p="douglass">Frederick Douglass</b> les appelle à s’engager, et <b class="prs" data-p="tubman">Harriet Tubman</b> guide les soldats dans les plantations. Mais l’égalité reste à conquérir : <b class="exm">le 54e du Massachusetts</b> refuse de toucher une solde inférieure à celle des Blancs. Les soldats noirs se battent pour la <strong>liberté</strong>, mais aussi pour leur place de <strong>citoyens</strong>.'],
    ['Quand la guerre s’achève, le Sud vaincu raconte une autre histoire : celle de la « <strong>Cause perdue</strong> », où il aurait défendu l’honneur et la liberté des États, et où l’esclavage aurait été doux. Ce récit s’installe dans les écoles, dans les livres et dans la pierre : la plupart des <strong>monuments confédérés</strong> sont élevés entre 1890 et 1920, bien après la guerre, par des associations qui veulent imposer cette version du passé. Ces statues racontent donc moins la guerre que l’époque qui les a dressées.',
     'Ce passé n’est pas réglé : chaque génération le rouvre. Le sort du <b class="exm">mémorial confédéré d’Arlington</b>, retiré puis bientôt réinstallé, en est le dernier épisode. Il en va de même pour <b class="exm">Fort Bragg</b>, une base de l’armée qui change de nom au gré des alternances. Pour les uns, il s’agit d’honorer les soldats du Sud et de ne pas « effacer l’histoire ». Pour les autres, on ne peut pas honorer des généraux qui ont fait la guerre pour <strong>défendre l’esclavage</strong>. Se souvenir, c’est <strong>choisir</strong> ce que l’on célèbre.'],
]

COURS_EN = [
    ['At the end of the eighteenth century, some hoped that slavery would die out on its own: tobacco, which exhausts the soil of Virginia and Maryland, was paying less and less. Everything changed with <strong>cotton</strong>. The cotton of the Deep South grows well in the heat, but its seeds cling to the fibres and sorting them by hand takes forever. Once it could be sorted quickly, the mills of Britain and New England demanded more and more: cotton made the <strong>fortune of the South</strong>, and also of Northern banks and shipowners.',
     'In 1793, <b class="exm">Eli Whitney’s cotton gin</b> solved the sorting, but not the picking, which stayed manual: the more was planted, the more hands were needed. Planters in Virginia, whose land was wearing out, sold their slaves to those of the Deep South. This was <b class="exm">the domestic slave trade</b>: hundreds of thousands of people were sent, on foot, by boat or in chains, to Alabama, Mississippi and Louisiana.'],
    ['With every new Western territory, it had to be decided whether it would be free or slave, and each side wanted to win in the <strong>Senate</strong>, where every state carries equal weight. The South feared ending up in the minority and no longer being able to <strong>protect its system</strong>; the North refused to see it gain ground. Each side therefore has an interest in <strong>filling</strong> the territories with its own supporters. Successive compromises settled nothing: they only delayed the moment of choice.',
     'When Congress let the settlers of Kansas vote for themselves, the territory became <b class="exm">“Bleeding Kansas”</b>, where militias clashed and <b class="prs" data-p="brown">John Brown</b> turned to violence. A little later, <b class="exm">the Dred Scott case</b> showed that the courts would not calm the quarrel either: an enslaved man asked for his freedom and the country’s highest court said no. For many Northerners, it was proof that slavery could go <strong>anywhere</strong>.'],
    ['Secession was no sudden whim: the South had understood that slavery was no longer advancing. <b class="prs" data-p="lincoln">Abraham Lincoln</b> had promised not to touch it where it existed, only to stop it spreading. Yet he was elected without his name even appearing on the ballot in ten Southern states. For the planters that was enough: if the country could choose a hostile president, their <strong>property</strong> was no longer safe.',
     'The states that left said so themselves. <b class="exm">Mississippi’s declaration</b> called slavery “the greatest material interest of the world”, and other states, such as Texas, wrote similar texts. In March, <b class="prs" data-p="stephens">Alexander Stephens</b>, vice-president of the Confederacy, made the inequality of the races the basis of the new country. In April, a few cannon shots at Fort Sumter were enough to start the war. The argument of “<strong>states’ rights</strong>” only came after defeat.'],
    ['At first, the war was not fought to free the slaves, and Lincoln moved carefully: he did not want to lose the slave states that had stayed in the Union. But the enslaved did not wait for permission. They fled to Northern lines and the army had to decide what to do with them. Gradually it became clear that slavery <strong>held the South together</strong>: freeing its slaves weakened it and gave soldiers to the Union.',
     'It all began at <b class="exm">Fort Monroe</b>, in Virginia, where a general refused to hand fugitives back to their master. The movement grew until the Emancipation Proclamation, then the North opened its army to Black men. <b class="prs" data-p="douglass">Frederick Douglass</b> called on them to enlist, and <b class="prs" data-p="tubman">Harriet Tubman</b> guided soldiers into the plantations. But equality still had to be won: <b class="exm">the 54th Massachusetts</b> refused to accept lower pay than white soldiers. Black soldiers fought for <strong>freedom</strong>, but also for their place as <strong>citizens</strong>.'],
    ['When the war ended, the defeated South told another story: that of the “<strong>Lost Cause</strong>”, in which it had defended honour and the freedom of the states, and slavery had been mild. This story took hold in schools, in books and in stone: most <strong>Confederate monuments</strong> were put up between 1890 and 1920, long after the war, by associations that wanted to impose this version of the past. These statues therefore say less about the war than about the era that raised them.',
     'This past is not settled: every generation reopens it. The fate of the <b class="exm">Confederate Memorial at Arlington</b>, removed and soon to be reinstalled, is the latest episode. So is <b class="exm">Fort Bragg</b>, an army base whose name changes with each change of government. For some, it is about honouring the soldiers of the South and not “erasing history”. For others, one cannot honour generals who fought a war to <strong>defend slavery</strong>. To remember is to <strong>choose</strong> what one celebrates.'],
]
for _ti, _c in zip(TEXTE['fr']['idees'], COURS_FR):
    _ti['cours'] = _c
for _ti, _c in zip(TEXTE['en']['idees'], COURS_EN):
    _ti['cours'] = _c


# Exemples expliqués (maquette R1) : une entrée par <b class="exm"> du cours, dans l'ordre.
def _e(quand, titre, visuel, recit, en):
    return {'quand': quand, 'titre': titre, 'visuel': visuel, 'recit': recit, 'en': en}

EXPL_FR = [
    [_e('Géorgie · 1793', 'L’égreneuse d’Eli Whitney',
        [('liste', 'Comment la machine trie le coton',
          ['Un cylindre à dents accroche les fibres du coton brut', 'Les graines, trop grosses, restent derrière la grille',
           'Une brosse décroche la fibre propre'], 1)],
        'Whitney est un jeune diplômé de Yale venu comme précepteur en Géorgie. Son brevet ne l’enrichit pas, car la machine est facile à copier. Ce sont les <b>planteurs</b> qui en profitent : en rendant chaque champ de coton plus rentable, elle rend aussi chaque esclave <b>plus précieux</b>. La machine a surtout fait exploser la demande de bras.',
        'Whitney’s cotton gin of 1793 did not replace slave labour: it made it far more profitable.'),
     _e('Virginie, Maryland et Sud profond · du début du XIXe siècle à 1860', 'Le commerce intérieur d’esclaves',
        [('echange', 'Haut-Sud (Virginie, Maryland)', 'Sud profond (Louisiane, Mississippi)',
          'des hommes, des femmes et des enfants vendus', 'le coton et l’argent des ventes')],
        'La Nouvelle-Orléans est le premier marché d’esclaves du pays, mais on vend aussi à Richmond. Les enchères <b>séparent les familles</b> : un enfant peut être vendu loin de ses parents, un mari loin de sa femme. La menace d’être « vendu dans le Sud profond » sert aussi à <b>discipliner</b> ceux qui restent. Quand la traite venue d’Afrique est interdite, ce commerce la remplace.',
        'The domestic slave trade tore families apart to feed the cotton boom of the Deep South.')],
    [_e('Kansas · 1854-1856', 'Le « Kansas sanglant »',
        [('frise', [('24-25 mai 1856', 'Brown et ses hommes tuent cinq colons favorables à l’esclavage, à Pottawatomie.', True),
                    ('21 mai 1856', 'Des partisans de l’esclavage pillent la ville abolitionniste de Lawrence.', False),
                    ('1854', 'La loi Kansas-Nebraska laisse les colons décider.', False)])],
        'La loi est voulue par le sénateur Stephen Douglas, qui compte sur la <b>souveraineté populaire</b> : que les colons choisissent. Mais chaque camp veut les faire pencher de son côté. Des Missouriens franchissent la frontière pour voter, des abolitionnistes arrivent du Nord avec des armes. Le Kansas a bientôt <b>deux gouvernements rivaux</b>, et la loi efface la ligne qui limitait jusque-là l’esclavage vers le nord.',
        'Bleeding Kansas showed that letting settlers vote on slavery produced violence, not compromise.'),
     _e('Saint-Louis et Washington · 1846-1857', 'L’affaire Dred Scott',
        [('duo', ('Ce que demande Scott', 'Être libre, car son maître l’a emmené vivre en territoire libre.'),
                 ('Ce que répond la Cour', 'Il n’est pas citoyen et ne peut pas plaider devant la justice fédérale.'))],
        'Dred Scott, esclave du Missouri, avait suivi son maître, un chirurgien militaire, en Illinois et dans le territoire du Wisconsin, où l’esclavage était interdit. Il porte plainte en <b>1846</b> et il lui faut onze ans pour arriver devant la Cour suprême. Son président, <b>Roger Taney</b>, écrit que du temps des fondateurs les Noirs étaient tenus pour des êtres « sans droits que l’homme blanc fût tenu de respecter ». Le Nord s’indigne : aucun Noir, libre ou non, ne peut être citoyen.',
        'The Dred Scott ruling of 1857 told Northerners that no free territory was safe from slavery.')],
    [_e('Jackson (Mississippi) · janvier 1861', 'La déclaration du Mississippi',
        [('duo', ('Ce que dit l’État en 1861', '« Notre position est tout entière liée à l’institution de l’esclavage, le plus grand intérêt matériel du monde. »'),
                 ('Ce qu’on dira ensuite', 'Que le Sud défendait seulement la liberté des États.'))],
        'Le texte est adopté le <b>9 janvier 1861</b>, le jour même où l’État quitte l’Union. Il énumère les griefs du Mississippi contre le Nord et <b>chacun renvoie à l’esclavage</b> : c’est l’esclavage, et non la liberté des États, qui motive le texte. Les autres États qui partent tiennent un discours semblable : leurs auteurs présentent eux-mêmes la sécession comme une <b>défense de l’esclavage</b>.',
        'Mississippi’s 1861 declaration shows that secession was openly justified by the defence of slavery.')],
    [_e('Virginie · mai 1861', 'Fort Monroe, la « forteresse de la liberté »',
        [('duo', ('Le propriétaire', 'Il réclame ses esclaves en invoquant la loi sur les esclaves fugitifs.'),
                 ('Le général Butler', 'Ils travaillent pour l’ennemi : ce sont des « contrebandes de guerre », il les garde.'))],
        'Trois hommes, <b>Frank Baker, Shepard Mallory et James Townsend</b>, s’enfuient de l’autre côté de la baie et se présentent au fort, resté aux mains de l’Union en pleine Virginie sécessionniste. Le général Benjamin Butler, avocat de formation, refuse de les rendre. Des centaines de familles suivent, et le mot <b>contraband</b> désigne désormais les fugitifs. Le fort gagne son surnom, et l’armée du Nord prend l’habitude de ne plus rendre personne.',
        'At Fort Monroe in 1861, Union officers began treating fleeing slaves as enemy resources, the first step towards emancipation.'),
     _e('Massachusetts · 1863-1864', 'La solde du 54e du Massachusetts',
        [('chiffres', [('10 $', 'par mois pour un soldat noir', False), ('13 $', 'par mois pour un soldat blanc', False),
                       ('18 mois', 'sans solde, par refus de l’inégalité', True)])],
        'C’est le <b>premier régiment noir</b> levé dans le Nord. Le gouverneur voulait combler l’écart avec l’argent de l’État, mais les hommes refusent : ils veulent l’égalité, pas la charité. Leurs familles manquent d’argent pendant des mois. En <b>juin 1864</b>, le Congrès finit par voter l’égalité de la solde, et le régiment est payé en septembre.',
        'The 54th Massachusetts’ refusal of unequal pay showed that Black soldiers fought for equal citizenship, not only for freedom.')],
    [_e('Cimetière national d’Arlington · 1914-2027', 'Le mémorial confédéré d’Arlington',
        [('frise', [('2027', 'Retour prévu du mémorial, sur son ancien socle.', True),
                    ('Décembre 2023', 'L’armée le démonte, sur la recommandation d’une commission du Congrès.', False),
                    ('1914', 'Inauguration du mémorial.', False)])],
        'Son sculpteur, <b>Moses Ezekiel</b>, est un ancien soldat confédéré, enterré à son pied en 1921. Parmi les figures de bronze, une femme noire tient l’enfant d’un officier blanc et un homme noir suit son maître à la guerre : l’image de l’<b>esclave fidèle</b> chère à la Cause perdue. La commission jugeait ce décor impossible à garder dans un cimetière national. Le monument rejoindra la section 16, près de la tombe du sculpteur.',
        'The Arlington memorial, with its images of loyal slaves, shows how the Lost Cause myth was carved into stone.'),
     _e('Caroline du Nord · 2023-2025', 'Fort Bragg, une base qui change de nom',
        [('frise', [('Février 2025', 'Le ministre de la Défense rend à la base le nom de Fort Bragg.', True),
                    ('Juin 2023', 'Elle devient Fort Liberty, après la commission du Congrès.', False),
                    ('1918', 'Elle s’appelle Camp Bragg, d’après un général confédéré.', False)])],
        'Pour contourner la loi qui interdit les noms confédérés, le ministre dédie la base à un <b>autre Bragg</b>, Roland L. Bragg, simple soldat décoré de la Silver Star pendant la bataille des Ardennes. Le nom revient, mais pas le général. Les opposants y voient un <b>habillage</b> et les partisans un hommage à un vrai héros. Plusieurs autres bases ont suivi la même voie.',
        'By restoring the name Fort Bragg for a different Bragg, the Pentagon kept the name but changed the man it honours.')],
]
for _ti, _ex in zip(TEXTE['fr']['idees'], EXPL_FR):
    _ti['expl'] = _ex

TEXTE['fr']['personnes'] = {
    'brown': {'nom': 'John Brown', 'role': 'Abolitionniste · 1800-1859', 'img': 'p_brown', 'cadre': '50% 35%',
              'visuel': [('frise', [('2 décembre 1859', 'Il est pendu à Charles Town.', True),
                                    ('16 octobre 1859', 'Il s’empare de l’arsenal fédéral de Harpers Ferry.', False)])],
              'recit': 'Il est convaincu que seule la <b>violence</b> abattra l’esclavage. Après le Kansas, il veut armer les esclaves : ses hommes prennent l’arsenal de Harpers Ferry, en Virginie, mais sont écrasés en deux jours par des soldats que commande Robert E. Lee. Son procès et sa pendaison font de lui un <b>martyr</b> pour le Nord, et pour le Sud la preuve que le Nord veut un soulèvement d’esclaves.',
              'en': 'John Brown’s raid on Harpers Ferry convinced Southerners that the North wanted a slave uprising.'},
    'lincoln': {'nom': 'Abraham Lincoln', 'role': 'Président des États-Unis · 1861-1865', 'img': 'p_lincoln', 'cadre': '50% 30%',
                'visuel': [('duo', ('Sa promesse de 1861', 'Empêcher l’esclavage de s’étendre, sans y toucher là où il existe.'),
                                   ('Son but en 1862', '« Si je pouvais sauver l’Union sans libérer aucun esclave, je le ferais. »'))],
                'recit': 'Candidat du <b>Parti républicain</b>, né pour s’opposer à l’extension de l’esclavage, il juge l’institution injuste mais place d’abord l’<b>Union</b>. La phrase du visuel est tirée d’une lettre au journaliste Horace Greeley, en août 1862. Ce chemin explique l’émancipation : elle devient un moyen de gagner la guerre avant d’être un but.',
                'en': 'Lincoln fought first to save the Union; emancipation became a means to win the war before it became an aim.'},
    'stephens': {'nom': 'Alexander Stephens', 'role': 'Vice-président de la Confédération · 1861-1865', 'img': 'p_stephens', 'cadre': '50% 30%',
                 'visuel': [('liste', 'Ce qu’il dit à Savannah, le 21 mars 1861',
                             ['Les fondateurs se sont trompés en croyant à l’égalité des races',
                              'La « pierre angulaire » de la Confédération est l’inégalité du Noir et du Blanc',
                              'L’esclavage est la condition « naturelle et normale » du Noir'], 1)],
                 'recit': 'Avocat de Géorgie, il s’était opposé à la sécession en 1860 avant de suivre son État. Son discours explique la <b>nouvelle Constitution</b> à ses concitoyens. Il donne le fond du projet sudiste sans détour. Après la défaite, il cherchera à <b>nier</b> avoir tenu ces propos.',
                 'en': 'Stephens’s “cornerstone” speech shows that the Confederacy defined itself by slavery and white supremacy.'},
    'douglass': {'nom': 'Frederick Douglass', 'role': 'Écrivain et orateur abolitionniste · 1818-1895', 'img': 'p_douglass', 'cadre': '50% 35%',
                 'visuel': [('frise', [('Août 1863', 'Il va dire à Lincoln que les soldats noirs doivent être payés comme les autres.', True),
                                       ('2 mars 1863', '« Hommes de couleur, aux armes ! » : il appelle à s’engager.', False)])],
                 'recit': 'Né esclave dans le Maryland, évadé en 1838, il pense que les Noirs doivent <b>prendre part</b> à la guerre pour que la liberté ne soit pas un don. Il recrute pour l’armée du Nord, et deux de ses fils servent dans le 54e du Massachusetts. Il presse Lincoln de faire de l’<b>égalité</b>, et pas seulement de l’émancipation, le but du conflit.',
                 'en': 'Douglass urged Black men to enlist because freedom won by their own arms would be a right, not a gift.'},
    'tubman': {'nom': 'Harriet Tubman', 'role': 'Ancienne esclave, éclaireuse de l’armée du Nord · vers 1822-1913', 'img': 'p_tubman', 'cadre': '50% 30%',
               'visuel': [('chiffres', [('1er-2 juin 1863', 'raid sur la rivière Combahee, en Caroline du Sud', True),
                                        ('700 et plus', 'personnes libérées en une nuit', False)])],
               'recit': 'Évadée du Maryland, elle avait guidé des fugitifs sur le <b>chemin de fer clandestin</b> avant la guerre. À l’armée, elle sert d’infirmière, d’éclaireuse et d’espionne. Son renseignement aide le colonel James Montgomery à faire remonter trois canonnières dans la Combahee : on brûle les plantations et les esclaves courent vers les bateaux. Le raid prouve que l’<b>esclavage est une faiblesse</b> du Sud.',
               'en': 'Tubman’s Combahee raid showed that slavery was a weakness the Union army could exploit.'},
}


EXPL_EN = [
    [_e('Georgia · 1793', 'Eli Whitney’s cotton gin',
        [('liste', 'How the machine sorts the cotton',
          ['A toothed cylinder catches the fibres of raw cotton', 'The seeds, too big, stay behind the grid',
           'A brush lifts off the clean fibre'], 1)],
        'Whitney was a young Yale graduate who had come to Georgia as a tutor. His patent did not make him rich, because the machine was easy to copy. It was the <b>planters</b> who benefited: by making every cotton field more profitable, it also made every enslaved person <b>more valuable</b>. The machine mostly made the demand for hands explode.',
        'Whitney’s cotton gin of 1793 did not replace slave labour: it made it far more profitable.'),
     _e('Virginia, Maryland and the Deep South · early nineteenth century to 1860', 'The domestic slave trade',
        [('echange', 'Upper South (Virginia, Maryland)', 'Deep South (Louisiana, Mississippi)',
          'men, women and children sold', 'cotton and the money from the sales')],
        'New Orleans was the country’s biggest slave market, but people were also sold in Richmond. Auctions <b>split families</b>: a child could be sold far from her parents, a husband far from his wife. The threat of being “sold down the river” also served to <b>discipline</b> those who stayed. When the trade from Africa was banned, this trade took its place.',
        'The domestic slave trade tore families apart to feed the cotton boom of the Deep South.')],
    [_e('Kansas · 1854-1856', '“Bleeding Kansas”',
        [('frise', [('24-25 May 1856', 'Brown and his men kill five pro-slavery settlers at Pottawatomie.', True),
                    ('21 May 1856', 'Pro-slavery men sack the abolitionist town of Lawrence.', False),
                    ('1854', 'The Kansas-Nebraska Act lets settlers decide.', False)])],
        'The law was pushed by Senator Stephen Douglas, who counted on <b>popular sovereignty</b>: let the settlers choose. But each side wanted to tip the balance. Missourians crossed the border to vote, abolitionists arrived from the North with weapons. Kansas soon had <b>two rival governments</b>, and the law wiped out the line that had so far limited slavery to the south.',
        'Bleeding Kansas showed that letting settlers vote on slavery produced violence, not compromise.'),
     _e('St. Louis and Washington · 1846-1857', 'The Dred Scott case',
        [('duo', ('What Scott asks', 'To be free, because his master took him to live in free territory.'),
                 ('What the Court answers', 'He is not a citizen and cannot sue in federal court.'))],
        'Dred Scott, enslaved in Missouri, had followed his master, an army surgeon, to Illinois and to the Wisconsin Territory, where slavery was banned. He sued in <b>1846</b> and it took eleven years to reach the Supreme Court. Its chief justice, <b>Roger Taney</b>, wrote that in the founders’ time Black people were seen as beings “with no rights which the white man was bound to respect”. The North was outraged: no Black person, free or not, could be a citizen.',
        'The Dred Scott ruling of 1857 told Northerners that no free territory was safe from slavery.')],
    [_e('Jackson, Mississippi · January 1861', 'Mississippi’s declaration',
        [('duo', ('What the state says in 1861', '“Our position is thoroughly identified with the institution of slavery, the greatest material interest of the world.”'),
                 ('What will be said afterwards', 'That the South was only defending states’ freedom.'))],
        'The text was adopted on <b>9 January 1861</b>, the day the state left the Union. It lists Mississippi’s grievances against the North and <b>every one leads back to slavery</b>: it is slavery, not states’ freedom, that drives the text. The other seceding states say much the same: their authors themselves present secession as a <b>defence of slavery</b>.',
        'Mississippi’s 1861 declaration shows that secession was openly justified by the defence of slavery.')],
    [_e('Virginia · May 1861', 'Fort Monroe, “Freedom’s Fortress”',
        [('duo', ('The owner', 'He claims his slaves under the Fugitive Slave Act.'),
                 ('General Butler', 'They work for the enemy: they are “contraband of war”, and he keeps them.'))],
        'Three men, <b>Frank Baker, Shepard Mallory and James Townsend</b>, fled across the bay and presented themselves at the fort, which had stayed in Union hands in the middle of secessionist Virginia. General Benjamin Butler, a lawyer by training, refused to give them back. Hundreds of families followed, and the word <b>contraband</b> came to mean fugitives. The fort earned its nickname, and the Northern army got into the habit of giving no one back.',
        'At Fort Monroe in 1861, Union officers began treating fleeing slaves as enemy resources, the first step towards emancipation.'),
     _e('Massachusetts · 1863-1864', 'The pay of the 54th Massachusetts',
        [('chiffres', [('$10', 'a month for a Black soldier', False), ('$13', 'a month for a white soldier', False),
                       ('18 months', 'without pay, in protest at inequality', True)])],
        'It was the <b>first Black regiment</b> raised in the North. The governor wanted to make up the difference with state money, but the men refused: they wanted equality, not charity. Their families went short for months. In <b>June 1864</b>, Congress finally voted equal pay, and the regiment was paid in September.',
        'The 54th Massachusetts’ refusal of unequal pay showed that Black soldiers fought for equal citizenship, not only for freedom.')],
    [_e('Arlington National Cemetery · 1914-2027', 'The Confederate Memorial at Arlington',
        [('frise', [('2027', 'The memorial is due to return, on its old base.', True),
                    ('December 2023', 'The army takes it down, on the advice of a congressional commission.', False),
                    ('1914', 'The memorial is unveiled.', False)])],
        'Its sculptor, <b>Moses Ezekiel</b>, was a former Confederate soldier, buried at its foot in 1921. Among the bronze figures, a Black woman holds the child of a white officer and a Black man follows his master to war: the image of the <b>faithful slave</b> so dear to the Lost Cause. The commission judged this decoration impossible to keep in a national cemetery. The monument will join Section 16, near the sculptor’s grave.',
        'The Arlington memorial, with its images of loyal slaves, shows how the Lost Cause myth was carved into stone.'),
     _e('North Carolina · 2023-2025', 'Fort Bragg, a base that changes its name',
        [('frise', [('February 2025', 'The defense secretary gives the base back the name Fort Bragg.', True),
                    ('June 2023', 'It becomes Fort Liberty, after the congressional commission.', False),
                    ('1918', 'It is called Camp Bragg, after a Confederate general.', False)])],
        'To get around the law banning Confederate names, the secretary dedicated the base to <b>another Bragg</b>, Roland L. Bragg, a private awarded the Silver Star during the Battle of the Bulge. The name comes back, but not the general. Opponents see a <b>disguise</b> and supporters a tribute to a real hero. Several other bases have followed the same path.',
        'By restoring the name Fort Bragg for a different Bragg, the Pentagon kept the name but changed the man it honours.')],
]
for _ti, _ex in zip(TEXTE['en']['idees'], EXPL_EN):
    _ti['expl'] = _ex

TEXTE['en']['personnes'] = {
    'brown': {'nom': 'John Brown', 'role': 'Abolitionist · 1800-1859', 'img': 'p_brown', 'cadre': '50% 35%',
              'visuel': [('frise', [('2 December 1859', 'He is hanged at Charles Town.', True),
                                    ('16 October 1859', 'He seizes the federal arsenal at Harpers Ferry.', False)])],
              'recit': 'He was convinced that only <b>violence</b> would bring down slavery. After Kansas, he wanted to arm the enslaved: his men took the Harpers Ferry arsenal, in Virginia, but were crushed within two days by soldiers under Robert E. Lee. His trial and hanging made him a <b>martyr</b> for the North and, for the South, proof that the North wanted a slave uprising.',
              'en': 'John Brown’s raid on Harpers Ferry convinced Southerners that the North wanted a slave uprising.'},
    'lincoln': {'nom': 'Abraham Lincoln', 'role': 'President of the United States · 1861-1865', 'img': 'p_lincoln', 'cadre': '50% 30%',
                'visuel': [('duo', ('His promise of 1861', 'Stop slavery spreading, without touching it where it exists.'),
                                   ('His aim in 1862', '“If I could save the Union without freeing any slave I would do it.”'))],
                'recit': 'The candidate of the <b>Republican Party</b>, born to oppose the spread of slavery, he judged the institution unjust but put the <b>Union</b> first. The sentence in the panel comes from a letter to the journalist Horace Greeley in August 1862. This path explains emancipation: it became a means of winning the war before it became an aim.',
                'en': 'Lincoln fought first to save the Union; emancipation became a means to win the war before it became an aim.'},
    'stephens': {'nom': 'Alexander Stephens', 'role': 'Vice-president of the Confederacy · 1861-1865', 'img': 'p_stephens', 'cadre': '50% 30%',
                 'visuel': [('liste', 'What he says in Savannah, 21 March 1861',
                             ['The founders were wrong to believe in the equality of the races',
                              'The Confederacy’s “cornerstone” is the inequality of Black and white',
                              'Slavery is the “natural and normal” condition of Black people'], 1)],
                 'recit': 'A Georgia lawyer, he had opposed secession in 1860 before following his state. His speech explains the <b>new constitution</b> to his fellow citizens. It gives the heart of the Southern project without detour. After the defeat, he tried to <b>deny</b> having said these things.',
                 'en': 'Stephens’s “cornerstone” speech shows that the Confederacy defined itself by slavery and white supremacy.'},
    'douglass': {'nom': 'Frederick Douglass', 'role': 'Writer and abolitionist orator · 1818-1895', 'img': 'p_douglass', 'cadre': '50% 35%',
                 'visuel': [('frise', [('August 1863', 'He tells Lincoln that Black soldiers must be paid like the others.', True),
                                       ('2 March 1863', '“Men of Color, to Arms!”: he calls on them to enlist.', False)])],
                 'recit': 'Born enslaved in Maryland, he escaped in 1838. He believed Black men had to <b>take part</b> in the war so that freedom would not be a gift. He recruited for the Union army, and two of his sons served in the 54th Massachusetts. He pressed Lincoln to make <b>equality</b>, and not only emancipation, the aim of the conflict.',
                 'en': 'Douglass urged Black men to enlist because freedom won by their own arms would be a right, not a gift.'},
    'tubman': {'nom': 'Harriet Tubman', 'role': 'Former slave, Union army scout · c. 1822-1913', 'img': 'p_tubman', 'cadre': '50% 30%',
               'visuel': [('chiffres', [('1-2 June 1863', 'raid on the Combahee River, South Carolina', True),
                                        ('700+', 'people freed in one night', False)])],
               'recit': 'She escaped from Maryland and, before the war, had guided fugitives along the <b>Underground Railroad</b>. In the army she served as nurse, scout and spy. Her intelligence helped Colonel James Montgomery take three gunboats up the Combahee: plantations were burned and the enslaved ran to the boats. The raid proved that <b>slavery was a weakness</b> of the South.',
               'en': 'Tubman’s Combahee raid showed that slavery was a weakness the Union army could exploit.'},
}
