# Mode focus « Les mots, les auteurs, les œuvres » du chapitre 7 de philo de 1re année.
# Posé dans la page par : python3 outils/focus-philo/generer.py chapitre7
# Tout vient du cours. *mot* = mot clé en gras. Images : adresses depuis premiere_annee/philosophie/.
P2 = '../../deuxieme_annee/philosophie/images/%s.webp'
IMAGES = {n: P2 % ('focus-' + n) for n in ('kant', 'montesquieu', 'rousseau', 'adorno')}
IMAGES.update({n: 'images/c7-p-%s.webp' % n for n in ('fontenelle', 'bayle', 'voltaire', 'diderot', 'beccaria', 'gouges', 'herder', 'maistre', 'habermas', 'foucault')})
IMAGES.update({
    'condorcet': 'images/focus-condorcet.webp', 'frontispice': 'images/c7-frontispice.webp', 'orrery': 'images/c7-orrery.webp',
    'salon': 'images/c7-salon.webp', 'calas': 'images/c7-calas.webp', 'abolition': P2 % 'liberte-abolition',
    'voyageur': P2 % 'morale-friedrich', 'sommeil': P2 % 'morale-goya',
})
Q = "Suffit-il d'éclairer les hommes pour les libérer ?"
MOTS = [("Lumières", "Le mouvement qui soumet croyances et pouvoirs à l'*examen de la raison*, pour améliorer la vie des hommes."),
 ("Autonomie", "Penser et décider *par soi-même*, au lieu de suivre un tuteur : la sortie de la minorité."),
 ("Tolérance", "Laisser croire autrement, parce que nul n'est *assez certain* pour persécuter.")]
