"""Cours complet « La crise économique et les réformes » (fiche 04 de Cuba) : réunion de cueconomie et curaul.

Construit par `python3 outils/civi-express/cours/bati.py cu_crise`.
"""
import cueconomie as E
import curaul as R
from fusion import chap, sub, side, mots, plus, change

META = dict(E.META, fichier='la-crise-economique-et-les-reformes', fil=('Cuba', 'Économie'),
  titre=('La crise économique et les réformes · Civilisation hispanophone', 'La crisis económica y las reformas · Civilización hispánica'),
  og='La crise économique et les réformes',
  desc="Cours complet sur l'économie cubaine : la période spéciale, le tourisme et le Venezuela, les réformes de Raúl Castro et de Díaz-Canel, la crise des années 2020 et les réformes de 2026, avec 10 mots pour ta copie.")

HERO = dict(E.HERO, h1size=54,
  kick=('Civilisation hispanophone · Cuba · Fiche 04', 'Civilización hispánica · Cuba · Ficha 04'),
  h1=('La crise<br>économique et<br>les réformes', 'La crisis<br>económica y<br>las reformas'),
  chapo=("La chute de l'URSS plonge Cuba dans la <strong>période spéciale</strong>. Le tourisme et le pétrole du Venezuela la soutiennent ensuite, puis Raúl Castro et Díaz-Canel ouvrent prudemment l'économie. Depuis 2020, les <strong>coupures</strong> et les pénuries imposent de nouvelles <strong>réformes</strong>.", 'La caída de la URSS hunde a Cuba en el <strong>periodo especial</strong>. El turismo y el petróleo de Venezuela la sostienen después, y luego Raúl Castro y Díaz-Canel abren con prudencia la economía. Desde 2020, los <strong>apagones</strong> y la escasez imponen nuevas <strong>reformas</strong>.'),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [(('Une dépendance', 'Una dependencia'), ("L'île a vécu de l'aide de l'URSS, puis du Venezuela.", 'La isla ha vivido de la ayuda de la URSS y luego de Venezuela.')), (('Des ouvertures', 'Aperturas'), ('Le privé est autorisé, mais sous contrôle.', 'Se autoriza lo privado, pero bajo control.')), (('Une crise profonde', 'Una crisis profunda'), ('Électricité, nourriture et devises manquent.', 'Faltan electricidad, alimentos y divisas.'))]),
)

CHAPS = [
  E.CHAPS[1],
  E.CHAPS[2],
  R.CHAPS[1],
  R.CHAPS[3],
  E.CHAPS[3],
  R.CHAPS[4],
]

MOTS = mots((E, [0, 1, 2, 4, 6]), (R, [0, 2, 3, 6, 8]))
ARTICLE = E.ARTICLE
SOURCES = [E.SOURCES[0], R.SOURCES[0], R.SOURCES[1]]
