"""Cours complet « L'économie cubaine et le « periodo especial » » (fiche 08 de Cuba), contenu bilingue (fr, es).

Construit par `python3 outils/civi-express/cours/bati.py cueconomie`. Base : ancien chapitre civi-cuba-5 et recherches de
décembre 2026. Les réformes de Raúl et Díaz-Canel sont à la fiche 06, l'embargo à la fiche 07.
"""
IM = 'images/'
H = '../../../hgg/images/'
A = '../../../../actualites/es/images/'

META = dict(fichier='l-economie-cubaine-et-le-periodo-especial', langue='espagnol', dossier='Cuba', fil=('Cuba', 'Économie'),
  titre=("L'économie cubaine et le « periodo especial » · Civilisation hispanophone", "La economía cubana y el período especial · Civilización hispánica"),
  og="L'économie cubaine et le « periodo especial »", photo=A + 'cuba-sanctions-petrole-materiel-militaire-2026.webp', pays='Cuba', accent='#7a3d0f', gauche=3,
  desc=("Cours complet sur l'économie cubaine : la dépendance au sucre puis à l'URSS, la « période spéciale », le tourisme, "
        "le Venezuela et la crise actuelle, avec 10 mots pour ta copie."))

HERO = dict(h1size=50,
  kick=('Civilisation hispanophone · Cuba · Fiche 08', 'Civilización hispánica · Cuba · Ficha 08'),
  h1=("L'économie cubaine<br>et le « periodo<br>especial »", 'La economía cubana<br>y el período<br>especial'),
  chapo=("Cuba a longtemps dépendu d'un produit, le <strong>sucre</strong>, et d'un protecteur, l'URSS. La disparition de celle-ci en 1991 provoque une crise terrible, la « période spéciale ». Tourisme, dollars et aide vénézuélienne ont permis de survivre, mais la <strong>pénurie</strong> revient. En 2026, l'économie traverse sa pire crise depuis les années 1990.",
         "Cuba dependió durante mucho tiempo de un producto, el <strong>azúcar</strong>, y de un protector, la URSS. Su desaparición en 1991 provoca una crisis terrible, el «período especial». El turismo, el dólar y la ayuda venezolana permitieron sobrevivir, pero la <strong>escasez</strong> vuelve. En 2026 la economía vive su peor crisis desde los años noventa."),
  quote=("« Nous sommes entrés dans une période spéciale en temps de <span style=\"white-space: nowrap\">paix. »</span>",
         "«Hemos entrado en un período especial en tiempo de <span style=\"white-space: nowrap\">paz».</span>"),
  qsrc=("Formule officielle de Fidel Castro, au début des années 1990 (traduit)", "Fórmula oficial de Fidel Castro, a principios de los años noventa"),
  img=A + 'cuba-sanctions-petrole-materiel-militaire-2026.webp', pos='50% 60%',
  alt=("Des habitants poussent des chariots chargés de bidons dans une rue", "Vecinos empujan carritos cargados de bidones en una calle"),
  cap=("À La Havane, des habitants transportent des bidons, en 2026.", "En La Habana, vecinos cargan bidones, en 2026."),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [
    (("Une dépendance", "Una dependencia"), ("Le sucre et l'URSS ont longtemps porté l'île.", "El azúcar y la URSS sostuvieron la isla.")),
    (("Le choc de 1991", "El choque de 1991"), ("Le PIB s'effondre et la faim revient.", "El PIB se hunde y vuelve el hambre.")),
    (("Une nouvelle crise", "Una nueva crisis"), ("Coupures et inflation depuis 2020.", "Apagones e inflación desde 2020.")),
  ]),
)

