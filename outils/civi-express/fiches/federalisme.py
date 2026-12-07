"""Fiche express États-Unis n° 08 : Le fédéralisme (décembre 2026).

Faite le 6 décembre 2026, en même temps que les fiches 07 (La Constitution) et 09 (Les pouvoirs du président) : cette fiche
traite le partage des pouvoirs entre Washington et les 50 États, sans la procédure constitutionnelle (fiche 07) ni les
pouvoirs du président (fiche 09). La guerre de Sécession, le New Deal et les droits civiques (fiches 02 à 04) ne sont pas
racontés à nouveau.

Faits vérifiés le 6 décembre 2026 (recherche web ; les sites eux-mêmes ne répondent pas depuis la session) :
- Citation : Madison, Le Fédéraliste n° 45, 26 janvier 1788 (Independent Journal, d'après l'édition de l'université de
  Chicago, Teaching American History et le Wisconsin Center) : « The powers delegated by the proposed Constitution to the
  federal government are few and defined. Those which are to remain in the State governments are numerous and indefinite. »
  (le texte de 1788 met une virgule après « federal government »).
- Agents publics : environ 20,7 millions pour les États et collectivités locales en juin 2026 (Governing, d'après les
  données du BLS suivies par la NASRA) ; environ 2,68 millions de civils fédéraux en mai 2026 (série BLS, Economy.com),
  en baisse de 348 000 depuis octobre 2024 (BLS, avril 2026).
- Pew, 28 mai 2026 : l'argent fédéral fait 34,2 % des recettes des États en 2024 ; Louisiane 50,7 %, Dakota du Nord 23,9 %.
- Salaire minimum 2026 : 17,13 $ dans l'État de Washington au 1er janvier 2026, le plus haut des États ; 20 États restent
  au minimum fédéral de 7,25 $ (Ballotpedia, Axios, CBS).
- Exécutions 2025 : 47 aux États-Unis, dont 19 en Floride (40 %), record pour cet État (DPIC, rapport de fin d'année,
  15 décembre 2025 ; NPR annonçait 48 si deux exécutions prévues avaient lieu : le DPIC retient 47).
- Garde nationale : mémorandum de Trump le 7 juin 2025 qui place 2 000 gardes de Californie sous commandement fédéral sans
  demande du gouverneur Newsom ; procès de la Californie le 9 juin (gouvernement de Californie, presse).
- Cour suprême, Trump v. Illinois, 23 décembre 2025 : refus d'autoriser le déploiement de la Garde en Illinois (6 contre 3,
  NPR, CBS, SCOTUSblog).
- Stateline, 1er avril 2026 : 100e procès des procureurs généraux démocrates contre l'administration Trump ; 55 gagnés sur
  67 jugés, selon leur association (DAGA).
- NCSL, 6 novembre 2026 : aux élections du 3 novembre 2026, les démocrates prennent une douzaine de chambres d'États aux
  républicains, le plus grand basculement depuis 2010 (NPR, 15 novembre 2026, cite la Chambre du Texas).
- Article du site : Meta condamné à 25 milliards de dollars par un juge du Nouveau-Mexique, 21 octobre 2026.
- Photos : Capitole du Texas (Austin, 2 juillet 2025, Farragutful, CC BY-SA 4.0) ; voiture de la police de l'État d'Idaho
  près de la Cour suprême de l'Idaho (Boise, 30 juin 2025, Tony Webster, CC BY 4.0) ; dispensaire de cannabis médical
  (Denver, 3 mars 2012, Jeffrey Beall, CC BY-SA 2.0) ; les Reagan et Michael Jackson au lancement d'une campagne contre
  l'alcool au volant (Maison-Blanche, 14 mai 1984, bibliothèque Reagan, NARA 198548, domaine public) ; manifestation devant
  la Cour suprême le jour de l'arrêt Dobbs (24 juin 2022, John Brighenti, CC BY 2.0) ; Garde nationale de Californie face à
  des manifestants (Los Angeles, 9 juin 2025, US Northern Command, domaine public).
De mémoire (histoire classique, non revérifiée en ligne) : 10e amendement (1791) et 14e amendement (double citoyenneté) ;
formule de Brandeis sur les « laboratoires » (New State Ice Co. v. Liebmann, 1932) ; Colorado et État de Washington
légalisent le cannabis récréatif le 6 novembre 2012 ; cannabis récréatif légal dans près de la moitié des États ; mariage
homosexuel au Massachusetts en 2004 ; Texas et Floride sans impôt sur le revenu ; 23 États ont aboli la peine de mort ;
loi sur l'âge minimum de l'alcool signée le 17 juillet 1984 (10 % des fonds routiers retenus) ; minimum fédéral inchangé
depuis juillet 2009 ; arrêt Dobbs le 24 juin 2022 et une douzaine d'États qui interdisent presque totalement l'avortement ;
procès du Texas contre l'administration Biden ; Murphy v. NCAA (14 mai 2018) ; NFIB v. Sebelius (28 juin 2012) et une
dizaine d'États sans extension de Medicaid ; United States v. Lopez (26 avril 1995) ; Wickard v. Filburn (9 novembre 1942) ;
16e amendement ratifié le 3 février 1913.
"""

