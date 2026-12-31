"""Cours complet « La « Global Britain » et la Special Relationship » (fiche 10, Royaume-Uni), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : globalbritain_uk, special_uk (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py global_special_uk`.
"""
import globalbritain_uk as G
import special_uk as S
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(G.META, fichier="la-global-britain-et-la-special-relationship", dossier="royaume-uni", fil=("Royaume-Uni", "Global Britain et Special Relationship"),
  titre=("La « Global Britain » et la Special Relationship · Civilisation anglophone", "“Global Britain” and the Special Relationship · English-speaking civilisation"),
  og="La « Global Britain » et la Special Relationship",
  desc="Cours complet : trois cercles de Churchill, Fulton, Trident, Blair et Bush, Global Britain, AUKUS, CPTPP, accord avec l'Inde, Ukraine et relation avec Trump, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(G.HERO, h1size=52,
  kick=("Civilisation anglophone · Royaume-Uni · Fiche 10", "Civilisation · United Kingdom · Fiche 10"),
  h1=("La « Global Britain » et<br>la Special Relationship", "“Global Britain” and<br>the Special Relationship"),
  chapo=("Quelle place pour un pays qui a perdu son Empire, puis quitté l'Europe ? Londres a deux réponses : la <strong>Special Relationship</strong> avec les États-Unis, née de la guerre, et la « <strong>Global Britain</strong> », promesse d'après-Brexit. Ce cours montre les limites des deux, au moment où Trump rend l'allié américain moins sûr.", "What place is there for a country that lost its Empire, then left Europe? London has two answers: the <strong>Special Relationship</strong> with the United States, born of war, and “<strong>Global Britain</strong>”, the post-Brexit promise. This course shows the limits of both, at a time when Trump makes the American ally less reliable."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Un allié fidèle, mais dépendant", "A loyal but dependent ally"), ("Renseignement partagé et missiles américains : l'alliance est solide et inégale.", "Shared intelligence and American missiles: the alliance is solid and unequal.")),
    (("Un rôle mondial surtout annoncé", "A global role mostly announced"), ("AUKUS et des accords commerciaux, mais des gains minces hors d'Europe.", "AUKUS and trade deals, but thin gains outside Europe.")),
    (("Le retour vers l'Europe", "The way back to Europe"), ("L'Ukraine et les tensions avec Trump rapprochent Londres de ses voisins.", "Ukraine and tensions with Trump bring London closer to its neighbours.")),
  ]),
)

CHAPS = [
  chap(("Après l'Empire, un rôle à trouver", "After the Empire, a role to find"),
    [sub(G, 0, 0),
     sub(S, 0, 1),
     sub(S, 0, 2)],
    [side(G, 0, 0), side(G, 0, 1), side(S, 0, 2)],
    ("Puissance moyenne, Londres mise sur son lien avec Washington, né de la guerre et du renseignement partagé.", "A middling power, London bets on its link with Washington, born of war and shared intelligence.")),
  chap(("La Special Relationship, une alliance inégale", "The Special Relationship, an unequal alliance"),
    [sub(S, 1, 0),
     sub(S, 1, 1),
     sub(S, 2, 1)],
    [side(S, 1, 1), side(S, 1, 2), side(S, 2, 0)],
    ("La bombe britannique dépend de missiles américains, et Blair suit Bush en Irak au prix de sa popularité.", "The British bomb depends on American missiles, and Blair follows Bush into Iraq at the cost of his popularity.")),
  chap(("« Global Britain » : regarder vers l'Asie", "“Global Britain”: looking to Asia"),
    [titre(sub(G, 1, 0), ("2017 : Theresa May promet une « Global Britain »", "2017: Theresa May promises a “Global Britain”")),
     sub(G, 1, 1),
     sub(G, 2, 0)],
    [side(G, 1, 1), side(G, 1, 2), side(G, 2, 0)],
    ("Après le Brexit, Londres promet un rôle mondial : une revue stratégique, un porte-avions, puis AUKUS.", "After Brexit, London promises a global role: a strategic review, an aircraft carrier, then AUKUS.")),
  chap(("Commercer seul : des gains minces", "Trading alone: thin gains"),
    [change(sub(S, 3, 1),
      fr=("David Cameron, Obama déclare", "David Cameron, le président Barack Obama déclare"),
      en=("David Cameron, Obama declares", "David Cameron, President Barack Obama declares")),
     sub(G, 4, 1),
     sub(G, 4, 2)],
    [side(S, 3, 1), side(S, 3, 2), side(G, 4, 0)],
    ("L'Inde et le CPTPP rapportent peu, et Obama l'avait dit : hors de l'Union, on passe « au bout de la file ».", "India and the CPTPP bring in little, and Obama had said it: outside the Union, you go to “the back of the queue”.")),
  chap(("L'Ukraine ramène Londres en Europe", "Ukraine brings London back to Europe"),
    [sub(G, 3, 0),
     sub(G, 3, 2),
     sub(G, 5, 0)],
    [side(G, 3, 0), side(G, 5, 1)],
    ("Le soutien à Kyiv refait de Londres un pilier de la sécurité européenne, mais l'aide au développement en paie le prix.", "Support for Kyiv makes London a pillar of European security again, but development aid pays the price.")),
  chap(("Face à Trump, une relation sous tension", "Facing Trump, a relationship under strain"),
    [sub(S, 4, 1),
     sub(S, 4, 2),
     sub(S, 5, 2)],
    [side(S, 4, 0), side(S, 4, 2), side(S, 5, 0)],
    ("Un accord commercial limité, des bases ouvertes à moitié pour l'Iran : Burnham doit choisir entre Bruxelles et Washington.", "A limited trade deal, bases half open for Iran: Burnham has to choose between Brussels and Washington.")),
]

MOTS = mots((G, [1, 3, 4, 7, 9]), (S, [0, 2, 3, 6, 8]))
ARTICLE = S.ARTICLE
SOURCES = [G.SOURCES[0], S.SOURCES[0], S.SOURCES[2]]
