"""Fiche express États-Unis n° 03 : La ségrégation (Jim Crow) (décembre 2026).

Faite à la demande du propriétaire (« fiche 03 à faire et à mettre en ligne »), le 6 décembre 2026.

Faits vérifiés le 6 décembre 2026 (recherche web) :
- Harlan, opinion dissidente, Plessy v. Ferguson, 18 mai 1896, arrêt rendu par 7 voix contre 1 :
  « Our Constitution is color-blind, and neither knows nor tolerates classes among citizens. »
- EJI, Lynching in America (3e éd., 2017) : 4 084 lynchages de terreur raciale dans 12 États du Sud (1877-1950),
  plus de 300 dans les autres États, soit plus de 4 400.
- Louisiane : 130 334 Noirs inscrits sur les listes en 1896, 5 320 en 1900, 1 342 en 1904 (constitution de 1898,
  clause du grand-père).
- Mississippi : 6,7 % des Noirs en âge de voter inscrits en mars 1965, 59,8 % en septembre 1967 (U.S. Commission on
  Civil Rights, repris par l'EPI).
- Grande Migration : environ 6 millions de Noirs quittent le Sud de 1910 à 1970 (Census Bureau) ; près de 90 % des
  Noirs vivent dans le Sud en 1910, un peu plus de la moitié en 1970 (rapport du recensement de 1970).
- Louisiana v. Callais, 29 avril 2026, 6 voix contre 3 (National Constitution Center).
- Rankin County (Mississippi) : ordre de déségrégation levé le 28 juillet 2026 par la juge Kristi Johnson, après près
  de 60 ans (Mississippi Today, 30 juillet 2026).
- NPR, 12 novembre 2026 : 60 élus noirs dans la nouvelle Chambre (membres sans droit de vote compris), contre 63.
De mémoire (histoire classique, non revérifiée en ligne) : compromis de 1877 et retrait des troupes fédérales, origine
du nom « Jim Crow », dates de Brown (17 mai 1954), Till (28 août 1955), Montgomery (1er décembre 1955), Selma
(7 mars 1965), Voting Rights Act (6 août 1965), Civil Rights Act (2 juillet 1964).
"""

