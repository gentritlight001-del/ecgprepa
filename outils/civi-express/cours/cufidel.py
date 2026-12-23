"""Cours complet « Fidel Castro et le régime cubain » (fiche 03 de Cuba), contenu bilingue (fr, es).

Construit par `python3 outils/civi-express/cours/bati.py cufidel`. Base : ancien chapitre civi-cuba-3 et recherches de
décembre 2026. La révolution est à la fiche 02, la répression et la dissidence à la fiche 04, Raúl à la fiche 06.
"""
IM = 'images/'

META = dict(fichier='fidel-castro-et-le-regime-cubain', langue='espagnol', dossier='Cuba', fil=('Cuba', 'Fidel Castro'),
  titre=("Fidel Castro et le régime cubain · Civilisation hispanophone", "Fidel Castro y el régimen cubano · Civilización hispánica"),
  og="Fidel Castro et le régime cubain", photo=IM + 'fidel-heros.webp', pays='Cuba', accent='#7a2f3d', gauche=3,
  desc=("Cours complet sur Fidel Castro : le parti unique, le contrôle de la société, les acquis sociaux, le rayonnement "
        "international et la succession, avec 10 mots pour ta copie."))

HERO = dict(h1size=54,
  kick=('Civilisation hispanophone · Cuba · Fiche 03', 'Civilización hispánica · Cuba · Ficha 03'),
  h1=("Fidel Castro<br>et le régime<br>cubain", 'Fidel Castro<br>y el régimen<br>cubano'),
  chapo=("Pendant près d'un demi-siècle, Fidel Castro dirige Cuba sans élections libres ni alternance. Il bâtit un <strong>État-parti</strong> qui offre école et santé gratuites, mais interdit toute opposition organisée. Figure mondiale du tiers-monde et de l'anti-impérialisme, il reste <strong>adulé</strong> par les uns et dénoncé comme dictateur par les autres.",
         "Durante casi medio siglo, Fidel Castro dirige Cuba sin elecciones libres ni alternancia. Construye un <strong>Estado-partido</strong> que ofrece escuela y sanidad gratuitas, pero prohíbe toda oposición organizada. Figura mundial del Tercer Mundo y del antiimperialismo, es <strong>idolatrado</strong> por unos y denunciado como dictador por otros."),
  quote=("« La patrie ou la mort, nous <span style=\"white-space: nowrap\">vaincrons ! »</span>",
         "«¡Patria o muerte, <span style=\"white-space: nowrap\">venceremos!».</span>"),
  qsrc=("Fidel Castro, formule finale de ses discours (traduit)", "Fidel Castro, consigna final de sus discursos"),
  img=IM + 'fidel-heros.webp', pos='50% 45%',
  alt=("Un homme en uniforme au milieu d'une foule agitant des drapeaux cubains", "Un hombre de uniforme entre una multitud que agita banderas cubanas"),
  cap=("Fidel Castro pendant un rassemblement du 1er mai, en 2005.", "Fidel Castro durante un acto del 1 de mayo, en 2005."),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [
    (("Un pouvoir personnel", "Un poder personal"), ("De 1959 à 2008, sans alternance.", "De 1959 a 2008, sin alternancia.")),
    (("Des acquis sociaux", "Logros sociales"), ("École et santé gratuites pour tous.", "Escuela y sanidad gratuitas para todos.")),
    (("Des libertés limitées", "Libertades limitadas"), ("Parti unique et presse contrôlée.", "Partido único y prensa controlada.")),
  ]),
)

