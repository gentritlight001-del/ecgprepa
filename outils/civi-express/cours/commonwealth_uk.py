"""Cours complet « Le Commonwealth » (fiche 16 du Royaume-Uni), contenu bilingue (fr, en).

Construit par `python3 outils/civi-express/cours/bati.py commonwealth_uk`. Notes de vérification : voir CLAUDE.md.
Périmètre : l'association elle-même : des dominions à Balfour (1926) et à Westminster (1931), la déclaration de Londres (1949), un club de valeurs (apartheid, Édimbourg 1986, suspensions), les royaumes et les républiques (Barbade, Australie, Jamaïque), les nouveaux membres sans lien avec Londres, le sommet d'Antigua, les observateurs et les Jeux de Glasgow.
Ne reprend ni l'Empire, Suez et Hong Kong (01), ni la monarchie (06), ni les excuses, les réparations et les statues (17) : le discours du roi à Antigua et la question de l'esclavage restent à la fiche 17.
"""
IM = 'images/'
A = '../../../../actualites/en/images/'

META = dict(fichier='le-commonwealth', dossier='royaume-uni',
  titre=("Le Commonwealth · Civilisation anglophone", "The Commonwealth · English-speaking civilisation"),
  og="Le Commonwealth", photo=IM + 'commonwealth-drapeaux-westminster-2.webp', pays='Royaume-Uni', accent='#2a7ab0', gauche=4,
  desc=("Cours complet sur le Commonwealth : des dominions à la déclaration de Londres, un club de valeurs, les royaumes et les républiques, "
        "les nouveaux membres et le sommet d'Antigua de 2026, avec 10 mots pour ta copie. En français et en anglais."))

HERO = dict(h1size=72,
  kick=('Civilisation anglophone · Royaume-Uni · Fiche 16', 'Civilisation · United Kingdom · Fiche 16'),
  h1=("Le Commonwealth", 'The Commonwealth'),
  chapo=("Le Commonwealth est une association de 56 pays, née de l'Empire britannique, qui réunit 2,7 milliards d'habitants autour d'une <strong>langue</strong>, d'institutions et de valeurs communes. Sans pouvoir ni armée, il tient par l'habitude, le sport et le réseau. Il a changé de nature en un siècle : d'un empire de dominions, il est devenu un club libre où l'on entre et d'où l'on sort, parfois en rompant avec la Couronne, comme l'a fait la Barbade en 2021.",
         "The Commonwealth is an association of 56 countries, born of the British Empire, bringing together 2.7 billion people around a <strong>language</strong>, institutions and shared values. Without power or an army, it holds together through habit, sport and networks. It has changed nature in a century: from an empire of dominions it has become a free club one joins and leaves, sometimes by breaking with the Crown, as Barbados did in 2021."),
  quote=("« Ma vie entière, qu'elle soit longue ou courte, sera consacrée à votre service et au service de notre grande famille <span style=\"white-space: nowrap\">impériale. »</span>",
         "“My whole life whether it be long or short shall be devoted to your service and the service of our great imperial <span style=\"white-space: nowrap\">family.”</span>"),
  qsrc=("La princesse Élisabeth, future Élisabeth II, discours de ses 21 ans, Afrique du Sud, 21 avril 1947 (traduit)", "Princess Elizabeth, the future Elizabeth II, speech on her 21st birthday, South Africa, 21 April 1947"),
  img=IM + 'commonwealth-drapeaux-westminster.webp', pos='60% 50%',
  alt=("Une rangée de drapeaux de pays membres flotte sur Parliament Square, devant Big Ben et le palais de Westminster", "A row of member countries' flags flies on Parliament Square in front of Big Ben and the Palace of Westminster"),
  cap=("Londres, 11 mars 2013 : les drapeaux des pays membres flottent sur Parliament Square pour la Journée du Commonwealth.", "London, 11 March 2013: the flags of member countries fly on Parliament Square for Commonwealth Day."),
  ess=(("L'essentiel en 3 idées", 'The key points in 3 ideas'), [
    (("Un empire devenu club", "An empire become a club"), ("Après Balfour (1926) et Westminster (1931), la déclaration de Londres de 1949 permet à l'Inde de rester membre en devenant une république.", "After Balfour (1926) and Westminster (1931), the 1949 London Declaration lets India stay a member as a republic.")),
    (("Un club de valeurs, parfois contre Londres", "A club of values, sometimes against London"), ("Apartheid, boycott des Jeux de 1986, suspensions : l'association défend ses principes, même face au Royaume-Uni.", "Apartheid, the 1986 Games boycott, suspensions: the association defends its principles, even against the United Kingdom.")),
    (("Un réseau sans pouvoir, mais qui attire", "A network without power, but attractive"), ("Le Gabon et le Togo l'ont rejoint en 2022, alors que les royaumes se font républiques, l'un après l'autre.", "Gabon and Togo joined it in 2022, while realms become republics, one after another.")),
  ]),
)

