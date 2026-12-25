FA = 'cours-humanite/Fiches auteurs/'
Q = "L'humanité est-elle une donnée que l'on reçoit en naissant, ou une tâche qui se construit ?"
MOTS = [
    ("Une espèce", "Tout être né de l'homme en fait partie, quelle que soit sa conduite. Une définition universelle, mais pauvre : elle ne dit rien de la valeur d'un homme."),
    ("Des valeurs", "Ce qu'une culture juge humain. Une définition riche, mais relative : « chacun appelle barbarie ce qui n'est pas de son usage » (Montaigne)."),
    ("Un lien", "Voir en l'autre un alter ego, un autre soi-même. Une définition vivante, mais fragile : elle dépend de ma capacité à le reconnaître."),
]
QUESTIONS = [
    dict(q="Comment devient-on humain ?", rep="Par l'éducation et par la culture : l'homme naît inachevé, et c'est ce qui le rend libre.", auteurs=[
        dict(nom="Emmanuel Kant", ref="Réflexions sur l'éducation, 1803", img="images/kant-becker.webp", pos="50% 34%", fiche=FA + "kant.html", these="L'homme naît inachevé.",
             texte="L'animal est d'emblée tout ce qu'il peut être. L'homme, lui, doit se donner le plan de sa conduite. L'*éducation* le discipline, puis l'instruit, et se transmet de génération en génération.", cle="« L'homme ne peut devenir homme que par l'éducation. »"),
        dict(nom="Jean-Jacques Rousseau", ref="Discours sur l'origine de l'inégalité, 1755", img="../Fiches auteurs/images/rousseau.webp", pos="50% 40%", fiche=FA + "rousseau.html", these="Progresser est un don ambigu.",
             texte="L'animal « est au bout de quelques mois ce qu'il sera toute sa vie ». L'homme se transforme sans cesse : c'est la *perfectibilité*. Mais ce qui peut progresser peut aussi se corrompre.", cle="La même faculté fait les progrès de l'homme et tous ses malheurs."),
        dict(nom="Pic de la Mirandole", ref="Discours sur la dignité de l'homme, 1486", img="../Fiches auteurs/images/pic-de-la-mirandole.webp", pos="40% 30%", fiche=FA + "pic-de-la-mirandole.html", these="L'homme se fait lui-même.",
             texte="Dieu a donné sa place à chaque créature, sauf à l'homme : ni « place déterminée », ni « visage propre ». C'est sa *dignité* : il peut s'abaisser au rang des bêtes ou s'élever au divin.", cle="N'être rien d'avance, c'est pouvoir choisir ce que l'on sera."),
    ]),
    dict(q="Faut-il s'arracher à ses racines pour être un homme ?", rep="Les Lumières disent oui, le Romantisme dit non. L'histoire permet de les réconcilier.", auteurs=[
        dict(nom="René Descartes", ref="Discours de la méthode, 1637", img="../Fiches auteurs/images/descartes.webp", pos="42% 30%", fiche=FA + "descartes.html", these="L'homme est d'abord une conscience.",
             texte="La vérité n'est plus reçue d'une autorité, la Bible ou Aristote : c'est le *sujet* qui la trouve. Avec lui, l'homme moderne se définit par sa pensée.", cle="« Je pense, donc je suis. »"),
        dict(nom="Emmanuel Kant et les Lumières", ref="Qu'est-ce que les Lumières ?, 1784", img="../Fiches auteurs/images/kant.webp", pos="50% 20%", fiche=FA + "kant.html", these="Être humain, c'est penser par soi-même.",
             texte="L'homme doit sortir de l'« état de minorité » et s'arracher aux *tutelles* de l'Église, du prince, de la tradition.", cle="« Aie le courage de te servir de ton propre entendement. »"),
        dict(nom="Johann Gottfried Herder", ref="Une autre philosophie de l'histoire, 1774", img="images/herder-histoire-et-cultures.webp", these="L'homme abstrait n'existe pas.",
             texte="Chaque peuple a son génie propre, le *Volksgeist*, qui vit dans sa langue, ses chants et ses mythes. Le danger : à force d'*enraciner* l'homme dans une communauté, on oublie ce qui l'unit à tous les autres."),
        dict(nom="Alexis de Tocqueville", ref="L'Ancien Régime et la Révolution, 1856", img="images/tocqueville-ancien-regime.webp", these="La liberté a une histoire.",
             texte="La Révolution est l'aboutissement d'un *long processus*. Pour Robert Legros, c'est de l'enracinement que naît l'arrachement : l'histoire conduit l'homme à voir dans la liberté son essence.", cle="« Tout ce que la Révolution a fait se fût fait sans elle. »"),
    ]),
    dict(q="L'homme est-il encore maître chez lui ?", rep="Les sciences le découvrent déterminé de toutes parts. Mais le savoir, c'est déjà se libérer un peu.", auteurs=[
        dict(nom="Sigmund Freud", ref="Une difficulté de la psychanalyse, 1917", img="../Fiches auteurs/images/freud.webp", pos="52% 20%", fiche=FA + "freud.html", these="L'homme a subi trois blessures.",
             texte="*Copernic* l'ôte du centre du monde, *Darwin* le rattache aux animaux, l'*inconscient* lui retire la maîtrise de sa conscience.", cle="« Le moi n'est pas maître dans sa propre maison. »"),
        dict(nom="Michel Foucault", ref="Les Mots et les Choses, 1966", img="../Fiches auteurs/images/foucault.webp", pos="48% 20%", fiche=FA + "foucault.html", these="L'homme est une invention récente.",
             texte="La langue, l'inconscient, les structures parlent à travers lui. L'homme des *sciences humaines*, né vers la fin du XVIIIe siècle, pourrait bien disparaître.", cle="Il s'effacerait « comme à la limite de la mer un visage de sable »."),
        dict(nom="Blaise Pascal", ref="Pensées, 1670", img="../Fiches auteurs/images/pascal.webp", pos="46% 20%", fiche=FA + "pascal.html", these="Savoir sa faiblesse, c'est la dépasser.",
             texte="L'univers peut écraser l'homme, qui n'est qu'un roseau. Mais c'est un *roseau pensant* : plus noble que ce qui le tue, « puisqu'il sait qu'il meurt ». Savoir qu'on est blessé, c'est déjà dépasser la blessure."),
        dict(nom="Jean-Paul Sartre", ref="L'existentialisme est un humanisme, 1945", img="../Fiches auteurs/images/sartre-2.webp", pos="50% 20%", fiche=FA + "sartre.html", these="L'homme se définit par ses actes.",
             texte="« L'existence précède l'essence. » À sa suite, Alain Renaut défend un *humanisme critique*, sans illusion sur la conscience.", cle="« L'homme n'est rien d'autre que ce qu'il se fait. »"),
    ]),
    dict(q="Que se passe-t-il quand on ne voit plus un homme dans l'autre ?", rep="Il devient une chose. L'humanité tient aussi au regard que nous portons les uns sur les autres.", auteurs=[
        dict(nom="Primo Levi", ref="Si c'est un homme, 1947", img="../../litterature/images/si-cest-un-homme-couverture.webp", fiche="litterature/si-cest-un-homme.html", these="Un regard peut déshumaniser.",
             texte="À Auschwitz, le Doktor Pannwitz le regarde « comme à travers la vitre d'un *aquarium* ». Il ne voit pas un alter ego, mais un spécimen.", cle="« L'homme a été un objet aux yeux de l'homme. »"),
        dict(nom="Emmanuel Levinas", ref="Totalité et Infini, 1961", img="../Fiches auteurs/images/levinas.webp", pos="50% 22%", fiche=FA + "levinas.html", these="Un visage peut m'arrêter.",
             texte="Nu et vulnérable, le *visage* d'autrui m'adresse un commandement silencieux. Le regard de Pannwitz est le refus de ce visage : regarder l'autre sans le voir, c'est déjà l'exclure de l'humanité.", cle="« Tu ne tueras point. »"),
    ]),
    dict(q="Faut-il dépasser l'homme ?", rep="Depuis Prométhée, la technique promet de l'élever au-dessus de lui-même. Trois raisons de garder la mesure.", auteurs=[
        dict(nom="Jürgen Habermas", ref="L'Avenir de la nature humaine, 2001", img="images/habermas-portrait.webp", pos="50% 30%", these="Nul ne doit être programmé.",
             texte="Un enfant dont les parents auraient choisi les *gènes* ne pourrait plus se considérer comme l'auteur de sa propre vie. Il perdrait son *autonomie*.", cle="La part de hasard de notre naissance est une condition de notre liberté."),
        dict(nom="Hans Jonas", ref="Le Principe responsabilité, 1979", img="../Fiches auteurs/images/jonas.webp", pos="50% 15%", fiche=FA + "jonas.html", these="Il faut penser au pire.",
             texte="Notre puissance engage les hommes à venir. L'*heuristique de la peur* demande d'imaginer le pire avant d'agir, pour protéger la possibilité même de l'humain.", cle="Préserver « la permanence d'une vie authentiquement humaine sur terre »."),
        dict(nom="Albert Camus", ref="L'Homme révolté, 1951", img="images/camus-1957.webp", pos="50% 35%", fiche="litterature/homme-revolte.html", these="L'homme a besoin de mesure.",
             texte="Aux idéologies de la *démesure*, Camus oppose une « pensée de midi », héritée des Grecs. Vouloir être plus qu'un homme, c'est risquer de tomber au-dessous.", cle="Pascal l'avait dit : « qui veut faire l'ange fait la bête »."),
    ]),
]
NB = "Onze"
OEUVRES = [[
    ("images/ecole-d-athenes.webp", "L'École d'Athènes", "Raphaël, fresque du Vatican", "52% 60%", "Se former par les Anciens", "La Renaissance cherche dans l'Antiquité de quoi inventer l'homme moderne : son progrès vient du passé.", "Pic de la Mirandole", None),
    ("images/friedrich-voyageur.webp", "Le Voyageur contemplant une mer de nuages", "Friedrich, vers 1818", "50% 30%", "Retrouver un monde", "Une des grandes images du Romantisme, qui refuse l'homme abstrait des Lumières.", "Herder", "art/le-voyageur-mer-de-nuages.html"),
    ("images/promethee-rubens.webp", "Prométhée enchaîné", "Rubens, vers 1611-1612", "50% 40%", "Voler le feu", "L'homme naît nu : Prométhée lui donne la technique. Mais sans la justice, les hommes s'entre-tuent.", "Jonas", None),
], [
    ("../../litterature/images/zoo-assassin-philanthrope-couverture.webp", "Zoo ou l'Assassin philanthrope", "Vercors, 1963", None, "Juger ce qu'est l'homme", "Les tropis sont-ils des hommes ? Aucun critère ne suffit à le dire.", "Sartre", "litterature/zoo-assassin-philanthrope.html"),
    ("../../cinema/images/lenfant-sauvage-affiche.webp", "L'Enfant sauvage", "Truffaut, 1970", None, "Grandir sans les autres", "Privé de la société des hommes, Victor de l'Aveyron n'apprend jamais à parler.", "Kant", "cinema/lenfant-sauvage.html"),
    ("../../litterature/images/frankenstein-couverture.webp", "Frankenstein", "Mary Shelley, 1818", None, "Fabriquer un monstre", "Rejetée pour sa laideur, la créature devient criminelle. Seul un aveugle la reconnaît.", "Levinas", "litterature/frankenstein.html"),
    ("../../cinema/images/bienvenue-a-gattaca-affiche.webp", "Bienvenue à Gattaca", "Niccol, 1997", None, "Naître programmé", "Chacun est classé selon son génome : l'humanité « améliorée » se divise en castes.", "Habermas", "cinema/bienvenue-a-gattaca.html"),
], [
    ("../../litterature/images/espece-humaine-couverture.webp", "L'Espèce humaine", "Robert Antelme, 1947", None, "Rester un homme", "Les SS ont voulu faire des déportés une autre espèce. Ils ont échoué.", "Primo Levi", "litterature/espece-humaine.html"),
    ("../../litterature/images/belle-et-la-bete-couverture.webp", "La Belle et la Bête", "Leprince de Beaumont, 1757", None, "Voir au-delà des traits", "« Il y a bien des hommes qui sont plus monstres que vous. »", "Levinas", "litterature/belle-et-la-bete.html"),
    ("../../litterature/images/planete-des-singes-couverture.webp", "La Planète des singes", "Boulle, 1963", None, "Chercher l'étincelle", "Ce qui fait l'humain n'est pas le corps, mais ce qui brille dans le regard.", "Primo Levi", "litterature/planete-des-singes.html"),
    ("../../cinema/images/blade-runner-affiche.webp", "Blade Runner", "Ridley Scott, 1982", None, "Douter de la frontière", "Les réplicants semblent parfois plus humains que ceux qui les traquent.", "Sartre", "cinema/blade-runner.html"),
]]
FIN = ("L'humanité est à la fois une donnée et une conquête.", "Donnée, elle fonde l'égale dignité de tous. Conquête, elle se forme par l'éducation et se reconnaît dans le regard de l'autre. Elle garde la mesure de la condition humaine : ni chose, ni dieu.")
