"""Fiche express États-Unis n° 04 : Le New Deal (décembre 2026).

Faite à la demande du propriétaire (« fiche 04 mtn »), le 6 décembre 2026.

Faits vérifiés le 6 décembre 2026 (recherche web) :
- Roosevelt, discours d'acceptation, Chicago, 2 juillet 1932 : « I pledge you, I pledge myself, to a new deal for the
  American people » (Bibliothèque du Congrès, EBSCO ; première apparition de l'expression).
- Chômage (série Lebergott, Historical Statistics) : 1929 3,2 % ; 1930 8,7 ; 1931 15,9 ; 1932 23,6 ; 1933 24,9 ;
  1934 21,7 ; 1935 20,1 ; 1936 16,9 ; 1937 14,3 ; 1938 19,0.
- Cent Jours : 9 mars-16 juin 1933, quinze grandes lois (Emergency Banking Act le 9 mars, Glass-Steagall et FDIC en juin).
- WPA : 8,5 millions d'Américains employés de 1935 à 1943 (Living New Deal, Britannica, Bibliothèque du Congrès) ;
  plus de 3,3 millions au plus fort, fin 1938.
- Exclusion des ouvriers agricoles et des domestiques de la retraite de 1935 : 65 % des travailleurs noirs et 27 % des
  blancs (chiffre repris par plusieurs travaux ; le motif, racial ou administratif, est débattu : DeWitt, Social
  Security Bulletin, 2010).
- Social Security : 70,3 millions de bénéficiaires en octobre 2025 (SSA, Monthly Statistical Snapshot).
- Rapport des administrateurs, 9 juin 2026 : caisse des retraites (OASI) vide au 4e trimestre 2032, 78 % des pensions
  payables ensuite ; caisses réunies en 2034, 83 % payables (SSA).
- Trump v. Slaughter, 29 juin 2026, 6 voix contre 3 : la Cour suprême renverse Humphrey's Executor (1935) (NPR).
- Syndicats : 10,0 % des salariés en 2025 (14,7 millions), 20,1 % en 1983 ; publication le 18 février 2026 (BLS).
- Manifestation des métayers du Missouri, 10 janvier 1939, routes 60 et 61, plus de 1 500 personnes (Southern Spaces).
- Photos : affiche WPA de Vera Bock (1936-1941), ruée sur l'American Union Bank (New York, 1931), ouvriers du barrage de
  Norris (Lewis Hine, 9 novembre 1933), signature du Social Security Act (14 août 1935), grève de Flint (Sheldon Dick,
  janvier-février 1937), métayers du comté de New Madrid (Arthur Rothstein, janvier 1939) : toutes dans le domaine public.
De mémoire (histoire classique, non revérifiée en ligne) : jeudi noir du 24 octobre 1929, Wagner Act (5 juillet 1935),
reconnaissance de l'UAW par General Motors (11 février 1937), arrêt Schechter et arrêt Humphrey (27 mai 1935), Fair Labor
Standards Act (25 juin 1938), Medicare et Medicaid (30 juillet 1965), discours d'investiture de Reagan (20 janvier 1981),
réforme de l'aide sociale signée par Clinton (22 août 1996), entrée des ouvriers agricoles et des domestiques dans la
Social Security dans les années 1950.
15 décembre 2026 : chaque idée est réécrite « comme un cours » (champ `cours`, maquette K) avec ses exemples en rouge (`exm`)
expliqués au survol (maquette R1, EXPL_FR / EXPL_EN) et cinq personnes en bleu (Hoover, Roosevelt, Perkins, Wagner, Bethune ;
portraits `newdeal-portrait-*.webp`). Le champ `texte` est gardé (comme dans empire.py). Aucun nombre des « 4 chiffres » ni aucune
des « 5 dates » (1996, 1981, 1965, 25 juin 1938, 27 mai 1935) ne figure dans le cours.
Vérifié le 15 décembre 2026 (recherche web) : Bonus Army, évacuation du 28 juillet 1932 par l'armée (MacArthur), camp d'Anacostia
brûlé, chars et gaz lacrymogènes, environ 10 000 hommes encore sur place (NPS, PBS, EBSCO) ; première causerie du 12 mars 1933,
réouverture des banques saines le 13, plus de la moitié des fonds retirés revenue en deux semaines (Bibliothèque du Congrès,
NY Fed, Miller Center) ; CCC : près de 3 millions de jeunes, 30 $ par mois dont 25 envoyés aux familles, plus de 3 milliards
d'arbres selon les estimations (Archives nationales, History.com, NPS) ; REA : environ 10 à 11 % des fermes électrifiées en 1935,
décret du 11 mai 1935 ; barrage de Norris nommé d'après le sénateur George Norris, « père de la TVA » ; Ida May Fuller : premier
chèque mensuel de 22,54 $ le 31 janvier 1940, 24,75 $ cotisés, 22 888,92 $ reçus en tout, morte en 1975 à 100 ans (SSA) ;
Perkins : témoin de l'incendie de Triangle (146 morts), ministre du Travail en 1933, audition à la Chambre le 22 janvier 1935
(Archives nationales, Smithsonian, DOL) ; Pecora : Morgan fils et Mitchell (revenu de 1 206 195 $ en 1929, ventes d'actions à
un proche pour éviter l'impôt, démission proposée) (Sénat, Archives nationales) ; Flint : grève du 30 décembre 1936 au 11 février
1937, 44 jours, « bataille des Running Bulls » le 11 janvier 1937, Garde nationale envoyée par le gouverneur Murphy pour maintenir
l'ordre et non pour expulser (EBSCO, History.com, Michigan Public) ; STFU : fondé en juillet 1934 près de Tyronza (Arkansas) par
des métayers noirs et blancs, paiements de l'AAA aux propriétaires, expulsions (Encyclopedia of Arkansas, Verso) ; Costigan-Wagner :
projet de 1934, amendes pour les comtés, intervention fédérale, Roosevelt refuse de le soutenir par crainte des sudistes, Eleanor
pour (NAACP, FDR Library, History.com) ; Bethune : division des Affaires noires de la NYA en 1936, « cabinet noir » (Archives
nationales, NPS).
De mémoire (non revérifié en ligne) : emprunt de la RFC (janvier 1932), élection du 8 novembre 1932 (42 États sur 48), investiture
du 4 mars 1933 et fermeture des banques à partir du 6 mars, TVA créée le 18 mai 1933 et barrage de Norris premier grand chantier,
âge de 18 à 25 ans au CCC, plan Townsend (200 $ par mois aux plus de 60 ans, clubs par milliers), présidence de Perkins au comité
sur la sécurité économique, Wagner Act signé le 5 juillet 1935, création de la SEC en 1934, Glass-Steagall de juin 1933,
procès-verbal de Morgan au Sénat en mai 1933, troisième point du projet Costigan-Wagner (sanction des officiers de police),
obstruction sudiste de 1935, Conseil national des femmes noires de décembre 1935, fin du chômage par les commandes de guerre.
Portraits : Perkins (Library of Congress, vers 1933, domaine public) ; Bethune par Carl Van Vechten (1949, domaine public) ;
Hoover (portrait peint signé « Chandor » (auteur non vérifié), Commons « Herbert Hoover 1929-1933.jpg », domaine public selon Commons) ; Roosevelt par Elias Goldensky (Commons « FDR in 1933.jpg », Library of Congress, domaine public) ; Wagner (Library of Congress LCCN2016862639, domaine public).
"""

REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py newdeal "
             "(ne pas régénérer l'ancienne version).")

