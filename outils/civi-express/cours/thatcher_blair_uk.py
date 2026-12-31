"""Cours complet « Thatcher et New Labour » (fiche 03, Royaume-Uni), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : thatcher, newlabour (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py thatcher_blair_uk`.
"""
import thatcher as T
import newlabour as B
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(T.META, fichier="thatcher-et-new-labour", dossier="royaume-uni", fil=("Royaume-Uni", "Thatcher et New Labour"),
  titre=("Thatcher et New Labour · Civilisation anglophone", "Thatcher and New Labour · English-speaking civilisation"),
  og="Thatcher et New Labour",
  desc="Cours complet : hiver du mécontentement, monétarisme, grève des mineurs, privatisations, Malouines, poll tax, troisième voie, salaire minimum, Irak et crise de 2008, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(T.HERO, h1size=76,
  kick=("Civilisation anglophone · Royaume-Uni · Fiche 03", "Civilisation · United Kingdom · Fiche 03"),
  h1=("Thatcher<br>et New Labour", "Thatcher<br>and New Labour"),
  chapo=("Deux Premiers ministres ont refait le Royaume-Uni. <strong>Margaret Thatcher</strong> (1979-1990) brise les syndicats et privatise ; <strong>Tony Blair</strong> (1997-2007) accepte ce marché et tente de le corriger. L'une tombe sur un impôt et sur l'Europe, l'autre perd la confiance du pays en Irak. Ce cours explique pourquoi la Grande-Bretagne d'aujourd'hui est encore la leur.", "Two prime ministers remade the United Kingdom. <strong>Margaret Thatcher</strong> (1979-1990) breaks the unions and privatises; <strong>Tony Blair</strong> (1997-2007) accepts that market and tries to correct it. She falls over a tax and Europe, he loses the country's trust in Iraq. This course explains why today's Britain is still theirs."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("La rupture libérale", "The free-market break"), ("Moins d'inflation, moins de syndicats, moins d'État, au prix d'un chômage de masse.", "Less inflation, fewer unions, less state, at the cost of mass unemployment.")),
    (("Une gauche convertie au marché", "A left converted to the market"), ("Blair garde les privatisations, mais crée un salaire minimum et finance l'école et la santé.", "Blair keeps the privatisations, but creates a minimum wage and funds schools and health.")),
    (("Deux héritages qui divisent", "Two divisive legacies"), ("Régions sinistrées pour l'une, Irak et crise de 2008 pour l'autre.", "Devastated regions for her, Iraq and the 2008 crisis for him.")),
  ]),
)

CHAPS = [
  chap(("1979 : la rupture", "1979: the break"),
    [sub(T, 0, 1),
     sub(T, 1, 0),
     sub(T, 1, 1)],
    [side(T, 0, 1), side(T, 1, 0), side(T, 1, 2)],
    ("Élue après un hiver de grèves, Thatcher combat l'inflation d'abord, au prix d'un chômage de masse.", "Elected after a winter of strikes, Thatcher fights inflation first, at the cost of mass unemployment.")),
  chap(("Briser les syndicats, vendre l'État", "Breaking the unions, selling the state"),
    [sub(T, 3, 1),
     sub(T, 3, 2),
     sub(T, 4, 0)],
    [side(T, 3, 1), side(T, 3, 2), side(T, 4, 0)],
    ("La défaite des mineurs en 1985 et les privatisations changent durablement le rapport de force.", "The miners' defeat in 1985 and the privatisations shift the balance of power for good.")),
  chap(("Des Malouines à la chute", "From the Falklands to the fall"),
    [sub(T, 2, 0),
     sub(T, 5, 0),
     plus(sub(T, 5, 1), "Privée d'une majorité assez large, Thatcher annonce son départ le 22 novembre.", "Without a large enough majority, Thatcher announces her departure on 22 November.")],
    [side(T, 2, 0), side(T, 5, 1), side(T, 5, 2)],
    ("La guerre de 1982 la rend populaire ; la poll tax et l'Europe la font tomber en 1990, sans défaite aux urnes.", "The 1982 war makes her popular; the poll tax and Europe bring her down in 1990, without an election defeat.")),
  chap(("New Labour accepte le marché", "New Labour accepts the market"),
    [change(sub(B, 0, 1),
      fr=("Le geste fondateur est la réécriture", "Après quatre défaites de suite, le Labour choisit Tony Blair pour chef en 1994. Son geste fondateur est la réécriture"),
      en=("The founding gesture is the rewriting", "After four defeats in a row, Labour picks Tony Blair as leader in 1994. His founding gesture is the rewriting")),
     sub(B, 0, 2),
     change(sub(B, 1, 1),
      fr=("Quatre jours après sa nomination", "En mai 1997, quatre jours après la formation du gouvernement"),
      en=("Four days after taking office", "In May 1997, four days after taking office"))],
    [side(B, 0, 2), side(B, 1, 0), side(B, 1, 1)],
    ("Pour gagner, Blair renonce aux nationalisations et confie les taux d'intérêt à la Banque d'Angleterre.", "To win, Blair gives up nationalisation and hands interest rates to the Bank of England.")),
  chap(("Un marché corrigé, avec ses ombres", "A corrected market, with its shadows"),
    [sub(B, 2, 0),
     sub(B, 2, 1),
     sub(B, 2, 2)],
    [side(B, 2, 0), side(B, 2, 1), side(B, 2, 2)],
    ("Salaire minimum, écoles, hôpitaux : l'État investit, mais avec le privé et beaucoup de communication.", "Minimum wage, schools, hospitals: the state invests, but with the private sector and plenty of spin.")),
  chap(("L'Irak, la crise, et un héritage disputé", "Iraq, the crisis, and a disputed legacy"),
    [sub(B, 3, 0),
     sub(B, 4, 1),
     sub(B, 5, 0)],
    [side(B, 3, 0), side(B, 4, 0), side(B, 5, 1)],
    ("La guerre d'Irak brise la confiance et 2008 met fin au modèle ; la gauche se dispute encore son bilan.", "The Iraq war breaks trust and 2008 ends the model; the left still argues over the record.")),
]

MOTS = mots((T, [0, 1, 5, 7, 8]), (B, [1, 2, 3, 5, 7]))
ARTICLE = T.ARTICLE
SOURCES = [T.SOURCES[0], B.SOURCES[1], B.SOURCES[0]]
