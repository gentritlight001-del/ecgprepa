"""Cours complet « L'esclavage, la ségrégation et les droits civiques » (fiche 02, États-Unis), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : esclavage, segregation, droitsciviques (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py esclavage_droits`.
"""
import esclavage as E
import segregation as S
import droitsciviques as D
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(D.META, fichier="l-esclavage-la-segregation-et-les-droits-civiques", dossier="etats-unis", fil=("États-Unis", "Esclavage, ségrégation, droits civiques"),
  titre=("L'esclavage, la ségrégation et les droits civiques · Civilisation anglophone", "Slavery, segregation and civil rights · English-speaking civilisation"),
  og="L'esclavage, la ségrégation et les droits civiques",
  desc="Cours complet : l'esclavage et la guerre de Sécession, la Reconstruction, Jim Crow, Martin Luther King, les lois de 1964 et 1965 et leur héritage, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(D.HERO, h1size=46,
  kick=("Civilisation anglophone · États-Unis · Fiche 02", "Civilisation · United States · Fiche 02"),
  h1=("L'esclavage, la ségrégation<br>et les droits civiques", "Slavery, segregation<br>and civil rights"),
  chapo=("De l'<strong>esclavage</strong> à la <strong>ségrégation</strong>, puis aux <strong>droits civiques</strong>, la question raciale traverse toute l'histoire américaine. Chaque victoire, l'abolition en 1865, les lois de 1964 et 1965, a été suivie d'un recul ou d'une déception. Ce cours raconte ce long combat pour l'égalité, et dit pourquoi il n'est pas terminé.", "From <strong>slavery</strong> to <strong>segregation</strong>, then to <strong>civil rights</strong>, the racial question runs through the whole of American history. Each victory, abolition in 1865, the laws of 1964 and 1965, was followed by a setback or a disappointment. This course tells the story of that long struggle for equality, and why it is not over."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Une guerre pour l'esclavage", "A war over slavery"), ("Le Sud quitte l'Union pour garder l'esclavage ; il est aboli en 1865, mais l'égalité promise n'arrive pas.", "The South leaves the Union to keep slavery; it is abolished in 1865, but the promised equality does not come.")),
    (("Un siècle de Jim Crow", "A century of Jim Crow"), ("Ségrégation légale, vote confisqué, lynchages : le Sud rétablit la domination blanche avec l'accord des juges.", "Legal segregation, stolen votes, lynchings: the South restores white rule with the judges' consent.")),
    (("Des droits, sans l'égalité réelle", "Rights, without real equality"), ("La non-violence obtient les grandes lois des années 1960, mais la richesse et le vote restent des terrains de lutte.", "Nonviolence wins the great laws of the 1960s, but wealth and the vote remain battlegrounds.")),
  ]),
)

CHAPS = [
  chap(("L'esclavage enrichit le pays et le coupe en deux", "Slavery enriches the country and splits it in two"),
    [sub(E, 0, 0),
     sub(E, 1, 0),
     change(sub(E, 2, 1),
      fr=("La Caroline du Sud part dès décembre 1860", "Quand Abraham Lincoln est élu, la Caroline du Sud part dès décembre 1860"),
      en=("South Carolina leaves as early as December 1860", "When Abraham Lincoln is elected, South Carolina leaves as early as December 1860"))],
    [side(E, 0, 0), side(E, 1, 1), side(E, 2, 1), side(E, 2, 3)],
    ("Le coton rend l'esclavage très rentable, et c'est pour le garder que le Sud quitte l'Union en 1860-1861.", "Cotton makes slavery highly profitable, and it is to keep it that the South leaves the Union in 1860-1861.")),
  chap(("La guerre libère, la Reconstruction échoue", "War sets free, Reconstruction fails"),
    [sub(E, 3, 2),
     sub(E, 4, 1),
     sub(E, 4, 2)],
    [side(E, 3, 2), side(E, 4, 0), side(E, 4, 1)],
    ("Trois amendements abolissent l'esclavage et promettent l'égalité, mais dès 1877 le Nord cesse de la défendre.", "Three amendments abolish slavery and promise equality, but from 1877 the North stops defending it.")),
  chap(("Jim Crow : séparer, exclure, terroriser", "Jim Crow: separate, exclude, terrorise"),
    [change(sub(S, 1, 1),
      fr=("la plainte de Plessy par", "la plainte d'Homer Plessy, expulsé d'un wagon réservé aux Blancs, par"),
      en=("rejects Plessy's complaint by", "rejects the complaint of Homer Plessy, thrown out of a whites-only train car, by")),
     sub(S, 2, 0),
     sub(S, 3, 0)],
    [side(S, 1, 0), side(S, 2, 0), side(S, 3, 0)],
    ("La ségrégation tient par le droit, par la confiscation du vote et par la terreur du lynchage.", "Segregation holds through the law, through the theft of the vote and through the terror of lynching.")),
  chap(("Le mouvement des droits civiques change de méthode", "The civil rights movement changes its method"),
    [sub(S, 4, 0),
     sub(D, 0, 0),
     sub(D, 1, 1)],
    [side(S, 4, 0), side(D, 0, 0), side(D, 1, 0)],
    ("Après la victoire devant les juges en 1954, la non-violence de milliers d'anonymes force le pays à regarder.", "After the victory in court in 1954, the nonviolence of thousands of unknown people forces the country to look.")),
  chap(("Les grandes lois, et la division du mouvement", "The great laws, and a divided movement"),
    [sub(D, 2, 2),
     sub(S, 4, 2),
     sub(D, 3, 0)],
    [side(D, 2, 2), side(S, 4, 2), side(D, 3, 2)],
    ("En 1964 et 1965, la loi met fin à Jim Crow ; reste l'égalité réelle, sur laquelle le mouvement se divise.", "In 1964 and 1965 the law ends Jim Crow; real equality remains, and the movement splits over it.")),
  chap(("Un héritage toujours disputé", "A legacy still disputed"),
    [change(sub(E, 5, 1),
      fr=("des villes retirent ces monuments", "des villes retirent les monuments à la gloire des chefs sudistes"),
      en=("have been removing these monuments", "have been removing monuments to Confederate leaders")),
     sub(D, 5, 1),
     sub(S, 5, 2)],
    [side(E, 5, 0), side(D, 5, 2), side(S, 5, 1)],
    ("Monuments, richesse, droit de vote : la question raciale reste ouverte dans la politique américaine.", "Monuments, wealth, voting rights: the racial question remains open in American politics.")),
]

MOTS = mots((E, [0, 3, 4, 8]), (S, [0, 1, 4, 5]), (D, [0, 3]))
ARTICLE = E.ARTICLE
SOURCES = [E.SOURCES[0], S.SOURCES[0], D.SOURCES[0]]
