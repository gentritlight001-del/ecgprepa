"""Cours complet « L'histoire du Canada » (fiche 01 du Canada), contenu bilingue (fr, en).

Construit par `python3 outils/civi-express/cours/bati.py histoire_ca` (suffixe _ca). Notes de vérification : voir CLAUDE.md.
Périmètre : de la Nouvelle-France à la Constitution de 1982 : Cartier et Champlain, la Conquête de 1759-1763 et l'Acte de Québec, les loyalistes et les deux Canadas, le gouvernement responsable (1848) et la Confédération (1867), l'expansion vers l'Ouest et le Pacifique canadien, la Grande Guerre, le statut de Westminster (1931), le rapatriement (1982).
Ne reprend ni la Révolution tranquille ni le référendum de 1995 (fiche 05), ni les pensionnats et les traités (06), ni le partage des compétences et l'aliénation de l'Ouest (02), ni les liens avec la Couronne (03).
"""
IM = 'images/'
A = '../../../../actualites/en/images/'

META = dict(fichier='l-histoire-du-canada', dossier='canada', fil=('Canada', "Histoire"),
  titre=("L'histoire du Canada · Civilisation anglophone", "The history of Canada · English-speaking civilisation"),
  og="L'histoire du Canada", photo=IM + 'histoire-peres-confederation.webp', pays='Canada', accent='#b3282d', gauche=4,
  desc=("Cours complet sur l'histoire du Canada : de la Nouvelle-France à la Constitution de 1982, "
        "avec 10 mots pour ta copie. En français et en anglais."))

HERO = dict(h1size=62,
  kick=('Civilisation anglophone · Canada · Fiche 01', 'Civilisation · Canada · Fiche 01'),
  h1=("L'histoire du Canada", 'The history of Canada'),
  chapo=("Le Canada est né de trois héritages : celui des peuples autochtones, celui de la France et celui de la Grande-Bretagne. Il est passé d'une colonie de fourrures à une fédération de dix provinces, sans révolution ni guerre d'indépendance, par une suite de lois et de compromis. Ce cours suit cette histoire, de Champlain à la Constitution de 1982, et montre pourquoi le pays reste à la fois uni et divisé.",
         "Canada was born of three inheritances: that of the Indigenous peoples, that of France and that of Britain. It went from a fur-trading colony to a federation of ten provinces, without revolution or war of independence, through a series of laws and compromises. This course follows that history, from Champlain to the 1982 Constitution, and shows why the country remains both united and divided."),
  quote=("« J'ai trouvé deux nations en guerre au sein d'un seul <span style=\"white-space: nowrap\">État. »</span>",
         "“I found two nations warring in the bosom of a single <span style=\"white-space: nowrap\">state.”</span>"),
  qsrc=("Lord Durham, rapport sur les affaires de l'Amérique du Nord britannique, 1839 (traduit)", "Lord Durham, Report on the Affairs of British North America, 1839"),
  img=IM + 'histoire-peres-confederation.webp', pos='50% 50%',
  alt=("Un grand tableau montrant les délégués de la conférence de 1864, en redingotes, réunis dans une salle devant des fenêtres", "A large painting showing the delegates of the 1864 conference, in frock coats, gathered in a hall in front of windows"),
  cap=("« Les Pères de la Confédération », tableau de Robert Harris (1884), qui représente la conférence de Québec de 1864 ; l'original a brûlé en 1916.", "“Fathers of Confederation”, painting by Robert Harris (1884), showing the 1864 Quebec conference; the original burned in 1916."),
  ess=(("L'essentiel en 3 idées", 'The key points in 3 ideas'), [
    (("Deux peuples fondateurs, un conquérant", "Two founding peoples, one conqueror"), ("Colonie française, le pays passe à la Grande-Bretagne en 1763, qui laisse aux Canadiens leur langue, leur religion et leur droit.", "A French colony, the country passes to Britain in 1763, which leaves the Canadiens their language, religion and law.")),
    (("Un pays fait par la loi", "A country made by law"), ("La Confédération de 1867 relie des colonies par un compromis, puis le pays s'étend jusqu'au Pacifique.", "The Confederation of 1867 links colonies by a compromise, then the country spreads to the Pacific.")),
    (("L'indépendance venue par étapes", "Independence by stages"), ("Entre 1931 et 1982, le Canada cesse de dépendre de Londres, sans rupture.", "Between 1931 and 1982 Canada ceases to depend on London, without a break.")),
  ]),
)

