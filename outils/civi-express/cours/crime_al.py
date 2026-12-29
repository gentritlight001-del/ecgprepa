"""Grand sujet « L'Amérique latine face au crime organisé », contenu bilingue (fr, es).

Construit par `python3 outils/civi-express/cours/bati.py crime_al` (page dans espagnol/sujets/). Faits au 29 décembre 2026 :
InSight Crime (bilan des homicides 2025, GameChangers 2026), Rapport mondial sur les drogues 2026 via Infobae, Infobae Pérou,
La República (Équateur), Institut péruvien d'économie, BID, articles du site. Le modèle salvadorien a son propre sujet.
"""
IM = 'images/'
A = '../../../../actualites/es/images/'

META = dict(fichier='l-amerique-latine-face-au-crime-organise', langue='espagnol', dossier='sujets', fil=('Amérique latine', 'Le crime organisé'),
  titre=("L'Amérique latine face au crime organisé · Civilisation hispanophone", "América Latina ante el crimen organizado · Civilización hispánica"),
  og="L'Amérique latine face au crime organisé", photo=A + 'mx-chapo-isidro-arrestation-2026.webp', pays='Amérique latine', accent='#7a2440', gauche=4,
  desc=("Cours complet sur le crime organisé en Amérique latine : violence, cocaïne, extorsion, or illégal, cartels, Équateur, corruption, états d'urgence, "
        "méga-prisons et pression des États-Unis, avec 10 mots pour ta copie. En français et en espagnol."))

HERO = dict(h1size=62,
  kick=('Civilisation hispanophone · Amérique latine', 'Civilización hispánica · América Latina'),
  h1=("L'Amérique latine<br>face au crime organisé", 'América Latina<br>ante el crimen organizado'),
  chapo=("Cartels, gangs, extorsion, or illégal : le <strong>crime organisé</strong> pèse sur la vie de millions de Latino-Américains et s'impose dans les campagnes électorales. Il nourrit une course aux réponses musclées, des états d'urgence aux méga-prisons, et un bras de fer avec Washington sur la <strong>souveraineté</strong> des États.",
         "Cárteles, pandillas, extorsión, oro ilegal: el <strong>crimen organizado</strong> pesa sobre la vida de millones de latinoamericanos y se impone en las campañas electorales. Alimenta una carrera hacia la mano dura, de los estados de emergencia a las megacárceles, y un pulso con Washington por la <strong>soberanía</strong> de los Estados."),
  quote=("« La souveraineté <span style=\"white-space: nowrap\">ne se vend pas. »</span>", "«La soberanía <span style=\"white-space: nowrap\">no se vende».</span>"),
  qsrc=("Claudia Sheinbaum, présidente du Mexique, en refusant l'envoi de troupes américaines contre les cartels, mai 2025",
        "Claudia Sheinbaum, presidenta de México, al rechazar el envío de tropas estadounidenses contra los cárteles, mayo de 2025"),
  img=A + 'mx-chapo-isidro-arrestation-2026.webp', pos='50% 40%',
  alt=("Un homme menotté, les yeux masqués, encadré par des militaires mexicains devant un véhicule", "Un hombre esposado, con los ojos cubiertos, custodiado por militares mexicanos ante un vehículo"),
  cap=("Novembre 2026 : l'armée mexicaine capture « Chapo Isidro », l'un des fugitifs les plus recherchés par le FBI (via France 24).",
       "Noviembre de 2026: el Ejército mexicano captura a «Chapo Isidro», uno de los fugitivos más buscados por el FBI (vía France 24)."),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [
    (("Des trafics multiples", "Negocios múltiples"), ("Cocaïne, extorsion, or illégal : les bandes diversifient leurs revenus.", "Cocaína, extorsión, oro ilegal: las bandas diversifican sus ingresos.")),
    (("Une violence qui se déplace", "Una violencia que se desplaza"), ("Des pays jadis calmes basculent, comme l'Équateur.", "Países antes tranquilos dan un vuelco, como Ecuador.")),
    (("La force ne suffit pas", "La fuerza no basta"), ("Si l'argent et la corruption restent intacts, le crime se réorganise.", "Si el dinero y la corrupción siguen intactos, el crimen se reorganiza.")),
  ]),
)

