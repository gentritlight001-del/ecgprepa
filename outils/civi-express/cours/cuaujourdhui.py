"""Cours complet « Cuba aujourd'hui » (fiche 09 de Cuba), contenu bilingue (fr, es).

Construit par `python3 outils/civi-express/cours/bati.py cuaujourdhui`. Base : ancien chapitre civi-cuba-9 et recherches de
décembre 2026. L'embargo (fiche 07), l'économie (08) et les réformes (06) ont leurs fiches : ici, l'année 2026 et ses suites.
"""
IM = 'images/'
S = '../sujets/images/'
H = '../../../hgg/images/'
A = '../../../../actualites/es/images/'
E = '../../../../actualites/en/images/'

META = dict(fichier='cuba-aujourd-hui', langue='espagnol', dossier='Cuba', fil=('Cuba', "Aujourd'hui"),
  titre=("Cuba aujourd'hui · Civilisation hispanophone", "Cuba hoy · Civilización hispánica"),
  og="Cuba aujourd'hui", photo=A + 'cuba-crise-aout-2026.webp', pays='Cuba', accent='#234a6e', gauche=3,
  desc=("Cours complet sur Cuba en 2026 : le blocus pétrolier, les coupures, la vie quotidienne, les pressions de "
        "Washington, les alliés et les scénarios possibles, avec 10 mots pour ta copie."))

HERO = dict(h1size=56,
  kick=('Civilisation hispanophone · Cuba · Fiche 09', 'Civilización hispánica · Cuba · Ficha 09'),
  h1=("Cuba<br>aujourd'hui", 'Cuba<br>hoy'),
  chapo=("En 2026, Cuba traverse une crise <strong>totale</strong> : le pétrole manque, les coupures durent des heures, l'économie s'effondre et la jeunesse s'en va. Washington accentue la pression, La Havane réforme à petits pas et dénonce un étranglement. Personne ne sait si le régime pliera, négociera ou résistera : c'est le grand <strong>enjeu</strong> de l'année.",
         "En 2026, Cuba vive una crisis <strong>total</strong>: falta petróleo, los apagones duran horas, la economía se hunde y la juventud se marcha. Washington aumenta la presión, La Habana reforma con pasos cortos y denuncia un estrangulamiento. Nadie sabe si el régimen cederá, negociará o resistirá: es la gran <strong>incógnita</strong> del año."),
  quote=("« C'est un État failli, et il doit <span style=\"white-space: nowrap\">changer. »</span>",
         "«Es un Estado fallido y tiene que <span style=\"white-space: nowrap\">cambiar».</span>"),
  qsrc=("Marco Rubio, secrétaire d'État américain, décembre 2026 (traduit)", "Marco Rubio, secretario de Estado, diciembre de 2026 (traducido)"),
  img=A + 'cuba-crise-aout-2026.webp', pos='50% 30%',
  alt=("Un homme pousse un triporteur devant une fresque de Fidel Castro et le drapeau cubain", "Un hombre empuja un triciclo ante un mural de Fidel Castro y la bandera cubana"),
  cap=("À La Havane, devant une fresque de Fidel Castro, en 2026.", "En La Habana, ante un mural de Fidel Castro, en 2026."),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [
    (("Une crise d'énergie", "Una crisis de energía"), ("Le pétrole manque depuis le début de 2026.", "Falta petróleo desde principios de 2026.")),
    (("Une pression forte", "Una presión fuerte"), ("Washington veut accélérer le changement.", "Washington quiere acelerar el cambio.")),
    (("Un avenir ouvert", "Un futuro abierto"), ("Réforme, accord ou rupture ?", "¿Reforma, acuerdo o ruptura?")),
  ]),
)

