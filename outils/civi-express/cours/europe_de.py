"""Cours complet « L'Allemagne dans l'Union européenne » (fiche 22 de l'Allemagne), contenu bilingue (fr, de).

Construit par `python3 outils/civi-express/cours/bati.py europe_de`. Base : ancien chapitre civi-de-13 (historique git), articles du
site (sommet budgétaire du 26 novembre 2026, Hongrie, Ukraine) et recherches du 25 décembre 2026 (IW Köln : solde net 2025 ; report du
sommet à janvier 2027 ; Mercosur). Ne reprend ni le couple franco-allemand (21), ni Karlsruhe (09), ni la crise de l'euro (05, 20).
"""
IM = 'images/'
A = '../../../../actualites/de/images/'
H = '../../../../premiere_annee/hgg/'

META = dict(fichier='l-allemagne-dans-l-union-europeenne', langue='allemand', dossier='allemagne', fil=('Allemagne', "L'UE"),
  titre=("L'Allemagne dans l'Union européenne · Civilisation germanophone", "Deutschland in der EU · Landeskunde"),
  og="L'Allemagne dans l'Union européenne", photo=H + 'chapitre-12/images/parlement-europeen.webp', pays='Allemagne', accent='#1f4fb0', gauche=3,
  desc=("Cours complet sur l'Allemagne dans l'Union européenne : choix fondateur, marché et monnaie, premier contributeur net, bataille "
        "du budget 2028-2034, Ukraine et commerce, avec 10 mots pour ta copie."))

HERO = dict(h1size=46,
  kick=('Civilisation germanophone · Allemagne · Fiche 22', 'Landeskunde · Deutschland · Blatt 22'),
  h1=("L'Allemagne dans<br>l'Union européenne", 'Deutschland in der<br>Europäischen Union'),
  chapo=("Pour l'Allemagne, l'Europe est d'abord un retour parmi les nations après 1945, puis son principal <strong>marché</strong>. Premier pays de l'Union par la population et premier contributeur net, elle pèse sur toutes les décisions. Elle doit pourtant composer avec vingt-six partenaires, comme le montre la bataille du <strong>budget</strong> 2028-2034.",
         "Für Deutschland ist Europa zuerst die Rückkehr in die Völkergemeinschaft nach 1945 und dann der wichtigste <strong>Markt</strong>. Als bevölkerungsreichstes Land und größter Nettozahler prägt es alle Entscheidungen. Doch es muss mit 26 Partnern auskommen, wie der Streit um den <strong>Haushalt</strong> 2028 bis 2034 zeigt."),
  quote=("« Servir la paix du monde en qualité de membre égal en droits dans une Europe <span style=\"white-space: nowrap\">unie. »</span>",
         "„Als gleichberechtigtes Glied in einem vereinten Europa dem Frieden der Welt <span style=\"white-space: nowrap\">zu dienen.“</span>"),
  qsrc=("Préambule de la Loi fondamentale, 1949", "Präambel des Grundgesetzes, 1949"),
  img=H + 'chapitre-12/images/parlement-europeen.webp',
  alt=("L'hémicycle du Parlement européen", "Der Plenarsaal des Europäischen Parlaments"),
  cap=("L'hémicycle du Parlement européen : l'Allemagne y compte le plus grand nombre de sièges.", "Der Plenarsaal des Europäischen Parlaments: Deutschland hat hier die meisten Sitze."),
  ess=(("L'essentiel en 3 idées", 'Das Wichtigste in 3 Punkten'), [
    (("Un choix fondateur", "Eine Grundentscheidung"), ("Membre fondateur, l'Europe est inscrite dans la Constitution.", "Gründungsmitglied, mit Europa im Grundgesetz.")),
    (("Un poids considérable", "Ein großes Gewicht"), ("Marché, monnaie, budget : Berlin compte partout.", "Markt, Währung, Haushalt: Berlin zählt überall.")),
    (("Des batailles à venir", "Neue Kämpfe"), ("Budget, Ukraine et commerce divisent les Vingt-Sept.", "Haushalt, Ukraine und Handel spalten die 27.")),
  ]),
)

