"""Cours complet « Le système politique » (fiche 06 de l'Espagne), contenu bilingue (fr, es).

Construit par `python3 outils/civi-express/cours/bati.py systeme`. Constitution de 1978 et actualité vérifiée en
décembre 2026 (constitution des Cortes du 23 décembre 2026).
"""
IM = 'images/'
A = '../../../../actualites/es/images/'

META = dict(fichier='le-systeme-politique', langue='espagnol', dossier='Espagne', fil=('Espagne', 'Le système politique'),
  titre=("Le système politique espagnol · Civilisation hispanophone", "El sistema político español · Civilización hispánica"),
  og="Le système politique espagnol", photo=IM + 'fragmentation-investiture-2023.webp', pays='Espagne', accent='#5a3d8a', gauche=4,
  desc=("Cours complet sur le système politique espagnol : la monarchie parlementaire, les Cortes, le mode de scrutin, "
        "l'investiture, la censure, les décrets-lois et les contre-pouvoirs, avec 10 mots pour ta copie. En français et en espagnol."))

HERO = dict(h1size=64,
  kick=('Civilisation hispanophone · Espagne · Fiche 06', 'Civilización hispánica · España · Ficha 06'),
  h1=("Le système<br>politique<br>espagnol", 'El sistema<br>político<br>español'),
  chapo=("L'Espagne est une <strong>monarchie parlementaire</strong> : le roi représente l'État, mais le pouvoir politique se décide au <strong>Congrès des députés</strong>. C'est lui qui fait et défait les gouvernements. Depuis que la scène politique s'est fragmentée, chaque majorité se construit par la <strong>négociation</strong>. Après les élections du 29 novembre 2026, la question de l'investiture illustre ce mécanisme.",
         "España es una <strong>monarquía parlamentaria</strong>: el rey representa al Estado, pero el poder político se decide en el <strong>Congreso de los Diputados</strong>. Es él quien forma y derriba los gobiernos. Desde que la política se ha fragmentado, cada mayoría se construye mediante la <strong>negociación</strong>. Tras las elecciones del 29 de noviembre de 2026, la investidura ilustra este mecanismo."),
  quote=("« La forme politique de l'État espagnol est la <span style=\"white-space: nowrap\">monarchie parlementaire. »</span>",
         "«La forma política del Estado español es la <span style=\"white-space: nowrap\">Monarquía parlamentaria».</span>"),
  qsrc=("Constitution espagnole de 1978, article 1.3", "Constitución Española de 1978, artículo 1.3"),
  img=IM + 'fragmentation-investiture-2023.webp',
  alt=("L'hémicycle du Congrès des députés, des élus debout qui applaudissent", "El hemiciclo del Congreso de los Diputados, con diputados en pie que aplauden"),
  cap=("Madrid, novembre 2023 : l'hémicycle applaudit après le vote d'investiture de Pedro Sánchez.",
       "Madrid, noviembre de 2023: el hemiciclo aplaude tras la votación de investidura de Pedro Sánchez."),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [
    (("Le Congrès au centre", "El Congreso en el centro"), ("Il investit le gouvernement, peut le renverser et garde le dernier mot sur les lois.", "Inviste al Gobierno, puede derribarlo y tiene la última palabra en las leyes.")),
    (("Une proportionnelle corrigée", "Una proporcionalidad corregida"), ("La province pour circonscription favorise les grands partis et les formations régionales.", "La provincia como circunscripción favorece a los grandes partidos y a las formaciones regionales.")),
    (("Des contre-pouvoirs disputés", "Contrapoderes disputados"), ("Tribunal constitutionnel, justice et régions freinent le pouvoir, et les partis se les disputent.", "Tribunal Constitucional, justicia y regiones frenan al poder, y los partidos se los disputan.")),
  ]),
)