CHAPS = [
dict(
  t=("De l'Empire aux dominions, de 1914 à 1931", "From Empire to dominions, from 1914 to 1931"),
  subs=[
    (("La guerre donne aux dominions le droit de parler", "The war gives the dominions the right to speak"),
     ["Pendant la Première Guerre mondiale, le Canada, l'Australie, la Nouvelle-Zélande et l'Afrique du Sud envoient des centaines de milliers d'hommes combattre pour la Grande-Bretagne, et en perdent des dizaines de milliers. Ils en tirent une conséquence : ayant payé le prix de l'Empire, ils veulent désormais être consultés. En 1919, ils signent le traité de Versailles en leur propre nom, comme des <strong>États</strong>.",
      "During the First World War Canada, Australia, New Zealand and South Africa send hundreds of thousands of men to fight for Britain, and lose tens of thousands of them. They draw a clear conclusion: having paid such a price for the Empire, they now want to be consulted on its decisions. In 1919 they sign the Treaty of Versailles in their own name, as <strong>states</strong>."]),
    (("1926 : des communautés autonomes, égales en statut", "1926: autonomous communities, equal in status"),
     ["En 1926, la conférence impériale de Londres adopte la déclaration Balfour, du nom du président de son comité. Elle définit la Grande-Bretagne et les dominions comme des « <strong>communautés autonomes</strong> », égales en statut, qu'unissent la fidélité à la Couronne et la libre association, sans qu'aucune soit subordonnée à l'autre. L'idée de Commonwealth commence à remplacer celle d'Empire.",
      "In 1926 the Imperial Conference in London adopts the Balfour Declaration, named after the chairman of its committee. It defines Britain and the dominions as “<strong>autonomous communities</strong>”, equal in status, united by allegiance to the Crown and free association, with none subordinate to another. The idea of a Commonwealth begins to replace that of Empire."]),
    (("1931 : Westminster renonce à légiférer pour eux", "1931: Westminster stops legislating for them"),
     ["Le statut de Westminster, voté le 11 décembre 1931, traduit la déclaration en droit : le Parlement britannique ne peut plus faire de lois pour un dominion sans son accord. Chaque dominion devient libre de ses lois, de sa diplomatie et de sa défense. Mais le lien avec la <strong>Couronne</strong> demeure le ciment du système, et chaque pays doit encore adopter le statut à son rythme.",
      "The Statute of Westminster, passed on 11 December 1931, turns the declaration into law: the British Parliament can no longer make laws for a dominion without its consent. Each dominion becomes free in its laws, its diplomacy and its defence. But the link with the <strong>Crown</strong> remains the cement of the system, and each country must still adopt the statute at its own pace."]),
  ],
  side=[
    ('fig', IM + 'commonwealth-conference-1926.webp', ("Des dirigeants en habit de soirée, debout et assis sur deux rangs, posent devant une tenture", "Leaders in evening dress, standing and seated in two rows, pose in front of a curtain"),
       ("Londres, 1926 : George V et les dirigeants des dominions, à la conférence impériale.", "London, 1926: George V and the dominion heads of government, at the Imperial Conference.")),
    ('texte', ("Une adoption à retardement", "A delayed adoption"),
       [("L'Australie adopte le statut en <b>1942</b>, la Nouvelle-Zélande en <b>1947</b>, Terre-Neuve jamais.", "Australia adopts the statute in <b>1942</b>, New Zealand in <b>1947</b>, Newfoundland never.")],
       ("Législation australienne et néo-zélandaise", "Australian and New Zealand legislation")),
    ('texte', ("L'homme de la déclaration", "The man behind the declaration"),
       [("Arthur Balfour, ancien Premier ministre, préside le comité de la <b>conférence de 1926</b>.", "Ex-Prime Minister Arthur Balfour chairs the <b>1926</b> committee.")],
       ("Conférence impériale de 1926", "1926 Imperial Conference")),
  ],
  ret=("De la guerre de 1914 au statut de 1931, les dominions passent de colonies de peuplement à des États égaux, liés par la Couronne.",
       "From the war of 1914 to the statute of 1931, the dominions go from settler colonies to equal states, bound by the Crown."),
),
dict(
  t=("1949 : un club d'États libres", "1949: a club of free states"),
  subs=[
    (("L'Inde veut une république sans quitter le club", "India wants a republic without leaving the club"),
     ["Indépendante depuis 1947, l'Inde veut se donner une Constitution républicaine, sans roi. Or jusque-là, tous les membres reconnaissent la Couronne. L'Irlande, pour sa part, quitte le Commonwealth le 18 avril 1949 en devenant une république. L'Inde cherche un compromis : rester dans l'association sans reconnaître le monarque britannique comme son <strong>chef d'État</strong>.",
      "Independent since 1947, India wants to give itself a republican Constitution, without a king. Yet until then all members recognise the Crown. Ireland, for its part, leaves the Commonwealth on 18 April 1949 by becoming a republic. India seeks a compromise: to remain in the association without recognising the British monarch as its <strong>head of state</strong>."]),
    (("La déclaration de Londres, le 28 avril 1949", "The London Declaration, 28 April 1949"),
     ["Le 28 avril 1949, les dirigeants adoptent la <strong>déclaration de Londres</strong> : l'Inde reste membre en devenant une république, et le roi est reconnu comme « symbole de la libre association » et « chef du Commonwealth ». Le mot « britannique » disparaît peu à peu du nom de l'association. Ce compromis ouvre la porte à toutes les futures républiques : l'allégeance à la Couronne n'est plus une condition.",
      "On 28 April 1949 the leaders adopt the <strong>London Declaration</strong>: India remains a member by becoming a republic, and the King is recognised as “the symbol of the free association” and “Head of the Commonwealth”. The word “British” gradually disappears from the name of the association. This compromise opens the door to all future republics: allegiance to the Crown is no longer a condition."]),
    (("La décolonisation remplit le club", "Decolonisation fills the club"),
     ["Dans les années 1950 et 1960, les colonies britanniques deviennent indépendantes les unes après les autres, et la plupart choisissent de rester dans le Commonwealth. En juin 1965, un <strong>secrétariat</strong> permanent est créé à Londres, dirigé par le Canadien Arnold Smith. L'association devient un réseau de coopération, avec ses sommets, ses programmes et ses règles, plus qu'une survivance de l'Empire.",
      "In the 1950s and 1960s British colonies become independent one after another, and most choose to stay in the Commonwealth. In June 1965 a permanent <strong>secretariat</strong> is created in London, led by the Canadian Arnold Smith. The association becomes a network of cooperation, with its summits, its programmes and its rules, more than a survival of the Empire."]),
  ],
  side=[
    ('fig', IM + 'commonwealth-nehru-1950.webp', ("Jawaharlal Nehru, vêtu de blanc, lit un papier à côté d'un autre dirigeant indien", "Jawaharlal Nehru, dressed in white, reads a paper next to another Indian leader"),
       ("New Delhi, janvier 1950 : Nehru (à gauche) et Rajendra Prasad lors de la proclamation de la République indienne.", "New Delhi, January 1950: Nehru (left) and Rajendra Prasad at the proclamation of the Indian Republic.")),
    ('pers', IM + 'commonwealth-portrait-nehru.webp', ("Portrait de Jawaharlal Nehru", "Portrait of Jawaharlal Nehru"),
       ("<b>Jawaharlal Nehru</b>, Premier ministre de l'Inde de 1947 à 1964", "<b>Jawaharlal Nehru</b>, Prime Minister of India from 1947 to 1964")),
    ('texte', ("Une souveraine en tournée", "A sovereign on tour"),
       [("De novembre <b>1953</b> à mai <b>1954</b>, Élisabeth II visite le Commonwealth, première souveraine régnante en Nouvelle-Zélande.", "From November <b>1953</b> to May <b>1954</b>, Elizabeth II tours the Commonwealth, the first reigning sovereign in New Zealand.")],
       ("Te Papa, Nouvelle-Zélande", "Te Papa, New Zealand")),
  ],
  ret=("En 1949, le Commonwealth accepte de séparer l'association de la Couronne : c'est ce qui lui permet de survivre à la décolonisation.",
       "In 1949 the Commonwealth agrees to separate the association from the Crown: this is what lets it survive decolonisation."),
),
dict(
  t=("Un club de valeurs qui se retourne contre Londres", "A club of values that turns against London"),
  subs=[
    (("1961 : l'Afrique du Sud préfère partir", "1961: South Africa prefers to leave"),
     ["Le Commonwealth devient un club de valeurs, qui rejette le racisme. En 1961, l'Afrique du Sud, qui devient république, demande à rester membre. Les autres pays, dont le Canada et des États d'Afrique et d'Asie, critiquent son régime d'<strong>apartheid</strong>. Son Premier ministre, Hendrik Verwoerd, retire la demande le 15 mars 1961, et le pays quitte l'association, avant d'y revenir en 1994.",
      "The Commonwealth becomes a club of values, which rejects racism. In 1961 South Africa, which is becoming a republic, asks to remain a member. The other countries, including Canada and states of Africa and Asia, criticise its <strong>apartheid</strong> regime. Its Prime Minister, Hendrik Verwoerd, withdraws the request on 15 March 1961, and the country leaves the association, before returning in 1994."]),
    (("Thatcher refuse les sanctions, les Jeux sont boycottés", "Thatcher refuses sanctions, the Games are boycotted"),
     ["Dans les années 1980, la plupart des membres veulent des sanctions contre Pretoria, mais <strong>Margaret Thatcher</strong> s'y oppose, seule contre tous au sommet de Nassau en 1985, car elle craint pour l'emploi et le commerce. Quand les Jeux du Commonwealth s'ouvrent à Édimbourg, en juillet 1986, plus de la moitié des pays invités les boycottent. Londres paie ainsi son isolement.",
      "In the 1980s most members want sanctions against Pretoria, but <strong>Margaret Thatcher</strong> opposes them, alone against all at the Nassau summit in 1985, fearing for British jobs and trade with South Africa. When the Commonwealth Games open in Edinburgh in July 1986, more than half of the invited countries boycott them. London thus pays the price of its isolation within the club."]),
    (("Suspendre pour faire respecter les règles", "Suspending to enforce the rules"),
     ["Le Commonwealth a aussi appris à sanctionner ses membres. Il suspend le Nigeria en 1995, après l'exécution de l'écrivain Ken Saro-Wiwa, puis le Zimbabwe, qui préfère partir en 2003. Il suspend en partie le Gabon après le coup d'État de 2023, puis lève la mesure en 2025, après l'élection du général Oligui Nguema. L'organisation n'a pas d'armée, mais elle a ce pouvoir de <strong>réprobation</strong>.",
      "The Commonwealth has also learned to sanction its members. It suspends Nigeria in 1995, after the execution of the writer Ken Saro-Wiwa, then Zimbabwe, which prefers to leave in 2003. It partly suspends Gabon after the 2023 coup, then lifts the measure in 2025, after General Oligui Nguema's election. The organisation has no army, but it has this power of <strong>reprobation</strong>."]),
  ],
  side=[
    ('fig', IM + 'commonwealth-bus-apartheid-1989.webp', ("Un autobus à impériale recouvert de l'inscription « Boycott apartheid » roule dans une rue de Londres", "A double-decker bus covered with the words “Boycott apartheid” drives down a London street"),
       ("Londres, 1989 : un autobus de la campagne « Boycott Apartheid ».", "London, 1989: a bus from the “Boycott Apartheid” campaign.")),
    ('pers', IM + 'thatcher-portrait-thatcher.webp', ("Portrait de Margaret Thatcher", "Portrait of Margaret Thatcher"),
       ("<b>Margaret Thatcher</b>, Première ministre conservatrice de 1979 à 1990", "<b>Margaret Thatcher</b>, Conservative Prime Minister from 1979 to 1990")),
    ('lignes', ("Les Jeux d'Édimbourg, 1986", "The Edinburgh Games, 1986"),
       [(("Pays invités", "Invited countries"), ("59", "59"), 100, '#9db4de'), (("Pays absents", "Absent countries"), ("32", "32"), 54, '#2a7ab0')],
       ("Commonwealth Sport", "Commonwealth Sport")),
  ],
  ret=("Quand l'association défend ses valeurs, elle peut se retrouver contre son ancienne métropole, qui doit alors s'aligner.",
       "When the association defends its values, it may find itself against its former mother country, which must then fall in line."),
),
dict(
  t=("Des royaumes qui deviennent des républiques", "Realms that become republics"),
  subs=[
    (("Un roi, quinze royaumes", "One king, fifteen realms"),
     ["Aujourd'hui, Charles III est chef de l'État dans quinze pays, dont le Canada, l'Australie, la Nouvelle-Zélande et la Jamaïque, que l'on appelle les <strong>royaumes</strong> du Commonwealth. Dans chacun, il est roi de ce pays seulement, et un gouverneur général le représente. Ces pays sont indépendants : leur Parlement vote leurs lois, et c'est leur gouvernement, pas celui de Londres, qui conseille le roi.",
      "Today Charles III is head of state in fifteen countries, including Canada, Australia, New Zealand and Jamaica, known as the Commonwealth <strong>realms</strong>. In each he is king of that country only, and a governor-general represents him. These countries are independent: their parliament passes their laws, and it is their government, not London's, that advises the king."]),
    (("2021 : la Barbade devient une république", "2021: Barbados becomes a republic"),
     ["Le 30 novembre 2021, la Barbade, indépendante depuis 1966, retire la reine du poste de chef de l'État. Sandra Mason, élue présidente par le Parlement le 20 octobre, prête serment en présence du prince Charles, invité d'honneur. L'île reste dans le <strong>Commonwealth</strong> : le lien avec la Couronne s'arrête, pas l'association. La chanteuse Rihanna est alors proclamée héroïne nationale.",
      "On 30 November 2021 Barbados, independent since 1966, removes the Queen as head of state. Sandra Mason, elected president by Parliament on 20 October, is sworn in in the presence of Prince Charles, guest of honour. The island remains in the <strong>Commonwealth</strong>: the tie with the Crown ends, not the association. The singer Rihanna is then proclaimed a national hero."]),
    (("Les autres suivront-ils ?", "Will the others follow?"),
     ["En Australie, un référendum organisé en 1999 pour devenir une république est rejeté dans tous les États. En Jamaïque, le débat est ouvert depuis des années, et le pays est toujours un royaume à l'été 2026, sans date fixée pour un référendum. Dans ces pays, la monarchie n'est pas défendue par amour du roi : elle tient surtout à la difficulté de changer la <strong>Constitution</strong>.",
      "In Australia a referendum held in 1999 to become a republic is rejected in every state. In Jamaica the debate has been open for years, and the country is still a realm in the summer of 2026, with no date set for a referendum. In these countries the monarchy is not defended out of love for the king: it holds mainly because of the difficulty of changing the <strong>Constitution</strong>."]),
  ],
  side=[
    ('fig', IM + 'commonwealth-barbade-2021.webp', ("Des invités masqués, en tenue bleue et jaune, assistent à la cérémonie sous des drapeaux de la Barbade", "Masked guests in blue and yellow attire attend the ceremony under Barbadian flags"),
       ("Bridgetown, nuit du 29 au 30 novembre 2021 : les invités de la cérémonie qui fait de la Barbade une république.", "Bridgetown, night of 29 to 30 November 2021: the guests at the ceremony that makes Barbados a republic.")),
    ('pers', IM + 'commonwealth-portrait-mottley.webp', ("Portrait de Mia Mottley", "Portrait of Mia Mottley"),
       ("<b>Mia Mottley</b>, Première ministre de la Barbade depuis 2018", "<b>Mia Mottley</b>, Prime Minister of Barbados since 2018")),
    ('lignes', ("Référendum australien, 1999", "Australian referendum, 1999"),
       [(("Non", "No"), ("54,87 %", "54.87%"), 100, '#2a7ab0'), (("Oui", "Yes"), ("45,13 %", "45.13%"), 82, '#9db4de')],
       ("Commission électorale australienne", "Australian Electoral Commission")),
  ],
  ret=("Rester dans le Commonwealth sans la Couronne est désormais possible : le roi n'est plus le passage obligé de l'association.",
       "Staying in the Commonwealth without the Crown is now possible: the king is no longer the compulsory passage of the association."),
),
dict(
  t=("Un réseau sans pouvoir, mais attractif", "A network without power, but attractive"),
  subs=[
    (("Des membres sans lien avec Londres", "Members with no tie to London"),
     ["L'association s'ouvre à des pays qui n'ont jamais été britanniques. Le Mozambique y entre en 1995, après la fin de sa guerre civile, puis le Rwanda en novembre 2009, malgré les critiques d'ONG sur les droits de l'homme. En juin 2022, à Kigali, le Gabon et le Togo, anciennes colonies françaises, deviennent les 55e et 56e membres. Ils y cherchent un <strong>réseau</strong>, une langue de travail et des partenaires.",
      "The association opens to countries that were never British. Mozambique joins in 1995, after the end of its civil war, then Rwanda in November 2009, despite criticism from NGOs over human rights. In June 2022 in Kigali, Gabon and Togo, former French colonies, become the 55th and 56th members. They seek a <strong>network</strong>, a working language and partners."]),
    (("Les petits États y trouvent une voix", "Small states find a voice"),
     ["La plupart des membres sont de petits États. Pour eux, le Commonwealth est l'un des rares lieux où ils parlent d'égal à égal avec le Canada ou l'Inde. La Barbadienne Mia Mottley y porte, depuis 2022, l'<strong>initiative de Bridgetown</strong>, qui vise à mieux financer la lutte contre le changement climatique des pays les plus vulnérables, souvent des îles très endettées.",
      "Most members are small states. For them the Commonwealth is one of the few places where they speak as equals with Canada or India. The Barbadian Mia Mottley has carried there, since 2022, the <strong>Bridgetown Initiative</strong>, which aims to better finance the fight against climate change in the most vulnerable countries, often heavily indebted islands."]),
    (("Le commerce, un lien qui s'affaiblit", "Trade, a weakening link"),
     ["Le Commonwealth ne reçoit qu'une petite part des exportations britanniques, bien moins que les États-Unis à eux seuls ou que l'Union européenne. Londres espère le raviver par des accords bilatéraux, comme celui qui est entré en vigueur avec l'Inde en 2026, mais l'association n'est pas une zone de libre-échange. Son vrai <strong>avantage</strong> est ailleurs : la langue, le droit, les écoles et un réseau de personnes.",
      "The Commonwealth receives only a small share of British exports, far less than the United States alone or the European Union. London hopes to revive it through bilateral agreements, such as the one that came into force with India in 2026, but the association is not a free-trade area. Its real <strong>advantage</strong> lies elsewhere: language, law, schools and a network of people."]),
  ],
  side=[
    ('fig', IM + 'commonwealth-kigali-2022.webp', ("Le prince Charles et Camilla saluent le Premier ministre canadien Justin Trudeau dans une salle du sommet", "Prince Charles and Camilla greet Canadian Prime Minister Justin Trudeau in a summit room"),
       ("Kigali, 24 juin 2022 : le prince Charles et Camilla accueillent Justin Trudeau au sommet qui admet le Gabon et le Togo.", "Kigali, 24 June 2022: Prince Charles and Camilla welcome Justin Trudeau at the summit that admits Gabon and Togo.")),
    ('lignes', ("Exportations, 2023", "Exports, 2023"),
       [(("États-Unis", "United States"), ("22 %", "22%"), 100, '#9db4de'), (("Commonwealth", "Commonwealth"), ("10 %", "10%"), 45, '#2a7ab0')],
       ("Bibliothèque des Communes", "House of Commons Library")),
    ('texte', ("Des petits États majoritaires", "Small states in the majority"),
       [("<b>33</b> des <b>56</b> membres sont de petits États (1,5 million d'habitants au plus).", "<b>33</b> of the <b>56</b> members are small states (1.5 million people at most).")],
       ("Secrétariat du Commonwealth", "Commonwealth Secretariat")),
  ],
  ret=("Le Commonwealth n'a ni armée ni argent, mais il a un réseau, qui séduit des États sans lien historique avec Londres.",
       "The Commonwealth has neither army nor money, but it has a network, which attracts states with no historic tie to London."),
),
dict(
  t=("2026 : Antigua, la Gambie, Glasgow", "2026: Antigua, The Gambia, Glasgow"),
  subs=[
    (("Un sommet aux Caraïbes, sur l'investissement", "A summit in the Caribbean, on investment"),
     ["Du 1er au 4 novembre 2026, les chefs de gouvernement se réunissent à St John's, à Antigua-et-Barbuda, sous le thème de l'investissement et des partenariats. C'est le premier sommet sous la direction de la Ghanéenne Shirley Botchwey, secrétaire générale. Les dirigeants s'engagent sur le financement du climat, le commerce entre membres et la <strong>résilience</strong> des îles du Pacifique, dans un communiqué du 4 novembre.",
      "From 1 to 4 November 2026 the heads of government meet in St John's, Antigua and Barbuda, under the theme of investment and partnerships. It is the first summit under the leadership of the Ghanaian Shirley Botchwey, the new Secretary-General. The leaders commit to climate finance, trade among members and the <strong>resilience</strong> of small Pacific islands, in a communiqué adopted on 4 November."]),
    (("Des observateurs pour des élections crédibles", "Observers for credible elections"),
     ["Le Commonwealth envoie aussi des observateurs aux élections de ses membres. En décembre 2026, son groupe d'observateurs juge <strong>crédible</strong> l'élection présidentielle de la Gambie, petit pays d'Afrique de l'Ouest. Ce contrôle est l'une des activités les plus concrètes de l'organisation, et il fournit la base des suspensions lorsque les règles démocratiques ne sont pas respectées.",
      "The Commonwealth also sends observers to the elections of its members. In December 2026 its observer group judges the presidential election in The Gambia, a small West African country, <strong>credible</strong>. This monitoring is one of the organisation's most concrete activities, and it provides the basis for suspensions when democratic rules are not respected."]),
    (("Glasgow sauve les Jeux du Commonwealth", "Glasgow saves the Commonwealth Games"),
     ["Les Jeux du Commonwealth, tous les quatre ans, sont le rendez-vous le plus visible de l'association. En 2026, Glasgow les sauve après le retrait de l'État australien de Victoria, qui jugeait leur coût excessif, après l'avoir vu plus que doubler. Avec un budget réduit d'environ 150 millions de livres, ils se déroulent du 23 juillet au 2 août, et l'Inde est choisie pour l'édition du centenaire, en <strong>2030</strong>.",
      "The Commonwealth Games, every four years, are the association's most visible event. In 2026 Glasgow saves them after the Australian state of Victoria withdrew, judging their cost excessive, after it had more than doubled. With a reduced budget of about £150 million, they run from 23 July to 2 August, and India is chosen to host the centenary edition, in <strong>2030</strong>."]),
  ],
  side=[
    ('fig', A + 'uk-glasgow-commonwealth-games-2026.webp', ("Une vue des Jeux du Commonwealth de Glasgow en 2026", "A view of the 2026 Commonwealth Games in Glasgow"),
       ("Glasgow, été 2026 : les Jeux du Commonwealth, sauvés à moindre coût après le retrait de Victoria.", "Glasgow, summer 2026: the Commonwealth Games, saved at lower cost after Victoria's withdrawal.")),
    ('texte', ("Un sommet qui s'engage", "A summit that commits"),
       [("Le sommet d'Antigua s'achève sur plus de <b>500 millions de dollars</b> d'engagements.", "The Antigua summit ends with over <b>US$500 million</b> in commitments.")],
       ("Antigua Observer", "Antigua Observer")),
    ('pers', IM + 'monarchie-portrait-elisabeth.webp', ("Portrait d'Élisabeth II", "Portrait of Elizabeth II"),
       ("<b>Élisabeth II</b>, cheffe du Commonwealth de 1952 à 2022", "<b>Elizabeth II</b>, Head of the Commonwealth from 1952 to 2022")),
  ],
  ret=("En 2026, le Commonwealth vit de sommets, d'observations d'élections et de sport : un réseau modeste, mais toujours vivant.",
       "In 2026 the Commonwealth lives on summits, election observation and sport: a modest network, but still alive."),
),
]

