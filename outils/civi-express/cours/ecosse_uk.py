"""Cours complet « L'Écosse et l'indépendance » (fiche 09 du Royaume-Uni), contenu bilingue (fr, en).

Construit par `python3 outils/civi-express/cours/bati.py ecosse_uk`. Notes de vérification : voir CLAUDE.md.
Périmètre : l'Union de 1707 et les institutions gardées, la dévolution, le SNP au pouvoir, le référendum de 2014, le Brexit et l'arrêt de la Cour suprême, le blocage de 2026.
Ne reprend pas la souveraineté du Parlement (05), le scrutin majoritaire (08), le pays de Galles (10), l'Irlande du Nord (11), l'identité anglaise (12) ni le Brexit en général (13).
"""
IM = 'images/'
A = '../../../../actualites/en/images/'

META = dict(fichier='l-ecosse-et-l-independance', dossier='royaume-uni',
  titre=("L'Écosse et l'indépendance · Civilisation anglophone", "Scotland and independence · English-speaking civilisation"),
  og="L'Écosse et l'indépendance", photo=IM + 'ecosse-rassemblement-glasgow-2019-2.webp', pays='Royaume-Uni', accent='#0b4f8a', gauche=4,
  desc=("Cours complet sur l'Écosse et l'indépendance : l'Union de 1707, la dévolution, le SNP, le référendum de 2014, l'arrêt de la Cour suprême "
        "et le blocage de 2026, avec 10 mots pour ta copie. En français et en anglais."))

HERO = dict(h1size=64,
  kick=('Civilisation anglophone · Royaume-Uni · Fiche 09', 'Civilisation · United Kingdom · Fiche 09'),
  h1=("L'Écosse et l'indépendance", 'Scotland and independence'),
  chapo=("L'Écosse est une nation de 5,5 millions d'habitants unie au reste du Royaume-Uni depuis 1707, qui a gardé son droit, son Église et son système scolaire. Depuis 1999, elle a son propre parlement à Holyrood, et le <strong>SNP</strong> (Parti national écossais), au pouvoir depuis 2007, veut l'indépendance. Après le non de 2014, le Brexit et le refus de Londres ont relancé la question, mais elle reste <strong>sans issue</strong> en 2026 : l'Écosse ne peut pas voter sans l'accord de Westminster.",
         "Scotland is a nation of 5.5 million people united with the rest of the United Kingdom since 1707, which kept its law, its Church and its school system. Since 1999 it has had its own parliament at Holyrood, and the <strong>SNP</strong> (Scottish National Party), in power since 2007, wants independence. After the no of 2014, Brexit and London's refusal revived the question, but it remains <strong>deadlocked</strong> in 2026: Scotland cannot vote without Westminster's consent."),
  quote=("« Il y aura un Parlement écossais. Pendant de longues années, ces mots ont d'abord été un espoir, puis une conviction, puis une promesse. Aujourd'hui, ils sont une <span style=\"white-space: nowrap\">réalité. »</span>",
         "“There shall be a Scottish Parliament. Through long years, those words were first a hope, then a belief, then a promise. Now they are a <span style=\"white-space: nowrap\">reality.”</span>"),
  qsrc=("Donald Dewar, Premier ministre écossais, ouverture du Parlement écossais, Édimbourg, 1er juillet 1999 (traduit)", "Donald Dewar, First Minister of Scotland, opening of the Scottish Parliament, Edinburgh, 1 July 1999"),
  img=IM + 'ecosse-rassemblement-glasgow-2019.webp', pos='50% 50%',
  alt=("Une foule agite des drapeaux écossais bleus et blancs sur une grande place de Glasgow, sous un ciel gris", "A crowd waves blue and white Scottish flags in a large square in Glasgow, under a grey sky"),
  cap=("Glasgow, 2 novembre 2019 : des milliers de manifestants indépendantistes agitent le drapeau écossais sur George Square.", "Glasgow, 2 November 2019: thousands of pro-independence marchers wave the Scottish flag on George Square."),
  ess=(("L'essentiel en 3 idées", 'The key points in 3 ideas'), [
    (("Une nation dans une union", "A nation inside a union"), ("L'Écosse s'unit à l'Angleterre en 1707 mais garde son droit, son Église et ses écoles : elle reste une nation distincte.", "Scotland joins England in 1707 but keeps its law, its Church and its schools: it remains a distinct nation.")),
    (("Un parlement sans souveraineté", "A parliament without sovereignty"), ("Holyrood légifère depuis 1999 sur la santé ou l'école, mais les affaires constitutionnelles restent à Londres.", "Holyrood has legislated on health or schools since 1999, but constitutional matters stay in London.")),
    (("Une indépendance bloquée", "Independence blocked"), ("Après le non de 2014, la Cour suprême (2022) et Londres refusent un nouveau référendum : le SNP n'a aucune voie légale.", "After the no of 2014, the Supreme Court (2022) and London refuse a new referendum: the SNP has no legal route.")),
  ]),
)

