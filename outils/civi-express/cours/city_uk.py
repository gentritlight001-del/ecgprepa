"""Cours complet « La City et l'économie » (fiche 27 du Royaume-Uni), contenu bilingue (fr, en).

Construit par `python3 outils/civi-express/cours/bati.py city_uk` (suffixe _uk). Notes de vérification : voir CLAUDE.md.
Périmètre : la Banque d'Angleterre et la bulle des mers du Sud, le Big Bang de 1986 et Canary Wharf, la crise de 2008 et le Libor, le Brexit et la place de Londres, le mini-budget de 2022, la relance de 2026 (Leeds, Mansion House, surtaxe bancaire d'octobre 2026).
Ne reprend ni l'indépendance de la Banque d'Angleterre ni Northern Rock (fiche 04), ni les privatisations (03), ni le référendum (13), ni l'inflation de 2022 (23), ni l'écart avec les régions (28).
"""
IM = 'images/'
A = '../../../../actualites/en/images/'

META = dict(fichier='la-city-et-l-economie', dossier='royaume-uni',
  titre=("La City et l'économie · Civilisation anglophone", "The City and the economy · English-speaking civilisation"),
  og="La City et l'économie", photo=IM + 'city-lloyds-2024.webp', pays='Royaume-Uni', accent='#14825a', gauche=4,
  desc=("Cours complet sur la City de Londres : de la Banque d'Angleterre au Big Bang, de la crise de 2008 au Brexit et à la taxe sur les banques de 2026, "
        "avec 10 mots pour ta copie. En français et en anglais."))

HERO = dict(h1size=56,
  kick=('Civilisation anglophone · Royaume-Uni · Fiche 27', 'Civilisation · United Kingdom · Fiche 27'),
  h1=("La City et l'économie", 'The City and the economy'),
  chapo=("La <strong>City</strong> désigne le quartier financier de Londres et, par extension, toute la finance britannique. Née en 1694 pour prêter à l'État, elle a connu le Big Bang, la crise de 2008 et le Brexit. En 2026, elle reste la deuxième place financière du monde, mais ses Bourses se vident et l'État hésite entre la taxer et la libérer. Ce cours suit cette histoire, de la Banque d'Angleterre à la taxe sur les banques.",
         "The <strong>City</strong> is the name of London's financial district and, by extension, of all British finance. Born in 1694 to lend to the state, it has lived through the Big Bang, the 2008 crisis and Brexit. In 2026 it is still the world's second financial centre, but its stock exchanges are emptying and the state hesitates between taxing it and freeing it. This course follows that history, from the Bank of England to the bank tax."),
  quote=("« … une époque que l'histoire retiendra comme le début d'un nouvel âge d'or pour la City de <span style=\"white-space: nowrap\">Londres. »</span>",
         "“… an era that history will record as the beginning of a new golden age for the City of <span style=\"white-space: nowrap\">London.”</span>"),
  qsrc=("Gordon Brown, chancelier de l'Échiquier, discours de Mansion House, 20 juin 2007, un an avant la crise financière (traduit)", "Gordon Brown, Chancellor of the Exchequer, Mansion House speech, 20 June 2007, a year before the financial crisis"),
  img=IM + 'city-gherkin-eglise.webp', pos='50% 40%',
  alt=("La tour de verre arrondie du 30 St Mary Axe, surnommée « le cornichon », dressée derrière une petite église gothique en pierre", "The rounded glass tower at 30 St Mary Axe, nicknamed “the Gherkin”, rising behind a small Gothic stone church"),
  cap=("City de Londres : l'église St Andrew Undershaft, au pied de la tour 30 St Mary Axe, surnommée « le cornichon ».", "City of London: St Andrew Undershaft church, at the foot of the tower at 30 St Mary Axe, nicknamed “the Gherkin”."),
  ess=(("L'essentiel en 3 idées", 'The key points in 3 ideas'), [
    (("Née pour financer l'État", "Born to fund the state"), ("Depuis 1694, la City prête à l'État et finance le commerce, avec des bulles et des krachs.", "Since 1694 the City has lent to the state and financed trade, with bubbles and crashes.")),
    (("Ouverte, puis disciplinée", "Opened, then disciplined"), ("Le Big Bang de 1986 l'ouvre au monde, la crise de 2008 la remet sous contrôle.", "The Big Bang of 1986 opens it to the world, the 2008 crisis puts it back under control.")),
    (("Toujours deuxième, mais fragile", "Still second, but fragile"), ("Après le Brexit et le choc de 2022, elle garde son rang mais perd des sociétés cotées.", "After Brexit and the 2022 shock, it keeps its rank but loses listed companies.")),
  ]),
)

