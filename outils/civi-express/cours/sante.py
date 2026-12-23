"""Cours complet « Le système de santé » (fiche 27 des États-Unis), contenu bilingue (fr, en).

Construit par `python3 outils/civi-express/cours/bati.py sante`. Notes de vérification : voir CLAUDE.md.
Périmètre : l'assurance liée à l'emploi, l'échec de l'assurance pour tous, l'Obamacare, le coût du système, le prix des médicaments, puis l'idée
d'une assurance publique et la bataille des aides. Ne reprend ni la création de Medicare et Medicaid en 1965 (fiche 04), ni l'arrêt NFIB v. Sebelius
(fiche 08), ni la date du 23 mars 2010 (fiche 15), ni les coupes de 2025 dans Medicaid (fiche 18), ni les opioïdes (28), l'avortement (29), la rougeole
(carte de la fiche 40) ni la fin des crédits d'impôt renforcés et les 114 % de KFF (sujet « L'Amérique inabordable »).
"""
IM = 'images/'
A = '../../../../actualites/en/images/'

META = dict(fichier='le-systeme-de-sante',
  titre=("Le système de santé · Civilisation anglophone", "The health care system · Civilisation anglophone"),
  og="Le système de santé", photo=IM + 'sante-heros.webp', pays='États-Unis', accent='#c1272d', gauche=4,
  desc=("Cours complet sur le système de santé aux États-Unis : l'assurance liée à l'emploi, l'échec de l'assurance pour tous, l'Obamacare, le coût record des soins, "
        "le prix des médicaments, l'idée d'une assurance publique, avec 10 mots pour ta copie. En français et en anglais."))

HERO = dict(h1size=70,
  kick=('Civilisation anglophone · États-Unis · Fiche 27', 'Civilisation · United States · Fiche 27'),
  h1=("Le système de santé", 'The health care system'),
  chapo=("Les États-Unis dépensent <strong>deux fois plus</strong> pour leur santé que les autres pays riches, et pourtant des dizaines de millions d'habitants n'ont pas d'assurance sûre. Le pays est le seul pays riche sans <strong>couverture universelle</strong> : on est assuré par son employeur, par l'État si l'on est vieux ou pauvre, ou par soi-même. Une question divise les deux camps : la santé est-elle un <strong>droit</strong>, ou un bien que chacun doit payer ?",
         "The United States spends <strong>twice as much</strong> on health as other rich countries, and yet tens of millions of people have no secure insurance. It is the only rich country without <strong>universal coverage</strong>: people are insured by their employer, by the state if they are old or poor, or by themselves. One question divides the two camps: is health a <strong>right</strong>, or a good that everyone must pay for?"),
  quote=("« Chaque Américain […] aura des soins de qualité, comme un droit fondamental et non un <span style=\"white-space: nowrap\">privilège. »</span>",
         "“Every American […] will have decent, quality health care as a fundamental right and not a <span style=\"white-space: nowrap\">privilege.”</span>"),
  qsrc=("Ted Kennedy, sénateur du Massachusetts, convention démocrate de Denver, 25 août 2008 (traduit)",
        "Ted Kennedy, senator from Massachusetts, Democratic convention in Denver, 25 August 2008"),
  img=IM + 'sante-heros.webp',
  alt=("Une rue du centre de Seattle au soleil : au fond, un cortège de manifestants avec des pancartes", "A sunny street in downtown Seattle: in the background, a march of protesters with signs"),
  cap=("Seattle, 24 juillet 2021 : une marche pour « Medicare for All », l'assurance maladie publique pour tous, remonte une rue du centre-ville.",
       "Seattle, 24 July 2021: a march for “Medicare for All”, public health insurance for everyone, goes up a downtown street."),
  ess=(("L'essentiel en 3 idées", 'The key points in 3 ideas'), [
    (("Un système né de la guerre", "A system born of war"), ("L'assurance par l'employeur date d'un accident de l'histoire, le gel des salaires de 1943, et l'assurance pour tous s'est brisée sur la peur de la « médecine socialisée ».", "Employer-based insurance dates from an accident of history, the 1943 wage freeze, and insurance for all has been broken by the fear of “socialised medicine”.")),
    (("Cher sans soigner mieux", "Costly without healing better"), ("Le pays dépense presque deux fois plus que ses voisins riches pour une espérance de vie plus courte : ce sont les prix, plus que les soins, qui coûtent.", "The country spends nearly twice as much as its rich peers for a shorter life expectancy: it is prices, more than care, that cost.")),
    (("Une réforme toujours disputée", "A reform still disputed"), ("L'Obamacare a réduit de moitié les non-assurés, mais la gauche veut une assurance publique et la droite veut plus de marché : chaque élection rouvre le débat.", "Obamacare halved the uninsured, but the left wants public insurance and the right wants more market: each election reopens the debate.")),
  ]),
)

