"""Grand sujet « Le Royaume-Désuni », contenu bilingue (fr, en).

Construit par `python3 outils/civi-express/cours/bati.py desuni_uk` (page dans anglais/sujets/). Faits au 29 décembre 2026 :
articles du site (sommet de Cardiff, Hope for Britain), Wikipédia (élections écossaises de 2026 et sondages), STV (vote du 26 mai),
RTÉ (27 décembre, référendum sur la frontière), Irish Times (22 décembre, budget nord-irlandais), Ipsos (15 décembre),
Institute for Government (18 décembre), texte du plan « Hope for Britain ». L'histoire longue reste aux fiches de pays.
"""
UK = '../royaume-uni/images/'
A = '../../../../actualites/en/images/'

META = dict(fichier='le-royaume-desuni', dossier='sujets', fil=('Royaume-Uni', 'Le Royaume-Désuni'),
  titre=("Le Royaume-Désuni · Civilisation anglophone", "The Disunited Kingdom · English-speaking civilisation"),
  og="Le Royaume-Désuni", photo=UK + 'ecosse-rassemblement-glasgow-2019-2.webp', pays='Royaume-Uni', accent='#1f3a8a', gauche=4,
  desc=("Cours complet sur le « Royaume-Désuni » : trois gouvernements indépendantistes en Écosse, au pays de Galles et en Irlande du Nord, "
        "référendums refusés, question anglaise, argent de l'Union et réponse de Burnham, avec 10 mots pour ta copie. En français et en anglais."))

HERO = dict(h1size=72,
  kick=('Civilisation anglophone · Royaume-Uni', 'English-speaking civilisation · United Kingdom'),
  h1=("Le Royaume-Désuni", 'The Disunited<br>Kingdom'),
  chapo=("Depuis 2026, l'Écosse, le pays de Galles et l'Irlande du Nord ont à leur tête des indépendantistes qui veulent quitter le <strong>Royaume-Uni</strong>. Londres refuse de rouvrir la question et mise sur plus de pouvoirs locaux. L'Union tient, mais elle doit désormais se justifier : c'est tout le débat du <strong>« Royaume-Désuni »</strong>.",
         "Since 2026, Scotland, Wales and Northern Ireland have been led by nationalists who want to leave the <strong>United Kingdom</strong>. London refuses to reopen the question and is betting on more local power. The Union holds, but it now has to justify itself: that is the whole debate about the <strong>“Disunited Kingdom”</strong>."),
  quote=("« Il n'y a pas de signe plus clair que le statu quo <span style=\"white-space: nowrap\">n'est plus tenable. »</span>",
         "“There could be no clearer sign that the status quo <span style=\"white-space: nowrap\">is not sustainable.”</span>"),
  qsrc=("John Swinney, Premier ministre écossais, avant le sommet de Cardiff, septembre 2026",
        "John Swinney, First Minister of Scotland, ahead of the Cardiff summit, September 2026"),
  img=UK + 'ecosse-rassemblement-glasgow-2019-2.webp', pos='62% 50%',
  alt=("Une foule sous la pluie agite des drapeaux écossais sur une grande place de Glasgow", "A crowd waving Scottish flags in the rain on a large square in Glasgow"),
  cap=("Glasgow, 2 novembre 2019 : un rassemblement pour l'indépendance à George Square.",
       "Glasgow, 2 November 2019: a rally for independence in George Square."),
  ess=(("L'essentiel en 3 idées", 'The essentials in 3 ideas'), [
    (("Trois nations, un défi", "Three nations, one challenge"), ("Des indépendantistes dirigent l'Écosse, le pays de Galles et l'Irlande du Nord.", "Nationalists head the governments of Scotland, Wales and Northern Ireland.")),
    (("Londres garde la clé", "London holds the key"), ("Pas de référendum écossais sans Westminster, et à Belfast, c'est un ministre qui juge.", "No Scottish referendum without Westminster, and in Belfast a minister decides.")),
    (("Des opinions partagées", "Divided opinion"), ("Aucune des trois nations ne montre de majorité nette pour partir.", "None of the three nations shows a clear majority for leaving.")),
  ]),
)

