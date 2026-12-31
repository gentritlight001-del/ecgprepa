"""Cours complet « Le système politique et les Lords » (fiche 04, Royaume-Uni), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : systeme_uk, lords_uk (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py systeme_lords_uk`.
"""
import systeme_uk as S
import lords_uk as L
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(S.META, fichier="le-systeme-politique-et-les-lords", dossier="royaume-uni", fil=("Royaume-Uni", "Le système politique et les Lords"),
  titre=("Le système politique et les Lords · Civilisation anglophone", "The political system and the Lords · English-speaking civilisation"),
  og="Le système politique et les Lords", photo='images/systeme-westminster.webp',
  desc="Cours complet : Constitution non écrite, souveraineté du Parlement, gouvernement, opposition, arrêt Miller, Chambre des lords, Parliament Act, fin des pairs héréditaires, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(S.HERO, h1size=62,
  kick=("Civilisation anglophone · Royaume-Uni · Fiche 04", "Civilisation · United Kingdom · Fiche 04"),
  h1=("Le système politique<br>et les Lords", "The political system<br>and the Lords"),
  chapo=("Pas de Constitution écrite, un <strong>Parlement souverain</strong>, un Premier ministre que les électeurs ne choisissent pas directement, et une chambre haute que personne n'élit. Le <strong>système de Westminster</strong> repose sur des usages et sur la retenue de chacun. Ce cours explique comment il fonctionne, et pourquoi, en 2026, on parle encore de le réformer.", "No written constitution, a <strong>sovereign Parliament</strong>, a prime minister whom voters do not choose directly, and an upper house that nobody elects. The <strong>Westminster system</strong> rests on custom and on everyone's restraint. This course explains how it works, and why, in 2026, people are still talking about reforming it."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Le Parlement peut tout", "Parliament can do anything"), ("Aucune loi n'est au-dessus de lui, et le gouvernement sort de sa majorité.", "No law stands above it, and the government comes out of its majority.")),
    (("Des freins, plus que des barrières", "Brakes rather than barriers"), ("Opposition, juges et opinion limitent le pouvoir sans pouvoir annuler une loi.", "The opposition, judges and opinion limit power without being able to strike down a law.")),
    (("Les Lords, une anomalie utile", "The Lords, a useful anomaly"), ("Sans électeurs, ils relisent les lois ; personne ne s'accorde sur ce qui les remplacerait.", "Without voters, they revise laws; nobody agrees on what would replace them.")),
  ]),
)

CHAPS = [
  chap(("Une Constitution non écrite, un Parlement souverain", "An unwritten constitution, a sovereign Parliament"),
    [sub(S, 0, 0),
     sub(S, 1, 0),
     sub(S, 1, 1)],
    [side(S, 0, 2), side(S, 1, 0), side(S, 1, 1)],
    ("Pas de texte unique : le Parlement peut faire et défaire n'importe quelle loi, même la plus importante.", "No single text: Parliament can make and unmake any law, even the most important.")),
  chap(("Le gouvernement sort des Communes", "The government comes out of the Commons"),
    [sub(S, 2, 0),
     sub(S, 2, 1),
     sub(S, 2, 2)],
    [side(S, 2, 0), side(S, 2, 1), side(S, 2, 2)],
    ("Les électeurs choisissent des députés ; le chef de la majorité gouverne, et son parti peut le renverser.", "Voters choose MPs; the leader of the majority governs, and their own party can bring them down.")),
  chap(("Des contre-pouvoirs : l'opposition et les juges", "Checks: the opposition and the judges"),
    [sub(S, 3, 0),
     sub(S, 3, 1),
     sub(S, 4, 1)],
    [side(S, 3, 1), side(S, 4, 0), side(S, 4, 1)],
    ("L'opposition est payée pour critiquer, et depuis 2009 la Cour suprême peut arrêter un Premier ministre.", "The opposition is paid to criticise, and since 2009 the Supreme Court can stop a prime minister.")),
  chap(("Les Lords : une chambre sans électeurs", "The Lords: a chamber without voters"),
    [sub(L, 0, 0),
     sub(L, 0, 1),
     sub(L, 0, 2)],
    [side(L, 0, 0), side(L, 0, 1), side(L, 0, 2)],
    ("Nommés à vie, les Lords ont perdu leur droit de veto en 1911, après avoir rejeté le « budget du peuple ».", "Appointed for life, the Lords lost their veto in 1911, after rejecting the “People's Budget”.")),
  chap(("Relire et retarder, sans bloquer", "Revising and delaying, without blocking"),
    [sub(L, 1, 0),
     sub(L, 2, 0),
     sub(L, 2, 2)],
    [side(L, 1, 1), side(L, 2, 0), side(L, 2, 2)],
    ("Les Lords amendent les lois et respectent le programme élu, mais ils peuvent encore faire échouer un texte faute de temps.", "The Lords amend laws and respect the elected manifesto, but they can still make a bill fail for lack of time.")),
  chap(("Faut-il changer les règles ?", "Should the rules change?"),
    [sub(L, 3, 2),
     sub(L, 5, 1),
     change(sub(S, 5, 2),
      fr=("Cette instabilité relance un vieux débat", "Des Premiers ministres qui changent sans élection, un Parlement suspendu : ces crises relancent un vieux débat"),
      en=("This instability revives an old debate", "Prime ministers changing without an election, a suspended Parliament: these crises revive an old debate"))],
    [side(L, 3, 0), side(L, 5, 1), side(S, 5, 0)],
    ("Les derniers pairs héréditaires sont partis en 2026, mais ni la chambre élue ni la Constitution écrite n'arrivent.", "The last hereditary peers left in 2026, but neither an elected chamber nor a written constitution is in sight.")),
]

MOTS = mots((S, [0, 1, 2, 4, 5, 9]), (L, [0, 2, 6, 9]))
ARTICLE = S.ARTICLE
SOURCES = [S.SOURCES[0], S.SOURCES[1], L.SOURCES[0]]