FICHE = {
    'slug': 'le-new-deal',
    'surligne': 'rgba(200,110,30,.22)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Le New Deal',
             'titre_fr': 'Le New Deal · Civilisation anglophone',
             'titre_en': 'The New Deal · Civilisation anglophone',
             'description': ('Fiche express sur le New Deal : la Grande Dépression, les grands travaux, la Social Security, '
                             'la banque encadrée et les syndicats, ses limites et ses héritiers. En anglais, avec une version '
                             'française.')},
    'heros': {'img': 'heros', 'cadre': '50% 40%'},
    'idees': [
        {'img': 'banque', 'cadre': '50% 50%'},
        {'img': 'norris', 'cadre': '50% 50%'},
        {'img': 'ssa', 'cadre': '50% 40%'},
        {'img': 'flint', 'cadre': '40% 50%'},
        {'img': 'metayers', 'cadre': '35% 60%'},
    ],
    'images': {
        'heros': 'images/newdeal-affiche-wpa.webp',
        'banque': 'images/newdeal-ruee-bancaire.webp',
        'norris': 'images/newdeal-barrage-norris.webp',
        'ssa': 'images/newdeal-social-security-act.webp',
        'flint': 'images/newdeal-greve-flint.webp',
        'metayers': 'images/newdeal-metayers-missouri.webp',
        'p_hoover': 'images/newdeal-portrait-hoover.webp', 'p_roosevelt': 'images/newdeal-portrait-roosevelt.webp',
        'p_perkins': 'images/newdeal-portrait-perkins.webp', 'p_wagner': 'images/newdeal-portrait-wagner.webp',
        'p_bethune': 'images/newdeal-portrait-bethune.webp',
        'article': '../../../../actualites/en/images/us-united-fidelity-bank-faillite-2026.webp',
    },
    'mots': [
        ('the Great Depression', 'la Grande Dépression'),
        ('a bank run', 'une ruée bancaire'),
        ('relief, recovery, reform', 'secours, relance, réforme'),
        ('public works', 'les grands travaux'),
        ('to put people back to work', 'remettre les gens au travail'),
        ('the safety net', 'le filet de sécurité'),
        ('Social Security', 'la retraite publique'),
        ('a labor union', 'un syndicat'),
        ('collective bargaining', 'la négociation collective'),
        ('big government', 'l’État interventionniste'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/us-united-fidelity-bank-faillite-2026.html',
        'img': 'article',
        'alt': 'Entrée vitrée d’une agence bancaire, avec une enseigne verte « United Bank » sous un auvent',
        'meta': 'États-Unis · novembre 2026',
        'titre': 'États-Unis : la faillite de United Fidelity Bank (Indiana), la plus importante depuis 2024',
    },
    'sources': [
        {'org': 'NPR', 'fond': '#efe8f7', 'coul': '#5b3a8f',
         'liens': [('https://www.npr.org/2026/06/29/nx-s1-5816232/supreme-court-ftc-independent-agencies-humphreys-executor',
                    'NPR : The Supreme Court and independent agencies'),
                   ('https://youtu.be/1QQLc7b9Mkw', '▶ The Hill : Trump v. Slaughter Supreme Court ruling explained')]},
        {'org': 'Social Security', 'fond': '#e6edf9', 'coul': '#1f4e96',
         'liens': [('https://www.ssa.gov/news/en/press/releases/2026-06-09.html',
                    'SSA : The 2026 Social Security Trustees Report'),
                   ('https://youtu.be/j_6zmYJtP2U', '▶ CBS Mornings : Social Security on track to become insolvent')]},
        {'org': 'BLS', 'fond': '#e0f2ef', 'coul': '#16705f',
         'liens': [('https://www.bls.gov/news.release/union2.nr0.htm', 'BLS : Union Members, 2025'),
                   ('https://youtu.be/KtxITylE73U', '▶ Vox : The fall (and rise?) of unions in the US')]},
    ],
}

