#!/usr/bin/env python3
"""Images de partage (aperçu des liens sur WhatsApp, Discord, etc.).

Pour chaque page de contenu SANS balise og:image, crée une image 1200 × 630 px
dans partage/ puis ajoute les balises og:title, og:image et twitter:card dans le
<head> de la page. Les pages qui ont déjà une og:image sont ignorées : on peut donc
relancer le script après chaque nouvel article ou nouveau cours.

    python3 outils/images-partage.py            # toutes les pages concernées
    python3 outils/images-partage.py <fichier>  # une ou plusieurs pages précises
    python3 outils/images-partage.py --refaire <fichier>  # refait l'image d'une page qui en a
                                                          # déjà une (adresse changée : ?v=<date et heure>)

Articles d'actualité au gabarit « a-page » (maquette B) : photo de une en plein cadre,
assombrie à gauche, pastille rouge du pays, titre blanc, filet rouge en bas. Fiches d'œuvres et
fiches auteurs de l'Humanité avec visuel : visuel flou en fond, visuel net à droite, pastille et filet à la couleur
de la fiche. Chapitres d'HGG : modèle « dossier d'archives » (chemise kraft, photo du héros scotchée, fiche de titre
à grand numéro, tampon), à la couleur du chapitre. Fiches auteurs : modèle « Frise des siècles » (portrait rond, nom, début de la thèse, vie de
l'auteur sur une frise de 1400 à 2000). Autres pages : aplat de couleur et titre.

Prérequis : playwright (voir newsletter/outils/installer.sh). Le chemin de Chromium
peut être donné avec la variable CHROMIUM_PATH.
"""
import datetime, glob, html, os, re, sys, tempfile

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
SITE = 'https://ecg-prepa.fr/'

# Dossiers (et fichiers) dont les pages ont une image de partage.
PERIMETRE = ['actualites/**/*.html', 'Culture-Generale/*.html', 'culture-generale.html',
             'humanite.html', 'humanite/**/*.html', 'premiere_annee/**/*.html',
             'deuxieme_annee/**/*.html', 'flashcards/index.html',
             'concours.html', 'concours/**/*.html']

ED = {'monde': 'Actualité mondiale', 'fr': 'Actualité francophone', 'en': 'Actualité anglophone',
      'es': 'Actualité hispanophone', 'de': 'Actualité germanophone'}
MATIERES = {  # nom du dossier -> (libellé, couleur de fond)
    'mathematiques': ('Mathématiques', '#1F5F5B'), 'maths': ('Mathématiques', '#1F5F5B'),
    'hgg': ('HGG', '#3D2B1F'), 'esh': ('ESH', '#3D1F2B'),
    'philosophie': ('Philosophie', '#2D1F3D'), 'langues': ('Langues', '#2A3D5F')}
LANGUES = {'anglais': 'Anglais', 'espagnol': 'Espagnol', 'allemand': 'Allemand'}

GABARIT = """<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="file://%(racine)sfonts/fonts.css">
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden}
#c{width:1200px;height:630px;padding:72px 88px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden}
.top{display:flex;justify-content:space-between;align-items:center;gap:32px}
#label{font-family:'DM Mono',monospace;font-size:26px;letter-spacing:.14em;text-transform:uppercase}
#logo{font-family:'Playfair Display',serif;font-weight:700;font-size:34px;white-space:nowrap}
#bar{width:96px;height:8px;margin-bottom:26px}
#title{padding-bottom:14px;font-family:'Playfair Display',serif;font-weight:900;line-height:1.08;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:4;overflow:hidden}
#url{font-family:'DM Mono',monospace;font-size:22px;letter-spacing:.16em;text-transform:uppercase;opacity:.8}
</style></head><body>
<div id="c"><div class="top"><div id="label"></div><div id="logo">ECG Prépa</div></div>
<div><div id="bar"></div><div id="title"></div></div>
<div id="url">ecg-prepa.fr</div></div></body></html>"""

# Articles au gabarit « a-page » (maquette B choisie par le propriétaire) : photo de une en
# plein cadre, assombrie à gauche, pastille du pays, titre blanc, filet en bas. Pastille et
# filet prennent la couleur d'accent de l'article (--accent dans son :root), rouge sinon.
GABARIT_PHOTO = """<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="file://%(racine)sfonts/fonts.css">
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden;position:relative;background:#0b0b0c}
#img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;object-position:60%% 30%%}
#voile{position:absolute;inset:0;background:linear-gradient(90deg,rgba(11,11,12,.92) 0%%,rgba(11,11,12,.75) 42%%,rgba(11,11,12,0) 75%%)}
#c{position:absolute;inset:0;width:760px;padding:56px 64px;display:flex;flex-direction:column;justify-content:space-between}
#logo{font-family:'Playfair Display',serif;font-weight:700;font-size:32px;color:#fff}
#label{display:inline-block;margin-bottom:20px;padding:8px 14px;background:#b5131f;color:#fff;font-family:'IBM Plex Mono',monospace;font-weight:500;font-size:18px;letter-spacing:.14em;text-transform:uppercase}
#title{font-family:'Fraunces',serif;font-weight:600;line-height:1.08;padding-bottom:.14em;margin-bottom:-.14em;color:#fff;text-shadow:0 2px 20px rgba(0,0,0,.4);display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:4;overflow:hidden}
#url{font-family:'IBM Plex Mono',monospace;font-size:18px;letter-spacing:.16em;text-transform:uppercase;color:#d6d6d0}
#filet{position:absolute;left:0;right:0;bottom:0;height:8px;background:#b5131f}
</style></head><body>
<img id="img" alt=""><div id="voile"></div>
<div id="c"><div id="logo">ECG Prépa</div><div><span id="label"></span><div id="title"></div></div>
<div id="url">ecg-prepa.fr · Actualité</div></div><div id="filet"></div></body></html>"""


