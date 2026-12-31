"""Cours complet « La pauvreté et le Welfare State » (fiche 15, Royaume-Uni), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : pauvrete_uk, welfare_uk (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py pauvrete_welfare_uk`.
"""
import pauvrete_uk as P
import welfare_uk as W
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(W.META, fichier="la-pauvrete-et-le-welfare-state", dossier="royaume-uni", fil=("Royaume-Uni", "La pauvreté et le Welfare State"),
  titre=("La pauvreté et le Welfare State · Civilisation anglophone", "Poverty and the welfare state · English-speaking civilisation"),
  og="La pauvreté et le Welfare State",
  desc="Cours complet : Booth, Rowntree, Beveridge, 5 juillet 1948, austérité, Universal Credit, banques alimentaires, crise du coût de la vie et limite des deux enfants, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(W.HERO, h1size=73,
  kick=("Civilisation anglophone · Royaume-Uni · Fiche 15", "Civilisation · United Kingdom · Fiche 15"),
  h1=("La pauvreté et<br>le Welfare State", "Poverty and<br>the welfare state"),
  chapo=("Le pays qui a inventé la mesure de la <strong>pauvreté</strong> a aussi promis de l'abolir : en 1948, l'<strong>État-providence</strong> protège chacun « du berceau à la tombe ». Depuis 2010, l'<strong>austérité</strong>, des salaires trop bas et la crise de 2022 ont rempli les banques alimentaires. Ce cours relie la promesse de Beveridge aux choix de 2026.", "The country that invented the measurement of <strong>poverty</strong> also promised to abolish it: in 1948 the <strong>welfare state</strong> protects everyone “from the cradle to the grave”. Since 2010 <strong>austerity</strong>, low wages and the crisis of 2022 have filled the food banks. This course links Beveridge's promise to the choices of 2026."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Une promesse née de la guerre", "A promise born of war"), ("Le rapport Beveridge de 1942 devient, en 1948, un système d'assurance pour tous.", "The Beveridge report of 1942 becomes, in 1948, a system of insurance for all.")),
    (("Une aide devenue soupçon", "Aid turned into suspicion"), ("Austérité, Universal Credit, sanctions : il faut mériter son aide et l'attendre.", "Austerity, Universal Credit, sanctions: aid must be deserved, and waited for.")),
    (("Travailler et rester pauvre", "Working and staying poor"), ("La plupart des enfants pauvres ont un parent qui travaille, et la crise de 2022 les a frappés d'abord.", "Most poor children have a working parent, and the crisis of 2022 hit them first.")),
  ]),
)

CHAPS = [
  chap(("Mesurer la pauvreté pour la combattre", "Measuring poverty in order to fight it"),
    [sub(P, 0, 0),
     sub(P, 0, 1),
     sub(W, 0, 0)],
    [side(P, 0, 1), side(P, 0, 2), side(W, 0, 0)],
    ("Booth et Rowntree montrent que la pauvreté n'est pas une faute ; en 1942, Beveridge propose de l'abolir.", "Booth and Rowntree show that poverty is not a fault; in 1942 Beveridge proposes to abolish it.")),
  chap(("1948 : l'État-providence", "1948: the welfare state"),
    [sub(W, 0, 1),
     sub(W, 1, 0),
     sub(W, 1, 1)],
    [side(W, 0, 1), side(W, 0, 2), side(W, 1, 0)],
    ("Contre une cotisation, chacun est protégé « du berceau à la tombe » : la vieille loi sur les pauvres disparaît.", "In return for a contribution, everyone is protected “from the cradle to the grave”: the old Poor Law disappears.")),
  chap(("2010 : l'austérité", "2010: austerity"),
    [sub(W, 2, 0),
     sub(W, 2, 1),
     sub(P, 3, 1)],
    [side(W, 2, 0), side(W, 2, 1), side(P, 3, 2)],
    ("Osborne coupe dans les aides et oppose travailleurs et allocataires ; les banques alimentaires se multiplient.", "Osborne cuts benefits and sets workers against claimants; food banks multiply.")),
  chap(("Travailler, demander une aide, attendre", "Working, claiming, waiting"),
    [sub(P, 2, 0),
     sub(W, 3, 0),
     sub(W, 3, 1)],
    [side(P, 2, 0), side(W, 3, 1), side(W, 3, 2)],
    ("Un emploi ne protège plus de la pauvreté, et l'Universal Credit fait attendre cinq semaines le premier versement.", "A job no longer protects from poverty, and Universal Credit makes people wait five weeks for the first payment.")),
  chap(("La crise du coût de la vie", "The cost-of-living crisis"),
    [sub(P, 3, 2),
     sub(P, 4, 0),
     sub(P, 4, 1)],
    [side(P, 3, 0), side(P, 3, 1), side(P, 4, 2)],
    ("En 2020 Rashford fait plier l'État ; en 2022, l'énergie et l'inflation obligent à choisir entre se chauffer et manger.", "In 2020 Rashford makes the state back down; in 2022 energy and inflation force a choice between heating and eating.")),
  chap(("2026 : aider plus, avec quel argent ?", "2026: helping more, with what money?"),
    [change(sub(P, 5, 0),
      fr=("la fin de la limite des deux enfants, qu'il", "la fin de la limite des deux enfants, cette règle de 2017 qui privait d'aide à partir du troisième, qu'il"),
      en=("the end of the two-child limit, which it", "the end of the two-child limit, a 2017 rule that denied aid from the third child on, which it")),
     change(sub(W, 4, 1),
      fr=("Plus de cent vingt députés travaillistes signent un amendement de Meg Hillier contre le projet.", "En 2025, le gouvernement veut durcir l'accès au PIP, l'aide aux personnes handicapées. Plus de cent vingt députés travaillistes signent un amendement contre le projet."),
      en=("More than a hundred and twenty Labour MPs sign an amendment by Meg Hillier against the bill.", "In 2025 the government wants to tighten access to PIP, the disability benefit. More than a hundred and twenty Labour MPs sign an amendment against the bill.")),
     sub(W, 5, 1)],
    [side(P, 5, 2), side(W, 4, 0), side(W, 5, 1)],
    ("La limite des deux enfants tombe, les députés sauvent les aides au handicap, et les retraités restent protégés.", "The two-child limit goes, MPs save disability benefits, and pensioners remain protected.")),
]

MOTS = mots((P, [0, 1, 2, 4, 9]), (W, [0, 1, 3, 5, 9]))
ARTICLE = W.ARTICLE
SOURCES = [P.SOURCES[0], P.SOURCES[1], W.SOURCES[2]]
