"""Fiche express États-Unis n° 44 : l'énergie (décembre 2026).

Faite à la demande du propriétaire (« 44 »), le 11 décembre 2026, et mise en ligne directement comme les fiches 03 à 43.
Dixième et dernière fiche du thème « Économie, numérique, climat ».
Périmètre : la production et la consommation d'énergie (pétrole bon marché et mode de vie, choc de 1973 et indépendance
énergétique, révolution du schiste et exportations, renouvelables portées par le marché, retour de la demande d'électricité avec
les centres de données). Ne reprend pas la politique climatique (fiche 43 : accord de Paris, EPA, IRA, taxe carbone, centrales au
charbon), les centres de données de l'IA en eux-mêmes (fiche 42) ni leur taxe (fiche 38), les droits de douane (fiche 36) ni
Standard Oil (fiche 38).

Faits vérifiés le 11 décembre 2026 (recherche web, pages lues) :
- George W. Bush, discours sur l'état de l'Union, 31 janvier 2006 (archives de la Maison-Blanche) : « America is addicted to oil,
  which is often imported from unstable parts of the world. »
- EIA, Short-Term Energy Outlook de décembre 2026 (communiqué du 8 décembre 2026) : production de pétrole brut 13,7 millions de
  barils par jour en 2025, 13,9 en 2026, 14,3 en 2027 ; exportations de GNL 15,1 milliards de pieds cubes par jour en 2025 ; part de
  l'électricité produite en 2026 : gaz 40 %, nucléaire 18 %, charbon 16 %, éolien 11 %, solaire 8 %, hydraulique 6 % ; électricité
  des ménages, 18 cents le kWh en 2026, 19 en 2027 ; essence à 3,84 dollars le gallon en 2026.
- EIA (Today in Energy) : production record de pétrole, plus que tout autre pays depuis six ans en 2023 ; pic à 9,6 millions de
  barils par jour en 1970, plus bas de 5,0 en 2008, reprise en 2009 grâce à la fracturation hydraulique et au forage horizontal ;
  en 2019, exportations d'énergie supérieures aux importations pour la première fois depuis 1952.
- Our World in Data : énergie primaire par habitant en 2025, États-Unis 75 051 kWh, France 37 613, Union européenne 32 290.
- Département de l'Énergie (20 décembre 2024, rapport du Lawrence Berkeley National Laboratory) : centres de données 4,4 % de
  l'électricité en 2023, 6,7 à 12 % prévus en 2028.
- Département d'État (Office of the Historian) : embargo pétrolier arabe de l'automne 1973, levé en mars 1974 ; le prix du baril
  double puis quadruple.
- Constellation, 20 septembre 2024 : contrat de 20 ans avec Microsoft pour relancer le réacteur n° 1 de Three Mile Island (Crane
  Clean Energy Center), redémarrage visé en 2027 (presse, juillet 2026).
- NPR (OPB), 2 décembre 2026, Roll Call et World Oil, 1er décembre 2026 : la Chambre adopte le 1er décembre 2026, par 249 voix
  contre 176, la loi Bipartisan American Affordability and Jobs Act sur les permis, votée par le Sénat le 19 novembre (62 voix
  contre 33) ; Trump a dit qu'il la signerait.
- Pew Research Center, 3 avril 2026 : 71 % des républicains veulent donner la priorité au pétrole, au charbon et au gaz plutôt qu'au
  vent et au soleil (deux fois plus qu'il y a six ans).
- Presse (NPR, Axios, janvier 2026) : les tribunaux laissent reprendre les cinq parcs éoliens en mer bloqués par l'administration.
De mémoire (non revérifié en ligne) : puits de Drake à Titusville le 27 août 1859 ; limite de vitesse de 55 miles à l'heure (1974) ;
réserve stratégique de pétrole créée en 1975 ; ministère de l'Énergie créé par Jimmy Carter le 4 août 1977 ; accident de Three Mile
Island le 28 mars 1979 ; fin de l'interdiction d'exporter du pétrole brut le 18 décembre 2015 ; décret de Trump sur l'« urgence
énergétique nationale » le 20 janvier 2025 ; le Texas produit plus d'un quart de l'électricité éolienne du pays (EIA, chiffre des
années 2020-2022) ; consommation d'électricité presque stable de 2007 à 2022 ; éolien et solaire parmi les moyens les moins chers
de produire de l'électricité ; Drake à droite sur la photo (légende habituelle de ce cliché).
Photos (Wikimedia Commons) : chevalet de pompage près de Monahans (Texas), 4 mars 2026 (Quintin Soloviev, CC BY 4.0) ; Edwin Drake
devant son puits, après 1859 (auteur inconnu, ministère de l'Énergie, domaine public) ; file d'attente à une station de Portland
(Oregon), décembre 1973 (David Falconer, EPA, Documerica, domaine public) ; terminal GNL de Sabine Pass (Louisiane), 15 avril 2025
(Quintin Soloviev, CC BY 4.0) ; parc éolien de Roscoe (Texas), 7 octobre 2014 (Matthew T. Rader, CC BY-SA 4.0) ; tours de
refroidissement du réacteur n° 2 de Three Mile Island, 1er février 2014 (Z22, CC BY-SA 3.0).
"""
REMPLACEE = ("Cette fiche est maintenant un cours complet, construit par : python3 outils/civi-express/cours/bati.py energie "
              "(module outils/civi-express/cours/energie.py). Ne pas la regénérer avec fiche.py : cela effacerait le cours.")


