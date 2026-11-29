from tab import *
O = '#b45a14'; OP = '#f6dcc4'; B = '#1f5fa8'; R = '#a51d2d'; V = '#2f7d4a'
n = 2
unif = lambda x: .5 if 1 <= x <= 3 else 0
Funif = lambda x: 0 if x < 1 else (1 if x > 3 else (x - 1) / 2)
def ex(a): return lambda x: 0 if x < 0 else a * math.exp(-a * x)
def Fex(a): return lambda x: 0 if x < 0 else 1 - math.exp(-a * x)

C = entete(2, 'Quatre lois à connaître par cœur', r"Quatre familles de densités reviennent sans cesse : la loi <b>uniforme</b> (aucune valeur privilégiée), la loi <b>exponentielle</b> (une durée de vie sans usure), la loi <b>gamma</b> et la loi <b>normale</b> (la courbe en cloche). Pour chacune : sa densité, l'allure de sa courbe, et ce qu'elle modélise.")

# ─── 2.1 uniforme ───
C += sous(n, '2.1', 'Loi uniforme sur \\([a, b]\\)')
C += ligne(carte(n, 'def', 'loi uniforme', r'''<p class="txt">Soient \(a \lt b\). \(X\) suit la <b>loi uniforme sur \([a, b]\)</b>, noté \(X \hookrightarrow \mathscr{U}([a, b])\), si elle admet pour densité :</p>''' +
  formule(r'f(x) = \begin{cases} \dfrac{1}{b - a} & \text{si } x \in [a, b] \\ 0 & \text{sinon} \end{cases}') +
  r'''<p class="txt">Le plateau est à la hauteur \(\frac{1}{b - a}\) pour que l'aire du rectangle, base \(b - a\) fois hauteur, fasse 1. Comme \(\int_a^b f = 1\), \(X\) prend presque sûrement ses valeurs dans \([a, b]\).</p>''', flex=True),
  carte(n, 'theo', 'fonction de répartition de \\(\\mathscr{U}([a, b])\\)', formule(r'F(x) = \begin{cases} 0 & \text{si } x \lt a \\ \dfrac{x - a}{b - a} & \text{si } a \leq x \leq b \\ 1 & \text{si } x \gt b \end{cases}') +
  r'<p class="txt">On intègre le plateau : sur \([a, b]\), l\'aire à gauche de \(x\) est un rectangle de base \(x - a\) et de hauteur \(\frac{1}{b - a}\).</p>', flex=True))
C += ligne(doc(7, 'La loi uniforme : un plateau, puis une rampe', '<div style="display: flex; justify-content: space-around">' +
  graphe([(unif, B, 4, None)], (-.5, 4.5), (0, .8), W=520, H=260, ticks=[(1, 'a'), (3, 'b')], yticks=[(.5, r'\tfrac{1}{b-a}')], vlignes=[1, 3], labels=[(3.2, .62, r'\(f\)', B, 22)]) +
  graphe([(Funif, R, 4, None)], (-.5, 4.5), (0, 1.2), W=520, H=260, ticks=[(1, 'a'), (3, 'b')], yticks=[(1, '1')], hlignes=[1], labels=[(3.4, .85, r'\(F\)', R, 22)]) + '</div>', flex=True),
  carte(n, 'ex', 'attendre un bus qui passe toutes les 10 minutes', etapes(n, [
  r"On arrive au hasard : l'attente \(X\), en minutes, suit la loi \(\mathscr{U}([0, 10])\). On cherche \(\mathbb{P}(2 \leq X \leq 5)\).",
  r"\(\mathbb{P}(2 \leq X \leq 5) = F(5) - F(2) = \frac{5}{10} - \frac{2}{10} = \frac{3}{10}\).",
  r"À retenir : pour \([c, d] \subset [a, b]\), \(\mathbb{P}(c \leq X \leq d) = \frac{d - c}{b - a}\), la probabilité est <b>proportionnelle à la longueur</b>."], O), flex=True))

