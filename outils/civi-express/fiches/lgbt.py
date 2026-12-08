"""Fiche express États-Unis n° 25 : les droits LGBTQ+ (décembre 2026).

Faite à la demande du propriétaire (« fiche suivante »), le 8 décembre 2026, et mise en ligne directement comme les fiches 03 à 24.
Périmètre : du placard à l'égalité, puis les nouveaux conflits (Stonewall, le sida, la loi de 2022 sur le mariage, la liberté
religieuse, les personnes trans). Ne reprend ni l'arrêt Obergefell (idée de la fiche 11), ni le mariage né au Massachusetts
(fiche 08), ni les idées de la fiche 16 (religion et politique).

Faits vérifiés le 8 décembre 2026 (recherche web) :
- Obama, second discours d'investiture, 21 janvier 2013 : « Our journey is not complete until our gay brothers and sisters are
  treated like anyone else under the law » (texte officiel, govinfo, lu).
- Stonewall Inn : descente de police aux premières heures du 28 juin 1969, émeutes pendant plusieurs nuits ; marche du
  Christopher Street Liberation Day le 28 juin 1970, de Stonewall à Central Park (National Geographic, History.com).
- CDC : le VIH devient en 1993 la première cause de mort des Américains de 25 à 44 ans ; environ 50 000 morts du sida en 1995.
- Respect for Marriage Act : Sénat 61-36 le 29 novembre 2022 (12 républicains pour), Chambre 258-169 le 8 décembre 2022
  (39 républicains pour), signé par Biden le 13 décembre 2022 (NPR, Ballotpedia).
- 303 Creative LLC v. Elenis, 30 juin 2023, 6 voix contre 3 : une graphiste du Colorado peut refuser de créer des sites de
  mariage pour des couples de même sexe (Premier amendement).
- United States v. Skrmetti, 18 juin 2025, 6 voix contre 3 : la loi du Tennessee qui interdit les soins de transition aux
  mineurs est validée ; 27 États ont une loi qui interdit une partie de ces soins (KFF, HRC, juin 2025).
- West Virginia v. B.P.J. et Little v. Hecox, 30 juin 2026, 6 voix contre 3 (Kavanaugh) : lois qui réservent les équipes
  féminines aux filles validées (Justia, JURIST).
- Décret 14168 du 20 janvier 2025 : l'État fédéral ne reconnaît que deux sexes, documents (passeports) alignés.
- Bostock v. Clayton County, 15 juin 2020, 6 voix contre 3 (Gorsuch) : licencier pour orientation sexuelle ou identité de
  genre = discrimination « en raison du sexe » (Title VII, loi de 1964).
- Abrogation de « Don't ask, don't tell » signée par Obama le 22 décembre 2010 (Obama Library), effective le 20 septembre 2011.
- Lawrence v. Texas, 26 juin 2003 : la loi texane qui punissait les relations homosexuelles est annulée (Justia).
- Gallup, 3 juin 2026 (sondage de mai) : 65 % favorables au mariage homosexuel (27 % en 1996, record de 71 % en 2022-2023) ;
  87 % des démocrates, 37 % des républicains (55 % en 2021-2022).
- Gallup, février 2025 : 9,3 % des adultes se disent LGBTQ+ en 2024 ; 23,1 % de la génération Z.
- Sources récentes : Los Angeles Blade, 7 décembre 2026 (Partners for Ethical Care v. Ferguson) ; SCOTUSblog, 3 novembre 2026
  (St. Mary Catholic Parish v. Roy) ; Gallup, 3 juin 2026.
De mémoire (non revérifié en ligne) : l'indifférence des pouvoirs publics face au sida dans les années 1980 et la lutte des
malades pour obtenir des traitements (ACT UP) ; Lawrence invalide toutes les lois de ce type dans le pays ; le 8 octobre 2019,
la Cour suprême entend les affaires de salariés gays et trans licenciés (Bostock et Harris Funeral Homes) ; les lois contre les
soins de transition se concentrent dans les États républicains.
"""

