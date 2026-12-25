#!/usr/bin/env python3
"""Résumé PDF (mode focus imprimé, A4) d'un cours d'Humanité.

    python3 outils/cours-humanite-pdf.py humanite/cours-humanite/Cours/cours2.html \
        humanite/cours-humanite/Cours/resume-cours2.pdf

Ouvre la page en mode focus (auth.js vide) et l'imprime avec la feuille CSS ci-dessous :
titre et image du héros, puis les mots, les auteurs et les œuvres (focus.css). À relancer après toute
modification du mode focus."""
import functools, http.server, io, os, sys, threading
from urllib.parse import unquote, urlparse
from PIL import Image
from playwright.sync_api import sync_playwright

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = """
@page { size: A4; margin: 8mm 10mm; }
* { -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; }
html, body { background: #fff !important; font-size: 9.6pt !important; }
body > :not(.ch-hero):not(.fc):not(style) { display: none !important; }
nav, .toc-bar, .content, .back-to-top, .credit-cours, .hl-fab, .hl-ui, .hl-panel { display: none !important; }
.ch-hero { display: grid !important; grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr) !important; grid-template-rows: auto auto auto !important; grid-template-areas: none !important; gap: 4px 24px; align-items: center; padding: 0 0 12px; margin: 0; max-width: none; }
.ch-hero > * { grid-area: auto !important; grid-column: 1 !important; margin: 0 !important; }
.ch-hero .ch-hero-media { grid-column: 2 !important; grid-row: 1 / 4 !important; width: 100% !important; }
.ch-hero-media img { width: 100% !important; height: 100% !important; object-fit: cover; }
.ch-hero-media > div:first-child { border-radius: 12px !important; box-shadow: none !important; }
.ch-hero-media > div:last-child { font-size: 7pt !important; margin-top: 3px !important; }
.ch-hero .chap-label { align-self: end; font: 700 8pt var(--titre); letter-spacing: .14em; text-transform: uppercase; color: var(--accent); }
.ch-hero h1 { font: 800 27pt/1.02 var(--titre); letter-spacing: -.03em; color: var(--encre); }
.ch-hero p { align-self: start; font-size: 10.5pt; line-height: 1.4; }
/* le mode focus garde sa mise en page d'ordinateur, réduite à la largeur de la feuille */
.fc { display: block !important; padding: 0 !important; width: 1080px; zoom: .665; }
.fd-w { padding-left: 0 !important; padding-right: 0 !important; max-width: none !important; }
.fd-tete { padding-top: 6px !important; padding-bottom: 20px !important; }
.fd-tete h2 { font-size: 34px !important; }
.fd-mots, .fd-fin { border-radius: 14px; break-inside: avoid; }
.fd-mots .fd-w, .fd-fin .fd-w { padding: 26px 32px 28px !important; }
.fd-mots .fd-w { grid-template-columns: repeat(3, minmax(0, 1fr)) !important; gap: 36px !important; }
.fd-fin .fd-w { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; }
.fd-auteurs { padding-top: 28px !important; padding-bottom: 0 !important; }
.fd-q { margin-bottom: 20px !important; padding-top: 8px; }
.fd-q > h2, .fd-rep, .fd-oeuvres h2 { break-after: avoid; }
.fd-rep { margin: 4px 0 16px !important; }
.fd-g3 { grid-template-columns: repeat(3, minmax(0, 1fr)) !important; }
.fd-g2 { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; gap: 22px 36px !important; }
/* œuvres en petit : vignette à gauche, texte à droite */
.fd-g4 { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; margin-top: 18px !important; gap: 18px 36px !important; }
.fd-oeuvres .fd-g3 { gap: 18px 28px !important; }
.fd-o { display: grid !important; grid-template-columns: 112px minmax(0, 1fr) !important; grid-template-rows: repeat(3, auto) 1fr !important; grid-row: auto !important; column-gap: 16px !important; row-gap: 4px !important; }
.fd-o .fd-ph { grid-row: 1 / 5; margin: 0 !important; aspect-ratio: auto !important; min-height: 138px; }
.fd-o .fd-ph img { position: absolute; inset: 0; }
.fd-g3 .fd-a { display: flex !important; flex-direction: column; grid-row: auto !important; gap: 8px; }
.fd-a, .fd-o { break-inside: avoid; }
.fd-g3 .fd-a .fd-ph { aspect-ratio: 3 / 2; flex: none; }
.fd-o h3 { font-size: 20px !important; } .fd-o .fd-tx { font-size: 16.5px !important; line-height: 1.4 !important; }
.fd-oeuvres { border-top: 0 !important; background: #fff !important; }
.fd-oeuvres .fd-w { padding-top: 0 !important; padding-bottom: 26px !important; }
.fd-oeuvres h2 { margin-bottom: 14px !important; }
a.fd-ph::after { display: none !important; }
"""


def main(src, dst):
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=RACINE))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or ('/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None))
        page = nav.new_page(viewport={'width': 1280, 'height': 900})
        page.route('**/auth.js', lambda r: r.fulfill(body='', content_type='text/javascript'))
        # images en JPEG à la taille utile : sinon le PDF pèse près de 20 Mo
        def image(r):
            im = Image.open(os.path.join(RACINE, unquote(urlparse(r.request.url).path).lstrip('/'))).convert('RGB')
            im.thumbnail((760, 760)); t = io.BytesIO(); im.save(t, 'JPEG', quality=84)
            r.fulfill(body=t.getvalue(), content_type='image/jpeg')
        page.route('**/*.webp', image)
        page.add_init_script("localStorage.setItem('ecg-cours:focus','1')")
        page.goto('http://127.0.0.1:%d/%s' % (srv.server_address[1], os.path.relpath(os.path.abspath(src), RACINE)), wait_until='networkidle')
        # les règles @media print de la page visent le cours complet : on les retire
        page.evaluate("""() => { for (const s of document.styleSheets) { let r; try { r = s.cssRules } catch (e) { continue }
            for (let i = r.length - 1; i >= 0; i--) if (r[i].media && /print/.test(r[i].media.mediaText)) s.deleteRule(i) } }""")
        page.evaluate("document.querySelectorAll('img').forEach(i => i.loading = 'eager')")
        page.wait_for_load_state('networkidle')
        page.add_style_tag(content=CSS)
        page.evaluate("t => document.title = t", page.inner_text('.chap-label').split('·')[0].strip().capitalize() + ' · Les mots, les auteurs, les œuvres')
        page.pdf(path=dst, format='A4', print_background=True, prefer_css_page_size=True)
        nav.close()
    srv.shutdown()
    from pypdf import PdfReader
    print('✅ %s : %d pages' % (dst, len(PdfReader(dst).pages)))


main(*sys.argv[1:3])