CHAPS = [
dict(
  t=("Trois capitales, un même défi", "Three capitals, one challenge"),
  subs=[
    (("Une première historique", "A historic first"),
     ["Depuis mai 2026, les trois nations autonomes ont un chef de gouvernement favorable à la rupture avec le Royaume-Uni : <strong>John Swinney</strong> (SNP) à Édimbourg, <strong>Rhun ap Iorwerth</strong> (Plaid Cymru) à Cardiff et <strong>Michelle O'Neill</strong> (Sinn Féin) à Belfast, qui partage le pouvoir avec les unionistes. Ce n'était jamais arrivé depuis la création de ces institutions.",
      "Since May 2026, all three devolved nations have had a head of government who favours breaking with the United Kingdom: <strong>John Swinney</strong> (SNP) in Edinburgh, <strong>Rhun ap Iorwerth</strong> (Plaid Cymru) in Cardiff and <strong>Michelle O'Neill</strong> (Sinn Féin) in Belfast, who shares power with the unionists. This had never happened since these institutions were created."]),
    (("Un vote pour des partis, pas pour partir", "A vote for parties, not for leaving"),
     ["Les élections du 7 mai ont aussi puni le <strong>Labour</strong>, qui perd le gouvernement gallois après vingt-sept ans au pouvoir. En Écosse, le SNP arrive premier avec 38 % des voix dans les circonscriptions, sans majorité à lui seul. À Cardiff, Plaid Cymru devient pour la première fois le premier parti. Gagner des élections ne veut pas dire que les électeurs veulent <strong>rompre</strong>.",
      "The 7 May elections also punished <strong>Labour</strong>, which lost the Welsh government after twenty-seven years in power. In Scotland, the SNP came first with 38% of constituency votes but no majority of its own. In Cardiff, Plaid Cymru became the largest party for the first time. Winning elections does not mean voters want to <strong>break away</strong>."]),
    (("Cardiff, un front commun sans pouvoir", "Cardiff: a common front with no power"),
     ["Le 14 septembre, les trois dirigeants signent à Cardiff un <strong>protocole d'accord</strong> demandant à Londres de préparer un changement constitutionnel. Ils le font en chefs de parti, non au nom de leurs gouvernements. Le texte n'a aucune valeur juridique, et les unionistes nord-irlandais accusent O'Neill de détourner sa fonction. C'est avant tout un <strong>signal politique</strong>.",
      "On 14 September, the three leaders signed a <strong>memorandum of understanding</strong> in Cardiff asking London to prepare for constitutional change. They did so as party leaders, not on behalf of their governments. The text has no legal force, and Northern Irish unionists accuse O'Neill of misusing her office. Above all, it is a <strong>political signal</strong>."]),
  ],
  side=[
    ('fig', UK + 'galles-gouvernement-2026.webp', ("Rhun ap Iorwerth devant les marches d'un bâtiment avec les membres de son gouvernement", "Rhun ap Iorwerth on the steps of a building with members of his government"),
     ("2026 : Rhun ap Iorwerth (au centre) et les membres de son gouvernement, le premier mené par Plaid Cymru depuis la création du Parlement gallois.", "2026: Rhun ap Iorwerth (centre) and members of his government, the first led by Plaid Cymru since the Welsh Parliament was created.")),
    ('lignes', ("Sièges du parti au pouvoir", "Seats of the governing party"), [
       (("SNP, 58 sur 129", "SNP, 58 of 129"), ("45 %", "45%"), 45, '#0b4f8a'),
       (("Plaid Cymru, 43 sur 96", "Plaid Cymru, 43 of 96"), ("45 %", "45%"), 45, '#2b7a2e'),
       (("Sinn Féin, 27 sur 90", "Sinn Féin, 27 of 90"), ("30 %", "30%"), 30, '#5a6b1a')],
       ("Élections de 2026 (Belfast : 2022)", "2026 elections (Belfast: 2022)")),
  ],
  ret=("Trois gouvernements indépendantistes forment un symbole puissant, mais pas encore un vote pour l'indépendance.",
       "Three nationalist governments are a powerful symbol, but not yet a vote for independence."),
),
dict(
  t=("L'Écosse : un mandat que Londres refuse", "Scotland: a mandate London rejects"),
  subs=[
    (("2014, le vote qui devait tout régler", "2014: the vote meant to settle it all"),
     ["En septembre 2014, les Écossais rejettent l'indépendance par <strong>55,3 %</strong>, avec une participation de 84,6 %. Deux ans plus tard, l'Écosse vote pour rester dans l'Union européenne, mais doit en sortir avec le reste du pays. Pour le SNP, ce changement majeur justifie de <strong>revoter</strong> ; pour Londres, la question a été tranchée.",
      "In September 2014, Scots rejected independence by <strong>55.3%</strong>, on an 84.6% turnout. Two years later, Scotland voted to stay in the European Union, yet had to leave with the rest of the country. For the SNP, such a major change justifies <strong>voting again</strong>; for London, the question has been settled."]),
    (("La clé se trouve à Westminster", "Westminster holds the key"),
     ["Depuis un arrêt de la Cour suprême de 2022, le Parlement écossais ne peut pas organiser seul un référendum : il faut un décret de Londres, dit de l'<strong>« article 30 »</strong>. Le 26 mai, Holyrood le demande par 72 voix contre 55. Le gouvernement de Starmer refuse aussitôt, et Andy Burnham, arrivé en juillet, juge à son tour le référendum <strong>hors de question</strong>.",
      "Since a Supreme Court ruling in 2022, the Scottish Parliament cannot hold a referendum on its own: it needs an order from London, known as a <strong>“Section 30” order</strong>. On 26 May, Holyrood asked for one by 72 votes to 55. Starmer's government refused at once, and Andy Burnham, who took over in July, also says a referendum is <strong>off limits</strong>."]),
    (("Un Parlement pour, un pays coupé en deux", "A yes Parliament, a split country"),
     ["Au Parlement écossais, les indépendantistes sont majoritaires grâce aux Verts, mais cela ne vaut pas une majorité dans les urnes. Les <strong>sondages</strong> de l'automne 2026 donnent des résultats très serrés, et les indécis pèsent lourd. Londres s'appuie sur cette division ; Swinney répond que c'est justement aux Écossais de <strong>trancher</strong>.",
      "In the Scottish Parliament, supporters of independence have a majority thanks to the Greens, but that is not the same as a majority at the ballot box. <strong>Polls</strong> in autumn 2026 show very close results, and undecided voters carry great weight. London relies on that split; Swinney replies that it is precisely for Scots to <strong>decide</strong>."]),
  ],
  side=[
    ('fig', UK + 'ecosse-referendum-perth-2014.webp', ("Un panneau d'église avec des affiches « Yes » et « No thanks »", "A church noticeboard with “Yes” and “No thanks” posters"),
     ("Perth, 2014 : sur le panneau d'une église, le « oui » et le « non » côte à côte.", "Perth, 2014: “Yes” and “No” side by side on a church noticeboard.")),
    ('lignes', ("Indépendantistes écossais en 2026", "Scottish pro-independence parties"), [
       (("Sièges (SNP et Verts)", "Seats (SNP and Greens)"), ("73 / 129", "73 / 129"), 57, '#0b4f8a'),
       (("Voix sur les listes", "Regional list votes"), ("41 %", "41%"), 41, '#c2570f')],
       ("Élection du 7 mai 2026", "Election of 7 May 2026")),
    ('pers', UK + 'ecosse-portrait-swinney.webp', ("Portrait de John Swinney", "Portrait of John Swinney"),
     ("<b>John Swinney</b>, chef du SNP et Premier ministre, veut un référendum avant 2031", "<b>John Swinney</b>, SNP leader and First Minister, wants a referendum before 2031")),
  ],
  ret=("L'Écosse demande un référendum, mais seul Londres peut l'autoriser et il refuse.",
       "Scotland is asking for a referendum, but only London can allow it, and it refuses."),
),
dict(
  t=("Galles et Ulster : deux autres chemins", "Wales and Ulster: two other paths"),
  subs=[
    (("À Cardiff, l'autonomie d'abord", "In Cardiff, self-government first"),
     ["Au pays de Galles, Rhun ap Iorwerth a écarté tout référendum pendant ce mandat. Son parti demande d'abord <strong>plus de pouvoirs</strong> et veut une commission nationale pour lancer un débat sur l'avenir du pays. Son gouvernement est minoritaire : il doit négocier chaque budget avec d'autres partis. L'indépendance reste un <strong>objectif lointain</strong>.",
      "In Wales, Rhun ap Iorwerth has ruled out any referendum during this term. His party is asking first for <strong>more powers</strong> and wants a national commission to open a debate on the country's future. His government is a minority one, so it has to negotiate every budget with other parties. Independence remains a <strong>distant goal</strong>."]),
    (("À Belfast, une porte prévue par un traité", "In Belfast, a treaty leaves a door open"),
     ["L'Irlande du Nord a un cas à part. L'<strong>accord du Vendredi saint</strong> (1998) oblige le ministre britannique chargé de la province à organiser un vote s'il lui paraît probable qu'une majorité souhaite rejoindre la République d'Irlande, qui devrait aussi approuver. Mais aucun critère n'est fixé : c'est le <strong>ministre</strong> qui juge.",
      "Northern Ireland is a special case. The <strong>Good Friday Agreement</strong> (1998) requires the UK minister responsible for the province to call a vote if it appears likely that a majority wants to join the Republic of Ireland, which would also have to approve. But no test is set out: it is for the <strong>minister</strong> to judge."]),
    (("Une réunification débattue, pas acquise", "Unity debated, not settled"),
     ["Le Sinn Féin veut un vote d'ici 2030 et les unionistes le refusent. Le 27 décembre, Londres affirme qu'il n'y a <strong>aucune raison</strong> de penser qu'une majorité souhaite quitter le Royaume-Uni. Vingt et un élus du Congrès américain ont pourtant demandé des critères clairs, et Dublin annonce qu'il préparera plus activement la <strong>réunification</strong> en 2027.",
      "Sinn Féin wants a vote by 2030 and unionists reject it. On 27 December, London stated there is <strong>no basis</strong> to think a majority wants to leave the United Kingdom. Yet twenty-one members of the US Congress have asked for clear criteria, and Dublin says it will step up its planning for <strong>unity</strong> in 2027."]),
  ],
  side=[
    ('lignes', ("Pour le départ, selon les sondages", "Support for leaving, in polls"), [
       (("Écosse (45 % contre)", "Scotland (45% against)"), ("46 %", "46%"), 46, '#0b4f8a'),
       (("Galles (58 % contre)", "Wales (58% against)"), ("20 %", "20%"), 20, '#2b7a2e'),
       (("Ulster (48 % contre)", "NI (48% against)"), ("40 %", "40%"), 40, '#5a6b1a')],
       ("Ipsos, YouGov, Université de Liverpool, automne 2026", "Ipsos, YouGov, University of Liverpool, autumn 2026")),
    ('fig', UK + 'galles-senedd-cardiff.webp', ("Le bâtiment du Senedd et son large toit, en haut d'un escalier", "The Senedd building and its wide roof at the top of a flight of steps"),
     ("Le Senedd, le Parlement gallois, dans la baie de Cardiff.", "The Senedd, the Welsh Parliament, on Cardiff Bay.")),
  ],
  ret=("Le pays de Galles attend, tandis qu'en Irlande du Nord la voie existe mais reste entre les mains de Londres.",
       "Wales is waiting, while in Northern Ireland the path exists but remains in London's hands."),
),
dict(
  t=("L'Angleterre, la grande inconnue", "England, the unanswered question"),
  subs=[
    (("Un géant sans parlement à lui", "A giant with no parliament of its own"),
     ["L'Angleterre réunit environ <strong>84 %</strong> de la population, mais n'a pas d'assemblée propre : ses lois sont votées à Westminster, où des députés écossais peuvent se prononcer sur des sujets anglais. C'est la « question de West Lothian », posée depuis 1977. Beaucoup d'Anglais ont le sentiment d'être les <strong>oubliés</strong> de la dévolution.",
      "England has about <strong>84%</strong> of the population but no assembly of its own: its laws are passed at Westminster, where Scottish MPs can vote on English matters. This is the “West Lothian question”, raised since 1977. Many English people feel they are the <strong>forgotten ones</strong> of devolution."]),
    (("Une identité anglaise qui s'affirme", "An English identity finding a voice"),
     ["Le <strong>Brexit</strong> fut d'abord un vote anglais et gallois. À l'été 2025, des milliers de drapeaux ont été accrochés dans les rues d'Angleterre, sur fond de débat sur l'immigration. En mai 2026, le parti de Nigel Farage, Reform UK, remporte plus de 1 400 sièges de conseillers locaux. La colère contre Londres existe aussi <strong>au cœur de l'Angleterre</strong>.",
      "<strong>Brexit</strong> was first and foremost an English and Welsh vote. In summer 2025, thousands of flags were hung in English streets, against a background of debate over immigration. In May 2026, Nigel Farage's Reform UK won more than 1,400 council seats. Anger with London also exists <strong>in the heart of England</strong>."]),
    (("Reform, un nouvel acteur dans les trois pays", "Reform, a new force in all three nations"),
     ["Reform UK s'installe aussi à Édimbourg, avec 17 sièges, et à Cardiff, où ses 34 élus en font la deuxième force. Le parti écarte un nouveau référendum écossais à court terme. Chaque nation a désormais son propre paysage politique, ce qui complique la vie des grands partis <strong>britanniques</strong> et fragilise l'idée d'une seule nation.",
      "Reform UK has also entered Holyrood, with 17 seats, and the Senedd, where its 34 members make it the second-largest force. The party rules out another Scottish referendum in the near term. Each nation now has its own political landscape, which makes life harder for the <strong>British</strong> parties and weakens the idea of a single nation."]),
  ],
  side=[
    ('fig', UK + 'anglaise-southrepps-saint-georges-2.webp', ("Le drapeau anglais, croix rouge sur fond blanc, flotte sous un ciel gris", "The English flag, a red cross on white, flying under a grey sky"),
     ("La croix de Saint-Georges, drapeau de l'Angleterre, à Southrepps (Norfolk).", "St George's cross, the flag of England, in Southrepps (Norfolk).")),
    ('lignes', ("Rester dans l'UE en 2016", "Remain vote in 2016"), [
       (("Écosse", "Scotland"), ("62 %", "62%"), 62, '#0b4f8a'),
       (("Irlande du Nord", "Northern Ireland"), ("56 %", "56%"), 56, '#5a6b1a'),
       (("Pays de Galles", "Wales"), ("47 %", "47%"), 47, '#2b7a2e'),
       (("Angleterre", "England"), ("47 %", "47%"), 47, '#b0306a')],
       ("Référendum du 23 juin 2016", "Referendum of 23 June 2016")),
  ],
  ret=("La désunion n'oppose pas seulement les nations à Londres : elle traverse aussi l'Angleterre.",
       "Disunity is not only the nations against London: it also runs through England."),
),
dict(
  t=("L'argent, le nerf de l'Union", "Money, the sinews of the Union"),
  subs=[
    (("Une enveloppe qui vient de Londres", "A budget that comes from London"),
     ["Les gouvernements autonomes vivent surtout d'une dotation de Londres, calculée par la <strong>formule Barnett</strong> : quand l'Angleterre reçoit plus pour le logement ou la santé, les trois nations touchent leur part. Cet argent commun est un argument fort pour l'Union, mais Farage a jugé la formule dépassée, et elle nourrit des <strong>rancœurs</strong> des deux côtés.",
      "The devolved governments live mainly on a grant from London, worked out by the <strong>Barnett formula</strong>: when England gets more for housing or health, the three nations receive their share. This shared money is a strong argument for the Union, but Farage has called the formula out of date, and it feeds <strong>resentment</strong> on both sides."]),
    (("Le déficit écossais, argument unioniste", "Scotland's deficit, a unionist case"),
     ["Les comptes officiels montrent en Écosse un <strong>déficit</strong> bien plus élevé que la moyenne britannique. Pour les unionistes, l'indépendance signifierait donc impôts en hausse ou dépenses réduites. Les indépendantistes répondent que ces chiffres reflètent des choix faits à Londres et ne disent rien d'une Écosse qui ferait les siens : le débat n'est <strong>pas tranché</strong>.",
      "Official accounts show a <strong>deficit</strong> in Scotland far higher than the UK average. For unionists, independence would therefore mean higher taxes or lower spending. Nationalists answer that these figures reflect choices made in London and say nothing about a Scotland making its own: the argument is <strong>not settled</strong>."]),
    (("Des gouvernements sous pression", "Governments under strain"),
     ["L'Irlande du Nord a vécu sans budget depuis avril, avec des ministères limités à 95 % des dépenses de l'année précédente. Le 22 décembre, ses partis acceptent une offre de Londres d'environ <strong>1,5 milliard de livres</strong> sur trois ans. À Cardiff, Plaid Cymru obtient l'abstention du Labour avec 200 millions de plus. Sans argent, l'autonomie reste <strong>limitée</strong>.",
      "Northern Ireland had no budget from April, with departments capped at 95% of the previous year's spending. On 22 December, its parties accepted an offer from London of about <strong>£1.5 billion</strong> over three years. In Cardiff, Plaid Cymru secured Labour's abstention with £200 million more. Without money, self-government stays <strong>limited</strong>."]),
  ],
  side=[
    ('lignes', ("Déficit en 2025-2026, en % du PIB", "Deficit in 2025-26, % of GDP"), [
       (("Écosse", "Scotland"), ("10,9 %", "10.9%"), 100, '#b3282d'),
       (("Royaume-Uni entier", "UK as a whole"), ("4,2 %", "4.2%"), 39, '#1f4e96')],
       ("Comptes officiels écossais (GERS), août 2026", "Scottish official accounts (GERS), August 2026")),
    ('fig', UK + 'irlande-nord-stormont.webp', ("Le grand bâtiment blanc de Stormont au-dessus d'arbres", "The large white Stormont building above trees"),
     ("Stormont, à Belfast, siège de l'Assemblée et du gouvernement d'Irlande du Nord, qui doivent encore voter un budget pluriannuel.", "Stormont, in Belfast, home of the Northern Ireland Assembly and government, which still have to pass a multi-year budget.")),
  ],
  ret=("L'argent de Londres attache les nations à l'Union, mais il est aussi une source permanente de conflit.",
       "Money from London ties the nations to the Union, but it is also a constant source of conflict."),
),
dict(
  t=("Londres répond : et maintenant ?", "London's answer, and what next?"),
  subs=[
    (("Plus de pouvoirs plutôt qu'un référendum", "More power instead of a referendum"),
     ["Le 17 décembre, Burnham présente son plan de dix ans, <strong>« Hope for Britain »</strong>. Il promet des pouvoirs à toutes les régions anglaises d'ici 2028 et remplacerait la Chambre des lords par un <strong>Sénat des nations et des régions</strong>. Le texte ne touche pas aux institutions écossaises, galloises et nord-irlandaises, qui se plaignent de ne pas avoir été consultées.",
      "On 17 December, Burnham unveiled his ten-year plan, <strong>“Hope for Britain”</strong>. It promises powers for every English region by 2028 and would replace the House of Lords with a <strong>Senate of the Nations and Regions</strong>. The text leaves the Scottish, Welsh and Northern Irish institutions untouched, and they complain they were not consulted."]),
    (("L'Europe, un argument à double tranchant", "Europe cuts both ways"),
     ["Les nationalistes écossais lient l'indépendance au retour dans l'Union européenne. Or Burnham veut lui-même s'en rapprocher, et cela pourrait aider l'Union : selon <strong>Ipsos</strong>, 43 % des indécis écossais disent qu'un retour du Royaume-Uni dans l'UE les pousserait à voter non, contre 13 % qui iraient vers le oui. L'Europe peut <strong>recoller</strong> comme diviser.",
      "Scottish nationalists link independence to rejoining the European Union. But Burnham himself wants closer ties, which could help the Union: according to <strong>Ipsos</strong>, 43% of undecided Scots say the UK rejoining the EU would make them more likely to vote No, against 13% who would lean to Yes. Europe can <strong>mend</strong> as well as divide."]),
    (("Trois issues possibles d'ici 2031", "Three possible outcomes by 2031"),
     ["La première : une Union réformée, avec plus de pouvoirs, calme les tensions. La deuxième : Londres refuse toujours, et les indépendantistes font de chaque élection un <strong>vote de confiance</strong>. La troisième : les prochaines législatives, attendues au plus tard en 2029, changent la donne à Westminster. Aucune n'est certaine, mais le <strong>statu quo</strong> se défend de moins en moins facilement.",
      "First, a reformed Union with more powers eases tensions. Second, London keeps saying no, and nationalists turn every election into a <strong>vote of confidence</strong>. Third, the next general election, due by 2029, changes the picture at Westminster. None is certain, but the <strong>status quo</strong> is becoming harder to defend."]),
  ],
  side=[
    ('fig', A + 'uk-burnham-hope-for-britain-plan-decennal-2026.webp', ("Andy Burnham présente un livret intitulé « Hope for Britain »", "Andy Burnham holding up a booklet titled “Hope for Britain”"),
     ("17 décembre 2026 : Andy Burnham présente son plan « Hope for Britain ».", "17 December 2026: Andy Burnham presents his “Hope for Britain” plan.")),
    ('texte', ("Les prochaines échéances", "Dates to watch"), [
       ("<b>Début 2027</b> : Dublin présente ses projets sur l'unité", "<b>Early 2027</b>: Dublin sets out its plans on unity"),
       ("<b>Mai 2027</b> : élection de l'Assemblée d'Irlande du Nord", "<b>May 2027</b>: Northern Ireland Assembly election"),
       ("<b>2029</b> au plus tard : législatives britanniques", "<b>2029</b> at the latest: UK general election")],
       ("Calendrier connu fin décembre 2026", "Calendar as known in late December 2026")),
  ],
  ret=("Londres veut répondre par plus de pouvoirs locaux ; les indépendantistes, eux, réclament le droit de choisir.",
       "London wants to answer with more local power; the nationalists are asking for the right to choose."),
),
]

