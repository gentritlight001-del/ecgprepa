"""Cours complet « Le Venezuela après Maduro » (fiche 06 du Venezuela), contenu bilingue (fr, es).

Construit par `python3 outils/civi-express/cours/bati.py veapres`. Recherches de décembre 2026 (rapport CRS du
30 novembre 2026, Foro Penal, articles du site). Vu sous l'angle des institutions ; le grand sujet « Le Venezuela
après Maduro » raconte l'actualité, la fiche 09 les sanctions.
"""
IM = 'images/'

META = dict(fichier='le-venezuela-apres-maduro', langue='espagnol', dossier='Venezuela', fil=('Venezuela', 'Après Maduro'),
  titre=("Le Venezuela après Maduro · Civilisation hispanophone", "Venezuela después de Maduro · Civilización hispánica"),
  og="Le Venezuela après Maduro", photo=IM + 'apres-heros.webp', pays='Venezuela', accent='#0f6e6e', gauche=3,
  desc=("Cours complet sur la transition vénézuélienne : l'intérim de Delcy Rodríguez, la Constitution, le dialogue, "
        "la tutelle américaine, les conditions d'élections libres et les scénarios."))

HERO = dict(h1size=46,
  kick=('Civilisation hispanophone · Venezuela · Fiche 06', 'Civilización hispánica · Venezuela · Ficha 06'),
  h1=('Le Venezuela<br>après Maduro', 'Venezuela<br>después de Maduro'),
  chapo=("Maduro est parti, mais son camp gouverne toujours : <strong>Delcy Rodríguez</strong>, sa vice-présidente, dirige le pays avec l'appui de Washington. Le Venezuela vit une <strong>transition</strong> au calendrier inconnu, où se mêlent réformes, libérations, intérêts américains et attente d'une élection libre.",
         "Maduro se ha ido, pero su bando sigue gobernando: <strong>Delcy Rodríguez</strong>, su vicepresidenta, dirige el país con el apoyo de Washington. Venezuela vive una <strong>transición</strong> sin calendario conocido, donde se mezclan reformas, excarcelaciones, intereses estadounidenses y la espera de unas elecciones libres."),
  quote=('« Je ne fixe <span style="white-space: nowrap">pas de dates. »</span>', '«Yo no fijo <span style="white-space: nowrap">fechas».</span>'),
  qsrc=("Delcy Rodríguez, à propos de l'élection présidentielle, début septembre 2026 (traduit)", 'Delcy Rodríguez, sobre las elecciones presidenciales, principios de septiembre de 2026'),
  img=IM + 'apres-heros.webp', pos='50% 40%',
  alt=("Delcy Rodríguez serrant la main de Pete Hegseth à Miraflores", "Delcy Rodríguez estrecha la mano de Pete Hegseth en Miraflores"),
  cap=("Delcy Rodríguez et le secrétaire américain à la Défense, Caracas, 18 novembre 2026.", "Delcy Rodríguez y el secretario de Defensa estadounidense, Caracas, 18 de noviembre de 2026."),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [
    (("Le chavisme reste", "El chavismo se queda"), ("Delcy Rodríguez gouverne.", "Delcy Rodríguez gobierna.")),
    (("Washington pilote", "Washington dirige"), ("Stabilité d'abord, élections ensuite.", "Primero estabilidad, luego elecciones.")),
    (("Des verrous à lever", "Candados por abrir"), ("Justice, arbitre électoral, exilés.", "Justicia, árbitro electoral, exiliados.")),
  ]),
)

