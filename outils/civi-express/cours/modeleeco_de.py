"""Cours complet « Le modèle économique allemand » (fiche 17 de l'Allemagne), contenu bilingue (fr, de).

Construit par `python3 outils/civi-express/cours/bati.py modeleeco_de`. Base : ancien chapitre civi-de-7 (historique git),
articles du site (Invest in Germany, projection d'automne) et recherches de décembre 2026 (Destatis : commerce extérieur 2025 ;
Bundesbank : prévision de décembre 2026).
"""
IM = 'images/'
A = '../../../../actualites/de/images/'
H = '../../../../premiere_annee/hgg/chapitre-2/images/'

META = dict(fichier='le-modele-economique-allemand', langue='allemand', dossier='allemagne', fil=('Allemagne', 'Le modèle économique'),
  titre=("Le modèle économique allemand · Civilisation germanophone", "Das deutsche Wirtschaftsmodell · Landeskunde"),
  og="Le modèle économique allemand", photo=A + 'previsions-economiques-relevees.webp', pays='Allemagne', accent='#6b5b0f', gauche=3,
  desc=("Cours complet sur l'économie allemande : économie sociale de marché, partenariat social, Mittelstand, exportations, chocs des "
        "années 2020 et relance, avec 10 mots pour ta copie."))

HERO = dict(h1size=46,
  kick=('Civilisation germanophone · Allemagne · Fiche 17', 'Landeskunde · Deutschland · Blatt 17'),
  h1=('Le modèle<br>économique allemand', 'Das deutsche<br>Wirtschaftsmodell'),
  chapo=("Longtemps admirée pour son <strong>industrie exportatrice</strong>, son <strong>Mittelstand</strong> et son dialogue social, l'Allemagne doute. La fin du gaz russe, la concurrence chinoise et les droits de douane américains ont brisé ses certitudes. Le modèle est-il usé, ou seulement en train de <strong>se transformer</strong> ?",
         "Lange bewundert für <strong>Exportindustrie</strong>, <strong>Mittelstand</strong> und Sozialpartnerschaft, zweifelt Deutschland heute an sich. Das Ende des russischen Gases, die Konkurrenz aus China und die US-Zölle haben Gewissheiten zerstört. Ist das Modell verbraucht oder nur im <strong>Wandel</strong>?"),
  quote=("« La prospérité <span style=\"white-space: nowrap\">pour tous. »</span>",
         "„Wohlstand <span style=\"white-space: nowrap\">für alle.“</span>"),
  qsrc=("Ludwig Erhard, titre de son livre de 1957", "Ludwig Erhard, Titel seines Buches von 1957"),
  img=A + 'previsions-economiques-relevees.webp',
  alt=("Les tours du quartier des affaires de Francfort au crépuscule", "Die Türme des Frankfurter Bankenviertels in der Dämmerung"),
  cap=("Francfort, place financière et siège de la Banque centrale européenne.", "Frankfurt, Finanzplatz und Sitz der Europäischen Zentralbank."),
  ess=(("L'essentiel en 3 idées", 'Das Wichtigste in 3 Punkten'), [
    (("Un marché encadré", "Markt mit Regeln"), ("La concurrence, plus la protection sociale et le dialogue.", "Wettbewerb, soziale Absicherung und Dialog.")),
    (("Une industrie mondiale", "Weltweite Industrie"), ("Exportations, Mittelstand et champions cachés.", "Export, Mittelstand und heimliche Weltmarktführer.")),
    (("Un modèle bousculé", "Ein Modell unter Druck"), ("Énergie, Chine, États-Unis : il doit se réinventer.", "Energie, China, USA: Es muss sich neu erfinden.")),
  ]),
)

