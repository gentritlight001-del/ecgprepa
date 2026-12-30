# Mode focus « Les mots, les auteurs, les œuvres » du chapitre 4 de philo de 1re année.
# Posé dans la page par : python3 outils/focus-philo/generer.py chapitre4
# Tout vient du cours. *mot* = mot clé en gras. Images : adresses depuis premiere_annee/philosophie/.
IMAGES = {
    'bacon': '../../deuxieme_annee/philosophie/images/focus-bacon.webp',
    'pascal': '../../deuxieme_annee/philosophie/images/focus-pascal.webp',
    'condorcet': 'images/focus-condorcet.webp',
    'rousseau': '../../deuxieme_annee/philosophie/images/focus-rousseau.webp',
    'kant': '../../deuxieme_annee/philosophie/images/focus-kant.webp',
    'marx': '../../deuxieme_annee/philosophie/images/focus-marx.webp',
    'adorno': '../../deuxieme_annee/philosophie/images/focus-adorno.webp',
    'heidegger': '../../deuxieme_annee/philosophie/images/focus-heidegger.webp',
    'jonas': '../../deuxieme_annee/philosophie/images/focus-jonas.webp',
    'bergson': '../../deuxieme_annee/philosophie/images/focus-bergson.webp',
    'anders': 'images/focus-anders.webp',
    'frontispice': 'images/bacon-novum-organum.webp',
    'wright': 'images/wright-pompe-a-air.webp',
    'coalbrookdale': 'images/coalbrookdale.webp',
    'turner': 'images/turner-pluie-vapeur-vitesse.webp',
    'goya': 'images/goya-sommeil-de-la-raison.webp',
    'trinity': 'images/trinity.webp',
    'earthrise': 'images/earthrise.webp',
}
Q="L'essor technologique est-il un progrès de l'humanité ?"
MOTS=[("Progrès","Du latin progressus, « action d'avancer ». C'est un fait (on accumule) et une valeur (on va vers le mieux). Constater le premier ne prouve pas la seconde."),
 ("Technique","Du grec technè : des procédés réglés pour obtenir un résultat. Alliée à la science, elle devient technoscience et s'accélère : c'est l'essor technologique."),
 ("Les deux ensemble","Notre puissance grandit à coup sûr. Reste à savoir si la vie humaine devient meilleure : il faut pour cela juger les fins, et pas seulement les moyens.")]