QUESTIONS = [
 ("Qu'est-ce que s'éclairer ?", "Vérifier les faits, puis oser juger soi-même.", [
  ('fontenelle', '50% 30%', "Fontenelle", "Histoire des oracles, 1687", "Vérifier d'abord.", "Des savants expliquent une *dent d'or* qui n'était qu'une feuille collée.", "Le fait avant la cause."),
  ('bayle', '50% 30%', "Pierre Bayle", "Pensées sur la comète, 1682", "Tout examiner.", "Ni les prodiges ni la tradition n'échappent à la *critique* ; des athées pourraient être honnêtes.", "La morale sans dogme."),
  ('kant', '50% 80%', "Emmanuel Kant", "Qu'est-ce que les Lumières ?, 1784", "Oser penser.", "Sortir d'une *minorité* due à la paresse et à la lâcheté, en raisonnant devant le public.", "« Sapere aude ! »"),
 ]),
 ("Contre quoi la raison se bat-elle ?", "Le fanatisme, le préjugé, la censure.", [
  ('voltaire', '50% 30%', "Voltaire", "Traité sur la tolérance, 1763", "Contre le fanatisme.", "De l'affaire Calas, il tire une défense de la *tolérance* : nous sommes tous faillibles.", "« Écrasez l'infâme ! »"),
  ('montesquieu', '50% 30%', "Montesquieu", "Lettres persanes, 1721", "Contre l'évidence.", "Le regard d'un *étranger* rend bizarres nos usages les plus naturels.", "« Comment peut-on être Persan ? »"),
  ('diderot', '50% 30%', "Denis Diderot", "L'Encyclopédie, 1751-1772", "Contre la censure.", "Diffuser les savoirs pour *changer la façon commune de penser*, y compris par les renvois.", "Former un public."),
 ]),
 ("Quel monde construire, et pour qui ?", "Des lois utiles et des droits pour tous.", [
  ('beccaria', '50% 8%', "Cesare Beccaria", "Des délits et des peines, 1764", "Punir utilement.", "La *torture* est absurde et la peine de mort contredit la loi qui interdit de tuer.", "Juger les supplices."),
  ('condorcet', '50% 30%', "Condorcet", "Sur les femmes, 1790", "Jusqu'au bout.", "Ou personne n'a de droits, ou *tous* ont les mêmes : femmes et esclaves compris.", "L'universel au mot."),
  ('gouges', '50% 30%', "Olympe de Gouges", "Déclaration des droits de la femme, 1791", "Et les femmes ?", "Elle reprend 1789 article par article et exige pour les femmes les *mêmes droits*.", "« Es-tu capable d'être juste ? »"),
 ]),
 ("Que leur reproche-t-on ?", "D'oublier le cœur, l'histoire et la diversité des peuples.", [
  ('rousseau', '50% 30%', "Rousseau", "Émile, 1762", "Le cœur d'abord.", "La *pitié* précède le raisonnement : on peut raisonner juste et rester insensible.", "« Conscience ! instinct divin. »"),
  ('herder', '50% 30%', "Herder", "Une autre philosophie de l'histoire, 1774", "Chaque peuple.", "Chaque nation a son *centre de bonheur* : on ne la juge pas avec les critères d'une autre.", "Contre l'orgueil du siècle."),
  ('maistre', '50% 30%', "Joseph de Maistre", "Considérations sur la France, 1797", "L'homme abstrait.", "On rencontre des Français, des Russes, mais jamais *l'homme* : l'universel est une fiction.", "La critique la plus dure."),
 ]),
 ("Que reste-t-il des Lumières ?", "Une raison à corriger, non à abandonner.", [
  ('adorno', '50% 30%', "Adorno et Horkheimer", "La Dialectique de la raison, 1944", "Le retournement.", "Réduite au *calcul des moyens*, la raison qui devait libérer organise la domination.", "La terre éclairée."),
  ('habermas', '50% 30%', "Jürgen Habermas", "Un projet inachevé, 1980", "Discuter.", "Corriger la raison qui calcule par une raison qui *s'explique* et cherche un accord.", "Continuer, non renier."),
  ('foucault', '50% 30%', "Michel Foucault", "Qu'est-ce que les Lumières ?, 1984", "Une attitude.", "Ni pour ni contre : garder la *critique* de ce que nous sommes.", "Refuser le chantage."),
 ]),
]
OEUVRES = [[
 ('frontispice', '50% 15%', "Frontispice de l'Encyclopédie", "Charles-Nicolas Cochin, 1764", "La Vérité dévoilée", "La Raison et la Philosophie tirent le voile de la Vérité, qui éclaire les arts et les sciences.", "Denis Diderot"),
 ('orrery', '50% 40%', "Le Planétaire", "Joseph Wright, 1766", "La science partagée", "Autour d'une lampe qui tient lieu de soleil, adultes et enfants apprennent le système solaire.", "Fontenelle"),
 ('salon', '50% 50%', "Le salon de Madame Geoffrin", "Lemonnier, 1812", "Le public éclairé", "Une lecture de Voltaire devant les savants et les écrivains : une scène imaginée après coup.", "Emmanuel Kant"),
],[
 ('calas', '50% 40%', "La malheureuse famille Calas", "D'après Carmontelle", "L'opinion contre l'injustice", "La gravure est vendue au profit de la famille : l'image défend la cause.", "Voltaire"),
 ('abolition', '50% 40%', "L'Abolition de l'esclavage", "Biard, 1849", "La promesse tenue tard", "La liberté annoncée aux esclaves en 1848, plus d'un demi-siècle après 1794.", "Condorcet"),
 ('voyageur', '50% 40%', "Le Voyageur au-dessus de la mer de nuages", "Friedrich, vers 1818", "Le sentiment", "Face à l'immensité, l'homme éprouve plus qu'il ne calcule : le romantisme.", "Rousseau"),
 ('sommeil', '50% 40%', "Le sommeil de la raison engendre des monstres", "Goya, 1799", "Sommeil ou rêve ?", "Les monstres viennent-ils d'une raison endormie, ou d'une raison qui rêve de tout ordonner ?", "Adorno et Horkheimer"),
]]
FIN = ("Les Lumières ne sont pas un héritage à conserver, mais un travail à reprendre.",
 "Éclairer ne suffit pas à libérer : encore faut-il que chacun puisse penser, qu'aucun ne soit oublié, et que la raison accepte d'être critiquée à son tour.")
