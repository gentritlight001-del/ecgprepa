"""Cours complet « La dictature, les Malouines et la mémoire » (fiche 02 de l'Argentine) : réunion de ardictature et armadres.

Construit par `python3 outils/civi-express/cours/bati.py ar_dictature`.
"""
import ardictature as D
import armadres as M
from fusion import chap, sub, side, mots, plus, change

META = dict(D.META, fichier='la-dictature-les-malouines-et-la-memoire', fil=('Argentine', 'Dictature'),
  titre=('La dictature, les Malouines et la mémoire · Civilisation hispanophone', 'La dictadura, las Malvinas y la memoria · Civilización hispánica'),
  og='La dictature, les Malouines et la mémoire',
  desc="Cours complet sur la dictature argentine de 1976 à 1983 : les disparus, les Mères et Grands-Mères de la place de Mai, les Malouines, les procès et la mémoire aujourd'hui, avec 10 mots pour ta copie.")

HERO = dict(D.HERO, h1size=50,
  kick=('Civilisation hispanophone · Argentine · Fiche 02', 'Civilización hispánica · Argentina · Ficha 02'),
  h1=('La dictature,<br>les Malouines<br>et la mémoire', 'La dictadura,<br>las Malvinas<br>y la memoria'),
  chapo=('De <strong>1976</strong> à 1983, une junte militaire enlève et fait disparaître des milliers de personnes. Les <strong>Mères</strong> et Grands-Mères de la place de Mai réclament la vérité, la défaite des <strong>Malouines</strong> précipite la fin, puis viennent les procès. La mémoire reste un enjeu politique.', 'De <strong>1976</strong> a 1983, una junta militar secuestra y hace desaparecer a miles de personas. Las <strong>Madres</strong> y Abuelas de Plaza de Mayo exigen la verdad, la derrota de las <strong>Malvinas</strong> precipita el final y luego llegan los juicios. La memoria sigue siendo un tema político.'),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [(("La terreur d'État", 'El terrorismo de Estado'), ('Les disparitions visent les opposants réels ou supposés.', 'Las desapariciones apuntan a opositores reales o supuestos.')), (('La guerre perdue', 'La guerra perdida'), ('Les Malouines précipitent la chute de la junte.', 'Las Malvinas precipitan la caída de la junta.')), (('La mémoire', 'La memoria'), ('Procès et places gardent le passé présent.', 'Juicios y plazas mantienen vivo el pasado.'))]),
)

CHAPS = [
  D.CHAPS[0],
  D.CHAPS[1],
  chap(("Les Mères et les Grands-Mères", "Las Madres y las Abuelas"),
    [sub(M, 0, 0), sub(M, 2, 0), sub(M, 2, 1)],
    [side(M, 0, 0), side(M, 2, 0), side(M, 0, 2)],
    ("Des femmes cherchent leurs enfants et leurs petits-enfants et forcent le pays à regarder.",
     "Unas mujeres buscan a sus hijos y nietos y obligan al país a mirar.")),
  D.CHAPS[2],
  D.CHAPS[3],
  D.CHAPS[4],
]

MOTS = mots((D, [0, 1, 2, 3, 6]), (M, [1, 3, 4, 6, 8]))
ARTICLE = M.ARTICLE
SOURCES = [D.SOURCES[0], M.SOURCES[0], M.SOURCES[1]]
