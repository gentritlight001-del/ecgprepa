"""Fiche express États-Unis n° 33 : la guerre culturelle (décembre 2026).

Faite à la demande du propriétaire (« fiche 33 »), le 10 décembre 2026, et mise en ligne directement comme les fiches 03 à 32.
Périmètre : la guerre culturelle comme conflit de valeurs, le récit national et l'enseignement de la race, le mot « woke »,
les livres retirés des écoles et le « droit des parents », les entreprises prises entre deux camps (Bud Light, DEI), les
musées. Ne reprend pas la polarisation partisane (fiche 15), les monuments confédérés (fiche 02), les droits des personnes
trans (fiche 25), la religion et la prière à l'école (fiche 16), Harvard et les universités (fiche 32), ni la liberté
d'expression et le Premier amendement (fiche 34, à venir).

Faits vérifiés le 10 décembre 2026 (recherche web, pages lues) :
- Pat Buchanan, convention républicaine de Houston, 17 août 1992 : « There is a religious war going on in this country. It
  is a cultural war, as critical to the kind of nation we shall be as was the Cold War itself, for this war is for the soul
  of America. » (texte lu sur Voices of Democracy, université du Maryland ; citation coupée par […]).
- PEN America, livres retirés des écoles par année scolaire : 2 532 (2021-2022), 3 362, 10 046, 6 870 (2024-2025), puis
  11 982 retraits et 7 370 titres en 2025-2026, un record mené par le Texas (loi SB 13) et la Floride (NBC News, 5 oct. 2026).
- Stop WOKE Act signé par Ron DeSantis le 22 avril 2022 ; suspendu pour les universités le 17 novembre 2022 ; dispositions
  sur l'enseignement supérieur annulées par un juge fédéral le 7 juillet 2026 (WUSF).
- Education Week : au moins 18 États ont adopté une loi ou une règle limitant l'enseignement de la race (mars 2025) ;
  44 États ont présenté des textes ou pris des mesures entre janvier 2021 et juin 2026.
- Ipsos pour USA Today, 3-5 mars 2023 : « woke » veut dire « être informé des injustices sociales » pour 56 %, « surveiller
  le langage des autres » pour 39 % ; une insulte pour 40 %, un compliment pour 32 % ; une insulte pour 60 % des républicains.
- Conference Board, 2025 : usage du sigle « DEI » dans les rapports des entreprises du S&P 500 en baisse de 68 % sur un an ;
  11 % l'ont retiré complètement.
- Bud Light : vidéo Instagram de Dylan Mulvaney le 1er avril 2023 ; ventes en baisse d'environ un quart sur un an au
  printemps 2023 ; Modelo devient la bière la plus vendue du pays en mai 2023.
- Dr. Seuss Enterprises cesse de publier six livres le 2 mars 2021.
- Le Smithsonian annule l'exposition sur l'Enola Gay le 30 janvier 1995 (archives du Smithsonian).
- Décret 14253 « Restoring Truth and Sanity to American History », 27 mars 2025.
- NPR, 8 septembre 2026 : Lonnie Bunch quitte la direction du Smithsonian à la fin de l'année (il dit que les critiques du
  président n'ont pas pesé sur sa décision) ; en août 2025, Trump demande un examen de huit musées du Smithsonian, priés de
  « célébrer l'exceptionnalisme américain » ; en juillet 2026, un rapport du gouvernement accuse le National Museum of
  American History d'« activisme politique extrême ».
- Moms for Liberty fondée en Floride début 2021 (constituée le 1er janvier 2021 selon Wikipédia, décembre 2020 selon une autre
  source).
De mémoire (non revérifié en ligne) : le projet 1619 du New York Times Magazine (août 2019) ; la commission 1776 de Trump et
sa dissolution par Biden le 20 janvier 2021 ; l'origine de « stay woke » dans l'anglais afro-américain ; la statue de Lee
retirée à Richmond le 8 septembre 2021 (date de la légende de Commons) ; la semaine des livres interdits (fin septembre).
Photos (Wikimedia Commons) : socle de la statue de Lee, Richmond, 8 septembre 2021 (Drelegacy, CC0) ; Pat Buchanan au
Capitole de Tallahassee, 1992 (Donn Dughi, State Archives of Florida, domaine public) ; réunion du conseil scolaire
d'Alamance-Burlington, 23 août 2021 (Anthony Crider, CC BY 2.0) ; Ron DeSantis à Des Moines, 10 janvier 2024 (Gage Skidmore,
CC BY-SA 2.0) ; table de livres interdits à la bibliothèque Hackley de Muskegon, 22 septembre 2014 (Charles Hackey, CC BY 2.0) ;
canette de Bud Light, 2 juin 2024 (Sarah Stierch, CC BY 4.0).
"""

REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py guerreculturelle "
              "(ne pas régénérer l'ancienne version).")

FICHE = {
    'slug': 'la-guerre-culturelle',
    'surligne': 'rgba(235,80,40,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Guerre culturelle',
             'titre_fr': 'La guerre culturelle · Civilisation anglophone',
             'titre_en': 'The culture war · Civilisation anglophone',
             'description': ('Fiche express sur la guerre culturelle aux États-Unis : bataille des valeurs, récit national, '
                             'mot « woke », livres retirés des écoles, entreprises et musées pris entre deux camps. En '
                             'anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 45%'},
    'idees': [
        {'img': 'buchanan', 'cadre': '55% 40%'},
        {'img': 'conseil', 'cadre': '30% 40%'},
        {'img': 'desantis', 'cadre': '40% 40%'},
        {'img': 'livres', 'cadre': '50% 55%'},
        {'img': 'budlight', 'cadre': '70% 55%'},
    ],
    'images': {
        'heros': 'images/culture-heros.webp',
        'buchanan': 'images/culture-buchanan.webp',
        'conseil': 'images/culture-conseil.webp',
        'desantis': 'images/culture-desantis.webp',
        'livres': 'images/culture-livres.webp',
        'budlight': 'images/culture-budlight.webp',
        'article': '../../../../actualites/en/images/pen-america-censorship.webp',
    },
    'mots': [
        ('the culture war', 'la guerre culturelle'),
        ('woke', 'éveillé aux injustices (devenu une insulte à droite)'),
        ('cancel culture', 'la culture de l’annulation'),
        ('a book ban', 'le retrait d’un livre'),
        ('critical race theory', 'la théorie critique de la race'),
        ('parental rights', 'les droits des parents'),
        ('a school board', 'un conseil scolaire élu'),
        ('DEI (diversity, equity and inclusion)', 'les politiques de diversité'),
        ('political correctness', 'le politiquement correct'),
        ('a backlash', 'un retour de bâton'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/pen-america-censorship-2026.html',
        'img': 'article',
        'alt': 'Illustration : une main lève un livre barré d’un signe d’interdiction, entre deux bibliothèques sur fond de flammes',
        'meta': 'États-Unis · avril 2026',
        'titre': ('PEN America face à la censure : quand la liberté d’expression devient un champ de bataille '
                  'politique'),
    },
    'sources': [
        {'org': 'NBC News', 'fond': '#efe8f6', 'coul': '#5b3a8c',
         'liens': [('https://www.nbcnews.com/news/us-news/florida-texas-lead-record-12000-school-book-bans-pen-america-report-fi-rcna601684',
                    'NBC News : a record 12,000 school book bans')]},
        {'org': 'NPR', 'fond': '#f6e8e8', 'coul': '#9b2226',
         'liens': [('https://www.npr.org/2026/09/08/nx-s1-5961323/smithsonian-chief-lonnie-bunch-resigns',
                    'NPR : Smithsonian chief Lonnie Bunch steps down')]},
        {'org': 'WUSF', 'fond': '#e6f3ef', 'coul': '#1f6b4a',
         'liens': [('https://www.wusf.org/education/2026-07-07/federal-judge-strikes-down-floridas-stop-woke-act',
                    'WUSF : judge strikes down the Stop WOKE Act')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 33 · à lire en 5 minutes',
        'maj': '10 décembre 2026',
        'titre_h1': 'La guerre culturelle',
        'h1_taille': 68,
        'intro': ('La « guerre culturelle » oppose, depuis les années 1960, deux visions de l’Amérique : l’une attachée à '
                  'la <strong>religion</strong>, à la famille et à la fierté nationale, l’autre aux <strong>droits des '
                  'minorités</strong> et à un regard critique sur le passé. On s’y bat pour des symboles : un livre, un mot, '
                  'un musée, une bière. L’enjeu n’est pas l’argent mais l’<strong>identité du pays</strong>, et chaque camp '
                  'croit défendre la nation contre l’autre.'),
        'citation': ('« Il y a une guerre de religion dans ce pays. C’est une guerre culturelle […] pour l’âme de '
                     'l’<span style="white-space:nowrap">Amérique. »</span>'),
        'citation_src': 'Pat Buchanan, discours à la convention républicaine de Houston, 17 août 1992 (traduit)',
        'heros_alt': ('Le socle d’une statue, couvert de graffitis de toutes les couleurs (« BLM », « Love »), avec un homme '
                      'debout sur les marches'),
        'heros_legende': ('Richmond (Virginie), 8 septembre 2021 : le socle couvert de graffitis de la statue du général '
                          'confédéré Lee, le jour où elle est retirée.'),
        'heros_credit': 'Photo : Drelegacy, CC0, via Wikimedia Commons',
        'idees': [
            {'annee': '1992', 'repere': 'Les primaires · Buchanan défie Bush',
             'titre': 'La guerre culturelle se joue sur les valeurs plus que sur l’argent.',
             'texte': ('Avortement, prière, famille, race : depuis les années 1960, les Américains se divisent sur des '
                       '<strong>questions morales</strong>. En 1992, Buchanan affronte le président Bush au nom de ces '
                       'valeurs. Depuis, beaucoup d’ouvriers votent à droite pour des <strong>raisons morales</strong> '
                       'plus qu’<strong>économiques</strong>.'),
             'legende': ('Tallahassee (Floride), 1992 : Pat Buchanan serre des mains au Capitole de l’État, devant des '
                         'pancartes « Bush Quayle ».'),
             'credit': 'Photo : Donn Dughi, State Archives of Florida, domaine public'},
            {'annee': '2019', 'repere': 'Août · Le projet 1619',
             'titre': 'Le récit national est devenu un champ de bataille.',
             'texte': ('Faut-il raconter l’Amérique à partir de la liberté de 1776 ou de l’<strong>esclavage</strong>, '
                       'arrivé en 1619 ? Un grand journal choisit 1619 ; la droite y voit une histoire qui apprend à '
                       '<strong>avoir honte</strong> du pays. Des États républicains limitent ensuite la façon d’enseigner '
                       'la <strong>race</strong> à l’école.'),
             'legende': ('Caroline du Nord, 23 août 2021 : à une réunion du conseil scolaire d’Alamance-Burlington, un '
                         'opposant à la « théorie critique de la race » prend la parole.'),
             'credit': 'Photo : Anthony Crider, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2022', 'repere': '22 avril · Le Stop WOKE Act',
             'titre': '« Woke » est passé de l’éloge à l’insulte.',
             'texte': ('Né dans l’anglais des Noirs américains, « <strong>stay woke</strong> » voulait dire rester éveillé '
                       'face au racisme. La droite en a fait une <strong>arme</strong> contre l’antiracisme, le genre et la '
                       'diversité. En 2022, la Floride limite les cours sur la race au travail et à l’université ; les '
                       '<strong>tribunaux</strong> en annulent une grande partie.'),
             'legende': ('Des Moines (Iowa), 10 janvier 2024 : Ron DeSantis, gouverneur de Floride, après un débat des '
                         'primaires républicaines.'),
             'credit': 'Photo : Gage Skidmore, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2021', 'repere': 'Janvier · Moms for Liberty',
             'titre': 'Les bibliothèques scolaires sont la nouvelle ligne de front.',
             'texte': ('Nés de la colère contre les masques et les écoles fermées pendant le Covid, des groupes de parents '
                       'défendent les « <strong>droits des parents</strong> » à choisir ce que lisent leurs enfants. Ils '
                       'font retirer des livres sur la race ou la <strong>sexualité</strong>. Leurs adversaires parlent de '
                       '<strong>censure</strong>.'),
             'legende': ('Muskegon (Michigan), 22 septembre 2014 : à la bibliothèque Hackley, une table de livres souvent '
                         'interdits, entourée d’un ruban « Caution », pour la semaine des livres interdits.'),
             'credit': 'Photo : Charles Hackey, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2023', 'repere': 'Avril · Le boycott de Bud Light',
             'titre': 'Les entreprises, prises entre deux camps, reculent.',
             'texte': ('Une bière fait sa publicité avec une <strong>influenceuse transgenre</strong> : la droite la '
                       'boycotte, ses ventes chutent d’un quart et elle perd sa place de bière la plus vendue. Depuis le '
                       'retour de Trump, beaucoup d’entreprises effacent leurs programmes de <strong>diversité</strong>. '
                       'Le <strong>silence</strong> devient la stratégie la plus sûre.'),
             'legende': 'Juin 2024 : une canette de Bud Light, la bière visée par le boycott de 2023.',
             'credit': 'Photo : Sarah Stierch, CC BY 4.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Livres retirés des écoles, en milliers, par année scolaire', 'grand': '× 4,7',
             'barres': [('2021-2022', '2,5', 2532, 'e'), ('2025-2026', '12', 11982, 'r')],
             'texte': ('Un <strong>record</strong>, porté par de nouvelles <strong>lois d’État</strong> qui obligent les '
                       'écoles à retirer des livres.')},
            {'etiquette': 'Ce que « woke » veut dire, selon les Américains (2023)', 'grand': '56 %',
             'barres': [('Conscient des injustices', '56 %', 56, 'r'), ('Police du langage', '39 %', 39, 'e')],
             'texte': ('Mais <strong>40 %</strong> y voient une insulte, et <strong>six républicains sur dix</strong>.')},
            {'etiquette': 'États et enseignement de la race à l’école, depuis 2021', 'grand': '18',
             'barres': [('Textes présentés', '44', 44, 'e'), ('Lois votées', '18', 18, 'r')],
             'texte': ('Au moins 18 États interdisent les « <strong>concepts qui divisent</strong> » ; presque tous en '
                       'ont <strong>débattu</strong>.')},
            {'etiquette': 'Sigle « DEI » dans les rapports des 500 plus grandes entreprises, base 100 en 2024',
             'grand': '− 68 %',
             'barres': [('2024', '100', 100, 'e'), ('2025', '32', 32, 'r')],
             'texte': ('Plus d’<strong>une sur dix</strong> l’a effacé : souvent, on garde les programmes mais on '
                       '<strong>change les mots</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : qui marque le point ?',
        'sens': {'v': '▲ Le camp progressiste avance', 'r': '▼ Le camp conservateur riposte'},
        'dates': [
            {'date': 'août 2025', 'sens': 'r', 'titre': 'Huit musées nationaux examinés',
             'texte': ('Trump fait passer en revue huit musées du Smithsonian, priés de « célébrer '
                       'l’<strong>exceptionnalisme américain</strong> ».')},
            {'date': '27 mars 2025', 'sens': 'r', 'titre': 'Un décret sur l’histoire américaine',
             'texte': ('Il veut « restaurer la vérité » et retirer des lieux d’histoire publics les <strong>idéologies '
                       'qui divisent</strong>.')},
            {'date': '2 mars 2021', 'sens': 'v', 'titre': 'Six livres de Dr. Seuss retirés',
             'texte': ('La société qui gère son œuvre cesse de les publier pour leurs images <strong>racistes</strong> ; la '
                       'droite dénonce la « cancel culture ».')},
            {'date': '20 janv. 2021', 'sens': 'v', 'titre': 'Biden dissout la commission 1776',
             'texte': ('Créée par Trump pour une histoire « <strong>patriotique</strong> », elle disparaît dès le premier '
                       'jour du nouveau président.')},
            {'date': '30 janv. 1995', 'sens': 'r', 'titre': 'L’exposition sur Hiroshima annulée',
             'texte': ('Accusé de présenter les Américains en <strong>agresseurs</strong>, le Smithsonian renonce à son '
                       'exposition sur l’Enola Gay.')},
        ],
        'article_resume': ('Fondée en 1922, l’association d’écrivains <strong>PEN America</strong> recense depuis 2021 les '
                           'livres retirés des écoles et dénonce une <strong>censure</strong> qui gagne les universités.'),
        'sources': [
            {'date': '5 oct. 2026',
             'texte': ('Record de <strong>11 982</strong> retraits de livres en 2025-2026, menés par le Texas et la '
                       'Floride.')},
            {'date': '8 sept. 2026',
             'texte': ('Lonnie Bunch quitte le Smithsonian, dont un musée était accusé d’« <strong>activisme politique '
                       'extrême</strong> ».')},
            {'date': '7 juil. 2026',
             'texte': ('Un juge fédéral annule le <strong>Stop WOKE Act</strong> de Floride pour les universités.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 33 · 5-minute read',
        'maj': '10 December 2026',
        'titre_h1': 'The culture war',
        'h1_taille': 68,
        'intro': ('Since the 1960s, the “culture war” has pitted two visions of America against each other: one attached '
                  'to <strong>religion</strong>, family and national pride, the other to <strong>minority rights</strong> '
                  'and a critical look at the past. The fight is over symbols: a book, a word, a museum, a beer. What is '
                  'at stake is not money but the <strong>nation’s identity</strong>, and each side believes it is '
                  'defending the country against the other.'),
        'citation': ('“There is a religious war going on in this country. It is a cultural war […] for the soul of '
                     '<span style="white-space:nowrap">America.”</span>'),
        'citation_src': 'Pat Buchanan, speech to the Republican National Convention, Houston, 17 August 1992',
        'heros_alt': ('A statue pedestal covered in colourful graffiti (“BLM”, “Love”), with a man standing on the steps'),
        'heros_legende': ('Richmond, Virginia, 8 September 2021: the graffiti-covered pedestal of the statue of Confederate '
                          'general Lee, on the day it was taken down.'),
        'heros_credit': 'Photo: Drelegacy, CC0, via Wikimedia Commons',
        'idees': [
            {'annee': '1992', 'repere': 'The primaries · Buchanan takes on Bush',
             'titre': 'The culture war is fought over values more than money.',
             'texte': ('Abortion, prayer, family, race: since the 1960s, Americans have split over <strong>moral '
                       'issues</strong>. In 1992, Buchanan ran against President Bush in the name of those values. Since '
                       'then, many working-class voters have backed the right for <strong>moral</strong> rather than '
                       '<strong>economic</strong> reasons.'),
             'legende': ('Tallahassee, Florida, 1992: Pat Buchanan shakes hands at the State Capitol, in front of “Bush '
                         'Quayle” signs.'),
             'credit': 'Photo: Donn Dughi, State Archives of Florida, public domain'},
            {'annee': '2019', 'repere': 'August · The 1619 Project',
             'titre': 'The national story has become a battlefield.',
             'texte': ('Should America’s story start with the freedom of 1776 or with <strong>slavery</strong>, which '
                       'arrived in 1619? A major newspaper chose 1619; the right saw a history that teaches children to be '
                       '<strong>ashamed</strong> of their country. Republican states then limited how <strong>race</strong> '
                       'can be taught in school.'),
             'legende': ('North Carolina, 23 August 2021: at an Alamance-Burlington school board meeting, an opponent of '
                         '“critical race theory” speaks.'),
             'credit': 'Photo: Anthony Crider, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2022', 'repere': '22 April · The Stop WOKE Act',
             'titre': '“Woke” has gone from praise to insult.',
             'texte': ('Born in African American English, “<strong>stay woke</strong>” meant staying alert to racism. The '
                       'right turned it into a <strong>weapon</strong> against anti-racism, gender and diversity. In 2022, '
                       'Florida restricted teaching about race at work and at university; the <strong>courts</strong> struck '
                       'down much of it.'),
             'legende': ('Des Moines, Iowa, 10 January 2024: Florida governor Ron DeSantis after a Republican primary '
                         'debate.'),
             'credit': 'Photo: Gage Skidmore, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2021', 'repere': 'January · Moms for Liberty',
             'titre': 'School libraries are the new front line.',
             'texte': ('Born of anger over masks and closed schools during Covid, parents’ groups defend '
                       '“<strong>parental rights</strong>” to choose what their children read. They get books about race or '
                       '<strong>sexuality</strong> removed. Their opponents call it <strong>censorship</strong>.'),
             'legende': ('Muskegon, Michigan, 22 September 2014: at Hackley Public Library, a table of often-banned books '
                         'wrapped in “Caution” tape, for Banned Books Week.'),
             'credit': 'Photo: Charles Hackey, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2023', 'repere': 'April · The Bud Light boycott',
             'titre': 'Caught between two camps, companies back off.',
             'texte': ('A beer brand promoted itself with a <strong>transgender influencer</strong>: the right boycotted '
                       'it, sales fell by a quarter and it lost its place as the best-selling beer. Since Trump’s return, '
                       'many companies have dropped their <strong>diversity</strong> programmes. <strong>Silence</strong> '
                       'has become the safest strategy.'),
             'legende': 'June 2024: a can of Bud Light, the beer targeted by the 2023 boycott.',
             'credit': 'Photo: Sarah Stierch, CC BY 4.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Books removed from schools, in thousands, by school year', 'grand': '× 4.7',
             'barres': [('2021-2022', '2.5', 2532, 'e'), ('2025-2026', '12', 11982, 'r')],
             'texte': ('A <strong>record</strong>, driven by new <strong>state laws</strong> that force schools to pull '
                       'books.')},
            {'etiquette': 'What “woke” means, according to Americans (2023)', 'grand': '56%',
             'barres': [('Aware of injustice', '56%', 56, 'r'), ('Policing language', '39%', 39, 'e')],
             'texte': ('But <strong>40%</strong> see it as an insult, and <strong>six Republicans in ten</strong>.')},
            {'etiquette': 'States and teaching about race in school, since 2021', 'grand': '18',
             'barres': [('Bills introduced', '44', 44, 'e'), ('Laws passed', '18', 18, 'r')],
             'texte': ('At least 18 states ban “<strong>divisive concepts</strong>”; nearly all have <strong>debated</strong> '
                       'it.')},
            {'etiquette': 'The acronym “DEI” in the reports of the 500 largest companies, 2024 = 100', 'grand': '−68%',
             'barres': [('2024', '100', 100, 'e'), ('2025', '32', 32, 'r')],
             'texte': ('More than <strong>one in ten</strong> dropped it: often, the programmes stay but the '
                       '<strong>words change</strong>.')},
        ],
        'dates_s': 'most recent first: which side scores?',
        'sens': {'v': '▲ Progressives advance', 'r': '▼ Conservatives strike back'},
        'dates': [
            {'date': 'Aug. 2025', 'sens': 'r', 'titre': 'Eight national museums under review',
             'texte': ('Trump orders a review of eight Smithsonian museums, told to “celebrate <strong>American '
                       'exceptionalism</strong>”.')},
            {'date': '27 Mar. 2025', 'sens': 'r', 'titre': 'An executive order on American history',
             'texte': ('It aims to “restore truth” and remove <strong>divisive ideology</strong> from public history '
                       'sites.')},
            {'date': '2 Mar. 2021', 'sens': 'v', 'titre': 'Six Dr. Seuss books withdrawn',
             'texte': ('The company that runs his estate stops publishing them over <strong>racist</strong> images; the '
                       'right denounces “cancel culture”.')},
            {'date': '20 Jan. 2021', 'sens': 'v', 'titre': 'Biden dissolves the 1776 Commission',
             'texte': ('Set up by Trump for a “<strong>patriotic</strong>” history, it is scrapped on the new president’s '
                       'first day.')},
            {'date': '30 Jan. 1995', 'sens': 'r', 'titre': 'The Hiroshima exhibit cancelled',
             'texte': ('Accused of portraying Americans as <strong>aggressors</strong>, the Smithsonian drops its Enola Gay '
                       'exhibit.')},
        ],
        'article_resume': ('Founded in 1922, the writers’ group <strong>PEN America</strong> has tracked school book bans '
                           'since 2021 and denounces <strong>censorship</strong> spreading to universities.'),
        'sources': [
            {'date': '5 Oct. 2026',
             'texte': ('A record <strong>11,982</strong> book bans in 2025-2026, led by Texas and Florida.')},
            {'date': '8 Sept. 2026',
             'texte': ('Lonnie Bunch leaves the Smithsonian, one of whose museums was accused of “<strong>extreme political '
                       'activism</strong>”.')},
            {'date': '7 July 2026',
             'texte': ('A federal judge strikes down Florida’s <strong>Stop WOKE Act</strong> for universities.')},
        ],
    },
}
