"""Cours complet « La monarchie » (fiche 07 de l'Espagne), contenu bilingue (fr, es).

Construit par `python3 outils/civi-express/cours/bati.py monarchie`. Base : l'ancien chapitre « La monarchie
espagnole » (vérifié en novembre 2026) et des recherches de décembre 2026.
"""
IM = 'images/'
A = '../../../../actualites/es/images/'

META = dict(fichier='la-monarchie', langue='espagnol', dossier='Espagne', fil=('Espagne', 'La monarchie'),
  titre=("La monarchie espagnole · Civilisation hispanophone", "La monarquía española · Civilización hispánica"),
  og="La monarchie espagnole", photo=IM + 'monarchie-proclamation-2014.webp', pays='Espagne', accent='#7a5a10', gauche=4,
  desc=("Cours complet sur la monarchie espagnole : un roi qui règne sans gouverner, l'origine franquiste, les scandales et l'abdication de 2014, "
        "Felipe VI, Leonor et le débat sur la république, avec 10 mots pour ta copie. En français et en espagnol."))

HERO = dict(h1size=64,
  kick=('Civilisation hispanophone · Espagne · Fiche 07', 'Civilización hispánica · España · Ficha 07'),
  h1=("La<br>monarchie<br>espagnole", 'La<br>monarquía<br>española'),
  chapo=("Rétablie par la volonté de <strong>Franco</strong>, puis acceptée par la démocratie, la couronne espagnole ne gouverne pas : elle représente l'État et doit sans cesse prouver son <strong>utilité</strong>. Après les scandales qui ont conduit <strong>Juan Carlos Ier</strong> à abdiquer en 2014, son fils <strong>Felipe VI</strong> mise sur l'exemplarité, tandis que le débat entre monarchie et république reste ouvert.",
         "Restaurada por voluntad de <strong>Franco</strong> y aceptada después por la democracia, la corona española no gobierna: representa al Estado y debe demostrar sin cesar su <strong>utilidad</strong>. Tras los escándalos que llevaron a <strong>Juan Carlos I</strong> a abdicar en 2014, su hijo <strong>Felipe VI</strong> apuesta por la ejemplaridad, mientras el debate entre monarquía y república sigue abierto."),
  quote=("« Une monarchie rénovée pour <span style=\"white-space: nowrap\">un temps nouveau. »</span>",
         "«Una Monarquía renovada para <span style=\"white-space: nowrap\">un tiempo nuevo».</span>"),
  qsrc=("Felipe VI, discours de proclamation devant les Cortes, 19 juin 2014 (traduit)",
        "Felipe VI, discurso de proclamación ante las Cortes Generales, 19 de junio de 2014"),
  img=IM + 'monarchie-proclamation-2014.webp',
  alt=("Felipe VI en uniforme devant deux fauteuils dorés, la couronne posée devant lui, la reine Letizia à sa droite", "Felipe VI de uniforme ante dos sillones dorados, con la corona delante y la reina Letizia a su lado"),
  cap=("Madrid, 19 juin 2014 : proclamation de Felipe VI aux Cortes, la couronne posée à côté de lui sans couronnement.",
       "Madrid, 19 de junio de 2014: proclamación de Felipe VI en las Cortes, con la corona a su lado y sin coronación."),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [
    (("Un roi sans pouvoir", "Un rey sin poder"), ("Il signe et représente, le gouvernement décide et porte la responsabilité.", "Firma y representa; el Gobierno decide y asume la responsabilidad.")),
    (("Une légitimité à gagner", "Una legitimidad por ganar"), ("Héritée du franquisme, elle a été conquise par les actes puis abîmée par les scandales.", "Heredada del franquismo, se ganó con los hechos y la dañaron los escándalos.")),
    (("Un débat ouvert", "Un debate abierto"), ("L'opinion est partagée, mais changer de régime exigerait une révision très lourde.", "La opinión está dividida, pero cambiar de régimen exigiría una reforma muy difícil.")),
  ]),
)