FICHE = {
    'slug': 'l-energie',
    'surligne': 'rgba(245,160,0,.24)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'L’énergie',
             'titre_fr': 'L’énergie · Civilisation anglophone',
             'titre_en': 'Energy · Civilisation anglophone',
             'description': ('Fiche express sur l’énergie aux États-Unis : le pétrole bon marché, le choc de 1973, la révolution '
                             'du schiste, les renouvelables et la course à l’électricité des centres de données. En anglais, '
                             'avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '50% 40%'},
    'idees': [
        {'img': 'drake', 'cadre': '50% 40%'},
        {'img': 'penurie', 'cadre': '50% 50%'},
        {'img': 'gnl', 'cadre': '50% 50%'},
        {'img': 'eolien', 'cadre': '55% 50%'},
        {'img': 'tmi', 'cadre': '50% 50%'},
    ],
    'images': {
        'heros': 'images/energie-heros.webp',
        'drake': 'images/energie-drake.webp',
        'penurie': 'images/energie-penurie.webp',
        'gnl': 'images/energie-gnl.webp',
        'eolien': 'images/energie-eolien.webp',
        'tmi': 'images/energie-tmi.webp',
        'article': '../../../../actualites/en/images/fed-hausse-taux-iran-2026.webp',
    },
    'mots': [
        ('energy independence', 'l’indépendance énergétique'),
        ('an oil embargo', 'un embargo pétrolier'),
        ('a barrel of oil', 'un baril de pétrole'),
        ('a gas guzzler', 'une voiture gourmande en essence'),
        ('fracking', 'la fracturation hydraulique'),
        ('shale oil', 'le pétrole de schiste'),
        ('liquefied natural gas (LNG)', 'le gaz naturel liquéfié (GNL)'),
        ('a wind farm', 'un parc éolien'),
        ('a nuclear power plant', 'une centrale nucléaire'),
        ('the power grid', 'le réseau électrique'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/fed-hausse-taux-iran-2026.html',
        'img': 'article',
        'alt': 'Un homme en costume sombre parle à un pupitre devant les drapeaux de la Réserve fédérale',
        'meta': 'États-Unis · septembre 2026',
        'titre': 'Guerre en Iran : la Fed relève ses taux pour la première fois en trois ans face à l’énergie chère',
    },
    'sources': [
        {'org': 'EIA', 'fond': '#e6f2ec', 'coul': '#1f6b4a',
         'liens': [('https://www.eia.gov/pressroom/releases/press595.php',
                    'EIA: Short-Term Energy Outlook, December 2026')]},
        {'org': 'NPR', 'fond': '#e8eef8', 'coul': '#1f4e96',
         'liens': [('https://www.opb.org/article/2026/12/02/house-passes-baaja-permitting-reform-bill/',
                    'NPR: House sends permitting bill to Trump')]},
        {'org': 'Pew Research Center', 'fond': '#fbeee4', 'coul': '#a3520f',
         'liens': [('https://www.pewresearch.org/science/2026/04/03/americans-shifting-views-on-energy-issues/',
                    'Pew: Americans’ shifting views on energy')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 44 · à lire en 5 minutes',
        'maj': '11 décembre 2026',
        'titre_h1': 'L’énergie',
        'h1_taille': 68,
        'intro': ('Les États-Unis sont à la fois le premier <strong>producteur</strong> et l’un des plus grands '
                  '<strong>consommateurs</strong> d’énergie du monde. Du pétrole du Texas au gaz de Pennsylvanie, des éoliennes '
                  'des Grandes Plaines aux centrales nucléaires, l’énergie fait vivre des régions entières, et le prix de '
                  'l’<strong>essence</strong>, affiché à chaque carrefour, pèse sur chaque élection. Forer ou décarboner est '
                  'devenu une question de puissance autant que de climat.'),
        'citation': ('« L’Amérique est dépendante au pétrole, qui est souvent importé de régions instables du '
                     '<span style="white-space:nowrap">monde. »</span>'),
        'citation_src': 'George W. Bush, discours sur l’état de l’Union, Washington, 31 janvier 2006 (traduit)',
        'heros_alt': 'Un chevalet de pompage de pétrole noir et orange, rouillé, dans une plaine aride sous un ciel bleu',
        'heros_legende': ('Près de Monahans (Texas), 4 mars 2026 : un chevalet de pompage sur un puits du bassin permien, la '
                          'région pétrolière la plus productive du pays.'),
        'heros_credit': 'Photo : Quintin Soloviev, CC BY 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1859', 'repere': '27 août · Le premier puits de pétrole',
             'titre': 'L’Amérique s’est construite sur une énergie abondante et bon marché.',
             'texte': ('Le premier puits de pétrole moderne jaillit en <strong>Pennsylvanie</strong>. Pétrole, charbon puis gaz '
                       'donnent au pays une énergie peu chère qui façonne son <strong>mode de vie</strong> : voitures, banlieues, '
                       'grandes maisons climatisées. Une hausse du prix de l’essence reste, aujourd’hui encore, un '
                       '<strong>danger politique</strong> pour tout président.'),
             'legende': ('Titusville (Pennsylvanie), après 1859 : Edwin Drake, à droite, devant la tour en bois du premier '
                         'puits de pétrole du pays.'),
             'credit': 'Photo : auteur inconnu, ministère de l’Énergie des États-Unis, domaine public, via Wikimedia Commons'},
            {'annee': '1973', 'repere': 'Octobre · L’embargo pétrolier arabe',
             'titre': 'Le choc de 1973 a fait de l’indépendance énergétique une obsession nationale.',
             'texte': ('Pour punir le soutien américain à Israël, les pays arabes producteurs coupent le pétrole : le prix du '
                       'baril <strong>quadruple</strong> et les automobilistes font la queue aux stations. Le pays découvre sa '
                       '<strong>dépendance</strong>. Depuis, chaque président promet l’<strong>indépendance énergétique</strong>, '
                       'et Washington garde une réserve stratégique de pétrole.'),
             'legende': ('Portland (Oregon), décembre 1973 : une file de voitures devant une station-service ; la dernière à '
                         'pouvoir être servie porte la pancarte « Sorry ».'),
             'credit': 'Photo : David Falconer, Agence de protection de l’environnement (Documerica), domaine public, via Wikimedia Commons'},
            {'annee': '2019', 'repere': 'Le pays exporte plus d’énergie qu’il n’en importe',
             'titre': 'Le schiste a fait des États-Unis la première puissance énergétique du monde.',
             'texte': ('La <strong>fracturation hydraulique</strong> et le forage horizontal libèrent le pétrole et le gaz '
                       'enfermés dans la roche. La production repart en 2009 et le pays devient le <strong>premier '
                       'producteur</strong> de pétrole au monde. En 2019, il exporte plus d’énergie qu’il n’en importe, une '
                       'première depuis 1952 : son gaz liquéfié part vers l’<strong>Europe</strong> et l’Asie.'),
             'legende': ('Cameron (Louisiane), 15 avril 2025 : le terminal de Sabine Pass, d’où le gaz naturel liquéfié part '
                         'par navire vers l’Europe et l’Asie.'),
             'credit': 'Photo : Quintin Soloviev, CC BY 4.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': 'Le vent et le soleil devant le charbon',
             'titre': 'Les renouvelables progressent par le marché, même dans les États républicains.',
             'texte': ('Le vent et le soleil comptent parmi les moyens les <strong>moins chers</strong> de produire de '
                       'l’électricité. Le <strong>Texas</strong>, républicain et pétrolier, fournit à lui seul plus d’un quart '
                       'de l’électricité éolienne du pays. Donald Trump bloque des parcs éoliens en mer, mais les '
                       '<strong>tribunaux</strong> laissent les chantiers reprendre.'),
             'legende': ('Roscoe (Texas), 7 octobre 2014 : les éoliennes de l’un des plus grands parcs du pays, au-dessus des '
                         'champs et d’une vieille éolienne de ferme.'),
             'credit': 'Photo : Matthew T. Rader, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2024', 'repere': '20 sept. · Microsoft relance Three Mile Island',
             'titre': 'L’intelligence artificielle relance la course à l’électricité.',
             'texte': ('Après quinze ans de stagnation, la consommation d’électricité repart, tirée par les <strong>centres de '
                       'données</strong>. Les géants du numérique misent sur le <strong>nucléaire</strong> : Microsoft paie '
                       'pour rouvrir un réacteur de Three Mile Island, fermé en 2019. La facture des ménages monte, et '
                       'l’électricité devient un <strong>sujet électoral</strong>.'),
             'legende': ('Three Mile Island (Pennsylvanie), 1er février 2014 : les tours de refroidissement du réacteur n° 2, à '
                         'l’arrêt depuis l’accident de 1979 ; c’est le réacteur n° 1, voisin, qui doit redémarrer.'),
             'credit': 'Photo : Z22, CC BY-SA 3.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Énergie consommée par habitant en 2025 (en milliers de kWh)', 'grand': '75 000 kWh',
             'barres': [('États-Unis', '75', 75, 'r'), ('France', '37,6', 37.6, 'e'), ('Union européenne', '32,3', 32.3, 'e')],
             'texte': ('Un Américain consomme plus de <strong>deux fois</strong> plus d’énergie qu’un Européen : distances, '
                       'voitures et <strong>climatisation</strong>.')},
            {'etiquette': 'Production de pétrole brut (en millions de barils par jour)', 'grand': '13,7',
             'barres': [('1970', '9,6', 9.6, 'e'), ('2008', '5,0', 5.0, 'e'), ('2025', '13,7', 13.7, 'r')],
             'texte': ('Grâce au <strong>schiste</strong>, le pays produit près de <strong>trois fois</strong> plus qu’en '
                       '2008 : un record mondial.')},
            {'etiquette': 'Sources de l’électricité produite en 2026 (en %)', 'grand': '40 %',
             'barres': [('Gaz', '40', 40, 'r'), ('Nucléaire', '18', 18, 'e'), ('Charbon', '16', 16, 'e'),
                        ('Éolien', '11', 11, 'e'), ('Solaire', '8', 8, 'e'), ('Hydraulique', '6', 6, 'e')],
             'texte': ('Le <strong>gaz</strong> domine ; le vent et le soleil produisent déjà <strong>plus</strong> que le '
                       'charbon.')},
            {'etiquette': 'Part des centres de données dans la consommation d’électricité (en %)', 'grand': '12 %',
             'barres': [('2023', '4,4', 4.4, 'e'), ('2028, prévision basse', '6,7', 6.7, 'e'),
                        ('2028, prévision haute', '12', 12, 'r')],
             'texte': ('Avec l’<strong>intelligence artificielle</strong>, leur part pourrait presque <strong>tripler</strong> '
                       'en cinq ans.')},
        ],
        'dates_s': 'la plus récente en premier : les décisions pour produire, et les chocs',
        'sens': {'v': '▲ Produire davantage', 'r': '▼ Un choc pour le pays'},
        'dates': [
            {'date': '1er déc. 2026', 'sens': 'v', 'titre': 'Une loi pour construire plus vite',
             'texte': ('Le Congrès adopte une réforme qui accélère les <strong>permis</strong> des gazoducs, des lignes '
                       'électriques et des centrales.')},
            {'date': '20 janv. 2025', 'sens': 'v', 'titre': 'L’« urgence énergétique » de Trump',
             'texte': ('Dès son retour, le président déclare une <strong>urgence énergétique nationale</strong> pour forer et '
                       'construire plus vite.')},
            {'date': '18 déc. 2015', 'sens': 'v', 'titre': 'Le pétrole brut peut être exporté',
             'texte': ('Le Congrès lève l’<strong>interdiction</strong> d’exporter du pétrole brut, en vigueur depuis '
                       '1975.')},
            {'date': '28 mars 1979', 'sens': 'r', 'titre': 'L’accident de Three Mile Island',
             'texte': ('Le cœur d’un réacteur fond en partie ; la <strong>peur du nucléaire</strong> freine les nouvelles '
                       'centrales pendant des décennies.')},
            {'date': '4 août 1977', 'sens': 'v', 'titre': 'Un ministère de l’Énergie',
             'texte': ('Jimmy Carter crée un <strong>ministère</strong> chargé de la politique énergétique après le choc '
                       'pétrolier.')},
        ],
        'article_resume': ('En septembre 2026, la Fed relève ses taux pour la première fois depuis 2023 : la guerre en Iran fait '
                           'flamber le <strong>pétrole</strong>, et l’essence augmente de plus de <strong>45 %</strong>.'),
        'sources': [
            {'date': '8 déc. 2026',
             'texte': ('Le pays produira un <strong>record</strong> de 13,9 millions de barils de pétrole par jour en '
                       '<strong>2026</strong>.')},
            {'date': '2 déc. 2026',
             'texte': ('Le Congrès adopte une loi qui accélère les <strong>permis</strong> des projets d’énergie, fossiles '
                       'comme <strong>renouvelables</strong>.')},
            {'date': '3 avril 2026',
             'texte': ('<strong>71 %</strong> des républicains veulent donner la priorité au pétrole, au charbon et au gaz '
                       'plutôt qu’au <strong>vent</strong> et au soleil.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 44 · 5-minute read',
        'maj': '11 December 2026',
        'titre_h1': 'Energy',
        'h1_taille': 68,
        'intro': ('The United States is both the world’s largest <strong>producer</strong> and one of its biggest '
                  '<strong>consumers</strong> of energy. From Texas oil to Pennsylvania gas, from the wind turbines of the Great '
                  'Plains to nuclear plants, energy keeps whole regions alive, and the price of <strong>gasoline</strong>, '
                  'displayed at every street corner, weighs on every election. Drilling or decarbonizing has become a question '
                  'of power as much as of climate.'),
        'citation': ('“America is addicted to oil, which is often imported from unstable parts of the '
                     '<span style="white-space:nowrap">world.”</span>'),
        'citation_src': 'George W. Bush, State of the Union address, Washington, 31 January 2006',
        'heros_alt': 'A rusty black and orange oil pumpjack on an arid plain under a blue sky',
        'heros_legende': ('Near Monahans, Texas, 4 March 2026: a pumpjack on a well in the Permian Basin, the country’s most '
                          'productive oil region.'),
        'heros_credit': 'Photo: Quintin Soloviev, CC BY 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1859', 'repere': '27 August · The first oil well',
             'titre': 'America was built on abundant, cheap energy.',
             'texte': ('The first modern oil well gushes in <strong>Pennsylvania</strong>. Oil, then coal and gas give the '
                       'country cheap energy that shapes its <strong>way of life</strong>: cars, suburbs, big air-conditioned '
                       'houses. A rise in gasoline prices is still a <strong>political danger</strong> for any president '
                       'today.'),
             'legende': ('Titusville, Pennsylvania, after 1859: Edwin Drake, on the right, in front of the wooden tower of the '
                         'country’s first oil well.'),
             'credit': 'Photo: unknown author, US Department of Energy, public domain, via Wikimedia Commons'},
            {'annee': '1973', 'repere': 'October · The Arab oil embargo',
             'titre': 'The 1973 shock made energy independence a national obsession.',
             'texte': ('To punish American support for Israel, Arab producers cut off oil: the price of a barrel '
                       '<strong>quadruples</strong> and drivers line up at gas stations. The country discovers its '
                       '<strong>dependence</strong>. Since then, every president has promised <strong>energy '
                       'independence</strong>, and Washington keeps a strategic petroleum reserve.'),
             'legende': ('Portland, Oregon, December 1973: a line of cars at a gas station; the last one that can be served '
                         'carries a “Sorry” sign.'),
             'credit': 'Photo: David Falconer, Environmental Protection Agency (Documerica), public domain, via Wikimedia Commons'},
            {'annee': '2019', 'repere': 'The country exports more energy than it imports',
             'titre': 'Shale made the United States the world’s leading energy power.',
             'texte': ('<strong>Fracking</strong> and horizontal drilling free the oil and gas trapped in rock. Output picks up '
                       'again in 2009 and the country becomes the world’s <strong>top oil producer</strong>. In 2019, it exports '
                       'more energy than it imports, a first since 1952: its liquefied gas ships to <strong>Europe</strong> and '
                       'Asia.'),
             'legende': ('Cameron, Louisiana, 15 April 2025: the Sabine Pass terminal, where liquefied natural gas leaves by '
                         'ship for Europe and Asia.'),
             'credit': 'Photo: Quintin Soloviev, CC BY 4.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': 'Wind and sun ahead of coal',
             'titre': 'Renewables advance through the market, even in Republican states.',
             'texte': ('Wind and solar are among the <strong>cheapest</strong> ways to generate electricity. Republican, '
                       'oil-rich <strong>Texas</strong> alone supplies more than a quarter of the country’s wind power. '
                       'Donald Trump blocks offshore wind farms, but the <strong>courts</strong> let construction resume.'),
             'legende': ('Roscoe, Texas, 7 October 2014: the turbines of one of the country’s largest wind farms, above the '
                         'fields and an old farm windmill.'),
             'credit': 'Photo: Matthew T. Rader, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2024', 'repere': '20 Sept · Microsoft revives Three Mile Island',
             'titre': 'Artificial intelligence restarts the race for electricity.',
             'texte': ('After fifteen flat years, electricity demand is rising again, driven by <strong>data centers</strong>. '
                       'Tech giants are betting on <strong>nuclear power</strong>: Microsoft is paying to reopen a reactor at '
                       'Three Mile Island, closed in 2019. Household bills are going up, and electricity has become an '
                       '<strong>election issue</strong>.'),
             'legende': ('Three Mile Island, Pennsylvania, 1 February 2014: the cooling towers of Unit 2, shut since the 1979 '
                         'accident; it is the neighboring Unit 1 that is due to restart.'),
             'credit': 'Photo: Z22, CC BY-SA 3.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Energy use per person in 2025 (thousand kWh)', 'grand': '75,000 kWh',
             'barres': [('United States', '75', 75, 'r'), ('France', '37.6', 37.6, 'e'), ('European Union', '32.3', 32.3, 'e')],
             'texte': ('An American uses more than <strong>twice</strong> as much energy as a European: distances, cars and '
                       '<strong>air conditioning</strong>.')},
            {'etiquette': 'Crude oil production (million barrels per day)', 'grand': '13.7',
             'barres': [('1970', '9.6', 9.6, 'e'), ('2008', '5.0', 5.0, 'e'), ('2025', '13.7', 13.7, 'r')],
             'texte': ('Thanks to <strong>shale</strong>, the country produces nearly <strong>three times</strong> as much as '
                       'in 2008: a world record.')},
            {'etiquette': 'Sources of electricity generated in 2026 (%)', 'grand': '40%',
             'barres': [('Gas', '40', 40, 'r'), ('Nuclear', '18', 18, 'e'), ('Coal', '16', 16, 'e'),
                        ('Wind', '11', 11, 'e'), ('Solar', '8', 8, 'e'), ('Hydropower', '6', 6, 'e')],
             'texte': ('<strong>Gas</strong> dominates; wind and solar already produce <strong>more</strong> than coal.')},
            {'etiquette': 'Data centers’ share of electricity use (%)', 'grand': '12%',
             'barres': [('2023', '4.4', 4.4, 'e'), ('2028, low forecast', '6.7', 6.7, 'e'),
                        ('2028, high forecast', '12', 12, 'r')],
             'texte': ('With <strong>artificial intelligence</strong>, their share could nearly <strong>triple</strong> in five '
                       'years.')},
        ],
        'dates_s': 'most recent first: decisions to produce more, and shocks',
        'sens': {'v': '▲ Producing more', 'r': '▼ A shock for the country'},
        'dates': [
            {'date': '1 Dec 2026', 'sens': 'v', 'titre': 'A law to build faster',
             'texte': ('Congress passes a reform that speeds up <strong>permits</strong> for gas pipelines, power lines and '
                       'power plants.')},
            {'date': '20 Jan 2025', 'sens': 'v', 'titre': 'Trump’s “energy emergency”',
             'texte': ('On his return, the president declares a <strong>national energy emergency</strong> to drill and build '
                       'faster.')},
            {'date': '18 Dec 2015', 'sens': 'v', 'titre': 'Crude oil can be exported',
             'texte': ('Congress lifts the <strong>ban</strong> on crude oil exports, in force since 1975.')},
            {'date': '28 Mar 1979', 'sens': 'r', 'titre': 'The Three Mile Island accident',
             'texte': ('A reactor core partly melts; the <strong>fear of nuclear power</strong> slows new plants for '
                       'decades.')},
            {'date': '4 Aug 1977', 'sens': 'v', 'titre': 'A Department of Energy',
             'texte': ('Jimmy Carter creates a <strong>department</strong> in charge of energy policy after the oil '
                       'shock.')},
        ],
        'article_resume': ('In September 2026, the Fed raises rates for the first time since 2023: the Iran war sends '
                           '<strong>oil</strong> prices soaring, and gasoline rises by more than <strong>45%</strong>.'),
        'sources': [
            {'date': '8 Dec 2026',
             'texte': ('The country will produce a <strong>record</strong> 13.9 million barrels of oil a day in '
                       '<strong>2026</strong>.')},
            {'date': '2 Dec 2026',
             'texte': ('Congress passes a law that speeds up <strong>permits</strong> for energy projects, fossil and '
                       '<strong>renewable</strong> alike.')},
            {'date': '3 Apr 2026',
             'texte': ('<strong>71%</strong> of Republicans want to prioritize oil, coal and gas over <strong>wind</strong> '
                       'and solar.')},
        ],
    },
}
