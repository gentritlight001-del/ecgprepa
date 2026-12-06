"""Fiche express États-Unis n° 06 : Le 11 septembre (décembre 2026).

Faite à la demande du propriétaire (« fiche 06 »), le 6 décembre 2026. La fiche d'actualité « 25 ans après le
11-Septembre » (sujets/) traite la mémoire, l'État sécuritaire, Guantánamo, le bilan des guerres et la question saoudienne :
cette fiche-ci traite l'événement et la riposte, sans reprendre ses idées, ses chiffres, ses dates ni ses photos.

Faits vérifiés le 6 décembre 2026 (recherche web) :
- 2 977 victimes : 2 753 au World Trade Center, 184 au Pentagone, 40 dans le vol 93 (Mémorial du 11-Septembre, Britannica).
- Gallup : 51 % d'approbation pour Bush du 7 au 10 septembre 2001, 90 % les 21 et 22 septembre, record de Gallup.
- Costs of War (Brown) : environ 940 000 morts directes dans les guerres de l'après-11-Septembre ; 8 000 milliards de dollars.
- Pompiers de New York : 343 morts le 11 septembre ; 409 morts de maladies liées en septembre 2025 (presse locale, ABC 7).
- CDC, 10 septembre 2026 : article du JAMA « Twenty-Five Years After 9/11 » ; plus de 154 000 personnes suivies par le
  programme de santé du WTC en juin 2026 (Newsweek, QMUL, d'après l'article).
- AP, 26 août 2026 : le juge militaire Michael Schrama fixe au 5 juin 2028 le procès de Khalid Cheikh Mohammed et de trois
  coaccusés.
- Roll Call, décembre 2025 : la loi de défense signée le 18 décembre 2025 abroge les autorisations de guerre de 1991 et 2002 ;
  celle de 2001 reste en vigueur, sans date de fin.
- Article du site : Mamdani publie 170 000 pages d'archives sur l'air de Ground Zero (8 septembre 2026).
- Photos : pompiers dans les décombres du World Trade Center (11 septembre 2001, Bibliothèque du Congrès, photographe inconnu,
  domaine public) ;
  façade ouest du Pentagone (11 septembre 2001, US Navy, domaine public) ; Bush parmi les sauveteurs au World Trade Center (14 septembre 2001,
  Maison-Blanche, domaine public) ; statue de Saddam Hussein place Firdos (9 avril 2003, armée américaine, domaine public) ;
  note du 6 août 2001 (document de la Maison-Blanche, domaine public) ; Obama et son équipe dans la Situation Room (1er mai
  2011, Pete Souza, Maison-Blanche, domaine public).
De mémoire (histoire classique, non revérifiée en ligne) : citation de Bush « Either you are with us, or you are with the
terrorists » (20 septembre 2001) ; « Nous sommes tous Américains » (Le Monde, 12 septembre 2001) ; article 5 de l'OTAN invoqué
pour la première fois le 12 septembre 2001 ; début des frappes en Afghanistan le 7 octobre 2001 ; invasion de l'Irak le
20 mars 2003 ; rapport de la Commission du 11-Septembre le 22 juillet 2004 et formule « failure of imagination » ; directeur
du renseignement national créé fin 2004 ; mort de Ben Laden le 2 mai 2011 à Abbottabad ; califat de l'État islamique
proclamé en 2014 ; renfort en Irak annoncé le 10 janvier 2007 ; discours de West Point du 1er décembre 2009 (30 000 soldats) ;
départ des derniers soldats d'Irak le 18 décembre 2011 ; premières frappes contre l'État islamique le 8 août 2014 ; accord
de Doha du 29 février 2020 ; autorisation de guerre signée le 18 septembre 2001 ; Khalid Cheikh Mohammed à Guantánamo
depuis 2006.
"""