# ─── 2.2 simulation ───
C += sous(n, '2.2', 'Simuler une loi uniforme en Python')
C += ligne(carte(n, 'py', 'la fonction random', r'''<div class="code">import numpy.random as rd
rd.random()      # un réel de [0, 1[</div>
<p class="txt">Appelée un grand nombre de fois, <code>rd.random()</code> donne environ un quart des résultats dans \([0, \frac{1}{4}[\), un quart dans \([\frac{1}{4}, \frac{1}{2}[\), etc. Plus généralement, la proportion de résultats dans \([0, x]\) est proche de \(x = \mathbb{P}(U \leq x)\) : <b><code>rd.random()</code> simule une variable \(U \hookrightarrow \mathscr{U}([0, 1])\)</b>.</p>''', flex=True),
  carte(n, 'rem', 'des nombres pseudo-aléatoires', r'''<p class="txt">Une machine ne crée pas d'aléa : <code>random</code> renvoie des nombres <i>déterministes</i>, en nombre fini, et toujours dans le même ordre. Heureusement, la suite ne se répète qu'au bout de \(2^{19937} - 1\) tirages, un nombre de plus de 6 000 chiffres. On parle de nombres <b>pseudo-aléatoires</b>, et toute l'année on fait comme s'ils étaient vraiment aléatoires.</p>''', flex=True))
C += carte(n, 'meth', 'simuler Bernoulli, binomiale et uniforme sur \\([a, b]\\)', r'''<div style="display: flex; gap: 36px; align-items: stretch"><div style="flex: 1">''' + etapes(n, [
  r"<b>Bernoulli \(\mathscr{B}(p)\)</b> : \(\mathbb{P}(U \lt p) = p\), donc « <code>rd.random() &lt; p</code> » est un succès de probabilité \(p\).",
  r"<b>Binomiale \(\mathscr{B}(n, p)\)</b> : on compte les succès de \(n\) tirages indépendants.",
  r"<b>Uniforme sur \([a, b]\)</b> : si \(U \hookrightarrow \mathscr{U}([0, 1])\), alors \(a + (b - a)U \hookrightarrow \mathscr{U}([a, b])\) (loi de \(aX + b\), partie 1)."], '#6b4fa0') +
  r'''</div><div class="code" style="flex: 0 0 640px">def bernoulli(p):
    if rd.random() &lt; p:
        return 1
    return 0

def binomiale(n, p):
    s = 0
    for k in range(n):
        s = s + bernoulli(p)
    return s

def uniforme(a, b):
    return a + (b - a) * rd.random()</div></div>''')

# ─── 2.3 exponentielle ───
C += sous(n, '2.3', 'Loi exponentielle de paramètre \\(\\alpha \\gt 0\\)')
C += ligne(carte(n, 'def', 'loi exponentielle', r'''<p class="txt">Elle modélise une <b>durée</b> : celle d'une communication téléphonique, la durée de vie d'un composant électronique, ou celle d'une particule radioactive avant sa désintégration. \(X \hookrightarrow \mathscr{E}(\alpha)\) si elle admet pour densité :</p>''' +
  formule(r'f(x) = \begin{cases} 0 & \text{si } x \lt 0 \\ \alpha e^{-\alpha x} & \text{si } x \geq 0 \end{cases}') + r'<p class="txt">\(X\) prend presque sûrement ses valeurs dans \(\R^+\) : \(\int_0^{+\infty} f = 1\).</p>', flex=True),
  carte(n, 'theo', 'fonction de répartition de \\(\\mathscr{E}(\\alpha)\\)', formule(r'F(x) = \begin{cases} 0 & \text{si } x \lt 0 \\ 1 - e^{-\alpha x} & \text{si } x \geq 0 \end{cases}') +
  r'''<p class="txt">Le plus utile en pratique, c'est le complémentaire : pour \(x \geq 0\),</p>''' + formule(r'\mathbb{P}(X \gt x) = e^{-\alpha x}') +
  r'<p class="txt">Calcul : \(\int_0^x \alpha e^{-\alpha t}\,\mathrm{d}t = \big[-e^{-\alpha t}\big]_0^x = 1 - e^{-\alpha x}\).</p>', flex=True))
