#!/usr/bin/env python3
"""Fiches express de civilisation (maquette validée, décembre 2026).

Une fiche = un module de contenu dans `outils/civi-express/fiches/<nom>.py` qui définit `FICHE`
(métadonnées, images) et `TEXTE = {'fr': {...}, 'en': {...}}` (le texte dans chaque langue).
Ce script écrit :
  - la planche de la toile Design (une langue) : `fiche.py <nom> --toile <fr|en> <sortie.dc.html> [--blobs blobs.json]`
  - la page du site (les deux langues, interrupteur FR / EN) : `fiche.py <nom> --site`
Le balisage reprend exactement celui des fiches déjà en ligne (« 25 ans après le 11-Septembre »).
"""
import importlib.util
import json
import os
import re
import sys
from html import escape

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))

ENC, ROUGE, BLEU, VERT = '#14213d', '#b3282d', '#1f4e96', '#1f6b4a'
CARTE = 'margin:24px 48px 0;background:#fff;border:1px solid #e4e0d6;border-radius:20px;padding:28px 30px;box-shadow:0 1px 0 #e4e0d6'
FLECHE = ('cursor:pointer;position:absolute;{c}:16px;top:50%;margin-top:-24px;width:48px;height:48px;border-radius:99px;background:#fff;'
          'display:flex;align-items:center;justify-content:center;font-size:22px;box-shadow:0 2px 10px rgba(0,0,0,.3)')

LIB = {
    'fr': {'idees': '5 idées à retenir', 'idees_s': 'une par une, chacune avec sa date repère', 'idees_c': 'chacune expliquée, les exemples en rouge', 'idees_x': 'survole un exemple en rouge pour le comprendre', 'phrase_copie': 'Une phrase pour ta copie', 'debat': 'Le débat', 'debat_s': 'les arguments des deux camps, chacun avec son exemple', 'commun': 'Ce qui les rapproche', 'dissert': 'Un sujet, pas à pas', 'dissert_s': 'de la problématique à l’introduction', 'sujet': 'Le sujet', 'pb': 'La problématique', 'plan': 'Le plan', 'utiliser': 'À utiliser', 'intro': 'L’introduction, prête à écrire', 'partie': 'Partie', 'idee': 'Idée {n} sur 5',
           'chiffres': '4 chiffres', 'chiffres_s': 'ce que mesure chaque nombre', 'dates': '5 dates',
           'mots': '10 mots pour ta copie', 'mots_s': '＋ ajoute un mot à tes flashcards', 'plus': 'Pour aller plus loin',
           'plus_k': 'Actualité du sujet', 'sources': 'Sources', 'lire': 'Lire l’article →', 'photo': 'Photo',
           'maj': 'Mise à jour le', 'lire5': 'à lire en 5 minutes'},
    'en': {'idees': '5 ideas to remember', 'idees_s': 'one by one, each with its key date', 'idees_c': 'each one explained, examples in red', 'idees_x': 'hover over an example in red to understand it', 'phrase_copie': 'A sentence for your essay', 'debat': 'The debate', 'debat_s': 'both sides’ arguments, each with an example', 'commun': 'Where they agree', 'dissert': 'An essay, step by step', 'dissert_s': 'from the question to the introduction', 'sujet': 'The question', 'pb': 'The issue', 'plan': 'The outline', 'utiliser': 'Use', 'intro': 'The introduction, ready to write', 'partie': 'Part', 'idee': 'Idea {n} of 5',
           'chiffres': '4 figures', 'chiffres_s': 'what each number measures', 'dates': '5 dates',
           'mots': '10 words for your essay', 'mots_s': '＋ adds a word to your flashcards', 'plus': 'To go further',
           'plus_k': 'Actualité du sujet', 'sources': 'Sources', 'lire': 'Read the article →', 'photo': 'Photo',
           'maj': 'Updated', 'lire5': '5-minute read'},
}


def charger(nom):
    chemin = os.path.join(ICI, 'fiches', nom + '.py')
    spec = importlib.util.spec_from_file_location('fiche_' + nom, chemin)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def nbsp(t, l):
    """Espaces insécables du français (avant : ; ! ? % » et après «), hors balises."""
    if l != 'fr':
        return t
    morceaux = re.split(r'(<[^>]+>)', t)
    for i, m in enumerate(morceaux):
        if not m.startswith('<'):
            m = re.sub(r' ([:;!?%»])', '\u00a0\\1', m)
            m = m.replace('« ', '«\u00a0')
            m = re.sub(r'(\d) (\d{3})', '\\1\u202f\\2', m)
            morceaux[i] = m
    return ''.join(morceaux)


