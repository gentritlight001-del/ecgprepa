"""Grand sujet « L'Amérique latine à l'épreuve du climat » (El Niño 2026-2027), contenu bilingue (fr, es).

Construit par `python3 outils/civi-express/cours/bati.py climat_al` (page dans espagnol/sujets/). Faits au 29 décembre 2026 :
articles du site, OMM (22 décembre et état du climat 2024-2025), ENFEN via Andina, note de l'OEA via phys.org, ACP, presse.
"""
IM = 'images/'
A = '../../../../actualites/es/images/'
M = '../../../../actualites/monde/images/'
G = '../../../hgg/images/'

META = dict(fichier='l-amerique-latine-face-au-climat', langue='espagnol', dossier='sujets', fil=('Amérique latine', "L'Amérique latine et le climat"),
  titre=("L'Amérique latine à l'épreuve du climat · Civilisation hispanophone", "América Latina ante el reto del clima · Civilización hispánica"),
  og="L'Amérique latine à l'épreuve du climat", photo=A + 'equateur-paraguay-el-nino-inondations-2026.webp', pays='Amérique latine', accent='#0e6b5c', gauche=4,
  desc=("Cours complet sur l'Amérique latine et le climat : El Niño 2026-2027, inondations et sécheresses, électricité, agriculture et pêche, glaciers, Amazonie "
        "et politiques climatiques, avec 10 mots pour ta copie. En français et en espagnol."))

HERO = dict(h1size=62,
  kick=('Civilisation hispanophone · Amérique latine', 'Civilización hispánica · América Latina'),
  h1=("L'Amérique latine<br>à l'épreuve du climat", 'América Latina<br>ante el reto del clima'),
  chapo=("Inondations en Équateur, crue historique à Asunción, sécheresse au Panama : fin 2026, l'Amérique latine encaisse un <strong>El Niño</strong> exceptionnel. Au-delà de l'urgence, il révèle la fragilité d'un continent qui pollue peu mais dépend de l'<strong>eau</strong> pour se nourrir, s'éclairer et commercer. Le <strong>climat</strong> devient une question économique, sociale et politique.",
         "Inundaciones en Ecuador, crecida histórica en Asunción, sequía en Panamá: a finales de 2026, América Latina sufre un <strong>El Niño</strong> excepcional. Más allá de la emergencia, revela la fragilidad de un continente que contamina poco, pero depende del <strong>agua</strong> para alimentarse, alumbrarse y comerciar. El <strong>clima</strong> se convierte en una cuestión económica, social y política."),
  quote=("« Les populations et les économies en ressentiront les effets <span style=\"white-space: nowrap\">longtemps après. »</span>",
         "«Las poblaciones y las economías sentirán sus efectos <span style=\"white-space: nowrap\">mucho tiempo después».</span>"),
  qsrc=("Celeste Saulo, météorologue argentine et secrétaire générale de l'Organisation météorologique mondiale, à propos d'El Niño, 22 décembre 2026 (traduit de l'anglais)",
        "Celeste Saulo, meteoróloga argentina y secretaria general de la Organización Meteorológica Mundial, sobre El Niño, 22 de diciembre de 2026 (traducido del inglés)"),
  img=A + 'equateur-paraguay-el-nino-inondations-2026.webp', pos='30% 50%',
  alt=("Dans une rue inondée, des habitants montent dans une barque verte tandis qu'un homme marche dans l'eau avec leurs sacs", "En una calle inundada, varios vecinos suben a una barca verde mientras un hombre camina por el agua con sus bolsas"),
  cap=("Asunción, décembre 2026 : des habitants quittent leur quartier inondé en barque (AP, via Euronews).",
       "Asunción, diciembre de 2026: vecinos abandonan en barca su barrio inundado (AP, vía Euronews)."),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [
    (("Un continent coupé en deux", "Un continente partido en dos"), ("El Niño noie certaines régions et en assèche d'autres au même moment.", "El Niño inunda unas regiones y reseca otras al mismo tiempo.")),
    (("Une facture lourde", "Una factura elevada"), ("Électricité, récoltes, pêche, santé : toute l'économie et la société sont touchées.", "Electricidad, cosechas, pesca, salud: toda la economía y la sociedad se ven afectadas.")),
    (("Un défi durable", "Un reto duradero"), ("Glaciers, Amazonie, inégalités : le climat pèse bien au-delà d'un seul épisode.", "Glaciares, Amazonia, desigualdades: el clima pesa mucho más allá de un solo episodio.")),
  ]),
)