TEXTE = {
    'fr': {
        'hauteur_idees': 594,
        'ligne': 'États-Unis · Fiche 04 · à lire en 10 minutes',
        'maj': '15 décembre 2026',
        'titre_h1': 'Le<br>New Deal',
        'intro': ('Le <strong>New Deal</strong>, la « nouvelle donne », désigne les réformes de Franklin D. Roosevelt de '
                  '<strong>1933 à 1938</strong> contre la Grande Dépression. Pour la première fois en temps de paix, Washington '
                  'emploie les chômeurs, encadre la banque et protège les salariés. Il fixe le clivage qui divise encore '
                  'le pays : <strong>plus ou moins d’État</strong>.'),
        'citation': ('« Je vous le promets, je me le promets : une nouvelle donne pour le peuple '
                     '<span style="white-space:nowrap">américain. »</span>'),
        'citation_src': ('Franklin D. Roosevelt, discours d’acceptation de l’investiture démocrate, Chicago, 2 juillet 1932 '
                         '(« I pledge you, I pledge myself, to a new deal for the American people », traduit)'),
        'heros_alt': ('Affiche : un ouvrier agricole et un ouvrier se serrent la main autour d’un épi de blé, sous les mots '
                      '« Work Pays America ! Prosperity »'),
        'heros_legende': ('Affiche de la Works Progress Administration, entre 1936 et 1941 : un paysan et un ouvrier se serrent '
                          'la main sous le mot « Prosperity ».'),
        'heros_credit': 'Affiche : Vera Bock, Federal Art Project, Bibliothèque du Congrès, domaine public',
        'idees': [
            {'annee': '1929', 'repere': '24 oct. · Le krach de Wall Street',
             'titre': 'La crise de 1929 ruine l’idée qu’un marché laissé à lui-même finit toujours par se relever.',
             'texte': ('Après le krach, les banques font faillite en chaîne et, en 1933, <strong>un actif sur quatre</strong> est '
                       'au chômage. Le président Hoover attend que l’économie <strong>se redresse d’elle-même</strong>. Élu en '
                       '1932, Roosevelt promet au contraire que <strong>l’État fédéral agira</strong>.'),
             'legende': ('New York, 1931 : une foule se presse devant l’American Union Bank, où les épargnants viennent retirer '
                         'leur argent avant la faillite.'),
             'credit': 'Photo : auteur inconnu, Archives nationales des États-Unis, domaine public'},
            {'annee': '1933', 'repere': '9 mars-16 juin · Les Cent Jours',
             'titre': 'Avec le New Deal, l’État fédéral devient employeur et bâtisseur.',
             'texte': ('En cent jours, le Congrès vote <strong>quinze grandes lois</strong>. Plutôt que de distribuer des aides, '
                       'l’État <strong>embauche les chômeurs</strong> : ils plantent des forêts, bâtissent routes, écoles et '
                       'barrages. La vallée du Tennessee, l’une des plus pauvres du pays, reçoit <strong>l’électricité</strong>.'),
             'legende': ('Tennessee, 9 novembre 1933 : des centaines d’ouvriers posent pendant la pause de midi sur le chantier '
                         'du barrage de Norris, premier grand ouvrage de la Tennessee Valley Authority.'),
             'credit': 'Photo : Lewis Hine, Tennessee Valley Authority, Archives nationales, domaine public'},
            {'annee': '1935', 'repere': '14 août · Social Security Act',
             'titre': 'La Social Security fait de la protection contre les risques de la vie un droit, pas une charité.',
             'texte': ('La loi crée une <strong>retraite</strong> payée par les cotisations des salariés et des employeurs, une '
                       '<strong>assurance-chômage</strong> et une aide aux mères seules. Chacun ayant cotisé, la pension devient '
                       'un <strong>dû</strong> : aucun élu n’ose plus la supprimer.'),
             'legende': ('Washington, 14 août 1935 : Roosevelt signe le Social Security Act devant des élus et Frances Perkins, '
                         'ministre du Travail et première femme au gouvernement.'),
             'credit': 'Photo : auteur inconnu, Bibliothèque du Congrès, domaine public'},
            {'annee': '1937', 'repere': '11 févr. · La victoire de Flint',
             'titre': 'Le New Deal discipline la finance et donne aux salariés la force de négocier.',
             'texte': ('Les dépôts bancaires sont <strong>garantis par l’État</strong> et les banques de dépôt séparées des banques '
                       'd’affaires : les paniques cessent. En 1935, le <strong>Wagner Act</strong> protège le droit de se syndiquer. '
                       'En 1937, les grévistes de General Motors font <strong>reconnaître leur syndicat</strong>.'),
             'legende': ('Flint (Michigan), janvier-février 1937 : des ouvriers occupent l’usine Fisher Body n° 3 de General '
                         'Motors pendant la grève sur le tas.'),
             'credit': 'Photo : Sheldon Dick, Bibliothèque du Congrès, domaine public'},
            {'annee': '1939', 'repere': '10 janv. · Les métayers sur la route',
             'titre': 'Le New Deal protège d’abord les ouvriers blancs : Noirs et métayers restent au bord de la route.',
             'texte': ('La retraite exclut <strong>ouvriers agricoles et domestiques</strong>, des métiers surtout tenus par des '
                       'Noirs. Les aides agricoles, versées aux propriétaires, poussent beaucoup d’entre eux à <strong>chasser '
                       'leurs métayers</strong>. Et le chômage ne disparaît vraiment qu’avec <strong>la guerre</strong>.'),
             'legende': ('Comté de New Madrid (Missouri), janvier 1939 : des agents des routes de l’État déplacent des métayers expulsés '
                         'qui campaient au bord de la route pour protester.'),
             'credit': 'Photo : Arthur Rothstein, Bibliothèque du Congrès, domaine public'},
        ],
        'chiffres': [
            {'etiquette': 'Part des actifs au chômage, 1929-1938', 'grand': '25 %',
             'barres': [('1929', '3 %', 3.2, 'e'), ('1933', '25 %', 24.9, 'r'), ('1937', '14 %', 14.3, 'c'), ('1938', '19 %', 19.0, 'r')],
             'texte': ('Le chômage recule de 1933 à 1937, puis <strong>remonte</strong> en 1938 quand Washington réduit ses '
                       'dépenses : le New Deal <strong>soulage sans guérir</strong>.')},
            {'etiquette': 'Américains employés par la WPA, 1935-1943', 'grand': '8,5 millions',
             'taille': 44,
             'barres': [('Au total, en huit ans', '8,5 M', 8.5, 'r'), ('Au plus fort, fin 1938', '3,3 M', 3.3, 'e')],
             'texte': ('Routes, ponts, écoles, mais aussi <strong>peintres, écrivains et musiciens</strong> : pour environ 11 milliards '
                       'de dollars, la WPA verse un <strong>salaire</strong> plutôt qu’une aumône.')},
            {'etiquette': 'Travailleurs exclus de la retraite de 1935', 'grand': '65 %',
             'barres': [('Travailleurs noirs', '65 %', 65, 'r'), ('Travailleurs blancs', '27 %', 27, 'e')],
             'texte': ('Ouvriers agricoles et domestiques n’entrent dans le système que <strong>dans les années 1950</strong> : '
                       'le New Deal creuse l’<strong>écart racial</strong>.')},
            {'etiquette': 'Bénéficiaires de la Social Security, 2025', 'grand': '70 millions',
             'taille': 44,
             'barres': [('Bénéficiaires', '70 M', 70, 'r'), ('Population des États-Unis', '340 M', 340, 'e')],
             'texte': ('Près d’<strong>un Américain sur cinq</strong> reçoit chaque mois une pension : y toucher est un '
                       '<strong>risque politique</strong> pour tout élu.')},
        ],
        'dates_s': 'la plus récente en premier : du New Deal à ses remises en cause',
        'sens': {'v': '▲ L’État s’étend', 'r': '▼ L’État recule'},
        'dates': [
            {'date': '22 août 1996', 'sens': 'r', 'titre': 'Clinton réforme l’aide sociale',
             'texte': ('L’aide aux mères seules créée en 1935 devient une aide <strong>limitée dans le temps</strong> et liée au '
                       '<strong>travail</strong> : un démocrate tourne une page du New Deal.')},
            {'date': '20 janv. 1981', 'sens': 'r', 'titre': 'Reagan : « l’État est le problème »',
             'texte': ('Dans son discours d’investiture, il juge que l’État « n’est pas la solution » : baisses d’impôts et '
                       '<strong>déréglementation</strong> tournent le dos au New Deal.')},
            {'date': '30 juil. 1965', 'sens': 'v', 'titre': 'Medicare et Medicaid',
             'texte': ('Johnson ajoute à la Social Security une <strong>assurance maladie</strong> pour les plus de 65 ans et une '
                       'autre pour les pauvres : la <strong>Grande Société</strong> prolonge le New Deal.')},
            {'date': '25 juin 1938', 'sens': 'v', 'titre': 'Le premier salaire minimum fédéral',
             'texte': ('Le Fair Labor Standards Act fixe un salaire minimum de <strong>25 cents de l’heure</strong>, limite la '
                       'semaine de travail et interdit le <strong>travail des enfants</strong> dans l’industrie.')},
            {'date': '27 mai 1935', 'sens': 'r', 'titre': 'Le « lundi noir » de la Cour suprême',
             'texte': ('À l’unanimité, elle annule la grande loi de 1933 sur l’industrie : Washington a <strong>dépassé ses '
                       'pouvoirs</strong>. Le même jour, elle interdit à Roosevelt de <strong>renvoyer à son gré</strong> le membre '
                       'd’une agence indépendante.')},
        ],
        'article_resume': ('Le 27 novembre 2026, une banque de l’Indiana de <strong>5,9 milliards de dollars</strong> fait faillite, '
                           'la plus importante depuis 2024. Grâce à la <strong>garantie des dépôts</strong> créée en 1933, aucun '
                           'déposant ne perd d’argent.'),
        'sources': [
            {'date': '29 juin 2026',
             'texte': ('Par <strong>6 voix contre 3</strong>, la Cour suprême laisse Trump renvoyer les membres des agences dites '
                       'indépendantes : elle enterre l’arrêt de <strong>1935</strong> qui protégeait ces agences, souvent nées du New Deal.')},
            {'date': '9 juin 2026',
             'texte': ('Les administrateurs prévoient que la caisse des <strong>retraites</strong> sera vide <strong>fin 2032</strong> : '
                       'sans réforme, seules 78 % des pensions pourraient alors être versées.')},
            {'date': '18 févr. 2026',
             'texte': ('En 2025, <strong>10 % des salariés</strong> sont syndiqués, deux fois moins qu’en 1983 : la force '
                       'syndicale née du <strong>Wagner Act</strong> s’est effritée.')},
        ],
    },
    'en': {
        'hauteur_idees': 567,
        'ligne': 'United States · Fiche 04 · 10-minute read',
        'maj': '15 December 2026',
        'titre_h1': 'The<br>New Deal',
        'intro': ('The <strong>New Deal</strong> is the name given to Franklin D. Roosevelt’s reforms from <strong>1933 to '
                  '1938</strong> against the Great Depression. For the first time in peacetime, Washington hired the jobless, '
                  'regulated the banks and protected workers. It set the dividing line that still splits the country: '
                  '<strong>more or less government</strong>.'),
        'citation': '“I pledge you, I pledge myself, to a new deal for the American <span style="white-space:nowrap">people.”</span>',
        'citation_src': 'Franklin D. Roosevelt, accepting the Democratic nomination, Chicago, 2 July 1932',
        'heros_alt': ('Poster: a farmer and a worker shake hands around an ear of wheat, under the words “Work Pays America! '
                      'Prosperity”'),
        'heros_legende': ('Works Progress Administration poster, between 1936 and 1941: a farmer and a worker shake hands under '
                          'the word “Prosperity”.'),
        'heros_credit': 'Poster: Vera Bock, Federal Art Project, Library of Congress, public domain',
        'idees': [
            {'annee': '1929', 'repere': '24 Oct · The Wall Street Crash',
             'titre': 'The 1929 crisis destroyed the belief that a market left alone always recovers.',
             'texte': ('After the crash, banks failed one after another and, by 1933, <strong>one worker in four</strong> was '
                       'jobless. President Hoover waited for the economy to <strong>recover on its own</strong>. Elected in 1932, '
                       'Roosevelt promised instead that <strong>the federal government would act</strong>.'),
             'legende': ('New York, 1931: a crowd gathers outside the American Union Bank, where savers rush to withdraw their money '
                         'before it fails.'),
             'credit': 'Photo: unknown author, US National Archives, public domain'},
            {'annee': '1933', 'repere': '9 Mar-16 June · The Hundred Days',
             'titre': 'With the New Deal, the federal government became an employer and a builder.',
             'texte': ('In a hundred days, Congress passed <strong>fifteen major laws</strong>. Rather than hand out aid, the state '
                       '<strong>hired the unemployed</strong>: they planted forests and built roads, schools and dams. The '
                       'Tennessee Valley, one of the poorest regions, got <strong>electricity</strong>.'),
             'legende': ('Tennessee, 9 November 1933: hundreds of workers pose during the lunch break at the Norris Dam site, the '
                         'Tennessee Valley Authority’s first major project.'),
             'credit': 'Photo: Lewis Hine, Tennessee Valley Authority, National Archives, public domain'},
            {'annee': '1935', 'repere': '14 Aug · Social Security Act',
             'titre': 'Social Security turned protection against life’s risks into a right, not charity.',
             'texte': ('The law created a <strong>pension</strong> paid for by workers’ and employers’ contributions, '
                       '<strong>unemployment insurance</strong> and aid to single mothers. Since everyone had paid in, the pension '
                       'became an <strong>earned right</strong>: no politician dares to scrap it.'),
             'legende': ('Washington, 14 August 1935: Roosevelt signs the Social Security Act before lawmakers and Frances Perkins, '
                         'Secretary of Labor and the first woman in a cabinet.'),
             'credit': 'Photo: unknown author, Library of Congress, public domain'},
            {'annee': '1937', 'repere': '11 Feb · Victory at Flint',
             'titre': 'The New Deal tamed finance and gave workers the power to bargain.',
             'texte': ('Bank deposits were <strong>guaranteed by the state</strong> and commercial banks split from investment banks: '
                       'the panics stopped. In 1935, the <strong>Wagner Act</strong> protected the right to join a union. In 1937, '
                       'General Motors strikers won <strong>recognition of their union</strong>.'),
             'legende': ('Flint, Michigan, January-February 1937: workers occupy General Motors’ Fisher Body Plant No. 3 during '
                         'the sit-down strike.'),
             'credit': 'Photo: Sheldon Dick, Library of Congress, public domain'},
            {'annee': '1939', 'repere': '10 Jan · Sharecroppers on the road',
             'titre': 'The New Deal protected white workers first: Black people and sharecroppers were left by the roadside.',
             'texte': ('The pension excluded <strong>farm workers and domestic servants</strong>, jobs held largely by Black people. '
                       'Farm subsidies, paid to landowners, led many of them to <strong>evict their sharecroppers</strong>. And '
                       'unemployment only truly vanished with <strong>the war</strong>.'),
             'legende': ('New Madrid County, Missouri, January 1939: state highway officials move evicted sharecroppers who had camped by '
                         'the roadside in protest.'),
             'credit': 'Photo: Arthur Rothstein, Library of Congress, public domain'},
        ],
        'chiffres': [
            {'etiquette': 'Share of workers unemployed, 1929-1938', 'grand': '25%',
             'barres': [('1929', '3%', 3.2, 'e'), ('1933', '25%', 24.9, 'r'), ('1937', '14%', 14.3, 'c'), ('1938', '19%', 19.0, 'r')],
             'texte': ('Unemployment fell from 1933 to 1937, then <strong>rose again</strong> in 1938 when Washington cut spending: '
                       'the New Deal <strong>eased the pain without a cure</strong>.')},
            {'etiquette': 'Americans employed by the WPA, 1935-1943', 'grand': '8.5 million',
             'taille': 44,
             'barres': [('In total, over eight years', '8.5 M', 8.5, 'r'), ('At its peak, late 1938', '3.3 M', 3.3, 'e')],
             'texte': ('Roads, bridges, schools, but also <strong>painters, writers and musicians</strong>: for about $11 billion, '
                       'the WPA paid a <strong>wage</strong> rather than a handout.')},
            {'etiquette': 'Workers left out of the 1935 pension', 'grand': '65%',
             'barres': [('Black workers', '65%', 65, 'r'), ('White workers', '27%', 27, 'e')],
             'texte': ('Farm workers and domestic servants only joined the system <strong>in the 1950s</strong>: the New Deal '
                       'widened the <strong>racial gap</strong>.')},
            {'etiquette': 'Social Security beneficiaries, 2025', 'grand': '70 million',
             'taille': 44,
             'barres': [('Beneficiaries', '70 M', 70, 'r'), ('US population', '340 M', 340, 'e')],
             'texte': ('Nearly <strong>one American in five</strong> receives a monthly benefit: touching it is a '
                       '<strong>political risk</strong> for any politician.')},
        ],
        'dates_s': 'the most recent first: from the New Deal to its challengers',
        'sens': {'v': '▲ The state steps in', 'r': '▼ The state pulls back'},
        'dates': [
            {'date': '22 Aug 1996', 'sens': 'r', 'titre': 'Clinton reforms welfare',
             'texte': ('Aid to single mothers, created in 1935, becomes <strong>time-limited</strong> and tied to '
                       '<strong>work</strong>: a Democrat turns a page of the New Deal.')},
            {'date': '20 Jan 1981', 'sens': 'r', 'titre': 'Reagan: “government is the problem”',
             'texte': ('In his inaugural address, he says government “is not the solution”: tax cuts and '
                       '<strong>deregulation</strong> turn their back on the New Deal.')},
            {'date': '30 July 1965', 'sens': 'v', 'titre': 'Medicare and Medicaid',
             'texte': ('Johnson adds to Social Security <strong>health insurance</strong> for the over-65s and another for the poor: '
                       'the <strong>Great Society</strong> extends the New Deal.')},
            {'date': '25 June 1938', 'sens': 'v', 'titre': 'The first federal minimum wage',
             'texte': ('The Fair Labor Standards Act sets a minimum wage of <strong>25 cents an hour</strong>, caps the working week '
                       'and bans <strong>child labor</strong> in industry.')},
            {'date': '27 May 1935', 'sens': 'r', 'titre': 'The Supreme Court’s “Black Monday”',
             'texte': ('Unanimously, it strikes down the 1933 industry law: Washington had <strong>overstepped its powers</strong>. '
                       'The same day, it bars Roosevelt from <strong>firing at will</strong> a member of an independent agency.')},
        ],
        'article_resume': ('On 27 November 2026, a <strong>$5.9 billion</strong> Indiana bank failed, the largest since 2024. '
                           'Thanks to the <strong>deposit insurance</strong> created in 1933, no depositor lost any money.'),
        'sources': [
            {'date': '29 June 2026',
             'texte': ('By <strong>6 votes to 3</strong>, the Supreme Court lets Trump fire members of so-called independent '
                       'agencies: it buries the <strong>1935</strong> ruling that shielded them, many born of the New Deal.')},
            {'date': '9 June 2026',
             'texte': ('The trustees expect the <strong>retirement</strong> fund to run dry by <strong>late 2032</strong>: without '
                       'reform, only 78% of benefits could then be paid.')},
            {'date': '18 Feb 2026',
             'texte': ('In 2025, <strong>10% of workers</strong> belonged to a union, half the 1983 rate: the union power born of '
                       'the <strong>Wagner Act</strong> has eroded.')},
        ],
    },
}