class Rendu:
    def __init__(self, F, T, l, img, police, pref):
        self.F, self.T, self.l, self.img, self.police, self.p = F, T, l, img, police, pref
        self.L = LIB[l]

    def n(self, t):
        return nbsp(t, self.l)

    def i(self, cle):
        return self.img(cle)

    # 1. Héros
    def heros(self):
        T, F, L = self.T, self.F, self.L
        h = F['heros']
        return (f'<div style="padding-top:40px"><div style="margin:0 48px;display:grid;grid-template-columns:minmax(0,1fr) 380px;gap:56px;align-items:stretch">\n'
                f'<div style="display:flex;flex-direction:column;justify-content:space-between;gap:28px;padding:4px 0">\n'
                f'<div><div style="display:flex;justify-content:space-between;font:700 12px {self.police};letter-spacing:.14em;text-transform:uppercase;color:{ROUGE}">'
                f'<span>{T["ligne"]}</span><span style="font-weight:500;letter-spacing:0;text-transform:none;color:#5b6372;font-size:13px">{L["maj"]} {T["maj"]}</span></div>'
                f'<h1 style="font:700 {T.get("h1_taille", 68)}px/1.02 Fraunces,serif;margin-top:14px">{self.n(T["titre_h1"])}</h1>\n'
                f'<p style="font-size:17px;line-height:1.62;color:#2c3550;margin-top:20px">{self.n(T["intro"])}</p></div>\n'
                f'<div style="border-top:1.5px solid {ENC};padding-top:20px"><div style="font:600 33px/1.22 Fraunces,serif">{self.n(T["citation"])}</div>'
                f'<div style="font-size:13px;color:#5b6372;margin-top:12px">{self.n(T["citation_src"])}</div></div></div>\n'
                f'<div style="position:relative;border-radius:22px;overflow:hidden;min-height:480px"><img src="{self.i(h["img"])}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{h["cadre"]}" alt="{escape(T["heros_alt"])}">\n'
                f'<div style="position:absolute;left:0;right:0;bottom:0;padding:60px 18px 14px;background:linear-gradient(transparent,rgba(10,14,28,.85));color:#fff;font-size:12.5px;line-height:1.4">{self.n(T["heros_legende"])}<br>'
                f'<span style="color:#cdd3e0;font-size:11.5px">{self.n(T["heros_credit"])}</span></div></div></div></div>\n')

    # 2. Les 5 idées
    # Exemples expliqués (maquette R1, décembre 2026) : chaque <b class="exm"> du cours qui a son entrée dans `expl`
    # devient survolable ; son explication (visuel propre à l'exemple, récit, phrase en anglais) recouvre la photo.
    def visuel(self, blocs):
        C = 'border:1px solid rgba(255,255,255,.18);border-radius:12px;background:rgba(255,255,255,.06)'
        out = ''
        for b in blocs:
            t = b[0]
            if t == 'chiffres':
                out += (f'<span style="display:grid;grid-template-columns:repeat({len(b[1])},1fr);gap:10px;margin-top:14px">'
                        + ''.join(f'<span style="display:block;{C};padding:11px 8px;text-align:center"><span style="display:block;font:700 27px/1 Fraunces,serif;color:{"#ffb3b5" if r else "#fff"};white-space:nowrap">{self.n(v)}</span>'
                                  f'<span style="display:block;font-size:12.5px;line-height:1.35;color:#cdd3e0;margin-top:6px">{self.n(l)}</span></span>' for v, l, r in b[1])
                        + '</span>')
            elif t == 'liste':
                out += f'<span style="display:block;margin-top:14px;{C};padding:11px 16px"><span style="display:block;font:700 11px Inter,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#9db4de">{self.n(b[1])}</span>'
                for i, x in enumerate(b[2]):
                    on = i == b[3]
                    out += (f'<span style="display:flex;gap:10px;align-items:baseline;margin-top:6px;font-size:14.5px;color:{"#fff" if on else "#cdd3e0"};font-weight:{700 if on else 400}">'
                            f'<span style="font:700 13px Inter,sans-serif;color:{"#ffb3b5" if on else "#9db4de"}">{i + 1}</span>{self.n(x)}</span>')
                out += '</span>'
            elif t == 'frise':
                out += '<span style="display:block;margin-top:14px;margin-left:5px;border-left:2px solid rgba(255,255,255,.3);padding-left:16px">'
                for d, x, r in b[1]:
                    c = '#ffb3b5' if r else '#9db4de'
                    out += (f'<span style="display:block;position:relative;margin-top:8px"><span style="position:absolute;left:-22px;top:5px;width:10px;height:10px;border-radius:99px;background:{c}"></span>'
                            f'<span style="display:block;font:700 12px Inter,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:{c}">{self.n(d)}</span>'
                            f'<span style="display:block;font-size:14px;line-height:1.45;color:#e3e7f0">{self.n(x)}</span></span>')
                out += '</span>'
            elif t == 'duo':
                col = lambda h, x, c: (f'<span style="display:block;{C};padding:11px 14px"><span style="display:block;font:700 11px Inter,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:{c}">{self.n(h)}</span>'
                                       f'<span style="display:block;font-size:14px;line-height:1.45;color:#e3e7f0;margin-top:5px">{self.n(x)}</span></span>')
                out += f'<span style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px">{col(*b[1], "#9db4de")}{col(*b[2], "#ffb3b5")}</span>'
            elif t == 'echange':
                pays = lambda x: f'<span style="display:block;{C};padding:13px 6px;text-align:center;font:700 15px Fraunces,serif;color:#fff">{self.n(x)}</span>'
                fl = lambda x, f: f'<span style="display:block;text-align:center;font-size:13px;line-height:1.35;color:#e3e7f0"><span style="display:block;font:700 20px/1 Inter,sans-serif;color:#ffb3b5">{f}</span>{self.n(x)}</span>'
                out += (f'<span style="display:grid;grid-template-columns:1fr 1.3fr 1fr;gap:10px;align-items:center;margin-top:14px">{pays(b[1])}'
                        f'<span style="display:grid;gap:10px">{fl(b[3], "→")}{fl(b[4], "←")}</span>{pays(b[2])}</span>')
        return out

    def panneau(self, e, cle):
        return (f'<div class="pan {cle}" style="position:absolute;inset:0;background:#0e162a;display:flex;flex-direction:column;justify-content:center;padding:26px 30px">'
                f'<span style="display:block;font:700 11px {self.police};letter-spacing:.12em;text-transform:uppercase;color:#ffb3b5">{self.n(e["quand"])}</span>'
                f'<span style="display:block;font:700 23px/1.18 Fraunces,serif;color:#fff;margin-top:5px">{self.n(e["titre"])}</span>'
                + self.visuel(e['visuel'])
                + f'<span style="display:block;font-size:14.5px;line-height:1.6;color:#e3e7f0;margin-top:14px">{self.n(e["recit"])}</span>'
                f'<span style="display:block;margin-top:14px;background:rgba(255,255,255,.08);border-radius:12px;padding:11px 14px">'
                f'<span style="display:block;font:700 10.5px {self.police};letter-spacing:.14em;text-transform:uppercase;color:#ffb3b5">{self.L["phrase_copie"]}</span>'
                f'<span lang="en" style="display:block;font:500 14px/1.5 {self.police};color:#fff;margin-top:4px">{e["en"]}</span></span></div>')

    def panneau_pers(self, e, cle):
        img = (f'<img src="{self.i(e["img"])}" alt="" style="width:76px;height:76px;border-radius:99px;object-fit:cover;object-position:{e.get("cadre", "50% 30%")};border:3px solid #7fa3dc;flex:none">'
               if e.get('img') else '')
        return (f'<div class="pan {cle}" style="position:absolute;inset:0;background:#0e162a;display:flex;flex-direction:column;justify-content:center;padding:26px 30px">'
                f'<span style="display:flex;align-items:center;gap:16px">{img}<span>'
                f'<span style="display:block;font:700 11px {self.police};letter-spacing:.12em;text-transform:uppercase;color:#9db4de">{self.n(e["role"])}</span>'
                f'<span style="display:block;font:700 25px/1.15 Fraunces,serif;color:#fff;margin-top:4px">{self.n(e["nom"])}</span></span></span>'
                + self.visuel(e.get('visuel', []))
                + f'<span style="display:block;font-size:14.5px;line-height:1.6;color:#e3e7f0;margin-top:14px">{self.n(e["recit"])}</span>'
                f'<span style="display:block;margin-top:14px;background:rgba(255,255,255,.08);border-radius:12px;padding:11px 14px">'
                f'<span style="display:block;font:700 10.5px {self.police};letter-spacing:.14em;text-transform:uppercase;color:#9db4de">{self.L["phrase_copie"]}</span>'
                f'<span lang="en" style="display:block;font:500 14px/1.5 {self.police};color:#fff;margin-top:4px">{e["en"]}</span></span></div>')

    def idees(self):
        p, L = self.p, self.L
        cours = 'cours' in self.T['idees'][0]
        expl = cours and any('expl' in ti for ti in self.T['idees'])
        H = (self.T.get('hauteur_idees') or self.F.get('hauteur_idees', 580)) if cours else 452
        out = (f'<div style="position:relative;{CARTE}"><div style="display:flex;justify-content:space-between;align-items:baseline"><h2 style="font-size:24px">{L["idees"]}</h2>'
               f'<span style="font-size:13px;color:#5b6372">{(L["idees_x"] if expl else L["idees_c"]) if cours else L["idees_s"]}</span></div>')
        out += ''.join(f'<input type="radio" name="{p}" id="{p}{k}" style="position:fixed;top:0;left:0;opacity:0;pointer-events:none"{" checked" if k == 0 else ""}>' for k in range(5))
        out += '<div class="st" style="margin:18px 0 0;border-radius:22px;overflow:hidden;border:1px solid #e4e0d6;display:flex">'
        for k, (fi, ti) in enumerate(zip(self.F['idees'], self.T['idees'])):
            src = self.i(fi['img'])
            if cours:
                ex = ti.get('expl', [])
                cpt = [0]
                def marque(mo, k=k, ex=ex):
                    j = cpt[0]; cpt[0] += 1
                    if j >= len(ex):
                        return mo.group(0)
                    return f'<span class="ex {p}x{k}{j}" tabindex="0">{mo.group(0)}<i class="ex-i">i</i></span>'
                paras = [re.sub(r'<b class="exm">.*?</b>', marque, par) for par in ti['cours']]
                pers = self.T.get('personnes', {})
                cles = list(pers)
                vus = []
                def marque_p(mo, k=k):
                    c = mo.group(1)
                    if c not in pers:
                        return mo.group(2)
                    if c not in vus:
                        vus.append(c)
                    return f'<span class="ps {p}y{k}{cles.index(c)}" tabindex="0"><b class="prs">{mo.group(2)}</b><i class="ps-i">i</i></span>'
                paras = [re.sub(r'<b class="prs" data-p="(\w+)">(.*?)</b>', marque_p, par) for par in paras]
                pans = ''.join(self.panneau(e, f'{p}p{k}{j}') for j, e in enumerate(ex))
                pans += ''.join(self.panneau_pers(pers[c], f'{p}q{k}{cles.index(c)}') for c in vus)
                out += (f'<div class="sl s{k}" style="grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);min-height:{H}px">\n'
                        f'<div style="position:relative;background:{ENC};min-height:{H}px"><img src="{src}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{fi.get("cadre", "50% 50%")}" alt="{escape(re.sub("<[^>]+>", "", ti["legende"]))}">\n'
                        f'<div style="position:absolute;left:0;right:0;bottom:0;padding:50px 24px 18px;background:linear-gradient(transparent,rgba(10,14,28,.85));color:#fff;font-size:13px">{self.n(ti["legende"])} '
                        f'<span style="color:#cdd3e0;font-size:11.5px">{self.n(ti["credit"])}</span></div>\n'
                        f'<label class="fl" for="{p}{(k - 1) % 5}" style="{FLECHE.format(c="left")}">←</label><label class="fl" for="{p}{(k + 1) % 5}" style="{FLECHE.format(c="right")}">→</label>{pans}</div>\n'
                        f'<div style="position:relative;overflow:hidden;padding:28px 34px;background:#fff;min-height:{H}px">\n'
                        f'<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:14px"><div style="font:700 11.5px {self.police};letter-spacing:.12em;text-transform:uppercase;color:{ROUGE}">{L["idee"].format(n=k + 1)}</div>'
                        f'<b style="font:700 46px/.85 Fraunces,serif;color:{ENC}">{ti["annee"]}</b></div>\n'
                        f'<div style="margin-top:6px;text-align:right;font:600 11.5px/1.4 {self.police};letter-spacing:.1em;text-transform:uppercase;color:{ROUGE}">{self.n(ti["repere"])}</div>\n'
                        f'<div style="border-top:1.5px solid {ENC};margin-top:12px"></div>\n'
                        f'<h2 style="font:700 26px/1.15 Fraunces,serif;margin:14px 0 0">{self.n(ti["titre"])}</h2>\n'
                        + ''.join(f'<p style="font-size:16px;line-height:1.62;color:#2c3550;margin:{12 if j == 0 else 10}px 0 0">{self.n(par)}</p>' for j, par in enumerate(paras))
                        + '\n</div></div>')
                continue
            out += (f'<div class="sl s{k}" style="grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);height:452px">\n'
                    f'<div style="position:relative;background:{ENC};height:452px"><img src="{src}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{fi.get("cadre", "50% 50%")}" alt="{escape(re.sub("<[^>]+>", "", ti["legende"]))}">\n'
                    f'<div style="position:absolute;left:0;right:0;bottom:0;padding:50px 24px 18px;background:linear-gradient(transparent,rgba(10,14,28,.85));color:#fff;font-size:13px">{self.n(ti["legende"])} '
                    f'<span style="color:#cdd3e0;font-size:11.5px">{self.n(ti["credit"])}</span></div>\n'
                    f'<label for="{p}{(k - 1) % 5}" style="{FLECHE.format(c="left")}">←</label><label for="{p}{(k + 1) % 5}" style="{FLECHE.format(c="right")}">→</label></div>\n'
                    f'<div style="position:relative;overflow:hidden;padding:28px 34px;background:#fff;height:452px;display:flex;flex-direction:column;justify-content:space-between;gap:16px">\n'
                    f'<div style="position:relative"><div style="display:flex;justify-content:space-between;align-items:flex-start;gap:14px"><div style="font:700 11.5px {self.police};letter-spacing:.12em;text-transform:uppercase;color:{ROUGE}">{L["idee"].format(n=k + 1)}</div>'
                    f'<b style="font:700 54px/.85 Fraunces,serif;color:{ENC}">{ti["annee"]}</b></div>\n'
                    f'<div style="margin-top:6px;text-align:right;font:600 11.5px/1.4 {self.police};letter-spacing:.1em;text-transform:uppercase;color:{ROUGE}">{self.n(ti["repere"])}</div>\n'
                    f'<div style="border-top:1.5px solid {ENC};margin-top:14px"></div>\n'
                    f'<h2 style="font:700 28px/1.15 Fraunces,serif;margin:14px 0 0">{self.n(ti["titre"])}</h2>\n'
                    f'<p style="font-size:17.5px;line-height:1.62;color:#2c3550;margin:12px 0 0">{self.n(ti["texte"])}</p></div>\n</div></div>')
        out += '</div><div class="th" style="display:flex;gap:12px;margin:16px 0 0">'
        for k, fi in enumerate(self.F['idees']):
            out += (f'<label for="{p}{k}" style="cursor:pointer;flex:1;opacity:.6;border-radius:12px;overflow:hidden;position:relative;height:84px;display:block">'
                    f'<img src="{self.i(fi["img"])}" style="width:100%;height:100%;object-fit:cover;object-position:{fi.get("cadre", "50% 50%")}" alt="">'
                    f'<b style="position:absolute;left:8px;top:6px;background:#0b0b0c;color:#fff;border-radius:99px;font:700 13px {self.police};padding:2px 9px">{k + 1}</b></label>')
        return out + '</div></div>\n'

    # Le débat : deux camps, des arguments appuyés sur les exemples de la fiche
    def debat(self):
        D = self.T.get('debat')
        if not D:
            return ''
        L = self.L
        def camp(c, coul, fond):
            out = (f'<div style="background:{fond};border-radius:16px;padding:20px 22px">'
                   f'<div style="font:700 11.5px {self.police};letter-spacing:.12em;text-transform:uppercase;color:{coul}">{self.n(c["qui"])}</div>'
                   f'<div style="font:700 22px/1.2 Fraunces,serif;margin-top:6px">{self.n(c["titre"])}</div>')
            for i, (th, ex) in enumerate(c['args']):
                out += (f'<div style="display:grid;grid-template-columns:28px minmax(0,1fr);gap:10px;margin-top:14px;padding-top:14px;border-top:1px solid rgba(20,33,61,.1)">'
                        f'<b style="font:700 20px/1 Fraunces,serif;color:{coul}">{i + 1}</b>'
                        f'<div><div style="font-weight:700;font-size:16px;line-height:1.4">{self.n(th)}</div>'
                        f'<div style="font-size:15px;line-height:1.55;color:#2c3550;margin-top:3px">{self.n(ex)}</div></div></div>')
            return out + '</div>'
        return (f'<div style="{CARTE}"><div style="display:flex;justify-content:space-between;align-items:baseline"><h2 style="font-size:24px">{L["debat"]}</h2>'
                f'<span style="font-size:13px;color:#5b6372">{L["debat_s"]}</span></div>'
                f'<div style="font:600 30px/1.2 Fraunces,serif;margin-top:14px">{self.n(D["question"])}</div>'
                f'<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin-top:18px">'
                + camp(D['a'], ROUGE, '#fbf1f1') + camp(D['b'], VERT, '#eef6f1') + '</div>'
                f'<div style="margin-top:18px;border-left:4px solid {BLEU};background:#f1f4fa;border-radius:0 12px 12px 0;padding:14px 18px">'
                f'<div style="font:700 11.5px {self.police};letter-spacing:.12em;text-transform:uppercase;color:{BLEU}">{L["commun"]}</div>'
                f'<div style="font-size:16px;line-height:1.55;margin-top:4px">{self.n(D["commun"])}</div></div></div>\n')

    # Un sujet, pas à pas : sujet, problématique, plan relié à la fiche, introduction rédigée
    def dissert(self):
        S = self.T.get('dissert')
        if not S:
            return ''
        L = self.L
        plan = ''
        for i, pt in enumerate(S['plan']):
            plan += (f'<div style="background:#fafaf7;border:1px solid #e4e0d6;border-radius:16px;padding:18px 20px;display:flex;flex-direction:column">'
                     f'<div style="font:700 11.5px {self.police};letter-spacing:.12em;text-transform:uppercase;color:{ROUGE}">{L["partie"]} {"I" * (i + 1) if i < 3 else i + 1}</div>'
                     f'<div lang="en" style="font:700 19px/1.25 Fraunces,serif;margin-top:6px">{pt["titre"]}</div>'
                     f'<div style="font-size:15px;line-height:1.55;color:#2c3550;margin-top:8px">{self.n(pt["texte"])}</div>'
                     f'<div style="margin-top:auto;padding-top:12px;font:700 10.5px {self.police};letter-spacing:.12em;text-transform:uppercase;color:#5b6372">{L["utiliser"]}</div>'
                     f'<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:6px">'
                     + ''.join(f'<span style="background:#fff;border:1px solid #d6d1c3;border-radius:99px;padding:4px 10px;font-size:13px;color:{ENC}">{self.n(x)}</span>' for x in pt['outils'])
                     + '</div></div>')
        intro = ''.join(f'<div style="display:grid;grid-template-columns:150px minmax(0,1fr);gap:18px;padding:14px 0;border-top:1px solid #e4e0d6">'
                        f'<div style="font:700 11.5px {self.police};letter-spacing:.12em;text-transform:uppercase;color:{BLEU};padding-top:3px">{self.n(t)}</div>'
                        f'<p lang="en" style="font:400 17px/1.65 Fraunces,serif;color:{ENC}">{x}</p></div>' for t, x in S['intro'])
        return (f'<div style="{CARTE}"><div style="display:flex;justify-content:space-between;align-items:baseline"><h2 style="font-size:24px">{L["dissert"]}</h2>'
                f'<span style="font-size:13px;color:#5b6372">{L["dissert_s"]}</span></div>'
                f'<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:28px;margin-top:16px;align-items:start">'
                f'<div><div style="font:700 11.5px {self.police};letter-spacing:.12em;text-transform:uppercase;color:{ROUGE}">{L["sujet"]}</div>'
                f'<div lang="en" style="font:700 32px/1.15 Fraunces,serif;margin-top:6px">{S["sujet"]}</div>'
                f'<div style="font-size:14px;color:#5b6372;margin-top:6px">{self.n(S["sujet_fr"])}</div></div>'
                f'<div style="background:#f1f4fa;border-radius:14px;padding:16px 20px"><div style="font:700 11.5px {self.police};letter-spacing:.12em;text-transform:uppercase;color:{BLEU}">{L["pb"]}</div>'
                f'<div style="font:600 19px/1.4 Fraunces,serif;margin-top:6px">{self.n(S["pb"])}</div>'
                f'<div style="font-size:14.5px;line-height:1.55;color:#2c3550;margin-top:8px">{self.n(S["pb_pourquoi"])}</div></div></div>'
                f'<div style="font:700 11.5px {self.police};letter-spacing:.12em;text-transform:uppercase;color:{ENC};margin-top:24px">{L["plan"]}</div>'
                f'<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:10px">{plan}</div>'
                f'<div style="font:700 11.5px {self.police};letter-spacing:.12em;text-transform:uppercase;color:{ENC};margin-top:24px">{L["intro"]}</div>'
                f'<div style="margin-top:10px;border-bottom:1px solid #e4e0d6">{intro}</div></div>\n')

    # 3. Les 4 chiffres
    def chiffres(self):
        L = self.L
        out = (f'<div style="{CARTE}"><div style="display:flex;justify-content:space-between;align-items:baseline"><h2 style="font-size:24px">{L["chiffres"]}</h2>'
               f'<span style="font-size:13px;color:#5b6372">{L["chiffres_s"]}</span></div><div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:16px">')
        for k, c in enumerate(self.T['chiffres']):
            vmax = max(b[2] for b in c['barres']) or 1
            barres = ''
            for lib, txt, v, coul in c['barres']:
                w = round(74 * v / vmax, 1)
                fond = {'r': ROUGE, 'e': ENC, 'c': '#9fb3dc'}[coul]
                barres += (f'<div style="display:grid;grid-template-columns:150px minmax(0,1fr);gap:12px;align-items:center;margin-top:10px"><span style="font:600 12.5px/1.25 {self.police};color:#4a5570">{self.n(lib)}</span>'
                           f'<div style="position:relative;height:22px;background:#eef1f8;border-radius:7px"><i style="position:absolute;left:0;top:0;bottom:0;width:{w:g}%;background:{fond};border-radius:7px"></i>'
                           f'<b style="position:absolute;left:calc({w:g}% + 10px);top:50%;transform:translateY(-50%);font:700 15px Fraunces,serif;white-space:nowrap;color:{ENC}">{self.n(txt)}</b></div></div>')
            out += (f'<div style="background:#fafaf7;border:1px solid #e4e0d6;border-radius:16px;padding:24px 26px 22px;display:flex;flex-direction:column;gap:12px">'
                    f'<div style="display:flex;align-items:baseline;justify-content:space-between;gap:12px"><div style="font:700 11.5px {self.police};letter-spacing:.12em;text-transform:uppercase;color:{ROUGE}">{self.n(c["etiquette"])}</div>'
                    f'<span style="font:700 12px {self.police};color:#9aa1b2;white-space:nowrap">{k + 1} / 4</span></div>'
                    f'<b style="font:700 {c.get("taille", 54)}px/1 Fraunces,serif">{self.n(c["grand"])}</b><div>{barres}</div>'
                    f'<p style="font-size:15px;line-height:1.55;color:#2c3550">{self.n(c["texte"])}</p></div>')
        return out + '</div></div>\n'

    # 4. Les 5 dates
    def dates(self):
        T = self.T
        out = (f'<div style="{CARTE}"><div style="display:flex;justify-content:space-between;align-items:baseline"><h2 style="font-size:24px">{self.L["dates"]}</h2>'
               f'<span style="font-size:13px;color:#5b6372">{self.n(T["dates_s"])}</span></div><div style="margin-top:20px">')
        for d in T['dates']:
            coul, pale = (VERT, '#e6f2ec') if d['sens'] == 'v' else (ROUGE, '#fbe9ea')
            out += (f'<div style="display:grid;grid-template-columns:150px 34px minmax(0,1fr);gap:0 18px"><div style="text-align:right;padding-top:2px"><b style="font:700 28px/1.1 Fraunces,serif">{self.n(d["date"])}</b></div>'
                    f'<div style="position:relative"><i style="position:absolute;left:50%;top:0;bottom:-1px;width:3px;margin-left:-1.5px;background:#d9d3c4"></i>'
                    f'<i style="position:absolute;left:50%;top:8px;width:20px;height:20px;margin-left:-10px;border-radius:99px;background:{coul};border:4px solid #fff;box-shadow:0 0 0 2px {coul}"></i></div>'
                    f'<div style="padding-bottom:24px"><span style="display:inline-flex;font:700 11px {self.police};letter-spacing:.08em;text-transform:uppercase;padding:5px 10px;border-radius:99px;background:{pale};color:{coul}">{self.n(T["sens"][d["sens"]])}</span>'
                    f'<div style="font:700 20px/1.25 Fraunces,serif;margin-top:8px">{self.n(d["titre"])}</div>'
                    f'<p style="font-size:15px;line-height:1.58;color:#2c3550;margin-top:6px;max-width:700px">{self.n(d["texte"])}</p></div></div>')
        return out + '</div></div>\n'

    # 5. Les 10 mots
    def mots(self):
        out = (f'<div style="{CARTE}"><div style="display:flex;justify-content:space-between;align-items:baseline"><h2 style="font-size:24px">{self.L["mots"]}</h2>'
               f'<span style="font-size:13px;color:#5b6372">{self.L["mots_s"]}</span></div><div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 36px;margin-top:16px;font-size:14.5px">')
        for en, fr in self.F['mots']:
            out += (f'<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr) 24px;gap:14px;align-items:center;border-bottom:1px solid #eee9de;padding-bottom:7px">'
                    f'<b>{en}</b><span class="fr">{nbsp(fr, "fr")}</span><label class="fcw"><input type="checkbox" data-en="{escape(en)}" data-fr="{escape(fr)}">'
                    f'<span class="fa" title="Ajouter à mes flashcards">＋</span><span class="fd" title="Dans mes flashcards">✓</span></label></div>')
        return out + '</div></div>\n'

    # 6. Pour aller plus loin
    def plus(self):
        T, F, L = self.T, self.F, self.L
        a = F['article']
        out = (f'<div style="margin:24px 48px 0;background:#fff;border:1px solid #e4e0d6;border-radius:20px;padding:28px 30px">\n'
               f'<div style="display:flex;justify-content:space-between;align-items:baseline"><h2 style="font-size:24px">{L["plus"]}</h2>'
               f'<span style="font:600 12px {self.police};letter-spacing:.1em;text-transform:uppercase;color:{ROUGE}">{L["plus_k"]}</span></div>\n'
               f'<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:32px;margin-top:18px;align-items:stretch">\n'
               f'<a href="{a["url"]}" style="display:flex;flex-direction:column;text-decoration:none;color:inherit;border:1px solid #e4e0d6;border-radius:14px;overflow:hidden;background:#fbfaf6">'
               f'<img src="{self.i(a["img"])}" loading="lazy" style="width:100%;height:210px;flex:none;object-fit:cover;display:block" alt="{escape(a["alt"])}">'
               f'<div style="padding:16px 18px 18px;flex:1;display:flex;flex-direction:column"><div style="display:flex;gap:8px;align-items:center">'
               f'<span style="padding:3px 9px;border-radius:99px;background:{BLEU};color:#fff;font:600 11px {self.police}">Sur ECG Prépa</span><span style="font-size:12px;color:#5b6372">{a["meta"]}</span></div>'
               f'<div style="font:700 18px/1.25 Fraunces,serif;margin-top:10px">{nbsp(a["titre"], "fr")}</div>'
               f'<div style="font-size:13.5px;line-height:1.5;color:#3d4556;margin-top:8px">{self.n(T["article_resume"])}</div>'
               f'<div style="margin-top:auto;padding-top:14px;font-size:14px;font-weight:600;color:{BLEU}">{L["lire"]}</div></div></a>\n'
               f'<div><div style="font:700 11.5px {self.police};letter-spacing:.12em;text-transform:uppercase;color:#5b6372;margin-bottom:2px">{L["sources"]}</div>'
               f'<ul style="display:flex;flex-direction:column;gap:0;margin:0;padding:0;list-style:none">')
        for k, (s, ts) in enumerate(zip(F['sources'], T['sources'])):
            liens = ''.join(f'<a href="{u}" target="_blank" rel="noopener" style="font-size:13px;font-weight:600;color:{BLEU};text-decoration:none;border-bottom:1px solid #b9c8e6">{lib} ↗</a>'
                            for u, lib in s['liens'])
            out += (f'<li style="padding:14px 0;border-top:1px solid #eee9de"><div style="display:flex;gap:8px;align-items:center"><b style="font-size:13px;color:{ROUGE if k == 0 else ENC}">{self.n(ts["date"])}</b>'
                    f'<span style="padding:3px 10px;border-radius:99px;background:{s["fond"]};font:700 11px {self.police};color:{s["coul"]}">{s["org"]}</span></div>'
                    f'<div style="font-size:14.5px;line-height:1.5;margin-top:5px">{self.n(ts["texte"])}</div>'
                    f'<div style="display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:8px">{liens}</div></li>')
        return out + '</ul></div>\n</div></div>\n'

    def corps(self):
        return self.heros() + self.idees() + self.chiffres() + self.dates() + self.debat() + self.mots() + self.dissert() + self.plus()