CHAPS = [
dict(
  t=("Une île sans pétrole", "Una isla sin petróleo"),
  subs=[
    (("Le tournant du 3 janvier", "El giro del 3 de enero"),
     ["La capture de Nicolás Maduro par les forces américaines, le <strong>3 janvier 2026</strong>, prive Cuba de son principal fournisseur de pétrole. Le 29 janvier, Donald Trump signe un décret qui menace de taxer les pays fournissant du brut à l'île. Le Mexique, l'un des derniers fournisseurs, suspend temporairement des livraisons. Ce double choc déclenche une crise énergétique sans précédent récent.",
      "La captura de Nicolás Maduro por las fuerzas estadounidenses, el <strong>3 de enero de 2026</strong>, priva a Cuba de su principal proveedor de petróleo. El 29 de enero, Donald Trump firma un decreto que amenaza con gravar a los países que suministren crudo a la isla. México, uno de los últimos proveedores, suspende temporalmente algunos envíos. El doble golpe desata una crisis energética sin precedentes recientes."]),
    (("Un seul pétrolier", "Un solo petrolero"),
     ["Pendant trois mois, aucun grand pétrolier n'accoste. Fin mars, le navire russe <em>Anatoly Kolodkin</em>, chargé d'environ 730 000 barils, est autorisé à arriver à Matanzas pour des raisons humanitaires. Ce répit est court. L'île produit sur place environ <strong>40 000 barils</strong> par jour pour des besoins proches de 100 000 : l'écart ne peut pas être comblé sans importations. Cela ne suffit pas.",
      "Durante tres meses no atraca ningún gran petrolero. A finales de marzo, el buque ruso <em>Anatoly Kolodkin</em>, con unos 730.000 barriles, es autorizado a llegar a Matanzas por razones humanitarias. El respiro dura poco. La isla produce unos <strong>40.000 barriles</strong> diarios para unas necesidades cercanas a 100.000: la diferencia no puede cubrirse sin importaciones. No hay sustituto rápido. No basta."]),
    (("Des nuits noires", "Las noches a oscuras"),
     ["Le réseau électrique s'effondre à plusieurs reprises, plongeant environ dix millions de personnes dans le noir. Dans certaines zones, les coupures atteignent <strong>22 heures</strong> par jour. On cuisine au bois ou au charbon, on dort dehors à cause de la chaleur, on ne peut plus conserver les aliments. L'eau, pompée à l'électricité, manque aussi dans de nombreux quartiers. La vie s'organise.",
      "La red eléctrica se derrumba varias veces y deja a oscuras a unos diez millones de personas. En algunas zonas los apagones llegan a <strong>22 horas</strong> al día. Se cocina con leña o carbón, se duerme fuera por el calor y no se pueden conservar los alimentos. El agua, bombeada con electricidad, falta también en muchos barrios. La vida se organiza."]),
  ],
  side=[
    ('fig', H + 'cuba-nuit-coupures-2026.webp', ("Deux images satellite de Cuba de nuit, l'une beaucoup plus sombre", "Dos imágenes satelitales de Cuba de noche, una mucho más oscura"),
       ("Cuba vue de nuit, en février puis en mars 2026.", "Cuba de noche, en febrero y en marzo de 2026.")),
    ('lignes', ("Pétrole (barils par jour)", "Petróleo (barriles al día)"),
       [(("Besoins", "Necesidades"), ("≈ 100 000", "≈ 100.000"), 100, '#14213d'), (("Produits sur place", "Producción propia"), ("≈ 40 000", "≈ 40.000"), 40, '#b3282d')],
       ("Estimations", "Estimaciones")),
    ('texte', ("Blocus de fait", "Bloqueo de facto"),
       [("Sans interdire officiellement, la menace de taxes décourage les fournisseurs", "Sin prohibirlo oficialmente, la amenaza de aranceles disuade a los proveedores")],
       ("Définition", "Definición")),
  ],
  ret=("Privée de pétrole, l'île vit au rythme des coupures.",
       "Sin petróleo, la isla vive al ritmo de los apagones."),
),
dict(
  t=("La vie quotidienne", "La vida diaria"),
  subs=[
    (("Manger et se soigner", "Comer y curarse"),
     ["Les rations du carnet diminuent et les prix des magasins privés explosent. Beaucoup sautent des repas. Les hôpitaux manquent de médicaments, de réactifs et parfois d'électricité, et des opérations sont reportées. La mortalité infantile remontait déjà avant la crise. Le système de santé, longtemps fierté du régime, est mis à l'épreuve, et les <strong>familles</strong> à l'étranger envoient de plus en plus de produits.",
      "Las raciones de la libreta disminuyen y los precios de las tiendas privadas se disparan. Muchos se saltan comidas. Los hospitales carecen de medicamentos, reactivos y a veces electricidad, y se aplazan operaciones. La mortalidad infantil ya subía antes de la crisis. El sistema sanitario, largo tiempo orgullo del régimen, se pone a prueba, y las <strong>familias</strong> en el exterior envían cada vez más productos."]),
    (("Se déplacer", "Desplazarse"),
     ["Sans carburant, les bus sont rares, les trains roulent peu et les files devant les stations durent des jours. Les tricycles électriques, les vélos et la marche reprennent leur place. Les usines tournent au ralenti et le <strong>travail</strong> est perturbé : des salariés sont renvoyés chez eux, les écoles adaptent leurs horaires. Le quotidien devient une suite de files d'attente et de débrouille.",
      "Sin combustible, los autobuses escasean, los trenes circulan poco y las colas en las gasolineras duran días. Los triciclos eléctricos, las bicicletas y caminar recuperan su sitio. Las fábricas van al ralentí y el <strong>trabajo</strong> se altera: algunos empleados son enviados a casa y las escuelas adaptan horarios. La vida diaria se convierte en una sucesión de colas e ingenio."]),
    (("La colère", "La indignación"),
     ["Les casseroles résonnent la nuit dans des quartiers privés d'électricité, et des manifestations locales éclatent. Le pouvoir répond par la police et les arrestations. Le 4 décembre, un petit hydravion venu de Floride largue sur La Havane des <strong>tracts</strong> pour des élections libres ; le gouvernement dénonce une violation de son espace aérien et Washington dément toute implication. La tension monte.",
      "Las cacerolas suenan de noche en barrios sin luz y estallan protestas locales. El poder responde con la policía y detenciones. El 4 de diciembre, una pequeña avioneta llegada de Florida lanza sobre La Habana <strong>octavillas</strong> a favor de elecciones libres; el Gobierno denuncia una violación de su espacio aéreo y Washington niega toda implicación. La tensión sube cada vez más."]),
  ],
  side=[
    ('fig', A + 'cuba-crise.webp', ("Une silhouette dans une rue sombre éclairée par des phares", "Una silueta en una calle oscura iluminada por faros"),
       ("Une rue de La Havane plongée dans le noir.", "Una calle de La Habana a oscuras.")),
    ('texte', ("Résolver", "Resolver"),
       [("Mot cubain pour « se débrouiller » afin de trouver ce qui manque", "Palabra cubana para buscarse la vida y conseguir lo que falta")],
       ("Vocabulaire", "Vocabulario")),
    ('texte', ("Cacerolazo", "Cacerolazo"),
       [("Protestation en frappant des casseroles, souvent la nuit", "Protesta golpeando cacerolas, a menudo de noche")],
       ("Définition", "Definición")),
  ],
  ret=("La crise se vit dans la cuisine, l'hôpital et la rue.",
       "La crisis se vive en la cocina, el hospital y la calle."),
),
dict(
  t=("La pression de Washington", "La presión de Washington"),
  subs=[
    (("Sanctions en série", "Sanciones en serie"),
     ["Au fil de l'année, les sanctions s'empilent : le 5 novembre, huit entités, deux personnes et cinq navires ; le <strong>18 décembre</strong>, seize cibles, cinq personnes et onze entités de la finance, de l'industrie et de l'énergie. Washington dit viser l'élite et le gouvernement, non la population. La Chine, dont des sociétés sont visées, dénonce des mesures unilatérales. La liste s'allonge.",
      "A lo largo del año se acumulan las sanciones: el 5 de noviembre, ocho entidades, dos personas y cinco barcos; el <strong>18 de diciembre</strong>, dieciséis objetivos, cinco personas y once entidades de las finanzas, la industria y la energía. Washington afirma apuntar a la élite y al Gobierno, no a la población. China, con empresas afectadas, denuncia medidas unilaterales. La lista crece. La presión va en aumento."]),
    (("Justice et menaces", "Justicia y amenazas"),
     ["La justice américaine inculpe Raúl Castro en mai, puis la Floride lance un mandat en octobre. En décembre, la presse évoque l'envoi de centaines de soldats à <strong>Guantánamo</strong> pour des exercices. La Havane promet « l'enfer sur terre » à tout envahisseur, tout en restant ouverte au dialogue. Une intervention militaire n'est pas annoncée, mais elle est évoquée dans le débat public.",
      "La justicia estadounidense imputa a Raúl Castro en mayo, y Florida emite una orden en octubre. En diciembre, la prensa habla del envío de cientos de soldados a <strong>Guantánamo</strong> para ejercicios. La Habana promete «el infierno en la tierra» a cualquier invasor, sin cerrar la puerta al diálogo. No se anuncia una intervención militar, pero se menciona en el debate público. La tensión sigue. El ambiente es muy tenso."]),
    (("Négocier ?", "¿Negociar?"),
     ["Des discussions sont confirmées en mars et un directeur de la CIA se rend à La Havane en mai. Des prisonniers sont libérés en mars, puis des grâces en avril. Mais en décembre, la presse américaine rapporte des pourparlers bloqués : Washington réclame des réformes profondes et un contrôle sur des <strong>actifs</strong> stratégiques, ce qu'un responsable cubain qualifie de soumission.",
      "Las conversaciones se confirman en marzo y un director de la CIA viaja a La Habana en mayo. Se liberan presos en marzo y se conceden indultos en abril. Pero en diciembre la prensa estadounidense informa de unas negociaciones bloqueadas: Washington exige reformas profundas y control sobre <strong>activos</strong> estratégicos, lo que un responsable cubano califica de sumisión. Las negociaciones son difíciles. Nada está cerrado todavía."]),
  ],
  side=[
    ('fig', E + 'us-rubio-cuba-etat-failli-pression-2026.webp', ("Un homme en costume parle devant un micro", "Un hombre de traje habla ante un micrófono"),
       ("Marco Rubio, secrétaire d'État américain.", "Marco Rubio, secretario de Estado estadounidense.")),
    ('lignes', ("Sanctions de décembre 2026", "Sanciones de diciembre de 2026"),
       [(("Personnes", "Personas"), ("5", "5"), 45, '#14213d'), (("Entités", "Entidades"), ("11", "11"), 100, '#b3282d')],
       ("Annonce du 18 décembre", "Anuncio del 18 de diciembre")),
    ('texte', ("Ultimatum", "Ultimátum"),
       [("Demande avec un délai, accompagnée d'une menace", "Exigencia con un plazo y acompañada de una amenaza")],
       ("Définition", "Definición")),
  ],
  ret=("Washington mêle sanctions, justice et pourparlers.",
       "Washington mezcla sanciones, justicia y conversaciones."),
),
dict(
  t=("Les alliés et le monde", "Los aliados y el mundo"),
  subs=[
    (("La Russie et la Chine", "Rusia y China"),
     ["La Russie soutient La Havane par des envois de carburant et des déclarations. La Chine fournit des équipements, notamment des <strong>panneaux solaires</strong>, et condamne les sanctions. Mais aucun des deux ne remplace le Venezuela ou l'ancienne URSS. Leur aide reste limitée, car l'île a peu de devises pour payer et chaque livraison de pétrole expose à des représailles américaines. Les besoins restent énormes.",
      "Rusia apoya a La Habana con envíos de combustible y declaraciones. China suministra equipos, entre ellos <strong>paneles solares</strong>, y condena las sanciones. Pero ninguno sustituye a Venezuela o a la antigua URSS. Su ayuda sigue siendo limitada, porque la isla tiene pocas divisas para pagar y cada envío de petróleo expone a represalias estadounidenses. Las necesidades siguen siendo enormes, y las promesas de ayuda no bastan."]),
    (("Les voisins", "Los vecinos"),
     ["Le Mexique, qui envoyait du brut, hésite sous la menace des taxes. En Amérique latine, plusieurs gouvernements de droite se rapprochent de Washington et mettent fin aux missions médicales cubaines. À l'ONU en octobre, le soutien à Cuba recule : la <strong>Colombie</strong> vote contre le texte et le Chili ou le Pérou s'abstiennent. L'île apparaît plus isolée qu'il y a quelques années.",
      "México, que enviaba crudo, duda bajo la amenaza de aranceles. En América Latina, varios gobiernos de derechas se acercan a Washington y ponen fin a las misiones médicas cubanas. En la ONU, en octubre, el apoyo a Cuba retrocede: <strong>Colombia</strong> vota en contra del texto y Chile o Perú se abstienen. La isla parece más aislada que hace unos años."]),
    (("La crise humanitaire", "La crisis humanitaria"),
     ["Des agences et des ONG alertent sur les conséquences pour la santé et l'alimentation. Des livraisons d'aide arrivent, de gouvernements comme d'associations et de la diaspora. Les États-Unis autorisent certaines aides <strong>humanitaires</strong>. La question est de savoir si l'aide suffit, et qui la distribue : l'État, des Églises ou des organisations indépendantes, chacun étant jugé différemment par les deux camps.",
      "Agencias y ONG alertan de las consecuencias para la salud y la alimentación. Llegan envíos de ayuda de gobiernos, asociaciones y la diáspora. Estados Unidos autoriza ciertas ayudas <strong>humanitarias</strong>. La cuestión es si la ayuda basta y quién la reparte: el Estado, las iglesias u organizaciones independientes, cada una juzgada de forma distinta por los dos bandos. La ayuda es una cuestión política."]),
  ],
  side=[
    ('fig', A + 'cu-oms-tedros-visite-la-havane-2026.webp', ("Le directeur de l'OMS derrière un micro", "El director de la OMS ante un micrófono"),
       ("Le directeur de l'Organisation mondiale de la santé, en 2026.", "El director de la Organización Mundial de la Salud, en 2026.")),
    ('texte', ("Représailles", "Represalias"),
       [("Riposte contre ceux qui ne respectent pas une sanction", "Respuesta contra quienes incumplen una sanción")],
       ("Définition", "Definición")),
    ('texte', ("Isolement", "Aislamiento"),
       [("Peu de partenaires capables ou désireux d'aider", "Pocos socios capaces o dispuestos a ayudar")],
       ("Un constat", "Una constatación")),
  ],
  ret=("Les alliés aident, mais aucun ne comble le manque.",
       "Los aliados ayudan, pero ninguno cubre la falta."),
),
dict(
  t=("Trois scénarios", "Tres escenarios"),
  subs=[
    (("Résister", "Resistir"),
     ["Le premier scénario est la <strong>résistance</strong> : le régime encaisse, réforme à la marge et mise sur le temps, les alliés et un changement de politique à Washington. Il dispose de l'armée, du Parti et d'un contrôle de la société. Mais la faim et les coupures usent la patience, et l'exil ne peut pas à lui seul désamorcer la colère. La durée dépend surtout du carburant.",
      "El primer escenario es la <strong>resistencia</strong>: el régimen aguanta, reforma poco a poco y apuesta por el tiempo, los aliados y un cambio de política en Washington. Cuenta con el ejército, el Partido y el control social. Pero el hambre y los apagones desgastan la paciencia, y el exilio no puede desactivar solo la indignación. La duración depende sobre todo del combustible."]),
    (("Négocier", "Negociar"),
     ["Un deuxième scénario est l'<strong>accord</strong> : allègement des sanctions contre des réformes économiques, la libération de prisonniers et des garanties. Il éviterait une explosion, mais chacun veut obtenir plus qu'il ne donne. Washington a des intérêts politiques, La Havane refuse de céder sa souveraineté. Des intermédiaires comme le Vatican pourraient faciliter un compromis progressif. Des intermédiaires peuvent aider sans garantir le succès.",
      "Un segundo escenario es el <strong>acuerdo</strong>: alivio de sanciones a cambio de reformas económicas, excarcelaciones y garantías. Evitaría un estallido, pero cada parte quiere obtener más de lo que da. Washington tiene intereses políticos y La Habana se niega a ceder soberanía. Mediadores como el Vaticano podrían facilitar un compromiso progresivo. Los mediadores pueden ayudar sin garantizar el éxito de la negociación. Es una apuesta."]),
    (("Rompre", "Romper"),
     ["Un troisième scénario serait une <strong>rupture</strong> : effondrement du réseau, émeutes, division au sommet ou intervention extérieure. Il pourrait provoquer une crise migratoire vers la Floride et de la violence. Personne ne peut le prévoir. Dans une copie, présente ces pistes comme des hypothèses, avec leurs conditions, plutôt que comme des certitudes, et précise toujours la date de ton analyse.",
      "Un tercer escenario sería la <strong>ruptura</strong>: colapso de la red, disturbios, división en la cúpula o intervención exterior. Podría provocar una crisis migratoria hacia Florida y violencia. Nadie puede preverlo. En una redacción, presenta estas vías como hipótesis, con sus condiciones, y no como certezas, y precisa siempre la fecha de tu análisis. La prudencia es la mejor guía. Atención."]),
  ],
  side=[
    ('texte', ("Trois issues", "Tres salidas"),
       [("Résistance", "Resistencia"), ("Accord négocié", "Acuerdo negociado"), ("Rupture", "Ruptura")],
       ("À discuter", "Para discutir")),
    ('texte', ("Scénario", "Escenario"),
       [("Évolution possible, avec ses conditions, sans certitude", "Evolución posible, con sus condiciones, sin certeza")],
       ("Définition", "Definición")),
    ('fig', S + 'cuba-11j-la-havane-2021.webp', ("Une foule dans une rue de La Havane", "Una multitud en una calle de La Habana"),
       ("La rue en juillet 2021, un précédent dans tous les esprits.", "La calle en julio de 2021, un precedente presente en todos.")),
  ],
  ret=("Trois voies possibles, aucune certaine.",
       "Tres vías posibles, ninguna segura."),
),
dict(
  t=("Ce qu'il faut retenir", "Lo que hay que retener"),
  subs=[
    (("Une crise totale", "Una crisis total"),
     ["Retiens que la crise est à la fois <strong>énergétique</strong>, économique, sociale, démographique et politique. Ces dimensions se renforcent : sans courant, l'économie ralentit ; sans revenus, on part ; les départs affaiblissent l'économie. La pression américaine accélère le processus, mais les faiblesses du modèle cubain existaient avant 2026. Aucune explication unique ne suffit pour comprendre la situation. Le tout est lié.",
      "Recuerda que la crisis es a la vez <strong>energética</strong>, económica, social, demográfica y política. Estas dimensiones se refuerzan: sin luz, la economía se frena; sin ingresos, la gente se va; las salidas debilitan la economía. La presión estadounidense acelera el proceso, pero las debilidades del modelo cubano existían antes de 2026. Ninguna explicación única basta para entender la situación. Todo está ligado."]),
    (("Les bons angles", "Los buenos enfoques"),
     ["Sur un sujet, propose des angles variés : la <strong>souveraineté</strong>, les sanctions comme arme, la résilience d'un régime, le coût humain ou la diplomatie des grandes puissances. Cite des faits datés, comme le 3 janvier 2026 ou le vote de l'ONU d'octobre. Évite d'annoncer la chute du régime : depuis 1960, beaucoup de prédictions se sont trompées. Chaque fait compte.",
      "En un tema, propón enfoques variados: la <strong>soberanía</strong>, las sanciones como arma, la resistencia de un régimen, el coste humano o la diplomacia de las grandes potencias. Cita hechos fechados, como el 3 de enero de 2026 o el voto de la ONU en octubre. Evita anunciar la caída del régimen: desde 1960, muchas predicciones se han equivocado. Cada hecho cuenta."]),
    (("À suivre en 2027", "Qué seguir en 2027"),
     ["Surveille le <strong>carburant</strong> (qui le livre et à quel prix), la réforme économique, les discussions avec Washington, le sort des prisonniers, les départs et le congrès du Parti, reporté. Chacun de ces points peut faire évoluer la situation rapidement. Les chiffres avancés par les camps opposés diffèrent souvent : vérifie toujours la source et la date avant de les écrire.",
      "Vigila el <strong>combustible</strong> (quién lo entrega y a qué precio), la reforma económica, las conversaciones con Washington, la suerte de los presos, las salidas y el congreso del Partido, aplazado. Cada punto puede hacer cambiar la situación deprisa. Las cifras de los bandos opuestos suelen diferir: comprueba siempre la fuente y la fecha antes de escribirlas. La fecha es esencial."]),
  ],
  side=[
    ('lignes', ("Économie 2026 (PIB)", "Economía 2026 (PIB)"),
       [(("Ministre cubain", "Ministro cubano"), ("-12 %", "-12 %"), 100, '#14213d'), (("Commission de l'ONU", "Comisión de la ONU"), ("-11,5 %", "-11,5 %"), 96, '#14213d')],
       ("Deux estimations", "Dos estimaciones")),
    ('texte', ("Résilience", "Resiliencia"),
       [("Capacité à encaisser un choc sans s'effondrer", "Capacidad de aguantar un golpe sin hundirse"), ('Elle ne garantit pas la survie', 'No garantiza la supervivencia')],
       ("Définition", "Definición")),
    ('texte', ("Vigilance", "Vigilancia"),
       [("Des sources opposées : compare avant de citer", "Fuentes enfrentadas: compara antes de citar")],
       ("Méthode", "Método")),
  ],
  ret=("Une crise à cinq dimensions, à suivre sans certitude.",
       "Una crisis de cinco dimensiones, a seguir sin certezas."),
),
]

