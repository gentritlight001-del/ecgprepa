"""Cours complet « La politique étrangère et le soft power » (fiche 26, États-Unis), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : politique, softpower, guerrefroide (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py monde_softpower`.
"""
import politique as P
import softpower as S
import guerrefroide as W
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(P.META, fichier="la-politique-etrangere-et-le-soft-power", dossier="etats-unis", fil=("États-Unis", "La politique étrangère et le soft power"),
  titre=("La politique étrangère et le soft power · Civilisation anglophone", "Foreign policy and soft power · English-speaking civilisation"),
  og="La politique étrangère et le soft power",
  desc="Cours complet : isolationnisme, OTAN, guerre froide, guerre du Golfe, capture de Maduro, America First, Ukraine, soft power, USAID et image du pays, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(P.HERO, h1size=57,
  kick=("Civilisation anglophone · États-Unis · Fiche 26", "Civilisation · United States · Fiche 26"),
  h1=("La politique étrangère<br>et le soft power", "Foreign policy<br>and soft power"),
  chapo=("Repli ou engagement ? Depuis 1941, les États-Unis ont choisi de mener le monde : <strong>OTAN</strong>, guerre froide, interventions. Leur force n'est pas que militaire : leur culture et leurs universités <strong>attirent</strong>. Avec « <strong>America First</strong> », Washington fait payer ses alliés et démonte une partie de cette influence. Ce cours explique les deux visages de la puissance américaine.", "Withdrawal or commitment? Since 1941 the United States has chosen to lead the world: <strong>NATO</strong>, the Cold War, interventions. Its strength is not only military: its culture and universities <strong>attract</strong>. With “<strong>America First</strong>”, Washington makes its allies pay and dismantles part of that influence. This course explains the two faces of American power."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("De l'isolement au leadership", "From isolation to leadership"), ("Pearl Harbor puis la guerre froide font des États-Unis le chef du camp occidental.", "Pearl Harbor and then the Cold War make the United States the leader of the Western camp.")),
    (("Des alliés devenus clients", "Allies turned into customers"), ("Trump marchande la protection américaine, de l'Ukraine à l'OTAN.", "Trump bargains over American protection, from Ukraine to NATO.")),
    (("Une séduction qui faiblit", "A fading appeal"), ("Hollywood attire toujours, mais l'image du pays passe derrière celle de la Chine.", "Hollywood still attracts, but the country's image falls behind China's.")),
  ]),
)

CHAPS = [
  chap(("Du repli à la garantie de l'OTAN", "From withdrawal to the NATO guarantee"),
    [sub(P, 0, 0),
     sub(P, 0, 2),
     sub(P, 1, 0)],
    [side(P, 0, 0), side(P, 1, 1)],
    ("Longtemps à l'écart du monde, l'Amérique s'engage après Pearl Harbor et promet de défendre l'Europe.", "Long aloof from the world, America commits itself after Pearl Harbor and promises to defend Europe.")),
  chap(("La guerre froide fait une superpuissance", "The Cold War makes a superpower"),
    [sub(W, 0, 1),
     sub(W, 2, 1),
     sub(W, 5, 1)],
    [side(W, 0, 0), side(W, 2, 1), side(W, 5, 0)],
    ("De 1947 à 1991, contenir l'URSS sert de boussole ; sa chute laisse les États-Unis seuls au sommet.", "From 1947 to 1991 containing the USSR is the compass; its fall leaves the United States alone at the top.")),
  chap(("Gendarme et médiateur du monde", "The world's policeman and mediator"),
    [sub(P, 2, 0),
     sub(P, 2, 2),
     titre(change(sub(P, 3, 2),
      fr=("le retour de la logique de la <strong>doctrine Monroe</strong>.", "le retour de la <strong>doctrine Monroe</strong>, qui depuis 1823 réserve le continent à l'influence américaine."),
      en=("the return of the logic of the <strong>Monroe doctrine</strong>.", "the return of the <strong>Monroe doctrine</strong>, which since 1823 has reserved the continent for American influence.")), ("2026 : la capture de Maduro rappelle la doctrine Monroe", "2026: the capture of Maduro recalls the Monroe doctrine"))],
    [side(P, 3, 0), side(P, 3, 1), side(P, 3, 2)],
    ("Guerre du Golfe, accords au Moyen-Orient, capture de Maduro : Washington intervient, surtout dans son voisinage.", "Gulf War, Middle East accords, capture of Maduro: Washington intervenes, above all in its neighbourhood.")),
  chap(("« America First » : l'allié devient un client", "“America First”: the ally becomes a customer"),
    [sub(P, 4, 0),
     sub(P, 4, 1),
     sub(P, 5, 1)],
    [side(P, 4, 0), side(P, 5, 0)],
    ("Trump fait payer la protection américaine ; la plupart des Américains préfèrent un leadership partagé.", "Trump charges for American protection; most Americans prefer shared leadership.")),
  chap(("Le soft power : séduire plutôt que contraindre", "Soft power: attracting rather than coercing"),
    [sub(S, 0, 0),
     sub(S, 1, 0),
     sub(S, 2, 0)],
    [side(S, 1, 0), side(S, 2, 0)],
    ("Cinéma, musique, universités : la société américaine attire le monde, et l'État s'en est servi contre l'URSS.", "Films, music, universities: American society attracts the world, and the state used it against the USSR.")),
  chap(("Une influence qui s'abîme vite", "An influence that fades fast"),
    [sub(S, 3, 0),
     sub(S, 4, 0),
     sub(S, 4, 2)],
    [side(S, 3, 0), side(S, 4, 1)],
    ("Depuis 2025, l'aide et les radios sont démantelées, et l'image du pays recule derrière celle de la Chine.", "Since 2025 aid and radio stations have been dismantled, and the country's image has fallen behind China's.")),
]

MOTS = mots((P, [0, 2, 3, 4, 5, 6]), (S, [0, 2, 5, 9]))
ARTICLE = P.ARTICLE
SOURCES = [P.SOURCES[0], P.SOURCES[2], S.SOURCES[2]]
