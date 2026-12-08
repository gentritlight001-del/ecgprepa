"""Fiche express États-Unis n° 28 : les opioïdes (décembre 2026).

Faite à la demande du propriétaire (« fiche 28 »), le 8 décembre 2026, et mise en ligne directement comme les fiches 03 à 27.
Périmètre : l'OxyContin et le marketing de Purdue, les trois vagues (ordonnances, héroïne, fentanyl), la crise sociale (« morts
de désespoir »), les procès de Purdue et des Sackler, le fentanyl devenu question de sécurité nationale. Ne reprend pas le chiffre
d'espérance de vie ni la source KFF de la fiche 27 (santé), ni les droits de douane au titre de la loi IEEPA (fiche 09).

Faits vérifiés le 8 décembre 2026 (recherche web) :
- Donald Trump, discours à la Maison-Blanche du 26 octobre 2017 (déclaration d'urgence de santé publique) : « We can be the
  generation that ends the opioid epidemic » (transcription de la Maison-Blanche, NBC, PBS).
- CDC, « Understanding the Opioid Overdose Epidemic » (page lue, mise à jour le 28 août 2026) : trois vagues, les ordonnances dans
  les années 1990, l'héroïne à partir de 2010, les opioïdes de synthèse (fentanyl illégal) à partir de 2013.
- CDC (NCHS), Data Brief n° 549, janvier 2026 (page lue) : 105 007 morts par overdose en 2023, 79 384 en 2024 (taux ajusté de
  31,3 à 23,1 pour 100 000, -26,2 %) ; opioïdes de synthèse : 72 776 morts en 2023, 47 735 en 2024 ; taux le plus élevé chez
  les Amérindiens et Autochtones d'Alaska, 51,6 pour 100 000 en 2024.
- Maison-Blanche (ONDCP), 16 novembre 2026 (page lue) : 65 724 morts prévues sur les 12 mois jusqu'à juin 2026, d'après les
  estimations provisoires des CDC, le plus bas depuis décembre 2016.
- CDC, cartes des prescriptions : pic en 2012, plus de 255 millions d'ordonnances d'opioïdes, 81,3 pour 100 habitants ; 58,7
  en 2017.
- Purdue Frederick plaide coupable le 10 mai 2007 à Abingdon (Virginie) d'avoir présenté l'OxyContin de façon trompeuse
  (« misbranding ») ; trois dirigeants plaident coupables d'un délit mineur ; environ 600 millions de dollars.
- Purdue plaide coupable de trois crimes fédéraux le 24 novembre 2020 (fraude envers l'État, pots-de-vin).
- Cour suprême, Harrington v. Purdue Pharma, 27 juin 2024 : le plan qui protégeait les Sackler de toute poursuite est annulé.
- Nouveau plan de 7,4 milliards de dollars (NPR, 16 juin 2025), confirmé en novembre 2025, en vigueur le 1er mai 2026 (Davis
  Polk) : les Sackler versent de 6,5 à 7 milliards sur 15 ans, jusqu'à 865 millions pour les victimes, Purdue remplacée par
  Knoa Pharma, détenue par une fondation.
- FDA, 29 mars 2023 : le Narcan (naloxone en spray nasal) autorisé sans ordonnance.
- SUPPORT Act signé le 24 octobre 2018 (393 voix contre 8 à la Chambre, 98 contre 1 au Sénat).
- Case et Deaton, PNAS, 2 novembre 2015 : la mortalité des Blancs non hispaniques de 45 à 54 ans remonte depuis 1999
  (overdoses, suicides, alcool), surtout chez les moins diplômés.
- Décret 14367 du 15 décembre 2025 : le fentanyl illégal et ses précurseurs classés « armes de destruction massive » ; 2 mg
  peuvent tuer. Cartels de Sinaloa et Jalisco Nueva Generación classés organisations terroristes étrangères (février 2025).
De mémoire (non revérifié en ligne) : l'OxyContin autorisé fin 1995 et lancé en 1996 ; les « pill mills » ; le passage des
dépendants à l'héroïne, moins chère, après le resserrement des prescriptions ; les précurseurs chimiques venus de Chine ; les
droits de douane de 2025 justifiés par le fentanyl ; aucun Sackler poursuivi au pénal ; Welch, chef-lieu d'un ancien comté
minier.
Photos (Wikimedia Commons) : une mère et le portrait de son fils Ian, mort d'une overdose, mai 2015 (SAMHSA, domaine public) ;
flacon d'oxycodone (Cindy Shebley, CC BY 2.0) ; boîte de naloxone gratuite, bibliothèque de Brattleboro, février 2026
(Artaxerxes, CC BY 4.0) ; McDowell Street à Welch, juillet 2019 (Aaron F. Stone, CC BY-SA 4.0) ; siège de Purdue à Stamford,
16 mars 2024 (WikileaksIntern, CC0) ; chien des douanes à Nogales, 31 janvier 2019 (Jerry Glaser, CBP, domaine public).
"""

