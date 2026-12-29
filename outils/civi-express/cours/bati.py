"""Construit la page d'un cours complet de civilisation (fiche de pays) à partir d'un module de contenu.

Anglophone par défaut ; META['langue']='espagnol' ou 'allemand' (les couples sont alors (fr, es) ou (fr, de)).

Usage : python3 outils/civi-express/cours/bati.py <module>      (ex. independance)
Le module (même dossier) définit META, HERO, CHAPS, MOTS, ARTICLE, SOURCES ; tous les textes sont des couples (fr, en).
La page est écrite dans deuxieme_annee/langues/anglais/<META['dossier']>/<META['fichier']>.html (défaut : etats-unis),
sur le modèle des grands sujets (sujets/25-ans-apres-le-11-septembre.html : style et script) ; la barre et les balises og:
sont reprises de la page déjà en place (elle doit exister). Relancer l'outil réécrit la page tout entière : ne pas la
modifier à la main. Images dans <dossier>/images/, ou chemin relatif (../../../../actualites/en/images/…).
"""
import os, re, sys, html as H, importlib
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, '..', '..', '..'))
sys.path.insert(0, ICI)
C = importlib.import_module(sys.argv[1])
HERO, CHAPS, MOTS, ARTICLE, SOURCES, META = C.HERO, C.CHAPS, C.MOTS, C.ARTICLE, C.SOURCES, C.META
LANGUE = META.get('langue', 'anglais')
L2 = {'anglais': 'en', 'espagnol': 'es', 'allemand': 'de'}[LANGUE]
# Page modèle : style, interrupteur de langue et script.
MODELE = {'anglais': 'sujets/25-ans-apres-le-11-septembre.html', 'espagnol': 'sujets/la-crise-migratoire.html',
          'allemand': 'sujets/la-percee-de-l-afd.html'}[LANGUE]
R = os.path.join(RACINE, 'deuxieme_annee', 'langues', LANGUE, META.get('dossier', 'etats-unis')) + '/'
MOD = open(os.path.join(RACINE, 'deuxieme_annee', 'langues', LANGUE, MODELE)).read()
OLD = open(R + META['fichier'] + '.html').read() if os.path.exists(R + META['fichier'] + '.html') else ''
if 'location.replace(' in OLD:  # fiche fusionnée : son module ne sert plus que de source à la fiche qui la remplace
    sys.exit('page de renvoi : construire la fiche qui remplace « %s »' % META['fichier'])
# Libellés de la langue étudiée : (français, langue étudiée).
LIB = {
  'anglais': dict(chap='Chapter', ret='Key takeaway', fk='For your essay in English', mots='10 words for your essay',
                  ajout='＋ add a word to your flashcards', aria='Add “%s” to my flashcards', ajouter='Add to my flashcards', dans='In my flashcards',
                  actu='The story today', plus='Going further', site='On ECG Prépa', lire='Read the article →', sources='Sources'),
  'espagnol': dict(chap='Capítulo', ret='Para recordar', fk='Para tu redacción en español', mots='10 palabras para tu redacción',
                   ajout='＋ añade una palabra a tus tarjetas', aria='Añadir «%s» a mis tarjetas', ajouter='Añadir a mis tarjetas', dans='En mis tarjetas',
                   actu='El tema hoy', plus='Para saber más', site='En ECG Prépa', lire='Leer el artículo →', sources='Fuentes'),
  'allemand': dict(chap='Kapitel', ret='Zum Merken', fk='Für deinen Aufsatz auf Deutsch', mots='10 Wörter für deinen Aufsatz',
                   ajout='＋ ein Wort zu deinen Lernkarten hinzufügen', aria='„%s“ zu meinen Lernkarten hinzufügen', ajouter='Zu meinen Lernkarten hinzufügen', dans='In meinen Lernkarten',
                   actu='Das Thema heute', plus='Mehr dazu', site='Auf ECG Prépa', lire='Artikel lesen →', sources='Quellen'),
}[LANGUE]
def lib(cle, fr):
    return LIB[cle] if X else fr
X = 0  # 0 = fr, 1 = langue étudiée
def t(p): return p[X] if isinstance(p, tuple) else p

