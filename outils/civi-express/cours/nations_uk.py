"""Cours complet « L'Écosse, le pays de Galles et l'identité anglaise » (fiche 07, Royaume-Uni), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : ecosse_uk, galles_uk, anglaise_uk (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py nations_uk`.
"""
import ecosse_uk as C
import galles_uk as G
import anglaise_uk as A
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(C.META, fichier="l-ecosse-le-pays-de-galles-et-l-identite-anglaise", dossier="royaume-uni", fil=("Royaume-Uni", "Écosse, Galles et identité anglaise"),
  titre=("L'Écosse, le pays de Galles et l'identité anglaise · Civilisation anglophone", "Scotland, Wales and English identity · English-speaking civilisation"),
  og="L'Écosse, le pays de Galles et l'identité anglaise",
  desc="Cours complet : Union de 1707, dévolution, SNP, référendum de 2014, Tryweryn, langue galloise, Plaid Cymru au pouvoir, identité anglaise et drapeaux de 2025, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(C.HERO, h1size=46,
  kick=("Civilisation anglophone · Royaume-Uni · Fiche 07", "Civilisation · United Kingdom · Fiche 07"),
  h1=("L'Écosse, le pays de Galles<br>et l'identité anglaise", "Scotland, Wales<br>and English identity"),
  chapo=("Le Royaume-Uni n'est pas une nation, mais quatre. L'<strong>Écosse</strong> et le <strong>pays de Galles</strong> ont retrouvé un parlement à la fin des années 1990, et des nationalistes y gouvernent en 2026. L'<strong>Angleterre</strong>, elle, n'a pas de parlement à elle et cherche ses mots pour se dire. Ce cours explique ce qui tient encore l'Union, et ce qui la défait.", "The United Kingdom is not one nation but four. <strong>Scotland</strong> and <strong>Wales</strong> regained a parliament in the late 1990s, and nationalists govern there in 2026. <strong>England</strong> has no parliament of its own and struggles to put itself into words. This course explains what still holds the Union together, and what is undoing it."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Des nations qui ont repris du pouvoir", "Nations that took power back"), ("La dévolution de 1997-1999 crée des parlements à Édimbourg et à Cardiff.", "The devolution of 1997-1999 creates parliaments in Edinburgh and Cardiff.")),
    (("L'indépendance, une question sans vote", "Independence, a question without a vote"), ("Après le non de 2014, seul Londres peut autoriser un nouveau référendum, et il refuse.", "After the No of 2014, only London can allow a new referendum, and it refuses.")),
    (("L'Angleterre se découvre anglaise", "England discovers it is English"), ("Le Brexit et les drapeaux de 2025 expriment une identité longtemps confondue avec la britannique.", "Brexit and the flags of 2025 express an identity long merged with the British one.")),
  ]),
)

CHAPS = [
  chap(("L'Écosse, une nation dans l'Union", "Scotland, a nation within the Union"),
    [sub(C, 0, 0),
     sub(C, 0, 1),
     sub(C, 1, 2)],
    [side(C, 0, 1), side(C, 0, 2), side(C, 1, 0)],
    ("Unie à l'Angleterre en 1707, l'Écosse a gardé son droit et ses écoles ; elle a retrouvé un parlement en 1999.", "Joined to England in 1707, Scotland kept its law and its schools; it regained a parliament in 1999.")),
  chap(("2014 : le non à l'indépendance", "2014: no to independence"),
    [change(sub(C, 2, 1),
      fr=("pourtant, le SNP remporte", "pourtant, le parti indépendantiste d'Alex Salmond, le SNP, remporte"),
      en=("however, the SNP wins", "however, Alex Salmond's pro-independence party, the SNP, wins")),
     sub(C, 3, 1),
     sub(C, 3, 2)],
    [side(C, 2, 0), side(C, 3, 1), side(C, 3, 2)],
    ("Le SNP obtient son référendum, mais la question de la monnaie fait gagner le non, à 55 %.", "The SNP gets its referendum, but the currency question helps No to win, with 55%.")),
  chap(("Une voie légale fermée, une question ouverte", "A legal route closed, a question still open"),
    [sub(C, 4, 1),
     sub(C, 5, 0),
     sub(C, 5, 1)],
    [side(C, 4, 0), side(C, 5, 0), side(C, 5, 1)],
    ("Depuis 2022, un référendum exige l'accord de Londres ; l'opinion écossaise, elle, reste coupée en deux.", "Since 2022 a referendum has required London's consent; Scottish opinion, meanwhile, remains split in two.")),
  chap(("Le pays de Galles, une langue et une blessure", "Wales, a language and a wound"),
    [sub(G, 0, 1),
     sub(G, 1, 0),
     change(sub(G, 2, 1),
      fr=("Après la victoire du Labour en 1997, un second référendum est organisé le 18 septembre.", "Les Gallois avaient refusé l'autonomie en 1979. Après la victoire du Labour, un second référendum est organisé le 18 septembre 1997."),
      en=("After Labour's victory in 1997 a second referendum is held on 18 September.", "The Welsh had rejected self-government in 1979. After Labour's victory a second referendum is held on 18 September 1997."))],
    [side(G, 0, 1), side(G, 1, 2), side(G, 2, 0)],
    ("La vallée noyée de Tryweryn réveille le nationalisme, et l'autonomie passe de justesse en 1997.", "The drowned valley of Tryweryn awakens nationalism, and self-government squeaks through in 1997.")),
  chap(("2026 : Plaid Cymru au pouvoir", "2026: Plaid Cymru in power"),
    [sub(G, 3, 2),
     sub(G, 5, 0),
     sub(G, 5, 2)],
    [side(G, 3, 0), side(G, 3, 1), side(G, 5, 2)],
    ("La langue progresse et les nationalistes gouvernent à Cardiff, mais l'indépendance reste minoritaire.", "The language advances and nationalists govern in Cardiff, but independence remains a minority view.")),
  chap(("L'Angleterre, une identité sans parlement", "England, an identity without a parliament"),
    [sub(A, 0, 0),
     sub(A, 2, 1),
     sub(A, 4, 0)],
    [side(A, 0, 2), side(A, 2, 0), side(A, 4, 2)],
    ("Se dire anglais plutôt que britannique va de pair avec le vote pour le Brexit et la bataille des drapeaux.", "Calling oneself English rather than British goes hand in hand with the Brexit vote and the battle of the flags.")),
]

MOTS = mots((C, [0, 2, 3, 4, 7]), (G, [1, 2]), (A, [0, 1, 6]))
ARTICLE = C.ARTICLE
SOURCES = [C.SOURCES[0], G.SOURCES[0], A.SOURCES[2]]
