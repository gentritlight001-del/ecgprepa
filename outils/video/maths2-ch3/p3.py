from tab import *
n = 3
P = '#6b4fa0'; PP = '#e4dcf0'; O = '#b45a14'; B = '#1f5fa8'; R = '#a51d2d'
g3 = lambda x: 0 if x <= 0 else x * x * math.exp(-x) / 2
cau = lambda x: 1 / (math.pi * (1 + x * x))

def balance(E, W=1000):
    return f'<div style="position: relative; height: 0"></div>'

doc13 = doc(13, "L'espérance, c'est le point d'équilibre", graphe([(g3, P, 4, None)], (0, 10), (0, .3), W=1000, H=330, aires=[(g3, 0, 10, '#f2eefa')], vlignes=[3], ticks=[(3, r'\mathbb{E}(X) = 3')],
  labels=[(3.25, .27, r'si la courbe était une plaque de métal, elle tiendrait en équilibre ici', P, 18)]) +
  '<p class="pt" style="color: #5b6470">Densité de la loi \\(\\gamma(3)\\). Le sommet est en 2, mais la longue queue à droite tire la moyenne jusqu\'à 3.</p>', flex=True)

C = entete(3, "L'espérance : la moyenne, version continue", r"Pour une variable discrète, \(\mathbb{E}(X) = \sum x\,\mathbb{P}(X = x)\). Ici, la somme devient une intégrale et \(\mathbb{P}(X = x)\) devient \(f(x)\,\mathrm{d}x\) : \(\mathbb{E}(X) = \int x f(x)\,\mathrm{d}x\). C'est le <b>point d'équilibre</b> de la courbe.")

C += sous(n, '3.1', 'Définition')
C += ligne(carte(n, 'def', "espérance d'une variable à densité", r'''<p class="txt">Soit \(X\) de densité \(f_X\). \(X\) <b>admet une espérance</b> si l'intégrale \(\int_{-\infty}^{+\infty} x f_X(x)\,\mathrm{d}x\) <b>converge absolument</b>. Sa valeur est alors l'espérance de \(X\) :</p>''' +
  formule(r'\mathbb{E}(X) = \int_{-\infty}^{+\infty} x f_X(x)\,\mathrm{d}x', 30) +
  r'''<ul class="txt"><li>La valeur ne dépend pas de la densité choisie : deux densités de \(X\) ne diffèrent qu'en un nombre fini de points.</li><li>Comme \(f_X \geq 0\), convergence et convergence absolue de \(\int x f_X(x)\,\mathrm{d}x\) reviennent au même (on regarde \(\int_0^{+\infty}\) et \(\int_{-\infty}^0\), chacune de signe constant). <i>Ce n'est pas vrai pour une intégrale quelconque.</i></li><li>Si \(f_X\) est <b>paire</b> et si \(X\) admet une espérance, alors \(\mathbb{E}(X) = 0\) : \(x \mapsto x f_X(x)\) est impaire.</li></ul>''', flex=True), doc13)
C += ligne(carte(n, 'ex', 'densité \\(2x\\) sur \\([0, 1]\\)', etapes(n, [
  r"\(x f_X(x)\) est nulle hors de \([0, 1]\) : l'intégrale porte sur un segment, elle converge.",
  r"\(\mathbb{E}(X) = \int_0^1 x \times 2x\,\mathrm{d}x = \Big[\frac{2x^3}{3}\Big]_0^1 = \frac{2}{3}\).",
  r"Plus grand que \(\frac{1}{2}\) : la densité donne plus de poids aux valeurs proches de 1."], O), flex=True),
  carte(n, 'theo', "linéarité de l'espérance (admis)", r'''<p class="txt">Si \(X\) et \(Y\) (à densité, discrètes, ou ni l'un ni l'autre) admettent une espérance, et \(\lambda \in \R\) :</p>''' + formule(r'\mathbb{E}(\lambda X + Y) = \lambda\,\mathbb{E}(X) + \mathbb{E}(Y)') +
  r'<p class="txt">Et par récurrence, pour \(n\) variables. Exemple : si \(X \hookrightarrow \mathscr{E}(2)\), \(\mathbb{E}(3X - 2) = 3 \times \frac{1}{2} - 2 = -\frac{1}{2}\).</p>', flex=True))