MOTS = [('la crisis', 'la crise'), ('el apagón', 'la coupure de courant'), ('el petrolero', 'le pétrolier'), ('el decreto', 'le décret'),
        ('la presión', 'la pression'), ('la octavilla', 'le tract'), ('el invasor', "l'envahisseur"), ('el escenario', 'le scénario'),
        ('la incógnita', "l'inconnue"), ('la soberanía', 'la souveraineté')]

ARTICLE = dict(href='../../../../actualites/en/articles/us-rubio-cuba-etat-failli-pression-2026.html',
  img=E + 'us-rubio-cuba-etat-failli-pression-2026.webp',
  alt=("Marco Rubio devant un micro", "Marco Rubio ante un micrófono"),
  meta=("États-Unis · décembre 2026", "Estados Unidos · diciembre de 2026"),
  titre=("États-Unis : Rubio qualifie Cuba d'« État failli » et Washington resserre l'étau", "EE. UU.: Rubio llama a Cuba «Estado fallido» y Washington aprieta el cerco"),
  resume=("Washington annonce de nouvelles <strong>sanctions</strong> et La Havane promet de résister (article en français et en anglais).",
          "Washington anuncia nuevas <strong>sanciones</strong> y La Habana promete resistir (artículo en francés y en inglés)."))

SOURCES = [
  (("2026", "2026"), 'CFR', '#fbe9ea', '#a3232a',
   ("L'exode et la crise à l'origine de la situation actuelle.", "El éxodo y la crisis que explican la situación actual."),
   'https://www.cfr.org/articles/inside-cubas-mass-exodus-how-losing-a-quarter-of-the-population-has-changed-the-island', ("CFR : ouvrir la source", "CFR: abrir la fuente")),
  (("2026", "2026"), 'ONU Info', '#efe6f6', '#6a3490',
   ("Le vote sur l'embargo, mesure de l'isolement diplomatique.", "El voto sobre el embargo, medida del aislamiento diplomático."),
   'https://news.un.org/en/story/2026/10/1168694', ("ONU Info : ouvrir la source", "Noticias ONU: abrir la fuente")),
  (("2026", "2026"), 'Human Rights Watch', '#dff1ee', '#0b6158',
   ("La répression des protestations, toujours d'actualité.", "La represión de las protestas, todavía actual."),
   'https://www.hrw.org/americas/cuba', ("Human Rights Watch : ouvrir la source", "Human Rights Watch: abrir la fuente")),
]