CHAPS = [
dict(
  t=("Un roi qui règne sans gouverner", "Un rey que reina sin gobernar"),
  subs=[
    (("Le roi symbolise l'unité sans décider", "El rey simboliza la unidad sin decidir"),
     ["La Constitution fait du roi le <strong>chef de l'État</strong>, « symbole de son unité et de sa permanence ». Il arbitre et modère le fonctionnement des institutions, représente l'Espagne à l'étranger et commande en chef les forces armées. Mais il n'a ni programme, ni parti, ni budget politique à lui. Il incarne la <strong>continuité</strong> de l'État au-dessus des majorités, un peu comme les souverains britannique ou scandinaves.",
      "La Constitución convierte al rey en <strong>jefe del Estado</strong>, «símbolo de su unidad y permanencia». Arbitra y modera el funcionamiento de las instituciones, representa a España en el exterior y ejerce el mando supremo de las Fuerzas Armadas. Pero no tiene programa, ni partido, ni política propia. Encarna la <strong>continuidad</strong> del Estado por encima de las mayorías, como los soberanos británico o escandinavos."]),
    (("Chaque acte est contresigné", "Cada acto lleva un refrendo"),
     ["Un acte du roi n'a de valeur que s'il est signé aussi par le président du gouvernement, un ministre ou le président du Congrès : c'est le <strong>contreseing</strong>, le refrendo. Celui qui contresigne en répond. En échange, la personne du roi est <strong>inviolable</strong>, elle ne peut pas être jugée tant qu'il règne. Ce mécanisme protège la fonction, mais il a aussi empêché de juger Juan Carlos pour des faits commis sur le trône.",
      "Un acto del rey solo es válido si lo firman también el presidente del Gobierno, un ministro o el presidente del Congreso: es el <strong>refrendo</strong>. Quien refrenda responde de él. A cambio, la persona del rey es <strong>inviolable</strong>: no puede ser juzgada mientras reina. Este mecanismo protege la función, pero también impidió juzgar a Juan Carlos por hechos cometidos en el trono."]),
    (("Sa marge de manœuvre reste étroite", "Su margen de maniobra es estrecho"),
     ["Le roi promulgue les lois, convoque les élections et propose le candidat à l'investiture après avoir consulté les partis. Il ne peut pas refuser une loi votée ni choisir librement un gouvernement. Sa seule vraie liberté est d'organiser sa <strong>Maison</strong>, les services qui l'entourent. Dans les crises, ses mots pèsent pourtant : un discours télévisé peut rassembler une partie du pays et heurter une <strong>autre</strong>.",
      "El rey promulga las leyes, convoca las elecciones y propone al candidato a la investidura tras consultar a los partidos. No puede negarse a firmar una ley aprobada ni elegir libremente un gobierno. Su única libertad real es organizar su <strong>Casa</strong>, los servicios que lo rodean. En las crisis, sin embargo, sus palabras pesan: un discurso televisado puede unir a parte del país y herir a <strong>otra</strong>."]),
  ],
  side=[
    ('fig', IM + 'monarchie-zapatero-2008.webp', ("José Luis Rodríguez Zapatero prête serment devant Juan Carlos Ier et la reine Sofia", "José Luis Rodríguez Zapatero promete su cargo ante Juan Carlos I y la reina Sofía"),
       ("Avril 2008 : José Luis Rodríguez Zapatero prête serment devant le roi, à la Zarzuela.", "Abril de 2008: José Luis Rodríguez Zapatero promete su cargo ante el rey, en la Zarzuela.")),
    ('texte', ("Qui signe, qui répond", "Quién firma, quién responde"),
       [("Loi votée : signée par le roi, contresignée par le président du gouvernement", "Ley aprobada: el rey la sanciona y la refrenda el presidente del Gobierno"), ("Nomination du président : contresignée par le président du Congrès", "Nombramiento del presidente: lo refrenda el presidente del Congreso"), ("Nomination d'un ministre : proposée par le chef du gouvernement", "Nombramiento de un ministro: a propuesta del presidente del Gobierno")],
       ("Constitution, articles 64 et 100", "Constitución, artículos 64 y 100")),
  ],
  ret=("Le roi représente et signe, le gouvernement décide et rend des comptes.",
       "El rey representa y firma; el Gobierno decide y rinde cuentas."),
),
dict(
  t=("Une légitimité en trois temps", "Una legitimidad en tres tiempos"),
  subs=[
    (("Franco a choisi son successeur", "Franco eligió a su sucesor"),
     ["En 1931, la proclamation de la République fait partir Alphonse XIII. Vainqueur de la guerre, <strong>Franco</strong> ne le rappelle pas. Une loi de <strong>1947</strong> déclare l'Espagne royaume, mais lui laisse le droit de désigner son successeur. En <strong>1969</strong>, il choisit Juan Carlos, petit-fils d'Alphonse XIII, et écarte son père, jugé trop libéral. La couronne n'est donc pas restaurée selon l'ordre dynastique : elle est <strong>instaurée</strong> par la dictature.",
      "En 1931, la proclamación de la República obliga a marcharse a Alfonso XIII. Vencedor de la guerra, <strong>Franco</strong> no lo llama. Una ley de <strong>1947</strong> declara España reino, pero le reserva el derecho a nombrar sucesor. En <strong>1969</strong> elige a Juan Carlos, nieto de Alfonso XIII, y aparta a su padre, considerado demasiado liberal. La corona no se restaura, pues, según el orden dinástico: la <strong>instaura</strong> la dictadura."]),
    (("La démocratie la confirme en 1978", "La democracia la confirma en 1978"),
     ["Proclamé en novembre 1975, Juan Carlos accepte la <strong>démocratisation</strong> et renonce aux pouvoirs hérités du régime. La Constitution de <strong>1978</strong>, approuvée par référendum, fait de lui un monarque parlementaire. Son père ne renonce à ses droits qu'en 1977. Les Espagnols n'ont pourtant jamais voté sur la monarchie <strong>seule</strong> : ils ont accepté un texte d'ensemble, dans le climat de sortie de la dictature.",
      "Proclamado en noviembre de 1975, Juan Carlos acepta la <strong>democratización</strong> y renuncia a los poderes heredados del régimen. La Constitución de <strong>1978</strong>, aprobada en referéndum, lo convierte en un monarca parlamentario. Su padre solo renuncia a sus derechos en 1977. Sin embargo, los españoles nunca votaron sobre la monarquía <strong>por separado</strong>: aceptaron un texto de conjunto, en el clima de salida de la dictadura."]),
    (("Le roi gagne sa popularité par ses actes", "El rey gana popularidad con sus actos"),
     ["En s'opposant au coup d'État de <strong>1981</strong>, Juan Carlos devient le protecteur de la démocratie. Beaucoup de républicains de gauche se disent alors <strong>juancarlistes</strong> : ils soutiennent l'homme sans aimer l'institution. La couronne reste longtemps l'institution la mieux notée. Mais cette force a une faiblesse : une légitimité personnelle ne se transmet pas, et elle s'effondre si le roi déçoit ou se comporte mal.",
      "Al frenar el golpe de Estado de <strong>1981</strong>, Juan Carlos se convierte en el protector de la democracia. Muchos republicanos de izquierda se declaran entonces <strong>juancarlistas</strong>: apoyan al hombre sin querer la institución. La corona fue durante años la institución mejor valorada. Pero esa fuerza esconde una debilidad: una legitimidad personal no se hereda y se hunde si el rey decepciona o actúa mal."]),
  ],
  side=[
    ('fig', IM + 'monarchie-nixon-1971.webp', ("Juan Carlos et Sophie avec Richard et Pat Nixon à la Maison-Blanche", "Juan Carlos y Sofía con Richard y Pat Nixon en la Casa Blanca"),
       ("Janvier 1971 : le prince désigné par Franco est reçu à la Maison-Blanche.", "Enero de 1971: el príncipe designado por Franco, recibido en la Casa Blanca.")),
    ('lignes', ("Un siècle de chefs de l'État", "Un siglo de jefes del Estado"),
       [(("IIe République", "II República"), ("1931-1939", "1931-1939"), 16, '#14213d'), (("Franco", "Franco"), ("1939-1975", "1939-1975"), 76, '#b3282d'), (("Juan Carlos Ier", "Juan Carlos I"), ("1975-2014", "1975-2014"), 82, '#14213d'), (("Felipe VI", "Felipe VI"), ("depuis 2014", "desde 2014"), 26, '#14213d')],
       ("Durée approximative de chaque période", "Duración aproximada de cada periodo")),
  ],
  ret=("Née d'une décision de Franco, la couronne a gagné sa légitimité démocratique en 1978 et en 1981.",
       "Nacida de una decisión de Franco, la corona ganó su legitimidad democrática en 1978 y en 1981."),
),
dict(
  t=("Les scandales et l'abdication", "Los escándalos y la abdicación"),
  subs=[
    (("L'affaire Nóos atteint la famille royale", "El caso Nóos alcanza a la familia real"),
     ["À partir de 2011, la justice enquête sur <strong>Iñaki Urdangarin</strong>, gendre du roi : une association qu'il dirigeait a obtenu des contrats publics et détourné de l'argent. Sa femme, l'infante Cristina, est la première personne de la famille royale <strong>jugée</strong> ; elle est acquittée en 2017. Son mari est condamné et finira en prison. L'image d'une famille exemplaire s'effondre au pire moment, en pleine crise.",
      "A partir de 2011, la justicia investiga a <strong>Iñaki Urdangarin</strong>, yerno del rey: una asociación que dirigía obtuvo contratos públicos y desvió dinero. Su esposa, la infanta Cristina, es la primera persona de la familia real <strong>juzgada</strong>; queda absuelta en 2017. Su marido es condenado y acabará en prisión. La imagen de una familia ejemplar se derrumba en el peor momento, en plena crisis."]),
    (("La chasse au Botswana brise la confiance", "La cacería de Botsuana rompe la confianza"),
     ["En avril 2012, le roi se blesse lors d'une chasse à l'<strong>éléphant</strong> au Botswana, un voyage payé par un homme d'affaires. L'Espagne compte alors plus de 24 % de chômeurs et subit l'austérité. Le scandale est tel que Juan Carlos présente des excuses à la sortie de l'hôpital : « Je me suis trompé, cela ne se reproduira pas. » Jamais un roi d'Espagne ne s'était excusé <strong>publiquement</strong> ainsi.",
      "En abril de 2012, el rey se lesiona durante una cacería de <strong>elefantes</strong> en Botsuana, un viaje pagado por un empresario. España tiene entonces más del 24 % de paro y sufre la austeridad. El escándalo es tal que Juan Carlos pide perdón al salir del hospital: «Me he equivocado y no volverá a ocurrir». Nunca un rey de España se había disculpado así en <strong>público</strong>."]),
    (("Abdiquer pour sauver la couronne", "Abdicar para salvar la corona"),
     ["Le 2 juin <strong>2014</strong>, Juan Carlos annonce qu'il renonce au trône pour laisser la place à « une génération plus jeune ». Une loi organique valide l'abdication, et Felipe VI prête serment le 19 juin, sans couronnement. Changer de titulaire permet de reconstruire la confiance. Le soir même, des foules réclament cependant un <strong>référendum</strong> sur la république : la question ne s'est plus refermée.",
      "El 2 de junio de <strong>2014</strong>, Juan Carlos anuncia que renuncia al trono para dar paso a «una generación más joven». Una ley orgánica hace efectiva la abdicación y Felipe VI jura el 19 de junio, sin coronación. Cambiar de titular permite reconstruir la confianza. Esa misma noche, sin embargo, miles de personas piden un <strong>referéndum</strong> sobre la república: la cuestión no ha vuelto a cerrarse."]),
  ],
  side=[
    ('fig', IM + 'monarchie-loi-abdication.webp', ("Juan Carlos signe un document sur une table dorée, Mariano Rajoy debout à côté", "Juan Carlos firma un documento en una mesa dorada, con Mariano Rajoy de pie"),
       ("Juin 2014 : Juan Carlos signe la loi de sa propre abdication, devant Mariano Rajoy.", "Junio de 2014: Juan Carlos firma la ley de su abdicación ante Mariano Rajoy.")),
    ('lignes', ("Loi d'abdication au Congrès", "Ley de abdicación en el Congreso"),
       [(("Oui", "Sí"), ("299", "299"), 100, '#14213d'), (("Abstention", "Abstención"), ("23", "23"), 8, '#14213d'), (("Non", "No"), ("19", "19"), 6, '#b3282d'), (("Députés ayant voté", "Diputados votantes"), ("341", "341"), 97, '#14213d')],
       ("Vote du 11 juin 2014", "Votación del 11 de junio de 2014")),
  ],
  ret=("Les scandales ont détruit la légitimité personnelle de Juan Carlos et forcé la couronne à changer de visage.",
       "Los escándalos destruyeron la legitimidad personal de Juan Carlos y obligaron a la corona a cambiar de cara."),
),
dict(
  t=("Felipe VI, la couronne exemplaire", "Felipe VI, la corona ejemplar"),
  subs=[
    (("Le fils prend ses distances avec le père", "El hijo toma distancia del padre"),
     ["En mars <strong>2020</strong>, Felipe VI renonce à l'héritage de Juan Carlos et lui retire sa dotation publique, après des révélations sur des fonds cachés. En août, le roi émérite quitte l'Espagne pour <strong>Abou Dabi</strong>. La rupture est brutale, mais jugée nécessaire : la nouvelle monarchie doit montrer qu'elle ne protège pas les fautes passées, même quand elles viennent de la <strong>famille</strong> du souverain.",
      "En marzo de <strong>2020</strong>, Felipe VI renuncia a la herencia de Juan Carlos y le retira su asignación pública tras las revelaciones sobre fondos ocultos. En agosto, el rey emérito se marcha a <strong>Abu Dabi</strong>. La ruptura es brusca, pero se considera necesaria: la nueva monarquía debe demostrar que no protege las faltas del pasado, aunque vengan de la propia <strong>familia</strong> del soberano."]),
    (("Des comptes plus transparents", "Unas cuentas más transparentes"),
     ["La Maison du roi a réduit la famille royale officielle, interdit les cadeaux de valeur et ouvert ses comptes à un audit. Depuis <strong>2022</strong>, la Cour des comptes contrôle sa gestion, et Felipe VI a publié son patrimoine personnel. La dotation publique reste modeste par rapport à d'autres monarchies d'Europe. La <strong>transparence</strong> est devenue l'argument principal des défenseurs de la couronne face aux critiques.",
      "La Casa del Rey ha reducido la familia real oficial, prohibido los regalos de valor y sometido sus cuentas a una auditoría. Desde <strong>2022</strong>, el Tribunal de Cuentas controla su gestión y Felipe VI ha publicado su patrimonio personal. La asignación que recibe del Estado sigue siendo modesta en comparación con la de otras monarquías europeas. La <strong>transparencia</strong> es hoy el principal argumento de los defensores de la corona frente a las críticas."]),
    (("Le discours de 2017 a divisé la Catalogne", "El discurso de 2017 dividió Cataluña"),
     ["Deux jours après le référendum illégal du <strong>1er octobre 2017</strong>, le roi accuse à la télévision les dirigeants catalans d'une « déloyauté inadmissible ». Une partie du pays salue la défense de la Constitution ; beaucoup de Catalans y voient un roi qui choisit un camp, sans un mot pour les violences policières. Depuis, la couronne est une cible du <strong>souverainisme</strong>, qui boycotte souvent ses visites et ses cérémonies.",
      "Dos días después del referéndum ilegal del <strong>1 de octubre de 2017</strong>, el rey acusa por televisión a los dirigentes catalanes de una «deslealtad inadmisible». Parte del país aplaude la defensa de la Constitución; muchos catalanes ven en él a un rey que toma partido, sin una palabra sobre las cargas policiales. Desde entonces la corona es un blanco del <strong>soberanismo</strong>, que suele boicotear sus actos."]),
  ],
  side=[
    ('fig', IM + 'monarchie-felipe-famille-2014.webp', ("Felipe VI salue militairement avec la reine Letizia et leurs deux filles", "Felipe VI saluda militarmente con la reina Letizia y sus dos hijas"),
       ("Juin 2014 : la famille royale devant le Congrès.", "Junio de 2014: la familia real ante el Congreso.")),
    ('lignes', ("La Maison du roi en chiffres", "La Casa del Rey en cifras"),
       [(("Dotation annuelle", "Asignación anual"), ("8,43 M€", "8,43 M€"), 100, '#14213d'), (("Patrimoine publié du roi", "Patrimonio publicado del rey"), ("2,57 M€", "2,57 M€"), 30, '#b3282d')],
       ("Casa de S. M. el Rey", "Casa de S. M. el Rey")),
    ('texte', ("Le roi sur le terrain", "El rey sobre el terreno"),
       [("Novembre 2024 : accueil hostile à Paiporta après les inondations", "Noviembre de 2024: recibimiento hostil en Paiporta tras las inundaciones")],
       ("Presse espagnole", "Prensa española")),
  ],
  ret=("Felipe VI a rendu la couronne plus sobre, mais il ne peut pas rester neutre dans les crises territoriales.",
       "Felipe VI ha hecho más sobria la corona, pero no puede ser neutral en las crisis territoriales."),
),
dict(
  t=("Leonor et l'avenir de la couronne", "Leonor y el futuro de la corona"),
  subs=[
    (("Une héritière formée à servir", "Una heredera formada para servir"),
     ["Princesse des Asturies depuis 2014, <strong>Leonor</strong> a juré la Constitution à ses 18 ans, le 31 octobre 2023. Elle a ensuite suivi trois ans de formation militaire, une année par armée, puis est entrée en septembre 2026 à l'université <strong>Carlos III</strong> pour étudier la science politique. Sans coup d'État à arrêter, elle devra fonder sa légitimité sur la compétence, la présence et le service rendu au pays.",
      "Princesa de Asturias desde 2014, <strong>Leonor</strong> juró la Constitución al cumplir 18 años, el 31 de octubre de 2023. Después siguió tres años de formación militar, uno por cada ejército, y en septiembre de 2026 entró en la universidad <strong>Carlos III</strong> para estudiar Ciencias Políticas. Sin un golpe que detener, deberá fundar su legitimidad en la competencia, la presencia y el servicio al país."]),
    (("La Constitution préfère encore les hommes", "La Constitución aún prefiere a los hombres"),
     ["À degré égal de parenté, la règle de succession favorise encore l'homme sur la femme. Leonor n'ayant qu'une sœur, cela ne change rien pour elle, et elle sera la première reine régnante depuis <strong>Isabelle II</strong>, au XIXe siècle. Mais le texte reste en contradiction avec l'égalité qu'il proclame ailleurs. Beaucoup souhaitent le corriger, sans que personne ose ouvrir le <strong>chantier</strong>.",
      "A igual grado de parentesco, la regla sucesoria aún favorece al hombre sobre la mujer. Como Leonor solo tiene una hermana, no le afecta, y será la primera reina titular desde <strong>Isabel II</strong>, en el siglo XIX. Pero el texto sigue contradiciendo la igualdad que proclama en otros artículos. Muchos quieren corregirlo, sin que nadie se atreva a abrir el <strong>melón</strong>."]),
    (("Réformer la couronne est très difficile", "Reformar la corona es muy difícil"),
     ["Toucher aux articles sur la couronne impose la procédure renforcée : deux tiers des deux chambres, <strong>dissolution</strong>, nouveau vote aux deux tiers et référendum. Aucun grand parti ne veut ouvrir ce débat, qui pourrait vite porter sur la forme même de l'État. La difficulté juridique protège donc la <strong>monarchie</strong> autant que sa popularité : même critiquée, elle est presque impossible à supprimer sans un large consensus.",
      "Tocar los artículos sobre la corona exige el procedimiento agravado: dos tercios de ambas cámaras, <strong>disolución</strong>, nueva votación por dos tercios y referéndum. Ningún gran partido quiere abrir este debate, que pronto versaría sobre la forma misma del Estado. La dificultad jurídica protege, pues, a la <strong>monarquía</strong> tanto como su popularidad: aun criticada, es casi imposible suprimirla sin un amplio consenso."]),
  ],
  side=[
    ('fig', IM + 'monarchie-jura-leonor.webp', ("Le Congrès couvert d'une grande tenture aux armes royales, un tapis rouge devant", "El Congreso cubierto con un gran repostero con las armas reales y una alfombra roja delante"),
       ("Octobre 2023 : le Congrès pavoisé pour le serment de Leonor.", "Octubre de 2023: el Congreso engalanado para la jura de Leonor.")),
    ('texte', ("La formation de Leonor", "La formación de Leonor"),
       [("<b>2023-2024</b> : armée de terre, à Saragosse", "<b>2023-2024</b>: Ejército de Tierra, en Zaragoza"), ("<b>2025</b> : marine, avec le navire-école Elcano", "<b>2025</b>: Armada, en el buque escuela Elcano"), ("<b>2025-2026</b> : armée de l'air, à San Javier", "<b>2025-2026</b>: Ejército del Aire, en San Javier"), ("<b>Été 2027</b> : grades d'officier attendus", "<b>Verano de 2027</b>: despachos de oficial previstos")],
       ("Casa de S. M. el Rey", "Casa de S. M. el Rey")),
  ],
  ret=("La succession est assurée et préparée, mais la règle reste inégale et presque impossible à réformer.",
       "La sucesión está asegurada y preparada, pero la regla sigue siendo desigual y casi imposible de reformar."),
),
dict(
  t=("Monarchie ou république ?", "¿Monarquía o república?"),
  subs=[
    (("L'opinion est coupée en deux", "La opinión está partida en dos"),
     ["Une enquête d'octobre 2026 donne la monarchie et la république à <strong>égalité</strong> si l'on votait, et davantage de personnes souhaitent un référendum que le contraire. L'institut public <strong>CIS</strong> ne pose plus la question sur la monarchie depuis 2015, ce que les critiques jugent protecteur pour elle. Les sondages privés varient selon la formulation : la couronne ne fait plus l'unanimité, sans qu'une majorité nette réclame sa fin.",
      "Una encuesta de octubre de 2026 sitúa monarquía y república en <strong>empate</strong> si hubiera que votar, y hay más personas que quieren un referéndum que las que lo rechazan. El instituto público <strong>CIS</strong> no pregunta por la monarquía desde 2015, algo que los críticos ven como protección. Las encuestas privadas varían según la pregunta: la corona ya no genera unanimidad, sin que una mayoría clara exija su fin."]),
    (("La fracture est générationnelle et territoriale", "La fractura es generacional y territorial"),
     ["Les jeunes, qui n'ont connu ni la Transition ni 1981, sont plus favorables à la république que les plus âgés. Le rejet est aussi fort à <strong>gauche</strong> et dans les territoires à identité nationale, Catalogne, Pays basque, Galice. À droite, la couronne symbolise l'unité de l'Espagne. La question de la forme de l'État recoupe ainsi les autres <strong>clivages</strong> du pays, sur la mémoire et le territoire.",
      "Los jóvenes, que no vivieron la Transición ni 1981, son más favorables a la república que los mayores. El rechazo es fuerte también en la <strong>izquierda</strong> y en los territorios con identidad nacional propia: Cataluña, País Vasco, Galicia. Para la derecha, la corona simboliza la unidad de España. La forma del Estado se cruza así con las demás <strong>fracturas</strong> del país, sobre la memoria y el territorio."]),
    (("L'ombre du roi émérite demeure", "La sombra del rey emérito persiste"),
     ["Installé à Abou Dabi, Juan Carlos publie fin 2025 ses mémoires, <strong>Reconciliación</strong>, où il défend son bilan. Une partie de la droite réclame son retour définitif, la gauche s'y oppose. La Zarzuela répond qu'il peut revenir quand il veut, à condition de rétablir sa <strong>résidence fiscale</strong> en Espagne. Chaque retour ponctuel relance la polémique et rappelle les scandales que Felipe VI veut faire oublier.",
      "Instalado en Abu Dabi, Juan Carlos publica a finales de 2025 sus memorias, <strong>Reconciliación</strong>, donde defiende su legado. Parte de la derecha pide su regreso definitivo y la izquierda se opone. La Zarzuela responde que puede volver cuando quiera, siempre que recupere su <strong>residencia fiscal</strong> en España. Cada visita reaviva la polémica y recuerda los escándalos que Felipe VI quiere dejar atrás."]),
  ],
  side=[
    ('fig', IM + 'monarchie-manifestation-sol.webp', ("Des drapeaux républicains rouge, jaune et violet autour d'une statue équestre à Madrid", "Banderas republicanas roja, amarilla y morada alrededor de una estatua ecuestre en Madrid"),
       ("Juin 2014 : des drapeaux républicains à la Puerta del Sol, à Madrid.", "Junio de 2014: banderas republicanas en la Puerta del Sol, en Madrid.")),
    ('lignes', ("Si l'on votait (octobre 2026)", "Si hubiera que votar (octubre de 2026)"),
       [(("Monarchie", "Monarquía"), ("37 %", "37 %"), 37, '#14213d'), (("République", "República"), ("37 %", "37 %"), 37, '#b3282d'), (("Blanc ou abstention", "Blanco o abstención"), ("15 %", "15 %"), 15, '#14213d'), (("Ne sait pas", "No sabe"), ("11 %", "11 %"), 11, '#14213d')],
       ("Ateneo del Dato pour elDiario.es, 1 500 personnes", "Ateneo del Dato para elDiario.es, 1500 personas")),
  ],
  ret=("La monarchie est contestée mais protégée : son sort dépend de l'exemplarité du roi et d'un consensus introuvable.",
       "La monarquía está cuestionada pero protegida: su futuro depende de la ejemplaridad del rey y de un consenso imposible."),
),
]

