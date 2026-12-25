"""Cours complet « Le couple franco-allemand » (fiche 21 de l'Allemagne), contenu bilingue (fr, de).

Construit par `python3 outils/civi-express/cours/bati.py couple_de`. Base : ancien chapitre civi-de-12 (historique git), articles du
site (accord Merz-Macron du 16 octobre 2026, fin du SCAF, sommet budgétaire) et recherches du 25 décembre 2026 (conseil des ministres
de Brühl, OFAJ, Mercosur). Les fiches 22 (Union européenne) et 23 (défense) ne reprennent pas ce qui est ici.
"""
IM = 'images/'
A = '../../../../actualites/de/images/'
H = '../../../../premiere_annee/hgg/'

META = dict(fichier='le-couple-franco-allemand', langue='allemand', dossier='allemagne', fil=('Allemagne', "France-Allemagne"),
  titre=("Le couple franco-allemand · Civilisation germanophone", "Das deutsch-französische Tandem · Landeskunde"),
  og="Le couple franco-allemand", photo=A + 'allemagne-france-merz-macron-moteurs-thermiques-2026.webp', pays='Allemagne', accent='#7a3e9d', gauche=3,
  desc=("Cours complet sur le couple franco-allemand : d'ennemis héréditaires à moteur de l'Europe, désaccords sur l'énergie, la dette "
        "et le commerce, défense et dissuasion, avec 10 mots pour ta copie."))

HERO = dict(h1size=50,
  kick=('Civilisation germanophone · Allemagne · Fiche 21', 'Landeskunde · Deutschland · Blatt 21'),
  h1=('Le couple<br>franco-allemand', 'Das deutsch-<br>französische Tandem'),
  chapo=("Ennemis pendant trois guerres, la France et l'Allemagne sont devenues le <strong>moteur</strong> de l'Europe. Cette relation unique repose sur des traités, des institutions et des habitudes communes. Mais les désaccords sur l'<strong>énergie</strong>, la dette ou la défense restent nombreux, et la France élit un nouveau président en 2027.",
         "Nach drei Kriegen sind Frankreich und Deutschland zum <strong>Motor</strong> Europas geworden. Diese besondere Beziehung ruht auf Verträgen, Institutionen und gemeinsamen Gewohnheiten. Doch bei <strong>Energie</strong>, Schulden oder Verteidigung bleibt vieles strittig, und 2027 wählt Frankreich eine neue Staatsspitze."),
  quote=("« Toute guerre entre la France et l'Allemagne devient non seulement impensable, mais matériellement <span style=\"white-space: nowrap\">impossible. »</span>",
         "„Jeder Krieg zwischen Frankreich und Deutschland wird nicht nur undenkbar, sondern materiell <span style=\"white-space: nowrap\">unmöglich.“</span>"),
  qsrc=("Déclaration Schuman, 9 mai 1950", "Schuman-Erklärung, 9. Mai 1950"),
  img=A + 'allemagne-sommet-ue-budget-merz-costa-2026.webp', pos='62% 50%',
  alt=("Emmanuel Macron et Friedrich Merz en conversation", "Emmanuel Macron und Friedrich Merz im Gespräch"),
  cap=("Emmanuel Macron et Friedrich Merz en aparté à Bruxelles : au cœur du couple, une discussion permanente.", "Emmanuel Macron und Friedrich Merz im Gespräch in Brüssel: Im Kern des Tandems steht der ständige Austausch."),
  ess=(("L'essentiel en 3 idées", 'Das Wichtigste in 3 Punkten'), [
    (("Une réconciliation construite", "Eine gebaute Versöhnung"), ("Du charbon et de l'acier au traité de l'Élysée.", "Von Kohle und Stahl zum Élysée-Vertrag.")),
    (("Un moteur, pas un accord parfait", "Ein Motor mit Aussetzern"), ("Énergie, dette, commerce : les intérêts divergent.", "Energie, Schulden, Handel: Interessen gehen auseinander.")),
    (("Un avenir ouvert", "Eine offene Zukunft"), ("Nouveau cap en défense et élection française de 2027.", "Neuer Kurs in der Verteidigung, Wahl 2027 in Frankreich.")),
  ]),
)

