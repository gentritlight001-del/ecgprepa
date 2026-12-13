"""Fiche express Royaume-Uni n° 05 : Le système politique (décembre 2026).

Faite le 8 décembre 2026 (Premium : seule la fiche 01 de chaque pays est gratuite). Périmètre : la Constitution non écrite, la
souveraineté du Parlement, la fusion des pouvoirs (le gouvernement sort des Communes), l'opposition et les questions au Premier
ministre, la « dictature élective » et ses contrepoids. Ne prend pas la place des fiches « La monarchie » (06), « La Chambre des
lords » (07), « Les partis et les élections » (08 : mode de scrutin, Reform UK), « L'Écosse », « Le pays de Galles », « L'Irlande
du Nord » (09 à 11 : dévolution) ni « Le Brexit » (13).

Faits vérifiés le 8 décembre 2026 (recherche web, sources lues) :
- Citation : Walter Bagehot, The English Constitution, 1867 : « The efficient secret of the English Constitution may be described
  as the close union, the nearly complete fusion, of the executive and legislative powers » (texte du Project Gutenberg).
- La salle des Communes compte 427 places assises pour 650 députés (UK Parliament, Britannica).
- Questions au Premier ministre : créneau d'essai de 15 minutes le 18 juillet 1961 sous Macmillan, rendu permanent le
  24 octobre 1961.
- Lord Hailsham, « elective dictatorship », conférence Richard Dimbleby, 9 octobre 1976.
- R (Miller) v The Prime Minister / Cherry v Advocate General [2019] UKSC 41, 24 septembre 2019 : onze juges, à l'unanimité, la
  prorogation est illégale, « null and of no effect ».
- Cour suprême ouverte le 1er octobre 2009 (Constitutional Reform Act 2005), dans l'ancien Middlesex Guildhall.
- Walpole, Premier ministre de 1721 à 1742, démissionne en février 1742 après avoir perdu la confiance des Communes.
- Andy Burnham Premier ministre le 20 juillet 2026, seul candidat à la succession de Keir Starmer ; discours sur GOV.UK : « the
  seventh Prime Minister since 2016 ».
- Institute for Government, 28 juillet 2026 : 92 députés au gouvernement, 61 assistants parlementaires (PPS), un record
  (Starmer : 55), qui gonfle le « payroll vote ».
- European Partnership Bill, deuxième lecture aux Communes le 7 décembre 2026 : 397 voix contre 116.
De mémoire (non revérifié en ligne) : Magna Carta de 1215 ; Bill of Rights, décembre 1689 ; Dicey, Introduction to the Study of
the Law of the Constitution, 1885 ; Human Rights Act en vigueur le 2 octobre 2000 ; motion de censure du 28 mars 1979 (311 voix
contre 310, chute du gouvernement Callaghan) ; trois Premiers ministres en 2022 (Johnson, Truss, Sunak) ; cinq des six derniers
Premiers ministres arrivés sans élection générale (May, Johnson, Truss, Sunak, Burnham).
Photos : Palais de Westminster depuis la rive est de la Tamise, 17 novembre 2023 (Julian Herzog, CC BY 4.0) ; Grande Charte de
1215, British Library, Cotton MS Augustus II.106 (domaine public) ; A. V. Dicey, photographie d'avant 1922, Harvard Law School
Library (domaine public) ; porte du 10 Downing Street, 15 juin 2020 (UK Government, Open Government Licence 3.0) ; questions au
Premier ministre, vers 2010-2012 (UK Parliament, image tirée de YouTube, CC BY 3.0) ; ancien Middlesex Guildhall, siège de la Cour
suprême, 23 septembre 2017 (Paul the Archivist, CC BY-SA 4.0).
"""

