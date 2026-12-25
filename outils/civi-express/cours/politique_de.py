"""Cours complet « La politique étrangère » (fiche 24 de l'Allemagne), contenu bilingue (fr, de).

Construit par `python3 outils/civi-express/cours/bati.py politique_de`. Base : articles du site (Asie, Conseil de sécurité,
ambassade à Kyiv, Coalition des volontaires) et recherches du 25 décembre 2026 (Chine : déficit Destatis, visite de Merz ;
Israël : licences d'armes). Ne reprend ni l'Ostpolitik détaillée (02), ni le gaz russe de l'ère Merkel (05), ni l'accord de
Luxembourg avec Israël (04), ni le retrait de soldats américains (23), ni le Mercosur (21, 22).
"""
IM = 'images/'
A = '../../../../actualites/de/images/'
H = '../../../../premiere_annee/hgg/'

META = dict(fichier='la-politique-etrangere', langue='allemand', dossier='allemagne', fil=('Allemagne', "Politique étrangère"),
  titre=("La politique étrangère · Civilisation germanophone", "Die Außenpolitik · Landeskunde"),
  og="La politique étrangère de l'Allemagne", photo=A + 'allemagne-merz-asie-singapour-tokyo-seoul-2026.webp', pays='Allemagne', accent='#a04a14', gauche=3,
  desc=("Cours complet sur la politique étrangère allemande : ancrage à l'Ouest, lien américain, rupture avec la Russie, Chine, Israël "
        "et recherche de nouveaux alliés, avec 10 mots pour ta copie."))

HERO = dict(h1size=50,
  kick=('Civilisation germanophone · Allemagne · Fiche 24', 'Landeskunde · Deutschland · Blatt 24'),
  h1=('La politique<br>étrangère', 'Die<br>Außenpolitik'),
  chapo=("Longtemps discrète, l'Allemagne veut désormais peser sur la scène mondiale. Ancrée à l'<strong>Ouest</strong>, elle vit la rupture avec la Russie, des doutes sur l'allié américain et une relation difficile avec la <strong>Chine</strong>. Elle cherche de nouveaux partenaires, sans toujours convaincre.",
         "Lange zurückhaltend, will Deutschland nun international mehr Gewicht. Fest im <strong>Westen</strong> verankert, erlebt es den Bruch mit Russland, Zweifel am amerikanischen Partner und ein schwieriges Verhältnis zu <strong>China</strong>. Neue Partner sucht es, doch nicht immer mit Erfolg."),
  quote=("« Cette responsabilité historique de l'Allemagne fait partie de la raison d'État de <span style=\"white-space: nowrap\">mon pays. »</span>",
         "„Diese historische Verantwortung Deutschlands ist Teil der Staatsräson <span style=\"white-space: nowrap\">meines Landes.“</span>"),
  qsrc=("Angela Merkel, devant la Knesset, mars 2008", "Angela Merkel vor der Knesset, März 2008"),
  img=A + 'allemagne-merz-asie-singapour-tokyo-seoul-2026.webp', pos='70% 50%',
  alt=("Friedrich Merz marche aux côtés d'un dirigeant à Singapour", "Friedrich Merz geht neben einem Regierungschef in Singapur"),
  cap=("Octobre 2026 : en tournée en Asie, Friedrich Merz cherche des partenaires hors de Chine.", "Oktober 2026: Auf seiner Asienreise sucht Friedrich Merz Partner jenseits Chinas."),
  ess=(("L'essentiel en 3 idées", 'Das Wichtigste in 3 Punkten'), [
    (("L'héritage de la retenue", "Das Erbe der Zurückhaltung"), ("L'Ouest, le multilatéralisme et la diplomatie.", "Westen, Multilateralismus und Diplomatie.")),
    (("Des certitudes ébranlées", "Gewissheiten wanken"), ("Russie, États-Unis et Chine obligent à repenser.", "Russland, USA und China zwingen zum Umdenken.")),
    (("De nouveaux partenaires", "Neue Partner"), ("Asie et Sud global, avec des succès inégaux.", "Asien und globaler Süden, mit gemischtem Erfolg.")),
  ]),
)

