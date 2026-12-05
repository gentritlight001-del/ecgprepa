#!/usr/bin/env python3
"""PDF du sujet de concours d'anglais.

    python3 outils/concours/generer.py outils/concours/sujet-25-ans-11-septembre.html \
        deuxieme_annee/langues/anglais/concours/sujet-25-ans-apres-le-11-septembre.pdf
"""
import os, sys
from playwright.sync_api import sync_playwright
src, dst = os.path.abspath(sys.argv[1]), sys.argv[2]
pied = ('<div style="width:100%;font:8px IBM Plex Mono,monospace;letter-spacing:.1em;color:#5a6275;'
        'padding:0 21mm;display:flex;justify-content:space-between"><span>ECG PRÉPA · ANGLAIS · SUJET DE CONCOURS</span>'
        '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
with sync_playwright() as p:
    try:
        nav = p.chromium.launch()
    except Exception:
        nav = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH", "/opt/pw-browsers/chromium"))
    page = nav.new_page()
    page.goto("file://" + src, wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.pdf(path=dst, prefer_css_page_size=True, print_background=True, display_header_footer=True,
             header_template="<span></span>", footer_template=pied)
    nav.close()
from pypdf import PdfReader
print(len(PdfReader(dst).pages), "pages")