def typo(h):
    """Espaces insécables du français, hors balises."""
    def f(m):
        s = m.group(0)
        s = re.sub(r" ([:;!?%»])", "\u00a0\\1", s)
        s = re.sub(r"« ", "«\u00a0", s)
        s = re.sub(r"(\d) (\d{3})\b", "\\1\u00a0\\2", s)
        s = re.sub(r"\b(\d+) (Juillet|juillet|juin|avril|mars|janvier|août|novembre|décembre|pieds|mètres|millions|pages|stands|milliards|soldats|militaires|jours|barils|%)", "\\1\u00a0\\2", s)
        return s
    return re.sub(r'(?<=>)[^<]+|^[^<]+', f, h)

BOX = 'class="box" style="background: #fff; border: 1px solid #e4dfd2; display: flex; flex-direction: column; gap: 12px"'
SRC = '<div style="font: 400 12px Inter, sans-serif; color: #5d6478">%s</div>'
def side_item(it, lazy=True):
    k = it[0]; lz = 'loading="lazy" ' if lazy else ''
    if k == 'fig':
        return '<figure class="fig"><img %ssrc="%s" alt="%s"><figcaption>%s</figcaption></figure>' % (lz, it[1], H.escape(t(it[2])), t(it[3]))
    if k == 'pers':
        return '<div class="pers"><img %ssrc="%s" alt="%s"><div>%s</div></div>' % (lz, it[1], H.escape(t(it[2])), t(it[3]))
    if k == 'barres':
        mx = max(r[1] for r in it[2])
        rows = ''.join('<div class="bar"><span style="flex-basis: 104px">%s</span><i><u style="width: %d%%; background: %s"></u></i><b>−%d</b></div>' % (t(l), round(v / mx * 100), c, v) for l, v, c in it[2])
        return '<div %s><div class="kick">%s</div>%s%s</div>' % (BOX, t(it[1]), rows, SRC % t(it[3]))
    if k == 'lignes':
        rows = ''.join('<div><div style="display: flex; justify-content: space-between; align-items: baseline; gap: 8px"><span style="font: 600 14px/1.3 Inter, sans-serif; color: #26304a">%s</span><b style="font: 700 20px Fraunces, serif; color: %s; white-space: nowrap">%s</b></div><div style="height: 12px; background: #ece7db; border-radius: 4px; margin-top: 6px"><div style="width: %d%%; min-width: 4px; height: 12px; background: %s; border-radius: 4px"></div></div></div>' % (t(l), c if c != '#9db4de' else '#14213d', t(v), p, c) for l, v, p, c in it[2])
        return '<div %s><div class="kick">%s</div>%s%s</div>' % (BOX, t(it[1]), rows, SRC % t(it[3]))
    if k == 'texte':
        rows = ''.join('<li style="padding: 9px 0; border-top: 1px solid #ece7db; font: 400 14.5px/1.45 Inter, sans-serif; color: #26304a">%s</li>' % t(x) for x in it[2])
        return '<div %s><div class="kick">%s</div><ul style="margin: 0; padding: 0; list-style: none">%s</ul>%s</div>' % (BOX, t(it[1]), rows, SRC % t(it[3]))
    if k == 'record':
        mx = max(r[1] for r in it[2])
        fmt = lambda v: ('{:,}'.format(v).replace(',', '\u00a0') if X == 0 else '{:,}'.format(v).replace(',', '.' if L2 in ('es', 'de') else ','))
        rows = ''.join('<div><div style="display: flex; justify-content: space-between; align-items: baseline; gap: 8px"><span style="font: 600 14px/1.3 Inter, sans-serif; color: #26304a">%s</span><b style="font: 700 20px Fraunces, serif; color: %s; white-space: nowrap">%s</b></div><div style="height: 12px; background: #ece7db; border-radius: 4px; margin-top: 6px"><div style="width: %d%%; height: 12px; background: %s; border-radius: 4px"></div></div></div>' % (t(l), c, fmt(v), round(v / mx * 100), c) for l, v, c in it[2])
        return '<div %s><div class="kick">%s</div>%s%s</div>' % (BOX, t(it[1]), rows, SRC % t(it[3]))
    if k == 'gerry':
        def carte(nom, districts, res):
            d = ''.join('<div class="gd">%s</div>' % ''.join('<i class="%s"></i>' % ('b' if c == 'B' else 'r') for c in dist) for dist in districts)
            return '<div class="gc"><div class="gn">%s</div><div class="gds">%s</div><div class="gr">%s</div></div>' % (nom, d, res)
        if X == 0:
            c1 = carte('Carte 1', ['BBBRR'] * 3, '<b class="bb">3 sièges démocrates</b> sur 3')
            c2 = carte('Carte 2', ['BBBBB', 'BBRRR', 'BBRRR'], '<b class="rr">2 sièges républicains</b> sur 3')
        else:
            c1 = carte('Map 1', ['BBBRR'] * 3, '<b class="bb">3 Democratic seats</b> out of 3')
            c2 = carte('Map 2', ['BBBBB', 'BBRRR', 'BBRRR'], '<b class="rr">2 Republican seats</b> out of 3')
        return '<div %s><div class="kick">%s</div><div class="gy">%s%s</div>%s</div>' % (BOX, t(it[1]), c1, c2, SRC % t(it[2]))
    raise ValueError(k)

