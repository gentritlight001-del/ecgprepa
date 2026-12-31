"""Cours complet « Le rêve américain et les inégalités » (fiche 10, États-Unis), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : reve, pauvrete (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py reve_inegalites`.
"""
import reve as R
import pauvrete as W
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(R.META, fichier="le-reve-americain-et-les-inegalites", dossier="etats-unis", fil=("États-Unis", "Le rêve américain et les inégalités"),
  titre=("Le rêve américain et les inégalités · Civilisation anglophone", "The American dream and inequality · English-speaking civilisation"),
  og="Le rêve américain et les inégalités",
  desc="Cours complet : self-made man, banlieue et redlining, panne de l'ascenseur social, travailleurs pauvres, aide sociale et concentration des richesses, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(R.HERO, h1size=69,
  kick=("Civilisation anglophone · États-Unis · Fiche 10", "Civilisation · United States · Fiche 10"),
  h1=("Le rêve américain<br>et les inégalités", "The American dream<br>and inequality"),
  chapo=("Le <strong>rêve américain</strong> promet à chacun de réussir par son travail. Mais l'ascenseur social ralentit, des gens qui travaillent restent pauvres, et la richesse n'a jamais été aussi <strong>concentrée</strong>. Ce cours confronte la promesse aux faits, et les réponses opposées des deux camps.", "The <strong>American dream</strong> promises that anyone can succeed through work. But the social elevator is slowing, people who work stay poor, and wealth has never been so <strong>concentrated</strong>. This course sets the promise against the facts, and against the opposing answers of the two camps."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Une promesse d'égalité des chances", "A promise of equal opportunity"), ("Le mythe du self-made man fait accepter les inégalités : qui échoue n'aurait pas assez travaillé.", "The self-made man myth makes inequality acceptable: whoever fails supposedly did not work hard enough.")),
    (("Un ascenseur en panne", "A broken elevator"), ("Un enfant sur deux ne fait plus mieux que ses parents, et la maison devient inaccessible.", "One child in two no longer does better than their parents, and buying a home is out of reach.")),
    (("Aider les pauvres, mais sous condition", "Helping the poor, with conditions"), ("L'aide publique marche, mais elle reste soupçonnée et dépend de plus en plus du travail.", "Public aid works, but it remains under suspicion and depends more and more on work.")),
  ]),
)

CHAPS = [
  chap(("Une promesse : chacun peut réussir", "A promise: anyone can succeed"),
    [sub(R, 0, 0),
     change(sub(R, 1, 0),
      fr=("a fixé le mythe dans", "a fixé le mythe du <em>self-made man</em> dans"),
      en=("fixed the myth in", "fixed the myth of the self-made man in")),
     sub(R, 1, 2)],
    [side(R, 0, 0), side(R, 1, 0), side(R, 1, 2), side(R, 1, 3)],
    ("Le rêve américain promet un départ équitable ; il fait aussi porter à chacun la responsabilité de son échec.", "The American dream promises a fair start; it also makes everyone responsible for their own failure.")),
  chap(("La maison de banlieue, un rêve réservé aux Blancs", "The suburban home, a dream for whites only"),
    [sub(R, 2, 0),
     sub(R, 2, 1),
     sub(R, 2, 2)],
    [side(R, 2, 0), side(R, 2, 1), side(R, 2, 2)],
    ("Après 1945, l'État finance la maison individuelle de la classe moyenne, mais en exclut les Noirs.", "After 1945 the state funds the middle-class family home, but shuts Black Americans out.")),
  chap(("L'ascenseur social ralentit", "The social elevator slows down"),
    [sub(R, 3, 0),
     sub(R, 3, 1),
     sub(R, 4, 0)],
    [side(R, 3, 0), side(R, 3, 1), side(R, 4, 2)],
    ("Un enfant n'a plus qu'une chance sur deux de faire mieux que ses parents, et devenir propriétaire arrive bien plus tard.", "A child now has only an even chance of doing better than their parents, and buying a home comes much later.")),
  chap(("Un pays riche qui a des travailleurs pauvres", "A rich country with working poor"),
    [sub(W, 0, 0),
     sub(W, 1, 0),
     sub(W, 1, 1)],
    [side(W, 0, 0), side(W, 0, 1), side(W, 1, 1)],
    ("La pauvreté devient une affaire d'État en 1964, mais elle touche encore beaucoup de gens qui travaillent.", "Poverty becomes a matter of state in 1964, but it still affects many people who work.")),
  chap(("L'aide aux pauvres, toujours soupçonnée", "Aid to the poor, always under suspicion"),
    [change(sub(W, 2, 1),
      fr=("L'aide aux pauvres, elle, est regardée", "L'aide aux pauvres est regardée"),
      en=("Help for the poor, by contrast, is viewed", "Help for the poor is viewed")),
     change(sub(W, 3, 1),
      fr=("rend le crédit entièrement remboursable", "rend le crédit d'impôt pour enfant entièrement remboursable"),
      en=("makes the credit fully refundable", "makes the child tax credit fully refundable")),
     titre(change(sub(W, 4, 2),
      fr=("généralise cette logique : dès 2027", "généralise l'obligation de travailler pour être aidé : dès 2027"),
      en=("generalises this logic: from 2027", "generalises the duty to work in order to be helped: from 2027")), ("La loi de 2025 exige la preuve du travail", "The 2025 law demands proof of work"))],
    [side(W, 2, 3), side(W, 3, 1), side(W, 4, 0)],
    ("Quand l'État verse de l'argent, la pauvreté des enfants recule ; mais l'aide dépend désormais de la preuve du travail.", "When the state hands out money, child poverty falls; but aid now depends on proof of work.")),
  chap(("Des inégalités record, deux réponses", "Record inequality, two answers"),
    [sub(W, 5, 0),
     sub(R, 5, 0),
     sub(W, 5, 2)],
    [side(W, 5, 0), side(R, 5, 0), side(R, 5, 2)],
    ("Les républicains misent sur le capital donné à chacun, des démocrates comme Mamdani sur l'impôt des plus riches.", "Republicans bet on capital for everyone, Democrats such as Mamdani on taxing the rich.")),
]

MOTS = mots((R, [0, 1, 2, 3, 7]), (W, [0, 1, 4, 6, 8]))
ARTICLE = R.ARTICLE
SOURCES = [W.SOURCES[2], R.SOURCES[0], R.SOURCES[2]]