# Fiches d'œuvres de l'Humanité (cinéma, littérature, art, musique) qui ont un visuel (affiche,
# couverture, œuvre, pochette) : même esprit que la maquette B des articles. Le visuel flou et
# assombri remplit le fond, le visuel net est posé à droite ; à gauche le logo, la pastille de la
# rubrique, le titre blanc en Fraunces et la ligne « auteur · année ». Pastille et filet à la
# couleur de la fiche (--c dans son :root).
GABARIT_VISUEL = """<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="file://%(racine)sfonts/fonts.css">
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden;position:relative;background:#0b0b0c}
#fond{position:absolute;inset:-60px;width:calc(100%% + 120px);height:calc(100%% + 120px);object-fit:cover;filter:blur(34px) brightness(.55) saturate(1.1)}
#voile{position:absolute;inset:0;background:linear-gradient(90deg,rgba(11,11,12,.9) 0%%,rgba(11,11,12,.7) 50%%,rgba(11,11,12,.25) 100%%)}
#vis{position:absolute;right:72px;top:50%%;transform:translateY(-50%%);object-fit:cover;border-radius:10px;box-shadow:0 24px 60px rgba(0,0,0,.55)}
#c{position:absolute;top:0;bottom:0;left:0;width:700px;padding:56px 64px;display:flex;flex-direction:column;justify-content:space-between}
#logo{font-family:'Playfair Display',serif;font-weight:700;font-size:32px;color:#fff}
#label{display:inline-block;margin-bottom:20px;padding:8px 14px;color:#fff;font-family:'IBM Plex Mono',monospace;font-weight:500;font-size:18px;letter-spacing:.14em;text-transform:uppercase}
#title{font-family:'Fraunces',serif;font-weight:600;line-height:1.08;padding-bottom:.14em;margin-bottom:-.14em;color:#fff;text-shadow:0 2px 20px rgba(0,0,0,.4);display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:4;overflow:hidden}
#meta{margin-top:18px;font-family:'IBM Plex Mono',monospace;font-size:20px;letter-spacing:.06em;color:#e4e4dc}
#url{font-family:'IBM Plex Mono',monospace;font-size:18px;letter-spacing:.16em;text-transform:uppercase;color:#d6d6d0}
#filet{position:absolute;left:0;right:0;bottom:0;height:8px}
#num{display:none;position:absolute;right:56px;top:50%%;transform:translateY(-54%%);font-family:'Fraunces',serif;font-weight:600;font-size:360px;line-height:1;color:transparent;-webkit-text-stroke:3px var(--coul);opacity:.9}
body.sans #fond,body.sans #vis{display:none}
body.sans #num{display:block}
</style></head><body>
<img id="fond" alt=""><div id="voile"></div><div id="num"></div><img id="vis" alt="">
<div id="c"><div id="logo">ECG Prépa</div><div><span id="label"></span><div id="title"></div><div id="meta"></div></div>
<div id="url">ecg-prepa.fr · L'Humanité</div></div><div id="filet"></div></body></html>"""

RUBRIQUES = {'cinema': 'Cinéma', 'litterature': 'Littérature', 'art': 'Art', 'musique': 'Musique'}


def visuel_de(rel, contenu):
    """Fiche d'œuvre de l'Humanité avec visuel : (rubrique, image, couleur, « auteur · année »), sinon None."""
    p = rel.split('/')
    if len(p) != 3 or p[0] != 'humanite' or p[1] not in RUBRIQUES:
        return None
    img = re.search(r'<figure class="ch-hero-visuel[^"]*"[^>]*>\s*<img src="([^"]+)"', contenu)
    if not img:
        return None
    chemin = os.path.normpath(os.path.join(RACINE, os.path.dirname(rel), img.group(1)))
    if not os.path.exists(chemin):
        return None
    c = re.search(r'--c:\s*(#[0-9a-fA-F]{3,8})', contenu)
    meta = re.search(r'<p class="meta">(.*?)</p>', contenu)
    m = html.unescape(re.sub(r'<[^>]+>', '', meta.group(1))).split(' · ')[:2] if meta else []
    return RUBRIQUES[p[1]], chemin, (c.group(1) if c else '#a83a2e'), '\u00a0· '.join(m)


def cours_de(rel, contenu):
    """Cours d'Humanité : (« Cours N », image du héros, couleur, « L'Humanité · 2e année »), sinon None."""
    m = re.search(r'cours-humanite/Cours/cours(\d+)\.html$', rel)
    img = re.search(r'<div class="ch-hero-media"[^>]*>(?:<div[^>]*>)?<img src="([^"]+)"', contenu)
    if not m or not img:
        return None
    chemin = os.path.normpath(os.path.join(RACINE, os.path.dirname(rel), img.group(1)))
    c = re.search(r'--accent:\s*(#[0-9a-fA-F]{6})', contenu)
    return 'Cours ' + m.group(1), chemin, (c.group(1) if c else '#a83a2e'), "L'Humanité\u00a0· 2e année"

# Cours ECG (1re et 2e année) : même modèle. Image : celle du héros si elle est sur le site, sinon la
# vignette de l'index de la matière, sinon celle du bloc de données (jour de langue, cours de
# civilisation) ; sans image, un grand numéro du chapitre à la couleur de la matière.
COULEURS = {'mathematiques': '#1f7a73', 'maths': '#1f7a73', 'hgg': '#a5652a', 'esh': '#9b2d4d',
            'philosophie': '#6b4fa0', 'anglais': '#2457a0', 'espagnol': '#b23a26', 'allemand': '#8a6d12',
            'langues': '#2457a0'}


def image_cours(rel, contenu):
    base = os.path.dirname(rel)
    m = re.search(r'class="ch-hero-media"[^>]*>\s*<img src="([^"]+)"', contenu)
    if m and not m.group(1).startswith('http'):
        return m.group(1) if m.group(1).startswith('data:') else os.path.normpath(os.path.join(RACINE, base, m.group(1)))
    autre = re.sub(r'^(premiere|deuxieme)_annee', lambda m: 'deuxieme_annee' if m.group(1) == 'premiere' else 'premiere_annee', base)
    for idx in (os.path.join(base, 'index.html'), os.path.join(os.path.dirname(base), 'index.html'), os.path.join(autre, 'index.html')):
        if os.path.exists(RACINE + idx) and os.path.normpath(RACINE + idx) != os.path.normpath(RACINE + rel):
            lien = os.path.relpath(RACINE + rel, os.path.dirname(RACINE + idx))
            if idx.startswith(autre + '/') and autre != base:
                lien = os.path.basename(rel)
            v = re.search(r'href="%s"><span class="ci-vig"><img src="([^"]+)"' % re.escape(lien), open(RACINE + idx, encoding='utf-8').read())
            if v:
                return os.path.normpath(os.path.join(RACINE, os.path.dirname(idx), v.group(1)))
    m = re.search(r'"?\bimage"?:\s*\{\s*"?src"?:\s*"([^"]+)"', contenu) or re.search(r'\bimage:\s*"([^"]+\.(?:webp|jpg|png))"', contenu)
    if not m and '/quotidien/' in rel:
        m = re.search(r'<img src="(images/[^"]+)"', contenu)
    if m:
        c = os.path.normpath(os.path.join(RACINE, base, m.group(1)))
        if os.path.exists(c):
            return c
    return None