MOTS = [
    ('the Union', "l'Union (le Royaume-Uni)"), ('devolution', 'la dévolution'),
    ('a break-up', 'un éclatement'), ('self-determination', "l'autodétermination"),
    ('to grant a referendum', 'accorder un référendum'), ('a border poll', 'un référendum sur la frontière'),
    ('a mandate', 'un mandat'), ('to secede', 'faire sécession'),
    ('the block grant', 'la dotation globale'), ('power-sharing', 'le partage du pouvoir'),
]

ARTICLE = dict(
  href=A.replace('images/', 'articles/') + 'uk-first-ministers-independence-cardiff-2026.html',
  img=A + 'uk-first-ministers-independence-cardiff-2026.webp',
  alt=("Les portraits des Premiers ministres gallois, nord-irlandais et écossais côte à côte", "Portraits of the Welsh, Northern Irish and Scottish First Ministers side by side"),
  meta=('Royaume-Uni · septembre 2026', 'United Kingdom · September 2026'),
  titre=("Indépendance : les First Ministers d'Écosse, de Galles et d'Irlande du Nord réunis à Cardiff", "Independence: the First Ministers of Scotland, Wales and Northern Ireland meet in Cardiff"),
  resume=("Le 14 septembre, trois partis <strong>indépendantistes</strong> signent un accord commun et Downing Street referme la porte à un nouveau <strong>référendum</strong>.",
          "On 14 September, three <strong>pro-independence</strong> parties sign a joint agreement and Downing Street shuts the door on a new <strong>referendum</strong>."),
)