CHAPS = [
dict(
  t=("L'assurance dépend d'abord de l'emploi", "Insurance depends first on the job"),
  subs=[
    (("La guerre fait de l'employeur le grand assureur", "The war makes the employer the great insurer"),
     ["Pendant la guerre, l'État gèle les salaires pour freiner l'inflation, mais pas les avantages offerts en plus du salaire. Les entreprises manquent de bras et se mettent à proposer une <strong>assurance santé</strong> pour attirer les ouvriers. L'exemple le plus célèbre est celui des chantiers navals de Richmond, en Californie : l'industriel <strong>Henry Kaiser</strong> demande au médecin Sidney Garfield de soigner ses ouvriers contre quelques cents par jour, et l'hôpital de campagne du chantier ouvre le 10 août 1942.",
      "During the war, the state freezes wages to curb inflation, but not the benefits offered on top of pay. Companies are short of hands and start offering <strong>health insurance</strong> to attract workers. The most famous example is the shipyards of Richmond, California: the industrialist <strong>Henry Kaiser</strong> asks the doctor Sidney Garfield to treat his workers for a few cents a day, and the yard's field hospital opens on 10 August 1942."]),
    (("L'habitude s'installe parce que l'employeur paie et que l'impôt l'épargne", "The habit sets in because the employer pays and tax spares it"),
     ["L'habitude survit à la guerre parce qu'elle arrange tout le monde. L'employeur paie une part de la prime, et le salarié n'est <strong>pas imposé</strong> sur cet avantage, ce qui rend l'assurance du travail bien moins chère qu'un contrat acheté seul. Les syndicats la négocient dans les conventions collectives. Le travail décide ainsi non seulement du revenu, mais aussi du droit de se faire soigner sans payer le prix fort : <strong>un régime fait pour les salariés</strong>, pas pour les citoyens.",
      "The habit outlives the war because it suits everyone. The employer pays part of the premium, and the employee is <strong>not taxed</strong> on this benefit, which makes work-based insurance much cheaper than a contract bought alone. Unions negotiate it in collective agreements. Work thus decides not only income but also the right to be treated without paying full price: <strong>a scheme made for employees</strong>, not for citizens."]),
    (("Perdre son emploi, c'est perdre son assurance", "Losing your job means losing your insurance"),
     ["Le lien a un coût : <strong>perdre son emploi, c'est perdre son assurance</strong>, au moment où l'on en a le plus besoin. Pour adoucir ce choc, le Congrès vote en 1986 la loi COBRA : elle permet de garder le contrat de son ancien employeur pendant dix-huit mois, à condition de payer soi-même la prime entière, avec une petite marge. La loi rend la continuité <strong>possible, pas abordable</strong>, et elle ne couvre que les salariés des entreprises d'au moins vingt personnes.",
      "The link has a cost: <strong>losing your job means losing your insurance</strong>, just when you need it most. To soften this blow, Congress passes the COBRA law in 1986: it lets people keep their former employer's plan for eighteen months, provided they pay the full premium themselves, plus a small margin. The law makes continuity <strong>possible, not affordable</strong>, and it covers only employees of companies with at least twenty people."]),
  ],
  side=[
    ('fig', IM + 'sante-emploi-2.webp', ("Vue aérienne d'un grand chantier naval au bord d'une baie, avec ses cales et ses entrepôts", "Aerial view of a large shipyard on a bay, with its slipways and warehouses"),
       ("Richmond (Californie), 1944 : le chantier naval n° 3 de Kaiser, vu d'avion.", "Richmond (California), 1944: Kaiser's Shipyard No. 3, seen from the air.")),
    ('lignes', ("Comment les Américains sont assurés, 2025", "How Americans are insured, 2025"),
       [(("Par l'employeur", "By an employer"), ("53,5 %", "53.5%"), 53.5, '#b3282d'),
        (("Medicare (65 ans et plus)", "Medicare (65 and over)"), ("20,1 %", "20.1%"), 20.1, '#14213d'),
        (("Medicaid (revenus modestes)", "Medicaid (low incomes)"), ("17,1 %", "17.1%"), 17.1, '#9db4de')],
       ("Census, 15 septembre 2026", "Census, 15 September 2026")),
    ('pers', IM + 'sante-portrait-kaiser.webp', ("Portrait d'Henry Kaiser", "Portrait of Henry Kaiser"),
       ("<b>Henry Kaiser</b>, industriel, 1882-1967", "<b>Henry Kaiser</b>, industrialist, 1882-1967")),
  ],
  ret=("L'assurance par l'employeur est née du gel des salaires de guerre, et elle fait de l'emploi la clé de l'accès aux soins.",
       "Employer-based insurance was born of the wartime wage freeze, and it makes the job the key to access to care."),
),
dict(
  t=("L'assurance pour tous échoue toujours contre la peur de la médecine socialisée", "Insurance for all always fails against the fear of socialised medicine"),
  subs=[
    (("Truman demande une assurance nationale, les médecins répliquent", "Truman asks for national insurance, the doctors reply"),
     ["Un projet d'assurance pour tous revient presque à chaque génération et se heurte à la même objection : l'État finirait par décider à la place du médecin et du malade. Le 19 novembre 1945, <strong>Harry Truman</strong> demande une assurance maladie nationale. Les médecins répliquent : en 1949, leur association, l'AMA, engage une agence de San Francisco pour mener une campagne qui répète partout que ce serait de la <strong>« médecine socialisée »</strong>. Le projet n'est jamais voté.",
      "A plan for insurance for all returns almost every generation and meets the same objection: the state would end up deciding in place of doctor and patient. On 19 November 1945 <strong>Harry Truman</strong> asks for national health insurance. The doctors reply: in 1949 their association, the AMA, hires a San Francisco agency to run a campaign that repeats everywhere it would be <strong>“socialised medicine”</strong>. The plan is never passed."]),
    (("Les Clinton reprennent le projet et se heurtent aux assureurs", "The Clintons revive the plan and clash with insurers"),
     ["Plus de quarante ans plus tard, la scène se rejoue. En 1993, Bill Clinton confie à <strong>Hillary Clinton</strong> une grande réforme. Les assureurs ne contestent pas le principe de front : leur fédération diffuse les spots de <strong>« Harry et Louise »</strong>, un couple de classe moyenne qui s'inquiète, dans sa cuisine, de devoir choisir parmi des plans conçus par l'administration. La peur de <strong>perdre son médecin</strong> s'installe.",
      "More than forty years later, the scene is replayed. In 1993 Bill Clinton entrusts <strong>Hillary Clinton</strong> with a major reform. Insurers do not challenge the principle head-on: their federation runs the <strong>“Harry and Louise”</strong> ads, a middle-class couple who worry, in their kitchen, about having to choose among plans designed by the administration. The fear of <strong>losing your doctor</strong> takes hold."]),
    (("Le plan est enterré faute de majorité, et la méfiance reste", "The plan is buried for lack of a majority, and mistrust remains"),
     ["Le 26 septembre 1994, le chef de la majorité démocrate au Sénat, George Mitchell, annonce que le projet est <strong>abandonné</strong>. Le Congrès n'a pas voté contre un principe : il n'a trouvé aucun texte capable de réunir une majorité. Cette histoire explique la suite : les réformateurs renoncent à une assurance publique pour tous et cherchent une voie qui <strong>préserve les assureurs privés</strong>.",
      "On 26 September 1994 the Senate Democratic majority leader, George Mitchell, announces that the plan is <strong>abandoned</strong>. Congress did not vote against a principle: it found no text able to gather a majority. This history explains what follows: reformers give up on public insurance for all and look for a path that <strong>preserves private insurers</strong>."]),
  ],
  side=[
    ('pers', IM + 'guerrefroide-portrait-truman.webp', ("Portrait de Harry Truman", "Portrait of Harry Truman"),
       ("<b>Harry Truman</b>, président de 1945 à 1953", "<b>Harry Truman</b>, president from 1945 to 1953")),
    ('texte', ("La campagne de l'AMA en 1949", "The AMA campaign of 1949"),
       [("D'après le magazine Time, elle coûte 4,5 millions de dollars. À son départ, le président de l'AMA se vante d'avoir « vaincu les efforts pour socialiser la médecine ».", "According to Time magazine, it costs $4.5 million. On leaving, the AMA's president boasts of having “defeated the efforts to socialize medicine”.")],
       ("Time", "Time")),
    ('fig', IM + 'sante-clinton.webp', ("Hillary Clinton, souriante, parle devant un micro dans une salle d'audience du Congrès", "Hillary Clinton, smiling, speaks into a microphone in a congressional hearing room"),
       ("Washington, septembre 1993 : Hillary Clinton, chargée par son mari de la réforme de la santé, devant une commission du Congrès.", "Washington, September 1993: Hillary Clinton, tasked by her husband with health reform, before a congressional committee.")),
  ],
  ret=("Truman en 1945 et Clinton en 1994 échouent contre la même peur : celle de voir l'État décider à la place du médecin et du malade.",
       "Truman in 1945 and Clinton in 1994 fail against the same fear: that of the state deciding in place of doctor and patient."),
),
dict(
  t=("L'Obamacare étend l'assurance sans créer d'assurance publique", "Obamacare extends insurance without creating public insurance"),
  subs=[
    (("Le modèle vient d'un gouverneur républicain", "The model comes from a Republican governor"),
     ["La loi de 2010 passe pour une idée de la gauche, mais son noyau vient d'ailleurs. Le 12 avril 2006, le gouverneur républicain du Massachusetts, <strong>Mitt Romney</strong>, signe la réforme de santé de son État : chacun doit être assuré, les plus modestes sont aidés, et une plateforme publique permet de comparer des contrats privés. <strong>L'obligation de s'assurer</strong> en est la clé : sans elle, les assureurs ne peuvent pas accepter les malades sans faire monter les prix pour tous.",
      "The 2010 law is seen as a left-wing idea, but its core comes from elsewhere. On 12 April 2006 the Republican governor of Massachusetts, <strong>Mitt Romney</strong>, signs his state's health reform: everyone must be insured, the poorest are helped, and a public platform lets people compare private plans. <strong>The mandate to buy insurance</strong> is its key: without it, insurers cannot accept the sick without raising prices for everyone."]),
    (("Un lancement raté fixe l'image d'une machine bureaucratique", "A botched launch fixes the image of a bureaucratic machine"),
     ["Barack Obama étend ce modèle au pays entier. Mais le 1er octobre 2013, le site <strong>HealthCare.gov</strong> ouvre aux inscriptions, et il ne fonctionne presque pas : d'après des notes obtenues par la Chambre des représentants, six personnes seulement réussissent à s'inscrire ce jour-là, et la ministre de la Santé, Kathleen Sebelius, parle d'une « débâcle » dont elle accepte d'être tenue responsable. La réforme survit à ce lancement, mais l'image d'une <strong>machine bureaucratique</strong> lui colle longtemps.",
      "Barack Obama extends this model to the whole country. But on 1 October 2013 the <strong>HealthCare.gov</strong> site opens for enrolment, and it barely works: according to notes obtained by the House of Representatives, only six people manage to sign up that day, and the Health secretary, Kathleen Sebelius, speaks of a “debacle” for which she accepts to be held accountable. The reform survives this launch, but the image of a <strong>bureaucratic machine</strong> sticks for a long time."]),
    (("Elle survit à l'abrogation, mais sans son obligation", "It survives repeal, but without its mandate"),
     ["Les républicains promettent d'abroger la loi, et en 2017, ils ont la majorité pour le faire. Le 28 juillet 2017, le Sénat rejette l'abrogation par 49 voix contre 51, avec le vote décisif du sénateur <strong>John McCain</strong>. Mais la loi fiscale du 22 décembre 2017 ramène à zéro l'amende de ceux qui ne s'assurent pas, à partir de 2019 : la réforme survit, <strong>amputée de son obligation</strong>.",
      "Republicans promise to repeal the law, and in 2017 they have the majority to do it. On 28 July 2017 the Senate rejects repeal by 49 votes to 51, with the decisive vote of Senator <strong>John McCain</strong>. But the tax law of 22 December 2017 reduces to zero the penalty for those who do not buy insurance, from 2019: the reform survives, <strong>stripped of its mandate</strong>."]),
  ],
  side=[
    ('pers', IM + 'pauv-portrait-romney.webp', ("Portrait de Mitt Romney", "Portrait of Mitt Romney"),
       ("<b>Mitt Romney</b>, gouverneur du Massachusetts de 2003 à 2007", "<b>Mitt Romney</b>, governor of Massachusetts from 2003 to 2007")),
    ('fig', IM + 'sante-aca.webp', ("Barack Obama signe la loi à un bureau devant des élus debout, dont Joe Biden", "Barack Obama signs the law at a desk before standing lawmakers, Joe Biden among them"),
       ("Washington, mars 2010 : Barack Obama signe l'Affordable Care Act, entouré d'élus démocrates et de Joe Biden.", "Washington, March 2010: Barack Obama signs the Affordable Care Act, surrounded by Democratic lawmakers and Joe Biden.")),
    ('lignes', ("Américains sans assurance", "Americans without insurance"),
       [(("2010", "2010"), ("16,3 %", "16.3%"), 16.3, '#b3282d'),
        (("2025", "2025"), ("7,9 %", "7.9%"), 7.9, '#14213d')],
       ("Census, 15 septembre 2026 (26,7 millions de personnes en 2025)", "Census, 15 September 2026 (26.7 million people in 2025)")),
  ],
  ret=("L'Obamacare est une idée de marché passée à l'échelle du pays : elle a réduit de moitié les non-assurés sans créer d'assurance publique.",
       "Obamacare is a market idea scaled up to the country: it halved the uninsured without creating public insurance."),
),
dict(
  t=("Le pays dépense le plus au monde, sans soigner mieux", "The country spends the most in the world, without healing better"),
  subs=[
    (("Le coût vient des prix, plus que des soins", "The cost comes from prices, more than from care"),
     ["Les Américains ne se soignent pas beaucoup plus que les autres : ils paient surtout <strong>chaque soin plus cher</strong>. Dans le reste du monde riche, l'État fixe ou négocie les prix des actes et des médicaments. Aux États-Unis, ce sont les hôpitaux, les assureurs et les laboratoires qui les fixent, un à un, et les frais d'administration de ce système éclaté s'ajoutent à la facture. Le résultat est un record : le pays dépense presque <strong>deux fois plus</strong> par habitant que la moyenne des pays riches comparables.",
      "Americans do not use much more care than others: they mostly pay <strong>more for each treatment</strong>. In the rest of the rich world, the state sets or negotiates the prices of procedures and drugs. In the United States hospitals, insurers and drug companies set them, one by one, and the administrative costs of this fragmented system add to the bill. The result is a record: the country spends almost <strong>twice as much</strong> per head as the average of comparable rich countries."]),
    (("Le prix d'un soin n'est affiché nulle part", "The price of care is posted nowhere"),
     ["En 2013, le journaliste Steven Brill raconte dans <i>Time</i> l'histoire d'un malade de 42 ans, atteint d'un cancer des ganglions : l'hôpital texan où il se fait soigner lui réclame près de 84 000 dollars d'avance. Dans cette enquête, « Bitter Pill », il montre que les hôpitaux facturent d'après une liste interne, le <strong>chargemaster</strong>, dont les prix n'ont presque aucun rapport avec le coût réel. Ce sont surtout les patients sans assurance acceptée qui paient ces prix gonflés.",
      "In 2013 the journalist Steven Brill tells in <i>Time</i> the story of a 42-year-old patient with lymph-node cancer: the Texas hospital where he is treated demands nearly $84,000 upfront. In this investigation, “Bitter Pill”, he shows that hospitals bill from an internal list, the <strong>chargemaster</strong>, whose prices bear almost no relation to real cost. It is mostly patients without accepted insurance who pay these inflated prices."]),
    (("Même assuré, on peut recevoir une facture imprévue", "Even insured, you can get an unexpected bill"),
     ["Même assuré, on peut recevoir une note imprévue. Aux urgences, on ne choisit ni l'hôpital ni le médecin ; si celui qui opère n'est pas dans le réseau de l'assureur, il envoie <strong>le reste de la facture</strong> au patient. Le Congrès met fin à cette pratique avec la loi « No Surprises », votée en décembre 2020 et en vigueur depuis le 1er janvier 2022. Elle supprime la mauvaise surprise, mais pas le prix lui-même : <strong>ce que facture le système</strong>, personne ne l'a ramené à la moyenne des pays riches.",
      "Even insured, you can get an unexpected bill. In an emergency room you choose neither the hospital nor the doctor; if the surgeon is not in the insurer's network, they send <strong>the rest of the bill</strong> to the patient. Congress ends this practice with the “No Surprises” law, passed in December 2020 and in force since 1 January 2022. It removes the bad surprise, but not the price itself: <strong>what the system bills</strong>, nobody has brought back to the average of rich countries."]),
  ],
  side=[
    ('fig', IM + 'sante-hopital.webp', ("Les gratte-ciel du centre de Houston dans la brume, vus depuis le Texas Medical Center", "The downtown Houston skyscrapers in the haze, seen from the Texas Medical Center"),
       ("Houston (Texas), 2 juillet 2009 : au premier plan, les tours du Texas Medical Center, l'un des plus grands complexes hospitaliers du monde ; au fond, le centre-ville.", "Houston (Texas), 2 July 2009: in the foreground, the towers of the Texas Medical Center, one of the world's largest hospital complexes; behind, downtown.")),
    ('lignes', ("États-Unis et pays riches comparables, 2024", "United States and comparable rich countries, 2024"),
       [(("Dépenses par habitant, États-Unis", "Spending per person, United States"), ("14 775 $", "$14,775"), 100, '#b3282d'),
        (("Dépenses par habitant, pays riches", "Spending per person, rich countries"), ("7 860 $", "$7,860"), 53, '#14213d'),
        (("Espérance de vie, États-Unis", "Life expectancy, United States"), ("79,0 ans", "79.0 years"), 95.5, '#b3282d'),
        (("Espérance de vie, pays riches", "Life expectancy, rich countries"), ("82,7 ans", "82.7 years"), 100, '#14213d')],
       ("Peterson-KFF, 11 et 31 mars 2026", "Peterson-KFF, 11 and 31 March 2026")),
  ],
  ret=("Le coût vient des prix, pas des soins : le pays paie presque deux fois plus que les autres pays riches pour une vie plus courte.",
       "The cost comes from prices, not care: the country pays almost twice as much as other rich countries for a shorter life."),
),
dict(
  t=("Le prix des médicaments est un combat des deux partis", "Drug prices are a fight of both parties"),
  subs=[
    (("Un laboratoire fixe seul son prix, et le malade ne peut peser", "A drug company sets its own price, and the patient cannot weigh in"),
     ["Dans le système américain, le laboratoire fixe son prix, et le malade n'a aucun moyen de peser. En septembre 2015, un jeune patron de laboratoire, <strong>Martin Shkreli</strong>, rachète les droits d'un vieux médicament contre une infection parasitaire grave, le Daraprim, et fait passer le prix du comprimé de 13,50 à 750 dollars. Rien dans la loi ne l'en empêche. Les médecins protestent, une baisse est annoncée, mais le prix reste à 750 dollars en 2018 : <strong>le scandale n'a rien changé</strong>.",
      "In the American system the drug company sets its price, and the patient has no way to weigh in. In September 2015 a young company boss, <strong>Martin Shkreli</strong>, buys the rights to an old drug for a serious parasitic infection, Daraprim, and raises the price per tablet from $13.50 to $750. Nothing in the law stops him. Doctors protest, a cut is announced, but the price is still $750 in 2018: <strong>the scandal changed nothing</strong>."]),
    (("L'État, premier acheteur, ne pouvait pas négocier", "The state, the biggest buyer, could not negotiate"),
     ["L'État lui-même était longtemps impuissant. Quand le Congrès fait payer les médicaments des retraités par Medicare avec la loi du 8 décembre 2003, entrée en vigueur en 2006, il lui interdit de <strong>négocier les prix</strong> : Medicare achète des millions d'ordonnances sans pouvoir discuter. Pendant près de vingt ans, <strong>le plus gros client du pays</strong> paie le tarif demandé.",
      "The state itself was long powerless. When Congress has Medicare pay for retirees' drugs with the law of 8 December 2003, in force in 2006, it forbids it to <strong>negotiate prices</strong>: Medicare buys millions of prescriptions without being able to discuss them. For nearly twenty years, <strong>the country's biggest customer</strong> pays the asking price."]),
    (("Biden puis Trump : chaque camp se dit plus dur avec les laboratoires", "Biden then Trump: each camp claims to be tougher on drug makers"),
     ["<strong>Joe Biden</strong> change cela avec la loi du 16 août 2022 : Medicare peut négocier le prix de dix premiers médicaments. Les prix négociés sont annoncés en août 2024 et s'appliquent depuis le 1er janvier 2026 ; quinze médicaments s'y ajoutent en 2027. Le 30 septembre 2025, <strong>Donald Trump</strong> conclut avec Pfizer un accord qui aligne son prix, pour Medicaid, sur celui des pays les plus favorisés. Chaque camp peut ainsi se dire plus dur avec les laboratoires.",
      "<strong>Joe Biden</strong> changes this with the law of 16 August 2022: Medicare can negotiate the price of its first ten drugs. The negotiated prices are announced in August 2024 and apply since 1 January 2026; fifteen more drugs are added in 2027. On 30 September 2025, <strong>Donald Trump</strong> strikes a deal with Pfizer that aligns its price, for Medicaid, with that of the most favoured nations. Each camp can thus claim to be tougher on drug makers."]),
  ],
  side=[
    ('lignes', ("Le prix de l'Eliquis sur 30 jours, avant et après négociation", "The price of Eliquis over 30 days, before and after negotiation"),
       [(("Avant", "Before"), ("521 $", "$521"), 100, '#b3282d'),
        (("Prix négocié par Medicare", "Price negotiated by Medicare"), ("231 $", "$231"), 44, '#14213d')],
       ("CMS, 15 août 2024 (en vigueur le 1er janvier 2026)", "CMS, 15 August 2024 (in force 1 January 2026)")),
    ('fig', IM + 'sante-ira.webp', ("Joe Biden et cinq élus du Congrès posent souriants dans un salon de la Maison-Blanche", "Joe Biden and five members of Congress pose smiling in a White House parlour"),
       ("Washington, 16 août 2022 : à la Maison-Blanche, Joe Biden pose avec des élus démocrates du Congrès, le jour où il signe la loi qui permet à Medicare de négocier.", "Washington, 16 August 2022: at the White House, Joe Biden poses with Democratic lawmakers, the day he signs the law that lets Medicare negotiate.")),
    ('pers', IM + 'front-portrait-biden.webp', ("Portrait de Joe Biden", "Portrait of Joe Biden"),
       ("<b>Joe Biden</b>, président de 2021 à 2025", "<b>Joe Biden</b>, president from 2021 to 2025")),
  ],
  ret=("Pendant vingt ans, le plus gros acheteur n'a pas pu négocier ; depuis 2022, Medicare négocie, et chaque camp se dit le plus dur avec les laboratoires.",
       "For twenty years the biggest buyer could not negotiate; since 2022 Medicare does, and each camp claims to be the toughest on drug makers."),
),
dict(
  t=("Une assurance publique pour tous : un débat sans issue", "Public insurance for all: a debate without an outcome"),
  subs=[
    (("L'idée d'une assurance nationale gagne du terrain", "The idea of national insurance gains ground"),
     ["Malgré ces échecs, l'idée d'un <strong>plan national</strong> d'assurance, le « Medicare for All » de la gauche démocrate, reste portée par une partie de l'opinion. Un sondage de la fondation KFF de septembre 2026 trouve que les deux tiers des adultes y sont favorables, la part la plus élevée depuis que KFF pose la question.",
      "Despite these failures, the idea of a <strong>national plan</strong> of insurance, the “Medicare for All” of the Democratic left, remains carried by part of public opinion. A September 2026 poll by the KFF foundation finds that two thirds of adults favour it, the highest share since KFF began asking."]),
    (("Mais le soutien dépend de la façon dont on pose la question", "But support depends on how the question is asked"),
     ["Les adversaires répondent que cette réforme coûterait cher et supprimerait les contrats privés. Les enquêtes le confirment : le soutien tombe à environ <strong>60 %</strong> quand la question parle d'un payeur unique, et à environ <strong>52 %</strong> quand on précise que les assurances privées disparaîtraient. Le pays est ainsi <strong>d'accord sur le but</strong>, sans l'être sur le prix : chacun veut des soins pour tous, mais pas forcément changer de contrat.",
      "Opponents answer that this reform would be costly and would abolish private plans. Surveys confirm it: support falls to about <strong>60%</strong> when the question speaks of a single payer, and to about <strong>52%</strong> when it spells out that private insurance would disappear. The country is thus <strong>agreed on the goal</strong>, but not on the price: everyone wants care for all, but not necessarily a change of plan."]),
    (("La bataille se joue sur les aides de l'Obamacare", "The battle is fought over Obamacare aid"),
     ["En attendant, la bataille porte sur les aides de l'Obamacare, qui réduisent le prix des contrats vendus sur les places de marché. Environ <strong>20 millions</strong> d'assurés ont perdu les aides renforcées à la fin de 2025 ; les démocrates, qui contrôleront la Chambre en 2027, veulent les rétablir, et Donald Trump avait plutôt proposé de verser l'argent directement aux assurés. <strong>La réforme de la santé</strong> reste le terrain où se jouent les élections américaines.",
      "Meanwhile the battle is over Obamacare subsidies, which lower the price of plans sold on the marketplaces. About <strong>20 million</strong> insured people lost the enhanced aid at the end of 2025; Democrats, who will control the House in 2027, want to restore it, and Donald Trump had instead proposed sending the money directly to enrollees. <strong>Health reform</strong> remains the ground on which American elections are fought."]),
  ],
  side=[
    ('lignes', ("Favorables à un plan national d'assurance", "In favour of a national health plan"),
       [(("2020", "2020"), ("53 %", "53%"), 53, '#9db4de'),
        (("Septembre 2026", "September 2026"), ("66 %", "66%"), 66, '#b3282d'),
        (("Si l'on précise « un payeur unique »", "If “a single payer” is specified"), ("60 %", "60%"), 60, '#14213d'),
        (("Si l'on dit que les assurances privées disparaîtraient", "If told private plans would disappear"), ("52 %", "52%"), 52, '#14213d')],
       ("KFF, septembre 2026", "KFF, September 2026")),
    ('texte', ("Garder son contrat ?", "Keeping your plan?"),
       [("Parmi les personnes assurées par le privé, environ 57 % pensent qu'elles pourraient probablement garder leur couverture avec un plan national.", "Among people with private insurance, about 57% think they would probably be able to keep their coverage under a national plan.")],
       ("KFF, septembre 2026, d'après KTVU", "KFF, September 2026, via KTVU")),
  ],
  ret=("Les deux tiers des Américains veulent un plan national, mais le soutien s'effrite dès qu'on parle d'impôts et de la fin des contrats privés.",
       "Two thirds of Americans want a national plan, but support erodes as soon as taxes and the end of private plans are mentioned."),
),
]