CHAPS = [
dict(
  t=("Une violence hors norme", "Una violencia fuera de lo normal"),
  subs=[
    (("La région la plus meurtrière du monde", "La región más mortífera del mundo"),
     ["L'Amérique latine et les Caraïbes comptent environ <strong>8 %</strong> de la population mondiale, mais près d'un <strong>homicide</strong> sur trois. En 2025, au moins 108 838 personnes y ont été assassinées : le taux médian atteint 17,6 pour 100 000 habitants, quand la moyenne mondiale tourne autour de 6. La violence y est devenue un problème durable, au cœur des débats politiques.",
      "América Latina y el Caribe reúnen alrededor del <strong>8 %</strong> de la población mundial, pero cerca de un <strong>homicidio</strong> de cada tres. En 2025 fueron asesinadas allí al menos 108.838 personas: la tasa mediana alcanza 17,6 por cada 100.000 habitantes, cuando la media mundial ronda 6. La violencia se ha vuelto un problema duradero, en el centro del debate político."]),
    (("Une moyenne qui cache des écarts immenses", "Una media que esconde diferencias enormes"),
     ["Tout sépare les pays. <strong>Haïti</strong>, livré aux gangs, et l'Équateur sont les plus violents ; le Salvador affiche à l'inverse un taux très bas, mais tiré de données officielles incomplètes. L'Argentine et le Chili restent relativement épargnés, tandis que la Colombie, le Mexique et le Brésil demeurent très touchés. Il n'y a pas une, mais plusieurs <strong>violences</strong> latino-américaines.",
      "Los países no se parecen en nada. <strong>Haití</strong>, en manos de las bandas, y Ecuador son los más violentos; El Salvador exhibe, en cambio, una tasa muy baja, pero basada en datos oficiales incompletos. Argentina y Chile siguen relativamente a salvo, mientras Colombia, México y Brasil siguen muy afectados. No hay una, sino varias <strong>violencias</strong> latinoamericanas."]),
    (("Moins de meurtres ne veut pas dire moins de crime", "Menos asesinatos no significa menos crimen"),
     ["En 2025, les homicides reculent dans la région, notamment au Mexique (près de 20 % de moins) et au Brésil. Mais le centre de recherche <strong>InSight Crime</strong> prévient que les économies criminelles continuent de grandir. Un groupe qui domine seul un territoire peut tuer moins tout en rançonnant davantage. Les <strong>disparitions</strong> et l'extorsion ne se lisent pas dans le taux d'homicides.",
      "En 2025, los homicidios retroceden en la región, sobre todo en México (casi un 20 % menos) y en Brasil. Pero el centro de investigación <strong>InSight Crime</strong> advierte de que las economías criminales siguen creciendo. Un grupo que domina solo un territorio puede matar menos y extorsionar más. Las <strong>desapariciones</strong> y la extorsión no se ven en la tasa de homicidios."]),
  ],
  side=[
    ('lignes', ("Homicides pour 100 000 habitants", "Homicidios por cada 100.000 habitantes"), [
       (("Haïti (janvier à novembre)", "Haití (enero a noviembre)"), ("68", "68"), 100, '#b3282d'),
       (("Équateur", "Ecuador"), ("50,9", "50,9"), 75, '#b3282d'),
       (("Colombie", "Colombia"), ("25,8", "25,8"), 38, '#c2570f'),
       (("Mexique", "México"), ("15,4", "15,4"), 23, '#c77a0a'),
       (("Chili", "Chile"), ("5,4", "5,4"), 8, '#0e6b5c')],
       ("InSight Crime, bilan 2025", "InSight Crime, balance de 2025")),
    ('texte', ("Ce que le taux ne dit pas", "Lo que la tasa no dice"), [
       ("Les <b>disparus</b>, dont le corps n'est jamais retrouvé", "Los <b>desaparecidos</b>, cuyo cuerpo nunca aparece"),
       ("Les <b>déplacés</b> qui fuient leur quartier ou leur village", "Los <b>desplazados</b> que huyen de su barrio o de su pueblo")],
       ("À nuancer dans une copie", "Un matiz para tu redacción")),
  ],
  ret=("La région est la plus violente du monde, mais avec de très grands écarts d'un pays à l'autre.",
       "La región es la más violenta del mundo, pero con diferencias muy grandes entre países."),
),
dict(
  t=("Des trafics qui se multiplient", "Negocios que se multiplican"),
  subs=[
    (("La cocaïne bat tous ses records", "La cocaína bate todos los récords"),
     ["La <strong>Colombie</strong>, le Pérou et la Bolivie sont les grands producteurs. Selon l'ONU, la production mondiale de cocaïne a atteint environ 4 100 tonnes en 2024, du jamais vu, soit quatre fois plus qu'il y a dix ans. Les saisies, massives sur le continent, n'ont pas inversé la tendance, car les laboratoires sont de plus en plus efficaces. La drogue voyage surtout par la <strong>mer</strong>, cachée dans des conteneurs ou à bord de bateaux rapides.",
      "<strong>Colombia</strong>, Perú y Bolivia son los grandes productores. Según la ONU, la producción mundial de cocaína alcanzó unas 4.100 toneladas en 2024, una cifra nunca vista, cuatro veces más que diez años antes. Las incautaciones, masivas en el continente, no han invertido la tendencia, porque los laboratorios son cada vez más eficientes. La droga viaja sobre todo por <strong>mar</strong>, oculta en contenedores o a bordo de lanchas rápidas."]),
    (("L'extorsion s'installe dans le quotidien", "La extorsión se vuelve cotidiana"),
     ["Faire payer sous la menace rapporte sans franchir de frontière. Au <strong>Pérou</strong>, des chauffeurs de bus sont abattus quand leur entreprise refuse de verser le « cupo », la taxe imposée par les bandes : 93 d'entre eux ont été tués dans l'agglomération de Lima entre janvier et fin octobre 2026. Commerçants, transporteurs et familles modestes sont les premières cibles, souvent sans oser porter plainte.",
      "Hacer pagar bajo amenaza da dinero sin cruzar ninguna frontera. En <strong>Perú</strong>, matan a conductores de autobús cuando su empresa se niega a pagar el «cupo», el peaje que imponen las bandas: 93 de ellos fueron asesinados en Lima Metropolitana entre enero y finales de octubre de 2026. Comerciantes, transportistas y familias humildes son los primeros blancos, a menudo sin atreverse a denunciar."]),
    (("Or illégal et migrants, les nouveaux filons", "Oro ilegal y migrantes, los nuevos filones"),
     ["Avec une once à plus de 4 500 dollars, l'<strong>or</strong> attire les bandes. Au Pérou, un institut économique estime que plus de la moitié de l'or exporté au premier semestre 2026 venait de mines illégales, au prix de forêts rasées et de rivières empoisonnées au mercure. Le trafic de <strong>migrants</strong>, le vol de carburant ou le prêt à des taux usuraires complètent un portefeuille très diversifié, qui rend les bandes plus riches et plus difficiles à combattre.",
      "Con la onza por encima de los 4.500 dólares, el <strong>oro</strong> atrae a las bandas. En Perú, un instituto económico calcula que más de la mitad del oro exportado en el primer semestre de 2026 procedía de la minería ilegal, a costa de selvas arrasadas y ríos envenenados con mercurio. El tráfico de <strong>migrantes</strong>, el robo de combustible o el préstamo «gota a gota» completan una cartera muy diversificada, que hace a las bandas más ricas y difíciles de combatir."]),
  ],
  side=[
    ('lignes', ("Pérou : plaintes pour extorsion", "Perú: denuncias por extorsión"), [
       (("Année 2021", "Año 2021"), ("4 761", "4.761"), 18, '#9db4de'),
       (("Août 2025 à juillet 2026", "Agosto de 2025 a julio de 2026"), ("26 217", "26.217"), 100, '#b3282d')],
       ("El Comercio, cité par Infobae", "El Comercio, citado por Infobae")),
    ('fig', A + 'chili-ketamine-saisies-drogues-synthetiques-2026.webp', ("Une poudre blanche à côté d'un sachet plastique sur fond noir", "Un polvo blanco junto a una bolsita de plástico sobre fondo negro"),
       ("Les drogues de synthèse progressent aussi : au Chili, la kétamine domine les saisies en 2026.", "Las drogas sintéticas también avanzan: en Chile, la ketamina domina las incautaciones en 2026.")),
    ('texte', ("Saisies de cocaïne", "Incautaciones de cocaína"), [
       ("La <b>Colombie</b> réalise à elle seule environ 40 % des saisies mondiales", "<b>Colombia</b> suma ella sola alrededor del 40 % de las incautaciones mundiales")],
       ("Rapport de l'ONU sur les drogues, données 2024", "Informe de la ONU sobre drogas, datos de 2024")),
  ],
  ret=("Les bandes ne vivent plus de la seule drogue : elles prélèvent leur part sur l'économie entière.",
       "Las bandas ya no viven solo de la droga: se llevan su parte de toda la economía."),
),
dict(
  t=("Une carte qui se redessine", "Un mapa que se redibuja"),
  subs=[
    (("Des grands cartels aux réseaux éclatés", "De los grandes cárteles a las redes fragmentadas"),
     ["Aux cartels tout-puissants des années Escobar succèdent des <strong>réseaux</strong> plus souples, qui coopèrent et se concurrencent. Au Mexique, l'armée tue en février 2026 « <strong>El Mencho</strong> », chef du cartel Jalisco Nouvelle Génération : des barrages s'élèvent dans 19 États, mais l'organisation n'éclate pas. Au Venezuela, le Tren de Aragua, né dans une prison, est devenu une sorte de marque reprise par des bandes dispersées.",
      "A los cárteles todopoderosos de la época de Escobar les suceden <strong>redes</strong> más flexibles, que cooperan y compiten. En México, el Ejército abate en febrero de 2026 a «<strong>El Mencho</strong>», jefe del Cártel Jalisco Nueva Generación: hay bloqueos en 19 estados, pero la organización no se rompe. En Venezuela, el Tren de Aragua, nacido en una cárcel, se ha vuelto una especie de marca que usan bandas dispersas."]),
    (("L'Équateur, de havre de paix à plaque tournante", "Ecuador, de remanso de paz a plataforma clave"),
     ["En 2017, l'Équateur comptait parmi les pays les plus calmes du continent. Voisin de la Colombie et du Pérou, producteurs de coca, et doté de grands <strong>ports</strong>, il est devenu une plateforme d'exportation vers l'Europe, la drogue cachée parmi les bananes. L'arrestation des chefs a attisé la guerre entre les <strong>Choneros</strong> et les Lobos : la violence a atteint un record en 2025, avant un léger recul en 2026, sans retour au calme.",
      "En 2017, Ecuador era uno de los países más tranquilos del continente. Vecino de Colombia y Perú, productores de coca, y dotado de grandes <strong>puertos</strong>, se ha convertido en una plataforma de exportación hacia Europa, con la droga escondida entre los bananos. La detención de los jefes ha avivado la guerra entre <strong>Choneros</strong> y Lobos: la violencia batió un récord en 2025, antes de un leve retroceso en 2026, sin que vuelva la calma."]),
    (("Les pays épargnés ne le sont plus", "Los países tranquilos ya no lo son"),
     ["La violence gagne des pays longtemps paisibles. Le <strong>Costa Rica</strong>, devenu une plateforme logistique de la cocaïne, connaît des règlements de comptes ; l'Uruguay et le Chili s'inquiètent de réseaux venus d'ailleurs. Le Primeiro Comando da Capital, né dans les prisons de <strong>São Paulo</strong>, s'étend au-delà du Brésil, jusqu'en Bolivie. Les trafiquants vont là où les ports et les institutions leur offrent des failles.",
      "La violencia llega a países que fueron apacibles. <strong>Costa Rica</strong>, convertida en plataforma logística de la cocaína, sufre ajustes de cuentas; Uruguay y Chile se inquietan por redes llegadas de fuera. El Primeiro Comando da Capital, nacido en las cárceles de <strong>São Paulo</strong>, se extiende más allá de Brasil, hasta Bolivia. Los traficantes van allí donde los puertos y las instituciones les ofrecen grietas."]),
  ],
  side=[
    ('lignes', ("Équateur : homicides par an", "Ecuador: homicidios por año"), [
       (("2017", "2017"), ("970", "970"), 11, '#0e6b5c'),
       (("2025", "2025"), ("plus de 9 200", "más de 9.200"), 100, '#b3282d')],
       ("La República (Équateur), décembre 2026", "La República (Ecuador), diciembre de 2026")),
    ('fig', A + 'noboa-narcos.webp', ("Daniel Noboa marche entouré de soldats armés", "Daniel Noboa camina rodeado de soldados armados"),
       ("Daniel Noboa au milieu des soldats : il a déclaré un « conflit armé interne » contre les bandes en 2024.", "Daniel Noboa entre soldados: declaró un «conflicto armado interno» contra las bandas en 2024.")),
    ('texte', ("Guayaquil, la porte de sortie", "Guayaquil, la puerta de salida"), [
       ("Le grand <b>port</b> du pays est devenu un point de départ majeur de la cocaïne", "El gran <b>puerto</b> del país se ha vuelto un punto de salida clave de la cocaína")],
       ("D'après un article d'ECG Prépa", "Según un artículo de ECG Prépa")),
  ],
  ret=("Le crime se déplace et se fragmente : neutraliser un cartel ne fait pas disparaître le marché.",
       "El crimen se desplaza y se fragmenta: neutralizar un cártel no hace desaparecer el mercado."),
),
dict(
  t=("Un pouvoir qui défie l'État", "Un poder que desafía al Estado"),
  subs=[
    (("Des candidats et des élus pris pour cibles", "Candidatos y cargos electos en el punto de mira"),
     ["Le crime organisé veut peser sur la politique. En Équateur, le candidat à la présidence <strong>Fernando Villavicencio</strong> est assassiné en 2023 ; en Colombie, le sénateur Miguel Uribe meurt en 2025 des suites d'un attentat ; au Pérou, la journaliste et candidate Susy Aponte Polo est abattue sur un marché en septembre 2026. Menacer un maire ou un juge permet d'obtenir des contrats, des permis ou le silence.",
      "El crimen organizado quiere pesar en la política. En Ecuador, el candidato presidencial <strong>Fernando Villavicencio</strong> es asesinado en 2023; en Colombia, el senador Miguel Uribe muere en 2025 a consecuencia de un atentado; en Perú, la periodista y candidata Susy Aponte Polo es abatida en un mercado en septiembre de 2026. Amenazar a un alcalde o a un juez permite obtener contratos, permisos o silencio."]),
    (("La corruption lui ouvre les portes", "La corrupción le abre las puertas"),
     ["Les groupes criminels achètent des policiers, des douaniers, des élus. En décembre 2026, le Mexique arrête des <strong>responsables locaux</strong>, anciens ou en poste, soupçonnés de liens avec des cartels, et un mandat vise la maire d'une commune, accusée d'extorsion. Les <strong>prisons</strong> deviennent souvent des quartiers généraux : en Équateur, des massacres entre détenus ont fait des centaines de morts depuis 2021.",
      "Los grupos criminales compran a policías, aduaneros y cargos electos. En diciembre de 2026, México detiene a <strong>funcionarios locales</strong>, en activo o retirados, sospechosos de vínculos con cárteles, y se dicta una orden contra la alcaldesa de un municipio, acusada de extorsión. Las <strong>cárceles</strong> se convierten a menudo en cuarteles generales: en Ecuador, las masacres entre presos han dejado cientos de muertos desde 2021."]),
    (("La société paie le prix fort", "La sociedad paga un precio muy alto"),
     ["La peur vide des villages, chasse des familles et pousse à <strong>émigrer</strong>. Au Mexique, plus de 100 000 personnes sont portées disparues, et des mères fouillent elles-mêmes la terre pour retrouver leurs enfants. L'économie souffre aussi : selon la Banque interaméricaine de développement, le crime et la violence coûtaient à la région environ <strong>3,4 % du PIB</strong> en 2022, autant d'argent qui manque ailleurs.",
      "El miedo vacía pueblos, expulsa a familias y empuja a <strong>emigrar</strong>. En México, más de 100.000 personas están desaparecidas, y hay madres que remueven ellas mismas la tierra para encontrar a sus hijos. La economía también sufre: según el Banco Interamericano de Desarrollo, el crimen y la violencia costaban a la región cerca del <strong>3,4 % del PIB</strong> en 2022, un dinero que falta en otros sitios."]),
  ],
  side=[
    ('pers', A + 'perou-assassinat-susy-aponte-polo.webp', ("Susy Aponte Polo en campagne, entourée de drapeaux blancs", "Susy Aponte Polo en campaña, rodeada de banderas blancas"),
       ("<b>Susy Aponte Polo</b>, journaliste et candidate en Áncash, avait dénoncé des menaces quelques jours avant sa mort.", "<b>Susy Aponte Polo</b>, periodista y candidata en Áncash, había denunciado amenazas días antes de su muerte.")),
    ('texte', ("« Plata o plomo »", "«Plata o plomo»"), [
       ("<b>La plata</b> (l'argent) : on achète le policier, le juge ou l'élu", "<b>La plata</b> (el dinero): se compra al policía, al juez o al cargo electo"),
       ("<b>El plomo</b> (le plomb) : on menace ou on tue celui qui refuse", "<b>El plomo</b> (las balas): se amenaza o se mata a quien se niega")],
       ("Formule associée à Pablo Escobar", "Fórmula asociada a Pablo Escobar")),
    ('fig', A + 'haiti-salvador-operation-400-mawozo-2026.webp', ("Un soldat armé de dos dans une rue de Haïti, près d'habitants", "Un soldado armado de espaldas en una calle de Haití, junto a vecinos"),
       ("Haïti, 2026 : un militaire dans la rue. Débordé par les gangs, le pays reçoit des renforts du Salvador.", "Haití, 2026: un militar en la calle. Desbordado por las bandas, el país recibe refuerzos de El Salvador.")),
  ],
  ret=("Par l'argent et par la peur, le crime cherche à capturer l'État de l'intérieur.",
       "Con dinero y con miedo, el crimen intenta capturar el Estado desde dentro."),
),
dict(
  t=("La force, et après ?", "Mano dura, ¿y después?"),
  subs=[
    (("État d'urgence et militaires dans la rue", "Estado de emergencia y militares en la calle"),
     ["Face à la peur, les gouvernements misent sur la force. Le Pérou prolonge en décembre 2026 l'<strong>état d'urgence</strong> à Lima et au Callao, l'Équateur multiplie les couvre-feux, et la Colombie d'Abelardo de la Espriella autorise de nouveau le port d'armes et rouvre la voie à l'épandage aérien sur la coca. Ces mesures rassurent une population excédée, mais leurs effets restent souvent modestes.",
      "Ante el miedo, los gobiernos apuestan por la fuerza. Perú prorroga en diciembre de 2026 el <strong>estado de emergencia</strong> en Lima y el Callao, Ecuador multiplica los toques de queda, y la Colombia de Abelardo de la Espriella vuelve a autorizar el porte de armas y reabre la vía a la fumigación aérea de la coca. Estas medidas tranquilizan a una población harta, pero sus efectos suelen ser modestos."]),
    (("La méga-prison, un symbole à la mode", "La megacárcel, un símbolo de moda"),
     ["Le Salvador de Nayib Bukele fait des émules : le <strong>Costa Rica</strong> inaugure en octobre 2026 un centre de 5 100 places, et la Colombie une grande prison à Riohacha en novembre, première d'un projet de dix. Mais enfermer ne coupe ni les finances des bandes ni leurs fournisseurs, et les arrestations de masse posent de graves questions de <strong>droits humains</strong>.",
      "El Salvador de Nayib Bukele tiene imitadores: <strong>Costa Rica</strong> inaugura en octubre de 2026 un centro de 5.100 plazas, y Colombia una gran cárcel en Riohacha en noviembre, la primera de un plan de diez. Pero encerrar no corta ni las finanzas de las bandas ni sus suministros, y las detenciones masivas plantean graves interrogantes sobre los <strong>derechos humanos</strong>."]),
    (("Renseignement et justice, la voie difficile", "Inteligencia y justicia, la vía difícil"),
     ["Arrêter un chef ne suffit pas : en Équateur, cela a souvent déclenché des guerres de succession. Le <strong>Mexique</strong> de Claudia Sheinbaum mise sur le renseignement et la coordination, et revendique une baisse de moitié des homicides quotidiens depuis son arrivée, un bilan officiel. Suivre l'<strong>argent</strong>, protéger les témoins et offrir un avenir aux jeunes prend du temps, bien plus qu'un mandat.",
      "Detener a un jefe no basta: en Ecuador, a menudo ha desatado guerras de sucesión. El <strong>México</strong> de Claudia Sheinbaum apuesta por la inteligencia y la coordinación, y reivindica una reducción a la mitad de los homicidios diarios desde su llegada, según cifras oficiales. Seguir el rastro del <strong>dinero</strong>, proteger a los testigos y dar un futuro a los jóvenes lleva tiempo, mucho más que un mandato."]),
  ],
  side=[
    ('fig', A + 'costa-rica-cacco-megaprison.webp', ("Une enceinte grillagée surmontée d'un mirador au bord d'une route", "Un recinto vallado con una torre de vigilancia junto a una carretera"),
       ("Le CACCO, la nouvelle prison de haute sécurité du Costa Rica, inaugurée en octobre 2026.", "El CACCO, la nueva cárcel de máxima seguridad de Costa Rica, inaugurada en octubre de 2026.")),
    ('lignes', ("Mexique : homicides par jour", "México: homicidios por día"), [
       (("Septembre 2024", "Septiembre de 2024"), ("86,9", "86,9"), 100, '#b3282d'),
       (("Novembre 2026", "Noviembre de 2026"), ("42,2", "42,2"), 49, '#0e6b5c')],
       ("Gouvernement mexicain (chiffres préliminaires)", "Gobierno de México (cifras preliminares)")),
    ('texte', ("Colombie : des prisons pleines", "Colombia: cárceles llenas"), [
       ("Plus de <b>103 000</b> détenus pour 81 000 places", "Más de <b>103.000</b> presos para 81.000 plazas")],
       ("Ministère de la Justice, 2026", "Ministerio de Justicia, 2026")),
  ],
  ret=("La force répond à l'urgence ; sans justice ni enquêtes financières, le crime se reconstitue.",
       "La fuerza responde a la urgencia; sin justicia ni investigación financiera, el crimen se recompone."),
),
dict(
  t=("Le crime, affaire internationale", "El crimen, un asunto internacional"),
  subs=[
    (("Washington traite les cartels en terroristes", "Washington trata a los cárteles como terroristas"),
     ["Depuis 2025, les États-Unis classent des cartels mexicains, le Tren de Aragua puis, en 2026, les deux grandes factions brésiliennes parmi les <strong>organisations terroristes</strong>. Depuis septembre 2025, leur armée détruit en mer des bateaux soupçonnés de transporter de la drogue : au moins 259 morts fin décembre 2026, sans que les preuves soient rendues publiques. Des ONG dénoncent des exécutions sans procès.",
      "Desde 2025, Estados Unidos incluye a cárteles mexicanos, al Tren de Aragua y, en 2026, a las dos grandes facciones brasileñas en la lista de <strong>organizaciones terroristas</strong>. Desde septiembre de 2025, su ejército destruye en el mar lanchas sospechosas de transportar droga: al menos 259 muertos a finales de diciembre de 2026, sin que se hagan públicas las pruebas. Hay ONG que denuncian ejecuciones extrajudiciales."]),
    (("La souveraineté des États est en jeu", "La soberanía de los Estados está en juego"),
     ["La lutte antidrogue justifie aussi l'intervention. En janvier 2026, les États-Unis capturent <strong>Nicolás Maduro</strong>, poursuivi pour narcoterrorisme. Le 28 décembre, Donald Trump annonce que son pays va désormais agir à terre et juge le Mexique dominé par les cartels. Claudia Sheinbaum veut une coopération sans <strong>subordination</strong>. Une quinzaine de gouvernements ont rejoint le « Bouclier des Amériques » créé par Washington.",
      "La lucha antidroga también sirve para justificar la intervención. En enero de 2026, Estados Unidos captura a <strong>Nicolás Maduro</strong>, procesado por narcoterrorismo. El 28 de diciembre, Donald Trump anuncia que su país va a actuar ahora en tierra y considera que México está dominado por los cárteles. Claudia Sheinbaum quiere una cooperación sin <strong>subordinación</strong>. Unos quince gobiernos se han sumado al «Escudo de las Américas» creado por Washington."]),
    (("La demande, l'autre moitié du problème", "La demanda, la otra mitad del problema"),
     ["Sans clients, pas de trafic. La cocaïne latino-américaine se vend surtout en <strong>Amérique du Nord</strong> et en <strong>Europe</strong>, où elle entre par les grands ports et les côtes espagnoles. Les trafiquants s'adaptent : envois plus petits, transferts en haute mer, nouvelles routes. Et les armes des cartels mexicains viennent souvent des États-Unis. La responsabilité est partagée, la réponse ne peut être que <strong>commune</strong>.",
      "Sin clientes no hay tráfico. La cocaína latinoamericana se vende sobre todo en <strong>Norteamérica</strong> y en <strong>Europa</strong>, adonde entra por los grandes puertos y las costas españolas. Los traficantes se adaptan: envíos más pequeños, trasbordos en alta mar, nuevas rutas. Y las armas de los cárteles mexicanos suelen venir de Estados Unidos. La responsabilidad es compartida, y la respuesta solo puede ser <strong>común</strong>."]),
  ],
  side=[
    ('fig', A + 'perou-escudo-americas.webp', ("Keiko Fujimori serre la main de Marco Rubio devant des drapeaux", "Keiko Fujimori estrecha la mano de Marco Rubio ante unas banderas"),
       ("Lima, 10 septembre 2026 : Keiko Fujimori annonce à Marco Rubio que le Pérou rejoint le « Bouclier des Amériques », coalition contre les cartels lancée en mars par Donald Trump.", "Lima, 10 de septiembre de 2026: Keiko Fujimori confirma a Marco Rubio la adhesión de Perú al «Escudo de las Américas», la coalición contra los cárteles lanzada en marzo por Donald Trump.")),
    ('fig', A + 'saisie-drogue-espagne.webp', ("Des centaines de ballots alignés sur un quai à côté d'un cargo vert", "Cientos de fardos alineados en un muelle junto a un carguero verde"),
       ("Canaries, mai 2026 : 30 tonnes de cocaïne saisies sur un cargo parti de Sierra Leone, un record en Espagne.", "Canarias, mayo de 2026: 30 toneladas de cocaína incautadas en un carguero salido de Sierra Leona, récord en España.")),
  ],
  ret=("Le crime organisé est devenu un enjeu de politique étrangère, entre coopération et ingérence.",
       "El crimen organizado se ha vuelto una cuestión de política exterior, entre cooperación e injerencia."),
),
]

