#!/usr/bin/env python3
"""Écrit dans les pages les chiffres et contenus que leur script recalcule à l'ouverture.

Certaines pages d'accueil (Cours ECG, L'Humanité, les deux pages « Mes langues ») calculent leurs chiffres et leurs
cartes en lisant d'autres pages du site. Tant que ce calcul n'est pas fini, le visiteur voyait les valeurs écrites à la
main dans le HTML, souvent périmées (« 15 auteurs » au lieu de 20, une vieille liste de langues). Ce script ouvre chaque
page dans Chromium (navigateur neuf, sans compte ni historique), attend la fin des scripts et recopie le résultat dans
le fichier : le premier affichage est donc déjà juste, pour tout le monde.

À lancer à chaque mise en ligne (section 2 de CLAUDE.md), après les autres scripts. On peut le relancer sans risque.
Usage : python3 outils/statiques.py
"""
import functools
import html
import http.server
import json
import os
import re
import socketserver
import sys
import threading

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Page → éléments à recopier. ("texte", id) : textContent ; ("html", id) : innerHTML ;
# ("suite", sélecteur CSS, motif de la balise ouvrante) : textContent de chaque élément, dans l'ordre ;
# ("langues",) : données de langues-accueil.js, écrites dans <script type="application/json" id="la-donnees">.
PAGES = {
    'cours-ecg.html': [
        ('suite', '[data-compte]', r'<span[^>]*\bdata-compte\b[^>]*>'),
        ('suite', '[data-titre]', r'<span[^>]*\bdata-titre\b[^>]*>'),
        ('texte', 'lecons'),
    ],
    'humanite.html': [('texte', i) for i in (
        'nbLivres', 'nbFilms', 'nbArt', 'nbMus', 'nbAuteurs', 'cLitt', 'cCine', 'cArt', 'cMus',
        'jLitt', 'jCine', 'jArt', 'jMus', 'jAut', 't-auteurs')] + [('html', 'auteursCartes'), ('html', 'dernieres')],
    'premiere_annee/langues/index.html': [('langues',)],
    'deuxieme_annee/langues/index.html': [('langues',)],
}


def serveur():
    gest = functools.partial(http.server.SimpleHTTPRequestHandler, directory=RACINE)
    gest.log_message = lambda *a: None
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), gest)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def fin_balise(src, debut, ouverte):
    """Position de la balise fermante qui correspond à la balise ouvrante finissant en `ouverte`."""
    nom = re.match(r'<(\w+)', src[debut:]).group(1)
    motif = re.compile(r'<(/?)' + nom + r'\b[^>]*?(/?)>', re.I)
    prof, pos = 1, ouverte
    while True:
        m = motif.search(src, pos)
        if not m:
            raise ValueError('balise <%s> non fermée' % nom)
        if m.group(1):
            prof -= 1
            if prof == 0:
                return m.start()
        elif not m.group(2):
            prof += 1
        pos = m.end()


def remplacer(src, motif_ouvrant, contenus):
    """Remplace le contenu des éléments dont la balise ouvrante suit `motif_ouvrant`, dans l'ordre."""
    morceaux, pos, n = [], 0, 0
    for m in re.finditer(motif_ouvrant, src):
        if n >= len(contenus) or m.start() < pos:
            break
        f = fin_balise(src, m.start(), m.end())
        morceaux += [src[pos:m.end()], contenus[n]]
        pos, n = f, n + 1
    if n != len(contenus):
        raise ValueError('%s : %d éléments trouvés dans le fichier, %d dans la page' % (motif_ouvrant, n, len(contenus)))
    return ''.join(morceaux) + src[pos:]


def main():
    from playwright.sync_api import sync_playwright
    srv = serveur()
    base = 'http://127.0.0.1:%d/' % srv.server_address[1]
    chemin_nav = os.environ.get('CHROMIUM_PATH') or ('/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None)
    lancer = {'executable_path': chemin_nav} if chemin_nav else {}
    changes = 0
    with sync_playwright() as pw:
        nav = pw.chromium.launch(**lancer)
        for chemin, regles in PAGES.items():
            ctx = nav.new_context(viewport={'width': 1280, 'height': 900})
            page = ctx.new_page()
            # Ni compte, ni statistiques, ni éditeur : la page telle qu'un visiteur neuf la voit.
            page.route(re.compile(r'/(auth|editeur|recherche)\.js(\?|$)'), lambda r: r.fulfill(body='', content_type='text/javascript'))
            page.route(re.compile(r'supabase'), lambda r: r.abort())
            page.goto(base + chemin, wait_until='load')
            page.wait_for_load_state('networkidle')
            page.wait_for_timeout(800)
            fichier = os.path.join(RACINE, chemin)
            src = avant = open(fichier, encoding='utf-8').read()
            for r in regles:
                if r[0] == 'texte':
                    t = page.eval_on_selector('#' + r[1], 'e => e.textContent')
                    src = remplacer(src, r'<\w+[^>]*\bid="%s"[^>]*>' % re.escape(r[1]), [html.escape(t, quote=False)])
                elif r[0] == 'html':
                    h = page.eval_on_selector('#' + r[1], 'e => e.innerHTML')
                    h = h.replace(base, '')
                    src = remplacer(src, r'<\w+[^>]*\bid="%s"[^>]*>' % re.escape(r[1]), [h])
                elif r[0] == 'suite':
                    ts = page.eval_on_selector_all(r[1], 'l => l.map(e => e.textContent)')
                    src = remplacer(src, r[2], [html.escape(t, quote=False) for t in ts])
                elif r[0] == 'langues':
                    d = page.evaluate('window.ECGLanguesDonnees || null')
                    if not d:
                        raise SystemExit('❌ %s : données des langues introuvables' % chemin)
                    j = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace(base, '/').replace('</', '<\\/')
                    bloc = '<script type="application/json" id="la-donnees">' + j + '</script>\n'
                    if 'id="la-donnees"' in src:
                        src = re.sub(r'<script type="application/json" id="la-donnees">.*?</script>\n', lambda m: bloc, src, flags=re.S)
                    else:
                        i = src.index('<script src="../../flashcards/synchro.js">')
                        src = src[:i] + bloc + src[i:]
            ctx.close()
            if src != avant:
                open(fichier, 'w', encoding='utf-8').write(src)
                changes += 1
                print('✅ %s : mis à jour' % chemin)
            else:
                print('✅ %s : déjà à jour' % chemin)
        nav.close()
    srv.shutdown()
    return 0


if __name__ == '__main__':
    sys.exit(main())
