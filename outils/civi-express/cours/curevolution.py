"""Cours complet « La révolution cubaine » (fiche 02 de Cuba), contenu bilingue (fr, es).

Construit par `python3 outils/civi-express/cours/bati.py curevolution`. Base : ancien chapitre civi-cuba-2 et recherches
de décembre 2026. La colonie et Batista sont à la fiche 01, le régime de Castro à la fiche 03.
"""
IM = 'images/'
S = '../sujets/images/'

META = dict(fichier='la-revolution-cubaine', langue='espagnol', dossier='Cuba', fil=('Cuba', 'La révolution'),
  titre=("La révolution cubaine · Civilisation hispanophone", "La Revolución cubana · Civilización hispánica"),
  og="La révolution cubaine", photo=IM + 'revolution-heros.webp', pays='Cuba', accent='#a3312b', gauche=3,
  desc=("Cours complet sur la révolution cubaine : la guérilla, la chute de Batista, les nationalisations, la baie des "
        "Cochons et la crise des missiles, avec 10 mots pour ta copie."))

HERO = dict(h1size=56,
  kick=('Civilisation hispanophone · Cuba · Fiche 02', 'Civilización hispánica · Cuba · Ficha 02'),
  h1=("La révolution<br>cubaine", 'La Revolución<br>cubana'),
  chapo=("En six ans, une petite guérilla renverse la dictature de Batista puis transforme l'île en État socialiste allié de l'URSS. La <strong>révolution de 1959</strong> nationalise, redistribue et rompt avec les États-Unis. Elle devient un symbole pour la gauche latino-américaine et, en 1962, place le monde au bord d'une <strong>guerre nucléaire</strong>.",
         "En seis años, una pequeña guerrilla derroca la dictadura de Batista y convierte la isla en un Estado socialista aliado de la URSS. La <strong>Revolución de 1959</strong> nacionaliza, redistribuye y rompe con Estados Unidos. Se vuelve un símbolo para la izquierda latinoamericana y, en 1962, pone al mundo al borde de una <strong>guerra nuclear</strong>."),
  quote=("« L'histoire m'<span style=\"white-space: nowrap\">absoudra. »</span>",
         "«La historia me <span style=\"white-space: nowrap\">absolverá».</span>"),
  qsrc=("Fidel Castro, plaidoirie à son procès, 1953 (traduit)", "Fidel Castro, alegato en su juicio, 1953"),
  img=IM + 'revolution-heros.webp', pos='50% 40%',
  alt=("Des guérilleros armés posant dans la forêt, Fidel Castro au centre", "Guerrilleros armados posando en el bosque, con Fidel Castro en el centro"),
  cap=("Fidel Castro et ses hommes dans la Sierra Maestra.", "Fidel Castro y sus hombres en la Sierra Maestra."),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [
    (("Une guérilla victorieuse", "Una guerrilla victoriosa"), ("Batista s'enfuit le 1er janvier 1959.", "Batista huye el 1 de enero de 1959.")),
    (("Une rupture radicale", "Una ruptura radical"), ("Réforme agraire, nationalisations, parti unique.", "Reforma agraria, nacionalizaciones, partido único.")),
    (("La guerre froide", "La Guerra Fría"), ("En 1962, la crise des missiles.", "En 1962, la crisis de los misiles.")),
  ]),
)

