"""Cours complet « Le défi démographique » (fiche 14 de l'Allemagne), contenu bilingue (fr, de).

Construit par `python3 outils/civi-express/cours/bati.py demographie_de`. Base : ancien chapitre civi-de-16 (historique git) et
recherches de décembre 2026 (Destatis : population, naissances, fécondité, migration 2025 et 16e projection ; étude du
Berlin-Institut d'octobre 2026). La réforme des retraites est détaillée dans la fiche 13 (État social).
"""
IM = 'images/'
A = '../../../../actualites/de/images/'

META = dict(fichier='le-defi-demographique', langue='allemand', dossier='allemagne', fil=('Allemagne', 'La démographie'),
  titre=("Le défi démographique · Civilisation germanophone", "Der demografische Wandel · Landeskunde"),
  og="Le défi démographique", photo=IM + 'dem-kita.webp', pays='Allemagne', accent='#56612a', gauche=3,
  desc=("Cours complet sur la démographie allemande : natalité au plus bas, vieillissement, territoires qui se vident, travail, "
        "retraites, famille et immigration, avec 10 mots pour ta copie."))

HERO = dict(h1size=54,
  kick=('Civilisation germanophone · Allemagne · Fiche 14', 'Landeskunde · Deutschland · Blatt 14'),
  h1=("Le défi<br>démographique", 'Der demografische<br>Wandel'),
  chapo=("L'Allemagne <strong>vieillit</strong> et fait peu d'enfants. Depuis plus de cinquante ans, il meurt chaque année plus de monde qu'il n'en naît, et seule l'<strong>immigration</strong> a longtemps fait croître la population. Le départ des baby-boomers met sous tension le travail, les retraites et les soins. Les réponses existent, mais aucune ne suffit seule.",
         "Deutschland <strong>altert</strong> und bekommt wenige Kinder. Seit über fünfzig Jahren sterben jährlich mehr Menschen, als geboren werden, und lange ließ allein die <strong>Zuwanderung</strong> die Bevölkerung wachsen. Der Ruhestand der Babyboomer belastet Arbeit, Rente und Pflege. Antworten gibt es, doch keine reicht allein."),
  quote=("« Car une chose est sûre : <span style=\"white-space: nowrap\">la retraite. »</span>",
         "„Denn eines ist sicher: <span style=\"white-space: nowrap\">die Rente.“</span>"),
  qsrc=("Affiche de Norbert Blüm, ministre du Travail (CDU), 1986", "Plakat von Arbeitsminister Norbert Blüm (CDU), 1986"),
  img=IM + 'dem-kita.webp',
  alt=("Le bâtiment d'une crèche à Bad Zwischenahn", "Das Gebäude einer Kindertagesstätte in Bad Zwischenahn"),
  cap=("Bad Zwischenahn : une crèche de la Croix-Rouge allemande.", "Bad Zwischenahn: eine Kindertagesstätte des Deutschen Roten Kreuzes."),
  ess=(("L'essentiel en 3 idées", 'Das Wichtigste in 3 Punkten'), [
    (("Peu de naissances", "Wenige Geburten"), ("Chaque génération est nettement moins nombreuse que la précédente.", "Jede Generation ist deutlich kleiner als die vorherige.")),
    (("Un vieillissement rapide", "Rasche Alterung"), ("Les baby-boomers partent à la retraite, les actifs se raréfient.", "Die Babyboomer gehen in Rente, Erwerbstätige werden knapp.")),
    (("Plusieurs leviers", "Mehrere Hebel"), ("Immigration, travail plus long, famille et productivité.", "Zuwanderung, längeres Arbeiten, Familie und Produktivität.")),
  ]),
)

