from tab import *
B = '#1f5fa8'; BP = '#cfe0f3'
g3 = lambda x: 0 if x <= 0 else x * x * math.exp(-x) / 2

ouverture = r'''<div style="display: flex; gap: 60px; align-items: stretch; padding-bottom: 30px; border-bottom: 1.5px solid #e4dccd">
  <div style="flex: 1; display: flex; flex-direction: column; gap: 22px">
    <div style="display: flex; align-items: center; gap: 20px"><span class="sans" style="font-size: 64px; font-weight: 800; color: #a51d2d; line-height: 1">03</span><span class="lab" style="color: #14315c; font-size: 17px">Le grand tableau · Maths 2e année<br>Tout le chapitre, et la colle 9 pas à pas</span></div>
    <h1 class="sans" style="margin: 0; font-size: 104px; line-height: 1; font-weight: 800; color: #14315c">Variables aléatoires<br>à densité</h1>
    <span class="lab" style="color: #a51d2d; font-size: 16px; margin-top: 8px">Le problème du chapitre</span>
    <p style="font-size: 30px; line-height: 1.45">Une durée, une taille, une erreur de mesure prennent <b>toutes</b> les valeurs d'un intervalle. Chaque valeur, prise seule, a une probabilité <b>nulle</b>. Comment calculer une probabilité, alors&nbsp;?</p>
    <p style="font-size: 30px; line-height: 1.45; color: #14315c"><b>La réponse :</b> on remplace les sommes de la première année par des <b>aires sous une courbe</b>. La courbe s'appelle une densité.</p>
  </div>
  <div class="carte" style="width: 760px; flex-shrink: 0; gap: 16px; padding: 30px 34px">
    <span class="lab" style="color: #14315c; font-size: 16px">Le chapitre en 5 parties</span>
    <div class="sans" style="display: flex; gap: 16px; align-items: baseline; font-size: 23px"><b style="color: #1f5fa8; width: 26px">1</b><span><b>Densité</b> : les probabilités deviennent des aires</span></div>
    <div class="sans" style="display: flex; gap: 16px; align-items: baseline; font-size: 23px"><b style="color: #b45a14; width: 26px">2</b><span><b>Quatre lois</b> : uniforme, exponentielle, gamma, normale<br><span style="font-size: 18px; color: #5b6470">avec les exercices 1, 2 et 3 de la colle</span></span></div>
    <div class="sans" style="display: flex; gap: 16px; align-items: baseline; font-size: 23px"><b style="color: #6b4fa0; width: 26px">3</b><span><b>Espérance</b> et théorème de transfert<br><span style="font-size: 18px; color: #5b6470">avec les exercices 4 et 5 de la colle</span></span></div>
    <div class="sans" style="display: flex; gap: 16px; align-items: baseline; font-size: 23px"><b style="color: #2f7d4a; width: 26px">4</b><span><b>Variance</b> et Koenig-Huygens</span></div>
    <div class="sans" style="display: flex; gap: 16px; align-items: baseline; font-size: 23px"><b style="color: #c62839; width: 26px">5</b><span><b>Loi normale</b> et transformation affine</span></div>
    <span class="lab" style="color: #14315c; font-size: 14px; margin-top: 10px; padding-top: 14px; border-top: 1px solid #e4dccd">Comment lire le tableau</span>
    <div class="sans" style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px 18px; font-size: 17px">
      <span style="border-left: 5px solid #c9d9ee; padding-left: 10px">Définition</span><span style="border-left: 5px solid #1f5fa8; padding-left: 10px">Théorème (cadre épais)</span>
      <span style="border-left: 5px solid #efd3b8; padding-left: 10px">Exemple résolu en 3 étapes</span><span style="border-left: 5px solid #d6dbe2; padding-left: 10px">Démonstration</span>
      <span style="border-left: 5px solid #d9cdeb; padding-left: 10px">Méthode</span><span style="border-left: 5px solid #14315c; padding-left: 10px">À retenir</span>
    </div>
  </div>
</div>'''

