"""Cours complet « La mémoire historique » (fiche 05 de l'Espagne), contenu bilingue (fr, es).

Construit par `python3 outils/civi-express/cours/bati.py memoire`. Base : l'ancien chapitre « Le devoir de mémoire »
(vérifié en novembre 2026) et des recherches de décembre 2026.
"""
IM = 'images/'
A = '../../../../actualites/es/images/'

META = dict(fichier='la-memoire-historique', langue='espagnol', dossier='Espagne', fil=('Espagne', 'La mémoire historique'),
  titre=("La mémoire historique en Espagne · Civilisation hispanophone", "La memoria histórica en España · Civilización hispánica"),
  og="La mémoire historique en Espagne", photo=IM + 'memoire-exhumation-armh.webp', pays='Espagne', accent='#2f5a3c', gauche=3,
  desc=("Cours complet sur la mémoire historique en Espagne : le silence de 1977, les fosses rouvertes, les lois de 2007 et 2022, "
        "l'exhumation de Franco et la contre-offensive de PP et Vox, avec 10 mots pour ta copie. En français et en espagnol."))

HERO = dict(h1size=62,
  kick=('Civilisation hispanophone · Espagne · Fiche 05', 'Civilización hispánica · España · Ficha 05'),
  h1=("La mémoire<br>historique", 'La memoria<br>histórica'),
  chapo=("Des dizaines de milliers de victimes de la guerre civile et de la dictature reposent encore dans des <strong>fosses communes</strong>. La Transition avait fait le choix du <strong>silence</strong> ; à partir de 2000, les petits-enfants des vaincus réclament leurs morts. L'État finit par légiférer, exhume Franco, puis fait de la recherche des disparus une obligation. Cette mémoire reste <strong>disputée</strong>, et l'alternance de 2026 la remet en cause.",
         "Decenas de miles de víctimas de la guerra civil y de la dictadura siguen en <strong>fosas comunes</strong>. La Transición optó por el <strong>silencio</strong>; desde el año 2000, los nietos de los vencidos reclaman a sus muertos. El Estado acaba legislando, exhuma a Franco y convierte la búsqueda de desaparecidos en una obligación. Esta memoria sigue <strong>en disputa</strong>, y la alternancia de 2026 la vuelve a cuestionar."),
  quote=("« Paix, pitié <span style=\"white-space: nowrap\">et pardon. »</span>",
         "«Paz, piedad <span style=\"white-space: nowrap\">y perdón».</span>"),
  qsrc=("Manuel Azaña, président de la République, discours de Barcelone, juillet 1938 (traduit)",
        "Manuel Azaña, presidente de la República, discurso de Barcelona, julio de 1938"),
  img=IM + 'memoire-exhumation-armh.webp',
  alt=("Deux personnes fouillent une fosse et dégagent des ossements", "Dos personas excavan una fosa y destapan restos óseos"),
  cap=("Exhumation d'une fosse de victimes de la guerre civile dans le Bierzo, en 2008, par l'association ARMH.",
       "Exhumación de una fosa de víctimas de la guerra civil en El Bierzo, en 2008, por la asociación ARMH."),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [
    (("Un silence négocié", "Un silencio pactado"), ("L'amnistie de 1977 protège opposants et agents du régime, et laisse les vaincus sans sépulture.", "La amnistía de 1977 protege a opositores y agentes del régimen y deja a los vencidos sin sepultura.")),
    (("Une mémoire d'État tardive", "Una memoria de Estado tardía"), ("Lois de 2007 puis 2022 : des victimes reconnues et des fosses rouvertes par l'État.", "Leyes de 2007 y 2022: víctimas reconocidas y fosas abiertas por el Estado.")),
    (("Une bataille politique", "Una batalla política"), ("La droite et l'extrême droite veulent remplacer ces lois par des « lois de concorde ».", "La derecha y la extrema derecha quieren sustituir esas leyes por «leyes de concordia».")),
  ]),
)

