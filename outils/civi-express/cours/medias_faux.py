"""Cours complet « Les médias et les fausses informations » (fiche 23, États-Unis), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : medias, fausses (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py medias_faux`.
"""
import medias as M
import fausses as F
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(M.META, fichier="les-medias-et-les-fausses-informations", dossier="etats-unis", fil=("États-Unis", "Médias et fausses informations"),
  titre=("Les médias et les fausses informations · Civilisation anglophone", "The media and fake news · English-speaking civilisation"),
  og="Les médias et les fausses informations",
  desc="Cours complet : doctrine d'équité, Fox News, affaire Dominion, déserts d'information, presse jaune, diffamation, trolls russes, vaccins et fin de la vérification des faits, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(M.HERO, h1size=52,
  kick=("Civilisation anglophone · États-Unis · Fiche 23", "Civilisation · United States · Fiche 23"),
  h1=("Les médias et<br>les fausses informations", "The media<br>and fake news"),
  chapo=("Dans les années 1960, tout le pays regardait les trois mêmes chaînes ; aujourd'hui, chaque camp a la <strong>sienne</strong>, et à peine un tiers des Américains font confiance aux <strong>médias</strong>. Dans ce vide, les <strong>fausses informations</strong> prospèrent, protégées par le Premier amendement. Ce cours explique comment un pays perd ses faits communs.", "In the 1960s the whole country watched the same three channels; today each camp has its <strong>own</strong>, and barely a third of Americans trust the <strong>media</strong>. In that gap, <strong>fake news</strong> thrives, protected by the First Amendment. This course explains how a country loses its shared facts."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("La fin de l'information commune", "The end of shared news"), ("Sans doctrine d'équité, les chaînes partisanes parlent chacune à leur public.", "Without the fairness doctrine, partisan channels each speak to their own audience.")),
    (("Une presse affaiblie", "A weakened press"), ("Journaux locaux fermés, propriétaires prudents, confiance au plus bas.", "Closed local papers, cautious owners, trust at rock bottom.")),
    (("Le faux sans arbitre", "Fake news without a referee"), ("Trolls russes, rumeurs sur les vaccins : vérifier les faits passe désormais pour de la censure.", "Russian trolls, vaccine rumours: fact-checking now passes for censorship.")),
  ]),
)

CHAPS = [
  chap(("De l'information commune aux médias partisans", "From shared news to partisan media"),
    [sub(M, 0, 0),
     sub(M, 0, 2),
     sub(M, 1, 0)],
    [side(M, 0, 0), side(M, 0, 2), side(M, 1, 2)],
    ("Tant que l'État imposait l'équilibre, tout le pays écoutait les mêmes voix ; en 1987, la règle disparaît.", "As long as the state required balance, the whole country heard the same voices; in 1987 the rule goes.")),
  chap(("Chaque camp a sa chaîne", "Each camp has its channel"),
    [sub(M, 2, 0),
     sub(M, 2, 1),
     sub(M, 2, 2)],
    [side(M, 2, 0), side(M, 2, 1)],
    ("Fox News et MS NOW disent à leur public ce qu'il veut entendre ; l'affaire Dominion l'a prouvé devant un juge.", "Fox News and MS NOW tell their audiences what they want to hear; the Dominion case proved it before a judge.")),
  chap(("Une presse affaiblie et sous pression", "A press weakened and under pressure"),
    [sub(M, 3, 0),
     sub(M, 4, 0),
     sub(M, 5, 1)],
    [side(M, 3, 0), side(M, 4, 1), side(M, 5, 2)],
    ("La confiance s'effondre, les journaux locaux ferment et les propriétaires ménagent le pouvoir.", "Trust collapses, local papers close and owners humour those in power.")),
  chap(("Mentir : une vieille affaire, rarement punie", "Lying: an old business, rarely punished"),
    [sub(F, 0, 1),
     sub(F, 1, 0),
     sub(F, 1, 2)],
    [side(F, 0, 0), side(F, 0, 2), side(F, 1, 1)],
    ("Le faux est aussi vieux que la presse américaine, et le Premier amendement protège même le mensonge, sauf diffamation.", "Fake news is as old as the American press, and the First Amendment protects even lies, short of defamation.")),
  chap(("Le mensonge devient une arme", "Lies become a weapon"),
    [sub(F, 2, 0),
     sub(F, 2, 1),
     sub(F, 3, 1)],
    [side(F, 2, 0), side(F, 2, 1), side(F, 3, 2)],
    ("Une usine à trolls russe vise l'élection de 2016 ; en 2025, le doute vient des autorités de santé elles-mêmes.", "A Russian troll farm targets the 2016 election; in 2025 doubt comes from the health authorities themselves.")),
  chap(("Qui a le droit de trier le vrai du faux ?", "Who gets to sort truth from falsehood?"),
    [sub(F, 4, 0),
     sub(F, 4, 1),
     sub(F, 5, 1)],
    [side(F, 4, 0), side(F, 4, 1), side(F, 5, 1)],
    ("Vérifier les faits passe désormais pour de la censure : Meta et Washington y ont renoncé.", "Fact-checking now passes for censorship: Meta and Washington have given it up.")),
]

MOTS = mots((M, [0, 2, 5, 6, 8]), (F, [1, 2, 4, 5, 6]))
ARTICLE = M.ARTICLE
SOURCES = [M.SOURCES[0], M.SOURCES[2], F.SOURCES[0]]
