"""Cours complet « La monarchie » (fiche 06 du Royaume-Uni), contenu bilingue (fr, en).

Construit par `python3 outils/civi-express/cours/bati.py monarchie_uk`. Notes de vérification : voir CLAUDE.md.
Périmètre : un roi qui règne sans gouverner, les trois droits de Bagehot, la monarchie symbole de continuité, l'argent de la Couronne, une légitimité qui dépend de l'opinion, l'avenir de l'institution.
Ne reprend pas le système politique (05 : Bill of Rights, Walpole), les Lords (07), le Commonwealth et les royaumes (16) ni la mémoire de l'Empire (17).
"""
IM = 'images/'
A = '../../../../actualites/en/images/'
NB = ' style="white-space: nowrap"'

META = dict(fichier='la-monarchie', dossier='royaume-uni',
  titre=("La monarchie · Civilisation anglophone", "The monarchy · English-speaking civilisation"),
  og="La monarchie", photo=IM + 'monarchie-cortege-couronnement-2023.webp', pays='Royaume-Uni', accent='#8a6410', gauche=4,
  desc=("Cours complet sur la monarchie britannique : un roi qui règne sans gouverner, les trois droits de Bagehot, le symbole de la continuité, "
        "l'argent de la Couronne, Diana, Andrew et l'opinion, avec 10 mots pour ta copie. En français et en anglais."))

HERO = dict(h1size=66,
  kick=('Civilisation anglophone · Royaume-Uni · Fiche 06', 'Civilisation · United Kingdom · Fiche 06'),
  h1=("La monarchie", 'The monarchy'),
  chapo=("La monarchie britannique est une <strong>monarchie constitutionnelle</strong> : le roi est chef de l'État, mais il règne sans gouverner, et le pouvoir réel appartient au Premier ministre et au Parlement. Son rôle politique est réduit à un conseil discret, mais elle garde un poids <strong>symbolique</strong> énorme, de la cérémonie du couronnement aux discours des grandes crises. Elle ne tient que par l'opinion, et elle doit donc surveiller de près sa propre image.",
         "The British monarchy is a <strong>constitutional monarchy</strong>: the king is head of state, but he reigns without governing, and real power belongs to the Prime Minister and Parliament. His political role is reduced to quiet advice, yet the Crown keeps an enormous <strong>symbolic</strong> weight, from the coronation ceremony to the speeches of great crises. It survives only through public opinion, and so it must watch its own image closely."),
  quote=("« Je déclare devant vous tous que ma vie entière, qu'elle soit longue ou courte, sera consacrée à votre service et au service de notre grande famille impériale, à laquelle nous appartenons <span style=\"white-space: nowrap\">tous. »</span>",
         "“I declare before you all that my whole life, whether it be long or short, shall be devoted to your service and the service of our great imperial family to which we all <span style=\"white-space: nowrap\">belong.”</span>"),
  qsrc=("La princesse Élisabeth, discours de ses 21 ans, 21 avril 1947 (traduit)", "Princess Elizabeth, speech on her 21st birthday, 21 April 1947"),
  img=IM + 'monarchie-cortege-couronnement-2023.webp', pos='50% 40%',
  alt=("Le carrosse d'or de Charles III, escorté de gardes en tunique rouge et bonnet à poil, dans une rue de Londres", "The Gold State Coach of Charles III, escorted by guards in red tunics and bearskin hats, in a London street"),
  cap=("Londres, 6 mai 2023 : le carrosse d'or de Charles III et de la reine Camilla, escorté par la garde, dans le cortège qui les ramène de l'abbaye de Westminster.", "London, 6 May 2023: the Gold State Coach of Charles III and Queen Camilla, escorted by the guard, in the procession that takes them back from Westminster Abbey."),
  ess=(("L'essentiel en 3 idées", 'The key points in 3 ideas'), [
    (("Un roi qui règne sans gouverner", "A king who reigns without governing"), ("Le roi signe les lois et ouvre le Parlement, mais il suit toujours l'avis du gouvernement : aucun souverain n'a refusé une loi depuis 1708.", "The king signs bills and opens Parliament, but he always follows the government's advice: no sovereign has refused a bill since 1708.")),
    (("Un symbole plus qu'un pouvoir", "A symbol rather than a power"), ("Couronnement, deuil, discours de crise : la Couronne donne au pays un visage stable, au-dessus des partis et des élections.", "Coronation, mourning, crisis speeches: the Crown gives the country a steady face, above parties and elections.")),
    (("Une légitimité qui doit se mériter", "A legitimacy that must be earned"), ("Financée par l'impôt et jugée par les sondages, la famille royale doit rester discrète et irréprochable : chaque scandale met l'institution à l'épreuve.", "Funded by taxpayers and judged by polls, the royal family must stay discreet and beyond reproach: every scandal tests the institution.")),
  ]),
)

