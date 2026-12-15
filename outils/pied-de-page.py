#!/usr/bin/env python3
"""Pose le pied de page commun du site (pied.css) dans les pages listées.

Remplace le bloc entre <!-- pied:debut --> et <!-- pied:fin -->, ou, la première fois,
le dernier <footer …>…</footer> de la page, et relie pied.css dans le <head>.
Les liens sont absolus (« /cours-ecg.html ») pour servir aussi à 404.html.
Pour un membre connecté, auth.js montre les liens [data-membre] et cache [data-invite].
Relancer après toute modification du gabarit ci-dessous : python3 outils/pied-de-page.py
"""
import re, sys, pathlib

RACINE = pathlib.Path(__file__).resolve().parent.parent
PAGES = ['index.html', 'accueil.html', 'login.html', 'nouveautes.html', 'newsletters.html', 'newsletter.html',
         'abonnement.html', 'tarifs.html', 'contact.html', '404.html', 'mentions-legales.html', 'cgu.html',
         'cgv.html', 'confidentialite.html', 'desinscription.html']

ACCUEIL = "if(window.ECGAuth&&ECGAuth.current()){this.href='/index.html'}"
PIED = f'''<!-- pied:debut -->
<footer class="pied">
  <div class="pied-grille">
    <div class="pied-marque">
      <a class="pied-logo" href="/accueil.html" onclick="{ACCUEIL}">ECG Prépa</a>
      <p class="pied-phrase">Toute la prépa ECG au même endroit&nbsp;: cours, actualité, langues et concours, en 1re et 2e année.</p>
      <span class="pied-beta">● Version bêta</span>
    </div>
    <div class="pied-col" role="navigation" aria-label="Le site">
      <p class="pied-titre">Le site</p>
      <a href="/cours-ecg.html"><i style="background:#c8a96e"></i>Cours ECG</a>
      <a href="/concours.html"><i style="background:#7c9ec9"></i>Concours</a>
      <a href="/humanite.html"><i style="background:#9ecba0"></i>L’Humanité</a>
      <a href="/actualites/actualites.html"><i style="background:#c84a4a"></i>Actualité</a>
    </div>
    <div class="pied-col" role="navigation" aria-label="Ton compte">
      <p class="pied-titre">Ton compte</p>
      <a href="/login.html#inscription" data-invite>Créer un compte</a>
      <a href="/login.html#connexion" data-invite>Se connecter</a>
      <a href="/newsletters.html" data-invite>Les newsletters</a>
      <a href="/abonnement.html" data-membre hidden>Mon abonnement</a>
      <a href="/newsletter.html" data-membre hidden>Mes newsletters</a>
      <a href="/favoris.html" data-membre hidden>Mes favoris</a>
      <a href="/tarifs.html">Premium</a>
    </div>
    <div class="pied-col" role="navigation" aria-label="Informations">
      <p class="pied-titre">Informations</p>
      <a href="/contact.html">Contact</a>
      <a href="/mentions-legales.html">Mentions légales</a>
      <a href="/cgu.html">CGU et CGV</a>
      <a href="/confidentialite.html">Confidentialité</a>
    </div>
  </div>
  <div class="pied-bas"><span>© 2026 ECG Prépa</span><span>Une erreur sur une page&nbsp;? <a href="/contact.html?motif=erreur" data-signaler>Signale-la</a></span></div>
</footer>
<!-- pied:fin -->'''

def poser(page):
    p = RACINE / page
    s = p.read_text(encoding='utf-8')
    if '<!-- pied:debut -->' in s:
        s = re.sub(r'<!-- pied:debut -->.*?<!-- pied:fin -->', lambda m: PIED, s, flags=re.S)
    else:
        fins = [m for m in re.finditer(r'<footer\b[^>]*>.*?</footer>', s, flags=re.S)]
        if not fins:
            print(f'⚠️  {page} : aucun <footer>, rien posé'); return
        m = fins[-1]
        s = s[:m.start()] + PIED + s[m.end():]
    if 'pied.css' not in s:
        s = s.replace('</head>', '<link rel="stylesheet" href="/pied.css">\n</head>', 1)
    p.write_text(s, encoding='utf-8')
    print(f'✅ {page}')

for page in (sys.argv[1:] or PAGES):
    poser(page)
