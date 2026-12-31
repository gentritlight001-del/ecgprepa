"""Cours complet « Le climat et l'énergie » (fiche 25, États-Unis), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : climat, energie (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py climat_energie`.
"""
import climat as C
import energie as E
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(C.META, fichier="le-climat-et-l-energie", dossier="etats-unis", fil=("États-Unis", "Le climat et l'énergie"),
  titre=("Le climat et l'énergie · Civilisation anglophone", "Climate and energy · English-speaking civilisation"),
  og="Le climat et l'énergie",
  desc="Cours complet : choc de 1973, schiste, éolien au Texas, EPA, Kyoto, accord de Paris, Inflation Reduction Act, urgence énergétique et procès climatiques, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(C.HERO, h1size=76,
  kick=("Civilisation anglophone · États-Unis · Fiche 25", "Civilisation · United States · Fiche 25"),
  h1=("Le climat<br>et l'énergie", "Climate<br>and energy"),
  chapo=("Premier producteur de <strong>pétrole</strong> et premier émetteur de l'histoire, les États-Unis ont pourtant créé, dès 1970, une puissante agence de l'environnement. Depuis, le <strong>climat</strong> est devenu un marqueur politique, et la parole du pays change à chaque président. Ce cours relie les deux sujets : une énergie bon marché, et le prix qu'elle fait payer.", "The top <strong>oil</strong> producer and the largest emitter in history, the United States nevertheless created a powerful environment agency as early as 1970. Since then the <strong>climate</strong> has become a political marker, and the country's word changes with every president. This course links the two subjects: cheap energy, and the price it exacts."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Un mode de vie énergivore", "An energy-hungry way of life"), ("Depuis le choc de 1973, l'indépendance énergétique est une obsession ; le schiste l'a rendue possible.", "Since the 1973 shock, energy independence has been an obsession; shale made it possible.")),
    (("Le climat, affaire de camp", "The climate, a partisan matter"), ("Kyoto, Paris, EPA : ce qu'un président fait, le suivant le défait.", "Kyoto, Paris, the EPA: what one president does, the next undoes.")),
    (("Le marché plutôt que la contrainte", "The market rather than constraint"), ("Des subventions et du vent au Texas, mais ni loi climat ni taxe carbone.", "Subsidies and wind in Texas, but neither a climate law nor a carbon tax.")),
  ]),
)

CHAPS = [
  chap(("Un pays bâti sur l'énergie bon marché", "A country built on cheap energy"),
    [sub(E, 0, 1),
     sub(E, 1, 0),
     sub(E, 1, 2)],
    [side(E, 0, 2), side(E, 1, 0), side(E, 1, 1)],
    ("Voiture, banlieue, climatisation : le mode de vie repose sur une énergie abondante, que le choc de 1973 rend précieuse.", "Cars, suburbs, air conditioning: the way of life rests on abundant energy, which the 1973 shock makes precious.")),
  chap(("L'écologie, d'un consensus à un clivage", "The environment, from consensus to divide"),
    [sub(C, 0, 0),
     sub(C, 0, 1),
     change(sub(C, 3, 1),
      fr=("Depuis, le fossé n'a cessé de se creuser.", "Le consensus de 1970 n'a pas duré : depuis les années 1990, le fossé n'a cessé de se creuser."),
      en=("Since then the gap has kept widening.", "The consensus of 1970 did not last: since the 1990s the gap has kept widening."))],
    [side(C, 0, 1), side(C, 0, 2), side(C, 3, 0)],
    ("En 1970, un président républicain crée l'agence de l'environnement ; aujourd'hui, le climat sépare les deux camps.", "In 1970 a Republican president creates the environment agency; today the climate divides the two camps.")),
  chap(("Une parole climatique qui change à chaque président", "A climate word that changes with every president"),
    [sub(C, 1, 0),
     sub(C, 1, 1),
     sub(C, 1, 2)],
    [side(C, 1, 0), side(C, 1, 1), side(C, 1, 2)],
    ("Kyoto jamais ratifié, Paris signé, quitté, rejoint, quitté encore : le monde ne peut plus compter sur Washington.", "Kyoto never ratified, Paris signed, left, rejoined, left again: the world can no longer rely on Washington.")),
  chap(("Pas de loi climat, des subventions et des procès", "No climate law, but subsidies and lawsuits"),
    [sub(C, 2, 0),
     change(sub(C, 2, 2),
      fr=("le constat de danger de 2009.", "le « constat de danger » de 2009, qui l'obligeait à limiter les gaz à effet de serre."),
      en=("the 2009 endangerment finding.", "the 2009 “endangerment finding”, which obliged it to limit greenhouse gases.")),
     sub(C, 4, 1)],
    [side(C, 2, 0), side(C, 2, 2), side(C, 4, 2)],
    ("Faute de loi, tout se joue dans les agences et les tribunaux ; l'IRA a préféré l'aide à la taxe.", "Without a law, everything is decided in agencies and courts; the IRA preferred subsidies to a tax.")),
  chap(("Première puissance pétrolière, et championne de l'éolien", "Top oil power, and wind champion"),
    [sub(E, 2, 1),
     change(sub(E, 3, 1),
      fr=("Le Texas illustre ce paradoxe. Cet État", "Le pétrole n'empêche pas le vent : le Texas en est la preuve. Cet État"),
      en=("Texas illustrates this paradox. This", "Oil does not rule out wind: Texas is the proof. This")),
     sub(E, 4, 0)],
    [side(E, 3, 0), side(E, 4, 1), side(E, 4, 2)],
    ("Le schiste a fait des États-Unis le premier producteur, tandis que le Texas mise sur le vent et que l'IA réclame de l'électricité.", "Shale made the United States the top producer, while Texas bets on wind and AI demands electricity.")),
  chap(("L'énergie et le climat au cœur de la politique", "Energy and climate at the heart of politics"),
    [sub(E, 5, 0),
     sub(E, 5, 2),
     sub(C, 5, 2)],
    [side(E, 5, 1), side(C, 5, 0), side(C, 5, 2)],
    ("« Urgence énergétique », prix à la pompe, procès contre les pétroliers : la facture se règle dans les urnes et au tribunal.", "“Energy emergency”, prices at the pump, lawsuits against oil firms: the bill is settled at the polls and in court.")),
]

MOTS = mots((C, [0, 1, 3, 4, 5]), (E, [0, 1, 4, 7, 9]))
ARTICLE = C.ARTICLE
SOURCES = [C.SOURCES[0], C.SOURCES[1], E.SOURCES[0]]
