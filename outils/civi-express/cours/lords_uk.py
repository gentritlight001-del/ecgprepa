"""Cours complet « La Chambre des lords » (fiche 07 du Royaume-Uni), contenu bilingue (fr, en).

Construit par `python3 outils/civi-express/cours/bati.py lords_uk`. Notes de vérification : voir CLAUDE.md.
Périmètre : une chambre non élue qui perd son veto, la convention de Salisbury, les pairs à vie, la chambre de relecture, la fin des héréditaires, les portraits de la Chambre aujourd'hui, les réformes manquées.
Ne reprend pas le système politique (05 : Hailsham, Cour suprême), la monarchie (06 : discours du Trône) ni les partis (08).
"""
IM = 'images/'
A = '../../../../actualites/en/images/'

META = dict(fichier='la-chambre-des-lords', dossier='royaume-uni',
  titre=("La Chambre des lords · Civilisation anglophone", "The House of Lords · English-speaking civilisation"),
  og="La Chambre des lords", photo=IM + 'lords-chambre-2022.webp', pays='Royaume-Uni', accent='#6b2d5c', gauche=4,
  desc=("Cours complet sur la Chambre des lords : le budget du peuple de 1909, la convention de Salisbury, les pairs à vie, l'aide à mourir de 2026, "
        "la fin des héréditaires et l'âge de la retraite, avec 10 mots pour ta copie. En français et en anglais."))

HERO = dict(h1size=66,
  kick=('Civilisation anglophone · Royaume-Uni · Fiche 07', 'Civilisation · United Kingdom · Fiche 07'),
  h1=("La Chambre des lords", 'The House of Lords'),
  chapo=("La Chambre des lords est la <strong>chambre haute</strong> du Parlement britannique : ses membres ne sont pas élus, mais nommés à vie, avec vingt-six évêques de droit. Elle a perdu son veto en 1911, et elle se contente aujourd'hui de relire, d'amender et de <strong>retarder</strong> les lois votées par les Communes. Cette assemblée non élue de près de 800 membres reste une exception parmi les démocraties, et sa réforme est promise depuis plus d'un siècle.",
         "The House of Lords is the <strong>upper house</strong> of the British Parliament: its members are not elected but appointed for life, with twenty-six bishops by right. It lost its veto in 1911, and today it only reads, amends and <strong>delays</strong> the bills passed by the Commons. This unelected assembly of nearly 800 members remains an exception among democracies, and its reform has been promised for over a century."),
  quote=("« Un mâtin ? C'est le caniche du très honorable gentleman. Il rapporte pour lui. Il aboie pour lui. Il mord tous ceux qu'il lui dit de <span style=\"white-space: nowrap\">mordre. »</span>",
         "“A mastiff? It is the right hon. Gentleman's poodle. It fetches and carries for him. It barks for him. It bites anybody that he sets it on to.”"),
  qsrc=("David Lloyd George, Chambre des communes, 26 juin 1907, à propos des Lords et d'Arthur Balfour, chef des conservateurs (traduit)", "David Lloyd George, House of Commons, 26 June 1907, on the Lords and Arthur Balfour, leader of the Conservatives"),
  img=IM + 'lords-chambre-2022.webp', pos='50% 50%',
  alt=("La Chambre des lords vue d'en haut : des pairs assis sur des bancs de cuir rouge, face au trône doré", "The House of Lords seen from above: peers seated on red leather benches, facing the golden throne"),
  cap=("Londres, 25 février 2022 : la Chambre des lords pendant un débat sur l'Ukraine, les pairs sur leurs bancs rouges, face au trône.", "London, 25 February 2022: the House of Lords during a debate on Ukraine, the peers on their red benches, facing the throne."),
  ess=(("L'essentiel en 3 idées", 'The key points in 3 ideas'), [
    (("Un veto perdu en 1911", "A veto lost in 1911"), ("Depuis le Parliament Act, les Lords ne peuvent plus bloquer une loi : ils peuvent seulement la retarder.", "Since the Parliament Act, the Lords can no longer block a bill: they can only delay it.")),
    (("Une chambre de relecture", "A revising chamber"), ("Des pairs nommés à vie, souvent experts, amendent les textes ligne par ligne : leur pouvoir tient au temps qu'ils prennent.", "Peers appointed for life, often experts, amend texts line by line: their power lies in the time they take.")),
    (("Une réforme qui n'arrive jamais", "A reform that never comes"), ("Les héréditaires ont enfin quitté la Chambre en 2026, mais aucun gouvernement n'a su la rendre élue.", "The hereditary peers finally left the House in 2026, but no government has managed to make it elected.")),
  ]),
)

