"""Cours complet « La neutralité et l'Union européenne » (fiche 04 de l'Autriche), contenu bilingue (fr, de).

Construit par `python3 outils/civi-express/cours/bati.py neutralite_at`. Recherches du 25 décembre 2026 : Gallup Austria (Sky Shield et
neutralité, 2024 et 2026), budget de la défense 2027 (parlement.gv.at), réforme du service militaire du 9 décembre, fin du contrat
OMV-Gazprom (décembre 2024). L'histoire (traité d'État, adhésion) : connaissances générales.
"""
IM = 'images/'
A = '../../../../actualites/de/images/'

META = dict(fichier='la-neutralite-et-l-union-europeenne', langue='allemand', dossier='autriche', fil=('Autriche', 'Neutralité'),
  titre=("Neutralité et Union européenne · Civilisation germanophone", "Neutralität und EU · Landeskunde"),
  og="La neutralité et l'Union européenne", photo=IM + 'at-hofburg.webp', pays='Autriche', accent='#1d6b5f', gauche=3,
  desc=("Cours complet sur la neutralité autrichienne et l'Union européenne : traité d'État de 1955, adhésion de 1995, Ukraine, "
        "gaz russe et défense, avec 10 mots pour ta copie."))

HERO = dict(h1size=50,
  kick=('Civilisation germanophone · Autriche · Fiche 04', 'Landeskunde · Österreich · Blatt 04'),
  h1=("La neutralité<br>et l'Europe", 'Neutralität<br>und Europa'),
  chapo=("Depuis 1955, l'Autriche est <strong>neutre</strong> et n'appartient à aucune alliance militaire. Membre de l'Union européenne depuis 1995, elle doit concilier cette tradition avec une politique de sécurité commune. La guerre en Ukraine a relancé le débat sur ce que la neutralité <strong>protège</strong> vraiment.",
         "Seit 1955 ist Österreich <strong>neutral</strong> und gehört keinem Militärbündnis an. Seit 1995 EU-Mitglied, muss es diese Tradition mit einer gemeinsamen Sicherheitspolitik verbinden. Der Ukrainekrieg hat die Debatte neu entfacht, was die Neutralität wirklich <strong>schützt</strong>."),
  quote=("« … l'Autriche déclare de son plein gré sa neutralité <span style=\"white-space: nowrap\">perpétuelle. »</span>",
         "„… erklärt Österreich aus freien Stücken seine immerwährende <span style=\"white-space: nowrap\">Neutralität.“</span>"),
  qsrc=("Loi constitutionnelle du 26 octobre 1955", "Neutralitätsgesetz, 26. Oktober 1955"),
  img=IM + 'at-hofburg.webp',
  alt=("Une aile du palais de la Hofburg à Vienne", "Ein Trakt der Wiener Hofburg"),
  cap=("La Hofburg, à Vienne : l'OSCE y tient ses réunions, un rôle lié à la neutralité.", "Die Wiener Hofburg: Hier tagt die OSZE, eine Rolle, die zur Neutralität passt."),
  ess=(("L'essentiel en 3 idées", 'Das Wichtigste in 3 Punkten'), [
    (("Le prix de l'indépendance", "Preis der Unabhängigkeit"), ("Neutre depuis 1955, en échange du départ des occupants.", "Neutral seit 1955 gegen den Abzug der Besatzer.")),
    (("Dans l'Union, hors de l'OTAN", "In der EU, nicht in der NATO"), ("Membre depuis 1995, solidaire mais non alliée.", "Seit 1995 Mitglied, solidarisch, nicht verbündet.")),
    (("Un débat rouvert", "Debatte neu entfacht"), ("Ukraine, gaz russe et défense relancent la question.", "Ukraine, Gas und Verteidigung werfen Fragen auf.")),
  ]),
)