CHAPS = [
dict(
  t=("Un choix de stabilité", "Una apuesta por la estabilidad"),
  subs=[
    (("Le plan en trois temps", "El plan en tres fases"),
     ["En janvier 2026, le secrétaire d'État Marco Rubio annonce un plan en trois phases : <strong>stabiliser</strong> le pays, relancer l'économie et réconcilier, puis organiser une transition démocratique. L'ordre compte. Washington veut d'abord éviter le chaos, sécuriser le pétrole et les migrations de retour, avant de penser aux élections. Beaucoup craignaient des violences après la chute de Maduro ; elles ne se sont pas produites à grande échelle. Ce calendrier laisse au pouvoir intérimaire un temps très précieux pour s'organiser.",
      "En enero de 2026 el secretario de Estado Marco Rubio anuncia un plan en tres fases: <strong>estabilizar</strong> el país, reactivar la economía y reconciliar, y después organizar una transición democrática. El orden importa. Washington quiere evitar primero el caos, asegurar el petróleo y los retornos de migrantes, antes de pensar en las elecciones. Muchos temían violencia tras la caída de Maduro; no se produjo a gran escala. Este calendario deja al poder interino un tiempo muy valioso para organizarse."]),
    (("Pourquoi pas l'opposition ?", "¿Por qué no la oposición?"),
     ["Les États-Unis avaient reconnu la victoire d'Edmundo González en 2024, mais ils choisissent de travailler avec <strong>Delcy Rodríguez</strong>. Elle connaît l'administration, le pétrole et les militaires, et peut appliquer vite les demandes américaines. Des analystes y voient une préférence pour la stabilité plutôt que pour une transition risquée. Donald Trump la menace au début, puis la félicite publiquement pour son travail. Ce choix pragmatique déçoit une partie de l'opposition et de la diaspora.",
      "Estados Unidos había reconocido la victoria de Edmundo González en 2024, pero decide trabajar con <strong>Delcy Rodríguez</strong>. Ella conoce la administración, el petróleo y a los militares, y puede aplicar pronto las exigencias estadounidenses. Algunos analistas ven una preferencia por la estabilidad frente a una transición arriesgada. Donald Trump primero la amenaza y luego la felicita en público. La apuesta genera críticas. Esta elección pragmática decepciona a parte de la oposición y de la diáspora."]),
    (("Un pays secoué", "Un país golpeado"),
     ["Le 24 juin 2026, deux <strong>séismes</strong> très puissants frappent le nord du pays, dont Caracas. Les autorités confirment plus de 6 500 morts en août, et les estimations américaines sont bien plus élevées. Les secours lents et le contrôle de certaines zones par le pouvoir provoquent la colère. La reconstruction, chiffrée à des dizaines de milliards de dollars, retarde les réformes et renforce la dépendance à l'aide extérieure.",
      "El 24 de junio de 2026 dos <strong>terremotos</strong> muy fuertes golpean el norte del país, incluida Caracas. En agosto las autoridades confirman más de 6 500 muertos y las estimaciones estadounidenses son mucho mayores. La lentitud de los rescates y el control de algunas zonas por el poder provocan enfado. La reconstrucción, de decenas de miles de millones de dólares, retrasa las reformas y aumenta la dependencia exterior."]),
  ],
  side=[
    ('lignes', ("Le plan américain", "El plan estadounidense"),
       [(("Stabiliser", "Estabilizar"), ("1", "1"), 33, '#0f6e6e'), (("Relancer et réconcilier", "Reactivar y reconciliar"), ("2", "2"), 66, '#8a6a1c'), (("Démocratiser", "Democratizar"), ("3", "3"), 100, '#1f4e96')],
       ("Marco Rubio, janvier 2026", "Marco Rubio, enero de 2026")),
    ('fig', IM + 'apres-onu.webp', ("Delcy Rodríguez aux côtés de Donald Trump", "Delcy Rodríguez junto a Donald Trump"),
       ("22 septembre 2026 : la rencontre avec Donald Trump à New York.", "22 de septiembre de 2026: el encuentro con Donald Trump en Nueva York.")),
    ('texte', ("Interinato", "Interinato"),
       [("Période pendant laquelle un pouvoir provisoire assure la continuité de l'État", "Periodo en el que un poder provisional asegura la continuidad del Estado")],
       ("Vocabulaire", "Vocabulario")),
  ],
  ret=("Washington préfère un chavisme coopératif à une transition incertaine.",
       "Washington prefiere un chavismo cooperador a una transición incierta."),
),
dict(
  t=("Le pouvoir Rodríguez", "El poder de los Rodríguez"),
  subs=[
    (("Deux têtes, une famille", "Dos cargos, una familia"),
     ["Delcy Rodríguez dirige l'exécutif et son frère <strong>Jorge Rodríguez</strong> préside l'Assemblée nationale. Cette concentration dans une même famille facilite les réformes rapides voulues par Washington. Elle inquiète aussi : personne ne la contrebalance vraiment, et leur popularité reste très inférieure à celle de Machado. Les États-Unis lèvent les sanctions contre Delcy Rodríguez en avril 2026, puis contre son frère en octobre.",
      "Delcy Rodríguez dirige el Ejecutivo y su hermano <strong>Jorge Rodríguez</strong> preside la Asamblea Nacional. Esta concentración en una misma familia facilita las reformas rápidas que quiere Washington. También preocupa: nadie la contrapesa de verdad y su popularidad queda muy por debajo de la de Machado. Estados Unidos levanta las sanciones contra Delcy Rodríguez en abril de 2026 y contra su hermano en octubre."]),
    (("Faire le ménage", "Hacer limpieza"),
     ["La présidente par intérim écarte des fidèles de Maduro, remplace le ministre de la Défense et livre aux États-Unis des proches de l'ancien pouvoir, dont l'homme d'affaires <strong>Alex Saab</strong>. Elle nomme un chef de la diplomatie venu de l'opposition. Mais Diosdado Cabello, ministre de l'Intérieur inculpé aux États-Unis, reste en place, et le nouveau ministre de la Défense est lui aussi sanctionné.",
      "La presidenta encargada aparta a fieles de Maduro, sustituye al ministro de Defensa y entrega a Estados Unidos a personas cercanas al antiguo poder, entre ellas el empresario <strong>Alex Saab</strong>. Nombra a un canciller procedente de la oposición. Pero Diosdado Cabello, ministro del Interior imputado en Estados Unidos, sigue en su cargo, y el nuevo ministro de Defensa también está sancionado."]),
    (("L'image du changement", "La imagen del cambio"),
     ["Rodríguez se présente en <strong>gestionnaire</strong> moderne : ouverture aux investisseurs, retour du Venezuela au Fonds monétaire international, discours à l'ONU et plan contre la faim présenté à Rome. Elle affirme que le pays « renaît » sous son autorité. L'opposition répond que le visage change, pas le système. Pour une copie, cette communication montre comment un régime peut se réformer pour durer plutôt que pour céder la place.",
      "Rodríguez se presenta como una <strong>gestora</strong> moderna: apertura a los inversores, regreso de Venezuela al Fondo Monetario Internacional, discurso en la ONU y un plan contra el hambre presentado en Roma. Afirma que el país «renace» bajo su autoridad. La oposición responde que cambia la cara, no el sistema. En una redacción, muestra cómo un régimen puede reformarse para durar más que para ceder el poder."]),
  ],
  side=[
    ('fig', IM + 'apres-fao.webp', ("Delcy Rodríguez à la tribune de la FAO", "Delcy Rodríguez en la tribuna de la FAO"),
       ("Rome, octobre 2026 : Delcy Rodríguez au siège de la FAO, l'agence de l'ONU pour l'alimentation.", "Roma, octubre de 2026: Delcy Rodríguez en la sede de la FAO.")),
    ('lignes', ("Qui est resté ?", "¿Quién se queda?"),
       [(("D. Cabello, Intérieur", "D. Cabello, Interior"), ("oui", "sí"), 90, '#b3282d'), (("V. Padrino, Défense", "V. Padrino, Defensa"), ("remplacé", "sustituido"), 25, '#8a6a1c'), (("A. Saab, proche", "A. Saab, allegado"), ("extradé", "extraditado"), 15, '#14213d'), (('J. Rodríguez, Assemblée', 'J. Rodríguez, Asamblea'), ('oui', 'sí'), 90, '#0f6e6e')],
       ("Rapport CRS, novembre 2026", "Informe del CRS, noviembre de 2026")),
  ],
  ret=("Le pouvoir se renouvelle sans rompre avec ses piliers.",
       "El poder se renueva sin romper con sus pilares."),
),
dict(
  t=("La Constitution en question", "La Constitución en cuestión"),
  subs=[
    (("Un intérim dépassé", "Un interinato vencido"),
     ["La Constitution de 1999 prévoit qu'en cas d'absence <strong>temporaire</strong> du président, le vice-président le remplace pendant 90 jours, prolongeables 90 jours par l'Assemblée. Ces 180 jours sont écoulés depuis juillet 2026, mais Delcy Rodríguez reste en poste. Le Tribunal suprême n'a pas déclaré l'absence définitive de Maduro, qui obligerait à organiser une élection dans les trente jours. La question reste ouverte.",
      "La Constitución de 1999 prevé que, en caso de ausencia <strong>temporal</strong> del presidente, el vicepresidente lo sustituye durante 90 días, prorrogables otros 90 por la Asamblea. Esos 180 días vencieron en julio de 2026, pero Delcy Rodríguez sigue en el cargo. El Tribunal Supremo no ha declarado la ausencia absoluta de Maduro, que obligaría a convocar elecciones en treinta días."]),
    (("La voie annoncée", "La vía anunciada"),
     ["Washington explique que, une fois un nouveau Tribunal suprême et un nouveau Conseil électoral installés, la <strong>vacance</strong> de la présidence serait déclarée, ouvrant un délai de six mois pour voter, à une date fixée par le Conseil. Ce montage est une lecture politique plus qu'une règle claire de la Constitution. Il fait dépendre la date du vote de réformes dont le rythme est maîtrisé par le pouvoir.",
      "Washington explica que, una vez instalados un nuevo Tribunal Supremo y un nuevo Consejo Electoral, se declararía la <strong>vacante</strong> presidencial, con un plazo de seis meses para votar, en la fecha que fije el Consejo. Este montaje es más una lectura política que una regla clara de la Constitución. Hace depender la fecha del voto de reformas cuyo ritmo controla el poder."]),
    (("Quand voter ?", "¿Cuándo votar?"),
     ["Machado réclame une présidentielle en <strong>2027</strong>, et un sénateur américain a proposé le 24 juillet 2027. Les responsables américains parlent plutôt de la fin 2027 ou du début 2028. Delcy Rodríguez refuse de fixer une date. L'incertitude n'est pas neutre : plus le temps passe, plus le gouvernement intérimaire consolide ses positions, tandis que la mobilisation de l'opposition peut s'essouffler.",
      "Machado pide unas presidenciales en <strong>2027</strong> y un senador estadounidense propuso el 24 de julio de 2027. Los responsables estadounidenses hablan más bien de finales de 2027 o principios de 2028. Delcy Rodríguez se niega a fijar fecha. La incertidumbre no es neutral: cuanto más pasa el tiempo, más consolida sus posiciones el Gobierno interino, mientras la movilización opositora puede agotarse."]),
  ],
  side=[
    ('lignes', ("Les délais de la Constitution", "Los plazos de la Constitución"),
       [(("Absence temporaire", "Ausencia temporal"), ("90 + 90 j", "90 + 90 d"), 50, '#0f6e6e'), (("Élection si absence définitive", "Elecciones si ausencia absoluta"), ("30 jours", "30 días"), 20, '#b3282d'), (("Scénario de Washington", "Escenario de Washington"), ("6 mois", "6 meses"), 90, '#8a6a1c'), (('Mandat en cours', 'Mandato en curso'), ('2025-2031', '2025-2031'), 90, '#5b6b8c')],
       ("Constitution de 1999 et déclarations de 2026", "Constitución de 1999 y declaraciones de 2026")),
    ('fig', IM + 'apres-assemblee.webp', ("Le palais législatif à Caracas", "El Palacio Legislativo de Caracas"),
       ("L'Assemblée nationale, présidée par Jorge Rodríguez, frère de la présidente par intérim.", "La Asamblea Nacional, presidida por Jorge Rodríguez.")),
  ],
  ret=("Le calendrier dépend de réformes que le pouvoir contrôle.",
       "El calendario depende de reformas que el poder controla."),
),
dict(
  t=("Le dialogue", "El diálogo"),
  subs=[
    (("Les deux délégations", "Las dos delegaciones"),
     ["Depuis août 2026, un <strong>dialogue</strong> soutenu par Washington réunit Jorge Rodríguez, pour le gouvernement, et Dinorah Figuera, présidente de l'Assemblée élue en 2015, pour une partie de l'opposition. Machado et González n'y participent pas, mais ont promis de ne pas le bloquer. L'absence de la principale force politique fragilise la légitimité des accords qui en sortiront. Le format reste contesté.",
      "Desde agosto de 2026 un <strong>diálogo</strong> apoyado por Washington reúne a Jorge Rodríguez, por el Gobierno, y a Dinorah Figuera, presidenta de la Asamblea elegida en 2015, por una parte de la oposición. Machado y González no participan, pero han prometido no bloquearlo. La ausencia de la principal fuerza política debilita la legitimidad de los acuerdos que salgan de él."]),
    (("Les acquis", "Lo logrado"),
     ["Selon Washington, les discussions ont permis des libérations, le déblocage de plus de 70 <strong>sites d'information</strong>, la promesse de réformer des lois répressives, et des procédures pour désigner de nouveaux juges et un Conseil électoral « technique ». Les critiques rappellent que la réforme de la loi contre la haine remplace la prison par des amendes, et qu'aucun nouveau juge n'était encore nommé à la fin novembre.",
      "Según Washington, las conversaciones han permitido excarcelaciones, el desbloqueo de más de 70 <strong>medios digitales</strong>, el compromiso de reformar leyes represivas y procedimientos para designar nuevos jueces y un Consejo Electoral «técnico». Los críticos recuerdan que la reforma de la ley contra el odio cambia la cárcel por multas y que aún no había nuevos jueces a finales de noviembre."]),
    (("Ce qui manque", "Lo que falta"),
     ["Les négociateurs n'ont pas encore abordé la <strong>justice transitionnelle</strong> ni la réforme des forces de sécurité, deux sujets décisifs. Les lois qui limitent la presse et les ONG restent en vigueur, les colectivos aussi. Sans garanties sur l'armée et la justice, un vote libre reste incertain : l'opposition pourrait gagner sans pouvoir gouverner, comme en 2015 ou 2024. La confiance se construit par des actes.",
      "Los negociadores aún no han tratado la <strong>justicia transicional</strong> ni la reforma de las fuerzas de seguridad, dos temas decisivos. Siguen vigentes las leyes que limitan la prensa y las ONG, y también los colectivos. Sin garantías sobre el ejército y la justicia, un voto libre sigue siendo incierto: la oposición podría ganar sin poder gobernar, como en 2015 o 2024. La confianza se construye con hechos."]),
  ],
  side=[
    ('fig', IM + 'apres-dialogue.webp', ("La signature d'un communiqué entre les deux délégations", "La firma de un comunicado entre las dos delegaciones"),
       ("Novembre 2026 : Dinorah Figuera et Jorge Rodríguez.", "Noviembre de 2026: Dinorah Figuera y Jorge Rodríguez.")),
    ('lignes', ("Ce qu'annonce Washington", "Lo que anuncia Washington"),
       [(("Libérations", "Excarcelaciones"), ("+ de 1 000", "+ de 1 000"), 90, '#0f6e6e'), (("Sites débloqués", "Webs desbloqueadas"), ("+ de 70", "+ de 70"), 45, '#8a6a1c'), (("Juges nommés", "Jueces nombrados"), ("0 fin nov.", "0 a fin nov."), 3, '#b3282d'), (('Sanctions', 'Sanciones'), ('en partie levées', 'levantadas en parte'), 60, '#5b6b8c')],
       ("Département d'État, novembre 2026", "Departamento de Estado, noviembre de 2026")),
  ],
  ret=("Des avancées réelles, mais sans la principale opposante ni l'armée dans le jeu.",
       "Avances reales, pero sin la principal opositora ni el ejército en el juego."),
),
dict(
  t=("La tutelle américaine", "La tutela estadounidense"),
  subs=[
    (("Le levier du pétrole", "La palanca del petróleo"),
     ["Les recettes pétrolières transitent par des comptes contrôlés à Washington, et les licences du Trésor peuvent être retirées à tout moment. Rubio le dit ouvertement : les <strong>sanctions</strong> restent un moyen de s'assurer que Caracas tient ses engagements. Ce levier peut pousser vers la démocratie, mais il sert aussi à obtenir des contrats. La souveraineté du Venezuela est donc largement conditionnée. La marge de manœuvre reste étroite.",
      "Los ingresos petroleros pasan por cuentas controladas en Washington y las licencias del Tesoro pueden retirarse en cualquier momento. Rubio lo dice abiertamente: las <strong>sanciones</strong> siguen siendo un medio para garantizar que Caracas cumpla. Esta palanca puede empujar hacia la democracia, pero también sirve para obtener contratos. La soberanía venezolana queda, por tanto, muy condicionada. Es un instrumento de control potente."]),
    (("Sécurité et militaires", "Seguridad y militares"),
     ["Washington coopère désormais avec l'armée vénézuélienne : un accord signé à Caracas en novembre prévoit formation et partage de renseignement, et une frappe américaine a visé la guérilla colombienne de l'<strong>ELN</strong> près de la frontière. Ces liens rompus depuis 2005 changent la géopolitique régionale. Ils risquent aussi de renforcer des officiers compromis, au moment où il faudrait réformer les forces de sécurité. Tout dépendra des garanties.",
      "Washington coopera ahora con el ejército venezolano: un acuerdo firmado en Caracas en noviembre prevé formación e intercambio de inteligencia, y un ataque estadounidense ha golpeado a la guerrilla colombiana del <strong>ELN</strong> cerca de la frontera. Estos lazos rotos desde 2005 cambian la geopolítica regional. También pueden reforzar a oficiales comprometidos justo cuando habría que reformar la seguridad. El equilibrio es muy delicado."]),
    (("Le débat aux États-Unis", "El debate en Estados Unidos"),
     ["Au Congrès américain, des élus saluent la chute de Maduro et le recul de la Russie et de la Chine, d'autres contestent la capture sans autorisation parlementaire et l'opacité des <strong>accords pétroliers</strong>. Une résolution bipartisane demande des élections libres. Ce débat montre que la politique américaine peut changer avec les majorités, ce qui ajoute une incertitude à la transition vénézuélienne. Rien n'est acquis de ce côté.",
      "En el Congreso estadounidense, algunos celebran la caída de Maduro y el retroceso de Rusia y China; otros cuestionan la captura sin autorización parlamentaria y la opacidad de los <strong>acuerdos petroleros</strong>. Una resolución bipartidista pide elecciones libres. El debate muestra que la política estadounidense puede cambiar con las mayorías, lo que añade incertidumbre a la transición venezolana. La opinión está dividida."]),
  ],
  side=[
    ('fig', IM + 'apres-hegseth.webp', ('Delcy Rodríguez préside une réunion sous les portraits de Bolívar, Maduro et Chávez', 'Delcy Rodríguez preside una reunión bajo los retratos de Bolívar, Maduro y Chávez'),
       ('Janvier 2026 : le Conseil des ministres sous les portraits de Bolívar, Maduro et Chávez.', 'Enero de 2026: el Consejo de Ministros bajo los retratos de Bolívar, Maduro y Chávez.')),
    ('texte', ("Protectorado", "Protectorado"),
       [("État officiellement indépendant mais largement dirigé par un autre : le mot circule pour 2026", "Estado oficialmente independiente pero dirigido en gran parte por otro: el término circula para 2026")],
       ("À discuter", "Para debatir")),
    ('lignes', ("Trois leviers", "Tres palancas"),
       [(("Argent du pétrole", "Dinero del petróleo"), ("comptes", "cuentas"), 90, '#0f6e6e'), (("Licences", "Licencias"), ("révocables", "revocables"), 70, '#8a6a1c'), (("Armée", "Ejército"), ("accord", "acuerdo"), 50, '#b3282d')],
       ("Instruments de Washington", "Instrumentos de Washington")),
  ],
  ret=("Le Venezuela se redresse sous contrôle : la souveraineté est la grande question.",
       "Venezuela se recupera bajo control: la soberanía es la gran cuestión."),
),
dict(
  t=("Les scénarios", "Los escenarios"),
  subs=[
    (("Une transition négociée", "Una transición negociada"),
     ["Premier scénario : un accord sur les juges, l'arbitre électoral et le vote des exilés mène à une élection en 2027 ou 2028, acceptée par tous. C'est le modèle des transitions <strong>négociées</strong>, comme au Chili après 1988, où le vaincu a gardé des garanties. Il suppose que le chavisme trouve un intérêt à perdre : amnisties, sièges, protection des militaires, poids dans l'économie. Ce compromis demande du temps.",
      "Primer escenario: un acuerdo sobre los jueces, el árbitro electoral y el voto exterior lleva a unas elecciones en 2027 o 2028, aceptadas por todos. Es el modelo de las transiciones <strong>negociadas</strong>, como en Chile después de 1988, donde el derrotado conservó garantías. Supone que el chavismo encuentre un interés en perder: amnistías, escaños, protección militar, peso económico. Es el escenario más deseable."]),
    (("La consolidation", "La consolidación"),
     ["Deuxième scénario : le pouvoir intérimaire <strong>s'installe</strong>, multiplie les réformes économiques et retarde le vote. L'argent du pétrole revient, une partie de la population accepte le statu quo, et Washington se satisfait d'un partenaire docile. L'ancien parti dominant reste maître des institutions. C'est le scénario que redoutent l'opposition et de nombreux analystes, car il prolonge le chavisme sous une autre forme. Le temps joue alors pour le pouvoir.",
      "Segundo escenario: el poder interino <strong>se instala</strong>, multiplica las reformas económicas y retrasa el voto. Vuelve el dinero del petróleo, parte de la población acepta el statu quo y Washington se contenta con un socio dócil. El antiguo partido dominante sigue controlando las instituciones. Es el escenario que temen la oposición y muchos analistas, porque prolonga el chavismo bajo otra forma."]),
    (("La crise", "La crisis"),
     ["Troisième scénario : la colère sociale, les coupures d'électricité, une scission dans l'armée ou le blocage de la candidature de Machado provoquent une <strong>nouvelle crise</strong>. Des manifestations ont déjà éclaté à cause des pannes de courant à l'automne 2026. Une copie forte présente ces trois voies, puis choisit en justifiant : qui a intérêt à quoi, et quel rapport de force peut faire basculer la situation ? Rien n'est encore joué.",
      "Tercer escenario: el malestar social, los apagones, una división en el ejército o el veto a la candidatura de Machado provocan una <strong>nueva crisis</strong>. En otoño de 2026 ya hubo protestas por los cortes de luz. Una buena redacción presenta las tres vías y luego elige justificando: ¿quién tiene interés en qué y qué correlación de fuerzas puede inclinar la situación?"]),
  ],
  side=[
    ('lignes', ("Trois scénarios", "Tres escenarios"),
       [(("Transition négociée", "Transición negociada"), ("élection", "elección"), 70, '#1f4e96'), (("Consolidation", "Consolidación"), ("statu quo", "statu quo"), 85, '#8a6a1c'), (("Crise", "Crisis"), ("rupture", "ruptura"), 40, '#b3282d')],
       ("Hypothèses de lecture", "Hipótesis de lectura")),
    ('fig', IM + 'apres-machado.webp', ("María Corina Machado saluant la foule", "María Corina Machado saluda a la multitud"),
       ("Le retour de Machado pèse sur le calendrier.", "El regreso de Machado pesa sobre el calendario.")),
    ('texte', ("En copie", "En una redacción"),
       [("Compare sans confondre les transitions", "Compara sin confundir las transiciones")],
       ("Méthode", "Método")),
  ],
  ret=("La transition n'est pas écrite : tout dépend du rapport de force entre Washington, le chavisme et l'opposition.",
       "La transición no está escrita: depende del pulso entre Washington, el chavismo y la oposición."),
),
]

