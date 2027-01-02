#!/usr/bin/env python3
"""Contrôle d'une page « <langue> au quotidien » (anglais, espagnol…) avant sa mise en ligne.

    python3 outils/quotidien-controle.py premiere_annee/langues/<langue>/quotidien/jour-AAAA-MM-JJ.html

Une ligne ✅/❌ par règle (voir CLAUDE.md, « Les langues au quotidien »). Code de sortie 1 s'il
reste un ❌ : corriger la page (ou l'index, les listes) et relancer jusqu'à ce que tout soit ✅.
Ouvre la page dans Chromium (auth.js remplacé par un script vide), à 1280 et 390 px.
"""
import functools, http.server, json, os, re, sys, threading
from pathlib import Path

from playwright.sync_api import sync_playwright

RACINE = Path(__file__).resolve().parent.parent
resultats = []


# Les liens de l'étape « Relier » du bristol, dans l'ordre de LIENS (quotidien-2.js)
LIENS = ['ajoute', 'consequence', 'oppose', 'cause', 'exemple', 'insiste']


def regle(ok, texte, detail=''):
    resultats.append(ok)
    print(('✅ ' if ok else '❌ ') + texte + ('' if ok or not detail else ' → ' + detail))


def navigateur(p):
    try:
        return p.chromium.launch()
    except Exception:
        return p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH', '/opt/pw-browsers/chromium'))