C += ligne(doc(8, 'Petit ou grand \\(\\alpha\\)', '<div style="display: flex; justify-content: space-around">' +
  graphe([(ex(.5), '#e0a36c', 3.5, None), (ex(1), O, 3.5, None), (ex(2), '#7a3a0a', 3.5, None)], (-.5, 6), (0, 2.1), W=520, H=300, ticks=[(1, '1'), (2, '2')], yticks=[(2, '2'), (1, '1')],
    labels=[(.25, 1.95, r'\(\alpha = 2\)', '#7a3a0a', 19), (1.2, .5, r'\(\alpha = 1\)', O, 19), (3, .38, r'\(\alpha = \tfrac{1}{2}\)', '#e0a36c', 19)]) +
  graphe([(Fex(.5), '#e0a36c', 3.5, None), (Fex(1), O, 3.5, None), (Fex(2), '#7a3a0a', 3.5, None)], (-.5, 6), (0, 1.2), W=520, H=300, yticks=[(1, '1')], hlignes=[1], labels=[(4.3, .8, r'\(F\)', O, 22)]) +
  '</div><p class="pt" style="color: #5b6470">Grand \\(\\alpha\\) : la densité part haut (elle vaut \\(\\alpha\\) en 0) et chute vite, les durées sont courtes. Petit \\(\\alpha\\) : la masse s\'étale, les durées sont longues.</p>', flex=True),
  carte(n, 'theo', 'lien entre les lois exponentielles', formule(r'X \hookrightarrow \mathscr{E}(\alpha) \iff \alpha X \hookrightarrow \mathscr{E}(1)') +
  r'<p class="txt">ou encore : \(Y \hookrightarrow \mathscr{E}(1) \iff \frac{1}{\alpha} Y \hookrightarrow \mathscr{E}(\alpha)\). Changer \(\alpha\), c\'est seulement changer d\'unité de temps.</p>' +
  etapes(n, [r"Si \(X \hookrightarrow \mathscr{E}(\alpha)\) et \(x \geq 0\) : \(\mathbb{P}(\alpha X \leq x) = \mathbb{P}\big(X \leq \frac{x}{\alpha}\big) = 1 - e^{-x}\).",
             r"Pour \(x \lt 0\), c'est 0 : on reconnaît la fonction de répartition de \(\mathscr{E}(1)\), qui caractérise la loi.",
             r"La réciproque se fait de même avec \(\mathbb{P}(X \leq x) = \mathbb{P}(\alpha X \leq \alpha x)\)."], '#5b6470'), flex=True))
e5 = ex(.5)
C += ligne(carte(n, 'theo', 'la loi exponentielle est sans mémoire', r'''<p class="txt">Si \(X \hookrightarrow \mathscr{E}(\alpha)\), pour tous \(t, h \geq 0\) : \(\mathbb{P}(X \gt t) \gt 0\) et</p>''' + formule(r'\mathbb{P}(X \gt t + h \mid X \gt t) = \mathbb{P}(X \gt h)') +
  r'''<p class="txt"><b>Réciproquement</b> (admis), une variable presque sûrement positive et sans mémoire suit une loi exponentielle : c'est la seule loi à densité qui ne « vieillit » pas.</p>''', flex=True),
  doc(9, 'Ce que dit l\'absence de mémoire', graphe([(e5, O, 4, None)], (-.3, 9), (0, .55), W=1000, H=300,
  aires=[(e5, 2, 9, '#fbe6d2'), (e5, 4.5, 9, '#efb98a')], ticks=[(2, 't'), (4.5, 't + h')], vlignes=[2, 4.5],
  labels=[(4.7, .12, r'aire foncée \(= \mathbb{P}(X \gt t + h)\)', '#7a3a0a', 19)]) +
  '<p class="pt" style="color: #5b6470">Aire au-delà de \\(t\\) (claire et foncée) : \\(\\mathbb{P}(X \\gt t)\\). La part de l\'aire foncée dans toute l\'aire au-delà de \\(t\\) vaut \\(e^{-\\alpha h}\\), quel que soit \\(t\\) : c\'est la même proportion qu\'au départ.</p>', flex=True))
C += ligne(carte(n, 'rem', 'ce que ça veut dire', r'''<ul class="txt"><li>Si \(X\) est la durée de vie d'un composant, avoir déjà tenu \(t\) minutes ne change rien à ses chances de tenir encore \(h\) minutes : le composant <b>ne s'use pas</b>.</li>
<li>Chez les variables à valeurs dans \(\N^*\), c'est la loi <b>géométrique</b> qui est sans mémoire : l'histogramme de la loi géométrique a la même allure que la courbe de la loi exponentielle.</li></ul>''', flex=True),
  carte(n, 'ex', 'un composant qui ne vieillit pas', etapes(n, [
  r"La durée de vie \(X\) d'un composant, en heures, suit la loi \(\mathscr{E}\big(\frac{1}{1000}\big)\). Il a déjà tenu 500 heures : quelle chance de tenir encore 1 000 heures ?",
  r"Absence de mémoire : \(\mathbb{P}(X \gt 1500 \mid X \gt 500) = \mathbb{P}(X \gt 1000)\).",
  r"\(= e^{-1000/1000} = e^{-1} \approx 0{,}37\) : exactement comme pour un composant neuf."], O), flex=True))