MOTS = [('la transición', 'la transition'), ('el interinato', "l'intérim"), ('la vacante', 'la vacance du pouvoir'),
        ('las elecciones libres', 'les élections libres'), ('el diálogo', 'le dialogue'), ('el acuerdo', "l'accord"),
        ('la tutela', 'la tutelle'), ('la gobernabilidad', 'la gouvernabilité'), ('el árbitro electoral', "l'autorité électorale"), ('el consenso', 'le consensus')]

ARTICLE = dict(href='../../../../actualites/es/articles/ve-negociaciones-chavismo-oposicion-cuarta-fase-2026.html',
  img='../../../../actualites/es/images/ve-negociaciones-chavismo-oposicion-cuarta-fase-2026.webp',
  alt=("Les délégations du dialogue à Caracas", "Las delegaciones del diálogo en Caracas"),
  meta=("Venezuela · Novembre 2026", "Venezuela · Noviembre de 2026"),
  titre=("La quatrième ronde de dialogue s'achève sur huit accords, sans date d'élection", "La cuarta ronda de diálogo termina con ocho acuerdos, sin fecha de elecciones"),
  resume=("Des engagements sur la <strong>justice</strong> et la presse, mais rien sur le calendrier du vote.",
          "Compromisos sobre <strong>justicia</strong> y prensa, pero nada sobre el calendario electoral."))