MOTS = [
    ('el crimen organizado', 'le crime organisé'), ('el narcotráfico', 'le trafic de drogue'),
    ('la extorsión', "l'extorsion"), ('el soborno', 'le pot-de-vin'),
    ('la tasa de homicidios', "le taux d'homicides"), ('las pandillas', 'les gangs'),
    ('el estado de emergencia', "l'état d'urgence"), ('el blanqueo de dinero', "le blanchiment d'argent"),
    ('la minería ilegal', "l'exploitation minière illégale"), ('la impunidad', "l'impunité"),
]

ARTICLE = dict(
  href=A.replace('images/', 'articles/') + 'equateur-rubio-offensive-narcotrafiquants.html',
  img=A + 'equateur-rubio-offensive-narcotrafiquants.webp',
  alt=("Marco Rubio parle à un pupitre devant des drapeaux équatoriens et américains", "Marco Rubio habla en un atril ante banderas de Ecuador y Estados Unidos"),
  meta=('Équateur · septembre 2026', 'Ecuador · septiembre de 2026'),
  titre=("Équateur : Marco Rubio annonce une nouvelle offensive contre les narcotrafiquants", "Ecuador: Marco Rubio anuncia una nueva ofensiva contra los narcotraficantes"),
  resume=("À <strong>Quito</strong>, Washington affiche son alliance avec Daniel Noboa et classe un nouveau gang parmi les <strong>organisations terroristes</strong>.",
          "En <strong>Quito</strong>, Washington exhibe su alianza con Daniel Noboa y declara <strong>organización terrorista</strong> a otra banda."),
)