FICHE = {
    'slug': 'le-federalisme',
    'surligne': 'rgba(120,80,170,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Le fédéralisme',
             'titre_fr': 'Le fédéralisme · Civilisation anglophone',
             'titre_en': 'Federalism · Civilisation anglophone',
             'description': ('Fiche express sur le fédéralisme américain : les pouvoirs réservés aux États, des lois qui changent '
                             'd’un État à l’autre, l’argent de Washington, le retour des États depuis l’arrêt Dobbs et les '
                             'affrontements avec Trump. En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '44% 50%'},
    'idees': [
        {'img': 'police', 'cadre': '40% 50%'},
        {'img': 'cannabis', 'cadre': '30% 50%'},
        {'img': 'jackson', 'cadre': '50% 30%'},
        {'img': 'dobbs', 'cadre': '50% 50%'},
        {'img': 'garde', 'cadre': '50% 40%'},
    ],
    'images': {
        'heros': 'images/fede-capitole-texas.webp',
        'police': 'images/fede-police-idaho.webp',
        'cannabis': 'images/fede-cannabis-denver.webp',
        'jackson': 'images/fede-reagan-jackson.webp',
        'dobbs': 'images/fede-dobbs-cour-supreme.webp',
        'garde': 'images/fede-garde-los-angeles.webp',
        'article': '../../../../actualites/en/images/us-meta-amende-25-milliards-nouveau-mexique-2026.webp',
    },
    'mots': [
        ('federalism', 'le fédéralisme'),
        ('states’ rights', 'les droits des États'),
        ('reserved powers', 'les pouvoirs réservés aux États'),
        ('a state legislature', 'le parlement d’un État'),
        ('federal funding', 'les financements fédéraux'),
        ('a patchwork of laws', 'une mosaïque de lois'),
        ('a sanctuary city', 'une ville sanctuaire'),
        ('to federalize the National Guard', 'placer la Garde sous contrôle fédéral'),
        ('to sue the administration', 'attaquer le gouvernement en justice'),
        ('red states and blue states', 'États républicains et démocrates'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/us-meta-amende-25-milliards-nouveau-mexique-2026.html',
        'img': 'article',
        'alt': 'Mark Zuckerberg, en costume et cravate rouge, le regard fixe, entouré de personnes floues au premier plan',
        'meta': 'États-Unis · octobre 2026',
        'titre': 'Nouveau-Mexique : Meta condamné à payer 25 milliards de dollars pour avoir trompé ses utilisateurs',
    },
    'sources': [
        {'org': 'NCSL', 'fond': '#efe8f7', 'coul': '#5b3a8f',
         'liens': [('https://www.ncsl.org/press-room/details/democratic-wave-upends-republican-dominance-of-state-legislatures',
                    'NCSL : Democratic wave upends Republican dominance of state legislatures')]},
        {'org': 'Stateline', 'fond': '#e0f2ef', 'coul': '#16705f',
         'liens': [('https://stateline.org/?p=17053', 'Stateline : Democratic AGs file 100th lawsuit against Trump')]},
        {'org': 'NPR', 'fond': '#e6edf9', 'coul': '#1f4e96',
         'liens': [('https://npr.org/2025/12/23/nx-s1-5641959/supreme-court-chicago-national-guard',
                    'NPR : Supreme Court rules against Trump in National Guard case'),
                   ('https://youtu.be/tJ8CjLbmrdc', '▶ CBS News : Supreme Court blocks National Guard deployment in Illinois')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 08 · à lire en 5 minutes',
        'maj': '6 décembre 2026',
        'titre_h1': 'Le<br>fédéralisme',
        'intro': ('Les États-Unis sont une <strong>fédération</strong> : le pouvoir y est partagé entre le gouvernement de '
                  'Washington et <strong>50 États</strong> qui ont chacun leur constitution, leur gouverneur, leur parlement et '
                  'leurs tribunaux. Ce partage n’a jamais été fixé une fois pour toutes : depuis 1787, la frontière entre les '
                  'deux niveaux <strong>se déplace</strong> au gré des crises, des majorités et des arrêts de la Cour suprême.'),
        'citation': ('« Les pouvoirs délégués au gouvernement fédéral par la Constitution proposée sont peu nombreux et définis. '
                     'Ceux qui doivent rester aux gouvernements des États sont nombreux et '
                     '<span style="white-space:nowrap">indéfinis. »</span>'),
        'citation_src': ('James Madison, Le Fédéraliste n° 45, New York, 26 janvier 1788 (« The powers delegated by the proposed '
                         'Constitution to the federal government are few and defined… », traduit)'),
        'heros_alt': ('Le Capitole du Texas, à coupole, derrière une pelouse et des arbres ; le drapeau américain et le drapeau '
                      'du Texas flottent côte à côte devant le dôme'),
        'heros_legende': ('Austin, juillet 2025 : le Capitole du Texas, siège du parlement de l’État, où le drapeau texan flotte '
                          'à côté du drapeau américain.'),
        'heros_credit': 'Photo : Farragutful, CC BY-SA 4.0',
        'idees': [
            {'annee': '1791', 'repere': 'Le 10e amendement',
             'titre': 'Les États ne sont pas des provinces : ils gardent tout ce que la Constitution ne donne pas à Washington.',
             'texte': ('Le <strong>10e amendement</strong> réserve aux États les pouvoirs qui ne sont pas confiés à l’Union. '
                       'Police, école, droit pénal, mariage, organisation des élections : la <strong>vie quotidienne</strong> '
                       'relève d’abord de l’État. Un Américain a donc <strong>deux citoyennetés</strong>, celle du pays et '
                       'celle de son État.'),
             'legende': ('Boise (Idaho), 30 juin 2025 : une voiture de la police de l’État d’Idaho, garée près de la Cour '
                         'suprême de l’État.'),
             'credit': 'Photo : Tony Webster, CC BY 4.0'},
            {'annee': '2012', 'repere': '6 nov. · Le Colorado légalise le cannabis',
             'titre': 'D’un État à l’autre, la loi change : chaque État est un « laboratoire de la démocratie ».',
             'texte': ('Le cannabis est légal dans près de la <strong>moitié des États</strong>, alors que la loi fédérale '
                       'l’interdit toujours. Peine de mort, impôts, salaire minimum : tout change en passant une frontière. '
                       'Une réforme testée dans un État peut ensuite <strong>gagner le pays</strong>, comme le mariage '
                       'homosexuel, né au <strong>Massachusetts</strong> en 2004.'),
             'legende': ('Denver (Colorado), mars 2012 : un dispensaire de cannabis médical, quelques mois avant que l’État '
                         'légalise aussi l’usage récréatif.'),
             'credit': 'Photo : Jeffrey Beall, CC BY-SA 2.0'},
            {'annee': '1984', 'repere': '17 juil. · L’alcool interdit avant 21 ans',
             'titre': 'Washington gouverne les États par le portefeuille : il paie, donc il fixe les conditions.',
             'texte': ('Le Congrès ne peut pas imposer un <strong>âge légal pour boire</strong> : c’est une affaire d’État. '
                       'En 1984, il retient une partie des <strong>fonds routiers</strong> des États qui laissent boire avant '
                       '21 ans, et tous finissent par céder. Routes, écoles, santé : l’<strong>argent fédéral</strong> arrive '
                       'toujours avec des règles.'),
             'legende': ('Maison-Blanche, 14 mai 1984 : Ronald et Nancy Reagan avec Michael Jackson, au lancement d’une '
                         'campagne fédérale contre l’alcool au volant.'),
             'credit': 'Photo : Maison-Blanche, bibliothèque Reagan, domaine public'},
            {'annee': '2022', 'repere': '24 juin · L’arrêt Dobbs',
             'titre': 'Depuis l’arrêt Dobbs, la Cour suprême rend aux États des questions que Washington tranchait.',
             'texte': ('En annulant Roe contre Wade, la Cour laisse chaque État <strong>décider de l’avortement</strong>. Une '
                       'douzaine l’interdisent presque totalement, d’autres l’inscrivent dans leur constitution par '
                       '<strong>référendum</strong>. Les droits d’une Américaine dépendent désormais de <strong>l’État où '
                       'elle vit</strong>.'),
             'legende': ('Washington, 24 juin 2022 : la foule devant la Cour suprême, le jour où elle annule le droit fédéral '
                         'à l’avortement.'),
             'credit': 'Photo : John Brighenti, CC BY 2.0'},
            {'annee': '2025', 'repere': '7 juin · La Garde nationale à Los Angeles',
             'titre': 'Le fédéralisme est devenu une arme partisane : chaque camp défend les États quand il perd Washington.',
             'texte': ('Sous Biden, le <strong>Texas</strong> multipliait les procès contre Washington ; sous Trump, ce sont la '
                       'Californie et l’Illinois. Les <strong>villes sanctuaires</strong> refusent d’aider la police de '
                       'l’immigration, et le président envoie la <strong>Garde nationale</strong> contre l’avis des '
                       'gouverneurs.'),
             'legende': ('Los Angeles, 9 juin 2025 : des soldats de la Garde nationale de Californie, placés sous commandement '
                         'fédéral, face à des manifestants.'),
             'credit': 'Photo : US Northern Command, domaine public'},
        ],
        'chiffres': [
            {'etiquette': 'Agents publics, 2026', 'grand': '20,7 millions', 'taille': 44,
             'barres': [('États et collectivités', '20,7 M', 20.7, 'r'), ('État fédéral, civils', '2,7 M', 2.7, 'e')],
             'texte': ('Enseignants, policiers, juges : plus de <strong>sept agents publics sur huit</strong> travaillent pour un '
                       'État, un comté ou une ville, pas pour <strong>Washington</strong>. Le Congrès vote les lois, mais ce sont '
                       'surtout les États qui les <strong>appliquent</strong>.')},
            {'etiquette': 'Argent fédéral dans les recettes des États', 'grand': '34,2 %',
             'barres': [('Louisiane', '50,7 %', 50.7, 'r'), ('Moyenne, 2024', '34,2 %', 34.2, 'e'),
                        ('Dakota du Nord', '23,9 %', 23.9, 'c')],
             'texte': ('Medicaid, routes, écoles : <strong>un dollar sur trois</strong> que reçoivent les États vient de '
                       'Washington, et les plus pauvres en <strong>dépendent</strong> le plus.')},
            {'etiquette': 'Salaire minimum horaire, 2026', 'grand': '17,13 $',
             'barres': [('État de Washington', '17,13 $', 17.13, 'r'), ('Minimum fédéral', '7,25 $', 7.25, 'e')],
             'texte': ('Le minimum fédéral n’a pas bougé <strong>depuis 2009</strong> : <strong>20 États</strong> s’y tiennent, '
                       'les autres fixent le leur, plus haut.')},
            {'etiquette': 'Exécutions en 2025', 'grand': '47',
             'barres': [('Floride', '19', 19, 'r'), ('Autres États', '28', 28, 'e')],
             'texte': ('<strong>23 États</strong> ont aboli la peine de mort ; la Floride, à elle seule, a fait <strong>40 %</strong> '
                       'des exécutions de l’année.')},
        ],
        'dates_s': 'la plus récente en premier : quand Washington gagne du terrain, quand les États en reprennent',
        'sens': {'v': '▲ Washington s’impose', 'r': '▼ Les États reprennent la main'},
        'dates': [
            {'date': '14 mai 2018', 'sens': 'r', 'titre': 'Les paris sportifs rendus aux États',
             'texte': ('La Cour suprême annule une loi qui interdisait aux États d’autoriser les paris : Washington ne peut pas '
                       '<strong>donner d’ordres</strong> aux parlements des États. Plus de <strong>trente</strong> les '
                       'légalisent ensuite.')},
            {'date': '28 juin 2012', 'sens': 'r', 'titre': 'Medicaid devient facultatif',
             'texte': ('La Cour valide la réforme de santé d’Obama, mais interdit de <strong>couper tous les fonds</strong> '
                       'Medicaid d’un État qui refuse de l’élargir. Une <strong>dizaine d’États</strong> ne l’ont toujours pas '
                       'fait.')},
            {'date': '26 avr. 1995', 'sens': 'r', 'titre': 'L’arrêt Lopez',
             'texte': ('Porter une arme près d’une école n’est pas du <strong>commerce entre États</strong> : la Cour annule une '
                       'loi fédérale. C’est la première limite posée au Congrès <strong>depuis 1937</strong>.')},
            {'date': '9 nov. 1942', 'sens': 'v', 'titre': 'Le blé de Roscoe Filburn',
             'texte': ('Un fermier de l’Ohio cultive du blé pour nourrir ses bêtes : la Cour juge que cela pèse sur le '
                       '<strong>marché national</strong>. Le Congrès peut désormais <strong>presque tout</strong> réguler.')},
            {'date': '3 févr. 1913', 'sens': 'v', 'titre': 'L’impôt fédéral sur le revenu',
             'texte': ('Le <strong>16e amendement</strong> permet à Washington de lever un impôt sur le revenu. Il lui donne les '
                       'moyens de financer, puis de <strong>conditionner</strong>, les politiques des États.')},
        ],
        'article_resume': ('Le 21 octobre 2026, un juge du <strong>Nouveau-Mexique</strong> condamne Meta à payer 25 milliards '
                           'de dollars en vertu d’une <strong>loi de l’État</strong> : cinq fois l’amende fédérale de 2019 '
                           'pour des atteintes à la vie privée.'),
        'sources': [
            {'date': '6 nov. 2026',
             'texte': ('Aux élections du 3 novembre, les démocrates prennent une <strong>douzaine de chambres</strong> d’États '
                       'aux républicains : le plus grand basculement <strong>depuis 2010</strong>.')},
            {'date': '1er avr. 2026',
             'texte': ('Les procureurs généraux démocrates déposent leur <strong>100e procès</strong> contre l’administration '
                       'Trump ; ils disent en avoir gagné <strong>55 sur 67</strong> jugés.')},
            {'date': '23 déc. 2025',
             'texte': ('La Cour suprême refuse que Trump déploie la <strong>Garde nationale</strong> en Illinois sans '
                       'l’accord du <strong>gouverneur</strong>, par six voix contre trois.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 08 · 5-minute read',
        'maj': '6 December 2026',
        'titre_h1': 'American<br>federalism',
        'intro': ('The United States is a <strong>federation</strong>: power is shared between the government in Washington and '
                  '<strong>50 states</strong>, each with its own constitution, governor, legislature and courts. This balance has '
                  'never been settled once and for all: since 1787, the line between the two levels has <strong>kept '
                  'shifting</strong> with crises, majorities and Supreme Court rulings.'),
        'citation': ('“The powers delegated by the proposed Constitution to the federal government are few and defined. Those '
                     'which are to remain in the State governments are numerous and '
                     '<span style="white-space:nowrap">indefinite.”</span>'),
        'citation_src': 'James Madison, The Federalist No. 45, New York, 26 January 1788',
        'heros_alt': ('The domed Texas Capitol behind a lawn and trees; the American flag and the Texas flag fly side by side in '
                      'front of the dome'),
        'heros_legende': ('Austin, July 2025: the Texas Capitol, home of the state legislature, where the Texas flag flies next '
                          'to the American flag.'),
        'heros_credit': 'Photo: Farragutful, CC BY-SA 4.0',
        'idees': [
            {'annee': '1791', 'repere': 'The Tenth Amendment',
             'titre': 'States are not provinces: they keep everything the Constitution does not give to Washington.',
             'texte': ('The <strong>Tenth Amendment</strong> reserves to the states the powers not delegated to the Union. '
                       'Police, schools, criminal law, marriage, running elections: <strong>daily life</strong> is first a state '
                       'matter. An American therefore holds <strong>two citizenships</strong>, that of the country and that of '
                       'their state.'),
             'legende': ('Boise, Idaho, 30 June 2025: an Idaho State Police car parked near the state’s Supreme Court.'),
             'credit': 'Photo: Tony Webster, CC BY 4.0'},
            {'annee': '2012', 'repere': '6 Nov · Colorado legalizes cannabis',
             'titre': 'The law changes from one state to the next: each state is a “laboratory of democracy”.',
             'texte': ('Cannabis is legal in nearly <strong>half the states</strong>, while federal law still bans it. The death '
                       'penalty, taxes, the minimum wage: everything changes when you cross a state line. A reform tested in one '
                       'state can then <strong>spread nationwide</strong>, like same-sex marriage, born in '
                       '<strong>Massachusetts</strong> in 2004.'),
             'legende': ('Denver, Colorado, March 2012: a medical cannabis dispensary, a few months before the state also '
                         'legalized recreational use.'),
             'credit': 'Photo: Jeffrey Beall, CC BY-SA 2.0'},
            {'annee': '1984', 'repere': '17 July · No drinking before 21',
             'titre': 'Washington governs the states through the purse: it pays, so it sets the conditions.',
             'texte': ('Congress cannot impose a <strong>legal drinking age</strong>: that is a state matter. In 1984, it withheld '
                       'part of the <strong>highway funds</strong> of states that allowed drinking before 21, and all of them '
                       'gave in. Roads, schools, health: <strong>federal money</strong> always comes with rules.'),
             'legende': ('White House, 14 May 1984: Ronald and Nancy Reagan with Michael Jackson, at the launch of a federal '
                         'campaign against drunk driving.'),
             'credit': 'Photo: White House, Reagan Library, public domain'},
            {'annee': '2022', 'repere': '24 June · The Dobbs ruling',
             'titre': 'Since Dobbs, the Supreme Court has handed back to the states questions that Washington used to settle.',
             'texte': ('By overturning Roe v. Wade, the Court let each state <strong>decide on abortion</strong>. About a dozen '
                       'ban it almost entirely, while others have written it into their constitution by '
                       '<strong>referendum</strong>. An American woman’s rights now depend on <strong>the state where she '
                       'lives</strong>.'),
             'legende': ('Washington, 24 June 2022: the crowd outside the Supreme Court, on the day it struck down the federal '
                         'right to abortion.'),
             'credit': 'Photo: John Brighenti, CC BY 2.0'},
            {'annee': '2025', 'repere': '7 June · The National Guard in Los Angeles',
             'titre': 'Federalism has become a partisan weapon: each side defends the states when it loses Washington.',
             'texte': ('Under Biden, <strong>Texas</strong> kept suing Washington; under Trump, California and Illinois do. '
                       '<strong>Sanctuary cities</strong> refuse to help immigration enforcement, and the president sends the '
                       '<strong>National Guard</strong> against the governors’ wishes.'),
             'legende': ('Los Angeles, 9 June 2025: California National Guard soldiers, placed under federal command, facing '
                         'protesters.'),
             'credit': 'Photo: US Northern Command, public domain'},
        ],
        'chiffres': [
            {'etiquette': 'Public employees, 2026', 'grand': '20.7 million', 'taille': 44,
             'barres': [('States and local', '20.7m', 20.7, 'r'), ('Federal, civilian', '2.7m', 2.7, 'e')],
             'texte': ('Teachers, police officers, judges: more than <strong>seven public employees in eight</strong> work for a '
                       'state, a county or a city, not for <strong>Washington</strong>. Congress passes laws, but it is mostly the '
                       'states that <strong>carry them out</strong>.')},
            {'etiquette': 'Federal money in state revenue', 'grand': '34.2%',
             'barres': [('Louisiana', '50.7%', 50.7, 'r'), ('Average, 2024', '34.2%', 34.2, 'e'),
                        ('North Dakota', '23.9%', 23.9, 'c')],
             'texte': ('Medicaid, roads, schools: <strong>one dollar in three</strong> received by the states comes from '
                       'Washington, and the poorest states <strong>depend</strong> on it most.')},
            {'etiquette': 'Hourly minimum wage, 2026', 'grand': '$17.13',
             'barres': [('Washington State', '$17.13', 17.13, 'r'), ('Federal minimum', '$7.25', 7.25, 'e')],
             'texte': ('The federal minimum has not moved <strong>since 2009</strong>: <strong>20 states</strong> stick to it, '
                       'the others set their own, higher one.')},
            {'etiquette': 'Executions in 2025', 'grand': '47',
             'barres': [('Florida', '19', 19, 'r'), ('Other states', '28', 28, 'e')],
             'texte': ('<strong>23 states</strong> have abolished the death penalty; Florida alone carried out <strong>40%</strong> '
                       'of the year’s executions.')},
        ],
        'dates_s': 'the most recent first: when Washington gains ground, when the states take it back',
        'sens': {'v': '▲ Washington asserts itself', 'r': '▼ The states take back control'},
        'dates': [
            {'date': '14 May 2018', 'sens': 'r', 'titre': 'Sports betting handed back to the states',
             'texte': ('The Supreme Court strikes down a law that barred states from allowing betting: Washington cannot '
                       '<strong>give orders</strong> to state legislatures. More than <strong>thirty</strong> states then '
                       'legalize it.')},
            {'date': '28 June 2012', 'sens': 'r', 'titre': 'Medicaid becomes optional',
             'texte': ('The Court upholds Obama’s health reform, but forbids <strong>cutting all Medicaid funds</strong> from a '
                       'state that refuses to expand it. About <strong>ten states</strong> still have not.')},
            {'date': '26 Apr 1995', 'sens': 'r', 'titre': 'The Lopez ruling',
             'texte': ('Carrying a gun near a school is not <strong>interstate commerce</strong>: the Court strikes down a federal '
                       'law. It is the first limit placed on Congress <strong>since 1937</strong>.')},
            {'date': '9 Nov 1942', 'sens': 'v', 'titre': 'Roscoe Filburn’s wheat',
             'texte': ('An Ohio farmer grows wheat to feed his animals: the Court rules that this affects the <strong>national '
                       'market</strong>. Congress can now regulate <strong>almost anything</strong>.')},
            {'date': '3 Feb 1913', 'sens': 'v', 'titre': 'The federal income tax',
             'texte': ('The <strong>Sixteenth Amendment</strong> allows Washington to levy an income tax. It gives it the means to '
                       'fund, then to <strong>attach conditions</strong> to, state policies.')},
        ],
        'article_resume': ('On 21 October 2026, a <strong>New Mexico</strong> judge ordered Meta to pay $25 billion under a '
                           '<strong>state law</strong>: five times the federal fine of 2019 over privacy violations.'),
        'sources': [
            {'date': '6 Nov 2026',
             'texte': ('In the 3 November elections, Democrats took about a <strong>dozen state chambers</strong> from the '
                       'Republicans: the biggest shift <strong>since 2010</strong>.')},
            {'date': '1 Apr 2026',
             'texte': ('Democratic attorneys general file their <strong>100th lawsuit</strong> against the Trump administration; '
                       'they say they have won <strong>55 of the 67</strong> decided.')},
            {'date': '23 Dec 2025',
             'texte': ('The Supreme Court refuses to let Trump deploy the <strong>National Guard</strong> in Illinois without the '
                       '<strong>governor</strong>’s consent, by six votes to three.')},
        ],
    },
}