doc1 = doc(1, "Une probabilité, c'est une aire", graphe([(g3, B, 4, None)], (0, 10), (0, .3), W=1000, H=380,
  aires=[(g3, 1.5, 3.6, BP)], ticks=[(1.5, 'a'), (3.6, 'b')],
  labels=[(4.6, .25, r'aire colorée \(= \mathbb{P}(a \leq X \leq b) = \int_a^b f\)', NAVY, 22), (6.6, .085, r'courbe de \(f\)', B, 22)]) +
  '<p class="pt" style="color: #5b6470">La courbe ne donne pas une probabilité : il faut choisir un intervalle et regarder l\'aire au-dessus de lui.</p>', flex=True)

def mini(h, t):
    return f'<div style="display: flex; flex-direction: column; align-items: center; gap: 4px">' + graphe([(g3, B, 3, None)], (0, 8), (0, .3), W=300, H=170, aires=[(g3, 2, 2 + h, BP)]) + f'<span class="sans" style="font-size: 18px">{t}</span></div>'
doc2 = doc(2, "Un point n'a pas d'aire", '<div style="display: flex; justify-content: space-between">' +
  mini(1.6, r'\([a, a + 1{,}6]\) : aire \(\approx 0{,}37\)') + mini(.5, r'\([a, a + 0{,}5]\) : aire \(\approx 0{,}13\)') + mini(.02, r'\([a, a]\) : aire \(= 0\)') +
  '</div><p class="pt" style="color: #5b6470">On resserre l\'intervalle autour de \\(a = 2\\) : l\'aire fond jusqu\'à 0.</p>', flex=True)

unif = lambda x: .5 if 1 <= x <= 3 else 0
expo = lambda x: 0 if x < 0 else 1.5 * math.exp(-1.5 * x)
doc3 = doc(3, 'Les deux premiers exemples', '<div style="display: flex; justify-content: space-around">' +
  graphe([(unif, B, 4, None)], (-.5, 4.5), (0, .8), W=470, H=250, ticks=[(1, 'a'), (3, 'b')], yticks=[(.5, r'\tfrac{1}{b-a}')], vlignes=[1, 3], labels=[(3.2, .62, r'\(f\)', B, 22)]) +
  graphe([(expo, '#a51d2d', 4, None)], (-.5, 4.5), (0, 1.7), W=470, H=250, yticks=[(1.5, r'\alpha')], labels=[(.5, 1.35, r'\(g\)', '#a51d2d', 22)]) +
  '</div><p class="pt" style="color: #5b6470">À gauche, un plateau : la masse est répartie également sur \\([a, b]\\). À droite, la masse est concentrée près de 0, puis s\'épuise.</p>', flex=True)

ftrou = lambda x: 0 if x < 0 else 1 / (2 * math.sqrt(x)) if 0 < x <= 1 else (None if x == 0 else 0)
ff = lambda x: 1 if 0 <= x <= 1 else 0
doc5 = doc(5, 'La densité de \\(X = U^2\\)', graphe([(lambda x: None if x <= 0.002 else (1 / (2 * math.sqrt(x)) if x <= 1 else 0), B, 4, None), (ff, '#8a95a1', 2.5, '8 6')], (-.4, 1.6), (0, 3.2), W=900, H=330,
  ticks=[(1, '1')], yticks=[(1, '1')], labels=[(.12, 2.7, r'\(f_X(x) = \frac{1}{2\sqrt{x}}\)', B, 22), (1.05, 1.25, r'\(f_U\)', '#8a95a1', 20)]) +
  '<p class="pt" style="color: #5b6470">Élever au carré tasse les valeurs vers 0 (\\(0{,}3^2 = 0{,}09\\)) : la densité de \\(U^2\\) monte vers l\'infini près de 0, mais son aire reste égale à 1.</p>', flex=True)

fx = lambda x: g3(x + 2.5)
doc6 = doc(6, 'La densité de \\(-X\\) : un miroir', graphe([(lambda x: g3(x), B, 4, None), (lambda x: g3(-x), '#a51d2d', 4, '9 6')], (-9, 9), (0, .3), W=900, H=300,
  labels=[(3.5, .26, r'\(f_X\)', B, 22), (-8.8, .285, r'\(f_{-X}(x) = f_X(-x)\)', '#a51d2d', 20)]) +
  '<p class="pt" style="color: #5b6470">Changer \\(X\\) en \\(-X\\) retourne la courbe autour de l\'axe des ordonnées.</p>', flex=True)

