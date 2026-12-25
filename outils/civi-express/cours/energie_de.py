"""Cours complet « La transition énergétique » (fiche 19 de l'Allemagne), contenu bilingue (fr, de).

Construit par `python3 outils/civi-express/cours/bati.py energie_de`. Base : ancien chapitre civi-de-9 (historique git),
articles du site (Ultranet, réserve de gaz, plafond des carburants, déchets nucléaires) et recherches de décembre 2026 (BDEW et ZSW :
part des renouvelables 2026 ; UBA : émissions 2025 ; loi de modernisation des bâtiments et loi sur les nouvelles centrales, juillet 2026).
"""
IM = 'images/'
A = '../../../../actualites/de/images/'
H = '../../../../premiere_annee/hgg/chapitre-15/images/'

META = dict(fichier='la-transition-energetique', langue='allemand', dossier='allemagne', fil=('Allemagne', 'La transition énergétique'),
  titre=("La transition énergétique · Civilisation germanophone", "Die Energiewende · Landeskunde"),
  og="La transition énergétique", photo=A + 'allemagne-dechets-nucleaires-bge-stockage-2026.webp', pays='Allemagne', accent='#3b7a22', gauche=3,
  desc=("Cours complet sur l'Energiewende : antinucléaire, sortie de l'atome et du charbon, renouvelables, crise du gaz, chauffage, "
        "climat et coûts, avec 10 mots pour ta copie."))

HERO = dict(h1size=50,
  kick=('Civilisation germanophone · Allemagne · Fiche 19', 'Landeskunde · Deutschland · Blatt 19'),
  h1=('La transition<br>énergétique', 'Die<br>Energiewende'),
  chapo=("Sortir à la fois du <strong>nucléaire</strong> et du <strong>charbon</strong> pour vivre du vent et du soleil : c'est le pari de l'<strong>Energiewende</strong>. L'électricité est déjà largement renouvelable, mais le chauffage et les transports traînent, les réseaux manquent et le prix de l'énergie pèse sur les ménages et l'industrie.",
         "Zugleich aus <strong>Atom</strong> und <strong>Kohle</strong> aussteigen und von Wind und Sonne leben: Das ist das Wagnis der <strong>Energiewende</strong>. Der Strom ist schon überwiegend erneuerbar, doch Wärme und Verkehr hinken, Netze fehlen, und teure Energie belastet Haushalte und Industrie."),
  quote=("« Fukushima a changé mon attitude envers <span style=\"white-space: nowrap\">le nucléaire. »</span>",
         "„Fukushima hat meine Haltung zur <span style=\"white-space: nowrap\">Kernenergie verändert.“</span>"),
  qsrc=("Angela Merkel, devant le Bundestag, 9 juin 2011", "Angela Merkel im Bundestag, 9. Juni 2011"),
  img=A + 'allemagne-dechets-nucleaires-bge-stockage-2026.webp',
  alt=("Deux tours de refroidissement qui fument au-dessus d'une plaine", "Zwei dampfende Kühltürme über einer Ebene"),
  cap=("Des tours de refroidissement : le système électrique d'hier, que l'Allemagne veut remplacer.", "Kühltürme: das Stromsystem von gestern, das Deutschland ersetzen will."),
  ess=(("L'essentiel en 3 idées", 'Das Wichtigste in 3 Punkten'), [
    (("Deux sorties à la fois", "Doppelter Ausstieg"), ("Plus de nucléaire depuis 2023, plus de charbon au plus tard en 2038.", "Seit 2023 kein Atomstrom, Kohle spätestens 2038.")),
    (("Le vent et le soleil", "Wind und Sonne"), ("Plus de la moitié de l'électricité est renouvelable.", "Mehr als die Hälfte des Stroms ist erneuerbar.")),
    (("Un coût disputé", "Ein umstrittener Preis"), ("Réseaux, gaz et chauffage divisent le pays.", "Netze, Gas und Heizung spalten das Land.")),
  ]),
)

