"""Cours complet « La défense et la Zeitenwende » (fiche 23 de l'Allemagne), contenu bilingue (fr, de).

Construit par `python3 outils/civi-express/cours/bati.py defense_de`. Base : ancien chapitre civi-de-14 (historique git), articles du
site (OTAN à Berlin, coopération avec les États-Unis, guerre de l'ombre, service militaire) et recherches du 25 décembre 2026
(effectifs : Bundestag et ministère de la Défense). La dette et le frein à l'endettement restent à la fiche 20, le SCAF et la
dissuasion française à la fiche 21.
"""
IM = 'images/'
A = '../../../../actualites/de/images/'
H = '../../../../premiere_annee/hgg/'

META = dict(fichier='la-defense-et-la-zeitenwende', langue='allemand', dossier='allemagne', fil=('Allemagne', "La défense"),
  titre=("La défense et la Zeitenwende · Civilisation germanophone", "Verteidigung und Zeitenwende · Landeskunde"),
  og="La défense et la Zeitenwende", photo=A + 'allemagne-bundeswehr-fin-drones-chinois-entrainement-2026.webp', pays='Allemagne', accent='#4b5d23', gauche=3,
  desc=("Cours complet sur la défense allemande : une armée du Parlement, les années du dividende de la paix, la Zeitenwende de 2022, "
        "le nouveau service militaire, la menace russe et les alliances, avec 10 mots pour ta copie."))

HERO = dict(h1size=46,
  kick=('Civilisation germanophone · Allemagne · Fiche 23', 'Landeskunde · Deutschland · Blatt 23'),
  h1=('La défense et<br>la Zeitenwende', 'Verteidigung und<br>Zeitenwende'),
  chapo=("Longtemps méfiante envers la puissance militaire, l'Allemagne veut désormais disposer de la plus forte armée conventionnelle d'Europe. L'invasion de l'Ukraine en 2022 a provoqué la <strong>Zeitenwende</strong>, un tournant d'époque. Reste à recruter, à équiper et à convaincre une société qui n'aime pas la guerre.",
         "Lange skeptisch gegenüber militärischer Macht, will Deutschland nun die stärkste konventionelle Armee Europas. Russlands Angriff auf die Ukraine löste 2022 die <strong>Zeitenwende</strong> aus. Nun muss rekrutiert, ausgerüstet und eine Gesellschaft überzeugt werden, die Krieg ablehnt."),
  quote=("« Nous vivons un changement d'époque. Et cela signifie que le monde d'après ne sera plus le même que le monde <span style=\"white-space: nowrap\">d'avant. »</span>",
         "„Wir erleben eine Zeitenwende. Und das bedeutet: Die Welt danach ist nicht mehr dieselbe wie die Welt <span style=\"white-space: nowrap\">davor.“</span>"),
  qsrc=("Olaf Scholz, discours au Bundestag, 27 février 2022", "Olaf Scholz, Rede im Bundestag, 27. Februar 2022"),
  img=A + 'allemagne-bundeswehr-fin-drones-chinois-entrainement-2026.webp',
  alt=("Des soldats allemands manipulent un drone", "Bundeswehrsoldaten mit einer Drohne"),
  cap=("Des soldats de la Bundeswehr avec un drone, devenu un équipement central des armées modernes.", "Soldaten der Bundeswehr mit einer Drohne, inzwischen zentrales Gerät moderner Armeen."),
  ess=(("L'essentiel en 3 idées", 'Das Wichtigste in 3 Punkten'), [
    (("Une armée sous contrôle", "Eine Armee unter Kontrolle"), ("Créée en 1955, elle dépend du Parlement.", "1955 gegründet, abhängig vom Parlament.")),
    (("Le tournant de 2022", "Die Wende von 2022"), ("Fonds spécial, budgets records et nouveau service.", "Sondervermögen, Rekordetats, neuer Dienst.")),
    (("Des défis lourds", "Große Hürden"), ("Recrutement, sabotages et lien avec Washington.", "Personal, Sabotage und das Verhältnis zu Washington.")),
  ]),
)