def cours_ecg(rel, contenu, lab):
    """Page de cours de 1re ou 2e année : (pastille, image ou None, couleur, ligne du bas, numéro)."""
    p = rel.split('/')
    if p[0] not in ('premiere_annee', 'deuxieme_annee') or 'http-equiv="refresh"' in contenu:
        return None
    morceaux = lab.split(' · ')
    if len(p) > 3 and p[1] == 'langues' and len(morceaux) > 1:
        morceaux = morceaux[1:]
        if p[-1].startswith('civi-'):
            morceaux.insert(1, 'Civilisation')
        elif '/quotidien/' in rel:
            morceaux.insert(1, 'Au quotidien')
    num = re.search(r'(?:Chapitre|Leçon|Notion|Jour)\s*(\d+)', lab) or re.search(r'(?:chapitre|lecon|notion|colle|ds|civi-[a-z]+)-?(\d+)', p[-1])
    couleur = COULEURS.get(p[2].lower() if len(p) > 3 and p[1] == 'langues' else p[1].lower(), '#2457a0')
    return morceaux[0], image_cours(rel, contenu), couleur, '\u00a0· '.join(morceaux[1:]), (num.group(1).lstrip('0') or '0') if num else ''


# Chapitres d'HGG (1re et 2e année) : modèle « dossier d'archives » choisi par le propriétaire (mélange des
# maquettes E1 et E2), dans l'esprit du gabarit des chapitres. Chemise kraft avec onglet « HGG · année »,
# photo du héros en tirage panoramique scotché, fiche de titre (grand numéro, « Chapitre / HGG · année »,
# titre en Big Shoulders) qui chevauche la photo, tampon « ECG Prépa · Cours ». Couleur : celle du chapitre
# (--a1 des chapitres refaits), sinon l'ocre de l'HGG. Sans photo : feuille quadrillée et grand numéro au trait.
GABARIT_ARCHIVE = """<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="file://%(racine)sfonts/fonts.css">
<link href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@900&family=IBM+Plex+Sans+Condensed:wght@600;700&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden;position:relative;--c:#a5652a;background:#d8cdb6;background-image:radial-gradient(ellipse at 15%% 10%%,rgba(255,255,255,.28),transparent 55%%),radial-gradient(ellipse at 90%% 95%%,rgba(80,60,30,.18),transparent 60%%),repeating-linear-gradient(93deg,rgba(90,70,40,.035) 0 1px,transparent 1px 4px),repeating-linear-gradient(2deg,rgba(255,255,255,.05) 0 2px,transparent 2px 6px)}
.cond{font-family:'IBM Plex Sans Condensed',sans-serif}
.sc{position:absolute;width:130px;height:34px;background:rgba(242,214,117,.78);box-shadow:0 1px 2px rgba(0,0,0,.08)}
#chem{position:absolute;left:28px;right:28px;top:60px;bottom:24px;background:#cfc2a6;border-radius:4px 10px 6px 6px;box-shadow:inset 0 0 0 1px rgba(90,70,40,.15),0 6px 18px rgba(40,30,10,.18)}
#ong{position:absolute;left:28px;top:22px;height:46px;padding:0 26px;background:#cfc2a6;border-radius:10px 10px 0 0;display:flex;align-items:center;gap:14px;font-size:17px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#4d412b}
#ong i{width:12px;height:12px;border-radius:50%%;background:var(--c)}
#logo{position:absolute;right:46px;top:24px;font-family:'Playfair Display',serif;font-weight:700;font-size:28px;color:#3a3122}
#tir{position:absolute;left:250px;right:60px;top:92px;height:300px;background:#fff;padding:12px;box-shadow:0 14px 34px rgba(40,30,10,.28);transform:rotate(-1.2deg)}
#tir img{width:100%%;height:100%%;object-fit:cover;display:block}
#tir .gnum{display:none;position:absolute;right:60px;top:10px;font-family:'Big Shoulders Display',sans-serif;font-weight:900;font-size:260px;line-height:1;color:transparent;-webkit-text-stroke:3px var(--c);opacity:.85}
body.sans #tir{background:#f6f1e6;background-image:linear-gradient(rgba(60,90,120,.12) 1px,transparent 1px),linear-gradient(90deg,rgba(60,90,120,.12) 1px,transparent 1px);background-size:28px 28px}
body.sans #tir img{display:none}
body.sans #tir .gnum{display:block}
#et{position:absolute;left:60px;bottom:52px;width:720px;background:#fbf9f3;padding:22px 32px 24px;box-shadow:0 12px 28px rgba(40,30,10,.26);transform:rotate(.5deg)}
#piece{display:flex;align-items:flex-end;gap:16px;border-bottom:3px solid var(--c);padding-bottom:12px}
#n{font-family:'Big Shoulders Display',sans-serif;font-weight:900;font-size:92px;line-height:.8;color:var(--c)}
#l{font-size:16px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:#6b5f48;line-height:1.45}
#title{margin-top:4px;padding-top:.14em;font-family:'Big Shoulders Display',sans-serif;font-weight:900;text-transform:uppercase;line-height:1;color:#1c1915;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:3;overflow:hidden}
#tampon{position:absolute;right:92px;bottom:40px;width:150px;height:150px;border-radius:50%%;border:4px solid rgba(163,41,42,.72);color:rgba(163,41,42,.78);display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-14deg);font-weight:700;letter-spacing:.12em;text-transform:uppercase;mix-blend-mode:multiply}
#tampon b{font-size:30px;letter-spacing:.06em}
#tampon span{font-size:13px}
#url{position:absolute;left:60px;bottom:24px;font-family:'IBM Plex Mono',monospace;font-size:14px;letter-spacing:.16em;text-transform:uppercase;color:#5d5038}
</style></head><body>
<div id="ong" class="cond"><i></i><span id="ongt"></span></div><div id="chem"></div><div id="logo">ECG Prépa</div>
<div id="tir"><img id="img" alt=""><span class="gnum" id="gnum"></span><span class="sc" style="left:42%%;top:-17px;transform:rotate(-3deg)"></span><span class="sc" style="right:-38px;bottom:20px;width:110px;transform:rotate(-58deg)"></span></div>
<div id="et"><div id="piece"><span id="n"></span><span id="l" class="cond"></span></div><div id="title"></div></div>
<div id="tampon" class="cond"><span>ECG Prépa</span><b>Cours</b><span id="tan"></span></div>
<div id="url">ecg-prepa.fr · Cours</div></body></html>"""


