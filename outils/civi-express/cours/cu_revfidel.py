"""Cours complet « La révolution et Fidel Castro » (fiche 01 de Cuba) : réunion de curevolution et cufidel.

Construit par `python3 outils/civi-express/cours/bati.py cu_revfidel`.
"""
import curevolution as R
import cufidel as F
from fusion import chap, sub, side, mots, plus, change

META = dict(R.META, fichier='la-revolution-et-fidel-castro', fil=('Cuba', 'Révolution'),
  titre=('La révolution et Fidel Castro · Civilisation hispanophone', 'La revolución y Fidel Castro · Civilización hispánica'),
  og='La révolution et Fidel Castro',
  desc="Cours complet sur la révolution cubaine et Fidel Castro : la guérilla, 1959, la rupture avec les États-Unis, la crise des missiles, l'État-parti, les acquis sociaux et l'héritage, avec 10 mots pour ta copie.")

HERO = dict(R.HERO, h1size=54,
  kick=('Civilisation hispanophone · Cuba · Fiche 01', 'Civilización hispánica · Cuba · Ficha 01'),
  h1=('La révolution<br>et Fidel Castro', 'La revolución<br>y Fidel Castro'),
  chapo=("En <strong>1959</strong>, les guérilleros de Fidel Castro renversent Batista. La rupture avec les <strong>États-Unis</strong> pousse l'île vers l'URSS et un parti unique. Pendant près de cinquante ans, Castro mêle <strong>acquis sociaux</strong>, rayonnement mondial et répression.", 'En <strong>1959</strong>, los guerrilleros de Fidel Castro derrocan a Batista. La ruptura con <strong>Estados Unidos</strong> empuja a la isla hacia la URSS y el partido único. Durante casi cincuenta años, Castro combina <strong>logros sociales</strong>, proyección mundial y represión.'),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [(('Une guérilla victorieuse', 'Una guerrilla victoriosa'), ('Une petite troupe renverse la dictature de Batista.', 'Una pequeña tropa derriba la dictadura de Batista.')), (('La guerre froide', 'La guerra fría'), ("Cuba choisit l'URSS et frôle la guerre nucléaire.", 'Cuba elige la URSS y roza la guerra nuclear.')), (('Un bilan disputé', 'Un balance discutido'), ('École et santé pour tous, mais sans libertés.', 'Escuela y sanidad para todos, pero sin libertades.'))]),
)

CHAPS = [
  R.CHAPS[0],
  R.CHAPS[1],
  chap(("La rupture et les missiles", "La ruptura y los misiles"),
    [sub(R, 2, 0), sub(R, 2, 1), sub(R, 3, 0)],
    [side(R, 2, 0), side(R, 3, 0), side(R, 2, 2)],
    ("La rupture avec Washington pousse Cuba vers l'URSS et mène à la crise des missiles.",
     "La ruptura con Washington empuja a Cuba hacia la URSS y lleva a la crisis de los misiles.")),
  F.CHAPS[1],
  F.CHAPS[2],
  chap(("Rayonnement et héritage", "Proyección y herencia"),
    [change(sub(F, 3, 0), fr=('Cuba envoie aussi des troupes', 'Cuba envoie des troupes'), es=None), sub(F, 4, 0), sub(F, 4, 1)],
    [side(F, 3, 0), side(F, 4, 2), side(F, 4, 1)],
    ("Castro pèse bien au-delà de son île et laisse un héritage qui divise toujours.",
     "Castro pesa mucho más que su isla y deja una herencia que todavía divide.")),
]

MOTS = mots((R, [0, 1, 2, 3, 6]), (F, [0, 2, 4, 6, 8]))
ARTICLE = R.ARTICLE
SOURCES = [R.SOURCES[0], F.SOURCES[0], F.SOURCES[1]]