CHAPS = [
dict(
  t=("1694 : la City naît pour financer l'État", "1694: the City is born to fund the state"),
  subs=[
    (("Une banque créée pour prêter au roi", "A bank created to lend to the king"),
     ["En 1694, le roi Guillaume III a besoin d'argent pour sa guerre contre la France. Des marchands de Londres lui prêtent <strong>1,2 million</strong> de livres, réunies en moins de deux semaines par 1 268 souscripteurs, à 8 % d'intérêt. En échange, une charte royale du 27 juillet les autorise à fonder la Banque d'Angleterre, qui gère la dette de l'État. Ce prêt est à l'origine de la dette publique britannique.",
      "In 1694 King William III needs money for his war against France. London merchants lend him <strong>£1.2 million</strong>, raised in under two weeks from 1,268 subscribers, at 8% interest. In exchange, a royal charter of 27 July authorises them to found the Bank of England, which manages the state's debt. This loan is the origin of the British national debt."]),
    (("Cafés et assureurs font naître un marché", "Coffee houses and insurers give birth to a market"),
     ["Autour de la Banque, les cafés de Londres deviennent des places d'affaires où circulent nouvelles et cours. Dans le café d'un certain Lloyd, signalé dès 1688, des armateurs et des assureurs se retrouvent pour couvrir les risques des bateaux. Ce commerce de l'<strong>assurance</strong> maritime donnera naissance à la Lloyd's, qui existe toujours et qui assure aujourd'hui bien d'autres choses que des navires.",
      "Around the Bank, London's coffee houses become business places, where news and prices circulate. In the coffee house of a certain Lloyd, mentioned as early as 1688, shipowners and insurers meet to cover the risks of ships. This maritime <strong>insurance</strong> trade will give birth to Lloyd's, which still exists and now insures many things other than ships."]),
    (("Un quartier d'un mile carré, avec son propre maire", "A square-mile district with its own mayor"),
     ["La City n'est qu'un quartier d'à peine un mile carré, d'où son surnom de « Square Mile », au cœur de Londres. Elle a gardé une organisation à part : sa propre <strong>corporation</strong>, héritée du Moyen Âge, et son propre maire, le Lord Mayor, qui n'est pas le maire de Londres. Cette autonomie ancienne explique en partie la liberté dont la finance y a longtemps joui.",
      "The City is only a district of barely a square mile, hence its nickname “the Square Mile”, in the heart of London. It has kept a separate organisation: its own <strong>corporation</strong>, inherited from the Middle Ages, and its own mayor, the Lord Mayor, who is not the Mayor of London. This old autonomy partly explains the freedom finance has long enjoyed there."]),
  ],
  side=[
    ('fig', IM + 'city-banque-1797.webp', ("Une gravure de la façade de la Banque d'Angleterre, avec une calèche et des passants devant", "An engraving of the Bank of England's frontage, with a carriage and passers-by in front"),
       ("Londres, 1797 : la Banque d'Angleterre, sur Threadneedle Street, gravée pour les éditeurs Bowles & Carver.", "London, 1797: the Bank of England on Threadneedle Street, engraved for the publishers Bowles & Carver.")),
    ('pers', IM + 'city-portrait-guillaume.webp', ("Portrait de Guillaume III", "Portrait of William III"),
       ("<b>Guillaume III</b>, roi d'Angleterre de 1689 à 1702", "<b>William III</b>, King of England from 1689 to 1702")),
    ('lignes', ("Action des mers du Sud, 1720", "South Sea shares, 1720"),
       [(("Janvier", "January"), ("128 £", "£128"), 13, '#8fcdb4'), (("Août", "August"), ("1 000 £", "£1,000"), 100, '#14825a'), (("Septembre", "September"), ("150 £", "£150"), 15, '#8fcdb4')],
       ("Royal Museums Greenwich", "Royal Museums Greenwich")),
  ],
  ret=("Dès 1694, la City vit de la dette publique et du commerce, dans un quartier à l'autonomie ancienne.",
       "From 1694 the City lives on public debt and trade, in a district with an old autonomy."),
),
dict(
  t=("1986 : le Big Bang ouvre la City au monde", "1986: the Big Bang opens the City to the world"),
  subs=[
    (("Le Big Bang supprime les vieilles barrières", "The Big Bang removes the old barriers"),
     ["Le 27 octobre 1986, la Bourse de Londres change de règles, c'est le « Big Bang ». Les commissions fixes sur les ordres de Bourse disparaissent, courtiers et teneurs de marché ne sont plus séparés, et les banques <strong>étrangères</strong> peuvent racheter les maisons de courtage. Un accord de juillet 1983 entre le gouvernement et la Bourse avait préparé ce tournant, jugé inévitable.",
      "On 27 October 1986 the London Stock Exchange changes its rules: this is the “Big Bang”. Fixed commissions on share orders disappear, brokers and market-makers are no longer kept apart, and <strong>foreign</strong> banks may buy up broking firms. A July 1983 agreement between the government and the Exchange had prepared this turning point, judged unavoidable."]),
    (("Les écrans remplacent le parquet", "Screens replace the trading floor"),
     ["La réforme fait aussi entrer l'informatique : les cours s'affichent sur écran, et les opérateurs n'ont plus besoin de se retrouver sur le parquet de la Bourse. En quelques semaines, la plus grande partie des échanges se fait par <strong>téléphone</strong> et par écran, depuis des salles de marché. Les métiers de la finance changent : on recrute des opérateurs, plus des « gentlemen » de club.",
      "The reform also brings in computing: prices appear on screens, and traders no longer need to meet on the Exchange floor. Within weeks, most trading is done by <strong>telephone</strong> and screen, from trading rooms. The trades of finance change: the City recruits traders, no longer club “gentlemen”."]),
    (("Canary Wharf héberge les banques étrangères", "Canary Wharf hosts the foreign banks"),
     ["Pour loger ces nouvelles salles de marché, la City s'étend vers l'est, sur les anciens docks de Londres, fermés en 1980. Le quartier de <strong>Canary Wharf</strong> sort de terre, et sa première grande tour ouvre en 1991. Le promoteur fait faillite dès 1992, mais les banques, souvent américaines, finissent par s'y installer, et Londres devient la base européenne de la finance mondiale.",
      "To house these new trading rooms, the City spreads eastwards, onto London's old docks, closed in 1980. The <strong>Canary Wharf</strong> district rises from the ground, and its first big tower opens in 1991. The developer goes bankrupt as early as 1992, but the banks, often American, end up moving in, and London becomes the European base of world finance."]),
  ],
  side=[
    ('fig', IM + 'city-canary-tamise.webp', ("Les tours de verre de Canary Wharf se reflétant dans la Tamise sous un ciel nuageux", "The glass towers of Canary Wharf reflected in the Thames under a cloudy sky"),
       ("Londres : les tours de Canary Wharf, le second quartier d'affaires de la capitale.", "London: the towers of Canary Wharf, the capital's second business district.")),
    ('pers', IM + 'thatcher-portrait-thatcher.webp', ("Portrait de Margaret Thatcher", "Portrait of Margaret Thatcher"),
       ("<b>Margaret Thatcher</b>, Première ministre de 1979 à 1990", "<b>Margaret Thatcher</b>, Prime Minister from 1979 to 1990")),
    ('lignes', ("Part des échanges hors du parquet", "Share of trades off the floor"),
       [(("Quelques semaines après", "A few weeks later"), ("75 %", "75%"), 79, '#8fcdb4'), (("Décembre 1986", "December 1986"), ("95 %", "95%"), 100, '#14825a')],
       ("Bank of England Quarterly Bulletin, 1987", "Bank of England Quarterly Bulletin, 1987")),
  ],
  ret=("Le Big Bang transforme la City en place financière ouverte aux banques du monde entier.",
       "The Big Bang turns the City into a financial centre open to banks from all over the world."),
),
dict(
  t=("2008-2012 : la City perd la confiance du pays", "2008-2012: the City loses the country's trust"),
  subs=[
    (("La régulation légère se révèle trop légère", "Light-touch regulation proves too light"),
     ["Pendant vingt ans, les gouvernements laissent la City se réguler presque seule, au nom de sa compétitivité. Cette <strong>régulation légère</strong> laisse grossir les risques, puis la crise de 2008 éclate. Gordon Brown reconnaîtra plus tard une grave erreur : l'autorité de contrôle avait été conçue pour gérer la faillite d'une banque isolée, non l'effondrement de tout le système.",
      "For twenty years governments leave the City to regulate itself almost alone, in the name of its competitiveness. This <strong>light-touch regulation</strong> lets risks grow, then the 2008 crisis breaks. Gordon Brown will later admit a grave mistake: the supervisory body had been designed to handle the failure of a single bank, not the collapse of the whole system."]),
    (("Un taux truqué par les banques", "A rate rigged by the banks"),
     ["En juin 2012, la banque Barclays accepte de payer une lourde amende pour avoir tenté de manipuler le <strong>Libor</strong>, le taux auquel les banques se prêtent entre elles, qui sert de référence pour des milliers de milliards de contrats. Son patron, Bob Diamond, démissionne quelques jours plus tard. Un opérateur, Tom Hayes, est condamné à de la prison, mais sa condamnation sera annulée par la justice en 2025.",
      "In June 2012 the bank Barclays agrees to pay a heavy fine for trying to manipulate <strong>Libor</strong>, the rate at which banks lend to each other, which is the benchmark for trillions of pounds of contracts. Its chief executive, Bob Diamond, resigns a few days later. A trader, Tom Hayes, is sentenced to prison, but his conviction will be quashed by the courts in 2025."]),
    (("On sépare les banques, puis on rouvre le robinet", "Banks are separated, then the tap is reopened"),
     ["Pour éviter qu'une banque de dépôt ne se ruine dans la spéculation, la loi oblige les grandes banques à <strong>séparer</strong> leurs activités de détail et de marché, règle appliquée depuis 2019. Mais le gouvernement supprime en 2023 le plafond des bonus des banquiers, imposé par l'Europe, et allège ensuite certaines règles : la City est de nouveau jugée trop bridée.",
      "To stop a deposit bank from ruining itself in speculation, the law requires big banks to <strong>separate</strong> their retail and market activities, a rule applied since 2019. But in 2023 the government scraps the cap on bankers' bonuses, imposed by Europe, and later eases some rules: the City is once again judged too constrained."]),
  ],
  side=[
    ('fig', IM + 'city-skyline.webp', ("Une vue aérienne de la City de Londres, avec ses tours de verre et la Tamise", "An aerial view of the City of London, with its glass towers and the Thames"),
       ("Londres : vue aérienne de la City et de la Tamise.", "London: aerial view of the City and the Thames.")),
    ('pers', IM + 'newlabour-portrait-brown.webp', ("Portrait de Gordon Brown", "Portrait of Gordon Brown"),
       ("<b>Gordon Brown</b>, chancelier de 1997 à 2007", "<b>Gordon Brown</b>, Chancellor from 1997 to 2007")),
    ('texte', ("L'amende de Barclays, 27 juin 2012", "Barclays' fine, 27 June 2012"),
       [("<b>290 M£</b> au total : 59,5 M£ à l'autorité britannique, 200 M$ et 160 M$ aux autorités américaines.", "<b>£290m</b> in all: £59.5m to the British authority, $200m and $160m to the American authorities.")],
       ("CFTC ; Irish Times", "CFTC; Irish Times")),
  ],
  ret=("Après 2008, la City doit rendre des comptes, mais chaque réforme est ensuite assouplie au nom de la croissance.",
       "After 2008 the City has to answer for itself, but each reform is later softened in the name of growth."),
),
dict(
  t=("2021 : le Brexit coupe la City de l'Europe", "2021: Brexit cuts the City off from Europe"),
  subs=[
    (("Le passeport financier européen disparaît", "The European financial passport disappears"),
     ["Avant le Brexit, une banque installée à Londres pouvait vendre ses services dans toute l'Union grâce au <strong>passeport européen</strong>. Cet accès s'arrête le 1er janvier 2021. Les grandes banques déplacent des équipes vers Paris, Francfort ou Dublin pour continuer à servir leurs clients européens. L'Union accorde en échange des équivalences temporaires, prolongées jusqu'en 2028 pour certains services de compensation.",
      "Before Brexit, a bank based in London could sell its services across the Union thanks to the <strong>European passport</strong>. That access ends on 1 January 2021. The big banks move some teams and jobs to Paris, Frankfurt or Dublin to keep serving their European clients. In exchange the Union grants temporary equivalences, extended until 2028 for some clearing services."]),
    (("Amsterdam dépasse Londres en Bourse", "Amsterdam overtakes London in share trading"),
     ["Dès janvier 2021, Amsterdam passe devant Londres pour les échanges d'actions en Europe. La raison est simple : une règle européenne oblige à négocier les actions de l'Union sur des places de l'Union, et plus de six milliards d'euros d'échanges quotidiens quittent la City dès le 4 janvier. C'est le signe le plus <strong>visible</strong> du Brexit, mais il ne dit pas tout sur la finance de Londres.",
      "From January 2021, Amsterdam moves ahead of London for share trading in Europe. The reason is simple: a European rule requires EU shares to be traded on EU venues, so more than six billion euros of daily trading leave the City on 4 January alone. It is the most <strong>visible</strong> sign of Brexit, but it does not tell the whole story of London's finance."]),
    (("Londres reste la deuxième place du monde", "London remains the world's second centre"),
     ["Malgré ces pertes, Londres garde son rang : les classements internationaux la placent juste derrière New York, devant Hong Kong, et la première en Europe de l'Ouest. La finance reste un <strong>poids lourd</strong> de l'économie britannique, avec plus de deux millions d'emplois, dont deux sur trois hors de Londres. Mais le marché des actions se vide, et les sociétés cotées sont moins nombreuses chaque année.",
      "Despite these losses London keeps its rank: international rankings place it just behind New York, ahead of Hong Kong, and first in Western Europe. Finance remains a <strong>heavyweight</strong> of the British economy, with over two million jobs, two in three outside London. But the stock market is emptying, and listed companies are fewer each year, even as foreign groups buy them up."]),
  ],
  side=[
    ('fig', IM + 'city-euronext-amsterdam.webp', ("Le bâtiment de brique de la Bourse d'Euronext, à Amsterdam, avec des gens sur la place", "The brick Euronext Exchange building in Amsterdam, with people on the square"),
       ("Amsterdam, septembre 2023 : la Bourse d'Euronext, sur la Beursplein.", "Amsterdam, September 2023: the Euronext Exchange, on the Beursplein.")),
    ('lignes', ("Actions échangées par jour", "Shares traded per day"),
       [(("Londres", "London"), ("8,6 Md€", "€8.6bn"), 93, '#8fcdb4'), (("Amsterdam", "Amsterdam"), ("9,2 Md€", "€9.2bn"), 100, '#14825a')],
       ("Financial Times, via Bloomberg", "Financial Times, via Bloomberg")),
    ('texte', ("Les sociétés cotées à Londres", "Companies listed in London"),
       [("<b>2 429</b> en 2015, <b>1 534</b> en mai 2026.", "<b>2,429</b> in 2015, <b>1,534</b> in May 2026.")],
       ("Fortune, d'après la Bourse", "Fortune, from the Exchange")),
  ],
  ret=("Le Brexit prive la City de son passeport européen et d'une partie de ses échanges, sans la détrôner.",
       "Brexit deprives the City of its European passport and part of its trading, without dethroning it."),
),
dict(
  t=("2022 : les marchés jugent un gouvernement", "2022: the markets judge a government"),
  subs=[
    (("Un mini-budget sans calcul de financement", "A mini-budget with no funding calculation"),
     ["Le 23 septembre 2022, quelques jours après son arrivée, le gouvernement de Liz Truss annonce des baisses d'impôts non financées. Le chef du Trésor a été renvoyé quelques semaines plus tôt, et le plan est présenté sans prévisions officielles. La réaction des <strong>marchés</strong> est immédiate : la livre tombe à son plus bas niveau historique face au dollar, et les taux d'emprunt de l'État s'envolent.",
      "On 23 September 2022, a few days after taking office, Liz Truss's government announces unfunded tax cuts. The Treasury's top official was dismissed weeks earlier, and the plan is presented without official forecasts. The reaction of the <strong>markets</strong> is immediate: the pound falls to its lowest level ever against the dollar, and the state's borrowing rates soar."]),
    (("Les fonds de pension au bord du gouffre", "Pension funds on the edge"),
     ["La hausse des taux met en danger les fonds de pension, qui avaient emprunté pour placer leurs fonds en obligations d'État. Pour éviter une spirale, la <strong>Banque d'Angleterre</strong> intervient le 28 septembre et rachète des obligations. Il s'agit d'un sauvetage des marchés, pas d'un plan de relance : la banque centrale agit pour arrêter la panique, au milieu d'une lutte contre l'inflation.",
      "The rise in rates endangers pension funds, which had borrowed to put their money into government bonds. To prevent a spiral, the <strong>Bank of England</strong> steps in on 28 September and buys bonds. It is a rescue of the markets, not a stimulus plan: the central bank acts to halt the panic, in the middle of a fight against inflation."]),
    (("Truss tombe, le Trésor est désormais encadré", "Truss falls, the Treasury is now bound"),
     ["Liz Truss démissionne le 20 octobre 2022 après quarante-neuf jours au pouvoir, le mandat le plus court de l'histoire britannique. Pour rassurer les marchés, la loi de septembre 2024 oblige désormais toute mesure fiscale importante à passer par l'<strong>Office for Budget Responsibility</strong>, un organisme indépendant qui peut publier ses propres chiffres. La leçon de 2022 est que les marchés contrôlent les budgets.",
      "Liz Truss resigns on 20 October 2022 after forty-nine days in office, the shortest tenure in British history. To reassure the markets, the law of September 2024 now requires any major tax measure to go through the <strong>Office for Budget Responsibility</strong>, an independent body that can publish its own figures. The lesson of 2022 is that the markets control budgets."]),
  ],
  side=[
    ('fig', IM + 'city-truss-demission.webp', ("Liz Truss, au pupitre devant la porte noire du 10 Downing Street, annonce sa démission", "Liz Truss, at a lectern in front of the black door of 10 Downing Street, announces her resignation"),
       ("Londres, 20 octobre 2022 : Liz Truss annonce sa démission devant le 10 Downing Street.", "London, 20 October 2022: Liz Truss announces her resignation outside 10 Downing Street.")),
    ('pers', IM + 'global-portrait-truss.webp', ("Portrait de Liz Truss", "Portrait of Liz Truss"),
       ("<b>Liz Truss</b>, Première ministre du 6 septembre au 25 octobre 2022", "<b>Liz Truss</b>, Prime Minister from 6 September to 25 October 2022")),
    ('texte', ("Le mini-budget en chiffres", "The mini-budget in figures"),
       [("Environ <b>45 Md£</b> de baisses d'impôts non financées ; livre à <b>1,03 $</b> le 26 septembre ; rachat de jusqu'à <b>65 Md£</b> d'obligations.", "About <b>£45bn</b> of unfunded tax cuts; pound at <b>$1.03</b> on 26 September; purchase of up to <b>£65bn</b> of bonds.")],
       ("Fortune ; MoneyWeek ; City A.M.", "Fortune; MoneyWeek; City A.M.")),
  ],
  ret=("En 2022, les marchés financiers imposent en quelques jours un changement de politique budgétaire.",
       "In 2022 the financial markets force a change in budget policy in a few days."),
),
dict(
  t=("2026 : relancer la City sans rejouer 2008", "2026: reviving the City without replaying 2008"),
  subs=[
    (("Reeves veut une finance qui investit au pays", "Reeves wants a finance that invests at home"),
     ["En juillet 2025, la chancelière Rachel Reeves lance les « réformes de Leeds », qui allègent des règles bancaires et simplifient l'accès à la Bourse. Un an plus tard, elle demande aux Britanniques de se transformer d'<strong>épargnants</strong> en investisseurs. Les grands fonds de pension s'engagent à placer une partie de leur argent dans des entreprises britanniques non cotées, pour financer la croissance du pays.",
      "In July 2025 Chancellor Rachel Reeves launches the “Leeds reforms”, which ease banking rules and simplify access to the stock market. A year later she asks the British to turn from <strong>savers</strong> into investors. The big pension funds commit to putting part of their money into unlisted British companies, to finance the country's growth and the investment it lacks."]),
    (("Les sociétés quittent la Bourse de Londres", "Companies leave the London stock market"),
     ["Malgré ces réformes, les sociétés cotées continuent de partir. Des entreprises connues, comme Schroders et easyJet, sont rachetées par des Américains, et la Bourse de Londres peine à attirer de nouvelles introductions. Pour réagir, les règles de cotation ont été simplifiées en <strong>juillet 2024</strong> : un seul compartiment remplace les anciens « premium » et « standard ».",
      "Despite these reforms, listed companies keep leaving. Well-known firms, like Schroders and easyJet, are bought by Americans, and the London Stock Exchange struggles to attract new flotations. In response, the listing rules were simplified in <strong>July 2024</strong>: a single segment replaces the old “premium” and “standard” ones. The reform aims to make flotations easier and cheaper."]),
    (("L'État veut à la fois taxer et libérer les banques", "The state wants both to tax and to free the banks"),
     ["Le 28 octobre 2026, le chancelier John Healey double la <strong>surtaxe</strong> sur les bénéfices des banques pour financer une aide aux ménages sur leur facture d'énergie. Il demande ensuite à la Banque d'Angleterre d'assouplir ses règles, au nom de la croissance. La banque centrale, elle, avertit que le financement de l'intelligence artificielle est complexe, circulaire et opaque.",
      "On 28 October 2026 Chancellor John Healey doubles the <strong>surcharge</strong> on banks' profits to fund help for households with their energy bills. He then asks the Bank of England to ease its rules, in the name of growth. The central bank, for its part, warns that financing for artificial intelligence is complex, circular and opaque, and that several fragilities could give way at once."]),
  ],
  side=[
    ('fig', IM + 'city-bank-of-england.webp', ("La façade à colonnes de la Banque d'Angleterre, sous un ciel gris", "The columned front of the Bank of England, under a grey sky"),
       ("Londres : la façade de la Banque d'Angleterre, sur Threadneedle Street.", "London: the front of the Bank of England, on Threadneedle Street.")),
    ('pers', IM + 'egalite-portrait-reeves.webp', ("Portrait de Rachel Reeves", "Portrait of Rachel Reeves"),
       ("<b>Rachel Reeves</b>, chancelière de l'Échiquier de juillet 2024 à juillet 2026", "<b>Rachel Reeves</b>, Chancellor of the Exchequer from July 2024 to July 2026")),
    ('lignes', ("Surtaxe sur les bénéfices des banques", "Surcharge on banks' profits"),
       [(("Avant janvier 2027", "Before January 2027"), ("3 %", "3%"), 50, '#8fcdb4'), (("Pendant 15 mois", "For 15 months"), ("6 %", "6%"), 100, '#14825a')],
       ("Budget du 28 octobre 2026 ; ITV", "Budget of 28 October 2026; ITV")),
  ],
  ret=("En 2026, l'État veut une City qui investisse dans le pays et qui paie, sans pour autant lui faire peur.",
       "In 2026 the state wants a City that invests in the country and pays, without frightening it."),
),
]