CHAPS = [
dict(
  t=("L'Europe, choix fondateur", "Europa als Grundentscheidung"),
  subs=[
    (("Retrouver sa place", "Zurück in die Gemeinschaft"),
     ["En 1945, l'Allemagne est vaincue, occupée et discréditée par les crimes nazis. Pour la nouvelle République fédérale, s'intégrer à des institutions communes est le moyen de <strong>retrouver la confiance</strong> et une souveraineté. Elle fonde avec cinq pays la CECA puis, en 1957, la Communauté économique européenne, dont un Allemand, Walter Hallstein, préside la première Commission.",
      "1945 ist Deutschland besiegt, besetzt und durch die NS-Verbrechen diskreditiert. Für die junge Bundesrepublik ist die Einbindung in gemeinsame Institutionen der Weg, <strong>Vertrauen</strong> und Souveränität zurückzugewinnen. Sie gründet mit fünf Ländern die Montanunion und 1957 die EWG, deren erste Kommission ein Deutscher, Walter Hallstein, leitet."]),
    (("L'Europe dans la Constitution", "Europa im Grundgesetz"),
     ["La Loi fondamentale se veut ouverte à l'Europe, et depuis 1992 son <strong>article 23</strong> autorise le transfert de compétences à l'Union. Il fixe aussi des limites : la démocratie et le fédéralisme doivent être respectés, et le Bundestag comme le Bundesrat ont le droit d'être informés et de prendre position. La politique européenne allemande se construit donc à plusieurs.",
      "Das Grundgesetz ist europaoffen, und seit 1992 erlaubt <strong>Artikel 23</strong>, Hoheitsrechte an die Union zu übertragen. Er setzt auch Grenzen: Demokratie und Föderalismus müssen gewahrt bleiben, und Bundestag wie Bundesrat werden unterrichtet und dürfen Stellung nehmen. Deutsche Europapolitik entsteht also stets im Zusammenspiel vieler verschiedener Akteure."]),
    (("La réunification agrandit l'Europe", "Die Einheit erweitert Europa"),
     ["En 1990, l'ancienne Allemagne de l'Est entre dans la Communauté sans nouveau traité d'adhésion. Ses voisins redoutent une Allemagne trop forte ; Kohl répond en liant l'unité à l'approfondissement de l'Europe, avec le traité de <strong>Maastricht</strong> et la monnaie commune. Unification allemande et unification européenne avancent alors ensemble.",
      "1990 wird die frühere DDR ohne neuen Beitrittsvertrag Teil der Gemeinschaft. Die Nachbarn fürchten ein zu mächtiges Deutschland; Kohl antwortet, indem er die Einheit mit der Vertiefung Europas verknüpft, mit dem Vertrag von <strong>Maastricht</strong> und der gemeinsamen Währung. Deutsche und europäische Einigung gehen Hand in Hand."]),
  ],
  side=[
    ('fig', H + 'chapitre-4/images/reichstag-berlin-1945.webp', ("Le Reichstag en ruines en 1945", "Der zerstörte Reichstag 1945"),
       ("Le Reichstag en ruines, 1945 : le pays part d'une position d'isolement et de ruine.", "Der Reichstag in Trümmern, 1945: Ausgangspunkt sind Isolation und Ruin.")),
    ('texte', ("Les traités, dans l'ordre", "Die Verträge der Reihe nach"),
       [("1951 : traité de Paris, la CECA.", "1951: Pariser Vertrag, die Montanunion."),
        ("1957 : traités de Rome, la CEE.", "1957: Römische Verträge, die EWG."),
        ("1992 : Maastricht, l'Union européenne.", "1992: Maastricht, die Europäische Union."),
        ("2007 : Lisbonne, une Union réformée.", "2007: Lissabon, eine reformierte Union.")],
       ("Jalons", "Meilensteine")),
  ],
  ret=("L'intégration a permis à l'Allemagne de redevenir puissante sans faire peur.",
       "Die Integration ließ Deutschland wieder stark werden, ohne Angst zu machen."),
),
dict(
  t=("Le marché et la monnaie", "Markt und Währung"),
  subs=[
    (("Le premier débouché", "Der wichtigste Absatzmarkt"),
     ["Plus de la moitié du commerce extérieur allemand se fait avec les autres pays de l'Union. Sans frontières douanières et avec des règles communes, les entreprises vendent et produisent dans un <strong>marché</strong> de quelque 450 millions de consommateurs. Voilà pourquoi la moindre barrière entre Européens est, pour l'industrie allemande, un enjeu direct.",
      "Mehr als die Hälfte des deutschen Außenhandels läuft mit den anderen EU-Staaten. Ohne Zollgrenzen und mit gemeinsamen Regeln verkaufen und produzieren die Firmen in einem <strong>Binnenmarkt</strong> mit rund 450 Millionen Menschen. Deshalb ist jede neue Hürde zwischen Europäern für die Industrie unmittelbar spürbar."]),
    (("L'euro, un choix politique", "Der Euro als politische Wahl"),
     ["Abandonner le mark, symbole de la prospérité de l'après-guerre, fut une décision politique forte, acceptée en échange d'une <strong>Banque centrale</strong> indépendante installée à Francfort. Les billets circulent depuis 2002. L'euro profite aux exportateurs, qui n'ont plus à craindre une monnaie trop chère, mais lie le pays au sort de ses partenaires.",
      "Die D-Mark, Symbol des Nachkriegswohlstands, aufzugeben, war eine starke politische Entscheidung, akzeptiert gegen eine unabhängige <strong>Zentralbank</strong> mit Sitz in Frankfurt. Seit 2002 zahlt man in diesen Ländern in Euro. Die neue Währung hilft vor allem den Exporteuren, die keine teure Währung mehr fürchten müssen, bindet das Land aber an seine Partner."]),
    (("L'élargissement vers l'Est", "Die Erweiterung nach Osten"),
     ["Située à la frontière de l'ancien bloc soviétique, l'Allemagne a été l'un des grands soutiens de l'<strong>élargissement</strong> de 2004 à dix pays, dont la Pologne et la Tchéquie. Leurs usines se sont intégrées à la chaîne industrielle allemande, dans l'automobile surtout. Stabiliser son voisinage et trouver des sous-traitants proches : les deux intérêts se sont rejoints.",
      "An der Grenze zum früheren Ostblock war Deutschland ein starker Befürworter der <strong>Osterweiterung</strong> 2004 um zehn Staaten, darunter Polen und Tschechien. Deren Werke sind Teil der deutschen Produktionsketten geworden, vor allem bei Autos. Eine stabile Nachbarschaft und nahe Zulieferer: Hier trafen sich die beiden deutschen Interessen."]),
  ],
  side=[
    ('texte', ("Les grandes étapes du marché", "Stationen des Binnenmarkts"),
       [("1968 : union douanière achevée.", "1968: Zollunion vollendet."),
        ("1986 : l'Acte unique prépare le marché.", "1986: Die Einheitliche Akte bereitet ihn vor."),
        ("1993 : le marché unique est en place.", "1993: Der Binnenmarkt ist da."),
        ("1995 : Schengen supprime les contrôles.", "1995: Schengen schafft Kontrollen ab.")],
       ("Vers un espace commun", "Zum gemeinsamen Raum")),
    ('fig', H + 'chapitre-9/images/berlaymont-bruxelles.webp', ("Le siège de la Commission européenne à Bruxelles", "Der Sitz der EU-Kommission in Brüssel"),
       ("Le Berlaymont, à Bruxelles : la Commission propose les règles du marché commun.", "Das Berlaymont in Brüssel: Die Kommission schlägt die Regeln für den Markt vor.")),
  ],
  ret=("Marché unique, euro et élargissement ont fait de l'Europe la base de l'économie allemande.",
       "Binnenmarkt, Euro und Erweiterung machen Europa zum Fundament der deutschen Wirtschaft."),
),
dict(
  t=("Le premier payeur", "Der größte Zahler"),
  subs=[
    (("Un contributeur net", "Ein Nettozahler"),
     ["L'Allemagne verse au budget européen bien davantage qu'elle n'en reçoit : elle est, en valeur, le premier <strong>contributeur net</strong>. Ce rôle de « payeur de l'Europe » nourrit un débat ancien sur le juste retour, repris par les partis eurosceptiques. Les gouvernements répondent que le pays bénéficie plus que tout autre de la stabilité du continent.",
      "Deutschland zahlt weit mehr in den EU-Haushalt ein, als es zurückbekommt, und ist in absoluten Zahlen der größte <strong>Nettozahler</strong>. Die Rolle des „Zahlmeisters“ nährt eine alte Debatte über den gerechten Rückfluss, die EU-skeptische Parteien aufgreifen. Die Regierungen halten dagegen: Kein Land profitiere so sehr von der Stabilität."]),
    (("Ce que le pays en retire", "Was das Land davon hat"),
     ["Le solde net ne dit pas tout : il ignore l'accès au <strong>marché</strong>, la sécurité juridique pour les entreprises ou le poids diplomatique que donne l'Union. Les économistes rappellent donc que ce calcul comptable ne mesure pas les gains de l'intégration. Il reste cependant un argument fort dans les négociations et auprès de l'opinion.",
      "Der Nettosaldo sagt nicht alles: Er ignoriert den Zugang zum <strong>Binnenmarkt</strong>, die Rechtssicherheit für Firmen und das diplomatische Gewicht durch die Union. Ökonomen betonen deshalb, dass diese Rechnung den Nutzen der Integration nicht misst. Dennoch bleibt sie ein starkes Argument in Verhandlungen und bei der Öffentlichkeit."]),
    (("Un poids dans les institutions", "Gewicht in den Institutionen"),
     ["La population compte dans les votes : au Conseil, une décision à la majorité qualifiée doit réunir une large part des habitants, et le Parlement européen réserve à l'Allemagne le plus de sièges. Une Allemande, Ursula <strong>von der Leyen</strong>, préside la Commission depuis 2019. Ce poids ne suffit pas pour décider seul : sans alliés, Berlin est mis en minorité.",
      "Die Einwohnerzahl zählt: Im Rat braucht die qualifizierte Mehrheit einen großen Teil der Bevölkerung, und im Europaparlament hat Deutschland die meisten Sitze. Mit Ursula <strong>von der Leyen</strong> leitet seit 2019 eine Deutsche die Kommission. Allein entscheiden kann Berlin trotzdem nicht: Ohne Verbündete wird es überstimmt."]),
  ],
  side=[
    ('lignes', ("Solde net par habitant, 2025", "Nettobeitrag pro Kopf 2025"),
       [(("Allemagne", "Deutschland"), "178 €", 100, '#1f4fb0'), (("France", "Frankreich"), "78 €", 44, '#6c8fd8'), (("Italie", "Italien"), "55 €", 31, '#6c8fd8'), (("Espagne", "Spanien"), "21 €", 12, '#6c8fd8')],
       ("IW Köln", "IW Köln")),
    ('texte', ("En chiffres", "In Zahlen"),
       [("96 sièges au Parlement européen, le maximum prévu.", "96 Sitze im Europaparlament, das Maximum."),
        ("14,9 milliards d'euros : le solde net de 2025.", "14,9 Milliarden Euro: Nettosaldo 2025."),
        ("Environ 83 millions d'habitants.", "Rund 83 Millionen Einwohner.")],
       ("Repères", "Eckdaten")),
  ],
  ret=("Le plus gros contributeur pèse beaucoup, mais ne gouverne jamais seul.",
       "Der größte Zahler hat viel Gewicht, regiert aber nie allein."),
),
dict(
  t=("La bataille du budget 2028-2034", "Der Kampf um den Haushalt 2028 bis 2034"),
  subs=[
    (("Un budget jugé trop gros", "Ein zu großer Etat"),
     ["La Commission a proposé en 2025 un budget sur sept ans d'environ <strong>2 000 milliards</strong> d'euros. Le 26 novembre 2026, au sommet de Bruxelles, Friedrich Merz a jugé le compromis du président du Conseil européen, António Costa, impropre à conclure : même réduit, le volume reste trop élevé à ses yeux, alors que les budgets nationaux sont sous pression.",
      "Die Kommission hat 2025 für sieben Jahre rund <strong>zwei Billionen</strong> Euro vorgeschlagen. Am 26. November 2026 nennt Friedrich Merz beim Gipfel den Kompromiss von Ratspräsident António Costa ungeeignet für einen Abschluss: Auch gekürzt sei das Volumen zu hoch, während die nationalen Haushalte unter Druck stehen."]),
    (("Pas de dette commune", "Keine gemeinsamen Schulden"),
     ["Berlin refuse de financer le budget par un nouvel emprunt commun et exige que les <strong>Vingt-Sept</strong> contribuent tous à l'aide à l'Ukraine. En face, les « amis de la cohésion » défendent les fonds des régions et les aides agricoles. Cette opposition entre contributeurs nets et bénéficiaires structure toute négociation budgétaire européenne.",
      "Berlin lehnt eine Finanzierung durch neue gemeinsame Schulden ab und verlangt, dass alle <strong>27</strong> die Ukraine-Hilfe mittragen. Die „Freunde der Kohäsion“ verteidigen dagegen die Mittel für Regionen und Landwirtschaft. Dieser Gegensatz zwischen Nettozahlern und Empfängern prägt jede europäische Haushaltsverhandlung."]),
    (("Une décision reportée à 2027", "Entscheidung vertagt auf 2027"),
     ["Le sommet de décembre devait trancher : il a été repoussé à la seconde quinzaine de janvier 2027, le temps que l'Espagne se dote d'un gouvernement. Il faudra l'<strong>unanimité</strong> des États, puis l'accord du Parlement européen, qui réclame un budget plus important. Les Vingt-Sept veulent conclure avant que le budget actuel expire fin 2027.",
      "Der Gipfel im Dezember sollte entscheiden: Er wurde auf die zweite Januarhälfte 2027 vertagt, bis Spanien eine Regierung hat. Nötig sind <strong>Einstimmigkeit</strong> und dann die Zustimmung des Europaparlaments, das mehr Geld fordert. Die 27 wollen abschließen, bevor der jetzige Haushalt Ende 2027 ausläuft."]),
  ],
  side=[
    ('fig', A + 'allemagne-sommet-ue-budget-merz-costa-2026.webp', ("Emmanuel Macron et Friedrich Merz à Bruxelles", "Emmanuel Macron und Friedrich Merz in Brüssel"),
       ("Bruxelles, sommet de novembre 2026 : Merz en discussion avec Macron, qui refuse un accord déséquilibré.", "Brüssel, Gipfel im November 2026: Merz im Gespräch mit Macron, der ein unausgewogenes Abkommen ablehnt.")),
    ('texte', ("Les deux camps", "Die zwei Lager"),
       [("Sept « économes » : Allemagne, Autriche, Belgique, Danemark, Finlande, Pays-Bas, Suède.", "Sieben Sparsame: Deutschland, Österreich, Belgien, Dänemark, Finnland, Niederlande, Schweden."),
        ("Dix-sept « amis de la cohésion », dont l'Italie, la Pologne et l'Espagne.", "17 Freunde der Kohäsion, darunter Italien, Polen und Spanien.")],
       ("Novembre 2026", "November 2026")),
  ],
  ret=("Le budget montre les limites du poids allemand : il faut convaincre les Vingt-Sept.",
       "Der Haushalt zeigt die Grenzen des deutschen Gewichts: Alle 27 müssen überzeugt werden."),
),
dict(
  t=("L'Est et le monde", "Der Osten und die Welt"),
  subs=[
    (("L'Ukraine, dossier majeur", "Die Ukraine als Großthema"),
     ["Berlin soutient fortement Kyiv et un prêt européen de 90 milliards a été décidé en décembre 2025. La Commission propose jusqu'à 45 milliards de plus pour 2027. En mai 2026, Merz a aussi avancé l'idée d'un statut de <strong>membre associé</strong> pour l'Ukraine, étape avant l'adhésion, qui reste soumise à l'unanimité et suscite des réticences.",
      "Berlin unterstützt Kiew stark; im Dezember 2025 wurde ein EU-Darlehen über 90 Milliarden beschlossen. Die Kommission schlägt für 2027 bis zu 45 Milliarden mehr vor. Im Mai 2026 regte Merz zudem eine <strong>assoziierte Mitgliedschaft</strong> als Zwischenschritt an; der Beitritt braucht Einstimmigkeit und stößt auf Vorbehalte."]),
    (("La Hongrie de Magyar", "Ungarn unter Magyar"),
     ["Pendant des années, la Hongrie de Viktor Orbán a bloqué de nombreuses décisions. La victoire de Péter <strong>Magyar</strong> en avril 2026 a ouvert un « nouveau départ » entre Budapest et Berlin. Il refuse toutefois de lier le budget européen à l'aide à l'Ukraine : un partenaire plus proche n'est pas pour autant un allié sur tout.",
      "Jahrelang blockierte Viktor Orbáns Ungarn viele Entscheidungen. Der Wahlsieg von Péter <strong>Magyar</strong> im April 2026 öffnet einen „Neustart“ zwischen Budapest und Berlin. Er will den EU-Haushalt aber nicht an die Ukraine-Hilfe knüpfen: Ein nähergerückter Partner ist noch lange kein Verbündeter in allem."]),
    (("Le commerce avec le monde", "Handel mit der Welt"),
     ["Face aux droits de douane américains et à la concurrence chinoise, Berlin pousse l'Union à signer des accords commerciaux. L'accord avec le <strong>Mercosur</strong> s'applique à titre provisoire depuis le 1er mai 2026, et Merz a proposé en Asie un accord entre l'Union et le partenariat transpacifique. La politique commerciale reste toutefois une compétence européenne.",
      "Angesichts amerikanischer Zölle und chinesischer Konkurrenz drängt Berlin die Union zu Handelsabkommen. Das <strong>Mercosur</strong>-Abkommen gilt seit dem 1. Mai 2026 vorläufig, und in Asien schlug Merz ein Abkommen der Union mit dem transpazifischen Partnerschaftsabkommen vor. Handelspolitik bleibt aber Sache der EU."]),
  ],
  side=[
    ('fig', A + 'allemagne-hongrie-magyar-merz-berlin-2026.webp', ("Péter Magyar et Friedrich Merz devant la chancellerie", "Péter Magyar und Friedrich Merz vor dem Kanzleramt"),
       ("Berlin, 2026 : Péter Magyar est accueilli avec les honneurs par Friedrich Merz à la chancellerie.", "Berlin 2026: Friedrich Merz empfängt Péter Magyar mit militärischen Ehren am Kanzleramt.")),
    ('texte', ("Qui décide ?", "Wer entscheidet?"),
       [("Commerce : l'Union négocie au nom de tous.", "Handel: Die Union verhandelt für alle."),
        ("Budget : unanimité des États, puis Parlement.", "Haushalt: Einstimmigkeit, dann Parlament."),
        ("Élargissement : accord de chaque État.", "Beitritt: Zustimmung jedes Staates.")],
       ("Compétences", "Zuständigkeiten")),
  ],
  ret=("Sur l'Est comme sur le commerce, Berlin propose mais doit obtenir l'accord des autres.",
       "Ob Osten oder Handel: Berlin schlägt vor, braucht aber die Zustimmung der anderen."),
),
dict(
  t=("Meneur ou partenaire ?", "Führungsmacht oder Partner?"),
  subs=[
    (("Un « hégémon réticent »", "Ein „zögernder Hegemon“"),
     ["On décrit souvent l'Allemagne comme un <strong>hégémon réticent</strong> : sa taille la place au centre, mais son histoire et sa culture du consensus l'empêchent de commander. Elle préfère les règles et les coalitions à la démonstration de force. Certains partenaires lui reprochent cette prudence, d'autres redoutent au contraire qu'elle prenne beaucoup trop de place.",
      "Deutschland gilt oft als <strong>zögernder Hegemon</strong>: Seine Größe rückt es ins Zentrum, doch Geschichte und Konsenskultur hindern es am Kommandieren. Es setzt lieber auf Regeln und Bündnisse als auf Machtdemonstration. Manche Partner werfen ihm das vor, andere fürchten dagegen, dass es zu viel Raum einnimmt."]),
    (("Des réformes à imposer", "Reformen durchsetzen"),
     ["Sous Merz, Berlin réclame une Union plus <strong>compétitive</strong> : moins de bureaucratie, un marché des capitaux, une énergie moins chère. Le rapport de Mario Draghi, en 2024, a relancé ce débat en alertant sur le retard européen face aux États-Unis et à la Chine. Reste à savoir qui paiera les investissements nécessaires, et avec quel argent.",
      "Unter Merz verlangt Berlin eine wettbewerbsfähigere Union: weniger <strong>Bürokratie</strong>, einen Kapitalmarkt, billigere Energie. Der Draghi-Bericht von 2024 hat die Debatte neu entfacht, indem er vor dem Rückstand gegenüber den USA und China warnte. Offen bleibt freilich, wer die dafür nötigen Investitionen am Ende bezahlen soll."]),
    (("Ce qu'il faut retenir", "Was man mitnehmen sollte"),
     ["L'Europe reste pour l'Allemagne à la fois un marché, une protection et un cadre politique. Elle y pèse beaucoup, mais chaque décision se négocie. Dans une copie, on peut montrer ce paradoxe : la puissance économique ne devient <strong>influence</strong> que si Berlin accepte des compromis, sur la dette comme sur le commerce.",
      "Europa bleibt für Deutschland Markt, Schutz und politischer Rahmen zugleich. Das Land hat dort viel Gewicht, doch jede Entscheidung muss ausgehandelt werden. Im Aufsatz lässt sich dieses Paradox zeigen: Wirtschaftsmacht wird erst dann zu <strong>Einfluss</strong>, wenn Berlin Kompromisse eingeht, bei Schulden wie beim Handel."]),
  ],
  side=[
    ('fig', A + 'merz-annule-onu.webp', ("Friedrich Merz devant l'aigle fédéral", "Friedrich Merz vor dem Bundesadler"),
       ("Friedrich Merz devant l'aigle fédéral : son gouvernement veut un rôle plus affirmé en Europe.", "Friedrich Merz vor dem Bundesadler: Seine Regierung will in Europa stärker führen.")),
    ('texte', ("Quatre chanceliers, quatre priorités", "Vier Kanzler, vier Akzente"),
       [("Adenauer : l'ancrage à l'Ouest.", "Adenauer: die Westbindung."),
        ("Kohl : l'euro et l'unité.", "Kohl: Euro und Einheit."),
        ("Merkel : sauver la zone euro.", "Merkel: die Rettung der Eurozone."),
        ("Merz : une Europe plus forte et moins chère.", "Merz: ein stärkeres, sparsameres Europa.")],
       ("En une ligne", "In einer Zeile")),
  ],
  ret=("Puissante mais prudente, l'Allemagne ne peut mener qu'avec les autres.",
       "Mächtig, aber vorsichtig: Deutschland kann nur gemeinsam mit anderen führen."),
),
]

