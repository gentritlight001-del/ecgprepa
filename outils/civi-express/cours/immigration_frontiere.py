"""Cours complet « L'immigration et la frontière » (fiche 11, États-Unis), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : immigration, frontiere (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py immigration_frontiere`.
"""
import immigration as J
import frontiere as B
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(J.META, fichier="l-immigration-et-la-frontiere", dossier="etats-unis", fil=("États-Unis", "L'immigration et la frontière"),
  titre=("L'immigration et la frontière · Civilisation anglophone", "Immigration and the border · English-speaking civilisation"),
  og="L'immigration et la frontière",
  desc="Cours complet : Ellis Island, exclusion des Chinois, quotas, loi de 1965, braceros, ALENA, mur, DACA, expulsions de masse et solde migratoire négatif, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(J.HERO, h1size=76,
  kick=("Civilisation anglophone · États-Unis · Fiche 11", "Civilisation · United States · Fiche 11"),
  h1=("L'immigration<br>et la frontière", "Immigration<br>and the border"),
  chapo=("Les États-Unis se disent une <strong>nation d'immigrés</strong>, mais ils ont toujours trié ceux qui entraient. Avec le <strong>Mexique</strong>, la frontière s'ouvre quand on a besoin de bras et se ferme aux hommes quand elle s'ouvre aux marchandises. Depuis 2025, Washington expulse en masse, et le pays perd des immigrés pour la première fois en cinquante ans.", "The United States calls itself a <strong>nation of immigrants</strong>, but it has always sorted those who came in. With <strong>Mexico</strong>, the border opens when workers are needed and closes to people as it opens to goods. Since 2025 Washington has been deporting en masse, and the country is losing immigrants for the first time in fifty years."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Une porte toujours sélective", "A door that was always selective"), ("De l'exclusion des Chinois en 1882 aux quotas de 1924, la loi trie selon l'origine jusqu'en 1965.", "From the exclusion of the Chinese in 1882 to the 1924 quotas, the law sorts by origin until 1965.")),
    (("Une frontière qui suit les besoins", "A border that follows needs"), ("On fait venir des ouvriers mexicains, puis on les renvoie ; le mur en fait un symbole politique.", "Mexican workers are brought in, then sent back; the wall turns it into a political symbol.")),
    (("Le tournant de 2025", "The turning point of 2025"), ("Armée à la frontière, expulsions record, solde négatif : le pays teste une Amérique avec moins d'immigrés.", "Army at the border, record deportations, negative balance: the country is testing an America with fewer immigrants.")),
  ]),
)

CHAPS = [
  chap(("Une terre d'accueil à la porte sélective", "A land of welcome with a selective door"),
    [sub(J, 0, 0),
     sub(J, 1, 0),
     sub(J, 1, 1)],
    [side(J, 0, 0), side(J, 0, 1), side(J, 1, 0)],
    ("Le pays se raconte comme une nation d'immigrés, mais il a toujours choisi qui avait le droit d'entrer.", "The country tells itself as a nation of immigrants, but it has always chosen who had the right to come in.")),
  chap(("Une frontière née d'une guerre, ouverte selon les besoins", "A border born of war, opened as needed"),
    [sub(B, 0, 0),
     sub(B, 1, 0),
     sub(B, 1, 1)],
    [side(B, 0, 0), side(B, 0, 2), side(B, 1, 2)],
    ("La frontière avec le Mexique naît en 1848 ; Washington l'ouvre quand il manque de bras, puis expulse.", "The border with Mexico is born in 1848; Washington opens it when it needs workers, then deports.")),
  chap(("La loi de 1965 change le visage du pays", "The 1965 law changes the face of the country"),
    [sub(J, 2, 0),
     sub(J, 2, 1),
     sub(J, 3, 0)],
    [side(J, 2, 0), side(J, 2, 1), side(J, 3, 0)],
    ("La fin des quotas fait venir l'Amérique latine et l'Asie ; faute de réforme depuis 1986, des millions de gens restent sans papiers.", "The end of quotas brings in Latin America and Asia; without reform since 1986, millions remain undocumented.")),
  chap(("La frontière s'ouvre aux marchandises et se ferme aux hommes", "The border opens to goods and closes to people"),
    [sub(B, 2, 0),
     sub(B, 2, 1),
     sub(B, 3, 0)],
    [side(B, 2, 0), side(B, 2, 2), side(B, 3, 0)],
    ("L'ALENA fait circuler les produits, la police repousse les migrants vers le désert, et le mur devient un symbole.", "NAFTA lets goods flow, policing pushes migrants into the desert, and the wall becomes a symbol.")),
  chap(("Depuis 2025 : fermer la frontière, expulser en masse", "Since 2025: closing the border, mass deportations"),
    [change(sub(J, 3, 2),
      fr=("de ne plus expulser ces jeunes pendant", "de ne plus expulser les jeunes arrivés enfants, les « Dreamers », pendant"),
      en=("to stop deporting these young people for", "to stop deporting young people who arrived as children, the “Dreamers”, for")),
     sub(B, 4, 2),
     sub(J, 4, 2)],
    [side(J, 3, 1), side(B, 4, 0), side(J, 4, 1)],
    ("L'armée surveille la frontière et l'ICE expulse à un rythme record, au prix de morts et de procès.", "The army guards the border and ICE deports at a record pace, at the cost of deaths and lawsuits.")),
  chap(("Un pays qui se passe des immigrés ?", "A country doing without immigrants?"),
    [sub(J, 5, 0),
     sub(J, 5, 1),
     sub(B, 5, 1)],
    [side(J, 5, 0), side(J, 5, 1), side(J, 5, 2), side(B, 5, 1)],
    ("Pour la première fois depuis cinquante ans, plus de gens partent qu'il n'en arrive : un pari risqué pour l'économie.", "For the first time in fifty years, more people leave than arrive: a risky bet for the economy.")),
]

MOTS = mots((J, [0, 1, 5, 6, 8, 9]), (B, [0, 4, 7, 9]))
ARTICLE = J.ARTICLE
SOURCES = [J.SOURCES[0], J.SOURCES[1], B.SOURCES[0]]
