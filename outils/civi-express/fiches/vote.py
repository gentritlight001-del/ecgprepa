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
"""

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
