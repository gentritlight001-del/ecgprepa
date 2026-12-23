"""Cours complet « La Special Relationship » (fiche 15 du Royaume-Uni), contenu bilingue (fr, en).

Construit par `python3 outils/civi-express/cours/bati.py special_uk`. Notes de vérification : voir CLAUDE.md.
Périmètre : la naissance de la relation (1941-1946), son cœur nucléaire et militaire, le prix de la fidélité (Libye 1986, Blair, Syrie 2013), l'inégalité vue par Obama (2016), Trump depuis 2025 (visite d'État, accord de mai 2025, Iran), l'opinion, l'argent et Burnham.
Ne reprend ni Suez (01), ni les Malouines (03), ni le vote de mars 2003 et Chilcot (04), ni le Brexit (13), ni AUKUS, Acheson et les accords hors UE (14).
"""
IM = 'images/'
A = '../../../../actualites/en/images/'

META = dict(fichier='la-special-relationship', dossier='royaume-uni',
  titre=("La Special Relationship · Civilisation anglophone", "The Special Relationship · English-speaking civilisation"),
  og="La Special Relationship", photo=IM + 'special-windsor-2025.webp', pays='Royaume-Uni', accent='#3f5566', gauche=4,
  desc=("Cours complet sur la Special Relationship : la naissance de l'alliance, le nucléaire, le prix de la fidélité, Obama, Trump et l'opinion, "
        "avec 10 mots pour ta copie. En français et en anglais."))

HERO = dict(h1size=62,
  kick=('Civilisation anglophone · Royaume-Uni · Fiche 15', 'Civilisation · United Kingdom · Fiche 15'),
  h1=("La Special Relationship", 'The Special Relationship'),
  chapo=("L'expression « relation spéciale » désigne le lien privilégié entre Londres et Washington, né dans la guerre, nourri par le <strong>nucléaire</strong> et le renseignement partagés, mais toujours inégal. Elle a connu des moments de grande proximité, sous Churchill, Thatcher ou Blair, et des rappels à l'ordre, comme en 2016. Sous Donald Trump, elle repose surtout sur le commerce, la défense et le prestige de la monarchie, dans une relation devenue plus tendue.",
         "The expression “special relationship” describes the privileged tie between London and Washington, born in war, nourished by shared <strong>nuclear</strong> weapons and intelligence, but always unequal. It has known moments of great closeness, under Churchill, Thatcher or Blair, and reminders of the pecking order, as in 2016. Under Donald Trump it rests mainly on trade, defence and the prestige of the monarchy, in a relationship that has become more strained."),
  quote=("« Cela signifie une relation spéciale entre le Commonwealth et l'Empire britanniques et les <span style=\"white-space: nowrap\">États-Unis. »</span>",
         "“This means a special relationship between the British Commonwealth and Empire and the <span style=\"white-space: nowrap\">United States.”</span>"),
  qsrc=("Winston Churchill, discours de Fulton (Missouri), 5 mars 1946 (traduit)", "Winston Churchill, Fulton (Missouri) speech, 5 March 1946"),
  img=IM + 'special-windsor-2025.webp', pos='32% 50%',
  alt=("Donald Trump et le roi Charles III passent en revue une longue ligne de gardes en tunique rouge, dans la cour du château de Windsor", "Donald Trump and King Charles III inspect a long line of guards in red tunics in the courtyard of Windsor Castle"),
  cap=("Windsor, 17 septembre 2025 : Charles III accueille Donald Trump pour sa seconde visite d'État, un honneur jamais accordé à un autre président américain.", "Windsor, 17 September 2025: Charles III welcomes Donald Trump for his second state visit, an honour never granted to another American president."),
  ess=(("L'essentiel en 3 idées", 'The key points in 3 ideas'), [
    (("Une alliance née dans la guerre", "An alliance born in war"), ("Entre 1941 et 1946, le discours de Fulton et le partage du renseignement donnent un nom et un cadre au lien entre Londres et Washington.", "Between 1941 and 1946, the Fulton speech and intelligence sharing give a name and a frame to the tie between London and Washington.")),
    (("Un cœur nucléaire et militaire", "A nuclear and military core"), ("Depuis 1958, le Royaume-Uni dépend des États-Unis pour sa dissuasion et héberge des bases américaines.", "Since 1958 the United Kingdom has depended on the United States for its deterrent and hosts American bases.")),
    (("Un lien inégal, aujourd'hui tendu", "An unequal tie, strained today"), ("Fidélité, rappels à l'ordre, puis Trump : l'opinion britannique est devenue plus méfiante que sous Biden.", "Loyalty, reminders of the pecking order, then Trump: British opinion has become more distrustful than under Biden.")),
  ]),
)