MOTS = [('health insurance', "l'assurance santé"), ('employer-sponsored coverage', "l'assurance fournie par l'employeur"), ('the uninsured', 'les non-assurés'), ('a deductible', 'une franchise'),
        ('a pre-existing condition', 'une maladie préexistante'), ('universal coverage', 'la couverture universelle'), ('socialized medicine', 'la médecine étatisée'),
        ('a single-payer system', 'un système à payeur unique'), ('the individual mandate', "l'obligation de s'assurer"), ('prescription drugs', 'les médicaments sur ordonnance')]

ARTICLE = dict(href='../../../../actualites/en/articles/us-rougeole-cdc-5182-cas-2026.html', img=A + 'us-rougeole-cdc-5182-cas-2026.webp',
  alt=("Une affiche du département de la Santé de Pennsylvanie annonçant une séance de vaccination contre la rougeole", "A Pennsylvania Department of Health poster announcing a measles vaccination session"),
  meta=("États-Unis · novembre 2026", "United States · November 2026"),
  titre=("États-Unis : les CDC recensent 5 182 cas de rougeole en 2026, le plus haut niveau depuis 1991", "United States: CDC counts 5,182 measles cases in 2026, the highest level since 1991"),
  resume=("En 2026, la rougeole atteint son plus haut niveau depuis 1991 : <strong>5 182 cas</strong> début novembre, et le pays risque de perdre son statut de pays où elle est <strong>éliminée</strong>.",
          "In 2026, measles reaches its highest level since 1991: <strong>5,182 cases</strong> in early November, and the country may lose its status as a place where the disease is <strong>eliminated</strong>."))