CHAPS = [
dict(
  t=("Un roi qui règne sans gouverner", "A king who reigns without governing"),
  subs=[
    (("Le dernier refus d'une loi remonte à 1708", "The last refusal of a bill dates from 1708"),
     ["En théorie, le souverain peut refuser de signer une loi : c'est le <strong>veto royal</strong>. En pratique, plus personne ne s'en sert depuis le 11 mars 1708, quand la reine Anne rejette un projet de milice écossaise, sur le conseil de ses ministres, qui craignent une milice déloyale. Depuis, la règle est <strong>coutumière</strong> et non écrite : le monarque donne la <strong>sanction royale</strong> à toute loi votée par le Parlement.",
      "In theory the sovereign can refuse to sign a bill: this is the <strong>royal veto</strong>. In practice nobody has used it since 11 March 1708, when Queen Anne rejected a Scottish militia bill, on the advice of her ministers, who feared a disloyal militia. Since then the rule has been <strong>customary</strong> rather than written: the monarch gives <strong>royal assent</strong> to every bill passed by Parliament."]),
    (("Le pouvoir est passé au Parlement par la force", "Power passed to Parliament by force"),
     ["Cet effacement vient d'un long conflit. Au XVIIe siècle, les rois Stuart veulent lever l'impôt sans l'accord du Parlement, ce qui provoque une <strong>guerre civile</strong> : Charles Ier est exécuté en 1649, puis la monarchie revient en 1660, mais sous surveillance. Après la <strong>révolution de 1688</strong>, le roi règne avec le consentement du Parlement, et son pouvoir réel recule peu à peu au profit des ministres.",
      "This fading has its roots in a long conflict. In the seventeenth century the Stuart kings try to raise taxes without Parliament's consent, which causes a <strong>civil war</strong>: Charles I is executed in 1649, then the monarchy returns in 1660, but under supervision. After the <strong>revolution of 1688</strong> the king reigns with Parliament's consent, and his real power slowly shrinks in favour of ministers."]),
    (("Le discours du Trône est écrit par le gouvernement", "The King's Speech is written by the government"),
     ["Le roi est présent aux grands rendez-vous de l'État, sans y exprimer ses idées. Lors du <strong>discours du Trône</strong>, qui ouvre chaque session du Parlement, il lit le programme du gouvernement et dit « mon gouvernement ». Le 7 novembre 2023, Charles III annonce ainsi la génération sans tabac, choisie par des ministres. Greenpeace proteste contre de nouveaux <strong>permis pétroliers</strong>, mais le gouvernement répond du texte.",
      "The king is present at the great occasions of state without voicing his own ideas. At the <strong>King's Speech</strong>, which opens each session of Parliament, he reads the government's programme and says “my Government”. On 7 November 2023, Charles III thus announces the smoke-free generation, chosen by ministers. Greenpeace protests against new <strong>oil and gas licences</strong>, but the government answers for the text."]),
  ],
  side=[
    ('fig', IM + 'monarchie-discours-trone-2022.webp', ("Le prince Charles à la Chambre des lords, lisant le discours du Trône, la couronne posée sur une table à côté de lui", "Prince Charles in the House of Lords, reading the King's Speech, the crown resting on a table next to him"),
       ("Londres, Chambre des lords, 10 mai 2022 : le prince Charles lit le discours du Trône à la place de sa mère, la couronne posée près de lui. Les pairs en robe rouge l'écoutent.", "London, House of Lords, 10 May 2022: Prince Charles reads the King's Speech in place of his mother, the crown set beside him. Peers in red robes listen.")),
    ('fig', IM + 'monarchie-reine-anne-lords-2.webp', ("Peinture ancienne : la reine Anne sur son trône, entourée de pairs en robe rouge dans la Chambre des lords", "Old painting: Queen Anne on her throne, surrounded by peers in red robes in the House of Lords"),
       ("Peinture de Peter Tillemans, entre 1708 et 1714 : la reine Anne sur son trône, devant la Chambre des lords. Le trône domine la salle.", "Painting by Peter Tillemans, between 1708 and 1714: Queen Anne on her throne, before the House of Lords. The throne dominates the hall.")),
  ],
  ret=("Le roi règne sans gouverner : il signe tout ce que le Parlement vote et lit le programme du gouvernement, sans jamais le choisir.",
       "The king reigns without governing: he signs everything Parliament votes and reads the government's programme, without ever choosing it."),
),
dict(
  t=("Consulter, encourager, avertir : un pouvoir discret", "To consult, encourage, warn: a quiet power"),
  subs=[
    (("Bagehot résume le rôle du roi en trois droits", "Bagehot sums up the king's role in three rights"),
     ["En 1867, le journaliste <strong>Walter Bagehot</strong> donne dans <em>The English Constitution</em> la formule qui fait encore autorité : un monarque constitutionnel a « trois droits », celui d'<strong>être consulté</strong>, celui d'<strong>encourager</strong> et celui d'<strong>avertir</strong>. Il ne décide de rien, mais il peut conseiller le Premier ministre en privé. Pour Bagehot, un souverain avisé n'a pas besoin d'autre pouvoir pour peser sur les décisions.",
      "In 1867 the journalist <strong>Walter Bagehot</strong> gives in <em>The English Constitution</em> the formula that is still authoritative: a constitutional monarch has “three rights”, the right <strong>to be consulted</strong>, the right <strong>to encourage</strong> and the right <strong>to warn</strong>. He decides nothing, but he can advise the Prime Minister in private. For Bagehot, a sensible sovereign needs no other power to weigh on decisions."]),
    (("Une audience chaque semaine, mais à huis clos", "A weekly audience, but behind closed doors"),
     ["Chaque semaine, le Premier ministre est reçu par le souverain en <strong>audience privée</strong>, et rien de ce qui s'y dit n'est publié. Ce secret est une condition du système : le Premier ministre peut parler librement, sans craindre d'être cité. Élisabeth II a ainsi connu quinze chefs de gouvernement, de Churchill à Liz Truss, nommée à <strong>Balmoral</strong> le 6 septembre 2022, deux jours avant la mort de la reine.",
      "Each week the Prime Minister is received by the sovereign in a <strong>private audience</strong>, and nothing said there is published. This secrecy is a condition of the system: the Prime Minister can speak freely, without fear of being quoted. Elizabeth II thus knew fifteen heads of government, from Churchill to Liz Truss, appointed at <strong>Balmoral</strong> on 6 September 2022, two days before the queen's death."]),
    (("Quand le secret se lève : les « black spider memos »", "When secrecy lifts: the “black spider memos”"),
     ["La discrétion a un revers : elle cache les opinions du futur roi. En 2004 et 2005, le prince Charles écrit <strong>vingt-sept lettres</strong> à des ministres sur la politique publique. Après dix ans de procédure menée par le <em>Guardian</em>, la Cour suprême en autorise la publication, en 2015. Elles restent courtoises, mais montrent un héritier qui défend ses idées auprès du pouvoir, ce que la <strong>neutralité</strong> interdit au souverain.",
      "Discretion has a downside: it hides the opinions of the future king. In 2004 and 2005 Prince Charles writes <strong>twenty-seven letters</strong> to ministers on public policy. After ten years of proceedings led by the <em>Guardian</em>, the Supreme Court allows their publication, in 2015. They remain courteous, but they show an heir pressing his ideas on those in power, which <strong>neutrality</strong> forbids the sovereign."]),
  ],
  side=[
    ('pers', IM + 'monarchie-portrait-bagehot.webp', ("Portrait gravé de Walter Bagehot", "Engraved portrait of Walter Bagehot"),
       ("<b>Walter Bagehot</b>, journaliste, rédacteur en chef de <em>The Economist</em> à partir de 1861", "<b>Walter Bagehot</b>, journalist, editor of <em>The Economist</em> from 1861")),
    ('texte', ("Bagehot et le « mystère » de la Couronne", "Bagehot and the “mystery” of the Crown"),
       [("« Son mystère fait sa vie. Nous ne devons pas laisser entrer la lumière du jour sur la magie. »", "“Its mystery is its life. We must not let in daylight upon magic.”")],
       ("<em>The English Constitution</em>, 1867", "<em>The English Constitution</em>, 1867")),
    ('fig', IM + 'monarchie-buckingham-palace.webp', ("La façade est du palais de Buckingham, derrière un parterre de tulipes rouges et jaunes, avec le Victoria Memorial à droite", "The east front of Buckingham Palace, behind a bed of red and yellow tulips, with the Victoria Memorial on the right"),
       ("Londres, 15 avril 2014 : la façade est du palais de Buckingham et le Victoria Memorial.", "London, 15 April 2014: the east front of Buckingham Palace and the Victoria Memorial.")),
  ],
  ret=("Le roi a trois droits, être consulté, encourager et avertir, et il les exerce en secret : sa discrétion est la condition de son rôle.",
       "The king has three rights, to be consulted, to encourage and to warn, and he exercises them in secret: his discretion is the condition of his role."),
),
dict(
  t=("Un symbole : le visage de la continuité", "A symbol: the face of continuity"),
  subs=[
    (("Le couronnement met en scène un État qui dure", "The coronation stages a state that endures"),
     ["Le 6 mai 2023, le couronnement de Charles III à l'abbaye de Westminster rappelle que la monarchie est d'abord un <strong>rituel</strong> : serment, onction, couronne, carrosse d'or. Ces gestes anciens n'ont aucun effet juridique, car le roi règne dès la mort de sa mère, mais ils mettent en scène la <strong>continuité</strong> de l'État. Le couronnement d'Élisabeth II, en 1953, avait été le premier retransmis à la télévision.",
      "On 6 May 2023 the coronation of Charles III at Westminster Abbey is a reminder that the monarchy is above all a <strong>ritual</strong>: oath, anointing, crown, golden coach. These ancient gestures have no legal effect, since the king reigns from his mother's death, but they stage the <strong>continuity</strong> of the state. The coronation of Elizabeth II, in 1953, had been the first to be broadcast on television."]),
    (("Dans les crises, le souverain parle au pays tout entier", "In crises, the sovereign speaks to the whole country"),
     ["Dans les moments difficiles, le souverain devient un point d'appui. Le 5 avril 2020, en plein confinement, Élisabeth II s'adresse au pays depuis Windsor et reprend la promesse d'une chanson de guerre, <strong>« We will meet again »</strong>, devant environ 24 millions de téléspectateurs. Le discours ne prend aucun parti : il offre une <strong>unité</strong> que le gouvernement, engagé dans le combat politique, ne peut incarner.",
      "In difficult moments the sovereign becomes a point of support. On 5 April 2020, in the middle of lockdown, Elizabeth II addresses the country from Windsor and revives the promise of a wartime song, <strong>“We will meet again”</strong>, before about 24 million viewers. The speech takes no side: it offers a symbolic <strong>unity</strong> that the government, engaged in political combat, cannot embody."]),
    (("La mort de la reine : une passation sans vacance", "The queen's death: a handover without a gap"),
     ["Quand Élisabeth II meurt, le 8 septembre 2022, la transmission est immédiate : Charles devient roi à l'instant même, car la <strong>couronne ne reste jamais vacante</strong>. Pendant près de cinq jours, environ 250 000 personnes défilent devant le cercueil à Westminster Hall, certaines après vingt-quatre heures d'attente. Cette file silencieuse montre l'attachement populaire à la souveraine, plus qu'aux institutions.",
      "When Elizabeth II dies, on 8 September 2022, the transmission is immediate: Charles becomes king at that very moment, because the <strong>crown is never vacant</strong>. For nearly five days, about 250,000 people file past the coffin in Westminster Hall, some after a wait of twenty-four hours. This long, silent queue shows the people's attachment to the sovereign, far more than to institutions."]),
  ],
  side=[
    ('fig', IM + 'monarchie-veillee-2022.webp', ("Quatre gardes en tunique rouge et bonnet à poil immobiles autour d'un cercueil drapé de l'étendard royal, dans une salle gothique", "Four guards in red tunics and bearskins standing still around a coffin draped in the royal standard, in a Gothic hall"),
       ("Londres, Westminster Hall, 18 septembre 2022 : la garde immobile autour du cercueil d'Élisabeth II.", "London, Westminster Hall, 18 September 2022: the guard standing still around the coffin of Elizabeth II.")),
    ('pers', IM + 'monarchie-portrait-elisabeth.webp', ("Portrait d'Élisabeth II", "Portrait of Elizabeth II"),
       ("<b>Élisabeth II</b>, reine du Royaume-Uni de 1952 à 2022", "<b>Elizabeth II</b>, Queen of the United Kingdom from 1952 to 2022")),
    ('fig', IM + 'monarchie-jubile-victoria-1897.webp', ("Peinture d'une immense foule devant une cathédrale, au moment où le carrosse de la reine Victoria passe", "Painting of an immense crowd before a cathedral, as Queen Victoria's carriage passes"),
       ("Peinture d'Andrew Carrick Gow : le jubilé de diamant de Victoria, 1897.", "Painting by Andrew Carrick Gow: Victoria's Diamond Jubilee, 1897.")),
  ],
  ret=("Couronnement, discours de crise, deuil national : la monarchie donne un visage stable à un pays divisé.",
       "Coronation, crisis speech, national mourning: the monarchy gives a steady face to a divided country."),
),
dict(
  t=("L'argent de la Couronne : un contrat avec l'impôt", "The Crown's money: a deal with taxpayers"),
  subs=[
    (("Le roi a échangé ses terres contre une dotation", "The king exchanged his lands for an allowance"),
     ["Depuis 1760, les souverains ont cédé au Parlement les revenus des <strong>domaines de la Couronne</strong>, le Crown Estate, en échange d'une somme fixée par la loi. Aujourd'hui, ce patrimoine de terres, d'immeubles et de fonds marins verse tous ses bénéfices au Trésor, et la monarchie reçoit en retour le <strong>Sovereign Grant</strong>, calculé comme un pourcentage de ces bénéfices. Ce système lie le roi à l'argent public.",
      "Since 1760 sovereigns have given up to Parliament the income of the <strong>Crown lands</strong>, the Crown Estate, in exchange for a sum fixed by law. Today this property of land, buildings and seabed pays all its profits to the Treasury, and the monarchy receives in return the <strong>Sovereign Grant</strong>, calculated as a percentage of those profits. This system ties the king to public money."]),
    (("L'incendie de Windsor oblige la reine à payer l'impôt", "The Windsor fire forces the queen to pay tax"),
     ["En 1992, l'opinion se retourne contre le coût de la monarchie. Le 20 novembre, un incendie ravage le <strong>château de Windsor</strong>, qui n'était pas assuré, et la question de la facture déclenche une polémique. Six jours plus tard, le Premier ministre John Major annonce que la reine paiera l'<strong>impôt sur le revenu</strong>, et le palais de Buckingham ouvre au public dès 1993 pour financer les travaux.",
      "In 1992 public opinion turns against the cost of the monarchy. On 20 November a fire ravages <strong>Windsor Castle</strong>, which was not insured, and the question of the bill sparks a controversy. Six days later Prime Minister John Major announces that the queen will pay <strong>income tax</strong>, and Buckingham Palace opens to the public from 1993 to help finance the repairs."]),
    (("L'éolien en mer et un chantier font bouger la dotation", "Offshore wind and a building site move the allowance"),
     ["En 2023, les bénéfices du Crown Estate explosent grâce à l'<strong>éolien en mer</strong>. Les Royal Trustees ramènent alors la part de la monarchie de 25 % à 12 %, à la demande du roi, pour que cette aubaine serve le bien public. Mais la rénovation de Buckingham fait monter la dotation, et la revue de juin 2026 prévoit une baisse dès 2027-28, avec un pourcentage de référence remonté à 20,5 %.",
      "In 2023 the Crown Estate's profits soar thanks to <strong>offshore wind</strong>. The Royal Trustees then lower the monarchy's share from 25% to 12%, at the king's request, so that this windfall serves the public good. But the renovation of Buckingham Palace pushes the grant up, and the June 2026 review foresees a drop from 2027-28, with a reference percentage raised to 20.5%."]),
  ],
  side=[
    ('lignes', ("Le Sovereign Grant, par an", "The Sovereign Grant, per year"),
       [(("2024-25", "2024-25"), ("86,3 M£", "£86.3m"), 65, '#9db4de'), (("2025-26", "2025-26"), ("132,1 M£", "£132.1m"), 100, '#8a6410'), (("2027-28 (prévu)", "2027-28 (planned)"), ("99,9 M£", "£99.9m"), 76, '#9db4de')],
       ("Royal Trustees, juin 2026", "Royal Trustees, June 2026")),
    ('texte', ("Où va l'argent ?", "Where does the money go?"),
       [("En 2025-26, <b>60 M£</b> paient la rénovation de Buckingham ; le reste finance les <b>missions</b> du roi.", "In 2025-26, <b>£60m</b> pays for Buckingham Palace's renovation; the rest funds the king's <b>duties</b>.")],
       ("Résumé financier de la Couronne, juin 2026", "Crown financial summary, June 2026")),
    ('texte', ("Les biens privés du roi", "The king's private property"),
       [("Le duché de Lancastre est un domaine privé du souverain, qui finance une partie de ses dépenses.", "The Duchy of Lancaster is a private estate of the sovereign that funds part of his spending.")],
       ("Duchy of Lancaster", "Duchy of Lancaster")),
  ],
  ret=("La Couronne a cédé ses terres à l'État contre une dotation : son argent est public, et l'opinion le surveille.",
       "The Crown gave its lands to the state in exchange for an allowance: its money is public, and opinion watches it."),
),
dict(
  t=("Une légitimité qui dépend de l'opinion", "A legitimacy that depends on opinion"),
  subs=[
    (("Diana : la mort d'une princesse force la reine à parler", "Diana: a princess's death forces the queen to speak"),
     ["Le 31 août 1997, la mort de <strong>Diana</strong> provoque une vague de deuil populaire. La famille royale, restée à Balmoral, est accusée d'indifférence. Le 5 septembre, Élisabeth II s'adresse en direct au pays « en tant que reine et en tant que grand-mère », et le drapeau est mis en berne sur Buckingham, ce qui ne s'était jamais fait. La leçon est claire : la <strong>Couronne</strong> doit suivre l'émotion publique.",
      "On 31 August 1997 the death of <strong>Diana</strong> causes a wave of public mourning. The royal family, who stayed at Balmoral, is accused of indifference. On 5 September Elizabeth II addresses the country live “as your Queen and as a grandmother”, and the flag is lowered to half-mast over Buckingham Palace, which had never been done. The lesson is clear: the <strong>Crown</strong> must follow public emotion."]),
    (("Andrew : l'institution se sépare d'un de ses membres", "Andrew: the institution parts with one of its members"),
     ["En novembre 2019, l'interview du prince Andrew à la BBC, sur ses liens avec Jeffrey Epstein, tourne au désastre, et il se retire de la vie publique. Le 30 octobre 2025, le palais lui retire ses titres. Le 19 février 2026, il est <strong>arrêté</strong> sur le soupçon d'une faute dans l'exercice de fonctions publiques, puis relâché sous enquête. Le roi déclare que « la loi doit suivre son cours » : l'institution se protège en le laissant tomber.",
      "In November 2019 Prince Andrew's BBC interview about his ties to Jeffrey Epstein turns into a disaster, and he withdraws from public life. On 30 October 2025 the palace strips him of his titles. On 19 February 2026 he is <strong>arrested</strong> on suspicion of misconduct in public office, then released under investigation. The king says that “the law must take its course”: the institution protects itself by letting him go."]),
    (("Les jeunes sont moins attachés à la Couronne", "Young people are less attached to the Crown"),
     ["En octobre 2026, une large majorité de Britanniques veut garder la monarchie, mais le clivage est une question d'<strong>âge</strong> : l'institution est très soutenue par les plus de 65 ans, et beaucoup moins par les 18-24 ans. Le départ de Harry et Meghan en 2020, puis leur retour en août 2026 sans fonction royale, montrent aussi qu'on peut s'éloigner de la famille sans que l'<strong>institution</strong> s'effondre.",
      "In October 2026 a large majority of Britons want to keep the monarchy, but the divide is a matter of <strong>age</strong>: the institution is strongly supported by the over-65s, and much less by 18-24-year-olds. Harry and Meghan's departure in 2020, then their return in August 2026 without royal duties, also show that one can drift away from the family without the <strong>institution</strong> collapsing."]),
  ],
  side=[
    ('fig', IM + 'monarchie-fleurs-diana-1997.webp', ("Un immense tapis de fleurs déposées devant des grilles, avec une foule de visiteurs au fond", "An immense carpet of flowers laid before railings, with a crowd of visitors in the background"),
       ("Londres, septembre 1997 : des fleurs devant les grilles du palais de Kensington, où vivait Diana.", "London, September 1997: flowers before the gates of Kensington Palace, where Diana lived.")),
    ('pers', IM + 'monarchie-portrait-diana.webp', ("Portrait de Diana, princesse de Galles", "Portrait of Diana, Princess of Wales"),
       ("<b>Diana</b>, princesse de Galles, 1961-1997", "<b>Diana</b>, Princess of Wales, 1961-1997")),
    ('lignes', ("Pour garder la monarchie, octobre 2026", "To keep the monarchy, October 2026"),
       [(("Plus de 65 ans", "Over 65s"), ("81 %", "81%"), 81, '#9db4de'), (("Tous les Britanniques", "All Britons"), ("64 %", "64%"), 64, '#14213d'), (("18-24 ans", "18-24s"), ("46 %", "46%"), 46, '#8a6410')],
       ("YouGov, 22-23 octobre 2026", "YouGov, 22-23 October 2026")),
  ],
  ret=("La Couronne ne tient que par l'opinion : elle doit suivre l'émotion publique, écarter ses membres compromis et convaincre les jeunes.",
       "The Crown rests on opinion alone: it must follow public emotion, drop compromised members and win over the young."),
),
dict(
  t=("Charles III et la monarchie de demain", "Charles III and the monarchy of tomorrow"),
  subs=[
    (("Charles III règne dans une monarchie plus discrète", "Charles III reigns over a more discreet monarchy"),
     ["Monté sur le trône à soixante-treize ans, Charles III a attendu <strong>plus longtemps que tout autre héritier</strong>. Il règne avec une famille plus réduite : peu de membres exercent encore des fonctions officielles. Son cancer, annoncé le 5 février 2024, a rappelé que la <strong>continuité</strong> repose sur des personnes âgées, et l'attention se porte déjà sur son héritier, le prince William, qui n'a pas encore fait ses preuves de roi.",
      "Having come to the throne at seventy-three, Charles III waited <strong>longer than any other heir</strong>. He reigns with a smaller family: few members still carry out official duties. His cancer, announced on 5 February 2024, was a reminder that <strong>continuity</strong> rests on elderly people, and attention is already turning to his heir, Prince William, who has yet to prove himself as king."]),
    (("Les républicains veulent un chef d'État élu", "Republicans want an elected head of state"),
     ["Le mouvement <strong>Republic</strong>, dirigé par Graham Smith, demande un chef d'État élu et conteste un titre transmis par la naissance. Son argument est démocratique : personne n'a voté pour le roi, et la fonction est réservée à une seule famille. Ses adversaires répondent qu'un président élu serait un politicien de plus, alors que le roi, parce qu'il est <strong>hors des partis</strong>, représente tout le pays.",
      "The <strong>Republic</strong> movement, led by Graham Smith, calls for an elected head of state and challenges a title passed on by birth. Its argument is democratic: nobody voted for the king, and the office is reserved for one family. Its opponents answer that an elected president would be one more politician, whereas the king, because he is <strong>outside the parties</strong>, represents the whole country."]),
    (("Une institution qui s'adapte pour durer", "An institution that adapts in order to last"),
     ["La monarchie se maintient en changeant lentement : elle publie ses comptes, accepte de revoir sa dotation quand les bénéfices du Crown Estate montent, et se sépare d'un prince quand l'opinion l'exige. Elle suit ainsi la règle de Bagehot, <strong>ne pas se montrer trop</strong> mais ne jamais se couper du pays. Tant que cet équilibre tient, les Britanniques semblent préférer un roi discret à un président élu.",
      "The monarchy lasts by changing slowly: it publishes its accounts, agrees to review its grant when Crown Estate profits rise, and parts with a prince when opinion demands it. It thus follows Bagehot's rule, <strong>do not show too much</strong> but never cut yourself off from the country. As long as this balance holds, Britons seem to prefer a discreet king to an elected president."]),
  ],
  side=[
    ('pers', IM + 'monarchie-portrait-charles.webp', ("Portrait de Charles III", "Portrait of Charles III"),
       ("<b>Charles III</b>, roi du Royaume-Uni depuis le 8 septembre 2022", "<b>Charles III</b>, King of the United Kingdom since 8 September 2022")),
    ('lignes', ("Les plus longs règnes britanniques", "The longest British reigns"),
       [(("Élisabeth II", "Elizabeth II"), ("70 ans", "70 years"), 100, '#8a6410'), (("Victoria", "Victoria"), ("63 ans", "63 years"), 90, '#9db4de'), (("George III", "George III"), ("59 ans", "59 years"), 84, '#9db4de')],
       ("Famille royale", "Royal family")),
    ('texte', ("Qui succède à Charles ?", "Who succeeds Charles?"),
       [("Dans l'ordre de succession, le prince <b>William</b> est premier, puis ses enfants George, Charlotte et Louis, puis le prince Harry.", "In the line of succession, Prince <b>William</b> comes first, then his children George, Charlotte and Louis, then Prince Harry.")],
       ("Ordre de succession", "Line of succession")),
  ],
  ret=("La monarchie dure en s'adaptant : discrète, transparente, soutenue par une majorité, mais pas par une génération.",
       "The monarchy lasts by adapting: discreet, transparent, backed by a majority, but not by a generation."),
),
]