MOTS = [('die Europäische Union', "l'Union européenne"), ('der Binnenmarkt', 'le marché intérieur'),
        ('die Osterweiterung', "l'élargissement à l'Est"), ('der Nettozahler', 'le contributeur net'),
        ('der Haushalt', 'le budget'), ('die Einstimmigkeit', "l'unanimité"),
        ('die Gemeinschaftsschulden', 'la dette commune'), ('der Beitritt', "l'adhésion"),
        ('das Handelsabkommen', "l'accord commercial"), ('die Führungsmacht', 'la puissance dirigeante')]

ARTICLE = dict(href='../../../../actualites/de/articles/allemagne-sommet-ue-budget-merz-costa-2026.html',
  img=A + 'allemagne-sommet-ue-budget-merz-costa-2026.webp',
  alt=("Image de l'article sur le sommet budgétaire", "Bild zum Artikel über den Haushaltsgipfel"),
  meta=("Allemagne · Novembre 2026", "Deutschland · November 2026"),
  titre=("Merz rejette le compromis de Costa sur le budget", "Merz lehnt Costas Haushaltskompromiss ab"),
  resume=("Au sommet de Bruxelles, Berlin juge le <strong>budget</strong> 2028-2034 encore trop élevé.",
          "Beim Gipfel hält Berlin den <strong>Haushalt</strong> 2028 bis 2034 für zu groß."))