FICHE = {
    'slug': 'les-opioides',
    'surligne': 'rgba(255,140,110,.24)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Opioïdes',
             'titre_fr': 'Les opioïdes · Civilisation anglophone',
             'titre_en': 'The opioid crisis · Civilisation anglophone',
             'description': ('Fiche express sur la crise des opioïdes aux États-Unis : OxyContin et Purdue, héroïne puis '
                             'fentanyl, morts de désespoir, procès des Sackler, fentanyl et sécurité nationale. En anglais, '
                             'avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '76% 50%'},
    'idees': [
        {'img': 'pilules', 'cadre': '50% 50%'},
        {'img': 'naloxone', 'cadre': '50% 30%'},
        {'img': 'welch', 'cadre': '50% 55%'},
        {'img': 'purdue', 'cadre': '40% 50%'},
        {'img': 'nogales', 'cadre': '60% 45%'},
    ],
    'images': {
        'heros': 'images/opio-heros.webp',
        'pilules': 'images/opio-pilules.webp',
        'naloxone': 'images/opio-naloxone.webp',
        'welch': 'images/opio-welch.webp',
        'purdue': 'images/opio-purdue.webp',
        'nogales': 'images/opio-nogales.webp',
        'article': '../../../../actualites/en/images/trump-xi-jinping-maison-blanche-2026.webp',
    },
    'mots': [
        ('an opioid', 'un opioïde'),
        ('a painkiller', 'un antidouleur'),
        ('an addiction', 'une dépendance, une addiction'),
        ('an overdose', 'une overdose'),
        ('a pill mill', 'une « usine à pilules », un cabinet qui prescrit sans compter'),
        ('fentanyl', 'le fentanyl'),
        ('a drug cartel', 'un cartel de la drogue'),
        ('to plead guilty', 'plaider coupable'),
        ('naloxone', 'la naloxone, l’antidote aux overdoses'),
        ('harm reduction', 'la réduction des risques'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/trump-xi-jinping-maison-blanche-2026.html',
        'img': 'article',
        'alt': 'Donald Trump et Xi Jinping lors de la visite d’État du président chinois à la Maison-Blanche',
        'meta': 'États-Unis · septembre 2026',
        'titre': 'Trump accueille Xi Jinping à la Maison-Blanche pour une visite d’État sous haute pompe',
    },
    'sources': [
        {'org': 'Maison-Blanche', 'fond': '#e6eef9', 'coul': '#1f4e96',
         'liens': [('https://www.whitehouse.gov/releases/2026/11/u-s-drug-overdose-deaths-decrease-for-18th-consecutive-month-under-trump-administration/',
                    'White House : overdose deaths down for 18 months')]},
        {'org': 'CDC', 'fond': '#e7f0ea', 'coul': '#1f6b4a',
         'liens': [('https://www.cdc.gov/nchs/products/databriefs/db549.htm',
                    'CDC : Drug Overdose Deaths in the U.S., 2023–2024')]},
        {'org': 'NPR', 'fond': '#f3e8f6', 'coul': '#7a2e8c',
         'liens': [('https://www.npr.org/2025/06/16/nx-s1-5435318/purdue-pharma-sacklers-reach-new-7-4-billion-opioid-settlement',
                    'NPR : Purdue and the Sacklers reach a $7.4 billion deal')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 28 · à lire en 5 minutes',
        'maj': '8 décembre 2026',
        'titre_h1': 'Les opioïdes',
        'h1_taille': 68,
        'intro': ('Les opioïdes sont des <strong>antidouleurs</strong> tirés de l’opium ou fabriqués en laboratoire, de la '
                  'morphine au fentanyl. Ils soulagent la douleur, mais créent vite une <strong>dépendance</strong>, et une dose '
                  'trop forte arrête la respiration. Depuis la fin des années 1990, leur abus a tué des centaines de milliers '
                  'd’Américains, dans les grandes villes comme dans les campagnes : c’est souvent présenté comme la pire '
                  '<strong>crise de drogue</strong> de l’histoire du pays. Le sujet oblige à choisir : faut-il traiter la '
                  'dépendance comme une <strong>maladie</strong> à soigner, ou comme un crime à punir ?'),
        'citation': ('« Nous pouvons être la génération qui met fin à l’épidémie '
                     '<span style="white-space:nowrap">d’opioïdes. »</span>'),
        'citation_src': ('Donald Trump, discours à la Maison-Blanche déclarant l’urgence de santé publique, 26 octobre 2017 '
                         '(traduit)'),
        'heros_alt': ('Une femme tient un panneau écrit à la main et la photo d’un jeune homme, devant un grand « U » rouge et '
                      'des arbres'),
        'heros_legende': ('Mai 2015, pendant la Semaine nationale de la prévention : une mère tient le portrait de son fils Ian, '
                          'mort d’une overdose à 22 ans, et un panneau qui le raconte.'),
        'heros_credit': 'Photo : SAMHSA, domaine public, via Wikimedia Commons',
        'idees': [
            {'annee': '1996', 'repere': 'Lancement de l’OxyContin',
             'titre': 'La crise est née d’un médicament légal, présenté comme presque sans danger.',
             'texte': ('Purdue vend l’<strong>OxyContin</strong> comme moins addictif que les autres antidouleurs. Les médecins '
                       'le prescrivent largement, et des « <strong>usines à pilules</strong> » distribuent des ordonnances '
                       'sans examen : la dépendance entre dans les foyers par la pharmacie.'),
             'legende': ('Un flacon d’oxycodone, la molécule de l’OxyContin, renversé sur une table : des comprimés s’en '
                         'échappent (photo de 2018).'),
             'credit': 'Photo : Cindy Shebley, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2013', 'repere': 'Début de la vague du fentanyl',
             'titre': 'Quand les ordonnances se raréfient, les dépendants passent à l’héroïne, puis au fentanyl.',
             'texte': ('Privés de comprimés, beaucoup se tournent vers l’<strong>héroïne</strong>, moins chère, puis vers le '
                       '<strong>fentanyl</strong>, un opioïde de synthèse si puissant que deux milligrammes peuvent tuer. La '
                       'crise ne vient plus des pharmacies, mais de la rue.'),
             'legende': ('Brattleboro (Vermont), février 2026 : à la bibliothèque municipale, une boîte de sprays de naloxone '
                         'gratuits, l’antidote aux overdoses, et une affiche qui explique comment s’en servir.'),
             'credit': 'Photo : Artaxerxes, CC BY 4.0, via Wikimedia Commons'},
            {'annee': '2015', 'repere': '2 nov. · Les « morts de désespoir » révélées',
             'titre': 'Les opioïdes révèlent aussi une crise sociale, celle des Américains laissés pour compte.',
             'texte': ('La mortalité des Blancs <strong>sans diplôme</strong> d’âge mûr remonte, tués par la drogue, l’alcool et '
                       'le suicide : on parle de « <strong>morts de désespoir</strong> » dans les régions désindustrialisées. '
                       'Aujourd’hui, ce sont les <strong>Amérindiens</strong> qui meurent le plus d’overdose.'),
             'legende': ('Welch (Virginie-Occidentale), juillet 2019 : la rue principale, presque vide, d’une ancienne ville '
                         'minière, avec l’enseigne d’une pharmacie à gauche.'),
             'credit': 'Photo : Aaron F. Stone, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2020', 'repere': '24 nov. · Purdue plaide coupable',
             'titre': 'La justice a fait payer les fabricants, sans envoyer leurs dirigeants en prison.',
             'texte': ('Purdue reconnaît des <strong>crimes fédéraux</strong> et disparaît, remplacée par une société au service '
                       'du public. La famille <strong>Sackler</strong>, propriétaire, paie des milliards aux victimes et aux '
                       'États, mais aucun de ses membres n’est poursuivi au pénal.'),
             'legende': ('Stamford (Connecticut), 16 mars 2024 : l’immeuble de verre en gradins de One Stamford Forum, siège de '
                         'Purdue Pharma.'),
             'credit': 'Photo : WikileaksIntern, CC0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '15 déc. · Le fentanyl, « arme de destruction massive »',
             'titre': 'Le fentanyl a fait de la drogue une question de sécurité nationale.',
             'texte': ('Fabriqué par les <strong>cartels mexicains</strong> avec des produits chimiques venus de Chine, il '
                       'justifie des droits de douane, le classement des cartels parmi les <strong>organisations '
                       'terroristes</strong>, puis du fentanyl comme arme. Les critiques y voient une guerre qui oublie les '
                       'soins.'),
             'legende': ('Nogales (Arizona), 31 janvier 2019 : un chien des douanes pendant la présentation de la plus grosse '
                         'saisie de fentanyl de leur histoire, près de 300 kilos de fentanyl et de méthamphétamine.'),
             'credit': 'Photo : Jerry Glaser, CBP, domaine public, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Morts par overdose en un an', 'grand': '65 724', 'taille': 44,
             'barres': [('2023', '105 007', 105007, 'r'), ('2024', '79 384', 79384, 'e'),
                        ('Juillet 2025 à juin 2026', '65 724', 65724, 'e')],
             'texte': ('Les morts <strong>reculent nettement</strong> depuis 2023, mais restent bien plus nombreuses qu’au '
                       '<strong>début de la crise</strong>.')},
            {'etiquette': 'Ordonnances d’opioïdes pour 100 habitants', 'grand': '81,3',
             'barres': [('2012, le pic', '81,3', 81.3, 'r'), ('2017', '58,7', 58.7, 'e')],
             'texte': ('En 2012, plus de <strong>255 millions</strong> d’ordonnances : plus d’une par adulte. Les médecins '
                       '<strong>prescrivent moins</strong> depuis.')},
            {'etiquette': 'Overdoses dues au fentanyl et aux opioïdes de synthèse, 2024', 'grand': '60 %',
             'barres': [('Toutes les overdoses', '79 384', 79384, 'e'), ('Opioïdes de synthèse', '47 735', 47735, 'r')],
             'texte': ('Six morts sur dix viennent du <strong>fentanyl</strong> et de ses dérivés, fabriqués '
                       '<strong>illégalement</strong>.')},
            {'etiquette': 'Morts par overdose pour 100 000 habitants, 2024', 'grand': '51,6',
             'barres': [('Amérindiens et Autochtones d’Alaska', '51,6', 51.6, 'r'), ('Moyenne du pays', '23,1', 23.1, 'e')],
             'texte': ('Plus de <strong>deux fois</strong> la moyenne : la crise frappe d’abord les <strong>communautés '
                       'les plus fragiles</strong>.')},
        ],
        'dates_s': 'la plus récente en premier : l’État reprend-il la main ?',
        'sens': {'v': '▲ La riposte avance', 'r': '▼ La riposte échoue ou recule'},
        'dates': [
            {'date': '1er mai 2026', 'sens': 'v', 'titre': 'Les Sackler passent à la caisse',
             'texte': ('Le plan de <strong>7,4 milliards de dollars</strong> entre en vigueur : la famille paiera pendant '
                       '15 ans, et une partie ira directement aux <strong>victimes</strong>.')},
            {'date': '27 juin 2024', 'sens': 'r', 'titre': 'La Cour suprême bloque l’accord',
             'texte': ('Par 5 voix contre 4, elle annule le premier plan, qui mettait les Sackler à l’abri de <strong>toute '
                       'poursuite</strong> sans l’accord de toutes les <strong>victimes</strong>.')},
            {'date': '29 mars 2023', 'sens': 'v', 'titre': 'L’antidote sans ordonnance',
             'texte': ('La FDA autorise la vente libre du <strong>Narcan</strong>, un spray de naloxone qui peut '
                       '<strong>sauver une vie</strong> en quelques minutes.')},
            {'date': '24 oct. 2018', 'sens': 'v', 'titre': 'Une grande loi des deux partis',
             'texte': ('Trump signe le <strong>SUPPORT Act</strong>, voté à <strong>98 voix contre 1</strong> au Sénat : plus '
                       'de soins pour les dépendants, plus de contrôles sur le courrier venu de l’étranger.')},
            {'date': '10 mai 2007', 'sens': 'r', 'titre': 'Une première condamnation sans effet',
             'texte': ('Purdue plaide coupable d’avoir <strong>trompé</strong> sur les risques de l’OxyContin et paie environ '
                       '600 millions de dollars, mais ses <strong>ventes continuent</strong>.')},
        ],
        'article_resume': ('Trump reçoit Xi Jinping : la trêve commerciale tient, avec des droits de douane réduits en échange '
                           'd’<strong>engagements chinois</strong> sur les terres rares et sur le <strong>fentanyl</strong>.'),
        'sources': [
            {'date': '16 nov. 2026',
             'texte': ('Sur un an, jusqu’à juin 2026, les morts par overdose tombent à <strong>65 724</strong>, le plus bas '
                       'niveau depuis <strong>2016</strong>.')},
            {'date': '29 janv. 2026',
             'texte': ('En 2024, les overdoses reculent de <strong>26 %</strong>, la plus forte baisse en dix ans, surtout '
                       'celles dues au <strong>fentanyl</strong>.')},
            {'date': '16 juin 2025',
             'texte': ('Purdue et les Sackler signent un nouvel accord de <strong>7,4 milliards</strong>, un an après le '
                       'refus de la <strong>Cour suprême</strong>.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 28 · 5-minute read',
        'maj': '8 December 2026',
        'titre_h1': 'The opioid crisis',
        'h1_taille': 62,
        'intro': ('Opioids are <strong>painkillers</strong> made from opium or in a laboratory, from morphine to fentanyl. They '
                  'relieve pain, but quickly create <strong>dependence</strong>, and too strong a dose stops breathing. Since the '
                  'late 1990s, their misuse has killed hundreds of thousands of Americans, in big cities and in the countryside '
                  'alike: it is often described as the worst <strong>drug crisis</strong> in the country’s history. The issue '
                  'forces a choice: should addiction be treated as an <strong>illness</strong> to cure, or as a crime to '
                  'punish?'),
        'citation': ('“We can be the generation that ends the opioid '
                     '<span style="white-space:nowrap">epidemic.”</span>'),
        'citation_src': ('Donald Trump, speech at the White House declaring a public health emergency, 26 October 2017'),
        'heros_alt': ('A woman holds a handwritten sign and a photo of a young man, in front of a large red “U” and trees'),
        'heros_legende': ('May 2015, during National Prevention Week: a mother holds a portrait of her son Ian, who died of an '
                          'overdose at 22, and a sign telling his story.'),
        'heros_credit': 'Photo: SAMHSA, public domain, via Wikimedia Commons',
        'idees': [
            {'annee': '1996', 'repere': 'OxyContin is launched',
             'titre': 'The crisis began with a legal drug, sold as almost harmless.',
             'texte': ('Purdue marketed <strong>OxyContin</strong> as less addictive than other painkillers. Doctors prescribed it '
                       'widely, and “<strong>pill mills</strong>” handed out prescriptions without examinations: addiction '
                       'entered homes through the pharmacy.'),
             'legende': ('A bottle of oxycodone, the molecule in OxyContin, tipped over on a table: pills spill out of it '
                         '(photo from 2018).'),
             'credit': 'Photo: Cindy Shebley, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2013', 'repere': 'The fentanyl wave begins',
             'titre': 'When prescriptions dried up, addicts turned to heroin, then to fentanyl.',
             'texte': ('Cut off from pills, many turned to <strong>heroin</strong>, which was cheaper, then to '
                       '<strong>fentanyl</strong>, a synthetic opioid so powerful that two milligrams can kill. The crisis no '
                       'longer comes from pharmacies, but from the street.'),
             'legende': ('Brattleboro, Vermont, February 2026: at the public library, a box of free naloxone sprays, the antidote '
                         'to overdoses, and a poster explaining how to use them.'),
             'credit': 'Photo: Artaxerxes, CC BY 4.0, via Wikimedia Commons'},
            {'annee': '2015', 'repere': '2 Nov. · “Deaths of despair” come to light',
             'titre': 'Opioids also reveal a social crisis, that of the Americans left behind.',
             'texte': ('Death rates rose among middle-aged white Americans <strong>without a degree</strong>, killed by drugs, '
                       'alcohol and suicide: people speak of “<strong>deaths of despair</strong>” in deindustrialized regions. '
                       'Today, <strong>Native Americans</strong> are the most likely to die of an overdose.'),
             'legende': ('Welch, West Virginia, July 2019: the almost empty main street of a former mining town, with a drugstore '
                         'sign on the left.'),
             'credit': 'Photo: Aaron F. Stone, CC BY-SA 4.0, via Wikimedia Commons'},
            {'annee': '2020', 'repere': '24 Nov. · Purdue pleads guilty',
             'titre': 'The courts made the drugmakers pay, without sending their leaders to prison.',
             'texte': ('Purdue admitted to <strong>federal crimes</strong> and was dissolved, replaced by a company serving the '
                       'public. The <strong>Sackler</strong> family, its owners, is paying billions to victims and states, but '
                       'none of its members faced criminal charges.'),
             'legende': ('Stamford, Connecticut, 16 March 2024: the stepped glass building of One Stamford Forum, the '
                         'headquarters of Purdue Pharma.'),
             'credit': 'Photo: WikileaksIntern, CC0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '15 Dec. · Fentanyl, a “weapon of mass destruction”',
             'titre': 'Fentanyl has turned drugs into a matter of national security.',
             'texte': ('Made by <strong>Mexican cartels</strong> with chemicals from China, it is used to justify tariffs, the '
                       'listing of cartels as <strong>terrorist organizations</strong>, then of fentanyl as a weapon. Critics '
                       'see a war that forgets about treatment.'),
             'legende': ('Nogales, Arizona, 31 January 2019: a customs dog during the presentation of the largest fentanyl '
                         'seizure in the agency’s history, nearly 300 kilos of fentanyl and methamphetamine.'),
             'credit': 'Photo: Jerry Glaser, CBP, public domain, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Overdose deaths in one year', 'grand': '65,724', 'taille': 44,
             'barres': [('2023', '105,007', 105007, 'r'), ('2024', '79,384', 79384, 'e'),
                        ('July 2025 to June 2026', '65,724', 65724, 'e')],
             'texte': ('Deaths have <strong>fallen sharply</strong> since 2023, but remain far higher than at the '
                       '<strong>start of the crisis</strong>.')},
            {'etiquette': 'Opioid prescriptions per 100 people', 'grand': '81.3',
             'barres': [('2012, the peak', '81.3', 81.3, 'r'), ('2017', '58.7', 58.7, 'e')],
             'texte': ('In 2012, more than <strong>255 million</strong> prescriptions: more than one per adult. Doctors have '
                       '<strong>prescribed less</strong> since then.')},
            {'etiquette': 'Overdoses from fentanyl and synthetic opioids, 2024', 'grand': '60%',
             'barres': [('All overdoses', '79,384', 79384, 'e'), ('Synthetic opioids', '47,735', 47735, 'r')],
             'texte': ('Six deaths in ten come from <strong>fentanyl</strong> and its analogues, made '
                       '<strong>illegally</strong>.')},
            {'etiquette': 'Overdose deaths per 100,000 people, 2024', 'grand': '51.6',
             'barres': [('American Indians and Alaska Natives', '51.6', 51.6, 'r'), ('National average', '23.1', 23.1, 'e')],
             'texte': ('More than <strong>twice</strong> the average: the crisis hits the <strong>most vulnerable '
                       'communities</strong> first.')},
        ],
        'dates_s': 'most recent first: is the state taking back control?',
        'sens': {'v': '▲ The response moves forward', 'r': '▼ The response fails or goes backward'},
        'dates': [
            {'date': '1 May 2026', 'sens': 'v', 'titre': 'The Sacklers pay up',
             'texte': ('The <strong>$7.4 billion</strong> plan takes effect: the family will pay over 15 years, and part of the '
                       'money will go directly to <strong>victims</strong>.')},
            {'date': '27 June 2024', 'sens': 'r', 'titre': 'The Supreme Court blocks the deal',
             'texte': ('By 5 votes to 4, it strikes down the first plan, which shielded the Sacklers from <strong>all '
                       'lawsuits</strong> without the consent of every <strong>victim</strong>.')},
            {'date': '29 Mar. 2023', 'sens': 'v', 'titre': 'The antidote without a prescription',
             'texte': ('The FDA approves over-the-counter sales of <strong>Narcan</strong>, a naloxone spray that can '
                       '<strong>save a life</strong> within minutes.')},
            {'date': '24 Oct. 2018', 'sens': 'v', 'titre': 'A major bipartisan law',
             'texte': ('Trump signs the <strong>SUPPORT Act</strong>, passed <strong>98 to 1</strong> in the Senate: more '
                       'treatment for addicts, more checks on mail coming from abroad.')},
            {'date': '10 May 2007', 'sens': 'r', 'titre': 'A first conviction with no effect',
             'texte': ('Purdue pleads guilty to <strong>misleading</strong> people about the risks of OxyContin and pays about '
                       '$600 million, but its <strong>sales go on</strong>.')},
        ],
        'article_resume': ('Trump hosts Xi Jinping: the trade truce holds, with lower tariffs in exchange for <strong>Chinese '
                           'commitments</strong> on rare earths and on <strong>fentanyl</strong>.'),
        'sources': [
            {'date': '16 Nov. 2026',
             'texte': ('Over the year to June 2026, overdose deaths fall to <strong>65,724</strong>, the lowest level since '
                       '<strong>2016</strong>.')},
            {'date': '29 Jan. 2026',
             'texte': ('In 2024, overdoses fall by <strong>26%</strong>, the biggest drop in ten years, above all those caused '
                       'by <strong>fentanyl</strong>.')},
            {'date': '16 June 2025',
             'texte': ('Purdue and the Sacklers sign a new <strong>$7.4 billion</strong> deal, a year after the '
                       '<strong>Supreme Court</strong> said no.')},
        ],
    },
}
