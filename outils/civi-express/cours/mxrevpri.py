"""Cours complet « La révolution mexicaine et le PRI » (fiche 01 du Mexique) : réunion de mxrevolution et mxpri.

Construit par `python3 outils/civi-express/cours/bati.py mxrevpri`.
"""
import mxrevolution as R
import mxpri as P
from fusion import chap, sub, side, mots, plus

META = dict(R.META, fichier='la-revolution-mexicaine-et-le-pri', fil=('Mexique', 'Révolution et PRI'),
  titre=("La révolution mexicaine et le PRI · Civilisation hispanophone", "La revolución mexicana y el PRI · Civilización hispánica"),
  og="La révolution mexicaine et le PRI",
  desc=("Cours complet sur la révolution mexicaine et le PRI : Díaz, Zapata et Villa, la Constitution de 1917, Cárdenas, "
        "le parti-État, Tlatelolco et l'alternance de 2000, avec 10 mots pour ta copie."))

HERO = dict(R.HERO, h1size=54,
  kick=('Civilisation hispanophone · Mexique · Fiche 01', 'Civilización hispánica · México · Ficha 01'),
  h1=("La révolution<br>mexicaine<br>et le PRI", "La revolución<br>mexicana<br>y el PRI"),
  chapo=("En 1910, des Mexicains se soulèvent contre le long pouvoir de <strong>Porfirio Díaz</strong>. La guerre qui suit donne en 1917 une <strong>Constitution</strong> sociale, puis un parti des vainqueurs : le <strong>PRI</strong> gouverne sans interruption jusqu'en <strong>2000</strong>, entre réformes, croissance, répression et fraude.",
         "En 1910, los mexicanos se levantan contra el largo poder de <strong>Porfirio Díaz</strong>. La guerra que sigue da en 1917 una <strong>Constitución</strong> social y después un partido de los vencedores: el <strong>PRI</strong> gobierna sin interrupción hasta <strong>2000</strong>, entre reformas, crecimiento, represión y fraude."),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [
    (("Une révolution sociale", "Una revolución social"), ("La terre et les droits sont au cœur du soulèvement de 1910.", "La tierra y los derechos están en el centro del levantamiento de 1910.")),
    (("Un parti-État", "Un partido de Estado"), ("Le parti des vainqueurs encadre la société et gagne les élections.", "El partido de los vencedores encuadra a la sociedad y gana las elecciones.")),
    (("Une lente ouverture", "Una apertura lenta"), ("Les crises l'usent jusqu'à l'alternance de 2000.", "Las crisis lo desgastan hasta la alternancia de 2000.")),
  ]),
)

CHAPS = [
  R.CHAPS[0],
  chap(("La guerre des révolutionnaires", "La guerra de los revolucionarios"),
    [sub(R, 1, 0), sub(R, 1, 1), plus(sub(R, 2, 0), "Le pays se retrouve alors coupé entre des armées rivales.", "El país queda entonces dividido entre ejércitos rivales.")],
    [side(R, 1, 0), side(R, 2, 2), side(R, 2, 0)],
    ("La Révolution commence pour la démocratie et devient une guerre entre factions pour la terre.",
     "La Revolución empieza por la democracia y se convierte en una guerra entre facciones por la tierra.")),
  chap(("La Constitution et Cárdenas", "La Constitución y Cárdenas"),
    [sub(R, 3, 0), sub(R, 3, 1), sub(R, 4, 2)],
    [side(R, 3, 0), side(R, 4, 0), side(R, 4, 2)],
    ("La Constitution de 1917 pose des droits sociaux et Cárdenas les applique vraiment.",
     "La Constitución de 1917 proclama derechos sociales y Cárdenas los aplica de verdad.")),
  chap(("Le parti des vainqueurs", "El partido de los vencedores"),
    [sub(R, 4, 1), sub(P, 0, 0), sub(P, 0, 1)],
    [side(P, 0, 0), side(P, 0, 2), side(R, 4, 1)],
    ("Né pour régler les successions sans armes, le parti encadre la société et désigne ses présidents.",
     "Nacido para resolver las sucesiones sin armas, el partido encuadra a la sociedad y designa a sus presidentes.")),
  chap(("Croissance et répression", "Crecimiento y represión"),
    [sub(P, 1, 0), sub(P, 1, 1), sub(P, 2, 0)],
    [side(P, 1, 0), side(P, 1, 1), ('texte', ("Mexico 1968", "México 1968"),
       [("Premiers Jeux olympiques organisés en Amérique latine, du 12 au 27 octobre 1968", "Primeros Juegos Olímpicos celebrados en América Latina, del 12 al 27 de octubre de 1968")],
       ("Jeux olympiques", "Juegos Olímpicos"))],
    ("Le « miracle » économique stabilise le régime, mais Tlatelolco en révèle la violence.",
     "El «milagro» económico estabiliza el régimen, pero Tlatelolco revela su violencia.")),
  chap(("Des crises à l'alternance", "De las crisis a la alternancia"),
    [sub(P, 3, 0), sub(P, 3, 2), sub(P, 4, 2)],
    [side(P, 3, 2), side(P, 3, 0), side(P, 4, 0)],
    ("La dette, la fraude de 1988 et la perte de confiance mènent à l'alternance de 2000.",
     "La deuda, el fraude de 1988 y la pérdida de confianza llevan a la alternancia de 2000.")),
]

MOTS = mots((R, [0, 1, 3, 4, 7]), (P, [1, 2, 3, 7, 8]))
ARTICLE = P.ARTICLE
SOURCES = [R.SOURCES[1], P.SOURCES[0], P.SOURCES[1]]