def bloc(lang):
    global X
    X = lang
    p = L2 + '-' if lang else ''
    o = []
    o.append('<div class="wrap" style="max-width: 1120px; margin: 0 auto; padding: 48px 24px 80px; display: flex; flex-direction: column; gap: 28px; font-family: Inter, sans-serif">')
    h = HERO
    ess = ''.join('<div class="box" style="background: #fff; border: 1px solid #e4dfd2"><div style="font: 700 30px/1 Fraunces, serif; color: #b3282d">%d</div><div style="font: 600 17px/1.35 Fraunces, serif; color: #14213d; margin-top: 8px">%s</div><div class="lg">%s</div></div>' % (i + 1, t(a), t(b)) for i, (a, b) in enumerate(h['ess'][1]))
    o.append('''<header style="display: flex; flex-direction: column; gap: 22px">
<div class="g-hero" style="display: grid; grid-template-columns: minmax(0, 1fr) 400px; gap: 36px; align-items: stretch">
<div style="display: flex; flex-direction: column; gap: 22px; padding: 8px 0">
<div style="display: flex; flex-wrap: wrap; gap: 8px 14px; align-items: center"><span class="kick">%s</span></div>
<h1 class="h1l" style="margin: 0; font: 700 %dpx/1.02 Fraunces, serif; color: #14213d">%s</h1>
<p class="p" style="font-size: 18.5px; margin: 0">%s</p>
<figure style="margin: auto 0 0; border-top: 1px solid #d9d3c4; padding-top: 20px"><blockquote style="margin: 0; font: 600 31px/1.25 Fraunces, serif; color: #14213d">%s</blockquote><figcaption style="margin-top: 10px; font: 400 13.5px/1.5 Inter, sans-serif; color: #5d6478">%s</figcaption></figure>
</div>
<figure class="fig" style="display: flex; flex-direction: column"><img src="%s" alt="%s" style="aspect-ratio: auto; flex: 1 1 0; min-height: 0; height: 0; border-radius: 18px%s"><figcaption>%s</figcaption></figure>
</div>
<div class="kick" style="margin-top: 6px">%s</div>
<div class="g3" style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px">%s</div>
</header>''' % (t(h['kick']), h.get('h1size', 84), t(h['h1']).replace(' <br>', '<br>').replace('<br>', ' <br>'), t(h['chapo']), t(h['quote']), t(h['qsrc']), h['img'], H.escape(t(h['alt'])), ('; object-position: %s' % h['pos']) if h.get('pos') else '', t(h['cap']), t(h['ess'][0]), ess))
    for n, c in enumerate(CHAPS, 1):
        main = ''
        for k, (st, txt) in enumerate(c['subs'], 1):
            main += '<h3 class="h3"><span>%d.%d</span>%s</h3>\n<p class="p">%s</p>\n' % (n, k, t(st), txt[lang])
        side = '\n'.join(side_item(it) for it in c['side'])
        gauche = n == META.get('gauche', 4)
        cols = ('<div class="side">\n%s\n</div>\n<div class="main">\n%s</div>' if gauche else '<div class="main">\n%s</div>\n<div class="side">\n%s\n</div>') % ((side, main) if gauche else (main, side))
        o.append('''<section id="%sc%d" class="chap">
<div class="chead"><span class="n">%d</span><div><div class="kick">%s %d</div><h2>%s</h2></div></div>
<div class="cols">
%s
</div>
<div class="ret"><b>%s</b><span>%s</span></div>
</section>''' % (p, n, n, lib('chap', 'Chapitre'), n, t(c['t']), cols, lib('ret', 'À retenir'), t(c['ret'])))
    rows = ''
    for en, fr in MOTS:
        lab = ('Ajouter « %s » à mes flashcards' % en) if lang == 0 else (LIB['aria'] % en)
        rows += '<div style="display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr) 24px; gap: 14px; align-items: center; border-bottom: 1px solid #ece7db; padding-bottom: 7px"><b style="color: #14213d">%s</b><span style="color: #5d6478">%s</span><label class="fcw"><input type="checkbox" data-en="%s" data-fr="%s" aria-label="%s"><span class="fa" title="%s">＋</span><span class="fd" title="%s">✓</span></label></div>' % (
            en, fr, H.escape(en), H.escape(fr), H.escape(lab), lib('ajouter', 'Ajouter à mes flashcards'), lib('dans', 'Dans mes flashcards'))
    o.append('''<section id="%slexique" class="chap" style="gap: 16px">
<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 12px"><div><div class="kick">%s</div><h2 style="margin: 4px 0 0; font: 700 38px/1.1 Fraunces, serif; color: #14213d">%s</h2></div><span style="font: 400 13px Inter, sans-serif; color: #5d6478">%s</span></div>
<div class="lx2" style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px 36px; font: 400 14.5px/1.4 Inter, sans-serif">%s</div>
</section>''' % (p, lib('fk', 'Pour ta copie en ' + LANGUE), lib('mots', '10 mots pour ta copie'), lib('ajout', '＋ ajoute un mot à tes flashcards'), rows))
    a = ARTICLE
    src = ''
    for i, (d, org, bg, fg, txt, url, lien) in enumerate(SOURCES):
        src += '<li style="padding: 14px 0; border-top: 1px solid #ece7db"><div style="display: flex; gap: 8px; align-items: center"><b style="font: 700 13px Inter, sans-serif; color: %s">%s</b><span style="padding: 3px 10px; border-radius: 99px; background: %s; font: 700 11px Inter, sans-serif; color: %s">%s</span></div><div style="font: 400 14.5px/1.5 Inter, sans-serif; color: #26304a; margin-top: 5px">%s</div><a href="%s" target="_blank" rel="noopener" style="display: inline-block; margin-top: 8px; font: 600 13px Inter, sans-serif; color: #1f4e96; text-decoration: none; border-bottom: 1px solid #b9c8e6">%s ↗</a></li>' % (
            '#b3282d' if i == 0 else '#14213d', t(d), bg, fg, org, t(txt), url, t(lien))
    o.append('''<section id="%splus" class="chap" style="gap: 18px">
<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 12px"><div><div class="kick">%s</div><h2 style="margin: 4px 0 0; font: 700 38px/1.1 Fraunces, serif; color: #14213d">%s</h2></div></div>
<div class="g-conc" style="display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.25fr); gap: 28px; align-items: stretch">
<a href="%s" style="display: flex; flex-direction: column; text-decoration: none; color: inherit; border: 1px solid #e4dfd2; border-radius: 14px; overflow: hidden; background: #fbfaf6">
<img loading="lazy" src="%s" alt="%s" style="width: 100%%; height: 210px; object-fit: cover; display: block">
<div style="padding: 16px 18px 18px; flex: 1; display: flex; flex-direction: column">
<div style="display: flex; gap: 8px; align-items: center"><span style="padding: 3px 9px; border-radius: 99px; background: #1f4e96; color: #fff; font: 600 11px Inter, sans-serif">%s</span><span style="font: 400 12px Inter, sans-serif; color: #5d6478">%s</span></div>
<div style="font: 700 18px/1.25 Fraunces, serif; color: #14213d; margin-top: 10px">%s</div>
<div style="font: 400 13.5px/1.5 Inter, sans-serif; color: #3d4556; margin-top: 8px">%s</div>
<div style="margin-top: auto; padding-top: 14px; font: 600 14px Inter, sans-serif; color: #1f4e96">%s</div>
</div>
</a>
<div>
<div class="kick" style="color: #5d6478; margin-bottom: 2px">%s</div>
<ul style="margin: 0; padding: 0; list-style: none">%s</ul>
</div>
</div>
</section>''' % (p, lib('actu', 'Actualité du sujet'), lib('plus', 'Pour aller plus loin'), a['href'], a['img'], H.escape(t(a['alt'])),
         lib('site', 'Sur ECG Prépa'), t(a['meta']), t(a['titre']), t(a['resume']), lib('lire', "Lire l'article →"), lib('sources', 'Sources'), src))
    o.append('</div>')
    s = '\n'.join(o)
    return typo(s) if lang == 0 else s

