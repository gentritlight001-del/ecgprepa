"""Cours complet « La City, l'économie et le « levelling up » » (fiche 17, Royaume-Uni), né de la fusion de plusieurs fiches (listes resserrées du 31 décembre 2026).

Sources : city_uk, levelling_uk (leurs pages renvoient ici ; pour corriger un fait, modifier le module source puis reconstruire).
Construit par `python3 outils/civi-express/cours/bati.py city_levelling_uk`.
"""
import city_uk as V
import levelling_uk as N
from fusion import chap, sub, side, mots, plus, change, titre

META = dict(V.META, fichier="la-city-l-economie-et-le-levelling-up", dossier="royaume-uni", fil=("Royaume-Uni", "City, économie et « levelling up »"),
  titre=("La City, l'économie et le « levelling up » · Civilisation anglophone", "The City, the economy and “levelling up” · English-speaking civilisation"),
  og="La City, l'économie et le « levelling up »",
  desc="Cours complet : Banque d'Angleterre, Big Bang, Libor, mini-budget de 2022, passeport européen, Northern Powerhouse, levelling up, HS2 et réforme de Burnham, avec 10 mots pour ta copie. En français et en anglais.")

HERO = dict(V.HERO, h1size=57,
  kick=("Civilisation anglophone · Royaume-Uni · Fiche 17", "Civilisation · United Kingdom · Fiche 17"),
  h1=("La City, l'économie<br>et le « levelling up »", "The City, the economy<br>and “levelling up”"),
  chapo=("Le Royaume-Uni vit avec deux économies : la <strong>City</strong> de Londres, l'une des premières places financières du monde, et des <strong>régions</strong> du Nord que l'industrie a quittées. Le Brexit a affaibli la première, le « <strong>levelling up</strong> » n'a pas relevé les secondes. Ce cours explique ce déséquilibre, et ce que Burnham veut y changer.", "The United Kingdom lives with two economies: the <strong>City</strong> of London, one of the world's leading financial centres, and northern <strong>regions</strong> that industry has left. Brexit has weakened the first, “<strong>levelling up</strong>” has not raised the second. This course explains this imbalance, and what Burnham wants to change."),
  ess=(("L'essentiel en 3 idées", "The key points in 3 ideas"), [
    (("Une finance puissante et fragile", "Powerful, fragile finance"), ("Le Big Bang de 1986 ouvre la City au monde ; 2008 et 2022 en montrent les risques.", "The Big Bang of 1986 opens the City to the world; 2008 and 2022 show the risks.")),
    (("Un fossé vieux d'un siècle", "A century-old gap"), ("Depuis les années 1930, l'État aide le Nord sans combler l'écart avec Londres.", "Since the 1930s the state has helped the North without closing the gap with London.")),
    (("Des promesses à tenir", "Promises to keep"), ("Après l'échec du levelling up, Burnham mise sur les maires et leur part de l'impôt.", "After the failure of levelling up, Burnham bets on mayors and their share of taxes.")),
  ]),
)

CHAPS = [
  chap(("La City, cœur ancien de l'économie", "The City, the economy's old heart"),
    [sub(V, 0, 0),
     sub(V, 1, 0),
     sub(V, 1, 2)],
    [side(V, 0, 0), side(V, 0, 1), side(V, 1, 2)],
    ("Née pour prêter au roi en 1694, la City s'ouvre au monde avec le Big Bang de 1986.", "Born to lend to the king in 1694, the City opens to the world with the Big Bang of 1986.")),
  chap(("La finance perd la confiance du pays", "Finance loses the country's trust"),
    [sub(V, 2, 0),
     sub(V, 2, 1),
     sub(V, 4, 0)],
    [side(V, 2, 0), side(V, 2, 1), side(V, 4, 0)],
    ("Taux truqués, crise de 2008, mini-budget de 2022 : la puissance de la City est aussi une fragilité.", "Rigged rates, the 2008 crisis, the 2022 mini-budget: the City's power is also a weakness.")),
  chap(("Le Brexit affaiblit Londres, sans la détrôner", "Brexit weakens London, without dethroning it"),
    [sub(V, 3, 0),
     sub(V, 3, 1),
     change(sub(V, 5, 1),
      fr=("Malgré ces réformes, les sociétés cotées continuent de partir.", "Londres perd aussi des sociétés cotées, année après année."),
      en=("Despite these reforms, listed companies keep leaving.", "London is also losing listed companies, year after year."))],
    [side(V, 3, 1), side(V, 3, 2), side(V, 5, 0)],
    ("La City a perdu son passeport européen et des entreprises quittent sa Bourse, mais elle reste une place mondiale.", "The City has lost its European passport and companies are leaving its stock exchange, but it remains a world centre.")),
  chap(("Un pays coupé entre Londres et le Nord", "A country split between London and the North"),
    [sub(N, 0, 0),
     sub(N, 1, 0),
     sub(N, 1, 1)],
    [side(N, 0, 0), side(N, 1, 1), side(N, 1, 2)],
    ("Le fossé date des années 1930 ; en 2014, Osborne mise sur les grandes villes du Nord et leurs maires.", "The gap dates from the 1930s; in 2014 Osborne bets on the big northern cities and their mayors.")),
  chap(("Le « levelling up », une promesse déçue", "“Levelling up”, a broken promise"),
    [sub(N, 2, 0),
     sub(N, 2, 1),
     change(sub(N, 3, 1),
      fr=("du tronçon de la HS2 entre Birmingham et Manchester.", "du tronçon nord de la HS2, la ligne à grande vitesse qui devait relier Londres à Manchester."),
      en=("of the HS2 section between Birmingham and Manchester.", "of the northern section of HS2, the high-speed line meant to link London to Manchester."))],
    [side(N, 2, 0), side(N, 2, 1), side(N, 3, 2)],
    ("Johnson promet de relever les régions, mais les fonds suivent la politique et la ligne HS2 s'arrête à Birmingham.", "Johnson promises to raise the regions, but the money follows politics and the HS2 line stops at Birmingham.")),
  chap(("2026 : Burnham, la finance et le Nord", "2026: Burnham, finance and the North"),
    [sub(V, 5, 2),
     sub(N, 5, 0),
     sub(N, 5, 1)],
    [side(V, 5, 2), side(N, 5, 0), side(N, 5, 1)],
    ("Un Premier ministre venu du Nord taxe les banques et veut rééquilibrer le pays ; l'avance de Londres reste énorme.", "A prime minister from the North taxes the banks and wants to rebalance the country; London's lead remains huge.")),
]

MOTS = mots((V, [0, 1, 2, 6, 7]), (N, [0, 1, 3, 5, 6]))
ARTICLE = V.ARTICLE
SOURCES = [V.SOURCES[0], V.SOURCES[1], N.SOURCES[1]]