CHAPS = [
dict(
  t=("D'ennemis à partenaires", "Von Feinden zu Partnern"),
  subs=[
    (("Trois guerres en soixante-quinze ans", "Drei Kriege in 75 Jahren"),
     ["Guerre de 1870, puis les deux guerres mondiales : en trois générations, les deux voisins s'affrontent trois fois. L'Alsace-Lorraine change de mains, et l'on parle d'<strong>ennemi héréditaire</strong>. Les historiens y voient surtout une construction nationaliste du XIXe siècle : la haine n'avait rien d'éternel, elle pouvait donc être défaite par une décision politique.",
      "1870/71 und zwei Weltkriege: In drei Generationen kämpfen die Nachbarn dreimal gegeneinander. Elsass-Lothringen wechselt den Besitzer, man spricht von <strong>Erbfeindschaft</strong>. Historiker sehen darin vor allem ein nationalistisches Bild des 19. Jahrhunderts: Ewig war dieser Hass nicht, er konnte also politisch überwunden werden."]),
    (("Mettre en commun le charbon et l'acier", "Kohle und Stahl gemeinsam"),
     ["En 1950, Robert <strong>Schuman</strong> propose de placer le charbon et l'acier, matières de la guerre, sous une autorité commune. Adenauer accepte : la nouvelle communauté (CECA) naît en 1951 avec six pays. La coopération commence ainsi par l'économie, et la méfiance recule parce que chacun peut contrôler l'industrie de l'autre.",
      "1950 schlägt Robert <strong>Schuman</strong> vor, Kohle und Stahl, die Rohstoffe des Krieges, einer gemeinsamen Behörde zu unterstellen. Adenauer stimmt zu: 1951 entsteht mit sechs Staaten die Montanunion. So beginnt die Zusammenarbeit bei der Wirtschaft, und das Misstrauen sinkt, weil jeder die Industrie des anderen kontrollieren kann."]),
    (("Le traité de l'Élysée de 1963", "Der Élysée-Vertrag von 1963"),
     ["Le 22 janvier 1963, <strong>de Gaulle</strong> et Adenauer signent un traité qui impose des réunions régulières de ministres et crée un office pour les échanges de jeunes. Le Bundestag ajoute pourtant un préambule rappelant le lien avec l'OTAN, au grand regret du général. Dès l'origine, les deux pays veulent l'union, mais pas la même.",
      "Am 22. Januar 1963 unterzeichnen <strong>de Gaulle</strong> und Adenauer einen Vertrag, der regelmäßige Ministertreffen vorschreibt und ein Jugendwerk schafft. Der Bundestag fügt jedoch eine Präambel zur NATO-Bindung an, zum Ärger des Generals. Von Beginn an wollen beide Länder Einheit, aber nicht dieselbe."]),
  ],
  side=[
    ('fig', H + 'chapitre-3/images/conseil-des-quatre-1919.webp', ("Quatre chefs de gouvernement devant une porte en 1919", "Vier Regierungschefs 1919 vor einer Tür"),
       ("Paris, 1919 : Lloyd George, Orlando, Clemenceau et Wilson. La paix imposée à l'Allemagne nourrit le ressentiment.", "Paris 1919: Lloyd George, Orlando, Clemenceau und Wilson. Der aufgezwungene Frieden nährt Groll.")),
    ('texte', ("1962, un été de symboles", "1962, ein Sommer der Zeichen"),
       [("Juillet : messe commune à la cathédrale de Reims.", "Juli: gemeinsame Messe in der Kathedrale von Reims."),
        ("Septembre : de Gaulle parle en allemand à la jeunesse.", "September: De Gaulle spricht auf Deutsch zur Jugend."),
        ("Ces images préparent le traité de l'année suivante.", "Diese Bilder bereiten den Vertrag vor.")],
       ("De Gaulle et Adenauer", "De Gaulle und Adenauer")),
  ],
  ret=("La réconciliation est un choix politique, bâti d'abord sur des intérêts communs.",
       "Die Versöhnung ist eine politische Entscheidung, gegründet zuerst auf gemeinsamen Interessen."),
),
dict(
  t=("Le moteur de l'Europe", "Der Motor Europas"),
  subs=[
    (("Des duos de dirigeants", "Tandems an der Spitze"),
     ["Le couple se joue souvent entre deux personnes. Giscard et Schmidt lancent le système monétaire européen ; Mitterrand et <strong>Kohl</strong>, qui se tiennent la main à Verdun en 1984, préparent Maastricht et l'euro. Merkel travaille successivement avec quatre présidents. La relation dépend des hommes, mais elle survit à chaque alternance.",
      "Oft hängt das Tandem an zwei Personen. Giscard und Schmidt starten das Europäische Währungssystem; Mitterrand und <strong>Kohl</strong>, die 1984 in Verdun Hand in Hand stehen, bereiten Maastricht und den Euro vor. Merkel arbeitet nacheinander mit vier Präsidenten. Die Beziehung hängt von Menschen ab, überlebt aber jeden Machtwechsel."]),
    (("Des institutions qui survivent aux crises", "Institutionen überstehen Krisen"),
     ["Au-delà des dirigeants, les deux pays ont construit des <strong>outils</strong> durables : une brigade militaire mixte, la chaîne de télévision Arte, un conseil des ministres commun depuis 2003. Ils obligent les administrations à se parler même quand les chefs s'entendent mal. C'est cette routine, plus que la sympathie, qui fait la solidité de la relation.",
      "Über die Personen hinaus haben beide Länder dauerhafte <strong>Werkzeuge</strong> gebaut: eine gemischte Brigade, den Sender Arte und seit 2003 einen gemeinsamen Ministerrat. Sie zwingen die Verwaltungen zum Gespräch, auch wenn sich die Spitzen nicht mögen. Diese Routine macht die Beziehung stabil, mehr als jede Sympathie."]),
    (("Aix-la-Chapelle, un nouvel élan en 2019", "Aachen 2019, neuer Schwung"),
     ["Le traité d'<strong>Aix-la-Chapelle</strong>, signé par Merkel et Macron en janvier 2019, approfondit celui de 1963 : assemblée parlementaire commune, projets transfrontaliers et clause d'assistance mutuelle en cas d'agression. Le texte est ambitieux, mais sa mise en œuvre reste lente, car chaque projet se heurte aux priorités nationales.",
      "Der Vertrag von <strong>Aachen</strong>, den Merkel und Macron im Januar 2019 unterzeichnen, vertieft den von 1963: eine gemeinsame Parlamentarische Versammlung, Grenzprojekte und eine Beistandsklausel bei Angriffen. Der Text ist ehrgeizig, doch die Umsetzung bleibt langsam, weil jedes Projekt an nationale Prioritäten stößt."]),
  ],
  side=[
    ('fig', H + 'chapitre-7/images/traite-maastricht.webp', ("Le traité de Maastricht ouvert aux signatures", "Der Vertrag von Maastricht mit Unterschriften"),
       ("Le traité de Maastricht, avec les signatures et les sceaux des douze États.", "Der Vertrag von Maastricht mit Unterschriften und Siegeln der zwölf Staaten.")),
    ('texte', ("Ce que le duo a construit", "Was das Tandem gebaut hat"),
       [("1970 : le constructeur européen Airbus voit le jour.", "1970: Der europäische Hersteller Airbus entsteht."),
        ("2003 : le 22 janvier devient la journée franco-allemande.", "2003: Der 22. Januar wird Deutsch-Französischer Tag."),
        ("2020 : un plan de relance commun face à la pandémie.", "2020: ein gemeinsamer Wiederaufbauplan in der Pandemie.")],
       ("Trois exemples", "Drei Beispiele")),
  ],
  ret=("Le couple avance par ses dirigeants et tient par ses institutions.",
       "Das Tandem lebt von seinen Spitzen und hält durch seine Institutionen."),
),
dict(
  t=("Deux sociétés qui se connaissent", "Zwei Gesellschaften, die sich kennen"),
  subs=[
    (("Des économies imbriquées", "Verflochtene Wirtschaften"),
     ["L'Allemagne est le premier partenaire <strong>commercial</strong> de la France, et les chaînes de production traversent la frontière, dans l'automobile comme dans l'aéronautique. Chaque crise allemande touche donc les usines françaises, et l'inverse est vrai. Cette dépendance mutuelle pousse les deux gouvernements à trouver des compromis, même après de vives disputes.",
      "Deutschland ist Frankreichs wichtigster <strong>Handelspartner</strong>, und die Produktionsketten laufen über die Grenze, bei Autos wie im Flugzeugbau. Jede deutsche Krise trifft deshalb französische Werke und umgekehrt. Diese gegenseitige Abhängigkeit zwingt beide Regierungen zu Kompromissen, selbst nach heftigem Streit."]),
    (("La jeunesse, investissement de long terme", "Jugend als Zukunftsprojekt"),
     ["Depuis 1963, l'Office franco-allemand pour la jeunesse a permis à plus de dix millions de jeunes de participer à des <strong>échanges</strong>. Des milliers de jumelages lient aussi villes et écoles. Cette familiarité nourrit la confiance, mais l'apprentissage de la langue du voisin recule, ce qui inquiète les défenseurs de la relation.",
      "Seit 1963 haben über zehn Millionen junge Menschen an <strong>Austauschen</strong> des Deutsch-Französischen Jugendwerks teilgenommen. Tausende Städte- und Schulpartnerschaften kommen hinzu. Diese Vertrautheit nährt das Vertrauen, doch die Sprache des Nachbarn wird seltener gelernt, was Freunde der Beziehung beunruhigt."]),
    (("Deux façons de décider", "Zwei Arten zu entscheiden"),
     ["En France, un <strong>président</strong> élu au suffrage direct peut annoncer un cap sans consulter. En Allemagne, le chancelier doit composer avec une coalition, les Länder et la Cour de Karlsruhe. Les Allemands trouvent parfois les Français précipités, les Français jugent les Allemands trop lents : une partie des malentendus vient des institutions elles-mêmes.",
      "In Frankreich kann ein direkt gewähltes <strong>Staatsoberhaupt</strong> ohne Rücksprache einen Kurs verkünden. In Deutschland muss die Kanzlerschaft mit Koalition, Ländern und Karlsruhe rechnen. Deutsche halten Franzosen mitunter für vorschnell, Franzosen Deutsche für zu langsam: Ein guter Teil der Missverständnisse kommt also schon aus den Institutionen selbst."]),
  ],
  side=[
    ('texte', ("Des lieux partagés", "Gemeinsame Orte"),
       [("Arte : une chaîne culturelle basée à Strasbourg.", "Arte: ein Kultursender mit Sitz in Straßburg."),
        ("Sarrebruck : l'Université franco-allemande, depuis 1997.", "Saarbrücken: die Deutsch-Französische Hochschule seit 1997."),
        ("Eurodistricts : des villes frontalières qui coopèrent.", "Eurodistrikte: Grenzstädte arbeiten zusammen.")],
       ("Au quotidien", "Im Alltag")),
    ('fig', A + 'allemagne-koalition-der-willigen-berlin-2026.webp', ("Des dirigeants alignés derrière des pupitres à Berlin", "Staats- und Regierungschefs an Pulten in Berlin"),
       ("Berlin, novembre 2026 : Emmanuel Macron et Friedrich Merz parmi les dirigeants réunis pour l'Ukraine.", "Berlin, November 2026: Macron und Merz unter den Spitzen, die für die Ukraine zusammenkommen.")),
  ],
  ret=("Des liens denses à tous les niveaux, mais des cultures politiques différentes.",
       "Dichte Bande auf allen Ebenen, aber unterschiedliche politische Kulturen."),
),
dict(
  t=("Des désaccords durables", "Dauerhafte Streitpunkte"),
  subs=[
    (("L'énergie, une opposition ancienne", "Energie, ein alter Gegensatz"),
     ["La France mise sur le <strong>nucléaire</strong>, l'Allemagne en est sortie en 2023 et a choisi les énergies renouvelables. D'où des batailles à Bruxelles sur le classement des investissements « verts » et sur le prix de l'électricité. La voiture, autre sujet sensible, a toutefois donné lieu à un compromis en octobre 2026 : Paris et Berlin assouplissent l'objectif de 2035.",
      "Frankreich setzt auf <strong>Atomkraft</strong>, Deutschland ist 2023 ausgestiegen und baut Erneuerbare aus. Daraus folgen Kämpfe in Brüssel um „grüne“ Investitionen und Strompreise. Beim Auto, ebenfalls heikel, gab es im Oktober 2026 dagegen einen Kompromiss: Paris und Berlin lockern das Ziel für 2035."]),
    (("La dette, une ligne de fracture", "Schulden als Bruchlinie"),
     ["Paris plaide volontiers pour des emprunts européens communs, Berlin s'y oppose : en novembre 2026, <strong>Merz</strong> a exclu toute nouvelle dette commune pour le prochain budget. Derrière, deux cultures : en France, la dépense publique est un outil ; en Allemagne, une dette excessive reste suspecte, même après le tournant de 2025 sur la défense.",
      "Paris wirbt gern für gemeinsame europäische Kredite, Berlin ist dagegen: Im November 2026 schließt <strong>Merz</strong> neue Gemeinschaftsschulden für den nächsten Haushalt aus. Dahinter stehen zwei Kulturen: In Frankreich sind Staatsausgaben ein Werkzeug, in Deutschland bleiben hohe Schulden verdächtig, auch nach der Wende von 2025."]),
    (("Le commerce, le cas du Mercosur", "Handel: der Fall Mercosur"),
     ["L'accord avec les pays d'Amérique du Sud du <strong>Mercosur</strong> ouvre des marchés à l'industrie allemande mais inquiète les agriculteurs français. Il est appliqué à titre provisoire depuis le 1er mai 2026, malgré l'opposition de Paris. Le Parlement européen a saisi la justice européenne, ce qui bloque sa ratification complète.",
      "Das Abkommen mit den südamerikanischen Staaten des <strong>Mercosur</strong> öffnet der deutschen Industrie Märkte, beunruhigt aber französische Bauern. Seit dem 1. Mai 2026 wird es gegen den Widerstand aus Paris vorläufig angewendet. Das Europaparlament hat den Gerichtshof angerufen, was die volle Ratifizierung aufhält."]),
  ],
  side=[
    ('fig', A + 'allemagne-france-merz-macron-moteurs-thermiques-2026.webp', ("Macron et Merz devant des micros", "Macron und Merz vor Mikrofonen"),
       ("Macron et Merz face à la presse : sur la voiture, le compromis d'octobre a été annoncé comme une victoire commune.", "Macron und Merz vor der Presse: Beim Auto wurde der Kompromiss vom Oktober als gemeinsamer Erfolg verkauft.")),
    ('texte', ("Le compromis sur le thermique", "Der Verbrenner-Kompromiss"),
       [("La date de 2035 est maintenue.", "Das Datum 2035 bleibt."),
        ("La baisse d'émissions exigée est moins forte.", "Die geforderte Senkung fällt geringer aus."),
        ("Berlin accepte des règles « Made in Europe ».", "Berlin akzeptiert „Made in Europe“-Regeln.")],
       ("16 octobre 2026", "16. Oktober 2026")),
  ],
  ret=("Énergie, dette et commerce : les intérêts nationaux pèsent plus que les discours.",
       "Energie, Schulden, Handel: Nationale Interessen wiegen schwerer als Reden."),
),
dict(
  t=("La défense et la dissuasion", "Verteidigung und Abschreckung"),
  subs=[
    (("L'échec de l'avion du futur", "Das Scheitern des Zukunftsjets"),
     ["Le grand projet d'avion de combat commun (<strong>SCAF</strong>) a été abandonné en juin 2026 : le français Dassault et le groupe Airbus n'ont pas réussi à se partager la direction. Certaines briques, comme le système de communication entre appareils, sont poursuivies. L'échec montre qu'une volonté politique ne suffit pas quand les industriels se disputent le leadership.",
      "Das große gemeinsame Kampfjetprojekt <strong>FCAS</strong> wurde im Juni 2026 aufgegeben: Dassault und Airbus fanden keine Einigung über die Führung. Einzelne Bausteine, etwa die Vernetzung der Systeme, laufen weiter. Das Scheitern zeigt: Politischer Wille genügt nicht, wenn die Industrie um die Führung streitet, und für Europa ist das ein Rückschlag."]),
    (("Un nouveau chapitre nucléaire", "Neues Kapitel bei der Atomfrage"),
     ["En mars 2026, Macron et Merz annoncent un groupe de pilotage commun sur la <strong>dissuasion</strong> ; au conseil des ministres de juillet à Brühl, ils évoquent une « voie commune », avec la participation de forces allemandes à un exercice français. La France garde seule la décision d'emploi, et cela ne remplace pas la protection de l'OTAN.",
      "Im März 2026 kündigen Macron und Merz eine gemeinsame Lenkungsgruppe zur nuklearen <strong>Abschreckung</strong> an; beim Ministerrat in Brühl im Juli sprechen sie von einem „gemeinsamen Weg“, mit deutscher Beteiligung an einer französischen Übung. Über den Einsatz entscheidet weiterhin allein Frankreich, und der Schutzschirm der NATO wird dadurch nicht ersetzt."]),
    (("Pourquoi ce sujet change tout", "Warum das alles ändert"),
     ["Longtemps tabou, la question nucléaire devient discutable parce que l'Europe doute de la <strong>protection</strong> américaine. L'Allemagne, qui n'a pas d'arme atomique, cherche des garanties ; la France y gagne une place plus grande dans la défense du continent. Le débat reste vif des deux côtés, sur le coût comme sur la souveraineté.",
      "Lange war die Atomfrage tabu; diskutiert wird sie nun, weil Europa am amerikanischen <strong>Schutz</strong> zweifelt. Deutschland hat keine eigenen Atomwaffen und sucht Garantien; Frankreich gewinnt Gewicht in der Verteidigung. Auf beiden Seiten bleibt der Streit über Kosten und Souveränität lebhaft."]),
  ],
  side=[
    ('texte', ("Le projet SCAF", "Das Projekt FCAS"),
       [("Lancé en 2017 par Macron et Merkel.", "2017 von Macron und Merkel gestartet."),
        ("L'Espagne rejoint le programme en 2019.", "Spanien tritt 2019 bei."),
        ("Budget envisagé : environ 100 milliards d'euros.", "Geplantes Volumen: rund 100 Milliarden Euro."),
        ("Objectif : un appareil vers 2040.", "Ziel: ein Flugzeug um 2040.")],
       ("Avant l'abandon", "Vor dem Aus")),
    ('fig', H + 'chapitre-16/images/porte-avions-charles-de-gaulle.webp', ("Le porte-avions français Charles de Gaulle", "Der französische Flugzeugträger Charles de Gaulle"),
       ("Le porte-avions Charles de Gaulle : la puissance militaire française, dont la dissuasion nucléaire est le cœur.", "Der Träger Charles de Gaulle: ein Symbol französischer Militärmacht, deren Kern die Abschreckung ist.")),
  ],
  ret=("La défense réunit les deux pays sur la menace et les divise sur l'industrie.",
       "Die Verteidigung eint beide bei der Bedrohung und trennt sie bei der Industrie."),
),
dict(
  t=("Et après 2027 ?", "Und nach 2027?"),
  subs=[
    (("Une élection décisive", "Eine entscheidende Wahl"),
     ["En 2027, Emmanuel Macron, au terme de deux mandats, ne peut pas se représenter. Le conseil de Brühl était le dernier du tandem Merz-Macron. Berlin observe avec <strong>inquiétude</strong> la montée de forces critiques envers l'Union. Une alternance pourrait remettre en cause des projets communs, dont la coopération nucléaire encore jeune.",
      "2027 darf Emmanuel Macron nach zwei Amtszeiten nicht erneut antreten. Der Rat in Brühl war der letzte des Tandems Merz und Macron. Berlin verfolgt mit <strong>Sorge</strong> den Aufstieg EU-kritischer Kräfte. Ein Machtwechsel könnte gemeinsame Projekte in Frage stellen, darunter die junge Atomkooperation."]),
    (("Un moteur qui ne suffit plus seul", "Ein Motor, der allein nicht reicht"),
     ["À vingt-sept, Paris et Berlin ne peuvent plus imposer leurs choix : la <strong>Pologne</strong>, l'Italie ou les pays du Nord comptent davantage. Le couple doit donc élargir ses alliances, par exemple avec Varsovie. Pour autant, sans entente franco-allemande, les grandes décisions européennes se bloquent souvent, comme le montre le budget.",
      "Bei 27 Staaten können Paris und Berlin nicht mehr allein entscheiden: <strong>Polen</strong>, Italien oder die nördlichen Länder wiegen schwerer. Das Tandem muss seine Bündnisse erweitern, etwa mit Warschau. Ohne deutsch-französische Einigung stocken aber große Entscheidungen oft, wie beim Haushalt."]),
    (("Une relation à réinventer", "Eine Beziehung neu erfinden"),
     ["Le couple a survécu à des crises parce qu'il sait transformer ses <strong>désaccords</strong> en compromis. L'enjeu est désormais de le faire sur la compétitivité, l'aide à l'Ukraine et la défense. Dans une copie, on évitera de le présenter comme un bloc uni : sa force est justement de rassembler des positions différentes.",
      "Das Tandem hat Krisen überstanden, weil es <strong>Differenzen</strong> in Kompromisse verwandeln kann. Nun gilt das für Wettbewerbsfähigkeit, Ukraine-Hilfe und Verteidigung. Im Aufsatz sollte man es nicht als Block darstellen: Seine Stärke liegt gerade darin, verschiedene Positionen zusammenzubringen."]),
  ],
  side=[
    ('texte', ("Le triangle de Weimar", "Das Weimarer Dreieck"),
       [("Créé en 1991 à Weimar.", "1991 in Weimar gegründet."),
        ("France, Allemagne et Pologne se concertent.", "Frankreich, Deutschland und Polen stimmen sich ab."),
        ("Il associe l'Est au dialogue franco-allemand.", "Es bindet den Osten in den Dialog ein.")],
       ("Trois pays", "Drei Länder")),
    ('fig', A + 'ukraine-membre-associe-ue.webp', ("Volodymyr Zelensky serre la main de Friedrich Merz", "Wolodymyr Selenskyj gibt Friedrich Merz die Hand"),
       ("Zelensky et Merz : l'aide à l'Ukraine, dossier commun et source de tensions sur son financement.", "Selenskyj und Merz: die Ukraine-Hilfe, gemeinsames Dossier mit Streit um das Geld.")),
  ],
  ret=("Le couple reste nécessaire, à condition de s'élargir et de se renouveler.",
       "Das Tandem bleibt nötig, wenn es sich öffnet und erneuert."),
),
]