FICHE = {
    'slug': 'le-11-septembre',
    'surligne': 'rgba(90,100,120,.22)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Le 11 septembre',
             'titre_fr': 'Le 11 septembre · Civilisation anglophone',
             'titre_en': 'September 11 · Civilisation anglophone',
             'description': ('Fiche express sur le 11 septembre 2001 : les attentats, la riposte en Afghanistan, la guerre '
                             'd’Irak, la faillite du renseignement, la mort de Ben Laden et ce qui en reste. En anglais, avec '
                             'une version française.')},
    'heros': {'img': 'heros', 'cadre': '56% 50%'},
    'idees': [
        {'img': 'pentagone', 'cadre': '50% 50%'},
        {'img': 'bush', 'cadre': '50% 40%'},
        {'img': 'saddam', 'cadre': '50% 40%'},
        {'img': 'note', 'cadre': '50% 0%'},
        {'img': 'obama', 'cadre': '12% 50%'},
    ],
    'images': {
        'heros': 'images/11s-pompiers-ground-zero.webp',
        'pentagone': 'images/11s-pentagone-facade.webp',
        'bush': 'images/11s-bush-ground-zero.webp',
        'saddam': 'images/11s-statue-saddam.webp',
        'note': 'images/11s-note-6-aout.webp',
        'obama': 'images/11s-situation-room.webp',
        'article': '../../../../actualites/en/images/mamdani-toxicite-11-septembre-2026.webp',
    },
    'mots': [
        ('a terrorist attack', 'un attentat'),
        ('the hijackers', 'les pirates de l’air'),
        ('to rally around the flag', 'faire bloc derrière le pouvoir'),
        ('to retaliate', 'riposter'),
        ('a pre-emptive war', 'une guerre préventive'),
        ('weapons of mass destruction', 'les armes de destruction massive'),
        ('regime change', 'le renversement d’un régime'),
        ('an intelligence failure', 'un échec du renseignement'),
        ('a drone strike', 'une frappe de drone'),
        ('radicalization', 'la radicalisation'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/mamdani-toxicite-11-septembre-2026.html',
        'img': 'article',
        'alt': 'Nuage de fumée et de poussière au-dessus des immeubles du sud de Manhattan, sous un ciel bleu',
        'meta': 'États-Unis · septembre 2026',
        'titre': '11-Septembre : Mamdani dévoile 170 000 pages d’archives sur la toxicité de l’air à Ground Zero',
    },
    'sources': [
        {'org': 'CDC', 'fond': '#e0f2ef', 'coul': '#16705f',
         'liens': [('https://cdc.gov/media/releases/2026/twenty-five-years-after-9-11-lessons-from-the-world-trade-center-health-program.html',
                    'CDC : Lessons from the World Trade Center Health Program'),
                   ('https://youtu.be/nC1HjrsNBLA', '▶ ABC News : 25 years after 9/11, the health effects')]},
        {'org': 'AP', 'fond': '#e6edf9', 'coul': '#1f4e96',
         'liens': [('https://abcnews.com/US/wireStory/military-judge-sets-june-2028-trial-date-alleged-135991132',
                    'AP : Judge sets June 2028 trial for alleged 9/11 mastermind'),
                   ('https://youtu.be/5B69ieHVorM', '▶ ABC News : Khalid Sheikh Mohammed’s trial set for 2028')]},
        {'org': 'Roll Call', 'fond': '#efe8f7', 'coul': '#5b3a8f',
         'liens': [('https://rollcall.com/2025/12/24/congress-inches-toward-reclaiming-war-powers-with-aumf-repeals/',
                    'Roll Call : Congress inches toward reclaiming war powers')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 06 · à lire en 5 minutes',
        'maj': '6 décembre 2026',
        'titre_h1': 'Le 11<br>septembre',
        'intro': ('Le <strong>11 septembre 2001</strong>, quatre avions détournés par al-Qaïda frappent New York et Washington. '
                  'Pour la première fois, la première puissance mondiale est attaquée par un <strong>réseau terroriste</strong> '
                  'et non par un État. Sa riposte, la « <strong>guerre contre le terrorisme</strong> », redessine sa politique '
                  'étrangère pour vingt ans, de Kaboul à Bagdad.'),
        'citation': '« Soit vous êtes avec nous, soit vous êtes avec les <span style="white-space:nowrap">terroristes. »</span>',
        'citation_src': ('George W. Bush, discours devant le Congrès, Washington, 20 septembre 2001 (« Either you are with us, '
                         'or you are with the terrorists », traduit)'),
        'heros_alt': 'Des pompiers casqués dans les décombres, devant un camion couvert de poussière, une colonne de fumée noire et des flammes au fond',
        'heros_legende': 'New York, 11 septembre 2001 : des pompiers dans les décombres du World Trade Center, après l’effondrement des tours.',
        'heros_credit': 'Photo : photographe inconnu, Bibliothèque du Congrès, domaine public',
        'idees': [
            {'annee': '2001', 'repere': '11 sept. · Les attentats',
             'titre': 'Le 11 septembre brise le sentiment d’invulnérabilité : l’Amérique est frappée au cœur de sa puissance.',
             'texte': ('Dix-neuf terroristes détournent quatre avions : deux visent les tours du <strong>World Trade Center</strong>, '
                       'un le <strong>Pentagone</strong>, le dernier s’écrase en Pennsylvanie. Les cibles sont les symboles de la '
                       'puissance <strong>économique et militaire</strong>. L’océan ne protège plus le pays.'),
             'legende': ('Arlington (Virginie), 11 septembre 2001 : une partie de la façade ouest du Pentagone, aux fenêtres noircies '
                         'par la fumée après le crash du vol 77.'),
             'credit': 'Photo : Jim Watson / US Navy, domaine public'},
            {'annee': '2001', 'repere': '7 oct. · La guerre en Afghanistan',
             'titre': 'Le monde se range d’abord derrière l’Amérique, qui riposte en Afghanistan.',
             'texte': ('« Nous sommes tous Américains », titre <em>Le Monde</em>. Pour la première fois, l’<strong>OTAN</strong> '
                       'active sa clause de défense mutuelle. Le 7 octobre, les États-Unis attaquent l’Afghanistan des '
                       '<strong>talibans</strong>, qui abritent Ben Laden : la « guerre contre le terrorisme » '
                       '<strong>commence</strong>.'),
             'legende': ('New York, 14 septembre 2001 : George W. Bush, au milieu des pompiers et des sauveteurs, sur le site du '
                         'World Trade Center.'),
             'credit': 'Photo : Maison-Blanche, domaine public'},
            {'annee': '2003', 'repere': '20 mars · L’invasion de l’Irak',
             'titre': 'Avec l’Irak, l’Amérique s’arroge le droit de frapper la première, et perd une partie de ses alliés.',
             'texte': ('Bush défend la <strong>guerre préventive</strong> : attaquer avant d’être menacé. Il accuse Saddam Hussein '
                       'de cacher des <strong>armes de destruction massive</strong>, qu’on ne trouvera jamais. La France et '
                       'l’Allemagne refusent de suivre : l’<strong>élan de solidarité</strong> de 2001 se brise.'),
             'legende': ('Bagdad, 9 avril 2003 : la statue de Saddam Hussein, tirée par un câble, bascule sur la place Firdos, le '
                         'jour de la chute de la ville.'),
             'credit': 'Photo : département de la Défense, domaine public'},
            {'annee': '2004', 'repere': '22 juil. · Le rapport de la commission',
             'titre': 'Le 11 septembre est aussi une faillite du renseignement : l’alerte était donnée, personne n’a relié les signaux.',
             'texte': ('Le 6 août 2001, Bush reçoit une note : « <strong>Ben Laden déterminé à frapper aux États-Unis</strong> ». '
                       'Mais la CIA et le FBI, rivaux, <strong>ne partagent pas</strong> ce qu’ils savent. La commission '
                       'd’enquête parle d’un « <strong>échec de l’imagination</strong> » et fait créer un chef unique du '
                       'renseignement.'),
             'legende': ('La note quotidienne remise au président le 6 août 2001, déclassifiée en 2004 : « Ben Laden déterminé '
                         'à frapper aux États-Unis ».'),
             'credit': 'Document : Maison-Blanche, domaine public'},
            {'annee': '2011', 'repere': '2 mai · La mort de Ben Laden',
             'titre': 'La mort de Ben Laden ne met pas fin au terrorisme : la menace change de visage.',
             'texte': ('Un commando américain tue <strong>Ben Laden</strong> au Pakistan, près de dix ans après les attentats. Mais '
                       'la menace se disperse : l’<strong>État islamique</strong> proclame un califat en 2014, et des individus '
                       'radicalisés frappent seuls. La guerre se mène désormais par <strong>drones</strong> et forces spéciales.'),
             'legende': ('Maison-Blanche, 1er mai 2011 : Barack Obama, Joe Biden et leur équipe suivent en direct le raid contre '
                         'la cachette de Ben Laden.'),
             'credit': 'Photo : Pete Souza, Maison-Blanche, domaine public'},
        ],
        'chiffres': [
            {'etiquette': 'Victimes des attentats du 11 septembre', 'grand': '2 977',
             'barres': [('World Trade Center', '2 753', 2753, 'r'), ('Pentagone', '184', 184, 'e'),
                        ('Vol 93, Pennsylvanie', '40', 40, 'e')],
             'texte': ('Les 19 pirates de l’air ne sont pas comptés. C’est l’attentat <strong>le plus meurtrier</strong> de '
                       'l’histoire, tous pays <strong>confondus</strong>.')},
            {'etiquette': 'Approuvent l’action de George W. Bush', 'grand': '90 %',
             'barres': [('7-10 sept. 2001', '51 %', 51, 'e'), ('21-22 sept. 2001', '90 %', 90, 'r')],
             'texte': ('Le plus fort <strong>ralliement autour du drapeau</strong> jamais mesuré : en dix jours, le pays fait '
                       '<strong>bloc</strong> derrière son président.')},
            {'etiquette': 'Morts directes des guerres lancées après 2001', 'grand': '≈ 940 000', 'taille': 44,
             'barres': [('Afghanistan, Irak, Syrie…', '940 000', 940000, 'r'), ('Victimes du 11 septembre', '2 977', 2977, 'e')],
             'texte': ('Afghanistan, Pakistan, Irak, Syrie, Yémen : la riposte a fait <strong>trois cents fois plus</strong> de '
                       'morts que l’attaque, pour environ <strong>8 000 milliards</strong> de dollars.')},
            {'etiquette': 'Pompiers de New York morts', 'grand': '409',
             'barres': [('Le 11 septembre', '343', 343, 'e'), ('De maladies liées, depuis', '409', 409, 'r')],
             'texte': ('La poussière toxique de Ground Zero tue encore : les maladies, souvent des <strong>cancers</strong>, ont '
                       'fait <strong>plus de morts</strong> que l’effondrement des tours.')},
        ],
        'dates_s': 'la plus récente en premier : la guerre contre le terrorisme, des renforts au retrait',
        'sens': {'v': '▲ La guerre s’étend', 'r': '▼ La guerre se replie'},
        'dates': [
            {'date': '29 févr. 2020', 'sens': 'r', 'titre': 'L’accord de Doha',
             'texte': ('L’administration Trump signe avec les talibans un accord de <strong>retrait</strong> : les soldats '
                       'américains quitteront l’Afghanistan contre des <strong>promesses</strong> sur le terrorisme.')},
            {'date': '8 août 2014', 'sens': 'v', 'titre': 'Frappes contre l’État islamique',
             'texte': ('Obama ordonne des <strong>frappes aériennes</strong> en Irak, moins de trois ans après le départ des '
                       'soldats : la guerre <strong>reprend</strong>.')},
            {'date': '18 déc. 2011', 'sens': 'r', 'titre': 'Les derniers soldats quittent l’Irak',
             'texte': ('Près de neuf ans après l’invasion, les dernières troupes passent au Koweït : la guerre d’Irak '
                       '<strong>s’achève</strong>, sans victoire <strong>nette</strong>.')},
            {'date': '1er déc. 2009', 'sens': 'v', 'titre': 'Obama envoie 30 000 soldats',
             'texte': ('Dans un discours à <strong>West Point</strong>, il annonce un <strong>renfort</strong> en Afghanistan, '
                       'tout en fixant un début de retrait à l’été 2011.')},
            {'date': '10 janv. 2007', 'sens': 'v', 'titre': 'Le renfort en Irak',
             'texte': ('Face à la <strong>guerre civile</strong>, Bush envoie plus de <strong>20 000 soldats</strong> '
                       'supplémentaires, surtout à Bagdad : c’est le « surge ».')},
        ],
        'article_resume': ('Le 8 septembre 2026, le maire de New York publie <strong>170 000 pages</strong> d’archives : la ville '
                           'savait que l’air de Ground Zero était chargé d’<strong>amiante et de poussières toxiques</strong>, '
                           'tout en le disant respirable.'),
        'sources': [
            {'date': '10 sept. 2026',
             'texte': ('Plus de <strong>154 000</strong> sauveteurs, habitants et travailleurs sont suivis par le programme de '
                       'santé du World Trade Center ; certaines maladies n’apparaissent qu’<strong>après des années</strong>.')},
            {'date': '26 août 2026',
             'texte': ('Un juge militaire fixe au <strong>5 juin 2028</strong> le procès de Khalid Cheikh Mohammed, cerveau '
                       'présumé des attentats, détenu à <strong>Guantánamo</strong>.')},
            {'date': '18 déc. 2025',
             'texte': ('Le Congrès abroge les autorisations de guerre contre l’Irak, mais celle de <strong>2001</strong>, sans '
                       'date de fin, sert toujours à justifier des <strong>frappes</strong>.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 06 · 5-minute read',
        'maj': '6 December 2026',
        'titre_h1': 'September<br>11',
        'intro': ('On <strong>11 September 2001</strong>, four planes hijacked by al-Qaeda struck New York and Washington. For the '
                  'first time, the world’s leading power was attacked by a <strong>terrorist network</strong> rather than by a '
                  'state. Its response, the “<strong>war on terror</strong>”, reshaped its foreign policy for twenty years, from '
                  'Kabul to Baghdad.'),
        'citation': '“Either you are with us, or you are with the <span style="white-space:nowrap">terrorists.”</span>',
        'citation_src': 'George W. Bush, address to a joint session of Congress, Washington, 20 September 2001',
        'heros_alt': 'Firefighters in helmets in the rubble, by a dust-covered fire truck, with black smoke and flames in the background',
        'heros_legende': 'New York, 11 September 2001: firefighters in the rubble of the World Trade Center, after the towers collapsed.',
        'heros_credit': 'Photo: unknown photographer, Library of Congress, public domain',
        'idees': [
            {'annee': '2001', 'repere': '11 Sept · The attacks',
             'titre': '9/11 shattered the sense of invulnerability: America was hit at the heart of its power.',
             'texte': ('Nineteen terrorists hijacked four planes: two hit the <strong>World Trade Center</strong> towers, one the '
                       '<strong>Pentagon</strong>, and the last crashed in Pennsylvania. The targets were symbols of '
                       '<strong>economic and military</strong> power. The ocean no longer protected the country.'),
             'legende': ('Arlington, Virginia, 11 September 2001: part of the Pentagon’s west wall, its windows blackened by smoke '
                         'after Flight 77 crashed into it.'),
             'credit': 'Photo: Jim Watson / US Navy, public domain'},
            {'annee': '2001', 'repere': '7 Oct · The war in Afghanistan',
             'titre': 'At first, the world stood behind America, which struck back in Afghanistan.',
             'texte': ('“We are all Americans,” ran the headline of <em>Le Monde</em>. For the first time, <strong>NATO</strong> '
                       'triggered its mutual defense clause. On 7 October, the United States attacked the <strong>Taliban</strong>’s '
                       'Afghanistan, which sheltered bin Laden: the “war on terror” <strong>began</strong>.'),
             'legende': ('New York, 14 September 2001: George W. Bush among firefighters and rescue workers at the World Trade '
                         'Center site.'),
             'credit': 'Photo: White House, public domain'},
            {'annee': '2003', 'repere': '20 Mar · The invasion of Iraq',
             'titre': 'With Iraq, America claimed the right to strike first, and lost some of its allies.',
             'texte': ('Bush defended <strong>pre-emptive war</strong>: attacking before being threatened. He accused Saddam Hussein '
                       'of hiding <strong>weapons of mass destruction</strong>, which were never found. France and Germany refused '
                       'to follow: the <strong>wave of solidarity</strong> of 2001 broke.'),
             'legende': ('Baghdad, 9 April 2003: pulled by a cable, the statue of Saddam Hussein topples in Firdos Square, the day '
                         'the city fell.'),
             'credit': 'Photo: US Department of Defense, public domain'},
            {'annee': '2004', 'repere': '22 July · The commission’s report',
             'titre': '9/11 was also an intelligence failure: the warning was there, but no one connected the dots.',
             'texte': ('On 6 August 2001, Bush received a briefing titled “<strong>Bin Ladin Determined To Strike in US</strong>”. '
                       'But the CIA and the FBI, rivals, <strong>did not share</strong> what they knew. The commission of inquiry '
                       'spoke of a “<strong>failure of imagination</strong>” and had a single intelligence chief created.'),
             'legende': ('The President’s Daily Brief of 6 August 2001, declassified in 2004: “Bin Ladin Determined To Strike in '
                         'US”.'),
             'credit': 'Document: White House, public domain'},
            {'annee': '2011', 'repere': '2 May · The death of bin Laden',
             'titre': 'Bin Laden’s death did not end terrorism: the threat changed shape.',
             'texte': ('A US commando team killed <strong>bin Laden</strong> in Pakistan, nearly ten years after the attacks. But the '
                       'threat spread: the <strong>Islamic State</strong> proclaimed a caliphate in 2014, and radicalized individuals '
                       'struck alone. War is now waged with <strong>drones</strong> and special forces.'),
             'legende': ('White House, 1 May 2011: Barack Obama, Joe Biden and their team follow the raid on bin Laden’s hideout '
                         'live.'),
             'credit': 'Photo: Pete Souza, White House, public domain'},
        ],
        'chiffres': [
            {'etiquette': 'Victims of the September 11 attacks', 'grand': '2,977',
             'barres': [('World Trade Center', '2,753', 2753, 'r'), ('Pentagon', '184', 184, 'e'),
                        ('Flight 93, Pennsylvania', '40', 40, 'e')],
             'texte': ('The 19 hijackers are not counted. It is the <strong>deadliest</strong> terrorist attack in history, in any '
                       '<strong>country</strong>.')},
            {'etiquette': 'Approve of George W. Bush’s job', 'grand': '90%',
             'barres': [('7-10 Sept 2001', '51%', 51, 'e'), ('21-22 Sept 2001', '90%', 90, 'r')],
             'texte': ('The strongest <strong>rally around the flag</strong> ever measured: in ten days, the country '
                       '<strong>united</strong> behind its president.')},
            {'etiquette': 'Direct deaths in the wars launched after 2001', 'grand': '≈ 940,000', 'taille': 44,
             'barres': [('Afghanistan, Iraq, Syria…', '940,000', 940000, 'r'), ('Victims of 9/11', '2,977', 2977, 'e')],
             'texte': ('Afghanistan, Pakistan, Iraq, Syria, Yemen: the response killed <strong>three hundred times more</strong> '
                       'people than the attack, at a cost of about <strong>$8 trillion</strong>.')},
            {'etiquette': 'New York firefighters killed', 'grand': '409',
             'barres': [('On September 11', '343', 343, 'e'), ('From related illnesses, since', '409', 409, 'r')],
             'texte': ('The toxic dust of Ground Zero still kills: illnesses, often <strong>cancers</strong>, have caused '
                       '<strong>more deaths</strong> than the collapse of the towers.')},
        ],
        'dates_s': 'the most recent first: the war on terror, from surges to withdrawal',
        'sens': {'v': '▲ The war expands', 'r': '▼ The war winds down'},
        'dates': [
            {'date': '29 Feb 2020', 'sens': 'r', 'titre': 'The Doha agreement',
             'texte': ('The Trump administration signs a <strong>withdrawal</strong> deal with the Taliban: US troops will leave '
                       'Afghanistan in exchange for <strong>promises</strong> on terrorism.')},
            {'date': '8 Aug 2014', 'sens': 'v', 'titre': 'Strikes against the Islamic State',
             'texte': ('Obama orders <strong>airstrikes</strong> in Iraq, less than three years after the troops left: the war '
                       '<strong>resumes</strong>.')},
            {'date': '18 Dec 2011', 'sens': 'r', 'titre': 'The last troops leave Iraq',
             'texte': ('Nearly nine years after the invasion, the last troops cross into Kuwait: the Iraq war <strong>ends</strong>, '
                       'without a <strong>clear</strong> victory.')},
            {'date': '1 Dec 2009', 'sens': 'v', 'titre': 'Obama sends 30,000 troops',
             'texte': ('In a speech at <strong>West Point</strong>, he announces a <strong>surge</strong> in Afghanistan, while '
                       'setting a start to withdrawal in summer 2011.')},
            {'date': '10 Jan 2007', 'sens': 'v', 'titre': 'The surge in Iraq',
             'texte': ('Facing a <strong>civil war</strong>, Bush sends more than <strong>20,000 extra troops</strong>, mainly to '
                       'Baghdad: this is “the surge”.')},
        ],
        'article_resume': ('On 8 September 2026, New York’s mayor released <strong>170,000 pages</strong> of archives: the city knew '
                           'that the air at Ground Zero was full of <strong>asbestos and toxic dust</strong>, while calling it safe '
                           'to breathe.'),
        'sources': [
            {'date': '10 Sept 2026',
             'texte': ('More than <strong>154,000</strong> responders, residents and workers are monitored by the World Trade Center '
                       'Health Program; some illnesses appear only <strong>years later</strong>.')},
            {'date': '26 Aug 2026',
             'texte': ('A military judge sets <strong>5 June 2028</strong> for the trial of Khalid Sheikh Mohammed, the alleged '
                       'mastermind of the attacks, held at <strong>Guantánamo</strong>.')},
            {'date': '18 Dec 2025',
             'texte': ('Congress repeals the war authorizations against Iraq, but the <strong>2001</strong> one, with no end date, '
                       'is still used to justify <strong>strikes</strong>.')},
        ],
    },
}
