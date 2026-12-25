"""Cours complet « Le système politique » (fiche 01 de l'Autriche), contenu bilingue (fr, de).

Construit par `python3 outils/civi-express/cours/bati.py systeme_at`. Recherches du 25 décembre 2026 : article du site sur la coalition
Stocker, parlement.gv.at (réforme du service militaire du 9 décembre), prévisions WIFO / IHS du 17 décembre, sondage Unique Research du
11 décembre, annonce du départ d'Andreas Babler (début octobre), procédure de déficit excessif (8 juillet 2025).
Périmètre : le FPÖ en détail est à la fiche 02, la mémoire du nazisme à la 03, la neutralité et l'Union à la 04.
"""
IM = 'images/'
A = '../../../../actualites/de/images/'

META = dict(fichier='le-systeme-politique', langue='allemand', dossier='autriche', fil=('Autriche', 'Système politique'),
  titre=("Le système politique de l'Autriche · Civilisation germanophone", "Österreichs politisches System · Landeskunde"),
  og="Le système politique de l'Autriche", photo=IM + 'at-parlement2.webp', pays='Autriche', accent='#9b1c2e', gauche=3,
  desc=("Cours complet sur le système politique autrichien : neuf Länder, Nationalrat, chancellerie et présidence, coalitions et "
        "partenariat social, avec 10 mots pour ta copie."))

HERO = dict(h1size=56,
  kick=('Civilisation germanophone · Autriche · Fiche 01', 'Landeskunde · Österreich · Blatt 01'),
  h1=('Le système<br>politique', 'Das politische<br>System'),
  chapo=("Petite république fédérale de neuf millions d'habitants, l'Autriche se gouverne par le <strong>compromis</strong> : entre partis, entre Länder et entre syndicats et patronat. Ce modèle longtemps stable est bousculé par la montée de l'extrême droite et par des <strong>finances publiques</strong> dégradées.",
         "Die kleine Bundesrepublik mit neun Millionen Menschen wird durch <strong>Kompromisse</strong> regiert: zwischen Parteien, Ländern sowie Gewerkschaften und Wirtschaft. Dieses lange stabile Modell gerät durch den Aufstieg der extremen Rechten und knappe <strong>Staatsfinanzen</strong> unter Druck."),
  quote=("« L'Autriche est une république démocratique. Son droit émane du <span style=\"white-space: nowrap\">peuple. »</span>",
         "„Österreich ist eine demokratische Republik. Ihr Recht geht vom Volk <span style=\"white-space: nowrap\">aus.“</span>"),
  qsrc=("Article 1 de la Constitution fédérale", "Artikel 1 des Bundes-Verfassungsgesetzes"),
  img=IM + 'at-parlement2.webp',
  alt=("Le bâtiment du Parlement autrichien à Vienne", "Das Parlamentsgebäude in Wien"),
  cap=("Le Parlement, sur le Ring de Vienne : le Nationalrat et le Bundesrat y siègent.", "Das Parlament an der Wiener Ringstraße: Hier tagen Nationalrat und Bundesrat."),
  ess=(("L'essentiel en 3 idées", 'Das Wichtigste in 3 Punkten'), [
    (("Une fédération centralisée", "Ein zentraler Bundesstaat"), ("Neuf Länder, mais l'essentiel se décide à Vienne.", "Neun Länder, doch das Meiste entscheidet Wien.")),
    (("Le goût du compromis", "Die Kultur des Kompromisses"), ("Coalitions et partenaires sociaux structurent la vie publique.", "Koalitionen und Sozialpartner prägen das Land.")),
    (("Un modèle bousculé", "Ein Modell unter Druck"), ("Extrême droite forte et budget sous surveillance.", "Starke Rechte, Budget unter Aufsicht.")),
  ]),
)