# Chapitres de civilisation (langues, 2e année) qui ont une photo : maquette B « Plein cadre » choisie par
# le propriétaire (novembre 2026). Photo du chapitre en plein cadre, assombrie à gauche, logo « ECG Prépa »
# en haut, pastille « Civilisation · <pays> », titre blanc en Fraunces (1 ou 2 lignes, jamais 3), « Chapitre N · 2e année »,
# « ecg-prepa.fr · Cours » en bas et filet ; pastille et filet à la couleur de la langue (COULEURS).
GABARIT_PLEIN = """<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="file://%(racine)sfonts/fonts.css">
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden;position:relative;background:#0b0b0c}
#img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;object-position:60%% 30%%;display:block}
#voile{position:absolute;inset:0;background:linear-gradient(90deg,rgba(11,11,12,.92) 0%%,rgba(11,11,12,.72) 42%%,rgba(11,11,12,.12) 78%%)}
#c{position:absolute;inset:0;padding:54px 64px 58px;display:flex;flex-direction:column;justify-content:space-between}
#logo{font-family:'Playfair Display',serif;font-weight:700;font-size:30px;color:#fff}
#mil{display:flex;flex-direction:column;gap:18px;max-width:640px}
#label{align-self:flex-start;padding:7px 13px;color:#fff;font-family:'IBM Plex Mono',monospace;font-weight:500;font-size:16px;letter-spacing:.14em;text-transform:uppercase}
#title{font-family:'Fraunces',serif;font-weight:700;line-height:1.02;letter-spacing:-.02em;color:#fff;text-shadow:0 2px 20px rgba(0,0,0,.35)}
#meta{font-family:'IBM Plex Mono',monospace;font-weight:500;font-size:19px;letter-spacing:.08em;color:#e6e2d8}
#url{font-family:'IBM Plex Mono',monospace;font-weight:500;font-size:17px;letter-spacing:.16em;text-transform:uppercase;color:#d6d2c8}
#filet{position:absolute;left:0;right:0;bottom:0;height:8px}
</style></head><body>
<img id="img" alt=""><div id="voile"></div>
<div id="c"><div id="logo">ECG Prépa</div><div id="mil"><span id="label"></span><div id="title"></div><div id="meta"></div></div>
<div id="url">ecg-prepa.fr · Cours</div></div><div id="filet"></div></body></html>"""

PAYS = {'royaume-uni': 'Royaume-Uni', 'etats-unis': 'États-Unis', 'canada': 'Canada', 'allemagne': 'Allemagne',
        'autriche': 'Autriche', 'suisse': 'Suisse', 'espagne': 'Espagne', 'argentine': 'Argentine', 'chili': 'Chili',
        'cuba': 'Cuba', 'mexique': 'Mexique'}


def plein_de(rel, contenu, cours):
    """Chapitre de civilisation avec photo : (pastille, image, couleur, ligne du bas), sinon None."""
    p = rel.split('/')
    if not cours or not cours[1] or len(p) != 5 or p[1] != 'langues' or not p[-1].startswith('civi-'):
        return None
    m = re.search(r'"?\blabel"?:\s*\{\s*"?fr"?:\s*"([^"·]+?)\s*·', contenu)
    pays = m.group(1).strip() if m else PAYS.get(p[3].lower(), p[3].replace('-', ' ').title())
    meta = ('Chapitre ' + cours[4] + ' · ' if cours[4] else '') + '2e année'
    return 'Civilisation · ' + pays, cours[1], cours[2], meta


def archive_de(rel, contenu):
    """Chapitre d'HGG : (année, numéro, image ou None, couleur), sinon None."""
    m = re.match(r'(premiere|deuxieme)_annee/hgg/(?:chapitre-\d+/)?chapitre-(\d+)-hgg\.html$', rel)
    if not m:
        return None
    img = re.search(r'class="t-photo[^"]*"[^>]*>\s*<img src="([^"]+)"', contenu)
    chemin = os.path.normpath(os.path.join(RACINE, os.path.dirname(rel), img.group(1))) if img else image_cours(rel, contenu)
    if chemin and not chemin.startswith('data:') and not os.path.exists(chemin):
        chemin = None
    c = re.search(r'--a1:\s*(#[0-9a-fA-F]{6})', contenu)
    return ('1re année' if m.group(1) == 'premiere' else '2e année'), m.group(2), chemin, (c.group(1) if c else COULEURS['hgg'])


def auteur_de(rel, contenu):
    """Fiche auteur de l'Humanité : (« Fiche auteur », portrait, couleur, « naissance – mort »), sinon None."""
    if '/Fiches auteurs/' not in rel or ('class="f-portrait"' not in contenu and 'class="idc"' not in contenu):
        return None
    # ancien gabarit (f-portrait) ou nouveau (portrait dans la fiche d'identité .idc)
    img = (re.search(r'<figure class="f-portrait">\s*<img src="([^"]+)"', contenu)
           or re.search(r'<aside class="idc"[^>]*>\s*<figure>\s*<img src="([^"]+)"', contenu))
    if not img:
        return None
    chemin = os.path.normpath(os.path.join(RACINE, os.path.dirname(rel), img.group(1)))
    c = re.search(r'--accent:\s*(#[0-9a-fA-F]{3,8})', contenu)
    ans = [re.search(r'\b(\d{3,4})\b', html.unescape(re.sub(r'<[^>]+>', '', x))) for x in
           re.findall(r'<dt>(?:Naissance|Mort)</dt><dd>(.*?)</dd>', contenu)]
    dates = '\u00a0– '.join(a.group(1) for a in ans if a)
    return 'Fiche auteur', chemin, (c.group(1) if c else '#a83a2e'), dates


