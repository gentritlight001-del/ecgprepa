#!/usr/bin/env python3
"""Résumé PDF (mode focus imprimé, A4) d'un cours d'Humanité.

    python3 outils/cours-humanite-pdf.py humanite/cours-humanite/Cours/cours3.html \
        humanite/cours-humanite/Cours/resume-cours3.pdf

Ouvre la page en mode focus (auth.js vide) et l'imprime avec la feuille CSS ci-dessous :
titre et image du héros, plan, puis les parties du cours focus. À relancer après toute
modification du mode focus."""
import functools, http.server, os, sys, threading
from playwright.sync_api import sync_playwright

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = """
@page { size: A4; margin: 8mm 10mm; }
* { -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; }
html, body { background: #fff !important; font-size: 9.6pt !important; }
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
.fc { display: block !important; padding: 0 !important; max-width: none !important; }
.fc-tete { padding: 16px 20px !important; gap: 20px !important; margin: 0 !important; border-radius: 14px !important; grid-template-columns: 1.1fr 1fr !important; }
.fc-q { font-size: 13pt !important; margin-bottom: 10px !important; }
.fc-these { font-size: 9.6pt !important; padding: 10px 12px !important; border-radius: 10px !important; }
.fc-plan { gap: 7px !important; } .fc-plan li { padding-bottom: 7px !important; } .fc-plan b { font-size: 9.6pt !important; }
.fc-plan li > span a { font-size: 7.6pt !important; }
.fc-p { border: 0 !important; padding: 0 !important; margin-top: 11px !important; }
.fc-pt { grid-template-columns: auto 1fr !important; gap: 14px !important; padding-bottom: 8px !important; break-inside: avoid; break-after: avoid; }
.fc-num { font-size: 34pt !important; } .fc-pt h2 { font-size: 14pt !important; margin: 2px 0 4px !important; } .fc-idee { font-size: 9.6pt !important; }
.fc-sp { display: block !important; padding: 7px 0 !important; }
.fc-g { display: flex; justify-content: space-between; align-items: end; gap: 20px; margin-bottom: 8px; break-inside: avoid; break-after: avoid; }
.fc-g h3 { font-size: 11.5pt !important; margin: 0 !important; } .fc-g h3 i { font-size: 7.5pt !important; margin-bottom: 2px !important; }
.fc-chiffre { padding: 6px 10px !important; border-radius: 8px !important; max-width: 46%; }
.fc-chiffre b { font-size: 10.5pt !important; } .fc-chiffre span { font-size: 7.4pt !important; margin-top: 1px !important; }
.fc-d { gap: 6px !important; }
.fc-arg { padding-left: 26px !important; break-inside: avoid; }
.fc-arg::before { width: 17px !important; height: 17px !important; font: 800 7.6pt/17px var(--titre) !important; }
.fc-arg > p { font-size: 9.6pt !important; line-height: 1.42 !important; } .fc-arg > p + p { margin-top: 4px !important; }
.fc-arg > .fc-ex { font-size: 9pt !important; padding: 5px 9px !important; border-radius: 7px !important; }
.fc-def { font-size: 9.2pt !important; padding: 7px 11px !important; border-radius: 8px !important; break-inside: avoid; } .fc-def b { font-size: 8.4pt !important; }
.fc-ex span, .fc-def span, .fc-concl span { font-size: 6.6pt !important; }
.fc-concl { font-size: 10pt !important; padding: 10px 14px !important; margin: 4px 0 6px !important; border-radius: 10px !important; break-inside: avoid; }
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
        page.add_init_script("localStorage.setItem('ecg-cours:focus','1')")
        page.goto('http://127.0.0.1:%d/%s' % (srv.server_address[1], os.path.relpath(os.path.abspath(src), RACINE)), wait_until='networkidle')
        # les règles @media print de la page visent le cours complet : on les retire
        page.evaluate("""() => { for (const s of document.styleSheets) { let r; try { r = s.cssRules } catch (e) { continue }
            for (let i = r.length - 1; i >= 0; i--) if (r[i].media && /print/.test(r[i].media.mediaText)) s.deleteRule(i) } }""")
        page.add_style_tag(content=CSS)
        page.evaluate("t => document.title = t", page.inner_text('.chap-label').split('·')[0].strip().capitalize() + ' · Le cours en 10 minutes')
        page.pdf(path=dst, format='A4', print_background=True, prefer_css_page_size=True)
        nav.close()
    srv.shutdown()
    from pypdf import PdfReader
    print('✅ %s : %d pages' % (dst, len(PdfReader(dst).pages)))


main(*sys.argv[1:3])