MOTS = [('a voluntary association', 'une association libre'), ('equal in status', 'égaux en statut'), ('the Head of the Commonwealth', 'le chef du Commonwealth'),
        ('a realm', 'un royaume du Commonwealth'), ('to become a republic', 'devenir une république'), ('to cut ties with the Crown', 'rompre avec la Couronne'),
        ('a former colony', 'une ancienne colonie'), ('a small state', 'un petit État'), ('to boycott', 'boycotter'), ('to be suspended', 'être suspendu')]

ARTICLE = dict(href='../../../../actualites/en/articles/commonwealth-chogm-antigua-barbuda-2026.html', img=A + 'commonwealth-chogm-antigua-barbuda-2026.webp',
  alt=("Le sommet du Commonwealth à Antigua-et-Barbuda, en novembre 2026", "The Commonwealth summit in Antigua and Barbuda, November 2026"),
  meta=("Antigua-et-Barbuda · novembre 2026", "Antigua and Barbuda · November 2026"),
  titre=("Commonwealth : au sommet d'Antigua, le roi exprime sa « tristesse » sur la traite, sans excuses", "Commonwealth: in Antigua, the King voices “sorrow” over the slave trade, with no apology"),
  resume=("Du 1er au 4 novembre 2026, le 28e sommet du Commonwealth réunit à St John's les dirigeants de l'organisation, avec au programme le <strong>commerce</strong> entre membres, la dette des petits États et le climat.",
          "From 1 to 4 November 2026 the 28th Commonwealth summit gathers the organisation's leaders in St John's, with <strong>trade</strong> among members, small states' debt and climate on the agenda."))

