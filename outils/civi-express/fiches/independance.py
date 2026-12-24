"""Fiche express États-Unis n° 01 : L'indépendance et les Pères fondateurs (décembre 2026).

Faits vérifiés le 6 décembre 2026 :
- Paine, Common Sense, appendice de l'édition Bradford du 14 février 1776 (texte Gutenberg) :
  « We have it in our power to begin the world over again ».
- Dette britannique : 75 millions de livres en 1756, 133 millions en 1763 (OpenStax, U.S. History, 5.1).
- Yorktown : 9 000 Américains et 9 000 Français partent vers Yorktown le 28 septembre 1781 (brochure NPS,
  Washington-Rochambeau Revolutionary Route).
- Recensement de 1790 : 694 280 esclaves (17,8 %) ; Virginie 292 627 sur 747 610 (39 %) ; Massachusetts 0.
- Jefferson : plus de 600 personnes réduites en esclavage au cours de sa vie (Monticello : 607, « plus de 610 »).
- Gallup, 24 juin 2026 : 77 % pensent que les fondateurs seraient déçus (71 % en 2013, 42 % en 2001).
- PBS News / NPR / Marist, 1er juillet 2026 : 83 % jugent que le pays s'est éloigné de ses principes fondateurs.
- Maison-Blanche, 9 novembre 2026 : message pour le « National American History and Founders Month ».
15 décembre 2026 : chaque idée est réécrite « comme un cours » (champ `cours`, maquette K) avec ses exemples en rouge (`exm`)
expliqués au survol (maquette R1, EXPL_FR / EXPL_EN) et cinq personnes en bleu (Franklin, Jefferson, Paine, Washington, Hamilton ;
portraits `independance-portrait-*.webp`). Exemples (tous absents des autres fiches des États-Unis, vérifié par grep) : loi du
timbre, Boston Tea Party ; « Le Sens commun », Déclaration des droits de Virginie ; Saratoga, bataille de la baie de Chesapeake ;
passage supprimé de la Déclaration, ordonnance du Nord-Ouest, testament de Washington ; Tea Party de 2009, comédie musicale
Hamilton. Aucune des 5 dates (1775, 2 juillet 1776, 1783, 1789, 1791) ni des 4 chiffres n'est reprise dans le cours.
Vérifié le 15 décembre 2026 (recherche web) : testament de Washington (Mount Vernon : 317 personnes réduites en esclavage en 1799,
123 à Washington, libérées au décès de Martha, 153 « dower slaves » des Custis non libérables, valet William Lee libéré tout de
suite ; Martha signe l'affranchissement en décembre 1800, effet le 1er janvier 1801, mort de Martha le
22 mai 1802) ; passage de Jefferson sur la traite supprimé (« in complaisance to South Carolina & Georgia », Notes de Jefferson ;
marchands du Nord « carriers ») ; Santelli sur CNBC le 19 février 2009, manifestations du 15 avril 2009 ; « Common Sense » publié
le 10 janvier 1776 (Bell), chiffres de vente contestés (Paine disait 120 000 en trois mois : non repris).
De mémoire (non revérifié en ligne, faits classiques) : loi du timbre votée en mars 1765, Congrès de New York d'octobre 1765 (neuf
colonies), abrogation et Declaratory Act le 18 mars 1766, interrogatoire de Franklin par les Communes en février 1766 ; Tea Act de
1773, 342 caisses, Actes intolérables de 1774 ; Déclaration des droits de Virginie (George Mason, 12 juin 1776) ; comité des cinq,
projet présenté le 28 juin 1776, mot d'Adams (« vous écrivez dix fois mieux que moi ») d'après son récit de 1822, épitaphe de
Jefferson ; Paine arrivé en 1774 avec une lettre de Franklin, « The American Crisis » du 19 décembre 1776 lu aux troupes ;
Saratoga (capitulation de Burgoyne le 17 octobre 1777), traité d'alliance du 6 février 1778, aide secrète de Beaumarchais ;
bataille des caps de Virginie le 5 septembre 1781 (de Grasse contre Graves), assaut de nuit des redoutes 9 et 10 le 14 octobre
1781 (Hamilton, fusils non chargés) ; Washington nommé en juin 1775, démission de sa commission à Annapolis le 23 décembre 1783,
mot prêté à George III (« le plus grand homme du monde ») ; ordonnance du Nord-Ouest du 13 juillet 1787 (article 6, clause des
fugitifs) ; Hamilton à Broadway le 6 août 2015, Pulitzer 2016, livre de Ron Chernow ; victoire des républicains à la Chambre en 2010.
Portraits : voir la fin du compte rendu de la session (auteurs et licences : tous des tableaux du XVIIIe ou du début du XIXe siècle,
domaine public).
"""

# Fiche refaite en « cours complet » le 22 décembre 2026, écrite à la main : voir outils/civi-express/cours/independance.py
REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py independance "
             "(ne pas régénérer l'ancienne version).")