# ---------------------------------------------------------------------------------------------------------------
# 15 décembre 2026 : idées écrites « comme un cours », exemples (rouge) et personnes (bleu) expliqués au survol.
# ---------------------------------------------------------------------------------------------------------------
COURS_FR = [
    ['Jusqu’en 1929, la plupart des Américains croient qu’un marché laissé libre corrige seul ses excès. Le krach ruine cette confiance : les banques ferment l’une après l’autre, et les déposants perdent leurs <strong>économies</strong>. Le président <b class="prs" data-p="hoover">Herbert Hoover</b> attend que l’économie <strong>se redresse d’elle-même</strong> et laisse les communes et la charité secourir les chômeurs. Son adversaire de 1932, <b class="prs" data-p="roosevelt">Franklin Roosevelt</b>, promet au contraire que <strong>l’État fédéral agira</strong>.',
     'La colère éclate à Washington même. Au printemps 1932, des milliers d’anciens combattants viennent y réclamer le paiement immédiat de leur prime de guerre : c’est <b class="exm">la Bonus Army</b>. Hoover refuse, et l’armée les chasse en juillet. Une fois élu, Roosevelt fait fermer les banques pour les assainir, puis s’adresse au pays dans <b class="exm">sa première « causerie au coin du feu »</b>, et la <strong>confiance</strong> revient.'],
    ['Roosevelt choisit de donner du travail plutôt que de verser une simple aide : un salaire préserve la dignité du chômeur et fait repartir la consommation. L’État devient ainsi un <strong>employeur</strong> et un <strong>bâtisseur</strong>, qui commande routes, écoles, ponts et barrages. Au printemps 1933, le Congrès vote en quelques semaines les lois qui lancent ces <strong>chantiers</strong>. Ces salaires publics font vivre des familles entières et relancent le commerce local.',
     'Les jeunes sans emploi partent dans <b class="exm">le Civilian Conservation Corps</b>, qui les envoie reboiser et aménager les forêts du pays. Dans la vallée du Tennessee, <b class="exm">la Tennessee Valley Authority</b> bâtit des barrages et apporte l’<strong>électricité</strong> à une région parmi les plus pauvres. L’État ne se contente plus de réguler l’économie : il la <strong>construit</strong>, et beaucoup de ces ouvrages servent encore aujourd’hui.'],
    ['Avant 1935, vieillir ou perdre son emploi, c’est dépendre de sa famille, de sa paroisse ou de la charité. Le Social Security Act change la logique : chaque salarié <strong>cotise</strong> pendant sa vie active, son employeur aussi, et reçoit à la retraite une pension qu’il a <strong>gagnée</strong>. L’assurance-chômage et l’aide aux mères seules complètent le dispositif. La ministre du Travail, <b class="prs" data-p="perkins">Frances Perkins</b>, pilote la préparation de la loi.',
     'Le projet naît dans un climat d’impatience : <b class="exm">le plan Townsend</b> promet 200 dollars par mois à tous les plus de 60 ans, et ses clubs se comptent par milliers. Roosevelt préfère un système plus sobre, payé par des cotisations. Le premier chèque mensuel, en 1940, va à <b class="exm">Ida May Fuller</b> et montre le principe : la pension est un <strong>droit</strong>, pas une aumône, et aucun élu n’ose plus y toucher.'],
    ['Pour le New Deal, la crise vient aussi d’une finance sans règles. Les banques qui gardent l’argent des épargnants n’ont plus le droit de spéculer en Bourse avec lui, leurs dépôts sont <strong>garantis par l’État</strong> et la Bourse est surveillée : les paniques cessent. Le but n’est pas de supprimer le marché, mais de le rendre plus sûr. Pour les salariés, la loi du sénateur <b class="prs" data-p="wagner">Robert Wagner</b> protège le droit de se <strong>syndiquer</strong> et de négocier collectivement.',
     'La mise au pas des banquiers passe par le scandale : <b class="exm">les auditions du procureur Pecora</b> montrent au pays comment ses grands financiers ont géré l’argent des épargnants. Du côté des usines, la loi ne s’applique que si les ouvriers la font respecter : à <b class="exm">Flint</b>, ils occupent les ateliers de General Motors et obtiennent que leur <strong>syndicat</strong> soit reconnu. La liberté des affaires a désormais des limites fixées par la loi.'],
    ['Le New Deal protège d’abord les ouvriers blancs de l’industrie, ceux que touchent les syndicats et les lois de 1935. La plupart des Noirs vivent dans le Sud, où ils travaillent la terre ou servent dans les familles, deux métiers que la retraite laisse de côté. Les aides agricoles, versées aux propriétaires pour qu’ils cultivent moins, les poussent à <strong>renvoyer leurs métayers</strong>, qui perdent à la fois leur toit et leur travail.',
     'Les métayers s’organisent : <b class="exm">le Southern Tenant Farmers’ Union</b> réunit dès 1934 Noirs et Blancs de l’Arkansas. À Washington, les élus du Sud, dont Roosevelt a besoin pour tout le reste, font échouer <b class="exm">le projet de loi contre les lynchages</b>. Quelques Noirs entrent dans l’administration, comme <b class="prs" data-p="bethune">Mary McLeod Bethune</b>, mais le chômage ne disparaît vraiment qu’avec <strong>la guerre</strong> et ses commandes d’armement.'],
]
for _ti, _c in zip(TEXTE['fr']['idees'], COURS_FR):
    _ti['cours'] = _c

