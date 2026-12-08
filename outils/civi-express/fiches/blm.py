"""Fiche express États-Unis n° 23 : Black Lives Matter et les violences policières (décembre 2026).

Faite à la demande du propriétaire (« Fiche 23 »), le 8 décembre 2026, et mise en ligne directement comme les fiches 03 à 22.
Périmètre : le mouvement né en 2013 et la question des violences policières (le système, la vidéo de 2020, le slogan
« Defund the police », l'échec de la loi nationale et le retour de balancier). Ne reprend rien de la fiche 22 (droits
civiques des années 1960), de la fiche 03 (ségrégation) ni de la fiche 02 (monuments confédérés après Charleston et Floyd),
ni les meurtres d'immigrés par l'ICE de la fiche 19.

Faits vérifiés le 8 décembre 2026 (recherche web) :
- Obama, Maison-Blanche, 19 juillet 2013 : « Trayvon Martin could have been me 35 years ago. » (transcription des archives
  de la Maison-Blanche, lue en entier).
- Acquittement de George Zimmerman le 13 juillet 2013 ; message d'Alicia Garza le jour même, mot-dièse de Patrisse Cullors,
  réseau fondé avec Opal Tometi (History.com, NBC, Biography).
- Rapport du ministère de la Justice sur Ferguson, 4 mars 2015 : police tournée vers les recettes (amendes), Noirs = 85 %
  des contrôles routiers et 90 % des contraventions ; pas de poursuites fédérales contre Darren Wilson.
- New York Times, 3 juillet 2020 : entre 15 et 26 millions de manifestants après la mort de George Floyd (sondages Pew,
  Kaiser, Civis), « peut-être le plus grand mouvement de l'histoire des États-Unis ».
- Minneapolis, 2 novembre 2021 : la question 2 (remplacer la police par un service de sécurité publique) est rejetée par
  80 506 voix contre 62 813 (56,2 %).
- Loi George Floyd Justice in Policing : votée par la Chambre le 3 mars 2021 (220 voix contre 212 ; interdiction des prises
  d'étranglement et des mandats sans frapper, fin de l'immunité qualifiée), jamais adoptée par le Sénat.
- Décret 14074 de Biden (mai 2022, base de données des fautes des policiers fédéraux) abrogé par Trump le 20 janvier 2025
  (décret 14148).
- Fresque « Black Lives Matter » de Washington : sa destruction commence le 10 mars 2025, après la proposition de loi du
  républicain Andrew Clyde qui menaçait les fonds fédéraux de la ville (NPR, AP).
- Ministère de la Justice, 21 mai 2025 : abandon des accords judiciaires (« consent decrees ») de Minneapolis et Louisville
  et des enquêtes sur d'autres polices (Phoenix, Memphis…).
- Chauvin reconnu coupable le 20 avril 2021, condamné le 25 juin 2021 à 22 ans et demi.
- Eric Garner, Staten Island, 17 juillet 2014 : prise d'étranglement interdite par la police de New York, « I can't
  breathe » ; pas d'inculpation (grand jury, décembre 2014).
- Breonna Taylor, Louisville, 13 mars 2020 : tuée lors d'une perquisition nocturne ; le grand jury du Kentucky n'inculpe qu'un
  policier, pour les tirs qui ont traversé l'appartement voisin.
- Rodney King : quatre policiers acquittés le 29 avril 1992 ; émeutes de six jours, plus de 50 morts (52 à 63 selon les
  sources).
- Mapping Police Violence, bilan 2025 : au moins 1 314 personnes tuées par la police en 2025 (1 383 en 2024), première baisse
  depuis 2019 ; 0,75 pour 100 000 Noirs contre 0,29 pour 100 000 Blancs (2,6 fois) ; un policier inculpé après environ 4 %
  des homicides.
- Pew, 7 mai 2025 : 52 % des Américains soutiennent Black Lives Matter (67 % en juin 2020) ; 84 % des démocrates, 22 % des
  républicains.
- Sources récentes : MPR News / AP, 19 novembre 2026 (pas de poursuites contre le policier de Madison qui a tué Corey Ruiz) ;
  sénatrice Warren, 19 novembre 2026 (proposition de loi pour protéger les accords judiciaires) ; Signal Cleveland,
  5 novembre 2026 (progrès « indéniables » de la police de Cleveland). Vidéo : WISN 12 (ABC, Milwaukee), oEmbed vérifié.
De mémoire (non revérifié en ligne) : Darnella Frazier, 17 ans, filme la scène ; Joe Biden refuse le slogan « Defund the
police » en juin 2020 ; Zimmerman est un vigile de quartier, pas un policier ; Breonna Taylor, 26 ans, ambulancière ;
le grand jury de Ferguson refuse d'inculper Darren Wilson le 24 novembre 2014.
"""