CHAPS = [
dict(
  t=("Le chef de la révolution", "El jefe de la Revolución"),
  subs=[
    (("Un parcours", "Una trayectoria"),
     ["Né en <strong>1926</strong> dans une famille de planteurs, Fidel Castro étudie le droit à La Havane et s'engage en politique. Après la Moncada, la prison, l'exil et la guérilla, il devient Premier ministre en février 1959, à 32 ans. Orateur hors pair, il parle parfois plusieurs heures. En 1960, à l'ONU, il prononce l'un des plus longs discours de l'histoire de l'organisation, plus de quatre heures. Ses discours deviennent une arme politique.",
      "Nacido en <strong>1926</strong> en una familia de hacendados, Fidel Castro estudia Derecho en La Habana y entra en política. Tras el Moncada, la cárcel, el exilio y la guerrilla, se convierte en primer ministro en febrero de 1959, a los 32 años. Orador excepcional, a veces habla varias horas. En 1960, en la ONU, pronuncia uno de los discursos más largos de la historia de la organización, de más de cuatro horas."]),
    (("Tous les pouvoirs", "Todos los poderes"),
     ["Il cumule bientôt les fonctions : Premier ministre, <strong>commandant en chef</strong> des forces armées, premier secrétaire du Parti communiste depuis 1965, puis président du Conseil d'État et des ministres à partir de 1976. Aucune instance indépendante ne contrôle ses décisions. Les grandes orientations, économiques comme diplomatiques, passent par lui. On parle de « Máximo Líder », titre qui dit cette concentration. Aucun rival n'émerge durablement face à lui.",
      "Pronto acumula cargos: primer ministro, <strong>comandante en jefe</strong> de las fuerzas armadas, primer secretario del Partido Comunista desde 1965 y, desde 1976, presidente del Consejo de Estado y de ministros. Ninguna instancia independiente controla sus decisiones. Todas las grandes orientaciones, tanto económicas como diplomáticas, pasan por él. Se le llama el «Máximo Líder», un título que expresa esa concentración. Sin contrapesos."]),
    (("L'idéologie", "La ideología"),
     ["D'abord nationaliste et réformiste, la révolution se réclame du <strong>marxisme-léninisme</strong> à partir de 1961. Le discours officiel mêle Martí et Marx, la souveraineté nationale et la lutte des classes, avec les États-Unis comme ennemi principal. L'« homme nouveau » de Che Guevara, dévoué au collectif plutôt qu'à l'argent, devient un modèle enseigné à l'école. Les slogans et les images couvrent les murs. Les slogans restent visibles.",
      "Primero nacionalista y reformista, la Revolución se declara <strong>marxista-leninista</strong> a partir de 1961. El discurso oficial mezcla a Martí y a Marx, la soberanía nacional y la lucha de clases, con Estados Unidos como enemigo principal. El «hombre nuevo» del Che Guevara, entregado al colectivo antes que al dinero, se convierte en un modelo enseñado en la escuela. Consignas e imágenes cubren los muros. Siguen visibles."]),
  ],
  side=[
    ('fig', IM + 'fidel-1959.webp', ("Un homme en uniforme parle devant des micros", "Un hombre de uniforme habla ante micrófonos"),
       ("Fidel Castro à Washington, en avril 1959.", "Fidel Castro en Washington, en abril de 1959.")),
    ('fig', IM + 'fidel-onu.webp', ("Un homme en uniforme au milieu de diplomates", "Un hombre de uniforme entre diplomáticos"),
       ("À l'Assemblée générale de l'ONU, en 1960.", "En la Asamblea General de la ONU, en 1960.")),
    ('texte', ("Caudillo", "Caudillo"),
       [("Chef qui concentre le pouvoir sur sa personne", "Jefe que concentra el poder en sí")],
       ("Définition", "Definición")),
  ],
  ret=("Un seul homme incarne le parti, l'État et l'armée.",
       "Un solo hombre encarna el partido, el Estado y el ejército."),
),
dict(
  t=("Un État-parti", "Un Estado-partido"),
  subs=[
    (("La constitution de 1976", "La constitución de 1976"),
     ["Approuvée par référendum, la constitution de <strong>1976</strong> organise un État socialiste où le Parti communiste est la « force dirigeante ». Une Assemblée nationale du pouvoir populaire élit le Conseil d'État, mais les candidats sont filtrés et aucun parti d'opposition n'est autorisé. Le vote devient un acte de soutien plus qu'un choix. La Constitution de 2019 confirmera ce cadre et le caractère « irrévocable » du socialisme.",
      "Aprobada en referéndum, la constitución de <strong>1976</strong> organiza un Estado socialista en el que el Partido Comunista es la «fuerza dirigente». Una Asamblea Nacional del Poder Popular elige al Consejo de Estado, pero los candidatos se filtran y no se autoriza ningún partido de oposición. Votar es más un acto de apoyo que una elección. La constitución de 2019 confirma este marco y el carácter «irrevocable» del socialismo."]),
    (("Les comités de quartier", "Los comités de barrio"),
     ["Créés en <strong>1960</strong>, les Comités de défense de la révolution (CDR) sont présents dans chaque pâté de maisons. Ils organisent la solidarité, les campagnes de santé, mais surveillent aussi les voisins et signalent les comportements jugés contre-révolutionnaires. Avec les organisations de femmes, de jeunes et de travailleurs, ils encadrent la société. L'adhésion, quasi obligatoire en pratique, pèse sur l'emploi et les études.",
      "Creados en <strong>1960</strong>, los Comités de Defensa de la Revolución (CDR) están presentes en cada manzana. Organizan la solidaridad y las campañas de salud, pero también vigilan a los vecinos y señalan las conductas consideradas contrarrevolucionarias. Con las organizaciones de mujeres, jóvenes y trabajadores, encuadran la sociedad. La adhesión, casi obligatoria en la práctica, pesa en el empleo y los estudios."]),
    (("Une information contrôlée", "Una información controlada"),
     ["La presse, la radio et la télévision appartiennent à l'État, et <em>Granma</em>, le journal du Parti, fixe le ton. La censure touche les livres, le cinéma et les artistes ; la formule de Castro en 1961, « dans la révolution, tout ; contre la révolution, rien », trace la limite. Internet, longtemps très <strong>rare</strong>, ne devient accessible sur téléphone qu'à la fin des années 2010. Cela change la façon de s'informer.",
      "La prensa, la radio y la televisión son del Estado, y <em>Granma</em>, el diario del Partido, marca el tono. La censura alcanza a libros, cine y artistas; la fórmula de Castro en 1961, «dentro de la Revolución, todo; contra la Revolución, nada», traza el límite. Internet, durante mucho tiempo muy <strong>escaso</strong>, solo llega a los móviles a finales de la década de 2010. Eso cambia la forma de informarse."]),
  ],
  side=[
    ('fig', IM + 'fidel-congres.webp', ("Un insigne de congrès du Parti communiste avec des drapeaux", "Una insignia de congreso del Partido Comunista con banderas"),
       ("Insigne d'un congrès du Parti communiste cubain.", "Insignia de un congreso del Partido Comunista de Cuba.")),
    ('texte', ("CDR", "CDR"),
       [("Comité de défense de la révolution, à l'échelle du quartier", "Comité de Defensa de la Revolución, en cada barrio"), ("Solidarité et surveillance", "Solidaridad y vigilancia")],
       ("Définition", "Definición")),
    ('texte', ("Parti unique", "Partido único"),
       [("Seul parti autorisé, confondu avec l'État", "Único partido autorizado, confundido con el Estado")],
       ("Définition", "Definición")),
  ],
  ret=("Parti, comités et médias d'État ne laissent aucune place à l'opposition.",
       "Partido, comités y medios estatales no dejan lugar a la oposición."),
),
dict(
  t=("Les acquis sociaux", "Los logros sociales"),
  subs=[
    (("L'école pour tous", "La escuela para todos"),
     ["La scolarité est <strong>gratuite</strong> du primaire jusqu'à l'université, et Cuba forme un nombre très élevé d'enseignants et d'ingénieurs. Les résultats scolaires ont longtemps été parmi les meilleurs d'Amérique latine selon les évaluations régionales. Le régime en fait sa vitrine. Aujourd'hui, la pénurie de professeurs, de matériel et les bas salaires fragilisent ce système, qui se dégrade depuis plusieurs années. Le bilan est nuancé.",
      "La enseñanza es <strong>gratuita</strong> hasta la universidad, y Cuba forma un número muy alto de docentes e ingenieros. Los resultados escolares fueron durante mucho tiempo de los mejores de América Latina según las evaluaciones regionales. El régimen lo convierte en su escaparate. Hoy, la falta de profesores y material y los bajos sueldos debilitan este sistema, que se deteriora desde hace varios años."]),
    (("La santé universelle", "La sanidad universal"),
     ["Un réseau de médecins de famille couvre tout le pays, avec un des taux de médecins par habitant les plus élevés au monde. L'espérance de vie a longtemps égalé celle de pays riches. Mais les <strong>pénuries</strong> de médicaments et le départ des soignants pèsent lourd : la mortalité infantile, très basse autrefois, est remontée à 9,9 pour mille en 2025 selon les chiffres officiels.",
      "Una red de médicos de familia cubre todo el país, con una de las tasas de médicos por habitante más altas del mundo. La esperanza de vida llegó a igualar la de países ricos. Pero la <strong>escasez</strong> de medicamentos y la marcha de profesionales pesan mucho: la mortalidad infantil, antes muy baja, ha subido al 9,9 por mil en 2025 según las cifras oficiales."]),
    (("Une égalité sous contrainte", "Una igualdad impuesta"),
     ["Le régime réduit les écarts de revenus et promeut l'emploi des femmes et l'accès des Noirs aux études. Mais l'égalité s'accompagne de la <strong>pénurie</strong> : les produits de base sont rationnés par le carnet, la « libreta », depuis le début des années 1960. L'égalité se fait souvent à un niveau bas, et les inégalités reviennent avec le dollar et le tourisme après 1990. Ceux qui reçoivent des devises vivent bien mieux.",
      "El régimen reduce las diferencias de ingresos y promueve el empleo femenino y el acceso de los negros a los estudios. Pero la igualdad va acompañada de la <strong>escasez</strong>: los productos básicos se racionan con la libreta desde principios de los años sesenta. La igualdad suele ser a un nivel bajo, y las desigualdades vuelven con el dólar y el turismo después de 1990. Quienes reciben divisas viven mucho mejor."]),
  ],
  side=[
    ('lignes', ("Mortalité infantile (pour 1 000)", "Mortalidad infantil (por 1.000)"),
       [(("2018", "2018"), ("3,9", "3,9"), 39, '#14213d'), (("2024", "2024"), ("7,1", "7,1"), 72, '#14213d'), (("2025", "2025"), ("9,9", "9,9"), 100, '#b3282d')],
       ("Chiffres officiels", "Cifras oficiales")),
    ('texte', ("Libreta", "Libreta"),
       [("Carnet de rationnement qui donne droit à des produits à bas prix", "Cartilla de racionamiento que da derecho a productos baratos")],
       ("Vocabulaire", "Vocabulario")),
    ('texte', ("Médecin de famille", "Médico de familia"),
       [("Médecin installé dans chaque quartier, au plus près des habitants", "Médico instalado en cada barrio, cerca de los vecinos")],
       ("Le système", "El sistema")),
  ],
  ret=("Santé et école gratuites restent la fierté, mais s'érodent avec la crise.",
       "Sanidad y escuela gratuitas siguen siendo el orgullo, pero se erosionan con la crisis."),
),
dict(
  t=("Le rayonnement international", "La proyección internacional"),
  subs=[
    (("Les soldats en Afrique", "Los soldados en África"),
     ["Cuba envoie aussi des troupes en Angola à partir de <strong>1975</strong> pour soutenir un mouvement de gauche, puis en Éthiopie en 1977. L'engagement angolais dure jusqu'en 1991 et mobilise plusieurs centaines de milliers de soldats et de civils. La bataille de Cuito Cuanavale est présentée comme un coup porté au régime d'apartheid sud-africain. Nelson Mandela en remerciera publiquement Cuba. Beaucoup n'en reviennent pas.",
      "Cuba envía tropas a Angola a partir de <strong>1975</strong> para apoyar a un movimiento de izquierda, y luego a Etiopía en 1977. El compromiso angoleño dura hasta 1991 y moviliza a varios cientos de miles de soldados y civiles. La batalla de Cuito Cuanavale se presenta como un golpe al régimen del apartheid sudafricano. Nelson Mandela agradecerá públicamente a Cuba. Miles de cubanos no regresan."]),
    (("La diplomatie des médecins", "La diplomacia de los médicos"),
     ["Depuis les années 1960, Cuba envoie des médecins à l'étranger, gratuitement ou contre paiement. Cette <strong>diplomatie médicale</strong> offre prestige et devises ; des milliers de soignants travaillent au Venezuela ou au Brésil. Les critiques dénoncent des salaires retenus par l'État et des contraintes sur les participants. Sous la pression des États-Unis, plusieurs pays ont mis fin à leurs accords en 2025 et 2026.",
      "Desde los años sesenta, Cuba envía médicos al extranjero, gratis o pagados. Esta <strong>diplomacia médica</strong> aporta prestigio y divisas; miles de sanitarios trabajan en Venezuela o Brasil. Los críticos denuncian sueldos retenidos por el Estado y restricciones a los participantes. Bajo la fuerte presión de Estados Unidos, varios países han puesto fin a sus acuerdos en 2025 y 2026. Es una fuente clave."]),
    (("Un héros du tiers-monde", "Un héroe del Tercer Mundo"),
     ["Dans les pays du Sud, Castro apparaît comme le chef d'un petit pays qui résiste à la première puissance mondiale. Il préside le Mouvement des <strong>non-alignés</strong> à la fin des années 1970 et soutient des causes anticoloniales. Cette image positive coexiste avec l'alignement sur Moscou et la répression intérieure : il approuve par exemple l'intervention soviétique en Tchécoslovaquie en 1968.",
      "En los países del Sur, Castro aparece como el jefe de un pequeño país que resiste a la primera potencia mundial. Preside el Movimiento de Países <strong>No Alineados</strong> a finales de los setenta y apoya causas anticoloniales. Esta imagen positiva convive con la alineación con Moscú y la represión interna: aprueba, por ejemplo, la intervención soviética en Checoslovaquia en 1968."]),
  ],
  side=[
    ('fig', IM + 'fidel-ethiopie.webp', ("Des soldats en casque à côté d'un canon", "Soldados con casco junto a un cañón"),
       ("Des soldats cubains en Éthiopie, à la fin des années 1970.", "Soldados cubanos en Etiopía, a finales de los setenta.")),
    ('texte', ("Internationalisme", "Internacionalismo"),
       [("Aide à d'autres peuples au nom d'un idéal commun", "Ayuda a otros pueblos en nombre de un ideal común")],
       ("Définition", "Definición")),
    ('texte', ("Devises", "Divisas"),
       [("Monnaie étrangère, indispensable pour importer", "Moneda extranjera, imprescindible para importar")],
       ("Définition", "Definición")),
  ],
  ret=("Soldats et médecins donnent à Cuba une influence bien au-delà de sa taille.",
       "Soldados y médicos dan a Cuba una influencia muy por encima de su tamaño."),
),
dict(
  t=("La succession et l'héritage", "La sucesión y la herencia"),
  subs=[
    (("La maladie de 2006", "La enfermedad de 2006"),
     ["En <strong>juillet 2006</strong>, gravement malade, Fidel cède provisoirement le pouvoir à son frère Raúl, ministre de la Défense depuis 1959. Il renonce définitivement à la présidence en février 2008, mais continue d'écrire des réflexions dans la presse. Il meurt le 25 novembre <strong>2016</strong>, à 90 ans. Le deuil dure neuf jours et ses cendres traversent l'île jusqu'à Santiago, où elles reposent au cimetière de Santa Ifigenia.",
      "En <strong>julio de 2006</strong>, gravemente enfermo, Fidel cede provisionalmente el poder a su hermano Raúl, ministro de Defensa desde 1959. Renuncia definitivamente a la presidencia en febrero de 2008, pero sigue escribiendo reflexiones en la prensa. Muere el 25 de noviembre de <strong>2016</strong>, a los 90 años. El duelo dura nueve días y sus cenizas cruzan la isla hasta Santiago, donde reposan en el cementerio de Santa Ifigenia."]),
    (("Un héritage disputé", "Una herencia discutida"),
     ["Pour ses partisans, il a rendu la dignité à Cuba et garanti l'école et la santé. Pour ses opposants, il a installé une <strong>dictature</strong> qui emprisonne, censure et pousse à l'exil. Dès sa mort, les réactions opposent La Havane en larmes à Miami en liesse. Le régime qu'il a façonné lui survit, sans son charisme, et fait face à une crise économique profonde.",
      "Para sus partidarios, devolvió la dignidad a Cuba y garantizó la escuela y la sanidad. Para sus opositores, instaló una <strong>dictadura</strong> que encarcela, censura y empuja al exilio. A su muerte, las reacciones oponen una La Habana en lágrimas a un Miami de fiesta. El régimen que moldeó le sobrevive, sin su carisma, y afronta una profunda crisis económica que pone a prueba su legado."]),
    (("Pour une copie", "Para una redacción"),
     ["Pour analyser Castro, évite le portrait unique. Distingue le <strong>libérateur</strong> de 1959, le chef d'État autoritaire et la figure internationale. Montre comment les acquis sociaux ont servi de justification à l'absence de libertés, et comment la confrontation avec Washington a permis de mobiliser la population. Termine sur la question de la survie d'un régime sans son fondateur, très actuelle en 2026.",
      "Para analizar a Castro, evita el retrato único. Distingue al <strong>libertador</strong> de 1959, al jefe de Estado autoritario y a la figura internacional. Muestra cómo los logros sociales sirvieron para justificar la falta de libertades, y cómo el enfrentamiento con Washington permitió movilizar a la población. Termina con la cuestión de la supervivencia de un régimen sin su fundador, muy actual en 2026."]),
  ],
  side=[
    ('fig', IM + 'fidel-tombe.webp', ("Un grand bloc de pierre entouré de palmiers et d'une grille", "Una gran roca rodeada de palmeras y una verja"),
       ("La tombe de Fidel Castro, à Santiago de Cuba.", "La tumba de Fidel Castro, en Santiago de Cuba.")),
    ('lignes', ("Au pouvoir", "En el poder"),
       [(("Fidel Castro", "Fidel Castro"), ("1959-2008", "1959-2008"), 100, '#14213d'), (("Raúl Castro", "Raúl Castro"), ("2008-2018", "2008-2018"), 20, '#b3282d')],
       ("Années à la tête de l'État", "Años al frente del Estado")),
    ('texte', ("Charisme", "Carisma"),
       [("Autorité personnelle qui attire et mobilise les foules", "Autoridad personal que atrae y moviliza a las masas")],
       ("Définition", "Definición")),
  ],
  ret=("Libérateur pour les uns, dictateur pour les autres : le débat reste vif.",
       "Libertador para unos, dictador para otros: el debate sigue vivo."),
),
]

