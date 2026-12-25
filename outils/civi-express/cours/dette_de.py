"""Cours complet « La dette et le frein à l'endettement » (fiche 20 de l'Allemagne), contenu bilingue (fr, de).

Construit par `python3 outils/civi-express/cours/bati.py dette_de`. Base : anciens chapitres civi-de-7 (historique git), articles du
site (budget 2027) et recherches de décembre 2026 (Bundesbank : dette 2025 ; vote du budget 2027 le 27 novembre ; commission sur la
réforme du frein à l'endettement).
"""
IM = 'images/'
A = '../../../../actualites/de/images/'

META = dict(fichier='la-dette-et-le-frein-a-l-endettement', langue='allemand', dossier='allemagne', fil=('Allemagne', "La dette"),
  titre=("Dette et frein à l'endettement · Civilisation germanophone", "Schulden und Schuldenbremse · Landeskunde"),
  og="La dette et le frein à l'endettement", photo=A + 'allemagne-bundestag-generaldebatte-haushalt-2027-2026.webp', pays='Allemagne', accent='#12355b', gauche=3,
  desc=("Cours complet sur la dette allemande : culture de la stabilité, frein à l'endettement de 2009, zéro noir, crise de 2023, réforme "
        "de 2025 et budget 2027, avec 10 mots pour ta copie."))

HERO = dict(h1size=46,
  kick=('Civilisation germanophone · Allemagne · Fiche 20', 'Landeskunde · Deutschland · Blatt 20'),
  h1=("La dette et le frein<br>à l'endettement", 'Schulden und<br>Schuldenbremse'),
  chapo=("L'Allemagne s'est donné une règle stricte contre la dette, le <strong>frein à l'endettement</strong>, inscrit dans sa Constitution. Longtemps fierté nationale, il a été contesté par le sous-investissement et les crises. En 2025, le pays a opéré un <strong>tournant</strong> spectaculaire : emprunter pour la défense et les infrastructures.",
         "Deutschland hat sich mit der <strong>Schuldenbremse</strong> eine strenge Regel ins Grundgesetz geschrieben. Lange Nationalstolz, geriet sie durch Investitionsstau und Krisen in die Kritik. 2025 vollzog das Land eine spektakuläre <strong>Wende</strong>: Kredite für Verteidigung und Infrastruktur."),
  quote=("« Les budgets doivent en principe être équilibrés sans <span style=\"white-space: nowrap\">recourir à l'emprunt. »</span>",
         "„Die Haushalte sind grundsätzlich ohne Einnahmen aus Krediten <span style=\"white-space: nowrap\">auszugleichen.“</span>"),
  qsrc=("Loi fondamentale, article 109, réforme de 2009", "Grundgesetz, Artikel 109, Reform von 2009"),
  img=A + 'allemagne-bundestag-generaldebatte-haushalt-2027-2026.webp',
  alt=("Friedrich Merz parle à la tribune du Bundestag", "Friedrich Merz spricht am Rednerpult des Bundestages"),
  cap=("Novembre 2026 : Friedrich Merz défend au Bundestag un budget record, financé en partie à crédit.", "November 2026: Friedrich Merz verteidigt im Bundestag einen Rekordetat, teils auf Kredit."),
  ess=(("L'essentiel en 3 idées", 'Das Wichtigste in 3 Punkten'), [
    (("Une règle constitutionnelle", "Eine Regel im Grundgesetz"), ("Depuis 2009, le déficit structurel est strictement limité.", "Seit 2009 ist das strukturelle Defizit eng begrenzt.")),
    (("Des crises et une rupture", "Krisen und Bruch"), ("Le jugement de Karlsruhe en 2023, puis la réforme de 2025.", "Das Karlsruher Urteil 2023, dann die Reform 2025.")),
    (("Un débat ouvert", "Ein offener Streit"), ("Intérêts en hausse et réforme toujours disputée.", "Steigende Zinsen und eine umstrittene Reform.")),
  ]),
)