fr, en = bloc(0), bloc(1)
assert '—' not in fr + en
# --- assemblage à partir du modèle du 11-Septembre
head_style = re.search(r'<style>.*?</style>', MOD, re.S).group(0)
if '.cc .gy{' not in head_style:
    head_style = head_style.replace('</style>', '''@media (max-width:760px){.cc h1.h1l{font-size:36px!important}.cc h1.h1l br{display:none}}
.cc .gy{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.cc .gc{background:#f6f3ec;border-radius:12px;padding:12px;display:flex;flex-direction:column;gap:8px}
.cc .gn{font:700 12px Inter,sans-serif;color:#14213d;letter-spacing:.06em;text-transform:uppercase}
.cc .gds{display:flex;flex-direction:column;gap:5px}
.cc .gd{display:flex;gap:5px;padding:5px 6px;border:1.5px dashed #b9b3a3;border-radius:8px;background:#fff}
.cc .gd i{width:13px;height:13px;border-radius:50%;display:block}.cc .gd i.b{background:#1f4e96}.cc .gd i.r{background:#b3282d}
.cc .gr{font:400 12.5px/1.35 Inter,sans-serif;color:#26304a}.cc .gr .bb{color:#1f4e96}.cc .gr .rr{color:#b3282d}
</style>''')
tog = re.search(r'<div class="nav-right">.*?</div></div>', MOD, re.S).group(0)
if OLD:
    nav = re.search(r'<nav class="sn.*?</nav>', OLD, re.S).group(0)
    nav = nav.replace('<div class="nav-right"></div>', tog)
