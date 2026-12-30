# Mode focus « Les mots, les auteurs, les œuvres » du chapitre 2 de philo de 1re année.
# Posé dans la page par : python3 outils/focus-philo/generer.py chapitre2
# Tout vient du cours. *mot* = mot clé en gras. Images : adresses depuis premiere_annee/philosophie/.
IMAGES = {
    'levinas': '../../deuxieme_annee/philosophie/images/focus-levinas.webp',
    'augustin': 'images/c2-p-augustin.webp',
    'pascal': '../../deuxieme_annee/philosophie/images/focus-pascal.webp',
    'maimonide': 'images/c2-p-maimonide.webp',
    'averroes': 'images/c2-p-averroes.webp',
    'thomas': 'images/c2-p-thomas.webp',
    'spinoza': '../../deuxieme_annee/philosophie/images/focus-spinoza.webp',
    'kant': '../../deuxieme_annee/philosophie/images/focus-kant.webp',
    'marx': 'images/c2-p-marx.webp',
    'nietzsche': 'images/c2-p-nietzsche.webp',
    'weber': '../../deuxieme_annee/philosophie/images/focus-weber.webp',
    'adam': 'images/c2-adam.webp',
    'moise': 'images/c2-moise.webp',
    'prodigue': 'images/c2-fils-prodigue.webp',
    'paul': 'images/c2-conversion-paul.webp',
    'biblio': 'images/c2-bibliotheque.webp',
    'triomphe': 'images/c2-triomphe-thomas.webp',
    'abbaye': 'images/c2-abbaye.webp',
}
Q = "Que doit la pensée aux trois monothéismes ?"
MOTS = [("Monothéisme", "La croyance en *un seul Dieu*, créateur et distinct du monde. La nature n'est plus divine, et l'homme reçoit une dignité particulière."),
 ("Révélation", "Une vérité *reçue* de Dieu et transmise par un texte. Elle pose à la raison une question : faut-il l'interpréter, et comment ?"),
 ("Sécularisation", "Des idées religieuses passent dans le monde *profane* (le droit, le travail, l'histoire) sans garder leur forme de foi.")]