CHAPS = [
dict(
  t=("Une république fédérale", "Eine Bundesrepublik"),
  subs=[
    (("Une Constitution née en 1920", "Eine Verfassung von 1920"),
     ["Née des ruines de l'Empire des Habsbourg, la république adopte en 1920 une Constitution à laquelle le juriste <strong>Hans Kelsen</strong> a beaucoup contribué. En 1933, le chancelier Dollfuss met le Parlement à l'écart et installe une dictature, avant l'annexion de 1938. Le texte est remis en vigueur en 1945 : amendé de nombreuses fois, il reste la base de l'État.",
      "Aus den Trümmern der Habsburgermonarchie gibt sich die Republik 1920 eine Verfassung, an der der Jurist <strong>Hans Kelsen</strong> großen Anteil hat. 1933 schaltet Kanzler Dollfuß das Parlament aus und errichtet eine Diktatur, 1938 folgt der Anschluss. 1945 tritt der Text wieder in Kraft: Oft geändert, bildet er bis heute die Grundlage."]),
    (("Neuf Länder, des pouvoirs limités", "Neun Länder mit begrenzter Macht"),
     ["Le pays compte neuf <strong>Länder</strong>, chacun avec son parlement et son gouverneur. Contrairement à l'Allemagne, ils disposent de compétences réduites : la santé, la construction ou le social leur reviennent en partie, mais les grandes lois sont fédérales. Les gouverneurs pèsent pourtant lourd, car ils tiennent les appareils des partis et négocient le partage des recettes.",
      "Das Land besteht aus neun <strong>Bundesländern</strong> mit eigenem Landtag und eigener Regierungsspitze. Anders als in Deutschland sind ihre Kompetenzen begrenzt: Gesundheit, Bauen oder Soziales liegen teilweise bei ihnen, die großen Gesetze aber beim Bund. Dennoch haben die Landeshauptleute viel Gewicht, denn sie führen die Parteien vor Ort."]),
    (("Vienne, une capitale à part", "Wien, eine Hauptstadt für sich"),
     ["<strong>Vienne</strong> est à la fois une ville et un Land, et rassemble environ un habitant sur cinq. Les sociaux-démocrates la dirigent presque sans interruption depuis un siècle : la « Vienne rouge » des années 1920 a construit un vaste parc de logements municipaux. La capitale, plus jeune et plus diverse, vote souvent à l'opposé des campagnes.",
      "<strong>Wien</strong> ist zugleich Stadt und Bundesland und beherbergt etwa ein Fünftel der Bevölkerung. Die Sozialdemokratie regiert sie fast ununterbrochen seit einem Jahrhundert: Das „Rote Wien“ der 1920er Jahre schuf viele Gemeindewohnungen. Die jüngere und vielfältigere Hauptstadt wählt oft anders als das Land."]),
  ],
  side=[
    ('fig', IM + 'at-bundesrat.webp',
       ('La salle du Bundesrat au Parlement de Vienne', 'Der Bundesratssaal im Wiener Parlament'),
       ('La salle du Bundesrat : la chambre où siègent les représentants des Länder.', 'Der Saal des Bundesrats: die Kammer der Länder.')),
    ('texte', ("Les neuf Länder", "Die neun Länder"),
       [("Vienne, Basse-Autriche, Haute-Autriche.", "Wien, Niederösterreich, Oberösterreich."),
        ("Styrie, Tyrol, Carinthie.", "Steiermark, Tirol, Kärnten."),
        ("Salzbourg, Vorarlberg, Burgenland.", "Salzburg, Vorarlberg, Burgenland."),
        ("Après Vienne, le plus peuplé : la Basse-Autriche.", "Nach Wien am größten: Niederösterreich.")],
       ("La fédération", "Der Bundesstaat")),
  ],
  ret=("Une fédération réelle mais très centralisée, où Vienne et les gouverneurs comptent.",
       "Ein Bundesstaat mit viel Macht beim Bund, in dem Wien und die Länderspitzen zählen."),
),
dict(
  t=("Le Parlement et le gouvernement", "Parlament und Regierung"),
  subs=[
    (("Le Nationalrat au centre", "Der Nationalrat im Zentrum"),
     ["Les 183 députés du <strong>Nationalrat</strong> sont élus pour cinq ans à la proportionnelle, dès 16 ans. Un parti doit obtenir 4 % des voix, ou un siège dans une circonscription régionale, pour entrer. Cette règle évite l'émiettement sans imposer de majorité : presque toujours, il faut donc une coalition pour gouverner et voter le budget.",
      "Die 183 Abgeordneten des <strong>Nationalrats</strong> werden für fünf Jahre nach dem Verhältniswahlrecht gewählt, wählen darf man ab 16. Eine Partei braucht 4 Prozent der Stimmen oder ein Regionalmandat. Das verhindert Zersplitterung, ohne eine Mehrheit zu erzwingen: Fast immer braucht es eine Koalition."]),
    (("Un Bundesrat discret", "Ein zurückhaltender Bundesrat"),
     ["La seconde chambre, le <strong>Bundesrat</strong>, représente les Länder : ses membres sont désignés par les parlements régionaux. Sur la plupart des lois, son veto ne fait que retarder, le Nationalrat pouvant passer outre. Sa faiblesse alimente un débat récurrent sur sa réforme, voire sa suppression, rarement suivi d'effet faute de majorité des deux tiers.",
      "Die zweite Kammer, der <strong>Bundesrat</strong>, vertritt die Länder: Seine Mitglieder werden von den Landtagen entsandt. Bei den meisten Gesetzen hat er nur ein aufschiebendes Veto, das der Nationalrat überstimmen kann. Deshalb wird immer wieder über Reform oder Abschaffung debattiert, meist ohne Folgen."]),
    (("La chancellerie gouverne", "Das Kanzleramt regiert"),
     ["Le <strong>chancelier</strong> est nommé par le président, mais il a besoin d'une majorité au Nationalrat, qui peut le renverser par une motion de censure. Il dirige un gouvernement où les décisions du conseil des ministres se prennent à l'unanimité. Le chef d'une coalition doit donc composer : un partenaire peut bloquer un projet.",
      "Die <strong>Kanzlerschaft</strong> wird vom Staatsoberhaupt vergeben, braucht aber eine Mehrheit im Nationalrat, der ihr mit einem Misstrauensvotum das Ende bereiten kann. Im Ministerrat wird einstimmig entschieden. Wer eine Koalition führt, muss also verhandeln: Ein Partner kann ein Vorhaben stoppen."]),
  ],
  side=[
    ('fig', IM + 'at-nationalrat.webp', ("La salle du Nationalrat pendant une séance", "Der Nationalratssaal während einer Sitzung"),
       ("Le Nationalrat en séance en mars 2023, peu après la réouverture du Parlement rénové.", "Der Nationalrat im März 2023, kurz nach der Wiedereröffnung des sanierten Parlaments.")),
    ('texte', ('À savoir', 'Gut zu wissen'),
       [("Réunis, les deux conseils forment l'Assemblée fédérale.", 'Beide Kammern zusammen bilden die Bundesversammlung.'),
        ("Celle-ci reçoit le serment du chef de l'État.", 'Sie nimmt die Angelobung des Staatsoberhaupts entgegen.'),
        ('Le Parlement a été rénové de 2017 à 2022.', 'Das Parlament wurde 2017 bis 2022 saniert.')],
       ('Le Parlement', 'Das Parlament')),
  ],
  ret=("Le pouvoir se joue au Nationalrat et au sein de coalitions à l'unanimité.",
       "Die Macht liegt im Nationalrat und in Koalitionen, die einstimmig regieren."),
),
dict(
  t=("La présidence, un pouvoir de réserve", "Das Staatsoberhaupt als Reserve"),
  subs=[
    (("Élu au suffrage direct", "Vom Volk direkt gewählt"),
     ["Le <strong>président fédéral</strong> est élu pour six ans au suffrage universel et ne peut se représenter qu'une fois. L'écologiste Alexander Van der Bellen, élu en 2016 après un scrutin répété, a été réélu en 2022 dès le premier tour. Cette légitimité directe contraste avec l'Allemagne, où le président est choisi par une assemblée.",
      "Das <strong>Staatsoberhaupt</strong> wird für sechs Jahre direkt gewählt und kann nur einmal wiedergewählt werden. Der Grüne Alexander Van der Bellen, 2016 nach einer wiederholten Stichwahl gewählt, wurde 2022 im ersten Wahlgang bestätigt. Diese direkte Legitimation unterscheidet Österreich von Deutschland."]),
    (("Des pouvoirs rarement utilisés", "Selten genutzte Befugnisse"),
     ["Sur le papier, le président nomme le chancelier et peut dissoudre le Nationalrat, sur proposition du gouvernement. Il commande aussi l'armée et ratifie les traités. En pratique, il reste en retrait et suit la majorité parlementaire. La <strong>coutume</strong> pèse autant que le texte : sa force réside surtout dans son rôle d'arbitre lors des crises.",
      "Auf dem Papier ernennt das Staatsoberhaupt die Kanzlerschaft und kann auf Vorschlag der Regierung den Nationalrat auflösen. Dazu kommen der Oberbefehl über das Heer und die Ratifikation von Verträgen. In der Praxis hält es sich zurück: Die <strong>Tradition</strong> wiegt so viel wie der Text."]),
    (("2019 et 2025, l'arbitre à l'œuvre", "2019 und 2025 als Schiedsrichter"),
     ["Après le scandale d'<strong>Ibiza</strong> en 2019, le Nationalrat renverse pour la première fois un gouvernement : le président nomme un cabinet d'experts, mené par la première femme chancelière, Brigitte Bierlein. En 2025, après la victoire du FPÖ, il charge d'abord le chancelier sortant de former une majorité, avant de mandater Herbert Kickl, sans succès.",
      "Nach dem <strong>Ibiza</strong>-Skandal stürzt der Nationalrat 2019 erstmals eine Regierung: Ein Expertenkabinett folgt unter Brigitte Bierlein, der ersten Frau an der Spitze. 2025, nach dem Sieg der FPÖ, beauftragt das Staatsoberhaupt zuerst den amtierenden Kanzler und erst dann Herbert Kickl, ohne Erfolg."]),
  ],
  side=[
    ('fig', IM + 'at-hofburg.webp',
       ('Une aile du palais de la Hofburg à Vienne', 'Ein Trakt der Wiener Hofburg'),
       ('La Hofburg, à Vienne : la présidence y a ses bureaux.', 'Die Wiener Hofburg: Hier hat die Präsidentschaft ihre Büros.')),
    ('texte', ('Au fil des scrutins', 'Die Wahlen im Überblick'),
       [('1951 : première élection au suffrage direct.', '1951: erste Volkswahl.'),
        ('Avant 2016, les élus venaient du camp des deux grands partis.', 'Vor 2016 kamen die Gewählten aus dem Lager der Großparteien.'),
        ('2028 : prochaine élection présidentielle.', '2028: nächste Präsidentschaftswahl.')],
       ('Présidence', 'Hofburg')),
  ],
  ret=("Un président élu mais discret, qui devient décisif en temps de crise.",
       "Ein gewähltes, aber zurückhaltendes Staatsoberhaupt, das in Krisen entscheidet."),
),
dict(
  t=("Partis et coalitions", "Parteien und Koalitionen"),
  subs=[
    (("Deux grands partis historiques", "Zwei große Traditionsparteien"),
     ["Depuis 1945, la vie politique tourne autour de l'<strong>ÖVP</strong>, parti chrétien-conservateur, et du <strong>SPÖ</strong>, social-démocrate. Leurs « grandes coalitions » ont gouverné pendant des décennies, avec un partage des postes appelé Proporz. Cette longue alliance a assuré la stabilité mais nourri la critique d'un système fermé, que le FPÖ a exploitée.",
      "Seit 1945 prägen die christlich-konservative <strong>ÖVP</strong> und die sozialdemokratische <strong>SPÖ</strong> das Land. Ihre großen Koalitionen regierten jahrzehntelang, mit einer Aufteilung der Posten, dem „Proporz“. Diese Allianz brachte Stabilität, nährte aber auch die Kritik an einem geschlossenen System, die die FPÖ nutzte."]),
    (("Un paysage à cinq partis", "Fünf Parteien im Parlament"),
     ["Le paysage s'est fragmenté. Aux côtés des deux partis historiques siègent le <strong>FPÖ</strong>, à l'extrême droite, les Verts et les libéraux de NEOS. En septembre 2024, pour la première fois, le FPÖ arrive en tête des élections législatives. Les deux grands partis ne rassemblent plus ensemble la moitié des voix : gouverner à deux ne suffit plus.",
      "Die Parteienlandschaft ist in den letzten Jahrzehnten stark zersplittert. Neben den beiden Traditionsparteien sitzen die rechtsextreme <strong>FPÖ</strong>, die Grünen und die liberalen NEOS im Parlament. Im September 2024 wird die FPÖ erstmals stärkste Kraft. ÖVP und SPÖ kommen zusammen nicht mehr auf die Hälfte der Stimmen."]),
    (("Une coalition à trois depuis 2025", "Eine Dreierkoalition seit 2025"),
     ["Après cinq mois de négociations, le conservateur <strong>Christian Stocker</strong> devient chancelier le 3 mars 2025, à la tête d'une alliance ÖVP, SPÖ et NEOS : une configuration inédite depuis l'immédiat après-guerre. Le vice-chancelier social-démocrate Andreas Babler doit céder sa place au ministre des Finances, Markus Marterbauer, au début de 2027.",
      "Nach fünf Monaten Verhandlungen wird <strong>Christian Stocker</strong> am 3. März 2025 Kanzler einer Koalition aus ÖVP, SPÖ und NEOS, wie es sie seit der Nachkriegszeit nicht gab. Der sozialdemokratische Vizekanzler Andreas Babler soll Anfang 2027 an Finanzminister Markus Marterbauer übergeben."]),
  ],
  side=[
    ('lignes', ("Législatives de 2024", "Nationalratswahl 2024"),
       [(("FPÖ", "FPÖ"), ("28,8 %", "28,8 %"), 100, '#2f5f8f'),
        (("ÖVP", "ÖVP"), ("26,3 %", "26,3 %"), 91, '#14213d'),
        (("SPÖ", "SPÖ"), ("21,1 %", "21,1 %"), 73, '#b3282d')],
       ("29 septembre 2024", "29. September 2024")),
    ('fig', IM + 'at-cabinet.webp', ("Le gouvernement Stocker le jour de sa prise de fonctions", "Das Kabinett Stocker bei der Angelobung"),
       ("Le 3 mars 2025 : la nouvelle équipe gouvernementale après sa prise de fonctions.", "3. März 2025: das neue Regierungsteam nach der Angelobung.")),
  ],
  ret=("La grande coalition ne suffit plus : la fragmentation impose des alliances à trois.",
       "Die große Koalition reicht nicht mehr: Die Zersplitterung erzwingt Dreierbündnisse."),
),
dict(
  t=("Le partenariat social", "Die Sozialpartnerschaft"),
  subs=[
    (("Quatre grands acteurs", "Vier große Akteure"),
     ["Le <strong>partenariat social</strong> réunit la Chambre de l'économie, la Chambre d'agriculture, la Chambre du travail et la confédération syndicale ÖGB. L'adhésion aux chambres est obligatoire : chaque salarié et chaque entreprise y cotisent. Ces organisations préparent des compromis avant que les lois n'arrivent au Parlement, une pratique unique par son ampleur.",
      "Die <strong>Sozialpartnerschaft</strong> verbindet Wirtschaftskammer, Landwirtschaftskammer, Arbeiterkammer und den Gewerkschaftsbund ÖGB. Die Mitgliedschaft in den Kammern ist Pflicht: Alle Beschäftigten und Betriebe zahlen Beiträge. Diese Verbände bereiten Kompromisse vor, noch bevor Gesetze ins Parlament kommen."]),
    (("Des salaires négociés par branche", "Löhne per Kollektivvertrag"),
     ["L'Autriche n'a pas de salaire minimum légal : ce sont les <strong>conventions collectives</strong> qui fixent les minima, branche par branche. Elles couvrent plus de 95 % des salariés, un record en Europe, y compris ceux qui ne sont pas syndiqués. Ce système limite les grèves, car les conflits se règlent autour d'une table avant d'éclater dans la rue.",
      "Österreich hat keinen gesetzlichen Mindestlohn: Die <strong>Kollektivverträge</strong> legen Untergrenzen je Branche fest. Sie gelten für mehr als 95 Prozent der Beschäftigten, ein Spitzenwert in Europa, auch ohne Gewerkschaftsmitgliedschaft. So gibt es wenige Streiks, denn Konflikte werden am Verhandlungstisch gelöst."]),
    (("Un modèle qui s'essouffle", "Ein Modell verliert an Kraft"),
     ["Créée en 1957, une commission paritaire a longtemps encadré les prix et les salaires. Depuis, le modèle a perdu du poids : l'intégration européenne a réduit les marges, et l'extrême droite attaque les <strong>chambres</strong> comme un système fermé financé par des cotisations obligatoires. Ses défenseurs y voient au contraire la clé de la paix sociale.",
      "Eine 1957 gegründete Paritätische Kommission kontrollierte lange Preise und Löhne. Seither hat das Modell an Gewicht verloren: Die EU-Integration verengt die Spielräume, und die Rechte greift die <strong>Kammern</strong> als geschlossenes System mit Pflichtbeiträgen an. Die Befürworter sehen darin den Schlüssel zum sozialen Frieden."]),
  ],
  side=[
    ('fig', IM + 'at-arbeiterkammer.webp', ("L'immeuble de la Chambre du travail à Vienne", "Das Gebäude der Arbeiterkammer in Wien"),
       ("La Chambre du travail à Vienne : elle défend les salariés, aux côtés des syndicats.", "Die Arbeiterkammer in Wien: Sie vertritt die Beschäftigten neben den Gewerkschaften.")),
    ('texte', ('Les deux voix des salariés', 'Stimmen der Beschäftigten'),
       [("Les Chambres du travail naissent d'une loi de 1920.", 'Die Arbeiterkammern entstehen 1920 per Gesetz.'),
        ('Elles conseillent gratuitement leurs membres.', 'Sie beraten ihre Mitglieder kostenlos.'),
        ('La confédération ÖGB est fondée en 1945.', 'Der ÖGB wird 1945 gegründet.')],
       ('Repères', 'Zur Geschichte')),
  ],
  ret=("Chambres obligatoires et conventions collectives : la paix sociale négociée.",
       "Pflichtkammern und Kollektivverträge: sozialer Friede durch Verhandlung."),
),
dict(
  t=("Un modèle sous pression", "Ein Modell unter Druck"),
  subs=[
    (("Des finances à redresser", "Ein Budget in Schieflage"),
     ["En juillet 2025, l'Union européenne ouvre une procédure pour <strong>déficit excessif</strong> contre l'Autriche. Fin 2026, les instituts économiques WIFO et IHS tablent encore sur un déficit de 4 % du PIB et une croissance inférieure à 1 %. La coalition doit économiser tout en relançant une économie industrielle liée à l'Allemagne, qui peine elle aussi.",
      "Im Juli 2025 eröffnet die EU ein Verfahren wegen <strong>übermäßigen Defizits</strong>. Ende 2026 rechnen die Institute WIFO und IHS weiterhin mit 4 Prozent Defizit und weniger als 1 Prozent Wachstum. Die Koalition muss sparen und zugleich eine Industrie stützen, die eng mit dem ebenfalls schwächelnden Deutschland verflochten ist."]),
    (("Des réformes malgré tout", "Trotzdem Reformen"),
     ["Le gouvernement avance par compromis. Le 9 décembre 2026, le Nationalrat vote la réforme du <strong>service militaire</strong>, approuvée aussi par le FPÖ : les six mois de base sont suivis d'une période obligatoire en uniforme. La coalition met aussi en avant la réforme de l'aide sociale. L'opposition juge ces résultats trop maigres face à la hausse des prix.",
      "Die Regierung kommt in Kompromissen voran. Am 9. Dezember 2026 beschließt der Nationalrat mit Stimmen der FPÖ die Reform des <strong>Wehrdienstes</strong>: Auf sechs Monate Grunddienst folgt ein verpflichtender Zeitraum als Zeitsoldat. Auch die Sozialhilfereform nennt die Koalition als Erfolg, der Opposition reicht das nicht."]),
    (("La pression des sondages", "Der Druck der Umfragen"),
     ["En décembre 2026, un institut crédite le FPÖ de <strong>38 %</strong>, loin devant tous les autres : la coalition n'aurait plus de majorité si l'on votait aujourd'hui. Les prochaines législatives sont prévues en 2029. Cette menace pousse les partenaires à rester unis, mais aussi à durcir leur ligne, notamment sur l'immigration.",
      "Im Dezember 2026 sieht ein Institut die FPÖ bei <strong>38 Prozent</strong>, weit vor allen anderen: Bei einer Wahl hätte die Koalition keine Mehrheit. Die nächste Nationalratswahl steht 2029 an. Dieser Druck hält die Partner zusammen, verschärft aber auch ihren Kurs, besonders bei der Zuwanderung."]),
  ],
  side=[
    ('lignes', ('Croissance attendue', 'Erwartetes Wachstum'),
       [(('2027 (WIFO)', '2027 (WIFO)'), ('1,4 %', '1,4 %'), 100, '#1d6b5f'),
        (('2027 (IHS)', '2027 (IHS)'), ('1,0 %', '1,0 %'), 71, '#2f5f8f'),
        (('2028 (WIFO)', '2028 (WIFO)'), ('1,3 %', '1,3 %'), 93, '#1d6b5f')],
       ('17 décembre 2026', '17. Dezember 2026')),
    ('fig', IM + 'at-parlement.webp', ("Le Parlement autrichien vu de face", "Das österreichische Parlament von vorn"),
       ("Le Parlement, sur le Ring : c'est là que la coalition doit réunir ses majorités.", "Das Parlament am Ring: Hier muss die Koalition ihre Mehrheiten finden.")),
  ],
  ret=("Budget, croissance faible et extrême droite : le compromis autrichien est mis à l'épreuve.",
       "Budget, schwaches Wachstum, starke Rechte: Der österreichische Konsens wird geprüft."),
),
]