F3 = lambda x: Gcdf3(x)
doc4 = doc(4, "L'aire en haut, c'est la hauteur en bas", graphe([(g3, B, 4, None)], (-1, 10), (0, .3), W=1000, H=230, aires=[(g3, -1, 3.2, BP)], vlignes=[3.2],
  labels=[(.6, .1, r'aire \(= F_X(x)\)', NAVY, 20), (8, .16, r'\(f_X\)', B, 22)]) +
  graphe([(F3, '#a51d2d', 4, None)], (-1, 10), (0, 1.12), W=1000, H=230, ticks=[(3.2, 'x')], yticks=[(1, '1')], hlignes=[1], vlignes=[3.2], points=[(3.2, F3(3.2), '#a51d2d')],
  labels=[(8, .82, r'\(F_X\)', '#a51d2d', 22)]) +
  '<p class="pt" style="color: #5b6470">Quand \\(x\\) avance, l\'aire grossit : \\(F_X\\) monte de 0 à 1 sans jamais sauter. Sa pente en \\(x\\) est la hauteur \\(f_X(x)\\).</p>', flex=True)

TABDISC = r"""<span class="lab" style="color: #5b6470; margin-top: 8px">Du discret au continu : ce qui change</span>
<div style="display: grid; grid-template-columns: auto minmax(0, 1fr) minmax(0, 1fr); gap: 10px 22px; font-size: 19px; align-items: baseline; background: #f7f5f0; border-radius: 10px; padding: 16px 20px">
<span></span><b class="sans" style="font-size: 16px">Variable discrète</b><b class="sans" style="font-size: 16px; color: #1f5fa8">Variable à densité</b>
<span class="sans" style="font-size: 15px; color: #5b6470">La loi</span><span>\(\mathbb{P}(X = x)\)</span><span>une densité \(f(x)\)</span>
<span class="sans" style="font-size: 15px; color: #5b6470">Le total</span><span>\(\sum_x \mathbb{P}(X = x) = 1\)</span><span>\(\int_{-\infty}^{+\infty} f = 1\)</span>
<span class="sans" style="font-size: 15px; color: #5b6470">Tomber dans \(I\)</span><span>\(\sum_{x \in I} \mathbb{P}(X = x)\)</span><span>\(\int_I f\)</span>
<span class="sans" style="font-size: 15px; color: #5b6470">L'espérance</span><span>\(\sum_x x\,\mathbb{P}(X = x)\)</span><span>\(\int_{-\infty}^{+\infty} x f(x)\,\mathrm{d}x\)</span>
</div>"""
LECT4 = r"""<span class="lab" style="color: #5b6470; margin-top: 6px">Ce que montre le doc. 4</span>
<ul class="txt"><li>\(F_X\) est <b>croissante</b> : l'aire ne peut que grossir quand \(x\) avance.</li><li>\(F_X\) va de \(0\) (en \(-\infty\)) à \(1\) (en \(+\infty\)) : l'aire totale fait 1.</li><li>\(F_X\) est <b>continue</b> : ajouter un point n'ajoute aucune aire, donc aucun saut.</li><li>\(F_X(b) - F_X(a)\) est l'aire entre \(a\) et \(b\) : une différence de deux aires.</li></ul>"""
VERIF14 = r"""<p class="txt" style="color: #2f7d4a">Vérification : \(\int_0^1 2x\,\mathrm{d}x = \big[x^2\big]_0^1 = 1\). L'aire totale fait bien 1.</p>"""
EX16 = r"""<p class="txt" style="background: #fffaf2; border-radius: 10px; padding: 14px 18px"><b>Exemple.</b> Si \(X\) a pour densité \(1\) sur \([0, 1]\), alors \(Y = 2X + 1\) a pour densité \(\frac{1}{2} f_X\big(\frac{y - 1}{2}\big)\), qui vaut \(\frac{1}{2}\) sur \([1, 3]\) : on étire de 2, la hauteur est divisée par 2, l'aire reste égale à 1.</p>"""
VERIFU2 = r"""<p class="txt" style="color: #2f7d4a">Vérification : \(\int_0^1 \frac{\mathrm{d}x}{2\sqrt{x}} = \big[\sqrt{x}\big]_0^1 = 1\).</p>"""
C = ouverture
C += entete(1, 'Des probabilités qui deviennent des aires', r"Pour une variable « continue », on ne demande plus \(\mathbb{P}(X = x)\), qui vaut toujours 0 : on demande la probabilité de tomber dans un <b>intervalle</b>, et cette probabilité est une <b>aire sous une courbe</b>.")