MOTS = [('a constitutional monarchy', 'une monarchie constitutionnelle'), ('the head of state', "le chef de l'État"), ('the heir to the throne', "l'héritier du trône"),
        ('to accede to the throne', 'monter sur le trône'), ('royal assent', 'la sanction royale'), ("the King's Speech", 'le discours du Trône'),
        ('the Sovereign Grant', 'la dotation de la Couronne'), ('a royal walkabout', 'un bain de foule royal'), ('a republican', 'un partisan de la république'),
        ('to abdicate', 'abdiquer')]

ARTICLE = dict(href='../../../../actualites/en/articles/uk-harry-meghan-return-2026.html', img=A + 'uk-harry-meghan-return-2026.webp',
  alt=("Le prince Harry et Meghan Markle", "Prince Harry and Meghan Markle"),
  meta=("Royaume-Uni · août 2026", "United Kingdom · August 2026"),
  titre=("Harry et Meghan rentrent au Royaume-Uni avec leurs enfants, six ans après leur départ", "Harry and Meghan return to the UK with their children, six years after leaving"),
  resume=("En août 2026, la presse révèle que <strong>Harry et Meghan</strong> reviennent vivre au Royaume-Uni avec leurs enfants, six ans après avoir quitté leurs <strong>fonctions royales</strong>, sans en reprendre aucune.",
          "In August 2026 the press reveals that <strong>Harry and Meghan</strong> are coming back to live in the United Kingdom with their children, six years after leaving their <strong>royal duties</strong>, without taking any of them up again."))

