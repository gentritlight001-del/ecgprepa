"""Cours complet « L'Empire, sa mémoire et le Commonwealth » (fiche 01, Royaume-Uni), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : empire, commonwealth_uk, memoire_uk (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py empire_commonwealth_uk`.
"""
import empire as E
import commonwealth_uk as C
import memoire_uk as R
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(E.META, fichier="l-empire-britannique", dossier="royaume-uni", fil=("Royaume-Uni", "Empire, mémoire et Commonwealth"),
  titre=("L'Empire, sa mémoire et le Commonwealth · Civilisation anglophone", "The Empire, its memory and the Commonwealth · English-speaking civilisation"),
  og="L'Empire, sa mémoire et le Commonwealth",
  desc="Cours complet : Compagnie des Indes, Raj, partage de l'Afrique, Amritsar, partition de l'Inde, Suez, Commonwealth, abolition, Mau Mau, Colston et réparations, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(E.HERO, h1size=57,
  kick=("Civilisation anglophone · Royaume-Uni · Fiche 01", "Civilisation · United Kingdom · Fiche 01"),
  h1=("L'Empire, sa mémoire<br>et le Commonwealth", "The Empire, its memory<br>and the Commonwealth"),
  chapo=("Il a couvert près d'un quart des terres du globe, puis s'est effondré en une génération. L'<strong>Empire britannique</strong> a laissé des frontières, une langue, une association d'États libres, le <strong>Commonwealth</strong>, et une dette morale : esclavage, violences, objets pillés. Ce cours raconte cet empire et le débat sur sa <strong>mémoire</strong>, plus vif que jamais en 2026.", "It covered nearly a quarter of the world's land, then collapsed in a generation. The <strong>British Empire</strong> left borders, a language, an association of free states, the <strong>Commonwealth</strong>, and a moral debt: slavery, violence, looted objects. This course tells the story of that empire and of the debate over its <strong>memory</strong>, livelier than ever in 2026."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Un empire de marchands et de force", "An empire of merchants and force"), ("Né du commerce, il se justifie par une « mission civilisatrice » et tient par la répression.", "Born of trade, it justifies itself by a “civilising mission” and holds through repression.")),
    (("Une fin rapide, des liens qui restent", "A quick end, links that remain"), ("Inde, Suez, Hong Kong : l'Empire disparaît, le Commonwealth garde 56 États autour d'une idée.", "India, Suez, Hong Kong: the Empire vanishes, the Commonwealth keeps 56 states around an idea.")),
    (("Un passé qui demande des comptes", "A past that demands answers"), ("Statues, bronzes du Bénin, réparations : Londres accepte de regretter, pas encore de payer.", "Statues, Benin bronzes, reparations: London agrees to regret, not yet to pay.")),
  ]),
)

CHAPS = [
  chap(("Des marchands qui bâtissent un empire", "Merchants who build an empire"),
    [sub(E, 0, 1),
     change(sub(E, 1, 0),
      fr=("les troupes de la Compagnie battent", "les troupes de la Compagnie des Indes orientales, une société privée, battent"),
      en=("the Company's troops beat", "the troops of the East India Company, a private firm, beat")),
     sub(E, 1, 1)],
    [side(E, 0, 0), side(E, 1, 1), side(E, 1, 2)],
    ("L'Empire naît du sucre, de la traite et d'une compagnie privée en Inde ; en 1858, la Couronne prend la suite.", "The Empire is born of sugar, the slave trade and a private company in India; in 1858 the Crown takes over.")),
  chap(("Dominer au nom de la civilisation", "Ruling in the name of civilisation"),
    [sub(E, 2, 1),
     sub(E, 3, 0),
     sub(E, 3, 2)],
    [side(E, 2, 2), side(E, 3, 0), side(E, 3, 2)],
    ("À son apogée, l'Empire se dit porteur de progrès, mais il tient par la force, comme à Amritsar en 1919.", "At its height the Empire claims to bring progress, but it holds by force, as at Amritsar in 1919.")),
  chap(("Un empire qui s'effondre en une génération", "An empire that collapses in a generation"),
    [sub(E, 4, 1),
     sub(E, 4, 2),
     sub(E, 5, 1)],
    [side(E, 4, 0), side(E, 5, 0), side(E, 5, 2)],
    ("L'Inde part en 1947, Suez humilie Londres en 1956, et Hong Kong est rendue à la Chine en 1997.", "India leaves in 1947, Suez humiliates London in 1956, and Hong Kong is handed back to China in 1997.")),
  chap(("Le Commonwealth : rester ensemble, librement", "The Commonwealth: staying together, freely"),
    [change(sub(C, 1, 1),
      fr=("les dirigeants adoptent la", "les dirigeants du Commonwealth, qui réunit la Grande-Bretagne et ses anciennes possessions, adoptent la"),
      en=("the leaders adopt the", "the leaders of the Commonwealth, which brings together Britain and its former possessions, adopt the")),
     change(sub(C, 2, 1),
      fr=("des sanctions contre Pretoria", "des sanctions contre l'Afrique du Sud de l'apartheid"),
      en=("want sanctions against Pretoria", "want sanctions against apartheid South Africa")),
     sub(C, 3, 1)],
    [side(C, 1, 0), side(C, 1, 1), side(C, 2, 1), side(C, 3, 1)],
    ("Depuis 1949, d'anciennes colonies restent liées sans obéir ; elles se sont même retournées contre Londres.", "Since 1949 former colonies have stayed linked without obeying; they have even turned against London.")),
  chap(("Un passé qui revient : esclavage, violences, statues", "A past that returns: slavery, violence, statues"),
    [sub(R, 0, 0),
     sub(R, 1, 0),
     sub(R, 2, 0)],
    [side(R, 0, 0), side(R, 1, 2), side(R, 2, 3)],
    ("L'abolition a indemnisé les maîtres, la répression au Kenya a été cachée, et Colston finit dans le port de Bristol.", "Abolition compensated the masters, repression in Kenya was hidden, and Colston ends up in Bristol harbour.")),
  chap(("Rendre, s'excuser, réparer ?", "Giving back, apologising, repairing?"),
    [change(sub(R, 3, 1),
      fr=("Un siècle plus tard, la question des restitutions est posée.", "En 1897, des soldats britanniques pillent Benin City, dans l'actuel Nigeria, et emportent ses bronzes. Un siècle plus tard, faut-il les rendre ?"),
      en=("A century later the question of restitution is raised.", "In 1897 British soldiers loot Benin City, in present-day Nigeria, and carry off its bronzes. A century later, should they be returned?")),
     sub(R, 4, 1),
     sub(R, 4, 2)],
    [side(R, 3, 0), side(R, 3, 2), side(R, 4, 2)],
    ("Londres regrette, mais ne paie pas : le débat sur les réparations s'est ouvert au Commonwealth en 2024.", "London regrets, but does not pay: the debate on reparations opened in the Commonwealth in 2024.")),
]

MOTS = mots((E, [0, 3, 5, 7, 8]), (C, [2, 4]), (R, [0, 1, 6]))
ARTICLE = R.ARTICLE
SOURCES = [E.SOURCES[2], C.SOURCES[0], R.SOURCES[0]]