MOTS = [('the Square Mile', 'le « mile carré », la City'), ('a financial hub', 'une place financière'),
        ('light-touch regulation', 'une régulation légère'), ('a stockbroker', 'un courtier en Bourse'),
        ('a trading floor', 'une salle des marchés'), ('to rig a rate', 'truquer un taux'),
        ('passporting rights', 'le passeport financier européen'), ('to delist', 'se retirer de la Bourse'),
        ('a gilt', 'une obligation d’État britannique'), ('a bonus cap', 'un plafond des bonus')]

ARTICLE = dict(href='../../../../actualites/en/articles/uk-boe-billets-animaux.html', img=A + 'uk-boe-billets-animaux.webp',
  alt=("Les futurs billets de la Banque d'Angleterre", "The Bank of England's future banknotes"),
  meta=("Royaume-Uni · octobre 2026", "United Kingdom · October 2026"),
  titre=("Les futurs billets de la Banque d'Angleterre porteront des animaux, pas des figures historiques", "The Bank of England's future banknotes will carry animals, not historical figures"),
  resume=("En octobre 2026, la <strong>Banque d'Angleterre</strong> dévoile les animaux de ses futurs billets, qui remplaceront Churchill, Austen, Turner et Turing, et relance un débat sur la mémoire nationale.",
          "In October 2026, the <strong>Bank of England</strong> unveils the animals on its future banknotes, which will replace Churchill, Austen, Turner and Turing, and reopens a debate on national memory."))