SOURCES = [
  (("30 nov. 2026", "30 Nov. 2026"), 'CNBC', '#e6eef9', '#1f4e96',
   ("Environ <strong>20 millions</strong> d'assurés ont perdu les aides renforcées de l'Obamacare : les démocrates veulent les rétablir en 2027.",
    "About <strong>20 million</strong> enrollees have lost the enhanced Obamacare subsidies: Democrats want to restore them in 2027."),
   'https://www.cnbc.com/2026/11/30/obamacare-aca-subsidies-democrats-trump-republicans-2027.html', ("CNBC : Obamacare subsidies could return in 2027", "CNBC: Obamacare subsidies could return in 2027")),
  (("15 sept. 2026", "15 Sept. 2026"), 'Census', '#e7f0ea', '#1f6b4a',
   ("En 2025, la part des Américains <strong>sans assurance</strong> ne recule plus : elle reste au même niveau qu'en 2024.",
    "In 2025 the share of Americans <strong>without insurance</strong> no longer falls: it stays at the same level as in 2024."),
   'https://www.census.gov/library/publications/2026/demo/p60-291.html', ("Census : Health Insurance Coverage in the U.S., 2025", "Census: Health Insurance Coverage in the U.S., 2025")),
  (("31 mars 2026", "31 Mar. 2026"), 'KFF', '#e0f2f1', '#0f766e',
   ("L'écart d'<strong>espérance de vie</strong> avec les pays riches se réduit un peu, avec moins de morts par <strong>overdose</strong> et du Covid.",
    "The <strong>life expectancy</strong> gap with rich countries narrows a little, with fewer deaths from <strong>overdose</strong> and Covid."),
   'https://www.healthsystemtracker.org/chart-collection/u-s-life-expectancy-compare-countries/', ("KFF : How does U.S. life expectancy compare?", "KFF: How does U.S. life expectancy compare?")),
]
