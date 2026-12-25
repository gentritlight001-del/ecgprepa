"""Mode focus « Le manuel » : HGG 1re année, chapitre 8. {auteur}, [[notion]].
Tout vient du cours du chapitre. Appliquer : python3 outils/focus-hgg/generer.py hgg1-chapitre8"""
PAGE = 'premiere_annee/hgg/chapitre-8/chapitre-8-hgg.html'
Q = 'Comment la guerre change-t-elle de visage depuis 2001, et quel ordre mondial succède à la Pax Americana ?'

PARTIES = [('De nouvelles formes de conflictualités',
  'La guerre sort du duel entre États : elle devient interne, irrégulière, hybride, économique et numérique.'),
 ('Un monde polycentrique',
  "L'ordre américain s'affaiblit, la Chine et les émergents montent, la Russie conteste : aucun ordre nouveau ne s'impose.")]

SP = [{'n': 'I.1',
  'titre': 'Les mutations de la conflictualité',
  'idee': 'La guerre oppose de moins en moins deux armées régulières, mais son but reste politique.',
  'photo': ("images/wagner-centrafrique-2.webp", "50% 78%", "Centrafrique, octobre 2022 : des mercenaires russes du groupe Wagner."),
  'points': [("Qu'est-ce qu'une guerre ?",
              'Pour {Gaston Bouthoul}, « la lutte armée et sanglante entre groupements organisés ». Pour {Clausewitz} (1832), un duel entre États, '
              "qui continue la politique « par d'autres moyens »."),
             ('Des guerres internes, mais internationalisées',
              "La plupart éclatent à l'intérieur d'un pays, avec des puissances étrangères en soutien : Syrie (2011), Yémen (2014), Soudan (2023)."),
             ('Des guerres irrégulières',
              '{Stéphane Rosière} y voit une [[triple asymétrie]] : des acteurs, des buts et des moyens. Exemple : les mercenaires de Wagner en '
              'Centrafrique.'),
             ('Un monde plus violent ?',
              '{Pinker} (2011) dit que la violence recule, {Kaplan} (1994) annonçait le chaos. En 2025, on compte 65 conflits, un record depuis '
              '1946.')],
  'mot': ('Guerre hybride',
          "« Combinaison en une seule stratégie » de la guerre régulière et irrégulière ({Élie Tenenbaum}). Exemple : l'Ukraine, avec tranchées, "
          'mercenaires et cyberattaques.'),
  'dates': [('2023', 'Soudan'), ('2014', 'Yémen'), ('2011', 'Syrie')],
  'auteur': ('images/portrait-clausewitz.webp', 'Clausewitz', "La guerre continue la politique « par d'autres moyens ».")},
 {'n': 'I.2',
  'titre': 'De « nouveaux » facteurs de conflits',
  'idee': "Ressources, climat et religion nourrissent les guerres. Aucun n'est vraiment nouveau, aucun n'agit seul.",
  'photo': ('images/lac-tchad-2018.webp', '50% 45%', 'Le lac Tchad vu par satellite, juin 2018.'),
  'points': [('Les ressources',
              'Au Biafra (1967-1970), une région pétrolière quitte le Nigeria. Le blocus fait de la famine une arme : de 500 000 à 2 millions de '
              'morts.'),
             ('Le climat, un catalyseur',
              'Il aggrave des fragilités. Le lac Tchad a perdu près de 90 % de sa surface, Boko Haram en profite. En Syrie, la sécheresse de '
              "2006-2010 pousse jusqu'à 1,5 million de paysans vers les villes."),
             ('Le religieux',
              '{Huntington} (1996) prédit un [[choc des civilisations]], thèse jugée trop simple. {Walzer} montre comment des révolutions laïques '
              'finissent en contre-révolutions religieuses, comme en Algérie.')],
  'mot': ('À retenir', 'Près de la moitié des conflits restent des luttes pour le pouvoir : la cause première est politique.'),
  'dates': [('2006-2010', 'sécheresse en Syrie'), ('1996', '« Le Choc des civilisations »'), ('1967-1970', 'guerre du Biafra')]},
 {'n': 'I.3',
  'titre': "L'extension du domaine de la guerre",
  'idee': "L'économie et le numérique deviennent des champs de bataille.",
  'photo': ('images/tsmc-fab18-2025.webp', '40% 55%', "L'usine Fab 18 de TSMC à Tainan, à Taïwan, mai 2025."),
  'points': [("L'économie, une arme",
              'Sanctions, contrôle des technologies, droits de douane : ceux des États-Unis sur la Chine montent à 145 % en avril 2025. Pékin répond '
              'avec ses terres rares.'),
             ('La guerre des puces',
              "{Chris Miller} (2022) y voit le « nouveau pétrole ». Taïwan fabrique plus de 90 % des plus avancées : c'est son [[bouclier de "
              'silicium]].'),
             ('Les cyberattaques',
              'Estonie paralysée (2007), centrifugeuses iraniennes détruites par Stuxnet (2010), WannaCry (2017), attribué à la Corée du Nord.'),
             ('Peut-on parler de cyberguerre ?',
              "Non pour {Thomas Rid} : c'est de l'espionnage ou du sabotage. Oui pour {John Stone} : la guerre change de forme.")],
  'mot': ('Géoéconomie', 'La « grammaire du commerce » au service des « logiques de la guerre » ({Edward Luttwak}, 1990).'),
  'dates': [('2025', '145 % de droits de douane'), ('2022', 'CHIPS Act américain'), ('2010', 'virus Stuxnet'), ('2007', 'Estonie paralysée')]},
 {'n': 'II.1',
  'titre': "L'ordre américain contesté",
  'idee': "Depuis 2001, les États-Unis s'usent dans leurs guerres et changent de cap à chaque président.",
  'photo': ('images/kaboul-2021.webp', '60% 60%', 'Aéroport de Kaboul, 21 août 2021 : des civils fuient le pays.'),
  'points': [('Bush : agir seul',
              "Après le 11 septembre, guerre en Afghanistan, puis en Irak (2003) sans mandat de l'ONU, au nom de la [[guerre préventive]]."),
             ('Obama : agir ensemble',
              "Discours du Caire (2009), pivot vers l'Asie (2012), accord sur le nucléaire iranien (2015) : c'est le [[multilatéralisme]]."),
             ('Trump : America First',
              "Une [[diplomatie transactionnelle]] : droits de douane, 5 % du PIB demandés à l'OTAN, capture de Maduro et guerre contre l'Iran en "
              '2026.'),
             ('Le bilan',
              'Plus de 8 000 milliards de dollars, et les talibans de retour à Kaboul en 2021. {Bertrand Badie} : la force gagne des batailles, pas '
              'la paix.')],
  'mot': ('Smart power',
          'Alterner la contrainte (hard power) et la séduction (soft power). Le terme est lancé par {Suzanne Nossel} en 2004, puis repris par '
          '{Joseph Nye}.'),
  'dates': [('2021', 'Kaboul retombe'), ('2015', "accord avec l'Iran"), ('2003', "guerre d'Irak"), ('2001', '11 septembre')],
  'auteur': ('images/portrait-badie-2.webp', 'Bertrand Badie', 'La force gagne des batailles, pas la paix.')},
 {'n': 'II.2',
  'titre': 'Le poids croissant des émergents',
  'idee': "Ils veulent plus de place dans l'ordre mondial, pas forcément le détruire.",
  'photo': ('images/port-yangshan.webp', '50% 45%', 'Le port de Yangshan, au large de Shanghai : la Chine tire les émergents.'),
  'points': [('Des BRIC aux BRICS+',
              "L'acronyme est inventé par {Jim O'Neill} en 2001. Premier sommet en 2009, élargissement en 2024 et 2025. En parité de pouvoir "
              "d'achat, ils pèsent plus que le G7."),
             ('Réformer plutôt que détruire',
              'Washington parle de [[puissances révisionnistes]] pour la Chine et la Russie. La plupart des émergents veulent surtout réformer les '
              'institutions nées en 1945.'),
             ('Un Sud global divisé',
              "Il dénonce le [[double standard]] de l'Occident, entre l'Ukraine et Gaza. Mais il réunit des anti-occidentaux, des non-alignés et des "
              "opportunistes comme l'Inde.")],
  'mot': ('Sud global', "Pays qui dénoncent le « double standard » de l'Occident, mais restent divisés."),
  'dates': [('2024-2025', 'élargissement'), ('2011', 'Afrique du Sud'), ('2009', 'premier sommet'), ('2001', 'le mot BRIC')]},
 {'n': 'II.3',
  'titre': "L'affirmation de la puissance chinoise",
  'idee': "La Chine a presque tous les attributs d'une grande puissance, et le montre en mer.",
  'photo': ('images/fiery-cross-2020.webp', '50% 50%', 'Le récif de Fiery Cross, devenu une base chinoise, 2020.'),
  'points': [('Une puissance complète',
              'Deuxième économie du monde depuis 2010, premier exportateur, deuxième budget militaire, 620 ogives. Le plan [[Made in China 2025]] '
              'vise dix secteurs stratégiques.'),
             ('Les Nouvelles Routes de la soie',
              "Depuis 2013, des ports et des voies ferrées relient l'Asie, l'Europe et l'Afrique, au risque d'endetter les partenaires."),
             ('Une mer revendiquée', 'Pékin réclame presque toute la mer de Chine méridionale, malgré la sentence arbitrale de 2016.'),
             ('Des îles artificielles',
              'À Fiery Cross, un récif est devenu une base avec une piste de 3 000 mètres. La pression monte aussi sur Taïwan.')],
  'mot': ('Chinamérique', "Pour {Niall Ferguson}, les deux économies sont si liées qu'elles ne pourraient se faire la guerre sans se détruire."),
  'dates': [('2016', 'sentence arbitrale'), ('2015', 'Made in China 2025'), ('2013', 'Routes de la soie'), ('2010', '2e économie du monde')]},
 {'n': 'II.4',
  'titre': 'Le retour des tensions entre grandes puissances',
  'idee': 'Le monde se réarme au moment où les règles disparaissent.',
  'photo': ('images/mer-rouge-2024.webp', '50% 60%', "Silos de missiles d'un navire britannique, février 2024."),
  'points': [('Un réarmement général',
              "2 887 milliards de dollars en 2025, onzième année de hausse. Les États-Unis pèsent un tiers du total, et l'Europe augmente ses "
              'dépenses de 14 %.'),
             ('La fin du contrôle des armes',
              'De 64 000 ogives vers 1985 à 12 200 en 2026. Mais New START expire le 5 février 2026 : plus aucun traité ne limite les arsenaux russe '
              'et américain.'),
             ('La guerre est-elle inévitable ?',
              '{Graham Allison} décrit le [[piège de Thucydide]] : douze guerres sur seize cas où une puissance en rattrape une autre. {Pierre '
              "Grosser} répond que la dissuasion peut l'empêcher.")],
  'mot': ('Interrègne',
          "« L'ancien meurt et le nouveau ne peut pas naître » ({Antonio Gramsci}, vers 1930) : un ordre s'affaiblit, aucun autre ne le remplace."),
  'dates': [('2026', 'fin de New START'), ('2023', 'Moscou le suspend'), ('2019', 'fin du traité INF')],
  'auteur': ('images/portrait-allison-2.webp', 'Graham Allison', 'Une puissance en rattrape une autre : la guerre menace.')},
 {'n': 'II.5',
  'titre': 'Les nouvelles ambitions de la Russie',
  'idee': "Poutine veut un monde multipolaire et l'impose par la force chez ses voisins.",
  'photo': ('images/munich-2007.webp', '70% 12%', 'Vladimir Poutine à Munich, 10 février 2007.'),
  'points': [("Contester l'Amérique",
              "À Munich, en février 2007, Poutine dénonce l'hégémonie américaine. Les révolutions de couleur lui sont inacceptables dans son "
              '[[étranger proche]].'),
             ('Intervenir par la force',
              "Géorgie (2008), Syrie (2015), puis invasion de l'Ukraine en 2022, la plus grande guerre en Europe depuis 1945."),
             ('Annexer', "La Crimée est prise à l'Ukraine en 2014."),
             ('Peser autrement',
              "Le gaz sert de pression, mais sa part dans les importations de l'Union tombe de 45 % en 2021 à 19 % en 2024. Wagner, devenu Africa "
              'Corps, agit en Afrique.')],
  'mot': ('Russkiy Mir', 'Le « monde russe » : une fondation créée en 2007 pour diffuser la langue et la culture russes.'),
  'dates': [('2022', "invasion de l'Ukraine"), ('2015', 'Syrie'), ('2014', 'Crimée'), ('2008', 'Géorgie'), ('2007', 'discours de Munich')]}]

FIN = ('Vers quel ordre mondial ?',
 [('Multipolaire', 'Une hiérarchie de puissances, les États-Unis en tête, la Chine derrière ({Olivier Schmitt}).'),
  ('Bipolaire', "Tout s'organise autour de la rivalité entre Washington et Pékin."),
  ('A-polaire', 'La puissance se disperse entre États, entreprises et géants du numérique ({Thomas Gomart}).')],
 "La guerre a changé de formes et l'ordre américain s'use sans être remplacé : le monde n'est pas livré au chaos, il traverse un interrègne.")