COURS_EN = [
    ['Until 1929, most Americans believed that a free market corrects its own excesses. The crash destroyed that faith: banks closed one after another, and depositors lost their <strong>savings</strong>. President <b class="prs" data-p="hoover">Herbert Hoover</b> waited for the economy to <strong>recover on its own</strong> and left towns and charities to help the jobless. His 1932 opponent, <b class="prs" data-p="roosevelt">Franklin Roosevelt</b>, promised instead that <strong>the federal government would act</strong>.',
     'Anger erupted in the capital itself. In the spring of 1932, thousands of veterans came to demand immediate payment of their war bonus: this was <b class="exm">the Bonus Army</b>. Hoover refused, and in July the army drove them out. Once elected, Roosevelt closed the banks to clean them up, then spoke to the country in <b class="exm">his first “fireside chat”</b>: the <strong>federal government</strong> was at last talking to citizens, and confidence returned.'],
    ['Roosevelt chose to give people work rather than pay a plain handout: a wage protects the dignity of the jobless and restarts consumer spending. The state thus became an <strong>employer</strong> and a <strong>builder</strong>, ordering roads, schools, bridges and dams. In the spring of 1933, Congress passed in a few weeks the laws that launched these <strong>projects</strong>. These public wages kept whole families going and revived local trade.',
     'Unemployed young men joined <b class="exm">the Civilian Conservation Corps</b>, which sent them to replant and manage the country’s forests. In the Tennessee Valley, <b class="exm">the Tennessee Valley Authority</b> built dams and brought <strong>electricity</strong> to one of the poorest regions. The state no longer just regulated the economy: it <strong>built</strong> it, and many of these works are still in use today.'],
    ['Before 1935, growing old or losing your job meant depending on family, church or charity. The Social Security Act changed the logic: every worker <strong>paid in</strong> during working life, and so did the employer, and received at retirement a pension that had been <strong>earned</strong>. Unemployment insurance and aid to single mothers completed the package. Labor Secretary <b class="prs" data-p="perkins">Frances Perkins</b> steered the drafting of the law.',
     'The project was born in a climate of impatience: <b class="exm">the Townsend Plan</b> promised $200 a month to everyone over 60, and its clubs numbered in the thousands. Roosevelt preferred a more sober system, paid for by contributions. The first monthly check, in 1940, went to <b class="exm">Ida May Fuller</b> and showed the principle: a pension is a <strong>right</strong>, not alms, and no politician dares touch it.'],
    ['For the New Deal, the crisis also came from a finance with no rules. Banks that hold savers’ money may no longer gamble with it on the stock market, their deposits are <strong>guaranteed by the state</strong> and the stock market is supervised: the panics stopped. The aim was not to abolish the market, but to make it safer, and workers were given the means to stand up to the largest employers. For workers, the law of Senator <b class="prs" data-p="wagner">Robert Wagner</b> protected the right to <strong>join a union</strong> and bargain collectively.',
     'Reining in the bankers came through scandal: <b class="exm">prosecutor Pecora’s hearings</b> showed the country how its leading financiers had handled savers’ money. In the factories, the law only worked if workers made it stick: at <b class="exm">Flint</b>, they occupied General Motors’ plants and won recognition of their <strong>union</strong>. Business freedom now had limits set by law.'],
    ['The New Deal protected white industrial workers first, the ones reached by unions and the 1935 laws. Most Black Americans lived in the South, where they worked the land or served in private homes, two jobs the pension left out. Farm aid, paid to landowners so that they would grow less, pushed them to <strong>evict their sharecroppers</strong>, who lost both their home and their work.',
     'Sharecroppers organised: <b class="exm">the Southern Tenant Farmers’ Union</b> brought Black and white Arkansans together in 1934. In Washington, the Southern lawmakers Roosevelt needed for everything else killed <b class="exm">the anti-lynching bill</b>. A few Black Americans entered the administration, like <b class="prs" data-p="bethune">Mary McLeod Bethune</b>, but unemployment only truly vanished with <strong>the war</strong> and its arms orders.'],
]
for _ti, _c in zip(TEXTE['en']['idees'], COURS_EN):
    _ti['cours'] = _c


def _e(quand, titre, visuel, recit, en):
    return {'quand': quand, 'titre': titre, 'visuel': visuel, 'recit': recit, 'en': en}


