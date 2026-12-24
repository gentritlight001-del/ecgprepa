"""Cours complet « La frontière, la migration et le T-MEC » (fiche 04 du Mexique) : réunion de mxfrontiere et mxdiaspora.

Construit par `python3 outils/civi-express/cours/bati.py mxfrontmig`.
"""
import mxfrontiere as F
import mxdiaspora as D
from fusion import chap, sub, side, mots

META = dict(F.META, fichier='la-frontiere-la-migration-et-le-t-mec', fil=('Mexique', 'Frontière'),
  titre=("La frontière, la migration et le T-MEC · Civilisation hispanophone", "La frontera, la migración y el T-MEC · Civilización hispánica"),
  og="La frontière, la migration et le T-MEC",
  desc=("Cours complet sur le Mexique et les États-Unis : l'ALENA et le T-MEC, les droits de douane, le mur, la migration, "
        "les envois d'argent et les expulsions, avec 10 mots pour ta copie."))

HERO = dict(F.HERO, h1size=50,
  kick=('Civilisation hispanophone · Mexique · Fiche 04', 'Civilización hispánica · México · Ficha 04'),
  h1=("La frontière,<br>la migration<br>et le T-MEC", "La frontera,<br>la migración<br>y el T-MEC"),
  chapo=("Plus de 3 000 kilomètres séparent le Mexique des <strong>États-Unis</strong>, son premier partenaire. Le commerce lie les deux pays depuis l'ALENA, mais la <strong>migration</strong>, la drogue et les <strong>droits de douane</strong> en font aussi un sujet de tension, au moment de la révision du T-MEC en 2026.",
         "Más de 3 000 kilómetros separan México de <strong>Estados Unidos</strong>, su primer socio. El comercio une a ambos países desde el TLCAN, pero la <strong>migración</strong>, la droga y los <strong>aranceles</strong> lo convierten también en motivo de tensión, en plena revisión del T-MEC en 2026."),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [
    (("Deux économies liées", "Dos economías unidas"), ("Le Mexique est le premier partenaire des États-Unis.", "México es el primer socio de Estados Unidos.")),
    (("Une arme politique", "Un arma política"), ("Washington lie droits de douane, drogue et migration.", "Washington vincula aranceles, droga y migración.")),
    (("Une immense diaspora", "Una inmensa diáspora"), ("Des millions de Mexicains vivent au Nord et envoient de l'argent.", "Millones de mexicanos viven en el Norte y envían dinero.")),
  ]),
)

CHAPS = [
  F.CHAPS[1],
  chap(("Un partenaire sous pression", "Un socio bajo presión"),
    [sub(F, 2, 0), sub(F, 3, 1), sub(F, 3, 2)],
    [side(F, 2, 0), side(F, 3, 1), side(F, 3, 2)],
    ("Premier partenaire des États-Unis, le Mexique est aussi le plus exposé à leurs droits de douane.",
     "Primer socio de Estados Unidos, México es también el más expuesto a sus aranceles.")),
  F.CHAPS[4],
  D.CHAPS[0],
  D.CHAPS[2],
  D.CHAPS[3],
]

MOTS = mots((F, [1, 2, 3, 4, 9]), (D, [1, 2, 3, 4, 5]))
ARTICLE = F.ARTICLE
SOURCES = [F.SOURCES[1], F.SOURCES[2], D.SOURCES[0]]
