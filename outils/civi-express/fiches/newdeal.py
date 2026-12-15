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
Hoover (portrait officiel 1929-1933, domaine public) ; Roosevelt et Wagner : voir la fin de la docstring si ajoutés.
"""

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
        'hauteur_idees': 600,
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
        'hauteur_idees': 560,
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
