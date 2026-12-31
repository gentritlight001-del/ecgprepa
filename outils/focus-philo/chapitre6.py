# Mode focus « Les mots, les auteurs, les œuvres » du chapitre 6 de philo de 1re année.
# Posé dans la page par : python3 outils/focus-philo/generer.py chapitre6
# Tout vient du cours. *mot* = mot clé en gras. Images : adresses depuis premiere_annee/philosophie/.
P2 = '../../deuxieme_annee/philosophie/images/%s.webp'
IMAGES = {n: P2 % ('focus-' + n) for n in ('descartes', 'locke', 'hume', 'rousseau', 'kant', 'hegel', 'marx', 'nietzsche', 'freud', 'sartre', 'levinas', 'pascal')}
IMAGES.update({
    'pic': 'images/c6-p-pic.webp', 'montaigne': 'images/c6-p-montaigne.webp', 'beauvoir': 'images/c6-p-beauvoir.webp',
    'durer': 'images/c6-durer.webp', 'rembrandt': 'images/c6-rembrandt.webp',
    'vanite': P2 % 'temps-vanite', 'menines': P2 % 'art-menines', 'fenetre': P2 % 'conscience-fenetre',
    'narcisse': P2 % 'conscience-narcisse', 'desespere': P2 % 'conscience-desespere',
})
Q = "Qui dit « je » quand je dis « je » ?"
MOTS = [("Moi", "Ce que chacun prend pour *soi-même*, ce qui le distingue : un corps, une histoire, un caractère."),
 ("Sujet", "Celui qui pense et agit, à qui l'on *attribue* des actes. Le mot dit aussi qu'on est soumis à quelque chose."),
 ("Personne", "Le sujet reconnu comme *responsable*, qui a une dignité, des droits et des devoirs.")]
