"""Cours complet « La Transition démocratique » (fiche 04 de l'Espagne), contenu bilingue (fr, es).

Construit par `python3 outils/civi-express/cours/bati.py transition`. Base : l'ancien chapitre « La Transition
démocratique » (vérifié en novembre 2026) et des recherches de décembre 2026.
"""
IM = 'images/'
A = '../../../../actualites/es/images/'

META = dict(fichier='la-transition-democratique', langue='espagnol', dossier='Espagne', fil=('Espagne', 'La Transition'),
  titre=("La Transition démocratique (1975-1982) · Civilisation hispanophone", "La Transición democrática (1975-1982) · Civilización hispánica"),
  og="La Transition démocratique (1975-1982)", photo=IM + 'transition-proclamation-1975.webp', pays='Espagne', accent='#1f5d7a', gauche=4,
  desc=("Cours complet sur la Transition espagnole : de la mort de Franco à la réforme politique, les élections de 1977, la Constitution de 1978, "
        "le 23-F, l'alternance de 1982 et un modèle aujourd'hui débattu, avec 10 mots pour ta copie. En français et en espagnol."))

HERO = dict(h1size=60,
  kick=('Civilisation hispanophone · Espagne · Fiche 04', 'Civilización hispánica · España · Ficha 04'),
  h1=("La Transition<br>démocratique,<br>1975-1982", 'La Transición<br>democrática,<br>1975-1982'),
  chapo=("Entre la mort de <strong>Franco</strong> et la victoire des socialistes, l'Espagne passe d'une dictature à une <strong>monarchie parlementaire</strong> sans révolution ni guerre. Le roi <strong>Juan Carlos</strong> et <strong>Adolfo Suárez</strong> réforment le régime avec ses propres lois, et les anciens ennemis choisissent de <strong>négocier</strong>. Longtemps présentée comme un modèle, cette Transition est aujourd'hui relue pour sa violence et pour les silences qu'elle a acceptés.",
         "Entre la muerte de <strong>Franco</strong> y la victoria socialista, España pasa de una dictadura a una <strong>monarquía parlamentaria</strong> sin revolución ni guerra. El rey <strong>Juan Carlos</strong> y <strong>Adolfo Suárez</strong> reforman el régimen con sus propias leyes, y antiguos enemigos optan por <strong>negociar</strong>. Presentada durante mucho tiempo como un modelo, la Transición se relee hoy por su violencia y por los silencios que aceptó."),
  quote=("« Élever à la catégorie politique de normal ce qui, dans la rue, <span style=\"white-space: nowrap\">est simplement normal. »</span>",
         "«Elevar a la categoría política de normal lo que a nivel de calle <span style=\"white-space: nowrap\">es simplemente normal».</span>"),
  qsrc=("Adolfo Suárez, devant les Cortes, juin 1976, à propos de la loi sur les associations politiques (traduit)",
        "Adolfo Suárez, ante las Cortes, junio de 1976, sobre la Ley de Asociaciones Políticas"),
  img=IM + 'transition-proclamation-1975.webp',
  alt=("La reine Sofia et Juan Carlos en uniforme saluent la foule depuis une voiture", "La reina Sofía y Juan Carlos de uniforme saludan desde un vehículo"),
  cap=("Madrid, novembre 1975 : Juan Carlos, tout juste proclamé roi, et la reine Sofía saluent la foule.",
       "Madrid, noviembre de 1975: Juan Carlos, recién proclamado rey, y la reina Sofía saludan."),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [
    (("Une réforme plutôt qu'une rupture", "Reforma en lugar de ruptura"), ("Les institutions franquistes votent elles-mêmes la loi qui les fait disparaître.", "Las instituciones franquistas votan ellas mismas la ley que las hace desaparecer.")),
    (("Le consensus comme méthode", "El consenso como método"), ("Pactes de la Moncloa et Constitution de 1978 associent la droite, la gauche et les communistes.", "Los Pactos de la Moncloa y la Constitución de 1978 reúnen a derecha, izquierda y comunistas.")),
    (("Une démocratie éprouvée", "Una democracia a prueba"), ("Violence politique et coup d'État de 1981 n'empêchent pas l'alternance de 1982.", "La violencia política y el golpe de 1981 no impiden la alternancia de 1982.")),
  ]),
)

