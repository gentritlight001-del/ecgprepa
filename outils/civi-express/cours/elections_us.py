"""Cours complet « Les élections américaines » (fiche 08, États-Unis), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : election, argent, vote (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py elections_us`.
"""
import election as L
import argent as A
import vote as V
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(L.META, fichier="les-elections-americaines", dossier="etats-unis", fil=("États-Unis", "Les élections américaines"),
  titre=("Les élections américaines · Civilisation anglophone", "American elections · English-speaking civilisation"),
  og="Les élections américaines",
  desc="Cours complet : primaires, collège électoral, États pivots, 6 janvier 2021, super PACs, lobbying, Voting Rights Act et gerrymandering, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(L.HERO, h1size=76,
  kick=("Civilisation anglophone · États-Unis · Fiche 08", "Civilisation · United States · Fiche 08"),
  h1=("Les élections<br>américaines", "American<br>elections"),
  chapo=("Aux États-Unis, on peut devenir président avec moins de voix que son rival, dépenser sans limite pour un candidat et redessiner les circonscriptions à son avantage. Primaires, <strong>collège électoral</strong>, <strong>argent</strong>, <strong>droit de vote</strong> : ce cours explique les règles du jeu, et pourquoi elles sont contestées.", "In the United States you can become president with fewer votes than your rival, spend without limit on a candidate and redraw districts to your own advantage. Primaries, the <strong>Electoral College</strong>, <strong>money</strong>, <strong>voting rights</strong>: this course explains the rules of the game, and why they are contested."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Une élection État par État", "An election state by state"), ("Le collège électoral donne tout le poids à quelques États pivots et peut contredire le vote populaire.", "The Electoral College gives all the weight to a few swing states and can contradict the popular vote.")),
    (("L'argent est une parole protégée", "Money is protected speech"), ("Depuis 1976, et surtout 2010, la Cour suprême laisse dépenser sans plafond pour une campagne.", "Since 1976, and above all 2010, the Supreme Court has let people spend without a cap on campaigns.")),
    (("Des règles devenues des armes", "Rules turned into weapons"), ("Listes, cartes, certification : chaque camp cherche à gagner par les règles autant que par les idées.", "Voter rolls, maps, certification: each camp seeks to win through the rules as much as through ideas.")),
  ]),
)

CHAPS = [
  chap(("Les primaires : choisir avant de voter", "The primaries: choosing before voting"),
    [sub(L, 2, 0),
     sub(L, 2, 1),
     sub(L, 2, 2)],
    [side(L, 2, 0), side(L, 2, 1), side(L, 2, 2), side(L, 2, 3)],
    ("Les électeurs des primaires choisissent les candidats, et le scrutin ne laisse de place qu'à deux partis.", "Primary voters choose the candidates, and the voting system leaves room for only two parties.")),
  chap(("Le collège électoral : tout se joue dans quelques États", "The Electoral College: it all comes down to a few states"),
    [sub(L, 0, 0),
     sub(L, 0, 1),
     change(sub(L, 1, 1),
      fr=("Il reste alors quelques États <strong>incertains</strong>, que l'on appelle les États pivots.", "Presque partout, le vainqueur d'un État prend tous ses grands électeurs, et beaucoup d'États votent toujours pour le même camp. Restent quelques États <strong>incertains</strong>, les États pivots."),
      en=("A few <strong>uncertain</strong> states remain, called swing states.", "Almost everywhere the winner of a state takes all its electors, and many states always vote for the same camp. A few <strong>uncertain</strong> ones remain, the swing states."))],
    [side(L, 0, 0), side(L, 0, 1), side(L, 1, 1)],
    ("Le président est élu par des grands électeurs, État par État : seuls quelques États pivots comptent vraiment.", "The president is chosen by electors, state by state: only a few swing states really matter.")),
  chap(("Un système contesté et fragile", "A contested, fragile system"),
    [sub(L, 3, 0),
     sub(L, 4, 1),
     sub(L, 5, 2)],
    [side(L, 3, 2), side(L, 4, 0), side(L, 5, 2)],
    ("On peut gagner avec moins de voix que son rival, et le 6 janvier 2021 a montré la fragilité de la certification.", "One can win with fewer votes than one's rival, and 6 January 2021 showed how fragile certification is.")),
  chap(("L'argent : dépenser, c'est s'exprimer", "Money: spending is speech"),
    [change(sub(A, 0, 2),
      fr=("attaque la loi : pour lui", "attaque la loi qui, après le Watergate, encadre l'argent des campagnes : pour lui"),
      en=("attacks the law: for him", "attacks the law passed after Watergate to control campaign money: for him")),
     change(sub(A, 1, 1),
      fr=("De cette règle naissent", "De cette règle, élargie en 2010 par l'arrêt <em>Citizens United</em>, naissent"),
      en=("From this rule come", "From this rule, widened in 2010 by the <em>Citizens United</em> ruling, come")),
     sub(A, 2, 0)],
    [side(A, 0, 2), side(A, 1, 0), side(A, 2, 2)],
    ("La Cour suprême protège les dépenses de campagne : les super PACs et les milliardaires financent sans plafond.", "The Supreme Court protects campaign spending: super PACs and billionaires fund campaigns without a cap.")),
  chap(("Lobbying, petits dons et réformes bloquées", "Lobbying, small donations and blocked reforms"),
    [sub(A, 3, 2),
     change(sub(A, 4, 1),
      fr=("Huit ans plus tard, <strong>Bernie Sanders</strong> fait de la méthode un slogan : sa campagne", "En 2016, le sénateur <strong>Bernie Sanders</strong> refuse les gros chèques et fait du petit don un slogan : sa campagne"),
      en=("Eight years later <strong>Bernie Sanders</strong> turns the method into a slogan: his campaign", "In 2016 Senator <strong>Bernie Sanders</strong> turns down big cheques and makes the small gift a slogan: his campaign")),
     sub(A, 5, 1)],
    [side(A, 3, 0), side(A, 4, 1), side(A, 5, 2)],
    ("Les lobbys emploient d'anciens élus et les petits dons ne suffisent pas ; les États qui légifèrent sont arrêtés par les juges.", "Lobbies hire former lawmakers and small donations are not enough; states that legislate are stopped by the courts.")),
  chap(("Le droit de vote et la guerre des cartes", "Voting rights and the war of the maps"),
    [sub(V, 1, 0),
     change(sub(V, 2, 1),
      fr=("Le mot vient d'un homme. En 1812", "Découper les circonscriptions à son avantage a un nom, le <em>gerrymandering</em>. En 1812"),
      en=("The word comes from a man. In 1812", "Drawing districts to one's own advantage has a name, gerrymandering. In 1812")),
     sub(V, 3, 0)],
    [side(V, 1, 1), side(V, 2, 1), side(V, 3, 0)],
    ("Depuis 2013, les États changent leurs règles sans contrôle, et les partis redessinent les circonscriptions à leur avantage.", "Since 2013 states have changed their rules unchecked, and parties redraw districts to their own advantage.")),
]

MOTS = mots((L, [0, 2, 3, 4, 5]), (A, [1, 3, 4]), (V, [3, 8]))
ARTICLE = L.ARTICLE
SOURCES = [L.SOURCES[2], A.SOURCES[0], V.SOURCES[0]]