CHAPS = [
dict(
  t=("Le silence fondateur", "El silencio fundacional"),
  subs=[
    (("La loi d'amnistie libère les uns et protège les autres", "La ley de amnistía libera a unos y protege a otros"),
     ["Adoptée en octobre <strong>1977</strong>, d'abord réclamée par l'opposition, la <strong>loi d'amnistie</strong> vide les prisons de leurs détenus politiques et permet le retour des exilés. Elle éteint aussi la responsabilité pénale des agents de l'État pour les délits commis contre les personnes. La même loi libère les victimes et protège leurs bourreaux. Des instances de l'ONU jugent aujourd'hui qu'elle installe une <strong>impunité</strong> contraire au droit international.",
      "Aprobada en octubre de <strong>1977</strong> y reclamada primero por la oposición, la <strong>Ley de Amnistía</strong> vacía las cárceles de presos políticos y permite volver a los exiliados. Extingue también la responsabilidad penal de los agentes del Estado por los delitos contra las personas. La misma ley libera a las víctimas y protege a sus verdugos. Organismos de la ONU consideran hoy que instala una <strong>impunidad</strong> contraria al derecho internacional."]),
    (("Le « pacte de l'oubli » est un accord sans texte", "El «pacto del olvido» es un acuerdo sin texto"),
     ["Les partis de la Transition s'accordent tacitement à ne pas utiliser le passé dans la lutte politique, à ne juger personne et à ne pas rouvrir la question des responsabilités. Cet accord repose sur une équivalence : <strong>tout le monde a souffert</strong>, tout le monde a fauté. Elle place sur le même plan la répression d'un État et les violences d'une guerre, et c'est ce que le mouvement mémoriel <strong>contestera</strong> vingt ans plus tard.",
      "Los partidos de la Transición acuerdan tácitamente no usar el pasado en la lucha política, no juzgar a nadie y no reabrir las responsabilidades. El acuerdo descansa en una equivalencia: <strong>todos sufrieron</strong>, todos tuvieron culpa. Pone en el mismo plano la represión de un Estado y las violencias de una guerra, y es eso lo que el movimiento memorialista <strong>cuestionará</strong> veinte años después."]),
    (("La dictature avait déjà honoré ses seuls morts", "La dictadura ya había honrado solo a sus muertos"),
     ["La violence a frappé des deux côtés, mais les morts n'ont pas eu le même sort. Dès 1940, le régime recense les « <strong>crimes rouges</strong> », exhume ses victimes, les honore et indemnise leurs familles. Les plaques aux « tombés pour Dieu et pour l'Espagne » couvrent les églises. Les vaincus restent dans les fossés, au bord des routes, sans nom ni tombe : la démocratie hérite d'un <strong>déséquilibre matériel</strong> considérable.",
      "La violencia golpeó a ambos bandos, pero los muertos no tuvieron la misma suerte. Desde 1940, el régimen investiga los «<strong>crímenes rojos</strong>», exhuma a sus víctimas, las honra e indemniza a sus familias. Las placas a los «caídos por Dios y por España» cubren las iglesias. Los vencidos permanecen en cunetas y tapias, sin nombre ni tumba: la democracia hereda un enorme <strong>desequilibrio material</strong>."]),
  ],
  side=[
    ('fig', IM + 'memoire-carte-fosses.webp', ("Carte d'Espagne couverte de points rouges, verts et jaunes", "Mapa de España cubierto de puntos rojos, verdes y amarillos"),
       ("La carte officielle des fosses (ministère de la Justice, 2011) : en rouge, exhumées en tout ou en partie ; en vert, intactes ; en jaune, transférées au Valle de los Caídos.", "El mapa oficial de fosas (Ministerio de Justicia, 2011): en rojo, exhumadas total o parcialmente; en verde, intactas; en amarillo, trasladadas al Valle de los Caídos.")),
    ('lignes', ("Des disparus par dizaines de milliers", "Desaparecidos por decenas de miles"),
       [(("Disparus de 1936 à 1951 (juge Garzón, 2008)", "Desaparecidos de 1936 a 1951 (juez Garzón, 2008)"), ("114 226", "114 226"), 100, '#14213d'), (("Dépouilles déplacées au Valle de los Caídos", "Restos trasladados al Valle de los Caídos"), ("environ 34 000", "unos 34 000"), 30, '#b3282d')],
       ("Audience nationale, 2008, et recensement du Valle", "Audiencia Nacional, 2008, y censo del Valle")),
  ],
  ret=("La démocratie commence par un silence négocié, qui laisse les morts des vaincus sans sépulture.",
       "La democracia empieza con un silencio pactado que deja a los muertos vencidos sin sepultura."),
),
dict(
  t=("Les fosses rouvertes", "Las fosas reabiertas"),
  subs=[
    (("Les petits-enfants des vaincus rompent le silence", "Los nietos de los vencidos rompen el silencio"),
     ["En octobre <strong>2000</strong>, le journaliste <strong>Emilio Silva</strong> fait exhumer à Priaranza del Bierzo la fosse où son grand-père avait été jeté en 1936. Cette première fouille scientifique, avec archéologues et identification par l'ADN, fait grand bruit. Naît alors l'<strong>Association pour la récupération de la mémoire historique</strong>, suivie de dizaines d'autres. Les petits-enfants ne réclament pas vengeance : ils veulent savoir où sont les <strong>corps</strong>.",
      "En octubre de <strong>2000</strong>, el periodista <strong>Emilio Silva</strong> hace exhumar en Priaranza del Bierzo la fosa donde habían arrojado a su abuelo en 1936. La primera excavación científica, con arqueólogos e identificación por ADN, tiene gran eco. Nace entonces la <strong>Asociación para la Recuperación de la Memoria Histórica</strong>, seguida de decenas de otras. Los nietos no piden venganza: quieren saber dónde están los <strong>cuerpos</strong>."]),
    (("La loi de 2007 reconnaît les victimes sans juger personne", "La ley de 2007 reconoce a las víctimas sin juzgar a nadie"),
     ["Portée par le socialiste <strong>Zapatero</strong>, lui-même petit-fils d'un officier républicain fusillé, la <strong>loi de mémoire historique</strong> déclare illégitimes les tribunaux franquistes, ordonne le retrait des symboles de la dictature et aide les exhumations. Elle est votée sans le PP, qui dénonce une rupture du consensus, et jugée timide à gauche. Sous <strong>Rajoy</strong>, ses crédits sont réduits à zéro : une loi peut vivre sans moyens.",
      "Impulsada por el socialista <strong>Zapatero</strong>, nieto de un capitán republicano fusilado, la <strong>Ley de Memoria Histórica</strong> declara ilegítimos los tribunales franquistas, ordena retirar los símbolos de la dictadura y ayuda a las exhumaciones. Se aprueba sin el PP, que denuncia la ruptura del consenso, y la izquierda la juzga tímida. Con <strong>Rajoy</strong>, su presupuesto baja a cero: una ley puede vivir sin medios."]),
    (("La justice espagnole reste fermée", "La justicia española permanece cerrada"),
     ["En <strong>2008</strong>, le juge <strong>Baltasar Garzón</strong> ouvre une enquête sur les disparitions de la dictature, qu'il qualifie de crimes contre l'humanité. Poursuivi pour cette instruction, il est acquitté en 2012, mais le Tribunal suprême juge que l'amnistie et la prescription interdisent tout procès. Les victimes se tournent alors vers l'<strong>Argentine</strong>, où une plainte, dite « querella argentina », reste la seule enquête judiciaire ouverte à l'étranger.",
      "En <strong>2008</strong>, el juez <strong>Baltasar Garzón</strong> abre una causa sobre las desapariciones de la dictadura, que califica de crímenes contra la humanidad. Procesado por ello, es absuelto en 2012, pero el Tribunal Supremo declara que la amnistía y la prescripción impiden cualquier juicio. Las víctimas acuden entonces a <strong>Argentina</strong>, donde la llamada «querella argentina» sigue siendo la principal vía judicial abierta en el extranjero."]),
  ],
  side=[
    ('fig', IM + 'memoire-fosse-estepar.webp', ("Une fosse rectangulaire remplie de squelettes, étiquetés par des archéologues", "Una fosa rectangular llena de esqueletos numerados por arqueólogos"),
       ("Estépar (Burgos), juillet 2014 : la fosse de républicains tués en 1936, fouillée et numérotée par des archéologues à la demande des familles.", "Estépar (Burgos), julio de 2014: fosa de republicanos asesinados en 1936, excavada y numerada.")),
    ('fig', IM + 'memoire-garzon-esma.webp', ("Le juge Garzón souriant aux côtés d'une femme coiffée d'un foulard blanc", "El juez Garzón sonriente junto a una mujer con pañuelo blanco"),
       ("Buenos Aires, 2005 : Garzón, qui avait fait arrêter Pinochet à Londres en 1998, visite l'ancien centre de torture de l'ESMA avec une Mère de la place de Mai.", "Buenos Aires, 2005: Garzón visita la ESMA, antiguo centro de tortura, con una Madre de Plaza de Mayo.")),
  ],
  ret=("Le mouvement des familles fait d'une affaire privée une question d'État, mais la voie judiciaire reste fermée.",
       "El movimiento de las familias convierte un asunto privado en cuestión de Estado, pero la vía judicial sigue cerrada."),
),
dict(
  t=("La mémoire d'État", "La memoria de Estado"),
  subs=[
    (("Franco quitte son mausolée en 2019", "Franco abandona su mausoleo en 2019"),
     ["Après des mois de recours de la famille, le gouvernement de <strong>Pedro Sánchez</strong> exhume le dictateur du <strong>Valle de los Caídos</strong> le 24 octobre <strong>2019</strong> et le transfère dans un caveau familial au cimetière de Mingorrubio. L'opération, retransmise en direct, met fin à une anomalie : un dictateur dans un monument d'État. Quatre ans plus tard, les restes du fondateur de la Phalange quittent aussi la basilique, et des cryptes sont <strong>ouvertes</strong>.",
      "Tras meses de recursos de la familia, el gobierno de <strong>Pedro Sánchez</strong> exhuma al dictador del <strong>Valle de los Caídos</strong> el 24 de octubre de <strong>2019</strong> y lo traslada a una cripta familiar en el cementerio de Mingorrubio. La operación, retransmitida en directo, acaba con una anomalía: un dictador en un monumento del Estado. Cuatro años después, salen también los restos del fundador de la Falange y se abren <strong>criptas</strong>."]),
    (("La loi de 2022 confie les exhumations à l'État", "La ley de 2022 confía las exhumaciones al Estado"),
     ["La <strong>loi de mémoire démocratique</strong> remplace celle de 2007 : on ne parle plus seulement d'histoire, mais de droits de l'homme, de <strong>vérité, justice et réparation</strong>. L'État doit chercher les disparus, créer une banque d'ADN, annuler les condamnations de la dictature et nommer un procureur spécialisé. Le site devient <strong>Cuelgamuros</strong>. L'exaltation du franquisme peut entraîner des sanctions, et la dictature entre dans les programmes scolaires.",
      "La Ley de <strong>Memoria Democrática</strong> sustituye a la de 2007: ya no se habla solo de historia, sino de derechos humanos, de <strong>verdad, justicia y reparación</strong>. El Estado debe buscar a los desaparecidos, crear un banco de ADN, anular las condenas de la dictadura y nombrar un fiscal especializado. El recinto pasa a llamarse <strong>Cuelgamuros</strong>. La exaltación del franquismo puede sancionarse y la dictadura entra en los programas escolares."]),
    (("Le bilan avance, mais lentement", "El balance avanza, pero despacio"),
     ["Depuis <strong>2019</strong>, des milliers de dépouilles ont été retrouvées, mais beaucoup restent introuvables et les identifications sont rares : les familles vieillissent, l'ADN se dégrade, des fosses ont disparu sous les routes. À Cuelgamuros, le travail est très difficile dans des cryptes humides où les restes sont mêlés. La mémoire reconnaît les victimes, mais aucun responsable n'est <strong>jugé</strong>, et tout dépend des crédits et des majorités.",
      "Desde <strong>2019</strong> se han recuperado miles de restos, pero muchos siguen sin aparecer y las identificaciones son escasas: las familias envejecen, el ADN se degrada, algunas fosas han quedado bajo carreteras. En Cuelgamuros, el trabajo es muy difícil en criptas húmedas donde los restos están mezclados. La memoria reconoce a las víctimas, pero ningún responsable es <strong>juzgado</strong>, y todo depende del presupuesto y de las mayorías."]),
  ],
  side=[
    ('fig', IM + 'memoire-cuelgamuros.webp', ("La basilique et ses arcades devant une colline surmontée d'une croix", "La basílica y sus arcadas ante un monte coronado por una cruz"),
       ("Le Valle de Cuelgamuros, ancien Valle de los Caídos, dans la sierra de Guadarrama.", "El Valle de Cuelgamuros, antiguo Valle de los Caídos, en la sierra de Guadarrama.")),
    ('lignes', ("Corps retrouvés (bilans officiels)", "Cuerpos recuperados (balances oficiales)"),
       [(("Depuis 2019, jusqu'à fin 2025", "Desde 2019, hasta finales de 2025"), ("8 941", "8941"), 100, '#14213d'), (("Cuelgamuros : familles qui réclament un proche", "Cuelgamuros: familias que reclaman a un allegado"), ("≈ 220", "≈ 220"), 2, '#14213d'), (("Cuelgamuros : corps retrouvés", "Cuelgamuros: cuerpos hallados"), ("602", "602"), 7, '#b3282d'), (("Cuelgamuros : identifiés et rendus", "Cuelgamuros: identificados y entregados"), ("25", "25"), 1, '#b3282d')],
       ("Bilans repris par la presse (Que.es, Infobae/EFE, 2026)", "Balances recogidos por la prensa (Que.es, Infobae/EFE, 2026)")),
  ],
  ret=("Avec 2019 et 2022, l'État prend en charge la mémoire des victimes sans pouvoir juger les coupables.",
       "Con 2019 y 2022, el Estado asume la memoria de las víctimas sin poder juzgar a los culpables."),
),
dict(
  t=("Des victimes longtemps oubliées", "Víctimas olvidadas durante mucho tiempo"),
  subs=[
    (("Les femmes ont subi une répression spécifique", "Las mujeres sufrieron una represión específica"),
     ["Les femmes proches des vaincus n'ont pas seulement été emprisonnées ou exécutées. Beaucoup ont été <strong>tondues</strong>, purgées à l'huile de ricin et exhibées dans les rues, privées de travail ou séparées de leurs enfants. La honte a longtemps imposé le silence, y compris dans les familles. Les historiennes ont fait connaître ces violences, qui visaient à punir le corps et à effacer les <strong>droits acquis</strong> sous la République.",
      "Las mujeres cercanas a los vencidos no solo fueron encarceladas o fusiladas. Muchas fueron <strong>rapadas</strong>, purgadas con aceite de ricino y exhibidas por las calles, apartadas del trabajo o separadas de sus hijos. La vergüenza impuso durante mucho tiempo el silencio, incluso en las familias. Las historiadoras han dado a conocer estas violencias, que buscaban castigar el cuerpo y borrar los <strong>derechos conquistados</strong> con la República."]),
    (("Les « bébés volés » montrent les limites de la justice", "Los «bebés robados» muestran los límites de la justicia"),
     ["Des nouveau-nés ont été retirés à leurs mères, d'abord pour des motifs politiques sous le franquisme, puis dans des réseaux d'adoption illégale qui ont duré jusqu'aux années 1990, avec des complicités médicales et religieuses. Le premier procès, en <strong>2018</strong>, juge les faits établis mais <strong>prescrits</strong> : l'accusé n'est pas condamné. Des milliers de personnes cherchent encore leur origine, et le dossier résume la difficulté espagnole à réparer.",
      "Algunos recién nacidos fueron arrebatados a sus madres, primero por motivos políticos bajo el franquismo y después en redes de adopción ilegal que duraron hasta los años noventa, con complicidades médicas y religiosas. El primer juicio, en <strong>2018</strong>, da los hechos por probados pero <strong>prescritos</strong>: el acusado no es condenado. Miles de personas siguen buscando su origen, y el caso resume la dificultad española para reparar."]),
    (("Les descendants d'exilés peuvent devenir Espagnols", "Los descendientes de exiliados pueden ser españoles"),
     ["La mémoire traverse aussi l'Atlantique. La loi de <strong>2022</strong> a permis aux petits-enfants d'exilés, et à d'autres descendants, de demander la <strong>nationalité espagnole</strong> sans renoncer à la leur. L'engouement a été considérable en Argentine, au Mexique, à Cuba, et a saturé les consulats. Pour beaucoup, c'est une réparation symbolique autant qu'un passeport européen : la guerre de <strong>1936</strong> produit encore des effets dans les familles d'Amérique latine.",
      "La memoria cruza también el Atlántico. La ley de <strong>2022</strong> permitió a los nietos de exiliados, y a otros descendientes, pedir la <strong>nacionalidad española</strong> sin renunciar a la suya. El interés fue enorme en Argentina, México o Cuba, y desbordó los consulados. Para muchos es tanto una reparación simbólica como un pasaporte europeo: la guerra de <strong>1936</strong> sigue teniendo efectos en las familias de América Latina."]),
  ],
  side=[
    ('texte', ("Les dates de la reconnaissance", "Las fechas del reconocimiento"),
       [("<b>2002</b> : le Congrès condamne le coup d'État de 1936", "<b>2002</b>: el Congreso condena el golpe de 1936"), ("<b>2007</b> : loi de mémoire historique", "<b>2007</b>: Ley de Memoria Histórica"), ("<b>2019</b> : exhumation de Franco", "<b>2019</b>: exhumación de Franco"), ("<b>2022</b> : loi de mémoire démocratique", "<b>2022</b>: Ley de Memoria Democrática")],
       ("Principales étapes", "Principales hitos")),
    ('texte', ("Le vocabulaire des archives", "El vocabulario de los archivos"),
       [("<b>Depurado</b> : fonctionnaire écarté après la guerre", "<b>Depurado</b>: funcionario apartado tras la guerra"), ("<b>Paseo</b> : emmener quelqu'un pour le fusiller", "<b>Paseo</b>: llevarse a alguien para fusilarlo"), ("<b>Cuneta</b> : le fossé de la route, où l'on jetait les corps", "<b>Cuneta</b>: la zanja de la carretera donde se arrojaban los cuerpos"), ("<b>Topo</b> : républicain caché des années chez lui", "<b>Topo</b>: republicano escondido años en su casa")],
       ("Mots de la répression", "Palabras de la represión")),
  ],
  ret=("La mémoire s'élargit peu à peu aux femmes, aux enfants volés et aux descendants d'exilés.",
       "La memoria se amplía poco a poco a las mujeres, a los niños robados y a los descendientes de exiliados."),
),
dict(
  t=("La contre-offensive", "La contraofensiva"),
  subs=[
    (("Des régions remplacent leurs lois de mémoire par la concorde", "Varias regiones sustituyen sus leyes de memoria por la concordia"),
     ["Après les élections régionales de <strong>2023</strong>, les accords entre le <strong>PP</strong> et <strong>Vox</strong> prévoient des « lois de concorde ». Elles remontent parfois à 1931, incluent les victimes du terrorisme et suppriment des organismes chargés des fosses. L'Aragon et la Communauté valencienne en adoptent, d'autres projets s'enlisent. Le gouvernement central saisit le <strong>Tribunal constitutionnel</strong>, qui suspend plusieurs dispositions : la mémoire devient un conflit entre <strong>institutions</strong>.",
      "Tras las autonómicas de <strong>2023</strong>, los acuerdos entre el <strong>PP</strong> y <strong>Vox</strong> prevén «leyes de concordia». Algunas se remontan a 1931, incluyen a las víctimas del terrorismo y suprimen organismos encargados de las fosas. Aragón y la Comunidad Valenciana las aprueban y otros proyectos se estancan. El gobierno central recurre al <strong>Tribunal Constitucional</strong>, que suspende varios artículos: la memoria se convierte en conflicto entre <strong>instituciones</strong>."]),
    (("Les deux camps ne parlent pas de la même mémoire", "Los dos bandos no hablan de la misma memoria"),
     ["Pour les partisans de la concorde, une mémoire d'État serait un <strong>récit partisan</strong> qui rouvre les blessures ; il faut honorer toutes les victimes sans désigner de coupable. Pour leurs adversaires, reconnaître des victimes n'est pas prendre parti, et mettre sur le même plan la dictature et la démocratie revient à nier ce qui les sépare. Le désaccord porte moins sur les morts que sur le <strong>sens</strong> à leur donner.",
      "Para los partidarios de la concordia, una memoria de Estado sería un <strong>relato partidista</strong> que reabre heridas: hay que honrar a todas las víctimas sin señalar culpables. Para sus adversarios, reconocer a las víctimas no es tomar partido, y poner en el mismo plano dictadura y democracia equivale a negar lo que las separa. El desacuerdo se refiere menos a los muertos que al <strong>sentido</strong> que darles."]),
    (("En 2026, la droite majoritaire veut abroger la loi", "En 2026, la derecha mayoritaria quiere derogar la ley"),
     ["Après leur victoire aux législatives de novembre <strong>2026</strong>, le PP et Vox annoncent vouloir <strong>abroger</strong> la loi de mémoire démocratique et lui substituer une loi de concorde. Selon la presse, les exhumations et leur financement seraient maintenus, mais sans réparation spécifique pour les victimes du franquisme. Rien n'est encore voté : l'accord de gouvernement, attendu avant Noël, a été <strong>repoussé à janvier</strong>.",
      "Tras ganar las generales de noviembre de <strong>2026</strong>, PP y Vox anuncian que quieren <strong>derogar</strong> la Ley de Memoria Democrática y sustituirla por una ley de concordia. Según la prensa, se mantendrían las exhumaciones y su financiación, pero sin reparación específica para las víctimas del franquismo. Nada se ha votado todavía: el acuerdo de gobierno, esperado antes de Navidad, se ha <strong>aplazado a enero</strong>."]),
  ],
  side=[
    ('texte', ("Mémoire démocratique ou concorde", "Memoria democrática o concordia"),
       [("<b>Qui ?</b> La loi de 2022 (PSOE) ; la concorde (PP et Vox)", "<b>¿Quién?</b> La ley de 2022 (PSOE); la concordia (PP y Vox)"), ("<b>Période</b> : 1936-1978 ; ou depuis 1931", "<b>Periodo</b>: 1936-1978; o desde 1931"), ("<b>Victimes</b> : guerre et dictature ; ou toutes, terrorisme compris", "<b>Víctimas</b>: guerra y dictadura; o todas, incluido el terrorismo"), ("<b>Idée-clé</b> : vérité et réparation ; ou réconciliation sans récit officiel", "<b>Idea clave</b>: verdad y reparación; o reconciliación sin relato oficial")],
       ("Comparaison des deux approches", "Comparación de los dos enfoques")),
    ('lignes', ("La nouvelle majorité au Congrès", "La nueva mayoría en el Congreso"),
       [(("PP et Vox (avec UPN-PP)", "PP y Vox (con UPN-PP)"), ("186 sièges", "186 escaños"), 100, '#14213d'), (("Majorité absolue", "Mayoría absoluta"), ("176", "176"), 95, '#b3282d'), (("PSOE", "PSOE"), ("116 sièges", "116 escaños"), 62, '#14213d')],
       ("Résultats du 29 novembre 2026, sur 350 sièges", "Resultados del 29 de noviembre de 2026, sobre 350 escaños")),
  ],
  ret=("La nouvelle majorité veut une loi de concorde, mais rien n'est voté à la fin de 2026.",
       "La nueva mayoría quiere una ley de concordia, pero a finales de 2026 no se ha votado nada."),
),
dict(
  t=("Une mémoire qui dépasse la loi", "Una memoria que va más allá de la ley"),
  subs=[
    (("La littérature et le cinéma ont préparé les lois", "La literatura y el cine prepararon las leyes"),
     ["La mémoire s'est d'abord construite hors de l'État. Le roman <strong>Les Soldats de Salamine</strong> de Javier Cercas (2001), les livres d'Almudena Grandes, des films comme <i>Le Labyrinthe de Pan</i> ou le documentaire <i>Le Silence des autres</i> (2018) font entrer les vaincus dans la culture commune. Associations locales et historiens recueillent les témoignages. C'est ce travail qui a rendu les lois possibles, et il continue quand les <strong>majorités</strong> changent.",
      "La memoria se construyó primero fuera del Estado. La novela <strong>Soldados de Salamina</strong>, de Javier Cercas (2001), los libros de Almudena Grandes, películas como <i>El laberinto del fauno</i> o el documental <i>El silencio de otros</i> (2018) llevan a los vencidos a la cultura común. Asociaciones locales e historiadores recogen testimonios. Ese trabajo hizo posibles las leyes y continúa cuando cambian las <strong>mayorías</strong>."]),
    (("L'Espagne n'est pas seule à affronter son passé", "España no es la única que afronta su pasado"),
     ["En <strong>Argentine</strong>, au Chili ou au Guatemala, des commissions, des procès et des fouilles ont aussi cherché les disparus, et l'anthropologie médico-légale latino-américaine a formé des équipes espagnoles. La différence est judiciaire : l'Argentine a jugé des militaires, l'Espagne s'est appuyée sur l'amnistie. La comparaison montre qu'il existe plusieurs voies entre <strong>oublier</strong> et <strong>punir</strong>, et que chaque société choisit la sienne, parfois tardivement.",
      "En <strong>Argentina</strong>, Chile o Guatemala, comisiones, juicios y excavaciones han buscado también a los desaparecidos, y la antropología forense latinoamericana formó a equipos españoles. La gran diferencia es judicial: Argentina ha juzgado a militares, mientras España se apoyó en la amnistía. La comparación muestra que hay varios caminos entre <strong>olvidar</strong> y <strong>castigar</strong>, y que cada sociedad elige el suyo, a veces tarde."]),
    (("La mémoire est un enjeu de démocratie", "La memoria es una cuestión de democracia"),
     ["Se souvenir ne veut pas dire rejuger sans fin, mais reconnaître que des citoyens ont été persécutés et que leurs familles ont droit à la vérité. La question devient actuelle quand une partie des jeunes ne connaît la dictature que par les réseaux sociaux. Entre <strong>devoir de mémoire</strong> et risque d'instrumentalisation, l'Espagne cherche un équilibre que la dictature, la Transition et la démocratie n'ont pas encore <strong>trouvé</strong>.",
      "Recordar no significa juzgar sin fin, sino reconocer que hubo ciudadanos perseguidos y que sus familias tienen derecho a la verdad. La cuestión se vuelve actual cuando parte de los jóvenes solo conoce la dictadura por las redes sociales. Entre el <strong>deber de memoria</strong> y el riesgo de instrumentalización, España busca un equilibrio que ni la dictadura, ni la Transición ni la democracia han <strong>encontrado</strong> aún."]),
  ],
  side=[
    ('texte', ("Des œuvres pour ta copie", "Obras para tu redacción"),
       [("<b>Javier Cercas</b>, <i>Les Soldats de Salamine</i> (2001)", "<b>Javier Cercas</b>, <i>Soldados de Salamina</i> (2001)"), ("<b>Guillermo del Toro</b>, <i>Le Labyrinthe de Pan</i> (2006)", "<b>Guillermo del Toro</b>, <i>El laberinto del fauno</i> (2006)"), ("<b>Dulce Chacón</b>, <i>Voix endormies</i> (2002)", "<b>Dulce Chacón</b>, <i>La voz dormida</i> (2002)"), ("<b>Almudena Carracedo et Robert Bahar</b>, <i>Le Silence des autres</i> (2018)", "<b>Almudena Carracedo y Robert Bahar</b>, <i>El silencio de otros</i> (2018)")],
       ("Roman, cinéma, documentaire", "Novela, cine, documental")),
    ('fig', IM + 'memoire-mingorrubio.webp', ("Petit bâtiment funéraire surmonté d'un clocher dans un cimetière", "Pequeño edificio funerario con espadaña en un cementerio"),
       ("Le caveau familial de Mingorrubio, où Franco repose depuis 2019 : un lieu privé au lieu d'un monument d'État.", "La cripta familiar de Mingorrubio, donde Franco reposa desde 2019: un lugar privado, no un monumento del Estado.")),
  ],
  ret=("La mémoire ne se réduit pas à la loi : elle vit dans la culture, les familles et le débat public.",
       "La memoria no se reduce a la ley: vive en la cultura, las familias y el debate público."),
),
]

