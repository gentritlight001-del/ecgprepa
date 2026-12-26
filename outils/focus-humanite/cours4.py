FA = 'cours-humanite/Fiches auteurs/'
Q = "Cultiver l'humanité, est-ce faire grandir en l'homme ce que la nature y a mis, ou lui imposer une forme venue d'ailleurs ?"
MOTS = [
    ("Cultiver", "Du latin colere : labourer, habiter, honorer. Laisser pousser une graine, instruire, bâtir un monde, ou prendre soin."),
    ("Humanité", "Une espèce, que l'on reçoit en naissant. Une image de l'homme, qui change selon les cultures. Un regard, qui voit en l'autre un alter ego."),
    ("Les deux ensemble", "Se cultiver, c'est travailler sur soi. Être cultivé, c'est être façonné par d'autres. Toute la question est de savoir qui tient la bêche."),
]
QUESTIONS = [
    dict(q="L'humanité pousse-t-elle toute seule ?", rep="Elle est en nous dès le départ, mais comme une graine : sans les autres hommes, elle dépérit.", auteurs=[
        dict(nom="Jean-Jacques Rousseau", ref="Discours sur l'origine de l'inégalité, 1755", img="../Fiches auteurs/images/rousseau.webp", pos="50% 40%", fiche=FA + "rousseau.html", these="La bonté précède les leçons.",
             texte="La *pitié* est « une répugnance innée à voir souffrir son semblable ». La raison peut l'étouffer : quand on égorge un homme sous sa fenêtre, le philosophe se bouche les oreilles et trouve *de bonnes raisons* de ne pas bouger.",
             cle="« Mettre ses mains sur ses oreilles et s'argumenter un peu. »"),
        dict(nom="Mencius", ref="Meng-tseu, IVe siècle av. J.-C.", img="images/mencius.webp", pos="50% 30%", these="La bonté est un germe.",
             texte="Devant un enfant près de tomber dans un puits, chacun est saisi d'effroi, sans calcul. Cette compassion n'est qu'un *commencement* : si nous savons la développer, elle est « comme une source qui commence à jaillir ».",
             cle="« Un cœur miséricordieux et compatissant est le principe de l'humanité. »"),
        dict(nom="Aristote", ref="Les Politiques, IVe siècle av. J.-C.", img="../Fiches auteurs/images/aristote.webp", pos="50% 30%", fiche=FA + "aristote.html", these="L'homme s'accomplit dans la cité.",
             texte="La voix de l'animal dit le plaisir et la douleur. La *parole* de l'homme, le *logos*, dit le juste et l'injuste. Sa nature est donc de vivre avec d'autres : seul, il serait une bête ou un dieu.",
             cle="Un « animal politique », par nature et non par choix."),
    ]),
    dict(q="La culture nous rend-elle plus humains ?", rep="Elle peut libérer. Elle peut aussi dresser, et se prendre pour l'humanité entière.", auteurs=[
        dict(nom="Frederick Douglass", ref="Récit de la vie d'un esclave américain, 1845", img="images/douglass-portrait.webp", pos="50% 25%", these="Lire, c'est se libérer.",
             texte="Son maître interdit qu'on lui apprenne à lire : cela le rendrait *impropre à l'esclavage*. L'enfant comprend tout. Refuser la culture à un homme, c'est lui refuser son humanité.", cle="« Je compris le chemin qui mène de l'esclavage à la liberté. »"),
        dict(nom="Johann Gottfried Herder", ref="Idées sur la philosophie de l'histoire de l'humanité, 1784-1791", img="images/herder-graff.webp", pos="50% 30%", these="Chaque peuple a son sol.",
             texte="Une langue, un climat, une histoire forment un *caractère national*. Aucun peuple n'est la mesure des autres : l'humanité est leur but commun, et chacun y va par son chemin."),
        dict(nom="Michel de Montaigne", ref="Essais, « Des cannibales », 1580", img="../Fiches auteurs/images/montaigne.webp", pos="50% 30%", fiche=FA + "montaigne.html", these="Le barbare, c'est toujours l'autre.",
             texte="On dit « sauvages » les fruits que la nature produit seule. Ce sont pourtant ceux que nous avons *altérés* qu'il faudrait appeler ainsi.", cle="« Chacun appelle barbarie ce qui n'est pas de son usage. »"),
        dict(nom="Michel Foucault", ref="Surveiller et punir, 1975", img="images/foucault-1974.webp", pos="50% 30%", fiche=FA + "foucault.html", these="Former, c'est aussi discipliner.",
             texte="L'école range, surveille, note, compare. Elle ne fait pas qu'instruire : elle fabrique des individus *« normaux »*. Le savoir n'est jamais tout à fait séparé du *pouvoir*."),
    ]),
    dict(q="Que faut-il alors cultiver ?", rep="La capacité de reconnaître l'autre : dans nos gestes, dans nos lois, dans notre mémoire.", auteurs=[
        dict(nom="Emmanuel Kant", ref="Fondation de la métaphysique des mœurs, 1785", img="images/kant-becker.webp", pos="50% 34%", fiche=FA + "kant.html", these="L'autre a ses propres buts.",
             texte="Une chose a un *prix*, une personne a une *dignité*. Je peux aider quelqu'un à grandir, non décider à sa place de ce qu'il doit devenir : c'est ce qui sépare le soin de la mainmise.",
             cle="Traiter l'humanité « toujours en même temps comme une fin, et jamais simplement comme un moyen »."),
        dict(nom="Jürgen Habermas", ref="Droit et démocratie, 1992", img="images/habermas-portrait.webp", pos="50% 30%", these="La loi vient de la discussion.",
             texte="Une règle est juste si *tous ceux qu'elle concerne* pourraient l'accepter après en avoir débattu. Cela demande une *culture* : écouter, donner ses raisons, accepter d'avoir tort.",
             cle="Voter ne suffit pas : il faut avoir appris à parler ensemble."),
        dict(nom="Paul Ricœur", ref="La Mémoire, l'histoire, l'oubli, 2000", img="images/ricoeur-1999.webp", pos="50% 18%", these="Se souvenir, c'est réparer.",
             texte="Entre « le trop de mémoire ici, le trop d'oubli ailleurs », il cherche une *juste mémoire* : rendre hommage aux victimes sans enfermer les vivants dans le passé, pour rendre possible une *réconciliation*.",
             cle="On a une dette envers ceux qui ne sont plus."),
    ]),
]
NB = "Sept"
OEUVRES = [[
    ("images/semeur-van-gogh.webp", "Le Semeur", "Van Gogh, 1888", "70% 30%", "Aider la graine", "Le semeur ne fabrique pas le blé. Il aide une graine à devenir ce qu'elle pouvait être.", "Mencius", None),
    ("images/torlino-carlisle.webp", "Tom Torlino", "école de Carlisle, 1882 et 1885", "50% 30%", "Effacer pour former", "« Tuer l'Indien en lui, et sauver l'homme » : l'école exhibe ces portraits comme une réussite.", "Foucault", None),
    ("images/demnig-stolpersteine.webp", "Les Stolpersteine", "Gunter Demnig, depuis les années 1990", "50% 24%", "Entretenir un nom", "Un pavé de laiton par victime. Il ternit : il faut que quelqu'un s'agenouille et le frotte.", "Ricœur", None),
], [
    ("../../cinema/images/lenfant-sauvage-affiche.webp", "L'Enfant sauvage", "Truffaut, 1970", None, "Naître sans devenir", "Victor a tout reçu de la nature. Il lui a manqué les autres hommes.", "Aristote", "cinema/lenfant-sauvage.html"),
    ("../../litterature/images/un-coeur-simple-couverture.webp", "Un cœur simple", "Flaubert, 1877", None, "Être bon sans livres", "Félicité, servante sans instruction, se jette devant un taureau pour sauver les autres.", "Rousseau", "litterature/un-coeur-simple.html"),
    ("images/vertumne-arcimboldo.webp", "Vertumne", "Arcimboldo, vers 1590", "50% 20%", "Être ce qu'on cultive", "Un empereur fait de fruits et de fleurs. Qu'a-t-on fait pousser en nous ?", "Montaigne", None),
    ("../../litterature/images/supplement-voyage-bougainville-couverture.webp", "Supplément au voyage de Bougainville", "Diderot, 1772", None, "Civiliser ou dominer", "« Tu as enfoui dans notre terre le titre de notre futur esclavage. »", "Herder", "litterature/supplement-voyage-bougainville.html"),
]]
FIN = ("On ne cultive pas l'humanité comme un champ : on en prend soin.", "La nature donne la graine, la culture lui donne une forme, et peut aussi l'abîmer. Ce qui rend les hommes plus humains, c'est de se reconnaître les uns les autres. Chacun est à la fois le jardinier et le jardin, et personne n'en est le propriétaire.")