SOURCES = [
  (("26 nov. 2026", "26 Nov. 2026"), 'Bank of England', '#e7eefb', '#25509a',
   ("La banque centrale baisse les exigences de fonds propres des grandes banques d'environ <strong>50 points de base</strong>.",
    "The central bank lowers big banks' capital requirements by about <strong>50 basis points</strong>."),
   'https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026', ("Bank of England : Financial Stability Report, November 2026", "Bank of England: Financial Stability Report, November 2026")),
  (("11 sept. 2026", "11 Sept. 2026"), 'Fortune', '#fbe9ee', '#a3244a',
   ("Plus de <strong>30</strong> sociétés cotées à Londres ont annoncé leur départ en 2026.",
    "More than <strong>30</strong> London-listed companies have announced their departure in 2026."),
   'https://fortune.com/2026/09/11/after-a-wave-of-delistings-can-londons-stock-market-reverse-the-decline/', ("Fortune : can London's stock market reverse the decline?", "Fortune: can London's stock market reverse the decline?")),
  (("14 juil. 2026", "14 July 2026"), 'HM Treasury', '#e6f3ef', '#16674f',
   ("Rachel Reeves veut « transformer les épargnants en <strong>investisseurs</strong> » à Mansion House.",
    "Rachel Reeves wants to “turn savers into <strong>investors</strong>” at Mansion House."),
   'https://www.gov.uk/government/speeches/rachel-reeves-mansion-house-2026-speech', ("HM Treasury : Mansion House 2026 speech", "HM Treasury: Mansion House 2026 speech")),
]
