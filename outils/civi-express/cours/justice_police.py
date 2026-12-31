"""Cours complet « La justice pénale et les violences policières » (fiche 13, États-Unis), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : justice, blm (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py justice_police`.
"""
import justice as T
import blm as Q
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(T.META, fichier="la-justice-penale-et-les-violences-policieres", dossier="etats-unis", fil=("États-Unis", "Justice et violences policières"),
  titre=("La justice pénale et les violences policières · Civilisation anglophone", "Criminal justice and police violence · English-speaking civilisation"),
  og="La justice pénale et les violences policières",
  desc="Cours complet : incarcération de masse, guerre contre la drogue, plaider-coupable, peine de mort, Black Lives Matter, George Floyd et « Defund the police », avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(T.HERO, h1size=52,
  kick=("Civilisation anglophone · États-Unis · Fiche 13", "Civilisation · United States · Fiche 13"),
  h1=("La justice pénale et<br>les violences policières", "Criminal justice and<br>police violence"),
  chapo=("Aucune démocratie n'<strong>enferme</strong> autant que les États-Unis. La guerre contre la drogue, les peines automatiques et le marchandage des procureurs ont rempli les prisons, d'abord de <strong>Noirs</strong>. En 2013 puis en 2020, <strong>Black Lives Matter</strong> met la police en accusation. Ce cours explique ce système, et pourquoi il résiste à la réforme.", "No democracy <strong>locks up</strong> as many people as the United States. The war on drugs, automatic sentences and prosecutors' deals have filled the prisons, with <strong>Black</strong> Americans first. In 2013 and then in 2020, <strong>Black Lives Matter</strong> puts the police in the dock. This course explains this system, and why it resists reform."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Une prison de masse", "Mass incarceration"), ("Des procureurs élus et des peines automatiques remplissent les prisons depuis les années 1970.", "Elected prosecutors and automatic sentences have filled the prisons since the 1970s.")),
    (("Une justice inégale", "Unequal justice"), ("La couleur de peau et l'argent pèsent : caution, avocat, plaider-coupable, peine de mort.", "Skin colour and money weigh heavily: bail, lawyers, plea deals, the death penalty.")),
    (("Une colère, peu de réformes", "Anger, few reforms"), ("Après George Floyd, des millions de gens manifestent, mais le Congrès ne vote aucune loi.", "After George Floyd, millions of people march, but Congress passes no law.")),
  ]),
)

CHAPS = [
  chap(("Le pays qui enferme le plus", "The country that locks up the most"),
    [sub(T, 0, 0),
     sub(T, 0, 1),
     sub(T, 0, 2)],
    [side(T, 0, 0), side(T, 0, 1), side(T, 0, 2)],
    ("La justice dépend surtout des États, avec des procureurs élus : être « dur contre le crime » rapporte des voix.", "Justice depends mainly on the states, with elected prosecutors: being “tough on crime” wins votes.")),
  chap(("La guerre contre la drogue remplit les prisons", "The war on drugs fills the prisons"),
    [sub(T, 1, 0),
     sub(T, 1, 1),
     sub(T, 2, 0)],
    [side(T, 1, 0), side(T, 1, 1), side(T, 2, 1)],
    ("Des peines très lourdes, surtout pour le crack, remplissent les prisons et frappent d'abord les Noirs.", "Very harsh sentences, above all for crack, fill the prisons and hit Black Americans first.")),
  chap(("Une justice où l'argent compte et où l'on plaide coupable", "A justice system where money matters and people plead guilty"),
    [sub(T, 2, 1),
     sub(T, 3, 0),
     sub(T, 3, 1)],
    [side(T, 2, 0), side(T, 2, 2), side(T, 3, 0)],
    ("Sans argent, on attend son jugement en cellule ; et presque toutes les affaires se règlent par un marché.", "Without money, you await trial in a cell; and almost every case is settled by a deal.")),
  chap(("La peine de mort recule, la réforme reste timide", "The death penalty retreats, reform stays timid"),
    [sub(T, 4, 0),
     sub(T, 4, 2),
     sub(T, 5, 2)],
    [side(T, 4, 1), side(T, 4, 2), side(T, 5, 0)],
    ("Rétablie en 1976, la peine de mort se concentre dans quelques États ; au niveau fédéral, la réforme touche peu de détenus.", "Restored in 1976, the death penalty is concentrated in a few states; at federal level, reform affects few inmates.")),
  chap(("Black Lives Matter dénonce les violences policières", "Black Lives Matter denounces police violence"),
    [sub(Q, 0, 0),
     change(sub(Q, 1, 1),
      fr=("Le rapport du ministère de la Justice, publié en mars 2015 sous <strong>Eric Holder</strong>, décrit", "En août 2014, à Ferguson (Missouri), un policier tue Michael Brown, 18 ans, noir et désarmé. Le rapport du ministère de la Justice, publié en mars 2015, décrit"),
      en=("The Justice Department report, published in March 2015 under <strong>Eric Holder</strong>, describes", "In August 2014, in Ferguson (Missouri), an officer kills Michael Brown, 18, Black and unarmed. The Justice Department report, published in March 2015, describes")),
     sub(Q, 2, 2)],
    [side(Q, 0, 2), side(Q, 1, 1), side(Q, 2, 1)],
    ("Né en ligne en 2013, le mouvement montre que ces morts ne sont pas des accidents isolés, mais un système.", "Born online in 2013, the movement shows that these deaths are not isolated accidents but a system.")),
  chap(("Après 2020, le retour de balancier", "After 2020, the pendulum swings back"),
    [titre(change(sub(Q, 3, 0),
      fr=("Certains militants veulent supprimer", "En 2020, un slogan s'impose dans les cortèges : « Defund the police » (couper les fonds de la police). Certains militants veulent supprimer"),
      en=("Some activists want to abolish", "In 2020 a slogan takes over the marches: “Defund the police”. Some activists want to abolish")), ("« Defund the police » : un slogan, deux projets", "“Defund the police”: one slogan, two projects")),
     sub(Q, 4, 0),
     sub(Q, 5, 0)],
    [side(Q, 3, 0), side(Q, 4, 3), side(Q, 5, 1)],
    ("« Defund the police » divise, le Congrès ne vote rien, et l'écart entre Noirs et Blancs demeure.", "“Defund the police” divides, Congress passes nothing, and the gap between Black and white Americans remains.")),
]

MOTS = mots((T, [0, 1, 2, 3, 5]), (Q, [0, 2, 3, 7, 8]))
ARTICLE = T.ARTICLE
SOURCES = [T.SOURCES[0], T.SOURCES[1], Q.SOURCES[0]]