CHAPS = [
dict(
  t=("La dépendance au sucre et à l'URSS", "La dependencia del azúcar y de la URSS"),
  subs=[
    (("Le monopole du sucre", "El monocultivo"),
     ["Depuis la colonie, l'économie repose sur la <strong>canne à sucre</strong>, vendue surtout à un seul client. La révolution promet de diversifier, mais elle revient vite au sucre. En 1970, Castro fixe l'objectif de 10 millions de tonnes pour la récolte. La « zafra des dix millions » mobilise tout le pays et échoue, avec 8,5 millions de tonnes, tout en désorganisant les autres secteurs.",
      "Desde la colonia, la economía descansa en la <strong>caña de azúcar</strong>, vendida sobre todo a un solo cliente. La Revolución promete diversificar, pero vuelve pronto al azúcar. En 1970, Castro fija la meta de 10 millones de toneladas para la zafra. La «zafra de los diez millones» moviliza a todo el país y fracasa, con 8,5 millones de toneladas, y desorganiza otros sectores."]),
    (("Le bloc de l'Est", "El bloque del Este"),
     ["À partir des années 1960, l'URSS achète le sucre à un prix élevé et vend du pétrole à bas prix. Cuba adhère au <strong>Conseil d'assistance économique mutuelle</strong> en 1972. L'essentiel de son commerce se fait avec les pays socialistes. Cette aide finance l'école, la santé et les emplois, mais installe une grande dépendance et une économie peu productive, qui ne prépare pas la suite.",
      "A partir de los años sesenta, la URSS compra el azúcar a precio alto y vende petróleo barato. Cuba ingresa en el <strong>Consejo de Ayuda Mutua Económica</strong> en 1972. Lo esencial de su comercio se hace con los países socialistas. Esa ayuda financia la escuela, la sanidad y el empleo, pero instala una gran dependencia y una economía poco productiva que no prepara lo que viene."]),
    (("La planification", "La planificación"),
     ["L'État possède presque tout et fixe les plans, les prix et les salaires. En 1968, les derniers petits commerces sont nationalisés. Un <strong>carnet de rationnement</strong> distribue les produits de base. Ce système garantit un minimum à chacun, mais il décourage l'initiative et produit des files d'attente. Des réformes timides, puis une « rectification » en 1986, alternent sans résoudre les problèmes de fond.",
      "El Estado lo posee casi todo y fija planes, precios y salarios. En 1968 se nacionalizan los últimos pequeños comercios. Una <strong>libreta de racionamiento</strong> distribuye los productos básicos. El sistema garantiza un mínimo a todos, pero desanima la iniciativa y produce colas. Reformas tímidas y luego una «rectificación» en 1986 se suceden sin resolver los problemas de fondo. Fue un fracaso."]),
  ],
  side=[
    ('lignes', ("La récolte de sucre (Mt)", "La zafra (Mt)"),
       [(("Objectif 1970", "Meta 1970"), ("10", "10"), 100, '#14213d'), (("Récolté 1970", "Cosechado 1970"), ("8,5", "8,5"), 85, '#b3282d'), (("2024-2025", "2024-2025"), ("< 0,15", "< 0,15"), 2, '#b3282d')],
       ("Millions de tonnes", "Millones de toneladas")),
    ('texte', ("Monoculture", "Monocultivo"),
       [("Économie qui dépend d'une seule culture ou d'un seul produit", "Economía que depende de un solo cultivo o producto")],
       ("Définition", "Definición")),
    ('texte', ("CAEM", "CAME"),
       [("Organisation d'échanges entre pays communistes, à laquelle Cuba adhère en 1972", "Organización de comercio entre países comunistas; Cuba ingresa en 1972")],
       ("Définition", "Definición")),
  ],
  ret=("Sucre et pétrole soviétique font une économie protégée mais fragile.",
       "Azúcar y petróleo soviético hacen una economía protegida pero frágil."),
),
dict(
  t=("La « période spéciale »", "El «período especial»"),
  subs=[
    (("Le choc", "El choque"),
     ["En <strong>1991</strong>, l'URSS disparaît : Cuba perd son principal acheteur, son pétrole et ses crédits. Entre 1990 et 1993, le produit intérieur brut chute d'environ un tiers. Usines arrêtées, bus rares, coupures de courant de plusieurs heures, vélos à la place des voitures : la population vit un appauvrissement brutal. Castro déclare une « période spéciale en temps de paix ».",
      "En <strong>1991</strong>, desaparece la URSS: Cuba pierde su principal comprador, su petróleo y sus créditos. Entre 1990 y 1993 el producto interior bruto cae en torno a un tercio. Fábricas paradas, escasos autobuses, apagones de varias horas, bicicletas en lugar de coches: la población vive un empobrecimiento brutal. Castro declara un «período especial en tiempo de paz». La crisis dura años."]),
    (("La faim au quotidien", "El hambre diaria"),
     ["Les rations diminuent et la nourriture manque. Beaucoup perdent du poids, et une épidémie de névrite liée à la malnutrition touche des milliers de personnes au début des années 1990. Les familles élèvent des poulets ou des porcs en ville et le <strong>marché noir</strong> se développe. Ces années restent une mémoire traumatique, à laquelle les Cubains comparent souvent la crise actuelle.",
      "Las raciones disminuyen y falta comida. Muchos pierden peso, y una epidemia de neuritis ligada a la mala alimentación afecta a miles de personas a principios de los años noventa. Las familias crían pollos o cerdos en la ciudad y el <strong>mercado negro</strong> crece. Aquellos años son un recuerdo traumático, con el que los cubanos comparan a menudo la crisis actual."]),
    (("Les réformes d'urgence", "Las reformas de urgencia"),
     ["En <strong>1993</strong>, le pouvoir autorise le dollar, le travail indépendant et les marchés agricoles libres. Il ouvre l'île au tourisme et aux investisseurs étrangers, dans des entreprises mixtes. Des jardins urbains, les <strong>organopónicos</strong>, produisent des légumes sans engrais chimiques. Ces concessions au marché sauvent le régime, mais créent des inégalités entre ceux qui touchent des devises et les autres. Le dollar revient.",
      "En <strong>1993</strong>, el poder autoriza el dólar, el trabajo por cuenta propia y los mercados agrícolas libres. Abre la isla al turismo y a los inversores extranjeros, en empresas mixtas. Huertos urbanos, los <strong>organopónicos</strong>, producen verduras sin abonos químicos. Estas concesiones al mercado salvan al régimen, pero crean desigualdades entre quienes reciben divisas y quienes no. El dólar vuelve. Es poco."]),
  ],
  side=[
    ('fig', IM + 'economie-organoponico.webp', ("Des légumes frais disposés sur une bâche", "Verduras frescas sobre una lona"),
       ("Des produits d'un organopónico, un jardin urbain.", "Productos de un organopónico, un huerto urbano.")),
    ('lignes', ("Le PIB en baisse", "El PIB a la baja"),
       [(("1990-1993", "1990-1993"), ("≈ -1/3", "≈ -1/3"), 66, '#b3282d'), (("2026", "2026"), ("-12 %", "-12 %"), 24, '#14213d')],
       ("Estimations", "Estimaciones")),
    ('texte', ("Organopónico", "Organopónico"),
       [("Jardin urbain où l'on cultive sans produits chimiques", "Huerto urbano donde se cultiva sin productos químicos")],
       ("Définition", "Definición")),
  ],
  ret=("La crise oblige le régime à ouvrir la porte au marché.",
       "La crisis obliga al régimen a abrir la puerta al mercado."),
),
dict(
  t=("Tourisme, devises et Venezuela", "Turismo, divisas y Venezuela"),
  subs=[
    (("Le tourisme", "El turismo"),
     ["À partir des années 1990, le <strong>tourisme</strong> devient la première source de devises avec les envois des exilés. Varadero et La Havane accueillent des millions de visiteurs, surtout canadiens et européens. En 2019, l'île dépasse 4 millions de touristes. Les hôtels sont souvent gérés par des groupes étrangers avec des entreprises liées à l'armée, ce qui concentre les profits au sommet de l'État.",
      "A partir de los años noventa, el <strong>turismo</strong> se convierte en la primera fuente de divisas junto con las remesas de los exiliados. Varadero y La Habana reciben millones de visitantes, sobre todo canadienses y europeos. En 2019 la isla supera los 4 millones de turistas. Los hoteles suelen gestionarlos grupos extranjeros con empresas vinculadas al ejército, lo que concentra los beneficios en la cúpula del Estado."]),
    (("L'alliance avec Chávez", "La alianza con Chávez"),
     ["En <strong>2000</strong>, un accord avec Hugo Chávez échange du pétrole vénézuélien contre des médecins et des enseignants cubains. Ce soutien relance l'économie pendant une quinzaine d'années. Mais il recrée une dépendance envers un seul partenaire. Quand le Venezuela s'enfonce dans la crise après 2014, les livraisons baissent. La capture de Nicolás Maduro, en janvier 2026, les interrompt presque complètement. Le lien est fort.",
      "En <strong>2000</strong>, un acuerdo con Hugo Chávez intercambia petróleo venezolano por médicos y maestros cubanos. Este apoyo reactiva la economía durante unos quince años. Pero recrea una dependencia de un solo socio. Cuando Venezuela se hunde en la crisis después de 2014, las entregas bajan. La captura de Nicolás Maduro, en enero de 2026, las interrumpe casi por completo. El lazo es fuerte."]),
    (("La vente de services", "La venta de servicios"),
     ["Les missions médicales à l'étranger rapportent à l'État des milliards de dollars par an, selon les estimations. Elles constituent un des principaux revenus extérieurs. Les médecins ne touchent qu'une partie de la somme. Sous la pression de Washington, plusieurs pays d'Amérique latine et des Caraïbes ont mis fin à leurs contrats en <strong>2026</strong>, ce qui prive l'île d'une ressource importante.",
      "Las misiones médicas en el extranjero reportan al Estado miles de millones de dólares al año, según las estimaciones. Son uno de los principales ingresos exteriores. Los médicos solo cobran una parte. Bajo la presión de Washington, varios países de América Latina y del Caribe han puesto fin a sus contratos en <strong>2026</strong>, lo que priva a la isla de un recurso importante."]),
  ],
  side=[
    ('fig', H + 'malecon-la-havane.webp', ("Une avenue au bord de la mer bordée d'immeubles", "Una avenida junto al mar con edificios"),
       ("Le Malecón de La Havane, face à la mer.", "El Malecón de La Habana, frente al mar.")),
    ('lignes', ("Visiteurs étrangers", "Visitantes extranjeros"),
       [(("2019", "2019"), ("> 4 M", "> 4 M"), 100, '#14213d'), (("2025", "2025"), ("≈ 1,8 M", "≈ 1,8 M"), 43, '#b3282d')],
       ("Office cubain des statistiques", "Oficina cubana de estadística")),
    ('texte', ("Entreprise mixte", "Empresa mixta"),
       [("Société détenue avec l'État et un partenaire étranger", "Sociedad compartida entre el Estado y un socio extranjero")],
       ("Définition", "Definición")),
  ],
  ret=("Devises et pétrole venu d'ailleurs ont maintenu l'île à flot.",
       "Las divisas y el petróleo de fuera mantuvieron a la isla a flote."),
),
dict(
  t=("La crise des années 2020", "La crisis de los años 2020"),
  subs=[
    (("La pandémie et l'inflation", "La pandemia y la inflación"),
     ["En 2020, la pandémie fait disparaître les touristes. En janvier <strong>2021</strong>, l'unification des monnaies, la « tarea ordenamiento », déclenche une forte <strong>inflation</strong>. Les salaires de l'État ne suivent pas. Sur le marché informel, un dollar valait environ 900 pesos en novembre 2026, un record. Les produits importés vendus par les entreprises privées sont alors hors de portée de beaucoup.",
      "En 2020 la pandemia hace desaparecer a los turistas. En enero de <strong>2021</strong>, la unificación de las monedas, la «tarea ordenamiento», desata una fuerte <strong>inflación</strong>. Los sueldos estatales no siguen el ritmo. En el mercado informal, un dólar valía unos 900 pesos en noviembre de 2026, un récord. Los productos importados que venden las empresas privadas quedan entonces fuera del alcance de muchos."]),
    (("Les coupures", "Los apagones"),
     ["Des centrales vieillissantes, le manque de carburant et d'entretien provoquent des pannes à répétition. Plusieurs effondrements complets du réseau ont lieu depuis 2024. En 2026, certaines zones restent sans électricité une grande partie de la journée. Les hôpitaux, l'eau, la conservation des aliments et les usines en souffrent, et le secteur touristique en est lui aussi paralysé. La situation s'aggrave.",
      "Centrales envejecidas, falta de combustible y de mantenimiento provocan averías repetidas. Desde 2024 ha habido varios colapsos totales de la red. En 2026 algunas zonas se quedan sin electricidad gran parte del día. Los hospitales, el agua, la conservación de alimentos y las fábricas lo sufren, y el sector turístico queda también paralizado. Es un círculo vicioso. La situación empeora."]),
    (("La chute de 2026", "La caída de 2026"),
     ["Le ministre de l'Économie a annoncé en décembre une chute du PIB d'environ <strong>12 %</strong> en 2026, la pire depuis les années 1990, et la commission économique de l'ONU prévoit 11,5 %. Selon le ministre, l'île n'aurait couvert que 7 % de ses besoins en carburant. Les estimations indépendantes sont parfois plus sombres. La reprise dépend de l'énergie et des réformes.",
      "El ministro de Economía anunció en diciembre una caída del PIB de cerca del <strong>12 %</strong> en 2026, la peor desde los años noventa, y la comisión económica de la ONU prevé un 11,5 %. Según el ministro, la isla solo habría cubierto el 7 % de sus necesidades de combustible. Las estimaciones independientes son a veces más sombrías. La recuperación depende de la energía y de las reformas."]),
  ],
  side=[
    ('fig', H + 'cuba-nuit-coupures-2026.webp', ("Deux images satellite de Cuba de nuit, l'une bien plus sombre", "Dos imágenes satelitales de Cuba de noche, una mucho más oscura"),
       ("Cuba vue de nuit, en février puis mars 2026.", "Cuba de noche, en febrero y en marzo de 2026.")),
    ('texte', ("Hyperinflation ?", "¿Hiperinflación?"),
       [("Les prix montent très vite et la monnaie nationale perd sa valeur", "Los precios suben deprisa y la moneda nacional pierde valor")],
       ("Le problème", "El problema")),
    ('texte', ("Marché informel", "Mercado informal"),
       [("Échanges en dehors des règles officielles, où se fixe le vrai taux du dollar", "Intercambios fuera de las reglas oficiales, donde se fija el cambio real")],
       ("Définition", "Definición")),
  ],
  ret=("Carburant, monnaie et électricité : la crise touche tout à la fois.",
       "Combustible, moneda y electricidad: la crisis lo alcanza todo a la vez."),
),
dict(
  t=("Les inégalités et les solutions", "Las desigualdades y las soluciones"),
  subs=[
    (("Deux Cuba", "Dos Cubas"),
     ["Ceux qui reçoivent des dollars, par la famille, le tourisme ou le privé, peuvent acheter dans les boutiques en devises ; les autres dépendent d'un salaire en pesos qui ne permet plus de vivre. Les <strong>retraités</strong> et les fonctionnaires sont les plus exposés. L'égalité, fierté de la révolution, se fissure : la société se divise selon l'accès aux devises plus que selon le métier.",
      "Quienes reciben dólares, por la familia, el turismo o el sector privado, pueden comprar en tiendas en divisas; los demás dependen de un sueldo en pesos que ya no da para vivir. Los <strong>jubilados</strong> y los funcionarios son los más expuestos. La igualdad, orgullo de la Revolución, se resquebraja: la sociedad se divide según el acceso a las divisas más que según el oficio."]),
    (("Que faire ?", "¿Qué hacer?"),
     ["Les réformes de 2026 ouvrent la banque, les entreprises publiques et l'investissement au secteur privé. Des économistes recommandent aussi de libérer les producteurs agricoles, d'unifier le taux de change et d'attirer des capitaux. Mais sans carburant et sans <strong>confiance</strong>, les investisseurs hésitent. L'allègement des sanctions américaines, absent pour l'instant, changerait la donne sans tout résoudre. La pression est forte aussi.",
      "Las reformas de 2026 abren la banca, las empresas estatales y la inversión al sector privado. Economistas recomiendan además liberar a los productores agrícolas, unificar el tipo de cambio y atraer capital. Pero sin combustible y sin <strong>confianza</strong>, los inversores dudan. Un alivio de las sanciones estadounidenses, por ahora inexistente, cambiaría la situación sin resolverlo todo. La presión también es fuerte."]),
    (("Pour une copie", "Para una redacción"),
     ["Construis ton analyse autour de la <strong>dépendance</strong> : au sucre, à l'URSS, au Venezuela. Montre que chaque rupture a imposé des réformes puis des retours en arrière. Distingue les causes externes (chute de l'URSS, sanctions) et internes (planification, sous-investissement). Conclus sur la question : la crise de 2026 est-elle plus grave que celle de 1990 ? Les conditions sociales et l'exil sont des arguments.",
      "Construye tu análisis en torno a la <strong>dependencia</strong>: del azúcar, de la URSS, de Venezuela. Muestra que cada ruptura impuso reformas y luego retrocesos. Distingue las causas externas (caída de la URSS, sanciones) e internas (planificación, falta de inversión). Concluye con la pregunta: ¿es la crisis de 2026 más grave que la de 1990? Las condiciones sociales y el exilio son argumentos."]),
  ],
  side=[
    ('lignes', ("Deux crises", "Dos crisis"),
       [(("1990-1993 (PIB)", "1990-1993 (PIB)"), ("≈ -1/3", "≈ -1/3"), 100, '#14213d'), (("2026 (PIB)", "2026 (PIB)"), ("-12 %", "-12 %"), 36, '#b3282d')],
       ("Sur un an ou trois", "En uno o tres años")),
    ('texte', ("Divisas", "Divisas"),
       [("Les devises étrangères donnent accès à des magasins mieux fournis", "Las monedas extranjeras dan acceso a tiendas mejor surtidas"), ('Elle reste très éloignée du taux officiel', 'Muy lejos del cambio oficial'), ("Les prix s'alignent sur lui", 'Los precios siguen ese cambio')],
       ("La clé", "La clave")),
    ('texte', ("Taux de change", "Tipo de cambio"),
       [("Prix d'une monnaie exprimé dans une autre", "Precio de una moneda expresado en otra")],
       ("Définition", "Definición")),
  ],
  ret=("Une économie coupée en deux, qui cherche une sortie.",
       "Una economía partida en dos que busca una salida."),
),
]