CHAPS = [
dict(
  t=("Née dans la guerre, 1941-1946", "Born in war, 1941-1946"),
  subs=[
    (("Deux pays qui se parlent déjà, une guerre qui les unit", "Two countries that already talk, a war that unites them"),
     ["Pendant la Seconde Guerre mondiale, le Royaume-Uni dépend de l'aide américaine pour tenir face à l'Allemagne. Winston Churchill, fils d'une Américaine, entretient une relation personnelle avec le président Roosevelt. Les deux dirigeants signent en 1941 la <strong>charte de l'Atlantique</strong>, qui fixe des principes communs pour l'après-guerre. L'alliance militaire est étroite, et elle s'appuie sur une langue commune.",
      "During the Second World War the United Kingdom depends on American aid to hold out against Germany. Winston Churchill, the son of an American, keeps a personal relationship with President Roosevelt. In 1941 the two leaders sign the <strong>Atlantic Charter</strong>, a text that sets common principles for the post-war world. The military alliance is close, and it rests on a common language."]),
    (("Fulton, 1946 : le nom d'une alliance", "Fulton, 1946: the name of an alliance"),
     ["Le 5 mars 1946, à Fulton, dans le Missouri, Churchill, qui n'est plus Premier ministre, prononce un discours devant le président Truman. Il demande une « association fraternelle » des peuples de langue anglaise face à l'Union soviétique, et parle d'un <strong>rideau de fer</strong> qui coupe l'Europe en deux. C'est dans ce discours que figure l'expression de « relation spéciale », devenue le nom de l'alliance.",
      "On 5 March 1946, at Fulton, Missouri, Churchill, who is no longer Prime Minister, gives a speech in front of President Truman. He calls for a “fraternal association” of the English-speaking peoples against the Soviet Union, and speaks of an <strong>iron curtain</strong> cutting Europe in two. It is in this speech that the expression “special relationship” appears, which has become the name of the alliance."]),
    (("Les « Cinq Yeux » : le renseignement en commun", "The “Five Eyes”: intelligence in common"),
     ["À la même époque, les deux pays signent un accord appelé <strong>UKUSA</strong>, qui organise l'échange de renseignements, surtout des écoutes de communications. Il est resté secret pendant des décennies. Le Canada, l'Australie et la Nouvelle-Zélande le rejoignent ensuite, ce qui donne les « Cinq Yeux ». C'est l'un des piliers les plus solides de la relation, bien plus que les grands discours.",
      "At the same time the two countries sign an agreement called <strong>UKUSA</strong>, which organises the exchange of intelligence, mostly interception of communications. It remained secret for decades. Canada, Australia and New Zealand joined it later, which gives the “Five Eyes”. It is one of the most solid pillars of the relationship, much more than the great speeches."]),
  ],
  side=[
    ('fig', IM + 'special-churchill-truman-1946.webp', ("Winston Churchill et Harry Truman saluent depuis la plate-forme d'un train spécial, devant un écusson du Capitole", "Winston Churchill and Harry Truman wave from the platform of a special train, in front of a Capitol crest"),
       ("Vers le 4 mars 1946 : Churchill et Truman dans le train qui les mène à Fulton, où Churchill parle le lendemain.", "Around 4 March 1946: Churchill and Truman on the train taking them to Fulton, where Churchill speaks the next day.")),
    ('pers', IM + 'special-portrait-churchill.webp', ("Portrait de Winston Churchill", "Portrait of Winston Churchill"),
       ("<b>Winston Churchill</b>, Premier ministre de 1940 à 1945 et de 1951 à 1955", "<b>Winston Churchill</b>, Prime Minister from 1940 to 1945 and from 1951 to 1955")),
    ('texte', ("Un même jour", "The same day"),
       [("L'accord UKUSA est signé le <b>5 mars 1946</b>, le jour même du discours de Fulton.", "The UKUSA agreement is signed on <b>5 March 1946</b>, the very day of the Fulton speech.")],
       ("NSA, GCHQ", "NSA, GCHQ")),
  ],
  ret=("Née de la guerre, la relation spéciale est d'abord une alliance de sécurité, qui repose sur des habitudes de travail en commun.",
       "Born of war, the special relationship is first a security alliance, resting on habits of working together."),
),
dict(
  t=("Un cœur nucléaire et militaire", "A nuclear and military core"),
  subs=[
    (("1958 : un accord pour partager la bombe", "1958: an agreement to share the bomb"),
     ["Le Royaume-Uni a sa propre bombe atomique depuis 1952, mais il a besoin de la technologie américaine pour la moderniser. L'accord de défense mutuelle, signé le 3 juillet 1958, permet l'échange d'informations et de matériaux nucléaires. Il a été rendu <strong>permanent</strong> en 2024, ce qui montre que ce lien nucléaire est la partie la plus stable de l'alliance, quel que soit le gouvernement.",
      "The United Kingdom has had its own atomic bomb since 1952, but it needs American technology to modernise it. The mutual defence agreement, signed on 3 July 1958, allows the exchange of nuclear information and materials. It was made <strong>permanent</strong> in 2024, which shows that this nuclear link is the most stable part of the alliance, whatever the government."]),
    (("Trident : une dissuasion britannique, des missiles américains", "Trident: a British deterrent, American missiles"),
     ["Les sous-marins nucléaires britanniques, comme le HMS Vanguard, sont armés de missiles <strong>Trident</strong> fabriqués aux États-Unis. Le pays décide seul de l'emploi de ses armes, mais il dépend de Washington pour les missiles et leur entretien. Cette dépendance technique explique pourquoi aucun gouvernement britannique, quel que soit son parti, ne veut se brouiller durablement avec les Américains.",
      "British nuclear submarines, such as HMS Vanguard, are armed with <strong>Trident</strong> missiles made in the United States. The country decides alone on the use of its weapons, but it depends on Washington for the missiles and for their upkeep. This technical dependence explains why no British government wants to fall out durably with the Americans, whatever its party."]),
    (("Des bases américaines en Angleterre", "American bases in England"),
     ["Des milliers de militaires américains vivent au Royaume-Uni, sur des bases comme celles de <strong>Lakenheath</strong>, de Mildenhall et de Fairford. Elles servent à surveiller l'Europe et à lancer des opérations plus loin. Le gouvernement britannique est censé donner son accord avant chaque mission, ce qui lui donne un droit de regard, mais aussi des occasions de désaccord avec Washington.",
      "Thousands of American servicemen live in the United Kingdom, on bases such as <strong>Lakenheath</strong>, Mildenhall and Fairford. They are used to watch Europe and to launch operations farther afield. The British government is supposed to give its agreement before each mission, which gives it a say, but also occasions for disagreement with Washington."]),
  ],
  side=[
    ('fig', IM + 'special-vanguard-2010.webp', ("Un sous-marin nucléaire noir fait surface sur une mer sombre, à côté d'un navire de guerre gris", "A black nuclear submarine surfaces on a dark sea, beside a grey warship"),
       ("Faslane, Écosse, 29 novembre 2010 : le sous-marin HMS Vanguard, armé de missiles Trident, rentre de patrouille.", "Faslane, Scotland, 29 November 2010: the submarine HMS Vanguard, armed with Trident missiles, returns from patrol.")),
    ('pers', IM + 'special-portrait-macmillan.webp', ("Portrait de Harold Macmillan", "Portrait of Harold Macmillan"),
       ("<b>Harold Macmillan</b>, Premier ministre conservateur de 1957 à 1963", "<b>Harold Macmillan</b>, Conservative Prime Minister from 1957 to 1963")),
    ('texte', ("Des soldats sur le sol britannique", "Soldiers on British soil"),
       [("Environ <b>10 000</b> militaires américains sont stationnés au Royaume-Uni.", "About <b>10,000</b> American servicemen are stationed in the United Kingdom.")],
       ("Congressional Research Service, 2 déc. 2026", "Congressional Research Service, 2 Dec. 2026")),
  ],
  ret=("Le cœur de la relation est nucléaire : le Royaume-Uni garde sa dissuasion, mais il l'a bâtie avec les États-Unis et en dépend.",
       "The heart of the relationship is nuclear: the United Kingdom keeps its deterrent, but built it with the United States and depends on it."),
),
dict(
  t=("Le prix de la fidélité : Thatcher, Blair, Cameron", "The price of loyalty: Thatcher, Blair, Cameron"),
  subs=[
    (("1986 : Thatcher laisse partir les avions pour la Libye", "1986: Thatcher lets the planes leave for Libya"),
     ["Le 15 avril 1986, des bombardiers américains décollent de bases britanniques, dont Lakenheath et Upper Heyford, pour frapper la Libye. <strong>Margaret Thatcher</strong> a donné son accord, alors que la France et l'Espagne refusent le survol de leur territoire. Le chef de l'opposition travailliste, Neil Kinnock, la traite de « caniche » du président Reagan, une image qui poursuivra ensuite les Premiers ministres britanniques.",
      "On 15 April 1986 American bombers take off from British bases, including Lakenheath and Upper Heyford, to strike Libya. <strong>Margaret Thatcher</strong> has given her agreement, while France and Spain refuse overflight of their territory. The Labour opposition leader, Neil Kinnock, calls her President Reagan's “poodle”, an image that will afterwards haunt British Prime Ministers."]),
    (("2001 : Blair, côte à côte avec Bush", "2001: Blair, shoulder to shoulder with Bush"),
     ["Après les attentats du 11 septembre 2001, Tony Blair dit que le Royaume-Uni se tiendra « <strong>côte à côte</strong> » avec les Américains. Il soutient l'intervention en Afghanistan, puis, en 2003, celle d'Irak, malgré l'opposition d'une partie de son pays. Sa méthode consiste à soutenir Washington en public pour peser en privé, mais ses critiques jugent qu'il a beaucoup donné et peu obtenu en retour.",
      "After the attacks of 11 September 2001 Tony Blair says the United Kingdom will stand “<strong>shoulder to shoulder</strong>” with the Americans. He backs the intervention in Afghanistan, then, in 2003, the one in Iraq, despite the opposition of part of his country. His method is to support Washington in public in order to weigh in private, but his critics judge that he gave a lot and got little in return."]),
    (("2013 : le Parlement dit non", "2013: Parliament says no"),
     ["Le 29 août 2013, après l'usage d'armes chimiques en Syrie, les députés britanniques refusent de soutenir des frappes aux côtés des États-Unis. C'est un camouflet pour David Cameron, qui doit renoncer à participer à l'opération. Cet épisode rappelle que la relation dépend aussi du <strong>Parlement</strong> et de l'opinion, et pas seulement du Premier ministre, qui ne peut pas toujours suivre Washington.",
      "On 29 August 2013, after the use of chemical weapons in Syria, British MPs refuse to back strikes alongside the United States. It is a snub for David Cameron, who must give up taking part in the operation. This episode is a reminder that the relationship also depends on <strong>Parliament</strong> and on opinion, and not only on the Prime Minister, who cannot always follow Washington."]),
  ],
  side=[
    ('fig', IM + 'special-bush-blair-2001-2.webp', ("Tony Blair et George W. Bush marchent côte à côte sur un chemin enneigé en discutant", "Tony Blair and George W. Bush walk side by side on a snowy path, talking"),
       ("Camp David, États-Unis, 23 février 2001 : Tony Blair et George W. Bush, lors de la première visite de Blair au nouveau président.", "Camp David, United States, 23 February 2001: Tony Blair and George W. Bush, during Blair's first visit to the new president.")),
    ('pers', IM + 'newlabour-portrait-blair.webp', ("Portrait de Tony Blair", "Portrait of Tony Blair"),
       ("<b>Tony Blair</b>, Premier ministre travailliste de 1997 à 2007", "<b>Tony Blair</b>, Labour Prime Minister from 1997 to 2007")),
    ('texte', ("Un vote serré", "A close vote"),
       [("Les Communes rejettent les frappes en Syrie par <b>285 voix contre 272</b>.", "The Commons reject the Syria strikes by <b>285 votes to 272</b>.")],
       ("Parlement britannique", "UK Parliament")),
  ],
  ret=("Suivre Washington a un coût politique : les « caniches » de la presse montrent que l'opinion juge sévèrement la fidélité.",
       "Following Washington has a political cost: the press's “poodles” show that opinion judges loyalty harshly."),
),
dict(
  t=("Une alliance inégale : Obama et le Brexit", "An unequal alliance: Obama and Brexit"),
  subs=[
    (("Obama regarde vers l'Asie", "Obama looks towards Asia"),
     ["Né à Hawaï, élevé en partie en Indonésie, Barack Obama n'a pas le lien sentimental de ses prédécesseurs avec l'Europe. Dès 2011, il annonce un « pivot » de la diplomatie américaine vers l'<strong>Asie-Pacifique</strong>. Il attend des Européens qu'ils prennent leur part de la défense du continent, et il traite le Royaume-Uni comme un allié précieux, mais pas comme une priorité sentimentale.",
      "Born in Hawaii and raised partly in Indonesia, Barack Obama does not have his predecessors' sentimental tie with Europe. From 2011 he announces a “pivot” of American diplomacy towards the <strong>Asia-Pacific</strong>. He expects Europeans to take their share of the defence of the continent, and treats the United Kingdom as a precious ally, but not as a sentimental priority."]),
    (("2016 : « au bout de la file »", "2016: “the back of the queue”"),
     ["En avril 2016, lors d'une conférence de presse à Londres aux côtés de David Cameron, Obama déclare que le Royaume-Uni serait « <strong>au bout de la file</strong> » (« at the back of the queue ») pour un accord commercial avec les États-Unis s'il quittait l'Union européenne. Cette phrase, dite deux mois avant le vote, est très critiquée par les partisans du Brexit, qui y voient une ingérence.",
      "In April 2016, at a press conference in London alongside David Cameron, Obama declares that the United Kingdom would be “<strong>at the back of the queue</strong>” for a trade agreement with the United States if it left the European Union. This remark, made two months before the vote, is heavily criticised by supporters of Brexit, who see it as interference in a British decision."]),
    (("Hors de l'Union, plus dépendant de Washington", "Outside the Union, more dependent on Washington"),
     ["Hors de l'Union, le Royaume-Uni ne peut plus se présenter comme un pont entre l'Europe et les États-Unis, et son poids à Washington diminue. Il cherche un accord de commerce avec les Américains, qui sont déjà son premier client pour les exportations. Il compte aussi sur eux pour sa sécurité, ce qui rend la relation encore plus <strong>inégale</strong>, puisque Washington n'a pas besoin de Londres de la même façon.",
      "Outside the Union the United Kingdom can no longer present itself as a bridge between Europe and the United States, and its weight in Washington shrinks. It seeks a trade agreement with the Americans, who are already its first customer for exports. It also counts on them for its security, which makes the relationship even more <strong>unequal</strong>, since Washington does not need London in the same way."]),
  ],
  side=[
    ('fig', IM + 'special-obama-cameron-2016.webp', ("Barack Obama, poing serré, et David Cameron, derrière des pupitres, devant des drapeaux britanniques et américains", "Barack Obama, fist clenched, and David Cameron, behind lecterns, in front of British and American flags"),
       ("Londres, 22 avril 2016 : Barack Obama et David Cameron en conférence de presse au Foreign Office.", "London, 22 April 2016: Barack Obama and David Cameron at a press conference at the Foreign Office.")),
    ('pers', IM + 'special-portrait-obama.webp', ("Portrait de Barack Obama", "Portrait of Barack Obama"),
       ("<b>Barack Obama</b>, président des États-Unis de 2009 à 2017", "<b>Barack Obama</b>, President of the United States from 2009 to 2017")),
    ('lignes', ("Premiers clients, 2024", "Top customers, 2024"),
       [(("États-Unis", "United States"), ("22,5 %", "22.5%"), 100, '#3f5566'), (("Allemagne", "Germany"), ("7,0 %", "7.0%"), 31, '#9db4de'), (("Irlande", "Ireland"), ("5,9 %", "5.9%"), 26, '#9db4de')],
       ("ONS, part des exportations", "ONS, share of exports")),
  ],
  ret=("Pour Washington, le Royaume-Uni est un allié précieux mais pas prioritaire, et le Brexit renforce cette inégalité.",
       "For Washington, the United Kingdom is a precious but not a priority ally, and Brexit reinforces this inequality."),
),
dict(
  t=("Trump et la relation, 2025-2026", "Trump and the relationship, 2025-2026"),
  subs=[
    (("2025 : une invitation royale pour séduire", "2025: a royal invitation to charm"),
     ["Dès février 2025, Keir Starmer apporte à Donald Trump, à Washington, une invitation du roi pour une visite d'État. Elle a lieu à Windsor en septembre 2025 : Trump est le seul président américain à avoir reçu cet honneur deux fois. Les gardes en tunique rouge, le banquet et les carrosses sont des atouts que Londres sait utiliser pour flatter un président sensible au <strong>faste</strong>.",
      "As early as February 2025 Keir Starmer brings Donald Trump, in Washington, an invitation from the King for a state visit. It takes place at Windsor in September 2025: Trump is the only American president to have received this honour twice. The guards in red tunics, the banquet and the carriages are assets London knows how to use to flatter a president sensitive to <strong>pomp</strong>."]),
    (("L'accord de mai 2025 : un premier pas, des limites", "The May 2025 agreement: a first step, with limits"),
     ["Le 8 mai 2025, les deux pays annoncent un « accord de prospérité économique », le premier de ce type conclu par Trump après sa vague de droits de douane du printemps sur presque tous ses partenaires. Il allège certains droits sur les voitures britanniques, mais les États-Unis n'ont toujours pas levé leurs droits sur l'<strong>acier</strong> du Royaume-Uni, et les discussions sur la suite avancent peu.",
      "On 8 May 2025 the two countries announce an “economic prosperity deal”, the first of its kind concluded by Trump after the wave of tariffs he imposed that spring on almost every trading partner. It eases certain duties on British cars, but the United States has still not lifted its duties on British <strong>steel</strong>, and talks on what comes next make little progress."]),
    (("L'Iran : des bases ouvertes à moitié", "Iran: bases half open"),
     ["Fin février 2026, les États-Unis frappent l'Iran. Londres refuse que ses bases servent à ces premières frappes, puis les ouvre, le 1er mars, à des opérations purement <strong>défensives</strong>. En octobre, le Pentagone retire ses bombardiers de la base de Fairford, après un projet d'attentat que Londres attribue à Téhéran. Le gouvernement britannique cherche à rester allié sans devenir partie à la guerre.",
      "In late February 2026 the United States strikes Iran. London refuses to let its bases be used for those first strikes, then opens them, on 1 March, to purely <strong>defensive</strong> operations. In October the Pentagon withdraws its bombers from the Fairford base, after a plot for an attack that London attributes to Tehran. The British government seeks to remain an ally without becoming a party to the war."]),
  ],
  side=[
    ('fig', IM + 'special-turnberry-2025.webp', ("Donald Trump et Keir Starmer, vus de dos, regardent un terrain de golf depuis une porte", "Donald Trump and Keir Starmer, seen from behind, look at a golf course from a doorway"),
       ("Turnberry, Écosse, 28 juillet 2025 : Donald Trump reçoit Keir Starmer dans son golf.", "Turnberry, Scotland, 28 July 2025: Donald Trump welcomes Keir Starmer at his golf resort.")),
    ('fig', IM + 'special-raf-fairford-2026.webp', ("Un panneau « RAF Fairford, US Air Force » devant des barbelés et un mur de briques", "A “RAF Fairford, US Air Force” sign in front of barbed wire and a brick wall"),
       ("RAF Fairford : l'entrée de la base d'où partaient les bombardiers américains.", "RAF Fairford: the entrance of the base from which American bombers took off.")),
    ('pers', IM + 'special-portrait-trump.webp', ("Portrait de Donald Trump", "Portrait of Donald Trump"),
       ("<b>Donald Trump</b>, président des États-Unis de 2017 à 2021 et depuis 2025", "<b>Donald Trump</b>, President of the United States from 2017 to 2021 and since 2025")),
  ],
  ret=("Avec Trump, la relation tient par le commerce, la défense et la monarchie, mais Londres refuse de suivre sans réserve.",
       "With Trump, the relationship holds through trade, defence and the monarchy, but London refuses to follow without reservation."),
),
dict(
  t=("Une relation sous tension", "A relationship under strain"),
  subs=[
    (("Une opinion britannique qui se retourne", "A British opinion that turns"),
     ["En juillet 2026, pour les 250 ans de l'indépendance américaine, un sondage YouGov montre que la plupart des Britanniques ont une opinion négative des États-Unis, à un niveau bien supérieur à celui de l'époque de Joe Biden. Une majorité voit aussi dans l'Amérique une force plutôt négative dans le monde. L'opinion, longtemps favorable à l'alliance, est aujourd'hui <strong>méfiante</strong> à l'égard de Donald Trump.",
      "In July 2026 a YouGov poll, published for the 250th anniversary of American independence, shows that most Britons have a negative opinion of the United States, at a level well above that of the Joe Biden era. A majority also sees in America a rather negative force in the world. Public opinion, long favourable to the alliance, is today <strong>distrustful</strong> of Donald Trump."]),
    (("Des liens économiques toujours très forts", "Economic ties still very strong"),
     ["Les deux économies sont profondément liées par les <strong>investissements</strong> croisés : le stock américain au Royaume-Uni est bien plus grand que le stock britannique aux États-Unis, mais ce dernier reste très élevé. Même lorsque la politique se tend, ces liens créent des intérêts communs que ni Londres ni Washington ne veulent sacrifier, et ils rendent une rupture improbable.",
      "The two economies are deeply linked by cross <strong>investments</strong>: the American stock in the United Kingdom is much larger than the British stock in the United States, but the latter remains very high. Even when politics tightens, these ties create common interests that neither London nor Washington wants to sacrifice, and they make a break improbable."]),
    (("Burnham, entre Bruxelles et Washington", "Burnham, between Brussels and Washington"),
     ["Andy Burnham rencontre Donald Trump à New York en septembre 2026. Mais l'envoyé commercial américain accuse Londres de choisir Bruxelles contre Washington, alors que le pays se rapproche de l'Union. Après la défaite des républicains aux élections de mi-mandat, un chercheur de la LSE prévoit que Trump se tournera vers la politique étrangère, ce qui complique la <strong>relation</strong> pour Londres.",
      "Andy Burnham meets Donald Trump in New York in September 2026 and tries to keep good relations. But the American trade envoy accuses London of choosing Brussels over Washington, just as the country moves closer to the Union. After the Republican defeat in the midterm elections, an LSE researcher expects Trump to turn to foreign policy, which makes the <strong>relationship</strong> harder."]),
  ],
  side=[
    ('lignes', ("Opinion sur les États-Unis", "Opinion of the United States"),
       [(("Négative, juillet 2026", "Negative, July 2026"), ("60 %", "60%"), 100, '#3f5566'), (("Négative, sous Biden", "Negative, under Biden"), ("39 %", "39%"), 65, '#9db4de')],
       ("YouGov, 3 juillet 2026", "YouGov, 3 July 2026")),
    ('lignes', ("Investissements directs, 2025", "Direct investment, 2025"),
       [(("Américains au R.-U.", "American in the UK"), ("1 100 Md$", "$1,100bn"), 100, '#3f5566'), (("Britanniques aux É.-U.", "British in the US"), ("738 Md$", "$738bn"), 67, '#9db4de')],
       ("Congressional Research Service", "Congressional Research Service")),
    ('texte', ("Une relation « tendue »", "A “strained” relationship"),
       [("Le service de recherche du Congrès la juge « <b>strained</b> », le 2 décembre 2026.", "The Congressional Research Service judges it “<b>strained</b>” on 2 December 2026.")],
       ("CRS, R49527", "CRS, R49527")),
  ],
  ret=("La relation spéciale tient encore par la défense et l'argent, mais l'opinion britannique et la politique de Trump l'ont rendue plus fragile.",
       "The special relationship still holds through defence and money, but British opinion and Trump's policy have made it more fragile."),
),
]

