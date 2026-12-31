"""Cours complet « Les inégalités de genre et les droits trans » (fiche 13, Royaume-Uni), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : egalite_uk, trans_uk (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py genre_trans_uk`.
"""
import egalite_uk as F
import trans_uk as T
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(F.META, fichier="les-inegalites-de-genre-et-les-droits-trans", dossier="royaume-uni", fil=("Royaume-Uni", "Inégalités de genre et droits trans"),
  titre=("Les inégalités de genre et les droits trans · Civilisation anglophone", "Gender inequality and trans rights · English-speaking civilisation"),
  og="Les inégalités de genre et les droits trans",
  desc="Cours complet : suffragettes, Dagenham, écart de salaire, Sarah Everard, Section 28, loi de 2004, réforme écossaise, rapport Cass et arrêt de 2025, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(F.HERO, h1size=54,
  kick=("Civilisation anglophone · Royaume-Uni · Fiche 13", "Civilisation · United Kingdom · Fiche 13"),
  h1=("Les inégalités de genre<br>et les droits trans", "Gender inequality<br>and trans rights"),
  chapo=("Des <strong>suffragettes</strong> à la première chancelière de l'Échiquier, les femmes ont conquis le vote, la loi et le pouvoir ; restent un écart de salaire et des violences. Depuis 2018, un autre débat divise le pays : les <strong>droits des personnes trans</strong>, que la Cour suprême a tranché en partie en 2025. Ce cours suit ces deux combats.", "From the <strong>suffragettes</strong> to the first woman Chancellor of the Exchequer, women have won the vote, the law and power; a pay gap and violence remain. Since 2018 another debate has divided the country: <strong>trans rights</strong>, which the Supreme Court partly settled in 2025. This course follows these two struggles."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Des droits conquis par la lutte", "Rights won through struggle"), ("Grèves de la faim, puis grève de Dagenham : le vote et l'égalité de salaire ont été arrachés.", "Hunger strikes, then the Dagenham strike: the vote and equal pay were wrested.")),
    (("Une égalité encore incomplète", "Equality still incomplete"), ("Maternité, temps partiel, violences : la loi avance plus vite que les faits.", "Motherhood, part-time work, violence: the law moves faster than the facts.")),
    (("Le sexe et le genre devant les juges", "Sex and gender before the judges"), ("Londres bloque l'Écosse, puis la Cour suprême retient le sexe biologique.", "London blocks Scotland, then the Supreme Court settles on biological sex.")),
  ]),
)

CHAPS = [
  chap(("Du vote à l'égalité de salaire", "From the vote to equal pay"),
    [change(sub(F, 0, 1),
      fr=("Les suffragettes brisent des vitrines", "À partir de 1903, les suffragettes d'Emmeline Pankhurst réclament le vote par l'action directe. Elles brisent des vitrines"),
      en=("The suffragettes break shop windows", "From 1903, Emmeline Pankhurst's suffragettes demand the vote through direct action. They break shop windows")),
     sub(F, 0, 2),
     plus(sub(F, 1, 0), "La ministre Barbara Castle les reçoit, puis fait voter la loi de 1970 sur l'égalité des salaires.", "The minister Barbara Castle receives them, then has the 1970 Equal Pay Act passed.")],
    [side(F, 0, 0), side(F, 0, 1), side(F, 1, 0)],
    ("Les suffragettes obtiennent le vote en 1918 et 1928 ; les couturières de Dagenham ouvrent la voie à la loi de 1970.", "The suffragettes win the vote in 1918 and 1928; the Dagenham sewing machinists open the way to the 1970 law.")),
  chap(("Un écart de salaire qui ne se ferme pas", "A pay gap that does not close"),
    [sub(F, 2, 0),
     sub(F, 2, 1),
     sub(F, 3, 0)],
    [side(F, 2, 0), side(F, 3, 0), side(F, 3, 1)],
    ("La loi oblige les entreprises à publier leurs écarts, mais la maternité continue de freiner les carrières.", "The law forces companies to publish their gaps, but motherhood keeps slowing careers.")),
  chap(("Violences et pouvoir", "Violence and power"),
    [sub(F, 4, 0),
     sub(F, 4, 2),
     sub(F, 5, 2)],
    [side(F, 4, 2), side(F, 5, 0), side(F, 5, 1)],
    ("La mort de Sarah Everard a mis la police en cause ; au sommet, des femmes gouvernent depuis Thatcher.", "The death of Sarah Everard put the police in the dock; at the top, women have governed since Thatcher.")),
  chap(("De la Section 28 à la loi de 2004", "From Section 28 to the 2004 law"),
    [sub(T, 0, 1),
     sub(T, 1, 1),
     sub(T, 1, 2)],
    [side(T, 0, 0), side(T, 0, 1), side(T, 1, 0)],
    ("Londres interdit en 1988 de « promouvoir » l'homosexualité ; seize ans plus tard, il reconnaît le changement de genre.", "In 1988 London bans the “promotion” of homosexuality; sixteen years later it recognises a change of gender.")),
  chap(("L'Écosse, les mineurs : le débat s'enflamme", "Scotland, minors: the debate catches fire"),
    [change(sub(T, 2, 1),
      fr=("adopte sa propre réforme le", "adopte sa propre réforme du changement de genre le"),
      en=("adopts its own reform on", "adopts its own gender recognition reform on")),
     sub(T, 2, 2),
     change(sub(T, 3, 1),
      fr=("Le service du Tavistock ferme en mars 2024 : il est remplacé", "Le Tavistock, seul service spécialisé pour les mineurs en Angleterre, ferme en mars 2024 : il est remplacé"),
      en=("The Tavistock service closes in March 2024", "The Tavistock, England's only specialised service for minors, closes in March 2024"))],
    [side(T, 2, 0), side(T, 2, 2), side(T, 3, 2)],
    ("Londres bloque la réforme écossaise en 2023, et le rapport Cass freine les traitements des mineurs en 2024.", "London blocks the Scottish reform in 2023, and the Cass report slows treatment for minors in 2024.")),
  chap(("2025 : la Cour suprême tranche, le débat continue", "2025: the Supreme Court rules, the debate goes on"),
    [sub(T, 4, 1),
     sub(T, 4, 2),
     sub(T, 5, 1)],
    [side(T, 4, 0), side(T, 4, 1), side(T, 5, 0)],
    ("Pour la loi sur l'égalité, « femme » désigne le sexe biologique ; reste à savoir comment l'appliquer.", "In equality law, “woman” means biological sex; how to apply this remains to be settled.")),
]

MOTS = mots((F, [0, 2, 3, 5, 7]), (T, [0, 2, 3, 6, 8]))
ARTICLE = T.ARTICLE
SOURCES = [F.SOURCES[0], F.SOURCES[2], T.SOURCES[1]]
