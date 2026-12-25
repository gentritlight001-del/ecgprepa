#!/usr/bin/env python3
"""Fiche à imprimer d'une œuvre de l'Humanité (une page A4, gabarit « La colonne »).

    python3 outils/fiche-oeuvre/generer.py le-cri            # écrit humanite/art/fiche-le-cri.pdf
    python3 outils/fiche-oeuvre/generer.py le-cri --png x.png  # et une image pour vérifier

Fiche auteur (« rubrique » : « auteur », modèle rousseau.json) : écrit
humanite/cours-humanite/Fiches auteurs/fiche-<slug>.pdf.

Contenu : outils/fiche-oeuvre/<slug>.json (copier le-cri.json, garder les longueurs).
Le script refuse une page qui déborde ou trop serrée."""
import io, json, os, re, subprocess, sys, tempfile
from PIL import Image
from playwright.sync_api import sync_playwright

ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(os.path.dirname(ICI))
RUB = {  # rubrique : nom, titre des quatre éléments à citer
    "art": ("Art", "Les détails à citer"),
    "cinema": ("Cinéma", "Les scènes à citer"),
    "litterature": ("Littérature", "Les passages à citer"),
    "musique": ("Musique", "Les moments à écouter"),
    "auteur": ("Philosophe", "Les notions à citer"),
}
def dossier(rub):
    return os.path.join(RACINE, "humanite", "cours-humanite/Fiches auteurs" if rub == "auteur" else rub)

CSS = """
@page{size:794px 1123px;margin:0} *{box-sizing:border-box} body{margin:0}
.p{position:relative;width:794px;height:1123px;overflow:hidden;background:#fff;color:#1a1f22;font-family:'Schibsted Grotesk',sans-serif;
 -webkit-print-color-adjust:exact;print-color-adjust:exact}
.g{position:absolute;left:0;top:0;width:270px;height:1123px;background:var(--t);display:flex;flex-direction:column}
.g>img{display:block;width:270px;height:392px;object-fit:cover;flex:none}
.g>img.carre{height:270px} /* pochette : entière */
.g .duo{flex:none;height:392px;display:flex;flex-direction:column;justify-content:space-between} .duo img{display:block;width:270px} .duo .det-img{flex:1;min-height:0;object-fit:cover;margin-bottom:4px}
.gt{flex:1;padding:20px 24px 30px;display:flex;flex-direction:column;justify-content:space-between;font-size:15px;line-height:21px}
.lab{font-weight:700;line-height:20px;color:var(--c);margin-bottom:3px} .rap{margin-bottom:5px}
.cit{font-family:'Young Serif',serif;font-size:22px;line-height:29px;color:var(--c)} .src{font-size:12.5px;line-height:17px;margin-top:5px}
.pied{position:absolute;left:298px;right:34px;bottom:18px;display:flex;justify-content:space-between;font-size:13px;line-height:18px;border-top:1px solid #d9dcdd;padding-top:7px;color:#566066} .pied b{color:var(--c)}
.d{position:absolute;left:270px;top:0;width:524px;height:1077px;padding:26px 34px 30px 28px;display:flex;flex-direction:column;justify-content:space-between;font-size:16px;line-height:22.5px}
.rub{font-weight:700;font-size:14px;line-height:18px;color:var(--c)}
h1{margin:0;font:400 60px/64px 'Young Serif',serif} h1.long{font-size:42px;line-height:47px} h1.acc{padding-top:7px}
h2{margin:0 0 6px;font:400 21px/26px 'Young Serif',serif;color:var(--c)} p{margin:0}
.these{margin-top:6px;font-size:17.5px;line-height:24px;font-weight:600;text-wrap:balance}
.det{display:grid;grid-template-columns:1fr 1fr;gap:10px 20px} .det b{display:block}
.ide{display:grid;gap:10px} .ide>div{display:grid;grid-template-columns:24px 1fr;gap:8px} .n{font:400 27px/27px 'Young Serif',serif;color:var(--c)}
.cop{border:1.5px solid var(--c);padding:12px 15px;display:grid;gap:8px} .cop b{color:var(--c)}
"""

def nb(s):
    f = lambda t: re.sub(r" ([:;!?»%])", "\u00a0\\1", t).replace("« ", "«\u00a0")
    return "".join(p if p.startswith("<") else f(p) for p in re.split(r"(<[^>]+>)", s))

def couleurs(o):
    """La fiche a les couleurs de sa page sur le site : --c et --c-soft."""
    html = open(os.path.join(dossier(o["rubrique"]), slug + ".html"), encoding="utf-8").read()
    if o["rubrique"] == "auteur":  # une seule couleur, --accent ; le fond est la même, très éclaircie
        c = re.search(r"--accent:\s*(#[0-9a-fA-F]{6})", html).group(1)
        return [c, "#" + "".join(f"{round(255 - (255 - int(c[i:i+2], 16)) * .11):02x}" for i in (1, 3, 5))]
    return [re.search(rf"{v}:\s*(#[0-9a-fA-F]{{3,6}})", html).group(1) for v in ("--c", "--c-soft")]