CHAPS = [
dict(
  t=("1534-1760 : la Nouvelle-France, un empire de fourrures", "1534-1760: New France, a fur empire"),
  subs=[
    (("Cartier et Champlain posent les bases", "Cartier and Champlain lay the foundations"),
     ["En 1534, Jacques Cartier prend possession de la région du Saint-Laurent au nom du roi de France. Les Français y cherchent d'abord un passage vers l'Asie, puis ils y trouvent la fourrure de castor. En 1608, Samuel de Champlain fonde <strong>Québec</strong>, sur un promontoire qui commande le fleuve. C'est le premier établissement durable de la France en Amérique du Nord.",
      "In 1534 Jacques Cartier takes possession of the St Lawrence region in the name of the king of France. The French first look there for a passage to Asia, then find beaver fur. In 1608 Samuel de Champlain founds <strong>Quebec</strong>, on a promontory that commands the river. It is France's first lasting settlement in North America."]),
    (("La fourrure fait vivre la colonie", "Fur keeps the colony alive"),
     ["Le commerce des fourrures repose sur des alliances avec les peuples autochtones, comme les Hurons et les Algonquins, qui apportent les peaux et reçoivent des armes et des marchandises. Les « coureurs des bois » parcourent le continent pour étendre ce <strong>commerce</strong>. La colonie s'étire ainsi sur le Saint-Laurent, les Grands Lacs et jusqu'au Mississippi, sans que le peuplement suive.",
      "The fur trade rests on alliances with Indigenous peoples, such as the Hurons and the Algonquins, who bring the pelts and receive weapons and goods. The “coureurs des bois” roam the continent to extend this <strong>trade</strong>. The colony thus stretches along the St Lawrence, the Great Lakes and as far as the Mississippi, without settlement keeping pace."]),
    (("Une colonie peu peuplée face aux treize colonies", "A thinly populated colony facing the thirteen colonies"),
     ["En 1663, Louis XIV reprend la colonie en main : il nomme un gouverneur et un intendant, et organise le peuplement par des <strong>seigneuries</strong> le long du fleuve. Mais la Nouvelle-France reste très peu peuplée, face aux treize colonies britanniques du sud, bien plus nombreuses et plus riches. Cette inégalité explique en grande partie sa défaite lors de la guerre de Sept Ans.",
      "In 1663 Louis XIV takes the colony back in hand: he appoints a governor and an intendant, and organises settlement through <strong>seigneuries</strong> along the river. But New France remains very thinly populated, compared with the thirteen British colonies to the south, far more numerous and richer. This inequality largely explains its defeat in the Seven Years' War."]),
  ],
  side=[
    ('fig', IM + 'histoire-champlain-arrivee-quebec.webp', ("Un tableau montrant le vaisseau de Champlain et des canots autochtones arrivant au pied du cap de Québec", "A painting showing Champlain's ship and Indigenous canoes arriving at the foot of Cape Quebec"),
       ("Québec, 1608 : l'arrivée de Samuel de Champlain, tableau de George Agnew Reid (1909).", "Quebec, 1608: the arrival of Samuel de Champlain, painting by George Agnew Reid (1909).")),
    ('fig', IM + 'histoire-traite-fourrures-hbc.webp', ("Des Autochtones et des traiteurs échangent des ballots de fourrures devant un poste de traite en rondins", "Indigenous people and traders exchange bundles of furs in front of a log trading post"),
       ("Un poste de la Compagnie de la baie d'Hudson : des Autochtones échangent des fourrures, gravure colorisée de 1882.", "A Hudson's Bay Company post: Indigenous people trade furs, coloured engraving of 1882.")),
  ],
  ret=("La Nouvelle-France est un empire de fourrures, étendu mais peu peuplé, face à des colonies britanniques plus fortes.",
       "New France is a fur empire, vast but thinly populated, facing stronger British colonies."),
),
dict(
  t=("1759-1774 : la Conquête britannique", "1759-1774: the British Conquest"),
  subs=[
    (("Wolfe prend Québec sur les plaines d'Abraham", "Wolfe takes Quebec on the Plains of Abraham"),
     ["Le 13 septembre 1759, l'armée britannique du général James Wolfe bat les troupes françaises du marquis de Montcalm sur les plaines d'Abraham, aux portes de Québec. Les deux chefs sont mortellement blessés dans la bataille. La <strong>chute</strong> de la ville, puis celle de Montréal en 1760, scelle le sort de la colonie, que la France ne peut plus secourir en pleine guerre de Sept Ans.",
      "On 13 September 1759 the British army of General James Wolfe beats the French troops of the Marquis de Montcalm on the Plains of Abraham, at the gates of Quebec. Both leaders are mortally wounded in the battle. The <strong>fall</strong> of the city, then that of Montreal in 1760, seals the colony's fate, which France can no longer relieve in the middle of the Seven Years' War."]),
    (("Le traité de Paris donne le Canada à Londres", "The Treaty of Paris gives Canada to London"),
     ["Par le traité de Paris de 1763, la France cède la Nouvelle-France à la Grande-Bretagne et ne garde que quelques îles. La même année, une <strong>Proclamation royale</strong> du 7 octobre crée la province de Québec, et réserve aux peuples autochtones les terres de l'intérieur, à l'ouest des Appalaches. Ce texte irrite les colons des treize colonies, qui voulaient s'étendre vers l'ouest.",
      "By the Treaty of Paris of 1763, France cedes New France to Britain and keeps only a few islands. The same year a <strong>Royal Proclamation</strong> of 7 October creates the province of Quebec, and reserves the interior lands west of the Appalachians for Indigenous peoples. This text irritates the settlers of the thirteen colonies, who wanted to expand westwards."]),
    (("La loi de 1774 respecte la langue et la foi des Canadiens", "The 1774 law respects the language and faith of the Canadiens"),
     ["En 1774, l'<strong>Acte de Québec</strong> rétablit le droit civil français, reconnaît le système des seigneuries et permet aux catholiques d'occuper des postes publics. Londres veut ainsi s'attacher la loyauté des Canadiens, juste avant la révolte américaine. Pour les treize colonies, ce texte fait partie des « lois intolérables » : il explique en partie leur rupture avec la Couronne.",
      "In 1774 the <strong>Quebec Act</strong> restores French civil law, recognises the seigneurial system and allows Catholics to hold public office. London thus wants to secure the loyalty of the Canadiens, just before the American revolt. For the thirteen colonies this text is one of the “Intolerable Acts”: it partly explains their break with the Crown."]),
  ],
  side=[
    ('fig', IM + 'histoire-mort-de-wolfe.webp', ("Un tableau montrant le général Wolfe mourant sur le champ de bataille, entouré d'officiers", "A painting showing General Wolfe dying on the battlefield, surrounded by officers"),
       ("« La Mort du général Wolfe », de Benjamin West (1770).", "“The Death of General Wolfe”, by Benjamin West (1770).")),
    ('texte', ("La Proclamation royale", "The Royal Proclamation"),
       [("Signée le <b>7 octobre 1763</b> : première reconnaissance écrite des droits des peuples autochtones sur leurs terres.", "Issued on <b>7 October 1763</b>: the first written recognition of Indigenous peoples' rights over their lands.")],
       ("Encyclopédie canadienne", "The Canadian Encyclopedia")),
    ('texte', ("L'Acte de Québec", "The Quebec Act"),
       [("Droit civil français, seigneuries et fonctions publiques pour les catholiques, en <b>1774</b>.", "French civil law, seigneuries and public office for Catholics, in <b>1774</b>.")],
       ("Encyclopédie canadienne", "The Canadian Encyclopedia")),
  ],
  ret=("Après la Conquête, Londres garde la province de Québec en respectant la langue, la religion et le droit des Canadiens.",
       "After the Conquest, London holds the province of Quebec by respecting the Canadiens' language, religion and law."),
),
dict(
  t=("1783-1840 : loyalistes, deux Canadas et révoltes", "1783-1840: loyalists, two Canadas and rebellions"),
  subs=[
    (("Les loyalistes fuient la république voisine", "The loyalists flee the neighbouring republic"),
     ["Après l'indépendance américaine, des dizaines de milliers de <strong>loyalistes</strong>, restés fidèles au roi, quittent les États-Unis pour les colonies britanniques du nord. Ils s'installent en Nouvelle-Écosse, au Nouveau-Brunswick et à l'ouest de la province de Québec. Ces anglophones, attachés au droit britannique, changent l'équilibre du pays. La guerre de 1812, où les Américains échouent à envahir le Canada, renforce leur loyauté.",
      "After American independence, tens of thousands of <strong>loyalists</strong>, who stayed faithful to the king, leave the United States for the British colonies of the north. They settle in Nova Scotia, New Brunswick and the west of the province of Quebec. These English speakers, attached to British law, change the country's balance. The War of 1812, in which the Americans fail to invade Canada, strengthens their loyalty."]),
    (("La loi de 1791 sépare le Haut et le Bas-Canada", "The 1791 law separates Upper and Lower Canada"),
     ["L'<strong>Acte constitutionnel</strong> de 1791 divise l'ancienne province de Québec en deux : le Haut-Canada, anglophone et soumis au droit britannique, et le Bas-Canada, francophone et catholique, qui garde son droit civil. Chaque colonie reçoit une assemblée élue. Mais le gouverneur et son conseil, nommés par Londres, gardent l'essentiel du pouvoir, ce qui nourrit la colère des élus.",
      "The <strong>Constitutional Act</strong> of 1791 divides the old province of Quebec in two: Upper Canada, English-speaking and subject to British law, and Lower Canada, French-speaking and Catholic, which keeps its civil law. Each colony receives an elected assembly. But the governor and his council, appointed by London, keep most of the power, which feeds the elected members' anger."]),
    (("Les rébellions de 1837 mènent à l'Acte d'Union", "The 1837 rebellions lead to the Act of Union"),
     ["En 1837-1838, des révoltes éclatent dans les deux Canadas, conduites par Louis-Joseph Papineau au Bas-Canada et William Lyon Mackenzie au Haut-Canada. Elles sont écrasées, mais Londres envoie lord Durham enquêter. Son rapport propose le gouvernement responsable et l'<strong>assimilation</strong> des francophones. L'Acte d'Union de 1840 réunit alors les deux colonies, au grand dépit des Canadiens français.",
      "In 1837-1838 revolts break out in both Canadas, led by Louis-Joseph Papineau in Lower Canada and William Lyon Mackenzie in Upper Canada. They are crushed, but London sends Lord Durham to investigate. His report proposes responsible government and the <strong>assimilation</strong> of French speakers. The 1840 Act of Union then joins the two colonies, to the great dismay of French Canadians."]),
  ],
  side=[
    ('fig', IM + 'histoire-loyalistes-arrivee.webp', ("Un tableau montrant des loyalistes, hommes et femmes en habits de l'époque, qui débarquent sur une rive devant des navires à l'ancre", "A painting showing loyalists, men and women in period dress, landing on a shore in front of anchored ships"),
       ("Des loyalistes débarquent au Nouveau-Brunswick après 1783 : tableau de Henry Sandham, peint plus d'un siècle plus tard.", "Loyalists land in New Brunswick after 1783: painting by Henry Sandham, made over a century later.")),
    ('fig', IM + 'histoire-patriotes-saint-eustache.webp', ("Une aquarelle montrant l'église de Saint-Eustache en feu et des soldats britanniques qui tirent sur les Patriotes", "A watercolour showing the church of Saint-Eustache on fire and British soldiers firing on the Patriotes"),
       ("Saint-Eustache (Bas-Canada), 14 décembre 1837 : l'armée britannique écrase les Patriotes, aquarelle de Charles Beauclerk (1840).", "Saint-Eustache (Lower Canada), 14 December 1837: the British army crushes the Patriotes, watercolour by Charles Beauclerk (1840).")),
  ],
  ret=("Les loyalistes, la loi de 1791 et les révoltes de 1837 forgent deux Canadas aux cultures différentes, puis les réunissent de force.",
       "The loyalists, the 1791 law and the 1837 revolts forge two Canadas of different cultures, then force them together."),
),
dict(
  t=("1848-1867 : le gouvernement responsable, puis la Confédération", "1848-1867: responsible government, then Confederation"),
  subs=[
    (("Les ministres répondent devant les élus", "Ministers answer to the elected"),
     ["En 1848, le gouverneur général lord Elgin appelle au pouvoir Louis-Hippolyte La Fontaine et Robert Baldwin, chefs de la majorité de l'Assemblée. C'est le premier <strong>gouvernement responsable</strong> de la province du Canada : le gouvernement doit désormais avoir la confiance des élus, et non seulement celle du gouverneur. Le Canada acquiert son autonomie par la pratique, sans révolution.",
      "In 1848 Governor General Lord Elgin calls to power Louis-Hippolyte La Fontaine and Robert Baldwin, leaders of the majority in the Assembly. It is the first <strong>responsible government</strong> of the Province of Canada: the government must now have the confidence of the elected members, and not only that of the governor. Canada gains autonomy through practice, without revolution."]),
    (("Une impasse politique pousse les colonies à s'unir", "A political deadlock pushes the colonies to unite"),
     ["Dans les années 1860, la province du Canada est bloquée : l'Ouest anglophone et l'Est francophone s'y neutralisent. S'y ajoutent la peur d'une attaque américaine, au sortir de la guerre de Sécession, et la fin du traité de libre-échange avec les États-Unis. Les colonies cherchent donc à s'unir, lors de conférences à <strong>Charlottetown</strong>, Québec et Londres.",
      "In the 1860s the Province of Canada is deadlocked: the English-speaking West and the French-speaking East cancel each other out. To this are added the fear of an American attack, after the Civil War, and the end of the free-trade treaty with the United States. The colonies therefore seek to unite, in conferences at <strong>Charlottetown</strong>, Quebec and London."]),
    (("La loi de 1867 crée une fédération de quatre provinces", "The 1867 law creates a federation of four provinces"),
     ["Le 1er juillet 1867, la <strong>loi sur l'Amérique du Nord britannique</strong> crée le Dominion du Canada, une fédération de quatre provinces : l'Ontario, le Québec, la Nouvelle-Écosse et le Nouveau-Brunswick. John A. Macdonald en est le premier Premier ministre. Le choix du fédéralisme protège la minorité francophone, qui garde son contrôle sur l'éducation, le droit civil et la religion.",
      "On 1 July 1867 the <strong>British North America Act</strong> creates the Dominion of Canada, a federation of four provinces: Ontario, Quebec, Nova Scotia and New Brunswick. John A. Macdonald is its first Prime Minister. The choice of federalism protects the French-speaking minority, which keeps control over education, civil law and religion."]),
  ],
  side=[
    ('pers', IM + 'histoire-macdonald-portrait.webp', ("Portrait de John A. Macdonald", "Portrait of John A. Macdonald"),
       ("<b>John A. Macdonald</b>, premier Premier ministre du Canada, de 1867 à 1873 puis de 1878 à 1891", "<b>John A. Macdonald</b>, first Prime Minister of Canada, from 1867 to 1873 then from 1878 to 1891")),
    ('texte', ("Les trois conférences", "The three conferences"),
       [("Charlottetown (Île-du-Prince-Édouard), <b>septembre 1864</b> ; Québec, <b>octobre 1864</b>, avec 72 résolutions ; Londres, <b>1866</b>.", "Charlottetown (Prince Edward Island), <b>September 1864</b>; Quebec, <b>October 1864</b>, with 72 resolutions; London, <b>1866</b>.")],
       ("Parlement du Canada", "Parliament of Canada")),
    ('texte', ("D'où viennent les mots « Canada » et « Dominion »", "Where “Canada” and “Dominion” come from"),
       [("« Canada » vient d'un mot iroquoien, <b>kanata</b>, le « village ». « Dominion » vient du psaume 72 : « qu'il domine de la mer à la mer ».", "“Canada” comes from an Iroquoian word, <b>kanata</b>, “village”. “Dominion” comes from Psalm 72: “he shall have dominion from sea to sea”.")],
       ("Encyclopédie canadienne", "The Canadian Encyclopedia")),
  ],
  ret=("La Confédération de 1867 naît d'une impasse politique et d'un compromis qui protège la minorité francophone.",
       "The Confederation of 1867 is born of a political deadlock and a compromise that protects the French-speaking minority."),
),
dict(
  t=("1867-1914 : un pays d'un océan à l'autre", "1867-1914: a country from sea to sea"),
  subs=[
    (("Le Dominion s'étend vers l'Ouest", "The Dominion expands westwards"),
     ["Dès 1869-1870, le Canada achète à la Compagnie de la baie d'Hudson les immenses terres de l'Ouest. Les Métis du Manitoba, conduits par Louis Riel, s'y opposent et obtiennent la création de la <strong>province du Manitoba</strong> en 1870. Pour imposer l'ordre dans les plaines, Ottawa fonde en 1873 une force de police à cheval, ancêtre de la Gendarmerie royale.",
      "From 1869-1870 Canada buys the immense western lands from the Hudson's Bay Company. The Métis of Manitoba, led by Louis Riel, resist this sale made without them and win the creation of the <strong>province of Manitoba</strong> in 1870. To impose order on the plains, Ottawa founds in 1873 a mounted police force, ancestor of the Royal Canadian Mounted Police."]),
    (("Le Pacifique canadien relie le pays", "The Canadian Pacific links the country"),
     ["Pour attirer la Colombie-Britannique, le gouvernement promet un chemin de fer jusqu'au Pacifique. La <strong>Canadian Pacific Railway</strong> est achevée le 7 novembre 1885 à Craigellachie, en Colombie-Britannique. Mais la même année, Louis Riel, qui avait dirigé une nouvelle révolte des Métis en Saskatchewan, est condamné et pendu. Les Canadiens français y voient un affront.",
      "To attract British Columbia, the government promises a railway to the Pacific. The <strong>Canadian Pacific Railway</strong> is completed on 7 November 1885 at Craigellachie, in British Columbia. The line even lets troops reach the plains quickly to crush a new Métis revolt in Saskatchewan. But the same year its leader Louis Riel is convicted and hanged. French Canadians see this as an affront."]),
    (("L'immigration peuple les Prairies", "Immigration settles the Prairies"),
     ["Sous le gouvernement de Wilfrid Laurier, premier Premier ministre francophone, le ministre de l'Intérieur Clifford Sifton recrute des agriculteurs en Europe pour <strong>peupler</strong> les Prairies. Des centaines de milliers de migrants arrivent, ukrainiens, allemands, scandinaves. Deux provinces nouvelles, l'Alberta et la Saskatchewan, naissent. Mais les Asiatiques, eux, sont visés par des taxes et des restrictions.",
      "Under the government of Wilfrid Laurier, the first French-speaking Prime Minister, Interior Minister Clifford Sifton recruits farmers in Europe to <strong>settle</strong> the Prairies. Hundreds of thousands of migrants arrive, Ukrainians, Germans, Scandinavians. Two new provinces, Alberta and Saskatchewan, are born. But Asians are targeted by taxes and restrictions."]),
  ],
  side=[
    ('fig', IM + 'histoire-cpr-dernier-rail.webp', ("Un groupe d'ouvriers et de dirigeants, en manteaux sombres, rassemblés autour du dernier crampon posé sur la voie à Craigellachie", "A group of workers and executives, in dark coats, gathered around the last spike driven into the track at Craigellachie"),
       ("Craigellachie (Colombie-Britannique), 7 novembre 1885 : Donald Smith enfonce le dernier crampon du Canadien Pacifique.", "Craigellachie (British Columbia), 7 November 1885: Donald Smith drives the last spike of the Canadian Pacific.")),
    ('pers', IM + 'histoire-riel-portrait.webp', ("Portrait de Louis Riel", "Portrait of Louis Riel"),
       ("<b>Louis Riel</b>, chef des Métis, pendu en 1885", "<b>Louis Riel</b>, Métis leader, hanged in 1885")),
    ('texte', ("Les provinces qui rejoignent le pays", "The provinces that join the country"),
       [("Colombie-Britannique <b>1871</b>, Île-du-Prince-Édouard <b>1873</b>, Alberta et Saskatchewan <b>1905</b>, Terre-Neuve <b>1949</b>.", "British Columbia <b>1871</b>, Prince Edward Island <b>1873</b>, Alberta and Saskatchewan <b>1905</b>, Newfoundland <b>1949</b>.")],
       ("Gouvernement du Canada", "Government of Canada")),
  ],
  ret=("En quarante ans, le Dominion s'étend jusqu'au Pacifique, grâce au chemin de fer et à l'immigration, au prix de révoltes écrasées.",
       "In forty years the Dominion spreads to the Pacific, thanks to the railway and immigration, at the price of crushed revolts."),
),
dict(
  t=("1914-1982 : de la colonie à la nation souveraine", "1914-1982: from colony to sovereign nation"),
  subs=[
    (("La Grande Guerre forge une identité nationale", "The Great War forges a national identity"),
     ["En 1914, le Canada entre en guerre automatiquement avec la Grande-Bretagne, sans avoir été consulté. Ses soldats s'illustrent à <strong>Vimy</strong> en avril 1917, où le Corps canadien combat pour la première fois réuni. Cette victoire devient un mythe national. Mais la conscription imposée en 1917 oppose violemment anglophones et francophones, qui n'y voient pas leur guerre.",
      "In 1914 Canada enters the war automatically alongside Britain, without having been consulted. Its soldiers distinguish themselves at <strong>Vimy</strong> in April 1917, where the Canadian Corps fights united for the first time. This victory becomes a national myth. But conscription imposed in 1917 sets English and French speakers violently against each other, the latter not seeing it as their war."]),
    (("Le statut de Westminster reconnaît l'indépendance", "The Statute of Westminster recognises independence"),
     ["Le statut de Westminster de 1931 reconnaît aux dominions, dont le Canada, une pleine <strong>indépendance</strong> législative : Londres ne peut plus voter de lois pour eux sans leur accord. Un point reste pourtant au Royaume-Uni : la Constitution canadienne ne peut être modifiée que par le Parlement britannique, car les provinces et Ottawa ne s'entendent pas sur une procédure de révision.",
      "The Statute of Westminster of 1931 grants the dominions, Canada among them, full legislative <strong>independence</strong>: London can no longer pass laws for them without their consent. One point nevertheless remains in the United Kingdom: the Canadian Constitution can only be amended by the British Parliament, because the provinces and Ottawa cannot agree on an amending procedure."]),
    (("En 1982, le Canada rapatrie sa Constitution", "In 1982 Canada brings home its Constitution"),
     ["Après des années de négociations, le Premier ministre Pierre Elliott Trudeau fait <strong>rapatrier</strong> la Constitution. La loi constitutionnelle est proclamée par la reine Élisabeth II à Ottawa le 17 avril 1982. Elle contient une Charte des droits et libertés et une formule de modification. Le Québec, qui refuse ce compromis, ne la signe pas, ce qui nourrit encore le débat sur l'unité du pays.",
      "After years of negotiation, Prime Minister Pierre Elliott Trudeau has the Constitution <strong>brought home</strong>. The Constitution Act is proclaimed by Queen Elizabeth II in Ottawa on 17 April 1982. It contains a Charter of Rights and Freedoms and an amending formula. Quebec, which rejects this compromise, does not sign it, which still feeds the debate on the country's unity."]),
  ],
  side=[
    ('fig', IM + 'histoire-vimy-char.webp', ("Un char britannique et des fantassins canadiens qui avancent dans un paysage ravagé par les obus à Vimy", "A British tank and Canadian infantry advancing through a shell-torn landscape at Vimy"),
       ("Vimy (France), avril 1917 : un char Mark II et des fantassins canadiens à l'assaut de la crête.", "Vimy (France), April 1917: a Mark II tank and Canadian infantry attack the ridge.")),
    ('texte', ("Le statut de Westminster", "The Statute of Westminster"),
       [("Voté par le Parlement britannique le <b>11 décembre 1931</b>.", "Passed by the British Parliament on <b>11 December 1931</b>.")],
       ("Parlement du Canada", "Parliament of Canada")),
    ('texte', ("Le drapeau et la Charte", "The flag and the Charter"),
       [("Feuille d'érable hissée pour la première fois le <b>15 février 1965</b> ; Constitution proclamée le <b>17 avril 1982</b>.", "Maple leaf flag first raised on <b>15 February 1965</b>; Constitution proclaimed on <b>17 April 1982</b>.")],
       ("Patrimoine canadien", "Canadian Heritage")),
  ],
  ret=("Le Canada devient souverain par étapes, de 1931 à 1982, sans jamais rompre avec la Couronne.",
       "Canada becomes sovereign by stages, from 1931 to 1982, without ever breaking with the Crown."),
),
]

