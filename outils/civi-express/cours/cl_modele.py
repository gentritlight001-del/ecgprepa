"""Cours complet « Le modèle néolibéral et l'estallido » (fiche 02 du Chili) : réunion de clmodele, clinegalites et clestallido.

Construit par `python3 outils/civi-express/cours/bati.py cl_modele`.
"""
import clmodele as M
import clinegalites as I
import clestallido as E
from fusion import chap, sub, side, mots, plus, change

META = dict(M.META, fichier='le-modele-neoliberal-et-l-estallido', fil=('Chili', 'Modèle et estallido'),
  titre=("Le modèle néolibéral et l'estallido · Civilisation hispanophone", 'El modelo neoliberal y el estallido · Civilización hispánica'),
  og="Le modèle néolibéral et l'estallido",
  desc="Cours complet sur le modèle chilien : les Chicago Boys, la croissance et ses limites, l'école, la santé et les retraites, l'explosion sociale de 2019, avec 10 mots pour ta copie.")

HERO = dict(M.HERO, h1size=50,
  kick=('Civilisation hispanophone · Chili · Fiche 02', 'Civilización hispánica · Chile · Ficha 02'),
  h1=("Le modèle<br>néolibéral<br>et l'estallido", 'El modelo<br>neoliberal<br>y el estallido'),
  chapo=("Sous Pinochet, les <strong>Chicago Boys</strong> font du Chili un laboratoire du marché. La croissance réduit la pauvreté, mais l'école, la santé et les retraites restent très inégales. En <strong>2019</strong>, une hausse du ticket de métro déclenche l'<strong>estallido social</strong>.", 'Con Pinochet, los <strong>Chicago Boys</strong> hacen de Chile un laboratorio del mercado. El crecimiento reduce la pobreza, pero la educación, la sanidad y las pensiones siguen siendo muy desiguales. En <strong>2019</strong>, una subida del billete de metro desata el <strong>estallido social</strong>.'),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [(('Un laboratoire', 'Un laboratorio'), ('Privatisations et ouverture transforment le pays.', 'Las privatizaciones y la apertura transforman el país.')), (('Des écarts', 'Brechas'), ('École, santé et retraites suivent le revenu.', 'Escuela, sanidad y pensiones dependen de los ingresos.')), (('2019', '2019'), ('La rue exige un nouveau pacte social.', 'La calle exige un nuevo pacto social.'))]),
)

CHAPS = [
  M.CHAPS[0],
  chap(("La réussite et ses limites", "El éxito y sus límites"),
    [sub(M, 2, 0), sub(M, 3, 0), sub(M, 3, 1)],
    [side(M, 2, 0), side(M, 3, 0), side(M, 2, 2)],
    ("Le Chili croît et réduit la pauvreté, mais reste inégal et dépendant du cuivre.",
     "Chile crece y reduce la pobreza, pero sigue siendo desigual y dependiente del cobre.")),
  I.CHAPS[1],
  I.CHAPS[2],
  E.CHAPS[0],
  chap(("De la rue à la Constitution", "De la calle a la Constitución"),
    [sub(E, 1, 0), sub(E, 2, 0), sub(E, 3, 1)],
    [side(E, 1, 1), side(E, 2, 0), side(E, 1, 2)],
    ("La colère sociale est réprimée, puis canalisée vers un processus constitutionnel.",
     "La ira social es reprimida y luego canalizada hacia un proceso constitucional.")),
]

MOTS = mots((M, [0, 1, 2, 4]), (I, [0, 2, 3]), (E, [0, 1, 3]))
ARTICLE = E.ARTICLE
SOURCES = [M.SOURCES[0], I.SOURCES[0], E.SOURCES[0]]
