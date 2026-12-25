"""Cours complet « La chute du Mur et la réunification » (fiche 03 de l'Allemagne), contenu bilingue (fr, de).

Construit par `python3 outils/civi-express/cours/bati.py mur_de`. Base : ancien chapitre civi-de-5 (historique git).
Recherches de décembre 2026 (Destatis, écart Est-Ouest). Les archives de la Stasi sont à la fiche 04.
"""
IM = 'images/'
A = '../../../../actualites/de/images/'

META = dict(fichier='la-chute-du-mur-et-la-reunification', langue='allemand', dossier='allemagne', fil=('Allemagne', 'La chute du Mur'),
  titre=("La chute du Mur · Civilisation germanophone", "Mauerfall und Einheit · Landeskunde"),
  og="La chute du Mur", photo=IM + 'mur-porte-brandebourg.webp', pays='Allemagne', accent='#0f7a6b', gauche=3,
  desc=("Cours complet sur la chute du mur de Berlin et la réunification : crise de la RDA, révolution pacifique, 9 novembre 1989, "
        "unité de 1990, traité Deux plus Quatre et prix de l'unité, avec 10 mots pour ta copie."))

HERO = dict(h1size=46,
  kick=('Civilisation germanophone · Allemagne · Fiche 03', 'Landeskunde · Deutschland · Blatt 03'),
  h1=("La chute du Mur<br>et la réunification", 'Mauerfall und<br>Wiedervereinigung'),
  chapo=("En moins d'un an, de l'automne 1989 à octobre 1990, la RDA s'effondre et l'Allemagne est <strong>réunifiée</strong>, sans guerre ni effusion de sang. La population, le changement de cap à Moscou et l'habileté diplomatique du chancelier <strong>Helmut Kohl</strong> expliquent cette accélération. Mais l'unité a eu un prix, surtout à l'Est.",
         "In weniger als einem Jahr, vom Herbst 1989 bis Oktober 1990, bricht die DDR zusammen und Deutschland wird <strong>wiedervereinigt</strong>, ohne Krieg und ohne Blutvergießen. Das Volk, der Kurswechsel in Moskau und die Diplomatie von Kanzler <strong>Helmut Kohl</strong> erklären das Tempo. Doch die Einheit hatte ihren Preis, vor allem im Osten."),
  quote=("« Nous sommes <span style=\"white-space: nowrap\">le peuple ! »</span>",
         "„Wir sind <span style=\"white-space: nowrap\">das Volk!“</span>"),
  qsrc=("Slogan des manifestants de Leipzig, automne 1989 (« Wir sind das Volk »)",
        "Ruf der Demonstranten in Leipzig, Herbst 1989"),
  img=IM + 'mur-porte-brandebourg.webp',
  alt=("Une foule debout sur le mur de Berlin devant la porte de Brandebourg", "Menschen stehen auf der Berliner Mauer vor dem Brandenburger Tor"),
  cap=("La foule sur le Mur devant la porte de Brandebourg, novembre 1989.", "Menschen auf der Mauer am Brandenburger Tor, November 1989."),
  ess=(("L'essentiel en 3 idées", 'Das Wichtigste in 3 Punkten'), [
    (("Un peuple et une occasion", "Ein Volk und eine Chance"), ("La crise de la RDA et la retenue de Moscou laissent les manifestants imposer le changement.", "Die Krise der DDR und Moskaus Zurückhaltung erlauben den Demonstranten, den Wandel zu erzwingen.")),
    (("Une unité très rapide", "Eine sehr schnelle Einheit"), ("La RDA rejoint la République fédérale en 1990, avec l'accord des grandes puissances.", "Die DDR tritt 1990 der Bundesrepublik bei, mit Zustimmung der Großmächte.")),
    (("Un coût durable", "Ein langer Preis"), ("La transition économique brutale laisse à l'Est un sentiment d'injustice encore vif.", "Der harte wirtschaftliche Umbruch hinterlässt im Osten bis heute ein Gefühl der Ungerechtigkeit.")),
  ]),
)