CHAPS = [
dict(
  t=("Une armée sous contrôle", "Eine Armee unter Kontrolle"),
  subs=[
    (("Réarmer après 1945 ?", "Wiederbewaffnung nach 1945?"),
     ["Après la défaite, reconstruire une armée est très impopulaire : le slogan « <strong>ohne mich</strong> » (« sans moi ») résume le refus d'une partie des Allemands. La guerre froide et la guerre de Corée poussent pourtant les Occidentaux à réclamer une contribution allemande. En 1955, la République fédérale entre dans l'OTAN et crée la <strong>Bundeswehr</strong> ; le service militaire devient obligatoire en 1956.",
      "Nach der Niederlage ist der Aufbau einer Armee sehr unbeliebt: „<strong>Ohne mich</strong>“ bringt die Ablehnung vieler auf den Punkt. Der Kalte Krieg und der Koreakrieg bewegen die Westmächte dennoch dazu, einen deutschen Verteidigungsbeitrag zu fordern. 1955 tritt die Bundesrepublik der NATO bei und gründet die <strong>Bundeswehr</strong>; 1956 kommt die Wehrpflicht."]),
    (("Le « citoyen en uniforme »", "Der „Bürger in Uniform“"),
     ["Pour éviter les dérives du passé, les fondateurs imaginent le <strong>citoyen en uniforme</strong> : le soldat garde ses droits, réfléchit et peut refuser un ordre contraire à la loi. Un ministre civil dirige la défense et un commissaire parlementaire reçoit les plaintes. Cette culture distingue la Bundeswehr des armées du passé, la Reichswehr et la Wehrmacht.",
      "Um alte Fehler zu vermeiden, entwerfen die Gründer den <strong>Bürger in Uniform</strong>: Soldaten behalten ihre Rechte, denken mit und dürfen rechtswidrige Befehle verweigern. Ein ziviler Minister führt das Ressort, ein Wehrbeauftragter des Parlaments nimmt Beschwerden an. Diese Kultur trennt die neue Bundeswehr klar von der Reichswehr und der Wehrmacht der Vergangenheit."]),
    (("Une armée du Parlement", "Eine Parlamentsarmee"),
     ["Depuis une décision de la Cour de Karlsruhe de 1994, toute mission armée hors du pays exige le vote du <strong>Bundestag</strong>. L'armée est donc un instrument du Parlement et non du seul gouvernement. Cette règle protège la démocratie, mais elle ralentit les décisions et illustre une longue « culture de la retenue » militaire.",
      "Seit einem Urteil aus Karlsruhe von 1994 braucht jeder bewaffnete Auslandseinsatz die Zustimmung des <strong>Bundestages</strong>. Die Armee ist also ein Instrument des Parlaments, nicht allein der Regierung. Diese Regel schützt die Demokratie, verlangsamt aber Entscheidungen und zeigt die lange militärische Zurückhaltung."]),
  ],
  side=[
    ('fig', H + 'chapitre-5/images/checkpoint-charlie-1961.webp', ("Des chars face à face à Berlin en 1961", "Panzer stehen sich 1961 in Berlin gegenüber"),
       ("Berlin, 1961 : chars américains et soviétiques face à face à Checkpoint Charlie, au cœur de la guerre froide.", "Berlin 1961: amerikanische und sowjetische Panzer am Checkpoint Charlie, mitten im Kalten Krieg.")),
    ('texte', ("Deux armées, un pays coupé", "Zwei Armeen, ein geteiltes Land"),
       [("À l'Ouest, la Bundeswehr, membre de l'OTAN.", "Im Westen die Bundeswehr in der NATO."),
        ("À l'Est, la NVA, dans le Pacte de Varsovie.", "Im Osten die NVA im Warschauer Pakt."),
        ("Des armes nucléaires américaines restent basées à l'Ouest.", "Amerikanische Atomwaffen lagern weiter im Westen.")],
       ("Guerre froide", "Kalter Krieg")),
  ],
  ret=("La Bundeswehr est née sous contrôle démocratique et dans le cadre de l'OTAN.",
       "Die Bundeswehr entsteht unter demokratischer Kontrolle und im Rahmen der NATO."),
),
dict(
  t=("Le dividende de la paix", "Die Friedensdividende"),
  subs=[
    (("Réduire après la réunification", "Abrüsten nach der Einheit"),
     ["La fin de la guerre froide éloigne la menace. L'armée de l'Est est dissoute et le traité « deux plus quatre » plafonne l'armée unifiée à <strong>370 000 soldats</strong>. Les budgets reculent, les casernes ferment : on espère profiter d'un « dividende de la paix », en dépensant ailleurs ce qui n'est plus consacré à la défense.",
      "Mit dem Ende des Kalten Krieges rückt die Bedrohung fern. Die NVA wird aufgelöst, und der Zwei-plus-Vier-Vertrag begrenzt die vereinte Armee auf <strong>370 000 Soldaten</strong>. Etats sinken, Kasernen schließen: Man hofft auf eine „Friedensdividende“ und gibt anderswo aus, was nicht mehr in die Verteidigung fließt."]),
    (("Des opérations loin de chez soi", "Einsätze fern der Heimat"),
     ["L'armée intervient pourtant à l'étranger : en 1999 au <strong>Kosovo</strong>, première participation au combat depuis 1945, puis en Afghanistan de 2001 à 2021, où une soixantaine de soldats meurent. L'Allemagne refuse en revanche la guerre d'Irak en 2003. Chaque engagement relance la question : jusqu'où aller au nom de la responsabilité ?",
      "Dennoch gibt es Auslandseinsätze: 1999 im <strong>Kosovo</strong> erstmals seit 1945 im Kampf, dann von 2001 bis 2021 in Afghanistan, wo rund sechzig Soldaten sterben. Den Irakkrieg 2003 lehnt Berlin dagegen ab. Jeder Einsatz stellt erneut die Frage, wie weit man aus Verantwortung gehen soll."]),
    (("Une armée à bout de souffle", "Eine ausgezehrte Armee"),
     ["La conscription est suspendue en 2011 et les dépenses de défense restent autour de 1,2 % du PIB pendant des années, loin de l'objectif de 2 % fixé par l'OTAN. Avions et chars sont souvent indisponibles, les stocks de munitions sont maigres. En 2022, la <strong>Bundeswehr</strong> n'est pas prête à un conflit de haute intensité en Europe.",
      "2011 wird die Wehrpflicht ausgesetzt, und die Verteidigungsausgaben liegen jahrelang um 1,2 Prozent des BIP, weit unter dem NATO-Ziel von 2 Prozent. Flugzeuge und Panzer sind oft nicht einsatzbereit, die Munition ist knapp. 2022 ist die <strong>Bundeswehr</strong> auf einen großen Krieg in Europa nicht vorbereitet."]),
  ],
  side=[
    ('fig', H + 'chapitre-5/images/mur-berlin-brandebourg-1989.webp', ("Une foule juchée sur le mur de Berlin", "Menschen auf der Berliner Mauer"),
       ("Berlin, novembre 1989 : avec la chute du Mur, la menace militaire semble s'évanouir.", "Berlin, November 1989: Mit dem Mauerfall scheint die militärische Gefahr zu schwinden.")),
    ('lignes', ("Soldats d'active", "Aktive Soldaten"),
       [(("Années 1980", "1980er"), "495 000", 100, '#4b5d23'), (("Octobre 2025", "Oktober 2025"), "184 200", 37, '#8fa45a'), (("Octobre 2026", "Oktober 2026"), "190 600", 39, '#4b5d23')],
       ("Bundestag", "Bundestag")),
  ],
  ret=("Après 1990, on a réduit l'armée tout en lui confiant des missions nouvelles.",
       "Nach 1990 wurde die Armee verkleinert und bekam zugleich neue Aufgaben."),
),
dict(
  t=("La Zeitenwende", "Die Zeitenwende"),
  subs=[
    (("Le 27 février 2022", "Der 27. Februar 2022"),
     ["Trois jours après l'invasion de l'Ukraine, le chancelier Olaf <strong>Scholz</strong> annonce devant le Bundestag un fonds spécial de 100 milliards d'euros pour l'armée et des livraisons d'armes à Kyiv, rompant avec une règle longtemps appliquée. Ce discours devient la référence du tournant.",
      "Drei Tage nach dem Angriff auf die Ukraine kündigt Kanzler Olaf <strong>Scholz</strong> im Bundestag ein Sondervermögen von 100 Milliarden Euro für die Armee und Waffen für Kiew an und bricht so mit einer alten Regel. Die Rede wird zum Bezugspunkt der Wende: Handel allein sichert den Frieden in Europa offenbar nicht mehr."]),
    (("Des budgets en forte hausse", "Stark wachsende Etats"),
     ["L'Allemagne atteint enfin l'objectif de 2 % en 2024, puis fait sortir une grande partie des dépenses militaires du frein à l'endettement en mars 2025. En 2026, elle consacre environ 2,7 % de sa richesse à la <strong>défense</strong>, contre 2,2 % un an plus tôt. À La Haye, les alliés ont visé 3,5 % pour 2035.",
      "2024 erreicht Deutschland endlich das Ziel von 2 Prozent und nimmt im März 2025 große Teile der Militärausgaben von der Schuldenbremse aus. 2026 fließen etwa 2,7 Prozent der Wirtschaftsleistung in die <strong>Verteidigung</strong>, nach 2,2 Prozent im Vorjahr. In Den Haag haben die Verbündeten als Ziel 3,5 Prozent bis 2035 vereinbart."]),
    (("Pistorius et l'« aptitude à la guerre »", "Pistorius und die Kriegstüchtigkeit"),
     ["Ministre depuis 2023, le social-démocrate Boris <strong>Pistorius</strong> répète que le pays doit redevenir « apte à la guerre » pour ne pas avoir à la faire. En avril 2026, il présente la première stratégie militaire de la Bundeswehr. Très populaire, il incarne ce nouveau langage.",
      "Seit 2023 sagt Verteidigungsminister Boris <strong>Pistorius</strong> (SPD), das Land müsse wieder „kriegstüchtig“ werden, um keinen Krieg führen zu müssen. Im April 2026 legt er die erste Militärstrategie der Bundeswehr vor. Er zählt lange zu den beliebtesten Politikern und steht für eine neue politische Sprache, die viele Menschen im Land noch irritiert."]),
  ],
  side=[
    ('fig', A + 'pistorius-defense.webp', ("Boris Pistorius devant des micros", "Boris Pistorius vor Mikrofonen"),
       ("Boris Pistorius face aux journalistes : le ministre de la Défense défend des budgets records et un nouveau service militaire.", "Boris Pistorius vor der Presse: Der Verteidigungsminister wirbt für Rekordetats und einen neuen Wehrdienst.")),
    ('lignes', ("Budget de la défense", "Verteidigungshaushalt"),
       [(("2026", "2026"), "108,2 Md€", 77, '#8fa45a'), (("2027 (projet)", "2027 (Entwurf)"), "139,6 Md€", 100, '#4b5d23')],
       ("Bundestag, fonds spécial inclus", "Bundestag, mit Sondervermögen")),
  ],
  ret=("Depuis 2022, la défense est redevenue une priorité politique et financière.",
       "Seit 2022 ist die Verteidigung wieder politische und finanzielle Priorität."),
),
dict(
  t=("Le retour du service militaire", "Die Rückkehr des Wehrdienstes"),
  subs=[
    (("Un service d'abord volontaire", "Zunächst freiwillig"),
     ["Adoptée le 5 décembre 2025 par 323 voix contre 272, la loi impose à partir de 2026 un <strong>questionnaire</strong> aux jeunes hommes nés en 2008 ou après ; les femmes peuvent y répondre. Le service reste volontaire, mais le Bundestag pourrait le rendre obligatoire si les candidats manquent. C'est un compromis.",
      "Am 5. Dezember 2025 mit 323 zu 272 Stimmen beschlossen: Seit 2026 müssen Männer des Jahrgangs 2008 und jünger einen <strong>Fragebogen</strong> ausfüllen, Frauen können es. Der Dienst bleibt freiwillig, doch bei zu wenig Bewerbern könnte der Bundestag eine Pflicht aktivieren. Ein Kompromiss zwischen Bedarf und Zwang."]),
    (("Une jeunesse qui conteste", "Eine protestierende Jugend"),
     ["Des grèves scolaires ont mobilisé des dizaines de milliers de lycéens au printemps 2026, et les demandes d'<strong>objection de conscience</strong> ont bondi. Les manifestants refusent de payer des choix qu'ils n'ont pas faits. Le gouvernement répond qu'une armée forte est la meilleure protection de la paix.",
      "Im Frühjahr 2026 streiken Zehntausende Schülerinnen und Schüler, und die Anträge auf <strong>Kriegsdienstverweigerung</strong> steigen stark. Viele wollen nicht für Entscheidungen zahlen, die sie nicht getroffen haben, während auch ihre Zukunft unsicher ist. Die Regierung entgegnet, eine starke Armee schütze den Frieden am besten."]),
    (("Recruter et garder", "Werben und halten"),
     ["Le pari est ambitieux : porter l'armée à environ <strong>260 000 soldats</strong> d'active en 2035, avec 200 000 réservistes. Les premiers chiffres montrent un progrès, mais lent. Casernes, formateurs et matériel doivent suivre, et l'emploi civil offre souvent de meilleurs salaires. Sans société convaincue, l'argent ne suffira pas.",
      "Das Ziel ist ehrgeizig: rund <strong>260 000</strong> aktive Soldaten bis 2035 und 200 000 in der Reserve. Erste Zahlen zeigen Fortschritte, aber langsam. Kasernen, Ausbilder und Material müssen mitwachsen, und zivile Jobs zahlen oft besser. Ohne eine überzeugte Gesellschaft reicht auch viel Geld nicht."]),
  ],
  side=[
    ('fig', A + 'jeunesse-wehrpflicht.webp', ("Des jeunes manifestent avec une banderole", "Jugendliche demonstrieren mit einem Transparent"),
       ("Une manifestation de lycéens contre la conscription : « Les riches veulent la guerre, la jeunesse un avenir ».", "Schulstreik gegen die Wehrpflicht: „Die Reichen wollen Krieg, die Jugend eine Zukunft“.")),
    ('lignes', ("Volontaires de 6 à 11 mois", "Freiwillig Wehrdienst, 6 bis 11 Monate"),
       [(("Octobre 2025", "Oktober 2025"), "2 000", 42, '#8fa45a'), (("Octobre 2026", "Oktober 2026"), "4 800", 100, '#4b5d23')],
       ("Bundestag", "Bundestag")),
  ],
  ret=("Le service volontaire teste l'équilibre entre besoin militaire et refus de la contrainte.",
       "Der freiwillige Dienst prüft das Gleichgewicht zwischen Bedarf und Zwang."),
),
dict(
  t=("La menace russe", "Die russische Bedrohung"),
  subs=[
    (("Protéger le flanc Est", "Die Ostflanke schützen"),
     ["En Lituanie, la 45e brigade blindée doit compter 4 800 soldats et 200 civils et être pleinement opérationnelle fin 2027. C'est la première fois depuis 1945 qu'une brigade allemande stationne durablement à l'<strong>étranger</strong>. Sa mission est la dissuasion : montrer à Moscou que toute attaque sur les pays baltes toucherait aussi l'Allemagne.",
      "In Litauen soll die Panzerbrigade 45 rund 4 800 Soldaten und 200 Zivilisten zählen und Ende 2027 voll einsatzbereit sein. Erstmals seit 1945 steht damit eine deutsche Brigade dauerhaft im <strong>Ausland</strong>. Ihr Auftrag ist Abschreckung: Moskau soll wissen, dass ein Angriff aufs Baltikum auch Deutschland trifft."]),
    (("La guerre de l'ombre", "Der Krieg im Schatten"),
     ["La menace ne passe pas seulement par les chars. De janvier à novembre 2026, les autorités recensent 285 faits d'espionnage et 216 cas de <strong>sabotage</strong>, surtout contre le rail et l'énergie. Berlin attribue à la Russie la tentative d'attentat au drone de Leipzig. Prouver qui agit reste pourtant difficile, et la riposte pose la question des libertés.",
      "Die Gefahr kommt nicht nur mit Panzern. Von Januar bis November 2026 zählen die Behörden 285 Fälle von Spionage und 216 von <strong>Sabotage</strong>, vor allem gegen Bahn und Energie. Den Drohnenanschlagsversuch von Leipzig schreibt Berlin Russland zu. Täter nachzuweisen bleibt aber schwer, und die Abwehr berührt Freiheitsrechte."]),
    (("Organiser la riposte", "Die Abwehr organisieren"),
     ["Le gouvernement a créé un <strong>Conseil de sécurité</strong> national, présidé par le chancelier, qui a adopté un plan contre les menaces hybrides, et un centre commun d'analyse. La Bundeswehr remplace aussi les drones chinois qu'elle utilisait à l'entraînement par des modèles européens. La sécurité devient une affaire de toute l'administration.",
      "Die Regierung hat einen Nationalen <strong>Sicherheitsrat</strong> unter Vorsitz des Kanzlers geschaffen, der einen Aktionsplan gegen hybride Bedrohungen beschlossen hat, dazu ein gemeinsames Lagezentrum. Die Bundeswehr ersetzt zudem chinesische Übungsdrohnen durch europäische. Sicherheit wird Sache der ganzen Verwaltung."]),
  ],
  side=[
    ('fig', A + 'drone-explosif-leipzig-halle.webp', ("Un robot de déminage sur un tarmac", "Ein Entschärfungsroboter auf dem Rollfeld"),
       ("Aéroport de Leipzig/Halle : des démineurs et leur robot interviennent autour d'un drone suspect.", "Flughafen Leipzig/Halle: Entschärfer und ihr Roboter an einer verdächtigen Drohne.")),
    ('fig', A + 'allemagne-dobrindt-schattenfront-espionnage-sabotage-2026.webp', ("Alexander Dobrindt parle devant un micro", "Alexander Dobrindt spricht am Mikrofon"),
       ("Alexander Dobrindt, ministre de l'Intérieur, a alerté sur un « front de l'ombre ».", "Innenminister Alexander Dobrindt warnt vor einer „Schattenfront“.")),
  ],
  ret=("Dissuader à l'Est et se protéger à l'intérieur : deux fronts à tenir en même temps.",
       "Im Osten abschrecken und im Inneren schützen: zwei Fronten gleichzeitig."),
),
dict(
  t=("Alliés et industrie", "Verbündete und Industrie"),
  subs=[
    (("Le lien américain en question", "Das transatlantische Band"),
     ["En mai 2026, après des critiques de Merz sur la guerre en Iran, Washington annonce le retrait d'environ <strong>5 000 soldats</strong> d'Allemagne, à mettre en œuvre en six à douze mois. L'épisode rappelle que la protection américaine n'est plus acquise. Berlin continue pourtant de miser sur l'alliance, en même temps qu'il renforce la défense européenne.",
      "Im Mai 2026 kündigt Washington nach Merz' Kritik am Irankrieg an, rund <strong>5000 Soldaten</strong> aus Deutschland abzuziehen, innerhalb von sechs bis zwölf Monaten. Der Vorgang zeigt, dass der amerikanische Schutz nicht mehr selbstverständlich ist. Berlin setzt trotzdem weiter aufs Bündnis und stärkt zugleich Europa."]),
    (("Acheter et fabriquer", "Kaufen und selbst bauen"),
     ["En septembre 2026, Pistorius et son homologue américain signent une déclaration pour produire ensemble des armes, dont des missiles <strong>Patriot</strong>, et l'Allemagne veut acheter des Tomahawk. Elle développe aussi sa propre industrie. Dilemme : acheter américain va vite, produire en Europe rend plus autonome.",
      "Im September 2026 unterzeichnen Pistorius und sein US-Kollege eine Erklärung für gemeinsame Rüstungsproduktion, etwa bei <strong>Patriot</strong>-Raketen, und Deutschland will Tomahawk kaufen. Zugleich wächst die eigene Industrie. Das Dilemma: US-Waffen kommen schnell, europäische Fertigung macht unabhängiger."]),
    (("Vers la première armée d'Europe ?", "Europas stärkste Armee?"),
     ["Friedrich Merz veut faire de la Bundeswehr la plus forte armée conventionnelle d'Europe. L'ambition inquiète certains voisins, rassure d'autres, comme en Europe centrale. Le succès dépendra moins des milliards que des <strong>hommes</strong>, des équipements livrés à temps et du soutien d'une société encore marquée par la retenue.",
      "Friedrich Merz will die Bundeswehr zur stärksten konventionellen Armee Europas machen. Das beunruhigt manche Nachbarn und beruhigt andere, etwa in Mitteleuropa. Der Erfolg hängt weniger an Milliarden als an <strong>Menschen</strong>, rechtzeitig geliefertem Material und dem Rückhalt einer noch zurückhaltenden Gesellschaft."]),
  ],
  side=[
    ('fig', A + 'cooperation-armement-usa.webp', ("Les drapeaux américain et allemand devant des munitions", "Die US- und die deutsche Flagge vor Munition"),
       ("Illustration : la coopération d'armement, devant les drapeaux des États-Unis et de l'Allemagne.", "Illustration: Rüstungskooperation vor den Flaggen der USA und Deutschlands.")),
    ('fig', A + 'de-otan-assemblee-parlementaire-berlin-merz-2026.webp', ("Mark Rutte et Friedrich Merz devant le drapeau de l'OTAN", "Mark Rutte und Friedrich Merz vor der NATO-Flagge"),
       ("Berlin, novembre 2026 : Mark Rutte et Friedrich Merz à l'Assemblée parlementaire de l'OTAN.", "Berlin, November 2026: Mark Rutte und Friedrich Merz bei der Parlamentarischen Versammlung der NATO.")),
  ],
  ret=("La défense allemande se construit avec les États-Unis, avec l'Europe et avec ses propres usines.",
       "Die deutsche Verteidigung stützt sich auf die USA, auf Europa und auf eigene Werke."),
),
]