MOTS = [('el régimen', 'le régime'), ('el partido único', 'le parti unique'), ('la censura', 'la censure'), ('el discurso', 'le discours'),
        ('la sanidad gratuita', 'la santé gratuite'), ('el racionamiento', 'le rationnement'), ('la devisa', 'la devise étrangère'),
        ('la sucesión', 'la succession'), ('el legado', "l'héritage"), ('el carisma', 'le charisme')]

ARTICLE = dict(href='../../../../actualites/es/articles/cuba-cumbre-brics-india.html',
  img='../../../../actualites/es/images/cuba-cumbre-brics-india.webp',
  alt=("Des dirigeants assis autour d'une grande table ronde", "Dirigentes sentados alrededor de una gran mesa redonda"),
  meta=("Cuba · septembre 2026", "Cuba · septiembre de 2026"),
  titre=("Cuba au sommet des BRICS : la diplomatie du blocus s'invite à New Delhi", "Cuba en la cumbre de los BRICS: la diplomacia del bloqueo llega a Nueva Delhi"),
  resume=("La Havane continue de chercher des alliés loin de Washington, comme au temps de <strong>Fidel</strong> (article en français et en espagnol).",
          "La Habana sigue buscando aliados lejos de Washington, como en tiempos de <strong>Fidel</strong> (artículo en francés y en español)."))

SOURCES = [
  (("2026", "2026"), 'Amnesty International', '#fbe9ea', '#a3232a',
   ("La situation des droits humains à Cuba.", "La situación de los derechos humanos en Cuba."),
   'https://www.amnesty.org/en/location/americas/central-america-and-the-caribbean/cuba/report-cuba/', ("Amnesty International : ouvrir la source", "Amnesty International: abrir la fuente")),
  (("Référence", "Referencia"), 'Office of the Historian', '#efe6f6', '#6a3490',
   ("La crise des missiles, au cœur des années Castro.", "La crisis de los misiles, en el centro de los años de Castro."),
   'https://history.state.gov/milestones/1961-1968/cuban-missile-crisis', ("Office of the Historian : ouvrir la source", "Office of the Historian: abrir la fuente")),
  (("2026", "2026"), 'CFR', '#dff1ee', '#0b6158',
   ("L'exode récent, un des héritages de la crise.", "El éxodo reciente, una de las herencias de la crisis."),
   'https://www.cfr.org/articles/inside-cubas-mass-exodus-how-losing-a-quarter-of-the-population-has-changed-the-island', ("CFR : ouvrir la source", "CFR: abrir la fuente")),
]