CHAPS = [
dict(
  t=("L'économie sociale de marché", "Die Soziale Marktwirtschaft"),
  subs=[
    (("Une troisième voie après 1945", "Ein dritter Weg nach 1945"),
     ["Après la crise de 1929 et l'économie dirigée nazie, les Allemands de l'Ouest cherchent une voie entre capitalisme sans règles et planification. Les <strong>ordolibéraux</strong> de Fribourg veulent un État qui ne dirige pas l'économie mais protège la concurrence contre les monopoles. Alfred Müller-Armack y ajoute la justice sociale : c'est l'<strong>économie sociale de marché</strong>, devenue l'identité économique de la République fédérale.",
      "Nach der Krise von 1929 und der gelenkten NS-Wirtschaft suchen die Westdeutschen einen Weg zwischen ungezügeltem Kapitalismus und Planwirtschaft. Die Freiburger <strong>Ordoliberalen</strong> wollen einen Staat, der die Wirtschaft nicht lenkt, aber den Wettbewerb gegen Monopole schützt. Alfred Müller-Armack fügt den sozialen Ausgleich hinzu: die <strong>Soziale Marktwirtschaft</strong>."]),
    (("1948, le pari d'Erhard", "1948: Erhards Wagnis"),
     ["Le 20 juin 1948, une nouvelle monnaie, la <strong>Deutsche Mark</strong>, remplace la vieille. Le même jour, Ludwig Erhard supprime l'essentiel du contrôle des prix, sans attendre l'accord des Alliés. Les marchandises réapparaissent vite dans les vitrines. Ce pari réussi fonde sa réputation ; devenu ministre de l'Économie puis chancelier, il incarne la confiance dans le marché régulé par des règles.",
      "Am 20. Juni 1948 löst die <strong>Deutsche Mark</strong> das alte Geld ab. Am selben Tag hebt Ludwig Erhard die meisten Preiskontrollen auf, ohne die Zustimmung der Alliierten abzuwarten. Bald füllen sich die Schaufenster. Das gelungene Wagnis begründet seinen Ruf; als Wirtschaftsminister und später Kanzler verkörpert er das Vertrauen in einen Markt mit Regeln."]),
    (("Le miracle économique", "Das Wirtschaftswunder"),
     ["Dans les années 1950, l'Allemagne de l'Ouest croît à un rythme exceptionnel et le chômage fond. Plusieurs ressorts se combinent : l'aide du <strong>plan Marshall</strong>, la demande mondiale, des millions de réfugiés venus renforcer la main-d'œuvre et l'ouverture européenne. Des <strong>travailleurs invités</strong> arrivent ensuite d'Italie, de Turquie ou de Yougoslavie. Ce « Wirtschaftswunder » nourrit la fierté d'une nation démunie en 1945.",
      "In den 1950er-Jahren wächst Westdeutschland außergewöhnlich schnell, die Arbeitslosigkeit schmilzt. Mehreres wirkt zusammen: der <strong>Marshallplan</strong>, die Weltnachfrage, Millionen Flüchtlinge als Arbeitskräfte und die europäische Öffnung. Später kommen <strong>Gastarbeiter</strong> aus Italien, der Türkei oder Jugoslawien. Das „Wirtschaftswunder“ nährt den Stolz eines Landes, das 1945 am Boden lag."]),
  ],
  side=[
    ('lignes', ("Chômage en Allemagne de l'Ouest", "Arbeitslosenquote Westdeutschland"),
       [(("1950", "1950"), "11,0 %", 100, '#b3282d'), (("1955", "1955"), "5,6 %", 51, '#9db4de'), (("1960", "1960"), "1,3 %", 12, '#1f4e96'), (("1965", "1965"), "0,7 %", 6, '#14213d')],
       ("Agence fédérale pour l'emploi", "Bundesagentur für Arbeit")),
    ('texte', ("Protéger la concurrence", "Wettbewerb schützen"),
       [("1957 : loi contre les ententes entre entreprises.", "1957: Gesetz gegen Wettbewerbsbeschränkungen."),
        ("1958 : ouverture de l'Office fédéral des cartels.", "1958: Das Bundeskartellamt nimmt die Arbeit auf."),
        ("1958 : la Communauté économique européenne élargit le marché.", "1958: Die EWG vergrößert den Markt.")],
       ('L\'ordre voulu par les règles', 'Ordnung durch Regeln')),
  ],
  ret=("Le modèle allemand repose sur un marché concurrentiel mais encadré par des règles et une protection sociale.",
       "Das deutsche Modell beruht auf Wettbewerb mit Regeln und sozialer Absicherung."),
),
dict(
  t=("Le partenariat social", "Die Sozialpartnerschaft"),
  subs=[
    (("Les salaires négociés sans l'État", "Löhne ohne den Staat"),
     ["La Loi fondamentale garantit l'<strong>autonomie tarifaire</strong> : syndicats et patronat fixent eux-mêmes salaires et conditions de travail, branche par branche. L'IG Metall ou ver.di pèsent lourd, et leurs accords servent souvent de référence. La grève existe, mais elle intervient après des négociations encadrées. Le partenariat social n'exclut pas le conflit : il le canalise et favorise des compromis durables.",
      "Das Grundgesetz schützt die <strong>Tarifautonomie</strong>: Gewerkschaften und Arbeitgeber legen Löhne und Arbeitsbedingungen selbst fest, Branche für Branche. IG Metall und ver.di haben großes Gewicht, ihre Abschlüsse gelten oft als Maßstab. Gestreikt wird, aber nach geregelten Verhandlungen. Sozialpartnerschaft schließt den Konflikt nicht aus, sie kanalisiert ihn und fördert Kompromisse."]),
    (("La cogestion, une singularité", "Die Mitbestimmung, eine Besonderheit"),
     ["Dans les grandes entreprises, les salariés siègent au <strong>conseil de surveillance</strong> : c'est la <strong>cogestion</strong>. Introduite dans les mines et la sidérurgie en 1951, elle est étendue en 1976 à toutes les sociétés de plus de deux mille salariés, à parts presque égales. Chaque établissement élit aussi un <strong>conseil d'entreprise</strong>. Ce système favorise le long terme, mais peut ralentir les restructurations.",
      "In großen Unternehmen sitzen Beschäftigte im <strong>Aufsichtsrat</strong>: die <strong>Mitbestimmung</strong>. 1951 in Bergbau und Stahl eingeführt, gilt sie seit 1976 für alle Kapitalgesellschaften mit mehr als 2 000 Beschäftigten, fast paritätisch. Dazu wählt jeder Betrieb einen <strong>Betriebsrat</strong>. Das stärkt das langfristige Denken, kann aber Umbauten bremsen."]),
    (("La stabilité comme réflexe", "Stabilität als Reflex"),
     ["L'hyperinflation de 1923 et le désordre d'après-guerre ont laissé une grande peur de l'<strong>inflation</strong> et de la dette. La <strong>Bundesbank</strong>, créée en 1957, devient une banque centrale très indépendante, dont le modèle inspire la Banque centrale européenne installée à Francfort. Cette culture de la stabilité explique la prudence allemande dans les débats sur l'euro et sur les finances publiques.",
      "Die Hyperinflation von 1923 und das Chaos nach dem Krieg haben eine tiefe Angst vor <strong>Inflation</strong> und Schulden hinterlassen. Die 1957 gegründete <strong>Bundesbank</strong> wird sehr unabhängig und dient als Vorbild für die Europäische Zentralbank in Frankfurt. Diese Stabilitätskultur erklärt die deutsche Vorsicht in Debatten um Euro und Staatsfinanzen."]),
  ],
  side=[
    ('fig', A + 'allemagne-igmetall-accord-metallurgie-4-3-2026.webp', ("Des responsables de l'IG Metall manifestent derrière une banderole rouge", "Verantwortliche der IG Metall hinter einem roten Transparent"),
       ("Automne 2026 : l'IG Metall manifeste pendant les négociations de la métallurgie, conclues par un accord sur les salaires.", "Herbst 2026: Die IG Metall demonstriert in der Tarifrunde Metall, die mit einem Lohnabschluss endet.")),
    ('texte', ("Le dialogue social en dates", "Sozialpartnerschaft in Daten"),
       [("1949 : loi sur les conventions collectives.", "1949: Tarifvertragsgesetz."),
        ("1952 : loi sur les conseils d'entreprise.", "1952: Betriebsverfassungsgesetz."),
        ("1967 : « action concertée » entre État, patronat et syndicats.", "1967: Konzertierte Aktion."),
        ("1995 : semaine de 35 heures dans la métallurgie de l'Ouest.", "1995: 35-Stunden-Woche in der westdeutschen Metallindustrie.")],
       ('Repères', 'Eckdaten')),
  ],
  ret=("Négociation de branche, cogestion et stabilité monétaire forment le cadre social du modèle.",
       "Flächentarif, Mitbestimmung und Geldwertstabilität bilden den sozialen Rahmen des Modells."),
),
dict(
  t=("L'industrie et le Mittelstand", "Industrie und Mittelstand"),
  subs=[
    (("Une industrie restée puissante", "Eine starke Industrie"),
     ["Contrairement au Royaume-Uni ou à la France, l'Allemagne n'a pas subi de désindustrialisation brutale : l'<strong>industrie</strong> pèse encore près d'un cinquième de la richesse. Ses piliers sont l'automobile, la <strong>construction de machines</strong>, la chimie et l'électrotechnique. Le label « Made in Germany », imposé par les Britanniques en 1887 pour signaler des produits jugés médiocres, est devenu un gage de qualité.",
      "Anders als Großbritannien oder Frankreich hat Deutschland keine brutale Deindustrialisierung erlebt: Die <strong>Industrie</strong> liefert noch fast ein Fünftel der Wertschöpfung. Ihre Säulen sind Auto, <strong>Maschinenbau</strong>, Chemie und Elektrotechnik. Das Etikett „Made in Germany“, 1887 von den Briten als Warnung vor minderwertiger Ware eingeführt, wurde zum Gütesiegel."]),
    (("Le Mittelstand, colonne vertébrale", "Der Mittelstand als Rückgrat"),
     ["Le <strong>Mittelstand</strong> désigne les petites et moyennes entreprises, souvent familiales : plus de 99 % des entreprises allemandes, réparties aussi dans les villes moyennes et les campagnes. Elles se distinguent par un horizon long, un ancrage local et une main-d'œuvre formée en alternance. Elles s'appuient sur des banques de proximité, comme les <strong>Sparkassen</strong>, qui les connaissent depuis des années.",
      "Der <strong>Mittelstand</strong> umfasst kleine und mittlere, oft familiengeführte Betriebe: über 99 Prozent aller Unternehmen, auch in Kleinstädten und auf dem Land. Sie denken langfristig, sind regional verwurzelt und bilden selbst aus. Finanziert werden sie oft von Banken vor Ort wie den <strong>Sparkassen</strong>, die sie seit Jahren kennen."]),
    (("Les « champions cachés »", "Die „Hidden Champions“"),
     ["L'économiste Hermann Simon a popularisé l'expression de <strong>champions cachés</strong> : des entreprises inconnues du grand public mais leaders mondiaux sur un marché étroit, par exemple une pièce, un instrument ou une machine très spécialisée. La recherche appliquée des instituts <strong>Fraunhofer</strong> les aide à innover. Leurs défis sont nouveaux : trouver un successeur, recruter et passer au numérique.",
      "Der Ökonom Hermann Simon prägte den Begriff <strong>Hidden Champions</strong>: kaum bekannte Firmen, die in einer engen Nische Weltmarktführer sind, mit einem Bauteil, Messgerät oder Spezialapparat. Die angewandte Forschung der <strong>Fraunhofer</strong>-Institute hilft ihnen. Neue Aufgaben sind die Nachfolge, Fachkräfte und die Digitalisierung."]),
  ],
  side=[
    ('fig', A + 'basf-crise-industrielle.webp', ("Les cheminées et les drapeaux de BASF à Ludwigshafen", "Schornsteine und BASF-Flaggen in Ludwigshafen"),
       ("BASF, à Ludwigshafen : la chimie, un pilier de l'industrie aujourd'hui fragilisé par le prix de l'énergie.", "BASF in Ludwigshafen: die Chemie, eine Säule der Industrie, heute vom Energiepreis geschwächt.")),
    ('fig', A + 'isar-aerospace-spectrum-orbite.webp', ("La trace lumineuse d'une fusée au-dessus de la mer, au crépuscule", "Die Leuchtspur einer Rakete über dem Meer in der Dämmerung"),
       ("2026 : la fusée Spectrum de la jeune entreprise munichoise Isar Aerospace atteint l'orbite, signe que l'Allemagne innove aussi hors de ses secteurs classiques.", "2026: Die Rakete Spectrum des Münchner Start-ups Isar Aerospace erreicht den Orbit, ein Zeichen für Innovation jenseits der klassischen Branchen.")),
  ],
  ret=("La force du modèle vient autant de milliers d'entreprises moyennes spécialisées que des grands groupes.",
       "Die Stärke kommt ebenso von Tausenden spezialisierten Mittelständlern wie von Konzernen."),
),
dict(
  t=("L'exportation, atout et dépendance", "Export: Stärke und Abhängigkeit"),
  subs=[
    (("Une économie tournée vers le monde", "Eine weltoffene Wirtschaft"),
     ["Les exportations représentent une très grande part de la richesse allemande, bien plus qu'en France ou aux États-Unis. Le marché unique européen, l'euro et la mondialisation ont élargi les débouchés des voitures et des machines. Cette ouverture a enrichi le pays, mais elle l'expose : quand la demande mondiale ralentit ou que les frontières se ferment, l'Allemagne est touchée en premier.",
      "Der Export macht einen sehr großen Teil der deutschen Wirtschaftsleistung aus, weit mehr als in Frankreich oder den USA. EU-Binnenmarkt, Euro und Globalisierung haben Autos und Maschinen neue Märkte geöffnet. Diese Offenheit hat das Land reich gemacht, macht es aber verwundbar: Stockt die Weltnachfrage oder schließen sich Grenzen, trifft es Deutschland zuerst."]),
    (("De « l'homme malade » au moteur", "Vom „kranken Mann“ zur Lokomotive"),
     ["Vers 2000, l'Allemagne est surnommée « l'homme malade de l'Europe » : croissance faible et chômage élevé. Le chancelier Gerhard Schröder lance en 2003 l'<strong>Agenda 2010</strong> et les lois Hartz, qui réduisent les aides et assouplissent le travail. Le chômage recule fortement et le pays redevient moteur. Le prix : plus d'emplois précaires, ce qui conduit au <strong>salaire minimum</strong> en 2015.",
      "Um 2000 gilt Deutschland als „kranker Mann Europas“: wenig Wachstum, hohe Arbeitslosigkeit. Kanzler Gerhard Schröder startet 2003 die <strong>Agenda 2010</strong> mit den Hartz-Gesetzen, die Leistungen kürzen und den Arbeitsmarkt lockern. Die Arbeitslosigkeit sinkt stark, das Land wird wieder Zugpferd. Der Preis: mehr prekäre Jobs, was 2015 zum <strong>Mindestlohn</strong> führt."]),
    (("Des excédents critiqués", "Kritik an den Überschüssen"),
     ["L'Allemagne vend au monde bien plus qu'elle n'achète : cet <strong>excédent commercial</strong> est critiqué par ses voisins, par la Commission européenne et par les États-Unis. Il traduit une industrie compétitive, mais aussi une consommation et un investissement intérieurs trop faibles. Autrement dit, le succès à l'exportation a parfois servi à repousser des réformes chez soi.",
      "Deutschland verkauft der Welt deutlich mehr, als es kauft. Dieser <strong>Handelsüberschuss</strong> wird von Nachbarn, der EU-Kommission und den USA kritisiert. Er zeigt eine starke Industrie, aber auch zu wenig Konsum und Investitionen im Inland. Anders gesagt: Der Exporterfolg hat manchmal dazu gedient, Reformen zu Hause aufzuschieben."]),
  ],
  side=[
    ('fig', H + 'port-hambourg-1890.webp', ("Le port de Hambourg vers 1890 : voiliers, vapeurs et cheminées", "Der Hamburger Hafen um 1890 mit Segelschiffen, Dampfern und Schloten"),
       ("Le port de Hambourg vers 1890 : voiliers et vapeurs rappellent que le commerce lointain est une vieille spécialité allemande, bien avant la mondialisation actuelle.", "Der Hamburger Hafen um 1890: Segler und Dampfer zeigen, dass der Fernhandel in Deutschland Tradition hat, lange vor der heutigen Globalisierung.")),
    ('lignes', ("Premiers partenaires en 2025", "Wichtigste Partner 2025"),
       [(("Chine", "China"), "251,8 Md€", 100, '#b3282d'), (("États-Unis", "USA"), "240,5 Md€", 96, '#1f4e96'), (("Pays-Bas", "Niederlande"), "209,1 Md€", 83, '#9db4de')],
       ("Destatis, exportations et importations", "Destatis, Exporte und Importe")),
  ],
  ret=("L'exportation a fait la force de l'Allemagne, mais elle l'expose aux chocs venus de l'extérieur.",
       "Der Export hat Deutschland stark gemacht, setzt es aber Schocks von außen aus."),
),
dict(
  t=("Les chocs des années 2020", "Die Schocks der 2020er-Jahre"),
  subs=[
    (("La fin du gaz russe bon marché", "Das Ende des billigen Gases"),
     ["Avant 2022, plus de la moitié du gaz importé venait de Russie, à un prix avantageux pour la chimie ou la métallurgie. L'invasion de l'Ukraine rompt ce lien : les prix flambent, des usines réduisent leur production. L'Allemagne trouve vite d'autres fournisseurs, mais l'<strong>énergie</strong> reste chère. Le chimiste BASF a fermé des installations en Allemagne tout en investissant massivement en Chine.",
      "Vor 2022 kam mehr als die Hälfte der Gasimporte aus Russland, günstig für Chemie und Metall. Der Überfall auf die Ukraine kappt diese Verbindung: Die Preise schießen hoch, Werke drosseln. Deutschland findet rasch neue Lieferanten, doch <strong>Energie</strong> bleibt teuer. Der Chemiekonzern BASF hat Anlagen in Deutschland stillgelegt und zugleich stark in China investiert."]),
    (("La Chine, de client à rival", "China: vom Kunden zum Rivalen"),
     ["Pendant vingt ans, la Chine a acheté des voitures et des machines allemandes. Elle produit désormais elles-mêmes ces biens, souvent moins chers, et concurrence l'Allemagne jusque sur ses marchés. Le déficit commercial avec elle se creuse. Berlin veut réduire les <strong>dépendances</strong> sans rompre : un équilibre difficile, car ses grands groupes restent très présents sur ce marché.",
      "Zwanzig Jahre lang kaufte China deutsche Autos und Maschinen. Heute stellt es diese selbst her, oft billiger, und konkurriert mit Deutschland sogar auf dessen Märkten. Das Handelsdefizit mit China wächst. Berlin will <strong>Abhängigkeiten</strong> verringern, ohne zu brechen, ein schwieriges Gleichgewicht, denn die großen Konzerne sind dort weiter stark vertreten."]),
    (("Le protectionnisme américain", "Der US-Protektionismus"),
     ["Avec le retour de Donald Trump, les <strong>droits de douane</strong> américains montent ; un accord de 2025 les fixe à 15 % sur la plupart des produits européens. Les exportations vers les États-Unis reculent. Après deux années de repli en 2023 et 2024, l'économie allemande stagne en 2025. La crise n'est plus seulement conjoncturelle : elle interroge les fondements mêmes du modèle.",
      "Mit Donald Trump steigen die US-<strong>Zölle</strong>; ein Abkommen von 2025 setzt sie für die meisten europäischen Waren auf 15 Prozent. Die Ausfuhren in die USA sinken. Nach zwei Jahren Rückgang 2023 und 2024 stagniert die Wirtschaft 2025. Die Krise ist nicht mehr nur konjunkturell, sie stellt die Grundlagen des Modells in Frage."]),
  ],
  side=[
    ('fig', A + 'allemagne-herbstprojektion-2026.webp', ("Des conteneurs alignés sous un portique dans un port", "Container unter einer Brücke in einem Hafen"),
       ("Un terminal à conteneurs : l'export reste le cœur de l'économie.", "Ein Containerterminal: Der Export bleibt das Herz der Wirtschaft.")),
    ('texte', ("Trois signaux d'alarme", "Drei Alarmzeichen"),
       [("2022 : les gazoducs Nord Stream sont sabotés.", "2022: Anschlag auf die Nord-Stream-Pipelines."),
        ("2023 : l'Allemagne recule, seule parmi les pays du G7.", "2023: Deutschland schrumpft als einziges G7-Land."),
        ("2024 : les États-Unis passent devant la Chine comme premier partenaire.", "2024: Die USA überholen China als wichtigsten Partner."),
        ("La protection militaire américaine n'est plus acquise.", "Der amerikanische Schutzschirm gilt nicht mehr als sicher.")],
       ('Des ruptures', 'Brüche')),
  ],
  ret=("Énergie, Chine et États-Unis : les trois conditions du succès allemand se sont retournées à la fois.",
       "Energie, China, USA: Die drei Bedingungen des Erfolgs haben sich gleichzeitig gewendet."),
),
dict(
  t=("Se réinventer", "Sich neu erfinden"),
  subs=[
    (("Investir enfin", "Endlich investieren"),
     ["Les routes, les ponts, le rail et le numérique ont été négligés. En mars 2025, le Parlement modifie la Loi fondamentale pour créer un <strong>fonds spécial de 500 milliards d'euros</strong> sur douze ans et financer la défense. C'est une rupture avec la prudence budgétaire. Reste à dépenser vite et bien : la <strong>bureaucratie</strong> et la lenteur des procédures freinent encore les chantiers.",
      "Straßen, Brücken, Bahn und Digitales wurden vernachlässigt. Im März 2025 ändert das Parlament das Grundgesetz für ein <strong>Sondervermögen von 500 Milliarden Euro</strong> über zwölf Jahre und mehr Geld für die Verteidigung. Das bricht mit der Sparsamkeit. Nun muss das Geld schnell und klug fließen: <strong>Bürokratie</strong> und lange Verfahren bremsen die Projekte."]),
    (("Attirer travailleurs et capitaux", "Fachkräfte und Kapital gewinnen"),
     ["Avec le départ à la retraite des générations nombreuses, les entreprises manquent de <strong>main-d'œuvre qualifiée</strong> : il faut former, travailler plus longtemps et recruter à l'étranger. Le gouvernement cherche aussi des investisseurs ; en octobre 2026, un sommet à Berlin a annoncé environ 230 milliards d'euros d'engagements. Les critiques rappellent qu'un engagement n'est pas encore un investissement.",
      "Mit dem Ruhestand der Babyboomer fehlen den Betrieben <strong>Fachkräfte</strong>: ausbilden, länger arbeiten, im Ausland werben. Die Regierung sucht auch Investoren; im Oktober 2026 verkündete ein Gipfel in Berlin rund 230 Milliarden Euro an Zusagen. Kritiker erinnern daran, dass eine Zusage noch keine Investition ist."]),
    (("Une reprise encore fragile", "Eine noch fragile Erholung"),
     ["En 2026, la croissance revient, portée surtout par les dépenses publiques et les exportations, mais elle reste modeste. La Bundesbank juge que le potentiel de l'économie a fortement baissé. Le modèle n'est pas mort : il garde des entreprises solides et de l'<strong>épargne</strong>. Il doit miser davantage sur les services, le numérique et l'intelligence artificielle, et moins sur le seul export.",
      "2026 kehrt das Wachstum zurück, getragen von Staatsausgaben und Export, bleibt aber bescheiden. Laut Bundesbank ist das Potenzial der Wirtschaft stark gesunken. Das Modell ist nicht tot: Es hat solide Firmen und viel <strong>Ersparnis</strong>. Es muss stärker auf Dienstleistungen, Digitales und KI setzen und weniger auf den Export allein."]),
  ],
  side=[
    ('lignes', ("Croissance prévue", "Wachstumsprognosen"),
       [(("Gouvernement, 2026", "Regierung, 2026"), "1,3 %", 100, '#1f4e96'), (("Bundesbank, 2026", "Bundesbank, 2026"), "1,0 %", 77, '#14213d'),
        (("Gouvernement, 2027", "Regierung, 2027"), "1,1 %", 85, '#9db4de'), (("Bundesbank, 2027", "Bundesbank, 2027"), "1,1 %", 85, '#6b5b0f')],
       ("Automne 2026", "Herbst 2026")),
    ('fig', A + 'allemagne-invest-in-germany-summit-2026.webp', ("Deux hommes trinquent devant un fond rouge", "Zwei Männer stoßen vor rotem Hintergrund an"),
       ("Octobre 2026 : Friedrich Merz au sommet des investisseurs à Berlin.", "Oktober 2026: Friedrich Merz beim Investorengipfel in Berlin.")),
  ],
  ret=("L'Allemagne investit à nouveau, mais elle doit réinventer un modèle que la mondialisation d'hier avait façonné.",
       "Deutschland investiert wieder, muss aber ein Modell erneuern, das die alte Globalisierung geprägt hat."),
),
]