CHAPS = [
dict(
  t=("El Niño, le grand dérèglement", "El Niño, la gran alteración"),
  subs=[
    (("Un océan plus chaud déplace les pluies très loin", "Un océano más cálido desplaza las lluvias muy lejos"),
     ["Tous les deux à sept ans, les eaux du <strong>Pacifique</strong> équatorial se réchauffent et les alizés faiblissent : les pluies se déplacent. Des pêcheurs péruviens avaient remarqué ce courant chaud autour de Noël et l'avaient appelé <strong>El Niño</strong>, l'Enfant Jésus. C'est un cycle naturel, mais il se superpose désormais à une planète plus chaude, ce qui aggrave ses effets.",
      "Cada dos a siete años, las aguas del <strong>Pacífico</strong> ecuatorial se calientan y los vientos alisios se debilitan: las lluvias se desplazan. Unos pescadores peruanos observaron esta corriente cálida hacia Navidad y la llamaron <strong>El Niño</strong>, por el Niño Jesús. Es un ciclo natural, pero ahora se suma a un planeta más caliente, lo que agrava sus efectos."]),
    (("Le continent est coupé en deux : trop d'eau ou pas assez", "El continente se parte en dos: agua de más o de menos"),
     ["Sur la côte de l'Équateur et du nord du Pérou, comme dans le bassin du <strong>Río de la Plata</strong>, les pluies redoublent. À l'inverse, l'Amérique centrale, le nord de l'Amérique du Sud et une partie de l'<strong>Amazonie</strong> manquent d'eau. Un même phénomène produit donc, le même mois, des <strong>inondations</strong> et des <strong>sécheresses</strong>, ce qui complique la réponse des États.",
      "En la costa de Ecuador y del norte de Perú, así como en la cuenca del <strong>Río de la Plata</strong>, las lluvias se intensifican. En cambio, Centroamérica, el norte de Sudamérica y parte de la <strong>Amazonia</strong> se quedan sin agua. Un mismo fenómeno provoca así, en el mismo mes, <strong>inundaciones</strong> y <strong>sequías</strong>, lo que complica la respuesta de los Estados."]),
    (("L'épisode de 2026-2027 sort de l'ordinaire", "El episodio de 2026-2027 se sale de lo normal"),
     ["L'Organisation météorologique mondiale parle d'un épisode <strong>exceptionnel</strong> : en novembre 2026, le Pacifique central dépassait la normale de 3,2 °C. Le pic est attendu vers <strong>janvier 2027</strong>, avant un affaiblissement. Au Pérou, les experts prévoient pourtant un réchauffement côtier jusqu'en juillet 2027, et les dégâts sur les récoltes se paieront encore des mois plus tard.",
      "La Organización Meteorológica Mundial habla de un episodio <strong>excepcional</strong>: en noviembre de 2026, el Pacífico central superaba la media en 3,2 °C. El máximo se espera hacia <strong>enero de 2027</strong>, antes de un debilitamiento. En Perú, sin embargo, los expertos prevén un calentamiento costero hasta julio de 2027, y los daños a las cosechas se pagarán meses después."]),
  ],
  side=[
    ('lignes', ("Pacifique central : écart prévu", "Pacífico central: anomalía prevista"), [
       (("Janvier 2027", "Enero de 2027"), ("+3,7 °C", "+3,7 °C"), 100, '#b3282d'),
       (("Février 2027", "Febrero de 2027"), ("+3,4 °C", "+3,4 °C"), 92, '#c2570f'),
       (("Mars 2027", "Marzo de 2027"), ("+2,8 °C", "+2,8 °C"), 76, '#c77a0a')],
       ("OMM, 22 décembre 2026", "OMM, 22 de diciembre de 2026")),
    ('texte', ("Ne pas confondre", "No confundir"), [
       ("<b>El Niño</b> : phase chaude du Pacifique, quelques mois", "<b>El Niño</b>: fase cálida del Pacífico, unos meses"),
       ("<b>La Niña</b> : phase froide, aux effets souvent opposés", "<b>La Niña</b>: fase fría, con efectos a menudo opuestos"),
       ("<b>Réchauffement</b> : hausse durable due aux gaz à effet de serre", "<b>Calentamiento</b>: subida duradera causada por los gases de efecto invernadero")],
       ("Organisation météorologique mondiale", "Organización Meteorológica Mundial")),
  ],
  ret=("El Niño n'est pas le changement climatique, mais il frappe un continent déjà réchauffé, et cette fois avec une force exceptionnelle.",
       "El Niño no es el cambio climático, pero golpea a un continente ya recalentado, y esta vez con una fuerza excepcional."),
),
dict(
  t=("Sous les eaux", "Bajo el agua"),
  subs=[
    (("En Équateur, la pluie devient un état d'urgence", "En Ecuador, la lluvia se vuelve emergencia nacional"),
     ["Depuis août 2026, la côte équatorienne subit des pluies diluviennes. Glissements de terrain, ponts effondrés, logements et écoles détruits : le président Daniel Noboa décrète l'<strong>état d'urgence national</strong> le 13 décembre. À Noël, la boue tue encore dans la province d'Esmeraldas, et une <strong>fuite de pétrole</strong> souille les rivières. Les maisons bâties sur les pentes partent les premières.",
      "Desde agosto de 2026, la costa ecuatoriana sufre lluvias torrenciales. Deslizamientos, puentes caídos, viviendas y escuelas destruidas: el presidente Daniel Noboa declara la <strong>emergencia nacional</strong> el 13 de diciembre. En Navidad, el lodo vuelve a matar en la provincia de Esmeraldas, y una <strong>fuga de petróleo</strong> contamina los ríos. Las casas levantadas en las laderas son las primeras en caer."]),
    (("Au Paraguay, le fleuve bat un record vieux de 1983", "En Paraguay, el río bate un récord de 1983"),
     ["Fin décembre, le fleuve Paraguay dépasse à Asunción son niveau de 1983, et des dizaines de milliers de personnes sont <strong>évacuées</strong>. Le président Pedro Alliana déclare la <strong>catastrophe climatique</strong>. En Argentine, au Pérou et en Bolivie, crues et coulées de boue se multiplient la même semaine : au Pérou, l'une d'elles ensevelit des bus sur la route interocéanique.",
      "A finales de diciembre, el río Paraguay supera en Asunción su nivel de 1983, y decenas de miles de personas son <strong>evacuadas</strong>. El presidente Pedro Alliana declara la <strong>catástrofe climática</strong>. En Argentina, Perú y Bolivia, crecidas y aludes se multiplican la misma semana: en Perú, uno de ellos sepulta autobuses en la carretera interoceánica."]),
    (("Après l'eau viennent les maladies", "Tras el agua llegan las enfermedades"),
     ["L'eau stagnante et la chaleur favorisent le moustique de la <strong>dengue</strong>. Le Pérou, où la maladie a fortement progressé, décrète le 13 décembre une <strong>urgence sanitaire</strong> de 90 jours. La leptospirose et les diarrhées menacent aussi les sinistrés. La catastrophe climatique devient une crise de santé publique, qui pèse sur des hôpitaux déjà saturés et sur les familles modestes.",
      "El agua estancada y el calor favorecen al mosquito del <strong>dengue</strong>. Perú, donde la enfermedad ha avanzado con fuerza, decreta el 13 de diciembre una <strong>emergencia sanitaria</strong> de 90 días. La leptospirosis y las diarreas también amenazan a los damnificados. La catástrofe climática se vuelve crisis de salud pública, que recae en hospitales ya saturados y en las familias humildes."]),
  ],
  side=[
    ('lignes', ("Le fleuve Paraguay à Asunción", "El río Paraguay en Asunción"), [
       (("Record de 1983", "Récord de 1983"), ("9,01 m", "9,01 m"), 93, '#9db4de'),
       (("27 décembre 2026", "27 de diciembre de 2026"), ("9,17 m", "9,17 m"), 95, '#1f4e96'),
       (("Niveau annoncé", "Nivel previsto"), ("9,70 m", "9,70 m"), 100, '#b3282d')],
       ("Infobae, 27 décembre 2026", "Infobae, 27 de diciembre de 2026")),
    ('texte', ("En Équateur, depuis août", "En Ecuador, desde agosto"), [
       ("<b>108</b> morts au 26 décembre", "<b>108</b> muertos a 26 de diciembre"),
       ("Plus de <b>92 000</b> logements endommagés", "Más de <b>92.000</b> viviendas dañadas"),
       ("<b>22</b> ponts effondrés", "<b>22</b> puentes derrumbados"),
       ("Plus de <b>373 000</b> personnes touchées", "Más de <b>373.000</b> personas afectadas")],
       ("Gestion des risques d'Équateur, via l'ONU", "Gestión de Riesgos de Ecuador, vía la ONU")),
  ],
  ret=("Les inondations détruisent d'abord les quartiers pauvres, puis se prolongent en crise sanitaire.",
       "Las inundaciones destruyen primero los barrios pobres y luego se prolongan en una crisis sanitaria."),
),
dict(
  t=("La soif", "La sed"),
  subs=[
    (("Dans le Corridor sec, la sécheresse signifie la faim", "En el Corredor Seco, la sequía significa hambre"),
     ["Du Guatemala au Nicaragua, le <strong>Corredor Seco</strong> fait vivre des familles de petits paysans qui cultivent maïs et haricots pour se nourrir. Quand la pluie manque, la récolte est perdue et il n'y a aucune épargne pour compenser. Une <strong>crise alimentaire</strong> est redoutée en 2027, qui pousserait à l'<strong>émigration</strong>.",
      "De Guatemala a Nicaragua, el <strong>Corredor Seco</strong> da de comer a familias de pequeños campesinos que cultivan maíz y frijoles para subsistir. Cuando falta la lluvia, se pierde la cosecha y no hay ahorros para compensar. Se teme una <strong>crisis alimentaria</strong> en 2027, que empujaría a muchos a la <strong>emigración</strong>."]),
    (("En Amazonie, la sécheresse isole et brûle", "En la Amazonia, la sequía aísla y quema"),
     ["Les fleuves sont les routes de l'<strong>Amazonie</strong> : quand ils baissent, des villages sont coupés du monde, les poissons meurent et les <strong>incendies</strong> gagnent. Ces dernières années, le Rio Negro est tombé à Manaus à des niveaux jamais vus. Pour début 2027, les prévisions annoncent de nouveau moins de pluie.",
      "Los ríos son las carreteras de la <strong>Amazonia</strong>: cuando bajan, hay pueblos que quedan incomunicados, los peces mueren y los <strong>incendios</strong> avanzan. En los últimos años, el Río Negro ha caído en Manaos a niveles nunca vistos. Para principios de 2027 se anuncia de nuevo menos lluvia, sobre una selva que no ha tenido tiempo de recuperarse."]),
    (("Le canal de Panama a besoin de pluie pour commercer", "El canal de Panamá necesita lluvia para comerciar"),
     ["Chaque navire qui franchit le canal consomme de l'eau douce du lac <strong>Gatún</strong>, qui alimente aussi la population. Après un mois de novembre 2026 le plus sec de ses archives, l'Autorité du canal réduit dès le 27 décembre l'enfoncement autorisé : les grands navires doivent charger moins. La sécheresse touche ainsi le <strong>commerce mondial</strong>.",
      "Cada barco que cruza el canal gasta agua dulce del lago <strong>Gatún</strong>, que además abastece a la población. Tras el noviembre más seco de sus registros, en 2026, la Autoridad del Canal reduce desde el 27 de diciembre el calado permitido: los grandes buques deben cargar menos. Una sequía local repercute así en el <strong>comercio mundial</strong>."]),
  ],
  side=[
    ('texte', ("Corridor sec : ce que l'on redoute", "Corredor Seco: lo que se teme"), [
       ("Jusqu'à <b>80 %</b> de pluie en moins par endroits", "Hasta un <b>80 %</b> menos de lluvia en algunas zonas"),
       ("De <b>500 000 à 750 000</b> personnes en crise alimentaire aiguë", "Entre <b>500.000 y 750.000</b> personas en crisis alimentaria aguda")],
       ("Note de l'OEA, 27 octobre 2026 (projection)", "Nota de la OEA, 27 de octubre de 2026 (proyección)")),
    ('lignes', ("Canal : passages par jour", "Canal: tránsitos diarios"), [
       (("Temps normal", "En tiempos normales"), ("36", "36"), 100, '#9db4de'),
       (("Au plus bas, 2023-2024", "Mínimo, 2023-2024"), ("22", "22"), 61, '#b3282d'),
       (("Début 2027, prévu", "Principios de 2027"), ("32", "32"), 89, '#1f4e96')],
       ("Autorité du canal de Panama", "Autoridad del Canal de Panamá")),
  ],
  ret=("Le manque d'eau menace à la fois l'assiette des paysans, la forêt et les routes du commerce.",
       "La falta de agua amenaza a la vez el plato de los campesinos, la selva y las rutas del comercio."),
),
dict(
  t=("L'économie sous tension", "La economía bajo presión"),
  subs=[
    (("Quand l'eau manque, la lumière s'éteint", "Cuando falta agua, se apaga la luz"),
     ["L'Amérique latine tire près de la moitié de son électricité des <strong>barrages</strong> : un atout pour le climat, une fragilité en cas de sécheresse. En 2024, l'Équateur a subi de longues <strong>coupures</strong> et Bogotá a rationné l'eau pendant un an. Fin 2026, l'opérateur du réseau colombien prévient qu'un rationnement de l'électricité est possible en 2027.",
      "América Latina obtiene casi la mitad de su electricidad de las <strong>represas</strong>: una ventaja para el clima y una fragilidad en caso de sequía. En 2024, Ecuador sufrió largos <strong>apagones</strong> y Bogotá racionó el agua durante un año. A finales de 2026, Colombia teme un racionamiento en 2027."]),
    (("L'agriculture et la pêche paient la note", "La agricultura y la pesca pagan la factura"),
     ["Les exportations de la région dépendent du ciel : soja, maïs, café, cacao, bananes. Trop d'eau pourrit les racines et coupe les routes, pas assez grille les récoltes. Au Pérou, géant de la <strong>farine de poisson</strong>, l'eau chaude pousse l'<strong>anchois</strong> vers les profondeurs : en 2023 déjà, la première saison de pêche avait été annulée.",
      "Las exportaciones de la región dependen del cielo: soja, maíz, café, cacao, plátanos. El exceso de agua pudre las raíces y corta las carreteras, y la falta agosta las cosechas. En Perú, gigante de la <strong>harina de pescado</strong>, el agua caliente empuja a la <strong>anchoveta</strong> hacia las profundidades: ya en 2023 se canceló la primera temporada de pesca."]),
    (("La facture frappe les budgets et les prix", "La factura golpea presupuestos y precios"),
     ["Reconstruire les ponts, soigner les malades, aider les sinistrés : les dépenses montent alors que les recettes baissent. Les prix des <strong>aliments</strong> peuvent flamber, ce qui frappe surtout les ménages pauvres, qui y consacrent une grande part de leur revenu. L'épisode de 1997-1998 avait coûté au Pérou environ 3,5 milliards de dollars, plus de 6 % de son <strong>PIB</strong>.",
      "Reconstruir puentes, curar a los enfermos, ayudar a los damnificados: el gasto sube mientras los ingresos bajan. Los precios de los <strong>alimentos</strong> pueden dispararse, lo que afecta sobre todo a los hogares pobres, que les dedican buena parte de sus ingresos. El episodio de 1997-1998 le costó a Perú unos 3.500 millones de dólares, más del 6 % de su <strong>PIB</strong>."]),
  ],
  side=[
    ('fig', G + 'barrage-itaipu.webp', ("Vue aérienne du barrage d'Itaipu, ses déversoirs ouverts sur le Paraná", "Vista aérea de la represa de Itaipú, con los aliviaderos abiertos sobre el Paraná"),
       ("Itaipu, sur le Paraná : le barrage binational du Brésil et du Paraguay.", "Itaipú, sobre el Paraná: la represa binacional de Brasil y Paraguay.")),
    ('lignes', ("Coupures en Équateur, par jour, 2024", "Apagones en Ecuador, por día, 2024"), [
       (("Avril", "Abril"), ("8 h", "8 h"), 57, '#c77a0a'),
       (("Fin octobre", "Finales de octubre"), ("14 h", "14 h"), 100, '#b3282d'),
       (("Novembre", "Noviembre"), ("6 h", "6 h"), 43, '#9db4de')],
       ("Primicias (Équateur), 2024", "Primicias (Ecuador), 2024")),
  ],
  ret=("Le climat n'est pas qu'une affaire d'environnement : il touche l'énergie, les exportations, les prix et la croissance.",
       "El clima no es solo un asunto de medio ambiente: afecta a la energía, las exportaciones, los precios y el crecimiento."),
),
dict(
  t=("Un défi qui dépasse El Niño", "Un reto que va más allá de El Niño"),
  subs=[
    (("La région pollue peu, mais subit beaucoup", "La región contamina poco, pero sufre mucho"),
     ["L'Amérique latine émet moins d'un dixième des <strong>gaz à effet de serre</strong> mondiaux. Elle en paie pourtant le prix fort : canicules, inondations comme celles du sud du Brésil en 2024, ouragans comme <strong>Melissa</strong> en Jamaïque en 2025. Près de la moitié de ses émissions viennent de l'agriculture et de la <strong>déforestation</strong>, bien plus que dans les pays riches, où dominent l'énergie, l'industrie et les transports.",
      "América Latina emite menos de una décima parte de los <strong>gases de efecto invernadero</strong> del mundo. Sin embargo, paga un precio alto: olas de calor, inundaciones como las del sur de Brasil en 2024, huracanes como <strong>Melissa</strong> en Jamaica en 2025. Casi la mitad de sus emisiones proviene de la agricultura y la <strong>deforestación</strong>, mucho más que en los países ricos."]),
    (("Les glaciers des Andes sont un réservoir qui fond", "Los glaciares andinos, una reserva que se derrite"),
     ["Les <strong>glaciers</strong> andins fournissent de l'eau à environ 90 millions de personnes, surtout en saison sèche. Or ils reculent vite : en 2024, le Venezuela a perdu son dernier glacier. Le Pérou, qui en abrite beaucoup, a perdu plus de la moitié de sa surface glaciaire depuis 1962. La fonte gonfle d'abord les rivières, puis elle les tarit. Pour les villes et les champs des Andes, c'est l'<strong>eau potable</strong>, l'irrigation et l'électricité de demain qui sont en jeu.",
      "Los <strong>glaciares</strong> andinos aportan agua a unos 90 millones de personas, sobre todo en la estación seca. Pero retroceden deprisa: en 2024, Venezuela perdió su último glaciar. Perú, que concentra muchos de ellos, ha perdido más de la mitad de su superficie glaciar desde 1962. El deshielo primero hincha los ríos y después los deja sin caudal. Para las ciudades y los campos de los Andes, están en juego el <strong>agua potable</strong>, el riego y la electricidad de mañana."]),
    (("L'Amazonie est fragile, mais pas condamnée", "La Amazonia es frágil, pero no está condenada"),
     ["La forêt stocke d'immenses quantités de carbone. L'élevage, l'orpaillage et les incendies la fragilisent, et des scientifiques redoutent un <strong>point de bascule</strong> au-delà duquel elle tournerait à la savane. Une bonne nouvelle pourtant : au Brésil, la déforestation est tombée en 2025-2026 à son plus bas niveau depuis le début des mesures, en 1988. Les politiques publiques peuvent donc agir, et protéger la forêt, c'est aussi protéger les pluies du continent.",
      "La selva almacena enormes cantidades de carbono. La ganadería, la minería ilegal de oro y los incendios la debilitan, y hay científicos que temen un <strong>punto de no retorno</strong> a partir del cual se convertiría en sabana. Hay, sin embargo, una buena noticia: en Brasil, la deforestación cayó en 2025-2026 a su nivel más bajo desde que se mide, en 1988. Las políticas públicas pueden actuar, y proteger la selva es también proteger las lluvias del continente."]),
  ],
  side=[
    ('fig', G + 'lac-titicaca-satellite.webp', ("Vue satellite du lac Titicaca entre l'altiplano ocre et la cordillère enneigée", "Vista satelital del lago Titicaca entre el altiplano ocre y la cordillera nevada"),
       ("Le lac Titicaca et la cordillère enneigée vus par satellite (NASA, 2024).", "El lago Titicaca y la cordillera nevada vistos desde satélite (NASA, 2024).")),
    ('lignes', ("Amazonie brésilienne : km² déboisés", "Amazonia brasileña: km² deforestados"), [
       (("Moyenne 2019-2022", "Media 2019-2022"), ("11 600", "11.600"), 100, '#b3282d'),
       (("2024-2025", "2024-2025"), ("5 731", "5.731"), 49, '#c77a0a'),
       (("2025-2026", "2025-2026"), ("3 335", "3.335"), 29, '#0e6b5c')],
       ("INPE (estimation pour 2025-2026)", "INPE (estimación para 2025-2026)")),
    ('pers', M + 'monde-raoni-metuktire-mort-2026.webp', ("Portrait du chef Raoni avec sa coiffe de plumes jaunes", "Retrato del jefe Raoni con su tocado de plumas amarillas"),
       ("<b>Raoni Metuktire</b>, chef kayapó mort le 14 décembre 2026, avait fait de la défense de l'Amazonie une cause mondiale.", "<b>Raoni Metuktire</b>, jefe kayapó fallecido el 14 de diciembre de 2026, hizo de la defensa de la Amazonia una causa mundial.")),
  ],
  ret=("Le continent subit un réchauffement qu'il a peu causé, mais il peut agir sur ses propres forêts.",
       "El continente sufre un calentamiento que apenas ha causado, pero puede actuar sobre sus propios bosques."),
),
dict(
  t=("Agir : qui fait quoi ?", "Actuar: ¿quién hace qué?"),
  subs=[
    (("Prévenir coûte moins cher que reconstruire", "Prevenir cuesta menos que reconstruir"),
     ["Les <strong>alertes précoces</strong> sauvent des vies : prévisions, digues, évacuations, stocks de médicaments. Le Pérou déclare l'urgence sanitaire avant le pic des pluies ; le service météo mexicain teste les outils de prévision de Google. Mais beaucoup d'États manquent d'argent, et l'<strong>urbanisation</strong> sans plan, sur des pentes ou des berges, multiplie les victimes.",
      "Las <strong>alertas tempranas</strong> salvan vidas: predicciones, diques, evacuaciones, reservas de medicamentos. Perú declara la emergencia sanitaria antes del pico de las lluvias; el servicio meteorológico mexicano prueba las herramientas de predicción de Google. Pero a muchos Estados les falta dinero, y la <strong>urbanización</strong> sin plan, en laderas o riberas, multiplica las víctimas."]),
    (("Les gouvernements sont tiraillés entre climat et revenus", "Los gobiernos, entre el clima y los ingresos"),
     ["Le Brésil de <strong>Lula</strong> se veut le porte-voix du climat et a accueilli la COP30 à Belém en 2025, tout en autorisant la recherche de pétrole au large de l'Amazone. L'Argentine de <strong>Javier Milei</strong> met en doute le réchauffement d'origine humaine et mise sur le gaz. Les Équatoriens, eux, ont voté en 2023 pour laisser sous terre le pétrole du Yasuní.",
      "El Brasil de <strong>Lula</strong> quiere ser la voz del clima y acogió la COP30 en Belém en 2025, a la vez que autoriza la búsqueda de petróleo frente al Amazonas. La Argentina de <strong>Javier Milei</strong> pone en duda que el calentamiento sea obra humana y apuesta por el gas. Los ecuatorianos, en cambio, votaron en 2023 dejar bajo tierra el petróleo del Yasuní."]),
    (("L'argent du climat reste le nerf de la guerre", "El dinero del clima sigue siendo la clave"),
     ["La région demande aux pays riches, principaux responsables, de payer une part de l'<strong>adaptation</strong>. À Belém, le Brésil lance un fonds qui récompense la conservation des <strong>forêts tropicales</strong>, encore loin de son objectif. Un an plus tard, à Antalya, la COP31 s'achève sans accord, sur fond de bras de fer autour des énergies fossiles. L'adaptation, elle, ne peut plus attendre.",
      "La región pide a los países ricos, principales responsables, que paguen parte de la <strong>adaptación</strong>. En Belém, Brasil lanza un fondo que premia la conservación de los <strong>bosques tropicales</strong>, todavía lejos de su objetivo. Un año después, en Antalya, la COP31 termina sin acuerdo, con un pulso en torno a las energías fósiles. La adaptación, en cambio, no puede esperar."]),
  ],
  side=[
    ('fig', M + 'cop31-antalya-echec-energies-fossiles-2026.webp', ("Des délégués réunis sur la scène de la COP31 à Antalya sous un grand écran bleu", "Delegados reunidos en el escenario de la COP31 de Antalya bajo una gran pantalla azul"),
       ("Antalya, novembre 2026 : la COP31 s'achève sans accord d'ensemble (UN News).", "Antalya, noviembre de 2026: la COP31 termina sin un acuerdo global (UN News).")),
    ('lignes', ("Fonds pour les forêts, en milliards de $", "Fondo para los bosques, en miles de millones de $"), [
       (("Objectif total", "Objetivo total"), ("125", "125"), 100, '#9db4de'),
       (("Part publique visée", "Parte pública buscada"), ("25", "25"), 20, '#1f4e96'),
       (("Promis à la COP30", "Prometido en la COP30"), ("≈ 6,7", "≈ 6,7"), 6, '#0e6b5c')],
       ("Mongabay, novembre 2025", "Mongabay, noviembre de 2025")),
  ],
  ret=("Entre urgence, besoin de revenus et manque d'argent, l'Amérique latine cherche encore sa stratégie climatique.",
       "Entre la urgencia, la necesidad de ingresos y la falta de dinero, América Latina aún busca su estrategia climática."),
),
]

