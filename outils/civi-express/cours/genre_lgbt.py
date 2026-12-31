"""Cours complet « Le genre et les droits LGBTQ+ » (fiche 14, États-Unis), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : genre, lgbt (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py genre_lgbt`.
"""
import genre as N
import lgbt as U
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(N.META, fichier="le-genre-et-les-droits-lgbtq", dossier="etats-unis", fil=("États-Unis", "Le genre et les droits LGBTQ+"),
  titre=("Le genre et les droits LGBTQ+ · Civilisation anglophone", "Gender and LGBTQ+ rights · English-speaking civilisation"),
  og="Le genre et les droits LGBTQ+",
  desc="Cours complet : Friedan, Title IX, écart de salaire, #MeToo, Stonewall, ACT UP, mariage, liberté religieuse et droits des personnes trans, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(N.HERO, h1size=73,
  kick=("Civilisation anglophone · États-Unis · Fiche 14", "Civilisation · United States · Fiche 14"),
  h1=("Le genre et<br>les droits LGBTQ+", "Gender and<br>LGBTQ+ rights"),
  chapo=("En soixante ans, les <strong>femmes</strong> puis les personnes <strong>LGBTQ+</strong> ont fait entrer l'égalité dans la loi américaine. Mais l'écart de salaire demeure, aucune femme n'a été élue présidente, et depuis 2025 l'État fédéral retire des droits aux personnes trans. Ce cours suit ces deux combats, leurs victoires et leurs reculs.", "In sixty years, <strong>women</strong> and then <strong>LGBTQ+</strong> people have brought equality into American law. But the pay gap remains, no woman has been elected president, and since 2025 the federal government has been withdrawing rights from trans people. This course follows these two struggles, their victories and their setbacks."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("L'égalité dans la loi, pas dans les faits", "Equality in law, not in practice"), ("Depuis 1963, payer moins une femme est interdit ; la maternité creuse pourtant l'écart.", "Paying a woman less has been illegal since 1963; motherhood still widens the gap.")),
    (("De la honte à la fierté", "From shame to pride"), ("Stonewall et la lutte contre le sida rendent visible une communauté longtemps cachée.", "Stonewall and the fight against AIDS make visible a community long hidden.")),
    (("Des droits à nouveau disputés", "Rights disputed once more"), ("Liberté religieuse, sport, soins : la bataille se déplace vers les personnes trans.", "Religious freedom, sport, care: the battle shifts to trans people.")),
  ]),
)

CHAPS = [
  chap(("Les femmes entrent dans la loi", "Women enter the law"),
    [sub(N, 0, 0),
     sub(N, 0, 1),
     sub(N, 1, 0)],
    [side(N, 0, 2), side(N, 1, 1), side(N, 1, 2)],
    ("De Friedan au Title IX, le féminisme des années 1960 et 1970 fait inscrire l'égalité dans la loi.", "From Friedan to Title IX, the feminism of the 1960s and 1970s gets equality written into law.")),
  chap(("L'écart de salaire naît avec le premier enfant", "The pay gap is born with the first child"),
    [sub(N, 2, 0),
     sub(N, 2, 1),
     sub(N, 3, 0)],
    [side(N, 2, 0), side(N, 2, 2), side(N, 3, 2)],
    ("Payer moins une femme est interdit depuis 1963, mais l'écart demeure : la maternité freine les carrières.", "Paying a woman less has been illegal since 1963, but the gap remains: motherhood slows careers.")),
  chap(("#MeToo et le plafond de verre", "#MeToo and the glass ceiling"),
    [change(sub(N, 4, 1),
      fr=("Il faut attendre 2017 pour que le silence cède. Le 5 octobre, le <em>New York Times</em> publie ses accusations", "Sur le harcèlement sexuel, il faut attendre 2017 pour que le silence cède. Le 5 octobre, le <em>New York Times</em> publie des accusations"),
      en=("It takes until 2017 for the silence to break. On 5 October the <em>New York Times</em> publishes its accusations", "On sexual harassment, it takes until 2017 for the silence to break. On 5 October the <em>New York Times</em> publishes accusations")),
     sub(N, 4, 2),
     change(sub(N, 5, 2),
      fr=("tente à son tour de franchir ce plafond, dans", "tente, après Hillary Clinton en 2016, de devenir la première présidente, dans"),
      en=("tries in turn to break this ceiling, in", "tries, after Hillary Clinton in 2016, to become the first woman president, in"))],
    [side(N, 4, 2), side(N, 4, 3), side(N, 5, 1)],
    ("Le harcèlement est devenu une question publique, mais la justice suit mal et aucune femme n'a encore été élue présidente.", "Harassment has become a public issue, but the courts follow slowly and no woman has yet been elected president.")),
  chap(("Les gays et les lesbiennes se montrent pour être reconnus", "Gay men and lesbians step out to be recognised"),
    [sub(U, 0, 0),
     sub(U, 0, 1),
     sub(U, 1, 0)],
    [side(U, 0, 0), side(U, 0, 2), side(U, 1, 0)],
    ("Stonewall, puis la lutte contre le sida, font d'une communauté cachée un mouvement politique.", "Stonewall, then the fight against AIDS, turn a hidden community into a political movement.")),
  chap(("L'égalité devant la loi, contre la liberté de religion ?", "Equality before the law, against religious freedom?"),
    [sub(U, 2, 1),
     sub(U, 2, 2),
     sub(U, 3, 1)],
    [side(U, 2, 0), side(U, 3, 1), side(U, 3, 3)],
    ("L'opinion bascule et le mariage est protégé, mais la Cour suprême donne souvent raison aux croyants qui refusent.", "Opinion shifts and marriage is protected, but the Supreme Court often sides with believers who object.")),
  chap(("Les personnes trans, nouveau front", "Trans people, the new front"),
    [sub(U, 4, 0),
     sub(U, 4, 1),
     change(sub(U, 5, 0),
      fr=("ce que Bostock avait protégé au travail", "ce que la Cour suprême avait protégé au travail en 2020"),
      en=("what Bostock had protected", "what the Supreme Court had protected in 2020"))],
    [side(U, 4, 0), side(U, 4, 2), side(U, 5, 0)],
    ("Soins, sport, papiers d'identité : depuis 2025, l'État fédéral ne reconnaît plus que deux sexes.", "Care, sport, identity papers: since 2025 the federal government has recognised only two sexes.")),
]

MOTS = mots((N, [0, 2, 3, 7, 8]), (U, [0, 3, 5, 7, 9]))
ARTICLE = N.ARTICLE
SOURCES = [N.SOURCES[0], U.SOURCES[1], U.SOURCES[2]]