CHAPS = [
dict(
  t=("1955, la neutralité", "1955, die Neutralität"),
  subs=[
    (("Dix ans d'occupation", "Zehn Jahre Besatzung"),
     ["De 1945 à 1955, l'Autriche est divisée en quatre <strong>zones</strong>, américaine, britannique, française et soviétique, et Vienne elle-même est partagée. Un seul gouvernement existe pourtant pour tout le pays, ce qui évite la partition que connaît l'Allemagne. Les Soviétiques tardent longtemps à signer, tant que l'avenir militaire du pays et son rapport aux deux blocs ne sont pas réglés.",
      "Von 1945 bis 1955 ist Österreich in vier <strong>Zonen</strong> geteilt, eine amerikanische, britische, französische und sowjetische, und auch Wien wird unter den vier Mächten aufgeteilt. Dennoch gibt es eine Regierung für das ganze Land, was eine Teilung wie in Deutschland verhindert. Die Sowjetunion zögert lange, solange die militärische Zukunft des Landes und sein Verhältnis zu den Blöcken offen sind."]),
    (("Le traité d'État de 1955", "Der Staatsvertrag 1955"),
     ["Après la mort de Staline, les négociations avancent. À Moscou, en avril 1955, Vienne promet de ne rejoindre aucune alliance. Le <strong>traité d'État</strong> est signé le 15 mai au palais du Belvédère : les troupes étrangères partent, et le pays retrouve sa souveraineté, avec l'interdiction d'une nouvelle union avec l'Allemagne.",
      "Nach Stalins Tod kommen die Gespräche voran. In Moskau verspricht Wien im April 1955, keinem Bündnis beizutreten. Am 15. Mai wird im Belvedere der <strong>Staatsvertrag</strong> unterzeichnet: Die Truppen ziehen ab, das Land ist souverän, ein neuer Anschluss bleibt verboten."]),
    (("Le 26 octobre, fête nationale", "Der 26. Oktober, Nationalfeiertag"),
     ["Le 26 octobre 1955, une loi constitutionnelle proclame la <strong>neutralité perpétuelle</strong> : pas d'alliance militaire, pas de base étrangère. Ce jour devient la fête nationale. La neutralité, d'abord une condition imposée par les Soviétiques, devient peu à peu une part de l'identité du pays, à laquelle la population reste très attachée.",
      "Am 26. Oktober 1955 verankert ein Verfassungsgesetz die <strong>immerwährende Neutralität</strong>: kein Bündnis, keine fremden Stützpunkte. Der Tag wird Nationalfeiertag. Anfangs Bedingung der Sowjets, wird die Neutralität zum Teil der Identität, an dem die Bevölkerung stark hängt."]),
  ],
  side=[
    ('fig', IM + 'at-parlement.webp',
       ('Le Parlement autrichien vu de face', 'Das österreichische Parlament von vorn'),
       ('Le Parlement à Vienne : la neutralité est inscrite dans une loi de rang constitutionnel.', 'Das Parlament in Wien: Die Neutralität steht in einem Verfassungsgesetz.')),
    ('texte', ('Les quatre zones', 'Die vier Zonen'),
       [('Soviétiques : la Basse-Autriche et le Burgenland.', 'Sowjets: Niederösterreich und Burgenland.'),
        ('Américains : Salzbourg et la Haute-Autriche au sud.', 'USA: Salzburg und Oberösterreich südlich der Donau.'),
        ('Britanniques : la Styrie et la Carinthie.', 'Briten: Steiermark und Kärnten.'),
        ('Français : le Tyrol et le Vorarlberg.', 'Franzosen: Tirol und Vorarlberg.')],
       ('1945-1955', '1945–1955')),
  ],
  ret=("La neutralité est le prix de l'indépendance retrouvée.",
       "Die Neutralität ist der Preis der wiedergewonnenen Unabhängigkeit."),
),
dict(
  t=("Une neutralité active", "Eine aktive Neutralität"),
  subs=[
    (("L'ONU dès 1955", "UNO-Beitritt 1955"),
     ["Contrairement à la Suisse, qui n'a rejoint l'ONU qu'en 2002, l'Autriche adhère dès décembre 1955. Elle envoie des <strong>casques bleus</strong> à partir de 1960, au Congo puis à Chypre, au Liban ou sur le Golan. La neutralité ne signifie donc pas l'isolement : elle permet au pays de se rendre utile sans prendre parti entre les blocs.",
      "Anders als die Schweiz, die erst 2002 der UNO beitritt, ist Österreich schon im Dezember 1955 Mitglied. Ab 1960 stellt es <strong>Blauhelme</strong>, im Kongo, später auf Zypern, im Libanon oder am Golan. Neutralität bedeutet keine Isolation: Sie erlaubt Hilfe ohne Parteinahme zwischen den Blöcken."]),
    (("Vienne, carrefour diplomatique", "Wien als Drehscheibe"),
     ["Vienne accueille l'Agence internationale de l'énergie atomique, puis une « cité de l'ONU », l'OPEP et l'organisation de sécurité OSCE. Des sommets entre Américains et Soviétiques s'y tiennent, et plus tard les négociations sur le nucléaire iranien. Ce rôle d'<strong>hôte neutre</strong> donne à un petit pays un poids diplomatique supérieur à sa taille.",
      "Wien ist Sitz der Atomenergieorganisation, der „UNO-City“, der OPEC und der OSZE. Dort treffen sich Spitzen der Supermächte, später verhandelt man über das iranische Atomprogramm. Diese Rolle als <strong>neutraler Gastgeber</strong> gibt dem kleinen Land viel diplomatisches Gewicht."]),
    (("Les années Kreisky", "Die Ära Kreisky"),
     ["Chancelier de 1970 à 1983, le social-démocrate <strong>Bruno Kreisky</strong> fait de la neutralité une politique ambitieuse : il parle aux pays du Sud, soutient le dialogue au Proche-Orient et reçoit Yasser Arafat quand d'autres l'ignorent. Cette diplomatie attire des critiques, mais elle reste le symbole d'une Autriche qui cherche à jouer les intermédiaires.",
      "Kanzler von 1970 bis 1983, macht der Sozialdemokrat <strong>Bruno Kreisky</strong> aus der Neutralität eine ehrgeizige Politik: Er spricht mit dem globalen Süden, fördert den Nahost-Dialog und empfängt Jassir Arafat. Trotz Kritik bleibt er Symbol eines Österreich als Vermittler."]),
  ],
  side=[
    ('fig', '../../../../premiere_annee/hgg/chapitre-12/images/onu-assemblee.webp',
       ("La salle de l'Assemblée générale des Nations unies", 'Der Saal der UNO-Generalversammlung'),
       ("L'Assemblée générale de l'ONU : l'Autriche y siège depuis 1955.", 'Die UNO-Generalversammlung: Österreich ist seit 1955 Mitglied.')),
    ('texte', ('Rendez-vous à Vienne', 'Treffen in Wien'),
       [('1961 : sommet Kennedy et Khrouchtchev.', '1961: Gipfel Kennedy–Chruschtschow.'),
        ('1979 : signature des accords SALT II.', '1979: Unterzeichnung von SALT II.'),
        ('2015 : accord sur le nucléaire iranien.', '2015: Atomabkommen mit dem Iran.')],
       ('Diplomatie', 'Diplomatie')),
  ],
  ret=("La neutralité ouvre à l'Autriche un rôle d'intermédiaire.",
       "Die Neutralität eröffnet Österreich eine Vermittlerrolle."),
),
dict(
  t=("L'entrée dans l'Union", "Der Weg in die EU"),
  subs=[
    (("Une candidature prudente", "Ein vorsichtiger Antrag"),
     ["Pendant la guerre froide, rejoindre la Communauté européenne paraît incompatible avec la neutralité, que Moscou surveille. La fin du bloc soviétique change tout : l'Autriche dépose sa <strong>candidature</strong> en 1989, en précisant qu'elle restera neutre. Son économie, très liée à l'Allemagne et à l'Italie, a tout intérêt à entrer dans le marché unique.",
      "Im Kalten Krieg scheint ein Beitritt mit der Neutralität, die Moskau beobachtet, unvereinbar. Das Ende des Ostblocks ändert alles: 1989 stellt Österreich den <strong>Beitrittsantrag</strong>, mit Neutralitätsvorbehalt. Die eng mit Deutschland und Italien verflochtene Wirtschaft will in den Binnenmarkt."]),
    (("Un oui massif en 1994", "Ein klares Ja 1994"),
     ["Le 12 juin 1994, les électeurs approuvent l'adhésion à environ <strong>66 %</strong>, et l'Autriche entre dans l'Union le 1er janvier 1995 avec la Suède et la Finlande, neutres elles aussi. Elle adopte l'euro en 1999 et intègre l'espace Schengen. L'adhésion est la plus grande transformation politique et économique du pays depuis 1955.",
      "Am 12. Juni 1994 stimmen rund <strong>66 Prozent</strong> für den Beitritt, am 1. Jänner 1995 tritt Österreich zusammen mit den neutralen Schweden und Finnland bei. 1999 folgt der Euro, dann Schengen. Es ist der größte politische und wirtschaftliche Wandel seit 1955."]),
    (("Des relations parfois tendues", "Mitunter gespannt"),
     ["Vienne n'est pas un membre docile : elle subit les sanctions de 2000, s'oppose à l'accord avec le Mercosur et bloque de 2022 à 2024 l'entrée de la Roumanie et de la Bulgarie dans Schengen, au nom de la migration. Ce <strong>veto</strong> montre qu'un petit État peut peser quand il dispose d'une voix décisive dans les règles à l'unanimité.",
      "Wien ist kein braves Mitglied: Es erlebt die Sanktionen von 2000, lehnt das Mercosur-Abkommen ab und blockiert 2022 bis 2024 den Schengen-Beitritt Rumäniens und Bulgariens wegen der Migration. Dieses <strong>Veto</strong> zeigt: Auch ein kleiner Staat wiegt schwer, wenn Einstimmigkeit gilt."]),
  ],
  side=[
    ('texte', ("L'Autriche à Bruxelles", 'Österreich in der EU'),
       [("Vienne accueille l'Agence des droits fondamentaux.", 'Wien ist Sitz der EU-Grundrechteagentur.'),
        ("Franz Fischler, commissaire à l'agriculture de 1995 à 2004.", 'Franz Fischler, Agrarkommissar 1995 bis 2004.'),
        ('Présidences du Conseil : 1998, 2006 et 2018.', 'Ratsvorsitz: 1998, 2006 und 2018.')],
       ('Présence', 'Präsenz')),
    ('fig', A + 'allemagne-sommet-ue-budget-merz-costa-2026.webp', ("Des dirigeants européens à un sommet à Bruxelles", "Europäische Spitzen bei einem Gipfel in Brüssel"),
       ("À Bruxelles, les décisions se prennent souvent à l'unanimité : chaque État, petit ou grand, peut bloquer.", "In Brüssel wird oft einstimmig entschieden: Jeder Staat, groß oder klein, kann blockieren.")),
  ],
  ret=("Dans l'Union depuis 1995, l'Autriche sait aussi dire non.",
       "Seit 1995 in der EU, kann Österreich auch Nein sagen."),
),
dict(
  t=("Neutre mais solidaire", "Neutral und solidarisch"),
  subs=[
    (("La clause irlandaise", "Die irische Klausel"),
     ["Le traité de l'Union prévoit une aide mutuelle en cas d'agression, avec une réserve pour les pays <strong>neutres</strong>. La Constitution autrichienne a été adaptée pour la politique étrangère et de défense commune. L'Autriche soutient ainsi les décisions de l'Union sans entrer en guerre.",
      "Die EU-Verträge sehen Beistand bei Angriffen vor, mit Vorbehalt für <strong>Neutrale</strong>. Österreichs Verfassung wurde angepasst, um an der Außen- und Sicherheitspolitik teilzunehmen. So kann es EU-Beschlüsse mittragen, ohne sich militärisch in einen Krieg verwickeln zu lassen."]),
    (("Un partenaire de l'OTAN", "Partner der NATO"),
     ["Sans en être membre, l'Autriche participe depuis 1995 au Partenariat pour la paix de l'<strong>OTAN</strong>, notamment dans les Balkans. En 2023, elle a annoncé vouloir rejoindre le bouclier aérien Sky Shield. Ses adversaires le jugent contraire à la neutralité, le gouvernement soutient que non.",
      "Ohne Mitglied zu sein, nimmt Österreich seit 1995 an der Partnerschaft für den Frieden der <strong>NATO</strong> und an Missionen etwa auf dem Balkan teil. 2023 bekundete es, sich der Luftschirm-Initiative Sky Shield anzuschließen. Kritiker halten das für neutralitätswidrig, die Regierung nicht."]),
    (("Une opinion attachée à la neutralité", "Die Liebe zur Neutralität"),
     ["Les sondages restent nets : en 2024, les trois quarts des Autrichiens voulaient conserver la neutralité, et seuls environ un sur sept souhaitaient rejoindre l'OTAN. Aucun grand parti ne défend une <strong>adhésion</strong>. Le débat porte plutôt sur le contenu de la neutralité : simple abstention, ou engagement armé pour se défendre soi-même.",
      "Die Umfragen sind deutlich: 2024 wollen drei Viertel die Neutralität behalten, nur rund jeder Siebte einen NATO-<strong>Beitritt</strong>. Keine große Partei fordert ihn. Gestritten wird eher über den Inhalt: bloßes Fernbleiben oder auch bewaffnete Selbstverteidigung."]),
  ],
  side=[
    ('fig', '../../../../premiere_annee/hgg/chapitre-12/images/parlement-europeen.webp',
       ("L'hémicycle du Parlement européen à Strasbourg", 'Das Plenum des Europäischen Parlaments in Straßburg'),
       ("Le Parlement européen à Strasbourg : l'Autriche y envoie des élus depuis 1995.", 'Das Europaparlament in Straßburg: Seit 1995 ist Österreich dort vertreten.')),
    ('lignes', ('Le bouclier aérien', 'Der Luftschirm'),
       [(('Participer à Sky Shield', 'Bei Sky Shield mitmachen'), ('57 %', '57 %'), 73, '#1d6b5f'),
        (('Compatible avec la neutralité', 'Mit der Neutralität vereinbar'), ('56 %', '56 %'), 72, '#2f5f8f'),
        (('Pays pas assez protégé', 'Land zu wenig geschützt'), ('78 %', '78 %'), 100, '#b3282d')],
       ('Gallup Austria, 2026', 'Gallup Austria, 2026')),
  ],
  ret=("Solidaire de l'Union et partenaire de l'OTAN, sans alliance militaire.",
       "Solidarisch in der EU, Partner der NATO, aber ohne Bündnis."),
),
dict(
  t=("La guerre en Ukraine", "Der Krieg in der Ukraine"),
  subs=[
    (("Militairement neutre, pas moralement", "Militärisch neutral, nicht gleichgültig"),
     ["Après février 2022, Vienne condamne l'invasion russe et soutient les sanctions, mais refuse d'envoyer des <strong>armes</strong> à Kyiv, préférant l'aide humanitaire et financière. Le chancelier d'alors résume la position : militairement neutre, mais pas indifférent aux valeurs. Cette ligne satisfait peu les alliés et expose le pays aux critiques.",
      "Nach dem Februar 2022 verurteilt Wien den russischen Angriff und trägt die Sanktionen mit, liefert aber keine <strong>Waffen</strong>, sondern humanitäre und finanzielle Hilfe. Die Linie lautet: militärisch neutral, aber nicht gleichgültig. Sie bringt wenig Beifall und viel Kritik."]),
    (("La fin du gaz russe", "Das Ende des Russengases"),
     ["L'Autriche dépendait très fortement du gaz russe, par un contrat qui devait courir jusqu'en 2040. En novembre 2024, les livraisons s'arrêtent, et en décembre l'entreprise <strong>OMV</strong> met fin au contrat avec Gazprom. Il faut alors diversifier les sources, ce qui renchérit l'énergie et nourrit le mécontentement dont le FPÖ profite.",
      "Österreich hing stark am russischen Gas, mit einem Vertrag bis 2040. Im November 2024 stoppen die Lieferungen, im Dezember kündigt die <strong>OMV</strong> den Gazprom-Vertrag. Neue Quellen kosten mehr, was die Unzufriedenheit nährt, die der FPÖ nützt."]),
    (("La neutralité comme argument", "Die Neutralität als Argument"),
     ["Le FPÖ se dit le gardien de la <strong>neutralité</strong> : il critique les sanctions, l'aide à l'Ukraine et Sky Shield, et réclame un rapprochement avec Moscou. Les autres partis répondent que la neutralité n'empêche pas de condamner une agression. La question devient donc aussi un marqueur entre les camps politiques.",
      "Die FPÖ gibt sich als Hüterin der <strong>Neutralität</strong>: Sie attackiert Sanktionen, Ukraine-Hilfe und Sky Shield und wirbt für Nähe zu Moskau. Die anderen Parteien entgegnen, Neutralität verbiete nicht, einen Angriff zu verurteilen. So wird die Frage zum Lagerzeichen."]),
  ],
  side=[
    ('texte', ("L'Ukraine et la politique", 'Ukraine und Innenpolitik'),
       [('Mars 2023 : Zelensky parle au Parlement, le FPÖ quitte la salle.', 'März 2023: Selenskyj spricht im Parlament, die FPÖ geht.'),
        ('En 2016, le FPÖ avait signé un accord avec le parti de Poutine.', '2016 hatte die FPÖ ein Abkommen mit Putins Partei geschlossen.')],
       ('Trois faits', 'Drei Fakten')),
    ('fig', A + 'allemagne-ambassade-kiev-drone-russe-incident-2026.webp', ("Une rue de Kyiv après une attaque russe", "Eine Straße in Kiew nach einem russischen Angriff"),
       ("Kyiv en 2026 : la guerre aux portes de l'Europe, qui interroge la sécurité d'un pays neutre.", "Kiew 2026: Der Krieg vor Europas Tür stellt die Sicherheit Neutraler in Frage.")),
  ],
  ret=("Ukraine et gaz russe ont rendu la neutralité politiquement disputée.",
       "Ukraine und Russengas machen die Neutralität zum politischen Streit."),
),
dict(
  t=("Se défendre, désormais", "Verteidigung neu denken"),
  subs=[
    (("Un budget militaire en hausse", "Mehr Geld fürs Heer"),
     ["Longtemps sous-financé, le <strong>Bundesheer</strong> voit son budget augmenter : environ 5,15 milliards d'euros sont prévus pour 2027, en hausse de 8 % sur un an, le plus élevé de la seconde République selon le gouvernement. Le FPÖ le juge insuffisant pour atteindre les objectifs fixés pour 2032 et demande davantage encore.",
      "Das über viele Jahre stark unterfinanzierte <strong>Bundesheer</strong> erhält nun deutlich mehr Geld: Für 2027 sind rund 5,15 Milliarden Euro vorgesehen, 8 Prozent mehr und laut Regierung Rekord der Zweiten Republik. Der FPÖ ist das zu wenig für das Aufbauziel 2032, sie verlangt noch mehr."]),
    (("Le service militaire réformé", "Der Wehrdienst reformiert"),
     ["En décembre 2026, le Nationalrat réforme le <strong>service militaire</strong> : six mois de base, puis une période obligatoire comme soldat sous contrat, et le retour d'exercices de réserve. La mesure est votée aussi avec les voix du FPÖ, signe que la défense du territoire reste l'un des rares sujets qui dépassent les clivages.",
      "Im Dezember 2026 reformiert der Nationalrat den <strong>Wehrdienst</strong>: sechs Monate Grunddienst, dann verpflichtende Zeit als Zeitsoldat und wieder Milizübungen. Auch die FPÖ stimmt zu: Die Landesverteidigung ist eines der wenigen Themen über Lagergrenzen hinweg."]),
    (("Quelle neutralité demain ?", "Welche Neutralität morgen?"),
     ["La Finlande et la Suède, neutres ou non alignées, ont rejoint l'OTAN en 2023 et 2024. L'Autriche, entourée d'alliés, n'a pas suivi : sa sécurité dépend indirectement d'eux. En copie, on peut y voir une neutralité <strong>confortable</strong> ou, au contraire, utile pour le dialogue. La comparaison avec la Suisse éclaire les deux lectures.",
      "Finnland und Schweden sind 2023 und 2024 der NATO beigetreten. Österreich, von Bündnispartnern umgeben, folgt nicht: Seine Sicherheit hängt indirekt an ihnen. Im Aufsatz kann man von <strong>bequemer</strong> oder dialogfördernder Neutralität sprechen; der Vergleich mit der Schweiz hilft."]),
  ],
  side=[
    ('texte', ("Les neutres d'Europe", 'Europas Neutrale'),
       [("Irlande : dans l'Union, hors de l'OTAN.", 'Irland: in der EU, nicht in der NATO.'),
        ('Malte et Chypre : la même situation.', 'Malta und Zypern: ebenso.'),
        ("Suisse : ni l'Union ni l'OTAN.", 'Schweiz: weder EU noch NATO.')],
       ('Comparer', 'Vergleich')),
    ('fig', A + 'suisse-initiative-neutralite.webp', ("Image d'un article sur la neutralité suisse", "Bild zu einem Artikel über die Schweizer Neutralität"),
       ("La Suisse vote aussi sur sa neutralité : un débat voisin, et une autre tradition.", "Auch die Schweiz streitet über ihre Neutralität: eine Nachbardebatte, eine andere Tradition.")),
  ],
  ret=("La neutralité reste populaire, mais doit désormais s'armer et se justifier.",
       "Die Neutralität bleibt beliebt, muss sich aber rüsten und erklären."),
),
]