MOTS = [('die Soziale Marktwirtschaft', "l'économie sociale de marché"), ('das Wirtschaftswunder', 'le miracle économique'),
        ('die Mitbestimmung', 'la cogestion'), ('der Tarifvertrag', 'la convention collective'),
        ('der Mittelstand', 'les PME familiales'), ('die Ausfuhr', "l'exportation"),
        ('der Handelsüberschuss', "l'excédent commercial"), ('die Zölle', 'les droits de douane'),
        ('die Wettbewerbsfähigkeit', 'la compétitivité'), ('der Fachkräftemangel', 'la pénurie de main-d\'œuvre qualifiée')]

ARTICLE = dict(href='../../../../actualites/de/articles/allemagne-invest-in-germany-summit-2026.html',
  img=A + 'allemagne-invest-in-germany-summit-2026.webp',
  alt=("Image de l'article sur le sommet des investisseurs", "Bild zum Artikel über den Investorengipfel"),
  meta=("Allemagne · Octobre 2026", "Deutschland · Oktober 2026"),
  titre=("Invest in Germany : environ 230 milliards d'engagements", "Invest in Germany: rund 230 Milliarden Euro Zusagen"),
  resume=("Berlin veut attirer les <strong>capitaux privés</strong> pour relancer une croissance portée par la dépense publique.",
          "Berlin will <strong>privates Kapital</strong> anziehen, um das staatlich getriebene Wachstum zu stützen."))