CHAPS = [
dict(
  t=("Un régime parlementaire né en 1978", "Un régimen parlamentario nacido en 1978"),
  subs=[
    (("Le peuple est souverain et le roi ne gouverne pas", "El pueblo es soberano y el rey no gobierna"),
     ["La Constitution affirme que la <strong>souveraineté nationale</strong> réside dans le peuple espagnol, dont émanent tous les pouvoirs. Le <strong>roi</strong> est le chef de l'État, symbole de son unité, mais il n'a pas de programme ni de politique propre. Il nomme, signe et représente, toujours avec l'accord d'un ministre ou du président des Cortes. La légitimité politique vient des <strong>élections</strong>, pas de la couronne.",
      "La Constitución afirma que la <strong>soberanía nacional</strong> reside en el pueblo español, del que emanan todos los poderes. El <strong>rey</strong> es el jefe del Estado, símbolo de su unidad, pero no tiene programa ni política propia. Nombra, firma y representa, siempre con el aval de un ministro o del presidente de las Cortes. La legitimidad política procede de las <strong>elecciones</strong>, no de la corona."]),
    (("Trois pouvoirs se partagent l'État", "Tres poderes se reparten el Estado"),
     ["Les <strong>Cortes Generales</strong> font les lois, votent le budget et contrôlent l'exécutif. Le <strong>gouvernement</strong>, dirigé par un président, conduit la politique et l'administration. Les <strong>juges</strong>, indépendants, appliquent la loi au nom du roi. La séparation n'est pas totale : le gouvernement sort de la majorité du Congrès, ce qui le rend fort quand elle est solide, et fragile quand elle se <strong>divise</strong>.",
      "Las <strong>Cortes Generales</strong> hacen las leyes, aprueban el presupuesto y controlan al ejecutivo. El <strong>Gobierno</strong>, dirigido por un presidente, dirige la política y la administración. Los <strong>jueces</strong>, independientes, aplican la ley en nombre del rey. La separación no es total: el Gobierno sale de la mayoría del Congreso, lo que lo hace fuerte cuando es sólida y frágil cuando se <strong>divide</strong>."]),
    (("Une Constitution difficile à réformer", "Una Constitución difícil de reformar"),
     ["Pour toucher à la couronne ou aux droits fondamentaux, il faut une procédure très lourde : <strong>deux votes</strong> aux deux tiers des Cortes, séparés par des élections, puis un référendum. Les autres articles demandent une large majorité des chambres. Résultat : la Constitution n'a été retouchée que <strong>quatre fois</strong>, par exemple pour l'équilibre budgétaire en 2011. Ce verrou garantit la stabilité, mais bloque les grands <strong>débats</strong>.",
      "Para tocar la corona o los derechos fundamentales hace falta un procedimiento muy exigente: <strong>dos votaciones</strong> por dos tercios de las Cortes, separadas por elecciones, y después un referéndum. Los demás artículos exigen una amplia mayoría de las cámaras. Resultado: la Constitución solo se ha reformado <strong>cuatro veces</strong>, por ejemplo para el equilibrio presupuestario en 2011. Este cerrojo garantiza la estabilidad, pero bloquea los grandes <strong>debates</strong>."]),
  ],
  side=[
    ('lignes', ("Les réformes de la Constitution", "Las reformas de la Constitución"),
       [(("1992 : droit de vote des Européens aux municipales", "1992: voto de los europeos en las municipales"), ("art. 13", "art. 13"), 25, '#14213d'), (("2011 : équilibre budgétaire", "2011: estabilidad presupuestaria"), ("art. 135", "art. 135"), 50, '#14213d'), (("2024 : droits des personnes handicapées", "2024: derechos de las personas con discapacidad"), ("art. 49", "art. 49"), 75, '#14213d'), (("2026 : un sénateur pour Formentera", "2026: un senador para Formentera"), ("art. 69", "art. 69"), 100, '#b3282d')],
       ("BOE et La Moncloa", "BOE y La Moncloa")),
    ('fig', IM + 'systeme-moncloa.webp', ("Façade du palais de la Moncloa, des journalistes rassemblés devant l'entrée", "Fachada del palacio de la Moncloa, con periodistas reunidos ante la entrada"),
       ("La Moncloa, résidence et bureaux du président du gouvernement, à Madrid (2006).", "La Moncloa, residencia y sede del presidente del Gobierno, en Madrid (2006).")),
  ],
  ret=("L'Espagne est une monarchie parlementaire où la légitimité vient des urnes et la stabilité d'un texte difficile à changer.",
       "España es una monarquía parlamentaria en la que la legitimidad nace de las urnas y la estabilidad de un texto difícil de cambiar."),
),
dict(
  t=("Les Cortes : deux chambres inégales", "Las Cortes: dos cámaras desiguales"),
  subs=[
    (("Le Congrès des députés décide", "El Congreso de los Diputados decide"),
     ["Avec <strong>350 députés</strong>, le Congrès est le cœur du système. Il investit le président du gouvernement, vote la confiance ou la censure et a le dernier mot sur les lois. Il valide ou rejette aussi les <strong>décrets-lois</strong> d'urgence. La Chambre élit à chaque législature son président, qui fixe l'ordre du jour : en décembre 2026, la droite a confié ce poste clé à <strong>Cayetana Álvarez de Toledo</strong>.",
      "Con <strong>350 diputados</strong>, el Congreso es el corazón del sistema. Inviste al presidente del Gobierno, vota la confianza o la censura y tiene la última palabra en las leyes. También convalida o deroga los <strong>decretos-leyes</strong> urgentes. La Cámara elige en cada legislatura a su presidente, que fija el orden del día: en diciembre de 2026, la derecha confió ese puesto clave a <strong>Cayetana Álvarez de Toledo</strong>."]),
    (("Le Sénat, une chambre territoriale plus faible", "El Senado, una cámara territorial más débil"),
     ["Le Sénat représente les territoires : la plupart de ses membres sont élus directement par province, les autres désignés par les <strong>parlements régionaux</strong>. Il peut amender ou refuser une loi, mais le Congrès passe outre. Son rôle propre est pourtant réel : il autorise l'application de <strong>l'article 155</strong>, qui permet à l'État d'intervenir dans une région. Beaucoup proposent de le transformer en vraie chambre des <strong>communautés</strong>.",
      "El Senado representa a los territorios: la mayoría de sus miembros se eligen directamente por provincias y el resto los designan los <strong>parlamentos autonómicos</strong>. Puede enmendar o vetar una ley, pero el Congreso puede levantar el veto. Su papel propio es, sin embargo, real: autoriza la aplicación del <strong>artículo 155</strong>, que permite al Estado intervenir en una comunidad. Muchos proponen convertirlo en una verdadera cámara de las <strong>autonomías</strong>."]),
    (("Une loi fait la navette entre les deux", "Una ley viaja entre las dos cámaras"),
     ["La plupart des projets viennent du <strong>gouvernement</strong>. Le Congrès les examine en commission puis en séance, les envoie au Sénat, et tranche en cas de désaccord. Certaines matières, comme les droits fondamentaux ou le statut des régions, exigent une <strong>loi organique</strong> votée à la majorité absolue. Les citoyens peuvent aussi proposer une loi avec 500 000 signatures, mais l'initiative populaire aboutit <strong>rarement</strong>.",
      "La mayoría de los proyectos parten del <strong>Gobierno</strong>. El Congreso los examina en comisión y en el pleno, los envía al Senado y decide en caso de desacuerdo. Algunas materias, como los derechos fundamentales o los estatutos de autonomía, exigen una <strong>ley orgánica</strong> aprobada por mayoría absoluta. Los ciudadanos también pueden proponer leyes con 500 000 firmas, pero la iniciativa popular <strong>rara vez</strong> prospera."]),
  ],
  side=[
    ('lignes', ("Deux chambres, deux tailles", "Dos cámaras, dos tamaños"),
       [(("Congrès : députés", "Congreso: diputados"), ("350", "350"), 100, '#14213d'), (("Sénat : élus directement", "Senado: electos"), ("209", "209"), 60, '#14213d'), (("Sénat : désignés par les régions", "Senado: designados"), ("58", "58"), 17, '#b3282d'), (("Majorité absolue au Sénat", "Mayoría absoluta en el Senado"), ("134", "134"), 38, '#14213d')],
       ("Sénat en 2026 : 267 sièges", "Senado en 2026: 267 escaños")),
    ('fig', IM + 'systeme-senat.webp', ("Façade arrondie du Sénat à Madrid, avec le drapeau espagnol", "Fachada curva del Senado en Madrid, con la bandera española"),
       ("Le palais du Sénat, à Madrid : la partie moderne abrite l'hémicycle.", "El palacio del Senado, en Madrid: la parte moderna alberga el hemiciclo.")),
  ],
  ret=("Le Congrès domine les Cortes, et le Sénat pèse surtout quand l'État et les régions s'affrontent.",
       "El Congreso domina las Cortes, y el Senado pesa sobre todo cuando el Estado y las comunidades chocan."),
),
dict(
  t=("Élire les députés : une proportionnelle corrigée", "Elegir a los diputados: una proporcionalidad corregida"),
  subs=[
    (("La province est la circonscription", "La provincia es la circunscripción"),
     ["On ne vote pas pour un candidat mais pour une <strong>liste bloquée</strong>, dans chacune des cinquante provinces et dans les villes de Ceuta et Melilla. Chaque province a au moins deux députés, quelle que soit sa population, puis les sièges restants suivent le nombre d'habitants. Ainsi, un député de Soria représente bien moins d'électeurs qu'un député de Madrid : le monde <strong>rural</strong> pèse davantage que sa part.",
      "No se vota a un candidato sino a una <strong>lista cerrada</strong>, en cada una de las cincuenta provincias y en Ceuta y Melilla. Cada provincia tiene al menos dos diputados, sea cual sea su población, y el resto se reparte según los habitantes. Así, un diputado de Soria representa a muchos menos electores que uno de Madrid: la España <strong>rural</strong> pesa más de lo que le corresponde."]),
    (("La loi d'Hondt favorise les grands partis", "La ley D'Hondt favorece a los grandes partidos"),
     ["Les sièges de chaque province sont répartis à la <strong>proportionnelle</strong>, selon la méthode D'Hondt, avec un seuil de 3 % des voix. Quand il n'y a que deux ou trois sièges à pourvoir, les petits partis n'en obtiennent aucun, même avec des milliers de voix. Le système récompense ceux qui arrivent en <strong>tête</strong> : en 2026, le PP et le PSOE obtiennent une part de sièges supérieure à leur part de voix.",
      "Después, los escaños de cada provincia se reparten de forma <strong>proporcional</strong>, con el método D'Hondt y una barrera del 3 % de los votos. Cuando solo hay dos o tres escaños en juego, los partidos pequeños no logran ninguno, aunque sumen miles de votos. Así, el sistema premia claramente a quienes llegan <strong>primero</strong>: en 2026, tanto el PP como el PSOE obtienen una proporción de escaños superior a la de sus votos."]),
    (("Les partis régionaux y gagnent leur place", "Los partidos regionales ganan su sitio"),
     ["Une formation implantée dans quelques provinces transforme ses voix en sièges avec efficacité, à l'inverse d'un parti moyen dispersé dans tout le pays. Les nationalistes <strong>catalans et basques</strong> pèsent ainsi bien plus que leur score national. Quand aucun camp n'a la majorité, leurs quelques sièges deviennent <strong>décisifs</strong> : ils négocient des compétences ou des financements en échange de leur vote.",
      "Una formación implantada en pocas provincias convierte sus votos en escaños con eficacia, al contrario que un partido mediano repartido por todo el país. Los nacionalistas <strong>catalanes y vascos</strong> pesan así mucho más que su porcentaje nacional. Cuando ningún bloque tiene mayoría por sí solo, sus pocos escaños se vuelven <strong>decisivos</strong>: negocian competencias o financiación a cambio de su voto."]),
  ],
  side=[
    ('texte', ("La méthode D'Hondt : 3 sièges", "El método D'Hondt: 3 escaños"),
       [("Liste A : <b>48 000</b> voix (quotients 48 000, 24 000)", "Lista A: <b>48 000</b> votos (cocientes 48 000, 24 000)"), ("Liste B : <b>31 000</b> voix (31 000, 15 500)", "Lista B: <b>31 000</b> votos (31 000, 15 500)"), ("Liste C : <b>15 000</b> voix", "Lista C: <b>15 000</b> votos"), ("Les 3 plus grands quotients : <b>A 2 sièges, B 1, C 0</b>", "Los 3 cocientes mayores: <b>A 2 escaños, B 1, C 0</b>")],
       ("Exemple chiffré", "Ejemplo numérico")),
    ('lignes', ("29 novembre 2026 : voix et sièges", "29 de noviembre de 2026: votos y escaños"),
       [(("PP : 33 % des voix", "PP: 33 % de votos"), ("38 % des sièges", "38 % de escaños"), 38, '#14213d'), (("PSOE : 29 %", "PSOE: 29 %"), ("33 %", "33 %"), 33, '#b3282d'), (("Vox : 16 %", "Vox: 16 %"), ("15 %", "15 %"), 15, '#14213d')],
       ("Résultats provisoires du 29-N, avant et après le vote de l'étranger", "Resultados provisionales del 29-N, antes y después del voto exterior")),
  ],
  ret=("Le scrutin provincial avantage les premiers partis et donne un poids réel aux formations territoriales.",
       "El sistema provincial favorece a los primeros partidos y da un peso real a las formaciones territoriales."),
),
dict(
  t=("Former un gouvernement", "Formar un gobierno"),
  subs=[
    (("Le roi propose, le Congrès investit", "El rey propone, el Congreso inviste"),
     ["Après les élections, le roi consulte les partis puis propose un <strong>candidat</strong>. Celui-ci expose son programme et demande la confiance du Congrès. Au premier vote, il lui faut la majorité absolue ; quarante-huit heures plus tard, il suffit de plus de oui que de non. Les <strong>abstentions</strong> négociées deviennent donc une arme : elles permettent de gouverner sans entrer dans la coalition ni voter pour elle.",
      "Tras las elecciones, el rey consulta a los partidos y propone un <strong>candidato</strong>. Este expone su programa y pide la confianza del Congreso. En la primera votación necesita mayoría absoluta; cuarenta y ocho horas después, le basta con más síes que noes. Las <strong>abstenciones</strong> pactadas se convierten así en un arma: permiten gobernar sin entrar en la coalición ni votar a favor."]),
    (("Sans majorité, on retourne aux urnes", "Sin mayoría, se vuelve a las urnas"),
     ["Si aucun candidat n'est investi dans les <strong>deux mois</strong> qui suivent le premier vote, les Cortes sont dissoutes et de nouvelles élections convoquées. Ce scénario s'est produit après les scrutins de décembre 2015 puis d'avril <strong>2019</strong>. La menace pousse les partis à négocier, mais elle peut aussi les inciter à miser sur une nouvelle campagne pour améliorer leur position avant de gouverner.",
      "Si ningún candidato es investido en los <strong>dos meses</strong> posteriores a la primera votación, las Cortes se disuelven y se convocan nuevas elecciones. Así ocurrió tras los comicios de diciembre de 2015 y de abril de <strong>2019</strong>. La amenaza empuja a los partidos a negociar, pero también puede animarlos a apostar por otra campaña para mejorar su posición antes de gobernar."]),
    (("2026 : la droite a les voix, pas encore le gouvernement", "2026: la derecha tiene los votos, aún no el gobierno"),
     ["Au soir du 29 novembre 2026, le <strong>PP</strong> d'Alberto Núñez Feijóo devance le PSOE mais reste loin de la majorité seul. Avec Vox et l'UPN, il dépasse 176 sièges. Le 23 décembre, cette addition a suffi pour élire la présidente du Congrès. Reste à fixer le programme et la place de Vox : la <strong>coalition</strong> n'est pas encore décidée, et l'investiture est attendue en janvier 2027.",
      "La noche del 29 de noviembre de 2026, el <strong>PP</strong> de Alberto Núñez Feijóo supera al PSOE pero queda lejos de gobernar solo. Con Vox y UPN supera los 176 escaños. El 23 de diciembre, esa suma bastó para elegir a la presidenta del Congreso. Falta fijar el programa y el papel de Vox: la <strong>coalición</strong> aún no está decidida y la investidura se espera en enero de 2027."]),
  ],
  side=[
    ('texte', ("Des investitures difficiles", "Investiduras difíciles"),
       [("<b>Mars 2016</b> : pour la première fois, un candidat est rejeté deux fois", "<b>Marzo de 2016</b>: por primera vez, un candidato es rechazado dos veces"), ("<b>Septembre 2023</b> : Feijóo échoue malgré la première place", "<b>Septiembre de 2023</b>: Feijóo fracasa pese a quedar primero"), ("<b>Novembre 2023</b> : Sánchez est investi avec 179 voix", "<b>Noviembre de 2023</b>: Sánchez es investido con 179 votos")],
       ("Congrès des députés", "Congreso de los Diputados")),
    ('fig', A + 'sanchez-dissolution-cortes.webp', ("Pedro Sánchez parle derrière un pupitre", "Pedro Sánchez habla ante un atril"),
       ("Octobre 2026 : après le rejet de ses décrets sur le logement, Pedro Sánchez dissout les Cortes.", "Octubre de 2026: tras el rechazo de sus decretos de vivienda, Pedro Sánchez disuelve las Cortes.")),
  ],
  ret=("Gouverner suppose d'avoir plus de oui que de non au Congrès, au besoin grâce aux abstentions.",
       "Gobernar exige más síes que noes en el Congreso, si hace falta gracias a las abstenciones."),
),
dict(
  t=("Gouverner et être contrôlé", "Gobernar y ser controlado"),
  subs=[
    (("La censure doit proposer un successeur", "La censura debe proponer un sucesor"),
     ["Le Congrès peut renverser le gouvernement par une <strong>motion de censure</strong>, à condition de réunir la majorité absolue et de désigner dans le même texte un nouveau président. Cette censure dite <strong>constructive</strong> évite les crises sans issue. Elle n'a réussi qu'une fois, en juin 2018, quand Pedro Sánchez a remplacé Mariano Rajoy sans élections, grâce à une alliance de partis très différents.",
      "El Congreso puede derribar al Gobierno con una <strong>moción de censura</strong>, siempre que reúna la mayoría absoluta y proponga en el mismo texto a un nuevo presidente. Esta censura llamada <strong>constructiva</strong> evita crisis sin salida. Solo ha triunfado una vez, en junio de 2018, cuando Pedro Sánchez sustituyó a Mariano Rajoy sin elecciones gracias a una alianza de partidos muy distintos."]),
    (("Les décrets-lois permettent d'aller vite", "Los decretos-leyes permiten ir deprisa"),
     ["En cas d'urgence, le gouvernement peut adopter un <strong>décret-loi</strong> qui s'applique aussitôt, mais le Congrès doit le valider dans les trente jours. Les gouvernements minoritaires en abusent, faute de pouvoir faire voter des lois ordinaires. Le risque est réel : en octobre 2026, le rejet de deux décrets sur le <strong>logement</strong> a précipité la dissolution. Sans majorité, chaque vote devient une épreuve.",
      "En caso de urgencia, el Gobierno puede aprobar un <strong>decreto-ley</strong> que se aplica enseguida, pero el Congreso debe convalidarlo en treinta días. Los gobiernos en minoría abusan de él, al no poder sacar adelante leyes ordinarias. El riesgo es real: en octubre de 2026, el rechazo de dos decretos de <strong>vivienda</strong> precipitó la disolución. Sin mayoría, cada votación es una prueba."]),
    (("Sans budget voté, l'ancien continue", "Sin presupuesto aprobado, sigue el anterior"),
     ["Le gouvernement doit présenter chaque année un <strong>budget</strong>. S'il n'est pas voté à temps, le précédent est automatiquement <strong>prorogé</strong>. L'État continue de fonctionner, mais il ne peut pas adapter ses priorités. Sous la dernière législature, aucun nouveau budget n'a été adopté après celui de 2023 : un signe clair de la difficulté à réunir une majorité stable au Congrès, et un sujet de polémique permanente.",
      "El Gobierno debe presentar cada año un <strong>presupuesto</strong>. Si no se aprueba a tiempo, se <strong>prorroga</strong> automáticamente el anterior. El Estado sigue funcionando, pero no puede ajustar sus prioridades. En la última legislatura no se aprobó ningún presupuesto nuevo después del de 2023: una señal clara de lo difícil que es reunir una mayoría estable en el Congreso, y motivo de polémica constante."]),
  ],
  side=[
    ('texte', ("Les motions de censure", "Las mociones de censura"),
       [("<b>1980</b> : González contre Suárez, rejetée", "<b>1980</b>: González contra Suárez, rechazada"), ("<b>1987 et 2017</b> : la droite puis Podemos échouent", "<b>1987 y 2017</b>: fracasan la derecha y luego Podemos"), ("<b>2018</b> : Sánchez renverse Rajoy", "<b>2018</b>: Sánchez derriba a Rajoy"), ("<b>2020 et 2023</b> : Vox échoue deux fois", "<b>2020 y 2023</b>: Vox fracasa dos veces")],
       ("Congrès des députés", "Congreso de los Diputados")),
    ('fig', A + 'espagne-elections-legislatives-29n-droite-majorite-2026.webp', ("Alberto Núñez Feijóo salue ses partisans depuis un balcon", "Alberto Núñez Feijóo saluda a sus seguidores desde un balcón"),
       ("Madrid, nuit du 29 novembre 2026 : Alberto Núñez Feijóo après la victoire du PP.", "Madrid, noche del 29 de noviembre de 2026: Alberto Núñez Feijóo tras la victoria del PP.")),
  ],
  ret=("La censure constructive protège les gouvernements, mais une majorité introuvable les paralyse.",
       "La censura constructiva protege a los gobiernos, pero una mayoría imposible los paraliza."),
),
dict(
  t=("Les contre-pouvoirs", "Los contrapoderes"),
  subs=[
    (("Le Tribunal constitutionnel tranche les conflits", "El Tribunal Constitucional resuelve los conflictos"),
     ["Ses <strong>douze magistrats</strong>, nommés pour neuf ans par les Cortes, le gouvernement et le pouvoir judiciaire, jugent si les lois respectent la Constitution. Ils arbitrent aussi les disputes entre l'État et les régions. Ses décisions, sur le statut catalan en 2010 ou la loi d'amnistie, ont des effets politiques énormes. Comme sa composition dépend de majorités, les partis se disputent durement chaque <strong>nomination</strong>.",
      "Sus <strong>doce magistrados</strong>, nombrados por nueve años por las Cortes, el Gobierno y el poder judicial, deciden si las leyes respetan la Constitución. También arbitran los conflictos entre el Estado y las comunidades. Sus sentencias, sobre el estatuto catalán en 2010 o la ley de amnistía, tienen enormes efectos políticos. Como su composición depende de mayorías, los partidos pelean duramente cada <strong>nombramiento</strong>."]),
    (("Le gouvernement des juges a été bloqué cinq ans", "El gobierno de los jueces estuvo bloqueado cinco años"),
     ["Le <strong>Conseil général du pouvoir judiciaire</strong> nomme les hauts magistrats et veille à leur discipline. Ses membres sont élus par les Cortes aux trois cinquièmes, ce qui impose un accord entre les grands partis. Faute d'entente, il est resté sans renouvellement de fin 2018 à <strong>2024</strong>. Cet épisode a montré qu'une règle de consensus peut se retourner en veto et fragiliser l'image de la <strong>justice</strong>.",
      "El <strong>Consejo General del Poder Judicial</strong> nombra a los altos magistrados y vela por su disciplina. Sus miembros los eligen las Cortes por tres quintos, lo que obliga a los grandes partidos a pactar. Sin acuerdo, estuvo sin renovar desde finales de 2018 hasta <strong>2024</strong>. El episodio mostró que una regla de consenso puede convertirse en veto y dañar la imagen de la <strong>justicia</strong>."]),
    (("L'Europe et les régions limitent le pouvoir central", "Europa y las regiones limitan el poder central"),
     ["Membre de la Communauté européenne depuis <strong>1986</strong>, l'Espagne applique le droit de l'Union, qui prime sur ses lois dans les domaines concernés. En interne, les <strong>communautés autonomes</strong> ont leurs parlements et gèrent l'école ou la santé. Le président du gouvernement n'est donc pas tout-puissant : il doit compter avec Bruxelles, les juges et les exécutifs régionaux, parfois tenus par l'opposition.",
      "Miembro de la Comunidad Europea desde <strong>1986</strong>, España aplica el derecho de la Unión, que prima sobre sus leyes en las materias afectadas. Dentro, las <strong>comunidades autónomas</strong> tienen parlamentos propios y gestionan la escuela o la sanidad. El presidente del Gobierno no es, pues, todopoderoso: debe contar con Bruselas, los jueces y los gobiernos autonómicos, a veces en manos de la oposición."]),
  ],
  side=[
    ('fig', IM + 'systeme-tribunal-constitutionnel.webp', ("Bâtiment circulaire du Tribunal constitutionnel à Madrid", "Edificio circular del Tribunal Constitucional en Madrid"),
       ("Le siège du Tribunal constitutionnel, un bâtiment circulaire de Madrid (2013).", "La sede del Tribunal Constitucional, un edificio circular de Madrid (2013).")),
    ('lignes', ("Les 12 magistrats : qui les propose", "Los 12 magistrados: quién los propone"),
       [(("Congrès", "Congreso"), ("4", "4"), 100, '#14213d'), (("Sénat", "Senado"), ("4", "4"), 100, '#14213d'), (("Gouvernement", "Gobierno"), ("2", "2"), 50, '#b3282d'), (("Conseil du pouvoir judiciaire", "Consejo del Poder Judicial"), ("2", "2"), 50, '#b3282d')],
       ("Article 159 de la Constitution", "Artículo 159 de la Constitución")),
  ],
  ret=("Juges constitutionnels, pouvoir judiciaire, Europe et régions encadrent le gouvernement, et restent au cœur des batailles.",
       "Tribunal Constitucional, poder judicial, Europa y regiones limitan al Gobierno y siguen en el centro de las batallas."),
),
]