CHAPS = [
dict(
  t=("Une culture de la stabilité", "Eine Stabilitätskultur"),
  subs=[
    (("Le traumatisme de 1923", "Das Trauma von 1923"),
     ["En 1923, l'<strong>hyperinflation</strong> ruine les épargnants : il faut des milliards de marks pour acheter du pain. Après 1945, l'ancienne monnaie ne vaut plus rien. De ces deux expériences naît une grande méfiance envers l'inflation et les États qui dépensent sans compter. La nouvelle Bundesbank, indépendante, en devient le symbole, et cette prudence reste très populaire chez les électeurs.",
      "1923 ruiniert die <strong>Hyperinflation</strong> die Sparer: Für Brot braucht man Milliarden Mark. Nach 1945 ist das alte Geld wertlos. Aus beiden Erfahrungen wächst ein tiefes Misstrauen gegen Inflation und gegen Staaten, die ohne Maß ausgeben. Die unabhängige Bundesbank wird zu ihrem Symbol, und diese Vorsicht bleibt bei den Wählerinnen und Wählern beliebt."]),
    (("« Schuld », un mot lourd", "„Schuld“, ein schweres Wort"),
     ["En allemand, le mot <strong>Schuld</strong> désigne à la fois la dette et la faute. On résume parfois ainsi une culture qui voit l'emprunt public comme une facture laissée aux enfants. Cet argument de justice entre les générations est au cœur du débat. Ses adversaires répondent qu'une route ou une école non construite pèse aussi sur l'avenir, parfois davantage.",
      "Im Deutschen heißt <strong>Schuld</strong> zugleich Geld, das man schuldet, und Verfehlung. So wird gern eine Haltung erklärt, die Staatskredite als Rechnung für die Kinder sieht. Dieses Argument der Generationengerechtigkeit steht im Zentrum. Gegner entgegnen: Auch eine nicht gebaute Straße oder Schule belastet die Zukunft, manchmal noch mehr."]),
    (("Le prix de l'unification", "Der Preis der Einheit"),
     ["La <strong>réunification</strong> de 1990 change la donne : reconstruire l'Est coûte très cher, et l'État finance en grande partie par l'emprunt et par une contribution de solidarité sur les impôts. La dette publique grimpe nettement pendant les années 1990. C'est aussi à cette époque que l'Europe fixe les critères de Maastricht, qui limitent le déficit et la dette.",
      "Die <strong>Wiedervereinigung</strong> 1990 ändert alles: Der Aufbau Ost ist sehr teuer und wird zu großen Teilen über Kredite und den Solidaritätszuschlag finanziert. Die Staatsschuld steigt deshalb in den 1990er-Jahren sehr deutlich an. In dieser Zeit legt Europa auch die Maastricht-Kriterien fest, die für alle Euro-Länder das Defizit und den Schuldenstand bis heute begrenzen."]),
  ],
  side=[
    ('fig', IM + 'weimar-inflation-1923.webp', ("Un homme tapisse un mur avec des billets de banque", "Ein Mann tapeziert eine Wand mit Geldscheinen"),
       ("1923 : des billets devenus sans valeur servent de papier peint.", "1923: Wertlose Geldscheine dienen als Tapete.")),
    ('texte', ('Les critères de Maastricht', 'Die Maastricht-Kriterien'),
       [('Un déficit sous 3 % du PIB.', 'Ein Defizit unter 3 Prozent des BIP.'),
        ('Une dette sous 60 % du PIB.', 'Ein Schuldenstand unter 60 Prozent.'),
        ('1997 : le pacte de stabilité les renforce.', '1997: Der Stabilitätspakt verschärft sie.'),
        ('2011 : la crise de l\'euro durcit la surveillance.', '2011: Die Eurokrise verschärft die Aufsicht.'),
        ('2024 : une réforme assouplit le calendrier.', '2024: Eine Reform streckt die Fristen.')],
       ('Règles européennes', 'Europäische Regeln')),
  ],
  ret=("La prudence allemande vient de l'histoire : inflation, ruine et désir de stabilité.",
       "Die deutsche Vorsicht kommt aus der Geschichte: Inflation, Ruin und Wunsch nach Stabilität."),
),
dict(
  t=("Le frein à l'endettement de 2009", "Die Schuldenbremse von 2009"),
  subs=[
    (("Une règle dans la Constitution", "Eine Regel im Grundgesetz"),
     ["En pleine crise financière, la première grande coalition d'Angela Merkel et les Länder inscrivent en 2009 le <strong>frein à l'endettement</strong> dans la Loi fondamentale. L'objectif est d'empêcher la dette de s'accumuler de gouvernement en gouvernement. La règle est rigide, car la modifier exige une majorité des deux tiers au Bundestag et au Bundesrat.",
      "Mitten in der Finanzkrise schreiben die erste große Koalition unter Angela Merkel und die Länder 2009 die <strong>Schuldenbremse</strong> ins Grundgesetz. Die Schulden sollen nicht mehr von Regierung zu Regierung wachsen. Die Regel ist zäh, denn jede Änderung braucht eine Zweidrittelmehrheit in Bundestag und Bundesrat."]),
    (("Ce que dit la règle", "Was die Regel verlangt"),
     ["Pour l'État fédéral, le déficit dit <strong>structurel</strong>, corrigé des effets de la conjoncture, est limité à 0,35 % du PIB ; à partir de 2020, les Länder n'avaient plus droit à aucun. En récession, on peut emprunter davantage, et l'on doit rembourser en période de croissance. Le mécanisme est donc censé respirer avec l'économie, sans interdire toute dette.",
      "Beim Bund ist das <strong>strukturelle</strong> Defizit, also ohne Konjunktureffekte, auf 0,35 Prozent des BIP begrenzt; die Länder durften ab 2020 gar keines mehr haben. In der Rezession darf mehr geliehen werden, im Aufschwung wird getilgt. Die Regel soll also mit der Wirtschaft atmen und nicht jede Verschuldung verbieten."]),
    (("La soupape d'urgence", "Die Notfallklausel"),
     ["En cas de catastrophe naturelle ou de <strong>situation d'urgence</strong> exceptionnelle, le Bundestag peut suspendre la règle, à condition de prévoir un plan de remboursement. C'est cette soupape qui sera utilisée pendant la pandémie. Elle rend la règle plus souple qu'on ne le croit, mais elle ouvre aussi une bataille : qu'est-ce qu'une véritable urgence, et pour combien de temps ?",
      "Bei Naturkatastrophen oder außergewöhnlichen <strong>Notsituationen</strong> kann der Bundestag die Regel aussetzen, wenn er einen Tilgungsplan beschließt. Diese Klausel wird in der Pandemie genutzt. Sie macht die Regel biegsamer als gedacht, eröffnet aber auch Streit: Was ist ein echter Notfall, und wie lange dauert er?"]),
  ],
  side=[
    ('lignes', ("Dette publique, en % du PIB", "Staatsschuld in % des BIP"),
       [(("2010", "2010"), "81 %", 100, '#b3282d'), (("2019", "2019"), "59,6 %", 74, '#1f6b4a'), (("2025", "2025"), "63,5 %", 78, '#1f4e96')],
       ("Bundesbank", "Bundesbank")),
    ('fig', IM + 'fed-bundesrat-seance.webp', ("Une séance du Bundesrat en 1971", "Eine Sitzung des Bundesrates 1971"),
       ("Juillet 1971, à Bonn : le Bundesrat, chambre des Länder, sans l'accord duquel la règle inscrite dans la Constitution ne peut pas changer.", "Juli 1971 in Bonn: der Bundesrat, die Länderkammer, ohne die sich die Regel nicht ändert.")),
  ],
  ret=("La Schuldenbremse limite le déficit structurel mais prévoit des exceptions pour les crises.",
       "Die Schuldenbremse begrenzt das strukturelle Defizit, lässt aber Ausnahmen für Krisen zu."),
),
dict(
  t=("Le « zéro noir » et son prix", "Die schwarze Null und ihr Preis"),
  subs=[
    (("Des budgets à l'équilibre", "Ausgeglichene Haushalte"),
     ["De 2014 à 2019, le ministre des Finances Wolfgang <strong>Schäuble</strong> puis son successeur présentent un budget fédéral équilibré : la <strong>schwarze Null</strong>. L'emploi est élevé, les recettes rentrent, la dette recule sous 60 % du PIB. La rigueur devient un argument politique et un marqueur de sérieux, que beaucoup d'électeurs applaudissent.",
      "Von 2014 bis 2019 legen Finanzminister Wolfgang <strong>Schäuble</strong> und sein Nachfolger einen ausgeglichenen Bundeshaushalt vor: die <strong>schwarze Null</strong>. Die Beschäftigung ist hoch, die Einnahmen sprudeln, die Schuldenquote sinkt unter 60 Prozent. Sparsamkeit wird zum Markenzeichen, das viele Wähler gutheißen."]),
    (("Le sous-investissement", "Der Investitionsstau"),
     ["Cette rigueur a un envers : routes, voies ferrées, écoles et ponts vieillissent. Le pont autoroutier de Rahmede a dû être fermé en 2021, et une partie du pont Carola de Dresde s'est <strong>effondrée</strong> en 2024. Les économistes parlent d'un retard d'investissement de plusieurs centaines de milliards d'euros. L'équilibre comptable a ainsi été payé par un patrimoine public dégradé.",
      "Die Kehrseite: Straßen, Schienen, Schulen und Brücken verfallen. Die Autobahnbrücke Rahmede musste 2021 gesperrt werden, ein Teil der Dresdner Carolabrücke <strong>stürzte</strong> 2024 ein. Ökonomen sprechen von einem Investitionsstau von mehreren Hundert Milliarden Euro. Die ausgeglichene Bilanz wurde mit verschlissener Infrastruktur bezahlt."]),
    (("Un modèle exporté en Europe", "Ein Exportmodell für Europa"),
     ["Pendant la crise de la zone euro, l'Allemagne a défendu la <strong>rigueur</strong> auprès des pays endettés, en particulier la Grèce, et poussé à des règles budgétaires européennes plus strictes. Ses partenaires lui reprochaient de freiner la demande et l'investissement dans toute l'Europe. La discipline budgétaire est ainsi devenue un sujet de politique européenne, et une source de tensions.",
      "In der Eurokrise drängte Deutschland die verschuldeten Länder, besonders Griechenland, zum <strong>Sparen</strong> und zu strengeren europäischen Haushaltsregeln. Partner warfen ihm vor, Nachfrage und Investitionen in ganz Europa zu bremsen. Die Haushaltsdisziplin wurde so zu einem europäischen Thema und zu einer Quelle von Spannungen."]),
  ],
  side=[
    ('fig', '../../../../premiere_annee/hgg/chapitre-12/images/parlement-europeen.webp', ("Le bâtiment du Parlement européen", "Das Gebäude des Europäischen Parlaments"),
       ("Le Parlement européen : les règles budgétaires se discutent aussi à l'échelle de l'Union.", "Das Europäische Parlament: Haushaltsregeln werden auch auf EU-Ebene verhandelt.")),
    ('texte', ("Ailleurs en Europe", "Im europäischen Vergleich"),
       [("La dette française dépasse 110 % du PIB.", "Frankreichs Schulden liegen über 110 Prozent des BIP."),
        ("La dette italienne dépasse 130 % du PIB.", "Italiens Schulden liegen über 130 Prozent."),
        ("L'Allemagne garde ainsi la réputation d'un emprunteur très sûr.", "Deutschland gilt damit weiter als sehr sicherer Schuldner.")],
       ('Fin 2025', 'Ende 2025')),
  ],
  ret=("Le zéro noir a rassuré les électeurs, mais il a laissé des infrastructures à bout de souffle.",
       "Die schwarze Null beruhigte die Wähler, ließ aber die Infrastruktur verschleißen."),
),
dict(
  t=("Crises et ruptures", "Krisen und Brüche"),
  subs=[
    (("La pandémie suspend la règle", "Die Pandemie setzt die Regel aus"),
     ["De 2020 à 2022, le gouvernement invoque l'urgence face au <strong>Covid</strong> puis à la crise de l'énergie, et emprunte massivement pour sauver entreprises et emplois. La règle est suspendue. Le débat se déplace : la dette devient un outil de protection, mais chacun veut savoir quand l'on reviendra à la normale et qui remboursera les sommes empruntées.",
      "Von 2020 bis 2022 erklärt die Regierung wegen <strong>Corona</strong> und dann der Energiekrise eine Notlage und leiht sich viel Geld, um Firmen und Jobs zu retten. Die Regel ist damit drei Jahre hintereinander ausgesetzt. Damit verschiebt sich die Debatte: Schulden gelten nun als Schutzschild, doch alle fragen, wann die Normalität zurückkehrt und wer das Geld zurückzahlt."]),
    (("Le coup de Karlsruhe", "Der Schlag aus Karlsruhe"),
     ["Le 15 novembre 2023, la Cour constitutionnelle <strong>annule</strong> le transfert de 60 milliards d'euros de crédits Covid inutilisés vers un fonds pour le climat. La décision creuse un trou dans les finances et oblige la coalition à couper ou à reporter des dépenses. Elle montre que la Cour prend la règle très au sérieux, même contre un gouvernement élu.",
      "Am 15. November 2023 <strong>kippt</strong> das Bundesverfassungsgericht die Übertragung von 60 Milliarden Euro ungenutzter Corona-Kredite in einen Klimafonds. Im Haushalt klafft plötzlich ein großes Loch, und die Koalition muss Ausgaben kürzen oder verschieben. Das Urteil macht deutlich: Karlsruhe nimmt die Regel sehr ernst, auch gegenüber einer gewählten Regierung."]),
    (("La chute du « feu tricolore »", "Das Ende der Ampel"),
     ["La querelle sur le budget empoisonne la coalition SPD, Verts et libéraux. En novembre 2024, le chancelier Olaf Scholz limoge son ministre des Finances libéral, Christian Lindner : la coalition <strong>éclate</strong> et des élections anticipées sont organisées en février 2025. La question de la dette a donc fait tomber un gouvernement et préparé le tournant suivant.",
      "Der Haushaltsstreit zermürbt die Koalition aus SPD, Grünen und FDP. Im November 2024 entlässt Kanzler Olaf Scholz seinen FDP-Finanzminister Christian Lindner: Die Ampel <strong>zerbricht</strong>, im Februar 2025 wird vorzeitig gewählt. Die Schuldenfrage hat also eine gewählte Regierung gestürzt und damit die nächste große Wende vorbereitet."]),
  ],
  side=[
    ('fig', IM + 'kar-roben.webp', ("Des robes rouges de juges de la Cour constitutionnelle", "Rote Roben der Verfassungsrichter"),
       ("Les robes rouges de Karlsruhe : la Cour a rappelé la force de la règle.", "Die roten Roben aus Karlsruhe: Das Gericht hat die Regel durchgesetzt.")),
    ('texte', ('Ce que dit le jugement', 'Was das Urteil verlangt'),
       [('Un crédit d\'urgence doit servir à l\'urgence qui le justifie.', 'Notkredite müssen der Notlage dienen.'),
        ('Il ne se met pas en réserve pour les années suivantes.', 'Man darf sie nicht für spätere Jahre aufsparen.'),
        ('Le gouvernement suspend alors la règle pour 2023, après coup.', 'Für 2023 wird die Notlage nachträglich erklärt.')],
       ('Arrêt du 15 novembre 2023', 'Urteil vom 15. November 2023')),
  ],
  ret=("Après la pandémie, la justice et la crise politique ont montré les limites de la règle.",
       "Nach der Pandemie zeigten Justiz und Regierungskrise die Grenzen der Regel."),
),
dict(
  t=("Le tournant de 2025", "Die Wende von 2025"),
  subs=[
    (("La défense hors du frein", "Verteidigung außerhalb der Bremse"),
     ["En mars 2025, l'Union et le SPD font modifier la Loi fondamentale : les dépenses de <strong>défense</strong> et de sécurité dépassant 1 % du PIB ne comptent plus dans la règle. La menace russe et les doutes sur la protection américaine justifient ce choix. L'Allemagne s'ouvre ainsi un financement presque illimité.",
      "Im März 2025 ändern Union und SPD das Grundgesetz: Ausgaben für <strong>Verteidigung</strong> und Sicherheit über 1 Prozent des BIP zählen nicht mehr mit. Die russische Bedrohung und Zweifel am amerikanischen Schutz begründen das. Deutschland, bei den Militärausgaben jahrzehntelang sehr zurückhaltend, kann seine Streitkräfte nun fast ohne Obergrenze finanzieren."]),
    (("Un fonds pour les infrastructures", "Ein Fonds für die Infrastruktur"),
     ["Le même vote crée un <strong>fonds spécial</strong> de 500 milliards d'euros sur douze ans pour les ponts, le rail, l'énergie ou le numérique et la neutralité climatique, et permet aux Länder un petit déficit. Les partisans parlent d'un rattrapage indispensable ; les sceptiques craignent que l'argent remplace des dépenses ordinaires au lieu de s'y ajouter.",
      "Dieselbe Abstimmung schafft ein <strong>Sondervermögen</strong> von 500 Milliarden Euro über zwölf Jahre für Brücken, Bahn, Energie, Digitales und Klimaneutralität und erlaubt den Ländern ein kleines Defizit. Befürworter sprechen von einem dringend nötigen Aufholen; Skeptiker fürchten dagegen, das neue Geld ersetze normale Ausgaben, statt sie zu ergänzen."]),
    (("Un vote contesté", "Eine umstrittene Abstimmung"),
     ["La réforme est adoptée par l'<strong>ancien Bundestag</strong>, réuni après les élections mais avant l'installation du nouveau : dans celui-ci, l'AfD et Die Linke auraient pu bloquer la majorité des deux tiers. Le procédé, légal, a été critiqué comme un tour de passe-passe. Il illustre la difficulté de modifier une règle constitutionnelle quand le paysage politique se fragmente.",
      "Beschlossen wird die Reform vom <strong>alten Bundestag</strong>, nach der Wahl, aber vor dem Zusammentritt des neuen: Dort hätten AfD und Linke die Zweidrittelmehrheit blockieren können. Das Verfahren ist legal, wurde aber als Trick kritisiert. Es zeigt, wie schwer eine Verfassungsregel in einem zersplitterten Parteiensystem zu ändern ist."]),
  ],
  side=[
    ('texte', ('Le calendrier de la réforme', 'Der Fahrplan'),
       [('4 mars 2025 : Merz lance la formule « whatever it takes ».', '4. März 2025: Merz sagt „whatever it takes“.'),
        ('18 mars : vote au Bundestag.', '18. März: Abstimmung im Bundestag.'),
        ('21 mars : le Bundesrat approuve.', '21. März: Der Bundesrat stimmt zu.'),
        ('6 mai : Merz est élu chancelier.', '6. Mai: Merz wird zum Kanzler gewählt.')],
       ('Printemps 2025', 'Frühjahr 2025')),
    ('fig', A + 'pistorius-defense.webp', ("Le ministre de la Défense Boris Pistorius", "Verteidigungsminister Boris Pistorius"),
       ("Boris Pistorius, ministre de la Défense : son budget, libéré en grande partie de la règle, est au cœur du nouveau cadre budgétaire allemand.", "Verteidigungsminister Boris Pistorius: Sein Etat steht im Zentrum der neuen Regeln.")),
  ],
  ret=("En 2025, l'Allemagne a changé de doctrine : la dette est redevenue un outil pour la sécurité et l'avenir.",
       "2025 hat Deutschland die Doktrin gewechselt: Schulden sind wieder Werkzeug für Sicherheit und Zukunft."),
),
dict(
  t=("Et maintenant ?", "Und jetzt?"),
  subs=[
    (("Un budget record", "Ein Rekordetat"),
     ["Le 27 novembre 2026, le Bundestag adopte le budget 2027 par 317 voix contre 260 : près de <strong>556 milliards d'euros</strong> pour le budget central, sans les fonds spéciaux, avec un endettement nouveau très élevé. Merz admet que l'État « n'a plus l'argent pour tout ». L'opposition dénonce à la fois la dette et les coupes sociales.",
      "Am 27. November 2026 beschließt der Bundestag den Haushalt 2027 mit 317 gegen 260 Stimmen: fast <strong>556 Milliarden Euro</strong> im Kernhaushalt, ohne Sondervermögen, mit sehr hoher neuer Verschuldung. Merz räumt ein, der Staat habe „nicht mehr das Geld für alles“. Die Opposition kritisiert Schulden und Sozialkürzungen zugleich."]),
    (("Les intérêts montent", "Die Zinsen steigen"),
     ["Emprunter a un coût : avec la remontée des taux, les <strong>intérêts</strong> pèsent de plus en plus dans le budget, au détriment d'autres dépenses. Malgré les nouveaux emprunts, un trou de plus de 20 milliards reste à combler pour 2028. La dette allemande reste pourtant plus faible que la moyenne européenne : l'argument de la rigueur n'a pas disparu.",
      "Kredite kosten: Mit höheren Zinsen belasten die <strong>Zinsausgaben</strong> den Haushalt immer stärker, auf Kosten anderer Aufgaben. Trotz neuer Schulden bleibt für 2028 eine Lücke von mehr als 20 Milliarden. Die deutsche Schuld liegt aber weiter unter dem europäischen Schnitt: Das Spar-Argument lebt."]),
    (("Une réforme toujours introuvable", "Die Reform bleibt offen"),
     ["Une commission d'experts devait proposer une réforme durable du frein ; elle n'a pas réussi à s'entendre sur un modèle. L'Union veut garder une règle stricte, le SPD protéger davantage les investissements. Ses membres s'accordent au moins pour que la <strong>défense</strong> réintègre un jour le budget ordinaire. La bataille budgétaire continuera.",
      "Eine Expertenkommission sollte eine dauerhafte Reform vorschlagen, einigte sich aber nicht auf ein Modell. Die Union will eine strenge Regel, die SPD mehr Schutz für Investitionen. Einig ist man wenigstens darin, dass die <strong>Verteidigung</strong> einmal in den Kernhaushalt zurückkehren soll. Der Etatstreit geht weiter."]),
  ],
  side=[
    ('lignes', ("Intérêts du budget fédéral", "Zinsausgaben des Bundes"),
       [(("2026", "2026"), "30,3 Md€", 38, '#9db4de'), (("2027", "2027"), "41,9 Md€", 52, '#1f4e96'), (("2030", "2030"), "80,7 Md€", 100, '#b3282d')],
       ("Projet du gouvernement", "Regierungsentwurf")),
    ('fig', A + 'allemagne-stromsteuer-koalitionsausschuss-2026.webp', ("Friedrich Merz devant des micros", "Friedrich Merz vor Mikrofonen"),
       ("Friedrich Merz : chaque baisse d'impôt ou dépense nouvelle relance la querelle du financement.", "Friedrich Merz: Jede Steuersenkung oder neue Ausgabe entfacht den Streit ums Geld neu.")),
  ],
  ret=("La dette allemande a changé de logique, mais le débat entre rigueur et investissement est loin d'être clos.",
       "Die deutsche Schuldenpolitik hat sich geändert, der Streit zwischen Sparen und Investieren bleibt."),
),
]

