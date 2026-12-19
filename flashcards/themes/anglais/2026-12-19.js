/* Thème du jour d'anglais, 19 décembre 2026 (voir CLAUDE.md, « Thème du jour »).
   Phrases du propriétaire, tirées de franceinfo, « Un militaire américain reconnu coupable pour des paris sur la chute
   de Nicolas Maduro » (19 décembre 2026, avec l'AFP) :
   https://www.franceinfo.fr/monde/venezuela/un-militaire-americain-reconnu-coupable-pour-des-paris-sur-la-chute-de-nicolas-maduro_8336382.html
   ((…)) = mot d'une carte du paquet d'anglais (cartes, dans l'ordre) ; [[…]] = mot nouveau (aides, dans l'ordre).
   Motifs `ok` et `re` : expressions régulières en minuscules, sans accents, nombres en chiffres, orthographe
   américaine, jamais de tiret (flashcards/theme-correcteur.js). */
window.ECG_THEMES_DONNEES = window.ECG_THEMES_DONNEES || {};
window.ECG_THEMES_DONNEES["anglais/2026-12-19"] = {
  "langue": "anglais",
  "date": "2026-12-19",
  "titre": "Un militaire coupable d'avoir parié sur la chute de Maduro",
  "source": {
    "media": "franceinfo",
    "titre": "Un militaire américain reconnu coupable pour des paris sur la chute de Nicolas Maduro",
    "date": "19 décembre 2026",
    "url": "https://www.franceinfo.fr/monde/venezuela/un-militaire-americain-reconnu-coupable-pour-des-paris-sur-la-chute-de-nicolas-maduro_8336382.html"
  },
  "phrases": [
    {
      "fr": "En pleins préparatifs de l'arrestation de Nicolas Maduro, Gannon Van Dyke, [[sergent-chef]] à l'époque des faits, avait [[effectué des paris]] sur [[la plateforme de prédiction]] Polymarket.",
      "cartes": [],
      "aides": [
        {
          "fr": "sergent-chef",
          "en": "a staff sergeant"
        },
        {
          "fr": "effectuer des paris",
          "en": "to place bets"
        },
        {
          "fr": "la plateforme de prédiction",
          "en": "the prediction market"
        }
      ],
      "proposition": "In the midst of preparations for Nicolas Maduro's arrest, Gannon Van Dyke, a staff sergeant at the time, had placed bets on the prediction market Polymarket.",
      "autres": [
        "While Nicolas Maduro's arrest was being prepared, Gannon Van Dyke, then a staff sergeant, placed bets on the Polymarket prediction platform."
      ],
      "tests": [
        "Amid preparations for the arrest of Nicolas Maduro, Gannon Van Dyke, who was a staff sergeant at the time, had made bets on the prediction platform Polymarket.",
        "In the middle of the preparations for Maduro's capture, then Staff Sergeant Gannon Van Dyke had wagered on Polymarket, a prediction market."
      ],
      "morceaux": [
        {
          "fr": "En pleins préparatifs de l'arrestation de Nicolas Maduro,",
          "en": "In the midst of preparations for Nicolas Maduro's arrest",
          "pourquoi": "« En plein(s) » + nom se rend par in the midst of, amid ou during : l'action se déroule au cœur d'une autre. Les préparatifs d'une opération sont des preparations for (pour quelque chose). L'arrestation de Maduro : génitif Maduro's arrest, ou the arrest of Maduro.",
          "pts": 1.25,
          "ok": [
            "(in the (very )?(midst|middle|thick) of|amid|amidst|during|at the height of|in the course of) (the )?(preparations for|final preparations for|planning (of|for)|preparatory work for) ((the )?(arrest|capture) of (nicolas )?maduro|(nicolas )?maduro's (arrest|capture)|the operation to (arrest|capture) (nicolas )?maduro)",
            "(in the (very )?(midst|middle|thick) of|amid|amidst|during|at the height of|in the course of) (the )?(preparations|preparing|final preparations) to (arrest|capture) (nicolas )?maduro",
            "while (the )?(arrest|capture) of (nicolas )?maduro was being (prepared|planned|organized)",
            "while (nicolas )?maduro's (arrest|capture) was being (prepared|planned|organized)",
            "(while|as) (the )?preparations for ((the )?(arrest|capture) of (nicolas )?maduro|(nicolas )?maduro's (arrest|capture)|the operation to (arrest|capture) (nicolas )?maduro) were (in full swing|under way|underway|ongoing|in progress)",
            "(while|as|when) (the )?(us|united states|american army|american military|american forces|army|military|us military|us army|pentagon) (was|were) (preparing|getting ready|planning) (to (arrest|capture) (nicolas )?maduro|for ((the )?(arrest|capture) of (nicolas )?maduro|(nicolas )?maduro's (arrest|capture)|the operation to (arrest|capture) (nicolas )?maduro))"
          ],
          "fautes": [
            {
              "re": [
                "in full (preparations?|preparing)"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "In full preparations",
              "juste": "In the midst of preparations",
              "test": "In full preparations for Nicolas Maduro's arrest, Gannon Van Dyke, a staff sergeant at the time, had placed bets on the prediction market Polymarket.",
              "pourquoi": "« En pleins préparatifs » ne se calque pas : in full + nom n'a pas ce sens en anglais (in full veut dire « en entier », to pay in full : payer la totalité). Pour dire qu'une chose arrive au cœur d'une autre, l'anglais dit in the midst of, amid ou during.",
              "regle": "En plein + nom (au cœur de) : <b>in the midst of</b>, <b>amid</b>, <b>during</b>. In full = en totalité.",
              "ex": "The strike began in the midst of the election campaign.",
              "exfr": "La grève a commencé en pleine campagne électorale.",
              "carte": {
                "fr": "en pleins préparatifs",
                "en": "in the midst of preparations"
              }
            },
            {
              "re": [
                "preparations? of"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "preparations of",
              "juste": "preparations for",
              "test": "In the midst of preparations of Nicolas Maduro's arrest, Gannon Van Dyke, a staff sergeant at the time, had placed bets on the prediction market Polymarket.",
              "pourquoi": "Avec preparations, of ferait croire que l'arrestation prépare quelque chose. On prépare en vue d'un but : preparations for, comme to prepare for.",
              "regle": "Les préparatifs de (en vue de) : <b>preparations for</b> + nom.",
              "ex": "Preparations for the summit are under way.",
              "exfr": "Les préparatifs du sommet sont en cours.",
              "carte": {
                "fr": "les préparatifs de qqch",
                "en": "preparations for sth"
              }
            },
            {
              "re": [
                "the (nicolas )?maduro's (arrest|capture)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "the Nicolas Maduro's arrest",
              "juste": "Nicolas Maduro's arrest",
              "test": "In the midst of preparations for the Nicolas Maduro's arrest, Gannon Van Dyke, a staff sergeant at the time, had placed bets on the prediction market Polymarket.",
              "pourquoi": "Le génitif remplace l'article : dans Maduro's arrest, c'est Maduro's qui détermine arrest. Ajouter the devant revient à mettre deux déterminants. On écrit Maduro's arrest ou the arrest of Maduro, jamais the Maduro's arrest.",
              "regle": "Génitif : <b>nom propre + 's + nom</b>, sans article (Maduro's arrest).",
              "ex": "Trump's decision surprised his allies.",
              "exfr": "La décision de Trump a surpris ses alliés.",
              "lecon": {
                "n": 5,
                "ancre": "genitif-saxon",
                "titre": "Le génitif saxon"
              },
              "carte": {
                "fr": "l'arrestation de Maduro",
                "en": "Maduro's arrest (sans the)"
              }
            }
          ]
        },
        {
          "fr": "Gannon Van Dyke, sergent-chef à l'époque des faits,",
          "en": "Gannon Van Dyke, a staff sergeant at the time",
          "pourquoi": "Sergent-chef se dit staff sergeant dans l'armée américaine. « À l'époque des faits » se rend simplement par at the time (ou then) : the facts ne désigne pas des événements en anglais. Devant le grade, l'apposition prend souvent a.",
          "pts": 1,
          "ok": [
            "gannon van dyke (who was |who was then |then )?(a |an )?(us |u s |american )?(army )?(staff sergeant|master sergeant|sergeant first class|first sergeant|sergeant)( in the (us |u s )?army)? (at the time( of the (events|offenses|offense|crimes|crime|bets|incident|case))?|then|back then|at that time)",
            "gannon van dyke (who was then|then|at the time|who at the time was|who was at the time|at that time) (a |an )?(us |u s |american )?(army )?(staff sergeant|master sergeant|sergeant first class|first sergeant|sergeant)",
            "(then|at the time) (us |u s |american )?(army )?(staff sergeant|master sergeant|sergeant first class|first sergeant|sergeant) gannon van dyke"
          ],
          "fautes": [
            {
              "re": [
                "chief sergeant",
                "sergeant chief",
                "sergeant in chief",
                "sergent chef"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "chief sergeant",
              "juste": "staff sergeant",
              "test": "In the midst of preparations for Nicolas Maduro's arrest, Gannon Van Dyke, a chief sergeant at the time, had placed bets on the prediction market Polymarket.",
              "pourquoi": "Les grades ne se traduisent pas mot à mot : chief sergeant n'existe pas dans l'armée américaine. Le sergent-chef correspond au staff sergeant (le grade au-dessus du sergeant).",
              "regle": "Sergent-chef : <b>staff sergeant</b>. Sergent : sergeant.",
              "ex": "The staff sergeant led a squad of nine soldiers.",
              "exfr": "Le sergent-chef commandait un groupe de neuf soldats.",
              "carte": {
                "fr": "un sergent-chef",
                "en": "a staff sergeant"
              }
            },
            {
              "re": [
                "(at|in) the (time|period|epoch) of (the )?facts"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "at the time of the facts",
              "juste": "at the time",
              "test": "In the midst of preparations for Nicolas Maduro's arrest, Gannon Van Dyke, a staff sergeant at the time of the facts, had placed bets on the prediction market Polymarket.",
              "pourquoi": "« Les faits » (au sens judiciaire : ce qui s'est passé) ne se dit pas the facts : en anglais, a fact est une chose vraie, pas un événement. At the time suffit ; on peut préciser at the time of the events.",
              "regle": "À l'époque des faits : <b>at the time</b> (ou then).",
              "ex": "He was 25 at the time.",
              "exfr": "Il avait 25 ans à l'époque des faits.",
              "carte": {
                "fr": "à l'époque des faits",
                "en": "at the time"
              }
            },
            {
              "re": [
                "(at|in) (the|that) epoch"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "at that epoch",
              "juste": "at the time",
              "test": "In the midst of preparations for Nicolas Maduro's arrest, Gannon Van Dyke, a staff sergeant at that epoch, had placed bets on the prediction market Polymarket.",
              "pourquoi": "Epoch désigne une grande période de l'histoire (l'époque victorienne, une ère géologique), pas le moment où une chose s'est passée. Pour « à l'époque », l'anglais dit at the time ou then.",
              "regle": "À l'époque (à ce moment-là) : <b>at the time</b>, <b>then</b>. An epoch : une ère.",
              "ex": "At the time, nobody suspected him.",
              "exfr": "À l'époque, personne ne le soupçonnait.",
              "carte": {
                "fr": "à l'époque (à ce moment-là)",
                "en": "at the time, then"
              }
            }
          ]
        },
        {
          "fr": "avait effectué des paris",
          "en": "had placed bets",
          "pourquoi": "Effectuer un pari : to place a bet (ou to make a bet, to bet). Le plus-que-parfait français marque un fait antérieur au verdict : had placed (le prétérit placed est aussi juste). Le present perfect est exclu pour un fait passé et daté.",
          "pts": 1,
          "ok": [
            "(had )?(placed|made|laid|put) (several |some |a number of |a series of |multiple |a few )?(bets|wagers)",
            "(had )?(bet|wagered|gambled)",
            "had been (betting|placing bets|wagering)"
          ],
          "fautes": [
            {
              "re": [
                "(effected|effectuated|performed|carried out|executed|realized|done|did|effectued) (some |several |a few |many )?(bets|wagers|paris)"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "carried out bets",
              "juste": "placed bets",
              "test": "In the midst of preparations for Nicolas Maduro's arrest, Gannon Van Dyke, a staff sergeant at the time, had carried out bets on the prediction market Polymarket.",
              "pourquoi": "Effectuer ne se calque pas : on ne « carry out » pas un pari en anglais, pas plus qu'on ne le « perform ». Le pari a son verbe : to place a bet, ou tout simplement to bet.",
              "regle": "Effectuer un pari : <b>to place a bet</b>, <b>to bet</b>.",
              "ex": "She placed a bet on the election.",
              "exfr": "Elle a parié sur l'élection.",
              "carte": {
                "fr": "effectuer un pari",
                "en": "to place a bet"
              }
            },
            {
              "re": [
                "(has|have) (placed|made|laid|put|bet|wagered|gambled|carried out|effected|performed|done|been betting)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "has placed bets",
              "juste": "had placed bets",
              "test": "In the midst of preparations for Nicolas Maduro's arrest, Gannon Van Dyke, a staff sergeant at the time, has placed bets on the prediction market Polymarket.",
              "pourquoi": "Les paris datent de décembre 2025 et janvier 2026, avant la capture : c'est un passé révolu. Le present perfect relie le passé au présent sans le dater ; ici il faut le past perfect (had placed, antérieur au verdict) ou le prétérit.",
              "regle": "Fait passé et révolu : <b>prétérit</b> ou <b>past perfect</b>, jamais le present perfect.",
              "ex": "He had placed the bets weeks before the raid.",
              "exfr": "Il avait effectué les paris des semaines avant le raid.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present perfect ou prétérit"
              },
              "carte": {
                "fr": "avait effectué des paris",
                "en": "had placed bets"
              }
            }
          ]
        },
        {
          "fr": "sur la plateforme de prédiction Polymarket.",
          "en": "on the prediction market Polymarket",
          "pourquoi": "On parie on quelque chose et on joue on un site : on the prediction market. En anglais, un nom qui en précise un autre se place devant lui, au singulier : a prediction market (un marché de prédiction), sans of.",
          "pts": 0.75,
          "ok": [
            "(on|via|through|using) (the )?(online )?prediction (market|platform|site|website|marketplace|betting platform|betting site)( polymarket)?",
            "(on|via|through|using) (the )?polymarket (online )?prediction (market|platform|site|website|marketplace|betting platform|betting site)",
            "(on|via|through|using) polymarket (the|an|a) (online )?prediction (market|platform|site|website|marketplace|betting platform|betting site)",
            "(on|via|through|using) (the |an |a )?(online )?prediction (market|platform|site|website|marketplace|betting platform|betting site) (called|named|known as) polymarket"
          ],
          "fautes": [
            {
              "re": [
                "predictions (market|platform|site|website|marketplace)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "predictions market",
              "juste": "prediction market",
              "test": "In the midst of preparations for Nicolas Maduro's arrest, Gannon Van Dyke, a staff sergeant at the time, had placed bets on the predictions market Polymarket.",
              "pourquoi": "Le premier nom d'un nom composé joue le rôle d'un adjectif : il reste au singulier, même si l'on pense à plusieurs prédictions (a car park, a prediction market).",
              "regle": "Nom + nom : le premier reste <b>au singulier</b> (a prediction market).",
              "ex": "Prediction markets have boomed since 2024.",
              "exfr": "Les plateformes de prédiction ont explosé depuis 2024.",
              "carte": {
                "fr": "une plateforme de prédiction",
                "en": "a prediction market (prediction au singulier)"
              }
            },
            {
              "re": [
                "(platform|market|site|website|marketplace) of predictions?"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "the platform of prediction",
              "juste": "the prediction platform",
              "test": "In the midst of preparations for Nicolas Maduro's arrest, Gannon Van Dyke, a staff sergeant at the time, had placed bets on the platform of prediction Polymarket.",
              "pourquoi": "Le « de » français entre deux noms ne se calque pas par of quand le second nom dit à quoi sert le premier : l'anglais place ce nom devant, a prediction platform (comme a betting site).",
              "regle": "Nom de fonction : <b>nom + nom</b> (a prediction platform), pas the platform of prediction.",
              "ex": "Polymarket is a prediction platform.",
              "exfr": "Polymarket est une plateforme de prédiction.",
              "carte": {
                "fr": "une plateforme de prédiction",
                "en": "a prediction platform"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "Certains d'entre eux portaient sur l'entrée de forces américaines sur le territoire vénézuélien et d'autres sur [[l'abandon de poste]] de Maduro avant le 31 janvier 2026.",
      "cartes": [],
      "aides": [
        {
          "fr": "l'abandon de poste (ici, le départ du pouvoir)",
          "en": "leaving office"
        }
      ],
      "proposition": "Some of them were on US forces entering Venezuelan territory and others on Maduro leaving office before 31 January 2026.",
      "autres": [
        "Some concerned the entry of American troops into Venezuela, while others were on whether Maduro would step down before January 31, 2026."
      ],
      "tests": [
        "Some of these bets related to US troops entering Venezuelan soil, and others to the departure of Maduro from office before January 31st, 2026.",
        "Some of them focused on American forces setting foot on Venezuelan territory and others on Maduro stepping down prior to 31 January 2026."
      ],
      "morceaux": [
        {
          "fr": "Certains d'entre eux portaient sur",
          "en": "Some of them were on",
          "pourquoi": "« Certains d'entre eux » : some of them (them, pronom complément après of). « Porter sur » (avoir pour objet) : to be on, to be about, to concern. Le verbe s'accorde avec them : were.",
          "pts": 1,
          "ok": [
            "some( of (them|these|those|the bets|these bets|those bets|his bets|the wagers|his wagers))? (were (placed |made )?(on|about|related to|linked to|tied to|connected to)|concerned|related to|focused on|dealt with|involved|covered|predicted|centered on|had to do with|bore on|hinged on)"
          ],
          "fautes": [
            {
              "re": [
                "(carried|carry|carries|were carrying|were carried) (on|over|about|upon)"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "carried on",
              "juste": "were on / concerned",
              "test": "Some of them carried on US forces entering Venezuelan territory and others on Maduro leaving office before 31 January 2026.",
              "pourquoi": "Porter sur ne se calque pas avec carry : to carry on veut dire « continuer » (carry on talking : continue de parler). Pour dire de quoi parle un pari, un livre ou un débat : to be on, to be about, to concern.",
              "regle": "Porter sur (avoir pour objet) : <b>to be on / about</b>, <b>to concern</b>. To carry on = continuer.",
              "ex": "The debate was about immigration.",
              "exfr": "Le débat portait sur l'immigration.",
              "carte": {
                "fr": "porter sur qqch",
                "en": "to be about sth, to concern sth"
              }
            },
            {
              "re": [
                "some( of (them|these|those|the bets|these bets|those bets|his bets))? was"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "some of them was",
              "juste": "some of them were",
              "test": "Some of them was on US forces entering Venezuelan territory and others on Maduro leaving office before 31 January 2026.",
              "pourquoi": "Après some of, le verbe s'accorde avec ce qui suit of : them est pluriel, donc were. Le français dit d'ailleurs « certains portaient », au pluriel.",
              "regle": "<b>Some of + pluriel</b> : verbe au pluriel (some of them were).",
              "ex": "Some of the bets were huge.",
              "exfr": "Certains des paris étaient énormes.",
              "lecon": {
                "n": 7,
                "ancre": "quantifieurs",
                "titre": "Some of + nom : l'accord"
              },
              "carte": {
                "fr": "certains d'entre eux étaient",
                "en": "some of them were"
              }
            },
            {
              "re": [
                "some of they"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "some of they",
              "juste": "some of them",
              "test": "Some of they were on US forces entering Venezuelan territory and others on Maduro leaving office before 31 January 2026.",
              "pourquoi": "Après une préposition (of), l'anglais emploie le pronom complément : them, jamais they, qui ne peut être que sujet.",
              "regle": "Préposition + <b>pronom complément</b> : of them, for him, with us.",
              "ex": "Most of them were placed in December.",
              "exfr": "La plupart d'entre eux ont été effectués en décembre.",
              "lecon": {
                "n": 3,
                "ancre": "personnels",
                "titre": "Les pronoms personnels"
              },
              "carte": {
                "fr": "certains d'entre eux",
                "en": "some of them"
              }
            }
          ]
        },
        {
          "fr": "l'entrée de forces américaines sur le territoire vénézuélien",
          "en": "US forces entering Venezuelan territory",
          "pourquoi": "Le plus naturel est une forme en -ing : US forces entering Venezuelan territory (des forces qui entrent). On peut garder le nom : the entry of US forces into Venezuela. Les adjectifs (American, Venezuelan) restent invariables, avec une majuscule, et devant le nom ; territory s'emploie sans article.",
          "pts": 1.25,
          "ok": [
            "(us|u s|american|united states) (forces|troops|military forces|soldiers|armed forces|military personnel) (entering|going into|moving into|setting foot (in|on)|crossing into|being deployed (in|on|to|into)|deploying (in|on|to|into)|landing (in|on)|would enter|entered|will enter|to enter) (the )?(venezuelan (territory|soil)|territory of venezuela|venezuela)",
            "the (entry|entrance|arrival|deployment|incursion) of (us|u s|american|united states) (forces|troops|military forces|soldiers|armed forces|military personnel) (into|in|onto|on|to) (the )?(venezuelan (territory|soil)|territory of venezuela|venezuela)",
            "(us|u s|american|united states) (forces'|troops'|soldiers') (entry|entrance|incursion|arrival) (into|onto|in|on) (the )?(venezuelan (territory|soil)|territory of venezuela|venezuela)",
            "whether (us|u s|american|united states) (forces|troops|military forces|soldiers|armed forces|military personnel) would (enter|go into|set foot (in|on)|move into|be deployed (in|on|to|into)) (the )?(venezuelan (territory|soil)|territory of venezuela|venezuela)"
          ],
          "fautes": [
            {
              "re": [
                "americans (forces|troops|soldiers|military|armed forces)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "Americans forces",
              "juste": "American forces",
              "test": "Some of them were on Americans forces entering Venezuelan territory and others on Maduro leaving office before 31 January 2026.",
              "pourquoi": "Devant un nom, American est un adjectif : il ne prend jamais de s, même si le nom est au pluriel. Americans (avec s) est le nom : les Américains.",
              "regle": "Adjectif <b>invariable</b> : American forces, Venezuelan territory.",
              "ex": "American troops left the region.",
              "exfr": "Les troupes américaines ont quitté la région.",
              "carte": {
                "fr": "des forces américaines",
                "en": "American forces (sans s)"
              }
            },
            {
              "re": [
                "venezuelian",
                "venezuelien",
                "venezueliens",
                "venezuelienne"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "Venezuelian",
              "juste": "Venezuelan",
              "test": "Some of them were on US forces entering Venezuelian territory and others on Maduro leaving office before 31 January 2026.",
              "pourquoi": "L'adjectif anglais se forme sur Venezuela + n : Venezuelan, sans i (comme American, Cuban).",
              "regle": "Vénézuélien : <b>Venezuelan</b>.",
              "ex": "The Venezuelan opposition welcomed the news.",
              "exfr": "L'opposition vénézuélienne a salué la nouvelle.",
              "carte": {
                "fr": "vénézuélien",
                "en": "Venezuelan"
              }
            },
            {
              "re": [
                "(territory|soil) venezuelan"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "territory Venezuelan",
              "juste": "Venezuelan territory",
              "test": "Some of them were on US forces entering territory Venezuelan and others on Maduro leaving office before 31 January 2026.",
              "pourquoi": "En anglais, l'adjectif se place devant le nom qu'il qualifie, y compris un adjectif de nationalité : Venezuelan territory.",
              "regle": "Adjectif <b>devant le nom</b> : Venezuelan territory, the Mexican government.",
              "ex": "The plane entered Venezuelan airspace.",
              "exfr": "L'avion est entré dans l'espace aérien vénézuélien.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "le territoire vénézuélien",
                "en": "Venezuelan territory"
              }
            }
          ]
        },
        {
          "fr": "et d'autres sur l'abandon de poste de Maduro",
          "en": "and others on Maduro leaving office",
          "pourquoi": "« D'autres » (pronom) : others, avec s, puisqu'il remplace un nom. « L'abandon de poste » veut dire ici que Maduro quitte le pouvoir : leaving office, stepping down. Le verbe (were on) n'a pas besoin d'être répété.",
          "pts": 1,
          "ok": [
            "(others|other bets|other ones|the others|the other bets|other wagers|the rest)( (were|was))?( (placed|made))?( (on|about|to|related to|concerned|focused on|predicted|involved|covered|dealt with|had to do with|centered on|bore on|hinged on|linked to|tied to))? ((nicolas )?maduro('s)? (stepping down|resigning|resignation|departure|ouster|exit|leaving power|leaving office)( from (office|power|the presidency|his post))?|(nicolas )?maduro('s)? (leaving|quitting|giving up|relinquishing|vacating|losing|stepping down from|resigning from|being (removed|ousted|forced out) (from|of)) (his )?(office|power|post|position|the presidency|presidency)|(the )?(departure|resignation|ouster|exit|removal|fall|downfall|stepping down) of (nicolas )?maduro( from (office|power|the presidency|his post))?|(on )?whether (nicolas )?maduro would (step down|resign|leave (office|power|the presidency)|quit (office|power|the presidency)|give up (office|power|the presidency)|be (ousted|removed|forced out)|relinquish (office|power)))"
          ],
          "fautes": [
            {
              "re": [
                "(abandonment|abandon|abandoning|abandoned|abandons) (of )?(his )?(post|position|office)",
                "(post|job) abandonment"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "the abandonment of his post",
              "juste": "leaving office",
              "test": "Some of them were on US forces entering Venezuelan territory and others on Maduro's abandonment of his post before 31 January 2026.",
              "pourquoi": "Le calque fait penser à une faute professionnelle (job abandonment : abandon de poste d'un salarié, ou un soldat qui déserte). Ici, il s'agit de quitter le pouvoir : un dirigeant leaves office ou steps down.",
              "regle": "Quitter le pouvoir : <b>to leave office</b>, <b>to step down</b>.",
              "ex": "The president stepped down after ten years.",
              "exfr": "Le président a quitté le pouvoir au bout de dix ans.",
              "carte": {
                "fr": "quitter le pouvoir",
                "en": "to leave office, to step down"
              }
            },
            {
              "re": [
                "others (bets|wagers|ones)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "others bets",
              "juste": "other bets / others",
              "test": "Some of them were on US forces entering Venezuelan territory and others bets on Maduro leaving office before 31 January 2026.",
              "pourquoi": "Devant un nom, other est un adjectif et reste invariable : other bets. Others (avec s) est un pronom, employé seul : and others on Maduro.",
              "regle": "<b>Other + nom</b> (other bets) ; <b>others</b> seul, comme pronom.",
              "ex": "Some bets won, others lost.",
              "exfr": "Certains paris ont gagné, d'autres ont perdu.",
              "carte": {
                "fr": "d'autres (paris)",
                "en": "others / other bets"
              }
            }
          ]
        },
        {
          "fr": "avant le 31 janvier 2026.",
          "en": "before 31 January 2026",
          "pourquoi": "Avant (une date) : before. La date s'écrit 31 January 2026 (anglais britannique) ou January 31, 2026 (américain), avec une majuscule au mois ; à l'oral, the thirty-first.",
          "pts": 0.75,
          "ok": [
            "(before|by|prior to|ahead of) ((the )?(31|31st) (of )?(january|jan)|(january|jan) (the )?(31|31st)) 2026"
          ],
          "fautes": [
            {
              "re": [
                "janvier"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "janvier",
              "juste": "January",
              "test": "Some of them were on US forces entering Venezuelan territory and others on Maduro leaving office before 31 janvier 2026.",
              "pourquoi": "Les noms de mois s'écrivent en anglais, avec une majuscule : January.",
              "regle": "Les mois : <b>January, February, March…</b>, toujours avec une majuscule.",
              "ex": "The deadline was January 31.",
              "exfr": "La date limite était le 31 janvier.",
              "carte": {
                "fr": "janvier",
                "en": "January"
              }
            },
            {
              "re": [
                "31th"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "31th",
              "juste": "31st",
              "test": "Some of them were on US forces entering Venezuelan territory and others on Maduro leaving office before January 31th, 2026.",
              "pourquoi": "L'ordinal suit le dernier chiffre : 1 donne first, donc 31 donne thirty-first, abrégé 31st (comme 21st). 31th n'existe pas.",
              "regle": "Ordinaux en 1 : <b>1st, 21st, 31st</b> ; en 2 : 22nd ; en 3 : 23rd ; les autres en <b>-th</b>.",
              "ex": "The bet expired on January 31st.",
              "exfr": "Le pari expirait le 31 janvier.",
              "lecon": {
                "n": 11,
                "ancre": "cardinaux-ordinaux",
                "titre": "Les ordinaux : 1st, 2nd, 3rd, 21st, 31st"
              },
              "carte": {
                "fr": "le 31",
                "en": "the 31st"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "Le président et son épouse ont été capturés à Caracas le 3 janvier par des militaires américains avant d'être transportés jusqu'à New York, où ils ont été [[inculpés]] pour [[trafic de stupéfiants]].",
      "cartes": [],
      "aides": [
        {
          "fr": "inculpé pour",
          "en": "charged with"
        },
        {
          "fr": "le trafic de stupéfiants",
          "en": "drug trafficking"
        }
      ],
      "proposition": "The president and his wife were captured in Caracas on 3 January by US troops before being flown to New York, where they were charged with drug trafficking.",
      "autres": [
        "The president and his wife were seized by American soldiers in Caracas on January 3 and then taken to New York, where they were indicted on drug trafficking charges."
      ],
      "tests": [
        "US forces captured the president and his wife in Caracas on January 3rd before transporting them to New York, where they were charged with narcotics trafficking.",
        "On 3 January, the president and his spouse were arrested in Caracas by American troops before being taken all the way to New York, where they were indicted for drug trafficking."
      ],
      "morceaux": [
        {
          "fr": "Le président et son épouse ont été capturés",
          "en": "The president and his wife were captured",
          "pourquoi": "Passif au prétérit (were captured) : la capture est datée (le 3 janvier), donc pas de present perfect. Son épouse : his wife, car le possessif anglais s'accorde avec le possesseur (le président).",
          "pts": 1,
          "ok": [
            "(the )?(venezuelan )?(president|head of state|leader) and his (wife|spouse) (were|had been) (captured|seized|taken prisoner|caught|arrested|apprehended|detained|taken into custody)",
            "(captured|seized|arrested|caught|apprehended|detained) (the )?(venezuelan )?(president|head of state|leader) and his (wife|spouse)"
          ],
          "fautes": [
            {
              "re": [
                "(has|have) been (captured|seized|arrested|caught|taken|apprehended|detained)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "have been captured",
              "juste": "were captured",
              "test": "The president and his wife have been captured in Caracas on 3 January by US troops before being flown to New York, where they were charged with drug trafficking.",
              "pourquoi": "« Ont été capturés » est un passé composé, mais la phrase donne une date (le 3 janvier) : en anglais, un fait daté se met au prétérit, ici au passif : were captured. Le present perfect (have been captured) ne s'emploie jamais avec un moment passé précis.",
              "regle": "Fait daté : <b>prétérit</b> (passif : was / were + participe), jamais le present perfect.",
              "ex": "The suspect was arrested on Monday.",
              "exfr": "Le suspect a été arrêté lundi.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present perfect ou prétérit"
              },
              "carte": {
                "fr": "ont été capturés le 3 janvier",
                "en": "were captured on 3 January"
              }
            },
            {
              "re": [
                "(president|leader|head of state) and her (wife|spouse)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "her wife",
              "juste": "his wife",
              "test": "The president and her wife were captured in Caracas on 3 January by US troops before being flown to New York, where they were charged with drug trafficking.",
              "pourquoi": "Le possessif anglais s'accorde avec le possesseur, pas avec l'objet possédé : l'épouse est celle du président, un homme, donc his wife. Her wife voudrait dire « l'épouse d'une femme ».",
              "regle": "Possessif accordé avec le <b>possesseur</b> : his (à lui), her (à elle).",
              "ex": "The president and his wife arrived together.",
              "exfr": "Le président et son épouse sont arrivés ensemble.",
              "lecon": {
                "n": 3,
                "ancre": "possessifs",
                "titre": "Les possessifs : his ou her"
              },
              "carte": {
                "fr": "son épouse (à lui)",
                "en": "his wife"
              }
            }
          ]
        },
        {
          "fr": "à Caracas le 3 janvier",
          "en": "in Caracas on 3 January",
          "pourquoi": "Dans une ville : in (in Caracas). Devant une date : on (on 3 January, ou on January 3 en anglais américain).",
          "pts": 0.75,
          "ok": [
            "in caracas (on )?((the )?(3|3rd) (of )?(january|jan)|(january|jan) (the )?(3|3rd))",
            "(on )?((the )?(3|3rd) (of )?(january|jan)|(january|jan) (the )?(3|3rd))( [^ ]+)* in caracas",
            "in caracas( [^ ]+)* on ((the )?(3|3rd) (of )?(january|jan)|(january|jan) (the )?(3|3rd))"
          ],
          "fautes": [
            {
              "re": [
                "at caracas"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "at Caracas",
              "juste": "in Caracas",
              "test": "The president and his wife were captured at Caracas on 3 January by US troops before being flown to New York, where they were charged with drug trafficking.",
              "pourquoi": "« À » devant une ville se traduit par in : on est dans la ville. At ne vaut que pour un point précis (at the airport, at the palace).",
              "regle": "Ville, pays : <b>in</b> (in Caracas, in Venezuela). Point précis : at.",
              "ex": "The summit was held in Caracas.",
              "exfr": "Le sommet s'est tenu à Caracas.",
              "lecon": {
                "n": 9,
                "ancre": "lieu-detail",
                "titre": "In, on, at : la position dans l'espace"
              },
              "carte": {
                "fr": "à Caracas",
                "en": "in Caracas"
              }
            },
            {
              "re": [
                "(in|at) (the )?(3|3rd) (of )?(january|jan)",
                "in (january|jan) (the )?(3|3rd)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "in 3 January",
              "juste": "on 3 January",
              "test": "The president and his wife were captured in Caracas in 3 January by US troops before being flown to New York, where they were charged with drug trafficking.",
              "pourquoi": "Devant une date précise (un jour), l'anglais met on : on 3 January. In se réserve au mois ou à l'année seuls (in January, in 2026).",
              "regle": "<b>On</b> + jour, date. <b>In</b> + mois, année. <b>At</b> + heure.",
              "ex": "Polls closed on 3 November.",
              "exfr": "Les bureaux de vote ont fermé le 3 novembre.",
              "lecon": {
                "n": 9,
                "ancre": "temps-detail",
                "titre": "In, on, at : la position dans le temps"
              },
              "carte": {
                "fr": "le 3 janvier",
                "en": "on 3 January"
              }
            },
            {
              "re": [
                "janvier"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "janvier",
              "juste": "January",
              "test": "The president and his wife were captured in Caracas on 3 janvier by US troops before being flown to New York, where they were charged with drug trafficking.",
              "pourquoi": "Les noms de mois s'écrivent en anglais, avec une majuscule : January.",
              "regle": "Les mois : <b>January, February, March…</b>, toujours avec une majuscule.",
              "ex": "Maduro was captured in January.",
              "exfr": "Maduro a été capturé en janvier.",
              "carte": {
                "fr": "janvier",
                "en": "January"
              }
            }
          ]
        },
        {
          "fr": "par des militaires américains",
          "en": "by US troops",
          "pourquoi": "Le complément d'agent du passif est introduit par by. « Des militaires » : troops, soldiers ou US forces ; l'article des disparaît (pluriel sans article).",
          "pts": 0.75,
          "ok": [
            "by (the )?(some )?(us|u s|american|united states) (troops|soldiers|military personnel|servicemen|service members|forces|military|army|special forces|commandos|military forces|armed forces)",
            "(us|u s|american|united states) (troops|soldiers|military personnel|servicemen|service members|forces|military|army|special forces|commandos|military forces|armed forces) (captured|seized|arrested|caught|apprehended|detained)"
          ],
          "fautes": [
            {
              "re": [
                "militaries"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "American militaries",
              "juste": "American troops",
              "test": "The president and his wife were captured in Caracas on 3 January by American militaries before being flown to New York, where they were charged with drug trafficking.",
              "pourquoi": "Military, nom, désigne l'armée d'un pays (the US military) ; militaries, au pluriel, ce sont les armées de plusieurs pays. Pour des militaires (des personnes), l'anglais dit troops, soldiers ou servicemen.",
              "regle": "Des militaires : <b>troops</b>, <b>soldiers</b>. The military : l'armée.",
              "ex": "Troops were deployed to the border.",
              "exfr": "Des militaires ont été déployés à la frontière.",
              "carte": {
                "fr": "des militaires",
                "en": "troops, soldiers"
              }
            },
            {
              "re": [
                "militars",
                "militaires",
                "militarys"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "militars",
              "juste": "soldiers",
              "test": "The president and his wife were captured in Caracas on 3 January by American militars before being flown to New York, where they were charged with drug trafficking.",
              "pourquoi": "Militar n'existe pas en anglais. Un militaire se dit a soldier ou a serviceman ; des militaires, troops.",
              "regle": "Un militaire : <b>a soldier</b>, <b>a serviceman</b> ; des militaires : <b>troops</b>.",
              "ex": "Two soldiers were injured.",
              "exfr": "Deux militaires ont été blessés.",
              "carte": {
                "fr": "un militaire",
                "en": "a soldier, a serviceman"
              }
            },
            {
              "re": [
                "americans (troops|soldiers|military|forces|servicemen|militaries|militars)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "Americans soldiers",
              "juste": "American soldiers",
              "test": "The president and his wife were captured in Caracas on 3 January by Americans soldiers before being flown to New York, where they were charged with drug trafficking.",
              "pourquoi": "Devant un nom, American est un adjectif : il reste invariable, sans s. Americans est le nom (les Américains).",
              "regle": "Adjectif <b>invariable</b> : American soldiers.",
              "ex": "American soldiers guarded the plane.",
              "exfr": "Des militaires américains gardaient l'avion.",
              "carte": {
                "fr": "des militaires américains",
                "en": "American soldiers (sans s)"
              }
            }
          ]
        },
        {
          "fr": "avant d'être transportés jusqu'à New York,",
          "en": "before being flown to New York",
          "pourquoi": "Après la préposition before, le verbe prend la forme en -ing : before being flown (passif : being + participe). « Jusqu'à » (destination) : simplement to. Flown dit qu'ils ont voyagé en avion ; taken ou transported conviennent aussi.",
          "pts": 0.75,
          "ok": [
            "(before|prior to) (being|their being|getting) (flown|taken|transported|transferred|brought|moved|carried|airlifted|ferried|sent)( all the way)? (to|into|as far as) new york( city)?",
            "(before|then|and then|and|after which) (they were |were |being )?(flown|taken|transported|transferred|brought|moved|carried|airlifted|ferried|sent)( all the way)? (to|into|as far as) new york",
            "before (flying|taking|transporting|bringing|transferring|moving|airlifting|sending) them( all the way)? to new york",
            "before they were (flown|taken|transported|transferred|brought|moved|carried|airlifted|ferried|sent)( all the way)? (to|into|as far as) new york"
          ],
          "fautes": [
            {
              "re": [
                "before (to be|to being|be|been)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "before to be flown",
              "juste": "before being flown",
              "test": "The president and his wife were captured in Caracas on 3 January by US troops before to be flown to New York, where they were charged with drug trafficking.",
              "pourquoi": "Avant de + infinitif ne se calque pas : en anglais, une préposition (before, after, without) est suivie de la forme en -ing. Au passif, être devient being : before being flown.",
              "regle": "Préposition + <b>V-ing</b> : before leaving, before being taken.",
              "ex": "He was questioned before being released.",
              "exfr": "Il a été interrogé avant d'être relâché.",
              "lecon": {
                "n": 23,
                "ancre": "prepositions",
                "titre": "Préposition + V-ing"
              },
              "carte": {
                "fr": "avant d'être transporté",
                "en": "before being taken"
              }
            },
            {
              "re": [
                "(until|till|up to|up until) new york"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "until New York",
              "juste": "to New York",
              "test": "The president and his wife were captured in Caracas on 3 January by US troops before being flown until New York, where they were charged with drug trafficking.",
              "pourquoi": "Until ne marque que le temps (jusqu'à quand). Pour un lieu de destination, « jusqu'à » se dit to (ou as far as pour insister sur la distance).",
              "regle": "Jusqu'à (lieu) : <b>to</b>, as far as. Jusqu'à (temps) : until.",
              "ex": "The prisoners were flown to Miami.",
              "exfr": "Les prisonniers ont été transportés jusqu'à Miami.",
              "carte": {
                "fr": "jusqu'à New York",
                "en": "to New York"
              }
            }
          ]
        },
        {
          "fr": "où ils ont été inculpés pour trafic de stupéfiants.",
          "en": "where they were charged with drug trafficking",
          "pourquoi": "Inculper quelqu'un de quelque chose : to charge somebody with something (ou to indict on). Le trafic de stupéfiants : drug trafficking, sans article. Prétérit (were charged) : la suite du récit, au passé.",
          "pts": 0.75,
          "ok": [
            "where they (were|had been) (charged with|indicted (on|for)|indicted on charges of|charged on|arraigned on charges of|arraigned on|arraigned for|formally charged with) (charges of )?(drug trafficking|drugs trafficking|narcotics trafficking|drug smuggling|trafficking (in )?(drugs|narcotics)|narco ?trafficking|drug (trafficking )?charges|narcotics (trafficking )?charges)"
          ],
          "fautes": [
            {
              "re": [
                "inculpated",
                "inculpate",
                "inculpates"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "inculpated",
              "juste": "charged",
              "test": "The president and his wife were captured in Caracas on 3 January by US troops before being flown to New York, where they were inculpated for drug trafficking.",
              "pourquoi": "To inculpate est un faux ami : il veut dire « mettre en cause, impliquer » quelqu'un (un témoignage inculpates a suspect), et il est rare. Inculper, au sens judiciaire, se dit to charge (with) ou to indict.",
              "regle": "Inculper qqn de qqch : <b>to charge sb with sth</b>, <b>to indict sb on sth</b>.",
              "ex": "He was charged with fraud.",
              "exfr": "Il a été inculpé de fraude.",
              "carte": {
                "fr": "inculper qqn de qqch",
                "en": "to charge sb with sth"
              }
            },
            {
              "re": [
                "charged for"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "charged for",
              "juste": "charged with",
              "test": "The president and his wife were captured in Caracas on 3 January by US troops before being flown to New York, where they were charged for drug trafficking.",
              "pourquoi": "To charge somebody for something veut dire « faire payer quelque chose à quelqu'un ». Au sens d'inculper, charge se construit avec with.",
              "regle": "Inculper : <b>to charge with</b>. To charge for : facturer.",
              "ex": "She was charged with money laundering.",
              "exfr": "Elle a été inculpée de blanchiment d'argent.",
              "carte": {
                "fr": "inculpé de / pour",
                "en": "charged with"
              }
            },
            {
              "re": [
                "where they (have|has) been"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "where they have been charged",
              "juste": "where they were charged",
              "test": "The president and his wife were captured in Caracas on 3 January by US troops before being flown to New York, where they have been charged with drug trafficking.",
              "pourquoi": "La phrase raconte une suite d'événements passés et datés (capturés le 3 janvier, puis transportés, puis inculpés) : tout le récit est au prétérit. Le present perfect romprait la chronologie.",
              "regle": "Récit d'événements passés : <b>prétérit</b> d'un bout à l'autre.",
              "ex": "They landed in New York, where they were charged.",
              "exfr": "Ils ont atterri à New York, où ils ont été inculpés.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present perfect ou prétérit"
              },
              "carte": {
                "fr": "où ils ont été inculpés",
                "en": "where they were charged"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "Cet événement a permis à Gannon Van Dyke de ((convertir)) [[sa mise]] de 33 000 dollars environ en plus de 409 000 dollars (soit 383 000 euros) de gains.",
      "cartes": [
        {
          "id": "ddb9b687cc",
          "fr": "transformer qqch en qqch",
          "en": "to turn sth into sth",
          "re": "(turn|turned|turning|turns) ([^ ]+ ){1,8}into"
        }
      ],
      "aides": [
        {
          "fr": "la mise (d'un pari)",
          "en": "the stake"
        }
      ],
      "proposition": "This event allowed Gannon Van Dyke to turn his stake of about 33,000 dollars into more than 409,000 dollars (or 383,000 euros) in winnings.",
      "autres": [
        "This event enabled Gannon Van Dyke to convert his roughly $33,000 bet into over $409,000 (about €383,000) in winnings."
      ],
      "tests": [
        "Thanks to this event, Gannon Van Dyke turned his wager of approximately 33,000 dollars into more than 409,000 dollars, i.e. 383,000 euros, in winnings.",
        "This event made it possible for Gannon Van Dyke to turn a stake of around $33,000 into winnings of more than $409,000 (that is, €383,000)."
      ],
      "morceaux": [
        {
          "fr": "Cet événement a permis à Gannon Van Dyke de",
          "en": "This event allowed Gannon Van Dyke to",
          "pourquoi": "Permettre à quelqu'un de faire : to allow (ou enable) somebody to do, sans préposition devant la personne. Prétérit (allowed) : l'événement est passé et daté.",
          "pts": 1,
          "ok": [
            "(this|that|the) (event|development|operation|capture|arrest|raid) (allowed|enabled|permitted) (gannon )?van dyke to",
            "(this|that|the) (event|development|operation|capture|arrest|raid) let (gannon )?van dyke",
            "(this|that|the) (event|development|operation|capture|arrest|raid) made it possible for (gannon )?van dyke to",
            "(thanks to|because of|with|following|after) (this|that|the) (event|development|operation|capture|arrest|raid) (gannon )?van dyke (was able to|could|managed to|succeeded in|turned|converted|got to|was allowed to)"
          ],
          "fautes": [
            {
              "re": [
                "(allowed|enabled|permitted|let|made possible) to (gannon )?van dyke"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "allowed to Gannon Van Dyke to",
              "juste": "allowed Gannon Van Dyke to",
              "test": "This event allowed to Gannon Van Dyke to turn his stake of about 33,000 dollars into more than 409,000 dollars (or 383,000 euros) in winnings.",
              "pourquoi": "Le « à » de « permettre à quelqu'un » ne se traduit pas : allow et enable sont suivis directement de la personne, puis de to + verbe. Allowed to Gannon Van Dyke est un calque.",
              "regle": "Permettre à qqn de faire : <b>allow / enable + qqn + to + base verbale</b>.",
              "ex": "The deal allowed the company to grow.",
              "exfr": "L'accord a permis à l'entreprise de se développer.",
              "lecon": {
                "n": 23,
                "ancre": "verbes-gerondif",
                "titre": "Allow, enable + complément + to"
              },
              "carte": {
                "fr": "permettre à qqn de faire qqch",
                "en": "to allow sb to do sth"
              }
            },
            {
              "re": [
                "(this|that|the) (event|development|operation|capture|arrest|raid) (has|have) (allowed|enabled|permitted|let|made it possible)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "this event has allowed",
              "juste": "this event allowed",
              "test": "This event has allowed Gannon Van Dyke to turn his stake of about 33,000 dollars into more than 409,000 dollars (or 383,000 euros) in winnings.",
              "pourquoi": "Le gain date de janvier 2026, quand Maduro a été capturé : c'est un fait passé et révolu, donc au prétérit. Le passé composé français « a permis » ne se rend pas automatiquement par le present perfect.",
              "regle": "Fait passé et révolu : <b>prétérit</b> (allowed).",
              "ex": "The capture allowed him to collect his winnings.",
              "exfr": "La capture lui a permis de toucher ses gains.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present perfect ou prétérit"
              },
              "carte": {
                "fr": "a permis à qqn de",
                "en": "allowed sb to"
              }
            }
          ]
        },
        {
          "fr": "convertir sa mise de 33 000 dollars environ",
          "en": "turn his stake of about 33,000 dollars",
          "pourquoi": "Convertir une somme en une autre : to turn something into something (ou to convert into). La mise d'un pari : the stake (ou the bet, the wager). Environ se place devant le nombre : about 33,000 dollars. Sa mise : his stake, car le parieur est un homme.",
          "pts": 1.25,
          "ok": [
            "(turn|turned|turning|convert|converted|converting|transform|transformed|transforming|parlay|parlayed|grow|grew) (his|a|an|the) (stake|bet|bets|wager|wagers|initial stake|initial bet|initial wager|original stake|original bet|outlay|initial outlay|investment|initial investment) of (about|around|roughly|approximately|some|nearly|almost|close to|an estimated|approx) (33000|33 thousand)( dollars| usd| us dollars)?",
            "(turn|turned|turning|convert|converted|converting|transform|transformed|transforming|parlay|parlayed|grow|grew) (his|a|an|the) (stake|bet|bets|wager|wagers|initial stake|initial bet|initial wager|original stake|original bet|outlay|initial outlay|investment|initial investment) of (33000|33 thousand)( dollars| usd)? (approximately|or so)",
            "(turn|turned|turning|convert|converted|converting|transform|transformed|transforming|parlay|parlayed|grow|grew) (his )?(a )?(about|around|roughly|approximately|some|nearly|almost|close to|an estimated|approx) (33000|33 thousand)( dollar| dollars| usd)? (stake|bet|bets|wager|wagers|initial stake|initial bet|initial wager|original stake|original bet|outlay|initial outlay|investment|initial investment)"
          ],
          "fautes": [
            {
              "re": [
                "her (stake|bet|bets|wager|wagers|investment|outlay)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "her stake",
              "juste": "his stake",
              "test": "This event allowed Gannon Van Dyke to turn her stake of about 33,000 dollars into more than 409,000 dollars (or 383,000 euros) in winnings.",
              "pourquoi": "Le possessif s'accorde avec le possesseur : la mise appartient à Gannon Van Dyke, un homme, donc his. Le genre de « mise » ne compte pas.",
              "regle": "Possessif accordé avec le <b>possesseur</b> : his stake (à lui).",
              "ex": "He doubled his stake in a week.",
              "exfr": "Il a doublé sa mise en une semaine.",
              "lecon": {
                "n": 3,
                "ancre": "possessifs",
                "titre": "Les possessifs : his ou her"
              },
              "carte": {
                "fr": "sa mise (à lui)",
                "en": "his stake"
              }
            },
            {
              "re": [
                "(33000|33 thousand) (dollars |usd )?(about|around|environ)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "33,000 dollars about",
              "juste": "about 33,000 dollars",
              "test": "This event allowed Gannon Van Dyke to turn his stake of 33,000 dollars about into more than 409,000 dollars (or 383,000 euros) in winnings.",
              "pourquoi": "En français, environ peut suivre le nombre ; en anglais, about et around se placent toujours devant : about 33,000 dollars.",
              "regle": "Environ : <b>about / around / roughly + nombre</b>.",
              "ex": "The bet cost him about 33,000 dollars.",
              "exfr": "Le pari lui a coûté 33 000 dollars environ.",
              "carte": {
                "fr": "33 000 dollars environ",
                "en": "about 33,000 dollars"
              }
            },
            {
              "re": [
                "33 thousands"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "33 thousands dollars",
              "juste": "33 thousand dollars",
              "test": "This event allowed Gannon Van Dyke to turn his stake of about 33 thousands dollars into more than 409,000 dollars (or 383,000 euros) in winnings.",
              "pourquoi": "Après un nombre, thousand (comme hundred et million) reste invariable : 33 thousand dollars. Thousands (avec s) ne s'emploie que seul, pour une quantité vague : thousands of dollars.",
              "regle": "Nombre + <b>thousand</b>, sans s (33 thousand). Thousands of : des milliers de.",
              "ex": "He won 409 thousand dollars.",
              "exfr": "Il a gagné 409 000 dollars.",
              "lecon": {
                "n": 11,
                "ancre": "grands-nombres",
                "titre": "Hundred, thousand : invariables après un nombre"
              },
              "carte": {
                "fr": "33 000 dollars",
                "en": "33 thousand dollars (sans s)"
              }
            },
            {
              "re": [
                "mise"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "his mise",
              "juste": "his stake",
              "test": "This event allowed Gannon Van Dyke to turn his mise of about 33,000 dollars into more than 409,000 dollars (or 383,000 euros) in winnings.",
              "pourquoi": "Mise est un mot français. Au jeu, la somme que l'on parie s'appelle the stake (ou the bet, the wager).",
              "regle": "La mise : <b>the stake</b>.",
              "ex": "The stakes are high.",
              "exfr": "Les enjeux (les mises) sont élevés.",
              "carte": {
                "fr": "la mise",
                "en": "the stake"
              }
            }
          ]
        },
        {
          "fr": "en plus de 409 000 dollars",
          "en": "into more than 409,000 dollars",
          "pourquoi": "Turn (ou convert) something into something : « en » se dit into. « Plus de » devant un nombre : more than (ou over), jamais more of.",
          "pts": 0.75,
          "ok": [
            "into (more than|over|upwards of|in excess of|above|just over) (409000|409 thousand|4 hundred (and )?9 thousand)",
            "into (winnings|gains|profits?|a payout|payouts|a profit|a windfall|a haul|returns) of (more than|over|upwards of|in excess of|above|just over) (409000|409 thousand|4 hundred (and )?9 thousand)"
          ],
          "fautes": [
            {
              "re": [
                "(more|plus) (of|de) (409000|409 thousand|4 hundred (and )?9 thousand)"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "more of 409,000 dollars",
              "juste": "more than 409,000 dollars",
              "test": "This event allowed Gannon Van Dyke to turn his stake of about 33,000 dollars into more of 409,000 dollars (or 383,000 euros) in winnings.",
              "pourquoi": "« Plus de » + nombre ne se calque pas : en anglais, une quantité supérieure à un nombre se dit more than (ou over). More of veut dire « davantage de » (more of the same).",
              "regle": "Plus de + nombre : <b>more than</b>, <b>over</b>.",
              "ex": "More than 400,000 dollars changed hands.",
              "exfr": "Plus de 400 000 dollars ont changé de mains.",
              "carte": {
                "fr": "plus de (+ nombre)",
                "en": "more than, over"
              }
            },
            {
              "re": [
                "in (more than|over|upwards of|in excess of|above|just over) (409000|409 thousand|4 hundred (and )?9 thousand)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "in more than 409,000 dollars",
              "juste": "into more than 409,000 dollars",
              "test": "This event allowed Gannon Van Dyke to turn his stake of about 33,000 dollars in more than 409,000 dollars (or 383,000 euros) in winnings.",
              "pourquoi": "Turn et convert se construisent avec into quand on change une chose en une autre (turn water into ice). In indique où l'on est, pas ce que l'on devient.",
              "regle": "Transformer, convertir en : <b>turn / convert + into</b>.",
              "ex": "He turned a small bet into a fortune.",
              "exfr": "Il a transformé un petit pari en fortune.",
              "carte": {
                "fr": "convertir qqch en qqch",
                "en": "to turn sth into sth"
              }
            },
            {
              "re": [
                "409 thousands"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "409 thousands dollars",
              "juste": "409 thousand dollars",
              "test": "This event allowed Gannon Van Dyke to turn his stake of about 33,000 dollars into more than 409 thousands dollars (or 383,000 euros) in winnings.",
              "pourquoi": "Après un nombre, thousand reste invariable : 409 thousand dollars. Le s n'apparaît que dans thousands of, pour une quantité vague.",
              "regle": "Nombre + <b>thousand</b>, sans s.",
              "ex": "The firm hired two thousand people.",
              "exfr": "L'entreprise a recruté deux mille personnes.",
              "lecon": {
                "n": 11,
                "ancre": "grands-nombres",
                "titre": "Hundred, thousand : invariables après un nombre"
              },
              "carte": {
                "fr": "409 000",
                "en": "409 thousand (sans s)"
              }
            }
          ]
        },
        {
          "fr": "(soit 383 000 euros)",
          "en": "(or 383,000 euros)",
          "pourquoi": "« Soit » (c'est-à-dire, pour une conversion) : or, that is, i.e. On peut écrire 383,000 euros ou €383,000 ; en anglais, la virgule sépare les milliers.",
          "pts": 0.5,
          "ok": [
            "(or|that is|that is to say|i e|ie|equivalent to|which is|roughly|about|around|some|equal to|worth|approximately|nearly|almost|amounting to|or about|or around|or roughly|or some|equaling|equalling)( about| around| roughly| some| approximately| nearly)? (eur |euros )?(383000|383 thousand|3 hundred (and )?83 thousand)"
          ],
          "fautes": [
            {
              "re": [
                "(either|so|whether|be) (383000|383 thousand|3 hundred (and )?83 thousand)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "so 383,000 euros",
              "juste": "or 383,000 euros",
              "test": "This event allowed Gannon Van Dyke to turn his stake of about 33,000 dollars into more than 409,000 dollars (so 383,000 euros) in winnings.",
              "pourquoi": "Soit, devant une conversion, veut dire « c'est-à-dire » : or, that is ou i.e. So (donc) ou either (soit… soit) ont un autre sens.",
              "regle": "Soit (c'est-à-dire) : <b>or</b>, <b>that is</b>, <b>i.e.</b>",
              "ex": "He won 409,000 dollars, or about 383,000 euros.",
              "exfr": "Il a gagné 409 000 dollars, soit environ 383 000 euros.",
              "carte": {
                "fr": "soit (c'est-à-dire)",
                "en": "or, that is"
              }
            },
            {
              "re": [
                "383 thousands"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "383 thousands euros",
              "juste": "383 thousand euros",
              "test": "This event allowed Gannon Van Dyke to turn his stake of about 33,000 dollars into more than 409,000 dollars (or 383 thousands euros) in winnings.",
              "pourquoi": "Après un nombre, thousand reste invariable : 383 thousand euros.",
              "regle": "Nombre + <b>thousand</b>, sans s.",
              "ex": "It cost three thousand euros.",
              "exfr": "Cela a coûté trois mille euros.",
              "lecon": {
                "n": 11,
                "ancre": "grands-nombres",
                "titre": "Hundred, thousand : invariables après un nombre"
              },
              "carte": {
                "fr": "383 000 euros",
                "en": "383 thousand euros"
              }
            }
          ]
        },
        {
          "fr": "de gains.",
          "en": "in winnings",
          "pourquoi": "Les gains d'un pari : winnings (ou gains, a payout). Après une somme, l'anglais dit 409,000 dollars in winnings.",
          "pts": 0.5,
          "ok": [
            "(winnings|gains|profits?|payouts?|returns|windfall|haul)"
          ],
          "fautes": [
            {
              "re": [
                "wins"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "in wins",
              "juste": "in winnings",
              "test": "This event allowed Gannon Van Dyke to turn his stake of about 33,000 dollars into more than 409,000 dollars (or 383,000 euros) in wins.",
              "pourquoi": "A win, c'est une victoire (dans un match, une élection). L'argent gagné au jeu se dit winnings, toujours au pluriel.",
              "regle": "Les gains (au jeu) : <b>winnings</b>. A win : une victoire.",
              "ex": "He collected his winnings the next day.",
              "exfr": "Il a touché ses gains le lendemain.",
              "carte": {
                "fr": "des gains (au jeu)",
                "en": "winnings"
              }
            },
            {
              "re": [
                "benefits?"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "in benefits",
              "juste": "in winnings",
              "test": "This event allowed Gannon Van Dyke to turn his stake of about 33,000 dollars into more than 409,000 dollars (or 383,000 euros) in benefits.",
              "pourquoi": "Benefits est un faux ami : ce sont des avantages, ou des prestations sociales (unemployment benefits). L'argent gagné à un pari se dit winnings ; un bénéfice d'entreprise, a profit.",
              "regle": "Gains au jeu : <b>winnings</b>. Benefits : avantages, aides sociales.",
              "ex": "His winnings topped 400,000 dollars.",
              "exfr": "Ses gains ont dépassé 400 000 dollars.",
              "carte": {
                "fr": "des gains",
                "en": "winnings (benefits = avantages)"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "Le militaire de 38 ans, qui a affirmé ne pas avoir eu conscience d'[[enfreindre la loi]] avec ses paris, connaîtra ((sa peine)) le 25 juin.",
      "cartes": [
        {
          "id": "6ada058eb0",
          "fr": "une peine",
          "en": "a sentence",
          "re": "(sentence|sentenced|sentencing)"
        }
      ],
      "aides": [
        {
          "fr": "enfreindre la loi",
          "en": "to break the law"
        }
      ],
      "proposition": "The 38-year-old soldier, who claimed he had not been aware that he was breaking the law with his bets, will be sentenced on 25 June.",
      "autres": [
        "The 38-year-old serviceman, who said he did not know he was breaking the law with his bets, will learn his sentence on June 25."
      ],
      "tests": [
        "The soldier, aged 38, who stated that he had been unaware of breaking the law through his bets, is due to be sentenced on June 25th.",
        "The 38-year-old staff sergeant, who claimed not to have been aware that he was violating the law with his wagers, will be sentenced on the 25th of June."
      ],
      "morceaux": [
        {
          "fr": "Le militaire de 38 ans,",
          "en": "The 38-year-old soldier",
          "pourquoi": "L'âge devant le nom forme un adjectif composé, avec des traits d'union et year au singulier : a 38-year-old soldier. On peut aussi écrire the soldier, 38, ou the soldier, aged 38. Un militaire : a soldier.",
          "pts": 0.75,
          "ok": [
            "(the )?38 year old( us| american| army)? (soldier|serviceman|service member|staff sergeant|sergeant|army sergeant|military man|man|nco|noncommissioned officer|non commissioned officer|army soldier|us soldier|american soldier)",
            "(the )?(us |american |army )?(soldier|serviceman|service member|staff sergeant|sergeant|army sergeant|military man|man|nco|noncommissioned officer|non commissioned officer|army soldier|us soldier|american soldier) (aged 38|38|who is 38|38 years old|38 years of age)"
          ],
          "fautes": [
            {
              "re": [
                "38 years old (soldier|serviceman|military|man|sergeant|staff|service|nco|army)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "the 38 years old soldier",
              "juste": "the 38-year-old soldier",
              "test": "The 38 years old soldier, who claimed he had not been aware that he was breaking the law with his bets, will be sentenced on 25 June.",
              "pourquoi": "Placé devant le nom, le groupe « 38 ans » devient un adjectif : il prend des traits d'union et year reste au singulier, car un adjectif anglais ne prend jamais de s (a 38-year-old soldier). Après le verbe, on écrit en revanche he is 38 years old.",
              "regle": "Âge devant le nom : <b>a 38-year-old soldier</b> (traits d'union, sans s).",
              "ex": "A 20-year-old student was arrested.",
              "exfr": "Un étudiant de 20 ans a été arrêté.",
              "lecon": {
                "n": 11,
                "ancre": "mesures",
                "titre": "Nombre + nom devant un nom : a ten-year project"
              },
              "carte": {
                "fr": "le militaire de 38 ans",
                "en": "the 38-year-old soldier"
              }
            },
            {
              "re": [
                "of 38 (years|year)( old)?"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "the soldier of 38 years",
              "juste": "the 38-year-old soldier",
              "test": "The soldier of 38 years, who claimed he had not been aware that he was breaking the law with his bets, will be sentenced on 25 June.",
              "pourquoi": "Le « de » de « de 38 ans » ne se calque pas par of : l'anglais met l'âge devant le nom (a 38-year-old soldier) ou après, entre virgules (the soldier, 38,).",
              "regle": "Âge : <b>a 38-year-old soldier</b> ou <b>the soldier, 38,</b>.",
              "ex": "The 52-year-old minister resigned.",
              "exfr": "Le ministre de 52 ans a démissionné.",
              "carte": {
                "fr": "un homme de 38 ans",
                "en": "a 38-year-old man"
              }
            },
            {
              "re": [
                "the (38 years? old )?military (of|aged|who|38|which|that)"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "the military",
              "juste": "the soldier",
              "test": "The 38-year-old military, who claimed he had not been aware that he was breaking the law with his bets, will be sentenced on 25 June.",
              "pourquoi": "The military, nom, désigne l'armée tout entière (the US military). Un militaire, c'est une personne : a soldier, a serviceman.",
              "regle": "Un militaire : <b>a soldier</b>, <b>a serviceman</b>. The military : l'armée.",
              "ex": "The soldier was tried in Manhattan.",
              "exfr": "Le militaire a été jugé à Manhattan.",
              "carte": {
                "fr": "le militaire (la personne)",
                "en": "the soldier"
              }
            }
          ]
        },
        {
          "fr": "qui a affirmé",
          "en": "who claimed",
          "pourquoi": "Relatif sujet pour une personne : who. Affirmer (au procès) : to claim, to say, to insist ; le prétérit claimed raconte ce qu'il a dit.",
          "pts": 0.5,
          "ok": [
            "who (has |had )?(claimed|said|stated|asserted|maintained|insisted|argued|contended|affirmed|alleged|testified|told the court|told jurors|told the jury)"
          ],
          "fautes": [
            {
              "re": [
                "which (has |had )?(claimed|said|stated|affirmed|asserted|maintained|insisted|argued)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "which claimed",
              "juste": "who claimed",
              "test": "The 38-year-old soldier, which claimed he had not been aware that he was breaking the law with his bets, will be sentenced on 25 June.",
              "pourquoi": "Which ne s'emploie que pour une chose ou une idée. Pour une personne (le militaire), le relatif sujet est who.",
              "regle": "Relatif sujet : <b>who</b> (personne), <b>which</b> (chose).",
              "ex": "The soldier, who denied the charges, was convicted.",
              "exfr": "Le militaire, qui niait les accusations, a été reconnu coupable.",
              "lecon": {
                "n": 26,
                "ancre": "sujet",
                "titre": "Who, which, that sujets"
              },
              "carte": {
                "fr": "le militaire, qui…",
                "en": "the soldier, who…"
              }
            }
          ]
        },
        {
          "fr": "ne pas avoir eu conscience d'enfreindre la loi",
          "en": "he had not been aware that he was breaking the law",
          "pourquoi": "Avoir conscience de : to be aware of (ou that). Enfreindre la loi : to break the law. Au discours rapporté, on écrit he had not been aware that he was breaking the law, ou plus court not to have been aware of breaking the law (of + V-ing).",
          "pts": 1,
          "ok": [
            "(not to have been (aware|conscious)|not having been (aware|conscious)|to have been unaware|having been unaware|not being (aware|conscious)|being unaware|he (had not been|was not|has not been) (aware|conscious)|he (had been|was) unaware|he (did not|had not) (realize|realized|know|known|understand|understood|grasp)|he had no idea|not to have (realized|known|understood)|not having (realized|known|understood)|not to be (aware|conscious)|to be unaware)((( that| whether)? he (was|had been|would be|were)| of| that|)( breaking| violating| breaching| infringing| contravening| flouting| in breach of| in violation of| going against)( the| any)? (law|laws|rules)|( that)? (his bets|the bets|they|these bets|his betting) (broke|violated|breached|were breaking|were violating|was breaking|was violating|were illegal|was illegal))"
          ],
          "fautes": [
            {
              "re": [
                "conscience",
                "consciousness"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "had no conscience",
              "juste": "was not aware",
              "test": "The 38-year-old soldier, who claimed he had had no conscience that he was breaking the law with his bets, will be sentenced on 25 June.",
              "pourquoi": "Conscience, en anglais, c'est la conscience morale (to have a guilty conscience : avoir mauvaise conscience). Avoir conscience de quelque chose (le savoir) se dit to be aware of, to be conscious of.",
              "regle": "Avoir conscience de : <b>to be aware of / that</b>. A conscience : la conscience morale.",
              "ex": "He was not aware of the risk.",
              "exfr": "Il n'avait pas conscience du risque.",
              "carte": {
                "fr": "avoir conscience de qqch",
                "en": "to be aware of sth"
              }
            },
            {
              "re": [
                "(aware|conscious) (to|of to) (break|violate|infringe|breach|contravene)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "aware to break the law",
              "juste": "aware of breaking the law",
              "test": "The 38-year-old soldier, who claimed he had not been aware to break the law with his bets, will be sentenced on 25 June.",
              "pourquoi": "Aware se construit avec of + nom ou V-ing (aware of breaking the law), ou avec that + proposition (aware that he was breaking the law), jamais avec to + verbe.",
              "regle": "Be aware <b>of + V-ing</b> ou <b>that + sujet + verbe</b>.",
              "ex": "She was aware of breaking the rules.",
              "exfr": "Elle avait conscience d'enfreindre le règlement.",
              "lecon": {
                "n": 23,
                "ancre": "prepositions",
                "titre": "Préposition + V-ing"
              },
              "carte": {
                "fr": "avoir conscience de faire qqch",
                "en": "to be aware of doing sth"
              }
            },
            {
              "re": [
                "infract",
                "infracted",
                "infracting",
                "infractioning"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "infracted the law",
              "juste": "broke the law",
              "test": "The 38-year-old soldier, who claimed he had not been aware that he was infracting the law with his bets, will be sentenced on 25 June.",
              "pourquoi": "Le verbe to infract n'existe pas en anglais courant. Enfreindre la loi se dit to break the law (ou to violate, to breach the law) ; une infraction, an offence.",
              "regle": "Enfreindre la loi : <b>to break the law</b>, to violate the law.",
              "ex": "Nobody is allowed to break the law.",
              "exfr": "Personne n'a le droit d'enfreindre la loi.",
              "carte": {
                "fr": "enfreindre la loi",
                "en": "to break the law"
              }
            }
          ]
        },
        {
          "fr": "avec ses paris,",
          "en": "with his bets",
          "pourquoi": "Avec ses paris : with his bets (ou through his bets, by betting). His, car le parieur est un homme.",
          "pts": 0.5,
          "ok": [
            "(with|through|by|via|in placing|by placing|by making|in making) (his |these |those |the |such )?(bets|wagers|betting)",
            "by (betting|gambling|wagering)",
            "(his|the) (bets|wagers) (broke|violated|breached|were breaking|were violating)"
          ],
          "fautes": [
            {
              "re": [
                "(her|its) (bets|wagers)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "with her bets",
              "juste": "with his bets",
              "test": "The 38-year-old soldier, who claimed he had not been aware that he was breaking the law with her bets, will be sentenced on 25 June.",
              "pourquoi": "Le possessif s'accorde avec le possesseur : les paris sont ceux du militaire, un homme, donc his bets. Its ne vaut que pour une chose ou un animal.",
              "regle": "Possessif accordé avec le <b>possesseur</b> : his (à lui), her (à elle), its (à une chose).",
              "ex": "He lost his bets.",
              "exfr": "Il a perdu ses paris.",
              "lecon": {
                "n": 3,
                "ancre": "possessifs",
                "titre": "Les possessifs : his ou her"
              },
              "carte": {
                "fr": "ses paris (à lui)",
                "en": "his bets"
              }
            }
          ]
        },
        {
          "fr": "connaîtra sa peine",
          "en": "will be sentenced",
          "pourquoi": "« Connaître sa peine » se dit to be sentenced (être condamné à une peine), ou to learn his sentence. Le futur se fait avec will (ou is to, is due to pour un rendez-vous fixé).",
          "pts": 0.75,
          "ok": [
            "(will|is to|is due to|is set to|is scheduled to|is expected to|shall) (be sentenced|learn (of )?his (sentence|penalty|punishment)|find out his (sentence|penalty|punishment)|hear his (sentence|penalty)|receive his (sentence|penalty|punishment)|discover his (sentence|penalty)|be handed (down )?his sentence|be given his sentence)",
            "(his )?sentencing (will take place|is scheduled|is set|is due|will be|is expected)( for| on)?",
            "(his )?sentence (will be|is to be|is due to be|is set to be|is expected to be) (handed down|announced|pronounced|delivered|given|known|revealed)",
            "(will )?(face|faces) sentencing"
          ],
          "fautes": [
            {
              "re": [
                "(will )?(know|knows) (his |her |the )?(sentence|penalty|punishment|pain|peine)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "will know his sentence",
              "juste": "will be sentenced",
              "test": "The 38-year-old soldier, who claimed he had not been aware that he was breaking the law with his bets, will know his sentence on 25 June.",
              "pourquoi": "Connaître, au sens d'« apprendre », ne se rend pas par know, qui veut dire savoir déjà. Pour une peine, l'anglais dit to be sentenced, ou to learn one's sentence.",
              "regle": "Connaître sa peine : <b>to be sentenced</b>, to learn one's sentence.",
              "ex": "He will be sentenced next month.",
              "exfr": "Il connaîtra sa peine le mois prochain.",
              "carte": {
                "fr": "connaître sa peine",
                "en": "to be sentenced"
              }
            },
            {
              "re": [
                "(his|her|the) (pain|peine)"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "his pain",
              "juste": "his sentence",
              "test": "The 38-year-old soldier, who claimed he had not been aware that he was breaking the law with his bets, will learn his pain on 25 June.",
              "pourquoi": "Pain est un faux ami : c'est la douleur (to be in pain : souffrir). La peine prononcée par un tribunal se dit a sentence.",
              "regle": "Une peine (de justice) : <b>a sentence</b>. Pain : la douleur.",
              "ex": "The judge handed down a heavy sentence.",
              "exfr": "Le juge a prononcé une lourde peine.",
              "carte": {
                "fr": "une peine (de justice)",
                "en": "a sentence"
              }
            }
          ]
        },
        {
          "fr": "le 25 juin.",
          "en": "on 25 June",
          "pourquoi": "Devant une date : on (on 25 June, ou on June 25 en anglais américain).",
          "pts": 0.5,
          "ok": [
            "(on|for) ((the )?(25|25th) (of )?june|june (the )?(25|25th))"
          ],
          "fautes": [
            {
              "re": [
                "(in|at) (the )?(25|25th) (of )?june",
                "in june (the )?(25|25th)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "in 25 June",
              "juste": "on 25 June",
              "test": "The 38-year-old soldier, who claimed he had not been aware that he was breaking the law with his bets, will be sentenced in 25 June.",
              "pourquoi": "Un jour précis prend on : on 25 June. In se réserve au mois ou à l'année seuls (in June).",
              "regle": "<b>On</b> + date. <b>In</b> + mois, année.",
              "ex": "The hearing will take place on 25 June.",
              "exfr": "L'audience aura lieu le 25 juin.",
              "lecon": {
                "n": 9,
                "ancre": "temps-detail",
                "titre": "In, on, at : la position dans le temps"
              },
              "carte": {
                "fr": "le 25 juin",
                "en": "on 25 June"
              }
            },
            {
              "re": [
                "juin"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "juin",
              "juste": "June",
              "test": "The 38-year-old soldier, who claimed he had not been aware that he was breaking the law with his bets, will be sentenced on 25 juin.",
              "pourquoi": "Les noms de mois s'écrivent en anglais, avec une majuscule : June.",
              "regle": "Les mois : <b>June, July, August…</b>, toujours avec une majuscule.",
              "ex": "The verdict came in June.",
              "exfr": "Le verdict est tombé en juin.",
              "carte": {
                "fr": "juin",
                "en": "June"
              }
            }
          ]
        }
      ]
    }
  ],
  "difficulte": {
    "note": 3,
    "texte": "Un vocabulaire précis (grades militaires, paris, justice), le passif au prétérit, le plus-que-parfait et des nombres à écrire à l'anglaise."
  },
  "image": {
    "src": "flashcards/themes/images/2026-12-19-polymarket.webp",
    "alt": "Logo de Polymarket devant des lignes de cotes de paris floues et colorées",
    "legende": "Le logo de Polymarket devant des cotes de paris défilant à l'écran (photo d'illustration).",
    "credit": "Samuel Boivin / NurPhoto / AFP, via franceinfo"
  }
};
