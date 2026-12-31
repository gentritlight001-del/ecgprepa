# Mode focus « Les mots, les auteurs, les œuvres » du chapitre 8 de philo de 1re année.
# Posé dans la page par : python3 outils/focus-philo/generer.py chapitre8
# Tout vient du cours. *mot* = mot clé en gras. Images : adresses depuis premiere_annee/philosophie/.
P2 = '../../deuxieme_annee/philosophie/images/%s.webp'
IMAGES = {n: P2 % ('focus-' + n) for n in ('platon', 'aristote', 'kant', 'hume', 'hegel', 'benjamin', 'adorno')}
IMAGES.update({n: 'images/c8-p-%s.webp' % n for n in ('alberti', 'boileau', 'hugo', 'baudelaire', 'cezanne', 'kandinsky')})
IMAGES.update({
    'diderot': 'images/c7-p-diderot.webp', 'cite': 'images/c8-cite.webp', 'arcadie': 'images/c8-arcadie.webp',
    'horaces': 'images/c8-horaces.webp', 'liberte': P2 % 'liberte-delacroix', 'voyageur': P2 % 'morale-friedrich',
    'impression': P2 % 'art-port', 'compo': 'images/c8-compo.webp',
})
Q = "Que doit faire l'art : imiter, exprimer ou inventer ?"
MOTS = [("Mimèsis", "Le mot grec pour l'*imitation* : représenter le réel, que Platon suspecte et qu'Aristote défend."),
 ("Goût", "La faculté de *juger du beau* : affaire personnelle qui réclame pourtant l'accord des autres."),
 ("Avant-garde", "Un groupe qui veut *rompre* avec les règles reçues et annonce son programme par des manifestes.")]
QUESTIONS = [
 ("L'art est-il une imitation ?", "Copier le réel est suspect ou précieux, selon ce qu'on attend de lui.", [
  ('platon', '50% 30%', "Platon", "La République", "Une copie de copie.", "Le peintre imite l'objet, qui imite l'*idée* : l'image est loin du vrai.", "La méfiance."),
  ('aristote', '50% 30%', "Aristote", "Poétique", "Apprendre en imitant.", "L'imitation est naturelle et la tragédie *purifie* la pitié et la crainte.", "La catharsis."),
  ('alberti', '50% 30%', "Alberti", "De la peinture, 1435", "Une fenêtre.", "La *perspective* fait du tableau une ouverture réglée sur le monde.", "Peindre, c'est mesurer."),
 ]),
 ("Faut-il des règles ?", "La raison classique les défend, les modernes les brisent.", [
  ('boileau', '50% 30%', "Boileau", "L'Art poétique, 1674", "La raison.", "Unités, vraisemblance, clarté : la règle rend le beau *partageable*.", "« Aimez donc la raison. »"),
  ('hugo', '50% 30%', "Victor Hugo", "Préface de Cromwell, 1827", "La liberté.", "L'art doit mêler le *sublime et le grotesque*, comme la vie.", "À bas les unités."),
  ('cezanne', '50% 30%', "Paul Cézanne", "Lettre de 1904", "Reconstruire.", "Traiter la nature par le *cylindre, la sphère, le cône* : une règle nouvelle.", "La forme avant la copie."),
 ]),
 ("Qui juge du beau ?", "Le spectateur, mais pas n'importe comment.", [
  ('diderot', '50% 30%', "Denis Diderot", "Les Salons, à partir de 1759", "La critique.", "Juger les œuvres *devant le public*, avec ses émotions et ses raisons.", "Le critique naît."),
  ('hume', '50% 30%', "David Hume", "De la norme du goût, 1757", "Des juges exercés.", "La beauté est dans l'esprit, mais le goût s'*éduque* par la pratique et la comparaison.", "Ni règle ni caprice."),
  ('kant', '50% 80%', "Emmanuel Kant", "Critique de la faculté de juger, 1790", "Sans concept.", "Le beau plaît sans intérêt et réclame l'accord de *tous*.", "Le sublime nous grandit."),
 ]),
 ("Que doit montrer le peintre ?", "Son temps, puis sa propre nécessité.", [
  ('hegel', '50% 30%', "Hegel", "Cours d'esthétique", "L'idée sensible.", "L'art rend *visible l'idée*, mais n'est plus pour nous la plus haute vérité.", "Une chose du passé ?"),
  ('baudelaire', '50% 30%', "Baudelaire", "Le Peintre de la vie moderne, 1863", "Le présent.", "Tirer l'*éternel* du transitoire : la ville, la mode, la foule.", "La modernité."),
  ('kandinsky', '50% 30%', "Kandinsky", "Du spirituel dans l'art, 1911", "Sans objet.", "La couleur et la forme agissent d'elles-mêmes, par *nécessité intérieure*.", "Comme la musique."),
 ]),
 ("L'art à l'âge des machines ?", "Reproductible et marchand, il doit se redéfinir.", [
  ('benjamin', '50% 30%', "Walter Benjamin", "L'Œuvre d'art, 1936", "L'aura.", "La reproduction technique détruit la *présence unique* de l'œuvre, et la met à la portée de tous.", "Perte et chance."),
  ('adorno', '50% 30%', "Theodor Adorno", "La Dialectique de la raison, 1944", "L'industrie culturelle.", "Des produits *standardisés* qui distraient au lieu de libérer.", "Résister à la série."),
 ]),
]
OEUVRES = [[
 ('cite', '50% 55%', "La Cité idéale", "Italie, vers 1480", "La perspective parfaite", "Une place sans habitants où chaque ligne converge : le monde mis en ordre par l'œil.", "Alberti"),
 ('arcadie', '50% 45%', "Les Bergers d'Arcadie", "Poussin, vers 1638", "La mesure classique", "Des gestes calmes autour d'un tombeau : la mort pensée avec clarté.", "Boileau"),
 ('horaces', '50% 45%', "Le Serment des Horaces", "David, 1784-1785", "La grandeur antique", "Trois bras tendus, des lignes droites, un devoir sans hésitation.", "Denis Diderot"),
],[
 ('liberte', '50% 30%', "La Liberté guidant le peuple", "Delacroix, 1830", "Le mouvement romantique", "La couleur et le désordre de la barricade : l'histoire comme passion.", "Victor Hugo"),
 ('voyageur', '50% 40%', "Le Voyageur au-dessus de la mer de nuages", "Friedrich, vers 1818", "Le sublime", "Devant l'immensité, l'homme se sent petit et grand à la fois.", "Emmanuel Kant"),
 ('impression', '50% 50%', "Impression, soleil levant", "Monet, 1872", "L'instant", "Quelques touches pour un port dans la brume : voir avant de reconnaître.", "Baudelaire"),
 ('compo', '50% 50%', "Composition VIII", "Kandinsky, 1923", "L'art sans objet", "Cercles et lignes qui se répondent comme des notes de musique.", "Kandinsky"),
]]
FIN = ("L'art ne reproduit pas le monde : il apprend à le voir.",
 "Qu'il imite, exprime ou invente, une œuvre demande un regard : c'est pourquoi on discute du beau comme d'une chose qui nous concerne tous.")
