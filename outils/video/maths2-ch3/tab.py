r"""Composants du grand tableau (planches .dc.html). Formules en \( \) et \[ \], rendues ensuite par rendu.js."""
import math, re
COUL = {1: ('#1f5fa8', '#e8f0fa', '#c9d9ee'), 2: ('#b45a14', '#fdf1e6', '#efd3b8'), 3: ('#6b4fa0', '#f2eefa', '#d9cdeb'),
        4: ('#2f7d4a', '#ebf5ee', '#c3dfcb'), 5: ('#c62839', '#fcecee', '#f0c3c8')}
NAVY = '#14315c'
CSS = """body{margin:0}
.pg{font-family:'Source Serif 4',serif;color:#1b2430}
.sans{font-family:'Archivo',sans-serif}
.carte{background:#fff;border:1.5px solid #e4dccd;border-radius:12px;padding:24px 28px;display:flex;flex-direction:column;gap:12px}
.carte p,.pg p{margin:0}
.lab{font-family:'Archivo',sans-serif;font-size:14px;font-weight:800;letter-spacing:.14em;text-transform:uppercase}
.doc{font-family:'Archivo',sans-serif;font-size:15px;font-weight:700;color:#14315c}
.txt{font-size:21px;line-height:1.55}
.pt{font-size:18px;line-height:1.5}
.katex{font-size:1.08em;white-space:nowrap}
.fl{position:absolute;white-space:nowrap}
.lab .katex{text-transform:none;letter-spacing:0}
.pg ul{margin:0;padding-left:26px;display:flex;flex-direction:column;gap:8px}
.code{background:#14315c;color:#e8eef7;border-radius:8px;padding:14px 18px;font-family:'JetBrains Mono',monospace;font-size:17px;line-height:1.55;white-space:pre}
"""
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800&amp;family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;0,8..60,700;1,8..60,400&amp;family=JetBrains+Mono:wght@400;600&amp;display=swap">'

def page(titre, corps, largeur=2480):
    corps = corps.replace("\\'", "'")
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{titre}</title>
<script src="./support.js"></script>
<link rel="stylesheet" href="/_blob/f3fd1aad8ffb29594fae553ea42ab67c">
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
{CSS}</style>
</helmet>
<div class="pg" style="width: {largeur}px; box-sizing: border-box; background: #fbf8f2; padding: 64px 72px 56px; display: flex; flex-direction: column; gap: 34px">
{corps}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{largeur},"height":HAUTEUR}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

def _plain(t):
    return re.sub(r'<[^>]+>', '', t).replace('"', '&quot;')

def _c(x):
    x = x.strip()
    return x if x.startswith('<') else f'<p class="txt">{x}</p>'

def entete(n, titre, idee, pied=''):
    c, pale, bord = COUL[n]
    return f'''<div data-k="entete" data-t="{n}" style="display: flex; align-items: flex-end; gap: 28px; padding-bottom: 22px; border-bottom: 4px solid {c}">
  <span class="sans" style="font-size: 120px; font-weight: 800; color: {c}; line-height: .8">{n}</span>
  <div style="display: flex; flex-direction: column; gap: 8px; flex: 1">
    <span class="lab" style="color: #5b6470">Variables aléatoires à densité · Partie {n} sur 5{pied}</span>
    <h2 class="sans" style="margin: 0; font-size: 58px; line-height: 1.05; font-weight: 800; color: {NAVY}">{titre}</h2>
  </div>
</div>
<div data-k="idee" data-t="{n}" style="display: flex; gap: 22px; align-items: baseline; background: {pale}; border-radius: 12px; padding: 20px 28px">
  <span class="lab" style="color: {c}; white-space: nowrap">L'idée en clair</span>
  <p style="font-size: 25px; line-height: 1.45">{idee}</p>
</div>'''

def sous(n, num, titre):
    c = COUL[n][0]
    return f'<div data-k="sous" data-t="{num}" style="display: flex; align-items: baseline; gap: 16px; margin-top: 10px"><span class="sans" style="font-size: 26px; font-weight: 800; color: {c}">{num}</span><h3 class="sans" style="margin: 0; font-size: 34px; font-weight: 800; color: {NAVY}">{titre}</h3></div>'

