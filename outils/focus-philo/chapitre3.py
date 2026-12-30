# Mode focus « Les mots, les auteurs, les œuvres » du chapitre 3 de philo de 1re année.
# Posé dans la page par : python3 outils/focus-philo/generer.py chapitre3
# Tout vient du cours. *mot* = mot clé en gras. Images : adresses depuis premiere_annee/philosophie/.
P2 = '../../deuxieme_annee/philosophie/images/focus-%s.webp'
IMAGES = {
    'platon': P2 % 'platon',
    'euclide': 'images/c3-p-euclide.webp',
    'aristote': P2 % 'aristote',
    'galilee': P2 % 'galilee',
    'descartes': P2 % 'descartes',
    'kant': P2 % 'kant',
    'comte': 'images/c3-p-comte.webp',
    'durkheim': 'images/c3-p-durkheim.webp',
    'dilthey': 'images/c3-p-dilthey.webp',
    'popper': P2 % 'popper',
    'bachelard': P2 % 'bachelard',
    'kuhn': P2 % 'kuhn',
    'archimede': 'images/c3-archimede.webp',
    'astronome': 'images/c3-astronome.webp',
    'inquisition': 'images/c3-galilee-inquisition.webp',
    'medicees': 'images/c3-medicees.webp',
    'lavoisier': 'images/c3-lavoisier.webp',
    'salpetriere': 'images/c3-salpetriere.webp',
    'solvay': 'images/c3-solvay.webp',
}
Q = "Qu'est-ce qui fait qu'un savoir devient une science ?"
MOTS = [("Démonstration", "Un raisonnement qui établit une proposition à partir d'autres déjà admises. Elle vaut pour *tous les cas*, non pour les seuls cas observés."),
 ("Loi", "Une *relation constante* entre des faits, que l'on peut mesurer, prévoir et vérifier. La science moderne la cherche plutôt que les fins."),
 ("Réfutabilité", "Pour Popper, une théorie est scientifique si elle dit *ce qui ne doit pas arriver* et s'expose ainsi à être démentie.")]