MOTS = [('die Schuldenbremse', "le frein à l'endettement"), ('die Staatsschuld', 'la dette publique'),
        ('der Haushalt', 'le budget'), ('das Defizit', 'le déficit'),
        ('der Zins', "l'intérêt (financier)"), ('das Sondervermögen', 'le fonds spécial'),
        ('die Investition', "l'investissement"), ('der Investitionsstau', "le retard d'investissement"),
        ('die Notlage', "la situation d'urgence"), ('die Zweidrittelmehrheit', 'la majorité des deux tiers')]

ARTICLE = dict(href='../../../../actualites/de/articles/allemagne-bundestag-generaldebatte-haushalt-2027-2026.html',
  img=A + 'allemagne-bundestag-generaldebatte-haushalt-2027-2026.webp',
  alt=("Image de l'article sur le débat budgétaire", "Bild zum Artikel über die Haushaltsdebatte"),
  meta=("Allemagne · Novembre 2026", "Deutschland · November 2026"),
  titre=("Au Bundestag, Merz défend un budget record", "Im Bundestag verteidigt Merz den Rekordetat"),
  resume=("Un débat tendu sur la <strong>dette</strong>, les coupes et l'avenir de l'État social.",
          "Eine hitzige Debatte über <strong>Schulden</strong>, Kürzungen und den Sozialstaat."))