CHAPS = [
dict(
  t=("Un roi entre continuité et changement", "Un rey entre continuidad y cambio"),
  subs=[
    (("Juan Carlos hérite d'un régime conçu pour durer", "Juan Carlos hereda un régimen pensado para durar"),
     ["Proclamé roi le <strong>22 novembre 1975</strong> selon la loi de succession de Franco, <strong>Juan Carlos</strong> est censé garantir la continuité. L'armée, l'administration et le parti unique restent en place, hostiles aux changements brusques. Le roi garde d'abord à la tête du gouvernement l'homme de Franco, <strong>Arias Navarro</strong>, qui ne propose que des retouches et déçoit vite. Dans la rue, grèves et manifestations réclament pourtant la <strong>démocratie</strong>, et la jeune monarchie, héritière de Franco, doit encore prouver sa légitimité.",
      "Proclamado rey el <strong>22 de noviembre de 1975</strong> según la ley de sucesión de Franco, <strong>Juan Carlos</strong> debe en principio garantizar la continuidad. El ejército, la administración y el partido único siguen en su sitio, hostiles a los cambios bruscos. El rey mantiene al principio al presidente del Gobierno de Franco, <strong>Arias Navarro</strong>, que solo propone retoques. En la calle, huelgas y manifestaciones reclaman sin embargo <strong>democracia</strong>, y la joven monarquía, heredera de Franco, aún debe demostrar su legitimidad."]),
    (("Rupture ou réforme : deux voies s'affrontent", "Ruptura o reforma: dos caminos enfrentados"),
     ["L'opposition démocratique, unie en 1976, réclame la <strong>rupture</strong> : gouvernement provisoire, élections constituantes, amnistie totale. Les réformistes du régime veulent au contraire transformer le système de l'intérieur, lentement, pour ne pas provoquer une armée fidèle à Franco. Aucun camp ne peut imposer seul sa solution. Du compromis naît la <strong>reforma pactada</strong>, une réforme négociée qui emprunte au programme de l'opposition tout en gardant la <strong>continuité légale</strong>.",
      "La oposición democrática, unida en 1976, exige la <strong>ruptura</strong>: gobierno provisional, elecciones constituyentes, amnistía total. Los reformistas del régimen quieren, al contrario, transformar el sistema desde dentro, despacio, para no provocar a un ejército fiel a Franco. Ningún bando puede imponerse solo. Del compromiso nace la <strong>reforma pactada</strong>, una reforma negociada que toma parte del programa opositor sin romper la <strong>continuidad legal</strong>."]),
    (("Adolfo Suárez, l'homme du système qui va le démonter", "Adolfo Suárez, el hombre del sistema que lo desmontará"),
     ["En juillet <strong>1976</strong>, le roi surprend en nommant <strong>Adolfo Suárez</strong>, 43 ans, ancien responsable du Mouvement, presque inconnu du public. Le choix est habile : Suárez connaît les rouages du régime et les hommes qui siègent aux Cortes. Il sait leur parler d'ordre et de continuité tout en préparant des élections libres. Charismatique à la télévision, il rassure les modérés et négocie discrètement avec les chefs de l'<strong>opposition</strong>.",
      "En julio de <strong>1976</strong>, el rey sorprende al nombrar a <strong>Adolfo Suárez</strong>, de 43 años, antiguo dirigente del Movimiento, casi desconocido para el público. La elección es hábil: Suárez conoce los engranajes del régimen y a quienes se sientan en las Cortes. Sabe hablarles de orden y continuidad mientras prepara elecciones libres. Buen comunicador en televisión, tranquiliza a los moderados y negocia discretamente con los jefes de la <strong>oposición</strong>."]),
  ],
  side=[
    ('fig', IM + 'transition-suarez-1977.webp', ("Suárez signe des autographes au milieu de journalistes et de militants", "Suárez firma autógrafos entre periodistas y militantes"),
       ("Juin 1977 : Adolfo Suárez en campagne.", "Junio de 1977: Adolfo Suárez en campaña.")),
    ('texte', ("Les chefs de l'opposition", "Los jefes de la oposición"),
       [("<b>Felipe González</b> : le PSOE, socialiste", "<b>Felipe González</b>: el PSOE, socialista"), ("<b>Santiago Carrillo</b> : le PCE, communiste, rentré d'exil", "<b>Santiago Carrillo</b>: el PCE, comunista, de vuelta del exilio"), ("<b>Jordi Pujol</b> et le catalanisme ; le <b>PNV</b> basque", "<b>Jordi Pujol</b> y el catalanismo; el <b>PNV</b> vasco")],
       ("Principales forces de 1976-1977", "Principales fuerzas de 1976-1977")),
    ('texte', ("Novembre 1975 à juillet 1976", "De noviembre de 1975 a julio de 1976"),
       [("<b>Mars 1976</b> : à Vitoria, la police tire sur des grévistes et fait cinq morts", "<b>Marzo de 1976</b>: en Vitoria, la policía dispara contra huelguistas y causa cinco muertos")],
       ("Les premiers mois de la monarchie", "Los primeros meses de la monarquía")),
  ],
  ret=("La Transition commence dans les institutions franquistes, sous la pression d'une opposition qui réclame la rupture.",
       "La Transición empieza en las instituciones franquistas, bajo la presión de una oposición que exige la ruptura."),
),
dict(
  t=("Une réforme « de la loi à la loi »", "Una reforma «de la ley a la ley»"),
  subs=[
    (("Les Cortes franquistes votent leur propre disparition", "Las Cortes franquistas votan su propia desaparición"),
     ["En novembre <strong>1976</strong>, les Cortes nommées sous Franco adoptent à une large majorité la <strong>loi pour la réforme politique</strong>, qui crée un Parlement élu au suffrage universel. Le peuple l'approuve massivement par référendum le 15 décembre. En respectant la légalité franquiste pour la détruire, Suárez évite tout vide juridique et prive les nostalgiques de l'argument de l'<strong>illégalité</strong>. La dictature s'efface par un vote.",
      "En noviembre de <strong>1976</strong>, las Cortes nombradas bajo Franco aprueban por amplia mayoría la <strong>Ley para la Reforma Política</strong>, que crea un Parlamento elegido por sufragio universal. Muchos procuradores saben que perderán su escaño. El pueblo la respalda masivamente en referéndum el 15 de diciembre. Al respetar la legalidad franquista para acabar con ella, Suárez evita el vacío jurídico y quita a los nostálgicos el argumento de la <strong>ilegalidad</strong>."]),
    (("La violence menace le processus", "La violencia amenaza el proceso"),
     ["Le pouvoir amnistie des prisonniers, mais les extrémistes veulent faire échouer la réforme. Des groupes armés d'extrême gauche enlèvent et tuent, l'<strong>ETA</strong> frappe, et des militants d'extrême droite assassinent, le 24 janvier <strong>1977</strong>, cinq avocats et employés d'un cabinet lié au PCE, rue d'Atocha. Les obsèques des victimes, silencieuses et immenses, montrent la discipline des communistes et rassurent une partie de l'<strong>opinion</strong>.",
      "El gobierno amnistía presos y permite el regreso de exiliados, pero los extremistas quieren hacer fracasar la reforma. Grupos armados de extrema izquierda secuestran y matan, <strong>ETA</strong> golpea, y pistoleros de extrema derecha asesinan, el 24 de enero de <strong>1977</strong>, a cinco abogados y empleados de un despacho vinculado al PCE, en la calle de Atocha. El entierro, inmenso y silencioso, muestra la disciplina comunista y tranquiliza a parte de la <strong>opinión</strong>."]),
    (("La légalisation du Parti communiste est le pari le plus risqué", "Legalizar el Partido Comunista es la apuesta más arriesgada"),
     ["Le 9 avril <strong>1977</strong>, un samedi saint choisi pour limiter les réactions, le gouvernement légalise le <strong>PCE</strong>. Une partie de l'armée est furieuse et le ministre de la Marine démissionne. Le parti accepte alors la monarchie et le drapeau rouge et jaune. Aucune force n'est désormais exclue : les premières élections libres depuis la République peuvent se tenir avec tous les <strong>partis</strong>, ce qui leur donne une pleine légitimité.",
      "El 9 de abril de <strong>1977</strong>, un Sábado Santo elegido para limitar las reacciones, el gobierno legaliza el <strong>PCE</strong>. Parte del ejército se indigna y el ministro de Marina dimite. El partido acepta entonces la monarquía y la bandera rojigualda. Ya no queda ninguna fuerza excluida: las primeras elecciones libres desde la República pueden celebrarse con todos los <strong>partidos</strong>, lo que les da plena legitimidad."]),
  ],
  side=[
    ('fig', IM + 'transition-congres.webp', ("La statue d'un lion devant les colonnes du Congrès des députés", "La estatua de un león ante las columnas del Congreso de los Diputados"),
       ("Le palais des Cortes, à Madrid : c'est là que le régime vote la réforme qui le fait disparaître.", "El Palacio de las Cortes, en Madrid: aquí el régimen vota la reforma que acaba con él.")),
    ('lignes', ("La réforme en chiffres", "La reforma en cifras"),
       [(("Vote des Cortes : oui", "Voto de las Cortes: sí"), ("425 voix, 59 non", "425 votos, 59 en contra"), 88, '#14213d'), (("Référendum : oui", "Referéndum: sí"), ("94,2 %", "94,2 %"), 94, '#b3282d'), (("Participation", "Participación"), ("77,8 %", "77,8 %"), 78, '#14213d'), (("Référendum : non", "Referéndum: no"), ("2,6 %", "2,6 %"), 3, '#14213d')],
       ("Congrès des députés et résultats officiels, 1976", "Congreso de los Diputados y resultados oficiales, 1976")),
  ],
  ret=("La réforme passe par la légalité du régime, puis ouvre le jeu à tous les partis, communistes compris.",
       "La reforma pasa por la legalidad del régimen y abre después el juego a todos los partidos, incluido el comunista."),
),
dict(
  t=("Élections et consensus", "Elecciones y consenso"),
  subs=[
    (("Les élections de 1977 installent un centre et une gauche modérés", "Las elecciones de 1977 consagran un centro y una izquierda moderados"),
     ["Le <strong>15 juin 1977</strong>, l'Union du centre démocratique (<strong>UCD</strong>), coalition bâtie par Suárez avec des réformistes et des libéraux, arrive en tête sans majorité absolue. Le <strong>PSOE</strong> de Felipe González devient la grande force d'opposition, loin devant communistes et héritiers directs du franquisme. Les électeurs choisissent la modération et rejettent les extrêmes. Ce Parlement, sans être formellement constituant, se donne pour tâche d'écrire une <strong>Constitution</strong>.",
      "El <strong>15 de junio de 1977</strong>, la Unión de Centro Democrático (<strong>UCD</strong>), coalición construida por Suárez con reformistas y liberales, gana sin mayoría absoluta. El <strong>PSOE</strong> de Felipe González se convierte en la gran fuerza de la oposición, muy por delante de comunistas y herederos directos del franquismo. Los electores optan por la moderación y rechazan los extremos. Este Parlamento, sin ser formalmente constituyente, se propone redactar una <strong>Constitución</strong>."]),
    (("Les pactes de la Moncloa sauvent la démocratie par l'économie", "Los Pactos de la Moncloa salvan la democracia por la economía"),
     ["La jeune démocratie hérite d'une crise : choc pétrolier, chômage, prix qui s'envolent. Suárez réunit au palais de la Moncloa tous les partis du Parlement, communistes compris. Les <strong>Pactes</strong> signés en octobre <strong>1977</strong> échangent la modération des salaires contre des réformes fiscales et sociales. Des adversaires qui s'affrontaient deux ans plus tôt apprennent à <strong>négocier</strong> : le mot <strong>consenso</strong> devient la marque de toute la période.",
      "La joven democracia hereda una crisis: choque petrolero, paro, precios disparados. Suárez reúne en el palacio de la Moncloa a todos los partidos del Parlamento, incluidos los comunistas. Los <strong>Pactos</strong> firmados en octubre de <strong>1977</strong> intercambian moderación salarial por reformas fiscales y sociales. Adversarios que se enfrentaban dos años antes aprenden a <strong>negociar</strong>: la palabra <strong>consenso</strong> se convierte en la marca de toda la época."]),
    (("La loi d'amnistie efface les peines des deux côtés", "La ley de amnistía borra las penas de ambos lados"),
     ["Adoptée en octobre <strong>1977</strong>, à la demande de l'opposition, la <strong>loi d'amnistie</strong> libère les prisonniers politiques et permet le retour des exilés. Elle protège aussi les policiers et fonctionnaires qui ont commis des délits au service du régime. Pour beaucoup, c'est le prix de la paix civile ; pour d'autres, l'origine d'un <strong>silence</strong> sur les crimes de la dictature, que l'on nommera plus tard le <strong>pacte de l'oubli</strong>.",
      "Aprobada en octubre de <strong>1977</strong> a petición de la oposición, la <strong>Ley de Amnistía</strong> libera a los presos políticos y permite el regreso de los exiliados. Protege también a policías y funcionarios que cometieron delitos al servicio del régimen. Para muchos es el precio de la paz civil; para otros, el origen de un <strong>silencio</strong> sobre los crímenes de la dictadura, que más tarde se llamará <strong>pacto del olvido</strong>."]),
  ],
  side=[
    ('lignes', ("Élections du 15 juin 1977, sièges au Congrès", "Elecciones del 15 de junio de 1977, escaños"),
       [(("UCD (Suárez), 34,4 % des voix", "UCD (Suárez), 34,4 % de votos"), ("165", "165"), 100, '#14213d'), (("PSOE, 29,3 %", "PSOE, 29,3 %"), ("118", "118"), 72, '#b3282d'), (("PCE, 9,3 %", "PCE, 9,3 %"), ("20", "20"), 12, '#b3282d'), (("Alliance populaire, 8,2 %", "Alianza Popular, 8,2 %"), ("16", "16"), 10, '#14213d')],
       ("Ministère de l'Intérieur, sur 350 sièges", "Ministerio del Interior, sobre 350 escaños")),
    ('texte', ("Les Pactes de la Moncloa", "Los Pactos de la Moncloa"),
       [("Modération des salaires et maîtrise de la monnaie", "Moderación salarial y control monetario"), ("Réforme fiscale et impôt sur le revenu", "Reforma fiscal e impuesto sobre la renta"), ("Sécurité sociale, école et logement", "Seguridad Social, escuela y vivienda"), ("Inflation de plus de <b>25 %</b> en 1977", "Inflación de más del <b>25 %</b> en 1977")],
       ("Contenu des accords d'octobre 1977", "Contenido de los acuerdos de octubre de 1977")),
  ],
  ret=("Les élections de 1977 et les pactes de la Moncloa font du consensus la méthode de la nouvelle démocratie.",
       "Las elecciones de 1977 y los Pactos de la Moncloa hacen del consenso el método de la nueva democracia."),
),
dict(
  t=("La Constitution de 1978", "La Constitución de 1978"),
  subs=[
    (("Un texte négocié par des hommes de bords opposés", "Un texto negociado entre hombres de bandos opuestos"),
     ["Une commission de sept députés, les <strong>Pères de la Constitution</strong>, rédige le texte en réunissant le centre, la droite, les socialistes, les communistes et les nationalistes catalans. Chaque camp concède : la gauche accepte la monarchie, la droite l'autonomie et les libertés nouvelles. Le Parlement l'adopte, puis les électeurs l'approuvent le <strong>6 décembre 1978</strong>. Cette date reste une fête nationale et le symbole d'une <strong>réconciliation</strong>.",
      "Una comisión de siete diputados, los <strong>Padres de la Constitución</strong>, redacta el texto reuniendo al centro, la derecha, los socialistas, los comunistas y los nacionalistas catalanes. Cada bando cede: la izquierda acepta la monarquía, la derecha la autonomía y las nuevas libertades. El Parlamento lo aprueba y después los electores lo ratifican el <strong>6 de diciembre de 1978</strong>. Esa fecha sigue siendo fiesta nacional y símbolo de una <strong>reconciliación</strong>."]),
    (("Le roi règne, le gouvernement gouverne", "El rey reina, el gobierno gobierna"),
     ["La Constitution fait de l'Espagne une <strong>monarchie parlementaire</strong>. Le roi, chef de l'État, symbolise l'unité et arbitre, sans pouvoir exécutif. Le président du gouvernement, investi par le Congrès des députés, est responsable devant lui. Une longue <strong>déclaration de droits</strong> rompt avec les libertés fictives de la dictature : expression, réunion, grève, égalité devant la loi. La religion d'État disparaît et la peine de mort est abolie en temps de paix.",
      "La Constitución convierte España en una <strong>monarquía parlamentaria</strong>. El rey, jefe del Estado, simboliza la unidad y arbitra, sin poder ejecutivo. El presidente del Gobierno, investido por el Congreso de los Diputados, responde ante él. Una larga <strong>declaración de derechos</strong> rompe con las libertades ficticias de la dictadura: expresión, reunión, huelga, igualdad ante la ley. Desaparece la religión de Estado y se abole la pena de muerte en tiempo de paz."]),
    (("L'État des autonomies est un compromis ouvert", "El Estado de las autonomías es un compromiso abierto"),
     ["Entre État centralisé et fédéralisme, le texte proclame l'unité de la nation et reconnaît le droit à l'autonomie des « <strong>nationalités et régions</strong> ». Catalogne et Pays basque obtiennent leur statut dès 1979, puis dix-sept communautés se constituent. On parle du « <strong>café para todos</strong> » : l'autonomie pour tous, ce qui dilue la reconnaissance des nations historiques. La frontière des compétences reste négociée, et nourrit encore les <strong>tensions territoriales</strong>.",
      "Entre Estado centralizado y federalismo, el texto proclama la unidad de la nación y reconoce el derecho a la autonomía de las «<strong>nacionalidades y regiones</strong>». Cataluña y el País Vasco obtienen su estatuto ya en 1979, y después se constituyen diecisiete comunidades. Se habla del «<strong>café para todos</strong>»: autonomía para todos, lo que diluye el reconocimiento de las naciones históricas. El reparto de competencias sigue negociándose y alimenta las <strong>tensiones territoriales</strong>."]),
  ],
  side=[
    ('fig', IM + 'histoire-constitution-1978.webp', ("Livre de la Constitution ouvert sur une page signée dans un coffret de bois", "Libro de la Constitución abierto en una página firmada dentro de un cofre de madera"),
       ("L'exemplaire original, conservé au Congrès, ouvert sur la signature du roi. Le texte a recueilli 87,8 % de oui au référendum.", "El ejemplar original, conservado en el Congreso, abierto por la firma del rey. El texto obtuvo un 87,8 % de síes en referéndum.")),
    ('texte', ("Les sept « Pères de la Constitution »", "Los siete «Padres de la Constitución»"),
       [("<b>UCD</b> : Cisneros, Herrero de Miñón, Pérez-Llorca", "<b>UCD</b>: Cisneros, Herrero de Miñón, Pérez-Llorca"), ("<b>PSOE</b> : Peces-Barba", "<b>PSOE</b>: Peces-Barba"), ("<b>Alliance populaire</b> : Manuel Fraga", "<b>Alianza Popular</b>: Manuel Fraga"), ("<b>PCE et communistes catalans</b> : Solé Tura", "<b>PCE y comunistas catalanes</b>: Solé Tura"), ("<b>Catalanistes</b> : Miquel Roca", "<b>Catalanistas</b>: Miquel Roca")],
       ("Commission du Congrès, 1977-1978", "Comisión del Congreso, 1977-1978")),
  ],
  ret=("La Constitution fonde une monarchie parlementaire et décentralisée, acceptée par la plupart des camps.",
       "La Constitución funda una monarquía parlamentaria y descentralizada, aceptada por casi todos los bandos."),
),
dict(
  t=("La démocratie à l'épreuve", "La democracia a prueba"),
  subs=[
    (("La Transition ne s'est pas faite sans violence", "La Transición no fue sin violencia"),
     ["Le mythe d'une transition pacifique résiste mal aux faits. Attentats de l'<strong>ETA</strong>, actions de groupes d'extrême gauche et d'extrême droite, tirs des forces de l'ordre contre des manifestants : la violence politique est constante. Elle nourrit la peur d'un retour à la guerre civile et pousse les partis à la prudence. L'historienne <strong>Sophie Baby</strong> a montré qu'elle a pesé lourdement sur les choix politiques, y compris sur ceux de l'<strong>amnistie</strong>.",
      "El mito de una transición pacífica resiste mal los hechos. Atentados de <strong>ETA</strong>, acciones de grupos de extrema izquierda y derecha, disparos de la policía contra manifestantes: la violencia política es constante. Alimenta el miedo a volver a la guerra civil y empuja a los partidos a la prudencia. La historiadora <strong>Sophie Baby</strong> muestra su peso, también en la <strong>amnistía</strong>."]),
    (("Le 23 février 1981, l'armée teste la démocratie", "El 23 de febrero de 1981, el ejército pone a prueba la democracia"),
     ["Pendant le vote d'investiture de Leopoldo Calvo-Sotelo, le lieutenant-colonel <strong>Tejero</strong> envahit le Congrès avec des gardes civils armés, et un général sort les chars à Valence. Dans la nuit, le roi apparaît à la télévision en uniforme et ordonne à l'armée de respecter la Constitution. Le coup échoue. Le <strong>23-F</strong> fonde la légitimité démocratique de la monarchie, même si ses zones d'ombre ont nourri bien des soupçons et des théories pendant des <strong>décennies</strong>.",
      "Durante la votación de investidura de Leopoldo Calvo-Sotelo, el teniente coronel <strong>Tejero</strong> irrumpe en el Congreso con guardias civiles armados, y un general saca los tanques en Valencia. El rey, en televisión y de uniforme, ordena al ejército respetar la Constitución. El golpe fracasa. El <strong>23-F</strong> cimienta la legitimidad democrática de la monarquía, aunque sus zonas oscuras alimentaron muchas sospechas y teorías durante <strong>décadas</strong>."]),
    (("L'alternance de 1982 achève la Transition", "La alternancia de 1982 culmina la Transición"),
     ["Aux élections d'octobre <strong>1982</strong>, le <strong>PSOE</strong> de Felipe González, qui a abandonné le marxisme, obtient la majorité absolue, et l'UCD, divisée, s'effondre. Un parti issu de l'opposition arrive au pouvoir par les urnes sans que l'armée réagisse : la preuve que les nouvelles institutions fonctionnent. L'Espagne, longtemps isolée en Europe, entre la même année dans l'OTAN et, en <strong>1986</strong>, dans la Communauté européenne, qui ancre la démocratie à l'Ouest.",
      "En las elecciones de octubre de <strong>1982</strong>, el <strong>PSOE</strong> de Felipe González, que ha abandonado el marxismo, obtiene mayoría absoluta y la UCD, dividida, se hunde. Un partido nacido en la oposición llega al poder por las urnas sin reacción militar: las instituciones funcionan. España entra ese año en la OTAN y en <strong>1986</strong> en la Comunidad Europea, que ancla la democracia en Occidente."]),
  ],
  side=[
    ('fig', IM + 'transition-23f-impacts.webp', ("Trous de balles dans un plafond décoré", "Agujeros de bala en un techo decorado"),
       ("Au plafond de l'hémicycle, les impacts du 23 février 1981, conservés en souvenir.", "En el techo del hemiciclo, impactos de bala del 23-F.")),
    ('fig', IM + 'transition-alternance-1982.webp', ("Deux hommes assis à une table signent des documents", "Dos hombres sentados a una mesa firman documentos"),
       ("La Moncloa, 1982 : Calvo-Sotelo et Felipe González préparent le transfert du pouvoir.", "La Moncloa, 1982: Calvo-Sotelo y Felipe González preparan el traspaso de poderes.")),
    ('texte', ("La violence de 1975 à 1982", "La violencia de 1975 a 1982"),
       [("Au moins <b>714 morts</b> liés à la violence politique", "Al menos <b>714 muertos</b> por la violencia política")],
       ("Sophie Baby, Le Mythe de la transition pacifique, 2012", "Sophie Baby, El mito de la transición pacífica")),
  ],
  ret=("La démocratie survit à la violence et au 23-F, puis prouve sa solidité par l'alternance.",
       "La democracia sobrevive a la violencia y al 23-F, y demuestra su solidez con la alternancia."),
),
dict(
  t=("Un modèle débattu", "Un modelo en debate"),
  subs=[
    (("La Transition a servi de modèle à d'autres pays", "La Transición ha servido de modelo a otros países"),
     ["Sortie d'une dictature sans guerre civile, réforme négociée, intégration à l'Europe : dans les années 1980 et 1990, des pays d'<strong>Amérique latine</strong> et d'Europe de l'Est regardent l'Espagne comme un exemple. Le pays connaît ensuite une longue alternance entre PSOE et Parti populaire et une modernisation rapide. Cette réussite nourrit un récit officiel : une génération a su <strong>dépasser la guerre</strong> pour construire la démocratie.",
      "Salida de una dictadura sin guerra civil, reforma negociada, integración en Europa: en los años ochenta y noventa, países de <strong>América Latina</strong> y de Europa del Este miran a España como ejemplo. El país vive después una larga alternancia entre PSOE y Partido Popular y una modernización rápida. Este éxito alimenta un relato oficial: una generación supo <strong>superar la guerra</strong> para construir la democracia."]),
    (("Ses critiques lui reprochent l'impunité et l'oubli", "Sus críticos le reprochan la impunidad y el olvido"),
     ["À partir des années 2000, une partie de la gauche et des familles de victimes contestent ce récit. Les juges, les policiers et les hauts fonctionnaires du régime sont restés en poste, aucun crime n'a été jugé, et les disparus sont restés dans les fosses. Pour eux, la démocratie a été <strong>octroyée par le haut</strong>. Les défenseurs répondent qu'on ne pouvait demander davantage sous la menace de l'armée : le débat porte sur ce qui était <strong>possible</strong>.",
      "Desde los años 2000, parte de la izquierda y de las familias de las víctimas cuestiona este relato. Jueces, policías y altos cargos del régimen siguieron en sus puestos, ningún crimen fue juzgado y los desaparecidos quedaron en las fosas. Para ellos, la democracia fue <strong>otorgada desde arriba</strong>. Sus defensores replican que no podía pedirse más bajo la amenaza del ejército: se discute sobre lo que era <strong>posible</strong>."]),
    (("La Constitution de 1978 affronte un pays plus fragmenté", "La Constitución de 1978 afronta un país más fragmentado"),
     ["Le texte est difficile à modifier : il a été très peu réformé, et une réforme exige de larges majorités. Le <strong>terrorisme</strong> s'est tu, mais la crise catalane, la fragmentation des partis et les scandales, dont ceux de Juan Carlos, ont abîmé le consensus. En <strong>2026</strong>, quarante-cinq ans après le 23-F, l'État déclassifie ses documents sur le coup : la Transition reste un terrain de <strong>bataille politique</strong>.",
      "El texto es difícil de modificar: se ha reformado muy poco, y cambiarlo exige amplias mayorías. El <strong>terrorismo</strong> se ha callado, pero la crisis catalana, la fragmentación de los partidos y los escándalos, incluidos los de Juan Carlos, han dañado el consenso. En <strong>2026</strong>, cuarenta y cinco años después del 23-F, el Estado desclasifica sus documentos sobre el golpe: la Transición sigue siendo hoy un campo abierto de <strong>batalla política</strong>."]),
  ],
  side=[
    ('texte', ("Les réformes de la Constitution", "Las reformas de la Constitución"),
       [("<b>1992</b> : les Européens éligibles aux municipales", "<b>1992</b>: los europeos, elegibles en las municipales"), ("<b>2011</b> : stabilité budgétaire (article 135)", "<b>2011</b>: estabilidad presupuestaria (artículo 135)"), ("<b>2024</b> : vocabulaire sur le handicap (article 49)", "<b>2024</b>: personas con discapacidad (artículo 49)"), ("<b>2026</b> : sénateur propre à Formentera", "<b>2026</b>: senador propio para Formentera")],
       ("Deux réformes à la demande de l'Europe, deux récentes", "Dos reformas por Europa y dos recientes")),
    ('fig', A + 'espagne-dia-constitucion-2026.webp', ("La cérémonie de la fête de la Constitution au Congrès", "El acto del Día de la Constitución en el Congreso"),
       ("Madrid, 6 décembre 2026 : le Congrès célèbre la Constitution, avant la formation du nouveau gouvernement.", "Madrid, 6 de diciembre de 2026: el Congreso celebra la Constitución antes del nuevo gobierno.")),
  ],
  ret=("La Transition reste une réussite discutée : elle a fondé la démocratie au prix de silences que l'on interroge aujourd'hui.",
       "La Transición sigue siendo un éxito discutido: fundó la democracia al precio de silencios que hoy se cuestionan."),
),
]

