"""Cours complet « Le capitalisme, Wall Street et la dette » (fiche 20, États-Unis), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : wallstreet, dette (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py capitalisme_dette`.
"""
import wallstreet as F
import dette as B
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(F.META, fichier="le-capitalisme-wall-street-et-la-dette", dossier="etats-unis", fil=("États-Unis", "Capitalisme, Wall Street, dette"),
  titre=("Le capitalisme, Wall Street et la dette · Civilisation anglophone", "Capitalism, Wall Street and the debt · English-speaking civilisation"),
  og="Le capitalisme, Wall Street et la dette",
  desc="Cours complet : financement par la Bourse, actionnaires, 401(k), crise de 2008, dette publique, plafond de la dette et intérêts, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(F.HERO, h1size=52,
  kick=("Civilisation anglophone · États-Unis · Fiche 20", "Civilisation · United States · Fiche 20"),
  h1=("Le capitalisme,<br>Wall Street et la dette", "Capitalism,<br>Wall Street and the debt"),
  chapo=("L'économie américaine passe par la <strong>Bourse</strong> : les entreprises s'y financent, les retraites en dépendent, et l'État vient au secours des banques quand tout s'effondre. Ce même État vit à crédit : ses <strong>intérêts</strong> coûtent désormais plus que son armée. Ce cours relie les deux dépendances, à Wall Street et à la dette.", "The American economy runs through the <strong>stock market</strong>: companies raise money there, pensions depend on it, and the state rescues the banks when everything collapses. That same state lives on credit: its <strong>interest</strong> payments now cost more than its army. This course links the two dependences, on Wall Street and on debt."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("L'actionnaire d'abord", "Shareholders first"), ("Les entreprises vivent des marchés et servent leurs actionnaires, surtout les plus riches.", "Companies live off the markets and serve their shareholders, mostly the richest.")),
    (("L'État, sauveur de la finance", "The state, saviour of finance"), ("En 2008, 700 milliards de dollars publics sauvent des banques « trop grosses pour tomber ».", "In 2008, $700 billion of public money saves banks that are “too big to fail”.")),
    (("Une dette qui finit par coûter cher", "A debt that ends up costly"), ("Guerres, baisses d'impôts et crises l'ont gonflée ; les intérêts pèsent plus que la défense.", "Wars, tax cuts and crises have swollen it; interest now weighs more than defence.")),
  ]),
)

CHAPS = [
  chap(("Un capitalisme qui passe par la Bourse", "A capitalism that runs through the stock market"),
    [sub(F, 0, 1),
     sub(F, 1, 0),
     sub(F, 1, 2)],
    [side(F, 0, 1), side(F, 0, 2), side(F, 1, 0)],
    ("Les entreprises américaines se financent sur les marchés et servent d'abord leurs actionnaires.", "American companies raise money on the markets and serve their shareholders first.")),
  chap(("Un peuple d'actionnaires, très inégaux", "A nation of shareholders, very unequal ones"),
    [sub(F, 2, 0),
     sub(F, 2, 1),
     change(sub(F, 4, 1),
      fr=("Le slogan correspond à un fait : les", "« Nous sommes les 99 % », scandent en 2011 les manifestants d'Occupy Wall Street. Le slogan correspond à un fait : les"),
      en=("The slogan matches a fact: shares", "“We are the 99%”, chant the Occupy Wall Street protesters in 2011. The slogan matches a fact: shares"))],
    [side(F, 2, 1), side(F, 4, 0), side(F, 4, 2)],
    ("La retraite de millions d'Américains dépend de la Bourse, mais presque toutes les actions sont aux mains des plus riches.", "The pensions of millions of Americans depend on the stock market, but almost all shares belong to the richest.")),
  chap(("Quand la finance s'effondre, l'État la sauve", "When finance collapses, the state saves it"),
    [sub(F, 3, 0),
     sub(F, 3, 1),
     sub(F, 3, 2)],
    [side(F, 3, 0), side(F, 3, 1), side(F, 3, 2)],
    ("Dérégulée en 1999, la finance s'effondre en 2008 et l'État paie : la dette privée devient publique.", "Deregulated in 1999, finance collapses in 2008 and the state pays: private debt becomes public.")),
  chap(("La dette publique, vieille comme le pays", "Public debt, as old as the country"),
    [sub(B, 0, 0),
     sub(B, 1, 0),
     sub(B, 1, 1)],
    [side(B, 0, 2), side(B, 1, 0), side(B, 1, 1)],
    ("Fondée par Hamilton, gonflée par les guerres, la dette a longtemps fondu grâce à la croissance.", "Founded by Hamilton, swollen by wars, the debt long melted away thanks to growth.")),
  chap(("Deux partis qui creusent, un plafond qui sert d'arme", "Two parties that dig, a ceiling used as a weapon"),
    [sub(B, 2, 0),
     sub(B, 3, 0),
     sub(B, 3, 1)],
    [side(B, 2, 1), side(B, 3, 0), side(B, 3, 1)],
    ("Baisses d'impôts et dépenses creusent les déficits ; le plafond de la dette sert de moyen de chantage.", "Tax cuts and spending deepen deficits; the debt ceiling serves as a tool for blackmail.")),
  chap(("Aujourd'hui, les intérêts dévorent le budget", "Today, interest is eating up the budget"),
    [sub(B, 4, 1),
     sub(B, 5, 0),
     sub(B, 5, 1)],
    [side(B, 4, 0), side(B, 4, 1), side(B, 5, 1)],
    ("Les intérêts dépassent la défense ; tout repose sur la confiance des prêteurs et sur l'indépendance de la Fed.", "Interest payments exceed defence; everything rests on lenders' trust and on the Fed's independence.")),
]

MOTS = mots((F, [1, 2, 6, 7, 8]), (B, [0, 1, 5, 6, 8]))
ARTICLE = F.ARTICLE
SOURCES = [F.SOURCES[0], F.SOURCES[1], B.SOURCES[0]]