def ligne(*cols, poids=None, align='stretch'):
    poids = poids or [1] * len(cols)
    inner = ''.join(f'<div style="flex: {p}; min-width: 0; display: flex; flex-direction: column; gap: 24px">{c}</div>' for c, p in zip(cols, poids))
    return f'<div style="display: flex; gap: 32px; align-items: {align}">{inner}</div>'

def carte(n, genre, titre, contenu, flex=False):
    c, pale, bord = COUL[n]
    st = {'def': (bord, '#fff', c, 'Définition'), 'prop': ('#e4dccd', '#fff', '#5b6470', 'Propriété'),
          'theo': (c, '#fff', c, 'Théorème'), 'rem': ('#e4dccd', '#fffdf9', '#5b6470', 'Remarques'),
          'demo': ('#d6dbe2', '#f6f8fa', '#5b6470', 'Démonstration'), 'meth': ('#d9cdeb', '#faf8fd', '#6b4fa0', 'Méthode'),
          'ex': ('#efd3b8', '#fffaf2', '#b45a14', 'Exemple'), 'py': ('#c9d9ee', '#f4f8fd', '#1f5fa8', 'En Python')}[genre]
    bw = '2.5px' if genre == 'theo' else '1.5px'
    fl = ' flex: 1;' if flex else ''
    tt = f'{st[3]} · {titre}' if titre else st[3]
    return f'<div class="carte" data-k="carte" data-t="{_plain(tt)}" style="border: {bw} solid {st[0]}; background: {st[1]};{fl}"><span class="lab" style="color: {st[2]}">{tt}</span>{_c(contenu)}</div>'

def etapes(n, liste, couleur=None):
    c = couleur or COUL[n][0]
    out = '<div style="display: flex; flex-direction: column; gap: 12px">'
    for i, e in enumerate(liste, 1):
        out += f'<div class="txt" style="display: flex; gap: 16px; align-items: baseline"><span class="sans" style="flex-shrink: 0; width: 34px; height: 34px; border-radius: 50%; background: {c}; color: #fff; display: flex; align-items: center; justify-content: center; font-size: 17px; font-weight: 800">{i}</span><span>{e}</span></div>'
    return out + '</div>'

def formule(tex, taille=26):
    return f'<div style="text-align: center; font-size: {taille}px; padding: 6px 0">\\[{tex}\\]</div>'

def note(genre, texte):
    if genre == 'piege':
        return f'<div data-k="note" data-t="piege" style="background: #fdecec; border: 1.5px solid #f3c7c7; border-radius: 12px; padding: 18px 24px; display: flex; gap: 18px; align-items: baseline"><span class="lab" style="color: #c62839; white-space: nowrap">Le piège</span><p class="txt">{texte}</p></div>'
    return f'<div data-k="note" data-t="retenir" style="background: {NAVY}; color: #fff; border-radius: 12px; padding: 20px 26px; display: flex; gap: 18px; align-items: baseline"><span class="lab" style="color: #ffd479; white-space: nowrap">À retenir</span><p class="txt">{texte}</p></div>'

def doc(num, titre, corps, flex=False):
    fl = ' flex: 1;' if flex else ''
    return f'<div class="carte" data-k="doc" data-t="Doc. {num}" style="gap: 10px;{fl}"><span class="doc">Doc. {num} · {titre}</span>{corps}</div>'

def calc(lignes):
    """lignes : [(tex, note, rouge?)] ; une ligne de calcul par rangée, sa justification à droite."""
    out = '<div style="display: grid; grid-template-columns: auto minmax(0, 1fr); gap: 14px 30px; align-items: center">'
    for l in lignes:
        tex, nt = l[0], l[1]
        rouge = len(l) > 2 and l[2]
        out += f'<span class="cl" style="font-size: 23px">\\({tex}\\)</span><span class="cl sans" style="font-size: 17px; color: {"#c62839; font-weight: 700" if rouge else "#5b6470"}">{nt}</span>'
    return out + '</div>'