def serveur():
    class Silencieux(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    gestion = functools.partial(Silencieux, directory=str(RACINE))
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), gestion)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    page = Path(sys.argv[1]).resolve()
    rel = page.relative_to(RACINE).as_posix()
    dossier = page.parent
    langue_dir = dossier.parent                      # premiere_annee/langues/<langue>
    langue = langue_dir.name
    html = page.read_text(encoding='utf-8')
    date = re.search(r'jour-(\d{4}-\d{2}-\d{2})\.html$', page.name)
    date = date.group(1) if date else ''

    s = serveur()
    url = 'http://127.0.0.1:%d/%s' % (s.server_address[1], rel)
    with sync_playwright() as p:
        nav = navigateur(p)
        J = None
        for largeur in (1280, 390):
            pg = nav.new_page(viewport={'width': largeur, 'height': 900})
            erreurs = []
            pg.on('pageerror', lambda e: erreurs.append(str(e)))
            pg.on('console', lambda m: erreurs.append(m.text) if m.type == 'error' else None)
            pg.route('**/auth.js', lambda r: r.fulfill(body='', content_type='application/javascript'))
            pg.goto(url)
            pg.wait_for_timeout(600)
            if largeur == 1280:
                J = pg.evaluate('window.JOUR')
                regle(not erreurs, 'Aucune erreur JavaScript', '; '.join(erreurs[:3]))
                if J.get('modele') != 3:
                    sel = "'.q2-lire .q2-m'" if J.get('modele') == 2 else "'.texte .g'"
                    cle = 'p' if J.get('modele') == 2 else 'g'
                    reperes = pg.evaluate("[...new Set([...document.querySelectorAll(%s)].map(g => +g.dataset.%s))]" % (sel, cle))
                    attendus = list(range(1, len(J['grammaire']) + 1))
                    regle(sorted(reperes) == attendus, 'Un repère [n|…] dans le texte pour chaque carte de grammaire',
                          'repères %s, cartes %s' % (sorted(reperes), attendus))
            largeur_page = pg.evaluate('document.documentElement.scrollWidth')
            if J.get('modele') == 3:
                # Le bristol : tout le parcours, comme un élève
                soucis = []
                clic = lambda sel: pg.click(sel, timeout=3000)
                def large():
                    return pg.evaluate('document.documentElement.scrollWidth')
                try:
                    # Lire à voix haute, au chrono, puis ce qu'on a retenu
                    if J.get('lecture'):
                        largeur_page = max(largeur_page, large())
                        clic('[data-lec=partir]')
                        for x in J['lecture']['retenu']:
                            largeur_page = max(largeur_page, large())
                            clic('[data-lec=suivant]')
                            clic('[data-lec=r%d]' % x[1])
                            largeur_page = max(largeur_page, large())
                            if pg.locator('.br-choix .faux').count():
                                soucis.append('« retenu » : la bonne phrase est refusée')
                            clic('[data-lec=apres-r]')
                        if pg.locator('.br-barres .oui').count() != len(J['texte']['paragraphes']):
                            soucis.append('le bilan de la lecture ne s\'affiche pas')
                        largeur_page = max(largeur_page, large())
                        clic('[data-a=suite]')
                    for i, qs in enumerate(J['decortiquer']):
                        for q in qs:
                            if pg.locator('.br-cro button').count() != len(q['choix']):
                                soucis.append('passage « %s » introuvable au §%d' % (q['passage'], i + 1))
                            clic('.br-cro button[data-k="%d"]' % q['bon'])
                            largeur_page = max(largeur_page, large())
                            clic('[data-a=suite]')
                        idee = J['resume']['idees'][i]
                        if not idee.get('lien'):
                            clic('.br-choix button:has-text("%s")' % idee['role'])
                            if pg.locator('.br-corrige .non, .br-corrige .presque').count():
                                soucis.append('rôle du §%d' % (i + 1))
                            clic('[data-a=suite]')
                        else:
                            # Une seule question : le lien attendu, puis le connecteur de la fiche corrigée
                            clic('[data-c="l-%d"][data-k="%d"]' % (i, LIENS.index(idee['lien'][0])))
                            largeur_page = max(largeur_page, large())
                            clic('.br-con button:not(:disabled):has(b:text-is("%s"))' % idee['liaison'])
                        # le début posé par la page (connecteur, et sa virgule s'il en prend une), puis l'exemple
                        pg.fill('#br-t', (pg.input_value('#br-t') if idee['liaison'] else '') + idee['garde'])
                        clic('[data-a=verifier]')
                        rates = pg.locator('.br-encre .non').all_inner_texts()
                        if rates:
                            soucis.append('exemple du §%d refusé : %s' % (i + 1, ' '.join(rates)))
                        largeur_page = max(largeur_page, large())
                        clic('[data-a=verifier]')
                    for n, x in enumerate(J['commentaire']['tri']):
                        clic('[data-c=d%d][data-k="%d"]' % (n, 1 if x[1] == 'debat' else 0))
                    clic('[data-a=suite]')
                    if len(J['commentaire']['pistes']) > 1:
                        clic('[data-piste="0"]')
                        clic('[data-a=suite]')
                    for n, x in enumerate(J['commentaire']['pistes'][0]['cotes']):
                        pg.fill('#br-c%d' % n, x[1])
                    clic('[data-a=cotes]')
                    clic('[data-c=b][data-k="1"]')
                    clic('[data-a=suite]')
                    for x in J['commentaire']['pistes']:
                        pg.fill('#br-q', x['question'])
                        if not pg.locator('.br-encre li').count():
                            clic('[data-a=question]')
                        if pg.locator('.br-encre .non').count():
                            soucis.append('problématique refusée : ' + x['question'])
                    clic('[data-a=question]')
                    if not pg.is_visible('.br-fiche.corrigee') or pg.locator('.br-fiche .br-encre .non').count():
                        soucis.append('la fiche corrigée manque, ou les exemples y sont annotés en rouge')
                    if not pg.is_visible('[data-a=recommencer]'):
                        soucis.append('la fiche terminée ne s\'affiche pas')
                    largeur_page = max(largeur_page, large())
                except Exception as e:
                    soucis.append(str(e).split('\n')[0])
                regle(not soucis, 'Le parcours se fait du début à la fiche terminée, à %d px' % largeur, ' ; '.join(soucis))
                regle(not erreurs, 'Aucune erreur JavaScript pendant le parcours à %d px' % largeur, '; '.join(erreurs[:3]))
            regle(largeur_page <= largeur, 'Pas de défilement horizontal à %d px' % largeur, '%d px' % largeur_page)
            pg.close()
        nav.close()
    s.shutdown()

    # Contenu
    g = J.get('grammaire') or [q for p_ in J['decortiquer'] for q in p_]
    if J.get('modele') != 3:
        regle(5 <= len(g) <= 6, '5 ou 6 cartes de grammaire', str(len(g)))
    if J.get('modele') == 3:
        nbp, V, C = len(J['texte']['paragraphes']), J['resume'], J['commentaire']
        roles = ['Un fait', 'Une cause', 'Des conséquences', 'Des mesures', 'Un exemple', 'Un enjeu', 'Une thèse']
        prises = {}
        for autre in page.parent.glob('jour-*.html'):
            m = re.search(r'^\s*teinte: (\d+)', autre.read_text(encoding='utf-8'), re.M)
            if m and autre.name != page.name:
                prises[autre.name] = int(m.group(1))
        t = J.get('teinte')
        proches = [k for k, v in prises.items() if t is not None and min(abs(v - t) % 360, 360 - abs(v - t) % 360) < 12]
        regle(t is not None and 0 <= t < 360 and not proches, 'Une couleur propre au texte (`teinte`, à 12 degrés au moins des autres)', ', '.join(proches) or str(t))
        regle(len(J['decortiquer']) == nbp and all(1 <= len(x) <= 2 for x in J['decortiquer']), 'Décortiquer : une ou deux questions par paragraphe')
        incomplets = [q.get('passage', '?') for q in g if not (2 <= len(q.get('choix') or []) <= 4
                      and all(len(x) in (3, 4) and all(x[:3]) for x in q['choix'])
                      and q['choix'][q.get('bon', 0)][0] == q.get('passage') and len({x[0] for x in q['choix']}) == len(q['choix']) and 0 <= q.get('bon', -1) < len(q['choix']) and q.get('lecon'))]
        regle(not incomplets, 'Chaque question a 2 à 4 formes au choix [forme, nom, pourquoi], la bonne étant celle du texte, et sa leçon', ', '.join(incomplets))
        regle([x['par'] for x in V['idees']] == list(range(1, nbp + 1))
              and all(x.get('garde') and len(x.get('cles') or []) == 2 for x in V['idees'])
              and V['idees'][0].get('role') in roles and V['idees'][0].get('pourquoi')
              and all(k in roles and k != V['idees'][0]['role'] for k in V['idees'][0].get('presque') or {}),
              'Résumé : une idée par paragraphe (deux idées clés, exemple), et le rôle du 1er avec son pourquoi')
        ls = [x.get('liaison') for x in V['idees'][1:]]
        regle(all(ls) and len(set(ls)) == len(ls), 'Résumé : un connecteur à partir du 2e paragraphe, jamais deux fois le même', str(ls))
        regle(all((x.get('lien') or [''])[0] in LIENS and len(x['lien']) > 1 and x['lien'][1] for x in V['idees'][1:]),
              'Relier : `lien` (' + ', '.join(LIENS) + ') et son explication à partir du 2e paragraphe')
        seg = [x for b in V['modele'] for x in b]
        nm = len(' '.join(x[0] + ' ' + x[1] for x in seg).split())
        regle(215 <= nm <= 255, 'Résumé possible de 220 à 250 mots (2 minutes à l\'oral)', '%d mots' % nm)
        regle({x[2] for x in seg} == set(range(1, nbp + 1)), 'Résumé possible : chaque paragraphe du texte est repris')
        rapporte = re.search(r'\b(the (journalist|author|article|text)|el (autor|artículo|periodista|texto)|der (Autor|Artikel|Text|Journalist))\b', ' '.join(x[1] for x in seg), re.I)
        regle(not rapporte, 'Résumé possible : on affirme directement, sans « the journalist explains »', rapporte.group(0) if rapporte else '')
        regle(3 <= len(C['tri']) <= 5 and {x[1] for x in C['tri']} == {'fait', 'debat'} and all(len(x) == 3 for x in C['tri']),
              'Commentaire : 3 à 5 phrases à trier, des faits et des phrases qui se discutent')
        regle(all(len(x.get('cotes') or []) == 2 for x in C['pistes']), 'Commentaire : deux réponses opposées par piste')
        regle(1 <= len(C['pistes']) <= 2 and all(x.get('note') and x.get('question', '').endswith('?') and x.get('pourquoi') for x in C['pistes']),
              'Commentaire : une ou deux pistes, chacune avec sa question')
        regle(len(C['pieges']) == 3 and all(len(x) == 3 for x in C['pieges']), 'Commentaire : les trois pièges')
    elif (langue == 'anglais' and date >= '2026-11-23') or J.get('modele') == 2:
        # Format complet de la grammaire (refonte du 23 novembre 2026 ; jour 30 = modèle)
        def complet(c):
            d = c.get('declic') or {}
            return (bool(c.get('regle')) and 2 <= len(c.get('blocs') or []) <= 5 and bool(d.get('fr')) and bool(d.get('en'))
                    and len(c.get('etapes') or []) == 3 and 2 <= len(c.get('cas') or []) <= 4
                    and len(c.get('pieges') or []) >= 2 and all(len(p) == 3 for p in c['pieges']) and bool(c.get('retenir')))
        incomplets = [c.get('titre', '?') for c in g if not complet(c)]
        regle(not incomplets, 'Grammaire au format complet (regle, blocs, declic, 3 etapes, cas, 2 pieges, retenir)',
              ', '.join(incomplets))
    if J.get('modele') == 2:
        # Nouvelle page du jour (quotidien-2.js, décembre 2026 ; jour 1 d'anglais = modèle)
        sans = [c.get('titre', '?') for c in g
                if not (c.get('court') and c.get('memo') and (c.get('schema') or {}).get('type'))]
        regle(not sans, 'Chaque point a « court », « memo » et un schéma (note de la marge et schéma du point)', ', '.join(sans))
        sans = ['%s %d' % (n, i + 1) for n in ('version', 'theme') for i, x in enumerate(J[n])
                if not (2 <= len(x.get('passages') or []) <= 3
                        and all(pa.get('src') and pa.get('trad') and pa.get('type') and pa.get('pourquoi') for pa in x['passages']))]
        regle(not sans, 'Traduction : 2 ou 3 passages expliqués par phrase (src, trad, type, pourquoi)', ', '.join(sans))
        # Le thème ne doit pas ressembler à la version (sinon il est trop simple)
        vides = set(('the a an of to in on and or for with by at from it its is are was were has have had be been this that their his her they he she as not but will would can could which who '
                     'el la los las un una unos unas del al de que y en por con para se su sus lo le les es son fue era más '
                     'der die das den dem des ein eine einen einem einer und in im zu zur zum mit von vor nach auf für sich er sie es ist war wurde hat hatte').split())
        def mots(t):
            return {m for m in re.findall(r"[^\W\d_]+", t.lower().replace('’', "'")) if m not in vides and len(m) > 2}
        def ngrammes(t, n=3):
            l = re.findall(r"[^\W\d_]+", t.lower().replace('’', "'"))
            return {' '.join(l[i:i + n]) for i in range(len(l) - n + 1)}
        proches = []
        for i, th in enumerate(J['theme']):
            for j, v in enumerate(J['version']):
                a_, b_ = mots(th['en']), mots(v['en'])
                commun = len(a_ & b_) / max(1, min(len(a_), len(b_)))
                if commun > 0.4 or ngrammes(th['en']) & ngrammes(v['en']):
                    proches.append('thème %d ≈ version %d' % (i + 1, j + 1))
        regle(not proches, 'Le thème ne ressemble pas à la version (ni mêmes mots, ni mêmes tournures)', ', '.join(proches))
    if J.get('modele') != 3:
        regle(4 <= len(J.get('aussi', [])) <= 8, '4 à 8 points dans « Et aussi »', str(len(J.get('aussi', []))))
    ess, th = J['vocabulaire']['essentiels'], J['vocabulaire']['theme']['mots']
    regle(8 <= len(ess) <= 12 and len(ess) % 2 == 0, '8 à 12 essentiels, nombre pair', str(len(ess)))
    regle(4 <= len(th) <= 8 and len(th) % 2 == 0, '4 à 8 mots du thème, nombre pair', str(len(th)))
    regle(all(m.get('ex') for m in ess + th), 'Chaque mot a un exemple')
    if J.get('modele') != 3:
        regle(len(J['version']) == 3 and len(J['theme']) == 3, 'Version et thème : 3 phrases chacun',
              '%d / %d' % (len(J['version']), len(J['theme'])))
        regle(4 <= len(J['bilan']) <= 5, 'Bilan de 4 ou 5 phrases', str(len(J['bilan'])))
    regle('comprehension' not in J, 'Pas de questions de compréhension')
    regle(('/' + rel + '"') in html and ('-' + date + '.jpg') in html,
          'Balises canonical et og:image propres à cette page (retirer celles copiées de la veille)')
    regle(J.get('date') == date, 'La date des données correspond au nom du fichier', '%s / %s' % (J.get('date'), date))
    mots = len(re.sub(r'\[\d+\||\{([^|{}]*)\|[^{}]*\}|[\[\]]', lambda m: m.group(1) or ' ',
                      ' '.join(J['texte']['paragraphes'])).split())
    if J.get('modele') == 3:
        # Texte de colle : 450 à 600 mots (le premier, du 25 décembre 2026, en a gardé 314)
        regle((450 if date > '2026-12-25' else 300) <= mots <= 620, 'Texte de 450 à 600 mots', '%d mots' % mots)
        # Lire à voix haute : les mots à savoir dire et les phrases à reconnaître
        le = J.get('lecture') or {}
        brut = re.sub(r'\{([^|{}]*)\|[^{}]*\}', r'\1', ' '.join(J['texte']['paragraphes']))
        dire, ret = le.get('dire', []), le.get('retenu', [])
        perdus = [m[0] for m in dire if not re.search(r'(?<!\w)%s(?!\w)' % re.escape(m[0]), brut)]
        regle(len(dire) == 6 and all(len(m) == 2 and all(m) for m in dire) and not perdus,
              'lecture.dire : 6 mots [mot, sens], écrits comme dans le texte', ', '.join(perdus) or '%d mots' % len(dire))
        regle(len(ret) == len(J['texte']['paragraphes']) and all(len(x[0]) == 3 and x[1] in (0, 1, 2) and max(map(len, x[0])) <= 75 for x in ret),
              'lecture.retenu : par paragraphe, 3 phrases de 75 signes au plus et le rang de la bonne')
        regle(len({x[1] for x in ret}) == 3, 'lecture.retenu : la bonne phrase change de place')
    else:
        regle(230 <= mots <= 370, 'Texte de 250 à 350 mots environ', '%d mots' % mots)

    # Pas de tiret cadratin dans la rédaction (titres exceptés)
    def textes(o, cle=''):
        if isinstance(o, str):
            return [] if cle in ('titre', 'libelle', 'cat') else [o]
        if isinstance(o, dict):
            return [t for k, v in o.items() for t in textes(v, k)]
        return [t for v in o for t in textes(v, cle)] if isinstance(o, list) else []
    tirets = [t for t in textes(J) if '—' in t]
    regle(not tirets, 'Aucun tiret cadratin « — » dans le texte',
          'remplacer par une virgule, un deux-points ou des parenthèses : '
          + ' | '.join(t[:60] for t in tirets[:3]))

    # Renvois vers les leçons : l'ancre doit exister
    absents = []
    for c in g:
        for l in c.get('liens') or [{'lecon': c.get('lecon'), 'ancre': c.get('ancre')}]:
            absents += [(l['lecon'], l.get('ancre'))]
    for a in J.get('aussi', []):
        absents += [(a.get('lecon'), a.get('ancre'))]
    for x in J.get('version', []) + J.get('theme', []):
        for pa in x.get('passages') or []:
            l = pa.get('lien') or {}
            if l.get('lecon'):
                absents += [(l['lecon'], l.get('ancre'))]
            if l.get('point'):
                assert 1 <= l['point'] <= len(g), 'passage qui renvoie au point %s' % l['point']
    manquants = []
    for n, ancre in absents:
        f = langue_dir / ('lecon%s.html' % n)
        if not f.exists() or (ancre and ('id="%s"' % ancre) not in f.read_text(encoding='utf-8')):
            manquants.append('leçon %s #%s' % (n, ancre))
    regle(not manquants, 'Chaque renvoi pointe vers une section qui existe', ', '.join(manquants))

    # Listes et données
    index = (dossier / 'index.html').read_text(encoding='utf-8')
    une = re.search(r'<a class="une[^"]*" href="([^"]+)"', index)
    regle(bool(une) and une.group(1) == page.name, 'Carte « Le texte du jour » de l\'index sur ce jour',
          une.group(1) if une else 'carte introuvable')
    if 'QUOTIDIEN_JOURS' in index:
        premiere = re.search(r"QUOTIDIEN_JOURS = \[\s*\{ date: '([^']+)', numero: (\d+)", index)
        regle(bool(premiere) and premiere.group(1) == date and int(premiere.group(2)) == J.get('numero'),
              'Ce jour en tête de QUOTIDIEN_JOURS (index), avec le bon numéro', premiere.group(0) if premiere else 'liste vide')
        if J.get('modele') == 3:
            regle(bool(re.search(r"date: '%s'[^\n]*colle: true" % date, index)), 'QUOTIDIEN_JOURS : « colle: true » sur ce texte')
        regle(('data-date="%s"' % date) in index, 'La carte « Le texte du jour » porte data-date="%s"' % date)
    else:
        premiere = re.search(r'<a class="jour-card[^"]*" href="([^"]+)" data-date="([^"]+)"', index)
        regle(bool(premiere) and premiere.group(1) == page.name and premiere.group(2) == date,
              'Ce jour en tête de la grille « Tous les jours »', premiere.group(0) if premiere else 'grille vide')
    accueil = (langue_dir / 'index.html').read_text(encoding='utf-8')
    regle(('quotidien/' + page.name) in accueil, 'Carte « Le texte du jour » de la page %s à jour' % langue)
    flash = RACINE / 'flashcards/donnees/catalogue.js'
    regle(flash.exists() and ('"date": "%s"' % date) in flash.read_text(encoding='utf-8'),
          'Flashcards régénérées (python3 outils/flashcards.py)')
    regle('og:image' in html and 'rel="canonical"' in html, 'Balises og: et canonical (images-partage.py, referencement.py)')

    print()
    if all(resultats):
        print('Tout est bon : la page peut être mise en ligne.')
    else:
        print('%d règle(s) à corriger.' % resultats.count(False))
        sys.exit(1)


if __name__ == '__main__':
    main()