SOURCES = [
  (('27 déc. 2026', '27 dic. 2026'), 'Infobae', '#fbe7e3', '#a3321f',
   ("<strong>Pérou</strong> : extorsions, tueurs à gages et meurtres ont marqué 2026.", "<strong>Perú</strong>: extorsiones, sicariato y asesinatos marcaron 2026."),
   'https://www.infobae.com/peru/2026/12/27/seguridad-ciudadana-extorsiones-sicariato-y-asesinatos-marcaron-la-crisis-de-inseguridad-en-peru-durante-2026/',
   ('Infobae : le bilan 2026 au Pérou', 'Infobae: el balance de 2026 en Perú')),
  (('22 juil. 2026', '22 jul. 2026'), 'ONU', '#e3ebf8', '#1f4e96',
   ("La production de <strong>cocaïne</strong> atteint un record et l'Équateur devient une plateforme clé.", "La producción de <strong>cocaína</strong> bate un récord y Ecuador es plataforma clave."),
   'https://www.infobae.com/america/america-latina/2026/07/22/la-onu-ubico-a-ecuador-como-plataforma-clave-del-narcotrafico-mundial-de-cocaina/',
   ("Infobae : le rapport de l'ONU sur les drogues", 'Infobae: el informe de la ONU sobre drogas')),
  (('11 mars 2026', '11 mar. 2026'), 'InSight Crime', '#e3f3e8', '#15803d',
   ("Le bilan des <strong>homicides</strong> de 2025, pays par pays.", "El balance de <strong>homicidios</strong> de 2025, país por país."),
   'https://insightcrime.org/news/insight-crime-2025-homicide-round-up/',
   ('InSight Crime : Homicide Round-Up (en anglais)', 'InSight Crime: Homicide Round-Up (en inglés)')),
]