FICHE = {
    'slug': 'black-lives-matter-et-les-violences-policieres',
    'surligne': 'rgba(60,60,70,.16)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Black Lives Matter',
             'titre_fr': 'Black Lives Matter et les violences policières · Civilisation anglophone',
             'titre_en': 'Black Lives Matter and police violence · Civilisation anglophone',
             'description': ('Fiche express sur Black Lives Matter et les violences policières : un mouvement né en ligne, '
                             'Ferguson, George Floyd, le slogan « Defund the police » et l’échec d’une loi nationale. '
                             'En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '64% 45%'},
    'idees': [
        {'img': 'trayvon', 'cadre': '50% 22%'},
        {'img': 'ferguson', 'cadre': '45% 50%'},
        {'img': 'floyd', 'cadre': '40% 50%'},
        {'img': 'defund', 'cadre': '50% 40%'},
        {'img': 'fresque', 'cadre': '50% 50%'},
    ],
    'images': {
        'heros': 'images/blm-heros.webp',
        'trayvon': 'images/blm-trayvon.webp',
        'ferguson': 'images/blm-ferguson.webp',
        'floyd': 'images/blm-floyd.webp',
        'defund': 'images/blm-defund.webp',
        'fresque': 'images/blm-fresque.webp',
        'article': '../../../../actualites/en/images/ice-smart-glasses.webp',
    },
    'mots': [
        ('police brutality', 'la violence policière'),
        ('the use of force', 'l’usage de la force'),
        ('racial profiling', 'le contrôle au faciès'),
        ('systemic racism', 'le racisme systémique'),
        ('a chokehold', 'une prise d’étranglement'),
        ('a body camera', 'une caméra-piéton'),
        ('to indict', 'inculper'),
        ('qualified immunity', 'l’immunité qualifiée des policiers'),
        ('to defund the police', 'couper les budgets de la police'),
        ('a consent decree', 'un accord de réforme judiciaire'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/ice-smart-glasses-2026.html',
        'img': 'article',
        'alt': 'Veste d’un agent de l’ICE : inscription « Police ICE » et insignes dorés',
        'meta': 'États-Unis · mai 2026',
        'titre': 'L’ICE équipé de lunettes intelligentes de reconnaissance faciale : la surveillance biométrique s’invite dans la rue',
    },
    'sources': [
        {'org': 'MPR News', 'fond': '#e6f1f8', 'coul': '#0b5c8a',
         'liens': [('https://www.mprnews.org/story/2026/11/19/prosecutor-declines-to-charge-white-police-officer-who-fatally-shot-a-black-man-in-wisconsin',
                    'MPR / AP : No charges for the officer who killed Corey Ruiz'),
                   ('https://youtu.be/HO28-F08WNE', '▶ WISN 12 : No criminal charges in Madison police shooting')]},
        {'org': 'U.S. Senate', 'fond': '#efe8f7', 'coul': '#5b3a8f',
         'liens': [('https://www.warren.senate.gov/newsroom/press-releases/warren-strickland-reintroduce-legislation-to-strengthen-law-enforcement-accountability-and-combat-discriminatory-practices',
                    'Senator Warren : A bill to protect police consent decrees')]},
        {'org': 'Signal Cleveland', 'fond': '#fdf0e2', 'coul': '#a3530f',
         'liens': [('https://signalcleveland.org/cleveland-police-reform-undeniable-progress-monitor-consent-decree/',
                    'Signal Cleveland : “Undeniable progress” in police reform')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 23 · à lire en 5 minutes',
        'maj': '8 décembre 2026',
        'titre_h1': 'Black Lives Matter et les violences policières',
        'h1_taille': 56,
        'intro': ('Chaque année, la police américaine tue plus de <strong>mille personnes</strong>, et les Noirs en sont '
                  'victimes bien plus souvent que les Blancs. Depuis 2013, le mouvement Black Lives Matter fait de ces morts '
                  'une question <strong>politique</strong>. Il pose une question qui divise le pays : faut-il réformer la '
                  'police, ou repenser son rôle et rendre les policiers <strong>responsables</strong> de leurs actes ?'),
        'citation': '« Trayvon Martin aurait pu être moi, il y a 35 <span style="white-space:nowrap">ans. »</span>',
        'citation_src': ('Barack Obama, déclaration à la Maison-Blanche après l’acquittement de l’homme qui avait tué Trayvon Martin, '
                         '19 juillet 2013 (« Trayvon Martin could have been me 35 years ago », traduit)'),
        'heros_alt': 'Un jeune manifestant noir, casquette sur la tête, accroché à un poteau sous les plaques de rue de Washington',
        'heros_legende': 'Washington, 2 juin 2020 : un jeune manifestant accroché à un poteau, sous les plaques de rue, pendant les manifestations après la mort de George Floyd.',
        'heros_credit': 'Photo : Yash Mori, CC BY 2.0, via Wikimedia Commons',
        'idees': [
            {'annee': '2013', 'repere': '13 juil. · #BlackLivesMatter',
             'titre': 'Black Lives Matter est né en ligne : c’est un réseau sans chef, pas un parti.',
             'texte': ('Le jour où l’homme qui a tué Trayvon Martin, un adolescent noir désarmé, est <strong>acquitté</strong>, '
                       'trois militantes lancent un mot-dièse. Il devient un <strong>réseau décentralisé</strong> : des groupes '
                       'locaux, des slogans, des vidéos partagées, mais aucun chef unique.'),
             'legende': 'Cleveland (Ohio), juillet 2013 : lors d’un rassemblement de soutien à la famille de Trayvon Martin, un manifestant brandit une pancarte « No justice, no peace » autour d’un drapeau américain à l’envers.',
             'credit': 'Photo : Monique Wingard, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2015', 'repere': '4 mars · Le rapport sur Ferguson',
             'titre': 'Les violences policières ne sont pas des bavures isolées : elles naissent d’un système.',
             'texte': ('À Ferguson, la mort de Michael Brown, 18 ans, tué par un policier, déclenche des émeutes. L’enquête '
                       'fédérale décrit une ville qui se finance par les <strong>amendes</strong> et une police qui vise les '
                       'Noirs : <strong>85 %</strong> des contrôles routiers. Le problème n’est pas un policier, c’est le '
                       '<strong>racisme systémique</strong>.'),
             'legende': 'New York, 25 novembre 2014 : près d’Union Square, au lendemain du refus d’inculper le policier qui a tué Michael Brown, une pancarte « Justice for Mike Brown ».',
             'credit': 'Photo : The All-Nite Images, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2020', 'repere': '25 mai · George Floyd',
             'titre': 'Une vidéo a fait ce que les statistiques ne faisaient pas : soulever tout le pays.',
             'texte': ('Une passante filme Derek Chauvin, genou sur le cou de George Floyd, jusqu’à sa mort. Entre '
                       '<strong>15 et 26 millions</strong> d’Américains manifestent : sans doute le plus grand mouvement de '
                       'l’histoire du pays, repris dans le <strong>monde entier</strong>.'),
             'legende': 'Minneapolis, 31 mai 2020 : devant le magasin Cup Foods, où George Floyd a été tué, une croix « Rest in Power George » et, au fond, une fresque à son effigie.',
             'credit': 'Photo : Lorie Shaull, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2021', 'repere': '2 nov. · Le vote de Minneapolis',
             'titre': '« Defund the police » a divisé le camp de la réforme et armé ses adversaires.',
             'texte': ('Le slogan demande de prendre de l’argent à la police pour le donner au <strong>social</strong> et à la '
                       'santé mentale. Les républicains en font un épouvantail, Joe Biden le rejette. À Minneapolis même, '
                       '<strong>56 %</strong> des électeurs refusent de remplacer la police.'),
             'legende': 'Baltimore, 12 juin 2020 : une militante prend la parole devant l’hôtel de ville, lors d’un rassemblement « Defund the police, fund the people ».',
             'credit': 'Photo : Elvert Barnes, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '10 mars · La fresque effacée',
             'titre': 'Sans loi nationale, les réformes dépendent de qui gouverne : le balancier est reparti.',
             'texte': ('La loi George Floyd, qui interdisait les <strong>prises d’étranglement</strong> et limitait '
                       'l’immunité des policiers, passe à la Chambre en 2021 puis meurt au Sénat. Revenu au pouvoir, Trump '
                       'défait les mesures de Biden ; à Washington, la fresque « Black Lives Matter » est '
                       '<strong>effacée</strong>.'),
             'legende': 'Washington, 10 mars 2025 : des ouvriers détruisent la place Black Lives Matter, sur la 16e Rue, face à la Maison-Blanche qu’on voit au fond.',
             'credit': 'Photo : G. Edward Johnson, CC BY 4.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Personnes tuées par la police', 'grand': '1 314',
             'barres': [('2024', '1 383', 1383, 'e'), ('2025', '1 314', 1314, 'r')],
             'texte': ('Plus de <strong>trois morts par jour</strong>, presque toujours par balle : 2025 marque la première '
                       '<strong>baisse</strong> depuis 2019.')},
            {'etiquette': 'Tués par la police, pour 100 000 habitants', 'grand': '× 2,6',
             'barres': [('Noirs', '0,75', 0.75, 'r'), ('Blancs', '0,29', 0.29, 'e')],
             'texte': ('Un Noir court bien plus de risques qu’un Blanc d’être tué par un policier : la sécurité est aussi '
                       'une <strong>question raciale</strong>.')},
            {'etiquette': 'Homicides suivis de l’inculpation du policier', 'grand': '4 %',
             'barres': [('Inculpé', '4 %', 4, 'r'), ('Pas inculpé', '96 %', 96, 'e')],
             'texte': ('Le policier est presque toujours jugé en <strong>légitime défense</strong> : la condamnation de '
                       'Chauvin reste une <strong>exception</strong>.')},
            {'etiquette': 'Américains qui soutiennent Black Lives Matter', 'grand': '52 %',
             'barres': [('2020', '67 %', 67, 'e'), ('2025', '52 %', 52, 'r')],
             'texte': ('Le soutien recule et se <strong>polarise</strong> : 84 % des démocrates, mais seulement 22 % des '
                       '<strong>républicains</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : la police doit-elle rendre des comptes ?',
        'sens': {'v': '▲ Justice est rendue', 'r': '▼ Pas de justice'},
        'dates': [
            {'date': '21 mai 2025', 'sens': 'r', 'titre': 'Washington renonce à réformer deux polices',
             'texte': ('Le ministère de la Justice abandonne les <strong>accords de réforme</strong> prévus pour les polices '
                       'de Minneapolis et de Louisville et classe ses enquêtes sur d’autres villes.')},
            {'date': '20 avr. 2021', 'sens': 'v', 'titre': 'Derek Chauvin reconnu coupable',
             'texte': ('Le policier est jugé coupable du <strong>meurtre</strong> de George Floyd, puis condamné à '
                       '<strong>22 ans et demi</strong> de prison.')},
            {'date': '13 mars 2020', 'sens': 'r', 'titre': 'Breonna Taylor tuée chez elle',
             'texte': ('Des policiers de Louisville tirent pendant une <strong>perquisition</strong> de nuit. Un seul est '
                       'inculpé, pour des balles qui ont traversé chez les <strong>voisins</strong>.')},
            {'date': '17 juil. 2014', 'sens': 'r', 'titre': '« I can’t breathe »',
             'texte': ('À New York, Eric Garner meurt après une prise d’étranglement <strong>interdite</strong> par la police. '
                       'Ses derniers mots deviennent un <strong>slogan</strong>.')},
            {'date': '29 avr. 1992', 'sens': 'r', 'titre': 'Los Angeles s’embrase',
             'texte': ('Quatre policiers filmés en train de frapper Rodney King sont <strong>acquittés</strong>. Les émeutes '
                       'font plus de <strong>50 morts</strong>.')},
        ],
        'article_resume': ('Des agents de la Border Patrol filment des <strong>manifestants</strong> avec des lunettes connectées ; '
                           'l’application de <strong>reconnaissance faciale</strong> de l’ICE a déjà servi plus de 100 000 '
                           'fois.'),
        'sources': [
            {'date': '19 nov. 2026',
             'texte': ('Pas de poursuites contre le policier de Madison qui a tué Corey Ruiz, un Noir de 38 ans : la police de '
                       'la ville n’a pas de <strong>caméras-piétons</strong>.')},
            {'date': '19 nov. 2026',
             'texte': ('Des élus démocrates du Congrès veulent protéger par la loi les <strong>accords de réforme</strong> des polices, '
                       'abandonnés par le ministère de la Justice.')},
            {'date': '5 nov. 2026',
             'texte': ('À Cleveland, les contrôleurs voient des progrès « <strong>indéniables</strong> » : la ville espère sortir '
                       'de la tutelle fédérale.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 23 · 5-minute read',
        'maj': '8 December 2026',
        'titre_h1': 'Black Lives Matter and police violence',
        'h1_taille': 56,
        'intro': ('Every year, American police kill more than <strong>a thousand people</strong>, and Black Americans are '
                  'killed far more often than white Americans. Since 2013, the Black Lives Matter movement has turned these '
                  'deaths into a <strong>political</strong> issue. It raises a question that divides the country: should '
                  'the police be reformed, or should their role be rethought and officers held '
                  '<strong>accountable</strong>?'),
        'citation': '“Trayvon Martin could have been me 35 years <span style="white-space:nowrap">ago.”</span>',
        'citation_src': 'Barack Obama, statement at the White House after the acquittal of the man who shot Trayvon Martin, 19 July 2013',
        'heros_alt': 'A young Black protester in a cap clinging to a pole beneath Washington street signs',
        'heros_legende': 'Washington, 2 June 2020: a young protester clings to a pole beneath the street signs, during the protests after George Floyd’s death.',
        'heros_credit': 'Photo: Yash Mori, CC BY 2.0, via Wikimedia Commons',
        'idees': [
            {'annee': '2013', 'repere': '13 July · #BlackLivesMatter',
             'titre': 'Black Lives Matter was born online: it is a leaderless network, not a party.',
             'texte': ('On the day the man who shot Trayvon Martin, an unarmed Black teenager, is <strong>acquitted</strong>, '
                       'three activists start a hashtag. It grows into a <strong>decentralized network</strong>: local '
                       'groups, slogans, shared videos, but no single leader.'),
             'legende': 'Cleveland, Ohio, July 2013: at a rally in support of Trayvon Martin’s family, a protester holds a “No justice, no peace” sign around an upside-down American flag.',
             'credit': 'Photo: Monique Wingard, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2015', 'repere': '4 March · The Ferguson report',
             'titre': 'Police violence is not a series of isolated blunders: it comes from a system.',
             'texte': ('In Ferguson, the death of Michael Brown, 18, shot by a police officer, sparks riots. The federal '
                       'investigation describes a city that funds itself through <strong>fines</strong> and a police force '
                       'that targets Black residents: <strong>85%</strong> of traffic stops. The problem is not one officer, '
                       'it is <strong>systemic racism</strong>.'),
             'legende': 'New York, 25 November 2014: near Union Square, the day after the decision not to charge the officer who killed Michael Brown, a “Justice for Mike Brown” sign.',
             'credit': 'Photo: The All-Nite Images, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2020', 'repere': '25 May · George Floyd',
             'titre': 'A video did what statistics could not: it set the whole country in motion.',
             'texte': ('A bystander films Derek Chauvin kneeling on George Floyd’s neck until he dies. Between '
                       '<strong>15 and 26 million</strong> Americans take to the streets: probably the largest movement in '
                       'the nation’s history, echoed <strong>around the world</strong>.'),
             'legende': 'Minneapolis, 31 May 2020: outside the Cup Foods store where George Floyd was killed, a “Rest in Power George” cross and, behind it, a mural of his face.',
             'credit': 'Photo: Lorie Shaull, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2021', 'repere': '2 Nov · The Minneapolis vote',
             'titre': '“Defund the police” split the reform camp and handed its opponents a weapon.',
             'texte': ('The slogan calls for moving money from the police to <strong>social services</strong> and mental '
                       'health. Republicans turn it into a bogeyman, Joe Biden rejects it. In Minneapolis itself, '
                       '<strong>56%</strong> of voters refuse to replace the police.'),
             'legende': 'Baltimore, 12 June 2020: an activist speaks outside City Hall at a “Defund the police, fund the people” rally.',
             'credit': 'Photo: Elvert Barnes, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '10 March · The mural erased',
             'titre': 'Without a national law, reforms depend on who governs: the pendulum has swung back.',
             'texte': ('The George Floyd Act, which banned <strong>chokeholds</strong> and limited police immunity, passes '
                       'the House in 2021 and then dies in the Senate. Back in power, Trump undoes Biden’s measures; in '
                       'Washington, the “Black Lives Matter” mural is <strong>erased</strong>.'),
             'legende': 'Washington, 10 March 2025: workers tear up Black Lives Matter Plaza, on 16th Street, facing the White House in the background.',
             'credit': 'Photo: G. Edward Johnson, CC BY 4.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'People killed by police', 'grand': '1,314',
             'barres': [('2024', '1,383', 1383, 'e'), ('2025', '1,314', 1314, 'r')],
             'texte': ('More than <strong>three deaths a day</strong>, almost always by gunfire: 2025 brings the first '
                       '<strong>decline</strong> since 2019.')},
            {'etiquette': 'Killed by police, per 100,000 people', 'grand': '× 2.6',
             'barres': [('Black', '0.75', 0.75, 'r'), ('White', '0.29', 0.29, 'e')],
             'texte': ('A Black American is far more likely than a white American to be killed by an officer: public safety '
                       'is also a <strong>racial issue</strong>.')},
            {'etiquette': 'Killings followed by charges against the officer', 'grand': '4%',
             'barres': [('Charged', '4%', 4, 'r'), ('Not charged', '96%', 96, 'e')],
             'texte': ('The officer is almost always found to have acted in <strong>self-defense</strong>: Chauvin’s '
                       'conviction remains the <strong>exception</strong>.')},
            {'etiquette': 'Americans who support Black Lives Matter', 'grand': '52%',
             'barres': [('2020', '67%', 67, 'e'), ('2025', '52%', 52, 'r')],
             'texte': ('Support has fallen and become <strong>partisan</strong>: 84% of Democrats, but only 22% of '
                       '<strong>Republicans</strong>.')},
        ],
        'dates_s': 'most recent first: should the police be held to account?',
        'sens': {'v': '▲ Justice is done', 'r': '▼ No justice'},
        'dates': [
            {'date': '21 May 2025', 'sens': 'r', 'titre': 'Washington gives up on reforming two police forces',
             'texte': ('The Justice Department drops the <strong>consent decrees</strong> planned for the Minneapolis and '
                       'Louisville police and closes its investigations into other cities.')},
            {'date': '20 Apr 2021', 'sens': 'v', 'titre': 'Derek Chauvin found guilty',
             'texte': ('The officer is convicted of the <strong>murder</strong> of George Floyd, then sentenced to '
                       '<strong>22 and a half years</strong> in prison.')},
            {'date': '13 Mar 2020', 'sens': 'r', 'titre': 'Breonna Taylor killed in her home',
             'texte': ('Louisville officers open fire during a night-time <strong>raid</strong>. Only one is charged, for '
                       'shots that went into the <strong>neighbors’</strong> apartment.')},
            {'date': '17 July 2014', 'sens': 'r', 'titre': '“I can’t breathe”',
             'texte': ('In New York, Eric Garner dies after a chokehold <strong>banned</strong> by the police department. His '
                       'last words become a <strong>rallying cry</strong>.')},
            {'date': '29 Apr 1992', 'sens': 'r', 'titre': 'Los Angeles goes up in flames',
             'texte': ('Four officers filmed beating Rodney King are <strong>acquitted</strong>. The riots leave more than '
                       '<strong>50 dead</strong>.')},
        ],
        'article_resume': ('Border Patrol agents film <strong>protesters</strong> with smart glasses; ICE’s '
                           '<strong>facial recognition</strong> app has already been used more than 100,000 times.'),
        'sources': [
            {'date': '19 Nov 2026',
             'texte': ('No charges for the Madison officer who killed Corey Ruiz, a 38-year-old Black man: the city’s police '
                       'wear no <strong>body cameras</strong>.')},
            {'date': '19 Nov 2026',
             'texte': ('Democratic lawmakers want to protect police <strong>consent decrees</strong> by law, after the Justice '
                       'Department dropped them.')},
            {'date': '5 Nov 2026',
             'texte': ('In Cleveland, monitors see “<strong>undeniable</strong>” progress: the city hopes to end federal '
                       'oversight.')},
        ],
    },
}