SOURCES = [
  (("2026", "2026"), 'Bundesbank', '#e3eefb', '#1d4fa0',
   ("La dette publique allemande en 2025 (en allemand).", "Die deutschen Staatsschulden 2025."),
   'https://www.bundesbank.de/de/aufgaben/themen/deutsche-staatsschulden-wachsen-2025-um-144-milliarden-euro--992732', ("Bundesbank : ouvrir la source", "Bundesbank: Quelle öffnen")),
  (("27 novembre 2026", "27. November 2026"), 'Bundestag', '#fbe9ea', '#a3232a',
   ("Le vote du budget 2027 (en allemand).", "Die Abstimmung über den Haushalt 2027."),
   'https://www.bundestag.de/presse/hib/kurzmeldungen-1238868', ("Bundestag : ouvrir la source", "Bundestag: Quelle öffnen")),
  (("Juillet 2026", "Juli 2026"), 'FinanzNachrichten', '#dff1ee', '#0b6158',
   ("La commission sur la dette et ses propositions divergentes (en allemand).", "Die Schuldenbremsen-Kommission und ihre getrennten Vorschläge."),
   'https://www.finanznachrichten.de/nachrichten-2026-07/68966966-schuldenbremsen-kommission-dritter-reformvorschlag-geplant-003.htm', ("FinanzNachrichten : ouvrir la source", "FinanzNachrichten: Quelle öffnen")),
]
