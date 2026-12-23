"""Fiche express États-Unis n° 14 : Le droit de vote et le découpage des circonscriptions (décembre 2026).

Faite le 7 décembre 2026. Ne reprend ni le Voting Rights Act de 1965, Selma ou l'arrêt Callais (fiche 03, la ségrégation),
ni les 19e et 26e amendements (fiche 07), ni le collège électoral (fiche 12), ni l'argent des campagnes (fiche 13).

Faits vérifiés le 7 décembre 2026 (recherche web) :
- Recensement (Census Bureau) : 65,3 % des citoyens majeurs ont voté en 2024 (154 millions), 52,2 % aux midterms de 2022.
- Leadership Conference, « Democracy Diverted » (septembre 2019) : 1 688 bureaux de vote fermés de 2012 à 2018 dans les
  territoires autrefois soumis au contrôle fédéral, contre 868 dans le rapport de 2016.
- Sentencing Project, « Locked Out 2024 » : 4 millions d'Américains privés de vote pour une condamnation, 1,7 % de la
  population en âge de voter ; 5,9 millions en 2016 ; 48 États retirent le vote aux condamnés.
- Proposition 50 (Californie, 4 novembre 2025) : 64,4 % de oui (secrétariat d'État, chiffres repris par la presse locale) ;
  jusqu'à cinq sièges de plus pour les démocrates ; carte valable en 2026, 2028 et 2030.
- Texas : carte redessinée en 2025 à la demande de Trump pour gagner cinq sièges ; les démocrates de la Chambre du Texas
  quittent l'État le 3 août 2025, surtout pour la région de Chicago (Texas Tribune, PBS) ; la Cour suprême laisse utiliser la
  carte en 2026.
- SAVE America Act : votée par la Chambre le 11 février 2026 (218 voix contre 213), preuve de citoyenneté pour s'inscrire et
  pièce d'identité avec photo pour voter ; pas de majorité au Sénat (NCSL, Ballotpedia ; l'article du site parle de l'échec
  de la loi).
- Votebeat, 20 novembre 2026 : les nouvelles cartes ont aidé les républicains au Texas et en Floride, se sont retournées
  contre eux en Caroline du Nord ; les démocrates gagnent la Chambre. Roll Call, 9 novembre 2026 : la bataille pourrait
  reprendre avant 2028 (New York, Virginie). AP, 12 octobre 2026 : des États républicains adoptent des règles proches des
  projets de Trump (preuve de citoyenneté, pièce d'identité, vote par correspondance).
De mémoire (non revérifié en ligne) : 15e amendement ratifié le 3 février 1870 ; caricature de la « Gerry-mander » publiée
le 26 mars 1812 dans la Boston Gazette ; Shelby County v. Holder, 25 juin 2013 ; Rucho v. Common Cause, 2019 ; amendement 4
de Floride adopté le 6 novembre 2018, puis loi de 2019 sur le paiement des amendes ; Crawford v. Marion County, 28 avril
2008 ; Help America Vote Act, 29 octobre 2002 ; loi « Motor Voter », 20 mai 1993 ; Indian Citizenship Act, 2 juin 1924 ;
citation d'Earl Warren, Reynolds v. Sims, 15 juin 1964.
Liens des sources (Votebeat, Roll Call, PBS) non testables depuis la session (sites bloqués), pris dans les résultats de
recherche. Vidéo France 24 English vérifiée par oEmbed.

16 décembre 2026 : chaque idée est réécrite « comme un cours » (champ `cours`), avec ses exemples en rouge (`exm`) et cinq personnes en bleu
(Douglass, Roberts, Ginsburg, Gerry, Trump) expliqués au survol (EXPL_FR / EXPL_EN, TEXTE[...]['personnes']). Ne reprend ni les dates
des « 5 dates » ni les nombres des « 4 chiffres ».
Vérifié le 16 décembre 2026 (recherche web) : Indiana, Sénat rejette la carte le 11 décembre 2025, 31 contre 19, dont 21 républicains
(PBS, CBS, Axios) ; Texas : le procureur général annonce l'application de la loi d'identité quelques heures après Shelby County, 25 juin
2013 (Texas Tribune, KUT, HuffPost), loi assouplie en 2017 ; Rucho : propos de David Lewis sur 10 républicains et 3 démocrates, arrêt
5 contre 4 (Ballotpedia) ; Maryland : 6e district redessiné, carte signée par O'Malley le 20 octobre 2011, Bartlett visé (NPR, Washington
Times) ; Alabama : 31 bureaux de permis fermés en 2015, comtés de la « ceinture noire », réouverture un à deux jours par mois après
l'accord avec le ministère des Transports (Brennan Center, NPR) ; Texas, retour des démocrates le 18 août 2025, amendes de 500 $ par
jour, mandats d'arrêt civils (Texas Tribune, CBS) ; Floride : amendement 4 du 6 novembre 2018, loi SB 7066 signée le 28 juin 2019,
799 000 signatures (Ballotpedia, Sénat de Floride) ; Dakota du Nord seul État sans inscription (secrétaire d'État) ; Oregon, mesure 60
du 3 novembre 1998 ; Gerry, caricature du 26 mars 1812 ; Roberts « things have changed dramatically », parapluie de Ginsburg.
De mémoire (non revérifié) : Douglass « What the Black Man Wants » (date incertaine, janvier ou avril 1865) ; Dakota du Nord sans
inscription depuis 1951 (Wikipédia) ; essais locaux de vote par la poste en Oregon dans les années 1980 ; cartes de la Caroline du Nord
rejetées pour critères raciaux avant février 2016 ; carte d'étudiant refusée au Texas ; Bartlett battu en 2012 ; 88 républicains sur 150 à
la Chambre du Texas et quorum des deux tiers ; Indiana : neuf sièges dont sept républicains ; jugement du juge fédéral puis arrêt de la
cour d'appel (2020, 2021) sur les amendes en Floride ; Maine et Vermont (vote depuis la prison) ; Sanders en 2019 ; refus de Gerry de
signer la Constitution (1787) ; Ginsburg et le projet de l'ACLU (1972) ; Congrès et la loi de 2006.
Portraits : Ginsburg par Steve Petteway (Cour suprême, 2016, domaine public) ; Gerry, peinture de John Vanderlyn (domaine public) ;
Douglass, Roberts et Trump réutilisent `esclavage-`, `cour-` et `pres-portrait-*.webp`.
"""

REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py vote "
             "(ne pas régénérer l'ancienne version).")

