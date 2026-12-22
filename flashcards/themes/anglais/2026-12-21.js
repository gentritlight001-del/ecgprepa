/* Thème du jour d'anglais, 21 décembre 2026 (voir CLAUDE.md, « Thème du jour »).
   Phrases du propriétaire, tirées de franceinfo, « Plus de 120 migrants découverts sur une île inhabitée de Thaïlande,
   une enquête ouverte pour traite d'êtres humains » :
   https://www.franceinfo.fr/monde/asie/plus-de-120-migrants-decouverts-sur-une-ile-inhabitee-de-thailande-une-enquete-ouverte-pour-traite-d-etres-humains_8337447.html
   Phrase 4 raccourcie (« de fortune » retiré) pour tenir en 200 caractères.
   ((…)) = mot d'une carte du paquet d'anglais (cartes, dans l'ordre) ; [[…]] = mot nouveau (aides, dans l'ordre).
   Motifs `ok` et `re` : expressions régulières en minuscules, sans accents, nombres en chiffres, orthographe
   américaine, jamais de tiret (flashcards/theme-correcteur.js). */
window.ECG_THEMES_DONNEES = window.ECG_THEMES_DONNEES || {};
window.ECG_THEMES_DONNEES["anglais/2026-12-21"] = {
  "langue": "anglais",
  "date": "2026-12-21",
  "titre": "Thaïlande : plus de 120 migrants sur une île déserte",
  "source": {
    "media": "franceinfo",
    "titre": "Plus de 120 migrants découverts sur une île inhabitée de Thaïlande, une enquête ouverte pour traite d'êtres humains",
    "date": "20 décembre 2026",
    "url": "https://www.franceinfo.fr/monde/asie/plus-de-120-migrants-decouverts-sur-une-ile-inhabitee-de-thailande-une-enquete-ouverte-pour-traite-d-etres-humains_8337447.html"
  },
  "phrases": [
    {
      "fr": "Les autorités thaïlandaises ont découvert plus de 120 migrants originaires du Bangladesh et de [[Birmanie]] sur une île [[inhabitée]] [[au large de]] leurs côtes, a annoncé la police dimanche 20 décembre.",
      "cartes": [],
      "aides": [
        {
          "fr": "la Birmanie",
          "en": "Myanmar (ou Burma)"
        },
        {
          "fr": "inhabité (où personne ne vit)",
          "en": "uninhabited"
        },
        {
          "fr": "au large de (en mer, près de)",
          "en": "off"
        }
      ],
      "proposition": "Thai authorities have discovered more than 120 migrants from Bangladesh and Myanmar on an uninhabited island off their coast, police announced on Sunday, December 20.",
      "autres": [
        "Thai authorities found over 120 migrants from Bangladesh and Burma on a deserted island off the Thai coast, police said on Sunday 20 December."
      ],
      "tests": [
        "The Thai authorities have found more than 120 migrants originally from Bangladesh and Myanmar on an uninhabited island off the coast of Thailand, the police announced on Sunday.",
        "Police announced on Sunday, December 20, that Thai authorities had discovered more than 120 migrants from Myanmar and Bangladesh on an uninhabited island off their coastline."
      ],
      "morceaux": [
        {
          "fr": "Les autorités thaïlandaises ont découvert",
          "en": "Thai authorities have discovered",
          "pts": 1,
          "pourquoi": "Thaïlandais se dit Thai (pays : Thailand). Comme tout adjectif, il reste invariable et prend une majuscule. Découvrir : to discover (ou to find). Le fait vient d'être annoncé : present perfect (have discovered) ou prétérit (discovered).",
          "ok": [
            "(the )?thai authorities (have |had )?(discovered|found|uncovered|located|come across)",
            "(the )?authorities (in|of) thailand (have |had )?(discovered|found|uncovered|located|come across)",
            "thailand's authorities (have |had )?(discovered|found|uncovered|located|come across)"
          ],
          "fautes": [
            {
              "re": [
                "thailandese",
                "thailandish",
                "thailandian",
                "thailandians",
                "thailandais",
                "thailandaise",
                "thailandeses"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "Thailandese authorities",
              "juste": "Thai authorities",
              "test": "Thailandese authorities have discovered more than 120 migrants from Bangladesh and Myanmar on an uninhabited island off their coast, police announced on Sunday, December 20.",
              "pourquoi": "L'adjectif de nationalité ne se fabrique pas sur le nom du pays : Thailand donne Thai, un mot court qui n'a rien à voir avec « thaïlandais ». Thailandese n'existe pas, un anglophone hésiterait sur le pays visé.",
              "regle": "Thaïlandais : <b>Thai</b> (le pays : Thailand).",
              "ex": "Thai police raided the camp.",
              "exfr": "La police thaïlandaise a fait une descente dans le camp.",
              "carte": {
                "fr": "thaïlandais",
                "en": "Thai"
              }
            },
            {
              "re": [
                "thais authorities",
                "thai's authorities"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "Thais authorities",
              "juste": "Thai authorities",
              "test": "Thais authorities have discovered more than 120 migrants from Bangladesh and Myanmar on an uninhabited island off their coast, police announced on Sunday, December 20.",
              "pourquoi": "Devant un nom, l'adjectif anglais ne s'accorde jamais : Thai authorities, comme French companies. Thais, avec un s, est le nom (les Thaïlandais), pas l'adjectif.",
              "regle": "L'adjectif est <b>invariable</b> : Thai authorities, Thai islands.",
              "ex": "Thai beaches attract millions of tourists.",
              "exfr": "Les plages thaïlandaises attirent des millions de touristes.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "les autorités thaïlandaises",
                "en": "Thai authorities (sans s)"
              }
            },
            {
              "re": [
                "authorities (have|has) (discover|find|uncover|locate)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "have discover",
              "juste": "have discovered",
              "test": "Thai authorities have discover more than 120 migrants from Bangladesh and Myanmar on an uninhabited island off their coast, police announced on Sunday, December 20.",
              "pourquoi": "Le present perfect se forme avec have suivi du participe passé : have discovered, have found. Have discover mélange deux temps.",
              "regle": "Present perfect : <b>have / has + participe passé</b>.",
              "ex": "Police have found the boat.",
              "exfr": "La police a retrouvé le bateau.",
              "lecon": {
                "n": 14,
                "ancre": "formation",
                "titre": "La formation du present perfect"
              },
              "carte": {
                "fr": "ont découvert",
                "en": "have discovered"
              }
            }
          ]
        },
        {
          "fr": "plus de 120 migrants originaires du Bangladesh et de Birmanie",
          "en": "more than 120 migrants from Bangladesh and Myanmar",
          "pts": 1,
          "pourquoi": "Plus de + nombre : more than (ou over). Originaire de : from, tout simplement. Les noms de pays s'emploient sans article : from Bangladesh, from Myanmar (la Birmanie, appelée aussi Burma).",
          "ok": [
            "(more than|over|upwards of|upward of|in excess of) 120 (migrants|people|persons|individuals) (originally from|originating from|from|who came from|coming from|hailing from|who were from|natives of) (bangladesh and (myanmar|burma)|(myanmar|burma) and bangladesh)",
            "(more than|over|upwards of|in excess of) 120 (bangladeshi and (burmese|myanmar)|(burmese|myanmar) and bangladeshi) (migrants|nationals|people)"
          ],
          "fautes": [
            {
              "re": [
                "(more|plus) (of|de) 120",
                "plus than 120",
                "more 120"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "more of 120 migrants",
              "juste": "more than 120 migrants",
              "test": "Thai authorities have discovered more of 120 migrants from Bangladesh and Myanmar on an uninhabited island off their coast, police announced on Sunday, December 20.",
              "pourquoi": "Devant un nombre, « plus de » se dit more than (ou over). More of s'emploie devant un nom déterminé, avec le sens de « davantage de » (more of the money : une plus grande partie de l'argent).",
              "regle": "Plus de + nombre : <b>more than</b>, <b>over</b> (more than 120).",
              "ex": "More than 2,000 Rohingya fled by boat.",
              "exfr": "Plus de 2 000 Rohingyas ont fui par bateau.",
              "carte": {
                "fr": "plus de 120",
                "en": "more than 120"
              }
            },
            {
              "re": [
                "the bangladesh",
                "the (myanmar|burma)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "from the Bangladesh",
              "juste": "from Bangladesh",
              "test": "Thai authorities have discovered more than 120 migrants from the Bangladesh and Myanmar on an uninhabited island off their coast, police announced on Sunday, December 20.",
              "pourquoi": "Les noms de pays s'emploient sans article en anglais : Bangladesh, Myanmar, Thailand, France. Le the ne s'emploie qu'avec les noms pluriels ou formés sur un nom commun (the United States, the United Kingdom).",
              "regle": "Nom de pays : <b>pas d'article</b> (from Bangladesh), sauf the United States, the UK.",
              "ex": "They came from Myanmar.",
              "exfr": "Ils venaient de Birmanie.",
              "lecon": {
                "n": 4,
                "ancre": "zero-article",
                "titre": "L'article zéro"
              },
              "carte": {
                "fr": "du Bangladesh",
                "en": "from Bangladesh (sans the)"
              }
            },
            {
              "re": [
                "birmania",
                "birmanie",
                "birmany",
                "burmania"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "Birmania",
              "juste": "Myanmar (Burma)",
              "test": "Thai authorities have discovered more than 120 migrants from Bangladesh and Birmania on an uninhabited island off their coast, police announced on Sunday, December 20.",
              "pourquoi": "La Birmanie se dit Myanmar, son nom officiel depuis 1989, ou Burma, l'ancien nom encore employé par une partie de la presse britannique. Birmania est la forme espagnole ou italienne.",
              "regle": "La Birmanie : <b>Myanmar</b> ou <b>Burma</b>.",
              "ex": "Myanmar's army seized power in 2021.",
              "exfr": "L'armée birmane a pris le pouvoir en 2021.",
              "carte": {
                "fr": "la Birmanie",
                "en": "Myanmar, Burma"
              }
            }
          ]
        },
        {
          "fr": "sur une île inhabitée au large de leurs côtes,",
          "en": "on an uninhabited island off their coast",
          "pts": 1,
          "pourquoi": "Sur une île : on an island (on, comme sur une surface). Inhabitée, où personne ne vit : uninhabited (ou deserted). Au large de : off, une simple préposition (off the coast, off Krabi).",
          "ok": [
            "on (an (uninhabited|unpopulated) island|a (deserted|desert) island) (located |lying |situated |just )?off ((their|its|the thai|thailand's|thailand s|the|the country's|the country s) (coast|coasts|coastline|shores?)|(the )?(coast|coastline|shores?) of thailand|thailand)"
          ],
          "fautes": [
            {
              "re": [
                "inhabited island"
              ],
              "type": "contresens",
              "pts": 0.5,
              "faux": "an inhabited island",
              "juste": "an uninhabited island",
              "test": "Thai authorities have discovered more than 120 migrants from Bangladesh and Myanmar on an inhabited island off their coast, police announced on Sunday, December 20.",
              "pourquoi": "Faux ami redoutable : inhabited veut dire « habité » (to inhabit : habiter). Une île inhabitée, où personne ne vit, est uninhabited, avec le préfixe négatif un-. An inhabited island dit exactement le contraire.",
              "regle": "Inhabité (personne n'y vit) : <b>uninhabited</b>. Inhabited : habité.",
              "ex": "The island has been uninhabited since 1950.",
              "exfr": "L'île est inhabitée depuis 1950.",
              "carte": {
                "fr": "inhabité",
                "en": "uninhabited (inhabited = habité)"
              }
            },
            {
              "re": [
                "(in|at) the (large|wide) (of|off)",
                "off the large",
                "in large of",
                "at large of"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "in the large of their coast",
              "juste": "off their coast",
              "test": "Thai authorities have discovered more than 120 migrants from Bangladesh and Myanmar on an uninhabited island in the large of their coast, police announced on Sunday, December 20.",
              "pourquoi": "« Au large de » ne se traduit pas mot à mot : large en anglais veut dire « grand ». L'anglais emploie la préposition off, qui suffit à dire « en mer, à quelque distance de ».",
              "regle": "Au large de : <b>off</b> (off the coast, off Krabi).",
              "ex": "The boat sank off the coast of Malaysia.",
              "exfr": "Le bateau a sombré au large des côtes malaisiennes.",
              "carte": {
                "fr": "au large de",
                "en": "off"
              }
            },
            {
              "re": [
                "a uninhabited"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "a uninhabited island",
              "juste": "an uninhabited island",
              "test": "Thai authorities have discovered more than 120 migrants from Bangladesh and Myanmar on a uninhabited island off their coast, police announced on Sunday, December 20.",
              "pourquoi": "Devant un mot qui commence par un son voyelle, l'article indéfini devient an : an uninhabited island, an island.",
              "regle": "<b>An</b> devant un son voyelle (an island), <b>a</b> devant un son consonne.",
              "ex": "It is an uninhabited area.",
              "exfr": "C'est une zone inhabitée.",
              "lecon": {
                "n": 4,
                "ancre": "a-an",
                "titre": "A ou an"
              },
              "carte": {
                "fr": "une île inhabitée",
                "en": "an uninhabited island"
              }
            },
            {
              "re": [
                "(in|at) (an|a) (uninhabited|unpopulated|deserted|desert|small|little) island"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "in an uninhabited island",
              "juste": "on an uninhabited island",
              "test": "Thai authorities have discovered more than 120 migrants from Bangladesh and Myanmar in an uninhabited island off their coast, police announced on Sunday, December 20.",
              "pourquoi": "On est on an island, comme sur une surface. In an island s'entend comme « à l'intérieur de l'île » et sonne faux pour dire où l'on a trouvé quelqu'un.",
              "regle": "Sur une île : <b>on an island</b>.",
              "ex": "They lived on a small island.",
              "exfr": "Ils vivaient sur une petite île.",
              "lecon": {
                "n": 9,
                "ancre": "lieu-detail",
                "titre": "In, on, at : la position dans l'espace"
              },
              "carte": {
                "fr": "sur une île",
                "en": "on an island"
              }
            }
          ]
        },
        {
          "fr": "a annoncé la police dimanche 20 décembre.",
          "en": "police announced on Sunday, December 20",
          "pts": 1,
          "pourquoi": "La police : police, souvent sans the dans la presse. Le moment est daté (dimanche 20 décembre) : prétérit, announced. Devant un jour, on : on Sunday, December 20 (ou on Sunday 20 December).",
          "ok": [
            "(the )?police (announced|said|reported|stated|revealed|declared|confirmed) (this |it )?(on )?sunday( december 20(th)?| 20(th)? december| (the )?20th of december| the 20th)?",
            "(said|announced) (the )?police (on )?sunday( december 20(th)?| 20(th)? december| (the )?20th of december| the 20th)?",
            "according to (a statement by |a statement from )?(the )?police (on )?sunday( december 20(th)?| 20(th)? december| (the )?20th of december| the 20th)?",
            "(the )?police (announced|said|reported|stated|revealed|declared|confirmed) (on )?sunday( december 20(th)?| 20(th)? december| (the )?20th of december| the 20th)? that"
          ],
          "fautes": [
            {
              "re": [
                "police (has|have) (announced|said|reported|stated|revealed|declared|confirmed) (on )?sunday"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "police have announced on Sunday",
              "juste": "police announced on Sunday",
              "test": "Thai authorities have discovered more than 120 migrants from Bangladesh and Myanmar on an uninhabited island off their coast, police have announced on Sunday, December 20.",
              "pourquoi": "Le present perfect ne s'emploie jamais avec un moment passé précis : dès qu'on dit on Sunday (dimanche), il faut le prétérit, announced.",
              "regle": "Moment passé daté : <b>prétérit</b> (announced on Sunday).",
              "ex": "The minister resigned on Monday.",
              "exfr": "La ministre a démissionné lundi.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present perfect ou prétérit"
              },
              "carte": {
                "fr": "a annoncé dimanche",
                "en": "announced on Sunday"
              }
            },
            {
              "re": [
                "(on |in )?the sunday"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "on the Sunday",
              "juste": "on Sunday",
              "test": "Thai authorities have discovered more than 120 migrants from Bangladesh and Myanmar on an uninhabited island off their coast, police announced on the Sunday, December 20.",
              "pourquoi": "Devant un jour de la semaine, on dit on Sunday, sans article. On the Sunday voudrait dire « ce dimanche-là », dans un récit.",
              "regle": "Jour de la semaine : <b>on Sunday</b>, sans article.",
              "ex": "The talks resume on Monday.",
              "exfr": "Les négociations reprennent lundi.",
              "lecon": {
                "n": 9,
                "ancre": "temps-detail",
                "titre": "In, on, at : la position dans le temps"
              },
              "carte": {
                "fr": "dimanche",
                "en": "on Sunday"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "Quarante-deux migrants, dont 18 Rohingyas et 24 Bangladais, ont été retrouvés samedi sur Koh Kam, une petite île au large de Krabi, destination touristique [[prisée]] du sud de la Thaïlande.",
      "cartes": [],
      "aides": [
        {
          "fr": "prisé, très recherché",
          "en": "popular, sought-after"
        }
      ],
      "proposition": "Forty-two migrants, including 18 Rohingya and 24 Bangladeshis, were found on Saturday on Koh Kam, a small island off Krabi, a popular tourist destination in southern Thailand.",
      "autres": [
        "On Saturday, forty-two migrants, 18 of whom were Rohingya and 24 Bangladeshi, were found on Koh Kam, a small island off Krabi, a sought-after tourist destination in the south of Thailand."
      ],
      "tests": [
        "Forty-two migrants, among them 18 Rohingya and 24 Bangladeshis, were discovered on Koh Kam on Saturday, a small island off Krabi, a popular tourist destination in southern Thailand.",
        "42 people, including 18 Rohingyas and 24 people from Bangladesh, were found on Saturday on Koh Kam, a tiny island off the coast of Krabi, a much-loved holiday destination in the south of Thailand."
      ],
      "morceaux": [
        {
          "fr": "Quarante-deux migrants, dont 18 Rohingyas et 24 Bangladais,",
          "en": "Forty-two migrants, including 18 Rohingya and 24 Bangladeshis",
          "pts": 1.25,
          "pourquoi": "« Dont » qui introduit une partie d'un groupe se dit including (ou among them, 18 of whom were). Bangladais : Bangladeshis. Rohingya peut rester invariable (18 Rohingya) ou prendre un s.",
          "ok": [
            "42 (migrants|people|persons|individuals) (including|among them|among whom( were| there were)?|comprising|of whom|with|among which) 18 rohingyas?( muslims| refugees| people)? and 24 (bangladeshis|bangladeshi|bangladeshi (nationals|people|citizens|migrants)|from bangladesh|people from bangladesh)",
            "42 (migrants|people|persons|individuals) 18 of (whom|them) (were|are) rohingyas?( muslims| refugees| people)? and 24 (of whom |of them )?((were|are) )?(bangladeshis|bangladeshi|bangladeshi (nationals|people|citizens|migrants)|from bangladesh|people from bangladesh)"
          ],
          "fautes": [
            {
              "re": [
                "(whose|of which|from which|from whom|of who) 18"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "whose 18 Rohingya",
              "juste": "including 18 Rohingya",
              "test": "Forty-two migrants, whose 18 Rohingya and 24 Bangladeshis, were found on Saturday on Koh Kam, a small island off Krabi, a popular tourist destination in southern Thailand.",
              "pourquoi": "Whose traduit le « dont » de possession (the man whose car… : l'homme dont la voiture…). Ici, « dont » annonce une partie du groupe : l'anglais dit including, among them, ou 18 of whom were.",
              "regle": "« Dont » (une partie d'un groupe) : <b>including</b>, <b>18 of whom</b>. Whose : possession.",
              "ex": "Ten people, including two children, were injured.",
              "exfr": "Dix personnes, dont deux enfants, ont été blessées.",
              "lecon": {
                "n": 26,
                "ancre": "whose",
                "titre": "Whose et dont"
              },
              "carte": {
                "fr": "dont (une partie du groupe)",
                "en": "including"
              }
            },
            {
              "re": [
                "bangladeshians",
                "bangladeshese",
                "bangladais",
                "bangladaises",
                "bangladeshs",
                "bangladeshies",
                "bangladians"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "Bangladeshians",
              "juste": "Bangladeshis",
              "test": "Forty-two migrants, including 18 Rohingya and 24 Bangladeshians, were found on Saturday on Koh Kam, a small island off Krabi, a popular tourist destination in southern Thailand.",
              "pourquoi": "L'habitant du Bangladesh est a Bangladeshi, au pluriel Bangladeshis : on ajoute simplement -i au nom du pays, comme Pakistani ou Iraqi.",
              "regle": "Bangladais : <b>a Bangladeshi</b>, des <b>Bangladeshis</b>.",
              "ex": "Many Bangladeshis work in Malaysia.",
              "exfr": "Beaucoup de Bangladais travaillent en Malaisie.",
              "carte": {
                "fr": "un Bangladais",
                "en": "a Bangladeshi"
              }
            }
          ]
        },
        {
          "fr": "ont été retrouvés samedi sur Koh Kam,",
          "en": "were found on Saturday on Koh Kam",
          "pts": 1.25,
          "pourquoi": "Retrouver des personnes : to find (ou to discover). Le passif se forme avec be + participe passé ; le moment est daté (samedi), donc be au prétérit : were found. On Saturday, et on Koh Kam (sur une île).",
          "ok": [
            "(were|had been) (then )?(found|discovered|located|rescued|picked up|intercepted) ((on )?saturday on (koh kam|koh kam island|the island of koh kam|ko kam|kam island)|on (koh kam|koh kam island|the island of koh kam|ko kam|kam island) (on )?saturday)",
            "on saturday ([^ ]+ ){1,25}(were|had been) (found|discovered|located|rescued|picked up|intercepted) on (koh kam|koh kam island|the island of koh kam|ko kam|kam island)"
          ],
          "fautes": [
            {
              "re": [
                "(have|has) been (found|discovered|located|rescued|picked up|retrieved|refound) ((on )?saturday|on (koh kam|ko kam))"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "have been found on Saturday",
              "juste": "were found on Saturday",
              "test": "Forty-two migrants, including 18 Rohingya and 24 Bangladeshis, have been found on Saturday on Koh Kam, a small island off Krabi, a popular tourist destination in southern Thailand.",
              "pourquoi": "Le moment est précis et passé (samedi) : le present perfect est exclu, même au passif. Il faut be au prétérit : were found on Saturday.",
              "regle": "Passif daté : <b>was / were + participe passé</b> (were found on Saturday).",
              "ex": "The boat was spotted on Friday.",
              "exfr": "Le bateau a été repéré vendredi.",
              "lecon": {
                "n": 25,
                "ancre": "formation",
                "titre": "La formation du passif"
              },
              "carte": {
                "fr": "ont été retrouvés samedi",
                "en": "were found on Saturday"
              }
            },
            {
              "re": [
                "refound",
                "re found",
                "retrouved",
                "retrieved"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "were retrieved",
              "juste": "were found",
              "test": "Forty-two migrants, including 18 Rohingya and 24 Bangladeshis, were retrieved on Saturday on Koh Kam, a small island off Krabi, a popular tourist destination in southern Thailand.",
              "pourquoi": "To retrieve, c'est récupérer un objet (ou un corps). Pour des personnes vivantes qu'on retrouve, l'anglais dit to find ou to discover ; refound n'existe pas.",
              "regle": "Retrouver qqn : <b>to find</b>. To retrieve : récupérer un objet.",
              "ex": "Rescuers found the missing hikers.",
              "exfr": "Les secours ont retrouvé les randonneurs disparus.",
              "carte": {
                "fr": "retrouver des personnes",
                "en": "to find"
              }
            },
            {
              "re": [
                "was (found|discovered|located|rescued)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "was found",
              "juste": "were found",
              "test": "Forty-two migrants, including 18 Rohingya and 24 Bangladeshis, was found on Saturday on Koh Kam, a small island off Krabi, a popular tourist destination in southern Thailand.",
              "pourquoi": "Le sujet est au pluriel (forty-two migrants) : be se met au pluriel, were found.",
              "regle": "Sujet pluriel : <b>were</b> + participe passé.",
              "ex": "Two boats were seized.",
              "exfr": "Deux bateaux ont été saisis.",
              "carte": {
                "fr": "ont été retrouvés",
                "en": "were found"
              }
            }
          ]
        },
        {
          "fr": "une petite île au large de Krabi,",
          "en": "a small island off Krabi",
          "pts": 0.75,
          "pourquoi": "En apposition, l'anglais garde l'article : Koh Kam, a small island. Au large de : off (off Krabi, ou off the coast of Krabi).",
          "ok": [
            "a (small|little|tiny) island (just )?(off( the coast of)?|near|close to|not far from) krabi",
            "a (small|little|tiny) island off the krabi (coast|coastline)"
          ],
          "fautes": [
            {
              "re": [
                "kam (small|little|tiny) island"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "Koh Kam, small island",
              "juste": "Koh Kam, a small island",
              "test": "Forty-two migrants, including 18 Rohingya and 24 Bangladeshis, were found on Saturday on Koh Kam, small island off Krabi, a popular tourist destination in southern Thailand.",
              "pourquoi": "Le français supprime l'article dans l'apposition (« Koh Kam, petite île »), l'anglais le garde : Koh Kam, a small island.",
              "regle": "Apposition : <b>a / an + nom</b> (Krabi, a popular destination).",
              "ex": "Phuket, a large island, attracts millions.",
              "exfr": "Phuket, grande île, attire des millions de visiteurs.",
              "lecon": {
                "n": 4,
                "ancre": "a-an",
                "titre": "A ou an"
              },
              "carte": {
                "fr": "Koh Kam, petite île",
                "en": "Koh Kam, a small island"
              }
            },
            {
              "re": [
                "ile",
                "iles",
                "islet of krabi"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "a small ile",
              "juste": "a small island",
              "test": "Forty-two migrants, including 18 Rohingya and 24 Bangladeshis, were found on Saturday on Koh Kam, a small ile off Krabi, a popular tourist destination in southern Thailand.",
              "pourquoi": "L'île se dit island (le s ne se prononce pas). Isle n'existe que dans des noms propres ou en poésie (the Isle of Man).",
              "regle": "Une île : <b>an island</b>.",
              "ex": "The island has no fresh water.",
              "exfr": "L'île n'a pas d'eau douce.",
              "carte": {
                "fr": "une île",
                "en": "an island"
              }
            },
            {
              "re": [
                "near (from|of) krabi",
                "close of krabi"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "near from Krabi",
              "juste": "near Krabi",
              "test": "Forty-two migrants, including 18 Rohingya and 24 Bangladeshis, were found on Saturday on Koh Kam, a small island near from Krabi, a popular tourist destination in southern Thailand.",
              "pourquoi": "Near est déjà une préposition : near Krabi, sans from ni of (le français dit « près de »).",
              "regle": "Près de : <b>near</b> + nom, sans from.",
              "ex": "They live near the coast.",
              "exfr": "Ils vivent près de la côte.",
              "carte": {
                "fr": "près de",
                "en": "near"
              }
            }
          ]
        },
        {
          "fr": "destination touristique prisée du sud de la Thaïlande.",
          "en": "a popular tourist destination in southern Thailand",
          "pts": 0.75,
          "pourquoi": "Encore une apposition, donc un article : a popular tourist destination. Touristique devant un nom : tourist (a tourist destination). Prisée : popular. Du sud de la Thaïlande : in southern Thailand (ou in the south of Thailand).",
          "ok": [
            "a (popular|sought after|favorite|favourite|prized|much loved|well loved|favored|favoured|highly prized|beloved|hugely popular|very popular|much visited|well known|top) (tourist|holiday|vacation|travel|beach) (destination|spot|resort|hotspot|hot spot|getaway) (in|of) (southern thailand|the south of thailand|thailand's south|thailand s south|south thailand|the thai south)",
            "a (tourist|holiday) (destination|hotspot|hot spot) (that is |which is )?(popular|very popular) (with|among) (tourists|visitors|travelers|holidaymakers) in (southern thailand|the south of thailand)"
          ],
          "fautes": [
            {
              "re": [
                "touristic"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "a popular touristic destination",
              "juste": "a popular tourist destination",
              "test": "Forty-two migrants, including 18 Rohingya and 24 Bangladeshis, were found on Saturday on Koh Kam, a small island off Krabi, a popular touristic destination in southern Thailand.",
              "pourquoi": "Touristic existe mais sonne péjoratif ou maladroit. Devant un nom, l'anglais emploie le nom tourist comme un adjectif : a tourist destination, a tourist resort.",
              "regle": "Touristique : <b>tourist</b> + nom (a tourist destination).",
              "ex": "Tourist numbers rose by 20%.",
              "exfr": "Le nombre de touristes a augmenté de 20 %.",
              "carte": {
                "fr": "une destination touristique",
                "en": "a tourist destination"
              }
            },
            {
              "re": [
                "krabi (popular|prized|sought after|favorite|favourite|appreciated|very popular|famous) (tourist|touristic)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "Krabi, popular tourist destination",
              "juste": "Krabi, a popular tourist destination",
              "test": "Forty-two migrants, including 18 Rohingya and 24 Bangladeshis, were found on Saturday on Koh Kam, a small island off Krabi, popular tourist destination in southern Thailand.",
              "pourquoi": "Comme pour Koh Kam, l'apposition garde son article en anglais : Krabi, a popular tourist destination.",
              "regle": "Apposition : <b>a / an + nom</b>.",
              "ex": "Bali, a popular destination, is crowded.",
              "exfr": "Bali, destination prisée, est bondée.",
              "lecon": {
                "n": 4,
                "ancre": "a-an",
                "titre": "A ou an"
              },
              "carte": {
                "fr": "Krabi, destination prisée",
                "en": "Krabi, a popular destination"
              }
            },
            {
              "re": [
                "appreciated"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "an appreciated destination",
              "juste": "a popular destination",
              "test": "Forty-two migrants, including 18 Rohingya and 24 Bangladeshis, were found on Saturday on Koh Kam, a small island off Krabi, an appreciated tourist destination in southern Thailand.",
              "pourquoi": "To appreciate, c'est être reconnaissant ou mesurer la valeur de quelque chose : an appreciated destination est un calque. Un lieu prisé est popular, sought-after.",
              "regle": "Prisé, apprécié (d'un lieu) : <b>popular</b>, <b>sought-after</b>.",
              "ex": "Krabi is popular with divers.",
              "exfr": "Krabi est prisée des plongeurs.",
              "carte": {
                "fr": "une destination prisée",
                "en": "a popular destination"
              }
            },
            {
              "re": [
                "of the thailand",
                "in the thailand",
                "the south of the thailand"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "the south of the Thailand",
              "juste": "the south of Thailand",
              "test": "Forty-two migrants, including 18 Rohingya and 24 Bangladeshis, were found on Saturday on Koh Kam, a small island off Krabi, a popular tourist destination in the south of the Thailand.",
              "pourquoi": "Pas d'article devant un nom de pays : the south of Thailand, ou southern Thailand.",
              "regle": "Nom de pays : <b>pas d'article</b>.",
              "ex": "Floods hit southern Thailand.",
              "exfr": "Des inondations ont frappé le sud de la Thaïlande.",
              "lecon": {
                "n": 4,
                "ancre": "zero-article",
                "titre": "L'article zéro"
              },
              "carte": {
                "fr": "le sud de la Thaïlande",
                "en": "southern Thailand"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "Puis 80 autres personnes – 57 Bangladais et 23 Birmans – ont été retrouvées sur la même île dimanche, a précisé Narong Onthong, commandant de l'unité locale de [[police des frontières]].",
      "cartes": [],
      "aides": [
        {
          "fr": "la police des frontières",
          "en": "the border police"
        }
      ],
      "proposition": "Then another 80 people (57 Bangladeshis and 23 Burmese) were found on the same island on Sunday, said Narong Onthong, commander of the local border police unit.",
      "autres": [
        "A further 80 people, 57 Bangladeshis and 23 Burmese, were then found on the same island on Sunday, said Narong Onthong, the commander of the local border patrol police unit."
      ],
      "tests": [
        "Then 80 more people, 57 Bangladeshi nationals and 23 people from Myanmar, were found on Sunday on the same island, Narong Onthong, head of the local border police unit, said.",
        "Then another 80 people (57 Bangladeshis and 23 Burmese) were discovered on the same island on Sunday, Narong Onthong, commander of the local border police unit, added."
      ],
      "morceaux": [
        {
          "fr": "Puis 80 autres personnes",
          "en": "Then another 80 people",
          "pts": 1,
          "pourquoi": "Puis : then. « 80 autres » se dit another 80 (another reste au singulier devant un nombre), 80 more ou a further 80. People est déjà un pluriel : 80 people.",
          "ok": [
            "(then )?(another 80|80 more|80 other|a further 80|an additional 80|80 additional|80 further) (people|persons|migrants|individuals)",
            "(then )?80 others"
          ],
          "fautes": [
            {
              "re": [
                "80 others (people|persons|migrants|individuals)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "80 others people",
              "juste": "80 other people",
              "test": "Then 80 others people (57 Bangladeshis and 23 Burmese) were found on the same island on Sunday, said Narong Onthong, commander of the local border police unit.",
              "pourquoi": "Devant un nom, other est un adjectif : il reste invariable (other people). Others, avec un s, est un pronom qui s'emploie seul (80 others).",
              "regle": "<b>Other</b> + nom (invariable) ; <b>others</b> employé seul.",
              "ex": "Other countries refused to help.",
              "exfr": "D'autres pays ont refusé d'aider.",
              "carte": {
                "fr": "80 autres personnes",
                "en": "80 other people, another 80 people"
              }
            },
            {
              "re": [
                "peoples"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "80 peoples",
              "juste": "80 people",
              "test": "Then another 80 peoples (57 Bangladeshis and 23 Burmese) were found on the same island on Sunday, said Narong Onthong, commander of the local border police unit.",
              "pourquoi": "People est déjà le pluriel de person : 80 people. Peoples veut dire « des peuples » (the peoples of Asia).",
              "regle": "Des personnes : <b>people</b> (déjà pluriel). Peoples : des peuples.",
              "ex": "Thousands of people fled.",
              "exfr": "Des milliers de personnes ont fui.",
              "lecon": {
                "n": 7,
                "ancre": "cas-particuliers",
                "titre": "Police, people : des noms pluriels"
              },
              "carte": {
                "fr": "des personnes",
                "en": "people"
              }
            }
          ]
        },
        {
          "fr": "– 57 Bangladais et 23 Birmans –",
          "en": "(57 Bangladeshis and 23 Burmese)",
          "pts": 0.75,
          "pourquoi": "Bangladais : Bangladeshis. Birman se dit Burmese, invariable comme Chinese ou Japanese : 23 Burmese, sans s. Les tirets peuvent devenir des parenthèses ou des virgules.",
          "ok": [
            "57 (bangladeshis|bangladeshi|bangladeshi (nationals|people|citizens|migrants)|people from bangladesh|from bangladesh) and 23 (burmese|burmese (nationals|people|citizens|migrants)|people from (myanmar|burma)|from (myanmar|burma)|myanmar (nationals|citizens|people|migrants))"
          ],
          "fautes": [
            {
              "re": [
                "burmeses",
                "birmans",
                "birmese",
                "birmeses",
                "birmanese",
                "burmanese",
                "burmesians",
                "birmanians",
                "burmans"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "23 Birmans",
              "juste": "23 Burmese",
              "test": "Then another 80 people (57 Bangladeshis and 23 Birmans) were found on the same island on Sunday, said Narong Onthong, commander of the local border police unit.",
              "pourquoi": "L'adjectif et le nom de la Birmanie sont Burmese, invariables comme tous les mots en -ese : a Burmese, 23 Burmese (on peut aussi dire people from Myanmar). Birmans est un calque du français.",
              "regle": "Birman : <b>Burmese</b>, invariable (23 Burmese).",
              "ex": "Many Burmese crossed the border.",
              "exfr": "Beaucoup de Birmans ont franchi la frontière.",
              "carte": {
                "fr": "des Birmans",
                "en": "Burmese (invariable)"
              }
            },
            {
              "re": [
                "bangladeshians",
                "bangladeshese",
                "bangladais",
                "bangladeshs",
                "bangladeshies"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "57 Bangladeshians",
              "juste": "57 Bangladeshis",
              "test": "Then another 80 people (57 Bangladeshians and 23 Burmese) were found on the same island on Sunday, said Narong Onthong, commander of the local border police unit.",
              "pourquoi": "L'habitant du Bangladesh est a Bangladeshi, au pluriel Bangladeshis.",
              "regle": "Bangladais : <b>Bangladeshis</b>.",
              "ex": "The Bangladeshis were taken to Krabi.",
              "exfr": "Les Bangladais ont été conduits à Krabi.",
              "carte": {
                "fr": "des Bangladais",
                "en": "Bangladeshis"
              }
            }
          ]
        },
        {
          "fr": "ont été retrouvées sur la même île dimanche,",
          "en": "were found on the same island on Sunday",
          "pts": 1,
          "pourquoi": "Passif au prétérit, puisque le moment est daté : were found. La même île : the same island, toujours avec the. Puis on Sunday.",
          "ok": [
            "(were|had been) (then )?(found|discovered|located|rescued|picked up|intercepted) (on the same island (on )?sunday|(on )?sunday on the same island)",
            "on sunday ([^ ]+ ){1,12}(were|had been) (found|discovered|located|rescued|picked up|intercepted) on the same island"
          ],
          "fautes": [
            {
              "re": [
                "(have|has) been (found|discovered|located|rescued|picked up) (on the same island|(on )?sunday)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "have been found on Sunday",
              "juste": "were found on Sunday",
              "test": "Then another 80 people (57 Bangladeshis and 23 Burmese) have been found on the same island on Sunday, said Narong Onthong, commander of the local border police unit.",
              "pourquoi": "Dimanche est un moment passé précis : prétérit obligatoire, were found, pas le present perfect.",
              "regle": "Passif daté : <b>were + participe passé</b>.",
              "ex": "They were arrested on Sunday.",
              "exfr": "Ils ont été arrêtés dimanche.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present perfect ou prétérit"
              },
              "carte": {
                "fr": "ont été retrouvées dimanche",
                "en": "were found on Sunday"
              }
            },
            {
              "re": [
                "(on|in|at) same island",
                "the sames island"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "on same island",
              "juste": "on the same island",
              "test": "Then another 80 people (57 Bangladeshis and 23 Burmese) were found on same island on Sunday, said Narong Onthong, commander of the local border police unit.",
              "pourquoi": "Same s'emploie toujours avec the : the same island, the same day.",
              "regle": "Le même : <b>the same</b> + nom.",
              "ex": "It happened on the same day.",
              "exfr": "C'est arrivé le même jour.",
              "lecon": {
                "n": 4,
                "ancre": "the",
                "titre": "L'article défini the"
              },
              "carte": {
                "fr": "la même île",
                "en": "the same island"
              }
            },
            {
              "re": [
                "in the same island"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "in the same island",
              "juste": "on the same island",
              "test": "Then another 80 people (57 Bangladeshis and 23 Burmese) were found in the same island on Sunday, said Narong Onthong, commander of the local border police unit.",
              "pourquoi": "Sur une île : on, comme sur une surface. In the same island ferait penser à l'intérieur de l'île.",
              "regle": "Sur une île : <b>on an island</b>.",
              "ex": "They were left on the island.",
              "exfr": "Ils ont été abandonnés sur l'île.",
              "lecon": {
                "n": 9,
                "ancre": "lieu-detail",
                "titre": "In, on, at : la position dans l'espace"
              },
              "carte": {
                "fr": "sur la même île",
                "en": "on the same island"
              }
            }
          ]
        },
        {
          "fr": "a précisé Narong Onthong, commandant de l'unité locale de police des frontières.",
          "en": "said Narong Onthong, commander of the local border police unit",
          "pts": 1.25,
          "pourquoi": "Préciser, dans une citation : said, added, explained (to precise n'existe pas). Commandant : commander. L'unité locale de police des frontières : the local border police unit, les noms s'empilant devant unit.",
          "ok": [
            "(said|explained|specified|added|stated|clarified|noted|detailed|indicated|confirmed|told reporters|told afp) narong onthong (the )?(commander|head|chief|commanding officer|leader) of (the )?local (border (police|patrol)( police)? unit|unit of the border (police|patrol))",
            "narong onthong (said|explained|specified|added|stated|clarified|noted|detailed|indicated|confirmed|told reporters|told afp) (the )?(commander|head|chief|commanding officer|leader) of (the )?local (border (police|patrol)( police)? unit|unit of the border (police|patrol))",
            "narong onthong (the )?(commander|head|chief|commanding officer|leader) of (the )?local (border (police|patrol)( police)? unit|unit of the border (police|patrol)) (said|explained|specified|added|stated|clarified|noted|detailed|indicated|confirmed|told reporters|told afp)",
            "(said|according to) (the )?(commander|head|chief) of the local border (police|patrol) unit narong onthong",
            "(said|according to) local border (police|patrol) (unit )?(commander|chief|head) narong onthong"
          ],
          "fautes": [
            {
              "re": [
                "precised",
                "precise",
                "precises",
                "precising"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "precised Narong Onthong",
              "juste": "said Narong Onthong",
              "test": "Then another 80 people (57 Bangladeshis and 23 Burmese) were found on the same island on Sunday, precised Narong Onthong, commander of the local border police unit.",
              "pourquoi": "Précis existe (precise), mais pas le verbe to precise. Pour rapporter une précision, l'anglais emploie said, added, explained, ou to specify.",
              "regle": "Préciser (dans une citation) : <b>said</b>, <b>added</b>, <b>explained</b>.",
              "ex": "\"We found 80 more,\" he added.",
              "exfr": "« Nous en avons trouvé 80 de plus », a-t-il précisé.",
              "carte": {
                "fr": "a précisé",
                "en": "said, added"
              }
            },
            {
              "re": [
                "police of (the )?(borders?|frontiers?)",
                "frontiers? police",
                "borders police"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "the police of the borders",
              "juste": "the border police",
              "test": "Then another 80 people (57 Bangladeshis and 23 Burmese) were found on the same island on Sunday, said Narong Onthong, commander of the local unit of police of the borders.",
              "pourquoi": "L'anglais n'emploie pas of entre deux noms qui forment une notion : le nom qui précise se place devant, au singulier. La police des frontières : the border police.",
              "regle": "Nom + nom : <b>the border police</b>, sans of.",
              "ex": "Border police patrol the coast.",
              "exfr": "La police des frontières patrouille sur la côte.",
              "carte": {
                "fr": "la police des frontières",
                "en": "the border police"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "Cela intervient après la découverte, vendredi sur une autre île, d'un campement abandonné entouré de [[barbelés]], où des dizaines de personnes auraient été [[retenues contre rançon]] par des trafiquants.",
      "cartes": [],
      "aides": [
        {
          "fr": "des barbelés",
          "en": "barbed wire"
        },
        {
          "fr": "retenir qqn contre rançon",
          "en": "to hold sb for ransom"
        }
      ],
      "proposition": "This comes after the discovery on Friday, on another island, of an abandoned camp surrounded by barbed wire, where dozens of people were reportedly held for ransom by traffickers.",
      "autres": [
        "It comes after the discovery on another island on Friday of an abandoned camp surrounded by barbed wire, where dozens of people are believed to have been held for ransom by traffickers."
      ],
      "tests": [
        "This follows the discovery on Friday, on another island, of an abandoned camp enclosed by barbed wire, where dozens of people were allegedly kept for ransom by human traffickers.",
        "This comes after police found on Friday on another island an abandoned encampment surrounded with barbed wire, where traffickers are said to have held dozens of people for ransom."
      ],
      "morceaux": [
        {
          "fr": "Cela intervient après la découverte, vendredi sur une autre île,",
          "en": "This comes after the discovery on Friday, on another island,",
          "pts": 1,
          "pourquoi": "« Cela intervient après » : this comes after (ou this follows), tournure de presse. La découverte : the discovery. Sur une autre île : on another island, another s'écrivant en un seul mot.",
          "ok": [
            "(this|it|that|the news|this discovery) (comes|came|follows|followed) (after |in the wake of |on the heels of )?the (discovery|finding) ((on )?friday (on|of) another island|on another island (on )?friday)",
            "(this|it) (comes|came) (after|in the wake of) (police|authorities|officers|the police|the authorities) (discovered|found|uncovered) ((on )?friday (on|of) another island|on another island (on )?friday)"
          ],
          "fautes": [
            {
              "re": [
                "(this|it|that) (intervenes|intervened|intervene)"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "this intervenes after",
              "juste": "this comes after",
              "test": "This intervenes after the discovery on Friday, on another island, of an abandoned camp surrounded by barbed wire, where dozens of people were reportedly held for ransom by traffickers.",
              "pourquoi": "To intervene veut dire « s'interposer, agir pour changer le cours des choses » (the army intervened). Pour dire qu'un fait survient après un autre, la presse anglaise dit this comes after, ou this follows.",
              "regle": "Cela intervient après : <b>this comes after</b>, <b>this follows</b>.",
              "ex": "The arrest comes after a long investigation.",
              "exfr": "L'arrestation intervient après une longue enquête.",
              "carte": {
                "fr": "cela intervient après",
                "en": "this comes after"
              }
            },
            {
              "re": [
                "an other island",
                "anothers? islands",
                "an another"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "an other island",
              "juste": "another island",
              "test": "This comes after the discovery on Friday, on an other island, of an abandoned camp surrounded by barbed wire, where dozens of people were reportedly held for ransom by traffickers.",
              "pourquoi": "Another s'écrit en un seul mot : il réunit an et other. On ne le met pas au pluriel (another island, other islands).",
              "regle": "Une autre : <b>another</b> (un seul mot) + singulier.",
              "ex": "They moved to another camp.",
              "exfr": "Ils ont été déplacés vers un autre camp.",
              "carte": {
                "fr": "une autre île",
                "en": "another island"
              }
            }
          ]
        },
        {
          "fr": "d'un campement abandonné entouré de barbelés,",
          "en": "of an abandoned camp surrounded by barbed wire",
          "pts": 1,
          "pourquoi": "Un campement : a camp. Abandonné se place devant le nom : an abandoned camp. Entouré de : surrounded by (ou with). Les barbelés : barbed wire, un indénombrable.",
          "ok": [
            "(of )?(an|a) (abandoned (camp|encampment|campsite|compound|makeshift camp|settlement)|(camp|encampment|campsite|compound|makeshift camp|settlement) (that had been |which had been |that was |which was |left )?abandoned) (surrounded|enclosed|encircled|fenced in|ringed|fenced off|fenced|protected) (by|with) barbed wire( fences?| fencing)?"
          ],
          "fautes": [
            {
              "re": [
                "(surrounded|enclosed|encircled) of"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "surrounded of barbed wire",
              "juste": "surrounded by barbed wire",
              "test": "This comes after the discovery on Friday, on another island, of an abandoned camp surrounded of barbed wire, where dozens of people were reportedly held for ransom by traffickers.",
              "pourquoi": "Entouré de se dit surrounded by (ou with). Of calque le « de » français et n'a pas ce sens après surrounded.",
              "regle": "Entouré de : <b>surrounded by / with</b>.",
              "ex": "The village is surrounded by forest.",
              "exfr": "Le village est entouré de forêt.",
              "carte": {
                "fr": "entouré de",
                "en": "surrounded by"
              }
            },
            {
              "re": [
                "barbeles",
                "barbele",
                "barbed threads?",
                "thorny wires?",
                "spiked wires?",
                "spiky wires?",
                "barbwires"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "barbed threads",
              "juste": "barbed wire",
              "test": "This comes after the discovery on Friday, on another island, of an abandoned camp surrounded by barbed threads, where dozens of people were reportedly held for ransom by traffickers.",
              "pourquoi": "Les barbelés : barbed wire (fil à pointes), un nom indénombrable qui reste au singulier.",
              "regle": "Des barbelés : <b>barbed wire</b>.",
              "ex": "The camp was fenced with barbed wire.",
              "exfr": "Le camp était clôturé de barbelés.",
              "carte": {
                "fr": "des barbelés",
                "en": "barbed wire"
              }
            },
            {
              "re": [
                "campment",
                "campement",
                "campments"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "an abandoned campment",
              "juste": "an abandoned camp",
              "test": "This comes after the discovery on Friday, on another island, of an abandoned campment surrounded by barbed wire, where dozens of people were reportedly held for ransom by traffickers.",
              "pourquoi": "Campement se dit a camp (ou an encampment). Campment n'existe pas.",
              "regle": "Un campement : <b>a camp</b>.",
              "ex": "Soldiers found an empty camp.",
              "exfr": "Des soldats ont trouvé un campement vide.",
              "carte": {
                "fr": "un campement",
                "en": "a camp"
              }
            }
          ]
        },
        {
          "fr": "où des dizaines de personnes auraient été retenues contre rançon",
          "en": "where dozens of people were reportedly held for ransom",
          "pts": 1.5,
          "pourquoi": "Le conditionnel de prudence (« auraient été ») ne se traduit pas par would : on garde le temps réel (were held) et on ajoute reportedly, allegedly, ou be said / believed to have been. Des dizaines de : dozens of. Retenir contre rançon : to hold for ransom.",
          "ok": [
            "(where|in which) (dozens|scores|tens) of (people|persons|migrants|individuals) (are|were) (believed|thought|said|suspected|alleged|reported|presumed|understood) to have been (held|kept|detained|imprisoned|held captive|kept captive|confined|held hostage|locked up) for (a )?ransom",
            "(where|in which) (dozens|scores|tens) of (people|persons|migrants|individuals) (were|had been) (reportedly|allegedly|apparently|presumably|supposedly) (held|kept|detained|imprisoned|held captive|kept captive|confined|held hostage|locked up) for (a )?ransom",
            "(where|in which) (dozens|scores|tens) of (people|persons|migrants|individuals) (had )?(reportedly|allegedly|apparently|presumably|supposedly) (been |were )?(held|kept|detained|imprisoned|held captive|kept captive|confined|held hostage|locked up) for (a )?ransom",
            "(where|in which) (dozens|scores|tens) of (people|persons|migrants|individuals) (may|might) have been (held|kept|detained|imprisoned|held captive|kept captive|confined|held hostage|locked up) for (a )?ransom",
            "(where|in which) (human )?(traffickers|smugglers) (reportedly|allegedly|apparently|are (believed|thought|said) to have|may have) (held|kept|detained) (dozens|scores|tens) of (people|persons|migrants|individuals) for (a )?ransom"
          ],
          "fautes": [
            {
              "re": [
                "(would|could) have been (held|kept|detained|retained|imprisoned|confined|held captive|held hostage|locked up)"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "would have been held",
              "juste": "were reportedly held",
              "test": "This comes after the discovery on Friday, on another island, of an abandoned camp surrounded by barbed wire, where dozens of people would have been held for ransom by traffickers.",
              "pourquoi": "En anglais, would have been held veut dire « auraient été retenues (si…) » : une hypothèse, pas une information non confirmée. Pour le conditionnel de presse, on garde le temps réel et on ajoute reportedly, allegedly, ou are believed to have been.",
              "regle": "Conditionnel de presse : <b>reportedly / allegedly + temps réel</b>, ou <b>be said to have been</b>.",
              "ex": "The suspect reportedly fled to Malaysia.",
              "exfr": "Le suspect aurait fui en Malaisie.",
              "lecon": {
                "n": 25,
                "ancre": "cas-particuliers",
                "titre": "Be said to, reportedly : le conditionnel de presse"
              },
              "carte": {
                "fr": "auraient été retenues",
                "en": "were reportedly held"
              }
            },
            {
              "re": [
                "(where|in which) (dozens|scores|tens) of (people|persons|migrants|individuals) (were|had been) (held|kept|detained|imprisoned|held captive|kept captive|confined|held hostage|locked up)"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "where dozens of people were held",
              "juste": "where dozens of people were reportedly held",
              "test": "This comes after the discovery on Friday, on another island, of an abandoned camp surrounded by barbed wire, where dozens of people were held for ransom by traffickers.",
              "pourquoi": "« Auraient été retenues » signale un fait que la police n'a pas confirmé. Sans reportedly ou allegedly, were held l'affirme comme certain.",
              "regle": "Fait non confirmé : ajouter <b>reportedly</b>, <b>allegedly</b>.",
              "ex": "He allegedly paid a bribe.",
              "exfr": "Il aurait versé un pot-de-vin.",
              "carte": {
                "fr": "auraient été (fait non confirmé)",
                "en": "reportedly, allegedly"
              }
            },
            {
              "re": [
                "against (a )?ransom",
                "in exchange (of|for) (a )?ransom",
                "counter ransom"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "held against ransom",
              "juste": "held for ransom",
              "test": "This comes after the discovery on Friday, on another island, of an abandoned camp surrounded by barbed wire, where dozens of people were reportedly held against ransom by traffickers.",
              "pourquoi": "Retenir contre rançon se dit to hold for ransom : for marque ce qu'on attend en échange. Against veut dire « contre » au sens d'opposition.",
              "regle": "Contre rançon : <b>for ransom</b>.",
              "ex": "The gang held tourists for ransom.",
              "exfr": "Le gang retenait des touristes contre rançon.",
              "carte": {
                "fr": "retenir contre rançon",
                "en": "to hold for ransom"
              }
            },
            {
              "re": [
                "retained"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "were reportedly retained",
              "juste": "were reportedly held",
              "test": "This comes after the discovery on Friday, on another island, of an abandoned camp surrounded by barbed wire, where dozens of people were reportedly retained for ransom by traffickers.",
              "pourquoi": "To retain veut dire « conserver, garder » (to retain a title, to retain staff). Retenir des personnes prisonnières se dit to hold, to keep, to detain.",
              "regle": "Retenir qqn (prisonnier) : <b>to hold</b>, <b>to detain</b>.",
              "ex": "Hostages were held for weeks.",
              "exfr": "Les otages ont été retenus pendant des semaines.",
              "carte": {
                "fr": "retenir qqn",
                "en": "to hold sb"
              }
            }
          ]
        },
        {
          "fr": "par des trafiquants.",
          "en": "by traffickers",
          "pts": 0.5,
          "pourquoi": "Le complément d'agent du passif est introduit par by. Des trafiquants (de personnes) : traffickers, sans article puisqu'il s'agit de trafiquants en général.",
          "ok": [
            "by (human |people |migrant )?(traffickers|smugglers|trafficking gangs|trafficking networks|people smugglers)",
            "(where|in which) (human )?(traffickers|smugglers) (reportedly|allegedly|apparently|are (believed|thought|said) to have|may have)"
          ],
          "fautes": [
            {
              "re": [
                "by (the |some )?(traficants|trafficants|traffiquants|trafiquants|trafikers|traffikers|traficants|trafickers)"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "by trafiquants",
              "juste": "by traffickers",
              "test": "This comes after the discovery on Friday, on another island, of an abandoned camp surrounded by barbed wire, where dozens of people were reportedly held for ransom by trafiquants.",
              "pourquoi": "Le trafiquant se dit a trafficker, avec deux f et ck (to traffic : faire du trafic). La traite d'êtres humains : human trafficking.",
              "regle": "Un trafiquant : <b>a trafficker</b>.",
              "ex": "Police arrested three traffickers.",
              "exfr": "La police a arrêté trois trafiquants.",
              "carte": {
                "fr": "un trafiquant",
                "en": "a trafficker"
              }
            },
            {
              "re": [
                "of (the |some )?(traffickers|smugglers)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "held for ransom of traffickers",
              "juste": "held for ransom by traffickers",
              "test": "This comes after the discovery on Friday, on another island, of an abandoned camp surrounded by barbed wire, where dozens of people were reportedly held for ransom of traffickers.",
              "pourquoi": "Au passif, celui qui fait l'action est introduit par by, jamais par of.",
              "regle": "Complément d'agent : <b>by</b> + nom.",
              "ex": "The boat was seized by the navy.",
              "exfr": "Le bateau a été saisi par la marine.",
              "lecon": {
                "n": 25,
                "ancre": "agent-by",
                "titre": "Le complément d'agent : by"
              },
              "carte": {
                "fr": "par des trafiquants",
                "en": "by traffickers"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "Aucun trafiquant [[présumé]] n'a été trouvé ((pour l'heure)), a ajouté la police.",
      "cartes": [
        {
          "id": "e64bd1705c",
          "fr": "pour l'instant",
          "en": "for now",
          "re": "(for now|for the time being|for the moment)"
        }
      ],
      "aides": [
        {
          "fr": "présumé, soupçonné",
          "en": "suspected, alleged"
        }
      ],
      "proposition": "For now, no suspected traffickers have been found, police added.",
      "autres": [
        "No suspected trafficker has been found so far, the police added."
      ],
      "tests": [
        "No alleged traffickers have yet been identified, police added.",
        "For the time being, police have not found any suspected traffickers, the police added."
      ],
      "morceaux": [
        {
          "fr": "Aucun trafiquant présumé n'a été trouvé",
          "en": "no suspected traffickers have been found",
          "pts": 2,
          "pourquoi": "En tête de phrase, « aucun » se dit no + nom, avec un verbe affirmatif (no traffickers have been found). Présumé : suspected (ou alleged). Le fait n'est pas daté et dure jusqu'à maintenant : present perfect, have been found.",
          "ok": [
            "no (suspected|alleged|presumed) (human )?(traffickers?|smugglers?) (has|have) (yet |so far |as yet |to date |thus far )?been (found|identified|located|arrested|caught|detained|apprehended|tracked down)",
            "not a single (suspected|alleged|presumed) (human )?(traffickers?|smugglers?) has (yet )?been (found|identified|located|arrested|caught|detained|apprehended|tracked down)",
            "(police|the police|authorities|the authorities|officers) (have|had) (not|yet to) (yet )?(found|identified|located|arrested|caught|tracked down) any (suspected|alleged|presumed) (human )?(traffickers?|smugglers?)"
          ],
          "fautes": [
            {
              "re": [
                "any ((suspected|alleged|presumed) )?(human )?(traffickers?|smugglers?) (has|have|was|were) (not|yet to)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "any suspected trafficker has not been found",
              "juste": "no suspected trafficker has been found",
              "test": "For now, any suspected traffickers have not been found, police added.",
              "pourquoi": "Any ne porte jamais la négation en début de phrase. Quand « aucun » est sujet, l'anglais dit no + nom, avec un verbe à l'affirmatif : no traffickers have been found.",
              "regle": "Aucun (sujet) : <b>no + nom + verbe affirmatif</b>.",
              "ex": "No survivors were found.",
              "exfr": "Aucun survivant n'a été retrouvé.",
              "lecon": {
                "n": 6,
                "ancre": "some-any",
                "titre": "No + nom = not … any"
              },
              "carte": {
                "fr": "aucun trafiquant n'a été trouvé",
                "en": "no traffickers have been found"
              }
            },
            {
              "re": [
                "no ((suspected|alleged|presumed) )?(human )?(traffickers?|smugglers?) (has|have|was|were) not"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "no traffickers have not been found",
              "juste": "no traffickers have been found",
              "test": "For now, no suspected traffickers have not been found, police added.",
              "pourquoi": "No porte déjà la négation : ajouter not fait une double négation, fautive en anglais (et qui inverse le sens).",
              "regle": "<b>Une seule négation</b> : no + verbe affirmatif.",
              "ex": "No arrests have been made.",
              "exfr": "Aucune arrestation n'a été effectuée.",
              "lecon": {
                "n": 6,
                "ancre": "some-any",
                "titre": "No + nom = not … any"
              },
              "carte": {
                "fr": "aucun… n'a été",
                "en": "no… has been (sans not)"
              }
            },
            {
              "re": [
                "supposed (human )?(traffickers?|smugglers?)",
                "presumably (human )?(traffickers?|smugglers?)"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "no supposed traffickers",
              "juste": "no suspected traffickers",
              "test": "For now, no supposed traffickers have been found, police added.",
              "pourquoi": "Supposed veut dire « censé, prétendu » (the supposed expert : le prétendu expert). Pour un suspect que la police recherche, on dit suspected ou alleged.",
              "regle": "Présumé (soupçonné) : <b>suspected</b>, <b>alleged</b>.",
              "ex": "The suspected smuggler was arrested.",
              "exfr": "Le passeur présumé a été arrêté.",
              "carte": {
                "fr": "un trafiquant présumé",
                "en": "a suspected trafficker"
              }
            },
            {
              "re": [
                "(has|have) been founded"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "have been founded",
              "juste": "have been found",
              "test": "For now, no suspected traffickers have been founded, police added.",
              "pourquoi": "Found est le participe passé de to find (find, found, found). Founded vient de to found, « fonder » (a company founded in 1990).",
              "regle": "To find, found, <b>found</b> ; to found (fonder), founded.",
              "ex": "Nothing has been found yet.",
              "exfr": "Rien n'a encore été trouvé.",
              "carte": {
                "fr": "trouvé",
                "en": "found (pas founded)"
              }
            }
          ]
        },
        {
          "fr": "pour l'heure,",
          "en": "For now",
          "pts": 1,
          "pourquoi": "Pour l'heure, pour l'instant : for now, for the time being, ou so far (jusqu'ici), qui va bien avec le present perfect.",
          "ok": [
            "(for now|for the time being|for the moment|so far|as yet|yet|to date|up to now|until now|thus far|at the moment|at this stage|at present|at this point)"
          ],
          "fautes": [
            {
              "re": [
                "for the hour",
                "at the hour",
                "for this hour",
                "for the instant",
                "for the instant being"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "for the hour",
              "juste": "for now",
              "test": "For the hour, no suspected traffickers have been found, police added.",
              "pourquoi": "« Pour l'heure » ne se traduit pas mot à mot : for the hour voudrait dire « pour la durée d'une heure ». L'anglais dit for now, for the time being ou so far.",
              "regle": "Pour l'heure : <b>for now</b>, <b>so far</b>.",
              "ex": "For now, the camp remains closed.",
              "exfr": "Pour l'heure, le camp reste fermé.",
              "carte": {
                "fr": "pour l'heure",
                "en": "for now"
              }
            }
          ]
        },
        {
          "fr": "a ajouté la police.",
          "en": "police added",
          "pts": 1,
          "pourquoi": "Ajouter : to add, au prétérit (added). Police est toujours un pluriel en anglais : the police have, the police are.",
          "ok": [
            "(the )?police (added|said|also said|further said|went on to say|also stated|stated|noted)",
            "(added|said) (the )?police",
            "according to (the )?police"
          ],
          "fautes": [
            {
              "re": [
                "police (has|was|is)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "the police has added",
              "juste": "the police added",
              "test": "For now, no suspected traffickers have been found, the police has added.",
              "pourquoi": "Police est un nom pluriel en anglais, comme people : the police are, the police have. Jamais the police is ou has.",
              "regle": "<b>Police</b> = pluriel (the police are).",
              "ex": "The police are questioning the boat's captain.",
              "exfr": "La police interroge le capitaine du bateau.",
              "lecon": {
                "n": 7,
                "ancre": "cas-particuliers",
                "titre": "Police, people : des noms pluriels"
              },
              "carte": {
                "fr": "la police (accord)",
                "en": "the police are / have"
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
    "src": "flashcards/themes/images/2026-12-21-ile-thailande.webp",
    "alt": "Un sentier dans la jungle, bordé de barrières de bambou et d'un filet noir tendu entre des piquets",
    "legende": "Un sentier bordé de barrières de bambou, sur l'une des îles fouillées par la police des frontières thaïlandaise.",
    "credit": "Border Patrol Police Unit 426 / AFP, via franceinfo"
  }
};