SOURCES = [
  (("2026", "2026"), 'IW Köln', '#e3eefb', '#1d4fa0',
   ("La position nette de chaque État dans le budget européen en 2025 (en allemand).", "Die Nettopositionen im EU-Haushalt 2025."),
   'https://www.iwkoeln.de/studien/berthold-busch-bjoern-kauder-samina-sultan-eu-haushalt-2025-die-nettopositionen-der-mitgliedstaaten.html', ("IW Köln : ouvrir la source", "IW Köln: Quelle öffnen")),
  (("Décembre 2026", "Dezember 2026"), 'agrarwelt.com', '#fbe9ea', '#a3232a',
   ("Le sommet budgétaire repoussé à 2027 (en allemand).", "Der Haushaltsgipfel wird auf 2027 verschoben."),
   'https://www.agrarwelt.com/eu-haushaltsgipfel-verschoben-gap-2028-geraet-unter-zeitdruck/', ("agrarwelt.com : ouvrir la source", "agrarwelt.com: Quelle öffnen")),
  (("30 avril 2026", "30. April 2026"), 'Commission européenne', '#dff1ee', '#0b6158',
   ("L'application provisoire de l'accord avec le Mercosur (en anglais).", "Die vorläufige Anwendung des Mercosur-Abkommens (auf Englisch)."),
   'https://policy.trade.ec.europa.eu/news/eu-mercosur-interim-trade-agreement-starts-provisionally-apply-2026-04-30_en', ("Commission : ouvrir la source", "EU-Kommission: Quelle öffnen")),
]
