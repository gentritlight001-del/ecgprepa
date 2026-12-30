# Mode focus « Les mots, les auteurs, les œuvres » du chapitre 1 de philo de 1re année.
# Posé dans la page par : python3 outils/focus-philo/generer.py chapitre1
# Tout vient du cours. *mot* = mot clé en gras. Images : adresses depuis premiere_annee/philosophie/.
IMAGES = {
    'homere': 'images/c1-p-homere.webp',
    'sophocle': 'images/c1-p-sophocle.webp',
    'socrate': 'images/c1-p-socrate.webp',
    'platon': 'images/c1-p-platon.webp',
    'aristote': 'images/c1-p-aristote.webp',
    'epicure': 'images/c1-p-epicure.webp',
    'epictete': 'images/c1-p-epictete.webp',
    'seneque': 'images/c1-p-seneque.webp',
    'ciceron': 'images/c1-p-ciceron.webp',
    'nietzsche': 'images/c1-p-nietzsche.webp',
    'sweil': 'images/c1-p-sweil.webp',
    'athenes': 'images/c1-ecole-athenes.webp',
    'ulysse': 'images/c1-ulysse.webp',
    'oedipe': 'images/c1-oedipe.webp',
    'mort': 'images/c1-mort-socrate.webp',
    'caverne': 'images/c1-caverne.webp',
    'hercule': 'images/c1-hercule.webp',
    'catilina': 'images/c1-ciceron-catilina.webp',
}
Q = "Que devons-nous aux Grecs et aux Romains ?"
MOTS = [("Mythe et logos", "Le *muthos* est un récit qui donne du sens sans démontrer. Le *logos*, parole et raison, rend raison de ce qu'il dit et accepte la réfutation."),
 ("Mesure", "Savoir ce que l'on est et ce que l'on peut. Son contraire est l'*hubris*, la démesure de l'homme qui oublie sa condition."),
 ("Héritage", "Ce qui est reçu et repris : on hérite en *discutant*, non en répétant.")]