CHAPS = [
dict(
  t=("Une chambre qu'aucun électeur n'a choisie", "A chamber no voter has chosen"),
  subs=[
    (("Des pairs nommés à vie, et vingt-six évêques", "Peers appointed for life, and twenty-six bishops"),
     ["La Chambre des lords est la <strong>chambre haute</strong> du Parlement. Ses membres ne sont pas élus : la plupart sont <strong>nommés à vie</strong> par le roi, sur proposition du Premier ministre, et vingt-six <strong>évêques</strong> de l'Église d'Angleterre y siègent de droit. Ils ne reçoivent pas de salaire, seulement une indemnité pour chaque jour de présence. Dans une démocratie, une assemblée sans électeurs reste une <strong>exception</strong>.",
      "The House of Lords is the <strong>upper house</strong> of Parliament. Its members are not elected: most are <strong>appointed for life</strong> by the king, on the Prime Minister's recommendation, and twenty-six Church of England <strong>bishops</strong> sit by right. They receive no salary, only an allowance for each day they attend. In a democracy, an assembly without voters remains an <strong>exception</strong>."]),
    (("En 1909, les Lords rejettent le « budget du peuple »", "In 1909 the Lords reject the “People's Budget”"),
     ["Jusqu'en 1911, les deux chambres ont en droit le <strong>même pouvoir</strong>, et les Lords, de grands propriétaires conservateurs, bloquent souvent les réformes libérales. En 1909, le chancelier <strong>David Lloyd George</strong> présente le « budget du peuple », qui taxe la terre et les grandes fortunes pour financer les retraites et la flotte. Les Lords le rejettent le 30 novembre, ce qu'ils n'avaient plus fait pour un budget depuis deux siècles.",
      "Until 1911 the two chambers have in law the <strong>same power</strong>, and the Lords, great Conservative landowners, often block Liberal reforms. In 1909 the Chancellor <strong>David Lloyd George</strong> presents the “People's Budget”, which taxes land and great fortunes to pay for pensions and the fleet. The Lords reject it on 30 November, something they had not done to a budget for two centuries."]),
    (("Le Parliament Act de 1911 leur retire le veto", "The 1911 Parliament Act removes their veto"),
     ["Les libéraux gagnent deux élections en 1910, et le roi George V accepte de créer assez de pairs libéraux pour <strong>noyer</strong> la majorité conservatrice. Pour l'éviter, les Lords votent en août 1911 le <strong>Parliament Act</strong> : une loi de finances passe sans eux, et toute autre loi passe malgré eux après un délai, ramené à un an en 1949. L'arme coûte du temps, mais en 2004 elle impose l'interdiction de la chasse au renard.",
      "The Liberals win two elections in 1910, and King George V agrees to create enough Liberal peers to <strong>swamp</strong> the Conservative majority. To avoid it, the Lords vote the <strong>Parliament Act</strong> in August 1911: a finance bill passes without them, and any other bill passes despite them after a delay, cut to one year in 1949. The weapon costs time, but in 2004 it forces through the ban on fox hunting."]),
  ],
  side=[
    ('fig', IM + 'lords-pairs-hermine-1911-2.webp', ("Lithographie en couleurs de pairs en robe d'hermine rouge et blanche et de pairesses en robe de cour, dans un couloir doré", "Colour lithograph of peers in red and white ermine robes and peeresses in court dress, in a golden corridor"),
       ("Lithographie en couleurs, 11 février 1911 : pairs en robe d'hermine et pairesses dans l'antichambre des Lords, avant l'ouverture du Parlement.", "Colour lithograph, 11 February 1911: peers in ermine robes and peeresses in the Lords' antechamber, before the opening of Parliament.")),
    ('pers', IM + 'lords-portrait-lloydgeorge.webp', ("Portrait de David Lloyd George", "Portrait of David Lloyd George"),
       ("<b>David Lloyd George</b>, chancelier de l'Échiquier de 1908 à 1915, puis Premier ministre", "<b>David Lloyd George</b>, Chancellor of the Exchequer from 1908 to 1915, then Prime Minister")),
    ('texte', ("Un vote serré chez les Lords", "A tight vote in the Lords"),
       [("Le Parliament Act n'est adopté que par <b>131 voix contre 114</b>, en août 1911, sous la menace d'une fournée de pairs.", "The Parliament Act is passed only by <b>131 votes to 114</b>, in August 1911, under the threat of a batch of new peers.")],
       ("Chambre des lords, août 1911", "House of Lords, August 1911")),
  ],
  ret=("Jusqu'en 1911, les Lords peuvent tout bloquer ; après le Parliament Act, ils ne peuvent plus que retarder.",
       "Until 1911 the Lords can block anything; after the Parliament Act, they can only delay."),
),
dict(
  t=("Une convention qui retient les Lords", "A convention that restrains the Lords"),
  subs=[
    (("La convention de Salisbury : ne pas bloquer le programme élu", "The Salisbury convention: do not block the elected manifesto"),
     ["Après la victoire travailliste de 1945, les Lords restent massivement conservateurs. Leur chef, le marquis de <strong>Salisbury</strong>, conclut avec le gouvernement un accord resté célèbre : la chambre ne s'opposera pas, en deuxième et troisième lectures, aux projets annoncés dans le <strong>programme électoral</strong> du parti vainqueur. Cette <strong>convention</strong>, jamais écrite dans une loi, fixe encore ce que les Lords acceptent de refuser ou non.",
      "After Labour's victory in 1945 the Lords remain overwhelmingly Conservative. Their leader, the Marquess of <strong>Salisbury</strong>, reaches a famous agreement with the government: the chamber will not oppose, at second and third reading, the bills announced in the winning party's <strong>manifesto</strong>. This <strong>convention</strong>, never written into a law, still sets what the Lords agree to refuse or not."]),
    (("Depuis 1958, des pairs à vie, et enfin des femmes", "Since 1958, life peers, and at last women"),
     ["Le <strong>Life Peerages Act</strong> de 1958 crée les pairs à vie : des personnes nommées pour leur seule vie, sans transmettre leur titre. Il permet aussi aux premières femmes de siéger, dès le 21 octobre 1958. Aujourd'hui, près de deux cents <strong>crossbenchers</strong> n'appartiennent à aucun parti : anciens chefs d'état-major, juristes, médecins ou sportifs y apportent leur expertise.",
      "The <strong>Life Peerages Act</strong> of 1958 creates life peers: people appointed for their lifetime only, without passing on their title. The law also lets the first women sit, Baroness Swanborough being the first, on 21 October 1958. Today, nearly two hundred members, the <strong>crossbenchers</strong>, belong to no party: former chiefs of staff, lawyers, doctors or athletes bring their expertise."]),
    (("En 2015, les Lords bloquent un décret sur les crédits d'impôt", "In 2015 the Lords block a decree on tax credits"),
     ["La convention ne protège que les promesses électorales. Le 26 octobre 2015, les Lords votent, par 289 voix contre 272, contre un <strong>décret</strong> qui réduit les crédits d'impôt : une mesure absente du programme conservateur, qui touche des familles pour 4,4 milliards de livres. Le chancelier George Osborne recule le 25 novembre, et un rapport propose ensuite de limiter le droit des Lords de rejeter un décret.",
      "The convention only protects electoral promises. On 26 October 2015 the Lords vote, by 289 votes to 272, against a <strong>statutory instrument</strong> cutting tax credits: a measure absent from the Conservative manifesto, which hits families to the tune of £4.4 billion. Chancellor George Osborne backs down on 25 November, and a report then proposes limiting the Lords' right to reject such an instrument."]),
  ],
  side=[
    ('fig', IM + 'lords-salisbury-1927-2.webp', ("Portrait de studio en noir et blanc d'un homme en costume, bras croisés, un mouchoir blanc dans la poche", "Black-and-white studio portrait of a man in a suit, arms crossed, a white handkerchief in his pocket"),
       ("Portrait du studio Bassano, 1927 : Robert Gascoyne-Cecil, futur 5e marquis de Salisbury, chef des conservateurs aux Lords en 1945.", "Bassano studio portrait, 1927: Robert Gascoyne-Cecil, future 5th Marquess of Salisbury, Conservative leader in the Lords in 1945.")),
    ('pers', IM + 'lords-portrait-salisbury.webp', ("Portrait de Robert Gascoyne-Cecil, marquis de Salisbury", "Portrait of Robert Gascoyne-Cecil, Marquess of Salisbury"),
       ("<b>Lord Salisbury</b>, chef des conservateurs aux Lords de 1942 à 1957", "<b>Lord Salisbury</b>, Conservative leader in the Lords from 1942 to 1957")),
    ('texte', ("Une chambre travailliste ultra-minoritaire", "A tiny Labour minority"),
       [("En 1945, seuls <b>16 pairs</b> travaillistes siègent sur plus de 760 membres.", "In 1945 only <b>16 Labour peers</b> sit among more than 760 members.")],
       ("Bibliothèque des Lords", "Lords Library")),
  ],
  ret=("La convention de Salisbury limite les Lords aux amendements : ils ne bloquent pas ce que les électeurs ont voté.",
       "The Salisbury convention limits the Lords to amendments: they do not block what voters have chosen."),
),
dict(
  t=("Une chambre de relecture : amender et retarder", "A revising chamber: amend and delay"),
  subs=[
    (("Les Lords relisent les lois article par article", "The Lords read bills clause by clause"),
     ["Le vrai travail des Lords est la <strong>relecture</strong>. Un projet voté par les Communes passe devant eux pour être discuté article par article, amendé, parfois renvoyé. Si les Communes refusent un amendement, le texte fait la navette entre les deux chambres, ce que l'on appelle le <em>ping-pong</em>, jusqu'à ce que les Lords cèdent. Leur pouvoir tient donc au <strong>temps</strong> qu'ils prennent bien plus qu'à un veto.",
      "The real work of the Lords is <strong>revision</strong>. A bill passed by the Commons goes to them to be debated clause by clause, amended, sometimes sent back. If the Commons refuse an amendment, the bill shuttles between the two chambers, what is called <em>ping-pong</em>, until the Lords give way. Their power therefore lies in the <strong>time</strong> they take far more than in a veto."]),
    (("Des pairs qui n'ont plus d'élection à gagner", "Peers with no election left to win"),
     ["Les pairs à vie n'ont pas d'élection à gagner, ce qui leur donne une liberté de ton. <strong>Tanni Grey-Thompson</strong>, championne paralympique et membre sans étiquette depuis 2010, peut ainsi s'exprimer sur le handicap sans craindre une sanction de son parti. Cette indépendance est l'argument principal des défenseurs de la chambre, qui y voient un lieu de débat plus nuancé et plus informé que les Communes.",
      "Life peers have no election to win, which gives them freedom of tone. <strong>Tanni Grey-Thompson</strong>, a Paralympic champion and an unaffiliated member since 2010, can thus speak on disability without fearing a sanction from her party. This independence is the main argument of the chamber's defenders, who see in it a place for debate that is more nuanced and better informed than the Commons."]),
    (("2026 : la loi sur l'aide à mourir tombe faute de temps", "2026: the assisted dying bill falls for lack of time"),
     ["Les Lords savent aussi épuiser un texte. La loi sur l'<strong>aide à mourir</strong>, votée par les Communes en juin 2025, arrive devant eux en novembre. En quatorze jours de commission, plus de 1 200 amendements sont déposés, et le texte tombe en avril 2026 à la fin de la session, faute d'avoir fini son examen. Ses partisans dénoncent une manœuvre, et le pair travailliste Lord Falconer évoque le <strong>Parliament Act</strong>.",
      "The Lords can also wear a bill out. The <strong>assisted dying</strong> bill, passed by the Commons in June 2025, reaches them in November. In fourteen days of committee, over 1,200 amendments are tabled, and the bill falls in April 2026 at the end of the session, having not finished its scrutiny. Its supporters denounce a manoeuvre, and the Labour peer Lord Falconer raises the <strong>Parliament Act</strong>."]),
  ],
  side=[
    ('fig', IM + 'lords-rouleaux-lois.webp', ("Des rouleaux de parchemin jaunis, portant chacun une étiquette verte numérotée", "Rolls of yellowed parchment, each bearing a numbered green label"),
       ("Rouleaux de parchemin portant des lois du Parlement britannique, photographiés en 2011.", "Parchment rolls bearing acts of the British Parliament, photographed in 2011.")),
    ('pers', IM + 'lords-portrait-greythompson.webp', ("Portrait de Tanni Grey-Thompson", "Portrait of Tanni Grey-Thompson"),
       ("<b>Tanni Grey-Thompson</b>, onze médailles d'or paralympiques", "<b>Tanni Grey-Thompson</b>, eleven Paralympic gold medals")),
    ('fig', IM + 'lords-falconer.webp', ("Un homme en costume cravate, interviewé par une journaliste devant une pancarte rose en faveur de l'aide à mourir", "A man in a suit and tie, interviewed by a journalist before a pink sign supporting assisted dying"),
       ("Londres, 7 novembre 2014 : Lord Falconer, ancien ministre de la Justice, interviewé devant un rassemblement pour l'aide à mourir.", "London, 7 November 2014: Lord Falconer, former Justice Secretary, interviewed in front of an assisted dying rally.")),
  ],
  ret=("Les Lords ne bloquent plus, mais ils relisent, amendent et surtout gagnent du temps, jusqu'à faire tomber un texte.",
       "The Lords no longer block, but they read, amend and above all gain time, even to the point of killing a bill."),
),
dict(
  t=("Les héréditaires : un siècle pour les écarter", "The hereditary peers: a century to remove them"),
  subs=[
    (("Un siège qui se transmet de père en fils", "A seat passed from father to son"),
     ["Pendant des siècles, un pair transmet son siège à son fils aîné : la chambre est dominée par l'<strong>aristocratie</strong>, majoritairement conservatrice. Le système survit longtemps à la démocratisation du pays. Le premier changement est modeste : en 1963, une loi permet enfin de <strong>renoncer</strong> à son titre. Il faut attendre la fin du siècle pour que l'hérédité elle-même soit remise en cause.",
      "For centuries a peer passes his seat to his eldest son: the chamber is dominated by the <strong>aristocracy</strong>, mostly Conservative. The system long outlives the democratisation of the country. After the Parliament Acts nobody touches this rule, and the first change is modest: in 1963 a law at last allows a peer to <strong>renounce</strong> his title. It takes until the end of the century for heredity itself to be challenged."]),
    (("1999 : un compromis garde quelques héréditaires", "1999: a compromise keeps a few hereditary peers"),
     ["En 1999, le gouvernement Blair retire aux pairs héréditaires le droit de siéger. Mais un compromis négocié avec le conservateur Lord <strong>Cranborne</strong>, révélé en décembre 1998, en laisse quelques-uns en place pour obtenir le vote des Lords. Cette solution « provisoire » dure plus d'un quart de siècle : en 2016, une élection partielle entre sept candidats est tranchée par <strong>trois électeurs</strong>, seuls autorisés à voter.",
      "In 1999 the Blair government removes the hereditary peers' right to sit. But a compromise negotiated with the Conservative Lord <strong>Cranborne</strong>, revealed in December 1998, leaves a few in place in order to obtain the Lords' vote. This “temporary” solution lasts more than a quarter of a century: in 2016 a by-election between seven candidates is decided by <strong>three voters</strong>, the only ones allowed to vote."]),
    (("2026 : les derniers héréditaires quittent la Chambre", "2026: the last hereditary peers leave the House"),
     ["La loi de 2026 sur les pairs héréditaires reçoit la sanction royale le 18 mars, et les derniers perdent leur siège à la fin de la session, le 29 avril. Pour la première fois, aucun membre ne siège par <strong>naissance</strong>. Mais la réforme ne touche pas à la nomination des autres pairs, qui reste entre les mains du Premier ministre, et certains héréditaires reviennent aussitôt, nommés <strong>pairs à vie</strong>.",
      "The 2026 hereditary peers act receives royal assent on 18 March, and the last peers lose their seats at the end of the session, on 29 April. For the first time, no member sits by <strong>birth</strong>. But the reform does not touch the appointment of other peers, which stays in the Prime Minister's hands, and some hereditary peers come straight back, appointed <strong>life peers</strong>."]),
  ],
  side=[
    ('lignes', ("Pairs héréditaires qui siègent", "Hereditary peers who sit"),
       [(("Avant 1999", "Before 1999"), ("≈ 750", "≈ 750"), 100, '#9db4de'), (("1999 à 2026", "1999 to 2026"), ("92", "92"), 13, '#14213d'), (("Depuis avril 2026", "Since April 2026"), ("0", "0"), 1, '#6b2d5c')],
       ("Parlement britannique", "UK Parliament")),
    ('texte', ("Tony Benn renonce à son titre", "Tony Benn renounces his title"),
       [("Héritier d'un titre de vicomte, le travailliste <b>Tony Benn</b> y renonce en juillet 1963 pour rester député.", "Heir to a viscountcy, the Labour politician <b>Tony Benn</b> renounces it in July 1963 to remain an MP.")],
       ("Peerage Act 1963", "Peerage Act 1963")),
    ('texte', ("Un retour en juin 2026", "A comeback in June 2026"),
       [("Environ <b>un tiers</b> des derniers exclus reviennent comme pairs à vie en juin 2026.", "About <b>a third</b> of the last peers removed return as life peers in June 2026.")],
       ("Presse, juin 2026", "Press, June 2026")),
  ],
  ret=("Il a fallu plus de cent ans après 1911 pour que les derniers pairs héréditaires quittent la Chambre.",
       "It took more than a hundred years after 1911 for the last hereditary peers to leave the House."),
),
dict(
  t=("Qui siège aujourd'hui : une assemblée de seniors", "Who sits today: an assembly of seniors"),
  subs=[
    (("Une des plus grandes assemblées du monde, sans plafond", "One of the world's largest assemblies, with no cap"),
     ["La Chambre des lords est la <strong>deuxième assemblée du monde</strong> par la taille, après le Congrès national du peuple chinois, et la loi ne fixe aucun plafond. Chaque Premier ministre peut y nommer ses alliés, ce qui fait enfler les effectifs à chaque changement de majorité. Une commission des nominations vérifie seulement l'honorabilité des candidats, mais elle n'a pas de pouvoir sur le choix des <strong>partis</strong>.",
      "The House of Lords is the <strong>second largest assembly in the world</strong>, after China's National People's Congress, and the law sets no cap. Each Prime Minister can appoint his allies, which swells numbers with every change of majority. An appointments commission only checks candidates' honourability, but it has no power over the parties' <strong>choices</strong>."]),
    (("2006 : les honneurs s'achètent-ils ?", "2006: are honours for sale?"),
     ["Le pouvoir de nommer inspire des soupçons. En 2006, la police enquête sur le financement des partis par des personnes proposées pour un siège de pair. Lord Levy, collecteur de fonds travailliste, est arrêté en juillet, et Tony Blair interrogé comme témoin en décembre, <strong>premier Premier ministre en exercice</strong> dans ce cas. Aucune poursuite en 2007, alors qu'une loi de 1925 interdit la vente d'honneurs.",
      "The power to appoint inspires suspicion. In 2006 the police investigate party funding by people proposed for a peerage. Lord Levy, Labour's fundraiser, is arrested in July, and Tony Blair is questioned as a witness on 14 December, the <strong>first sitting Prime Minister</strong> in such a case. No prosecution follows in 2007, although a law of 1925 forbids the sale of honours."]),
    (("Une chambre âgée, qui prépare sa propre retraite", "An elderly chamber preparing its own retirement"),
     ["Les pairs ressemblent peu au pays : leur âge moyen est de soixante-dix ans, et un peu plus d'un tiers seulement sont des femmes. Le gouvernement veut donc changer les règles de sortie : le 26 novembre 2026, il approuve une <strong>retraite obligatoire</strong> à 85 ans à partir de juillet 2029, abaissée d'un an par an jusqu'à 80 ans en 2034, et il exige que chaque pair assiste à un cinquième des séances.",
      "Peers look little like the country: their average age is seventy, and only a little over a third are women. The government therefore wants to change the exit rules: on 26 November 2026 it approves a <strong>compulsory retirement</strong> age of 85 from July 2029, lowered by a year each year to 80 in 2034, and it requires every peer to attend a fifth of sittings."]),
  ],
  side=[
    ('fig', IM + 'lords-stirrup-2022.webp', ("La Chambre des lords vue d'en haut : des pairs dispersés sur des bancs rouges, un pair debout au centre", "The House of Lords seen from above: peers scattered on red benches, one peer standing at the centre"),
       ("25 février 2022 : Lord Stirrup, ancien chef d'état-major des armées, parle d'Ukraine.", "25 February 2022: Lord Stirrup, former Chief of the Defence Staff, speaks on Ukraine.")),
    ('lignes', ("Membres, novembre 2026", "Members, November 2026"),
       [(("Chambre des lords", "House of Lords"), ("≈ 800", "≈ 800"), 100, '#6b2d5c'), (("Chambre des communes", "House of Commons"), ("650", "650"), 81, '#9db4de')],
       ("Parlement britannique", "UK Parliament")),
    ('texte', ("Une indemnité, pas de salaire", "An allowance, no salary"),
       [("Un pair touche <b>371 £</b> pour chaque jour où il siège.", "A peer receives <b>£371</b> for each day he sits.")],
       ("Parlement britannique, 2026", "UK Parliament, 2026")),
  ],
  ret=("Nommée par les partis, âgée et sans plafond : la Chambre des lords est une assemblée de seniors, qui commence à s'imposer des règles.",
       "Appointed by parties, elderly and uncapped: the House of Lords is an assembly of seniors, now beginning to set itself rules."),
),
dict(
  t=("Réformer les Lords : un siècle d'échecs", "Reforming the Lords: a century of failures"),
  subs=[
    (("Wilson, Blair, Clegg : les projets s'enchaînent", "Wilson, Blair, Clegg: one project after another"),
     ["Depuis 1911, chaque gouvernement promet de réformer les Lords, et presque chaque projet échoue. En avril 1969, Harold Wilson abandonne le sien, faute de soutien dans son propre camp. Le 4 février 2003, les Communes rejettent toutes les options proposées, de la chambre entièrement élue à la chambre entièrement nommée. En août 2012, Nick Clegg doit renoncer à son projet de chambre en partie <strong>élue</strong>.",
      "Since 1911 every government has promised to reform the Lords, and almost every project fails. In April 1969 Harold Wilson drops his own, for lack of support in his own camp. On 4 February 2003 the Commons reject every option put forward, from a fully elected chamber to a fully appointed one. In August 2012 Nick Clegg has to give up his plan for a partly <strong>elected</strong> chamber."]),
    (("Une chambre élue deviendrait une rivale des Communes", "An elected chamber would become a rival to the Commons"),
     ["L'obstacle principal est politique. Une chambre élue pourrait se prévaloir du <strong>suffrage populaire</strong> pour contester le dernier mot des Communes, ce que les députés refusent. Une chambre nommée reste docile, mais elle manque de légitimité aux yeux de beaucoup. Ce dilemme explique que la seule réforme à avoir abouti, la suppression des héréditaires, ne touche pas à l'<strong>équilibre</strong> entre les deux chambres.",
      "The main obstacle is political. An elected chamber could claim the <strong>popular vote</strong> to challenge the Commons' last word, which MPs refuse. An appointed chamber stays docile, but it lacks legitimacy in many eyes. This dilemma explains why the only reform to succeed, the removal of the hereditary peers, leaves the <strong>balance</strong> between the two chambers untouched."]),
    (("Les Lords peuvent encore forcer la main au gouvernement", "The Lords can still force the government's hand"),
     ["Même sans veto, les Lords pèsent sur le débat public. Le 21 janvier 2026, ils votent par 261 voix contre 150 une mesure pour interdire les <strong>réseaux sociaux</strong> aux moins de 16 ans. Le gouvernement annonce le 15 juin sa propre interdiction, prévue pour 2027. L'épisode montre leur rôle réel : lancer une idée, laisser les Communes décider, mais obliger le gouvernement à se <strong>prononcer</strong>.",
      "Even without a veto the Lords weigh on public debate. On 21 January 2026 they vote by 261 votes to 150 a measure to ban <strong>social media</strong> for under-16s. The government announces its own ban on 15 June, planned for 2027. The episode shows their real role: launch an idea, let the Commons decide, but force the government to <strong>take a position</strong>."]),
  ],
  side=[
    ('fig', IM + 'systeme-lords.webp', ("La Chambre des lords vide : des bancs de cuir rouge, le trône doré au fond et une licorne sculptée au premier plan", "The empty House of Lords: red leather benches, the golden throne at the back and a carved unicorn in the foreground"),
       ("La Chambre des lords vide : bancs de cuir rouge, trône doré au fond et licorne sculptée au premier plan.", "The empty House of Lords: red leather benches, golden throne at the back and a carved unicorn in the foreground.")),
    ('pers', IM + 'lords-portrait-falconer.webp', ("Portrait de Lord Falconer", "Portrait of Lord Falconer"),
       ("<b>Lord Falconer</b>, pair travailliste depuis 1997, ministre de la Justice de 2003 à 2007", "<b>Lord Falconer</b>, Labour peer since 1997, Justice Secretary from 2003 to 2007")),
    ('texte', ("Un rapport resté sans suite", "A report that led nowhere"),
       [("Le rapport Strathclyde, le <b>17 décembre 2015</b>, propose que les Lords ne puissent plus bloquer un décret, seulement le renvoyer aux Communes.", "The Strathclyde report, on <b>17 December 2015</b>, proposes that the Lords can no longer block a statutory instrument, only send it back to the Commons.")],
       ("Rapport Strathclyde, 2015", "Strathclyde report, 2015")),
  ],
  ret=("Presque aucune réforme n'aboutit : les Lords restent une chambre nommée, qui peut retarder mais qui n'a plus le dernier mot.",
       "Almost no reform succeeds: the Lords remain an appointed chamber that can delay but no longer has the last word."),
),
]

