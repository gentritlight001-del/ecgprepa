"""Fiche express États-Unis n° 22 : Les droits civiques (décembre 2026).

Faite à la demande du propriétaire (« on en est à la fiche 22 »), le 8 décembre 2026, et mise en ligne directement comme les
fiches 03 à 21. Périmètre : le mouvement lui-même (qui le fait, sa stratégie, son langage, sa division, ses limites) et son
héritage. Ne reprend rien de la fiche 03 (Brown, Emmett Till, Rosa Parks et Montgomery, Selma, Voting Rights Act, signature
du Civil Rights Act, Louisiana v. Callais, Rankin County et ses écoles), ni de la fiche 17 (Fair Housing Act du 11 avril
1968), ni de la fiche 11 (fin de la discrimination positive à l'université en 2023), ni de la fiche 14 (droit de vote).

Faits vérifiés le 8 décembre 2026 (recherche web ; loc.gov et commons.wikimedia.org refusent les requêtes de la session, les
images ont été prises sur tile.loc.gov) :
- King, Lettre de la prison de Birmingham, 16 avril 1963 : « Injustice anywhere is a threat to justice everywhere. »
- Greensboro, 1er février 1960 : Ezell Blair Jr., Franklin McCain, Joseph McNeil et David Richmond (A&T) au comptoir du
  Woolworth ; fin février, sit-in dans plus de 30 lieux de 7 États ; SNCC fondé à Raleigh du 15 au 17 avril 1960.
- Croisade des enfants de Birmingham, à partir du 2 mai 1963 (chiens et lances à incendie de Bull Connor) ; discours télévisé
  de Kennedy le 11 juin 1963 (« We are confronted primarily with a moral issue »), qui annonce la loi.
- Marche sur Washington, 28 août 1963 : environ 250 000 personnes ; « promissory note to which every American was to fall
  heir », « a bad check which has come back marked “insufficient funds” » (texte de Yale, Avalon Project).
- « Black Power » : Stokely Carmichael, Greenwood (Mississippi), 16 juin 1966, pendant la marche contre la peur.
- Rapport Kerner, 29 février 1968 : « two societies, one black, one white, separate and unequal ».
- Assassinat de King à Memphis le 4 avril 1968 ; émeutes dans plus de 100 villes, 43 morts.
- Église baptiste de la 16e Rue, Birmingham, 15 septembre 1963 : quatre fillettes tuées par une bombe du Klan.
- Loi du jour férié Martin Luther King signée par Reagan le 2 novembre 1983 ; premier jour férié le 20 janvier 1986.
- Décret 14173 du 21 janvier 2025 : abroge le décret 11246 du 24 septembre 1965 (discrimination positive des entreprises
  sous contrat fédéral).
- Gallup : King jugé favorablement par 33 % des Américains en août 1966 (63 % défavorablement), 94 % en août 2011.
- Joint Center (repris par le Census Bureau, 2013) : 1 469 élus noirs en 1970, environ 10 500 en 2011.
- Census Bureau : pauvreté des Noirs 55,1 % en 1959 ; 17,3 % en 2025 (18,4 % en 2024), 2,2 fois le taux des Blancs non
  hispaniques (rapport de septembre 2026, repris par JBHE).
- Fed, Survey of Consumer Finances 2022 : patrimoine médian 285 000 $ (Blancs) et 44 900 $ (Noirs), environ six fois moins.
  (L'analyse de Pew du 24 novembre 2026 sur 2025 a été retirée par Pew « pending further review » : pas utilisée.)
- AP, 7 décembre 2026 : le ministère de la Justice ne trouve pas de violation « en cours » au bureau du shérif du comté de
  Rankin, dont des adjoints (« Goon Squad ») avaient torturé deux Noirs (condamnés en mars 2024).
- NPR, 5 novembre 2026 : démission de Harmeet Dhillon ; environ 300 juristes de carrière poussés au départ.
- Ministère de la Justice, 9 décembre 2025 : règle finale qui supprime la responsabilité pour « impact disparate » (Titre VI).
- Photos (domaine public, collection U.S. News & World Report, Bibliothèque du Congrès) : Leffler, marche sur Washington,
  28 août 1963 (ppmsca 03128) ; Leffler, Fannie Lou Hamer, 22 août 1964 (ppmsc 01267) ; Leffler, Bayard Rustin,
  27 août 1963 (ppmsc 01272, date donnée par Britannica) ; Trikosko, King et Malcolm X, 26 mars 1964 (LC-USZ6-1847) ;
  Leffler, Washington, 8 avril 1968 (ppmsca 04301). Foule de la marche : Archives nationales (image de l'ancien chapitre).
- Vidéo : WLBT 3 (NBC, Jackson), oEmbed vérifié.
De mémoire (non revérifié en ligne) : Freedom Rides partis de Washington le 4 mai 1961, bus incendié à Anniston le 14 mai ;
Malcolm X assassiné le 21 février 1965 ; King venu à Memphis soutenir la grève des éboueurs noirs ; Hamer métayère, battue en
prison en 1963 et témoin à la convention démocrate d'Atlantic City.
"""