MOTS = [('Confederation', 'la Confédération (1867)'), ('the Conquest', 'la Conquête britannique'),
        ('a loyalist', 'un loyaliste'), ('responsible government', 'le gouvernement responsable'),
        ('the fur trade', 'la traite des fourrures'), ('the Dominion of Canada', 'le Dominion du Canada'),
        ('a Father of Confederation', 'un Père de la Confédération'), ('patriation', 'le rapatriement de la Constitution'),
        ('the Prairies', 'les Prairies'), ('conscription', 'la conscription')]

ARTICLE = dict(href='../../../../actualites/en/articles/canada-journee-verite-reconciliation-2026.html', img=A + 'canada-journee-verite-reconciliation-2026.webp',
  alt=("La Journée nationale de la vérité et de la réconciliation au Canada, en 2026", "The National Day for Truth and Reconciliation in Canada, in 2026"),
  meta=("Canada · septembre 2026", "Canada · September 2026"),
  titre=("Canada : la Journée de la vérité et de la réconciliation, un devoir de mémoire", "Canada: the Day for Truth and Reconciliation, a duty of memory"),
  resume=("Chaque 30 septembre, le Canada rappelle l'histoire des <strong>pensionnats</strong> autochtones, un chapitre longtemps tu de la colonisation.",
          "Each 30 September Canada recalls the history of Indigenous <strong>residential schools</strong>, a chapter of colonisation long kept silent."))

