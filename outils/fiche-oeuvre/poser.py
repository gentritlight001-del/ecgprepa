#!/usr/bin/env python3
"""Pose l'aperçu et le bouton « Imprimer » de la fiche PDF dans « L'essentiel » d'une page d'œuvre.

    python3 outils/fiche-oeuvre/poser.py le-cri   # après generer.py le-cri

Relançable : met à jour l'adresse du PDF et de l'aperçu (?v=<empreinte>)."""
import hashlib, json, os, re, sys
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(os.path.dirname(ICI))
slug = sys.argv[1]
o = json.load(open(os.path.join(ICI, slug + ".json"), encoding="utf-8"))
d = os.path.join(RACINE, "humanite", o["rubrique"]); page = os.path.join(d, slug + ".html")
v = lambda f: hashlib.md5(open(os.path.join(d, f), "rb").read()).hexdigest()[:8]
pdf, ap = f"fiche-{slug}.pdf", f"images/fiche-{slug}-apercu.webp"
CSS = """
  /* ─── Fiche à imprimer (outils/fiche-oeuvre/poser.py) ─── */
  .essentiel-these .notions { margin-top: 16px; }
  .fiche-pdf { flex: 0 1 auto; display: flex; align-items: center; gap: 18px; border-left: 1px solid var(--ligne); padding-left: 32px; font-family: var(--titre); }
  .fiche-pdf img { display: block; width: 104px; height: auto; box-shadow: 0 4px 14px rgba(24,24,27,0.22); }
  .fiche-pdf-titre { font-weight: 700; font-size: 1.06rem; line-height: 1.3; margin-bottom: 10px; }
  .fiche-pdf-bouton { display: inline-flex; align-items: center; gap: 9px; min-height: 46px; padding: 11px 20px; border-radius: 999px; background: var(--c); color: #fff; font-weight: 700; font-size: 1rem; line-height: 1.4; text-decoration: none; }
  .fiche-pdf-bouton:hover { background: var(--encre); }
  .fiche-pdf a:focus-visible { outline: 3px solid var(--encre); outline-offset: 3px; }
  @media (max-width: 900px) { .fiche-pdf { flex: 1 1 100%; border-left: 0; padding-left: 0; border-top: 1px solid var(--ligne); padding-top: 20px; } .fiche-pdf img { width: 92px; } }
  @media print { .fiche-pdf { display: none; } }
"""
BLOC = f"""<div class="fiche-pdf">
      <a href="{pdf}?v={v(pdf)}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true"><img src="{ap}?v={v(ap)}" alt="" width="104" height="147"></a>
      <div>
        <div class="fiche-pdf-titre">La fiche en une page</div>
        <a class="fiche-pdf-bouton" href="{pdf}?v={v(pdf)}" target="_blank" rel="noopener" aria-label="Imprimer la fiche en une page (PDF)"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 9V3h10v6M7 18H4v-8h16v8h-3M7 14h10v7H7z"/></svg>Imprimer</a>
      </div>
    </div>"""
s = open(page, encoding="utf-8").read()
if '<div class="fiche-pdf">' in s:
    s = re.sub(re.escape(pdf) + r"\?v=\w+", f"{pdf}?v={v(pdf)}", s)
    s = re.sub(re.escape(ap) + r"\?v=\w+", f"{ap}?v={v(ap)}", s)
else:
    m = re.search(r'(<div class="essentiel-these">.*?)\s*</div>\s*(<ul class="notions".*?</ul>)', s, re.S)
    if not m or s.count("</style>") < 1: sys.exit("❌ bloc « L'essentiel » introuvable")
    s = s[:m.start()] + m[1] + "\n      " + m[2] + "\n    </div>\n    " + BLOC + s[m.end():]
    s = s.replace("</style>", CSS + "</style>", 1)
open(page, "w", encoding="utf-8").write(s); print("✅", page)