SOURCES = [
  (("7 déc. 2026", "7 Dec. 2026"), 'Commonwealth', '#e3eef8', '#1b5c95',
   ("Les observateurs jugent <strong>crédible</strong> l'élection présidentielle de 2026 en Gambie.",
    "Observers judge the 2026 presidential election in The Gambia <strong>credible</strong>."),
   'https://thecommonwealth.org/news/commonwealth-observer-group-says-gambias-2026-presidential-election-was-credible', ("Commonwealth : observers on the Gambia's election", "Commonwealth: observers on the Gambia's election")),
  (("5 nov. 2026", "5 Nov. 2026"), 'Antigua Observer', '#fbeee0', '#9a4a0c',
   ("Le sommet d'Antigua se conclut sur plus de <strong>500 millions de dollars</strong> d'engagements.",
    "The Antigua summit concludes with more than <strong>US$500 million</strong> in commitments."),
   'https://antiguaobserver.com/chogm-concludes-with-more-than-us500-million-in-commitments/', ("Antigua Observer : CHOGM concludes", "Antigua Observer: CHOGM concludes")),
  (("10 août 2026", "10 Aug. 2026"), 'Gleaner', '#e6f3e8', '#1f6b35',
   ("À 64 ans d'indépendance, la Jamaïque est toujours un <strong>royaume</strong>, et le débat sur la république continue.",
    "At 64 years of independence Jamaica is still a <strong>realm</strong>, and the debate on a republic goes on."),
   'https://jamaica-gleaner.com/article/commentary/20260811/jamaica-64-are-we-becoming-republic-or-just-talking-about-it', ("Gleaner : Jamaica at 64, a republic?", "Gleaner: Jamaica at 64, a republic?")),
]
