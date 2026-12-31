"""Outils pour les fiches nées de la fusion de plusieurs anciennes fiches (listes resserrées du 24 décembre 2026).

Un chapitre neuf reprend des sous-parties et des cartes de côté des chapitres d'origine : `ch('a', 2, 0)` désigne le
chapitre 2 du module a ; `sub` une de ses sous-parties, `side` une de ses cartes.
"""


def sub(module, chapitre, rang):
    return module.CHAPS[chapitre]['subs'][rang]


def plus(sp, fr, es):
    """La même sous-partie avec une phrase de plus (pour l'équilibre avec la colonne de côté)."""
    titre, txt = sp
    return (titre, [txt[0] + ' ' + fr, txt[1] + ' ' + es])


def titre(sp, t):
    """La même sous-partie avec un autre titre, couple (fr, langue étudiée)."""
    return (t, sp[1])


def change(sp, fr=None, es=None, en=None):
    """La même sous-partie avec une retouche : fr et es (ou en) sont des couples (ancien, nouveau)."""
    es = es or en
    titre, txt = sp
    a, b = txt
    if fr:
        assert fr[0] in a, fr
        a = a.replace(*fr)
    if es:
        assert es[0] in b, es
        b = b.replace(*es)
    return (titre, [a, b])


def side(module, chapitre, rang):
    return module.CHAPS[chapitre]['side'][rang]


def chap(titre, subs, sides, ret):
    return dict(t=titre, subs=list(subs), side=list(sides), ret=ret)


def mots(*paires):
    """mots((module, [rangs]), ...) : les mots choisis, sans doublon."""
    out, vus = [], set()
    for module, rangs in paires:
        for r in rangs:
            m = module.MOTS[r]
            if m[0] not in vus:
                vus.add(m[0])
                out.append(m)
    assert len(out) == 10, out
    return out
