# ECG Prépa — consignes pour Claude

Site statique de prépa ECG (HTML/CSS/JS, hébergé sur Cloudflare Pages, comptes et
stockage sur Supabase). Ce fichier est relu au début de **chaque** conversation :
toutes les règles valables d'une conversation à l'autre sont ici.

Sommaire : 1. Règles générales · 2. Mise en ligne · 3. Articles d'actualité ·
4. Cours (chapitres, colles, DS, dossiers de culture générale) · 5. Newsletters PDF

---

## 1. Règles générales

- Tout le contenu est en **français** (sauf les versions en langue étrangère des articles
  et des newsletters). Typographie française : espace insécable avant `: ; ! ? %` et
  à l'intérieur des « guillemets ».
- **Pas de tiret cadratin « — »** dans la rédaction : cours, articles (toutes les langues),
  newsletters, fiches de culture générale et d'Humanité, jours de langues. Il est utilisé
  abusivement : à la place, une virgule, un deux-points, des parenthèses ou une nouvelle phrase.
  Restent permis : les titres (« Chapitre 3 — … », « X — ECG Prépa ») et les numéros de section
  (« 1 — … »). `quotidien-controle.py` et `newsletter/outils/controle.py` le vérifient. Le
  contenu déjà en ligne n'est pas à reprendre.
- **Verrouillage** : ne jamais verrouiller une page ni la rendre Premium. Le propriétaire du
  site le fait lui-même (`auth.js`). Seule exception, automatique et voulue par le propriétaire
  (`infoActu` / `dernierActu` dans `auth.js`) : dans les actualités, la culture générale et les
  espaces « au quotidien » (langues de 1re année), seul le contenu le plus récent est
  gratuit, tous les autres passent Premium d'eux-mêmes. Pour les espaces « au quotidien », le
  plus récent est celui de la carte du haut de l'index (`.une`) : la mettre à jour
  suffit, rien d'autre à faire. Autre règle automatique voulue par le propriétaire (30 novembre 2026) : **toutes les fiches
  auteurs sont Premium, sauf celle d'Aristote**, gratuite (`estFicheAuteur` dans `auth.js`, appliquée par
  `appliquerRegleActu` comme pour les cours de langues de 2e année ; un réglage ✦ de l'admin l'emporte) : une nouvelle fiche
  est Premium d'elle-même.
- **3 contenus Premium au choix par mois** (novembre 2026, maquettes validées par le propriétaire ; `supabase/deblocages.sql`,
  module `Deblocages` de `auth.js`) : chaque compte gratuit reçoit 3 déblocages le 1er du mois (à partir de novembre 2026),
  **cumulés sans plafond** ; un contenu débloqué reste ouvert pour toujours ; tout est compté par la base (`mes_deblocages`,
  `debloquer`, table `deblocages`). Visiteur sans compte : fenêtre « Crée ton compte gratuit et débloque 3 contenus Premium
  chaque mois » dès qu'il ouvre un contenu gratuit (juste après l'arrivée, une fois par visite, « Continuer sans compte » la cache 7 jours), et
  sur un contenu Premium l'écran « Crée ton compte et débloque » (plus de renvoi vers `tarifs.html`). Membre sans abonnement :
  sur un contenu Premium, le nombre de déblocages et « Débloquer ce contenu » ; à chaque connexion (ou au 1er du mois),
  le point doré sur l'avatar et l'encadré « N contenus Premium à débloquer » en haut du menu du compte (clic = la carte des déblocages ; plus de fenêtre qui s'ouvre seule, décembre 2026). **Premium payant pas encore ouvert** (choix du propriétaire,
  novembre 2026 : site en version bêta) : les écrans disent « Premium n'est pas encore disponible » et renvoient vers
  `contact.html` ; Stripe viendra plus tard (`MONETISATION.md`). Avantages d'un compte annoncés : seulement les vrais
  (3 contenus Premium par mois, flashcards et favoris sur tous les appareils, « Newsletters et Actualités »).
- **Menu du compte, Mes favoris, Nouveautés, connexion (14 décembre 2026, maquettes validées par le propriétaire, toile
  https://claude.ai/artifact/ApDKmyMm7VgiyNFpakpwen)**. **Menu** (`monterBadge` de `auth.js`, aides `item()` et `mesLangues()`) : en-tête
  (initiales, nom, « Compte gratuit » / « ✦ Premium » / « Administrateur »), encadré doré des déblocages, puis « Mes révisions » (Mes
  flashcards avec « N à revoir », Mes favoris avec leur nombre, Mes langues avec les langues choisies, « Mes cours de maths » pour les seuls
  élèves autorisés), « Administration » (admin), « Mon compte » (Newsletters, Abonnement, Contact), Se déconnecter. **Favoris** : `favoris.js`
  est chargé par `auth.js` sur toutes les pages ; une **étoile dans la barre du haut** (à gauche de la loupe, `#ecg-fav-page`) sur chaque
  contenu (articles, chapitres, études de cas, leçons et fiches de langues, sujets de l'année, fiches de l'Humanité ; `pageItem()` donne
  l'étiquette, « Anglais · USA »…) ; les dossiers de CG gardent leur bouton « Favori ». Les favoris sont **synchronisés avec le compte** par
  `flashcards/synchro.js` (`D.prefs.favoris`, une clé par favori ; la liste locale `ecg_favoris:<e-mail>` n'est qu'un miroir).
  `favoris.html` : pastilles par rubrique, recherche, le dernier ajouté en grand et « Ajoutés récemment », puis une rangée par rubrique.
  `nouveautes.html` : « N cette semaine », « N depuis ta visite » (`ecg-nouveautes-vue`), filtres, « Seulement mes langues », le plus
  récent en grand, puis jour par jour (7 jours, « Voir les jours précédents »). `login.html` : photo de *L'École d'Athènes* et les 3 vrais
  avantages d'un compte à gauche ; onglet « Créer un compte » d'office (« Se connecter » si ce navigateur a déjà servi à un compte, avec
  `?next=` ou `#connexion`), plus de confirmation du mot de passe, « Mot de passe oublié ? » (lien Supabase par e-mail, retour sur
  `login.html` où `auth.js` affiche le formulaire du nouveau mot de passe). À venir, accepté par le propriétaire : « Continuer avec Google ».
- **Pages du compte et pages annexes (15 décembre 2026, maquettes validées par le propriétaire, toile https://claude.ai/artifact/ApDKmyMm7VgiyNFpakpwen)** : feuille commune `compte.css` (fond noir, cartes `#141416`, or `#e2b866`, pied `.cp-pied`). `abonnement.html` : carte des déblocages (`ECGAuth.deblocages.etat()` / `.detail()`), « Premium arrive bientôt » vers `contact.html`, « Mes contenus débloqués » (titres lus dans `recherche-index.json`), code d'accès. `newsletter.html` « Mes newsletters » : une carte à interrupteur par rubrique, raccourcis Tout / Rien / Mes langues ; la rubrique **« Actualité francophone » (`fr`) remplace la culture générale** (`RUBRIQUES` de `auth.js`). `tarifs.html` : « Premium arrive bientôt », deux cartes Gratuit / Premium (Premium : tous les cours de toutes les matières, civilisation comprise ; tout L'Humanité ; toutes les archives de l'actualité ; textes du jour et thèmes de langues ; plus rien à débloquer ; jamais de dossiers de CG ni de « leçons »), encadré « Besoin de quelque chose en particulier ? » vers le contact ; l'ancienne offre Stripe est dans l'historique git. `404.html` : grand « 404 », recherche préremplie avec les mots de l'adresse, 4 rubriques ; pour une fiche de civilisation pas encore écrite (`deuxieme_annee/langues/<langue>/<pays>/<fiche>.html`), « Cette fiche n'est pas encore écrite » avec son titre (lu dans la page du pays) et 3 fiches déjà en ligne. Pages légales (mentions, CGU, CGV, confidentialité, désinscription) : `main.lg-page`, onglets des 5 documents, sommaire numéroté à gauche construit par `legal.js` (`legal.css` supprimée). **L'accueil (`index.html`) refait sur la même toile n'est pas en ligne** (choix du propriétaire).
- **Pied de page commun (15 décembre 2026, maquette validée, même toile, planches 7 à 10)** : `pied.css`, posé par `python3 outils/pied-de-page.py` entre `<!-- pied:debut -->` et `<!-- pied:fin -->` (logo, phrase et pastille « Version bêta » ; colonnes Le site, Ton compte, Informations ; « © 2026 ECG Prépa » et « Signale-la »). Ne jamais le modifier dans une page : changer le gabarit du script et le relancer ; une nouvelle page qui doit l'avoir s'ajoute à `PAGES` du script. Pour un membre connecté, `auth.js` (fin du fichier) remplace Créer un compte / Se connecter / Les newsletters par Mon abonnement / Mes newsletters / Mes favoris, et « Signale-la » mène à `contact.html?motif=erreur&page=<chemin>`. `contact.html` lit `?motif=` (`erreur`, `contenu`, `premium`, `compte`, `donnees`) et `?page=`, et remplit l'e-mail du compte ; motifs : Erreur dans une fiche, Compte et connexion, Demander un contenu, Premium et déblocages, Mes données, Autre chose. `newsletters.html` (page publique) refaite : six éditions, trois étapes. `hors-ligne.html` (servie par `sw.js` sans réseau, tout son style dans la page) liste les pages déjà ouvertes sur l'appareil (cache du service worker). `accueil.html` (visiteurs) : bandeau du compte gratuit avec bouton, 4e porte « Suivre facilement l’actualité du monde entier », 3e « Le thème de culture générale de 2e année ».
- Pages réservées à l'administrateur : `PAGES_ADMIN` dans `auth.js` (`admin.html`,
  `idees-articles.html`, `mes-newsletters.html`). Exception : `mes-eleves.html`, fermée par
  `pageParticuliers` au seul propriétaire (voir « Espace de cours particuliers »). **`mon-planning.html`
  supprimée le 22 décembre 2026 à la demande du propriétaire** (avec `a-faire.json`, qui ne servait qu'à elle) : ne pas la refaire.
  `recherche-index.json` (7e champ : image de la page) est écrit par `outils/recherche.py` (ne jamais le modifier à la main). Une nouvelle page admin s'ajoute à cette
  liste et au menu admin de `auth.js`, dans le même style que `idees-articles.html`.
  `admin.html` : habillage « poste de pilotage » (maquette A validée par le propriétaire, novembre 2026) : barre
  `sn sn-cours`, **menu latéral** qui regroupe tout l'espace admin (onglets de la page : Comptes, Sessions, Journal,
  Statistiques, Premium, Newsletter, Réglages, et liens vers les autres pages admin ; rangée qui défile sur téléphone),
  **« Vue d'ensemble »** à l'ouverture (À traiter, chiffres de 7 jours, pages vues sur 30 jours, en ligne, pages les plus
  lues, journal, comptes à valider), adresse `admin.html#comptes`, `#lecture`… Une nouvelle page admin s'ajoute aussi à ce menu.
  Menu non collant (pas de barre de défilement propre). Onglets refaits sur maquettes validées (novembre 2026) : **Comptes**
  (pastilles de filtre, cases à cocher et actions groupées, fiche du membre à droite, plein écran sur téléphone),
  **Sessions** (appareils en ligne en cartes, inactives en liste), **Journal** (alerte de connexions refusées, activité sur
  15 jours, fil par jour en phrases, export CSV), **Statistiques** (`lecture-admin.js`, refait le 21 novembre 2026 sur la maquette « Qui vient, et qu'est-ce
  qu'on lit ? » validée : voir « Statistiques de fréquentation » ; « Ajouter aux idées » écrit dans la liste de
  `idees-articles.html`), **Premium** (`premium-admin.js` : revenu, abonnés filtrés, codes en cartes), **Newsletter**
  (`newsletter.js` : 3 étapes, aperçu du courriel, PDF choisi dans « Mes newsletters », « Réutiliser » un envoi),
  **Réglages** (inscriptions, administrateurs, données, zone sensible).
- **Espace de cours particuliers de maths (tous niveaux : seconde, première…)** (novembre 2026, maquette validée par le propriétaire, qui donne des
  cours particuliers) : `cours-particuliers.html` (l'espace de l'élève : prochaine séance, devoirs à cocher, dernière séance,
  PDF, fiches de cours, historique) et tout le dossier `cours-particuliers/` (`espace.css`, `commun.js`, `fiche.js`, `fiches.js`,
  fiches `<slug>.html`), **invisibles pour tout le monde sauf les élèves autorisés et le propriétaire** : `pageParticuliers` dans
  `auth.js` renvoie tout autre visiteur, avec ou sans compte, vers `404.html`, comme si l'espace n'existait pas ; pages en
  `noindex`, dans `robots.txt`, jamais liées depuis le site (ni menus publics, ni recherche, ni `nouveautes.js`, ni sitemap).
  Le propriétaire veut juste que ce ne soit pas visible sur le site, ce n'est pas « top secret » : les fiches sont des pages
  normales du dépôt. L'élève voit « Mes cours de maths » dans le menu de son compte (`menuParticuliers`, `cp_est_eleve`).
  **Côté administrateur, seul le compte du propriétaire** (choix du propriétaire, novembre 2026 : `cp_est_admin` vérifie son
  identifiant, les autres administrateurs du site voient la 404 et n'ont ni menu ni données). `mes-eleves.html` (menu du compte
  et menu latéral de `admin.html`, affichés par `cp_est_admin`) : donner l'accès avec l'adresse
  e-mail du compte gratuit de l'élève, le retirer, noter une séance (date, heure, durée, ce qu'on a vu, à retravailler, le
  mot du prof), donner un devoir, déposer un PDF (pour un élève ou pour tous), cocher les fiches ouvertes à chaque élève,
  « Voir son espace » (`cours-particuliers.html?eleve=<id>`). Ce qui se modifie depuis le site est dans Supabase
  (`supabase/cours-particuliers.sql`, déjà appliqué : tables `cp_eleves`, `cp_seances`, `cp_devoirs`, `cp_documents`,
  `cp_fiches_ouvertes`, bucket privé `cours-particuliers`, dossiers `eleves/<id>/` et `commun/`). **Espace prof** : en haut de
  `mes-eleves.html`, « Mes cours » liste toutes les fiches (`CP_FICHES` de `cours-particuliers/fiches.js`, où chaque fiche a un `niveau` (« Seconde », « Première »…) affiché en pastille sur sa carte ; l'espace lui-même ne parle plus de « maths seconde » mais de « Mathématiques », car le propriétaire a des élèves de plusieurs niveaux) ; le propriétaire
  **glisse** une fiche sur un élève de la liste de gauche pour l'ouvrir dans son espace (cases à cocher dans la fiche de
  l'élève, sur téléphone). Un élève ne voit que les fiches ouvertes pour lui (`fiche.js` vérifie `cp_fiches_ouvertes`).
  **Fiches de cours** (demande type : « Fais-moi un cours sur … ») : gabarit **« manuel interactif », version « tout à la suite »**
  (maquettes validées par le propriétaire, novembre 2026, après trois séries : **pas de sommaire**, chaque partie de haut en
  bas, **largeur des cours d'HGG**, 1 120 px au plus, jamais le cours à gauche et les exercices en face), feuille
  `cours-particuliers/fiche.css`, moteur `fiche.js`. Une page `cours-particuliers/<slug>.html`, copiée de `racine-carree.html`
  (n° 01, modèle), avec `<body class="fx" data-fiche="N">`, `noindex`, `../auth.js`, la barre `sn sn-cours sn-particuliers`,
  KaTeX 0.16.9 (`\( … \)` dans le texte, `\[ … \]` en bloc, formules assez étroites pour 390 px : `cases`, `aligned`), puis
  `fiche.js` ; et une ligne dans `CP_FICHES`. En-tête vert `.fx-tete` : badges, titre, phrase, anneau de progression `#score`,
  « Imprimer » et « Effacer mes réponses », « L'essentiel » en 3 points (`ol.fx-ess`). Puis une `section.fx-partie` par
  partie : en-tête `.fx-p-tete` (numéro, titre, progression `.fx-p-score` remplie par le script), et `.fx-grille` : **le cours**
  (`.fx-cours`) puis **« À toi de jouer » juste en dessous** (`aside.fx-exos`, questions en cartes côte à côte, avec
  `.fx-reussi` : le panneau se replie en « Partie réussie » quand tous ses exercices sont justes). Dans **chaque partie** : la définition, le théorème, la propriété
  ou la méthode (`.bloc.definition` / `.theoreme` / `.propriete` / `.methode`, titre `.bloc-t`, contenu `.bloc-c`, formules
  en pastilles `.formules > .formule`), la démonstration au programme (`.bloc.demo`), **un exemple** (`.bloc.exemple`, résolu
  en 3 étapes `ol.etapes` quand il s'y prête), le piège et « À retenir » côte à côte (`.notes > .note.piege` / `.note.retenir`),
  puis **1 ou 2 exercices** `.exo-cp` (titre `.exo-t`). Réponse tapée :
  `<div class="rep" data-attendu="2√5" data-forme="simplifiee|nombre" data-indice="…"><span class="rep-q">\(\sqrt{20} =\)</span></div>`
  (`fiche.js` ajoute la case, l'aperçu KaTeX dans la case, « Vérifier » (ou Entrée), les touches √, x², a/b, ( ) sous la
  case active, l'état juste / presque / faux, « Besoin d'un indice ? » ; valeur comparée, forme contrôlée : racine à réduire,
  à regrouper, au dénominateur, fraction à simplifier) ; choix : `<div class="qcm" data-bonne="<n° du bon bouton, dès 1>">`
  (`p.qcm-q`, `div.qcm-choix`) ; correction dans `<details class="corr">`. Courbe à curseur : `<div class="courbe"
  data-courbe>` (racine carrée seulement pour l'instant). Réponses gardées dans le navigateur (`ecg-cp-fiche:<n>`, plus
  `:v<N>` si `<body data-version="N">` : à augmenter quand on déplace ou retire des exercices). **Programme de seconde
  (BO spécial n° 1 du 22 janvier 2019)** : vérifier chaque fiche sur son texte (contenus, capacités, **démonstrations
  exigées**, toutes présentes) ; ce qui n'y figure pas va dans une partie **approfondissement** en fin de fiche
  (`section.fx-partie.approfondissement`, numéro « + », `<h2><small>Approfondissement · pour aller plus loin</small>…`, en
  violet), ou est retiré. Fiche 01 (racine carrée, revue en novembre 2026) : 4 parties, l'approfondissement « Pas de
  racine au dénominateur » et les « Compléments » (résolution graphique de √x = k avec un graphique SVG, √2 irrationnel
  et sa démonstration, encadrement de √2 par balayage en Python dans `pre.code`), 10 exercices ; tableau large dans
  `div.defil` ; « Comparer x, x² et √x » retiré (la démonstration au programme porte sur x, x², x³).
  Calculs refaits ; le propriétaire demandera les retouches. **Éléments validés sur la fiche 01 (novembre 2026), à reprendre dans toute fiche** : en-tête sans anneau de score ni boutons Imprimer / Effacer, les démonstrations repliées « à dérouler » (`details.bloc.demo.option`) ; sur la fiche 01 une seule reste « à apprendre » (`.bloc.demo.apprendre`, pastille « demandée au programme »), section finale « Exercices généraux » (`section.fx-partie.generaux` : trois exercices `.exo-cp.gen.n1/.n2/.n3` à pastille d'étoiles, plus un problème `.pb` avec schéma `.pb-enonce`). **Fiche 02, la dérivation (première spécialité)** : `cours-particuliers/derivation.html`, écrite sur le texte du programme 2019 de première (démonstrations exigées : équation de la tangente, racine carrée non dérivable en 0, dérivées de la fonction carré et de l'inverse, dérivée d'un produit ; **toutes repliées « à dérouler »** (`details.bloc.demo.option`) : choix du propriétaire, novembre 2026, l'élève n'a pas à les apprendre par cœur ; schémas **interactifs** pleine largeur : `<div class="fig" data-schema="secante|derivee|variations" data-titre="…"></div>`, construits par `cours-particuliers/schema.js` (trois schémas seulement, les plus utiles : sécante vers nombre dérivé, fonction dérivée, variations ; un seul curseur à chaque fois, boutons pour choisir la fonction ; **toutes les écritures en KaTeX** y compris dans le dessin (`foreignObject`), jamais de texte brut mathématique ; couleurs par le CSS `.fig`, page chargée avec `<script src="schema.js">` avant `fiche.js`) ; ajouter un type = une fonction de dessin et une entrée de `TYPES`), 5 parties, compléments (algorithmes des sécantes et de Newton), 3 exercices généraux et le problème « L'enclos ». **Palette framboise** (choix du propriétaire, novembre 2026) portée par la classe `pal-framboise` sur le `body` (`fiche.css`), le sarcelle d'origine devenant la couleur secondaire (À retenir, tangentes, problème) ; la fiche 01 garde le sarcelle. Le texte du programme a pu être lu via le PDF de l'académie de Bordeaux (le site du ministère refuse les requêtes automatiques). **Fiche 03, le calcul littéral et les équations (seconde)** : `cours-particuliers/calcul-litteral.html`
  (novembre 2026), **palette bleu encre** `pal-encre` (`#1d4f91`, sarcelle en secondaire), 6 parties (développer, identités
  remarquables, factoriser, équations, produit nul et quotient, inéquations), approfondissement (a+b)³ et (a+b+c)², 3 exercices
  généraux et le problème « L'allée de la piscine », 52 questions. Écrite sur le **programme de seconde modifié** (document de
  l'académie de Bordeaux de juin 2026, nouveautés en vert et suppressions barrées : identités remarquables et factorisation
  passées dans les « Automatismes », démonstrations √(a+b) < √a + √b et illustration géométrique de (a+b)² retirées ; ajoutés :
  équation produit nul, signe de A(x)B(x) et de A(x)/B(x), équation quotient avec l'ensemble de définition, comparaison par
  différence ou par rapport) : vérifier les prochaines fiches de seconde sur ce texte. **Fiche 04, les ensembles de nombres et l'arithmétique (seconde)** : `cours-particuliers/nombres-arithmetique.html` (décembre 2026), **palette vert olive** `pal-olive` (`#4f6b12`, bleu encre en secondaire), 4 parties (ensembles de nombres, multiples et diviseurs, pairs et impairs, nombres premiers ; la partie « intervalles et valeur absolue » et les compléments « Algorithmes et curiosités » ont été retirés à la demande du propriétaire, `data-version="2"`), 3 exercices généraux et le problème « Le carrelage », 43 questions ; démonstrations du programme repliées (1/3 non décimal, √2 irrationnel, somme de deux multiples, carré d'un impair). Quatre schémas de plus dans `schema.js` : `ensembles` (boutons de nombres), `intervalle` (centre et rayon, plus utilisé par la fiche), `diviseurs` (rectangles de n carreaux), `crible` (Ératosthène pas à pas) ; contrôle `boutons` (`{ k, q, opts: [[valeur, libellé]] }`) et `dec` pour les curseurs entiers. Formes de réponse ajoutées dans `fiche.js` : `data-forme="premiers"` (produit de facteurs premiers regroupés en puissances, `2^2*3*7`) et `"fraction"` (fraction irréductible a/b, pas une écriture décimale). **Fiche 05, probabilités et statistiques (première spécialité)** : `cours-particuliers/probabilites.html` (décembre 2026), **palette cacao** `pal-cacao` (`#6b3f22`, sarcelle `#0f766e` en secondaire), écrite sur le texte du programme 2019 de première (eduscol, document 24565, partie « Probabilités et statistiques » : **aucune démonstration exigée**, les démonstrations sont repliées « pour comprendre »), 6 parties (probabilités conditionnelles et tableaux croisés, arbres et probabilités totales, indépendance, variables aléatoires et loi, espérance, variance et écart type, échantillons et simulation en Python, seul code de la fiche), approfondissement (König-Huygens, E(aX+b) et V(aX+b), minimum de E((X−x)²)), 3 exercices généraux et le problème « Le stand de fléchettes », 55 questions. Trois schémas de plus dans `schema.js` : `arbre` (dépistage, trois curseurs), `esperance` (jeu de dé, point d'équilibre), `echantillons` (100 moyennes d'échantillons, bande μ ± 2σ/√n, tirage reproductible). **Réponses avec la lettre x** :
  `data-var` sur la `.rep` (`fiche.js` lit alors x comme variable, compare en plusieurs points et contrôle `data-forme="developpee"`
  (développée réduite) ou `"factorisee"` (produit de facteurs réduits, facteur commun sorti)) ; une formule en ligne ne se coupe
  pas (`.fx .katex { white-space: nowrap }`) : découper les longues formules en plusieurs `\( … \)` aux signes = ou ⟺, et
  `span.formule.coupe` pour une pastille à couper.
- **Réponses uniques, suivi du professeur et numéro de fiche par élève** (novembre 2026 ; `supabase/cp-reponses.sql`, déjà appliqué) :
  table `cp_reponses` (une ligne par élève × fiche × question : `r0`, `r1`… réponses tapées, `q0`… QCM ; énoncé, réponse, attendu,
  état juste / presque / faux). L'élève ne peut qu'**ajouter** (RLS insert + clé primaire, aucun update ni delete) : une réponse est
  définitive, `fiche.js` demande « Valider » puis « Confirmer », fige la case, montre la bonne réponse après coup et garde les
  corrections (`details.corr`) fermées tant que toutes les questions de l'exercice ne sont pas répondues. Trois modes dans `fiche.js`
  (`CTX.mode`) : `eleve` (répond et enregistre), `lecture` (professeur, `?eleve=<id>` : voit les réponses, tout est en lecture seule,
  questions sans réponse signalées), `apercu` (professeur sans `?eleve` : essaie sans rien enregistrer). **Numéro de fiche** : rang dans
  `cp_fiches_ouvertes.ouverte_le` pour cet élève (la première fiche ouverte est la « Fiche 1 ») ; le numéro de la bibliothèque (`n` de
  `fiches.js`) ne s'affiche jamais, seulement en interne (`cp_reponses.fiche`). `fiches.js` : `nbq` = nombre de questions de la fiche
  (à mettre à jour si on en ajoute ou retire), `niveau`. `cours-particuliers.html` : barre « x sur y questions répondues ».
  `mes-eleves.html` : bloc « Progression et réponses » (liste des réponses, « Voir ses réponses », « Remettre à zéro » = supprime les
  lignes de l'élève pour la fiche). Test : harnais Playwright avec faux client Supabase dans un même contexte de navigateur.
- **Statistiques de fréquentation** (novembre 2026) : module `Stats` de `auth.js` (juste après `window.ECGAuth = Auth`),
  sur toutes les pages, publiques comprises (accueil, tarifs, connexion, 404), avec ou sans compte : `noter_page` (chemin,
  titre, appareil, système, appli installée, temps de lecture actif, défilement, visite, source d'arrivée ; envoi final par
  `sendBeacon` vers `finir_vue_texte`) et `ECGAuth.stat(type, détail, nombre)` pour les événements (`mur_premium`,
  `clic_payer` dans `tarifs.html`, `inscription`, `recherche` dans `recherche.js`). Un visiteur = un navigateur
  (`localStorage` `ecg_visiteur`, identifiant au hasard, empreinte salée en base, jamais l'identifiant du compte) ; une visite
  = `sessionStorage` `ecg_visite` (30 min). Tables `pages_vues` et `evenements_site` (`supabase/statistiques-lecture.sql`, déjà
  appliqué ; 13 mois de conservation ; l'administrateur n'est pas compté). Onglet « Statistiques » de `admin.html`
  (`lecture-admin.js`, fonction `stats_lecture(jours, public)` : tous, sans compte, membres). **Robots** : `estRobot()` ne
  mesure pas les robots déclarés (`navigator.webdriver`, nom de robot dans l'agent) ; les autres sont écartés par
  `stats_lecture` (colonne `geste` : premier défilement, toucher, clic, souris ou touche ; un visiteur sans geste, sans compte et
  sans recherche n'est pas compté, nombre affiché sous les chiffres de l'onglet). En test Playwright avec le vrai `auth.js` :
  Playwright est un robot déclaré, donc poser un agent normal et `Navigator.prototype.webdriver` à `false`, plus un
  `ecg_visiteur` connu, et effacer ensuite ses lignes (`lecteur = stats_empreinte('<id>')`).
  **Trois mots seulement, plus de « pages vues »** (refonte du 21 novembre 2026, le propriétaire trouvait que « pages
  vues » comptait « tout et n'importe quoi » : 85 % de pages de passage, 58 % de moins de 5 s) : **visiteur** = une personne
  (un compte sur tous ses appareils, ou un navigateur sans compte), **lecture** = une personne × un contenu lu au moins
  10 s de lecture active (seuil `v_seuil` de `stats_site`), **temps de lecture**. Une seule fonction, `stats_site(jours,
  public)` (`supabase/statistiques-site.sql`, appliqué), lue par l'onglet et par la vue d'ensemble (cartes Visiteurs,
  Lectures, Membres, Le plus lu ; graphique visiteurs et lectures par jour). Onglet en 6 parties : En bref (chaque
  chiffre avec sa définition, comparaison à la période d'avant seulement si elle a été mesurée en entier), Jour par jour,
  Ce qu'ils lisent, Est-ce qu'ils reviennent et d'où ils arrivent, À surveiller (Premium, liens cassés, recherches sans
  résultat), « Comment on passe de N pages ouvertes à M lectures » (robots, pages de passage, moins de 10 s). Ne pas
  remettre « pages vues » en avant. Corrigé en même temps : les robots ne notent plus d'événements (`evenement` vérifie
  `estRobot`), la visite est gardée dans `localStorage` (un nouvel onglet ne compte plus une visite « Lien du site »,
  exclue des sources), `utm_source` (ChatGPT) est classé comme un référent. `stats_lecture` et `stats_contenus` restent
  en base mais ne sont plus lues.
  **Par compte, sans nom** (choix du propriétaire, novembre 2026 ; `supabase/statistiques-comptes.sql`) : colonne `compte` =
  `stats_empreinte('compte:' || auth.uid())` remplie par `noter_page` / `noter_evenement` (jamais le nom ni l'identifiant en
  clair). Une personne = un compte (tous ses appareils) ou un navigateur ; une lecture = une personne × un contenu sur la
  période ; seuls les contenus comptent (`stats_est_contenu` en SQL, `estContenu` dans `lecture-admin.js` : mêmes règles,
  index, listes, accueil et flashcards écartés). L'onglet Statistiques lit `stats_contenus(jours, public)` (contenus, matières,
  membres : actifs, médianes, décrocheurs, gratuit / Premium, lus ensemble, grille jour × heure, Premium, recherche) et se
  rabat sur `stats_lecture` tant que le script n'est pas appliqué. Aucune fonction ne doit renvoyer qui a lu quoi : seulement
  des totaux (promesse de `confidentialite.html`).
- Tester une page avec Playwright : `NODE_PATH=$(npm root -g)` pour Node, Chromium dans
  `/opt/pw-browsers/chromium`. Remplacer `auth.js` par un script vide (sinon redirection
  vers la connexion).
- Fichiers temporaires dans le scratchpad de la session, jamais dans le dépôt.
- **Nouvelle mise en page ou refonte d'un gabarit : maquette d'abord** (toile Design), et rien n'est mis en ligne
  avant que le propriétaire l'ait validée (une fiche d'actualité mise en ligne sans validation, novembre 2026, a été
  retirée). La mise en ligne directe de la section 2 vaut pour le contenu, pas pour un nouveau design.
- **Refonte d'une page : homogénéiser.** La nouvelle version remplace l'ancienne **sous le même nom de
  fichier** (jamais de copie à côté), pour que tous les liens et fils d'Ariane du site restent bons. Une
  ancienne page intermédiaire devenue inutile n'est pas supprimée : elle devient une page de renvoi
  (`noindex`, `location.replace` + `meta refresh`, comme `premiere_annee/langues/flashcards/index.html`) vers
  la nouvelle page, avec une ancre si besoin. Déjà en renvoi : `premiere_annee/index.html` → `cours-ecg.html#premiere`,
  `deuxieme_annee/index.html` → `cours-ecg.html#deuxieme`, `humanite/cours-humanite/cours-humanite.html`
  → `humanite.html#cours`.
- **Barre du haut : une par grande section**, choisie par le propriétaire sur maquette (`barre-section.css`).
  Partout : 60 px, logo « ECG Prépa » en Playfair Display gras 20 px à gauche, fil d'Ariane au centre
  (sous la barre sur téléphone, en une ligne qui défile), loupe et compte à droite. Couleurs : Cours ECG
  (`sn-cours`, noir, filet à la couleur de la matière : `sn-maths`, `sn-hgg`…), Actualité (`sn-actu`, noir,
  filet rouge, fil en capitales), Culture générale (`sn-cg`, pleine couleur du dossier, encre sur l'index), L'Humanité (`sn-hum`,
  blanc, filet rouge brique), Concours (`sn-concours`, bleu nuit, filet bleu ciel). Une nouvelle page copiée d'une page existante garde sa barre ; sinon,
  `python3 outils/barre-section.py` marque la `<nav>` (classes `sn`, `sn-logo`, `sn-fil`, `.nav-right`) et
  relie la feuille. Ne pas restyler la barre dans la page.

## 2. Mise en ligne

« Mets en ligne » = toute la séquence, sans demander. Le propriétaire demande de mettre en ligne
directement après chaque modification, sans attendre un nouveau « mets en ligne » :

0. Si la modification ajoute une page de contenu (article, fiche de culture générale, chapitre,
   leçon, fiche d'Humanité…) : lancer `python3 outils/images-partage.py`. Le script crée l'image
   de partage 1200 × 630 px (`partage/`) et ajoute les balises `og:` dans le `<head>` des pages
   qui n'en ont pas encore (aperçu des liens sur WhatsApp, Discord, etc.). Il ignore les pages
   déjà faites : on peut le relancer sans risque. Il a besoin de playwright (voir section 5).
   Les articles au gabarit `a-page` ont leur propre modèle, la **maquette B** choisie par le
   propriétaire : photo de une en plein cadre, assombrie à gauche, logo « ECG Prépa » en haut, pastille
   du pays (`a-tag t0`), titre blanc en Fraunces (celui du `<title>`), « ecg-prepa.fr · Actualité »
   en bas et filet ; pastille et filet à la couleur d'accent de l'article (`--accent`). Les fiches d'œuvres de
   l'Humanité qui ont un visuel (`ch-hero-visuel` : affiche, couverture, œuvre, pochette) suivent le même esprit :
   visuel flou et assombri en fond, visuel net à droite, pastille de la rubrique, titre, « auteur · année » (`.meta`),
   « ecg-prepa.fr · L'Humanité », pastille et filet à la couleur de la fiche (`--c`). **Fiches auteurs** : modèle propre, la
   **maquette D « Frise des siècles »** choisie par le propriétaire (novembre 2026, `GABARIT_FRISE`) : fond vert nuit, logo,
   « Fiche auteur n° NN · Philosophe », prénom en blanc et nom du `<h1>` (`<span>`) à la couleur de la fiche, début de « Sa thèse
   en une phrase » (avant le deux-points), portrait de `.idc` en rond cerclé de `--accent`, frise de 1400 à 2000 où la vie de
   l'auteur (naissance et mort de la fiche d'identité) est une barre, filet à la couleur ; après la refonte d'une fiche, lancer
   `--refaire` sur sa page. Et les cours d'Humanité (image du héros
   `ch-hero-media` recadrée, pastille « Cours N », titre, « L'Humanité · 2e année »). Les pages de cours de 1re et 2e année aussi (pastille de la
   matière ou de la langue, titre, « Chapitre N · 1re année », couleur fixe par matière dans `COULEURS` du script) :
   image du héros si elle est stockée sur le site, sinon la vignette `.ci-vig` de l'index de la matière (ou de l'autre
   année), sinon l'image du bloc de données ; sans image, grand numéro du chapitre au trait. **Chapitres de civilisation avec photo** (`civi-*.html` au gabarit « Manuel ») : modèle propre, la **maquette B « Plein cadre »** choisie par le propriétaire (novembre 2026, `GABARIT_PLEIN`) : photo du chapitre (`meta.image`) en plein cadre assombrie à gauche, logo, pastille « Civilisation · <pays> », titre blanc en Fraunces sur 1 ou 2 lignes, **jamais 3** (taille réduite seule jusqu'à ce qu'il tienne), « Chapitre N · 2e année », « ecg-prepa.fr · Cours » et filet, à la couleur de la langue ; après la refonte d'un chapitre, lancer `--refaire` sur sa page. **Chapitres d'HGG** (1re et 2e année) : modèle propre « dossier d'archives » choisi par le propriétaire (`GABARIT_ARCHIVE`) : chemise kraft avec onglet « HGG · année », photo du héros (`.t-photo`) en tirage panoramique scotché, fiche de titre (grand numéro, titre en Big Shoulders) qui chevauche la photo, tampon « ECG Prépa · Cours », à la couleur du chapitre (`--a1`), sinon l'ocre de l'HGG ; après la refonte d'un chapitre, lancer `--refaire` sur sa page. Les autres pages gardent un aplat de couleur. Regarder l'image produite : si le
   visage ou le sujet de la photo passe sous le titre, le signaler au propriétaire.
   **Le titre de l'image de partage tient sur 3 lignes au plus** (c'est le `<title>` de la page qui est reproduit) : regarder l'image
   produite et, si le titre passe sur 4 lignes, raccourcir le `<title>` puis refaire l'image (`--refaire`).
   Pour **refaire** l'image d'une page qui en a déjà une (photo ou titre changés) :
   `python3 outils/images-partage.py --refaire <page>` (l'adresse prend `?v=<date et heure>`, sinon
   WhatsApp et Discord gardent l'ancienne en cache).
   **Lancer ces scripts en dernier**, après la dernière régénération ou modification de la page :
   recréer une page depuis un gabarit efface ses balises `og:` et sa description, et le script
   ne les remet qu'au passage suivant.
   Puis `python3 outils/referencement.py` : il ajoute la description et la balise canonical des
   pages qui n'en ont pas et régénère `sitemap.xml` (ne jamais modifier ce fichier à la main).
   Puis `python3 outils/recherche.py` : il régénère `recherche-index.json`, l'index de la recherche
   dans tout le site (`recherche.js`, chargé par `auth.js` : loupe à côté du badge, Ctrl+K ou « / » ;
   les mots cherchés sont surlignés à l'arrivée sur la page).
   Ne jamais modifier ce fichier à la main.
   Puis `python3 outils/nouveautes.py` : il régénère `nouveautes.js`, la liste des derniers
   contenus (articles des cinq éditions, fiches Humanité, chapitres, dossiers thématiques de langues `DS/` ;
   **plus de dossiers de CG** depuis le 28 novembre 2026, à la demande du propriétaire : leur place revient à l'actu francophone, rubrique « Actu Français » ; **jamais les chapitres de maths**, à la demande du propriétaire, 13 décembre 2026) affichée sous les 4 cartes de
   l'accueil et dans la page `nouveautes.html`. Les dates de mise en ligne sont gardées dans
   `outils/nouveautes-dates.json` (ne jamais modifier ces deux fichiers à la main).
   Puis `python3 outils/flashcards.py` : il régénère la bibliothèque de l'espace flashcards
   (`flashcards/donnees/*.js`) à partir des pages du jour de langues et des cartes des chapitres.
   Puis `python3 outils/statiques.py` (en dernier) : il ouvre `cours-ecg.html`, `humanite.html` et les deux pages « Mes
   langues » dans Chromium et recopie dans leur HTML ce que leurs scripts calculent (chiffres, cartes des auteurs, dernières
   fiches, bloc `la-donnees` des langues), pour que tout le monde voie tout de suite les bonnes valeurs au lieu d'anciennes
   pendant le calcul (« 15 auteurs » au lieu de 20, ancienne liste des langues). Les pages de langues gardent aussi leur
   dernier calcul dans `localStorage` (`ecg-langues-accueil:<année>`). Ne jamais modifier ces valeurs à la main.
1. Commit sur la branche de travail de la session, puis `git push -u origin <branche>`.
2. Créer la PR vers `main` et la merger (outils GitHub MCP).
3. Remettre la branche à jour sur `main` :
   `git fetch origin main && git checkout -B <branche> origin/main && git push -u origin <branche> --force-with-lease`

**Clone « shallow » et fichiers générés.** Dans un clone tronqué (`git rev-parse --is-shallow-repository` donne
`true`), `outils/referencement.py` date des pages à la date du clone : ne pas committer son `sitemap.xml`
(`git checkout sitemap.xml` avant le commit). Si la fusion de la PR échoue pour conflit, c'est presque toujours
sur un fichier généré (`recherche-index.json`, `sitemap.xml`, `nouveautes.js`) : fusionner `origin/main` dans la
branche, prendre la version de `main` (`git checkout --theirs <fichier>`), relancer les scripts, committer, pousser.
Chaque fusion sur `main` = un build Cloudflare Pages (compté dans la limite mensuelle du plan) : une modification
qui ne touche que `CLAUDE.md` ou `outils/` peut être fusionnée avec `[CI Skip]` dans le message de fusion.

Cloudflare Pages redéploie `main` automatiquement. Le service worker est « réseau
d'abord » et `_headers` désactive le cache : pas de numéro de version à changer.

**Attention, exception réelle** : Cloudflare écrase `_headers` pour les fichiers statiques (`.js`,
`.css`, images) et leur impose `max-age=14400` (4 h), à cause du réglage de la zone « Browser
Cache TTL » (vérifiable avec `curl -I https://ecg-prepa.fr/nouveautes.js`). Les pages `.html`
ne sont pas touchées. Conséquence : un fichier de **données générées chargé par script**
(`nouveautes.js`) ne se met pas à jour avant 4 h sans Ctrl+Maj+R. `index.html` et
`nouveautes.html` le chargent donc avec un paramètre qui change chaque minute
(`nouveautes.js?v=<minute>`) : ne pas remettre un simple `<script src="nouveautes.js">`, et
faire pareil pour tout nouveau fichier de données `.js`. `recherche-index.json` est lu par `fetch`
avec `cache: 'no-cache'` (revalidé à chaque ouverture, 304 s'il n'a pas changé) : pas de paramètre. Pour tous les autres `.js` et `.css`, c'est
`sw.js` qui règle le problème : il les redemande au serveur à chaque visite (`cache: 'no-cache'`, 304
si inchangé) et réécrit leur en-tête en `no-cache` pour que Chrome ne les garde pas en mémoire. Ne
pas retirer ce mécanisme (`sansCacheNavigateur`). Le vrai remède, côté tableau de bord
Cloudflare (que seul le propriétaire peut régler) : Caching → Configuration → Browser Cache TTL
→ « Respect Existing Headers ».
**Remplacer une image** (portrait, photo) : toujours sous un **nouveau nom de fichier** (`sartre-2.webp`), jamais par-dessus
l'ancien : les images sont servies avec `max-age=86400, stale-while-revalidate=604800` et les navigateurs garderaient
l'ancienne jusqu'à 8 jours (constaté pour le portrait de Sartre, novembre 2026). Mettre à jour toutes les références (`grep -rn`).

## 3. Articles d'actualité

### Où

| Édition | Articles | Images | Listes à mettre à jour |
|---|---|---|---|
| Anglophone | `actualites/en/articles/` | `actualites/en/images/` | `tous-en.html` + page du pays (`royaume-uni.html`, `etats-unis.html`, `canada.html`, `irlande.html`, `australie.html`) |
| Hispanophone | `actualites/es/articles/` | `actualites/es/images/` | `tous-es.html` + page du pays |
| Germanophone | `actualites/de/articles/` | `actualites/de/images/` | `tous-de.html` + `allemagne.html` / `autriche.html` / `suisse.html` |
| Francophone | `actualites/fr/articles/` | `actualites/fr/images/` | `tous-fr.html` + `france.html` / `belgique.html` / `quebec.html` |
| Mondiale | `actualites/monde/articles/` | `actualites/monde/images/` | `tous-monde.html` + page de la région (`europe.html`, `afrique.html`, `amerique.html`, `asie.html`, `moyen-orient.html`, `arctique.html`, `oceanie.html`) |

### Modèle

**Avant d'écrire un article, lire `actualites/prompts-articles-ecg-prepa.pdf`** (outil Read,
pages 1 à 4 : prompts n°1 à 4 = articles EN, ES, DE, MONDE). C'est la « Bibliothèque de
prompts » du propriétaire : elle fait foi pour le contenu, et les règles ci-dessous la complètent
(pour la mise en page, c'est le gabarit ci-dessous qui compte). Une demande
type est « Rédige un article d'actualité sur le sujet suivant : … » + photo : tout doit être
parfait du premier coup (faits vérifiés, mise en page, listes, mise en ligne). Les prompts
n°5 à 9 (pages 5 à 7) sont les newsletters : voir la section 5.

Plusieurs articles à la fois : un sous-agent par article, chacun avec **son propre dossier de
travail** dans le scratchpad (un dossier partagé se fait écraser) ; les fichiers partagés
(`tous-<code>.html`, pages pays) sont modifiés par une seule personne, à la fin.

- **Gabarit** (choisi par le propriétaire, octobre 2026) : copier
  `actualites/en/articles/uk-burnham-russie-brexit-ingerence-2026.html` (`<body class="a-page">`). Pour
  la mise en page, c'est lui qui fait foi, avant le PDF et les anciens articles (`ap-band`, `ap-cols`,
  `ap-facts`, `ap-ctx` : ne plus les écrire ; les anciens articles restent tels quels). Garder son
  `<style>` tel quel (ne le compléter que pour un nouveau type de bloc) et les classes `ap-title`,
  `ap-sub`, `ap-intro` (lues par les scripts). Supprimer de la copie les balises `og:`, `twitter:`,
  `canonical` et la description, **mais garder** `<link rel="stylesheet" href="../../../barre-section.css">`
  (juste après le `</style>`) : sans elle, la barre du haut perd son habillage noir et son filet. Le
  lien « ← Tous les articles » de `a-fin` mène à `tous-<code>.html` de l'édition.
- **Fiche d'actualité** (maquette validée par le propriétaire, novembre 2026) : à l'arrivée sur un article a-page,
  le lecteur voit d'abord une fiche de 2 minutes, construite toute seule par `actualites/fiche-article.js`
  (+ `fiche-article.css`) à partir des blocs de l'article : tags `t0`/`t1`, `a-meta`, `a-titre` ; à gauche
  `a-essentiel` puis l'analyse entière ; à droite `a-hero-img`, `a-chiffres`, puis un bloc qui remplit la hauteur
  restante (bouton « Lire l'article complet » et lien vidéo) ; chronologie (4 dates), « Dans une copie » (accroche,
  idée-force, sujets, piège), « ← Tous les articles » et `a-cours`. Le script équilibre seul les deux colonnes (photo
  plus panoramique, chiffres sur deux colonnes) : pas de vide. « Lire l'article complet » ouvre l'article entier
  (`#article-complet`) ; une ancre ou une arrivée par la recherche ouvre directement l'article. Rien à rédiger en plus :
  garder ces classes, `<link rel="stylesheet" href="../../fiche-article.css">` après `barre-section.css` et
  `<script src="../../fiche-article.js"></script>` en fin de `<body>` (dans le gabarit). **Tous les articles du site** ont
  la fiche (novembre 2026), y compris les anciens au gabarit `ap-main`/`ap-card` : le script y lit `ap-tag`, `ap-date`,
  `ap-title`, les phrases de `ap-intro` (« L'essentiel »), `ap-ctx` (l'analyse), `ap-stat`, `ap-tl` (4 dates les plus
  récentes) et, s'il reste de la place à droite, les repères `ap-fact` ; pas de « Dans une copie » pour eux. Photo absente
  ou cassée : il prend `../images/<slug>.webp` (l'image de la carte). **Vidéo** : pour chaque nouvel
  article, chercher une vidéo YouTube récente sur le sujet (`python3 outils/chercher-video.py "<mots>"` : la recherche web ne
  renvoie pas de vidéos), d'une chaîne d'information sérieuse (France 24, AFP, AP, EFE,
  tagesschau, ZDF, BBC, CBC, CNA, RTVE, euronews, Reuters…, jamais une chaîne d'agrégation ou sensationnaliste), vérifier
  titre et chaîne avec `curl -s "https://www.youtube.com/oembed?url=https://youtu.be/<id>&format=json"`, et l'ajouter
  juste après le `<title>` : `<meta name="fiche-video" content="https://youtu.be/<id>" data-titre="<titre exact, sans
  le suffixe de la chaîne>" data-chaine="<chaîne>">`. L'image de la vidéo (vignette YouTube) s'affiche dans le bloc quand
  la colonne de droite a de la place (analyse longue à gauche). **Sans vidéo fiable, mettre à la place un lien vers un
  article de référence** (presse sérieuse : The Guardian, BBC, Reuters, AFP, Le Monde…, une page lue et vérifiée, jamais
  une adresse devinée), juste après le `<title>` : `<meta name="fiche-lien" content="https://…" data-titre="<titre exact
  de l'article>" data-source="<média>">` ; la fiche l'affiche sous « À lire · <média> ». Facultatif :
  `data-image="../images/<slug>-lien.webp"` (image de l'article, WebP enregistré sur le site, 1600 px au plus), affichée
  comme la vignette d'une vidéo quand la colonne de droite a de la place. Si le média est inaccessible
  (le Guardian est bloqué pour les outils de la session), prendre un autre article de référence ou demander l'adresse au
  propriétaire. Sans vidéo ni article fiable, ne rien mettre (le bloc garde le bouton seul).
- **Ordre des blocs**, dans chaque langue :
  1. Barre `sn sn-actu` (fil d'Ariane : Accueil / Actualité / édition / pays / sujet court), puis `a-filet`.
  2. Héros `a-hero` : tags `a-tag` (`t0` le pays, `t1` le thème, puis 1 ou 2 mots-clés), titre `a-titre`,
     sous-titre `a-sous-titre` = le même titre dans l'autre langue (avec `lang`), `a-meta`
     « Mois année · Pays · 5 min de lecture » (« 5 min read »…), photo `a-hero-img` (la photo fournie, sans légende ni texte
     par-dessus ; seulement la ligne de crédit dessous, voir « Pour aller plus loin »).
  3. `a-essentiel` « L'essentiel en 30 secondes » : 3 points de 2 à 3 lignes, mots clés en `<strong>`.
  4. `<article class="a-carte a-article">` : `a-chiffres` (4 chiffres vérifiés, le plus marquant en
     `rouge`), chapô `a-chapo`, puis **6 à 8 sections** `a-sec` numérotées (`a-h2` + `a-num` 01, 02…) :
     un titre court et 1 ou 2 paragraphes `a-p` chacune.
  5. Entre les sections : **1 ou 2 schémas** `a-schema` et **une citation** `a-citation`. **Plus aucune
     photo dans le corps** (décision du propriétaire, octobre 2026) : seule la photo de une `a-hero-img`.
  6. Chronologie `a-chrono-bloc` après la dernière section : frise horizontale de 6 dates, **la plus
     récente à gauche** (`li.recent`, en rouge). Tout tableau avec des dates : le plus récent en haut.
  7. Analyse `a-analyse`, puis « Dans une copie » `a-copie` à l'intérieur (voir plus bas).
  8. Hors de l'article : « Pour aller plus loin » `a-carte a-plus` (voir plus bas).
  9. `a-fin` : « ← Tous les articles », bouton « Partager l'article » (`partager(this)`), page du pays ou
     de la région « → ».
- **Palette : une par article.** Le rouge du gabarit est remplacé à chaque article par une couleur d'accent
  propre, choisie selon le sujet : trois variables dans le `:root` du `<style>`, `--accent` (assez foncée pour
  du texte sur fond blanc), `--accent-fonce` (texte sur fond pâle) et `--accent-pale` (fonds), et rien d'autre à
  changer (tout le CSS passe par elles ; les classes `rouge` des chiffres et étiquettes désignent l'accent).
  Jamais deux fois la même : vérifier avec `grep -rh -- '--accent:' actualites/*/articles/`. Déjà prises :
  Burnham et le Brexit rouge `#b5131f` / `#8e0f19` / `#fbe9ea` ; Colombie à Jérusalem bleu cobalt `#1d4fa0` /
  `#143a78` / `#e6edf9` ; émeutes de Tirana indigo `#4a3f8f` / `#352c6e` / `#ecebf7` ; pont du Yalou bleu
  fleuve `#0a6486` / `#074b66` / `#e1f1f7` ; étoile verte vert chartreuse `#5f7a0a` / `#465a07` / `#f0f5dc` ; déforestation de l'Amazonie brun terre brûlée `#7b4a26` / `#5c3519` / `#f5ebe1` ; grève du secteur public irlandais bordeaux `#6e1d3a` / `#52132b` / `#f6e8ed` ; sécheresse en Angleterre ardoise `#3f5b6e` / `#2b4150` / `#e9eff3` ; réforme des urgences allemandes baie `#9c2a77` / `#771d5a` / `#f7e6f1` ; accord Merz-Macron sur le thermique sauge `#4f7a63` / `#365745` / `#e7f0ea`. La barre du haut garde son filet rouge (`barre-section.css`) ; l'image de partage
  prend l'accent de l'article.
- **Langue** : éditions de langue **bilingues** (`ap-fr-section` et `ap-<code>-section`, la seconde
  cachée), avec le petit interrupteur de la barre `.a-langues` : deux boutons `ap-lang-btn` « FR » et
  « EN » / « ES » / « DE » (`id="ap-btn-fr"`, `id="ap-btn-<code>"`, `aria-label` avec le nom de la
  langue), et la fonction `setLang` du gabarit, adaptée au code de la langue. Jamais de gros boutons
  « Français / English ». Mondiale et **francophone** : français seulement, un seul bloc, **sans** interrupteur ni section
  cachée (pas de sous-titre `a-sous-titre` traduit, comme les articles du monde).
- **Citation** (`a-citation`) : filet rouge à gauche, taille de lecture, jamais un grand bloc sombre.
  Citation courte dans sa langue d'origine ; dessous `<b>Nom</b>, fonction, source, date`, et dans la
  version française sa traduction en `<span class="a-trad">`.
- **Schémas : tous pertinents, et variés.** Chaque schéma montre précisément ce que dit la section où il
  est placé : rien de décoratif, rien de « pour remplir ». Sans schéma vraiment utile, on n'en met pas.
  **Pas de photo dans le corps** des articles : ne pas en chercher, ne pas en demander au propriétaire
  (les articles déjà en ligne gardent les leurs, et le CSS `a-photo` du gabarit reste en place).
  - Schémas (`a-schema`, titre `a-schema-t`, source en `a-src`) : **diversifier les structures d'un
    article à l'autre et choisir celle qui sert le sujet**, au lieu de reprendre toujours les mêmes.
    Modèles existants : `a-etapes` (chaîne d'étapes, par exemple établi / estimé / jamais démontré, ou
    voté / suspendu / confirmé), `a-axe` (positions des acteurs sur un axe). Autres formes bienvenues,
    dans le même style (couleurs `--accent`, `--marine`, bords et fonds du gabarit) : barres
    comparatives, tableau avant / après, arbre ou schéma de circuit (qui décide, qui finance), carte
    simplifiée, courbe ou frise de chiffres, double colonne « ce que dit le camp A / le camp B ».
    **Le schéma s'adapte au sujet** : on part de ce que la section doit montrer (un lieu : carte ; un
    flux ou des passages : circuit ; des chiffres de deux sources : tableau ; des affirmations à contrôler :
    `a-verif`), jamais d'une forme choisie d'avance. `a-etapes` et `a-axe` ne sont **pas** des valeurs par
    défaut (déjà pris par Burnham, Colombie, Albanie) : ne les reprendre que si le sujet s'y prête vraiment.
    Un `a-tableau` doit tenir à 390 px sans défilement : ajouter dans le `<style>` de l'article
    `@media (max-width: 520px) { .a-tableau { min-width: 0; font-size: .82rem; } .a-tableau th, .a-tableau td { padding: 9px 8px; } .a-tableau td:first-child { white-space: normal; } }`.
    Exemple de schéma sur mesure : le circuit des deux ponts du Yalou (`a-circuit`, en HTML et CSS dans le
    `<style>` de l'article, lisible à 390 px). Les deux schémas d'un article n'ont pas la même forme, et
    aucun ne reprend la forme des deux articles précédents.
    Ne pas mettre deux schémas de la même forme dans un même article, et regarder les derniers articles
    publiés (`grep -l 'a-etapes\|a-axe' actualites/*/articles/*.html`) pour ne pas répéter la forme
    de l'article précédent. Données vérifiées et sourcées ; un nouveau type de bloc s'ajoute au
    `<style>` de l'article, jamais à la place de celui du gabarit.
- **Analyse** (`a-analyse`) : étiquette « L'analyse » (« Analysis »…), titre d'analyse original (jamais
  « Conclusion »), 2 paragraphes sans ton scolaire, en deux colonnes `a-analyse-corps` avec lettrine.
  **Les deux colonnes ont la même hauteur** à 1280, 1440 et 1920 px, dans chaque langue : mesurer avec
  Playwright (bas des lignes de chaque colonne, via `Range.getClientRects`) et, s'il y a une ligne
  d'écart, **ajouter une phrase dans la colonne de gauche ou en supprimer une à droite**. Pas de script
  d'égalisation, pas de retouche d'espacement, de police ni de marge.
- **Dans une copie** (`a-copie`, dans l'analyse, sous les colonnes ; « In an essay », « En una
  redacción », « Im Aufsatz » dans la version étrangère) :
  - « Accroche » (`a-accroche`) : un paragraphe prêt à recopier, qui part d'un fait daté et vérifié de
    l'article et finit sur la question qu'il pose. Pas de bouton « Copier ».
  - « Idée-force » : l'argument que l'article permet de défendre.
  - « Sujets où la placer » : 3 sujets de dissertation plausibles, variés (thèmes d'HGG, d'ESH, de philo,
    de langue…), **sans matière entre parenthèses** (retirées à la demande du propriétaire, novembre 2026).
  - « Piège à éviter » (`a-piege`, fond rose) : l'erreur de fait ou d'interprétation à ne pas commettre,
    avec le bon chiffre.
  C'est le seul endroit de l'article où le ton scolaire est permis.
- **Pour aller plus loin** (`a-plus`) :
  - « Réviser le cours » (`a-cours`) : le chapitre du site le plus proche du sujet (civilisation, HGG,
    ESH, dossier de culture générale…) avec sa photo (`meta.image` ou héros du chapitre), kicker
    « Réviser le cours · matière · année », titre, sous-titre du chapitre, bouton « Ouvrir le chapitre ».
    Sans chapitre vraiment proche, pas de carte.
  - « Lire aussi » (`a-lire`) : **4 articles** du site, les plus proches du sujet, en vignettes : image de
    l'article, kicker « Pays · Mois année », son `cardTitle` (traduit dans la version étrangère).
  - « Sources » (`a-sources`, numérotées) : média en `<b>`, titre en lien, date. 4 à 6 sources.
  - **Crédit de la photo de une** (demandé par le propriétaire, novembre 2026) : petite ligne grise de 11 px alignée à
    droite **sous la photo du héros**, dans chaque langue : `<figure class="a-hero-fig"><img class="a-hero-img" …><figcaption
    class="a-hero-credit">Photo : <photographe> / <agence>, via <média></figcaption></figure>` (« Photo: … » en anglais,
    « Foto: … » en espagnol et en allemand). Le CSS est dans `actualites/fiche-article.css` (rien à ajouter à l'article) et la
    fiche d'actualité recopie le crédit sous sa photo (`.fx-credit`). Le crédit se lit dans la légende de la page d'où vient
    la photo (« Photo : » de la demande) ; retrouvé nulle part, écrire seulement « via <média> » et le signaler au
    propriétaire. Jamais de crédit deviné.
- **Longueur** : **1 100 à 1 300 mots de texte courant** (chapô, sections, analyse, hors chiffres,
  schémas, chronologie et « Dans une copie ») dans la version française ; la version étrangère suit
  le même contenu. Compter avant de mettre en ligne. Une recherche web poussée (plusieurs sources par
  article) est nécessaire pour atteindre cette longueur sans rien inventer.
- Dans la liste du mois, l'article passe **en premier**.
- **Renvois vers d'autres articles** : pas de « Lire notre article », ni de « comme nous l'avons raconté
  dans notre article de juin », ni de « notre article précédent ». Le lien se met directement sur les mots
  qui portent l'information renvoyée (`<a href="slug.html" class="a-lien">l'attentat de Leipzig</a>`,
  `<a href="…" class="a-lien">une plage de la zone protégée de Vjosa-Narta</a>`).
- Faits vérifiés par recherche web, sans rien inventer.
- Pas de tiret cadratin « — » dans le texte, même dans les versions étrangères (voir section 1).
- **Contrôles** avec Playwright à 1280 et 390 px, dans chaque langue : aucune erreur JS, pas de
  défilement horizontal, toutes les images chargées (faire défiler la page : elles sont en
  `loading="lazy"`), titre du héros lisible, colonnes de l'analyse égales.

### Actualiser un article déjà en ligne

Demande type, copiée depuis la page admin « Idées pour le site » (type « Actualiser un article ») :
« Actualise l'article « <titre> » (<adresse>) : <le fait nouveau> » (+ « Photo : »). **Règle du propriétaire (novembre 2026) :
on ne modifie plus l'ancien article, on écrit un NOUVEL article** (nouveau fichier, nouveau slug, nouvelle carte en tête de
`ACTU_DATA`, nouvelle palette, nouvelle photo, mise en ligne complète) qui raconte le nouveau fait, avec sa propre fiche
d'actualité (`fiche-article.js`, tout le gabarit de la section 3). L'ancien article reste tel quel.
- **Fiche d'actualité** (`a-essentiel`, `a-chiffres`, chronologie, « Dans une copie »…) : écrite comme pour tout article,
  autour du nouveau fait, complète et lisible seule.
- **Article complet** : **ne pas rappeler ce qui a déjà été dit** dans l'article précédent. Le lien vers lui suffit : un
  renvoi `<a href="<ancien-slug>.html" class="a-lien">…</a>` posé directement sur les mots qui portent l'information (voir
  « Renvois vers d'autres articles »), dans le chapô ou la première section, puis on ne parle que des **nouveautés**, ce qui
  n'était pas dans l'ancien article. Pas de résumé des épisodes précédents, pas de reprise des mêmes chiffres, citations
  ou schémas. L'ancien article figure aussi dans « Lire aussi » (en premier) ; la longueur de 1 100 à 1 300 mots se fait
  avec du contenu neuf (recherche web poussée), jamais en recopiant l'ancien.
- La chronologie ne reprend que les dates nouvelles (au plus une date de l'ancien article, en repère).
- Vérifier le fait nouveau par recherche web (sources primaires d'abord : communiqué, dépôt officiel).

### Image

La demande peut venir de la page admin « Idées pour le site » (type « Nouvel article », demande à copier : sujet,
édition, note, « Source : » et « Photo : »). « Photo : » donne la photo de une par un lien (la télécharger et la
regarder) ou seulement son crédit (demander alors le fichier au propriétaire s'il n'est pas joint).
Enregistrer la photo de une fournie en WebP sous `actualites/<code>/images/<slug>.webp`, en largeur 1600 px maximum :

```python
from PIL import Image
im = Image.open(src).convert("RGB"); im.thumbnail((1600, 1600)); im.save(dst, "WEBP", quality=86)
```

### Accueil de l'actualité (`actualites/actualites.html`)

« Le kiosque », choisi par le propriétaire sur maquette : fond **noir** (`#0b0b0c`), titre « Actualité », puis
seulement les cinq éditions, chacune en petit journal crème posé de travers : **« Le monde » en haut, en large
rectangle sur les deux colonnes** (`.journal.large` : photo à gauche, titre et 3 brèves à droite), puis Monde
francophone, anglophone, hispanophone et germanophone deux par deux (demande du propriétaire, 28 novembre 2026) (titre de l'édition dans sa langue,
nombre d'articles, la une avec photo, 2 brèves). **Chaque journal entier est un seul lien vers la page d'accueil
de son édition** (`<code>/index-<code>.html` : « Le monde », « English-speaking world »…), sans lien à l'intérieur. Le script lit `ACTU_DATA` de
chaque `tous-<code>.html` : rien à mettre à jour à la main.

### Carte dans les listes

Ajouter l'entrée **en tête** de `ACTU_DATA`, dans `tous-<code>.html` **et** dans la
page pays ou région :

```js
{
  id: '<slug>',
  pays: 'Royaume-Uni', flag: '🇬🇧',
  theme: 'Sécurité', domain: 'securite',
  // pays_filter: 'russie',   // seulement si le tag affiché n'est pas le pays filtré
  cardTitle: '…',
  image: 'images/<slug>.webp',
  externalUrl: 'articles/<slug>.html',
  month: 9, year: 2026
},
```

- Couples `theme`/`domain` existants : Géopolitique/geopolitique, Politique/politique,
  Économie/economie, Social/social, Environnement/environnement, Sécurité/securite,
  Numérique/numerique, Défense/defense, Santé/sante.
- **Édition francophone** (créée le 28 novembre 2026, bandeau violet `#3A2468`) : France, Belgique, Québec.
  Un sujet sur la France, la Belgique ou le Québec va ici, plus dans l'édition mondiale ni l'anglophone (les 12 articles
  France / Belgique du monde et l'article sur les élections au Québec de l'édition anglophone y ont été déplacés, avec une
  page de renvoi à leur ancienne adresse ; ce dernier garde sa version anglaise, source du texte du jour d'anglais du
  27 octobre 2026). Un sujet fédéral canadien reste dans l'anglophone. **Pas d'Afrique** (déjà dans le monde) ni de
  **Suisse** (déjà dans l'édition germanophone, bilingue). Une carte de pays sans article est cachée toute seule.
- Tag `pays` : le sujet principal. Par exemple, une rencontre entre ministres à l'ONU a
  le tag `pays: 'ONU'`, `flag: '🇺🇳'`.
- **`cardTitle` sur 2 à 3 lignes**, jamais 1 ni 4 : environ **70 à 99 caractères**.
  Vérifier le rendu à 390, 1280, 1440 et 1920 px de large si besoin.

## 4. Cours

### Chapitres

- Chaque matière a sa page d'index, par exemple `deuxieme_annee/maths/index.html`, qui
  liste les chapitres (`chapter-item`).
- Index de 1re année (HGG, maths, ESH, philo, anglais, espagnol, allemand) et de 2e année (HGG, maths, ESH, philo ; pas les langues), : habillage « atlas
  nocturne » choisi par le propriétaire (`cours-index.css`, `<body class="ci">`, fond noir, titres
  Fraunces, un dessin au trait par matière, une seule liste sans parties ni suivi de lecture, rangée en colonnes : 1, 2, 3… descendent la colonne de gauche, la suite reprend à droite).
  Ajouter un chapitre = copier une ligne `chapter-item` de `.ci-liste` et mettre à jour le compteur
  `.ci-compte`. Sous-titre (`.ci-intro`) : une phrase de présentation de 2 lignes au plus, sans énumérer les cours ni « Les N chapitres… » (modèle : celui de l'HGG). Titre
  sur 2 lignes au plus (`ci-titre long` réduit la taille si besoin). Les cartes « fiche du jour » /
  « texte du jour » (`colles-card`) sont une pastille d'une ligne dans l'en-tête et gardent leur balisage. **Index de langues de 1re année**
  (anglais, espagnol, allemand ; maquette I validée par le propriétaire le 13 décembre 2026, toile https://claude.ai/artifact/5oHL8PwBqWZQE35ZjTQhyT) :
  même habillage, mais dans le héros seulement deux boutons, « Voir les N leçons » (`ci-btn plein`, vers `#lecons`) et « Mes flashcards » ;
  sous le héros, une section `section.ci-zone.ci-quot` « Au quotidien » (lien « Tout l'espace au quotidien → ») avec deux cartes discrètes
  `a.ci-jour` (vignette, étiquette, titre, ligne grise) : le texte du jour (écrite à la main, voir « Procédure d'un nouveau jour ») et le thème
  du jour (`#ci-theme`, rempli par le script de la page depuis `flashcards/themes/`, caché s'il n'y en a pas). Liste des leçons inchangée (pas de familles : refusé).
  Index d'HGG (1re et 2e année), d'ESH (1re année) et de philo (1re et 2e année) : liste à vignettes (`body.ci-vignettes`,
  `.ci-vig`) : chaque ligne montre une vignette (`vignettes/chapitre-N.webp`, 360 px, WebP), à créer pour tout nouveau
  chapitre : l'image du héros en HGG, une photo ou un tableau libre de droits (Commons) qui évoque le chapitre en ESH et en philo.
  Maths et langues gardent le repère numéroté (choix du propriétaire).
- **Auteurs des cours de maths** (choix du propriétaire, décembre 2026, maquette B validée, toile https://claude.ai/artifact/G9JTS73C18oKfG8tFxWQyB) : **1re année = Christophe Carron**, **2e année = Aurélien Lascroux**, pour tous les chapitres. En haut, sur la ligne des badges, après `.fx-meta` : `<span class="fx-auteur">Cours de <b>…</b></span>` ; en bas, dans `.fx-fin`, `<span class="f-credit">Cours rédigé par <b>…</b></span>` entre les deux boutons, « Tous les chapitres de maths » et le chapitre suivant (le bouton « chapitre précédent » a été retiré à la demande du propriétaire : jamais trois boutons ; dernier chapitre : précédent et tous ; sur téléphone, le crédit passe sous les boutons). Nom en gras à la couleur du chapitre (`--vert`). CSS dans `cours-maths.css`. Un nouveau chapitre reprend ces deux lignes.
- **Chapitres de maths de 1re année : gabarit « fiche de cours »** (demande du propriétaire, novembre 2026 ; faits : chapitres 1 à 18, c'est-à-dire tous,
  à reprendre un par un, demande type : « go chap N » ; **2e année** (`deuxieme_annee/maths/chapitreN.html`, même gabarit, `fx-meta` « Mathématiques approfondies · 2e année », fil Accueil / 2e année / Mathématiques) : chapitres 1 à 5 faits ; **pas de repères historiques sur les mathématiciens**, retirés à la demande du propriétaire : ne pas en remettre). Style des fiches de l'espace de cours particuliers (fiche 02, la dérivation)
  **sans « À toi de jouer » ni exercice**. Feuille commune `cours-maths.css` (classes de `cours-particuliers/fiche.css` : `fx-tete`,
  `fx-ess`, `fx-partie`, `bloc definition|propriete|theoreme|methode|exemple`, `details.bloc.demo.option`, `notes > note.piege|retenir`,
  `formules > formule`, `tab-val` dans `defil`, `pre.code`, plus `h3.fx-sous` pour les sous-parties « 2.1 »), `cours-maths.js` (KaTeX)
  et `cours-maths-schemas.js` (schémas interactifs `<div class="fig" data-schema="secante|reference|trigo|pascal|telescope|produit|transposee|suites|toile|integrale|primitive|gauss|droites|venn|fleches|arbre|binomiale|racines|taylor|plan|coordonnees|equivalent|dl|lineaire|serie|lois|impropre|projecteur|couple|accroissements|riemann|somme3|propres|diagbase|cauchy|orthoprod|gram|repartition|densites|escalier|niveau|coupe|partielle|gradient|extremum|plantangent|direction">` (surfaces en perspective : `vue3`, `peindre`, `rendre3` ; lignes de niveau : `iso`), moteur
  repris de `cours-particuliers/schema.js`). Jamais de lien vers `cours-particuliers/` depuis ces pages. Refonte = même nom de fichier,
  balises `og:`/description/canonical gardées, tout le texte de l'ancien cours repris (fautes corrigées et signalées), pas de sommaire,
  bas de page `fx-fin` (chapitre précédent, tous les chapitres, chapitre suivant), espaces insécables hors formules, formules qui
  tiennent à 390 px (couper en `aligned` ou passer la condition dans le texte ; dans les notes et libellés des schémas, écrire `>` et `\lt`, jamais `&gt;` ni `&lt;`, qui s'affichent tels quels ; `.bloc` masque ce qui dépasse : vérifier aussi les formules en ligne des étapes, qui peuvent être coupées sans défilement visible ; dans un encadré `.note`, une formule trop longue élargit toute la page : vérifier, démonstrations dépliées, qu'aucun élément ne dépasse 390 px). **À faire d'office à chaque chapitre** (consigne du
  propriétaire) : un exemple résolu en 3 étapes par partie ou sous-partie importante, les démonstrations utiles repliées « à
  dérouler », un ou deux schémas interactifs pertinents (nouveau type = une fonction de dessin et une entrée de `TYPES`), et les
  retouches de contenu évidentes ; signaler dans la réponse ce qui a été ajouté ou corrigé. **Une couleur par chapitre**, jamais deux
  fois la même : classe `pal-<nom>` sur le `<body>`, définie à la fin de `cours-maths.css` (`--vert*` = couleur du chapitre,
  `--bleu*` = couleur des « À retenir », `--tete-p`). Prises : chapitre 1 bleu encre `#1f4e96` (défaut, « À retenir » sarcelle),
  chapitre 2 vert sapin `#24643a` (`pal-sapin`, « À retenir » bleu), chapitre 3 grenat `#8c1c3c` (`pal-grenat`, « À retenir » sarcelle), chapitre 4 bleu pétrole `#0d5b73` (`pal-petrole`, « À retenir » vert), chapitre 5 vert olive `#566b14` (`pal-olive`, « À retenir » bleu), chapitre 6 brun cacao `#6b3e26` (`pal-cacao`, « À retenir » sarcelle), chapitre 7 ocre `#7d5f0a` (`pal-ocre`, « À retenir » bleu), chapitre 8 indigo `#3b3a8f` (`pal-indigo`, « À retenir » sarcelle), chapitre 9 ardoise `#3a4a5c` (`pal-ardoise`, « À retenir » sarcelle), chapitre 10 prune `#5e2750` (`pal-prune`, « À retenir » sarcelle), chapitre 11 brique `#8a3324` (`pal-brique`, « À retenir » bleu), chapitre 12 émeraude `#0a6b50` (`pal-emeraude`, « À retenir » bleu), chapitre 13 framboise `#9b1d5a` (`pal-framboise`, « À retenir » sarcelle), chapitre 14 turquoise `#0b7a75` (`pal-turquoise`, « À retenir » bleu), chapitre 15 anthracite `#33383f` (`pal-anthracite`, « À retenir » sarcelle), chapitre 16 sauge `#4a6b5a` (`pal-sauge`, « À retenir » bleu), chapitre 17 vert pré `#3b7a22` (`pal-pre`, « À retenir » bleu), chapitre 18 bleu nuit `#1e2b5e` (`pal-nuit`, « À retenir » sarcelle) ; 2e année, chapitre 1 taupe `#6a5a4c` (`pal-taupe`, « À retenir » bleu), chapitre 2 azur `#1b6ca8` (`pal-azur`, « À retenir » sarcelle), chapitre 3 carmin `#a51d2d` (`pal-carmin`, « À retenir » bleu), chapitre 4 fuchsia `#9d1f7c` (`pal-fuchsia`, « À retenir » sarcelle), chapitre 5 cobalt `#2743c9` (`pal-cobalt`, « À retenir » sarcelle). Éviter le violet (réservé aux blocs « Méthode ») et l'orange
  (pièges).
- **Mode focus des notions de philo de 2e année** (maquette « A · La fiche » validée par le propriétaire le 22 décembre 2026, toile
  https://claude.ai/artifact/PbNPGXenw69R1GF2NyoZUA ; fait pour `deuxieme_annee/philosophie/notion-2-bonheur.html`, qui
  sert de modèle, et `notion-1-morale.html`, refaite en entier au même style le même jour : une couleur `--a` par notion, bonheur bordeaux `#7a1f2b`, morale bleu `#1f4468`, État vert `#2b5a40` (`notion-3-letat.html`), culture brun orangé `#8a4b12` (`notion-4-culture.html`), langage violet `#5b3a78` (`notion-5-langage.html`, qui garde en bas ses 10 sujets corrigés, `section.sujs` ; portraits de Benveniste et d’Austin fournis par le propriétaire), liberté bleu-vert pétrole `#0d5a66` (`notion-6-liberte.html`, qui garde son `DECK` de 30 cartes en fin de page, lu par `outils/flashcards.py`, et 3 sujets avec leur plan), conscience prune `#8a2760` (`notion-7-conscience.html`), technique ardoise `#3a4b5c` (`notion-8-technique.html`, portrait de Simondon fourni par le propriétaire), vérité olive `#66600f` (`notion-9-verite.html`), justice brique `#a3321f` (`notion-10-justice.html`), inconscient indigo `#2e2a6b` (`notion-11-inconscient.html`), travail moutarde `#7d6000` (`notion-12-travail.html`), art framboise `#b0124f` (`notion-13-art.html`), nature vert pré `#35701c` (`notion-14-nature.html`), temps brun taupe `#6b4a3a` (`notion-15-temps.html`), religion bleu azur `#1f6f9c` (`notion-16-religion.html`), science cobalt `#2347c5` (`notion-17-science.html`), devoir orange brûlé `#b04a00` (`notion-18-devoir.html`), raison émeraude `#00755a` (`notion-19-raison.html`) : les 19 notions sont faites (23 décembre 2026) ; les œuvres (`OE`) ne sont pas limitées à celles du site, demande du propriétaire du 23 décembre 2026 ;
  cours construit autour d'un problème en 4 parties, pas une liste d'auteurs) : interrupteur « Cours complet / Mode focus » sous le chapeau (`.fb-sw`, choix gardé dans `ecg-cours:focus`), bloc `section.fb#focus`
  juste avant `main.cours`. Il ne contient que **les définitions** (la notion en grand, puis 3 mots voisins) et **les auteurs avec leur thèse**, du plus
  ancien au plus récent : portrait (`images/focus-<nom>.webp`, 360 px, carré), nom, œuvre, thèse en une phrase, puis 4 ou 5 lignes simples et explicites
  (55 à 75 mots, un exemple ou une citation du cours). **Les notions de l'auteur sont expliquées dans son texte**, surlignées. Refusés : le plan du cours
  (« Il dépend de nous »…), une liste séparée des mots des auteurs ; pas d'œuvres, de transitions ni de bilan.
- Un nouveau chapitre reprend la page du chapitre précédent. Par exemple
  `deuxieme_annee/maths/chapitre1.html` : palette sarcelle, titre du héros sur
  **2 lignes maximum** sur ordinateur.

### Chapitres d'HGG : gabarit « dossier d'archives »

Choisi par le propriétaire (octobre 2026) au terme d'une longue mise au point sur **HGG 1re année, chapitre 4**
(`premiere_annee/hgg/chapitre-4/chapitre-4-hgg.html`), qui sert de **modèle** : **tous les chapitres d'HGG (1re et 2e
année) seront refaits sur ce gabarit**. Demande type : « Refais le chapitre N d'HGG au nouveau style ». Refonte = **même
nom de fichier** (section 1), balises `og:`/`twitter:`/description/canonical gardées. Partir d'une copie du chapitre 4 :
tout le CSS est dans le `<style>` de la page (portée `#cours.thC`, palette kaki `--a1:#4b5a3c`, rouge `--a3:#a3292a`,
polices Newsreader / Libre Franklin / IBM Plex Sans Condensed / Big Shoulders Display), ainsi que les scripts (mode focus,
« Mes révisions », impression). **Une palette par chapitre**, jamais deux fois la même : remplacer dans tout le fichier les couleurs du chapitre 4 (kaki et leurs teintes, rouge, y compris les `--p` des parties de la frise de « Mes révisions » et la teinte `.f2` des schémas) ; les punaises et scotchs décoratifs ne changent pas. Palettes prises : chapitre 4 kaki `#4b5a3c` / rouge `#a3292a` ; chapitre 3 (refait en octobre 2026) bleu ardoise `#2f4b66` / rouille `#b0451c` ; chapitre 2 aubergine `#4a2d5c` / framboise `#9b2457` ; chapitre 1 sépia `#5b3a24` / cobalt `#1f5fa8` ; chapitre 5 graphite `#33363d` / rouge drapeau `#c41e1a` ; chapitre 6 latérite `#8a3a1c` / vert palme `#1d7a55` ; chapitre 7 bronze `#6e5514` / bleu ONU `#1c6fc0` ; chapitre 8 mûre `#6d2353` / vert jade `#138a6c` ; chapitre 9 bleu marine `#1b3668` / safran `#c98a0a` ; chapitre 10 vert pré `#2e6a22` / magenta `#b0247a` ; chapitre 11 violet améthyste `#5b2a8c` / vert anis `#6b9a12` ; chapitre 12 carmin `#a3173f` / bleu pétrole `#0d6e86` ; chapitre 13 cuivre `#b4500f` / indigo `#3f4aa8` ; chapitre 14 vert lichen `#5c6a14` / violet `#8a3ab9` ; chapitre 15 fuchsia `#a1008f` / bleu glacier `#1a8fc0` ; chapitre 16 lavande `#615289` / corail `#e0566f` ; 2e année, chapitre 1 (Géopolitique des Amériques) émeraude `#1d5c47` / orange brûlé `#c75a12` ; 2e année, chapitre 2 (Les États-Unis) bordeaux `#7a1e2c` / or `#9a6a0c` ; 2e année, chapitre 3 (L'Amérique latine) indigo `#3b347f` / turquoise `#0b7785` ; 2e année, chapitre 4 (Proche et Moyen-Orient, refait en novembre 2026 sur le cours du propriétaire, paragraphes de 4 lignes au plus à 1280 px et listes à puces) bleu roi `#26449a` / rouge `#b3303c` ; 2e année, chapitre 5 (La construction des territoires africains) ocre `#8a5c08` / vert `#0f7a5f` ; 2e année, chapitre 7 (Tensions et conflits en Afrique, décembre 2026, cours de Tangui Pennec) rouge sang `#9e1b1b` / bleu `#2a6a9e` ; le chapitre 6 (L'Afrique face au développement : politiques et enjeux) n'a pas encore de contenu, il figure dans l'index en `div.ci-prochain` sans lien. Choisir une teinte principale franchement différente de celles déjà prises (une sarcelle, trop proche de l'ardoise du chapitre 3, a été refusée). On garde : la barre `sn sn-cours sn-hgg sn-archive`, le script du surligneur réduit à
« Mes révisions » (il lit `.content`, `.hgg-part-title`, `.hgg-section-title`, `.hgg-part-num`, `.ch-hero h1`, `.chap-label`),
le `DECK`, le bouton « retour en haut ».

**Contenu.** Reprendre **tout** le texte de l'ancien cours (vérifier par comparaison qu'aucune info n'est perdue), le
corriger et le vérifier par recherche web (chiffres datés, fourchettes d'historiens, dates exactes des conférences, etc.) ;
signaler au propriétaire ce qui est corrigé ou ajouté de mémoire. Pas de tiret cadratin. Chaque paragraphe de la colonne de
droite a un appui dans le texte (pas de fiche sur une notion absente du texte : sinon ajouter une phrase au texte).

**Ordre des blocs** (dans `#cours .wrap`) :
1. **Héros** `header.hero.hv.hv1.ch-hero` : grande photo panoramique en tirage (`.t-photo`, scotch), étiquette de titre
   `.t-etiq` (titre en Big Shoulders, sous-titre d'une phrase). **Pas de légende** sous la photo, pas de tampon.
2. **Sommaire** `nav.plan` : **seulement les grandes parties** (`.pl-p`), l'interrupteur « Mode focus » (`.fx-sw`) et le
   lien « Résumé (PDF) » (`resume-chapitreN.pdf`). **Pas de bouton PDF du cours** dans la barre (retiré).
3. **L'essentiel** `section.ess` : 3 points numérotés et 4 chiffres (le plus marquant en rouge), centrés.
4. **Parties** `section.partie` : en-tête `.p-tete` (`<small>Partie I</small>`, `h2.hgg-part-title`, grand chiffre romain
   en filigrane `.p-num`, jamais coupé, un seul filet dessous) ; puis les sous-parties `section.sp` (une sur deux en
   `.sp.rev`, colonne à gauche) : `.corps` (`h3.hgg-section-title` avec `<i>I.1</i>`, intertitres `h4.sub`, paragraphes,
   `p.fort` à filet rouge pour la phrase clé, `ul.puces`) et `.cote` (colonne de côté). **La colonne de côté suit l'ordre
   du texte** (la fiche en face du passage qu'elle illustre) et finit à peu près à la hauteur du texte : **pas de vide**
   (ajouter une photo ou retirer une fiche, déplacer un bloc).
5. **Blocs de la colonne de côté** : fiches `.v.fiche.att-pin` (punaise de couleur variable `--pin`) pour les graphiques
   `.bars`, chiffres `.stats`, cartes `.cartes` (`.ca`), frises `.frise` (la plus récente en haut, `li.cur`), chaînes
   `.flux`, listes `.liste5` ; photos et schémas `.v.fig.scotch` / `.schema.scotch` (scotch de couleur variable `--tape`,
   inclinaisons `--tr`, `--rot`), photos en paysage, légende « Doc. N · … ». Photos et schémas tantôt à gauche, tantôt à
   droite (`.sp.rev`).
6. **Blocs pleine largeur** entre les sous-parties : citations en coupure de journal `figure.large.coupure` (toute la
   largeur, petite taille de texte, source en dessous) ; **fiches de penseurs** `article.large.portrait` (portrait en
   polaroïd `.pt-pola` avec scotch, kicker « Métier · œuvre, date », `h6`, texte ; portraits WebP `images/portrait-<nom>.webp`) ;
   encadrés à volets `.large.cp.cp2` / `.cp3` (étiquettes `.cp-tag`) ; document `.large.kdoc` (ex. Long Télégramme,
   dans sa sous-partie) ; carte commentée `.large.atlas` ; graphiques `.large.gp` ; schéma large `.large-schema`
   (scotch visible, défilement horizontal seulement sur téléphone, schéma simple : pas d'éléments sans lien).
7. **Définitions** `.def` dans le texte : étiquette « DÉFINITION », le mot en IBM Plex Sans Condensed gras capitales.
   Encadrés `.encadre` (titre en capitales kaki).
8. **Bilan** `section.bilan` : « Bilan · Chapitre N », une phrase-bilan en grand, puis une idée par grande partie (titre en
   gras + une phrase, **2 lignes chacune**, sans liste d'exemples). Pas de lien « chapitre suivant » dans le bilan.
9. **Pour aller plus loin** `section.plus2` : **6 cartes au plus** `.pl-c` (chapitre suivant, dossiers de culture générale,
   œuvres de l'Humanité), sans groupes ni ligne de crédits. **Pas** de « Dans une copie » ni de liste de sources.
10. **Fin** `footer.fin2` : deux boutons compacts, « ← Tous les chapitres d'HGG » et « Chapitre N+1 · titre → ». Pas de
    bouton flashcards.

**Mode focus** (interrupteur du sommaire, mémorisé dans `localStorage` `ecg-cours:focus`, pastille « Cours complet ») :
le cours se resserre sur l'essentiel, environ la moitié du texte. Masquer avec la classe `nf` (blocs entiers ou
`<span class="nf">` dans une phrase, qui doit rester correcte dans les deux modes) : fiches de penseurs, photos sauf
le héros, coupures sauf une, exemples en trop (**un seul exemple par idée**), « Pour aller plus loin ». `<span class="fo">`
= texte visible seulement en focus (rare, faits déjà dans le cours). Garder titres, essentiel, définitions, chiffres clés,
schémas essentiels, bilan. En focus, la colonne de côté flotte dans le texte (script `flotter`), une colonne vide est
masquée (`.cote.nf`), un intertitre seul à côté d'une fiche descend avec son texte. Ne pas ajouter ni retirer de blocs
`p/li/h*/figcaption/td/th/dt/dd/blockquote` en balisant (l'éditeur s'appuie sur leur rang).
**Nouvelle formule (choisie par le propriétaire, octobre 2026 ; faite pour les chapitres 1, 2, 3 et 4 de 2e année)** : le mode focus n'allège plus le cours,
il affiche un **second cours réécrit**, lisible en 10 minutes (≈ 2 300 mots) : bloc `section.fc#focus` entre le sommaire et
`.content` (en focus, `.content` est masqué sauf le bilan ; le sommaire pointe vers `#f1`…). En-tête `.fc-tete` (problématique,
« La réponse » `.fc-these` = la thèse en une phrase, plan détaillé ; pas de pastilles de durée, jugées inutiles), parties `.fc-p` (idée directrice `.fc-idee`), sous-parties `.fc-sp` : à gauche titre + chiffre clé
(`.fc-g`, statique, pas collant), à droite arguments numérotés `.fc-arg` (idée en gras + explication, **un seul exemple**
`.fc-ex`), une définition `.fc-def` ; à la fin de chaque partie, une conclusion `.fc-concl` (« Conclusion · Partie N », une ou deux phrases). Contenu tiré du cours, rien de nouveau. Ce PDF **remplace le résumé** : il est publié sous `resume-chapitreN.pdf` (seul bouton « Résumé (PDF) » du sommaire, sans pied de page ; l'ancien gabarit
`outils/resume-chapitre/hgg2-chapitre1.html` ne sert plus pour ce chapitre) :
`python3 outils/cours-focus-pdf.py <page> <dossier>/resume-chapitreN.pdf` (vérifier que la partie I commence dès la page 1 : sinon resserrer l'en-tête du bloc d'impression, pas le texte) (A4, sans marge de notes, 7 pages : héros du cours complet à sa taille normale (photo jamais agrandie, refusé), plan, puis le cours focus pleine largeur ; chaque sous-partie = titre et chiffre clé **en haut**, contenu dessous, jamais titre à gauche et texte à droite), à
relancer après toute modification du cours focus.

**Mode éditeur** (`editeur.js`, administrateur seulement) : `<script src="../../../editeur.js" data-racine="#cours" defer>`
en fin de `<body>`. Le propriétaire modifie le texte sur la page et l'enregistre **directement sur `main`** via l'API
GitHub (jeton dans son navigateur). Conséquence : **avant de travailler sur un chapitre, toujours repartir du `main` le plus
récent** (`git fetch origin main` puis fusion), pour ne jamais écraser ses éditions.

**« Mes révisions »** (bouton flottant rond kaki, icône de cartes ; plus de surligneur) : plein écran à onglets
Flashcards / Frise / Sujets (habillage kaki `.rv-ov`, dernier onglet mémorisé). Données dans le script de la page :
`PARTS`, `DECK` (identifiants par position : **garder l'ordre et le nombre de cartes** quand on corrige), `EVENTS`
(frise : le dernier champ est un extrait **exact** du texte du cours, vérifier que chaque « Voir dans le cours » trouve son
passage), `HOOKS` (accroches), `ESSAY` (corrigé de dissertation ; `**gras**` et `==surligné==` permis pour aérer : mots
clés, entrée de chaque point du plan, phrases qui répondent au sujet). Toutes ces données doivent reprendre les chiffres
du cours corrigé (pas de valeurs d'un ancien cours) et sans tiret cadratin.

**Résumé** (`resume-chapitreN.pdf`, lien du sommaire) : 2 pages A4, une carte par sous-partie (idée principale + 2 points,
un seul exemple), dans l'esprit du mode focus. Gabarit : `outils/resume-chapitre/` (copier `hgg1-chapitre4.html`,
feuille `style.css`) ; `python3 outils/resume-chapitre/generer.py <html> <pdf>` signale une page qui déborde. Page 1 :
titre (pastille « Résumé »), phrase-bilan, parties I et II ; page 2 : partie III, frise de 8 dates repères aux couleurs des
parties, 4 chiffres, puis « À retenir » (encadré sombre), « Dans une copie » et « Notions clés » (4 notions).

**Carrousel « Le chapitre en 10 cartes »** (demande type : « Fais un carrousel pour le chapitre N ») : 10 cartes
1080 × 1350 (format Instagram), habillage archives aux couleurs du chapitre : couverture, idée du chapitre + 4 chiffres,
deux cartes par partie (photo du chapitre scotchée, sous-parties, un petit schéma : vagues, barres, deux colonnes…),
8 dates repères (la plus récente en haut), « À retenir » (idée-force, 4 notions, « Dans une copie »). Contenu repris du
résumé PDF et du cours, rien de nouveau. Source : `outils/carrousel/<hgg1|hgg2>-chapitreN.html` (copier
`hgg2-chapitre1.html`, feuille `style.css`, palette dans le `:root`, texte alternatif de chaque carte dans `data-alt`) ;
`python3 outils/carrousel/generer.py <html> <année>/hgg/carrousel/chapitre-N <scratchpad>/png` écrit les WebP du site
et les PNG pour Instagram (envoyés au propriétaire, jamais versionnés) et signale un bloc qui touche le pied de carte.
**Pas encore sur le site** (choix du propriétaire, octobre 2026) : ne livrer que les PNG, sans rien mettre sur la page.
Quand il le demandera : bloc `section.carr#carrousel` juste après le bilan (images seulement, aucune balise lue par
l'éditeur), lien « Carrousel » dans le sommaire, CSS et script en fin de page : tout est prêt dans le commit `e3dcc71`
(`git show e3dcc71 -- deuxieme_annee/hgg/chapitre-1-hgg.html`).

**Vidéo « motion design » du chapitre** (demande type : « Fais la vidéo du chapitre N ») : MP4 horizontal 1920 × 1080,
25 images/s, sans son (le propriétaire ajoute sa musique), **tout le chapitre**, texte posé et lisible (3,5 mots/s), même
habillage archives que le carrousel. Source : `outils/video/<hgg1|hgg2>-chapitreN.html` (copier `hgg2-chapitre1.html` :
palette dans le `:root`, `SP`, `PARTIES`, puis `PLANS`, un plan par écran, deux colonnes de blocs : texte, définition,
fiche, chiffres qui défilent, barres, frise la plus récente en haut, photo scotchée « Doc. N », coupure, penseur, schéma
animé de `moteur.js`) ; contenu repris du cours, rien de nouveau, pas de tiret cadratin. Le moteur (`moteur.js`, `style.css`)
calcule les durées de lecture et les animations. `python3 outils/video/generer.py <html> --controle` (blocs qui débordent,
titres trop longs, durée), `--images <dossier>` (une image par plan, à regarder), puis
`python3 outils/video/generer.py <html> <scratchpad>/<nom>.mp4` (environ 0,1 s par image, en 4 tranches parallèles).
Le MP4 est envoyé au propriétaire, **jamais versionné ni mis sur le site**.
**Voix off lue par le propriétaire sur la vidéo muette** (demande type : « Fais-moi le texte de la voix off du chapitre N, c'est
moi qui m'enregistre ») : texte `outils/video/<hgg1|hgg2>-chapitreN-voix-video.txt`, un bloc `[N]` par écran, chaque phrase sur
une ligne `@k` = elle se dit quand le k-ième élément de l'écran apparaît (ordre d'apparition, voir
`python3 outils/video/texte-voix.py <html> --contenu 1-20`). Chaque phrase décrit ce qui est à l'image à ce moment-là (photo,
chiffre, frise, définition, portrait), avec les mots et les chiffres de l'écran, sans rien d'autre. `python3 outils/video/texte-voix.py
<html> <texte> --sortie <scratchpad>/<doc>.txt` simule la lecture (2,6 mots/s ; phrase au plus 2 s en retard sur son élément,
écran fini avant la transition) jusqu'à ✅, puis écrit le texte à lire avec l'heure de chaque phrase (envoyé au propriétaire).
Fait : chapitre 1 de 2e année (116 écrans, 6 100 mots).
Numéro du chapitre : `const CHAP = { n: 3, suite: 0 }` dans la source (couverture, tampon, bilan ; `suite` = chapitre de l'écran
de fin et sa vignette, 0 s'il n'existe pas encore, avec `suiteK` pour l'étiquette). Titre court d'une sous-partie en 3e champ de `SP`
(sommaire et carton d'une partie à plus de 4 sous-parties), `haut` sur la couverture pour un titre sur 3 lignes. Schémas animés de
`moteur.js` : `metropole`, `maquila` (chapitre 1), `valse`, `venezuela`, `corridor` (chapitre 3). Fait : chapitre 3 de 2e année
(`hgg2-chapitre3.html`, 100 écrans, 42 min sans voix, novembre 2026).
**Version verticale 9:16** (demande type : « Fais la vidéo du chapitre N en 9:16 », pour Reels, TikTok, Shorts) : même source,
mêmes plans et mêmes durées (la voix d'une version sert à l'autre), option `--format 9:16` sur toutes les commandes de
`generer.py` (1080 × 1920). Le moteur empile les colonnes dans l'ordre des blocs et agrandit chaque écran (zoom des blocs,
jusqu'à 145 %) pour remplir l'espace entre le titre et le pied ; les écrans spéciaux ont leur mise en page verticale
(`.v916` dans `style.css` : couverture, cartons de partie, dates repères sur un axe vertical, fin). `--controle --format 9:16`
signale un écran dont le texte a dû descendre sous 90 % (l'alléger) ou un élément hors cadre. Fait pour le chapitre 1 de
2e année (octobre 2026, sans voix : crédits ElevenLabs insuffisants). **Version courte** (5 à 10 min, demandée par le
propriétaire pour le 9:16 à la place des 50 min de la version complète) : source `outils/video/<hgg1|hgg2>-chapitreN-court.html`,
copie de la source complète réduite à une vingtaine d'écrans clés repris tels quels (couverture, idée du chapitre, cartons
de partie, 4 ou 5 écrans par partie, dates repères, bilan, fin ; liste des numéros en tête de `PLANS`), photo d'un carton de
partie changée si elle répète celle d'un écran voisin. Fait : `hgg2-chapitre1-court.html` (23 écrans, 8 min 50 sans voix,
7 min 09 avec). Sa voix : `<…>-court-voix.txt`, repris des blocs de la version complète, transitions (« D'abord l'intégration
nationale… ») et cartons de partie adaptés ; repères `v` ajoutés dans la source courte.
Fait aussi : `hgg2-chapitre3-court.html` (36 écrans, 14 min 08, sans voix, novembre 2026 : le propriétaire voulait 15 min au
plus pour tout le chapitre ; « L'essentiel » et « À retenir » gardés, sommaire retiré).
**Documentaire sans voix** (préféré par le propriétaire à la vidéo de cours pour les réseaux, novembre 2026 ; demande type :
« Fais le documentaire du chapitre N ») : 16:9, 15 min au plus, façon Arte, habillage « cinéma sobre » du documentaire du
chapitre 2 (photos plein cadre, cartes animées d3, graphiques), propos porté par des phrases courtes à l'écran, tempo = temps
de lecture. Modèle : `hgg2-chapitre3-doc.html` (découpage `hgg2-chapitre3-doc-plans.md`, 14 min) ; musiques fournies par
le propriétaire (Pixabay, jamais versionnées), table `id="musique"` dans la source, mixage `doc-musique.py`. MP4 envoyé,
jamais versionné.
Voix off (ElevenLabs, voix « Paul K », modèle Multilingual v2) : un texte par écran qui **garde les mots, les noms et les chiffres de l'écran** mais ne le lit
pas mot à mot : il les relie et les explique (le pourquoi, le lien avec l'écran d'avant, l'usage dans une copie), phrases
courtes et orales, faits du cours seulement (une version trop détachée de l'écran a été refusée) ; sigles écrits comme ils se prononcent, écrans séparés par `<break time="2.5s" />`, blocs de moins de 4 500 caractères ; le propriétaire renvoie un
MP3 par bloc. **La voix fixe le tempo** (le propriétaire a trouvé la vidéo « au rythme de lecture » trop lente, il la veut
dynamique) : `python3 outils/video/voix.py prepare --bloc <bloc.mp3>:<premier écran> … --dossier <scratchpad>/voix`
coupe la voix écran par écran, raccourcit les silences et l'accélère de 7 % (15 % jugé « légèrement trop vite ») ; `generer.py … --voix <dossier>/voix.json
[--plans 1-15]` fait durer chaque écran le temps de sa voix plus 0,8 s (4 s au moins) (apparitions resserrées, transitions en
glissement) ; `voix.py poser <html> <video.mp4> <sortie.mp4> --dossier <dossier> [--plans 1-15]` pose la voix. Écran supprimé après l'enregistrement de la voix : `prepare … --ignorer <n° de l'écran dans le texte
de la voix>` jette son morceau et décale les suivants (ainsi l'écran 4 « Quatre chiffres pour commencer » du chapitre 1 de
2e année, retiré : toujours passer `--ignorer 4` avec les blocs de ce chapitre). **Calage sur les mots** : `prepare` transcrit aussi la voix (Whisper, `pip install faster-whisper`,
modèle « small », `WHISPER_DIR` pour son dossier) dans `mots.json`, que `generer.py --voix` lit : chaque élément apparaît
quand la voix dit son mot repère (champ `v` du bloc, `vs: [...]` pour les éléments d'une liste, de chiffres, d'une frise,
de cartes ; sinon ses mots en gras, son chiffre, sa date ou ses premiers mots). Ordre des blocs dans `PLANS` = ordre de la
voix. Vérifier avec `VIDEO.reperes()` (repère trouvé ou ✗ pour chaque élément) et poser un `v` là où la voix dit autre chose
ou où Whisper écorche le mot (« génie » pour Gini, « conne sud » pour Cône Sud).
**Synthèse directe (choix du propriétaire, octobre 2026 : c'est Claude qui fait la voix)** : texte de la voix versionné dans
`outils/video/<hgg1|hgg2>-chapitreN-voix.txt` (un bloc `[N]` par écran, numéros de `PLANS`, sans balise `<break>`), clé
`ELEVENLABS_API_KEY` dans les secrets de l'environnement cloud (lue seulement par une nouvelle session) ;
`python3 outils/video/voix.py synthese <texte> --dossier <scratchpad>/voix [--ecrans 1-15]` remplace `prepare` : un appel
par écran (un écran dont le texte n'a pas changé n'est pas refait), crédits vérifiés avant, durée prévue de la vidéo à la fin
(viser 30 à 40 min pour un chapitre : sinon raccourcir le texte, jamais accélérer au-delà de 7 %). **Compte ElevenLabs en formule gratuite**
(constaté fin octobre 2026, 10 000 caractères par mois) : l'API refuse « Paul K » (voix de la bibliothèque, erreur 402) ;
le propriétaire a choisi **George** (voix incluse, `--voix-id JBFqnCBsd6RMkjVDRZzb`) tant qu'il ne repasse pas en formule payante. Le texte du chapitre 1 de
2e année (`hgg2-chapitre1-voix.txt`, 116 écrans) suit la numérotation actuelle : pas de `--ignorer` avec lui.

**Impression** : bloc `@media print` en fin de `<style>` (fond blanc, A4 pleine largeur, punaises et scotchs gardés et
jamais coupés grâce à `.pin-wrap`, fiches flottantes ou rangées sous le texte quand elles sont plus hautes que lui, aucun
encadré coupé, blanc seulement en bas de page). Pas de PDF du cours proposé sur la page pour l'instant.

**Contrôles** avant mise en ligne, à 1280 et 390 px (Playwright, `auth.js` vide) : aucune erreur JS, pas de défilement
horizontal, images chargées, titres repérés par le script, mode focus sans colonne vide, onglets de « Mes révisions » qui
s'ouvrent, liens de la frise valides, `grep -c '—'` à 0 dans le texte.

### Style « chapitre 8 » à reproduire dans tous les chapitres d'HGG

Mis au point avec le propriétaire en novembre 2026 sur **HGG 1re année, chapitre 8** (`premiere_annee/hgg/chapitre-8/chapitre-8-hgg.html`),
d'abord sur la toile Design « HGG 1re année · Chapitre 8 » (https://claude.ai/artifact/FKhzADaCRH56qsCgUQPhGn, planches « Cours
complet » et « Mode focus » ; le propriétaire y commente et y fait retoucher, on répond dans le fil), puis mis en ligne. **Demande type :
« Applique le style du chapitre 8 au chapitre N »** (1re année : chapitres 1 à 16 ; 2e année : chapitres 1 à 4). Le chapitre 8 en ligne est
la **référence** : copier ses blocs CSS et ses scripts (repérés ci-dessous) plutôt que les réécrire. Ne **jamais** faire autre chose que ce
qui est demandé (reproche répété du propriétaire) : « supprime » = retirer seulement l'élément désigné ; en cas de doute, revenir
à l'état d'avant. Repartir du `main` le plus récent (le propriétaire édite sur la page). Tout reste sous **le même nom de fichier**.
Marche à suivre par chapitre : corriger le contenu (règles « Contenu » plus haut), appliquer chacun des points ci-dessous, mesurer avec
Playwright (1440 et 390 px, `auth.js` et `editeur.js` remplacés par un script vide), regarder des captures, puis mise en ligne complète
(section 2). Signaler au propriétaire tout fait ajouté de mémoire ou non vérifié, et toute photo de faible définition.

1. **Paragraphes courts** : au plus **4 lignes** (5 si nécessaire, jamais plus) à 1280 px ; une énumération dans un paragraphe devient
   une liste à puces `ul.puces` ; une définition tient en **un seul paragraphe** (`.def`, pas de paragraphes séparés).
2. **Colonne de côté** (`.cote`) : chaque fiche ou photo **illustre** le texte voisin et ne le répète jamais (une fiche qui redit le
   paragraphe, ou qui n'apporte rien, est refusée : la remplacer par un graphique, une frise, une photo ou un exemple nouveau, ou la
   supprimer) ; elle suit **l'ordre du texte** (réordonner les cartes si besoin) et **finit à la même hauteur que le texte**
   (mesurer `bas du dernier bloc du corps − bas du dernier bloc de la colonne` pour chaque `section.sp` : entre −30 et +60 px ; trop
   court : ajouter une fiche ou une photo utile, ou étirer les lignes d'un graphique en barres par un `padding-bottom` sur `.br`, la
   légende restant en bas de la fiche ; trop long : retirer une fiche ou ajouter au texte une phrase vérifiée). Les intertitres `h4.sub`
   commencent à la hauteur de la première fiche (`h4.sub:first-child{margin-top:4px}`). Photos en paysage (voir « Figures »), jamais
   écrasées : une photo trop étroite ou déformée est remplacée.
3. **Fiches de penseurs** (`article.large.portrait`) : **seulement la thèse**, claire et concrète (ce que l'auteur dit, ses notions, au
   plus un exemple), **pas sa vie** ; 2 paragraphes courts, titre = la thèse en une phrase, kicker « Métier · œuvre, date ». Une fiche
   vient **après** le passage où l'auteur est cité (jamais avant). Portrait : photo nette du visage et des épaules, en carré, sous un
   **nouveau nom de fichier** quand on remplace (`portrait-allison-2.webp`).
4. **Feuille « trombone »** : elle sert **uniquement** quand le texte d'une sous-partie **dépasse un peu** la colonne de côté et
   laisserait un vide : on envoie alors la **fin d'un paragraphe** (ou une phrase, une puce) sur toute la largeur, sous la
   sous-partie. **Une feuille trombone fait 3 ou 4 lignes au plus** (une phrase ou un petit paragraphe, jamais autre chose) :
   **jamais une sous-partie entière, jamais plusieurs paragraphes, jamais un intertitre avec son texte, jamais « tout ce qu'on peut »**
   (le propriétaire l'a refusé à plusieurs reprises : « fiche trombone énorme »). Si le texte restant est plus long que 3 ou 4 lignes,
   on **n'utilise pas** de feuille : on rééquilibre autrement (une photo ou une fiche utile de plus dans la colonne, une phrase
   vérifiée de plus ou de moins dans le texte ou dans une fiche, voir point 2). Un `h4.sub` **reste avec son paragraphe** dans la
   colonne (ne jamais le laisser seul en bas du texte devant une feuille) : on fait de la place au-dessus en condensant une ou deux
   phrases sans retirer de fait. **Pas de saut de ligne ajouté** : les phrases d'un même paragraphe restent dans le même
   paragraphe, y compris dans la feuille (ne pas découper ni séparer « Sa théorie inspire… » de la phrase qui précède). Pas de
   trait bleu (`p.fort`) dans une feuille. Balisage : `<section class="sp"><div class="corps suite"><p>…</p></div></section>` placée
   juste après la sous-partie (deux colonnes : `corps suite deux`, à éviter) ; une définition pleine largeur : `<div class="def pleine">`.
   CSS `.corps.suite` et `.def.pleine` en fin de `<style>` du chapitre 8.
5. **Schémas et graphiques** : seuls les schémas qui servent vraiment restent (le propriétaire a refusé trois schémas de principe et
   n'a gardé que celui de la guerre hybride) ; un schéma simple et clair vaut mieux qu'un schéma chargé (celui de Clausewitz : trois
   éléments). Données sourcées et vérifiées (UCDP, SIPRI, Commission européenne…), source et date dans la légende de la fiche.
6. **Photos** : stockées sur le site en WebP, `images/<nom>.webp`, **nom neuf** à chaque remplacement ; légende « Lieu, date : ce que
   montre la photo » (le préfixe « Doc. N · » est posé par le script des renvois) ; une photo fournie par le propriétaire passe avant
   toute photo libre (Wikimedia Commons : vignette `thumb/…/1280px-…`, attendre en cas d'erreur 429 ; agent de lecture web si besoin).
   **Aucun crédit de photo affiché sur la page** (une ligne de crédits en bas du chapitre a été posée puis retirée à la demande du
   propriétaire) : ne pas en ajouter, mais **dire dans la réponse** l'auteur et la licence de chaque photo prise sur Commons
   (CC BY-SA : l'attribution est exigée, le signaler).
7. **Renvois numérotés** (repris du chapitre 2 de 2e année) : chaque enfant direct de `.cote` porte `data-r="N"` (numéro unique dans le
   chapitre, dans l'ordre du document) et le texte porte `<span class="rn r-N"></span>` **à la fin de la phrase ou du bloc que la
   fiche illustre** (une liste : à la fin de l'`li`) ; deux fiches pour un même passage : deux repères. Le script (« Renvois numérotés »
   en fin de page, avant `editeur.js`) numérote **par grande sous-partie** (reprise à 1 à chaque `h3.hgg-section-title`), pose les pastilles
   et l'encadrement au survol ou au clic. Les numéros suivent l'ordre de lecture : si ce n'est pas le cas, **réordonner les cartes de la
   colonne** (pas les repères). Vérifier : autant de `.rn` que de `[data-r]`, aucun repère seul sur sa ligne (envelopper le dernier mot
   et le repère dans un `<span style="white-space:nowrap">`). Modèle de CSS et de script : chapitre 8 (`/* Renvois numérotés`).
8. **Téléphone** (`@media screen and (max-width:860px)`) : **pas de numéros** (pastilles du texte et des cartes, « Doc. N » des légendes
    masqués) et **chaque carte vient juste sous le passage qu'elle illustre**, dans l'ordre du texte, au lieu d'être rangée en bloc
    après la sous-partie : script « Documents sous leur texte » (chapitre 8) qui déplace chaque `[data-r]` de `.cote` vers un
    `div.cote.mob` placé après le bloc portant son repère, et remet tout en place sur grand écran et à l'impression
    (`matchMedia('screen and …')`). À reprendre tel quel avec le CSS qui le précède, juste après le script des renvois.
9. **Mode focus** : pas de bloc « La réponse » (`.fc-these`) dans l'en-tête `.fc-tete` du cours réécrit (le propriétaire l'a fait retirer
    au chapitre 8) ; le reste de la formule ne change pas.
10. **Crédit de l'auteur du cours** (choix du propriétaire, maquettes A et F du 24 novembre 2026) : « Cours de **<Prénom Nom>** » à
    droite de la ligne du haut de la fiche de titre (`<span class="auteur-cours">` dans `.t-etiq .cote-doc`) et « Cours rédigé par
    **<Prénom Nom>** » centré entre les deux boutons de `footer.fin2` (`<span class="f-credit">`, sur téléphone sous les boutons,
    centré). Chapitre 8 : **Tangui Pennec**. **Pour un autre chapitre, demander au propriétaire qui en est l'auteur** (ne jamais
    deviner), puis reprendre le CSS et le balisage du chapitre 8.
11. **Contrôles** avant mise en ligne, en plus de ceux de la section précédente : aucun défilement horizontal à 390 px, aucune erreur JS,
    équilibre de chaque `section.sp` mesuré (point 2), repères `.rn` complets et dans l'ordre (point 7), cartes déplacées sur
    téléphone puis remises sur ordinateur (point 8), images chargées (faire défiler : elles sont en `loading="lazy"`),
    `grep -c '—'` à 0 dans le texte neuf.
12. **Fiches qui redisent le texte** (chapitre 1, décembre 2026) : une fiche de la colonne de côté ou une fiche de penseur qui répète le
    paragraphe est **supprimée ou remplacée** par du neuf (photo, schéma, donnée sourcée), jamais réécrite en un résumé du texte.
    Une fiche de penseur n'est gardée que si elle apporte ce que le texte ne dit pas (un argument, un exemple) : au chapitre 1, 5 sur 6
    ont été supprimées. Elle vient juste après le passage où l'auteur est présenté (couper la sous-partie en deux pour cela, sauf si
    la coupure laisse un grand vide). **Besoin d'images** : ne jamais demander au propriétaire celles qu'on a déjà trouvées ; lui
    dire précisément lesquelles manquent (sous-partie, sujet) et lesquelles sont déjà prises. En attendant, remettre la fiche
    d'origine et la signaler, plutôt que de laisser un vide ou une grande feuille. Légendes honnêtes (nature et date de l'image : photo
    de film, illustration récente…) et dire au propriétaire ce qui n'est pas libre de droits.
13. **Encadrés** : pas d'encadré « post-it » (`.encadre`) ni d'encadré `.def` pour une notion simple : un intertitre `h4.sub` suivi d'un
    paragraphe en phrases reliées au paragraphe précédent (« Ces trois critiques se rejoignent dans… »), pas de style télégraphique.
    Une **citation** se met en encadré `figure.large.coupure` pleine largeur, **à la place où elle était dans le texte** (couper la
    sous-partie en deux si besoin), sur **2 lignes** (`<blockquote style="max-width:none;font-size:1.15rem">`), avec la source en légende
    (« auteur · œuvre, année »), **jamais entre parenthèses dans la citation**. Titres des encadrés `.cp` sur **1 ligne**
    (`#cours.thC .cp h6{font-size:.98rem;white-space:nowrap}`) ; libellés des 4 chiffres de « L'essentiel » sur 2 lignes.
14. **Gras surligné** (`<strong>`) dans **chaque** paragraphe et chaque puce du cours (un mot clé ou un groupe de mots, pas la phrase
    entière), comme au chapitre 9 : contrôler qu'aucun paragraphe n'en est dépourvu (hors définitions et phrases clés `p.fort`).
15. **Phrases ajoutées pour équilibrer** (texte ou fiche) : courtes, vérifiées sur source, **signalées** au propriétaire ; une phrase
    qui ne vient pas du cours d'origine ne se glisse pas sans le dire. Le propriétaire peut demander « ajoute une phrase ici » pour
    faire descendre une fiche : c'est la méthode d'équilibrage préférée, avant toute feuille trombone.
16. **Méthode de la toile** (chapitre 1) : la toile se fabrique à partir de la vraie page par un script (CSS du chapitre 8 recoloré à
    la palette du chapitre, images envoyées en assets, planches « Cours complet » et « Mode focus »), puis le propriétaire commente
    sur la toile (répondre dans le fil, une retouche à la fois, ne rien changer d'autre). Mise en ligne : même script en mode « page »
    (chemins relatifs, scripts « Renvois numérotés » et « Documents sous leur texte » avant `editeur.js`), `EVENTS` de « Mes révisions » à
    revérifier (chaque extrait doit exister dans le texte), `resume-chapitreN.pdf` régénéré, puis section 2. **Fait** : chapitre 1 de
    1re année (1er décembre 2026, Tangui Pennec, palette sépia et cobalt). **Chapitre 2** : toile commencée
    (https://claude.ai/artifact/77DqNZFhRPnrU4dxoq9E4U) puis **arrêtée par le propriétaire** : rien n'est en ligne, repartir de ces règles
    (surtout le point 4) et lui demander quelles images il fournit.
    **Chapitre 4 de 2e année** (Proche et Moyen-Orient, Tangui Pennec) : fait sur la toile
    https://claude.ai/artifact/Y3ZK1TvMYsieK3Ag2ngjXL puis mis en ligne (décembre 2026) ; leçons au point 17.
17. **Leçons du chapitre 4 de 2e année (décembre 2026), valables pour tous les chapitres** :
    - **Rien en ligne pendant le travail sur la toile** : on retouche la toile, commentaire par commentaire, et on ne met le chapitre
      (ou une retouche) en ligne que quand le propriétaire le dit (« mets en ligne »). Ici, la règle de la section 2 (« mettre en ligne
      après chaque modification ») ne s'applique pas : il l'a rappelé (« arrête de mettre en ligne tant que je t'ai pas dit »).
      Enregistrer sur la branche de travail sans PR en attendant.
    - **Proposer avant de faire** quand la demande laisse un choix (un sujet, un film, une image, une forme) : proposer 3 ou 4 options
      précises, recommander la meilleure, **attendre sa validation**, puis seulement rédiger. Ne rien deviner (un titre mal tapé :
      demander, avec les candidats probables).
    - **Aucune fiche ni encadré qui redit le texte** (rappel du point 12, le reproche le plus fréquent) : avant de publier, relire
      chaque carte de la colonne de côté, chaque fiche de penseur et chaque encadré face au paragraphe voisin ; s'il le répète, le
      supprimer ou le remplacer par du neuf (photo, chiffre absent du texte, schéma, citation). Une fiche de chiffres ne reprend
      jamais un chiffre déjà écrit dans le paragraphe à côté.
    - **Pour combler un vide de la colonne** : d'abord ajouter un chiffre neuf et sourcé à une fiche `.stats` existante (un 3e chiffre
      sur toute la largeur : `<div style="grid-column:1/-1">`), une photo ou une fiche utile ; une feuille trombone seulement dans les
      cas du point 4. Remesurer la sous-partie (`bal`) après chaque ajout dans le texte, encadrés compris.
    - **Ne pas faire dire à un auteur ce qu'il n'a pas dit** : un géographe qui **définit** une notion n'a pas pour autant jugé un cas
      (« On parle de nettoyage ethnique ; tel que le définit Stéphane Rosière, il vise un territoire… », et non « Pour Rosière, ces
      violences relèvent du nettoyage ethnique »). Dans une fiche de penseur, ne pas laisser croire qu'une idée vient d'un livre plus
      ancien que celui où elle figure (Filiu : « Rien » vient d'*Un historien à Gaza*, 2025, pas de l'*Histoire de Gaza* de 2012).
    - **« À voir · Cinéma »** : un **simple encadré** `div.film-lien` dans le texte, comme celui de *Valse avec Bachir* (scotch, affiche
      en vignette, une phrase qui dit en quoi le film éclaire le passage), lien vers la fiche cinéma de L'Humanité
      (`humanite/cinema/<slug>.html`, même si elle n'existe pas encore). **Jamais une grande fiche** façon fiche de penseur (refusée
      pour *NAZA*). Placé juste sous le passage concerné.
    - Les chiffres de « L'essentiel » tiennent sur une ligne (`.st b{white-space:nowrap}`), les légendes de photo sur 2 lignes au plus.
    - **Corrigé de dissertation de « Mes révisions »** : un sujet **transversal**, qui mobilise **tout** le chapitre (les trois parties),
      problématisé et original plutôt qu'un intitulé plat (« X, théâtre ou acteur ? » a été jugé trop banal) ; proposer d'abord
      4 sujets avec leur angle, attendre le choix. Faits et chiffres repris du cours seulement. Chapitre 4 de 2e année : « Le Golfe,
      nouveau centre de gravité du Moyen-Orient ? » (objet `ESSAY`, même format que l'ancien : analyse, problématique, `alts`, plan
      en 3 parties de 3 sous-parties, introduction, conclusion).

**Corrigé de dissertation (chapitre 8 seulement, novembre 2026)** : l'onglet « Sujets » de « Mes révisions » ne montre plus que le **« Corrigé détaillé de A à Z »** du sujet « La puissance se mesure-t-elle encore à la force militaire ? » (le propriétaire a fait supprimer, le 29 novembre 2026, l'atelier en 5 étapes, la boîte à outils et les cases à remplir : ne pas les remettre sans demande). Contenu : analyse du sujet, problématique, plan, introduction rédigée, développement rédigé (chapeaux de partie, paragraphes en prose avec connecteurs, transitions fusionnées I vers II puis II vers III, pas de transition vers la conclusion), conclusion ; titres de parties = tous les mots importants du sujet ; à droite de chaque paragraphe « Lire ce paragraphe, geste par geste » (colonne étirée à la hauteur du texte, pas collante, couleurs éteintes par défaut et activables paragraphe par paragraphe) ; en revanche les encadrés violets « Pourquoi ça marche » de l'introduction et de la conclusion se **réduisent à leur texte** (pas étirés : demande du propriétaire) ; boutons « Télécharger le PDF » (téléchargement direct, sans passer par l'impression : `atDownloadPdf` fabrique le PDF avec jsPDF, `vendor/jspdf.umd.min.js`, chargé au clic ; PDF sobre en noir et blanc, police Times 11,5 pt, texte justifié avec alinéa, **sans analyse, plan ni couleur** ; mise en page choisie par le propriétaire : en-tête épuré (« ECG PRÉPA » en petites capitales espacées et centré, sujet en gros sur 2 lignes, « Sujet de dissertation · HGG, chapitre 8 » en italique, petit filet centré ; pas de barre épaisse ni de texte à droite : refusé), titres INTRODUCTION / DÉVELOPPEMENT / CONCLUSION **centrés** (largeur calculée avec l'espacement des lettres, sinon ils paraissent décalés), introduction en **3 alinéas** (accroche ; définition des termes avec le contexte ; problématique et annonce du plan), parties I, II, III en gras, sous-parties A, B, C en italique gras, transitions en paragraphes, signature de fin (« Corrigé rédigé · Chapitre 8, <titre du chapitre> », « ECG-PREPA.FR »), pied de page « ECG Prépa · HGG 1re année · Chapitre 8 » et « n / N » ; en-tête compact pour que la page 1 soit pleine, jamais de ligne seule en haut ou en bas de page, un titre jamais seul en bas de page. Contrôle : télécharger le PDF avec Playwright (`acceptDownloads`), `pdftoppm`, regarder les pages ; `atBlocks()` donne le contenu, `atDownloadPdf()` la mise en page) et « Copier le corrigé ». Données dans le script de la page : `ESSAY`, `AT_SUBS`, `AT_RS`, `AT_PARTS`, `AT_PROBS`, `AT_INTRO_NOTES`, `AT_INTRO_FULL`, `AT_CONCL_FULL` ; code : bloc « Atelier dissertation » et CSS `.at-*`. Pour un autre sujet : remplacer ces constantes. Les autres chapitres gardent l'ancien onglet ; ne pas l'étendre sans demande.

### Figures des chapitres d'HGG (photos, graphiques, schémas)

- Anciens chapitres (avant le gabarit « dossier d'archives ») : système des chapitres 2 de 1re année et 1 de 2e année
  (`<figure class="hgg-fig …">`, CSS « kit figures »). Les règles de photos ci-dessous valent pour les deux gabarits.
- **Photos toujours en paysage**, jamais verticales : source en paysage et cadre `r32`,
  `r43`, `r169` ou `r219` (jamais `r45` ni `r11`).
- Photos **toujours en couleur**, sans effet de grisé ni de transition au survol.
- Photos **stockées sur le site** en WebP dans le dossier `images/` du chapitre,
  1600 px maximum, avec `data-commons="<nom du fichier Commons>"` en secours.
- Téléchargement depuis Wikimedia : passer par les vignettes
  `https://upload.wikimedia.org/wikipedia/commons/thumb/<h0>/<h0h1>/<nom>/1280px-<nom>`
  (h = md5 du nom de fichier avec des `_`), en essayant aussi 960px. Les originaux et
  `Special:FilePath` renvoient souvent l'erreur 429. Espacer les requêtes.
- **Regarder chaque photo** avant de l'utiliser, et écrire la légende d'après ce qu'elle
  montre vraiment.
- Une photo fournie par le propriétaire (par exemple Tuca Vieira pour Paraisópolis)
  passe avant toute photo Commons.
- Graphiques et schémas : SVG en ligne dans `fig-frame fig-schema`, aux couleurs du
  chapitre, avec des données vérifiées et leur source dans la légende.

### Exemplier d'HGG : études de cas en double page

Gabarit « étude de cas, manuel de géographie » validé par le propriétaire (novembre 2026), pour se constituer un
exemplier par grande région (premier : **Moyen-Orient**, chapitre 4 de 2e année ; la planche de la toile sert de brouillon, la page du site est la version publiée). Demande type : « Fais l'étude de cas
sur X » ; le propriétaire envoie ensuite son **schéma cartographique** (PNG 1720 × 1048, titre en haut, carte à gauche,
légende à droite en 3 parties numérotées et colorées), ou demande à Claude de le faire : voir « Schémas cartographiques »
juste après (la capture PNG de `outils/schema-carto/verifier.js` est exactement ce format).

- **Où** : toile Design privée « Exemplier Moyen-Orient », https://claude.ai/artifact/B6gEq1FLwp4nfVnrke8UgF (une planche
  2480 × 1754 px par étude, fichiers `project/<Nom>.dc.html`, `project/canvas.json`). Faites : 01 Bab el-Mandeb
  (`Main.dc.html`), 02 Ormuz, 03 Suez, 04 Jérusalem, 05 Méditerranée orientale (`MedOrientale.dc.html`), toutes avec leur carte. Mis de côté :
  `Renaissance.dc.html` (barrage de la Renaissance, pour un futur chapitre Afrique, sans carte) et `Promethee.dc.html`
  (essai d'exemplier pour L'Humanité, à palette brune ; le propriétaire préfère rester sur l'HGG). Pistes proposées et
  acceptées comme pertinentes : Kurdes, Irak État-mosaïque, Tigre-Euphrate, Golan, Qatar, Liban confessionnel, Iran,
  Sykes-Picot, Printemps arabes, prix du pétrole.
- **Sur le site : une page web interactive par étude** (maquette validée par le propriétaire, décembre 2026 ; plus de PDF).
  **Numérotées dans l'ordre d'apparition dans le cours** (demande du propriétaire, décembre 2026 : une nouvelle étude prend son rang selon la place de son lien dans le chapitre, et on renumérote les autres partout : `span.n` du titre de chaque étude, cartes « Étude de cas NN » de « Pour aller plus loin », liens `a.etude-lien` du chapitre). Ordre actuel : 01 Kurdes, 02 Méditerranée orientale, 03 Ormuz, 04 Bab el-Mandeb, 05 Suez, 06 Jérusalem. Faites : Bab el-Mandeb, `deuxieme_annee/hgg/etudes-de-cas/bab-el-mandeb.html` (modèle des suivantes, une page par étude
  dans ce dossier, images propres dans `images/`, les autres reprises des chapitres et des articles par chemin relatif). Ormuz, `ormuz.html` (décembre 2026 : carte de 13 éléments, flux vers l'Asie et l'Europe en une seule ligne de légende, bases occidentales gardées en partie 2 ; navires bloqués d'après l'OMI, à actualiser), lien `a.etude-lien` après la sous-partie « Le détroit d'Ormuz » du chapitre 4. Suez, `suez.html` (décembre 2026 : carte de 12 éléments, partie 2 « Un moteur de développement pour l'Égypte » en framboise, vérifier les recettes du canal et le nombre de passages, à actualiser), lien `a.etude-lien` après la sous-partie « Le canal de Suez » (`#s2-1h`) du chapitre 4. Jérusalem, `jerusalem.html` (décembre 2026 : carte de 14 éléments reprise du schéma du propriétaire, sans échelle car la vieille ville est agrandie, titre sur 3 lignes pour ne pas laisser de vide sous la problématique), lien `a.etude-lien` après la sous-partie sur Jérusalem (`#s3-3h`) du chapitre 4. Méditerranée orientale, `mediterranee-orientale.html` (décembre 2026 : carte de 12 éléments reprise du schéma du propriétaire, échelle ≈ 1,35 km par pixel ; « Patrie bleue » redessinée d'après la carte turque `mavi-vatan-carte.webp` du chapitre (moitié de la mer Égée, est de la Crète, tout autour de Chypre) ; production égyptienne d'après l'Energy Institute, 68 Md m³ en 2021 et 47,5 en 2024, pas les 71 et 45 de l'exemplier), lien `a.etude-lien` après la feuille trombone qui suit la sous-partie « La Méditerranée orientale, nouvel eldorado gazier ? » (`#s2-1c`) du chapitre 4. Kurdes, `kurdes.html` (décembre 2026 : premier schéma cartographique fait par Claude sans schéma du propriétaire, 13 éléments en 3 parties, aire de peuplement et contour de Sèvres simplifiés, échelle ≈ 1,2 km par pixel ; parties « Un peuple partagé entre quatre États » orange, « Des autonomies gagnées dans la guerre » vert, « Un enjeu pour les puissances » violet ; Doc. 2 en fourchettes d'estimations ; photos Commons parfois bloquées (erreur 429) : la photo DVIDS se télécharge directement sur `d1ldvf68ux039x.cloudfront.net/thumbs/photos/<AAMM>/<id>/2000w_q95.jpg`), lien `a.etude-lien` après la sous-partie « Une très grande diversité de peuples, dont un sans État » (`#s1-2`) du chapitre 4.
  Barre `sn sn-cours sn-hgg`, fil Accueil / HGG / Chapitre 4 / lieu. Ordre : photo du Doc. 1 en bandeau (`.ch-hero-media`,
  lu par `outils/images-partage.py`) avec étiquettes et cartouche de légende ; titre, problématique et fiche d'identité ;
  parties 1, 2, 3 en deux colonnes égales (texte, Doc. 2 à 5, bouton « Voir sur la carte ↓ ») ; **« Le schéma cartographique »** :
  la carte du propriétaire redessinée en SVG, couche par couche, qui **se remplit quand on clique les éléments de la légende**
  (légende complète à droite, rien qui défile ni ne bouge, encadré « Par où commencer ? » qui explique l'élément choisi,
  « Tout afficher », « Recommencer ») ; frise Doc. 7 (6 dates, la plus récente à gauche) ; « Dans une copie » **sobre** : trois
  colonnes de même hauteur, Accroche, Idée-force, Sujets où la placer (pas de piège, de copie annotée ni de chiffres à
  retenir : refusés) ; « Pour aller plus loin » (chapitre + 3 articles du site, kicker sur une ligne) ; **pas de
  bouton retour au chapitre en bas** (retiré à la demande du propriétaire, décembre 2026). Bandeau photo du héros **étiré sur toute la
  largeur** de l'écran (option A choisie par le propriétaire, décembre 2026 : ni bandes blanches ou sombres, ni côtés floutés). Source du schéma : « Situation en <mois année> : le schéma peut évoluer
  avec l'actualité… », **jamais « Schéma réalisé par Gentrit »** (demande du propriétaire). Missions navales réunies en une seule ligne de légende (« Missions navales » : Prosperity Guardian, Aspides, Atalanta, un triangle violet chacune ; demande du propriétaire). **Pas de « schéma simplifié »** à refaire en copie (essayé en étapes puis en légende cliquable, abandonné par le propriétaire). Crédit en ligne grise 11 px sous chaque photo (`.lg .cr`).
  Lien dans le chapitre : `a.etude-lien` (maquette I1 validée par le propriétaire, décembre 2026, toile https://claude.ai/artifact/YMXUHHEKRkG9abdxY9GNop), bande blanche pleine largeur placée juste après la sous-partie (`</section>`), sur les deux colonnes : à gauche « Étude de cas NN », titre, problématique et « Ouvrir l'étude de cas → », à droite la photo du Doc. 1 de l'étude qui s'efface sous le texte (photo au-dessus du texte sur téléphone) ; CSS dans le `<style>` du chapitre 4, rien d'autre que `a`, `img`, `span` (éditeur). Refusés : petit bouton encadré, chemises de couleur, la carte complète en image.
- **Nouvelle étude, procédure** :
  1. Contenu : passage du cours (chapitre 4 de 2e année et chapitres de 1re année liés), articles d'actualité du site,
     puis **recherche web** pour les faits récents ; tout fait écrit de mémoire est **signalé au propriétaire** dans la réponse.
  2. Images : photos du site (`deuxieme_annee/hgg/images/`, chapitres de 1re année, `actualites/*/images/`) ou Wikimedia
     Commons (agent de lecture web pour trouver les noms exacts, puis vignette `thumb/<h0>/<h0h1>/<nom>/1280px-<nom>` ;
     en cas d'erreur 429, attendre une à deux minutes). **Regarder chaque image** et écrire la légende d'après ce qu'elle montre.
     Les envoyer sur la toile comme assets (`Artifact publish` avec `asset: true`), puis `/_blob/<id>` dans la page.
  3. Page : **copier `outils/exemplier/modele.dc.html`** (Méditerranée orientale, référence exacte de toutes les tailles et
     couleurs) ou lire la dernière planche sur la toile, puis tout remplacer, bloc par bloc (gabarit ci-dessous). Pas de
     tiret cadratin, espaces insécables (`&nbsp;`) avant `: ; ! ? %` et dans les guillemets.
  4. Vérifier : `NODE_PATH=$(npm root -g) node outils/exemplier/verifier.js <page.dc.html> <scratchpad>/verif.png`
     (pages à 1754 px exactement, blanc sous les colonnes 0 à 30 px, titre 3 lignes au plus, encadrés sans vide, 0 tiret
     cadratin) et **regarder la capture** (étiquettes de la photo bien placées, rien de caché par la légende). Un vide : ajouter
     une phrase vérifiée ; un débordement : en retirer une.
  5. Ajouter la planche à `canvas.json` (relire le fichier d'abord ; x = 0, y = 1994 × rang, w 2480, h 1754, titre
     « Étude de cas NN · X (double page) ») et publier. Relire la planche sur la toile avant toute retouche : le
     propriétaire modifie et commente directement sur la toile (répondre dans le fil du commentaire).
  6. Quand la carte arrive : la recadrer, `Image.crop((52, 160, 1672, 1000))` sur le PNG 1720 × 1048 (titre et marges retirés,
     1620 × 840), l'envoyer en asset et remplacer le cadre pointillé par `<div style="position: relative"><img …>` + le bloc
     nord-échelle ; titre du Doc. 4 = titre de la carte ; **titres et couleurs des parties 1, 2, 3 = ceux de la légende**.
- **Gabarit de la double page** (2480 × 1754, deux pages de 1240 × 1754 côte à côte, fond `#fbf8f2`, polices Archivo et
  Source Serif 4, bleu nuit `#14315c`, bleu `#1f5fa8`, orange `#e07b2c`, rouge `#c62839`) :
  - **Page de gauche** : photo pleine largeur de 556 px (Doc. 1 : vue satellite ou photo du lieu), étiquettes blanches en
    capitales espacées posées sur l'image (`span.lab`, ombre portée) ; pastille « ↑ Nord » (ou « ← Nord ») en haut à gauche
    **seulement** pour une vue satellite dont l'orientation est sûre, jamais pour une photo prise de biais ; légende du Doc. 1
    dans un cartouche de 520 px collé en bas à droite (ou à gauche si le sujet de la photo y est), crédit de la source
    seulement pour l'image du Doc. 1. Dessous : ligne de titre « NN » orange 44 px | « Étude de cas » / « Chapitre 4 ·
    Géopolitique du Proche et du Moyen-Orient », filet orange ; `h1` 50 px bleu nuit, **3 lignes au plus** ; « Problématique »
    (question en Source Serif 19 px) ; à droite, **fiche d'identité** (`dl.id`, 360 px, 5 lignes : intitulé en capitales bleues,
    valeur avec chiffres en gras, le chiffre d'alerte en rouge). Puis deux colonnes (1,15 fr / 1 fr) : à gauche les parties
    **1** et **2** (pastille numérotée de la couleur de la partie, titre 21 px, **2 paragraphes** chacune en Source Serif 16,5 px,
    renvois « (doc. N) ») ; à droite **Doc. 2** (encadré blanc : graphique en barres, barre empilée, tableau ou texte source cité
    mot pour mot) et **Doc. 3** (photo qui remplit la hauteur, légende dessous). Pied : « ECG Prépa · HGG 2e année · Exemplier
    Moyen-Orient » et numéro de page (01, 02… à la suite d'une étude à l'autre).
  - **Page de droite** : ligne courante « Étude de cas NN · X » / « Le schéma à savoir refaire » ; **Doc. 4** = le schéma
    cartographique du propriétaire (en attendant : cadre pointillé de 555 px « Schéma cartographique à venir »), source
    « Situation en <mois année> : le schéma peut évoluer avec l'actualité » (sans nom d'auteur), **nord et échelle discrets en bas à gauche de la carte**
    (flèche N grise de 9 px et barre de 4 px, « ≈ N km », sans encadré ; échelle calculée sur deux ou trois distances réelles
    entre lieux de la carte, qui doivent concorder ; si la carte grossit un lieu, le dire dans la source). Puis deux colonnes :
    partie **3** et ses **3 encadrés** titrés (étiquette en capitales de couleur, 3 ou 4 lignes de Source Serif 14,5 px, sans
    vide dessous) ; à droite **Doc. 5** (chiffres clés, tableau « qui revendique quoi », graphique) et **Doc. 6** (photo).
    **Doc. 7** : frise de 6 dates sur une ligne, **la plus récente à gauche**, en rouge. Bandeau bleu nuit **« Dans une
    copie »** sur 3 colonnes : Accroche (fait daté, puis question), Idée-force + « Sujets où la placer » (3 sujets, sans
    matière), « Piège à éviter » (encadré rouge, l'erreur et le bon chiffre). Pas d'encadré « Activités » (retiré à la demande
    du propriétaire), pas de ligne « crédit à compléter » sous les photos.
  - **Avant la carte**, les trois parties s'enchaînent par des points de suspension (« Un verrou du commerce mondial… »,
    « … cerné par les guerres », « … qui attire les puissances ») en bleu, orange, violet ; **avec la carte**, elles prennent
    les titres et les couleurs de sa légende.
- **Autre sujet sans carte** : un Doc. 4 « schéma à savoir refaire » fait par Claude dans la toile (schéma fléché, schéma
  d'acteurs, organigramme du pouvoir, graphique commenté, tableau comparatif), avec la même logique en trois niveaux
  (modèle : `Promethee.dc.html`, récit en 4 étapes puis 3 lectures).

### Schémas cartographiques (Doc. 4 des études de cas)

Gabarit validé par le propriétaire (novembre 2026) au terme d'une longue mise au point sur six schémas. Demande type :
« Fais le schéma cartographique de l'étude de cas X » (+ la double page de l'exemplier en PDF ou en capture). C'est le
**Doc. 4 « Le schéma à savoir refaire »** : l'élève doit pouvoir le **refaire à la main en dissertation, en quelques
minutes**. Un schéma, pas une carte.

- **Où** : toile Design privée « Schémas cartographiques du Proche et Moyen-Orient »,
  https://claude.ai/artifact/G3uL61N8sxZmqjv3BdpCfd (une planche `project/<Nom>.dc.html` de 1720 × 1048 par schéma, rangées
  en colonne à x = 3600, w 1720, h 1048, y = rang × 1168). Faits : Bab el-Mandeb (`Troisieme-jet.dc.html`, y 0 ; `Main` et
  `Premier-jet` sont deux brouillons gardés à la demande du propriétaire), Ormuz (y 1420), Suez (y 2588), barrage de la
  Renaissance (y 3756), Jérusalem (y 4924), Méditerranée orientale (`Mediterranee.dc.html`, y 6092). Le suivant : y 7260.
  Relire `project/canvas.json` sur la toile avant d'y ajouter une planche (le propriétaire déplace et commente).
- **Modèle exact** : `outils/schema-carto/modele.dc.html` (Méditerranée orientale). Le copier dans le dossier de travail de la
  toile (scratchpad), garder l'en-tête, la carte et la légende à l'identique (positions, tailles, polices, couleurs), et ne
  remplacer que la géométrie, les étiquettes et les lignes de légende.
- **Procédure** :
  1. Lire l'étude de cas : **titre = titre du Doc. 4** ; **les 3 titres de la légende = les 3 parties de l'étude**, numérotés
     « 1. », « 2. », « 3. », **sans points de suspension** ; couleur de chaque titre = couleur dominante des figurés de sa
     partie (la double page reprend ensuite ces titres et couleurs, étape 6 de l'exemplier). Sans étude de cas, varier la
     logique d'un schéma à l'autre (acteurs, échelles, fonctions), jamais toujours les échelles.
  2. Faits vérifiés par **recherche web** à la date du jour (situation du mois) ; chiffres et dates de l'étude de cas repris
     tels quels ; tout ce qui vient de la mémoire est signalé au propriétaire.
  3. Géométrie : choisir un cadre (longitudes, latitudes), projeter les vrais points avec
     `x = (lon − lon0) × k`, `y = (lat0 − lat) × k / cos(latitude moyenne)` (1000 × 808 px), puis **simplifier chaque côte
     et chaque frontière en 3 à 10 segments droits**. Les positions relatives restent justes : villes et ports sur la
     bonne côte, îles et gisements du bon côté des frontières maritimes, chaque pays côtier garde sa façade maritime, aucun
     nom posé sur un autre pays. Un objet trop petit (vieille ville, détroit) est agrandi, et on le dit au propriétaire.
  4. `NODE_PATH=$(npm root -g) node outils/schema-carto/verifier.js <schema.dc.html> <scratchpad>/<nom>.png` jusqu'à ce que
     tout soit ✅ (planche, place de la carte, titre sur une ligne, légende tenue dans la hauteur de la carte, 9 à 14 figurés,
     un figuré par ligne, encadrés ajustés et centrés, aucun chevauchement, 0 tiret cadratin), puis **regarder la capture**
     (zoomer avec `clip` sur les zones denses) ; écrit aussi `<nom>-x2.png` en double résolution.
  5. Publier (index puis planche, voir les règles de la toile) et décrire au propriétaire ce qui a été fait et vérifié.
     Il commente directement sur la toile : répondre dans le fil, une retouche à la fois.
- **Gabarit** (planche 1720 × 1048, fond `#fbfaf6`, Inter et Space Grotesk) :
  - En-tête : « Chapitre 4 : Géopolitique du Proche et du Moyen-Orient » à (64, 82), 13 px, 600, capitales espacées
    (`.12em`), `#1d5fa6` ; `h1` à (64, 104), Space Grotesk 36/44 px, 700, **une ligne**. Rien d'autre (pas de sous-titre).
  - **Carte** : bloc (64, 176) de 1000 × 808, `overflow: hidden`, contour 1,5 px `#2b2a27`, mer `#d6e7f0`. Un premier SVG
    de fond (mer, terres, zones colorées, côtes 2 px `#5f564a`, frontières 1,5 px `#5f564a` en pointillés `6 4`), puis un
    SVG par famille de figurés (`role="img"` et `aria-label`), puis les symboles et textes en `div` absolues.
  - **Couleurs** : terre neutre `#eee6d6` (pays hors sujet un ton plus gris, `#e4ded2`) ; acteur principal ou puissance
    contestataire orange `#f2b27a` (bord `#c9601c`) ; camp opposé ou alliés vert `#cfe6c3` ; pays d'aval ou dépendant jaune
    `#f4e7a6` ; routes et flux bleu `#1d5fa6` (trait de 8 à 9 px, pointe en `marker`), gaz et gisements bleu nuit `#1b3668` ;
    menaces, attaques, guerre rouge `#c1272d` (étoiles à 4 branches, hachures) ; puissances extérieures et alliances violet
    `#4b3f99` ; oléoducs brun `#6b4f2a` (gros point au départ, nommé, flèche à l'arrivée) ; zone revendiquée : pointillés
    ronds de la couleur de l'acteur sur un aplat léger.
  - **Textes de la carte** : pays en capitales 800, espacées (`.1em` à `.22em`), 12 à 19 px selon la place ; mers en
    italique 600 `#1f5a85`, 13 à 15 px, tournées dans l'axe si la mer est étroite ; étiquettes de lieux en **encadré blanc**
    `rgba(255,255,255,.94)`, coins de 3 px, marge `0 4px`, 11 à 12 px, **texte centré, largeur ajustée au texte** ; l'objet
    du schéma (« Détroit d'Ormuz », « Bab el-Mandeb », « Canal de Suez ») en encadré blanc 13 px 700, marge `2px 6px`,
    posé sur l'eau ou sur l'objet lui-même ; « Vers l'Asie », « Vers Suez et l'Europe » en encadré blanc, 12 px 600, bleu.
  - **Légende** : bloc (1112, 176) de 544 × 808, colonne flex **centrée verticalement** (`justify-content: center`),
    espacement 8 à 9 px ; « Légende » en Space Grotesk 22 px 700 avec un filet de 2 px dessous ; titres de partie 15/20 px
    700 de couleur ; chaque ligne : boîte de 50 × 28 avec **un seul figuré** centré, puis le texte en 14/19 px, 2 lignes
    (3 au plus), qui dit ce que montre le figuré **avec un chiffre ou une date** (les chiffres vont dans la légende).
- **Règles du propriétaire** :
  - Formes géométriques et simples, mais justes ; **10 à 13 figurés**, et retirer ce qui ne sert pas l'argument plutôt
    qu'empiler (flèches secondaires, symboles décoratifs).
  - Tout figuré de la carte est dans la légende et inversement (un lieu important comme la Knesset a son symbole et sa
    ligne) ; jamais deux figurés sur une même ligne de légende.
  - Pas d'encart ni de zoom, pas de bandeau de chiffres, pas de sources ni de sous-titre sur la planche.
  - Vocabulaire : « houthis » (pas « houthistes ») ; pas de tiret cadratin ; espaces insécables avant `: ; ! ? %` et dans
    les guillemets.

### Colles de maths

- Elles vivent à part, dans `deuxieme_annee/maths/colles/`, jamais dans la liste des
  chapitres.
  - `index.html` : grille de cartes (`colle-card`). Une colle pas encore faite =
    carte `a-venir` « Bientôt disponible ».
  - `colleN.html` : page d'une colle, avec 2 PDF dans `colles/pdf/` :
    `colleN-questions-de-cours.pdf` et `colleN-exercices-traites.pdf`.
    Ils doivent être clairs et concis.
    Traiter **uniquement** ce que demande le programme de colle (questions et exercices
    listés), sans exercice, matrice ou question bonus en plus, même si le poly en contient.
    En tête des PDF, sous le titre : seulement le thème de la colle (pas de « — énoncés à
    connaître… » ni « — solutions rédigées… »).
    Matrice de passage (et matrice d'une application linéaire) disposée comme dans le cours,
    sans barres verticales : parenthèses vides, vecteurs de la nouvelle base au-dessus
    (e'_1 ⋯ e'_n), vecteurs de l'ancienne base à droite (e_1 ⋮ e_n).
    Une couleur par colle, jamais deux fois la même ni un autre bleu : 1 vert, 2 bordeaux,
    3 sarcelle, 4 prune, 5 terre cuite, 6 olive, 7 moutarde, 9 framboise `#a0245e`, 11 brun cacao `#6b3f22`, 12 graphite `#474d57` (pas de colle 8 ni de colle 10 sur le site).
    PDF générés par `python3 outils/colles/generer.py <N>` à partir des sources
    `outils/colles/colle<N>/` (`config.json` : thème et couleurs ; `questions.html`, `exercices.html`
    en HTML + KaTeX, `\MatEtiq` pour la matrice de passage). Nouvelle colle : copier le dossier de la
    précédente, puis regarder chaque page du PDF. Sources gardées à partir de la colle 7.
  - Mettre à jour la carte « Colle de la semaine » de `deuxieme_annee/maths/index.html`.
  - **Vidéo d'un exercice de colle** (demande type : « Fais une vidéo courte de l'exercice N de la colle M ») : motion
    design 16:9, 2 à 3 min, sans son, fond sombre à l'accent de la colle, formules KaTeX qui s'écrivent, courbes
    animées, coches de validation, « réflexes à montrer » en fin. Source `outils/video/maths2-colleM-exN.html` (copier
    `maths2-colle7-ex3.html` : moteur autonome dans la page, une `section.scene` par écran, `data-in` / `data-a`) ;
    rendu avec `outils/video/generer.py` (`--controle`, `--images`, puis le MP4 dans le scratchpad). Contenu repris du
    PDF « Exercices traités ». MP4 envoyé au propriétaire, jamais versionné.
    Avec voix off : texte `maths2-colleM-exN-voix.txt` (un bloc `[N]` par scène, symboles écrits pour l'oreille :
    « Gamma de x plus un », « grand A », « E C G Prépa point F R »), `voix.py synthese … --dossier <scratchpad>/voix`
    (ElevenLabs, ou `--piper <voix.onnx>` quand les crédits manquent : voix locale gratuite `fr_FR-tom-medium` de
    rhasspy/piper-voices, choisie en novembre 2026, moins naturelle), puis `generer.py … --voix <dossier>/voix.json` (chaque
    scène dure le temps de sa voix ; un élément `data-v="<mot>"` apparaît quand la voix dit ce mot, d'après `mots.json` ;
    `--controle` signale un repère introuvable) et `voix.py poser`. Fait : colle 7, exercices 3 (5 min), 6 (4 min 30, feuille de route des
    5 axiomes cochée en bas d'écran) et 7 (4 min, vecteur qui tourne pour cos θ, barres E(X)² / E(X²)), voix Piper. Colle 9, exercice 1 (loi exponentielle sans mémoire, `maths2-colle9-ex1.html`, accent framboise, 4 min 30, novembre 2026) : voix « Rémy » (`voix-edge.py`, comme le grand tableau), queue de la densité ramenée en 0 puis remise à l'échelle.
    Whisper écorche souvent les nombres (« 0,89 » pour 0,81) : vérifier la prononciation de Piper avec
    `EspeakPhonemizer().phonemize('fr', …)` de `piper.phonemize_espeak` plutôt qu'avec la transcription.
    Whisper écrit les nombres en chiffres (« zéros » devient « 0 ») : ne jamais prendre un nombre comme mot repère `data-v`.
  - **Vidéo de méthode** (demande type : « Fais une vidéo motion design pour expliquer comment trouver X ») : même moteur
    et même voix Piper, source `outils/video/maths2-<sujet>.html`. Fait : `maths2-rang.html` (rang d'une matrice par le
    pivot de Gauss, 10 écrans, 3 min 40 avec voix, novembre 2026) ; matrices animées `.mat` dont les lignes changent
    quand la voix annonce l'opération (repères `.etape-m`). Fait aussi : `maths2-survie.html` (« La fiche de survie en
    exemples » : les 13 points de la fiche de révision du concours blanc, méthode à gauche et exemple simple à droite,
    22 écrans, 12 min 50 avec voix). Whisper coupe les élisions (« l'exemple », « s'écrit ») et écorche certains mots
    (« triambulaire », « factorial ») : prendre comme repère un mot simple, ou le début d'un mot (`coordonn`).
  - **Vidéo « le grand tableau » d'un chapitre** (novembre 2026, chapitre 3 de 2e année, parties 1 à 3, 27 min ; maquette et tableau
    validés par le propriétaire sur la toile https://claude.ai/artifact/1ADZ77vmbJwVanvWXQgq6A, page « Le grand tableau ») : tout le cours
    et les exercices de la colle, en planches de 2 480 px (une par partie ; exercices de colle en bandes horizontales étape / calcul /
    « Pourquoi »), qu'une caméra parcourt bloc par bloc (projecteur sur le bloc, bande d'explication en bas, lignes de calcul allumées
    au mot dit par la voix, étapes faites cochées). Sources `outils/video/maths2-ch3/` (`tab.py` composants, `p1.py`… planches,
    `plans.py` cibles + bande + texte de la voix, `construire.py` écrit `maths2-ch3-tableau.html` et `-voix.txt`). **Voix « Rémy »**
    (choix du propriétaire : `fr-FR-RemyMultilingualNeural` de Microsoft, gratuite) : `python3 outils/video/voix-edge.py <voix.txt>
    --dossier <scratchpad>/voix` (minutage des mots fourni, pas de Whisper), puis `generer.py … --voix` et `voix.py poser` comme
    d'habitude ; MP4 recompressé (crf 27) avant envoi. Parties 4 et 5 : plus tard, sur demande.

### Index des cours (`cours-ecg.html`)

- Habillage « atlas nocturne » des index de matières, choisi par le propriétaire sur maquette : héros (titre,
  sous-titre de **2 lignes au plus**, dessin au trait à droite : un livre ouvert aux marque-pages des couleurs des
  matières ; **pas de légende de couleurs**), les deux années côte à côte, **sans compteur ni mention sous le nom de
  l'année** (une ligne cliquable par matière, à sa couleur). **Retouche du 14 décembre 2026, maquette A validée** (toile
  https://claude.ai/artifact/XmmQZd4oUTFYB3wm485fWN) : héros resserré ; au-dessus des années, **« Reprendre où j'en étais »**,
  3 cartes (vignette, matière, titre, « Ouvert hier ») des 3 derniers chapitres ouverts (`localStorage` `ecg-cours-reprendre`,
  noté par `auth.js` sur toute page de maths, ESH, HGG, philo des deux années hors index, colles, quotidien et études de cas ;
  seules les pages listées comme `chapter-item` dans l'index de la matière sont gardées ; **les leçons de langues de 1re année et
  les fiches de civilisation comptent aussi** (carte de la fiche `a.cx-carte` lue dans la page du pays : « Anglais · USA · fiche 4 », noms de pays raccourcis par `COURT` pour que
  l'étiquette tienne sur une ligne), ainsi que les grands sujets de l'année (`sujets/`, carte `a.cx-sujet` de l'index : « Anglais · sujet de l'année ») ;
  dernières cartes gardées dans `ecg-cours-reprise-vue` pour s'afficher sans attendre), et sans historique **« Par où commencer ? »** (chapitre 1 d'HGG, d'ESH et de philo
  de 1re année, écrits dans la page) ; en bas, deux cartes identiques côte à côte : **L'Humanité** (`humanite.html`) et
  **Mes flashcards** (nombre de cartes à revoir aujourd'hui, même calcul que la pastille du menu). **Plus de « Derniers
  chapitres »** (jugé inutile une fois tout le programme en ligne) ni de section « Aujourd'hui ».
- **Langues** : une seule ligne par année, sans pastilles de langue ; elle mène à la page « Mes langues »,
  `premiere_annee/langues/index.html` (grammaire) ou `deuxieme_annee/langues/index.html` (civilisation). **Refaites le
  14 décembre 2026 sur la maquette D2 « Mon bureau de langues »** validée par le propriétaire (toile
  https://claude.ai/artifact/7LA1bvKsP4HJ6WAGvaMWqs ; le « tout sur une page », pistes E et F, a été refusé). Code commun :
  `premiere_annee/langues/commun/langues-accueil.js` et `.css` (`<body data-annee="1|2">`), avec `mes-langues.js` et
  `flashcards/synchro.js`. Une grande carte par langue choisie par l'élève (`ECGMesLangues` ; sans choix, les trois et le panneau
  « Quelles langues étudies-tu ? »), les autres en lignes pointillées « voir quand même ». Carte : photo en haut (1re année : le
  texte du jour, `.ci-jour` de l'index de la langue ; 2e année : le **grand sujet de l'année le plus récent**, premier `.cx-sujet`
  de l'index de civilisation, sauf `UNE` en tête du script, à changer quand un sujet plus récent arrive ; la carte en montre la photo et le titre mais **mène à la liste des grands sujets** `index.html#sujets`, pour les trois langues, choix du propriétaire du 19 décembre 2026), « Reprendre ma leçon / ma
  fiche » (sinon « Pour commencer » leçon 01, ou « Commencer ici » : 1re fiche du 1er pays, gratuite), puis 1re année : les 3 leçons
  suivantes ; 2e année : tuiles des pays au drapeau atténué (`.cx-tuile` de l'index) ; enfin deux accès (thème du jour et
  flashcards ; grands sujets `#sujets` et flashcards). En bas : « Au quotidien » (1re) ou « L'actualité de mes langues » (2e).
  **Reprendre** : `auth.js` (fin du fichier) note la dernière `lecon<N>.html` et la dernière fiche `<pays>/<fiche>.html` ouvertes
  dans `localStorage` `ecg-langues-reprendre` (`1-<langue>`, `2-<langue>`) ; la page les recopie dans `D.prefs.reprendre`
  (synchronisé avec le compte) et prend la plus récente. Rien à mettre à jour à la main, sauf `UNE`.
- Rien à y mettre à jour : les scripts lisent le `.ci-compte` et le `.ci-titre` de chaque index de matière (et,
  pour les langues, les leçons de 1re année et le nombre de pays `.ix-pays-tete` de 2e année) et `nouveautes.js`.
  Une nouvelle matière s'ajoute en copiant une ligne `.matiere`, une nouvelle langue en copiant une ligne `.langue`.

### Espace Concours (`concours.html`)

- Carte « 02 Concours » de l'accueil. **But de l'espace** (choix du propriétaire, novembre 2026) : la **méthodologie** des
  épreuves, à l'écrit et à l'oral, et les **annales corrigées guidées** (un vrai sujet repris pas à pas : lire le sujet,
  problématique, plan, copie modèle annotée). Seul l'index existe pour l'instant ; les pages viendront dans `concours/`.
- Habillage : **maquette C « Avril 2027 »** validée par le propriétaire (fond `#f7f6f2`, Inter Tight et DM Sans, bleu
  `#2a5596`, bleu nuit `#0e1524`, bleu ciel `#7c9ec9` de la carte de l'accueil), barre `sn sn-concours`. Ordre : héros
  (compte à rebours et calendrier du mois des écrits), « D'ici là » (inscriptions, écrits Ecricome, écrits BCE, oraux),
  « La méthode, épreuve par épreuve » (6 cartes : maths, HGG, ESH, culture générale, synthèse et résumé, langues ; chacune
  avec un lien vers les cours du site), « Annales corrigées guidées », « Après les écrits, l'oral » (entretien, langues,
  épreuves des écoles), « En attendant, réviser les cours ».
- Compte à rebours, calendrier et frise sont calculés par le script de la page : **changer `DATES` à chaque session**
  (dates 2027 annoncées par la presse prépa, à confirmer sur concours-bce.com et ecricome.org). Pas de durée ni de
  coefficient d'épreuve sur l'index (sources contradictoires) : ils iront dans les pages des épreuves, vérifiés.
- Une méthode ou une annale mise en ligne : sur sa carte, remplacer la pastille `.bientot` « Bientôt en ligne » par un
  lien vers sa page. Ne jamais annoncer un contenu qui n'existe pas.
- Page ouverte sans compte (`DOSSIERS_OUVERTS` de `auth.js`), rubrique `concours` dans `RUBRIQUES_SITE`.

### Index de l'Humanité (`humanite.html`)

- Habillage « cabinet clair » choisi par le propriétaire sur maquette (fond papier, Bricolage Grotesque et
  Newsreader, accent rouge brique) : héros + « Votre parcours », 01 le cours, 02 les auteurs, 03 les œuvres,
  04 entrer par une notion, 05 dernières fiches.
- Rien à y mettre à jour quand une fiche s'ajoute : le script de la page lit les tableaux `OEUVRES` des index
  Littérature, Cinéma, Art et Musique (chiffres du héros, jauges de « Votre parcours », cartes des rubriques), la
  frise de `fiches-auteurs.html` et `nouveautes.js`. Seule reste écrite à la main la carte du cours (nouveau cours).
- **01 et 02 en carrousel** (maquette validée par le propriétaire, novembre 2026). Cours (`#coursCar`) : le cours affiché
  en grande carte (image + panneau noir), les autres en carte étroite (photo, « Cours N », titre) ; flèche ronde blanche à
  droite, clic sur une carte étroite ou glissement du doigt pour défiler ; pas de compteur ni de points. Un cours = un
  `.cours-item` (`article.cours-une` + `button.cours-tuile`) ; un cours pas encore en ligne garde sa grande carte avec la
  pastille « Bientôt en ligne » et « Cours en préparation » à la place des boutons. Mettre en ligne un cours : remplacer
  ces deux éléments par les boutons « Lire le cours → » / « Résumé en PDF ». Ne jamais ajouter de cours inventé.
  Auteurs (`#autCar`, rempli par le script) : 3 fiches entières (portrait en haut, années, nom, thèse) et le début de la
  4e, sans carte réduite ; thèse sur **2 lignes au plus** (au-delà, coupée : l'écrire en 80 caractères environ).
- **Crédit des auteurs d'un cours d'Humanité** (maquettes validées par le propriétaire, décembre 2026, toile https://claude.ai/artifact/XcqgV3wBnDNWybQcfDZ3m2) : **en bas du cours**, `div.credit-cours` juste après `</div><!-- /content -->` : « Cours rédigé par **<Prénom Nom>** et **<Prénom Nom>** », centré sous un filet, sans étiquette « Fin du cours » (retirée) ; **et en haut, au milieu de la ligne du plan** (maquette « F bis » validée) : `span.toc-credit` entre `h2.toc-title` « Plan du cours » et `.toc-actions` (Mode focus, Résumé), « Cours de **…** & **…** », `.toc-tete` en grille à trois colonnes ; sous 1000 px, le crédit passe sous « Plan du cours », avant « Mode focus ». **Rien dans le héros** (ligne sous le chapeau, pastille, titre façon page de titre, initiales : refusés). Noms en gras dans le rouge de la page (`var(--accent)`, demande du propriétaire). CSS `.credit-cours` et `.toc-credit` en fin de `<style>` de `cours1.html`, **hors** du bloc `@media (max-width:720px)` qui précède (il n'était pas refermé : les crédits ne s'appliquaient pas sur ordinateur). Cours 1 : **Geoffroy Lauvau et Bénédicte Berbessou**. Pour un autre cours, demander au propriétaire qui en est l'auteur (ne jamais deviner).
- **Liste des cours** (`humanite/cours-humanite/Cours/cours.html`, lien « Tous les cours → ») : même habillage « cabinet
  clair » (maquette validée, novembre 2026), plus l'atlas nocturne. Héros « Penser l'humanité » (boutons « Commencer par le
  cours 1 → » et « Fiches auteurs », photos des cours en tirages de travers), « 01 · Le programme du cours » (une ligne
  `li.cr-cours` par cours : grand numéro, photo, « Cours N », titre, phrase, boutons ; cours pas encore en ligne :
  `.bientot`, étiquette « Bientôt en ligne » sur la photo, « Cours en préparation », titre en `h3.ci-prochain`), « 02 · Avec le cours » (Fiches auteurs, Les œuvres). Pas de cadre de
  chiffres. Un nouveau cours : copier une ligne, et mettre à jour sa carte dans le carrousel de `humanite.html`.

### Index de la culture générale (`culture-generale.html`)

- Habillage « mosaïque », choisi par le propriétaire sur maquette (octobre 2026), cohérent avec les dossiers bento :
  fond clair `#f3efec`, Bricolage Grotesque, cartes arrondies. En haut, l'en-tête (titre, trois chiffres) et la
  **une** : le dernier dossier en grande carte photo (pastille « Nouveau »), les deux précédents à côté. Dessous,
  recherche, pastilles de thèmes avec compteurs, puis la **grille de tous les dossiers** (3 par ligne au maximum, photos toutes de même taille en 16:10, n°, titre, thème,
  filet à la couleur du dossier), du plus récent au plus ancien. Pas de « tiroirs » par thème.
- Tout vient de `CG_DATA` (lu aussi par `auth.js`, `favoris.js`, `outils/nouveautes.py` et la newsletter) : un
  nouveau dossier s'ajoute **à la fin** de `CG_DATA`, avec ses deux couleurs `g` et `g2` (les `--g` et `--g2` du
  `:root` de sa page), rien d'autre. Les cartes gardent `.actu-card` / `.actu-card-title` (badge Premium, étoile des
  favoris).
- Barre du haut `sn-cg` : **pleine couleur du dossier** (maquette D, `barre-section.css`) ; elle lit `--g` dans le
  `:root` de la page, encre `#1e1610` sur l'index.
- Les dossiers eux-mêmes sont tous au gabarit « bento » : voir « Dossiers de culture générale » juste après.

### Dossiers de culture générale (gabarit « bento »)

Gabarit **« bento »**, choisi par le propriétaire sur maquette (octobre 2026) pour les dossiers
`Culture-Generale/<slug>.html` : cartes arrondies sur une grille de 12 colonnes, **une palette propre à chaque
dossier**. **Les 55 dossiers sont refaits** (octobre 2026, FARC n° 052 et développement durable n° 051 ayant servi de
modèles) : plus aucun n'a l'ancien habillage « archives ». Pour modifier un dossier, partir de sa page actuelle ; pour un
nouveau, copier le plus proche par la forme. Demandes types : « Mets à jour le dossier sur X » (nouvelles données vérifiées par recherche web, mêmes règles de mise en page, `cg-controle.py` jusqu'à 23 ✅), « Fais un dossier de culture générale sur Y » (nouveau dossier). Règle de refonte éventuelle :
**même nom de fichier** (section 1). Palettes (`--g`) déjà prises, à ne pas reprendre : voir
`grep -ho -- '--g:#[0-9a-f]*' Culture-Generale/*.html`. section 1). Demandes types : « Refais le dossier sur X au nouveau gabarit », « Fais un dossier de culture générale
sur Y » (nouveau dossier). **`python3 outils/cg-controle.py Culture-Generale/<slug>.html`** vérifie toutes les
règles ci-dessous (une ligne ✅/❌ par règle, code de sortie 1 s'il reste un ❌, comme `quotidien-controle.py`).
Procédure de A à Z, sans poser de question jusqu'à la mise en ligne :

1. **Données** (nouveau dossier seulement). N° = dernier + 1 (`grep -ho 'Dossier n° [0-9]*' Culture-Generale/*.html
   | sort | tail -1`, dernier connu : 055 Nestlé). Fichier `Culture-Generale/<slug>.html`, image
   `Culture-Generale/images/<slug>.webp` (WebP, 1600 px maximum, **la plus grande photo libre qu'on trouve** : la
   largeur médiane des images actuelles est de 687 px, 46 sur 55 font moins de 800 px), entrée **à la fin** de
   `CG_DATA` dans `culture-generale.html` (`id`, `jour` = dernier + 1, `titre`, `theme`/`domain`, `g`/`g2`, `image`,
   `externalUrl`, `month`, `year`). Une refonte ne touche pas `CG_DATA`.
2. **Page.** Copier `farc.html` (ou `developpement-durable.html`). Le `<head>` garde, dans cet ordre :
   `../auth.js`, `../favoris.js`, charset, viewport, `<title>ECG Prépa — <titre></title>`, `../fonts/fonts.css`, le
   `<style>` du gabarit (ne se complète que pour un nouveau type de bloc, **à la fin**), les balises
   `og:`/`twitter:`/description/canonical, puis `../barre-section.css`. **Refonte** : reprendre ces balises, le
   titre et le texte de l'ancienne page (corrigé et actualisé). **Nouveau dossier** : retirer celles de la copie,
   `outils/images-partage.py` et `outils/referencement.py` les recréent. Barre : `<nav class="sn sn-cg">`
   **sans `sn-dossier`** (le `body` du gabarit n'a pas de marge), fil Accueil / Culture Générale / titre court du
   dossier ; ne pas la restyler.
3. **Palette.** Une par dossier, **jamais deux fois la même** (`grep -ho -- '--g:#[0-9a-f]*' Culture-Generale/*.html`) :
   choisir selon le sujet. Elle est dans `:root` (`--g` principale foncée, `--g2` fond pâle, `--g3` ton moyen, `--y`
   accent clair, `--r` alerte, `--bg` fond de page, `--line` filets, `--ink` encre, `--dim` gris) et dans quelques
   valeurs écrites en dur : remplacer **dans tout le fichier** les valeurs de la copie par celles du nouveau
   dossier (valeurs FARC → exemple du développement durable) : `#7a2a1c` → `#2d6a3e` (`--g`) · `#f6e3dc` →
   `#e3f0e5` (`--g2`) · `#e3b3a5` → `#a9d1b2` (`--g3`) · `#f2c230` → `#e9c64a` (`--y`) · `#b3261e` → `#c0532b`
   (`--r`) · `#5c1d12` → `#1f4a2c` (survol des boutons) · `rgba(122,42,28,.2)` → `rgba(45,106,62,.2)` ·
   `rgba(242,194,48,.22)` → `rgba(233,198,74,.22)` · `#e0782f` → `#8bbf5a` · `#17110e` → `#10201a` (encre) ·
   `#f5f0ea` → `#eef2ea` (fond) · `#e6ddd3` → `#dbe3d6` (filets) · `#33292a` → `#27352b` (texte) · `#6a5a56` →
   `#566358` (gris). Palettes prises : FARC brique `#7a2a1c`, développement durable vert `#2d6a3e`.
4. **Ordre des blocs** (les classes sont dans le `<style>` du gabarit ; tout est dans `<div class="grid">`) :
   - **Titre et photo** : `header.b.title3` (kicker « Dossier n° 0XX · Fiche <type> », boutons Favori et Partager, `h1`
     = titre du dossier, ligne `.meta` « Thème · Thème · 10 min ») et `figure.b.img3.cover` (la photo). **Ni tags, ni
     sous-titre, ni légende sous la photo.** Titre en 7 colonnes, photo en 5, même hauteur.
   - `.ess` « L'essentiel en 30 secondes » (3 points, mots clés en `<strong>`) et `.st` (4 chiffres vérifiés, le 2e en
     `--r`).
   - **4 à 6 sections numérotées** (`.lab` avec `<i>01</i>`), chacune une carte de texte `.txt` en `.c5`/`.c6`/`.c7`,
     **appariée dans sa rangée à une carte visuelle** (7 + 5 ou 6 + 6 colonnes) : mots clés `.gl` (4 définitions
     courtes, nombre pair), schéma `.vis`, chronologie `.tlv`, ou schéma pleine largeur `.sch` / `.camps` / `.duo`.
   - Une **citation en bandeau** `blockquote.b.quote.band` entre deux sections (la plus parlante du dossier, avec sa
     source en capitales dans `<cite>`).
   - Une **chronologie** `.tlv` à côté d'une section : **la plus récente en haut** (`li.cur`, en `--r`).
   - **Analyse** `.analyse` : titre original (jamais « Conclusion »), 2 paragraphes en deux colonnes `.cols2` avec
     lettrine (la première lettre se met seule, `:first-child:first-letter`).
   - **Dans une copie** `.cop` (voir plus bas).
   - **Pour aller plus loin** `.plus.p3` (3 cartes `.carte`) et **Sources** `.src.s4` (3 sources), puis `.fin`
     (« ← Tous les dossiers » et « Partager le dossier »).
5. **Schémas.** Tous pertinents et **variés** (même règle que les articles d'actualité : on part de ce que la section
   doit montrer, jamais d'une forme choisie d'avance), 2 à 4 par dossier, jamais deux de la même forme dans un
   dossier. Formes déjà dans le gabarit : barres comparatives `.bars` (+ `.mini` pour deux chiffres), chaîne d'étapes à
   statuts `.flux`, 5 cases numérotées `.pts5`, arbre `.racine` + `.branches`, frise verticale `.etat`, diagramme de
   Venn en SVG `.venn`, deux cartes en vis-à-vis `.duo`, barre empilée `.pile` + légende `.pleg`, cases `.tuiles`,
   donut `.dn`, trois lectures `.cp`, tableau `.tab`, histogramme vertical `.vbars`, courbe SVG, secteurs `.pie`, trois cartes de couleur `.camps`. Une nouvelle forme s'ajoute à la fin du `<style>` de la page (couleurs par les
   variables). Données sourcées ; une valeur déduite ou approchée est dite sous le schéma (« proportions
   approximatives… »). **Jamais de pastilles de mots isolés sans phrase qui dit ce qu'ils sont** (refusé par le
   propriétaire) : une liste numérotée avec un titre et un sous-titre explicatif.
6. **Contenu.** Faits vérifiés par recherche web (chiffres datés, rien d'inventé). Ce qui ne vient ni du dossier
   d'origine ni d'une recherche (connaissance générale, phrase ajoutée pour égaliser des colonnes, sujets d'une
   copie, sources génériques quand l'ancienne page n'en avait pas) est **signalé au propriétaire dans la réponse**.
   - **Dans une copie** (`.cop`, deux colonnes) : à gauche « Accroche » (`.accroche` : un fait daté et vérifié du
     dossier, puis la question qu'il pose, **4 lignes**) et « Idée-force » (`.idee`) ; à droite « Sujets où la
     placer » (3 sujets, chacun avec **la matière** en pastille : HGG, ESH, philo, Humanité, anglais… **jamais
     « culture générale »**) et `.tip` « Piège à éviter » (l'erreur de fait ou d'interprétation, avec le bon chiffre).
   - **Pour aller plus loin** : 3 cartes **réelles** (autres dossiers de culture générale avec leur vignette
     `images/<slug>.webp`, ou articles d'actualité du site avec leur image), kicker « Dossier n° 0XX » ou « Pays ·
     Mois année » **sur une seule ligne**, jamais de lien de remplissage ni de lien `#`. Pas de carte « Réviser le
     cours » sans chapitre vraiment proche.
   - **Sources** : média ou institution en `<b>`, puis titre et date, 3 sources.
7. **Mise en page, mesurée** (le propriétaire regarde ligne par ligne ; `cg-controle.py` mesure, mais regarder aussi
   des captures Playwright à 1280 et 390 px) :
   - Titre du héros **3 lignes maximum**. Photo **jamais agrandie** : `cover` (qui la fait remplir toute la hauteur
     de la carte, légèrement rognée sur les côtés) seulement si elle fait au moins 480 px de large et 320 px de haut (la règle « aucune image agrandie » de `cg-controle.py` tranche) ; en dessous,
     retirer `cover` : elle reste à sa taille sur le fond flou `.fill`. `alt` qui dit ce que montre la photo.
   - Citation en bandeau : **2 lignes maximum** à 1280 px et plus.
   - **Analyse : les deux colonnes de même hauteur** (ajouter une phrase dans la colonne de gauche ou en retirer une
     à droite). Mesurer avec la **hauteur du paragraphe divisée par son `line-height`** : un comptage par rectangles
     de texte compte la lettrine comme une ligne et se trompe.
   - **Dans une copie** : l'idée-force et le cadre « Piège à éviter » **finissent à la même ligne**, et le cadre rose
     épouse son texte (marge de 23 px, pas de vide dessous) : régler la longueur de l'accroche.
   - **Cartes en rangée** (`.pts5`, `.branches`, `.cp`) : titres **sur une ligne**, descriptions du même nombre
     de lignes (rédiger les textes à longueur égale, la grille partagée `subgrid` aligne le reste ; 5, 3 ou 1 colonne
     selon la largeur).
   - **Pas de grand blanc** : sous le texte d'une carte de récit, 90 px au plus ; si une carte visuelle est plus haute
     que son texte, ajouter au texte une phrase utile (par exemple un paragraphe qui explique le schéma voisin) ou
     un élément pertinent à la carte visuelle, **jamais du remplissage**. Chaque graphique a son petit titre
     (`.lab`) juste au-dessus.
   - Typographie française (espace insécable avant `: ; ! ? »` et après `«`) et **pas de tiret cadratin** (sauf le
     `<title>`). Chronologies et tableaux : le plus récent en premier.
8. **Boutons.** « Favori » branché sur `ECGFav` (objet `ITEM` du script : `id: 'cg:<slug>'`, `titre`, `url`, `image`,
   `theme`, `section: 'cg'`, comme dans `CG_DATA`), visible seulement si l'élève est connecté ; « Partager »
   (`partager(this)` : copie le lien ou ouvre le partage du téléphone). Le script est celui du gabarit : n'adapter que
   `ITEM`. **Pas de sommaire collant, pas de barre de progression** (essayés puis retirés à la demande du
   propriétaire).
9. **Contrôles.** `python3 outils/cg-controle.py Culture-Generale/<slug>.html` (23 règles, à 1920, 1440, 1280, 1000 et
   390 px, `auth.js` remplacé par un script vide) : corriger jusqu'à ce que tout soit ✅. Pièges déjà rencontrés :
   un nettoyage de CSS par `^\.bar` qui supprime aussi `.bars` (comparer les sélecteurs de la page avec ceux du
   gabarit) ; une même classe (`.p3`) donnée à un segment de graphique et à la section « plus loin » ; un
   `style="grid-column:…"` en ligne qui l'emporte sur la media query mobile (utiliser des classes) ; la barre du
   site fait 60 px sur ordinateur et environ 90 px sur téléphone (fil d'Ariane sous la barre).
10. **Mise en ligne** : la séquence de la section 2 (dont le clone « shallow » et les conflits sur fichiers générés).
    `outils/images-partage.py` ne fait rien pour une refonte (l'image de partage des dossiers est un aplat de
    couleur, déjà faite) ; relancer `outils/recherche.py` (l'index change pour ce dossier) et ne pas committer
    `sitemap.xml` d'un clone tronqué.

### Fiches de l'Humanité (cinéma, littérature)

- Mise en page commune (`humanite/cinema/`, `humanite/litterature/`) : bandeau compact, bande
  « En bref » (réalisateur ou auteur, année, genre) avec le plan en pastilles, puis le texte.
  Une nouvelle fiche reprend une fiche existante (`blade-runner.html`, `1984.html`).
- **Affiche / couverture** : `python3 outils/fiche-visuel.py <page> <image>`. Le script crée le
  WebP dans `images/` de la rubrique et ajoute le visuel et le fond flou. **Pas de légende** sous
  l'image. Sans visuel, le bandeau reste en texte seul.
- **Fiches d'art** (`humanite/art/`, copiées de `guernica.html`) : le cadre « À rapprocher » met en parallèle
  **une seule autre œuvre**, de n'importe quel genre (tableau, film, roman, photo…) et pas forcément du site (ex. *Tres de mayo* de Goya pour *Guernica*, *Le Négrier* de
  Turner pour *Le Radeau de la Méduse*) : ressemblances, puis la différence qui éclaire l'œuvre de la fiche.
  Le texte sous le nom de l'auteur dans le bandeau (`.pitch`) fait **3 lignes** à 1280, 1440 et 1920 px, jamais 4.

### Fiches auteurs (Cours Humanité)

- `humanite/cours-humanite/Fiches auteurs/` : index `fiches-auteurs.html`, une **frise des siècles**
  choisie par le propriétaire sur maquette : une ligne `<li class="auteur-card" data-nait data-mort>`
  par auteur, **dans l'ordre des naissances** (auteur vivant : `data-mort=""`), **numérotée dans cet ordre
  chronologique** (01 = le plus ancien), avec sa présentation
  `.fr-detail` (nom complet, époque, thèse en une phrase, œuvre de référence) qui s'ouvre au clic. Le
  script de la page place seul les époques, les années et les barres : ajouter un auteur = copier un `<li>`
  au bon endroit, rien d'autre (les époques d'avant 1450 sont resserrées). Une fiche faite : ajouter
  `dispo`, `data-slug="<slug>"` et les deux couleurs de l'auteur (`style="--accent:…;--accent2:…"`, les mêmes
  que sur le `<body>` de sa fiche) au `<li>`, remplacer `.fr-initiale` par le portrait
  (`<img class="fr-visuel" src="images/<slug>.webp" …>`) et « Fiche à venir » par le lien
  `<a class="fr-bouton" href="<slug>.html">` + durée, comme pour Rousseau, et ajouter
  `data-rubrique="humanite/cours-humanite/fiches auteurs/<slug>.html"` (en minuscules) au `<div class="fr-detail">` : le
  badge « ✦ Premium » de `auth.js` s'y pose. « Lire la fiche → » se place seul **à gauche de la barre** (`placerLire`), sauf
  quand la place manque devant elle (Aristote : « ← Lire la fiche » à droite). **Aucun auteur n'est ouvert à
  l'arrivée sur la page** (pas d'ouverture d'office). Titre « Fiches auteurs » tout en noir. Les numéros sont recalculés par le script ;
  après une insertion, corriger aussi ceux écrits dans la page (`.fr-num`, `N° …` de `.fr-meta`) et le
  « Fiche auteur n° » des fiches déjà faites (`grep -n 'f-num' *.html`). Demande type : « Fais la fiche auteur de Kant ».
- Une fiche = `<slug>.html`, copiée de `rousseau.html` (n° = rang chronologique dans la frise). Gabarit repris de
  l'ancien espace « HGG au quotidien » (supprimé en novembre 2026) mais habillé « sauge et prune », choisi par le propriétaire sur maquette : fond sauge
  pâle sans quadrillage, coins arrondis, numéros de section en
  pastilles, nom de l'auteur dans la couleur de la fiche, **sans italique**. **Chaque auteur a ses deux couleurs**
  (`--accent`, `--accent2` sur `<body>`, jamais déjà prises) : Rousseau prune `#6b2d5c` / olive `#55702f`,
  Hobbes bleu ardoise `#1f4a6e` / ocre `#a35a1f`, Pic de la Mirandole sarcelle `#17645e` / vermillon `#ad3a2c`, La Boétie indigo `#43398a` / ambre `#a8660c`, Montaigne bordeaux `#7d1f2f` / azur `#2a6fb0`, Kant brun `#5e3a1e` / framboise `#b0336b`, Sartre orange brûlé `#b4471a` / anthracite `#363b47`, Arendt bleu canard `#0d5c75` / violet gris `#6b5b95`, Aristote vert olivier `#3d5f45` / or `#b0861a`, Descartes bleu de Delft `#23408f` / vert-de-gris `#2c8572`, Pascal vert sapin `#1e5a3c` / rouge cerise `#b8323f`, Freud aubergine `#55225f` / vert anis `#5f8a12` (kicker « Psychanalyste », `data-type="Psychanalyste"`), Darwin bronze `#6b5418` / turquoise `#1b8a96` (kicker « Naturaliste »), Marx rouge `#a11d1d` / gris fer `#56626b`, Nietzsche bleu nuit `#2b2d52` / violet éclair `#8a3fc9`, Jonas rouille `#8c4a12` / vert feuille `#3f8f3a`, Levinas bleu acier `#4a5d78` / corail `#c4553f`, Beauvoir cramoisi rosé `#96285a` / bleu de Prusse `#2b5f8a`, Foucault gris de plomb `#33414e` / olive dorée `#7a6c0c`, Lévi-Strauss rouge roucou `#8a3a22` / vert amazone `#2e7a4f` (kicker « Ethnologue », `data-type="Ethnologue"`). Garder cet habillage pour toutes les fiches (`auteur.css`,
  `auteur.js` ; fiches lues dans `localStorage` `ecg-humanite-auteurs-lues`). Supprimer de la copie les balises `og:`,
  `twitter:`, `canonical` et réécrire la description.
- **Nouveau gabarit (novembre 2026, maquette validée par le propriétaire, fait pour Rousseau, Hobbes, Montaigne, La Boétie, Pic de la Mirandole, Kant, Sartre, Arendt, Aristote, Descartes, Pascal, Freud, Darwin, Marx, Nietzsche, Jonas, Levinas, Beauvoir, Lévi-Strauss et Foucault)** : `rousseau.html` +
  feuille commune `fiche-auteur.css` (tout le CSS, portée `.pg`, teintes calculées depuis `--accent`/`--accent2`) ;
  les fiches suivantes seront faites sur ce modèle (demande type : « Refais la fiche de X au
  nouveau modèle »). But : la **pensée de l'auteur sur l'humanité**, ses notions, expliquées et **illustrées de schémas**,
  pas sa vie. Ordre : héros (kicker « Fiche auteur n° NN · Philosophe », sans durée ; nom ; « Sa thèse en une phrase » ;
  lien vidéo ; à droite portrait 4:3 + fiche d'identité de 3 lignes : naissance, mort, œuvres clés) ; « L'essentiel en
  30 secondes » (3 cartes fléchées = les 3 idées de l'auteur, une par partie, titres sur 2 lignes, + « Si vous ne retenez
  qu'une phrase ») ; **3 parties**, chacune ouverte par un bandeau (numéro, titre, « L'idée en clair ») ; dans chaque partie,
  des blocs titrés (`.bloc-t`) **toujours introduits par 2 ou 3 phrases** (`p.intro`, même espace de 16 px avant et
  après), notions **par deux** côte à côte (définition simple, citation exacte, « À retenir »), schémas sans tableau
  (comparaison en cartes, fourche, transformation fléchée, escalier, face-à-face avec un adversaire, chaînes problème →
  solution) ; puis « Huit questions du thème » (`<details>`, toutes fermées à l'arrivée, réponse courte visible, intro de 2 lignes) ;
  « Avec et contre » (6 cartes `.f-acteur` de l'ancien modèle : « Ce qu'il défend » / « Face à Rousseau », une phrase
  chacune, longueurs égales) ; « Dans une copie » et « Pour aller plus loin » repris de l'ancien modèle (`.f-copie`,
  `.f-plus`) ; l'accroche part de l'auteur lui-même (une citation, une œuvre), jamais d'un autre exemple. Pas de frise de
  la vie, pas de récapitulatif des notions, pas de durée. **Des schémas propres à chaque auteur** (demande du propriétaire) :
  partir de ce que l'auteur dit, jamais reprendre d'office ceux de Rousseau (Hobbes : machine à désirs `.machine`, trois
  causes `.trio`, preuves du quotidien `.preuves`, frontispice commenté `.front`, bilan du contrat `.bilan`, face-à-face avec
  Aristote ; Montaigne : cercles du moi à l'humain `.cercles`, « je peins le passage » `.passage`, un mot deux sens
  `.deux-sens`, miroir des cannibales `.miroir`, scène de Rouen `.scene`, balance du « Que sais-je ? » `.emb`, deux têtes `.tetes` ; La Boétie : énigme du nombre `.jauge`, un seul contre tous `.uncontre`, deux chiens de Lycurgue `.origine`, appâts de la servitude `.appats`, pyramide des complices `.pyramide`, colosse sans base `.colosse`, crainte ou estime `.liens` ; Pic de la Mirandole : étages du monde `.etages`, fausses raisons barrées `.rayees`, quatre semences `.semences`, échelle de Jacob `.echelle`, confluence des sagesses `.confluence`, affaire des 900 thèses `.affaire` ; Kant : quatre paliers de l'éducation `.paliers`, la tutelle `.tutelle`, l'arbre et la forêt `.foret`, prix ou dignité `.prixdig`, formule de l'humanité mot à mot `.formule`, deux cas `.cas2`, test de l'universalisation `.test`, hétéronomie ou autonomie `.deuxlois` ; Sartre : coupe-papier ou homme `.ordre2`, la somme des actes `.somme`, dilemme de l'élève `.dilemme`, excuses refusées `.excuses`, ondes d'un choix `.ondes`, deux humanismes `.deuxhum`, condition commune `.condition` ; Arendt : monstre attendu ou homme trouvé `.attendu`, rouage ou personne `.rouage`, trois morts dans les camps `.trois-morts`, paradoxe des droits de l'homme `.paradoxe`, vita activa `.vita`, l'éducation entre deux mondes `.relais` ; Aristote : famille, village, cité `.cite3`, voix ou parole `.voixparole`, une brute ou un dieu `.betedieu`, trois âmes `.ames`, juste milieu `.milieu`, la main `.main2`, trois amitiés `.amities`, cercle de la cité `.cercle-cite` ; Descartes : crible du doute `.crible`, chapeaux et manteaux vus de la fenêtre `.fenetre`, l'âme et le corps, pas comme un pilote `.pilote`, l'horloge, l'animal et l'homme `.horloge`, deux épreuves de la parole et de la raison `.deuxtests`, de Descartes à l'IA `.filiation`, arbre de la philosophie `.arbre`, voyageurs égarés `.egares`, deux maîtrises `.maitrises` ; Pascal : le roseau et l'univers `.roseau`, entre deux infinis `.infinis`, ni ange ni bête `.balancier`, le lièvre et la chasse `.chambre`, vérité au deçà des Pyrénées `.pyrenees`, un seul homme qui apprend `.unhomme`, escalier des trois ordres `.ordres`, la machine, l'animal et l'homme `.pascaline`, le pari `.pari` ; Freud : trois blessures `.blessures`, l'antichambre et le gardien `.antichambre`, quatre portes de l'inconscient `.portes`, le moi et ses trois maîtres `.trois-maitres`, le cavalier `.cavalier`, la cure `.cure`, l'échange bonheur contre sécurité `.echange`, l'homme est un loup pour l'homme `.loup`, Éros contre la pulsion de mort `.titans` ; Darwin : la machine de la sélection `.mecanisme`, l'échelle ou l'arbre `.deuxvisions`, les germes de l'humain chez l'animal `.degres`, le corps archive `.vestiges`, le voyage du Beagle `.beagle`, les cercles qui s'élargissent `.elargir`, l'effet réversif `.reversif`, Darwin n'est pas le darwinisme social `.contresens` ; Marx : l'abeille et l'architecte `.architecte`, l'édifice social `.edifice`, quatre dépossessions `.alienations`, le monde à l'envers `.inversion`, la journée de travail `.journee`, une histoire de luttes `.classes`, interpréter ou transformer `.transformer`, Marx et le XXe siècle `.contre-marx` ; Nietzsche : l'insensé à la lanterne `.insense`, deux chemins après la mort de Dieu `.fourche-n`, morale des maîtres et des esclaves `.deuxmorales`, les agneaux et les oiseaux de proie `.agneaux`, la corde au-dessus de l'abîme `.corde`, les trois métamorphoses `.metamorphoses`, dernier homme ou surhumain `.dernier`, la récupération nazie `.recupere` ; Jonas : Prométhée déchaîné `.dechaine`, éthique du prochain et du lointain `.lointain`, Kant et Jonas face à face `.deuximperatifs`, quatre formules de l'impératif `.qformules`, ce qu'on peut risquer `.misesenjeu`, du berceau à l'humanité `.archetype`, prophétie de malheur ou de bonheur `.prophetie`, espérance ou responsabilité `.bloch`, héritage et contresens `.heritage` ; Levinas : regarder ou rencontrer un visage `.deuxregards`, un maître et un pauvre `.commande`, trois scènes du quotidien `.seuil`, totalité ou infini `.totinf`, la guerre qui suspend la morale `.suspens`, Hobbes ou Levinas `.deuxsocietes`, échange ou responsabilité `.asymetrie`, « me voici » `.mevoici`, la dédicace d'Autrement qu'être `.dedicace` ; Beauvoir : le Sujet et l'Autre `.sujetautre`, une réciprocité qui n'a pas eu lieu `.reciproque`, trois destins refusés `.troisdestins`, donner ou risquer la vie `.tuer`, le marché de la dépendance `.complicite`, du travail à la fraternité `.fraternite` ; Foucault : trois âges du savoir `.epoques`, un visage de sable `.sable`, du supplice à l'emploi du temps `.supplice`, le Panoptique `.panoptique`, la prison modèle de la société `.archipel`, le glaive et la vie `.deuxpouvoirs`, d'Aristote à l'homme moderne `.vivant`, pyramide ou réseau `.reseau` ; Lévi-Strauss : où s'arrête l'humanité `.tribu`, le miroir des Grandes Antilles `.antilles`, le voyageur dans le train `.trains`, le joueur seul et la coalition `.roulette`, la charnière entre nature et culture `.charniere`, le bricoleur et l'ingénieur `.bricoleur`, la diversité derrière, autour et devant nous `.diversite`) ; même règle pour la fiche PDF. Une refonte s'assemble avec le corps neuf (héros, essentiel, 3 parties) + les
  8 questions, « Dans une copie » et « Plus loin » de l'ancienne page ; une fiche neuve (Kant) les écrit en entier. L'image de partage
  (`outils/images-partage.py`) lit aussi le portrait du nouveau gabarit (`.idc`).
- **Fiche PDF d'une page** (« infographie », choisie par le propriétaire parmi 4 propositions, novembre 2026) : source
  `outils/fiche-auteur/<slug>.html` (copier `rousseau.html` : en-tête noir avec portrait rond, 1 « Ce qui fait l'homme »
  (tuiles et fourche), 2 schéma à 4 étapes avec pictogrammes et étiquettes de résultat **alignées en bas**, 3 remèdes,
  4 trois citations, puis sujets et pièges ; **pas de pied de page**), PDF avec `python3 outils/fiche-civi/generer.py outils/fiche-auteur/<slug>.html
  "humanite/cours-humanite/Fiches auteurs/fiche-<slug>.pdf"` (doit rester sur une page). Lien sur la fiche : seconde
  pastille `.chip` sous la vidéo dans `.hero-b` (« Fiche à imprimer · PDF, une page »).
- Ancien gabarit (fiches pas encore refaites) : cartouche, 01 L'essentiel, 02 Comprendre (mots au survol), 03
  « <Auteur> et l'humanité », 04 Avec et contre, 05 Dans une copie, 06 Plus loin + sources.
- **Citations vérifiées mot pour mot sur le texte original** (Wikisource), jamais de mémoire. Wikisource refuse souvent les requêtes directes de la session (erreur 429) : passer par l'agent de lecture web. Auteur pas encore dans le domaine public (Sartre) : chercher une copie du texte intégral en ligne et vérifier dessus ; sans texte intégral (Arendt), vérifier sur des travaux universitaires ou des fiches qui citent le passage avec sa page, et le dire au propriétaire. Auteur traduit dont seule la traduction française est protégée (Freud) : vérifier sur l'original allemand (Wikisource allemand, éditions originales numérisées par Internet Archive, téléchargeables avec `curl` depuis `archive.org/download/...`), citer la traduction de Wikisource quand elle existe (Jankélévitch) et sinon traduire soi-même en le signalant (« traduit de l'allemand »). Auteur dont ni l'original ni la traduction ne sont libres (Jonas) : vérifier chaque citation sur au moins un travail universitaire ou un cours en ligne qui la reproduit (mémoires de l'UQAM sur `archipel.uqam.ca`, PDF d'académies), en gardant la traduction de référence (Greisch, Cerf, 1990), et le dire au propriétaire.

### Les langues au quotidien (1re année) : anglais, espagnol, allemand

Un « coin » de pratique par matière, comme les colles de maths de 2e année : pour chaque langue,
`premiere_annee/langues/<langue>/quotidien/`, un texte d'actualité par jour, décortiqué pour
travailler surtout la grammaire de 1re année. Demandes types : « Fais le texte du jour d'anglais »,
« … d'espagnol », « … d'allemand ».

| Langue | Dossier | Édition source (articles, images) | Section de l'article | Leçons |
|---|---|---|---|---|
| Anglais | `premiere_annee/langues/anglais/quotidien/` | `actualites/en/` (`tous-en.html`) | `ap-en-section` | `premiere_annee/langues/anglais/lecon<N>.html` |
| Espagnol | `premiere_annee/langues/espagnol/quotidien/` | `actualites/es/` (`tous-es.html`) | `ap-es-section` | `premiere_annee/langues/espagnol/lecon<N>.html` |
| Allemand | `premiere_annee/langues/allemand/quotidien/` | `actualites/de/` (`tous-de.html`) | `ap-de-section` | `premiere_annee/langues/allemand/lecon<N>.html` (ancres génériques `s1`…`s7`, `formation`, `structures`… : se fier au titre de la section, pas au nom de l'ancre) |

- Code commun : `premiere_annee/langues/commun/quotidien.js` et `quotidien.css` (la langue se lit
  dans l'adresse ; titres des leçons et sens des cartes dans `LANGUES`). Nouvelle langue : l'ajouter à
  `LANGUES` de `quotidien.js` et à `LANGUES` de `outils/flashcards.py`, copier l'index d'une
  langue existante, ajouter le bouton et la carte « Le texte du jour » à l'index de la langue.
- **Page commune et trois langues (13 décembre 2026, maquette « Hub A » validée par le propriétaire, toile
  https://claude.ai/artifact/KoXFVbo3TmnDQMoUSmxhSj)**. `premiere_annee/langues/quotidien/index.html` (« Les langues au quotidien »,
  `commun/quotidien-commun.js` et `.css`) : une colonne par langue (texte du jour, thème du jour, flashcards, lien vers l'espace),
  « Ma régularité » (7 jours, une ligne par langue), « Mes thèmes », « Les derniers jours » ; tout est lu dans les `QUOTIDIEN_JOURS`
  des trois index et dans `flashcards/themes/liste.js` : **rien à écrire à la main**. Liée depuis `premiere_annee/langues/index.html`
  (ligne « Au quotidien ») et par « ← Les langues au quotidien » en haut de chaque espace (`a.q2-retour`). **Mes langues** :
  l'élève choisit ses langues (en général deux) au premier passage (« Quelles langues étudies-tu ? », bouton « Modifier » ensuite) ;
  le choix est gardé avec le compte (`D.prefs.langues`, synchronisé par `flashcards/synchro.js`, sinon `localStorage`
  `ecg-mes-langues`) et les autres langues disparaissent de la page commune et de l'espace commun des thèmes
  (`commun/mes-langues.js`, `ECGMesLangues`). **Une couleur par langue** (choix du propriétaire) : anglais bleu `#6c8cff`,
  espagnol rouge `#ef5a5f` (`#c2333a` pour les fonds), allemand jaune `#e8b931` (texte foncé `#14120a` dessus) ; dans les espaces
  et les pages du jour, `quotidien-2.js` pose `l-<langue>` sur le `<body>` et les variables `--acc`, `--acc2`, `--accl` de
  `quotidien-2.css` font le reste (les 6 couleurs des points de grammaire ne changent pas). **Espagnol et allemand repartis de
  zéro le 13 décembre 2026** (choix du propriétaire) : anciens jours supprimés (avec leurs images de partage et leurs cartes) ; le
  dernier, `jour-2026-10-27.html` (Marche fédérale universitaire en Argentine ; ouverture de l'Oktoberfest), refait au format
  complet (`modele: 2`) et renuméroté **jour 1**, sert de modèle à sa langue. Mêmes règles qu'en anglais pour un nouveau jour
  (`court`, `memo`, schéma, `declic.morceaux`, `passages`, thème différent de la version : `quotidien-controle.py` le vérifie pour
  les trois langues).
- **Anglais : nouvelle formule (décembre 2026, maquettes « Jour A4 » et « Espace » validées par le propriétaire, toile
  https://claude.ai/artifact/ACKH8NwL1yypHdKa16dMFp)**. Code : `premiere_annee/langues/commun/quotidien-2.js` et
  `quotidien-2.css` (chargée après `quotidien.css`, qui garde la barre, les listes de vocabulaire, les cartes de traduction et
  l'ajout aux flashcards). **Étendue à l'espagnol et à l'allemand le 13 décembre 2026** (voir « Page commune et trois langues »
  juste après) : les trois langues sont sur `quotidien-2.js`. **Tous les anciens jours d'anglais ont été supprimés le 13 décembre 2026** à la demande du propriétaire (avec leurs
  images de partage et leurs cartes de flashcards) : seul reste Huawei, renuméroté **jour 1** (`jour-2026-11-29.html`), qui sert
  de **modèle** (`modele: 2` dans les données). Page du jour : héros photo ; 1 « Lire le texte » (repères `[n|…]` surlignés à la
  couleur du point, mots `{…|…}` traduits au survol, et dans la marge **une note de 2 lignes par point** : `court` (« Keep + V-ing »)
  et `memo` (« « continuer à » + verbe »), un clic ouvre le point ; sur téléphone la note passe sous son paragraphe) ;
  2 « Comprendre la grammaire » : **une rangée de 6 onglets, un seul point affiché** (titre, règle, phrase du texte, **schéma**,
  du français à l'anglais morceau par morceau, pas à pas, cas, fautes, à retenir, bouton « Point suivant »), puis « Et aussi dans
  le texte » ; 3 vocabulaire **comme avant** (deux listes, cadre flashcards) ; 4 « Traduire » **comme avant** (onglets Version /
  Thème, phrase, « Votre traduction », « Voir la proposition ») mais la proposition est **expliquée passage par passage** ;
  5 bilan, « J'ai terminé ce jour ». Index de l'espace : en haut le jour en cours (progression, « Commencer », « Reprendre ·
  N min restantes » ou « Relire ») et « Ma régularité » (anneau, série, record), puis la grammaire des textes (leçons les plus
  vues), le thème du jour, les flashcards ; en bas « Les derniers jours » (dès 2 jours), « Tous les jours » (recherche, liste par
  mois, statut) et le calendrier. Tout est calculé par `quotidien-2.js` depuis `window.QUOTIDIEN_JOURS` (bloc
  `<script id="jours">` de l'index) ; seule la carte `<a class="une q2-une" href="jour-<date>.html" data-date="<date>">` est
  écrite à la main (`auth.js` y lit le jour gratuit). L'espace flashcards et le thème du jour seront refaits plus tard.
- Dans les données, les champs `en` désignent toujours **la langue étudiée** (mot, phrase de
  version, traduction du thème), quelle que soit la langue.
- Habillage « noir et gris », choisi par le propriétaire sur maquette (`quotidien.css`, un seul accent
  bleu, pas de marron ni de doré, pas de fond clair) : index = titre + compteurs, grande carte « texte du jour »
  (photo en 3:2, titre, bouton ; **pas de sous-titre ni de liste d'étapes**), liste des jours à gauche, calendrier du mois + série de jours de
  suite + record à droite (`<aside id="cote">`, rempli par `quotidien.js`). **Page du jour refaite le 23 novembre 2026**
  (maquette « mélange », version sombre, validée par le propriétaire ; commune aux trois langues) : héros = photo de l'article
  en plein cadre, assombrie vers le bas, avec « Jour N · date · 30 min », titre et chapeau par-dessus ; puis, sur 1 080 px :
  1 « Lire le texte » (chaque point de grammaire a **sa couleur**, `pc1`…`pc6`, et une pastille numérotée qui ouvre le point),
  2 « Comprendre la grammaire » (onglets aux couleurs des points, un grand panneau par point, voir « Grammaire » plus bas ;
  « Et aussi dans le texte » en grille), 3 vocabulaire (deux listes + cadre « Ajouter ce jour à mes flashcards » ; **plus de
  module « Mémoriser » sur la page**, retiré à la demande du propriétaire : l'espace flashcards s'en charge), 4 traduction
  (énoncé à gauche, réponse à droite), 5 bilan. **Pas de sommaire latéral.** Le héros montre la photo de l'article : champ `image` du bloc
  de données (`../../../../actualites/<code>/images/<fichier>`, la même que la carte `.une`).
  `index.html` : la carte « Le texte du jour » (`.une` : image, « Jour N · <jour> <date> », titre)
  et la grille `jours-grid` (le nouveau jour **en tête**, avec `data-date` ; la carte « Demain »
  et les compteurs « jours terminés » / « mots à revoir » sont ajoutés par `quotidien.js`).
  **Pas de puces ni de texte qui résume la grammaire du jour** (index, cartes, en-tête du jour).
  Pas d'italique dans l'index ; dans la page du jour, les mots étrangers (`<em>`) restent en italique.
- `jour-AAAA-MM-JJ.html` : une page par jour, construite par `quotidien.js` à partir du bloc
  `<script id="donnees">`. **Pas de sommaire** (barre des étapes Lire / Grammaire / …) sous le
  héros. Seul le jour le plus récent (carte `.une` de l'index) est gratuit ; les précédents
  passent Premium automatiquement (voir section 1).
- Le compteur « mots à revoir » de l'index mène au paquet de la langue dans l'**espace flashcards**
  (`flashcards/index.html#<langue>`, voir « Espace flashcards » plus bas) : toutes les cartes de tous
  les jours. `python3 outils/flashcards.py` est à lancer à chaque nouveau jour (voir « Mise en ligne »).

**Procédure d'un nouveau jour**, pour une langue (demande ci-dessus, ou routine automatique tous
les jours à 0 h, heure de Paris, qui fait l'anglais, puis l'espagnol, puis l'allemand), sans poser de question
jusqu'à la mise en ligne :
1. Date = date du jour à Paris : `TZ=Europe/Paris date +%F`. Si `jour-<date>.html` existe déjà
   pour cette langue, passer : rien à faire.
2. Article : le premier de `ACTU_DATA` de l'édition source (tableau ci-dessus) qui n'a pas encore
   servi (`grep -ho 'actualites/<code>/articles/[^"]*' premiere_annee/langues/<langue>/quotidien/jour-*.html`).
   S'il n'y a aucun nouvel article, prendre le plus récent qui n'a pas servi, même plus ancien.
3. Numéro = numéro du dernier jour + 1. Copier la page du dernier jour, réécrire `<title>`, le champ `image` (photo de l’article choisi),
   description, « Jour N » du fil d'Ariane et tout le bloc de données (règles ci-dessous).
   **Supprimer de la copie les balises `og:`, `twitter:` et `canonical`** de la veille : les
   scripts de l'étape 5 les recréent pour la nouvelle page. `<title>` court : son titre doit tenir sur 3 lignes dans l'image de
   partage (« Daily English, jour N : <sujet en 4 à 6 mots> »).
4. `index.html` de la langue : la carte `.une` pointe sur le nouveau jour (lien, image de
   l'article `../../../../actualites/<code>/images/<image>` et un `aria-label` qui décrit ce que la
   photo montre vraiment, « Jour N · <Jour> <date> », titre) ; nouvelle carte en tête de
   `jours-grid`. Carte « Le texte du jour » de `premiere_annee/langues/<langue>/index.html` mise à jour (`a.ci-jour` de la section « Au quotidien » : lien,
   image `../../../actualites/<code>/images/<image>`, « Le texte du jour · Jour N », titre, « <Jour> <date> · lire, comprendre, traduire »).
   **Nouvelle formule (anglais, espagnol, allemand)** : la carte `.une q2-une` (lien, `data-date`, image, `aria-label`, « Le texte du jour · Jour N ·
   <Jour> <date> », titre, chapeau) et une entrée **en tête** de `QUOTIDIEN_JOURS` (`date`, `numero`, `titre`, `image`,
   `lecons` = numéros des leçons des points du jour, dans l'ordre, `mots` = nombre de mots des deux listes) ; pas de `jours-grid`.
5. Scripts de la mise en ligne (étape 0, dont `outils/flashcards.py`), puis
   `python3 outils/quotidien-controle.py premiere_annee/langues/<langue>/quotidien/jour-<date>.html` :
   corriger jusqu'à ce que tout soit ✅.
6. Mise en ligne complète (commit, PR, merge, branche remise sur `main`).
7. **Pas de thème du jour dans la routine** (choix du propriétaire, 28 novembre 2026) : le thème d'anglais se fait seulement
   quand le propriétaire envoie ses phrases (voir « Thème du jour » dans « Espace flashcards »).

Contenu d'un jour (modèle : le jour 1 d'anglais, `premiere_annee/langues/anglais/quotidien/jour-2026-11-29.html` (Huawei), à relire
en entier avant d'écrire la grammaire ; pour l'espagnol et l'allemand, le dernier jour de la langue) :
- **Texte** : l'article choisi à l'étape 2, dans la langue étudiée (section du tableau). Extrait
  de 250 à 350 mots en 4 à 6 paragraphes, légèrement adapté pour qu'il se lise seul. Balises :
  `[n|…]` = repère du point de grammaire n (dans l'ordre du texte ; un même n peut revenir),
  `{mot|traduction}` = aide au vocabulaire (8 à 15 mots).
- **Grammaire** : 5 ou 6 cartes, une par repère, **expliquées pour qu'un élève comprenne tout seul** (demande du propriétaire,
  novembre 2026). Format complet (obligatoire en anglais depuis le jour 30, 23 novembre 2026, qui sert de modèle ; contrôlé par
  `quotidien-controle.py`) : `titre` court (« Le passif et son agent », affiché dans l'onglet), `citation` (forme en `<mark>`),
  `regle` (la règle en une phrase), `blocs` (la phrase du texte en 2 à 5 morceaux `[morceau, rôle]` : « It » / « ce qui subit
  l'action »…), `declic` (`{ de, fr, vers, en, note }` : passage d'une forme à l'autre, du français à la langue étudiée ou de
  la phrase active à la passive, `de`/`vers` = étiquettes, par défaut « En français » / « En anglais », et `note` qui explique
  la différence de logique), `etapes` (3 étapes « pas à pas » pour fabriquer la forme), `cas` (2 à 4 lignes `[forme, exemple,
  traduction]`), `pieges` (2 lignes `[faux, juste, pourquoi]`), `retenir` (une ligne), leçon et ancre (`lecon` + `ancre` =
  `id` d'une `<section>` de `../lecon<N>.html`). Mots étrangers en `<em>` dans les champs en français. Exemples et
  explications vérifiés, aucun piège inventé. Les anciens jours (et l'espagnol, l'allemand, tant que le propriétaire n'a
  pas demandé le format complet pour eux) gardent `rappel` + `piege`, affichés dans le même panneau.
  **Comment bien rédiger chaque partie** (niveau attendu : celui du jour 30, que le propriétaire a validé) :
  - `titre` : le nom du point, court et clair pour un élève (« Whose, le « dont » de possession », « In + durée, un
    « depuis » »), pas la citation du texte.
  - `regle` : **une seule phrase** qui dit quand et comment, avec les mots de l'élève (« Pour dire « le X de Y », l'anglais
    commence par le possesseur Y, ajoute 's, puis nomme ce qu'il possède : Y's X »), sans jargon non expliqué.
  - `blocs` : les mots **mêmes du texte** (on peut raccourcir la fin de la phrase), découpés selon la mécanique du point ; le
    rôle de chaque morceau en 2 à 5 mots (« be au prétérit », « l'agent, facultatif », « le relais, jamais where »).
  - `declic` : choisir la transformation **qui fait comprendre** le point : français → anglais quand l'ordre ou le mot change
    (génitif, « depuis »), phrase active → passive pour le passif, deux phrases → une relative pour whose, phrase neutre →
    phrase clivée pour la mise en relief. `note` = 1 ou 2 phrases sur **la logique** (« Le français part de la chose et finit par
    le possesseur. L'anglais fait l'inverse »), pas une redite de la règle.
  - `etapes` : 3 gestes concrets que l'élève refait seul sur la phrase du texte (repérer, transformer, vérifier), chacun avec le
    résultat partiel (« Place-le en premier et ajoute 's : Russia's »).
  - `cas` : les **variantes à connaître** (singulier / pluriel en -s / pluriel irrégulier ; présent / prétérit / present perfect
    / modal ; since / for / in), chacune avec un exemple court dans le thème du texte et sa traduction.
  - `pieges` : les **vraies fautes d'un francophone** sur ce point (calque, article en trop, mauvaise préposition, mauvais temps),
    la phrase fausse telle qu'un élève l'écrirait, la bonne, et **pourquoi** en une ou deux phrases (« Since se met devant un
    point de départ, jamais devant une durée »). Au moins un des deux pièges porte sur la phrase du texte.
  - `retenir` : la formule à mémoriser, en une ligne (« since + date, for + durée, in + durée après first ou un superlatif »).
  - **Anglais, en plus (nouvelle formule)** : `court` (nom du point en 2 à 4 mots, note de la marge et onglet) et `memo` (la
    formule en quelques mots, 2e ligne de la note) ; `declic.morceaux` = `[[français, anglais], …]` (2 à 4 morceaux qui se
    répondent) ; `schema` = le schéma du point, **choisi pour ce point** : `frise` (repères dans le temps : `points` avec `x` en %,
    `date`, `txt`, `style` plein / creux / auj, `liens` entre points), `colonnes` (deux familles qui s'opposent : `cols` avec
    `titre`, `mots`, `ex`, `fort`), `branches` (une forme française, plusieurs traductions : `source`, `branches`), `barres`
    (comparaison : `lignes` avec `label`, `val`, `fort`/`egal`, `cas`), `intensite` (`lignes`, `conclusion`), `remplace`
    (un mot remplace un autre : `avant`, `nom`, `milieu`, `par`, `cas`), ou `html` libre ; `titre` = ce que montre le schéma, plus
    `note` si besoin. Un nouveau type = une fonction dans `SCHEMAS` de `quotidien-2.js` et son CSS.
  - Tout est vérifié (grammaire de référence, leçon du site) ; rien d'approximatif présenté comme une règle. **Pas d'exercice** (choix du propriétaire : `quotidien.js` n'affiche plus les
  `exercice` des anciens jours, ne pas en écrire). Une carte qui traite deux points renvoie vers deux sections avec
  `liens: [{ lecon, ancre, libelle }, …]`. Puis `aussi` (« Et aussi dans le texte ») : 4 à 8 points courts, **une ligne
  chacune**, groupés par catégorie (`cat` : constructions verbales, noms et articles,
  comparaison, dates et chiffres, liens logiques…), avec l'extrait (`ext`, forme en `<mark>`),
  la règle en une phrase (`regle`), un exemple court (`ex`) et la leçon. Seulement des leçons
  de 1re année, rien d'inventé hors du texte.
- **Chaque renvoi doit tomber juste** : avant de lier une section, vérifier (grep) qu'elle traite
  vraiment le point annoncé. Si aucune leçon ne le traite, ajouter dans la section où il a sa
  place un court encadré `hl-box` (`tip` ou `info`), dans le style de la leçon, puis y lier.
- **Vocabulaire** : 12 à 14 « essentiels » réutilisables dans n'importe quelle copie (verbes de
  presse, connecteurs, tournures), 12 à 18 mots du thème, chacun avec un exemple. **Nombre pair
  dans chaque liste** (affichée sur deux colonnes : pas de case vide). Pas
  d'exercice à trous ; les mots sont révisés dans l'espace flashcards (`outils/flashcards.py`).
- **Traduction** : version de 3 phrases du texte, thème de **3 phrases** construites avec les
  mots du vocabulaire du jour et la grammaire étudiée (**pas d'indice** pour le thème : champ `indice` non affiché),
  chacune avec traduction proposée et 2 ou 3 remarques. **Quand la phrase admet vraiment plusieurs bonnes traductions**
  (autre construction, autre mot aussi juste), ajouter `autres: ["…"]` (1 ou 2 traductions, même langue que la
  proposition), affichées sous « Aussi juste » ; jamais une variante fausse, bancale ou à un mot près.
  **Le thème ne ressemble pas à la version** (règle du propriétaire, décembre 2026 : sinon c'est trop simple) : ni la même
  phrase retournée, ni les mêmes tournures ou le même passage du texte ; d'autres faits, d'autres mots, la même grammaire du jour
  (`quotidien-controle.py` refuse un thème trop proche d'une phrase de version).
  **Anglais (nouvelle formule)** : plus de `notes` ; chaque phrase de version et de thème a `passages` (**2 ou 3**), qui
  expliquent la proposition passage par passage : `src` et `trad` (listes : les morceaux de la phrase de départ et de la
  proposition, repris **mot pour mot**, surlignés de la même couleur et numérotés), `type` (`Temps`, `Construction`, `Mot` ou
  `Faux ami`), `pourquoi` (1 ou 2 phrases claires : pourquoi cette traduction, quel piège évité) et `lien` (`{ point: n }` quand le
  passage applique un point du jour, il prend alors sa couleur ; sinon `{ lecon, ancre }`).
- **Durées** : une par étape dans `DUREES` (`quotidien.js`) ; le total en tête est leur somme
  (30 min, chiffre rond à garder).
- **Chapeau** (`chapo`) : une phrase qui dit le sujet, sans annoncer la grammaire.
- **Bilan** : 4 ou 5 phrases, sans liens vers les leçons (ils sont déjà dans la grammaire).
- Pas de questions de compréhension.
- Vérifier avec `outils/quotidien-controle.py` (aucune erreur JS, listes à jour, renvois valides, et pour l'anglais `court`,
  `memo`, schéma, passages, thème différent de la version…). Typographie française gérée par `quotidien.js` / `quotidien-2.js`
  pour les champs en français.

### Cours de civilisation (langues, 2e année) : gabarit « Manuel »

Les cours de civilisation (`deuxieme_annee/langues/<langue>/<pays>/civi-*.html`) passent un à un du vieux
gabarit sombre (« TEMPLATE UNIVERSEL v1 ») au gabarit clair « Manuel », choisi par le propriétaire. Déjà
faits : Royaume-Uni chapitres 1 (histoire), 2 (système politique), 3 (Brexit), 4 (monarchie), 5 (santé), 6 (Welfare State), 7 (Commonwealth), 8 (Special Relationship), 9 (pauvreté), 10 (immigration), 11 (genre), 12 (multiculturalisme), 13 (City de Londres), 14 (médias) et 15 (logement), Espagne chapitres 1 (histoire), 2
(franquisme), 3 (Transition), 4 (mémoire), 5 (monarchie), 6 (communautés autonomes), 7 (nationalisme catalan), 8 (Pays basque et ETA), 9 (fragmentation politique), 10 (corruption politique), 11 (Vox), 12 (immigration), 13 (Ceuta, Melilla et Maroc) 14 (féminisme et violences de genre), 15 (chômage des jeunes), 16 (crise de 2008), 17 (tourisme et logement), 18 (España vaciada), 19 (sécheresse et climat), 20 (Gibraltar) et 21 (Amérique latine) (novembre 2026 ; images `Espagne/images/histoire-*.webp`, `franquisme-*.webp`, `transition-*.webp`, `memoire-*.webp`, `monarchie-*.webp`, `autonomies-*.webp`, `catalanisme-*.webp`, `eta-*.webp`, `fragmentation-*.webp`, `corruption-*.webp`, `vox-*.webp`, `immigration-*.webp`, `ceuta-*.webp`, `feminisme-*.webp`, `chomage-*.webp`, `crise-*.webp`, `tourisme-*.webp`, `despoblacion-*.webp`, `climat-*.webp`, `gibraltar-*.webp`, `america-*.webp`, fiches `outils/fiche-civi/civi-esp-N.html`, en-tête rouge sombre `#7a1c17`) : s'en inspirer. Demande type :
« Fais le chapitre sur … » + lien de la vidéo.

- **Code commun** : `deuxieme_annee/langues/commun/civilisation.css` et `civilisation.js` (rendu du bloc
  `COURS`, bouton FR / langue étudiée). Ne pas les réécrire pour un chapitre : les compléter si besoin
  (tous les chapitres refaits en profitent). La page d'un chapitre = copie de `civi-uk-2.html` (`<html
  data-langue="anglais|espagnol|allemand">` donne les couleurs, barre avec fil d'Ariane centré, `<div
  id="cours">`, bloc `<script id="donnees">`). La nouvelle page **remplace l'ancienne sous le même nom** et
  garde ses balises `og:`, `twitter:`, description et canonical. Le texte de l'ancien cours sert de base.
- **Vidéo** : chaque chapitre a sa vidéo, donnée par le propriétaire avec la demande. Lien `meta.video`
  dans le héros : adresse courte `https://youtu.be/<id>` (sans `?si=`, `?is=` ni autre paramètre), titre
  exact et chaîne lus avec `curl -s "https://www.youtube.com/oembed?url=https://youtu.be/<id>&format=json"`,
  et la même vidéo **en tête des sources** de « Pour aller plus loin ». Si aucun lien n'est donné, **proposer
  2 ou 3 vidéos** dans la réponse (`python3 outils/chercher-video.py "<mots>"`, chaînes sérieuses : BBC, FT, Bloomberg,
  Reuters, France 24, institutions ; titre et chaîne vérifiés par oEmbed, durée et année indiquées, la plus adaptée
  recommandée en premier) et l'ajouter dès que le propriétaire en choisit une (ou qu'il envoie la sienne).
- **Structure** : héros (label, titre de 2 lignes au plus, sous-titre, lien vidéo, photo `meta.image` avec
  légende, sans source affichée) ; « L'essentiel » + 4 chiffres ; les parties ; le
  lexique (**nombre pair** d'entrées, deux colonnes) ; « Pour aller plus loin » (`plusLoin` : « Sur ECG
  Prépa », 5 ou 6 liens vers d'autres chapitres et des articles d'actualité, et « Sources », avec les
  crédits des photos). **Pas** de chronologie latérale, d'acteurs clés, de débat, de sujets de dissertation,
  d'« À retenir », de sommaire, de barre de recherche dans le lexique ni de fiche de synthèse.
- **Blocs** : `p`, `encadre` (notion clé, analyse), `citation`, `def`, `liste`, `tableau`, `stats`, `tl`,
  `image`, `images` (deux photos côte à côte), `schema` (SVG en ligne ; `compact: true` pour un petit SVG qui se réduit sur téléphone au lieu de défiler, 560 px au plus sur ordinateur), `graphique` (barres empilées),
  `comparaison` (deux barres par ligne, ex. voix et sièges), `periodes` (frise de durées), `echelle`.
  Un `tableau` doit tenir à 390 px sans défilement (la feuille commune réduit les marges des cellules sur téléphone ; sinon raccourcir les cellules).
  **Pas de cases de faits** (`faits` : « Chef de l'État / Financement… ») : les transformer en paragraphe
  explicatif.
- **Mode focus, fiche de cours et « Dans une copie »** (faits en novembre 2026 pour les chapitres 1 à 15 du Royaume-Uni et les chapitres 1 à 21 de l'Espagne ; à reproduire sur les autres chapitres) : trois clés dans le bloc `COURS`.
  `focus` = second cours réécrit en 10 minutes (question, réponse, parties, sous-parties avec chiffre clé, arguments, exemples,
  définitions, conclusions ; FR et langue étudiée ; 10 sous-parties, environ 1 500 mots), affiché à la place du cours complet par
  l'interrupteur « Mode focus » (mémorisé dans `ecg-cours:focus`, au-dessus des chiffres de « L'essentiel »). `ficheCours` = nom du PDF
  de la fiche d'une page (A4, choisie par le propriétaire sur maquette), lien « Fiche de cours (PDF) » à côté de l'interrupteur ;
  source dans `outils/fiche-civi/<chapitre>.html`, PDF avec `python3 outils/fiche-civi/generer.py <source> <pdf>` (doit rester sur une
  page ; en-tête : **photo verticale** du chapitre recadrée en portrait (choix du propriétaire, novembre 2026 : Bayeux, Big Ben, foule du 31 janvier 2020, cortège du couronnement, Bevan en 1948), `object-position` réglé pour garder le sujet ; ne pas remettre d'anneau systématique, un petit graphique n'est qu'une variante occasionnelle). `copie` = « Dans une copie » comme dans les articles d'actualité (accroche qui part d'un fait daté et finit sur une question,
  idée-force, 3 sujets sans matière, piège avec le bon chiffre), visible dans les deux modes. Rendu dans `civilisation.js` / `civilisation.css`.
- **Photos** (6 à 9 par chapitre) : même méthode que les figures d'HGG (Wikimedia Commons, vignettes 1280
  ou 960 px, requêtes espacées, **chaque photo regardée**, légende fidèle à ce qu'elle montre), ou photo d'un
  article du site. Toujours en paysage (recadrer en 3:2 avec PIL si besoin), WebP dans `images/` du pays,
  nommée `<prefixe-du-chapitre>-<sujet>.webp`. Champs : `titre` (court, ex. « La Chambre des lords »),
  `legende`, `alt`, `format` (`droite` ou `gauche`). **Ni crédit ni licence sous la photo** : auteurs et
  licences vont dans « Sources ». Les photos flottent **dans le texte**, qui les entoure puis continue
  dessous ; `avec: 2` centre la photo face aux 2 paragraphes suivants, **seulement** quand ils ont à peu près
  sa hauteur. Les encadrés, schémas et graphiques passent en pleine largeur sous les photos.
- **Aucun blanc** autour d'une photo : mesurer avec Playwright, pour chaque photo flottante, l'écart entre le
  bas de la photo et le bas du texte qui l'entoure avant le bloc suivant (il doit être négatif ou quasi nul),
  et déplacer la photo (avant un autre paragraphe) sinon.
- **Schémas et graphiques** : 2 à 4 par chapitre quand le sujet s'y prête (institutions, étapes, frise de
  mandats ou de dynasties, résultats électoraux…), couleurs `var(--c1)`…`var(--c4)`, données vérifiées et
  source dans la légende, et **toujours un paragraphe qui l'introduit** juste avant.
- **Contenu** : relire tout le texte, corriger les chiffres faux ou datés, **actualiser jusqu'à la date du
  jour** par recherche web (élections, lois, nominations, débats récents) et proposer ces ajouts dans la
  réponse ; rien d'inventé ; version anglaise (ou espagnole, allemande) au même niveau. Liens vers les
  articles du site posés directement sur le texte.
- **Tiret cadratin « — » banni, sans exception** dans ces pages : texte français et étranger, titres,
  encadrés, légendes, lexique, sources et `<title>` (écrire « Le Brexit · Civilisation anglophone »). Le
  vieux cours en contient beaucoup : les remplacer un par un selon le sens (deux-points, virgule,
  parenthèses quand ils vont par paire, nouvelle phrase). Vérifier avant la mise en ligne :
  `grep -c '—' <page>` doit donner 0.
- Contrôles à 1280 et 390 px (aucune erreur JS, pas de défilement horizontal, images chargées, liens
  valides, titre du héros sur 2 lignes au plus), puis mise en ligne complète.

### Fiches express de civilisation (maquette validée, décembre 2026)

Le propriétaire remplace les gros chapitres de civilisation par deux formats légers, pour traiter **beaucoup plus de sujets** :
**A. la fiche express** (une page, 5 minutes, un sujet : cette section) ; **B. la « civi du jour »** (3 minutes, pas encore commencée : maquette
d'abord). **Seuls l'index et les 5 pages pays sont en ligne** (5 décembre 2026, voir « Mise en ligne de la civilisation anglophone » plus bas) ; les fiches elles-mêmes sont encore sur la toile Design « Civi légère : fiche d'une page et civi du jour »
(https://claude.ai/artifact/3YXcfGCugjPF42niUDqk2m, planche modèle `project/Fiche9.dc.html`, fichier `canvas.json`), validée pour le sujet
**États-Unis, fiche 09, « Poverty and inequality »**. Copie du modèle : `outils/civi-express/modele-fiche9.dc.html` (les images y sont des
assets de la toile `/_blob/<id>` : à renvoyer comme assets pour une nouvelle fiche). Demande type : « Fais la fiche express sur X ». Les
faits, chiffres, citations et liens sont **à vérifier chaque fois** (recherche web, source primaire d'abord ; une page lue ou au moins
testée avec `curl` ; jamais un fait de mémoire non signalé : le dire dans la réponse). Mise en ligne seulement après validation du
propriétaire (règle « maquette d'abord », section 1).

- **Planche** : 1 200 px de large, fond `#f6f4ef`, encre `#14213d`, rouge `#b3282d`, bleu `#1f4e96`, vert `#1f6b4a`, titres Fraunces 600 et 700,
  texte Inter ; cartes blanches (bord 1 px `#e4e0d6`, coins 20 px, `margin:24px 48px 0`, `padding:28px 30px`), titre de carte `h2` 24 px.
  Page en **anglais** (traductions en français seulement dans les mots) ; pas de tiret cadratin ; espaces insécables dans le français.
  Générée par un script Python (scratchpad) qui écrit `<x-dc>` + `<script src="./support.js">` + `<helmet>` (Google Fonts) ; contrôle par
  capture Playwright (aucun vide, aucun débordement) ; ajout dans `canvas.json` (x, y, w, h, titre) ; publication avec `publish_files`
  (`mode: "patch"`, `base_version` relu avant chaque envoi). Interactivité **sans script** : cases radio et `label for` (carrousel), cases
  à cocher (boutons des mots).
- **Barre noire** `#0b0b0c` : « ECG Prépa » et « Anglais · Civi express », interrupteur EN / FR. **Pas** de sous-titre français ni de
  rangée « 1 Lire · 2 Mots · 3 Quiz » (retirés).
- **1. Héros** (2 colonnes : texte, puis photo de 380 px) : ligne « United States · Fiche NN · à lire en 5 minutes » et « Mise à jour le
  <date> » à droite ; `h1` 68 px sur 2 lignes ; **présentation générale du sujet** en un paragraphe (17 px, 4 lignes, ce qui divise le
  pays, sans chiffre inventé) ; filet ; **citation** de 33 px (source dessous : auteur, discours ou œuvre, date) ; **photo** portrait (colonne
  de 380 px, haut égal à celui du texte, aucun vide entre intro et citation), légende « lieu, date : ce que montre la photo » et crédit
  « Photo: auteur / agence », photo libre de droits vérifiée (Wikimedia Commons, vignette 960 px), **différente de toutes les photos du
  carrousel**. Fiche 09 : « Migrant Mother » de Dorothea Lange, Nipomo, mars 1936, domaine public.
- **2. « 5 ideas to remember »** dans une carte blanche : carrousel (photo à gauche 1,15 fr, 452 px de haut, légende sur dégradé ; flèches
  rondes blanches ← → ; panneau de droite : « Idea N of 5 », **date repère** à droite (année en Fraunces 54 px, phrase en capitales rouges
  dessous), filet, titre 28 px, paragraphe 17,5 px) et **bande de 5 vignettes** numérotées. **Une photo différente par idée**, réelle et
  légendée honnêtement. Pas de grand chiffre en filigrane.
- **3. « 4 figures »** dans une carte : grille 2 × 2 de cartes `#fafaf7` ; étiquette rouge en capitales, « n / 4 », **grand chiffre** (54 px,
  44 px s'il est long), **comparaison en barres** (rails `#eef1f8`, barres à l'échelle réelle, largeur maximale 74 %, valeur à droite de la
  barre ; deux barres pour comparer, ou dix barres en dégradé pour une évolution), explication de 15 px. **Pas de photo, pas de bloc « Dans ta
  copie »** (refusés).
- **4. « 5 dates »** dans une carte : **colonne verticale**, la plus récente en haut ; chaque date = pastille de couleur sur la ligne, date
  en Fraunces 28 px à gauche, étiquette (« ▲ The state steps in » en vert / « ▼ The state pulls back » en rouge ; à adapter au sujet),
  titre 20 px, texte 15 px. Chaque date dit ce qui s'est passé et pourquoi elle compte.
- **5. « 10 words for your essay »** : 2 colonnes, mot anglais en gras, traduction française en gris, et à droite un **petit rond « ＋ »** discret
  (24 px) qui devient une pastille verte « ✓ » au clic : ajout du mot **un par un** aux flashcards (sur le site : paquet de flashcards du
  compte). Pas de bouton « tout ajouter », pas de quiz.
- **6. « Where it stands now »** : à gauche la **carte de l'article du site** (`Sur ECG Prépa`, pays · mois, `cardTitle` exact du site, **résumé
  de 3 lignes** tiré de l'article, image de l'article, « Lire l'article → » en bas, carte aussi haute que la colonne de droite) ; à
  droite « Sources to cite, each with its link » : **3 faits récents, le plus récent en haut**, chacun avec date, **pastille de l'organisme
  d'une couleur différente** (KFF sarcelle, Census bleu, PBS violet…), phrase de 2 lignes, **lien vers la page réelle** (presse sérieuse ou
  source officielle, testée), et si elle existe une **vidéo** d'une chaîne sérieuse (titre et chaîne vérifiés par oEmbed ; sinon aucun lien
  vidéo, jamais OAN, NTD ni chaîne d'agrégation).
- **Gras surligné** dans **chaque** paragraphe (intro, idées, explications des chiffres, dates, résumé, phrases des sources) : 2 ou 3 groupes de
  mots clés, `.f strong{font-weight:700;color:#14213d;background:linear-gradient(transparent 50%,rgba(179,40,45,.2) 50%)}`.
- **Retirés** à la demande du propriétaire (ne pas remettre sans demande) : « In your essay » (accroche, phrases, sujets, piège), les 3 boutons
  du bas, le bloc « An essay, step by step » (sujet, introduction en trois temps citation / pivot chiffré / problématique et plan, plan en
  trois parties qui renvoie aux éléments de la fiche : **à reprendre plus tard**), tout ce qui est écrit en trop. Principes de ses
  retours : peu de texte, chiffres réels comparés en barres, cartes blanches propres, des images à la place des aplats de couleur, des
  choix proposés à chaque étape et un seul retouché à la fois.
- **Idées écrites « comme un cours », avec des exemples** (maquette K validée par le propriétaire le 12 décembre 2026, toile
  « Civi express : où placer les exemples », https://claude.ai/artifact/KfgZdqfjh9B5vBCk1Yc4Q9 ; faite sur la fiche 18 du
  Royaume-Uni, L'immigration et l'asile, `fiches/asile.py`) : chaque idée du carrousel reçoit un champ `cours` = **deux paragraphes**
  (l'explication, puis les exemples racontés dans la phrase, expliqués pour un élève qui ne les connaît pas : « Stop the boats »,
  « one in, one out », la barge Bibby Stockholm…), exemples en rouge gras `<b class="exm">…</b>` (`.f .exm` de `fiche.py`), gras
  surligné `<strong>` gardé. Diapositive : photo à gauche (0,9 fr), texte à droite (1,1 fr), « Idée N sur 5 », l'année et **sa ligne « repère »** dessous
  (remise à la demande du propriétaire), puis titre et cours ; plus de `texte`. **Hauteur par langue** : `'hauteur_idees'` dans
  `TEXTE['fr']` et `TEXTE['en']` (hauteur minimale, `min-height` : un texte plus long agrandit la diapositive au lieu d'être coupé),
  réglée sur la diapositive la plus longue de la langue, mesurée avec Playwright (bas du dernier paragraphe) ; viser au plus une ligne
  de vide sous les autres, sinon ajouter une phrase vérifiée (« pas de vide », demande du propriétaire). Les boutons radio du carrousel
  sont en `position:fixed` (en `absolute`, le clic sur une vignette ou une flèche faisait remonter la page jusqu'à eux : corrigé pour
  toutes les fiches le 12 décembre 2026). **Les nombres des
  « 4 chiffres » ne se répètent pas dans le cours et les « 5 dates » n'y figurent pas** (dates neuves). Ligne du héros : « à lire en
  10 minutes » / « 10-minute read ». Les autres fiches gardent l'ancien affichage tant qu'elles ne sont pas réécrites : à reprendre
  une à une quand le propriétaire le demande.
- **Exemples et personnes expliqués au survol** (maquette R1 validée le 13 décembre 2026, toile « Civi express : où placer les
  exemples », planche `FicheAsile.dc.html` ; fait pour la fiche 18 du Royaume-Uni, `fiches/asile.py`) : on survole (ou touche) un
  exemple en rouge (`<b class="exm">`) ou un nom en bleu (`<b class="prs" data-p="<clé>">Nom</b>`, petit « i » bleu) et un
  panneau sombre recouvre la photo de la diapositive. **Exemple** : liste `expl` dans chaque idée de `TEXTE[langue]`, une entrée
  par `exm` dans l'ordre (`quand`, `titre`, `visuel`, `recit`, `en`) ; **personne** : dictionnaire `TEXTE[langue]['personnes']`
  (`nom`, `role`, `img` = portrait carré `asile-portrait-<nom>.webp` dans `FICHE['images']`, `visuel`, `recit`, `en`). Le
  `visuel` prend la forme qui va à l'exemple, jamais la même d'office : `('chiffres', [(valeur, libellé, rouge)])`,
  `('liste', titre, [éléments], n° surligné)`, `('frise', [(date, texte, récent)])`, `('duo', (titre, texte), (titre, texte))`,
  `('echange', pays A, pays B, aller, retour)`. Le **récit** (un paragraphe, mots clés en `<b>`) explique l'exemple pour un élève
  qui ne le connaît pas et **ne redit pas le visuel** ; puis « Une phrase pour ta copie » (en anglais dans les deux versions).
  **Refusés** : intertitres « Le contexte / Ce qui s'est passé / Pourquoi c'est important » (« ça fait IA »), « Dans une copie »
  dans le panneau, la pastille « Survole un exemple en rouge » sur la photo, le débat en deux colonnes et le « sujet pas à pas »
  sous la fiche (« inutile »). Chaque panneau doit tenir dans la diapositive : mesurer avec Playwright (`hauteur_idees` par
  langue, relevée si besoin : FR 593, EN 537 pour l'asile). Sur téléphone (`gabarit-fiche.html`, moins de 860 px), le panneau
  monte du bas de l'écran et reste ouvert tant qu'on ne touche pas ailleurs.
  **Étendu à toutes les fiches du Royaume-Uni, par lots de 4** (demande du propriétaire, 13 décembre 2026 : « pas nécessaire 2
  exemples par idée, faut juste que ce soit logique », donc 1 ou 2 exemples par idée). Lot 1 en ligne : Empire (01), révolution
  industrielle (02), Thatcher (03), New Labour (04), un sous-agent par fiche avec les consignes communes, puis relecture et contrôle
  (marges des panneaux, vide sous le texte, 390 px). Portraits `<préfixe>-portrait-<nom>.webp`. Attention : `fiche.py --site` efface
  les balises `og:`/`twitter:` de la page (description et canonical restent) : les remettre depuis `git show HEAD:<page>` ou relancer
  `outils/images-partage.py`. Lot 2 en ligne (13 décembre 2026) : système politique (05), monarchie (06), Lords (07), partis (08) ; une personne déjà présentée dans une fiche voisine (Boris Johnson, Starmer, Farage) peut revenir, mais son récit ne répète pas celui de l'autre fiche. Lot 3 en ligne (14 décembre 2026) : Écosse (09), pays de Galles (10), Irlande du Nord (11), identité anglaise (12) ; une date des « 5 dates » racontée dans le cours est remplacée par une date neuve. Lot 4 en ligne (14 décembre 2026) : Brexit (13), Global Britain (14), Special Relationship (15), Commonwealth (16) ; un même personnage garde un seul portrait d'une fiche à l'autre (Theresa May : `global-portrait-may.webp`). Fiche 17 (mémoire de l'Empire) en ligne seule (14 décembre 2026, à la demande du propriétaire) : exemples Gladstone, tweet du Trésor, Hola, Hanslope Park, Colston, « Rhodes Must Fall », expédition de 1897, loi de 1963, plan de la CARICOM, Apia ; personnes Hague, Colston, Rhodes, Burnham (`memoire-portrait-*.webp`). Lot 5 en ligne (14 décembre 2026) : racisme et multiculturalisme (19 : Notting Hill, Windrush, bus de Bristol, « fleuves de sang », une du Daily Mail, Oldham, « cheval de Troie », Southport ; personnes May, Powell, Doreen Lawrence, Cameron, Starmer), inégalités de genre (20 : loi « du chat et de la souris », Davison, Dagenham, Birmingham, Carrie Gracie, garde d'enfants, Clapham Common, rapport Casey, Astor, listes réservées aux femmes ; personnes Pankhurst, Castle, Phillips, Thatcher, Reeves), droits trans (21 : discours de 1987, irruption au journal de la BBC, April Ashley, arrêt Goodwin, réforme écossaise, Isla Bryson, Keira Bell, bloqueurs de puberté, Forstater, procès de For Women Scotland ; personnes Thatcher, Sturgeon, Cass, Rowling). Un exemple n'apparaît que dans une fiche, y compris dans les « 5 dates » d'une autre (rapport Casey retiré des dates de la fiche 19). Lot 6 en ligne (15 décembre 2026) : classes (22 : rapport Norwood, eleven-plus, circulaire 10/65, « sélection par l'emprunt », Millbank, prêt Plan 5, Great British Class Survey, plafond de classe, Bullingdon Club, TVA sur les écoles privées ; personnes Butler, Crosland, Thatcher, Clegg, Boris Johnson), pauvreté (23 : carte de Booth, pauvreté « primaire », Toynbee Hall, limite des deux enfants, garage de Salisbury, Rashford, « vrai » salaire décent, Sports Direct, plafond de l'Ofgem, « banques chaudes » ; personnes Rowntree, Blair, Rashford, Sunak), Welfare State (24 : Beveridge best-seller, débat de février 1943, workhouses, allocations familiales de 1946, « volets fermés » d'Osborne, taxe sur les chambres, claimant commitment, « Moi, Daniel Blake », « Pathways to Work », fronde des 126 ; personnes Beveridge, Attlee, Osborne, Duncan Smith, Kendall), logement (25 : Becontree, 300 000 logements de Macmillan, « homes for votes », fin du Right to Buy en Écosse et au pays de Galles, Help to Buy, surtaxe des résidences en plus, Lakanal House, loi Awaab, fin de la section 21, villes nouvelles de 2026 ; personnes Lloyd George, Macmillan, Thatcher, Rayner). Thatcher revient dans plusieurs fiches, chaque fois sous l'angle de la fiche. Lot 7 en ligne (15 décembre 2026) : NHS (26 : première patiente de Park Hospital, référendum de la BMA, démission de Bevan, ordonnances gratuites au pays de Galles, « Working for Patients », South London Healthcare, marche du capitaine Tom, hôpitaux Nightingale, grève des internes de 2023, accord de juin 2026 ; personnes Bevan, Thatcher, Blair, Boris Johnson), City (27 : bulle des mers du Sud, café de Lloyd, parquet déserté, Canary Wharf, Libor, Tom Hayes, Amsterdam devant Londres, compensation en euros, crise des fonds LDI, « verrou budgétaire » ; personnes Guillaume III, Thatcher, Gordon Brown, Truss, Reeves), levelling up (28 : Special Areas, Team Valley, « Devo Manc », Towns Fund, vidéo de Tunbridge Wells, plan ferroviaire intégré, « Network North », ministère renommé, « Pride in Place » ; personnes Osborne, Boris Johnson, Gove, Sunak, Burnham). **Toutes les fiches du Royaume-Uni (01 à 28) sont désormais à ce format.**
- **Consignes valables pour TOUTES les fiches express** (propriétaire, 6 décembre 2026 : « ça vaut pour chaque fiche ») : des **idées claires, efficaces, utiles,
  réutilisables facilement dans une copie** (chaque idée = une thèse en titre, qu'on peut recopier comme argument, puis 2 ou 3 phrases courtes) ; **peu de chiffres, seulement
  les pertinents** (un par idée au plus, pas de noms propres inutiles : noms de sénateurs, etc.) ; **jamais « selon Brookings », « d'après Gallup », « (NPR) » dans les idées, les chiffres ni les dates** (« ça ne sert à rien de retenir ça » : les sources ne sont citées que dans « Sources to cite ») ; l'introduction **parle du sujet lui-même** et ne résume pas les 5 idées ;
  idées distinctes (jamais deux qui se recoupent) ; citation d'ouverture exacte, sourcée et datée, **sans guillemets en double ni coupure en deux lignes** ; une photo
  différente par idée, légendée honnêtement ; 3 sources lues et testées, d'organismes différents, libellé du lien sur une ligne sans guillemets ; une couleur de surlignage
  propre à chaque fiche ; version française validée sur la toile **avant** l'anglais, le site et la mise en ligne.
- **À vérifier à la mise en ligne** (fiche 09) : citation de Roosevelt mot pour mot ; légende de la photo de Lange ; carte « Child poverty »
  (le Census donne 13,4 % en 2025 pour la mesure officielle) ; ligne de pauvreté d'environ 27 000 $ pour une famille de trois ; 114 % de KFF
  (même plan, après crédits d'impôt : +58 % en moyenne pour les primes payées).
- **Index « Civilisation anglophone », maquette F validée (5 décembre 2026)** : toile https://claude.ai/artifact/3YXcfGCugjPF42niUDqk2m
  (`IndexF.dc.html`, bureau ; `IndexFm.dc.html`, téléphone 390 px), il a remplacé `deuxieme_annee/langues/anglais/index.html` (même nom de
  fichier, section 1). Fond sombre : titre, phrase et recherche ; **« Les sujets du moment » en carrousel de cartes photo tout au début** (pas de
  filtre, pas de gros chiffres) ; tuile « À la une » (dernière fiche faite) ; tuiles par pays (États-Unis 7 colonnes, Royaume-Uni 5, Canada,
  Australie, Irlande 4 chacune) avec **le vrai drapeau en fond atténué**, nombre de fiches, nom, « Pour commencer » (6 fiches aux États-Unis, 4 au
  Royaume-Uni, 5 ailleurs, alignées pour ne laisser aucun vide) et « Voir les N fiches → ». Ni séparation par thème, ni priorités, ni
  statistiques, **pas d'article devant les titres de l'index** (« Les 250 ans… » reste tel quel). Les anciens chapitres `civi-us-N`,
  `civi-uk-N`, `civi-ca-N` ont été **supprimés** le 5 décembre 2026 (avec leurs PDF, leurs sources `outils/fiche-civi/` et les images non reprises) : aucun lien vers eux.
- **Page d'un pays, maquette Q4 validée (5 décembre 2026)** : `IndexQ4.dc.html` (États-Unis, modèle), `IndexQ4m.dc.html` (téléphone),
  `IndexQ4uk`, `IndexQ4ca`, `IndexQ4au`, `IndexQ4ie` (autres pays). Après plusieurs essais refusés (liste en deux colonnes, affiches, grosse tuile
  de 47 lignes) : barre noire, fil, **bandeau du pays** (drapeau atténué, grand nombre de fiches, nom ; plus de « 3 déblocages Premium ce mois-ci », retiré le 6 décembre 2026 à la demande du propriétaire), **recherche de la
  page pays seulement** (le site a déjà sa recherche globale), **grand bandeau photo de la fiche la plus récemment faite** (« Nouvelle fiche · la
  plus récente », titre, une phrase, « Lire la fiche → » ; pour un pays sans fiche faite : « Commencer ici », première fiche gratuite ; **rien
  d'autre dans le bandeau** : ni tuiles de contenu, ni ligne « 5 idées, 4 chiffres… », refusées), puis **une rangée par thème** (nom du thème, nombre de fiches,
  flèches ← → seulement s'il y a plus de 4 fiches (**pas de « Tout voir »**, retiré à la demande du propriétaire)), **4 cartes visibles par rangée** (moins : elles s'élargissent pour remplir la
  largeur ; téléphone : rangée qui défile, carte suivante qui dépasse). Une carte = panneau sombre `#12151c` : image de 172 px en haut avec pastille
  du numéro à gauche (même pastille « ACTU » pour un sujet du moment), **GRATUITE** (pastille blanche) ou cadenas doré à droite ; dessous le titre et une
  **description d'une phrase courte** (2 lignes au plus ; espace insécable avant `: ? !`), cartes de la rangée de même hauteur, pas de vide entre
  titre et description. **Titres avec article** (« Le New Deal », « Les armes à feu », « L'immigration ») : sur les pages pays seulement.
  Pas de jauge de lecture, pas de « reprendre où tu en es », pas d'état Premium par élève sur la maquette (le vrai site les calculera).
  Pas de « Fiche 1 à 12 » : les rangées suivent les thèmes. Chaque fiche a **sa propre image** (les maquettes en tirent au hasard dans le stock
  de la toile : à remplacer par la vraie photo de chaque fiche) ; seule la fiche Pauvreté et inégalités (photo de Lange) est faite.
- **Retouches du 6 décembre 2026** (validées par le propriétaire sur la toile https://claude.ai/artifact/DF2EicLfrwbyiJQYvoH79M, maquette exacte de
  l'index) : **fond noir uni `#000`** sans halo de couleur, pour les trois langues (plus de halo bleu, rouge ni doré) ; cartes des rangées et des sujets
  noires aussi (`#000`, liseré gris clair) ; le carrousel s'appelle **« Les grands sujets de l'année »** ; plus d'étiquette (« Anniversaire »,
  « Élection »…) sur la photo des cartes de sujets ; « Voir la fiche » en bas à gauche de chaque carte, à la même hauteur. Tout est dans
  `civilisation-express.css` et `outils/civi-express/pages.py` : ne pas remettre ce qui a été retiré. Les fiches elles-mêmes ne disent plus
  « Sujet du moment » (ligne du héros : « États-Unis · à lire en 5 minutes ») : ne pas l'écrire dans une nouvelle fiche.
- **Sujets du moment**, devenus « Les grands sujets de l'année » (maquettes S1 grande scène et S2 défilé centré essayées, le carrousel de F retenu) : fiches d'**actualité**, qui traitent
  **l'événement** (commémorations, mémoire, bilan, enjeux), **jamais le fond historique** qui a déjà sa fiche de pays (la fiche « 25 ans du
  11 septembre » porte sur les 25 ans, pas sur le 11 septembre). Dix sujets, **le plus récent en premier** (liste `SUJETS_EN` de `pages.py`) : les midterms 2026, **« L'IA sous pression »**,
  **Le Canada de Carney face à Trump**, **Burnham et l'Europe**, 25 ans après le 11 septembre, les 250 ans de
  l'indépendance américaine, la guerre en Iran, l'Amérique inabordable, la Coupe du monde (transversal : index seulement). **Les quatre en gras ont été
  ajoutés le 19 décembre 2026 (choix du propriétaire) : cartes seulement, cours à écrire (faits : « L'IA sous pression », « Le Canada de Carney face à Trump » et « Burnham et l'Europe »)** (`data-avenir`, 404 « Ce cours n'est pas encore écrit »).
  « L'IA sous pression » (titre voulu court et avec « IA » ; angle : événements de 2026, **pas** la course, la régulation, l'emploi ni les puces, déjà dans les
  fiches de pays) : 6 chapitres validés : 1 de l'enthousiasme à l'inquiétude (Trump minimise les risques, accord d'autorégulation, « AI Force » et « AI Czar »),
  2 l'IA, arme des cyberattaques (DWP, Woolworths, Australia Post, Bunnings, puces Nvidia devant le Sénat), 3 la guerre cognitive (MI6, centre britannique
  contre la désinformation), 4 les data centers : la révolte (marche en Irlande, « taxe énorme » de Trump), 5 les enfants et la justice (OpenAI et Tumbler Ridge,
  Meta condamné à 25 Md$ au Nouveau-Mexique, Australie moins de 16 ans), 6 qui répond ? (autorégulation américaine, régulateur australien, « Manchester Compact » ;
  limité aux faits de 2026). **Cours écrit le 19 décembre 2026** (`sujets/l-ia-sous-pression.html`, FR / EN, même format que les autres ; hors du plan : les puces Nvidia, déjà
  la carte de la fiche 42 des États-Unis, et le jugement de Meta au Nouveau-Mexique, qui porte sur la vie privée et non sur les enfants, ce que dit le texte). Faits tirés des articles du site
  et de quelques recherches web ; à revérifier : l'issue de l'audience du 17 décembre sur OpenAI (non trouvée, le cours ne conclut rien), la note de la déclaration de Doral
  (« Super Intelligence » par respect pour la présidence, issue d'une recherche), le détail du discours de Blaise Metreweli à Doha (presse, pas le texte officiel), et l'adresse euronews
  des sources (erreur 406 aux robots). Photos : toutes d'articles du site (crédits inconnus). **Ce premier jet a été supprimé le 21 décembre 2026 (« t'as fait mal les choses ») et le cours a été réécrit le 22 décembre 2026 à la demande du propriétaire** : même plan en 6 chapitres, mais écrit comme un cours, pas comme un fil d'actualité (le défaut probable du premier jet : une avalanche de noms propres, de dates et de petits faits, 2 400 mots). Chaque chapitre a 3 sous-parties dont le titre est une idée qu'on peut recopier dans une copie (« L'IA rend l'attaque moins chère », « Qui est responsable d'un chatbot ? », « La riposte pose un dilemme »…), un paragraphe de 60 à 80 mots, un ou deux exemples seulement, très peu de noms (la réaction de l'opposition, les listes de victimes et les dates du jour au jour sont partis) ; les chiffres ne sont que dans les cartes de côté ou dans un seul paragraphe. Faits ajoutés ou précisés lors de la réécriture (articles du site) : Manchester Compact baptisé le 16 novembre et résumé en quatre garde-fous le 30 novembre, Trump refuse un régime mondial à Doral le 15 décembre. À revérifier : même liste que ci-dessus, plus le nom du centre britannique (« National Centre for Information Defence », discours à l'ONU, presse) ; le premier jet reste dans l'historique git (commit `0d6618a`). **« Trump et les contre-pouvoirs » supprimé le 20 décembre 2026** à la demande du propriétaire (« ça sert à rien ») : ne pas le refaire. **« Le Canada de Carney face à Trump » écrit le 20 décembre 2026** (`sujets/le-canada-de-carney-face-a-trump.html`, FR / EN, 6 chapitres : Davos (20 janvier, « rupture, pas transition », « à la table ou au menu »), l'été de la rupture (ACEUM non reconduit le 1er juillet, section 338 le 20 juillet, échec des 21-22 août), dollar pour dollar (contre-tarifs du 8 septembre, interdictions du 29 septembre), diversifier (UE, Chine, Philippines, Inde, « Étoile polaire »), tenir chez soi (Alberta, budget, partielles du 7 décembre), où en est-on (Shenzhen, G20 de Doral le 15 décembre, menace du 1er janvier 2027) ; faits tirés des articles du site, du texte de Davos (Foreign Policy), de CP24 et de NPR). Photos : toutes d'articles du site (crédits inconnus). À revérifier : la base légale écartée (IEEPA) comme raison du recours à la section 338 (rapprochement fait par le cours), l'ouverture de négociations avec le Brésil (presse), les propos de Trump à Davos (presse), la source des 71,7 % et des 600 Md$ (article du site), l'issue de la série de négociations d'avant Noël. **« Burnham et l'Europe » écrit le 20 décembre 2026** (`sujets/burnham-et-l-europe.html`, FR / EN, 6 chapitres : un Premier ministre l'Europe en tête (reset de Starmer, programme de 2024 qui exclut marché unique, union douanière et libre circulation jusqu'en 2029), Liverpool (29-30 septembre, quatre options, « Welcome back » de Macron), les voisins d'abord (Berlin et le traité de Kensington le 8 octobre, ingérence russe de 2016 le 11 octobre, Zelensky le 14 octobre), le 16 novembre « le Brexit n'a pas fonctionné » (4 à 8 % du PIB sans source), Bruxelles le 20 novembre (alimentation, carbone, 100 000 jeunes, frais de scolarité en six mois), où en est-on (Farage « Stay Out », sondage BMG 43 contre 37, « impensable » sans référendum) ; faits tirés des articles du site, de LBC, Brit Brief et The i Paper). Photos : toutes d'articles du site (crédits inconnus). À revérifier : traductions de citations données en français par les articles (« tout est possible », « J'ai eu la réponse claire que oui »), « accord de 2025 » avec la France, GB News (source partisane) pour la campagne commune contre tout rapprochement, 38 000 contre 9 970 livres de frais (Brit Brief), issue des discussions de décembre. **Cours réécrit le 22 décembre 2026 à la demande du propriétaire** (« tu récris psk ct mal fait » pour l'IA, puis « fais sur burnham et l'europe » ; consigne : légendes sans « image du site », et ne pas se limiter aux informations du site : fond historique et juridique, recherche web) : 6 chapitres, 3 sous-parties à titre-thèse chacun (le Brexit dix ans après : accord de commerce, OBR, opinion ; le « reset » de Starmer et la défense (Kensington, SAFE) ; Burnham rouvre le débat (Liverpool, 16 novembre, « Hope for Britain » du 17 décembre) ; quatre options, quatre prix (statu quo, union douanière, marché unique, adhésion) ; Bruxelles, 20 novembre : trois accords ; qui veut quoi). Les photos du fond historique viennent de la fiche Brexit du Royaume-Uni (`../royaume-uni/images/`), la poignée de main de Bruxelles est le héros. Faits vérifiés par recherche : OBR (productivité 4 % plus basse), YouGov du 9 juin 2026 (57 % de tort, 55 % pour rejoindre, 35 % avec euro et Schengen, 59 % pour un lien plus étroit), sommet du 19 mai 2025, échec de SAFE du 28 novembre 2025, Erasmus+ en 2027, discours du 20 novembre (0,5 % du PIB, saumon à 1 400 £), déclaration commune (100 000 jeunes de chaque côté, trois ans, janvier 2030 au plus tard), frais de scolarité (six mois, plafond de 9 790 £), « Hope for Britain ». À revérifier : dates de début des programmes (sources contradictoires : 2028 ou janvier 2030, « par an » non confirmé), conditions d'une adhésion (article 49, ratification, ristourne, euro, Schengen : de mémoire), « une union douanière empêche de signer seul ses accords de commerce » et les trois modèles norvégien, turc et suisse (de mémoire, IfG), position de Badenoch (presse), le chiffre de 9 970 £ cité ailleurs, la source de l'OBR (page qui refuse les robots, donc non mise en lien). Photos : toutes d'articles du site ou de la fiche Brexit (crédits inconnus, sauf Andrew Davidson, CC BY-SA 4.0). **« Le Canada de Carney face à Trump » réécrit le 22 décembre 2026** (`sujets/le-canada-de-carney-face-a-trump.html`, FR / EN, même méthode que Burnham : fond historique et recherche web au-delà des articles du site, titres de sous-parties en thèses, légendes sans « image du site ») : 6 chapitres de 3 sous-parties (un voisin devenu un risque : dépendance, accords successifs, 2025 ; Davos du 20 janvier 2026 : rupture, puissances moyennes, réponse de Trump et de Carney ; l'ACEUM qui s'effrite : non-renouvellement du 1er juillet, arrêt de la Cour suprême du 20 février, section 338 et interdictions ; diversifier : UE, Asie et Inde, « Étoile polaire » ; tenir chez soi : élections de 2025, référendum d'Alberta, coût climatique et partielles ; où en est-on : Shenzhen, Doral, automobile, trois issues). Vérifié par recherche : part des exportations vers les États-Unis 75,9 % en 2024 et 71,7 % en 2025 (Statistique Canada, 19 février 2026), ACEUM non renouvelé le 1er juillet 2026 (examen annuel, terme 2036), arrêt Learning Resources v. Trump du 20 février 2026 (IEEPA, 6 voix contre 3 ; remplacement par la section 122, droits sectoriels de la section 232 non touchés), discours de Davos (texte de Foreign Policy), réplique de Trump (« Canada lives because of the United States ») et de Carney (« Canada thrives because we are Canadian »), point du G20 de Doral du 15 décembre (CP24 / CTV : « no progress since November », Greer « five-yard line », automobile, acier, aluminium). À revérifier : dates des accords d'intégration (Pacte de l'automobile 1965, accord de 1989, ALENA 1994, ACEUM signé en 2018 et en vigueur en 2020, de mémoire), motif officiel des droits de février 2025 (fentanyl et immigration illégale, de mémoire), retrait de l'invitation au « Conseil de la paix » (une seule source de presse, date inconnue), menace de doubler les droits sur l'automobile « en janvier » (CP24, le 1er janvier 2027 vient d'un article du site), 343 sièges de la Chambre des communes, Steven Guilbeault « ancien ministre de l'Environnement » (de mémoire), les trois issues du chapitre 6 (cadre d'analyse, non sourcé). Photos : toutes d'articles du site (crédits inconnus), le pont du héros n'a ni lieu ni date connus (légende descriptive). Sources testées : Statistique Canada, Foreign Policy, CP24 (200) ; White & Case, CSIS et Axios répondent 403 aux robots, non mis en lien. L'intelligence artificielle générale et les questions de genre ont été
  retirées le 6 décembre 2026. **Sur la page d'un pays**, chaque sujet est rangé dans la rangée de son thème, au début (`SUJ_US` et `SUJ_AUTRES` :
  États-Unis, 11 septembre et 250 ans dans Histoire, midterms dans Institutions, Amérique inabordable dans Société, guerre en Iran dans
  Le monde, IA dans Économie numérique climat ; Royaume-Uni, Burnham et l'Europe dans Brexit et le monde et IA dans Économie médias numérique ; Canada, Carney dans
  Économie environnement monde). **Toutes les fiches d'actualité sont gratuites** (décision du 5 décembre 2026, qui remplace « le plus récent gratuit, le
  reste Premium »). Descriptions et dates des maquettes = intentions, **faits non vérifiés** (aucun résultat de scrutin affirmé) : à
  vérifier par recherche web au moment de faire chaque fiche.
- **Gratuité des fiches de civilisation** : dans chaque pays, **seule la première fiche est gratuite**, toutes les autres sont Premium (avec les
  3 déblocages par mois du compte gratuit, un contenu débloqué reste ouvert pour toujours) ; Premium payant pas encore ouvert (voir section 1).
  Les fiches d'actualité font exception (gratuites).
- **Listes des fiches par pays (5 décembre 2026)** : rangées **par thème**, **sans priorités ni niveaux** ; l'ordre du thème est celui de la page
  pays, la numérotation « Fiche NN » suit l'ordre de réalisation. Pas de Nouvelle-Zélande ; **espagnol et allemand : plus tard**. Non comparées au
  programme officiel d'anglais des concours (à faire avant de figer). Un sujet = une fiche ; chaque liste remplace les anciens chapitres.
  - **États-Unis (47)** : *Histoire* (6) : indépendance et Pères fondateurs ; esclavage et guerre de Sécession ; ségrégation (Jim Crow) ; New
    Deal ; guerre froide ; 11 septembre. *Institutions* (10) : Constitution ; fédéralisme ; pouvoirs du président ; Congrès ; Cour suprême ;
    élection présidentielle et collège électoral ; argent en politique et lobbying ; droit de vote et découpage des circonscriptions ;
    polarisation démocrates / républicains ; religion et politique. *Société* (10) : rêve américain ; pauvreté et inégalités (**faite**) ;
    immigration ; frontière avec le Mexique ; les minorités (Amérindiens, Latinos, Asio-Américains) ; droits civiques ; Black Lives Matter et
    violences policières ; inégalités de genre ; droits LGBTQ+ ; logement et sans-abri. *Santé, justice, éducation* (8) : système de santé ;
    opioïdes ; avortement ; armes à feu ; justice pénale (peine de mort, incarcération) ; éducation et universités (avec la dette étudiante) ;
    guerre culturelle (« wokisme », livres censurés) ; liberté d'expression. *Économie, numérique, climat* (10) : capitalisme et Wall Street ;
    droits de douane ; dette publique ; géants du numérique (GAFAM) ; réseaux sociaux ; fausses informations ; médias et polarisation ;
    intelligence artificielle ; climat et politique ; énergie. *Le monde* (3) : politique étrangère (OTAN, Ukraine, Moyen-Orient en quelques lignes) ;
    relations avec la Chine ; soft power. Écartés : travail, salaires et syndicats ; dette étudiante seule ; OTAN et Ukraine et Moyen-Orient
    en fiches à part ; histoire fusionnée en une fiche ; liberté d'expression fusionnée dans la guerre culturelle.
  - **Royaume-Uni (35)** : *Histoire* (4) : Empire britannique ; révolution industrielle ; ère Thatcher ; New Labour et Tony Blair. *Institutions*
    (4) : système politique (Westminster) ; monarchie ; Chambre des lords ; partis et élections (Labour, conservateurs, Reform UK). *Les quatre
    nations* (4) : Écosse et indépendance ; pays de Galles ; Irlande du Nord et frontière ; identité anglaise. *Brexit et le monde* (5) : Brexit (une seule
    fiche) ; « Global Britain » ; Special Relationship ; Commonwealth ; mémoire de l'Empire. *Société* (9) : immigration et asile (« small boats ») ;
    racisme et multiculturalisme ; inégalités de genre ; droits trans et guerre culturelle ; éducation et système de classes ; pauvreté, inégalités et
    coût de la vie ; Welfare State et austérité ; logement ; NHS. *Économie, médias, numérique* (6) : City et économie ; « levelling up » ; médias et
    BBC ; liberté d'expression et sécurité en ligne ; intelligence artificielle ; pop culture. *Environnement et sécurité* (3) : climat et énergie
    (« net zero ») ; criminalité, police et prisons ; terrorisme et sécurité. Écartés : les deux guerres mondiales ; défense, Ukraine et OTAN.
  - **Canada (13)**, remplace `civi-ca-1` à `10` : *Histoire et institutions* (4) : histoire (Nouvelle-France à la Confédération) ; fédéralisme
    (aliénation de l'Ouest) ; monarchie, Commonwealth et identité ; politique contemporaine (Trudeau, Carney). *Société* (5) : Québec, langue et
    souverainisme ; peuples autochtones et réconciliation ; immigration et multiculturalisme ; santé ; logement et coût de la vie. *Économie,
    environnement, monde* (4) : économie et ressources naturelles ; environnement et climat (sables bitumineux) ; Arctique et souveraineté ;
    relations Canada–États-Unis (droits de douane, « 51e État »).
  - **Australie (10)** : *Histoire et institutions* (2) : histoire (colonie pénitentiaire, Gallipoli) ; système politique (vote obligatoire,
    république ?). *Société* (5) : Aborigènes (Stolen Generations, référendum de la Voice) ; immigration et frontières (détention offshore) ;
    multiculturalisme ; logement ; société et identité (réseaux sociaux interdits aux moins de 16 ans, sport) **à trancher**. *Économie, climat,
    monde* (3) : économie et mines ; climat, incendies et charbon ; Chine, AUKUS et Indo-Pacifique.
  - **Irlande (9)** : *Histoire* (2) : Grande Famine et diaspora ; indépendance, guerre civile et partition. *Brexit et le monde* (3) : Brexit,
    frontière et protocole (vu de Dublin) ; réunification (sondages) ; neutralité et Union européenne. *Société et économie* (4) : économie
    (« Celtic Tiger ») ; l'Église et la société (mariage, avortement) ; immigration et identité ; logement.
  - **Civilisation hispanophone, en ligne le 6 décembre 2026** (même format que l'anglais, fiches futures **en espagnol**, première fiche de chaque pays
    gratuite) : `deuxieme_annee/langues/espagnol/index.html` + les 19 pays de l'ancien index (`Espagne/`, `Mexique/`, `Cuba/`, `Argentine/`, `Chili/`, `Venezuela/`, `Colombie/`, `Perou/`, `Bolivie/`, `Guatemala/`, `Nicaragua/`, `Republique-dominicaine/`, `Equateur/`, `Uruguay/`, `Paraguay/`, `Costa-Rica/`, `Panama/`, `Honduras/`, `Salvador/`, chacun avec `index.html`), générés par
    `python3 outils/civi-express/pages.py espagnol` à partir de `outils/civi-express/espagnol.py` (listes, descriptions **non vérifiées**,
    images, sujets du moment, drapeaux ; `python3 outils/civi-express/espagnol.py` écrit `donnees-espagnol.json` avant). Feuille commune :
    `deuxieme_annee/langues/commun/civilisation-express.css`. `pages.py` sans argument refait les deux langues. Les 60 anciens chapitres
    `civi-esp/mexique/cuba/argentine/chili-N`, leurs PDF, leurs sources `outils/fiche-civi/` et les 2 DS (`esp-ds1`, `esp-ds2`) sont supprimés.
    Les grands sujets de l'année hispanophones sont des **cours complets** (voir « Grands sujets hispanophones » plus bas, 19 décembre 2026). Listes validées :
    **Espagne (26)** : *Histoire* (5) : Reconquista, Empire et Siècle d'or ; guerre civile ; franquisme ; Transition ; mémoire historique.
    *Institutions* (5) : système politique ; monarchie ; communautés autonomes ; partis et fragmentation ; corruption. *Territoires* (4) :
    nationalisme catalan ; Pays basque et ETA ; langues de l'Espagne ; España vaciada. *Société* (6) : immigration ; Ceuta, Melilla et le Maroc ;
    féminisme et violences de genre ; Vox ; chômage des jeunes ; logement et tourisme de masse. *Économie, climat, monde* (6) : crise de 2008 ;
    modèle économique ; sécheresse et climat ; Gibraltar ; liens avec l'Amérique latine ; Espagne et Union européenne.
    **Mexique (11)**, **Cuba (9)**, **Argentine (9)**, **Chili (10)** : voir `espagnol.py` (le Chili finit par « De Boric à Kast : l'alternance » :
    Kast a gagné le 14 décembre 2025 avec 58,2 % (proclamation du Tricel, 5 janvier 2026), investi le 11 mars 2026). Les fiches de l'Espagne, du Mexique, de Cuba, de l'Argentine et du Chili sont écrites (ci-dessous) ; les 14 autres pays hispanophones mènent encore à la 404.
    **Espagne, fiche 01 « La Reconquista, l'Empire et le Siècle d'or » en ligne** (23 décembre 2026, gratuite, **cours complet** au format des
    fiches des États-Unis, en français et en espagnol) : `python3 outils/civi-express/cours/bati.py reconquista`. `bati.py` sert les deux langues
    (`META['langue']='espagnol'`, `dossier='Espagne'`, `fil=(pays, titre court)` pour une page qui n'existe pas encore ; les couples sont alors
    (fr, es) ; style et script repris de `sujets/la-crise-migratoire.html` ; `HERO['pos']` cadre la photo du haut) : les fiches hispanophones
    suivantes se font ainsi, puis `une` de l'espagnol dans `pages.py` et `pages.py espagnol` (qui retire les balises `og:` des pages pays :
    relancer `images-partage.py`). Images `Espagne/images/reconquista-*.webp`. Portrait de Cervantes écarté (non authentique) : page de titre du
    *Quichotte* de 1605. Wikimedia refuse les téléchargements directs de la session (robot policy) : l'agent de lecture web récupère les vignettes.
    Vérifié le 23 décembre : expulsion des juifs (40 000 à 200 000), Armada (environ 130 navires, pertes de 35 à 63 selon les sources),
    Lois nouvelles et Valladolid, Inquisition 1540-1700 (44 674 causes, 826 exécutions), population des Amériques (Koch et al. 2019 : environ
    60 millions, puis -90 %), 132 000 demandes après la loi de 2015, Felipe VI (16 mars 2026) et Sheinbaum (25 juin 2026), Cervantes 2026
    (plus de 520 millions de natifs). Le reste de l'histoire (711 à 1700) est écrit de mémoire, à revérifier.
    **Espagne, fiches 02 à 05 en ligne** (23 décembre 2026, Premium, même format, FR / ES : `bati.py guerrecivile`, `franquisme`, `transition`,
    `memoire` ; pages `la-guerre-civile`, `le-franquisme`, `la-transition-democratique`, `la-memoire-historique` ; accents rouge brun `#7a1f1f`,
    prune `#5c2a4d`, bleu `#1f5d7a`, vert `#2f5a3c`) ; 6 chapitres chacune, base = les anciens chapitres `civi-esp-1` à `4` (historique git).
    Périmètres : la guerre (02) s'arrête en 1939, le franquisme (03) va à 1975 et à Cuelgamuros, la Transition (04) à 1982 puis son débat, la
    mémoire (05) ne redit ni les faits de la guerre ni l'amnistie comme outil de la Transition. `une={'es': 5}` dans `pages.py`. Photos sans
    crédit sur les pages (licences : Bundesarchiv CC BY-SA 3.0 DE, Anefo CC0, Archives des Pyrénées-Orientales CC BY-SA 4.0 pour Arreau et
    Argelès, etc. ; Barcelone 1931 : licence contradictoire sur Commons). Vérifié le 23 décembre : accord PP-Vox du 21 décembre et gouvernement
    repoussé à janvier 2027, 8 941 corps exhumés fin 2025, 602 à Cuelgamuros dont 25 identifiés, déclassification du 23-F (24 février 2026),
    CIS d'octobre 2025 (21,3 %), réforme de l'article 69.3 (mai 2026). Sources contradictoires : morts de Guernica (moins de 300 à plus de
    2 000), brigadistes (32 000 à 59 000), exécutions d'après-guerre (20 000 ou plus de 50 000), réfugiés de 1939 (440 000 à 500 000). Le
    détail des événements (1931-1975, répression des femmes, bébés volés, œuvres) est écrit de mémoire, à revérifier.
    **Espagne, fiches 06 à 10 en ligne** (23 décembre 2026, Premium, même format, FR / ES : `bati.py systeme`, `monarchie`, `autonomies`,
    `partis`, `corruption` ; pages `le-systeme-politique`, `la-monarchie`, `les-communautes-autonomes`, `les-partis-et-la-fragmentation-politique`,
    `la-corruption-politique` ; accents violet `#5a3d8a`, or brun `#7a5a10`, brun orangé `#a2490f`, framboise `#9d2467`, graphite `#3f4b55`) ;
    6 chapitres chacune, base = les anciens chapitres (historique git) et recherches du 23 décembre. Périmètres : le système (06) sans la
    monarchie ni les régions, les partis (09) sans détailler Vox (fiche 18) ni la censure de 2018 (06). `une={'es': 10}`. À actualiser :
    investiture attendue en janvier 2027, gouvernement PP-Vox non décidé, sondage monarchie, procès Begoña Gómez, recours Kitchen.
    Chiffres à ne pas reprendre sans vérifier : sénateurs du PP (de 128 à 151 selon le dépouillement) ; participation comparée
    seulement sur la même base (soir du scrutin, sans le vote de l'étranger : 70,4 % en 2023, 79,5 % en 2026).
    **Espagne, fiches 11 à 15 en ligne** (23 décembre 2026, Premium, même format, FR / ES : `bati.py catalanisme`, `eta`, `langues`, `vaciada`,
    `immigration_es` ; pages `le-nationalisme-catalan`, `le-pays-basque-et-l-eta`, `les-langues-de-l-espagne`, `l-espana-vaciada`, `l-immigration` ;
    accents rouge `#a61b2b`, vert `#1d6b4f`, cobalt `#2743a6`, terre `#8a5a2b`, sarcelle `#0f7a7a`). Périmètres : le catalanisme (11) insiste
    sur l'identité et le « procés » (08 traite le statut et l'article 155 côté institutions), l'immigration (15) traite la durée et ne redit pas le grand
    sujet « La crise migratoire ». `une={'es': 15}`. À actualiser : présentation de la feuille de route de Puigdemont annoncée en janvier 2027, investiture
    PP-Vox, officialité européenne du catalan, politique des prisonniers d'ETA. Sources contradictoires : morts d'ETA (829 à 864, 853 selon le ministère
    d'après l'ancien chapitre ; la fiche écrit « 850 » en ordre de grandeur), assassinats non élucidés (307 à 380 ; « plus de 300 »).
    **Espagne, fiches 16 à 21 en ligne** (23 décembre 2026, Premium, même format, FR / ES : `bati.py ceutamaroc`, `feminisme`, `vox`,
    `chomagejeunes`, `logementtourisme`, `crise2008` ; pages `ceuta-melilla-et-le-maroc`, `le-feminisme-et-les-violences-de-genre`,
    `vox-et-l-extreme-droite`, `le-chomage-des-jeunes`, `le-logement-et-le-tourisme-de-masse`, `la-crise-de-2008` ; accents azur `#1f6f9c`,
    violet `#7b3a8c`, vert olive `#4f7d2a`, orange brûlé `#b0531a`, framboise `#c2417a`, ardoise `#44506b`) ; base = les anciens chapitres
    13, 14, 11, 15, 17 et 16 (historique git). Périmètres : Ceuta (16) traite la frontière et Rabat, pas l'immigration en général (15) ;
    le 15-M est à la fiche 19 (09 et 21 ne le citent qu'en passant) ; Vox (18) ne redit pas la fragmentation (09). `une={'es': 21}`.
    À actualiser : investiture de Feijóo (janvier 2027) et entrée de Vox au gouvernement, victimes de violence de genre (52 au 9 décembre
    2026, 1 393 depuis 2003), chômage des jeunes (23,3 % en octobre 2026), touristes (90 millions de janvier à octobre 2026).
    **Espagne, fiches 22 à 26 en ligne** (23 décembre 2026, Premium, même format, FR / ES : `bati.py modeleeco`, `secheresse`, `gibraltar`,
    `ameriquelatine`, `espagneeurope` ; pages `le-modele-economique`, `la-secheresse-et-le-climat`, `gibraltar`,
    `les-liens-avec-l-amerique-latine`, `l-espagne-et-l-union-europeenne` ; accents kaki `#6b5b1e`, rouille `#a8450f`, sarcelle `#2b7a8c`,
    brun `#8c5a12`, bleu `#1f4a9c`) ; base = les anciens chapitres 19 à 21 (23, 24, 25) et des recherches. Les 26 fiches de l'Espagne sont
    faites. `une={'es': 26}`. À actualiser : ratification du traité sur Gibraltar (vote retiré le 9 décembre 2026), investiture et gouvernement
    (janvier 2027), sommet européen sur le budget 2028-2034, réserves d'eau, fonds NextGenerationEU. Le PDF de Red Eléctrica refuse les
    robots (403) : la source de la fiche 22 est Cambio16.
    **Mexique, les 11 fiches en ligne** (23 décembre 2026, fiche 01 gratuite, les autres Premium, même format que l'Espagne, FR / ES) :
    `python3 outils/civi-express/cours/bati.py <module>` avec les modules `mxhistoire`, `mxmetissage`, `mxrevolution`, `mxpri`,
    `mxzapatisme`, `mxnarco`, `mxfeminicides`, `mxculture`, `mxcuatrot`, `mxfrontiere`, `mxdiaspora` (préfixe `mx` : les modules sans
    préfixe sont ceux des autres pays). Images `Mexique/images/` (préfixes `histoire-`, `meta-`, `rev-`, `pri-`, `zap-`, `narco-`, `fem-`,
    `cult-`, `4t-`, `frontiere-`, `diaspora-`), `une={'mx': 11}` dans `pages.py`. Les anciens chapitres `civi-mexique-N.html` (et ceux de
    Cuba, de l'Argentine et du Chili) sont encore dans le dépôt, non liés : ne pas les supprimer sans demande. À actualiser : homicides,
    disparus, féminicides, T-MEC (révision annuelle), expulsions, remesas, élections de mi-mandat de juin 2027.
    **Cuba, les 9 fiches en ligne** (23 décembre 2026, fiche 01 gratuite, les autres Premium, FR / ES) : modules `cuhistoire`,
    `curevolution`, `cufidel`, `cudissidence`, `cuemigration`, `curaul`, `cuembargo`, `cueconomie`, `cuaujourdhui`, images
    `Cuba/images/`, `une={'cu': 9}`. Périmètres : la révolution (02) s'arrête à l'héritage de 1959-1962, Fidel (03) traite le régime
    jusqu'à sa mort, la dissidence (04) la répression, Raúl et Díaz-Canel (06) les réformes, l'embargo (07) les lois, l'économie (08)
    la période spéciale, « Cuba aujourd'hui » (09) la seule année 2026 (le grand sujet « Cuba à bout de souffle » reste à part).
    À actualiser : blocus pétrolier, pourparlers, prisonniers politiques, sanctions, réformes, congrès du Parti, émigration.
    **Argentine, les 9 fiches en ligne** (23 décembre 2026, fiche 01 gratuite, les autres Premium, FR / ES) : modules `arhistoire`,
    `arperonisme`, `ardictature`, `armadres`, `arinegalites`, `arfemmes`, `arcrises`, `armilei`, `armercosur`, images
    `Argentine/images/`, `une={'ar': 9}`. Périmètres : l'histoire (01) passe vite sur le péronisme (02) et la dictature (03), les
    Mères et Grands-Mères (04) la mémoire et les enfants volés, les crises (07) l'économie jusqu'à la dette, Milei (08) son
    mandat, le Mercosur (09) les voisins. À actualiser : inflation, pauvreté, chômage, réserves et FMI, Malouines au Sénat,
    $LIBRA, élections de 2027, accord UE-Mercosur. **Attention** : ne pas retoucher ces modules par remplacement de texte sur
    `SOURCES` sans relire le fichier (incident du 23 décembre : cinq fichiers tronqués puis restaurés).
    **Chili, les 10 fiches en ligne** (23 décembre 2026, fiche 01 gratuite, les autres Premium, FR / ES) : modules `clhistoire`,
    `clallende`, `cldictature`, `clmodele`, `clinegalites`, `clestallido`, `clmapuche`, `cltransition`, `clconstitution`,
    `clboric`, images `Chili/images/`, `une={'cl': 10}`. Périmètres : l'histoire (01) s'arrête à 1970, Allende (02) au coup d'État,
    la dictature (03) la répression et la sortie, le modèle (04) l'économie, les inégalités (05) la société, l'estallido (06)
    2019, les Mapuches (07), la transition (08) 1988-2019, le processus constitutionnel (09) 2019-2023, Boric et Kast (10)
    depuis 2022. À actualiser : popularité et gouvernement de Kast, récession et cuivre, expulsions, budget du plan de recherche
    des disparus, grâces. L'article `kast-politique` du site dit à tort 52,4 % pour Kast (58,2 %).
    **Venezuela, les 9 fiches en ligne** (24 décembre 2026, fiche 01 gratuite, les autres Premium, FR / ES) : modules `vehistoire`,
    `vechavisme`, `vepetrole`, `vemaduro`, `verepression`, `veapres`, `vecrise`, `vemigration`, `vesanctions`, images
    `Venezuela/images/`, `une={'ve': 9}`. Périmètres : l'histoire (01) s'arrête à 1998, le chavisme (02) va de 1992 à 2013, le
    pétrole (03) la rente, Maduro (04) le régime, la répression (05) les élections et l'opposition, « après Maduro » (06) les
    institutions depuis 2026 (le grand sujet « Le Venezuela après Maduro » reste à part), la crise (07) l'économie, la migration
    (08), les sanctions (09). À actualiser : transition et calendrier électoral, libérations de prisonniers, inflation et PIB,
    pétrole, TPS et expulsions, procès de Maduro (juin 2027), sanctions et licences.
    Les 14 autres pays (ajoutés le 6 décembre 2026, listes de 4 à 9 fiches, descriptions **non vérifiées**) : voir `espagnol.py`. Tuiles de l'index : `SPANS` (4 par défaut, Honduras et Salvador 6).
  - **Civilisation germanophone, en ligne le 6 décembre 2026** (même format, `python3 outils/civi-express/pages.py allemand`, données dans
    `allemand.py` / `donnees-allemand.json`, fond de page doré ; l'espagnol a un fond rouge, réglé par `data-langue` dans la feuille commune) :
    `deuxieme_annee/langues/allemand/index.html` + `allemagne/`, `autriche/`, `suisse/`. **Allemagne (25)** : *Histoire* (6) : histoire ; Weimar
    et nazisme ; division et RDA ; chute du Mur et réunification ; travail de mémoire ; ère Merkel. *Institutions* (5) : système politique ;
    fédéralisme et Länder ; partis et coalitions ; Cour de Karlsruhe ; AfD. *Société* (6) : immigration ; fractures Est-Ouest ; État social ;
    démographie ; éducation et formation duale ; médias et culture. *Économie et énergie* (4) : modèle économique ; automobile ; transition
    énergétique ; dette et frein à l'endettement. *Europe et monde* (4) : couple franco-allemand ; UE ; défense et Zeitenwende ; politique
    étrangère. **Autriche (10)** et **Suisse (10)** : voir `allemand.py`. Les 20 anciens chapitres `civi-de-N` sont supprimés (Autriche et Suisse
    n'avaient pas de chapitre). Grands sujets de l'année (liste validée par le propriétaire le 19 décembre 2026, cours à écrire au format des grands sujets hispanophones, en français et en allemand, bouton FR / DE, identifiants préfixés `de-`, flashcards dans le paquet `civi-allemand`) : la percée de l'AfD (**écrit le 19 décembre 2026**, `allemand/sujets/la-percee-de-l-afd.html`), le modèle industriel en panne (**écrit le 20 décembre 2026**, `allemand/sujets/le-modele-industriel-en-panne.html`, 6 chapitres : modèle bâti sur l'export, BASF, de Volkswagen à Ford, Mercedes et l'IG Metall, rebond fragile, réponses ; faits tirés des articles du site, du Tagesspiegel, de ZDFheute et de l'IG Metall ; à revérifier : « énergie bon marché avant 2022 » (connaissance générale), vote du Parlement européen du 15 décembre (95 %, 363 contre 189, presse seulement), citation de Kamieth et de Reiche traduites des articles ; photos d'articles du site, crédits inconnus), l'Allemagne se réarme (**écrit le 20 décembre 2026**, `allemand/sujets/l-allemagne-se-rearme.html`, 6 chapitres : le tournant et l'argent (frein à l'endettement levé en mars 2025, 108,2 Md€ en 2026), Pistorius et la stratégie du 22 avril 2026, le service militaire et la jeunesse, la guerre de l'ombre (drone de Leipzig/Halle, Dobrindt, Starlink), alliés et industrie (Coalition des volontaires, OTAN, SCAF, drones chinois), où en est-on ; faits tirés des articles du site et de ZDFheute (stratégie), de l'OTAN et de ZDFheute (centre contre les menaces hybrides) ; à revérifier : le mot « Zeitenwende » et la date du 27 février 2022 (connaissance générale), « conscription suspendue depuis 2011, aucun jeune de 18 ans ne l'a connue » (déduit), l'issue de l'enquête de Leipzig, les liens vers l'OTAN et ZDFheute (testés, 200) ; photos d'articles du site, crédits inconnus), le gouvernement Merz à l'épreuve (**écrit le 20 décembre 2026**, `allemand/sujets/le-gouvernement-merz-a-l-epreuve.html`, 6 chapitres : une coalition de raison, budget record et dette, taxe sur l'électricité, réformer le modèle social (Grundsicherung, retraites repoussées à 2027), le test des urnes et l'AfD, où en est-on ; faits tirés des articles du site, de ZDFheute (comité de coalition du 17-18 novembre), de Cash. (report des retraites, 8 décembre) et d'AOL (vote du budget le 27 novembre, 317 contre 260) ; à revérifier : « coalition depuis 2025 » et la chute du feu tricolore « il y a deux ans » (dpa), le nom du ministre du Travail (articles contradictoires : non cité), accord du 1er décembre sur la Rente mit 63 (Cash., trois ministres), les 2 h de la nuit du 17-18 novembre ; photos d'articles du site, crédits inconnus), le durcissement migratoire (**écrit le 20 décembre 2026**, `allemand/sujets/le-durcissement-migratoire.html`, 6 chapitres : de « Wir schaffen das » au tournant, frontières sous contrôle, demandes d'asile en chute, regroupement familial et expulsions, centre de retour au Rwanda, où en est-on ; faits tirés des articles du site, de ZDFheute (analyse du 17 septembre, contrôles prolongés) et de Correctiv ; à revérifier : « Wir schaffen das » le 31 août 2015 et « près d'un million d'arrivées en 2015 » (mémoire), prolongation des contrôles jusqu'en mars 2027 (rapportée par la Bild, non confirmée), chiffre de juillet 2026 (3 242 premières demandes selon ZDFheute, 4 311 selon l'article du site : non repris), élection de Siegmund le 8 décembre déduite de l'article sur les manifestations ; photos d'articles du site, crédits inconnus), l'énergie, talon d'Achille (**écrit le 20 décembre 2026**, `allemand/sujets/l-energie-talon-d-achille.html`, 6 chapitres : une électricité chère (BDEW, octobre 2026), le choc iranien sur le gaz et le pétrole, la réserve stratégique de gaz (24 TWh, projet de loi du 11 novembre), des réseaux en retard (Ultranet, redispatch), alléger la facture (taxe sur l'électricité 2027, Spritpreisdeckel), où en est-on ; faits tirés des articles du site, du BDEW, de ZDFheute et d'Amprion ; à revérifier : répartition 60 % industrie / 40 % ménages de l'Umlage (dpa) et coûts de Reuters (1,26 à 1,81 Md€, 5,80 à 9,40 €/an), vote du Bundestag et du Bundesrat sur le plafond des carburants (pas encore connu au 2 décembre), couverture de 40, 20 et 10 à 18 jours de la réserve, SuedLink pour 2028 ; photos d'articles du site, dont celle d'Ultranet qui n'est qu'une illustration (légende honnête), crédits inconnus), l'Allemagne en Europe (**écrit le 20 décembre 2026**, `allemand/sujets/l-allemagne-en-europe.html`, 6 chapitres : Berlin répond à Shenzhen (Coalition des volontaires du 19 novembre), l'Ukraine et le prêt de 45 Md€, le budget 2028-2034 (IW Köln, proposition Costa, refus de Merz le 26 novembre), le couple franco-allemand (compromis sur le moteur thermique, Macron), la Hongrie de Magyar et l'OTAN, où en est-on (tournée en Asie, accord UE-CPTPP, unanimité) ; faits tirés des articles du site, de la Bundesregierung, de ZDFheute et d'Interfax-Ukraine ; à revérifier : report du Conseil européen du 16 décembre à la seconde quinzaine de janvier (Interfax-Ukraine, Il Foglio), Burnham Premier ministre britannique (articles du site), chiffres de l'IW Köln cités via Euronews, citation de Merz du 19 novembre traduite ; photos d'articles du site, crédits inconnus). **Les six cours allemands, les cours anglais « L'IA sous pression », « Le Canada de Carney face à Trump » et « Burnham et l'Europe » et le cours espagnol « La crise migratoire » ont été supprimés le 21 décembre 2026 à la demande du propriétaire (« t'as fait mal les choses ») : leurs cartes sont revenues en `data-avenir`, ne pas les réécrire sans demande (« L'IA sous pression », « Burnham et l'Europe », « Le Canada de Carney face à Trump » et « La crise migratoire en Espagne » ont été réécrits le 22 décembre 2026, voir plus haut ; les autres restent à écrire seulement si le propriétaire le demande) ; le contenu reste dans l'historique git, et les paragraphes détaillés qui les décrivent plus bas ne sont plus d'actualité.** Anciennement : les six sujets allemands étaient écrits (`SUJETS` et `SUJ_PAYS` de `allemand.py`, pages `allemand/sujets/<slug>.html`). Tant qu'un cours n'existe pas, `pages.py` pose `data-avenir` sur sa carte : « Mes langues » montre de préférence un sujet déjà écrit, et `404.html` affiche « Ce cours n'est pas encore écrit ». Après l'écriture d'un cours, relancer `pages.py allemand`. **La percée de l'AfD** : 6 chapitres (d'où vient l'AfD, 2026 l'année des records, qui vote AfD et pourquoi, que veut l'AfD, le pare-feu à l'épreuve, et maintenant), chiffres du scrutin de Saxe-Anhalt tirés de l'analyse de la Konrad-Adenauer-Stiftung (PDF du 25 septembre 2026, résultats définitifs : AfD 43,8 %, CDU 17,2 %, participation 77,8 % ; les articles du site donnent des estimations de la soirée un peu différentes). Faits écrits de mémoire, à revérifier : nom de l'AfD en réponse au mot « alternativlos » de Merkel, plus d'un million de demandeurs d'asile en 2015, 94 députés en 2017, AfD dans les seize Landtage en 2018, ministère des Länder (école, police, culture) et prochaines élections fédérales en 2029. Photos : Weidel et Chrupalla (Sandro Halank et Steffen Prößdorf, CC BY 4.0), Siegmund à un stand de campagne (Roy Zuo, CC BY-SA 4.0, 28 juillet 2026). Fiches futures en allemand.
    **Cours allemands réécrits le 22 décembre 2026 (demande « fais les cours allemands », même méthode que les cours d'anglais et d'espagnol réécrits : titres de sous-parties en thèses, paragraphes de 60 à 80 mots, fond historique et recherche web au-delà des articles du site, légendes sans « image du site », FR / DE, identifiants `de-`, flashcards `civi-allemand`, générateur du scratchpad `bati_de.py`)** : **La percée de l'AfD** (`allemand/sujets/la-percee-de-l-afd.html`, 6 chapitres : d'où vient l'AfD (euro, 2015, Verfassungsschutz), 2026 année des records (fond historique de l'Est, Ouest, Saxe-Anhalt), qui vote AfD, que veut l'AfD, le pare-feu (Kemmerich 2020, 29 janvier 2025, Magdebourg), et maintenant (interdiction de parti, 2029)). Faits vérifiés par recherche : Bundestag 2025 (20,8 %, 152 sièges), Thuringe 2024 (32,8 %, première), Kemmerich élu le 5 février 2020 et démissionnaire le 8, NPD 2017 (pas de « potentialité ») et exclusion du financement public en 2024, emplois industriels de l'Est (3,3 à 1,7 million entre 1989 et 1991) et un million de départs en cinq ans. À revérifier (de mémoire) : scores 2024 de la Saxe (30,6 %) et du Brandebourg (29,2 %), 94 députés de 2017, « environ un million de réfugiés » en 2015, interdictions de 1952 (SRP) et 1956 (KPD), partis moins enracinés à l'Est, « impardonnable » attribué à la coalition. Photos : Weidel et Chrupalla (Sandro Halank et Steffen Prößdorf, CC BY 4.0), Siegmund (Roy Zuo, CC BY-SA 4.0), les autres d'articles du site (crédits inconnus). **Le modèle industriel en panne** (`allemand/sujets/le-modele-industriel-en-panne.html`, 6 chapitres : un modèle bâti sur l'export (trois piliers), la chimie avec BASF, l'automobile (VW 2024, Ford Cologne), la bataille de l'automne (Mercedes, IG Metall, TV Invest), changer les règles (thermique 2035, « automne des réformes », Rhin à sec), déclin ou reconversion). Faits vérifiés par recherche : prévision de la Bundesbank du 18 décembre 2026 (1,0 % en 2026, 1,1 %, 1,0 %, 0,9 % jusqu'en 2029, potentiel 0,4 %), vote du Parlement européen du 15 décembre 2026 (363 contre 189, 102 abstentions ; objectif de 87,5 % ou 90 % selon les sources, Conseil pas encore d'accord), accord Mercedes du 5 décembre approuvé par les adhérents le 10 décembre, Ford (2 300 emplois, juin 2028, Cologne garde pièces, essais et siège), gaz russe plus de la moitié des importations avant 2022. À revérifier (de mémoire) : accord VW de la fin 2024 (le site dit novembre, c'était le 20 décembre ; le cours écrit « à la fin de l'année »), « l'industrie pèse bien plus qu'en France », Hartz de 2003 et « homme malade de l'Europe », la cogestion (retirée du cours), les 124 000 emplois industriels de 2025 et la part de 19,5 % du PIB (presse, source EY non relue). Photos : toutes d'articles du site, crédits inconnus.  **L'Allemagne se réarme** (`allemand/sujets/l-allemagne-se-rearme.html`, 6 chapitres : du pacifisme à la Zeitenwende (1955, 27 février 2022, « kriegstüchtig », stratégie du 22 avril 2026), réarmer coûte cher (frein à l'endettement, 108 Md€ en 2026, projet 2027 à 139,6 Md€, La Haye), le service militaire (loi du 5 décembre 2025, 191 000 soldats en octobre 2026, grèves scolaires), la guerre de l'ombre (drone de Leipzig, attribution à la Russie, « Schattenfront »), alliés et industrie (OTAN à Berlin, fin du SCAF, drones chinois), et maintenant). Faits vérifiés par recherche : budget 2026 (82,7 + 25,5 Md€) et projet 2027 (109,7 + 29,9 = 139,6 Md€, Bundestag), exception à la règle de la dette au-delà de 1 % du PIB (2025, ancien Bundestag), engagement de La Haye (5 % en 2035, dont 3,5 %), fonds spécial de 100 Md€ et 2 % du PIB (discours de Scholz), bilan de Pistorius du 10 décembre 2026 (191 000 soldats, brigade de Lituanie à 84 %, fin du SCAF), questionnaire (près de 300 000 lettres, environ 530 recrues, ZDF du 24 juin 2026). À revérifier (de mémoire) : Bundeswehr fondée en 1955 et conscription depuis 1956, règle de la « Parlamentsarmee », 260 000 soldats comme objectif de l'OTAN (article du site, non retrouvé ailleurs ; 460 000 avec les réservistes), brigade de Lituanie « première depuis 1945 », positions de l'AfD et de Die Linke (programme et presse), citation de Rutte « The threat is real » (traduite), grèves scolaires (50 000 le 5 mars, 45 000 le 8 mai : article du site). Photos : toutes d'articles du site, crédits inconnus ; la photo du SCAF n'a pas été reprise.  **Le gouvernement Merz à l'épreuve** (`allemand/sujets/le-gouvernement-merz-a-l-epreuve.html`, 6 chapitres : une coalition de raison (élections du 23 février 2025, Merz élu au second tour, Merz / Klingbeil / Söder, comité de coalition), un budget record sous contrainte (27 novembre 2026, 555,94 Md€, trou d'environ 22 Md€ en 2028, compromis du 11 novembre, taxe sur l'électricité), réformer le modèle social (Bürgergeld → Grundsicherung, commission des retraites du 23 juin 2026, report à 2027 annoncé le 8 décembre), les urnes sanctionnent (Saxe-Anhalt 6 septembre, « dimanche noir » du 20 septembre, Basse-Saxe), un chancelier contesté (78 %, voyage à l'ONU annulé le 15 septembre, groupe du 22 septembre, coalition rouge-rouge-verte de Schwesig), et maintenant (retraites, budget 2028, trois issues). Faits vérifiés par recherche : budget 2027 du Bundestag (555,94 Md€), beck-aktuell du 8 décembre (Schweitzer ministre du Travail, Kapitalrente au 1er janvier 2028, compromis 1 an au lieu de 2, transition jusqu'en 2047), ZDFheute du 18 novembre (taxe sur l'électricité, Spritpreisdeckel). À revérifier (de mémoire) : élection de Merz au second tour le 6 mai 2025, sièges du Bundestag 2025 (SPD 120, Verts 85), répartition des postes du budget 2027 (203, 110, 62, 85 Md€), 38,2 % et 35,5 % en Mecklembourg, 7 % d'intentions de vote avant le scrutin, sondages INSA 28,5 % et ARD 27 %, « Grundsicherungsgeld » (appellation), vote 320-268 du 27 mars 2026, Bärbel Bas « ministre d'alors », CDU sous 5 % « première fois » exclue d'un parlement régional. Photos : toutes d'articles du site, crédits inconnus. **Le durcissement migratoire** (`allemand/sujets/le-durcissement-migratoire.html`, 6 chapitres : de « Wir schaffen das » au tournant (2015, opinion, Solingen, mai 2025), des frontières sous contrôle (neuf frontières, prolongations jusqu'en mars 2027, refoulements jugés illégaux par le tribunal administratif de Berlin en juin 2025 et le 22 mai 2026, Commission et Luxembourg), des demandes d'asile en chute (premier semestre 2026, causes selon Schammann), famille, nationalité, expulsions (regroupement familial suspendu le 24 juillet 2025, naturalisation en trois ans supprimée le 8 octobre 2025, première expulsion vers la Syrie le 23 décembre 2025), un centre de retour au Rwanda (Vienne, 16 novembre 2026), sécurité, bilan et suite (attentat du CSD du 25 juillet, plan en dix points du 16 septembre). Faits vérifiés par recherche : ZDFheute (premières demandes de juillet et août 2026, 47 296 depuis janvier, Schammann, GEAS du 12 juin 2026, prolongation des contrôles du 18-19 août), LTO (décision du 22 mai 2026), Bundestag (vote du 8 octobre 2025), ZDFheute et evangelisch.de (expulsion vers la Syrie), articles du site (Return Hub, plan antiterroriste, regroupement familial, 13 visas pour 4 800 signalements). À revérifier (de mémoire) : le « Wir schaffen das » du 31 août 2015 et l'arrivée de « centaines de milliers » de réfugiés, l'article 16a et la date de 1949, les totaux annuels de demandes d'asile 2016 (745 545) et 2024 (229 751), le début de l'attaque de Solingen en août 2024, la peine minimale de six mois du § 224 du code pénal, le calendrier de fin du regroupement familial (juillet 2027), le sens du « Gefährder » (individu jugé dangereux), la date et la formule exactes de la phrase de Dobrindt (septembre 2026, ZDFheute). Sources qui se contredisent : 38,7 % (article du site) ou 47,4 % (réponse du gouvernement) pour le taux de protection du premier semestre 2026 (non repris), 3 242 ou 4 311 premières demandes en juillet (le cours prend ZDFheute), 20 millions pour 40 places (élu SPD) ou 100 places pour les cinq pays. Photos : toutes d'articles du site, crédits inconnus ; sur l'image de partage, le titre passe sur le texte du panneau. **L'énergie, talon d'Achille** (`allemand/sujets/l-energie-talon-d-achille.html`, 6 chapitres : une électricité chère malgré les renouvelables (prix en trois parts, 59 % de renouvelables en 2026), le choc iranien sur le gaz et le pétrole (dépendance changée depuis 2022, Ormuz, aides : règle de midi, baisse de taxe), des stocks de gaz et une réserve stratégique (58,5 % au 9 novembre, 47,4 % au 9 décembre, réserve de 24 TWh du 11 novembre), des réseaux en retard (Ultranet du 4 décembre, redispatch), alléger la facture (taxe sur l'électricité, Spritpreisdeckel du 2 décembre), sécurité-prix-climat et suite (déchets nucléaires de la BGE du 27 octobre, rendez-vous de 2027). Faits vérifiés par recherche : BDEW (Strompreisanalyse d'octobre 2026 : 37,3 ct/kWh, 15,4 / 9,2 / 12,6, industrie 17,9), BDEW et ZSW (59 % en 2026), Fraunhofer ISE (55,9 % en 2025), Stuttgarter Zeitung (47,4 % au 9 décembre), articles du site (réserve de gaz, Ultranet, Spritpreisdeckel, déchets nucléaires, taxe sur l'électricité). À revérifier (de mémoire) : loi EEG de 2000 et décision de sortie du nucléaire de 2011, « plus de la moitié du gaz importé » venant de Russie avant 2022 (vérifié pour le cours sur l'industrie), SuedLink « encore en chantier », capacité de stockage d'environ 250 TWh (article du site), prix à la pompe moyens du ADAC pour novembre, « 80 % en 2030 » (objectif de la loi EEG). Sources qui se contredisent : 37,0 ou 37,3 ct/kWh (BDEW d'août et d'octobre : le cours prend octobre), 58,5 % (Reuters, 9 novembre) ou 57 % (ZDF, date inconnue) pour le remplissage des stocks, 47,4 % (9 décembre) ou 49,2 % (3 décembre, AGSI). Photos : toutes d'articles du site, crédits inconnus ; les trois photos des réservoirs de gaz, d'Ultranet (camions sous caténaire) et des tours de refroidissement sont des illustrations (légendes honnêtes). **L'Allemagne en Europe** (`allemand/sujets/l-allemagne-en-europe.html`, 6 chapitres : une puissance qui veut mener (couple franco-allemand, compromis du 16 octobre sur le thermique, sommet informel de février en Belgique), l'Ukraine, premier dossier européen (prêt de 90 Md€ de décembre 2025 sans les avoirs russes, Coalition des volontaires du 19 novembre, force multinationale), le budget européen (Costa, 26 novembre, 14,9 Md€ de solde net, lettre de Merz), la Hongrie de Magyar (12 avril, 10 novembre), l'Asie et le CPTPP (26-30 octobre), où en est-on (sommet de décembre reporté à janvier 2027 à cause de l'Espagne). Faits vérifiés par recherche : Al Jazeera du 10 décembre 2026 (report), NPR du 19 décembre 2025 (prêt de 90 Md€, Belgique), Bundesregierung (voyage en Asie), ZDFheute (discours de Singapour, 12 États, près de 600 millions d'habitants), articles du site (sommet de Bruxelles, Coalition des volontaires, Hongrie, Asie). À revérifier (de mémoire) : traité de l'Élysée de janvier 1963, CECA 1951 et traité de Maastricht 1992, « avant le 1er janvier 2028 » pour le budget, Magyar « ancien proche d'Orbán », la formule « Italie, France, Pologne » (élections de 2027 selon Al Jazeera), le conseil des ministres franco-allemand de juillet 2026 (Bundesregierung, résultat de recherche non lu), l'issue du sommet de janvier (inconnue). Sources qui se contredisent : date du sommet de décembre (17-18, puis reporté) ; la Commission propose 45 Md€ pour 2027 en plus des 90 Md€ de 2026-2027. Photos : toutes d'articles du site, crédits inconnus (la rue de Kiev est créditée dpa / picture alliance, via DW) ; la photo du sommet budgétaire montre Macron et Merz dans un sommet européen sans date précise.
  - Planche d'ensemble : « Les sujets de civilisation · 5 pays, 114 fiches » (`project/Listes.dc.html`, ancien classement par priorité).
  - **Première fiche en ligne : « 25 ans après le 11-Septembre »** (6 décembre 2026, maquette validée par le propriétaire sur la toile, planches `Fiche911` EN et `Fiche911fr` FR) :
    `deuxieme_annee/langues/anglais/sujets/25-ans-apres-le-11-septembre.html` (images dans `sujets/images/`), page unique avec interrupteur EN / FR,
    gratuite (`estCoursLangue2` de `auth.js` : tout `deuxieme_annee/langues/<langue>/sujets/` est gratuit, les fiches d'actualité sont gratuites).
    Les « 10 words » se jettent d'un clic (＋ / ✓) dans le paquet perso `civi-anglais` des flashcards (`ECGFlashSync`). Faits de mémoire ou de presse
    secondaire à revérifier : date du Patriot Act (26 octobre 2001), DHS 2002, détenus de Guantánamo, votes et 28 pages de la JASTA, explication de la
    section 702 ; photo du mémorial par Jeffrey Zeldman (CC BY 2.0, crédit dans la légende), Camp X-Ray par Shane T. McCoy (US Navy).
    **Refaite en « cours complet » le 18 décembre 2026** (maquette A validée par le propriétaire, toile https://claude.ai/artifact/2qwu9zrVNhayZPYNeHLjhk,
    planche `Main.dc.html`), **écrite à la main** (le module `vingtcinq911.py` ne la génère plus : `fiche.py --site` refuse). Deux versions,
    `#v-fr` et `#v-en` (même contenu traduit, identifiants préfixés `en-`), interrupteur FR / EN **dans la barre du haut**, entre le fil
    d'Ariane et l'étoile des favoris (`.a-langues` en tête de `.nav-right`, comme les articles bilingues) ; pas de durée dans « Chapitre N ».
    Image de partage au modèle des articles (maquette B) grâce à `<meta name="partage-photo" content="<photo>" data-pays="…" data-accent="…">`
    juste après le `<title>`, lu par `photo_de` de `outils/images-partage.py` (à poser sur toute page qui doit avoir ce modèle). Haut de page : titre, chapô, citation de Bush, photo de Ground Zero, « L'essentiel en 3 idées » ;
    puis 6 chapitres en cartes blanches (sous-parties numérotées 1.1…, colonne de documents à côté : photos, portraits, chiffres en barres
    dans des cartes blanches, **jamais un chiffre déjà écrit dans le texte voisin**), chacun fini par un « À retenir » centré ; puis « 10 mots
    pour ta copie » (flashcards `civi-anglais`), « Pour aller plus loin » (article du site et 3 sources), « Teste-toi sur un sujet de concours ».
    Refusés par le propriétaire : quiz et « vrai / faux », « mot du prof », sommaire, bloc « Conclusion et copie », problématique dans le
    héros, encadrés au style « très IA » (dégradé, filet doré, ombre, pastilles). Faits écrits de mémoire, à revérifier : vote de
    l'autorisation de recourir à la force trois jours après l'attaque, ouverture du mémorial le 11 septembre 2011, blocage des transferts
    de Guantánamo par le Congrès, ministère de la Sécurité intérieure en 2002. Photo de la NSA (`sujets/images/11s25-nsa.webp`, domaine public).
    **« Les midterms 2026 » refaite au même format le 18 décembre 2026** (« fais pareil pour les midterms ») : `sujets/les-midterms-2026.html`,
    écrite à la main, FR et EN, 6 chapitres (ce que sont les midterms, la bataille des règles avec un schéma « mêmes électeurs, deux
    cartes », la campagne, la vague bleue, l'électorat, le pouvoir partagé), mêmes 10 mots, article du site et 3 sources ; pas de sujet de
    concours (aucun n'existe). Nouvelles images `midterms26-*.webp` (Commons, domaine public). Faits écrits de mémoire, à revérifier :
    pertes à mi-mandat de 1994, 2006, 2010 et 2018, Proposition 50 (novembre 2025), Missouri et Caroline du Nord, arrêt Rucho (2019).
    **« Les 250 ans de l'indépendance » refaite au même format le 18 décembre 2026** : `sujets/les-250-ans-de-l-independance.html`, écrite à
    la main, FR et EN, 6 chapitres (ce que l'on fête, qui organise la fête (America250 contre Task Force 250 et Freedom 250), le grand
    spectacle de l'été, une fête partisane, la bataille du récit (Smithsonian, jardin des héros, arc, Douglass), ce que révèle
    l'anniversaire (fierté, Charles III)), mêmes 10 mots, article sur Charles III et 3 sources ; pas de sujet de concours. Nouvelle image
    `250ans-smithsonian.webp` (Commons, Oficial K, CC BY-SA 4.0). Faits écrits de mémoire, à revérifier : votes du 2 et du 4 juillet 1776,
    traité de Paris de 1783, composition et projets de la commission America250, Douglass le 5 juillet 1852, Juneteenth férié depuis 2021,
    Charles III descendant de George III.
    **Les trois autres grands sujets refaits au même format le 18 décembre 2026** (« fais pour les autres sujets du moment »), écrits à la
    main, FR et EN, mêmes 10 mots que les anciennes fiches, pas de sujet de concours. **« La guerre en Iran »** (`sujets/la-guerre-en-iran.html`) :
    47 ans d'hostilité, une guerre en trois temps, qui décide de la guerre (Constitution, loi de 1973, votes de 2026), une guerre impopulaire,
    son prix, l'Amérique face au monde ; nouvelles images `iran-otages-1979`, `iran-ormuz-iss`, portraits de Kaine et Vance. **« L'Amérique
    inabordable »** (`sujets/l-amerique-inabordable.html`) : le mot devenu politique, se loger, se soigner, étudier, essence, droits de douane
    et taux, le coût de la vie dans les urnes ; portrait officiel de Trump (`inabordable-portrait-trump`). **« La Coupe du monde 2026 »**
    (`sujets/la-coupe-du-monde.html`) : le plus grand Mondial, le soccer en Amérique, le prix des billets, qui peut entrer, le Mondial de
    Donald Trump, le bilan (dont le projet d'Infantino à 20 milliards) ; images `coupedumonde-bureau-ovale` (Maison-Blanche, domaine public) et
    `coupedumonde-portrait-infantino` (Bryan Berlin, CC BY-SA 4.0). Faits écrits de mémoire, à revérifier : crise des otages (52 otages,
    444 jours), accord de Vienne et sortie de 2018, Soleimani, frappes du 22 juin 2025, dernière déclaration de guerre en 1942, inflation de
    9,1 % en juin 2022, shutdown de 43 jours à l'automne 2025, bourse Pell, arrêt de 2023 sur l'effacement de la dette étudiante, victoire
    de la candidature commune en 2018 face au Maroc, stade Azteca (1970, 1986), MLS créée en 1996, quatre titres mondiaux de l'équipe
    féminine américaine, finale au MetLife Stadium.
    **Grands sujets hispanophones, refaits le 19 décembre 2026** (demande du propriétaire : les anciens étaient « trop précis ») : huit cours
    complets au même format que l'anglais, en français et en espagnol (bouton FR / ES dans la barre, identifiants préfixés `es-`, flashcards dans le
    paquet `civi-espagnol`), écrits à la main dans `deuxieme_annee/langues/espagnol/sujets/` (images `sujets/images/<préfixe>-*.webp`) : les
    législatives du 29-N, la droitisation de l'Amérique latine, la crise migratoire, le Venezuela après Maduro, la tentation Bukele, la crise du
    logement en Espagne, Cuba à bout de souffle, l'Amérique latine face à Trump. **« La crise migratoire en Espagne » réécrite le 22 décembre 2026 à la demande du propriétaire** (`la-crise-migratoire.html`, même nom, FR / ES, même méthode que les cours d'anglais réécrits : titres de sous-parties en thèses, paragraphes courts, fond historique et recherche web au-delà des articles du site, légendes sans « image du site ») : 6 chapitres (d'un pays de départ à un pays d'accueil ; ce qu'on voit et ce qu'on ne voit pas ; les Canaries, la route atlantique, avec les mineurs seuls ; Ceuta et Melilla ; régulariser ou durcir ; l'Europe et le prochain gouvernement), 10 mots, article d'El Hierro et 3 sources testées (La Moncloa, RTVC, BBVA Research). Chiffres vérifiés par recherche : arrivées irrégulières en Espagne 56 800 en 2023, 64 019 en 2024, 36 775 en 2025 et 53 115 au 15 décembre 2026 ; Canaries 46 843, 17 788 et 31 668 ; novembre 2026 record à 15 754 contre 14 976 en octobre 2023 (bilans du ministère de l'Intérieur) ; premier semestre 2026 par territoire (Euronews d'après l'Intérieur) ; régularisation du 16 avril au 30 juin 2026 : 1 174 978 demandes, 609 737 dossiers traités, 159 097 affiliés (La Moncloa, 2 juillet) ; 2005 : 576 506 personnes (elDiario.es) ; Banco de España : +1,7 point de PIB par an de 2022 à 2025, +0,5 par habitant ; pacte européen appliqué le 12 juin 2026 ; règlement retours adopté le 1er octobre (Espagne seule contre) ; décret-loi 2/2025 sur la répartition des mineurs. Les sans-papiers arrivés par avion : réponse du gouvernement au Sénat rapportée par The Objective (pas de chiffre officiel). À revérifier (de mémoire) : départs des années 1960, part des étrangers de plus de 10 % vers 2010, Ceuta et Melilla « espagnoles depuis plusieurs siècles », le Maroc qui les revendique, l'appui de l'Espagne au plan d'autonomie marocain en 2022, la Règle de Dublin qui pèse sur les pays du Sud, la crise de mai 2021 (6 000 à 8 000 entrées selon les sources). Sources contradictoires : 83 ou 88 morts à Ceuta (le cours écrit « plus de 80 ») ; 72 000 entrées (Intérieur) contre 60 000 à 70 000 (autres décomptes). Photos : l'entrée à Ceuta, la visite du roi et la marche de Madrid viennent d'articles du site, crédits inconnus ; Almería vue de l'espace et Arguineguín viennent de l'ancien cours ; la clôture ne dit pas si c'est Ceuta ou Melilla. L'ancienne version (21 décembre) disait : (`la-crise-migratoire.html`, même nom : population INE, régularisation de 2026, Canaries, Ceuta et Melilla, crise politique et législatives du 29-N, règlement européen sur les retours ; faits tirés des articles du site, de l'INE, de La Moncloa et de RTVC ; à revérifier : régularisation de 2005 et sans-papiers arrivés surtout par avion (ancien cours), négociation PP-Vox bloquée sur la « remigración », 17 % et 0,7 % de Marlaska et lettre des 22 pays (articles), 83 morts au 4 août contre 88 selon la Délégation, chiffres provisoires des arrivées aux Canaries, chômage des jeunes marocains d'environ 37 % ; photos d'articles du site, crédits inconnus). Liste et rangement dans les pages pays : `SUJETS` et `SUJ_PAYS` de
    `outils/civi-express/espagnol.py`, puis `pages.py espagnol`. Faits écrits de mémoire (histoire du chavisme, de Cuba, du Salvador, de la
    doctrine Monroe, chiffres de Milei, de l'immigration en Espagne, du logement) et licences de quelques photos à revérifier : liste dans la
    réponse de la session du 19 décembre 2026. Deux articles du site se trompent : `kast-politique` (Kast élu à 58,2 % le 14 décembre 2025, pas
    52,4 %) et `asfura-politique` (Asfura élu face à Nasralla, pas face à Xiomara Castro).
  - **Fiches de pays : générateur `outils/civi-express/fiche.py`** (6 décembre 2026). Une fiche = un module `outils/civi-express/fiches/<nom>.py`
    (`FICHE` : slug, surlignage, images, mots, article, sources, `site` ; `TEXTE['fr']` et `TEXTE['en']`). `fiche.py <nom> --toile <fr|en> <sortie.dc.html>
    --blobs blobs.json` écrit la planche de la toile (images envoyées en assets) ; `fiche.py <nom> --site` écrit la page du site
    `<pays>/<slug>.html` d'après `outils/civi-express/gabarit-fiche.html` (même page que les fiches de `sujets/` : interrupteur FR / EN, flashcards).
    Toile des fiches des États-Unis : **« Civi anglophone · fiches des États-Unis »**, https://claude.ai/artifact/DdV1sdLctdTX7SRzBXknW9 (demande
    du propriétaire : une toile propre, l'ancienne est trop chargée). **Fiche 01 « L'indépendance et les Pères fondateurs » en ligne**
    (6 décembre 2026, gratuite) : elle est « À la une » de l'index et de la page États-Unis (`une` dans `pages.py` = dernière fiche faite,
    `une_texte` pour la phrase de l'index). Gratuité : `FICHES_CIVI_GRATUITES` de `auth.js` (fiche n° 1 de chaque pays, toutes langues).
    **Fiche 01 refaite en « cours complet » le 22 décembre 2026** (demande « faisons la civi anglophone, commence par la fiche 1 » : les
    fiches des pays passent une à une du format express au format des grands sujets, sur demande, `fiche.py --site` refuse celles qui sont refaites :
    `REMPLACEE`). Même page, même adresse, **écrite à la main** par `python3 outils/civi-express/cours/bati.py <module>` (module de contenu dans le
    même dossier, ici `independance.py` : `META`, `HERO`, `CHAPS`, `MOTS`, `ARTICLE`, `SOURCES`, textes en couples (fr, en) ; la page doit exister, le script reprend
    sa barre et ses balises `og:` et la réécrit entière, ne pas la modifier à la main). Mêmes règles que les grands sujets (6 chapitres de 3 sous-parties à titre-thèse,
    paragraphes de 60 à 80 mots, bouton FR / EN dans la barre, 10 mots, article du site, 3 sources, « À retenir » centré, aucune carte qui répète un chiffre
    du texte voisin, légendes honnêtes sans « image du site »). **Équilibre** : mesurer pour chaque chapitre « bas du texte moins bas de la colonne de
    côté » à 1280 px (cible −30 à +60) ; les photos de la colonne de côté sont toujours cadrées en 3:2 par le CSS (recadrer l'image elle-même pour choisir le cadrage), une
    carte `pers` fait au moins 88 px (4 lignes de légende : 108 px), une carte de données environ 170 px (2 lignes) à 230 px (3 lignes). Fiche 01 : 6 chapitres (treize colonies et
    négligence salutaire, de l'impôt à la rupture 1765-1775, 1776 et la Déclaration, la guerre jusqu'à Yorktown et au traité de Paris, Washington et la Confédération et la naissance
    des partis, l'esclavage et les exclus et l'héritage disputé), ancien article « No Kings » gardé, 10 mots inchangés (les cartes de flashcards restent). Photos neuves (domaine
    public, Wikimedia Commons) : « Join, or Die » (Franklin, 1754), gravure de Paul Revere (1770, recadrée), traversée du Delaware (Leutze, 1851, légende : le drapeau étoilé n'existait pas
    encore), Washington remet sa commission (Trumbull) ; supprimées : `independance-no-kings.webp` et le portrait de Paine, plus utilisés. **Faits vérifiés par recherche le 22 décembre 2026** :
    Tea Act (thé moins cher, taxe de Townshend gardée, 342 caisses le 16 décembre 1773), loyalistes (un cinquième des colons selon NPR, 15 à 30 % selon les historiens ; 60 000 à 100 000 partis),
    morts de la guerre (plus de 25 000 en service selon Peckham, dont environ 17 000 de maladie ; non repris dans le cours), démission de Washington à Annapolis le 23 décembre 1783 et mot de
    George III rapporté par le peintre Benjamin West (source de seconde main : « aurait dit »), Articles de la Confédération sans pouvoir de lever l'impôt et révolte de Shays (1786-1787). **De mémoire, à revérifier** :
    la loi du timbre de 1765 et son abrogation en 1766 (Declaratory Act), les taxes de 1767 et la fusillade de Boston (cinq morts), les lois « intolérables » de 1774 et le premier Congrès continental, Lexington
    et Concord le 19 avril 1775, vote du 2 juillet et adoption du 4 juillet 1776, statue du roi abattue à New York le 9 juillet, Saratoga (octobre 1777), alliance française de février 1778, entrée de l'Espagne et
    des Pays-Bas, bataille des caps de Virginie, Trenton (26 décembre 1776), traité de Paris du 3 septembre 1783 et frontière au Mississippi, Manchester et Birmingham sans député avant 1832 (retiré du cours),
    proclamation de 1763 et armée maintenue en Amérique, plan d'union rejeté en 1754, vote réservé aux hommes blancs propriétaires dans la plupart des États, lettre d'Abigail Adams de mars 1776, mot de la
    Déclaration sur les « sauvages impitoyables », Tea Party de 2009, comédie musicale *Hamilton*. Correction : l'ancienne fiche disait « la majorité » des esclaves de Mount Vernon hors du testament ; ils sont 153 sur
    317 (près de la moitié). Les Premium et la gratuité ne changent pas (première fiche des États-Unis).
    **Fiche 02 « L'esclavage et la guerre de Sécession » en ligne** (6 décembre 2026, Premium, module `fiches/esclavage.py`, images
    `etats-unis/images/esclavage-*.webp`) : elle est à son tour « À la une » (`une={'us': 2}` dans `pages.py`). Ordre de travail : planche FR sur
    la toile, validation, puis anglais, page du site et mise en ligne ; garder le module dans le dépôt dès la planche FR (un redémarrage du
    conteneur efface le scratchpad). Les images de la toile se récupèrent avec `read_asset` (blobs).
    **Fiche 02 refaite en « cours complet » le 22 décembre 2026** (même méthode que la fiche 01 : `python3 outils/civi-express/cours/bati.py esclavage`, module
    `outils/civi-express/cours/esclavage.py`, ancien module marqué `REMPLACEE`). 6 chapitres : le coton fait de l'esclavage une richesse ; un pays qui se coupe en deux (Ouest, fugitifs, Kansas, Dred Scott) ;
    1860-1861 la sécession pour l'esclavage ; une guerre qui change de but (émancipation, soldats noirs) ; une liberté sans égalité 1865-1877 (arrêt à 1877, la suite est la fiche 03) ; une mémoire qui divise encore
    (Cause perdue, monuments, Arlington, Fort Bragg, President's House). Cartes de données : esclaves aux recensements, 14e amendement aujourd'hui (arrêt du 30 juin 2026, article « birthright citizenship » gardé), sondage Pew de 2011.
    Portraits ajoutés (domaine public) : Jefferson Davis, Robert E. Lee, Hiram Revels, Braxton Bragg ; photos neuves : « Slaves Waiting for Sale » d'Eyre Crowe (1861), « A Ride for Liberty » d'Eastman Johnson (vers 1862).
    Noms de fichiers Commons trouvés par l'agent de lecture web (la recherche de Commons est bloquée) : `Crowe-Slaves Waiting for Sale - Richmond, Virginia.jpg`, `A Ride for Liberty -- The Fugitive Slaves (recto) Eastman Johnson.jpg`.
    **Vérifié par recherche le 22 décembre 2026** : commerce intérieur de 800 000 à un million de personnes (Walter Johnson, Fogel et Engerman), interdiction de la traite en 1808, proclamation d'émancipation limitée aux régions en rébellion,
    Black Codes de 1865-1866, 14e amendement (1868), 15e (1870), Revels sénateur en 1870, compromis de 1877, valeur des esclaves en 1860 (environ 3 milliards de dollars, estimations de 2,7 à 4 ; non repris), sondage Pew de 2011 (48 % droits des États, 38 % esclavage, 9 % les deux),
    discours de Stephens (21 mars 1861). **De mémoire, à revérifier** : recensements de 1820 (1 538 022) et de 1840 (2 487 355), égreneuse de 1793, Nouvelle-Orléans premier marché, loi de 1850 sur les fugitifs, *La Case de l'oncle Tom* (1852),
    compromis du Missouri (1820) et de 1850, Kansas-Nebraska (1854), Dred Scott (1857, contenu de l'arrêt), élection de 1860 (nom absent du bulletin dans dix États), sept États partis avant l'investiture et quatre après Sumter, quatre États frontaliers,
    Antietam (1862), Gettysburg (juillet 1863), Fort Monroe (mai 1861), Sherman et la terre annulée par Johnson (cité par une seule source), Ku Klux Klan, élection de 1876, base Fort Bragg nommée en 1918 d'après Braxton Bragg, 54e du Massachusetts (solde),
    Douglass et Tubman (dates des portraits). Chiffres de l'ancienne fiche repris : recensement de 1860 (carte), 61 % du coton (texte, « plus de 60 % »), 179 000 soldats noirs (« près de 180 000 »), plus de 600 000 morts.
    **Fiche 03 « La ségrégation (Jim Crow) » en ligne** (6 décembre 2026, Premium, module `fiches/segregation.py`, images
    `etats-unis/images/segregation-*.webp`) : faite et mise en ligne directement à la demande du propriétaire (« à faire et à mettre en
    ligne »), sans planche sur la toile ; « À la une » (`une={'us': 3}`). Photos Commons : la recherche par l'API est souvent bloquée (429),
    la page `Special:MediaSearch` et les pages `File:` répondent, puis télécharger l'original sur upload.wikimedia.org avec des pauses.
    **Fiche 03 refaite en « cours complet » le 22 décembre 2026** (même méthode que les fiches 01 et 02 : `python3 outils/civi-express/cours/bati.py segregation`, module
    `outils/civi-express/cours/segregation.py`, ancien module marqué `REMPLACEE`, page `la-segregation-jim-crow.html`). 6 chapitres : 1877, le Nord laisse faire le Sud (compromis, Rédempteurs, Jim Crow de Thomas Rice) ;
    la Cour suprême donne sa caution (Plessy, « séparés mais égaux », Sweatt) ; le vote confisqué (plan du Mississippi, grand-père de Louisiane, Wilmington) ; la terreur et la fuite vers le Nord (Wells, Grande Migration,
    clauses restrictives) ; le démantèlement 1954-1965 (Brown, Till, Montgomery, Selma, Civil Rights Act, Voting Rights Act) ; une ségrégation qui ne dit plus son nom (écoles de Rankin, arrêt Callais, élus noirs, Bottoms).
    Cartes de côté : élection de 1876, Sweatt (Houston contre Austin), électeurs de Louisiane, lynchages (EJI), élus noirs à la Chambre. Les chiffres de Mississippi (6,7 % puis 59,8 %) et de la Grande Migration (6 millions)
    de l'ancienne fiche ne sont plus dans le cours (colonnes trop longues). Photos neuves (Commons, domaine public, noms trouvés par l'agent de lecture web) : Hayes, Marshall et Nabrit devant la Cour suprême en 1954
    (`George Edward Chalmer Hayes, Thurgood Marshall, and James Nabrit in 1954 winning Brown case.jpg`, date exacte non lue), portrait de Rutherford Hayes (`President Rutherford Hayes 1870 - 1880 Restored.jpg`), portrait de Keisha Lance Bottoms
    (`Keisha Lance Bottoms.jpg`, « Official portrait, 2022 », auteur et licence non lus : à vérifier). Aucune photo de Plessy n'existe (le propriétaire de la fiche n'en a pas mis). Faits de l'ancienne fiche repris (vérifiés le 15 décembre 2026).
    **De mémoire, à revérifier** : les « Rédempteurs », la séparation qui ne marque aucune infériorité sauf si les Noirs la ressentent ainsi (opinion de Plessy), le test d'interprétation de la Constitution au Mississippi, la clause du grand-père (avant 1867),
    la date du retrait de Rankin (« fin juillet 2026 » : l'article est du 30 juillet), le titre de « Red Shirts » à Wilmington, des États qui ferment leurs écoles après Brown, « près de 58 % » de Noirs au Mississippi, Hayes président de 1877 à 1881.
    **Fiches 04 à 10 refaites en « cours complet » le 23 décembre 2026** (demande « fais fiche 4 à 10 », même méthode que les fiches 01 à 03 :
    `python3 outils/civi-express/cours/bati.py <module>`, modules `newdeal.py`, `guerrefroide.py`, `onzeseptembre.py`, `constitution.py`, `federalisme.py`,
    `president.py`, `congres.py` ; pages `le-new-deal`, `la-guerre-froide`, `le-11-septembre`, `la-constitution`, `le-federalisme`, `les-pouvoirs-du-president`,
    `le-congres` ; anciens modules marqués `REMPLACEE`). Les mots (10 par fiche), l'article du site et les 3 sources de chaque ancienne fiche sont repris ; les
    photos sont recadrées en 3:2 sous un nouveau nom (`-2.webp`) quand l'original était vertical ou trop large, et les originaux devenus inutiles sont supprimés.
    **Piège** : avant de supprimer une image de `etats-unis/images/`, chercher ses références (`grep -rl <nom>` sur html, js, py) : `pages.py` (`IMAGES_EN`, cartes de
    l'index et de la page États-Unis : relancer `python3 outils/civi-express/pages.py anglais` puis `outils/images-partage.py`, qui remet les balises `og:` que `pages.py`
    efface) et les grands sujets (`sujets/la-guerre-en-iran.html` utilise `congres-portrait-nixon.webp`, `sujets/25-ans-apres-le-11-septembre.html` utilise `11s-bush-ground-zero`,
    `11s-pompiers-ground-zero` et `11s-statue-saddam`). Accents : New Deal vert `#1f6b4a`, guerre froide brun orangé `#b4531a`, 11 septembre bleu nuit `#243f6b`,
    Constitution brun `#7a4a1c`, fédéralisme bleu-vert `#2f6a78`, président bordeaux `#8a2a3a`, Congrès violet `#5a3d8a`.
    **Équilibre** (mesure `bas du texte moins bas de la colonne de côté` à 1280 px, FR et EN) : le texte français fait souvent 40 à 60 px de plus que l'anglais ; viser FR entre
    +20 et +60 et EN entre −30 et +30 ; ajouter ou retirer une carte ou une phrase plutôt que de changer le CSS.
    **04 Le New Deal** : 6 chapitres (crise de 1929-1932 ; Cent Jours ; CCC, WPA, TVA ; Social Security, Wagner Act, Flint ; limites ; héritage). Photos ajoutées (Commons,
    domaine public) : portraits de Pecora et de Hopkins, affiche WPA recadrée. Vérifié par recherche : Wagner Act signé le 5 juillet 1935, Banking Act du 16 juin 1933 (dépôts
    garantis à 5 000 dollars), TVA du 18 mai 1933, CCC (près de 3 millions de jeunes, 30 dollars par mois), REA du 11 mai 1935 (environ une ferme sur dix électrifiée). **De mémoire,
    à revérifier** : jeudi noir du 24 octobre 1929, banque publique de 1932 (RFC), élection de novembre 1932, investiture du 4 mars 1933 et pause bancaire, loi Glass-Steagall,
    SEC en 1934, arrêt Schechter du 27 mai 1935 (la date de l'arrêt Humphrey n'a pas pu être confirmée), recrutement de la WPA par Harry Hopkins, loi de 1938 sur le salaire minimum
    et le travail des enfants, reconnaissance du syndicat par General Motors en février 1937, Medicare et Medicaid de 1965 et discours de Reagan du 20 janvier 1981, réforme de
    l'aide sociale de Clinton en 1996, fin du chômage par les commandes de guerre.
    **05 La guerre froide** : 6 chapitres (endiguement ; peur rouge ; équilibre de la terreur ; Vietnam ; superpuissance permanente ; victoire puis traités défaits). Nouvelles
    photos : recadrages 3:2 du mur de Berlin et de la marche sur le Pentagone. Vérifié (docstring de l'ancien module) : discours de Truman du 12 mars 1947, McCarthy à Wheeling le
    9 février 1950, Têt (30-31 janvier 1968), SALT I du 26 mai 1972, SDI du 23 mars 1983, New START expiré le 5 février 2026, OTAN à Ankara. **De mémoire** : pont aérien de Berlin
    (1948-1949), télégramme de Kennan, crise de Cuba (missiles à environ 150 km de la Floride, B-59 et Arkhipov), traité de 1963, dominos, Kent State, « empire du mal », Spoutnik,
    discours d'Eisenhower de 1961, Fukuyama, début de la guerre de Corée en 1950, première guerre « limitée ».
    **06 Le 11 septembre** : 6 chapitres (la journée ; l'alerte ignorée ; union nationale et Afghanistan ; Irak ; ère Obama ; vingt ans après). Périmètre : rien du Patriot Act, de
    Guantánamo, de la JASTA ni de la section 702 (fiche d'actualité « 25 ans après »). Nouvelle photo : évacuation de Kaboul, août 2021 (Commons, nom trouvé par l'agent de lecture
    web, 19 août 2021 d'après le nom de fichier `Operation Allies Refuge 210819-F-DT970-0040.jpg`, auteur et licence non lus). **De mémoire** : « mur » entre la CIA et le FBI,
    directeur du renseignement national fin 2004 et « plus grande réorganisation depuis 1947 », Massoud tué le 9 septembre, armée afghane effondrée « en quelques jours »,
    frappes au titre de l'autorisation de 2001 en Syrie, au Yémen et en Somalie, Gander et l'opération Yellow Ribbon, retrait d'Afghanistan achevé en août 2021.
    **07 La Constitution** : 6 chapitres (texte bref ; séparation des pouvoirs ; droits ; révision ; interprétation ; débats actuels). Rien de la Convention de Philadelphie ni des
    trois cinquièmes (fiche 01), de Marbury ni d'Obergefell (fiche 11). **De mémoire** : texte de l'article V (deux tiers et trois quarts), 10e amendement, 14e amendement de 1868, 19e de
    1920, 26e de 1971, 27e de 1992, IEEPA de 1977 (loi d'urgence), Miranda de 1966, Scalia juge de 1986 à 2016, formule « Si les hommes étaient des anges » (Fédéraliste n° 51).
    **08 Le fédéralisme** : 6 chapitres (pouvoir partagé ; laboratoires ; argent fédéral ; Cour suprême ; arme partisane ; un pays, cinquante politiques). Nouvelles photos : recadrages
    3:2 du Capitole du Texas, du dispensaire de Denver, de Reagan et Michael Jackson, de la manifestation de Dobbs. **De mémoire** : formule de Brandeis de 1932, Goodridge de
    novembre 2003, légalisation du cannabis en 2012, 23 États sans peine de mort, loi de 1984 sur l'âge de l'alcool et South Dakota v. Dole de 1987, Wickard de 1942, Lopez de 1995,
    Murphy de 2018, Dobbs du 24 juin 2022, loi de 1878 (Posse Comitatus). Eagle Pass : le 22 janvier 2024, 5 voix contre 4 (vérifié).
    **09 Les pouvoirs du président** : 6 chapitres (exécutif fort sans les clés de l'État ; guerre sans déclaration ; présidence impériale ; décrets ; exécutif unitaire ; changements de
    mains). **De mémoire** : investiture de Washington le 30 avril 1789, 11 déclarations de guerre (dernière en 1942), Corée en 1950, loi sur les pouvoirs de guerre de novembre 1973 (48 heures
    et 60 jours), Youngstown de 1952, Watergate de 1972 à 1974, 22e amendement de 1951, quatre procès en destitution sans condamnation.
    **10 Le Congrès** : 6 chapitres (deux chambres ; bourse ; Sénat ; surveillance ; effacement ; paralysie). **De mémoire** : compromis du Connecticut (16 juillet 1787, 5 contre 4,
    vérifié), 435 représentants et 100 sénateurs, 17e amendement (1913), seuil de clôture abaissé en 1975, Sherman seul signataire des quatre documents fondateurs, Butterfield le
    16 juillet 1973, 27 contre 11 à la commission judiciaire (27 juillet 1974), loi budgétaire du 12 juillet 1974, Tonkin (88 contre 2 et 416 contre 0, CFR). Nouvelles photos : recadrages
    3:2 du Sénat de 1867, de Mesa Verde, de Monsieur Smith, de l'enquête de 1974 et du Tonkin.
    **Fiche 11 « La Cour suprême » refaite en « cours complet » le 23 décembre 2026** (module `outils/civi-express/cours/coursupreme.py`, page `la-cour-supreme.html`, ancien module `fiches/coursupreme.py` marqué `REMPLACEE`, accent prune `#6f2a62`).
    6 chapitres : un pouvoir que la Constitution n'a pas écrit (Marbury, Fédéraliste n° 78, Cooper v. Aaron) ; neuf juges nommés à vie ; des nominations devenues un combat de camp (Bork, Garland, Barrett, obstruction supprimée en 2017) ;
    une Cour qui tranche ce que les élus évitent (Loving, Obergefell, Kim Davis) ; une majorité qui défait des arrêts établis (Bakke, Grutter, SFFA, Chevron et Loper Bright, urgences et Trump v. CASA) ; une crise de légitimité (Gallup, Thomas et Crow, code de 2023, réformes, 1937).
    Périmètre tenu : rien de Brown ni de Dred Scott (fiches 02 et 03), de Heller et Miranda (07), de Dobbs et Lopez (08), de Trump v. United States, Learning Resources et Slaughter (09). Nouvelles images (recadrages 3:2) : `cour-salle-audience-2`, `cour-marshall-2`, `cour-obergefell-2015-2` ; supprimées : `cour-obergefell-2015`, `cour-marshall`, `cour-portrait-marshall` (`cour-salle-audience.webp` reste, carte de `pages.py`).
    **Vérifié par recherche le 23 décembre 2026** : SCOTUSblog du 13 octobre 2026 (urgences : 19 demandes accordées sur 21 en 2024-2025, 5 sur 9 en 2025-2026, 18 sur 36 demandes sérieuses), Gallup (mariage mixte : 4 % en 1958, 94 % en 2021 ; mariage de même sexe : 68 % en mai 2025), Deseret News du 5 novembre 2026 (Alito reste jusqu'à la fin de la session de juin 2027, démocrates à la tête du Sénat en janvier 2027, Thomas le plus long mandat de l'histoire en mai 2028, mot de Schumer rapporté d'après le New York Times) ; ProPublica, Garland, Barrett, Grutter / SFFA, Kim Davis (déjà vérifiés le 16 décembre).
    **De mémoire, à revérifier** : nombre de juges aux lois de 1789, 1807, 1863, 1866 et 1869 ; citation de Marshall dans Marbury (traduite) ; Fédéraliste n° 78 (1788) ; Eisenhower envoyant l'armée à Little Rock (1957) et Cooper v. Aaron (1958) ; vote de Bork (rejeté en 1987) et de Scalia (98 contre 0), Ginsburg (96 contre 3) ; obstruction supprimée pour la Cour en 2017 ; Loving (mariage de 1958, 16 États concernés en 1967) ; Kennedy nommé en 1988 après Bork ; Chevron (1984, compagnie pétrolière contre l'agence de l'environnement) et Loper Bright (28 juin 2024) ; Trump v. CASA (27 juin 2025, 6 contre 3) ; durée moyenne de 15 puis 26 ans (Calabresi et Lindgren) ; approbation de 58 % à l'été 2020 ; Douglas (plus de 36 ans, 1939-1975) ; Gorsuch assermenté le 10 avril 2017, siège de Scalia vacant 422 jours (calculé) ; plan de Roosevelt du 5 février 1937 (photo : portrait de la fiche 04).
    Âges de 2026 : Alito 76 ans, Thomas 78 ans (articles de CBS News et du Deseret News, qui diffèrent d'un an pour Thomas selon leur date).
    **Fiches 12 à 15 « cours complet » refaites le 23 décembre 2026** (demande « fiche 12 a 15 », même méthode : `python3 outils/civi-express/cours/bati.py <module>`, modules `election.py`, `argent.py`, `vote.py`, `polarisation.py` ; anciens modules marqués `REMPLACEE`). Mots, article du site et 3 sources de chaque ancienne fiche repris ; originaux d'images supprimés après `grep` quand plus rien ne les citait (les cartes de `pages.py` gardent `elec-file-brooklyn`, `argent-k-street`, `vote-panneau-madison`, `polar-heros`). Une carte `lignes` accepte maintenant des valeurs `(fr, en)` (patch de `bati.py`). Accents : élection vert olive `#5b6e14`, argent ocre `#8a6a14`, vote bleu `#1f6fa5`, polarisation prune `#a3286a`.
    **12 L'élection présidentielle et le collège électoral** : 6 chapitres (des intermédiaires ; quelques États ; les primaires ; collège contre vote populaire ; certification ; réformer ou contourner). Périmètre : rien de Dobbs ni de la Cour (11), rien du Capitole en détail ailleurs. Photo de héros gardée en portrait (le recadrage 3:2 coupait la pancarte « Vote here »). Nouvelles images : portraits de Humphrey (USIA) et de Clinton (Département d'État), tous deux domaine public. **Vérifié par recherche** : Gallup de septembre 2024 (58 % pour un amendement du vote populaire, 39 % contre ; républicains 32 %, indépendants 60 %), pacte interétatique (222 grands électeurs, Virginie en avril 2026), Iowa premier pour les républicains en 2028 (RNC, 10 septembre 2026), Caroline du Sud première chez les démocrates (DNC, 22 janvier 2028). **De mémoire, à revérifier** : 23e amendement (1961) et décompte 538 = 435 + 100 + 3, habitants par grand électeur (Wyoming 192 000, Vermont 214 000, Texas 729 000, Californie 732 000, calculés d'après le recensement de 2020), les cinq présidents élus avec moins de voix (1824 et 1876 compris), investiture le 20 janvier, débats de 1787 et Fédéraliste n° 68, États pivots de 2024, 22 000 voix du Wisconsin en 2016, sept grands électeurs rebelles de 2016, histoire de l'Iowa et du New Hampshire. Le total du pacte (61 ou 71 grands électeurs selon les sources après 2026) n'est pas repris.
    **13 L'argent en politique et le lobbying** : 6 chapitres (Watergate, Citizens United et super PACs, grands donateurs, lobbying et porte tournante, petits dons, réformes impossibles). **Vérifié par recherche** : question 1 du Maine (novembre 2024, 74,9 %, plafond de 5 000 dollars) annulée par un juge fédéral le 15 juillet 2025 (*Dinner Table Action v. Schneider*), appel devant la 1re cour d'appel sans décision trouvée (le cours le dit). **De mémoire, à revérifier** : coût de 5,7 Md$ des midterms de 2018 (OpenSecrets), loi de 1974 et affaire des valises d'argent, McCain-Feingold (2002) et McCutcheon (2014), règles de cadeaux de 2007, pas de temps d'antenne gratuit, financement public marginal et refus d'Obama en 2008, don moyen de 27 dollars de Sanders, naissance d'ActBlue. Photos : Musk au Bureau ovale (Maison-Blanche, domaine public), Abramoff (Madeleine Ball, CC BY-SA 2.0), pancarte de 2010 (Ken Mayer, CC BY 2.0), K Street (Erifnam, CC BY-SA 3.0), Obama à Fort Wayne (Wendy Piersall, CC BY 2.0) : attribution exigée pour les CC BY et CC BY-SA.
    **14 Le droit de vote et le découpage des circonscriptions** : 6 chapitres (chaque État organise le vote ; règles changées depuis 2013 ; les élus dessinent leurs électeurs ; 2025 la guerre des cartes ; privés de vote par une condamnation ; faciliter ou durcir). Périmètre : le VRA 1965, Selma, Callais et Rankin restent à la fiche 03. **De mémoire, à revérifier** : *Reynolds v. Sims* (1964), participation de 66,8 % en 2020 (Census), loi Motor Voter (1993) et HAVA (2002), *Crawford v. Marion County* (2008), Oregon tout par correspondance depuis 1998, rareté de la fraude en personne, 15e amendement (1870), vote 5 contre 4 de *Rucho* (Ballotpedia). Portrait de Warren (Commons, « Earl Warren.jpg », portrait officiel, licence non lue).
    **15 La polarisation démocrates / républicains** : 6 chapitres (partis triés depuis 1948 ; Congrès en deux blocs ; mépris de l'autre camp ; fracture territoriale ; violence politique ; système qui récompense le combat). Rien des médias (fiche 41), de la guerre culturelle (33), du shutdown (10), du 6 janvier ni du gerrymandering (14). Faits de l'ancienne fiche conservés (Pew 1994 et 2022, Pew sur l'immoralité, Gallup d'août 2025 et du 30 novembre 2026, Pew du 23 juillet 2026, UC Davis de juin 2026, police du Capitole 9 474 puis 14 938 cas, Bishop 1976 et 2004). Photos recadrées en 3:2 sous un nom en `-2` ; les originaux sont supprimés. **De mémoire, à revérifier** : élection de 1964 (Arizona et cinq États du Grand Sud), 1994 (Chambre républicaine pour la première fois en quarante ans), couleurs de 2000, tentative d'assassinat de Butler (13 juillet 2024), loi sur les infrastructures de 2021 (19 sénateurs républicains), Obamacare du 23 mars 2010 sans voix républicaine, Reagan et O'Neill en 1983, discours de Zell Miller en 1992 et 2004 (NPR, AJC), note GOPAC de 1990. Contestation connue : la méthode de Bishop (Abrams et Fiorina).
    **Fiches 16 à 20 « cours complet » refaites le 23 décembre 2026** (demande « fiches 16 à 20 », même méthode, modules `religion.py`, `reve.py`, `pauvrete.py`, `immigration.py`, `frontiere.py` ; anciens modules marqués `REMPLACEE`). Mots, article du site et 3 sources conservés (sources recalées : fiche 16, la source PBS devient la Constitution Center du 17 décembre 2026). Accents : religion terracotta `#b0552a`, rêve américain bleu-vert `#1f7a8c`, pauvreté brique `#9c3d2e`, immigration vert `#2d6a4f`, frontière bleu acier `#3d5a80`. Images recadrées en 3:2 sous un nom en `-2`, originaux supprimés après `grep` (les cartes de `pages.py` gardent `relig-heros`, `reve-americain-maison-tourbe`, `reve-americain-mere-migrante`, `immigration-loi-1965`, `immigration-mur-tijuana`). Équilibre : une fiche à 3 cartes de côté par chapitre ; en cas d'écart FR / EN, raccourcir le texte français ou allonger l'anglais d'une phrase, jamais le CSS.
    **16 La religion et la politique** : 6 chapitres (séparation ; religion civile ; école ; droite religieuse ; fracture des partis ; nationalisme chrétien). **Nouveau fait vérifié le 23 décembre 2026** : le 14 décembre 2026, la Cour suprême refuse d'examiner les recours contre les lois du Texas (SB 10, *Nathan v. Alamo Heights ISD*, n° 26-257) et de la Louisiane (HB 71, *Brumley v. Roake* ou *Roarke*, nom écrit de deux façons selon les sources, n° 25-1360 ; *Dier v. Landry*, n° 26-256) sur les Dix Commandements en classe, sans aucune opinion écrite (Constitution Center, 17 décembre ; EdWeek, 14 décembre ; Axios répond 403) ; le cinquième circuit avait validé la loi texane le 21 avril 2026 par 9 voix contre 8 (juge Duncan, dissidence de la juge Ramirez) en jugeant *Stone v. Graham* (1980) dépassé par *Kennedy v. Bremerton* ; l'affaire de l'Arkansas (*Stinson v. Fayetteville*, huitième circuit, plaidée en septembre 2026) est la plus probable pour remonter ; Alabama (affichage obligatoire à partir du 1er janvier, avec des textes historiques), Tennessee (permissif, depuis le 1er juillet 2026), Ohio (loi votée par la Chambre le 2 décembre). **De mémoire, à revérifier** : « mur de séparation » repris par la Cour suprême en 1879 et en 1947, Bellah (1967), serment de 1892, devise sur les pièces depuis 1864, le test « Lemon » de 1971, *Engel* (Frankfurter et White ne participent pas : vérifié), verdict de Scopes (annulé « pour vice de forme » : de mémoire), Moral Majority fondée en 1979, Gorsuch auteur de l'arrêt *Bremerton* (vérifié), Madison principal rédacteur du premier amendement, King co-pasteur d'Ebenezer (non repris). Photos : Falwell (Liberty University, CC BY-SA 3.0, attribution exigée), le Capitole d'Austin (légende de l'ancienne fiche), Gorsuch et Madison réutilisés. Sur l'image de partage, le titre passe un peu sur le monument.
    **17 Le rêve américain** : 6 chapitres (égalité des chances ; self-made man ; maison en banlieue ; ascenseur social ; coût de la vie ; réponses des deux camps). Vérifié par l'ancienne fiche (Chetty 2016 et Lampman 2015, AP-NORC d'avril 2026, NAR de novembre 2026, Trump accounts, Dell 6,25 Md$). **De mémoire** : Homestead Act (160 acres, cinq ans), crise de 2008 (Lehman le 15 septembre), FHA des années 1930, GI Bill de 1944, les noms Michael et Susan Dell, les Américains tolèrent davantage les inégalités que les Européens (Alesina), « plus de la moitié » des enfants de 1984 en dessous de leurs parents (Chetty : cohorte 1940 contre 1984), Midwest industriel (Michigan et Illinois d'après Chetty), Franklin « archétype du self-made man ». Hoover, Franklin et Douglass réutilisés ; Chetty 420 px (faible définition).
    **18 La pauvreté et les inégalités** : 6 chapitres (guerre contre la pauvreté et seuil de 1963 ; travailleurs pauvres ; aide soupçonnée ; crédit pour enfant de 2021 ; obligations de travail depuis 2025 ; richesse concentrée et filet de santé). Faits de l'ancienne fiche (Census du 15 septembre 2026, HHS 2026, Fed 2e trimestre 2026, KFF d'octobre 2026, PBS du 13 octobre 2026, Mamdani du 12 mai 2026). **De mémoire** : discours du 8 janvier 1964, EITC de 1975 signé par Ford (portrait `logement-portrait-ford`), premiers chèques du 15 juillet 2021 (300 dollars par enfant de moins de 6 ans), « welfare queen » de 1976, salaire minimum fédéral gelé depuis 2009 (vérifié par l'ancienne fiche). Ehrenreich (Wikimedia, David Shankbone, CC BY-SA 2.5, attribution exigée) ; Orshansky en faible définition (500 px).
    **19 L'immigration** : 6 chapitres (terre d'accueil ; porte sélective ; loi de 1965 ; sans-papiers ; expulsions de masse depuis 2025 ; solde négatif et surveillance). Faits de l'ancienne fiche (Pew, DHS du 12 novembre 2026, Brookings de décembre 2026, Alien Enemies Act, CBP Home, Minneapolis). **Recherche du 23 décembre 2026** : opération « Metro Surge » au Minnesota (plus de 3 000 agents fédéraux de décembre 2025 à février 2026, Homan annonce sa fin en février 2026) ; aucun nouvel arrêt trouvé sur l'Alien Enemies Act en 2026. **De mémoire** : lois de 1790 (« Blancs libres »), 1882 et 1924, IRCA de 1986 (2,7 millions de régularisés), plafond de 120 000 puis de 20 000 par pays (1976), entrée en vigueur de la loi de 1965 en 1968, Zangwill 1908 (Roosevelt dédicataire : vérifié), Edward Kennedy et la promesse de 1965 (paraphrasée), emploi des immigrés (agriculture, bâtiment, services : connaissance générale). Photos : Theodore Roosevelt par les frères Pach (Commons, domaine public) ; Lazarus en 285 px.
    **20 La frontière avec le Mexique** : 6 chapitres (guerre de 1846 ; braceros ; ALENA et Gatekeeper ; mur symbole ; asile et fermeture ; commerce et argent). Faits de l'ancienne fiche (Guadalupe Hidalgo 38 contre 14, Secure Fence Act 80 contre 19, 453 miles, GAO, Wetback 1954, proclamation du 4 juin 2024, Big Bend, Axios du 17 novembre 2026, WOLA, Pew du 2 février 2026). **Recherche du 23 décembre 2026** : procédures de Big Bend (recours de propriétaires du 14 septembre devant un tribunal de Washington, dérogation du 9 juin du secrétaire Mullin, injonction d'un juge texan qui doit expirer) ; non repris dans le cours, qui s'en tient à la décision rapportée par AP le 9 novembre. **De mémoire** : Mesilla (1853), fonds d'épargne des braceros et accord de 2009, grève de Delano (1965), ALENA du 1er janvier 1994, ACEUM de 2018 (non repris), « plusieurs centaines de miles » de clôture en 2006, formule « tomates ou migrants » (non reprise). Ancien chiffre de « 1 000 km » de mur restant : environ 619 miles d'après Axios.
    **Fiches 21 à 25 « cours complet » refaites le 23 décembre 2026** (demande « Fiches 21 à 25 », même méthode : `python3 outils/civi-express/cours/bati.py <module>`, modules `minorites.py`, `droitsciviques.py`, `blm.py`, `genre.py`, `lgbt.py` ; pages `les-minorites`, `les-droits-civiques`, `black-lives-matter-et-les-violences-policieres`, `les-inegalites-de-genre`, `les-droits-lgbtq` ; anciens modules marqués `REMPLACEE`). Mots, article du site et 3 sources de chaque ancienne fiche repris ; originaux d'images supprimés après `grep`. Accents : minorités vert `#0f7a6b`, droits civiques bleu `#1d5b8f`, BLM violet `#7b3fa0`, genre rose `#b4326e`, LGBTQ+ indigo `#5a52c9`.
    **21 Les minorités** : 6 chapitres (une catégorie d'État, des nations conquises, tuer l'Indien, les tribus aujourd'hui, Asio-Américains, Latinos). Périmètre : rien de l'esclavage, de la ségrégation ni des droits civiques (02, 03, 22), de l'immigration et de la frontière (19, 20). **Vérifié par recherche le 23 décembre 2026** : Census, estimations du 1er juillet 2025 (56,1 % de Blancs non hispaniques, 20,5 % d'Hispaniques, 13,5 % de Noirs, 6,9 % d'Asiatiques, 2,1 % d'Amérindiens et Alaskiens ; les catégories se recoupent) ; recensement de 2020 : 33,8 millions de personnes de plusieurs « races » contre 9 millions en 2010 (le Census attribue une bonne part au questionnaire) ; Dawes Act, 138 millions d'acres en 1887, 48 ou 52 millions en 1934 selon les sources ; Elizur Butler, plus de 4 000 morts cherokees (NPS) ; pensionnats, 408 (mai 2022) puis 417 dans 37 États, au moins 973 enfants morts (Intérieur, 30 juillet 2024) ; excuses de Biden le 25 octobre 2024 à Gila River ; Lumbees reconnus par la loi de défense signée le 18 décembre 2025 (575e tribu, NPR date l'article du 21) ; NIGC, 40,9 puis 41,9 puis 43,9 milliards de dollars (exercices 2022 à 2024) ; Korematsu (6 contre 3, 18 décembre 1944), propos de Roberts dans *Trump v. Hawaii* (2018), loi de 1988 (20 000 dollars) ; Petersen, *New York Times Magazine*, 9 janvier 1966 ; Pew, 48 % des Latinos pour Trump en 2024 (+12 points). **De mémoire, à revérifier** : « nations dépendantes de l'intérieur » (Marshall, 1831) et Worcester (1832) ; loi de 1830, ratification de New Echota malgré Ross ; mécanisme de l'allotissement et citoyenneté de 1924 ; États du Sud-Ouest refusant le vote jusqu'en 1948 ; Alcatraz 1969, Wounded Knee « plus de deux mois », loi d'autodétermination de 1975 ; condition des casinos (réinvestir les recettes) ; McGirt (juillet 2020) ; citoyenneté des Portoricains en 1917 ; Mexicains-Américains plutôt démocrates ; Inouye du 442e. Photos : le héros est du National Pow Wow (Cynthia Frankenburg, Smithsonian, domaine public) ; Lumbees au ministère de l'Agriculture, 1er octobre 2024 (Paul Sale, USDA, domaine public) ; portrait d'Inouye (portrait officiel du Sénat, domaine public ; les métadonnées citent aussi un photographe privé) ; les autres viennent de l'ancienne fiche. La photo de la marche pour Vincent Chin (Commons, domaine public) a été téléchargée puis retirée du cours.
    **22 Les droits civiques** : 6 chapitres (milliers d'anonymes, non-violence, marche de 1963, intégrer ou s'affirmer, tournant social de King, héritage). Rien de Brown, Till, Parks, Selma, du VRA ni de Rankin (fiche 03). **Vérifié par recherche** : Freedom Rides (13 militants, 4 mai 1961, Anniston le 14 mai, arrêt *Boynton* de 1960) ; Watts, 34 morts (History.com) ; commission Kerner nommée le 28 juillet 1967, rapport de février 1968 ; Campagne des pauvres annoncée en décembre 1967, Resurrection City fermée le 19 juin 1968 ; faits de l'ancienne fiche (Greensboro, SNCC, Birmingham, Kennedy le 11 juin 1963, marche du 28 août, loi du jour férié, Gallup, élus noirs, pauvreté, patrimoine, décret 14173, règle du ministère du 9 décembre 2025). **De mémoire** : Randolph et l'idée d'une marche dès 1941 ; discours de John Lewis adouci avant la tribune (récit courant, non relu) ; Johnson refusant de donner suite au rapport Kerner ; Memphis (grève des éboueurs, février 1968) ; plus de cent villes en émeutes après le 4 avril. Photos (Commons) : lances d'incendie de Birmingham (UPI, 3 mai 1963, domaine public « PD-US not renewed ») ; Walter Gadsden mordu par un chien (Bill Hudson, 3 mai 1963, même licence ; la fiche dit « lycéen » d'après la légende de Commons) ; Poor People's March (Warren K. Leffler, Library of Congress, domaine public) ; John Lewis (portrait officiel de 2006, domaine public) ; A. Philip Randolph (New York World-Telegram, 1963, domaine public). Photo de Stokely Carmichael écartée : page Commons visée par une demande de suppression (15 novembre 2026).
    **23 Black Lives Matter et les violences policières** : 6 chapitres (réseau sans chef, du cas isolé au système, la vidéo, « Defund the police », sans loi nationale, où en est-on). Tous les faits de l'ancienne fiche (vérifiés le 16 décembre) sont conservés ; nouveau : Rodney King (vidéo de 1991, acquittement du 29 avril 1992, émeutes de six jours). **De mémoire** : enregistrement de Rodney King par un habitant en mars 1991 ; parcours de Garza, Cullors et Tometi ; Garner (juillet 2014, pas d'inculpation) ; bases de données privées faute de registre fédéral complet. Pas de nouvelle photo.
    **24 Les inégalités de genre** : 6 chapitres (révolte contre la femme au foyer, école et Title IX, écart de salaire, maternité, #MeToo, plafond de verre). Rien du 19e amendement (07), de l'avortement (08, 11) ni des droits LGBTQ+ (25). Faits de l'ancienne fiche conservés (vérifiés le 16 décembre : Friedan, amendement Smith du 8 février 1964 par 168 voix contre 133, NOW du 29 octobre 1966, Title IX, Grove City et veto de 1988, Goldin et Rouse, Anita Hill, #MeToo, Chisholm, Ferraro, 107 jours de Harris). **De mémoire** : Equal Pay Act et 59 cents ; Lilly Ledbetter Fair Pay Act ; « seul grand pays riche sans congé payé fédéral » ; régimes de la Californie et de New York ; Weinstein (annulation du 25 avril 2024, 4 contre 3). Photos neuves : Lilly Ledbetter (Department of Labor, 15 juin 2016, Commons CC BY 2.0 d'après la page, licence ambiguë car le ministère se dit aussi auteur : attribution à citer) ; Anita Hill (Tim Pierce, Harvard Law School, 24 septembre 2014, CC BY 2.0, attribution exigée) ; les portraits et les autres photos viennent de l'ancienne fiche.
    **25 Les droits LGBTQ+** : 6 chapitres (se montrer, sida, du placard à l'égalité, deux libertés en conflit, personnes trans, l'État redéfinit le sexe). Rien d'Obergefell (07, 11). Faits de l'ancienne fiche conservés (vérifiés le 16 décembre : piquet de 1965, Milk le 25 juin 1978, Kramer le 10 mars 1987, siège de la FDA le 11 octobre 1988, Respect for Marriage Act, Masterpiece 7 contre 2, Fulton 9 contre 0, 303 Creative, Bostock, Arkansas HB 1570, HB2 de Caroline du Nord, Skrmetti 6 contre 3, arrêts du 30 juin 2026, décret 14168, Gallup). **De mémoire** : raisonnement de Skrmetti (âge et type de traitement, pas le sexe) ; Stonewall et marche du 28 juin 1970 ; patchwork du sida lancé en 1987 et étalé en octobre 1996 ; fonction de Kameny. Pas de nouvelle photo.
    **Équilibre** (bas du texte moins bas de la colonne de côté, 1280 px) : FR entre −36 et +69, EN entre −42 et +52 pour les cinq fiches. Une fiche à 3 cartes par chapitre ; en cas d'écart, ajouter ou retirer une carte, jamais changer le CSS.
    **Fiches 26 à 30 « cours complet » refaites le 23 décembre 2026** (demande « fiches 26 à 30 », même méthode : `python3 outils/civi-express/cours/bati.py <module>`, modules `logement.py`, `sante.py`, `opioides.py`, `avortement.py`, `armes.py` ; pages `le-logement-et-les-sans-abri`, `le-systeme-de-sante`, `les-opioides`, `l-avortement`, `les-armes-a-feu` ; anciens modules marqués `REMPLACEE`). Mots, article du site et 3 sources de chaque ancienne fiche repris ; originaux d'images supprimés après `grep`. Accents : logement terre cuite `#a8573a`, santé rouge `#c1272d`, opioïdes brun `#a3652b`, avortement rose `#c2447f`, armes bleu ardoise `#4f6a85`.
    **26 Le logement et les sans-abri** : 6 chapitres (zonage ; l'État a renoncé à bâtir ; locataires ; le sans-abrisme suit les prix ; Housing First contre Treatment First ; réforme du zonage). **Vérifié par recherche le 23 décembre 2026** : loi « 21st Century ROAD to Housing Act » devenue loi le 11 juillet 2026 sans la signature de Trump (protestation liée à un autre texte), Sénat 85 contre 5, Chambre 358 contre 32, 57 sections, aide annuelle de 200 millions de dollars sur concours, ministère du Logement chargé de modèles de réforme du zonage (NCSL, Terner Center, Bisnow, HousingWire) ; Californie SB 79 en vigueur en juillet 2026 (immeubles de 5 à 6 étages près des gares, jusqu'à un million d'appartements selon des estimations, la maire Bass avait demandé un veto : Reason, page non lue en entier) ; Texas SB 840 (2025) ; Pew, 29 octobre 2026 : environ un tiers des États ont voté des réformes importantes en 2026. Faits de l'ancienne fiche conservés (Euclid 1926, NYT 2019, Mount Laurel 24 mars 1975, Oregon HB 2001 du 8 août 2019, Housing Act du 1er septembre 1937, gel de Nixon de janvier 1973, CBPP, Harvard JCHS, Rent Guidelines Board du 25 juin 2026, Saint Paul, HUD, NPR et KFF Health News, décret 14321, Grants Pass, McKinney Act du 22 juillet 1987, fin du moratoire le 26 août 2021, Colburn et Aldern, Houston, Homekey, Pathways to Housing). **De mémoire, à revérifier** : Euclid (commune de l'Ohio), Pruitt-Igoe (33 tours de onze étages ouvertes de 1954 à 1956), signature de la loi de 1974 par Ford, le moratoire fédéral du Covid imposé par les autorités sanitaires, « l'argent californien a surtout servi à héberger » (interprétation), Karen Bass maire depuis décembre 2022, Mamdani maire depuis janvier 2026. Photos : portrait de Karen Bass (Commons, City of Los Angeles, 12 décembre 2022, domaine public « PD California », fichier « Mayor Karen Bass official portrait.jpg », trouvé par l'agent de lecture web) ; héros Skid Row, 8 juillet 2018 (Russ Allison Loar, CC BY-SA 4.0, attribution exigée) ; Mamdani (NYC Mayor's Office, CC BY 4.0, attribution exigée) ; les autres photos viennent de l'ancienne fiche.
    **27 Le système de santé** : 6 chapitres (assurance par l'emploi ; échec de l'assurance pour tous ; Obamacare ; coût sans meilleurs soins ; prix des médicaments ; assurance publique pour tous). Périmètre : rien de la création de Medicare et Medicaid en 1965 (04), de NFIB v. Sebelius (08), du 23 mars 2010 (15 : la légende de la photo dit « mars 2010 »), des coupes de 2025 dans Medicaid (18), de la rougeole (carte de la 40), ni des 114 % de KFF (sujet « L'Amérique inabordable »). **Vérifié par recherche** : KFF, septembre 2026 : 66 % pour un plan national contre 53 % en 2020, environ 60 % avec « payeur unique », environ 52 % si l'on dit que les assurances privées disparaîtraient, environ 57 % des assurés du privé pensent pouvoir garder leur contrat (presse : KTVU, Reuters, Hawaii Tribune-Herald ; le rapport de KFF n'a pas été lu en entier) ; aides renforcées expirées fin 2025, vote du Sénat du 11 décembre 2025 échoué, Trump favorable à verser l'argent directement aux assurés (CNN, Deseret News) ; faits de l'ancienne fiche (Census du 15 septembre 2026, Peterson-KFF, CNBC du 30 novembre 2026, Truman du 19 novembre 1945, plan Clinton abandonné le 26 septembre 1994, loi du 16 août 2022, vote du 28 juillet 2017, loi fiscale du 22 décembre 2017, Brill 2013, No Surprises, Daraprim, Eliquis). **De mémoire, à revérifier** : gel des salaires de 1943 et exonération d'impôt des primes, Kaiser Permanente, campagne de l'AMA de 1949, « Hillarycare », date de lancement de « Harry et Louise », loi du Massachusetts, formule de Sebelius, loi de 2003 qui interdit à Medicare de négocier les prix, 20 millions d'assurés ayant perdu les aides, la Chambre contrôlée par les démocrates en 2027. Photos : marche « Medicare for All » de Seattle (Aaron Lucas, CC BY-SA 4.0), Texas Medical Center (UTHealth, CC BY-SA 3.0), les autres du domaine public ; portrait de Kaiser et chantier naval de 1944 en faible définition.
    **28 Les opioïdes** : 6 chapitres (médicament légal ; ordonnances, héroïne, fentanyl ; crise sociale ; justice ; loi, naloxone et morts qui reculent ; sécurité nationale). **Vérifié** (docstring du 8 et du 16 décembre 2026 : CDC, ONDCP, Porter et Jick, Floride, Cicero, Prince, Case et Deaton, CDC du 18 mars 2016, Louvre, accord de 26 milliards, Harrington, décrets, McDowell, SUPPORT Act, FDA du 29 mars 2023) ; la Cour suprême a annulé en février 2026 les droits fondés sur la loi d'urgence (fiche 09). **De mémoire** : étiquette de 1996 de l'OxyContin, représentants de Purdue chez les médecins, « plus d'une ordonnance par adulte », fentanyl « peu coûteux », « le nombre de morts dépasse celui des morts de la route » (environ 40 000), « chaque collectivité décide de l'emploi de l'argent » de l'accord de 2021, les engagements chinois de septembre 2026 (article du site). Photos : Ian (SAMHSA, domaine public), flacon (Cindy Shebley, CC BY 2.0), naloxone de Brattleboro (Artaxerxes, CC BY 4.0), Welch (Aaron F. Stone, CC BY-SA 4.0), Purdue (WikileaksIntern, CC0), Nogales (CBP, domaine public), Deaton (Bengt Nyman, CC BY-SA 4.0).
    **29 L'avortement** : 6 chapitres (Roe et Casey ; deux camps ; l'argent ; référendums ; pilule abortive ; patchwork). Dobbs seulement dans la citation (08). **Vérifié** (docstring du 8 et du 16 décembre : Alito, Roe, Hyde du 30 septembre 1976, Harris v. McRae, Kansas 58,97 %, Ohio 56,78 %, Floride 57,17 %, Missouri du 3 novembre 2026, KFF du 16 octobre 2026, #WeCount du 10 juin 2026, Pew du 12 mars 2026, Louisiana v. FDA du 14 mai 2026, FDA v. Alliance du 13 juin 2024, Women's Health Protection Act du 11 mai 2022, Carpenter et Hochul, SB 8). **De mémoire** : détails de Casey (délais, consentement des parents), décision du juge Kacsmaryk du 7 avril 2023, Trump à la Marche pour la vie en 2020 (« une première »), Planned Parenthood « plus grand réseau », garantie jusqu'à la viabilité en Californie, « sept des dix référendums » de 2024, nombre de cliniques fermées (20 ou près de 30 selon la source). Photos : « Bans Off Our Bodies » (Rhododendrites, CC BY-SA 4.0), McCorvey et Allred (Lorie Shaull, CC BY-SA 2.0), Marche pour la vie (Elvert Barnes, CC BY-SA 2.0), Planned Parenthood (Charlotte Cooper, CC BY 2.0), Viera (Cyndy Sims Parr, CC BY-SA 2.0), kit (Plancpills, CC BY-SA 4.0), Nellie Gray (HazteOir, CC BY-SA 2.0, faible qualité).
    **30 Les armes à feu** : 6 chapitres (arme et liberté ; NRA lobby ; tueries sans réforme ; suicides et santé publique ; juges ; opinion). Rien de Heller (07), Lopez (08), Butler (15). **Vérifié** (docstring du 8 et du 16 décembre : NRA du 17 novembre 1871, Small Arms Survey, Pew du 28 avril 2026, Gallup du 12 novembre 2026, Manchin-Toomey du 17 avril 2013 par 54 voix, Murthy, Bruen du 23 juin 2022, Rahimi du 21 juin 2024, Wolford du 25 juin 2026, The Trace du 30 novembre 2026, Cargill du 14 juin 2024, Floride du 9 mars 2018). **De mémoire** : Creedmoor (acquisition de 1872), Gun Control Act du 22 octobre 1968 et ses causes, loi Brady, règle de l'ATF de 2018, révolte de Cincinnati, Heston président depuis 1998, « Gore perd l'élection », détails de la plainte contre Rahimi. Photos : Saint Paul (Fibonacci Blue, CC BY 2.0), Sandy Hook (Liam Enea, CC BY-SA 2.0), NRA (Tia Dufour, Maison-Blanche, domaine public), Murthy (US Army), les autres de l'ancienne fiche.
    **Équilibre** (bas du texte moins bas de la colonne de côté, 1280 px) : FR entre +22 et +75, EN entre −36 et +68 pour les cinq fiches (la version française est plus longue que l'anglaise de 60 à 100 px par chapitre). Une fiche à 3 cartes par chapitre ; en cas d'écart, ajouter ou retirer une carte ou une phrase, jamais changer le CSS.
    **Fiches 31 à 35 « cours complet » refaites le 23 décembre 2026** (demande « Fiches 31 à 35 », même méthode : `python3 outils/civi-express/cours/bati.py <module>`, modules `justice.py`, `education.py`, `guerreculturelle.py`, `liberteexpression.py`, `wallstreet.py` ; pages `la-justice-penale`, `l-education-et-les-universites`, `la-guerre-culturelle`, `la-liberte-d-expression`, `le-capitalisme-et-wall-street` ; anciens modules marqués `REMPLACEE`). Mots, article du site et 3 sources de chaque ancienne fiche repris ; les anciennes cartes « chiffres » et « 5 dates » n'existent plus dans ce format (les chiffres vont dans les cartes de côté). Accents : justice graphite `#3f4b55`, éducation ambre `#a8620c`, guerre culturelle bleu-vert `#0d6f8a`, liberté d'expression framboise `#a32f55`, Wall Street vert sombre `#1b5e5e`. **Calibrage de l'équilibre** (mesuré, 1280 px) : texte FR de 630 à 770 px par chapitre, texte EN de 590 à 655 px (l'anglais est plus court de 60 à 110 px) ; cartes de côté : photo à légende de 2 lignes 264 px (+18 par ligne de légende en plus), portrait 116 px, `lignes` à 2 rangées et titre d'une ligne 194 px (3 rangées 264 px, +24 par ligne de titre en plus), `texte` d'un seul élément de 1 à 2 lignes 152 à 173 px (3 lignes : 194 à 233 px), espace de 16 px entre cartes. Cible : côté ≈ 640 px, soit FR vers +40 et EN vers −35 (fenêtre dure −45 / +70). Valeurs finales (FR puis EN, chapitres 1 à 6) : 31 `[36,37,-9,45,24,36]` / `[-1,13,-17,1,10,-1]` ; 32 `[40,36,39,5,38,42]` / `[-19,16,-25,-16,24,3]` ; 33 `[25,4,57,7,29,47]` / `[-32,41,-27,-29,-14,26]` ; 34 `[44,17,16,34,12,62]` / `[-41,10,-26,-24,-27,-37]` ; 35 `[-4,55,-25,38,-25,57]` / `[-32,-39,-25,12,-37,2]`. Un écart FR / EN trop grand dans un chapitre se règle en raccourcissant un libellé ou une légende **dans une seule langue** (les légendes et titres de cartes sont par langue).
    **31 La justice pénale** : 6 chapitres (justice des États et procureurs élus ; guerre contre la drogue ; inégalités raciales et caution ; plaider-coupable ; peine de mort ; réformes). Périmètre : rien des violences policières (23), du vote des condamnés (14), des opioïdes (28), du 13e amendement (02). **Vérifié** (docstring du 10 et du 16 décembre) : Blackmun, Callins v. Collins du 22 février 1994 ; Nixon le 17 juin 1971 ; Sentencing Project du 9 avril 2026 (près de 2 millions contre 360 000 ; 14 % de la population et 33 % des détenus noirs en 2019 ; 1 adulte noir sur 81) ; Prison Policy Initiative du 11 mars 2026 (ICE 69 000, +58 % ; 426 000 en détention provisoire) ; Commission fédérale des peines 2024 (97,2 % de plaider-coupable) ; DPI (25 exécutions en 2024, 47 en 2025, 41 en 2026 au 7 décembre) ; Rockefeller (8 mai 1973) ; Len Bias (juin 1986) ; Andrade (5 contre 4, 2003) ; Browder (3,3 M$ en 2019) ; Gideon (18 mars 1963, unanimité) ; Tulia (35 grâciés le 22 août 2003) ; Gilmore (17 janvier 1977) ; Virginie (24 mars 2021) ; Texas 2007 (523 M$ de prisons refusés, 241 M$ de traitement) ; propositions 47 et 36 de Californie ; First Step Act (87 contre 12 le 18 décembre 2018, signé le 21) ; Alice Marie Johnson (commutée le 6 juin 2018, graciée en 2020, « pardon czar » en 2025) ; Hasan fusillé le 5 décembre 2026 (14 soldats, première exécution militaire depuis 1961). **De mémoire, à revérifier** : publicité Willie Horton de 1988 (permission de sortie, Dukakis gouverneur du Massachusetts) ; Rockefeller « jusqu'à quinze ans » ; Furman (29 juin 1972) et Gregg (2 juillet 1976) ; Betts v. Brady (1942) ; Hugo Black auteur de l'arrêt Gideon ; Fair Sentencing Act du 3 août 2010 (écart de 100 contre 1 ramené à 18 contre 1) ; caution supprimée au New Jersey en 2017 et en Illinois en 2023 ; Prop 36 à environ 68 % ; Blackmun en 1994 (« inégale »). Photos : Rikers vue du ciel (Cdogsimmons, domaine public, 13 août 2008), portrait de Hugo Black (Harris & Ewing, Library of Congress, domaine public, 1937), entrée d'Angola (Tardickerson, CC0, 7 octobre 2025) ; les autres de l'ancienne fiche (cellules : Bob Jagendorf, CC BY 2.0 ; veillée de l'Utah : Guy Murray, CC BY 2.0). Photo Bush-Dukakis de 1988 non trouvée sur Commons.
    **32 L'éducation et les universités** : 6 chapitres (école financée par le quartier ; tests et No Child Left Behind ; choix de l'école ; université à crédit ; universités d'élite ; universités face à Trump). **Vérifié par recherche le 23 décembre 2026** : crédit d'impôt fédéral pour les bourses d'écoles privées créé par la loi budgétaire de juillet 2025 (jusqu'à 1 700 $ par contribuable, 3 400 $ pour un couple, dès l'année fiscale 2027, chaque État choisit d'y participer ; plus de deux douzaines d'États en mai 2026 d'après le Trésor, 30 ou 31 selon Newsweek et Education Week, le Minnesota et le Wisconsin refusent ; IRS, NCSL, ECS) ; reste vérifié le 10 et le 16 décembre : Horace Mann 1848, Rodriguez (21 mars 1973, 5 contre 4 ; Edgewood 356 $ contre 594 $ à Alamo Heights), NCES (44 %, 46 %, 11 %), NCLB (8 janvier 2002), NAEP 2024 (40 % et 33 %), Fed de New York du 10 novembre 2026 (1 660 Md$, 10,9 % en retard), College Board 2025 (45 000 $ et 11 950 $), Chetty, Deming et Friedman 2023, Harvard (gel de plus de 2 Md$, juge Burroughs le 3 septembre 2025, appel plaidé le 5 octobre 2026, décision non connue), Open Doors 2026, décret 14242. **De mémoire, à revérifier** : arrêt Rose du Kentucky (1989) et loi de 1990 ; ESSA de décembre 2015 ; Atlanta 2011 ; Katrina, licenciements d'enseignants et résultats de La Nouvelle-Orléans (rien de sourcé : « des milliers », « selon ses défenseurs ») ; bourse Pell « sept ans plus tard » ; annulation de la dette de Corinthian en 2022 ; les douze établissements « Ivy-Plus » (huit de l'Ivy League plus Stanford, MIT, Duke, Chicago) ; Colorado 2021, Virginie 2024, Maryland. Photos : école de La Nouvelle-Orléans en juin 2006 (Paul Baker, Flickr, **CC BY 2.0**, 800 × 600 agrandi à 960 : attribution exigée), portrait de Linda McMahon (domaine public) ; les autres de l'ancienne fiche.
    **33 La guerre culturelle** : 6 chapitres (guerre de valeurs ; récit national ; « woke » ; bibliothèques ; entreprises ; musées). **Vérifié par recherche le 23 décembre 2026** : *Little v. Llano County* (sept habitants, dix-sept livres, cinquième circuit en banc pour le comté, la Cour suprême refuse d'examiner le 8 décembre 2025 sans explication) ; *Mahmoud v. Taylor* (27 juin 2025, 6 contre 3, retrait possible pour motif religieux, décision provisoire) ; Moms for Liberty (fondée en Floride le 1er janvier 2021 par trois membres de conseils scolaires, 275 des 500 candidats soutenus élus d'après son site) ; Target (fin de ses objectifs de diversité en janvier 2025, boycott, Brian Cornell remplacé par Michael Fiddelke en août 2025, causes discutées). Reste vérifié le 10 décembre : Buchanan (17 août 1992), PEN America (2 532 puis 11 982 retraits), Stop WOKE Act (22 avril 2022, annulé en partie le 7 juillet 2026), Ipsos de mars 2023, Conference Board 2025 (−68 %, 11 % l'ont retiré), Bud Light, Dr. Seuss (2 mars 2021), Enola Gay (30 janvier 1995), décret 14253 (27 mars 2025), Smithsonian (août 2025, juillet 2026, Bunch part à la fin de l'année). **De mémoire, à revérifier** : livre *Culture Wars* de Hunter (1991) ; Buchanan ancien conseiller de Nixon et de Reagan ; primaire du New Hampshire de 1992 (Bush 53 %, Buchanan 37 %) ; démission du directeur du musée de l'Air et de l'Espace en 1995 ; projet 1619 (août 2019) et prix Pulitzer de Nikole Hannah-Jones (2020) ; commission 1776 ; « stay woke » de Lead Belly en 1938 ; décrets de janvier 2025 contre la diversité ; Smithsonian fondé en 1846 et « une vingtaine de musées » ; contenu du décret du 27 mars 2025 (exposés « négatifs »). Photos : portrait de Lonnie Bunch (Smithsonian, domaine public, 4 août 2021) ; les autres de l'ancienne fiche (Buchanan : Donn Dughi, State Archives of Florida, domaine public ; Alamance : Anthony Crider, CC BY 2.0 ; DeSantis : Gage Skidmore, **CC BY-SA 2.0** ; Hackley : Charles Hackey, CC BY 2.0 ; Bud Light : Sarah Stierch, **CC BY 4.0**).
    **34 La liberté d'expression** : 6 chapitres (un droit presque sacré contre l'État ; discours de haine protégé ; presse sans censure préalable ; drapeau brûlé ; pression sans loi ; campus). Périmètre : le Premier amendement et la presse (RSF, CNN et le Pentagone) restent ici, pas à la fiche 41. **Vérifié** (docstring du 10 décembre) : Brandeis (16 mai 1927), Brandenburg (9 juin 1969), Pentagon Papers (30 juin 1971), Pew 2015 (67 %, 54 %, 51 %, 27 %), FIRE (72 % et 34 %), RSF du 30 avril 2026 (64e), U.S. Press Freedom Tracker (170 agressions, 160 par les forces de l'ordre), Kimmel (suspendu le 17 septembre 2025, de retour le 23, Carr à la FCC), décret du 25 août 2025, NRA v. Vullo (30 mai 2024, unanimité), Khalil (arrêté le 8 mars 2025, 104 jours, juge Young le 30 septembre 2025, requête à la Cour suprême le 19 octobre 2026), Pentagone (20 mars 2026), interdiction de CNN, MS NOW et Politico (18 septembre 2026). **De mémoire, à revérifier** : *Snyder v. Phelps* (2 mars 2011, 8 contre 1, Roberts, Alito seul dissident) ; *Tinker* (24 février 1969, 7 contre 2) ; *Texas v. Johnson* (21 juin 1989, 5 contre 4, Scalia dans la majorité, geste de 1984 à Dallas) ; *New York Times v. Sullivan* (9 mars 1964) ; *Schenck* (3 mars 1919) ; loi sur la sédition de 1798 ; Wheeling (9 février 1950) et liste noire ; Pentagon Papers 6 contre 3 ; Badar Khan Suri (affaire voisine, non détaillée). Photos : Rockwell, Klan 1926 et affiche de Corita (domaine public) ; drapeau brûlé (Kyle Tsui, CC BY 2.0) ; El Capitan (Ken Lund, **CC BY-SA 2.0**) ; Columbia (BoasHurstonFreyreSaid, **CC BY-SA 4.0**).
    **35 Le capitalisme et Wall Street** : 6 chapitres (Bourse et modèle américain ; actionnaire roi ; retraite en Bourse ; sauvetages publics ; concentration des actions ; SpaceX et les doutes). Périmètre : rien de 1929 (04), de la date du 15 septembre 2008 (17), de la part du patrimoine (18). **Vérifié par recherche le 23 décembre 2026** : introduction de SpaceX au Nasdaq le **12 juin 2026** (symbole SPCX, 555,6 millions d'actions à 135 $, environ 75 Md$ levés, la plus grande de l'histoire ; valeur d'environ 1 770 Md$ au prix, plus de 2 000 Md$ à la clôture ; hausse du premier jour de 19 % (NPR) à 23 % (Reuters) ; perte de 4,3 Md$ au premier trimestre ; Morningstar à 780 Md$ ; Musk premier « trillionaire » selon la presse) ; l'article du site date encore de l'annonce du 20 mai. Reste vérifié le 10 décembre : accord de Buttonwood (17 mai 1792), NYSE (8 mars 1817), SIFMA 2026 (43,7 %, 81,2 %), Fed (50,9 %, 88,1 %, 0,6 %), Gallup (62 %, 52 %, 62 %), Business Roundtable (19 août 2019, 181 patrons), PBS (Bessent, août 2026), Revenue Act du 6 novembre 1978, EESA du 3 octobre 2008, Gramm-Leach-Bliley (12 novembre 1999), Occupy (17 septembre au 15 novembre 2011), rachats d'actions (942,5 Md$ en 2024, 1 020 Md$ sur douze mois à fin septembre 2025). **De mémoire, à revérifier** : article de Friedman du 13 septembre 1970 ; règle 10b-18 de 1982 (retirée du texte) ; le 401(k) qui remplace les pensions garanties ; lundi noir de 1987 (−22,6 %) ; Sarbanes-Oxley (2002) et Dodd-Frank (2010) ; Silicon Valley Bank (16e banque, fermée le 10 mars 2023, dépôts garantis) ; GameStop (28 janvier 2021, fonds qui perdent des milliards) ; origine du nom de la rue (mur néerlandais) ; Lehman « banque d'affaires que la loi de 1999 ne concernait pas ». Photos : façade de la Bourse (Balon Greyjoy, CC0), Wall Street vers 1902 et Friedman (domaine public), Nasdaq (Ajay Suresh, CC BY 2.0), Lehman (David Shankbone, **CC BY-SA 3.0**), Zuccotti (Phineas Azcuy, **CC BY-SA 2.0**).
    **Fiches 36 à 40 « cours complet » refaites le 23 décembre 2026** (demande « Fiches 36 à 40 », même méthode : `python3 outils/civi-express/cours/bati.py <module>`, modules `douane.py`, `dette.py`, `gafam.py`, `reseaux.py`, `fausses.py` ; pages `les-droits-de-douane`, `la-dette-publique`, `les-geants-du-numerique-gafam`, `les-reseaux-sociaux`, `les-fausses-informations` ; anciens modules marqués `REMPLACEE`). Mots, article du site et 3 sources de chaque ancienne fiche repris. Accents : douane vert `#237a23`, dette indigo `#2a2aa0`, GAFAM magenta `#a21caf`, réseaux sociaux kaki `#7a6a2a`, fausses informations violet `#6b21a8`. Aucune photo neuve (seulement des recadrages 3:2 sous un nom en `-2`, originaux supprimés après `grep`). **Calibrage de l'équilibre** (1280 px) : un paragraphe fait 4 à 7 lignes de 29 px (116 à 202 px) et le français a souvent **une ligne de plus que l'anglais par paragraphe** (écart FR − EN de 30 à 115 px par chapitre). Règle : viser la colonne de côté S entre `main_fr − 70` et `main_en + 45`, soit un FR vers +40 et un EN vers −20 quand l'écart est grand ; le script `fenetre.js` (scratchpad) imprime ces écarts. Un paragraphe trop court en anglais se corrige en ajoutant à **chaque** langue une courte proposition utile, jamais en changeant le CSS. Cartes : `texte` d'une à deux lignes 152 à 173 px, trois lignes 188 à 194, quatre lignes 209 à 230 ; `lignes` à 2 rangées et titre d'une ligne 194 (3 rangées 264, 4 rangées 328, 5 rangées 383) ; photo 245 (légende d'une ligne) à 282 (trois lignes). Valeurs finales (écart texte moins colonne, FR puis EN, chapitres 1 à 6) : 36 `[18,52,24,29,38,-14]` / `[-5,-21,10,21,12,10]` ; 37 `[-14,58,4,-9,22,4]` / `[-8,-39,-35,24,-21,-4]` ; 38 `[-9,-12,18,24,58,-13]` / `[-19,-20,-42,-11,-27,-13]` ; 39 `[64,36,43,9,38,39]` / `[0,50,-27,-20,-40,10]` ; 40 `[-19,10,-6,-12,39,-20]` / `[-34,-27,-35,-20,-18,-7]`. Test à 1280 et 390 px, FR et EN : aucune erreur, aucun défilement de côté, aucune image cassée, 0 tiret cadratin.
    **36 Les droits de douane** : 6 chapitres (la douane fait vivre l'État avant de protéger l'industrie ; Smoot-Hawley et la leçon de 1930 ; libre-échange d'après 1945 ; choc chinois ; Trump et la douane comme arme ; arrêt de février 2026, remplacement par d'autres textes, remboursements). Périmètre : le raisonnement juridique de l'arrêt du 20 février 2026 reste aux fiches 07 et 09 (une seule phrase ici), la délégation du Congrès à la 10, l'ALENA à la 20, le fentanyl à la 28, la taxe sur les services numériques à la 38. **Vérifié par recherche le 23 décembre 2026** : droit mondial temporaire de l'article 122 (150 jours au plus, 10 %, 15 % annoncé) expiré le 24 juillet 2026 et remplacé le jour même par des droits de l'article 301 « travail forcé » de 10 ou 12,5 % sur une soixantaine d'économies (USTR, décision du 23 juillet ; Thomson Reuters, KPMG, Greenberg Traurig) ; droits de l'article 232 épargnés ; droit de 25 % de l'article 301 sur le Brésil depuis le 22 juillet (Budget Lab de Yale) ; remboursements des droits annulés : environ 166 Md$ perçus au 4 mars (douanes), portail CAPE, 20,6 Md$ versés au 26 mai (Law360), près de 100 Md$ transmis au Trésor vers fin juin (IBTimes, Cato) ; trêve avec la Chine prolongée le 10 décembre (Al Jazeera, Korea Times : la partie chinoise confirme travailler à la prolongation le 17 décembre) ; droit moyen appliqué de 1,6 % en 2016 d'après la Banque mondiale et 59,1 % des importations taxables en 1932 (Pew, 2018). Reste vérifié le 11 décembre (docstring de l'ancien module) : Tariff Act du 4 juillet 1789, rapport de Hamilton du 5 décembre 1791, Smoot-Hawley du 17 juin 1930 (exportations de 7 à 2,4 Md$, commerce mondial jusqu'à −2/3), GATT du 30 octobre 1947, choc chinois (2,4 millions d'emplois, 985 000 dans l'industrie, 5,8 millions d'emplois industriels perdus), décret du 2 avril 2025, Brésil (30 juillet 2025) et Inde (27 août 2025), recettes nettes 77 / 195 / 173 Md$ et remboursements 144,6 Md$ (Trésor), New York Fed du 6 octobre 2026 (environ 90 %). **De mémoire, à revérifier** : « tarif des abominations » de 1828 et nullification de 1832, Calhoun, étymologie de « tarif » (arabe *ta'rif*), George Washington signataire du tarif de 1789, rapport de Hamilton comme origine du protectionnisme américain, loi de 1934 « renouvelée à de nombreuses reprises », noms des cycles (Kennedy, Tokyo, Uruguay), charte de La Havane jamais ratifiée par le Sénat, OMC créée le 1er janvier 1995 et Chine admise en 2001, droits de Bush sur l'acier levés fin 2003, « la plupart des experts pensaient les emplois vite remplacés », Midwest et Sud comme régions touchées, Biden garde les droits sur la Chine, acier, aluminium et automobile sous l'article 232, usine Stanley (West End, Caroline du Nord, d'après la légende de la photo). Source qui se contredit : nombre d'économies touchées par l'article 301 (60 ou plus de 80 selon l'étape de l'enquête). Photos : Long Beach (Chris Valle, **CC BY-SA 3.0**), Hamilton (Trumbull, domaine public), Hawley et Smoot (Bibliothèque du Congrès, domaine public), allée du palais des Nations (Juan Sanchez Gil, **CC BY-SA 4.0**), route de West End (Indy beetle, CC0), Trump et le tableau (Daniel Torok, Maison-Blanche, domaine public).
    **37 La dette publique** : 6 chapitres (dette fondatrice et débat Hamilton-Jefferson ; guerres, record de 1946 et refinancement ; déficits des deux camps ; plafond de la dette et notes de crédit ; intérêts qui dépassent la défense ; confiance des prêteurs et Fed). Périmètre : le portrait de Hamilton et les recettes de douane restent à la fiche 36, les shutdowns à la 10, 2008 à la 35, la loi du 4 juillet 2025 aux fiches 18 et 29. **Vérifié par recherche le 23 décembre 2026** : Moody's retire le AAA le 16 mai 2025 (Fortune, PBS ; Fitch en août 2023, S&P en août 2011) ; projections du CBO de février 2026 (déficit d'environ 1 900 Md$ en 2026, intérêts nets de 3,3 % à 4,6 % du PIB en 2036) ; aucune nouvelle décision d'agence en 2026. Reste vérifié le 11 décembre : lettre de Hamilton à Morris du 30 avril 1781, dette au 1er janvier 1791 (75,5 M$ dont 18,3 M$ des États), 1835, record de 106 % du PIB en 1946 et 24,6 % en 1974, 101 % fin 2026, dette totale 5 729 / 23 172 / 40 047 Md$ (2001, 2020, 18 août 2026) et 40 789 Md$ le 9 décembre, intérêts nets 1 052 Md$ contre défense 965 Md$ (2026), détenteurs étrangers (Japon 1 063, Royaume-Uni 986, Chine 564 Md$), Fortune du 9 décembre (intérêts 216 Md$ contre droits de douane 39 Md$ en octobre et novembre), Fed à 4-4,25 % le 9 décembre. **De mémoire, à revérifier** : compromis de 1790 (capitale sur le Potomac), loi du 4 août 1790, Jefferson et la dette « fardeau », guerre de Sécession, Liberty Bonds de 1917 et campagnes avec Chaplin et Pickford, baisse d'impôts de Reagan du 13 août 1981 (70 à 50 %), loi de Clinton du 10 août 1993 votée sans voix républicaine, excédents de 1998 à 2001 (le CRS confirme quatre depuis 1976), baisses d'impôts de Bush de 2001 et 2003, loi CARES du 27 mars 2020 (environ 2 200 Md$), loi d'origine du plafond de 1917, accord du 2 août 2011 et note de S&P du 5 août, Fiscal Responsibility Act du 3 juin 2023, mandat de quatre ans du président de la Fed et révocation « pour faute ». Photos : Trésor (Wisneyykarin, **CC BY-SA 4.0**), Federal Hall (gravure, domaine public), affiche « Buy war bonds » (domaine public), Clinton (Ralph Alswang, domaine public), Obama et Boehner (Pete Souza, domaine public), compteur de la dette (Matthew G. Bisanz, **CC BY-SA 3.0**).
    **38 Les géants du numérique (GAFAM)** : 6 chapitres (Silicon Valley, université, État et capital-risque ; effets de réseau, rachats et portes d'entrée ; publicité et données ; antitrust ; Europe et puissance américaine ; casser, réguler ou laisser faire). Périmètre : réseaux sociaux (39), fausses informations (40), médias (41), IA (42), Musk (13), Wall Street (35), droits de douane (36), Meta au Nouveau-Mexique (08) ; la taxe sur les centres de données du 20 novembre 2026 est ici. **Vérifié par recherche le 23 décembre 2026** : Google fait appel le 16 janvier 2026, le gouvernement et des États font appel en sens inverse pour des remèdes plus durs, aucune plaidoirie trouvée (Law360, MacRumors, Bloomberg Law) ; procès FTC contre Amazon fixé au 29 mars 2027, le juge Chun refuse le 9 octobre 2026 de le repousser à juin (MLex) ; Apple et le ministère de la Justice en discussions de règlement en juillet 2026, pas de date de procès (Bloomberg Law). Reste vérifié le 11 décembre : jugement de Mehta du 5 août 2024 (plus de 26 Md$ versés en 2021) et refus du démantèlement du 2 septembre 2025, Meta contre la FTC (Boasberg, 18 novembre 2025), DMA : amendes d'avril 2025 (Apple 500 M€, Meta 200 M€) et de septembre (Google 2,95 Md€), menaces de Trump (25 août 2025, 26 juin 2026), StatCounter (Google 91,08 %), capitalisations de décembre 2026, 98 % de publicité chez Meta. **De mémoire, à revérifier** : HP en 1939 et le professeur Terman, ARPANET (premier message en 1969), Instagram (≈ 1 Md$, 2012) et WhatsApp (≈ 19 Md$, 2014), CCPA du 28 juin 2018, Standard Oil (15 mai 1911), AT&T (1er janvier 1984), Microsoft (28 juin 2001), DMA « adopté en 2022, appliqué depuis 2024 » aux contrôleurs d'accès (liste citée : Alphabet, Amazon, Apple, ByteDance, Meta, Microsoft), Bork et *The Antitrust Paradox* (1978) et le critère du consommateur, absence de loi fédérale sur les données, commission d'Apple sur sa boutique d'applications. Photos : panneau Google (Runner1928, **CC BY-SA 3.0**), garage HP (Calrosl, **CC BY-SA 3.0**), panneau Meta (Nokia621, **CC BY-SA 4.0**), centre de données de Prineville (Gary Halvorson, Oregon State Archives, **CC BY 4.0**), tribunal Prettyman (Toohool, **CC BY-SA 4.0**), Berlaymont (Hlynz, **CC BY-SA 3.0**).
    **39 Les réseaux sociaux** : 6 chapitres (section 230 ; économie de l'attention ; arène politique ; TikTok et la sécurité nationale ; procès de l'addiction ; lois d'États et du Congrès). Périmètre : fausses informations (40), médias (41), IA (42), publicité et rachats (38), liberté d'expression (34), 6 janvier (12), amende du Nouveau-Mexique (08). **Vérifié par recherche le 23 décembre 2026** : jury de Los Angeles du 25 mars 2026 (3 M$ + 3 M$, Meta 70 %, YouTube 30 % ; TikTok et Snap ont transigé ; appels annoncés) ; Chambre : *KIDS Act* (H.R. 7757) adopté le 29 juin 2026 sans le « devoir de précaution » ; commission du Sénat : S. 1748 avancé le 5 août ; lettre du 8 décembre de deux sénateurs pour un vote avant le 3 janvier 2027 ; aucune loi adoptée (CRS, Educause, ppc.land) ; TikTok : coentreprise Oracle, Silver Lake et MGX à 15 % chacun, ByteDance 19,9 %, conseil de sept membres à majorité américaine (ABC, Fortune, The Register) ; Pew du 25 septembre 2025 : 20 % des adultes s'informent régulièrement sur TikTok (3 % en 2020), 38 % sur Facebook, 35 % sur YouTube. Reste vérifié le 11 décembre : citation de Haugen du 5 octobre 2021, Pew 2025 (YouTube 84 %, Facebook 71 %, Instagram 50 %, TikTok 37 %), adolescents (TikTok 61 %, Instagram 55 %, Snapchat 46 %, Facebook 20 %, Facebook 31 % contre 71 %), vente de TikTok du 22 janvier 2026, Floride (cour d'appel du 11e circuit, 14 octobre 2026), Meta jusqu'à 17 Md$ (26 août 2026). **De mémoire, à revérifier** : texte et « vingt-six mots » de la section 230 (c)(1), loi du 8 février 1996, *Stratton Oakmont contre Prodigy* (1995), *Gonzalez contre Google* (18 mai 2023, la Cour esquive), fil d'actualité de Facebook (septembre 2006), documents de Haugen de 2021, suspension de Trump du 8 janvier 2021 (environ 88 millions d'abonnés), Truth Social (2022), rachat de Twitter du 27 octobre 2022 et nom X, loi contre TikTok du 24 avril 2024 et arrêt unanime du 17 janvier 2025, délais prolongés, COPPA du 21 octobre 1998, plainte de 41 États et de Washington du 24 octobre 2023, lois voisines dans d'autres États. **Sources qui se contredisent** : propriété de l'algorithme de TikTok (copie sous licence ou propriété gardée par ByteDance, Fortune de janvier 2026 : le cours dit « des analystes soulignent que ByteDance en garde la propriété »). Photos : écran d'iPhone (Theresepersonne, **CC BY-SA 4.0**), Clinton et le V-chip (domaine public), adolescente (Summer Skyes 11, **CC BY 2.0**), siège de Twitter (Runner1928, **CC BY-SA 4.0**), ancien siège de TikTok (Coolcaesar, **CC BY 4.0**), palais de justice Stanley Mosk (Visitor7, **CC BY-SA 3.0**).
    **40 Les fausses informations** : 6 chapitres (le faux aussi vieux que la presse ; mentir n'est pas un délit ; arme des puissances étrangères ; santé et rougeole ; lutte contre le faux accusée de censure ; faits contestés). Périmètre : section 230 et Trump banni (39), modèle publicitaire (38), *Brandenburg*, Kimmel, Khalil (34), guerre culturelle (33), polarisation (15), 6 janvier (12), médias et Fox News (41), IA (42), chiffres de la rougeole (carte de la fiche 27). **Vérifié par recherche le 23 décembre 2026** : le Conseil de surveillance de Meta juge en mars 2026 que les notes de la communauté ne remplacent pas la vérification (Nieman Lab, Poynter). Reste vérifié le 11 décembre : Conway sur NBC le 22 janvier 2017 et réplique de Chuck Todd (PolitiFact), Pew (55 % en 2023, 51 % en 2025, démocrates 58 % et républicains 43 %, 60 % pour des restrictions par les entreprises), IRA (126 M sur Facebook, 20 M sur Instagram ; 13 Russes et 3 entités inculpés le 16 février 2018), *Alvarez* (28 juin 2012, 6 contre 3), Alex Jones (965 M$ + 473 M$ au Connecticut, 49,3 M$ au Texas en 2022), Giuliani (15 décembre 2023, environ 148 M$), USS Maine (15 février 1898, 266 morts), canular de la Lune (25 août 1835), Pizzagate (4 décembre 2016, quatre ans), Meta (7 janvier 2025), Global Engagement Center (décembre 2024) et R/FIMI (avril 2025), site des CDC (19 novembre 2025), OPS (17 novembre 2026), FactCheck.org (2 décembre 2026), USAID (1er décembre 2026, 248 documents). **De mémoire, à revérifier** : « presse jaune » et Hearst, slogan « Remember the Maine », panique de *La Guerre des mondes* (1938) jugée exagérée, principe de la méfiance des fondateurs envers un pouvoir qui contrôlerait la parole, faux comptes de l'IRA qui organisent des rassemblements réels, inculpations « symboliques » car les accusés vivent en Russie, rumeurs sur les vaccins du Covid, CDC fondés en 1946 à Atlanta. **Sources qui se contredisent** : issue des recours d'Alex Jones (la presse donne de 1,5 à 6 M$ pour le Texas après appel et un arrêt de la Cour suprême non confirmé : le cours dit seulement « restent contestées en appel »). Photos : Marche pour la vérité (Pax Ahimsa Gethen, **CC BY-SA 4.0**), épave du Maine (carte postale, domaine public), médailles d'honneur (Alexeinikolayevichromanov, **CC BY-SA 4.0**), immeuble de l'IRA (Charles Maynes, Voice of America, domaine public), Kennedy (portrait officiel, domaine public), Zuckerberg (Jeff Sainlar / Meta, **CC BY-SA 4.0**).
    **Fiches 41 à 45 « cours complet » refaites le 23 décembre 2026** (demande « oui » à « Je refais les fiches 41 à 45 ? », même méthode : `python3 outils/civi-express/cours/bati.py <module>`, modules `medias.py`, `ia.py`, `climat.py`, `energie.py`, `politique.py` ; pages `les-medias-et-la-polarisation`, `l-intelligence-artificielle`, `le-climat-et-la-politique`, `l-energie`, `la-politique-etrangere` ; anciens modules marqués `REMPLACEE`). Mots, article du site et 3 sources de chaque ancienne fiche repris (sauf la source TrendForce de la fiche 42, remplacée par Stanford HAI, AI Index 2026). Accents : médias rose carmin `#b0305f`, IA sarcelle `#0e8a86`, climat vert prairie `#5f8a1a`, énergie ambre `#c77a0a`, politique étrangère bleu `#2f66b3`. Aucune photo neuve (seulement des recadrages 3:2 sous un nom en `-2`, originaux supprimés après `grep`). **Calibrage de l'équilibre** (1280 px) : un paragraphe fait 4 à 6 lignes de 29 px. **Enseignement de ce lot** : le français tient **jusqu'à environ 70 mots en 5 lignes (144 px)**, l'anglais seulement **à partir de 57 à 59 mots** (en dessous, 4 lignes, 116 px) ; viser **FR 60 à 68 mots, EN 58 à 64 mots**, les 18 paragraphes d'une fiche à 5 lignes dans les deux langues, et la colonne de côté entre 600 et 640 px (fenêtre effective : `main_en − 70 ≤ S ≤ main_en + 45`). Trop de lignes en français : raccourcir ; EN à 4 lignes : ajouter à chaque langue une courte proposition utile (jamais le CSS). Cartes : photo 245 (légende de 1 ou 2 lignes) à 264 (3 lignes), `lignes` à 2 rangées et titre d'une ligne 189 (titre de 2 lignes : 204), 3 rangées 235 à 259, 4 rangées 299 à 328 ; `texte` d'une ou deux lignes 152, trois lignes 173 à 188, quatre lignes 209 ; **un titre de carte `lignes` tient sur une ligne à partir d'environ 29 caractères** (majuscules espacées) ; une fiche à 2 cartes (photo et graphique de 4 rangées) donne S ≈ 590. Un titre de sous-partie de plus de 55 caractères passe sur 2 lignes (+ 27 px) : le raccourcir. Valeurs finales (écart texte moins colonne, FR puis EN, chapitres 1 à 6) : 41 `[-21,-26,60,-22,-35,12]` / `[-21,-40,60,-36,-42,25]` ; 42 `[-29,-26,-26,-29,-26,-41]` / `[-35,-26,-26,-29,-26,-35]` ; 43 `[-26,-39,-26,-42,3,-40]` / `[-26,-39,-26,-42,-26,-4]` ; 44 `[-29,3,60,52,40,33]` / `[-35,-26,60,23,-26,25]` ; 45 `[-26,32,60,-40,-26,51]` / `[-26,19,60,-40,-5,9]`. Test à 1280 et 390 px, FR et EN : aucune erreur, aucun défilement de côté, aucune image cassée, 0 tiret cadratin. Image de partage de la fiche 42 : la photo du siège d'OpenAI (`META['photo']`), car la photo d'en-tête (Sam Altman, verticale) était recadrée sans le visage ; `META['photo']` règle seulement l'image de partage, `HERO['img']` la photo du haut de la page.
    **41 Les médias et la polarisation** : 6 chapitres (une information commune ; fin de la doctrine d'équité et talk radio ; chaînes de camp ; confiance en ruines ; presse locale et audiovisuel public ; concentration et pression du pouvoir). Périmètre : rien de la liberté de la presse, de RSF, de Kimmel, du Pentagone ni de l'interdiction de CNN (34), de la polarisation des partis (15), de la guerre culturelle (33), des réseaux sociaux (39), des fausses informations (40), de l'IA (42). **Vérifié par recherche le 23 décembre 2026** : rachat de Warner Bros. Discovery par Paramount achevé le 6 octobre 2026, 110 Md$ (Al Jazeera ; Boston Globe) ; Gallup 2026 : 33 % (22 % des républicains, 50 % des démocrates, 31 % des indépendants), 28 % en 2025 (record) ; Pew (novembre 2026) : confiance dans l'information des médias nationaux 50 % des républicains et 73 % des démocrates, médias locaux 69 % et 81 % ; Pew (août 2025) : 21 % des adultes s'informent régulièrement auprès d'influenceurs, 37 % des moins de 30 ans ; audiences en soirée au 3e trimestre 2026 (Adweek, Nielsen) : Fox News 2,064 millions, MS NOW 933 000, CNN 608 000 ; Medill (20 octobre 2025) : 213 comtés sans média local contre 150 il y a vingt ans, près de 3 500 journaux disparus, plus de 270 000 emplois, 50 millions d'Américains à l'accès limité, 250 comtés menacés, plus de 300 sites locaux créés en cinq ans dont 80 % uniquement en ligne ; Press Forward (7 septembre 2023, 22 fondations, 500 M$) ; CPB dissoute le 5 janvier 2026 après la suppression de 1,1 Md$ (juillet 2025). Reste vérifié le 11 décembre : veto de Reagan (19 juin 1987), Fox et Dominion (18 avril 2023, 787,5 M$), Paramount et Trump (1er juillet 2025, 16 M$), Washington Post (4 février 2026). **De mémoire, à revérifier** : doctrine d'équité de 1949 et motifs de son abandon par la FCC en août 1987 (liberté d'expression, abondance des médias) ; Limbaugh sur les ondes depuis New York en 1988 ; AM perdant son public musical face à la FM ; Roger Ailes « ancien conseiller de présidents républicains » ; démission de Nixon (« seul président à avoir démissionné ») ; Cronkite en février 1968 ; MSNBC rebaptisée MS NOW en 2025 ; « Fox domine le câble depuis le début des années 2000 » ; le *Washington Post* racheté par Bezos en 2013 pour 250 M$ ; Paramount en attente de l'accord du gouvernement pour sa fusion avec Skydance en juillet 2025 ; direction de chaque rédaction conservée (annonce de Skydance). **Sources qui se contredisent** : 213 ou 212 comtés sans média local (le PDF de Medill dit 212, le communiqué 213). Photos : Cronkite (CBS, domaine public), Limbaugh (Maison-Blanche, domaine public), siège de Fox News (Jim Henderson, CC0), micro NPR et kiosque de Grand Central (André-Pierre du Plessis, **CC BY 2.0**). Le tribunal du Delaware (`medias-tribunal`) n'est plus utilisé, supprimé.
    **42 L'intelligence artificielle** : 6 chapitres (entreprises privées ; lois d'États faute de loi fédérale ; puces et Chine ; jeunes diplômés et emploi ; créateurs et droit d'auteur ; opinion inquiète). Périmètre : le sujet d'actualité « L'IA sous pression » (cyberattaques, guerre cognitive, centres de données, enfants) reste à part ; rien de la Silicon Valley ni de la taxe sur les centres de données (38), des algorithmes des réseaux sociaux (39), de l'énergie des centres de données (44). **Vérifié par recherche le 23 décembre 2026** : Stanford AI Index 2026 : investissement privé 285,9 Md$ aux États-Unis contre 12,4 Md$ en Chine en 2025 (hors fonds publics chinois), écart de performance entre les meilleurs modèles américains et chinois d'environ 2,7 % (relayé par la presse : le nombre de modèles marquants diffère selon les sources, non repris) ; Sénat, 1er juillet 2025, 99 voix contre 1 contre le moratoire de dix ans sur les lois d'États (PBS, NCSL) ; Stanford CIS : plus de 1 000 projets de loi d'États en cours ; décret du 11 décembre 2025 et groupe de contentieux du ministère de la Justice opérationnel dès le 10 janvier 2026 ; Colorado : xAI attaque la loi en avril 2026, le ministère de la Justice intervient, l'État suspend l'application ; SB 53 de Californie en vigueur le 1er janvier 2026 ; scénaristes : contrat de quatre ans approuvé le 24 avril 2026, acteurs en juin (plus de 90 % de oui, 19 % de participation, « valeur supplémentaire significative », Fortune) ; Anthropic : 1,5 Md$ aux auteurs, environ 3 000 dollars par livre (Bartz) ; tribunaux de 2025 : l'entraînement relève parfois du *fair use*, pas les copies piratées ; investissements des quatre géants du cloud en 2026 : 700 Md$ environ (sources divergentes, 660 à 740). Reste vérifié le 11 décembre : DeepSeek (27 janvier 2025, 589 Md$ perdus par Nvidia), Stanford Digital Economy Lab (12 août 2026 : -11 % et +10 % chez les 22-25 ans), Pew (52 % plus inquiets qu'enthousiastes en juin 2026 contre 37 % en 2021 ; 62 % craignent un manque de règles, 58 % en 2024, démocrates 73 %, républicains 52 %), TrendForce (Nvidia a cessé de livrer la H200 à la Chine), WilmerHale (17 novembre 2026). **De mémoire, à revérifier** : atelier de Dartmouth à l'été 1956, Deep Blue (1997), ChatGPT fin 2022, Stargate à la Maison-Blanche (janvier 2025), décret de Biden de fin 2023 annulé par Trump en janvier 2025, loi du Colorado de 2024 (discriminations), règles de contrôle des puces d'octobre 2022, grève des scénaristes de début mai à fin septembre 2023 et grève des acteurs, plainte du *New York Times* fin 2023, *fair use* en 2025 (affaires Bartz et Kadrey), « le Congrès a renoncé plusieurs fois à bloquer les lois d'États ». **Sources qui se contredisent** : montant total des investissements des géants du cloud en 2026 (660 à 740 Md$ selon l'inclusion d'Oracle), date de ratification du contrat des acteurs. Photos : Altman à TED (Steve Jurvetson, **CC BY 2.0**), 1515 Third Street (Coolcaesar, **CC BY 4.0**), Capitole du Colorado (Xiquinho Silva, **CC BY 2.0**), siège de Nvidia (Coolcaesar, **CC BY-SA 4.0**), forum de l'emploi du Michigan (University of Michigan, **CC BY 2.0**), piquet de grève (ufcw770, **CC BY 2.0**).
    **43 Le climat et la politique** : 6 chapitres (consensus de 1970 ; Kyoto, Paris et les présidents ; agences et tribunaux ; clivage partisan ; subventions plutôt que taxe ; poids mondial des États-Unis). Périmètre : rien de la production d'énergie (44), des droits de douane (36), de la Cour suprême en général (11) ni des fausses informations (40). **Vérifié par recherche le 23 décembre 2026** : l'EPA publie la règle qui abroge le constat de danger le 18 février 2026 ; 24 États, 10 villes et 5 comtés déposent leur recours à Washington le 19 mars 2026 (AP) ; affaire de Boulder contre Exxon Mobil et Suncor : acceptée par la Cour suprême le 23 février 2026, plaidée le 5 octobre 2026, Alito ne participe pas, décision attendue d'ici fin juin 2027 (SCOTUSblog) ; Chicago Council (décembre 2026) : le climat est une menace critique pour 76 % des démocrates, 51 % des indépendants, 19 % des républicains ; COP31 d'Antalya sans accord, sans délégation américaine pour la deuxième année (CBS, 22 novembre 2026) ; PNUE (21 octobre 2026) : seule grande économie dont les émissions ont augmenté ; Our World in Data : 14,5 / 8,8 / 5,4 t par habitant en 2025, 439 sur 1 887 Gt cumulés depuis 1750 ; NOAA : 27 catastrophes à plus d'un milliard de dollars en 2024, 9 par an de 1980 à 2023 ; Gallup (avril 2026) : 6 % des républicains s'inquiètent beaucoup ; Rhodium Group et MIT : trois quarts des investissements liés à l'IRA vont à des circonscriptions républicaines. **De mémoire, à revérifier** : Jour de la Terre du 22 avril 1970 (« environ 20 millions »), Clean Air Act signée le 31 décembre 1970 (Congrès démocrate, président républicain), EPA ouverte le 2 décembre 1970, témoignage de Hansen le 23 juin 1988, résolution Byrd-Hagel (95 contre 0, 25 juillet 1997), Kyoto signé par Clinton mais jamais soumis au Sénat, accord de Paris pris sans ratification du Sénat, objectif américain de 26 à 28 % de baisse d'ici 2025, annonce du retrait le 1er juin 2017 (effectif fin 2020), retour en février 2021, second retrait effectif le 27 janvier 2026, loi Waxman-Markey (219 contre 212 le 26 juin 2009, abandonnée au Sénat), *Massachusetts v. EPA* (5 contre 4, 2007), constat de danger de décembre 2009, *Une vérité qui dérange* (2006) et Nobel de 2007, incendies de Los Angeles de janvier 2025, IRA du 16 août 2022 (« environ 370 Md$ »), l'usine Qcells de Dalton. **Sources qui se contredisent** : aucune relevée. Photos : Marche du peuple pour le climat (Alejandro Alvarez, **CC BY-SA 4.0**), Nixon signe la Clean Air Act (Archives nationales, domaine public), Trump dans la roseraie (Maison-Blanche, domaine public), EPA (Moreau1, domaine public), Gore à Tulane (Tulane Public Relations, **CC BY 2.0**), usine Qcells (Q CELLS, **CC BY-SA 4.0**).
    **44 L'énergie** : 6 chapitres (énergie abondante et bon marché ; choc de 1973 ; schiste ; renouvelables par le marché ; électricité et IA ; urgence énergétique, loi sur les permis et prix à la pompe). Périmètre : rien de la politique climatique (43), des centres de données en eux-mêmes (42) ni de leur taxe (38), des droits de douane (36). **Vérifié par recherche le 23 décembre 2026** : la loi sur les permis (« Bipartisan American Affordability and Jobs Act ») est **signée le 3 décembre 2026** (Maison-Blanche, S&P Global) après 62 contre 33 au Sénat (19 novembre) et 249 contre 176 à la Chambre (1er décembre), 46 démocrates ayant voté oui ; un amendement sur les craintes des tribus a été voté par le Sénat le 3 décembre, mais les sources ne disent pas s'il a été promulgué ; EIA (juillet 2026) : consommation d'électricité record en 2025 (4 195 milliards de kWh), nouveaux records attendus en 2026 et 2027 ; Texas : le 3 août 2026, le gouverneur Abbott ordonne un audit des centres de données en cours de raccordement et suspend de fait les nouveaux raccordements, 474 GW de demandes, plus de cinq fois le record de consommation (Fox News, Utility Dive, Seyfarth) ; EIA (décembre 2026) : production de pétrole 13,7 millions de barils par jour en 2025, 13,9 en 2026, 14,3 en 2027, mix de l'électricité 2026 (gaz 40 %, nucléaire 18 %, charbon 16 %, éolien 11 %, solaire 8 %), électricité des ménages 18 cents (2026) et 19 cents (2027), essence 3,84 dollars le gallon en 2026 ; EIA : pic de production à 9,6 millions en 1970, 5,0 en 2008 ; première année d'exportations d'énergie supérieures aux importations depuis 1952 (2019) ; embargo arabe de l'automne 1973 levé en mars 1974, baril multiplié par quatre ; centres de données 4,4 % de l'électricité en 2023 et 6,7 à 12 % prévus en 2028 (Département de l'Énergie) ; Constellation et Microsoft (20 septembre 2024) pour Three Mile Island 1, redémarrage visé en 2027 ; Pew (3 avril 2026) : 71 % des républicains pour le pétrole, le charbon et le gaz. **De mémoire, à revérifier** : puits de Drake à Titusville le 27 août 1859, kérosène avant l'essence (« déchet »), limite de 55 miles à l'heure (1974), réserve stratégique (1975), ministère de l'Énergie (4 août 1977), interdiction d'exporter le brut de 1975 à décembre 2015, accident de Three Mile Island du 28 mars 1979, consommation d'électricité presque stable de 2007 à 2022, Texas premier État éolien, parc de Roscoe, décret d'« urgence énergétique » du 20 janvier 2025, « guerre du Kippour », cavernes de sel de la réserve stratégique. **Sources qui se contredisent** : la prévision d'électricité de 2026 varie (4 269 puis 4 288 milliards de kWh selon l'édition). La page de l'EIA répond 403 aux robots (comme avant) : le lien reste valable dans un navigateur. Photos : chevalet de Monahans (Quintin Soloviev, **CC BY 4.0**), Drake (ministère de l'Énergie, domaine public), file d'attente de Portland (David Falconer, EPA, domaine public), Sabine Pass (Quintin Soloviev, **CC BY 4.0**), parc éolien de Roscoe (Matthew T. Rader, **CC BY-SA 4.0**), tours de Three Mile Island (Z22, **CC BY-SA 3.0**).
    **45 La politique étrangère** : 6 chapitres (repli ou engagement ; garantie de l'OTAN ; gendarme et médiateur ; Amérique latine ; « America First » et Ukraine ; opinion). Périmètre : rien de la guerre froide (05), du 11 septembre, de l'Afghanistan et de l'Irak (06), des pouvoirs de guerre (09), du Tonkin et de Versailles (10), des droits de douane (36), de la guerre en Iran (grand sujet d'actualité), de la Chine (46) ni du soft power (47). **Vérifié par recherche le 23 décembre 2026** : procès de Maduro fixé au 1er juin 2027 (juge Hellerstein, 22 juillet 2026) ; Maduro capturé par les forces américaines le 3 janvier 2026 ; Rubio à la réunion de l'OTAN à Bruxelles le 2 décembre 2026 et ses doutes sur le sérieux de Moscou (WSJ via la presse) ; réunion de coordination du 9 décembre entre Américains, Ukrainiens, pays de l'E5, OTAN et UE (Al Jazeera) ; SIPRI (avril 2026) : 954 Md$ (33 % du total mondial), Chine 336, Russie 190 ; estimations de l'OTAN (Anadolu, 7 juillet 2026) : États-Unis 1 030 Md$, Allemagne 147, Royaume-Uni 110, France 80, objectif de 5 % du PIB d'ici 2035 ; Chicago Council (juillet 2026) : 58 % pour un rôle actif (67 % en 1974, 71 % en 2002, 56 % en 2024), 65 % leadership partagé, 25 % dominant, 10 % aucun ; Institut de Kiel (août 2026) : l'Europe premier donateur d'aide militaire à l'Ukraine, au moins 3 Md€ d'armes américaines achetées de janvier à juin 2026 ; accord Hegseth–Rodríguez du 18 novembre 2026 (article du site). **De mémoire, à revérifier** : Message d'adieu de 1796, lois de neutralité des années 1930, comité America First de 1940 (Lindbergh), 2 403 morts à Pearl Harbor, traité de l'Atlantique Nord du 4 avril 1949 (douze signataires) et article 5, parapluie nucléaire, « nouvel ordre mondial » de 1991, interventions de Bosnie (1995) et du Kosovo (1999), Camp David (17 septembre 1978), accords d'Abraham (15 septembre 2020), sommet de Charm el-Cheikh (13 octobre 2025), doctrine Monroe du 2 décembre 1823 et « gros bâton » de Theodore Roosevelt, coups d'État du Guatemala (1954) et du Chili (1973), altercation du Bureau ovale du 28 février 2025, sortie de l'OMS effective le 22 janvier 2026, « les États-Unis premier donateur d'aide militaire sous Biden ». **Sources qui se contredisent** : aucune relevée, mais les propos de Rubio viennent d'une source unique (WSJ). Photos : soldats du 2e régiment de cavalerie (Sgt. Timothy Hamlin, US Army, domaine public), Pearl Harbor (US Navy, « no known copyright restrictions »), Truman et l'OTAN (Abbie Rowe, Archives nationales, domaine public), chasseurs au Koweït (US Air Force, domaine public), caricature de 1904 (William Allen Rogers, domaine public), Bureau ovale du 28 février 2025 (Maison-Blanche, image d'une vidéo, domaine public).
    **Fiches 46 et 47 « cours complet » refaites le 23 décembre 2026** (demande « Fiches 46 et 47 », dernières fiches de la liste des États-Unis, même méthode : `python3 outils/civi-express/cours/bati.py chine` et `softpower` ; pages `les-relations-avec-la-chine` et `le-soft-power` ; anciens modules marqués `REMPLACEE`). Mots, article du site et trois sources recalées (fiche 46 : Fortune et Reuters via Taipei Times du 18 décembre 2026, Pew du 23 septembre 2026 ; fiche 47 : Washington Post, Carnegie, CFR). Accents : Chine vermillon `#d4452a`, soft power cyan `#0891b2`. Aucune photo neuve : recadrages 3:2 sous un nom en `-2` (originaux supprimés après `grep`), plus la photo de l'article du site sur les terres rares (fiche 46). Équilibre (écart texte moins colonne, 1280 px, FR puis EN) : 46 `[-18,-33,-42,0,3,-15]` / `[22,16,-42,0,-24,-21]` ; 47 `[-26,60,55,-42,38,32]` / `[-24,60,55,-42,38,46]` (un titre de sous-partie de plus de 55 caractères passe sur 2 lignes : le raccourcir ; une carte `texte` dont le titre dépasse 30 caractères aussi). Image de partage de la fiche 46 : Nixon et Zhou Enlai trinquant (le titre passe sur le haut du corps de Nixon, visage dégagé) ; fiche 47 : Frontierland d'Euro Disney.
    **46 Les relations avec la Chine** : 6 chapitres (rapprochement de 1972 comme calcul de guerre froide ; pari de l'engagement pendant trente ans ; Taïwan et l'ambiguïté stratégique ; méfiance bipartisane ; sommets depuis Busan ; interdépendance et incertitudes de 2027). Périmètre : rien de l'OMC, du choc chinois ni de la guerre commerciale de 2018 (36), des puces et de DeepSeek (42), des ogives (05), des dépenses militaires (45) ni du soft power (47). **Vérifié par recherche le 23 décembre 2026** : G20 de Doral (Miami), 14 et 15 décembre 2026, dîner Trump-Xi de 2 h 30 le 15 décembre, quatrième rencontre de l'année, aucune annonce américaine ; seul le compte rendu de Pékin (Xinhua) parle de « consensus importants » et de coopération sur les puces ; trêve de Busan qui expire le 10 janvier 2027, le ministère chinois du Commerce confirme le 17 décembre travailler à sa prolongation, première prolongation de deux mois en septembre pendant la visite d'État de Xi (23 au 25 septembre 2026, première depuis onze ans, deux pandas annoncés pour le zoo d'Atlanta) ; droits américains plafonnés à 20 % par la trêve (Fortune) ; Reuters : aucun sommet annoncé pour 2027, un économiste du Conference Board juge que la Chine a « gagné partout » ; Pew (14 avril et 23 septembre 2026) : 27 % d'opinions favorables, 71 % de défavorables en mars 2026 (83 % en 2023), thermomètre à 37 contre 28 en 2021 ; AIE (article du site sur les terres rares) : 91 % du raffinage et 60 % de l'extraction, sept terres rares sous licence depuis avril 2025 ; ventes d'armes à Taïwan : paquet de 11,1 milliards notifié le 17 décembre 2025, environ 32 milliards de commandes en attente ; **un autre paquet d'environ 14 milliards reste bloqué en 2026** (GMF, Axios, AP, ABC, résumés de recherche non lus en entier : Trump le tiendrait « en suspens », huit sénateurs puis quatre sénateurs républicains demandent sa notification) ; USCC du 9 décembre 2026 : plus de 100 navires autour de la première chaîne d'îles. **De mémoire, à revérifier** : proclamation de la République populaire le 1er octobre 1949, siège de la Chine à l'ONU tenu par Taïwan jusqu'en 1971, guerre de Corée, rupture sino-soviétique de la fin des années 1950, voyage secret de Kissinger en juillet 1971 (maladie feinte au Pakistan), arrivée de Nixon le 21 février 1972, reconnaissance le 1er janvier 1979, Taiwan Relations Act (1979), l'ancien allié nationaliste de Tchang Kaï-chek jusqu'en 1949, Tiananmen et la suspension des ventes d'armes, pivot d'Obama (17 novembre 2011, Canberra), sentence arbitrale du 12 juillet 2016 et refus de Pékin, stratégie de sécurité nationale de 2017, ballon abattu en février 2023 et commission de la Chambre (365 contre 65, janvier 2023), « prend acte » de la position chinoise sur Taïwan, environ 23 millions d'habitants à Taïwan, démocrates qui reprennent les deux chambres en janvier 2027 (fiche midterms). **Sources qui se contredisent** : lieu du dîner de Miami (Doral selon Fortune et la plupart, Mar-a-Lago selon une source), date du dîner (14 ou 15 décembre : le 15). Photos : Nixon et Zhou Enlai (Maison-Blanche, Nixon Library, domaine public), Nixon à la Grande Muraille (Byron Schumaker, Maison-Blanche, domaine public), Deng et Carter (Maison-Blanche, Archives nationales, domaine public), Pelosi et Tsai Ing-wen (Wang Yu Ching, Bureau présidentiel de Taïwan, **CC BY 2.0**), marins repêchant le ballon (Tyler Thompson, US Navy, domaine public), Trump et Xi à Busan (Daniel Torok, Maison-Blanche, domaine public), port de terres rares (photo de l'article du site, lieu non indiqué).
    **47 Le soft power** : 6 chapitres (concept de Nye ; culture de masse ; guerre froide et diplomatie culturelle ; démantèlement de 2025 ; image qui s'effondre ; soft power qui se perd vite). Périmètre : rien du plan Marshall (05), des GAFAM (38), des chiffres d'Open Doors (32, 46), du rêve américain (17), de la grève des scénaristes (42), de l'OTAN (45) ni de la Chine en général (46). **Vérifié par recherche le 23 décembre 2026** : Brand Finance du 20 janvier 2026 (États-Unis premiers à 74,9 contre 79,5, plus forte baisse des 193 pays ; Chine deuxième à 73,5, seul pays du top 10 en hausse, sa réputation dépasse celle des États-Unis ; seule la notoriété américaine ne baisse pas) ; Pew du 23 juin 2026 (42 151 personnes dans 36 pays, opinion favorable médiane de 37 % envers les États-Unis, confiance dans Trump à 23 % : lus dans des résumés de presse, pas dans le rapport) et du 15 juillet 2026 (Chine mieux vue que les États-Unis dans la plupart des pays, première fois depuis près de vingt ans) ; CFR (27 juillet 2026, lu) : confiance en Xi supérieure de dix points à celle en Trump dans les vingt pays suivis depuis 2023, Gallup 2025 (Chine 36 %, États-Unis 31 % sur plus de 130 pays), les États-Unis gardent l'avantage dans six pays seulement (Inde, Japon, Philippines, Corée du Sud, Israël, Pologne), Suède 83 % puis 31 % et Canada 83 % puis 35 % pour « partenaire fiable » ; CNC (30 décembre 2025) : films français 37,7 %, américains 35,8 % ; Rubio (10 mars 2025) : 83 % des programmes de l'USAID annulés ; Lamberth (7 et 17 mars 2026) et cour d'appel (10 novembre 2026) pour la Voix de l'Amérique ; démission de onze des douze membres du conseil Fulbright le 11 juin 2025 ; loi Fulbright du 1er août 1946, plus de 400 000 boursiers ; tournée de Gillespie de mars à mai 1956, commencée en Iran ; Euro Disney ouvert le 12 avril 1992 et Mnouchkine associée au mot « Tchernobyl culturel » ; USIA du 1er août 1953 au 1er octobre 1999, USAID du 3 novembre 1961 ; GTA VI (19 novembre 2026, article du site) ; Carnegie du 29 septembre 2026. **De mémoire, à revérifier** : « soft power » forgé en 1990, trois sources de Nye (culture, valeurs politiques, politique étrangère), « smart power », exception culturelle défendue dans les négociations commerciales de 1993, Voix de l'Amérique née pendant la Seconde Guerre mondiale et diffusant « en dizaines de langues », Armstrong qui renonce à l'URSS en 1957 après Little Rock, image américaine qui remonte avec Obama après la guerre d'Irak, attraction « surtout de la société » (analyse, non sourcée), usage du mot soft power par la Corée du Sud, le Japon et la France. **Sources qui se contredisent** : aucune relevée ; les valeurs Pew de juin 2026 viennent de la presse (SCMP, Axios, Newsweek) et le texte écrit seulement « médiane de 37 % ». Photos : Joseph Nye (Chatham House, **CC BY 2.0**), Euro Disney (Yolanl, **CC BY 4.0**), Louis Armstrong (Joop van Bilsen / Anefo, Archives nationales des Pays-Bas, CC0), Fulbright en 1960 (Bachrach, domaine public), enseigne de l'USAID (G. Edward Johnson, **CC BY 4.0**), Times Square (Nkon21, **CC BY-SA 4.0**).
    **Royaume-Uni, fiches 01 à 05 « cours complet » refaites le 23 décembre 2026** (demande « passe au Royaume-Uni, fiche 1 à 5 », même méthode que les États-Unis : `python3 outils/civi-express/cours/bati.py <module>` avec `META['dossier']='royaume-uni'` et `pays='Royaume-Uni'` ; modules `empire.py`, `revolution.py`, `thatcher.py`, `newlabour.py` et **`systeme_uk.py`** ; pages `l-empire-britannique`, `la-revolution-industrielle`, `l-ere-thatcher`, `new-labour-et-tony-blair`, `le-systeme-politique` ; anciens modules de `fiches/` marqués `REMPLACEE`). **Piège de nommage** : `cours/` contient aussi les modules **espagnols** (`systeme.py`, `monarchie.py`, `partis.py`, `memoire.py`, `autonomies.py`, `corruption.py`…) : pour les fiches 06 à 28 du Royaume-Uni, nommer le module avec le suffixe `_uk` (`monarchie_uk.py`…), sinon on écrase le cours espagnol (arrivé pour `systeme.py`, restauré par `git checkout`). Mots, article du site et 3 sources de chaque ancienne fiche repris (sources retestées : 200, sauf `votes.parliament.uk` qui répond 403 aux robots). Accents : Empire grenat `#9b2335`, révolution industrielle terre cuite `#b4501a`, Thatcher bleu `#1f4e96`, New Labour rouge `#c4302b`, système politique indigo `#4a3f8f`. Photos : recadrages 3:2 sous un nom en `-2` (`python3 …/crop32.py <nom> <fx> <fy>` du scratchpad, originaux supprimés après `grep`), portraits de l'ancienne fiche en cartes `pers`. **Piège** : dans une carte `lignes`, le 3e champ est un **pourcentage de largeur de barre (100 au plus)**, pas la valeur (412 donnait une barre de 412 % et un défilement horizontal de 2 700 px). **Calibrage de l'équilibre** (1280 px, mesuré sur ces cinq fiches) : un paragraphe FR tient en 5 lignes (144 px) jusqu'à environ 415 caractères et passe à 6 (173 px) au-delà ; un paragraphe EN reste à 4 lignes (116 px) en dessous d'environ 346 caractères : viser FR 370 à 410 et EN 350 à 415 ; un titre de sous-partie de plus de 58 caractères passe sur 2 lignes (+27 px) ; un titre de carte `lignes` ou `texte` de plus de 29 caractères aussi. Valeurs finales (écart texte moins colonne, FR puis EN, chapitres 1 à 6) : 01 `[-26,8,-20,-42,-13,-19]` / `[-26,22,-6,-42,21,-33]` ; 02 `[18,2,-14,-34,-29,-39]` / `[37,27,-13,-34,13,-21]` ; 03 `[-18,-39,-42,22,-39,-13]` / `[-19,-39,-42,41,-39,2]` ; 04 `[18,41,-21,27,-42,21]` / `[18,41,-21,41,-21,1]` ; 05 `[-45,-19,21,-42,-17,-26]` / `[-5,2,22,-42,3,-5]`. Test à 1280 et 390 px, FR et EN : aucune erreur, aucun défilement de côté, aucune image cassée, 0 tiret cadratin. Une même image de partage : titre sur 1 ou 2 lignes, les visages de Thatcher et de Blair (gros plans recadrés en 3:2) restent à droite du titre.
    **01 L'Empire britannique** : 6 chapitres (un empire né du commerce plus que d'un plan ; l'Inde, cœur de l'Empire ; l'apogée ; la « mission civilisatrice » tenue par la force ; un empire qui s'effondre en une génération ; ce qu'il en reste : frontières, territoires, Chagos). Périmètre : ni le Commonwealth (16) ni la mémoire de l'Empire (17 : excuses, réparations, statues, indemnités de 1833). **Vérifié** (anciennes vérifications des 8 et 13 décembre) : Plassey (1757) et diwani (1765), révolte de 1857 et loi de 1858, durbar de 1877, Kipling (1899, adressé aux États-Unis), Amritsar (13 avril 1919, bilan officiel de 379), Quit India (1942), Radcliffe, Suez et Eden, Ghana (1957), traité des Chagos du 22 mai 2025 (non ratifié, projet de loi mis de côté en avril 2026), visas BN(O) (189 347, Home Office, 26 novembre 2026), YouGov du 29 janvier 2025 (33 %, 39 %, 21 %). **De mémoire, à revérifier** : charte de 1600 de la Compagnie, armée de la Compagnie d'environ 200 000 hommes vers 1800 (estimation courante), traite interdite en 1807, guerre de l'opium (1842 pour Hong Kong), dominions (Canada, Australie, Nouvelle-Zélande, Afrique du Sud), ligne « du Cap au Caire », mandats de la Palestine et de l'Irak, dominions signataires de Versailles, 412 millions d'habitants en 1913 et 35,5 millions de km² en 1920 (confirmés par recherche : les deux dates diffèrent), estimation indienne de plus de 1 000 morts à Amritsar, part de l'Inde dans le PIB mondial (Maddison, 24 % en 1700, 4 % en 1950), quatorze territoires d'outre-mer, Palestine quittée en 1948. Photos : jubilé de diamant de 1897 (Gow, domaine public, héros), Deptford vers 1683 (domaine public), durbar de 1903 (domaine public), impacts de balles de Jallianwala Bagh (Adam Jones, CC BY-SA 2.0, attribution exigée), réfugiés du Pendjab en 1947 (domaine public), Port-Saïd 1956 (IWM, domaine public).
    **02 La révolution industrielle** : 6 chapitres (pourquoi le Royaume-Uni d'abord ; l'usine remplace l'atelier ; le chemin de fer ; le coût humain ; les ouvriers s'organisent et l'État encadre ; premier industriel, premier désindustrialisé). Périmètre : ni Thatcher ni la grève des mineurs (03), ni le « levelling up » (28), ni la City (27). **Vérifié** (anciennes vérifications) : Newcomen (1712), Boulton & Watt (1775, redevance du tiers du charbon économisé), Cromford (Arkwright, 1771), famine du coton (Free Trade Hall du 31 décembre 1862, lettre de Lincoln du 19 janvier 1863, environ 80 % du coton brut américain), Liverpool-Manchester (1830), heure des chemins de fer (1840, 1847, loi de 1880), citadins 34,8 % / 50,2 % / 77,0 %, loi sur les usines de 1833 (quatre inspecteurs), rapport Chadwick (1842), loi de santé publique de 1848, parts de la production mondiale (Bairoch, 1,9 % et 22,9 %), emploi industriel (33,4 % en 1970, 7,2 % en 2023), Kellingley (2015), Ratcliffe (2024), British Steel nationalisé (16 juillet 2026), DUKES 2026 (120 000 tonnes). **De mémoire, à revérifier** : Banque d'Angleterre de 1694, thèse des salaires élevés et du charbon bon marché, Engels (livre de 1845), luddites (1811-1816) et peine de mort pour bris de machines (1812), syndicats autorisés en 1824, Charte du peuple (1838, six points) et pétitions de 1,3 et 3,3 millions de signatures, loi des dix heures (1847), Reform Act de 1867, TUC de 1868, plus d'un million de mineurs en 1913, 4 inspecteurs et le détail de la loi de 1833. Photos : *Coalbrookdale by Night* (Loutherbourg, domaine public, héros), machine Boulton & Watt de 1786 (Tony Hisgett, CC BY 2.0), salle de tissage de 1835, ligne Liverpool-Manchester de 1831 et gravure de Doré de 1872 (domaine public), Ratcliffe-on-Soar (Malcolm Neal, Geograph, CC BY-SA 2.0).
    **03 L'ère Thatcher** : 6 chapitres (un pays en crise et un consensus qui craque ; la rupture, l'inflation d'abord ; les Malouines et le triomphe de 1983 ; la grève des mineurs ; privatiser, le « capitalisme populaire » ; la chute). Périmètre : ni New Labour (04), ni le Brexit (13), ni l'État-providence (24), ni le logement (25, seulement le Right to Buy), ni la City et le Big Bang (27), ni la désindustrialisation (02). **Vérifié** (anciennes vérifications des 8 et 13 décembre) : prêt du FMI (1976), hiver du mécontentement (29,5 millions de journées de grève), « Iron Lady » (1976), budget de 1981 et 364 économistes, Gallup de décembre 1981 (25 %), chômeurs (1,2 puis 3,2 millions), inflation (21,9 % puis 3,7 %), Malouines (2 avril - 14 juin 1982, 255 et 649 morts), Belgrano, élections de 1983 et 1987, lois de 1980, 1982 et 1984, 6 mars 1984 et Orgreave, « enemy within », enquête sur Orgreave ouverte le 26 mars 2026, privatisations (BT 1984, gaz 1986, BA 1987, eau 1989), actionnaires individuels (moins de 3 millions, près de 11 millions), Gini (0,25, 0,34), poll tax et émeute du 31 mars 1990, Bruges (1988), Howe (1er et 13 novembre 1990), premier tour du 20 novembre (204 contre 152), départ le 28 novembre, syndiqués (13,2 puis 6,6 millions), Employment Rights Act, livre blanc sur l'eau du 20 janvier 2026. **De mémoire, à revérifier** : date de l'élection du 3 mai 1979, influence de Hayek et de Friedman, « chômage jamais vu depuis les années 1930 », naissance du SDP en 1981, stockage de charbon dans les centrales, « super-État européen » (formule de Bruges), mort le 8 avril 2013, fêtes dans d'anciens villages miniers. Photos : portrait de 1983 (Rob Bogaerts / Anefo, CC0, héros et image de partage), Camp David 1986 (Maison-Blanche, domaine public), marins du HMS Cardiff (Ken Griffiths, CC BY-SA 4.0), défilé de 1984 (Nick, Bristol, CC BY 2.0), station de British Telecom (sludgegulper, CC BY-SA 2.0), Trafalgar Square 1990 (James Bourne, CC BY-SA 4.0).
    **04 New Labour et Tony Blair** : 6 chapitres (reconstruire un parti qui peut gagner ; 1997, le raz-de-marée qui rassure ; un marché corrigé ; l'Irak ; 2008 ; un héritage qui divise). Périmètre : ni l'Écosse, le pays de Galles et l'Irlande du Nord (09 à 11), ni la Special Relationship (15), ni les Lords (07), ni le NHS (26), ni l'État-providence (24). **Vérifié** : clause IV (1918, conférence d'avril 1995), Giddens (1998), 418 et 165 sièges (1997), indépendance de la Banque (6 mai 1997), salaire minimum (3,60 puis 12,71 livres), « Education, education, education », dossier des 45 minutes, marche du 15 février 2003, vote du 18 mars (412 contre 149), Robin Cook, rapport Chilcot (2016), Northern Rock (14 septembre 2007, nationalisée le 22 février 2008), plan d'octobre 2008 (37 milliards, RBS et Lloyds), notes de frais (8 mai 2009), 29,0 % en 2010, Blair au « Board of Peace » (16 janvier 2026), démission de Starmer (22 juin 2026). **De mémoire, à revérifier** : mort de John Smith en 1994, Blair élu chef à 41 ans (21 juillet 1994) et député de 1983, 336 sièges conservateurs en 1992, rivalité Blair-Brown, Brown Premier ministre en juin 2007, financements privés (PFI), baisse de la pauvreté des enfants, Corbyn puis Starmer et la majorité de 2024 avec un tiers des voix, institut de conseil de Blair. Photos : Blair à Noordwijk, 23 mai 1997 (Communautés européennes, CC BY 4.0, héros), Methodist Central Hall (Colin, CC BY-SA 4.0), Banque d'Angleterre (Diliff, CC BY-SA 3.0), Brown au CBI (Mark Hillary, CC BY 2.0), marche de 2003 (Simon Rutherford, CC BY 2.0), Northern Rock (Dominic Alves, CC BY 2.0). Sur l'image de partage, Blair est un gros plan recadré en 3:2 (yeux et nez).
    **05 Le système politique** : 6 chapitres (une Constitution non écrite ; le Parlement est souverain ; le gouvernement sort des Communes ; l'opposition fait partie du système ; la « dictature élective » et ses contrepoids ; un système souple qui dépend de la retenue). Périmètre : ni la monarchie (06), ni les Lords (07), ni les partis et le mode de scrutin (08), ni la dévolution (09 à 11), ni le Brexit (13). **Vérifié** (anciennes vérifications) : Grande Charte (15 juin 1215, annulée le 24 août, trois articles en vigueur), Fixed-term Parliaments Act (2011, abrogé en 2022, deux tiers), Septennial Act (1716), Burmah Oil (21 avril 1964, 3 contre 2) et War Damage Act (1965), Dicey (Oxford 1882-1909), 427 places pour 650 députés, PMQs (essai du 18 juillet 1961, permanent le 24 octobre), caméras (21 novembre 1989), Hailsham (9 octobre 1976), arrêt Miller (24 septembre 2019, onze juges), Cour suprême (1er octobre 2009), Walpole (1742), Burnham Premier ministre le 20 juillet 2026 (« septième depuis 2016 »), IfG (92 députés et 61 assistants), European Partnership Bill (397 contre 116, 7 décembre 2026). **De mémoire, à revérifier** : contenu du Bill of Rights de 1689, Human Rights Act (2000, déclaration d'incompatibilité sans annulation), motion du 28 mars 1979 (311 contre 310), « payroll vote » et whips, salaire du chef de l'opposition depuis 1937, durée « cinq semaines » de la suspension de 2019 (annoncée le 28 août jusqu'au 14 octobre), Parlement qui reprend le 25 septembre. Photos : palais de Westminster (Julian Herzog, CC BY 4.0, héros), Grande Charte (domaine public), Dicey (domaine public), porte de Downing Street (UK Government, OGL), questions au Premier ministre (UK Parliament, CC BY 3.0), Cour suprême (Paul the Archivist, CC BY-SA 4.0), Gina Miller (Keith Edkins, CC BY-SA 4.0), Boris Johnson (OGL), Burnham au G20 (photo d'un article du site, crédit inconnu).
    **Royaume-Uni, fiches 06 à 10 « cours complet » refaites le 23 décembre 2026** (demande « ou8 » à « Je refais les fiches 6 à 10 du Royaume-Uni ? », même méthode : `python3 outils/civi-express/cours/bati.py <module>`, modules **`monarchie_uk.py`, `lords_uk.py`, `partis_uk.py`, `ecosse_uk.py`, `galles_uk.py`** (suffixe `_uk` : le dossier `cours/` contient aussi des modules espagnols de même nom, `monarchie.py`, `partis.py`, `autonomies.py`…) ; pages `la-monarchie`, `la-chambre-des-lords`, `les-partis-et-les-elections`, `l-ecosse-et-l-independance`, `le-pays-de-galles` ; anciens modules de `fiches/` marqués `REMPLACEE`). Mots, article du site et 3 sources de chaque ancienne fiche repris (sources de la fiche 08 : ERS, YouGov, Commons Library ; adresses inchangées). Accents : monarchie or sombre `#8a6410`, Lords prune `#6b2d5c`, partis sarcelle `#0f6e7a`, Écosse bleu `#0b4f8a`, Galles vert `#2b7a2e`. Photos : recadrages 3:2 sous un nom en `-2` (`monarchie-reine-anne-lords-2`, `lords-pairs-hermine-1911-2`, `lords-salisbury-1927-2`, `partis-bureau-de-vote-2024-2`, `partis-keir-hardie-2`, `partis-starmer-2024-2`, `partis-farage-2024-2`, `ecosse-rassemblement-glasgow-2019-2`, `ecosse-articles-union-1707-2`, `ecosse-drapeaux-europe-2019-2`, `ecosse-salmond-2008-2`, `galles-marche-cardiff-2022-2`, `galles-panneau-araf-2`), onze originaux inutiles supprimés après `grep` ; aucune photo neuve (Wikimedia n'a pas été sollicité), la seule image reprise d'une autre fiche est `systeme-lords.webp` (chapitre 6 des Lords). Un héros vertical (bureau de vote, fiche 08) va dans la colonne de 400 px sans recadrage ; `META['photo']` donne l'image de partage (3:2). **Équilibre** (écart texte moins colonne, 1280 px, FR puis EN, chapitres 1 à 6) : 06 `[36,42,-32,-25,-28,22]` / `[36,63,-33,-25,-28,36]` ; 07 `[-22,45,-32,-40,-21,-24]` / `[-3,59,-33,-25,-21,-4]` ; 08 `[38,-27,-4,38,-32,24]` / `[60,15,-3,38,-32,25]` ; 09 `[16,17,19,-39,-4,-14]` / `[-24,16,19,-39,17,-13]` ; 10 `[-45,38,42,-39,-27,-33]` / `[-24,38,57,-39,9,-33]`. Test à 1280 et 390 px, FR et EN : aucune erreur, aucun défilement de côté, aucune image cassée, 0 tiret cadratin. Enseignements : un titre de sous-partie de plus de 58 caractères passe sur deux lignes (+ 27 px) : le raccourcir dans les deux langues ; une carte `lignes` de 5 rangées fait 369 px (4 rangées 299, 3 rangées 235) et une source de plus de ~30 caractères la rallonge d'une ligne ; un `texte` de 4 lignes fait 188 à 209 px, de 3 lignes 173, de 2 lignes 152.
    **06 La monarchie** : 6 chapitres (un roi qui règne sans gouverner ; consulter, encourager, avertir ; un symbole, le visage de la continuité ; l'argent de la Couronne ; une légitimité qui dépend de l'opinion ; Charles III et la monarchie de demain). Périmètre : rien du Bill of Rights ni de Walpole (05), des Lords (07), du Commonwealth (16) ni de la mémoire de l'Empire (17). **Vérifié** (anciennes vérifications, 8 et 13 décembre 2026) : dernier refus d'une loi, reine Anne, 11 mars 1708 (Scottish Militia Bill, conseil des ministres) ; Bagehot (1867, trois droits, « mystery is its life ») ; discours du Trône du 7 novembre 2023 ; vingt-sept lettres de 2004-2005, Cour suprême le 26 mars 2015, publication le 13 mai ; « We will meet again » (5 avril 2020, environ 24 millions) ; chapelle ardente (environ 250 000, jusqu'à 24 h d'attente) ; Truss nommée à Balmoral le 6 septembre 2022 ; Civil List Act de 1760 ; incendie de Windsor (20 novembre 1992), impôt sur le revenu annoncé le 26 ; Royal Trustees (2023 : 25 % à 12 % ; revue du 26 juin 2026 : 99,9 M£ en 2027-28, 20,5 %) ; Sovereign Grant 86,3 M£ puis 132,1 M£ (dont 60 M£ pour Buckingham) ; Diana (31 août 1997, allocution du 5 septembre) ; Andrew (Newsnight le 16 novembre 2019, titres retirés le 30 octobre 2025, **arrêté le 19 février 2026 puis relâché sous enquête, aucune poursuite annoncée dans les sources lues**, le roi : « la loi doit suivre son cours ») ; YouGov d'octobre 2026 (64 %, 81 %, 46 %) ; cancer annoncé le 5 février 2024 ; retour de Harry et Meghan (août 2026). **De mémoire, à revérifier** : exécution de Charles Ier (1649), retour de 1660, révolution de 1688 ; couronnement de 1953 premier télévisé et absence d'effet juridique du couronnement ; « un souverain avisé n'a pas besoin d'autre pouvoir » (Bagehot) ; famille restée à Balmoral en 1997 et drapeau en berne « pour la première fois » ; John Major annonçant l'impôt ; duché de Lancastre ; Charles « héritier resté le plus longtemps en attente » et famille plus réduite ; mouvement Republic et Graham Smith (signalement d'Andrew, lu dans une recherche) ; ordre de succession (William, George, Charlotte, Louis, Harry) ; règnes de 70, 63 et 59 ans ; « quinze Premiers ministres ». Photos : cortège du couronnement (Katie Chan, **CC BY-SA 4.0**), Diana (John Mathew Smith, **CC BY-SA 2.0**), Élisabeth II (Joel Rouse, MoD, OGL 3.0), Charles III (Maison-Blanche, domaine public), Bagehot (gravure, domaine public), reine Anne (Tillemans, domaine public) ; les photos de Buckingham, du discours du Trône (Lords), de la veillée et des fleurs de 1997 viennent de l'ancienne fiche (licences non relevées).
    **07 La Chambre des lords** : 6 chapitres (une chambre sans électeurs ; la convention de Salisbury ; une chambre de relecture ; les héréditaires ; une assemblée de seniors ; un siècle d'échecs de réforme). Périmètre : rien de Hailsham ni de la Cour suprême (05), du discours du Trône (06), des partis (08). **Vérifié** : « budget du peuple » (présenté le 29 avril 1909, rejeté le 30 novembre ; Parliament Act voté par 131 voix contre 114 en août 1911) ; Hunting Act (18 novembre 2004, Parliament Acts) ; Salisbury-Addison (16 pairs travaillistes sur plus de 760) ; Life Peerages Act 1958 (baronne Swanborough, 21 octobre 1958) ; crédits d'impôt (26 octobre 2015, 289 contre 272, 4,4 Md£, Osborne recule le 25 novembre, rapport Strathclyde du 17 décembre) ; aide à mourir (Commons le 20 juin 2025, commission des Lords depuis le 14 novembre, 14 jours, plus de 1 200 amendements, tombée le 24 avril 2026) ; compromis Weatherill (révélé le 2 décembre 1998), élection de Thurso (19 avril 2016, 3 électeurs, 7 candidats) ; loi de 2026 (sanction royale le 18 mars, derniers héréditaires partis le 29 avril) ; Levy arrêté (juillet 2006), Blair témoin le 14 décembre 2006, pas de poursuite (20 juillet 2007), loi de 1925 ; GOV.UK du 26 novembre 2026 (retraite à 85 ans à partir de juillet 2029, 80 ans en 2034, seuil de 20 %) ; Communes, 4 février 2003 ; Lords, 21 janvier 2026 (261 contre 150, réseaux sociaux). **De mémoire** : réduction du délai à un an en 1949 ; « le même pouvoir jusqu'en 1911 » et « pas pour un budget depuis deux siècles » ; Peerage Act de 1963 et renonciation de Benn (juillet 1963) ; abandon de la réforme Wilson (avril 1969) et du projet Clegg (août 2012) ; Cranborne ; commission des nominations qui ne vérifie que l'honorabilité ; « près de 200 crossbenchers » ; « le retour d'un tiers » des derniers exclus en juin 2026 (Wikipédia, non revérifié) ; indemnité de 371 £ ; « deuxième assemblée du monde ». Photos : chambre en 2022 (House of Lords, **CC BY 2.0**), portraits de Grey-Thompson et Falconer (Roger Harris, Parlement, **CC BY 3.0**), Lloyd George (Library of Congress, domaine public), Salisbury (Bassano, 1927, domaine public) ; `systeme-lords.webp` : lieu et auteur non relevés (la légende décrit seulement ce qu'on voit).
    **08 Les partis et les élections** : 6 chapitres (deux partis nés de deux classes ; scrutin majoritaire ; référendum de 2011 ; vote qui ne suit plus la classe ; fragmentation ; quel système demain). Périmètre : rien de la clause IV ni de 1997 (04), de la fusion des pouvoirs (05), du SNP en détail (09), du référendum de 2016 (13). **Vérifié** : LRC du 27 février 1900, Taff Vale (grève d'août 1900, Lords en juillet 1901, 23 000 £), 29 députés en 1906, MacDonald le 22 janvier 1924 ; 1951 (48,0 % et 321 contre 48,8 % et 295) ; 2024 (Labour 411 sièges et 33,7 %, Reform 5 sièges et 14,3 %, lib-dém 72 et 12,2 %, participation environ 60 %, deux grands partis à 57,4 %) ; 1983 (25,4 %, 23 sièges) ; 2015 (UKIP 12,6 %, un siège) ; rapport Jenkins (octobre 1998) ; référendum du 5 mai 2011 (67,9 %, participation 42 %, 10 zones sur 440) ; 2019 (Ipsos, catégories C2DE) ; locales du 7 mai 2026 (ERS : Reform environ 1 450 sièges, Verts 441, Labour -1 498, conservateurs -563, 385 quartiers sous un tiers, Wakefield 39,1 % et 92,1 %) ; Jenrick (15 janvier 2026) ; YouGov du 6-7 décembre 2026 ; **projet de loi sur la représentation du peuple (vote à 16 ans) déposé le 12 février 2026, deuxième lecture le 2 mars, transmis aux Lords le 3 septembre (HL Bill 47) ; issue aux Lords inconnue, le cours ne conclut pas** ; accord Farage-Bardella du 4 septembre. **De mémoire** : Hardie « mineur » ; Clegg vice-Premier ministre ; « mur rouge » et reprise de ses sièges en 2024 ; Cameron et la coalition ; « petit compromis misérable » (Irish Times) ; référendum de 1975 seul référendum national avant 2011 ; majorité de 80 sièges de 2019, la plus forte depuis 1987 ; élection au plus tard en 2029 ; scrutins mixtes d'Écosse et du pays de Galles. Sources qui se contredisent : 1 452 ou 1 454 sièges pour Reform (Commons Library 1 454, cours « environ 1 450 »). Photos : bureau de vote de Hull (Hullian111, **CC BY-SA 4.0**) ; Johnson, Starmer (Downing Street), bulletin de 2011, Farage (Trago Mills), Hardie : crédits de l'ancienne fiche, non relevés ici.
    **09 L'Écosse et l'indépendance** : 6 chapitres (une nation qui a gardé ses institutions ; la dévolution ; le SNP au pouvoir ; 2014 ; Brexit et blocage juridique ; où en est l'indépendance). Périmètre : rien de la souveraineté du Parlement (05), du scrutin majoritaire (08), du pays de Galles (10), du Brexit en général (13). **Vérifié** : Darién (14 juillet 1698, environ 2 000 morts, un quart des liquidités, Équivalent de 398 085 £) ; verdict « non prouvé » aboli (sanction royale le 30 octobre 2025) ; SNP fondé le 7 avril 1934, octobre 1974 (11 députés, plus de 30 %), rapport McCrone publié en 2005 ; 1er mars 1979 (51,62 %, 32,9 % des inscrits) ; Claim of Right du 30 mars 1989 ; 11 septembre 1997 (74,29 % et 63,48 %) ; Scotland Act 1998 ; Dewar du 13 mai 1999 au 11 octobre 2000 ; 2007 (47 contre 46), 2011 (69 sièges sur 129), accord d'Édimbourg (15 octobre 2012), livre blanc (26 novembre 2013), loi de 2013 sur le vote à 16 ans, Osborne (13 février 2014), « Vow » (16 septembre), 18 septembre 2014 (55,30 %, 44,70 %, participation 84,59 %), commission Smith (27 novembre), Scotland Act 2016 ; 2015 (56 sièges sur 59) ; refus de Johnson (14 janvier 2020) ; arrêt de la Cour suprême (23 novembre 2022, [2022] UKSC 31) ; démission de Sturgeon (15 février 2023) ; SPICe (7 mai 2026 : SNP 58, Reform 17, Labour 17, Verts 15, conservateurs 12, lib-dém 10, participation 53,2 %) ; Ipsos pour STV (novembre 2026) ; sommet de Cardiff (14 septembre 2026) ; **recherche du 23 décembre 2026** : le Parlement écossais vote par 72 voix contre 55 une demande de décret de l'article 30 (date non trouvée, après les élections de mai ; le cours dit « après les élections de mai 2026 »), Burnham dit à Swinney à Glasgow le 23 juillet que l'indépendance est « off limits » et le répète ensuite (Al Jazeera, STV, Irish News). **De mémoire** : 5,5 millions d'habitants ; droit, Église presbytérienne et écoles gardés après 1707 ; 62 % pour rester dans l'UE en 2016 ; « une fois par génération » ; Darling et le camp du non, sondage donnant le oui en tête avant le vote ; Swinney Premier ministre depuis 2024 ; scrutin mixte « conçu pour empêcher une majorité » ; « première fois au Royaume-Uni qu'on vote à 16 ans ». Photos : Glasgow (Lorna M. Campbell, **CC BY-SA 4.0**) ; Perth, Holyrood, Union, Salmond, Royal Mile : crédits de l'ancienne fiche ; Dewar (© Communautés européennes, attribution) ; Sturgeon (département américain de l'Éducation, domaine public) ; Swinney (gouvernement écossais, **CC BY 2.0**).
    **10 Le pays de Galles** : 6 chapitres (un pays annexé qui a gardé sa langue ; Tryweryn ; la dévolution ; un pays qui fait ses propres choix ; industrie et mémoire ; 2026 et l'indépendance). Périmètre : rien de la révolution industrielle (02), de la grève des mineurs (03), du scrutin majoritaire (08), de l'Écosse (09), de l'identité anglaise (12). **Vérifié** : lois de 1536 et 1543 ; titre de prince de Galles (1301, Charles en 1958, Caernarfon le 1er juillet 1969, neuf semaines à Aberystwyth) ; Tryweryn (loi de 1957, mise en eau en 1965, excuses de Liverpool le 19 octobre 2005, mur de Meic Stephens, « Elvis » en février 2019) ; Gwynfor Evans (Plaid fondé en 1925, président de 1945 à 1981, élu à Carmarthen le 14 juillet 1966, mort en 2005) ; 1er mars 1979 (non à 79,7 %), 18 septembre 1997 (559 419 contre 552 698, soit 6 721 voix, Carmarthenshire 65,5 %), 3 mars 2011 (63,5 %, participation 35,6 %), Senedd le 6 mai 2020 ; Morgan (« clear red water » le 11 décembre 2002, ordonnances gratuites le 1er avril 2007, loi sur les organes en vigueur le 1er décembre 2015) ; 20 mph (17 septembre 2023, pétition P-06-1407, 469 571 signatures) ; recensement 2021 (538 296, 17,8 %), 582 400 en 2001, 562 000 en 2011 ; Port Talbot (haut fourneau n° 4, 30 septembre 2024, environ 2 500 emplois) ; élection du 7 mai 2026 (Plaid 43 sièges et 35,4 %, Reform 34 et 29,3 %, Labour 9 et 11,1 %, participation 51,7 %, ap Iorwerth élu le 12 mai) ; Institute for Government (24 % puis 34 %) ; **recherche du 23 décembre 2026** : budget complémentaire de juillet (20 M£ de logement social, 40 M£ d'écoles), commission sur l'avenir constitutionnel promise ; **issue du vote du budget et création de la commission non trouvées**. **De mémoire** : 3,1 millions d'habitants ; conquête d'Édouard Ier et Conwy dès 1283 ; Welsh Not (plaque au cou, pratique de maîtres) ; S4C et la menace de grève de la faim d'Evans ; Aberfan (21 octobre 1966, 144 morts dont 116 enfants, fonds de secours mis à contribution pour d'autres terrils) ; charbon (plus de 200 000 mineurs en 1913) ; Port Talbot vers les fours électriques ; Senedd de Richard Rogers ouvert en 2006 ; règle sur les organes « imitée en Angleterre » ; les non-gallophones du Sud méfiants en 1979. Photos : marche de Cardiff (Llywelyn2000, **CC BY-SA 4.0**) ; Conwy, Senedd, panneau « Araf », mur de Tryweryn, gouvernement de 2026 : crédits de l'ancienne fiche non relevés ici.
    **Royaume-Uni, fiches 11 à 15 « cours complet » refaites le 23 décembre 2026** (demande « Oui, 11 à 15 », même méthode : `python3 outils/civi-express/cours/bati.py <module>`, modules **`irlande_nord_uk.py`, `anglaise_uk.py`, `brexit_uk.py`, `globalbritain_uk.py`, `special_uk.py`** (suffixe `_uk`) ; pages `l-irlande-du-nord-et-la-frontiere`, `l-identite-anglaise`, `le-brexit`, `la-global-britain`, `la-special-relationship` ; anciens modules de `fiches/` marqués `REMPLACEE`). Mots, article du site et 3 sources de chaque ancienne fiche repris (sources recalées sur ce que dit le cours). Accents : Irlande du Nord olive `#5a6b1a`, identité anglaise rose `#b0306a`, Brexit marine `#27306b`, Global Britain brun `#6b4a2a`, Special Relationship ardoise `#3f5566`. Photos : aucune photo téléchargée (Wikimedia était saturé) ; recadrages 3:2 sous un nom en `-2` (`anglaise-southrepps-saint-georges-2`, `anglaise-bermondsey-2025-2`, `special-bush-blair-2001-2`), cinq originaux inutiles supprimés après `grep` (`anglaise-bermondsey-2025`, `irlande-nord-oneill`, `irlande-nord-portrait-adams`, `irlande-stormont`, `special-bush-blair-2001`) ; images reprises d'autres fiches : `thatcher-portrait-thatcher`, `global-portrait-may`, `partis-portrait-johnson`, `asile-portrait-starmer`, `newlabour-portrait-blair`, `special-churchill-truman-1946` (aussi au chapitre 1 de la fiche 14), `brexit-frontiere-belleek` (chapitre 5 de la fiche 11). Les portraits d'Adams et d'O'Neill en pied ne sont pas utilisés. **Équilibre** (1280 px, écart texte moins colonne, FR puis EN, chapitres 1 à 6) : 11 `[38,-26,8,-34,17,-41]` / `[57,-26,8,1,17,-20]` ; 12 `[2,57,19,-29,-21,-26]` / `[23,57,38,-28,-21,16]` ; 13 `[59,-39,22,-39,-39,-19]` / `[59,-39,22,-35,-39,-4]` ; 14 `[-26,22,38,59,5,5]` / `[-26,22,38,60,23,5]` ; 15 `[38,30,60,-33,-14,14]` / `[38,44,60,-33,-14,14]`. Test à 1280 et 390 px, FR et EN : aucune erreur, aucun défilement de côté, aucune image cassée, 0 tiret cadratin. Enseignements : un paragraphe FR passe à 6 lignes au-delà de ~410 caractères et un EN reste à 4 lignes en dessous de ~346 ; une carte `lignes` de 4 rangées fait 299 px, mais un libellé de rangée ou un titre de plus de ~28 caractères la rallonge de 24 à 50 px (raccourcir les libellés) ; deux `fig` aux légendes de 3 lignes (264 px) ou aux légendes de 2 lignes (245 px) suffisent à remplir un chapitre de trois paragraphes.
    **11 L'Irlande du Nord et la frontière** : 6 chapitres (partition ; Troubles ; accord du Vendredi saint ; partage du pouvoir 2007-2024 ; protocole, cadre de Windsor et accord sanitaire ; argent, identité, réunification). Périmètre : rien du référendum de 2016 en général (13) ni de la réunification vue de Dublin. **Vérifié** (docstring de l'ancienne fiche, 10 décembre) : Craig (24 avril 1934), CAIN (3 532 morts, 2 058 / 1 027 / 366, 1 840 civils), Bloody Sunday (30 janvier 1972, 13 morts le jour même), Stormont suspendu le 30 mars 1972, référendums du 22 mai 1998 (71,12 % et 94,4 %), Omagh (15 août 1998, 29 morts), Paisley et McGuinness (8 mai 2007), O'Neill le 3 février 2024, recensement 2021 (45,7 % / 43,5 % ; 31,9 / 29,1 / 19,8), accord sanitaire (1er mars 2028), Executive Office (27 août 2026). **Recherche du 23 décembre 2026** : budget de Stormont (trou d'environ 1 milliard de livres, rencontre avec Burnham à Glasgow début décembre, salaires du secteur public d'environ 500 millions) ; issue de la négociation non trouvée (le cours dit seulement « demande ») ; sondage de l'université de Liverpool de décembre 2025 (47,3 % rester, 33,2 % quitter ; la formulation exacte de la seconde question n'a été lue que dans un résumé) et conclusion de mai 2026 (« pas en territoire de référendum »). **De mémoire, à revérifier** : le Government of Ireland Act de 1920, la discrimination à Derry, l'envoi de l'armée en août 1969, George Mitchell président des pourparlers, la fin de la lutte armée de l'IRA en 2005, les « frères hilares », la durée de chaque suspension de l'Assemblée, le Sinn Féin premier parti en mai 2022, le parti Alliance en progression, le « frein de Stormont » (trente députés d'au moins deux partis, GOV.UK), la sculpture « Hands Across the Divide » (1992), Craig Premier ministre jusqu'à sa mort en 1940, Hume prix Nobel 1998. Photos (licences non relevées ici, aucune photo neuve) : héros « mur de paix » de Cupar Way (22 mai 2010) ; le portrait d'O'Neill et d'autres viennent de l'ancienne fiche. Sur l'image de partage, le titre passe sur le texte de la fresque « Free Derry » (lisible).
    **12 L'identité anglaise** : 6 chapitres (britannique ou anglais ; Euro 96 et la question anglaise ; vote anglais du Brexit ; Southgate et l'Angleterre diverse ; été des drapeaux de 2025 ; loi de 2026, Banksy, deux identités qui s'ajoutent). Périmètre : ni le référendum en général (13), ni Windrush et les émeutes de 2024 (19). **Vérifié** (ancienne fiche) : Orwell (1941), ONS (15,3 % et 56,8 % en 2021, 60,4 % et 19,2 % en 2011, l'ordre des cases du questionnaire, 90,3 %), résultats par nation du 23 juin 2016, Henderson et autres (2017), lettre « Dear England » (8 juin 2021), finale du 11 juillet 2021 (Rashford, Sancho, Saka, fresque de Withington), « Operation Raise the Colours » (août 2025, Birmingham et Tower Hamlets), YouGov du 21 novembre 2025 (52 % et 36 %), EVEL (22 octobre 2015 au 13 juillet 2021), référendum du Nord-Est (4 novembre 2004, 77,9 %), loi de décentralisation (sanction royale le 29 avril 2026). **Recherche du 23 décembre 2026** : sifflets pendant deux matchs de préparation à Middlesbrough (juin 2021) et lettre de Southgate (ses joueurs ne doivent pas « se contenter de football » ; il défend le geste de s'agenouiller) ; injonctions de la Haute Cour à Oxford et à Birmingham, York refuse, Derby (environ 950 drapeaux) et Surrey (plus de 1 000), Bristol annonce le retrait en décembre 2026 (ITV) ; statue de Banksy à Waterloo Place (29 avril 2026, confirmée par Banksy, la mairie n'a pas décidé) ; la loi de 2026 crée des autorités stratégiques et un droit d'achat communautaire. **De mémoire, à revérifier** : populations des recensements (56,5 / 5,4 / 3,1 / 1,9 millions), l'Angleterre sans hymne propre, Tam Dalyell et la question de West Lothian en 1977, Southgate nommé en 2016 et demi-finale de 2018, Londres et les grandes villes pour rester, le lien entre les drapeaux de 2025 et le débat sur l'hébergement des demandeurs d'asile, les sources partielles sur « Raise the Colours » (une seule source parle de soutiens d'extrême droite : non repris). **Source qui se contredit** : l'analyse de l'UCL de septembre 2026 (identité anglaise seule de 59 % à 19 % dans des dossiers liés) va dans le sens de l'ONS (ordre des cases) : non reprise, le cours cite l'ONS. Photos : Kew Road (héros), drapeau de Southrepps, Communes (2010), « We Voted Leave », Southgate à l'entraînement (watermark « soccer.ru » en bas à gauche, non coupé), Bermondsey, portraits d'Orwell, Dalyell, Southgate et Saka : crédits de l'ancienne fiche non relevés ici.
    **13 Le Brexit** : 6 chapitres (un Européen à reculons ; référendum de 2016 ; trois ans d'impasse ; accord de commerce de 2021 ; regret et rapprochement 2025-2026 ; lignes rouges et avenir). Périmètre : ni 2019 et « Get Brexit done » (08), ni le protocole (11), ni les résultats par nation (12), ni les accords hors UE (14), ni l'immigration (18). **Vérifié** (ancienne fiche) : Cameron (24 juin 2016), résultat (17 410 742 contre 16 141 241), sondage Ashcroft (73 %, 60 %), accord de May rejeté par 432 voix contre 202 le 15 janvier 2019, référendum de 1975 (67,2 %), discours de Bloomberg (23 janvier 2013), article 50 (29 mars 2017), accord de commerce depuis le 1er janvier 2021, CER / YouGov de juin 2026 (29 % et 58 %), YouGov du 17 novembre 2026 (52 % contre 27 % ; 56 % contre 26 % ; euro obligatoire 35 % contre 43 %), GOV.UK (European Partnership Bill, 26 novembre 2026), part de l'UE dans les exportations (41,0 % en 2024), article du site (Burnham à Liverpool, Bruxelles le 20 novembre, 100 000 jeunes de chaque côté, accord sanitaire au 1er mars 2028, frais de scolarité en suspens). **Recherche du 23 décembre 2026** : le sommet du 20 novembre (déclaration commune, programme de jeunes de 18 à 31 ans pour trois ans, premier voyage au plus tard en janvier 2030, lien entre l'accord sanitaire et le programme de jeunes). **De mémoire, à revérifier** : les deux vetos français (1963, 1967) et l'entrée de 1973, le référendum organisé par le gouvernement Wilson pour calmer son parti, le rabais de Thatcher en 1984, l'euro et Schengen, les concessions de février 2016 (frein d'urgence, « union sans cesse plus étroite »), les articles de Boris Johnson de février 2016, la sortie du 31 janvier 2020 et la transition, les reports de la date de sortie, Londres et les grandes villes, la sortie d'Erasmus+ au profit du programme Turing, la position de Farage (« division complète », article du site). **Sources qui se contredisent** : date du sommet de Bruxelles (20 novembre pour presque toutes, 11 décembre pour un article) ; 1,27 million d'écart contre les chiffres arrondis ; la deuxième lecture du 7 décembre (397 contre 116) vient d'une seule source (Express & Star) : écrite « large majorité » dans le texte, chiffre dans une carte. Le chiffre de l'OBR (4 %, 15 %) vient de la presse (obr.uk refuse les robots).
    **14 La « Global Britain »** : 6 chapitres (un rôle depuis l'Empire ; slogan et revue stratégique ; AUKUS ; Ukraine ; commerce ; aide et défense). Périmètre : ni le Brexit en général (13), ni le lien avec Washington et l'accord avec Trump (15), ni le Commonwealth (16), ni la mémoire de l'Empire (17). **Vérifié** (ancienne fiche) : Acheson (5 décembre 1962), Lancaster House (17 janvier 2017), revue stratégique du 16 mars 2021 (260 ogives contre 180), HMS Queen Elizabeth (mai à décembre 2021, Yokosuka le 4 septembre), AUKUS (rappel des ambassadeurs français le 17 septembre 2021, San Diego le 13 mars 2023, article d'août 2026), NLAW (janvier 2022), Kyiv (9 avril 2022), 14 Challenger 2 (janvier 2023), Interflex (63 000 soldats), CPTPP (16 juillet 2023), accord avec le Japon (23 octobre 2020), Inde (24 juillet 2025, en vigueur le 15 juillet 2026, 4,8 milliards de livres par an), estimations de gains (0,08 %, 0,08 %, 0,13 % ; Burnham annonce 0,5 % pour l'accord avec l'UE), aide ramenée à 0,3 % (annoncée le 25 février 2025), ICAI (-42 %), traité de Northolt (27 mai 2026). **Recherche du 23 décembre 2026** : l'aide à 0,3 % du revenu national en 2027 pour une défense à 2,5 % ; ICAI et CGD (plus bas niveau depuis 1999). **De mémoire, à revérifier** : « trois cercles » de Churchill (discours de 1948 à Llandudno), siège permanent à l'ONU depuis 1945 et arme nucléaire depuis 1952, 0,7 % atteint de 2013 à 2020, la fusion du DFID dans le FCDO le 2 septembre 2020 (vérifié dans l'ancienne fiche), l'engagement de 3,5 % de La Haye (juin 2025), l'objectif de 2,32 % en 2025 puis 2,56 % en 2026 (OTAN, via CRS), « jouer au-dessus de sa catégorie ». Le cours ne reprend pas les récits de personnes de l'ancienne fiche (survol), qui n'existent plus dans ce format.
    **15 La Special Relationship** : 6 chapitres (née de la guerre ; cœur nucléaire et militaire ; Libye 1986, Blair, Syrie 2013 ; Obama et le Brexit ; Trump 2025-2026 ; relation sous tension). Périmètre : ni Suez (01), ni les Malouines (03), ni le vote de mars 2003 et Chilcot (04), ni le Brexit (13), ni AUKUS et Acheson (14). **Vérifié** (ancienne fiche) : discours de Fulton (5 mars 1946), accord de défense mutuelle (3 juillet 1958, permanent depuis 2024), UKUSA (5 mars 1946), Blair (« shoulder to shoulder »), raid sur la Libye (15 avril 1986, Kinnock et le « caniche »), Communes (29 août 2013, 285 contre 272), Obama (22 avril 2016), accord du 8 mai 2025, visite d'État du 17 septembre 2025, exportations 2024 (22,5 % / 7,0 % / 5,9 %, ONS), YouGov du 3 juillet 2026 (60 % contre 39 %), CRS du 2 décembre 2026 (relation « strained », bases ouvertes le 1er mars 2026 aux seules opérations défensives contre l'Iran, environ 10 000 militaires américains, investissements directs de 1 100 et 738,3 Md$), LSE (10 novembre 2026), Fairford (4 octobre 2026). **Recherche du 23 décembre 2026** : Burnham et Trump à New York le 22 septembre 2026 ; l'envoyé commercial de Trump accuse Londres de choisir Bruxelles (septembre 2026) ; droits américains de 25 % sur l'acier et l'aluminium maintenus ; arrangement de remplacement toujours en négociation (CRS, juillet 2026). **De mémoire, à revérifier** : la charte de l'Atlantique de 1941, le « rideau de fer » dans le discours de Fulton, l'extension d'UKUSA au Canada, à l'Australie et à la Nouvelle-Zélande, Trident fourni par les États-Unis, les bases de Mildenhall et de Lakenheath, Blair en Afghanistan (2001) et en Irak (2003), les armes chimiques de Syrie en 2013, le « pivot » d'Obama en 2011, Obama né à Hawaï et élevé en partie en Indonésie, l'invitation royale de février 2025, la baisse des droits sur les voitures britanniques dans l'accord de mai 2025. Photos : les photos de la fiche viennent de l'ancienne ; Windsor (héros), Turnberry, Fairford, Vanguard, Obama et Cameron : crédits non relevés ici.
    **Royaume-Uni, fiches 16 à 20 « cours complet » refaites le 23 décembre 2026** (demande « Oui, 16 à 20 », même méthode : `python3 outils/civi-express/cours/bati.py <module>`, modules **`commonwealth_uk.py`, `memoire_uk.py`, `asile_uk.py`, `racisme_uk.py`, `egalite_uk.py`** (suffixe `_uk` obligatoire : `cours/memoire.py` est le cours espagnol) ; pages `le-commonwealth`, `la-memoire-de-l-empire`, `l-immigration-et-l-asile`, `le-racisme-et-le-multiculturalisme`, `les-inegalites-de-genre` ; anciens modules de `fiches/` marqués `REMPLACEE`). Mots, article du site et 3 sources de chaque ancienne fiche repris. Accents : Commonwealth bleu `#2a7ab0`, mémoire de l'Empire brun `#8c4a2f`, asile sarcelle `#1b8a9c`, racisme et multiculturalisme prune `#7a2e8e`, égalité de genre rose `#d1496b`. Photos : aucune photo téléchargée (Wikimedia saturé) ; recadrages 3:2 sous un nom en `-2` (`commonwealth-drapeaux-westminster-2`, `memoire-emancipation-1834-2`, `memoire-bronzes-benin-2`, `racisme-lawrence-2`, `racisme-liverpool-2024-2`, `genre-castle-2` recadré en haut de l'image pour garder le visage) ; six originaux inutiles supprimés après `grep`. **Équilibre** (1280 px, écart texte moins colonne, FR puis EN, chapitres 1 à 6) : 16 `[-26,17,41,22,-39,38]` / `[-19,17,41,23,-39,59]` ; 17 `[-26,59,-29,-14,8,54]` / `[-2,60,-29,-35,22,54]` ; 18 `[-42,5,40,-10,-33,64]` / `[-42,-10,40,-38,-33,36]` ; 19 `[16,-28,39,23,21,57]` / `[-24,-28,39,23,-8,56]` ; 20 `[18,-39,-27,46,6,3]` / `[18,-39,-23,38,41,-11]`. Test à 1280 et 390 px, FR et EN : aucune erreur, aucun défilement de côté, aucune image cassée, 0 tiret cadratin. Images de partage : titres sur 1 ou 2 lignes ; fiche 17 : photo de la statue de Colston couchée (sombre, titre lisible) ; fiche 18 : un homme en gilet de sauvetage rouge, visiblement Rishi Sunak, partage la photo avec des agents de la Border Force (la légende ne le nomme pas, l'ancienne fiche non plus : ne pas le nommer sans source).
    **16 Le Commonwealth** : 6 chapitres (de l'Empire aux dominions 1914-1931 ; 1949 un club d'États libres ; un club de valeurs contre Londres ; royaumes devenus républiques ; un réseau sans pouvoir mais attractif ; 2026 Antigua, Gambie, Glasgow). Périmètre : le discours du roi à Antigua sur l'esclavage reste à la fiche 17. Vérifié (anciennes vérifications) : Balfour 1926, Westminster 1931, déclaration de Londres (1949), boycott d'Édimbourg 1986, Barbade république (30 novembre 2021), Gabon et Togo (juin 2022), CHOGM d'Antigua (novembre 2026, plus de 500 M$ d'engagements), observateurs de la Gambie (7 décembre 2026). **De mémoire, à revérifier** : adoption du statut de Westminster en 1942 (Australie), 1947 (Nouvelle-Zélande) et jamais par Terre-Neuve, tournée royale de 1953-1954, chiffres des 33 petits États parmi les 56, 22 % contre 10 % des exportations britanniques, référendum australien de 1999 (54,87 % contre 45,13 %).
    **17 La mémoire de l'Empire** : 6 chapitres (1833 l'abolition qui indemnise les maîtres ; le Kenya ; statues Colston et Rhodes ; bronzes du Bénin ; excuses et réparations 2026 ; peut-on payer pour le passé). Périmètre : ni Amritsar, partition, Suez, Chagos (01) ni la Barbade (16). **Vérifié par recherche le 23 décembre 2026** : tribune de Burnham (30-31 octobre 2026, ouvert à des excuses, pas à des réparations, initiative sur la dette), YouGov des 2-3 novembre 2026 (52 % pour des excuses contre 37 %, 21 % pour des réparations), CARICOM (« des excuses sans réparation sont incomplètes »), Assemblée nationale française (adoption en première lecture par 134 voix contre 0, 49 abstentions, deux comités dont la dette envers Haïti, 5 décembre 2026, CMC / Jamaica Gleaner), Cambridge (116 bronzes, février 2026), Horniman (72 objets, novembre 2022). Anciennes vérifications : indemnité de 20 millions de livres, 40 % des dépenses de l'État, Mau Mau (Hague, 6 juin 2013, 5 228 plaignants, 19,9 M£), Colston (7 juin 2020, acquittements janvier 2022), Rhodes (Oriel, 2021), British Museum Act 1963, Église d'Angleterre (100 M£, 10 janvier 2023), Miliband (4 novembre 2026). **De mémoire, à revérifier** : loi d'abolition du 28 août 1833 et apprentissage jusqu'au 1er août 1838, dette remboursée en 2015, 2 500 esclaves de John Gladstone et excuses de Charles Gladstone en 2023, Hola (3 mars 1959, onze morts), Hanslope Park en 2011, expédition britannique de Benin City en 1897 (environ 1 200 hommes), statue de Colston de 1895, Rhodes Premier ministre du Cap en 1890, « retain and explain » de Jenrick (janvier 2021), Sunak (« unpick our history »), 24 000 Md$ du Brattle Group (2023) contre 3 600 Md$ de PIB. Photos : crédits inconnus (anciennes fiches), sauf mention.
    **18 L'immigration et l'asile** : 6 chapitres (immigration légale après le Brexit ; traversées de la Manche ; plan Rwanda ; hôtels, barge, Epping ; durcissement travailliste ; enjeu politique). Périmètre : ni Windrush ni émeutes de 2024 (19), ni BN(O) (01), ni référendum de 2016 (13). **Vérifié** : ONS (solde migratoire 944 000 puis 77 000, plus bas depuis 1997 hors pandémie), traversées (299 en 2018, 45 774 en 2022, 41 472 en 2025, environ 25 100 au 16 décembre 2026, record d'une journée le 5 décembre), hôtels (56 018 puis 16 021), livre blanc du 12 mai 2025, réforme Mahmood du 17 novembre 2025 (protection de trente mois, vingt ans pour s'installer, demandes à partir du 2 mars 2026), « un pour un » (27 920 arrivées, 1 117 admis, 1 087 renvoyés, fin le 30 septembre 2026), loi du 2 décembre 2025, pacte Farage-Bardella du 4 septembre 2026, 700 M£ pour 4 départs volontaires. **De mémoire, à revérifier** : naufrage du 24 novembre 2021 (27 morts), vols du Rwanda bloqués en juin 2022, arrêt de la Cour suprême du 15 novembre 2023, premiers occupants de la barge le 7 août 2023 et évacuation de 39 personnes après la légionellose, protestations d'Epping (inculpation, Cour d'appel du 29 août 2025), interdiction aux aides-soignants de venir avec leur famille (mars 2024), fermeture du visa en juillet 2025, 175 457 demandes en attente en juin 2023.
    **19 Le racisme et le multiculturalisme** : 6 chapitres (1948-1963 ; Powell, les lois et Brixton ; Stephen Lawrence ; multiculturalisme en procès ; scandale Windrush ; 2024-2026). Périmètre : ni traversées ni Rwanda (18), ni drapeaux ni Southgate (12), ni esclavage (17). **Vérifié par recherche le 23 décembre 2026** : revue Fairfield (25 novembre 2026, 389 pages, la Met reste institutionnellement raciste, misogyne et homophobe, recommandations acceptées), KCL / YouGov (publié le **20 novembre**, pas le 19 : 60 % voient plus de racisme qu'il y a trois ans, 43 % qu'il y a vingt ans). Anciennes vérifications : Home Office (146 825 infractions de haine, +7 %, 8 octobre 2026), Southport (1 876 arrestations, 1 110 poursuites), Windrush (excuses de May le 17 avril 2018, démission de Rudd le 29, 88,6 M£), Cameron à Munich (5 février 2011), Sewell (31 mars 2021), recensement 2021 (81,7 % de Blancs), Dobson et Norris (3 janvier 2012), Brixton (11 avril 1981). **De mémoire, à revérifier** : 22 juin 1948 et environ mille passagers, loi de 1948, Notting Hill (plus de 140 arrestations, 29 août au 5 septembre 1958), boycott de Bristol (1963, Paul Stephenson), discours de Powell du 20 avril 1968 et renvoi par Heath, lois de 1965, 1968 et 1976, lois de 1962 et 1968 sur le Commonwealth, rapport Macpherson de février 1999 (environ soixante-dix mesures, extension de la loi de 1976 en 2000), Doreen Lawrence pair à vie, émeutes de 2001 et rapport Cantle, camionnettes de juillet 2013, programme d'indemnisation de 2019, attaque de Southport du 29 juillet 2024. Photos : Powell (Allan Warren), Cameron (Munich), Lawrence (plaque d'Eltham, 2023), Liverpool 2024 : crédits non relevés.
    **20 Les inégalités de genre** : 6 chapitres (le vote 1897-1928 ; Dagenham ; l'écart de salaire ; travail, maternité et retraite WASPI ; violences ; femmes et pouvoir). Périmètre : ni Friedan, Title IX, #MeToo (États-Unis 24), ni le scrutin de 2024 (08), ni Fairfield (19). **Vérifié** : ONS (22 octobre 2026 : 6,8 % à temps plein, 7,2 % en 2025, 16,4 % en 2001 ; 12,3 % tous salariés), ONS violences conjugales (11,5 % des femmes, 7,6 % des hommes), Fawcett (20 novembre 2026, Equal Pay Day recule de deux jours, mesure de l'écart **moyen** de 11,5 % à temps plein ; l'écart **médian** de l'ONS, lui, se réduit : les deux sources ne se contredisent pas, elles ne mesurent pas la même chose), ministère de la Justice (15 novembre 2026), 263 femmes députées (40 %), Dagenham (7 juin 1968, 187 couturières), Equal Pay Act (29 mai 1970), Reeves chancelière (5 juillet 2024, remplacée par John Healey le 20 juillet 2026), Phillips (juillet 2024 à mai 2026), WASPI (refus en décembre 2024 puis le 29 janvier 2026), stratégie de décembre 2025 (réduire de moitié en dix ans). **De mémoire, à revérifier** : NUWSS de 1897 et WSPU de 1903 (« Deeds, not words »), loi du 25 avril 1913 et mort de Davison, lois de 1918 et 1928, Astor le 1er décembre 1919, Sex Discrimination Act de 1975 et Equality Act de 2010, entrée en vigueur de l'Equal Pay Act en 1975, film *Made in Dagenham* de 2010, publication des écarts depuis avril 2017 (premiers rapports en avril 2018), Birmingham (septembre 2023, 650 à 760 M£), Gracie (janvier 2018), Casey (mars 2023), listes de femmes jugées illégales en 1996 et 101 travaillistes élues en 1997, loi de 2002, relèvement de 60 à 66 ans pour les femmes nées dans les années 1950, avis du médiateur parlementaire, congé parental partagé du 5 avril 2015, garde gratuite de 30 heures dès 9 mois depuis septembre 2025. Photos : Gracie (capture vidéo), Castle (1965), Everard (Sheffield, veillée du 13 mars 2021) : crédits non relevés.
    **Royaume-Uni, fiches 21 à 25 « cours complet » refaites le 23 décembre 2026** (demande « oui » à « Je refais les fiches 21 à 25 du Royaume-Uni ? », même méthode : `python3 outils/civi-express/cours/bati.py <module>`, modules **`trans_uk.py`, `classes_uk.py`, `pauvrete_uk.py`, `welfare_uk.py`, `logement_uk.py`** (suffixe `_uk` obligatoire : `cours/logement.py` et `cours/pauvrete.py` sont les cours américains) ; pages `les-droits-trans-et-la-guerre-culturelle`, `l-education-et-le-systeme-de-classes`, `la-pauvrete-et-le-cout-de-la-vie`, `le-welfare-state-et-l-austerite`, `le-logement` ; anciens modules de `fiches/` (`trans`, `classes`, `pauvreteuk`, `welfare`, `logementuk`) marqués `REMPLACEE`). Mots, article du site et 3 sources de chaque ancienne fiche repris (sources recalées sur ce que dit le cours : DWP, Trussell et JRF pour la 23 ; Timms, DWP et OBR pour la 24 ; Shelter, MHCLG et ONS pour la 25). Accents : droits trans bleu `#4f7cc4`, classes or `#b8860b`, pauvreté rouge brun `#a33b3b`, Welfare State vert `#3b6b4f`, logement bleu pervenche `#5b6fb0`. Aucune photo téléchargée (Wikimedia saturé) : toutes les images viennent des anciennes fiches (une seule supprimée, `trans-edimbourg-2026.webp`, plus `pauvrete-manifestation-cout-vie-2022.webp`, déjà orpheline). **Équilibre** (1280 px, écart texte moins colonne, FR puis EN, chapitres 1 à 6) : 21 `[17,-23,17,39,-3,65]` / `[38,-2,38,60,38,51]` ; 22 `[-12,-36,18,-21,41,-6]` / `[-23,-36,10,-21,-2,-14]` ; 23 `[27,27,-21,42,-28,11]` / `[-2,-31,-21,13,-14,28]` ; 24 `[-20,36,37,-14,21,43]` / `[-19,-22,-22,-14,-22,35]` ; 25 `[29,42,-21,-13,15,27]` / `[50,-16,-21,-42,15,12]`. Test à 1280 et 390 px, FR et EN : aucune erreur, aucun défilement de côté, aucune image cassée, 0 tiret cadratin. Images de partage : titres sur 1 ou 2 lignes ; fiche 23 : le titre frôle les visages des premiers marcheurs de Jarrow (lisible, visages dégagés).
    **21 Les droits trans et la guerre culturelle** : 6 chapitres (Section 28, premier front ; loi de 2004 ; autodéclaration et veto de Londres ; mineurs, Tavistock et rapport Cass ; arrêt For Women Scotland du 16 avril 2025 et code de l'EHRC ; 2026). Périmètre : rien de la fiche 25 des États-Unis (Stonewall, sida, 303 Creative) ni de la 33 (« woke »). **Vérifié** (ancienne fiche, 11 et 14 décembre 2026) : arrêt de la Cour suprême [2025] UKSC 16 (unanimité, cinq juges), code de l'EHRC en vigueur le 5 août 2026, Home Office (3 955 crimes de haine transphobes dans l'année à mars 2026, −4 %), promesse de Burnham du 2 décembre 2026 (PinkNews), essai Pathways autorisé par la Haute Cour le 31 juillet 2026, ONS 2021 (262 000, 0,5 %), 9 633 certificats, YouGov du 11 février 2025 (34 % / 48 %, 75 % contre les bloqueurs), Holyrood le 22 décembre 2022 (86 contre 39), article 35 le 17 janvier 2023, Court of Session en décembre 2023, rapport Cass du 10 avril 2024, Corbett v Corbett (1970), Goodwin (11 juillet 2002), consultation de 2018 et réponse de Truss (22 septembre 2020), Bell v Tavistock (Cour d'appel, 17 septembre 2021), Forstater (10 juin 2021), Section 28 abrogée en 2000 (Écosse) et 2003, excuses de Cameron en 2009. **De mémoire, à revérifier** : dépénalisation de 1967 « en privé » et limitée à l'Angleterre et au pays de Galles, congrès de 1987 (formule traduite), « baisser le prix du certificat » en 2020, financement de For Women Scotland par J. K. Rowling (Telegraph, 70 000 £), le fait que l'EHRC est l'organisme de l'égalité, la fermeture du Tavistock en mars 2024 « remplacé par des centres régionaux », « Burnham Premier ministre » (articles du site). Le projet de loi sur les thérapies de conversion (publié en juin 2026) : le cours dit seulement « soumis à un examen préalable » ; le texte de Burnham (« les mêmes personnes protégées que les autres ») résume la demande des associations. Photos : Londres 2023 (héros), Amsterdam 1988, Londres 21 janvier 2023, Tavistock, Aberdeen 2025 viennent de l'ancienne fiche (crédits non relevés ici) ; portraits de Cass (CC BY 3.0, attribution exigée) et de Rowling (Daniel Ogren, CC BY 2.0, attribution exigée).
    **22 L'éducation et le système de classes** : 6 chapitres (tri à onze ans ; comprehensive schools ; université à crédit ; classe, argent, relations, culture ; public schools et élite ; TVA et écart de réussite en 2025-2026). Périmètre : rien de la fiche 32 des États-Unis, ni de la 12 (Orwell). **Vérifié** (anciennes vérifications, 11 et 15 décembre 2026) : Blair à Bournemouth (28 septembre 1999), loi Butler (3 août 1944), circulaire 10/65 (12 juillet 1965) et 10/70, Thatcher (plus de neuf plans sur dix approuvés, plus de grammar schools fermés que tout autre ministre), 163 grammar schools, vote des Communes du 9 décembre 2010 (323 contre 302), excuses de Clegg (19 septembre 2012), Great British Class Survey (3 avril 2013, 161 400 réponses, sept classes), The Class Ceiling (16 %), Sutton Trust (Elitist Britain 2025 : 36 %, 7 %, 24 % des députés, 52 % des lords), Oxford 66,2 % (2024) et Cambridge 72,5 % (2025), TVA de 20 % depuis le 1er janvier 2025, Haute Cour du 13 juin 2025, ISC 2026 (526 611, −3,5 %), EPI 2026 (10,0 et 19,0 mois), Social Mobility Commission (29 octobre 2026), repas gratuits (1er septembre 2026), frais de 9 790 £ en 2026-2027, prêt Plan 5. **De mémoire, à revérifier** : frais de 1 000 £ créés en 1998, « en quelques années, la plupart des élèves y entrent » (comprehensive), « sélection par l'emprunt », Eton fondé en 1440 et 20 Premiers ministres, Cameron et Johnson au Bullingdon Club, les explications du « plafond de classe » (aide des parents, relations, codes culturels), « les anciens élèves du privé » aux sommets de la justice et des médias. La carte « Devenir propriétaire » de la Social Mobility Commission ne montre que les hommes (67 % puis 37 % ; 65 % puis 33 % pour les femmes, non affichés). Photos : aucune neuve, toutes de l'ancienne fiche ; Millbank, Ascot, Eton, Harrow, Enfield 1943, Mansfield : crédits non relevés ici.
    **23 La pauvreté et le coût de la vie** : 6 chapitres (mesurer la pauvreté ; pauvreté des enfants, test des gouvernements ; travailler ne suffit pas ; banques alimentaires ; crise de 2022 ; bilan de 2026). Périmètre : rien de la fiche 18 des États-Unis, ni de la 22 (repas gratuits), ni de la 04 (salaire minimum de 1999) ; Beveridge et le crédit universel restent à la 24, le logement à la 25. **Vérifié** (anciennes vérifications, 11 et 15 décembre 2026) : Booth (enquête de 1886 à 1903, 30,7 %), Rowntree (York, 1899, 27,84 %, publié en 1901, enquêtes de 1936 et 1950 à 1,5 %), Blair à Toynbee Hall (18 mars 1999), IFS (3,4 puis 2,3 millions), Welfare Reform and Work Act (16 mars 2016), limite des deux enfants (1 665 540 enfants, 469 780 foyers en avril 2025 ; Starmer, 27 novembre 2025 ; loi du 18 mars 2026 ; fin le 6 avril 2026 ; 450 000 d'ici 2029-2030), DWP du 17 novembre 2026 (301 720 enfants de moins en mai 2026), DWP du 26 mars 2026 (27 % et 20 %), stratégie du 5 décembre 2025 (550 000 d'ici 2030), Living Wage (2001, fondation en 2011), National Living Wage (annoncé le 8 juillet 2015, 7,20 £ en avril 2016, 12,71 £ depuis le 1er avril 2026), Sports Direct (2016), Trussell (créée en 1997, Salisbury en 2000, 61 468 colis en 2010-2011, 3 121 404 en 2023-2024, plus de 2,6 millions en 2025), Rashford (lettre du 15 juin 2020, 120 M£, pétition), ONS (11,1 % en octobre 2022), Ofgem (1 277, 1 971 puis 3 549 £), plan Sunak du 26 mai 2022 (15 Md£), JRF (6,8 millions en pauvreté très profonde). **De mémoire, à revérifier** : « fils d'un fabricant de chocolat », « dix-sept ans » d'enquête de Booth (déduit de 1886-1903), limite des deux enfants annoncée par Osborne en 2015 et en vigueur le 6 avril 2017, Child Poverty Act de 2010 (objectif 2020), contrats « zéro heure », « la reprise après le Covid et la guerre en Ukraine » (cause de l'inflation), « heat or eat », Warm Welcome (plus de 3 000 lieux, WEF), « le bouclier d'énergie plafonne la facture à environ 2 500 £ ». Photos : toutes de l'ancienne fiche (Rowntree, domaine public ; Rashford, Egghead06, CC BY-SA 4.0, attribution exigée).
    **24 Le Welfare State et l'austérité** : 6 chapitres (Beveridge et les cinq géants ; 5 juillet 1948 ; austérité de 2010 ; Universal Credit ; fronde de 2025 sur le handicap et rapport Timms ; 2026). Périmètre : rien de la fiche 23 ni de la 03 ; le NHS reste à la 26. **Vérifié** (anciennes vérifications, 11 et 15 décembre 2026) : rapport Beveridge (début décembre 1942, 600 000 exemplaires), débat du 18 février 1943 (325 contre 119), 393 sièges d'Attlee, National Assistance Act (5 juillet 1948), Family Allowances Act (15 juin 1945, 6 août 1946, 5 shillings au lieu de 8), budget du 22 juin 2010, discours d'Osborne d'octobre 2012, « bedroom tax » (1er avril 2013, 14 % et 25 %, 559 000 foyers), Welfare Reform Act (9 mars 2012), premières demandes à Ashton-under-Lyne (29 avril 2013), délai de cinq semaines, démission de Duncan Smith (18 mars 2016), « Moi, Daniel Blake » (Palme d'or, 22 mai 2016), livre vert du 18 mars 2025, amendement signé par 126 députés, deuxième lecture du 1er juillet 2025 (335 contre 260, 49 rebelles), rapport Timms du 24 novembre 2026, DWP du 17 novembre 2026 (8,4 millions ; 37,6 %), OBR d'octobre 2026 (11,1 % contre 12,3 %, aides liées à la santé 2,8 %), pension à 241,30 £ (+4,8 %). **De mémoire, à revérifier** : « du berceau à la tombe » (formule attribuée à Beveridge), assurance nationale de 1946, Ken Loach réalisateur du film, « Stephen Timms » à la tête de la revue, « Osborne : nous sommes tous dans le même bateau » (octobre 2009), le triple verrou depuis 2011, « les retraités votent beaucoup » (analyse). Photos : portraits d'Osborne (HM Treasury, OGL v1.0), de Duncan Smith et de Kendall (Parlement, CC BY 3.0, attribution exigée) ; les autres viennent de l'ancienne fiche.
    **25 Le logement** : 6 chapitres (1919 ; Right to Buy ; buy-to-let et génération locataire ; Grenfell et les alertes ignorées ; sans-abri de 1966 à 2026 ; 2026, locataires et pari de 1,5 million). Périmètre : rien de la bedroom tax (24) ; le Right to Buy n'est pas repris de la fiche 03. **Vérifié** (anciennes vérifications, 11 et 15 décembre 2026) : Lloyd George à Wolverhampton (23 novembre 1918), loi Addison (31 juillet 1919, 500 000 promis, 213 000 construits), Becontree (1921-1935, 25 000 logements, premier bloc le 7 novembre 1921), Housing Act 1980 (3 octobre 1980), parc social 31 % puis 16 %, plafonnement des remises (21 novembre 2024), Housing Act 1988 (15 janvier 1989), buy-to-let (1996), EHS 2025-2026 (59 % puis 43 % chez les 25-34 ans), Grenfell (14 juin 2017, 72 morts, rapport final du 4 septembre 2024), Lakanal House (3 juillet 2009, 6 morts), Awaab Ishak (coroner le 15 novembre 2022, loi en vigueur le 27 octobre 2025), Renters' Rights Act (27 octobre 2025, section 21 supprimée le 1er mai 2026, 11 millions), « Cathy Come Home » (16 novembre 1966), Housing (Homeless Persons) Act 1977 (28 juillet, 1er décembre 1977), Planning and Infrastructure Act (18 décembre 2025), MHCLG du 26 novembre 2026 (203 690 ; 478 500 depuis le 9 juillet 2024), hébergement temporaire (136 280 ménages au 30 juin 2026, dont 86 840 avec enfants), Shelter du 10 décembre 2026 (403 378 personnes, 181 355 enfants, une sur 146), ONS (7,6 ; 10,6 ; 5,0 ; salaires +25 %, prix +5 % depuis 2021), villes nouvelles (22 mars 2026, Tempsford jusqu'à 40 000, environ 191 000 au total). **De mémoire, à revérifier** : « presque toutes les familles ouvrières louaient en 1914 », le fait que Becontree a longtemps manqué de transports, d'écoles et de commerces, Christopher Addison (prénom), les communes qui ne peuvent pas réinvestir librement le produit des ventes, « des centaines de milliers de familles » ayant acheté, devoir de reloger « certaines catégories comme les familles avec enfants », intrigue de « Cathy Come Home » (enfants retirés, « vu par des millions »), l'objectif de 300 000 par an (calcul 1,5 million sur cinq ans), Stevenage et Milton Keynes. Sources qui se contredisent : date du buy-to-let (24 septembre ou octobre 1996, le cours dit seulement 1996). Photos : toutes de l'ancienne fiche ; Becontree, Streatham, Coxhoe, Grenfell, Camden : crédits non relevés ici ; carte d'article = grève générale espagnole du 11 novembre 2026.
    **Royaume-Uni, fiches 26 à 28 « cours complet » refaites le 23 décembre 2026** (demande « fais 26 à 28 et fais les fiches du Canada », même méthode : `python3 outils/civi-express/cours/bati.py <module>`, modules **`nhs_uk.py`, `city_uk.py`, `levelling_uk.py`** (suffixe `_uk`) ; pages `le-nhs`, `la-city-et-l-economie`, `le-levelling-up` ; anciens modules de `fiches/` (`nhs`, `city`, `levelling`) marqués `REMPLACEE`). Mots, article du site et 3 sources recalées sur le texte (fiche 26 : NAO, BMA, Nuffield Trust ; 27 : Banque d'Angleterre, Fortune, HM Treasury ; 28 : Ofsted, ONS, GOV.UK). Accents : NHS bleu `#005eb8`, City vert `#14825a`, levelling up orange `#cd7828`. Photos : aucune photo téléchargée ; recadrages inutiles ; `city-skyline.webp` et `city-bank-of-england.webp` étaient déjà dans le dossier sans page qui les cite (auteur et licence inconnus, légendes descriptives sans lieu précis) ; le portrait de Michael Gove (`levelling-portrait-gove.webp`, Roger Harris, CC BY 3.0) n'est plus utilisé, supprimé. **Équilibre** (1280 px, écart texte moins colonne, FR puis EN, chapitres 1 à 6) : 26 `[67,16,-10,25,-35,-19]` / `[67,16,4,25,-35,-27]` ; 27 `[-32,27,43,29,36,27]` / `[-32,13,48,-29,28,41]` ; 28 `[-2,10,23,8,-17,62]` / `[19,1,-6,8,2,-11]`. Test à 1280 et 390 px, FR et EN : aucune erreur, aucun défilement de côté, aucune image cassée, 0 tiret cadratin. Images de partage : titres sur une ligne (NHS : le visage de Bevan reste à droite du titre).
    **26 Le NHS** : 6 chapitres (1948 un service gratuit payé par l'impôt ; 1951-1952 la gratuité écornée ; 1990 le marché entre à l'hôpital ; 2020 le NHS devient sacré ; 2022-2026 un service sous tension ; demain : prévenir, numériser, financer). Périmètre : ni Beveridge ni l'État-providence (24), ni la pauvreté (23), ni la santé américaine (fiche 27 des États-Unis). **Vérifié** (anciennes vérifications des 11 et 15 décembre 2026) : Park Hospital (5 juillet 1948), référendum de la BMA de février 1948 (40 814 contre 4 735, second vote d'avril plus serré), budget de Gaitskell du 10 avril 1951 et démission de Bevan (avec Wilson et Freeman), forfait d'un shilling de 1952, ordonnances gratuites (Galles 2007, Irlande du Nord 2010, Écosse 2011) et forfait anglais de 9,90 £, discours de Thatcher à Brighton (8 octobre 1982), « Working for Patients » (31 janvier 1989), loi du 29 juin 1990, Blair du 16 janvier 2000 (6,8 % à 8 %), budget Brown du 17 avril 2002, South London Healthcare (dissous le 1er octobre 2013), Clap for our Carers (26 mars au 28 mai 2020), Tom Moore (32,79 M£), Nightingale d'ExCeL (54 patients), Johnson à Saint-Thomas (5 avril 2020, soins intensifs du 6 au 9), grève des infirmières du 15 décembre 2022, internes (vote de février 2023, grève du 13 au 16 mars 2023), plan à dix ans du 3 juillet 2025, NAO du 11 décembre 2026 (570 M£ contre 163 M£), British Social Attitudes (70 %, 21 %, 26 % ; 89 %, 81 %, 74 %). **Vérifié le 23 décembre 2026** : GOV.UK du 29 juin 2026 (accord des internes, 21 jours de grève depuis juillet 2025, nouvelle grille de salaires et carrières), BMA du 10 décembre 2026 (7,4 millions de soins en attente, attente médiane 12,1 contre 7,6 semaines, objectif de 92 % en 18 semaines d'ici mars 2029). **De mémoire, à revérifier** : Bevan fils de mineur et la caisse d'entraide de Tredegar (docstring ancien), les spécialistes gardant clientèle et lits privés, les hôpitaux placés sous un même toit, « quatre ans » de gratuité complète (1948 à 1952, déduit), la revue de Thatcher de 1988, « plus de sept millions en 2023 » (record de 7,77 millions en septembre 2023 d'après la BMA), l'ordre de grandeur des « NHS trusts », la formule « l'un des chefs de la campagne du Brexit » pour Johnson (déduite), le titre de chevalier de Tom Moore, l'hôpital Nightingale dans un centre de congrès. L'identité du ministre de la Santé après l'arrivée de Burnham n'est pas citée (non trouvée). Citation d'ouverture : Thatcher le 8 octobre 1982 (Margaret Thatcher Foundation), au lieu de la phrase de Lawson de l'ancienne fiche (non retrouvée dans son texte).
    **27 La City et l'économie** : 6 chapitres (1694 la City naît pour financer l'État ; 1986 le Big Bang ; 2008-2012 la confiance perdue (Libor) ; 2021 le Brexit coupe la City de l'Europe ; 2022 les marchés jugent un gouvernement ; 2026 relancer la City sans rejouer 2008). Périmètre : ni l'indépendance de la Banque (1997), Northern Rock ni le sauvetage de 2008 (04), ni les privatisations (03), ni le référendum et l'accord de commerce (13), ni l'inflation de 2022 (23), ni l'écart avec les régions (28). **Vérifié** (anciennes vérifications des 12 et 15 décembre 2026) : charte du 27 juillet 1694 et prêt de 1,2 M£ (1 268 souscripteurs, 8 %), café de Lloyd (London Gazette, février 1688), bulle des mers du Sud (128, 1 000 et 150 £), Big Bang du 27 octobre 1986 (accord Parkinson-Goodison de 1983, 75 % puis 95 % des échanges hors parquet), Canary Wharf (docks fermés en 1980, One Canada Square en 1991, faillite d'Olympia & York en 1992), Libor (Barclays 290 M£ le 27 juin 2012, Diamond démissionne le 3 juillet, Hayes condamné en 2015 puis annulé le 23 juillet 2025), cloisonnement en vigueur le 1er janvier 2019, plafond des bonus supprimé le 31 octobre 2023, Amsterdam devant Londres (9,2 contre 8,6 Md€), équivalence des chambres de compensation jusqu'au 30 juin 2028, mini-budget du 23 septembre 2022 (45 Md£, livre à 1,03 $ le 26, rachat jusqu'à 65 Md£ le 28), 49 jours, Budget Responsibility Act de septembre 2024, TheCityUK (11 %, 2,5 millions d'emplois), GFCI 40, Fortune du 11 septembre 2026 (2 429 puis 1 534 sociétés cotées, plus de 30 départs), nouvelles règles de cotation du 29 juillet 2024, réformes de Leeds (15 juillet 2025), Mansion House du 14 juillet 2026, rapport de stabilité financière du 26 novembre 2026. **Vérifié le 23 décembre 2026** : Budget du 28 octobre 2026 de John Healey (surtaxe sur les bénéfices des banques doublée de 3 à 6 % à partir de janvier pendant quinze mois, environ 1,5 Md£, pour financer une aide énergétique aux ménages ; lettre à Andrew Bailey pour assouplir les règles) (ITV, City A.M., Portfolio Adviser, Irish News). **De mémoire, à revérifier** : « ce prêt est à l'origine de la dette publique britannique », la Lloyd's assure aujourd'hui bien d'autres choses que des navires, la City n'a qu'un mile carré (2,9 km²), la corporation médiévale et le Lord Mayor, « des milliers de milliards » de contrats indexés sur le Libor, le plan de Truss présenté sans prévisions de l'OBR, « mandat le plus court de l'histoire britannique », l'aide d'État aux promoteurs de Canary Wharf (non reprise), HSBC et Barclays à Canary Wharf (seul Barclays était dans la légende de l'ancienne fiche), ordre « Paris, Francfort ou Dublin » pour les déménagements de banques.
    **28 Le « levelling up »** : 6 chapitres (1934 le fossé est ancien ; 2014 Northern Powerhouse et Devo Manc ; 2019-2022 promesses et choix politiques ; 2021-2023 les grands projets du Nord sacrifiés ; 2024-2025 le mot disparaît ; 2026 Burnham veut renverser la logique). Périmètre : ni la désindustrialisation (02), Thatcher et les mineurs (03), le « mur rouge » (08), l'identité anglaise (12), Jarrow (23), la City (27). **Vérifié** (anciennes vérifications des 12 et 15 décembre 2026) : loi sur les Special Areas (sanction royale le 21 décembre 1934, deux commissaires non payés, 2 M£, interdiction d'aider une entreprise à but lucratif ; loi de 1937 sur loyer et impôts), Team Valley (travaux en 1936, première usine en octobre 1936, inauguration le 22 février 1939, environ 700 entreprises et 20 000 emplois en 2017), discours d'Osborne du 23 juin 2014, « Devo Manc » du 3 novembre 2014 (300 M£), premiers maires de métropole le 4 mai 2017, discours de Johnson à Coventry (15 juillet 2021), livre blanc du 2 février 2022 (douze missions ; IfG), Towns Fund (commission des comptes publics de novembre 2020), vidéo de Sunak à Tunbridge Wells (5 août 2022), loi du 26 octobre 2023, NAO du 13 novembre 2023 (10,6 Md£ annoncés, 0,9 Md£ dépensés), plan ferroviaire du 18 novembre 2021, annulation de la HS2 le 4 octobre 2023 (36 Md£, 19,8 au Nord, 9,6 aux Midlands), Tier 3 d'octobre 2020, 45 Md£ promis le 14 janvier 2026, MHCLG du 8 juillet 2024, Pride in Place (25 septembre 2025, 5 Md£, 339 quartiers), élections locales de mai 2025 (677 sièges, 10 conseils), ONS du 23 septembre 2026 (72 201 £ contre 29 957 £ ; +1,6 % contre +1,3 %), Ofsted du 3 décembre 2026 (61 % contre 32 % ; 91 % des services de l'enfance), loi sur la décentralisation (sanction royale le 29 avril 2026). **Vérifié le 23 décembre 2026** : GOV.UK du 30 juillet 2026 (Burnham : les maires gardent une part de l'impôt sur le revenu et des recettes des impôts locaux sur les entreprises, « le plus grand transfert de pouvoirs depuis une génération »). **De mémoire, à revérifier** : les industries nouvelles du Sud-Est dans l'entre-deux-guerres, le chômage « bien plus élevé » dans le Nord, la richesse du XIXe siècle venue du charbon, des navires et de l'acier, les accords de décentralisation conditionnés à un maire élu, Gove ministre du Levelling Up (septembre 2021 à juillet 2022, puis octobre 2022 à juillet 2024), la phrase « citoyens de seconde zone » de Burnham (LBC, 2 octobre 2023). Citation d'ouverture reprise de l'ancienne fiche. Source qui se contredit : aucune relevée. « No 10 North » (un résultat de recherche) n'est pas repris.
    **Canada, fiches 01 à 04 « cours complet » écrites le 23 décembre 2026** (demande « fais 26 à 28 et fais les fiches du Canada » : première série du Canada, qui n'avait aucune fiche ; même méthode : `python3 outils/civi-express/cours/bati.py <module>`, modules **`histoire_ca.py`, `federalisme_ca.py`, `monarchie_ca.py`, `politique_ca.py`** (suffixe `_ca` : `cours/federalisme.py` est le cours américain et `monarchie.py` l'espagnol) ; pages `l-histoire-du-canada`, `le-federalisme`, `la-monarchie-et-le-commonwealth`, `la-politique-contemporaine` dans `deuxieme_annee/langues/anglais/canada/`, images dans `canada/images/`). **Pages nouvelles** : `bati.py` construit la barre d'une page qui n'existe pas encore avec `META['fil'] = ('Canada', titre court)` (comme pour l'espagnol) ; ensuite `python3 outils/civi-express/pages.py anglais` (cartes du pays et de l'index : `IMAGES_EN['ca']` donne la photo de chaque carte, `une={…, 'ca': N}` et `une_code='ca'` pour « À la une »), puis `outils/images-partage.py` (pages.py efface les balises `og:` des index). La fiche 01 est gratuite (`l-histoire-du-canada` est déjà dans `FICHES_CIVI_GRATUITES`). Accents : histoire rouge `#b3282d`, fédéralisme bleu `#2a5ea8`, monarchie violet `#6b3fa0`, politique sarcelle `#0f7a6b`. Mots, article du site et 3 sources par fiche. **Photos** : la recherche de Wikimedia Commons répond « too busy » ou 429 à la session ; on obtient les images par des sous-agents `web-fetch` en passant par les articles Wikipédia (infobox) et les pages `File:` (vignette `thumb/<x>/<xy>/<nom>/1280px-<nom>`), jamais par la recherche. Images faites : Pères de la Confédération (Robert Harris, 1884, domaine public), Champlain à Québec (G. A. Reid, 1909), mort de Wolfe (Benjamin West), loyalistes (Henry Sandham), Patriotes à Saint-Eustache (Beauclerk, 1840), poste de la Compagnie de la baie d'Hudson (gravure de 1882 : **domaine public aux États-Unis seulement, à vérifier pour le Canada**), Macdonald (George Lancefield, vers 1875), Riel (Bennetto, 1884), dernier crampon du Canadien Pacifique (Alexander Ross, 1885), char à Vimy (LAC), Chambre des communes (Concierge.2C, **CC BY-SA 3.0**), convoi d'Ottawa (ΙΣΧΣΝΙΚΑ-888, **CC BY-SA 4.0**), Harper (Herman Chung / PMO, « copyrighted free use »), Justin Trudeau (capture d'un message de Noël 2023, **CC BY 3.0**), Poilievre (Humberland, CC0), Carney (Bryan Berlin, 19 juillet 2026, **CC BY-SA 4.0**, droit à l'image signalé par Commons), Mary Simon (gouvernement de Nouvelle-Zélande, **CC BY 4.0**), Charles III au Sénat (image du film du Cabinet du Premier ministre, **CC BY 3.0**, « license review needed »), Assemblée nationale du Québec (Avramescu Marius, CC BY-SA 4.0, pas encore utilisée), Danielle Smith (Département d'État américain, pas encore utilisée), Mulroney (US Air Force, pas encore utilisée). Pas de photo de la signature de la Constitution de 1982 (non trouvée). **Équilibre** (1280 px, écart texte moins colonne, FR puis EN, chapitres 1 à 6) : 01 `[55,-26,55,52,4,-26]` / `[45,-34,55,23,4,-5]` ; 02 `[22,-41,-27,-40,-35,-34]` / `[-5,-5,30,-45,-35,2]` ; 03 `[-40,-19,-26,-6,46,-13]` / `[-40,-5,-26,15,17,-42]` ; 04 `[22,57,-40,-19,-21,-42]` / `[22,57,-40,-19,-21,16]`. Test à 1280 et 390 px, FR et EN : aucune erreur, aucun défilement de côté, aucune image cassée, 0 tiret cadratin.
    **01 L'histoire du Canada** : 6 chapitres (Nouvelle-France ; Conquête de 1759-1774 ; loyalistes, deux Canadas et révoltes ; gouvernement responsable puis Confédération ; Dominion d'un océan à l'autre ; de la colonie à la nation souveraine). Périmètre : ni la Révolution tranquille ni le référendum de 1995 (05), ni les pensionnats et les traités (06). Citation d'ouverture : Lord Durham, 1839 (« deux nations en guerre au sein d'un seul État »). **Vérifié le 23 décembre 2026** (recherche, Encyclopédie canadienne) : Proclamation royale du 7 octobre 1763 ; Acte de Québec de 1774 (droit civil français, seigneuries, catholiques admis aux fonctions publiques) ; 69 810 habitants en 1765 ; Acte constitutionnel du 26 décembre 1791 ; Acte d'Union voté en juillet 1840, en vigueur le 10 février 1841 ; gouvernement responsable de 1848 (La Fontaine et Baldwin, lord Elgin) ; dernier crampon du Canadien Pacifique le 7 novembre 1885. **De mémoire, à revérifier** : Cartier en 1534 et Champlain en 1608, gouvernement royal de 1663, Wolfe et Montcalm (« mortellement blessés »), traité de Paris de 1763 (la France garde quelques îles), 1812, rébellions de 1837-1838 (Papineau, Mackenzie), rapport Durham, conférences de 1864 (72 résolutions de Québec) et de 1866, loi du 1er juillet 1867 (quatre provinces), achat de la terre de Rupert (1869-1870), police à cheval de 1873, pendaison de Riel (1885), Laurier et Sifton, provinces de 1871, 1873, 1905, 1949, Vimy et conscription de 1917, statut de Westminster du 11 décembre 1931, drapeau du 15 février 1965, Constitution du 17 avril 1982, étymologie de « kanata » et de « Dominion » (psaume 72). **Sources qui se contredisent** : nombre de loyalistes (8 000 ou plus au Canada actuel, environ 70 000 partis des États-Unis, selon les définitions : la carte les donne tous deux). La fiche 01 a pour article du site celui de la Journée de la vérité et de la réconciliation (aucun article d'histoire).
    **02 Le fédéralisme** : 6 chapitres (1867 le partage des pouvoirs ; ressources naturelles provinciales ; péréquation et transferts ; aliénation de l'Ouest ; l'Alberta défie Ottawa 2022-2026 ; Carney veut un seul marché). Périmètre : ni le Québec (05), ni la santé (08), ni les États-Unis (13). **Vérifié le 23 décembre 2026** : péréquation 2026-2027 (7 provinces, 27,2 Md$, Québec plus de la moitié, Ontario 406 M$, Alberta rien : National Bank, Fraser Institute ; The Hub du 15 décembre 2026 : Terre-Neuve-et-Labrador sort du programme l'an prochain) ; référendum albertain du 19 octobre 2026 (75,33 % pour rester, 1,89 million de votes, 8 des 9 autres questions adoptées, 400 000 signatures « Alberta Forever Canadian » : article du site d'après CBC) ; protocole Ottawa-Alberta du 27 novembre 2025, accord de mise en œuvre du 15 mai 2026 (prix du carbone de 130 $ la tonne en 2040, chantier visé à l'automne 2027, pétrole en 2033-2034, aucun investisseur privé) ; l'issue de la désignation « d'intérêt national » prévue au 1er octobre 2026 n'a **pas** été trouvée. **De mémoire, à revérifier** : articles 91, 92 et 109 de 1867 et pouvoir de désaveu, Conseil privé de Londres jusqu'en 1949, transfert des ressources aux Prairies en 1930, article 92A de 1982, article 36 (péréquation), Loi canadienne sur la santé, Politique nationale de 1879, Programme énergétique national (octobre 1980 à 1985), autocollant « Let the Eastern bastards freeze in the dark », Reform Party (1987, Preston Manning, fusion de 2003), Harper Premier ministre en 2006, loi albertaine de 2022 sur la souveraineté, renvoi relatif à la sécession du Québec (1998) et loi sur la clarté (2000), loi C-5 de 2025, fonds du patrimoine de l'Alberta (1976), « Wexit » d'octobre 2019. La photo d'Alberta n'est qu'une illustration (légende honnête).
    **03 La monarchie et le Commonwealth** : 6 chapitres (un roi du Canada représenté à Ottawa ; la Couronne dans les institutions ; presque impossible à abolir ; popularité variable ; discours du Trône de 2025 ; Commonwealth). Périmètre : ni la monarchie britannique elle-même (fiche 06 du Royaume-Uni), ni les traités et la réconciliation en détail (06). **Vérifié le 23 décembre 2026** : Research Co. du 19 mars 2026 (33 % chef d'État élu, 29 % garder la monarchie, 44 % d'opinions favorables au roi) et Angus Reid du 9 mars 2026 (la moitié veut mettre fin à la monarchie ; formulations différentes) ; Ipsos de mai 2025 et CBC (popularité du roi en hausse avec les menaces de Trump) ; Andrew Mountbatten-Windsor et la ligne de succession (sondage Angus Reid, titre relayé par CTV) ; discours du Trône du **27 mai 2025** (Wikipédia ; la demande disait le 26) ; sommet d'Antigua du 1er au 4 novembre 2026 (article du site : 56 membres, 2,7 milliards d'habitants, objectif de 2 000 Md$ d'échanges cité par Anita Anand). **De mémoire, à revérifier** : 15 royaumes, Mary Simon (juillet 2021), article 9, article 17 et article 41 (unanimité), pouvoirs de réserve et suspension du Parlement de décembre 2008 (Harper), 11 traités numérotés de 1871 à 1921, lacs Meech (1987) et Charlottetown (1992), Bloc et NPD plus hostiles, Louis Saint-Laurent et l'Inde de 1949, Diefenbaker et l'Afrique du Sud de 1961, Mulroney et les sanctions des années 1980. L'image du héros est un arrêt sur image du film officiel (le Premier ministre n'y apparaît pas) : la légende ne le nomme pas.
    **04 La politique contemporaine** : 6 chapitres (2015 Trudeau ; 2019-2022 minorités et convoi ; 2025 Trudeau part, Carney arrive ; majorité d'avril 2026 ; budget du 5 novembre 2026 ; élections partielles du 7 décembre 2026). Périmètre : ni le Québec (05), ni le logement (09), ni le climat (11), ni les relations avec les États-Unis (13). **Vérifié le 23 décembre 2026** : majorité du 13 avril 2026 (174 sièges sur 343 : conservateurs 140, Bloc 22, NPD 6, Verts 1 ; trois élections partielles et cinq changements de camp ; première fois qu'un gouvernement passe de minoritaire à majoritaire entre deux élections ; Poilievre conteste : Al Jazeera, CTV, BNN Bloomberg) ; Carney chef libéral le 9 mars 2025, Premier ministre le 14 mars, élections du 28 avril (Poilievre bat à Carleton par Bruce Fanjoy) : CBC ; budget du 5 novembre 2026 (62,3 G$ de déficit, 142,1 G$ de mesures, charge de la dette 60,2 puis 85,5 G$) et élections partielles du 7 décembre (articles du site d'après la Presse canadienne). **De mémoire, à revérifier** : 184 sièges de 2015 (non repris), cabinet paritaire, cannabis légal le 17 octobre 2018, accord avec le NPD de 2022 à septembre 2024, loi sur les mesures d'urgence invoquée le 14 février 2022 (commission Rouleau de 2023, Cour fédérale de 2024), Poilievre chef en septembre 2022, démission de Freeland (décembre 2024), annonce de Trudeau du 6 janvier 2025 (Parlement suspendu jusqu'au 24 mars), Carney à la Banque du Canada (2008-2013) puis d'Angleterre (2013-2020), élection fixée au plus tard en octobre 2029. La capture de Justin Trudeau (message de Noël 2023) est un arrêt sur image, faute de portrait officiel libre ; la photo de Carney vient d'un match de Coupe du monde.
    **Canada, fiches 05 à 09 « cours complet » écrites le 24 décembre 2026** (même méthode que 01 à 04 : modules `quebec_ca.py`, `autochtones_ca.py`, `immigration_ca.py`, `sante_ca.py`, `logement_ca.py` ; pages `le-quebec-la-langue-et-le-souverainisme`, `les-peuples-autochtones-et-la-reconciliation`, `l-immigration-et-le-multiculturalisme`, `le-systeme-de-sante`, `le-logement-et-le-cout-de-la-vie` ; accents bleu marine `#173f8a`, orange `#c2570f`, ambre `#b87400`, magenta `#c2185b`, vert `#3b7d3a` ; `une={'ca': 9}`). Fiche 03 corrigée : la gouverneure générale est **Louise Arbour depuis le 8 juin 2026** (installée au Sénat, 31e gouverneure générale), Mary Simon de 2021 à 2026. Photos des fiches 05 à 09 prises par des agents `web-fetch` via les articles Wikipédia puis les pages `File:` de Commons (la recherche de Commons reste saturée), enregistrées dans `canada/images/` : Lévesque (Harvey Majo, BAnQ, **CC BY-SA 3.0**), Lesage (CC0), de Gaulle en 1967 (Photo PLM+CDG, CC0), Château Frontenac et horizon de Montréal (Hayden et Quintin Soloviev, **CC BY 4.0**), classe du pensionnat de Fort Resolution (Bibliothèque et Archives Canada, **CC BY 2.0**), Willie Littlechild à Inuvik (michael_swan, **CC BY-SA 2.0**), bannières du chandail orange (NorthernFalcon, **CC BY-SA 4.0**), Traité n° 7 (domaine public), Quai 21, Komagata Maru, reçu de la taxe chinoise et cérémonie de citoyenneté de 1947 (domaine public canadien ; le reçu porte la date de 1918 sur Commons, non reprise), Chinatown de Toronto (Chensiyuan, **CC BY-SA 4.0**, enregistrée sans être utilisée), Tommy Douglas (Archives de la Ville de Toronto, libre avec mention), hôpital de Terrace (CC0), horizon de Toronto (Dillan Payne, **CC BY-SA 4.0**). **Non trouvées** : photo du rapatriement de 1982, du référendum de 1995, de la loi 101, du pape à Maskwacis, de Murray Sinclair, des réfugiés syriens. L'image « Idle No More » de Commons est classée dans « San Francisco Pride 2013 » : écartée. Le héros de la fiche 06 est un détail du drapeau orange de l'article du site (arrêt sur image d'une vidéo, un homme y parle à un pupitre : non nommé).
    **05 Le Québec, la langue et le souverainisme** : 6 chapitres (Révolution tranquille ; 1970-1976 FLQ et victoire du PQ ; loi 101 et suites ; référendums de 1980 et de 1995 et Constitution de 1982 ; après 1995 : renvoi de 1998, loi sur la clarté, motion de 2006, Bloc, loi 21 ; 2026). **Vérifié par recherche le 24 décembre 2026** : jugement de la Cour suprême sur la loi 21 le **27 novembre 2026** (*English Montreal School Board c. Québec*, validité confirmée sauf l'interdiction faite aux députés de siéger le visage couvert, trois juges dont Wagner disent que la clause dérogatoire n'a pas d'autre limite que son texte, quatre juges disent que les tribunaux peuvent faire des déclarations malgré la clause, renouvellement à faire en 2029 ; Canadian Lawyer) ; recensement de 2021 (français parlé surtout à la maison 79,0 % puis 77,5 %, langue maternelle 77,1 % puis 74,8 % : Statistique Canada) ; loi 96 en vigueur le 1er juin 2022 ; référendums (1980 : 59,56 % non, 40,44 % oui, participation 85,61 % ; 1995 : 50,58 % non, 49,42 % oui, 54 288 voix d'écart, participation 93,52 % : Élections Québec ; Georgetown donne 94,5 % pour 1995, non repris) ; élection du 5 octobre 2026 (PQ 59, libéraux 40, conservateurs 19, QS 9, CAQ 0 ; article du site) ; sondage CTV du 18 février 2026 (26 % pour quitter ; d'autres sondages donnent environ 35 % : le cours écrit « entre 26 % et 35 % »). **De mémoire, à revérifier** : Union nationale au pouvoir seize ans (1944-1960), rachat des compagnies d'électricité en 1962-1963, Duplessis (1944-1959), de Gaulle à l'Expo 67, fondation du PQ en 1968 et départ de Lévesque du Parti libéral en 1967, FLQ actif depuis 1963, enlèvements de Cross (5 octobre) et de Laporte, Loi sur les mesures de guerre de 1914 invoquée le 16 octobre 1970, libération de Cross le 3 décembre (59 jours), 71 sièges sur 110 en 1976, loi 101 du 26 août 1977 (Camille Laurin), arrêt de 1988 et loi 178, démission de trois ministres anglophones, compromis de 1993, Meech (1990) et Charlottetown (1992), « nuit des longs couteaux » de novembre 1981, absence de veto confirmée par la Cour suprême, question de 1995, avis de 1998 et loi sur la clarté de 2000, motion du 27 novembre 2006, Bloc fondé en 1991 (47 sièges perdus à 4 en 2011 : « 43 de ses 47 sièges »), sièges du Bloc (54 en 1993, 49 en 2008, 32 en 2019, 22 en 2025), loi 21 de 2019 (enseignants et policiers visés). Photo du héros : salle de l'Assemblée nationale (Avramescu Marius, CC BY-SA 4.0, selon l'agent). La carte de la soirée électorale du PQ vient de l'article du site (un homme salue la foule : non nommé, date supposée du 5 octobre).
    **06 Les peuples autochtones et la réconciliation** : 6 chapitres (trois peuples, traités, Loi sur les Indiens ; pensionnats et rafle des années soixante ; excuses de 2008, Commission et enquête de 2019 ; Kamloops, Journée nationale et pape ; article 35, titre ancestral, Nunavut ; bilan de 2026). **Vérifié** : recensement de 2021 (1 807 250 Autochtones, 5,0 %, 1 048 405 Premières Nations, 624 220 Métis, 70 545 Inuits : Statistique Canada) ; avis d'eau potable au 30 novembre 2026 (158 levés, 40 en vigueur, 37 communautés : Services aux Autochtones Canada, pages dont les comptes varient légèrement) ; **14 appels sur 94 réalisés** (Indigenous Watchdog, article du site de septembre 2026) ; discours de Carney à Edmonton le 30 septembre 2026 (« loin, très loin d'être terminé », traduction de l'article du site) ; recours de 17 Premières Nations du 18 décembre 2026 sur les lois de 1930 (CP24 ; le Sénat vient d'adopter le projet de loi C-39 sur les grands projets, et l'oléoduc Pacific Link est le premier projet d'intérêt national) ; jugement Cowichan d'août 2025 (titre déclaré sur des terres privées, appel pendant ; la Cour d'appel du Nouveau-Brunswick a jugé le contraire et la Cour suprême a refusé l'appel le 28 mai 2026 : non repris dans le texte). **De mémoire, à revérifier** : onze traités numérotés de 1871 à 1921, Loi sur les Indiens de 1876, potlatch, droit de vote fédéral sans condition en 1960, plus de 150 000 enfants (article du site) et dernier pensionnat fermé en 1996, rafle des années soixante et règlement de 800 M$ de 2017, accord de règlement de 2007, excuses du 11 juin 2008, Commission de 2008 à 2015 (« génocide culturel », 94 appels), enquête de 2019 (231 appels, mot « génocide »), Kamloops (215, 27 mai 2021), Cowessess (751, 24 juin 2021), Journée du chandail orange (Phyllis Webstad, 2013), loi de 2021 sur la Journée nationale, pape à Maskwacis le 25 juillet 2022 (visite du 24 au 30), Calder (1973), Delgamuukw (1997), Tsilhqot'in (2014), Nunavut (1999, environ 2 millions de km²), traité nisga'a (2000), loi sur la Déclaration de l'ONU (21 juin 2021), Willie Littlechild commissaire de la Commission, Murray Sinclair premier juge autochtone du Manitoba, promesse de 2015 d'éliminer les avis en cinq ans (mars 2021). La promesse de 4,6 G$ sur cinq ans pour l'eau vient de l'article du site (projet de loi C-37, numéro non confirmé). **Sources qui se contredisent** : aucune, mais les chiffres de l'eau varient de 38 à 40 avis selon les pages du ministère.
    **07 L'immigration et le multiculturalisme** : 6 chapitres (1867-1945 : Sifton, taxe d'entrée chinoise, Komagata Maru, internement de 1942 ; 1962-1988 : points, multiculturalisme, Charte, loi ; réfugiés (Vietnam, parrainage, Syrie) ; composition de la population en 2021 ; 2022-2025 : croissance record et opinion ; 2026). **Vérifié** : plan 2027-2029 publié le 5 novembre 2026 avec le budget (380 000 résidents permanents, 370 000 résidents temporaires par an dont 220 000 travailleurs et 150 000 étudiants, au moins 64 % d'immigration économique, jusqu'à 200 000 résidents temporaires à rendre permanents, réforme du programme des travailleurs étrangers temporaires : Presse canadienne via BNN Bloomberg) ; plan 2026-2028 (385 000 arrivées temporaires en 2026 contre 673 650 en 2025, objectif sous 5 % fin 2027, pic de 7,6 %) ; population en baisse de 0,1 % au premier trimestre de 2026 pour la troisième fois de suite (StatCan via CTV et Global) ; recensement de 2021 (23,0 % d'immigrants, 46,6 % à Toronto ; 26,5 % de minorités visibles, 55,7 % à Toronto) ; Environics (58 % de « trop d'immigrants » en 2024, 56 % en 2025 : la page de l'Institut répond 403 aux robots). **Sources qui se contredisent** : part des non-permanents au 1er juillet 2026 (6,5 % puis 6,7 % : non repris) ; un résultat de recherche donne 48 % pour 2026 chez Environics, mal daté (non repris). **De mémoire, à revérifier** : Sifton (1896), taxe de 50 puis 500 dollars (1885, 1903), loi de 1923 et abrogation de 1947, excuses de 2006, Komagata Maru (376 passagers, deux mois), internement de plus de 20 000 personnes en 1942 et excuses du 22 septembre 1988, règlements de 1962 et points de 1967 (seuil de 50 sur 100), discours du 8 octobre 1971 (citation du héros), article 27 de la Charte, loi de 1988 sous Mulroney, environ 60 000 Vietnamiens en 1979-1980 et plus de la moitié parrainés, parrainage depuis 1978 et groupe de cinq, médaille Nansen de 1986, 25 000 Syriens au 29 février 2016, accord Canada-Québec de 1991, croissance de plus de 3 % en 2023 et environ trois millions de résidents temporaires en 2024, plafond des permis d'études en 2024, cible de 500 000 pour 2025 ramenée à 395 000, 393 000 admis en 2025. Article du site : celui du budget (qui ne parle pas d'immigration) ; le texte dit seulement que le plan est publié le même jour.
    **08 Le système de santé** : 6 chapitres (Saskatchewan 1947-1972 ; Loi canadienne sur la santé de 1984 ; ce qui est couvert ; médecins de famille ; délais et privé ; accord de 2028). **Vérifié** : Carney le 16 décembre 2026 (priorité de 2027, « baisse de rythme » de 2028, pas d'expansion de l'assurance médicaments en 2027, pas de conditions : CP24) ; garantie d'une hausse de 5 % par an des transferts jusqu'au 31 mars 2028 et déclaration des premiers ministres du 8 décembre (CP24) ; Institut Fraser, *Waiting Your Turn 2026* (attente médiane de 30,7 semaines contre 28,6, 17,0 puis 13,7 semaines, orthopédie 53,6, gynécologie 40,4 ; think tank favorable aux marchés, enquête auprès de médecins : le cours le dit ; la page répond 403 aux robots) ; presque six millions sans médecin de famille (Statistique Canada via Fraser ; CBC donne 6,5 millions), 22 823 médecins de famille manquants (rapport de Santé Canada de 2025, CBC), un tiers de médecins formés à l'étranger, plan d'octroi du permis de dix-huit mois à douze semaines. **De mémoire, à revérifier** : Saskatchewan 1947 et 1962 (grève du 1er au 23 juillet, médecins britanniques), loi fédérale de 1957, commission Hall (1964), loi de 1966 et toutes les provinces en 1972, loi de 1984 (cinq conditions, retenue des transferts, deux lois remplacées), régime de soins dentaires (mai 2024 pour les plus de 65 ans), loi sur l'assurance médicaments (2024, contraceptifs et diabète), « seul pays à assurance universelle sans régime de médicaments » (Santé Canada), arrêt Chaoulli du 9 juin 2005 (quatre voix contre trois), loi ontarienne de 2023 sur les cliniques privées, stagnation des places de résidence (CBC). Article du site : le budget (charge de la dette supérieure aux transferts en santé).
    **09 Le logement et le coût de la vie** : 6 chapitres (pénurie ; taux de 2022 à 2025 ; prix ; loyers ; Build Canada Homes ; coût de la vie de 2026). **Vérifié par recherche le 24 décembre 2026** : ACI (CREA) novembre 2026 (prix moyen 662 124 $, - 2,8 % sur un an ; ventes en baisse de près de 11 % sur un an ; indice des prix MLS - 2,9 % ; Ratehub donne 3,1 % : le cours écrit « environ 3 % ») ; record de 816 720 $ en février 2022 (+ 20,6 %, sans Vancouver ni Toronto 178 000 $ de moins) ; Rentals.ca novembre 2026 (loyer demandé moyen 2 027 $, - 2,3 %, vingt-sixième mois de baisse) ; Statistique Canada, troisième trimestre de 2026 (deux-pièces vacant 2 130 $, - 4,1 % ; loyer payé 1 710 $, + 5,6 % ; CP24 du 19 décembre) ; plafond ontarien de 2,1 % en 2026 ; SCHL (241 171 chantiers en 2025, besoin de 417 000 à 469 000 logements par an d'ici 2036, ralentissement jusqu'en 2028, seul le Québec en légère hausse en 2026) ; Build Canada Homes (lancée en septembre 2025 avec 13 G$, projet de loi C-20 déposé le 5 février 2026, sanction royale le 18 ou le 19 juin 2026 selon les sources, six projets de construction directe, environ 4 000 logements, huit projets à Ottawa pour plus de 1 100 logements, 10 G$ du budget de 2026 pour environ 25 000 logements avec soutien) ; Banque du Canada (taux de 2,5 % le 28 octobre 2026, énergie + 19,0 %, essence + 27,8 %, ensemble + 3,1 %, hors essence + 2,2 % en septembre : article du site). **De mémoire, à revérifier** : zonage et frais d'aménagement comme causes, interdiction d'achat pour les étrangers de 2023 prolongée, taux de 0,25 % à 5 % (mars 2022 à juillet 2023, le plus haut depuis plus de vingt ans), mur du renouvellement des prêts de 2025-2026, baisses de 2024-2025 jusqu'à 2,25 %, revenus qui suivent moins vite les prix depuis le milieu des années 2010, règles de contrôle des loyers du Québec, Build Canada Homes « comme après la guerre », prêts à taux variable. Article du site : la hausse du taux directeur du 28 octobre.
    **Canada, fiches 10 à 13 « cours complet » écrites le 24 décembre 2026** (modules `economie_ca.py`, `climat_ca.py`, `arctique_ca.py`, `etatsunis_ca.py` ; pages `l-economie-et-les-ressources-naturelles`, `l-environnement-et-le-climat`, `l-arctique-et-la-souverainete`, `les-relations-avec-les-etats-unis` ; accents brun `#5d4037`, cyan `#00838f`, gris-bleu `#455a64`, olive `#827717` ; `une={'ca': 13}` : les **13 fiches du Canada sont faites**). Photos nouvelles (agent `web-fetch`, Wikipédia puis `File:` de Commons, enregistrées dans `canada/images/`) : Fort McMurray en 2016 (Jason Woodhead, **CC BY 2.0**), NCSM Harry DeWolf dans le passage du Nord-Ouest (marine américaine, domaine public), Iqaluit (Quintin Soloviev, **CC BY 4.0**), Rangers au Nunavut (US Mission Canada, **CC BY 2.0**), carte du passage du Nord-Ouest (domaine public), Reagan signant la loi de mise en œuvre de l'accord de libre-échange le 28 septembre 1988 (domaine public ; Mulroney n'y est pas), signature de l'ACEUM le 30 novembre 2018 à Buenos Aires (Maison-Blanche, domaine public), pont Ambassador (Antony-22, **CC BY-SA 4.0**). Les autres images viennent d'articles du site (sables bitumineux de Syncrude du chapitre 1 d'HGG, GNL de Kitimat, incendie de nuit, drapeaux sur un pont, Modi, Xi, Carney) : crédits inconnus. **Non trouvées** : photos de la loi Ogdensburg, du Pacte de l'automobile, d'une marche pour le climat, d'une mine, d'un champ de blé. L'image satellite des incendies de 2023 (Pierre Markuse, CC BY 2.0) n'est pas utilisée.
    **10 L'économie et les ressources naturelles** : 6 chapitres (produits de base et Leduc ; pétrole et gaz ; minéraux, bois, blé ; commerce tourné vers les États-Unis ; grands projets C-5, Pacific Link, C-39 ; conjoncture de 2026). **Vérifié par recherche le 24 décembre 2026** : Régie de l'énergie du Canada (2025 : 157,5 G$ d'énergie exportée vers les États-Unis, soit 20,2 % des exportations de marchandises ; 4,3 Mb/j de brut exporté dont 90,1 % vers les États-Unis ; l'ACPP donne 87 %) ; part des exportations vers les États-Unis (75,9 % en 2024, 71,7 % en 2025 : Statistique Canada du 19 février 2026) ; PIB du troisième trimestre de 2026 (+ 2,2 % annualisé contre 1,5 % attendu, 4,1 % au deuxième trimestre, stagnation en juillet et en août, - 0,3 % en septembre : Statistique Canada du 30 novembre) ; chômage (6,5 % en septembre, 6,7 % en octobre ; celui de novembre n'a pas été trouvé) ; LNG Canada phase 2 (décision du 29 septembre 2026, 33 G$, 14 à 28 Mt/an, actionnaires, 4 000 emplois, Pacific Link désigné le 1er octobre, acier chinois le 2 octobre : article du site) ; projet de loi C-39 (Communes 169 contre 153 le 3 décembre, Sénat avant le 18 : article du site et CP24) ; Chine qui baisse ses droits sur le porc et le poisson (article du site sur Shenzhen). La citation du héros est le titre d'une vidéo du ministre Champagne sur le budget (« All the elements are there for Canada to grow »). **De mémoire, à revérifier** : thèse des produits de base de Harold Innis, puits de Leduc n° 1 (13 février 1947, 133 puits secs avant), nickel de Sudbury, hydroélectricité, agrandissement de Trans Mountain en 2024, première phase de LNG Canada en 2025, minéraux critiques et Cercle de feu, conflit du bois d'œuvre depuis les années 1980, canola, Loi visant à bâtir le Canada de 2025 (projet de loi C-5), pétrole cher et déficit (article du site sur le budget).
    **11 L'environnement et le climat** : 6 chapitres (Kyoto, Paris, 2021 ; tarification du carbone ; émissions ; feux de forêt ; 3 décembre 2026 ; provinces et critiques). **Vérifié** : annonce du 3 décembre 2026 (« on track to cut emissions by about a quarter from 2005 levels », cible de 40 à 45 % de Trudeau, 30 % de Harper, 28 % de meilleur scénario il y a un an, programme d'action vers la carboneutralité, indicateurs annuels, Guilbeault « hope and a prayer » : article du site, CP24, SCMP, Boston Globe ; la transcription n'a pas été lue) ; inventaire d'avril 2026 (baisse presque arrêtée en 2024 : article du site) ; saison de feux de 2026 (4 793 feux et 4,1 M ha au 18 août contre 7,7 M ha en 2025 à la même date, 1 747 feux et 166 400 ha au 10 juin, plus de 100 millions d'Américains sous alerte en juillet, 2023 et 2025 les deux pires saisons : article du site). **De mémoire, à revérifier** : Kyoto signé en 1997, ratifié en 2002 et quitté en 2011, cible de Harper de 30 % déposée en 2015, loi de 2021 sur la neutralité carbone en 2050, taxe de la Colombie-Britannique du 1er juillet 2008, marché du Québec en 2013, loi fédérale de 2019 et arrêt de la Cour suprême du 25 mars 2021 (six contre trois), fin de la taxe des consommateurs le 1er avril 2025, plafond d'émissions du secteur pétrolier annoncé sous Trudeau, centrale à charbon de l'Ontario fermée en 2014, part de l'hydroélectricité, réchauffement « deux fois plus vite » que la moyenne mondiale (ECCC), émissions des feux hors inventaire. Le texte dit que Guilbeault a quitté le cabinet « à propos de l'accord avec l'Alberta sur un pipeline » (article du site).
    **12 L'Arctique et la souveraineté** : 6 chapitres (Nord, Inuits, Rangers ; DEW et NORAD ; passage du Nord-Ouest ; île Hans et plateau ; 2025-2026 : Arctic Sentry, Groenland ; plan du 12 mars 2026). **Vérifié** : annonce du 12 mars 2026 aux Territoires du Nord-Ouest (transcription du Cabinet du Premier ministre : 40 % du territoire et plus de 70 % des côtes, Diefenbaker en 1958, « Arctic Economic and Security Corridor » confié au Bureau des grands projets en septembre 2025 ; BNN Bloomberg : 35 G$, plus de 40 G$ selon le gouvernement, 32 G$ du fonds du NORAD, sites avancés à Yellowknife, Inuvik, Iqaluit et Happy Valley-Goose Bay, centres de soutien à Whitehorse et Resolute, route et port de Grays Bay) ; radar transhorizon de plus de 6 G$ annoncé à Iqaluit en mars 2025 ; Arctic Sentry (11 février 2026, douze mois, article du site) ; accord de sécurité avec le Groenland (annoncé le 18, signé le 22 septembre 2026, trois bases envisagées) et message de Trump du 13 octobre (articles du site). **De mémoire, à revérifier** : ligne DEW (1957, 63 stations), NORAD de 1958 et renouvellement sans terme en 2006, déplacements d'Inuits vers Resolute et Grise Fiord et excuses du 18 août 2010 à Inukjuak, Rangers depuis 1947, pétrolier Manhattan (1969), loi de 1970 sur la pollution des eaux arctiques, Polar Sea (1985) et accord de 1988, île Hans partagée le 14 juin 2022, mer de Beaufort, demandes de plateau continental à l'ONU. L'image d'OTAN du chapitre est celle de l'article du site (chars dans la neige).
    **13 Les relations avec les États-Unis** : 6 chapitres (1812-1940 ; 1945-1970 ; 1970-1988 ; ALENA et ACEUM ; irritants : Keystone XL, bois, lait ; 2025-2026). **Vérifié** (déjà noté pour le grand sujet « Le Canada de Carney face à Trump ») : ACEUM non renouvelé le 1er juillet 2026, arrêt du 20 février 2026 (6 contre 3), G20 de Doral, CP24 du 15 décembre 2026 (discussions « au même point »). **De mémoire, à revérifier** : Rush-Bagot (1817), frontière du 49e parallèle, réciprocité de 1854 à 1866, élection de 1911, accord d'Ogdensburg (18 août 1940), Pacte de l'automobile (signé le 16 janvier 1965 au ranch de Johnson, clause de production égale aux ventes), objecteurs de conscience du Vietnam, FIRA (1974), Programme énergétique national (1980), sommet du Shamrock (17 et 18 mars 1985), accord de 1988 en vigueur le 1er janvier 1989 (la photo montre la signature de la loi de mise en œuvre), accord sur les pluies acides de 1991, ALENA du 1er janvier 1994, refus de la guerre d'Irak (17 mars 2003), droits de 2018 sur l'acier et l'aluminium, signature de l'ACEUM le 30 novembre 2018 et entrée en vigueur le 1er juillet 2020, Keystone XL (refus de 2015, accord de 2017, permis annulé en janvier 2021, abandon le 9 juin 2021), gestion de l'offre. Citation du héros : Trudeau devant le National Press Club le 25 mars 1969 (éléphant), traduite et abrégée.
    **Australie, fiches 01 à 05 « cours complet » écrites le 24 décembre 2026** (demande « fais australie » : première série de l'Australie, qui n'avait aucune fiche ; même méthode : `python3 outils/civi-express/cours/bati.py <module>` avec `DOSS=australie`, modules **`histoire_au.py`, `systeme_au.py`, `aborigenes_au.py`, `immigration_au.py`, `multiculturalisme_au.py`** (suffixe `_au`) ; pages `l-histoire-de-l-australie`, `le-systeme-politique`, `les-aborigenes`, `l-immigration-et-les-frontieres`, `le-multiculturalisme` dans `deuxieme_annee/langues/anglais/australie/`, images dans `australie/images/` ; accents vert `#0f7d5a`, bleu `#245a9c`, terre `#b5481a`, sarcelle `#1f6f8b`, magenta `#a0306a` ; `une={'au': 5}` ; la fiche 01 est gratuite, `l-histoire-de-l-australie` était déjà dans `FICHES_CIVI_GRATUITES`). `<title>` de la forme « X de l'Australie · Civilisation anglophone » (un suffixe plus long fait passer le titre de l'image de partage sur 3 lignes). **Photos** : les agents `web-fetch` ont trouvé les fichiers Commons, mais on peut aussi télécharger directement `upload.wikimedia.org/wikipedia/commons/<h0>/<h0h1>/<Nom>` avec `curl` et un agent de lecture « Mozilla/5.0 (compatible; …-bot/1.0) » (marche par moments pour les fichiers de moins de 1 280 px, 429 sinon ; la recherche et les catégories de Commons répondent « too busy »). Licences : Première Flotte (William Bradley), Eureka (J. B. Henderson), débarquement d'Anzac Cove (carte postale de 1915), Parlement fédéral de 1901 (Tom Roberts), Darwin 1942 (marine royale australienne, Mémorial de la guerre), Whitlam (portrait de 1974 et photo du 11 novembre 1975, Archives nationales d'Australie) : domaine public ; Parlement de Canberra (Ted Hennicke, **CC BY-SA 4.0**), Albanese (gouvernement australien, **CC BY 4.0**), Uluru (Ek2030372672, **CC BY-SA 4.0**), excuses de Rudd à Melbourne (virginiam, **CC BY-SA 2.0**), badge de 1967 (Museums Victoria, Jon Augier, **CC BY 4.0**), file du référendum de 2023 (Gnangcomapp, **CC BY-SA 4.0**), Manus 2012 (ministère de l'Immigration, **CC BY 2.0**), cargo Tampa à Papeete en 2009 (Rémi Jouan, **CC BY-SA 3.0**), Cronulla 2005 (Warren Hudson, **CC BY 2.0**, 800 px seulement) : attribution exigée. **Non trouvées** : portrait de Barton, de Mabo, de Kerr, d'Al Grassby (429), Ten Pound Poms (SS Orontes est vertical), Tampa en 2001, bureau de vote de Bondi ; le tract « Keep Australia White » de 1917 n'est pas repris (caricature raciste).
    **Piège à signaler** : l'article du site `australia-one-nation` date l'élection fédérale du **3 mai 2026** (77 sièges sur 151, One Nation 4 sénateurs) : c'est faux, l'élection a eu lieu le **3 mai 2025** (travaillistes 94 sièges sur 150, Dutton battu dans sa circonscription). Les cours suivent les faits vérifiés ; l'article est lié depuis la fiche 05 (carte « Lire aussi »). Le sondage Newspoll du 14 décembre 2026 (One Nation 26 %, Coalition 26 %, travaillistes 25 %) est vérifié ; le nom du chef de l'opposition en décembre 2026 n'a pas été trouvé (non cité).
    **01 L'histoire de l'Australie** : 6 chapitres (1788 ; laine, or, Eureka ; Fédération de 1901 et Australie blanche ; Gallipoli, conscription refusée, Darwin et le tournant de Curtin ; 1945-1990 ; mémoire disputée du 26 janvier et de l'Anzac). Périmètre : ni les Aborigènes en détail (03), ni la crise de 1975 (02), ni la politique migratoire (04). Citation du héros : Curtin, The Herald, 27 décembre 1941 (« Australia looks to America »). **Vérifié** : sondages de janvier 2026 sur le 26 janvier (IPA 76 % pour garder la date, Roy Morgan 60,5 % contre un déplacement et 72 % pour garder le nom « Australia Day », Ipsos 28 % pour changer ; les résultats divergent selon la question et l'échantillon). **De mémoire, à revérifier** : Cook en 1770, onze navires et environ 1 400 personnes de la Première Flotte, 750 condamnés, environ 162 000 condamnés de 1788 à 1868, dernier convoi en 1868 en Australie-Occidentale, terra nullius rejetée par Mabo en 1992, population de 430 000 en 1851 et de 1,7 million en 1871, Eureka le 3 décembre 1854 (environ 30 morts), Henry Parkes et Tenterfield, référendums de 1898-1900, loi sur la restriction de l'immigration de 1901 et fin du test de dictée en 1958, Barton Premier ministre de 1901 à 1903, 416 000 volontaires et 60 000 morts de 1914-1918, environ 8 700 Australiens morts à Gallipoli, référendums sur la conscription de 1916 et 1917, Darwin le 19 février 1942 (environ 240 morts), Curtin et le rappel des troupes d'Afrique du Nord, ANZUS le 1er septembre 1951, 60 000 soldats au Vietnam et loterie de 1964, Whitlam de 1972 à 1975, dollar flottant en 1983, Australia Act de 1986, formule « black armband » de Howard en 1996, 26 janvier jour férié national en 1994, Anzac Day depuis 1916, 7,4 millions d'habitants en 1945, 12,5 en 1970 et 17,0 en 1990 (estimations).
    **02 Le système politique** : 6 chapitres (fédération et Haute Cour ; Chambre et Sénat, double dissolution ; vote obligatoire et préférentiel ; partis, 3 mai 2025 et 2026 ; gouverneur général et crise de 1975 ; république et référendums). Citation du héros : Whitlam sur les marches du Parlement le 11 novembre 1975 (« Well may we say God save the Queen… »). **Vérifié par recherche** : élection du 3 mai 2025 (travaillistes 94 sièges sur 150, environ 35 % des premières préférences, Dutton battu, Bandt battu : Al Jazeera, ANU, IDEA), huit référendums acceptés sur 44 ou 45 propositions (les sources donnent 44 ou 45 : le cours écrit 45), article 128 (double majorité), sondage YouGov de novembre 2024 (59 % contre une république ; les dernières enquêtes trouvées datent de 2024), Albanese exclut un référendum républicain pendant son mandat, Newspoll du 14 décembre 2026. **De mémoire, à revérifier** : 128 articles de la Constitution, Haute Cour de 1903 à sept juges, Canberra choisie en 1908 et fondée en 1913, Parlement à Canberra depuis 1927 et nouveau bâtiment de 1988, 150 députés pour trois ans et 76 sénateurs, impôt sur le revenu cédé à Canberra pendant la guerre, cinq Premiers ministres changés par leur camp de 2010 à 2018, sept doubles dissolutions depuis 1901 (la dernière en 2016), vote obligatoire en 1924 (participation de moins de 60 % en 1922), inscription obligatoire en 1911, vote préférentiel pour la Chambre depuis 1918, amende de 20 dollars, Mostyn gouverneure générale depuis juillet 2024, Kerr et Fraser en 1975, élection du 13 décembre 1975, référendum du 6 novembre 1999 (environ 55 % de non, aucun État en faveur). L'article du site `australia-albanese-regulateur-surete-ia-2026` est la carte de la fiche 02 (aucun article du site ne traite des institutions).
    **03 Les Aborigènes** : 6 chapitres (60 000 ans et Country ; dépossession et lois de protection jusqu'en 1967 ; générations volées et excuses de 2008 ; Mabo, titre autochtone et indemnisations de 2026 ; écart de santé et de prison, Closing the Gap ; Uluru, Voix de 2023, traité de Victoria). Citation du héros : Keating à Redfern, 10 décembre 1992. **Vérifié par recherche** : recensement de 2021 (812 728 personnes, 3,2 %, +25,2 % depuis 2016), référendum du 14 octobre 2023 (non 60,06 %, oui 39,94 %, participation 89,95 %, six États et le Territoire du Nord contre, Territoire de la capitale pour), taux d'emprisonnement de 1 690 à 2 412 pour 100 000 adultes de 2006 à 2021 (ABS), rapport annuel de la Commission de la productivité du 29 juillet 2026 (l'emploi et les droits sur les terres et les mers sont en bonne voie, l'espérance de vie s'améliore sans atteindre la cible ; **sources divergentes** sur le nombre de cibles en bonne voie : 3 sur 15 évaluées selon NIT, 1 atteinte et 3 en bonne voie sur 19 selon la commissaire à la justice sociale), traité de Victoria signé le 13 novembre 2025, en vigueur le 12 décembre 2025, Gellung Warl établie le 1er mai 2026 (assemblée élue le 24 avril), sans droit de veto. Indemnisations de 2026 (Yindjibarndi 150,1 M$ le 12 mai, Gudanji et Yanyuwa 54,7 M$ le 27 février) : **d'après l'article du site seulement**. **De mémoire, à revérifier** : 250 langues, présence de plus de 60 000 ans, estimation de 300 000 à un million d'habitants en 1788, massacre de Myall Creek en 1838, vote fédéral de 1962 et obligation de voter en 1984, référendum de 1967 (plus de 90 % de oui), rapport Bringing Them Home de 1997 (un enfant sur dix à un sur trois), excuses de Rudd le 13 février 2008, Mabo (action de 1982, jugement du 3 juin 1992, mort le 21 janvier 1992), Native Title Act de 1993, arrêt Wik de 1996 et loi de 1998, Uluru restitué en 1985, commission royale de 1991 (339 recommandations), écart d'espérance de vie de huit à neuf ans, Déclaration d'Uluru de mai 2017 (environ 250 délégués), enfants placés plus souvent. Le lien de l'ABS est signalé 503 aux robots (il s'ouvre dans un navigateur). La légende de la photo de la file du référendum de 2023 ne cite pas le lieu (Commons indique une école de Campbell, division de Tangney, non vérifiée).
    **04 L'immigration et les frontières** : 6 chapitres (Ten Pound Poms, fin de l'Australie blanche, réfugiés du Vietnam ; pays d'immigrés ; Tampa et solution du Pacifique ; Sovereign Borders, Manus, Nauru, NZYQ ; étudiants et migration temporaire 2023-2026 ; citoyenneté). Citation du héros : Howard, 28 octobre 2001. **Vérifié par recherche** : recensement de 2021 (27,6 % nés à l'étranger contre 26,3 % en 2016, 48,2 % avec au moins un parent né à l'étranger ; l'instantané de l'ABS donne 29,3 % et 51,5 % sur une autre base), programme permanent de 185 000 places pour 2026-2027 (inchangé), plafond de 295 000 nouveaux étudiants pour 2027, immigration nette de 286 000 en 2025-2026 (ABS, 18 décembre 2026, troisième baisse), objectifs de 245 000 puis 225 000, sommet autour de 556 000 (année finissant en septembre 2023 ; une autre source cite 536 000), accord de trente ans avec Nauru pour le groupe NZYQ (environ 2,5 milliards de dollars selon la presse), budget de 581 millions de dollars pour le traitement à l'étranger en 2025-2026 (Conseil des réfugiés). **De mémoire, à revérifier** : environ un million de Britanniques avec passage aidé de 1945 à 1982, fin du test de dictée en 1958, critères de race supprimés en 1973, premier bateau vietnamien à Darwin en 1976 et plus de 100 000 réfugiés d'Indochine, ordre des pays de naissance (Angleterre, Inde, Chine, Nouvelle-Zélande, Philippines), système de points, accord trans-Tasman de 1973 et accès direct à la citoyenneté depuis 2023, Tampa le 26 août 2001 (433 personnes), élection du 10 novembre 2001, annonce de Rudd le 19 juillet 2013, opération Sovereign Borders de septembre 2013, décision de Papouasie-Nouvelle-Guinée de 2016 et fermeture de Manus en 2017, arrêt NZYQ du 8 novembre 2023 (unanimité, environ 280 libérés), mesures de septembre 2026 (famille et taxe d'environ 1 500 dollars : un seul rapport d'ICEF), citoyenneté après quatre ans dont un an de visa permanent, communes qui renoncent au 26 janvier depuis 2017. Les arrivées par bateau de 2026 n'ont pas été trouvées. Les liens de l'ABS sont signalés 503 aux robots.
    **05 Le multiculturalisme** : 6 chapitres (Grassby, Fraser et Hawke ; langues et religions ; Cronulla et Howard ; marches de 2025 ; attentat de Bondi ; rapport final de décembre 2026). Citation du héros : Albanese, tribune du 14 janvier 2026. **Vérifié par recherche** : attentat du 14 décembre 2025 à Bondi (15 morts, Hanouka, jour de deuil national le 22 janvier 2026, rappel du Parlement, rachat national d'armes, nouvel accord sur les armes), commission royale établie le 9 janvier 2026 sous la juge Virginia Bell, rapport intermédiaire du 30 avril 2026 (14 recommandations, dont des recommandations classifiées), **rapport final du 18 décembre 2026 (74 recommandations, plus de 20 000 contributions, réponse du gouvernement début 2027)**, interdiction des symboles de haine, délit de doxxing et « devoir de vigilance numérique » (communiqué du Premier ministre), marches du 31 août 2025 (Al Jazeera, RNZ), recensement de 2021 (43,9 % de chrétiens contre 52,1 % en 2016, 38,9 % sans religion contre 30,1 %, 5 663 709 personnes parlant une autre langue). **De mémoire, à revérifier** : discours de Grassby d'août 1973 (titre exact), loi de 1975, rapport Galbally de 1978, SBS (1978 et 1980) et plus de soixante langues, Agenda de 1989, mandarin, arabe et vietnamien en tête des langues, Cronulla (4 décembre 2005 pour l'agression des sauveteurs, 11 décembre, environ 5 000 personnes), réponse de Howard sur le racisme, test de citoyenneté de 2007 et ministère rebaptisé, politique de Gillard de février 2011, tireurs « se réclamant de l'État islamique » (presse), positions de l'opposition en 2025 (Sussan Ley). La date d'élection de l'article `australia-one-nation` est fausse (voir plus haut) ; les photos du Cronulla (Warren Hudson, CC BY 2.0) font 800 px seulement.
    **Fiche 04 « Le New Deal » en ligne** (6 décembre 2026, Premium, module `fiches/newdeal.py`, images `etats-unis/images/newdeal-*.webp`,
    affiche WPA de Vera Bock en héros) : faite et mise en ligne directement, comme la fiche 03 ; « À la une » (`une={'us': 4}`).
    **Fiche 05 « La guerre froide » en ligne** (6 décembre 2026, Premium, module `fiches/guerrefroide.py`, images
    `etats-unis/images/guerrefroide-*.webp`, Reagan à la porte de Brandebourg en héros) : faite et mise en ligne directement ;
    « À la une » (`une={'us': 5}`).
    **Fiche 06 « Le 11 septembre » en ligne** (6 décembre 2026, Premium, module `fiches/onzeseptembre.py`, images
    `etats-unis/images/11s-*.webp`, pompiers de New York dans les décombres en héros) : l'événement et la riposte, sans rien reprendre
    de la fiche d'actualité « 25 ans après le 11-Septembre » ; « À la une » (`une={'us': 6}`).
    **Fiches 07 à 12 en ligne** (7 décembre 2026, Premium, faites en parallèle par six sous-agents puis relues) : 07 « La Constitution »
    (`fiches/constitution.py`, `constit-*`), 08 « Le fédéralisme » (`federalisme.py`, `fede-*`), 09 « Les pouvoirs du président »
    (`president.py`, `pres-*`), 10 « Le Congrès » (`congres.py`, `congres-*`), 11 « La Cour suprême » (`coursupreme.py`, `cour-*`),
    12 « L'élection présidentielle et le collège électoral » (`election.py`, `elec-*`) ; « À la une » (`une={'us': 12}`). Périmètres
    tenus pour éviter les doublons entre fiches voisines (aucune idée, date, photo ni mot repris d'une autre fiche : Marbury et
    Obergefell dans la 11, le plan de Roosevelt de 1937 dans la 11, Dobbs dans la 08, la loi IEEPA et l'immunité dans la 09) :
    vérifier de même les fiches suivantes (mots : script qui compare les `mots` de tous les modules).
    **Fiche 13 « L'argent en politique et le lobbying » en ligne** (7 décembre 2026, Premium, module `fiches/argent.py`, images
    `etats-unis/images/argent-*.webp`, panneau de K Street en héros) ; « À la une » (`une={'us': 13}`).
    **Fiche 14 « Le droit de vote et le découpage des circonscriptions » en ligne** (7 décembre 2026, Premium, module
    `fiches/vote.py`, images `etats-unis/images/vote-*.webp`, panneau « Vote » de Madison en héros) ; « À la une » (`une={'us': 14}`).
    **Fiche 15 « La polarisation démocrates / républicains » en ligne** (7 décembre 2026, Premium, module `fiches/polarisation.py`,
    images `etats-unis/images/polar-*.webp`, face-à-face de la « marche pour Trump » de 2017 en héros) ; « À la une » (`une={'us': 15}`).
    **Fiche 16 « La religion et la politique » en ligne** (7 décembre 2026, Premium, module `fiches/religion.py`, images
    `etats-unis/images/relig-*.webp`, monument des Dix Commandements d'Austin en héros) ; « À la une » (`une={'us': 16}`).
    **Fiche 17 « Le rêve américain » en ligne** (7 décembre 2026, Premium, module `fiches/reve.py`, images
    `etats-unis/images/reve-*.webp` et `reve-americain-*.webp` de l'ancien chapitre, maison de tourbe des Haumont (Nebraska, 1886) en
    héros ; la photo « Migrant Mother » reste réservée à la fiche 18) ; « À la une » (`une={'us': 17}`).
    **Fiche 18 « La pauvreté et les inégalités » en ligne** (7 décembre 2026, Premium, module `fiches/pauvrete.py`, images
    `etats-unis/images/pauv-*.webp`, « Migrant Mother » de Dorothea Lange en héros), d'après la planche modèle validée (« Poverty
    and inequality ») revue pour ne rien reprendre des fiches 04 (dates de 1965 et 1996, « the safety net ») et 17 ;
    « À la une » (`une={'us': 18}`).
    **Fiche 19 « L'immigration » en ligne** (7 décembre 2026, Premium, module `fiches/immigration.py`, images
    `etats-unis/images/immig-*.webp` + `immigration-loi-1965.webp`, immigrants sur un paquebot vers 1906 en héros) ; « À la une » (`une={'us': 19}`).
    **Fiche 20 « La frontière avec le Mexique » en ligne** (7 décembre 2026, Premium, module `fiches/frontiere.py`, images
    `etats-unis/images/front-*.webp` + `immigration-mur-tijuana.webp`, clôture qui entre dans le Pacifique en héros) ; « À la une » (`une={'us': 20}`).
    **Fiche 21 « Les minorités » en ligne** (7 décembre 2026, Premium, module `fiches/minorites.py`, images
    `etats-unis/images/minor-*.webp` + `minorites-torlino.webp` et `minorites-mochida.webp`, danseurs du National Pow Wow en héros) ; « À la une » (`une={'us': 21}`).
    **Fiche 22 « Les droits civiques » en ligne** (8 décembre 2026, Premium, module `fiches/droitsciviques.py`, images
    `etats-unis/images/droits-*.webp` + `droits-civiques-washington.webp`, marcheurs du 28 août 1963 photographiés par Leffler en héros ;
    le mouvement lui-même, sa stratégie, sa scission et ses limites, sans rien reprendre de la fiche 03) ; « À la une » (`une={'us': 22}`).
    **Fiche 23 « Black Lives Matter et les violences policières » en ligne** (8 décembre 2026, Premium, module `fiches/blm.py`,
    images `etats-unis/images/blm-*.webp`, jeune manifestant de Washington le 2 juin 2020 en héros ; le mouvement né en 2013,
    Ferguson, George Floyd, « Defund the police » et le retour de balancier, sans rien reprendre des fiches 02, 03, 19 et 22) ;
    « À la une » (`une={'us': 23, 'uk': 2}`, `une_code='us'`).
    **Fiche 24 « Les inégalités de genre » en ligne** (8 décembre 2026, Premium, module `fiches/genre.py`,
    images `etats-unis/images/genre-*.webp`, pancartes de la Marche des femmes de Washington (21 janvier 2017) en héros ;
    féminisme de Friedan, Title IX, pénalité de maternité, #MeToo et plafond de verre, sans le 19e amendement (fiche 07) ni
    l'avortement (fiches 08 et 11)) ; « À la une » (`une={'us': 24, 'uk': 2}`, `une_code='us'`).
    **Royaume-Uni, fiche 01 « L'Empire britannique » en ligne** (8 décembre 2026, gratuite, module `fiches/empire.py`, images
    `royaume-uni/images/empire-*.webp`, jubilé de diamant de Victoria (Gow) en héros ; faite et mise en ligne directement à la demande du
    propriétaire, « occupons-nous du Royaume-Uni ») : construction de l'Empire, Inde, force, partition, Suez ; ne reprend rien des fiches 16
    (Commonwealth) et 17 (mémoire de l'Empire : excuses, réparations, statues), à garder pour elles. « À la une » de la page Royaume-Uni
    (`une={'us': 22, 'uk': 1}`) et de l'index : `une_code` dans `pages.py` = pays de la dernière fiche faite (`une_texte` la décrit).
    Après une fiche : `python3 outils/civi-express/pages.py anglais` (ne régénérer que la langue concernée).
    **Royaume-Uni, fiche 02 « La révolution industrielle » en ligne** (8 décembre 2026, Premium, module `fiches/revolution.py`, images
    `royaume-uni/images/revind-*.webp`, *Coalbrookdale by Night* de Loutherbourg en héros) : pourquoi le Royaume-Uni, l'usine et le coton,
    le chemin de fer, le coût humain, la désindustrialisation (Ratcliffe-on-Soar) ; rien sur Thatcher ni la grève des mineurs (fiche 03),
    ni sur le « net zero » (fiche 33). « À la une » (`une={'us': 22, 'uk': 2}`, `une_code='uk'`).
    **Royaume-Uni, fiche 03 « L'ère Thatcher » en ligne** (8 décembre 2026, Premium, module `fiches/thatcher.py`, images
    `royaume-uni/images/thatcher-*.webp`, portrait de 1983 (Nationaal Archief, CC0) en héros) : rupture de 1979, Malouines, grève des
    mineurs, privatisations et « capitalisme populaire », poll tax et chute ; rien sur New Labour (04), le Brexit (13), la City et le
    Big Bang (27) ni la désindustrialisation (02). « À la une » (`une={'us': 24, 'uk': 3}`, `une_code='uk'`).
    **Royaume-Uni, fiche 04 « New Labour et Tony Blair » en ligne** (8 décembre 2026, Premium, module `fiches/newlabour.py`, images
    `royaume-uni/images/newlabour-*.webp`, Tony Blair à Noordwijk en mai 1997 en héros) : clause IV et troisième voie, victoire de 1997 et
    indépendance de la Banque d'Angleterre, salaire minimum et services publics, guerre d'Irak, crise de 2008 et défaite de 2010 ; le
    Vendredi saint en une date seulement (fiche 11), rien sur la relation Bush-Blair (15), la dévolution (09, 10) ni les Lords (07).
    « À la une » (`une={'us': 24, 'uk': 4}`, `une_code='uk'`).
    **Royaume-Uni, fiche 05 « Le système politique » en ligne** (8 décembre 2026, Premium, module `fiches/systeme.py`, images
    `royaume-uni/images/systeme-*.webp`, palais de Westminster (Julian Herzog) en héros) : Constitution non écrite, souveraineté du
    Parlement (Dicey), fusion des pouvoirs, opposition et questions au Premier ministre, « dictature élective » ; rien sur la monarchie (06),
    les Lords (07), le mode de scrutin et les partis (08), la dévolution (09 à 11) ni le Brexit (13). « À la une »
    (`une={'us': 25, 'uk': 5}`, `une_code='uk'`).
    **Royaume-Uni, fiche 06 « La monarchie » en ligne** (8 décembre 2026, Premium, module `fiches/monarchie.py`, images
    `royaume-uni/images/monarchie-*.webp`, carrosse d'or du couronnement de 2023 (Katie Chan) en héros) : un roi qui règne sans
    gouverner (dernier veto en 1708), les trois droits de Bagehot et le discours du Trône, la couronne symbole de continuité (mort
    d'Élisabeth II), le Sovereign Grant et le Crown Estate, une légitimité qui dépend de l'opinion (Diana, sondages YouGov) ; rien
    sur les Lords (07), les royaumes du Commonwealth (16) ni la mémoire de l'Empire (17). « À la une » (`'uk': 6`, `une_code='uk'`).
    **Royaume-Uni, fiche 07 « La Chambre des lords » en ligne** (8 décembre 2026, Premium, module `fiches/lords.py`, images
    `royaume-uni/images/lords-*.webp`, la Chambre pendant un débat sur l'Ukraine (House of Lords, Flickr, 2022) en héros ; photos du
    Parlement prises directement sur Flickr quand Wikimedia renvoie des erreurs 429) : Parliament Act de 1911, convention de
    Salisbury, pairs à vie et crossbenchers, fin des héréditaires (1999, 2026), chambre de relecture (aide à mourir tombée en
    avril 2026), réformes réussies ou échouées ; rien sur la Cour suprême ni Hailsham (05), le discours du Trône (06) ni les partis
    (08). « À la une » (`'uk': 7`, `une_code='uk'`).
    **Royaume-Uni, fiche 08 « Les partis et les élections » en ligne** (9 décembre 2026, Premium, module `fiches/partis.py`, images
    `royaume-uni/images/partis-*.webp`, panneau « Polling Station » de Hull (4 juillet 2024) en héros) : naissance du Labour, scrutin
    majoritaire et référendum de 2011, « mur rouge » de 2019, majorité de 2024 avec un tiers des voix, fragmentation de 2026 (Reform UK,
    Verts) ; rien sur la fusion des pouvoirs ni la chute d'un Premier ministre sans élection (05), la clause IV, 1997 ni 2010 (04), le
    SNP (09) ni le référendum de 2016 (13). « À la une » (`'uk': 8`, `une_code='uk'`).
    **Royaume-Uni, fiche 09 « L'Écosse et l'indépendance » en ligne** (10 décembre 2026, Premium, module `fiches/ecosse.py`, images
    `royaume-uni/images/ecosse-*.webp`, rassemblement indépendantiste de George Square (Glasgow, 2 novembre 2019) en héros) : Union de
    1707, dévolution et Holyrood, majorité du SNP en 2011, référendum de 2014, Brexit et arrêt de la Cour suprême de 2022, sondage
    Ipsos de novembre 2026 ; rien sur la souveraineté du Parlement (05), le scrutin majoritaire (08), le pays de Galles (10),
    l'Irlande du Nord (11) ni le référendum de 2016 au-delà du vote écossais (13). « À la une » (`'uk': 9`, `une_code='uk'`).
    **Royaume-Uni, fiche 10 « Le pays de Galles » en ligne** (10 décembre 2026, Premium, module `fiches/galles.py`, images
    `royaume-uni/images/galles-*.webp`, marche indépendantiste de Cardiff (1er octobre 2022) en héros) : annexion de 1536-1543,
    Tryweryn et Plaid Cymru, dévolution de 1997 au Senedd, langue galloise (loi de 1993, un million de locuteurs en 2050),
    élection du Senedd de 2026 et indépendance ; rien sur la grève des mineurs (03), le scrutin majoritaire (08) ni les
    référendums écossais (09). « À la une » (`'uk': 10`, `une_code='uk'`).
    **Royaume-Uni, fiche 11 « L'Irlande du Nord et la frontière » en ligne** (10 décembre 2026, Premium, module
    `fiches/irlandenord.py`, images `royaume-uni/images/irlande-nord-*.webp` + `irlande-free-derry.webp`, mur de paix de
    Cupar Way (Belfast, 2010) en héros) : partition de 1921 et État unioniste, Bloody Sunday et Troubles, Vendredi saint
    (partage du pouvoir, principe du consentement), protocole puis cadre de Windsor, Michelle O'Neill Première ministre et
    crise budgétaire de 2026 ; rien sur la réunification ni le Brexit vu de Dublin (fiches de l'Irlande), ni le référendum
    de 2016 en général (13). « À la une » (`'uk': 11`, `une_code='uk'`).
    **Royaume-Uni, fiche 12 « L'identité anglaise » en ligne** (10 décembre 2026, Premium, module `fiches/anglaise.py`,
    images `royaume-uni/images/anglaise-*.webp`, Union Jack et croix de Saint-Georges sur une façade de Kew Road (2025) en
    héros) : Englishness et Britishness (Euro 96), question anglaise après la dévolution, Brexit vote anglais, Southgate et
    racisme après la finale de 2021, drapeaux de l'été 2025 ; rien sur le référendum de 2016 en général (13), Windrush ni
    les émeutes de 2024 (19). « À la une » (`'uk': 12`, `une_code='uk'`).
    **Royaume-Uni, fiche 13 « Le Brexit » en ligne** (10 décembre 2026, Premium, module `fiches/brexit.py`, images
    `royaume-uni/images/brexit-*.webp`, foule de Parliament Square le 31 janvier 2020 (Andrew Davidson) en héros) : Européen à
    reculons (1975, rabais, euro et Schengen), référendum de 2016 et « take back control », trois ans d'impasse (accord de May
    rejeté), accord de commerce de 2021 et retour des contrôles, regret et rapprochement (sommet de 2025, European Partnership
    Bill et ses lignes rouges) ; rien sur « Get Brexit done » ni 2019 (08), le protocole et Windsor (11), les résultats par
    nation (12) ni les accords commerciaux hors UE (14). « À la une » (`'uk': 13`, `une_code='uk'`).
    **Royaume-Uni, fiche 14 « La « Global Britain » » en ligne** (10 décembre 2026, Premium, module `fiches/globalbritain.py`,
    images `royaume-uni/images/global-*.webp`, porte-avions HMS Queen Elizabeth à Yokosuka (4 septembre 2021) en héros) : slogan de
    Lancaster House (2017), basculement vers l'Indo-Pacifique et AUKUS, retour en Europe avec l'Ukraine, accords hors UE (Australie,
    Inde, CPTPP) aux gains minimes, aide ramenée à 0,3 % ; citation d'Acheson (1962) ; rien sur le lien avec Washington ni l'accord
    commercial avec Trump (15), le Commonwealth (16), la mémoire de l'Empire (17) ni le référendum et l'accord avec l'UE (13).
    « À la une » (`'uk': 14`, `une_code='uk'`).
    **Royaume-Uni, fiche 15 « La Special Relationship » en ligne** (10 décembre 2026, Premium, module `fiches/special.py`,
    images `royaume-uni/images/special-*.webp`, Trump et Charles III à Windsor (17 septembre 2025) en héros) : Fulton et la
    guerre froide, accord nucléaire de 1958 et renseignement, Blair et le 11 septembre (« caniche »), Obama et le Brexit
    (« back of the queue »), Trump (accord de mai 2025, guerre en Iran) ; citation de Churchill à Fulton ; rien sur Suez (01),
    les Malouines (03), le vote de mars 2003 et Chilcot (04) ni AUKUS (14). « À la une » (`'uk': 15`, `une_code='uk'`).
    **Royaume-Uni, fiche 16 « Le Commonwealth » en ligne** (10 décembre 2026, Premium, module `fiches/commonwealth.py`,
    images `royaume-uni/images/commonwealth-*.webp`, drapeaux des pays membres sur Parliament Square (FCO, 2013) en héros ; l'ancienne
    image `commonwealth-chogm-antigua-2026.webp`, capture sans licence connue, est retirée) : statut de Westminster, déclaration de
    Londres (l'Inde république), boycott d'Édimbourg (1986), Barbade république, Gabon et Togo ; rien sur l'Empire, Suez ni les
    Chagos (01), ni les excuses, réparations et le discours du roi à Antigua (17). « À la une » (`'uk': 16`, `une_code='uk'`).
    **Royaume-Uni, fiche 17 « La mémoire de l'Empire » en ligne** (10 décembre 2026, Premium, module `fiches/memoire.py`,
    images `royaume-uni/images/memoire-*.webp`, statue de Cecil Rhodes sur la façade d'Oriel College (Christopher Hilton, 2017) en
    héros) : indemnités de 1833 aux propriétaires d'esclaves, Mau Mau (2013), Colston et les statues, bronzes du Bénin et loi de
    1963, excuses sans réparations (Apia 2024, Burnham et Miliband 2026) ; rien sur Amritsar, la partition, Suez, les Chagos ni le
    sondage de janvier 2025 (01), ni la Barbade ou la fin du sommet d'Antigua (16). « À la une » (`'uk': 17`, `une_code='uk'`).
    **Royaume-Uni, fiche 18 « L'immigration et l'asile » en ligne** (10 décembre 2026, Premium, module `fiches/asile.py`,
    images `royaume-uni/images/asile-*.webp` + `immigration-sunak-stop-the-boats-2024.webp`, agents de la Border Force dans le
    détroit du Pas-de-Calais (juin 2023) en héros) : petits bateaux de la Manche, plan Rwanda, solde migratoire après le Brexit
    (944 000 puis 77 000), hôtels et barge Bibby Stockholm, réforme Mahmood et accord « un pour un » avec la France ; citation de
    Starmer (« island of strangers ») ; rien sur Windrush, le multiculturalisme ni les émeutes de 2024 (19), les visas BN(O) (01)
    ni le référendum de 2016 (13). « À la une » (`'uk': 18`, `une_code='uk'`).
    **Royaume-Uni, fiche 19 « Le racisme et le multiculturalisme » en ligne** (10 décembre 2026, Premium, module
    `fiches/racisme.py`, images `royaume-uni/images/racisme-*.webp` + `immigration-windrush-1948.webp`, carnaval de Notting Hill
    (David Iliff, 2006) en héros) : génération Windrush et émeutes de 1958, Powell et les lois sur les relations raciales,
    rapport Macpherson et racisme institutionnel, discours de Munich de Cameron (2011), émeutes de l'été 2024 ; rien sur les petits
    bateaux, le Rwanda ni le solde migratoire (18), les drapeaux de 2025 ni Southgate (12). « À la une » (`une={'us': 33, 'uk': 19}`, `une_code='uk'`).
    **Royaume-Uni, fiche 20 « Les inégalités de genre » en ligne** (11 décembre 2026, Premium, module `fiches/egalite.py`,
    images `royaume-uni/images/genre-*.webp`, statue de Millicent Fawcett sur la place du Parlement (Anthony O'Neil, 2018) en
    héros) : suffragettes et vote des femmes (1918, 1928), Dagenham et l'Equal Pay Act (1970), écart de salaire publié depuis
    2017 et maternité, meurtre de Sarah Everard et violences faites aux femmes, Parlement record de 2024 ; carte d'article =
    l'avortement aux États-Unis (aucun article du site sur les femmes au Royaume-Uni) ; rien sur Friedan, Title IX, #MeToo ni le
    plafond de verre (fiche 24 des États-Unis), ni le scrutin de 2024 en général (08). « À la une » (`une={'us': 36, 'uk': 20}`, `une_code='uk'`).
    **Royaume-Uni, fiche 21 « Les droits trans et la guerre culturelle » en ligne** (11 décembre 2026, Premium, module
    `fiches/trans.py`, images `royaume-uni/images/trans-*.webp`, marche « Trans+ Pride » de Londres (8 juillet 2023) en héros) :
    Section 28 (1988), Gender Recognition Act (2004), autodéclaration écossaise bloquée par l'article 35 (2023), rapport Cass
    (2024), arrêt For Women Scotland (16 avril 2025) et code de l'EHRC (2026) ; carte d'article = la Hongrie et sa loi anti-LGBTQ
    (aucun article du site sur le sujet au Royaume-Uni) ; rien sur Stonewall, le sida ni 303 Creative (fiche 25 des États-Unis),
    ni Buchanan, « woke » ou Bud Light (fiche 33), ni Holyrood en général (09). « À la une » (`une={'us': 39, 'uk': 21}`, `une_code='uk'`).
    **Royaume-Uni, fiche 22 « L'éducation et le système de classes » en ligne** (11 décembre 2026, Premium, module
    `fiches/classes.py`, images `royaume-uni/images/classes-*.webp`, élèves de Harrow à l'exercice militaire (novembre 1927,
    Spaarnestad, domaine public) en héros) : loi Butler et « eleven-plus » (1944), circulaire 10/65 et comprehensive schools,
    frais d'université triplés (9 décembre 2010), grande enquête de la BBC sur les sept classes (2013), TVA sur les écoles
    privées (2025) ; citation de Blair (« The class war is over », 1999) ; carte d'article = le plan Burnham pour les jeunes
    NEET ; rien sur le financement local, les tests ni la dette étudiante américaine (fiche 32 des États-Unis), ni la citation
    d'Orwell (12). Wikimedia n'accepte plus que les vignettes aux tailles standard (500, 960, 1280 px) : jamais 640 ni
    l'original. « À la une » (`une={'us': 42, 'uk': 22}`, `une_code='uk'`).
    **Royaume-Uni, fiche 23 « La pauvreté et le coût de la vie » en ligne** (11 décembre 2026, Premium, module
    `fiches/pauvreteuk.py`, images `royaume-uni/images/pauvrete-*.webp`, marcheurs de Jarrow (octobre 1936) en héros) : Booth et
    Rowntree (la mesure de la pauvreté), promesse de Blair contre la pauvreté des enfants (Toynbee Hall, 1999), banques
    alimentaires Trussell, travailleurs pauvres et « National Living Wage », crise du coût de la vie de 2022 ; citation de
    Marcus Rashford (15 juin 2020) ; dates : limite des deux enfants (2017, fin le 6 avril 2026), bouclier énergétique, Child
    Poverty Act ; carte d'article = la cyberattaque du DWP ; rien sur Beveridge, Attlee, le crédit universel ni l'austérité
    (fiche 24), le logement (25) ni le NHS (26). Quand Wikimedia refuse les vignettes (429, « robot policy »), l'agent de
    lecture web les récupère. « À la une » (`une={'us': 43, 'uk': 23}`, `une_code='uk'`).
    **Royaume-Uni, fiche 24 « Le Welfare State et l'austérité » en ligne** (11 décembre 2026, Premium, module
    `fiches/welfare.py`, images `royaume-uni/images/welfare-*.webp`, affiche « Demand the Beveridge Plan » (1944) en héros) :
    rapport Beveridge et cinq géants (1942), « jour désigné » du 5 juillet 1948 et fin de la loi sur les pauvres, budget
    d'urgence d'Osborne (2010) et gel des aides, Universal Credit (2013) et délai de cinq semaines, fronde travailliste sur le
    PIP (1er juillet 2025) et rapport Timms (24 novembre 2026) ; citation de Beveridge (« a time for revolutions, not for
    patching ») ; carte d'article = le plan Burnham pour les jeunes NEET (comme la fiche 22, seul article sur la réforme des
    aides) ; rien sur Rowntree, la limite des deux enfants ni les banques alimentaires (23), la création du NHS et Bevan (26)
    ni le logement (25). L'ancienne image `welfare-attlee-1945.webp` (Attlee à Potsdam), devenue inutile, est supprimée.
    « À la une » (`une={'us': 43, 'uk': 24}`, `une_code='uk'`).
    **Royaume-Uni, fiche 25 « Le logement » en ligne** (11 décembre 2026, Premium, module `fiches/logementuk.py`, images
    `royaume-uni/images/logement-*.webp`, tentes de sans-abri de Tottenham Court Road (Camden, 4 avril 2024) en héros, citation de
    Lloyd George à Wolverhampton (23 novembre 1918)) : loi Addison et council houses (1919), Right to Buy vu par la fonte du parc
    social (31 % à 16 %), buy-to-let et génération locataire (1996), incendie de Grenfell (2017), fin des expulsions sans motif
    (1er mai 2026) et objectif de 1,5 million de logements ; carte d'article = la grève générale espagnole pour le logement (aucun
    article du site sur le logement au Royaume-Uni) ; rien sur le « près d'un million » d'acheteurs ni le mot « the Right to Buy »
    (03), la « bedroom tax » (24) ni le zonage et Housing First (fiche 26 des États-Unis). Les photos de Becontree et de Grenfell
    viennent de l'ancien chapitre ; `logement-terraced.webp`, inutile, est supprimée. « À la une » (`une={'us': 47, 'uk': 25}`, `une_code='uk'`).
    **Royaume-Uni, fiche 26 « Le NHS » en ligne** (11 décembre 2026, Premium, module `fiches/nhs.py`, images
    `royaume-uni/images/nhs-*.webp` + `sante-bevan-park-hospital-1948.webp`, annonce de presse écossaise « Your new National Health
    Service » (mai 1948, domaine public) en héros, citation de Nigel Lawson (« the closest thing the English people have to a
    religion », 1992)) : ouverture du 5 juillet 1948 et gratuité financée par l'impôt, forfaits de 1951-1952 et démission de
    Bevan (9,90 £ par ordonnance en Angleterre), marché intérieur de 1990 et PFI, applaudissements du jeudi pendant le Covid,
    listes d'attente record et grèves des internes depuis mars 2023 ; carte d'article = la méningite B du Kent (seul article du
    site sur le NHS) ; rien sur Beveridge ni l'État-providence en général (24), ni le système de santé américain (fiche 27 des
    États-Unis). « À la une » (`une={'us': 47, 'uk': 26}`, `une_code='uk'`).
    **Royaume-Uni, fiche 27 « La City et l'économie » en ligne** (12 décembre 2026, Premium, module `fiches/city.py`, images
    `royaume-uni/images/city-*.webp` (gherkin-eglise, banque-1797, lloyds-2024, canary-tamise, euronext-amsterdam,
    truss-demission), église St Andrew Undershaft au pied du « cornichon » (Aurelien Guichard) en héros, citation de Gordon Brown
    à Mansion House (« a new golden age for the City of London », 20 juin 2007)) : Banque d'Angleterre née pour financer la guerre
    (1694), Big Bang (1986), scandale du Libor (2012), perte du passeport européen (2021), mini-budget de Liz Truss (2022) ;
    chiffres : poids de la finance (11 % de la production), excédent commercial des services financiers, sociétés cotées à
    Londres (2 429 puis 1 534), classement GFCI 40 ; carte d'article = les futurs billets de la Banque d'Angleterre (seul article
    économique du site sur le Royaume-Uni) ; rien sur l'indépendance de la Banque en 1997, Northern Rock ni le sauvetage de 2008
    (04), les privatisations (03), le référendum (13) ni l'inflation de 2022 (23), et l'écart entre Londres et les régions reste à
    la fiche 28. « À la une » (`une={'us': 47, 'uk': 27}`, `une_code='uk'`).
    **Royaume-Uni, fiche 28 « Le « levelling up » » en ligne** (12 décembre 2026, Premium, module `fiches/levelling.py`, images
    `royaume-uni/images/levelling-*.webp`, l'Ange du Nord (Gateshead, août 2010) en héros, citation de Boris Johnson à Coventry
    (15 juillet 2021)) : loi sur les Special Areas (1934, Team Valley), « Northern Powerhouse » d'Osborne (2014), livre blanc de 2022
    et ses 12 missions, HS2 coupée au nord de Birmingham (2023), mot retiré en 2024 et plan « Pride in Place » (2025) ; chiffres :
    PIB par habitant Londres / Nord-Est (ONS), fonds annoncés et dépensés (NAO), missions jugées solides (IfG), écoles et inclusion
    (Ofsted) ; dates : agences régionales (1999, 2010), référendum du Nord-Est (2004), maires de métropole (2017), livre blanc sur la
    décentralisation (2024) ; carte d'article = les élections locales de mai 2026 ; rien sur la désindustrialisation (02), les
    mineurs (03), le « mur rouge » (08) ni la City (27). Wikimedia refuse les vignettes à la session (« robot policy ») : l'agent de
    lecture web les récupère. « À la une » (`une={'us': 47, 'uk': 28}`, `une_code='uk'`).
    **Fiche 25 « Les droits LGBTQ+ » en ligne** (8 décembre 2026, Premium, module `fiches/lgbt.py`, images
    `etats-unis/images/lgbt-*.webp`, marche des fiertés de New York (25 juin 2023) en héros ; Stonewall, sida, Respect for Marriage
    Act, 303 Creative, personnes trans, sans Obergefell (fiche 11) ni le Massachusetts (fiche 08)) ; « À la une »
    (`une={'us': 25, 'uk': 4}`, `une_code='us'`).
    **Fiche 26 « Le logement et les sans-abri » en ligne** (8 décembre 2026, Premium, module `fiches/logement.py`, images
    `etats-unis/images/logement-*.webp`, tente de Skid Row (Los Angeles, 2018) en héros ; zonage, Pruitt-Igoe et aides au loyer,
    locataires et gel des loyers de New York, sans-abrisme des villes chères, Housing First contre « Treatment First », citation de
    Sotomayor (Grants Pass) ; rien sur Levittown ni l'accession à la propriété (fiche 17), ni la citation de Roosevelt de 1937
    (fiche 18)) ; « À la une » (`une={'us': 26, 'uk': 5}`, `une_code='us'`).
    **Fiche 27 « Le système de santé » en ligne** (8 décembre 2026, Premium, module `fiches/sante.py`, images
    `etats-unis/images/sante-*.webp`, marche « Medicare for All » de Seattle (24 juillet 2021) en héros ; assurance liée à l'emploi,
    échec de l'assurance universelle (Truman, Clinton), Obamacare, coût record, prix des médicaments ; rien sur la création de
    Medicare et Medicaid en 1965 (fiche 04), NFIB v. Sebelius (fiche 08), le 23 mars 2010 (fiche 15), les coupes de 2025 dans
    Medicaid (fiche 18) ni la fin des crédits d'impôt renforcés (sujet « L'Amérique inabordable »)) ; « À la une »
    (`une={'us': 27, 'uk': 5}`, `une_code='us'`).
    **Fiche 28 « Les opioïdes » en ligne** (8 décembre 2026, Premium, module `fiches/opioides.py`, images
    `etats-unis/images/opio-*.webp`, une mère tenant le portrait de son fils mort d'une overdose (SAMHSA, mai 2015) en héros ;
    OxyContin et Purdue, héroïne puis fentanyl, « morts de désespoir », procès de Purdue et des Sackler, fentanyl et sécurité
    nationale ; rien sur l'espérance de vie ni la source KFF de la fiche 27, ni la loi IEEPA (fiche 09)) ; « À la une »
    (`une={'us': 28, 'uk': 6}`, `une_code='us'`).
    **Fiche 29 « L'avortement » en ligne** (8 décembre 2026, Premium, module `fiches/avortement.py`, images
    `etats-unis/images/avort-*.webp`, manifestation « Bans Off Our Bodies » de New York (14 mai 2022) en héros ; Roe, un droit né des
    juges, pro-life et pro-choice, amendement Hyde, référendums depuis le Kansas, pilule abortive et téléconsultation ; Dobbs
    seulement dans la citation d'Alito et en passant (date repère de la fiche 08), rien sur la droite religieuse (fiche 16)) ;
    « À la une » (`une={'us': 29, 'uk': 6}`, `une_code='us'`).
    **Fiche 30 « Les armes à feu » en ligne** (8 décembre 2026, Premium, module `fiches/armes.py`, images
    `etats-unis/images/armes-*.webp`, foire aux armes de Houston (2007) en héros ; culture des armes, NRA devenue lobby, tueries
    sans réforme, suicides et santé publique, arrêts Bruen et Wolford ; rien sur Heller (fiche 07), Lopez (fiche 08) ni Butler
    (fiche 15)) ; « À la une » (`une={'us': 30, 'uk': 6}`, `une_code='us'`).
    **Fiche 31 « La justice pénale » en ligne** (10 décembre 2026, Premium, module `fiches/justice.py`, images
    `etats-unis/images/justice-*.webp`, galerie de cellules d'un pénitencier (2011) en héros ; guerre contre la drogue et
    incarcération de masse, crack et inégalités raciales, plaider-coupable (Gideon), peine de mort (Gregg, Furman), First Step Act ;
    rien sur les violences policières (fiche 23), le vote des condamnés (fiche 14) ni le 13e amendement (fiche 02)) ; « À la une »
    (`une={'us': 31, 'uk': 17}`, `une_code='us'`).
    **Fiche 32 « L'éducation et les universités » en ligne** (10 décembre 2026, Premium, module `fiches/education.py`, images
    `etats-unis/images/educ-*.webp`, diplômés de Harvard devant Sever Gate (2015) en héros ; financement local des écoles (arrêt
    Rodriguez), tests et choix de l'école (No Child Left Behind), université à crédit (Higher Education Act), universités d'élite et
    enfants des riches, Harvard face à Trump ; rien sur Brown (03, 22), Title IX (24), la discrimination positive (11), la prière à
    l'école (16), le GI Bill ni l'arrêt de 2023 sur la dette (17), ni les livres retirés (33)) ; « À la une »
    (`une={'us': 32, 'uk': 18}`, `une_code='us'`).
    **Fiche 33 « La guerre culturelle » en ligne** (10 décembre 2026, Premium, module `fiches/guerreculturelle.py`, images
    `etats-unis/images/culture-*.webp`, socle graffité de la statue de Lee à Richmond (8 septembre 2021) en héros ; valeurs plutôt
    qu'argent (Buchanan 1992), récit national (projet 1619, commission 1776), le mot « woke » et le Stop WOKE Act, livres retirés
    des écoles et « droits des parents », Bud Light et recul de la « DEI », musées du Smithsonian ; rien sur la polarisation
    partisane (15), les monuments confédérés (02), les droits trans (25), Harvard (32) ni la liberté d'expression (34)) ;
    « À la une » (`une={'us': 33, 'uk': 18}`, `une_code='us'`).
    **Fiche 34 « La liberté d'expression » en ligne** (10 décembre 2026, Premium, module `fiches/liberteexpression.py`, images
    `etats-unis/images/parole-*.webp`, « Freedom of Speech » de Norman Rockwell en héros ; arrêt Brandenburg et discours de haine,
    Pentagon Papers et censure préalable, drapeau brûlé (Texas v. Johnson), suspension de Jimmy Kimmel et pression du pouvoir,
    campus et affaire Khalil ; rien sur Citizens United (13), le sondage sur le premier amendement (07), Harvard (32) ni les
    livres retirés (33), et les réseaux sociaux, fausses informations et médias restent aux fiches 39 à 41) ; « À la une »
    (`une={'us': 34, 'uk': 19}`, `une_code='us'`).
    **Fiche 35 « Le capitalisme et Wall Street » en ligne** (10 décembre 2026, Premium, module `fiches/wallstreet.py`, images
    `etats-unis/images/wall-*.webp`, façade de la Bourse de New York couverte d'un drapeau (2012) en héros ; première fiche du thème
    « Économie, numérique, climat » : accord de Buttonwood et financement par les marchés, doctrine Friedman et primauté de
    l'actionnaire, 401(k) et retraite en Bourse, plan de sauvetage de 2008, Occupy Wall Street ; rien sur la crise de 1929 (04), la
    date du 15 septembre 2008 (17), la part du patrimoine (18), les droits de douane (36), la dette (37) ni les GAFAM (38)) ;
    « À la une » (`une={'us': 35, 'uk': 19}`, `une_code='us'`).
    **Fiche 36 « Les droits de douane » en ligne** (11 décembre 2026, Premium, module `fiches/douane.py`, images
    `etats-unis/images/douane-*.webp`, grues du port de Long Beach (2009) en héros ; recette fondatrice de l'État et rapport de
    Hamilton, loi Smoot-Hawley, GATT et libre-échange d'après 1945, entrée de la Chine dans l'OMC et choc chinois, « jour de la
    libération » et droits-sanctions (Brésil, Inde), qui paie la taxe ; rien sur l'IEEPA ni l'arrêt du 20 février 2026 (07, 09),
    la délégation du Congrès (10), le lobbying (13), l'ALENA (20) ni les droits liés au fentanyl (28)) ; « À la une »
    (`une={'us': 36, 'uk': 19}`, `une_code='us'`).
    **Fiche 37 « La dette publique » en ligne** (11 décembre 2026, Premium, module `fiches/dette.py`, images
    `etats-unis/images/dette-*.webp`, bâtiment du Trésor à Washington (2023) en héros ; dette fondatrice de Hamilton (reprise des
    dettes des États, 1790), guerres et record de 106 % du PIB en 1946, déficits des deux partis depuis les derniers excédents,
    plafond de la dette et perte du AAA en 2011, intérêts qui dépassent la défense ; citation de Hamilton à Robert Morris (1781) ;
    rien sur les shutdowns (10), le portrait de Hamilton et les recettes de douane (36), le sauvetage de 2008 (35) ni la loi du
    4 juillet 2025 (18, 29) ; le compteur de la dette, très panoramique, est posé sur un fond flou de la même photo) ; « À la une »
    (`une={'us': 37, 'uk': 20}`, `une_code='us'`).
    **Fiche 38 « Les géants du numérique (GAFAM) » en ligne** (11 décembre 2026, Premium, module `fiches/gafam.py`, images
    `etats-unis/images/gafam-*.webp`, panneau Google à l'entrée du Googleplex (Mountain View, 2014) en héros ; écosystème de la
    Silicon Valley (garage HP, Pentagone, capital-risque), effets de réseau et rachats (Instagram, WhatsApp), publicité ciblée et
    données personnelles, retour de l'antitrust (Google jugé en monopole en 2024, sans démantèlement), géants du numérique et
    puissance américaine face à l'Europe ; rien sur les réseaux sociaux (39), les fausses informations (40), les médias (41),
    l'IA (42), Musk donateur (13) ni l'amende de Meta au Nouveau-Mexique (carte de la fiche 08)) ; « À la une »
    (`une={'us': 38, 'uk': 20}`, `une_code='us'`).
    **Fiche 39 « Les réseaux sociaux » en ligne** (11 décembre 2026, Premium, module `fiches/reseaux.py`, images
    `etats-unis/images/reseaux-*.webp`, iPhone ouvert sur ses applications (2022) en héros ; section 230 (1996), économie de
    l'attention et algorithmes, Trump banni de Twitter (2021), loi contre TikTok (2024) et vente aux investisseurs américains,
    procès de l'addiction des jeunes (Los Angeles, 2026), citation de Frances Haugen ; rien sur la désinformation (40), les
    médias (41), l'IA (42), le modèle publicitaire ni les rachats d'Instagram et de WhatsApp (38), le premier amendement (34) ni
    le 6 janvier 2021 (12)) ; « À la une » (`une={'us': 39, 'uk': 20}`, `une_code='us'`).
    **Fiche 40 « Les fausses informations » en ligne** (11 décembre 2026, Premium, module `fiches/fausses.py`, images
    `etats-unis/images/fausses-*.webp`, pancarte « Trump is fake news » de la Marche pour la vérité (San Francisco, 2017) en héros ;
    presse jaune et explosion du Maine, arrêt Alvarez (le mensonge protégé, seule la diffamation punie), usine à trolls russe de 2016,
    rumeurs sur les vaccins et site des CDC, fin de la vérification des faits chez Meta et fermeture du bureau contre la
    désinformation étrangère ; carte d'article = le centre britannique contre la désinformation ; rien sur la section 230 ni Trump
    banni de Twitter (39), Brandenburg ni Kimmel (34), le 6 janvier 2021 (12), les médias ni Fox News (41), l'IA (42) ni les
    5 182 cas de rougeole (carte de la fiche 27)) ; « À la une » (`une={'us': 40, 'uk': 21}`, `une_code='us'`).
    **Fiche 41 « Les médias et la polarisation » en ligne** (11 décembre 2026, Premium, module `fiches/medias.py`, images
    `etats-unis/images/medias-*.webp`, kiosque à journaux de Grand Central (2011) en héros, citation de Jefferson (1787) ;
    l'époque des trois grandes chaînes et de Cronkite, fin de la doctrine d'équité et talk radio, Fox News, accord Fox-Dominion,
    fin des fonds publics pour NPR et PBS ; confiance (Gallup), audiences du câble, déserts d'information ; carte d'article = la
    fin du Late Show ; rien sur la liberté de la presse, RSF, Kimmel ni l'interdiction de CNN (34), les réseaux sociaux (39), les
    fausses informations, Giuliani ni Alex Jones (40)) ; « À la une » (`une={'us': 41, 'uk': 21}`, `une_code='us'`).
    **Fiche 42 « L'intelligence artificielle » en ligne** (11 décembre 2026, Premium, module `fiches/ia.py`, images
    `etats-unis/images/ia-*.webp`, Sam Altman sur la scène de TED (Vancouver, 11 avril 2025) en héros, citation de J. D. Vance au
    sommet de Paris (11 février 2025) ; course menée par les entreprises privées (ChatGPT), lois des États faute de loi fédérale
    (Colorado), puces et Chine (choc DeepSeek), moins d'embauches de débutants, grève des scénaristes et droit d'auteur ; carte
    d'article = Jensen Huang devant le Sénat ; rien sur la Silicon Valley, les rachats ni la taxe sur les centres de données (38),
    les algorithmes des réseaux sociaux (39), les fausses informations (40), les droits de douane (36), l'énergie (44) ni la Chine
    en général (46)) ; « À la une » (`une={'us': 42, 'uk': 21}`, `une_code='us'`).
    **Fiche 43 « Le climat et la politique » en ligne** (11 décembre 2026, Premium, module `fiches/climat.py`, images
    `etats-unis/images/climat-*.webp`, Marche du peuple pour le climat (New York, 21 septembre 2014) en héros, citation de Trump à
    l'ONU (23 septembre 2025) ; consensus de 1970 (Nixon, EPA, Clean Air Act), traités refusés par le Sénat et accord de Paris quitté
    deux fois, Massachusetts v. EPA et constat de danger abrogé en 2026, climat devenu marqueur partisan (Al Gore), subventions de l'IRA
    plutôt que taxe carbone ; carte d'article = « Trump enterre le climat » ; rien sur la production d'énergie (44), la Cour suprême en
    général (11) ni les fausses informations (40)) ; « À la une » (`une={'us': 43, 'uk': 22}`, `une_code='us'`).
    **Fiche 44 « L'énergie » en ligne** (11 décembre 2026, Premium, module `fiches/energie.py`, images
    `etats-unis/images/energie-*.webp`, chevalet de pompage du bassin permien (Monahans, 4 mars 2026) en héros, citation de
    George W. Bush (« America is addicted to oil », 31 janvier 2006) ; dernière fiche du thème « Économie, numérique, climat » :
    énergie bon marché et mode de vie (puits de Drake, 1859), choc de 1973 et indépendance énergétique, révolution du schiste et
    exportations (2019), renouvelables portées par le marché (Texas, parcs éoliens en mer), retour de la demande d'électricité
    (Three Mile Island et Microsoft) ; carte d'article = la Fed face à l'énergie chère ; rien sur l'accord de Paris, l'EPA ni l'IRA
    (43), les centres de données en eux-mêmes (42) ni Standard Oil (38)) ; « À la une » (`une={'us': 44, 'uk': 23}`,
    `une_code='us'`).
    **Fiche 45 « La politique étrangère » en ligne** (11 décembre 2026, Premium, module `fiches/politique.py`, images
    `etats-unis/images/monde-*.webp`, soldats américains du bataillon de l'OTAN en Pologne (2020) en héros, citation du Message
    d'adieu de Washington (1796) ; première fiche du thème « Le monde » : repli ou engagement (Pearl Harbor), garantie de l'OTAN
    (5 % en 2035), gendarme du monde (Tempête du désert), Amérique latine (Monroe, capture de Maduro), « America First » et
    l'Ukraine ; le Moyen-Orient en dates (Camp David, accords d'Abraham, Charm el-Cheikh) ; carte d'article = Hegseth à Caracas
    (édition hispanophone) ; rien sur la guerre froide (05), le 11 septembre et l'Irak (06), les pouvoirs de guerre (09), le Tonkin
    ni Versailles (10), la guerre en Iran (fiche d'actualité), la Chine (46) ni le soft power (47) ; photo de Maduro capturé, yeux
    bandés, écartée) ; « À la une » (`une={'us': 45, 'uk': 24}`, `une_code='us'`).
    **Fiche 46 « Les relations avec la Chine » en ligne** (11 décembre 2026, Premium, module `fiches/chine.py`, images
    `etats-unis/images/chine-*.webp`, Nixon devant la Grande Muraille (Badaling, 24 février 1972) en héros, citation de Nixon
    (« Asia After Viet Nam », Foreign Affairs, octobre 1967) ; deuxième fiche du thème « Le monde » : rapprochement de 1972 contre
    l'URSS, pari de l'engagement (Deng à la Maison-Blanche, 1979), Taïwan et l'ambiguïté stratégique (Pelosi à Taipei, 2022),
    consensus des deux partis contre Pékin (ballon abattu, 2023), rivalité gérée (trêve de Busan, sommets de 2026, piège de
    Thucydide) ; carte d'article = la visite d'État de Trump à Pékin (mai 2026) ; rien sur l'OMC, le choc chinois ni la guerre
    commerciale de 2018 (36), les puces et DeepSeek (42), les ogives chinoises (05), les dépenses militaires (45) ni le soft power
    (47) ; photo de la poignée de main Nixon-Mao écartée, attribuée à AP) ; « À la une » (`une={'us': 46, 'uk': 24}`,
    `une_code='us'`).
    **Fiche 47 « Le soft power » en ligne** (11 décembre 2026, Premium, module `fiches/softpower.py`, images
    `etats-unis/images/soft-*.webp`, Times Square la nuit (2019) en héros, citation de Joseph Nye (Soft Power, 2004) ; dernière
    fiche du thème « Le monde » et de la liste des États-Unis (47 fiches faites) : le concept de Nye et le smart power, culture de
    masse et « Tchernobyl culturel » d'Euro Disney (1992), ambassadeurs du jazz de la guerre froide (1956), loi Fulbright (1946),
    démantèlement de l'USAID et de la Voix de l'Amérique (2025) ; chiffres : classement du soft power 2026, image des États-Unis en
    France (Pew), part des films américains en France (CNC), programmes de l'USAID supprimés ; carte d'article = GTA VI (édition
    mondiale) ; rien sur le plan Marshall (05), les GAFAM (38), Open Doors (32, 46), le rêve américain (17) ni la Chine en général
    (46)) ; « À la une » (`une={'us': 47, 'uk': 24}`, `une_code='us'`).
  - **Épreuves du concours (anglais, 6 décembre 2026)** : le sujet « 25 years after 9/11 » (résumé analytique comparatif, essai, thème, 5 documents
    TIME / Guardian / Le Monde / 2 dessins de cagle.com), fourni par le propriétaire et remis au propre, est **dans la fiche « 25 ans après le
    11-Septembre »** (carte « Teste-toi sur un sujet de concours » avant « Pour aller plus loin », maquette V1 validée, EN et FR) : PDF en libre accès
    `deuxieme_annee/langues/anglais/concours/sujet-25-ans-apres-le-11-septembre.pdf`, source `outils/concours/sujet-25-ans-11-septembre.html`, PDF avec
    `python3 outils/concours/generer.py <source> <pdf>`. **Pas de rubrique concours dans la civilisation** (la section d'index posée d'abord a été retirée à
    la demande du propriétaire) : l'espace Concours viendra plus tard dans `concours.html`, maquettes déjà faites sur la toile (`Concours1` à `Concours3` :
    présentations, page des épreuves, écran « faire le sujet en ligne » avec compteur de mots et minuteur). **Format ELVi**, pas « BCE » (correction du
    propriétaire, 6 décembre 2026, sur la carte de la fiche et dans le PDF) ; **pas de version « faire le sujet en ligne »** sur le site (page
    `faire-le-sujet-25-ans-11-septembre.html` supprimée à sa demande) : seulement le PDF. Pas de corrigé pour l'instant ; nombres de
    mots LVA / LVB et durée à vérifier sur le sujet avant toute mise en ligne.
  - **Mise en ligne de la civilisation anglophone (5 décembre 2026)** : l'index (`deuxieme_annee/langues/anglais/index.html`) et la page de
    chaque pays (`etats-unis/`, `royaume-uni/`, `canada/`, `australie/`, `irlande/` + `index.html`) sont générés par
    `python3 outils/civi-express/pages.py` (données `donnees.json` : titres, descriptions écrites de mémoire et **non vérifiées**, groupes,
    drapeaux ; `IMAGES` : photos du site par fiche, dégradé du pays + numéro quand il n'y en a pas ; feuille `deuxieme_annee/langues/commun/civilisation-express.css`,
    téléphone sous 760 px). Ne pas modifier ces pages à la main : changer le script. **Aucune fiche n'est écrite** : chaque carte mène à
    `<pays>/<titre-slugifié>.html` (ou `sujets/<slug>.html`), donc à la 404, jusqu'à ce que la fiche existe (ajouter alors son nom à `FAITES` si on
    veut un traitement spécial, et poser la gratuité dans `auth.js` : l'ancienne règle `civi-xx-1.html` ne vise plus rien). Les anciens chapitres
    sont supprimés (choix du propriétaire) ; les cartes « Réviser le cours » des articles qui y menaient ont été retirées. La « civi du jour »
    est **abandonnée**. À faire : descriptions des cartes à vérifier, Australie « Société et identité » à trancher, espagnol et allemand plus tard.

### Espace flashcards

Une application de flashcards à la racine : `flashcards/index.html` (`flashcards.js`, `flashcards.css`),
ouverte par « Mes flashcards » dans le menu du compte (`auth.js`, avec la pastille des cartes à réviser
du jour). L'ancienne adresse `premiere_annee/langues/flashcards/index.html` renvoie vers elle (ancre gardée).

- **Refonte du 22 décembre 2026** (maquettes N2 « Le paquet du moment » et P1 / P6 « L'intérieur d'un paquet » validées par le propriétaire, toile
  https://claude.ai/artifact/MF333ZA1Zfh7gDTAHCZq7X ; ne pas rajouter d'options : l'ancien espace était jugé incompréhensible). Fond noir, or
  `#e2b866`, **paquets dessinés comme de vrais paquets de cartes** (carte crème `#f3f1e6` posée sur ses tranches, plus épais quand il y a plus
  à réviser), feuille `flashcards/flashcards-2.css`. **Accueil** : le paquet à réviser en premier en grand (le plus en retard), quatre autres à
  droite, les suivants dessous, des suggestions à ajouter tant qu'il y en a moins de cinq ; en bas la semaine, **« Celle que tu oublies le plus »** (à la
  place du thème du jour d'anglais, retiré : l'accueil sert à toutes les matières), « Mon rythme » (20, 30 ou 40 nouvelles cartes par jour
  **dans chaque paquet**). Chaque paquet se révise à part, jamais de séance qui mélange plusieurs paquets. **Page d'un paquet** : « Les petits
  paquets », un par partie de chapitre, par texte du jour ou par thème, avec sa photo (champ `img` de la partie, choisi par `images_parties` de
  `outils/flashcards.py` : une photo mal choisie s'ajoute à `IMAGES_ECARTEES`). **L'élève ouvre un petit paquet quand il l'a travaillé ; fermé, il ne donne aucune
  carte.** Chapitres : `D.prefs.ouvertes[<paquet>]`, tout est fermé au départ (sans ce réglage, sont ouvertes les parties où l'élève a déjà vu une
  carte) ; langues : `D.prefs.jours`, un nouveau texte n'entre jamais tout seul (paquet ajouté depuis la bibliothèque : seulement le texte le plus
  récent) ; thèmes : `D.prefs.exclues`. **Séries de 10 cartes** (`SERIE`), puis « Encore 10 cartes » ou « M'arrêter là ». **La carte de la séance et la
  liste des cartes gardent leur format d'avant** (demande du propriétaire). « Écrire une carte » dans un paquet prêt à l'emploi : paquet perso
  `ecrites-<paquet>`, montré, compté et révisé avec lui (`groupe`, `parentDe`).
- **Langues : un seul paquet par langue.** Les cartes gardées après un thème (paquet perso `theme-<langue>`, rempli par `theme.js`, avec
  `f` = ce que l'élève avait écrit, `ty` = type de faute, `th` = date du thème) sont montrées et révisées avec le paquet de la langue
  (section « Mes thèmes », un petit paquet par thème), jamais comme un paquet à part
  (`#paquet/theme-<langue>` renvoie vers `#paquet/<langue>`) ; au verso d'une faute, « Tu avais écrit ~~…~~ ».
- **Les cartes qui reviennent** : trois réponses, chacune dit ce qui va se passer. « Je ne savais pas » : la carte revient
  dans la même séance, 4 cartes plus loin, jusqu'à ce qu'elle soit sue. « J'ai hésité » : elle revient demain. « Je
  savais » : son délai s'allonge (3 jours pour une carte sue du premier coup, puis 7, 16, 37…, 365 au plus). « Acquise » =
  délai de 7 jours ou plus. Les cartes en retard passent en premier. Nouvelles cartes (`ordreNouvelles`) : d'abord celles
  des parties déjà commencées, pour les finir (langues : du jour le plus ancien au plus récent), puis les parties neuves dans
  l'ordre du paquet (langues : le jour le plus récent d'abord ; chapitres : partie I d'abord). Plus de délais en minutes ni de quatrième bouton.
  Retirés à la refonte : couleurs des paquets, copie dans un paquet perso, bouton « ignorer », export Anki, sens inversé,
  réponse tapée. Données dans `localStorage` `ecg-flashcards:v1:<e-mail>` (même format qu'avant : la progression des
  élèves est gardée ; `auth.js` y lit la pastille du menu).
- **Synchronisée entre appareils** (novembre 2026) : `flashcards/synchro.js` (`ECGFlashSync`) garde la copie du navigateur
  et une ligne par élève dans la table Supabase `flashcards` (`supabase/flashcards-synchro.sql`, déjà appliqué, RLS : chacun
  sa ligne). Fusion clé par clé (`mes/`, `srs/`, `perso/`, `prefs`…) avec l'heure de chaque modification (`D.tps`) : la plus
  récente gagne, une suppression compte comme une modification ; synchronisation à l'ouverture, au retour sur l'onglet et
  3 s après un changement. Toute écriture de ces données passe par `ECGFlashSync.enregistrer(D)` (jamais
  `localStorage.setItem` direct, sinon le changement n'est pas daté et se perd à la fusion).
  **Progression des langues remise à zéro pour tous le 22 décembre 2026** (choix du propriétaire, anciens mots supprimés) : `RAZ` et
  `remettreAZero` de `synchro.js` effacent, au passage de chaque élève, les cartes d'anglais, d'espagnol et d'allemand notées avant cette
  heure (navigateur et compte), rien d'autre. Ne pas les retirer : un appareil resté longtemps fermé ramènerait l'ancienne progression.
  **« N à revoir » : un seul calcul pour tout le site** (22 décembre 2026) : `ECGFlashSync.compte` (`calculer` de `synchro.js`, même règle que
  `stats` de `flashcards.js` : cartes qui existent encore, parties cochées, thèmes comptés avec leur langue), lu par la pastille du menu,
  `cours-ecg.html` et les espaces de langues, et annoncé par l'événement `ecg:flashcards`. Il lit `donnees/cartes.json`, écrit par
  `outils/flashcards.py`. Ne jamais recompter `D.srs` ailleurs.
- **Pages du jour de langues** : sous les listes de vocabulaire, le cadre `.fc-ajout` (`quotidien.js`, `quotidien.css`) **coche
  ce jour** dans le paquet de la langue (et ajoute le paquet à « Mes paquets » s'il n'y est pas) : bouton « Ajouter ce jour à
  mes flashcards », puis « Jour N ajouté à vos flashcards » et « Réviser mes flashcards → ».
- **Bibliothèque** : générée par `python3 outils/flashcards.py` dans `flashcards/donnees/` (`catalogue.js`
  + un fichier par paquet, chargé à la demande ; ne jamais les modifier à la main). Il lit le vocabulaire
  des pages du jour de langues (un paquet par langue, une partie par jour ; **chaque jour garde sa liste complète**,
  et un mot présent dans plusieurs jours y a **la même carte** (même identifiant `i`, une seule progression) : l'espace ne le
  compte et ne le montre qu'une fois (`uniques` dans `flashcards.js`). Même mot = même mot étranger aux parenthèses près
  (« der Landtag (-e) » = « der Landtag », mais « while + V-ing » ≠ « while »), ou carte qui affiche la même question en français ;
  ses réponses sont regroupées, « erstmals · zum ersten Mal », sans enchaînement d'un sens à l'autre) et le tableau `const DECK`
  (+ `const PARTS`) de toute page de `premiere_annee/`, `deuxieme_annee/` et `humanite/` (cartes
  « prêtes à l'emploi » des chapitres d'HGG et du cours d'Humanité). Un chapitre d'ESH, de maths ou de
  philo qui reçoit un `DECK` (même format : `[partie, rubrique, question, réponse]`) entre seul dans la
  bibliothèque ; ces matières y sont affichées « Bientôt » tant qu'elles n'en ont pas. Les cartes perso
  créées dans un chapitre (« + Ma carte ») rejoignent le paquet du chapitre.
- `donnees/catalogue.js` est chargé avec `?v=<minute>` ; les fichiers de paquet avec l'empreinte de
  leur contenu (`?v=<v du catalogue>`), qui change à chaque modification (voir la section 2).

### Thème du jour (flashcards, anglais)

Un thème journalistique à traduire chaque jour, corrigé et noté sur 20 automatiquement, **sans IA ni coût** (choix du
propriétaire, novembre 2026, maquette validée) : `flashcards/theme.html` (`theme.js`, `themes-2.css`), moteur de correction
`flashcards/theme-correcteur.js`, données `flashcards/themes/liste.js` (une entrée par thème, **en tête**, avec le même titre,
les identifiants des cartes employées et le nombre de mots nouveaux) et `flashcards/themes/anglais/<AAAA-MM-JJ>.js` (copier le
dernier). Plus de carte « Thème du jour » sur l'accueil des flashcards (22 décembre 2026). Demande type : « Fais le
thème avec ces phrases : … » ; la routine de minuit n'en fait plus.
- **Nouvelle formule (décembre 2026, maquettes « Mes thèmes · version retenue » et « Thème du jour · version retenue » validées
  par le propriétaire, toile https://claude.ai/artifact/74z6V4LjEws17wTxYZ7aP8)** : feuille `flashcards/themes-2.css` pour les deux
  pages (`theme.css` supprimée). **Tous les anciens thèmes ont été supprimés le
  13 décembre 2026** à la demande du propriétaire : seul reste celui d'Albanese (`2026-11-29.js`), raccourci, qui sert de modèle.
- **Espace commun et espaces par langue (13 décembre 2026, planche « ThemesHub » de la toile https://claude.ai/artifact/KoXFVbo3TmnDQMoUSmxhSj)** :
  **chaque langue a ses propres thèmes** (choix du propriétaire : pas un texte commun traduit dans trois langues),
  `flashcards/themes/<langue>/<date>.js` et `ECG_THEMES[<langue>]` dans `liste.js`. `flashcards/themes.html` **sans ancre** = espace
  commun « Mes thèmes de langues » (une colonne par langue choisie : thème du jour, moyenne, fautes les plus fréquentes ; « Ma semaine
  de thèmes », « En tout », « Tous les thèmes » avec filtre par langue, calendrier à un point par langue) ; `themes.html#<langue>` =
  l'espace d'une langue décrit ci-dessous, à sa couleur, avec « ← Mes thèmes de langues ». Lien depuis un espace de langue :
  toujours `themes.html#<langue>`. Les thèmes d'espagnol et d'allemand n'existent pas encore : il faut les phrases du propriétaire,
  et `theme-correcteur.js` (équivalences, nombres en lettres) est fait pour l'anglais : l'adapter au premier thème d'une autre langue.
- **Espace « Mes thèmes d'anglais »** (`flashcards/themes.html#anglais`, `themes-espace.js`) : en-tête avec les onglets « Le texte du jour ·
  Mes thèmes · Mes flashcards » ; le thème du jour (sa première phrase, mots de cartes en vert, mots et expressions difficiles en pointillés (une aide, pas des « mots nouveaux » : choix du propriétaire), source,
  choix du nombre de phrases, « Faire le thème » ou « Voir ma correction ») et « Ma moyenne » (courbe des 8 derniers thèmes, pastilles
  vertes à partir de 15, bleues de 12 à 15, orange en dessous, thèmes faits, meilleure note) ; « Ce que je rate le plus » (une ligne
  par type de faute, à sa couleur, avec le dernier exemple, et la leçon à travailler en premier) et la carte bleue « Gardés dans mes
  flashcards » ; « Tous les thèmes » (recherche, les 5 derniers par mois, « Voir les N thèmes précédents ») et le calendrier à droite
  (mêmes couleurs, encadré jaune = à faire). Pas de « Mes dernières fautes » (refusé : « ça prend de l'espace pour rien »).
  Entrées : carte « Le thème du jour » sous « Le texte du jour » dans `premiere_annee/langues/anglais/quotidien/index.html`
  (`#theme-jour`, `.theme-jour` de `quotidien.css`) et carte « Le thème du jour » (`#ci-theme`) dans l'index de chaque langue, toutes
  deux remplies par un petit script qui lit `liste.js` : **rien à mettre à jour à la main** chaque jour.
- **Page du thème** (`theme.html`, `theme.js`) : en-tête avec la **photo de l'article** à droite (champ `image` du thème :
  `{ src (depuis la racine du site), alt, legende, credit }`, photo d'un article du site quand il y en a une, sinon demander au
  propriétaire), puis « Pendant le thème » : choix du nombre de phrases, le texte sur une feuille claire, une carte par phrase
  (la phrase et ses mots nouveaux à gauche, « Ta traduction » à droite, coche verte quand elle est écrite). **Le corrigé est une
  copie annotée** : note entourée de rouge, légende des types de faute présents (nombre et points perdus), chaque faute
  **soulignée en vagues à la couleur de son type** et numérotée, et dans la marge, au même numéro : type, points, la forme de
  l'élève barrée → la bonne, la règle, « Pourquoi ? » à déplier (pourquoi, exemple), la leçon. Couleurs (refaites le 22 décembre 2026, toutes différentes et de teintes éloignées, variables de `.t2` dans `themes-2.css`) :
  passage faux rouge `#ff4f4f`, grammaire orange `#ff9a2e`, ponctuation jaune `#ffe14d`, contresens citron `#c3e34b`, barbarisme cyan `#22d3ee`,
  oubli bleu `#5b8cff`, gallicisme violet `#a78bfa`, faux-sens rose `#ff6ec7`, orthographe gris `#9aa3b2` ; le vert reste aux cartes bien remployées.
  « La proposition » se déplie sous chaque phrase. **« Et maintenant ? »** : à gauche « Les mots utiles du texte » (aides et
  cartes, « ✓ dans tes cartes » pour celles que l'élève connaît déjà), à droite « Les mots où tu t'es trompé » : **seulement le
  vocabulaire** (faux-sens, contresens, gallicismes, barbarismes, chacun à sa couleur), jamais la grammaire ni la conjugaison
  (choix du propriétaire, décembre 2026 : elles restent expliquées dans la copie) ; l'élève coche ce qu'il garde.
- **Difficulté sur 5 étoiles** (demande du propriétaire, 19 décembre 2026, pour remplir le vide sous la source) : champ `difficulte`
  `{ note: 1 à 5 }`, affiché sous la source dans l'en-tête de `theme.html` (`blocDifficulte` de `theme.js`, CSS `.t2-diff` de
  `themes-2.css`) : étoiles jaunes et niveau (Facile, Abordable, Moyen, Difficile, Très difficile), **sans phrase d'explication**
  (jugée inutile par le propriétaire). À mettre dans **chaque** nouveau thème.
- **Ponctuation : une faute à part** (demande du propriétaire, 20 décembre 2026), type `ponctuation` (jaune), 0,25 point par règle
  enfreinte dans la phrase. `ponctuation()` de `theme-correcteur.js` la lit sur le texte tapé, avant la mise en forme : milliers avec
  un point ou une espace (33.000, 33 000 → 33,000), virgule décimale (2,5 → 2.5), espace avant ; : ! ?, espace avant %, guillemets
  « ». Les symboles de devise valent le mot : $33,000 = 33,000 dollars (€ euros, £ pounds). Pour un thème littéraire (dialogue…),
  une faute de ponctuation propre à une phrase s'écrit dans ses `fautes` avec `type: "ponctuation"` et `brut: true` (motifs lus sur
  le texte tel quel, sans tenir compte des majuscules). Règles écrites pour l'anglais : les adapter au premier thème d'une autre langue.
- **Chaque phrase tient sur 1 à 3 lignes** (200 caractères au plus, contrôlé par `outils/theme-controle.py`) : une phrase plus
  longue est raccourcie ou coupée en deux (phrase 1 d'Albanese, 301 caractères, coupée en deux le 13 décembre 2026, et la plus
  courte retirée pour rester à 5).
- **Les phrases viennent du propriétaire** (choix du 28 novembre 2026 : plus de thème tiré des articles du site) : il pioche
  des phrases dans des journaux et les envoie. **Les garder telles qu'il les donne** (sans les réécrire, sauf faute de frappe
  évidente, signalée dans la réponse, ou phrase de plus de 3 lignes, à couper en le disant), dans son ordre ; journal et date de chaque phrase cités en tête du fichier quand il
  les donne. Titre de presse en français, sur 2 lignes, écrit d'après le sujet des phrases. Phrases venant de journaux
  différents : le titre annonce le thème commun, ou « Revue de presse » s'il n'y en a pas. **Toujours 5 phrases** : s'il en
  envoie moins, le lui dire avant de faire le thème ; s'il en envoie plus, prendre les 5 premières et le dire. Une phrase
  qui contient une citation de plusieurs phrases (« Adieu, pour l'instant. Je reviendrai… », a-t-elle écrit) compte pour une.
  Date du fichier = premier jour libre à partir d'aujourd'hui (un seul thème par date ; un thème daté du lendemain apparaît
  aux élèves ce jour-là, `x.date <= aujourdhui()`). Champ `source` (`{ media, titre, date, url }` : le titre exact de l'article et son
  adresse, donnés par le propriétaire) : la page dit « 5 phrases à traduire en anglais, tirées de la presse » au lieu de
  « écrites avec les mots de tes flashcards », et affiche sous l'introduction et sous le titre du corrigé « Source : Le Monde,
  « titre de l'article » (lien cliquable, nouvel onglet), date » (`ligneSource` de `theme.js`). Titre : celui
  que donne le propriétaire, raccourci s'il dépasse 2 lignes à 1280 px (le dire). Faits : ceux des phrases, sans rien ajouter.
  Modèle : `2026-11-29.js` (Le Monde, Francesca Albanese), produit par un script Python qui écrit le fichier.
- **5 phrases de 4 points** (total 20). On ne réécrit pas les phrases pour y placer des mots : on repère celles des
  cartes du paquet d'anglais qui y figurent déjà (de préférence des 5 derniers jours ; autant qu'il y en a, aucune si aucune) (`flashcards/donnees/anglais.js`, champ `i` = identifiant ;
  `cartes` de la phrase, repérés `((…))` dans `fr`, chacune avec un motif `re` qui la retrouve dans la traduction) ; les fautes
  prévues renvoient à la grammaire des leçons de 1re année (present perfect et since, prétérit, hypothèse, génitif, articles,
  relatives, gérondif…) ; et **6 à 8 mots nouveaux** (`aides`, repérés `[[…]]`). La page s'adapte à chaque élève : carte déjà vue = souligné
  vert, sans aide ; sinon traduction cachée « Voir en anglais ».
- **Chaque phrase est découpée en morceaux** (`morceaux` : `fr`, `en`, `pts`, `pourquoi`) : courts, pour qu'une tournure imprévue ne fasse
  perdre qu'un passage. `ok` = **toutes les bonnes tournures** : un passage qui ne correspond à aucune est **compté faux**
  (0 point, traduction attendue affichée ; plus de « Pas reconnu » ni de « Compter comme juste », choix du propriétaire,
  novembre 2026 : « t'es censé avoir tout bien mis ») : synonymes, autres constructions, ordre des mots, voix active ou passive, present perfect et prétérit quand les deux
  sont justes. Motifs = expressions régulières sur le texte mis en forme : minuscules, sans accents ni ponctuation ni tiret,
  nombres en chiffres (« twenty » = 20, « 25% » = « 25 percent »), formes contractées développées, orthographe américaine
  (`EQUIV`, `-ise` → `-ize`). Une liste commune d'équivalences s'enrichit dans `theme-correcteur.js`.
  `pourquoi` (obligatoire, contrôlé) : 1 à 3 phrases qui expliquent **pourquoi la traduction attendue est la bonne** (mot clé, temps et sa raison, construction, faux ami évité), affichées sous « Pourquoi cette traduction. » quand le passage de l'élève n'est pas reconnu, après « Mot en trop : … » s'il y en a un (`motEnTrop`). **Plus de liste « Absents de ta traduction »** (retirée à la demande du propriétaire, 21 décembre 2026) : le passage faux est **souligné en rouge dans la copie** à l'endroit où il devrait être (`zonePassage`, entre les passages voisins reconnus ; deux passages faux voisins partagent un soulignement et deux numéros), les mots de l'élève absents de toutes les tournures acceptées y sont **entourés** et le mot en trop entouré et barré, et le **mot oublié** (un ou deux mots dont l'ajout rend le passage juste, `oublis` du correcteur) est écrit en rouge au-dessus de la ligne, avec un signe d'insertion, à l'endroit où il manque (demande du propriétaire, 22 décembre 2026 ; la marge dit « Mot oublié : … ») (`surligner` de `theme.js`, `.entoure` et `.trop` de `themes-2.css`). Ne citer que des tournures acceptées par `ok`. Les identifiants de cartes changent quand `outils/flashcards.py` regroupe un mot de plusieurs jours : `theme-controle.py` le signale (« carte inconnue »), reprendre le nouvel `i` dans le thème et dans `liste.js`.
- **Fautes prévues** (`fautes`, 2 au moins par phrase) : les erreurs typiques d'un francophone sur ce passage (temps, since/for,
  faux amis, calques, articles, prépositions, place des mots), avec `re`, `type` (grammaire, faux-sens, contresens, gallicisme,
  barbarisme, oubli), `pts`, `faux`, `juste`, **`pourquoi` (ce que la phrase de l'élève fait comprendre à un anglophone, pourquoi
  c'est faux), `regle` (la règle générale), `ex` + `exfr`** (le propriétaire veut des explications vraiment claires et
  explicatives), `lecon` quand une leçon traite le point (section vérifiée), `carte` (la carte « À revoir » proposée) et `test`
  (une traduction qui contient la faute). Les fautes passent avant les bonnes tournures : leur motif ne doit **jamais** toucher
  une traduction juste.
  **Une faute = une seule erreur** (demande du propriétaire, novembre 2026 : le corrigé expliquait « sonde » à un élève qui n'avait écrit que « the NASA's ») : les motifs d'un même `re` sont des variantes de la même erreur, et `pourquoi` vaut pour chacun ; deux erreurs différentes (mot faux et article, possessif et préposition) = deux fautes, chacune avec son `test`. Le corrigé barre les mots mêmes de l'élève (`motsEleve` de `theme.js`), pas `faux`. Toutes les fautes d'un morceau sont cherchées, mais dès qu'une faute est trouvée le reste du morceau n'est plus comparé aux bonnes tournures : prévoir aussi les fautes de temps du morceau (« is now » pour « est devenue »).
- `proposition`, `autres` (« Aussi juste ») et `tests` (2 traductions justes de plus, tournées autrement) doivent obtenir
  4 / 4 : `python3 outils/theme-controle.py flashcards/themes/anglais/<date>.js` jusqu'à ce que tout soit ✅, puis essayer
  soi-même **au moins six traductions justes par phrase**, tournées autrement (synonymes, ordre, structure, prétérit ou present
  perfect quand les deux vont), avec `corrigerPhrase` sous Node, et ajouter chaque tournure qui manque jusqu'à 4 / 4 partout.
- **L'élève choisit le nombre de phrases** (1 à 5, demande du propriétaire, novembre 2026) : « Combien de phrases
  aujourd'hui ? » en haut du thème, gardé dans `D.prefs.themeNb` (synchronisé) ; il traduit les N premières, les autres restent
  en gris dans le texte ; **la note reste sur 20** (points obtenus / points des phrases choisies × 20), `R.nb` = phrases
  traduites. Les cartes d'accueil disent « N phrases à traduire · environ 3N min ». Chaque thème garde donc 5 phrases, et
  **les premières doivent se suffire à elles-mêmes** (la phrase 1 pose le sujet).
- Côté élève : une seule correction ; réponses et note dans `D.prefs.themes["anglais/<date>"]`
  (synchronisé avec le compte) ; « Et maintenant » : **l'élève coche** les mots nouveaux et les cartes de ses fautes à garder
  (rien n'est ajouté d'office), rangées dans le paquet perso « Mes thèmes d'anglais » (`theme-anglais`, montré et révisé avec le paquet de la langue depuis décembre
  2026), celles des fautes à revoir dès le lendemain.

### L'HGG au quotidien

- **Supprimé le 14 novembre 2026 à la demande du propriétaire** : l'espace `premiere_annee/hgg/quotidien/` (8 fiches,
  index, `fiche.css`, `fiche.js`), ses images de partage, `outils/hgg-quotidien-sujets.json`, le bouton et la carte « La fiche
  du jour » de l'index HGG de 1re année et l'interrupteur « Fiche HGG » de l'ancien planning. Ne plus faire de fiche HGG du
  jour. L'ancien contenu reste dans l'historique git.

### Dossiers de langues (DS)

- **Supprimés le 13 novembre 2026 à la demande du propriétaire** (cours jugé insuffisant) : les 3 thèmes transversaux d'anglais (`ang-ds1` « L'Amérique inabordable », `ang-ds2` « La guerre en Iran », `ang-ds3` « Les JO et la Coupe du monde »), avec leurs images, leur fiche PDF et la section « Fiches par thème » de l'index d'anglais (`#themes`). Liste décidée par le propriétaire le 13 novembre 2026 : 01 L'Amérique inabordable, 02 Les Jeux olympiques & la Coupe du monde, 03 L'intelligence artificielle, 04 Les questions de genre (**plus de « La guerre en Iran »**) ; titres en français. La section `#themes` est revenue dans l'index d'anglais avec 4 lignes `li.a-venir` (« À venir », sans lien). Un thème refait : même adresse `DS/ang-dsN.html`, gabarit « Manuel » (voir « Cours de civilisation »), puis remplacer sa ligne `a-venir` par un lien `civi-card ix-fiche`. L'ancien contenu reste dans l'historique git (PR #884 à #886 pour le DS 01).
- Page type `deuxieme_annee/langues/anglais/DS/ang-dsN.html` : seul le bloc
  `<script id="donnees">` en bas change.
- Garder **la numérotation du propriétaire**, pas celle du cours.
- Réorganiser le cours s'il est long.
- Cartes de synthèse : **3 maximum**, texte court (2 lignes max).
- Acteurs clés : **6 maximum**.
- Ajouter la carte correspondante dans l'index de la langue.

## 5. Newsletters PDF

Une page A4, style journal, au format PDF. Tout se joue dans `newsletter/`.

### Fichiers

| Fichier | Rôle |
|---|---|
| `newsletter/gabarit-newsletter.html` | le gabarit figé : **le `<style>` ne se réécrit jamais** |
| `newsletter/outils/preparer.py` | prépare le JSON de départ de la semaine (une, brèves, images, liens, dates) |
| `newsletter/outils/remplir.py` | remplit le gabarit depuis un JSON de contenu (champs, images, encadré, typo, « Le chiffre » traduit) |
| `newsletter/outils/controle.py` | vérifie toutes les règles de mise en page, avec une ligne ✅/❌ par règle et la correction à faire |
| `newsletter/outils/exemples/` | JSON de numéros réels : `mondiale-…` (mot du numéro), `hispanophone-…-fr/es` (vocabulaire) |
| `newsletter/outils/installer.sh` | installe playwright/pypdf/pillow ; lancé automatiquement au début de chaque session (`.claude/settings.json`) |
| `newsletter/generer-pdf.py` | conversion HTML → PDF, avec contrôle d'une seule page |
| `newsletter/fonts/` | polices Lora et Poppins du gabarit, chargées automatiquement |
| `newsletter/COMMANDES.md` | les demandes type, une par édition |
| `newsletter/build/`, `newsletter/out/` | JSON et HTML de travail, PDF livrés (ignorés par git) |

### Procédure

1. Lire les articles de la période (voir « Sources ») et faire les recherches web.
2. Lancer `python3 newsletter/outils/preparer.py <monde|en|es|de|cg>` (option `--date AAAA-MM-JJ`
   pour une autre semaine) : il choisit la une et les 3 brèves du bas (les 4 articles les plus
   récents de l'édition) et écrit dans `newsletter/build/` un JSON de départ avec images, liens,
   kickers, titres, semaine et période. Tous les champs valant « À RÉDIGER » restent à écrire
   (en s'inspirant de l'exemple qui correspond). Pour une édition de langue, il faut deux JSON :
   `-fr` (créé par le script) et `-<langue>` (traduction, à créer en copiant le `-fr`).
3. `python3 newsletter/outils/remplir.py newsletter/build/<numero>-*.json`
4. `python3 newsletter/outils/controle.py newsletter/build/<numero>-*.html`
   Corriger le texte du JSON selon les ❌, puis relancer 3 et 4 jusqu'à ce que tout soit ✅.
5. `python3 newsletter/generer-pdf.py newsletter/build/<fichier>.html "newsletter/out/<NOM DU PDF>.pdf"`
6. **Regarder la capture PNG** produite à côté du PDF. Traquer les coupures bizarres, une
   ligne qui commence par « ; », une légende fausse, un blanc. Envoyer ensuite le PDF avec
   SendUserFile.
7. Les PDF ne sont **jamais** versionnés ni publiés sur le site. Le propriétaire les range
   dans la page admin « Mes newsletters » (`mes-newsletters.html`, bucket privé Supabase
   `newsletters`).

### Sources du contenu

- Articles : `actualites/<code>/articles/<slug>.html`, avec `<code>` = `en`, `es`, `de`
  ou `monde`. La liste et les dates sont dans `ACTU_DATA`, dans `actualites/<code>/tous-<code>.html`.
  Culture générale : `Culture-Generale/<slug>.html` (C et G majuscules). La liste des
  dossiers et leurs numéros sont dans `CG_DATA`, dans `culture-generale.html` à la racine.
- Images : celle de l'article, dans `actualites/<code>/images/`. Le nom exact est dans l'article :
  `grep -o 'images/[^"]*' <article>` (quelques-unes sont en `.jpg`).
  - `remplir.py` les encode en base64 et les laisse **en couleur**.
  - L'image de une doit être **en paysage**. Si le meilleur article a une photo en
    portrait, en choisir un autre pour la une.
- Liens cliquables : `https://ecg-prepa.fr/actualites/<code>/articles/<slug>.html`
  (culture générale : `https://ecg-prepa.fr/Culture-Generale/<slug>`, sans `.html`).

### Règles de rédaction

- **Une + 3 brèves du bas** : les articles les plus importants de la période.
  - Tag des brèves du bas : le pays (éditions de langue), le pays ou la zone (mondiale),
    ou « Dossier n° 0XX » (culture générale).
- **Colonne de droite** : 3 petites actualités réelles.
  - Les chercher avec WebSearch.
  - Elles doivent être absentes du site (sinon doublon) et jamais postérieures à la date
    du numéro.
  - 3 lignes maximum chacune.
  - Ajouter les sources au pied de page.
- **Le chiffre** : un fait **actuel** lié à la une (cours, indice, bilan du jour).
  - Le vérifier avec WebSearch.
  - Ni une donnée du bandeau de chiffres, ni une donnée déjà citée dans l'article.
- **Encadré bas de colonne** :
  - éditions de langue : vocabulaire d'au moins 12 entrées, aucune sur deux lignes ;
  - mondiale et culture générale : « Le mot du numéro », un mot lié à la une, avec
    étymologie, origine, définition et usage en dissertation.
- **Version étrangère** : tout est traduit, y compris l'étiquette « Le chiffre »
  (`remplir.py` s'en charge d'après `"langue"`). Le vocabulaire reste langue → français.
- **Titres** :
  - titre de une : 2 lignes maximum ;
  - chapeau : 3 lignes maximum ;
  - **les 3 titres du bas : exactement 2 lignes chacun**, pour que les paragraphes
    démarrent à la même ligne.
- **Aucun blanc**, contrôlé par `controle.py` :
  - Bas de la page : `.paper` entre 1100 et 1120 px. À 1123 px, le PDF fait déjà 2 pages.
  - La une : le lien « Lire l'article complet sur le site » tombe tout en bas de la
    2e colonne du texte, à la hauteur de la fin de la 1re. Ajuster la longueur de
    PARA_3 et PARA_4.
  - Colonne de droite : elle descend jusqu'au bas de la une.
    - Vocabulaire : il commence à 12 entrées ; ajouter des entrées courtes, tirées des
      articles du numéro, jusqu'au niveau voulu.
    - « Mot du numéro » : allonger ou raccourcir ses paragraphes.
  - Brèves du bas : chaque texte descend jusqu'à la ligne « pays / Lire → ».

### En cas de débordement

Raccourcir la rédaction, en commençant par la colonne la plus haute (`.col-side` ou
`.col-lead`). **Ne jamais** toucher aux tailles de police, à la hauteur des images ni aux
marges. Le vocabulaire garde au moins 12 entrées.

### Nom des fichiers

`<CODE> - Newsletter <Édition> - Semaine du <jour> <mois> <année>.pdf`
(le jour est celui du lundi de la semaine)

- Germanophone : `FR - Newsletter Germanophone - …` puis `DE - Newsletter Germanophone - …`
- Anglophone : `FR - Newsletter Anglophone - …` puis `EN - Newsletter Anglophone - …`
- Hispanophone : `FR - Newsletter Hispanophone - …` puis `ES - Newsletter Hispanophone - …`
- Mondiale : `MONDE - Newsletter - …` (français uniquement)
- Culture générale : `CG - Newsletter - …` (français uniquement)

### Prérequis

Installés automatiquement au début de chaque session par `newsletter/outils/installer.sh`.
À la main : `pip install playwright pypdf pillow`. Dans le cloud, Chromium est déjà dans
`/opt/pw-browsers/chromium` et les scripts l'utilisent si `playwright install` est
impossible. Un autre chemin peut être donné par la variable `CHROMIUM_PATH`.