MOTS = [('la Transición', 'la Transition'), ('la reforma pactada', 'la réforme négociée'),
        ('el consenso', 'le consensus'), ('las Cortes', 'les Cortes (le Parlement)'),
        ('la legalización', 'la légalisation'), ('la Ley de Amnistía', "la loi d'amnistie"),
        ('la monarquía parlamentaria', 'la monarchie parlementaire'), ('el Estado de las autonomías', "l'État des autonomies"),
        ('el golpe de Estado fallido', "le coup d'État manqué"), ('el pacto del olvido', "le pacte de l'oubli")]

ARTICLE = dict(href='../../../../actualites/es/articles/espagne-dia-constitucion-2026.html', img=A + 'espagne-dia-constitucion-2026.webp',
  alt=("La fête de la Constitution au Congrès des députés", "El Día de la Constitución en el Congreso de los Diputados"),
  meta=("Espagne · décembre 2026", "España · diciembre de 2026"),
  titre=("Espagne : la Constitution a 48 ans, Sánchez promet un passage de relais « exemplaire » à Feijóo", "España: la Constitución cumple 48 años y Sánchez promete un traspaso «ejemplar» a Feijóo"),
  resume=("Le <strong>6 décembre 2026</strong>, le Congrès fête la <strong>Constitution</strong> entre deux gouvernements, sans Vox à la fête et avec une droite majoritaire.",
          "El <strong>6 de diciembre de 2026</strong>, el Congreso celebra la <strong>Constitución</strong> entre dos gobiernos, sin Vox en el acto y con la derecha en mayoría."))