CHAPS = [
dict(
  t=("Pourquoi la RDA craque", "Warum die DDR zerbricht"),
  subs=[
    (("Moscou ne sauvera plus ses alliés", "Moskau rettet seine Verbündeten nicht mehr"),
     ["À partir de 1985, Mikhaïl Gorbatchev réforme l'URSS avec la <strong>glasnost</strong>, la transparence, et la <strong>perestroïka</strong>, la restructuration. Il renonce à imposer par les armes le communisme aux pays frères. Honecker, lui, refuse toute réforme. Le régime est-allemand perd ainsi son garant : pour la première fois, des manifestants peuvent défier le pouvoir sans craindre les chars soviétiques. Les dirigeants est-allemands vont jusqu'à interdire certains journaux soviétiques.",
      "Ab 1985 reformiert Michail Gorbatschow die Sowjetunion mit <strong>Glasnost</strong>, Offenheit, und <strong>Perestroika</strong>, Umgestaltung. Er verzichtet darauf, den Sozialismus in den Bruderländern mit Waffen durchzusetzen. Honecker lehnt jede Reform ab. Damit verliert das Regime seinen Garanten: Erstmals können Demonstranten die Macht herausfordern, ohne Panzer zu fürchten. Die SED verbietet sogar manche sowjetischen Zeitschriften."]),
    (("Une économie à bout de souffle", "Eine Wirtschaft am Ende"),
     ["La RDA s'endette pour maintenir des <strong>prix subventionnés</strong>, et ses usines vieillissent. L'environnement est très pollué, les villes se dégradent, les pénuries s'aggravent. La télévision de l'Ouest montre chaque soir une autre vie possible. Beaucoup ne croient plus aux promesses du parti, et les jeunes surtout ne voient plus d'<strong>avenir</strong> dans le pays.",
      "Die DDR verschuldet sich, um <strong>subventionierte Preise</strong> zu halten, und ihre Fabriken veralten. Die Umwelt ist stark verschmutzt, die Städte verfallen, der Mangel wächst. Das Westfernsehen zeigt jeden Abend ein anderes Leben. Viele glauben den Versprechen der Partei nicht mehr, und gerade Junge sehen im Land keine <strong>Zukunft</strong>."]),
    (("Une fraude électorale réveille l'opposition", "Wahlfälschung weckt die Opposition"),
     ["En mai 1989, des opposants surveillent le dépouillement des élections locales et prouvent la <strong>fraude</strong>. La protestation s'organise autour des églises, puis de nouveaux mouvements comme le <strong>Neues Forum</strong> à l'automne. Ils ne demandent pas d'abord l'unité avec l'Ouest, mais le droit de parler, de voyager et de réformer leur propre pays. Le trucage, pratique ancienne, devient cette fois public et insupportable.",
      "Im Mai 1989 überwachen Oppositionelle die Auszählung der Kommunalwahlen und weisen die <strong>Fälschung</strong> nach. Der Protest sammelt sich in den Kirchen, dann in neuen Bewegungen wie dem <strong>Neuen Forum</strong> im Herbst. Sie fordern zunächst nicht die Einheit mit dem Westen, sondern das Recht, zu reden, zu reisen und das eigene Land zu reformieren. Die alte Praxis wird nun öffentlich und unerträglich."]),
  ],
  side=[
    ('fig', IM + 'mur-40-ans-rda.webp', ("Des dirigeants à la tribune lors du 40e anniversaire de la RDA", "Ehrengäste auf der Tribüne beim 40. Jahrestag der DDR"),
       ("Berlin-Est, 7 octobre 1989 : la tribune du 40e anniversaire de la RDA, avec Erich Honecker.", "Ost-Berlin, 7. Oktober 1989: die Ehrentribüne zum 40. Jahrestag der DDR mit Erich Honecker.")),
    ('lignes', ("Élections locales du 7 mai 1989", "Kommunalwahlen am 7. Mai 1989"),
       [(("Score officiel de la liste unique", "Offizielles Ergebnis der Einheitsliste"), "98,9 %", 99, '#9db4de')],
       ("Résultat officiel, contesté par des observateurs", "Amtliches Ergebnis, von Beobachtern bestritten")),
    ('texte', ("La « doctrine Sinatra »", "Die „Sinatra-Doktrin“"),
       [("Un porte-parole soviétique plaisante en 1989 : chaque pays fera « à sa manière », comme dans la chanson <i>My Way</i>.", "Ein sowjetischer Sprecher scherzt 1989: Jedes Land gehe seinen Weg, wie im Lied <i>My Way</i>.")],
       ("Guennadi Guerassimov, octobre 1989", "Gennadi Gerassimow, Oktober 1989")),
  ],
  ret=("La RDA cumule une économie épuisée, une société lasse et un protecteur qui se retire.",
       "Die DDR hat eine erschöpfte Wirtschaft, eine müde Gesellschaft und einen Schutzherrn, der sich zurückzieht."),
),
dict(
  t=("L'automne 1989", "Der Herbst 1989"),
  subs=[
    (("La frontière hongroise ouvre une brèche", "Die ungarische Grenze reißt ein Loch"),
     ["Pendant l'été 1989, la Hongrie démonte sa clôture avec l'Autriche, puis, en septembre, laisse passer les Est-Allemands vers l'Ouest. Des milliers d'autres s'entassent dans les ambassades ouest-allemandes, notamment à <strong>Prague</strong>. Le 30 septembre, le ministre Hans-Dietrich Genscher leur annonce depuis un balcon qu'ils peuvent partir. La fuite redevient un <strong>phénomène de masse</strong>. La télévision de l'Ouest diffuse les images des trains de réfugiés. Pour le régime, c'est une humiliation publique à la veille de son anniversaire.",
      "Im Sommer 1989 baut Ungarn den Zaun zu Österreich ab und lässt im September DDR-Bürger in den Westen ziehen. Tausende weitere drängen in die westdeutschen Botschaften, vor allem in <strong>Prag</strong>. Am 30. September verkündet Außenminister Hans-Dietrich Genscher vom Balkon, dass sie ausreisen dürfen. Die Flucht wird wieder zum <strong>Massenphänomen</strong>. Das Westfernsehen zeigt die Züge mit den Flüchtlingen. Für das Regime ist das kurz vor dem Jubiläum eine öffentliche Blamage."]),
    (("« Nous sommes le peuple » s'entend à Leipzig", "In Leipzig erklingt „Wir sind das Volk“"),
     ["Chaque lundi, après des prières pour la paix, les Leipzigois défilent de plus en plus nombreux. Le 9 octobre, on redoute un massacre comme à Pékin quelques mois plus tôt. Des personnalités, dont le chef d'orchestre <strong>Kurt Masur</strong>, appellent au calme, et les forces de l'ordre n'interviennent pas. La peur <strong>change de camp</strong> : la rue a gagné. La non-violence des manifestants prive le régime de tout prétexte pour frapper. Les jours suivants, les cortèges grossissent encore dans tout le pays.",
      "Jeden Montag ziehen nach den Friedensgebeten immer mehr Leipziger durch die Stadt. Am 9. Oktober fürchtet man ein Massaker wie Monate zuvor in Peking. Prominente, darunter der Dirigent <strong>Kurt Masur</strong>, mahnen zur Ruhe, und die Sicherheitskräfte greifen nicht ein. Die Angst <strong>wechselt die Seite</strong>: Die Straße hat gesiegt. Die Gewaltlosigkeit nimmt dem Regime jeden Vorwand zum Zuschlagen. In den folgenden Tagen wachsen die Züge im ganzen Land weiter."]),
    (("Le pouvoir cède morceau par morceau", "Die Macht gibt Stück für Stück nach"),
     ["Le 18 octobre, Honecker est écarté par ses propres camarades et remplacé par Egon Krenz, qui promet un « tournant ». Le 4 novembre, à Berlin-Est, une foule immense réclame la <strong>liberté d'expression</strong> et de réunion, à la télévision en direct. Le parti ne maîtrise plus rien : il cherche à calmer la population par des <strong>concessions</strong> sur les voyages. Les départs vers l'Ouest continuent pourtant, ce qui accroît la pression. Le gouvernement entier démissionne début novembre.",
      "Am 18. Oktober wird Honecker von den eigenen Genossen abgesetzt, ihm folgt Egon Krenz, der eine „Wende“ verspricht. Am 4. November fordert in Ost-Berlin eine riesige Menge <strong>Meinungs- und Versammlungsfreiheit</strong>, live im Fernsehen. Die Partei hat nichts mehr im Griff und versucht, die Menschen mit <strong>Zugeständnissen</strong> bei Reisen zu beruhigen. Doch die Ausreisen gehen weiter und erhöhen den Druck. Anfang November tritt die ganze Regierung zurück."]),
  ],
  side=[
    ('fig', IM + 'mur-leipzig-1989.webp', ("Une foule de manifestants à Leipzig avec des banderoles", "Demonstranten in Leipzig mit Transparenten"),
       ("Leipzig, 23 octobre 1989 : une manifestation du lundi.", "Leipzig, 23. Oktober 1989: eine Montagsdemonstration.")),
    ('lignes', ("Manifestants à Leipzig, le lundi", "Montagsdemonstranten in Leipzig"),
       [(("2 octobre", "2. Oktober"), "≈ 20 000", 7, '#9db4de'), (("9 octobre", "9. Oktober"), "≈ 70 000", 23, '#1f4e96'), (("23 octobre", "23. Oktober"), "≈ 300 000", 100, '#b3282d')],
       ("Estimations courantes", "Gängige Schätzungen")),
    ('texte', ("Les bougies", "Die Kerzen"),
       [("Les manifestants portent des bougies : une main tient la flamme, l'autre la protège, et aucune ne peut jeter de pierre.", "Die Demonstranten tragen Kerzen: Eine Hand hält das Licht, die andere schützt es, und keine wirft Steine.")],
       ("Symbole de la non-violence de 1989", "Symbol der Gewaltlosigkeit 1989")),
  ],
  ret=("L'exode et les défilés du lundi font céder un pouvoir qui n'ose plus tirer.",
       "Ausreisewelle und Montagsdemonstrationen zwingen eine Macht zum Nachgeben, die nicht mehr schießen will."),
),
dict(
  t=("La nuit du 9 novembre", "Die Nacht des 9. November"),
  subs=[
    (("Une phrase mal préparée ouvre le Mur", "Ein schlecht vorbereiteter Satz öffnet die Mauer"),
     ["Le soir du 9 novembre, le porte-parole du parti, Günter <strong>Schabowski</strong>, annonce à la télévision une nouvelle règle pour les voyages, qu'il connaît mal. Interrogé sur la date, il répond, hésitant, qu'elle s'applique « <strong>immédiatement</strong> ». Les médias de l'Ouest relaient aussitôt que la frontière est ouverte, et des milliers de Berlinois de l'Est se dirigent vers les postes de passage.",
      "Am Abend des 9. November stellt SED-Sprecher Günter <strong>Schabowski</strong> im Fernsehen eine neue Reiseregelung vor, die er kaum kennt. Nach dem Termin gefragt, sagt er zögernd, sie gelte „<strong>sofort, unverzüglich</strong>“. Die Westmedien melden, die Grenze sei offen, und Tausende Ost-Berliner ziehen zu den Übergängen."]),
    (("Les gardes-frontières renoncent à tirer", "Die Grenzer verzichten darauf zu schießen"),
     ["Sans ordres clairs, les gardes de la <strong>Bornholmer Straße</strong> sont débordés par la foule. Leur chef finit par ouvrir la barrière dans la soirée. D'autres passages suivent. Toute la nuit, des inconnus de l'Est et de l'Ouest s'embrassent, grimpent sur le Mur et l'attaquent à coups de marteau : on les appellera les <strong>piverts du Mur</strong>.",
      "Ohne klare Befehle geraten die Grenzer an der <strong>Bornholmer Straße</strong> unter den Druck der Menge. Ihr Vorgesetzter öffnet schließlich am Abend den Schlagbaum. Weitere Übergänge folgen. Die ganze Nacht umarmen sich Fremde aus Ost und West, klettern auf die Mauer und hämmern Stücke heraus: die <strong>Mauerspechte</strong>."]),
    (("Une révolution pacifique, pas un accident", "Eine friedliche Revolution, kein Zufall"),
     ["L'ouverture du Mur tient à une erreur de communication, mais elle n'aurait pas eu lieu sans des mois de <strong>pression populaire</strong>, ni sans la retenue de Moscou. Les Allemands parlent de « <strong>révolution pacifique</strong> » pour souligner le rôle des citoyens. C'est l'une des rares dictatures renversées sans violence, à la différence de la Roumanie quelques semaines plus tard.",
      "Die Öffnung der Mauer beruht auf einer Kommunikationspanne, doch ohne Monate <strong>Druck der Bürger</strong> und Moskaus Zurückhaltung wäre sie nicht geschehen. Die Deutschen sprechen von der „<strong>friedlichen Revolution</strong>“, um die Rolle der Menschen zu betonen. Kaum eine Diktatur endete so gewaltlos, anders als Rumänien wenige Wochen später."]),
  ],
  side=[
    ('fig', IM + 'mur-schabowski.webp', ("La salle de presse remplie de caméras face à la tribune", "Der Pressesaal voller Kameras vor dem Podium"),
       ("Berlin-Est, 9 novembre 1989 : la conférence de presse de Günter Schabowski.", "Ost-Berlin, 9. November 1989: die Pressekonferenz von Günter Schabowski.")),
    ('fig', IM + 'mur-bornholmer.webp', ("Des voitures Trabant et une foule au poste-frontière de la Bornholmer Straße", "Trabis und Menschen am Grenzübergang Bornholmer Straße"),
       ("Poste-frontière de la Bornholmer Straße, 10 novembre 1989.", "Grenzübergang Bornholmer Straße am 10. November 1989.")),
  ],
  ret=("Le Mur tombe parce que des foules y vont et que personne n'ose plus les arrêter.",
       "Die Mauer fällt, weil Massen hingehen und niemand sie mehr aufhalten will."),
),
dict(
  t=("Vers l'unité", "Der Weg zur Einheit"),
  subs=[
    (("Du « peuple » à « un seul peuple »", "Vom „Volk“ zum „einen Volk“"),
     ["Après le 9 novembre, le slogan change : « nous sommes <strong>un</strong> peuple ». Beaucoup veulent désormais rejoindre l'Ouest et ses salaires. Dès le 28 novembre, Helmut Kohl présente un plan en dix points vers l'unité, sans avoir prévenu ses alliés. L'exode continue, et la RDA se vide : attendre devient <strong>impossible</strong>. Dans la rue, le drapeau de la RDA est souvent découpé de son emblème.",
      "Nach dem 9. November ändert sich der Ruf: „Wir sind <strong>ein</strong> Volk“. Viele wollen nun zum Westen und seinen Löhnen gehören. Schon am 28. November stellt Helmut Kohl einen Zehn-Punkte-Plan zur Einheit vor, ohne die Verbündeten zu informieren. Die Abwanderung geht weiter, die DDR blutet aus: Warten wird <strong>unmöglich</strong>. Auf der Straße schneiden viele das Staatswappen aus der DDR-Fahne."]),
    (("Les électeurs choisissent l'unité rapide", "Die Wähler wollen die schnelle Einheit"),
     ["En mars 1990, les premières élections libres de RDA donnent une large victoire à l'<strong>Alliance pour l'Allemagne</strong>, soutenue par Kohl, qui promet la monnaie de l'Ouest. Les groupes de citoyens qui avaient lancé la révolution, favorables à une réforme de la RDA, obtiennent très peu de voix. Le mandat est clair : rejoindre la République fédérale sans <strong>attendre</strong>.",
      "Im März 1990 bringen die ersten freien Wahlen der DDR der von Kohl unterstützten <strong>Allianz für Deutschland</strong> einen klaren Sieg: Sie verspricht die D-Mark. Die Bürgergruppen, die die Revolution begannen und eine reformierte DDR wollten, erhalten sehr wenige Stimmen. Das Mandat ist eindeutig: <strong>ohne Zögern</strong> der Bundesrepublik beitreten."]),
    (("La monnaie unit les deux pays avant le droit", "Die Währung eint vor dem Recht"),
     ["Le 1er juillet 1990, le mark de l'Ouest devient la monnaie de l'Est, avec une conversion très favorable des salaires. La RDA adhère ensuite à la République fédérale selon l'<strong>article 23</strong> de la Loi fondamentale, sans nouvelle constitution. Le 3 octobre 1990, l'Allemagne est <strong>réunifiée</strong>, et Berlin redevient la capitale, puis le siège du gouvernement. Une étape décisive est franchie : les magasins se remplissent de produits de l'Ouest.",
      "Am 1. Juli 1990 wird die D-Mark Währung im Osten, mit sehr günstigem Umtausch der Löhne. Dann tritt die DDR nach <strong>Artikel 23</strong> des Grundgesetzes der Bundesrepublik bei, ohne neue Verfassung. Am 3. Oktober 1990 ist Deutschland <strong>vereint</strong>, Berlin wird wieder Hauptstadt und bald auch Regierungssitz. Die Läden füllen sich nun mit Westwaren."]),
  ],
  side=[
    ('fig', IM + 'mur-kohl-modrow.webp', ("Helmut Kohl et Hans Modrow à la porte de Brandebourg entourés de monde", "Helmut Kohl und Hans Modrow am Brandenburger Tor"),
       ("22 décembre 1989 : réouverture de la porte de Brandebourg, avec Kohl et le Premier ministre de RDA Hans Modrow.", "22. Dezember 1989: Öffnung des Brandenburger Tors mit Kohl und DDR-Ministerpräsident Hans Modrow.")),
    ('lignes', ("Élections du 18 mars 1990 en RDA", "Volkskammerwahl am 18. März 1990"),
       [(("Alliance pour l'Allemagne", "Allianz für Deutschland"), "48 %", 100, '#14213d'), (("SPD", "SPD"), "22 %", 46, '#b3282d'), (("PDS (ex-SED)", "PDS (ehemals SED)"), "16 %", 34, '#9db4de'), (("Mouvements citoyens", "Bündnis 90"), "3 %", 6, '#1f4e96')],
       ("Résultats officiels arrondis", "Gerundetes amtliches Ergebnis")),
  ],
  ret=("En moins d'un an, le vote, la monnaie puis le droit font de deux États un seul.",
       "In weniger als einem Jahr machen Wahl, Währung und Recht aus zwei Staaten einen."),
),
dict(
  t=("L'accord des voisins", "Die Zustimmung der Nachbarn"),
  subs=[
    (("Les alliés redoutent une Allemagne plus forte", "Die Verbündeten fürchten ein stärkeres Deutschland"),
     ["À Londres comme à Paris, on s'inquiète. Margaret <strong>Thatcher</strong> se méfie ouvertement, François <strong>Mitterrand</strong> veut l'assurance que l'Allemagne restera ancrée en Europe. Les États-Unis, eux, soutiennent l'unité à condition que le pays reste dans l'OTAN. Kohl rassure en liant l'unité à la construction européenne, bientôt couronnée par la monnaie unique.",
      "In London wie in Paris ist man besorgt. Margaret <strong>Thatcher</strong> ist offen misstrauisch, François <strong>Mitterrand</strong> will die Gewissheit, dass Deutschland fest in Europa bleibt. Die USA unterstützen die Einheit, wenn das Land in der NATO bleibt. Kohl beruhigt, indem er die Einheit mit der europäischen Einigung verknüpft, bald mit der gemeinsamen Währung."]),
    (("Le traité « Deux plus Quatre » rend la souveraineté", "Der Zwei-plus-Vier-Vertrag bringt die Souveränität"),
     ["Signé à Moscou en septembre 1990 par les deux Allemagnes et les quatre anciens occupants, il met fin à leurs droits sur le pays. L'Allemagne unie renonce aux <strong>armes atomiques</strong>, limite son armée, et les troupes soviétiques doivent partir. Contre des aides financières, Gorbatchev accepte que le pays entier reste dans l'<strong>OTAN</strong>.",
      "Der im September 1990 in Moskau unterzeichnete Vertrag der beiden deutschen Staaten mit den vier Siegermächten beendet deren Rechte. Das vereinte Deutschland verzichtet auf <strong>Atomwaffen</strong>, begrenzt sein Heer, und die sowjetischen Truppen ziehen ab. Gegen Finanzhilfen akzeptiert Gorbatschow, dass das ganze Land in der <strong>NATO</strong> bleibt."]),
    (("La frontière avec la Pologne devient définitive", "Die Grenze zu Polen wird endgültig"),
     ["Depuis 1945, les territoires à l'est de l'<strong>Oder et de la Neisse</strong> sont polonais, sans traité de paix définitif. L'Allemagne unie reconnaît cette frontière par un accord avec Varsovie en novembre 1990. Elle renonce ainsi à toute revendication sur les anciens territoires, un geste essentiel pour rassurer ses voisins et préparer la <strong>réconciliation</strong> germano-polonaise.",
      "Seit 1945 gehören die Gebiete östlich von <strong>Oder und Neiße</strong> zu Polen, ohne endgültigen Friedensvertrag. Das vereinte Deutschland erkennt diese Grenze im November 1990 in einem Vertrag mit Warschau an. Damit verzichtet es auf Ansprüche auf die früheren Gebiete, ein wichtiges Signal an die Nachbarn und für die deutsch-polnische <strong>Aussöhnung</strong>."]),
  ],
  side=[
    ('fig', IM + 'mur-deux-plus-quatre.webp', ("Les signatures manuscrites des ministres au bas du traité", "Die Unterschriften der Außenminister unter dem Vertrag"),
       ("Moscou, 12 septembre 1990 : les signatures des ministres des puissances au bas du traité.", "Moskau, 12. September 1990: Unterschriften der Außenminister unter dem Vertrag.")),
    ('lignes', ("Limite de l'armée allemande", "Obergrenze der Bundeswehr"),
       [(("Hommes, au maximum", "Soldaten, höchstens"), "370 000", 100, '#14213d')],
       ("Traité Deux plus Quatre, article 3", "Zwei-plus-Vier-Vertrag, Artikel 3")),
    ('texte', ("Le retrait soviétique", "Der sowjetische Abzug"),
       [("Les dernières troupes russes quittent l'Allemagne en août 1994.", "Die letzten russischen Truppen verlassen Deutschland im August 1994.")],
       ("Gouvernement fédéral", "Bundesregierung")),
  ],
  ret=("L'unité est acceptée parce que l'Allemagne unie s'engage à rester pacifique, européenne et à l'Ouest.",
       "Die Einheit wird akzeptiert, weil das vereinte Deutschland friedlich, europäisch und im Westen bleiben will."),
),
dict(
  t=("Le prix de l'unité", "Der Preis der Einheit"),
  subs=[
    (("La Treuhand privatise à marche forcée", "Die Treuhand privatisiert im Eiltempo"),
     ["Un organisme public, la <strong>Treuhandanstalt</strong>, reçoit les entreprises d'État de la RDA pour les privatiser ou les fermer. Confrontées du jour au lendemain à la concurrence de l'Ouest, beaucoup ne tiennent pas. Le <strong>chômage</strong> explose à l'Est, et la Treuhand reste un symbole de dépossession, d'autant que les repreneurs viennent souvent de l'Ouest. Les terrains et les usines de l'Est passent souvent entre des mains venues de l'Ouest.",
      "Eine staatliche Anstalt, die <strong>Treuhand</strong>, übernimmt die volkseigenen Betriebe der DDR, um sie zu privatisieren oder zu schließen. Plötzlich im Wettbewerb mit dem Westen, halten viele nicht durch. Die <strong>Arbeitslosigkeit</strong> im Osten schnellt hoch, und die Treuhand bleibt Symbol der Enteignung, zumal die Käufer oft aus dem Westen kommen. Grundstücke und Fabriken im Osten gehen oft an Käufer aus dem Westen."]),
    (("Une émigration vers l'Ouest qui pèse longtemps", "Die Abwanderung wirkt lange nach"),
     ["Pendant des années, des Allemands de l'Est, surtout des jeunes et des femmes, partent travailler à l'Ouest. Des villes se vident, des écoles ferment, la population <strong>vieillit</strong>. L'argent versé pour reconstruire les routes, les bâtiments et les réseaux, notamment grâce à une <strong>surtaxe de solidarité</strong>, a modernisé l'Est sans combler tous les écarts. Cet exode pèse encore sur la carte électorale.",
      "Jahrelang gehen Ostdeutsche, besonders junge Menschen und Frauen, zur Arbeit in den Westen. Städte leeren sich, Schulen schließen, die Bevölkerung <strong>altert</strong>. Das Geld für Straßen, Gebäude und Netze, auch aus dem <strong>Solidaritätszuschlag</strong>, hat den Osten modernisiert, ohne alle Unterschiede zu beseitigen. Diese Abwanderung prägt bis heute die Wahlkarte."]),
    (("Une fête nationale, et un débat toujours ouvert", "Ein Feiertag und eine offene Debatte"),
     ["Le 3 octobre est devenu la fête nationale. En 2026, elle a été célébrée à <strong>Brême</strong>, et le président a rappelé que la liberté doit être défendue. Les Allemands reconnaissent les succès de l'unité, mais beaucoup à l'Est se jugent encore mal représentés dans les postes de direction. Ce <strong>ressentiment</strong> pèse sur les votes d'aujourd'hui.",
      "Der 3. Oktober ist heute Nationalfeiertag. 2026 wurde er in <strong>Bremen</strong> gefeiert, und der Bundespräsident mahnte, die Freiheit müsse verteidigt werden. Die Deutschen sehen die Erfolge der Einheit, doch viele im Osten fühlen sich in Führungsämtern schlecht vertreten. Dieser <strong>Groll</strong> wirkt bis in die heutigen Wahlen."]),
  ],
  side=[
    ('lignes', ("Ce que reprend la Treuhand en 1990", "Was die Treuhand 1990 übernimmt"),
       [(("Entreprises, environ", "Betriebe, rund"), "8 500", 100, '#14213d'), (("Salariés concernés, environ", "Beschäftigte, rund"), "4 millions", 100, '#b3282d')],
       ("Agence fédérale pour l'éducation civique (bpb)", "Bundeszentrale für politische Bildung (bpb)")),
    ('lignes', ("Salaires : l'écart persiste", "Löhne: Die Kluft bleibt"),
       [(("Ouest, par rapport à l'Est, en 2024", "Westen im Vergleich zum Osten, 2024"), "+21 %", 100, '#14213d')],
       ("Office fédéral de la statistique (Destatis)", "Statistisches Bundesamt (Destatis)")),
    ('lignes', ("Vers l'Ouest, solde migratoire", "Wanderungsverlust Richtung Westen"),
       [(("Départs nets de l'Est, 1991-2025 (hors Berlin)", "Netto aus dem Osten 1991–2025 (ohne Berlin)"), "≈ 1,2 million", 100, '#b3282d')],
       ("Office fédéral de la statistique (Destatis)", "Statistisches Bundesamt (Destatis)")),
  ],
  ret=("L'unité politique est réussie, l'unité sociale reste un chantier.",
       "Die politische Einheit ist gelungen, die soziale bleibt eine Baustelle."),
),
]