C += sous(n, '3.2', 'Espérances des lois usuelles')
def ex(a): return lambda x: 0 if x < 0 else a * math.exp(-a * x)
def nrm(m, s): return lambda x: math.exp(-(x - m) ** 2 / (2 * s * s)) / (s * math.sqrt(2 * math.pi))
unif = lambda x: .5 if 1 <= x <= 3 else 0
doc14 = doc(14, "Où tombe l'espérance", '<div style="display: flex; justify-content: space-between">' +
  graphe([(unif, P, 3.5, None)], (0, 4), (0, .7), W=330, H=220, vlignes=[2], ticks=[(1, 'a'), (3, 'b'), (2, r'\tfrac{a+b}{2}')]) +
  graphe([(ex(1), P, 3.5, None)], (-.3, 5), (0, 1.1), W=330, H=220, vlignes=[1], ticks=[(1, r'\tfrac{1}{\alpha}')]) +
  graphe([(nrm(2, .8), P, 3.5, None)], (-1, 5), (0, .55), W=330, H=220, vlignes=[2], ticks=[(2, r'\mu')]) +
  '</div><p class="pt" style="color: #5b6470">Uniforme : le milieu du segment. Exponentielle : \\(\\frac{1}{\\alpha}\\), qui décroît quand \\(\\alpha\\) augmente. Normale : le centre de la cloche, d\'où la lettre \\(\\mu\\) (ou \\(m\\), comme « moyenne »).</p>', flex=True)
C += ligne(carte(n, 'theo', 'espérances à connaître', r'''<div style="display: grid; grid-template-columns: auto auto; gap: 16px 40px; font-size: 25px; align-items: center; justify-content: center; padding: 8px 0">
<span>\(X \hookrightarrow \mathscr{U}([a, b])\)</span><span>\(\mathbb{E}(X) = \dfrac{a + b}{2}\)</span>
<span>\(X \hookrightarrow \mathscr{E}(\alpha)\)</span><span>\(\mathbb{E}(X) = \dfrac{1}{\alpha}\)</span>
<span>\(X \hookrightarrow \gamma(\nu)\)</span><span>\(\mathbb{E}(X) = \nu\)</span>
<span>\(X \hookrightarrow \mathscr{N}(\mu, \sigma^2)\)</span><span>\(\mathbb{E}(X) = \mu\)</span></div>
<p class="txt">Pour l'exponentielle : avec \(t = \alpha x\), \(\int_0^{+\infty} x\,\alpha e^{-\alpha x}\,\mathrm{d}x = \frac{1}{\alpha}\int_0^{+\infty} t e^{-t}\,\mathrm{d}t = \frac{\Gamma(2)}{\alpha} = \frac{1}{\alpha}\). Les trois autres : exercices 4 et 5 ci-dessous.</p>''', flex=True), doc14)