MOTS = [('die Versöhnung', 'la réconciliation'), ('die Erbfeindschaft', "l'inimitié héréditaire"),
        ('der Élysée-Vertrag', "le traité de l'Élysée"), ('der Motor Europas', "le moteur de l'Europe"),
        ('die Zusammenarbeit', 'la coopération'), ('der Jugendaustausch', "l'échange de jeunes"),
        ('die Atomkraft', "l'énergie nucléaire"), ('die Abschreckung', 'la dissuasion'),
        ('der Kompromiss', 'le compromis'), ('die Abhängigkeit', 'la dépendance')]

ARTICLE = dict(href='../../../../actualites/de/articles/allemagne-france-merz-macron-moteurs-thermiques-2026.html',
  img=A + 'allemagne-france-merz-macron-moteurs-thermiques-2026.webp',
  alt=("Image de l'article sur l'accord automobile", "Bild zum Artikel über die Auto-Einigung"),
  meta=("Allemagne · Octobre 2026", "Deutschland · Oktober 2026"),
  titre=("Merz et Macron s'accordent sur le moteur thermique", "Merz und Macron einigen sich beim Verbrenner"),
  resume=("Un compromis sur <strong>2035</strong>, entre industrie allemande et préférence européenne.",
          "Ein Kompromiss zu <strong>2035</strong> zwischen deutscher Industrie und europäischer Präferenz."))