MOTS = [('the upper house', 'la chambre haute'), ('a peer', 'un pair, membre des Lords'), ('a life peer', 'un pair à vie'), ('a hereditary peer', 'un pair héréditaire'),
        ('a crossbencher', 'un pair sans étiquette'), ('the Lords Spiritual', 'les évêques membres des Lords'), ('a revising chamber', 'une chambre de relecture'),
        ('to delay a bill', 'retarder un projet de loi'), ('parliamentary ping-pong', 'la navette parlementaire'), ('an unelected chamber', 'une chambre non élue')]

ARTICLE = dict(href='../../../../actualites/en/articles/uk-social-media-ban-under16-2026.html', img=A + 'uk-social-media-ban-under16-2026.webp',
  alt=("Un téléphone affichant les icônes des réseaux sociaux, devant un drapeau britannique", "A phone showing social media icons, in front of a British flag"),
  meta=("Royaume-Uni · juin 2026", "United Kingdom · June 2026"),
  titre=("Réseaux sociaux interdits aux moins de 16 ans : le Royaume-Uni franchit le Rubicon numérique", "Social media banned for under-16s: the United Kingdom crosses the digital Rubicon"),
  resume=("Après plusieurs votes des <strong>Lords</strong>, dont un premier en janvier 2026, le gouvernement annonce le 15 juin 2026 l'interdiction des <strong>réseaux sociaux</strong> aux moins de 16 ans, prévue pour 2027.",
          "After several votes in the <strong>Lords</strong>, including a first one in January 2026, the government announces on 15 June 2026 a ban on <strong>social media</strong> for under-16s, planned for 2027."))