SOURCES = [
  (("oct. 2026", "Oct. 2026"), 'YouGov', '#fdeee4', '#b4531a',
   ("<strong>64 %</strong> des Britanniques veulent garder la monarchie, mais seulement <strong>46 %</strong> des 18-24 ans.",
    "<strong>64%</strong> of Britons want to keep the monarchy, but only <strong>46%</strong> of 18-24-year-olds."),
   'https://yougov.com/en-gb/articles/55828-royal-family-favourability-trackers-october-2026', ("YouGov : Royal family favourability trackers, October 2026", "YouGov: Royal family favourability trackers, October 2026")),
  (("26 juin 2026", "26 June 2026"), 'GOV.UK', '#e6eef9', '#1f4e96',
   ("Le Sovereign Grant doit redescendre à <strong>99,9 M£</strong> en 2027-28, une fois la <strong>rénovation</strong> de Buckingham finie.",
    "The Sovereign Grant is to fall back to <strong>£99.9m</strong> in 2027-28, once the Buckingham Palace <strong>renovation</strong> is finished."),
   'https://www.gov.uk/government/publications/report-of-the-royal-trustees-on-the-sovereign-grant-review-2026', ("GOV.UK : Royal Trustees, Sovereign Grant Review 2026", "GOV.UK: Royal Trustees, Sovereign Grant Review 2026")),
  (("19 févr. 2026", "19 Feb. 2026"), 'PBS', '#e3f2ec', '#16704f',
   ("L'ancien prince Andrew est <strong>arrêté</strong> pour une faute présumée dans ses fonctions publiques, liée à <strong>Jeffrey Epstein</strong>.",
    "The former Prince Andrew is <strong>arrested</strong> over alleged misconduct in public office, linked to <strong>Jeffrey Epstein</strong>."),
   'https://www.pbs.org/newshour/world/andrew-mountbatten-windsor-arrested-on-suspicion-of-misconduct-in-public-office-over-ties-to-epstein', ("PBS : Andrew Mountbatten-Windsor arrested", "PBS: Andrew Mountbatten-Windsor arrested")),
]