C += sous(1, '1.1', 'Fonction de densité')
C += ligne(carte(1, 'def', 'fonction de densité', r'''<p class="txt">Une fonction \(f : \R \to \R\) est une <b>fonction de densité</b> (ou densité de probabilité) si elle vérifie trois conditions :</p>''' +
  etapes(1, [r"\(f\) est <b>positive</b> : sa courbe n'est jamais sous l'axe, car une aire négative ne peut pas être une probabilité ;",
             r"\(f\) est <b>continue</b>, sauf éventuellement en un nombre fini de points : on autorise quelques sauts, pas plus ;",
             r"l'intégrale \(\int_{-\infty}^{+\infty} f\) est <b>convergente et vaut 1</b> : l'aire totale sous la courbe fait 1, comme la somme des probabilités d'une loi discrète."]) + TABDISC, flex=True), doc1)
C += ligne(carte(1, 'prop', 'deux premiers exemples', r'''<p class="txt">Soient \(a \lt b\) et \(\alpha \gt 0\). Les fonctions suivantes sont des densités :</p>''' +
  formule(r'f(x) = \begin{cases} \dfrac{1}{b - a} & \text{si } x \in [a, b] \\ 0 & \text{sinon} \end{cases} \qquad g(x) = \begin{cases} \alpha e^{-\alpha x} & \text{si } x \geq 0 \\ 0 & \text{sinon} \end{cases}', 24) +
  r'<p class="txt">Ce seront les densités des lois <b>uniforme</b> et <b>exponentielle</b> (partie 2).</p>', flex=True), doc3)
C += ligne(carte(1, 'demo', '\\(f\\) et \\(g\\) sont bien des densités', etapes(1, [
  r"<b>Positives</b> : \(\frac{1}{b - a} \gt 0\) car \(a \lt b\), et \(\alpha e^{-\alpha x} \gt 0\) car \(\alpha \gt 0\) ; ailleurs, elles sont nulles.",
  r"<b>Continues</b> sauf en \(a\) et \(b\) pour \(f\), sauf en \(0\) pour \(g\) : un nombre fini de points.",
  r"<b>Aire totale</b> : \(\int_a^b \frac{\mathrm{d}x}{b - a} = 1\), et \(\int_0^A \alpha e^{-\alpha x}\,\mathrm{d}x = 1 - e^{-\alpha A} \to 1\) quand \(A \to +\infty\)."], '#5b6470'), flex=True),
  carte(1, 'ex', r'trouver \(c\) pour que \(\frac{c}{1 + x^2}\) soit une densité', etapes(1, [
  r"\(h(x) = \frac{1}{1 + x^2}\) est positive et continue sur \(\R\) : il faut \(c \geq 0\) et une aire totale égale à 1.",
  r"\(\int_{-A}^{A} \frac{\mathrm{d}x}{1 + x^2} = 2\arctan A \to 2 \times \frac{\pi}{2} = \pi\) : l'aire sous \(h\) vaut \(\pi\).",
  r"Il faut \(c\,\pi = 1\), donc \(c = \frac{1}{\pi}\) : \(x \mapsto \frac{1}{\pi(1 + x^2)}\) est une densité."], '#b45a14'), flex=True))
C += note('piege', r"Une densité <b>n'est pas une probabilité</b> : elle peut dépasser 1. Avec \([a, b] = [0, \frac{1}{2}]\), la densité uniforme vaut 2. Seules les <b>aires</b> sous la courbe sont des probabilités.")