MOTS = [('a close ally', 'un proche allié'), ('a junior partner', 'un partenaire de second rang'), ('a nuclear deterrent', 'une force de dissuasion nucléaire'),
        ('intelligence sharing', 'le partage du renseignement'), ('an air base', 'une base aérienne'), ('a state visit', "une visite d'État"),
        ('to stand shoulder to shoulder', 'se tenir côte à côte, faire front'), ('a poodle', "un caniche (un allié servile)"), ('the back of the queue', "la fin de la file d'attente"),
        ('strained relations', 'des relations tendues')]

ARTICLE = dict(href='../../../../actualites/en/articles/uk-bombers-withdraw-fairford-2026.html', img=A + 'uk-bombers-withdraw-fairford-2026.webp',
  alt=("L'entrée de la base RAF Fairford, avec le panneau de l'US Air Force et des barbelés", "The entrance to RAF Fairford, with the US Air Force sign and barbed wire"),
  meta=("Royaume-Uni · octobre 2026", "United Kingdom · October 2026"),
  titre=("Royaume-Uni : les États-Unis retirent leurs bombardiers de Fairford sur fond de menace iranienne", "United Kingdom: the United States withdraws its bombers from Fairford amid an Iranian threat"),
  resume=("Le 4 octobre 2026, le Pentagone retire ses bombardiers de Fairford, d'où partaient des frappes contre l'Iran, après un projet d'attentat que Londres attribue à <strong>Téhéran</strong>.",
          "On 4 October 2026 the Pentagon withdraws its bombers from Fairford, from where strikes against Iran were launched, after a plot for an attack that London attributes to <strong>Tehran</strong>."))

