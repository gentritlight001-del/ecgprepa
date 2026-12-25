"""Cours complet « Allende et la dictature de Pinochet » (fiche 01 du Chili) : réunion de clallende et cldictature.

Construit par `python3 outils/civi-express/cours/bati.py cl_allende`.
"""
import clallende as A
import cldictature as D
from fusion import chap, sub, side, mots, plus, change

META = dict(A.META, fichier='allende-et-la-dictature-de-pinochet', fil=('Chili', 'Allende et Pinochet'),
  titre=('Allende et la dictature de Pinochet · Civilisation hispanophone', 'Allende y la dictadura de Pinochet · Civilización hispánica'),
  og='Allende et la dictature de Pinochet',
  desc="Cours complet sur le Chili d'Allende et de Pinochet : la victoire de 1970, le programme, le coup d'État de 1973, la terreur d'État, le choc libéral et la sortie de 1988, avec 10 mots pour ta copie.")

HERO = dict(A.HERO, h1size=50,
  kick=('Civilisation hispanophone · Chili · Fiche 01', 'Civilización hispánica · Chile · Ficha 01'),
  h1=('Allende et<br>la dictature<br>de Pinochet', 'Allende y<br>la dictadura<br>de Pinochet'),
  chapo=("En <strong>1970</strong>, Salvador Allende veut construire le socialisme par les urnes. Le <strong>11 septembre 1973</strong>, l'armée renverse son gouvernement et installe la dictature d'<strong>Augusto Pinochet</strong> : répression, réformes libérales et une sortie par le vote en 1988.", 'En <strong>1970</strong>, Salvador Allende quiere construir el socialismo en las urnas. El <strong>11 de septiembre de 1973</strong>, el ejército derroca su gobierno e instala la dictadura de <strong>Augusto Pinochet</strong>: represión, reformas liberales y una salida por el voto en 1988.'),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [(('Une voie légale', 'Una vía legal'), ('Allende réforme dans le cadre de la Constitution.', 'Allende reforma dentro de la Constitución.')), (("Un coup d'État", 'Un golpe de Estado'), ('Crise, polarisation et appui américain préparent la rupture.', 'La crisis, la polarización y el apoyo estadounidense preparan la ruptura.')), (('Un héritage', 'Una herencia'), ("La dictature réprime et refonde l'économie.", 'La dictadura reprime y refunda la economía.'))]),
)

CHAPS = [
  A.CHAPS[0],
  A.CHAPS[1],
  chap(("La crise et le coup d'État", "La crisis y el golpe"),
    [sub(A, 2, 0), sub(A, 3, 0), sub(A, 3, 1)],
    [side(A, 2, 1), side(A, 3, 0)],
    ("La pénurie et la polarisation ouvrent la voie au coup d'État du 11 septembre 1973.",
     "La escasez y la polarización abren la vía al golpe del 11 de septiembre de 1973.")),
  D.CHAPS[1],
  D.CHAPS[2],
  D.CHAPS[4],
]

MOTS = mots((A, [0, 1, 2, 3, 6]), (D, [0, 1, 3, 5, 8]))
ARTICLE = D.ARTICLE
SOURCES = [A.SOURCES[0], D.SOURCES[0], D.SOURCES[1]]