C += exo(4, 'Espérance des lois \\(\\mathscr{U}([a, b])\\) et \\(\\gamma(\\nu)\\)', 'Programme de colle · extrait de l\'ex. 3.1',
  r"Montrer que \(X \hookrightarrow \mathscr{U}([a, b])\) (avec \(a \lt b\)) et \(X \hookrightarrow \gamma(\nu)\) (avec \(\nu \gt 0\)) admettent une espérance, et la calculer.", [
  ('Uniforme : l\'espérance existe', r"\(x \mapsto x f(x)\) est nulle hors de \([a, b]\) et continue sur \([a, b]\) : \(\int_{-\infty}^{+\infty} |x| f(x)\,\mathrm{d}x = \int_a^b \frac{|x|}{b - a}\,\mathrm{d}x\) est une intégrale sur un <b>segment</b>, elle converge.",
   r"On commence toujours par l'<b>existence</b> : convergence absolue de \(\int x f(x)\,\mathrm{d}x\). Ici, aucune borne infinie : rien à craindre."),
  ('Uniforme : le calcul', calc([(r'\mathbb{E}(X) = \int_a^b \frac{x}{b - a}\,\mathrm{d}x = \Big[\frac{x^2}{2(b - a)}\Big]_a^b', r'primitive de \(x\)'), (r'= \frac{b^2 - a^2}{2(b - a)} = \frac{(b - a)(b + a)}{2(b - a)}', 'identité remarquable'), (r'= \frac{a + b}{2}', r'on simplifie par \(b - a \neq 0\)')]),
   r"\(b^2 - a^2 = (b - a)(b + a)\) : le facteur \(b - a\) se simplifie. Résultat attendu : le milieu du segment, aucun effort de mémoire."),
  ('Gamma : l\'espérance existe', r"\(x \mapsto x f_\nu(x)\) est nulle sur \(]-\infty, 0]\) et <b>positive</b> : la convergence absolue revient à la convergence de \(\int_0^{+\infty} x \cdot \frac{x^{\nu - 1} e^{-x}}{\Gamma(\nu)}\,\mathrm{d}x = \frac{1}{\Gamma(\nu)} \int_0^{+\infty} x^{(\nu + 1) - 1} e^{-x}\,\mathrm{d}x\).",
   r"On reconnaît l'intégrale qui définit \(\Gamma(\nu + 1)\) : elle converge car \(\nu + 1 \gt 0\). L'astuce : \(x \cdot x^{\nu - 1} = x^{\nu} = x^{(\nu + 1) - 1}\)."),
  ('Gamma : le calcul', calc([(r'\mathbb{E}(X) = \frac{\Gamma(\nu + 1)}{\Gamma(\nu)}', 'étape 3'), (r'= \frac{\nu\,\Gamma(\nu)}{\Gamma(\nu)} = \nu', r'\(\Gamma(\nu + 1) = \nu\,\Gamma(\nu)\)')]),
   r"La relation \(\Gamma(\nu + 1) = \nu\,\Gamma(\nu)\) (colle 7) fait tout le travail. Contrôle : pour \(\nu = 1\), on retrouve \(\mathbb{E}(X) = 1\) pour \(\mathscr{E}(1)\)."),
  ], r"\(\mathbb{E}(X) = \frac{a + b}{2}\) si \(X \hookrightarrow \mathscr{U}([a, b])\), et \(\mathbb{E}(X) = \nu\) si \(X \hookrightarrow \gamma(\nu)\).",
  r"Calculer l'intégrale sans avoir justifié son existence. Dans les deux cas, dire pourquoi \(\int |x| f(x)\,\mathrm{d}x\) converge (segment, puis fonction \(\Gamma\)).")