MOTS = [('die Bundesverfassung', 'la Constitution fédérale'), ('das Bundesland', 'le Land, la région fédérée'),
        ('der Nationalrat', 'le Conseil national (chambre basse)'), ('der Bundeskanzler', 'le chancelier fédéral'),
        ('die Koalition', 'la coalition'), ('das Misstrauensvotum', 'la motion de censure'),
        ('die Sozialpartnerschaft', 'le partenariat social'), ('der Kollektivvertrag', 'la convention collective'),
        ('die Arbeiterkammer', 'la Chambre du travail'), ('das Budgetdefizit', 'le déficit budgétaire')]

ARTICLE = dict(href='../../../../actualites/de/articles/stocker-coalition.html',
  img=A + 'stocker-coalition.webp',
  alt=("Image de l'article sur la coalition Stocker", "Bild zum Artikel über die Koalition Stocker"),
  meta=("Autriche · Avril 2026", "Österreich · April 2026"),
  titre=("La coalition Stocker sous pression", "Die Koalition Stocker unter Druck"),
  resume=("Un an après la <strong>coalition à trois</strong>, le gouvernement tient mais le FPÖ domine les sondages.",
          "Ein Jahr <strong>Dreierkoalition</strong>: Die Regierung hält, doch die FPÖ führt in den Umfragen."))

