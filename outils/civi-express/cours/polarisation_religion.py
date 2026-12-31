"""Cours complet « La polarisation et la religion » (fiche 09, États-Unis), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : polarisation, religion (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py polarisation_religion`.
"""
import polarisation as Z
import religion as G
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(Z.META, fichier="la-polarisation-et-la-religion", dossier="etats-unis", fil=("États-Unis", "La polarisation et la religion"),
  titre=("La polarisation et la religion · Civilisation anglophone", "Polarisation and religion · English-speaking civilisation"),
  og="La polarisation et la religion",
  desc="Cours complet : le tri des partis, le mépris de l'autre camp, la violence politique, la séparation de l'Église et de l'État, la droite religieuse et le nationalisme chrétien, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(Z.HERO, h1size=76,
  kick=("Civilisation anglophone · États-Unis · Fiche 09", "Civilisation · United States · Fiche 09"),
  h1=("La polarisation<br>et la religion", "Polarisation<br>and religion"),
  chapo=("Démocrates et républicains ne s'opposent plus seulement sur des programmes : ils vivent dans des <strong>mondes séparés</strong>. La <strong>religion</strong> est l'une des lignes qui les partagent : les évangéliques blancs votent républicain, les sans-religion votent démocrate. Ce cours suit ces deux fractures, jusqu'au point où elles se rejoignent.", "Democrats and Republicans no longer disagree only over programmes: they live in <strong>separate worlds</strong>. <strong>Religion</strong> is one of the lines that divide them: white evangelicals vote Republican, the “nones” vote Democratic. This course follows these two divides, to the point where they meet."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Deux blocs qui se méprisent", "Two blocs that despise each other"), ("Les partis se sont triés, le centre a disparu et l'adversaire est devenu un ennemi.", "The parties have sorted themselves, the centre has gone and the opponent has become an enemy.")),
    (("Un État neutre, un pays croyant", "A neutral state, a believing country"), ("Pas de religion officielle, mais Dieu est partout dans la vie publique et l'école reste un front.", "No official religion, but God is everywhere in public life and schools remain a front.")),
    (("La foi, marqueur politique", "Faith, a political marker"), ("Depuis 1980, la droite religieuse porte les républicains ; le nationalisme chrétien va plus loin encore.", "Since 1980 the religious right has carried the Republicans; Christian nationalism goes further still.")),
  ]),
)

CHAPS = [
  chap(("Les partis se sont triés", "The parties have sorted themselves"),
    [sub(Z, 0, 0),
     sub(Z, 0, 2),
     sub(Z, 1, 0)],
    [side(Z, 0, 0), side(Z, 0, 3), side(Z, 1, 0), side(Z, 1, 1)],
    ("Depuis les années 1960, chaque parti est devenu homogène, et le centre a presque disparu du Congrès.", "Since the 1960s each party has become uniform, and the centre has almost vanished from Congress.")),
  chap(("On se méprise, et on vit séparés", "Contempt, and separate lives"),
    [sub(Z, 2, 0),
     sub(Z, 3, 0),
     sub(Z, 3, 2)],
    [side(Z, 2, 0), side(Z, 3, 0), side(Z, 3, 1)],
    ("L'autre camp n'est plus un adversaire mais une menace, et l'on vit de plus en plus entre voisins du même bord.", "The other camp is no longer an opponent but a threat, and people increasingly live among like-minded neighbours.")),
  chap(("Jusqu'à la violence politique", "All the way to political violence"),
    [change(sub(Z, 4, 1),
      fr=("Trois mois plus tard, le 10 septembre 2025", "Le 10 septembre 2025"),
      en=("Three months later, on 10 September 2025", "On 10 September 2025")),
     sub(Z, 4, 2),
     sub(Z, 5, 0)],
    [side(Z, 4, 1), side(Z, 5, 0), side(Z, 5, 2)],
    ("En 2025, des élus sont visés et Charlie Kirk est tué ; le système récompense celui qui combat, pas celui qui négocie.", "In 2025 elected officials are targeted and Charlie Kirk is killed; the system rewards fighters, not negotiators.")),
  chap(("Une séparation stricte, une foi partout", "Strict separation, faith everywhere"),
    [sub(G, 0, 1),
     sub(G, 1, 0),
     sub(G, 2, 0)],
    [side(G, 0, 1), side(G, 1, 0), side(G, 1, 1), side(G, 2, 1)],
    ("L'État n'a pas de religion officielle, mais une « religion civile » soude le pays et l'école reste un champ de bataille.", "The state has no official religion, but a “civil religion” binds the country and schools remain a battleground.")),
  chap(("La foi devient une ligne de fracture entre les partis", "Faith becomes a dividing line between the parties"),
    [sub(G, 3, 0),
     sub(G, 3, 1),
     sub(G, 4, 2)],
    [side(G, 3, 1), side(G, 3, 2), side(G, 4, 1)],
    ("Depuis 1980, les évangéliques blancs forment la base républicaine ; les sans-religion votent démocrate.", "Since 1980 white evangelicals have been the Republican base; the “nones” vote Democratic.")),
  chap(("Le nationalisme chrétien, où les deux fractures se rejoignent", "Christian nationalism, where the two divides meet"),
    [sub(G, 5, 0),
     sub(G, 5, 1),
     sub(G, 5, 2)],
    [side(G, 5, 0), side(G, 5, 1), side(G, 5, 2)],
    ("Pour une partie des républicains, l'Amérique est une nation chrétienne et la loi doit le montrer.", "For some Republicans, America is a Christian nation and the law should show it.")),
]

MOTS = mots((Z, [0, 1, 5, 8, 9]), (G, [0, 3, 4, 7, 8]))
ARTICLE = Z.ARTICLE
SOURCES = [Z.SOURCES[0], Z.SOURCES[1], G.SOURCES[0]]