CHAPS = [
dict(
  t=("La naissance d'un mouvement", "El nacimiento de un movimiento"),
  subs=[
    (("Moncada, l'échec fondateur", "Moncada, el fracaso fundador"),
     ["Le <strong>26 juillet 1953</strong>, un jeune avocat, Fidel Castro, attaque avec plus d'une centaine d'hommes la caserne Moncada, à Santiago. C'est un échec sanglant : des dizaines d'assaillants sont tués, souvent après leur capture. Au procès, Castro prononce une plaidoirie restée célèbre, où il défend la constitution de 1940 et la justice sociale. La date donne son nom au <strong>Mouvement du 26 juillet</strong>.",
      "El <strong>26 de julio de 1953</strong>, un joven abogado, Fidel Castro, asalta con más de un centenar de hombres el cuartel Moncada, en Santiago. Es un fracaso sangriento: decenas de atacantes mueren, muchos tras ser capturados. En el juicio, Castro pronuncia un alegato que se hará célebre, donde defiende la constitución de 1940 y la justicia social. La fecha da nombre al <strong>Movimiento 26 de Julio</strong>."]),
    (("L'exil au Mexique", "El exilio en México"),
     ["Amnistié en 1955, Castro part pour le Mexique, où il rencontre un médecin argentin, <strong>Ernesto « Che » Guevara</strong>. Ils préparent une expédition. Fin 1956, 82 hommes débarquent du yacht <em>Granma</em> à l'est de Cuba. Le débarquement tourne au désastre et seule une poignée de survivants gagne la <strong>Sierra Maestra</strong>. De là, la guérilla renaît peu à peu. Des paysans de la montagne lui apportent vivres et informations.",
      "Amnistiado en 1955, Castro se marcha a México, donde conoce a un médico argentino, <strong>Ernesto «Che» Guevara</strong>. Preparan una expedición. A finales de 1956, 82 hombres desembarcan del yate <em>Granma</em> en el este de Cuba. El desembarco es un desastre y solo un puñado de supervivientes llega a la <strong>Sierra Maestra</strong>. Desde allí la guerrilla renace poco a poco. Campesinos de la montaña les aportan comida e información."]),
    (("La guerre de guérilla", "La guerra de guerrillas"),
     ["Depuis la montagne, les rebelles gagnent le soutien de paysans et installent une radio, <strong>Radio Rebelde</strong>. Dans les villes, des réseaux clandestins sabotent et recrutent, au prix d'une forte répression. En 1958, l'offensive de l'armée échoue et les colonnes de Guevara et de Camilo Cienfuegos avancent vers le centre de l'île. Les États-Unis suspendent leurs ventes d'armes à Batista cette année-là. Le régime s'effondre de l'intérieur.",
      "Desde la montaña, los rebeldes ganan el apoyo de campesinos e instalan una radio, <strong>Radio Rebelde</strong>. En las ciudades, redes clandestinas sabotean y reclutan, al precio de una dura represión. En 1958 la ofensiva del ejército fracasa y las columnas de Guevara y Camilo Cienfuegos avanzan hacia el centro de la isla. Estados Unidos suspende ese año la venta de armas a Batista. El régimen se hunde por dentro."]),
  ],
  side=[
    ('fig', IM + 'revolution-moncada.webp', ("Un bâtiment militaire criblé d'impacts", "Un edificio militar acribillado"),
       ("La caserne Moncada après l'attaque de 1953.", "El cuartel Moncada tras el asalto de 1953.")),
    ('fig', IM + 'revolution-granma.webp', ("Des hommes marchant dans l'eau près d'un bateau", "Hombres caminando en el agua junto a un barco"),
       ("Image associée au débarquement du Granma, en 1956.", "Imagen asociada al desembarco del Granma, en 1956.")),
    ('texte', ("26 juillet", "26 de julio"),
       [("Fête nationale à Cuba, en mémoire de l'attaque de Moncada", "Fiesta nacional en Cuba, en memoria del asalto al Moncada")],
       ("Aujourd'hui", "Hoy")),
  ],
  ret=("L'échec de 1953 devient le mythe fondateur de la révolution.",
       "El fracaso de 1953 se convierte en el mito fundador de la Revolución."),
),
dict(
  t=("La victoire de 1959", "La victoria de 1959"),
  subs=[
    (("La fuite de Batista", "La huida de Batista"),
     ["Dans la nuit du <strong>1er janvier 1959</strong>, Batista fuit vers la République dominicaine. La nouvelle provoque des scènes de liesse à La Havane et une grève générale empêche tout coup d'État de dernière minute. Castro entre dans la capitale le <strong>8 janvier</strong>, acclamé par la foule après une longue traversée de l'île. La révolution promet le retour à la démocratie et des élections qui ne viendront jamais.",
      "En la noche del <strong>1 de enero de 1959</strong>, Batista huye a la República Dominicana. La noticia provoca escenas de júbilo en La Habana y una huelga general impide cualquier golpe de última hora. Castro entra en la capital el <strong>8 de enero</strong>, aclamado por la multitud tras una larga travesía de la isla. La Revolución promete el regreso a la democracia y unas elecciones que nunca llegarán."]),
    (("Les tribunaux révolutionnaires", "Los tribunales revolucionarios"),
     ["Le nouveau pouvoir juge les responsables de la répression batistienne. Des centaines de personnes sont <strong>exécutées</strong> après des procès expéditifs, parfois retransmis à la télévision. La presse étrangère s'inquiète, mais une partie de la population réclame justice. Dès 1959, des personnalités modérées quittent le gouvernement ou sont écartées, comme le président Urrutia, remplacé par Osvaldo Dorticós. Le pouvoir se concentre autour de Castro.",
      "El nuevo poder juzga a los responsables de la represión batistiana. Cientos de personas son <strong>ejecutadas</strong> tras juicios rápidos, a veces televisados. La prensa extranjera se inquieta, pero parte de la población pide justicia. Desde 1959, figuras moderadas abandonan el gobierno o son apartadas, como el presidente Urrutia, sustituido por Osvaldo Dorticós. El poder se concentra alrededor de Castro. Todo va muy deprisa."]),
    (("La réforme agraire", "La reforma agraria"),
     ["En mai <strong>1959</strong>, une loi limite la taille des propriétés, à environ 400 hectares, et distribue des terres à des dizaines de milliers de paysans. Elle frappe les grands domaines, dont des compagnies américaines. Les loyers sont aussi réduits dans les villes. Ces mesures apportent au régime une forte <strong>popularité</strong> et provoquent l'inquiétude à Washington. Un Institut de la réforme agraire gère la terre et devient un pouvoir central.",
      "En mayo de <strong>1959</strong>, una ley limita el tamaño de las propiedades, a unas 400 hectáreas, y reparte tierras a decenas de miles de campesinos. Afecta a los grandes latifundios, entre ellos empresas estadounidenses. También se rebajan los alquileres en las ciudades. Estas medidas dan al régimen una gran <strong>popularidad</strong> y causan inquietud en Washington. Un Instituto de Reforma Agraria gestiona la tierra y se vuelve un poder central."]),
  ],
  side=[
    ('fig', S + 'cuba-fidel-la-havane-1959.webp', ("Une foule entoure des hommes en uniforme sur un véhicule", "Una multitud rodea a hombres de uniforme en un vehículo"),
       ("Fidel Castro entre à La Havane, en janvier 1959.", "Fidel Castro entra en La Habana, en enero de 1959.")),
    ('texte', ("Chronologie", "Cronología"),
       [("<b>1er janvier</b> : Batista fuit", "<b>1 de enero</b>: huye Batista"), ("<b>8 janvier</b> : Castro à La Havane", "<b>8 de enero</b>: Castro en La Habana"), ("<b>Mai</b> : réforme agraire", "<b>Mayo</b>: reforma agraria")],
       ("1959", "1959")),
    ('texte', ("Latifundio", "Latifundio"),
       [("Très grande propriété agricole, souvent peu cultivée", "Gran propiedad agrícola, a menudo poco cultivada")],
       ("Définition", "Definición")),
  ],
  ret=("La victoire ouvre des réformes radicales et une concentration du pouvoir.",
       "La victoria abre reformas radicales y una concentración del poder."),
),
dict(
  t=("La rupture avec les États-Unis", "La ruptura con Estados Unidos"),
  subs=[
    (("Les nationalisations", "Las nacionalizaciones"),
     ["En <strong>1960</strong>, Cuba achète du pétrole soviétique ; les raffineries américaines refusent de le traiter et sont nationalisées. Washington réduit ses achats de sucre et La Havane réplique en expropriant les biens américains : électricité, téléphone, sucreries, banques. En octobre, les États-Unis imposent un <strong>embargo partiel</strong>. L'URSS devient le nouveau client. La Havane propose des indemnités en bons du trésor, que Washington rejette.",
      "En <strong>1960</strong>, Cuba compra petróleo soviético; las refinerías estadounidenses se niegan a tratarlo y son nacionalizadas. Washington reduce sus compras de azúcar y La Habana replica expropiando los bienes estadounidenses: electricidad, teléfono, ingenios, bancos. En octubre, Estados Unidos impone un <strong>embargo parcial</strong>. La URSS pasa a ser el nuevo cliente. La Habana ofrece indemnizar con bonos, pero Washington lo rechaza."]),
    (("La baie des Cochons", "Bahía de Cochinos"),
     ["Les relations diplomatiques sont rompues en janvier 1961. En avril, la <strong>CIA</strong> appuie un débarquement d'environ 1 400 exilés cubains à la baie des Cochons. En moins de trois jours, les forces de Castro les écrasent et font environ un millier de prisonniers. Cet échec humilie le président Kennedy et renforce le régime, qui proclame alors le caractère <strong>socialiste</strong> de la révolution. Les prisonniers seront échangés contre des médicaments et de la nourriture.",
      "Las relaciones diplomáticas se rompen en enero de 1961. En abril, la <strong>CIA</strong> apoya un desembarco de unos 1.400 exiliados cubanos en Bahía de Cochinos. En menos de tres días, las fuerzas de Castro los aplastan y hacen alrededor de un millar de prisioneros. El fracaso humilla al presidente Kennedy y fortalece al régimen, que proclama entonces el carácter <strong>socialista</strong> de la Revolución. Los presos se canjearán por medicinas y alimentos."]),
    (("La campagne d'alphabétisation", "La campaña de alfabetización"),
     ["La même année, des dizaines de milliers de jeunes brigadistes partent apprendre à lire aux paysans. Selon les chiffres cubains, l'analphabétisme tombe d'environ 23 % à moins de 4 % en un an. La <strong>campagne de 1961</strong> est un succès social célébré dans le monde, mais aussi un moyen de diffuser les idées de la révolution dans les campagnes. L'école et la santé deviennent gratuites pour tous.",
      "El mismo año, decenas de miles de jóvenes brigadistas salen a enseñar a leer a los campesinos. Según las cifras cubanas, el analfabetismo cae de cerca del 23 % a menos del 4 % en un año. La <strong>campaña de 1961</strong> es un éxito social celebrado en el mundo, pero también un medio para difundir las ideas de la Revolución en el campo. La escuela y la sanidad pasan a ser gratuitas para todos."]),
  ],
  side=[
    ('fig', IM + 'revolution-giron.webp', ("Un grand panneau au bord d'une route célébrant une victoire", "Un gran cartel junto a una carretera que celebra una victoria"),
       ("À Playa Girón, un panneau rappelle la victoire de 1961.", "En Playa Girón, un cartel recuerda la victoria de 1961.")),
    ('lignes', ("Analphabétisme (chiffres cubains)", "Analfabetismo (cifras cubanas)"),
       [(("1953", "1953"), ("23,6 %", "23,6 %"), 100, '#14213d'), (("Fin 1961", "Fin de 1961"), ("≈ 3,9 %", "≈ 3,9 %"), 17, '#b3282d')],
       ("Campagne de 1961", "Campaña de 1961")),
    ('texte', ("Expropriation", "Expropiación"),
       [("Un État prend un bien privé, avec ou sans indemnité", "Un Estado toma un bien privado, con o sin indemnización")],
       ("Définition", "Definición")),
  ],
  ret=("Nationalisations et débarquement raté poussent Cuba vers l'URSS.",
       "Las nacionalizaciones y el desembarco fallido empujan a Cuba hacia la URSS."),
),
dict(
  t=("La crise des missiles", "La crisis de los misiles"),
  subs=[
    (("Des missiles à 150 km", "Misiles a 150 km"),
     ["Pour protéger son allié, l'URSS installe en secret des <strong>missiles nucléaires</strong> à Cuba. Le 14 octobre 1962, un avion espion américain U-2 photographie les sites, à environ 150 km de la Floride. Kennedy annonce la découverte à la télévision et impose un blocus naval, qu'il appelle « quarantaine », pour empêcher les navires soviétiques d'apporter d'autres armes. Le monde retient son souffle pendant treize jours.",
      "Para proteger a su aliado, la URSS instala en secreto <strong>misiles nucleares</strong> en Cuba. El 14 de octubre de 1962, un avión espía estadounidense U-2 fotografía las bases, a unos 150 km de Florida. Kennedy anuncia el hallazgo por televisión e impone un bloqueo naval, que llama «cuarentena», para impedir que los barcos soviéticos traigan más armas. El mundo contiene la respiración durante trece días."]),
    (("Un accord sans Cuba", "Un acuerdo sin Cuba"),
     ["Le 28 octobre, Khrouchtchev accepte de retirer les missiles contre la promesse américaine de ne pas <strong>envahir</strong> l'île et, en secret, le retrait de missiles américains de Turquie. Castro n'est pas consulté et se sent trahi. La crise aboutit à un téléphone rouge entre Washington et Moscou et au traité de 1963 sur les essais nucléaires. Elle montre que Cuba est un <strong>enjeu</strong> de la guerre froide.",
      "El 28 de octubre, Jrushchov acepta retirar los misiles a cambio de la promesa estadounidense de no <strong>invadir</strong> la isla y, en secreto, de la retirada de misiles estadounidenses de Turquía. A Castro no se le consulta y se siente traicionado. La crisis desemboca en el teléfono rojo entre Washington y Moscú y en el tratado de 1963 sobre pruebas nucleares. Muestra que Cuba es una <strong>pieza</strong> de la Guerra Fría."]),
    (("Un régime consolidé", "Un régimen consolidado"),
     ["Après 1962, la menace d'invasion diminue et le pouvoir se consolide. En 1965, les organisations révolutionnaires fusionnent dans un <strong>Parti communiste</strong>, dirigé par Castro. Les derniers petits commerces sont nationalisés en 1968. Che Guevara, parti lutter en Afrique puis en Bolivie, y est tué en <strong>1967</strong> et devient une icône mondiale de la révolution. L'opposition armée est écrasée dans les montagnes.",
      "Tras 1962, la amenaza de invasión disminuye y el poder se consolida. En 1965, las organizaciones revolucionarias se fusionan en un <strong>Partido Comunista</strong>, dirigido por Castro. En 1968 se nacionalizan los últimos pequeños comercios. Che Guevara, que se fue a luchar a África y luego a Bolivia, muere allí en <strong>1967</strong> y se convierte en un icono mundial de la revolución. La oposición armada es aplastada en las montañas."]),
  ],
  side=[
    ('fig', IM + 'revolution-missiles.webp', ("Photo aérienne annotée d'un site de missiles", "Fotografía aérea anotada de una base de misiles"),
       ("Une photo aérienne du site de San Cristóbal, 14 octobre 1962.", "Una foto aérea de la base de San Cristóbal, 14 de octubre de 1962.")),
    ('texte', ("Octobre 1962", "Octubre de 1962"),
       [("<b>14</b> : photos des missiles", "<b>14</b>: fotos de los misiles"), ("<b>22</b> : quarantaine", "<b>22</b>: cuarentena"), ("<b>28</b> : retrait annoncé", "<b>28</b>: se anuncia la retirada")],
       ("Treize jours", "Trece días")),
    ('texte', ("Dissuasion", "Disuasión"),
       [("Menacer pour éviter d'être attaqué", "Amenazar para no ser atacado")],
       ("Définition", "Definición")),
  ],
  ret=("La crise de 1962 met le monde au bord de la guerre nucléaire.",
       "La crisis de 1962 pone al mundo al borde de la guerra nuclear."),
),
dict(
  t=("Un symbole mondial", "Un símbolo mundial"),
  subs=[
    (("L'exportation de la révolution", "La exportación de la revolución"),
     ["La Havane soutient ensuite des guérillas en Amérique latine et en Afrique, et accueille la <strong>Tricontinentale</strong> en 1966, qui réunit des mouvements du tiers-monde. Cuba inspire des militants de gauche dans tout le continent, des étudiants aux guérilleros. Les gouvernements voisins s'en inquiètent, et l'île est exclue de l'Organisation des États américains en 1962, sous la pression de Washington. C'est un choix.",
      "La Habana apoya guerrillas en América Latina y África y acoge en 1966 la <strong>Tricontinental</strong>, que reúne a movimientos del Tercer Mundo. Cuba inspira a militantes de izquierda en todo el continente, desde estudiantes hasta guerrilleros. Los gobiernos vecinos se inquietan, y la isla es excluida de la Organización de los Estados Americanos en 1962, bajo la presión de Washington. Cuba lo vive como un aislamiento impuesto."]),
    (("Une révolution contestée", "Una revolución discutida"),
     ["Très vite, la révolution divise. Des centaines de milliers de Cubains quittent l'île, surtout les classes moyennes et supérieures. Les opposants dénoncent une <strong>dictature</strong>, tandis que les défenseurs citent la santé, l'école et la dignité nationale. Ce débat, entre justice sociale et libertés, reste le fil conducteur de toute discussion sur Cuba. Il faut tenir les deux faces pour nuancer une copie.",
      "Muy pronto la revolución divide. Cientos de miles de cubanos abandonan la isla, sobre todo las clases medias y altas. Los opositores denuncian una <strong>dictadura</strong>, mientras los defensores citan la sanidad, la escuela y la dignidad nacional. Este debate, entre justicia social y libertades, sigue siendo el hilo de toda discusión sobre Cuba. Hay que sostener las dos caras para matizar una redacción. Ninguna de las dos basta sola."]),
    (("Pour une copie", "Para una redacción"),
     ["Présente la révolution comme une réponse à la <strong>dépendance</strong> et aux inégalités, puis montre comment elle a créé une autre dépendance, envers l'URSS. Oppose ensuite les conquêtes sociales aux libertés qui sont supprimées, et distingue l'idéal de 1959 du régime qui l'a suivi. Utilise la crise des missiles pour relier Cuba à la guerre froide, et l'embargo pour relier 1960 à aujourd'hui.",
      "Presenta la revolución como respuesta a la <strong>dependencia</strong> y a la desigualdad, y muestra después cómo creó otra dependencia, hacia la URSS. Opón las conquistas sociales a las libertades suprimidas, y distingue el ideal de 1959 del régimen que vino después. Usa la crisis de los misiles para unir Cuba con la Guerra Fría, y el embargo para unir 1960 con hoy. Ese hilo conduce hasta hoy."]),
  ],
  side=[
    ('texte', ("Che Guevara", "Che Guevara"),
       [("Médecin argentin, chef de la guérilla puis ministre de l'Industrie", "Médico argentino, jefe de la guerrilla y luego ministro de Industria"), ("Tué en Bolivie en 1967", "Muerto en Bolivia en 1967")],
       ("Portrait", "Retrato")),
    ('texte', ("Guérilla", "Guerrilla"),
       [("Petite guerre menée par des groupes mobiles contre une armée régulière", "Guerra de grupos móviles contra un ejército regular"), ("Elle vit du soutien des habitants", "Vive del apoyo de la población")],
       ("Définition", "Definición")),
    ('texte', ("Les deux faces", "Las dos caras"),
       [("Justice sociale pour les uns", "Justicia social para unos"), ("Perte des libertés pour les autres", "Pérdida de libertades para otros")],
       ("Le débat", "El debate")),
  ],
  ret=("Héritage disputé : conquêtes sociales contre libertés perdues.",
       "Herencia discutida: conquistas sociales frente a libertades perdidas."),
),
]

