"""Cours complet « Les partis et les élections » (fiche 08 du Royaume-Uni), contenu bilingue (fr, en).

Construit par `python3 outils/civi-express/cours/bati.py partis_uk`. Notes de vérification : voir CLAUDE.md.
Périmètre : la naissance du Labour, le scrutin majoritaire à un tour et ses effets, le référendum de 2011, le vote qui ne suit plus la classe (« mur rouge »), la fragmentation de 2026, les réformes en discussion.
Ne reprend pas la fusion des pouvoirs ni la chute d'un Premier ministre (05), la clause IV et 1997 (04), le SNP (09), le référendum de 2016 (13) ni l'immigration (18).
"""
IM = 'images/'
A = '../../../../actualites/en/images/'

META = dict(fichier='les-partis-et-les-elections', dossier='royaume-uni',
  titre=("Les partis et les élections · Civilisation anglophone", "Parties and elections · English-speaking civilisation"),
  og="Les partis et les élections", photo=IM + 'partis-bureau-de-vote-2024-2.webp', pays='Royaume-Uni', accent='#0f6e7a', gauche=4,
  desc=("Cours complet sur les partis et les élections au Royaume-Uni : la naissance du Labour, le scrutin majoritaire, le référendum de 2011, "
        "le mur rouge, Reform UK et la fragmentation de 2026, avec 10 mots pour ta copie. En français et en anglais."))

HERO = dict(h1size=62,
  kick=('Civilisation anglophone · Royaume-Uni · Fiche 08', 'Civilisation · United Kingdom · Fiche 08'),
  h1=("Les partis et les élections", 'Parties and elections'),
  chapo=("Depuis un siècle, deux partis dominent la vie politique britannique, les conservateurs et les travaillistes, que protège le <strong>scrutin majoritaire à un tour</strong> : le candidat arrivé en tête dans une circonscription gagne le siège, même sans majorité. Ce système donne des gouvernements stables, mais il déforme les voix : en 2024, un parti à 34 % des suffrages a obtenu presque les deux tiers des sièges. Avec la montée de Reform UK et des Verts, ce bipartisme se fissure.",
         "For a century two parties have dominated British political life, the Conservatives and Labour, protected by the <strong>first-past-the-post</strong> voting system: the candidate who comes first in a constituency wins the seat, even without a majority. This system produces stable governments, but it distorts votes: in 2024 a party on 34% of the vote won almost two thirds of the seats. With the rise of Reform UK and the Greens, this two-party system is cracking."),
  quote=("« Les coalitions, même victorieuses, ont toujours découvert que leur triomphe était bref. Cela aussi, je le sais : l'Angleterre n'aime pas les <span style=\"white-space: nowrap\">coalitions. »</span>",
         "“Coalitions, although successful, have always found this, that their triumph has been brief. This too I know, that England does not love <span style=\"white-space: nowrap\">coalitions.”</span>"),
  qsrc=("Benjamin Disraeli, chancelier de l'Échiquier, Chambre des communes, 16 décembre 1852 (traduit)", "Benjamin Disraeli, Chancellor of the Exchequer, House of Commons, 16 December 1852"),
  img=IM + 'partis-bureau-de-vote-2024.webp', pos='50% 45%',
  alt=("Un panneau « Polling Station » fixé devant un bureau de vote, le jour d'une élection", "A “Polling Station” sign fixed outside a polling station on election day"),
  cap=("Hull, 4 juillet 2024 : un panneau « Polling Station » signale un bureau de vote de Holderness Road, le jour des élections législatives.", "Hull, 4 July 2024: a “Polling Station” sign marks a polling station on Holderness Road, on general election day."),
  ess=(("L'essentiel en 3 idées", 'The key points in 3 ideas'), [
    (("Deux partis, nés de deux classes", "Two parties, born of two classes"), ("Le Labour naît en 1900 des syndicats et remplace les libéraux : depuis 1945, seuls des conservateurs ou des travaillistes ont été Premiers ministres.", "Labour is born in 1900 from the unions and replaces the Liberals: since 1945 only Conservatives or Labour have been Prime Ministers.")),
    (("Un scrutin qui déforme les voix", "A voting system that distorts votes"), ("Un seul tour, un seul vainqueur par circonscription : on peut gagner le plus de sièges sans avoir le plus de voix, et les petits partis sont écrasés.", "One round, one winner per constituency: a party can win the most seats without the most votes, and small parties are crushed.")),
    (("Un bipartisme qui se fissure", "A two-party system that is cracking"), ("Brexit, « mur rouge », Reform UK et Verts : en 2026, cinq partis dépassent 10 % dans les sondages, et la question du mode de scrutin revient.", "Brexit, the “Red Wall”, Reform UK and the Greens: in 2026 five parties poll above 10%, and the question of the voting system is back.")),
  ]),
)