FICHE = {
    'slug': 'la-segregation-jim-crow',
    'surligne': 'rgba(40,140,90,.22)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'La ségrégation (Jim Crow)',
             'titre_fr': 'La ségrégation (Jim Crow) · Civilisation anglophone',
             'titre_en': 'Segregation and Jim Crow · Civilisation anglophone',
             'description': ('Fiche express sur la ségrégation raciale aux États-Unis : naissance des lois Jim Crow, « séparés mais '
                             'égaux », vote confisqué, Grande Migration, fin de la ségrégation et ses traces. En anglais, avec une '
                             'version française.')},
    'heros': {'img': 'heros', 'cadre': '52% 50%'},
    'idees': [
        {'img': 'nast', 'cadre': '50% 50%'},
        {'img': 'cinema', 'cadre': '50% 45%'},
        {'img': 'wilmington', 'cadre': '50% 50%'},
        {'img': 'chicago', 'cadre': '50% 30%'},
        {'img': 'johnson', 'cadre': '50% 40%'},
    ],
    'images': {
        'heros': 'images/segregation-fontaine.webp',
        'nast': 'images/segregation-nast-1874.webp',
        'cinema': 'images/segregation-cinema.webp',
        'wilmington': 'images/segregation-wilmington.webp',
        'chicago': 'images/segregation-famille-arthur.webp',
        'johnson': 'images/segregation-civil-rights-act.webp',
        'article': '../../../../actualites/en/images/us-midterms-democrats-congress-2026.webp',
    },
    'mots': [
        ('segregation', 'la ségrégation'),
        ('“separate but equal”', '« séparés mais égaux »'),
        ('the Jim Crow laws', 'les lois Jim Crow'),
        ('white supremacy', 'la suprématie blanche'),
        ('a lynching', 'un lynchage'),
        ('to disenfranchise', 'priver du droit de vote'),
        ('a poll tax', 'une taxe électorale'),
        ('the Great Migration', 'la Grande Migration'),
        ('desegregation', 'la déségrégation'),
        ('de facto segregation', 'la ségrégation de fait'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/us-midterms-democrats-congress-2026.html',
        'img': 'article',
        'alt': 'Des isoloirs bleus et blancs marqués « Vote » devant un immense drapeau américain',
        'meta': 'États-Unis · novembre 2026',
        'titre': 'Midterms : les démocrates reprennent le Congrès et infligent un revers majeur à Trump',
    },
    'sources': [
        {'org': 'NPR', 'fond': '#efe8f7', 'coul': '#5b3a8f',
         'liens': [('https://www.wbur.org/npr/nx-s1-6029640/black-voter-turnout-congress-redistricting',
                    'NPR : A falling tally of Black members in the U.S. House'),
                   ('https://youtu.be/o-woZYW6slI', '▶ Channel 4 News : How Republicans just split the Black vote in Memphis')]},
        {'org': 'Mississippi Today', 'fond': '#e0f2ef', 'coul': '#16705f',
         'liens': [('https://mississippitoday.org/2026/07/30/rankin-county-school-desegregation/',
                    'Mississippi Today : Rankin County school desegregation order ends'),
                   ('https://youtu.be/BfXl854VOu8', '▶ WLBT : Rankin County desegregation order ends after nearly 60 years')]},
        {'org': 'Constitution Center', 'fond': '#e6edf9', 'coul': '#1f4e96',
         'liens': [('https://constitutioncenter.org/blog/the-supreme-courts-callais-decision-sets-new-framework-for-racial-gerrymandering',
                    'Constitution Center : The Callais decision and racial gerrymandering'),
                   ('https://youtu.be/X7t6VjxFlPE', '▶ PBS NewsHour : How the Louisiana decision weakens the Voting Rights Act')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 03 · à lire en 5 minutes',
        'maj': '6 décembre 2026',
        'titre_h1': 'La ségrégation<br>(Jim Crow)',
        'intro': ('De la fin des années <strong>1870</strong> au milieu des années <strong>1960</strong>, les États du Sud séparent '
                  'Noirs et Blancs partout : écoles, trains, hôpitaux, cimetières. Ce système, surnommé <strong>Jim Crow</strong>, '
                  'tient par la loi, par le <strong>vote confisqué</strong> et par la terreur. Le mouvement des droits civiques '
                  'l’abat, mais ses traces marquent encore <strong>les quartiers, les écoles et les urnes</strong>.'),
        'citation': '« Notre Constitution est aveugle à la <span style="white-space:nowrap">couleur. »</span>',
        'citation_src': ('John Marshall Harlan, seul juge opposé à l’arrêt Plessy contre Ferguson, Cour suprême, 18 mai 1896 '
                         '(« Our Constitution is color-blind », traduit)'),
        'heros_alt': 'Un garçon noir boit à une fontaine, sous un panneau « Colored » cloué à un arbre, devant un palais de justice',
        'heros_legende': ('Halifax (Caroline du Nord), avril 1938 : sur la pelouse du palais de justice, un garçon boit à la '
                          'fontaine réservée aux « gens de couleur ».'),
        'heros_credit': 'Photo : John Vachon, Bibliothèque du Congrès, domaine public',
        'idees': [
            {'annee': '1877', 'repere': 'La fin de la Reconstruction',
             'titre': 'La ségrégation n’hérite pas de l’esclavage : elle naît de l’abandon du Sud.',
             'texte': ('Après la guerre, les Noirs du Sud <strong>votent et sont élus</strong>. Mais en 1877, pour régler une élection '
                       'contestée, Washington retire ses troupes : les <strong>suprémacistes blancs</strong> reprennent le pouvoir et votent '
                       'des lois de séparation, dites « <strong>Jim Crow</strong> » d’après un personnage noir caricatural de spectacle.'),
             'legende': ('24 octobre 1874 : dans un dessin de Thomas Nast, un homme du Ku Klux Klan et un autre de la White League '
                         'se serrent la main au-dessus d’une famille noire, devant une école en feu et un pendu.'),
             'credit': 'Dessin : Thomas Nast, Harper’s Weekly, domaine public'},
            {'annee': '1896', 'repere': '18 mai · Plessy contre Ferguson',
             'titre': '« Séparés mais égaux » : la Cour suprême donne à la ségrégation sa caution.',
             'texte': ('En 1892, Homer Plessy est arrêté pour s’être assis dans un wagon <strong>réservé aux Blancs</strong> en Louisiane. '
                       'En 1896, la Cour suprême juge la séparation légale si les équipements sont « <strong>égaux</strong> ». '
                       'Ils ne le sont jamais : écoles, hôpitaux et transports des Noirs restent <strong>pauvres et délabrés</strong>.'),
             'legende': ('Belzoni (Mississippi), octobre 1939 : un homme monte l’escalier extérieur réservé aux Noirs pour entrer '
                         'dans un cinéma.'),
             'credit': 'Photo : Marion Post Wolcott, Bibliothèque du Congrès, domaine public'},
            {'annee': '1898', 'repere': '10 nov. · Wilmington',
             'titre': 'Sans droit de vote, les Noirs du Sud perdent tout moyen de se défendre.',
             'texte': ('Taxe électorale, <strong>test de lecture</strong>, clause du grand-père : les États du Sud rayent les Noirs des '
                       'listes sans jamais nommer la race. Privés de vote, ils n’ont <strong>ni élus, ni jurés, ni juges</strong> : '
                       'les lois de ségrégation sont écrites et appliquées <strong>sans eux</strong>.'),
             'legende': ('Wilmington (Caroline du Nord), 10 novembre 1898 : des hommes armés posent devant l’immeuble incendié du '
                         'Daily Record, le journal noir de la ville, le jour où une foule blanche renverse la mairie élue.'),
             'credit': 'Photo : auteur inconnu, domaine public'},
            {'annee': '1916', 'repere': 'Le départ vers le Nord',
             'titre': 'La terreur pousse des millions de Noirs vers le Nord, où la ségrégation les rattrape.',
             'texte': ('Les <strong>lynchages</strong>, souvent publics et jamais punis, font régner la peur. À partir de 1916, les usines '
                       'du Nord embauchent : c’est la <strong>Grande Migration</strong> vers Chicago, Detroit ou New York. Mais là, '
                       'la ségrégation est <strong>de fait</strong> : ghettos, logements et prêts refusés aux Noirs.'),
             'legende': ('Chicago, 30 août 1920 : la famille Arthur arrive à la gare de Polk Street, deux mois après le lynchage de '
                         'deux de ses fils à Paris (Texas).'),
             'credit': 'Photo : auteur inconnu, Chicago Defender, domaine public'},
            {'annee': '1964', 'repere': '2 juil. · Civil Rights Act',
             'titre': 'Il a fallu les juges, la rue et le Congrès pour abattre Jim Crow.',
             'texte': ('La Cour suprême interdit la <strong>ségrégation scolaire</strong> en 1954, mais le Sud résiste. Boycotts, sit-in '
                       'et marches <strong>non violentes</strong> forcent le Congrès à voter les lois de 1964 et 1965. La ségrégation '
                       'de droit disparaît, la <strong>ségrégation de fait</strong> survit dans les quartiers et les écoles.'),
             'legende': ('Washington, 2 juillet 1964 : le président Lyndon Johnson signe le Civil Rights Act à la Maison-Blanche, '
                         'Martin Luther King derrière lui.'),
             'credit': 'Photo : Cecil Stoughton, Maison-Blanche, domaine public'},
        ],
        'chiffres': [
            {'etiquette': 'Lynchages racistes de 1877 à 1950', 'grand': '4 400',
             'barres': [('12 États du Sud', '4 084', 4084, 'r'), ('Autres États', '300', 300, 'e')],
             'texte': ('En moyenne, <strong>un lynchage tous les six jours</strong> pendant plus de soixante-dix ans, presque toujours '
                       'dans le Sud et <strong>sans procès</strong> pour les meurtriers.')},
            {'etiquette': 'Noirs inscrits sur les listes en Louisiane', 'grand': '– 99 %',
             'barres': [('1896', '130 334', 130334, 'e'), ('1900', '5 320', 5320, 'c'), ('1904', '1 342', 1342, 'r')],
             'texte': ('La constitution de 1898 et sa <strong>clause du grand-père</strong> rayent presque tous les électeurs noirs '
                       'en <strong>huit ans</strong>.')},
            {'etiquette': 'Noirs partis du Sud de 1910 à 1970', 'grand': '6 millions',
             'barres': [('Noirs vivant dans le Sud, 1910', '9 sur 10', 90, 'e'), ('Noirs vivant dans le Sud, 1970', '1 sur 2', 52, 'r')],
             'texte': ('La <strong>Grande Migration</strong> change la carte du pays : la question noire devient aussi une question '
                       '<strong>urbaine</strong> et nationale.')},
            {'etiquette': 'Noirs inscrits pour voter au Mississippi', 'grand': '59,8 %',
             'barres': [('Mars 1965', '6,7 %', 6.7, 'e'), ('Septembre 1967', '59,8 %', 59.8, 'r')],
             'texte': ('Deux ans après le <strong>Voting Rights Act</strong> et l’arrivée d’agents fédéraux, les inscriptions sont '
                       '<strong>multipliées par neuf</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : de l’arrêt Brown au droit de vote',
        'sens': {'v': '▲ Vers l’égalité', 'r': '▼ Le Sud résiste'},
        'dates': [
            {'date': '6 août 1965', 'sens': 'v', 'titre': 'Le Voting Rights Act',
             'texte': ('Il interdit les <strong>tests de lecture</strong> et envoie des agents fédéraux inscrire les électeurs noirs : '
                       'le Sud doit enfin <strong>les laisser voter</strong>.')},
            {'date': '7 mars 1965', 'sens': 'r', 'titre': 'Le « dimanche sanglant » de Selma',
             'texte': ('En Alabama, la police charge à coups de matraque des marcheurs pacifiques sur un pont. Les images '
                       '<strong>choquent le pays</strong> et pressent le Congrès d’agir.')},
            {'date': '1er déc. 1955', 'sens': 'v', 'titre': 'Rosa Parks et le boycott de Montgomery',
             'texte': ('Arrêtée pour avoir refusé sa place à un Blanc dans un bus, elle lance un boycott de <strong>381 jours</strong>, '
                       'mené par le jeune pasteur <strong>Martin Luther King</strong>.')},
            {'date': '28 août 1955', 'sens': 'r', 'titre': 'Le meurtre d’Emmett Till',
             'texte': ('Au Mississippi, un garçon noir de <strong>14 ans</strong> est torturé et tué. Ses meurtriers sont acquittés, '
                       'mais sa mère montre son corps au monde : le pays <strong>voit la terreur</strong>.')},
            {'date': '17 mai 1954', 'sens': 'v', 'titre': 'L’arrêt Brown contre le Board of Education',
             'texte': ('À l’unanimité, la Cour suprême juge que des écoles séparées sont <strong>par nature inégales</strong> : '
                       'elle renverse l’arrêt Plessy de 1896.')},
        ],
        'article_resume': ('Aux élections de mi-mandat de novembre 2026, les démocrates reprennent le Congrès. En <strong>Géorgie</strong>, '
                           'ancien État de Jim Crow, Keisha Lance Bottoms devient la <strong>première femme noire élue gouverneure</strong> '
                           'du pays.'),
        'sources': [
            {'date': '12 nov. 2026',
             'texte': ('Après les <strong>redécoupages</strong> permis par la Cour suprême, la nouvelle Chambre comptera '
                       '<strong>60 élus noirs</strong> au lieu de 63 : la forte participation des Noirs du Sud a limité le recul.')},
            {'date': '30 juil. 2026',
             'texte': ('Une juge fédérale lève l’<strong>ordre de déségrégation</strong> des écoles du comté de Rankin (Mississippi), '
                       'en vigueur depuis <strong>près de 60 ans</strong>, malgré l’opposition du NAACP Legal Defense Fund.')},
            {'date': '29 avr. 2026',
             'texte': ('Par <strong>6 voix contre 3</strong>, la Cour suprême invalide la carte électorale de la Louisiane et rend bien '
                       'plus difficile la défense des <strong>circonscriptions à majorité noire</strong> au nom du Voting Rights Act.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 03 · 5-minute read',
        'maj': '6 December 2026',
        'titre_h1': 'Segregation<br>and Jim Crow',
        'intro': ('From the late <strong>1870s</strong> to the mid-<strong>1960s</strong>, the Southern states separated Black and white '
                  'people everywhere: schools, trains, hospitals, cemeteries. This system, nicknamed <strong>Jim Crow</strong>, rested '
                  'on the law, on <strong>stolen votes</strong> and on terror. The civil rights movement brought it down, but its '
                  'traces still mark <strong>neighbourhoods, schools and the ballot box</strong>.'),
        'citation': '“Our Constitution is <span style="white-space:nowrap">color-blind.”</span>',
        'citation_src': 'John Marshall Harlan, the only justice to dissent in Plessy v. Ferguson, Supreme Court, 18 May 1896',
        'heros_alt': 'A Black boy drinks at a fountain, under a “Colored” sign nailed to a tree, in front of a courthouse',
        'heros_legende': 'Halifax, North Carolina, April 1938: on the courthouse lawn, a boy drinks at the fountain for “colored” people.',
        'heros_credit': 'Photo: John Vachon, Library of Congress, public domain',
        'idees': [
            {'annee': '1877', 'repere': 'The end of Reconstruction',
             'titre': 'Segregation was not inherited from slavery: it was born when the South was abandoned.',
             'texte': ('After the war, Black Southerners <strong>voted and were elected</strong>. But in 1877, to settle a disputed '
                       'election, Washington pulled out its troops: <strong>white supremacists</strong> took back power and passed '
                       'segregation laws, called “<strong>Jim Crow</strong>” after a racist stage caricature of a Black man.'),
             'legende': ('24 October 1874: in a cartoon by Thomas Nast, a Ku Klux Klan member and a White League member shake hands '
                         'above a Black family, in front of a burning school and a lynched man.'),
             'credit': 'Cartoon: Thomas Nast, Harper’s Weekly, public domain'},
            {'annee': '1896', 'repere': '18 May · Plessy v. Ferguson',
             'titre': '“Separate but equal”: the Supreme Court gave segregation its blessing.',
             'texte': ('In 1892, Homer Plessy was arrested for sitting in a <strong>whites-only</strong> railway car in Louisiana. In '
                       '1896, the Supreme Court ruled that separation was legal if facilities were “<strong>equal</strong>”. They never '
                       'were: Black schools, hospitals and transport stayed <strong>poor and run-down</strong>.'),
             'legende': 'Belzoni, Mississippi, October 1939: a man climbs the outside stairs reserved for Black people to enter a cinema.',
             'credit': 'Photo: Marion Post Wolcott, Library of Congress, public domain'},
            {'annee': '1898', 'repere': '10 Nov · Wilmington',
             'titre': 'Without the vote, Black Southerners lost every means of defending themselves.',
             'texte': ('Poll taxes, <strong>literacy tests</strong>, grandfather clauses: the Southern states struck Black voters off the '
                       'rolls without ever naming race. Without the vote, they had <strong>no officials, jurors or judges</strong>: '
                       'segregation laws were written and enforced <strong>without them</strong>.'),
             'legende': ('Wilmington, North Carolina, 10 November 1898: armed men pose in front of the burned-out Daily Record, the '
                         'city’s Black newspaper, on the day a white mob overthrew the elected city government.'),
             'credit': 'Photo: unknown author, public domain'},
            {'annee': '1916', 'repere': 'Heading North',
             'titre': 'Terror drove millions of Black people North, where segregation caught up with them.',
             'texte': ('<strong>Lynchings</strong>, often public and never punished, spread fear. From 1916, Northern factories were '
                       'hiring: this was the <strong>Great Migration</strong> to Chicago, Detroit or New York. But there, segregation '
                       'was <strong>de facto</strong>: ghettos, housing and loans denied to Black families.'),
             'legende': ('Chicago, 30 August 1920: the Arthur family arrives at Polk Street station, two months after two of its sons '
                         'were lynched in Paris, Texas.'),
             'credit': 'Photo: unknown author, Chicago Defender, public domain'},
            {'annee': '1964', 'repere': '2 July · Civil Rights Act',
             'titre': 'It took the courts, the streets and Congress to bring Jim Crow down.',
             'texte': ('The Supreme Court banned <strong>school segregation</strong> in 1954, but the South resisted. Boycotts, sit-ins '
                       'and <strong>non-violent</strong> marches forced Congress to pass the laws of 1964 and 1965. Segregation by law '
                       'ended; <strong>de facto segregation</strong> lives on in neighbourhoods and schools.'),
             'legende': ('Washington, 2 July 1964: President Lyndon Johnson signs the Civil Rights Act at the White House, with Martin '
                         'Luther King behind him.'),
             'credit': 'Photo: Cecil Stoughton, White House, public domain'},
        ],
        'chiffres': [
            {'etiquette': 'Racial terror lynchings, 1877-1950', 'grand': '4,400',
             'barres': [('12 Southern states', '4,084', 4084, 'r'), ('Other states', '300', 300, 'e')],
             'texte': ('On average, <strong>one lynching every six days</strong> for more than seventy years, nearly always in the South '
                       'and <strong>without trial</strong> for the killers.')},
            {'etiquette': 'Black registered voters in Louisiana', 'grand': '–99%',
             'barres': [('1896', '130,334', 130334, 'e'), ('1900', '5,320', 5320, 'c'), ('1904', '1,342', 1342, 'r')],
             'texte': ('The 1898 constitution and its <strong>grandfather clause</strong> struck almost every Black voter off the rolls '
                       'in <strong>eight years</strong>.')},
            {'etiquette': 'Black people who left the South, 1910-1970', 'grand': '6 million',
             'barres': [('Black people living in the South, 1910', '9 in 10', 90, 'e'),
                        ('Black people living in the South, 1970', '1 in 2', 52, 'r')],
             'texte': ('The <strong>Great Migration</strong> redrew the map of the country: the race question also became an '
                       '<strong>urban</strong> and national one.')},
            {'etiquette': 'Black people registered to vote in Mississippi', 'grand': '59.8%',
             'barres': [('March 1965', '6.7%', 6.7, 'e'), ('September 1967', '59.8%', 59.8, 'r')],
             'texte': ('Two years after the <strong>Voting Rights Act</strong> and the arrival of federal examiners, registrations were '
                       '<strong>multiplied by nine</strong>.')},
        ],
        'dates_s': 'the most recent first: from the Brown ruling to the right to vote',
        'sens': {'v': '▲ Towards equality', 'r': '▼ The South resists'},
        'dates': [
            {'date': '6 Aug 1965', 'sens': 'v', 'titre': 'The Voting Rights Act',
             'texte': ('It bans <strong>literacy tests</strong> and sends federal examiners to register Black voters: the South must '
                       'finally <strong>let them vote</strong>.')},
            {'date': '7 Mar 1965', 'sens': 'r', 'titre': '“Bloody Sunday” in Selma',
             'texte': ('In Alabama, police club peaceful marchers on a bridge. The images <strong>shock the country</strong> and push '
                       'Congress to act.')},
            {'date': '1 Dec 1955', 'sens': 'v', 'titre': 'Rosa Parks and the Montgomery bus boycott',
             'texte': ('Arrested for refusing to give up her bus seat to a white man, she sparks a <strong>381-day</strong> boycott, led '
                       'by a young pastor, <strong>Martin Luther King</strong>.')},
            {'date': '28 Aug 1955', 'sens': 'r', 'titre': 'The murder of Emmett Till',
             'texte': ('In Mississippi, a <strong>14-year-old</strong> Black boy is tortured and killed. His killers are acquitted, but '
                       'his mother shows his body to the world: the country <strong>sees the terror</strong>.')},
            {'date': '17 May 1954', 'sens': 'v', 'titre': 'Brown v. Board of Education',
             'texte': ('Unanimously, the Supreme Court rules that separate schools are <strong>inherently unequal</strong>: it overturns '
                       'the Plessy ruling of 1896.')},
        ],
        'article_resume': ('In the November 2026 midterms, the Democrats won back Congress. In <strong>Georgia</strong>, a former Jim Crow '
                           'state, Keisha Lance Bottoms became the <strong>first Black woman elected governor</strong> in the country.'),
        'sources': [
            {'date': '12 Nov 2026',
             'texte': ('After the <strong>redistricting</strong> allowed by the Supreme Court, the new House will have '
                       '<strong>60 Black members</strong> instead of 63: high Black turnout in the South limited the decline.')},
            {'date': '30 July 2026',
             'texte': ('A federal judge lifts the <strong>desegregation order</strong> for the schools of Rankin County, Mississippi, '
                       'in force for <strong>nearly 60 years</strong>, despite opposition from the NAACP Legal Defense Fund.')},
            {'date': '29 Apr 2026',
             'texte': ('By <strong>6 votes to 3</strong>, the Supreme Court strikes down Louisiana’s congressional map and makes it much '
                       'harder to defend <strong>majority-Black districts</strong> under the Voting Rights Act.')},
        ],
    },
}