MOTS = [('die Neutralität', 'la neutralité'), ('der Staatsvertrag', "le traité d'État"),
        ('die Besatzung', "l'occupation"), ('die Souveränität', 'la souveraineté'),
        ('das Bündnis', "l'alliance"), ('der Beitritt', "l'adhésion"),
        ('die Volksabstimmung', 'le référendum'), ('die Einstimmigkeit', "l'unanimité"),
        ('die Verteidigung', 'la défense'), ('der Wehrdienst', 'le service militaire')]

ARTICLE = dict(href='../../../../actualites/de/articles/suisse-initiative-neutralite.html',
  img=A + 'suisse-initiative-neutralite.webp',
  alt=("Image de l'article sur la neutralité suisse", "Bild zum Artikel über die Schweizer Neutralität"),
  meta=("Suisse · 2026", "Schweiz · 2026"),
  titre=("La Suisse et sa neutralité", "Die Schweiz und ihre Neutralität"),
  resume=("Chez le voisin, une votation relance la question de la <strong>neutralité</strong> : un point de comparaison.",
          "Beim Nachbarn stellt eine Abstimmung die <strong>Neutralität</strong> zur Debatte: ein Vergleich."))

SOURCES = [
  (("2026", "2026"), 'Gallup Austria', '#fbe9ea', '#a3232a',
   ("Un sondage sur le bouclier aérien Sky Shield (en allemand).", "Umfrage zur Initiative Sky Shield."),
   'https://www.gallup.at/de/newsroom/umfragen/2026/mehrheit-unterstuetzt-sky-shield/', ("Gallup : ouvrir la source", "Gallup: Quelle öffnen")),
  (("10 juillet 2026", "10. Juli 2026"), 'Parlament', '#e3eefb', '#1d4fa0',
   ("Le débat sur le budget militaire (en allemand).", "Die Debatte zum Verteidigungsbudget."),
   'https://www.parlament.gv.at/aktuelles/pk/jahr_2026/pk0725', ("Parlement autrichien : ouvrir la source", "Parlament: Quelle öffnen")),
  (("11 décembre 2024", "11. Dezember 2024"), 'OMV', '#dff1ee', '#0b6158',
   ("La fin du contrat de gaz avec Gazprom (en anglais).", "Das Ende des Gazprom-Vertrags (auf Englisch)."),
   'https://www.omv.com/en/media/press-releases/2024/241211-omv-announces-termination-of-austrian-supply-contract-with-gazprom-export-with-immediate-effect', ("OMV : ouvrir la source", "OMV: Quelle öffnen")),
]