CHAPS = [
dict(
  t=("Deux partis, nés de deux classes", "Two parties, born of two classes"),
  subs=[
    (("Le Labour naît des syndicats en 1900", "Labour is born from the unions in 1900"),
     ["Le <strong>Labour</strong> naît le 27 février 1900 à Londres, quand des syndicats et des socialistes fondent un comité pour faire élire des ouvriers au Parlement. Un événement le pousse : en 1901, les Lords jugent qu'un syndicat peut être poursuivi, après la grève des cheminots de <strong>Taff Vale</strong>, et la compagnie obtient des dommages-intérêts. Les adhésions affluent, et le comité devient le Parti travailliste après 1906.",
      "<strong>Labour</strong> is born on 27 February 1900 in London, when trade unions and socialists found a committee to get working men elected to Parliament. One event spurs it on: in 1901 the Lords rule that a union can be sued, following the <strong>Taff Vale</strong> railway strike, and the company wins damages. Membership floods in, and the committee becomes the Labour Party after the 1906 election."]),
    (("Le Labour remplace les libéraux et gouverne dès 1924", "Labour replaces the Liberals and governs from 1924"),
     ["Le Labour progresse aux dépens des libéraux, divisés après la Première Guerre mondiale. Le 22 janvier 1924, <strong>Ramsay MacDonald</strong> devient le premier Premier ministre travailliste, à la tête d'un gouvernement minoritaire qui ne dure que quelques mois. Cette première expérience prouve que la gauche ouvrière peut gouverner, et elle installe le Labour comme l'adversaire naturel des conservateurs.",
      "Labour gains ground at the expense of the Liberals, divided after the First World War. On 22 January 1924 <strong>Ramsay MacDonald</strong> becomes the first Labour Prime Minister, at the head of a minority government that lasts only a few months. This first experience proves that the working-class left can govern, and it sets Labour up as the natural opponent of the Conservatives."]),
    (("Depuis 1945, seuls deux partis ont dirigé le pays", "Since 1945, only two parties have led the country"),
     ["Depuis la Seconde Guerre mondiale, tous les Premiers ministres ont été conservateurs ou travaillistes, même pendant la coalition de 2010, où le libéral-démocrate Nick Clegg n'était que vice-Premier ministre. Les deux partis alternent, chacun avec ses bastions : les conservateurs dans le Sud rural, le Labour dans le Nord industriel. Cette <strong>alternance</strong> a longtemps semblé la règle.",
      "Since the Second World War every Prime Minister has been a Conservative or from Labour, even during the 2010 coalition, in which the Liberal Democrat Nick Clegg was only Deputy Prime Minister. The two parties alternate, each with its strongholds: the Conservatives in the countryside and the South, Labour in the industrial cities of the North. This <strong>alternation</strong> long seemed the rule."]),
  ],
  side=[
    ('fig', IM + 'partis-keir-hardie-2.webp', ("Portrait en noir et blanc d'un homme âgé à la longue barbe blanche, en veston et nœud papillon", "Black-and-white portrait of an elderly man with a long white beard, in a jacket and bow tie"),
       ("Portrait de 1909 : Keir Hardie, l'un des fondateurs du Labour, premier chef de ses députés aux Communes.", "1909 portrait: Keir Hardie, one of the founders of Labour, the first leader of its MPs in the Commons.")),
    ('pers', IM + 'partis-portrait-hardie.webp', ("Portrait de Keir Hardie", "Portrait of Keir Hardie"),
       ("<b>Keir Hardie</b>, mineur devenu député de Merthyr Tydfil en 1900", "<b>Keir Hardie</b>, a miner turned MP for Merthyr Tydfil in 1900")),
    ('texte', ("Une première percée en 1906", "A first breakthrough in 1906"),
       [("Aux élections de 1906, le nouveau parti envoie <b>29 députés</b> aux Communes.", "At the 1906 election the new party sends <b>29 MPs</b> to the Commons.")],
       ("Parlement britannique", "UK Parliament")),
  ],
  ret=("Le Labour naît des syndicats en 1900 et prend la place des libéraux : depuis 1945, deux partis seulement ont gouverné.",
       "Labour is born of the unions in 1900 and takes the Liberals' place: since 1945 only two parties have governed."),
),
dict(
  t=("Le scrutin majoritaire : des sièges sans rapport avec les voix", "First past the post: seats unrelated to votes"),
  subs=[
    (("Un seul tour, un seul vainqueur par circonscription", "One round, one winner per constituency"),
     ["Le pays est découpé en 650 <strong>circonscriptions</strong>, qui élisent chacune un député. Le candidat qui arrive en tête gagne le siège, même avec une minorité des voix : c'est le <strong>scrutin majoritaire à un tour</strong>, ou <em>first past the post</em>. Les voix données aux candidats battus ne comptent plus, ce qui pousse les électeurs au <strong>vote utile</strong> et donne aux partis des sièges acquis d'avance.",
      "The country is divided into 650 <strong>constituencies</strong>, each electing one MP. The candidate who comes first wins the seat, even with only a minority of the votes: this is the <strong>first-past-the-post</strong> system, with a single round of voting. Votes cast for defeated candidates count for nothing afterwards, which pushes voters towards <strong>tactical voting</strong> and gives parties safe seats they can count on."]),
    (("En 1951, le parti qui a le moins de voix gagne", "In 1951 the party with fewer votes wins"),
     ["Le scrutin peut donner la victoire au parti qui a le <strong>moins de voix</strong>. En 1951, les conservateurs obtiennent 48,0 % des suffrages et 321 sièges, tandis que les travaillistes, avec 48,8 %, n'en ont que 295. Churchill redevient Premier ministre sans avoir recueilli le plus de voix. Le cas est rare, mais il rappelle que le système ne compte pas les voix : il compte les <strong>circonscriptions</strong> gagnées.",
      "The system can give victory to the party with <strong>fewer votes</strong>. In 1951 the Conservatives win 48.0% of the vote and 321 seats, while Labour, with 48.8%, gets only 295. Winston Churchill returns as Prime Minister without having won the most votes. The case is rare, but it shows that the system does not count votes: it counts the <strong>constituencies</strong> each party wins."]),
    (("En 2024, un tiers des voix donne près des deux tiers des sièges", "In 2024, a third of the votes gives nearly two thirds of the seats"),
     ["Le 4 juillet 2024, le Labour remporte 411 sièges sur 650 avec 33,7 % des voix, soit <strong>63 % des sièges</strong>. Les libéraux-démocrates obtiennent 72 sièges avec 12,2 %, mais Reform UK, avec 14,3 %, n'en gagne que cinq. Ses voix sont <strong>dispersées</strong> dans tout le pays, quand celles des libéraux-démocrates sont concentrées dans quelques circonscriptions. La participation est d'environ 60 % des inscrits.",
      "On 4 July 2024 Labour wins 411 of 650 seats with 33.7% of the vote, or <strong>63% of the seats</strong>. The Liberal Democrats get 72 seats with 12.2%, but Reform UK, with 14.3%, wins only five. Its votes are <strong>scattered</strong> across the country, while the Liberal Democrats' are concentrated in a few constituencies. Turnout is about 60% of registered voters."]),
  ],
  side=[
    ('lignes', ("Voix des deux grands partis", "Share of votes for the two big parties"),
       [(("1951", "1951"), ("96,8 %", "96.8%"), 97, '#9db4de'), (("2024", "2024"), ("57,4 %", "57.4%"), 57, '#0f6e7a')],
       ("Bibliothèque des Communes", "House of Commons Library")),
    ('texte', ("Combien de voix pour un siège ?", "How many votes for one seat?"),
       [("En 2024, il faut environ <b>820 000 voix</b> pour élire un député Reform, et moins de <b>50 000</b> pour un libéral-démocrate.", "In 2024 it takes about <b>820,000 votes</b> to elect a Reform MP, and fewer than <b>50,000</b> for a Liberal Democrat.")],
       ("Calcul d'après les résultats officiels", "Calculated from official results")),
    ('texte', ("Un siège sans suspense", "A seat without suspense"),
       [("Dans un <b>siège acquis d'avance</b> (<em>safe seat</em>), le même parti gagne élection après élection : la campagne s'y joue peu.", "In a <b>safe seat</b>, the same party wins election after election: the campaign matters little there.")],
       ("Vocabulaire électoral", "Electoral vocabulary")),
  ],
  ret=("Le scrutin majoritaire compte les circonscriptions, pas les voix : il avantage les grands partis et écrase les petits.",
       "First past the post counts constituencies, not votes: it favours big parties and crushes small ones."),
),
dict(
  t=("Le référendum de 2011 : le non au vote alternatif", "The 2011 referendum: the “no” to the alternative vote"),
  subs=[
    (("Les petits partis réclament une réforme depuis longtemps", "Small parties have long demanded reform"),
     ["Les petits partis sont les premières victimes du système. En 1983, l'alliance des sociaux-démocrates et des libéraux recueille <strong>25,4 %</strong> des voix, mais n'obtient que 23 sièges. En 1998, la commission présidée par le libéral Lord Jenkins propose un système mixte, le « vote alternatif plus ». Le Labour avait promis un référendum dans son programme de 1997, mais le gouvernement ne donne <strong>aucune suite</strong> à cette idée.",
      "Small parties are the system's first victims. In 1983 the alliance of Social Democrats and Liberals wins <strong>25.4%</strong> of the vote, but only 23 seats. In 1998 the commission chaired by the Liberal Lord Jenkins proposes a mixed system, the “alternative vote plus”. Labour had promised a referendum in its 1997 manifesto, but the government takes <strong>no action</strong> on the idea."]),
    (("En 2010, une coalition ouvre la porte à un vote", "In 2010, a coalition opens the door to a vote"),
     ["En mai 2010, aucun parti n'a la majorité, et les conservateurs de David Cameron s'allient aux libéraux-démocrates de <strong>Nick Clegg</strong>. Ces derniers voulaient la proportionnelle, mais ils obtiennent seulement un référendum sur le vote alternatif, système où l'électeur classe les candidats par ordre de préférence. Clegg lui-même le qualifie de « petit compromis misérable », mais il fait campagne pour le oui.",
      "In May 2010 no party has a majority, and David Cameron's Conservatives ally with <strong>Nick Clegg</strong>'s Liberal Democrats. The latter wanted proportional representation, but they only obtain a referendum on the alternative vote, a system in which the voter ranks candidates in order of preference. Clegg himself calls it a “miserable little compromise”, but he campaigns for a yes vote."]),
    (("Le 5 mai 2011, les Britanniques disent non", "On 5 May 2011, Britons say no"),
     ["Le 5 mai 2011, les électeurs rejettent le vote alternatif par <strong>67,9 %</strong> contre 32,1 %. La participation n'atteint que 42 %, et seules dix zones de vote sur 440 disent oui, notamment à Londres, à Oxford, à Cambridge et dans deux quartiers d'Édimbourg et de Glasgow. Le résultat clôt la question pour une génération : aucun grand parti ne propose depuis de changer le mode de scrutin des élections législatives.",
      "On 5 May 2011 voters reject the alternative vote by <strong>67.9%</strong> to 32.1%. Turnout reaches only 42%, and just ten of 440 voting areas say yes, notably in London, Oxford, Cambridge and two parts of Edinburgh and Glasgow. The result closes the question for a generation: no major party has since proposed changing the voting system for general elections."]),
  ],
  side=[
    ('fig', IM + 'partis-vote-alternatif-2011.webp', ("Un bulletin de référendum, coché « oui » à la question sur le vote alternatif, posé sur une table", "A referendum ballot paper, ticked “yes” to the question on the alternative vote, lying on a table"),
       ("Londres, avril 2011 : un bulletin du référendum sur le mode de scrutin, coché « oui » au vote alternatif.", "London, April 2011: a ballot paper from the voting system referendum, ticked “yes” to the alternative vote.")),
    ('pers', IM + 'partis-portrait-clegg.webp', ("Portrait de Nick Clegg", "Portrait of Nick Clegg"),
       ("<b>Nick Clegg</b>, chef des libéraux-démocrates de 2007 à 2015", "<b>Nick Clegg</b>, Liberal Democrat leader from 2007 to 2015")),
    ('texte', ("Un rare référendum national", "A rare national referendum"),
       [("Avant 2011, un seul référendum avait été organisé dans tout le Royaume-Uni : celui de <b>1975</b> sur l'appartenance à la Communauté européenne.", "Before 2011 only one referendum had been held across the whole United Kingdom: the <b>1975</b> vote on membership of the European Community.")],
       ("Parlement britannique", "UK Parliament")),
  ],
  ret=("Le référendum de 2011 a tranché : le Royaume-Uni garde le scrutin majoritaire, et le débat est resté clos.",
       "The 2011 referendum settled it: the United Kingdom keeps first past the post, and the debate has stayed shut."),
),
dict(
  t=("Un vote qui ne suit plus la classe sociale", "A vote that no longer follows social class"),
  subs=[
    (("Pendant un siècle, le vote suit la classe sociale", "For a century, voting follows social class"),
     ["Pendant près de cent ans, le vote britannique suit la <strong>classe sociale</strong> : les ouvriers votent travailliste, les cadres et les propriétaires conservateur. Cette règle a protégé les deux partis, car leurs électeurs ne changeaient presque jamais d'avis. Elle a aussi fait des régions industrielles du Nord de l'Angleterre et des Midlands de véritables <strong>bastions</strong>, que l'on appellera le « mur rouge ».",
      "For nearly a hundred years British voting follows <strong>social class</strong>: workers vote Labour, managers and owners Conservative. This rule protected the two parties, because their voters almost never changed their minds. It also turned the industrial regions of Northern England and the Midlands into genuine <strong>strongholds</strong>, later called the “Red Wall”."]),
    (("En 2019, le « mur rouge » passe aux conservateurs", "In 2019 the “Red Wall” goes Conservative"),
     ["Le 12 décembre 2019, Boris Johnson gagne l'élection sur le slogan « <strong>Get Brexit Done</strong> » (« réalisons le Brexit »). Les conservateurs prennent au Labour des dizaines de sièges ouvriers du Nord et des Midlands, qui avaient voté pour la sortie de l'Union en 2016. Selon l'institut Ipsos, ils devancent même le Labour dans les catégories ouvrières, ce qui était <strong>inimaginable</strong> trente ans plus tôt.",
      "On 12 December 2019 Boris Johnson wins the election on the slogan “<strong>Get Brexit Done</strong>”. The Conservatives take from Labour dozens of working-class seats in the North and the Midlands, which had voted to leave the Union in 2016. According to the Ipsos institute, they even lead Labour among working-class categories, which would have been <strong>unimaginable</strong> thirty years earlier."]),
    (("En 2024, le Labour regagne le Nord, sans enthousiasme", "In 2024 Labour wins back the North, without enthusiasm"),
     ["Le 4 juillet 2024, <strong>Keir Starmer</strong> reprend au Labour la plupart de ces sièges, mais sa victoire repose sur le rejet des conservateurs plus que sur l'adhésion à son programme. Beaucoup d'électeurs s'abstiennent, et ceux qui votent se tournent vers de nombreux partis. Le vote ne suit plus la classe, mais l'<strong>âge</strong>, le diplôme et le Brexit, ce qui rend les résultats beaucoup plus <strong>imprévisibles</strong>.",
      "On 4 July 2024 <strong>Keir Starmer</strong> wins back most of these seats for Labour, but his victory rests on rejection of the Conservatives more than on support for his programme. Many voters stay at home, and those who vote turn to many parties. Voting no longer follows class but <strong>age</strong>, education and Brexit, which makes results far more <strong>unpredictable</strong>."]),
  ],
  side=[
    ('fig', IM + 'partis-johnson-2019.webp', ("Boris Johnson parlant à un pupitre portant les armes royales, devant la porte noire de Downing Street", "Boris Johnson speaking at a lectern bearing the royal arms, in front of the black door of Downing Street"),
       ("Londres, 13 décembre 2019 : Boris Johnson s'exprime devant Downing Street, au lendemain de sa victoire.", "London, 13 December 2019: Boris Johnson speaks outside Downing Street, the day after his victory.")),
    ('pers', IM + 'partis-portrait-johnson.webp', ("Portrait de Boris Johnson", "Portrait of Boris Johnson"),
       ("<b>Boris Johnson</b>, Premier ministre conservateur de 2019 à 2022", "<b>Boris Johnson</b>, Conservative Prime Minister from 2019 to 2022")),
    ('texte', ("Une large majorité en 2019", "A large majority in 2019"),
       [("En 2019, Johnson obtient une majorité de <b>80 sièges</b>, la plus forte pour les conservateurs depuis 1987.", "In 2019 Johnson wins a majority of <b>80 seats</b>, the largest for the Conservatives since 1987.")],
       ("Parlement britannique", "UK Parliament")),
  ],
  ret=("Le vote ne suit plus la classe : le « mur rouge » a changé de camp en 2019, puis les électeurs se sont dispersés.",
       "Voting no longer follows class: the “Red Wall” changed sides in 2019, then voters scattered."),
),
dict(
  t=("La fragmentation : de deux partis à cinq", "Fragmentation: from two parties to five"),
  subs=[
    (("UKIP puis Reform : un parti qui perce sans sièges", "UKIP then Reform: a party that breaks through without seats"),
     ["Un parti peut devenir populaire sans avoir d'élus. En 2015, le <strong>UKIP</strong> de Nigel Farage recueille 12,6 % des voix, le troisième score du pays, mais n'obtient qu'un siège. Neuf ans plus tard, son successeur, <strong>Reform UK</strong>, fait 14,3 % des voix en 2024 pour cinq sièges. Farage, cette fois, est élu député, et il utilise ce score pour imposer l'immigration et le Brexit dans le débat, sans attendre une réforme du scrutin.",
      "A party can become popular without having elected members. In 2015 Nigel Farage's <strong>UKIP</strong> wins 12.6% of the vote, the country's third-best score, but only one seat. Nine years later its successor, <strong>Reform UK</strong>, takes 14.3% of the vote in 2024 for five seats. Farage, this time, is elected an MP, and he uses the score to press immigration and Brexit into the debate, without waiting for a reform of the voting system."]),
    (("Le 7 mai 2026, les élections locales bouleversent la carte", "On 7 May 2026, the local elections upend the map"),
     ["Les élections locales du 7 mai 2026 sont un séisme : Reform UK gagne environ <strong>1 450 sièges</strong> de conseillers, les Verts 441, tandis que le Labour en perd près de 1 500 et les conservateurs 563. Dans 385 quartiers, le vainqueur l'emporte avec moins d'un tiers des voix, contre 22 en 2022. À Wakefield, Reform obtient 39,1 % des voix et <strong>92,1 % des sièges</strong>.",
      "The local elections of 7 May 2026 are an earthquake: Reform UK wins about <strong>1,450 council seats</strong>, the Greens 441, while Labour loses nearly 1,500 and the Conservatives 563. In 385 wards the winner takes the seat with less than a third of the vote, against only 22 in 2022. In Wakefield Reform wins 39.1% of the vote and <strong>92.1% of the seats</strong>, a striking gap."]),
    (("En décembre 2026, cinq partis comptent", "In December 2026, five parties count"),
     ["Les sondages de décembre 2026 montrent que <strong>cinq partis</strong> dépassent 10 % des intentions de vote, ce qui n'était jamais arrivé. Le 15 janvier 2026, le conservateur Robert Jenrick, renvoyé du gouvernement fantôme par Kemi Badenoch, rejoint Reform UK le jour même. Le Labour, devancé par Reform de janvier à juillet, repasse en tête en août, après l'arrivée d'Andy Burnham à Downing Street.",
      "The December 2026 polls show that <strong>five parties</strong> top 10% of voting intentions, which has never happened before. On 15 January 2026 the Conservative Robert Jenrick, dismissed from the shadow cabinet by Kemi Badenoch, joins Reform UK the same day. Labour, overtaken by Reform from January to July, is back in front in August, after Andy Burnham's arrival in Downing Street."]),
  ],
  side=[
    ('fig', IM + 'partis-farage-2024-2.webp', ("Nigel Farage, en veste blanche rayée, les bras ouverts devant un fond noir", "Nigel Farage, in a white striped jacket, arms open against a black background"),
       ("Trago Mills (Devon), 24 juin 2024 : Nigel Farage, chef de Reform UK, sur la scène d'un meeting de campagne.", "Trago Mills (Devon), 24 June 2024: Nigel Farage, leader of Reform UK, on the stage of a campaign rally.")),
    ('pers', IM + 'asile-portrait-farage.webp', ("Portrait de Nigel Farage", "Portrait of Nigel Farage"),
       ("<b>Nigel Farage</b>, chef de Reform UK, député depuis 2024", "<b>Nigel Farage</b>, leader of Reform UK, MP since 2024")),
    ('lignes', ("Sondage, décembre 2026", "Poll, December 2026"),
       [(("Labour", "Labour"), ("26 %", "26%"), 100, '#0f6e7a'), (("Conservateurs", "Conservatives"), ("22 %", "22%"), 85, '#9db4de'), (("Reform UK", "Reform UK"), ("20 %", "20%"), 77, '#9db4de')],
       ("YouGov · LD 13 %, Verts 10 %", "YouGov · LD 13%, Greens 10%")),
  ],
  ret=("Le scrutin majoritaire protège le bipartisme, mais plus les électeurs : en 2026, cinq partis comptent.",
       "First past the post still protects the two-party system, but voters no longer do: in 2026, five parties count."),
),
dict(
  t=("Quel système électoral demain ?", "Which electoral system tomorrow?"),
  subs=[
    (("Ailleurs au Royaume-Uni, on vote à la proportionnelle", "Elsewhere in the UK, voting is proportional"),
     ["Le scrutin majoritaire n'est pas le seul en vigueur : l'Écosse et le pays de Galles élisent leur parlement avec une dose de <strong>proportionnelle</strong>, et le Senedd gallois a été élu en mai 2026, pour la première fois, à la proportionnelle de listes fermées. Ces expériences nourrissent l'argument des réformateurs : les électeurs savent déjà voter avec des règles plus justes, mais la <strong>Chambre des communes</strong> n'est pas concernée.",
      "First past the post is not the only system in force: Scotland and Wales elect their parliaments with a dose of <strong>proportional representation</strong>, and the Welsh Senedd was elected in May 2026, for the first time, by closed-list proportional representation. These experiences feed the reformers' case: voters already know how to vote under fairer rules, but the <strong>House of Commons</strong> is not affected."]),
    (("Le vote à 16 ans : un changement déjà en route", "Votes at 16: a change already under way"),
     ["La réforme déjà engagée est ailleurs : l'abaissement de l'âge du vote à <strong>16 ans</strong> pour toutes les élections du Royaume-Uni. Le projet de loi, déposé en février 2026, est voté par les Communes, puis transmis aux Lords début septembre. Les conservateurs s'y opposent, en faisant valoir que l'âge de la majorité reste 18 ans pour d'autres droits. Le texte étend le <strong>corps électoral</strong> et change aussi les règles d'inscription.",
      "The reform already under way lies elsewhere: lowering the voting age to <strong>16</strong> for all United Kingdom elections. The bill, tabled in February 2026, is passed by the Commons and sent to the Lords in early September. The Conservatives oppose it, arguing that the age of majority remains 18 for other rights. The text widens the <strong>electorate</strong> and changes the registration rules."]),
    (("Les prochaines élections se joueront à plusieurs partis", "The next elections will be fought by several parties"),
     ["La prochaine élection législative aura lieu en 2029 au plus tard, et elle risque de donner un résultat inédit. Avec cinq partis à 10 % ou plus, une majorité absolue pourrait être gagnée avec moins d'un tiers des voix, ou par personne, ce qui donnerait un <strong>Parlement sans majorité</strong>. Le 4 septembre 2026, Farage signe même un accord avec le Rassemblement national de Bardella : la droite se <strong>recompose</strong>.",
      "The next general election will take place no later than 2029, and it may produce an unprecedented result. With five parties at 10% or more, an absolute majority could be won with less than a third of the vote, or by nobody, which would give a <strong>hung parliament</strong>. On 4 September 2026 Farage even signs an agreement with Jordan Bardella's National Rally, a sign of a right that is <strong>recomposing</strong> itself."]),
  ],
  side=[
    ('fig', IM + 'partis-starmer-2024-2.webp', ("Keir Starmer à un pupitre devant Downing Street, entouré de partisans qui agitent de petits drapeaux", "Keir Starmer at a lectern in front of Downing Street, surrounded by supporters waving small flags"),
       ("Londres, 5 juillet 2024 : Keir Starmer prononce son premier discours de Premier ministre devant Downing Street, entouré de partisans.", "London, 5 July 2024: Keir Starmer gives his first speech as Prime Minister outside Downing Street, surrounded by supporters.")),
    ('pers', IM + 'asile-portrait-starmer.webp', ("Portrait de Keir Starmer", "Portrait of Keir Starmer"),
       ("<b>Keir Starmer</b>, Premier ministre travailliste de 2024 à 2026", "<b>Keir Starmer</b>, Labour Prime Minister from 2024 to 2026")),
    ('texte', ("Déjà le vote à 16 ans en Écosse", "Already votes at 16 in Scotland"),
       [("Les jeunes de <b>16 et 17 ans</b> votent déjà en Écosse depuis le référendum d'indépendance de 2014.", "Young people aged <b>16 and 17</b> have already voted in Scotland since the 2014 independence referendum.")],
       ("Parlement écossais", "Scottish Parliament")),
  ],
  ret=("Le système change peu à peu par le bas : vote à 16 ans, proportionnelle ailleurs, et une élection de 2029 que personne ne peut prévoir.",
       "The system changes gradually from below: votes at 16, proportional representation elsewhere, and a 2029 election nobody can predict."),
),
]