FICHE = {
    'slug': 'les-droits-lgbtq',
    'surligne': 'rgba(200,90,230,.18)',
    'hauteur_toile': 3820,
    'site': {'dossier': 'deuxieme_annee/langues/anglais/etats-unis', 'pays': 'États-Unis', 'fil': 'Droits LGBTQ+',
             'titre_fr': 'Les droits LGBTQ+ · Civilisation anglophone',
             'titre_en': 'LGBTQ+ rights · Civilisation anglophone',
             'description': ('Fiche express sur les droits LGBTQ+ aux États-Unis : Stonewall, le sida, la loi de 2022 sur le '
                             'mariage, la liberté religieuse et les droits des personnes trans. En anglais, avec une version '
                             'française.')},
    'heros': {'img': 'heros', 'cadre': '40% 50%'},
    'idees': [
        {'img': 'stone', 'cadre': '50% 40%'},
        {'img': 'quilt', 'cadre': '50% 50%'},
        {'img': 'loi', 'cadre': '60% 35%'},
        {'img': 'foi', 'cadre': '55% 50%'},
        {'img': 'trans', 'cadre': '65% 30%'},
    ],
    'images': {
        'heros': 'images/lgbt-heros.webp',
        'stone': 'images/lgbt-stonewall.webp',
        'quilt': 'images/lgbt-quilt.webp',
        'loi': 'images/lgbt-loi.webp',
        'foi': 'images/lgbt-foi.webp',
        'trans': 'images/lgbt-trans.webp',
        'article': '../../../../actualites/monde/images/hongrie-abrogation-loi-anti-lgbt.webp',
    },
    'mots': [
        ('to come out', 'faire son coming out'),
        ('the closet', 'le placard (vivre caché)'),
        ('sexual orientation', 'l’orientation sexuelle'),
        ('gender identity', 'l’identité de genre'),
        ('a transgender person', 'une personne transgenre'),
        ('gender-affirming care', 'les soins de transition'),
        ('homophobia', 'l’homophobie'),
        ('the Pride march', 'la marche des fiertés'),
        ('to discriminate against', 'discriminer'),
        ('a religious exemption', 'une exemption religieuse'),
    ],
    'article': {
        'url': 'https://ecg-prepa.fr/actualites/monde/articles/hongrie-abrogation-loi-anti-lgbt.html',
        'img': 'article',
        'alt': 'Péter Magyar parle à un pupitre du parti Tisza, devant une rangée de drapeaux hongrois',
        'meta': 'Hongrie · octobre 2026',
        'titre': 'Hongrie : le Parlement abroge les dispositions anti-LGBTQ de la loi de 2021 voulue par Orbán',
    },
    'sources': [
        {'org': 'Los Angeles Blade', 'fond': '#fbe6f0', 'coul': '#a3245e',
         'liens': [('https://www.losangelesblade.com/2026/12/07/supreme-court-weighs-parents-standing-to-challenge-wash-law-protecting-lgbtq-youth/',
                    'LA Blade : Parents challenge a law protecting LGBTQ+ youth')]},
        {'org': 'SCOTUSblog', 'fond': '#e6eef9', 'coul': '#1f4e96',
         'liens': [('https://scotusblog.com/2026/11/court-seems-poised-to-side-with-catholic-preschools-in-religious-discrimination-dispute/',
                    'SCOTUSblog : The Court leans toward Catholic preschools')]},
        {'org': 'Gallup', 'fond': '#e3f3ee', 'coul': '#0f6b55',
         'liens': [('https://news.gallup.com/poll/710810/support-lgbtq-issues-remains-down-peak.aspx',
                    'Gallup : Support for LGBTQ+ issues remains down from peak')]},
    ],
}