MOTS = [('la monarquía parlamentaria', 'la monarchie parlementaire'), ('el jefe del Estado', "le chef de l'État"),
        ('el refrendo', 'le contreseing'), ('la inviolabilidad', "l'inviolabilité"),
        ('la abdicación', "l'abdication"), ('el rey emérito', 'le roi émérite'),
        ('la heredera', "l'héritière"), ('la ejemplaridad', "l'exemplarité"),
        ('la sucesión', 'la succession'), ('el republicanismo', 'le républicanisme')]

ARTICLE = dict(href='../../../../actualites/es/articles/espagne-reyes-visite-ceuta-2026.html', img=A + 'espagne-reyes-visite-ceuta-2026.webp',
  alt=("Felipe VI et Letizia saluent la foule à Ceuta", "Felipe VI y Letizia saludan a la multitud en Ceuta"),
  meta=("Espagne · octobre 2026", "España · octubre de 2026"),
  titre=("Espagne : Felipe VI et Letizia à Ceuta, première visite d'un roi depuis 2007", "España: Felipe VI y Letizia en Ceuta, primera visita de un rey desde 2007"),
  resume=("Le <strong>13 octobre 2026</strong>, à Ceuta, le roi affirme que la <strong>souveraineté</strong> de l'Espagne n'est « pas négociable ».",
          "El <strong>13 de octubre de 2026</strong>, en Ceuta, el rey afirma que la <strong>soberanía</strong> de España «no es negociable»."))