MOTS = [('die Bundeswehr', "l'armée allemande"), ('die Zeitenwende', "le tournant d'époque"),
        ('die Wehrpflicht', 'le service militaire obligatoire'), ('der Wehrdienst', 'le service militaire'),
        ('die Abschreckung', 'la dissuasion'), ('die Aufrüstung', 'le réarmement'),
        ('die Verteidigungsausgaben', 'les dépenses de défense'), ('die Sabotage', 'le sabotage'),
        ('die Bedrohung', 'la menace'), ('der Verbündete', "l'allié")]

ARTICLE = dict(href='../../../../actualites/de/articles/de-otan-assemblee-parlementaire-berlin-merz-2026.html',
  img=A + 'de-otan-assemblee-parlementaire-berlin-merz-2026.webp',
  alt=("Image de l'article sur l'OTAN à Berlin", "Bild zum Artikel über die NATO in Berlin"),
  meta=("Allemagne · Novembre 2026", "Deutschland · November 2026"),
  titre=("À Berlin, l'OTAN promet de défendre chaque centimètre", "NATO in Berlin: jeder Quadratzentimeter"),
  resume=("Mark Rutte et Friedrich Merz à l'Assemblée parlementaire : la <strong>Russie</strong> au centre.",
          "Mark Rutte und Friedrich Merz bei der Versammlung: <strong>Russland</strong> im Mittelpunkt."))