def css_commun(prefixes, surligne):
    c = ('.f *{box-sizing:border-box}\n.f h1,.f h2{font-family:Fraunces,serif;margin:0}\n.f .fr{color:#5b6372;font-weight:400}\n'
         '.f ol,.f ul{margin:0;padding:0;list-style:none}.f p{margin:0}')
    for p in prefixes:
        c += ''.join(f'#{p}{k}:checked~.st .s{k}{{display:grid}}#{p}{k}:checked~.th label[for={p}{k}]{{outline:3px solid {BLEU};opacity:1}}' for k in range(5))
        c += '\n'
    c += ('.sl{display:none;width:100%}.fcw{position:relative;display:block}.fcw input{position:absolute;opacity:0;pointer-events:none}'
          '.fcw .fa,.fcw .fd{display:inline-flex;align-items:center;justify-content:center;width:24px;height:24px;border-radius:99px;cursor:pointer;font:600 15px/1 Inter,sans-serif;box-sizing:border-box}'
          '.fcw .fa{border:1px solid #d6d1c3;color:#9aa0ae;background:#fff}.fcw .fd{display:none;background:#e3f1e8;border:1px solid #bcdcc7;color:#1f6b4a;font-size:13px}'
          '.fcw input:checked~.fa{display:none}.fcw input:checked~.fd{display:inline-flex}.fcw:hover .fa{border-color:#1f4e96;color:#1f4e96;background:#e6edf9}'
          f'.f strong{{font-weight:700;color:#14213d;background:linear-gradient(transparent 50%,{surligne} 50%)}}'
          '.f .exm{color:#b3282d;font-weight:700}\n')
    # exemples expliqués : survol (ou toucher) d'un exemple = son panneau sur la photo
    c += ('.f .ex{cursor:pointer;outline:none}.f .ex .exm{border-bottom:1.5px dotted #b3282d;transition:background .15s}'
          '.f .ex:hover .exm,.f .ex:focus .exm{background:#fbe9ea;border-bottom-style:solid}'
          '.f .ex-i{display:inline-flex;align-items:center;justify-content:center;width:15px;height:15px;border-radius:99px;background:#b3282d;color:#fff;font:700 10px/1 Inter,sans-serif;font-style:normal;margin-left:3px;vertical-align:2px}'
          '.f .pan{opacity:0;visibility:hidden;transition:opacity .2s;z-index:3}.f .pan b{color:#fff}.f .fl{transition:opacity .2s}'
          '.sl:has(.ex:hover,.ex:focus) .fl{opacity:0;pointer-events:none}')
    c += ('.f .prs{color:#1f4e96;font-weight:700;border-bottom:1.5px dotted #1f4e96;transition:background .15s}.f .ps{cursor:pointer;outline:none;white-space:nowrap}'
          '.f .ps:hover .prs,.f .ps:focus .prs{background:#e6edf9;border-bottom-style:solid}'
          '.f .ps-i{display:inline-flex;align-items:center;justify-content:center;width:15px;height:15px;border-radius:99px;background:#1f4e96;color:#fff;font:700 10px/1 Inter,sans-serif;font-style:normal;margin-left:3px;vertical-align:2px}'
          '.sl:has(.ps:hover,.ps:focus) .fl{opacity:0;pointer-events:none}')
    for p in prefixes:
        c += ''.join(f'.sl:has(.{p}x{k}{j}:hover,.{p}x{k}{j}:focus) .{p}p{k}{j}{{opacity:1;visibility:visible}}' for k in range(5) for j in range(5))
        c += ''.join(f'.sl:has(.{p}y{k}{j}:hover,.{p}y{k}{j}:focus) .{p}q{k}{j}{{opacity:1;visibility:visible}}' for k in range(5) for j in range(8))
    return c + '\n'