C += sous(1, '1.2', 'Variable aléatoire à densité')
C += ligne(carte(1, 'def', 'X admet pour densité f', r'''<p class="txt">Soient \((\Omega, \mathscr{A}, \mathbb{P})\) un espace probabilisé, \(X\) une variable aléatoire et \(f\) une densité. \(X\) <b>admet pour densité</b> \(f\) si, pour <b style="background: #fff1b8">tout intervalle \(I\)</b> de \(\R\) :</p>''' + formule(r'\mathbb{P}(X \in I) = \int_I f', 30) +
  r'''<p class="txt">\(X\) est dite <b>à densité</b> s'il existe une densité \(f\) qui convient.</p>''', flex=True),
  carte(1, 'rem', '', r'''<ul class="txt"><li>La convergence de \(\int_{-\infty}^{+\infty} f\) entraîne celle de \(\int_I f\) pour tout intervalle \(I\) : la définition a toujours un sens.</li>
<li>Une densité n'est <b>jamais unique</b> : changer \(f\) en un nombre fini de points ne change aucune aire. On dit donc <b>une</b> densité de \(X\), jamais <b>la</b> densité.</li>
<li>Toute densité est la densité d'au moins une variable aléatoire (admis) : un énoncé peut dire « soit \(X\) une variable de densité \(f\) ».</li></ul>''', flex=True))
C += ligne(doc2, carte(1, 'ex', r'\(\mathbb{P}(X \in [0, 1])\) pour une densité \(2e^{-2x}\)', etapes(1, [
  r"\(X\) a pour densité \(x \mapsto 2e^{-2x}\) sur \([0, +\infty[\), nulle ailleurs (c'est \(g\) avec \(\alpha = 2\)).",
  r"La probabilité est l'aire au-dessus de \([0, 1]\) : \(\mathbb{P}(X \in [0, 1]) = \int_0^1 2e^{-2x}\,\mathrm{d}x = \big[-e^{-2x}\big]_0^1\).",
  r"Donc \(\mathbb{P}(X \in [0, 1]) = 1 - e^{-2} \approx 0{,}86\)."], '#b45a14'), flex=True))

C += sous(1, '1.3', 'Fonction de répartition, et pourquoi \\(\\mathbb{P}(X = a) = 0\\)')
C += ligne(carte(1, 'theo', 'la fonction de répartition est une aire', r'''<p class="txt">Pour toute variable, \(F_X(x) = \mathbb{P}(X \leq x)\). Si \(X\) a une densité \(f_X\) :</p>''' + formule(r'F_X(x) = \mathbb{P}(X \in\, ]-\infty, x]) = \int_{-\infty}^{x} f_X(t)\,\mathrm{d}t', 26) +
  r'''<p class="txt">Si de plus \(f_X\) est <b>continue sur \(\R\)</b>, \(F_X\) est la primitive de \(f_X\) qui tend vers 0 en \(-\infty\) : \(F_X' = f_X\).</p>''' + LECT4, flex=True), doc4)
C += ligne(carte(1, 'theo', 'propriétés des variables à densité', r'''<p class="txt">Si \(X\) est à densité :</p><ul class="txt"><li>pour tout réel \(a\), \(\mathbb{P}(X = a) = 0\) ;</li><li>pour \(a \lt b\), les quatre intervalles donnent la même probabilité :</li></ul>''' +
  formule(r'\mathbb{P}(a \leq X \leq b) = \mathbb{P}(a \lt X \lt b) = F_X(b) - F_X(a)', 25) + r'<p class="txt">Inclure ou non les bornes ne change rien.</p>', flex=True),
  carte(1, 'demo', 'un point ne porte aucune aire', etapes(1, [
  r"\(\{a\} = [a, a]\) est un intervalle, donc \(\mathbb{P}(X = a) = \int_a^a f_X = 0\).",
  r"\([a, b] = \{a\} \cup\, ]a, b]\), deux morceaux disjoints : \(\mathbb{P}(X \in [a, b]) = 0 + \mathbb{P}(X \in\, ]a, b])\). Même chose pour l'autre borne.",
  r"\(\mathbb{P}(a \lt X \leq b) = \int_a^b f_X = F_X(b) - F_X(a)\)."], '#5b6470'), flex=True))
