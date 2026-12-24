"""Cours complet « Les peuples indigènes et le zapatisme » (fiche 05 du Mexique) : réunion de mxmetissage et mxzapatisme.

Construit par `python3 outils/civi-express/cours/bati.py mxindigenes`.
"""
import mxmetissage as M
import mxzapatisme as Z
from fusion import chap, sub, side, mots

META = dict(Z.META, fichier='les-peuples-indigenes-et-le-zapatisme', fil=('Mexique', 'Peuples indigènes'),
  titre=("Les peuples indigènes et le zapatisme · Civilisation hispanophone", "Los pueblos indígenas y el zapatismo · Civilización hispánica"),
  og="Les peuples indigènes et le zapatisme",
  desc=("Cours complet sur les peuples indigènes au Mexique : la Conquête en mémoire, le métissage d'État, le soulèvement "
        "zapatiste de 1994, l'autonomie et les cartels, avec 10 mots pour ta copie."))

HERO = dict(Z.HERO, h1size=50,
  kick=('Civilisation hispanophone · Mexique · Fiche 05', 'Civilización hispánica · México · Ficha 05'),
  h1=("Les peuples<br>indigènes et<br>le zapatisme", "Los pueblos<br>indígenas y<br>el zapatismo"),
  chapo=("Le Mexique célèbre le <strong>métissage</strong> et son passé indien, mais ses peuples indigènes restent parmi les plus pauvres. En <strong>1994</strong>, le soulèvement <strong>zapatiste</strong> au Chiapas impose leurs droits dans le débat. Trente ans plus tard, l'autonomie qu'ils construisent est menacée par les cartels.",
         "México celebra el <strong>mestizaje</strong> y su pasado indio, pero sus pueblos indígenas siguen entre los más pobres. En <strong>1994</strong>, el levantamiento <strong>zapatista</strong> en Chiapas impone sus derechos en el debate. Treinta años después, la autonomía que construyen está amenazada por los cárteles."),
  ess=(("L'essentiel en 3 idées", 'Lo esencial en 3 ideas'), [
    (("Une identité métisse", "Una identidad mestiza"), ("L'État célèbre le mélange et a longtemps voulu assimiler.", "El Estado celebra la mezcla y durante mucho tiempo quiso asimilar.")),
    (("1994, le réveil", "1994, el despertar"), ("Les zapatistes se soulèvent le jour de l'entrée en vigueur de l'ALENA.", "Los zapatistas se levantan el día en que entra en vigor el TLCAN.")),
    (("Une autonomie fragile", "Una autonomía frágil"), ("Les promesses de 1996 ne sont pas tenues et la violence revient.", "Las promesas de 1996 no se cumplen y vuelve la violencia.")),
  ]),
)

CHAPS = [
  M.CHAPS[1],
  M.CHAPS[4],
  M.CHAPS[5],
  Z.CHAPS[0],
  Z.CHAPS[1],
  chap(("Autonomie et violence", "Autonomía y violencia"),
    [sub(Z, 2, 0), sub(Z, 3, 0), sub(Z, 4, 0)],
    [side(Z, 2, 0), side(Z, 3, 0), side(Z, 4, 1)],
    ("Après les promesses trahies, les zapatistes bâtissent leur autonomie, aujourd'hui menacée par les cartels.",
     "Tras las promesas incumplidas, los zapatistas construyen su autonomía, hoy amenazada por los cárteles.")),
]

MOTS = mots((M, [1, 2, 4, 6, 9]), (Z, [0, 2, 3, 6, 8]))
ARTICLE = Z.ARTICLE
SOURCES = [M.SOURCES[0], Z.SOURCES[1], Z.SOURCES[2]]