def exo(num, titre, ref, enonce, pas, conclusion, piege=None):
    """pas : [(titre de l'étape, contenu, pourquoi)] : une étape = une bande horizontale."""
    s = f'''<div data-k="exo" data-t="{num}" style="border: 2.5px solid {NAVY}; border-radius: 16px; overflow: hidden; background: #fff">
<div style="background: {NAVY}; color: #fff; padding: 22px 32px; display: flex; justify-content: space-between; align-items: center; gap: 40px">
  <div style="display: flex; flex-direction: column; gap: 6px"><span class="lab" style="color: #ffd479">Exercice {num} de la colle 9 · pas à pas</span><span class="sans" style="font-size: 32px; font-weight: 800">{titre}</span></div>
  <span class="sans" style="font-size: 16px; color: #c9d4e4; text-align: right; white-space: nowrap">{ref}</span>
</div>
<div data-k="enonce" data-t="{num}" style="padding: 20px 32px; background: #f6f8fb; border-bottom: 1.5px solid #e1e6ee; display: flex; gap: 22px; align-items: baseline"><span class="lab" style="color: {NAVY}; white-space: nowrap">L'énoncé</span><p class="txt">{enonce}</p></div>'''
    for i, (t, contenu, pourquoi) in enumerate(pas, 1):
        bg = '#ffffff' if i % 2 else '#fcfbf8'
        s += f'''<div data-k="etape" data-t="{num}.{i}" style="display: flex; border-bottom: 1.5px solid #ece6da; background: {bg}">
  <div style="width: 300px; flex-shrink: 0; padding: 24px 28px; display: flex; flex-direction: column; gap: 10px; border-right: 1.5px solid #ece6da">
    <span class="sans badge-etape" style="width: 44px; height: 44px; border-radius: 50%; background: {NAVY}; color: #fff; display: flex; align-items: center; justify-content: center; font-size: 22px; font-weight: 800">{i}</span>
    <span class="sans" style="font-size: 22px; font-weight: 800; color: {NAVY}; line-height: 1.25">{t}</span>
  </div>
  <div style="flex: 1; min-width: 0; padding: 24px 30px; display: flex; flex-direction: column; gap: 12px">{_c(contenu)}</div>
  <div style="width: 560px; flex-shrink: 0; padding: 24px 28px; background: #fbf6ea; display: flex; flex-direction: column; gap: 8px"><span class="lab" style="color: #b45a14">Pourquoi</span><p class="pt">{pourquoi}</p></div>
</div>'''
    s += f'<div data-k="concl" data-t="{num}" style="padding: 20px 32px; background: #eef6f0; display: flex; gap: 22px; align-items: baseline"><span class="lab" style="color: #2f7d4a; white-space: nowrap">Conclusion</span><p class="txt"><b>{conclusion}</b></p></div>'
    if piege:
        s += f'<div data-k="piege-exo" data-t="{num}" style="padding: 18px 32px; background: #fdecec; display: flex; gap: 22px; align-items: baseline"><span class="lab" style="color: #c62839; white-space: nowrap">Le piège</span><p class="txt">{piege}</p></div>'
    return s + '</div>'