MOTS = [
    ('el cambio climático', 'le changement climatique'), ('la sequía', 'la sécheresse'),
    ('las inundaciones', 'les inondations'), ('el deshielo de los glaciares', 'la fonte des glaciers'),
    ('la deforestación', 'la déforestation'), ('los gases de efecto invernadero', 'les gaz à effet de serre'),
    ('las represas', 'les barrages'), ('la inseguridad alimentaria', "l'insécurité alimentaire"),
    ('la alerta temprana', "l'alerte précoce"), ('hacer frente a', 'faire face à'),
]

ARTICLE = dict(
  href=A.replace('images/', 'articles/') + 'equateur-paraguay-el-nino-inondations-2026.html',
  img=A + 'equateur-paraguay-el-nino-inondations-2026.webp',
  alt=("Des habitants montent dans une barque dans une rue inondée", "Vecinos suben a una barca en una calle inundada"),
  meta=('Amérique du Sud · décembre 2026', 'Sudamérica · diciembre de 2026'),
  titre=("El Niño : plus de 100 morts en Équateur, crue record à Asunción, l'Amérique du Sud inondée",
         "El Niño: más de 100 muertos en Ecuador y crecida récord en Asunción"),
  resume=("La dernière semaine de <strong>2026</strong> : glissements de terrain, fleuve Paraguay au plus haut et milliers d'<strong>évacués</strong>.",
          "La última semana de <strong>2026</strong>: deslizamientos, el río Paraguay en máximos y miles de <strong>evacuados</strong>."),
)