MOTS = [('first past the post', 'le scrutin majoritaire à un tour'), ('a constituency', 'une circonscription'), ('a two-party system', 'le bipartisme'),
        ('a safe seat', "un siège acquis d'avance"), ('the Red Wall', 'le « mur rouge », bastions ouvriers du Labour'), ('a tactical vote', 'un vote utile'),
        ('proportional representation', 'la représentation proportionnelle'), ('a by-election', 'une élection partielle'), ('to defect', 'changer de parti'),
        ('a polling station', 'un bureau de vote')]

ARTICLE = dict(href='../../../../actualites/en/articles/uk-reformuk-rn-farage-bardella-2026.html', img=A + 'uk-reformuk-rn-farage-bardella-2026.webp',
  alt=("Nigel Farage et Jordan Bardella sur la scène du congrès de Reform UK à Birmingham", "Nigel Farage and Jordan Bardella on the stage of the Reform UK conference in Birmingham"),
  meta=("Royaume-Uni · septembre 2026", "United Kingdom · September 2026"),
  titre=("Reform UK x Rassemblement National : Farage et Bardella scellent un pacte anti-immigration à Birmingham", "Reform UK x National Rally: Farage and Bardella seal an anti-immigration pact in Birmingham"),
  resume=("Le 4 septembre 2026, au congrès de <strong>Reform UK</strong> à Birmingham, Nigel Farage et Jordan Bardella signent un accord contre les traversées de la <strong>Manche</strong>.",
          "On 4 September 2026, at the <strong>Reform UK</strong> conference in Birmingham, Nigel Farage and Jordan Bardella sign an agreement against <strong>Channel</strong> crossings."))

