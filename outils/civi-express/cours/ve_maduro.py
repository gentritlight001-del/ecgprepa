"""Cours complet « Maduro, la répression et l'après » (fiche 02 du Venezuela) : réunion de vemaduro, verepression et veapres.

Construit par `python3 outils/civi-express/cours/bati.py ve_maduro`.
"""
import vemaduro as M
import verepression as R
import veapres as A
from fusion import chap, sub, side, mots, plus, change

META = dict(M.META, fichier='maduro-la-repression-et-l-apres', fil=('Venezuela', 'Maduro'),
  titre=("Maduro, la répression et l'après · Civilisation hispanophone", 'Maduro, la represión y el después · Civilización hispánica'),
  og="Maduro, la répression et l'après",
  desc="Cours complet sur le Venezuela de Maduro : la dérive autoritaire, la répression, l'élection contestée de 2024, la capture du 3 janvier 2026, le pouvoir Rodríguez et la tutelle américaine, avec 10 mots pour ta copie.")

HERO = dict(M.HERO, h1size=50,
  kick=('Civilisation hispanophone · Venezuela · Fiche 02', 'Civilización hispánica · Venezuela · Ficha 02'),
  h1=("Maduro,<br>la répression<br>et l'après", 'Maduro,<br>la represión<br>y el después'),
  chapo=("Successeur de Chávez en 2013, <strong>Nicolás Maduro</strong> gouverne par la répression et conserve le pouvoir après l'élection contestée de 2024. Capturé par les États-Unis le <strong>3 janvier 2026</strong>, il laisse un chavisme toujours en place, sous forte <strong>tutelle américaine</strong>.", 'Sucesor de Chávez en 2013, <strong>Nicolás Maduro</strong> gobierna mediante la represión y conserva el poder tras las disputadas elecciones de 2024. Capturado por Estados Unidos el <strong>3 de enero de 2026</strong>, deja un chavismo aún en el poder, bajo fuerte <strong>tutela estadounidense</strong>.'),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [(('Un pouvoir fermé', 'Un poder cerrado'), ('Parlement contourné, armée choyée, opposants emprisonnés.', 'Parlamento anulado, ejército mimado, opositores presos.')), (('Une chute', 'Una caída'), ('Les États-Unis capturent Maduro en janvier 2026.', 'Estados Unidos captura a Maduro en enero de 2026.')), (('Une transition incertaine', 'Una transición incierta'), ('Le pouvoir chaviste reste, sans calendrier électoral clair.', 'El poder chavista permanece, sin calendario electoral claro.'))]),
)

CHAPS = [
  M.CHAPS[0],
  R.CHAPS[1],
  R.CHAPS[2],
  M.CHAPS[4],
  A.CHAPS[1],
  A.CHAPS[4],
]

MOTS = mots((M, [0, 1, 2, 3]), (R, [0, 1, 3]), (A, [0, 1, 3]))
ARTICLE = A.ARTICLE
SOURCES = [M.SOURCES[0], R.SOURCES[0], A.SOURCES[0]]