CHAPS = [
dict(
  t=("Une idée née de la contestation", "Eine Idee aus dem Protest"),
  subs=[
    (("L'antinucléaire des années 1970", "Die Anti-Atom-Bewegung"),
     ["Après le choc pétrolier de 1973, l'Allemagne de l'Ouest mise sur le nucléaire. La contestation est massive : en 1975, des agriculteurs et des militants occupent le site de <strong>Wyhl</strong>, et la centrale n'est jamais construite. De ce mouvement naissent en 1980 le parti des <strong>Verts</strong> et l'idée d'une économie fondée sur la sobriété et les énergies renouvelables, déjà appelée Energiewende.",
      "Nach der Ölkrise 1973 setzt Westdeutschland auf Kernkraft. Der Widerstand ist groß: 1975 besetzen Bauern und Aktivisten den Bauplatz in <strong>Wyhl</strong>, das Kraftwerk wird nie gebaut. Aus der Bewegung entstehen 1980 die <strong>Grünen</strong> und die Idee einer Wirtschaft, die spart und auf erneuerbare Energien setzt, die man schon damals mit dem Wort Energiewende bezeichnete."]),
    (("La loi qui lance l'éolien et le solaire", "Das Gesetz für Wind und Sonne"),
     ["En 2000, la coalition SPD-Verts de Gerhard Schröder vote la loi sur les énergies renouvelables, l'<strong>EEG</strong>. Elle garantit pendant vingt ans un tarif d'achat à ceux qui produisent de l'électricité verte et leur donne la priorité sur le réseau. Le succès est spectaculaire : des agriculteurs et des ménages deviennent producteurs, et les coûts du solaire baissent dans le monde entier.",
      "2000 beschließt die rot-grüne Koalition unter Gerhard Schröder das Erneuerbare-Energien-Gesetz, das <strong>EEG</strong>. Es garantiert zwanzig Jahre lang eine feste Vergütung für Ökostrom und Vorrang im Netz. Der Erfolg ist enorm: Bauern und Haushalte werden zu Stromerzeugern, und die Technik für Solaranlagen wird in der ganzen Welt immer billiger."]),
    (("Un succès à double tranchant", "Ein zweischneidiger Erfolg"),
     ["Ce soutien a longtemps été payé par une <strong>surtaxe</strong> sur la facture d'électricité, qui a renchéri le courant des ménages avant d'être supprimée en 2022. Une partie de l'industrie solaire allemande a ensuite été balayée par les fabricants chinois. L'Allemagne a créé un marché mondial, mais elle n'en a pas gardé tous les emplois : une leçon souvent rappelée.",
      "Bezahlt wurde das lange über eine <strong>Umlage</strong> auf der Stromrechnung, die den Strom für Haushalte verteuerte und 2022 abgeschafft wurde. Ein Teil der deutschen Solarindustrie ging an chinesischen Herstellern zugrunde. Deutschland hat einen Weltmarkt geschaffen, aber nicht alle Arbeitsplätze behalten, eine oft erzählte Lehre."]),
  ],
  side=[
    ('texte', ('Un mouvement qui grandit', 'Eine wachsende Bewegung'),
       [('1976 : affrontements autour du site de Brokdorf.', '1976: Proteste in Brokdorf.'),
        ('1979 : l\'accident de Three Mile Island, aux États-Unis.', '1979: Unfall in Three Mile Island (USA).'),
        ('1986 : Tchernobyl ravive la peur.', '1986: Tschernobyl schürt die Angst.'),
        ('1991 : premier tarif d\'achat.', '1991: erste Einspeisevergütung.'),
        ('1998 : SPD et Verts arrivent au pouvoir.', '1998: Rot-Grün kommt an die Macht.')],
       ('Repères', 'Eckdaten')),
    ('fig', H + 'eolien-horns-rev.webp', ("Une rangée d'éoliennes en mer, vue depuis des dunes", "Eine Reihe von Windrädern im Meer, von Dünen aus gesehen"),
       ("Un parc éolien en mer, ici Horns Rev au Danemark, l'un des premiers grands du genre.", "Ein Offshore-Windpark, hier Horns Rev in Dänemark, einer der ersten großen.")),
  ],
  ret=("La transition vient d'un mouvement citoyen, puis d'une loi qui a rendu les renouvelables rentables.",
       "Die Wende kommt aus der Bürgerbewegung und aus einem Gesetz, das Ökostrom rentabel machte."),
),
dict(
  t=("Sortir du nucléaire et du charbon", "Atom- und Kohleausstieg"),
  subs=[
    (("Fukushima et le revirement", "Fukushima und die Kehrtwende"),
     ["En 2010, Angela Merkel prolonge la durée de vie des centrales. Quelques mois plus tard, l'accident de <strong>Fukushima</strong>, en mars 2011, provoque un revirement : huit réacteurs sont arrêtés aussitôt et le Bundestag vote la sortie complète. Les trois derniers s'arrêtent le 15 avril 2023, après un court sursis pendant la crise du gaz. Le débat sur ce choix n'est jamais vraiment clos.",
      "2010 verlängert Angela Merkel die Laufzeiten. Wenige Monate später löst der Unfall von <strong>Fukushima</strong> im März 2011 eine Kehrtwende aus: Acht Reaktoren gehen sofort vom Netz, der Bundestag beschließt den Ausstieg. Die letzten drei werden am 15. April 2023 abgeschaltet, nach kurzem Aufschub in der Gaskrise. Der Streit darüber ist nie ganz verstummt."]),
    (("Le charbon, la deuxième sortie", "Die Kohle, der zweite Ausstieg"),
     ["Une loi de 2020 fixe la fin du <strong>charbon</strong> au plus tard en 2038, après des mois de négociation entre État, entreprises, syndicats et associations. En Rhénanie, un accord avance la date à 2030 pour les centrales de RWE. Dans les régions minières, comme la <strong>Lusace</strong> à l'Est, la promesse de nouveaux emplois est jugée avec méfiance.",
      "Ein Gesetz von 2020 legt das Ende der <strong>Kohle</strong> spätestens auf 2038 fest, nach langen Verhandlungen von Staat, Firmen, Gewerkschaften und Verbänden. Im Rheinland zieht ein Abkommen das Datum für RWE auf 2030 vor. In Kohleregionen wie der <strong>Lausitz</strong> im Osten werden neue Jobversprechen misstrauisch beäugt."]),
    (("Les déchets, un héritage long", "Atommüll als Erbe"),
     ["Arrêter les réacteurs ne fait pas disparaître le problème des <strong>déchets radioactifs</strong>. L'Allemagne cherche encore un site de stockage définitif en profondeur. La recherche, menée par une société publique, a longtemps buté sur la contestation, notamment à Gorleben. En 2026, la zone étudiée a été nettement réduite, mais la décision finale reste lointaine.",
      "Das Abschalten löst das Problem des <strong>Atommülls</strong> nicht. Deutschland sucht noch immer ein Endlager in der Tiefe. Die Suche einer staatlichen Gesellschaft scheiterte lange am Protest, etwa in Gorleben. 2026 wurde das untersuchte Gebiet deutlich verkleinert, doch die endgültige Entscheidung ist noch weit entfernt."]),
  ],
  side=[
    ('lignes', ("Part du nucléaire dans l'électricité", "Anteil der Kernkraft am Strom"),
       [(("2000", "2000"), "29 %", 100, '#b3282d'), (("2010", "2010"), "22 %", 76, '#9db4de'), (("2022", "2022"), "6 %", 21, '#1f4e96'), (("2024", "2024"), "0 %", 1, '#14213d')],
       ("AG Energiebilanzen", "AG Energiebilanzen")),
    ('texte', ("Accompagner le charbon", "Den Kohleausstieg abfedern"),
       [("Jusqu'à 40 milliards d'euros pour les régions minières jusqu'en 2038.", "Bis zu 40 Milliarden Euro für die Kohleregionen bis 2038."),
        ("Des indemnités pour les exploitants RWE et LEAG.", "Entschädigungen für die Betreiber RWE und LEAG.")],
       ('Loi de 2020', 'Gesetze von 2020')),
  ],
  ret=("L'Allemagne renonce à la fois à l'atome et au charbon, un choix rare parmi les grandes économies.",
       "Deutschland verzichtet zugleich auf Atom und Kohle, eine seltene Wahl unter großen Volkswirtschaften."),
),
dict(
  t=("Le règne du vent et du soleil", "Wind und Sonne an der Macht"),
  subs=[
    (("Une électricité majoritairement verte", "Strom überwiegend grün"),
     ["En 2026, selon les organisations professionnelles de l'énergie, les renouvelables couvrent près de <strong>59 %</strong> de la consommation d'électricité, un record. L'<strong>éolien</strong> est la première source, le solaire progresse très vite. Il y a vingt ans, ces énergies étaient marginales. La loi fixe un objectif de 80 % en 2030, ce qui suppose de continuer à installer à un rythme élevé.",
      "2026 decken laut den Branchenverbänden die Erneuerbaren fast <strong>59 Prozent</strong> des Stromverbrauchs, ein Rekord. Die <strong>Windkraft</strong> ist die wichtigste Quelle, die Solarenergie wächst sehr schnell. Vor zwanzig Jahren spielten sie kaum eine Rolle. Bis 2030 sollen es 80 Prozent sein, was ein hohes Ausbautempo verlangt."]),
    (("Le Nord produit, le Sud consomme", "Norden erzeugt, Süden verbraucht"),
     ["Le vent souffle surtout au nord et en mer, les grandes industries sont au sud et à l'ouest. Il faut donc de nouvelles <strong>lignes à haute tension</strong>. En décembre 2026, Ultranet, première « autoroute électrique » nord-sud, a été mise sous tension ; SuedLink, plus longue, est encore en chantier. Les riverains ont longtemps freiné ces projets.",
      "Der Wind weht vor allem im Norden und auf See, die Industrie sitzt im Süden und Westen. Also braucht es neue <strong>Höchstspannungsleitungen</strong>. Im Dezember 2026 ging Ultranet, die erste „Stromautobahn“ von Norden nach Süden, ans Netz; der längere SuedLink ist noch im Bau. Anwohner haben solche Projekte lange gebremst."]),
    (("Quand il n'y a ni vent ni soleil", "Die Dunkelflaute"),
     ["L'électricité renouvelable varie avec la météo. Les jours sombres et sans vent, la <strong>Dunkelflaute</strong>, il faut d'autres sources : importations, batteries et centrales d'appoint. En juillet 2026, le Parlement a voté une loi pour construire de nouvelles <strong>centrales à gaz</strong>, capables de brûler plus tard de l'hydrogène. Les écologistes craignent de prolonger la dépendance aux fossiles.",
      "Ökostrom schwankt mit dem Wetter. An dunklen, windarmen Tagen, bei <strong>Dunkelflaute</strong>, braucht es Importe, Batterien und Reservekraftwerke. Im Juli 2026 beschloss das Parlament ein Gesetz für neue <strong>Gaskraftwerke</strong>, die später Wasserstoff verbrennen sollen. Umweltschützer fürchten eine verlängerte Abhängigkeit von fossilen Brennstoffen."]),
  ],
  side=[
    ('fig', A + 'allemagne-ultranet-autoroute-electrique-2026.webp', ("Des camions roulent sous des câbles électriques sur une autoroute", "Lastwagen fahren unter Oberleitungen auf einer Autobahn"),
       ("Des camions sous une caténaire sur une autoroute : l'électricité gagne aussi les transports.", "Lkw unter Oberleitungen auf der Autobahn: Strom erobert auch den Verkehr.")),
    ('texte', ("Les futures centrales à gaz", "Die neuen Gaskraftwerke"),
       [("Environ 11 gigawatts attendus d'ici 2031.", "Rund 11 Gigawatt sollen bis 2031 entstehen."),
        ("Premières enchères en septembre 2026.", "Erste Ausschreibung im September 2026."),
        ("Deuxième enchère fin décembre 2026.", "Zweite Ausschreibung Ende Dezember 2026.")],
       ('Loi de juillet 2026', 'Gesetz vom Juli 2026')),
  ],
  ret=("L'électricité est déjà largement verte, mais il faut des réseaux et des réserves pour la sécuriser.",
       "Der Strom ist weitgehend grün, braucht aber Netze und Reserven."),
),
dict(
  t=("Le gaz, talon d'Achille", "Das Gas als Achillesferse"),
  subs=[
    (("La dépendance russe", "Die russische Abhängigkeit"),
     ["Pendant des décennies, l'Allemagne a acheté du gaz à la Russie, jugé fiable et bon marché ; des gazoducs sous la Baltique, <strong>Nord Stream</strong>, renforçaient ce lien. Ses voisins de l'Est avertissaient du risque. Avant la guerre, plus de la moitié du gaz importé venait de Russie, et il servait à chauffer les logements et à faire tourner l'industrie.",
      "Jahrzehntelang kaufte Deutschland Gas in Russland, das als verlässlich und billig galt; Ostseepipelines wie <strong>Nord Stream</strong> stärkten das Band. Die östlichen Nachbarn warnten vor dem Risiko. Vor dem Krieg kam mehr als die Hälfte der Gasimporte aus Russland, zum Heizen und für die Industrie."]),
    (("2022, l'urgence", "2022: der Ernstfall"),
     ["Avec l'invasion de l'Ukraine, les livraisons s'arrêtent et les gazoducs sont sabotés. L'Allemagne économise, aide les ménages et installe en quelques mois des <strong>terminaux de gaz liquéfié</strong>, à commencer par Wilhelmshaven en décembre 2022. La pénurie redoutée est évitée, mais le pays paie cher un gaz venu désormais de Norvège, des Pays-Bas ou des États-Unis.",
      "Mit dem Überfall auf die Ukraine endet die Lieferung, die Pipelines werden sabotiert. Deutschland spart, hilft Haushalten und baut in Monaten <strong>Flüssiggasterminals</strong>, zuerst in Wilhelmshaven im Dezember 2022. Die befürchtete Knappheit bleibt aus, aber das Gas kommt nun teurer aus Norwegen, den Niederlanden oder den USA."]),
    (("2026, un nouveau choc", "2026: ein neuer Schock"),
     ["La guerre en Iran a de nouveau fait flamber les prix du pétrole et du gaz. En novembre 2026, le gouvernement approuve une <strong>réserve stratégique de gaz</strong> et un plafond renforcé pour les carburants. La leçon est constante : tant que les fossiles restent nécessaires, les crises lointaines arrivent jusque dans la facture des ménages et des entreprises.",
      "Der Iran-Krieg lässt Öl- und Gaspreise erneut hochschnellen. Im November 2026 beschließt die Regierung eine <strong>strategische Gasreserve</strong> und einen schärferen Spritpreisdeckel. Die Lehre bleibt: Solange fossile Energie nötig ist, erreichen ferne Krisen die Rechnungen von Haushalten und Betrieben."]),
  ],
  side=[
    ('fig', H + 'tube-nord-stream.webp', ("Un gros tube d'acier gainé de béton au bord de l'eau", "Ein dickes, mit Beton ummanteltes Stahlrohr am Wasser"),
       ("Un tronçon de tube du gazoduc Nord Stream, exposé à Kotka, en Finlande : le symbole d'un lien rompu avec Moscou.", "Ein Rohrstück von Nord Stream, ausgestellt in Kotka (Finnland).")),
    ('fig', A + 'allemagne-reserve-strategique-gaz-cabinet-2026.webp', ("Des réservoirs blancs surmontés du drapeau allemand", "Weiße Speichertanks mit deutscher Flagge"),
       ("Des réservoirs sous les couleurs allemandes : la sécurité de l'approvisionnement en énergie est devenue une affaire nationale.", "Speicher unter deutscher Flagge: Energiesicherheit ist Staatssache.")),
  ],
  ret=("La crise de 2022 a prouvé que l'énergie est aussi une question de sécurité et de souveraineté.",
       "Die Krise 2022 zeigte: Energie ist auch eine Frage von Sicherheit und Souveränität."),
),
dict(
  t=("Chauffage, transports et climat", "Wärme, Verkehr und Klima"),
  subs=[
    (("Le chauffage enflamme le débat", "Der Streit ums Heizen"),
     ["En 2023, une loi imposant des chauffages largement renouvelables a déclenché une <strong>vive polémique</strong> : beaucoup de propriétaires craignaient des coûts énormes. En juillet 2026, la coalition actuelle l'a remplacée : l'obligation disparaît et le gaz et le fioul restent autorisés. Ses critiques y voient un recul pour le climat, ses partisans un soulagement pour les ménages.",
      "2023 löste ein Gesetz, das weitgehend erneuerbare Heizungen verlangte, einen <strong>heftigen Streit</strong> aus: Viele Eigentümer fürchteten hohe Kosten. Im Juli 2026 ersetzte die jetzige Koalition es: Die Pflicht entfällt, Gas und Öl bleiben erlaubt. Kritiker sehen darin einen Rückschritt für den Klimaschutz, Befürworter eine Entlastung für die Haushalte."]),
    (("Des progrès inégaux", "Ungleiche Fortschritte"),
     ["Les émissions totales ont presque <strong>stagné</strong> en 2025. L'électricité progresse, mais les bâtiments et les transports réduisent peu les leurs, et la baisse dans l'industrie tient surtout à la faiblesse de la production. La Cour de Karlsruhe avait jugé en 2021 qu'on ne pouvait pas reporter l'effort sur les générations futures : la pression juridique reste forte.",
      "2025 haben die gesamten Emissionen fast <strong>stagniert</strong>. Beim Strom geht es voran, bei Gebäuden und Verkehr kaum, und der Rückgang in der Industrie liegt vor allem an der schwachen Produktion. Das Verfassungsgericht in Karlsruhe urteilte 2021, die Last dürfe nicht auf künftige Generationen verschoben werden: Der rechtliche Druck bleibt hoch."]),
    (("Le prix de la transition", "Der Preis der Wende"),
     ["L'électricité allemande est parmi les plus chères d'Europe pour les ménages, à cause des réseaux et des taxes. L'industrie s'en plaint, et le Parlement a voté la baisse de la <strong>taxe sur l'électricité</strong> pour 2027. La ministre de l'Économie, Katherina Reiche, réclame une transition « plus efficace en coûts ». La question est donc moins de savoir s'il faut changer que qui paie, et à quel rythme.",
      "Strom ist in Deutschland für Haushalte besonders teuer, wegen Netzen und Steuern. Die Industrie klagt, der Bundestag senkt für 2027 die <strong>Stromsteuer</strong>. Wirtschaftsministerin Katherina Reiche verlangt eine „kosteneffiziente“ Wende. Die Frage ist heute weniger, ob man umsteuern soll, sondern wer dafür bezahlt und in welchem Tempo das geschehen soll."]),
  ],
  side=[
    ('lignes', ("Émissions en 2025 (Mt CO₂)", "Emissionen 2025 (Mio. t CO₂)"),
       [(("Énergie", "Energie"), "189", 100, '#14213d'), (("Transports", "Verkehr"), "146", 77, '#1f4e96'), (("Industrie", "Industrie"), "144", 76, '#9db4de'), (("Bâtiments", "Gebäude"), "103", 55, '#3b7a22')],
       ("Agence fédérale de l'environnement", "Umweltbundesamt")),
    ('fig', A + 'allemagne-spritpreisdeckel-plafond-prix-carburants-2026.webp', ("Des voitures à une station-service au crépuscule", "Autos an einer Tankstelle in der Dämmerung"),
       ("Une station-service : le prix à la pompe pèse dans le débat sur l'énergie.", "Eine Tankstelle: Die Preise prägen die Energiedebatte.")),
  ],
  ret=("Le plus dur commence : le chauffage et la route, là où la transition touche directement les ménages.",
       "Jetzt wird es schwer: beim Heizen und im Verkehr, wo die Wende die Menschen direkt trifft."),
),
dict(
  t=("Un modèle pour le monde ?", "Ein Vorbild für die Welt?"),
  subs=[
    (("Deux stratégies en Europe", "Zwei Wege in Europa"),
     ["La France mise sur le <strong>nucléaire</strong>, l'Allemagne sur les renouvelables : cette différence a nourri des querelles à Bruxelles, sur le prix de l'électricité ou sur la place de l'atome dans les financements verts. Les deux pays restent liés par un même marché européen, où l'électricité circule et où les émissions s'achètent sous forme de quotas.",
      "Frankreich setzt auf <strong>Atomkraft</strong>, Deutschland auf Erneuerbare: Darum gab es in Brüssel Streit, etwa über Strompreise oder die Rolle der Kernenergie bei grünen Geldanlagen. Beide Länder bleiben in einem gemeinsamen Markt verbunden, in dem Strom fließt und Emissionen als Zertifikate gehandelt werden."]),
    (("La dépendance à la Chine", "Abhängigkeit von China"),
     ["La transition crée de nouvelles dépendances : la <strong>Chine</strong> domine la fabrication des panneaux solaires, des batteries et le raffinage de nombreux métaux critiques. L'Allemagne échange ainsi en partie un fournisseur de gaz contre un fournisseur de technologies. L'Europe essaie de produire davantage chez elle, mais cela coûte plus cher et prend du temps.",
      "Die Wende schafft neue Abhängigkeiten: <strong>China</strong> beherrscht die Herstellung von Solarmodulen und Batterien sowie die Verarbeitung vieler kritischer Metalle. Deutschland tauscht so teils einen Gaslieferanten gegen einen Technologielieferanten. Europa will mehr selbst produzieren, das aber kostet Geld und Zeit."]),
    (("Un bilan à deux faces", "Eine gemischte Bilanz"),
     ["L'Allemagne prouve qu'une grande économie industrielle peut produire surtout de l'électricité renouvelable. Elle montre aussi les <strong>difficultés</strong> : coûts, réseaux, acceptation locale, divisions politiques, et l'extrême droite qui rejette la politique climatique. Dans une copie, l'Energiewende sert autant d'exemple de volontarisme que de mise en garde.",
      "Deutschland beweist, dass eine große Industrienation überwiegend Ökostrom erzeugen kann. Es zeigt aber auch die <strong>Schwierigkeiten</strong>: Kosten, Netze, Akzeptanz vor Ort, politischer Streit und eine extreme Rechte, die die Klimapolitik ablehnt. In einer Erörterung taugt die Wende als Vorbild und als Warnung."]),
  ],
  side=[
    ('texte', ('Le cadre européen', 'Der europäische Rahmen'),
       [('Depuis 2005, un marché de quotas de CO₂.', 'Seit 2005 gibt es den Emissionshandel.'),
        ('En 2030, au moins 55 % d\'émissions en moins qu\'en 1990.', 'Bis 2030 mindestens 55 Prozent weniger als 1990.'),
        ('En 2050, l\'Union vise la neutralité climatique, objectif inscrit dans la loi européenne.', 'Bis 2050 soll die EU klimaneutral sein, so das EU-Klimagesetz.')],
       ('Règles communes', 'Gemeinsame Regeln')),
    ('texte', ('Un prix pour le carbone', 'Ein Preis für CO₂'),
       [('Depuis 2021, chauffage et carburants paient aussi le CO₂ en Allemagne.', 'Seit 2021 kostet CO₂ auch beim Heizen und Tanken.'),
        ('En 2026, entre 55 et 65 euros la tonne.', '2026 zwischen 55 und 65 Euro je Tonne.')],
       ('Commerce national des émissions', 'Nationaler Emissionshandel')),
  ],
  ret=("La transition allemande est un laboratoire : réussie pour l'électricité, inachevée pour le reste.",
       "Die Energiewende ist ein Labor: gelungen beim Strom, unvollendet beim Rest."),
),
]

