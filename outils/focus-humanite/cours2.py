FA = 'cours-humanite/Fiches auteurs/'
Q = "Y a-t-il des devoirs universels d'humanité, ou faut-il se contenter d'une conception égoïste de l'humain ?"
MOTS = [
    ("Devoir", "Du latin debere, comme « dette ». Une obligation, donc une liberté : la contrainte me force, l'obligation suppose que je pourrais m'y dérober."),
    ("Humanité", "Une espèce, une image que chaque culture se fait de l'homme, une conscience d'en faire partie. Et une qualité, la compassion, dont on peut manquer."),
    ("Les deux ensemble", "Ce que je dois aux autres hommes, ce que je me dois pour ne pas déchoir, et ce que seul un homme peut devoir. Lui seul peut être dit inhumain."),
]
QUESTIONS = [
    dict(q="Pourquoi devrais-je quelque chose à un inconnu ?", rep="Parce que j'ai reçu, parce qu'il est mon égal, et parce qu'un homme n'est jamais un simple moyen.", auteurs=[
        dict(nom="Marcel Mauss", ref="Essai sur le don, 1925", img="images/mauss.webp", pos="50% 45%", these="Recevoir, c'est déjà devoir.",
             texte="Dans toutes sortes de sociétés, le don impose trois obligations : *donner, recevoir et rendre*. Or chacun a commencé par recevoir la vie, une langue, des soins. Le devoir d'humanité serait notre façon de rendre.",
             cle="Refuser de donner ou de recevoir, c'est refuser l'alliance : la dette est le ciment de la vie commune."),
        dict(nom="John Locke", ref="Traité du gouvernement civil, 1690", img="images/locke-kneller.webp", pos="50% 24%", these="L'autre est mon égal.",
             texte="J'ai le droit de prendre ce qui me conserve, mais *sans gâcher et en laissant assez aux autres*. Avant tout État, une *loi naturelle* m'oblige déjà : la raison, qui m'interdit de nuire à sa vie, à sa santé, à sa liberté ou à ses biens.",
             cle="« Autant d'arpents de terre qu'un homme peut labourer […] autant lui en appartient-il en propre. »"),
        dict(nom="Emmanuel Kant", ref="Fondements de la métaphysique des mœurs, 1785", img="images/kant-becker.webp", pos="50% 34%", fiche=FA + "kant.html", these="L'homme est toujours une fin.",
             texte="Le marchand honnête par intérêt agit *conformément au devoir*, pas *par devoir*. L'*impératif catégorique*, lui, commande sans condition, envers autrui comme envers moi-même.",
             cle="Traiter l'humanité « toujours en même temps comme une fin, et jamais simplement comme un moyen »."),
    ]),
    dict(q="Peut-on faire le mal au nom de l'humanité ?", rep="Oui, dès qu'on se croit seul à savoir ce qu'est un homme, ou qu'on obéit sans penser.", auteurs=[
        dict(nom="Voltaire", ref="Traité sur la tolérance, 1763", img="images/voltaire-largilliere.webp", pos="50% 15%", these="Qui se croit sûr du vrai devient dangereux.",
             texte="Les juges de Calas étaient *convaincus de bien faire*. Celui qui pense détenir la vérité se croit le devoir de l'imposer.", cle="« Tu ne nous as point donné un cœur pour nous haïr. »"),
        dict(nom="Las Casas, contre Sepúlveda", ref="Controverse de Valladolid, 1550-1551", img="images/las-casas.webp", pos="50% 30%", fiche="litterature/destruction-des-indes.html", these="Civiliser peut être une façon de dominer.",
             texte="Sepúlveda veut conquérir les Indiens pour leur bien ; Las Casas répond qu'ils sont *déjà des hommes*. Les deux invoquent *le même devoir* : dire ce qu'est un homme véritable, c'est risquer d'en exclure."),
        dict(nom="Marx, Nietzsche et Freud", nom_html="Marx, Nietzsche et Freud", ref="Les maîtres du soupçon, selon Ricœur, 1965", these="La voix du devoir n'est peut-être pas la mienne.",
             img=[("images/marx-mayall.webp", "Karl Marx", "50% 34%", FA + "marx.html"), ("images/nietzsche-schultze.webp", "Friedrich Nietzsche", "50% 42%", FA + "nietzsche.html"), ("images/freud-halberstadt-portrait.webp", "Sigmund Freud", "50% 32%", FA + "freud.html")],
             texte="Qui parle en moi ? Un *intérêt de classe* pour Marx, une vieille cruauté entre *créancier et débiteur* pour Nietzsche, le *surmoi* et les interdits de l'enfance pour Freud. Le devoir peut cacher autre chose."),
        dict(nom="Hannah Arendt", ref="Eichmann à Jérusalem, 1963", img="../Fiches auteurs/images/arendt.webp", pos="50% 20%", fiche=FA + "arendt.html", these="Obéir n'est pas juger.",
             texte="Eichmann se flatte d'avoir fait son devoir. Il a gardé l'obéissance et perdu le *jugement* : un devoir sans pensée peut servir n'importe quel maître.", cle="« Tout le monde pouvait voir que cet homme n'était pas un monstre. »"),
    ]),
    dict(q="Alors, d'où peut encore venir le devoir ?", rep="De l'autre lui-même : de sa souffrance, de son visage, de sa parole.", auteurs=[
        dict(nom="Jean-Jacques Rousseau", ref="Discours sur l'origine de l'inégalité, 1755", img="../Fiches auteurs/images/rousseau.webp", pos="50% 40%", fiche=FA + "rousseau.html", these="La pitié précède la raison.",
             texte="La *pitié* est « une répugnance innée à voir souffrir son semblable ». Elle me porte au secours de l'autre « sans réflexion », quand la raison sait trouver des excuses pour ne pas bouger.", cle="« Fais ton bien avec le moindre mal d'autrui qu'il est possible. »"),
        dict(nom="Emmanuel Levinas", ref="Éthique et Infini, 1982", img="../Fiches auteurs/images/levinas.webp", pos="50% 22%", fiche=FA + "levinas.html", these="Le visage de l'autre m'oblige.",
             texte="Étranger, malade, coupable : le *visage* résiste à toutes ces cases. La loi ne vient plus de ma raison, mais de l'autre : c'est l'*hétéronomie*. Je n'attends pas qu'il me ressemble, ni qu'il me rende la pareille.", cle="Exposé et sans défense, le visage de l'autre me dit : « tu ne tueras point »."),
        dict(nom="Jürgen Habermas", ref="Droit et démocratie, 1992", img="images/habermas-portrait.webp", pos="50% 30%", these="L'universel se discute.",
             texte="Une règle n'est juste que si *tous ceux qu'elle concerne* pourraient l'accepter. À Valladolid, aucun Indien n'était là pour répondre. C'est ce qu'il appelle l'*éthique de la discussion*, ouverte à tous.", cle="L'universel n'est plus un contenu, mais une procédure qui n'exclut personne."),
    ]),
]
NB = "Sept"
OEUVRES = [[
    ("images/samaritain-van-gogh.webp", "Le bon Samaritain", "Luc, 10 · Van Gogh, 1890", "50% 35%", "Se faire proche", "Un étranger méprisé soigne l'inconnu que d'autres ont évité. Caïn demandait : « Suis-je le gardien de mon frère ? »", "Mauss", None),
    ("images/calas-carmontelle.webp", "La Famille Calas", "Carmontelle, gravure", None, "Condamner sans douter", "Jean Calas, protestant et innocent, est roué vif à Toulouse en 1762. Voltaire obtient sa réhabilitation en 1765.", "Voltaire", None),
    ("images/goya-tres-de-mayo.webp", "El tres de mayo", "Goya, 1814", "36% 60%", "Tuer sans visage", "Les soldats du pays des droits de l'homme fusillent. Goya leur ôte le visage et le laisse à la victime.", "Arendt", None),
], [
    ("../../../deuxieme_annee/philosophie/images/bonheur-candide.webp", "Candide", "Voltaire, 1759", None, "Être traité en moyen", "L'esclave mutilé de Surinam : « C'est à ce prix que vous mangez du sucre en Europe. »", "Kant", None),
    ("../../litterature/images/les-miserables-couverture.webp", "Les Misérables", "Hugo, 1862", None, "Transmettre la dette", "Volé, l'évêque donne encore ses chandeliers. Valjean honore cette dette en aidant à son tour.", "Rousseau", "litterature/les-miserables.html"),
    ("../../cinema/images/elephant-man-affiche.webp", "Elephant Man", "Lynch, 1980", None, "Voir enfin l'autre", "Merrick est exhibé comme un monstre. L'inhumain, est-ce lui, ou la foule qui le traque ?", "Levinas", "cinema/elephant-man.html"),
    ("../../litterature/images/si-cest-un-homme-couverture.webp", "Si c'est un homme", "Primo Levi, 1947", None, "Rendre son humanité", "Lorenzo nourrit Levi sans rien demander, et lui rappelle qu'il est un homme.", "Levinas", "litterature/si-cest-un-homme.html"),
]]
FIN = ("Oui, il existe un devoir d'humanité, mais personne n'en est propriétaire.", "Il ne consiste pas à rendre l'autre semblable à moi, mais à répondre de lui dans sa différence. L'égoïsme reste possible : c'est le choix de Caïn. Mais il oublie tout ce que chacun a reçu des autres pour devenir lui-même.")
