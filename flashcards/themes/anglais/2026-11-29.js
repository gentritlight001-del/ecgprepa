/* Thème du jour d'anglais, 29 novembre 2026 (voir CLAUDE.md, « Thème du jour »).
   Phrases tirées de Le Monde, « La rapporteuse de l'ONU pour les Palestiniens, Francesca Albanese, part pour le
   Mexique, après avoir été refoulée par le Costa Rica » (28 novembre 2026), raccourcies en décembre 2026 à la demande
   du propriétaire (chaque phrase sur 3 lignes au plus) :
   https://www.lemonde.fr/international/article/2026/11/28/la-rapporteure-de-l-onu-pour-les-palestiniens-francesca-albanese-part-pour-le-mexique-apres-avoir-ete-refoulee-par-le-costa-rica_6816123_3210.html
   ((…)) = mot d'une carte du paquet d'anglais (cartes, dans l'ordre) ; [[…]] = mot nouveau (aides, dans l'ordre).
   Motifs `ok` et `re` : expressions régulières en minuscules, sans accents, nombres en chiffres, orthographe
   américaine, jamais de tiret (flashcards/theme-correcteur.js). */
window.ECG_THEMES_DONNEES = window.ECG_THEMES_DONNEES || {};
window.ECG_THEMES_DONNEES["anglais/2026-11-29"] = {
  "langue": "anglais",
  "date": "2026-11-29",
  "titre": "Refoulée par le Costa Rica, Francesca Albanese part pour le Mexique",
  "source": {
    "media": "Le Monde",
    "titre": "La rapporteuse de l'ONU pour les Palestiniens, Francesca Albanese, part pour le Mexique, après avoir été refoulée par le Costa Rica",
    "date": "28 novembre 2026",
    "url": "https://www.lemonde.fr/international/article/2026/11/28/la-rapporteure-de-l-onu-pour-les-palestiniens-francesca-albanese-part-pour-le-mexique-apres-avoir-ete-refoulee-par-le-costa-rica_6816123_3210.html"
  },
  "phrases": [
    {
      "fr": "Mme Albanese a pris la parole vendredi depuis l'aéroport de San José, où elle était arrivée la veille pour recevoir [[un titre de docteure honoris causa]].",
      "cartes": [],
      "aides": [
        {
          "fr": "un titre de docteur honoris causa",
          "en": "an honorary doctorate"
        }
      ],
      "proposition": "Ms Albanese spoke out on Friday from San José airport, where she had arrived the day before to receive an honorary doctorate.",
      "autres": [
        "On Friday, Ms Albanese spoke from the airport in San José, where she had landed the previous day to be awarded an honorary doctorate."
      ],
      "tests": [
        "Ms Albanese took the floor on Friday at San José airport, where she had arrived the day before in order to receive an honorary degree.",
        "Ms Albanese spoke out on Friday from San José's airport, where she arrived the day before to collect an honorary doctorate."
      ],
      "morceaux": [
        {
          "fr": "Mme Albanese a pris la parole vendredi",
          "en": "Ms Albanese spoke out on Friday",
          "pourquoi": "« Prendre la parole » se dit speak, ou speak out (s'exprimer publiquement), ou take the floor. Vendredi situe le fait dans le passé : prétérit, spoke, et on devant un jour de la semaine. Mme devient Ms.",
          "pts": 1,
          "ok": [
            "((ms |mrs )?(francesca )?albanese) (spoke( out)?|took the floor|made a statement|gave a speech|delivered a speech|made a speech|spoke publicly|addressed (the )?(media|press|reporters|journalists|audience|ceremony)) (on )?friday",
            "(on )?friday ((ms |mrs )?(francesca )?albanese) (spoke( out)?|took the floor|made a statement|gave a speech|delivered a speech|made a speech|spoke publicly|addressed (the )?(media|press|reporters|journalists|audience|ceremony))",
            "((ms |mrs )?(francesca )?albanese) (on )?friday (spoke( out)?|took the floor|made a statement|gave a speech|delivered a speech|made a speech|spoke publicly|addressed (the )?(media|press|reporters|journalists|audience|ceremony))"
          ],
          "fautes": [
            {
              "re": [
                "took the word",
                "take the word",
                "taken the word",
                "takes the word",
                "taking the word",
                "took word"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "took the word",
              "juste": "spoke / took the floor",
              "test": "Ms Albanese took the word on Friday from San José airport, where she had arrived the day before to receive an honorary doctorate.",
              "pourquoi": "« Prendre la parole » ne se calque pas : « take the word » n'a pas de sens en anglais (the word, c'est le mot). On dit speak, speak out (s'exprimer publiquement) ou take the floor (dans une assemblée).",
              "regle": "Prendre la parole : <b>to speak</b>, <b>to speak out</b>, <b>to take the floor</b>.",
              "ex": "The minister spoke out against the decision.",
              "exfr": "Le ministre a pris la parole contre la décision.",
              "carte": {
                "fr": "prendre la parole",
                "en": "to speak (out), to take the floor"
              }
            },
            {
              "re": [
                "mme",
                "madame",
                "madam"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "Mme Albanese",
              "juste": "Ms Albanese",
              "test": "Mme Albanese spoke out on Friday from San José airport, where she had arrived the day before to receive an honorary doctorate.",
              "pourquoi": "Mme est l'abréviation française de madame. En anglais, devant le nom d'une femme, la presse écrit Ms, qui ne dit rien de sa situation de famille ; madam ne s'emploie que seul, pour s'adresser à quelqu'un (Yes, madam).",
              "regle": "Devant un nom de femme : <b>Ms</b> Albanese (Mrs pour une femme mariée qui le souhaite). Devant un nom d'homme : <b>Mr</b>.",
              "ex": "Ms Albanese is a UN special rapporteur.",
              "exfr": "Mme Albanese est rapporteuse spéciale de l'ONU.",
              "carte": {
                "fr": "Mme Albanese",
                "en": "Ms Albanese"
              }
            },
            {
              "re": [
                "((ms |mrs )?(francesca )?albanese) (has|have) (spoken|taken the floor|made a statement)",
                "she has (spoken|taken the floor)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "Ms Albanese has spoken on Friday",
              "juste": "Ms Albanese spoke on Friday",
              "test": "Ms Albanese has spoken out on Friday from San José airport, where she had arrived the day before to receive an honorary doctorate.",
              "pourquoi": "Vendredi situe la prise de parole à un moment passé précis : le prétérit s'impose, spoke. Le present perfect (has spoken) relie le passé au présent sans le dater ; avec un moment révolu, il est faux.",
              "regle": "Moment passé précis (on Friday, yesterday, in 2025) : <b>prétérit</b>, jamais le present perfect.",
              "ex": "She spoke to reporters on Friday.",
              "exfr": "Elle a parlé aux journalistes vendredi.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present perfect ou prétérit"
              },
              "carte": {
                "fr": "a pris la parole vendredi",
                "en": "spoke on Friday (prétérit + date)"
              }
            },
            {
              "re": [
                "(in|at) friday"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "in Friday",
              "juste": "on Friday",
              "test": "Ms Albanese spoke out in Friday from San José airport, where she had arrived the day before to receive an honorary doctorate.",
              "pourquoi": "Un jour de la semaine prend on (on Friday). In ne vaut que pour une période plus longue (in November, in 2026), at pour une heure.",
              "regle": "<b>On</b> + jour, date (on Friday). <b>In</b> + mois, année. <b>At</b> + heure.",
              "ex": "The court ruled on Friday.",
              "exfr": "Le tribunal a statué vendredi.",
              "lecon": {
                "n": 9,
                "ancre": "temps-detail",
                "titre": "In, on, at : la position dans le temps"
              },
              "carte": {
                "fr": "vendredi (ce vendredi-là)",
                "en": "on Friday"
              }
            }
          ]
        },
        {
          "fr": "depuis l'aéroport de San José,",
          "en": "from San José airport",
          "pourquoi": "« Depuis » a ici un sens de lieu (elle parle de là où elle se trouve) : from. L'aéroport d'une ville se dit avec le nom de la ville devant, sans of : San José airport.",
          "pts": 0.75,
          "ok": [
            "(from|at) (the )?(san jose('s)? (international )?airport|(international )?airport (of|in|at) san jose|juan santamaria (international )?airport)"
          ],
          "fautes": [
            {
              "re": [
                "since (the )?(san jose|airport)"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "since San José airport",
              "juste": "from San José airport",
              "test": "Ms Albanese spoke out on Friday since San José airport, where she had arrived the day before to receive an honorary doctorate.",
              "pourquoi": "Depuis a ici un sens de lieu : elle parle de l'aéroport, là où elle se trouve. Since ne marque que le point de départ dans le temps (since 2022) ; pour un lieu, l'anglais dit from.",
              "regle": "Depuis (lieu) : <b>from</b> (she spoke from the airport). Depuis (temps) : <b>since</b> + date, <b>for</b> + durée.",
              "ex": "The president spoke from the White House.",
              "exfr": "Le président a parlé depuis la Maison-Blanche.",
              "carte": {
                "fr": "depuis l'aéroport (lieu)",
                "en": "from the airport (since = depuis, temps)"
              }
            },
            {
              "re": [
                "aeroports?"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "aeroport",
              "juste": "airport",
              "test": "Ms Albanese spoke out on Friday from San José aeroport, where she had arrived the day before to receive an honorary doctorate.",
              "pourquoi": "Aéroport se dit airport en anglais : air (l'air) suivi de port.",
              "regle": "Un aéroport : <b>an airport</b>.",
              "ex": "The airport was closed for two hours.",
              "exfr": "L'aéroport a été fermé pendant deux heures.",
              "carte": {
                "fr": "un aéroport",
                "en": "an airport"
              }
            }
          ]
        },
        {
          "fr": "où elle était arrivée la veille",
          "en": "where she had arrived the day before",
          "pourquoi": "L'arrivée précède la prise de parole, elle-même passée : past perfect, had arrived (le prétérit arrived est aussi admis). L'anglais forme ce temps avec have, jamais avec be. La veille, dans un récit au passé : the day before ou the previous day.",
          "pts": 1.25,
          "ok": [
            "where she (had )?(arrived|landed|flown in|flew in|come|got in) (the day before|the previous day|a day earlier|the day earlier|on thursday|a day before)",
            "(which|that) she (had )?reached (the day before|the previous day|a day earlier|on thursday)",
            "(having arrived|after arriving|after landing|having landed|she had arrived|she arrived)( there)? (the day before|the previous day|a day earlier|on thursday)"
          ],
          "fautes": [
            {
              "re": [
                "she (was|is|has been) (arrived|come|landed)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "where she was arrived",
              "juste": "where she had arrived",
              "test": "Ms Albanese spoke out on Friday from San José airport, where she was arrived the day before to receive an honorary doctorate.",
              "pourquoi": "« Elle était arrivée » prend l'auxiliaire être en français, mais l'anglais forme tous ses temps composés avec have : had arrived, un past perfect, car l'arrivée précède la prise de parole. « She was arrived » n'existe pas.",
              "regle": "Past perfect : <b>had + participe passé</b> (she had arrived), jamais be.",
              "ex": "When the plane landed, the storm had already passed.",
              "exfr": "Quand l'avion a atterri, l'orage était déjà passé.",
              "lecon": {
                "n": 16,
                "ancre": "formation",
                "titre": "La formation du past perfect"
              },
              "carte": {
                "fr": "elle était arrivée",
                "en": "she had arrived (had + participe)"
              }
            },
            {
              "re": [
                "(the )?yesterday"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "where she had arrived yesterday",
              "juste": "where she had arrived the day before",
              "test": "Ms Albanese spoke out on Friday from San José airport, where she had arrived yesterday to receive an honorary doctorate.",
              "pourquoi": "Yesterday veut dire « hier » par rapport au moment où l'on écrit. Dans un récit au passé, la veille d'un jour déjà passé se dit the day before ou the previous day.",
              "regle": "Récit au passé : <b>the day before, the previous day</b> (la veille), <b>the next day</b> (le lendemain). Yesterday, tomorrow : par rapport à aujourd'hui.",
              "ex": "She had landed the day before the ceremony.",
              "exfr": "Elle avait atterri la veille de la cérémonie.",
              "carte": {
                "fr": "la veille (récit au passé)",
                "en": "the day before, the previous day"
              }
            },
            {
              "re": [
                "the vigil",
                "the eve(?! of)"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "the vigil",
              "juste": "the day before",
              "test": "Ms Albanese spoke out on Friday from San José airport, where she had arrived the vigil to receive an honorary doctorate.",
              "pourquoi": "A vigil est une veillée (de prière, de deuil), et the eve ne s'emploie que dans on the eve of + événement (on the eve of the ceremony). Seule, « la veille » se dit the day before ou the previous day.",
              "regle": "La veille : <b>the day before</b>, <b>the previous day</b>, <b>on the eve of</b> + événement.",
              "ex": "The deal was announced on the eve of the vote.",
              "exfr": "L'accord a été annoncé la veille du vote.",
              "carte": {
                "fr": "la veille",
                "en": "the day before (a vigil = une veillée)"
              }
            }
          ]
        },
        {
          "fr": "pour recevoir un titre de docteure honoris causa.",
          "en": "to receive an honorary doctorate",
          "pourquoi": "« Pour » + verbe exprime le but : to + base verbale. Un doctorat décerné à titre d'honneur se dit an honorary doctorate (ou an honorary degree) ; doctor ne change pas au féminin.",
          "pts": 1,
          "ok": [
            "((in order|so as) )?to (receive|accept|collect|get|be awarded|be given|be presented with|be granted|pick up) (an?|the|her) (honorary (doctorate|degree|doctoral degree|phd|doctor's degree|title of doctor|doctor's title)|doctorate honoris causa|honoris causa (doctorate|degree)|title of (honorary doctor|doctor honoris causa))",
            "((in order|so as) )?to be (made|named) an honorary doctor"
          ],
          "fautes": [
            {
              "re": [
                "for (to )?(receive|receiving|accept|accepting|collect|collecting|get|getting|being awarded|be awarded)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "for receiving",
              "juste": "to receive",
              "test": "Ms Albanese spoke out on Friday from San José airport, where she had arrived the day before for receiving an honorary doctorate.",
              "pourquoi": "« Pour » + verbe exprime le but : l'anglais emploie to + base verbale (to receive), ou in order to. For + V-ing dit à quoi sert un objet (a machine for cutting), pas le but d'une personne.",
              "regle": "But : <b>to / in order to + base verbale</b> (she came to receive an award).",
              "ex": "She flew to San José to receive an award.",
              "exfr": "Elle est allée à San José en avion pour recevoir un prix.",
              "carte": {
                "fr": "pour recevoir (but)",
                "en": "to receive, in order to receive"
              }
            },
            {
              "re": [
                "doctoress(es)?",
                "doctora",
                "doctrice"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "doctoress",
              "juste": "honorary doctorate",
              "test": "Ms Albanese spoke out on Friday from San José airport, where she had arrived the day before to receive a title of doctoress honoris causa.",
              "pourquoi": "Doctoress n'existe pas : en anglais, doctor ne change pas au féminin. Le titre honorifique se dit an honorary doctorate (ou an honorary degree).",
              "regle": "Docteur, docteure : <b>doctor</b> (invariable). Doctorat honoris causa : <b>an honorary doctorate</b>.",
              "ex": "She holds two honorary doctorates.",
              "exfr": "Elle est docteure honoris causa de deux universités.",
              "carte": {
                "fr": "un titre de docteure honoris causa",
                "en": "an honorary doctorate"
              }
            },
            {
              "re": [
                "honorific (doctorate|degree|title|doctor)"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "an honorific doctorate",
              "juste": "an honorary doctorate",
              "test": "Ms Albanese spoke out on Friday from San José airport, where she had arrived the day before to receive an honorific doctorate.",
              "pourquoi": "Honorific se dit d'une marque de respect, d'un titre de politesse (Mr, Sir, Your Honour). Un diplôme décerné à titre d'honneur, sans examen, est honorary : an honorary doctorate.",
              "regle": "Décerné à titre d'honneur : <b>honorary</b> (an honorary doctorate). Honorifique, de politesse : honorific.",
              "ex": "The university gave him an honorary degree.",
              "exfr": "L'université lui a décerné un doctorat honoris causa.",
              "carte": {
                "fr": "honoris causa",
                "en": "honorary (honorific = de politesse)"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "La cérémonie, organisée par l'Université du Costa Rica, un prestigieux [[établissement public]], s'est finalement déroulée [[par visioconférence]].",
      "cartes": [],
      "aides": [
        {
          "fr": "un établissement public",
          "en": "a public institution"
        },
        {
          "fr": "par visioconférence",
          "en": "by video link, via videoconference"
        }
      ],
      "proposition": "The ceremony, organized by the University of Costa Rica, a prestigious public institution, eventually took place by video link.",
      "autres": [
        "The ceremony, hosted by the University of Costa Rica, a prestigious state university, was eventually held via videoconference."
      ],
      "tests": [
        "The ceremony, which was organized by the University of Costa Rica, a highly regarded public institution, ultimately took place online.",
        "In the end, the ceremony, organised by the University of Costa Rica, a prestigious public institution, was held by video link."
      ],
      "morceaux": [
        {
          "fr": "La cérémonie, organisée par l'Université du Costa Rica,",
          "en": "The ceremony, organized by the University of Costa Rica",
          "pourquoi": "« Organisée par » est un participe passé à valeur passive : organized by, sans relatif (ou which was organized by). L'agent d'un passif est introduit par by. Un nom de pays ne prend pas d'article : the University of Costa Rica, où the porte sur University.",
          "pts": 1.25,
          "ok": [
            "the (award |graduation )?ceremony (which was |that was )?(organized|hosted|held|run|put on|arranged|staged) by (the )?(university of costa rica|costa rica university|costa rican university|ucr)",
            "the (award |graduation )?ceremony (of|at|held by|hosted by) (the )?(university of costa rica|costa rica university|costa rican university|ucr)",
            "the (university of costa rica's|ucr's) (award |graduation )?ceremony"
          ],
          "fautes": [
            {
              "re": [
                "of the costa rica"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "the University of the Costa Rica",
              "juste": "the University of Costa Rica",
              "test": "The ceremony, organized by the University of the Costa Rica, a prestigious public institution, eventually took place by video link.",
              "pourquoi": "Un nom de pays ne prend pas d'article en anglais (Costa Rica, France, Mexico), sauf s'il est au pluriel ou contient un nom commun (the United States, the United Kingdom).",
              "regle": "Pays : <b>pas d'article</b> (Costa Rica, Mexico). Exceptions : the United States, the UK, the Netherlands.",
              "ex": "Costa Rica abolished its army in 1948.",
              "exfr": "Le Costa Rica a aboli son armée en 1948.",
              "lecon": {
                "n": 4,
                "ancre": "zero-article",
                "titre": "L'article zéro"
              },
              "carte": {
                "fr": "le Costa Rica",
                "en": "Costa Rica (sans article)"
              }
            },
            {
              "re": [
                "(organized|hosted|held|run|arranged) (from|of|par|with) (the )?(university of costa rica|costa rica university|costa rican university|ucr)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "organized from the University",
              "juste": "organized by the University",
              "test": "The ceremony, organized from the University of Costa Rica, a prestigious public institution, eventually took place by video link.",
              "pourquoi": "« Organisée par » est un passif : celui qui fait l'action (l'agent) est introduit par by. From dit la provenance, of l'appartenance : aucun des deux ne présente l'agent.",
              "regle": "Agent du passif : <b>by</b> (organized by, written by, chosen by).",
              "ex": "The festival is organized by the city council.",
              "exfr": "Le festival est organisé par la mairie.",
              "carte": {
                "fr": "organisé par",
                "en": "organized by (agent du passif)"
              }
            }
          ]
        },
        {
          "fr": "un prestigieux établissement public,",
          "en": "a prestigious public institution",
          "pourquoi": "En anglais, tous les adjectifs épithètes se placent devant le nom : a prestigious public institution. Pour une université, institution est plus naturel qu'establishment.",
          "pts": 1,
          "ok": [
            "(a|one) (very |highly )?(prestigious|renowned|prominent|leading|respected|highly regarded|top|elite|reputable|distinguished) (public|state|state run|publicly funded|national public|national) (institution|university|establishment|school|institute|body|university institution|college)"
          ],
          "fautes": [
            {
              "re": [
                "(institution|establishment|university|institute|college) (public|prestigious|publique)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "a prestigious institution public",
              "juste": "a prestigious public institution",
              "test": "The ceremony, organized by the University of Costa Rica, a prestigious institution public, eventually took place by video link.",
              "pourquoi": "En anglais, les adjectifs épithètes se placent tous devant le nom : a prestigious public institution. Le français peut en mettre un avant et un après (un prestigieux établissement public), l'anglais jamais.",
              "regle": "Adjectifs épithètes <b>devant le nom</b> : a prestigious public institution.",
              "ex": "Harvard is a prestigious private university.",
              "exfr": "Harvard est une prestigieuse université privée.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "un prestigieux établissement public",
                "en": "a prestigious public institution"
              }
            }
          ]
        },
        {
          "fr": "s'est finalement déroulée",
          "en": "eventually took place",
          "pourquoi": "« Se dérouler », pour un événement, se dit take place ou be held. La cérémonie a eu lieu ce jour-là, dans un récit au passé : prétérit, took place. « Finalement », au sens de « en fin de compte », se dit eventually ou in the end.",
          "pts": 1,
          "ok": [
            "(eventually |ultimately |in the end |finally |actually )?(took place|was (eventually |ultimately |finally |in the end |actually )?(held|conducted|carried out|organized)|happened|went ahead|ended up taking place|ended up being held)"
          ],
          "fautes": [
            {
              "re": [
                "unroll(ed|s|ing)?",
                "derouled",
                "deroulated",
                "deroulate"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "the ceremony unrolled",
              "juste": "the ceremony took place",
              "test": "The ceremony, organized by the University of Costa Rica, a prestigious public institution, eventually unrolled by video link.",
              "pourquoi": "To unroll, c'est dérouler un tapis ou un rouleau. « Se dérouler », pour un événement, se dit take place, be held ou go ahead.",
              "regle": "Se dérouler (événement) : <b>to take place, to be held</b>.",
              "ex": "The summit will take place in Lima.",
              "exfr": "Le sommet se déroulera à Lima.",
              "carte": {
                "fr": "se dérouler (événement)",
                "en": "to take place, to be held"
              }
            },
            {
              "re": [
                "(has|have) (eventually |finally |ultimately )?(taken place|been held|happened|gone ahead)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "has eventually taken place",
              "juste": "eventually took place",
              "test": "The ceremony, organized by the University of Costa Rica, a prestigious public institution, has eventually taken place by video link.",
              "pourquoi": "Le passé composé français ne se traduit pas toujours par le present perfect. La cérémonie a eu lieu ce jour-là, dans un récit au passé : c'est un fait terminé et situé, donc prétérit.",
              "regle": "Fait passé situé, dans un récit : <b>prétérit</b> (took place), pas le present perfect.",
              "ex": "The vote eventually took place on Tuesday.",
              "exfr": "Le vote s'est finalement déroulé mardi.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present perfect ou prétérit"
              },
              "carte": {
                "fr": "s'est déroulé (récit au passé)",
                "en": "took place (prétérit)"
              }
            }
          ]
        },
        {
          "fr": "par visioconférence.",
          "en": "by video link",
          "pourquoi": "Une visioconférence : a video link, a videoconference ou a video call. On dit by video link ou via videoconference ; online (en ligne) ou remotely (à distance) disent aussi l'idée.",
          "pts": 0.75,
          "ok": [
            "(online )?(by|via|over|through|on|using)( a)? (video ?link|videoconference|video conference|video call|videoconferencing|video conferencing|zoom|video)",
            "(online|remotely|virtually)"
          ],
          "fautes": [
            {
              "re": [
                "visio\\w*"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "by visioconference",
              "juste": "by video link / via videoconference",
              "test": "The ceremony, organized by the University of Costa Rica, a prestigious public institution, eventually took place by visioconference.",
              "pourquoi": "Visio et visioconférence sont des mots français. L'anglais dit video link, videoconference ou video call.",
              "regle": "Par visioconférence : <b>by video link, via videoconference</b>.",
              "ex": "The minister joined the meeting by video link.",
              "exfr": "Le ministre a participé à la réunion par visioconférence.",
              "carte": {
                "fr": "par visioconférence",
                "en": "by video link, via videoconference"
              }
            },
            {
              "re": [
                "per (video|videoconference|video conference|video link|visio\\w*)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "per videoconference",
              "juste": "by video link / via videoconference",
              "test": "The ceremony, organized by the University of Costa Rica, a prestigious public institution, eventually took place per videoconference.",
              "pourquoi": "Per ne traduit pas « par » au sens du moyen : il s'emploie pour une répartition (per day, per person). Le moyen de communication se dit by ou via.",
              "regle": "Moyen : <b>by</b> phone, <b>by</b> video link, <b>via</b> videoconference. Répartition : <b>per</b> day.",
              "ex": "The judge heard the witness by video link.",
              "exfr": "Le juge a entendu le témoin par visioconférence.",
              "carte": {
                "fr": "par (moyen de communication)",
                "en": "by / via (jamais per)"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "« Je suis profondément indignée que le gouvernement [[costaricain]] ait diffusé de fausses informations me liant au terrorisme », a déclaré Mme Albanese au cours de cette cérémonie.",
      "cartes": [],
      "aides": [
        {
          "fr": "costaricain",
          "en": "Costa Rican"
        }
      ],
      "proposition": "\"I am deeply outraged that the Costa Rican government has spread disinformation linking me to terrorism,\" Ms Albanese said during the ceremony.",
      "autres": [
        "\"I am profoundly indignant that the Costa Rican government spread false information linking me to terrorism,\" Ms Albanese declared during this ceremony."
      ],
      "tests": [
        "\"I'm deeply shocked that Costa Rica's government has circulated false claims linking me with terrorism,\" said Ms Albanese during the ceremony.",
        "\"I am deeply outraged that the government of Costa Rica has been spreading misinformation tying me to terrorism,\" Francesca Albanese said at the ceremony."
      ],
      "morceaux": [
        {
          "fr": "« Je suis profondément indignée",
          "en": "I am deeply outraged",
          "pourquoi": "Indigné se dit outraged (le mot de la presse) ou indignant. Devant un adjectif, il faut un adverbe en -ly : deeply (profondément). Le féminin ne se marque pas en anglais.",
          "pts": 1,
          "ok": [
            "i (am|feel) (deeply |profoundly |utterly |absolutely |extremely |truly |very |so |really |most )?(outraged|indignant|shocked|appalled|angered|incensed|offended|scandalized|upset|angry)"
          ],
          "fautes": [
            {
              "re": [
                "indignated",
                "indignate",
                "indigned",
                "indignied",
                "indignee"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "indignated",
              "juste": "outraged / indignant",
              "test": "\"I am deeply indignated that the Costa Rican government has spread disinformation linking me to terrorism,\" Ms Albanese said during the ceremony.",
              "pourquoi": "Indignated n'existe pas : le verbe to indignate n'existe pas en anglais. L'adjectif est indignant (indigné), et le mot le plus courant dans la presse est outraged.",
              "regle": "Indigné : <b>outraged</b>, <b>indignant</b>. L'indignation : outrage, indignation.",
              "ex": "Many readers were outraged by the article.",
              "exfr": "Beaucoup de lecteurs ont été indignés par l'article.",
              "carte": {
                "fr": "indigné",
                "en": "outraged, indignant"
              }
            },
            {
              "re": [
                "(deep|profound) (outraged|indignant|shocked|appalled|offended|angered|upset|angry)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "I am deep outraged",
              "juste": "I am deeply outraged",
              "test": "\"I am deep outraged that the Costa Rican government has spread disinformation linking me to terrorism,\" Ms Albanese said during the ceremony.",
              "pourquoi": "Devant un adjectif, il faut un adverbe : deeply (profondément), formé sur deep + -ly. Deep est un adjectif (a deep river) et ne peut pas modifier outraged.",
              "regle": "Adverbe devant un adjectif : <b>adjectif + -ly</b> (deeply outraged, highly prestigious).",
              "ex": "She was deeply moved by the ceremony.",
              "exfr": "Elle a été profondément émue par la cérémonie.",
              "carte": {
                "fr": "profondément indigné",
                "en": "deeply outraged"
              }
            }
          ]
        },
        {
          "fr": "que le gouvernement costaricain ait diffusé",
          "en": "that the Costa Rican government has spread",
          "pourquoi": "Le subjonctif « ait diffusé » est imposé par « indignée que » ; il ne dit aucun doute, et l'anglais emploie l'indicatif : has spread (ou spread). Diffuser une information : spread, circulate. Costa Rican s'écrit en deux mots et se place devant le nom.",
          "pts": 1.25,
          "ok": [
            "(that |because )?(the (costa rican) (government|authorities|administration|executive|state)|(the )?costa rica's (government|authorities)|the government of costa rica) ((has |have )?(spread|circulated|disseminated|put out|broadcast|released|published|peddled|shared|propagated|put about|spread around)|(has |have )?been (spreading|circulating|disseminating))"
          ],
          "fautes": [
            {
              "re": [
                "diffus(ed|es|e|ing)"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "has diffused false information",
              "juste": "has spread false information",
              "test": "\"I am deeply outraged that the Costa Rican government has diffused disinformation linking me to terrorism,\" Ms Albanese said during the ceremony.",
              "pourquoi": "Faux ami : to diffuse veut dire disperser ou désamorcer (diffuse tensions, apaiser les tensions). « Diffuser » une information se dit spread, circulate ou disseminate ; une émission, broadcast.",
              "regle": "Diffuser (une information) : <b>to spread, to circulate</b>. Diffuser (une émission) : <b>to broadcast</b>. To diffuse : désamorcer.",
              "ex": "Rumours spread quickly on social media.",
              "exfr": "Les rumeurs se diffusent vite sur les réseaux sociaux.",
              "carte": {
                "fr": "diffuser une information",
                "en": "to spread information (diffuse = désamorcer)"
              }
            },
            {
              "re": [
                "(should|would|might|may|could|ought to) have (spread|diffused|circulated|disseminated|broadcast|published)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "that the government should have spread",
              "juste": "that the government has spread",
              "test": "\"I am deeply outraged that the Costa Rican government should have spread disinformation linking me to terrorism,\" Ms Albanese said during the ceremony.",
              "pourquoi": "Le subjonctif « ait diffusé » est imposé par « indignée que » en français ; il ne dit aucun doute. L'anglais n'a pas besoin de modal : that + indicatif (has spread, ou spread). Should have voudrait dire « aurait dû diffuser ».",
              "regle": "Après un sentiment (outraged, glad, sorry that) : <b>that + indicatif</b> (that they have spread lies).",
              "ex": "I am glad that you have come.",
              "exfr": "Je suis content que tu sois venu.",
              "carte": {
                "fr": "je suis indigné qu'il ait fait",
                "en": "I am outraged that he has done"
              }
            },
            {
              "re": [
                "costarica(n|ns|ine|in)?"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "the Costarican government",
              "juste": "the Costa Rican government",
              "test": "\"I am deeply outraged that the Costarican government has spread disinformation linking me to terrorism,\" Ms Albanese said during the ceremony.",
              "pourquoi": "L'adjectif s'écrit en deux mots, comme le nom du pays (Costa Rica) : Costa Rican, avec deux majuscules.",
              "regle": "Costaricain : <b>Costa Rican</b> (Costa Rica, a Costa Rican).",
              "ex": "The Costa Rican coast attracts many tourists.",
              "exfr": "La côte costaricaine attire beaucoup de touristes.",
              "carte": {
                "fr": "costaricain",
                "en": "Costa Rican"
              }
            },
            {
              "re": [
                "government (costa rican|costarican)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "the government Costa Rican",
              "juste": "the Costa Rican government",
              "test": "\"I am deeply outraged that the government Costa Rican has spread disinformation linking me to terrorism,\" Ms Albanese said during the ceremony.",
              "pourquoi": "L'adjectif de nationalité se place devant le nom, comme tout adjectif épithète : the Costa Rican government, the French president.",
              "regle": "Adjectif de nationalité <b>devant le nom</b>, avec une majuscule (the Mexican government).",
              "ex": "The Mexican government offered her a visa.",
              "exfr": "Le gouvernement mexicain lui a proposé un visa.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "le gouvernement costaricain",
                "en": "the Costa Rican government"
              }
            }
          ]
        },
        {
          "fr": "de fausses informations",
          "en": "false information",
          "pourquoi": "Information est indénombrable : jamais de s ni de a. Le « de » partitif ne se traduit pas : spread false information.",
          "pts": 0.75,
          "ok": [
            "(false|fake|misleading|untrue|inaccurate|bogus|baseless) (information|claims|reports|allegations|stories|news|accusations|rumou?rs|statements)",
            "(disinformation|misinformation|lies|falsehoods|fake news)"
          ],
          "fautes": [
            {
              "re": [
                "informations"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "false informations",
              "juste": "false information",
              "test": "\"I am deeply outraged that the Costa Rican government has spread false informations linking me to terrorism,\" Ms Albanese said during the ceremony.",
              "pourquoi": "Information est indénombrable en anglais : jamais de s, jamais de a (some information, a piece of information). Le pluriel français « des informations » se traduit par information au singulier.",
              "regle": "<b>Information, advice, news, evidence</b> : indénombrables (pas de s, pas de a).",
              "ex": "The report contains false information.",
              "exfr": "Le rapport contient de fausses informations.",
              "lecon": {
                "n": 6,
                "ancre": "erreurs",
                "titre": "Dénombrables et indénombrables : erreurs fréquentes"
              },
              "carte": {
                "fr": "des informations",
                "en": "information (indénombrable)"
              }
            },
            {
              "re": [
                "(spread|circulated|disseminated|diffused|published|broadcast|released|shared|put out) of (false|fake|misleading|wrong)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "has spread of false information",
              "juste": "has spread false information",
              "test": "\"I am deeply outraged that the Costa Rican government has spread of false information linking me to terrorism,\" Ms Albanese said during the ceremony.",
              "pourquoi": "Le « de » de « de fausses informations » est un article partitif : il ne se traduit pas. Le complément suit directement le verbe : spread false information.",
              "regle": "Partitif « du, de la, des, de » : <b>rien</b> ou <b>some</b> (spread false information, some information).",
              "ex": "They published false figures.",
              "exfr": "Ils ont publié de faux chiffres.",
              "carte": {
                "fr": "diffuser de fausses informations",
                "en": "to spread false information"
              }
            }
          ]
        },
        {
          "fr": "me liant au terrorisme »,",
          "en": "linking me to terrorism",
          "pourquoi": "Le pronom complément se place après le verbe : linking me. Link se construit avec to (ou with). Le terrorisme est pris au sens général : pas d'article.",
          "pts": 0.5,
          "ok": [
            "(linking|connecting|associating|tying|which (links|linked|ties|tied|connect|connects|connected|associate|associates|associated)|that (links|linked|ties|tied|connect|connects|connected|associate|associates|associated)) me (to|with) terrorism"
          ],
          "fautes": [
            {
              "re": [
                "(to|with) the terrorism"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "linking me to the terrorism",
              "juste": "linking me to terrorism",
              "test": "\"I am deeply outraged that the Costa Rican government has spread disinformation linking me to the terrorism,\" Ms Albanese said during the ceremony.",
              "pourquoi": "Le terrorisme est pris au sens général (le phénomène) : en anglais, un nom abstrait pris au sens général ne prend pas d'article (terrorism, democracy, human rights).",
              "regle": "Nom abstrait au sens général : <b>pas d'article</b> (terrorism, freedom, history).",
              "ex": "Terrorism is a threat to democracy.",
              "exfr": "Le terrorisme est une menace pour la démocratie.",
              "lecon": {
                "n": 4,
                "ancre": "zero-article",
                "titre": "L'article zéro"
              },
              "carte": {
                "fr": "le terrorisme (sens général)",
                "en": "terrorism (sans the)"
              }
            },
            {
              "re": [
                "me (linking|connecting|binding|tying|associating|links|linked)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "me linking to terrorism",
              "juste": "linking me to terrorism",
              "test": "\"I am deeply outraged that the Costa Rican government has spread disinformation me linking to terrorism,\" Ms Albanese said during the ceremony.",
              "pourquoi": "En français, le pronom complément se place devant le verbe (me liant). En anglais, il vient toujours après : linking me, telling her, helping them.",
              "regle": "Pronom complément <b>après le verbe</b> : linking me, allowing her.",
              "ex": "The report linked him to the scandal.",
              "exfr": "Le rapport l'a lié au scandale.",
              "lecon": {
                "n": 8,
                "ancre": "svompt",
                "titre": "L'ordre des mots dans la phrase"
              },
              "carte": {
                "fr": "me liant à",
                "en": "linking me to"
              }
            }
          ]
        },
        {
          "fr": "a déclaré Mme Albanese au cours de cette cérémonie.",
          "en": "Ms Albanese said during the ceremony",
          "pourquoi": "Après une citation, la presse écrit Ms Albanese said (ou said Ms Albanese), au prétérit car la cérémonie est passée. « Au cours de » : during, ou at.",
          "pts": 0.5,
          "ok": [
            "(((ms |mrs )?(francesca )?albanese)|she) (said|declared|stated|told (the ceremony|the audience|attendees|those present|guests)) (during|at|in the course of|over the course of|in) (the|this|that) (ceremony|event)",
            "(said|declared|stated|told (the ceremony|the audience|attendees|those present|guests)) ((ms |mrs )?(francesca )?albanese) (during|at|in the course of|over the course of|in) (the|this|that) (ceremony|event)",
            "(during|at|in the course of|over the course of|in) (the|this|that) (ceremony|event) (((ms |mrs )?(francesca )?albanese)|she) (said|declared|stated|told (the ceremony|the audience|attendees|those present|guests))"
          ],
          "fautes": [
            {
              "re": [
                "(has|have) (declared|said|stated)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "Ms Albanese has declared",
              "juste": "Ms Albanese said",
              "test": "\"I am deeply outraged that the Costa Rican government has spread disinformation linking me to terrorism,\" Ms Albanese has declared during the ceremony.",
              "pourquoi": "La déclaration est datée par la cérémonie, un moment passé précis : le prétérit s'impose (said). Le present perfect ne s'emploie pas avec un moment révolu.",
              "regle": "Moment passé précis : <b>prétérit</b> (she said during the ceremony).",
              "ex": "He said at the press conference that he would resign.",
              "exfr": "Il a déclaré lors de la conférence de presse qu'il démissionnerait.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present perfect ou prétérit"
              },
              "carte": {
                "fr": "a déclaré (pendant la cérémonie)",
                "en": "said (prétérit)"
              }
            },
            {
              "re": [
                "mme",
                "madame",
                "madam"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "Mme Albanese",
              "juste": "Ms Albanese",
              "test": "\"I am deeply outraged that the Costa Rican government has spread disinformation linking me to terrorism,\" Mme Albanese said during the ceremony.",
              "pourquoi": "Mme est l'abréviation française de madame. En anglais, devant le nom d'une femme, la presse écrit Ms, qui ne dit rien de sa situation de famille ; madam ne s'emploie que seul, pour s'adresser à quelqu'un (Yes, madam).",
              "regle": "Devant un nom de femme : <b>Ms</b> Albanese (Mrs pour une femme mariée qui le souhaite). Devant un nom d'homme : <b>Mr</b>.",
              "ex": "Ms Albanese is a UN special rapporteur.",
              "exfr": "Mme Albanese est rapporteuse spéciale de l'ONU.",
              "carte": {
                "fr": "Mme Albanese",
                "en": "Ms Albanese"
              }
            },
            {
              "re": [
                "(at|on) the course of"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "at the course of this ceremony",
              "juste": "during this ceremony",
              "test": "\"I am deeply outraged that the Costa Rican government has spread disinformation linking me to terrorism,\" Ms Albanese said at the course of this ceremony.",
              "pourquoi": "« Au cours de » ne se calque pas avec at : l'anglais dit during, ou in the course of. The course of seul désigne le déroulement, le parcours.",
              "regle": "Au cours de : <b>during</b>, <b>in the course of</b>.",
              "ex": "Several people fainted during the ceremony.",
              "exfr": "Plusieurs personnes ont fait un malaise au cours de la cérémonie.",
              "carte": {
                "fr": "au cours de",
                "en": "during, in the course of"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "Mme Albanese a pu cependant obtenir une [[ordonnance judiciaire]] lui permettant de se reposer quelques heures, jusqu'à l'[[aube]] de samedi, dans un hôtel proche de l'aéroport.",
      "cartes": [],
      "aides": [
        {
          "fr": "une ordonnance judiciaire",
          "en": "a court order"
        },
        {
          "fr": "l'aube",
          "en": "dawn"
        }
      ],
      "proposition": "Yet Ms Albanese was able to obtain a court order allowing her to rest for a few hours, until dawn on Saturday, in a hotel near the airport.",
      "autres": [
        "Ms Albanese did, however, manage to secure a court order that allowed her to rest for a few hours, until daybreak on Saturday, in a hotel close to the airport."
      ],
      "tests": [
        "However, Ms Albanese managed to get a court ruling letting her rest for a few hours, until Saturday dawn, in a hotel next to the airport.",
        "Ms Albanese was nevertheless able to obtain a court order permitting her to rest for a few hours, until dawn on Saturday, at a hotel near the airport."
      ],
      "morceaux": [
        {
          "fr": "Mme Albanese a pu cependant obtenir",
          "en": "Yet Ms Albanese was able to obtain",
          "pourquoi": "« Cependant » : yet, however, nevertheless. « A pu obtenir » une fois, à un moment précis : was able to ou managed to (could ne s'emploie pas pour une réussite ponctuelle).",
          "pts": 1,
          "ok": [
            "((yet|however|nevertheless|nonetheless|still|but|even so) )?(((ms |mrs )?(francesca )?albanese)|she)( (however|nevertheless|nonetheless|still|though))? (was (however |nevertheless |nonetheless |still |though )?able to|(however |nevertheless |nonetheless |still )?managed to|did (however |nevertheless |nonetheless |still )?manage to|succeeded in) (obtain|get|secure|win|obtaining|getting|securing|winning)",
            "((yet|however|nevertheless|nonetheless|still|but|even so) )?(((ms |mrs )?(francesca )?albanese)|she)( (however|nevertheless|nonetheless|still|though))? (however |nevertheless |nonetheless |still )?(obtained|got|secured|won)"
          ],
          "fautes": [
            {
              "re": [
                "(((ms |mrs )?(francesca )?albanese)|she) (however |nevertheless |still )?could (however |nevertheless |still )?(obtain|get|secure|win)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "Ms Albanese could obtain",
              "juste": "Ms Albanese was able to obtain / managed to obtain",
              "test": "Yet Ms Albanese could obtain a court order allowing her to rest for a few hours, until dawn on Saturday, in a hotel near the airport.",
              "pourquoi": "Pour une réussite ponctuelle dans le passé (elle a pu obtenir ce document, ce jour-là), l'anglais emploie was able to ou managed to. Could au passé exprime une capacité générale (she could speak four languages) et, à la forme affirmative, ne s'emploie pas pour un succès précis.",
              "regle": "Réussite ponctuelle passée : <b>was able to / managed to</b>. Capacité générale : <b>could</b>.",
              "ex": "After hours of talks, they managed to reach a deal.",
              "exfr": "Après des heures de négociation, ils ont pu conclure un accord.",
              "lecon": {
                "n": 18,
                "ancre": "can-could",
                "titre": "Can, could, be able to"
              },
              "carte": {
                "fr": "elle a pu obtenir (réussite ponctuelle)",
                "en": "she was able to obtain, she managed to obtain"
              }
            },
            {
              "re": [
                "(has|have) (could|can)"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "has could obtain",
              "juste": "was able to obtain",
              "test": "Yet Ms Albanese has could obtain a court order allowing her to rest for a few hours, until dawn on Saturday, in a hotel near the airport.",
              "pourquoi": "Can n'a pas de participe passé : has could ou has can n'existent pas. Pour « a pu », on emploie be able to, qui se conjugue à tous les temps (was able to), ou managed to.",
              "regle": "Can n'a ni participe ni futur : <b>be able to</b> (was able to, has been able to, will be able to).",
              "ex": "She has been able to work from home.",
              "exfr": "Elle a pu travailler de chez elle.",
              "lecon": {
                "n": 18,
                "ancre": "can-could",
                "titre": "Can, could, be able to"
              },
              "carte": {
                "fr": "a pu",
                "en": "was able to (can n'a pas de participe)"
              }
            },
            {
              "re": [
                "mme",
                "madame",
                "madam"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "Mme Albanese",
              "juste": "Ms Albanese",
              "test": "Yet Mme Albanese was able to obtain a court order allowing her to rest for a few hours, until dawn on Saturday, in a hotel near the airport.",
              "pourquoi": "Mme est l'abréviation française de madame. En anglais, devant le nom d'une femme, la presse écrit Ms, qui ne dit rien de sa situation de famille ; madam ne s'emploie que seul, pour s'adresser à quelqu'un (Yes, madam).",
              "regle": "Devant un nom de femme : <b>Ms</b> Albanese (Mrs pour une femme mariée qui le souhaite). Devant un nom d'homme : <b>Mr</b>.",
              "ex": "Ms Albanese is a UN special rapporteur.",
              "exfr": "Mme Albanese est rapporteuse spéciale de l'ONU.",
              "carte": {
                "fr": "Mme Albanese",
                "en": "Ms Albanese"
              }
            }
          ]
        },
        {
          "fr": "une ordonnance judiciaire",
          "en": "a court order",
          "pourquoi": "La décision d'un juge qui autorise ou interdit quelque chose se dit a court order (ou a ruling, an injunction). Faux ami : an ordinance est un règlement, a prescription une ordonnance du médecin.",
          "pts": 0.75,
          "ok": [
            "(a|an) (court order|court ruling|judicial order|court injunction|injunction|ruling|judge's order|order from a judge|order from a court|court decision|judicial ruling|legal order|judge's ruling|judicial decision|order from the court)"
          ],
          "fautes": [
            {
              "re": [
                "ordonnances?",
                "ordinances?",
                "prescriptions?"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "a judicial ordinance",
              "juste": "a court order",
              "test": "Yet Ms Albanese was able to obtain a judicial ordinance allowing her to rest for a few hours, until dawn on Saturday, in a hotel near the airport.",
              "pourquoi": "Faux ami : an ordinance est un règlement (un arrêté municipal), a prescription une ordonnance du médecin. La décision d'un juge qui autorise ou interdit quelque chose, c'est a court order (ou an injunction).",
              "regle": "Ordonnance d'un juge : <b>a court order</b>. Ordonnance du médecin : <b>a prescription</b>. Arrêté, règlement : an ordinance.",
              "ex": "A judge issued a court order blocking the expulsion.",
              "exfr": "Un juge a rendu une ordonnance bloquant l'expulsion.",
              "carte": {
                "fr": "une ordonnance judiciaire",
                "en": "a court order"
              }
            },
            {
              "re": [
                "order (judicial|judiciary)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "an order judicial",
              "juste": "a judicial order / a court order",
              "test": "Yet Ms Albanese was able to obtain an order judicial allowing her to rest for a few hours, until dawn on Saturday, in a hotel near the airport.",
              "pourquoi": "L'adjectif se place devant le nom : a judicial order. La presse dit d'ailleurs plus souvent a court order.",
              "regle": "Adjectif <b>devant le nom</b> : a judicial order, a legal decision.",
              "ex": "The court issued a judicial order.",
              "exfr": "Le tribunal a rendu une ordonnance judiciaire.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "une ordonnance judiciaire",
                "en": "a court order, a judicial order"
              }
            },
            {
              "re": [
                "justice (order|decision|ruling)",
                "order of justice"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "a justice order",
              "juste": "a court order",
              "test": "Yet Ms Albanese was able to obtain a justice order allowing her to rest for a few hours, until dawn on Saturday, in a hotel near the airport.",
              "pourquoi": "Justice désigne en anglais la valeur (la justice, l'équité) ou un juge de haut rang (Justice Smith), pas l'institution judiciaire. Une décision de l'institution se dit avec court : a court order, a court ruling.",
              "regle": "Décision de justice : <b>a court order, a court ruling</b> (court = le tribunal).",
              "ex": "The government will appeal the court ruling.",
              "exfr": "Le gouvernement fera appel de la décision de justice.",
              "carte": {
                "fr": "une décision de justice",
                "en": "a court ruling"
              }
            },
            {
              "re": [
                "judiciary (order|ruling|decision)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "a judiciary order",
              "juste": "a judicial order / a court order",
              "test": "Yet Ms Albanese was able to obtain a judiciary order allowing her to rest for a few hours, until dawn on Saturday, in a hotel near the airport.",
              "pourquoi": "Judiciary est un nom (the judiciary, le pouvoir judiciaire). L'adjectif est judicial : a judicial order, ou plus simplement a court order.",
              "regle": "Le pouvoir judiciaire : <b>the judiciary</b> (nom). Judiciaire : <b>judicial</b> (adjectif).",
              "ex": "The judiciary must remain independent.",
              "exfr": "Le pouvoir judiciaire doit rester indépendant.",
              "carte": {
                "fr": "judiciaire",
                "en": "judicial (the judiciary = la justice)"
              }
            }
          ]
        },
        {
          "fr": "lui permettant de se reposer quelques heures,",
          "en": "allowing her to rest for a few hours",
          "pourquoi": "Allow se construit avec la personne puis to : allowing her to rest. Se reposer : rest, sans pronom réfléchi. La durée prend for : for a few hours (quelques heures = a few hours).",
          "pts": 1,
          "ok": [
            "(allowing|permitting|enabling|letting|which allowed|that allowed|which let|that let|which permitted|that permitted|which enabled|that enabled|which allows|that allows|so that she could|so she could|authorizing|which authorized|that authorized) her (to )?(rest|get some rest|sleep|take a rest|have a rest|get some sleep|recover) (for )?(a few|some|several|a couple of) hours"
          ],
          "fautes": [
            {
              "re": [
                "rest (herself|oneself)",
                "repose (herself|oneself)",
                "reposing (herself|oneself)?"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "to rest herself",
              "juste": "to rest",
              "test": "Yet Ms Albanese was able to obtain a court order allowing her to rest herself for a few hours, until dawn on Saturday, in a hotel near the airport.",
              "pourquoi": "« Se reposer » est pronominal en français, mais to rest ne l'est pas en anglais : she rested, jamais she rested herself (ni reposed herself, to repose étant littéraire).",
              "regle": "Verbes pronominaux français souvent <b>non pronominaux</b> en anglais : se reposer, rest ; se réveiller, wake up ; se dépêcher, hurry.",
              "ex": "The team rested before the match.",
              "exfr": "L'équipe s'est reposée avant le match.",
              "carte": {
                "fr": "se reposer",
                "en": "to rest (sans herself)"
              }
            },
            {
              "re": [
                "(allowing|permitting|enabling|allowed|permitted|enabled|authorizing) (to her|to rest|to sleep)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "allowing to rest",
              "juste": "allowing her to rest",
              "test": "Yet Ms Albanese was able to obtain a court order allowing to her to rest for a few hours, until dawn on Saturday, in a hotel near the airport.",
              "pourquoi": "Allow, permit et enable demandent un complément de personne : allow somebody to do something. Le « lui » de « lui permettant » devient her, placé directement après le verbe, sans to.",
              "regle": "<b>Allow / permit / enable + personne + to + base verbale</b> (allowing her to rest).",
              "ex": "The visa allows her to work in Mexico.",
              "exfr": "Le visa lui permet de travailler au Mexique.",
              "carte": {
                "fr": "lui permettre de",
                "en": "to allow her to"
              }
            },
            {
              "re": [
                "during (a few|some|several|few|a couple of) hours"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "during a few hours",
              "juste": "for a few hours",
              "test": "Yet Ms Albanese was able to obtain a court order allowing her to rest during a few hours, until dawn on Saturday, in a hotel near the airport.",
              "pourquoi": "Pour dire combien de temps dure une action, l'anglais emploie for + durée (for a few hours). During répond à la question « quand ? » et se place devant un nom d'événement ou de période (during the night, during the ceremony).",
              "regle": "Durée : <b>for</b> + durée (for a few hours). Moment : <b>during</b> + événement (during the night).",
              "ex": "She slept for three hours during the flight.",
              "exfr": "Elle a dormi trois heures pendant le vol.",
              "carte": {
                "fr": "pendant quelques heures (durée)",
                "en": "for a few hours"
              }
            },
            {
              "re": [
                "(rest|sleep|stay)( for)? few hours"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "to rest few hours",
              "juste": "to rest for a few hours",
              "test": "Yet Ms Albanese was able to obtain a court order allowing her to rest few hours, until dawn on Saturday, in a hotel near the airport.",
              "pourquoi": "Few seul a un sens négatif : « peu d'heures, pas assez ». « Quelques heures » se dit a few hours (ou some hours), avec a.",
              "regle": "Quelques : <b>a few</b> (+ dénombrable). Peu de : few (sens négatif).",
              "ex": "Only a few journalists were allowed in.",
              "exfr": "Seuls quelques journalistes ont été autorisés à entrer.",
              "carte": {
                "fr": "quelques heures",
                "en": "a few hours (few = peu de)"
              }
            }
          ]
        },
        {
          "fr": "jusqu'à l'aube de samedi,",
          "en": "until dawn on Saturday",
          "pourquoi": "« Jusqu'à » se dit until, sans to ni at. L'aube : dawn (ou daybreak). Un jour de la semaine prend on et pas d'article : dawn on Saturday, ou Saturday dawn.",
          "pts": 0.75,
          "ok": [
            "(until|till|up until|up to) (the )?(dawn|daybreak|sunrise|first light|early hours|early morning) (on|of) saturday",
            "(until|till|up until|up to) saturday (dawn|daybreak|morning|at dawn|at daybreak|sunrise)",
            "(until|till|up until|up to) (dawn|daybreak|sunrise) saturday",
            "(until|till|up until|up to) early (on )?saturday( morning)?"
          ],
          "fautes": [
            {
              "re": [
                "(until|till) (to|at) (the )?(dawn|daybreak|sunrise|saturday)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "until to dawn",
              "juste": "until dawn",
              "test": "Yet Ms Albanese was able to obtain a court order allowing her to rest for a few hours, until to dawn on Saturday, in a hotel near the airport.",
              "pourquoi": "« Jusqu'à » se traduit par until seul : le à ne se traduit pas (until dawn, until Saturday). Until to et until at n'existent pas.",
              "regle": "Jusqu'à (temps) : <b>until</b> + moment (until dawn, until 2027).",
              "ex": "The talks went on until midnight.",
              "exfr": "Les discussions ont duré jusqu'à minuit.",
              "carte": {
                "fr": "jusqu'à l'aube",
                "en": "until dawn"
              }
            },
            {
              "re": [
                "aube"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "until the aube",
              "juste": "until dawn",
              "test": "Yet Ms Albanese was able to obtain a court order allowing her to rest for a few hours, until the aube on Saturday, in a hotel near the airport.",
              "pourquoi": "Aube est le mot français : l'aube se dit dawn (ou daybreak), sans article dans until dawn, at dawn.",
              "regle": "L'aube : <b>dawn</b>, daybreak (at dawn, until dawn).",
              "ex": "The convoy left at dawn.",
              "exfr": "Le convoi est parti à l'aube.",
              "carte": {
                "fr": "l'aube",
                "en": "dawn"
              }
            },
            {
              "re": [
                "the saturday"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "until dawn of the Saturday",
              "juste": "until dawn on Saturday",
              "test": "Yet Ms Albanese was able to obtain a court order allowing her to rest for a few hours, until dawn of the Saturday, in a hotel near the airport.",
              "pourquoi": "Un jour de la semaine ne prend pas d'article quand il désigne ce jour-là précis (on Saturday, until Saturday). The Saturday renverrait à un samedi déjà évoqué, choisi parmi d'autres.",
              "regle": "Jour précis : <b>on Saturday</b>, sans article.",
              "ex": "Her flight left on Saturday morning.",
              "exfr": "Son vol est parti samedi matin.",
              "lecon": {
                "n": 9,
                "ancre": "temps-detail",
                "titre": "In, on, at : la position dans le temps"
              },
              "carte": {
                "fr": "samedi (ce samedi-là)",
                "en": "on Saturday (sans the)"
              }
            }
          ]
        },
        {
          "fr": "dans un hôtel proche de l'aéroport.",
          "en": "in a hotel near the airport",
          "pourquoi": "Dans un hôtel : in (ou at) a hotel. « Proche de » : near, sans of, ou close to.",
          "pts": 0.5,
          "ok": [
            "(in|at) (a|an) (hotel|hotel room) (near|close to|next to|by|not far from|near to|beside|adjacent to|close by|right next to|just outside) the airport",
            "(in|at) (a|an) (nearby )?airport hotel",
            "(in|at) (a|an) hotel (located|situated) (near|close to|next to|not far from) the airport"
          ],
          "fautes": [
            {
              "re": [
                "(near|close|nearby|proche) (of|from) (the )?airport"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "close of the airport",
              "juste": "near the airport / close to the airport",
              "test": "Yet Ms Albanese was able to obtain a court order allowing her to rest for a few hours, until dawn on Saturday, in a hotel close of the airport.",
              "pourquoi": "« Proche de » ne se calque pas avec of : near s'emploie seul, comme une préposition (near the airport), et close se construit avec to (close to the airport).",
              "regle": "Près de : <b>near</b> + nom, <b>close to</b> + nom.",
              "ex": "They live near the border.",
              "exfr": "Ils habitent près de la frontière.",
              "carte": {
                "fr": "proche de",
                "en": "near, close to"
              }
            },
            {
              "re": [
                "aeroports?"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "aeroport",
              "juste": "airport",
              "test": "Yet Ms Albanese was able to obtain a court order allowing her to rest for a few hours, until dawn on Saturday, in a hotel near the aeroport.",
              "pourquoi": "Aéroport se dit airport en anglais : air (l'air) suivi de port.",
              "regle": "Un aéroport : <b>an airport</b>.",
              "ex": "The airport was closed for two hours.",
              "exfr": "L'aéroport a été fermé pendant deux heures.",
              "carte": {
                "fr": "un aéroport",
                "en": "an airport"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "« Adieu, ((pour l'instant)). Je reviendrai, je le promets, quand le Costa Rica redeviendra libre », a-t-elle écrit sur le réseau social X, peu avant de [[s'envoler pour]] le Mexique.",
      "cartes": [
        {
          "id": "e64bd1705c",
          "fr": "pour l'instant",
          "en": "for now",
          "re": "for now"
        }
      ],
      "aides": [
        {
          "fr": "s'envoler pour",
          "en": "to fly to"
        }
      ],
      "proposition": "\"Goodbye for now. I will come back, I promise, when Costa Rica is free again,\" she wrote on the social network X, shortly before flying to Mexico.",
      "autres": [
        "\"Farewell for now. I'll be back, I promise, when Costa Rica becomes free again,\" she wrote on the social media platform X, shortly before leaving for Mexico."
      ],
      "tests": [
        "\"Goodbye for the time being. I promise I will return when Costa Rica is free once more,\" she posted on X, the social network, just before flying to Mexico.",
        "\"Goodbye for now. I'll come back, I promise, once Costa Rica has become free again,\" Ms Albanese wrote on the social network X shortly before she flew to Mexico."
      ],
      "morceaux": [
        {
          "fr": "« Adieu, pour l'instant.",
          "en": "Goodbye for now",
          "pourquoi": "« Pour l'instant » est une expression figée : for now (ou for the time being). Adieu : goodbye, ou farewell, plus solennel.",
          "pts": 0.5,
          "ok": [
            "(goodbye|good bye|farewell|bye|so long|adieu) (for now|for the time being|for the moment|for the present)"
          ],
          "fautes": [
            {
              "re": [
                "for (the|this) (instant|hour)",
                "for the time(?! being)"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "goodbye for the instant",
              "juste": "goodbye for now",
              "test": "\"Goodbye for the instant. I will come back, I promise, when Costa Rica is free again,\" she wrote on the social network X, shortly before flying to Mexico.",
              "pourquoi": "« Pour l'instant » est une expression figée qui se dit for now (ou for the time being, for the moment). For the instant est un mot à mot que l'anglais n'emploie pas.",
              "regle": "Pour l'instant : <b>for now</b>, <b>for the time being</b>, <b>for the moment</b>.",
              "ex": "The border is closed for now.",
              "exfr": "La frontière est fermée pour l'instant.",
              "carte": {
                "fr": "pour l'instant",
                "en": "for now, for the time being"
              }
            },
            {
              "re": [
                "(goodbye|good bye|farewell|bye|adieu) so far",
                "so far (goodbye|farewell)"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "goodbye so far",
              "juste": "goodbye for now",
              "test": "\"Goodbye so far. I will come back, I promise, when Costa Rica is free again,\" she wrote on the social network X, shortly before flying to Mexico.",
              "pourquoi": "So far veut dire « jusqu'ici » : il fait le bilan de ce qui s'est passé jusqu'à maintenant (so far, 5,400 cases). « Pour l'instant » dans un adieu annonce une suite : for now.",
              "regle": "Pour l'instant (en attendant la suite) : <b>for now</b>. Jusqu'ici (bilan) : <b>so far</b>.",
              "ex": "So far, no country has offered her asylum.",
              "exfr": "Jusqu'ici, aucun pays ne lui a offert l'asile.",
              "carte": {
                "fr": "pour l'instant (adieu provisoire)",
                "en": "for now (so far = jusqu'ici)"
              }
            }
          ]
        },
        {
          "fr": "Je reviendrai, je le promets,",
          "en": "I will come back, I promise",
          "pourquoi": "« Je reviendrai » est un futur : I will come back (I'll come back), ou I will return. « Je le promets » se dit I promise, sans it.",
          "pts": 1,
          "ok": [
            "i (will|shall) (come back|return|be back)( here| to costa rica)? i promise( you)?",
            "i promise (you )?(that )?(i will|i shall) (come back|return|be back)",
            "i promise (you )?to (come back|return|be back)"
          ],
          "fautes": [
            {
              "re": [
                "i promise (it|so)",
                "i promise you it",
                "i promise it you"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "I will come back, I promise it",
              "juste": "I will come back, I promise",
              "test": "\"Goodbye for now. I will come back, I promise it, when Costa Rica is free again,\" she wrote on the social network X, shortly before flying to Mexico.",
              "pourquoi": "Le « le » de « je le promets » reprend ce qui vient d'être dit ; en anglais, I promise suffit, sans it. I promise it se dirait d'une chose qu'on promet de donner.",
              "regle": "En incise : <b>I promise</b>, I swear, I hope so (so avec hope, think, expect).",
              "ex": "I will call you tomorrow, I promise.",
              "exfr": "Je t'appellerai demain, je te le promets.",
              "carte": {
                "fr": "je le promets",
                "en": "I promise (sans it)"
              }
            },
            {
              "re": [
                "i (come back|return|return back|go back)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "I come back, I promise",
              "juste": "I will come back, I promise",
              "test": "\"Goodbye for now. I come back, I promise, when Costa Rica is free again,\" she wrote on the social network X, shortly before flying to Mexico.",
              "pourquoi": "« Je reviendrai » est un futur, et une promesse porte sur l'avenir : I will come back (I'll come back). Le présent I come back décrit une habitude.",
              "regle": "Promesse, décision sur l'avenir : <b>will + base verbale</b> (I will come back).",
              "ex": "I will be there, I promise.",
              "exfr": "J'y serai, je le promets.",
              "carte": {
                "fr": "je reviendrai",
                "en": "I will come back, I will return"
              }
            },
            {
              "re": [
                "return back"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "I will return back",
              "juste": "I will return / I will come back",
              "test": "\"Goodbye for now. I will return back, I promise, when Costa Rica is free again,\" she wrote on the social network X, shortly before flying to Mexico.",
              "pourquoi": "Return veut déjà dire « revenir » : return back répète l'idée. On dit return, ou come back.",
              "regle": "Revenir : <b>return</b> ou <b>come back</b>, jamais return back.",
              "ex": "She returned to Rome in December.",
              "exfr": "Elle est revenue à Rome en décembre.",
              "carte": {
                "fr": "revenir",
                "en": "to return, to come back"
              }
            }
          ]
        },
        {
          "fr": "quand le Costa Rica redeviendra libre »,",
          "en": "when Costa Rica is free again",
          "pourquoi": "Après when, pour un moment à venir, l'anglais met le présent, pas will : when Costa Rica is free again. « Redevenir » se dit be (ou become) … again, again en fin de groupe. Pas d'article devant le nom du pays.",
          "pts": 1,
          "ok": [
            "(when|once) costa rica (is|becomes|has become|is once again|becomes once again|is again|has once again become) (free|a free country)( again| once more| once again)",
            "(when|once) costa rica (is once again|becomes once again|is again|has once again become) (free|a free country)",
            "(when|once) costa rica (regains|has regained|recovers|has recovered|wins back|has won back|gets back) its (freedom|liberty)"
          ],
          "fautes": [
            {
              "re": [
                "when (the )?costa rica (will|shall|would|is going to)"
              ],
              "type": "grammaire",
              "pts": 0.75,
              "faux": "when Costa Rica will be free again",
              "juste": "when Costa Rica is free again",
              "test": "\"Goodbye for now. I will come back, I promise, when Costa Rica will be free again,\" she wrote on the social network X, shortly before flying to Mexico.",
              "pourquoi": "Après when, quand il annonce un moment futur, l'anglais met le présent, pas will : I will come back when Costa Rica is free again. Le français met le futur dans les deux propositions (je reviendrai quand il redeviendra) ; l'anglais ne le garde que dans la principale.",
              "regle": "Subordonnée de temps (when, as soon as, until) : <b>présent</b>, jamais will (I'll call you when I arrive).",
              "ex": "We will leave when the court decides.",
              "exfr": "Nous partirons quand le tribunal aura tranché.",
              "lecon": {
                "n": 17,
                "ancre": "emplois",
                "titre": "Le futur : pas de will après when"
              },
              "carte": {
                "fr": "quand il redeviendra",
                "en": "when it is … again (présent après when)"
              }
            },
            {
              "re": [
                "the costa rica"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "when the Costa Rica is free again",
              "juste": "when Costa Rica is free again",
              "test": "\"Goodbye for now. I will come back, I promise, when the Costa Rica is free again,\" she wrote on the social network X, shortly before flying to Mexico.",
              "pourquoi": "Un nom de pays ne prend pas d'article en anglais (Costa Rica, France, Mexico), sauf s'il est au pluriel ou contient un nom commun (the United States, the United Kingdom).",
              "regle": "Pays : <b>pas d'article</b> (Costa Rica, Mexico). Exceptions : the United States, the UK.",
              "ex": "Costa Rica has no army.",
              "exfr": "Le Costa Rica n'a pas d'armée.",
              "lecon": {
                "n": 4,
                "ancre": "zero-article",
                "titre": "L'article zéro"
              },
              "carte": {
                "fr": "le Costa Rica",
                "en": "Costa Rica (sans article)"
              }
            },
            {
              "re": [
                "(is|becomes|become|be|will be|will become) again free"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "when Costa Rica becomes again free",
              "juste": "when Costa Rica becomes free again",
              "test": "\"Goodbye for now. I will come back, I promise, when Costa Rica becomes again free,\" she wrote on the social network X, shortly before flying to Mexico.",
              "pourquoi": "Again se place en fin de groupe, après l'adjectif : free again. Le français dit « redevenir libre », l'anglais « become free again ».",
              "regle": "<b>Be / become + adjectif + again</b> (free again, safe again).",
              "ex": "The road is open again.",
              "exfr": "La route est de nouveau ouverte.",
              "carte": {
                "fr": "redevenir libre",
                "en": "to be free again"
              }
            },
            {
              "re": [
                "rebecomes?",
                "re becomes?",
                "redevient",
                "redeviendra"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "when Costa Rica rebecomes free",
              "juste": "when Costa Rica is free again",
              "test": "\"Goodbye for now. I will come back, I promise, when Costa Rica rebecomes free,\" she wrote on the social network X, shortly before flying to Mexico.",
              "pourquoi": "Rebecome n'existe pas : l'anglais n'ajoute pas re- à become. « Redevenir » se dit be … again ou become … again.",
              "regle": "Redevenir : <b>be / become … again</b>.",
              "ex": "Prices became affordable again.",
              "exfr": "Les prix sont redevenus abordables.",
              "carte": {
                "fr": "redevenir",
                "en": "to become … again"
              }
            },
            {
              "re": [
                "(when|once) costa rica (is|becomes|will be|will become) (free|a free country)(?! again| once)"
              ],
              "type": "oubli",
              "pts": 0.25,
              "faux": "when Costa Rica is free",
              "juste": "when Costa Rica is free again",
              "test": "\"Goodbye for now. I will come back, I promise, when Costa Rica is free,\" she wrote on the social network X, shortly before flying to Mexico.",
              "pourquoi": "Le re- de « redeviendra » compte : le Costa Rica a été libre, et Mme Albanese dit qu'il ne l'est plus. Sans again, la phrase laisse croire qu'il ne l'a jamais été.",
              "regle": "Redevenir, refaire : verbe + <b>again</b> (be free again, open again).",
              "ex": "The airport will open again on Monday.",
              "exfr": "L'aéroport rouvrira lundi.",
              "carte": {
                "fr": "redevenir libre",
                "en": "to be free again"
              }
            }
          ]
        },
        {
          "fr": "a-t-elle écrit sur le réseau social X,",
          "en": "she wrote on the social network X",
          "pourquoi": "Après une citation : she wrote, au prétérit, sans inversion. Sur un réseau social : on (on X, on the social network X). Le nom qui précise se place devant : social network.",
          "pts": 0.75,
          "ok": [
            "(she|((ms |mrs )?(francesca )?albanese)) (wrote|posted|tweeted|said|declared|wrote in a post|said in a post|posted a message|wrote in a message) (on|in a post on|in a message on) (the )?((social (network|media platform|media site|media network|platform|media|networking site)|platform|site|network|social networking site) )?x( the (social network|social media platform|platform|social media site))?"
          ],
          "fautes": [
            {
              "re": [
                "she (has|had) (written|posted|tweeted|wrote)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "she has written on X",
              "juste": "she wrote on X",
              "test": "\"Goodbye for now. I will come back, I promise, when Costa Rica is free again,\" she has written on the social network X, shortly before flying to Mexico.",
              "pourquoi": "Le message a été publié à un moment passé précis, juste avant son départ : prétérit, she wrote. Le present perfect ne convient pas à un récit daté.",
              "regle": "Récit d'un fait passé : <b>prétérit</b> (she wrote, she posted).",
              "ex": "He posted a photo on X before leaving.",
              "exfr": "Il a publié une photo sur X avant de partir.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present perfect ou prétérit"
              },
              "carte": {
                "fr": "a-t-elle écrit",
                "en": "she wrote (prétérit)"
              }
            },
            {
              "re": [
                "(wrote|posted) she",
                "has she (written|posted)",
                "did she (write|post)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "wrote she",
              "juste": "she wrote",
              "test": "\"Goodbye for now. I will come back, I promise, when Costa Rica is free again,\" wrote she on the social network X, shortly before flying to Mexico.",
              "pourquoi": "L'inversion « a-t-elle écrit » est propre au français. Avec un pronom, l'anglais garde l'ordre sujet + verbe : she wrote.",
              "regle": "Après une citation : <b>she wrote</b>, she added (jamais wrote she).",
              "ex": "\"See you soon,\" she wrote.",
              "exfr": "« À bientôt », a-t-elle écrit.",
              "carte": {
                "fr": "a-t-elle écrit",
                "en": "she wrote"
              }
            },
            {
              "re": [
                "(network|networks|media) social",
                "reseaux? social"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "the network social X",
              "juste": "the social network X",
              "test": "\"Goodbye for now. I will come back, I promise, when Costa Rica is free again,\" she wrote on the network social X, shortly before flying to Mexico.",
              "pourquoi": "Le mot qui précise se place devant le nom : a social network, social media. L'ordre « réseau social » du français s'inverse.",
              "regle": "Adjectif <b>devant le nom</b> : a social network.",
              "ex": "Social networks spread news very fast.",
              "exfr": "Les réseaux sociaux diffusent l'information très vite.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "un réseau social",
                "en": "a social network"
              }
            }
          ]
        },
        {
          "fr": "peu avant de s'envoler pour le Mexique.",
          "en": "shortly before flying to Mexico",
          "pourquoi": "« Peu avant » : shortly before (ou just before). Après before, préposition, le verbe prend la forme en -ing : flying. Fly to Mexico (ou leave for Mexico), sans article devant le nom du pays.",
          "pts": 0.75,
          "ok": [
            "(shortly |just |not long |a short time |moments |minutes |a little |only minutes |hours )?before (flying|taking off|leaving|departing|she flew|she left|she took off|she departed|boarding a (plane|flight)|heading|setting off|she flew off|flying off|jetting off|she set off|she headed) (to|for) mexico"
          ],
          "fautes": [
            {
              "re": [
                "before to (fly|leave|depart|take off|board|head|go)",
                "before (fly|depart|take off|board)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "before to fly to Mexico",
              "juste": "before flying to Mexico",
              "test": "\"Goodbye for now. I will come back, I promise, when Costa Rica is free again,\" she wrote on the social network X, shortly before to fly to Mexico.",
              "pourquoi": "Before est ici une préposition : le verbe qui suit prend la forme en -ing (before flying). « Avant de » se calque à tort en before to.",
              "regle": "<b>Before / after / without + V-ing</b> (before flying, after landing).",
              "ex": "She called her family before boarding the plane.",
              "exfr": "Elle a appelé sa famille avant d'embarquer.",
              "lecon": {
                "n": 23,
                "ancre": "prepositions",
                "titre": "Préposition + V-ing"
              },
              "carte": {
                "fr": "avant de s'envoler",
                "en": "before flying"
              }
            },
            {
              "re": [
                "the mexico"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "flying to the Mexico",
              "juste": "flying to Mexico",
              "test": "\"Goodbye for now. I will come back, I promise, when Costa Rica is free again,\" she wrote on the social network X, shortly before flying to the Mexico.",
              "pourquoi": "Un nom de pays ne prend pas d'article en anglais : Mexico, France, Costa Rica. Le français dit « le Mexique », l'anglais Mexico tout court.",
              "regle": "Pays : <b>pas d'article</b> (to Mexico, in Mexico).",
              "ex": "She arrived in Mexico on Saturday.",
              "exfr": "Elle est arrivée au Mexique samedi.",
              "lecon": {
                "n": 4,
                "ancre": "zero-article",
                "titre": "L'article zéro"
              },
              "carte": {
                "fr": "le Mexique",
                "en": "Mexico (sans article)"
              }
            },
            {
              "re": [
                "(fly|flying|flew|flying away|fly away|flew away) (for|in|at) mexico"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "flying for Mexico",
              "juste": "flying to Mexico / leaving for Mexico",
              "test": "\"Goodbye for now. I will come back, I promise, when Costa Rica is free again,\" she wrote on the social network X, shortly before flying for Mexico.",
              "pourquoi": "Avec fly, la destination prend to (fly to Mexico). For marque la destination seulement avec leave, depart ou head (leave for Mexico).",
              "regle": "Destination : <b>fly to</b>, go to ; <b>leave for</b>, head for.",
              "ex": "She left for Mexico City at dawn.",
              "exfr": "Elle est partie pour Mexico à l'aube.",
              "carte": {
                "fr": "s'envoler pour",
                "en": "to fly to (leave for)"
              }
            },
            {
              "re": [
                "(soon|few) before"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "soon before flying",
              "juste": "shortly before flying",
              "test": "\"Goodbye for now. I will come back, I promise, when Costa Rica is free again,\" she wrote on the social network X, soon before flying to Mexico.",
              "pourquoi": "« Peu avant » se dit shortly before ou just before. Soon veut dire « bientôt » et ne se combine pas avec before dans ce sens.",
              "regle": "Peu avant : <b>shortly before, just before</b>. Peu après : shortly after.",
              "ex": "The plane took off shortly after midnight.",
              "exfr": "L'avion a décollé peu après minuit.",
              "carte": {
                "fr": "peu avant",
                "en": "shortly before"
              }
            }
          ]
        }
      ]
    }
  ],
  "difficulte": {
    "note": 3,
    "texte": "Des relatives, le plus-que-parfait et le subjonctif à traduire, des citations au discours direct et quelques mots rares (honoris causa, ordonnance judiciaire)."
  },
  "image": {
    "src": "actualites/es/images/costa-rica-mexique-albanese-entree-refusee-2026.webp",
    "alt": "Francesca Albanese souriante devant un drapeau mexicain tenu par la foule",
    "legende": "Francesca Albanese accueillie au Mexique après le refus du Costa Rica.",
    "credit": "Noovo Info"
  }
};