TEXTE = {
    'fr': {
        'ligne': 'États-Unis · Fiche 25 · à lire en 5 minutes',
        'maj': '8 décembre 2026',
        'titre_h1': 'Les droits LGBTQ+',
        'h1_taille': 68,
        'intro': ('En un demi-siècle, les homosexuels américains sont passés des <strong>descentes de police</strong> et des '
                  'lois pénales au mariage reconnu dans tout le pays. Mais le sujet reste un champ de bataille : la droite '
                  'religieuse invoque sa <strong>liberté de conscience</strong>, et les personnes trans sont la cible de '
                  'nouvelles lois. Une question divise le pays : l’égalité est-elle <strong>acquise</strong>, et pour qui ?'),
        'citation': ('« Notre chemin ne sera pas achevé tant que nos frères et sœurs homosexuels ne seront pas traités comme '
                     'tous les autres devant la <span style="white-space:nowrap">loi. »</span>'),
        'citation_src': ('Barack Obama, second discours d’investiture, Washington, 21 janvier 2013 (« Our journey is not complete '
                         'until our gay brothers and sisters are treated like anyone else under the law », traduit)'),
        'heros_alt': ('Des employés du métro de New York défilent entre les gratte-ciel, drapeaux arc-en-ciel levés, à la '
                      'marche des fiertés'),
        'heros_legende': ('New York, 25 juin 2023 : à la marche des fiertés, des employés du métro de la ville défilent entre les '
                          'gratte-ciel, drapeaux arc-en-ciel levés.'),
        'heros_credit': 'Photo : MTAPhotos, CC BY 2.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1969', 'repere': '28 juin · Les émeutes de Stonewall',
             'titre': 'Le mouvement est né d’une révolte contre la police : sa première arme a été la visibilité.',
             'texte': ('À New York, une descente de police dans un bar gay, le Stonewall Inn, tourne à l’<strong>émeute</strong> '
                       'pendant plusieurs nuits. Un an plus tard naît la <strong>marche des fiertés</strong>. Le mot d’ordre : '
                       'sortir du placard, vivre au grand jour.'),
             'legende': ('New York, 30 juin 2012 : le Stonewall Inn, à Greenwich Village, pavoisé de drapeaux arc-en-ciel au '
                         'lendemain de la marche des fiertés.'),
             'credit': 'Photo : Daniel Case, CC BY-SA 3.0, via Wikimedia Commons'},
            {'annee': '1993', 'repere': 'Le sida, 1re cause de mort des 25-44 ans',
             'titre': 'Le sida a fait d’une communauté stigmatisée un mouvement politique.',
             'texte': ('Dans les années 1980, l’épidémie tue des dizaines de milliers d’hommes gays dans l’'
                       '<strong>indifférence</strong> des pouvoirs publics. Les malades s’organisent, manifestent, obtiennent '
                       'des <strong>traitements</strong> plus vite : la lutte contre le sida forge des militants et des réseaux.'),
             'legende': ('Washington, 11 octobre 1996 : sur le National Mall, devant le Capitole, un homme lit au micro les noms '
                         'des morts, agenouillé sur le grand patchwork du sida (AIDS Memorial Quilt).'),
             'credit': 'Photo : Elvert Barnes, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2022', 'repere': '13 déc. · Le Respect for Marriage Act',
             'titre': 'Le mariage homosexuel a d’abord été gagné dans l’opinion, puis protégé par les deux partis.',
             'texte': ('Longtemps rejeté, il devient une <strong>norme sociale</strong>. Quand la Cour suprême laisse craindre '
                       'un retour en arrière, le Congrès le protège par une loi, au cas où les juges changeraient d’avis : '
                       '<strong>39 républicains</strong> de la Chambre la votent.'),
             'legende': ('Washington, 13 décembre 2022 : Nancy Pelosi, présidente de la Chambre, prend la parole à la '
                         'Maison-Blanche, le jour où Joe Biden signe le Respect for Marriage Act.'),
             'credit': 'Photo : bureau de la présidente de la Chambre, domaine public, via Wikimedia Commons'},
            {'annee': '2023', 'repere': '30 juin · L’arrêt 303 Creative',
             'titre': 'Le nouveau conflit oppose deux libertés : l’égalité des droits et la liberté religieuse.',
             'texte': ('La Cour suprême donne raison à une graphiste chrétienne qui refuse de créer des sites pour des '
                       '<strong>mariages homosexuels</strong> : sa liberté d’expression l’emporte sur la loi '
                       'anti-discrimination. Mais les croyants eux-mêmes sont <strong>divisés</strong>.'),
             'legende': ('Washington, 8 octobre 2019 : devant la Cour suprême, un groupe de religieux chante pour l’égalité '
                         'sous les pancartes « My faith does not discriminate » (« Ma foi ne discrimine pas »).'),
             'credit': 'Photo : Ted Eytan, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '18 juin · L’arrêt Skrmetti',
             'titre': 'Les personnes trans sont devenues le nouveau front de la guerre culturelle.',
             'texte': ('École, sport, soins médicaux, papiers d’identité : les États républicains multiplient les lois qui '
                       'visent les <strong>personnes trans</strong>. La Cour suprême valide l’interdiction des '
                       '<strong>soins de transition</strong> pour les mineurs du Tennessee.'),
             'legende': ('Washington, 8 octobre 2019 : un drapeau trans, bleu, rose et blanc, flotte devant la Cour suprême, le '
                         'jour où elle examine le licenciement de salariés gays et trans.'),
             'credit': 'Photo : Ted Eytan, CC BY-SA 2.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Américains favorables au mariage homosexuel', 'grand': '65 %',
             'barres': [('1996', '27 %', 27, 'e'), ('2026', '65 %', 65, 'r')],
             'texte': ('Le soutien a <strong>plus que doublé</strong>, mais il recule depuis son record de '
                       '<strong>71 %</strong> en 2022 et 2023.')},
            {'etiquette': 'Favorables au mariage homosexuel, par parti', 'grand': '37 %',
             'barres': [('Démocrates', '87 %', 87, 'e'), ('Républicains', '37 %', 37, 'r')],
             'texte': ('Les républicains étaient <strong>55 %</strong> en 2021 : la question redevient '
                       '<strong>partisane</strong>.')},
            {'etiquette': 'Adultes qui se disent LGBTQ+, 2024', 'grand': '9,3 %',
             'barres': [('Génération Z', '23 %', 23.1, 'r'), ('Tous les adultes', '9,3 %', 9.3, 'e')],
             'texte': ('Près d’<strong>un jeune adulte sur quatre</strong> : une génération qui change la donne, surtout par la '
                       '<strong>bisexualité</strong>.')},
            {'etiquette': 'États qui limitent les soins de transition des mineurs', 'grand': '27',
             'barres': [('Avec une loi', '27', 27, 'r'), ('Sans loi', '23', 23, 'e')],
             'texte': ('Plus de la <strong>moitié des États</strong> : depuis 2025, la Cour suprême juge ces lois '
                       '<strong>conformes</strong> à la Constitution.')},
        ],
        'dates_s': 'la plus récente en premier : les droits progressent-ils ?',
        'sens': {'v': '▲ Les droits progressent', 'r': '▼ Les droits reculent'},
        'dates': [
            {'date': '30 juin 2026', 'sens': 'r', 'titre': 'Le sport féminin fermé aux femmes trans',
             'texte': ('Par <strong>6 voix contre 3</strong>, la Cour suprême valide les lois de l’Idaho et de la '
                       'Virginie-Occidentale qui réservent les <strong>équipes féminines</strong> aux filles nées filles.')},
            {'date': '20 janv. 2025', 'sens': 'r', 'titre': 'Deux sexes, pas un de plus',
             'texte': ('Le jour de son retour, Trump signe un décret : l’État fédéral ne reconnaît que <strong>deux '
                       'sexes</strong>, inscrits sans changement possible sur les <strong>passeports</strong>.')},
            {'date': '15 juin 2020', 'sens': 'v', 'titre': 'L’arrêt Bostock',
             'texte': ('Licencier un salarié parce qu’il est gay ou trans devient une <strong>discrimination</strong> '
                       'interdite par la loi de 1964 : <strong>6 voix contre 3</strong>.')},
            {'date': '22 déc. 2010', 'sens': 'v', 'titre': 'Fin de « Don’t ask, don’t tell »',
             'texte': ('Obama abroge la règle qui obligeait les soldats homosexuels à se <strong>cacher</strong> : ils peuvent '
                       'désormais servir <strong>ouvertement</strong>.')},
            {'date': '26 juin 2003', 'sens': 'v', 'titre': 'L’arrêt Lawrence',
             'texte': ('La Cour suprême annule la loi du Texas qui punissait les <strong>relations homosexuelles</strong> : ces '
                       'lois tombent dans tout le pays.')},
        ],
        'article_resume': ('Le 13 octobre 2026, le Parlement hongrois supprime, par <strong>139 voix contre 51</strong>, '
                           'l’interdiction de « promouvoir » l’homosexualité auprès des mineurs : un premier recul des '
                           '<strong>lois anti-LGBTQ</strong> d’Orbán.'),
        'sources': [
            {'date': '7 déc. 2026',
             'texte': ('Des parents attaquent devant la Cour suprême une loi de l’État de Washington : un foyer y prévient l’État, '
                       'et non eux, quand un <strong>mineur</strong> demande des soins de transition.')},
            {'date': '3 nov. 2026',
             'texte': ('La Cour semble prête à donner raison à des écoles maternelles <strong>catholiques</strong> qui refusent '
                       'd’accueillir les familles LGBTQ+ au Colorado.')},
            {'date': '3 juin 2026',
             'texte': ('Le soutien au mariage homosexuel tombe à <strong>65 %</strong>, son plus bas niveau depuis des années, '
                       'tiré vers le bas par les républicains.')},
        ],
    },
    'en': {
        'ligne': 'United States · Fiche 25 · 5-minute read',
        'maj': '8 December 2026',
        'titre_h1': 'LGBTQ+ rights',
        'h1_taille': 68,
        'intro': ('In half a century, gay Americans have gone from <strong>police raids</strong> and criminal laws to marriage '
                  'recognized nationwide. But the issue remains a battlefield: the religious right invokes its '
                  '<strong>freedom of conscience</strong>, and transgender people are the target of new laws. One question '
                  'divides the country: has equality been <strong>won</strong>, and for whom?'),
        'citation': ('“Our journey is not complete until our gay brothers and sisters are treated like anyone else under the '
                     '<span style="white-space:nowrap">law.”</span>'),
        'citation_src': 'Barack Obama, second inaugural address, Washington, 21 January 2013',
        'heros_alt': 'New York subway workers march between skyscrapers, rainbow flags raised, at the Pride March',
        'heros_legende': ('New York, 25 June 2023: at the Pride March, the city’s subway workers march between skyscrapers, '
                          'rainbow flags raised.'),
        'heros_credit': 'Photo: MTAPhotos, CC BY 2.0, via Wikimedia Commons',
        'idees': [
            {'annee': '1969', 'repere': '28 June · The Stonewall riots',
             'titre': 'The movement was born in a revolt against the police: its first weapon was visibility.',
             'texte': ('In New York, a police raid on a gay bar, the Stonewall Inn, turns into a <strong>riot</strong> that '
                       'lasts several nights. A year later, the <strong>Pride march</strong> is born. The watchword: come out '
                       'of the closet, live openly.'),
             'legende': ('New York, 30 June 2012: the Stonewall Inn, in Greenwich Village, decked with rainbow flags the day '
                         'after the Pride March.'),
             'credit': 'Photo: Daniel Case, CC BY-SA 3.0, via Wikimedia Commons'},
            {'annee': '1993', 'repere': 'AIDS, leading killer of 25-44s',
             'titre': 'AIDS turned a stigmatized community into a political movement.',
             'texte': ('In the 1980s, the epidemic kills tens of thousands of gay men amid the <strong>indifference</strong> of '
                       'the authorities. Patients organize, protest and win faster access to <strong>treatment</strong>: the '
                       'fight against AIDS forges activists and networks.'),
             'legende': ('Washington, 11 October 1996: on the National Mall, in front of the Capitol, a man reads out the names '
                         'of the dead into a microphone, kneeling on the AIDS Memorial Quilt.'),
             'credit': 'Photo: Elvert Barnes, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2022', 'repere': '13 Dec. · The Respect for Marriage Act',
             'titre': 'Same-sex marriage was first won in public opinion, then protected by both parties.',
             'texte': ('Long rejected, it becomes a <strong>social norm</strong>. When the Supreme Court raises fears of a '
                       'step backward, Congress protects it by law, in case the justices change their minds: '
                       '<strong>39 House Republicans</strong> vote for it.'),
             'legende': ('Washington, 13 December 2022: Speaker Nancy Pelosi speaks at the White House on the day Joe Biden signs '
                         'the Respect for Marriage Act.'),
             'credit': 'Photo: Office of the Speaker of the House, public domain, via Wikimedia Commons'},
            {'annee': '2023', 'repere': '30 June · 303 Creative v. Elenis',
             'titre': 'The new conflict pits two freedoms against each other: equal rights and religious liberty.',
             'texte': ('The Supreme Court sides with a Christian graphic designer who refuses to create websites for '
                       '<strong>same-sex weddings</strong>: her freedom of speech trumps the anti-discrimination law. But '
                       'believers themselves are <strong>divided</strong>.'),
             'legende': ('Washington, 8 October 2019: outside the Supreme Court, a group of clergy sings for equality beneath '
                         'signs reading “My faith does not discriminate”.'),
             'credit': 'Photo: Ted Eytan, CC BY-SA 2.0, via Wikimedia Commons'},
            {'annee': '2025', 'repere': '18 June · United States v. Skrmetti',
             'titre': 'Transgender people have become the new front line of the culture war.',
             'texte': ('Schools, sports, medical care, ID documents: Republican states pass law after law targeting '
                       '<strong>transgender people</strong>. The Supreme Court upholds Tennessee’s ban on '
                       '<strong>gender-affirming care</strong> for minors.'),
             'legende': ('Washington, 8 October 2019: a blue, pink and white transgender flag flies outside the Supreme Court, '
                         'on the day it hears the cases of gay and transgender workers who were fired.'),
             'credit': 'Photo: Ted Eytan, CC BY-SA 2.0, via Wikimedia Commons'},
        ],
        'chiffres': [
            {'etiquette': 'Americans who support same-sex marriage', 'grand': '65%',
             'barres': [('1996', '27%', 27, 'e'), ('2026', '65%', 65, 'r')],
             'texte': ('Support has <strong>more than doubled</strong>, but it has slipped since its record of '
                       '<strong>71%</strong> in 2022 and 2023.')},
            {'etiquette': 'Support for same-sex marriage, by party', 'grand': '37%',
             'barres': [('Democrats', '87%', 87, 'e'), ('Republicans', '37%', 37, 'r')],
             'texte': ('Republicans stood at <strong>55%</strong> in 2021: the issue is becoming '
                       '<strong>partisan</strong> again.')},
            {'etiquette': 'Adults who identify as LGBTQ+, 2024', 'grand': '9.3%',
             'barres': [('Gen Z', '23%', 23.1, 'r'), ('All adults', '9.3%', 9.3, 'e')],
             'texte': ('Almost <strong>one young adult in four</strong>: a generation that changes the picture, mostly through '
                       '<strong>bisexuality</strong>.')},
            {'etiquette': 'States restricting gender-affirming care for minors', 'grand': '27',
             'barres': [('With a law', '27', 27, 'r'), ('Without', '23', 23, 'e')],
             'texte': ('More than <strong>half the states</strong>: since 2025, the Supreme Court has held these laws '
                       '<strong>constitutional</strong>.')},
        ],
        'dates_s': 'most recent first: are rights moving forward?',
        'sens': {'v': '▲ Rights advance', 'r': '▼ Rights retreat'},
        'dates': [
            {'date': '30 June 2026', 'sens': 'r', 'titre': 'Women’s sports closed to trans women',
             'texte': ('By <strong>6 votes to 3</strong>, the Supreme Court upholds Idaho and West Virginia laws that keep '
                       '<strong>girls’ teams</strong> for those born female.')},
            {'date': '20 Jan. 2025', 'sens': 'r', 'titre': 'Two sexes, and no more',
             'texte': ('On his first day back, Trump signs an order: the federal government recognizes only <strong>two '
                       'sexes</strong>, recorded on <strong>passports</strong> with no change allowed.')},
            {'date': '15 June 2020', 'sens': 'v', 'titre': 'Bostock v. Clayton County',
             'texte': ('Firing a worker for being gay or transgender becomes <strong>discrimination</strong> banned by the 1964 '
                       'law: <strong>6 votes to 3</strong>.')},
            {'date': '22 Dec. 2010', 'sens': 'v', 'titre': 'The end of “Don’t ask, don’t tell”',
             'texte': ('Obama repeals the rule that forced gay soldiers to <strong>hide</strong>: they can now serve '
                       '<strong>openly</strong>.')},
            {'date': '26 June 2003', 'sens': 'v', 'titre': 'Lawrence v. Texas',
             'texte': ('The Supreme Court strikes down the Texas law that punished <strong>gay sex</strong>: such laws fall '
                       'nationwide.')},
        ],
        'article_resume': ('On 13 October 2026, the Hungarian parliament votes <strong>139 to 51</strong> to scrap the ban on '
                           '“promoting” homosexuality to minors: a first rollback of Orbán’s <strong>anti-LGBTQ laws</strong>.'),
        'sources': [
            {'date': '7 Dec. 2026',
             'texte': ('Parents challenge a Washington State law before the Supreme Court: a shelter alerts the state, not them, '
                       'when a <strong>minor</strong> seeks gender-affirming care.')},
            {'date': '3 Nov. 2026',
             'texte': ('The Court seems ready to side with <strong>Catholic</strong> preschools that refuse to admit LGBTQ+ '
                       'families in Colorado.')},
            {'date': '3 June 2026',
             'texte': ('Support for same-sex marriage falls to <strong>65%</strong>, its lowest level in years, dragged down by '
                       'Republicans.')},
        ],
    },
}
