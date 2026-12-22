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

REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py president "
             "(ne pas régénérer l'ancienne version).")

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
        {'img': 'decrets', 'cadre': '62% 50%'},
        {'img': 'ftc', 'cadre': '50% 50%'},
    ],
    'images': {
        'heros': 'images/pres-nixon-depart.webp',
        'washington': 'images/pres-investiture-washington.webp',
        'truman': 'images/pres-truman-urgence.webp',
        'lettre': 'images/pres-lettre-nixon.webp',
        'decrets': 'images/pres-decrets-2025.webp',
        'ftc': 'images/pres-siege-ftc.webp',
        'p_washington': 'images/independance-portrait-washington.webp', 'p_truman': 'images/guerrefroide-portrait-truman.webp',
        'p_roosevelt': 'images/newdeal-portrait-roosevelt.webp', 'p_nixon': 'images/pres-portrait-nixon.webp',
        'p_trump': 'images/pres-portrait-trump.webp',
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
        'hauteur_idees': 645,
        'ligne': 'États-Unis · Fiche 09 · à lire en 10 minutes',
        'maj': '16 décembre 2026',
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
             'titre': 'Face à un Congrès bloqué, le président gouverne par décrets, mais ce qu’un décret fait, un autre le défait.',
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
        'hauteur_idees': 645,
        'ligne': 'United States · Fiche 09 · 10-minute read',
        'maj': '16 December 2026',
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
             'titre': 'When Congress stalls, presidents rule by executive order, but what one order does, another can undo.',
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


# Idées écrites « comme un cours » (16 décembre 2026) : deux paragraphes par idée, exemples en rouge (<b class="exm">),
# personnes en bleu (<b class="prs" data-p="...">), expliqués au survol (EXPL_FR / EXPL_EN, TEXTE[...]['personnes']).
COURS_FR = [
    ['L’article II fait du président le chef de l’exécutif, mais presque chacun de ses pouvoirs passe par une autre institution. <b class="prs" data-p="washington">George Washington</b> l’apprend dès août 1789 : il se rend en personne au Sénat, avec son ministre de la Guerre, pour lui demander son avis sur <b class="exm">un traité avec les Creeks</b>, un peuple indien du Sud. Pris de court, les sénateurs renvoient la question à une commission ; le président repart agacé, revient deux jours plus tard chercher leurs réponses, et <strong>traitera ensuite par écrit</strong> avec le Sénat.',
     'Même un pouvoir qui lui appartient en propre reste encadré. Le veto lui permet de refuser une loi, mais pas de la réécrire : en avril 1792, Washington utilise <b class="exm">le tout premier veto</b> contre une loi qui répartit les sièges de la Chambre entre les États, qu’il juge contraire à la Constitution. La Chambre tente de passer outre et échoue ; elle vote aussitôt un nouveau texte, que le président signe. <strong>Le président peut bloquer une loi, mais c’est le Congrès qui l’écrit.</strong>'],
    ['La Constitution donne au Congrès le droit de déclarer la guerre et au président celui de commander l’armée : ce partage a été contourné dès que les guerres sont devenues lointaines. Quand la Corée du Nord envahit le Sud, en juin 1950, <b class="prs" data-p="truman">Harry Truman</b> envoie l’armée américaine sans demander de vote. Interrogé par les journalistes, il refuse de parler de guerre : il s’agit, dit-il, d’<b class="exm">une « action de police »</b> menée sous le drapeau de l’ONU. Le mot est habile : <strong>sans guerre déclarée, le Congrès n’a rien à voter</strong>.',
     'Ses successeurs reprennent la méthode. En 2011, <b class="exm">l’intervention en Libye</b> commence par des frappes ordonnées par Barack Obama, avec la France et le Royaume-Uni, pour protéger les civils d’un soulèvement contre Kadhafi ; le Congrès n’a rien autorisé. Trois mois plus tard, la Chambre refuse de voter l’opération mais ne coupe pas non plus les crédits : la guerre continue. Une fois les avions partis, <strong>le Congrès ne peut plus que protester</strong>.'],
    ['Le Watergate commence par un cambriolage au siège du parti démocrate, en 1972, mais il devient une crise de régime quand le président défend son pouvoir plutôt que la vérité. En octobre 1973, <b class="prs" data-p="nixon">Richard Nixon</b> ordonne de renvoyer le procureur spécial qui enquête sur lui. Son ministre de la Justice démissionne plutôt que d’obéir, son adjoint aussi : <b class="exm">le « massacre du samedi soir »</b> indigne le pays et <strong>relance l’enquête</strong> au lieu de l’arrêter.',
     'Nixon refuse ensuite de livrer les enregistrements de ses conversations, au nom du « privilège de l’exécutif » : un président, dit-il, n’a pas à rendre de comptes à la justice sur ses échanges confidentiels. Dans <b class="exm">l’arrêt United States contre Nixon</b>, la Cour suprême le rejette à l’unanimité en juillet 1974. Leur existence a été révélée à l’été 1973 par un ancien collaborateur. Peu après, une bande qui prouve qu’il a freiné l’enquête est rendue publique, et son propre parti le lâche. <strong>Même le président doit obéir au juge.</strong>'],
    ['Un décret n’est pas une loi : c’est un ordre que le président donne à ses services, sans le faire voter, aussi vite écrit que défait. Ce pouvoir peut servir de grandes causes. En 1948, les sénateurs du Sud bloquent toute loi contre la ségrégation ; Truman se tourne alors vers l’armée, dont il est le chef, et signe <b class="exm">le décret 9981</b>, qui impose l’égalité de traitement dans les forces armées. L’application est lente, mais la ségrégation officielle de l’armée disparaît pendant la guerre de Corée : <strong>sans loi, mais pas sans effet</strong>.',
     'Mais ce qu’un décret donne, un autre peut le retirer. Le cas le plus net est <b class="exm">l’oléoduc Keystone XL</b>, un tuyau géant censé amener le pétrole du Canada vers la côte du Golfe : comme il franchit la frontière, le président doit l’autoriser. Barack Obama refuse en 2015, <b class="prs" data-p="trump">Donald Trump</b> relance le projet dès 2017, et Joe Biden retire l’autorisation le jour de son investiture : la compagnie abandonne. <strong>Le projet suit le président du moment.</strong>'],
    ['La théorie de l’exécutif unitaire tient en une phrase : si l’article II confie le pouvoir exécutif à un seul président, ceux qui l’exercent pour lui doivent pouvoir être renvoyés par lui. En 1933, <b class="prs" data-p="roosevelt">Franklin Roosevelt</b> écarte William Humphrey, commissaire de la Commission fédérale du commerce nommé avant lui, au motif qu’il s’oppose à sa politique. Humphrey meurt avant la fin du procès, mais sa succession le poursuit : dans <b class="exm">l’affaire Humphrey</b>, la Cour suprême donne tort à Roosevelt en 1935. <strong>Les commissions deviennent « indépendantes ».</strong>',
     'Presque un siècle plus tard, la logique s’inverse. En mars 2025, Trump renvoie <b class="exm">Rebecca Slaughter</b>, commissaire démocrate de la même commission, parce que son travail ne correspond pas aux priorités de son administration. Elle gagne devant les premiers juges, en s’appuyant sur l’arrêt de 1935, puis perd devant la Cour suprême, qui l’annule. Le président peut désormais <strong>renvoyer ceux qui l’empêchent d’agir</strong>, sauf, pour l’instant, à la banque centrale.'],
]

COURS_EN = [
    ['Article II makes the president chief executive, but almost every one of his powers runs through another institution. <b class="prs" data-p="washington">George Washington</b> learned this as early as August 1789: he went to the Senate in person, with his secretary of war, to ask for its advice on <b class="exm">a treaty with the Creeks</b>, a southern Native nation. Caught off guard, the senators sent the question to a committee; the president left irritated, came back two days later for their answers, and <strong>afterwards dealt with the Senate in writing</strong>.',
     'Even a power that is his alone stays boxed in. The veto lets him refuse a law, not rewrite it: in April 1792, Washington used <b class="exm">the very first veto</b> against a bill dividing the House seats among the states, which he judged unconstitutional. The House tried to override and failed; it promptly passed a new text, which the president signed. <strong>A president can block a law, but Congress writes it.</strong>'],
    ['The Constitution gives Congress the power to declare war and the president command of the army: that division was sidestepped as soon as wars became distant. When North Korea invaded the South in June 1950, <b class="prs" data-p="truman">Harry Truman</b> sent the American army without asking for a vote. Questioned by reporters, he refused to call it a war: it was, he said, <b class="exm">a “police action”</b> carried out under the UN flag. The word was clever: <strong>with no declared war, Congress has nothing to vote on</strong>.',
     'His successors kept the method. In 2011, <b class="exm">the intervention in Libya</b> began with strikes ordered by Barack Obama, alongside France and the United Kingdom, to protect civilians in Benghazi, threatened by Gaddafi’s forces; Congress had authorized nothing, though it kept funding the American share. Three months later, the House refused to vote for the operation but did not cut its funding either: the war went on, and nobody was held to account. Once the planes have left, <strong>Congress can only protest</strong>.'],
    ['Watergate began with a burglary at Democratic Party headquarters in 1972, but it became a constitutional crisis when the president defended his power rather than the truth. In October 1973, <b class="prs" data-p="nixon">Richard Nixon</b> ordered the special prosecutor investigating him to be fired. His attorney general resigned rather than obey, and so did his deputy: <b class="exm">the “Saturday Night Massacre”</b> outraged the country and <strong>revived the investigation</strong> instead of ending it.',
     'Nixon then refused to hand over the recordings of his conversations, in the name of “executive privilege”: a president, he argued, does not answer to the courts for his confidential talks. In <b class="exm">United States v. Nixon</b>, the Supreme Court rejected him unanimously in July 1974. Their existence had been revealed in the summer of 1973 by a former aide. Soon after, a tape proving that he had slowed the investigation was made public, and his own party abandoned him. <strong>Even the president must obey the judge.</strong>'],
    ['An executive order is not a law: it is an order the president gives to his departments, without a vote, as quick to write as to undo. This power can serve great causes. In 1948, southern senators blocked every law against segregation; Truman turned to the army, which he commands, and signed <b class="exm">Executive Order 9981</b>, requiring equal treatment in the armed forces. Enforcement was slow, but official segregation in the military disappeared during the Korean War: <strong>no law, but not without effect</strong>.',
     'But what one order gives, another can take away. The clearest case is <b class="exm">the Keystone XL pipeline</b>, a giant pipe meant to carry Canadian oil to the Gulf Coast: because it crosses the border, the president must authorize it. Barack Obama refused in 2015, <b class="prs" data-p="trump">Donald Trump</b> revived the project in 2017, and Joe Biden withdrew the permit on the day he took office: the company gave up. <strong>The project follows the president of the day.</strong>'],
    ['The unitary executive theory fits in one sentence: if Article II gives executive power to a single president, those who wield it for him must be removable by him. It runs into an old exception. In 1933, <b class="prs" data-p="roosevelt">Franklin Roosevelt</b> removed William Humphrey, a commissioner of the Federal Trade Commission appointed before him, because he opposed his policies. Humphrey died before the end of the case, but his estate sued: in <b class="exm">the Humphrey case</b>, the Supreme Court ruled against Roosevelt in 1935. <strong>The commissions became “independent”.</strong>',
     'Almost a century later, the logic is reversed. In March 2025, Trump fired <b class="exm">Rebecca Slaughter</b>, a Democratic commissioner of the same commission, because her work did not match his administration’s priorities. She won before the lower courts, relying on the 1935 ruling, then lost before the Supreme Court, which overturned it. The president can now <strong>remove those who stand in his way</strong>, except, for now, at the central bank.'],
]
for _l, _c in (('fr', COURS_FR), ('en', COURS_EN)):
    for _ti, _co in zip(TEXTE[_l]['idees'], _c):
        _ti['cours'] = _co


def _e(quand, titre, visuel, recit, en):
    return {'quand': quand, 'titre': titre, 'visuel': visuel, 'recit': recit, 'en': en}


EXPL_FR = [
    [_e('New York · 22-24 août 1789', 'Washington au Sénat',
        [('echange', 'Washington', 'Sénat', 'Sept questions sur un traité avec les Creeks', 'Un renvoi en commission, puis des réponses deux jours plus tard')],
        'La Constitution dit que le président conclut les traités « sur l’avis et avec le consentement » du Sénat, mais personne ne sait ce que « l’avis » veut dire. Washington prend le texte à la lettre : il vient s’asseoir au Sénat, avec son ministre Henry Knox. La séance est <b>tendue</b>, les sénateurs demandent du temps, et le président ne revient plus en personne. Depuis, il <b>négocie seul</b>, puis soumet le texte fini au Sénat.',
        'Washington’s visit to the Senate in 1789 set the pattern: presidents negotiate treaties alone, then submit them to the Senate for consent.'),
     _e('Philadelphie · 5-14 avril 1792', 'Le premier veto de l’histoire',
        [('frise', [('14 avril 1792', 'Washington signe le nouveau texte du Congrès.', True),
                    ('6 avril 1792', 'La Chambre tente de passer outre et échoue.', False),
                    ('5 avril 1792', 'Premier veto : Washington renvoie la loi.', False)])],
        'Après le recensement de 1790, il faut répartir les sièges de la Chambre. Le texte voté donne à certains États plus de sièges que leur population ne le justifie. Les conseillers de Washington sont <b>partagés</b> : Jefferson et le ministre de la Justice, Edmund Randolph, jugent la loi contraire à la Constitution, et le président les suit. Il ne propose rien d’autre : il laisse le Congrès <b>recommencer</b>.',
        'Washington’s 1792 veto of an apportionment bill, the first in history, showed that a president can block a law while Congress writes the replacement.')],
    [_e('Washington · 27-29 juin 1950', 'L’« action de police » de Truman',
        [('duo', ('Ce que dit Truman', 'Les États-Unis aident l’ONU à rétablir la paix : ce n’est pas une guerre.'),
                 ('Ce que cela évite', 'Une déclaration de guerre et un vote du Congrès.'))],
        'Le 25 juin, la Corée du Nord franchit le 38e parallèle. Deux jours plus tard, le Conseil de sécurité de l’ONU appelle à aider le Sud, en l’absence de l’URSS qui boycotte ses séances. Truman ordonne dans la foulée à l’aviation et à la marine d’intervenir, puis envoie des soldats au sol. Le 29 juin, un journaliste lui demande s’il s’agit d’une action de police : <b>c’est exactement cela</b>, répond-il. La guerre durera trois ans.',
        'Truman called the Korean War a “police action” in 1950, which let him fight it without asking Congress for a declaration of war.'),
     _e('Libye et Washington · mars-juin 2011', 'La Libye de 2011, sans vote',
        [('chiffres', [('123 contre 295', 'voix : la Chambre refuse d’autoriser l’opération', True),
                       ('180 contre 238', 'voix : elle refuse aussi de couper les crédits', False)])],
        'En mars 2011, une résolution de l’ONU autorise la protection des civils libyens, que Kadhafi menace. Les États-Unis lancent les premières frappes avant de passer le relais à l’OTAN. La Maison-Blanche soutient que son rôle d’appui ne revient pas à faire la guerre : il n’y a pas d’<b>« hostilités »</b>. Des élus des deux partis protestent, mais l’opération se poursuit jusqu’à la chute de Kadhafi.',
        'In Libya in 2011, Obama went to war without congressional authorization, and the House declined both to approve it and to defund it.')],
    [_e('Washington · samedi 20 octobre 1973', 'Le « massacre du samedi soir »',
        [('liste', 'Les quatre hommes du samedi soir',
          ['Nixon ordonne de renvoyer le procureur Archibald Cox', 'Le ministre de la Justice, Elliot Richardson, démissionne',
           'Son adjoint, William Ruckelshaus, refuse et part aussi', 'Robert Bork, numéro trois, renvoie Cox'], 3)],
        'Cox avait été nommé en mai pour enquêter en toute indépendance. Il réclame les enregistrements de la Maison-Blanche, et la veille, il refuse en public le compromis que Nixon lui propose. Le mot « massacre » est une image de presse : personne n’est tué, mais <b>le président écarte celui qui enquête sur lui</b>. Le Congrès s’indigne, et la Chambre commence à étudier une procédure de destitution.',
        'The 1973 “Saturday Night Massacre” showed that firing the person investigating the president can backfire politically.'),
     _e('Washington · 24 juillet 1974', 'L’arrêt United States contre Nixon',
        [('duo', ('Nixon plaide', 'Le « privilège de l’exécutif » protège toutes les conversations du président, sans limite.'),
                 ('La Cour répond', 'Il existe, mais il cède devant une enquête criminelle.'))],
        'Le nouveau procureur spécial, Leon Jaworski, réclame 64 conversations enregistrées ; Nixon ne livre que des versions caviardées. La Cour tranche en seize jours, à huit voix contre zéro, un neuvième juge s’étant récusé. Parmi eux, <b>trois nommés par Nixon</b>, dont le président de la Cour, Warren Burger, qui rédige l’arrêt. La Maison-Blanche cède.',
        'United States v. Nixon (1974) held that executive privilege is not absolute and that a president must hand over evidence in a criminal case.')],
    [_e('Washington · 26 juillet 1948', 'Le décret 9981',
        [('liste', 'Ce que le décret ordonne',
          ['L’égalité de traitement et de chances dans toutes les forces armées', 'Sans distinction de race, de couleur, de religion ni d’origine',
           'Un comité chargé de veiller à son application'], 0)],
        'Truman avait proposé au Congrès des lois sur les droits civiques, bloquées par les élus du Sud. En pleine campagne électorale, il choisit ce qu’il peut faire <b>seul</b> : l’armée, dont il est le chef. Les généraux freinent, et l’application varie d’une branche à l’autre. C’est la guerre de Corée, avec ses pertes, qui rend la <b>mixité des unités</b> nécessaire.',
        'Executive Order 9981 (1948) desegregated the US armed forces without a vote in Congress.'),
     _e('Alberta, Nebraska et Washington · 2015-2021', 'L’oléoduc Keystone XL',
        [('frise', [('20 janvier 2021', 'Joe Biden retire l’autorisation ; la compagnie abandonne en juin.', True),
                    ('2017-2019', 'Donald Trump relance le projet, autorisé en 2017 puis de nouveau en 2019.', False),
                    ('2015', 'Barack Obama refuse l’autorisation.', False)])],
        'Le tuyau devait relier les sables bitumineux de l’Alberta au Nebraska, puis à la côte du golfe du Mexique. Il a divisé les écologistes et les partisans du pétrole pendant dix ans, et chaque président l’a traité comme un <b>test de sa politique énergétique</b>. L’idée revient en 2026 : Trump a promis de le terminer.',
        'The Keystone XL pipeline was refused, revived and revoked by three successive presidents without a single law being passed.')],
    [_e('Washington · 1933-1935', 'L’affaire Humphrey',
        [('duo', ('La règle de 1935', 'Le Congrès peut protéger les commissaires d’une commission indépendante : le président ne les renvoie que pour une faute.'),
                 ('Le raisonnement de la Cour', 'La Commission juge et fait des règles : elle n’est pas purement « exécutive ».'))],
        'William Humphrey siège à la Commission fédérale du commerce depuis 1925. Roosevelt, qui le juge trop proche des grandes entreprises, lui demande de partir. Humphrey refuse, meurt en 1934, et sa succession réclame les salaires dus. En 1935, la Cour donne raison à sa succession à l’unanimité. Ce précédent a protégé pendant <b>quatre-vingt-dix ans</b> les agences indépendantes.',
        'In Humphrey’s Executor (1935), the Supreme Court held that Congress may protect commissioners of independent agencies from being fired at will.'),
     _e('Washington · mars 2025-29 juin 2026', 'Le renvoi de Rebecca Slaughter',
        [('duo', ('Ce que dit l’administration', 'Un commissaire fédéral exerce le pouvoir du président : il doit pouvoir le renvoyer.'),
                 ('Ce que disait Slaughter', 'Le Congrès a voulu une commission indépendante, dont les membres sont protégés.'))],
        'Trump lui écrit que son maintien est incompatible avec les priorités de son administration. Les premiers juges la rétablissent, en s’appuyant sur la règle de 1935. La Cour suprême tranche en juin 2026 par <b>six voix contre trois</b>, sous la plume du président Roberts : « Si quoi que ce soit subsiste de Humphrey’s, la Cour l’annule ». La banque centrale reste, pour l’instant, à part.',
        'In Trump v. Slaughter (2026), the Supreme Court overruled Humphrey’s Executor and allowed the president to fire FTC commissioners.')],
]
for _ti, _ex in zip(TEXTE['fr']['idees'], EXPL_FR):
    _ti['expl'] = _ex

TEXTE['fr']['personnes'] = {
    'washington': {'nom': 'George Washington', 'role': 'Premier président des États-Unis · 1732-1799', 'img': 'p_washington', 'cadre': '50% 30%',
                   'visuel': [('frise', [('1794', 'Il mobilise la milice contre la révolte du whisky, en Pennsylvanie.', True),
                                         ('1792', 'Il utilise pour la première fois le veto.', False),
                                         ('1789', 'Il devient le premier président.', False)])],
                   'recit': 'Rien dans la Constitution ne dit comment on est président : <b>Washington invente la fonction</b>. Il ne tient pas à tout décider, s’entoure de ministres, et teste les limites de son pouvoir sans jamais les forcer. Chacun de ses gestes devient un <b>précédent</b>, qu’il s’agisse de traiter avec le Sénat par écrit ou d’utiliser le veto avec prudence.',
                   'en': 'George Washington invented the presidency by trial and error, and each of his choices became a precedent.'},
    'truman': {'nom': 'Harry Truman', 'role': 'Président des États-Unis · 1945-1953', 'img': 'p_truman', 'cadre': '50% 30%',
               'visuel': [('frise', [('11 avril 1951', 'Il renvoie le général MacArthur, qui contestait sa conduite de la guerre.', True),
                                     ('27 juin 1950', 'Il envoie l’armée en Corée sans vote du Congrès.', False),
                                     ('26 juillet 1948', 'Il signe le décret 9981 sur l’armée.', False)])],
               'recit': 'Vice-président devenu président à la mort de Roosevelt, il gouverne une Amérique qui s’installe dans la guerre froide. Il décide vite et seul : décret sur l’armée, guerre sans déclaration. Mais il se heurte aussi à des <b>limites</b> : quand MacArthur critique en public sa stratégie, il le renvoie, au nom du principe que <b>c’est le président qui commande l’armée</b>, et non l’inverse.',
               'en': 'Harry Truman used executive power boldly, sending troops to Korea and desegregating the army, but he also fired General MacArthur to assert civilian control.'},
    'nixon': {'nom': 'Richard Nixon', 'role': 'Président des États-Unis · 1969-1974', 'img': 'p_nixon', 'cadre': '50% 30%',
              'visuel': [('chiffres', [('49 sur 50', 'États remportés à sa réélection, en 1972', True),
                                       ('Moins de 2 ans', 'plus tard, il démissionne', False)])],
              'recit': 'Il est l’un des présidents les plus largement réélus de l’histoire, ce qui le conduit à penser que ses électeurs lui ont donné <b>carte blanche</b>. Pour lui, un ordre du président ne peut pas être illégal. C’est cette idée que la Cour suprême rejette en 1974, et qui fait de lui le <b>seul président</b> à avoir démissionné.',
              'en': 'Richard Nixon won reelection by a landslide, then resigned when he claimed his office put him above the courts.'},
    'trump': {'nom': 'Donald Trump', 'role': 'Président des États-Unis · 2017-2021 et depuis 2025', 'img': 'p_trump', 'cadre': '50% 30%',
              'visuel': [('frise', [('20 janvier 2025', 'Il est investi pour un second mandat, quatre ans après avoir quitté la Maison-Blanche.', True),
                                    ('20 janvier 2017', 'Il est investi pour la première fois.', False)])],
              'recit': 'Il a fait de la présidence un instrument <b>plus personnel</b> que ses prédécesseurs : renvois dans les agences, décrets en nombre, recours aux urgences. À son retour, il se heurte surtout aux <b>juges</b>, qui bloquent une partie de ses ordres, et à une opinion très partagée. Son second mandat est le terrain d’essai de l’exécutif unitaire.',
              'en': 'Donald Trump has turned the presidency into a more personal instrument, testing the limits of executive power against the courts.'},
    'roosevelt': {'nom': 'Franklin D. Roosevelt', 'role': 'Président des États-Unis · 1933-1945', 'img': 'p_roosevelt', 'cadre': '50% 30%',
                  'visuel': [('duo', ('Ce qu’il voulait', 'Écarter un commissaire hostile à sa politique.'),
                                     ('Ce qu’il a obtenu', 'Une défaite à l’unanimité devant la Cour suprême.'))],
                  'recit': 'Roosevelt est le président qui a le plus agrandi l’État fédéral : le New Deal fait grossir l’exécutif, avec une myriade d’agences. Il veut les <b>commander toutes</b>, et la Cour lui dit non pour celles qui ne sont pas purement exécutives. Le président le plus puissant de son siècle a donc lui-même <b>perdu</b> la bataille de l’exécutif unitaire.',
                  'en': 'Franklin Roosevelt built the modern federal bureaucracy, then lost his attempt to fire commissioners at will.'},
}

EXPL_EN = [
    [_e('New York · 22-24 August 1789', 'Washington at the Senate',
        [('echange', 'Washington', 'Senate', 'Seven questions on a treaty with the Creeks', 'A referral to committee, then answers two days later')],
        'The Constitution says the president makes treaties “by and with the advice and consent” of the Senate, but nobody knows what “advice” means. Washington takes it literally: he comes to sit in the Senate, with his secretary Henry Knox. The session is <b>tense</b>, the senators ask for time, and the president never returns in person. Since then, he <b>negotiates alone</b>, then submits the finished text to the Senate.',
        'Washington’s visit to the Senate in 1789 set the pattern: presidents negotiate treaties alone, then submit them to the Senate for consent.'),
     _e('Philadelphia · 5-14 April 1792', 'The first veto in history',
        [('frise', [('14 April 1792', 'Washington signs Congress’s new text.', True),
                    ('6 April 1792', 'The House tries to override and fails.', False),
                    ('5 April 1792', 'First veto: Washington sends the bill back.', False)])],
        'After the 1790 census, House seats must be divided up. The bill passed gives some states more seats than their population justifies. Washington’s advisers are <b>divided</b>: Jefferson and Attorney General Edmund Randolph judge the law unconstitutional, and the president follows them. He proposes nothing else: he lets Congress <b>start again</b>.',
        'Washington’s 1792 veto of an apportionment bill, the first in history, showed that a president can block a law while Congress writes the replacement.')],
    [_e('Washington · 27-29 June 1950', 'Truman’s “police action”',
        [('duo', ('What Truman says', 'The United States is helping the UN restore peace: it is not a war.'),
                 ('What this avoids', 'A declaration of war and a vote in Congress.'))],
        'On 25 June, North Korea crosses the 38th parallel. Two days later, the UN Security Council calls for help for the South, with the USSR boycotting its sessions. Truman immediately orders the air force and navy to intervene, then sends ground troops. On 29 June, a reporter asks whether this is a police action: <b>that is exactly what it amounts to</b>, he answers. The war will last three years.',
        'Truman called the Korean War a “police action” in 1950, which let him fight it without asking Congress for a declaration of war.'),
     _e('Libya and Washington · March-June 2011', 'Libya in 2011, without a vote',
        [('chiffres', [('123 to 295', 'votes: the House refuses to authorize the operation', True),
                       ('180 to 238', 'votes: it also refuses to cut off funding', False)])],
        'In March 2011, a UN resolution authorizes the protection of Libyan civilians, whom Gaddafi is threatening. The United States launches the first strikes before handing over to NATO. The White House argues that its supporting role does not amount to war: there are no <b>“hostilities”</b>. Members of both parties protest, but the operation continues until Gaddafi falls.',
        'In Libya in 2011, Obama went to war without congressional authorization, and the House declined both to approve it and to defund it.')],
    [_e('Washington · Saturday 20 October 1973', 'The “Saturday Night Massacre”',
        [('liste', 'The four men of Saturday night',
          ['Nixon orders special prosecutor Archibald Cox fired', 'Attorney General Elliot Richardson resigns',
           'His deputy, William Ruckelshaus, refuses and leaves too', 'Robert Bork, number three, fires Cox'], 3)],
        'Cox had been appointed in May to investigate independently. He demands the White House recordings, and the day before, he publicly rejects a compromise offered by Nixon. The word “massacre” is a press image: nobody is killed, but <b>the president removes the man investigating him</b>. Congress is outraged, and the House begins to study impeachment proceedings.',
        'The 1973 “Saturday Night Massacre” showed that firing the person investigating the president can backfire politically.'),
     _e('Washington · 24 July 1974', 'United States v. Nixon',
        [('duo', ('Nixon argues', '“Executive privilege” protects all the president’s conversations, without limit.'),
                 ('The Court answers', 'It exists, but it yields to a criminal investigation.'))],
        'The new special prosecutor, Leon Jaworski, demands 64 recorded conversations; Nixon hands over only edited versions. The Court rules in sixteen days, eight votes to none, a ninth justice having recused himself. Among them are <b>three Nixon appointees</b>, including Chief Justice Warren Burger, who writes the opinion. The White House gives in.',
        'United States v. Nixon (1974) held that executive privilege is not absolute and that a president must hand over evidence in a criminal case.')],
    [_e('Washington · 26 July 1948', 'Executive Order 9981',
        [('liste', 'What the order requires',
          ['Equal treatment and opportunity in all the armed forces', 'Regardless of race, color, religion or national origin',
           'A committee to oversee its enforcement'], 0)],
        'Truman had proposed civil rights laws to Congress, blocked by southern members. In the middle of an election campaign, he chooses what he can do <b>alone</b>: the army, which he commands. The generals drag their feet, and enforcement varies from one branch to another. It is the Korean War, with its losses, that makes <b>integrated units</b> necessary.',
        'Executive Order 9981 (1948) desegregated the US armed forces without a vote in Congress.'),
     _e('Alberta, Nebraska and Washington · 2015-2021', 'The Keystone XL pipeline',
        [('frise', [('20 January 2021', 'Joe Biden withdraws the permit; the company gives up in June.', True),
                    ('2017-2019', 'Donald Trump revives the project, permitted in 2017 and again in 2019.', False),
                    ('2015', 'Barack Obama refuses the permit.', False)])],
        'The pipe was meant to link the Alberta oil sands to Nebraska, then to the Gulf of Mexico coast. It divided environmentalists and oil supporters for ten years, and each president treated it as a <b>test of his energy policy</b>. The idea returns in 2026: Trump has promised to finish it.',
        'The Keystone XL pipeline was refused, revived and revoked by three successive presidents without a single law being passed.')],
    [_e('Washington · 1933-1935', 'The Humphrey case',
        [('duo', ('The 1935 rule', 'Congress may protect the commissioners of an independent commission: the president may remove them only for cause.'),
                 ('The Court’s reasoning', 'The Commission judges and makes rules: it is not purely “executive”.'))],
        'William Humphrey has sat on the Federal Trade Commission since 1925. Roosevelt, who thinks him too close to big business, asks him to leave. Humphrey refuses, dies in 1934, and his estate claims the salary owed. In 1935, the Court unanimously sides with the estate. This precedent protected independent agencies for <b>ninety years</b>.',
        'In Humphrey’s Executor (1935), the Supreme Court held that Congress may protect commissioners of independent agencies from being fired at will.'),
     _e('Washington · March 2025-29 June 2026', 'The firing of Rebecca Slaughter',
        [('duo', ('What the administration says', 'A federal commissioner wields the president’s power: he must be able to remove her.'),
                 ('What Slaughter said', 'Congress wanted an independent commission, whose members are protected.'))],
        'Trump writes to her that her continued service is inconsistent with his administration’s priorities. The lower courts reinstate her, relying on the 1935 rule. The Supreme Court rules in June 2026 by <b>six votes to three</b>, in an opinion by Chief Justice Roberts: “If anything more is left of Humphrey’s, the Court overrules it.” The central bank, for now, stays apart.',
        'In Trump v. Slaughter (2026), the Supreme Court overruled Humphrey’s Executor and allowed the president to fire FTC commissioners.')],
]
for _ti, _ex in zip(TEXTE['en']['idees'], EXPL_EN):
    _ti['expl'] = _ex

TEXTE['en']['personnes'] = {
    'washington': {'nom': 'George Washington', 'role': 'First President of the United States · 1732-1799', 'img': 'p_washington', 'cadre': '50% 30%',
                   'visuel': [('frise', [('1794', 'He mobilizes the militia against the Whiskey Rebellion in Pennsylvania.', True),
                                         ('1792', 'He uses the veto for the first time.', False),
                                         ('1789', 'He becomes the first president.', False)])],
                   'recit': 'Nothing in the Constitution says how to be president: <b>Washington invents the job</b>. He does not insist on deciding everything, surrounds himself with ministers, and tests the limits of his power without ever forcing them. Each of his gestures becomes a <b>precedent</b>, whether dealing with the Senate in writing or using the veto with caution.',
                   'en': 'George Washington invented the presidency by trial and error, and each of his choices became a precedent.'},
    'truman': {'nom': 'Harry Truman', 'role': 'President of the United States · 1945-1953', 'img': 'p_truman', 'cadre': '50% 30%',
               'visuel': [('frise', [('11 April 1951', 'He fires General MacArthur, who was challenging his conduct of the war.', True),
                                     ('27 June 1950', 'He sends the army to Korea without a vote in Congress.', False),
                                     ('26 July 1948', 'He signs Executive Order 9981 on the army.', False)])],
               'recit': 'A vice president who became president on Roosevelt’s death, he governs an America settling into the Cold War. He decides quickly and alone: an order on the army, a war without a declaration. But he also meets <b>limits</b>: when MacArthur publicly criticizes his strategy, he fires him, on the principle that <b>the president commands the army</b>, and not the other way round.',
               'en': 'Harry Truman used executive power boldly, sending troops to Korea and desegregating the army, but he also fired General MacArthur to assert civilian control.'},
    'nixon': {'nom': 'Richard Nixon', 'role': 'President of the United States · 1969-1974', 'img': 'p_nixon', 'cadre': '50% 30%',
              'visuel': [('chiffres', [('49 of 50', 'states won at his 1972 reelection', True),
                                       ('Under 2 years', 'later, he resigns', False)])],
              'recit': 'He is one of the most widely reelected presidents in history, which leads him to think his voters gave him <b>a blank check</b>. For him, an order from the president cannot be illegal. That is the idea the Supreme Court rejects in 1974, and it makes him the <b>only president</b> ever to resign.',
              'en': 'Richard Nixon won reelection by a landslide, then resigned when he claimed his office put him above the courts.'},
    'trump': {'nom': 'Donald Trump', 'role': 'President of the United States · 2017-2021 and since 2025', 'img': 'p_trump', 'cadre': '50% 30%',
              'visuel': [('frise', [('20 January 2025', 'He is sworn in for a second term, four years after leaving the White House.', True),
                                    ('20 January 2017', 'He is sworn in for the first time.', False)])],
              'recit': 'He has made the presidency an instrument <b>more personal</b> than his predecessors did: firings in the agencies, executive orders in large numbers, use of emergencies. On his return, he runs mainly into the <b>judges</b>, who block some of his orders, and into a deeply divided public. His second term is the testing ground of the unitary executive.',
              'en': 'Donald Trump has turned the presidency into a more personal instrument, testing the limits of executive power against the courts.'},
    'roosevelt': {'nom': 'Franklin D. Roosevelt', 'role': 'President of the United States · 1933-1945', 'img': 'p_roosevelt', 'cadre': '50% 30%',
                  'visuel': [('duo', ('What he wanted', 'To remove a commissioner hostile to his policies.'),
                                     ('What he got', 'A unanimous defeat before the Supreme Court.'))],
                  'recit': 'Roosevelt is the president who expanded the federal government the most: the New Deal makes the executive grow, with a host of agencies. He wants to <b>command them all</b>, and the Court tells him no for those that are not purely executive. The most powerful president of his century therefore <b>lost</b> the battle of the unitary executive himself.',
                  'en': 'Franklin Roosevelt built the modern federal bureaucracy, then lost his attempt to fire commissioners at will.'},
}