# Fiches auteurs de l'Humanité : maquette D « Frise des siècles », choisie par le propriétaire (novembre 2026).
# Fond vert nuit, logo, « Fiche auteur n° NN · Philosophe », prénom en blanc et nom à la couleur de la fiche
# (éclaircie), début de la thèse en une phrase, portrait rond cerclé de la couleur, et en bas une frise de
# 1400 à 2000 où la vie de l'auteur est une barre (comme l'index fiches-auteurs.html). Filet à la couleur.
GABARIT_FRISE = """<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="file://%(racine)sfonts/fonts.css">
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden;position:relative;background:#1b221d;color:#f3f5ef;-webkit-font-smoothing:antialiased}
.mono{font-family:'IBM Plex Mono',monospace;font-weight:500;letter-spacing:.14em;text-transform:uppercase}
#g{position:absolute;left:80px;top:52px;width:700px}
#logo{font-family:'Playfair Display',serif;font-weight:700;font-size:30px}
#k{font-size:16px;color:color-mix(in srgb,var(--c) 45%%,#fff);margin-top:58px}
h1{font-family:'Fraunces',serif;font-weight:700;font-size:80px;line-height:.98;letter-spacing:-.02em;margin-top:14px}
h1 span{display:block;color:color-mix(in srgb,var(--c) 55%%,#fff)}
#th{font-family:'Fraunces',serif;font-weight:500;font-size:26px;line-height:1.25;margin-top:20px;color:#d7dcd3}
#por{position:absolute;right:80px;top:70px;width:300px;height:300px;border-radius:50%%;object-fit:cover;border:6px solid var(--c)}
#frise{position:absolute;left:0;right:0;bottom:84px;height:60px}
#frise .axe{position:absolute;left:80px;right:80px;top:28px;height:2px;background:#4a554d}
#frise i{position:absolute;top:22px;width:2px;height:14px;background:#6d786f}
#frise em{position:absolute;top:42px;transform:translateX(-50%%);font-style:normal;font-family:'IBM Plex Mono',monospace;font-size:14px;color:#8e998f}
#vie{position:absolute;top:20px;height:18px;min-width:18px;border-radius:9px;background:color-mix(in srgb,var(--c) 70%%,#fff);box-shadow:0 0 0 3px #1b221d}
#lab{position:absolute;top:-14px;font-family:'IBM Plex Mono',monospace;font-size:15px;color:#fff;white-space:nowrap}
#url{position:absolute;left:80px;bottom:30px;font-size:15px;color:#8e998f}
#filet{position:absolute;left:0;right:0;bottom:0;height:8px;background:var(--c)}
</style></head><body>
<div id="g"><div id="logo">ECG Prépa</div><div id="k" class="mono"></div><h1 id="nom"></h1><p id="th"></p></div>
<img id="por" alt="">
<div id="frise"><div class="axe"></div><div id="ticks"></div><div id="vie"></div><div id="lab"></div></div>
<div id="url" class="mono">ecg-prepa.fr · L'Humanité</div>
<div id="filet"></div></body></html>"""


def frise_de(rel, contenu):
    """Fiche auteur au gabarit 2026 : données de la maquette « Frise des siècles », sinon None."""
    a = auteur_de(rel, contenu)
    h1 = re.search(r'<h1[^>]*>(.*?)<span>(.*?)</span>\s*</h1>', contenu, re.S)
    dds = [html.unescape(re.sub(r'<[^>]+>', '', x)) for x in
           re.findall(r'<dt>(?:Naissance|Mort)</dt><dd>(.*?)</dd>', contenu)]
    ans = [re.search(r'\b(\d{3,4})\b', x) for x in dds]
    if not a or not h1 or len(ans) < 2 or not all(ans):
        return None
    # années avant notre ère (Aristote) : négatives, et frise élargie à l'Antiquité
    an = [int(m.group(1)) * (-1 if 'av. J.-C.' in x else 1) for m, x in zip(ans, dds)]
    txt = lambda x: html.unescape(re.sub(r'<[^>]+>', '', x)).strip()
    num = re.search(r'Fiche auteur n°(?:&nbsp;|\s)*(\d+)', contenu)
    typ = re.search(r'<body[^>]*data-type="([^"]+)"', contenu)
    these = re.search(r'<div class="these">.*?<p>(.*?)</p>', contenu, re.S)
    th = re.split(r'\s*:\s', txt(these.group(1)).replace('\u00a0', ' '), maxsplit=1)[0].rstrip('. ') + '.' if these else ''
    kick = 'Fiche auteur' + (' n°\u00a0' + num.group(1) if num else '') + (' · ' + typ.group(1) if typ else '')
    return dict(img=a[1], couleur=a[2], prenom=txt(h1.group(1)), nom=txt(h1.group(2)), kick=kick,
                these=insecables(th), nait=an[0], mort=an[1],
                debut=1400 if an[0] >= 1400 else -500,
                lab=(f'{-an[0]} – {-an[1]} av. J.-C.' if an[1] < 0 else f'{an[0]} – {an[1]}'))


def insecables(t):
    """Typographie française : espace insécable avant « : ; ! ? » », après « et n°."""
    t = re.sub(r' ([:;!?»])', '\u00a0\\1', t)
    return re.sub(r'(«|n°) ', '\\1\u00a0', t)

def photo_de(rel, contenu):
    """Article « a-page » : (pays, chemin absolu de la photo de une, couleur d'accent), sinon None."""
    meta = re.search(r'<meta name="partage-photo" content="([^"]+)" data-pays="([^"]*)" data-accent="([^"]*)">', contenu)
    if meta:  # autre page qui demande le modèle des articles (grands sujets de l'année de civilisation)
        return html.unescape(meta.group(2)), os.path.normpath(os.path.join(RACINE, os.path.dirname(rel), meta.group(1))), meta.group(3)
    if 'class="a-page"' not in contenu:
        return None
    img = re.search(r'<img class="a-hero-img" src="([^"]+)"', contenu)
    pays = re.search(r'<span class="a-tag t0">([^<]+)</span>', contenu)
    if not img:
        return None
    chemin = os.path.normpath(os.path.join(RACINE, os.path.dirname(rel), img.group(1)))
    accent = re.search(r'--accent:\s*(#[0-9a-fA-F]{3,8})', contenu)
    return (html.unescape(pays.group(1)) if pays else ''), chemin, (accent.group(1) if accent else '#b5131f')


def titre_de(contenu):
    m = re.search(r'<title>([^<]*)</title>', contenu)
    t = html.unescape(m.group(1)).strip() if m else ''
    t = re.sub(r'^ECG Prépa\s*[—-]\s*', '', t)
    t = re.sub(r'\s*[—|]\s*(Civilisation \w+|[\w ]+ ECG|ECG Prépa)\s*$', '', t)
    return t.strip()