QUESTIONS = [
 ("Qu'est-ce que l'homme devant Dieu ?", "Un être unique, qui cherche, et qui répond des autres.", [
  ('augustin', '50% 30%', "Augustin", "Les Confessions, vers 400", "La vérité habite l'intérieur.", "La recherche de Dieu passe par l'*intériorité*. Le mal est une *privation* de bien, et le temps se mesure dans la mémoire et l'attente.", "« Notre cœur est sans repos jusqu'à ce qu'il repose en toi. »"),
  ('pascal', '50% 25%', "Blaise Pascal", "Pensées, XVIIe siècle", "La raison a des bornes.", "Elle ne prouve ni ne réfute Dieu de façon décisive. Le *cœur* saisit les premiers principes et, pour le croyant, Dieu lui-même.", "« Le cœur a ses raisons que la raison ne connaît point. »"),
  ('levinas', '50% 30%', "Emmanuel Levinas", "XXe siècle", "Responsable d'autrui.", "Héritier de la Bible et de la philosophie, il fait de la *responsabilité* envers l'autre le point de départ de la pensée.", "L'autre m'oblige avant que je choisisse."),
 ]),
 ("La raison peut-elle s'accorder avec la foi ?", "Oui, mais de plusieurs façons.", [
  ('maimonide', '50% 30%', "Maïmonide", "Le Guide des égarés, vers 1190", "Interpréter avec la raison.", "Les images de la Bible sont des *métaphores*. De Dieu, on peut surtout dire ce qu'il n'est pas.", "La raison et la révélation ne peuvent se contredire."),
  ('averroes', '50% 30%', "Averroès", "Le Discours décisif, vers 1179", "Philosopher est un devoir.", "Le Coran invite à réfléchir : pour ceux qui le peuvent, étudier la philosophie est une *obligation*.", "« La vérité ne saurait contredire la vérité. »"),
  ('thomas', '50% 30%', "Thomas d'Aquin", "Somme théologique, 1266-1273", "La foi achève la raison.", "La raison prouve l'existence de Dieu et connaît la *loi naturelle* ; la révélation dit ce qui la dépasse sans la contredire.", "« La grâce ne détruit pas la nature, elle la perfectionne. »"),
 ]),
 ("Comment relire les textes ?", "Comme des textes, avec leur histoire, et avec une raison qui connaît ses limites.", [
  ('spinoza', '50% 25%', "Spinoza", "Traité théologico-politique, 1670", "La liberté de philosopher.", "Étudier la Bible dans sa langue et son époque : elle enseigne la *justice* et la charité, non la science.", "L'État doit laisser penser."),
  ('kant', '50% 80%', "Emmanuel Kant", "Critique de la raison pure, 1781-1787", "La foi après le savoir.", "La raison ne peut pas connaître Dieu : la religion devient surtout une affaire *morale*.", "« J'ai dû abolir le savoir afin d'obtenir une place pour la foi. »"),
 ]),
 ("Que reste-t-il dans le monde moderne ?", "Des critiques fortes, et des héritages profanes.", [
  ('marx', '50% 25%', "Karl Marx", "Critique de Hegel, 1844", "La religion console la misère.", "Elle exprime une souffrance réelle et l'endort : il faut changer la *société* qui la produit.", "« C'est l'opium du peuple. »"),
  ('nietzsche', '50% 30%', "Nietzsche", "Le Gai Savoir, 1882", "Dieu est mort.", "La culture ne croit plus vraiment, mais garde des *valeurs* venues de la foi. Il faut oser les examiner.", "Que faire de valeurs sans leur fondement ?"),
  ('weber', '50% 25%', "Max Weber", "L'Éthique protestante, 1904-1905", "Le monde désenchanté.", "La discipline religieuse de certains protestants a nourri le *capitalisme*, qui a continué sans la foi.", "Une idée survit à la croyance qui l'a portée."),
 ]),
]
OEUVRES = [[
 ('adam', '50% 50%', "La Création d'Adam", "Michel-Ange, vers 1511", "Une dignité reçue", "Les deux mains se tendent : l'homme est fait à l'image de Dieu sans être Dieu.", "Levinas"),
 ('moise', '50% 30%', "Moïse brisant les tables", "Rembrandt, 1659", "La Loi et la transgression", "Moïse lève les tables : le peuple a manqué à l'Alliance.", "Maïmonide"),
 ('prodigue', '50% 30%', "Le Retour du fils prodigue", "Rembrandt, vers 1668", "L'amour sans mérite", "Le père accueille le fils qui revient, avant toute explication.", "Augustin"),
],[
 ('paul', '50% 92%', "La Conversion de saint Paul", "Caravage, vers 1601", "Être saisi", "Jeté à terre, Paul reçoit la lumière les bras ouverts.", "Pascal"),
 ('biblio', '50% 40%', "Une bibliothèque à Bassorah", "al-Wasiti, 1237", "Lire et discuter", "Des lettrés devant des rayons de livres : la science se transmet en arabe.", "Averroès"),
 ('triomphe', '50% 40%', "Le Triomphe de saint Thomas", "Benozzo Gozzoli, XVe siècle", "Intégrer Aristote", "Thomas trône, ses livres ouverts, entre Aristote et Platon : la raison grecque au service de la foi.", "Thomas d'Aquin"),
 ('abbaye', '50% 60%', "L'Abbaye dans un bois de chênes", "Friedrich, 1809-1810", "Après la foi", "Des ruines gothiques dans le froid : un monde d'où la foi s'est retirée.", "Nietzsche"),
]]
FIN = ("Moins des réponses que des questions.",
 "La dignité, la personne, la conscience, le sens du temps, les limites de la raison : les trois monothéismes ont posé à la pensée des problèmes qu'elle travaille encore, même quand elle les critique.")