C += exo(5, 'Espérance de la loi \\(\\mathscr{N}(\\mu, \\sigma^2)\\)', 'Programme de colle · extrait de l\'ex. 3.1',
  r"Soient \(\mu \in \R\), \(\sigma \gt 0\) et \(X \hookrightarrow \mathscr{N}(\mu, \sigma^2)\). Montrer que \(X\) admet une espérance et que \(\mathbb{E}(X) = \mu\).", [
  ('L\'espérance existe', r"\(g(x) = |x|\, f_{\mu, \sigma}(x)\) est continue et positive. En \(\pm\infty\), \(x^2 g(x) = \frac{|x|^3}{\sigma\sqrt{2\pi}}\, e^{-(x - \mu)^2/(2\sigma^2)} \to 0\), donc \(g(x) = o\big(\frac{1}{x^2}\big)\) : \(\int_{-\infty}^{+\infty} g\) converge (Riemann).",
   r"L'exponentielle d'un carré écrase n'importe quelle puissance (croissances comparées). Comparer à \(\frac{1}{x^2}\), dont l'intégrale converge en l'infini, suffit."),
  ('Couper \\(x = (x - \\mu) + \\mu\\)', calc([(r'\mathbb{E}(X) = \int (x - \mu) f_{\mu, \sigma}(x)\,\mathrm{d}x + \mu \int f_{\mu, \sigma}(x)\,\mathrm{d}x', 'linéarité (tout converge)'), (r'= \int (x - \mu) f_{\mu, \sigma}(x)\,\mathrm{d}x + \mu', r'aire totale \(= 1\)')]),
   r"On fait apparaître \(x - \mu\), l'écart au centre de la cloche : on s'attend à ce que les écarts positifs et négatifs se compensent."),
  ('Changer de variable', calc([(r't = \frac{x - \mu}{\sigma}, \quad \mathrm{d}x = \sigma\,\mathrm{d}t', 'changement affine'), (r'\int (x - \mu) f_{\mu, \sigma}(x)\,\mathrm{d}x = \frac{\sigma}{\sqrt{2\pi}} \int_{-\infty}^{+\infty} t\, e^{-t^2/2}\,\mathrm{d}t', 'on remplace')]),
   r"Le changement affine \(t = \frac{x - \mu}{\sigma}\) ramène la cloche de \(\mathscr{N}(\mu, \sigma^2)\) à celle de \(\mathscr{N}(0, 1)\) : c'est le geste de base de toute la loi normale."),
  ('Calculer \\(\\int t\\, e^{-t^2/2}\\,\\mathrm{d}t\\)', calc([(r'\int_0^A t\, e^{-t^2/2}\,\mathrm{d}t = \Big[-e^{-t^2/2}\Big]_0^A = 1 - e^{-A^2/2}', 'primitive évidente'), (r'\xrightarrow[A \to +\infty]{} 1', 'converge'), (r'\int_{-\infty}^0 t\, e^{-t^2/2}\,\mathrm{d}t = -1', 'fonction impaire'), (r'\int_{-\infty}^{+\infty} t\, e^{-t^2/2}\,\mathrm{d}t = 1 - 1 = 0', '')]),
   r"La dérivée de \(-e^{-t^2/2}\) est \(t\,e^{-t^2/2}\) : la primitive se lit directement. Chaque moitié converge, et elles s'annulent par imparité."),
  ('Conclure', r"\(\mathbb{E}(X) = \frac{\sigma}{\sqrt{2\pi}} \times 0 + \mu = \mu\).", r"Le résultat confirme ce que montre le dessin : la cloche est symétrique autour de \(\mu\), son point d'équilibre est en \(\mu\)."),
  ], r"Si \(X \hookrightarrow \mathscr{N}(\mu, \sigma^2)\), alors \(X\) admet une espérance et \(\mathbb{E}(X) = \mu\).",
  r"Conclure « l'intégrale d'une fonction impaire est nulle » sans avoir montré la convergence. La loi de densité \(\frac{1}{\pi(1 + x^2)}\) est paire… et n'a pas d'espérance (ci-dessous).")

