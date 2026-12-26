FA = 'cours-humanite/Fiches auteurs/'
Q = "Si l'humanité est un privilège, ce privilège est-il légitime ?"
MOTS = [
    ("Privilège", "Du latin privus et lex : une loi pour quelques-uns. Un avantage réservé, que d'autres n'ont pas, et que l'on n'a pas forcément mérité."),
    ("Humanité", "Une communauté, une condition faite de raison et de liberté, une valeur. Les deux premières se reçoivent à la naissance, pas la troisième."),
    ("Les deux ensemble", "Nos facultés nous seraient réservées, elles seraient un avantage et elles nous donneraient un rang. Trois affirmations à vérifier."),
]
QUESTIONS = [
    dict(q="Qu'est-ce qu'un homme peut faire de plus ?", rep="Dire non à la nature, et donner un sens à ce qu'il vit.", auteurs=[
        dict(nom="Jean-Jacques Rousseau", ref="Discours sur l'origine de l'inégalité, 1755", img="../Fiches auteurs/images/rousseau.webp", pos="50% 40%", fiche=FA + "rousseau.html", these="L'homme peut désobéir à la nature.",
             texte="Un pigeon meurt de faim près d'un bassin de viandes : son instinct l'enferme. L'homme peut s'en écarter, pour le meilleur ou pour le pire. C'est sa *liberté*.", cle="« Il se reconnaît libre d'acquiescer, ou de résister. »"),
        dict(nom="Blaise Pascal", ref="Pensées, 1670", img="../Fiches auteurs/images/pascal.webp", pos="46% 20%", fiche=FA + "pascal.html", these="L'homme est grand parce qu'il sait.",
             texte="Une goutte d'eau suffit à le tuer. Mais ce *roseau pensant* reste plus noble que ce qui le tue, « parce qu'il sait qu'il meurt ». Sa grandeur est une lucidité.", cle="« Ainsi toute notre dignité consiste dans la pensée. »"),
    ]),
    dict(q="Ce privilège est-il si sûr ?", rep="L'homme est juge et partie. La frontière recule, et nos facultés ne nous rendent pas forcément heureux.", auteurs=[
        dict(nom="Michel de Montaigne", ref="Essais, II, 12, 1580", img="../Fiches auteurs/images/montaigne.webp", pos="50% 25%", fiche=FA + "montaigne.html", these="L'homme se place premier par orgueil.",
             texte="« La *présomption* est notre maladie naturelle et originelle. » Que savons-nous de ce que pensent les bêtes ?", cle="« Quand je me joue à ma chatte, qui sait si elle passe son temps de moi plus que je ne fais d'elle ? »"),
        dict(nom="Charles Darwin", ref="La Filiation de l'homme, 1871", img="../Fiches auteurs/images/darwin.webp", pos="66% 15%", fiche=FA + "darwin.html", these="Pas de frontière, mais une pente.",
             texte="Entre l'esprit de l'homme et celui des animaux supérieurs, la différence est immense, mais *de degré, non de nature*. Depuis, on a vu des chimpanzés se fabriquer des outils et se transmettre un savoir."),
        dict(nom="Philippe Descola", ref="Par-delà nature et culture, 2005", img="images/descola-2014.webp", pos="50% 25%", these="La frontière est une affaire de culture.",
             texte="Chez les *Achuar* d'Amazonie, plantes et animaux ont une âme semblable à celle des hommes. Séparer l'homme de la nature n'est pas un fait que l'on constate : c'est un point de vue que l'on adopte."),
        dict(nom="Friedrich Nietzsche", ref="Seconde Considération inactuelle, 1874", img="../Fiches auteurs/images/nietzsche-2.webp", pos="50% 20%", fiche=FA + "nietzsche.html", these="La mémoire est un fardeau.",
             texte="Le troupeau vit dans l'instant. L'homme l'envie, car il traîne son *passé* et sait qu'il va mourir.", cle="« Pourquoi ne me parles-tu pas de ton bonheur et pourquoi ne fais-tu que me regarder ? »"),
    ]),
    dict(q="Être différent donne-t-il des droits ?", rep="Non. La différence ne permet pas de dominer : elle oblige.", auteurs=[
        dict(nom="Peter Singer", ref="La Libération animale, 1975", img="images/singer-2017.webp", pos="50% 30%", these="Tout être qui souffre compte.",
             texte="Préférer les siens parce que ce sont les siens, c'est du *spécisme*. Il demande une *égale considération des intérêts*, et d'abord de l'intérêt à ne pas souffrir.", cle="Bentham le disait déjà : « peuvent-ils souffrir ? »"),
        dict(nom="Francis Wolff", ref="Philosophe, en réponse à Singer", img="images/wolff-2009.webp", pos="50% 25%", fiche="litterature/notre-humanite.html", these="Seul l'homme se donne des devoirs.",
             texte="Demande-t-on au renard de respecter les poules ? L'homme, lui, règle sa conduite sur des *normes*, sans attendre de réciprocité.", cle="Son point de vue est « le seul, justement, à pouvoir être décentré »."),
    ]),
    dict(q="Quel est alors le vrai privilège ?", rep="Pouvoir se retenir, reconnaître celui qui ne nous ressemble pas, et douter de sa propre place.", auteurs=[
        dict(nom="Albert Camus", ref="Le Premier Homme, 1994, posthume", img="images/camus-1957.webp", pos="50% 35%", these="Être un homme, c'est se retenir.",
             texte="Devant un camarade mutilé, on lui dit que la guerre permet tout. Le père du héros refuse : il y a des choses qu'on *ne fait pas*, même quand on le peut.", cle="« Non, un homme ça s'empêche. »"),
        dict(nom="Émile Zola", ref="La Joie de vivre, 1884", img="images/zola-1902.webp", pos="50% 35%", these="Pleurer une bête rend plus humain.",
             texte="Lazare, égoïste, tient dans ses bras son chien Mathieu qui meurt. Il ne voit plus « un chien », mais un *être unique*.", cle="Ce grand corps « avait une agonie humaine, entre ses bras éperdus »."),
        dict(nom="Milan Kundera", ref="L'Insoutenable Légèreté de l'être, 1984", img="images/kundera-1980.webp", pos="50% 40%", these="La bonté se juge sur les plus faibles.",
             texte="Avec un puissant, on ne sait jamais si l'on est bon ou prudent. Le vrai test, ce sont les êtres *à notre merci* : les animaux.", cle="La vraie bonté va à « ceux qui ne représentent aucune force »."),
        dict(nom="Emmanuel Levinas", ref="« Nom d'un chien », Difficile Liberté", img="../Fiches auteurs/images/levinas.webp", pos="50% 22%", fiche=FA + "levinas.html", these="L'humanité n'appartient à personne.",
             texte="Prisonnier, il est traité en sous-homme. Seul un chien errant, *Bobby*, fait fête aux captifs : l'humanité existe quand un être est *reconnu*.", cle="Pour lui, « nous fûmes des hommes »."),
    ]),
]
NB = "Sept"
OEUVRES = [[
    ("images/cueva-de-las-manos.webp", "Cueva de las Manos", "Patagonie, il y a 9 000 ans", None, "Laisser un signe", "Une main soufflée sur la roche ne nourrit personne et ne protège de rien. Elle dit seulement qu'on était là.", "Pascal", None),
    ("images/pompe-a-air-wright.webp", "La Pompe à air", "Wright of Derby, 1768", "50% 45%", "Montrer sa puissance", "Un savant prive un oiseau d'air. La même scène montre le pouvoir de l'homme et le met en question.", "Singer", None),
    ("images/arche-hicks.webp", "L'Arche de Noé", "Edward Hicks, 1846", "50% 55%", "Devenir gardien", "Noé ne règne pas sur les animaux : il les sauve. Son pouvoir de construire devient un devoir.", "Wolff", None),
], [
    ("images/paradis-brueghel-rubens.webp", "La Genèse", "Brueghel et Rubens", "22% 50%", "Recevoir un pouvoir", "« Dominez sur les poissons de la mer » : un pouvoir confié, dont il faudra rendre compte.", "Wolff", None),
    ("images/antigone-couverture.webp", "Antigone", "Sophocle, Ve siècle av. J.-C.", None, "Admirer et craindre", "« Rien n'est plus admirable que l'homme. » En grec, le mot veut dire aussi terrible.", "Pascal", None),
    ("../../litterature/images/zoo-assassin-philanthrope-couverture.webp", "Zoo", "Vercors, 1963", None, "Être reconnu homme", "Hommes, les tropis sont protégés. Bêtes, ils sont exploités. Tout dépend du statut.", "Rousseau", "litterature/zoo-assassin-philanthrope.html"),
    ("../../litterature/images/planete-des-singes-couverture.webp", "La Planète des singes", "Boulle, 1963", None, "Échanger les places", "Les singes chassent les hommes : nos propres gestes nous paraissent monstrueux.", "Singer", "litterature/planete-des-singes.html"),
]]
FIN = ("Le vrai privilège de l'homme est de pouvoir renoncer à ses privilèges.", "Ses facultés ne lui donnent pas le droit de dominer. L'humanité est moins un titre qu'une exigence : on se montre humain par ce que l'on refuse de faire, alors qu'on en a le pouvoir.")