EXPL_FR = [
    [_e('Washington · mai-juillet 1932', 'La Bonus Army',
        [('frise', [('28 juillet 1932', 'L’armée chasse les vétérans et brûle leur camp d’Anacostia.', True),
                    ('Juin 1932', 'Le Sénat rejette la prime : des milliers d’hommes restent sur place.', False),
                    ('Mai 1932', 'Les premiers anciens combattants arrivent à Washington.', False)])],
        'Les vétérans de la Grande Guerre avaient reçu en 1924 des certificats de prime, payables seulement en 1945. Ruinés, ils veulent être payés tout de suite. Ils campent avec leurs familles sur les berges de l’Anacostia et dans des immeubles vides. Quand l’armée intervient, avec cavalerie, chars et gaz lacrymogènes, l’image d’un président qui lance des soldats contre d’anciens <b>combattants</b> choque le pays et pèse lourd à l’élection de novembre.',
        'In 1932 the army drove thousands of veterans out of Washington: Hoover’s image as a president indifferent to suffering was sealed.'),
     _e('Washington · 12 mars 1933', 'La première « causerie au coin du feu »',
        [('chiffres', [('12 mars', 'un dimanche soir, à la radio', False), ('13 mars', 'les banques saines rouvrent', True),
                       ('2 semaines', 'et plus de la moitié de l’argent retiré est revenu', False)])],
        'Après plusieurs jours de fermeture générale, Roosevelt explique en quinze minutes, avec des mots simples, comment fonctionne une banque et pourquoi les établissements qui rouvrent sont <b>sûrs</b>. Il ne promet pas un miracle : il demande aux Américains de ne pas céder à la <b>panique</b>. Le ton, direct et familier, deviendra sa marque : il parlera ainsi au pays tout au long de ses mandats.',
        'Roosevelt’s first fireside chat of 1933 showed that a president could restore confidence simply by explaining things.')],
    [_e('Vallées et forêts du pays · 1933-1942', 'Le Civilian Conservation Corps',
        [('chiffres', [('18-25 ans', 'les jeunes recrutés', False), ('30 $', 'de salaire par mois, dont 25 envoyés à la famille', True),
                       ('3 Md', 'd’arbres plantés selon les estimations', False)])],
        'Des camps dirigés par l’armée logent les jeunes engagés, qui plantent des arbres, ouvrent des sentiers, construisent des digues contre l’érosion et des refuges dans les parcs nationaux. Presque tout le salaire part chez les <b>parents</b> : un jeune qui n’avait aucun avenir fait vivre une famille entière. Le Corps montre l’idée du New Deal en petit : mettre au travail ceux que l’économie n’emploie plus.',
        'The Civilian Conservation Corps put jobless young men to work on the land and sent their wages home to their families.'),
     _e('Vallée du Tennessee · 1933-1936', 'La Tennessee Valley Authority',
        [('liste', 'Ce que la TVA doit faire de la vallée', ['Retenir les crues du fleuve', 'Produire de l’électricité à bas prix',
                                                           'Rendre le fleuve navigable', 'Reboiser et fournir des engrais aux paysans'], 1)],
        'Créée en 1933, la TVA aménage tout le bassin du fleuve Tennessee, qui traverse plusieurs États. Son premier grand chantier, le barrage de Norris, porte le nom du sénateur du Nebraska qui s’est battu des années pour ce projet. À l’époque, environ une ferme américaine sur dix a le <b>courant</b> ; en 1935, Roosevelt crée aussi une agence chargée d’électrifier les campagnes, et les coopératives rurales se multiplient.',
        'The TVA showed that a public agency could develop a whole region, with cheap electricity as its flagship.')],
    [_e('Congrès · 1933-1935', 'Le plan Townsend',
        [('duo', ('Le plan Townsend', '200 $ par mois à chaque Américain de plus de 60 ans, à dépenser dans le mois.'),
                 ('La loi de 1935', 'Une pension plus modeste, financée par des cotisations, à partir de 65 ans.'))],
        'Francis Townsend, un médecin californien, réclame une pension généreuse à condition qu’elle soit dépensée dans le mois, pour relancer l’économie. Le plan est irréaliste, mais il prouve que les vieux pauvres sont devenus une <b>force politique</b>. Roosevelt saisit l’occasion pour proposer un système sérieux, plus <b>modeste</b>, avant que la rue ne dicte le sien.',
        'The Townsend Plan was unworkable, but it forced Roosevelt to deliver a real pension system.'),
     _e('Ludlow (Vermont) · 31 janvier 1940', 'Ida May Fuller, le premier chèque',
        [('chiffres', [('24,75 $', 'cotisés en trois ans de travail', False), ('22,54 $', 'son premier chèque mensuel', True),
                       ('22 889 $', 'reçus en tout, jusqu’à sa mort à 100 ans', False)])],
        'Ancienne institutrice devenue secrétaire d’un cabinet d’avocats du Vermont, elle prend sa retraite fin 1939. Elle touche bien plus qu’elle n’a versé, car le système vient de naître et ce sont les cotisations des <b>actifs</b> qui paient les pensions du moment. Ce principe, la répartition, fait la force de la retraite, mais aussi sa fragilité quand les actifs deviennent moins nombreux que les retraités.',
        'Ida May Fuller collected the first monthly Social Security check in 1940, and in the end received almost a thousand times what she had paid in.')],
    [_e('Sénat · 1933-1934', 'Les auditions du procureur Pecora',
        [('frise', [('1934', 'Naissance de la SEC, chargée de surveiller la Bourse.', True),
                    ('Juin 1933', 'Loi Glass-Steagall : fin du mélange entre dépôts et spéculation.', False),
                    ('Mai 1933', 'J. P. Morgan fils témoigne au Sénat.', False)])],
        'Ferdinand Pecora est un procureur new-yorkais engagé par la commission bancaire du Sénat. Sous serment, il interroge les patrons des grandes banques. Morgan, le plus puissant, doit reconnaître qu’il n’a pas payé d’impôt sur le revenu certaines années de crise. Le patron de la National City Bank, Charles Mitchell, avoue ses revenus et la vente d’actions à un proche pour éviter l’impôt, et quitte la présidence de sa banque. La <b>colère publique</b> rend les réformes de la finance politiquement faciles à voter.',
        'The Pecora hearings of 1933 turned public anger at the banks into the laws that regulated Wall Street.'),
     _e('Michigan · décembre 1936-février 1937', 'La grève sur le tas de Flint',
        [('chiffres', [('44 jours', 'd’occupation des usines', False), ('11 janv. 1937', 'la police est repoussée devant l’usine n° 2', False),
                       ('11 févr.', 'General Motors reconnaît le syndicat UAW', True)])],
        'Dans la ville de General Motors, les ouvriers s’asseyent près de leurs machines et refusent de sortir : tant que l’usine est occupée, l’entreprise ne peut ni produire ni faire venir des remplaçants. Le gouverneur Frank Murphy envoie la Garde nationale, mais pour maintenir l’<b>ordre</b> : il refuse de faire expulser les grévistes. Leur victoire donne confiance à d’autres ouvriers, qui se mettent à leur tour à <b>s’organiser</b>.',
        'The Flint sit-down strike of 1937 showed that, under the Wagner Act, workers could force a giant company to bargain.')],
    [_e('Arkansas · juillet 1934', 'Le syndicat des métayers',
        [('duo', ('Les propriétaires', 'Touchent de l’argent de l’État pour cultiver moins de coton, et renvoient leurs métayers.'),
                 ('Les métayers', 'Fondent un syndicat, Noirs et Blancs ensemble, pour toucher leur part et ne plus être chassés.'))],
        'Le syndicat naît près de Tyronza, quand un grand propriétaire jette dehors des familles de métayers. À une époque où le Sud sépare strictement les races, des paysans pauvres noirs et blancs décident de se battre <b>ensemble</b> : leur ennemi commun est le propriétaire. Menacés et battus, ils attirent l’attention de la presse du Nord, et plusieurs commissions d’enquête sont créées en 1936.',
        'The Southern Tenant Farmers’ Union showed that the New Deal’s farm aid pushed the poorest farmers off the land.'),
     _e('Sénat · 1934-1935', 'Le projet de loi contre les lynchages',
        [('liste', 'Ce que prévoyait le projet Costigan-Wagner', ['Des amendes pour les comtés où un lynchage a lieu',
                                                              'L’intervention de la justice fédérale quand le shérif ne fait rien',
                                                              'Des sanctions pour les policiers qui laissent faire'], 0)],
        'Les sénateurs Costigan et Wagner le déposent à la demande de la NAACP, dirigée par Walter White. Eleanor Roosevelt le soutient, mais le président refuse de s’engager : il craint que les sénateurs du Sud, qui président les grandes commissions, ne bloquent <b>toutes ses autres lois</b>. Le projet meurt sans être voté. Le New Deal avance, mais la <b>question raciale</b> est mise de côté pour sauver la coalition qui le porte.',
        'The failure of the Costigan-Wagner bill showed the limits of the New Deal coalition: Roosevelt needed Southern votes more than he wanted to confront lynching.')],
]
for _ti, _ex in zip(TEXTE['fr']['idees'], EXPL_FR):
    _ti['expl'] = _ex

