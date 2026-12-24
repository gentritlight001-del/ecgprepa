"""Fiche express États-Unis n° 43 : le climat et la politique (décembre 2026).

Faite à la demande du propriétaire (« 43 »), le 11 décembre 2026, et mise en ligne directement comme les fiches 03 à 42.
Neuvième fiche du thème « Économie, numérique, climat ».
Périmètre : le climat comme question politique (consensus de 1970, traités et accord de Paris, tribunaux et agences faute de loi,
fracture partisane, subventions de l'IRA). Ne reprend pas la production d'énergie (pétrole, gaz de schiste, renouvelables, centres
de données : fiche 44), les droits de douane (fiche 36), la Cour suprême en général (fiche 11) ni les fausses informations
(fiche 40) ; la loi du 4 juillet 2025 est citée sans sa date (fiches 18 et 29). La photo de Joe Biden signant l'IRA est déjà dans la
fiche 27 : non reprise.

Faits vérifiés le 11 décembre 2026 (recherche web, pages lues) :
- Donald Trump à l'ONU, 23 septembre 2025 (cité par CBS News, 14 septembre 2026) : climate change is « the greatest con job ever
  perpetrated on the world ».
- Chicago Council on Global Affairs, décembre 2026 (enquête du 10 au 21 juillet 2026) : le climat, menace critique pour 76 % des
  démocrates, 51 % des indépendants, 19 % des républicains ; pas de délégation américaine à la COP31 pour la deuxième année ; les
  démocrates prendront le contrôle des deux chambres en janvier.
- CBS News, 22 novembre 2026 : la COP31 d'Antalya s'achève sans accord ; les États-Unis n'y envoient personne pour la deuxième
  année de suite.
- NBC News (AP), 21 octobre 2026 : rapport du PNUE, les États-Unis seule grande économie dont les émissions ont augmenté l'an
  dernier ; leur retrait de l'accord de Paris alourdit le réchauffement prévu.
- Kirkland & Ellis, 9 mars 2026 : l'EPA publie le 18 février 2026 la règle qui abroge le constat de danger de 2009 ; AP (Inquirer),
  19 mars 2026 : deux douzaines d'États et des villes attaquent l'abrogation en justice.
- CBS News, 14 septembre 2026 : l'EPA supprime les limites d'émissions des centrales au charbon et au gaz.
- CBS News, 5 octobre 2026 : la Cour suprême examine le procès de Boulder (Colorado) contre Exxon Mobil et Suncor.
- Sénat, vote n° 205 du 25 juillet 1997 : résolution Byrd-Hagel adoptée (95 voix contre 0).
- EPA (histoire) : l'agence ouvre ses portes le 2 décembre 1970.
- Obama à l'ONU, 23 septembre 2014 : il cite un gouverneur, « We are the first generation to feel the impact of climate change and
  the last generation that can do something about it ».
- Our World in Data (Global Carbon Project) : CO2 par habitant en 2025, États-Unis 14,5 t, Chine 8,8 t, UE 5,4 t ; émissions
  cumulées depuis 1750, États-Unis 439 Gt sur 1 887 (23 %), UE 303 (16 %), Chine 298 (16 %).
- NOAA (climate.gov) : 27 catastrophes à plus d'un milliard de dollars en 2024 ; moyenne de 9,0 par an sur 1980-2023, de 23,0 sur
  2020-2024 ; base de données arrêtée en 2025.
- Gallup, avril 2026 : 6 % des républicains s'inquiètent « beaucoup » du réchauffement, un plus bas.
- Rhodium Group et MIT (Clean Investment Monitor, cité par Canary Media) : les trois quarts environ des investissements liés à l'IRA
  vont à des circonscriptions républicaines.
De mémoire (non revérifié en ligne) : premier Jour de la Terre le 22 avril 1970 (environ 20 millions de participants) ; Clean Air
Act signé par Nixon le 31 décembre 1970 ; Protocole de Kyoto jamais soumis au Sénat ; annonce du retrait de Paris le 1er juin 2017,
effectif le 4 novembre 2020, retour le 19 février 2021, nouveau retrait effectif le 27 janvier 2026 (article du site) ;
Massachusetts v. EPA, 2 avril 2007, 5 voix contre 4 ; loi Waxman-Markey votée par la Chambre (219 contre 212) le 26 juin 2009 puis
abandonnée au Sénat ; constat de danger du 7 décembre 2009 ; Clean Power Plan du 3 août 2015, suspendu par la Cour suprême le
9 février 2016 ; Une vérité qui dérange (2006), prix Nobel de la paix 2007 d'Al Gore et du GIEC ; témoignage de James Hansen au Sénat
le 23 juin 1988 ; IRA signé le 16 août 2022, environ 370 milliards de dollars pour le climat et l'énergie ; incendies de Los Angeles
à partir du 7 janvier 2025.
Photos (Wikimedia Commons) : Marche du peuple pour le climat, New York, 21 septembre 2014 (Alejandro Alvarez, CC BY-SA 4.0) ;
Nixon signe le Clean Air Act, 31 décembre 1970 (Archives nationales, domaine public) ; Trump dans la roseraie, 1er juin 2017
(Joyce N. Boghosian, Maison-Blanche, domaine public) ; siège de l'EPA, 8 novembre 2018 (Moreau1, domaine public) ; Al Gore et Ray
Nagin à Tulane, 1er mai 2007 (Tulane Public Relations, CC BY 2.0) ; usine Hanwha Qcells de Dalton, 2 mars 2019 (Q CELLS, CC BY-SA 4.0).
De mémoire : l'agrandissement de l'usine de Dalton après l'IRA (annonces de Qcells en 2023).
"""
REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py climat "
              "(module outils/civi-express/cours/climat.py). Ne pas la regénérer avec fiche.py : cela effacerait le cours.")