C += exo(1, 'Une variable de loi exponentielle est sans mémoire', 'Programme de colle · prop. 9 point 1, ex. 2.2',
  r"Soient \(\alpha \gt 0\) et \(X \hookrightarrow \mathscr{E}(\alpha)\). Montrer que, pour tous \(t, h \geq 0\), \(\mathbb{P}(X \gt t) \gt 0\) et \(\mathbb{P}(X \gt t + h \mid X \gt t) = \mathbb{P}(X \gt h)\).", [
  ('Écrire \\(\\mathbb{P}(X \\gt x)\\)', calc([(r'\mathbb{P}(X \gt x) = 1 - \mathbb{P}(X \leq x)', 'événement contraire'), (r'= 1 - F(x) = 1 - (1 - e^{-\alpha x})', r'fonction de répartition, pour \(x \geq 0\)'), (r'= e^{-\alpha x}', 'la formule qu\'on va utiliser')]),
   r"Toute la preuve repose sur cette formule. On l'obtient par l'événement contraire, car la fonction de répartition donne \(\mathbb{P}(X \leq x)\), pas \(\mathbb{P}(X \gt x)\)."),
  ('Vérifier que la probabilité conditionnelle existe', r"Pour \(t \geq 0\), \(\mathbb{P}(X \gt t) = e^{-\alpha t} \gt 0\) : on peut conditionner par l'événement \([X \gt t]\).",
   r"On ne peut conditionner que par un événement de probabilité <b>non nulle</b> : c'est pour cela que l'énoncé demande aussi \(\mathbb{P}(X \gt t) \gt 0\)."),
  ('Simplifier l\'intersection', r"Comme \(h \geq 0\), \([X \gt t + h] \subset [X \gt t]\), donc \([X \gt t + h] \cap [X \gt t] = [X \gt t + h]\).",
   r"Dépasser \(t + h\), c'est en particulier dépasser \(t\) : le premier événement est contenu dans le second, et l'intersection se réduit au plus petit."),
  ('Calculer le quotient', calc([(r'\mathbb{P}(X \gt t + h \mid X \gt t) = \frac{\mathbb{P}(X \gt t + h)}{\mathbb{P}(X \gt t)}', 'définition, avec l\'étape 3'), (r'= \frac{e^{-\alpha(t + h)}}{e^{-\alpha t}} = e^{-\alpha h}', 'formule de l\'étape 1'), (r'= \mathbb{P}(X \gt h)', 'encore l\'étape 1')]),
   r"\(e^{-\alpha(t + h)} = e^{-\alpha t} \times e^{-\alpha h}\) : le facteur \(e^{-\alpha t}\) se simplifie, et <b>\(t\) disparaît</b>. C'est exactement ce que veut dire « sans mémoire »."),
  ], r"Pour tous \(t, h \geq 0\), \(\mathbb{P}(X \gt t + h \mid X \gt t) = \mathbb{P}(X \gt h)\) : la loi exponentielle est sans mémoire.",
  r"On ne demande pas la réciproque. Et attention à ne pas écrire \(\mathbb{P}(X \gt x) = 1 - e^{-\alpha x}\) : c'est \(F(x)\), pas son complémentaire.")