xc = lambda x: x * cau(x)
C += ligne(carte(n, 'ex', 'une variable à densité sans espérance', etapes(n, [
  r"\(X\) a pour densité \(\frac{1}{\pi(1 + x^2)}\). On étudie \(\int_0^{+\infty} \frac{x}{\pi(1 + x^2)}\,\mathrm{d}x\).",
  r"\(\int_0^A \frac{x\,\mathrm{d}x}{\pi(1 + x^2)} = \frac{1}{2\pi}\ln(1 + A^2) \to +\infty\) : l'intégrale diverge.",
  r"\(X\) n'a <b>pas</b> d'espérance, bien que sa densité soit paire."], O) + r'<p class="txt" style="color: #5b6470">Moralité : la convergence ne va pas de soi. La queue de la densité décroît comme \(\frac{1}{x^2}\) : c\'est assez pour que l\'aire totale soit finie, pas assez pour que \(\int x f(x)\,\mathrm{d}x\) le soit.</p>', flex=True),
  doc(15, 'Pourquoi ça diverge', graphe([(xc, P, 4, None)], (0, 30), (0, .2), W=1000, H=280, aires=[(xc, 0, 30, PP)], labels=[(8, .12, r'\(x f(x) \approx \frac{1}{\pi x}\) : la queue ne s\'épuise pas assez vite', P, 19)]) +
  '<p class="pt" style="color: #5b6470">L\'aire sous \\(x f(x)\\) grandit comme \\(\\ln x\\), sans limite : comme \\(\\int_1^{+\\infty} \\frac{\\mathrm{d}x}{x}\\), elle diverge.</p>', flex=True))

C += sous(n, '3.3', 'Croissance, domination')
C += ligne(carte(n, 'theo', "croissance de l'espérance (admis)", r'<p class="txt">Si \(X \leq Y\) et si \(X\) et \(Y\) admettent une espérance, alors \(\mathbb{E}(X) \leq \mathbb{E}(Y)\).</p>', flex=True),
  carte(n, 'theo', 'existence par domination (admis)', r'<p class="txt">Si \(|X| \leq Y\) et si \(Y\) admet une espérance, alors \(X\) admet une espérance, et \(\mathbb{E}(X) \leq |\mathbb{E}(X)| \leq \mathbb{E}(|X|) \leq \mathbb{E}(Y)\).</p><p class="txt">Ces deux propriétés valent pour toutes les variables, à densité ou non.</p>', flex=True))
C += carte(n, 'ex', '\\(X^2\\) et \\(Y^2\\) ont une espérance, donc \\(XY\\) aussi', '<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 28px">' + ''.join(f'<div>{etapes(n, [t], O).replace(">1<", f">{i}<")}</div>' for i, t in enumerate([
  r"\(X\) et \(Y\) sont à densité, et \(X^2\), \(Y^2\) admettent une espérance.",
  r"\((|x| - |y|)^2 \geq 0\) donne \(|xy| \leq \frac{x^2 + y^2}{2}\) : donc \(|XY| \leq \frac{1}{2}(X^2 + Y^2)\).",
  r"\(\frac{1}{2}(X^2 + Y^2)\) a une espérance (linéarité) : par domination, \(XY\) en a une."], 1)) + '</div>')

C += sous(n, '3.4', 'Le théorème de transfert')
C += ligne(carte(n, 'theo', 'le théorème de transfert (admis)', r'''<p class="txt">Soient \(X\) de densité \(f_X\), \(I\) un intervalle contenant \(X(\Omega)\), et \(\varphi : I \to \R\) continue sauf en un nombre fini de points. Alors \(\varphi(X)\) (<i>pas forcément à densité&nbsp;!</i>) admet une espérance <b>si et seulement si</b> \(\int_{-\infty}^{+\infty} \varphi(x) f_X(x)\,\mathrm{d}x\) converge absolument, et alors :</p>''' +
  formule(r'\mathbb{E}\big(\varphi(X)\big) = \int_{-\infty}^{+\infty} \varphi(x)\, f_X(x)\,\mathrm{d}x', 30) +
  r'<p class="txt">Convention : \(\varphi(x) f_X(x) = 0\) quand \(\varphi(x)\) n\'est pas défini et \(f_X(x) = 0\).</p>', flex=True),
  carte(n, 'meth', 'calculer \\(\\mathbb{E}(\\varphi(X))\\) par transfert', etapes(n, [
  r"Repérer une densité \(f_X\) et l'intervalle où elle n'est pas nulle : l'intégrale ne porte que sur lui.",
  r"Étudier la convergence <b>absolue</b> de \(\int \varphi(x) f_X(x)\,\mathrm{d}x\) (si \(\varphi \geq 0\), la convergence suffit).",
  r"Conclure : \(\varphi(X)\) admet une espérance, égale à l'intégrale."], '#6b4fa0') +
  r'<p class="txt">Tout l\'intérêt : on n\'a <b>pas besoin de la loi</b> de \(\varphi(X)\), seulement de celle de \(X\).</p>', flex=True))
