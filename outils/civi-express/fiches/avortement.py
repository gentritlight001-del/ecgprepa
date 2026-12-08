"""Fiche express États-Unis n° 29 : l'avortement (décembre 2026).

Faite à la demande du propriétaire (« fiche 29 »), le 8 décembre 2026, et mise en ligne directement comme les fiches 03 à 28.
Périmètre : Roe, un droit né des juges et jamais inscrit dans une loi ; les deux camps (pro-life, pro-choice) ; l'amendement Hyde
et l'argent ; les référendums depuis le Kansas ; la pilule abortive et la téléconsultation. Ne reprend pas l'arrêt Dobbs comme
date repère (idée de la fiche 08, fédéralisme ; il n'apparaît ici que dans la citation d'ouverture et en passant), ni la Moral
Majority et la droite religieuse (fiche 16), ni les droits des femmes au travail (fiche 24).

Faits vérifiés le 8 décembre 2026 (recherche web, pages lues) :
- Samuel Alito, opinion de la Cour, Dobbs v. Jackson Women's Health Organization, 24 juin 2022 : « It is time to heed the
  Constitution and return the issue of abortion to the people's elected representatives » (texte de la Cour, National
  Constitution Center).
- Roe v. Wade, 22 janvier 1973, 7 voix contre 2, droit fondé sur la vie privée ; Planned Parenthood v. Casey, 29 juin 1992,
  critère de la « charge excessive » (undue burden).
- Amendement Hyde : adopté le 30 septembre 1976, quand le Congrès passe outre le veto de Ford sur la loi de finances ; renouvelé
  chaque année depuis.
- Kansas, 2 août 2022 : 58,97 % de « non » à l'amendement qui retirait le droit à l'avortement de la Constitution (Ballotpedia).
- 5 novembre 2024 : 7 référendums sur 10 en faveur du droit à l'avortement ; en Floride, 57 % mais il fallait 60 %.
- Missouri, 3 novembre 2026 : l'amendement 3, qui voulait abroger celui de 2024, rejeté par environ 55 % des voix (The Beacon,
  KMBC).
- KFF, tracker mis à jour le 16 octobre 2026 (page lue) : 13 États interdisent l'avortement, 6 le limitent entre 6 et 12 semaines.
- Society of Family Planning, #WeCount, 10 juin 2026 (page et communiqué lus) : 1,13 million d'avortements en 2025 ; moyenne
  mensuelle de 85 780 en 2023 et 93 900 en 2025 ; téléconsultation 29 % en décembre 2025 ; 54 % des téléconsultations sous lois
  bouclier ; 97 à 100 % des avortements par téléconsultation dans les États à interdiction totale.
- Pew Research Center, 12 mars 2026 (page lue) : 60 % pour un avortement légal dans tous ou la plupart des cas ; démocrates 84 %,
  républicains 36 % ; écart de 24 points en 2007, 48 aujourd'hui.
- Cour suprême, 14 mai 2026 (Louisiana v. FDA) : suspend la décision de la cour d'appel du 5e circuit qui imposait de délivrer la
  mifépristone en personne ; la téléconsultation et l'envoi par courrier continuent pendant la procédure (CNN, Guttmacher).
- One Big Beautiful Bill Act, signé le 4 juillet 2025 : Planned Parenthood privé des remboursements de Medicaid pendant un an ;
  20 cliniques fermées selon un rapport démocrate et NPR (près de 30 selon Planned Parenthood).
- Texas SB 8, en vigueur le 1er septembre 2021 : interdiction vers six semaines, appliquée par des poursuites de simples citoyens ;
  la Cour suprême refuse de la suspendre.
De mémoire (non revérifié en ligne) : la première Marche pour la vie, le 22 janvier 1974 ; l'autorisation de la mifépristone par
la FDA le 28 septembre 2000 ; l'avortement légal jusqu'à la viabilité en Californie ; le rassemblement de New York du
26 février 2011 lié au vote de la Chambre pour retirer ses fonds fédéraux au Planned Parenthood ; la photo de McCorvey prise en
avril 1989 (date de la page Commons).
Photos (Wikimedia Commons) : manifestation « Bans Off Our Bodies » à New York, 14 mai 2022 (Rhododendrites, CC BY-SA 4.0) ;
Norma McCorvey et Gloria Allred devant la Cour suprême, 1989 (Lorie Shaull, CC BY-SA 2.0) ; rassemblement de la Marche pour la
vie, Washington, 19 janvier 2018 (Elvert Barnes, CC BY-SA 2.0) ; rassemblement pour le Planned Parenthood, New York, 26 février
2011 (Charlotte Cooper, CC BY 2.0) ; rassemblement « Bans Off Our Bodies » à Viera (Floride), 14 mai 2022 (Cyndy Sims Parr,
CC BY-SA 2.0) ; kit générique de pilules abortives, 3 juillet 2025 (Plancpills, CC BY-SA 4.0).
"""