C += exo(2, '\\(Y = -\\frac{1}{\\alpha}\\ln(1 - U)\\) suit la loi \\(\\mathscr{E}(\\alpha)\\)', 'Programme de colle · ex. 2.3',
  r"\(U\) est à valeurs dans \([0, 1[\), de loi uniforme sur \([0, 1]\), et \(\alpha \gt 0\). Montrer que \(Y = -\frac{1}{\alpha}\ln(1 - U)\) suit la loi \(\mathscr{E}(\alpha)\), et en déduire une simulation en Python.", [
  ('Vérifier que \\(Y\\) existe, et où elle vit', r'''<div style="display: flex; gap: 40px; align-items: center"><p class="txt" style="flex: 1">\(U\) ne vaut jamais 1, donc \(1 - U \in\, ]0, 1]\) : le logarithme existe. Et \(\ln(1 - U) \leq 0\), donc \(Y \geq 0\).</p>
<div style="display: flex; align-items: center; gap: 14px; font-size: 21px; background: #f2f8f4; border-radius: 10px; padding: 14px 20px"><span>\(U \in [0, 1[\)</span><span class="sans" style="color: #2f7d4a">→</span><span>\(1 - U \in\, ]0, 1]\)</span><span class="sans" style="color: #2f7d4a">→</span><span>\(\ln(1 - U) \leq 0\)</span><span class="sans" style="color: #2f7d4a">→</span><span>\(Y \geq 0\)</span></div></div>''',
   r"Avant tout calcul de loi, on regarde <b>où vit</b> la variable : ici \(Y \geq 0\). C'est la première ligne de la méthode du transfert de loi."),
  ('Le cas \\(x \\lt 0\\)', r"Si \(x \lt 0\), \(\mathbb{P}(Y \leq x) = 0\), car \(Y \geq 0\).", r"\(Y\) ne prend que des valeurs positives : elle ne peut pas être inférieure à un nombre négatif."),
  ('Calculer \\(F_Y(x)\\) pour \\(x \\geq 0\\), une ligne à la fois', calc([
   (r'\mathbb{P}(Y \leq x) = \mathbb{P}\big(-\tfrac{1}{\alpha}\ln(1 - U) \leq x\big)', r'on remplace \(Y\)'),
   (r'= \mathbb{P}\big(\ln(1 - U) \geq -\alpha x\big)', r'on multiplie par \(-\alpha \lt 0\) : le sens change', True),
   (r'= \mathbb{P}\big(1 - U \geq e^{-\alpha x}\big)', r'\(\exp\) est croissante : le sens reste'),
   (r'= \mathbb{P}\big(U \leq 1 - e^{-\alpha x}\big)', r'on isole \(U\)'),
   (r'= 1 - e^{-\alpha x}', r'\(F_U(u) = u\) sur \([0, 1]\)')]),
   r"Ligne 2 : multiplier par un nombre <b>négatif</b> retourne une inégalité (\(2 \leq 3\) mais \(-2 \geq -3\)). Ligne 3 : \(\exp\) est <b>croissante</b>, elle garde le sens. Dernière ligne : \(1 - e^{-\alpha x}\) est bien dans \([0, 1[\), on peut utiliser \(F_U(u) = u\)."),
  ('Reconnaître la loi', r"\(F_Y(x) = 1 - e^{-\alpha x}\) si \(x \geq 0\), \(0\) sinon : c'est la fonction de répartition de \(\mathscr{E}(\alpha)\). Elle est continue sur \(\R\) et \(\mathscr{C}^1\) sauf en 0 : \(Y\) est à densité, et \(Y \hookrightarrow \mathscr{E}(\alpha)\).",
   r"La fonction de répartition <b>caractérise la loi</b> (partie 1) : il suffit de la reconnaître. Vérification express : \(F_Y(0) = 0\) et \(F_Y(x) \to 1\) en \(+\infty\)."),
  ('Simuler en Python', r'''<div class="code">import numpy as np
import numpy.random as rd

def expo(alpha):
    return -np.log(1 - rd.random()) / alpha</div>''', r"<code>rd.random()</code> simule \(U\) : on applique la même formule. C'est la méthode d'<b>inversion</b> : on retourne la fonction \(F\) de la loi voulue."),
  ], r"\(Y = -\frac{1}{\alpha}\ln(1 - U) \hookrightarrow \mathscr{E}(\alpha)\), ce qui donne une simulation de la loi exponentielle à partir de <code>rd.random()</code>.",
  r"Écrire \(\ln U\) : <code>rd.random()</code> peut renvoyer 0, et \(\ln 0\) n'existe pas. Avec \(\ln(1 - U)\), aucun risque, car \(U\) ne vaut jamais 1.")

# ─── 2.4 gamma ───
C += sous(n, '2.4', 'Loi gamma de paramètre \\(\\nu \\gt 0\\)')
g12, g1, g2 = gam(.5), gam(1), gam(2)
C += ligne(carte(n, 'def', 'loi gamma', r'''<p class="txt">Rappel : \(\Gamma(x) = \int_0^{+\infty} t^{x - 1} e^{-t}\,\mathrm{d}t\) pour \(x \gt 0\), avec \(\Gamma(x + 1) = x\,\Gamma(x)\) et \(\Gamma(n) = (n - 1)!\) pour \(n \in \N^*\).</p>
<p class="txt">\(X \hookrightarrow \gamma(\nu)\) si elle admet pour densité :</p>''' + formule(r'f_\nu(x) = \begin{cases} 0 & \text{si } x \leq 0 \\ \dfrac{1}{\Gamma(\nu)}\, x^{\nu - 1} e^{-x} & \text{si } x \gt 0 \end{cases}') +
  r'<p class="txt">On divise par \(\Gamma(\nu)\) exactement pour que l\'aire fasse 1 : \(\int_0^{+\infty} x^{\nu - 1} e^{-x}\,\mathrm{d}x = \Gamma(\nu)\).</p>', flex=True),
  doc(10, 'Trois allures à savoir tracer', graphe([(g12, '#e0a36c', 3.5, None), (g1, O, 4, None), (g2, '#7a3a0a', 4, None)], (-.4, 6), (0, 1.5), W=1000, H=380,
  ticks=[(1, '1'), (2, '2'), (4, '4')], yticks=[(1, '1')],
  labels=[(.18, 1.42, r'\(\nu = \tfrac{1}{2}\) : monte à l\'infini en 0', '#e0a36c', 19), (.6, .7, r'\(\nu = 1\) : c\'est \(\mathscr{E}(1)\)', O, 19), (1.6, .45, r'\(\nu = 2\) : \(x e^{-x}\), maximum en 1', '#7a3a0a', 19)]), flex=True))