CHAPS = [
dict(
  t=("Une nation qui a gardé ses institutions", "A nation that kept its institutions"),
  subs=[
    (("1707 : l'Union naît d'une faillite et d'un compromis", "1707: the Union is born of a bankruptcy and a compromise"),
     ["À la fin du XVIIe siècle, l'Écosse est un royaume pauvre. En 1698, elle envoie des colons fonder une colonie à <strong>Darién</strong>, en Amérique centrale. L'aventure tourne au désastre et engloutit une grande partie des capitaux du pays. L'Union de 1707 apparaît alors comme un sauvetage : l'Écosse gagne l'accès au commerce anglais, et une somme versée en compensation, l'<strong>Équivalent</strong>, indemnise ses investisseurs.",
      "At the end of the seventeenth century Scotland is a poor kingdom. In 1698 it sends settlers to found a colony at <strong>Darién</strong>, in Central America. The venture ends in disaster and swallows a large part of the country's capital. The Union of 1707 then looks like a rescue: Scotland gains access to English trade, and a sum paid as compensation, called the <strong>Equivalent</strong>, reimburses its investors."]),
    (("L'Union laisse à l'Écosse son droit, son Église et ses écoles", "The Union leaves Scotland its law, its Church and its schools"),
     ["Le traité d'Union fusionne les deux parlements à Westminster, mais il laisse à l'Écosse ce qui fait son identité. Elle garde son <strong>droit</strong>, distinct du droit anglais, son Église presbytérienne et son système d'écoles et d'universités. Ces institutions ont maintenu une conscience nationale vivante pendant trois siècles : ainsi, le verdict « non prouvé », propre au droit écossais, n'a été aboli qu'en 2025.",
      "The Treaty of Union merges the two parliaments at Westminster, but it leaves Scotland what makes up its identity. It keeps its <strong>law</strong>, distinct from English law, its Presbyterian Church and its system of schools and universities. These institutions kept a national consciousness alive for three centuries: the “not proven” verdict, peculiar to Scots law, was abolished only in 2025."]),
    (("Le SNP naît en 1934 et réveille le sentiment national", "The SNP is born in 1934 and awakens national feeling"),
     ["Le <strong>Parti national écossais</strong> naît le 7 avril 1934, mais il reste longtemps marginal. Sa percée vient dans les années 1970 avec le pétrole de la mer du Nord : son slogan, « <em>It's Scotland's oil</em> » (« c'est le pétrole de l'Écosse »), séduit, et en octobre 1974 il obtient onze députés, avec un peu plus de 30 % des voix en Écosse. Londres garde longtemps un rapport sur les revenus pétroliers, publié seulement en 2005.",
      "The <strong>Scottish National Party</strong> is born on 7 April 1934, but it remains marginal for a long time. Its breakthrough comes in the 1970s with North Sea oil: its slogan, “<em>It's Scotland's oil</em>”, appeals, and in October 1974 it wins eleven MPs, with a little over 30% of the vote in Scotland. London keeps for years a report on oil revenues, published only in 2005."]),
  ],
  side=[
    ('fig', IM + 'ecosse-articles-union-1707-2.webp', ("Un document manuscrit ancien, intitulé « Articles of Union » en grandes lettres ornées", "An old handwritten document, titled “Articles of Union” in large ornate lettering"),
       ("Les « Articles of Union », le traité d'union entre l'Angleterre et l'Écosse, conclu le 22 juillet 1706.", "The “Articles of Union”, the union treaty between England and Scotland, concluded on 22 July 1706.")),
    ('texte', ("Le coût de l'échec de Darién", "The cost of the Darién failure"),
       [("Environ <b>2 000 morts</b> et près d'un quart des liquidités du pays perdues.", "About <b>2,000 dead</b> and nearly a quarter of the country's liquid assets lost.")],
       ("Musée national d'Écosse", "National Museum of Scotland")),
    ('texte', ("Le montant de l'Équivalent", "The amount of the Equivalent"),
       [("L'article 15 du traité fixe l'indemnité à <b>398 085 £</b>.", "Article 15 of the treaty sets the compensation at <b>£398,085</b>.")],
       ("Traité d'Union, 1707", "Treaty of Union, 1707")),
  ],
  ret=("Née d'une faillite, l'Union laisse à l'Écosse son droit, son Église et ses écoles : la nation survit dans l'État britannique.",
       "Born of a bankruptcy, the Union leaves Scotland its law, its Church and its schools: the nation survives within the British state."),
),
dict(
  t=("La dévolution : un parlement sans souveraineté", "Devolution: a parliament without sovereignty"),
  subs=[
    (("1979 : un oui qui ne suffit pas", "1979: a yes that is not enough"),
     ["Le premier référendum sur un parlement écossais a lieu le 1er mars 1979. Le oui l'emporte avec 51,6 % des voix, mais il ne représente que <strong>32,9 % des inscrits</strong>. Or la loi exigeait que 40 % des inscrits votent oui, et le projet est abandonné. Deux mois plus tard, les conservateurs de Margaret Thatcher arrivent au pouvoir, et ils ne sont pas favorables à un parlement écossais.",
      "The first referendum on a Scottish parliament takes place on 1 March 1979. Yes wins with 51.6% of the vote, but it represents only <strong>32.9% of the electorate</strong>. The law required 40% of registered voters to vote yes, and the plan is dropped. Two months later Margaret Thatcher's Conservatives take power, and they do not favour a Scottish parliament."]),
    (("Le « Claim of Right » de 1989 prépare le consensus", "The 1989 “Claim of Right” prepares the consensus"),
     ["Sous les gouvernements conservateurs, les partis d'opposition et la société civile écossais construisent un projet commun. Le 30 mars 1989, la plupart des députés écossais, dont Gordon Brown, signent à Édimbourg le <strong>Claim of Right</strong>, qui proclame la souveraineté du peuple écossais. Ce texte n'a aucune force légale, mais il fonde l'idée que les Écossais, et non Westminster, ont le <strong>dernier mot</strong>.",
      "Under the Conservative governments Scottish opposition parties and civil society build a common project. On 30 March 1989 most Scottish MPs, including Gordon Brown, sign the <strong>Claim of Right</strong> in Edinburgh, which proclaims the sovereignty of the Scottish people. The text has no legal force, but it founds the idea that the Scots, not Westminster, have the <strong>last word</strong>."]),
    (("1997-1999 : le oui l'emporte, et Holyrood ouvre", "1997-1999: yes wins, and Holyrood opens"),
     ["Après la victoire du Labour en 1997, un nouveau référendum, le 11 septembre, donne <strong>74,3 %</strong> de oui à un parlement et 63,5 % au pouvoir de lever l'impôt. Le Scotland Act de 1998 crée le Parlement, élu en 1999 au scrutin mixte, qui exerce les compétences non réservées : santé, éducation, justice, transports. La défense, la politique étrangère, la monnaie et la Constitution restent à <strong>Westminster</strong>.",
      "After Labour's victory in 1997 a new referendum, on 11 September, gives <strong>74.3%</strong> yes to a parliament and 63.5% to the power to levy tax. The Scotland Act 1998 creates the Parliament, elected in 1999 by a mixed system, which exercises the non-reserved powers: health, education, justice, transport. Defence, foreign policy, currency and the Constitution stay with <strong>Westminster</strong>."]),
  ],
  side=[
    ('fig', IM + 'ecosse-holyrood-chambre.webp', ("L'hémicycle du Parlement écossais, avec ses rangées de sièges en bois clair sous un plafond de poutres", "The chamber of the Scottish Parliament, with its rows of light wooden seats under a beamed ceiling"),
       ("Édimbourg, 4 mai 2015 : l'hémicycle du Parlement écossais, dans le quartier de Holyrood.", "Edinburgh, 4 May 2015: the chamber of the Scottish Parliament, in the Holyrood district.")),
    ('pers', IM + 'ecosse-portrait-dewar.webp', ("Portrait de Donald Dewar", "Portrait of Donald Dewar"),
       ("<b>Donald Dewar</b>, premier chef du gouvernement écossais, de 1999 à sa mort en 2000", "<b>Donald Dewar</b>, first head of the Scottish government, from 1999 until his death in 2000")),
    ('texte', ("Ce que dit le Claim of Right", "What the Claim of Right says"),
       [("« Le droit souverain du peuple écossais de déterminer la forme de gouvernement la mieux adaptée à ses besoins. »", "“The sovereign right of the Scottish people to determine the form of Government best suited to their needs.”")],
       ("Claim of Right, 30 mars 1989", "Claim of Right, 30 March 1989")),
  ],
  ret=("Un oui trop faible en 1979, un oui massif en 1997 : l'Écosse obtient un parlement, mais sans souveraineté.",
       "A yes too weak in 1979, a massive yes in 1997: Scotland gets a parliament, but without sovereignty."),
),
dict(
  t=("Le SNP au pouvoir, de 2007 à aujourd'hui", "The SNP in power, from 2007 to today"),
  subs=[
    (("2007 : le SNP gagne d'une courte tête", "2007: the SNP wins by a short head"),
     ["Aux élections de 2007, le SNP arrive en tête de justesse, avec 47 sièges contre 46 pour le Labour, qui dominait l'Écosse depuis la dévolution. Son chef <strong>Alex Salmond</strong> devient Premier ministre le 16 mai et gouverne sans majorité, en négociant loi par loi. Il se présente comme un gestionnaire compétent plus que comme un indépendantiste : cette image rassure les électeurs, qui lui donnent une seconde chance.",
      "At the 2007 election the SNP comes first by a whisker, with 47 seats against 46 for Labour, which had dominated Scotland since devolution. Its leader <strong>Alex Salmond</strong> becomes First Minister on 16 May and governs without a majority, negotiating bill by bill. He presents himself as a competent manager more than as a separatist: this image reassures voters, who give him a second chance."]),
    (("2011 : une majorité que le scrutin devait empêcher", "2011: a majority the voting system was meant to prevent"),
     ["Le scrutin mixte de Holyrood avait été conçu pour empêcher toute majorité absolue. Le 5 mai 2011, pourtant, le SNP remporte <strong>69 sièges sur 129</strong>, la première majorité absolue depuis la création du Parlement. Salmond peut alors exiger un référendum d'indépendance. En octobre 2012, l'accord d'Édimbourg, signé avec David Cameron, donne à Holyrood le pouvoir d'organiser le vote, mais seulement pour une fois.",
      "Holyrood's mixed system had been designed to prevent any absolute majority. On 5 May 2011, however, the SNP wins <strong>69 seats out of 129</strong>, the first absolute majority since the creation of the Parliament. Salmond can then demand an independence referendum. In October 2012 the Edinburgh Agreement, signed with David Cameron, gives Holyrood the power to hold the vote, but only for this one time."]),
    (("Un parti qui domine, mais n'est plus majoritaire", "A party that dominates, but is no longer a majority"),
     ["En 2015, le SNP remporte 56 des 59 sièges écossais à Westminster, avec la moitié des voix. Il arrive en tête à Holyrood à chaque élection depuis 2007. Mais le 7 mai 2026, avec <strong>58 sièges</strong>, il termine sept sièges sous la majorité absolue, face à des adversaires divisés : le Labour, <strong>Reform UK</strong>, les Verts et les conservateurs se partagent le reste, et la participation reste modeste.",
      "In 2015 the SNP wins 56 of the 59 Scottish seats at Westminster, with half the vote. It has come first at Holyrood at every election since 2007. But on 7 May 2026, with <strong>58 seats</strong>, it finishes seven seats short of an absolute majority, facing divided opponents: Labour, <strong>Reform UK</strong>, the Greens and the Conservatives share the rest, and turnout stays modest."]),
  ],
  side=[
    ('fig', IM + 'ecosse-salmond-2008-2.webp', ("Alex Salmond, souriant, signant un document à une table, un drapeau derrière lui", "Alex Salmond, smiling, signing a document at a table, with a flag behind him"),
       ("Édimbourg, 16 mai 2008 : Alex Salmond, Premier ministre écossais, signe un accord avec l'Irlande du Nord.", "Edinburgh, 16 May 2008: Alex Salmond, First Minister of Scotland, signs an agreement with Northern Ireland.")),
    ('lignes', ("Sièges à Holyrood, mai 2026", "Seats at Holyrood, May 2026"),
       [(("SNP", "SNP"), ("58", "58"), 100, '#0b4f8a'), (("Reform UK", "Reform UK"), ("17", "17"), 29, '#9db4de'), (("Labour", "Labour"), ("17", "17"), 29, '#9db4de'), (("Verts", "Greens"), ("15", "15"), 26, '#9db4de')],
       ("SPICe, 12 mai 2026 · majorité à 65", "SPICe, 12 May 2026 · majority at 65")),
  ],
  ret=("Le SNP gouverne depuis 2007 : il a dominé la vie politique, mais ses 58 sièges de 2026 ne font plus une majorité.",
       "The SNP has governed since 2007: it has dominated political life, but its 58 seats in 2026 no longer make a majority."),
),
dict(
  t=("2014 : le référendum d'indépendance", "2014: the independence referendum"),
  subs=[
    (("Un référendum voulu, organisé, et jusqu'au vote à 16 ans", "A referendum wanted, organised, with even the vote at 16"),
     ["Le référendum est organisé selon des règles que le SNP a obtenues. Le 26 novembre 2013, il publie un <strong>livre blanc</strong>, « Scotland's Future », de six cent cinquante pages, qui répond à près de 650 questions sur la monnaie, l'Union européenne ou le pétrole. Une loi de 2013 abaisse l'âge du vote à <strong>16 ans</strong> pour ce seul scrutin : c'est la première fois au Royaume-Uni qu'on vote si jeune.",
      "The referendum is organised under rules the SNP has obtained. On 26 November 2013 it publishes a <strong>white paper</strong>, “Scotland's Future”, of six hundred and fifty pages, answering nearly 650 questions on currency, the European Union or oil. A 2013 act lowers the voting age to <strong>16</strong> for this vote alone: it is the first time in the United Kingdom that people vote so young."]),
    (("La question de la monnaie fait basculer la campagne", "The currency question tips the campaign"),
     ["Le camp du non, mené par Alistair Darling, s'attaque au point faible du projet : la monnaie. Le 13 février 2014, le chancelier George Osborne annonce à Édimbourg, avec Ed Balls et Danny Alexander, que l'Écosse indépendante <strong>ne gardera pas la livre</strong>. Quelques jours avant le vote, un sondage donne le oui en tête, et les trois grands partis promettent « le Vow », de nouveaux pouvoirs pour Holyrood.",
      "The no campaign, led by Alistair Darling, attacks the project's weak point: currency. On 13 February 2014 Chancellor George Osborne announces in Edinburgh, with Ed Balls and Danny Alexander, that an independent Scotland <strong>will not keep the pound</strong> in a currency union. A few days before the vote a poll puts yes ahead, and the three main parties promise “the Vow”, new powers for Holyrood."]),
    (("18 septembre 2014 : le non l'emporte nettement", "18 September 2014: no wins clearly"),
     ["Le 18 septembre 2014, le <strong>non</strong> l'emporte avec plus de deux millions de voix, mais le oui réunit près de la moitié des votants. La participation est exceptionnelle, et les perdants parlent d'un oui qui a mobilisé comme jamais. Après le vote, la commission Smith propose de nouveaux pouvoirs, repris dans le Scotland Act de 2016, qui donne à Holyrood la main sur une partie de l'impôt.",
      "On 18 September 2014 <strong>no</strong> wins with more than two million votes, but yes gathers nearly half of those voting. Turnout is exceptional, and the losers speak of a yes that mobilised as never before. After the vote the Smith Commission proposes new powers, taken up in the Scotland Act 2016, which gives Holyrood control over part of income tax."]),
  ],
  side=[
    ('fig', IM + 'ecosse-referendum-perth-2014.webp', ("Le panneau d'une église affichant côte à côte une affiche « Yes » et une affiche « No Thanks »", "A church noticeboard showing a “Yes” poster and a “No Thanks” poster side by side"),
       ("Perth, 17 septembre 2014, veille du vote : le panneau d'une église affiche côte à côte « Yes » et « No Thanks ».", "Perth, 17 September 2014, the eve of the vote: a church noticeboard displays “Yes” and “No Thanks” side by side.")),
    ('lignes', ("Résultat du référendum", "Referendum result"),
       [(("Non", "No"), ("55,3 %", "55.3%"), 100, '#0b4f8a'), (("Oui", "Yes"), ("44,7 %", "44.7%"), 81, '#9db4de')],
       ("Commission électorale", "Electoral Commission")),
    ('texte', ("Une participation record", "A record turnout"),
       [("<b>84,6 %</b> des inscrits ont voté, jeunes de 16 ans compris.", "<b>84.6%</b> of registered voters took part, 16-year-olds included.")],
       ("Commission électorale", "Electoral Commission")),
  ],
  ret=("En 2014, 55 % des Écossais disent non à l'indépendance, mais le débat a mobilisé comme jamais et change la donne.",
       "In 2014, 55% of Scots say no to independence, but the debate mobilised as never before and changed the game."),
),
dict(
  t=("Brexit et blocage : la voie légale se ferme", "Brexit and deadlock: the legal route closes"),
  subs=[
    (("2016 : l'Écosse vote pour rester, le Royaume-Uni pour partir", "2016: Scotland votes to remain, the UK votes to leave"),
     ["En juin 2016, l'Écosse vote à 62 % pour <strong>rester dans l'Union européenne</strong>, alors que le Royaume-Uni vote pour partir : le Brexit relance la question. Le SNP y voit un changement de circonstances : en 2014, les Écossais ont choisi de rester dans un Royaume-Uni alors membre de l'Union, et ils en sortent malgré eux. Londres refuse un second référendum, qui devait être un vote « une fois par génération ».",
      "In June 2016 Scotland votes 62% to <strong>remain in the European Union</strong>, while the United Kingdom votes to leave: Brexit revives the question. The SNP sees a change of circumstances: in 2014 the Scots chose to stay in a United Kingdom then a member of the Union, and they are leaving it in spite of themselves. London refuses a second referendum, which was meant to be a vote “once in a generation”."]),
    (("2022 : la Cour suprême ferme la porte à un vote unilatéral", "2022: the Supreme Court shuts the door on a unilateral vote"),
     ["Le 14 janvier 2020, Boris Johnson refuse de donner à Holyrood le pouvoir d'organiser un référendum. Le gouvernement écossais saisit alors la <strong>Cour suprême</strong> pour savoir s'il peut le faire seul. Le 23 novembre 2022, la Cour répond à l'unanimité que non : l'indépendance touche à l'Union, qui est une compétence <strong>réservée</strong> à Westminster. La voie judiciaire est fermée, et seule reste la voie politique.",
      "On 14 January 2020 Boris Johnson refuses to give Holyrood the power to hold a referendum. The Scottish government then asks the <strong>Supreme Court</strong> whether it can do so alone. On 23 November 2022 the Court answers unanimously that it cannot: independence touches the Union, which is a matter <strong>reserved</strong> to Westminster. The judicial route is closed, and only the political route remains."]),
    (("De Sturgeon à Swinney : un SNP sans issue", "From Sturgeon to Swinney: an SNP with no way out"),
     ["Le 15 février 2023, Nicola Sturgeon, Première ministre depuis 2014, annonce sa démission après huit ans de blocage. Son successeur <strong>John Swinney</strong>, en poste depuis 2024, mène la même bataille. Après les élections de mai 2026, le Parlement écossais vote par 72 voix contre 55 une demande d'accord de Westminster, mais Andy Burnham, nouveau Premier ministre, répond en juillet que l'indépendance est <strong>exclue</strong>.",
      "On 15 February 2023 Nicola Sturgeon, First Minister since 2014, announces her resignation after eight years of deadlock. Her successor <strong>John Swinney</strong>, in post since 2024, fights the same battle. After the May 2026 election the Scottish Parliament votes by 72 votes to 55 a request for Westminster's consent, but Andy Burnham, the new Prime Minister, answers in July that independence is <strong>off limits</strong>."]),
  ],
  side=[
    ('fig', IM + 'ecosse-drapeaux-europe-2019-2.webp', ("Un drapeau écossais bleu frappé des étoiles de l'Union européenne et un drapeau catalan indépendantiste flottent au-dessus d'une foule", "A blue Scottish flag with the stars of the European Union and a Catalan independence flag fly above a crowd"),
       ("Glasgow, 2 novembre 2019 : un drapeau écossais aux étoiles européennes et un drapeau catalan indépendantiste.", "Glasgow, 2 November 2019: a Scottish flag with the European stars and a Catalan independence flag.")),
    ('pers', IM + 'ecosse-portrait-sturgeon.webp', ("Portrait de Nicola Sturgeon", "Portrait of Nicola Sturgeon"),
       ("<b>Nicola Sturgeon</b>, Première ministre d'Écosse de 2014 à 2023", "<b>Nicola Sturgeon</b>, First Minister of Scotland from 2014 to 2023")),
    ('texte', ("Un jugement sans appel", "A judgement with no appeal"),
       [("La Cour suprême a jugé que le Parlement écossais n'a pas le pouvoir de légiférer pour un référendum d'indépendance : <b>[2022] UKSC 31</b>.", "The Supreme Court ruled that the Scottish Parliament has no power to legislate for an independence referendum: <b>[2022] UKSC 31</b>.")],
       ("Cour suprême du Royaume-Uni", "UK Supreme Court")),
  ],
  ret=("Le Brexit relance l'indépendance, mais la Cour suprême et Londres ferment les portes : sans accord de Westminster, pas de vote.",
       "Brexit revives independence, but the Supreme Court and London close the doors: without Westminster's consent, no vote."),
),
dict(
  t=("Où en est l'indépendance en 2026 ?", "Where does independence stand in 2026?"),
  subs=[
    (("Une opinion coupée en deux, qui a d'autres priorités", "An opinion split in two, with other priorities"),
     ["Un sondage Ipsos de novembre 2026 pour STV montre une Écosse partagée en deux : parmi ceux qui ont un avis, <strong>50 % disent oui</strong> à l'indépendance et 50 % non. Pourtant, l'indépendance ne figure pas dans les <strong>dix priorités</strong> des Écossais. Le SNP doit donc convaincre des électeurs qui la soutiennent sans la juger urgente, et la question du référendum divise même ses partisans sur le calendrier.",
      "An Ipsos poll for STV in November 2026 shows a Scotland split in two: among those with an opinion, <strong>50% say yes</strong> to independence and 50% no. Yet independence is not among Scots' <strong>top ten priorities</strong>. The SNP must therefore convince voters who support it without finding it urgent, and the referendum question divides even its supporters over the timetable."]),
    (("Cardiff, septembre 2026 : trois nations demandent un vote", "Cardiff, September 2026: three nations ask for a vote"),
     ["Le 14 septembre 2026, les dirigeants indépendantistes d'Écosse, du pays de Galles et d'Irlande du Nord se réunissent à <strong>Cardiff</strong> pour réclamer chacun un référendum. Cette réunion montre que la question n'est plus seulement écossaise : Londres juge pourtant un nouveau vote « hors de question ». Le geste a surtout une valeur de <strong>symbole</strong>, car aucune des trois nations n'a le pouvoir de l'organiser seule.",
      "On 14 September 2026 the pro-independence leaders of Scotland, Wales and Northern Ireland meet in <strong>Cardiff</strong> to demand a referendum each. The meeting shows that the question is no longer only Scottish: London, however, considers a new vote “out of the question”. The gesture is above all <strong>symbolic</strong>, since none of the three nations has the power to hold one alone."]),
    (("Quelles issues pour le SNP ?", "What ways out for the SNP?"),
     ["Le SNP dispose de trois pistes. Il peut obtenir l'accord de Londres, que Burnham refuse, mais que l'opinion pourrait un jour imposer. Il peut transformer une élection en vote sur l'indépendance, sans valeur légale. Il peut enfin attendre un changement de majorité à Westminster. Le rapprochement avec l'Union européenne voulu par Burnham pourrait aussi <strong>relancer</strong> le débat, selon plusieurs analystes.",
      "The SNP has three options. It can obtain London's consent, which Burnham refuses, but which public support might one day force. It can turn an election into a vote on independence, but without legal value. It can finally wait for a change of majority at Westminster. The rapprochement with the European Union, wanted by Burnham, might also <strong>revive</strong> the debate, according to several analysts."]),
  ],
  side=[
    ('fig', IM + 'ecosse-royal-mile.webp', ("La Royal Mile à Édimbourg, une rue pavée très fréquentée, avec une haute tour et une flèche d'église en arrière-plan", "The Royal Mile in Edinburgh, a busy cobbled street, with a tall tower and a church spire in the background"),
       ("Édimbourg : la Royal Mile, rue principale de la vieille ville, animée de passants.", "Edinburgh: the Royal Mile, the main street of the old town, busy with passers-by.")),
    ('pers', IM + 'ecosse-portrait-swinney.webp', ("Portrait de John Swinney", "Portrait of John Swinney"),
       ("<b>John Swinney</b>, Premier ministre d'Écosse depuis 2024", "<b>John Swinney</b>, First Minister of Scotland since 2024")),
    ('lignes', ("Un nouveau référendum ?", "A new referendum?"),
       [(("D'ici cinq ans", "Within five years"), ("45 %", "45%"), 100, '#0b4f8a'), (("Plus tard", "Later"), ("23 %", "23%"), 51, '#9db4de'), (("Jamais", "Never"), ("27 %", "27%"), 60, '#9db4de')],
       ("Ipsos pour STV, novembre 2026", "Ipsos for STV, November 2026")),
  ],
  ret=("L'Écosse est coupée en deux et l'indépendance n'est pas sa priorité : tant que Londres refuse, le SNP n'a pas de voie légale.",
       "Scotland is split in two and independence is not its priority: as long as London refuses, the SNP has no legal route."),
),
]