# ─── graphes ───
def graphe(courbes, xr, yr, W=640, H=300, aires=(), ticks=(), yticks=(), labels=(), vlignes=(), hlignes=(), points=()):
    """courbes : [(f, couleur, épaisseur, pointillé)] ; aires : [(f, a, b, couleur)] ; labels : [(x, y, tex ou texte, couleur, taille)] en unités du repère."""
    m = (48, 18, 40, 18)
    X = lambda x: m[0] + (x - xr[0]) / (xr[1] - xr[0]) * (W - m[0] - m[3])
    Y = lambda y: H - m[2] - (y - yr[0]) / (yr[1] - yr[0]) * (H - m[1] - m[2])
    svg = f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true">'
    for f, a, b, c in aires:
        pts = [(X(a), Y(0))]
        for i in range(161):
            x = a + (b - a) * i / 160
            y = f(x)
            pts.append((X(x), Y(max(yr[0], min(yr[1], y)))))
        pts.append((X(b), Y(0)))
        svg += f'<polygon points="{" ".join(f"{p:.1f},{q:.1f}" for p, q in pts)}" fill="{c}"/>'
    y0 = Y(0) if yr[0] <= 0 <= yr[1] else H - m[2]
    x0 = X(0) if xr[0] <= 0 <= xr[1] else m[0]
    for yv in hlignes:
        svg += f'<line x1="{m[0]}" y1="{Y(yv):.1f}" x2="{W - m[3]}" y2="{Y(yv):.1f}" stroke="#b8c0c9" stroke-width="1.5" stroke-dasharray="6 5"/>'
    for xv in vlignes:
        svg += f'<line x1="{X(xv):.1f}" y1="{m[1]}" x2="{X(xv):.1f}" y2="{y0:.1f}" stroke="#8a95a1" stroke-width="1.5" stroke-dasharray="6 5"/>'
    svg += f'<line x1="{m[0] - 6}" y1="{y0:.1f}" x2="{W - m[3] + 4}" y2="{y0:.1f}" stroke="#8a95a1" stroke-width="2"/>'
    svg += f'<line x1="{x0:.1f}" y1="{H - m[2] + 6}" x2="{x0:.1f}" y2="{m[1] - 6}" stroke="#8a95a1" stroke-width="2"/>'
    for f, c, w, d in courbes:
        path, lev = '', True
        for i in range(601):
            x = xr[0] + (xr[1] - xr[0]) * i / 600
            try:
                y = f(x)
            except (ValueError, ZeroDivisionError, OverflowError):
                y = None
            if y is None or y != y or y > yr[1] + (yr[1] - yr[0]) * .05 or y < yr[0] - .01:
                lev = True; continue
            path += ('M' if lev else 'L') + f'{X(x):.1f},{Y(y):.1f}'; lev = False
        svg += f'<path d="{path}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"' + (f' stroke-dasharray="{d}"' if d else '') + '/>'
    for x, y, c in points:
        svg += f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="7" fill="{c}" stroke="#fff" stroke-width="3"/>'
    for x, t in ticks:
        svg += f'<line x1="{X(x):.1f}" y1="{y0 - 5:.1f}" x2="{X(x):.1f}" y2="{y0 + 5:.1f}" stroke="#8a95a1" stroke-width="2"/>'
    svg += '</svg>'
    lab = ''
    for x, t in ticks:
        lab += f'<span class="fl" style="left: {X(x) - 40:.0f}px; width: 80px; text-align: center; top: {y0 + 9:.0f}px; font-size: 18px">\\({t}\\)</span>'
    for y, t in yticks:
        lab += f'<span class="fl" style="right: {W - x0 + 10:.0f}px; top: {Y(y) - 13:.0f}px; font-size: 17px; color: #5b6470">\\({t}\\)</span>'
    for x, y, t, c, *taille in labels:
        tl = taille[0] if taille else 19
        lab += f'<span class="fl" style="left: {X(x):.0f}px; top: {Y(y) - tl * .7:.0f}px; font-size: {tl}px; color: {c}">{t}</span>'
    return f'<div style="position: relative; width: {W}px; height: {H}px; margin: 0 auto">{svg}{lab}</div>'

phi = lambda x: math.exp(-x * x / 2) / math.sqrt(2 * math.pi)
Phi = lambda x: .5 * (1 + math.erf(x / math.sqrt(2)))
def gam(nu): return lambda x: None if x <= 0 and nu < 1 else (0 if x <= 0 else x ** (nu - 1) * math.exp(-x) / math.gamma(nu))
def Gcdf3(x): return 0 if x <= 0 else 1 - math.exp(-x) * (1 + x + x * x / 2)

def typo(html):
    morceaux = re.split(r'(<div class="code".*?</div>|<code.*?</code>|\\\(.*?\\\)|\\\[.*?\\\]|<[^>]+>)', html, flags=re.S)
    out = []
    for m in morceaux:
        if m.startswith('<') or m.startswith('\\(') or m.startswith('\\['):
            out.append(m); continue
        m = re.sub(r' ([:;!?»])', r'&nbsp;\1', m)
        m = m.replace('« ', '«&nbsp;')
        out.append(m)
    return ''.join(out)