def page(o):
    nom, cite = RUB[o["rubrique"]]
    nom = o.get("metier", nom)  # auteur : « Philosophe », « Psychanalyste »…
    c, t = couleurs(o)
    img = "file://" + os.path.normpath(os.path.join(ICI, o["image"]))
    if o.get("detail"):  # œuvre en largeur : un détail en grand, l'œuvre entière dessous
        visuel = f'<div class="duo"><img class="det-img" src="file://{os.path.normpath(os.path.join(ICI, o["detail"]))}" alt=""><img src="{img}" alt=""></div>'
    else:
        visuel = f"""<img{' class="carre"' if o["rubrique"] == "musique" else ""} src="{img}" style="object-position:{o.get('cadrage', '50% 50%')}" alt="">"""
    legende = f'<div class="src">{o["legende"]}</div>' if o.get("legende") else ""
    # musique : la pochette carrée laisse la place d'un bloc de plus
    posterite = f'<div><div class="lab">Sa postérité</div>{o["posterite"]}</div>\n' if o.get("posterite") else ""
    oeuvres = '<div><div class="lab">Ses œuvres clés</div>' + "".join(f"<div><b>{a}</b> <i>{b}</i></div>" for a, b in o["oeuvres"]) + "</div>\n" if o.get("oeuvres") else ""
    apprend = f"Ce que {o['titre']} nous apprend" if o["rubrique"] == "auteur" else "Ce que l’œuvre nous apprend"
    rap = "".join(f'<div class="rap"><b>{a}</b> : {b}</div>' for a, b in o["rapprocher"])
    det = "".join(f"<div><b>{a}</b>{b}</div>" for a, b in o["details"])
    ide = "".join(f'<div><span class="n">{i}</span><div><b>{a}.</b> {b}</div></div>' for i, (a, b) in enumerate(o["idees"], 1))
    corps = nb(f"""<div class="p" style="--c:{c};--t:{t}"><div class="g">{visuel}<div class="gt">
<div><b style="font-size:16px">{o['auteur']}, <span style="white-space:nowrap">{o['date']}</span></b><br>{o['genre']}{legende}</div>
<div><div class="lab">Le contexte</div>{o['contexte']}</div>
{posterite}<div><div class="cit">« {o['citation']} »</div><div class="src">{o['source']}</div></div>
{oeuvres}<div><div class="lab">À rapprocher</div>{rap}</div></div></div>
<div class="d"><div><div class="rub">{nom}</div><h1 class="{'long' if len(o['titre']) > 14 or 'n°' in o['titre'] else ''}{' acc' if o['titre'][0] in 'ÀÂÉÈÊÎÔ' else ''}">{o['titre']}</h1><p class="these">{o['these']}</p></div>
<div><h2>En bref</h2><p>{o['bref']}</p></div>
<div><h2>{cite}</h2><div class="det">{det}</div></div>
<div><h2>{apprend}</h2><div class="ide">{ide}</div></div>
<div><h2>Dans une copie</h2><div class="cop"><div><b>Pour commencer.</b> {o['commencer']}</div><div><b>Pour argumenter.</b> {o['argumenter']}</div></div></div></div>
<div class="pied"><span>Thème : <b>L’Humanité</b></span><b>ecg-prepa.fr</b></div></div>""")
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{o['titre']} · Fiche à imprimer · ECG Prépa</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Young+Serif&family=Schibsted+Grotesk:ital,wght@0,400;0,600;0,700;1,400;1,700&display=swap"><style>{CSS}</style></head><body>{corps}</body></html>"""

slug = sys.argv[1]
o = json.load(open(os.path.join(ICI, slug + ".json"), encoding="utf-8"))
if "—" in json.dumps(o, ensure_ascii=False): sys.exit("❌ tiret cadratin dans le texte")
dst = os.path.join(dossier(o["rubrique"]), f"fiche-{slug}.pdf")
with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f: f.write(page(o))
with sync_playwright() as p:
    nav = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH", "/opt/pw-browsers/chromium"))
    pg = nav.new_page(viewport={"width": 794, "height": 1123}, device_scale_factor=2)
    pg.goto("file://" + f.name, wait_until="networkidle"); pg.evaluate("document.fonts.ready")
    ecarts, polices, images = pg.evaluate("""() => [[...document.querySelectorAll('.gt,.d')].map(e => {const k=[...e.children];
      return Math.round(Math.min(...k.slice(1).map((x,i)=>x.getBoundingClientRect().top-k[i].getBoundingClientRect().bottom)))}),
      document.fonts.check("400 20px 'Young Serif'") && document.fonts.check("400 20px 'Schibsted Grotesk'"), [...document.images].every(i => i.naturalWidth)]""")
    apercu = pg.screenshot()  # aperçu affiché sur la page de l'œuvre (voir poser.py)
    if "--png" in sys.argv: pg.screenshot(path=sys.argv[sys.argv.index("--png") + 1])
    nav.close()
print(f"Espace entre les blocs : {ecarts[0]} px à gauche, {ecarts[1]} px à droite (viser 20 à 70)")
if min(ecarts) < 16 or not polices or not images: sys.exit("❌ page trop pleine, police ou image absente : raccourcir le texte ou vérifier l'image")
subprocess.run([sys.executable, os.path.join(RACINE, "outils/fiche-civi/generer.py"), f.name, dst], check=True)
os.unlink(f.name); print(dst)
if o["rubrique"] == "auteur": sys.exit()  # la page de l'auteur a déjà son lien, sans aperçu
im = Image.open(io.BytesIO(apercu)).convert("RGB"); im.thumbnail((420, 600), Image.LANCZOS)
im.save(os.path.join(RACINE, "humanite", o["rubrique"], "images", f"fiche-{slug}-apercu.webp"), "WEBP", quality=88)