MOTS = [('devolution', 'la dévolution, le transfert de pouvoirs'), ('home rule', "l'autonomie"), ('an independence referendum', "un référendum d'indépendance"),
        ('a nationalist', 'un nationaliste, un indépendantiste'), ('a unionist', "un unioniste, partisan de l'Union"), ('self-determination', "l'autodétermination"),
        ('a mandate', 'un mandat donné par les urnes'), ('reserved matters', 'les compétences réservées à Londres'), ('once in a generation', 'une fois par génération'),
        ('the constitutional question', 'la question constitutionnelle')]

ARTICLE = dict(href='../../../../actualites/en/articles/uk-first-ministers-independence-cardiff-2026.html', img=A + 'uk-first-ministers-independence-cardiff-2026.webp',
  alt=("Les First Ministers d'Écosse, du pays de Galles et d'Irlande du Nord réunis à Cardiff", "The First Ministers of Scotland, Wales and Northern Ireland gathered in Cardiff"),
  meta=("Royaume-Uni · septembre 2026", "United Kingdom · September 2026"),
  titre=("Indépendance : les First Ministers d'Irlande du Nord, d'Écosse et du Pays de Galles se sont réunis à Cardiff", "Independence: the First Ministers of Northern Ireland, Scotland and Wales have met in Cardiff"),
  resume=("Le 14 septembre 2026 à Cardiff, les dirigeants indépendantistes d'Écosse, du pays de Galles et d'Irlande du Nord réclament des <strong>référendums</strong> ; Londres juge un nouveau vote « hors de question ».",
          "On 14 September 2026 in Cardiff, the pro-independence leaders of Scotland, Wales and Northern Ireland call for <strong>referendums</strong>; London considers a new vote “out of the question”."))

