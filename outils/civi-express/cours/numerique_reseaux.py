"""Cours complet « Les géants du numérique et les réseaux sociaux » (fiche 22, États-Unis), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : gafam, reseaux (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py numerique_reseaux`.
"""
import gafam as G
import reseaux as R
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(G.META, fichier="les-geants-du-numerique-et-les-reseaux-sociaux", dossier="etats-unis", fil=("États-Unis", "Géants du numérique et réseaux sociaux"),
  titre=("Les géants du numérique et les réseaux sociaux · Civilisation anglophone", "Tech giants and social media · English-speaking civilisation"),
  og="Les géants du numérique et les réseaux sociaux",
  desc="Cours complet : Silicon Valley, effet de réseau, publicité ciblée, antitrust, Union européenne, section 230, TikTok et procès de l'addiction, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(G.HERO, h1size=54,
  kick=("Civilisation anglophone · États-Unis · Fiche 22", "Civilisation · United States · Fiche 22"),
  h1=("Les géants du numérique<br>et les réseaux sociaux", "Tech giants<br>and social media"),
  chapo=("Google, Meta, Apple, Amazon : une poignée d'<strong>entreprises américaines</strong> tiennent les portes d'Internet et vivent de nos données. Leurs <strong>réseaux sociaux</strong> captent l'attention, arbitrent le débat politique et inquiètent les parents. Les juges et l'Europe tentent de les limiter ; Washington les défend. Ce cours explique d'où vient leur puissance, et qui peut la contrôler.", "Google, Meta, Apple, Amazon: a handful of <strong>American companies</strong> hold the gates of the internet and live off our data. Their <strong>social media</strong> capture attention, referee political debate and worry parents. Judges and Europe try to rein them in; Washington defends them. This course explains where their power comes from, and who can control it."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Un seul gagnant par marché", "One winner per market"), ("L'effet de réseau et les rachats de rivaux créent des quasi-monopoles.", "Network effects and buying out rivals create near-monopolies.")),
    (("L'utilisateur est le produit", "The user is the product"), ("Tout est conçu pour retenir l'attention et la vendre aux annonceurs.", "Everything is designed to hold attention and sell it to advertisers.")),
    (("Des contre-pouvoirs hésitants", "Hesitant checks"), ("Procès pour monopole, amendes européennes, jurys sur l'addiction : on punit sans démanteler.", "Monopoly trials, European fines, juries on addiction: punishment without break-up.")),
  ]),
)

CHAPS = [
  chap(("Pourquoi les géants sont américains", "Why the giants are American"),
    [sub(G, 0, 1),
     sub(G, 0, 2),
     sub(G, 1, 0)],
    [side(G, 0, 1), side(G, 1, 0)],
    ("L'État, l'université et le capital-risque ont créé la Silicon Valley ; l'effet de réseau fait qu'un seul gagne.", "The state, universities and venture capital created Silicon Valley; the network effect leaves a single winner.")),
  chap(("Racheter ses rivaux, vendre notre attention", "Buying rivals, selling our attention"),
    [sub(G, 1, 1),
     sub(G, 2, 0),
     sub(G, 2, 1)],
    [side(G, 1, 2), side(G, 2, 0), side(G, 2, 1)],
    ("Les géants rachètent les concurrents et vivent de la publicité, donc de nos données.", "The giants buy up competitors and live off advertising, and so off our data.")),
  chap(("Les juges et l'Europe essaient de les limiter", "Judges and Europe try to rein them in"),
    [sub(G, 3, 1),
     sub(G, 4, 0),
     sub(G, 4, 1)],
    [side(G, 4, 0), side(G, 4, 1)],
    ("Google est jugé en monopole mais n'est pas démantelé ; l'Europe régule, et Washington la menace.", "Google is ruled a monopoly but is not broken up; Europe regulates, and Washington threatens it.")),
  chap(("Les réseaux sociaux : irresponsables et addictifs", "Social media: unaccountable and addictive"),
    [sub(R, 0, 0),
     sub(R, 1, 0),
     sub(R, 1, 1)],
    [side(R, 0, 1), side(R, 0, 2), side(R, 1, 0)],
    ("Une loi de 1996 les protège des procès, et leurs algorithmes privilégient ce qui fait réagir.", "A 1996 law shields them from lawsuits, and their algorithms favour whatever provokes a reaction.")),
  chap(("Une arène politique aux mains de quelques patrons", "A political arena in the hands of a few bosses"),
    [sub(R, 2, 1),
     sub(R, 2, 2),
     titre(change(sub(R, 3, 1),
      fr=("Le 24 avril 2024, une loi oblige ByteDance à vendre TikTok aux États-Unis", "TikTok appartient au chinois ByteDance, et Washington y voit un risque pour la sécurité nationale. Le 24 avril 2024, une loi oblige l'entreprise à le vendre aux États-Unis"),
      en=("On 24 April 2024 a law forces ByteDance to sell TikTok in the United States", "TikTok belongs to China's ByteDance, and Washington sees a national security risk in it. On 24 April 2024 a law forces the company to sell it in the United States")), ("TikTok : vendre ou partir", "TikTok: sell or leave"))],
    [side(R, 2, 0), side(R, 3, 1)],
    ("Un réseau peut faire taire un président ou changer de règles avec son propriétaire ; TikTok en fait une affaire d'État.", "A platform can silence a president or change its rules with its owner; TikTok turns it into a matter of state.")),
  chap(("Protéger les jeunes : le grand procès", "Protecting the young: the big trial"),
    [sub(R, 4, 1),
     sub(R, 5, 0),
     sub(R, 5, 2)],
    [side(R, 4, 0), side(R, 4, 1), side(R, 5, 2)],
    ("Des jurys condamnent Meta et des États légifèrent, mais le Congrès hésite entre protection et liberté d'expression.", "Juries find against Meta and states legislate, but Congress hesitates between protection and free speech.")),
]

MOTS = mots((G, [0, 2, 3, 5, 7, 8]), (R, [2, 5, 7, 9]))
ARTICLE = G.ARTICLE
SOURCES = [G.SOURCES[0], R.SOURCES[1], R.SOURCES[2]]