SOURCES = [
  (("2026", "2026"), 'Encyclopédie canadienne', '#fbe9ee', '#a3244a',
   ("La Proclamation royale du <strong>7 octobre 1763</strong> établit la province de Québec et réserve les terres de l'intérieur aux peuples autochtones.",
    "The Royal Proclamation of <strong>7 October 1763</strong> establishes the province of Quebec and reserves interior lands for Indigenous peoples."),
   'https://www.thecanadianencyclopedia.ca/en/article/royal-proclamation-of-1763', ("Encyclopédie canadienne : Royal Proclamation of 1763", "The Canadian Encyclopedia: Royal Proclamation of 1763")),
  (("2026", "2026"), 'Encyclopédie canadienne', '#e7eefb', '#25509a',
   ("La province de Québec compte <strong>69 810</strong> habitants en 1765 ; l'Acte de Québec de 1774 rétablit le droit civil français.",
    "The province of Quebec has <strong>69,810</strong> inhabitants in 1765; the Quebec Act of 1774 restores French civil law."),
   'https://www.thecanadianencyclopedia.ca/en/article/province-of-quebec-1763-91', ("Encyclopédie canadienne : Province of Quebec, 1763-91", "The Canadian Encyclopedia: Province of Quebec, 1763-91")),
  (("2026", "2026"), 'Musée canadien de l\'histoire', '#e6f3ef', '#16674f',
   ("Le <strong>gouvernement responsable</strong> naît en 1848 avec La Fontaine et Baldwin.",
    "<strong>Responsible government</strong> is born in 1848 with La Fontaine and Baldwin."),
   'https://historymuseum.ca/history-hall/responsible-government', ("Musée canadien de l'histoire : responsible government", "Canadian Museum of History: responsible government")),
]
