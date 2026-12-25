"""Cours complet « Le narcotrafic et la violence » (fiche 02 du Mexique) : réunion de mxnarco et mxfeminicides.

Construit par `python3 outils/civi-express/cours/bati.py mxnarcoviolence`.
"""
import mxnarco as N
import mxfeminicides as F
from fusion import chap, sub, side, mots

META = dict(N.META, fichier='le-narcotrafic-et-la-violence', fil=('Mexique', 'Narcotrafic'),
  titre=("Le narcotrafic et la violence · Civilisation hispanophone", "El narcotráfico y la violencia · Civilización hispánica"),
  og="Le narcotrafic et la violence",
  desc=("Cours complet sur le narcotrafic et la violence au Mexique : les cartels, la guerre de Calderón, le fentanyl, "
        "la stratégie de 2026 et les féminicides, avec 10 mots pour ta copie."))

HERO = dict(N.HERO, h1size=54,
  kick=('Civilisation hispanophone · Mexique · Fiche 02', 'Civilización hispánica · México · Ficha 02'),
  h1=("Le narcotrafic<br>et la violence", "El narcotráfico<br>y la violencia"),
  chapo=("Depuis les années 1980, les <strong>cartels</strong> font du Mexique la grande porte de la drogue vers les États-Unis. La guerre lancée en 2006 a fait exploser la violence, et les meurtres de femmes parce qu'elles sont femmes, les <strong>féminicides</strong>, montrent un État qui protège mal. En <strong>2026</strong>, la pression de Washington est forte.",
         "Desde los años 1980, los <strong>cárteles</strong> hacen de México la gran puerta de la droga hacia Estados Unidos. La guerra lanzada en 2006 disparó la violencia, y los asesinatos de mujeres por ser mujeres, los <strong>feminicidios</strong>, muestran un Estado que protege mal. En <strong>2026</strong>, la presión de Washington es fuerte."),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [
    (("Des cartels puissants", "Cárteles poderosos"), ("Ils vivent de la drogue, des armes venues du Nord et du racket.", "Viven de la droga, las armas llegadas del Norte y la extorsión.")),
    (("La guerre ne suffit pas", "La guerra no basta"), ("Arrêter les chefs divise les groupes et nourrit la violence.", "Detener a los capos fragmenta los grupos y alimenta la violencia.")),
    (("Les femmes en danger", "Las mujeres en peligro"), ("Le féminicide est nommé et puni, mais l'impunité reste forte.", "El feminicidio se nombra y se castiga, pero la impunidad sigue alta.")),
  ]),
)

CHAPS = [
  N.CHAPS[0],
  N.CHAPS[2],
  N.CHAPS[4],
  N.CHAPS[5],
  chap(("Nommer les féminicides", "Nombrar los feminicidios"),
    [sub(F, 0, 0), sub(F, 1, 0), sub(F, 2, 0)],
    [side(F, 0, 1), side(F, 2, 0), side(F, 1, 1)],
    ("De Ciudad Juárez au droit, le féminicide devient un crime nommé et compté.",
     "De Ciudad Juárez al derecho, el feminicidio se convierte en un delito nombrado y contado.")),
  F.CHAPS[3],
]

MOTS = mots((N, [0, 1, 3, 4, 6, 7]), (F, [0, 1, 6, 9]))
ARTICLE = N.ARTICLE
SOURCES = [N.SOURCES[0], N.SOURCES[2], F.SOURCES[0]]
