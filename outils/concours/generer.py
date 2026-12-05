#!/usr/bin/env python3
"""PDF du sujet de concours d'anglais (papier crème, double filet, numérotation en pied).

    python3 outils/concours/generer.py outils/concours/sujet-25-ans-11-septembre.html \
        deuxieme_annee/langues/anglais/concours/sujet-25-ans-apres-le-11-septembre.pdf

Le texte est imprimé sur fond transparent (en-têtes et pieds par les marges de @page),
puis fusionné sur un fond crème avec double filet, page par page (le fond d'une page
ne couvre pas ses marges dans Chromium).
"""
import os, sys, tempfile
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
src, dst = os.path.abspath(sys.argv[1]), sys.argv[2]
FOND = """<style>@page{size:A4;margin:0}html,body{margin:0;background:#f3efe6}
.a{position:fixed;inset:6mm;border:1px solid #15171c}.b{position:fixed;inset:7.4mm;border:.5px solid #15171c}</style><div class=a></div><div class=b></div>"""
tmp = tempfile.mkdtemp()
txt, fond = os.path.join(tmp, "txt.pdf"), os.path.join(tmp, "fond.pdf")
with sync_playwright() as p:
    try:
        nav = p.chromium.launch()
    except Exception:
        nav = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH", "/opt/pw-browsers/chromium"))
    page = nav.new_page()
    page.goto("file://" + src, wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.pdf(path=txt, prefer_css_page_size=True, print_background=True)
    page.set_content(FOND)
    page.pdf(path=fond, prefer_css_page_size=True, print_background=True)
    nav.close()
w = PdfWriter()
for pg in PdfReader(txt).pages:
    pg.merge_page(PdfReader(fond).pages[0], over=False)
    w.add_page(pg)
w.write(dst)
print(len(w.pages), "pages")
