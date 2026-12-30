# Mode focus « Les mots, les auteurs, les œuvres » du chapitre 5 de philo de 1re année.
# Posé dans la page par : python3 outils/focus-philo/generer.py chapitre5
# Tout vient du cours. *mot* = mot clé en gras. Images : adresses depuis premiere_annee/philosophie/.
P2 = '../../deuxieme_annee/philosophie/images/%s.webp'
F = lambda n: P2 % ('focus-' + n)
IMAGES = {n: F(n) for n in ('mill', 'machiavel', 'hobbes', 'locke', 'rousseau', 'montesquieu', 'kant', 'tocqueville', 'marx', 'weber', 'arendt', 'rawls', 'hegel')}
IMAGES.update({
    'bodin': 'images/c5-p-bodin.webp',
    'constant': 'images/c5-p-constant.webp',
    'lorenzetti': P2 % 'etat-lorenzetti',
    'leviathan': P2 % 'etat-leviathan',
    'serment': P2 % 'etat-serment',
    'delacroix': P2 % 'liberte-delacroix',
    'declaration': 'images/c5-declaration.webp',
    'wagon': P2 % 'justice-wagon',
    'roosevelt': 'images/c5-roosevelt.webp',
})
Q = "De quel droit un pouvoir commande\u2011t\u2011il à des hommes libres ?"
MOTS = [("Légitimité", "Ce qui *mérite* d'être obéi, à distinguer de la légalité, qui est la simple conformité à la loi en vigueur."),
 ("Droit", "L'ensemble des règles qui peuvent être imposées par la contrainte. On distingue le droit *positif*, établi par les hommes, du droit *naturel*."),
 ("État", "L'autorité qui fait ces règles et les fait respecter sur un territoire. Il est *souverain* quand il a le dernier mot.")]