MOTS = [('la monarquía parlamentaria', 'la monarchie parlementaire'), ('las Cortes Generales', 'les Cortes (le Parlement)'),
        ('el Congreso de los Diputados', 'le Congrès des députés'), ('el escaño', 'le siège (au Parlement)'),
        ('la investidura', "l'investiture"), ('la moción de censura', 'la motion de censure'),
        ('el decreto-ley', 'le décret-loi'), ('la disolución', 'la dissolution'),
        ('la circunscripción', 'la circonscription'), ('el Tribunal Constitucional', 'le Tribunal constitutionnel')]

ARTICLE = dict(href='../../../../actualites/es/articles/sanchez-dissolution-cortes.html', img=A + 'sanchez-dissolution-cortes.webp',
  alt=("Pedro Sánchez annonce la dissolution des Cortes", "Pedro Sánchez anuncia la disolución de las Cortes"),
  meta=("Espagne · octobre 2026", "España · octubre de 2026"),
  titre=("Espagne : Sánchez dissout les Cortes et convoque des élections anticipées le 29 novembre", "España: Sánchez disuelve las Cortes y convoca elecciones anticipadas el 29 de noviembre"),
  resume=("Le <strong>5 octobre 2026</strong>, après le rejet de deux décrets sur le logement, le chef du gouvernement avance de neuf mois les <strong>élections</strong>.",
          "El <strong>5 de octubre de 2026</strong>, tras el rechazo de dos decretos de vivienda, el presidente del Gobierno adelanta nueve meses las <strong>elecciones</strong>."))

