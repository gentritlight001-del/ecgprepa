/* Thème 0 d'anglais, 31 décembre 2026 (voir CLAUDE.md, « Thème du jour »).
   Phrases prises par Claude dans franceinfo, « Donald Trump impose 15% de droits de douane sur le cuivre à partir du 1er janvier »
   (31 décembre 2026), mot pour mot ; phrase 3 raccourcie à la fin (« dans la déclaration publiée mercredi par la Maison Blanche »).
   ((…)) = mot d'une carte du paquet ; [[…]] = mot difficile (aides, dans l'ordre). */
window.ECG_THEMES_DONNEES = window.ECG_THEMES_DONNEES || {};
window.ECG_THEMES_DONNEES["anglais/2026-12-31"] = {
  "langue": "anglais",
  "date": "2026-12-31",
  "titre": "Trump impose des droits de douane de 15 % sur le cuivre",
  "source": {
    "media": "franceinfo",
    "titre": "Donald Trump impose 15% de droits de douane sur le cuivre à partir du 1er janvier",
    "date": "31 décembre 2026",
    "url": "https://www.franceinfo.fr/monde/usa/droits-de-douane/donald-trump-impose-15-de-droits-de-douane-sur-le-cuivre-a-partir-du-1er-janvier_8351381.html"
  },
  "difficulte": {
    "note": 3
  },
  "image": {
    "src": "actualites/en/images/us-trump-droits-douane-inde-25-2026.webp",
    "alt": "Donald Trump, les deux mains levées, derrière le pupitre présidentiel, devant la Maison-Blanche",
    "legende": "Donald Trump devant la Maison-Blanche, image d'illustration.",
    "credit": "Médiapart"
  },
  "phrases": [
    {
      "fr": "Le président des Etats-Unis a imposé, mercredi 30 décembre, des [[droits de douane]] de 15% sur les importations de cuivre [[raffiné]] à compter du 1er janvier, faisant [[flamber]] les cours du métal.",
      "cartes": [],
      "aides": [
        {
          "fr": "un droit de douane",
          "en": "a tariff, a customs duty"
        },
        {
          "fr": "raffiné",
          "en": "refined"
        },
        {
          "fr": "flamber (un prix)",
          "en": "to soar, to surge"
        }
      ],
      "proposition": "On Wednesday, December 30, the US president imposed 15% tariffs on imports of refined copper from January 1, sending the metal's price soaring.",
      "autres": [
        "The president of the United States imposed customs duties of 15% on refined copper imports on Wednesday 30 December, effective January 1, causing the price of the metal to surge."
      ],
      "tests": [
        "On Wednesday 30 December, the American president introduced a 15% tariff on refined copper imports starting on 1 January, pushing up the metal's price sharply.",
        "The US president on Wednesday, December 30, slapped 15% duties on imported refined copper as of January 1st, making metal prices skyrocket.",
        "Wednesday, December 30th, the President of the United States announced 15 percent import duties on imports of refined copper from the 1st of January, which sent copper prices soaring.",
        "The American president imposed, on Wednesday, December 30, tariffs of 15% on imports of refined copper beginning January 1, causing a surge in the price of the metal."
      ],
      "morceaux": [
        {
          "fr": "Le président des Etats-Unis a imposé",
          "en": "the US president imposed",
          "pts": 1,
          "pourquoi": "Une date précise (mercredi 30 décembre) : le prétérit s'impose, imposed. Devant un nom, US s'emploie comme adjectif : the US president, ou the president of the United States, avec the devant le nom du pays.",
          "ok": [
            "(the )?((us|u s|american)|united states) president( donald trump| trump)?( [a-z0-9]+){0,5} (imposed|introduced|slapped|announced|levied|placed|put|set|decreed)",
            "(the )?president of the (united states|us|u s|usa)( of america)?( donald trump)?( [a-z0-9]+){0,5} (imposed|introduced|slapped|announced|levied|placed|put|set|decreed)"
          ],
          "fautes": [
            {
              "re": [
                "(has|have) (imposed|introduced|announced|levied|slapped)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "has imposed",
              "juste": "imposed",
              "pourquoi": "La phrase donne la date (mercredi 30 décembre) : l'action est située dans un passé terminé, donc au prétérit. Has imposed relierait la décision au présent, sans dire quand elle a été prise.",
              "regle": "Date précise : <b>prétérit</b>, jamais present perfect.",
              "ex": "The president signed the order on Monday.",
              "exfr": "Le président a signé le décret lundi.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present Perfect vs Prétérit"
              },
              "carte": {
                "fr": "il a imposé (date précise)",
                "en": "he imposed"
              },
              "test": "On Wednesday, December 30, the US president has imposed 15% tariffs on imports of refined copper from January 1, sending the metal's price soaring."
            },
            {
              "re": [
                "president of (united states|us|usa)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "president of United States",
              "juste": "president of the United States",
              "pourquoi": "Les noms de pays au pluriel prennent toujours the : the United States, the Netherlands, the Philippines. Sans article, la phrase est fausse.",
              "regle": "<b>the</b> United States (nom de pays au pluriel).",
              "ex": "The United States imports copper from Chile.",
              "exfr": "Les États-Unis importent du cuivre du Chili.",
              "lecon": {
                "n": 4,
                "ancre": "the",
                "titre": "L'article défini the"
              },
              "carte": {
                "fr": "les États-Unis",
                "en": "the United States"
              },
              "test": "On Wednesday, December 30, the president of United States imposed 15% tariffs on imports of refined copper from January 1, sending the metal's price soaring."
            }
          ]
        },
        {
          "fr": "mercredi 30 décembre",
          "en": "On Wednesday, December 30",
          "pts": 0.5,
          "pourquoi": "Un jour ou une date se présente avec on, et les jours et les mois prennent une majuscule : on Wednesday, December 30 (américain) ou on Wednesday 30 December (britannique).",
          "ok": [
            "(on )?wednesday (the )?(december (the )?30(th)?|30(th)? (of )?december)"
          ],
          "fautes": [
            {
              "re": [
                "(the|in|at) wednesday"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "the Wednesday",
              "juste": "on Wednesday",
              "pourquoi": "Le français dit « le mercredi », l'anglais on Wednesday. The Wednesday désignerait un mercredi particulier déjà cité, et in ou at ne vont jamais avec un jour.",
              "regle": "Jour ou date : <b>on</b> Wednesday, <b>on</b> December 30.",
              "ex": "The tariffs were announced on Tuesday.",
              "exfr": "Les droits de douane ont été annoncés mardi.",
              "lecon": {
                "n": 9,
                "ancre": "temps-detail",
                "titre": "In, on, at dans le temps"
              },
              "carte": {
                "fr": "mercredi (dernier)",
                "en": "on Wednesday"
              },
              "test": "The Wednesday, December 30, the US president imposed 15% tariffs on imports of refined copper from January 1, sending the metal's price soaring."
            }
          ]
        },
        {
          "fr": "des droits de douane de 15% sur les importations de cuivre raffiné",
          "en": "15% tariffs on imports of refined copper",
          "pts": 1,
          "pourquoi": "Droits de douane : tariffs ou customs duties. Le pourcentage se place devant le nom (15% tariffs) ou derrière avec of (tariffs of 15%). L'adjectif reste devant le nom : refined copper.",
          "ok": [
            "15 percent (tariffs|tariff|customs duties|customs duty|duties|duty|import duties|import tariffs|import duty) on (all )?(refined copper imports|(the )?imports of refined copper|imported refined copper)",
            "(tariffs|tariff|customs duties|customs duty|duties|duty|import duties|import tariffs|import duty) of 15 percent on (all )?(refined copper imports|(the )?imports of refined copper|imported refined copper)",
            "(tariffs|tariff|customs duties|customs duty|duties|duty|import duties|import tariffs|import duty) on (all )?(refined copper imports|(the )?imports of refined copper|imported refined copper) of 15 percent"
          ],
          "fautes": [
            {
              "re": [
                "(customs?|douane|duty) rights?|rights? of customs?|douane\\w*"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "customs rights",
              "juste": "tariffs / customs duties",
              "pourquoi": "Un « droit » de douane est une taxe, pas un droit juridique. Rights parle de libertés (human rights) : un anglophone ne comprendrait pas. On dit tariffs, ou customs duties.",
              "regle": "Droits de douane : <b>tariffs</b>, <b>customs duties</b>.",
              "ex": "The EU raised its tariffs on steel.",
              "exfr": "L'UE a relevé ses droits de douane sur l'acier.",
              "carte": {
                "fr": "les droits de douane",
                "en": "tariffs, customs duties"
              },
              "test": "On Wednesday, December 30, the US president imposed 15% customs rights on imports of refined copper from January 1, sending the metal's price soaring."
            },
            {
              "re": [
                "copper refined"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "copper refined",
              "juste": "refined copper",
              "pourquoi": "L'adjectif épithète se place devant le nom en anglais, même s'il vient d'un participe : refined copper, imported goods. Copper refined commencerait une autre construction (« du cuivre raffiné par… »).",
              "regle": "Adjectif <b>devant</b> le nom : refined copper.",
              "ex": "China buys refined copper abroad.",
              "exfr": "La Chine achète du cuivre raffiné à l'étranger.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "le cuivre raffiné",
                "en": "refined copper"
              },
              "test": "On Wednesday, December 30, the US president imposed 15% tariffs on imports of copper refined from January 1, sending the metal's price soaring."
            }
          ]
        },
        {
          "fr": "à compter du 1er janvier",
          "en": "from January 1",
          "pts": 0.5,
          "pourquoi": "À compter du : from, as of, starting ou effective. L'effet commence plus tard, donc jamais since, qui part toujours d'un moment passé.",
          "ok": [
            "((and )?(from|starting|starting from|starting on|beginning|beginning on|beginning from|effective|effective from|effective on|effective as of|as of|as from|with effect from|on|taking effect on|taking effect from|to take effect on|that (will )?take effect on|which (will )?take effect on|applicable from)) (january (the )?(1|1st|first)|(the )?(1|1st|first) (of )?january|new year's day)"
          ],
          "fautes": [
            {
              "re": [
                "since (the )?((january (the )?(1|1st|first)|(the )?(1|1st|first) (of )?january|new year's day))"
              ],
              "type": "contresens",
              "pts": 0.5,
              "faux": "since January 1",
              "juste": "from January 1",
              "pourquoi": "Since marque un point de départ passé, avec une action qui dure encore. Ici la mesure est annoncée le 30 décembre pour une date à venir : from January 1, ou as of January 1.",
              "regle": "Point de départ à venir : <b>from</b>, <b>as of</b>.",
              "ex": "The new rules apply from March 1.",
              "exfr": "Les nouvelles règles s'appliquent à compter du 1er mars.",
              "carte": {
                "fr": "à compter du 1er janvier",
                "en": "from January 1, as of January 1"
              },
              "test": "On Wednesday, December 30, the US president imposed 15% tariffs on imports of refined copper since January 1, sending the metal's price soaring."
            }
          ]
        },
        {
          "fr": "faisant flamber les cours du métal",
          "en": "sending the metal's price soaring",
          "pts": 1,
          "pourquoi": "Le cours d'une matière première est son prix : price. « Faire flamber » : send + complément + soaring, ou cause + complément + to surge, ou make + complément + base verbale.",
          "ok": [
            "(sending|pushing|driving|causing|making|prompting|which (has |have )?(sent|caused|made|pushed|drove|driven)|leading) ((the )?metal's (price|prices)|(the )?(price|prices) (of|for) (the )?metal|(the )?metal (prices|price)|(the )?copper (prices|price)|(the )?(price|prices) of copper|its price|copper's price) (soaring|surging|skyrocketing|rocketing|sharply higher|to (soar|surge|skyrocket|rocket|rise sharply|jump)|(soar|surge|skyrocket|rocket|jump)|up sharply|up|through the roof)",
            "(pushing|driving|sending) up ((the )?metal's (price|prices)|(the )?(price|prices) (of|for) (the )?metal|(the )?metal (prices|price)|(the )?copper (prices|price)|(the )?(price|prices) of copper|its price|copper's price)( sharply)?",
            "(causing|triggering|prompting|leading to|sparking|which (caused|triggered|led to|sparked)) (a |an )?((sharp|big|huge) )?(surge|spike|jump|rise|increase|soaring|explosion) in ((the )?metal's (price|prices)|(the )?(price|prices) (of|for) (the )?metal|(the )?metal (prices|price)|(the )?copper (prices|price)|(the )?(price|prices) of copper|its price|copper's price)"
          ],
          "fautes": [
            {
              "re": [
                "(burn\\w*|flam\\w+|blaz\\w+|flame)"
              ],
              "type": "contresens",
              "pts": 0.5,
              "faux": "making the price burn",
              "juste": "sending the price soaring",
              "pourquoi": "« Flamber » est une image : les prix montent très vite. Burn ou flame parlent d'un vrai feu ; l'anglais prend l'image de l'envol : to soar, to skyrocket.",
              "regle": "Un prix qui flambe : <b>to soar</b>, <b>to surge</b>, to skyrocket.",
              "ex": "Gas prices soared in winter.",
              "exfr": "Les prix du gaz ont flambé en hiver.",
              "carte": {
                "fr": "flamber (un prix)",
                "en": "to soar, to surge"
              },
              "test": "On Wednesday, December 30, the US president imposed 15% tariffs on imports of refined copper from January 1, making the metal's price burn."
            },
            {
              "re": [
                "(metal's|the metal|metal|copper) (courses?|courts?)|(courses?|courts?) of (the )?(metal|copper)"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "the metal's course",
              "juste": "the metal's price",
              "pourquoi": "Le « cours » d'une matière première est son prix sur le marché : price. Course désigne un enseignement ou une trajectoire, court un tribunal.",
              "regle": "Le cours d'une matière première : its <b>price</b>.",
              "ex": "The price of gold hit a record.",
              "exfr": "Le cours de l'or a battu un record.",
              "carte": {
                "fr": "le cours (du cuivre)",
                "en": "the price (of copper)"
              },
              "test": "On Wednesday, December 30, the US president imposed 15% tariffs on imports of refined copper from January 1, sending the metal's course soaring."
            }
          ]
        }
      ]
    },
    {
      "fr": "Ces droits de douane doubleront ensuite pour [[atteindre]] 30% en 2028.",
      "cartes": [],
      "aides": [
        {
          "fr": "atteindre (un chiffre)",
          "en": "to reach, to hit"
        }
      ],
      "proposition": "These tariffs will then double to reach 30% in 2028.",
      "autres": [
        "These customs duties will later double, reaching 30% in 2028."
      ],
      "tests": [
        "Those duties will subsequently be doubled to 30% in 2028.",
        "Afterwards, these tariffs will double to hit 30 percent by 2028.",
        "These import duties are then set to double and reach 30% in 2028.",
        "The tariffs will then double to 30% in 2028."
      ],
      "morceaux": [
        {
          "fr": "Ces droits de douane",
          "en": "These tariffs",
          "pts": 0.75,
          "pourquoi": "« Ces » devant un pluriel proche : these. Tariffs ou customs duties, comme dans la phrase précédente.",
          "ok": [
            "(these|those|the) (customs duties|import duties|tariffs|duties|import tariffs|levies)"
          ],
          "fautes": [
            {
              "re": [
                "this (customs duties|import duties|tariffs|duties|import tariffs|levies)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "this tariffs",
              "juste": "these tariffs",
              "pourquoi": "This est un singulier. Devant un nom au pluriel, il devient these : this tariff, these tariffs.",
              "regle": "this + singulier, <b>these + pluriel</b>.",
              "ex": "These measures will be costly.",
              "exfr": "Ces mesures coûteront cher.",
              "carte": {
                "fr": "ces droits de douane",
                "en": "these tariffs"
              },
              "test": "This tariffs will then double to reach 30% in 2028."
            },
            {
              "re": [
                "(customs?|douane|duty) rights?|rights? of customs?|douane\\w*"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "customs rights",
              "juste": "tariffs",
              "pourquoi": "Un droit de douane est une taxe : tariff ou customs duty. Rights désigne des droits au sens de libertés (civil rights).",
              "regle": "Droits de douane : <b>tariffs</b>.",
              "ex": "Tariffs make imports more expensive.",
              "exfr": "Les droits de douane rendent les importations plus chères.",
              "carte": {
                "fr": "les droits de douane",
                "en": "tariffs, customs duties"
              },
              "test": "These customs rights will then double to reach 30% in 2028."
            }
          ]
        },
        {
          "fr": "doubleront ensuite",
          "en": "will then double",
          "pts": 1.5,
          "pourquoi": "Futur français : will + base verbale. L'adverbe then se glisse entre will et le verbe (will then double), ou se place en tête de phrase.",
          "ok": [
            "will (then|later|subsequently|afterwards) (double|be doubled)",
            "will (double|be doubled) (then|later|afterwards|subsequently|after that)",
            "(then|later|afterwards|subsequently|after that|next) (these|those|the) (customs duties|import duties|tariffs|duties|import tariffs|levies) will (double|be doubled)",
            "(are|is) (then |later |subsequently )(set|due|scheduled|expected|going) to double",
            "(are|is) (set|due|scheduled|expected|going) to (then |later |subsequently )?double (later|then|afterwards|subsequently)?"
          ],
          "fautes": [
            {
              "re": [
                "(customs duties|import duties|tariffs|duties|import tariffs|levies) (then |later |subsequently )?doubles?"
              ],
              "type": "grammaire",
              "pts": 0.75,
              "faux": "tariffs then double",
              "juste": "tariffs will then double",
              "pourquoi": "Doubleront est un futur : la hausse aura lieu en 2028. Au présent simple, on croirait à un fait habituel. Il faut will + base verbale.",
              "regle": "Futur : <b>will + base verbale</b>.",
              "ex": "Prices will rise next year.",
              "exfr": "Les prix augmenteront l'an prochain.",
              "lecon": {
                "n": 17,
                "ancre": "will",
                "titre": "Will, le futur modal"
              },
              "carte": {
                "fr": "ils doubleront",
                "en": "they will double"
              },
              "test": "These tariffs then double to reach 30% in 2028."
            },
            {
              "re": [
                "would (then |later )?double"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "would double",
              "juste": "will double",
              "pourquoi": "Would double veut dire « doubleraient » : un conditionnel, donc une chose incertaine. L'article annonce une décision prise, au futur : will double.",
              "regle": "-ront : <b>will</b> ; -raient : would.",
              "ex": "The tax will increase in June.",
              "exfr": "La taxe augmentera en juin.",
              "lecon": {
                "n": 17,
                "ancre": "emplois",
                "titre": "Les usages de will et be going to"
              },
              "carte": {
                "fr": "ils doubleront",
                "en": "they will double"
              },
              "test": "These tariffs would then double to reach 30% in 2028."
            },
            {
              "re": [
                "will (then |later )?(doubles|doubled|doubling|to double)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "will doubles",
              "juste": "will double",
              "pourquoi": "Après un modal comme will, le verbe reste à la base verbale : ni -s, ni -ed, ni to. Will double, will reach.",
              "regle": "<b>will + base verbale</b>, sans rien ajouter.",
              "ex": "The measure will cost billions.",
              "exfr": "La mesure coûtera des milliards.",
              "lecon": {
                "n": 17,
                "ancre": "will",
                "titre": "Will, le futur modal"
              },
              "carte": {
                "fr": "doubler (au futur)",
                "en": "will double"
              },
              "test": "These tariffs will then doubles to reach 30% in 2028."
            }
          ]
        },
        {
          "fr": "pour atteindre 30%",
          "en": "to reach 30%",
          "pts": 1,
          "pourquoi": "Pour + infinitif : to + base verbale, sans for. Reach se construit sans préposition (reach 30%), contrairement à « arriver à ».",
          "ok": [
            "(to|and|so as to|in order to|and will|to finally) (reach|hit) 30 percent",
            "(reaching|hitting) 30 percent",
            "to 30 percent",
            "to stand at 30 percent"
          ],
          "fautes": [
            {
              "re": [
                "for (to )?(reach|reaching|hit|hitting|attain|attaining|arrive)"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "for reach",
              "juste": "to reach",
              "pourquoi": "Pour + infinitif se traduit par to + base verbale. For se met devant un nom ou un gérondif (for the industry), jamais pour dire un but ou un résultat avec un verbe.",
              "regle": "Pour + infinitif : <b>to</b> + base verbale.",
              "ex": "They stocked copper to avoid the tax.",
              "exfr": "Ils ont stocké du cuivre pour éviter la taxe.",
              "carte": {
                "fr": "pour atteindre",
                "en": "to reach"
              },
              "test": "These tariffs will then double for reach 30% in 2028."
            },
            {
              "re": [
                "(reach|reaching) (to|at|the|until) 30"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "reach at 30%",
              "juste": "reach 30%",
              "pourquoi": "Reach est transitif direct : reach a level, reach 30%. Pas de préposition ni d'article devant le pourcentage.",
              "regle": "<b>reach + complément</b>, sans préposition.",
              "ex": "Inflation reached 4%.",
              "exfr": "L'inflation a atteint 4 %.",
              "carte": {
                "fr": "atteindre 30 %",
                "en": "to reach 30%"
              },
              "test": "These tariffs will then double to reach at 30% in 2028."
            }
          ]
        },
        {
          "fr": "en 2028",
          "en": "in 2028",
          "pts": 0.75,
          "pourquoi": "Une année se présente avec in : in 2028.",
          "ok": [
            "(in|by) (the year )?2028"
          ],
          "fautes": [
            {
              "re": [
                "(on|at|into|the) 2028"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "on 2028",
              "juste": "in 2028",
              "pourquoi": "In pour les périodes (année, mois, siècle), on pour un jour, at pour une heure : in 2028, on January 1, at noon.",
              "regle": "Année : <b>in</b> 2028.",
              "ex": "The plant will open in 2030.",
              "exfr": "L'usine ouvrira en 2030.",
              "lecon": {
                "n": 9,
                "ancre": "temps-detail",
                "titre": "In, on, at dans le temps"
              },
              "carte": {
                "fr": "en 2028",
                "en": "in 2028"
              },
              "test": "These tariffs will then double to reach 30% on 2028."
            }
          ]
        }
      ]
    },
    {
      "fr": "Cette mesure [[vise à]] aider la production américaine de cuivre raffiné et à « réduire la [[dépendance]] aux importations, qui ont augmenté au cours de l'année [[écoulée]] », a affirmé Donald Trump.",
      "cartes": [],
      "aides": [
        {
          "fr": "viser à",
          "en": "to aim to, to be intended to"
        },
        {
          "fr": "la dépendance à",
          "en": "dependence on, reliance on"
        },
        {
          "fr": "l'année écoulée",
          "en": "the past year"
        }
      ],
      "proposition": "This measure aims to help American production of refined copper and to “reduce dependence on imports, which have increased over the past year,” Donald Trump said.",
      "autres": [
        "The measure is intended to support US refined copper production and “cut reliance on imports, which have risen during the past year,” said Donald Trump."
      ],
      "tests": [
        "This move is aimed at helping American refined copper production and at “reducing dependency on imports, which have grown in the last year,” Donald Trump stated.",
        "This measure seeks to boost the American production of refined copper and to “lower the country's dependence on imports, which increased over the last 12 months,” Trump declared.",
        "According to Donald Trump, this measure is designed to help the US production of refined copper and “decrease the reliance on imports, which have gone up over the course of the past year.”",
        "Donald Trump claimed that this measure aims at supporting US refined copper production and “reducing the dependence on imports that have increased this past year”."
      ],
      "morceaux": [
        {
          "fr": "Cette mesure vise à",
          "en": "This measure aims to",
          "pts": 0.75,
          "pourquoi": "Viser à : to aim to + base verbale, ou to be aimed at + -ing. Troisième personne du singulier : aims, avec -s.",
          "ok": [
            "(this|the) (measure|move|step|decision|policy) (aims to|seeks to|is (intended|designed|meant) to|is aimed at|aims at|is supposed to)"
          ],
          "fautes": [
            {
              "re": [
                "(measure|move|step|decision|policy) (aim|seek) (to|at)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "this measure aim to",
              "juste": "this measure aims to",
              "pourquoi": "Le sujet est une seule mesure : troisième personne du singulier, donc aims. L'oubli du -s est la faute la plus pénalisée au concours.",
              "regle": "he / she / it + verbe + <b>-s</b>.",
              "ex": "This law aims to protect workers.",
              "exfr": "Cette loi vise à protéger les travailleurs.",
              "carte": {
                "fr": "viser à",
                "en": "to aim to"
              },
              "test": "This measure aim to help American production of refined copper and to “reduce dependence on imports, which have increased over the past year,” Donald Trump said."
            },
            {
              "re": [
                "(vis\\w+|sights?|targets?) (to|at)"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "targets to",
              "juste": "aims to",
              "pourquoi": "To target se construit avec un nom (target imports), pas avec un infinitif, et « vise » est un nom rare qui veut dire étau. Viser à faire : aim to do.",
              "regle": "Viser à + infinitif : <b>aim to</b>.",
              "ex": "The reform aims to create jobs.",
              "exfr": "La réforme vise à créer des emplois.",
              "carte": {
                "fr": "viser à",
                "en": "to aim to"
              },
              "test": "This measure targets to help American production of refined copper and to “reduce dependence on imports, which have increased over the past year,” Donald Trump said."
            }
          ]
        },
        {
          "fr": "aider la production américaine de cuivre raffiné",
          "en": "help American production of refined copper",
          "pts": 1,
          "pourquoi": "Help est direct : help something, sans to ni at. American production of refined copper, ou plus dense : US refined copper production.",
          "ok": [
            "(help|support|boost|aid|assist|bolster|helping|supporting|boosting|aiding|assisting|bolstering|encourage|encouraging|strengthen|strengthening) (the )?((us|u s|american)|domestic|united states) (production|output) of refined copper",
            "(help|support|boost|aid|assist|bolster|helping|supporting|boosting|aiding|assisting|bolstering|encourage|encouraging|strengthen|strengthening) (the )?((us|u s|american)|domestic|united states) refined copper (production|output|industry|producers)",
            "(help|support|boost|aid|helping|supporting|boosting|aiding) (the )?(production|output) of (refined copper in the united states|american refined copper|us refined copper)"
          ],
          "fautes": [
            {
              "re": [
                "(help|helping) (to|at|for) (the )?(american|us|production)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "help to the production",
              "juste": "help the production",
              "pourquoi": "To help prend un complément direct : help the industry. Avec to, on attend un verbe (help to produce).",
              "regle": "<b>help + nom</b>, sans préposition.",
              "ex": "The plan helps American farmers.",
              "exfr": "Le plan aide les agriculteurs américains.",
              "carte": {
                "fr": "aider (quelqu'un)",
                "en": "to help (somebody)"
              },
              "test": "This measure aims to help to the American production of refined copper and to “reduce dependence on imports, which have increased over the past year,” Donald Trump said."
            },
            {
              "re": [
                "copper refined"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "copper refined",
              "juste": "refined copper",
              "pourquoi": "L'adjectif se place devant le nom : refined copper. L'ordre du français ne passe pas en anglais.",
              "regle": "Adjectif <b>devant</b> le nom.",
              "ex": "Refined copper is used in cables.",
              "exfr": "Le cuivre raffiné sert à faire des câbles.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "le cuivre raffiné",
                "en": "refined copper"
              },
              "test": "This measure aims to help American production of copper refined and to “reduce dependence on imports, which have increased over the past year,” Donald Trump said."
            }
          ]
        },
        {
          "fr": "réduire la dépendance aux importations",
          "en": "reduce dependence on imports",
          "pts": 1,
          "pourquoi": "La dépendance à : dependence on, reliance on (comme to depend on). Les importations en général : imports, sans the.",
          "ok": [
            "(reduce|reducing|cut|cutting|lower|lowering|decrease|decreasing|curb|curbing|diminish|diminishing|limit|limiting) ((its|our|the|their|american|us|the country's|the nation's|america's) )?(dependence|dependency|reliance) (on|upon) (foreign |the )?imports"
          ],
          "fautes": [
            {
              "re": [
                "(dependence|dependency|reliance) (to|of|at|from|in|for)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "dependence to imports",
              "juste": "dependence on imports",
              "pourquoi": "On dit to depend on, donc dependence on. « À » n'est pas toujours to : la préposition vient du verbe anglais.",
              "regle": "<b>dependence on</b>, reliance on, to depend on.",
              "ex": "Europe wants to end its dependence on Russian gas.",
              "exfr": "L'Europe veut mettre fin à sa dépendance au gaz russe.",
              "carte": {
                "fr": "la dépendance à",
                "en": "dependence on, reliance on"
              },
              "test": "This measure aims to help American production of refined copper and to “reduce dependence to imports, which have increased over the past year,” Donald Trump said."
            },
            {
              "re": [
                "(dependence|dependency|reliance) on (the )?importations?"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "importations",
              "juste": "imports",
              "pourquoi": "Les importations (les marchandises) se disent imports. Importation est rare et désigne l'acte d'importer.",
              "regle": "Importations / exportations : <b>imports</b> / <b>exports</b>.",
              "ex": "Imports from China fell by 10%.",
              "exfr": "Les importations de Chine ont baissé de 10 %.",
              "carte": {
                "fr": "les importations",
                "en": "imports"
              },
              "test": "This measure aims to help American production of refined copper and to “reduce dependence on importations, which have increased over the past year,” Donald Trump said."
            }
          ]
        },
        {
          "fr": "qui ont augmenté au cours de l'année écoulée",
          "en": "which have increased over the past year",
          "pts": 0.75,
          "pourquoi": "Le relatif est which (les importations). Over the past year s'étend jusqu'à maintenant : present perfect, have increased.",
          "ok": [
            "(which|that) (have |has been |have been )?(increased|risen|rose|grown|grew|gone up|went up|climbed|increasing|rising|growing) (over|during|in|throughout|within)? ?((the course of )?(the|this) (past|last|previous) (year|12 months)|the year)"
          ],
          "fautes": [
            {
              "re": [
                "(which|that|imports) (has|is) (increased|risen|grown|gone)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "which has increased",
              "juste": "which have increased",
              "pourquoi": "Which reprend imports, un pluriel : have. Le relatif prend toujours le nombre de son antécédent.",
              "regle": "Accord avec l'<b>antécédent</b> : imports, which have…",
              "ex": "Prices, which have doubled, worry buyers.",
              "exfr": "Les prix, qui ont doublé, inquiètent les acheteurs.",
              "lecon": {
                "n": 26,
                "ancre": "sujet",
                "titre": "Who, which, that"
              },
              "carte": {
                "fr": "qui ont augmenté",
                "en": "which have increased"
              },
              "test": "This measure aims to help American production of refined copper and to “reduce dependence on imports, which has increased over the past year,” Donald Trump said."
            },
            {
              "re": [
                "imports who|importations who"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "imports, who have",
              "juste": "imports, which have",
              "pourquoi": "Who est réservé aux personnes. Pour une chose, le relatif sujet est which (ou that).",
              "regle": "Personne : who ; <b>chose : which</b>.",
              "ex": "The tariffs, which start in January, cover copper.",
              "exfr": "Les droits de douane, qui débutent en janvier, visent le cuivre.",
              "lecon": {
                "n": 26,
                "ancre": "sujet",
                "titre": "Who, which, that"
              },
              "carte": {
                "fr": "qui (une chose)",
                "en": "which"
              },
              "test": "This measure aims to help American production of refined copper and to “reduce dependence on imports, who have increased over the past year,” Donald Trump said."
            },
            {
              "re": [
                "augment\\w*"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "augmented",
              "juste": "increased",
              "pourquoi": "To augment existe mais veut dire « compléter, enrichir » quelque chose (augmented reality). Pour un chiffre qui monte : increase, rise, grow.",
              "regle": "Augmenter (un chiffre) : <b>increase, rise</b>.",
              "ex": "Exports rose by 5%.",
              "exfr": "Les exportations ont augmenté de 5 %.",
              "carte": {
                "fr": "augmenter (sans complément)",
                "en": "to increase, to rise"
              },
              "test": "This measure aims to help American production of refined copper and to “reduce dependence on imports, which have augmented over the past year,” Donald Trump said."
            },
            {
              "re": [
                "(year (flowed|passed|elapsed|gone|past)|passed year)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "the year passed",
              "juste": "the past year",
              "pourquoi": "L'année écoulée : the past year, avec l'adjectif past devant le nom. Passed est le verbe (time has passed).",
              "regle": "L'année écoulée : <b>the past year</b>.",
              "ex": "The past year has been difficult.",
              "exfr": "L'année écoulée a été difficile.",
              "carte": {
                "fr": "l'année écoulée",
                "en": "the past year"
              },
              "test": "This measure aims to help American production of refined copper and to “reduce dependence on imports, which have increased over the year passed,” Donald Trump said."
            }
          ]
        },
        {
          "fr": "a affirmé Donald Trump",
          "en": "Donald Trump said",
          "pts": 0.5,
          "pourquoi": "Pour citer quelqu'un : said, au prétérit, avant ou après le nom (Donald Trump said, said Donald Trump).",
          "ok": [
            "trump (said|stated|claimed|declared|asserted|maintained|insisted|argued)",
            "(said|stated|claimed|declared|asserted) ((us |american )?president )?(donald )?trump",
            "according to ((us |american )?president )?(donald )?trump"
          ],
          "fautes": [
            {
              "re": [
                "affirmed"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "affirmed",
              "juste": "said",
              "pourquoi": "To affirm est solennel et rare (affirm a right). Pour rapporter des paroles, la presse écrit said, stated ou claimed (si l'on doute).",
              "regle": "A affirmé : <b>said</b>, stated, claimed.",
              "ex": "The minister said the talks had failed.",
              "exfr": "Le ministre a affirmé que les discussions avaient échoué.",
              "carte": {
                "fr": "affirmer (dans la presse)",
                "en": "to say, to state"
              },
              "test": "This measure aims to help American production of refined copper and to “reduce dependence on imports, which have increased over the past year,” Donald Trump affirmed."
            },
            {
              "re": [
                "has (said|stated|declared|claimed)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "has said",
              "juste": "said",
              "pourquoi": "Une parole rapportée date d'un moment précis : prétérit, said. Has said insisterait sur le fait qu'il l'a déjà dit, sans dire quand.",
              "regle": "Citation : <b>said</b>, au prétérit.",
              "ex": "“We will win,” the senator said.",
              "exfr": "« Nous gagnerons », a dit le sénateur.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present Perfect vs Prétérit"
              },
              "carte": {
                "fr": "a-t-il dit",
                "en": "he said"
              },
              "test": "This measure aims to help American production of refined copper and to “reduce dependence on imports, which have increased over the past year,” Donald Trump has said."
            }
          ]
        }
      ]
    },
    {
      "fr": "Une telle décision était [[redoutée]] par les [[acheteurs]] américains qui avaient constitué d'importants stocks cette dernière année.",
      "cartes": [],
      "aides": [
        {
          "fr": "redouter",
          "en": "to dread, to fear"
        },
        {
          "fr": "un acheteur",
          "en": "a buyer"
        }
      ],
      "proposition": "Such a decision was dreaded by American buyers, who had built up large stockpiles over the past year.",
      "autres": [
        "US buyers, who had amassed substantial stocks over the last year, had feared such a move."
      ],
      "tests": [
        "A decision like this was feared by the American buyers who had accumulated significant reserves during the past year.",
        "Such a decision had been dreaded by US purchasers, who had stockpiled large quantities in the past year.",
        "American buyers, who had built up big inventories this past year, were dreading this kind of decision.",
        "Such a move was feared by American buyers that had created considerable stocks over the past 12 months."
      ],
      "morceaux": [
        {
          "fr": "Une telle décision",
          "en": "Such a decision",
          "pts": 0.75,
          "pourquoi": "Un tel, une telle : such a + nom, avec l'article après such. A such n'existe pas.",
          "ok": [
            "such a (decision|move|measure|step)",
            "a (decision|move|measure|step) (like this|like that|of this kind|such as this|of that kind)( one)?",
            "(this|that) (kind|type|sort) of (decision|move|measure)"
          ],
          "fautes": [
            {
              "re": [
                "a such"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "a such decision",
              "juste": "such a decision",
              "pourquoi": "L'ordre est l'inverse du français : such vient avant l'article. Such a decision, such a mistake.",
              "regle": "Un tel + nom : <b>such a</b> + nom.",
              "ex": "Such a crisis was predictable.",
              "exfr": "Une telle crise était prévisible.",
              "carte": {
                "fr": "une telle décision",
                "en": "such a decision"
              },
              "test": "A such decision was dreaded by American buyers, who had built up large stockpiles over the past year."
            },
            {
              "re": [
                "such (decision|move|measure)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "such decision",
              "juste": "such a decision",
              "pourquoi": "Decision est dénombrable et singulier : il lui faut un article. Such seul se met devant un pluriel ou un indénombrable (such decisions, such courage).",
              "regle": "<b>such a</b> + singulier ; such + pluriel.",
              "ex": "Such a law would be unpopular.",
              "exfr": "Une telle loi serait impopulaire.",
              "carte": {
                "fr": "une telle décision",
                "en": "such a decision"
              },
              "test": "Such decision was dreaded by American buyers, who had built up large stockpiles over the past year."
            }
          ]
        },
        {
          "fr": "était redoutée par les acheteurs américains",
          "en": "was dreaded by American buyers",
          "pts": 1,
          "pourquoi": "Passif : be + participe passé, agent introduit par by. Redouter : dread, ou fear. American reste invariable devant buyers.",
          "ok": [
            "(was|had been) ((much|widely|long|already|greatly) )?(feared|dreaded) by (the )?(us|u s|american) (buyers|purchasers)",
            "(us|u s|american) (buyers|purchasers)( [a-z0-9]+){0,14} (feared|had feared|dreaded|had dreaded|were dreading|had been dreading|were fearing)"
          ],
          "fautes": [
            {
              "re": [
                "redout\\w*|redoubt\\w*"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "was redoubted",
              "juste": "was dreaded",
              "pourquoi": "Redoubt n'est pas un verbe courant : c'est un nom militaire, « une redoute ». Redouter se dit to dread ou to fear.",
              "regle": "Redouter : <b>dread</b>, fear.",
              "ex": "Farmers dread another drought.",
              "exfr": "Les agriculteurs redoutent une nouvelle sécheresse.",
              "carte": {
                "fr": "redouter",
                "en": "to dread, to fear"
              },
              "test": "Such a decision was redoubted by American buyers, who had built up large stockpiles over the past year."
            },
            {
              "re": [
                "americans (buyers|purchasers)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "Americans buyers",
              "juste": "American buyers",
              "pourquoi": "Un adjectif ne prend jamais la marque du pluriel : American buyers. Americans, avec un s, est un nom : « les Américains ».",
              "regle": "Adjectif <b>invariable</b> : American buyers.",
              "ex": "American companies are worried.",
              "exfr": "Les entreprises américaines sont inquiètes.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "les acheteurs américains",
                "en": "American buyers"
              },
              "test": "Such a decision was dreaded by Americans buyers, who had built up large stockpiles over the past year."
            },
            {
              "re": [
                "(feared|dreaded) (from|of)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "dreaded from",
              "juste": "dreaded by",
              "pourquoi": "Au passif, l'agent est introduit par by, jamais par from ou of : dreaded by buyers.",
              "regle": "Passif : agent avec <b>by</b>.",
              "ex": "The law was criticized by economists.",
              "exfr": "La loi a été critiquée par des économistes.",
              "lecon": {
                "n": 25,
                "ancre": "agent-by",
                "titre": "L'agent avec by"
              },
              "carte": {
                "fr": "redouté par",
                "en": "dreaded by, feared by"
              },
              "test": "Such a decision was dreaded from American buyers, who had built up large stockpiles over the past year."
            }
          ]
        },
        {
          "fr": "qui avaient constitué d'importants stocks",
          "en": "who had built up large stockpiles",
          "pts": 1.25,
          "pourquoi": "Plus-que-parfait : had + participe passé, car les stocks datent d'avant la décision. Constituer des stocks : build up stocks. « Important » par la taille : large, substantial, significant.",
          "ok": [
            "(who|that) (had |have |had been )?(built up|built|amassed|accumulated|gathered|created|set up|put together|established|building up|laid in) (some )?(large|significant|substantial|major|big|huge|considerable|sizeable|sizable|hefty|vast) (stocks|stockpiles|reserves|inventories|supplies)( of copper)?",
            "(who|that) (had |have )?(stockpiled|stocked|stocked up on|hoarded) (large|significant|substantial|huge|big|considerable) (quantities|amounts)( of (copper|it))?",
            "(who|that) (had |have )?(stockpiled|stocked up) (heavily|massively)"
          ],
          "fautes": [
            {
              "re": [
                "constitut\\w*"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "had constituted",
              "juste": "had built up",
              "pourquoi": "To constitute veut dire « représenter, former » (women constitute half the workforce). Accumuler des stocks : build up, amass.",
              "regle": "Constituer un stock : <b>build up</b> a stockpile.",
              "ex": "The army built up reserves of fuel.",
              "exfr": "L'armée a constitué des réserves de carburant.",
              "carte": {
                "fr": "constituer des stocks",
                "en": "to build up stockpiles"
              },
              "test": "Such a decision was dreaded by American buyers, who had constituted large stockpiles over the past year."
            },
            {
              "re": [
                "important (stocks|stockpiles|reserves|inventories|supplies|quantities)"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "important stockpiles",
              "juste": "large stockpiles",
              "pourquoi": "Important dit que la chose compte, pas qu'elle est grande. Pour une quantité : large, substantial, significant.",
              "regle": "Important (en quantité) : <b>large, significant</b>.",
              "ex": "A large share of the copper is imported.",
              "exfr": "Une part importante du cuivre est importée.",
              "carte": {
                "fr": "important (en taille)",
                "en": "large, substantial, significant"
              },
              "test": "Such a decision was dreaded by American buyers, who had built up important stockpiles over the past year."
            },
            {
              "re": [
                "(buyers|purchasers) which"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "buyers, which",
              "juste": "buyers, who",
              "pourquoi": "Les acheteurs sont des personnes : who. Which reprend une chose ou une idée.",
              "regle": "Personnes : <b>who</b>.",
              "ex": "The traders who sold early lost money.",
              "exfr": "Les courtiers qui ont vendu tôt ont perdu de l'argent.",
              "lecon": {
                "n": 26,
                "ancre": "sujet",
                "titre": "Who, which, that"
              },
              "carte": {
                "fr": "qui (une personne)",
                "en": "who"
              },
              "test": "Such a decision was dreaded by American buyers, which had built up large stockpiles over the past year."
            }
          ]
        },
        {
          "fr": "cette dernière année",
          "en": "over the past year",
          "pts": 1,
          "pourquoi": "Une période qui vient de s'écouler : over the past year. Last year désignerait l'année civile précédente (2025).",
          "ok": [
            "(over|during|in|throughout|within) (the|this) (past|last|previous|preceding) (year|12 months)|this (past|last) year|over the year"
          ],
          "fautes": [
            {
              "re": [
                "(stocks|stockpiles|reserves|inventories|supplies|copper) (on |in )?last year"
              ],
              "type": "contresens",
              "pts": 0.5,
              "faux": "last year",
              "juste": "over the past year",
              "pourquoi": "Last year, sans article, c'est « l'année dernière » : 2025 dans un article de décembre 2026. Les douze derniers mois : over the past year.",
              "regle": "L'année dernière : last year ; <b>cette dernière année : over the past year</b>.",
              "ex": "Prices have doubled over the past year.",
              "exfr": "Les prix ont doublé cette dernière année.",
              "carte": {
                "fr": "au cours de l'année écoulée",
                "en": "over the past year"
              },
              "test": "Such a decision was dreaded by American buyers, who had built up large stockpiles last year."
            },
            {
              "re": [
                "(these|the|this) (last|past) years"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "the past years",
              "juste": "the past year",
              "pourquoi": "« Cette dernière année » est au singulier : une seule année. The past years parlerait de plusieurs années.",
              "regle": "Une année : the past <b>year</b> ; plusieurs : the past few years.",
              "ex": "The past year has changed the market.",
              "exfr": "Cette dernière année a changé le marché.",
              "carte": {
                "fr": "cette dernière année",
                "en": "the past year"
              },
              "test": "Such a decision was dreaded by American buyers, who had built up large stockpiles over the past years."
            }
          ]
        }
      ]
    },
    {
      "fr": "« Sur les ((quelque)) 1,1 million de tonnes de cuivre actuellement [[recensées]] par les trois grandes places de [[marché à terme]], environ 95% sont stockées aux Etats-Unis », souligne Ole Hansen.",
      "cartes": [
        {
          "id": "38d67c95f5",
          "fr": "environ, à peu près",
          "en": "roughly",
          "re": "roughly"
        }
      ],
      "aides": [
        {
          "fr": "recenser",
          "en": "to record, to list"
        },
        {
          "fr": "un marché à terme",
          "en": "a futures market, a futures exchange"
        }
      ],
      "proposition": "“Of the roughly 1.1 million tonnes of copper currently recorded by the three major futures exchanges, about 95% are stored in the United States,” Ole Hansen points out.",
      "autres": [
        "“Out of the approximately 1.1 million tons of copper currently listed by the three main futures markets, around 95% is held in the US,” stresses Ole Hansen."
      ],
      "tests": [
        "“Of the some 1.1 million tonnes of copper now registered at the three big futures exchanges, roughly 95 percent are being stored in the United States”, notes Ole Hansen.",
        "Ole Hansen points out that out of around 1.1 million tonnes of copper currently reported by the three largest futures exchanges, approximately 95% are stocked in the USA.",
        "“Of the 1.1 million or so metric tons of copper currently counted by the three leading futures markets, about 95% are kept in the United States,” said Ole Hansen."
      ],
      "morceaux": [
        {
          "fr": "Sur les quelque 1,1 million de tonnes de cuivre",
          "en": "Of the roughly 1.1 million tonnes of copper",
          "pts": 1,
          "pourquoi": "« Sur » un total : of ou out of. « Quelque » devant un nombre veut dire environ : roughly, around, some. Point décimal en anglais, et million sans s après un nombre.",
          "ok": [
            "(of|out of|among) (the |these )?((roughly|approximately|about|around|some|estimated|nearly|almost) )?1 1 million (metric )?(tons|tonnes) of copper",
            "(of|out of|among) (the |these )?1 1 million or so (metric )?(tons|tonnes) of copper"
          ],
          "fautes": [
            {
              "re": [
                "on (the )?((about|around|roughly|approximately|some|nearly|an estimated) )?1 1"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "on the 1.1 million",
              "juste": "of the 1.1 million",
              "pourquoi": "« Sur » un total se dit of ou out of : two out of three, of the 27 states. On ne sert jamais à prendre une part d'un ensemble.",
              "regle": "Une part sur un total : <b>of</b>, <b>out of</b>.",
              "ex": "Of the 50 mines, only ten are open.",
              "exfr": "Sur les 50 mines, dix seulement sont ouvertes.",
              "carte": {
                "fr": "sur (un total)",
                "en": "of, out of"
              },
              "test": "“On the roughly 1.1 million tonnes of copper currently recorded by the three major futures exchanges, about 95% are stored in the United States,” Ole Hansen points out."
            },
            {
              "re": [
                "1 1 millions"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "1.1 millions",
              "juste": "1.1 million",
              "pourquoi": "Après un nombre précis, million, thousand et hundred restent invariables : 1.1 million tonnes. Le s n'apparaît que sans nombre : millions of tonnes.",
              "regle": "Nombre + <b>million</b>, sans s.",
              "ex": "The mine produces two million tonnes.",
              "exfr": "La mine produit deux millions de tonnes.",
              "lecon": {
                "n": 11,
                "ancre": "grands-nombres",
                "titre": "Grands nombres, décimales et pourcentages"
              },
              "carte": {
                "fr": "1,1 million de tonnes",
                "en": "1.1 million tonnes"
              },
              "test": "“Of the roughly 1.1 millions tonnes of copper currently recorded by the three major futures exchanges, about 95% are stored in the United States,” Ole Hansen points out."
            }
          ]
        },
        {
          "fr": "actuellement recensées",
          "en": "currently recorded",
          "pts": 0.75,
          "pourquoi": "Actuellement : currently, jamais actually (« en fait »). Recenser des stocks : record, list, register.",
          "ok": [
            "(currently|presently|now|at present|at the moment) (being )?(recorded|listed|registered|held|counted|reported|tracked|inventoried|identified|logged|accounted for|tallied)|(recorded|listed|registered|held|counted|reported|tracked|inventoried|identified|logged) (currently|presently|at present|at the moment)"
          ],
          "fautes": [
            {
              "re": [
                "actually"
              ],
              "type": "contresens",
              "pts": 0.5,
              "faux": "actually recorded",
              "juste": "currently recorded",
              "pourquoi": "Actually veut dire « en fait, réellement » : la phrase laisserait entendre que d'autres chiffres sont faux. Actuellement se dit currently ou at present.",
              "regle": "Actuellement : <b>currently</b> ; actually : en fait.",
              "ex": "Copper is currently very expensive.",
              "exfr": "Le cuivre est actuellement très cher.",
              "carte": {
                "fr": "actuellement",
                "en": "currently"
              },
              "test": "“Of the roughly 1.1 million tonnes of copper actually recorded by the three major futures exchanges, about 95% are stored in the United States,” Ole Hansen points out."
            },
            {
              "re": [
                "censused|recens\\w*"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "recensed",
              "juste": "recorded",
              "pourquoi": "Recense n'existe pas, et census ne vaut que pour la population. Pour des stocks : recorded, listed, registered.",
              "regle": "Recenser (des stocks) : <b>record</b>, list.",
              "ex": "The agency records every shipment.",
              "exfr": "L'agence recense chaque livraison.",
              "carte": {
                "fr": "recenser",
                "en": "to record, to list"
              },
              "test": "“Of the roughly 1.1 million tonnes of copper currently recensed by the three major futures exchanges, about 95% are stored in the United States,” Ole Hansen points out."
            }
          ]
        },
        {
          "fr": "par les trois grandes places de marché à terme",
          "en": "by the three major futures exchanges",
          "pts": 1,
          "pourquoi": "Un marché à terme, où l'on achète pour une livraison future : a futures market, a futures exchange (avec un s à futures). Grandes : major, main, big.",
          "ok": [
            "(by|at|on|in) (the |these )?3 (major|main|big|large|biggest|leading|largest|top|great) (copper )?futures (exchanges|markets|marketplaces|trading exchanges|trading markets|market places)"
          ],
          "fautes": [
            {
              "re": [
                "places? of (the )?market\\w*|markets? (at|to|of) terms?|term markets?|(big|major|main|large|great) places?"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "market at term",
              "juste": "futures exchanges",
              "pourquoi": "Mot à mot, un anglophone ne comprend pas. En finance, « à terme » se dit futures (contrats livrés plus tard) et une place de marché est un exchange : the futures exchanges.",
              "regle": "Un marché à terme : a <b>futures market</b>.",
              "ex": "Copper futures fell on Monday.",
              "exfr": "Les contrats à terme sur le cuivre ont baissé lundi.",
              "carte": {
                "fr": "un marché à terme",
                "en": "a futures market"
              },
              "test": "“Of the roughly 1.1 million tonnes of copper currently recorded by the three major places of market at term, about 95% are stored in the United States,” Ole Hansen points out."
            },
            {
              "re": [
                "future (exchanges|markets|marketplaces)"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "future markets",
              "juste": "futures markets",
              "pourquoi": "Future markets, sans s, veut dire « des marchés à venir ». Le terme financier garde son s, même devant un nom : futures markets.",
              "regle": "<b>futures</b> markets : les marchés à terme.",
              "ex": "He trades on the futures market.",
              "exfr": "Il négocie sur le marché à terme.",
              "carte": {
                "fr": "les marchés à terme",
                "en": "the futures markets"
              },
              "test": "“Of the roughly 1.1 million tonnes of copper currently recorded by the three major future exchanges, about 95% are stored in the United States,” Ole Hansen points out."
            }
          ]
        },
        {
          "fr": "environ 95% sont stockées aux Etats-Unis",
          "en": "about 95% are stored in the United States",
          "pts": 0.75,
          "pourquoi": "Environ : about, around, roughly. Passif d'état : are stored. Aux États-Unis : in the United States.",
          "ok": [
            "(about|around|roughly|approximately|some|nearly|an estimated) 95 percent (of (it|them|this|these|that|the total) )?(are|is) (currently |being |now )?(stored|stocked|held|stockpiled|kept|located|warehoused) (in|within) (the )?(united states|us|usa|u s|america)"
          ],
          "fautes": [
            {
              "re": [
                "in (united states|usa)|(at|to) (the )?united states"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "in United States",
              "juste": "in the United States",
              "pourquoi": "The est obligatoire devant United States, et la préposition de lieu est in : in the United States.",
              "regle": "Aux États-Unis : <b>in the</b> United States.",
              "ex": "The copper is stored in the United States.",
              "exfr": "Le cuivre est stocké aux États-Unis.",
              "lecon": {
                "n": 4,
                "ancre": "the",
                "titre": "L'article défini the"
              },
              "carte": {
                "fr": "aux États-Unis",
                "en": "in the United States"
              },
              "test": "“Of the roughly 1.1 million tonnes of copper currently recorded by the three major futures exchanges, about 95% are stored in United States,” Ole Hansen points out."
            },
            {
              "re": [
                "environ"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "environ 95%",
              "juste": "about 95%",
              "pourquoi": "Environ n'existe pas en anglais (environs, au pluriel, désigne les alentours). On dit about, around ou roughly.",
              "regle": "Environ : <b>about, around, roughly</b>.",
              "ex": "About half the stocks are in Louisiana.",
              "exfr": "Environ la moitié des stocks se trouve en Louisiane.",
              "carte": {
                "fr": "environ",
                "en": "about, around, roughly"
              },
              "test": "“Of the roughly 1.1 million tonnes of copper currently recorded by the three major futures exchanges, environ 95% are stored in the United States,” Ole Hansen points out."
            }
          ]
        },
        {
          "fr": "souligne Ole Hansen",
          "en": "Ole Hansen points out",
          "pts": 0.5,
          "pourquoi": "Souligner une idée : point out, stress, note. Au présent, -s à la troisième personne : points out.",
          "ok": [
            "ole hansen (points out|notes|stresses|says|said|emphasizes|highlights|underlines|underscores|pointed out|noted|stressed|emphasized|observes|observed|explains|remarks|highlighted|underlined|underscored)",
            "(notes|stresses|says|said|emphasizes|highlights|underlines|points out|noted|stressed|emphasized|pointed out|observes|underscores) ole hansen",
            "according to ole hansen"
          ],
          "fautes": [
            {
              "re": [
                "hansen (point out|stress|note|say|underline|highlight)|(point out|stress|say|underline|highlight) ole"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "Ole Hansen point out",
              "juste": "Ole Hansen points out",
              "pourquoi": "Un seul sujet, au présent simple : -s à la troisième personne. Ole Hansen points out.",
              "regle": "he / she / it + verbe + <b>-s</b>.",
              "ex": "The analyst points out a paradox.",
              "exfr": "L'analyste souligne un paradoxe.",
              "carte": {
                "fr": "souligner (un fait)",
                "en": "to point out, to stress"
              },
              "test": "“Of the roughly 1.1 million tonnes of copper currently recorded by the three major futures exchanges, about 95% are stored in the United States,” Ole Hansen point out."
            }
          ]
        }
      ]
    }
  ]
};
