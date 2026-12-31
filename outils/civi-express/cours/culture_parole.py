"""Cours complet « La guerre culturelle et la liberté d'expression » (fiche 19, États-Unis), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : guerreculturelle, liberteexpression (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py culture_parole`.
"""
import guerreculturelle as X
import liberteexpression as Y
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(X.META, fichier="la-guerre-culturelle-et-la-liberte-d-expression", dossier="etats-unis", fil=("États-Unis", "Guerre culturelle et liberté d'expression"),
  titre=("La guerre culturelle et la liberté d'expression · Civilisation anglophone", "The culture war and free speech · English-speaking civilisation"),
  og="La guerre culturelle et la liberté d'expression",
  desc="Cours complet : guerre culturelle, « woke », projet 1619, livres retirés, Bud Light, Smithsonian, Premier amendement, Pentagon Papers, Kimmel et campus, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(X.HERO, h1size=48,
  kick=("Civilisation anglophone · États-Unis · Fiche 19", "Civilisation · United States · Fiche 19"),
  h1=("La guerre culturelle<br>et la liberté d'expression", "The culture war<br>and free speech"),
  chapo=("« Woke », livres retirés, drapeau brûlé, humoriste suspendu : aux États-Unis, on se bat pour des <strong>valeurs</strong> et pour le droit de les dire. La <strong>guerre culturelle</strong> oppose deux récits du pays ; le <strong>Premier amendement</strong> protège presque toute parole, sauf quand la pression du pouvoir suffit à faire taire.", "“Woke”, removed books, a burnt flag, a suspended comedian: in the United States people fight over <strong>values</strong> and over the right to voice them. The <strong>culture war</strong> sets two stories of the country against each other; the <strong>First Amendment</strong> protects almost all speech, except when pressure from power is enough to silence."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Une bataille de récits", "A battle of stories"), ("École, livres, entreprises, musées : chaque lieu devient un front entre deux visions de l'Amérique.", "Schools, books, companies, museums: every place becomes a front between two visions of America.")),
    (("Une parole presque sans limite", "Speech almost without limits"), ("Le Premier amendement protège même la haine et le drapeau brûlé, mais seulement contre l'État.", "The First Amendment protects even hate and flag burning, but only against the state.")),
    (("Faire taire autrement", "Silencing in other ways"), ("Boycotts, menaces du régulateur, arrestations d'étudiants : la pression remplace la censure.", "Boycotts, threats from the regulator, arrests of students: pressure replaces censorship.")),
  ]),
)

CHAPS = [
  chap(("Une guerre de valeurs", "A war of values"),
    [sub(X, 0, 0),
     sub(X, 0, 1),
     sub(X, 2, 0)],
    [side(X, 0, 0), side(X, 0, 1), side(X, 2, 2)],
    ("Depuis 1992, on parle de « guerre culturelle » : on se bat pour des valeurs et des mots, comme « woke ».", "Since 1992 people have spoken of a “culture war”: a fight over values and words, such as “woke”.")),
  chap(("L'école et les livres en première ligne", "Schools and books on the front line"),
    [sub(X, 1, 1),
     sub(X, 1, 2),
     change(sub(X, 3, 1),
      fr=("Ces groupes font retirer", "Des groupes de parents, comme Moms for Liberty, font retirer"),
      en=("These groups have books on race or sexuality removed", "Parents' groups such as Moms for Liberty have books on race or sexuality removed"))],
    [side(X, 1, 1), side(X, 3, 0), side(X, 3, 2)],
    ("Faut-il raconter l'Amérique depuis 1776 ou depuis 1619 ? Des États limitent les cours, et les retraits de livres battent des records.", "Should America be told from 1776 or from 1619? States restrict lessons, and book removals break records.")),
  chap(("Les entreprises et les musées reculent", "Companies and museums back down"),
    [sub(X, 4, 0),
     sub(X, 4, 1),
     plus(sub(X, 5, 1), "La question dépasse les musées : elle porte sur le récit que le pays fait de lui-même.", "The question goes beyond museums: it is about the story the country tells about itself.")],
    [side(X, 4, 0), side(X, 4, 1), side(X, 5, 1)],
    ("Sous la pression des boycotts puis du pouvoir, les entreprises effacent la diversité et les musées sont contrôlés.", "Under pressure from boycotts, then from the government, companies erase diversity and museums are reviewed.")),
  chap(("Le Premier amendement : un droit presque sans limite", "The First Amendment: a right almost without limits"),
    [sub(Y, 0, 0),
     sub(Y, 1, 0),
     sub(Y, 3, 1)],
    [side(Y, 0, 2), side(Y, 1, 1), side(Y, 3, 0)],
    ("Il protège contre l'État, même le discours de haine, même le drapeau brûlé : seul l'appel à une violence immédiate est puni.", "It protects against the state, even hate speech, even flag burning: only incitement to imminent violence is punished.")),
  chap(("Faire taire sans censurer : la pression du pouvoir", "Silencing without censoring: pressure from power"),
    [sub(Y, 2, 0),
     sub(Y, 4, 0),
     sub(Y, 4, 1)],
    [side(Y, 2, 1), side(Y, 2, 2), side(Y, 4, 0)],
    ("La presse ne peut pas être censurée à l'avance ; le pouvoir agit autrement, en menaçant les chaînes et les entreprises.", "The press cannot be censored in advance; power works differently, by threatening networks and companies.")),
  chap(("Les campus, là où les deux batailles se rejoignent", "Campuses, where the two battles meet"),
    [sub(Y, 5, 0),
     sub(Y, 5, 1),
     sub(Y, 5, 2)],
    [side(Y, 5, 0), side(Y, 5, 1), side(Y, 5, 2)],
    ("Des étudiants veulent faire taire des orateurs, et l'État arrête des étudiants étrangers pour leurs opinions.", "Students want to silence speakers, and the state arrests foreign students for their opinions.")),
]

MOTS = mots((X, [0, 1, 3, 5, 7]), (Y, [0, 1, 2, 6, 9]))
ARTICLE = X.ARTICLE
SOURCES = [X.SOURCES[0], Y.SOURCES[1], Y.SOURCES[0]]