def fiche(rel, contenu):
    """Renvoie (clé du fichier image, étiquette, titre, fond, texte, accent, type de logo)."""
    p = rel.split('/')
    t = titre_de(contenu)
    stem = os.path.splitext(p[-1])[0]
    if p[0] == 'actualites':
        code = p[1] if len(p) > 2 else None
        lab = ED.get(code, 'Actualité')
        cle = 'actualites/' + (code + '-' if code else '') + stem
        if not t or t == '—': t = lab
        return cle, lab, t, '#b5131f', '#ffffff', '#ffffff', 'blanc'
    if p[0] == 'Culture-Generale' or rel == 'culture-generale.html':
        d = re.search(r'Dossier n°\s*(\d+)', contenu)
        lab = 'Culture générale' + (' · Dossier n° ' + d.group(1) if d else '')
        return 'culture-generale/' + stem, lab, t or 'Culture générale', '#16161a', '#e8e6e0', '#5bbfa8', 'accent'
    if p[0] == 'humanite' or rel == 'humanite.html':
        sous = {'cinema': 'Cinéma', 'litterature': 'Littérature', 'art': 'Art', 'musique': 'Musique', 'cours-humanite': 'Cours'}.get(p[1] if len(p) > 2 else '', '')
        lab = "L'Humanité" + (' · ' + sous if sous else '')
        t = re.sub(r'^(Littérature|Cinéma|Art|Musique)\s*[—-]\s*', '', t)
        return 'humanite/' + '-'.join(p)[:-5], lab, t or "L'Humanité", '#1c2433', '#e8e6e0', '#7c9ec9', 'accent'
    if p[0] == 'concours' or rel == 'concours.html':
        return 'concours/' + '-'.join(p)[:-5], 'Concours', t or 'Concours', '#0e1524', '#e8e6e0', '#7c9ec9', 'accent'
    if p[0] == 'flashcards':
        return 'flashcards', 'Espace de révision', t or 'Flashcards', '#16161a', '#e8e6e0', '#c8a96e', 'accent'
    if p[0] in ('premiere_annee', 'deuxieme_annee'):
        annee = '1re année' if p[0] == 'premiere_annee' else '2e année'
        mat, fond = MATIERES.get(p[1].lower(), (p[1].capitalize() if len(p) > 2 else 'Cours', '#2A3D5F')) if len(p) > 2 else ('Cours ECG', '#1A1208')
        lab = mat
        if len(p) > 3 and p[1] == 'langues':
            lab += ' · ' + LANGUES.get(p[2].lower(), p[2].capitalize())
        m = re.match(r'^[^:]{0,25}?(Chapitre|Leçon|Notion)\s*(\d+)\s*:\s*(.*)$', t)
        if m and not re.search(r'Chapitre|Leçon|Notion', lab):
            lab += ' · %s %s' % (m.group(1), m.group(2)); t = m.group(3)
        t = re.sub(r'^%s\s*[·—-]\s*' % re.escape(mat), '', t)
        lab += ' · ' + annee
        cle = 'cours/' + '-'.join(p)[:-5]
        return cle, lab, t or mat, fond, '#F5F0E8', '#C9A84C', 'accent'
    return None


def balises(titre, url):
    t = html.escape(titre, quote=True)
    return ('<meta property="og:type" content="article">\n<meta property="og:title" content="%s">\n'
            '<meta property="og:image" content="%s">\n<meta property="og:image:width" content="1200">\n'
            '<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="%s">\n'
            '<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="%s">'
            % (t, url, t, url))