MOTS = [('la memoria democrática', 'la mémoire démocratique'), ('la fosa común', 'la fosse commune'),
        ('los desaparecidos', 'les disparus'), ('la exhumación', "l'exhumation"),
        ('la impunidad', "l'impunité"), ('la reparación', 'la réparation'),
        ('derogar una ley', 'abroger une loi'), ('la concordia', 'la concorde'),
        ('las víctimas', 'les victimes'), ('el deber de memoria', 'le devoir de mémoire')]

ARTICLE = dict(href='../../../../actualites/es/articles/espagne-elections-legislatives-29n-droite-majorite-2026.html', img=A + 'espagne-elections-legislatives-29n-droite-majorite-2026.webp',
  alt=("La soirée des élections législatives du 29 novembre 2026", "La noche electoral de las generales del 29 de noviembre de 2026"),
  meta=("Espagne · novembre 2026", "España · noviembre de 2026"),
  titre=("Espagne : le PP de Feijóo remporte les législatives du 29-N et dépasse avec Vox la majorité absolue", "España: el PP de Feijóo gana las generales del 29-N y supera con Vox la mayoría absoluta"),
  resume=("Le <strong>29 novembre 2026</strong>, le PP arrive en tête et dépasse avec <strong>Vox</strong> la majorité absolue : de quoi gouverner et revenir sur des lois.",
          "El <strong>29 de noviembre de 2026</strong>, el PP gana y, con <strong>Vox</strong>, supera la mayoría absoluta: suficiente para gobernar y cambiar leyes."))

