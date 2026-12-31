"""Cours complet « Les Pères fondateurs et la Constitution » (fiche 01, États-Unis), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : independance, constitution (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py peres_constitution`.
"""
import independance as I
import constitution as K
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(K.META, fichier="l-independance-et-les-peres-fondateurs", dossier="etats-unis", fil=("États-Unis", "Pères fondateurs et Constitution"),
  titre=("Les Pères fondateurs et la Constitution · Civilisation anglophone", "The Founding Fathers and the Constitution · English-speaking civilisation"),
  og="Les Pères fondateurs et la Constitution",
  desc="Cours complet : la révolte des treize colonies, la Déclaration de 1776, la Constitution de 1787, la séparation des pouvoirs, le Bill of Rights et l'héritage disputé des Pères fondateurs, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(K.HERO, h1size=62,
  kick=("Civilisation anglophone · États-Unis · Fiche 01", "Civilisation · United States · Fiche 01"),
  h1=("Les Pères fondateurs<br>et la Constitution", "The Founding Fathers<br>and the Constitution"),
  chapo=("En 1776, treize colonies rompent avec le roi ; en 1787, elles se donnent une <strong>Constitution</strong> de quatre pages, la plus ancienne encore en vigueur. Les Américains la vénèrent et se disputent son sens. Comprendre les <strong>Pères fondateurs</strong>, c'est comprendre la méfiance du pays envers l'État, le pouvoir de ses juges et ses débats d'aujourd'hui.", "In 1776 thirteen colonies break with the king; in 1787 they give themselves a four-page <strong>Constitution</strong>, the oldest still in force. Americans revere it and argue over its meaning. To understand the <strong>Founding Fathers</strong> is to understand the country's distrust of the state, the power of its judges and its debates today."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Une révolte devenue un pays", "A revolt turned into a country"), ("Les colons refusent un impôt voté sans eux, puis fondent leur indépendance sur le consentement des gouvernés.", "The colonists reject a tax voted without them, then base their independence on the consent of the governed.")),
    (("Un pouvoir divisé par méfiance", "Power divided out of distrust"), ("Trois pouvoirs se freinent et le Bill of Rights protège les citoyens contre l'État.", "Three powers check one another and the Bill of Rights protects citizens against the state.")),
    (("Un texte que l'on interprète", "A text to be interpreted"), ("Presque impossible à réviser, la Constitution vit par la lecture qu'en font les juges.", "Almost impossible to amend, the Constitution lives through the way judges read it.")),
  ]),
)

CHAPS = [
  chap(("Des colonies qui se croient déjà libres", "Colonies that already feel free"),
    [sub(I, 0, 0),
     sub(I, 0, 2),
     sub(I, 1, 0)],
    [side(I, 0, 0), side(I, 0, 2), side(I, 1, 0)],
    ("Habituées à se gouverner, les colonies refusent un impôt voté sans elles : c'est une question de pouvoir, pas d'argent.", "Used to governing themselves, the colonies reject a tax voted without them: it is a matter of power, not of money.")),
  chap(("1776 : une idée, puis une guerre", "1776: an idea, then a war"),
    [sub(I, 2, 1),
     sub(I, 3, 1),
     sub(I, 3, 2)],
    [side(I, 2, 0), side(I, 3, 0), side(I, 3, 2)],
    ("La Déclaration fonde le pouvoir sur le consentement ; l'alliance française et Yorktown lui donnent un pays.", "The Declaration bases power on consent; the French alliance and Yorktown give it a country.")),
  chap(("Inventer une république en quatre pages", "Inventing a republic in four pages"),
    [sub(I, 4, 0),
     sub(I, 4, 1),
     sub(K, 0, 0)],
    [side(I, 4, 1), side(I, 4, 3), side(K, 0, 0)],
    ("Un premier régime trop faible échoue ; en 1787, les Pères fondateurs écrivent une Constitution brève, toujours en vigueur.", "A first system, too weak, fails; in 1787 the Founding Fathers write a short Constitution, still in force.")),
  chap(("Diviser le pouvoir, protéger les droits", "Dividing power, protecting rights"),
    [change(sub(K, 1, 0),
      fr=(", de sorte qu'aucune ne dépend entièrement des autres", ""),
      en=("", "")),
     sub(K, 1, 1),
     sub(K, 2, 0)],
    [side(K, 2, 0), side(K, 2, 1)],
    ("Trois pouvoirs qui se freinent et un Bill of Rights qui limite l'État : la méfiance envers le pouvoir est au cœur du texte.", "Three powers that check one another and a Bill of Rights that limits the state: distrust of power lies at the heart of the text.")),
  chap(("Un texte presque impossible à réviser, donc interprété", "A text almost impossible to amend, hence interpreted"),
    [sub(K, 3, 0),
     sub(K, 4, 1),
     sub(K, 4, 2)],
    [side(K, 4, 0), side(K, 4, 1), side(K, 4, 2)],
    ("Comme il est très difficile de changer le texte, tout se joue sur la façon dont les juges le lisent.", "Since the text is very hard to change, everything depends on how judges read it.")),
  chap(("Un héritage contesté", "A disputed legacy"),
    [sub(I, 5, 0),
     plus(sub(K, 2, 2), "Des écoles au mariage, il fonde les grandes victoires devant la Cour suprême.", "From schools to marriage, it underpins the great victories before the Supreme Court."),
     sub(I, 5, 2)],
    [side(I, 5, 0), side(I, 5, 1), side(I, 5, 2)],
    ("L'égalité proclamée a longtemps exclu les esclaves et les femmes ; aujourd'hui, chaque camp se réclame des fondateurs.", "The equality proclaimed long excluded slaves and women; today each camp claims the founders for itself.")),
]

MOTS = mots((I, [0, 2, 3, 4]), (K, [0, 1, 3, 5, 6, 9]))
ARTICLE = K.ARTICLE
SOURCES = [K.SOURCES[0], K.SOURCES[1], I.SOURCES[2]]