C += ligne(carte(n, 'rem', '', r'''<ul class="txt"><li>\(\gamma(1) = \mathscr{E}(1)\) : \(f_1(x) = e^{-x}\), car \(\Gamma(1) = 1\).</li><li>Sauf cas particuliers (\(\nu\) entier), on ne sait <b>pas</b> écrire la fonction de répartition de \(\gamma(\nu)\) sans intégrale.</li><li>Une variable de loi gamma prend presque sûrement ses valeurs dans \(\R^+\).</li></ul>''', flex=True),
  carte(n, 'ex', 'la fonction de répartition de \\(\\gamma(2)\\)', etapes(n, [
  r"\(\Gamma(2) = 1! = 1\), donc \(f_2(t) = t e^{-t}\) pour \(t \gt 0\), et \(F(x) = 0\) pour \(x \leq 0\).",
  r"Pour \(x \gt 0\), par parties : \(\int_0^x t e^{-t}\,\mathrm{d}t = \big[-t e^{-t}\big]_0^x + \int_0^x e^{-t}\,\mathrm{d}t\).",
  r"Donc \(F(x) = -x e^{-x} + 1 - e^{-x} = 1 - (1 + x)e^{-x}\)."], O), flex=True))

# ─── 2.5 normale ───
C += sous(n, '2.5', 'Loi normale, ou de Laplace-Gauss')
C += ligne(carte(n, 'def', 'loi normale centrée réduite \\(\\mathscr{N}(0, 1)\\)', r'''<p class="txt">On sait (intégrales impropres) que \(\int_{-\infty}^{+\infty} e^{-x^2/2}\,\mathrm{d}x = \sqrt{2\pi}\). Donc \(X \hookrightarrow \mathscr{N}(0, 1)\) si elle admet pour densité :</p>''' +
  formule(r'\varphi(x) = \frac{1}{\sqrt{2\pi}}\, e^{-x^2/2}') +
  r'''<p class="txt">On note \(\Phi\) sa fonction de répartition. On ne peut pas l'écrire sans intégrale : \(\Phi(x) = \int_{-\infty}^{x} \frac{1}{\sqrt{2\pi}} e^{-t^2/2}\,\mathrm{d}t\). Cette loi est partout grâce au théorème limite central (plus tard dans l'année).</p><ul class="txt"><li>\(\varphi\) est <b>paire</b> : la cloche est symétrique par rapport à l'axe des ordonnées.</li><li>Son maximum, en 0, vaut \(\frac{1}{\sqrt{2\pi}} \approx 0{,}40\).</li><li>\(\mathbb{P}(-2 \leq X \leq 2) \approx 0{,}95\) : la cloche devient vite très petite.</li></ul>''', flex=True),
  doc(11, 'La cloche et sa fonction de répartition', graphe([(phi, O, 4, None)], (-3.6, 3.6), (0, .45), W=1000, H=240, aires=[(phi, -2, 2, OP)], ticks=[(-2, '-2'), (2, '2')],
  labels=[(-.75, .09, r'\(\approx 0{,}95\)', '#7a3a0a', 22), (1.1, .36, r'\(\varphi\)', O, 22)]) +
  graphe([(Phi, R, 4, None)], (-3.6, 3.6), (0, 1.15), W=1000, H=220, yticks=[(1, '1'), (.5, r'\tfrac{1}{2}')], hlignes=[1, .5], labels=[(2.2, .82, r'\(\Phi\)', R, 22)]) +
  '<p class="pt" style="color: #5b6470">La cloche devient vite très petite : 95&nbsp;% de l\'aire est entre \\(-2\\) et \\(2\\). \\(\\Phi\\) monte en S et vaut \\(\\frac{1}{2}\\) en 0.</p>', flex=True))