def toile(m, l, sortie, blobs):
    F, T = m.FICHE, m.TEXTE[l]
    img = lambda cle: blobs[cle]
    r = Rendu(F, T, l, img, 'Inter,sans-serif', 'a')
    lang = '<span style="padding:6px 14px;border-radius:99px;{}">{}</span>'
    actif, inactif = 'background:#fff;color:#0b0b0c', 'border:1px solid #4a5163;color:#cdd3e0'
    bascule = (lang.format(actif if l == 'en' else inactif, 'EN') + lang.format(actif if l == 'fr' else inactif, 'FR'))
    corps = r.corps()
    html = f'''<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<title>Fiche express : {re.sub('<[^>]+>', ' ', T['titre_h1']).replace('  ', ' ')}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&amp;family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
{css_commun(['a'], F['surligne'])}</style>
</helmet>
<div class="f" style="width:1200px;background:#f6f4ef;color:#14213d;font-family:Inter,sans-serif;padding:0 0 48px">
  <div style="display:flex;justify-content:space-between;align-items:center;padding:18px 48px;background:#0b0b0c;color:#fff">
    <div style="font:700 20px Fraunces,serif">ECG Prépa <span style="font:500 13px Inter,sans-serif;color:#9db4de;margin-left:14px">Anglais · Civi express</span></div>
    <div style="display:flex;gap:6px;font-size:13px;font-weight:600">{bascule}</div>
  </div>
{corps}</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1200,"height":{F.get("hauteur_toile", 3800)}}}}}'>
class Component extends DCLogic {{ renderVals(){{ return {{}}; }} }}
</script>
</body>
</html>
'''
    open(sortie, 'w', encoding='utf-8').write(html)
    print('écrit', sortie)