# (image, position, nom, référence, thèse, texte, phrase à retenir)
QUESTIONS = [
 ("Qu'apprend-on avant les philosophes ?", "Par les mythes et le théâtre : la place de l'homme, entre les dieux et la bête.", [
  ('homere', '50% 40%', "Homère", "L'Iliade et l'Odyssée, VIIIe siècle av. J.-C.", "Être grand, c'est tenir sa place d'homme.", "Les épopées sont l'*école de la Grèce*. Priam obtient d'Achille le corps de son fils ; Ulysse refuse l'immortalité de Calypso pour une *vie d'homme*.", "La mesure n'est pas la médiocrité : c'est la grandeur à hauteur d'homme."),
  ('sophocle', '50% 30%', "Sophocle", "Antigone, vers 441 av. J.-C.", "Deux lois peuvent se heurter.", "Antigone oppose au décret de Créon des *lois non écrites*. La tragédie ne tranche pas simplement : elle montre deux exigences légitimes et la *démesure* de qui n'écoute plus.", "La cité doit se laisser interroger."),
 ]),
 ("Comment chercher le vrai et le bien ?", "En interrogeant, en remontant aux principes, puis en observant.", [
  ('socrate', '50% 30%', "Socrate", "Apologie de Socrate (Platon), 399 av. J.-C.", "Examiner sa vie.", "Il n'écrit rien : il *interroge* ceux qui croient savoir, jusqu'à l'*aporie*, puis les aide à accoucher d'une pensée qui est la leur, la *maïeutique*.", "« Une vie sans examen ne vaut pas la peine d'être vécue. »"),
  ('platon', '50% 35%', "Platon", "La République, IVe siècle av. J.-C.", "Sortir de la caverne.", "Le monde sensible change sans cesse. La science vise les *Idées*, stables, et d'abord le *Bien*. La pensée monte des ombres à la lumière, puis redescend pour aider.", "Gouverner demande de connaître le juste, pas seulement de plaire."),
  ('aristote', '50% 30%', "Aristote", "Éthique à Nicomaque", "Le bonheur est une activité.", "La forme est dans les choses : il faut *observer*. Vivre bien, c'est agir selon la vertu, *juste milieu* acquis par habitude, avec la prudence et parmi des amis.", "« Une hirondelle ne fait pas le printemps. »"),
 ]),
 ("Comment vivre heureux ?", "En maîtrisant ses désirs et ses jugements.", [
  ('epicure', '50% 30%', "Épicure", "Lettre à Ménécée", "Le plaisir bien réglé.", "Le bonheur est *absence de douleur* et de trouble. Il faut trier ses désirs et ne plus craindre les dieux ni la mort.", "« Tant que nous existons, la mort n'est pas. »"),
  ('epictete', '50% 30%', "Épictète", "Manuel", "Ce qui dépend de nous.", "Nos *jugements* dépendent de nous ; le corps, les biens et la réputation n'en dépendent pas. La liberté consiste à s'attacher à ce qui est à soi.", "« Ce qui trouble les hommes, ce ne sont pas les choses, ce sont les jugements qu'ils portent sur les choses. »"),
  ('seneque', '50% 35%', "Sénèque", "Lettres à Lucilius, Ier siècle", "Le temps est à nous.", "Nous gaspillons le seul bien qui soit vraiment le nôtre. Se rendre maître de son *temps*, c'est commencer à vivre et à se posséder soi-même.", "La sagesse commence aujourd'hui, pas plus tard."),
 ]),
 ("Que nous reste-t-il d'eux ?", "Une culture, un droit et des textes que chaque époque relit.", [
  ('ciceron', '50% 30%', "Cicéron", "De la république, vers 51 av. J.-C.", "Une loi au-dessus des lois.", "La *droite raison*, commune à tous les hommes, permet de juger les lois des cités. Rome ajoute à la Grèce un *droit* précis et l'idée de chose publique.", "Toute loi n'est pas juste parce qu'elle est loi."),
  ('nietzsche', '40% 30%', "Nietzsche", "La Naissance de la tragédie, 1872", "La Grèce n'est pas que raison.", "La tragédie unit l'*apollinien* (la forme) et le *dionysiaque* (l'ivresse). Le rationalisme de Socrate aurait brisé cet équilibre.", "Hériter, c'est aussi contester l'image reçue."),
  ('sweil', '50% 25%', "Simone Weil", "L'Iliade ou le poème de la force, 1940-1941", "La force fait des hommes des choses.", "Relisant Homère pendant la guerre, elle montre que la *force* écrase les vaincus et enivre les vainqueurs : un texte ancien éclaire le présent.", "« Le vrai héros, le vrai sujet, le centre de l'Iliade, c'est la force. »"),
 ]),
]
OEUVRES = [[
 ('athenes', '50% 42%', "L'École d'Athènes", "Raphaël, 1509-1511", "La philosophie en dialogue", "Au centre, Platon montre le ciel et Aristote tend la main vers la terre : deux voies pour chercher le vrai.", "Aristote"),
 ('ulysse', '50% 45%', "Ulysse et les Sirènes", "Waterhouse, 1891", "Résister à la tentation", "Lié au mât, Ulysse entend le chant sans céder : la mesure se prévoit et s'organise.", "Homère"),
 ('oedipe', '50% 25%', "Œdipe et le Sphinx", "Ingres, 1808-1827", "Savoir sans se connaître", "Œdipe résout l'énigme sur l'homme, mais ignore qui il est lui-même.", "Sophocle"),
],[
 ('mort', '50% 38%', "La Mort de Socrate", "David, 1787", "Mourir pour examiner", "Socrate, la main levée, continue à enseigner au moment de prendre la coupe.", "Socrate"),
 ('caverne', '50% 46%', "L'Antre de Platon", "Saenredam, 1604", "Des ombres à la lumière", "Une foule regarde des silhouettes sur un mur, quelques-uns se tournent vers la lumière.", "Platon"),
 ('hercule', '50% 25%', "Le Choix d'Hercule", "Carrache, vers 1596", "Choisir sa vie", "Entre la Vertu, qui montre un chemin escarpé, et la Volupté, le héros doit choisir.", "Épictète"),
 ('catilina', '50% 70%', "Cicéron dénonce Catilina", "Maccari, 1889", "La parole au service de la cité", "Cicéron parle debout devant le Sénat ; Catilina est assis seul.", "Cicéron"),
]]
FIN = ("Une exigence plus qu'un trésor : donner ses raisons.",
 "Les Grecs et les Latins nous lèguent des mots, des institutions et des œuvres, mais d'abord une manière de questionner. L'héritier fidèle les discute, y compris quand ils se trompent.")