SOURCES = [
  (("2 déc. 2026", "2 Dec. 2026"), 'CRS', '#e7eefb', '#1d4f9c',
   ("Le service de recherche du Congrès décrit une relation <strong>tendue</strong>, avec des bases ouvertes aux seules opérations défensives.",
    "The Congressional Research Service describes a <strong>strained</strong> relationship, with bases open only to defensive operations."),
   'https://www.everycrsreport.com/reports/R49527.html', ("CRS : The United Kingdom and relations with the US", "CRS: The United Kingdom and relations with the US")),
  (("10 nov. 2026", "10 Nov. 2026"), 'LSE', '#f6e6ea', '#8c1d3a',
   ("Après les élections de mi-mandat, Trump devrait se tourner vers la <strong>politique étrangère</strong>, ce qui complique la tâche de Londres.",
    "After the midterms, Trump is expected to turn to <strong>foreign policy</strong>, which complicates London's task."),
   'https://blogs.lse.ac.uk/politicsandpolicy/burnham-trump-and-the-special-relationship-after-the-midterms/', ("LSE : Burnham, Trump and the special relationship", "LSE: Burnham, Trump and the special relationship")),
  (("3 juil. 2026", "3 July 2026"), 'YouGov', '#e4f3ef', '#0f6b5c',
   ("Les Britanniques jugent le rôle des États-Unis dans le monde plus <strong>négatif</strong> qu'avant.",
    "Britons judge the role of the United States in the world more <strong>negatively</strong> than before."),
   'https://yougov.com/en-gb/articles/55101-250-years-after-independence-how-do-britons-see-the-usa', ("YouGov : how do Britons see the USA?", "YouGov: how do Britons see the USA?")),
]