MOTS = [('die Wiedervereinigung', 'la réunification'), ('der Mauerfall', 'la chute du Mur'), ('die friedliche Revolution', 'la révolution pacifique'),
        ('die Ausreisewelle', "la vague de départs"), ('die Montagsdemonstration', 'la manifestation du lundi'), ('die Reisefreiheit', 'la liberté de voyager'),
        ('die Währungsunion', "l'union monétaire"), ('der Beitritt', "l'adhésion"), ('die Souveränität', 'la souveraineté'), ('die Abwanderung', "l'exode, l'émigration")]

ARTICLE = dict(href='../../../../actualites/de/articles/jour-unite-allemande-breme.html',
  img=A + 'jour-unite-allemande-breme.webp',
  alt=("Image de l'article sur la fête de l'unité allemande à Brême", "Bild zum Artikel über den Tag der Deutschen Einheit in Bremen"),
  meta=("Allemagne · Octobre 2026", "Deutschland · Oktober 2026"),
  titre=("36 ans d'unité à Brême", "36 Jahre Einheit in Bremen"),
  resume=("Le président Steinmeier y rappelle que la <strong>révolution pacifique</strong> et la liberté ne se défendent pas toutes seules.",
          "Bundespräsident Steinmeier erinnert daran, dass die <strong>friedliche Revolution</strong> und die Freiheit sich nicht von selbst verteidigen."))

SOURCES = [
  (("En ligne", "Online"), 'bpb', '#e3eefb', '#1d4fa0',
   ("La réunification, dossier de l'Agence fédérale pour l'éducation civique (en allemand).", "Deutsche Einheit, Dossier der Bundeszentrale für politische Bildung."),
   'https://www.bpb.de/themen/deutsche-einheit/', ("bpb : ouvrir la source", "bpb: Quelle öffnen")),
  (("En ligne", "Online"), 'Chronik der Mauer', '#fbe9ea', '#a3232a',
   ("La chronique du mur de Berlin, jour par jour (en allemand).", "Die Chronik der Mauer, Tag für Tag."),
   'https://www.chronik-der-mauer.de/', ("Chronik der Mauer : ouvrir la source", "Chronik der Mauer: Quelle öffnen")),
  (("Août 2025", "August 2025"), 'Destatis', '#dff1ee', '#0b6158',
   ("La population depuis 1990, Est et Ouest (en allemand).", "Bevölkerung seit 1990 in Ost und West."),
   'https://www.destatis.de/DE/Presse/Pressemitteilungen/2025/08/PD25_N047_12.html', ("Destatis : ouvrir la source", "Destatis: Quelle öffnen")),
]
