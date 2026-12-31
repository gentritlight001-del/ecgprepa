"""Cours complet « Le système de santé et les opioïdes » (fiche 15, États-Unis), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : sante, opioides (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py sante_opioides`.
"""
import sante as H
import opioides as O
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(H.META, fichier="le-systeme-de-sante-et-les-opioides", dossier="etats-unis", fil=("États-Unis", "Le système de santé et les opioïdes"),
  titre=("Le système de santé et les opioïdes · Civilisation anglophone", "The health system and opioids · English-speaking civilisation"),
  og="Le système de santé et les opioïdes",
  desc="Cours complet : assurance par l'employeur, Obamacare, prix des soins et des médicaments, Medicare for All, OxyContin, fentanyl et naloxone, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(H.HERO, h1size=66,
  kick=("Civilisation anglophone · États-Unis · Fiche 15", "Civilisation · United States · Fiche 15"),
  h1=("Le système de santé<br>et les opioïdes", "The health system<br>and opioids"),
  chapo=("Les États-Unis dépensent presque deux fois plus que les autres pays riches pour la <strong>santé</strong>, sans vivre plus longtemps. L'assurance dépend de l'emploi, les prix sont libres, et un antidouleur vendu sur ordonnance a ouvert la crise des <strong>opioïdes</strong>. Ce cours explique un système où le marché fait la loi.", "The United States spends almost twice as much on <strong>health</strong> as other rich countries, without living longer. Insurance depends on employment, prices are free, and a prescription painkiller opened the <strong>opioid</strong> crisis. This course explains a system where the market lays down the law."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Une assurance liée au travail", "Insurance tied to work"), ("L'Obamacare a étendu la couverture, sans créer d'assurance publique pour tous.", "Obamacare widened coverage, without creating public insurance for all.")),
    (("Des prix sans frein", "Prices without brakes"), ("Hôpitaux et laboratoires fixent leurs tarifs, et le malade découvre la facture après coup.", "Hospitals and drug companies set their own prices, and patients discover the bill afterwards.")),
    (("Une épidémie sur ordonnance", "An epidemic on prescription"), ("De l'OxyContin au fentanyl, la crise est passée de la pharmacie à la rue, puis à la frontière.", "From OxyContin to fentanyl, the crisis moved from the pharmacy to the street, then to the border.")),
  ]),
)

CHAPS = [
  chap(("L'assurance dépend de l'emploi", "Insurance depends on your job"),
    [sub(H, 0, 0),
     sub(H, 0, 2),
     sub(H, 1, 0)],
    [side(H, 0, 0), side(H, 0, 1), side(H, 1, 0)],
    ("Depuis la Seconde Guerre mondiale, c'est l'employeur qui assure : perdre son travail, c'est perdre sa couverture.", "Since the Second World War the employer has provided insurance: losing your job means losing your cover.")),
  chap(("L'Obamacare, une demi-victoire", "Obamacare, half a victory"),
    [sub(H, 1, 1),
     sub(H, 2, 0),
     sub(H, 2, 2)],
    [side(H, 2, 0), side(H, 2, 1), side(H, 2, 2)],
    ("Après l'échec des Clinton, la loi de 2010 couvre des millions de gens de plus, sans créer d'assurance publique pour tous.", "After the Clintons' failure, the 2010 law covers millions more people, without creating public insurance for all.")),
  chap(("Le pays qui dépense le plus, sans soigner mieux", "The country that spends the most, without better care"),
    [sub(H, 3, 0),
     sub(H, 3, 1),
     sub(H, 4, 0)],
    [side(H, 3, 1), side(H, 4, 1)],
    ("Le coût vient des prix, que personne ne voit à l'avance et que les laboratoires fixent presque seuls.", "The cost comes from prices, which nobody sees in advance and which drug companies set almost alone.")),
  chap(("Une assurance publique pour tous ?", "Public insurance for all?"),
    [sub(H, 5, 0),
     sub(H, 5, 1),
     sub(H, 5, 2)],
    [side(H, 5, 0), side(H, 5, 1)],
    ("Une majorité y est favorable, mais le soutien fond dès que l'on parle d'impôts ou de fin des assurances privées.", "A majority supports it, but support melts as soon as taxes or the end of private insurance are mentioned.")),
  chap(("Les opioïdes : une crise née de l'ordonnance", "Opioids: a crisis born from the prescription pad"),
    [change(sub(O, 0, 1),
      fr=("Purdue s'appuie sur cette croyance. Lancé en 1996", "Dans les années 1990, beaucoup de médecins croient que les opioïdes sur ordonnance rendent rarement dépendant, et le laboratoire Purdue en profite. Lancé en 1996"),
      en=("Purdue builds on this belief. Launched in 1996", "In the 1990s many doctors believe that prescribed opioids rarely cause dependence, and the drug company Purdue takes advantage. Launched in 1996")),
     change(sub(O, 1, 1),
      fr=("Puis l'héroïne elle-même est coupée", "Quand les pilules se font rares, les dépendants passent à l'héroïne, bientôt coupée"),
      en=("Then heroin itself is cut", "When pills become scarce, users move to heroin, soon cut")),
     sub(O, 2, 1)],
    [side(O, 0, 1), side(O, 1, 0), side(O, 2, 0)],
    ("Un antidouleur vendu comme sans danger mène à l'héroïne puis au fentanyl, dans des régions déjà frappées par le chômage.", "A painkiller sold as safe leads to heroin and then fentanyl, in regions already hit by unemployment.")),
  chap(("Punir, soigner ou fermer la frontière ?", "Punish, treat, or close the border?"),
    [change(sub(O, 3, 1),
      fr=("L'argent vient d'ailleurs. Annoncé", "Les entreprises qui ont inondé le pays de pilules finissent par payer. Annoncé"),
      en=("The money comes from elsewhere. Announced", "The companies that flooded the country with pills end up paying. Announced")),
     change(sub(O, 4, 1),
      fr=("L'autre pilier est la <strong>naloxone</strong>", "Pour faire reculer les morts, on mise sur la <strong>naloxone</strong>"),
      en=("The other pillar is <strong>naloxone</strong>", "To bring deaths down, the bet is on <strong>naloxone</strong>")),
     sub(O, 5, 0)],
    [side(O, 3, 0), side(O, 4, 1), side(O, 5, 1)],
    ("Les fabricants paient, l'antidote sauve des vies, et le fentanyl devient une affaire de sécurité nationale.", "The makers pay, the antidote saves lives, and fentanyl becomes a matter of national security.")),
]

MOTS = mots((H, [0, 2, 5, 6, 9]), (O, [0, 2, 3, 5, 9]))
ARTICLE = H.ARTICLE
SOURCES = [H.SOURCES[0], H.SOURCES[2], O.SOURCES[1]]
