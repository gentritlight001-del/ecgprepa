"""Fiche express États-Unis n° 09 : Les pouvoirs du président (décembre 2026).

Faite le 6 décembre 2026, en même temps que les fiches 07 (La Constitution) et 08 (Le fédéralisme) : cette fiche-ci
traite la présidence elle-même (pouvoirs de l'article II et leurs limites, guerre, décrets, exécutif unitaire), sans
développer le Congrès, la Cour suprême, l'élection ni la guerre contre le terrorisme (fiche 06).

Faits vérifiés le 6 décembre 2026 (recherche web) :
- Citation de Nixon : « Well, when the president does it, that means that it is not illegal », entretien avec David Frost,
  troisième émission, diffusée le 19 mai 1977 (transcription de Teaching American History, Democracy Now ; NPR donne « it's
  not illegal »).
- Décrets : 225 en 2025 (Federal Register, EO 14147 à 14371) ; Pew : 77 pour Biden la première année, 58 pour Trump en 2017,
  41 pour Obama ; aucun président au-dessus de 100 la première année depuis 1945 ; 46 en janvier 2025.
- Lois : 72 lois publiques pour la première session du 119e Congrès, 3 janvier 2025 - 3 janvier 2026 (Archives nationales).
- Ballotpedia, 5 novembre 2026 : 4 décrets en octobre 2026, 292 pour le second mandat.
- Vetos : environ 2 600 depuis 1789 (2 596 à 2 599 selon les sources), 112 renversés, soit 4,3 % (USAFacts, Ballotpedia, Sénat).
- Second procès de Trump au Sénat : 13 février 2021, 57 voix pour la condamnation, 43 contre, 67 requises.
- Congrès : 11 déclarations de guerre officielles (rapport du CRS « Instances of Use of United States Armed Forces Abroad »).
- Trump v. United States, 1er juillet 2024, 6 voix contre 3 : immunité absolue pour les pouvoirs propres (« core »), au moins
  présumée pour les autres actes officiels, aucune pour les actes privés.
- Learning Resources v. Trump, 20 février 2026, 6 voix contre 3 : l'IEEPA n'autorise pas les droits de douane.
- Trump v. Slaughter, 29 juin 2026, 6 voix contre 3 : renvoi de la commissaire Rebecca Slaughter de la FTC (mars 2025) jugé
  légal, Humphrey's Executor (1935) renversé ; Trump v. Cook, même jour, 5 voix contre 4 : Lisa Cook reste à la Fed pour
  l'instant, faute d'avoir été entendue (PBS, SCOTUSblog, NPR).
- Midterms du 3 novembre 2026 : les démocrates prennent la Chambre et le Sénat (NPR, AP).
- Article du site : le Sénat rejette par 48 voix contre 51, le 19 novembre 2026, la résolution sur les pouvoirs de guerre
  contre l'Iran (Roll Call, CBS, Al Jazeera).
- Photos : Nixon quittant la Maison-Blanche, 9 août 1974 (Oliver F. Atkins, Maison-Blanche, domaine public) ; investiture de
  Washington, lithographie de Currier & Ives, 1876 (Metropolitan Museum of Art, domaine public) ; Truman signant la
  proclamation de l'état d'urgence nationale, 16 décembre 1950 (Acme, Archives nationales, domaine public selon Commons) ;
  lettre de démission de Nixon, 9 août 1974 (Archives nationales, domaine public) ; Trump signant ses premiers décrets à la
  Capital One Arena, 20 janvier 2025 (Maison-Blanche, domaine public) ; Apex Building, siège de la FTC, 6 novembre 2005
  (Carol M. Highsmith, Bibliothèque du Congrès, domaine public).
De mémoire (histoire classique, non revérifiée en ligne) : contenu de l'article II (exécutif, commandant en chef, veto,
nominations, grâce) ; investiture de Washington le 30 avril 1789 ; dernière déclaration de guerre en 1942 ; Truman ordonne
l'intervention en Corée le 27 juin 1950 ; arrêt Youngstown du 2 juin 1952 ; « The Imperial Presidency » de Schlesinger (1973) ;
War Powers Resolution votée le 7 novembre 1973 malgré le veto de Nixon (48 heures, 60 jours) ; arrêt United States v. Nixon
(juillet 1974) ; démission de Nixon le 9 août 1974, seul président à avoir démissionné ; IEEPA signée le 28 décembre 1977 ;
Roosevelt élu quatre fois, mort en avril 1945 ; 22e amendement ratifié le 27 février 1951 ; quatre procès en destitution
(Johnson, Clinton, Trump deux fois), aucune condamnation.
"""

