"""Cours complet « Le président et le Congrès » (fiche 06, États-Unis), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : president, congres (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py president_congres`.
"""
import president as P
import congres as C
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(P.META, fichier="le-president-et-le-congres", dossier="etats-unis", fil=("États-Unis", "Le président et le Congrès"),
  titre=("Le président et le Congrès · Civilisation anglophone", "The president and Congress · English-speaking civilisation"),
  og="Le président et le Congrès",
  desc="Cours complet : veto, pouvoir de la bourse, shutdown, filibuster, pouvoirs de guerre, décrets, exécutif unitaire, Watergate, destitution et Congrès de 2027, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(P.HERO, h1size=76,
  kick=("Civilisation anglophone · États-Unis · Fiche 06", "Civilisation · United States · Fiche 06"),
  h1=("Le président<br>et le Congrès", "The president<br>and Congress"),
  chapo=("Le président des États-Unis paraît tout-puissant ; pourtant, il ne vote ni la loi ni le budget. En face, le <strong>Congrès</strong> tient la bourse, enquête et peut le juger. Ce cours explique ce <strong>face-à-face</strong> voulu par la Constitution, et comment, depuis 1950, l'équilibre a penché vers la Maison-Blanche.", "The president of the United States looks all-powerful; yet he votes neither laws nor the budget. Facing him, <strong>Congress</strong> holds the purse, investigates and can try him. This course explains this <strong>face-off</strong>, intended by the Constitution, and how, since 1950, the balance has tilted towards the White House."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Deux pouvoirs élus et rivaux", "Two elected, rival powers"), ("Le Congrès vote les lois et l'argent, le président a le veto : chacun a de quoi bloquer l'autre.", "Congress votes laws and money, the president has the veto: each can block the other.")),
    (("Un président qui déborde", "A president who overflows"), ("Guerres non déclarées, décrets, urgences : la présidence agit quand le Congrès est paralysé.", "Undeclared wars, executive orders, emergencies: the presidency acts when Congress is paralysed.")),
    (("Des contre-pouvoirs qui tiennent encore", "Checks that still hold"), ("Le Watergate a fait tomber Nixon, et les élections de mi-mandat de 2026 rendent le Congrès à l'opposition.", "Watergate brought Nixon down, and the 2026 midterms hand Congress to the opposition.")),
  ]),
)

CHAPS = [
  chap(("Deux pouvoirs élus, faits pour se gêner", "Two elected powers, built to get in each other's way"),
    [sub(P, 0, 1),
     sub(C, 0, 1),
     sub(P, 0, 2)],
    [side(P, 0, 2), side(C, 0, 0), side(C, 0, 1)],
    ("Le président dirige l'exécutif, mais la loi et l'argent appartiennent au Congrès ; le veto est son arme principale.", "The president heads the executive, but laws and money belong to Congress; the veto is his main weapon.")),
  chap(("Le Congrès tient la bourse, et peut tout bloquer", "Congress holds the purse, and can block everything"),
    [sub(C, 1, 0),
     sub(C, 1, 2),
     sub(C, 2, 0)],
    [side(C, 1, 0), side(C, 2, 1), side(C, 2, 2)],
    ("Sans budget voté, l'État fédéral ferme ; au Sénat, une minorité suffit à arrêter une loi.", "Without a budget, the federal state shuts down; in the Senate, a minority is enough to stop a law.")),
  chap(("La guerre échappe au Congrès", "War slips out of Congress's hands"),
    [sub(P, 1, 0),
     sub(P, 1, 1),
     sub(P, 1, 2)],
    [side(P, 1, 0), side(P, 1, 1), side(P, 1, 2)],
    ("La Constitution donne au Congrès le droit de déclarer la guerre, mais depuis 1950 les présidents s'en passent.", "The Constitution gives Congress the right to declare war, but since 1950 presidents have done without it.")),
  chap(("Gouverner sans le Congrès", "Governing without Congress"),
    [sub(P, 3, 0),
     sub(P, 3, 2),
     titre(change(sub(P, 4, 1),
      fr=("et renverse l'arrêt de 1935.", "et renverse un arrêt de 1935 qui protégeait les agences indépendantes."),
      en=("and overturns the 1935 ruling.", "and overturns a 1935 ruling that protected independent agencies.")), ("L'exécutif unitaire : toute l'administration au président", "The unitary executive: the whole administration to the president"))],
    [side(P, 3, 1), side(P, 3, 2), side(P, 4, 0)],
    ("Décrets, urgences, contrôle des agences : le président élargit son pouvoir quand le Congrès est bloqué.", "Orders, emergencies, control of agencies: the president expands his power when Congress is gridlocked.")),
  chap(("Surveiller et chasser un président", "Watching over a president, and removing one"),
    [sub(C, 3, 0),
     sub(P, 2, 1),
     sub(P, 2, 2)],
    [side(C, 3, 0), side(C, 3, 1), side(P, 2, 2)],
    ("Le Congrès enquête et a poussé Nixon à partir ; mais aucun président n'a jamais été destitué.", "Congress investigates and pushed Nixon out; but no president has ever been removed by impeachment.")),
  chap(("Un rapport de force qui bascule encore", "A balance of power still shifting"),
    [sub(C, 5, 0),
     sub(P, 5, 0),
     sub(C, 5, 2)],
    [side(C, 5, 0), side(C, 5, 1)],
    ("Le Congrès vote peu et la Cour protège le président ; seules les élections de mi-mandat rééquilibrent le jeu.", "Congress passes few laws and the Court protects the president; only the midterms restore the balance.")),
]

MOTS = mots((P, [0, 2, 4, 5, 8]), (C, [0, 1, 3, 4, 7]))
ARTICLE = P.ARTICLE
SOURCES = [P.SOURCES[1], C.SOURCES[1], C.SOURCES[2]]