C += ligne(carte(1, 'ex', r'la fonction de répartition de \(\frac{1}{\pi(1 + x^2)}\)', etapes(1, [
  r"La densité est continue sur \(\R\), et \(x \mapsto \frac{1}{\pi}\arctan x\) en est une primitive.",
  r"\(F_X(x) = \frac{1}{\pi}\big(\arctan x - \lim_{A \to -\infty} \arctan A\big)\), et \(\arctan A \to -\frac{\pi}{2}\).",
  r"Donc \(F_X(x) = \frac{1}{\pi}\arctan x + \frac{1}{2}\)."], '#b45a14'), flex=True),
  carte(1, 'rem', 'discrète ou à densité, jamais les deux', r'''<ul class="txt"><li>Chaque valeur a une probabilité nulle… et pourtant \(\mathbb{P}(X \in \R) = 1\) : c'est tout le paradoxe du chapitre, résolu par les aires.</li>
<li>Une variable discrète n'est <b>jamais</b> à densité : sinon, \(1 = \sum_{x \in X(\Omega)} \mathbb{P}(X = x) = \sum 0 = 0\) (\(\sigma\)-additivité).</li>
<li>Pour une variable <b>discrète</b>, les bornes comptent : si \(X \hookrightarrow \mathscr{B}(\frac{1}{2})\), \(\mathbb{P}(0 \lt X \leq 1) = \frac{1}{2}\) mais \(\mathbb{P}(0 \lt X \lt 1) = 0\). Seule \(\mathbb{P}(a \lt X \leq b) = F_X(b) - F_X(a)\) vaut pour toute variable.</li></ul>''', flex=True))

C += sous(1, '1.4', 'Reconnaître une variable à densité')
Fq = lambda x: 0 if x < 0 else (x * x if x <= 1 else 1)
C += ligne(carte(1, 'theo', 'caractérisation par la fonction de répartition', r'''<p class="txt">\(X\) est à densité si et seulement si :</p><ul class="txt"><li>\(F_X\) est <b>continue sur \(\R\)</b> tout entier ;</li><li>\(F_X\) est <b>de classe \(\mathscr{C}^1\)</b> sur \(\R\), sauf éventuellement en un nombre fini de points \(x_1, \dots, x_p\).</li></ul>
<p class="txt">Alors toute fonction <b>positive</b> \(f\) égale à \(F_X'\) hors de \(x_1, \dots, x_p\) est une densité de \(X\). (Admis.)</p>''', flex=True),
  carte(1, 'meth', 'montrer que X est à densité', etapes(1, [
  r"Calculer \(F_X(x)\) pour tout réel \(x\), en distinguant les cas.",
  r"Vérifier la continuité (surtout aux raccords) et le caractère \(\mathscr{C}^1\) sauf en un nombre fini de points.",
  r"Dériver là où c'est possible ; aux points restants, mettre une valeur positive quelconque (souvent 0)."], '#6b4fa0'), flex=True))
C += ligne(carte(1, 'ex', r'\(F_X(x) = 0\), puis \(x^2\) sur \([0, 1]\), puis \(1\)', etapes(1, [
  r"Raccords : en 0, \(0^2 = 0\) ; en 1, \(1^2 = 1\). \(F_X\) est continue sur \(\R\).",
  r"\(F_X\) est \(\mathscr{C}^1\) sur \(]-\infty, 0[\), \(]0, 1[\), \(]1, +\infty[\) : tout \(\R\) sauf 0 et 1. \(X\) est à densité.",
  r"En dérivant : \(f_X(x) = 2x\) sur \([0, 1]\), \(0\) ailleurs."], '#b45a14') + VERIF14, flex=True),
  doc('4 bis', 'Une courbe continue, avec deux coins', graphe([(Fq, '#a51d2d', 4, None)], (-.6, 1.8), (0, 1.15), W=900, H=260, ticks=[(1, '1')], yticks=[(1, '1')], hlignes=[1], points=[(0, 0, '#a51d2d'), (1, 1, '#a51d2d')],
  labels=[(1.2, .8, r'\(F_X\)', '#a51d2d', 22)]) + '<p class="pt" style="color: #5b6470">Aucun saut (continue), deux coins en 0 et 1 (pas dérivable) : c\'est permis.</p>', flex=True))

C += sous(1, '1.5', 'La loi d\'une variable à densité')
C += ligne(carte(1, 'theo', 'densité et fonction de répartition caractérisent la loi', r'''<p class="txt">La <b>loi</b> de \(X\), c'est la donnée de tous les \(\mathbb{P}(X \in I)\). Pour une variable à densité :</p><ul class="txt"><li>une densité suffit à connaître la loi, car \(\mathbb{P}(X \in I) = \int_I f_X\) ;</li><li>deux variables qui ont <b>une même densité</b> ont même loi ;</li><li>deux variables à densité qui ont <b>la même fonction de répartition</b> ont même loi.</li></ul>''', flex=True),
  carte(1, 'rem', 'deux « lacunes »', r'''<ul class="txt"><li>La variable nulle n'est pas à densité : les variables à densité ne forment pas un espace vectoriel.</li>
<li>\(\varphi(X)\) n'est pas toujours à densité : avec \(\varphi = 0\), \(\varphi(X)\) est constante. Il faut le <b>démontrer</b> à chaque fois.</li>
<li>Exemple de « même loi » : \(U\) à valeurs dans \([0, 1[\) et \(V\) à valeurs dans \([0, 1]\) peuvent suivre toutes deux la loi uniforme sur \([0, 1]\).</li></ul>''', flex=True))

