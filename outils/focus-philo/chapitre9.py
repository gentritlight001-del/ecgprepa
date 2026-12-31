# Mode focus « Les mots, les auteurs, les œuvres » du chapitre 9 de philo de 1re année.
# Posé dans la page par : python3 outils/focus-philo/generer.py chapitre9
# Tout vient du cours. *mot* = mot clé en gras. Images : adresses depuis premiere_annee/philosophie/.
P2 = '../../deuxieme_annee/philosophie/images/%s.webp'
IMAGES = {n: P2 % ('focus-' + n) for n in ('husserl', 'wittgenstein', 'heidegger', 'camus', 'sartre', 'levistrauss', 'rawls', 'jonas', 'arendt', 'popper')}
IMAGES.update({n: 'images/c9-p-%s.webp' % n for n in ('james', 'derrida', 'foucault', 'turing', 'latour')})
IMAGES.update({
    'foucault': 'images/c7-p-foucault.webp', 'saussure': P2 % 'focus-saussure', 'babel': P2 % 'culture-babel',
    'sisyphe': P2 % 'bonheur-sisyphe', 'vanite': P2 % 'temps-vanite', 'rosette': P2 % 'langage-rosette',
    'icare': P2 % 'technique-icare', 'angelus': 'images/c9-angelus.webp', 'bombe': 'images/c9-bombe.webp',
})
Q = "Après la fin des grandes certitudes, que peut encore la pensée ?"
MOTS = [("Phénoménologie", "La méthode qui *décrit* ce qui apparaît à la conscience, avant de l'expliquer."),
 ("Structure", "Un système de relations qui donne leur *sens* aux éléments, souvent à l'insu de ceux qui parlent."),
 ("Métarécit", "Un *grand récit* (progrès, révolution) censé donner son sens à toute l'histoire.")]
QUESTIONS = [
 ("Par où recommencer ?", "Décrire, clarifier ou éprouver.", [
  ('husserl', '50% 30%', "Edmund Husserl", "Recherches logiques, 1900", "Décrire.", "La conscience est toujours conscience *de quelque chose* : revenir aux choses mêmes.", "L'intentionnalité."),
  ('wittgenstein', '50% 30%', "Wittgenstein", "Recherches philosophiques, 1953", "Clarifier.", "Le sens d'un mot est son *usage* dans des jeux de langage.", "La philosophie soigne."),
  ('james', '50% 30%', "William James", "Le Pragmatisme, 1907", "Éprouver.", "Une idée vaut par les *différences* qu'elle fait dans l'expérience.", "Juger aux effets."),
 ]),
 ("Que faire de son existence ?", "Assumer un monde qu'on n'a pas choisi.", [
  ('heidegger', '50% 30%', "Heidegger", "Être et Temps, 1927", "Être au monde.", "Contre la vie du « *on* », l'angoisse de la mort rend l'homme à lui-même.", "Le Dasein."),
  ('camus', '50% 30%', "Albert Camus", "L'Homme révolté, 1951", "Se révolter.", "De l'absurde naît une révolte qui fonde une *solidarité* et refuse le meurtre.", "« Nous sommes. »"),
  ('sartre', '50% 30%', "Jean-Paul Sartre", "L'existentialisme est un humanisme, 1946", "Se faire.", "L'*existence précède l'essence* : je réponds de ce que je fais.", "La liberté située."),
 ]),
 ("Qui parle en nous ?", "Des règles que nous n'avons pas choisies.", [
  ('levistrauss', '50% 30%', "Lévi-Strauss", "Anthropologie structurale, 1958", "Des règles.", "Sous la variété des coutumes, des *structures* que personne n'a décidées.", "Échanger pour vivre."),
  ('foucault', '50% 30%', "Michel Foucault", "Les Mots et les Choses, 1966", "Des époques.", "Chaque époque fixe ce qui peut être *dit et tenu pour vrai*.", "Rien d'éternel."),
  ('derrida', '50% 30%', "Jacques Derrida", "De la grammatologie, 1967", "Déconstruire.", "Les couples hiérarchiques (parole / écriture) n'ont *rien de naturel*.", "Le sens reste ouvert."),
 ]),
 ("Comment bien agir ?", "Règles justes et responsabilité.", [
  ('rawls', '50% 30%', "John Rawls", "Théorie de la justice, 1971", "Le voile.", "Choisir les règles sans savoir *quelle place* on occupera.", "La justice équitable."),
  ('arendt', '50% 30%', "Hannah Arendt", "Condition de l'homme moderne, 1958", "Penser et agir.", "Le mal peut venir d'un homme qui *cesse de penser*.", "La banalité du mal."),
  ('jonas', '50% 30%', "Hans Jonas", "Le Principe responsabilité, 1979", "L'avenir.", "Nous répondons des *générations futures* et de la nature.", "Prudence technique."),
 ]),
 ("Que penser aujourd'hui ?", "Vérifier, distinguer, relier.", [
  ('popper', '50% 30%', "Karl Popper", "La Logique de la découverte, 1934", "Réfuter.", "Une théorie scientifique est celle qu'on peut *mettre à l'épreuve*.", "La vérité sans certitude."),
  ('turing', '50% 30%', "Alan Turing", "Les Machines peuvent-elles penser ?, 1950", "Le test.", "Si l'on ne distingue pas la machine d'un homme, pourquoi lui refuser la *pensée* ?", "Une question ouverte."),
  ('latour', '50% 30%', "Bruno Latour", "Nous n'avons jamais été modernes, 1991", "Relier.", "La séparation entre *nature et société* est démentie par nos problèmes.", "Penser les mélanges."),
 ]),
]
OEUVRES = [[
 ('babel', '50% 35%', "La Tour de Babel", "Brueghel, 1563", "Les langues mêlées", "Une tour inachevée où chacun parle sa langue : les jeux de langage sont multiples.", "Wittgenstein"),
 ('sisyphe', '50% 30%', "Sisyphe", "Titien, 1548-1549", "L'absurde", "Un effort sans fin, sous un rocher qui retombera toujours.", "Albert Camus"),
 ('vanite', '50% 40%', "Vanité", "Philippe de Champaigne", "Vers la mort", "Un crâne au centre : la finitude au cœur de l'existence.", "Heidegger"),
],[
 ('rosette', '50% 40%', "La pierre de Rosette", "Égypte, 196 av. J.-C.", "Des systèmes de signes", "Le même texte en trois écritures : on l'a déchiffré en comparant les différences.", "Lévi-Strauss"),
 ('icare', '50% 50%', "La Chute d'Icare", "D'après Brueghel", "La technique sans regard", "Icare tombe et personne ne le voit : les désastres lointains comptent aussi.", "Hans Jonas"),
 ('angelus', '50% 35%', "Angelus Novus", "Paul Klee, 1920", "L'ange de l'histoire", "Walter Benjamin y voit l'ange poussé vers l'avenir, les yeux sur les ruines.", "Hannah Arendt"),
 ('bombe', '50% 45%', "La bombe de Turing", "Bletchley Park, années 1940", "La machine qui calcule", "Des tambours qui testent des clés : la puissance du calcul avant la question du sens.", "Alan Turing"),
]]
FIN = ("La pensée n'a plus de système, mais elle n'a pas fini son travail.",
 "Décrire, clarifier, soupçonner, juger : chaque courant est un outil, et aucun ne dispense de penser par soi-même.")
