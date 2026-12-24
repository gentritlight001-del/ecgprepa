"""Cours complet « Le pétrole, la crise et les sanctions » (fiche 03 du Venezuela) : réunion de vepetrole, vecrise et vesanctions.

Construit par `python3 outils/civi-express/cours/bati.py ve_petrole`.
"""
import vepetrole as P
import vecrise as C
import vesanctions as S
from fusion import chap, sub, side, mots, plus, change

META = dict(P.META, fichier='le-petrole-la-crise-et-les-sanctions', fil=('Venezuela', 'Pétrole et crise'),
  titre=('Le pétrole, la crise et les sanctions · Civilisation hispanophone', 'El petróleo, la crisis y las sanciones · Civilización hispánica'),
  og='Le pétrole, la crise et les sanctions',
  desc="Cours complet sur l'économie du Venezuela : la rente pétrolière, l'effondrement de PDVSA, l'hyperinflation, les sanctions américaines et la réouverture de 2026, avec 10 mots pour ta copie.")

HERO = dict(P.HERO, h1size=50,
  kick=('Civilisation hispanophone · Venezuela · Fiche 03', 'Civilización hispánica · Venezuela · Ficha 03'),
  h1=('Le pétrole,<br>la crise<br>et les sanctions', 'El petróleo,<br>la crisis<br>y las sanciones'),
  chapo=("Le Venezuela possède d'immenses réserves de <strong>pétrole</strong>, qui ont financé l'État et freiné le reste de l'économie. Mauvaise gestion, chute des prix et <strong>sanctions</strong> mènent à l'effondrement et à l'<strong>hyperinflation</strong>. En 2026, le secteur rouvre sous contrôle américain.", 'Venezuela posee inmensas reservas de <strong>petróleo</strong>, que han financiado al Estado y frenado el resto de la economía. La mala gestión, la caída de los precios y las <strong>sanciones</strong> llevan al derrumbe y a la <strong>hiperinflación</strong>. En 2026, el sector se reabre bajo control estadounidense.'),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [(('La rente', 'La renta'), ("Le pétrole nourrit l'État et étouffe l'industrie.", 'El petróleo alimenta al Estado y ahoga la industria.')), (("L'effondrement", 'El derrumbe'), ("Production, salaires et monnaie s'écroulent.", 'Se hunden la producción, los salarios y la moneda.')), (('Les sanctions', 'Las sanciones'), ("Elles pèsent sur le pétrole, puis s'assouplissent en 2026.", 'Pesan sobre el petróleo y se relajan en 2026.'))]),
)

CHAPS = [
  chap(("La rente pétrolière", "La renta petrolera"),
    [sub(P, 0, 0), sub(P, 1, 1), sub(P, 2, 0)],
    [side(P, 0, 0), side(P, 0, 1), side(P, 2, 0)],
    ("Le pétrole enrichit l'État, mais rend toute l'économie dépendante de son prix.",
     "El petróleo enriquece al Estado, pero hace que toda la economía dependa de su precio.")),
  P.CHAPS[3],
  C.CHAPS[1],
  C.CHAPS[2],
  S.CHAPS[1],
  S.CHAPS[4],
]

MOTS = mots((P, [0, 1, 2, 3]), (C, [0, 2, 3]), (S, [0, 1, 3]))
ARTICLE = P.ARTICLE
SOURCES = [P.SOURCES[0], C.SOURCES[0], S.SOURCES[0]]