C += sous(1, '1.6', 'Trouver la loi de \\(\\varphi(X)\\) : le transfert de loi')
C += ligne(carte(1, 'theo', 'loi de \\(aX + b\\) et de \\(-X\\)', r'''<p class="txt">Si \(X\) a une densité \(f_X\) et \(a \neq 0\), alors \(Y = aX + b\) est à densité, de densité :</p>''' + formule(r'f_Y(y) = \frac{1}{|a|}\, f_X\Big(\frac{y - b}{a}\Big)', 28) +
  r'''<p class="txt">Cas \(a = -1\), \(b = 0\) : \(-X\) a pour densité \(x \mapsto f_X(-x)\) (doc. 6).</p>''' + EX16, flex=True), doc6)
C += carte(1, 'demo', 'loi de \\(aX + b\\) (cas \\(f_X\\) continue sur \\(\\R\\))', etapes(1, [
  r"Si \(a \gt 0\) : \(F_Y(y) = \mathbb{P}(aX + b \leq y) = \mathbb{P}\big(X \leq \frac{y - b}{a}\big) = F_X\big(\frac{y - b}{a}\big)\).",
  r"Si \(a \lt 0\), diviser par \(a\) retourne l'inégalité : \(F_Y(y) = \mathbb{P}\big(X \geq \frac{y - b}{a}\big) = 1 - F_X\big(\frac{y - b}{a}\big)\).",
  r"On dérive : \(\frac{1}{a} f_X\big(\frac{y - b}{a}\big)\) si \(a \gt 0\), \(-\frac{1}{a} f_X\big(\frac{y - b}{a}\big)\) si \(a \lt 0\) : dans les deux cas, \(\frac{1}{|a|} f_X\big(\frac{y - b}{a}\big)\)."], '#5b6470'))
C += ligne(carte(1, 'ex', r'un transfert non affine : \(X = U^2\), avec \(U\) uniforme sur \([0, 1]\)', etapes(1, [
  r"<b>Où vit \(X\) ?</b> \(U \in [0, 1]\), donc \(X = U^2 \in [0, 1]\) : \(F_X(x) = 0\) si \(x \lt 0\), \(1\) si \(x \gt 1\).",
  r"<b>Pour \(x \in [0, 1]\)</b> : \(F_X(x) = \mathbb{P}(U^2 \leq x) = \mathbb{P}(-\sqrt{x} \leq U \leq \sqrt{x}) = \mathbb{P}(0 \leq U \leq \sqrt{x}) = \sqrt{x}\).",
  r"<b>On dérive</b> : \(F_X\) est continue, \(\mathscr{C}^1\) sauf en 0 et 1, donc \(f_X(x) = \frac{1}{2\sqrt{x}}\) sur \(]0, 1]\), 0 ailleurs."], '#b45a14') +
  VERIFU2 + r'<p class="pt" style="color: #c62839">Piège : \(U^2 \leq x\) donne \(-\sqrt{x} \leq U \leq \sqrt{x}\), pas \(U \leq \sqrt{x}\). On simplifie ici seulement parce que \(U \geq 0\).</p>', flex=True), doc5)
C += note('retenir', r"Une densité est positive, d'aire 1. Les probabilités sont des <b>aires</b> : \(\mathbb{P}(X \in I) = \int_I f\), \(F_X(x) = \int_{-\infty}^{x} f\), \(\mathbb{P}(X = a) = 0\). Pour trouver la loi de \(\varphi(X)\) : calculer \(F_{\varphi(X)}\), puis dériver.")

open('src-Partie1.dc.html', 'w').write(page('Le grand tableau, partie 1', typo(C)))
print('ok')