C += ligne(carte(n, 'theo', 'deux propriétés de \\(\\Phi\\)', r'''<p class="txt">Si \(X \hookrightarrow \mathscr{N}(0, 1)\) :</p>''' + formule(r'\forall x \in \R, \quad \Phi(-x) = 1 - \Phi(x)') + formule(r'\forall x \geq 0, \quad \mathbb{P}(|X| \leq x) = 2\Phi(x) - 1') +
  r'<p class="txt">Elles viennent de la symétrie de la cloche (exercice 3 ci-dessous).</p>', flex=True),
  carte(n, 'py', 'valeurs de \\(\\Phi\\)', r'''<div class="code">import scipy.special as sp
sp.ndtr(x)     # valeur approchée de Φ(x)
sp.ndtri(y)    # valeur approchée de Φ⁻¹(y), y dans ]0, 1[</div>''' + etapes(n, [
  r"\(\mathbb{P}(-1 \leq X \leq 1) = \Phi(1) - \Phi(-1)\) : <code>sp.ndtr(1) - sp.ndtr(-1)</code> donne environ \(0{,}68\).",
  r"\(\mathbb{P}(|X| \leq u) = 0{,}9 \iff 2\Phi(u) - 1 = 0{,}9 \iff \Phi(u) = 0{,}95\).",
  r"<code>sp.ndtri(0.95)</code> donne \(u \approx 1{,}64\) : 90&nbsp;% de l'aire est entre \(-1{,}64\) et \(1{,}64\)."], B), flex=True))

def bell(aires, labs, W=640):
    return graphe([(phi, O, 3.5, None)], (-3.6, 3.6), (0, .45), W=W, H=250, aires=aires, ticks=[(-1.2, '-x'), (1.2, 'x')], labels=labs)
fig3 = '<div style="display: flex; gap: 30px; justify-content: center">' + bell([(phi, -3.6, -1.2, '#f3c7c7'), (phi, 1.2, 3.6, '#cfe0f3')], [(-3.5, .1, r'\(\Phi(-x)\)', R, 19), (1.5, .1, r'\(1 - \Phi(x)\)', B, 19)]) + \
  bell([(phi, -1.2, 1.2, OP)], [(-1.05, .17, r'\(\mathbb{P}(|X| \leq x)\)', '#7a3a0a', 19)]) + '</div>'
C += exo(3, '\\(\\Phi(-x) = 1 - \\Phi(x)\\) et \\(\\mathbb{P}(|X| \\leq x) = 2\\Phi(x) - 1\\)', 'Programme de colle · prop. 10, ex. 2.4',
  r"\(\Phi\) est la fonction de répartition de \(\mathscr{N}(0, 1)\). Démontrer et illustrer graphiquement : \(\Phi(-x) = 1 - \Phi(x)\) pour tout réel \(x\) et, si \(X \hookrightarrow \mathscr{N}(0, 1)\), \(\mathbb{P}(|X| \leq x) = 2\Phi(x) - 1\) pour tout \(x \geq 0\).", [
  ('Repérer la symétrie', r"La densité \(\varphi(t) = \frac{1}{\sqrt{2\pi}} e^{-t^2/2}\) est <b>paire</b> : \(\varphi(-t) = \varphi(t)\), car \((-t)^2 = t^2\).", r"Toute la preuve vient de là : la cloche est symétrique par rapport à l'axe des ordonnées."),
  ('Changer de variable', calc([(r'\Phi(-x) = \int_{-\infty}^{-x} \varphi(t)\,\mathrm{d}t', 'définition de Φ'), (r'= \int_{x}^{+\infty} \varphi(-u)\,\mathrm{d}u', r'on pose \(u = -t\)'), (r'= \int_{x}^{+\infty} \varphi(u)\,\mathrm{d}u', r'\(\varphi\) est paire')]),
   r"Avec \(u = -t\) (changement affine), les bornes \(-\infty\) et \(-x\) deviennent \(+\infty\) et \(x\), et \(\mathrm{d}t = -\mathrm{d}u\) : le signe moins remet les bornes dans l'ordre."),
  ('Aire totale moins aire à gauche', calc([(r'\int_{x}^{+\infty} \varphi = \int_{-\infty}^{+\infty} \varphi - \int_{-\infty}^{x} \varphi', 'Chasles'), (r'= 1 - \Phi(x)', r'aire totale \(= 1\)')]),
   r"L'aire à droite de \(x\), c'est toute l'aire (qui vaut 1) moins l'aire à gauche de \(x\), qui est \(\Phi(x)\)."),
  ('La seconde relation', calc([(r'\mathbb{P}(|X| \leq x) = \mathbb{P}(-x \leq X \leq x)', r'pour \(x \geq 0\)'), (r'= \Phi(x) - \Phi(-x)', r'\(\mathbb{P}(X = -x) = 0\)'), (r'= \Phi(x) - (1 - \Phi(x)) = 2\Phi(x) - 1', 'première relation')]),
   r"\(|X| \leq x\) veut dire \(-x \leq X \leq x\). Pour une variable à densité, inclure ou non la borne \(-x\) ne change rien."),
  ('Illustrer', fig3, r"À gauche : par symétrie, l'aire à gauche de \(-x\) (rouge) égale l'aire à droite de \(x\) (bleue). À droite : l'aire du milieu vaut 1 moins les deux queues, soit \(1 - 2(1 - \Phi(x))\)."),
  ], r"Pour tout \(x \in \R\), \(\Phi(-x) = 1 - \Phi(x)\) ; pour tout \(x \geq 0\), \(\mathbb{P}(|X| \leq x) = 2\Phi(x) - 1\).")