SOURCES = [
  (("9 décembre 2026", "9. Dezember 2026"), 'Parlament', '#fbe9ea', '#9b1c2e',
   ("Le vote de la réforme du service militaire (en allemand).", "Der Beschluss zur Wehrdienstreform."),
   'https://www.parlament.gv.at/aktuelles/pk/jahr_2026/pk1211', ("Parlement autrichien : ouvrir la source", "Parlament: Quelle öffnen")),
  (("17 décembre 2026", "17. Dezember 2026"), 'ORF', '#e3eefb', '#1d4fa0',
   ("Les prévisions économiques du WIFO et de l'IHS (en allemand).", "Die Konjunkturprognose von WIFO und IHS."),
   'https://orf.at/stories/3451289/', ("ORF : ouvrir la source", "ORF: Quelle öffnen")),
  (("2026", "2026"), 'Sozialministerium', '#dff1ee', '#0b6158',
   ("Le salaire minimum en Autriche, fixé par les conventions (en allemand).", "Mindestlohn per Kollektivvertrag in Österreich."),
   'https://www.sozialministerium.gv.at/Themen/Arbeit/Arbeitsrecht/Entlohnung/Mindestlohn-in-OE.html', ("Ministère des Affaires sociales : ouvrir la source", "Sozialministerium: Quelle öffnen")),
]