SOURCES = [
  (("24 février 2026", "24 febrero 2026"), 'La Moncloa', '#fbe9ea', '#a3232a',
   ("Le Conseil des ministres <strong>déclassifie</strong> la documentation sur le coup d'État du 23 février 1981.",
    "El Consejo de Ministros <strong>desclasifica</strong> la documentación sobre el golpe del 23 de febrero de 1981."),
   'https://www.lamoncloa.gob.es/consejodeministros/paginas/desclasificacion-documentos-23F.aspx', ("La Moncloa : Desclasificación de documentos del 23-F", "La Moncloa: Desclasificación de documentos del 23-F")),
  (("19 mai 2026", "19 mayo 2026"), 'La Moncloa', '#dff1ee', '#0b6158',
   ("La <strong>quatrième réforme</strong> de la Constitution depuis 1978 donne à Formentera son propre sénateur.",
    "La <strong>cuarta reforma</strong> de la Constitución desde 1978 da a Formentera su propio senador."),
   'https://www.lamoncloa.gob.es/presidente/actividades/paginas/2026/190526-sanchez-reforma-articulo-formentera.aspx', ("La Moncloa : Reforma del artículo 69.3", "La Moncloa: Reforma del artículo 69.3")),
  (("26 février 2026", "26 febrero 2026"), 'Ara', '#efe6f6', '#6a3490',
   ("Les documents déclassifiés laissent des <strong>lacunes</strong> et des questions sans réponse sur la nuit du coup d'État.",
    "Los documentos desclasificados dejan <strong>lagunas</strong> e incógnitas sin respuesta sobre la noche del golpe."),
   'https://es.ara.cat/politica/dejan-resolver-papeles-23-f_1_5661448.html', ("Ara : ¿Qué dejan sin resolver los papeles del 23-F?", "Ara: ¿Qué dejan sin resolver los papeles del 23-F?")),
]