SOURCES = [
  (("18 juin 2014", "18 junio 2014"), 'BOE', '#fbe9ea', '#a3232a',
   ("La <strong>loi organique</strong> qui rend effective l'abdication de Juan Carlos Ier.",
    "La <strong>ley orgánica</strong> que hace efectiva la abdicación de Juan Carlos I."),
   'https://www.boe.es/buscar/act.php?id=BOE-A-2014-6476', ("BOE : Ley Orgánica 3/2014", "BOE: Ley Orgánica 3/2014")),
  (("16 novembre 2026", "16 noviembre 2026"), 'elDiario.es', '#dff1ee', '#0b6158',
   ("Une enquête sur la <strong>monarchie et la république</strong>, avec les écarts selon l'âge.",
    "Una encuesta sobre <strong>monarquía y república</strong>, con las diferencias por edad."),
   'https://www.eldiario.es/politica/mayoria-espanoles-quiere-referendum-monarquia-republica_1_13582795.html', ("elDiario.es : encuesta sobre monarquía y república", "elDiario.es: encuesta sobre monarquía y república")),
  (("27 février 2026", "27 febrero 2026"), 'Infobae', '#efe6f6', '#6a3490',
   ("La condition posée par la Zarzuela au <strong>retour</strong> du roi émérite.",
    "La condición que pone la Zarzuela al <strong>regreso</strong> del rey emérito."),
   'https://www.infobae.com/espana/2026/02/27/la-casa-real-advierte-a-juan-carlos-i-puede-volver-cuando-quiera-pero-debe-recuperar-la-residencia-fiscal-en-espana/', ("Infobae : La Casa Real advierte a Juan Carlos I", "Infobae: La Casa Real advierte a Juan Carlos I")),
]