SOURCES = [
  (("Texte consolidé", "Texto consolidado"), 'BOE', '#fbe9ea', '#a3232a',
   ("La <strong>Constitution de 1978</strong> en version à jour, avec les titres sur les Cortes et le gouvernement.",
    "La <strong>Constitución de 1978</strong> actualizada, con los títulos sobre las Cortes y el Gobierno."),
   'https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229', ("BOE : Constitución Española", "BOE: Constitución Española")),
  (("23 décembre 2026", "23 diciembre 2026"), 'Libertad Digital', '#dff1ee', '#0b6158',
   ("La <strong>séance d'ouverture</strong> des nouvelles Cortes, en direct, avec l'élection de la présidente du Congrès.",
    "La <strong>sesión constitutiva</strong> de las nuevas Cortes en directo, con la elección de la presidenta del Congreso."),
   'https://www.libertaddigital.com/espana/politica/2026-12-23/constitucion-cortes-en-directo-7508649/', ("Libertad Digital : Constitución de las Cortes", "Libertad Digital: Constitución de las Cortes")),
  (("19 mai 2026", "19 mayo 2026"), 'La Moncloa', '#efe6f6', '#6a3490',
   ("La <strong>quatrième réforme</strong> constitutionnelle, qui donne à Formentera son propre sénateur.",
    "La <strong>cuarta reforma</strong> constitucional, que da a Formentera su propio senador."),
   'https://www.lamoncloa.gob.es/presidente/actividades/paginas/2026/190526-sanchez-reforma-articulo-formentera.aspx', ("La Moncloa : Reforma del artículo 69.3", "La Moncloa: Reforma del artículo 69.3")),
]