SOURCES = [
  (("17 juillet 2026", "17. Juli 2026"), 'Bundesregierung', '#e3eefb', '#1d4fa0',
   ("La conférence de presse après le conseil des ministres franco-allemand (en allemand).", "Pressekonferenz nach dem Deutsch-Französischen Ministerrat."),
   'https://www.bundesregierung.de/breg-de/aktuelles/pressekonferenz-deutsch-franzoesischer-ministerrat-2447578', ("Gouvernement allemand : ouvrir la source", "Bundesregierung: Quelle öffnen")),
  (("Juillet 2026", "Juli 2026"), 'Armées.com', '#fbe9ea', '#a3232a',
   ("La relance du couple après l'abandon de l'avion commun.", "Der Neustart nach dem Aus für den Kampfjet (auf Französisch)."),
   'https://armees.com/apres-le-revers-du-scaf-macron-et-merz-tentent-de-reconstruire-le-moteur-franco-allemand-de-la-defense/', ("Armées.com : ouvrir la source", "Armées.com: Quelle öffnen")),
  (("2026", "2026"), 'OFAJ', '#dff1ee', '#0b6158',
   ("L'Office franco-allemand pour la jeunesse (en anglais).", "Das Deutsch-Französische Jugendwerk (auf Englisch)."),
   'https://www.fgyo.org/institution', ("OFAJ : ouvrir la source", "DFJW: Quelle öffnen")),
]