else:  # nouvelle page : barre construite à partir de META['fil'] = (nom du pays, titre court)
    pays_nom, court = META['fil']
    nom_civ = {'anglais': 'Civilisation anglophone', 'espagnol': 'Civilisation hispanophone', 'allemand': 'Civilisation germanophone'}[LANGUE]
    nav = '''<nav class="sn sn-cours sn-%s">
  <a class="sn-logo" href="../../../../index.html">ECG Prépa</a>
  <div class="sn-fil" aria-label="Fil d'Ariane">
    <a href="../../../../index.html">Accueil</a><i>/</i>
    <a href="../../../index.html">2e année</a><i>/</i>
    <a href="../../index.html">Langues</a><i>/</i>
    <a href="../index.html">%s</a><i>/</i>
    <a href="index.html">%s</a><i>/</i>
    <b>%s</b>
  </div>
  %s
</nav>''' % (LANGUE, nom_civ, pays_nom, court, tog)
script = re.search(r'<div id="fc-note".*?</script>\n</body>', MOD, re.S).group(0)
script = re.sub(r"var titres = \{[^}]*\};", "var titres = { fr: '%s', %s: '%s' };" % (META['titre'][0].replace("'", "\\'"), L2, META['titre'][1].replace("'", "\\'")), script)
og = '\n'.join(re.findall(r'<meta (?:property="og:|name="twitter:)[^>]*>', OLD))
og = re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*"', lambda m: m.group(1) + H.escape(META['og']) + '"', og)
canon = (re.search(r'<link rel="canonical"[^>]*>', OLD).group(0) if OLD else
         '<link rel="canonical" href="https://ecg-prepa.fr/deuxieme_annee/langues/%s/%s/%s.html">' % (LANGUE, META.get('dossier', 'etats-unis'), META['fichier']))
desc = META['desc']
page = '''<!DOCTYPE html>
<html lang="fr">
<head>
<script src="../../../../auth.js"></script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>%s</title>
<meta name="partage-photo" content="%s" data-pays="%s" data-accent="%s">
<meta name="description" content="%s">
%s
<link rel="stylesheet" href="../../../../fonts/fonts.css">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
%s
%s
<link rel="stylesheet" href="../../../../barre-section.css">
</head>
<body>
%s
<main class="cc">
<div id="v-fr" class="ver" lang="fr">
%s
</div>
<div id="v-%s" class="ver" lang="%s" hidden>
%s
</div>
</main>
%s
</html>
''' % (META['titre'][0], META['photo'], META['pays'], META['accent'], H.escape(desc), canon, head_style, og, nav, fr, L2, L2, en, script)
open(R + META['fichier'] + '.html', 'w').write(page)
print('ok', len(page))