QUESTIONS = [
 ("Le moi, une nature ou une œuvre ?", "Il n'est pas donné tout fait : il se façonne, s'observe et se raconte.", [
  ('pic', '50% 30%', "Pic de la Mirandole", "Discours sur la dignité de l'homme, 1486", "Se sculpter.", "L'homme n'a ni place ni forme fixes : il peut *se faire*, vers la bête ou vers le divin.", "La dignité est dans le devenir."),
  ('montaigne', '50% 30%', "Montaigne", "Essais, 1580", "Peindre le passage.", "Le moi est *ondoyant* : on ne le fixe pas, on l'essaie. En parlant de soi, on parle de l'homme.", "« Que sais-je ? »"),
  ('rousseau', '50% 30%', "Rousseau", "Les Confessions, 1782", "Tout dire.", "Montrer un homme *dans toute la vérité de la nature* : la vérité de soi est dans le sentiment intérieur.", "Être soi contre les rôles."),
 ]),
 ("Puis-je être sûr de ce que je suis ?", "Que j'existe, oui ; ce que je suis, moins facilement.", [
  ('descartes', '50% 30%', "Descartes", "Méditations métaphysiques, 1641", "Une certitude.", "Même trompé, je suis : le sujet devient le *premier fondement*, une chose qui pense.", "« Je suis, j'existe. »"),
  ('pascal', '50% 30%', "Pascal", "Pensées, 1670", "Un moi introuvable.", "On n'aime que des *qualités* périssables : le moi qui les porterait échappe.", "« Le moi est haïssable. »"),
  ('hume', '50% 30%', "David Hume", "Traité de la nature humaine, 1739", "Un faisceau.", "Je ne me saisis jamais sans une perception : le moi est une unité *supposée*.", "Rien de fixe à découvrir."),
 ]),
 ("Qu'est-ce qui fait une personne ?", "La mémoire, l'autonomie, la reconnaissance.", [
  ('locke', '50% 30%', "John Locke", "Essai sur l'entendement humain, 1690", "Se souvenir.", "La personne s'étend aussi loin que sa *conscience* : la responsabilité suit la mémoire.", "Prince et savetier."),
  ('kant', '50% 80%', "Emmanuel Kant", "Anthropologie, 1798", "Dire « je ».", "Le *je* fait l'unité des représentations et fait de l'homme une personne, qui a une dignité.", "Une dignité, non un prix."),
  ('hegel', '50% 30%', "Hegel", "Phénoménologie de l'esprit, 1807", "Être reconnu.", "Une conscience de soi a besoin d'une autre : le serviteur se découvre par le *travail*.", "Pas de moi sans autrui."),
 ]),
 ("Suis-je maître chez moi ?", "Non tout à fait : la société, les instincts et l'inconscient parlent en moi.", [
  ('marx', '50% 30%', "Karl Marx", "L'Idéologie allemande, 1845-1846", "La vie d'abord.", "Mes idées portent la marque de ma place : l'*idéologie* se prend pour la vérité.", "La vie détermine la conscience."),
  ('nietzsche', '50% 30%', "Friedrich Nietzsche", "Par-delà bien et mal, 1886", "Ça pense.", "Le « je » est ajouté par la grammaire : il y a des *instincts* qui luttent.", "Deviens ce que tu es."),
  ('freud', '50% 30%', "Sigmund Freud", "Le Moi et le Ça, 1923", "Trois maîtres.", "Entre le *ça*, le *surmoi* et le monde, le moi négocie et gagne du terrain.", "« Pas maître dans sa maison. »"),
 ]),
 ("Que reste-t-il du sujet ?", "Une liberté située, une responsabilité, une histoire.", [
  ('sartre', '50% 30%', "Jean-Paul Sartre", "L'existentialisme est un humanisme, 1946", "Se faire.", "L'*existence précède l'essence* : ni nature ni inconscient n'excusent.", "Refuser la mauvaise foi."),
  ('beauvoir', '50% 30%', "Simone de Beauvoir", "Le Deuxième Sexe, 1949", "On le devient.", "La liberté existe dans une *situation* que les autres ont définie.", "Ni destin, ni liberté hors sol."),
  ('levinas', '50% 30%', "Emmanuel Levinas", "Autrement qu'être, 1974", "Répondre.", "Avant tout choix, je suis *responsable* de l'autre.", "« Me voici. »"),
 ]),
]
OEUVRES = [[
 ('durer', '50% 40%', "L'Autoportrait de 1500", "Albrecht Dürer", "L'artiste auteur", "De face, le regard droit, initiales et date : le peintre revendique son visage.", "Pic de la Mirandole"),
 ('rembrandt', '50% 30%', "Autoportrait âgé", "Rembrandt, vers 1659", "Le temps sur un visage", "Le même homme, des années après : changé et reconnaissable.", "John Locke"),
 ('vanite', '50% 40%', "Vanité", "Philippe de Champaigne", "Ce qui passe", "Une tulipe, un crâne, un sablier : les qualités du moi sont périssables.", "Pascal"),
],[
 ('menines', '50% 80%', "Les Ménines", "Velázquez, 1656", "Celui qui regarde", "Le peintre se montre en train de peindre ; nous occupons la place du modèle.", "Kant"),
 ('fenetre', '50% 40%', "Femme à la fenêtre", "Friedrich, 1822", "L'intériorité", "De dos, elle regarde dehors : nous ne voyons pas son visage, seulement son attention.", "Rousseau"),
 ('narcisse', '50% 10%', "Narcisse", "Le Caravage, vers 1598", "Le reflet", "Le moi épris de son image, qui n'est pas lui.", "Freud"),
 ('desespere', '50% 40%', "Le Désespéré", "Courbet, vers 1843-1845", "L'angoisse", "Les yeux écarquillés, les mains dans les cheveux : un homme face à lui-même.", "Sartre"),
]]
FIN = ("Le sujet n'est ni un roi ni une illusion : c'est une tâche.",
 "Connaître qu'on est fait par son corps, sa langue et son histoire n'empêche pas de répondre de ce qu'on en fait, et de tenir parole.")