SOURCES = [
  (("25 nov. 2026", "25 Nov. 2026"), 'STV News', '#e7eefb', '#1d4f9c',
   ("Ipsos : l'indépendance à <strong>50 / 50</strong>, mais absente des dix priorités des Écossais.",
    "Ipsos: independence at <strong>50 / 50</strong>, but absent from the ten priorities of the Scots."),
   'https://news.stv.tv/politics/snp-ahead-in-stvs-westminster-opinion-poll-but-burnham-bounce-gives-hope-to-labour', ("STV News : Ipsos poll, November 2026", "STV News: Ipsos poll, November 2026")),
  (("12 mai 2026", "12 May 2026"), 'Scottish Parliament', '#f1e8f6', '#6b2c86',
   ("Le SNP obtient <strong>58 sièges</strong> sur 129, sept de moins que la majorité absolue.",
    "The SNP wins <strong>58 seats</strong> out of 129, seven short of an absolute majority."),
   'https://www.parliament.scot/chamber-and-committees/research-prepared-for-parliament/research-briefings/2026/5/12/sb-2626', ("SPICe : Election 2026 briefing", "SPICe: Election 2026 briefing")),
  (("23 nov. 2022", "23 Nov. 2022"), 'UK Supreme Court', '#e4f2ef', '#16705f',
   ("À l'unanimité : pas de référendum d'indépendance sans l'<strong>accord de Westminster</strong>.",
    "Unanimously: no independence referendum without <strong>Westminster's consent</strong>."),
   'https://www.supremecourt.uk/cases/uksc-2022-0098', ("Supreme Court : Reference by the Lord Advocate", "Supreme Court: Reference by the Lord Advocate")),
]