CHAPS = [
dict(
  t=("Un pays qui fait peu d'enfants", "Ein Land mit wenigen Kindern"),
  subs=[
    (("Plus de décès que de naissances", "Mehr Sterbefälle als Geburten"),
     ["Depuis <strong>1972</strong>, chaque année, l'Allemagne enregistre plus de décès que de naissances. En 2025, seuls <strong>654 241</strong> enfants sont nés, le chiffre le plus bas depuis la guerre. Le déficit naturel, la différence entre naissances et morts, a dépassé 350 000 personnes. Sans immigration, le pays perdrait donc des habitants depuis un demi-siècle. C'est la première donnée à placer dans une copie sur le sujet.",
      "Seit <strong>1972</strong> sterben in Deutschland jedes Jahr mehr Menschen, als geboren werden. 2025 kamen nur <strong>654 241</strong> Kinder zur Welt, der niedrigste Wert der Nachkriegszeit. Das Geburtendefizit, die Differenz zwischen Geburten und Sterbefällen, lag bei über 350 000. Ohne Zuwanderung schrumpfte das Land also seit einem halben Jahrhundert. Das ist die erste Zahl für jede Erörterung zum Thema."]),
    (("Une fécondité au plus bas", "Geburtenrate im Keller"),
     ["En 2025, l'Allemagne comptait <strong>1,32 enfant par femme</strong>, le niveau le plus faible depuis la fin des années 1990, loin des 2,1 nécessaires pour remplacer les générations. Les femmes de nationalité allemande en ont eu en moyenne encore moins que les femmes étrangères. La baisse récente, après une remontée dans les années 2010, surprend les démographes. L'incertitude, le coût du logement et le report du premier enfant sont souvent cités.",
      "2025 kamen auf eine Frau <strong>1,32 Kinder</strong>, so wenig wie seit Ende der 1990er-Jahre nicht mehr und weit unter den 2,1, die für den Generationenersatz nötig sind. Frauen mit deutschem Pass bekamen im Schnitt noch weniger als Ausländerinnen. Der neue Rückgang nach dem Anstieg der 2010er-Jahre überrascht die Demografen. Häufig genannt werden Unsicherheit, Wohnkosten und das Aufschieben des ersten Kindes."]),
    (("Du baby-boom au « Pillenknick »", "Vom Babyboom zum Pillenknick"),
     ["La cause est ancienne. Après le <strong>baby-boom</strong>, qui culmine en 1964 avec plus de 1,3 million de naissances, le nombre d'enfants s'effondre dans les années 1970 : c'est le <strong>Pillenknick</strong>, lié à la pilule, mais surtout à l'évolution de la place des femmes. Chaque génération moins nombreuse donne à son tour moins de parents. L'effet se prolonge donc pendant des décennies, même si les couples voulaient soudain plus d'enfants.",
      "Die Ursache liegt weit zurück. Nach dem <strong>Babyboom</strong>, der 1964 mit über 1,3 Millionen Geburten gipfelt, bricht die Zahl der Kinder in den 1970er-Jahren ein: der <strong>Pillenknick</strong>, mit der Pille verbunden, vor allem aber mit der neuen Rolle der Frau. Jede kleinere Generation hat wiederum weniger Eltern. Der Effekt wirkt Jahrzehnte nach, selbst wenn Paare plötzlich mehr Kinder wollten."]),
  ],
  side=[
    ('lignes', ("La rechute récente (enfants par femme)", "Der jüngste Rückgang (Kinder je Frau)"),
       [(("2021", "2021"), "1,58", 100, '#9db4de'), (("2024", "2024"), "1,35", 85, '#14213d')],
       ("Destatis", "Destatis")),
    ('lignes', ("Enfants par femme, 2025", "Kinder je Frau, 2025"),
       [(("Étrangères", "Ausländerinnen"), "1,78", 100, '#1f4e96'), (("Allemandes", "Deutsche"), "1,20", 67, '#14213d')],
       ("Destatis", "Destatis")),
    ('texte', ("L'âge du premier enfant", "Beim ersten Kind"),
       [("En moyenne, une mère a son premier enfant vers 30 ans.", "Mütter sind beim ersten Kind im Schnitt rund 30 Jahre alt.")],
       ("Destatis", "Destatis")),
  ],
  ret=("La faible natalité n'est pas un accident récent : elle s'installe depuis les années 1970 et se reproduit d'elle-même.",
       "Die niedrige Geburtenrate ist kein neues Phänomen: Seit den 1970ern verfestigt sie sich und wirkt von selbst fort."),
),
dict(
  t=("Des projections préoccupantes", "Sorgenvolle Prognosen"),
  subs=[
    (("Une population qui devrait reculer", "Eine schrumpfende Bevölkerung"),
     ["Fin 2025, l'Allemagne comptait <strong>83,5 millions</strong> d'habitants, en léger recul. L'Office fédéral de la statistique, dans sa projection publiée en décembre 2025, envisage pour 2070 entre <strong>64 et 87 millions</strong> d'habitants selon les scénarios. L'écart dépend surtout de l'immigration, la donnée la plus difficile à prévoir. Une hausse n'apparaît que si beaucoup plus de personnes arrivent et si les naissances remontent nettement.",
      "Ende 2025 zählte Deutschland <strong>83,5 Millionen</strong> Einwohner, leicht weniger als zuvor. Das Statistische Bundesamt rechnet in seiner Vorausberechnung vom Dezember 2025 für 2070 je nach Szenario mit <strong>64 bis 87 Millionen</strong>. Die Spanne hängt vor allem von der Zuwanderung ab, der am schwersten vorhersehbaren Größe. Wachstum gibt es nur, wenn deutlich mehr Menschen kommen und die Geburten stark steigen."]),
    (("Un quart de la population aura 67 ans ou plus", "Ein Viertel wird 67 und älter sein"),
     ["Le plus certain est le <strong>vieillissement</strong>. Selon toutes les variantes de la projection, dès 2035, un habitant sur quatre aura <strong>67 ans ou plus</strong>. Les personnes de plus de 80 ans seront aussi bien plus nombreuses après 2035. Une société plus âgée consomme autrement, vote autrement et dépense plus pour la santé. La question n'est plus de savoir si la population vieillit, mais comment s'y adapter.",
      "Am sichersten ist die <strong>Alterung</strong>. Nach allen Varianten der Vorausberechnung wird schon 2035 jeder Vierte <strong>67 Jahre oder älter</strong> sein. Auch die Zahl der über Achtzigjährigen wird nach 2035 stark steigen. Eine ältere Gesellschaft konsumiert anders, wählt anders und gibt mehr für Gesundheit aus. Die Frage ist nicht mehr, ob sie altert, sondern wie sie sich darauf einstellt."]),
    (("Les actifs vont manquer", "Die Erwerbstätigen werden knapp"),
     ["La population en <strong>âge de travailler</strong> (20 à 66 ans) doit nettement diminuer jusqu'au milieu des années 2030, à mesure que les baby-boomers quittent le marché du travail. Même avec une immigration soutenue, leur remplacement ne sera pas complet. Moins d'actifs, c'est moins de cotisants, moins d'impôts et moins de croissance potentielle, à productivité égale. C'est le nœud économique de la question.",
      "Die Zahl der Menschen im <strong>Erwerbsalter</strong> (20 bis 66 Jahre) sinkt bis Mitte der 2030er-Jahre deutlich, weil die Babyboomer ausscheiden. Selbst bei starker Zuwanderung werden sie nicht vollständig ersetzt. Weniger Erwerbstätige bedeuten weniger Beitragszahler, weniger Steuern und bei gleicher Produktivität weniger Wachstum. Das ist der wirtschaftliche Kern der Frage."]),
  ],
  side=[
    ('fig', A + 'demografische-lage-nation-2045.webp', ("Un tramway dans une rue de Berlin", "Eine Straßenbahn in Berlin"),
       ("Berlin : la capitale fait partie des villes qui devraient encore grandir.", "Berlin: Die Hauptstadt dürfte noch weiter wachsen.")),
    ('texte', ("Les hypothèses qui comptent", "Entscheidende Annahmen"),
       [("La fécondité : combien d'enfants par femme.", "Die Geburtenrate: Kinder je Frau."),
        ("L'espérance de vie : combien d'années en plus.", "Die Lebenserwartung: wie viele Jahre mehr."),
        ("Le solde migratoire : combien d'arrivées nettes.", "Der Wanderungssaldo: wie viele Zuzüge netto."),
        ("Les déménagements entre régions comptent aussi.", "Auch Umzüge zwischen den Regionen zählen.")],
       ("Destatis, 16e projection", "Destatis, 16. Vorausberechnung")),
  ],
  ret=("Le nombre futur d'habitants reste incertain, mais le vieillissement et la baisse des actifs sont presque acquis.",
       "Die künftige Einwohnerzahl ist offen, Alterung und weniger Erwerbstätige sind aber fast sicher."),
),
dict(
  t=("Des territoires qui divergent", "Regionen driften auseinander"),
  subs=[
    (("L'Est vieillit plus vite", "Der Osten altert schneller"),
     ["Après la réunification, l'incertitude et les départs ont fait chuter les naissances à l'Est à un niveau historiquement bas. Les effets durent : moins de jeunes femmes, donc moins de naissances aujourd'hui. En 2025, la fécondité est à nouveau plus faible à l'Est qu'à l'Ouest, et la <strong>Saxe</strong> se classe dernière. Des écoles et des cabinets médicaux ferment dans les campagnes, ce qui pousse encore au départ.",
      "Nach der Wiedervereinigung drückten Unsicherheit und Abwanderung die Geburten im Osten auf ein historisches Tief. Das wirkt nach: weniger junge Frauen, also heute weniger Geburten. 2025 liegt die Geburtenrate im Osten wieder unter der im Westen, <strong>Sachsen</strong> ist Schlusslicht. Auf dem Land schließen Schulen und Arztpraxen, was weitere Menschen zum Gehen treibt."]),
    (("La plupart des arrondissements perdront des habitants", "Die meisten Kreise verlieren"),
     ["Selon une étude publiée en octobre 2026 par le Berlin-Institut, plus des deux tiers des 400 arrondissements allemands perdront des habitants d'ici 2045. Dans certaines villes de Thuringe, comme <strong>Suhl</strong>, la baisse pourrait approcher un tiers. La <strong>Sarre</strong>, à l'Ouest, est aussi touchée. Le vieillissement n'est donc pas un problème seulement est-allemand : il frappe d'abord les régions rurales et les anciennes régions industrielles.",
      "Laut einer Studie des Berlin-Instituts vom Oktober 2026 verlieren mehr als zwei Drittel der 400 Kreise bis 2045 Einwohner. In manchen Thüringer Städten wie <strong>Suhl</strong> könnte es fast ein Drittel sein. Auch das <strong>Saarland</strong> im Westen ist betroffen. Die Alterung ist also kein rein ostdeutsches Problem: Sie trifft vor allem ländliche Räume und alte Industrieregionen."]),
    (("Les villes attirent", "Die Städte ziehen an"),
     ["À l'inverse, <strong>Leipzig</strong>, Dresde, Potsdam, Berlin et sa couronne devraient continuer à grandir. Les jeunes vont où sont les études et l'emploi. Cette concentration crée une double tension : logement cher et saturé dans les métropoles, services à maintenir pour une population âgée dans les campagnes. L'aménagement du territoire devient un sujet politique sensible.",
      "Dagegen dürften <strong>Leipzig</strong>, Dresden, Potsdam, Berlin samt Umland weiter wachsen. Junge Menschen ziehen dorthin, wo Studium und Arbeit sind. Das schafft eine doppelte Spannung: teurer, knapper Wohnraum in den Metropolen und eine alternde Landbevölkerung, deren Versorgung gesichert werden muss. Raumordnung wird politisch brisant."]),
  ],
  side=[
    ('lignes', ("Enfants par femme, 2025", "Kinder je Frau, 2025"),
       [(("Ouest", "West"), "1,34", 97, '#14213d'), (("Est", "Ost"), "1,22", 88, '#1f4e96'), (("Basse-Saxe", "Niedersachsen"), "1,38", 100, '#9db4de'), (("Saxe", "Sachsen"), "1,16", 84, '#b3282d')],
       ("Destatis", "Destatis")),
    ('fig', IM + 'dem-calbe.webp', ("Une maison abandonnée qui se dégrade à Calbe", "Ein verfallendes Haus in Calbe"),
       ("Calbe, en Saxe-Anhalt : une maison laissée à l'abandon.", "Calbe in Sachsen-Anhalt: ein verfallendes Haus.")),
  ],
  ret=("Le vieillissement creuse les écarts entre métropoles attractives et territoires qui se vident.",
       "Die Alterung vergrößert die Kluft zwischen attraktiven Städten und sich leerenden Regionen."),
),
dict(
  t=("Des conséquences sur toute la société", "Folgen für die ganze Gesellschaft"),
  subs=[
    (("Le manque de main-d'œuvre", "Der Fachkräftemangel"),
     ["Malgré une conjoncture faible, beaucoup d'entreprises peinent à recruter des ouvriers qualifiés, des soignants, des enseignants ou des informaticiens : c'est le <strong>Fachkräftemangel</strong>. Le départ des baby-boomers l'aggrave année après année. Faute de bras, des commerces réduisent leurs horaires, des chantiers attendent, des services publics s'engorgent. La productivité devient donc la variable décisive pour maintenir le niveau de vie.",
      "Trotz schwacher Konjunktur finden viele Betriebe kaum Facharbeiter, Pflegekräfte, Lehrer oder IT-Fachleute: der <strong>Fachkräftemangel</strong>. Der Ruhestand der Babyboomer verschärft ihn Jahr für Jahr. Wo Menschen fehlen, kürzen Läden die Öffnungszeiten, warten Baustellen, stauen sich Verwaltungen. Die Produktivität wird damit zur entscheidenden Größe für den Wohlstand."]),
    (("Les retraites sous tension", "Die Rente unter Druck"),
     ["Dans un système par <strong>répartition</strong>, moins de cotisants pour plus de retraités, c'est mécaniquement des cotisations plus élevées, des pensions plus basses ou un départ plus tardif. La coalition a garanti par la loi un niveau de pension de 48 % jusqu'en 2031. Cette protection coûte cher et nourrit un conflit entre <strong>générations</strong> : de jeunes élus jugent que la charge repose trop sur les actifs.",
      "Im <strong>Umlageverfahren</strong> bedeuten weniger Beitragszahler bei mehr Rentnern höhere Beiträge, niedrigere Renten oder späteren Ruhestand. Die Koalition hat ein Rentenniveau von 48 % bis 2031 gesetzlich garantiert. Diese Haltelinie ist teuer und schürt einen Konflikt der <strong>Generationen</strong>: Junge Abgeordnete finden, die Last liege zu sehr auf den Erwerbstätigen."]),
    (("Qui soignera les aînés ?", "Wer pflegt die Alten?"),
     ["Plus de <strong>cinq millions</strong> de personnes dépendent déjà de soins quotidiens, et leur nombre augmente. La plupart sont aidées à la maison par leurs proches, souvent des femmes, qui réduisent leur travail. Les maisons de retraite et les services à domicile manquent de personnel et recrutent à l'étranger. Sans solution, le soin aux aînés pèsera sur les familles, les finances publiques et le marché du travail à la fois.",
      "Schon mehr als <strong>fünf Millionen</strong> Menschen brauchen täglich Pflege, und es werden mehr. Die meisten werden zu Hause von Angehörigen versorgt, oft von Frauen, die dafür weniger arbeiten. Heimen und Pflegediensten fehlt Personal, sie werben im Ausland an. Ohne Lösung belastet die Pflege zugleich Familien, Staatsfinanzen und Arbeitsmarkt."]),
  ],
  side=[
    ('pers', IM + 'dem-bluem.webp', ("Norbert Blüm", "Norbert Blüm"),
       ("<b>Norbert Blüm</b>, ministre du Travail de 1982 à 1998.", "<b>Norbert Blüm</b>, Arbeitsminister von 1982 bis 1998.")),
    ('fig', A + 'allemagne-reforme-medecine-urgence-2026.webp', ("Une équipe médicale en salle d'opération", "Ein Ärzteteam im Operationssaal"),
       ("À l'hôpital, comme ailleurs, le personnel manque.", "Auch im Krankenhaus fehlt Personal.")),
    ('texte', ("Les effets en chaîne", "Kettenwirkungen"),
       [("Moins d'actifs : moins de cotisations et d'impôts.", "Weniger Erwerbstätige: weniger Beiträge und Steuern."),
        ("Plus de retraités : plus de pensions et de soins.", "Mehr Rentner: mehr Renten und Pflege."),
        ("Moins d'élèves : des écoles rurales fragiles.", "Weniger Schüler: Schulen auf dem Land in Gefahr.")],
       ("Schéma à savoir refaire", "Zum Merken")),
  ],
  ret=("Le vieillissement touche en même temps le travail, les retraites, les soins et les territoires.",
       "Die Alterung trifft Arbeit, Rente, Pflege und Regionen zugleich."),
),
dict(
  t=("La famille, un levier limité", "Familienpolitik: ein begrenzter Hebel"),
  subs=[
    (("Un effort financier réel", "Ein echter Kraftakt"),
     ["L'Allemagne a modernisé sa politique familiale : <strong>congé parental</strong> payé selon le salaire, avec des mois réservés au second parent (2007), droit à une place en crèche dès un an (2013), et désormais un droit progressif à l'accueil toute la journée à l'école primaire. La fécondité a remonté dans les années 2010, avant de rechuter. Aucune mesure ne garantit un effet durable sur les naissances. Concilier travail et famille reste difficile pour beaucoup.",
      "Deutschland hat seine Familienpolitik modernisiert: einkommensabhängiges <strong>Elterngeld</strong> mit Monaten für den zweiten Elternteil (2007), Rechtsanspruch auf einen Kitaplatz ab einem Jahr (2013) und nun schrittweise ein Anspruch auf Ganztagsbetreuung in der Grundschule. Die Geburtenrate stieg in den 2010er-Jahren und sank dann wieder. Keine Maßnahme garantiert dauerhaft mehr Geburten. Beruf und Familie zu vereinbaren bleibt für viele schwierig."]),
    (("Le travail des mères", "Die Arbeit der Mütter"),
     ["Beaucoup de mères travaillent, mais à <strong>temps partiel</strong>, bien plus souvent que les pères. L'avantage fiscal des couples mariés (<strong>Ehegattensplitting</strong>) et le manque de places en crèche l'encouragent. Aider les femmes à travailler davantage permettrait à la fois de compenser le vieillissement et de faciliter le choix d'avoir des enfants. C'est l'un des leviers les plus souvent cités par les économistes, avec l'accueil des enfants.",
      "Viele Mütter arbeiten, aber in <strong>Teilzeit</strong>, viel häufiger als Väter. Das <strong>Ehegattensplitting</strong> und fehlende Kitaplätze begünstigen das. Frauen mehr Arbeit zu ermöglichen, würde die Alterung abfedern und zugleich die Entscheidung für Kinder erleichtern. Ökonomen nennen diesen Hebel besonders oft, zusammen mit der Kinderbetreuung."]),
    (("Pourquoi on ne revient pas à 2,1", "Warum es nicht zurück auf 2,1 geht"),
     ["Presque tous les pays riches, même ceux aux politiques généreuses, restent sous le seuil de remplacement. La décision d'avoir un enfant dépend de l'emploi stable, du <strong>logement</strong>, du partage des tâches et de la confiance dans l'avenir. La politique familiale vise donc aussi l'égalité des chances et le bien-être des enfants. Présenter la natalité comme un simple problème d'argent serait une erreur.",
      "Fast alle reichen Länder, auch mit großzügiger Politik, bleiben unter dem Ersatzniveau. Die Entscheidung für ein Kind hängt von sicherer Arbeit, <strong>Wohnraum</strong>, Aufgabenteilung und Zuversicht ab. Familienpolitik zielt deshalb auch auf Chancengleichheit und Kindeswohl. Die Geburtenfrage nur als Geldfrage darzustellen, wäre ein Fehler."]),
  ],
  side=[
    ('fig', IM + 'edu-einschulung.webp', ("Des enfants le jour de la rentrée", "Kinder am ersten Schultag"),
       ("Le premier jour d'école, un rituel important en Allemagne.", "Der erste Schultag, in Deutschland ein wichtiges Ritual.")),
    ('lignes', ("Enfants par femme, 2024", "Kinder je Frau, 2024"),
       [(("Allemagne", "Deutschland"), "1,35", 100, '#14213d'), (("Union européenne", "Europäische Union"), "1,34", 99, '#1f4e96')],
       ("Destatis et Eurostat", "Destatis und Eurostat")),
    ('texte', ("Le congé à deux", "Elternzeit zu zweit"),
       [("Jusqu'à 14 mois d'Elterngeld si les deux parents le partagent.", "Bis zu 14 Monate Elterngeld, wenn beide Eltern teilen.")],
       ("Loi sur l'Elterngeld", "Elterngeldgesetz")),
  ],
  ret=("La politique familiale aide les parents et les femmes, mais ne peut à elle seule renverser la courbe des naissances.",
       "Familienpolitik hilft Eltern und Frauen, kann die Geburtenkurve aber allein nicht drehen."),
),
dict(
  t=("Les autres leviers", "Die anderen Hebel"),
  subs=[
    (("L'immigration, indispensable mais pas suffisante", "Zuwanderung: nötig, aber nicht genug"),
     ["En 2025, le <strong>solde migratoire</strong>, les arrivées moins les départs, a fortement reculé. Il n'a pas suffi à compenser les décès, et la population a reculé. L'immigration rajeunit la population active, mais elle suppose des logements, des écoles et une intégration réussie, et se heurte aux débats sur l'asile. Elle ne remplace pas les autres leviers.",
      "2025 ging der <strong>Wanderungssaldo</strong>, Zuzüge minus Fortzüge, deutlich zurück. Er glich das Geburtendefizit nicht aus, die Bevölkerung schrumpfte. Zuwanderung verjüngt die Erwerbsbevölkerung, braucht aber Wohnungen, Schulen und gelungene Integration und stößt auf die Asyldebatte. Sie ersetzt die anderen Hebel nicht."]),
    (("Travailler plus longtemps", "Länger arbeiten"),
     ["Depuis janvier 2026, l'<strong>Aktivrente</strong> permet aux retraités qui continuent à travailler de gagner jusqu'à 2 000 euros par mois sans payer d'impôt sur le revenu. La coalition veut aussi limiter les départs anticipés et lier l'âge légal à l'espérance de vie après 2031. Ces mesures élargissent le nombre d'actifs, mais pénalisent ceux dont le métier use le corps, par exemple dans le bâtiment ou les soins.",
      "Seit Januar 2026 erlaubt die <strong>Aktivrente</strong> arbeitenden Rentnern, bis zu 2 000 Euro im Monat einkommensteuerfrei zu verdienen. Die Koalition will außerdem die Frührente begrenzen und das Rentenalter nach 2031 an die Lebenserwartung koppeln. Das vergrößert die Zahl der Erwerbstätigen, trifft aber jene, deren Beruf den Körper verschleißt, etwa am Bau oder in der Pflege."]),
    (("Produire plus avec moins de bras", "Mehr leisten mit weniger Menschen"),
     ["La dernière piste est la <strong>productivité</strong> : numérisation, robots, intelligence artificielle, formation continue. L'industrie allemande est déjà très automatisée, mais les services et l'administration restent en retard. Si chaque actif produit davantage, une population plus petite peut garder son niveau de vie. Cela suppose d'investir dans l'éducation et les compétences, sujet de la fiche suivante.",
      "Der letzte Weg ist die <strong>Produktivität</strong>: Digitalisierung, Roboter, künstliche Intelligenz, Weiterbildung. Die deutsche Industrie ist schon stark automatisiert, Dienstleistungen und Verwaltung hinken hinterher. Leistet jeder Erwerbstätige mehr, kann eine kleinere Bevölkerung ihren Wohlstand halten. Das setzt Investitionen in Bildung und Können voraus, Thema des nächsten Blatts."]),
  ],
  side=[
    ('lignes', ("Solde migratoire net", "Nettozuwanderung"),
       [(("2023", "2023"), "663 000", 100, '#9db4de'), (("2024", "2024"), "430 000", 65, '#9db4de'), (("2025", "2025"), "235 000", 35, '#14213d')],
       ("Destatis", "Destatis")),
    ('fig', A + 'allemagne-gen-z-regelt-manifestations-2026.webp', ("Des jeunes manifestent derrière une banderole « Gen Z regelt »", "Junge Menschen hinter einem Banner „Gen Z regelt“"),
       ("2026 : des jeunes manifestent pour peser sur les choix qui engagent leur avenir.", "2026: Junge Menschen demonstrieren für Mitsprache bei Zukunftsfragen.")),
  ],
  ret=("Immigration, activité des femmes et des seniors, productivité : c'est leur addition qui peut absorber le choc.",
       "Zuwanderung, Erwerbstätigkeit von Frauen und Älteren, Produktivität: Nur zusammen können sie den Wandel abfedern."),
),
]