FICHE = {
    'slug': 'l-independance-et-les-peres-fondateurs',
    'surligne': 'rgba(200,150,30,.3)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'L’indépendance et les Pères fondateurs',
             'titre_fr': 'L’indépendance et les Pères fondateurs · Civilisation anglophone',
             'titre_en': 'Independence and the Founding Fathers · Civilisation anglophone',
             'description': ('Fiche express sur l’indépendance des États-Unis et les Pères fondateurs : consentement à l’impôt, '
                             'nationalisme civique, aide de la France, esclavage, usages politiques des fondateurs. En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '58% 50%'},
    'idees': [
        {'img': 'the', 'cadre': '50% 60%'},
        {'img': 'statue', 'cadre': '45% 50%'},
        {'img': 'yorktown', 'cadre': '50% 45%'},
        {'img': 'stearns', 'cadre': '62% 50%'},
        {'img': 'nokings', 'cadre': '60% 40%'},
    ],
    'images': {
        'heros': 'images/histoire-declaration.webp',
        'the': 'images/independance-tea-party.webp',
        'statue': 'images/independance-statue-george-iii.webp',
        'yorktown': 'images/independance-yorktown.webp',
        'stearns': 'images/independance-mount-vernon.webp',
        'nokings': 'images/independance-no-kings.webp',
        'p_franklin': 'images/independance-portrait-franklin.webp', 'p_jefferson': 'images/independance-portrait-jefferson.webp',
        'p_paine': 'images/independance-portrait-paine.webp', 'p_washington': 'images/independance-portrait-washington.webp',
        'p_hamilton': 'images/independance-portrait-hamilton.webp',
        'article': '../../../../actualites/en/images/us-no-kings-vote-early-2026.webp',
    },
    'mots': [
        ('the Founding Fathers', 'les Pères fondateurs'),
        ('the Thirteen Colonies', 'les treize colonies'),
        ('no taxation without representation', 'pas d’impôt sans représentation'),
        ('the consent of the governed', 'le consentement des gouvernés'),
        ('unalienable rights', 'des droits inaliénables'),
        ('the pursuit of happiness', 'la recherche du bonheur'),
        ('a Loyalist', 'un loyaliste (fidèle au roi)'),
        ('a slaveholder', 'un propriétaire d’esclaves'),
        ('the Bill of Rights', 'la Déclaration des droits (1791)'),
        ('originalism', 'l’originalisme'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/us-no-kings-vote-early-2026.html',
        'img': 'article',
        'alt': 'Rassemblement du mouvement No Kings',
        'meta': 'États-Unis · octobre 2026',
        'titre': 'États-Unis : le mouvement « No Kings » appelle à voter tôt avant les élections de mi-mandat',
    },
    'sources': [
        {'org': 'Maison-Blanche', 'fond': '#fbe9ea', 'coul': '#a3232a',
         'liens': [('https://www.whitehouse.gov/briefings-statements/2026/11/presidential-message-on-national-american-history-and-founders-month/',
                    'The White House : Presidential Message on Founders Month'),
                   ('https://youtu.be/5sZqC7K0Jqs', '▶ PBS NewsHour : What Trump gets wrong about the Smithsonian')]},
        {'org': 'PBS News · NPR · Marist', 'fond': '#efe6f6', 'coul': '#6a3490',
         'liens': [('https://www.pbs.org/newshour/politics/poll-most-americans-think-the-u-s-has-strayed-from-its-founding-principles',
                    'PBS News : Most Americans think the U.S. has strayed from its founding principles'),
                   ('https://youtu.be/OpAoPIDi9Y4', '▶ PBS NewsHour : America at 250, new poll finds nation divided')]},
        {'org': 'Gallup', 'fond': '#dff1ee', 'coul': '#0b6158',
         'liens': [('https://news.gallup.com/poll/711842/250-years-say-founders-disappointed.aspx',
                    'Gallup : At 250 Years, 77% Say U.S. Founders Would Be Disappointed')]},
    ],
}

TEXTE = {
    'fr': {
        'hauteur_idees': 615,
        'ligne': 'États-Unis · Fiche 01 · à lire en 10 minutes',
        'maj': '15 décembre 2026',
        'titre_h1': 'L’indépendance et<br>les Pères fondateurs',
        'intro': ('Entre <strong>1765 et 1791</strong>, treize colonies britanniques rompent avec leur roi, gagnent une guerre de huit ans '
                  'et inventent un régime nouveau : une <strong>république</strong> fondée sur des droits et sur le consentement des citoyens. '
                  'Les hommes qui mènent cette rupture, Washington, Jefferson, Adams, Franklin ou Hamilton, sont devenus les '
                  '<strong>Pères fondateurs</strong>, une référence que tous les camps politiques invoquent encore.'),
        'citation': '« Nous avons le pouvoir de recommencer <span style="white-space:nowrap">le monde. »</span>',
        'citation_src': ('Thomas Paine, <i>Le Sens commun</i> (<i>Common Sense</i>), appendice, février 1776 '
                         '(« We have it in our power to begin the world over again », traduit)'),
        'heros_alt': 'Tableau de John Trumbull : le projet de Déclaration d’indépendance présenté au Congrès',
        'heros_legende': '28 juin 1776 : le projet de Déclaration d’indépendance présenté au Congrès, peint par John Trumbull en 1818.',
        'heros_credit': 'Tableau : John Trumbull, Capitole des États-Unis, domaine public',
        'idees': [
            {'annee': '1773', 'repere': '16 déc. · Boston Tea Party',
             'titre': 'La révolte naît d’une question de consentement, pas d’argent.',
             'texte': ('Endetté par la guerre contre la France, Londres veut faire payer les colonies : timbre en 1765, puis taxe sur le thé. '
                       'Les colons refusent moins l’impôt que son origine, car ils n’élisent <strong>aucun député</strong> au Parlement. '
                       'Leur mot d’ordre, « <strong>pas d’impôt sans représentation</strong> », fait du <strong>consentement</strong> '
                       'le cœur de la démocratie américaine.'),
             'legende': '16 décembre 1773 : des colons jettent le thé de la Compagnie des Indes dans le port de Boston (lithographie de Nathaniel Currier, 1846).',
             'credit': 'Domaine public'},
            {'annee': '1776', 'repere': '4 juil. · la Déclaration',
             'titre': 'Les États-Unis sont une nation fondée sur une idée.',
             'texte': ('La Déclaration d’indépendance ne parle ni de langue, ni de religion, ni d’origine. Elle affirme que les hommes naissent '
                       '<strong>égaux</strong>, avec des <strong>droits inaliénables</strong>, et qu’un gouvernement ne tient son pouvoir que du '
                       '<strong>consentement des gouvernés</strong>. On devient américain en adhérant à ces principes : c’est un '
                       '<strong>nationalisme civique</strong>.'),
             'legende': '9 juillet 1776 : à New York, après la lecture de la Déclaration, la foule abat la statue du roi George III (tableau idéalisé de Johannes Oertel, vers 1852).',
             'credit': 'Domaine public'},
            {'annee': '1781', 'repere': '19 oct. · Yorktown',
             'titre': 'L’indépendance est gagnée par les armes, avec l’aide décisive de la France.',
             'texte': ('Après la victoire de Saratoga, la France s’allie aux insurgés en 1778 : argent, armes, soldats et flotte. '
                       'À Yorktown, <strong>la moitié des troupes</strong> qui encerclent l’armée britannique sont françaises. '
                       'Cette dette nourrit le récit de l’<strong>amitié franco-américaine</strong>, de La Fayette à aujourd’hui.'),
             'legende': '19 octobre 1781 : la reddition britannique à Yorktown, entre l’armée française (à gauche) et l’armée américaine (à droite), tableau de John Trumbull (1820).',
             'credit': 'Domaine public'},
            {'annee': '1787', 'repere': '17 sept. · la Constitution',
             'titre': 'Les fondateurs proclament l’égalité mais gardent l’esclavage.',
             'texte': ('Jefferson, qui écrit « tous les hommes sont créés égaux », possède <strong>plus de 600 esclaves</strong> au cours de sa vie. '
                       'La Constitution de 1787 protège l’esclavage sans le nommer : un esclave y compte pour <strong>trois cinquièmes</strong> '
                       'd’une personne dans le partage des sièges. Seule la guerre de Sécession tranchera cette <strong>contradiction fondatrice</strong>.'),
             'legende': 'Mount Vernon : George Washington, qui possède plus de cent esclaves, au milieu de ceux qui font la moisson (tableau idéalisé de Junius Brutus Stearns, 1851).',
             'credit': 'Domaine public'},
            {'annee': '2025', 'repere': '14 juin · No Kings',
             'titre': 'Chaque camp se réclame des Pères fondateurs.',
             'texte': ('Les conservateurs défendent une lecture <strong>originaliste</strong> de la Constitution, fidèle au sens qu’elle avait en 1787. '
                       'Leurs adversaires reprennent le refus du roi de 1776 : le 14 juin 2025, des millions d’Américains défilent contre Trump au cri de '
                       '« <strong>No Kings</strong> ». Le passé fondateur est devenu un <strong>champ de bataille</strong> politique.'),
             'legende': '14 juin 2025 : à Manhattan, une manifestante brandit une pancarte « No Kings! » (pas de rois).',
             'credit': 'Photo : Rhododendrites, CC BY-SA 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'Dette britannique après la guerre de Sept Ans', 'grand': '133 M£',
             'barres': [('1756, avant la guerre', '75 M£', 75, 'e'), ('1763, après la guerre', '133 M£', 133, 'r')],
             'texte': 'La guerre contre la France a <strong>presque doublé</strong> la dette. Pour la rembourser, Londres taxe les colonies, qui n’ont <strong>jamais voté</strong> ces impôts.'},
            {'etiquette': 'Soldats français en route vers Yorktown, 1781', 'grand': '9 000',
             'barres': [('Soldats américains', '9 000', 9000, 'e'), ('Soldats français', '9 000', 9000, 'r')],
             'texte': 'Une armée alliée <strong>à parts égales</strong>, et une <strong>flotte française</strong> qui ferme la baie de Chesapeake aux renforts britanniques.'},
            {'etiquette': 'Esclaves recensés aux États-Unis en 1790', 'grand': '694 280',
             'barres': [('Virginie', '39 %', 39, 'r'), ('Tout le pays', '18 %', 18, 'e'), ('Massachusetts', '0 %', 0, 'c')],
             'texte': 'Près d’<strong>un habitant sur cinq</strong> est esclave au premier recensement. Au <strong>Sud</strong>, en Virginie, terre de Washington et de Jefferson, c’est presque <strong>quatre sur dix</strong>.'},
            {'etiquette': 'Pensent que les fondateurs seraient déçus du pays', 'grand': '77 %',
             'barres': [('2001', '42 %', 42, 'c'), ('2013', '71 %', 71, 'e'), ('2026', '77 %', 77, 'r')],
             'texte': 'Les Américains <strong>admirent toujours</strong> leurs fondateurs, mais jugent de plus en plus que le pays s’est <strong>éloigné de leur idéal</strong>.'},
        ],
        'dates_s': 'la plus récente en premier : de la rupture avec Londres à la république',
        'sens': {'v': '▲ Bâtir la république', 'r': '⚑ Rompre avec Londres'},
        'dates': [
            {'date': '15 déc. 1791', 'sens': 'v', 'titre': 'La Déclaration des droits entre en vigueur',
             'texte': 'Les <strong>dix premiers amendements</strong> garantissent les libertés d’expression, de religion et de la presse, ou le droit de porter des armes. Ils sont au cœur des <strong>débats d’aujourd’hui</strong>.'},
            {'date': '30 avr. 1789', 'sens': 'v', 'titre': 'Washington, premier président',
             'texte': 'Élu à l’<strong>unanimité</strong> des grands électeurs, il prête serment à New York. En refusant un troisième mandat, il fixe une <strong>règle des deux mandats</strong>, inscrite dans la Constitution en 1951.'},
            {'date': '3 sept. 1783', 'sens': 'r', 'titre': 'Le traité de Paris',
             'texte': 'Londres <strong>reconnaît l’indépendance</strong> des treize États, dont le territoire s’étend désormais jusqu’au <strong>Mississippi</strong>.'},
            {'date': '2 juil. 1776', 'sens': 'r', 'titre': 'Le Congrès vote l’indépendance',
             'texte': 'Les colonies se déclarent <strong>États libres et indépendants</strong>. Le texte qui le justifie, la Déclaration, est adopté deux jours plus tard : le <strong>4 Juillet</strong> devient la fête nationale.'},
            {'date': '19 avr. 1775', 'sens': 'r', 'titre': 'Lexington et Concord',
             'texte': 'Premiers coups de feu entre miliciens et soldats britanniques près de Boston : la querelle fiscale devient une <strong>guerre</strong>, qui durera <strong>huit ans</strong>.'},
        ],
        'article_resume': ('Le <strong>17 octobre 2026</strong>, le mouvement dont le nom reprend le <strong>refus du roi</strong> de 1776 '
                           'pousse au <strong>vote anticipé</strong> avant les élections de mi-mandat.'),
        'sources': [
            {'date': '9 nov. 2026',
             'texte': 'Pour le « mois de l’histoire américaine et des fondateurs », le président accuse des « idéologues de la gauche radicale » de présenter le passé du pays comme une <strong>source de honte</strong> et vise le <strong>Smithsonian</strong>.'},
            {'date': '1er juil. 2026',
             'texte': '<strong>83 %</strong> des Américains estiment que le pays s’est <strong>éloigné de ses principes fondateurs</strong>, dont 47 % qu’il s’en est « beaucoup » éloigné.'},
            {'date': '24 juin 2026',
             'texte': '<strong>77 %</strong> pensent que les signataires de la Déclaration seraient <strong>déçus</strong> du pays, mais <strong>69 %</strong> jugent qu’il a au moins en partie réalisé ses idéaux.'},
        ],
    },
    'en': {
        'hauteur_idees': 615,
        'ligne': 'United States · Fiche 01 · 10-minute read',
        'maj': '15 December 2026',
        'titre_h1': 'Independence and<br>the Founding Fathers',
        'h1_taille': 60,
        'intro': ('Between <strong>1765 and 1791</strong>, thirteen British colonies broke with their king, won an eight-year war '
                  'and invented a new kind of government: a <strong>republic</strong> founded on rights and on the consent of its citizens. '
                  'The men who led this break, Washington, Jefferson, Adams, Franklin or Hamilton, became the '
                  '<strong>Founding Fathers</strong>, a reference that every political camp still invokes.'),
        'citation': '“We have it in our power to begin the world <span style="white-space:nowrap">over again.”</span>',
        'citation_src': 'Thomas Paine, <i>Common Sense</i>, appendix, February 1776',
        'heros_alt': 'Painting by John Trumbull: the draft of the Declaration of Independence presented to Congress',
        'heros_legende': '28 June 1776: the draft of the Declaration of Independence is presented to Congress, painted by John Trumbull in 1818.',
        'heros_credit': 'Painting: John Trumbull, United States Capitol, public domain',
        'idees': [
            {'annee': '1773', 'repere': '16 Dec · Boston Tea Party',
             'titre': 'The revolt was about consent, not money.',
             'texte': ('In debt after the war against France, London wanted the colonies to pay: a stamp tax in 1765, then a tax on tea. '
                       'The colonists objected less to the tax than to where it came from, since they elected <strong>no members</strong> of Parliament. '
                       'Their slogan, “<strong>no taxation without representation</strong>”, made <strong>consent</strong> '
                       'the heart of American democracy.'),
             'legende': '16 December 1773: colonists throw the East India Company’s tea into Boston Harbor (lithograph by Nathaniel Currier, 1846).',
             'credit': 'Public domain'},
            {'annee': '1776', 'repere': '4 July · the Declaration',
             'titre': 'The United States is a nation founded on an idea.',
             'texte': ('The Declaration of Independence says nothing about language, religion or origin. It states that all men are created '
                       '<strong>equal</strong>, with <strong>unalienable rights</strong>, and that a government draws its power only from the '
                       '<strong>consent of the governed</strong>. You become American by embracing these principles: this is '
                       '<strong>civic nationalism</strong>.'),
             'legende': '9 July 1776: in New York, after the Declaration is read, the crowd pulls down the statue of King George III (idealised painting by Johannes Oertel, c. 1852).',
             'credit': 'Public domain'},
            {'annee': '1781', 'repere': '19 Oct · Yorktown',
             'titre': 'Independence was won by arms, with decisive help from France.',
             'texte': ('After the victory at Saratoga, France allied with the rebels in 1778: money, weapons, soldiers and a fleet. '
                       'At Yorktown, <strong>half of the troops</strong> surrounding the British army were French. '
                       'This debt feeds the story of <strong>Franco-American friendship</strong>, from Lafayette to the present day.'),
             'legende': '19 October 1781: the British surrender at Yorktown, between the French army (left) and the American army (right), painting by John Trumbull (1820).',
             'credit': 'Public domain'},
            {'annee': '1787', 'repere': '17 Sept · the Constitution',
             'titre': 'The founders proclaimed equality but kept slavery.',
             'texte': ('Jefferson, who wrote that “all men are created equal”, enslaved <strong>more than 600 people</strong> over his lifetime. '
                       'The 1787 Constitution protects slavery without naming it: an enslaved person counts as <strong>three fifths</strong> '
                       'of a person when seats are shared out. Only the Civil War would settle this <strong>founding contradiction</strong>.'),
             'legende': 'Mount Vernon: George Washington, who owned more than a hundred slaves, among those bringing in the harvest (idealised painting by Junius Brutus Stearns, 1851).',
             'credit': 'Public domain'},
            {'annee': '2025', 'repere': '14 June · No Kings',
             'titre': 'Every camp claims the Founding Fathers.',
             'texte': ('Conservatives defend an <strong>originalist</strong> reading of the Constitution, true to the meaning it had in 1787. '
                       'Their opponents take up the rejection of the king in 1776: on 14 June 2025, millions of Americans marched against Trump chanting '
                       '“<strong>No Kings</strong>”. The founding past has become a political <strong>battleground</strong>.'),
             'legende': '14 June 2025: in Manhattan, a protester holds up a “No Kings!” sign.',
             'credit': 'Photo: Rhododendrites, CC BY-SA 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'British debt after the Seven Years’ War', 'grand': '£133m',
             'barres': [('1756, before the war', '£75m', 75, 'e'), ('1763, after the war', '£133m', 133, 'r')],
             'texte': 'The war against France <strong>nearly doubled</strong> the debt. To repay it, London taxed the colonies, which had <strong>never voted</strong> for these taxes.'},
            {'etiquette': 'French soldiers marching to Yorktown, 1781', 'grand': '9,000',
             'barres': [('American soldiers', '9,000', 9000, 'e'), ('French soldiers', '9,000', 9000, 'r')],
             'texte': 'An allied army <strong>in equal shares</strong>, and a <strong>French fleet</strong> that closed Chesapeake Bay to British reinforcements.'},
            {'etiquette': 'Slaves counted in the United States in 1790', 'grand': '694,280',
             'barres': [('Virginia', '39%', 39, 'r'), ('The whole country', '18%', 18, 'e'), ('Massachusetts', '0%', 0, 'c')],
             'texte': 'Nearly <strong>one inhabitant in five</strong> was enslaved at the first census. In the <strong>South</strong>, in Virginia, home of Washington and Jefferson, it was almost <strong>four in ten</strong>.'},
            {'etiquette': 'Think the founders would be disappointed', 'grand': '77%',
             'barres': [('2001', '42%', 42, 'c'), ('2013', '71%', 71, 'e'), ('2026', '77%', 77, 'r')],
             'texte': 'Americans <strong>still admire</strong> their founders, but more and more believe the country has <strong>strayed from their ideal</strong>.'},
        ],
        'dates_s': 'the most recent first: from the break with London to the republic',
        'sens': {'v': '▲ Building the republic', 'r': '⚑ Breaking with London'},
        'dates': [
            {'date': '15 Dec 1791', 'sens': 'v', 'titre': 'The Bill of Rights comes into force',
             'texte': 'The <strong>first ten amendments</strong> guarantee freedom of speech, religion and the press, or the right to bear arms. They lie at the heart of <strong>today’s debates</strong>.'},
            {'date': '30 Apr 1789', 'sens': 'v', 'titre': 'Washington, the first president',
             'texte': 'Elected <strong>unanimously</strong> by the electors, he takes the oath in New York. By refusing a third term, he sets a <strong>two-term rule</strong>, written into the Constitution in 1951.'},
            {'date': '3 Sept 1783', 'sens': 'r', 'titre': 'The Treaty of Paris',
             'texte': 'London <strong>recognises the independence</strong> of the thirteen States, whose territory now stretches to the <strong>Mississippi</strong>.'},
            {'date': '2 July 1776', 'sens': 'r', 'titre': 'Congress votes for independence',
             'texte': 'The colonies declare themselves <strong>free and independent States</strong>. The text that justifies it, the Declaration, is adopted two days later: the <strong>Fourth of July</strong> becomes the national holiday.'},
            {'date': '19 Apr 1775', 'sens': 'r', 'titre': 'Lexington and Concord',
             'texte': 'The first shots between militiamen and British soldiers near Boston: the quarrel over taxes turns into a <strong>war</strong> that will last <strong>eight years</strong>.'},
        ],
        'article_resume': ('On <strong>17 October 2026</strong>, the movement whose name echoes the <strong>rejection of the king</strong> in 1776 '
                           'urges <strong>early voting</strong> ahead of the midterm elections.'),
        'sources': [
            {'date': '9 Nov 2026',
             'texte': 'For “National American History and Founders Month”, the president accuses “radical left-wing ideologues” of presenting the country’s past as a <strong>source of shame</strong> and targets the <strong>Smithsonian</strong>.'},
            {'date': '1 July 2026',
             'texte': '<strong>83%</strong> of Americans believe the country has <strong>strayed from its founding principles</strong>, 47% that it has strayed “a lot”.'},
            {'date': '24 June 2026',
             'texte': '<strong>77%</strong> think the signers of the Declaration would be <strong>disappointed</strong> in the country, but <strong>69%</strong> say it has at least partly lived up to their ideals.'},
        ],
    },
}


# ---------------------------------------------------------------------------------------------------------------
# Format « comme un cours » (maquette K) + exemples et personnes expliqués au survol (maquette R1), 15 décembre 2026.
# Chaque idée reçoit `cours` (deux paragraphes : l'explication, puis les exemples racontés dans la phrase), `expl` (une
# entrée par <b class="exm">, dans l'ordre) ; `personnes` : dictionnaire des <b class="prs" data-p="...">.
# ---------------------------------------------------------------------------------------------------------------
COURS_FR = [
    ['Après la guerre de Sept Ans, Londres veut que les colonies paient une part de leur défense. Les colons ne contestent pas qu’il faille de l’argent : ils contestent <strong>qui décide</strong>. Aucun d’eux n’élit de député à Westminster, et seules leurs assemblées locales, disent-ils, ont le droit de les <strong>taxer</strong>. Londres répond que le Parlement représente tout l’Empire, même ceux qui ne votent pas. <b class="prs" data-p="franklin">Benjamin Franklin</b>, qui défend les colonies à Londres, résume l’argument devant les Communes : les colons paient volontiers des droits de douane, jamais un impôt voté sans eux.',
     'Le conflit éclate avec <b class="exm">la loi du timbre</b>, une taxe sur tout papier imprimé. Le refus est si général que Londres recule, mais en affirmant qu’elle peut légiférer pour les colonies « dans tous les cas ». Le bras de fer reprend avec <b class="exm">la Boston Tea Party</b> : le thé est devenu moins cher, mais le boire serait accepter la taxe. En jetant les caisses à l’eau, les colons choisissent le <strong>principe</strong> plutôt que le prix, et les lois de punition que Londres leur oppose réunissent les treize colonies.'],
    ['À l’été 1776, le Congrès confie le texte de la rupture à un comité de cinq membres, qui laisse la plume à <b class="prs" data-p="jefferson">Thomas Jefferson</b>. Il ne cherche pas l’originalité : le texte doit <strong>justifier la rupture</strong> devant le monde, d’abord par une longue liste de griefs contre George III, puis par quelques principes simples. Les hommes naissent égaux, ils ont des droits que rien ne peut leur retirer, et un gouvernement qui les bafoue peut être changé par le peuple.',
     'Ces idées avaient déjà été mises en circulation. En janvier, le pamphlet <b class="exm">« Le Sens commun »</b> de <b class="prs" data-p="paine">Thomas Paine</b> avait convaincu bien des colons que le problème était le roi lui-même, pas seulement ses ministres. Quelques semaines avant le projet de Jefferson, <b class="exm">la Déclaration des droits de Virginie</b> avait déjà dit que tous les hommes sont « par nature également libres et indépendants ». La Déclaration d’indépendance rassemble ces <strong>idées de l’époque</strong> en une phrase que tout le monde peut citer.'],
    ['Seuls, les insurgés ne tiendraient pas longtemps face à la première armée et à la première flotte du monde. Tout change avec la capitulation d’une armée britannique à <b class="exm">Saratoga</b> : elle prouve à l’Europe que les rebelles peuvent gagner, et Louis XVI, qui rêve de revanche sur la guerre de Sept Ans, signe l’alliance. Le général <b class="prs" data-p="washington">George Washington</b> perd plus de batailles qu’il n’en gagne, mais il garde son armée en vie, ce qui suffit à user l’adversaire.',
     'La victoire décisive se joue en Virginie, où l’armée de Cornwallis se retranche à Yorktown. Pour que le piège se referme, il faut que la flotte française de l’amiral de Grasse écarte les navires britanniques à <b class="exm">la bataille de la baie de Chesapeake</b> : Cornwallis ne peut plus être ravitaillé ni évacué par mer. À terre, deux redoutes sont ensuite enlevées à la baïonnette en une nuit, l’une par des Américains que conduit <b class="prs" data-p="hamilton">Alexander Hamilton</b>, l’autre par des Français. Cornwallis capitule peu après.'],
    ['Les fondateurs écrivent que « tous les hommes sont créés égaux », mais beaucoup dirigent de grandes plantations cultivées par des esclaves. Personne n’a l’excuse de l’ignorance : la contradiction est discutée dès 1776. Dans son projet, Jefferson avait même reproché à George III d’imposer la traite aux colonies, mais le Congrès a supprimé <b class="exm">le passage sur la traite</b>, pour ne pas fâcher la Caroline du Sud, la Géorgie et des marchands du Nord que ce commerce enrichissait.',
     'Quelques gestes vont pourtant dans l’autre sens. En 1787, pendant que Philadelphie rédige la Constitution, le Congrès de la Confédération vote <b class="exm">l’ordonnance du Nord-Ouest</b>, qui interdit l’esclavage dans les territoires au nord de l’Ohio. Washington prévoit, dans <b class="exm">son testament</b>, d’affranchir les esclaves qui lui appartiennent, mais la majorité de ceux de Mount Vernon dépendent d’un autre héritage et restent en servitude. Ces gestes limités <strong>n’empêchent pas</strong> l’esclavage de s’enraciner dans le Sud.'],
    ['Les fondateurs sont à la fois des hommes du passé et une <strong>autorité</strong> que chacun cite pour appuyer ses idées. À droite, l’<strong>originalisme</strong> demande de lire la Constitution comme ses auteurs l’entendaient en 1787. À gauche, on rappelle plutôt leur méfiance envers le pouvoir d’un seul : les manifestants de « No Kings » reprennent le refus du roi de 1776 et reprochent à Trump de se comporter en monarque, ce que ses partisans rejettent.',
     'Chaque camp s’habille aussi de ce passé. En 2009, contre le plan de relance et les déficits, des manifestants lancent <b class="exm">le mouvement du Tea Party</b>, avec tricornes et drapeaux « Don’t tread on me », pour se dire héritiers des colons de Boston. À l’inverse, <b class="exm">la comédie musicale « Hamilton »</b> fait jouer les fondateurs par des acteurs noirs et latinos pour dire que l’histoire de la nation <strong>appartient à tous</strong> les Américains. Dans les deux cas, on discute moins d’histoire que de la question de savoir <strong>qui est le vrai héritier</strong> de 1776.'],
]
COURS_EN = [
    ['After the Seven Years’ War, London wanted the colonies to pay part of the cost of their defence. The colonists did not deny that money was needed: they disputed <strong>who decides</strong>. None of them elected a member of Parliament, and only their own assemblies, they said, had the right to <strong>tax</strong> them. London replied that Parliament represented the whole Empire, even those who could not vote. <b class="prs" data-p="franklin">Benjamin Franklin</b>, who spoke for the colonies in London, summed up the argument before the Commons: colonists gladly paid customs duties, never a tax voted without them.',
     'The conflict broke out over <b class="exm">the Stamp Act</b>, a tax on every piece of printed paper. The refusal was so widespread that London backed down, but declared that it could legislate for the colonies “in all cases whatsoever”. The standoff resumed with <b class="exm">the Boston Tea Party</b>: tea had become cheaper, but drinking it would mean accepting the tax. By throwing the chests overboard, the colonists chose <strong>principle</strong> over price, and the punitive laws London answered with united the thirteen colonies.'],
    ['In the summer of 1776, Congress gave the task of writing the break to a committee of five, which left the pen to <b class="prs" data-p="jefferson">Thomas Jefferson</b>. He did not look for originality: the text had to <strong>justify the break</strong> before the world, first with a long list of grievances against George III, then with a few simple principles. Men are born equal, they have rights nothing can take away, and a government that tramples them can be changed by the people.',
     'These ideas were already in circulation. In January, the pamphlet <b class="exm">“Common Sense”</b> by <b class="prs" data-p="paine">Thomas Paine</b> had convinced many colonists that the problem was the king himself, not just his ministers. A few weeks before Jefferson’s draft, <b class="exm">the Virginia Declaration of Rights</b> had already said that all men are “by nature equally free and independent”. The Declaration of Independence gathers these <strong>ideas of the age</strong> into one sentence that anyone can quote.'],
    ['Alone, the rebels could not have held out long against the world’s leading army and navy. Everything changed when a British army surrendered at <b class="exm">Saratoga</b>: it proved to Europe that the rebels could win, and Louis XVI, hungry for revenge after the Seven Years’ War, signed the alliance. Money, muskets, officers, then soldiers and ships poured in from France. General <b class="prs" data-p="washington">George Washington</b> lost more battles than he won, but he kept his army alive, which was enough to wear the enemy down.',
     'The decisive victory came in Virginia, where Cornwallis’s army dug in at Yorktown. For the trap to close, the French fleet under Admiral de Grasse had to drive off the British ships at <b class="exm">the Battle of the Chesapeake</b>: Cornwallis could no longer be resupplied or evacuated by sea. On land, two redoubts were then taken with bayonets in a single night, one by Americans led by <b class="prs" data-p="hamilton">Alexander Hamilton</b>, the other by the French. Cornwallis surrendered soon after.'],
    ['The founders wrote that “all men are created equal”, yet many of them ran large plantations worked by slaves. Nobody can plead ignorance: the contradiction was debated as early as 1776. In his draft, Jefferson even blamed George III for forcing the slave trade on the colonies, but Congress struck out <b class="exm">the passage on the slave trade</b>, so as not to offend South Carolina, Georgia and Northern merchants who profited from the trade.',
     'A few gestures nonetheless pointed the other way. In 1787, while Philadelphia was drafting the Constitution, the Confederation Congress passed <b class="exm">the Northwest Ordinance</b>, banning slavery in the territories north of the Ohio. Washington planned, in <b class="exm">his will</b>, to free the slaves he owned, but most of those at Mount Vernon came from another inheritance and remained in bondage. These limited gestures <strong>did not stop</strong> slavery from taking root in the South.'],
    ['The founders are both men of the past and an <strong>authority</strong> that everyone quotes to back up their ideas. On the right, <strong>originalism</strong> asks that the Constitution be read as its authors understood it in 1787. On the left, people recall instead their distrust of one-man rule: “No Kings” marchers echo the rejection of the king in 1776 and accuse Trump of behaving like a monarch, which his supporters reject. The debate is less about the past than about <strong>legitimacy</strong>: who can say what the founders would have wanted?',
     'Each camp also dresses up in this past. In 2009, against the stimulus plan and deficits, protesters launched <b class="exm">the Tea Party movement</b>, with tricorn hats and “Don’t tread on me” flags, to present themselves as heirs of the Boston colonists. By contrast, <b class="exm">the musical “Hamilton”</b> has the founders played by Black and Latino actors to say that the nation’s history <strong>belongs to all</strong> Americans. In both cases, the argument is less about history than about <strong>who is the true heir</strong> of 1776.'],
]
for _L, _C in (('fr', COURS_FR), ('en', COURS_EN)):
    for _ti, _c in zip(TEXTE[_L]['idees'], _C):
        _ti['cours'] = _c


def _e(quand, titre, visuel, recit, en):
    return {'quand': quand, 'titre': titre, 'visuel': visuel, 'recit': recit, 'en': en}

EXPL_FR = [
    [_e('Colonies · 1765-1766', 'La loi du timbre',
        [('frise', [('18 mars 1766', 'Londres abroge la loi, et vote le même jour la Declaratory Act.', True),
                    ('Octobre 1765', 'Neuf colonies envoient des délégués à New York protester.', False),
                    ('Mars 1765', 'Le Parlement vote la taxe sur le papier.', False)])],
        'Le timbre est un cachet payant exigé sur les journaux, les contrats, les diplômes, jusqu’aux cartes à jouer. Il touche surtout les <b>juristes</b>, les imprimeurs et les marchands, ceux qui savent parler et écrire. Les colons organisent des cortèges, boycottent les produits britanniques et forcent les agents du fisc à démissionner. En reculant, Londres sauve la face : la Declaratory Act affirme que son pouvoir sur les colonies n’a <b>aucune limite</b>.',
        'The Stamp Act crisis showed that the colonists accepted British trade rules but not a tax they had not voted.'),
     _e('Boston · 16 décembre 1773', 'La Boston Tea Party',
        [('duo', ('Ce que Londres offre', 'Un thé de la Compagnie des Indes moins cher que celui de la contrebande.'),
                 ('Ce que les colons y voient', 'Un monopole, et une taxe maintenue qu’il faudrait accepter en le buvant.'))],
        'Le Tea Act sauve la Compagnie des Indes, endettée, en lui laissant vendre son thé directement aux colonies. Des <b>Sons of Liberty</b>, certains déguisés en Amérindiens, montent à bord de trois navires et jettent 342 caisses dans le port. Londres répond en 1774 par les <b>lois de punition</b>, que les colons appellent « intolérables » : le port de Boston est fermé, et les autres colonies font cause commune avec lui.',
        'The Boston Tea Party turned a tax dispute into a test of whether Parliament could rule the colonies without their consent.')],
    [_e('Philadelphie · janvier 1776', '« Le Sens commun », de Thomas Paine',
        [('duo', ('Avant le pamphlet', 'On réclame ses droits d’Anglais et on accuse les ministres.'),
                 ('Après', 'On met en cause le roi, et la monarchie héréditaire elle-même.'))],
        'Publié sans nom d’auteur le 10 janvier 1776, le texte est écrit pour être compris de tous, loin du langage des juristes. Paine y soutient qu’il est absurde qu’une île gouverne un continent et qu’un roi tienne son pouvoir de sa naissance : l’Amérique a de quoi se gouverner seule. Ses chiffres de vente, <b>120 000 exemplaires en trois mois</b>, sont sans doute gonflés, mais le texte circule partout dans les colonies.',
        'Paine’s Common Sense made independence thinkable by turning a quarrel with Parliament into a quarrel with monarchy itself.'),
     _e('Williamsburg · 12 juin 1776', 'La Déclaration des droits de Virginie',
        [('frise', [('28 juin 1776', 'Le comité présente au Congrès le projet de Jefferson.', True),
                    ('12 juin 1776', 'La Virginie adopte sa déclaration, rédigée par George Mason.', False)])],
        'La Virginie, la plus grande des colonies, se donne une constitution et une déclaration des droits avant même la rupture officielle. George Mason, planteur et juriste, y écrit que les hommes ont des <b>droits inhérents</b> dont ils ne peuvent priver leur descendance, et que le pouvoir appartient au peuple. Jefferson, qui connaît le texte, le <b>condense</b> en quelques lignes, plus faciles à retenir.',
        'Virginia’s Declaration of Rights, written weeks earlier by George Mason, gave Jefferson the language of natural rights.')],
    [_e('État de New York · octobre 1777', 'La victoire de Saratoga',
        [('frise', [('6 février 1778', 'La France signe un traité d’alliance avec les États-Unis.', True),
                    ('17 octobre 1777', 'Le général Burgoyne capitule avec plus de 5 000 hommes.', False)])],
        'Burgoyne descend du Canada pour couper la Nouvelle-Angleterre des autres colonies. Mais le renfort attendu de New York n’arrive pas, et son armée, enlisée dans les forêts, finit <b>encerclée</b>. Versailles, qui aidait déjà en secret par des envois d’armes, franchit le pas : l’alliance avec une rébellion victorieuse n’est plus un pari. Franklin, à Paris, attendait ce moment.',
        'Saratoga proved to Europe that the rebels could win, which brought France into the war.'),
     _e('Virginie · 5 septembre 1781', 'La bataille de la baie de Chesapeake',
        [('duo', ('Sans la flotte française', 'Cornwallis serait ravitaillé, ou évacué, par la mer.'),
                 ('Avec elle', 'Il est pris au piège entre l’armée de terre et l’océan.'))],
        'Washington et Rochambeau mènent leurs troupes de New York vers le sud en gardant leur but secret, tandis que de Grasse arrive des Antilles avec ses vaisseaux. Au large des caps de Virginie, il tient tête à l’escadre britannique, qui renonce à forcer la baie. L’affrontement fait peu de morts, mais il retire à la Royal Navy le <b>contrôle de la mer</b> au moment où il aurait compté.',
        'A French naval success off Virginia, more than any land battle, doomed Cornwallis at Yorktown.')],
    [_e('Philadelphie · juin-juillet 1776', 'Le passage supprimé de la Déclaration',
        [('duo', ('Ce que Jefferson écrivait', 'Le roi « a mené une guerre cruelle contre la nature humaine elle-même » en imposant la traite.'),
                 ('Ce que le Congrès a gardé', 'Rien sur ce sujet, sauf le reproche d’exciter des « insurrections » chez les colons.'))],
        'Le passage rejette sur le roi une traite que les colons pratiquaient eux-mêmes. Jefferson note plus tard qu’il fut supprimé par égard pour la <b>Caroline du Sud</b> et la <b>Géorgie</b>, qui n’avaient jamais cherché à limiter les importations, et que des marchands du Nord, « transporteurs » eux-mêmes, n’y tenaient pas non plus. La contradiction était donc <b>visible dès le premier jour</b>.',
        'The slave-trade clause cut from the Declaration shows that the contradiction was visible from the very first day.'),
     _e('Congrès de la Confédération · 13 juillet 1787', 'L’ordonnance du Nord-Ouest',
        [('duo', ('Au nord de l’Ohio', 'L’esclavage est interdit : ce sont les futurs Ohio, Indiana, Illinois, Michigan et Wisconsin.'),
                 ('Au sud de l’Ohio', 'Il reste permis, par exemple dans les futurs Kentucky et Tennessee.'))],
        'Ce texte organise les terres de l’ancien Nord-Ouest et fixe la manière dont un territoire devient un État. Son article 6 interdit l’esclavage, mais un autre prévoit que les <b>fugitifs</b> soient rendus à leurs maîtres. Il trace pourtant la première frontière entre un Nord libre et un Sud esclavagiste, que la carte de la guerre de Sécession reprendra à peu près.',
        'The Northwest Ordinance of 1787 drew the first line between free and slave territory.'),
     _e('Mount Vernon · 1799-1801', 'Le testament de Washington',
        [('chiffres', [('317', 'personnes réduites en esclavage à Mount Vernon en 1799', False),
                       ('123', 'appartenant à Washington, à libérer', True),
                       ('153', 'venues de l’héritage de Martha', False)])],
        'Washington rédige son testament en juillet 1799. Il libère tout de suite son valet William Lee et prévoit que les autres soient libres à la mort de sa veuve. Martha, inquiète, signe leur affranchissement dès <b>janvier 1801</b>. Mais les 153 autres appartiennent aux <b>héritiers de son premier mari</b>, et la loi de Virginie interdit de les libérer : ils sont partagés entre les petits-enfants de Martha après sa mort.',
        'Washington’s will freed only the people he owned: the other 153 at Mount Vernon stayed enslaved.')],
    [_e('États-Unis · 2009-2010', 'Le mouvement du Tea Party',
        [('frise', [('15 avril 2009', 'Manifestations du jour des impôts dans plusieurs centaines de villes.', True),
                    ('19 février 2009', 'Sur CNBC, Rick Santelli appelle à un « tea party » contre l’aide aux propriétaires en difficulté.', False)])],
        'Le mouvement n’a ni chef ni parti, mais une identité visuelle : tricornes, drapeaux jaunes au serpent, et un jeu de mots, <b>TEA</b> pour « Taxed Enough Already » (assez taxés comme ça). Ses candidats pèsent sur les primaires républicaines, et le parti reprend la <b>Chambre des représentants</b> aux élections de mi-mandat de 2010. Le passé de 1773 sert ici de costume, au moins autant que d’argument.',
        'The 2009 Tea Party borrowed the colonists’ costumes and slogans to present tax protest as a patriotic duty.'),
     _e('Broadway · août 2015', 'La comédie musicale « Hamilton »',
        [('chiffres', [('2016', 'prix Pulitzer de théâtre', True), ('2015', 'ouverture à Broadway', False)])],
        'Écrite par Lin-Manuel Miranda d’après une biographie de Ron Chernow, elle raconte en hip-hop la vie d’un des fondateurs. Les rôles de Washington, Jefferson et des autres sont tenus par des acteurs <b>noirs et latinos</b> : l’Amérique d’aujourd’hui reprend ainsi possession de l’histoire de ses origines. Des historiens lui reprochent en retour d’atténuer l’esclavage dont <b>vivaient</b> beaucoup de ces hommes.',
        'The musical Hamilton retold the founding with a diverse cast, claiming the founders’ story for all Americans.')],
]
EXPL_EN = [
    [_e('Colonies · 1765-1766', 'The Stamp Act',
        [('frise', [('18 March 1766', 'London repeals the act, and passes the Declaratory Act the same day.', True),
                    ('October 1765', 'Nine colonies send delegates to New York to protest.', False),
                    ('March 1765', 'Parliament votes the tax on paper.', False)])],
        'The stamp was a fee on newspapers, contracts, diplomas, even playing cards. It hit <b>lawyers</b>, printers and merchants hardest, the people who could speak and write. Colonists organised processions, boycotted British goods and forced the tax collectors to resign. In backing down, London saved face: the Declaratory Act stated that its power over the colonies had <b>no limit</b>.',
        'The Stamp Act crisis showed that the colonists accepted British trade rules but not a tax they had not voted.'),
     _e('Boston · 16 December 1773', 'The Boston Tea Party',
        [('duo', ('What London offered', 'East India Company tea, cheaper than smuggled tea.'),
                 ('What the colonists saw', 'A monopoly, and a tax kept in place that drinking it would mean accepting.'))],
        'The Tea Act rescued the indebted East India Company by letting it sell tea directly in the colonies. <b>Sons of Liberty</b>, some disguised as Native Americans, boarded three ships and threw 342 chests into the harbour. In 1774, London answered with <b>punitive laws</b>, which the colonists called “intolerable”: Boston’s port was closed, and the other colonies rallied to its side.',
        'The Boston Tea Party turned a tax dispute into a test of whether Parliament could rule the colonies without their consent.')],
    [_e('Philadelphia · January 1776', 'Thomas Paine’s “Common Sense”',
        [('duo', ('Before the pamphlet', 'People demand their rights as Englishmen and blame the ministers.'),
                 ('After', 'They challenge the king, and hereditary monarchy itself.'))],
        'Published anonymously on 10 January 1776, the text was written to be understood by everyone, far from lawyers’ language. Paine argued that it was absurd for an island to rule a continent and for a king to hold power by birth: America could govern itself. His sales claim, <b>120,000 copies in three months</b>, is probably inflated, but the pamphlet circulated everywhere in the colonies.',
        'Paine’s Common Sense made independence thinkable by turning a quarrel with Parliament into a quarrel with monarchy itself.'),
     _e('Williamsburg · 12 June 1776', 'The Virginia Declaration of Rights',
        [('frise', [('28 June 1776', 'The committee presents Jefferson’s draft to Congress.', True),
                    ('12 June 1776', 'Virginia adopts its declaration, written by George Mason.', False)])],
        'Virginia, the largest colony, gave itself a constitution and a declaration of rights even before the official break. George Mason, a planter and lawyer, wrote that men have <b>inherent rights</b> they cannot strip from their descendants, and that power belongs to the people. Jefferson, who knew the text, <b>condensed</b> it into a few lines that were easier to remember.',
        'Virginia’s Declaration of Rights, written weeks earlier by George Mason, gave Jefferson the language of natural rights.')],
    [_e('New York State · October 1777', 'The victory at Saratoga',
        [('frise', [('6 February 1778', 'France signs a treaty of alliance with the United States.', True),
                    ('17 October 1777', 'General Burgoyne surrenders with more than 5,000 men.', False)])],
        'Burgoyne marched down from Canada to cut New England off from the other colonies. But the reinforcements expected from New York never came, and his army, bogged down in the forests, ended up <b>surrounded</b>. Versailles, which was already helping in secret with arms shipments, took the plunge: an alliance with a victorious rebellion was no longer a gamble. Franklin, in Paris, had been waiting for this moment.',
        'Saratoga proved to Europe that the rebels could win, which brought France into the war.'),
     _e('Virginia · 5 September 1781', 'The Battle of the Chesapeake',
        [('duo', ('Without the French fleet', 'Cornwallis would be resupplied, or evacuated, by sea.'),
                 ('With it', 'He is trapped between the land army and the ocean.'))],
        'Washington and Rochambeau led their troops south from New York while keeping their goal secret, as de Grasse arrived from the West Indies with his ships. Off the Virginia capes, he stood up to the British squadron, which gave up on forcing the bay. The clash cost few lives, but it took away the Royal Navy’s <b>control of the sea</b> just when it mattered.',
        'A French naval success off Virginia, more than any land battle, doomed Cornwallis at Yorktown.')],
    [_e('Philadelphia · June-July 1776', 'The passage struck from the Declaration',
        [('duo', ('What Jefferson wrote', 'The king “waged cruel war against human nature itself” by imposing the slave trade.'),
                 ('What Congress kept', 'Nothing on the subject, except the charge of stirring up “insurrections” among the colonists.'))],
        'The passage blamed the king for a trade the colonists practised themselves. Jefferson later noted that it was struck out in deference to <b>South Carolina</b> and <b>Georgia</b>, which had never tried to restrain imports, and that Northern merchants, “carriers” themselves, were not keen on it either. The contradiction was therefore <b>visible from day one</b>.',
        'The slave-trade clause cut from the Declaration shows that the contradiction was visible from the very first day.'),
     _e('Confederation Congress · 13 July 1787', 'The Northwest Ordinance',
        [('duo', ('North of the Ohio', 'Slavery is banned: the future Ohio, Indiana, Illinois, Michigan and Wisconsin.'),
                 ('South of the Ohio', 'It remains legal, for instance in the future Kentucky and Tennessee.'))],
        'This text organised the lands of the old Northwest and set how a territory becomes a state. Its Article 6 banned slavery, but another provided that <b>fugitives</b> be returned to their masters. It nonetheless drew the first border between a free North and a slaveholding South, which the map of the Civil War would roughly follow.',
        'The Northwest Ordinance of 1787 drew the first line between free and slave territory.'),
     _e('Mount Vernon · 1799-1801', 'Washington’s will',
        [('chiffres', [('317', 'people enslaved at Mount Vernon in 1799', False),
                       ('123', 'owned by Washington, to be freed', True),
                       ('153', 'from Martha’s inheritance', False)])],
        'Washington wrote his will in July 1799. He freed his valet William Lee at once and provided that the others go free on his widow’s death. Martha, anxious, signed their emancipation as early as <b>January 1801</b>. But the other 153 belonged to the <b>heirs of her first husband</b>, and Virginia law forbade freeing them: they were divided among Martha’s grandchildren after her death.',
        'Washington’s will freed only the people he owned: the other 153 at Mount Vernon stayed enslaved.')],
    [_e('United States · 2009-2010', 'The Tea Party movement',
        [('frise', [('15 April 2009', 'Tax Day protests in several hundred cities.', True),
                    ('19 February 2009', 'On CNBC, Rick Santelli calls for a “tea party” against aid to struggling homeowners.', False)])],
        'The movement had no leader and no party, but it had a look: tricorn hats, yellow snake flags, and a pun, <b>TEA</b> for “Taxed Enough Already”. Its candidates weighed on Republican primaries, and the party won back the <b>House of Representatives</b> in the 2010 midterms. The past of 1773 served here as a costume at least as much as an argument.',
        'The 2009 Tea Party borrowed the colonists’ costumes and slogans to present tax protest as a patriotic duty.'),
     _e('Broadway · August 2015', 'The musical “Hamilton”',
        [('chiffres', [('2016', 'Pulitzer Prize for Drama', True), ('2015', 'opens on Broadway', False)])],
        'Written by Lin-Manuel Miranda from a biography by Ron Chernow, it tells the life of one of the founders in hip-hop. The roles of Washington, Jefferson and the others are played by <b>Black and Latino</b> actors: today’s America takes back the story of its origins. Historians reproach it in turn for softening the slavery that many of these men <b>lived off</b>.',
        'The musical Hamilton retold the founding with a diverse cast, claiming the founders’ story for all Americans.')],
]
for _L, _X in (('fr', EXPL_FR), ('en', EXPL_EN)):
    for _ti, _ex in zip(TEXTE[_L]['idees'], _X):
        _ti['expl'] = _ex

TEXTE['fr']['personnes'] = {
    'franklin': {'nom': 'Benjamin Franklin', 'role': 'Imprimeur, savant et diplomate · 1706-1790', 'img': 'p_franklin', 'cadre': '50% 30%',
                 'visuel': [('frise', [('6 février 1778', 'À Paris, il signe l’alliance avec la France.', True),
                                       ('1776', 'Il siège au comité de rédaction de la Déclaration.', False),
                                       ('Février 1766', 'Il est interrogé par les Communes sur la loi du timbre.', False)])],
                 'recit': 'Agent de plusieurs colonies à Londres, il connaît le Parlement de l’intérieur. Devant les Communes, il défend la ligne des colons : oui aux droits sur le commerce, non à un <b>impôt intérieur</b> voté sans eux. Devenu le plus célèbre des Américains en Europe, il met la même autorité au service de la <b>diplomatie</b> à Paris.',
                 'en': 'Franklin told the Commons that colonists would pay trade duties but never an internal tax they had not voted.'},
    'jefferson': {'nom': 'Thomas Jefferson', 'role': 'Rédacteur de la Déclaration · 1743-1826', 'img': 'p_jefferson', 'cadre': '50% 30%',
                  'visuel': [('liste', 'Les trois idées de son texte',
                              ['Les hommes naissent égaux.', 'Ils ont des droits qu’on ne peut leur retirer.', 'Le pouvoir vient du consentement des gouvernés.'], 2)],
                  'recit': 'Il a 33 ans. D’après le récit d’<b>Adams</b>, c’est lui qui le convainc de tenir la plume : « vous écrivez dix fois mieux que moi ». Il fait moins œuvre d’inventeur que de <b>metteur en forme</b>. Pour sa tombe, il choisira de faire graver trois titres, dont la Déclaration, mais pas la présidence.',
                  'en': 'Jefferson did not invent the ideas of 1776: he gave them a form so clear that every later movement could borrow it.'},
    'paine': {'nom': 'Thomas Paine', 'role': 'Pamphlétaire · 1737-1809', 'img': 'p_paine', 'cadre': '50% 30%',
              'visuel': [('frise', [('19 décembre 1776', 'Il lance « La Crise américaine » : « ce sont les temps qui éprouvent l’âme des hommes ».', True),
                                    ('10 janvier 1776', 'Il publie « Le Sens commun ».', False)])],
              'recit': 'Arrivé d’Angleterre en 1774 avec une lettre de recommandation de Franklin, il écrit pour les artisans et les soldats, pas pour les juristes. Washington fait lire sa « Crise » à ses troupes avant la traversée de la Delaware. Il montre que la révolution a besoin de <b>phrases simples</b> autant que de canons.',
              'en': 'Paine wrote for ordinary Americans, not for lawyers, and made independence a popular cause.'},
    'washington': {'nom': 'George Washington', 'role': 'Général en chef de l’armée continentale · 1732-1799', 'img': 'p_washington', 'cadre': '50% 25%',
                   'visuel': [('frise', [('23 décembre 1783', 'À Annapolis, il rend sa commission au Congrès.', True),
                                         ('Octobre 1781', 'Il dirige le siège de Yorktown.', False),
                                         ('Juin 1775', 'Le Congrès le nomme à la tête de l’armée.', False)])],
                   'recit': 'Planteur de Virginie, il n’est pas un génie des batailles : son art est de garder une armée mal payée <b>unie</b> et soumise aux civils. Sa démission d’Annapolis, au lieu de garder le pouvoir, frappe l’Europe. On raconte que George III, l’apprenant, aurait dit que s’il le faisait, il serait « le plus grand homme du monde ».',
                   'en': 'By resigning his command in 1783, Washington showed that the new republic’s army answered to civilians.'},
    'hamilton': {'nom': 'Alexander Hamilton', 'role': 'Aide de camp de Washington · 1755-1804', 'img': 'p_hamilton', 'cadre': '50% 25%',
                 'visuel': [('frise', [('14 octobre 1781', 'Il mène l’assaut de la redoute n° 10 à Yorktown.', True),
                                       ('1777-1781', 'Il est l’aide de camp du général Washington.', False)])],
                 'recit': 'Arrivé des Antilles à 17 ans, il se fait remarquer par sa plume et son courage. Il rédige lettres et ordres pour Washington, mais réclame un <b>commandement</b> sur le terrain. À Yorktown, il l’obtient : l’assaut se fait de nuit, à la baïonnette, avec des fusils non chargés pour éviter tout coup de feu qui donnerait l’alerte.',
                 'en': 'Hamilton, Washington’s former aide, led the night assault on Redoubt 10 that sealed Yorktown.'},
}
TEXTE['en']['personnes'] = {
    'franklin': {'nom': 'Benjamin Franklin', 'role': 'Printer, scientist and diplomat · 1706-1790', 'img': 'p_franklin', 'cadre': '50% 30%',
                 'visuel': [('frise', [('6 February 1778', 'In Paris, he signs the alliance with France.', True),
                                       ('1776', 'He sits on the committee drafting the Declaration.', False),
                                       ('February 1766', 'The Commons question him about the Stamp Act.', False)])],
                 'recit': 'Agent for several colonies in London, he knew Parliament from the inside. Before the Commons, he defended the colonists’ line: yes to duties on trade, no to an <b>internal tax</b> voted without them. Having become the most famous American in Europe, he put the same authority at the service of <b>diplomacy</b> in Paris.',
                 'en': 'Franklin told the Commons that colonists would pay trade duties but never an internal tax they had not voted.'},
    'jefferson': {'nom': 'Thomas Jefferson', 'role': 'Author of the Declaration · 1743-1826', 'img': 'p_jefferson', 'cadre': '50% 30%',
                  'visuel': [('liste', 'The three ideas of his text',
                              ['Men are born equal.', 'They have rights that cannot be taken away.', 'Power comes from the consent of the governed.'], 2)],
                  'recit': 'He was 33. According to <b>Adams</b>’s account, it was Adams who persuaded him to hold the pen: “you can write ten times better than I can”. He was less an inventor than a <b>shaper of form</b>. For his tombstone, he chose three achievements to be engraved, including the Declaration, but not the presidency.',
                  'en': 'Jefferson did not invent the ideas of 1776: he gave them a form so clear that every later movement could borrow it.'},
    'paine': {'nom': 'Thomas Paine', 'role': 'Pamphleteer · 1737-1809', 'img': 'p_paine', 'cadre': '50% 30%',
              'visuel': [('frise', [('19 December 1776', 'He launches “The American Crisis”: “These are the times that try men’s souls”.', True),
                                    ('10 January 1776', 'He publishes “Common Sense”.', False)])],
              'recit': 'Arriving from England in 1774 with a letter of recommendation from Franklin, he wrote for artisans and soldiers, not for lawyers. Washington had his “Crisis” read to his troops before the crossing of the Delaware. He shows that a revolution needs <b>plain sentences</b> as much as cannon.',
              'en': 'Paine wrote for ordinary Americans, not for lawyers, and made independence a popular cause.'},
    'washington': {'nom': 'George Washington', 'role': 'Commander in chief of the Continental Army · 1732-1799', 'img': 'p_washington', 'cadre': '50% 25%',
                   'visuel': [('frise', [('23 December 1783', 'At Annapolis, he hands his commission back to Congress.', True),
                                         ('October 1781', 'He directs the siege of Yorktown.', False),
                                         ('June 1775', 'Congress puts him at the head of the army.', False)])],
                   'recit': 'A Virginia planter, he was no genius on the battlefield: his art was keeping an underpaid army <b>united</b> and answerable to civilians. His resignation at Annapolis, instead of holding on to power, struck Europe. It is said that George III, hearing of it, remarked that if he did so, he would be “the greatest man in the world”.',
                   'en': 'By resigning his command in 1783, Washington showed that the new republic’s army answered to civilians.'},
    'hamilton': {'nom': 'Alexander Hamilton', 'role': 'Washington’s aide-de-camp · 1755-1804', 'img': 'p_hamilton', 'cadre': '50% 25%',
                 'visuel': [('frise', [('14 October 1781', 'He leads the assault on Redoubt 10 at Yorktown.', True),
                                       ('1777-1781', 'He serves as General Washington’s aide-de-camp.', False)])],
                 'recit': 'Arriving from the West Indies at 17, he stood out for his pen and his courage. He wrote letters and orders for Washington, but pleaded for a field <b>command</b>. At Yorktown he got it: the assault came at night, with bayonets and unloaded muskets, so that no shot would raise the alarm.',
                 'en': 'Hamilton, Washington’s former aide, led the night assault on Redoubt 10 that sealed Yorktown.'},
}
