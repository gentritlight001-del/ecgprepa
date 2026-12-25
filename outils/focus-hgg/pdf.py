#!/usr/bin/env python3
"""Résumé PDF d'un chapitre d'HGG, tiré du mode focus « Le manuel » : pages A4 pleines, sans blanc en bas.

    python3 outils/focus-hgg/pdf.py hgg1-chapitre8

Lit la section .fm de la page (déjà posée par generer.py), répartit les sous-parties dans le moins de pages possible
et laisse les photos prendre la place qui reste. Écrit resume-chapitreN.pdf à côté de la page."""
import functools, http.server, os, re, runpy, sys, threading
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, '..', '..'))
CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font:400 13.4px/1.43 "Source Sans 3",sans-serif;color:#1d1d2b;background:#fff}
ul{list-style:none}h1,h2,h3,.n,aside h4{font-family:"Bitter",serif;font-weight:700;letter-spacing:-.012em}h1,h2,h3{text-wrap:balance}
.pg{width:794px;height:1122px;overflow:hidden;display:flex;flex-direction:column;break-after:page}
.pg:last-child{break-after:auto}
.t{position:relative;background:#1d1d2b;color:#fff;display:grid;grid-template-columns:minmax(0,1fr) 270px;flex:none}
.t>div{padding:18px 26px 17px 40px}.t small{display:block;font-size:12.5px;font-weight:600;color:#ffb98a;margin-bottom:7px}
.t h1{font-size:29px;line-height:1.1}.t p{font-size:14.5px;line-height:1.38;margin-top:9px}
.t img{position:absolute;right:0;top:0;width:270px;height:100%;object-fit:cover}
.fm-1{--c:#c44a08;--n:#b84300;--p:#fff0e4}.fm-2{--c:#1864ab;--n:#14538f;--p:#e5f0fa}.fm-3{--c:#2b7a3d;--n:#22622f;--p:#e6f4e8}.fm-4{--c:#7a3d99;--n:#643080;--p:#f3eaf8}
.pa{background:var(--c);color:#fff;padding:11px 40px 12px;flex:none}.pa h2{font-size:20px;line-height:1.18}.pa p{font-size:13.6px;line-height:1.35;margin-top:1px}
.sp{display:grid;grid-template-columns:196px minmax(0,1fr);flex:1 0 auto}
.sp+.sp .co{border-top:1.5px solid var(--c)}
aside{background:var(--p);padding:15px 14px 13px 40px;font-size:12.4px;line-height:1.36;display:flex;flex-direction:column;gap:9px}
.fm-n{font:700 42px/.86 "Bitter",serif;letter-spacing:-.04em;color:var(--n)}aside h4{font-size:14.5px;line-height:1.2;color:var(--n);margin-bottom:2px}
aside li b{margin-right:3px}.fm-pr img{display:block;width:74px;height:74px;object-fit:cover;margin-bottom:5px}.fm-pr b{display:block}.fm-pr p b{display:inline}
.co{padding:14px 40px 15px 24px;display:flex;flex-direction:column;min-width:0}.co h3{font-size:19px;line-height:1.16}.co h3 i{display:none}
.fm-th{font-size:14.2px;line-height:1.36;font-weight:600;margin:3px 0 9px}
figure{flex:1 0 90px;display:flex;flex-direction:column;min-height:0}figure>div{flex:1 1 0;min-height:0;position:relative}figure img{position:absolute;width:100%;height:100%;object-fit:cover}
figcaption{font-size:11px;line-height:1.3;color:#55556a;margin:3px 0 9px;flex:none}
.fm-pt{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px 22px;flex:none}.fm-pt li:nth-child(odd):last-child{grid-column:1/-1}.fm-pt h4{font-size:13.8px;line-height:1.3}
strong{font-weight:700;background:var(--p)}
.fm-fn{background:#1d1d2b;color:#fff;padding:18px 40px 20px;flex:none}.fm-fn h2{font-size:19px;margin-bottom:8px}.fm-fn>div{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.fm-fn h3{font-size:14.5px}
.pied{flex:none;height:27px;padding:0 40px;display:flex;justify-content:space-between;align-items:center;font-size:11.5px;color:#55556a;background:#fff;border-top:1px solid #d5d5de}.pied b{color:#1d1d2b}
.fm-cl{font-size:14.5px;font-weight:600;line-height:1.38;margin-top:12px;padding-top:11px;border-top:1px solid #6b6b80}
"""
JS = """() => {
  const H = 1122 - 27, src = document.querySelector('#src'), out = document.querySelector('#out');
  const blocs = [];                       // [partie, éléments] : une sous-partie, précédée du bandeau de sa partie si c'est la première
  src.querySelectorAll('.fm-partie').forEach(p => { const k = [...p.classList].find(c => /^fm-\\d$/.test(c)); let tete = p.querySelector('.fm-pa');
    p.querySelectorAll('.fm-sp').forEach(s => { s.className = 'sp ' + k; s.querySelector('.fm-co').className = 'co'; const b = [];
      if (tete) { tete.className = 'pa ' + k; b.push(tete); tete = null; } b.push(s); blocs.push(b); }); });
  blocs[0].unshift(src.querySelector('.t')); blocs[blocs.length - 1].push(src.querySelector('.fm-fn'));
  const page = l => { const d = document.createElement('div'); d.className = 'pg'; l.forEach(b => b.forEach(e => d.append(e))); out.append(d); return d; };
  const pied = document.querySelector('#pied').content;
  const h = blocs.map(b => { const d = page([b]); d.style.height = 'auto'; const v = d.getBoundingClientRect().height; return v; });
  out.textContent = '';
  // répartition : le moins de pages possible, puis les pages les plus également remplies
  const n = h.length, best = Array(n + 1).fill(null); best[0] = [0, 0, []];
  for (let j = 1; j <= n; j++) for (let i = 0, _; i < j; i++) { if (!best[i]) continue; const t = h.slice(i, j).reduce((a, b) => a + b, 0); if (t > H) continue;
    const c = [best[i][0] + 1, best[i][1] + (H - t) ** 2, [...best[i][2], [i, j]]]; if (!best[j] || c[0] < best[j][0] || (c[0] === best[j][0] && c[1] < best[j][1])) best[j] = c; }
  if (!best[n]) return null;
  best[n][2].forEach(([i, j]) => page(blocs.slice(i, j)).append(pied.cloneNode(true))); src.remove();
  return best[n][2].map(([i, j]) => Math.round(h.slice(i, j).reduce((a, b) => a + b, 0)));
}"""


class Silencieux(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


def main(nom):
    rel = runpy.run_path(os.path.join(ICI, nom + '.py'))['PAGE']
    s = open(os.path.join(RACINE, rel), encoding='utf-8').read()
    num = re.search(r'chapitre-?(\d+)', os.path.basename(rel))[1]
    dst = os.path.join(RACINE, os.path.dirname(rel), f'resume-chapitre{num}.pdf')
    a = s.index('<section class="fc fm"')
    fm = s[a:s.index('</section>\n</section>', a)] + '</section>'
    fm = fm[fm.index('>') + 1:].replace(' loading="lazy"', '')
    q = re.search(r'<header class="fm-hd"><h2>(.*?)</h2></header>', fm)
    fm = fm.replace(q[0], '')
    hero = s[s.index('ch-hero"'):s.index('<nav class="plan"')]
    titre = re.sub(r'<[^>]+>|\s+', ' ', re.search(r'<h1[^>]*>(.*?)</h1>', hero, re.S)[1]).strip()
    img = re.search(r'<img[^>]*src="([^"]+)"', hero)[1]
    aut = re.search(r'class="auteur-cours"[^>]*>(.*?)</span>', hero, re.S)
    ligne = f'HGG, {"1re" if "premiere" in rel else "2e"} année · Chapitre {num}' + (' · ' + re.sub(r'<[^>]+>', '', aut[1]).strip() if aut else '')
    pied = ligne.split(' · Cours')[0]
    polices = re.search(r'<link rel="stylesheet" href="https://fonts.googleapis.com/css2\?family=Bitter[^>]*>', s)[0]
    html = (f'<!doctype html><html lang="fr"><meta charset="utf-8"><title>Résumé · {titre}</title>{polices}<style>{CSS}</style>'
            f'<div id="src"><header class="t"><div><small>{ligne}</small><h1>{titre}</h1><p>{q[1]}</p></div><img src="{img}" alt=""></header>{fm}</div><template id="pied"><footer class="pied"><span>{pied}</span><b>ecg-prepa.fr</b></footer></template><main id="out"></main></html>')
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Silencieux, directory=RACINE))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        try:
            nav = p.chromium.launch()
        except Exception:
            nav = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH', '/opt/pw-browsers/chromium'))
        page = nav.new_page(viewport={'width': 794, 'height': 1122})
        page.route('**/_resume.html', lambda r: r.fulfill(body=html, content_type='text/html; charset=utf-8'))
        page.goto(f'http://127.0.0.1:{srv.server_address[1]}/{os.path.dirname(rel)}/_resume.html', wait_until='networkidle')
        page.evaluate('document.fonts.ready')
        r = page.evaluate(JS)
        if not r:
            sys.exit('❌ une sous-partie dépasse une page')
        page.evaluate('Promise.all([...document.images].map(i => i.decode()))')
        # page peu remplie : tout grandit un peu, pour que la photo reste en largeur
        page.evaluate("""() => document.querySelectorAll('.pg').forEach(p => { const haute = () => [...p.querySelectorAll('figure>div')].some(f => f.clientHeight > f.clientWidth * .72);
          for (let z = 1; haute() && z < 1.16; ) { z += .03; p.style.cssText = `zoom:${z};width:${794 / z}px;height:${1122 / z}px`; } })""")
        trop = page.evaluate("[...document.querySelectorAll('.pg')].filter(p => p.scrollHeight > p.clientHeight + 1).length")
        page.pdf(path=dst, format='A4', print_background=True, prefer_css_page_size=True)
        nav.close()
    srv.shutdown()
    # photos ramenées à 1300 px, en JPEG : le PDF se télécharge vite sur téléphone
    w, vues = PdfWriter(clone_from=dst), set()
    for pg in w.pages:
        for im in pg.images:
            ref = im.indirect_reference
            if ref is None or ref.idnum in vues or im.image is None or im.image.width * im.image.height < 40000 or '/SMask' in ref.get_object():
                continue
            vues.add(ref.idnum)
            i = im.image.convert('RGB')
            i.thumbnail((1300, 1300))
            im.replace(i, quality=82)
    w.write(dst)
    n = len(PdfReader(dst).pages)
    print(f'{"✅" if n == len(r) and not trop else "❌"} {os.path.relpath(dst, RACINE)} : {n} pages, {os.path.getsize(dst) / 1e6:.1f} Mo, remplissage avant photos {r} / 1095')


for x in sys.argv[1:]:
    main(x)
