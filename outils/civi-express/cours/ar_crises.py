"""Cours complet « Les crises, la dette et la pauvreté » (fiche 03 de l'Argentine) : réunion de arcrises et arinegalites.

Construit par `python3 outils/civi-express/cours/bati.py ar_crises`.
"""
import arcrises as C
import arinegalites as I
from fusion import chap, sub, side, mots, plus, change

META = dict(C.META, fichier='les-crises-la-dette-et-la-pauvrete', fil=('Argentine', 'Crises'),
  titre=('Les crises, la dette et la pauvreté · Civilisation hispanophone', 'Las crisis, la deuda y la pobreza · Civilización hispánica'),
  og='Les crises, la dette et la pauvreté',
  desc="Cours complet sur les crises argentines : l'hyperinflation de 1989, l'effondrement de 2001, les fonds vautours, le FMI, la pauvreté et les villas miseria, avec 10 mots pour ta copie.")

HERO = dict(C.HERO, h1size=50,
  kick=('Civilisation hispanophone · Argentine · Fiche 03', 'Civilización hispánica · Argentina · Ficha 03'),
  h1=('Les crises,<br>la dette<br>et la pauvreté', 'Las crisis,<br>la deuda<br>y la pobreza'),
  chapo=("Riche en terres et en ressources, l'Argentine retombe sans cesse dans la crise : <strong>inflation</strong>, défauts de paiement, recours au <strong>FMI</strong>. En <strong>2001</strong>, le système s'effondre. La <strong>pauvreté</strong> monte à chaque choc et les quartiers populaires s'organisent.", 'Rica en tierras y recursos, Argentina vuelve una y otra vez a la crisis: <strong>inflación</strong>, impagos, recurso al <strong>FMI</strong>. En <strong>2001</strong>, el sistema se derrumba. La <strong>pobreza</strong> sube con cada golpe y los barrios populares se organizan.'),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [(('Un cycle', 'Un ciclo'), ('Manque de dollars, inflation et dette reviennent.', 'La falta de dólares, la inflación y la deuda regresan.')), (('2001', '2001'), ('Le gel des dépôts et cinq présidents marquent la mémoire.', 'El corralito y cinco presidentes marcan la memoria.')), (('La pauvreté', 'La pobreza'), ('Elle grimpe à chaque crise et frappe surtout les enfants.', 'Sube con cada crisis y golpea sobre todo a los niños.'))]),
)

CHAPS = [
  C.CHAPS[0],
  C.CHAPS[1],
  C.CHAPS[2],
  C.CHAPS[3],
  I.CHAPS[1],
  chap(("Villas et mobilisations", "Villas y movilizaciones"),
    [sub(I, 0, 0), sub(I, 2, 0), sub(I, 3, 2)],
    [side(I, 0, 0), side(I, 2, 1), side(I, 0, 2)],
    ("Les quartiers populaires naissent du manque de logements et font entendre leur voix.",
     "Los barrios populares nacen de la falta de vivienda y hacen oír su voz.")),
]

MOTS = mots((C, [0, 1, 2, 3, 6]), (I, [0, 1, 3, 5, 8]))
ARTICLE = C.ARTICLE
SOURCES = [C.SOURCES[0], C.SOURCES[1], I.SOURCES[0]]
