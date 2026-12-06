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
"""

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
        'ligne': 'États-Unis · Fiche 01 · à lire en 5 minutes',
        'maj': '6 décembre 2026',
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
        'ligne': 'United States · Fiche 01 · 5-minute read',
        'maj': '6 December 2026',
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