MOTS = [('la revolución', 'la révolution'), ('la guerrilla', 'la guérilla'), ('el cuartel', 'la caserne'), ('la reforma agraria', 'la réforme agraire'),
        ('la nacionalización', 'la nationalisation'), ('el exiliado', "l'exilé"), ('la alfabetización', "l'alphabétisation"),
        ('el misil', 'le missile'), ('el bloqueo', 'le blocus'), ('la huida', 'la fuite')]

ARTICLE = dict(href='../../../../actualites/es/articles/cuba-cia-havane.html',
  img='../../../../actualites/es/images/cuba-cia-havane.webp',
  alt=("Un homme en costume, les mains jointes", "Un hombre de traje con las manos juntas"),
  meta=("Cuba · mai 2026", "Cuba · mayo de 2026"),
  titre=("La CIA à La Havane : soixante ans de guerre secrète, de la baie des Cochons à Ratcliffe", "La CIA en La Habana: sesenta años de guerra secreta, de Bahía de Cochinos a Ratcliffe"),
  resume=("De 1961 à 2026, l'histoire mouvementée entre l'agence américaine et <strong>La Havane</strong> (article en français et en espagnol).",
          "De 1961 a 2026, la agitada historia entre la agencia estadounidense y <strong>La Habana</strong> (artículo en francés y en español)."))

SOURCES = [
  (("Référence", "Referencia"), 'Office of the Historian', '#fbe9ea', '#a3232a',
   ("La baie des Cochons vue par le département d'État.", "Bahía de Cochinos según el Departamento de Estado."),
   'https://history.state.gov/milestones/1961-1968/bay-of-pigs', ("Office of the Historian : ouvrir la source", "Office of the Historian: abrir la fuente")),
  (("Référence", "Referencia"), 'Office of the Historian', '#efe6f6', '#6a3490',
   ("La crise des missiles de 1962, en bref.", "La crisis de los misiles de 1962, en resumen."),
   'https://history.state.gov/milestones/1961-1968/cuban-missile-crisis', ("Office of the Historian : ouvrir la source", "Office of the Historian: abrir la fuente")),
  (("Référence", "Referencia"), 'Library of Congress', '#dff1ee', '#0b6158',
   ("Le contexte de 1898, à l'origine du rapport entre les deux pays.", "El contexto de 1898, origen de la relación entre los dos países."),
   'https://guides.loc.gov/world-of-1898', ("Library of Congress : ouvrir la source", "Library of Congress: abrir la fuente")),
]