CHAPS = [
dict(
  t=("L'héritage de la retenue", "Das Erbe der Zurückhaltung"),
  subs=[
    (("Choisir l'Ouest", "Die Westbindung"),
     ["Après 1949, Konrad Adenauer lie la République fédérale au camp occidental : adhésion à l'OTAN, construction européenne, réconciliation avec la France. Cette <strong>Westbindung</strong> fonde toute la politique étrangère allemande. Elle assure la sécurité sans laisser le pays jouer cavalier seul, ce que ses voisins auraient redouté au sortir de la guerre.",
      "Nach 1949 bindet Konrad Adenauer die Bundesrepublik an den Westen: NATO-Beitritt, europäische Einigung, Aussöhnung mit Frankreich. Diese <strong>Westbindung</strong> trägt die gesamte deutsche Außenpolitik. Sie sichert das Land, ohne dass es eigene Wege geht, was die Nachbarn nach dem Krieg gefürchtet hätten."]),
    (("La « puissance civile »", "Die „Zivilmacht“"),
     ["On a qualifié l'Allemagne de <strong>puissance civile</strong> : elle préfère la diplomatie, le commerce, l'aide au développement et le droit international à la force. Elle soutient l'ONU et agit avec d'autres. Cette culture, née du « plus jamais » d'après 1945, explique sa prudence devant toute intervention armée et son goût du consensus.",
      "Man nannte Deutschland eine <strong>Zivilmacht</strong>: Es setzt lieber auf Diplomatie, Handel, Entwicklungshilfe und Völkerrecht als auf Gewalt, stützt die UNO und handelt mit anderen. Diese aus dem „Nie wieder“ nach 1945 geborene Kultur erklärt die Scheu vor jedem Militäreinsatz und die Liebe zum Konsens."]),
    (("Un pays unifié et rassurant", "Ein geeintes, berechenbares Land"),
     ["La réunification inquiète d'abord certains voisins. L'Allemagne les rassure en renonçant à toute revendication territoriale et en s'ancrant davantage dans l'Europe et l'OTAN. L'<strong>Ostpolitik</strong> de Willy Brandt, qui avait renoué avec l'Est, reste une référence : le dialogue avec l'adversaire fait partie de la tradition.",
      "Die Einheit beunruhigt zunächst manche Nachbarn. Deutschland beruhigt sie, indem es auf alle Gebietsansprüche verzichtet und sich noch fester in Europa und NATO verankert. Willy Brandts <strong>Ostpolitik</strong>, die den Kontakt zum Osten wiederherstellte, bleibt ein Vorbild: Gespräch mit dem Gegner gehört zur Tradition."]),
  ],
  side=[
    ('fig', H + 'chapitre-5/images/pont-aerien-berlin-1948.webp', ("Des Berlinois regardent un avion du pont aérien", "Berliner sehen ein Flugzeug der Luftbrücke"),
       ("Berlin, 1948 : un avion du pont aérien descend vers l'aéroport de Tempelhof ; l'occupant devient protecteur.", "Berlin 1948: Ein Flugzeug der Luftbrücke landet in Tempelhof; die Besatzer werden Beschützer.")),
    ('texte', ("Trois repères", "Drei Daten"),
       [("1955 : entrée dans l'OTAN.", "1955: Beitritt zur NATO."),
        ("1973 : les deux États allemands entrent à l'ONU.", "1973: Beide deutschen Staaten treten der UNO bei."),
        ("1990 : la frontière avec la Pologne est reconnue.", "1990: Die Grenze zu Polen wird anerkannt.")],
       ("Repères", "Eckdaten")),
  ],
  ret=("Ouest, droit et dialogue : les trois piliers d'une politique longtemps prudente.",
       "Westen, Recht und Dialog: die drei Säulen einer lange vorsichtigen Politik."),
),
dict(
  t=("L'allié américain", "Der amerikanische Partner"),
  subs=[
    (("Un protecteur", "Eine Schutzmacht"),
     ["Depuis la guerre froide, les États-Unis garantissent la sécurité allemande : troupes stationnées, <strong>parapluie nucléaire</strong>, soutien à la réunification. Les Allemands y ont trouvé un confort qui leur permettait de dépenser peu pour leur armée et de se consacrer à l'économie. Cette dépendance a longtemps paru naturelle et sans risque.",
      "Seit dem Kalten Krieg sichern die USA Deutschland: stationierte Truppen, <strong>nuklearer Schirm</strong>, Unterstützung der Einheit. Die Deutschen lebten damit bequem, gaben wenig für die Armee aus und kümmerten sich um die Wirtschaft. Diese Abhängigkeit schien lange selbstverständlich und ungefährlich."]),
    (("La rupture de ton de 2025", "Der neue Ton 2025"),
     ["Le retour de Donald Trump change la donne : critiques virulentes de l'Europe, pressions sur les dépenses militaires et <strong>droits de douane</strong>. Le soir de sa victoire, en février 2025, Merz annonce vouloir obtenir une « indépendance » vis-à-vis de Washington. Un tel mot, dans la bouche d'un atlantiste convaincu, a marqué les esprits.",
      "Mit Donald Trumps Rückkehr ändert sich alles: scharfe Kritik an Europa, Druck bei den Rüstungsausgaben und <strong>Zölle</strong>. Am Wahlabend im Februar 2025 will Merz eine „Unabhängigkeit“ von Washington erreichen. Aus dem Mund eines überzeugten Transatlantikers hat dieses Wort besonders Gewicht."]),
    (("Ménager sans dépendre", "Halten, ohne abzuhängen"),
     ["Berlin refuse de rompre : il ménage l'alliance, achète des armes américaines et négocie, tout en préparant une Europe plus autonome. La guerre en Iran a toutefois montré qu'une critique allemande peut avoir un <strong>prix</strong>. L'enjeu est d'éviter à la fois la soumission et l'isolement, un équilibre difficile à tenir.",
      "Berlin will nicht brechen: Es pflegt das Bündnis, kauft amerikanische Waffen und verhandelt, während es Europa eigenständiger macht. Der Irankrieg zeigte allerdings, dass deutsche Kritik ihren <strong>Preis</strong> haben kann. Es gilt, weder unterwürfig noch isoliert zu sein, ein schwieriger Balanceakt."]),
  ],
  side=[
    ('fig', '../../anglais/etats-unis/images/monde-otan-2.webp', ("Harry Truman signe un document entouré d'hommes", "Harry Truman unterzeichnet ein Dokument"),
       ("Washington, 1949 : le président Truman signe l'acte qui fonde l'Alliance atlantique.", "Washington 1949: Präsident Truman unterzeichnet die Gründung der NATO.")),
    ('texte', ("Ce qui lie Berlin à Washington", "Was Berlin mit Washington verbindet"),
       [("Les soldats américains stationnés en Allemagne.", "Die in Deutschland stationierten US-Soldaten."),
        ("Des armes nucléaires américaines partagées.", "Geteilte amerikanische Atomwaffen."),
        ("Les États-Unis, premier débouché des exportations.", "Die USA als größter Abnehmer der Exporte.")],
       ("Trois liens", "Drei Bindungen")),
  ],
  ret=("L'allié reste indispensable, mais il n'est plus considéré comme acquis.",
       "Der Partner bleibt unverzichtbar, gilt aber nicht mehr als selbstverständlich."),
),
dict(
  t=("La Russie, de partenaire à menace", "Russland: vom Partner zur Bedrohung"),
  subs=[
    (("Le changement par le commerce", "Wandel durch Handel"),
     ["Longtemps, l'Allemagne a cru que les échanges rapprocheraient la Russie de l'Occident : c'est le « <strong>Wandel durch Handel</strong> ». Gaz bon marché contre marchandises et investissements, les intérêts étaient imbriqués. L'annexion de la Crimée en 2014 a provoqué des sanctions, sans que Berlin remette vraiment en cause ce pari.",
      "Lange glaubte Deutschland, Handel bringe Russland dem Westen näher: <strong>Wandel durch Handel</strong>. Billiges Gas gegen Waren und Investitionen, die Interessen waren verflochten. Die Annexion der Krim 2014 brachte Sanktionen, ohne dass Berlin diese Wette wirklich infrage stellte."]),
    (("Le choc de 2022", "Der Schock von 2022"),
     ["L'invasion à grande échelle de l'Ukraine ruine cette illusion. L'Allemagne renonce au gaz russe, arme et finance Kyiv et accueille des réfugiés. Friedrich Merz réunit à Berlin, le 19 novembre 2026, la <strong>Coalition des volontaires</strong>, une quarantaine de pays qui réclament que les Européens participent aux négociations de paix.",
      "Der Großangriff auf die Ukraine zerstört diese Illusion. Deutschland kappt russisches Gas, unterstützt Kiew militärisch und finanziell und nimmt Geflüchtete auf. Am 19. November 2026 versammelt Merz in Berlin die <strong>Koalition der Willigen</strong>, rund 40 Staaten, die Europas Platz am Verhandlungstisch fordern."]),
    (("Une confrontation qui s'aggrave", "Eine verschärfte Konfrontation"),
     ["Les relations sont au plus bas : sabotages attribués à Moscou, espionnage et menaces. En décembre 2026, un drone tombe près de l'ambassade d'Allemagne à Kyiv, et Berlin <strong>convoque</strong> l'ambassadeur de Russie. La question d'un dialogue futur reste ouverte, mais aucune paix n'est en vue et la confiance semble perdue pour longtemps.",
      "Die Beziehungen sind auf einem Tiefpunkt: Moskau zugeschriebene Sabotage, Spionage und Drohungen. Im Dezember 2026 stürzt nahe der deutschen Botschaft in Kiew eine Drohne ab, Berlin <strong>bestellt</strong> den russischen Botschafter ein. Ein späterer Dialog ist offen, doch Frieden ist nicht in Sicht und Vertrauen auf Jahre zerstört."]),
  ],
  side=[
    ('fig', A + 'merz-visite-surprise-kiev.webp', ("Friedrich Merz serre une main à Kyiv", "Friedrich Merz bei einem Besuch in Kiew"),
       ("Kyiv : la visite surprise de Friedrich Merz, signe du soutien allemand à l'Ukraine.", "Kiew: der Überraschungsbesuch von Friedrich Merz als Zeichen der Unterstützung.")),
    ('fig', A + 'allemagne-ambassade-kiev-drone-russe-incident-2026.webp', ("Une rue de Kyiv après une frappe", "Eine Straße in Kiew nach einem Angriff"),
       ("Kyiv, décembre 2026 : une rue près de l'ambassade d'Allemagne après une frappe.", "Kiew, Dezember 2026: eine Straße nahe der deutschen Botschaft nach einem Angriff.")),
  ],
  ret=("La relation avec la Russie est passée du commerce à la confrontation.",
       "Das Verhältnis zu Russland ist vom Handel zur Konfrontation geworden."),
),
dict(
  t=("La Chine, partenaire et rivale", "China: Partner und Rivale"),
  subs=[
    (("Une formule en trois mots", "Drei Begriffe zugleich"),
     ["La stratégie pour la Chine de 2023 la décrit à la fois comme un <strong>partenaire</strong>, un concurrent et un rival systémique. Berlin veut réduire les dépendances sans rompre, une ligne appelée « derisking ». Les entreprises, très présentes sur ce marché, poussent à la prudence, les responsables de la sécurité à la fermeté.",
      "Die China-Strategie von 2023 nennt das Land zugleich <strong>Partner</strong>, Wettbewerber und systemischen Rivalen. Berlin will Abhängigkeiten verringern, ohne zu brechen: „Derisking“. Die stark in China engagierten Unternehmen mahnen zur Vorsicht, Sicherheitsfachleute zur Härte."]),
    (("Un commerce déséquilibré", "Ein Handel im Ungleichgewicht"),
     ["La Chine est le premier partenaire commercial de l'Allemagne, mais le rapport s'est inversé : de janvier à octobre 2026, le <strong>déficit</strong> commercial dépasse 100 milliards d'euros. Les exportations reculent, les importations montent, et les voitures comme les machines affrontent la concurrence chinoise.",
      "China ist Deutschlands wichtigster Handelspartner, doch das Verhältnis hat sich gedreht: Von Januar bis Oktober 2026 liegt das <strong>Defizit</strong> bei über 100 Milliarden Euro. Die Exporte sinken, die Importe steigen. Autos und Maschinen, lange dort gefragt, stehen nun chinesischen Produkten gegenüber."]),
    (("Dialoguer sans naïveté", "Reden ohne Naivität"),
     ["En février 2026, Friedrich Merz se rend à Pékin et Hangzhou ; la Chine y promet d'acheter jusqu'à 120 Airbus. En octobre, le président Steinmeier y fait une visite d'État. Le chancelier veut coopérer tout en protégeant les intérêts allemands : trop <strong>conciliant</strong> ?",
      "Im Februar 2026 reist Friedrich Merz nach Peking und Hangzhou; China will dabei bis zu 120 Airbus-Flugzeuge bestellen. Im Oktober folgt ein Staatsbesuch des Bundespräsidenten Steinmeier. Der Kanzler will kooperieren und zugleich deutsche Interessen schützen, was manche zu <strong>nachgiebig</strong> finden."]),
  ],
  side=[
    ('lignes', ("Commerce total en 2025, en Md€", "Gesamtumsatz 2025, in Mrd. Euro"),
       [(("Chine", "China"), "251,8", 100, '#a04a14'), (("États-Unis", "USA"), "240,5", 96, '#d69a6c')],
       ("Destatis", "Destatis")),
    ('texte', ("Ce qui inquiète Berlin", "Was Berlin Sorgen macht"),
       [("Les terres rares, dont la Chine domine l'offre.", "Seltene Erden, deren Angebot China beherrscht."),
        ("Les surcapacités industrielles chinoises.", "Chinas industrielle Überkapazitäten."),
        ("La pression sur Taïwan.", "Der Druck auf Taiwan.")],
       ("Trois sujets", "Drei Themen")),
  ],
  ret=("La Chine est un marché indispensable et un concurrent de plus en plus redouté.",
       "China ist ein unverzichtbarer Markt und ein zunehmend gefürchteter Konkurrent."),
),
dict(
  t=("Israël, la « raison d'État »", "Israel als Staatsräson"),
  subs=[
    (("Une responsabilité historique", "Eine historische Verantwortung"),
     ["La <strong>Shoah</strong> fonde un lien unique avec Israël. En 2008, Angela Merkel déclare devant la Knesset que la responsabilité envers la sécurité d'Israël relève de la raison d'État. Cette formule, reprise par ses successeurs, engage à protéger l'existence de l'État juif, sans dire jusqu'où soutenir la politique de son gouvernement.",
      "Die <strong>Shoah</strong> begründet ein einzigartiges Verhältnis zu Israel. 2008 sagt Angela Merkel vor der Knesset, die Verantwortung für Israels Sicherheit sei Teil der Staatsräson. Die Formel, von ihren Nachfolgern übernommen, verpflichtet, die Existenz des jüdischen Staates zu schützen, ohne zu sagen, wie weit die Regierungspolitik mitgetragen wird."]),
    (("La guerre à Gaza", "Der Krieg in Gaza"),
     ["Après le 7 octobre 2023, Berlin soutient fortement Israël. En août 2025, Merz suspend toutefois les exportations d'armes utilisables à <strong>Gaza</strong>, puis lève la restriction en novembre, après le cessez-le-feu. Les licences restent élevées en 2026, alors que des associations et l'opinion critiquent ce soutien et la justice internationale est saisie.",
      "Nach dem 7. Oktober 2023 steht Berlin fest an Israels Seite. Im August 2025 stoppt Merz jedoch Waffenexporte, die in <strong>Gaza</strong> genutzt werden könnten, und hebt den Stopp im November nach der Waffenruhe auf. Die Genehmigungen bleiben 2026 hoch, während Verbände und Teile der Öffentlichkeit protestieren und Den Haag angerufen wird."]),
    (("Un débat qui monte", "Eine wachsende Debatte"),
     ["La formule de la raison d'État est de plus en plus discutée, y compris dans la coalition : jusqu'où la mémoire oblige-t-elle, et que vaut le <strong>droit international</strong> ? Pour beaucoup, la critique d'un gouvernement n'est pas la haine des Juifs ; d'autres craignent un affaiblissement d'un engagement vital. La position allemande pèse dans les votes à l'ONU.",
      "Die Staatsräson wird immer stärker diskutiert, auch in der Koalition: Wie weit verpflichtet die Erinnerung, und was gilt das <strong>Völkerrecht</strong>? Für viele ist Kritik an einer Regierung kein Judenhass, andere sehen ein lebenswichtiges Versprechen in Gefahr. Berlins Haltung wirkt sich auch auf Abstimmungen in der UNO aus."]),
  ],
  side=[
    ('fig', IM + 'memoire-mahnmal.webp', ("Les stèles du mémorial de l'Holocauste à Berlin", "Die Stelen des Holocaust-Mahnmals in Berlin"),
       ("Berlin : le mémorial aux Juifs assassinés d'Europe, rappel permanent de la responsabilité allemande.", "Berlin: das Denkmal für die ermordeten Juden Europas, ständige Mahnung an die Verantwortung.")),
    ('texte', ("Les armes en 2026", "Waffen 2026"),
       [("903 millions d'euros de licences de janvier à septembre.", "903 Millionen Euro Genehmigungen von Januar bis September."),
        ("Les projets navals, dont un sous-marin, pèsent le plus.", "Marineprojekte, darunter ein U-Boot, wiegen am schwersten."),
        ("Depuis 2024, le Nicaragua accuse Berlin à La Haye.", "Seit 2024 klagt Nicaragua in Den Haag gegen Berlin.")],
       ("Chiffres officiels, Cour de La Haye", "Amtliche Zahlen, Den Haag")),
  ],
  ret=("La mémoire engage envers Israël, mais elle n'éteint pas le débat sur Gaza.",
       "Die Erinnerung verpflichtet gegenüber Israel, beendet aber nicht die Debatte um Gaza."),
),
dict(
  t=("À la recherche de nouveaux alliés", "Die Suche nach neuen Partnern"),
  subs=[
    (("L'échec à l'ONU", "Die Niederlage in der UNO"),
     ["Le 3 juin 2026, l'Allemagne n'obtient pas de siège au <strong>Conseil de sécurité</strong> pour 2027 et 2028, une première pour elle. Les observateurs avancent son soutien à Israël, une campagne tardive et l'influence russe. L'épisode montre que la puissance économique ne garantit pas l'adhésion des pays du Sud.",
      "Am 3. Juni 2026 verfehlt Deutschland erstmals einen Sitz im <strong>Sicherheitsrat</strong> für 2027 und 2028. Beobachter nennen die Israel-Politik, eine späte Kampagne und russischen Einfluss. Der Vorgang zeigt: Wirtschaftsmacht sichert noch nicht die Stimmen des globalen Südens."]),
    (("Diversifier vers l'Asie", "Nach Asien diversifizieren"),
     ["Fin octobre 2026, Merz se rend à Singapour, au Japon et en Corée du Sud. Il signe des accords sur la sécurité économique et les matières premières et propose un grand accord entre l'Union et les pays du <strong>partenariat transpacifique</strong>. L'objectif est clair : moins dépendre de la Chine et des caprices américains.",
      "Ende Oktober 2026 reist Merz nach Singapur, Japan und Südkorea. Er unterzeichnet Abkommen zu Wirtschaftssicherheit und Rohstoffen und schlägt ein großes Abkommen der EU mit den <strong>transpazifischen Partnern</strong> vor. Das Ziel ist klar: weniger Abhängigkeit von China und von amerikanischen Launen."]),
    (("Une ambition qui reste à prouver", "Ein Anspruch auf dem Prüfstand"),
     ["Surnommé parfois « <strong>chancelier des affaires étrangères</strong> », Merz mène lui-même l'essentiel de la diplomatie, au côté du ministre Johann Wadephul. L'Allemagne affiche une ambition plus forte, mais ses moyens et son unité intérieure limitent sa portée. Une copie peut opposer la nouvelle ambition à la tradition de retenue.",
      "Mitunter „<strong>Außenkanzler</strong>“ genannt, führt Merz weite Teile der Diplomatie selbst, mit Außenminister Johann Wadephul. Deutschland will mehr Führung zeigen, doch Mittel und innere Einigkeit begrenzen die Reichweite. Im Aufsatz lässt sich der neue Anspruch der alten Zurückhaltung gegenüberstellen."]),
  ],
  side=[
    ('fig', A + 'allemagne-conseil-securite-onu.webp', ("Johann Wadephul assis derrière le nom de l'Allemagne", "Johann Wadephul hinter dem Schild Germany"),
       ("New York, 2026 : le ministre Johann Wadephul dans la salle de l'Assemblée générale de l'ONU.", "New York 2026: Außenminister Johann Wadephul in der UN-Generalversammlung.")),
    ('lignes', ("Vote du 3 juin 2026", "Abstimmung am 3. Juni 2026"),
       [(("Portugal", "Portugal"), "134", 100, '#6b8a5a'), (("Autriche", "Österreich"), "131", 98, '#8ba87a'), (("Allemagne", "Deutschland"), "104", 78, '#a04a14')],
       ("Deux sièges à pourvoir, 127 voix requises", "Zwei Sitze, 127 Stimmen nötig")),
  ],
  ret=("Puissance économique ne veut pas dire influence : il faut convaincre.",
       "Wirtschaftsmacht ist nicht Einfluss: Man muss überzeugen."),
),
]