SOURCES = [
  (("9 déc. 2026", "9 Dec. 2026"), 'Electoral Reform Society', '#fdeee6', '#b4471a',
   ("En mai 2026, dans 385 quartiers, le vainqueur l'a emporté avec <strong>moins d'un tiers</strong> des voix.",
    "In May 2026, in 385 wards, the winner won with <strong>less than a third</strong> of the vote."),
   'https://electoral-reform.org.uk/latest-news-and-research/publications/good-votes-in-every-postcode-the-2026-english-local-elections/', ("ERS : Good Votes in Every Postcode? The 2026 local elections", "ERS: Good Votes in Every Postcode? The 2026 local elections")),
  (("8 déc. 2026", "8 Dec. 2026"), 'YouGov', '#efe6f7', '#6a2c91',
   ("Labour 26 %, conservateurs 22 %, Reform UK 20 % : <strong>cinq partis</strong> à 10 % ou plus.",
    "Labour 26%, Conservatives 22%, Reform UK 20%: <strong>five parties</strong> at 10% or more."),
   'https://yougov.com/en-gb/articles/56128-voting-intention-6-7-december-2026-lab-26-con-22-ref-20-ld-13-grn-10', ("YouGov : Voting intention, 6-7 December 2026", "YouGov: Voting intention, 6-7 December 2026")),
  (("4 juil. 2024", "4 July 2024"), 'Commons Library', '#e3f2ec', '#16704f',
   ("Labour : <strong>411 sièges</strong> avec 33,7 % des voix ; Reform UK : 5 sièges avec 14,3 %.",
    "Labour: <strong>411 seats</strong> with 33.7% of the vote; Reform UK: 5 seats with 14.3%."),
   'https://electionresults.parliament.uk/general-elections/6', ("Commons Library : Results of the 4 July 2024 general election", "Commons Library: Results of the 4 July 2024 general election")),
]