# (image, position, nom, référence, thèse, texte, phrase à retenir)
QUESTIONS=[
 ("D'où vient l'idée que l'histoire avance ?","D'une science qui veut rendre la vie meilleure, et d'un savoir qui s'accumule.",[
  ('bacon','50% 25%',"Francis Bacon","Novum Organum, 1620","Savoir, c'est pouvoir.","La science ne sert pas à contempler : elle doit *améliorer la vie*. L'imprimerie, la poudre et la boussole ont changé la face du monde. Descartes reprend ce programme : nous rendre « comme *maîtres et possesseurs de la nature* ».","« On ne commande à la nature qu'en lui obéissant. »"),
  ('pascal','50% 25%',"Blaise Pascal","Préface pour le Traité du vide, vers 1651","L'humanité apprend comme un seul homme.","L'animal reste ce que la nature l'a fait. L'homme, lui, *garde et transmet ses acquis* : chaque génération part de ce qu'ont trouvé les précédentes. Les Anciens sont les premiers étages d'un édifice que les Modernes continuent.","« Un même homme qui subsiste toujours et qui apprend continuellement. »"),
  ('condorcet','50% 25%',"Condorcet","Esquisse d'un tableau historique des progrès de l'esprit humain, 1794","Le progrès n'a pas de terme.","Le savoir se transmet, la raison fait reculer les préjugés et l'histoire va vers *plus de liberté et d'égalité*. Il en attend la fin de l'inégalité entre les nations et le perfectionnement réel de l'homme.","La perfectibilité de l'homme est « réellement indéfinie »."),
 ]),
 ("Plus savant, l'homme devient-il meilleur ?","Pas forcément : les sciences avancent sans que les mœurs ni la justice suivent.",[
  ('rousseau','50% 65%',"Jean-Jacques Rousseau","Discours sur les sciences et les arts, 1750","Le savoir ne fait pas la vertu.","Le progrès des connaissances flatte la *vanité*, entretient le *luxe* et masque l'inégalité. En 1755, la *perfectibilité* devient aussi « la source de tous les malheurs de l'homme ».","« À mesure que nos sciences et nos arts se sont avancés à la perfection, nos âmes se sont corrompues. »"),
  ('kant','50% 80%',"Emmanuel Kant","Idée d'une histoire universelle, 1784","Cultivés, pas encore moralisés.","Nous sommes *cultivés* par l'art et la science, *civilisés* par les mœurs. Mais pour nous croire *moralisés*, « il manque encore beaucoup ». Le progrès n'est pas une loi : c'est une espérance et une *tâche*.","« Dans le bois tordu dont l'homme est fait, on ne peut rien tailler de tout à fait droit. »"),
  ('marx','50% 20%',"Karl Marx","Le Capital, 1867","Un progrès réel, mais pour qui ?","La bourgeoisie a créé des *forces productives* colossales. Mais la machine, au lieu d'alléger le travail, peut l'intensifier et rendre l'ouvrier étranger à son produit : c'est l'*aliénation*.","La question devient politique : qui contrôle la technique, et pour qui produit-on ?"),
 ]),
 ("La technique peut-elle se retourner contre l'homme ?","Oui, quand elle cesse d'être un outil et que les moyens commandent les fins.",[
  ('adorno','50% 25%',"Adorno et Horkheimer","Dialectique de la raison, 1944","La raison peut dominer au lieu de libérer.","Voulant libérer l'homme, les Lumières ont réduit la raison à un *instrument de domination*. La *raison instrumentale* calcule les moyens sans juger la fin : elle organise un transport de déportés comme un transport de marchandises.","« La terre entièrement éclairée resplendit sous le signe d'une triomphante calamité. »"),
  ('heidegger','50% 25%',"Martin Heidegger","La Question de la technique, 1953","La technique change notre regard.","Elle n'est pas un simple outil mais une manière de voir le monde, l'*arraisonnement* : tout devient un *stock disponible*, à exploiter. Le Rhin n'est plus un fleuve, mais un fournisseur d'énergie.","L'essence de la technique n'est « rien de technique »."),
  ('anders','50% 35%',"Günther Anders","L'Obsolescence de l'homme, 1956","Nous fabriquons plus que nous n'imaginons.","Nos produits, la bombe ou les machines, dépassent notre capacité à les imaginer et à en répondre : c'est le *décalage prométhéen*. Devant la perfection de ses machines, l'homme éprouve une *honte prométhéenne*.","On peut tuer des dizaines de milliers de personnes sans pouvoir se représenter autant de morts."),
 ]),
 ("Comment garder la maîtrise de notre puissance ?","En répondant de ses effets, et en lui donnant des fins.",[
  ('jonas','50% 25%',"Hans Jonas","Le Principe responsabilité, 1979","Répondre de l'avenir.","La technique peut détruire la vie sur Terre, et ses effets atteignent les *générations futures*. Quand ils sont incertains, il faut donner la priorité au pronostic de malheur : c'est l'*heuristique de la peur*.","« Agis de façon que les effets de ton action soient compatibles avec la permanence d'une vie authentiquement humaine sur Terre. »"),
  ('bergson','50% 25%',"Henri Bergson","Les Deux Sources de la morale et de la religion, 1932","Il manque des fins, pas des moyens.","Les moyens de l'homme ont grandi, mais pas encore la *sagesse* qui devrait les orienter. Le progrès ne manque pas de puissance : il manque de *fins*. Les trouver est une tâche morale, qu'aucune machine ne fera à notre place.","« Le corps agrandi attend un supplément d'âme. »"),
 ]),
]
# (image, position, titre, référence, idée, texte, à citer avec)
OEUVRES=[[
 ('frontispice','50% 30%',"Frontispice du Novum Organum","1620","Franchir les limites","Un navire dépasse les colonnes d'Hercule, bornes du monde des Anciens : la science augmentera.","Bacon"),
 ('wright','50% 40%',"La pompe à air","Wright of Derby, 1768","Fasciner et inquiéter","Autour d'une bougie, les uns admirent l'expérience sur l'oiseau, d'autres détournent les yeux ou pleurent.","Condorcet"),
 ('coalbrookdale','50% 55%',"Coalbrookdale la nuit","Loutherbourg, 1801","Prodige et enfer","Les hauts-fourneaux illuminent la vallée : le prodige d'une époque est aussi un paysage infernal.","Marx"),
],[
 ('turner','50% 50%',"Pluie, vapeur et vitesse","Turner, 1844","Le monde s'accélère","Un train surgit de la brume. Le chemin de fer, écrit Heine, « a tué l'espace ».","Heidegger"),
 ('goya','50% 35%',"Le Sommeil de la raison","Goya, vers 1797-1799","Quand la raison dort","Des monstres naissent du sommeil. Éveillée mais réduite au calcul, la raison peut en produire aussi.","Adorno et Horkheimer"),
 ('trinity','50% 50%',"L'essai Trinity","16 juillet 1945","Réussir et menacer","Le premier essai atomique réussit. Trois semaines plus tard, l'arme est utilisée à Hiroshima.","Anders"),
 ('earthrise','50% 40%',"Lever de Terre","Apollo 8, 1968","Une seule Terre","La technique qui mène à la Lune montre aussi une planète petite et fragile, dont il faut répondre.","Jonas"),
]]
FIN=("Un progrès de la puissance, oui. Un progrès de l'humanité, seulement si nous en répondons.",
 "Le progrès n'est pas une loi de l'histoire, c'est un projet. Il profite à tous et non à quelques-uns, il élargit la liberté au lieu d'asservir l'homme à ses moyens, et il reste soutenable pour les générations futures.")