SOURCES = [
  (("15 décembre 2026", "15 diciembre 2026"), 'El Independiente', '#efe6f6', '#6a3490',
   ("PP et Vox veulent remplacer la loi de mémoire démocratique par une « <strong>loi de concorde</strong> » ; les associations craignent pour les exhumations.",
    "PP y Vox quieren sustituir la Ley de Memoria Democrática por una «<strong>ley de concordia</strong>»; las asociaciones temen por las exhumaciones."),
   'https://www.elindependiente.com/sociedad/2026/12/15/ley-memoria-democratica-pp-vox-prometen-derogares/', ("El Independiente : La ley que PP y Vox prometen derogar", "El Independiente: La ley que PP y Vox prometen derogar")),
  (("11 décembre 2026", "11 diciembre 2026"), 'Qué!', '#fbe9ea', '#a3232a',
   ("Selon la presse, la future loi garderait l'ouverture des <strong>fosses</strong>, mais traiterait à égalité toutes les victimes.",
    "Según la prensa, la futura ley mantendría la apertura de <strong>fosas</strong>, pero equipararía a todas las víctimas."),
   'https://www.que.es/2026/12/11/ley-concordia-pp-vox-fosas/', ("Qué! : La Ley de Concordia mantiene las fosas", "Qué!: La Ley de Concordia mantiene las fosas")),
  (("5 août 2026", "5 agosto 2026"), 'Infobae · EFE', '#dff1ee', '#0b6158',
   ("À <strong>Cuelgamuros</strong>, 602 corps ont été retrouvés et 25 identifiés.",
    "En <strong>Cuelgamuros</strong> se han hallado 602 cuerpos y 25 han sido identificados."),
   'https://www.infobae.com/espana/agencias/2026/08/05/balance-de-las-exhumaciones-en-cuelgamuros-602-cuerpos-hallados-y-25-ya-identificados/', ("Infobae : Balance de las exhumaciones en Cuelgamuros", "Infobae: Balance de las exhumaciones en Cuelgamuros")),
]