FICHE = {
    'slug': 'les-pouvoirs-du-president',
    'surligne': 'rgba(200,70,120,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Les pouvoirs du président',
             'titre_fr': 'Les pouvoirs du président · Civilisation anglophone',
             'titre_en': 'The powers of the president · Civilisation anglophone',
             'description': ('Fiche express sur les pouvoirs du président des États-Unis : ce que lui donne la Constitution, la '
                             'guerre sans déclaration, la présidence impériale et le Watergate, le gouvernement par décrets, '
                             'l’exécutif unitaire et les limites. En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 50%'},
    'idees': [
        {'img': 'washington', 'cadre': '50% 40%'},
        {'img': 'truman', 'cadre': '50% 30%'},
        {'img': 'lettre', 'cadre': '50% 20%'},
        {'img': 'decrets', 'cadre': '50% 50%'},
        {'img': 'ftc', 'cadre': '50% 50%'},
    ],
    'images': {
        'heros': 'images/pres-nixon-depart.webp',
        'washington': 'images/pres-investiture-washington.webp',
        'truman': 'images/pres-truman-urgence.webp',
        'lettre': 'images/pres-lettre-nixon.webp',
        'decrets': 'images/pres-decrets-2025.webp',
        'ftc': 'images/pres-siege-ftc.webp',
        'article': '../../../../actualites/en/images/us-senat-pouvoirs-de-guerre-iran-2026.webp',
    },
    'mots': [
        ('an executive order', 'un décret présidentiel'),
        ('the commander in chief', 'le commandant en chef'),
        ('to veto a bill', 'opposer son veto à un projet de loi'),
        ('to override a veto', 'passer outre un veto'),
        ('the imperial presidency', 'la présidence impériale'),
        ('emergency powers', 'les pouvoirs d’urgence'),
        ('the unitary executive', 'l’exécutif unitaire'),
        ('presidential immunity', 'l’immunité présidentielle'),
        ('to impeach', 'mettre en accusation (destituer)'),
        ('term limits', 'la limitation du nombre de mandats'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/us-senat-pouvoirs-de-guerre-iran-2026.html',
        'img': 'article',
        'alt': ('Le dôme blanc du Capitole, à Washington, sous un ciel bleu, avec un drapeau américain en berne au-dessus de '
                'l’entrée et deux feux rouges au premier plan'),
        'meta': 'États-Unis · novembre 2026',
        'titre': 'États-Unis : le Sénat refuse de limiter les pouvoirs de guerre de Trump contre l’Iran',
    },
    'sources': [
        {'org': 'Ballotpedia', 'fond': '#e6edf9', 'coul': '#1f4e96',
         'liens': [('https://news.ballotpedia.org/2026/11/05/trump-issued-four-executive-orders-two-memoranda-and-seven-proclamations-in-october/',
                    'Ballotpedia : Trump’s executive orders in October 2026')]},
        {'org': 'NPR', 'fond': '#fdeee6', 'coul': '#b4471a',
         'liens': [('https://www.kut.org/politics/2026-11-03/democrats-win-full-control-of-congress-ushering-in-a-new-era-of-divided-government',
                    'NPR : Democrats win full control of Congress'),
                   ('https://youtu.be/A2qlSUh2PAQ', '▶ AP : Democrats win control of Congress')]},
        {'org': 'PBS', 'fond': '#e0f2ef', 'coul': '#16705f',
         'liens': [('https://www.pbs.org/newshour/politics/supreme-court-says-feds-lisa-cook-can-keep-her-job-for-now-but-it-upholds-other-trump-firings',
                    'PBS : The Fed’s Lisa Cook can keep her job, for now'),
                   ('https://youtu.be/0qFP4iPN5u4', '▶ PBS NewsHour : The Fed is a unique agency')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 09 · à lire en 5 minutes',
        'maj': '6 décembre 2026',
        'titre_h1': 'Les pouvoirs<br>du président',
        'intro': ('Le président des États-Unis réunit ce que la France partage entre deux têtes : il est à la fois '
                  '<strong>chef de l’État et chef du gouvernement</strong>. Élu pour quatre ans, il commande une administration '
                  'immense et la première armée du monde. Mais il gouverne seul face au Congrès : pas de Premier ministre pour '
                  'le protéger, <strong>pas de dissolution</strong> pour faire plier les députés. Sa force dépend donc autant '
                  'des crises et de son camp que des textes.'),
        'citation': '« Quand le président le fait, cela veut dire que ce n’est pas <span style="white-space:nowrap">illégal. »</span>',
        'citation_src': ('Richard Nixon, entretien avec David Frost, diffusé le 19 mai 1977 (« Well, when the president does it, '
                         'that means that it is not illegal », traduit)'),
        'heros_alt': ('Vue depuis la porte d’un hélicoptère : deux hommes en costume se serrent la main sur un tapis, entre deux '
                      'haies de soldats, devant la façade blanche de la Maison-Blanche'),
        'heros_legende': ('Washington, 9 août 1974 : vu depuis l’hélicoptère, Richard Nixon, qui vient de démissionner, serre la '
                          'main de Gerald Ford, son successeur, devant la Maison-Blanche.'),
        'heros_credit': 'Photo : Oliver F. Atkins, Maison-Blanche, domaine public',
        'idees': [
            {'annee': '1789', 'repere': '30 avril · Washington prête serment',
             'titre': 'La Constitution donne au président de vrais pouvoirs, mais lui refuse les deux clés de l’État : la loi et l’argent.',
             'texte': ('L’article II fait de lui le <strong>chef de l’exécutif</strong> et le commandant en chef des armées ; il '
                       'peut opposer son veto, nommer ministres et juges, gracier. Mais seul le Congrès vote les lois et le '
                       '<strong>budget</strong>, et le Sénat confirme ses nominations et peut le <strong>destituer</strong>.'),
             'legende': ('New York, 30 avril 1789 : la main sur la Bible, George Washington prête serment comme premier président '
                         'des États-Unis (lithographie de 1876).'),
             'credit': 'Image : Currier & Ives, Metropolitan Museum of Art, domaine public'},
            {'annee': '1950', 'repere': '27 juin · L’armée envoyée en Corée',
             'titre': 'Le président fait désormais la guerre sans la déclarer : le Congrès a perdu la main sur la paix et la guerre.',
             'texte': ('La Constitution réserve au Congrès le droit de <strong>déclarer la guerre</strong> ; il ne l’a plus fait '
                       'depuis 1942. En 1950, Truman envoie l’armée en Corée sans vote, au nom de son rôle de <strong>commandant '
                       'en chef</strong>. Ses successeurs l’imitent, du Vietnam à l’Iran, en invoquant l’<strong>urgence</strong>.'),
             'legende': ('Washington, 16 décembre 1950 : à son bureau de la Maison-Blanche, Harry Truman signe la proclamation de '
                         'l’état d’urgence nationale, en pleine guerre de Corée.'),
             'credit': 'Photo : Acme, Archives nationales des États-Unis, domaine public'},
            {'annee': '1974', 'repere': '9 août · La démission de Nixon',
             'titre': 'La « présidence impériale » a ses limites : un président qui se croit au-dessus des lois peut être chassé.',
             'texte': ('En 1973, l’historien Arthur Schlesinger dénonce une « <strong>présidence impériale</strong> » qui échappe '
                       'à tout contrôle. Le <strong>Watergate</strong> lui donne raison : Nixon a couvert l’espionnage de ses '
                       'adversaires. Forcé de livrer ses enregistrements et menacé de <strong>destitution</strong>, il démissionne, '
                       'le seul président à l’avoir fait.'),
             'legende': ('Washington, 9 août 1974 : la lettre de démission de Richard Nixon, adressée au secrétaire d’État, tient '
                         'en une phrase.'),
             'credit': 'Document : Archives nationales des États-Unis, domaine public'},
            {'annee': '2025', 'repere': '20 janv. · Les décrets du premier jour',
             'titre': 'Face à un Congrès lent ou divisé, le président gouverne par décrets, mais ce qu’un décret fait, un autre peut le défaire.',
             'texte': ('Un <strong>décret présidentiel</strong> est un ordre donné à l’administration, sans vote du Congrès. Trump '
                       'en signe des dizaines dès son retour, sur l’immigration ou l’énergie. Mais un décret ne peut pas '
                       'contredire la loi : les <strong>juges</strong> en suspendent beaucoup, et le <strong>président '
                       'suivant</strong> peut tout annuler.'),
             'legende': ('Washington, 20 janvier 2025 : le jour de son investiture, Donald Trump signe ses premiers décrets devant '
                         'la foule de la Capital One Arena.'),
             'credit': 'Photo : Maison-Blanche, domaine public'},
            {'annee': '2026', 'repere': '29 juin · L’arrêt Trump v. Slaughter',
             'titre': 'Avec la théorie de l’exécutif unitaire, le président veut commander seul toute l’administration fédérale.',
             'texte': ('Selon cette théorie, tout le pouvoir exécutif appartient au président, qui peut <strong>renvoyer</strong> '
                       'n’importe quel haut fonctionnaire. En 2026, la Cour suprême lui donne raison pour les <strong>agences '
                       'indépendantes</strong>, mais protège encore la banque centrale. Le risque : une administration loyale à '
                       'un homme <strong>plutôt qu’à la loi</strong>.'),
             'legende': ('Washington, 2005 : l’Apex Building, siège de la Commission fédérale du commerce, l’agence dont Trump a '
                         'renvoyé une commissaire en mars 2025.'),
             'credit': 'Photo : Carol M. Highsmith, Bibliothèque du Congrès, domaine public'},
        ],
        'chiffres': [
            {'etiquette': 'Décrets présidentiels et lois, en 2025', 'grand': '225',
             'barres': [('Décrets de Trump', '225', 225, 'r'), ('Lois votées par le Congrès', '72', 72, 'e')],
             'texte': ('Plus de <strong>trois décrets pour une loi</strong> : depuis 1945, aucun président n’en avait signé plus de '
                       'cent la <strong>première année</strong> de son mandat.')},
            {'etiquette': 'Vetos renversés par le Congrès depuis 1789', 'grand': '4 %',
             'barres': [('Vetos présidentiels', '≈ 2 600', 2600, 'e'), ('Renversés par le Congrès', '112', 112, 'r')],
             'texte': ('Il faut les <strong>deux tiers</strong> des voix dans chaque chambre pour passer outre : le veto est une '
                       'arme <strong>presque imparable</strong>.')},
            {'etiquette': 'Sénateurs pour condamner Trump, février 2021', 'grand': '57',
             'barres': [('Pour la condamnation', '57', 57, 'r'), ('Seuil des deux tiers', '67', 67, 'e')],
             'texte': ('Sur <strong>quatre procès</strong> en destitution d’un président, aucun n’a abouti : le seuil protège le '
                       'président tant que son <strong>parti</strong> le soutient.')},
            {'etiquette': 'Années à la Maison-Blanche', 'grand': '12 ans',
             'barres': [('Roosevelt, 1933-1945', '12 ans', 12, 'r'), ('Deux mandats, depuis 1951', '8 ans', 8, 'e')],
             'texte': ('Roosevelt est élu <strong>quatre fois</strong>. Le <strong>22e amendement</strong> limite ensuite chaque '
                       'président à deux mandats : Trump ne peut pas se représenter en 2028.')},
        ],
        'dates_s': 'la plus récente en premier : le président face aux juges et au Congrès',
        'sens': {'v': '▲ Le président gagne du pouvoir', 'r': '▼ Le président est freiné'},
        'dates': [
            {'date': '20 févr. 2026', 'sens': 'r', 'titre': 'La Cour suprême annule les droits de douane',
             'texte': ('Par <strong>6 voix contre 3</strong>, elle juge que la loi d’urgence de 1977 ne permet pas au président de '
                       'taxer les importations : ce pouvoir revient au <strong>Congrès</strong>.')},
            {'date': '1er juil. 2024', 'sens': 'v', 'titre': 'L’immunité présidentielle',
             'texte': ('La Cour accorde au président une <strong>immunité pénale</strong> absolue pour ses pouvoirs propres, et '
                       'présumée pour ses autres <strong>actes officiels</strong>.')},
            {'date': '28 déc. 1977', 'sens': 'v', 'titre': 'La loi sur les pouvoirs économiques d’urgence',
             'texte': ('Le Congrès permet au président, en cas d’<strong>urgence nationale</strong>, de geler des avoirs et de '
                       'bloquer des échanges : c’est la base des <strong>sanctions</strong> américaines.')},
            {'date': '7 nov. 1973', 'sens': 'r', 'titre': 'La loi sur les pouvoirs de guerre',
             'texte': ('Votée malgré le <strong>veto de Nixon</strong>, elle oblige le président à prévenir le Congrès sous '
                       '48 heures et à retirer les troupes s’il n’obtient pas son <strong>accord</strong>.')},
            {'date': '2 juin 1952', 'sens': 'r', 'titre': 'Truman désavoué par la Cour suprême',
             'texte': ('En pleine guerre de Corée, Truman fait saisir les <strong>aciéries</strong> en grève ; la Cour juge qu’il ne '
                       'peut pas le faire <strong>sans une loi</strong>.')},
        ],
        'article_resume': ('Le 19 novembre 2026, le Sénat rejette par <strong>48 voix contre 51</strong> une résolution qui '
                           'ordonnait de retirer les forces engagées contre l’Iran sans l’<strong>aval du Congrès</strong>.'),
        'sources': [
            {'date': '5 nov. 2026',
             'texte': ('Trump ne signe que <strong>4 décrets</strong> en octobre : son second mandat en compte <strong>292</strong>, '
                       'mais le rythme ralentit nettement depuis 2025.')},
            {'date': '3 nov. 2026',
             'texte': ('Les démocrates prennent la <strong>Chambre et le Sénat</strong> : dès janvier 2027, Trump doit gouverner '
                       'face à un <strong>Congrès hostile</strong>.')},
            {'date': '29 juin 2026',
             'texte': ('La Cour suprême empêche, pour l’instant, Trump de renvoyer une gouverneure de la <strong>Réserve '
                       'fédérale</strong> sans l’avoir <strong>entendue</strong>.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 09 · 5-minute read',
        'maj': '6 December 2026',
        'titre_h1': 'Presidential<br>power',
        'intro': ('The president of the United States combines what France splits between two leaders: he is both '
                  '<strong>head of state and head of government</strong>. Elected for four years, he runs a vast administration '
                  'and commands the world’s strongest military. Yet he governs alone in front of Congress: no prime minister to '
                  'shield him, <strong>no power to dissolve</strong> the legislature. His strength therefore depends as much on '
                  'crises and on his party as on the texts.'),
        'citation': '“Well, when the president does it, that means that it is not <span style="white-space:nowrap">illegal.”</span>',
        'citation_src': 'Richard Nixon, interview with David Frost, broadcast on 19 May 1977',
        'heros_alt': ('Seen from a helicopter door: two men in suits shake hands on a carpet, between two lines of soldiers, in '
                      'front of the white facade of the White House'),
        'heros_legende': ('Washington, 9 August 1974: seen from the helicopter, Richard Nixon, who has just resigned, shakes hands '
                          'with his successor Gerald Ford in front of the White House.'),
        'heros_credit': 'Photo: Oliver F. Atkins, White House, public domain',
        'idees': [
            {'annee': '1789', 'repere': '30 April · Washington takes the oath',
             'titre': 'The Constitution gives the president real powers, but denies him the two keys of the state: lawmaking and money.',
             'texte': ('Article II makes him <strong>chief executive</strong> and commander in chief of the armed forces; he can '
                       'veto bills, appoint ministers and judges, and grant pardons. But only Congress passes laws and the '
                       '<strong>budget</strong>, and the Senate confirms his nominees and can <strong>remove</strong> him.'),
             'legende': ('New York, 30 April 1789: his hand on the Bible, George Washington takes the oath as the first president '
                         'of the United States (lithograph, 1876).'),
             'credit': 'Image: Currier & Ives, Metropolitan Museum of Art, public domain'},
            {'annee': '1950', 'repere': '27 June · Troops sent to Korea',
             'titre': 'Presidents now wage war without declaring it: Congress has lost control over war and peace.',
             'texte': ('The Constitution gives Congress the power to <strong>declare war</strong>; it has not done so since 1942. '
                       'In 1950, Truman sent troops to Korea without a vote, as <strong>commander in chief</strong>. His '
                       'successors followed suit, from Vietnam to Iran, citing <strong>emergencies</strong>.'),
             'legende': ('Washington, 16 December 1950: at his White House desk, Harry Truman signs the proclamation of a national '
                         'emergency, in the middle of the Korean War.'),
             'credit': 'Photo: Acme, US National Archives, public domain'},
            {'annee': '1974', 'repere': '9 Aug · Nixon resigns',
             'titre': 'The “imperial presidency” has limits: a president who thinks he is above the law can be driven out.',
             'texte': ('In 1973, the historian Arthur Schlesinger denounced an “<strong>imperial presidency</strong>” beyond any '
                       'control. <strong>Watergate</strong> proved him right: Nixon had covered up the spying on his opponents. '
                       'Forced to hand over his tapes and facing <strong>impeachment</strong>, he resigned, the only president '
                       'ever to do so.'),
             'legende': ('Washington, 9 August 1974: Richard Nixon’s letter of resignation, addressed to the Secretary of State, '
                         'is one sentence long.'),
             'credit': 'Document: US National Archives, public domain'},
            {'annee': '2025', 'repere': '20 Jan · Day-one executive orders',
             'titre': 'Faced with a slow or divided Congress, presidents govern by executive order, but what one order does, another can undo.',
             'texte': ('An <strong>executive order</strong> is an instruction to the administration, with no vote in Congress. '
                       'Trump signed dozens as soon as he returned, on immigration or energy. But an order cannot contradict the '
                       'law: <strong>judges</strong> block many of them, and the <strong>next president</strong> can cancel them all.'),
             'legende': ('Washington, 20 January 2025: on the day of his inauguration, Donald Trump signs his first executive orders '
                         'in front of the crowd at Capital One Arena.'),
             'credit': 'Photo: White House, public domain'},
            {'annee': '2026', 'repere': '29 June · Trump v. Slaughter',
             'titre': 'With the unitary executive theory, the president wants to command the whole federal government alone.',
             'texte': ('According to this theory, all executive power belongs to the president, who can <strong>fire</strong> any '
                       'senior official. In 2026, the Supreme Court sided with him on <strong>independent agencies</strong>, but '
                       'still protected the central bank. The risk: officials loyal to one man <strong>rather than to the '
                       'law</strong>.'),
             'legende': ('Washington, 2005: the Apex Building, headquarters of the Federal Trade Commission, the agency from which '
                         'Trump fired a commissioner in March 2025.'),
             'credit': 'Photo: Carol M. Highsmith, Library of Congress, public domain'},
        ],
        'chiffres': [
            {'etiquette': 'Executive orders and laws, in 2025', 'grand': '225',
             'barres': [('Trump’s executive orders', '225', 225, 'r'), ('Laws passed by Congress', '72', 72, 'e')],
             'texte': ('More than <strong>three orders for every law</strong>: since 1945, no president had signed more than a '
                       'hundred in the <strong>first year</strong> of a term.')},
            {'etiquette': 'Vetoes overridden by Congress since 1789', 'grand': '4%',
             'barres': [('Presidential vetoes', '≈ 2,600', 2600, 'e'), ('Overridden by Congress', '112', 112, 'r')],
             'texte': ('A <strong>two-thirds majority</strong> in each chamber is needed to override: the veto is an '
                       '<strong>almost unbeatable</strong> weapon.')},
            {'etiquette': 'Senators voting to convict Trump, February 2021', 'grand': '57',
             'barres': [('To convict', '57', 57, 'r'), ('Two-thirds threshold', '67', 67, 'e')],
             'texte': ('Of <strong>four impeachment trials</strong> of a president, none has led to removal: the threshold protects '
                       'a president as long as his <strong>party</strong> stands by him.')},
            {'etiquette': 'Years in the White House', 'grand': '12 years', 'taille': 44,
             'barres': [('Roosevelt, 1933-1945', '12 years', 12, 'r'), ('Two terms, since 1951', '8 years', 8, 'e')],
             'texte': ('Roosevelt was elected <strong>four times</strong>. The <strong>22nd Amendment</strong> then limited every '
                       'president to two terms: Trump cannot run again in 2028.')},
        ],
        'dates_s': 'the most recent first: the president against the courts and Congress',
        'sens': {'v': '▲ The president gains power', 'r': '▼ The president is checked'},
        'dates': [
            {'date': '20 Feb 2026', 'sens': 'r', 'titre': 'The Supreme Court strikes down the tariffs',
             'texte': ('By <strong>6 votes to 3</strong>, it rules that the 1977 emergency law does not allow the president to tax '
                       'imports: that power belongs to <strong>Congress</strong>.')},
            {'date': '1 July 2024', 'sens': 'v', 'titre': 'Presidential immunity',
             'texte': ('The Court grants the president absolute <strong>criminal immunity</strong> for his core powers, and presumed '
                       'immunity for his other <strong>official acts</strong>.')},
            {'date': '28 Dec 1977', 'sens': 'v', 'titre': 'The International Emergency Economic Powers Act',
             'texte': ('Congress allows the president, in a <strong>national emergency</strong>, to freeze assets and block trade: '
                       'the basis of American <strong>sanctions</strong>.')},
            {'date': '7 Nov 1973', 'sens': 'r', 'titre': 'The War Powers Resolution',
             'texte': ('Passed over <strong>Nixon’s veto</strong>, it requires the president to notify Congress within 48 hours and '
                       'to withdraw troops without its <strong>approval</strong>.')},
            {'date': '2 June 1952', 'sens': 'r', 'titre': 'Truman rebuffed by the Supreme Court',
             'texte': ('During the Korean War, Truman seized the striking <strong>steel mills</strong>; the Court rules he cannot '
                       'do so <strong>without a law</strong>.')},
        ],
        'article_resume': ('On 19 November 2026, the Senate rejected by <strong>48 votes to 51</strong> a resolution ordering the '
                           'withdrawal of the forces engaged against Iran without <strong>congressional approval</strong>.'),
        'sources': [
            {'date': '5 Nov 2026',
             'texte': ('Trump signed only <strong>4 executive orders</strong> in October: his second term now counts '
                       '<strong>292</strong>, but the pace has slowed sharply since 2025.')},
            {'date': '3 Nov 2026',
             'texte': ('Democrats win the <strong>House and the Senate</strong>: from January 2027, Trump must govern with a '
                       '<strong>hostile Congress</strong>.')},
            {'date': '29 June 2026',
             'texte': ('The Supreme Court blocks Trump, for now, from firing a governor of the <strong>Federal Reserve</strong> '
                       'without giving her a <strong>hearing</strong>.')},
        ],
    },
}