def main():
    from playwright.sync_api import sync_playwright
    args = sys.argv[1:]
    refaire = '--refaire' in args
    args = [a for a in args if a != '--refaire']
    if args:
        pages = [os.path.relpath(os.path.abspath(a), RACINE) for a in args]
    else:
        pages = sorted({os.path.relpath(f, RACINE) for g in PERIMETRE for f in glob.glob(RACINE + g, recursive=True)})
    travail = []
    for rel in pages:
        try:
            contenu = open(RACINE + rel, encoding='utf-8').read()
        except OSError:
            continue
        if ('og:image' in contenu and not refaire) or '</head>' not in contenu:
            continue
        f = fiche(rel, contenu)
        if f:
            travail.append((rel, contenu, f))
    if not travail:
        print('Rien à faire : toutes les pages ont déjà une image de partage.')
        return
    gab = tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8')
    gab.write(GABARIT % {'racine': RACINE}); gab.close()
    gab_photo = tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8')
    gab_photo.write(GABARIT_PHOTO % {'racine': RACINE}); gab_photo.close()
    gab_visuel = tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8')
    gab_visuel.write(GABARIT_VISUEL % {'racine': RACINE}); gab_visuel.close()
    gab_plein = tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8')
    gab_plein.write(GABARIT_PLEIN % {'racine': RACINE}); gab_plein.close()
    gab_archive = tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8')
    gab_archive.write(GABARIT_ARCHIVE % {'racine': RACINE}); gab_archive.close()
    gab_frise = tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8')
    gab_frise.write(GABARIT_FRISE % {'racine': RACINE}); gab_frise.close()
    with sync_playwright() as pw:
        chemin = os.environ.get('CHROMIUM_PATH') or ('/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None)
        nav = pw.chromium.launch(executable_path=chemin) if chemin else pw.chromium.launch()
        page = nav.new_page(viewport={'width': 1200, 'height': 630})
        page.goto('file://' + gab.name)
        page.evaluate('document.fonts.ready')
        page_photo = nav.new_page(viewport={'width': 1200, 'height': 630})
        page_photo.goto('file://' + gab_photo.name)
        page_photo.evaluate('document.fonts.ready')
        page_visuel = nav.new_page(viewport={'width': 1200, 'height': 630})
        page_visuel.goto('file://' + gab_visuel.name)
        page_visuel.evaluate('document.fonts.ready')
        page_plein = nav.new_page(viewport={'width': 1200, 'height': 630})
        page_plein.goto('file://' + gab_plein.name)
        page_plein.evaluate('document.fonts.ready')
        page_archive = nav.new_page(viewport={'width': 1200, 'height': 630})
        page_archive.goto('file://' + gab_archive.name)
        page_archive.evaluate('document.fonts.ready')
        page_frise = nav.new_page(viewport={'width': 1200, 'height': 630})
        page_frise.goto('file://' + gab_frise.name)
        page_frise.evaluate('document.fonts.ready')
        for rel, contenu, (cle, lab, titre, fond, fg, accent, logo) in travail:
            sortie = 'partage/' + cle + '.jpg'
            os.makedirs(os.path.dirname(RACINE + sortie), exist_ok=True)
            archive = archive_de(rel, contenu)
            photo = None if archive else photo_de(rel, contenu)
            visuel = None if photo or archive else (visuel_de(rel, contenu) or auteur_de(rel, contenu) or cours_de(rel, contenu))
            cours = None if photo or visuel or archive else cours_ecg(rel, contenu, lab)
            plein = plein_de(rel, contenu, cours)
            if plein:
                cours = None
            frise = frise_de(rel, contenu)
            if frise:
                h1 = re.search(r'<h1[^>]*>(.*?)</h1>', contenu, re.S)
                titre = html.unescape(re.sub(r'<[^>]+>', '', h1.group(1))).strip()
                page_frise.evaluate("""(d) => new Promise(ok => {
                  document.body.style.setProperty('--c', d.couleur);
                  document.getElementById('k').textContent = d.kick;
                  const h = document.getElementById('nom'); h.textContent = d.prenom + ' ';
                  const s = document.createElement('span'); s.textContent = d.nom; h.appendChild(s);
                  const th = document.getElementById('th'); th.textContent = d.these;
                  const X = a => 80 + (a - d.debut) / (2000 - d.debut) * 1040;
                  const pas = d.debut < 1400 ? [-500, 0, 500, 1000, 1500, 2000] : [1400, 1500, 1600, 1700, 1800, 1900, 2000];
                  document.getElementById('ticks').innerHTML = pas.map(a =>
                    '<i style="left:' + X(a) + 'px"></i><em style="left:' + X(a) + 'px">' + (a < 0 ? -a + ' av. J.-C.' : a) + '</em>').join('');
                  const v = document.getElementById('vie'); v.style.left = X(d.nait) + 'px'; v.style.width = Math.max(6, X(d.mort) - X(d.nait)) + 'px';
                  const l = document.getElementById('lab'); l.textContent = d.lab; l.style.left = X(d.nait) + 'px';
                  const i = document.getElementById('por');
                  i.onload = i.onerror = () => document.fonts.ready.then(() => {
                    let t = 80; h.style.fontSize = t + 'px';
                    while (t > 52 && (h.scrollWidth > h.clientWidth || h.offsetHeight > t * .98 * 2 + 4)) { t -= 2; h.style.fontSize = t + 'px'; }
                    let u = 26; th.style.fontSize = u + 'px';
                    while (u > 18 && th.offsetHeight > u * 1.25 * 2 + 4) { u -= 1; th.style.fontSize = u + 'px'; }
                    ok(); });
                  i.src = d.img; })""", dict(frise, img='file://' + frise['img']))
                page_frise.screenshot(path=RACINE + sortie, type='jpeg', quality=86)
            elif archive:
                annee, num, img, couleur = archive
                titre = insecables(re.sub(r'^(?:HGG\s*)?Chapitre\s*\d+\s*[:—–-]\s*', '', titre))
                n = len(titre)
                taille = 62 if n < 24 else 56 if n < 34 else 50 if n < 46 else 44 if n < 58 else 40
                page_archive.evaluate("""([titre, img, taille, couleur, annee, num]) => new Promise(ok => {
                  document.body.style.setProperty('--c', couleur); document.body.classList.toggle('sans', !img);
                  document.getElementById('ongt').textContent = 'HGG · ' + annee;
                  document.getElementById('n').textContent = num.padStart(2, '0');
                  document.getElementById('gnum').textContent = num.padStart(2, '0');
                  document.getElementById('l').innerHTML = 'Chapitre<br>HGG · ' + annee;
                  document.getElementById('tan').textContent = annee;
                  const t = document.getElementById('title'); t.innerHTML = titre.replace(/&/g, '&amp;').replace(/</g, '&lt;').split(' ').map(w => w.includes('-') ? '<span style="white-space:nowrap">' + w + '</span>' : w).join(' '); t.style.fontSize = taille + 'px';
                  const i = document.getElementById('img'); if (!img) return document.fonts.ready.then(() => ok());
                  i.onload = i.onerror = () => document.fonts.ready.then(() => ok()); i.src = img; })""",
                                      [titre, (img if not img or img.startswith('data:') else 'file://' + img), taille, couleur, annee, num])
                page_archive.screenshot(path=RACINE + sortie, type='jpeg', quality=84)
            elif plein:
                pastille, img, couleur, meta = plein
                titre = insecables(re.sub(r'\s*·\s*Civilisation \w+$', '', titre)); meta = insecables(meta)
                page_plein.evaluate("""([rub, titre, img, couleur, meta]) => new Promise(ok => {
                  const l = document.getElementById('label'); l.textContent = rub; l.style.background = couleur;
                  document.getElementById('filet').style.background = couleur;
                  document.getElementById('meta').textContent = meta;
                  const t = document.getElementById('title'); t.textContent = titre;
                  const i = document.getElementById('img');
                  i.onload = i.onerror = () => document.fonts.ready.then(() => {
                    let taille = 74; t.style.fontSize = taille + 'px';
                    while (taille > 36 && t.offsetHeight > taille * 1.02 * 2 + 4) { taille -= 2; t.style.fontSize = taille + 'px'; }
                    ok(); });
                  i.src = img; })""", [pastille, titre, 'file://' + img, couleur, meta])
                page_plein.screenshot(path=RACINE + sortie, type='jpeg', quality=84)
            elif cours:
                pastille, img, couleur, meta, num = cours
                titre = re.sub(r'\s*·\s*Civilisation \w+$', '', titre)
                m = re.match(r'^(Leçon|Chapitre|Notion|Colle)\s*(\d+)\s*[—:–-]\s*(.+)$', titre)
                if m:
                    titre = m.group(3)[:1].upper() + m.group(3)[1:]
                    if m.group(1) not in meta:
                        meta = m.group(1) + ' ' + m.group(2) + (' · ' + meta if meta else '')
                titre = insecables(titre); meta = insecables(meta)
                taille = 64 if len(titre) <= 30 else 56 if len(titre) <= 50 else 48 if len(titre) <= 75 else 42
                page_visuel.evaluate("""([rub, titre, img, taille, couleur, meta, num]) => new Promise(ok => {
                  document.body.classList.toggle('sans', !img); document.body.style.setProperty('--coul', couleur);
                  document.getElementById('url').textContent = 'ecg-prepa.fr · Cours';
                  document.getElementById('num').textContent = num;
                  const l = document.getElementById('label'); l.textContent = rub; l.style.background = couleur;
                  document.getElementById('filet').style.background = couleur;
                  const t = document.getElementById('title'); t.innerHTML = titre.replace(/&/g, '&amp;').replace(/</g, '&lt;').split(' ').map(w => w.includes('-') ? '<span style="white-space:nowrap">' + w + '</span>' : w).join(' '); t.style.fontSize = taille + 'px';
                  document.getElementById('meta').textContent = meta;
                  if (!img) { document.body.style.background = 'radial-gradient(circle at 85% 50%, ' + couleur + '55, #0b0b0c 60%)'; return ok(); }
                  document.body.style.background = '#0b0b0c';
                  let n = 0; const fini = () => { if (++n === 2) ok(); };
                  const v = document.getElementById('vis');
                  v.onload = () => { const W = 420, H = 470, r = Math.min(v.naturalWidth / v.naturalHeight, 1.45);
                    const w = r > W / H ? W : H * r; v.style.width = w + 'px'; v.style.height = w / r + 'px'; fini(); };
                  v.onerror = fini; v.src = img;
                  const f = document.getElementById('fond'); f.onload = f.onerror = fini; f.src = img; })""",
                                     [pastille, titre, (img if not img or img.startswith('data:') else 'file://' + img), taille, couleur, meta, num])
                page_visuel.screenshot(path=RACINE + sortie, type='jpeg', quality=82)
            elif visuel:
                rub, img, couleur, meta = visuel
                if rub.startswith('Cours '):
                    titre = re.sub(r'^Cours Humanité\s*·\s*', '', titre)
                if rub == 'Fiche auteur':
                    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', contenu, re.S)
                    if h1: titre = html.unescape(re.sub(r'<[^>]+>', '', h1.group(1))).strip()
                titre = insecables(titre); meta = insecables(meta)
                taille = 64 if len(titre) <= 30 else 56 if len(titre) <= 50 else 48 if len(titre) <= 75 else 42
                page_visuel.evaluate("""([rub, titre, img, taille, couleur, meta]) => new Promise(ok => {
                  document.body.classList.remove('sans'); document.body.style.background = '#0b0b0c';
                  document.getElementById('url').textContent = "ecg-prepa.fr · L'Humanité";
                  const l = document.getElementById('label'); l.textContent = rub; l.style.background = couleur;
                  document.getElementById('filet').style.background = couleur;
                  const t = document.getElementById('title'); t.textContent = titre; t.style.fontSize = taille + 'px';
                  document.getElementById('meta').textContent = meta;
                  let n = 0; const fini = () => { if (++n === 2) ok(); };
                  const v = document.getElementById('vis');
                  v.onload = () => { const W = 420, H = 470, r = rub.startsWith('Cours ') ? Math.min(v.naturalWidth / v.naturalHeight, 1.3) : v.naturalWidth / v.naturalHeight;
                    const w = r > W / H ? W : H * r; v.style.width = w + 'px'; v.style.height = w / r + 'px'; fini(); };
                  v.onerror = fini; v.src = img;
                  const f = document.getElementById('fond'); f.onload = f.onerror = fini; f.src = img; })""",
                                     [rub, titre, 'file://' + img, taille, couleur, meta])
                page_visuel.screenshot(path=RACINE + sortie, type='jpeg', quality=82)
            elif photo:
                pays, img, accent = photo
                titre = re.sub(r'\s*·\s*Civilisation \w+$', '', titre)
                taille = 60 if len(titre) <= 50 else 54 if len(titre) <= 75 else 46 if len(titre) <= 100 else 40
                page_photo.evaluate("""([lab, titre, img, taille, accent]) => new Promise(ok => {
                  const l = document.getElementById('label'); l.textContent = lab; l.style.background = accent;
                  document.getElementById('filet').style.background = accent;
                  const t = document.getElementById('title'); t.innerHTML = titre.replace(/&/g, '&amp;').replace(/</g, '&lt;').split(' ').map(w => w.includes('-') ? '<span style="white-space:nowrap">' + w + '</span>' : w).join(' '); t.style.fontSize = taille + 'px';
                  const i = document.getElementById('img'); i.onload = i.onerror = () => ok(); i.src = img; })""",
                                    [pays or 'Actualité', titre, 'file://' + img, taille, accent])
                page_photo.screenshot(path=RACINE + sortie, type='jpeg', quality=80)
            else:
                taille = 72 if len(titre) <= 55 else 62 if len(titre) <= 85 else 54 if len(titre) <= 110 else 46
                page.evaluate("""([lab, titre, fond, fg, accent, logo, taille]) => {
                  const c = document.getElementById('c'); c.style.background = fond; c.style.color = fg;
                  const l = document.getElementById('label'); l.textContent = lab; l.style.color = accent;
                  document.getElementById('logo').style.color = logo === 'blanc' ? '#fff' : accent;
                  document.getElementById('bar').style.background = accent;
                  const t = document.getElementById('title'); t.textContent = titre; t.style.fontSize = taille + 'px';
                  document.getElementById('url').style.color = fg; }""",
                              [lab, titre, fond, fg, accent, logo, taille])
                page.screenshot(path=RACINE + sortie, type='jpeg', quality=68)
            if 'og:image' in contenu:
                # Image refaite : nouvelle adresse, sinon les réseaux gardent l'ancienne en cache.
                v = datetime.datetime.now().strftime('%Y%m%d%H%M')
                nouveau = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"?]*(?:\?v=\d+)?"',
                                 lambda m: m.group(1) + SITE + sortie + '?v=' + v + '"', contenu)
            else:
                nouveau = contenu.replace('</head>', balises(titre, SITE + sortie) + '\n</head>', 1)
            open(RACINE + rel, 'w', encoding='utf-8').write(nouveau)
        nav.close()
    os.unlink(gab.name)
    os.unlink(gab_photo.name)
    os.unlink(gab_visuel.name)
    os.unlink(gab_archive.name)
    os.unlink(gab_frise.name)
    print('%d image(s) de partage créée(s) dans partage/.' % len(travail))


if __name__ == '__main__':
    main()