QUESTIONS = [
 ("D'où vient l'autorité de l'État ?", "Elle n'est plus reçue de la nature ou de Dieu : les hommes la fondent.", [
  ('machiavel', '50% 30%', "Machiavel", "Le Prince, 1532", "Regarder les faits.", "La politique a ses *règles propres* : la morale privée ne suffit pas à sauver une cité. La virtù affronte la fortune.", "Suivre la vérité effective des choses."),
  ('bodin', '50% 30%', "Jean Bodin", "Les Six Livres de la République, 1576", "Un dernier mot.", "Au milieu des guerres de Religion, il faut une *souveraineté* qui tranche au-dessus des camps.", "« La puissance absolue et perpétuelle d'une République. »"),
  ('hobbes', '50% 30%', "Thomas Hobbes", "Léviathan, 1651", "Sortir de la guerre.", "Dans l'état de nature, c'est la *guerre de chacun contre chacun* : on remet son pouvoir à un souverain pour vivre en sûreté.", "La sécurité d'abord."),
 ]),
 ("Obéir en restant libre ?", "Oui, si le pouvoir garantit les droits ou si l'on fait soi-même la loi.", [
  ('locke', '50% 30%', "John Locke", "Second traité du gouvernement civil, 1690", "Garantir des droits.", "La vie, la liberté et les biens existent avant l'État. Le pouvoir est un *dépôt* : s'il trahit, on peut lui résister.", "Un pouvoir limité par son but."),
  ('rousseau', '50% 30%', "Rousseau", "Du contrat social, 1762", "Se donner la loi.", "La *volonté générale* vise le bien commun : chacun est à la fois citoyen qui fait la loi et sujet qui la suit.", "« L'obéissance à la loi qu'on s'est prescrite est liberté. »"),
 ]),
 ("Comment retenir le pouvoir ?", "Par des institutions qui se contrôlent et des bornes que même le peuple ne franchit pas.", [
  ('montesquieu', '50% 30%', "Montesquieu", "De l'esprit des lois, 1748", "Séparer pour contrôler.", "Législatif, exécutif et judiciaire : réunis, ils ouvrent le *despotisme*.", "« Le pouvoir arrête le pouvoir. »"),
  ('mill', '50% 30%', "John Stuart Mill", "De la liberté, 1859", "Ne pas nuire.", "Même la majorité ne peut contraindre un individu que pour *empêcher de nuire à autrui* : son propre bien ne suffit pas.", "Une borne à la souveraineté du peuple."),
  ('kant', '50% 80%', "Emmanuel Kant", "Doctrine du droit, 1797", "Accorder les libertés.", "Le droit ne rend ni heureux ni vertueux : il fait *coexister* la liberté de chacun avec celle de tous.", "La contrainte protège la liberté."),
 ]),
 ("Et la société, face à l'État ?", "Elle a sa vie propre, ses conflits et ses risques.", [
  ('constant', '50% 30%', "Benjamin Constant", "Liberté des Anciens et des Modernes, 1819", "Deux libertés.", "Les Modernes tiennent à leur *indépendance privée* : ils ne doivent pas pour autant cesser de surveiller le pouvoir.", "La vie privée ne dispense pas de la politique."),
  ('tocqueville', '50% 30%', "Tocqueville", "De la démocratie en Amérique, 1835-1840", "Un despotisme doux.", "Des individus égaux et isolés peuvent laisser un pouvoir *tutélaire* tout régler. Les associations y résistent.", "La liberté peut se perdre sans violence."),
  ('marx', '50% 30%', "Karl Marx", "Manifeste du parti communiste, 1848", "Sous le droit, les classes.", "L'égalité devant la loi laisse l'*inégalité réelle* ; l'État sert la classe dominante.", "Un comité des affaires de la bourgeoisie."),
 ]),
 ("Qu'est-ce que l'État est devenu ?", "Une puissance qui peut protéger comme détruire.", [
  ('weber', '50% 30%', "Max Weber", "Le Métier et la vocation d'homme politique, 1919", "La violence légitime.", "L'État a le *monopole* de la contrainte reconnue, par tradition, charisme ou légalité.", "Pourquoi accepte-t-on d'obéir ?"),
  ('arendt', '50% 30%', "Hannah Arendt", "Les Origines du totalitarisme, 1951", "Le droit d'avoir des droits.", "Le totalitarisme veut remodeler l'homme par l'idéologie et la terreur ; les *apatrides* n'avaient plus aucun droit.", "Les droits ont besoin d'une communauté."),
  ('rawls', '50% 30%', "John Rawls", "Théorie de la justice, 1971", "Choisir sans se connaître.", "Derrière le *voile d'ignorance*, des libertés égales et des inégalités utiles aux plus mal lotis.", "Une justice sans privilège pour soi."),
 ]),
]
OEUVRES = [[
 ('lorenzetti', '50% 50%', "Le bon gouvernement", "Ambrogio Lorenzetti, 1338", "Avant Machiavel", "La fresque juge un gouvernement à sa justice : c'est ce regard moral que Machiavel écarte.", "Machiavel"),
 ('leviathan', '50% 25%', "Le Léviathan", "Frontispice de 1651", "Le corps de l'État", "Un géant fait de la foule des sujets, l'épée et la crosse en mains.", "Hobbes"),
 ('serment', '50% 40%', "Le Serment du Jeu de paume", "David, 1791", "Un peuple se constitue", "Les députés jurent de ne pas se séparer avant d'avoir donné une Constitution.", "Rousseau"),
],[
 ('delacroix', '50% 25%', "La Liberté guidant le peuple", "Delacroix, 1830", "Résister au pouvoir", "La révolte de juillet 1830 contre un roi qui attaquait les libertés.", "Locke"),
 ('declaration', '50% 10%', "La Déclaration de 1789", "Le Barbier, 1789", "Des droits écrits", "Le texte peint comme des tables de la loi.", "Montesquieu"),
 ('wagon', '50% 35%', "Le Wagon de troisième classe", "Daumier, vers 1864", "La société réelle", "Des voyageurs modestes, serrés et silencieux.", "Marx"),
 ('roosevelt', '50% 30%', "La Déclaration universelle", "Photographie, 1949", "L'universel affiché", "Eleanor Roosevelt présente le texte adopté en 1948.", "Arendt"),
]]
FIN = ("Un pouvoir n'est légitime que s'il peut répondre de ce qu'il exige.",
 "Fondé sur l'accord des hommes, limité par le droit, confronté à la société, l'État moderne reste une puissance à surveiller autant qu'à construire.")