FICHE = {
    'slug': 'le-systeme-politique',
    'surligne': 'rgba(150,120,200,.22)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/royaume-uni', 'pays': 'Royaume-Uni', 'fil': 'Le système politique',
             'titre_fr': 'Le système politique · Civilisation anglophone',
             'titre_en': 'The political system · Civilisation anglophone',
             'description': ('Fiche express sur le système politique britannique : une Constitution non écrite, la souveraineté '
                             'du Parlement, la fusion des pouvoirs, l’opposition et la « dictature élective ». En anglais, avec '
                             'une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 50%'},
    'idees': [
        {'img': 'charte', 'cadre': '50% 50%'},
        {'img': 'dicey', 'cadre': '50% 30%'},
        {'img': 'porte', 'cadre': '50% 45%'},
        {'img': 'pmqs', 'cadre': '50% 50%'},
        {'img': 'cour', 'cadre': '50% 60%'},
    ],
    'images': {
        'heros': 'images/systeme-westminster.webp',
        'charte': 'images/systeme-magna-carta.webp',
        'dicey': 'images/systeme-dicey.webp',
        'porte': 'images/systeme-downing-street.webp',
        'pmqs': 'images/systeme-pmqs.webp',
        'cour': 'images/systeme-cour-supreme.webp',
        'p_dicey': 'images/systeme-portrait-dicey.webp', 'p_johnson': 'images/systeme-portrait-johnson.webp',
        'p_hailsham': 'images/systeme-portrait-hailsham.webp', 'p_miller': 'images/systeme-portrait-miller.webp',
        'article': '../../../../actualites/en/images/uk-starmer-resignation-2026.webp',
    },
    'mots': [
        ('an uncodified constitution', 'une Constitution non écrite'),
        ('parliamentary sovereignty', 'la souveraineté du Parlement'),
        ('the fusion of powers', 'la fusion des pouvoirs'),
        ('the Cabinet', 'le Conseil des ministres'),
        ('a backbencher', 'un simple député'),
        ('the Official Opposition', 'l’opposition officielle'),
        ('the shadow cabinet', 'le cabinet fantôme'),
        ('a whip', 'un responsable de la discipline de vote'),
        ('an elective dictatorship', 'une dictature élective'),
        ('a vote of no confidence', 'une motion de censure'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/uk-starmer-resignation-2026.html',
        'img': 'article',
        'alt': 'Keir Starmer, tête baissée, derrière le pupitre de Downing Street',
        'meta': 'Royaume-Uni · juin 2026',
        'titre': 'Keir Starmer démissionne : le Royaume-Uni s’apprête à connaître son 7ᵉ Premier ministre en dix ans',
    },
    'sources': [
        {'org': 'UK Parliament', 'fond': '#e3f2ec', 'coul': '#16704f',
         'liens': [('https://votes.parliament.uk/votes/commons/division/2519',
                    'UK Parliament : European Partnership Bill, second reading')]},
        {'org': 'Institute for Government', 'fond': '#efe8f8', 'coul': '#6a3fa0',
         'liens': [('https://www.instituteforgovernment.org.uk/comment/six-things-learned-andy-burnhams-government-formation',
                    'IfG : Six things we learned from Burnham’s government')]},
        {'org': 'GOV.UK', 'fond': '#e6eef9', 'coul': '#1f4e96',
         'liens': [('https://www.gov.uk/government/speeches/andy-burnhams-first-speech-as-prime-minister-20-july-2026',
                    'GOV.UK : Andy Burnham’s first speech as Prime Minister')]},
    ],
}

TEXTE = {
    'fr': {
        'hauteur_idees': 593,
        'ligne': 'Royaume-Uni · Fiche 05 · à lire en 10 minutes',
        'maj': '13 décembre 2026',
        'titre_h1': 'Le système<br>politique',
        'intro': ('Le Royaume-Uni est une <strong>monarchie parlementaire</strong> : le roi règne, mais c’est le '
                  '<strong>Parlement de Westminster</strong> qui fait la loi et le Premier ministre qui gouverne. Ce système, '
                  'copié dans le monde entier, n’a jamais été fixé dans un texte unique : il repose sur des siècles de lois, '
                  'de jugements et d’<strong>habitudes</strong>. Il est souple, mais tout dépend de la retenue de ceux qui '
                  'détiennent la majorité.'),
        'citation': ('« Le secret efficace de la Constitution anglaise est l’union étroite, la fusion presque complète, des '
                     'pouvoirs exécutif et <span style="white-space:nowrap">législatif. »</span>'),
        'citation_src': 'Walter Bagehot, The English Constitution, 1867 (traduit)',
        'heros_alt': 'Le palais de Westminster et la tour Elizabeth vus de l’autre rive de la Tamise, entre des feuilles d’automne',
        'heros_legende': 'Londres, 17 novembre 2023 : le palais de Westminster, siège des Communes et des Lords, vu de la rive est de la Tamise.',
        'heros_credit': 'Photo : Julian Herzog, CC BY 4.0',
        'idees': [
            {'annee': '1215', 'repere': 'Juin · La Grande Charte',
             'titre': 'Le Royaume-Uni n’a pas de Constitution écrite : ses règles viennent de lois, de jugements et d’usages.',
             'texte': ('Aucun texte unique ne fixe les institutions. La <strong>Constitution</strong> mêle des lois anciennes '
                       'comme la Grande Charte, des décisions de justice et des <strong>conventions</strong>, des règles non '
                       'écrites que chacun respecte. Elle peut donc changer par une <strong>loi ordinaire</strong>.'),
             'legende': 'Londres, British Library : l’un des quatre exemplaires originaux de la Grande Charte de 1215, écrit en latin.',
             'credit': 'Photo : British Library, domaine public'},
            {'annee': '1885', 'repere': 'Dicey · Le Parlement souverain',
             'titre': 'Le Parlement est souverain : il peut faire ou défaire n’importe quelle loi.',
             'texte': ('Le juriste Albert Venn Dicey résume le principe : aucune règle n’est au-dessus du '
                       '<strong>Parlement</strong>, et aucun juge ne peut annuler une loi votée. Un Parlement ne peut pas non '
                       'plus <strong>lier</strong> le suivant : ce qu’une majorité fait, une autre peut le '
                       '<strong>défaire</strong>.'),
             'legende': 'Photographie d’avant 1922 : Albert Venn Dicey, professeur de droit à Oxford, théoricien de la souveraineté du Parlement.',
             'credit': 'Photo : Harvard Law School Library, domaine public'},
            {'annee': '2022', 'repere': 'Oct. · Trois Premiers ministres en un an',
             'titre': 'Le gouvernement sort des Communes : un Premier ministre peut tomber sans élection.',
             'texte': ('Le Premier ministre est le chef du parti qui a la <strong>majorité</strong> aux Communes, et ses '
                       'ministres siègent au Parlement : c’est la <strong>fusion des pouvoirs</strong>. Si ses députés le '
                       'lâchent, il part. En 2022, le pays a connu <strong>trois</strong> Premiers ministres sans voter.'),
             'legende': 'Londres, 15 juin 2020 : la porte du 10 Downing Street, résidence et bureau du Premier ministre.',
             'credit': 'Photo : UK Government, Open Government Licence'},
            {'annee': '1961', 'repere': 'Juil. · Les premières questions au Premier ministre',
             'titre': 'L’opposition fait partie du système : elle contrôle le gouvernement chaque semaine.',
             'texte': ('Le deuxième parti forme l’<strong>opposition officielle</strong>, avec un cabinet fantôme prêt à '
                       'gouverner. Chaque mercredi, les <strong>questions au Premier ministre</strong> l’obligent à se '
                       'défendre en face des députés. Le débat se fait <strong>en public</strong>, et il est filmé.'),
             'legende': 'Londres, vers 2011 : une séance de questions au Premier ministre devant une Chambre des communes pleine.',
             'credit': 'Photo : UK Parliament, CC BY 3.0'},
            {'annee': '1976', 'repere': 'Oct. · « Dictature élective »',
             'titre': 'Un gouvernement majoritaire domine le Parlement : c’est la « dictature élective ».',
             'texte': ('Lord Hailsham dénonce ce danger en 1976 : avec une forte majorité et des <strong>whips</strong> qui '
                       'tiennent ses députés, un gouvernement fait voter presque tout ce qu’il veut. Les '
                       '<strong>contrepoids</strong> restent faibles : la Chambre des lords, les juges et la '
                       '<strong>presse</strong>.'),
             'legende': 'Londres, 23 septembre 2017 : l’ancien Middlesex Guildhall, siège de la Cour suprême depuis 2009.',
             'credit': 'Photo : Paul the Archivist, CC BY-SA 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'Places assises aux Communes', 'grand': '427',
             'barres': [('Députés', '650', 650, 'e'), ('Places assises', '427', 427, 'r')],
             'texte': ('La salle est trop petite <strong>exprès</strong> : les jours de grand débat, les députés se serrent '
                       'debout, face à face, <strong>gouvernement</strong> contre opposition.')},
            {'etiquette': 'Députés tenus par un poste, juillet 2026', 'grand': '153',
             'barres': [('Au gouvernement', '92', 92, 'e'), ('Assistants (PPS)', '61', 61, 'r')],
             'texte': ('Ils doivent <strong>voter</strong> avec le gouvernement ou démissionner : c’est le « payroll vote », '
                       'l’arme de la <strong>discipline</strong>.')},
            {'etiquette': 'Nouveaux Premiers ministres en dix ans', 'grand': '6',
             'barres': [('2006 à 2016', '2', 2, 'e'), ('2016 à 2026', '6', 6, 'r')],
             'texte': ('Sur les six derniers, <strong>cinq</strong> sont arrivés sans élection générale : c’est le '
                       '<strong>parti</strong> majoritaire qui change de chef.')},
            {'etiquette': 'Juges contre la suspension du Parlement, 2019', 'grand': '11',
             'barres': [('Illégale', '11', 11, 'r'), ('Légale', '0', 0, 'e')],
             'texte': ('À l’<strong>unanimité</strong>, la Cour suprême annule la suspension du Parlement décidée par Boris '
                       'Johnson en pleine crise du <strong>Brexit</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : le Parlement s’impose, puis on l’encadre',
        'sens': {'v': '▲ Le Parlement s’impose', 'r': '▼ Le Parlement encadré'},
        'dates': [
            {'date': '1er oct. 2009', 'sens': 'r', 'titre': 'La Cour suprême',
             'texte': ('La plus haute juridiction quitte la Chambre des lords : la justice est enfin <strong>séparée</strong> '
                       'du Parlement.')},
            {'date': '2 oct. 2000', 'sens': 'r', 'titre': 'Le Human Rights Act',
             'texte': ('Les juges peuvent déclarer une loi <strong>incompatible</strong> avec les droits de l’homme, sans '
                       'pouvoir l’annuler.')},
            {'date': '28 mars 1979', 'sens': 'v', 'titre': 'La motion de censure',
             'texte': ('Le gouvernement de James Callaghan tombe à <strong>une voix</strong> près : 311 contre 310.')},
            {'date': 'févr. 1742', 'sens': 'v', 'titre': 'La chute de Walpole',
             'texte': ('Le premier « Premier ministre » démissionne faute de <strong>majorité</strong> : le gouvernement '
                       'dépend des Communes.')},
            {'date': 'déc. 1689', 'sens': 'v', 'titre': 'Le Bill of Rights',
             'texte': ('Le roi ne peut plus lever d’impôts ni suspendre les lois <strong>sans le Parlement</strong>.')},
        ],
        'article_resume': ('Le 22 juin 2026, <strong>Keir Starmer</strong> démissionne sous la pression de ses propres députés : '
                           'sans élection générale, le Labour se choisit un nouveau chef, qui devient '
                           '<strong>Premier ministre</strong>.'),
        'sources': [
            {'date': '7 déc. 2026',
             'texte': ('La loi de <strong>partenariat avec l’Union européenne</strong> franchit la deuxième lecture aux '
                       'Communes par <strong>397 voix</strong> contre 116.')},
            {'date': '28 juil. 2026',
             'texte': ('Andy Burnham nomme <strong>61 assistants parlementaires</strong>, un record, ce qui renforce la '
                       '<strong>discipline</strong> de sa majorité.')},
            {'date': '20 juil. 2026',
             'texte': ('Andy Burnham entre à Downing Street, <strong>septième Premier ministre</strong> depuis 2016, sans '
                       '<strong>élection générale</strong>.')},
        ],
    },
    'en': {
        'hauteur_idees': 537,
        'ligne': 'United Kingdom · Fiche 05 · 10-minute read',
        'maj': '13 December 2026',
        'titre_h1': 'The political<br>system',
        'intro': ('The United Kingdom is a <strong>parliamentary monarchy</strong>: the King reigns, but it is the '
                  '<strong>Westminster Parliament</strong> that makes the law and the Prime Minister who governs. Copied all '
                  'over the world, this system has never been set down in a single text: it rests on centuries of laws, '
                  'rulings and <strong>habits</strong>. It is flexible, but everything depends on the restraint of whoever '
                  'holds the majority.'),
        'citation': ('“The efficient secret of the English Constitution may be described as the close union, the nearly '
                     'complete fusion, of the executive and legislative <span style="white-space:nowrap">powers.”</span>'),
        'citation_src': 'Walter Bagehot, The English Constitution, 1867',
        'heros_alt': 'The Palace of Westminster and the Elizabeth Tower seen from across the Thames, between autumn leaves',
        'heros_legende': 'London, 17 November 2023: the Palace of Westminster, home of the Commons and the Lords, seen from the east bank of the Thames.',
        'heros_credit': 'Photo: Julian Herzog, CC BY 4.0',
        'idees': [
            {'annee': '1215', 'repere': 'June · Magna Carta',
             'titre': 'The UK has no written constitution: its rules come from laws, court rulings and custom.',
             'texte': ('No single text sets out the institutions. The <strong>constitution</strong> combines old laws such as '
                       'Magna Carta, court decisions and <strong>conventions</strong>, unwritten rules that everyone respects. '
                       'It can therefore be changed by an <strong>ordinary law</strong>.'),
             'legende': 'London, British Library: one of the four surviving originals of the 1215 Magna Carta, written in Latin.',
             'credit': 'Photo: British Library, public domain'},
            {'annee': '1885', 'repere': 'Dicey · Parliament is sovereign',
             'titre': 'Parliament is sovereign: it can make or unmake any law whatever.',
             'texte': ('The jurist Albert Venn Dicey summed up the principle: no rule stands above <strong>Parliament</strong>, '
                       'and no judge can strike down an Act. Nor can one Parliament <strong>bind</strong> the next: what one '
                       'majority does, another can <strong>undo</strong>.'),
             'legende': 'Photograph taken before 1922: Albert Venn Dicey, Oxford law professor and theorist of parliamentary sovereignty.',
             'credit': 'Photo: Harvard Law School Library, public domain'},
            {'annee': '2022', 'repere': 'Oct · Three Prime Ministers in a year',
             'titre': 'The government comes out of the Commons: a Prime Minister can fall without an election.',
             'texte': ('The Prime Minister is the leader of the party with a <strong>majority</strong> in the Commons, and '
                       'ministers sit in Parliament: this is the <strong>fusion of powers</strong>. If their MPs turn on them, '
                       'they go. In 2022, Britain had <strong>three</strong> Prime Ministers without a vote.'),
             'legende': 'London, 15 June 2020: the door of 10 Downing Street, the Prime Minister’s home and office.',
             'credit': 'Photo: UK Government, Open Government Licence'},
            {'annee': '1961', 'repere': 'July · The first Prime Minister’s Questions',
             'titre': 'The opposition is part of the system: it holds the government to account every week.',
             'texte': ('The second-largest party forms the <strong>Official Opposition</strong>, with a shadow cabinet ready to '
                       'govern. Every Wednesday, <strong>Prime Minister’s Questions</strong> force the PM to defend their '
                       'record face to face with MPs. The debate happens <strong>in public</strong>, on camera.'),
             'legende': 'London, around 2011: a session of Prime Minister’s Questions in a packed House of Commons.',
             'credit': 'Photo: UK Parliament, CC BY 3.0'},
            {'annee': '1976', 'repere': 'Oct · “Elective dictatorship”',
             'titre': 'A majority government dominates Parliament: this is the “elective dictatorship”.',
             'texte': ('Lord Hailsham warned of this danger in 1976: with a large majority and <strong>whips</strong> keeping '
                       'its MPs in line, a government can pass almost anything it wants. The <strong>checks</strong> remain '
                       'weak: the House of Lords, the courts and the <strong>press</strong>.'),
             'legende': 'London, 23 September 2017: the former Middlesex Guildhall, home of the Supreme Court since 2009.',
             'credit': 'Photo: Paul the Archivist, CC BY-SA 4.0'},
        ],
        'chiffres': [
            {'etiquette': 'Seats in the Commons chamber', 'grand': '427',
             'barres': [('MPs', '650', 650, 'e'), ('Seats', '427', 427, 'r')],
             'texte': ('The chamber is too small <strong>on purpose</strong>: on big days, MPs crowd in standing, face to face, '
                       '<strong>government</strong> against opposition.')},
            {'etiquette': 'MPs bound by a job, July 2026', 'grand': '153',
             'barres': [('In government', '92', 92, 'e'), ('Aides (PPSs)', '61', 61, 'r')],
             'texte': ('They must <strong>vote</strong> with the government or resign: this is the “payroll vote”, the weapon of '
                       '<strong>party discipline</strong>.')},
            {'etiquette': 'New Prime Ministers in ten years', 'grand': '6',
             'barres': [('2006 to 2016', '2', 2, 'e'), ('2016 to 2026', '6', 6, 'r')],
             'texte': ('Of the last six, <strong>five</strong> took office without a general election: the majority '
                       '<strong>party</strong> simply changed its leader.')},
            {'etiquette': 'Judges against suspending Parliament, 2019', 'grand': '11',
             'barres': [('Unlawful', '11', 11, 'r'), ('Lawful', '0', 0, 'e')],
             'texte': ('<strong>Unanimously</strong>, the Supreme Court quashed Boris Johnson’s suspension of Parliament at the '
                       'height of the <strong>Brexit</strong> crisis.')},
        ],
        'dates_s': 'the most recent first: Parliament takes charge, then it is checked',
        'sens': {'v': '▲ Parliament takes charge', 'r': '▼ Parliament checked'},
        'dates': [
            {'date': '1 Oct 2009', 'sens': 'r', 'titre': 'The Supreme Court',
             'texte': ('The highest court leaves the House of Lords: the judiciary is at last <strong>separate</strong> from '
                       'Parliament.')},
            {'date': '2 Oct 2000', 'sens': 'r', 'titre': 'The Human Rights Act',
             'texte': ('Judges can declare an Act <strong>incompatible</strong> with human rights, but cannot strike it '
                       'down.')},
            {'date': '28 Mar 1979', 'sens': 'v', 'titre': 'The vote of no confidence',
             'texte': ('James Callaghan’s government falls by <strong>a single vote</strong>: 311 to 310.')},
            {'date': 'Feb 1742', 'sens': 'v', 'titre': 'The fall of Walpole',
             'texte': ('The first “Prime Minister” resigns after losing his <strong>majority</strong>: government depends on the '
                       'Commons.')},
            {'date': 'Dec 1689', 'sens': 'v', 'titre': 'The Bill of Rights',
             'texte': ('The Crown can no longer raise taxes or suspend laws <strong>without Parliament</strong>.')},
        ],
        'article_resume': ('On 22 June 2026, <strong>Keir Starmer</strong> resigned under pressure from his own MPs: with no '
                           'general election, Labour chose a new leader, who became <strong>Prime Minister</strong>.'),
        'sources': [
            {'date': '7 Dec 2026',
             'texte': ('The <strong>European Partnership Bill</strong> passes its second reading in the Commons by '
                       '<strong>397 votes</strong> to 116.')},
            {'date': '28 July 2026',
             'texte': ('Andy Burnham appoints <strong>61 PPSs</strong>, a record, which tightens <strong>discipline</strong> '
                       'in his majority.')},
            {'date': '20 July 2026',
             'texte': ('Andy Burnham enters Downing Street, the <strong>seventh Prime Minister</strong> since 2016, without a '
                       '<strong>general election</strong>.')},
        ],
    },
}