FICHE = {
    'slug': 'le-climat-et-la-politique',
    'surligne': 'rgba(150,210,60,.26)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Climat et politique',
             'titre_fr': 'Le climat et la politique · Civilisation anglophone',
             'titre_en': 'Climate and politics · Civilisation anglophone',
             'description': ('Fiche express sur le climat et la politique aux États-Unis : le consensus de 1970, l’accord de Paris '
                             'quitté deux fois, les tribunaux faute de loi, la fracture partisane, les subventions de l’IRA. En '
                             'anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 40%'},
    'idees': [
        {'img': 'nixon', 'cadre': '50% 40%'},
        {'img': 'paris', 'cadre': '50% 35%'},
        {'img': 'epa', 'cadre': '50% 50%'},
        {'img': 'gore', 'cadre': '50% 30%'},
        {'img': 'usine', 'cadre': '50% 50%'},
    ],
    'images': {
        'heros': 'images/climat-heros.webp',
        'nixon': 'images/climat-nixon.webp',
        'paris': 'images/climat-paris.webp',
        'epa': 'images/climat-epa.webp',
        'gore': 'images/climat-gore.webp',
        'usine': 'images/climat-usine.webp',
        'article': '../../../../actualites/en/images/trump-climat-2026.webp',
    },
    'mots': [
        ('global warming', 'le réchauffement climatique'),
        ('greenhouse gas emissions', 'les émissions de gaz à effet de serre'),
        ('fossil fuels', 'les combustibles fossiles'),
        ('a climate denier', 'un climatosceptique'),
        ('to pull out of', 'se retirer de'),
        ('a carbon tax', 'une taxe carbone'),
        ('a green subsidy', 'une subvention verte'),
        ('extreme weather', 'les phénomènes météo extrêmes'),
        ('a wildfire', 'un incendie de forêt'),
        ('to roll back', 'revenir sur, démanteler'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/trump-climat-2026.html',
        'img': 'article',
        'alt': 'Donald Trump, en costume bleu et cravate rouge, à la tribune de l’Assemblée générale de l’ONU',
        'meta': 'États-Unis · juin 2026',
        'titre': 'Trump enterre le climat : le démantèlement systématique de la politique environnementale américaine',
    },
    'sources': [
        {'org': 'Chicago Council', 'fond': '#e6f2ec', 'coul': '#1f6b4a',
         'liens': [('https://globalaffairs.org/sites/default/files/2026-12/261202%20Climate.pdf',
                    'Chicago Council: Americans divided on climate threat')]},
        {'org': 'CBS News', 'fond': '#e8eef8', 'coul': '#1f4e96',
         'liens': [('https://www.cbsnews.com/news/un-cop31-climate-conference-ends-no-agreement-fossil-fuel-debate-standstill/',
                    'CBS: COP31 ends with no agreement')]},
        {'org': 'NBC News', 'fond': '#fbeee4', 'coul': '#a3520f',
         'liens': [('https://www.nbcnews.com/news/us-news/us-big-reason-world-losing-ground-fight-climate-change-un-report-says-rcna604944',
                    'NBC: U.S. is a big reason the world is losing ground')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 43 · à lire en 5 minutes',
        'maj': '11 décembre 2026',
        'titre_h1': 'Le climat et<br>la politique',
        'h1_taille': 68,
        'intro': ('Les États-Unis sont le pays qui a le plus <strong>émis de CO2</strong> dans l’histoire, et ils subissent '
                  'chaque année plus d’incendies, d’ouragans et de canicules. Pourtant, nulle part ailleurs le climat ne '
                  '<strong>divise</strong> autant : pour les uns, c’est la grande urgence du siècle ; pour les autres, une menace '
                  'pour l’emploi et la liberté. La politique climatique avance ou <strong>recule</strong> au rythme des '
                  'élections.'),
        'citation': ('« Le changement climatique est la plus grande arnaque jamais commise contre le '
                     '<span style="white-space:nowrap">monde. »</span>'),
        'citation_src': 'Donald Trump, discours à l’Assemblée générale de l’ONU, New York, 23 septembre 2025 (traduit)',
        'heros_alt': 'Une foule de jeunes manifestants brandissant des pancartes jaunes « Youth choose climate justice » dans une rue de New York',
        'heros_legende': ('New York, 21 septembre 2014 : la Marche du peuple pour le climat, deux jours avant un sommet de l’ONU '
                          'sur le climat.'),
        'heros_credit': 'Photo : Alejandro Alvarez, CC BY-SA 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1970', 'repere': '22 avril · Le premier Jour de la Terre',
             'titre': 'L’écologie américaine est née d’un consensus entre les deux partis.',
             'texte': ('En 1970, des <strong>millions</strong> d’Américains manifestent pour l’environnement. Le républicain '
                       'Richard Nixon crée l’<strong>EPA</strong>, l’agence de protection de l’environnement, et signe la loi '
                       'sur la pureté de l’air, votée presque à l’<strong>unanimité</strong>. Protéger la nature n’est alors ni '
                       'de droite ni de gauche.'),
             'legende': ('Washington, 31 décembre 1970 : Richard Nixon signe la loi sur la pureté de l’air (Clean Air Act), '
                         'votée presque sans opposition au Congrès.'),
             'credit': 'Photo : Archives nationales des États-Unis, domaine public, via Wikimedia Commons'},
            {'annee': '2017', 'repere': '1er juin · Trump annonce le retrait de Paris',
             'titre': 'La parole climatique de l’Amérique change avec chaque président.',
             'texte': ('Le Sénat refuse de ratifier les <strong>traités</strong> qui lient le pays : Kyoto ne lui a même pas été '
                       'soumis. L’accord de Paris repose donc sur la seule signature du <strong>président</strong> : Donald '
                       'Trump en sort, Joe Biden y revient, Trump le quitte à nouveau. Le reste du monde ne peut plus '
                       '<strong>compter</strong> sur Washington.'),
             'legende': ('Washington, 1er juin 2017 : dans la roseraie de la Maison-Blanche, Donald Trump annonce que les '
                         'États-Unis quittent l’accord de Paris.'),
             'credit': 'Photo : Joyce N. Boghosian, Maison-Blanche, domaine public, via Wikimedia Commons'},
            {'annee': '2007', 'repere': '2 avril · Massachusetts contre l’EPA',
             'titre': 'Faute de loi sur le climat, tout se joue dans les agences et les tribunaux.',
             'texte': ('Le Congrès n’a jamais voté de grande <strong>loi climatique</strong> : celle de 2009 meurt au Sénat. En '
                       '2007, la Cour suprême juge que les gaz à effet de serre sont des polluants que l’<strong>EPA</strong> peut '
                       'réglementer. Mais ce que fait une administration, la suivante le <strong>défait</strong> : l’EPA de Trump '
                       'abroge ce fondement en 2026.'),
             'legende': ('Washington, 8 novembre 2018 : l’entrée du siège de l’EPA, l’agence fédérale de protection de '
                         'l’environnement, dans le bâtiment William Jefferson Clinton.'),
             'credit': 'Photo : Moreau1, domaine public, via Wikimedia Commons'},
            {'annee': '2006', 'repere': 'Mai · « Une vérité qui dérange »',
             'titre': 'Le climat est devenu un marqueur d’identité partisane.',
             'texte': ('Le film d’Al Gore fait du réchauffement une <strong>cause démocrate</strong>. Les républicains, soutenus '
                       'par les régions du charbon et du pétrole, y voient une menace pour l’<strong>emploi</strong> et une excuse '
                       'pour plus d’État. Croire ou non au réchauffement dit désormais pour qui l’on <strong>vote</strong>.'),
             'legende': ('La Nouvelle-Orléans, 1er mai 2007 : Al Gore, ancien vice-président, prend la parole à l’université '
                         'Tulane, à côté du maire Ray Nagin.'),
             'credit': 'Photo : Tulane Public Relations, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2022', 'repere': '16 août · La loi sur la réduction de l’inflation',
             'titre': 'L’Amérique préfère subventionner l’énergie propre plutôt que taxer le carbone.',
             'texte': ('Une <strong>taxe carbone</strong> est impossible à faire voter. Joe Biden choisit donc les '
                       '<strong>crédits d’impôt</strong> : environ 370 milliards de dollars pour les usines de panneaux solaires, '
                       'de batteries et de voitures électriques. Ces usines s’installent surtout dans des circonscriptions '
                       '<strong>républicaines</strong>, ce qui n’empêche pas les républicains de supprimer une partie des aides '
                       'en 2025.'),
             'legende': ('Dalton (Géorgie), 2 mars 2019 : l’usine de panneaux solaires du groupe Hanwha Qcells, agrandie après '
                         'la loi de 2022.'),
             'credit': 'Photo : Q CELLS, CC BY-SA 4.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Américains qui voient le climat comme une menace critique en 2026 (en %)', 'grand': '57 pts',
             'barres': [('Démocrates', '76', 76, 'r'), ('Indépendants', '51', 51, 'e'), ('Républicains', '19', 19, 'e')],
             'texte': ('<strong>57 points</strong> séparent démocrates et républicains : le climat est l’un des sujets les plus '
                       '<strong>clivants</strong> du pays.')},
            {'etiquette': 'Émissions de CO2 par habitant en 2025 (en tonnes)', 'grand': '14,5 t',
             'barres': [('États-Unis', '14,5', 14.5, 'r'), ('Chine', '8,8', 8.8, 'e'), ('Union européenne', '5,4', 5.4, 'e')],
             'texte': ('Un Américain émet près de <strong>trois fois plus</strong> qu’un Européen : maisons, voitures et '
                       'distances pèsent lourd.')},
            {'etiquette': 'Part des émissions de CO2 cumulées depuis 1750 (en %)', 'grand': '23 %',
             'barres': [('États-Unis', '23', 23, 'r'), ('Union européenne', '16', 16, 'e'), ('Chine', '16', 16, 'e')],
             'texte': ('Premier <strong>responsable historique</strong> du réchauffement, le pays a une <strong>dette</strong> '
                       'climatique que lui rappellent les pays du Sud.')},
            {'etiquette': 'Catastrophes à plus d’un milliard de dollars (nombre par an)', 'grand': '27',
             'barres': [('Moyenne 1980-2023', '9', 9, 'e'), ('Moyenne 2020-2024', '23', 23, 'e'), ('2024', '27', 27, 'r')],
             'texte': ('Ouragans, incendies, sécheresses : les <strong>catastrophes coûteuses</strong> sont près de '
                       '<strong>trois fois</strong> plus fréquentes qu’avant.')},
        ],
        'dates_s': 'la plus récente en premier : les alertes et les avancées, et les reculs politiques',
        'sens': {'v': '▲ Une alerte ou une avancée', 'r': '▼ Un recul politique'},
        'dates': [
            {'date': '18 févr. 2026', 'sens': 'r', 'titre': 'Le constat de danger abrogé',
             'texte': ('L’EPA supprime le texte de 2009 selon lequel les gaz à effet de serre <strong>menacent</strong> la santé, '
                       'base de ses règles sur le climat.')},
            {'date': '7 janv. 2025', 'sens': 'v', 'titre': 'Los Angeles en flammes',
             'texte': ('Attisés par des vents violents après des mois sans pluie, des <strong>incendies</strong> détruisent des '
                       'quartiers entiers.')},
            {'date': '3 août 2015', 'sens': 'v', 'titre': 'Le plan de Barack Obama',
             'texte': ('Le Clean Power Plan impose de réduire les émissions des <strong>centrales</strong> ; la Cour suprême le '
                       'suspend dès 2016.')},
            {'date': '25 juil. 1997', 'sens': 'r', 'titre': 'Le Sénat ferme la porte à Kyoto',
             'texte': ('Par <strong>95 voix contre 0</strong>, il refuse tout traité qui n’impose pas d’efforts aux pays en '
                       'développement.')},
            {'date': '23 juin 1988', 'sens': 'v', 'titre': 'L’alerte de James Hansen',
             'texte': ('Devant le Sénat, le climatologue de la NASA affirme que le <strong>réchauffement</strong> a déjà '
                       'commencé.')},
        ],
        'article_resume': ('Dès 2025, Donald Trump fait sortir les États-Unis de l’<strong>accord de Paris</strong>, démantèle '
                           'les services scientifiques et supprime une partie des <strong>aides</strong> aux énergies '
                           'renouvelables.'),
        'sources': [
            {'date': 'Déc. 2026',
             'texte': ('<strong>76 %</strong> des démocrates voient le climat comme une menace critique, contre '
                       '<strong>19 %</strong> des républicains.')},
            {'date': '22 nov. 2026',
             'texte': ('La COP31 échoue, et les États-Unis n’y envoient <strong>personne</strong> pour la deuxième année de '
                       '<strong>suite</strong>.')},
            {'date': '21 oct. 2026',
             'texte': ('Les États-Unis sont la seule grande économie dont les <strong>émissions</strong> ont '
                       '<strong>augmenté</strong> l’an dernier.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 43 · 5-minute read',
        'maj': '11 December 2026',
        'titre_h1': 'Climate<br>and politics',
        'h1_taille': 68,
        'intro': ('The United States has <strong>emitted more CO2</strong> than any other country in history, and every year it '
                  'suffers more wildfires, hurricanes and heat waves. Yet nowhere else does climate <strong>divide</strong> '
                  'people so much: for some, it is the great emergency of the century; for others, a threat to jobs and '
                  'freedom. Climate policy moves forward or <strong>backward</strong> with each election.'),
        'citation': ('“Climate change is the greatest con job ever perpetrated on the '
                     '<span style="white-space:nowrap">world.”</span>'),
        'citation_src': 'Donald Trump, speech to the UN General Assembly, New York, 23 September 2025',
        'heros_alt': 'A crowd of young marchers holding yellow “Youth choose climate justice” signs on a New York street',
        'heros_legende': ('New York, 21 September 2014: the People’s Climate March, two days before a UN climate summit.'),
        'heros_credit': 'Photo: Alejandro Alvarez, CC BY-SA 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1970', 'repere': '22 April · The first Earth Day',
             'titre': 'American environmentalism was born from a consensus between the two parties.',
             'texte': ('In 1970, <strong>millions</strong> of Americans demonstrate for the environment. Republican Richard Nixon '
                       'creates the <strong>EPA</strong>, the Environmental Protection Agency, and signs the Clean Air Act, '
                       'passed almost <strong>unanimously</strong>. Protecting nature is then neither right nor left.'),
             'legende': ('Washington, 31 December 1970: Richard Nixon signs the Clean Air Act, passed almost without opposition in '
                         'Congress.'),
             'credit': 'Photo: US National Archives, public domain, via Wikimedia Commons'},
            {'annee': '2017', 'repere': '1 June · Trump announces the Paris exit',
             'titre': 'America’s climate word changes with each president.',
             'texte': ('The Senate refuses to ratify <strong>treaties</strong> that bind the country: Kyoto was never even sent '
                       'to it. The Paris Agreement therefore rests on the <strong>president’s</strong> signature alone: Donald '
                       'Trump pulls out, Joe Biden rejoins, Trump leaves again. The rest of the world can no longer '
                       '<strong>count</strong> on Washington.'),
             'legende': ('Washington, 1 June 2017: in the White House Rose Garden, Donald Trump announces that the United States '
                         'is leaving the Paris Agreement.'),
             'credit': 'Photo: Joyce N. Boghosian, White House, public domain, via Wikimedia Commons'},
            {'annee': '2007', 'repere': '2 April · Massachusetts v. EPA',
             'titre': 'With no climate law, everything is decided by agencies and courts.',
             'texte': ('Congress has never passed a major <strong>climate law</strong>: the 2009 bill died in the Senate. In 2007, '
                       'the Supreme Court ruled that greenhouse gases are pollutants the <strong>EPA</strong> can regulate. But '
                       'what one administration does, the next <strong>undoes</strong>: Trump’s EPA repealed that basis in '
                       '2026.'),
             'legende': ('Washington, 8 November 2018: the entrance to the headquarters of the EPA, the federal environmental '
                         'agency, in the William Jefferson Clinton Building.'),
             'credit': 'Photo: Moreau1, public domain, via Wikimedia Commons'},
            {'annee': '2006', 'repere': 'May · “An Inconvenient Truth”',
             'titre': 'Climate has become a marker of party identity.',
             'texte': ('Al Gore’s film turns global warming into a <strong>Democratic cause</strong>. Republicans, backed by coal '
                       'and oil regions, see it as a threat to <strong>jobs</strong> and an excuse for bigger government. '
                       'Whether you believe in global warming now says how you <strong>vote</strong>.'),
             'legende': ('New Orleans, 1 May 2007: Al Gore, former vice president, speaks at Tulane University, next to Mayor Ray '
                         'Nagin.'),
             'credit': 'Photo: Tulane Public Relations, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2022', 'repere': '16 Aug · The Inflation Reduction Act',
             'titre': 'America would rather subsidize clean energy than tax carbon.',
             'texte': ('A <strong>carbon tax</strong> cannot get through Congress. So Joe Biden chooses <strong>tax '
                       'credits</strong>: about $370 billion for factories making solar panels, batteries and electric cars. '
                       'These plants mostly go to <strong>Republican</strong> districts, which does not stop Republicans from '
                       'cutting part of the aid in 2025.'),
             'legende': ('Dalton, Georgia, 2 March 2019: the Hanwha Qcells solar panel factory, expanded after the 2022 law.'),
             'credit': 'Photo: Q CELLS, CC BY-SA 4.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Americans who see climate as a critical threat in 2026 (%)', 'grand': '57 pts',
             'barres': [('Democrats', '76', 76, 'r'), ('Independents', '51', 51, 'e'), ('Republicans', '19', 19, 'e')],
             'texte': ('<strong>57 points</strong> separate Democrats and Republicans: climate is one of the most '
                       '<strong>divisive</strong> issues in the country.')},
            {'etiquette': 'CO2 emissions per person in 2025 (tonnes)', 'grand': '14.5 t',
             'barres': [('United States', '14.5', 14.5, 'r'), ('China', '8.8', 8.8, 'e'), ('European Union', '5.4', 5.4, 'e')],
             'texte': ('An American emits nearly <strong>three times as much</strong> as a European: houses, cars and distances '
                       'weigh heavily.')},
            {'etiquette': 'Share of cumulative CO2 emissions since 1750 (%)', 'grand': '23%',
             'barres': [('United States', '23', 23, 'r'), ('European Union', '16', 16, 'e'), ('China', '16', 16, 'e')],
             'texte': ('As the largest <strong>historical emitter</strong>, the country owes a climate <strong>debt</strong> '
                       'that the Global South keeps pointing out.')},
            {'etiquette': 'Billion-dollar disasters (number per year)', 'grand': '27',
             'barres': [('Average 1980-2023', '9', 9, 'e'), ('Average 2020-2024', '23', 23, 'e'), ('2024', '27', 27, 'r')],
             'texte': ('Hurricanes, wildfires, droughts: <strong>costly disasters</strong> are nearly <strong>three times</strong> '
                       'as frequent as before.')},
        ],
        'dates_s': 'most recent first: warnings and advances, and political setbacks',
        'sens': {'v': '▲ A warning or an advance', 'r': '▼ A political setback'},
        'dates': [
            {'date': '18 Feb 2026', 'sens': 'r', 'titre': 'The endangerment finding repealed',
             'texte': ('The EPA scraps its 2009 finding that greenhouse gases <strong>endanger</strong> health, the basis of its '
                       'climate rules.')},
            {'date': '7 Jan 2025', 'sens': 'v', 'titre': 'Los Angeles in flames',
             'texte': ('Fanned by fierce winds after months without rain, <strong>wildfires</strong> destroy entire '
                       'neighborhoods.')},
            {'date': '3 Aug 2015', 'sens': 'v', 'titre': 'Barack Obama’s plan',
             'texte': ('The Clean Power Plan requires <strong>power plants</strong> to cut emissions; the Supreme Court puts it on '
                       'hold in 2016.')},
            {'date': '25 Jul 1997', 'sens': 'r', 'titre': 'The Senate shuts the door on Kyoto',
             'texte': ('By <strong>95 votes to 0</strong>, it rejects any treaty that does not require efforts from developing '
                       'countries.')},
            {'date': '23 Jun 1988', 'sens': 'v', 'titre': 'James Hansen’s warning',
             'texte': ('Before the Senate, the NASA climate scientist states that <strong>global warming</strong> has already '
                       'begun.')},
        ],
        'article_resume': ('From 2025, Donald Trump takes the United States out of the <strong>Paris Agreement</strong>, '
                           'dismantles scientific agencies and cuts part of the <strong>support</strong> for renewable '
                           'energy.'),
        'sources': [
            {'date': 'Dec 2026',
             'texte': ('<strong>76%</strong> of Democrats see climate as a critical threat, against <strong>19%</strong> of '
                       'Republicans.')},
            {'date': '22 Nov 2026',
             'texte': ('COP31 fails, and the United States sends <strong>no one</strong> for the second year in a '
                       '<strong>row</strong>.')},
            {'date': '21 Oct 2026',
             'texte': ('The United States is the only major economy whose <strong>emissions</strong> <strong>rose</strong> last '
                       'year.')},
        ],
    },
}