MOTS = [('die Außenpolitik', 'la politique étrangère'), ('die Westbindung', "l'ancrage à l'Ouest"),
        ('die Zivilmacht', 'la puissance civile'), ('die Staatsräson', "la raison d'État"),
        ('der Handelspartner', 'le partenaire commercial'), ('die Abhängigkeit', 'la dépendance'),
        ('der Rivale', 'le rival'), ('der Sicherheitsrat', 'le Conseil de sécurité'),
        ('die Zurückhaltung', 'la retenue'), ('der Einfluss', "l'influence")]

ARTICLE = dict(href='../../../../actualites/de/articles/allemagne-merz-asie-singapour-tokyo-seoul-2026.html',
  img=A + 'allemagne-merz-asie-singapour-tokyo-seoul-2026.webp',
  alt=("Image de l'article sur la tournée en Asie", "Bild zum Artikel über die Asienreise"),
  meta=("Allemagne · Octobre 2026", "Deutschland · Oktober 2026"),
  titre=("En Asie, Merz cherche des partenaires hors de Chine", "Merz sucht in Asien Partner jenseits Chinas"),
  resume=("À Singapour, Tokyo et Séoul : <strong>commerce</strong>, sécurité et matières premières.",
          "In Singapur, Tokio und Seoul: <strong>Handel</strong>, Sicherheit und Rohstoffe."))

