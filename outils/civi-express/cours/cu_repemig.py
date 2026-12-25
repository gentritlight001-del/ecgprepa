"""Cours complet « La répression et l'émigration » (fiche 02 de Cuba) : réunion de cudissidence et cuemigration.

Construit par `python3 outils/civi-express/cours/bati.py cu_repemig`.
"""
import cudissidence as D
import cuemigration as E
from fusion import chap, sub, side, mots, plus, change

META = dict(D.META, fichier='la-repression-et-l-emigration', fil=('Cuba', 'Répression'),
  titre=("La répression et l'émigration · Civilisation hispanophone", 'La represión y la emigración · Civilización hispánica'),
  og="La répression et l'émigration",
  desc="Cours complet sur la répression et l'émigration à Cuba : l'appareil répressif, l'opposition, le 11 juillet 2021, les vagues de départs, la diaspora et l'exode des années 2020, avec 10 mots pour ta copie.")

HERO = dict(D.HERO, h1size=54,
  kick=('Civilisation hispanophone · Cuba · Fiche 02', 'Civilización hispánica · Cuba · Ficha 02'),
  h1=("La répression<br>et l'émigration", 'La represión<br>y la emigración'),
  chapo=("À Cuba, le parti unique surveille et punit ses opposants. Beaucoup de Cubains répondent par le départ : depuis <strong>1959</strong>, les vagues d'exil ont créé à <strong>Miami</strong> une diaspora puissante, et l'exode des années 2020 bat des records. Le <strong>11 juillet 2021</strong>, la rue a pourtant osé.", 'En Cuba, el partido único vigila y castiga a sus opositores. Muchos cubanos responden marchándose: desde <strong>1959</strong>, las olas de exilio han creado en <strong>Miami</strong> una poderosa diáspora, y el éxodo de los años 2020 bate récords. El <strong>11 de julio de 2021</strong>, sin embargo, la calle se atrevió.'),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [(('La répression', 'La represión'), ('Surveillance et prison répondent à chaque contestation.', 'La vigilancia y la cárcel responden a cada protesta.')), (('Le départ', 'La partida'), ("L'exil sert aussi de soupape au régime.", 'El exilio sirve también de válvula al régimen.')), (('Une diaspora', 'Una diáspora'), ("Elle pèse à Miami et envoie de l'argent.", 'Pesa en Miami y envía dinero.'))]),
)

CHAPS = [
  D.CHAPS[0],
  chap(("Une opposition obstinée", "Una oposición obstinada"),
    [sub(D, 1, 2), sub(D, 2, 1), sub(D, 2, 2)],
    [side(D, 1, 0), side(D, 1, 1), side(D, 2, 1)],
    ("Des Dames en blanc aux artistes, l'opposition pacifique résiste malgré la prison.",
     "De las Damas de Blanco a los artistas, la oposición pacífica resiste pese a la cárcel.")),
  D.CHAPS[3],
  chap(("Les grandes vagues de départs", "Las grandes olas de salidas"),
    [sub(E, 0, 0), sub(E, 1, 0), sub(E, 2, 0)],
    [side(E, 0, 0), side(E, 1, 0), side(E, 2, 0)],
    ("En 1959, en 1980 et en 1994, les crises de l'île se traduisent par des départs massifs.",
     "En 1959, 1980 y 1994, las crisis de la isla se traducen en salidas masivas.")),
  E.CHAPS[3],
  E.CHAPS[4],
]

MOTS = mots((D, [0, 1, 2, 3, 6]), (E, [0, 1, 3, 4, 7]))
ARTICLE = D.ARTICLE
SOURCES = [D.SOURCES[0], D.SOURCES[2], E.SOURCES[0]]