def site(m):
    """Page du site : les deux langues (anglais caché, français à l'arrivée), interrupteur FR / EN, flashcards."""
    F, S = m.FICHE, m.FICHE['site']
    police = "'Inter Tight','DM Sans',sans-serif"
    img = lambda cle: F['images'][cle]
    corps = {l: Rendu(F, m.TEXTE[l], l, img, police, 'a' if l == 'en' else 'b').corps() for l in ('en', 'fr')}
    chemin = f"{S['dossier']}/{F['slug']}.html"
    g = open(os.path.join(ICI, 'gabarit-fiche.html'), encoding='utf-8').read()
    rempl = {'CSS_FICHE': css_commun(['a', 'b'], F['surligne']).rstrip('\n'), 'TITRE_FR': S['titre_fr'], 'TITRE_EN': S['titre_en'],
             'DESCRIPTION': escape(S['description']), 'CHEMIN': chemin, 'PAYS_HREF': 'index.html', 'PAYS': S['pays'],
             'FIL': S['fil'], 'CORPS_EN': corps['en'], 'CORPS_FR': corps['fr']}
    for k, v in rempl.items():
        g = g.replace('{{' + k + '}}', v)
    assert '{{' not in g, re.findall(r'\{\{\w+\}\}', g)
    sortie = os.path.join(RACINE, chemin)
    open(sortie, 'w', encoding='utf-8').write(g)
    print('écrit', os.path.relpath(sortie, RACINE))


def main():
    a = sys.argv[1:]
    m = charger(a[0])
    if a[1] == '--toile':
        blobs = json.load(open(a[a.index('--blobs') + 1])) if '--blobs' in a else {k: v for k, v in m.FICHE['images'].items()}
        toile(m, a[2], a[3], blobs)
    elif a[1] == '--site':
        site(m)


if __name__ == '__main__':
    main()
