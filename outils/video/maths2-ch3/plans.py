"""Plans de la vidéo « le grand tableau » (chapitre 3 de maths de 2e année, parties 1 à 3).

c : cible(s) de la caméra (voir construire.py) ; b : bande de texte en bas de l'écran (une idée, deux lignes au plus) ;
v : texte de la voix off (écrit pour l'oreille : pas de symboles) ; l : mots de la voix qui allument les lignes de calcul.
"""
PLANS = [
# ═══ Ouverture ═══
dict(c='ouverture:1', b='',
     v="""Variables aléatoires à densité. Dans ce chapitre, une question simple : comment parler de probabilité quand une variable peut prendre
     toutes les valeurs d'un intervalle, une durée, une taille, une erreur de mesure, et que chaque valeur, prise seule, a une probabilité nulle ?
     La réponse tient en une phrase : les sommes de première année deviennent des aires sous une courbe. On va tout reprendre de zéro,
     partie par partie, avec les exercices de la colle neuf faits pas à pas."""),

# ═══ Partie 1 ═══
dict(c=['entete:1', 'idee:1'], b='',
     v="""Partie un : des probabilités qui deviennent des aires. Pour une variable continue, demander la probabilité qu'elle vaille exactement
     deux, ça n'a pas d'intérêt : la réponse est toujours zéro. On demande plutôt la probabilité de tomber dans un intervalle. Et cette probabilité,
     on va la lire comme une aire."""),
dict(c='1/carte:Définition · fonction de densité', b='Une densité : positive, presque partout continue, d\'aire totale égale à 1.',
     v="""Première définition : une fonction de densité. C'est une fonction f qui vérifie trois conditions. Un, elle est positive : sa courbe
     n'est jamais sous l'axe, puisqu'une aire négative ne peut pas être une probabilité. Deux, elle est continue, sauf peut-être en un nombre fini
     de points. Trois, l'aire totale sous sa courbe vaut un. Et regarde le petit tableau en dessous : tout ce que tu connais du discret a son
     équivalent. La somme des probabilités devient une intégrale, et la loi devient une densité."""),
dict(c='doc:Doc. 1', b='La probabilité de tomber entre \\(a\\) et \\(b\\), c\'est l\'aire colorée.',
     v="""Le document un montre l'idée centrale. La courbe, c'est la densité. Elle ne donne pas une probabilité à elle seule. Pour obtenir une
     probabilité, on choisit un intervalle, de a à b, et on regarde l'aire sous la courbe au-dessus de cet intervalle. Cette aire, c'est
     l'intégrale de f entre a et b."""),
dict(c=['1/carte:Propriété · deux premiers exemples', 'doc:Doc. 3'], b='',
     v="""Deux premiers exemples, qu'on retrouvera partout. À gauche, un plateau : la fonction vaut un sur b moins a entre a et b, et zéro ailleurs.
     À droite, une exponentielle : alpha fois e puissance moins alpha x pour x positif. Le plateau répartit la masse également ; l'exponentielle
     la concentre près de zéro. Ce seront la loi uniforme et la loi exponentielle."""),
dict(c='1/carte:Démonstration · \\(f\\) et', b='',
     v="""Vérifions que ce sont bien des densités, condition par condition. Elles sont positives. Elles sont continues, sauf en a et b pour le
     plateau, et en zéro pour l'exponentielle. Enfin l'aire totale : pour le plateau, c'est un rectangle de base b moins a et de hauteur un sur
     b moins a, donc un. Pour l'exponentielle, l'intégrale de zéro à A vaut un moins e puissance moins alpha A, qui tend vers un."""),
dict(c='1/carte:Exemple · trouver', b='On règle la constante pour que l\'aire totale fasse 1.',
     v="""Un exemple classique : trouver c pour que c sur un plus x carré soit une densité. La fonction est positive et continue. Il reste
     l'aire : l'intégrale de un sur un plus x carré, de moins A à A, vaut deux arc tangente de A, qui tend vers pi. Pour que l'aire fasse un,
     il faut c fois pi égale un : c égale un sur pi."""),
dict(c='1/note:piege', b='',
     v="""Premier piège : une densité n'est pas une probabilité. Elle peut dépasser un. La densité uniforme sur zéro un demi vaut deux, et ce n'est
     pas un problème. Seules les aires sont des probabilités."""),
dict(c='1/carte:Définition · X admet', b='\\(\\mathbb{P}(X \\in I) = \\int_I f\\) pour tout intervalle \\(I\\).',
     v="""Deuxième définition : une variable X admet pour densité f si, pour tout intervalle I, la probabilité que X tombe dans I est l'intégrale
     de f sur I. On dit alors que X est à densité. Retiens bien les mots pour tout intervalle : c'est la définition qu'on te demandera en colle."""),
dict(c='1/carte:Remarques#1', b='',
     v="""Trois remarques. L'intégrale sur un intervalle a toujours un sens, car l'intégrale sur toute la droite converge. Ensuite, une densité
     n'est jamais unique : la changer en quelques points ne change aucune aire. On dit donc une densité de X, jamais la densité. Enfin, toute
     densité est la densité d'au moins une variable : un énoncé peut écrire « soit X une variable de densité f »."""),
dict(c='doc:Doc. 2', b='Un point n\'a pas d\'aire : \\(\\mathbb{P}(X = a) = 0\\).',
     v="""Le document deux explique pourquoi la probabilité d'une valeur précise est nulle. On resserre l'intervalle autour du point a : l'aire
     passe d'environ zéro virgule trente-sept, à zéro virgule treize, puis à zéro. Au-dessus d'un seul point, il n'y a qu'un trait, et un trait
     n'a pas d'aire."""),
dict(c='1/carte:Exemple · \\(\\mathbb{P}', b='',
     v="""Un calcul pour s'entraîner : X a pour densité deux e puissance moins deux x sur les réels positifs. La probabilité que X soit entre zéro
     et un, c'est l'intégrale de zéro à un de cette fonction. Une primitive est moins e puissance moins deux x. On trouve un moins e puissance
     moins deux, environ zéro virgule quatre-vingt-six."""),
dict(c=['1/carte:Théorème · la fonction de répartition', 'doc:Doc. 4'], b='\\(F_X(x)\\) est l\'aire à gauche de \\(x\\).',
     v="""La fonction de répartition, F de X de x, c'est la probabilité que X soit inférieure ou égale à x. Pour une variable à densité, c'est donc
     l'aire sous la courbe, à gauche de x. Regarde le document quatre : en haut, l'aire colorée ; en bas, sa valeur. Quand x avance, l'aire
     grossit : F monte de zéro à un, sans jamais sauter. Et la pente de F en x, c'est la hauteur de la densité : F prime égale f."""),
dict(c=['1/carte:Théorème · propriétés des variables', '1/carte:Démonstration · un point'], b='Pour une variable à densité, les bornes ne comptent pas.',
     v="""Conséquence directe : la probabilité que X soit égale à a est nulle, et les quatre intervalles de a à b, ouverts ou fermés, ont la même
     probabilité, F de b moins F de a. La preuve est à droite : un point est l'intervalle de a à a, d'aire nulle, donc on peut ajouter ou retirer
     les bornes sans rien changer."""),
dict(c='1/carte:Exemple · la fonction de répartition de', b='',
     v="""Exemple : la densité un sur pi fois un plus x carré. Elle est continue sur tout R, donc F est sa primitive qui tend vers zéro en moins
     l'infini. Une primitive est un sur pi arc tangente de x, et l'arc tangente tend vers moins pi sur deux. On obtient F de x égale un sur pi arc
     tangente de x, plus un demi."""),
dict(c='1/carte:Remarques · discrète', b='',
     v="""Attention à ne pas mélanger les deux mondes. Une variable discrète n'est jamais à densité : la somme de ses probabilités ponctuelles
     vaudrait zéro au lieu de un. Et pour une variable discrète, les bornes comptent : pour une Bernoulli de paramètre un demi, la probabilité
     d'être dans zéro un fermé à droite vaut un demi, mais dans l'ouvert, elle vaut zéro."""),
dict(c=['1/carte:Théorème · caractérisation', '1/carte:Méthode · montrer'], b='Densité \\(\\iff F_X\\) continue et \\(\\mathscr{C}^1\\) sauf en un nombre fini de points.',
     v="""Comment savoir si une variable est à densité ? On regarde sa fonction de répartition. X est à densité si et seulement si F est continue
     partout, et de classe C un sauf en un nombre fini de points. Alors, en dérivant F, on obtient une densité. La méthode tient en trois gestes :
     calculer F, vérifier sa continuité et sa dérivabilité, puis dériver."""),
dict(c=['1/carte:Exemple · \\(F_X(x) = 0\\)', 'doc:Doc. 4 bis'], b='',
     v="""Exemple : F vaut zéro, puis x carré entre zéro et un, puis un. Aux raccords, zéro au carré fait zéro, un au carré fait un : pas de saut.
     F est de classe C un partout sauf en zéro et en un, les deux coins du dessin. En dérivant, on trouve la densité deux x sur zéro un. Et on
     vérifie : l'intégrale de deux x entre zéro et un vaut bien un."""),
dict(c=['1/carte:Théorème · densité et fonction de répartition', '1/carte:Remarques · deux'], b='',
     v="""La loi d'une variable à densité est entièrement déterminée par une densité, ou par sa fonction de répartition. Deux variables avec la
     même densité, ou la même fonction de répartition, ont la même loi. Deux lacunes, en revanche : les variables à densité ne forment pas un
     espace vectoriel, et une fonction de X n'est pas toujours à densité. Il faut le démontrer à chaque fois."""),
dict(c=['1/carte:Théorème · loi de', 'doc:Doc. 6'], b='\\(f_{aX+b}(y) = \\frac{1}{|a|} f_X\\big(\\frac{y-b}{a}\\big)\\)',
     v="""Premier transfert de loi : a X plus b, avec a non nul. Sa densité est un sur valeur absolue de a, fois f de X en y moins b sur a. Cas
     particulier : moins X a pour densité f de moins x, c'est un miroir, comme le montre le document six. Et l'exemple : deux X plus un étire le
     plateau de un sur zéro un en un plateau de un demi sur un trois. On étire de deux, la hauteur est divisée par deux, l'aire reste un."""),
dict(c='1/carte:Démonstration · loi de', b='Si \\(a < 0\\), diviser par \\(a\\) retourne l\'inégalité.',
     v="""La preuve passe par la fonction de répartition. Si a est positif, a X plus b inférieur à y équivaut à X inférieur à y moins b sur a.
     Si a est négatif, diviser par a retourne l'inégalité, et on obtient un moins F. On dérive dans les deux cas : on tombe sur un sur valeur
     absolue de a."""),
dict(c=['1/carte:Exemple · un transfert non affine', 'doc:Doc. 5'], b='Transfert de loi : calculer \\(F_{\\varphi(X)}\\), puis dériver.',
     v="""Un transfert non affine : X égale U au carré, avec U uniforme sur zéro un. D'abord, où vit X ? Entre zéro et un. Ensuite, pour x dans
     zéro un, U carré inférieur à x signifie U entre moins racine de x et racine de x, et comme U est positive, la probabilité vaut racine de x.
     On dérive : la densité est un sur deux racine de x. Elle monte vers l'infini près de zéro, mais son aire reste égale à un."""),
dict(c='1/note:retenir', b='',
     v="""À retenir de la partie un : une densité est positive, d'aire totale un. Les probabilités sont des aires, la fonction de répartition est
     l'aire à gauche de x, et chaque point a une probabilité nulle. Pour la loi d'une fonction de X : on calcule sa fonction de répartition, puis
     on dérive."""),

# ═══ Partie 2 ═══
dict(c=['entete:2', 'idee:2'], b='',
     v="""Partie deux : quatre lois à connaître par cœur. La loi uniforme, où aucune valeur n'est privilégiée ; la loi exponentielle, une durée de
     vie sans usure ; la loi gamma ; et la loi normale, la célèbre courbe en cloche. Pour chacune : sa densité, l'allure de sa courbe, et ce
     qu'elle modélise. On fera en route les exercices un, deux et trois de la colle."""),
dict(c=['2/carte:Définition · loi uniforme', '2/carte:Théorème · fonction de répartition de#1'], b='Uniforme sur \\([a,b]\\) : densité \\(\\frac{1}{b-a}\\) sur le segment.',
     v="""La loi uniforme sur a b. Sa densité vaut un sur b moins a sur le segment, zéro ailleurs. Pourquoi cette hauteur ? Parce que l'aire du
     rectangle, base b moins a fois hauteur, doit faire un. Sa fonction de répartition vaut zéro avant a, x moins a sur b moins a entre a et b,
     puis un. C'est une question de cours de la colle : il faut savoir l'écrire et la dessiner."""),
dict(c=['doc:Doc. 7', '2/carte:Exemple · attendre'], b='Probabilité proportionnelle à la longueur.',
     v="""Le dessin : un plateau pour la densité, une rampe pour la fonction de répartition. Et un exemple concret : un bus passe toutes les dix
     minutes, on arrive au hasard. L'attente suit la loi uniforme sur zéro dix. La probabilité d'attendre entre deux et cinq minutes vaut F de
     cinq moins F de deux, soit trois dixièmes. La probabilité est proportionnelle à la longueur de l'intervalle."""),
dict(c=['2/carte:En Python · la fonction random', '2/carte:Remarques · des nombres'], b='<code style="font-family: JetBrains Mono">rd.random()</code> simule \\(U \\hookrightarrow \\mathscr{U}([0,1])\\).',
     v="""En Python, la fonction random de numpy point random renvoie un réel de zéro un. Lancée un grand nombre de fois, elle remplit chaque
     quart de l'intervalle à peu près un quart du temps : elle simule une variable uniforme sur zéro un. En réalité, ces nombres sont
     pseudo-aléatoires : la machine les calcule, mais la suite ne se répète qu'au bout d'un nombre de plus de six mille chiffres."""),
dict(c='2/carte:Méthode · simuler', b='Uniforme sur \\([a,b]\\) : <code style="font-family: JetBrains Mono">a + (b - a) * rd.random()</code>',
     v="""Trois simulations à savoir écrire. Bernoulli : random inférieur à p est un succès de probabilité p, car la probabilité que U soit
     inférieure à p vaut p. Binomiale : on compte les succès de n tirages. Et l'uniforme sur a b : a plus b moins a fois random. C'est la loi
     de a plus b moins a fois U, un transfert affine de la partie un. Cette dernière ligne est demandée en colle."""),
dict(c=['2/carte:Définition · loi exponentielle', '2/carte:Théorème · fonction de répartition de#2'], b='\\(\\mathbb{P}(X > x) = e^{-\\alpha x}\\) pour \\(x \\geq 0\\).',
     v="""La loi exponentielle de paramètre alpha modélise une durée : un appel téléphonique, la vie d'un composant, celle d'un atome radioactif.
     Sa densité vaut alpha e puissance moins alpha x sur les positifs. Sa fonction de répartition vaut un moins e puissance moins alpha x. Et la
     formule la plus utile, c'est le complémentaire : la probabilité que X dépasse x vaut e puissance moins alpha x."""),
dict(c='doc:Doc. 8', b='',
     v="""Le rôle de alpha. Avec un grand alpha, la densité part de haut, puisqu'elle vaut alpha en zéro, et chute vite : les durées sont courtes.
     Avec un petit alpha, la masse s'étale vers la droite : les durées sont longues. Les fonctions de répartition montrent la même chose : plus
     alpha est grand, plus elles montent vite vers un."""),
dict(c='2/carte:Théorème · lien entre', b='Changer \\(\\alpha\\), c\'est changer d\'unité de temps.',
     v="""Toutes les lois exponentielles se ressemblent : X suit la loi exponentielle de paramètre alpha si et seulement si alpha X suit la loi
     exponentielle de paramètre un. La preuve : la probabilité que alpha X soit inférieure à x, c'est la probabilité que X soit inférieure à x
     sur alpha, soit un moins e puissance moins x. Changer alpha, c'est seulement changer d'unité de temps."""),
dict(c=['2/carte:Théorème · la loi exponentielle est sans', 'doc:Doc. 9'], b='Sans mémoire : avoir tenu \\(t\\) ne change rien.',
     v="""La propriété phare : la loi exponentielle est sans mémoire. Sachant que X a dépassé t, la probabilité qu'elle dépasse encore t plus h
     est la même que la probabilité de dépasser h au départ. Sur le document neuf : la part de l'aire foncée dans toute l'aire au-delà de t vaut
     e puissance moins alpha h, quel que soit t. Et c'est même la seule loi à densité qui ait cette propriété."""),
dict(c=['2/carte:Remarques · ce que', '2/carte:Exemple · un composant'], b='',
     v="""Concrètement : un composant qui a déjà tenu cinq cents heures, avec une durée de vie exponentielle de moyenne mille heures, a autant de
     chances de tenir mille heures de plus qu'un composant neuf : e puissance moins un, environ trente-sept pour cent. Il ne s'use pas. Du côté
     discret, c'est la loi géométrique qui a cette propriété."""),
dict(c='enonce:1', b='',
     v="""Exercice un de la colle : démontrer qu'une variable de loi exponentielle est sans mémoire. On fixe t et h positifs, et on veut deux
     choses : que la probabilité de dépasser t soit non nulle, et que la probabilité conditionnelle vaille la probabilité de dépasser h. On y va
     étape par étape."""),
dict(c='etape:1.1', b='', l=['contraire', 'répartition', 'formule'],
     v="""Étape un : écrire la probabilité que X dépasse x. On passe par l'événement contraire : un moins la probabilité que X soit inférieure à x.
     C'est un moins la fonction de répartition, un moins un moins e puissance moins alpha x. Il reste la formule qu'on va utiliser :
     e puissance moins alpha x."""),
dict(c='etape:1.2', b='On ne conditionne que par un événement de probabilité non nulle.',
     v="""Étape deux : la probabilité de dépasser t vaut e puissance moins alpha t, qui est strictement positive. On a donc le droit de
     conditionner par cet événement. C'est pour cela que l'énoncé le demande."""),
dict(c='etape:1.3', b='',
     v="""Étape trois : simplifier l'intersection. Comme h est positif, dépasser t plus h, c'est en particulier dépasser t. Le premier événement
     est inclus dans le second, et leur intersection est simplement l'événement X supérieur à t plus h."""),
dict(c='etape:1.4', b='Le facteur \\(e^{-\\alpha t}\\) se simplifie : \\(t\\) disparaît.', l=['définition', 'quotient', 'retrouve'],
     v="""Étape quatre : par définition, la probabilité conditionnelle est le quotient des deux probabilités. Ce quotient vaut e puissance moins
     alpha t plus h, sur e puissance moins alpha t, c'est-à-dire e puissance moins alpha h. Et on retrouve la probabilité de dépasser h.
     Le temps t a disparu : c'est exactement ce que veut dire sans mémoire."""),
dict(c=['concl:1', 'piege-exo:1'], b='',
     v="""Conclusion : la loi exponentielle est sans mémoire. Le piège : écrire que la probabilité de dépasser x vaut un moins e puissance moins
     alpha x. Ça, c'est la fonction de répartition, pas son complémentaire. Et on ne demande pas la réciproque."""),
dict(c='enonce:2', b='',
     v="""Exercice deux de la colle : U est uniforme sur zéro un, à valeurs dans zéro un ouvert en un, et on pose Y égale moins un sur alpha,
     logarithme de un moins U. On veut montrer que Y suit la loi exponentielle de paramètre alpha. C'est un transfert de loi : on va appliquer
     la méthode de la partie un."""),
dict(c='etape:2.1', b='Avant tout calcul de loi : où vit la variable ?',
     v="""Étape un : où vit Y ? U ne vaut jamais un, donc un moins U est strictement positif, et le logarithme existe. Un moins U est au plus
     égal à un, donc son logarithme est négatif, et en multipliant par moins un sur alpha, Y est positive."""),
dict(c='etape:2.2', b='',
     v="""Étape deux, le cas facile : si x est négatif, la probabilité que Y soit inférieure à x est nulle, puisque Y est toujours positive."""),
dict(c='etape:2.3', b='Ligne 2 : on multiplie par \\(-\\alpha < 0\\), l\'inégalité se retourne.', l=['remplace', 'retourne', 'exponentielle', 'isole', 'répartition'],
     v="""Étape trois, le cœur du calcul, pour x positif. On remplace Y par son expression. Puis on multiplie par moins alpha, un nombre négatif :
     l'inégalité se retourne. On applique ensuite l'exponentielle, qui est croissante : le sens reste. On isole U. Et on conclut avec la fonction
     de répartition de U, qui vaut u sur zéro un : on obtient un moins e puissance moins alpha x."""),
dict(c='etape:2.4', b='La fonction de répartition caractérise la loi.',
     v="""Étape quatre : on reconnaît la fonction de répartition de la loi exponentielle de paramètre alpha. Elle est continue, de classe C un sauf
     en zéro : Y est à densité. Et comme la fonction de répartition caractérise la loi, Y suit bien la loi exponentielle."""),
dict(c='etape:2.5', b='',
     v="""Étape cinq, la simulation en Python : moins logarithme de un moins random, divisé par alpha. Random simule U, on applique la même
     formule. C'est la méthode d'inversion : on retourne la fonction de répartition de la loi voulue."""),
dict(c=['concl:2', 'piege-exo:2'], b='',
     v="""Conclusion : on sait simuler une loi exponentielle avec random. Le piège : écrire logarithme de U. Random peut renvoyer zéro, et
     logarithme de zéro n'existe pas. Avec un moins U, aucun risque, car U ne vaut jamais un."""),
dict(c=['2/carte:Définition · loi gamma', 'doc:Doc. 10'], b='\\(\\nu = \\frac12\\), \\(1\\), \\(2\\) : trois allures à savoir tracer.',
     v="""La loi gamma de paramètre nu. Sa densité vaut un sur gamma de nu, fois x puissance nu moins un, fois e puissance moins x, pour x positif.
     On divise par gamma de nu justement pour que l'aire fasse un. Trois allures à savoir tracer en colle : pour nu égale un demi, la courbe
     monte à l'infini en zéro ; pour nu égale un, c'est e puissance moins x, la loi exponentielle de paramètre un ; pour nu égale deux, x e
     puissance moins x, qui part de zéro et culmine en un."""),
dict(c=['2/carte:Remarques#2', '2/carte:Exemple · la fonction de répartition de'], b='',
     v="""En général, on ne sait pas écrire la fonction de répartition de la loi gamma sans intégrale. Sauf pour nu entier, par exemple nu égale
     deux : une intégration par parties donne F de x égale un moins un plus x, fois e puissance moins x."""),
dict(c=['2/carte:Définition · loi normale centrée', 'doc:Doc. 11'], b='95 % de l\'aire de la cloche est entre \\(-2\\) et \\(2\\).',
     v="""La loi normale centrée réduite. Sa densité, phi, vaut un sur racine de deux pi, fois e puissance moins x carré sur deux : c'est la
     courbe en cloche, symétrique, de maximum environ zéro virgule quarante. Sa fonction de répartition s'appelle grand phi : elle monte en S et
     vaut un demi en zéro. On ne peut pas l'écrire sans intégrale. Et la cloche devient vite très petite : quatre-vingt-quinze pour cent de
     l'aire est entre moins deux et deux."""),
dict(c=['2/carte:Théorème · deux propriétés', '2/carte:En Python · valeurs'], b='',
     v="""Deux propriétés de grand phi, que l'exercice trois va démontrer. Grand phi de moins x égale un moins grand phi de x. Et la probabilité
     que valeur absolue de X soit inférieure à x vaut deux grand phi de x moins un. En Python, scipy point special donne ndtr pour grand phi,
     et ndtri pour sa réciproque : on trouve par exemple que quatre-vingt-dix pour cent de l'aire est entre moins un virgule soixante-quatre et
     un virgule soixante-quatre."""),
dict(c='enonce:3', b='',
     v="""Exercice trois de la colle : démontrer et illustrer ces deux relations. Tout va venir d'une seule observation, la symétrie de la
     cloche."""),
dict(c='etape:3.1', b='La densité \\(\\varphi\\) est paire.',
     v="""Étape un : la densité phi est paire. Phi de moins t égale phi de t, puisque moins t au carré, c'est t au carré. La cloche est
     symétrique par rapport à l'axe des ordonnées."""),
dict(c='etape:3.2', b='', l=['définition', 'pose', 'paire'],
     v="""Étape deux : par définition, grand phi de moins x est l'intégrale de phi de moins l'infini à moins x. On pose u égale moins t : les bornes
     deviennent x et plus l'infini. Et comme phi est paire, phi de moins u égale phi de u."""),
dict(c='etape:3.3', b='Aire à droite de \\(x\\) = aire totale − aire à gauche.', l=['chasles', 'totale'],
     v="""Étape trois : par la relation de Chasles, l'aire à droite de x, c'est l'aire totale moins l'aire à gauche. Et l'aire totale vaut un :
     on obtient un moins grand phi de x."""),
dict(c='etape:3.4', b='', l=['signifie', 'borne', 'remplace'],
     v="""Étape quatre, la seconde relation. Valeur absolue de X inférieure à x signifie que X est entre moins x et x. C'est grand phi de x moins
     grand phi de moins x : la borne ne compte pas, puisque la probabilité d'un point est nulle. On remplace grand phi de moins x par un moins
     grand phi de x, et on trouve deux grand phi de x moins un."""),
dict(c='etape:3.5', b='',
     v="""Étape cinq : l'illustration. À gauche, par symétrie, l'aire en rouge à gauche de moins x est égale à l'aire en bleu à droite de x. À
     droite, l'aire du milieu, c'est un moins les deux queues : un moins deux fois un moins grand phi de x."""),
dict(c='concl:3', b='',
     v="""Conclusion de l'exercice trois : grand phi de moins x égale un moins grand phi de x pour tout réel x, et pour x positif, la probabilité
     que valeur absolue de X soit inférieure à x vaut deux grand phi de x moins un."""),
dict(c=['2/carte:Définition · loi normale \\(\\mathscr{N}(\\mu', 'doc:Doc. 12'], b='Changer \\(\\mu\\) déplace la cloche, changer \\(\\sigma\\) l\'étale.',
     v="""La loi normale générale, de paramètres mu et sigma carré. C'est la même cloche, centrée en mu, et d'autant plus étalée que sigma est
     grand. Sa densité vaut un sur sigma racine de deux pi, fois exponentielle de moins x moins mu au carré, sur deux sigma carré. Le changement
     de variable t égale x moins mu sur sigma la ramène à la cloche centrée réduite."""),
dict(c='2/carte:Exemple · calculer', b='',
     v="""Un exemple qui utilise cette densité pour calculer une intégrale. On met moins x carré plus x plus un sous forme canonique : moins x moins
     un demi au carré, plus cinq quarts. On reconnaît une densité normale à une constante près, de mu égale un demi et de sigma égale un sur
     racine de deux. Comme son aire vaut un, l'intégrale vaut e puissance cinq quarts fois racine de pi."""),
dict(c=['2/note:piege', '2/note:retenir'], b='',
     v="""Le piège de la loi normale : le second paramètre est la variance, sigma carré, pas sigma. La loi normale de paramètres zéro et quatre a
     un sigma égal à deux. À retenir de la partie deux : l'uniforme est un plateau, l'exponentielle est sans mémoire, la gamma a pour densité x
     puissance nu moins un e puissance moins x sur gamma de nu, et la normale est une cloche centrée en mu."""),

# ═══ Partie 3 ═══
dict(c=['entete:3', 'idee:3'], b='',
     v="""Partie trois : l'espérance, la moyenne version continue. Pour une variable discrète, l'espérance est la somme des x fois la probabilité
     de x. Ici, la somme devient une intégrale, et la probabilité de x devient f de x d x. Avec deux exercices de la colle à la clé."""),
dict(c=['3/carte:Définition · espérance', 'doc:Doc. 13'], b='\\(\\mathbb{E}(X) = \\int x f_X(x)\\,\\mathrm{d}x\\), si elle converge absolument.',
     v="""X admet une espérance si l'intégrale de x f de x converge absolument, et l'espérance est alors cette intégrale. Sur le dessin, c'est le
     point d'équilibre de la courbe : si on la découpait dans du métal, elle tiendrait en équilibre là. Pour la loi gamma de paramètre trois, le
     sommet est en deux, mais la longue queue à droite tire la moyenne jusqu'à trois. Et si la densité est paire et que l'espérance existe,
     elle est nulle."""),
dict(c=['3/carte:Exemple · densité', '3/carte:Théorème · linéarité'], b='',
     v="""Un premier calcul : pour la densité deux x sur zéro un, l'espérance est l'intégrale de x fois deux x, soit deux tiers. Plus que un demi,
     car la densité favorise les valeurs proches de un. Et l'espérance reste linéaire : l'espérance de lambda X plus Y vaut lambda fois
     l'espérance de X plus l'espérance de Y, pour tous types de variables."""),
dict(c=['3/carte:Théorème · espérances à connaître', 'doc:Doc. 14'], b='\\(\\frac{a+b}{2}\\), \\(\\frac{1}{\\alpha}\\), \\(\\nu\\), \\(\\mu\\) : les quatre espérances.',
     v="""Les quatre espérances à connaître. Uniforme : a plus b sur deux, le milieu du segment. Exponentielle : un sur alpha, qui diminue quand
     alpha augmente. Gamma : nu. Normale : mu, le centre de la cloche, d'où la lettre mu, comme moyenne. L'exponentielle se calcule avec la
     fonction gamma ; les trois autres, ce sont les exercices quatre et cinq."""),
dict(c='enonce:4', b='',
     v="""Exercice quatre de la colle : existence et calcul de l'espérance des lois uniforme et gamma. Dans les deux cas, même plan : d'abord
     l'existence, puis le calcul."""),
dict(c='etape:4.1', b='Toujours commencer par l\'existence : convergence absolue.',
     v="""Étape un, l'uniforme : x f de x est nulle hors de a b, et continue sur a b. L'intégrale porte donc sur un segment : elle converge, et
     même absolument. L'espérance existe."""),
dict(c='etape:4.2', b='', l=['primitive', 'identité', 'simplifie'],
     v="""Étape deux, le calcul. L'intégrale de x sur b moins a, de a à b : une primitive est x carré sur deux fois b moins a. On obtient b carré
     moins a carré sur deux fois b moins a. L'identité remarquable donne b moins a fois b plus a. On simplifie par b moins a, et il reste a plus b
     sur deux."""),
dict(c='etape:4.3', b='On reconnaît \\(\\Gamma(\\nu + 1)\\).',
     v="""Étape trois, la gamma. Ici x f de x est positive, donc la convergence absolue revient à la convergence. L'astuce : x fois x puissance
     nu moins un, c'est x puissance nu plus un moins un. On reconnaît l'intégrale qui définit gamma de nu plus un : elle converge, puisque nu
     plus un est positif."""),
dict(c='etape:4.4', b='', l=['étape', 'relation'],
     v="""Étape quatre : d'après l'étape trois, l'espérance vaut gamma de nu plus un sur gamma de nu. Et la relation gamma de nu plus un égale nu
     gamma de nu fait tout le travail : il reste nu."""),
dict(c=['concl:4', 'piege-exo:4'], b='',
     v="""Conclusion : a plus b sur deux pour l'uniforme, nu pour la gamma. Le piège : calculer l'intégrale sans avoir justifié qu'elle existe.
     Dans les deux cas, dis pourquoi elle converge."""),
dict(c='enonce:5', b='',
     v="""Exercice cinq de la colle : montrer que la loi normale de paramètres mu et sigma carré admet une espérance, égale à mu."""),
dict(c='etape:5.1', b='\\(|x| f(x) = o\\big(\\frac{1}{x^2}\\big)\\) en \\(\\pm\\infty\\).',
     v="""Étape un, l'existence. La fonction valeur absolue de x fois la densité est positive et continue. En plus et moins l'infini, x carré
     fois cette fonction tend vers zéro : l'exponentielle d'un carré écrase toute puissance. Elle est donc négligeable devant un sur x carré, et
     l'intégrale converge, par comparaison aux intégrales de Riemann."""),
dict(c='etape:5.2', b='', l=['linéarité', 'totale'],
     v="""Étape deux : on écrit x comme x moins mu, plus mu. Par linéarité, l'espérance vaut l'intégrale de x moins mu fois la densité, plus mu
     fois l'intégrale de la densité. Et l'aire totale vaut un : il reste l'intégrale de x moins mu fois f, plus mu."""),
dict(c='etape:5.3', b='', l=['pose', 'remplace'],
     v="""Étape trois, on change de variable : on pose t égale x moins mu sur sigma, donc d x égale sigma d t. On remplace : l'intégrale devient
     sigma sur racine de deux pi, fois l'intégrale de t e puissance moins t carré sur deux. On s'est ramené à la cloche centrée réduite."""),
dict(c='etape:5.4', b='La primitive de \\(t\\,e^{-t^2/2}\\) se lit directement.', l=['primitive', 'tend', 'impaire', 'total'],
     v="""Étape quatre. Une primitive de t e puissance moins t carré sur deux est moins e puissance moins t carré sur deux. De zéro à A, on trouve
     un moins e puissance moins A carré sur deux, qui tend vers un. Par une fonction impaire, la moitié négative vaut moins un. Au total, zéro."""),
dict(c='etape:5.5', b='',
     v="""Étape cinq : l'espérance vaut zéro, plus mu, donc mu. Le calcul confirme le dessin : la cloche est symétrique autour de mu, son point
     d'équilibre est en mu."""),
dict(c=['concl:5', 'piege-exo:5'], b='',
     v="""Conclusion : l'espérance de la loi normale est mu. Le piège : dire que l'intégrale d'une fonction impaire est nulle sans avoir montré
     qu'elle converge. Contre-exemple juste en dessous."""),
dict(c=['3/carte:Exemple · une variable à densité sans', 'doc:Doc. 15'], b='Densité paire, mais pas d\'espérance.',
     v="""La densité un sur pi fois un plus x carré est paire, et pourtant elle n'a pas d'espérance. L'intégrale de x f de x, de zéro à A, vaut
     un sur deux pi logarithme de un plus A carré, qui tend vers l'infini. Sur le dessin, x f de x ressemble à un sur pi x : sa queue ne s'épuise
     pas assez vite, comme l'intégrale de un sur x."""),
dict(c=['3/carte:Théorème · croissance', '3/carte:Théorème · existence par domination'], b='',
     v="""Deux résultats admis. Croissance : si X est inférieure à Y, leurs espérances sont dans le même ordre. Domination : si valeur absolue de X
     est inférieure à Y, et que Y a une espérance, alors X en a une aussi. C'est l'outil pour prouver une existence sans rien calculer."""),
dict(c='3/carte:Exemple · \\(X^2\\)', b='',
     v="""Exemple : si X carré et Y carré ont une espérance, alors X Y aussi. Pourquoi ? Valeur absolue de x y est inférieure à x carré plus y
     carré sur deux, puisque valeur absolue de x moins valeur absolue de y, au carré, est positif. La demi-somme a une espérance par linéarité,
     et on conclut par domination."""),
dict(c='3/carte:Théorème · le théorème de transfert', b='\\(\\mathbb{E}(\\varphi(X)) = \\int \\varphi(x) f_X(x)\\,\\mathrm{d}x\\)',
     v="""Le théorème de transfert, à savoir énoncer en colle. X a une densité f, I est un intervalle qui contient les valeurs de X, et phi est
     continue sauf en un nombre fini de points. Alors phi de X admet une espérance si et seulement si l'intégrale de phi de x fois f de x
     converge absolument, et l'espérance est cette intégrale. Avec une convention : le produit vaut zéro quand phi n'est pas défini et que f est
     nulle."""),
dict(c='3/carte:Méthode · calculer', b='Pas besoin de la loi de \\(\\varphi(X)\\) : celle de \\(X\\) suffit.',
     v="""La méthode : repérer la densité et l'intervalle où elle n'est pas nulle ; étudier la convergence absolue, qui se réduit à la convergence
     si phi est positive ; conclure. Tout l'intérêt : on n'a pas besoin de la loi de phi de X, seulement de celle de X."""),
dict(c=['3/carte:Exemple · \\(\\mathbb{E}(-\\ln', '3/carte:Exemple · \\(\\mathbb{E}(e^'], b='',
     v="""Deux exemples. À gauche, X uniforme sur zéro un, et phi égale moins logarithme : l'intégrale de moins logarithme de x sur zéro un vaut
     un. C'est cohérent avec l'exercice deux, car moins logarithme de X suit la loi exponentielle de paramètre un. À droite, X exponentielle de
     paramètre un, et phi de x égale e puissance x sur deux : l'intégrale de e puissance moins x sur deux converge et vaut deux."""),
dict(c='3/carte:Démonstration · idée', b='',
     v="""Pourquoi le transfert marche, dans le cas simple où phi est de classe C un et strictement croissante : la densité de phi de X s'obtient
     en dérivant sa fonction de répartition, et le changement de variable y égale phi de x transforme l'intégrale de y fois cette densité en
     l'intégrale de phi de x fois f de x. Le transfert, au fond, c'est un changement de variable."""),
dict(c=['3/note:piege', '3/note:retenir'], b='',
     v="""Dernier piège : l'espérance de phi de X n'est pas phi de l'espérance. Pour X uniforme sur zéro un, l'espérance de X carré vaut un tiers,
     alors que le carré de l'espérance vaut un quart. À retenir de la partie trois : l'espérance est l'intégrale de x f de x, si elle converge
     absolument, et le transfert calcule l'espérance de phi de X avec la seule densité de X."""),
dict(c=['partie:1', 'partie:3'], b='Prochaine vidéo : la variance et la loi normale (parties 4 et 5).', z=1,
     v="""Voilà pour les trois premières parties du chapitre : les densités, les quatre lois usuelles, et l'espérance, avec les cinq exercices de la
     colle neuf. La suite, la variance et la transformation affine d'une loi normale, dans la prochaine vidéo."""),
]