SOURCES = [
  (("2026", "2026"), 'Bundestag', '#e3eefb', '#1d4fa0',
   ("Les effectifs de la Bundeswehr sur un an (en allemand).", "Die Personalentwicklung der Bundeswehr."),
   'https://www.bundestag.de/presse/hib/kurzmeldungen-1246752', ("Bundestag : ouvrir la source", "Bundestag: Quelle öffnen")),
  (("2025", "2025"), 'Bundesregierung', '#fbe9ea', '#a3232a',
   ("Le Conseil de sécurité national et le plan contre les menaces hybrides (en allemand).", "Der Nationale Sicherheitsrat und der Plan gegen hybride Bedrohungen."),
   'https://www.bundesregierung.de/breg-de/aktuelles/start-nationaler-sicherheitsrat-2392476', ("Gouvernement allemand : ouvrir la source", "Bundesregierung: Quelle öffnen")),
  (("2 mai 2026", "2. Mai 2026"), 'ABC News', '#dff1ee', '#0b6158',
   ("Le retrait annoncé de 5 000 soldats américains (en anglais).", "Der angekündigte Abzug von 5000 US-Soldaten (auf Englisch)."),
   'https://www.abc.net.au/news/2026-05-02/us-withdrawing-5-000-troops-from-germany-amid-trump-merz-dispute/106634274', ("ABC News : ouvrir la source", "ABC News: Quelle öffnen")),
]