SOURCES = [
  (('27 déc. 2026', '27 Dec 2026'), 'RTÉ', '#fbe7e3', '#a3321f',
   ("Londres ne voit <strong>aucune raison</strong> d'organiser un référendum sur la frontière irlandaise.", "London sees <strong>no basis</strong> for holding an Irish border poll."),
   'https://www.rte.ie/news/politics/2026/1227/1604110-border-poll-northern-ireland/',
   ("RTÉ : la position de Londres (en anglais)", "RTÉ: London's position")),
  (('15 déc. 2026', '15 Dec 2026'), 'Ipsos', '#e3ebf8', '#1f4e96',
   ("Un retour dans l'<strong>UE</strong> pourrait pousser les indécis écossais à rester dans l'Union.", "Rejoining the <strong>EU</strong> could push undecided Scots towards staying in the Union."),
   'https://www.ipsos.com/en-uk/node/1089871',
   ("Ipsos : l'Écosse, l'Europe et l'Union (en anglais)", 'Ipsos: Scotland, Europe and the Union')),
  (('18 déc. 2026', '18 Dec 2026'), 'IfG', '#e3f3e8', '#15803d',
   ("Sept leçons du plan <strong>« Hope for Britain »</strong>, dont son effet sur les trois nations.", "Seven takeaways from <strong>“Hope for Britain”</strong>, including its effect on the three nations."),
   'https://www.instituteforgovernment.org.uk/comment/andy-burnham-hope-britain-plan-seven-takeaways',
   ('Institute for Government (en anglais)', 'Institute for Government')),
]