FICHE = {
    'slug': 'le-droit-de-vote-et-le-decoupage-des-circonscriptions',
    'surligne': 'rgba(0,150,200,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Le droit de vote',
             'titre_fr': 'Le droit de vote et le découpage des circonscriptions · Civilisation anglophone',
             'titre_en': 'Voting rights and redistricting · Civilisation anglophone',
             'description': ('Fiche express sur le droit de vote aux États-Unis : des règles fixées par chaque État, l’arrêt '
                             'Shelby County, le gerrymandering, la guerre des cartes de 2025 et le vote des anciens condamnés. '
                             'En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '42% 50%'},
    'idees': [
        {'img': 'amend15', 'cadre': '50% 40%'},
        {'img': 'shelby', 'cadre': '50% 50%'},
        {'img': 'gerry', 'cadre': '50% 45%'},
        {'img': 'texas', 'cadre': '50% 50%'},
        {'img': 'condamnes', 'cadre': '50% 62%'},
    ],
    'images': {
        'heros': 'images/vote-panneau-madison.webp',
        'amend15': 'images/vote-15e-amendement-1870.webp',
        'shelby': 'images/vote-photo-id-2013.webp',
        'gerry': 'images/vote-gerry-mander-1812.webp',
        'texas': 'images/vote-newsom-texas-2025.webp',
        'condamnes': 'images/vote-pancarte-2010.webp',
        'article': '../../../../actualites/en/images/us-no-kings-vote-early-2026.webp',
    },
    'mots': [
        ('the right to vote', 'le droit de vote'),
        ('to register to vote', 's’inscrire sur les listes électorales'),
        ('a voter ID law', 'une loi qui exige une pièce d’identité'),
        ('voter suppression', 'l’entrave au vote'),
        ('a polling place', 'un bureau de vote'),
        ('a mail-in ballot', 'un bulletin de vote par correspondance'),
        ('redistricting', 'le redécoupage électoral'),
        ('a congressional district', 'une circonscription législative'),
        ('to gerrymander', 'découper les circonscriptions à son profit'),
        ('to restore voting rights', 'rendre le droit de vote'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/us-no-kings-vote-early-2026.html',
        'img': 'article',
        'alt': 'Une pancarte rose « NO KINGS » brandie dans une rue, au milieu de manifestants',
        'meta': 'États-Unis · octobre 2026',
        'titre': 'États-Unis : le mouvement « No Kings » appelle à voter tôt avant les élections de mi-mandat',
    },
    'sources': [
        {'org': 'Votebeat', 'fond': '#e0f2ef', 'coul': '#16705f',
         'liens': [('https://www.votebeat.org/national/2026/11/20/redistricting-gerrymandering-dummymander-2026-house-election/',
                    'Votebeat : Did redistricting help or hurt Republicans?')]},
        {'org': 'Roll Call', 'fond': '#e6edf9', 'coul': '#1f4e96',
         'liens': [('https://rollcall.com/2026/11/09/redistricting-house-congress-maps-2028-elections/',
                    'Roll Call : Redistricting battle could spill into 2028'),
                   ('https://youtu.be/oZPTeGJBzc0', '▶ France 24 : What impact did redistricting have?')]},
        {'org': 'AP', 'fond': '#fbe9ea', 'coul': '#a3242f',
         'liens': [('https://www.pbs.org/newshour/politics/many-gop-states-have-imposed-voting-rules-mirroring-trumps-midterm-proposals',
                    'AP : GOP states impose voting rules mirroring Trump’s plans')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 14 · à lire en 5 minutes',
        'maj': '7 décembre 2026',
        'titre_h1': 'Le droit<br>de vote',
        'intro': ('Aux États-Unis, voter n’obéit pas aux mêmes règles partout. Chaque État fixe les siennes : '
                  '<strong>inscription</strong> sur les listes, pièce d’identité, vote anticipé ou par correspondance. Et tous '
                  'les dix ans, ce sont souvent les élus eux-mêmes qui redessinent les <strong>circonscriptions</strong>. Qui peut '
                  'voter, et dans quelle carte : deux questions au cœur des <strong>batailles politiques</strong> américaines.'),
        'citation': ('« Les législateurs représentent des personnes, pas des arbres ni des '
                     '<span style="white-space:nowrap">hectares. »</span>'),
        'citation_src': ('Earl Warren, président de la Cour suprême, arrêt <em>Reynolds v. Sims</em>, 15 juin 1964 '
                         '(« Legislators represent people, not trees or acres », traduit)'),
        'heros_alt': 'Un panneau bleu « VOTE » avec une flèche, planté dans l’herbe devant un mur de briques',
        'heros_legende': 'Madison (Wisconsin), 31 octobre 2022 : un panneau « Vote » indique le bureau de vote anticipé, une semaine avant les midterms.',
        'heros_credit': 'Photo : Chali Pittman / WORT News, CC BY 2.0',
        'idees': [
            {'annee': '1870', 'repere': '3 févr. · Le 15e amendement',
             'titre': 'La Constitution interdit d’exclure du vote, mais ce sont les États qui organisent le scrutin.',
             'texte': ('Le <strong>15e amendement</strong> interdit de refuser le vote en raison de la race ; d’autres '
                       'amendements protègent ensuite les femmes et les jeunes. Mais aucun article ne garantit un droit de vote '
                       'en général : chaque <strong>État</strong>, souvent chaque comté, fixe l’inscription, les pièces exigées et '
                       'les horaires, d’où un <strong>patchwork</strong> de règles.'),
             'legende': 'New York, 1870 : estampe de Thomas Kelly qui célèbre le 15e amendement autour d’un défilé de Noirs américains à Baltimore.', 'credit': 'Estampe : Thomas Kelly, domaine public'},
            {'annee': '2013', 'repere': '25 juin · Shelby County contre Holder',
             'titre': 'Depuis 2013, les États au passé discriminatoire peuvent changer leurs règles de vote sans contrôle fédéral.',
             'texte': ('Le Voting Rights Act obligeait ces États, surtout au Sud, à faire valider toute réforme électorale par '
                       'Washington. La Cour suprême juge cette liste <strong>dépassée</strong> et la rend inapplicable. Plusieurs '
                       'États imposent aussitôt une <strong>pièce d’identité</strong> avec photo, ferment des bureaux de vote ou '
                       'nettoient les <strong>listes électorales</strong>.'),
             'legende': 'Nashua (New Hampshire), 5 novembre 2013 : à l’entrée d’un bureau de vote, une affiche prévient qu’une pièce d’identité avec photo sera demandée.', 'credit': 'Photo : MarkBuckawicki, domaine public (CC0)'},
            {'annee': '1812', 'repere': '26 mars · La « salamandre » de Gerry',
             'titre': 'Le parti au pouvoir dessine souvent les circonscriptions, et choisit ainsi ses électeurs.',
             'texte': ('Après chaque <strong>recensement</strong>, la plupart des États confient le découpage des circonscriptions '
                       'de la Chambre à leur Parlement. Le parti majoritaire peut entasser les électeurs adverses dans quelques '
                       'circonscriptions ou les disperser : c’est le <strong>gerrymandering</strong>. Depuis 2019, la Cour suprême '
                       'refuse de juger ces découpages <strong>partisans</strong>.'),
             'legende': 'Boston, mars 1812 : la caricature de la « Gerry-mander », une circonscription du Massachusetts découpée en forme de monstre pour favoriser le parti du gouverneur Elbridge Gerry.', 'credit': 'Dessin attribué à Elkanah Tisdale, domaine public'},
            {'annee': '2025', 'repere': '3 août · Les démocrates du Texas s’en vont',
             'titre': 'En 2025, le redécoupage devient une arme nationale, au service du président.',
             'texte': ('À la demande de Donald Trump, le Texas redessine sa carte en pleine décennie pour gagner <strong>cinq '
                       'sièges</strong> ; ses élus démocrates quittent l’État pour bloquer le vote, en vain. La '
                       '<strong>Californie</strong> riposte par référendum, puis d’autres États suivent : une <strong>course aux '
                       'cartes</strong> partisanes.'),
             'legende': 'Californie, juillet 2025 : le gouverneur Gavin Newsom (au centre) reçoit des élus démocrates du Texas, opposés à la nouvelle carte voulue par Donald Trump.', 'credit': 'Photo : bureau du gouverneur de Californie, domaine public'},
            {'annee': '2018', 'repere': '6 nov. · La Floride rend le vote aux condamnés',
             'titre': 'Des millions d’Américains sont privés de vote à cause d’une condamnation.',
             'texte': ('Dans 48 États, une condamnation pour un <strong>crime</strong> retire le droit de vote, en prison et '
                       'parfois bien après, voire à vie. Les Noirs, plus souvent condamnés, sont les plus touchés. En 2018, les '
                       'Floridiens rendent le vote aux anciens détenus par <strong>référendum</strong>, mais l’État exige ensuite '
                       'qu’ils aient payé leurs <strong>amendes</strong>.'),
             'legende': '15 octobre 2010 : une manifestante réclame la fin des lois sur la pièce d’identité et le droit de vote pour les détenus et les condamnés.', 'credit': 'Photo : sharonkubo, CC BY 2.0'},
        ],
        'chiffres': [
            {'etiquette': 'Citoyens majeurs qui ont voté', 'grand': '65,3 %',
             'barres': [('Présidentielle 2024', '65,3 %', 65.3, 'r'), ('Midterms 2022', '52,2 %', 52.2, 'e')],
             'texte': ('Même à la présidentielle, un citoyen sur <strong>trois</strong> ne vote pas ; aux midterms, près d’un sur '
                       '<strong>deux</strong>.')},
            {'etiquette': 'Bureaux de vote fermés dans les États libérés du contrôle fédéral', 'grand': '1 688',
             'barres': [('De 2012 à 2016', '868', 868, 'e'), ('De 2012 à 2018', '1 688', 1688, 'r')],
             'texte': ('Des fermetures concentrées dans les anciens États <strong>surveillés</strong>, qui éloignent certains '
                       'électeurs des <strong>urnes</strong>.')},
            {'etiquette': 'Californiens favorables à la nouvelle carte (proposition 50)', 'grand': '64,4 %',
             'barres': [('Oui', '64,4 %', 64.4, 'r'), ('Non', '35,6 %', 35.6, 'e')],
             'texte': ('La riposte à la carte du Texas : jusqu’à <strong>cinq sièges</strong> de plus pour les démocrates, de 2026 '
                       'à <strong>2030</strong>.')},
            {'etiquette': 'Américains privés de vote pour une condamnation', 'grand': '4 millions',
             'barres': [('2016', '5,9 M', 5.9, 'e'), ('2024', '4,0 M', 4.0, 'r')],
             'texte': ('Un recul d’un <strong>tiers</strong> grâce aux réformes des États, mais encore <strong>1,7 %</strong> des '
                       'adultes en âge de voter.')},
        ],
        'dates_s': 'la plus récente en premier : quand le vote s’ouvre à plus d’électeurs, et quand il se resserre',
        'sens': {'v': '▲ Le vote s’ouvre', 'r': '▼ Le vote se resserre'},
        'dates': [
            {'date': '11 févr. 2026', 'sens': 'r', 'titre': 'La Chambre vote la preuve de citoyenneté',
             'texte': ('Par 218 voix contre 213, elle exige un <strong>passeport</strong> ou un document équivalent pour s’inscrire '
                       'et une pièce d’identité pour voter ; le texte <strong>échoue</strong> au Sénat.')},
            {'date': '28 avr. 2008', 'sens': 'r', 'titre': 'La pièce d’identité validée',
             'texte': ('La Cour suprême juge conforme à la Constitution la loi de l’<strong>Indiana</strong> qui exige une photo '
                       'd’identité pour voter, ouvrant la voie à d’autres <strong>États</strong>.')},
            {'date': '29 oct. 2002', 'sens': 'v', 'titre': 'Après la Floride, une loi pour moderniser le vote',
             'texte': ('Le Congrès finance le remplacement des <strong>machines</strong> à cartes perforées et crée le '
                       '<strong>bulletin provisoire</strong>, pour qu’aucun électeur ne reparte sans voter.')},
            {'date': '20 mai 1993', 'sens': 'v', 'titre': 'S’inscrire en passant son permis',
             'texte': ('La loi « Motor Voter » permet de s’<strong>inscrire</strong> sur les listes en demandant son <strong>permis '
                       'de conduire</strong> ou une aide sociale.')},
            {'date': '2 juin 1924', 'sens': 'v', 'titre': 'Les Amérindiens deviennent citoyens',
             'texte': ('Une loi fait des Amérindiens nés aux États-Unis des <strong>citoyens</strong>, mais plusieurs États leur '
                       'refusent encore le <strong>vote</strong> pendant des décennies.')},
        ],
        'article_resume': ('Le 17 octobre 2026, la coalition <strong>No Kings</strong> appelle à <strong>voter tôt</strong> avant '
                           'les midterms, inquiète pour le scrutin : vote par correspondance visé par Trump, agents de '
                           'l’immigration près des bureaux de vote.'),
        'sources': [
            {'date': '20 nov. 2026',
             'texte': ('Les nouvelles cartes ont aidé les républicains au <strong>Texas</strong> et en Floride, mais se sont '
                       'retournées contre eux en Caroline du Nord ; les démocrates gagnent la Chambre <strong>malgré tout</strong>.')},
            {'date': '9 nov. 2026',
             'texte': ('La guerre des cartes pourrait reprendre avant <strong>2028</strong> : les démocrates envisagent de redessiner '
                       'celles de New York et de la <strong>Virginie</strong>.')},
            {'date': '12 oct. 2026',
             'texte': ('Avant les midterms, des États républicains adoptent des règles proches des projets de Trump : '
                       '<strong>preuve de citoyenneté</strong>, pièce d’identité, vote par correspondance <strong>restreint</strong>.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 14 · 5-minute read',
        'maj': '7 December 2026',
        'titre_h1': 'The right<br>to vote',
        'intro': ('In the United States, voting does not follow the same rules everywhere. Each state sets its own: '
                  '<strong>registration</strong>, ID, early or mail-in voting. And every ten years, it is often lawmakers themselves '
                  'who redraw the <strong>districts</strong>. Who can vote, and on which map: two questions at the heart of '
                  'America’s <strong>political battles</strong>.'),
        'citation': '“Legislators represent people, not trees or <span style="white-space:nowrap">acres.”</span>',
        'citation_src': 'Chief Justice Earl Warren, <em>Reynolds v. Sims</em>, Supreme Court, 15 June 1964',
        'heros_alt': 'A blue “VOTE” sign with an arrow, planted in the grass in front of a brick wall',
        'heros_legende': 'Madison, Wisconsin, 31 October 2022: a “Vote” sign points to the early voting site, a week before the midterms.',
        'heros_credit': 'Photo: Chali Pittman / WORT News, CC BY 2.0',
        'idees': [
            {'annee': '1870', 'repere': '3 Feb · The 15th Amendment',
             'titre': 'The Constitution forbids excluding voters, but it is the states that run elections.',
             'texte': ('The <strong>15th Amendment</strong> bans denying the vote on account of race; later amendments protect '
                       'women and young people. But no article guarantees a general right to vote: each <strong>state</strong>, often '
                       'each county, sets registration, ID requirements and hours, hence a <strong>patchwork</strong> of rules.'),
             'legende': 'New York, 1870: a print by Thomas Kelly celebrating the 15th Amendment around a parade of Black Americans in Baltimore.', 'credit': 'Print: Thomas Kelly, public domain'},
            {'annee': '2013', 'repere': '25 June · Shelby County v. Holder',
             'titre': 'Since 2013, states with a history of discrimination can change their voting rules without federal oversight.',
             'texte': ('The Voting Rights Act required these states, mostly in the South, to have any electoral reform cleared by '
                       'Washington. The Supreme Court ruled the list <strong>outdated</strong> and made it unenforceable. Several '
                       'states at once imposed photo <strong>ID</strong>, closed polling places or purged <strong>voter '
                       'rolls</strong>.'),
             'legende': 'Nashua, New Hampshire, 5 November 2013: at the door of a polling place, a notice warns that photo ID will be requested.', 'credit': 'Photo: MarkBuckawicki, public domain (CC0)'},
            {'annee': '1812', 'repere': '26 Mar · Gerry’s “salamander”',
             'titre': 'The party in power often draws the districts, and so picks its own voters.',
             'texte': ('After each <strong>census</strong>, most states leave the drawing of House districts to their legislature. The '
                       'majority party can pack opposing voters into a few districts or spread them thin: that is '
                       '<strong>gerrymandering</strong>. Since 2019, the Supreme Court has refused to rule on these '
                       '<strong>partisan</strong> maps.'),
             'legende': 'Boston, March 1812: the “Gerry-mander” cartoon, a Massachusetts district carved into the shape of a monster to favor Governor Elbridge Gerry’s party.', 'credit': 'Drawing attributed to Elkanah Tisdale, public domain'},
            {'annee': '2025', 'repere': '3 Aug · Texas Democrats walk out',
             'titre': 'In 2025, redistricting became a national weapon, in the service of the president.',
             'texte': ('At Donald Trump’s request, Texas redrew its map mid-decade to gain <strong>five seats</strong>; its Democratic '
                       'lawmakers fled the state to block the vote, in vain. <strong>California</strong> struck back by referendum, '
                       'and other states followed: a partisan <strong>map race</strong>.'),
             'legende': 'California, July 2025: Governor Gavin Newsom (center) hosts Democratic lawmakers from Texas who oppose the new map pushed by Donald Trump.', 'credit': 'Photo: Office of the Governor of California, public domain'},
            {'annee': '2018', 'repere': '6 Nov · Florida restores the vote',
             'titre': 'Millions of Americans are barred from voting because of a criminal conviction.',
             'texte': ('In 48 states, a <strong>felony</strong> conviction takes away the right to vote, in prison and sometimes long '
                       'after, even for life. Black Americans, more often convicted, are hit hardest. In 2018, Floridians restored '
                       'the vote to former inmates by <strong>referendum</strong>, but the state then required them to pay their '
                       '<strong>fines</strong> first.'),
             'legende': '15 October 2010: a protester calls for an end to voter ID laws and for prisoners and people with convictions to be allowed to vote.', 'credit': 'Photo: sharonkubo, CC BY 2.0'},
        ],
        'chiffres': [
            {'etiquette': 'Adult citizens who voted', 'grand': '65.3%',
             'barres': [('2024 presidential', '65.3%', 65.3, 'r'), ('2022 midterms', '52.2%', 52.2, 'e')],
             'texte': ('Even in a presidential year, one citizen in <strong>three</strong> does not vote; in the midterms, nearly one '
                       'in <strong>two</strong>.')},
            {'etiquette': 'Polling places closed in states freed from federal oversight', 'grand': '1,688',
             'barres': [('2012 to 2016', '868', 868, 'e'), ('2012 to 2018', '1,688', 1688, 'r')],
             'texte': ('Closures concentrated in the formerly <strong>supervised</strong> states, which take some voters further from '
                       'the <strong>polls</strong>.')},
            {'etiquette': 'Californians in favor of the new map (Proposition 50)', 'grand': '64.4%',
             'barres': [('Yes', '64.4%', 64.4, 'r'), ('No', '35.6%', 35.6, 'e')],
             'texte': ('The answer to the Texas map: up to <strong>five more seats</strong> for Democrats, from 2026 to '
                       '<strong>2030</strong>.')},
            {'etiquette': 'Americans barred from voting by a conviction', 'grand': '4 million',
             'barres': [('2016', '5.9m', 5.9, 'e'), ('2024', '4.0m', 4.0, 'r')],
             'texte': ('Down by a <strong>third</strong> thanks to state reforms, but still <strong>1.7%</strong> of the voting-age '
                       'population.')},
        ],
        'dates_s': 'the most recent first: when voting opens up to more people, and when it narrows',
        'sens': {'v': '▲ Voting opens up', 'r': '▼ Voting narrows'},
        'dates': [
            {'date': '11 Feb 2026', 'sens': 'r', 'titre': 'The House passes proof of citizenship',
             'texte': ('By 218 votes to 213, it requires a <strong>passport</strong> or similar document to register and photo ID to '
                       'vote; the bill <strong>fails</strong> in the Senate.')},
            {'date': '28 Apr 2008', 'sens': 'r', 'titre': 'Photo ID upheld',
             'texte': ('The Supreme Court upholds <strong>Indiana</strong>’s law requiring photo ID to vote, opening the way for other '
                       '<strong>states</strong>.')},
            {'date': '29 Oct 2002', 'sens': 'v', 'titre': 'After Florida, a law to modernize voting',
             'texte': ('Congress pays to replace punch-card <strong>machines</strong> and creates the <strong>provisional '
                       'ballot</strong>, so that no voter is turned away without voting.')},
            {'date': '20 May 1993', 'sens': 'v', 'titre': 'Registering at the DMV',
             'texte': ('The “Motor Voter” law lets people <strong>register</strong> to vote when they apply for a <strong>driver’s '
                       'license</strong> or welfare benefits.')},
            {'date': '2 June 1924', 'sens': 'v', 'titre': 'Native Americans become citizens',
             'texte': ('A law makes Native Americans born in the United States <strong>citizens</strong>, but several states keep '
                       'denying them the <strong>vote</strong> for decades.')},
        ],
        'article_resume': ('On 17 October 2026, the <strong>No Kings</strong> coalition urged Americans to <strong>vote early</strong> '
                           'before the midterms, worried about the election: mail-in voting targeted by Trump, immigration agents '
                           'near polling places.'),
        'sources': [
            {'date': '20 Nov 2026',
             'texte': ('The new maps helped Republicans in <strong>Texas</strong> and Florida but backfired in North Carolina; '
                       'Democrats won the House <strong>all the same</strong>.')},
            {'date': '9 Nov 2026',
             'texte': ('The map war could resume before <strong>2028</strong>: Democrats are considering redrawing New York’s and '
                       '<strong>Virginia</strong>’s maps.')},
            {'date': '12 Oct 2026',
             'texte': ('Ahead of the midterms, Republican-led states adopt rules close to Trump’s plans: <strong>proof of '
                       'citizenship</strong>, photo ID, <strong>tighter</strong> mail-in voting.')},
        ],
    },
}


# Idées écrites « comme un cours » (16 décembre 2026) : deux paragraphes par idée, exemples en rouge (<b class="exm">),
# personnes en bleu (<b class="prs" data-p="...">), expliqués au survol (EXPL_FR / EXPL_EN, TEXTE[...]['personnes']).
COURS_FR = [
    ['La Constitution ne dit presque rien de la manière de voter : elle laisse aux <strong>États</strong> le soin d’organiser les élections. En 1865, <b class="prs" data-p="douglass">Frederick Douglass</b>, ancien esclave devenu l’orateur le plus écouté du pays, répète que l’esclavage n’est pas aboli tant que l’homme noir n’a pas le <strong>bulletin de vote</strong>. Le 15e amendement lui donne en partie raison : un État ne peut plus refuser le vote pour des raisons de race, mais il reste libre de fixer <strong>tout le reste</strong>.',
     'Les règles varient donc beaucoup d’un État à l’autre. <b class="exm">Le Dakota du Nord</b> n’a pas de listes électorales : le jour du scrutin, on montre une pièce d’identité et on vote. Ailleurs, il faut s’inscrire des semaines à l’avance. En <b class="exm">Oregon</b>, personne ne se déplace : chaque électeur reçoit son bulletin <strong>par la poste</strong> et le renvoie de chez lui, alors que d’autres États limitent ce même vote par correspondance. Le droit de vote est le même sur le papier, <strong>pas sa pratique</strong>.'],
    ['Le Voting Rights Act de 1965 obligeait les États au passé discriminatoire à faire approuver par Washington tout changement de leurs règles de vote. En 2013, le président de la Cour suprême <b class="prs" data-p="roberts">John Roberts</b> juge cette liste fondée sur des données <strong>trop anciennes</strong> : « les choses ont changé de façon spectaculaire ». Sa collègue <b class="prs" data-p="ginsburg">Ruth Bader Ginsburg</b> proteste : supprimer un contrôle parce qu’il fonctionne, c’est <strong>jeter son parapluie</strong> parce qu’on ne reçoit plus la pluie.',
     'Les États n’attendent pas pour changer leurs règles. Quelques heures après l’arrêt, le Texas annonce que <b class="exm">sa loi d’identité</b>, bloquée l’année d’avant par un tribunal fédéral, s’applique. En 2015, l’Alabama ferme trente et un <b class="exm">bureaux de permis de conduire</b>, alors qu’il faut une photo d’identité pour voter : beaucoup se trouvent dans des comtés ruraux où vivent surtout des <strong>électeurs noirs</strong>. Aucune règle ne vise personne, mais <strong>l’effet</strong> n’est pas le même pour tous.'],
    ['Le mot vient d’un homme. En 1812, le gouverneur du Massachusetts <b class="prs" data-p="gerry">Elbridge Gerry</b> signe, à contrecœur, un nouveau découpage des circonscriptions qui avantage son parti. Un journal publie la carte de l’une d’elles, qui ressemble à une salamandre, et baptise le monstre <strong>« Gerry-mander »</strong>. La méthode n’a pas changé : <strong>entasser</strong> les électeurs de l’autre camp dans quelques circonscriptions, ou les <strong>disperser</strong> pour qu’ils ne l’emportent nulle part.',
     'Les deux partis s’y adonnent. En 2016, les républicains de <b class="exm">la Caroline du Nord</b> tracent une carte et disent tout haut qu’elle est faite pour leur donner dix sièges sur treize. En 2011, les démocrates du Maryland redessinent <b class="exm">le 6e district</b> pour battre un élu républicain installé depuis des années. Les deux affaires arrivent devant la Cour suprême, qui juge en 2019 que ces litiges relèvent de la <strong>politique</strong> et non des tribunaux fédéraux : <strong>personne ne peut plus les attaquer</strong> sur ce terrain.'],
    ['Aux États-Unis, on redessine les circonscriptions après chaque recensement, tous les dix ans. En 2025, <b class="prs" data-p="trump">Donald Trump</b> demande au Texas de le refaire <strong>en pleine décennie</strong>, pour que son parti garde la Chambre des représentants aux élections de mi-mandat de 2026. Les démocrates texans répliquent par <b class="exm">leur fuite hors de l’État</b> : en partant, ils privent la Chambre du <strong>quorum</strong>, donc du vote. Elle dure deux semaines, puis ils reviennent et la carte passe.',
     'La guerre des cartes ne suit pas toujours le plan du président. La Californie riposte avec une carte qui compense, votée par ses électeurs, mais c’est dans son propre camp que le projet recule. En décembre 2025, <b class="exm">le Sénat de l’Indiana</b>, pourtant républicain, rejette la nouvelle carte malgré les menaces de primaires. Et d’après un bilan de novembre 2026, certaines cartes se sont <strong>retournées contre leurs auteurs</strong> : <strong>redessiner n’assure pas de gagner</strong>.'],
    ['Voter n’est pas un droit pour tous les adultes : dans presque tous les États, une condamnation pour crime le retire, parfois pour la vie. En <b class="exm">Floride</b>, des militants menés par l’ancien détenu Desmond Meade recueillent plus de 799 000 signatures, et les électeurs rendent en 2018 le vote aux anciens condamnés, sauf pour meurtre et crimes sexuels. La loi de 2019 ajoute alors qu’il faut avoir payé <strong>amendes, frais et dommages</strong> : celui qui ne peut pas payer reste exclu, et la justice fédérale donne raison à l’État.',
     'Quelques États font le choix inverse. Dans <b class="exm">le Maine et le Vermont</b>, une condamnation n’enlève jamais le vote : un détenu vote par correspondance depuis sa cellule. Le sénateur Bernie Sanders, élu du Vermont, a défendu cette règle en 2019, y compris pour les auteurs des pires crimes, ce qui lui a valu de vives critiques. Pour les uns, la peine prive de <strong>liberté</strong> mais pas de <strong>citoyenneté</strong> ; pour les autres, <strong>voter se mérite</strong>.'],
]

COURS_EN = [
    ['The Constitution says almost nothing about how to vote: it leaves the <strong>states</strong> to run elections. In 1865, <b class="prs" data-p="douglass">Frederick Douglass</b>, a former slave turned the country’s most listened-to speaker, insisted that slavery was not abolished until the Black man had the <strong>ballot</strong>. The 15th Amendment partly proves him right: a state can no longer refuse the vote because of race, but it remains free to set <strong>everything else</strong>.',
     'Rules therefore differ a great deal from state to state. <b class="exm">North Dakota</b> has no voter rolls: on election day, you show an ID and you vote. Elsewhere you must register weeks in advance. In <b class="exm">Oregon</b>, nobody goes anywhere: each voter receives a ballot <strong>by mail</strong> and sends it back from home, while other states limit that same mail-in voting. The right to vote is the same on paper, <strong>its practice is not</strong>.'],
    ['The Voting Rights Act of 1965 required states with a history of discrimination to have any change to their voting rules approved by Washington. In 2013, Chief Justice <b class="prs" data-p="roberts">John Roberts</b> ruled that this list rested on <strong>outdated data</strong>: “things have changed dramatically.” His colleague <b class="prs" data-p="ginsburg">Ruth Bader Ginsburg</b> objected: removing a safeguard because it works is like <strong>throwing away your umbrella</strong> because you are no longer getting wet.',
     'States did not wait to change their rules. A few hours after the ruling, Texas announced that <b class="exm">its voter ID law</b>, blocked the year before by a federal court, was in force. In 2015, Alabama closed thirty-one <b class="exm">driver’s license offices</b>, even though a photo ID is needed to vote: many were in rural counties where most residents are <strong>Black voters</strong>. No rule names anyone, but <strong>the effect</strong> is not the same for everyone.'],
    ['The word comes from a man. In 1812, Massachusetts governor <b class="prs" data-p="gerry">Elbridge Gerry</b> reluctantly signed a new map of electoral districts that favored his party. A newspaper published the map of one of them, which looked like a salamander, and christened the monster the <strong>“Gerry-mander.”</strong> The method has not changed: <strong>pack</strong> the other camp’s voters into a few districts, or <strong>spread</strong> them thin so that they win nowhere.',
     'Both parties do it. In 2016, Republicans in <b class="exm">North Carolina</b> drew a map and said out loud that it was meant to give them ten seats out of thirteen. In 2011, Maryland Democrats redrew <b class="exm">the 6th district</b> to beat a long-serving Republican. Both cases reached the Supreme Court, which ruled in 2019 that such disputes are a matter for <strong>politics</strong>, not federal courts: <strong>nobody can challenge them</strong> on that ground any more. Neither camp has a monopoly on the practice.'],
    ['In the United States, districts are redrawn after each census, every ten years. In 2025, <b class="prs" data-p="trump">Donald Trump</b> asked Texas to do it again <strong>mid-decade</strong>, so that his party would keep the House of Representatives in the 2026 midterms. Texas Democrats answered with <b class="exm">their flight from the state</b>: by leaving, they deprived the House of its <strong>quorum</strong>, and so of its vote. It lasted two weeks, then they came back and the map passed.',
     'The map war does not always follow the president’s plan. California answered with a map of its own, approved by its voters, but the project backfired in his own camp. In December 2025, <b class="exm">the Indiana Senate</b>, though Republican, rejected the new map despite threats of primary challenges. And according to a November 2026 review, some maps <strong>backfired on their authors</strong>: <strong>redrawing does not guarantee winning</strong>.'],
    ['Voting is not a right for every adult: in almost every state, a conviction for a serious crime removes it, sometimes for life. In <b class="exm">Florida</b>, activists led by former prisoner Desmond Meade collected more than 799,000 signatures, and in 2018 voters restored the vote to former felons, except for murder and sex crimes. A 2019 law then added that <strong>fines, fees and restitution</strong> must be paid first: someone who cannot pay stays excluded, and the federal courts sided with the state.',
     'A few states choose the opposite. In <b class="exm">Maine and Vermont</b>, a conviction never removes the vote: a prisoner votes by mail from his cell. Senator Bernie Sanders, from Vermont, defended this rule in 2019, even for people guilty of the worst crimes, which drew fierce criticism. For some, a sentence takes away <strong>liberty</strong> but not <strong>citizenship</strong>; for others, <strong>voting has to be earned</strong>.'],
]
for _l, _c in (('fr', COURS_FR), ('en', COURS_EN)):
    for _ti, _co in zip(TEXTE[_l]['idees'], _c):
        _ti['cours'] = _co


def _e(quand, titre, visuel, recit, en):
    return {'quand': quand, 'titre': titre, 'visuel': visuel, 'recit': recit, 'en': en}


EXPL_FR = [
    [_e('Bismarck · depuis 1951', 'Le Dakota du Nord, l’État sans inscription',
        [('duo', ('Dans presque tous les États', 'Il faut s’inscrire sur les listes avant une date limite, souvent un mois avant le scrutin.'),
                 ('Dans le Dakota du Nord', 'Aucune liste : le jour du vote, on montre une pièce d’identité valide, et on vote.'))],
        'Les États-Unis n’ont pas de liste électorale nationale : c’est à l’électeur de <b>demander</b> son inscription, et chaque État fixe la date limite. Le Dakota du Nord a supprimé l’inscription au milieu du XXe siècle, et c’est la <b>pièce d’identité</b>, vérifiée au bureau de vote, qui la remplace. Les cartes délivrées par les tribus amérindiennes sont acceptées. Le même droit de vote s’exerce donc ici sans formalité, ailleurs après une démarche.',
        'North Dakota is the only state with no voter registration: voters simply show an ID at the polls.'),
     _e('Oregon · 3 novembre 1998 et 7 novembre 2000', 'Le vote par la poste de l’Oregon',
        [('frise', [('7 nov. 2000', 'Première élection présidentielle conduite entièrement par la poste.', True),
                    ('3 nov. 1998', 'Les électeurs adoptent la mesure 60, proposée par initiative populaire.', False)])],
        'Dans l’Oregon, personne ne se déplace : chaque électeur inscrit reçoit son bulletin <b>chez lui</b> quelques semaines avant la date, le remplit à la maison et le renvoie par la poste ou le dépose dans une boîte officielle. Des communes l’avaient testé dès les années 1980 pour des scrutins locaux, et la mesure 60 le généralise. Plusieurs États de l’Ouest ont suivi, alors que d’autres <b>restreignent</b> ce vote par correspondance.',
        'In 1998 Oregon voters chose to hold every election by mail, a system now copied by several western states.')],
    [_e('Austin · 25 juin 2013', 'La loi d’identité du Texas',
        [('frise', [('2017', 'Le Texas assouplit sa loi, après des jugements qui la disent discriminatoire.', True),
                    ('25 juin 2013', 'Quelques heures après l’arrêt, l’État annonce que la loi s’applique.', False),
                    ('2012', 'Un tribunal fédéral refuse la loi, faute d’accord préalable de Washington.', False)])],
        'Adoptée en 2011, la loi texane est l’une des plus strictes : elle accepte le <b>permis de port d’arme</b>, mais pas la carte d’étudiant d’une université de l’État. Tant que Washington devait approuver les changements de règles, elle était bloquée. L’arrêt Shelby County supprime ce frein, et l’État annonce aussitôt qu’elle s’applique. Des juges fédéraux ont ensuite estimé qu’elle <b>pénalisait</b> les électeurs noirs et latinos, ce qui a conduit le Texas à l’assouplir.',
        'Within hours of Shelby County, Texas announced that its strict voter ID law was in force.'),
     _e('Alabama · octobre 2015', 'Les bureaux de permis fermés d’Alabama',
        [('duo', ('Ce que dit l’État', 'Des économies budgétaires : on peut renouveler son permis dans tous les comtés.'),
                 ('Ce que dénoncent les opposants', 'Une photo d’identité est obligatoire pour voter, et les bureaux fermés se concentrent dans la « ceinture noire ».'))],
        'L’Alabama exige une photo d’identité pour voter, mais ferme en 2015, pour économiser de l’argent, trente et un bureaux de permis de conduire. Beaucoup se trouvent dans la « ceinture noire », des comtés ruraux où vivent surtout des <b>Noirs</b> et où il faut parfois rouler longtemps pour obtenir une carte. Le ministère fédéral des Transports ouvre une enquête, et l’État rouvre ses bureaux <b>un ou deux jours par mois</b>. Aucune règle ne cible personne : c’est son effet qui est contesté.',
        'In 2015 Alabama closed 31 driver’s license offices, many in Black-majority rural counties, after requiring photo ID to vote.')],
    [_e('Raleigh · février 2016', 'La carte de la Caroline du Nord',
        [('chiffres', [('10 sur 13', 'sièges que la carte vise pour les républicains', True), ('3 sur 13', 'sièges laissés aux démocrates', False),
                       ('5 contre 4', 'voix de la Cour suprême qui refuse de juger, en 2019', False)])],
        'Un tribunal ayant jugé que deux circonscriptions avaient été dessinées sur des critères <b>raciaux</b>, les élus républicains de l’État en tracent de nouvelles. Le responsable du comité explique qu’il vise dix républicains et trois démocrates, car il ne croit pas possible d’en avoir onze contre deux : <b>le but est avoué</b>. Dans un État où les deux camps pèsent presque autant, la carte donne l’avantage presque partout aux républicains.',
        'North Carolina Republicans said openly that they drew a 10-3 map for partisan advantage; the Supreme Court later declined to review such maps.'),
     _e('Maryland · octobre 2011', 'Le 6e district du Maryland',
        [('frise', [('2012', 'Le républicain Roscoe Bartlett, élu depuis 1993, perd son siège.', True),
                    ('20 oct. 2011', 'Le gouverneur démocrate signe la nouvelle carte.', False)])],
        'Le Maryland est un État démocrate, mais il envoie alors deux républicains à la Chambre, dont celui du 6e district, un fief conservateur de l’ouest. Les démocrates redessinent la carte en y ajoutant des quartiers de la <b>banlieue de Washington</b>, ce qui fait basculer le district. Un électeur républicain porte plainte au nom du premier amendement, et l’affaire arrive à la Cour suprême avec celle de la Caroline du Nord : <b>les deux camps le font</b> dès qu’ils le peuvent.',
        'Maryland Democrats redrew the 6th district in 2011 to unseat a Republican, showing that both parties gerrymander.')],
    [_e('Austin · 3-18 août 2025', 'La fuite des démocrates du Texas',
        [('frise', [('18 août 2025', 'Ils reviennent, deux semaines plus tard, et la Chambre retrouve son quorum.', True),
                    ('3 août 2025', 'Plus de cinquante élus démocrates quittent l’État, surtout pour l’Illinois.', False)])],
        'La Chambre du Texas compte 88 républicains sur 150 élus, mais elle a besoin des <b>deux tiers</b> de ses membres pour siéger : en partant, les démocrates l’empêchent de voter la carte. Ils sont menacés d’amendes quotidiennes et de mandats d’arrêt, et le gouverneur demande leur destitution. À leur retour, les républicains font adopter la carte en une semaine, et les démocrates disent vouloir <b>bâtir un dossier juridique</b> pour la contester.',
        'Texas Democrats broke quorum by leaving the state, delaying but not stopping the new map.'),
     _e('Indianapolis · 11 décembre 2025', 'Le refus du Sénat de l’Indiana',
        [('chiffres', [('31 contre 19', 'voix contre la carte au Sénat de l’Indiana', True), ('21', 'républicains parmi les opposants', False),
                       ('2', 'sièges de plus que visaient les républicains', False)])],
        'L’Indiana compte neuf sièges, dont sept républicains, et la carte devait en ajouter deux. La Chambre l’adopte, mais au Sénat, des élus républicains répondent que leurs électeurs <b>n’en veulent pas</b>. Trump promet de les faire battre aux primaires, des élus reçoivent des menaces, et le gouverneur annonce qu’il soutiendra leurs adversaires. Ils votent non quand même : la carte devient un test de <b>loyauté</b>, y compris dans le parti qui la propose.',
        'Indiana’s Republican-led Senate rejected a Trump-backed map in December 2025, 31 to 19.')],
    [_e('Tallahassee · 6 novembre 2018 et 28 juin 2019', 'L’amendement 4 de Floride',
        [('frise', [('28 juin 2019', 'Une loi exige que amendes, frais et dommages soient payés avant de voter.', True),
                    ('6 nov. 2018', 'Les électeurs rendent le vote aux anciens condamnés, sauf meurtre et crimes sexuels.', False)])],
        'En Floride, un condamné perdait le vote à vie, sauf grâce du gouverneur. Les partisans de la réforme obtiennent un <b>référendum</b>, et il passe largement. Mais la loi d’application de 2019 définit « toutes les peines » comme y compris les <b>amendes</b> et les frais : un juge fédéral estime que priver de vote ceux qui ne peuvent pas payer est contraire à la Constitution, puis la cour d’appel donne raison à l’État. La réforme existe, mais une partie des anciens détenus <b>ne peut pas l’utiliser</b>.',
        'Florida voters restored the vote to former felons in 2018, but a 2019 law made payment of fines a condition.'),
     _e('Maine et Vermont · aujourd’hui', 'Le vote depuis la prison',
        [('duo', ('Dans la plupart des États', 'Une condamnation retire le vote, au moins pendant la peine, et parfois pour toujours.'),
                 ('Dans le Maine et le Vermont', 'Une condamnation n’enlève jamais le vote : on vote par correspondance depuis sa cellule.'))],
        'Ces deux États n’ont jamais retiré le vote aux détenus. Leur raisonnement est que la peine prive de <b>liberté</b>, pas de <b>citoyenneté</b>, et que voter reste un lien avec la société. Le choix est resté rare, et il divise : en 2019, Bernie Sanders, élu du Vermont, le défend même pour les auteurs de crimes terribles, ce qui lui est reproché par ses adversaires et par certains de ses propres amis politiques.',
        'Maine and Vermont never take away the vote, even from people in prison, while most states remove it after some convictions.')],
]
for _ti, _ex in zip(TEXTE['fr']['idees'], EXPL_FR):
    _ti['expl'] = _ex

TEXTE['fr']['personnes'] = {
    'douglass': {'nom': 'Frederick Douglass', 'role': 'Orateur et militant abolitionniste · 1818-1895', 'img': 'p_douglass', 'cadre': '50% 30%',
                 'visuel': [('frise', [('1870', 'Le 15e amendement est ratifié, cinq ans après la fin de la guerre.', True),
                                       ('1865', 'Il réclame le vote pour les Noirs dans un discours à Boston.', False),
                                       ('1845', 'Il publie son récit d’ancien esclave, qui le rend célèbre.', False)])],
                 'recit': 'Né esclave dans le Maryland, il s’évade, devient écrivain et orateur, et conseille Lincoln pendant la guerre. Pour lui, l’émancipation ne suffit pas : sans <b>bulletin de vote</b>, les Noirs du Sud dépendraient de la bonne volonté de leurs anciens maîtres. Il voit le 15e amendement ratifié, mais ce texte laisse les États libres de régler tout le reste : le vote n’est pas <b>garanti</b> pour autant.',
                 'en': 'Frederick Douglass argued that freedom meant little without the ballot, and lived to see the 15th Amendment ratified.'},
    'roberts': {'nom': 'John Roberts', 'role': 'Président de la Cour suprême · depuis 2005', 'img': 'p_roberts', 'cadre': '50% 30%',
                'visuel': [('frise', [('25 juin 2013', 'Il rédige l’arrêt Shelby County : « les choses ont changé de façon spectaculaire ».', True),
                                      ('2005', 'Il devient président de la Cour suprême.', False)])],
                'recit': 'Il écrit pour cinq juges contre quatre que la liste des États surveillés repose sur des données de plus de quarante ans, alors que l’inscription et la participation des Noirs ont beaucoup progressé. Il ne dit pas que la discrimination a disparu : il juge qu’un <b>traitement différent</b> d’un État à l’autre doit s’appuyer sur la situation d’aujourd’hui, et laisse au <b>Congrès</b> le soin d’écrire une nouvelle liste, ce que celui-ci n’a pas fait depuis.',
                'en': 'John Roberts wrote the Shelby County opinion, ruling that the coverage formula rested on outdated data.'},
    'ginsburg': {'nom': 'Ruth Bader Ginsburg', 'role': 'Juge à la Cour suprême · 1993-2020', 'img': 'p_ginsburg', 'cadre': '50% 30%',
                 'visuel': [('frise', [('25 juin 2013', 'Sa dissidence compare la fin du contrôle à un parapluie jeté sous l’orage.', True),
                                       ('1993', 'Elle entre à la Cour suprême.', False),
                                       ('1972', 'Elle lance le projet pour les droits des femmes de l’ACLU.', False)])],
                 'recit': 'Elle ne conteste pas que le Sud a changé : elle explique que <b>c’est le contrôle fédéral qui l’a fait changer</b>. Pour elle, le supprimer parce qu’il fonctionne revient à jeter son parapluie sous l’orage parce qu’on ne se mouille plus. Elle rappelle aussi que le Congrès avait prolongé la loi en 2006 à une très large majorité : c’est à lui, et non aux juges, de décider.',
                 'en': 'Ruth Bader Ginsburg dissented in Shelby County, comparing the end of federal oversight to discarding an umbrella in a rainstorm.'},
    'gerry': {'nom': 'Elbridge Gerry', 'role': 'Gouverneur du Massachusetts, puis vice-président · 1744-1814', 'img': 'p_gerry', 'cadre': '50% 30%',
              'visuel': [('frise', [('1813-1814', 'Il est vice-président de James Madison et meurt en fonctions.', True),
                                    ('Mars 1812', 'La « Gerry-mander » paraît dans la Boston Gazette.', False),
                                    ('1776', 'Il signe la Déclaration d’indépendance.', False)])],
              'recit': 'Signataire de la Déclaration d’indépendance, il refuse pourtant de signer la Constitution en 1787, faute d’une déclaration des droits. Gouverneur, il signe à contrecœur le découpage de 1812, qui n’est pas son idée. L’ironie est qu’il reste attaché pour toujours à une <b>pratique</b> qu’il n’a pas inventée, et que son nom désigne encore le découpage des circonscriptions à son profit.',
              'en': 'Elbridge Gerry signed the 1812 district map reluctantly, and his name came to stand for partisan map-drawing.'},
    'trump': {'nom': 'Donald Trump', 'role': 'Président des États-Unis · 2017-2021, depuis 2025', 'img': 'p_trump', 'cadre': '50% 30%',
              'visuel': [('frise', [('11 déc. 2025', 'Le Sénat de l’Indiana rejette la carte malgré ses appels.', True),
                                    ('Été 2025', 'Il demande au Texas une nouvelle carte pour gagner des sièges en 2026.', False),
                                    ('2018', 'Les démocrates reprennent la Chambre aux élections de mi-mandat de son premier mandat.', False)])],
              'recit': 'Il sait que le parti du président perd souvent des sièges à la Chambre aux élections de mi-mandat, et veut mettre les <b>cartes</b> de son côté. Il demande de nouveaux découpages dans plusieurs États et menace de soutenir des adversaires aux primaires des élus qui refusent. Le résultat de 2026 est mitigé : d’après Votebeat, les nouvelles cartes ont servi son camp au Texas et en Floride, mais se sont <b>retournées contre lui</b> en Caroline du Nord.',
              'en': 'Donald Trump pushed several states to redraw their maps mid-decade to protect his party’s House majority.'},
}

EXPL_EN = [
    [_e('Bismarck · since 1951', 'North Dakota, the state with no registration',
        [('duo', ('In almost every state', 'You must register before a deadline, often a month before the election.'),
                 ('In North Dakota', 'No rolls: on election day, you show a valid ID, and you vote.'))],
        'The United States has no national voter roll: it is up to the voter to <b>ask</b> to be registered, and each state sets the deadline. North Dakota abolished registration in the mid-twentieth century, and it is the <b>ID</b>, checked at the polling place, that replaces it. Cards issued by Native American tribes are accepted. The same right to vote is exercised here without paperwork, elsewhere after a procedure.',
        'North Dakota is the only state with no voter registration: voters simply show an ID at the polls.'),
     _e('Oregon · 3 November 1998 and 7 November 2000', 'Oregon’s vote by mail',
        [('frise', [('7 Nov 2000', 'First presidential election held entirely by mail.', True),
                    ('3 Nov 1998', 'Voters pass Measure 60, put on the ballot by popular initiative.', False)])],
        'In Oregon, nobody goes anywhere: each registered voter receives a ballot <b>at home</b> a few weeks before election day, fills it in there and returns it by post or drops it in an official box. Some counties had tried it in the 1980s for local elections, and Measure 60 made it general. Several western states followed, while others <b>restrict</b> mail-in voting.',
        'In 1998 Oregon voters chose to hold every election by mail, a system now copied by several western states.')],
    [_e('Austin · 25 June 2013', 'The Texas voter ID law',
        [('frise', [('2017', 'Texas softens its law after rulings calling it discriminatory.', True),
                    ('25 Jun 2013', 'A few hours after the ruling, the state announces the law is in force.', False),
                    ('2012', 'A federal court rejects the law, as Washington had not approved it.', False)])],
        'Passed in 2011, the Texas law is among the strictest: it accepts a <b>concealed handgun license</b> but not a student ID from a state university. As long as Washington had to approve rule changes, it was blocked. Shelby County removed that brake, and the state announced at once that the law applied. Federal judges later found that it <b>penalized</b> Black and Latino voters, which led Texas to soften it.',
        'Within hours of Shelby County, Texas announced that its strict voter ID law was in force.'),
     _e('Alabama · October 2015', 'Alabama’s closed license offices',
        [('duo', ('What the state says', 'Budget savings: you can renew your license in every county.'),
                 ('What opponents say', 'A photo ID is required to vote, and the closed offices are concentrated in the “Black Belt.”'))],
        'Alabama requires a photo ID to vote but in 2015, to save money, closed thirty-one driver’s license offices. Many are in the “Black Belt,” rural counties where most residents are <b>Black</b> and where it can take a long drive to get a card. The federal Department of Transportation opened an investigation, and the state reopened its offices <b>one or two days a month</b>. No rule targets anyone: it is its effect that is disputed.',
        'In 2015 Alabama closed 31 driver’s license offices, many in Black-majority rural counties, after requiring photo ID to vote.')],
    [_e('Raleigh · February 2016', 'North Carolina’s map',
        [('chiffres', [('10 of 13', 'seats the map aims to give Republicans', True), ('3 of 13', 'seats left to Democrats', False),
                       ('5 to 4', 'Supreme Court vote refusing to rule, in 2019', False)])],
        'After a court found that two districts had been drawn on <b>racial</b> criteria, the state’s Republican lawmakers drew new ones. The committee chair explained that he aimed for ten Republicans and three Democrats because he did not think eleven to two was possible: <b>the goal was openly admitted</b>. In a state where the two camps weigh almost the same, the map favors Republicans almost everywhere.',
        'North Carolina Republicans said openly that they drew a 10-3 map for partisan advantage; the Supreme Court later declined to review such maps.'),
     _e('Maryland · October 2011', 'Maryland’s 6th district',
        [('frise', [('2012', 'Republican Roscoe Bartlett, in office since 1993, loses his seat.', True),
                    ('20 Oct 2011', 'The Democratic governor signs the new map.', False)])],
        'Maryland is a Democratic state, but it then sent two Republicans to the House, including the one for the 6th district, a conservative stronghold in the west. Democrats redrew the map by adding neighborhoods from the <b>Washington suburbs</b>, which tipped the district. A Republican voter sued under the First Amendment, and the case reached the Supreme Court alongside North Carolina’s: <b>both camps do it</b> whenever they can.',
        'Maryland Democrats redrew the 6th district in 2011 to unseat a Republican, showing that both parties gerrymander.')],
    [_e('Austin · 3-18 August 2025', 'The flight of the Texas Democrats',
        [('frise', [('18 Aug 2025', 'They return two weeks later, and the House regains its quorum.', True),
                    ('3 Aug 2025', 'More than fifty Democratic lawmakers leave the state, mostly for Illinois.', False)])],
        'The Texas House has 88 Republicans out of 150 members, but it needs <b>two thirds</b> of them present to sit: by leaving, the Democrats kept it from voting the map. They were threatened with daily fines and arrest warrants, and the governor asked for their removal. When they came back, Republicans passed the map within a week, and the Democrats said they wanted to <b>build a legal record</b> to challenge it.',
        'Texas Democrats broke quorum by leaving the state, delaying but not stopping the new map.'),
     _e('Indianapolis · 11 December 2025', 'The Indiana Senate’s refusal',
        [('chiffres', [('31 to 19', 'votes against the map in the Indiana Senate', True), ('21', 'Republicans among the opponents', False),
                       ('2', 'extra seats Republicans were aiming for', False)])],
        'Indiana has nine seats, seven of them Republican, and the map was to add two more. The House passed it, but in the Senate Republican lawmakers answered that their constituents <b>did not want it</b>. Trump promised to have them beaten in primaries, some received threats, and the governor said he would back their opponents. They voted no anyway: the map became a test of <b>loyalty</b>, even in the party proposing it.',
        'Indiana’s Republican-led Senate rejected a Trump-backed map in December 2025, 31 to 19.')],
    [_e('Tallahassee · 6 November 2018 and 28 June 2019', 'Florida’s Amendment 4',
        [('frise', [('28 Jun 2019', 'A law requires fines, fees and restitution to be paid before voting.', True),
                    ('6 Nov 2018', 'Voters restore the vote to former felons, except for murder and sex crimes.', False)])],
        'In Florida, a convicted person lost the vote for life unless the governor granted clemency. Reform supporters won a <b>referendum</b>, and it passed by a wide margin. But the 2019 implementing law defined “all terms of sentence” as including <b>fines</b> and fees: a federal judge found that barring people who cannot pay from voting was unconstitutional, then the appeals court sided with the state. The reform exists, but some former prisoners <b>cannot use it</b>.',
        'Florida voters restored the vote to former felons in 2018, but a 2019 law made payment of fines a condition.'),
     _e('Maine and Vermont · today', 'Voting from prison',
        [('duo', ('In most states', 'A conviction removes the vote, at least during the sentence, and sometimes forever.'),
                 ('In Maine and Vermont', 'A conviction never removes the vote: people vote by mail from their cells.'))],
        'These two states have never taken the vote away from prisoners. Their reasoning is that a sentence takes away <b>liberty</b>, not <b>citizenship</b>, and that voting remains a link with society. The choice has stayed rare, and it divides: in 2019, Bernie Sanders, from Vermont, defended it even for people guilty of terrible crimes, which his opponents and some of his own political friends held against him.',
        'Maine and Vermont never take away the vote, even from people in prison, while most states remove it after some convictions.')],
]
for _ti, _ex in zip(TEXTE['en']['idees'], EXPL_EN):
    _ti['expl'] = _ex

TEXTE['en']['personnes'] = {
    'douglass': {'nom': 'Frederick Douglass', 'role': 'Orator and abolitionist · 1818-1895', 'img': 'p_douglass', 'cadre': '50% 30%',
                 'visuel': [('frise', [('1870', 'The 15th Amendment is ratified, five years after the war ends.', True),
                                       ('1865', 'He calls for Black men to have the vote in a speech in Boston.', False),
                                       ('1845', 'He publishes his narrative as a former slave, which makes him famous.', False)])],
                 'recit': 'Born a slave in Maryland, he escaped, became a writer and speaker, and advised Lincoln during the war. For him, emancipation was not enough: without the <b>ballot</b>, Black people in the South would depend on the goodwill of their former masters. He lived to see the 15th Amendment ratified, but that text leaves the states free to set everything else: the vote was not <b>guaranteed</b> for all that.',
                 'en': 'Frederick Douglass argued that freedom meant little without the ballot, and lived to see the 15th Amendment ratified.'},
    'roberts': {'nom': 'John Roberts', 'role': 'Chief Justice of the United States · since 2005', 'img': 'p_roberts', 'cadre': '50% 30%',
                'visuel': [('frise', [('25 Jun 2013', 'He writes the Shelby County opinion: “things have changed dramatically.”', True),
                                      ('2005', 'He becomes Chief Justice.', False)])],
                'recit': 'He wrote for five justices against four that the list of supervised states rested on data more than forty years old, while Black registration and turnout had risen sharply. He did not say that discrimination had vanished: he held that <b>different treatment</b> from one state to another must rest on today’s situation, and left it to <b>Congress</b> to write a new list, which it has not done since.',
                'en': 'John Roberts wrote the Shelby County opinion, ruling that the coverage formula rested on outdated data.'},
    'ginsburg': {'nom': 'Ruth Bader Ginsburg', 'role': 'Supreme Court justice · 1993-2020', 'img': 'p_ginsburg', 'cadre': '50% 30%',
                 'visuel': [('frise', [('25 Jun 2013', 'Her dissent compares ending oversight to discarding an umbrella in a rainstorm.', True),
                                       ('1993', 'She joins the Supreme Court.', False),
                                       ('1972', 'She launches the ACLU’s Women’s Rights Project.', False)])],
                 'recit': 'She does not deny that the South has changed: she argues that <b>federal oversight is what changed it</b>. For her, removing it because it works is like throwing away your umbrella in a rainstorm because you are no longer getting wet. She also recalls that Congress had extended the law in 2006 by a very large majority: it is for Congress, not the judges, to decide.',
                 'en': 'Ruth Bader Ginsburg dissented in Shelby County, comparing the end of federal oversight to discarding an umbrella in a rainstorm.'},
    'gerry': {'nom': 'Elbridge Gerry', 'role': 'Governor of Massachusetts, then Vice President · 1744-1814', 'img': 'p_gerry', 'cadre': '50% 30%',
              'visuel': [('frise', [('1813-1814', 'He serves as James Madison’s Vice President and dies in office.', True),
                                    ('Mar 1812', 'The “Gerry-mander” appears in the Boston Gazette.', False),
                                    ('1776', 'He signs the Declaration of Independence.', False)])],
              'recit': 'A signer of the Declaration of Independence, he nonetheless refused to sign the Constitution in 1787, for lack of a bill of rights. As governor, he signed the 1812 map reluctantly, and it was not his idea. The irony is that he remains forever tied to a <b>practice</b> he did not invent, and that his name still describes drawing districts to one’s own advantage.',
              'en': 'Elbridge Gerry signed the 1812 district map reluctantly, and his name came to stand for partisan map-drawing.'},
    'trump': {'nom': 'Donald Trump', 'role': 'President of the United States · 2017-2021, since 2025', 'img': 'p_trump', 'cadre': '50% 30%',
              'visuel': [('frise', [('11 Dec 2025', 'The Indiana Senate rejects the map despite his appeals.', True),
                                    ('Summer 2025', 'He asks Texas for a new map to win seats in 2026.', False),
                                    ('2018', 'Democrats retake the House in the midterms of his first term.', False)])],
              'recit': 'He knows the president’s party often loses House seats in the midterms, and wants the <b>maps</b> on his side. He asked several states for new districts and threatened to back primary challengers against lawmakers who refused. The 2026 result is mixed: according to Votebeat, the new maps helped his camp in Texas and Florida, but <b>backfired on it</b> in North Carolina.',
              'en': 'Donald Trump pushed several states to redraw their maps mid-decade to protect his party’s House majority.'},
}

TEXTE['fr']['hauteur_idees'] = 619
TEXTE['en']['hauteur_idees'] = 593
TEXTE['fr']['ligne'] = 'États-Unis · Fiche 14 · à lire en 10 minutes'
TEXTE['en']['ligne'] = 'United States · Fiche 14 · 10-minute read'
TEXTE['fr']['maj'] = '16 décembre 2026'
TEXTE['en']['maj'] = '16 December 2026'
FICHE['images'].update({
    'p_douglass': 'images/esclavage-portrait-douglass.webp', 'p_roberts': 'images/cour-portrait-roberts.webp',
    'p_ginsburg': 'images/vote-portrait-ginsburg.webp', 'p_gerry': 'images/vote-portrait-gerry.webp',
    'p_trump': 'images/pres-portrait-trump.webp',
})
