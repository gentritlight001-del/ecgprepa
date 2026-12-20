/* Thème du jour d'anglais, 20 décembre 2026 (voir CLAUDE.md, « Thème du jour »).
   Phrases du propriétaire, tirées du Figaro, « Chili : la justice ordonne l'arrêt des activités dans l'une des plus
   grandes mines de cuivre, en raison d'un déversement polluant » (19 décembre 2026) :
   https://www.lefigaro.fr/flash-eco/chili-la-justice-ordonne-l-arret-des-activites-dans-l-une-des-plus-grandes-mines-de-cuivre-en-raison-d-un-deversement-polluant-20261219
   ((…)) = mot d'une carte du paquet d'anglais (cartes, dans l'ordre) ; [[…]] = mot nouveau (aides, dans l'ordre).
   Motifs `ok` et `re` : expressions régulières en minuscules, sans accents, nombres en chiffres, orthographe
   américaine, jamais de tiret (flashcards/theme-correcteur.js). */
window.ECG_THEMES_DONNEES = window.ECG_THEMES_DONNEES || {};
window.ECG_THEMES_DONNEES["anglais/2026-12-20"] = {
  "langue": "anglais",
  "date": "2026-12-20",
  "titre": "Au Chili, une mine de cuivre arrêtée après une pollution",
  "source": {
    "media": "Le Figaro",
    "titre": "Chili : la justice ordonne l'arrêt des activités dans l'une des plus grandes mines de cuivre, en raison d'un déversement polluant",
    "date": "19 décembre 2026",
    "url": "https://www.lefigaro.fr/flash-eco/chili-la-justice-ordonne-l-arret-des-activites-dans-l-une-des-plus-grandes-mines-de-cuivre-en-raison-d-un-deversement-polluant-20261219"
  },
  "phrases": [
    {
      "fr": "Un [[tribunal environnemental]] chilien a suspendu [[l'exploitation]] de l'une des principales mines de cuivre du groupe britannique Anglo American dans le pays.",
      "cartes": [],
      "aides": [
        {
          "fr": "un tribunal environnemental",
          "en": "an environmental court"
        },
        {
          "fr": "l'exploitation (d'une mine)",
          "en": "operations (at a mine)"
        }
      ],
      "proposition": "A Chilean environmental court has suspended operations at one of the main copper mines owned by British group Anglo American in the country.",
      "autres": [
        "A Chilean environmental court suspended mining at one of the leading copper mines of the British group Anglo American in Chile."
      ],
      "tests": [
        "An environmental court in Chile has halted operations at one of the largest copper mines run by the British mining company Anglo American in the country.",
        "A Chilean environmental tribunal has stopped production at one of British group Anglo American's major copper mines in the country."
      ],
      "morceaux": [
        {
          "fr": "Un tribunal environnemental chilien",
          "en": "A Chilean environmental court",
          "pts": 1,
          "pourquoi": "Un tribunal se dit a court (ou a tribunal). Les deux adjectifs passent devant le nom, sans s, et dans cet ordre : l'origine (Chilean) avant l'adjectif qui dit de quel tribunal il s'agit (environmental), qui reste collé au nom.",
          "ok": [
            "(a|the) chilean environmental (court|tribunal)",
            "(an|the) environmental (court|tribunal) (in|of) chile",
            "(a|the) chilean (court|tribunal) (specialized|specializing|that specializes) in (environmental (matters|cases|issues|law)|the environment)"
          ],
          "fautes": [
            {
              "re": [
                "environmental chilean (court|tribunal)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "an environmental Chilean court",
              "juste": "a Chilean environmental court",
              "test": "An environmental Chilean court has suspended operations at one of the main copper mines owned by British group Anglo American in the country.",
              "pourquoi": "Quand deux adjectifs précèdent le nom, leur ordre n'est pas libre : l'adjectif qui classe le nom (environmental : quel genre de tribunal) se place tout contre lui, l'adjectif d'origine (Chilean) vient juste avant. An environmental Chilean court sonne faux à un anglophone.",
              "regle": "Ordre des adjectifs : <b>origine + adjectif de type + nom</b> (a Chilean environmental court).",
              "ex": "A French environmental group filed the complaint.",
              "exfr": "Une association environnementale française a porté plainte.",
              "lecon": {
                "n": 8,
                "ancre": "osascomp",
                "titre": "L'ordre des adjectifs"
              },
              "carte": {
                "fr": "un tribunal environnemental chilien",
                "en": "a Chilean environmental court"
              }
            },
            {
              "re": [
                "(court|tribunal) (environmental|chilean|chilian)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "a court environmental Chilean",
              "juste": "a Chilean environmental court",
              "test": "A court environmental Chilean has suspended operations at one of the main copper mines owned by British group Anglo American in the country.",
              "pourquoi": "En anglais, l'adjectif épithète se place devant le nom, jamais derrière comme en français : un tribunal chilien est a Chilean court.",
              "regle": "Adjectif <b>devant le nom</b> : a Chilean court, an environmental court.",
              "ex": "A Chilean court blocked the project.",
              "exfr": "Un tribunal chilien a bloqué le projet.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "un tribunal chilien",
                "en": "a Chilean court"
              }
            },
            {
              "re": [
                "chilian",
                "chilien",
                "chilienne"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "Chilian",
              "juste": "Chilean",
              "test": "A Chilian environmental court has suspended operations at one of the main copper mines owned by British group Anglo American in the country.",
              "pourquoi": "L'adjectif anglais se forme sur Chile + an : Chilean, avec un e (comme European). Chilian, calqué sur « chilien », n'existe pas.",
              "regle": "Chilien : <b>Chilean</b>. Le Chili : Chile.",
              "ex": "Chilean copper is exported to China.",
              "exfr": "Le cuivre chilien est exporté vers la Chine.",
              "carte": {
                "fr": "chilien",
                "en": "Chilean"
              }
            }
          ]
        },
        {
          "fr": "a suspendu l'exploitation de",
          "en": "has suspended operations at",
          "pts": 1,
          "pourquoi": "Suspendre : to suspend (ou to halt). L'exploitation d'une mine, c'est son activité : operations, et l'on travaille at a mine (sur le site). Sans date, l'information toute fraîche peut se mettre au present perfect (has suspended) ou au prétérit (suspended).",
          "ok": [
            "(has |had )?(suspended|halted|stopped|paused|frozen|froze|shut down|ceased) (all )?(the )?(operations?|mining( operations| activity| activities| work)?|activity|activities|work|production|extraction|output) (at|of|in|on)",
            "(has |had )?(ordered|imposed) (a |the )?(suspension|halt|stop|freeze|shutdown) (of|to|on) (the )?(operations?|mining( operations| activity| activities)?|activity|activities|work|production|extraction) (at|of|in)",
            "(has |had )?(suspended|halted|shut down|closed|stopped) (down )?1 of"
          ],
          "fautes": [
            {
              "re": [
                "exploitation",
                "exploiting",
                "exploit"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "suspended the exploitation of",
              "juste": "suspended operations at",
              "test": "A Chilean environmental court has suspended the exploitation of one of the main copper mines owned by British group Anglo American in the country.",
              "pourquoi": "En anglais, exploitation évoque d'abord l'exploitation de quelqu'un (child exploitation : l'exploitation des enfants). Pour l'activité d'une mine ou d'une usine, on parle de ses operations, ou simplement de mining.",
              "regle": "L'exploitation (d'une mine, d'un site) : <b>operations</b>, <b>mining</b>.",
              "ex": "The company halted operations at the plant.",
              "exfr": "L'entreprise a suspendu l'exploitation de l'usine.",
              "carte": {
                "fr": "l'exploitation d'une mine",
                "en": "operations at a mine"
              }
            },
            {
              "re": [
                "(has|have) (suspend|halt|stop|freeze|pause)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "has suspend",
              "juste": "has suspended",
              "test": "A Chilean environmental court has suspend operations at one of the main copper mines owned by British group Anglo American in the country.",
              "pourquoi": "Le present perfect se forme avec have / has suivi du participe passé : has suspended, avec -ed. Has suspend mélange le présent et le passé.",
              "regle": "Present perfect : <b>have / has + participe passé</b> (has suspended).",
              "ex": "The court has suspended the permit.",
              "exfr": "Le tribunal a suspendu le permis.",
              "lecon": {
                "n": 14,
                "ancre": "formation",
                "titre": "La formation du present perfect"
              },
              "carte": {
                "fr": "a suspendu",
                "en": "has suspended"
              }
            }
          ]
        },
        {
          "fr": "l'une des principales mines de cuivre",
          "en": "one of the main copper mines",
          "pts": 1,
          "pourquoi": "L'une des : one of the, sans article devant one, et suivi d'un nom au pluriel (mines). Une mine de cuivre : a copper mine, le nom de la matière se plaçant devant, comme un adjectif.",
          "ok": [
            "1 of (the|its) (main|largest|biggest|major|leading|principal|most important|top|key|chief) copper mines",
            "1 of (the )?(british |uk )?((group|company|firm|mining group|mining company|mining firm|mining giant|miner|multinational|conglomerate) )?anglo american's (main|largest|biggest|major|leading|principal|most important|top|key|chief) copper mines"
          ],
          "fautes": [
            {
              "re": [
                "the 1 of"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "the one of the main",
              "juste": "one of the main",
              "test": "A Chilean environmental court has suspended operations at the one of the main copper mines owned by British group Anglo American in the country.",
              "pourquoi": "Le « l' » de « l'une des » ne se traduit pas : l'anglais dit one of the, sans article devant one.",
              "regle": "L'un des, l'une des : <b>one of the</b> + pluriel.",
              "ex": "It is one of the largest mines in the world.",
              "exfr": "C'est l'une des plus grandes mines du monde.",
              "carte": {
                "fr": "l'une des mines",
                "en": "one of the mines"
              }
            },
            {
              "re": [
                "1 of (the|its) (main|largest|biggest|major|leading|principal|most important|top|key|chief) (copper )?mine",
                "1 of (the|its) (main|largest|biggest|major|leading|principal|most important|top|key|chief) mine of copper"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "one of the main copper mine",
              "juste": "one of the main copper mines",
              "test": "A Chilean environmental court has suspended operations at one of the main copper mine owned by British group Anglo American in the country.",
              "pourquoi": "One of désigne un élément parmi plusieurs : le nom qui suit est donc toujours au pluriel (one of the mines), même si le verbe reste au singulier.",
              "regle": "<b>One of the + nom pluriel</b> : one of the mines.",
              "ex": "One of the biggest problems is water.",
              "exfr": "L'un des plus gros problèmes, c'est l'eau.",
              "lecon": {
                "n": 7,
                "ancre": "quantifieurs",
                "titre": "One of + pluriel"
              },
              "carte": {
                "fr": "l'une des mines",
                "en": "one of the mines (pluriel)"
              }
            },
            {
              "re": [
                "mines? of copper"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "mines of copper",
              "juste": "copper mines",
              "test": "A Chilean environmental court has suspended operations at one of the main mines of copper owned by British group Anglo American in the country.",
              "pourquoi": "Quand le second nom dit de quoi est faite ou ce que produit la chose, l'anglais le place devant, comme un adjectif : a copper mine, a gold mine, sans of.",
              "regle": "Nom + nom : <b>a copper mine</b>, pas a mine of copper.",
              "ex": "Chile has the world's largest copper mines.",
              "exfr": "Le Chili possède les plus grandes mines de cuivre du monde.",
              "carte": {
                "fr": "une mine de cuivre",
                "en": "a copper mine"
              }
            }
          ]
        },
        {
          "fr": "du groupe britannique Anglo American dans le pays.",
          "en": "owned by British group Anglo American in the country",
          "pts": 1,
          "pourquoi": "« Du groupe » indique le propriétaire : owned by (ou run by, of). Britannique : British (English ne vaut que pour l'Angleterre). Devant « groupe + nom », l'anglais de presse supprime souvent l'article : British group Anglo American. Dans le pays : in the country (ou in Chile).",
          "ok": [
            "(owned by|operated by|run by|belonging to|of|from|held by|managed by) (the )?(british|uk|british based|uk based|london based) ((group|company|firm|mining group|mining company|mining firm|mining giant|miner|multinational|conglomerate) )?anglo american (in (the|that) country|in chile)",
            "(owned by|operated by|run by|belonging to|of|held by|managed by) anglo american (the|a) (british|uk) (group|company|firm|mining group|mining company|mining firm|mining giant|miner|multinational|conglomerate) (in (the|that) country|in chile)",
            "(the )?(british|uk) ((group|company|firm|mining group|mining company|mining firm|mining giant|miner|multinational|conglomerate) )?anglo american's (main|largest|biggest|major|leading|principal|most important|top|key|chief) copper mines (in (the|that) country|in chile)"
          ],
          "fautes": [
            {
              "re": [
                "the anglo american's"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "the Anglo American's mines",
              "juste": "Anglo American's mines",
              "test": "A Chilean environmental court has suspended operations at one of the Anglo American's main copper mines in the country.",
              "pourquoi": "Le génitif remplace l'article : dans Anglo American's mines, c'est Anglo American's qui détermine mines. Ajouter the devant revient à mettre deux déterminants.",
              "regle": "Génitif : <b>nom propre + 's + nom</b>, sans article (Anglo American's mines).",
              "ex": "Anglo American's profits fell.",
              "exfr": "Les bénéfices d'Anglo American ont baissé.",
              "lecon": {
                "n": 5,
                "ancre": "genitif-saxon",
                "titre": "Le génitif saxon"
              },
              "carte": {
                "fr": "les mines d'Anglo American",
                "en": "Anglo American's mines (sans the)"
              }
            },
            {
              "re": [
                "anglo american's (group|company|firm|mining group|mining company|mining firm|mining giant|miner|multinational|conglomerate)"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "Anglo American's group",
              "juste": "the Anglo American group",
              "test": "A Chilean environmental court has suspended operations at one of the main copper mines of Anglo American's group in the country.",
              "pourquoi": "Anglo American's group voudrait dire « le groupe qui appartient à Anglo American ». Or Anglo American est lui-même le groupe : « le groupe Anglo American » se dit the Anglo American group, ou British group Anglo American, sans génitif.",
              "regle": "Le groupe X : <b>the X group</b>, ou <b>group X</b>. X's group = le groupe qui appartient à X.",
              "ex": "The Anglo American group employs thousands of miners.",
              "exfr": "Le groupe Anglo American emploie des milliers de mineurs.",
              "carte": {
                "fr": "le groupe Anglo American",
                "en": "the Anglo American group"
              }
            },
            {
              "re": [
                "english (group|company|firm|mining group|mining company|mining firm|mining giant|miner|multinational|conglomerate)",
                "english (mining|giant)"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "the English group",
              "juste": "the British group",
              "test": "A Chilean environmental court has suspended operations at one of the main copper mines owned by English group Anglo American in the country.",
              "pourquoi": "English ne veut dire qu'« anglais » (de l'Angleterre). Britannique, qui vaut pour tout le Royaume-Uni, se dit British.",
              "regle": "Britannique : <b>British</b>. Anglais (de l'Angleterre) : English.",
              "ex": "BP is a British company.",
              "exfr": "BP est une entreprise britannique.",
              "carte": {
                "fr": "britannique",
                "en": "British"
              }
            },
            {
              "re": [
                "in this country"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "in this country",
              "juste": "in the country",
              "test": "A Chilean environmental court has suspended operations at one of the main copper mines owned by British group Anglo American in this country.",
              "pourquoi": "In this country désigne le pays où l'on se trouve quand on parle (ici, en Angleterre pour un journaliste londonien). Pour « dans le pays » dont on vient de parler, l'anglais dit in the country, ou nomme le pays : in Chile.",
              "regle": "Dans le pays (déjà nommé) : <b>in the country</b>, <b>in Chile</b>. In this country : chez nous.",
              "ex": "The firm has three mines in the country.",
              "exfr": "Le groupe possède trois mines dans le pays.",
              "carte": {
                "fr": "dans le pays (déjà nommé)",
                "en": "in the country"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "Cela survient après un nouveau [[déversement polluant]] survenu samedi dans un [[affluent]] du fleuve Mapocho, qui traverse Santiago, la capitale.",
      "cartes": [],
      "aides": [
        {
          "fr": "un déversement polluant",
          "en": "a polluting spill"
        },
        {
          "fr": "un affluent",
          "en": "a tributary"
        }
      ],
      "proposition": "This comes after a new polluting spill that occurred on Saturday in a tributary of the Mapocho River, which runs through Santiago, the capital.",
      "autres": [
        "This follows another toxic spill on Saturday into a tributary of the Mapocho River, which flows through the Chilean capital, Santiago."
      ],
      "tests": [
        "The decision comes in the wake of a fresh pollution spill which took place last Saturday in a Mapocho River tributary; the river crosses Santiago, the capital.",
        "This came after a new spill of polluting material that happened on Saturday into a tributary of the river Mapocho, which runs through Santiago, Chile's capital."
      ],
      "morceaux": [
        {
          "fr": "Cela survient après",
          "en": "This comes after",
          "pts": 1,
          "pourquoi": "Survenir après un événement : to come after ou to follow (this follows a spill). C'est la tournure de la presse anglaise pour relier une décision à sa cause. Présent simple (comes) : l'article parle d'aujourd'hui.",
          "ok": [
            "(this|that|it|the (decision|ruling|suspension|move|order|court decision|court order|court ruling)) (comes|came|follows|followed|happens|happened|occurs|occurred|took place|takes place|was made|is made|was issued) (after|following|in the wake of|on the heels of|in response to)",
            "(this|that|it|the (decision|ruling|suspension|move|order|court decision|court order|court ruling)) (follows|followed) (a|an|another)"
          ],
          "fautes": [
            {
              "re": [
                "(this|that|it) (arrives|arrived|arrive) after"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "this arrives after",
              "juste": "this comes after",
              "test": "This arrives after a new polluting spill that occurred on Saturday in a tributary of the Mapocho River, which runs through Santiago, the capital.",
              "pourquoi": "Survenir ne se traduit pas par arrive, qui veut dire « arriver quelque part » (une personne, un train). Pour une décision qui suit un événement, l'anglais dit comes after, follows, ou comes in the wake of.",
              "regle": "Cela survient après : <b>this comes after</b>, <b>this follows</b>.",
              "ex": "The ruling comes after months of protests.",
              "exfr": "La décision survient après des mois de manifestations.",
              "carte": {
                "fr": "cela survient après",
                "en": "this comes after"
              }
            },
            {
              "re": [
                "(this|that|it) come after"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "this come after",
              "juste": "this comes after",
              "test": "This come after a new polluting spill that occurred on Saturday in a tributary of the Mapocho River, which runs through Santiago, the capital.",
              "pourquoi": "Au présent simple, le verbe prend un s à la troisième personne du singulier : this (= it) comes.",
              "regle": "Présent simple : <b>he / she / it / this + verbe-s</b> (this comes).",
              "ex": "This follows a decision taken in March.",
              "exfr": "Cela fait suite à une décision prise en mars.",
              "lecon": {
                "n": 1,
                "ancre": "formation",
                "titre": "La formation du présent simple"
              },
              "carte": {
                "fr": "cela survient",
                "en": "this comes (avec s)"
              }
            }
          ]
        },
        {
          "fr": "un nouveau déversement polluant",
          "en": "a new polluting spill",
          "pts": 1,
          "pourquoi": "Un déversement accidentel de liquide : a spill (comme an oil spill, une marée noire). Polluant se rend par polluting ou toxic, placé devant le nom. Nouveau : new, ou another (encore un).",
          "ok": [
            "(a|another|yet another|a fresh|a further|a new|a second) (new |fresh |further )?(polluting|toxic|contaminating|pollutant|chemical|hazardous|pollution|contaminant) (spill|spillage|discharge|leak|leakage|overflow|release)",
            "(a|another|yet another|a fresh|a further|a new|a second) (new |fresh |further )?(spill|spillage|discharge|leak|leakage|release) of (pollutants|polluting (material|materials|substances|waste|liquid|liquids)|toxic (waste|material|materials|substances|liquid|liquids)|contaminants|contaminated (water|material|waste)|pollution)"
          ],
          "fautes": [
            {
              "re": [
                "dumping",
                "dump",
                "dumped"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "a new polluting dumping",
              "juste": "a new polluting spill",
              "test": "This comes after a new polluting dumping that occurred on Saturday in a tributary of the Mapocho River, which runs through Santiago, the capital.",
              "pourquoi": "Dumping désigne un rejet volontaire (on décharge des déchets quelque part). Le déversement de samedi est accidentel : on parle d'a spill, comme pour une marée noire (an oil spill).",
              "regle": "Déversement accidentel : <b>a spill</b>. Dumping : un rejet volontaire.",
              "ex": "The spill turned the river orange.",
              "exfr": "Le déversement a rendu la rivière orange.",
              "carte": {
                "fr": "un déversement (accidentel)",
                "en": "a spill"
              }
            },
            {
              "re": [
                "pouring",
                "outpouring",
                "deversement",
                "deversing",
                "overturning"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "a new polluting pouring",
              "juste": "a new polluting spill",
              "test": "This comes after a new polluting pouring that occurred on Saturday in a tributary of the Mapocho River, which runs through Santiago, the capital.",
              "pourquoi": "Pouring décrit le geste de verser (pouring water : verser de l'eau), outpouring une effusion de sentiments. Le nom qui désigne un liquide répandu par accident est a spill.",
              "regle": "Un déversement : <b>a spill</b> (to spill : se répandre).",
              "ex": "Another spill was reported on Monday.",
              "exfr": "Un nouveau déversement a été signalé lundi.",
              "carte": {
                "fr": "un déversement",
                "en": "a spill"
              }
            }
          ]
        },
        {
          "fr": "survenu samedi dans un affluent du fleuve Mapocho,",
          "en": "that occurred on Saturday in a tributary of the Mapocho River",
          "pts": 1,
          "pourquoi": "Survenu : that occurred (ou that happened, which took place), au prétérit puisque samedi est un moment passé précis. Un jour de la semaine prend on (on Saturday). Un affluent : a tributary. Le nom d'un fleuve prend the : the Mapocho River.",
          "ok": [
            "(on |last |this past |this )?saturday (in|into|on) ((a|1) (tributary|branch|feeder (river|stream)) of (the (mapocho( river)?|river mapocho)|mapocho river)|(a|1) mapocho( river)? tributary|1 of the (tributaries|branches) of (the (mapocho( river)?|river mapocho)|mapocho river)|1 of the (mapocho's|mapocho river's) tributaries)",
            "(in|into) ((a|1) (tributary|branch|feeder (river|stream)) of (the (mapocho( river)?|river mapocho)|mapocho river)|(a|1) mapocho( river)? tributary|1 of the (tributaries|branches) of (the (mapocho( river)?|river mapocho)|mapocho river)|1 of the (mapocho's|mapocho river's) tributaries) (on |last |this past |this )saturday"
          ],
          "fautes": [
            {
              "re": [
                "affluent",
                "affluents"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "an affluent",
              "juste": "a tributary",
              "test": "This comes after a new polluting spill that occurred on Saturday in an affluent of the Mapocho River, which runs through Santiago, the capital.",
              "pourquoi": "Affluent est un faux ami : en anglais, c'est un adjectif qui veut dire « riche, aisé » (affluent suburbs : les banlieues aisées). Une rivière qui se jette dans une autre est a tributary.",
              "regle": "Un affluent : <b>a tributary</b>. Affluent : riche, aisé.",
              "ex": "The Mapocho has several tributaries.",
              "exfr": "Le Mapocho a plusieurs affluents.",
              "carte": {
                "fr": "un affluent (cours d'eau)",
                "en": "a tributary (affluent = riche)"
              }
            },
            {
              "re": [
                "(has|have) (occurred|happened|taken place|been)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "that has occurred on Saturday",
              "juste": "that occurred on Saturday",
              "test": "This comes after a new polluting spill that has occurred on Saturday in a tributary of the Mapocho River, which runs through Santiago, the capital.",
              "pourquoi": "Le present perfect relie le passé au présent sans le dater ; il ne s'emploie jamais avec un moment passé précis. Avec on Saturday, il faut le prétérit : occurred.",
              "regle": "Moment passé précis (on Saturday, yesterday) : <b>prétérit</b>, jamais le present perfect.",
              "ex": "The leak happened on Saturday.",
              "exfr": "La fuite s'est produite samedi.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present perfect ou prétérit"
              },
              "carte": {
                "fr": "survenu samedi",
                "en": "that occurred on Saturday"
              }
            },
            {
              "re": [
                "(at|in) saturday"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "in Saturday",
              "juste": "on Saturday",
              "test": "This comes after a new polluting spill that occurred in Saturday in a tributary of the Mapocho River, which runs through Santiago, the capital.",
              "pourquoi": "Devant un jour de la semaine, l'anglais met on : on Saturday. In se réserve au mois, à l'année ou à la saison (in December, in 2026).",
              "regle": "<b>On</b> + jour (on Saturday). <b>In</b> + mois, année.",
              "ex": "The mine closed on Saturday.",
              "exfr": "La mine a fermé samedi.",
              "lecon": {
                "n": 9,
                "ancre": "temps-detail",
                "titre": "In, on, at : la position dans le temps"
              },
              "carte": {
                "fr": "samedi (ce samedi-là)",
                "en": "on Saturday"
              }
            }
          ]
        },
        {
          "fr": "qui traverse Santiago, la capitale.",
          "en": "which runs through Santiago, the capital",
          "pts": 1,
          "pourquoi": "Pour un fleuve, which (relatif d'une chose). Un cours d'eau runs through ou flows through une ville : présent simple, car c'est un fait permanent. La capitale, en apposition : Santiago, the capital.",
          "ok": [
            "(which |that )?(runs|running|flows|flowing|crosses|crossing|passes|passing|cuts|cutting|winds|winding|goes|going|snakes|snaking|traverses|traversing|meanders|meandering)( through)? (santiago (the|chile's|its|the country's|the chilean) (chilean )?capital( city)?|santiago the capital( city)? of chile|the (chilean )?capital( city)? santiago|chile's capital( city)? santiago|the capital( city)? of chile santiago)",
            "the river (runs|flows|crosses|passes|cuts|winds|goes|snakes|traverses|meanders)( through)? (santiago (the|chile's|its|the country's|the chilean) (chilean )?capital( city)?|santiago the capital( city)? of chile|the (chilean )?capital( city)? santiago|chile's capital( city)? santiago|the capital( city)? of chile santiago)"
          ],
          "fautes": [
            {
              "re": [
                "who (runs|flows|crosses|passes|cuts|winds|goes|snakes|traverses|meanders)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "who runs through",
              "juste": "which runs through",
              "test": "This comes after a new polluting spill that occurred on Saturday in a tributary of the Mapocho River, who runs through Santiago, the capital.",
              "pourquoi": "Who ne s'emploie que pour une personne. Pour un fleuve, une chose, le relatif sujet est which (ou that).",
              "regle": "Relatif sujet : <b>who</b> (personne), <b>which</b> (chose).",
              "ex": "The river, which flows into the Pacific, is polluted.",
              "exfr": "Le fleuve, qui se jette dans le Pacifique, est pollué.",
              "lecon": {
                "n": 26,
                "ancre": "sujet",
                "titre": "Who, which, that sujets"
              },
              "carte": {
                "fr": "le fleuve, qui…",
                "en": "the river, which…"
              }
            },
            {
              "re": [
                "(which|that) is (crossing|running|flowing|passing|going|cutting|winding|traversing)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "which is crossing Santiago",
              "juste": "which runs through Santiago",
              "test": "This comes after a new polluting spill that occurred on Saturday in a tributary of the Mapocho River, which is crossing Santiago, the capital.",
              "pourquoi": "Le présent continu décrit une action en cours ou passagère. Un fleuve traverse la ville tout le temps : c'est un fait permanent, qui se dit au présent simple (runs, flows, crosses).",
              "regle": "Fait permanent : <b>présent simple</b> (the river runs through the city).",
              "ex": "The Seine flows through Paris.",
              "exfr": "La Seine traverse Paris.",
              "lecon": {
                "n": 1,
                "ancre": "comparaison",
                "titre": "Présent simple ou présent continu"
              },
              "carte": {
                "fr": "le fleuve traverse la ville",
                "en": "the river runs through the city"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "La justice a ordonné l'arrêt de l'activité de la mine, qui [[détient]] 2 % des réserves mondiales de cuivre, « pour une durée de 10 jours consécutifs », a indiqué le ministère de l'Environnement.",
      "cartes": [],
      "aides": [
        {
          "fr": "détenir (posséder)",
          "en": "to hold"
        }
      ],
      "proposition": "The court ordered a halt to operations at the mine, which holds 2% of the world's copper reserves, \"for a period of 10 consecutive days\", the Environment Ministry said.",
      "autres": [
        "The courts ordered the mine, which has 2% of global copper reserves, to halt its activity \"for 10 consecutive days\", according to the Ministry of the Environment."
      ],
      "tests": [
        "The court ordered the suspension of activity at the mine, which accounts for 2 percent of the world's copper reserves, \"for a period of ten consecutive days\", said the Ministry of the Environment.",
        "The Chilean courts have ordered a stop to the mine's operations; the mine, which contains 2% of global copper reserves, must close \"for 10 days in a row\", the Ministry of Environment indicated."
      ],
      "morceaux": [
        {
          "fr": "La justice a ordonné l'arrêt de l'activité de la mine,",
          "en": "The court ordered a halt to operations at the mine",
          "pts": 1.25,
          "pourquoi": "La justice, l'institution qui juge : the court (ou the courts), jamais the justice. Ordonner l'arrêt de quelque chose : to order a halt to (ou the suspension of) ; on peut aussi dire ordered the mine to halt its operations (order + qqn + to). L'activité d'une mine : its operations.",
          "ok": [
            "(the )?(chilean )?(court|courts|judge|judges|tribunal|judiciary|justice system|legal system|environmental court) (has |have |had )?(ordered|demanded|imposed) (a|the) (halt|stop|suspension|shutdown|end|cessation|freeze|halting|stopping|suspending) (to|of|on|in) (the )?((activity|activities|operations|work|production|mining|mining activity|mining activities|mining operations) (at|of|in) the mine|the mine's (activity|activities|operations|work|production|mining|mining activity|mining activities|mining operations)|the mine('s)?( (activity|activities|operations|work|production|mining|mining activity|mining activities|mining operations))?)",
            "(the )?(chilean )?(court|courts|judge|judges|tribunal|judiciary|justice system|legal system|environmental court) (has |have |had )?ordered the mine( [^ ]+)* to (halt|stop|suspend|cease|shut down|close|end|freeze)( its| all)?( (activity|activities|operations|work|production|mining|mining activity|mining activities|mining operations))?",
            "(the )?(chilean )?(court|courts|judge|judges|tribunal|judiciary|justice system|legal system|environmental court) (has |have |had )?ordered the mine's (activity|activities|operations|work|production|mining|mining activity|mining activities|mining operations) to (stop|halt|cease|end|be suspended|be halted|be stopped)",
            "(the )?(chilean )?(court|courts|judge|judges|tribunal|judiciary|justice system|legal system|environmental court) (has |have |had )?ordered (that )?(the mine|the mine's (activity|activities|operations|work|production|mining|mining activity|mining activities|mining operations)|(activity|activities|operations|work|production|mining|mining activity|mining activities|mining operations) at the mine) (be |must be |should be )?(suspended|halted|stopped|shut down|closed)"
          ],
          "fautes": [
            {
              "re": [
                "justice (has |had )?(ordered|demanded|imposed|decided|required)"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "the justice ordered",
              "juste": "the court ordered",
              "test": "The justice ordered a halt to operations at the mine, which holds 2% of the world's copper reserves, \"for a period of 10 consecutive days\", the Environment Ministry said.",
              "pourquoi": "Justice, en anglais, c'est l'idée de justice (to seek justice : demander justice), ou le titre d'un juge (Justice Kagan). L'institution qui rend une décision se dit the court, ou the courts.",
              "regle": "La justice (l'institution) : <b>the court(s)</b>. Justice : l'équité, ou un juge.",
              "ex": "The court ordered the company to pay.",
              "exfr": "La justice a ordonné à l'entreprise de payer.",
              "carte": {
                "fr": "la justice (l'institution)",
                "en": "the court(s)"
              }
            },
            {
              "re": [
                "arrest of",
                "arrested the (mine|activity|activities|operations)"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "the arrest of the activity",
              "juste": "a halt to the activity",
              "test": "The court ordered the arrest of operations at the mine, which holds 2% of the world's copper reserves, \"for a period of 10 consecutive days\", the Environment Ministry said.",
              "pourquoi": "Arrest, c'est l'arrestation d'une personne par la police. L'arrêt d'une activité se dit a halt, a stop ou a suspension.",
              "regle": "L'arrêt (d'une activité) : <b>a halt</b>, <b>a stop</b>. An arrest : une arrestation.",
              "ex": "The strike brought production to a halt.",
              "exfr": "La grève a provoqué l'arrêt de la production.",
              "carte": {
                "fr": "l'arrêt de l'activité",
                "en": "a halt to operations"
              }
            },
            {
              "re": [
                "ordered to (stop|halt|suspend|cease|close|shut|end|freeze)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "ordered to stop the activity",
              "juste": "ordered the mine to stop its activity",
              "test": "The court ordered to halt operations at the mine, which holds 2% of the world's copper reserves, \"for a period of 10 consecutive days\", the Environment Ministry said.",
              "pourquoi": "Order + to + verbe a besoin de la personne ou de la chose qui doit obéir : ordered the mine to halt. Sans elle, il faut un nom : ordered a halt to operations.",
              "regle": "Ordonner de faire : <b>order + qqn / qqch + to + verbe</b>, ou <b>order + nom</b>.",
              "ex": "The judge ordered the firm to stop work.",
              "exfr": "Le juge a ordonné à l'entreprise d'arrêter les travaux.",
              "carte": {
                "fr": "ordonner à qqn de faire qqch",
                "en": "to order sb to do sth"
              }
            }
          ]
        },
        {
          "fr": "qui détient 2 % des réserves mondiales de cuivre,",
          "en": "which holds 2% of the world's copper reserves",
          "pts": 1,
          "pourquoi": "Pour une chose (la mine), le relatif est which. Détenir une part de quelque chose : to hold (ou to have, to account for). 2 % se dit 2 percent, sans s. Les réserves mondiales : the world's reserves, ou global reserves.",
          "ok": [
            "(which |that )?(holds|has|contains|accounts for|represents|possesses|is home to|boasts|sits on|holding|containing|accounting for|with) (some |about |around |nearly |roughly )?2 percent of ((the )?(world's|global|world|worldwide|planet's|earth's) (known )?(copper reserves|reserves of copper)|(the |all )?(known )?(copper reserves|reserves of copper) (in the world|worldwide|globally|on earth|on the planet))"
          ],
          "fautes": [
            {
              "re": [
                "detains",
                "detain",
                "detained",
                "detaining"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "which detains 2%",
              "juste": "which holds 2%",
              "test": "The court ordered a halt to operations at the mine, which detains 2% of the world's copper reserves, \"for a period of 10 consecutive days\", the Environment Ministry said.",
              "pourquoi": "To detain est un faux ami : c'est retenir quelqu'un, le garder en détention (the police detained two suspects). Détenir une part, une réserve, se dit to hold, to have ou to own.",
              "regle": "Détenir (posséder) : <b>to hold</b>, <b>to own</b>. To detain : placer en détention.",
              "ex": "The state holds 51% of the company.",
              "exfr": "L'État détient 51 % de l'entreprise.",
              "carte": {
                "fr": "détenir (une part)",
                "en": "to hold"
              }
            },
            {
              "re": [
                "who (holds|has|contains|accounts|represents|possesses|is home)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "the mine, who holds",
              "juste": "the mine, which holds",
              "test": "The court ordered a halt to operations at the mine, who holds 2% of the world's copper reserves, \"for a period of 10 consecutive days\", the Environment Ministry said.",
              "pourquoi": "Who ne s'emploie que pour une personne. La mine est une chose : le relatif sujet est which.",
              "regle": "Relatif sujet : <b>which</b> pour une chose, <b>who</b> pour une personne.",
              "ex": "The mine, which opened in 1986, employs 3,000 people.",
              "exfr": "La mine, qui a ouvert en 1986, emploie 3 000 personnes.",
              "lecon": {
                "n": 26,
                "ancre": "sujet",
                "titre": "Who, which, that sujets"
              },
              "carte": {
                "fr": "la mine, qui…",
                "en": "the mine, which…"
              }
            },
            {
              "re": [
                "2 percents"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "2 percents",
              "juste": "2 percent",
              "test": "The court ordered a halt to operations at the mine, which holds 2 percents of the world's copper reserves, \"for a period of 10 consecutive days\", the Environment Ministry said.",
              "pourquoi": "Percent reste invariable après un nombre, comme hundred ou thousand : 2 percent, 40 percent.",
              "regle": "Nombre + <b>percent</b>, sans s.",
              "ex": "Copper prices rose by 3 percent.",
              "exfr": "Le prix du cuivre a augmenté de 3 %.",
              "lecon": {
                "n": 11,
                "ancre": "contexte-economique",
                "titre": "Les nombres dans l'économie"
              },
              "carte": {
                "fr": "2 %",
                "en": "2 percent (sans s)"
              }
            },
            {
              "re": [
                "worldly",
                "mondial",
                "mondiales",
                "mundial",
                "mundane"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "the worldly reserves",
              "juste": "the world's reserves",
              "test": "The court ordered a halt to operations at the mine, which holds 2% of the worldly copper reserves, \"for a period of 10 consecutive days\", the Environment Ministry said.",
              "pourquoi": "Worldly veut dire « matériel, terrestre » ou « qui a l'expérience du monde » (worldly goods : les biens de ce monde). Mondial se dit global, ou se rend par le génitif the world's.",
              "regle": "Mondial : <b>global</b>, <b>the world's</b>, <b>world</b> (world trade).",
              "ex": "Chile produces a quarter of the world's copper.",
              "exfr": "Le Chili produit un quart du cuivre mondial.",
              "carte": {
                "fr": "les réserves mondiales",
                "en": "the world's reserves, global reserves"
              }
            }
          ]
        },
        {
          "fr": "« pour une durée de 10 jours consécutifs »,",
          "en": "\"for a period of 10 consecutive days\"",
          "pts": 1,
          "pourquoi": "Une durée s'introduit par for (for ten days). Une durée de : a period of. Consécutifs : consecutive, adjectif placé devant le nom et invariable ; on dit aussi for 10 days in a row.",
          "ok": [
            "(for|over) (a period of |a duration of |a term of |a total of |a span of )?10 (consecutive|straight|successive|uninterrupted) days",
            "(for|over) (a period of )?10 days (in a row|running|straight|without interruption)"
          ],
          "fautes": [
            {
              "re": [
                "during (a period of |a duration of |a term of )?10"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "during 10 consecutive days",
              "juste": "for 10 consecutive days",
              "test": "The court ordered a halt to operations at the mine, which holds 2% of the world's copper reserves, \"during 10 consecutive days\", the Environment Ministry said.",
              "pourquoi": "During répond à « quand ? » et se place devant un nom d'événement ou de période (during the strike). Pour dire combien de temps dure une chose, devant un nombre, l'anglais emploie for.",
              "regle": "Durée chiffrée : <b>for</b> + nombre (for ten days). During + événement.",
              "ex": "The plant was shut for two weeks.",
              "exfr": "L'usine a été fermée pendant deux semaines.",
              "lecon": {
                "n": 9,
                "ancre": "cas-speciaux",
                "titre": "During, for, while : la durée"
              },
              "carte": {
                "fr": "pendant dix jours",
                "en": "for ten days"
              }
            },
            {
              "re": [
                "10 days (consecutive|successive|consecutives|successives)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "10 days consecutive",
              "juste": "10 consecutive days",
              "test": "The court ordered a halt to operations at the mine, which holds 2% of the world's copper reserves, \"for a period of 10 days consecutive\", the Environment Ministry said.",
              "pourquoi": "L'adjectif anglais se place devant le nom : 10 consecutive days. Le placer après, comme en français, est un calque.",
              "regle": "Adjectif <b>devant le nom</b> : ten consecutive days.",
              "ex": "It rained for five consecutive days.",
              "exfr": "Il a plu cinq jours consécutifs.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "dix jours consécutifs",
                "en": "ten consecutive days"
              }
            },
            {
              "re": [
                "(consecutives|successives) days"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "10 consecutives days",
              "juste": "10 consecutive days",
              "test": "The court ordered a halt to operations at the mine, which holds 2% of the world's copper reserves, \"for a period of 10 consecutives days\", the Environment Ministry said.",
              "pourquoi": "Un adjectif anglais ne prend jamais de s, même devant un nom pluriel : consecutive days.",
              "regle": "Adjectif <b>invariable</b> : consecutive days.",
              "ex": "Prices fell for three consecutive months.",
              "exfr": "Les prix ont baissé trois mois consécutifs.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "consécutifs",
                "en": "consecutive (sans s)"
              }
            }
          ]
        },
        {
          "fr": "a indiqué le ministère de l'Environnement.",
          "en": "the Environment Ministry said",
          "pts": 0.75,
          "pourquoi": "Après une citation, l'anglais dit the Environment Ministry said (ou said the Environment Ministry, ou according to the Ministry of the Environment). Indiquer, au sens de déclarer : to say, to state. Le ministère : the ministry.",
          "ok": [
            "(the )?(chilean )?(environment ministry|ministry of (the )?environment|environmental ministry|ministry for the environment) (has |had )?(said|stated|announced|indicated|reported|explained|confirmed|specified|noted|added)",
            "(said|stated|announced|indicated|reported|explained|confirmed|specified|noted|added) (the )?(chilean )?(environment ministry|ministry of (the )?environment|environmental ministry|ministry for the environment)",
            "according to (the )?(chilean )?(environment ministry|ministry of (the )?environment|environmental ministry|ministry for the environment)"
          ],
          "fautes": [
            {
              "re": [
                "(has|had) (said|stated|announced|indicated|reported|explained|confirmed|specified|noted|added) the"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "has indicated the ministry",
              "juste": "the ministry said",
              "test": "The court ordered a halt to operations at the mine, which holds 2% of the world's copper reserves, \"for a period of 10 consecutive days\", has indicated the Environment Ministry.",
              "pourquoi": "Après une citation, l'inversion (said the ministry) n'est possible qu'avec un verbe simple au prétérit. Avec un auxiliaire, has indicated the ministry est impossible : on écrit the ministry said, ou said the ministry.",
              "regle": "Après une citation : <b>the ministry said</b> ou <b>said the ministry</b>, jamais has said the ministry.",
              "ex": "\"We will appeal,\" the company said.",
              "exfr": "« Nous ferons appel », a indiqué l'entreprise.",
              "lecon": {
                "n": 8,
                "ancre": "inversion",
                "titre": "L'inversion"
              },
              "carte": {
                "fr": "a indiqué le ministère",
                "en": "the ministry said"
              }
            },
            {
              "re": [
                "(environment|environmental) minister",
                "minister (of|for) (the )?environment"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "the Environment Minister",
              "juste": "the Environment Ministry",
              "test": "The court ordered a halt to operations at the mine, which holds 2% of the world's copper reserves, \"for a period of 10 consecutive days\", the Environment Minister said.",
              "pourquoi": "A minister est une personne, le ou la ministre. Le ministère, l'administration, se dit a ministry (ou a department).",
              "regle": "Le ministère : <b>the ministry</b>. Le ministre : the minister.",
              "ex": "The Health Ministry issued a warning.",
              "exfr": "Le ministère de la Santé a lancé une alerte.",
              "carte": {
                "fr": "le ministère",
                "en": "the ministry (minister = le ministre)"
              }
            },
            {
              "re": [
                "environnement",
                "environement"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "Environnement",
              "juste": "Environment",
              "test": "The court ordered a halt to operations at the mine, which holds 2% of the world's copper reserves, \"for a period of 10 consecutive days\", the Environnement Ministry said.",
              "pourquoi": "En anglais, environment s'écrit sans double n et sans e après le n : en-vi-ron-ment.",
              "regle": "L'environnement : <b>the environment</b>.",
              "ex": "Protecting the environment costs money.",
              "exfr": "Protéger l'environnement coûte cher.",
              "carte": {
                "fr": "l'environnement",
                "en": "the environment"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "Selon l'entreprise, une accumulation exceptionnelle de neige dans les Andes, suivie d'un [[dégel brutal]], a surchargé les [[bassins]] contenant des solutions acides riches en cuivre.",
      "cartes": [],
      "aides": [
        {
          "fr": "un dégel brutal",
          "en": "a sudden thaw"
        },
        {
          "fr": "les bassins (de rétention)",
          "en": "the ponds"
        }
      ],
      "proposition": "According to the company, an exceptional build-up of snow in the Andes, followed by a sudden thaw, overwhelmed the ponds containing copper-rich acid solutions.",
      "autres": [
        "The company said that an unusual accumulation of snow in the Andes, followed by an abrupt thaw, had overloaded the ponds holding acidic solutions rich in copper."
      ],
      "tests": [
        "According to the firm, exceptionally heavy snow accumulation in the Andes, then a sudden thaw, overloaded the basins that contained acidic copper-rich solutions.",
        "According to Anglo American, an extraordinary amount of snow in the Andes followed by a rapid thaw overflowed the pools which held acid solutions high in copper."
      ],
      "morceaux": [
        {
          "fr": "Selon l'entreprise,",
          "en": "According to the company",
          "pts": 0.75,
          "pourquoi": "Selon (d'après ce que dit quelqu'un) : according to. L'entreprise : the company (ou the firm, the group). On peut aussi finir la phrase par the company said.",
          "ok": [
            "according to (the|this) (company|firm|group|miner|mining company|mining group|operator)",
            "according to anglo american",
            "(the company|the firm|the group|the miner|anglo american) (said|says|explained|explains|claims|claimed|stated|states|argued|argues|maintains|maintained)"
          ],
          "fautes": [
            {
              "re": [
                "according (the|of|with|at|after)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "according the company",
              "juste": "according to the company",
              "test": "According the company, an exceptional build-up of snow in the Andes, followed by a sudden thaw, overwhelmed the ponds containing copper-rich acid solutions.",
              "pourquoi": "According ne s'emploie jamais seul devant un nom : la locution est according to, avec to.",
              "regle": "Selon : <b>according to</b> + nom.",
              "ex": "According to the police, nobody was injured.",
              "exfr": "Selon la police, personne n'a été blessé.",
              "carte": {
                "fr": "selon qqn",
                "en": "according to sb"
              }
            },
            {
              "re": [
                "(following|after|along|by) the (company|firm|group|enterprise)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "following the company",
              "juste": "according to the company",
              "test": "Following the company, an exceptional build-up of snow in the Andes, followed by a sudden thaw, overwhelmed the ponds containing copper-rich acid solutions.",
              "pourquoi": "Following veut dire « après » ou « à la suite de » (following the spill : après le déversement), pas « selon ». Pour rapporter ce que dit quelqu'un : according to.",
              "regle": "Selon : <b>according to</b>. Following : à la suite de.",
              "ex": "According to the report, the dam was full.",
              "exfr": "Selon le rapport, le barrage était plein.",
              "carte": {
                "fr": "selon l'entreprise",
                "en": "according to the company"
              }
            },
            {
              "re": [
                "the enterprise"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "the enterprise",
              "juste": "the company",
              "test": "According to the enterprise, an exceptional build-up of snow in the Andes, followed by a sudden thaw, overwhelmed the ponds containing copper-rich acid solutions.",
              "pourquoi": "Enterprise, en anglais, désigne surtout l'esprit d'entreprise ou une entreprise au sens de projet (a risky enterprise). Une société, un groupe se dit a company ou a firm.",
              "regle": "Une entreprise (une société) : <b>a company</b>, <b>a firm</b>.",
              "ex": "The company employs 15,000 people in Chile.",
              "exfr": "L'entreprise emploie 15 000 personnes au Chili.",
              "carte": {
                "fr": "une entreprise (une société)",
                "en": "a company, a firm"
              }
            }
          ]
        },
        {
          "fr": "une accumulation exceptionnelle de neige dans les Andes,",
          "en": "an exceptional build-up of snow in the Andes",
          "pts": 1,
          "pourquoi": "Une accumulation : an accumulation ou a build-up, avec an devant une voyelle. L'adjectif (exceptional) passe devant le nom. Snow, indénombrable pris dans un sens général, n'a pas d'article ; les chaînes de montagnes, si : the Andes.",
          "ok": [
            "(an |a )?(exceptional|unusual|unprecedented|extraordinary|abnormal|record|exceptionally (large|heavy|high|big)|unusually (large|heavy|high|big)|extremely (large|heavy)) (accumulation|build up|buildup|amount|quantity|volume|accumulations|pile up) of snow (in|on|across|over) the andes",
            "(an |a )?(exceptional|unusual|unprecedented|extraordinary|abnormal|record|exceptionally (large|heavy|high|big)|unusually (large|heavy|high|big)|extremely (large|heavy)) (snow accumulation|snow build up|snow buildup|snowfall|snowfalls|snowpack|accumulation of snow) (in|on|across|over) the andes"
          ],
          "fautes": [
            {
              "re": [
                "(accumulation|build up|buildup|amount|quantity|volume|accumulations|pile up) (exceptional|unusual|extraordinary|unprecedented|abnormal)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "an accumulation exceptional",
              "juste": "an exceptional accumulation",
              "test": "According to the company, a build-up exceptional of snow in the Andes, followed by a sudden thaw, overwhelmed the ponds containing copper-rich acid solutions.",
              "pourquoi": "L'adjectif anglais se place devant le nom qu'il qualifie : an exceptional accumulation.",
              "regle": "Adjectif <b>devant le nom</b> : an exceptional accumulation.",
              "ex": "It was an exceptional winter.",
              "exfr": "Ce fut un hiver exceptionnel.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "une accumulation exceptionnelle",
                "en": "an exceptional accumulation"
              }
            },
            {
              "re": [
                "(accumulation|build up|buildup|amount|quantity|volume|accumulations|pile up) of the snow"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "of the snow",
              "juste": "of snow",
              "test": "According to the company, an exceptional build-up of the snow in the Andes, followed by a sudden thaw, overwhelmed the ponds containing copper-rich acid solutions.",
              "pourquoi": "Snow est ici pris dans un sens général (de la neige, en grande quantité) : un indénombrable employé en général ne prend pas d'article en anglais. The snow désignerait une neige précise, déjà mentionnée.",
              "regle": "Indénombrable pris en général : <b>pas d'article</b> (snow, water, copper).",
              "ex": "Snow covered the mountains.",
              "exfr": "La neige recouvrait les montagnes.",
              "lecon": {
                "n": 4,
                "ancre": "zero-article",
                "titre": "L'article zéro"
              },
              "carte": {
                "fr": "de la neige (en général)",
                "en": "snow (sans the)"
              }
            },
            {
              "re": [
                "(in|on|across|over) andes"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "in Andes",
              "juste": "in the Andes",
              "test": "According to the company, an exceptional build-up of snow in Andes, followed by a sudden thaw, overwhelmed the ponds containing copper-rich acid solutions.",
              "pourquoi": "Les noms de chaînes de montagnes prennent toujours the en anglais : the Andes, the Alps, the Rockies, comme les fleuves (the Mapocho).",
              "regle": "Chaînes de montagnes, fleuves : <b>the</b> (the Andes, the Thames).",
              "ex": "The mine lies high in the Andes.",
              "exfr": "La mine se trouve haut dans les Andes.",
              "lecon": {
                "n": 4,
                "ancre": "the",
                "titre": "L'article défini the"
              },
              "carte": {
                "fr": "les Andes",
                "en": "the Andes"
              }
            },
            {
              "re": [
                "a (exceptional|unusual|unprecedented|extraordinary|abnormal|accumulation|exceptionally|unusually|extremely)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "a exceptional",
              "juste": "an exceptional",
              "test": "According to the company, a exceptional build-up of snow in the Andes, followed by a sudden thaw, overwhelmed the ponds containing copper-rich acid solutions.",
              "pourquoi": "Devant un mot qui commence par un son voyelle, l'article indéfini devient an : an exceptional, an unusual, an accumulation.",
              "regle": "<b>An</b> devant un son voyelle (an exceptional), <b>a</b> devant un son consonne (a sudden).",
              "ex": "It was an unusual winter.",
              "exfr": "Ce fut un hiver inhabituel.",
              "lecon": {
                "n": 4,
                "ancre": "a-an",
                "titre": "A ou an"
              },
              "carte": {
                "fr": "une accumulation",
                "en": "an accumulation"
              }
            }
          ]
        },
        {
          "fr": "suivie d'un dégel brutal,",
          "en": "followed by a sudden thaw",
          "pts": 1,
          "pourquoi": "Suivi de : followed by, car c'est un participe passif et le complément d'agent se dit by. Un dégel : a thaw. Brutal, pour un phénomène naturel, se dit sudden ou abrupt (soudain).",
          "ok": [
            "(followed by|and then|then|and by|before) (a |an )?(sudden|abrupt|rapid|swift|quick|violent|fast|severe|sharp) (thaw|thawing|melt|melting|snowmelt|melting of the snow)"
          ],
          "fautes": [
            {
              "re": [
                "(followed|follow|follows) (of|from|after|with)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "followed of a sudden thaw",
              "juste": "followed by a sudden thaw",
              "test": "According to the company, an exceptional build-up of snow in the Andes, followed of a sudden thaw, overwhelmed the ponds containing copper-rich acid solutions.",
              "pourquoi": "Suivi de est un participe passif : en anglais, celui qui fait l'action (ici le dégel, qui suit) est introduit par by, jamais par of.",
              "regle": "Passif : <b>followed by</b>, <b>caused by</b>, <b>owned by</b>.",
              "ex": "The storm was followed by floods.",
              "exfr": "La tempête a été suivie d'inondations.",
              "lecon": {
                "n": 25,
                "ancre": "agent-by",
                "titre": "Le complément d'agent : by"
              },
              "carte": {
                "fr": "suivi de",
                "en": "followed by"
              }
            },
            {
              "re": [
                "brutal (thaw|thawing|melt|melting|snowmelt|melting of the snow)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "a brutal thaw",
              "juste": "a sudden thaw",
              "test": "According to the company, an exceptional build-up of snow in the Andes, followed by a brutal thaw, overwhelmed the ponds containing copper-rich acid solutions.",
              "pourquoi": "Brutal, en anglais, veut dire « cruel, d'une grande violence » (a brutal attack, a brutal regime). Pour un changement de temps soudain, l'anglais dit sudden ou abrupt.",
              "regle": "Brutal (soudain) : <b>sudden</b>, <b>abrupt</b>. Brutal : cruel, violent.",
              "ex": "A sudden drop in temperature froze the roads.",
              "exfr": "Une baisse brutale des températures a gelé les routes.",
              "carte": {
                "fr": "brutal (soudain)",
                "en": "sudden, abrupt"
              }
            },
            {
              "re": [
                "defrost",
                "defrosting",
                "unfreeze",
                "unfreezing",
                "unfrozen",
                "degel",
                "ungel",
                "defreezing",
                "unfreezed",
                "unfroze"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "a sudden defrost",
              "juste": "a sudden thaw",
              "test": "According to the company, an exceptional build-up of snow in the Andes, followed by a sudden defrost, overwhelmed the ponds containing copper-rich acid solutions.",
              "pourquoi": "To defrost se dit d'un congélateur ou d'un plat surgelé qu'on décongèle. Quand la neige et la glace fondent sous l'effet de la chaleur, on parle d'a thaw (to thaw : dégeler).",
              "regle": "Le dégel : <b>a thaw</b>. To defrost : décongeler.",
              "ex": "The spring thaw swells the rivers.",
              "exfr": "Le dégel du printemps fait gonfler les rivières.",
              "carte": {
                "fr": "le dégel",
                "en": "a thaw"
              }
            }
          ]
        },
        {
          "fr": "a surchargé les bassins",
          "en": "overwhelmed the ponds",
          "pts": 0.75,
          "pourquoi": "Surcharger un bassin, c'est y verser plus qu'il ne peut contenir : to overwhelm ou to overload. Les bassins d'une mine : the ponds. Prétérit (overwhelmed) : l'entreprise raconte une suite d'événements passés.",
          "ok": [
            "(had )?(overloaded|overwhelmed|overfilled|overburdened|swamped|flooded|overtopped|overflowed|filled beyond capacity|exceeded the capacity of) (the )?(ponds|basins|pools|reservoirs|tanks|pits|lagoons|(settling|storage|containment|holding|tailings|retention) (ponds|basins|pools))",
            "(caused|forced) (the )?(ponds|basins|pools|reservoirs|tanks|pits|lagoons|(settling|storage|containment|holding|tailings|retention) (ponds|basins|pools))( [^ ]+)* to (overflow|flood|spill over)"
          ],
          "fautes": [
            {
              "re": [
                "overcharged",
                "overcharge",
                "overcharging"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "overcharged the ponds",
              "juste": "overwhelmed the ponds",
              "test": "According to the company, an exceptional build-up of snow in the Andes, followed by a sudden thaw, overcharged the ponds containing copper-rich acid solutions.",
              "pourquoi": "To overcharge veut dire « faire payer trop cher » (the shop overcharged me : le magasin m'a fait payer trop). Surcharger un bassin d'eau se dit to overload ou to overwhelm.",
              "regle": "Surcharger (un bassin, un réseau) : <b>to overload</b>, <b>to overwhelm</b>. To overcharge : faire payer trop.",
              "ex": "Heavy rain overwhelmed the drains.",
              "exfr": "De fortes pluies ont surchargé les égouts.",
              "carte": {
                "fr": "surcharger (un bassin)",
                "en": "to overload, to overwhelm"
              }
            },
            {
              "re": [
                "surcharged",
                "surcharge",
                "surcharging"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "surcharged the ponds",
              "juste": "overwhelmed the ponds",
              "test": "According to the company, an exceptional build-up of snow in the Andes, followed by a sudden thaw, surcharged the ponds containing copper-rich acid solutions.",
              "pourquoi": "A surcharge, en anglais, est un supplément à payer (a fuel surcharge : une surtaxe carburant). Le verbe ne veut jamais dire « surcharger » un bassin : on dit to overload.",
              "regle": "Surcharger : <b>to overload</b>. A surcharge : un supplément de prix.",
              "ex": "The network was overloaded.",
              "exfr": "Le réseau était surchargé.",
              "carte": {
                "fr": "surcharger",
                "en": "to overload"
              }
            },
            {
              "re": [
                "has (overloaded|overwhelmed|overfilled|overburdened|swamped|flooded|overtopped|overflowed|surcharged|overcharged)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "has overwhelmed the ponds",
              "juste": "overwhelmed the ponds",
              "test": "According to the company, an exceptional build-up of snow in the Andes, followed by a sudden thaw, has overwhelmed the ponds containing copper-rich acid solutions.",
              "pourquoi": "L'entreprise raconte une suite d'événements passés et terminés (la neige, puis le dégel, puis les bassins débordés, avant le déversement de samedi) : c'est un récit, au prétérit. Le present perfect ne raconte pas un enchaînement passé.",
              "regle": "Récit d'événements passés : <b>prétérit</b> (overwhelmed).",
              "ex": "The snow melted and flooded the valley.",
              "exfr": "La neige a fondu et a inondé la vallée.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present perfect ou prétérit"
              },
              "carte": {
                "fr": "a surchargé (récit)",
                "en": "overwhelmed"
              }
            }
          ]
        },
        {
          "fr": "contenant des solutions acides riches en cuivre.",
          "en": "containing copper-rich acid solutions",
          "pts": 0.5,
          "pourquoi": "Contenant : containing (ou that held). Riche en : rich in, ou l'adjectif composé copper-rich placé devant le nom. Acide : acid ou acidic, invariable et devant le nom. Des : pas d'article au pluriel.",
          "ok": [
            "(containing|holding|storing|filled with|full of|with|that (contain|contained|held|hold|stored|store)|which (contain|contained|held|hold|stored|store)) (copper rich|copper laden|copper bearing) (acid|acidic) (solutions|liquids|liquid|solution|fluids)",
            "(containing|holding|storing|filled with|full of|with|that (contain|contained|held|hold|stored|store)|which (contain|contained|held|hold|stored|store)) (acid|acidic) (solutions|liquids|solution|liquid|fluids) (rich in|high in|loaded with|laden with|full of|containing|with a high content of) copper",
            "(containing|holding|storing|filled with|full of|with|that (contain|contained|held|hold|stored|store)|which (contain|contained|held|hold|stored|store)) (acid|acidic) copper (solutions|liquids)",
            "(containing|holding|storing|filled with|full of|with|that (contain|contained|held|hold|stored|store)|which (contain|contained|held|hold|stored|store)) (acid|acidic) (copper rich|copper laden|copper bearing) (solutions|liquids|liquid|solution|fluids)"
          ],
          "fautes": [
            {
              "re": [
                "rich of"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "rich of copper",
              "juste": "rich in copper",
              "test": "According to the company, an exceptional build-up of snow in the Andes, followed by a sudden thaw, overwhelmed the ponds containing acid solutions rich of copper.",
              "pourquoi": "Riche en se construit avec in : rich in copper, rich in vitamins. Rich of est un calque du « de ».",
              "regle": "Riche en : <b>rich in</b>.",
              "ex": "Chile is rich in copper and lithium.",
              "exfr": "Le Chili est riche en cuivre et en lithium.",
              "carte": {
                "fr": "riche en",
                "en": "rich in"
              }
            },
            {
              "re": [
                "acids (solutions|liquids|liquid|solution|fluids)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "acids solutions",
              "juste": "acid solutions",
              "test": "According to the company, an exceptional build-up of snow in the Andes, followed by a sudden thaw, overwhelmed the ponds containing copper-rich acids solutions.",
              "pourquoi": "Devant un nom, acid joue le rôle d'un adjectif : il ne prend pas de s, même si le nom est au pluriel (acid solutions, comme acid rain).",
              "regle": "Adjectif <b>invariable</b> : acid solutions.",
              "ex": "Acid rain damaged the forests.",
              "exfr": "Les pluies acides ont abîmé les forêts.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "des solutions acides",
                "en": "acid solutions (sans s)"
              }
            },
            {
              "re": [
                "(solutions|liquids|fluids) (acid|acidic|acids)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "solutions acid",
              "juste": "acid solutions",
              "test": "According to the company, an exceptional build-up of snow in the Andes, followed by a sudden thaw, overwhelmed the ponds containing solutions acid rich in copper.",
              "pourquoi": "L'adjectif anglais se place devant le nom : acid solutions. Le placer après, comme en français, est un calque.",
              "regle": "Adjectif <b>devant le nom</b> : acid solutions.",
              "ex": "The mine uses acid solutions to extract copper.",
              "exfr": "La mine utilise des solutions acides pour extraire le cuivre.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "des solutions acides",
                "en": "acid solutions"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "La situation s'est aggravée lorsqu'une [[panne électrique]] a paralysé les pompes de l'installation et provoqué le déversement d'une partie de ces solutions dans le ruisseau San Francisco.",
      "cartes": [],
      "aides": [
        {
          "fr": "une panne électrique",
          "en": "a power outage"
        }
      ],
      "proposition": "The situation worsened when a power outage crippled the facility's pumps and caused some of these solutions to spill into the San Francisco stream.",
      "autres": [
        "Things got worse when a power cut paralyzed the pumps at the site and led to part of these solutions being discharged into the San Francisco creek."
      ],
      "tests": [
        "The situation deteriorated when a blackout knocked out the plant's pumps and triggered the spillage of some of these solutions into the San Francisco Creek.",
        "The situation got worse when an electrical failure disabled the pumps of the facility and caused a portion of these solutions to leak into the San Francisco stream."
      ],
      "morceaux": [
        {
          "fr": "La situation s'est aggravée",
          "en": "The situation worsened",
          "pts": 0.75,
          "pourquoi": "S'aggraver : to worsen, to deteriorate ou to get worse, sans pronom réfléchi (le « se » français ne se traduit pas). Prétérit (worsened) : le fait est passé, et il se produit en même temps que la panne (when).",
          "ok": [
            "(the )?situation (worsened|deteriorated|got worse|became worse|grew worse|escalated|was aggravated|was made worse|took a turn for the worse|deteriorated further|got even worse|became even worse|grew even worse|was worsened)",
            "(things|matters) (got|became|grew|turned) (even )?worse",
            "(things|matters) (worsened|deteriorated)"
          ],
          "fautes": [
            {
              "re": [
                "situation (has |had )?aggravated( itself)?"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "the situation aggravated",
              "juste": "the situation worsened",
              "test": "The situation aggravated when a power outage crippled the facility's pumps and caused some of these solutions to spill into the San Francisco stream.",
              "pourquoi": "To aggravate a besoin d'un complément : on aggrave quelque chose (the drought aggravated the crisis). Il ne peut pas dire qu'une situation s'aggrave toute seule ; pour cela, l'anglais dit to worsen, to deteriorate ou to get worse.",
              "regle": "S'aggraver : <b>to worsen</b>, <b>to get worse</b>. To aggravate sth : aggraver qqch.",
              "ex": "The crisis worsened in the summer.",
              "exfr": "La crise s'est aggravée pendant l'été.",
              "carte": {
                "fr": "s'aggraver",
                "en": "to worsen, to get worse"
              }
            },
            {
              "re": [
                "(worsened|deteriorated|degraded|worsen|deteriorate|degrade) itself"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "the situation worsened itself",
              "juste": "the situation worsened",
              "test": "The situation worsened itself when a power outage crippled the facility's pumps and caused some of these solutions to spill into the San Francisco stream.",
              "pourquoi": "Le verbe pronominal français (s'aggraver) ne se calque pas : to worsen et to deteriorate s'emploient seuls, sans itself.",
              "regle": "S'aggraver : <b>to worsen</b> (sans itself).",
              "ex": "His health deteriorated quickly.",
              "exfr": "Sa santé s'est rapidement dégradée.",
              "carte": {
                "fr": "se détériorer",
                "en": "to deteriorate (sans itself)"
              }
            },
            {
              "re": [
                "situation has (worsened|deteriorated|got worse|gotten worse|become worse|grown worse|escalated|been aggravated)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "the situation has worsened",
              "juste": "the situation worsened",
              "test": "The situation has worsened when a power outage crippled the facility's pumps and caused some of these solutions to spill into the San Francisco stream.",
              "pourquoi": "La phrase raconte un moment passé précis, celui de la panne (when a power outage crippled…). Le present perfect ne s'emploie pas avec un moment passé défini : il faut le prétérit.",
              "regle": "Fait passé situé par when + prétérit : <b>prétérit</b> (it worsened when…).",
              "ex": "Prices rose when the mine closed.",
              "exfr": "Les prix ont augmenté lorsque la mine a fermé.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present perfect ou prétérit"
              },
              "carte": {
                "fr": "la situation s'est aggravée lorsque…",
                "en": "the situation worsened when…"
              }
            },
            {
              "re": [
                "situation had (worsened|deteriorated|got worse|gotten worse|become worse|grown worse|escalated|been aggravated)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "the situation had worsened when",
              "juste": "the situation worsened when",
              "test": "The situation had worsened when a power outage crippled the facility's pumps and caused some of these solutions to spill into the San Francisco stream.",
              "pourquoi": "Avec le past perfect, had worsened when… voudrait dire que la situation s'était déjà aggravée avant la panne. Or c'est la panne qui l'aggrave : les deux faits sont simultanés, donc au prétérit tous les deux.",
              "regle": "Deux faits passés simultanés : <b>prétérit + when + prétérit</b>. Past perfect : fait antérieur.",
              "ex": "When the pumps stopped, the ponds overflowed.",
              "exfr": "Lorsque les pompes se sont arrêtées, les bassins ont débordé.",
              "lecon": {
                "n": 16,
                "ancre": "comparaison",
                "titre": "Past perfect ou prétérit"
              },
              "carte": {
                "fr": "s'aggraver lorsque (au même moment)",
                "en": "worsened when"
              }
            }
          ]
        },
        {
          "fr": "lorsqu'une panne électrique a paralysé les pompes de l'installation",
          "en": "when a power outage crippled the facility's pumps",
          "pts": 1.25,
          "pourquoi": "Lorsque : when (ou as). Une panne de courant : a power outage (ou a power cut, a blackout). Paralyser des machines : to cripple, to paralyze, to knock out. L'installation, le site industriel : the facility ; ses pompes : the facility's pumps ou the pumps at the facility.",
          "ok": [
            "(when|as) (a |an )?(power outage|power cut|power failure|blackout|electrical failure|electrical outage|electricity outage|electricity failure|electrical fault|electricity cut|outage|electrical blackout) (paralyzed|paralysed|crippled|disabled|knocked out|shut down|stopped|halted|immobilized|put out of action|took out|brought down|froze|disrupted|incapacitated|put out of service|cut off) (the )?((facility's|site's|plant's|installation's|mine's|complex's|facilities') pumps|pumps (at|of|in|on) the (facility|site|plant|installation|mine|complex|premises)|(facility|site|plant|mine) pumps)"
          ],
          "fautes": [
            {
              "re": [
                "panne",
                "pannes"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "an electric panne",
              "juste": "a power outage",
              "test": "The situation worsened when an electric panne crippled the facility's pumps and caused some of these solutions to spill into the San Francisco stream.",
              "pourquoi": "Panne est un mot français. Une panne de courant se dit a power outage, a power cut (anglais britannique) ou a blackout ; une voiture en panne, a car that has broken down.",
              "regle": "Une panne de courant : <b>a power outage</b>, <b>a power cut</b>.",
              "ex": "A power cut plunged the city into darkness.",
              "exfr": "Une panne de courant a plongé la ville dans le noir.",
              "carte": {
                "fr": "une panne électrique",
                "en": "a power outage"
              }
            },
            {
              "re": [
                "(electric|electrical|electricity) breakdown"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "an electrical breakdown",
              "juste": "a power outage",
              "test": "The situation worsened when an electrical breakdown crippled the facility's pumps and caused some of these solutions to spill into the San Francisco stream.",
              "pourquoi": "Breakdown se dit d'une machine ou d'une voiture qui tombe en panne (a car breakdown). Quand c'est le courant qui manque, l'anglais parle d'a power outage, a power cut ou a power failure.",
              "regle": "Panne de courant : <b>a power outage / cut / failure</b>. A breakdown : une panne de machine.",
              "ex": "The outage lasted six hours.",
              "exfr": "La panne de courant a duré six heures.",
              "carte": {
                "fr": "une panne de courant",
                "en": "a power outage"
              }
            },
            {
              "re": [
                "a (electric|electrical|electricity|outage)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "a electrical failure",
              "juste": "an electrical failure",
              "test": "The situation worsened when a electrical failure crippled the facility's pumps and caused some of these solutions to spill into the San Francisco stream.",
              "pourquoi": "Devant un mot qui commence par un son voyelle, l'article indéfini devient an : an electrical failure, an outage.",
              "regle": "<b>An</b> devant un son voyelle (an outage), <b>a</b> devant un son consonne (a power cut).",
              "ex": "An outage hit the region.",
              "exfr": "Une panne a touché la région.",
              "lecon": {
                "n": 4,
                "ancre": "a-an",
                "titre": "A ou an"
              },
              "carte": {
                "fr": "une panne",
                "en": "an outage"
              }
            }
          ]
        },
        {
          "fr": "et provoqué le déversement d'une partie de ces solutions",
          "en": "and caused some of these solutions to spill",
          "pts": 1.25,
          "pourquoi": "Provoquer (être la cause de) : to cause, to trigger. Le plus naturel est cause + nom + to + verbe : caused some of these solutions to spill. Une partie de : some of ou part of. Ces : these, au pluriel comme solutions.",
          "ok": [
            "(and )?(caused|triggered|led to|resulted in|brought about) (a |the )?(spill|spillage|discharge|release|leak|leakage|overflow|outflow) of (some|part|a part|a portion|a share|a fraction|1 part|some part) of (these|those|the) (solutions|solution|liquids|liquid|acid solutions|acidic solutions|fluids)",
            "(and )?caused (some|part|a part|a portion|a share|a fraction|1 part|some part) of (these|those|the) (solutions|solution|liquids|liquid|acid solutions|acidic solutions|fluids) to (spill|leak|overflow|flow|pour|escape|spill out|seep|run off|be discharged|be released|be spilled|be spilt)",
            "(and )?(led to|resulted in) (some|part|a part|a portion|a share|a fraction|1 part|some part) of (these|those|the) (solutions|solution|liquids|liquid|acid solutions|acidic solutions|fluids) (spilling|leaking|overflowing|flowing|pouring|escaping|being (spilled|spilt|discharged|released))"
          ],
          "fautes": [
            {
              "re": [
                "provoked",
                "provoking",
                "provoke"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "provoked the spill",
              "juste": "caused the spill",
              "test": "The situation worsened when a power outage crippled the facility's pumps and provoked the spill of some of these solutions into the San Francisco stream.",
              "pourquoi": "To provoke suppose une intention ou une réaction humaine : on provoque quelqu'un, ou une colère (to provoke outrage). Pour une cause matérielle (une panne entraîne un déversement), l'anglais dit to cause, to trigger, to lead to.",
              "regle": "Provoquer (causer) : <b>to cause</b>, <b>to trigger</b>. To provoke : provoquer qqn, une réaction.",
              "ex": "The storm caused severe flooding.",
              "exfr": "La tempête a provoqué de graves inondations.",
              "carte": {
                "fr": "provoquer (causer)",
                "en": "to cause, to trigger"
              }
            },
            {
              "re": [
                "caused (some|part|a part|a portion|a share|a fraction|1 part|some part) of (these|those|the) (solutions|solution|liquids|liquid|acid solutions|acidic solutions|fluids) (spill|spilled|spilt|spilling|leak|leaked|leaking|overflow|overflowed|flow|flowed|pour|poured|escape|escaped)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "caused some of these solutions spill",
              "juste": "caused some of these solutions to spill",
              "test": "The situation worsened when a power outage crippled the facility's pumps and caused some of these solutions spill into the San Francisco stream.",
              "pourquoi": "Cause + quelqu'un ou quelque chose se construit avec to + verbe : caused the solutions to spill. Sans to, la phrase est fausse (cause n'est pas make).",
              "regle": "Faire que qqch fasse : <b>cause + nom + to + verbe</b> (caused the ponds to overflow).",
              "ex": "The heat caused the ice to melt.",
              "exfr": "La chaleur a fait fondre la glace.",
              "carte": {
                "fr": "provoquer le déversement de qqch",
                "en": "to cause sth to spill"
              }
            },
            {
              "re": [
                "(this|that) (solutions|liquids|fluids|acid solutions|acidic solutions)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "this solutions",
              "juste": "these solutions",
              "test": "The situation worsened when a power outage crippled the facility's pumps and caused some of this solutions to spill into the San Francisco stream.",
              "pourquoi": "Le démonstratif s'accorde en nombre avec le nom : this et that au singulier, these et those au pluriel. Solutions est au pluriel : these solutions.",
              "regle": "<b>This / that</b> + singulier, <b>these / those</b> + pluriel.",
              "ex": "These measures were not enough.",
              "exfr": "Ces mesures n'ont pas suffi.",
              "lecon": {
                "n": 3,
                "ancre": "demonstratifs",
                "titre": "Les démonstratifs"
              },
              "carte": {
                "fr": "ces solutions",
                "en": "these solutions"
              }
            }
          ]
        },
        {
          "fr": "dans le ruisseau San Francisco.",
          "en": "into the San Francisco stream",
          "pts": 0.75,
          "pourquoi": "Dans, avec un mouvement (le liquide se déverse) : into, qui marque l'entrée dans un lieu. Un ruisseau, un petit cours d'eau : a stream (ou a creek, a brook). Le nom propre se place devant : the San Francisco stream.",
          "ok": [
            "(into|in|in to) (the )?(san francisco (stream|creek|brook)|(stream|creek|brook) (of )?san francisco)"
          ],
          "fautes": [
            {
              "re": [
                "san francisco river",
                "river (of )?san francisco"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "the San Francisco river",
              "juste": "the San Francisco stream",
              "test": "The situation worsened when a power outage crippled the facility's pumps and caused some of these solutions to spill into the San Francisco river.",
              "pourquoi": "A river est un fleuve ou une grande rivière. Un ruisseau, un petit cours d'eau, se dit a stream, a creek ou a brook.",
              "regle": "Un ruisseau : <b>a stream</b>, <b>a creek</b>. A river : une rivière, un fleuve.",
              "ex": "Children played by the stream.",
              "exfr": "Les enfants jouaient au bord du ruisseau.",
              "carte": {
                "fr": "un ruisseau",
                "en": "a stream, a creek"
              }
            },
            {
              "re": [
                "ruisseau",
                "ruisseaux"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "the San Francisco ruisseau",
              "juste": "the San Francisco stream",
              "test": "The situation worsened when a power outage crippled the facility's pumps and caused some of these solutions to spill into the San Francisco ruisseau.",
              "pourquoi": "Ruisseau est un mot français. En anglais, un ruisseau se dit a stream (le mot le plus courant), a creek ou a brook.",
              "regle": "Un ruisseau : <b>a stream</b>.",
              "ex": "The spill reached a small stream.",
              "exfr": "Le déversement a atteint un petit ruisseau.",
              "carte": {
                "fr": "un ruisseau",
                "en": "a stream"
              }
            }
          ]
        }
      ]
    }
  ],
  "difficulte": {
    "note": 3
  },
  "image": {
    "src": "flashcards/themes/images/2026-12-20-mine-cuivre.webp",
    "alt": "Paysage minéral aux roches rouges et vertes du désert d'Atacama, dans le nord du Chili",
    "legende": "Un paysage minéral du désert d'Atacama, dans le nord du Chili (photo d'illustration).",
    "credit": "Kevin / stock.adobe.com, via Le Figaro"
  }
};