MOTS = [('die Energiewende', 'la transition énergétique'), ('der Atomausstieg', 'la sortie du nucléaire'),
        ('die Kohle', 'le charbon'), ('die erneuerbaren Energien', 'les énergies renouvelables'),
        ('die Windkraft', 'l\'énergie éolienne'), ('das Stromnetz', 'le réseau électrique'),
        ('die Versorgungssicherheit', "la sécurité d'approvisionnement"), ('das Endlager', 'le site de stockage définitif'),
        ('die Klimaneutralität', 'la neutralité climatique'), ('der Strompreis', "le prix de l'électricité")]

ARTICLE = dict(href='../../../../actualites/de/articles/allemagne-ultranet-autoroute-electrique-2026.html',
  img=A + 'allemagne-ultranet-autoroute-electrique-2026.webp',
  alt=("Image de l'article sur Ultranet", "Bild zum Artikel über Ultranet"),
  meta=("Allemagne · Décembre 2026", "Deutschland · Dezember 2026"),
  titre=("Ultranet : la première « autoroute électrique » nord-sud", "Ultranet: die erste „Stromautobahn“ von Nord nach Süd"),
  resume=("La nouvelle ligne fait descendre le courant du Nord vers les industries <strong>du Sud-Ouest</strong>.",
          "Die neue Leitung bringt Strom aus dem Norden zur Industrie <strong>im Südwesten</strong>."))