SOURCES = [
  (("18 décembre 2026", "18. Dezember 2026"), 'Bundesbank', '#e3eefb', '#1d4fa0',
   ("La prévision de la Bundesbank pour l'Allemagne (en allemand).", "Die Deutschland-Prognose der Bundesbank."),
   'https://www.bundesbank.de/de/presse/pressemitteilungen/deutschland-prognose-der-bundesbank-deutsche-wirtschaft-im-aufschwung-1019294', ("Bundesbank : ouvrir la source", "Bundesbank: Quelle öffnen")),
  (("Février 2026", "Februar 2026"), 'Destatis', '#fbe9ea', '#a3232a',
   ("La Chine redevient le premier partenaire commercial en 2025 (en allemand).", "China 2025 wieder wichtigster Handelspartner."),
   'https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/02/PD26_056_51.html', ("Destatis : ouvrir la source", "Destatis: Quelle öffnen")),
  (("En ligne", "Online"), 'BMWE', '#dff1ee', '#0b6158',
   ("Le ministère fédéral de l'Économie et de l'Énergie (en allemand).", "Das Bundesministerium für Wirtschaft und Energie."),
   'https://www.bundeswirtschaftsministerium.de/', ("BMWE : ouvrir la source", "BMWE: Quelle öffnen")),
]