QUESTIONS = [
 ("Qu'est-ce qu'un savoir qui se prouve ?", "Il ne dit pas seulement comment faire, il dit pourquoi.", [
  ('platon', '50% 30%', "Platon", "La République, IVe siècle av. J.-C.", "Rendre raison.", "L'*opinion* peut tomber juste par hasard ; la *science* sait expliquer ce qu'elle affirme. Les mathématiques en sont l'école.", "« Que nul n'entre ici s'il n'est géomètre. » (tradition)"),
  ('euclide', '50% 30%', "Euclide", "Les Éléments, vers 300 av. J.-C.", "Déduire dans l'ordre.", "Des *définitions* et des postulats, puis des théorèmes qui ne s'appuient que sur ce qui précède.", "Une science est d'abord un ordre."),
  ('aristote', '50% 30%', "Aristote", "Physique, IVe siècle av. J.-C.", "Connaître par les causes.", "Matière, forme, agent et fin : on connaît une chose quand on sait son *pourquoi*, dans un monde fini et ordonné.", "Une science des qualités et des fins."),
 ]),
 ("Comment la nature devient-elle mathématique ?", "En cherchant des lois plutôt que des intentions.", [
  ('galilee', '50% 30%', "Galilée", "L'Essayeur, 1623", "Mesurer.", "Il observe le ciel à la lunette et mesure la chute des corps : il demande *comment* plutôt que pourquoi.", "« Le livre de l'univers est écrit en langue mathématique. »"),
  ('descartes', '50% 30%', "Descartes", "Discours de la méthode, 1637", "Se donner une méthode.", "Évidence, analyse, synthèse, dénombrement : la science est une *recherche réglée* par la raison.", "Conduire ses pensées par ordre."),
  ('kant', '50% 80%', "Emmanuel Kant", "Critique de la raison pure, 1781", "Interroger en juge.", "L'esprit *organise* l'expérience par ses formes et ses concepts : la science est possible, mais elle porte sur les phénomènes.", "Le savant questionne la nature, il ne fait pas que l'écouter."),
 ]),
 ("Peut-on étudier l'homme comme une chose ?", "Oui pour une part, à condition de ne pas oublier qu'il donne un sens à ses actes.", [
  ('comte', '50% 30%', "Auguste Comte", "Cours de philosophie positive, 1830-1842", "Classer les sciences.", "Du plus simple au plus complexe, jusqu'à la *sociologie* : chaque science passe à l'état positif à son tour.", "« Science, d'où prévoyance ; prévoyance, d'où action. »"),
  ('durkheim', '50% 30%', "Émile Durkheim", "Les Règles de la méthode sociologique, 1895", "Observer du dehors.", "Un *fait social* est extérieur à l'individu et s'impose à lui. On l'étudie par l'observation et la comparaison.", "« Considérer les faits sociaux comme des choses. »"),
  ('dilthey', '50% 30%', "Wilhelm Dilthey", "Les sciences de l'esprit, 1894", "Comprendre de l'intérieur.", "Les actes humains ont un *sens* vécu, qu'on ne saisit pas comme la chute d'une pierre.", "« Nous expliquons la nature, nous comprenons la vie psychique. »"),
 ]),
 ("Qu'est-ce qui distingue une science ?", "Non la certitude, mais la capacité de se corriger.", [
  ('popper', '50% 30%', "Karl Popper", "La Logique de la découverte scientifique, 1934", "Pouvoir être réfutée.", "Un seul cygne noir suffit contre la loi. Une doctrine qui explique *tout* ne risque rien.", "La science apprend de ses erreurs."),
  ('bachelard', '50% 30%', "Gaston Bachelard", "La Formation de l'esprit scientifique, 1938", "Rompre avec l'opinion.", "La science se construit *contre* les images premières, ces obstacles épistémologiques.", "« Rien n'est donné. Tout est construit. »"),
  ('kuhn', '50% 30%', "Thomas Kuhn", "La Structure des révolutions scientifiques, 1962", "Changer de paradigme.", "Les savants travaillent dans un *cadre partagé*, jusqu'à ce qu'une révolution le remplace.", "La science a une histoire."),
 ]),
]
OEUVRES = [[
 ('archimede', '50% 30%', "Archimède pensif", "Domenico Fetti, 1620", "La pensée qui démontre", "Le savant réfléchit sur ses figures, le compas à portée de main.", "Euclide"),
 ('astronome', '50% 40%', "L'Astronome", "Vermeer, 1668", "Interroger le ciel", "La main sur le globe, un livre ouvert : la science devient un travail patient.", "Descartes"),
 ('inquisition', '50% 40%', "Galilée devant l'Inquisition", "Cristiano Banti, 1857", "Le savoir face à l'autorité", "Galilée debout face à ses juges : qui décide de ce qui est vrai ?", "Galilée"),
],[
 ('medicees', '50% 30%', "Les lunes de Jupiter", "Galilée, 1610", "Un fait qui dérange", "Nuit après nuit, des points changent de place : tout ne tourne pas autour de la Terre.", "Popper"),
 ('lavoisier', '50% 45%', "M. et Mme Lavoisier", "David, 1788", "La science outillée", "Des instruments et une balance d'un côté, la plume de l'autre : mesurer puis écrire.", "Bachelard"),
 ('salpetriere', '50% 40%', "Une leçon à la Salpêtrière", "André Brouillet, 1887", "L'homme objet d'étude", "Charcot présente une patiente à ses élèves. Freud suivit ses leçons.", "Durkheim"),
 ('solvay', '50% 60%', "Le congrès Solvay", "Photographie, 1927", "Chercher ensemble", "Einstein, Marie Curie, Heisenberg : la nouvelle physique se discute à plusieurs.", "Kuhn"),
]]
FIN = ("Une science se reconnaît à sa manière de prouver.",
 "Démontrer, mesurer, expérimenter, comprendre : chaque étape a gagné en rigueur en limitant sa question. Ce que la science laisse ouvert, le sens de nos actes, revient à la philosophie.")