TEXTE['fr']['personnes'] = {
    'hoover': {'nom': 'Herbert Hoover', 'role': 'Président des États-Unis · 1929-1933', 'img': 'p_hoover', 'cadre': '50% 30%',
               'visuel': [('frise', [('8 nov. 1932', 'Il perd l’élection face à Roosevelt.', True),
                                     ('Janv. 1932', 'Il crée une société publique de prêts aux banques et aux chemins de fer.', False),
                                     ('Oct. 1929', 'Le krach survient sept mois après son entrée en fonctions.', False)])],
               'recit': 'Ingénieur devenu ministre du Commerce, il préside au krach. Il n’est pas inactif, mais il refuse que Washington <b>secoure directement</b> les chômeurs : à ses yeux, c’est l’affaire des communes, des États et de la charité. Il paie cet échec dans les urnes, et son nom reste attaché aux bidonvilles de la crise, les « Hoovervilles ».',
               'en': 'Hoover believed that relief belonged to charity and local government: the Depression showed that this was not enough.'},
    'roosevelt': {'nom': 'Franklin D. Roosevelt', 'role': 'Président des États-Unis · 1933-1945', 'img': 'p_roosevelt', 'cadre': '50% 30%',
                  'visuel': [('frise', [('4 mars 1933', 'Investiture : « la seule chose que nous devons craindre, c’est la peur elle-même ».', True),
                                        ('8 nov. 1932', 'Élu contre Hoover, il emporte 42 États sur 48.', False)])],
                  'recit': 'Gouverneur de New York, il prend ses fonctions au plus fort de la panique bancaire. Son style tient moins à une doctrine qu’à l’<b>expérimentation</b> : essayer une mesure et, si elle échoue, en tenter une autre. Il parle directement au pays par la radio et fait du pouvoir fédéral l’outil de la reprise.',
                  'en': 'Roosevelt turned the federal government from a bystander into the main actor of the recovery.'},
    'perkins': {'nom': 'Frances Perkins', 'role': 'Ministre du Travail · 1933-1945', 'img': 'p_perkins', 'cadre': '50% 40%',
                'visuel': [('frise', [('22 janv. 1935', 'Elle défend le projet de loi devant la commission de la Chambre.', True),
                                      ('1933', 'Roosevelt la nomme ministre du Travail.', False),
                                      ('25 mars 1911', 'Elle assiste à l’incendie de l’usine Triangle : 146 morts.', False)])],
                'recit': 'Première femme membre d’un gouvernement américain, elle tire de l’incendie de l’usine Triangle une conviction : l’État doit <b>protéger les travailleurs</b>. Elle préside le comité qui prépare la loi, puis en défend le texte devant le Congrès. Son nom reste lié aux grandes lois sociales de l’époque.',
                'en': 'Frances Perkins, the first woman in a US cabinet, drove the creation of Social Security.'},
    'wagner': {'nom': 'Robert Wagner', 'role': 'Sénateur démocrate de New York · 1927-1949', 'img': 'p_wagner', 'cadre': '50% 30%',
               'visuel': [('duo', ('Avant la loi', 'Un patron peut renvoyer un ouvrier syndiqué et ignorer ses délégués.'),
                                  ('Après la loi', 'Il doit négocier, et une agence fédérale juge les plaintes.'))],
               'recit': 'Auteur de la loi de 1935 sur les relations de travail, il fait reconnaître aux salariés le droit de choisir leur syndicat et de négocier collectivement. Une agence, le National Labor Relations Board, est chargée de le <b>faire respecter</b>. Sa loi donne aux syndicats l’appui de l’État, ce que les patrons ne lui pardonneront pas.',
               'en': 'Senator Wagner’s 1935 law gave unions the backing of the federal government.'},
    'bethune': {'nom': 'Mary McLeod Bethune', 'role': 'Conseillère du président · 1875-1955', 'img': 'p_bethune', 'cadre': '50% 30%',
                'visuel': [('frise', [('1936', 'Elle prend la tête de la division des Affaires noires de la NYA.', True),
                                      ('Déc. 1935', 'Elle fonde le Conseil national des femmes noires.', False)])],
                'recit': 'À la tête de la division des Affaires noires de la National Youth Administration, l’agence qui aide les jeunes à étudier et à travailler, elle est la première femme noire à diriger un service fédéral. Elle anime aussi le « cabinet noir », groupe informel de conseillers noirs de l’administration, qui plaident pour que les aides du New Deal <b>atteignent aussi les Noirs</b>.',
                'en': 'Mary McLeod Bethune led the informal “Black Cabinet” that pushed the New Deal to reach Black Americans.'},
}