FICHE = {
    'slug': 'l-avortement',
    'surligne': 'rgba(214,90,160,.2)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Avortement',
             'titre_fr': 'L’avortement · Civilisation anglophone',
             'titre_en': 'Abortion · Civilisation anglophone',
             'description': ('Fiche express sur l’avortement aux États-Unis : l’arrêt Roe, pro-life et pro-choice, '
                             'l’amendement Hyde, les référendums depuis le Kansas, la pilule abortive et la téléconsultation. '
                             'En anglais, avec une version française.')},
    'heros': {'img': 'heros', 'cadre': '42% 50%'},
    'idees': [
        {'img': 'roe', 'cadre': '35% 50%'},
        {'img': 'marche', 'cadre': '50% 60%'},
        {'img': 'planning', 'cadre': '55% 50%'},
        {'img': 'viera', 'cadre': '50% 50%'},
        {'img': 'pilule', 'cadre': '50% 55%'},
    ],
    'images': {
        'heros': 'images/avort-heros.webp',
        'roe': 'images/avort-roe.webp',
        'marche': 'images/avort-marche.webp',
        'planning': 'images/avort-planning.webp',
        'viera': 'images/avort-viera.webp',
        'pilule': 'images/avort-pilule.webp',
        'article': '../../../../actualites/en/images/1abortion-usa-2026.webp',
    },
    'mots': [
        ('pro-life', 'opposé à l’avortement (« pour la vie »)'),
        ('pro-choice', 'pour le droit de choisir, favorable à l’avortement'),
        ('reproductive rights', 'les droits reproductifs'),
        ('an abortion ban', 'une interdiction de l’avortement'),
        ('fetal viability', 'la viabilité du fœtus'),
        ('to terminate a pregnancy', 'interrompre une grossesse'),
        ('a ballot measure', 'une question soumise au vote des électeurs'),
        ('the abortion pill', 'la pilule abortive'),
        ('telehealth', 'la téléconsultation'),
        ('a shield law', 'une loi bouclier, qui protège les médecins'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/en/articles/abortion-usa-2026.html',
        'img': 'article',
        'alt': ('Des manifestantes lèvent des pancartes pour le droit à l’avortement devant une grande banderole « Legal '
                'abortion on demand », dans une rue bordée de palmiers et de tours'),
        'meta': 'États-Unis · avril 2026',
        'titre': 'La question de l’avortement aux États-Unis : de Roe v. Wade à l’ère post-Dobbs',
    },
    'sources': [
        {'org': 'KFF', 'fond': '#e3f1f0', 'coul': '#0f6b66',
         'liens': [('https://www.kff.org/womens-health-policy/exceptions-in-state-abortion-bans-and-early-gestational-limits/',
                    'KFF : Exceptions to state abortion bans')]},
        {'org': 'Society of Family Planning', 'fond': '#fbe6f0', 'coul': '#a3245e',
         'liens': [('https://societyfp.org/research/wecount/wecount-december-2025-data/',
                    'Society of Family Planning : #WeCount report, 2025')]},
        {'org': 'Pew Research Center', 'fond': '#e6eef9', 'coul': '#1f4e96',
         'liens': [('https://www.pewresearch.org/politics/2026/03/12/majority-of-americans-continue-to-say-abortion-should-be-legal-in-all-or-most-cases/',
                    'Pew : most Americans still back legal abortion')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 29 · à lire en 5 minutes',
        'maj': '8 décembre 2026',
        'titre_h1': 'L’avortement',
        'h1_taille': 68,
        'intro': ('L’avortement, ou interruption volontaire de grossesse, est l’une des questions qui divisent le plus les '
                  'Américains. Depuis 2022, il n’existe plus de règle nationale : chaque État fixe la sienne, si bien qu’une '
                  'femme peut avorter en <strong>Californie</strong> jusqu’à la viabilité du fœtus, mais presque jamais au '
                  '<strong>Texas</strong>. Le sujet touche à la fois au <strong>droit</strong>, à la religion, à la santé et aux '
                  'élections, et il revient à chaque campagne. Il pose une question de fond : <strong>qui doit '
                  'décider</strong>, les juges, les élus, les électeurs ou chaque femme ?'),
        'citation': ('« Il est temps d’écouter la Constitution et de rendre la question de l’avortement aux représentants élus '
                     'du <span style="white-space:nowrap">peuple. »</span>'),
        'citation_src': ('Samuel Alito, juge à la Cour suprême, arrêt Dobbs v. Jackson Women’s Health Organization, 24 juin '
                         '2022 (traduit)'),
        'heros_alt': ('Une foule de manifestantes brandit des pancartes roses et bleues pour le droit à l’avortement, devant '
                      'des immeubles'),
        'heros_legende': ('New York, 14 mai 2022 : manifestation « Bans Off Our Bodies » (« Pas touche à nos corps »), après la '
                          'fuite du projet d’arrêt qui allait annuler Roe. Sur une pancarte : « L’avortement est un soin ».'),
        'heros_credit': 'Photo : Rhododendrites, CC BY-SA 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1973', 'repere': '22 janv. · L’arrêt Roe contre Wade',
             'titre': 'Pendant cinquante ans, l’avortement a été un droit créé par les juges, jamais inscrit dans une loi.',
             'texte': ('La Cour suprême fonde ce droit sur le <strong>respect de la vie privée</strong>, jusqu’à ce que le '
                       'fœtus soit viable. Le Congrès ne l’a jamais transformé en loi : il a suffi d’une <strong>nouvelle '
                       'majorité</strong> de juges pour l’effacer.'),
             'legende': ('Washington, 1989 : Norma McCorvey, la « Jane Roe » de l’arrêt de 1973 (à gauche), et son avocate '
                         'Gloria Allred sur les marches de la Cour suprême, avec un panneau « Gardez l’avortement légal ».'),
             'credit': 'Photo : Lorie Shaull, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '1974', 'repere': '22 janv. · La première Marche pour la vie',
             'titre': 'Le débat oppose deux valeurs que chaque camp juge absolues : la vie du fœtus et la liberté de la femme.',
             'texte': ('Pour les « <strong>pro-life</strong> », souvent croyants, le fœtus est une personne dès la conception. '
                       'Pour les « <strong>pro-choice</strong> », chaque femme décide seule de son corps. Entre deux visions '
                       '<strong>morales</strong>, le compromis est presque impossible.'),
             'legende': ('Washington, 19 janvier 2018 : de jeunes manifestants en sweats rouges, assis sur le Mall pendant le '
                         'rassemblement de la 45e Marche pour la vie, contre l’avortement.'),
             'credit': 'Photo : Elvert Barnes, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '1976', 'repere': '30 sept. · L’amendement Hyde',
             'titre': 'Un droit ne vaut rien sans argent : l’accès à l’avortement dépend aussi du revenu.',
             'texte': ('Le Congrès interdit à <strong>Medicaid</strong>, l’assurance santé des plus pauvres, de payer presque '
                       'tous les avortements, et renouvelle cette règle chaque année. Les femmes modestes paient seules ou '
                       'renoncent : l’égalité en droit cache une <strong>inégalité de fait</strong>.'),
             'legende': ('New York, 26 février 2011 : rassemblement de soutien au Planned Parenthood, menacé de perdre ses fonds '
                         'fédéraux. Sur les pancartes : « Je soutiens Planned Parenthood », « Ne m’enlevez pas ma '
                         'contraception ».'),
             'credit': 'Photo : Charlotte Cooper, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2022', 'repere': '2 août · Le référendum du Kansas',
             'titre': 'Quand on leur pose directement la question, les électeurs protègent l’avortement, même dans les États républicains.',
             'texte': ('Quelques semaines après la fin de Roe, le Kansas, État conservateur, refuse à <strong>59 %</strong> de retirer '
                       'ce droit de sa Constitution. Depuis, les <strong>référendums</strong> donnent le plus souvent raison '
                       'aux défenseurs de l’avortement, quand les élus votent l’inverse.'),
             'legende': ('Viera (Floride), 14 mai 2022 : rassemblement « Bans Off Our Bodies » pour le droit à l’avortement, '
                         'au bord d’un carrefour.'),
             'credit': 'Photo : Cyndy Sims Parr, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2000', 'repere': '28 sept. · La pilule abortive autorisée',
             'titre': 'La pilule abortive a déplacé la bataille : on ne ferme plus une clinique, on vise la poste.',
             'texte': ('Deux médicaments, la <strong>mifépristone</strong> puis le misoprostol, suffisent en début de grossesse. '
                       'Prescrits en <strong>téléconsultation</strong> par des médecins d’autres États, ils arrivent par '
                       'courrier : la bataille se joue désormais devant les <strong>tribunaux</strong>.'),
             'legende': ('Un kit générique fabriqué en Inde, photographié en 2025 : la boîte et la plaquette d’un comprimé de '
                         'mifépristone et de quatre comprimés de misoprostol.'),
             'credit': 'Photo : Plancpills, CC BY-SA 4.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'États qui interdisent l’avortement, 2026', 'grand': '13',
             'barres': [('Interdiction presque totale', '13', 13, 'r'), ('Limite entre 6 et 12 semaines', '6', 6, 'e'),
                        ('Autres États', '31', 31, 'e')],
             'texte': ('Dans <strong>19 États sur 50</strong>, l’avortement est interdit ou limité aux toutes '
                       '<strong>premières semaines</strong>, surtout dans le Sud.')},
            {'etiquette': 'Avortements par téléconsultation, 2025', 'grand': '29 %',
             'barres': [('Dans tout le pays', '29 %', 29, 'e'), ('Dans les États qui l’interdisent', '97 %', 97, 'r')],
             'texte': ('Là où il est interdit, presque <strong>tous les avortements</strong> passent par des pilules '
                       '<strong>envoyées par la poste</strong>.')},
            {'etiquette': 'Avortements par an', 'grand': '1,13 million', 'taille': 44,
             'barres': [('2023', '1,03 M', 1.03, 'e'), ('2025', '1,13 M', 1.13, 'r')],
             'texte': ('Malgré les interdictions, le nombre d’avortements <strong>augmente</strong> depuis la fin de Roe, '
                       'porté par les <strong>pilules</strong>.')},
            {'etiquette': 'Pour un avortement légal dans la plupart des cas, 2026', 'grand': '60 %',
             'barres': [('Démocrates', '84 %', 84, 'e'), ('Républicains', '36 %', 36, 'r')],
             'texte': ('Une majorité d’Américains y est favorable, mais l’écart entre les <strong>partis</strong> a '
                       '<strong>doublé</strong> depuis 2007.')},
        ],
        'dates_s': 'la plus récente en premier : le droit à l’avortement recule-t-il ?',
        'sens': {'v': '▲ Le droit résiste', 'r': '▼ Le droit recule'},
        'dates': [
            {'date': '3 nov. 2026', 'sens': 'v', 'titre': 'Le Missouri ne revient pas en arrière',
             'texte': ('Les électeurs refusent à <strong>55 %</strong> de supprimer le droit à l’avortement qu’ils avaient '
                       'inscrit dans leur <strong>Constitution</strong> en 2024.')},
            {'date': '14 mai 2026', 'sens': 'v', 'titre': 'La pilule reste disponible par courrier',
             'texte': ('La Cour suprême suspend une décision qui imposait de délivrer la <strong>mifépristone</strong> en '
                       'personne, le temps que la <strong>justice</strong> tranche sur le fond.')},
            {'date': '4 juil. 2025', 'sens': 'r', 'titre': 'Planned Parenthood privé de Medicaid',
             'texte': ('La grande loi budgétaire de Trump lui retire les remboursements de <strong>Medicaid</strong> pendant '
                       'un an : une vingtaine de <strong>cliniques</strong> ferment.')},
            {'date': '1er sept. 2021', 'sens': 'r', 'titre': 'La loi texane SB 8',
             'texte': ('Le Texas interdit l’avortement vers <strong>six semaines</strong> et charge de <strong>simples '
                       'citoyens</strong> de poursuivre ceux qui y aident ; la Cour suprême refuse de bloquer la loi.')},
            {'date': '29 juin 1992', 'sens': 'r', 'titre': 'L’arrêt Casey ouvre la porte aux limites',
             'texte': ('La Cour garde le droit à l’avortement, mais laisse les États le restreindre tant qu’ils n’imposent '
                       'pas de <strong>charge excessive</strong> : les <strong>restrictions</strong> se multiplient.')},
        ],
        'article_resume': ('De Roe en 1973 à Casey en 1992, la Cour a protégé ce droit, puis l’a rendu aux États : le pays est '
                           'devenu un <strong>patchwork</strong> de lois, et la question reste l’une des plus '
                           '<strong>clivantes</strong>.'),
        'sources': [
            {'date': '16 oct. 2026',
             'texte': ('<strong>13 États</strong> interdisent l’avortement et 6 le limitent entre 6 et 12 semaines, avec des '
                       'exceptions souvent <strong>très étroites</strong>.')},
            {'date': '10 juin 2026',
             'texte': ('<strong>1,13 million</strong> d’avortements en 2025, dont plus de la moitié des téléconsultations sous '
                       '<strong>lois bouclier</strong>.')},
            {'date': '12 mars 2026',
             'texte': ('<strong>60 %</strong> des Américains veulent un avortement légal dans la plupart des cas, mais le '
                       'soutien recule chez les <strong>républicains</strong>.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 29 · 5-minute read',
        'maj': '8 December 2026',
        'titre_h1': 'Abortion',
        'h1_taille': 68,
        'intro': ('Abortion, the voluntary termination of a pregnancy, is one of the issues that divide Americans the most. '
                  'Since 2022, there has been no national rule: each state sets its own, so a woman can have an abortion in '
                  '<strong>California</strong> up to fetal viability, but almost never in <strong>Texas</strong>. The issue '
                  'involves <strong>the law</strong>, religion, health and elections all at once, and it comes back in every '
                  'campaign. It raises a basic question: <strong>who should decide</strong>, judges, lawmakers, voters or each '
                  'woman?'),
        'citation': ('“It is time to heed the Constitution and return the issue of abortion to the people’s elected '
                     '<span style="white-space:nowrap">representatives.”</span>'),
        'citation_src': ('Samuel Alito, Supreme Court justice, Dobbs v. Jackson Women’s Health Organization, 24 June 2022'),
        'heros_alt': ('A crowd of women holds up pink and blue signs for abortion rights, in front of buildings'),
        'heros_legende': ('New York, 14 May 2022: a “Bans Off Our Bodies” march, after the leak of the draft ruling that would '
                          'overturn Roe. One sign reads: “Abortion is health care”.'),
        'heros_credit': 'Photo: Rhododendrites, CC BY-SA 4.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1973', 'repere': '22 Jan. · Roe v. Wade',
             'titre': 'For fifty years, abortion was a right created by judges, never written into a law.',
             'texte': ('The Supreme Court based this right on <strong>the right to privacy</strong>, until the fetus is viable. '
                       'Congress never turned it into a law: a <strong>new majority</strong> of justices was enough to wipe it '
                       'out.'),
             'legende': ('Washington, 1989: Norma McCorvey, the “Jane Roe” of the 1973 ruling (left), and her lawyer Gloria Allred '
                         'on the steps of the Supreme Court, with a “Keep abortion legal” sign.'),
             'credit': 'Photo: Lorie Shaull, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '1974', 'repere': '22 Jan. · The first March for Life',
             'titre': 'The debate pits two values that each side sees as absolute: the life of the fetus and the freedom of women.',
             'texte': ('For the “<strong>pro-life</strong>” side, often religious, the fetus is a person from conception. For the '
                       '“<strong>pro-choice</strong>” side, each woman alone decides about her body. Between two '
                       '<strong>moral</strong> visions, compromise is almost impossible.'),
             'legende': ('Washington, 19 January 2018: young marchers in red sweatshirts sit on the Mall during the rally of the '
                         '45th March for Life, against abortion.'),
             'credit': 'Photo: Elvert Barnes, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '1976', 'repere': '30 Sept. · The Hyde Amendment',
             'titre': 'A right is worth nothing without money: access to abortion also depends on income.',
             'texte': ('Congress bars <strong>Medicaid</strong>, the health insurance of the poorest, from paying for almost all '
                       'abortions, and renews this rule every year. Low-income women pay on their own or give up: equality in '
                       'law hides <strong>inequality in practice</strong>.'),
             'legende': ('New York, 26 February 2011: a rally in support of Planned Parenthood, threatened with losing its federal '
                         'funds. The signs read “I stand with Planned Parenthood” and “Don’t take away my birth control”.'),
             'credit': 'Photo: Charlotte Cooper, CC BY 2.0, via Wikimedia Commons'},
            {'annee': '2022', 'repere': '2 Aug. · The Kansas referendum',
             'titre': 'When asked directly, voters protect abortion, even in Republican states.',
             'texte': ('A few weeks after the end of Roe, Kansas, a conservative state, refused by <strong>59%</strong> to remove '
                       'this right from its constitution. Since then, <strong>ballot measures</strong> have mostly gone the way '
                       'of abortion rights supporters, while lawmakers vote the other way.'),
             'legende': ('Viera, Florida, 14 May 2022: a “Bans Off Our Bodies” rally for abortion rights, at the side of a '
                         'crossroads.'),
             'credit': 'Photo: Cyndy Sims Parr, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2000', 'repere': '28 Sept. · The abortion pill is approved',
             'titre': 'The abortion pill has moved the battle: no longer to shut a clinic, but to target the mail.',
             'texte': ('Two drugs, <strong>mifepristone</strong> then misoprostol, are enough early in a pregnancy. Prescribed '
                       'through <strong>telehealth</strong> by doctors in other states, they arrive by mail: the battle is now '
                       'fought in the <strong>courts</strong>.'),
             'legende': ('A generic kit made in India, photographed in 2025: the box and the blister pack of one mifepristone '
                         'pill and four misoprostol pills.'),
             'credit': 'Photo: Plancpills, CC BY-SA 4.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'States that ban abortion, 2026', 'grand': '13',
             'barres': [('Near-total ban', '13', 13, 'r'), ('Limit between 6 and 12 weeks', '6', 6, 'e'),
                        ('Other states', '31', 31, 'e')],
             'texte': ('In <strong>19 states out of 50</strong>, abortion is banned or limited to the very <strong>first '
                       'weeks</strong>, mostly in the South.')},
            {'etiquette': 'Abortions through telehealth, 2025', 'grand': '29%',
             'barres': [('Nationwide', '29%', 29, 'e'), ('In states that ban it', '97%', 97, 'r')],
             'texte': ('Where it is banned, almost <strong>all abortions</strong> now rely on pills <strong>sent by '
                       'mail</strong>.')},
            {'etiquette': 'Abortions per year', 'grand': '1.13 million', 'taille': 44,
             'barres': [('2023', '1.03M', 1.03, 'e'), ('2025', '1.13M', 1.13, 'r')],
             'texte': ('Despite the bans, the number of abortions has <strong>risen</strong> since the end of Roe, driven by '
                       '<strong>pills</strong>.')},
            {'etiquette': 'For legal abortion in most cases, 2026', 'grand': '60%',
             'barres': [('Democrats', '84%', 84, 'e'), ('Republicans', '36%', 36, 'r')],
             'texte': ('Most Americans support it, but the gap between the <strong>parties</strong> has '
                       '<strong>doubled</strong> since 2007.')},
        ],
        'dates_s': 'most recent first: is the right to abortion going backward?',
        'sens': {'v': '▲ The right holds', 'r': '▼ The right goes backward'},
        'dates': [
            {'date': '3 Nov. 2026', 'sens': 'v', 'titre': 'Missouri does not turn back',
             'texte': ('Voters refuse by <strong>55%</strong> to repeal the right to abortion they had written into their '
                       '<strong>constitution</strong> in 2024.')},
            {'date': '14 May 2026', 'sens': 'v', 'titre': 'The pill is still available by mail',
             'texte': ('The Supreme Court suspends a ruling that required <strong>mifepristone</strong> to be handed out in '
                       'person, while the <strong>courts</strong> decide on the merits.')},
            {'date': '4 July 2025', 'sens': 'r', 'titre': 'Planned Parenthood cut off from Medicaid',
             'texte': ('Trump’s big budget law strips it of <strong>Medicaid</strong> payments for a year: about twenty '
                       '<strong>clinics</strong> close.')},
            {'date': '1 Sept. 2021', 'sens': 'r', 'titre': 'Texas’s SB 8 law',
             'texte': ('Texas bans abortion at around <strong>six weeks</strong> and lets <strong>private citizens</strong> sue '
                       'anyone who helps; the Supreme Court refuses to block the law.')},
            {'date': '29 June 1992', 'sens': 'r', 'titre': 'The Casey ruling opens the door to limits',
             'texte': ('The Court keeps the right to abortion, but lets states restrict it as long as they impose no '
                       '<strong>undue burden</strong>: <strong>restrictions</strong> multiply.')},
        ],
        'article_resume': ('From Roe in 1973 to Casey in 1992, the Court protected this right, then handed it back to the states: '
                           'the country has become a <strong>patchwork</strong> of laws, and the issue remains one of the most '
                           '<strong>divisive</strong>.'),
        'sources': [
            {'date': '16 Oct. 2026',
             'texte': ('<strong>13 states</strong> ban abortion and 6 limit it to between 6 and 12 weeks, with exceptions that '
                       'are often <strong>very narrow</strong>.')},
            {'date': '10 June 2026',
             'texte': ('<strong>1.13 million</strong> abortions in 2025, with more than half of telehealth abortions under '
                       '<strong>shield laws</strong>.')},
            {'date': '12 Mar. 2026',
             'texte': ('<strong>60%</strong> of Americans want abortion legal in most cases, but support is falling among '
                       '<strong>Republicans</strong>.')},
        ],
    },
}