def nrm(m, s): return lambda x: math.exp(-(x - m) ** 2 / (2 * s * s)) / (s * math.sqrt(2 * math.pi))
C += ligne(carte(n, 'def', 'loi normale \\(\\mathscr{N}(\\mu, \\sigma^2)\\)', r'''<p class="txt">Soient \(\mu \in \R\) et \(\sigma \gt 0\). \(X \hookrightarrow \mathscr{N}(\mu, \sigma^2)\) si elle admet pour densité :</p>''' +
  formule(r'f_{\mu, \sigma}(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\Big(-\frac{(x - \mu)^2}{2\sigma^2}\Big)') +
  r'<p class="txt">C\'est la même cloche, <b>centrée en \(\mu\)</b>, et d\'autant plus <b>étalée</b> que \(\sigma\) est grand.</p>' +
  carte(n, 'demo', '\\(f_{\\mu, \\sigma}\\) est une densité', etapes(n, [r"Positive, continue sur \(\R\).", r"Avec \(t = \frac{x - \mu}{\sigma}\), \(\mathrm{d}x = \sigma\,\mathrm{d}t\) : \(\int_A^B f_{\mu, \sigma} = \int_{(A - \mu)/\sigma}^{(B - \mu)/\sigma} \varphi\).", r"Quand \(A \to -\infty\) et \(B \to +\infty\), cela tend vers \(\int_{-\infty}^{+\infty} \varphi = 1\)."], '#5b6470')), flex=True),
  doc(12, 'Changer \\(\\mu\\) déplace, changer \\(\\sigma\\) étale', graphe([(nrm(0, 1), O, 4, None), (nrm(0, .5), '#7a3a0a', 3.5, None), (nrm(3, 1.6), B, 3.5, '9 6')], (-4, 8), (0, .85), W=1000, H=380,
  ticks=[(0, '0'), (3, '3')], labels=[(.35, .78, r'\(\mathscr{N}(0, 0{,}5^2)\)', '#7a3a0a', 19), (-3.6, .3, r'\(\mathscr{N}(0, 1)\)', O, 19), (4.6, .26, r'\(\mathscr{N}(3, 1{,}6^2)\)', B, 19)]), flex=True))
C += ligne(carte(n, 'ex', 'calculer \\(\\int_{-\\infty}^{+\\infty} \\exp(-x^2 + x + 1)\\,\\mathrm{d}x\\)', etapes(n, [
  r"Forme canonique : \(-x^2 + x + 1 = -\big(x - \frac{1}{2}\big)^2 + \frac{5}{4}\).",
  r"Avec \(\mu = \frac{1}{2}\) et \(2\sigma^2 = 1\) : \(e^{-(x - \frac{1}{2})^2} = \sigma\sqrt{2\pi}\, f_{\mu, \sigma}(x) = \sqrt{\pi}\, f_{\mu, \sigma}(x)\).",
  r"L'aire sous la densité vaut 1, donc l'intégrale converge et vaut \(e^{5/4}\sqrt{\pi}\)."], O), flex=True),
  note('piege', r"Le second paramètre est la <b>variance</b> \(\sigma^2\), pas \(\sigma\) : \(\mathscr{N}(0, 4)\) a pour \(\sigma\) la valeur 2. Et le facteur est \(\frac{1}{\sigma\sqrt{2\pi}}\), pas \(\frac{1}{\sigma^2\sqrt{2\pi}}\).") +
  note('retenir', r"Uniforme : un plateau. Exponentielle : \(\mathbb{P}(X \gt x) = e^{-\alpha x}\), sans mémoire. Gamma : \(\frac{1}{\Gamma(\nu)} x^{\nu - 1} e^{-x}\). Normale : une cloche centrée en \(\mu\), \(\Phi(-x) = 1 - \Phi(x)\)."))

open('src-Partie2.dc.html', 'w').write(page('Le grand tableau, partie 2', typo(C)))
print('ok')