SOURCES = [
  (("9 décembre 2026", "9. Dezember 2026"), 'BDEW', '#e3eefb', '#1d4fa0',
   ("Les renouvelables couvrent 59 % de l'électricité en 2026 (en allemand).", "Die Erneuerbaren decken 2026 rund 59 Prozent."),
   'https://www.bdew.de/presse/bdew-und-zsw-erneuerbare-deckten-2026-59-prozent-des-stromverbrauchs/', ("BDEW : ouvrir la source", "BDEW: Quelle öffnen")),
  (("2026", "2026"), 'Umweltbundesamt', '#fbe9ea', '#a3232a',
   ("Les émissions de gaz à effet de serre en Allemagne (en allemand).", "Die Treibhausgasemissionen in Deutschland."),
   'https://www.umweltbundesamt.de/presse/pressemitteilungen/treibhausgasdaten-zeigen-klimaschutz-braucht-neuen', ("UBA : ouvrir la source", "UBA: Quelle öffnen")),
  (("Juillet 2026", "Juli 2026"), 'Bundestag', '#dff1ee', '#0b6158',
   ("La loi sur les nouvelles centrales à gaz (en allemand).", "Das Gesetz für neue Gaskraftwerke."),
   'https://www.bundestag.de/presse/hib/kurzmeldungen-1194310', ("Bundestag : ouvrir la source", "Bundestag: Quelle öffnen")),
]