SOURCES = [
  (("Février 2026", "Februar 2026"), 'Bundesregierung', '#e3eefb', '#1d4fa0',
   ("La déclaration de Merz et Xi à Pékin (en allemand).", "Das Pressestatement von Merz und Xi in Peking."),
   'https://www.bundesregierung.de/breg-de/aktuelles/pressestatement-merz-xi-2408640', ("Gouvernement allemand : ouvrir la source", "Bundesregierung: Quelle öffnen")),
  (("2026", "2026"), 'Destatis', '#fbe9ea', '#a3232a',
   ("La Chine redevient le premier partenaire commercial en 2025 (en allemand).", "China 2025 wieder wichtigster Handelspartner."),
   'https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/02/PD26_056_51.html', ("Destatis : ouvrir la source", "Destatis: Quelle öffnen")),
  (("2026", "2026"), 'Anadolu', '#dff1ee', '#0b6158',
   ("Les exportations d'armes allemandes vers Israël en 2026 (en anglais).", "Deutsche Rüstungsexporte nach Israel 2026 (auf Englisch)."),
   'https://m.aa.com.tr/en/europe/german-arms-exports-to-israel-set-to-top-1b-despite-growing-criticism/4148215', ("Anadolu : ouvrir la source", "Anadolu: Quelle öffnen")),
]