SOURCES = [
  (('27 déc. 2026', '27 dic. 2026'), 'Infobae', '#fbe7e3', '#a3321f',
   ("La crue du fleuve <strong>Paraguay</strong> dépasse son maximum historique à Asunción.", "La crecida del río <strong>Paraguay</strong> supera su máximo histórico en Asunción."),
   'https://www.infobae.com/america/america-latina/2026/12/27/la-crecida-del-rio-paraguay-sigue-fuera-de-control-supero-su-maximo-historico-y-preven-que-llegue-a-970-metros-en-asuncion/',
   ('Infobae : la crecida', 'Infobae: la crecida')),
  (('22 déc. 2026', '22 dic. 2026'), 'OMM', '#e3ebf8', '#1f4e96',
   ("Un <strong>El Niño exceptionnel</strong> approche de son pic ; ses effets dureront en 2027.", "Un <strong>El Niño excepcional</strong> se acerca a su máximo; sus efectos durarán en 2027."),
   'https://wmo.int/media/news/exceptional-el-nino-nears-its-peak-impacts-will-persist-2027',
   ('OMM : Exceptional El Niño nears its peak (en anglais)', 'OMM: Exceptional El Niño nears its peak (en inglés)')),
  (('18 mai 2026', '18 may. 2026'), 'OMM', '#e3f3e8', '#15803d',
   ("L'état du climat en <strong>Amérique latine</strong> et dans les Caraïbes : chaleur, eau, glaciers.", "El estado del clima en <strong>América Latina</strong> y el Caribe: calor, agua, glaciares."),
   'https://wmo.int/media/press-release/rising-land-and-ocean-temperatures-wilder-water-cycle-glacier-retreat-hit-latin-america-and',
   ('OMM : le rapport 2025 (en anglais)', 'OMM: el informe 2025 (en inglés)')),
]