C += ligne(carte(n, 'ex', '\\(\\mathbb{E}(-\\ln X)\\) pour \\(X\\) uniforme sur \\(]0, 1]\\)', etapes(n, [
  r"\(f_X = 1\) sur \([0, 1]\), \(\varphi = -\ln\) continue sur \(]0, +\infty[\) : on étudie \(\int_0^1 -\ln x\,\mathrm{d}x\).",
  r"\(\int_\varepsilon^1 -\ln x\,\mathrm{d}x = \big[x - x\ln x\big]_\varepsilon^1 = 1 - \varepsilon + \varepsilon\ln\varepsilon \to 1\).",
  r"Converge (et \(-\ln x \geq 0\)) : \(\mathbb{E}(-\ln X) = 1\). Logique : \(-\ln X\) suit \(\mathscr{E}(1)\) (exercice 2)."], O), flex=True),
  carte(n, 'ex', '\\(\\mathbb{E}(e^{X/2})\\) pour \\(X \\hookrightarrow \\mathscr{E}(1)\\)', etapes(n, [
  r"\(f_X(x) = e^{-x}\) sur \([0, +\infty[\) et \(\varphi(x) = e^{x/2} \geq 0\) : on étudie \(\int_0^{+\infty} e^{x/2} e^{-x}\,\mathrm{d}x\).",
  r"\(\int_0^A e^{-x/2}\,\mathrm{d}x = 2\big(1 - e^{-A/2}\big) \to 2\) : l'intégrale converge.",
  r"\(\mathbb{E}(e^{X/2}) = 2\). (Avec \(e^{X}\), on aurait \(\int_0^{+\infty} 1\,\mathrm{d}x\) : pas d'espérance.)"], O), flex=True))
C += ligne(carte(n, 'demo', 'idée : le transfert est un changement de variable', etapes(n, [
  r"Si \(\varphi\) est \(\mathscr{C}^1\) et strictement croissante sur \(I = \,]a, b[\) : \(F_Y(y) = F_X(\varphi^{-1}(y))\).",
  r"En dérivant, \(Y = \varphi(X)\) a pour densité \(f_X(\varphi^{-1}(y))\,(\varphi^{-1})'(y)\).",
  r"Le changement de variable \(y = \varphi(x)\) dans \(\int y f_Y(y)\,\mathrm{d}y\) donne \(\int_a^b \varphi(x) f_X(x)\,\mathrm{d}x\)."], '#5b6470'), flex=True),
  note('piege', r"\(\mathbb{E}(\varphi(X)) \neq \varphi(\mathbb{E}(X))\) en général : si \(X \hookrightarrow \mathscr{U}([0, 1])\), \(\mathbb{E}(X^2) = \int_0^1 x^2\,\mathrm{d}x = \frac{1}{3}\), alors que \(\mathbb{E}(X)^2 = \frac{1}{4}\).") +
  note('retenir', r"\(\mathbb{E}(X) = \int x f_X(x)\,\mathrm{d}x\), si elle converge absolument. Transfert : \(\mathbb{E}(\varphi(X)) = \int \varphi(x) f_X(x)\,\mathrm{d}x\). Espérances : \(\frac{a + b}{2}\), \(\frac{1}{\alpha}\), \(\nu\), \(\mu\)."))

open('src-Partie3.dc.html', 'w').write(page('Le grand tableau, partie 3', typo(C)))
print('ok')
