"""Fiche express États-Unis n° 34 : la liberté d'expression (décembre 2026).

Faite à la demande du propriétaire (« fiche 34 »), le 10 décembre 2026, et mise en ligne directement comme les fiches 03 à 33.
Périmètre : le Premier amendement et ce qu'il protège (discours de haine, presse, gestes symboliques), la pression du pouvoir
sans loi (Kimmel), les campus. Ne reprend pas Citizens United ni l'argent en politique (fiche 13), le sondage sur les libertés
du Premier amendement (fiche 07), la religion (fiche 16), Harvard (fiche 32), les livres retirés des écoles (fiche 33) ; laisse
les réseaux sociaux, les fausses informations et les médias aux fiches 39, 40 et 41.

Faits vérifiés le 10 décembre 2026 (recherche web, pages lues) :
- Louis Brandeis, opinion concordante, Whitney v. California, décidé le 16 mai 1927 : « If there be time to expose through
  discussion the falsehood and fallacies, to avert the evil by the processes of education, the remedy to be applied is more
  speech, not enforced silence. » (Cornell LII).
- Brandenburg v. Ohio, décidé le 9 juin 1969 : seul l'appel à une « imminent lawless action » peut être puni (Cornell LII).
- New York Times Co. v. United States, décidé le 30 juin 1971 ; « heavy presumption » contre toute censure préalable (Cornell LII).
- Pew Research Center, printemps 2015 : peuvent tenir en public des propos offensants pour les minorités, 67 % aux États-Unis,
  27 % en Allemagne, 54 % au Royaume-Uni, 51 % en France.
- FIRE, College Free Speech Rankings 2026 (enquête de 2025, publiée en septembre 2025, d'après Deseret News) : 72 % des
  étudiants jugent acceptable, au moins parfois, de faire taire un orateur en criant ; 34 % d'employer la violence pour
  l'empêcher de parler, 14 points de plus qu'en 2022.
- RSF, 30 avril 2026 : les États-Unis perdent sept places et tombent au 64e rang sur 180 (57e en 2025), leur plus bas.
- U.S. Press Freedom Tracker, cité par AP (décembre 2025) : 170 agressions de journalistes en 2025, dont 160 par les forces de
  l'ordre ; presque autant que les trois années précédentes réunies (blog du Tracker, 15 déc. 2025).
- Jimmy Kimmel suspendu par ABC le 17 septembre 2025 après ses propos sur la mort de Charlie Kirk (tué le 10 septembre), sous
  la pression de Brendan Carr, président de la FCC, et de groupes de stations ; retour à l'antenne le 23 septembre (PBS, AP).
- Décret « Prosecuting Burning of the American Flag », 25 août 2025 : poursuivre par d'autres lois (dégradations, violences)
  (NPR, SCOTUSblog).
- NRA v. Vullo, 30 mai 2024, unanimité, opinion de Sotomayor : un responsable public ne peut contraindre des tiers à punir
  une opinion.
- Mahmoud Khalil arrêté le 8 mars 2025 (SCOTUSblog, 22 oct. 2026), détenu 104 jours (NPR, 10 mars 2026) ; requête à la Cour
  suprême le 19 octobre 2026 ; le juge William Young (Massachusetts) juge le 30 septembre 2025 que la politique d'« expulsion
  idéologique » viole le Premier amendement (AAUP v. Rubio).
- NPR, 20 mars 2026 : le juge Paul Friedman annule les règles du Pentagone limitant l'accès des journalistes.
De mémoire (non revérifié en ligne) : Texas v. Johnson du 21 juin 1989 à cinq voix contre quatre ; New York Times v. Sullivan
du 9 mars 1964 (« actual malice ») ; Schenck v. United States du 3 mars 1919 (« clear and present danger ») ; Sedition Act du
14 juillet 1798 ; discours de McCarthy à Wheeling le 9 février 1950 ; vote de six voix contre trois dans l'affaire des
Pentagon Papers ; l'affiche de Corita Kent (signée « Corita ») ; l'émission de Kimmel tournée dans l'ancien temple maçonnique
voisin du cinéma El Capitan.
Photos (Wikimedia Commons) : « Freedom of Speech » de Norman Rockwell, 1943 (Archives nationales, domaine public) ; défilé du
Ku Klux Klan sur Pennsylvania Avenue, septembre 1926 (Harris & Ewing, Library of Congress, domaine public) ; affiche « Ellsberg:
wouldn't you go to jail if it would help end the war? », 1971 (Corita, Library of Congress, domaine public) ; drapeau brûlé à
Washington, 4 juillet 2020 (Kyle Tsui, CC BY 2.0) ; cinéma El Capitan, Hollywood, 16 octobre 2008 (Ken Lund, CC BY-SA 2.0) ;
campement de Columbia, 17 avril 2024 (BoasHurstonFreyreSaid, CC BY-SA 4.0).
"""

REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py liberteexpression "
              "(ne pas régénérer l'ancienne version).")

FICHE = {
    'slug': 'la-liberte-d-expression',
    'surligne': 'rgba(0,180,130,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Liberté d’expression',
             'titre_fr': 'La liberté d’expression · Civilisation anglophone',
             'titre_en': 'Free speech · Civilisation anglophone',
             'description': ('Fiche express sur la liberté d’expression aux États-Unis : Premier amendement, discours de '
                             'haine, presse, drapeau brûlé, pressions du pouvoir et campus. En anglais, avec une version '
                             'française.')},
    'heros': {'img': 'heros', 'cadre': '50% 30%'},
    'idees': [
        {'img': 'klan', 'cadre': '50% 55%'},
        {'img': 'ellsberg', 'cadre': '50% 50%'},
        {'img': 'drapeau', 'cadre': '50% 50%'},
        {'img': 'elcapitan', 'cadre': '55% 50%'},
        {'img': 'columbia', 'cadre': '50% 60%'},
    ],
    'images': {
        'heros': 'images/parole-heros.webp',
        'klan': 'images/parole-klan.webp',
        'ellsberg': 'images/parole-ellsberg.webp',
        'drapeau': 'images/parole-drapeau.webp',
        'elcapitan': 'images/parole-elcapitan.webp',
        'columbia': 'images/parole-columbia.webp',
        'article': '../../../../actualites/en/images/trump-interdiction-cnn-politico-2026.jpg',
    },
    'mots': [
        ('the First Amendment', 'le Premier amendement'),
        ('hate speech', 'les discours de haine'),
        ('prior restraint', 'la censure préalable'),
        ('symbolic speech', 'l’expression symbolique (un geste)'),
        ('incitement', 'l’incitation (à la violence)'),
        ('libel', 'la diffamation (par écrit)'),
        ('a chilling effect', 'un effet dissuasif'),
        ('the marketplace of ideas', 'le libre marché des idées'),
        ('to shout down a speaker', 'faire taire un orateur en criant'),
        ('press freedom', 'la liberté de la presse'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/trump-interdiction-cnn-politico-2026.html',
        'img': 'article',
        'alt': 'Donald Trump, le bras tendu, parle derrière un pupitre frappé du sceau présidentiel',
        'meta': 'États-Unis · septembre 2026',
        'titre': ('Donald Trump interdit à CNN, MS NOW et Politico l’accès à la Maison-Blanche, la liberté de la presse '
                  'menacée'),
    },
    'sources': [
        {'org': 'SCOTUSblog', 'fond': '#e8eef8', 'coul': '#1f4e96',
         'liens': [('https://www.scotusblog.com/2026/10/the-mahmoud-khalil-and-badar-khan-suri-cases-an-explainer/',
                    'SCOTUSblog : the Khalil and Suri cases')]},
        {'org': 'RSF', 'fond': '#fdf0e2', 'coul': '#a35a0c',
         'liens': [('https://rsf.org/en/2026-rsf-index-press-freedom-25-year-low',
                    'RSF : the 2026 World Press Freedom Index')]},
        {'org': 'NPR', 'fond': '#f6e8e8', 'coul': '#9b2226',
         'liens': [('https://www.npr.org/2026/03/20/nx-s1-5755120/pentagon-press-policy-new-york-times-lawsuit',
                    'NPR : judge rules against Pentagon press limits')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 34 · à lire en 5 minutes',
        'maj': '10 décembre 2026',
        'titre_h1': 'La liberté d’expression',
        'h1_taille': 68,
        'intro': ('Aux États-Unis, la liberté d’expression est presque <strong>sacrée</strong> : le Premier amendement '
                  'interdit au Congrès de la restreindre, et les juges la protègent plus que partout ailleurs, jusqu’aux '
                  'propos les plus choquants. Elle ne protège pourtant que contre l’<strong>État</strong>, pas contre un '
                  'employeur ou une foule. Et chaque camp accuse l’autre de la <strong>menacer</strong>.'),
        'citation': ('« Le remède à appliquer, c’est davantage de parole, et non un silence '
                     '<span style="white-space:nowrap">imposé. »</span>'),
        'citation_src': 'Louis Brandeis, juge à la Cour suprême, opinion dans l’affaire Whitney c. Californie, 16 mai 1927 (traduit)',
        'heros_alt': ('Tableau : un homme en veste de travail se lève pour parler, au milieu d’une assemblée qui '
                      'l’écoute'),
        'heros_legende': ('1943 : « Freedom of Speech », de Norman Rockwell, diffusé par le gouvernement pendant la guerre : '
                          'un citoyen prend la parole à une assemblée municipale.'),
        'heros_credit': 'Tableau : Norman Rockwell, Archives nationales, domaine public',
        'idees': [
            {'annee': '1969', 'repere': '9 juin · L’arrêt Brandenburg',
             'titre': 'Même un discours de haine est protégé.',
             'texte': ('La Cour suprême annule la condamnation d’un chef du <strong>Ku Klux Klan</strong> : seul l’appel à '
                       'une <strong>violence immédiate</strong> peut être puni. En Europe, l’incitation à la haine est un '
                       'délit ; aux États-Unis, on répond à un discours odieux par d’<strong>autres discours</strong>.'),
             'legende': ('Washington, septembre 1926 : le Ku Klux Klan défile sur Pennsylvania Avenue, face au '
                         'Capitole.'),
             'credit': 'Photo : Harris & Ewing, Library of Congress, domaine public'},
            {'annee': '1971', 'repere': '30 juin · Les « Pentagon Papers »',
             'titre': 'La presse ne peut pas être censurée à l’avance.',
             'texte': ('Daniel Ellsberg transmet aux journaux une étude secrète sur la <strong>guerre du Vietnam</strong>. '
                       'Le gouvernement veut en bloquer la publication ; la Cour suprême refuse. Interdire un article avant '
                       'sa parution, la « <strong>censure préalable</strong> », est presque toujours '
                       '<strong>inconstitutionnel</strong>.'),
             'legende': ('1971 : une affiche de l’artiste Corita en soutien à Daniel Ellsberg : « Ellsberg, n’irais-tu pas '
                         'en prison si cela aidait à finir la guerre ? »'),
             'credit': 'Affiche : Corita, Library of Congress, domaine public'},
            {'annee': '1989', 'repere': '21 juin · Texas c. Johnson',
             'titre': 'Brûler le drapeau est une opinion, pas un crime.',
             'texte': ('La liberté d’expression couvre aussi les <strong>gestes</strong> qui disent une idée : brûler le '
                       'drapeau est un « <strong>discours symbolique</strong> ». La décision, à une voix près, choque une '
                       'grande partie du pays ; en 2025, un décret de Trump cherche encore à <strong>poursuivre</strong> '
                       'ceux qui le font.'),
             'legende': ('Washington, 4 juillet 2020 : un drapeau américain brûle pendant une manifestation du jour de '
                         'l’Indépendance, près de Black Lives Matter Plaza.'),
             'credit': 'Photo : Kyle Tsui, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '17 septembre · Jimmy Kimmel suspendu',
             'titre': 'Le pouvoir peut faire taire sans loi, par la pression.',
             'texte': ('Après des propos de Jimmy Kimmel sur la mort de l’influenceur <strong>Charlie Kirk</strong>, le '
                       'président du régulateur des médias menace la chaîne ABC, qui suspend l’émission. L’État ne peut pas '
                       '<strong>forcer</strong> une entreprise à censurer à sa place ; après un <strong>tollé</strong>, '
                       'l’animateur revient six jours plus tard.'),
             'legende': ('Hollywood, octobre 2008 : le cinéma El Capitan et, à droite, l’ancien temple maçonnique où se '
                         'tourne l’émission de Jimmy Kimmel.'),
             'credit': 'Photo : Ken Lund, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '8 mars · Mahmoud Khalil arrêté',
             'titre': 'Les campus sont devenus le terrain le plus disputé.',
             'texte': ('D’un côté, beaucoup d’étudiants jugent acceptable de <strong>faire taire</strong> un orateur. De '
                       'l’autre, le gouvernement arrête des <strong>étudiants étrangers</strong> pour leur militantisme '
                       'propalestinien, comme Mahmoud Khalil, détenu 104 jours. Un juge fédéral y voit une violation du '
                       '<strong>Premier amendement</strong>.'),
             'legende': ('New York, 17 avril 2024 : le campement de soutien à Gaza installé sur une pelouse de '
                         'l’université Columbia.'),
             'credit': 'Photo : BoasHurstonFreyreSaid, CC BY-SA 4.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Peut-on tenir en public des propos qui offensent les minorités ? « Oui » (2015)',
             'grand': '67 %',
             'barres': [('États-Unis', '67 %', 67, 'r'), ('Allemagne', '27 %', 27, 'e')],
             'texte': ('Les Américains défendent même la <strong>parole qui blesse</strong> ; beaucoup d’Européens veulent '
                       'la <strong>limiter</strong>.')},
            {'etiquette': 'Étudiants qui jugent acceptable, au moins parfois, pour empêcher un orateur de parler (2025)',
             'grand': '72 %',
             'barres': [('Crier pour le faire taire', '72 %', 72, 'r'), ('Recourir à la violence', '34 %', 34, 'e')],
             'texte': ('La part qui accepte la <strong>violence</strong> a gagné <strong>14 points</strong> depuis '
                       '2022.')},
            {'etiquette': 'Rang des États-Unis au classement mondial de la liberté de la presse, sur 180 pays',
             'grand': '64e',
             'barres': [('2025', '57e', 57, 'e'), ('2026', '64e', 64, 'r')],
             'texte': ('Leur <strong>plus mauvais rang</strong> : la situation de la presse y est jugée '
                       '« <strong>problématique</strong> ».')},
            {'etiquette': 'Agressions de journalistes recensées aux États-Unis en 2025', 'grand': '170',
             'barres': [('Par les forces de l’ordre', '160', 160, 'r'), ('Par d’autres', '10', 10, 'e')],
             'texte': ('Presque autant que les <strong>trois années précédentes</strong> réunies, surtout pendant des '
                       '<strong>manifestations</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : la parole avance ou recule ?',
        'sens': {'v': '▲ La parole est mieux protégée', 'r': '▼ La parole est limitée'},
        'dates': [
            {'date': '30 mai 2024', 'sens': 'v', 'titre': 'Pas de censure par intermédiaire',
             'texte': ('À l’unanimité, la Cour suprême interdit à un responsable public de <strong>faire pression</strong> '
                       'sur des entreprises pour punir une opinion.')},
            {'date': '9 mars 1964', 'sens': 'v', 'titre': 'L’arrêt New York Times c. Sullivan',
             'texte': ('Un élu ne gagne un procès en <strong>diffamation</strong> que si le journal a menti en le sachant ou '
                       'par grave négligence.')},
            {'date': '9 févr. 1950', 'sens': 'r', 'titre': 'Le maccarthysme commence',
             'texte': ('Le sénateur McCarthy dit tenir une liste de <strong>communistes</strong> au département d’État : '
                       'la chasse aux sorcières est lancée.')},
            {'date': '3 mars 1919', 'sens': 'r', 'titre': 'L’arrêt Schenck',
             'texte': ('Un militant contre la <strong>conscription</strong> est condamné : un « danger clair et présent » '
                       'justifie de limiter la parole.')},
            {'date': '14 juil. 1798', 'sens': 'r', 'titre': 'La loi sur la sédition',
             'texte': ('Le Congrès punit les écrits « faux, scandaleux et malveillants » contre le gouvernement : des '
                       '<strong>journalistes</strong> vont en prison.')},
        ],
        'article_resume': ('Le 18 septembre 2026, Trump interdit à <strong>CNN</strong>, MS NOW et Politico l’accès à la '
                           'Maison-Blanche ; leurs journalistes perdent leur <strong>badge</strong> dès le lendemain.'),
        'sources': [
            {'date': '22 oct. 2026',
             'texte': ('Arrêté pour son militantisme, <strong>Mahmoud Khalil</strong> porte son affaire devant la Cour '
                       'suprême.')},
            {'date': '30 avr. 2026',
             'texte': ('Les États-Unis tombent au <strong>64e rang</strong> du classement de la liberté de la presse.')},
            {'date': '20 mars 2026',
             'texte': ('Un juge annule les règles du <strong>Pentagone</strong> qui limitaient l’accès des '
                       'journalistes.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 34 · 5-minute read',
        'maj': '10 December 2026',
        'titre_h1': 'Free speech',
        'h1_taille': 68,
        'intro': ('In the United States, free speech is almost <strong>sacred</strong>: the First Amendment bars Congress '
                  'from restricting it, and judges protect it more than anywhere else, even the most shocking words. Yet '
                  'it only protects against the <strong>government</strong>, not against an employer or a crowd. And each '
                  'side accuses the other of <strong>threatening</strong> it.'),
        'citation': ('“…the remedy to be applied is more speech, not enforced '
                     '<span style="white-space:nowrap">silence.”</span>'),
        'citation_src': 'Louis Brandeis, Supreme Court justice, opinion in Whitney v. California, 16 May 1927',
        'heros_alt': ('Painting: a man in a work jacket stands up to speak, in the middle of an audience listening to him'),
        'heros_legende': ('1943: Norman Rockwell’s “Freedom of Speech”, circulated by the government during the war: a '
                          'citizen speaks up at a town meeting.'),
        'heros_credit': 'Painting: Norman Rockwell, National Archives, public domain',
        'idees': [
            {'annee': '1969', 'repere': '9 June · Brandenburg v. Ohio',
             'titre': 'Even hate speech is protected.',
             'texte': ('The Supreme Court overturned the conviction of a <strong>Ku Klux Klan</strong> leader: only a call '
                       'to <strong>imminent violence</strong> can be punished. In Europe, inciting hatred is a crime; in '
                       'America, the answer to hateful speech is <strong>more speech</strong>.'),
             'legende': ('Washington, September 1926: the Ku Klux Klan marches down Pennsylvania Avenue, facing the '
                         'Capitol.'),
             'credit': 'Photo: Harris & Ewing, Library of Congress, public domain'},
            {'annee': '1971', 'repere': '30 June · The Pentagon Papers',
             'titre': 'The press cannot be censored in advance.',
             'texte': ('Daniel Ellsberg leaked a secret study of the <strong>Vietnam War</strong> to the newspapers. The '
                       'government tried to block publication; the Supreme Court refused. Banning an article before it '
                       'comes out, “<strong>prior restraint</strong>”, is almost always <strong>unconstitutional</strong>.'),
             'legende': ('1971: a poster by the artist Corita in support of Daniel Ellsberg: “Ellsberg: wouldn’t you go to '
                         'jail if it would help end the war?”'),
             'credit': 'Poster: Corita, Library of Congress, public domain'},
            {'annee': '1989', 'repere': '21 June · Texas v. Johnson',
             'titre': 'Burning the flag is an opinion, not a crime.',
             'texte': ('Free speech also covers <strong>gestures</strong> that express an idea: burning the flag is '
                       '“<strong>symbolic speech</strong>”. Decided by a single vote, the ruling shocked much of the '
                       'country; in 2025, an executive order from Trump still sought to <strong>prosecute</strong> flag '
                       'burners.'),
             'legende': ('Washington, 4 July 2020: an American flag burns during an Independence Day protest, near Black '
                         'Lives Matter Plaza.'),
             'credit': 'Photo: Kyle Tsui, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '17 September · Jimmy Kimmel suspended',
             'titre': 'Power can silence without a law, through pressure.',
             'texte': ('After Jimmy Kimmel’s remarks on the killing of the influencer <strong>Charlie Kirk</strong>, the '
                       'head of the media regulator threatened ABC, which pulled the show. The government cannot '
                       '<strong>force</strong> a company to censor on its behalf; after an <strong>outcry</strong>, the host '
                       'was back six days later.'),
             'legende': ('Hollywood, October 2008: the El Capitan cinema and, on the right, the former Masonic temple where '
                         'Jimmy Kimmel’s show is taped.'),
             'credit': 'Photo: Ken Lund, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '8 March · Mahmoud Khalil arrested',
             'titre': 'Campuses have become the most contested ground.',
             'texte': ('On one side, many students find it acceptable to <strong>shout down</strong> a speaker. On the '
                       'other, the government arrests <strong>foreign students</strong> for their pro-Palestinian activism, '
                       'like Mahmoud Khalil, held for 104 days. A federal judge called it a violation of the '
                       '<strong>First Amendment</strong>.'),
             'legende': ('New York, 17 April 2024: the Gaza solidarity encampment set up on a lawn at Columbia '
                         'University.'),
             'credit': 'Photo: BoasHurstonFreyreSaid, CC BY-SA 4.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Should people be able to say things in public that offend minorities? “Yes” (2015)',
             'grand': '67%',
             'barres': [('United States', '67%', 67, 'r'), ('Germany', '27%', 27, 'e')],
             'texte': ('Americans defend even <strong>speech that hurts</strong>; many Europeans want to <strong>limit'
                       '</strong> it.')},
            {'etiquette': 'Students who find it acceptable, at least sometimes, to stop a speaker from talking (2025)',
             'grand': '72%',
             'barres': [('Shouting them down', '72%', 72, 'r'), ('Using violence', '34%', 34, 'e')],
             'texte': ('The share that accepts <strong>violence</strong> has risen <strong>14 points</strong> since '
                       '2022.')},
            {'etiquette': 'US rank in the world press freedom index, out of 180 countries', 'grand': '64th',
             'barres': [('2025', '57th', 57, 'e'), ('2026', '64th', 64, 'r')],
             'texte': ('Its <strong>worst ranking ever</strong>: the state of the press is rated '
                       '“<strong>problematic</strong>”.')},
            {'etiquette': 'Assaults on journalists recorded in the United States in 2025', 'grand': '170',
             'barres': [('By law enforcement', '160', 160, 'r'), ('By others', '10', 10, 'e')],
             'texte': ('Nearly as many as in the <strong>previous three years</strong> combined, mostly during '
                       '<strong>protests</strong>.')},
        ],
        'dates_s': 'most recent first: is speech gaining or losing ground?',
        'sens': {'v': '▲ Speech better protected', 'r': '▼ Speech restricted'},
        'dates': [
            {'date': '30 May 2024', 'sens': 'v', 'titre': 'No censorship by proxy',
             'texte': ('A unanimous Supreme Court bars officials from <strong>pressuring</strong> companies to punish a '
                       'point of view.')},
            {'date': '9 Mar. 1964', 'sens': 'v', 'titre': 'New York Times v. Sullivan',
             'texte': ('An official wins a <strong>libel</strong> suit only if the paper lied knowingly or with reckless '
                       'disregard for the truth.')},
            {'date': '9 Feb. 1950', 'sens': 'r', 'titre': 'McCarthyism begins',
             'texte': ('Senator McCarthy claims to hold a list of <strong>communists</strong> in the State Department: the '
                       'witch hunt is on.')},
            {'date': '3 Mar. 1919', 'sens': 'r', 'titre': 'Schenck v. United States',
             'texte': ('An activist against the <strong>draft</strong> is convicted: a “clear and present danger” justifies '
                       'limiting speech.')},
            {'date': '14 July 1798', 'sens': 'r', 'titre': 'The Sedition Act',
             'texte': ('Congress punishes “false, scandalous and malicious” writings against the government: '
                       '<strong>journalists</strong> go to jail.')},
        ],
        'article_resume': ('On 18 September 2026, Trump barred <strong>CNN</strong>, MS NOW and Politico from the White '
                           'House; their reporters lost their <strong>press passes</strong> the next day.'),
        'sources': [
            {'date': '22 Oct. 2026',
             'texte': ('Arrested over his activism, <strong>Mahmoud Khalil</strong> takes his case to the Supreme '
                       'Court.')},
            {'date': '30 Apr. 2026',
             'texte': ('The United States falls to <strong>64th</strong> in the world press freedom index.')},
            {'date': '20 Mar. 2026',
             'texte': ('A judge strikes down <strong>Pentagon</strong> rules that limited reporters’ access.')},
        ],
    },
}