EXPL_EN = [
    [_e('Washington · May-July 1932', 'The Bonus Army',
        [('frise', [('28 July 1932', 'The army drives the veterans out and burns their Anacostia camp.', True),
                    ('June 1932', 'The Senate rejects the bonus: thousands of men stay on.', False),
                    ('May 1932', 'The first veterans arrive in Washington.', False)])],
        'First World War veterans had been given bonus certificates in 1924, payable only in 1945. Ruined, they wanted to be paid at once. They camped with their families on the banks of the Anacostia and in empty buildings. When the army moved in, with cavalry, tanks and tear gas, the image of a president sending soldiers against former <b>servicemen</b> shocked the country and weighed heavily in the November election.',
        'In 1932 the army drove thousands of veterans out of Washington: Hoover’s image as a president indifferent to suffering was sealed.'),
     _e('Washington · 12 March 1933', 'The first “fireside chat”',
        [('chiffres', [('12 March', 'a Sunday evening, on the radio', False), ('13 March', 'the sound banks reopen', True),
                       ('2 weeks', 'and more than half the withdrawn cash is back', False)])],
        'After several days of general closure, Roosevelt explained in fifteen minutes, in simple words, how a bank works and why the banks reopening were <b>safe</b>. He did not promise a miracle: he asked Americans not to give in to <b>panic</b>. The direct, familiar tone became his trademark: he would speak to the country this way throughout his terms.',
        'Roosevelt’s first fireside chat of 1933 showed that a president could restore confidence simply by explaining things.')],
    [_e('Valleys and forests across the country · 1933-1942', 'The Civilian Conservation Corps',
        [('chiffres', [('Ages 18-25', 'the young recruits', False), ('$30', 'a month in pay, $25 of it sent home', True),
                       ('3 bn', 'trees planted, by some estimates', False)])],
        'Army-run camps housed the young recruits, who planted trees, cut trails, built dams against erosion and shelters in the national parks. Almost all the pay went to their <b>parents</b>: a young man with no future kept a whole family going. The Corps shows the New Deal idea in miniature: put to work those whom the economy no longer employs.',
        'The Civilian Conservation Corps put jobless young men to work on the land and sent their wages home to their families.'),
     _e('Tennessee Valley · 1933-1936', 'The Tennessee Valley Authority',
        [('liste', 'What the TVA was to do for the valley', ['Hold back the river’s floods', 'Produce cheap electricity',
                                                            'Make the river navigable', 'Replant forests and supply fertiliser to farmers'], 1)],
        'Created in 1933, the TVA developed the whole basin of the Tennessee River, which crosses several states. Its first major project, Norris Dam, is named after the Nebraska senator who fought for years for the idea. At the time, about one American farm in ten had <b>electric power</b>; in 1935, Roosevelt also created an agency to electrify the countryside, and rural cooperatives multiplied.',
        'The TVA showed that a public agency could develop a whole region, with cheap electricity as its flagship.')],
    [_e('Congress · 1933-1935', 'The Townsend Plan',
        [('duo', ('The Townsend Plan', '$200 a month for every American over 60, to be spent within the month.'),
                 ('The 1935 law', 'A more modest pension, paid for by contributions, from age 65.'))],
        'Francis Townsend, a California doctor, demanded a generous pension on condition that it be spent within the month, to restart the economy. The plan was unrealistic, but it proved that poor old people had become a <b>political force</b>. Roosevelt seized the moment to propose a serious, more <b>modest</b> system before the street dictated its own.',
        'The Townsend Plan was unworkable, but it forced Roosevelt to deliver a real pension system.'),
     _e('Ludlow, Vermont · 31 January 1940', 'Ida May Fuller, the first check',
        [('chiffres', [('$24.75', 'paid in over three working years', False), ('$22.54', 'her first monthly check', True),
                       ('$22,889', 'received in all, until her death at 100', False)])],
        'A former schoolteacher who became a law firm’s legal secretary in Vermont, she retired at the end of 1939. She received far more than she had paid in, because the system was brand new and the <b>working</b> generation’s contributions paid the pensions of the day. This principle, pay-as-you-go, is the strength of the pension system, but also its weakness when workers become fewer than retirees.',
        'Ida May Fuller collected the first monthly Social Security check in 1940, and in the end received almost a thousand times what she had paid in.')],
    [_e('Senate · 1933-1934', 'Prosecutor Pecora’s hearings',
        [('frise', [('1934', 'The SEC is born, to supervise the stock market.', True),
                    ('June 1933', 'Glass-Steagall Act: deposits and speculation are separated.', False),
                    ('May 1933', 'J. P. Morgan Jr. testifies before the Senate.', False)])],
        'Ferdinand Pecora was a New York prosecutor hired by the Senate banking committee. Under oath, he questioned the heads of the big banks. Morgan, the most powerful, had to admit he paid no income tax in some Depression years. The head of National City Bank, Charles Mitchell, confessed his earnings and the sale of shares to a relative to avoid tax, and left the chairmanship of his bank. <b>Public anger</b> made financial reform politically easy to pass.',
        'The Pecora hearings of 1933 turned public anger at the banks into the laws that regulated Wall Street.'),
     _e('Michigan · December 1936-February 1937', 'The Flint sit-down strike',
        [('chiffres', [('44 days', 'of occupying the plants', False), ('11 Jan. 1937', 'police are driven off at Plant No. 2', False),
                       ('11 Feb.', 'General Motors recognises the UAW union', True)])],
        'In the General Motors town, workers sat down by their machines and refused to leave: as long as the plant was occupied, the company could neither produce nor bring in replacements. Governor Frank Murphy sent in the National Guard, but to keep the <b>peace</b>: he refused to have the strikers evicted. Their victory gave confidence to other workers, who began to <b>organise</b> in turn.',
        'The Flint sit-down strike of 1937 showed that, under the Wagner Act, workers could force a giant company to bargain.')],
    [_e('Arkansas · July 1934', 'The sharecroppers’ union',
        [('duo', ('The landowners', 'Get state money to grow less cotton, and evict their sharecroppers.'),
                 ('The sharecroppers', 'Form a union, Black and white together, to get their share and stop being thrown out.'))],
        'The union was born near Tyronza, when a big landowner threw families of sharecroppers out of their homes. At a time when the South kept the races strictly apart, poor Black and white farmers decided to fight <b>together</b>: their common enemy was the landlord. Threatened and beaten, they drew the attention of the Northern press, and several commissions of inquiry were set up in 1936.',
        'The Southern Tenant Farmers’ Union showed that the New Deal’s farm aid pushed the poorest farmers off the land.'),
     _e('Senate · 1934-1935', 'The anti-lynching bill',
        [('liste', 'What the Costigan-Wagner bill provided', ['Fines for counties where a lynching takes place',
                                                            'Federal prosecution when the sheriff does nothing',
                                                            'Penalties for police who let it happen'], 0)],
        'Senators Costigan and Wagner introduced it at the request of the NAACP, led by Walter White. Eleanor Roosevelt backed it, but the president refused to commit: he feared that Southern senators, who chaired the major committees, would block <b>all his other bills</b>. The bill died without a vote. The New Deal moved forward, but the <b>racial question</b> was set aside to save the coalition that carried it.',
        'The failure of the Costigan-Wagner bill showed the limits of the New Deal coalition: Roosevelt needed Southern votes more than he wanted to confront lynching.')],
]
for _ti, _ex in zip(TEXTE['en']['idees'], EXPL_EN):
    _ti['expl'] = _ex

TEXTE['en']['personnes'] = {
    'hoover': {'nom': 'Herbert Hoover', 'role': 'President of the United States · 1929-1933', 'img': 'p_hoover', 'cadre': '50% 30%',
               'visuel': [('frise', [('8 Nov. 1932', 'He loses the election to Roosevelt.', True),
                                     ('Jan. 1932', 'He creates a public lender to banks and railroads.', False),
                                     ('Oct. 1929', 'The crash comes seven months into his term.', False)])],
               'recit': 'An engineer turned Commerce Secretary, he presided over the crash. He was not idle, but he refused to let Washington <b>relieve the jobless directly</b>: in his eyes, that was a matter for towns, states and charity. He paid for this failure at the polls, and his name stayed attached to the shantytowns of the crisis, the “Hoovervilles”.',
               'en': 'Hoover believed that relief belonged to charity and local government: the Depression showed that this was not enough.'},
    'roosevelt': {'nom': 'Franklin D. Roosevelt', 'role': 'President of the United States · 1933-1945', 'img': 'p_roosevelt', 'cadre': '50% 30%',
                  'visuel': [('frise', [('4 Mar. 1933', 'Inauguration: “the only thing we have to fear is fear itself”.', True),
                                        ('8 Nov. 1932', 'Elected against Hoover, he wins 42 states out of 48.', False)])],
                  'recit': 'Governor of New York, he took office at the height of the banking panic. His style owed less to a doctrine than to <b>experimentation</b>: try a measure and, if it fails, try another. He spoke to the country directly by radio and made the federal government the tool of recovery.',
                  'en': 'Roosevelt turned the federal government from a bystander into the main actor of the recovery.'},
    'perkins': {'nom': 'Frances Perkins', 'role': 'Secretary of Labor · 1933-1945', 'img': 'p_perkins', 'cadre': '50% 40%',
                'visuel': [('frise', [('22 Jan. 1935', 'She defends the bill before a House committee.', True),
                                      ('1933', 'Roosevelt appoints her Secretary of Labor.', False),
                                      ('25 Mar. 1911', 'She witnesses the Triangle factory fire: 146 dead.', False)])],
                'recit': 'The first woman in a US cabinet, she drew from the Triangle fire a conviction: the state must <b>protect workers</b>. She chaired the committee that prepared the law, then defended its text before Congress. Her name remains tied to the great social laws of the era.',
                'en': 'Frances Perkins, the first woman in a US cabinet, drove the creation of Social Security.'},
    'wagner': {'nom': 'Robert Wagner', 'role': 'Democratic Senator from New York · 1927-1949', 'img': 'p_wagner', 'cadre': '50% 30%',
               'visuel': [('duo', ('Before the law', 'An employer can fire a union worker and ignore the delegates.'),
                                  ('After the law', 'He must bargain, and a federal agency rules on complaints.'))],
               'recit': 'Author of the 1935 labor relations law, he won workers the right to choose their union and bargain collectively. An agency, the National Labor Relations Board, was set up to <b>enforce it</b>. His law gave unions the backing of the state, which employers would never forgive.',
               'en': 'Senator Wagner’s 1935 law gave unions the backing of the federal government.'},
    'bethune': {'nom': 'Mary McLeod Bethune', 'role': 'Presidential adviser · 1875-1955', 'img': 'p_bethune', 'cadre': '50% 30%',
                'visuel': [('frise', [('1936', 'She heads the Division of Negro Affairs of the NYA.', True),
                                      ('Dec. 1935', 'She founds the National Council of Negro Women.', False)])],
                'recit': 'Head of the Division of Negro Affairs of the National Youth Administration, the agency that helped young people study and work, she was the first Black woman to lead a federal agency division. She also led the “Black Cabinet”, an informal group of Black advisers in the administration, who pressed for New Deal aid to <b>reach Black Americans too</b>.',
                'en': 'Mary McLeod Bethune led the informal “Black Cabinet” that pushed the New Deal to reach Black Americans.'},
}