SOURCES = [
  (("26 nov. 2026", "26 Nov. 2026"), 'GOV.UK', '#e6eef9', '#1f4e96',
   ("Le gouvernement approuve la <strong>retraite à 80 ans</strong> et un seuil de présence de 20 % des séances.",
    "The government approves <strong>retirement at 80</strong> and an attendance threshold of 20% of sittings."),
   'https://www.gov.uk/government/publications/government-response-to-the-retirement-and-participation-committees-report/government-response-to-the-retirement-and-participation-committees-report-html', ("GOV.UK : Government Response, Retirement and Participation", "GOV.UK: Government Response, Retirement and Participation")),
  (("7 mai 2026", "7 May 2026"), 'Hansard Society', '#f3e8f7', '#7a3b8f',
   ("La loi sur l'<strong>aide à mourir</strong> est tombée aux Lords : le gouvernement pourrait-il passer outre avec le <strong>Parliament Act</strong> ?",
    "The <strong>assisted dying</strong> bill has fallen in the Lords: could the government override them with the <strong>Parliament Act</strong>?"),
   'https://www.hansardsociety.org.uk/publications/briefings/assisted-dying-bill-parliament-act', ("Hansard Society : The assisted dying bill and the Parliament Act", "Hansard Society: The assisted dying bill and the Parliament Act")),
  (("18 mars 2026", "18 Mar. 2026"), 'legislation.gov.uk', '#e3f2ec', '#16704f',
   ("La loi qui retire leur siège aux derniers <strong>pairs héréditaires</strong> reçoit la <strong>sanction royale</strong>.",
    "The act removing the last <strong>hereditary peers</strong> receives <strong>royal assent</strong>."),
   'https://www.legislation.gov.uk/ukpga/2026/12/enacted', ("legislation.gov.uk : House of Lords (Hereditary Peers) Act 2026", "legislation.gov.uk: House of Lords (Hereditary Peers) Act 2026")),
]