MOTS = [('der demografische Wandel', 'la transition démographique'), ('die Geburtenrate', 'le taux de natalité'), ('die Alterung', 'le vieillissement'),
        ('die Babyboomer', 'les baby-boomers'), ('der Fachkräftemangel', 'le manque de main-d\'œuvre qualifiée'), ('die Nettozuwanderung', 'le solde migratoire'),
        ('die Teilzeit', 'le temps partiel'), ('das Elterngeld', 'le congé parental indemnisé'), ('der Ruhestand', 'la retraite'),
        ('die Abwanderung', "l'exode rural")]

ARTICLE = dict(href='../../../../actualites/de/articles/demografische-lage-nation-2045.html',
  img=A + 'demografische-lage-nation-2045.webp',
  alt=("Image de l'article sur la démographie en 2045", "Bild zum Artikel über die Demografie 2045"),
  meta=("Allemagne · Octobre 2026", "Deutschland · Oktober 2026"),
  titre=("Démographie : les régions face à 2045", "Demografie: die Regionen bis 2045"),
  resume=("Un recul national modéré, mais des <strong>écarts régionaux</strong> qui se creusent, surtout à l'Est.",
          "Bundesweit nur ein leichter Rückgang, doch <strong>große regionale Unterschiede</strong>, vor allem im Osten."))

SOURCES = [
  (("Juillet 2026", "Juli 2026"), 'DS', '#e3eefb', '#1d4fa0',
   ("La fécondité 2025 selon l'Office de la statistique (en allemand).", "Die Geburtenziffer 2025 laut Statistischem Bundesamt."),
   'https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/07/PD26_230_12.html', ("Destatis : ouvrir la source", "Destatis: Quelle öffnen")),
  (("Juin 2026", "Juni 2026"), 'DS', '#fbe9ea', '#a3232a',
   ("La population fin 2025 en baisse (en allemand).", "Die Bevölkerung Ende 2025 ist gesunken."),
   'https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/06/PD26_203_124.html', ("Destatis : ouvrir la source", "Destatis: Quelle öffnen")),
  (("Décembre 2025", "Dezember 2025"), 'DS', '#dff1ee', '#0b6158',
   ("La projection : un quart de la population aura 67 ans ou plus en 2035 (en allemand).", "Die Vorausberechnung: 2035 ist jeder Vierte 67 oder älter."),
   'https://www.destatis.de/DE/Presse/Pressemitteilungen/2025/12/PD25_446_12.html', ("Destatis : ouvrir la source", "Destatis: Quelle öffnen")),
]