MOTS = [('el azúcar', 'le sucre'), ('la escasez', 'la pénurie'), ('el racionamiento', 'le rationnement'), ('el mercado negro', 'le marché noir'),
        ('el apagón', 'la coupure de courant'), ('la divisa', 'la devise étrangère'), ('el turismo', 'le tourisme'), ('la cola', 'la file d\'attente'),
        ('el sueldo', 'le salaire'), ('la recesión', 'la récession')]

ARTICLE = dict(href='../../../../actualites/es/articles/cuba-sanctions-petrole-materiel-militaire-2026.html',
  img=A + 'cuba-sanctions-petrole-materiel-militaire-2026.webp',
  alt=("Des habitants avec des bidons dans une rue", "Vecinos con bidones en una calle"),
  meta=("Cuba · novembre 2026", "Cuba · noviembre de 2026"),
  titre=("Cuba : Washington sanctionne huit entreprises et deux personnes pour du pétrole et du matériel militaire", "Cuba: EE. UU. sanciona a ocho empresas y dos personas por proveer petróleo o material militar"),
  resume=("Les flux de <strong>pétrole</strong> vers l'île sont de plus en plus surveillés (article en français et en espagnol).",
          "Los envíos de <strong>petróleo</strong> a la isla están cada vez más vigilados (artículo en francés y en español)."))

SOURCES = [
  (("2026", "2026"), 'PBS', '#fbe9ea', '#a3232a',
   ("Les réformes de marché votées en juin 2026.", "Las reformas de mercado aprobadas en junio de 2026."),
   'https://www.pbs.org/newshour/world/cuba-passes-sweeping-free-market-reforms-in-biggest-economic-shift-since-revolution', ("PBS : ouvrir la source", "PBS: abrir la fuente")),
  (("2026", "2026"), 'CFR', '#efe6f6', '#6a3490',
   ("La crise et l'exode qu'elle provoque.", "La crisis y el éxodo que provoca."),
   'https://www.cfr.org/articles/inside-cubas-mass-exodus-how-losing-a-quarter-of-the-population-has-changed-the-island', ("CFR : ouvrir la source", "CFR: abrir la fuente")),
  (("Référence", "Referencia"), 'OFAC', '#dff1ee', '#0b6158',
   ("Les sanctions américaines qui pèsent sur l'approvisionnement.", "Las sanciones estadounidenses que pesan en el suministro."),
   'https://ofac.treasury.gov/sanctions-programs-and-country-information/cuba-sanctions', ("OFAC : ouvrir la source", "OFAC: abrir la fuente")),
]