SOURCES = [
  (("Novembre 2026", "Noviembre de 2026"), 'CRS', '#e3eefb', '#1d4fa0',
   ("La transition, le dialogue et la politique américaine (en anglais).", "La transición, el diálogo y la política estadounidense (en inglés)."),
   'https://www.everycrsreport.com/files/2026-11-30_R49186_70eef5e4827f40ce0edc8b54a89549cdd81bc521.pdf', ("CRS : ouvrir la source", "CRS: abrir la fuente")),
  (("Décembre 2026", "Diciembre de 2026"), 'Foro Penal', '#dff1ee', '#0b6158',
   ("Les libérations après la grâce du 14 décembre (en espagnol).", "Las excarcelaciones tras el indulto del 14 de diciembre."),
   'https://foropenal.com/articulo/foro-penal-contabiliza-249-excarcelaciones-de-presos-politicos-tras-indultos', ("Foro Penal : ouvrir la source", "Foro Penal: abrir la fuente")),
  (("Analyse", "Análisis"), 'Americas Quarterly', '#fbe9ea', '#a3232a',
   ("La revue consacrée à l'Amérique latine, ses articles sur le Venezuela (en anglais).", "La revista dedicada a América Latina, sus artículos sobre Venezuela (en inglés)."),
   'https://americasquarterly.org/tag/venezuela/', ("Americas Quarterly : ouvrir la source", "Americas Quarterly: abrir la fuente")),

]