FICHE = {
    'slug': 'les-droits-civiques',
    'surligne': 'rgba(180,90,40,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Les droits civiques',
             'titre_fr': 'Les droits civiques · Civilisation anglophone',
             'titre_en': 'The civil rights movement · Civilisation anglophone',
             'description': ('Fiche express sur le mouvement des droits civiques : les anonymes qui le font, la stratégie de la '
                             'non-violence, la marche sur Washington, le Black Power et les limites de l’égalité des droits. '
                             'En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '62% 50%'},
    'idees': [
        {'img': 'hamer', 'cadre': '50% 30%'},
        {'img': 'rustin', 'cadre': '50% 35%'},
        {'img': 'marche', 'cadre': '50% 50%'},
        {'img': 'kingx', 'cadre': '50% 40%'},
        {'img': 'emeutes', 'cadre': '50% 50%'},
    ],
    'images': {
        'heros': 'images/droits-heros.webp',
        'hamer': 'images/droits-hamer.webp',
        'rustin': 'images/droits-rustin.webp',
        'marche': 'images/droits-civiques-washington.webp',
        'kingx': 'images/droits-king-malcolm-x.webp',
        'emeutes': 'images/droits-washington-1968.webp',
        'article': '../../../../actualites/en/images/trump-birthright-citizenship-2026.webp',
    },
    'mots': [
        ('the civil rights movement', 'le mouvement des droits civiques'),
        ('an activist', 'un militant'),
        ('a sit-in', 'un sit-in'),
        ('nonviolence', 'la non-violence'),
        ('civil disobedience', 'la désobéissance civile'),
        ('integration', 'l’intégration'),
        ('Black Power', 'le pouvoir noir'),
        ('a riot', 'une émeute'),
        ('affirmative action', 'la discrimination positive'),
        ('the racial wealth gap', 'l’écart de patrimoine entre Blancs et Noirs'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/trump-birthright-citizenship-2026.html',
        'img': 'article',
        'alt': 'Une manifestante brandit une pancarte « Birthright Citizenship » devant la Cour suprême',
        'meta': 'États-Unis · août 2026',
        'titre': 'Citoyenneté par naissance : Trump signe de nouvelles mesures pour restreindre le birthright citizenship',
    },
    'sources': [
        {'org': 'Associated Press', 'fond': '#fdeaea', 'coul': '#b0262c',
         'liens': [('https://abcnews.go.com/US/wireStory/doj-finds-ongoing-civil-rights-violations-sheriffs-department-138734003',
                    'AP : DOJ finds no ongoing violations in Rankin County'),
                   ('https://youtu.be/pTsfIRIY6YQ', '▶ WLBT : DOJ closes the Rankin County investigation')]},
        {'org': 'NPR', 'fond': '#e6edf9', 'coul': '#1f4e96',
         'liens': [('https://www.kuow.org/npr-news/2026-11-05/head-of-justice-department-office-on-civil-rights-resigns',
                    'NPR : Head of the Civil Rights Division resigns')]},
        {'org': 'Justice Department', 'fond': '#efe8f7', 'coul': '#5b3a8f',
         'liens': [('https://www.justice.gov/opa/pr/department-justice-rule-restores-equal-protection-all-civil-rights-enforcement',
                    'DOJ : Title VI rule ends disparate-impact liability')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 22 · à lire en 5 minutes',
        'maj': '8 décembre 2026',
        'titre_h1': 'Les droits civiques',
        'intro': ('Dans les années 1950 et 1960, des Américains noirs, rejoints par des Blancs, se battent pour obtenir ce que '
                  'la Constitution leur promet déjà : l’<strong>égalité des droits</strong>. Boycotts, sit-in, marches : le '
                  'mouvement change les lois et l’image du pays. Mais il laisse une question qui divise encore : l’égalité '
                  'devant la loi suffit-elle à faire l’<strong>égalité réelle</strong> ?'),
        'citation': '« L’injustice, où qu’elle soit, menace la justice <span style="white-space:nowrap">partout. »</span>',
        'citation_src': ('Martin Luther King, Lettre de la prison de Birmingham, 16 avril 1963 '
                         '(« Injustice anywhere is a threat to justice everywhere », traduit)'),
        'heros_alt': 'Des manifestantes défilent dans une avenue sous des pancartes « We demand equal rights now » et « We march for integrated schools now »',
        'heros_legende': ('Washington, 28 août 1963 : à la marche sur Washington, des manifestantes défilent sous des pancartes '
                          'qui réclament l’égalité des droits, des écoles intégrées et des logements décents.'),
        'heros_credit': 'Photo : Warren K. Leffler / U.S. News & World Report, Bibliothèque du Congrès, domaine public',
        'idees': [
            {'annee': '1960', 'repere': '1er févr. · Le sit-in de Greensboro',
             'titre': 'Le mouvement n’est pas l’œuvre d’un seul homme : ce sont des milliers d’anonymes qui le font.',
             'texte': ('Quatre étudiants noirs s’assoient au comptoir d’un magasin réservé aux Blancs : en un mois, les '
                       '<strong>sit-in</strong> gagnent sept États. Étudiants, pasteurs, <strong>métayères</strong> comme '
                       'Fannie Lou Hamer organisent, défilent et vont en prison.'),
             'legende': ('Atlantic City, 22 août 1964 : Fannie Lou Hamer, métayère du Mississippi devenue militante, à la '
                         'convention démocrate, où elle raconte les coups reçus pour avoir défendu le droit de vote.'),
             'credit': 'Photo : Warren K. Leffler / U.S. News & World Report, Bibliothèque du Congrès, domaine public'},
            {'annee': '1963', 'repere': '2 mai · La croisade des enfants',
             'titre': 'La non-violence n’est pas de la passivité : c’est une stratégie pour forcer Washington à agir.',
             'texte': ('À Birmingham, des centaines d’enfants défilent ; la police lâche sur eux des <strong>chiens</strong> '
                       'et des <strong>lances à incendie</strong>. Les images choquent le monde. Le 11 juin, Kennedy parle '
                       'à la télévision d’une question <strong>morale</strong> et annonce une loi.'),
             'legende': ('Washington, 27 août 1963 : Bayard Rustin, disciple de Gandhi et conseiller de King, la veille de la '
                         'marche qu’il a organisée.'),
             'credit': 'Photo : Warren K. Leffler / U.S. News & World Report, Bibliothèque du Congrès, domaine public'},
            {'annee': '1963', 'repere': '28 août · La marche sur Washington',
             'titre': 'Le mouvement ne rejette pas l’Amérique : il exige qu’elle tienne ses propres promesses.',
             'texte': ('Devant <strong>250 000</strong> personnes, King compare la Déclaration d’indépendance à une promesse '
                       'de paiement : l’Amérique a remis aux Noirs un <strong>chèque sans provision</strong>. L’égalité '
                       'n’est pas une idée nouvelle, c’est une <strong>dette</strong> de la nation.'),
             'legende': ('Washington, 28 août 1963 : la foule de la marche pour l’emploi et la liberté, le long du bassin, du '
                         'Lincoln Memorial au Washington Monument.'),
             'credit': 'Photo : Archives nationales des États-Unis, domaine public'},
            {'annee': '1966', 'repere': '16 juin · « Black Power »',
             'titre': 'Après les grandes lois, le mouvement se divise : s’intégrer ou s’affirmer.',
             'texte': ('King veut l’<strong>intégration</strong> par la non-violence. Malcolm X, assassiné en 1965, prônait '
                       'la fierté noire et l’autodéfense. En 1966, Stokely Carmichael lance le cri de « <strong>Black '
                       'Power</strong> » : les Noirs doivent contrôler eux-mêmes leurs quartiers et leur combat.'),
             'legende': ('Washington, 26 mars 1964 : Martin Luther King et Malcolm X au Capitole, pendant le débat du Sénat '
                         'sur la loi des droits civiques. C’est leur seule rencontre.'),
             'credit': 'Photo : Marion S. Trikosko / U.S. News & World Report, Bibliothèque du Congrès, domaine public'},
            {'annee': '1968', 'repere': '29 févr. · Le rapport Kerner',
             'titre': 'L’égalité devant la loi n’a pas fait l’égalité réelle : la pauvreté et les ghettos demeurent.',
             'texte': ('Après les émeutes de 1967, une commission conclut que le pays va vers « deux sociétés, l’une noire, '
                       'l’autre blanche, <strong>séparées et inégales</strong> ». King se tourne vers la '
                       '<strong>pauvreté</strong> : les droits sont acquis, l’emploi et le logement ne le sont pas.'),
             'legende': ('Washington, 8 avril 1968 : un soldat garde un carrefour devant des immeubles détruits, après les '
                         'émeutes qui suivent l’assassinat de King.'),
             'credit': 'Photo : Warren K. Leffler / U.S. News & World Report, Bibliothèque du Congrès, domaine public'},
        ],
        'chiffres': [
            {'etiquette': 'Américains qui ont une bonne opinion de King', 'grand': '94 %',
             'barres': [('1966', '33 %', 33, 'e'), ('2011', '94 %', 94, 'r')],
             'texte': ('De son vivant, King <strong>divise</strong> : deux Américains sur trois le jugent mal en 1966. Il est '
                       'devenu un <strong>héros national</strong>.')},
            {'etiquette': 'Élus noirs aux États-Unis', 'grand': '× 7',
             'barres': [('1970', '1 469', 1469, 'e'), ('2011', '10 500', 10500, 'r')],
             'texte': ('Maires, conseillers, shérifs, parlementaires : le droit de vote retrouvé devient un vrai '
                       '<strong>pouvoir politique</strong>.')},
            {'etiquette': 'Taux de pauvreté des Noirs', 'grand': '17,3 %',
             'barres': [('1959', '55,1 %', 55.1, 'e'), ('2025', '17,3 %', 17.3, 'r')],
             'texte': ('Un recul <strong>spectaculaire</strong>, mais le taux reste plus de <strong>deux fois</strong> '
                       'celui des Blancs non hispaniques.')},
            {'etiquette': 'Patrimoine médian d’une famille, 2022', 'grand': '× 6',
             'barres': [('Blancs', '285 000 $', 285000, 'r'), ('Noirs', '44 900 $', 44900, 'e')],
             'texte': ('Le patrimoine se <strong>transmet</strong> : l’écart garde la trace des <strong>discriminations</strong> '
                       'passées, dans le logement et le crédit.')},
        ],
        'dates_s': 'la plus récente en premier : le combat avance-t-il ou recule-t-il ?',
        'sens': {'v': '▲ Le combat avance', 'r': '▼ Le combat est attaqué'},
        'dates': [
            {'date': '21 janv. 2025', 'sens': 'r', 'titre': 'Fin de la discrimination positive fédérale',
             'texte': ('Donald Trump abroge le décret de 1965 qui obligeait les entreprises travaillant pour l’État à '
                       'prévoir l’embauche de <strong>minorités</strong> : il y voit une <strong>discrimination</strong>.')},
            {'date': '2 nov. 1983', 'sens': 'v', 'titre': 'Un jour férié pour King',
             'texte': ('Ronald Reagan signe la loi qui fait du troisième lundi de janvier un <strong>jour férié</strong> '
                       'national en l’honneur de King, célébré pour la première fois en <strong>1986</strong>.')},
            {'date': '4 avr. 1968', 'sens': 'r', 'titre': 'King assassiné à Memphis',
             'texte': ('Venu soutenir la grève des <strong>éboueurs</strong> noirs, il est tué sur le balcon de son motel. '
                       'Des émeutes éclatent dans plus de <strong>cent villes</strong>.')},
            {'date': '15 sept. 1963', 'sens': 'r', 'titre': 'Quatre fillettes tuées à Birmingham',
             'texte': ('Une bombe du <strong>Ku Klux Klan</strong> explose sous l’église baptiste de la 16e Rue, un dimanche '
                       'matin, pendant le <strong>catéchisme</strong>.')},
            {'date': '4 mai 1961', 'sens': 'v', 'titre': 'Les Freedom Rides',
             'texte': ('Des militants noirs et blancs prennent <strong>ensemble</strong> des bus vers le Sud pour défier la '
                       'ségrégation des gares. En Alabama, un bus est <strong>incendié</strong>.')},
        ],
        'article_resume': ('Saisie par l’<strong>ACLU</strong> et des associations de défense des droits civiques, la Cour '
                           'suprême juge le 30 juin 2026, par 6 voix contre 3, que le décret de Trump contre le '
                           '<strong>droit du sol</strong> est inconstitutionnel.'),
        'sources': [
            {'date': '7 déc. 2026',
             'texte': ('Le ministère de la Justice ne trouve pas de violation <strong>en cours</strong> chez le shérif du '
                       'comté de Rankin, dont des adjoints avaient <strong>torturé</strong> deux Noirs.')},
            {'date': '5 nov. 2026',
             'texte': ('La cheffe de la division des <strong>droits civiques</strong> du ministère de la Justice démissionne, '
                       'après le départ d’environ <strong>300 juristes</strong> de carrière.')},
            {'date': '9 déc. 2025',
             'texte': ('Le ministère ne poursuit plus la discrimination <strong>indirecte</strong> : seule la discrimination '
                       '<strong>intentionnelle</strong> compte au titre de la loi de 1964.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 22 · 5-minute read',
        'maj': '8 December 2026',
        'titre_h1': 'The civil rights movement',
        'h1_taille': 60,
        'intro': ('In the 1950s and 1960s, Black Americans, joined by white allies, fought for what the Constitution already '
                  'promised them: <strong>equal rights</strong>. Boycotts, sit-ins, marches: the movement changed the laws '
                  'and the image of the country. But it left a question that still divides: is equality before the law '
                  'enough to bring <strong>real equality</strong>?'),
        'citation': '“Injustice anywhere is a threat to justice <span style="white-space:nowrap">everywhere.”</span>',
        'citation_src': 'Martin Luther King, Letter from Birmingham Jail, 16 April 1963',
        'heros_alt': 'Women march down an avenue under placards reading “We demand equal rights now” and “We march for integrated schools now”',
        'heros_legende': ('Washington, 28 August 1963: at the March on Washington, women march under placards demanding equal '
                          'rights, integrated schools and decent housing.'),
        'heros_credit': 'Photo: Warren K. Leffler / U.S. News & World Report, Library of Congress, public domain',
        'idees': [
            {'annee': '1960', 'repere': '1 Feb · The Greensboro sit-in',
             'titre': 'The movement was not the work of one man: thousands of ordinary people made it.',
             'texte': ('Four Black students sit down at a whites-only lunch counter: within a month, <strong>sit-ins</strong> '
                       'spread to seven states. Students, preachers and <strong>sharecroppers</strong> like Fannie Lou Hamer '
                       'organize, march and go to jail.'),
             'legende': ('Atlantic City, 22 August 1964: Fannie Lou Hamer, a Mississippi sharecropper turned activist, at the '
                         'Democratic convention, where she describes being beaten for defending the right to vote.'),
             'credit': 'Photo: Warren K. Leffler / U.S. News & World Report, Library of Congress, public domain'},
            {'annee': '1963', 'repere': '2 May · The Children’s Crusade',
             'titre': 'Nonviolence is not passivity: it is a strategy to force Washington to act.',
             'texte': ('In Birmingham, hundreds of children march; the police turn <strong>dogs</strong> and '
                       '<strong>fire hoses</strong> on them. The pictures shock the world. On 11 June, Kennedy calls it a '
                       '<strong>moral</strong> issue on television and announces a bill.'),
             'legende': ('Washington, 27 August 1963: Bayard Rustin, a disciple of Gandhi and an adviser to King, on the eve of '
                         'the march he organized.'),
             'credit': 'Photo: Warren K. Leffler / U.S. News & World Report, Library of Congress, public domain'},
            {'annee': '1963', 'repere': '28 Aug · The March on Washington',
             'titre': 'The movement does not reject America: it demands that America keep its own promises.',
             'texte': ('Before <strong>250,000</strong> people, King compares the Declaration of Independence to a promissory '
                       'note: America has given Black people a <strong>bad check</strong>. Equality is not a new idea, it is '
                       'a <strong>debt</strong> the nation owes.'),
             'legende': ('Washington, 28 August 1963: the crowd of the March for Jobs and Freedom, along the Reflecting Pool, '
                         'from the Lincoln Memorial to the Washington Monument.'),
             'credit': 'Photo: U.S. National Archives, public domain'},
            {'annee': '1966', 'repere': '16 June · “Black Power”',
             'titre': 'After the great laws, the movement splits: integrate or assert yourself.',
             'texte': ('King wants <strong>integration</strong> through nonviolence. Malcolm X, assassinated in 1965, preached '
                       'Black pride and self-defense. In 1966, Stokely Carmichael raises the cry of “<strong>Black '
                       'Power</strong>”: Black people must control their own neighborhoods and their own struggle.'),
             'legende': ('Washington, 26 March 1964: Martin Luther King and Malcolm X at the Capitol, during the Senate debate on '
                         'the civil rights bill. It was their only meeting.'),
             'credit': 'Photo: Marion S. Trikosko / U.S. News & World Report, Library of Congress, public domain'},
            {'annee': '1968', 'repere': '29 Feb · The Kerner Report',
             'titre': 'Equality before the law did not bring real equality: poverty and ghettos remained.',
             'texte': ('After the riots of 1967, a commission concludes that the nation is moving toward “two societies, one '
                       'black, one white, <strong>separate and unequal</strong>”. King turns to <strong>poverty</strong>: '
                       'rights have been won, jobs and housing have not.'),
             'legende': ('Washington, 8 April 1968: a soldier guards a street corner in front of destroyed buildings, after the '
                         'riots that followed King’s assassination.'),
             'credit': 'Photo: Warren K. Leffler / U.S. News & World Report, Library of Congress, public domain'},
        ],
        'chiffres': [
            {'etiquette': 'Americans with a favorable view of King', 'grand': '94%',
             'barres': [('1966', '33%', 33, 'e'), ('2011', '94%', 94, 'r')],
             'texte': ('In his lifetime, King <strong>divided</strong> the country: two Americans in three viewed him badly in '
                       '1966. He has become a <strong>national hero</strong>.')},
            {'etiquette': 'Black elected officials in the US', 'grand': '× 7',
             'barres': [('1970', '1,469', 1469, 'e'), ('2011', '10,500', 10500, 'r')],
             'texte': ('Mayors, councillors, sheriffs, lawmakers: the regained right to vote turned into real '
                       '<strong>political power</strong>.')},
            {'etiquette': 'Black poverty rate', 'grand': '17.3%',
             'barres': [('1959', '55.1%', 55.1, 'e'), ('2025', '17.3%', 17.3, 'r')],
             'texte': ('A <strong>dramatic</strong> fall, but the rate is still more than <strong>twice</strong> that of '
                       'non-Hispanic white Americans.')},
            {'etiquette': 'Median family wealth, 2022', 'grand': '× 6',
             'barres': [('White', '$285,000', 285000, 'r'), ('Black', '$44,900', 44900, 'e')],
             'texte': ('Wealth is <strong>passed down</strong>: the gap still bears the mark of past '
                       '<strong>discrimination</strong> in housing and credit.')},
        ],
        'dates_s': 'most recent first: is the struggle moving forward or back?',
        'sens': {'v': '▲ The struggle advances', 'r': '▼ The struggle under attack'},
        'dates': [
            {'date': '21 Jan 2025', 'sens': 'r', 'titre': 'Federal affirmative action ends',
             'texte': ('Donald Trump revokes the 1965 order that required firms working for the government to plan the hiring '
                       'of <strong>minorities</strong>: he sees it as <strong>discrimination</strong>.')},
            {'date': '2 Nov 1983', 'sens': 'v', 'titre': 'A national holiday for King',
             'texte': ('Ronald Reagan signs the law making the third Monday in January a national <strong>holiday</strong> in '
                       'King’s honor, first observed in <strong>1986</strong>.')},
            {'date': '4 Apr 1968', 'sens': 'r', 'titre': 'King assassinated in Memphis',
             'texte': ('In town to support striking Black <strong>sanitation workers</strong>, he is shot on his motel '
                       'balcony. Riots break out in more than <strong>100 cities</strong>.')},
            {'date': '15 Sept 1963', 'sens': 'r', 'titre': 'Four girls killed in Birmingham',
             'texte': ('A <strong>Ku Klux Klan</strong> bomb explodes under the 16th Street Baptist Church on a Sunday morning, '
                       'during <strong>Sunday school</strong>.')},
            {'date': '4 May 1961', 'sens': 'v', 'titre': 'The Freedom Rides',
             'texte': ('Black and white activists ride buses <strong>together</strong> into the South to challenge segregated '
                       'bus stations. In Alabama, a bus is <strong>firebombed</strong>.')},
        ],
        'article_resume': ('In a case brought by the <strong>ACLU</strong> and civil rights groups, the Supreme Court rules on '
                           '30 June 2026, by 6 votes to 3, that Trump’s order against <strong>birthright citizenship</strong> '
                           'is unconstitutional.'),
        'sources': [
            {'date': '7 Dec 2026',
             'texte': ('The Justice Department finds no <strong>ongoing</strong> violations at the Rankin County sheriff’s '
                       'office, whose deputies had <strong>tortured</strong> two Black men.')},
            {'date': '5 Nov 2026',
             'texte': ('The head of the Justice Department’s <strong>Civil Rights</strong> Division resigns, after some '
                       '<strong>300 career lawyers</strong> left.')},
            {'date': '9 Dec 2025',
             'texte': ('The department stops pursuing <strong>unintentional</strong> discrimination: only '
                       '<strong>intentional</strong> discrimination counts under the 1964 law.')},
        ],
    },
}
