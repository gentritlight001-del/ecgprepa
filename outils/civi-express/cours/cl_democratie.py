"""Cours complet « La démocratie, de la transition à Kast » (fiche 03 du Chili) : réunion de cltransition, clconstitution et clboric.

Construit par `python3 outils/civi-express/cours/bati.py cl_democratie`.
"""
import cltransition as T
import clconstitution as C
import clboric as B
from fusion import chap, sub, side, mots, plus, change

META = dict(T.META, fichier='la-democratie-de-la-transition-a-kast', fil=('Chili', 'Démocratie'),
  titre=('La démocratie, de la transition à Kast · Civilisation hispanophone', 'La democracia, de la transición a Kast · Civilización hispánica'),
  og='La démocratie, de la transition à Kast',
  desc="Cours complet sur la démocratie chilienne depuis 1990 : les verrous de la transition, l'alternance, les deux projets de Constitution rejetés, l'élection de 2025 et Kast au pouvoir, avec 10 mots pour ta copie.")

HERO = dict(B.HERO, h1size=50,
  kick=('Civilisation hispanophone · Chili · Fiche 03', 'Civilización hispánica · Chile · Ficha 03'),
  h1=('La démocratie,<br>de la transition<br>à Kast', 'La democracia,<br>de la transición<br>a Kast'),
  chapo=("Revenue en <strong>1990</strong>, la démocratie chilienne garde longtemps des verrous hérités de Pinochet. Elle connaît ensuite l'alternance, deux projets de <strong>Constitution</strong> rejetés, puis l'élection de <strong>José Antonio Kast</strong> en décembre 2025, avec la sécurité au centre.", 'Recuperada en <strong>1990</strong>, la democracia chilena conserva mucho tiempo cerrojos heredados de Pinochet. Después conoce la alternancia, dos proyectos de <strong>Constitución</strong> rechazados y la elección de <strong>José Antonio Kast</strong> en diciembre de 2025, con la seguridad en el centro.'),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [(('Une transition prudente', 'Una transición prudente'), ("La vérité d'abord, la justice lentement.", 'Primero la verdad, la justicia despacio.')), (('Deux rejets', 'Dos rechazos'), ("Aucune nouvelle Constitution n'est adoptée.", 'No se aprueba ninguna Constitución nueva.')), (("L'alternance", 'La alternancia'), ('De la gauche de Boric à la droite de Kast.', 'De la izquierda de Boric a la derecha de Kast.'))]),
)

CHAPS = [
  chap(("Une démocratie sous verrous", "Una democracia con cerrojos"),
    [sub(T, 1, 0), sub(T, 2, 0), sub(T, 2, 1)],
    [side(T, 1, 0), side(T, 2, 0), side(T, 2, 1)],
    ("La transition avance prudemment, entre enclaves autoritaires et commissions de vérité.",
     "La transición avanza con prudencia, entre enclaves autoritarios y comisiones de la verdad.")),
  T.CHAPS[3],
  C.CHAPS[1],
  C.CHAPS[2],
  B.CHAPS[2],
  B.CHAPS[3],
]

MOTS = mots((T, [0, 1, 2, 3]), (C, [0, 2, 3]), (B, [0, 1, 4]))
ARTICLE = B.ARTICLE
SOURCES = [T.SOURCES[0], C.SOURCES[0], B.SOURCES[0]]
