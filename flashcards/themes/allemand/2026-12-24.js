/* Thème du jour d'allemand, 24 décembre 2026 (voir CLAUDE.md, « Thème du jour »). Premier thème d'allemand.
   Phrases du propriétaire, tirées du Monde, « L'UE et Israël s'accordent sur une feuille de route pour relancer leur
   coopération », 23 décembre 2026 :
   https://www.lemonde.fr/guerre-au-proche-orient/article/2026/12/23/l-ue-et-israel-s-accordent-sur-une-feuille-de-route-pour-relancer-leur-cooperation_6824901_6325529.html
   ((…)) = mot d'une carte du paquet d'allemand (cartes) ; [[…]] = mot nouveau (aides, dans l'ordre).
   Motifs `ok` et `re` : expressions régulières en minuscules, écrites avec ä ö ü ß (le correcteur les ramène à
   ae oe ue ss, comme la traduction de l'élève), nombres en chiffres (flashcards/theme-correcteur.js). Chaque phrase
   porte "langue": "allemand" (ponctuation et majuscules des noms propres à l'allemand). */
window.ECG_THEMES_DONNEES = window.ECG_THEMES_DONNEES || {};
window.ECG_THEMES_DONNEES["allemand/2026-12-24"] = {
  "langue": "allemand",
  "date": "2026-12-24",
  "titre": "L'UE et Israël s'accordent sur une feuille de route",
  "source": {
    "media": "Le Monde",
    "titre": "L'UE et Israël s'accordent sur une feuille de route pour relancer leur coopération",
    "date": "23 décembre 2026",
    "url": "https://www.lemonde.fr/guerre-au-proche-orient/article/2026/12/23/l-ue-et-israel-s-accordent-sur-une-feuille-de-route-pour-relancer-leur-cooperation_6824901_6325529.html"
  },
  "phrases": [
    {
      "fr": "Après [[l'arrivée au pouvoir]] de Gadi Eisenkot, Mme Kallas s'est rendue, au cours de la semaine dernière, en Israël.",
      "cartes": [],
      "aides": [
        {
          "fr": "l'arrivée au pouvoir",
          "en": "der Machtantritt (ou die Machtübernahme)"
        }
      ],
      "proposition": "Nach dem Machtantritt von Gadi Eisenkot reiste Frau Kallas im Laufe der vergangenen Woche nach Israel.",
      "autres": [
        "Nachdem Gadi Eisenkot an die Macht gekommen war, reiste Frau Kallas vergangene Woche nach Israel."
      ],
      "tests": [
        "Nach der Machtübernahme durch Gadi Eisenkot ist Frau Kallas in der vergangenen Woche nach Israel gereist.",
        "Frau Kallas reiste letzte Woche nach Israel, nachdem Gadi Eisenkot die Macht übernommen hatte.",
        "Nach Gadi Eisenkots Amtsantritt besuchte Kallas im Laufe der letzten Woche Israel.",
        "Nach dem Regierungsantritt von Gadi Eisenkot begab sich Frau Kallas in der vergangenen Woche nach Israel.",
        "Nachdem Gadi Eisenkot die Macht übernommen hatte, ist Frau Kallas im Verlauf der vorigen Woche nach Israel gefahren.",
        "Frau Kallas hat sich nach dem Machtantritt von Gadi Eisenkot im Laufe der vergangenen Woche nach Israel begeben."
      ],
      "morceaux": [
        {
          "fr": "Après l'arrivée au pouvoir de Gadi Eisenkot",
          "en": "Nach dem Machtantritt von Gadi Eisenkot",
          "pts": 1.25,
          "pourquoi": "« L'arrivée au pouvoir » se dit d'un seul mot composé : der Machtantritt (ou die Machtübernahme). Nach est une préposition (+ datif : nach dem Machtantritt) ; nachdem est une conjonction, suivie d'une subordonnée au plus-que-parfait (nachdem Eisenkot an die Macht gekommen war).",
          "ok": [
            "nach (dem (macht|amts|regierungs)antritt|der machtübernahme|der regierungsübernahme) (von|durch) gadi eisenkot",
            "nach (gadi )?eisenkots (macht|amts|regierungs)antritt",
            "nach (gadi )?eisenkots (macht|regierungs)übernahme",
            "nachdem gadi eisenkot (an die macht gekommen war|die macht übernommen hatte|sein amt angetreten hatte|an die macht gelangt war|die regierung übernommen hatte)"
          ],
          "fautes": [
            {
              "re": [
                "ankunft (an der|an die|zur|in der) macht",
                "ankunft an der macht"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "die Ankunft an der Macht",
              "juste": "der Machtantritt",
              "test": "Nach der Ankunft an der Macht von Gadi Eisenkot reiste Frau Kallas im Laufe der vergangenen Woche nach Israel.",
              "pourquoi": "Die Ankunft désigne l'arrivée physique (d'un train, d'un voyageur). « L'arrivée au pouvoir » est une image française : l'allemand dit qu'on prend ses fonctions (der Machtantritt) ou qu'on reprend le pouvoir (die Machtübernahme). Un Allemand comprendrait que M. Eisenkot est arrivé quelque part.",
              "regle": "L'arrivée au pouvoir : <b>der Machtantritt</b>, <b>die Machtübernahme</b>.",
              "ex": "Nach seinem Machtantritt bildete er eine Regierung.",
              "exfr": "Après son arrivée au pouvoir, il a formé un gouvernement.",
              "carte": {
                "fr": "l'arrivée au pouvoir",
                "en": "der Machtantritt"
              }
            },
            {
              "re": [
                "nachdem (dem|der|den|seinem|seiner)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "nachdem dem Machtantritt",
              "juste": "nach dem Machtantritt",
              "test": "Nachdem dem Machtantritt von Gadi Eisenkot reiste Frau Kallas im Laufe der vergangenen Woche nach Israel.",
              "pourquoi": "Nachdem est une conjonction de subordination : elle introduit une proposition avec un sujet et un verbe à la fin. Devant un nom, il faut la préposition nach (+ datif).",
              "regle": "<b>nach</b> + nom au datif ; <b>nachdem</b> + subordonnée (verbe à la fin).",
              "ex": "Nach dem Treffen reiste sie ab. Nachdem sie ihn getroffen hatte, reiste sie ab.",
              "exfr": "Après la rencontre, elle est repartie. Après l'avoir rencontré, elle est repartie.",
              "lecon": {
                "n": 18,
                "ancre": "s5",
                "titre": "Les mots qui annoncent l'antériorité"
              },
              "carte": {
                "fr": "après (+ nom / + verbe)",
                "en": "nach + Dativ / nachdem + Nebensatz"
              }
            },
            {
              "re": [
                "nachdem (gadi )?eisenkot (kam|übernahm|trat|war|ist|hat|hatte|gelangte)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "nachdem Eisenkot kam an die Macht",
              "juste": "nachdem Eisenkot an die Macht gekommen war",
              "test": "Nachdem Gadi Eisenkot kam an die Macht, reiste Frau Kallas im Laufe der vergangenen Woche nach Israel.",
              "pourquoi": "Nachdem ouvre une subordonnée : le verbe conjugué part à la fin. Et comme l'arrivée au pouvoir précède le voyage, on emploie le plus-que-parfait : nachdem Eisenkot an die Macht gekommen war.",
              "regle": "<b>nachdem</b> + plus-que-parfait, <b>verbe conjugué à la fin</b>.",
              "ex": "Nachdem er gegessen hatte, ging er spazieren.",
              "exfr": "Après avoir mangé, il est allé se promener.",
              "lecon": {
                "n": 18,
                "ancre": "s3",
                "titre": "Deux actions dans le passé"
              },
              "carte": {
                "fr": "après qu'il fut arrivé au pouvoir",
                "en": "nachdem er an die Macht gekommen war"
              }
            },
            {
              "re": [
                "machtergreifung"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "die Machtergreifung",
              "juste": "der Machtantritt",
              "test": "Nach der Machtergreifung von Gadi Eisenkot reiste Frau Kallas im Laufe der vergangenen Woche nach Israel.",
              "pourquoi": "Die Machtergreifung (« la prise du pouvoir ») désigne en allemand l'arrivée des nazis au pouvoir en 1933 et suggère un coup de force. Pour un chef de gouvernement arrivé par les urnes, on dit der Machtantritt ou die Machtübernahme.",
              "regle": "Arrivée au pouvoir régulière : <b>der Machtantritt</b>, jamais die Machtergreifung (1933).",
              "ex": "Der Machtantritt des neuen Kanzlers verlief friedlich.",
              "exfr": "L'arrivée au pouvoir du nouveau chancelier s'est faite dans le calme.",
              "carte": {
                "fr": "l'arrivée au pouvoir (élection)",
                "en": "der Machtantritt (pas die Machtergreifung)"
              }
            }
          ]
        },
        {
          "fr": "Mme Kallas s'est rendue",
          "en": "reiste Frau Kallas",
          "pts": 1.25,
          "pourquoi": "La phrase commence par un complément (nach dem Machtantritt…) : le verbe conjugué vient donc en deuxième place, avant le sujet (reiste Frau Kallas). Se rendre quelque part : reisen (au parfait avec sein : ist gereist) ou sich begeben. Madame devant un nom : Frau.",
          "ok": [
            "(reiste|fuhr|besuchte) (frau )?kallas",
            "begab sich (frau )?kallas",
            "ist (frau )?kallas( [a-z0-9]+){0,16} (gereist|gefahren)",
            "hat sich (frau )?kallas( [a-z0-9]+){0,16} begeben",
            "hat (frau )?kallas( [a-z0-9]+){0,16} besucht",
            "(frau )?kallas (reiste|fuhr|besuchte|begab sich|ist( [a-z0-9]+){0,16} (gereist|gefahren)|hat sich( [a-z0-9]+){0,16} begeben|hat( [a-z0-9]+){0,16} besucht)"
          ],
          "fautes": [
            {
              "re": [
                "eisenkots? (frau |madame )?kallas (reiste|fuhr|besuchte|begab|ist|hat)",
                "(gekommen war|übernommen hatte|angetreten hatte|gelangt war|machtantritt|amtsantritt|regierungsantritt|machtübernahme|regierungsübernahme) (frau |madame )?kallas (reiste|fuhr|besuchte|begab|ist|hat)"
              ],
              "type": "grammaire",
              "pts": 0.75,
              "faux": "…, Frau Kallas reiste",
              "juste": "…, reiste Frau Kallas",
              "test": "Nach dem Machtantritt von Gadi Eisenkot Frau Kallas reiste im Laufe der vergangenen Woche nach Israel.",
              "pourquoi": "En allemand, le verbe conjugué est toujours en deuxième position dans la principale. Le complément « nach dem Machtantritt von Gadi Eisenkot » occupe déjà la première place (même chose pour une subordonnée en tête) : le verbe suit aussitôt, puis le sujet.",
              "regle": "Principale : <b>verbe conjugué en 2e position</b> ; si un complément ouvre la phrase, le sujet passe après le verbe.",
              "ex": "Letzte Woche reiste die Ministerin nach Berlin.",
              "exfr": "La semaine dernière, la ministre s'est rendue à Berlin.",
              "lecon": {
                "n": 3,
                "ancre": "emplois",
                "titre": "Ce qui peut précéder le verbe"
              },
              "carte": {
                "fr": "complément en tête : l'ordre des mots",
                "en": "Gestern reiste sie … (verbe 2e)"
              }
            },
            {
              "re": [
                "hat (frau |madame |mme )?kallas( [a-z0-9]+){0,16} (gereist|gefahren)",
                "(frau |madame |mme )?kallas hat( [a-z0-9]+){0,16} (gereist|gefahren)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "hat … gereist",
              "juste": "ist … gereist",
              "test": "Nach dem Machtantritt von Gadi Eisenkot hat Frau Kallas im Laufe der vergangenen Woche nach Israel gereist.",
              "pourquoi": "Reisen et fahren expriment un déplacement : leur parfait se forme avec sein, comme « elle est partie ». Hat … gereist est une faute d'auxiliaire que tout correcteur relève. (Sich begeben, verbe pronominal, se conjugue en revanche avec haben : sie hat sich begeben.)",
              "regle": "Verbes de déplacement (reisen, fahren, gehen, kommen) : parfait avec <b>sein</b>.",
              "ex": "Sie ist nach Israel gereist.",
              "exfr": "Elle s'est rendue en Israël.",
              "lecon": {
                "n": 16,
                "ancre": "s3",
                "titre": "Haben ou sein ?"
              },
              "carte": {
                "fr": "elle est allée (en voyage)",
                "en": "sie ist gereist (sein)"
              }
            },
            {
              "re": [
                "(madame|mme|madam) kallas"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "Madame Kallas",
              "juste": "Frau Kallas",
              "test": "Nach dem Machtantritt von Gadi Eisenkot reiste Madame Kallas im Laufe der vergangenen Woche nach Israel.",
              "pourquoi": "Madame est un mot français : devant le nom d'une femme, l'allemand dit Frau (Herr pour un homme), y compris pour une ministre ou une commissaire.",
              "regle": "Mme, M. : <b>Frau</b>, <b>Herr</b> + nom.",
              "ex": "Frau Merkel und Herr Macron trafen sich in Paris.",
              "exfr": "Mme Merkel et M. Macron se sont rencontrés à Paris.",
              "carte": {
                "fr": "Madame (devant un nom)",
                "en": "Frau"
              }
            }
          ]
        },
        {
          "fr": "au cours de la semaine dernière",
          "en": "im Laufe der vergangenen Woche",
          "pts": 0.75,
          "pourquoi": "Au cours de : im Laufe, suivi du génitif (der vergangenen Woche : article féminin au génitif, adjectif en -en). Plus simple et tout aussi juste : in der vergangenen Woche, ou vergangene Woche, letzte Woche, à l'accusatif sans préposition.",
          "ok": [
            "(im (laufe|verlauf) der|in der|während der) (vergangenen|letzten|vorigen) woche",
            "(vergangene|letzte|vorige) woche"
          ],
          "fautes": [
            {
              "re": [
                "(im (laufe|verlauf)|während|in) (der )?(vergangene|letzte|vorige) woche"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "im Laufe der letzte Woche",
              "juste": "im Laufe der letzten Woche",
              "test": "Nach dem Machtantritt von Gadi Eisenkot reiste Frau Kallas im Laufe der letzte Woche nach Israel.",
              "pourquoi": "Après im Laufe (génitif) ou in (datif), l'article der est déjà marqué : l'adjectif prend la terminaison faible -en (der vergangenen Woche). Sans article (vergangene Woche), l'adjectif porte la marque de l'accusatif : -e.",
              "regle": "Après der, des, dem, den : adjectif en <b>-en</b> (sauf nominatif et accusatif singuliers).",
              "ex": "In der letzten Woche hat es viel geregnet.",
              "exfr": "La semaine dernière, il a beaucoup plu.",
              "lecon": {
                "n": 11,
                "ancre": "structures",
                "titre": "Après der, dieser, jeder : -e ou -en"
              },
              "carte": {
                "fr": "au cours de la semaine dernière",
                "en": "im Laufe der vergangenen Woche"
              }
            },
            {
              "re": [
                "im (laufe|verlauf) von"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "im Laufe von der Woche",
              "juste": "im Laufe der Woche",
              "test": "Nach dem Machtantritt von Gadi Eisenkot reiste Frau Kallas im Laufe von der vergangenen Woche nach Israel.",
              "pourquoi": "« Au cours de la semaine » : le « de » français se traduit par le génitif, pas par von. Im Laufe von der Woche calque le français mot à mot.",
              "regle": "<b>im Laufe</b> + génitif : im Laufe des Tages, im Laufe der Woche.",
              "ex": "Im Laufe des Tages besserte sich das Wetter.",
              "exfr": "Au cours de la journée, le temps s'est amélioré.",
              "lecon": {
                "n": 12,
                "ancre": "emplois",
                "titre": "Les prépositions + génitif"
              },
              "carte": {
                "fr": "au cours de (+ nom)",
                "en": "im Laufe + Genitiv"
              }
            }
          ]
        },
        {
          "fr": "en Israël",
          "en": "nach Israel",
          "pts": 0.75,
          "pourquoi": "Pour un pays sans article, la direction se dit nach : nach Israel, nach Deutschland. In Israel répond à « où ? », pas à « où va-t-on ? ». Avec besuchen, le pays est complément direct : sie besuchte Israel.",
          "ok": [
            "nach israel",
            "besuchte( [a-z0-9]+){0,9} israel",
            "israel besucht",
            "israel besuchte"
          ],
          "fautes": [
            {
              "re": [
                "(reiste|fuhr|begab sich|gereist|gefahren|begeben)( [a-z0-9]+){0,9} in israel",
                "in israel (gereist|gefahren|begeben)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "reiste … in Israel",
              "juste": "reiste … nach Israel",
              "test": "Nach dem Machtantritt von Gadi Eisenkot reiste Frau Kallas im Laufe der vergangenen Woche in Israel.",
              "pourquoi": "Sie reiste in Israel veut dire « elle a voyagé à l'intérieur d'Israël ». Pour aller dans un pays sans article, on emploie nach : nach Israel, nach Frankreich (mais in die Schweiz, in die USA, pays avec article).",
              "regle": "Aller dans un pays sans article : <b>nach</b> + pays ; y être : <b>in</b> + pays.",
              "ex": "Sie fliegt morgen nach Israel und bleibt eine Woche in Israel.",
              "exfr": "Elle part demain en Israël et y reste une semaine.",
              "lecon": {
                "n": 12,
                "ancre": "continu",
                "titre": "Lieu et temps"
              },
              "carte": {
                "fr": "aller en Israël",
                "en": "nach Israel reisen"
              }
            },
            {
              "re": [
                "zu israel",
                "ins israel",
                "nach dem israel"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "zu Israel",
              "juste": "nach Israel",
              "test": "Nach dem Machtantritt von Gadi Eisenkot reiste Frau Kallas im Laufe der vergangenen Woche zu Israel.",
              "pourquoi": "Zu marque la direction vers une personne ou un lieu précis (zum Bahnhof, zu Freunden), jamais vers un pays : on dit nach Israel.",
              "regle": "Vers un pays ou une ville sans article : <b>nach</b>, pas zu.",
              "ex": "Der Minister reist nach Berlin und dann zu seinen Kollegen.",
              "exfr": "Le ministre se rend à Berlin, puis chez ses collègues.",
              "carte": {
                "fr": "aller en Israël",
                "en": "nach Israel (pas zu)"
              }
            }
          ]
        }
      ],
      "langue": "allemand"
    },
    {
      "fr": "La Commission a déclaré « [[se féliciter des]] mesures concrètes et positives que le gouvernement israélien est prêt à prendre [[en faveur de]] la paix, de la sécurité et de la stabilité dans la région ».",
      "cartes": [],
      "aides": [
        {
          "fr": "se féliciter de qqch. (l'accueillir favorablement)",
          "en": "etwas begrüßen"
        },
        {
          "fr": "en faveur de",
          "en": "für (+ A) ou zugunsten (+ G)"
        }
      ],
      "proposition": "Die Kommission erklärte, sie „begrüße die konkreten und positiven Maßnahmen, die die israelische Regierung für den Frieden, die Sicherheit und die Stabilität in der Region zu ergreifen bereit ist“.",
      "autres": [
        "Die EU-Kommission hat erklärt, dass sie die konkreten und positiven Maßnahmen begrüßt, die die israelische Regierung bereit ist, zugunsten des Friedens, der Sicherheit und der Stabilität in der Region zu ergreifen."
      ],
      "tests": [
        "Die EU-Kommission erklärte, sie begrüße die konkreten und positiven Schritte, zu denen die israelische Regierung für Frieden, Sicherheit und Stabilität in der Region bereit sei.",
        "Die Europäische Kommission sagte, dass sie die konkreten und positiven Maßnahmen begrüße, welche die Regierung Israels für den Frieden, die Sicherheit und die Stabilität in der Region zu treffen bereit ist.",
        "Die Europäische Kommission hat erklärt, die konkreten und positiven Maßnahmen zu begrüßen, die die israelische Regierung zugunsten des Friedens, der Sicherheit und der Stabilität in der Region zu ergreifen bereit ist.",
        "Die Europäische Kommission erklärte, sie begrüße die positiven und konkreten Maßnahmen, die die israelische Regierung zu ergreifen bereit sei, für den Frieden, die Sicherheit und die Stabilität in der Region.",
        "Die Europäische Kommission teilte mit, sie begrüße konkrete und positive Schritte, die die israelische Regierung für den Frieden, die Sicherheit und die Stabilität in der Region zu unternehmen bereit ist.",
        "Die Europäische Kommission erklärte, sie begrüße die konkreten und positiven Maßnahmen, die die israelische Regierung bereit ist zu ergreifen, für Frieden, Sicherheit und Stabilität in der Region."
      ],
      "morceaux": [
        {
          "fr": "La Commission a déclaré",
          "en": "Die Kommission erklärte",
          "pts": 0.5,
          "pourquoi": "Déclarer : erklären (au prétérit erklärte, au parfait hat erklärt). La Commission (européenne) : die Kommission, die EU-Kommission ou die Europäische Kommission, avec une majuscule à l'adjectif, qui fait partie du nom officiel.",
          "ok": [
            "(die )?((europäische|eu) )?kommission (erklärte|hat erklärt|sagte|hat gesagt|teilte mit|hat mitgeteilt|gab bekannt|hat bekannt gegeben|verkündete|hat verkündet)",
            "(erklärte|sagte|teilte|verkündete) die ((europäische|eu) )?kommission"
          ],
          "fautes": [
            {
              "re": [
                "deklariert",
                "deklarierte",
                "deklarieren"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "deklarierte",
              "juste": "erklärte",
              "test": "Die Europäische Kommission deklarierte, sie begrüße die konkreten und positiven Maßnahmen, die die israelische Regierung für den Frieden, die Sicherheit und die Stabilität in der Region zu ergreifen bereit ist.",
              "pourquoi": "Deklarieren s'emploie pour une déclaration à la douane ou au fisc (Waren deklarieren). Une déclaration officielle, des propos rapportés : erklären.",
              "regle": "Déclarer (dire officiellement) : <b>erklären</b> ; deklarieren = déclarer à la douane.",
              "ex": "Der Minister erklärte, er werde zurücktreten.",
              "exfr": "Le ministre a déclaré qu'il démissionnerait.",
              "carte": {
                "fr": "déclarer (dire officiellement)",
                "en": "erklären"
              }
            },
            {
              "re": [
                "kommission europäisch(e|en)?"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "die Kommission Europäische",
              "juste": "die Europäische Kommission",
              "test": "Die Kommission Europäische erklärte, sie begrüße die konkreten und positiven Maßnahmen, die die israelische Regierung für den Frieden, die Sicherheit und die Stabilität in der Region zu ergreifen bereit ist.",
              "pourquoi": "En allemand, l'adjectif épithète se place toujours avant le nom : die Europäische Kommission, die israelische Regierung. Après le nom, il est impossible.",
              "regle": "Adjectif épithète : <b>toujours avant le nom</b>.",
              "ex": "Die französische Regierung tagte am Montag.",
              "exfr": "Le gouvernement français s'est réuni lundi.",
              "lecon": {
                "n": 11,
                "ancre": "formation",
                "titre": "Attribut, adverbe ou épithète ?"
              },
              "carte": {
                "fr": "la Commission européenne",
                "en": "die Europäische Kommission"
              }
            }
          ]
        },
        {
          "fr": "se féliciter des",
          "en": "begrüße",
          "pts": 1,
          "pourquoi": "Se féliciter de quelque chose, dans un communiqué, c'est l'accueillir favorablement : etwas begrüßen (+ accusatif, sans préposition). Au discours indirect, le subjonctif I begrüße marque la parole rapportée ; dans une subordonnée avec dass, le verbe va à la fin.",
          "ok": [
            "begrüß(e|t|en)",
            "zu begrüßen",
            "freu(e|t) sich über",
            "sich über( [a-z0-9]+){1,20} zu freuen",
            "erfreut über",
            "positiv aufnehme"
          ],
          "fautes": [
            {
              "re": [
                "gratulier[a-z]*",
                "beglückwünsch[a-z]*",
                "sich selbst"
              ],
              "type": "faux-sens",
              "pts": 0.75,
              "faux": "sich gratulieren",
              "juste": "begrüßen",
              "test": "Die Kommission erklärte, sie gratuliere sich zu den konkreten und positiven Maßnahmen, die die israelische Regierung für den Frieden, die Sicherheit und die Stabilität in der Region zu ergreifen bereit ist.",
              "pourquoi": "Se féliciter de, ici, ne veut pas dire « se faire des compliments » : la Commission salue une décision d'Israël. Gratulieren et beglückwünschen veulent dire « féliciter quelqu'un » ; sich gratulieren signifierait que la Commission se félicite elle-même. Le mot juste est begrüßen.",
              "regle": "Se féliciter de qqch. (l'approuver) : <b>etwas begrüßen</b>.",
              "ex": "Berlin begrüßt die Entscheidung des Gerichts.",
              "exfr": "Berlin se félicite de la décision du tribunal.",
              "carte": {
                "fr": "se féliciter de qqch.",
                "en": "etwas begrüßen"
              }
            },
            {
              "re": [
                "dass sie (begrüßt|begrüße) die"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "dass sie begrüßt die Maßnahmen",
              "juste": "dass sie die Maßnahmen begrüßt",
              "test": "Die Europäische Kommission hat erklärt, dass sie begrüßt die konkreten und positiven Maßnahmen, die die israelische Regierung für den Frieden, die Sicherheit und die Stabilität in der Region zu ergreifen bereit ist.",
              "pourquoi": "Dass ouvre une subordonnée : le verbe conjugué part à la fin (dass sie die Maßnahmen begrüßt). Pour garder l'ordre de la principale, on supprime dass et on met le subjonctif I : sie begrüße die Maßnahmen.",
              "regle": "Après <b>dass</b>, le verbe conjugué est <b>à la fin</b>.",
              "ex": "Er sagt, dass er die Entscheidung begrüßt.",
              "exfr": "Il dit qu'il se félicite de la décision.",
              "lecon": {
                "n": 20,
                "ancre": "s1",
                "titre": "Le verbe conjugué part à la fin"
              },
              "carte": {
                "fr": "dire que (dass + verbe à la fin)",
                "en": "…, dass sie es begrüßt"
              }
            }
          ]
        },
        {
          "fr": "des mesures concrètes et positives",
          "en": "die konkreten und positiven Maßnahmen",
          "pts": 0.75,
          "pourquoi": "Begrüßen se construit avec l'accusatif : die Maßnahmen. Après l'article die au pluriel, les adjectifs prennent -en : die konkreten und positiven Maßnahmen. Mesures (décisions politiques) : Maßnahmen ou Schritte.",
          "ok": [
            "(die )?(konkreten und positiven|positiven und konkreten) (maßnahmen|schritte)",
            "(konkrete und positive|positive und konkrete) (maßnahmen|schritte)"
          ],
          "fautes": [
            {
              "re": [
                "(die|den|diese) (konkrete und positive|positive und konkrete|konkrete und positiven|konkreten und positive)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "die konkrete und positive Maßnahmen",
              "juste": "die konkreten und positiven Maßnahmen",
              "test": "Die Europäische Kommission erklärte, sie begrüße die konkrete und positive Maßnahmen, die die israelische Regierung für den Frieden, die Sicherheit und die Stabilität in der Region zu ergreifen bereit ist.",
              "pourquoi": "Après un article défini au pluriel (die, den, der), tous les adjectifs prennent la terminaison faible -en. Konkrete et positive (en -e) ne vont qu'avec un pluriel sans article : konkrete und positive Maßnahmen.",
              "regle": "Pluriel avec article défini : <b>die konkreten Maßnahmen</b> ; sans article : konkrete Maßnahmen.",
              "ex": "Die neuen Regeln gelten ab Januar.",
              "exfr": "Les nouvelles règles s'appliquent à partir de janvier.",
              "lecon": {
                "n": 11,
                "ancre": "structures",
                "titre": "Après der, dieser, jeder : -e ou -en"
              },
              "carte": {
                "fr": "les mesures concrètes",
                "en": "die konkreten Maßnahmen"
              }
            },
            {
              "re": [
                "messungen",
                "maße"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "die Messungen",
              "juste": "die Maßnahmen",
              "test": "Die Europäische Kommission erklärte, sie begrüße die konkreten und positiven Messungen, die die israelische Regierung für den Frieden, die Sicherheit und die Stabilität in der Region zu ergreifen bereit ist.",
              "pourquoi": "Die Messung est une mesure au sens de mesurer (température, distance) ; das Maß, une dimension. Une mesure politique, une décision qu'on prend, se dit die Maßnahme (pluriel die Maßnahmen).",
              "regle": "Une mesure (décision) : <b>die Maßnahme</b> ; die Messung = le fait de mesurer.",
              "ex": "Die Regierung kündigte neue Maßnahmen gegen die Inflation an.",
              "exfr": "Le gouvernement a annoncé de nouvelles mesures contre l'inflation.",
              "carte": {
                "fr": "une mesure (décision)",
                "en": "die Maßnahme (-n)"
              }
            }
          ]
        },
        {
          "fr": "que le gouvernement israélien est prêt à prendre",
          "en": "die die israelische Regierung … zu ergreifen bereit ist",
          "pts": 1,
          "pourquoi": "« Que » est ici un pronom relatif, complément de prendre : il reprend die Maßnahmen (pluriel, accusatif), d'où die. Dans la relative, le verbe conjugué part à la fin : … zu ergreifen bereit ist (ou bereit ist, … zu ergreifen). Prendre des mesures : Maßnahmen ergreifen ou treffen, jamais nehmen.",
          "ok": [
            "(die|welche) die (israelische regierung|regierung israels|regierung von israel)( [a-z0-9]+){0,12} zu (ergreifen|treffen|unternehmen) bereit (ist|sei)",
            "(die|welche) die (israelische regierung|regierung israels|regierung von israel) bereit (ist|sei)( [a-z0-9]+){0,12} zu (ergreifen|treffen|unternehmen)",
            "zu denen die (israelische regierung|regierung israels|regierung von israel)( [a-z0-9]+){0,12} bereit (ist|sei)"
          ],
          "fautes": [
            {
              "re": [
                "(die|welche) die (israelische regierung|regierung israels|regierung von israel) (ist|sei) bereit"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "die die Regierung ist bereit",
              "juste": "die die Regierung … bereit ist",
              "test": "Die Europäische Kommission erklärte, sie begrüße die konkreten und positiven Maßnahmen, die die israelische Regierung ist bereit, für den Frieden, die Sicherheit und die Stabilität in der Region zu ergreifen.",
              "pourquoi": "Une proposition relative est une subordonnée : son verbe conjugué (ist) va à la fin, après tous les compléments. Die die Regierung ist bereit garde l'ordre de la principale.",
              "regle": "Relative : <b>verbe conjugué à la fin</b> (…, die die Regierung zu ergreifen bereit ist).",
              "ex": "Das ist der Plan, den die Regierung vorgelegt hat.",
              "exfr": "C'est le plan que le gouvernement a présenté.",
              "lecon": {
                "n": 22,
                "ancre": "s6",
                "titre": "Place, ponctuation, temps composés"
              },
              "carte": {
                "fr": "que le gouvernement est prêt à prendre",
                "en": "…, die die Regierung zu ergreifen bereit ist"
              }
            },
            {
              "re": [
                "(maßnahmen|schritte) dass die"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "Maßnahmen, dass die Regierung",
              "juste": "Maßnahmen, die die Regierung",
              "test": "Die Europäische Kommission erklärte, sie begrüße die konkreten und positiven Maßnahmen, dass die israelische Regierung für den Frieden, die Sicherheit und die Stabilität in der Region zu ergreifen bereit ist.",
              "pourquoi": "Le « que » français est tantôt une conjonction (dire que : dass), tantôt un pronom relatif (les mesures que : die). Ici il reprend un nom, die Maßnahmen : c'est un relatif, qui s'accorde avec lui (pluriel, accusatif : die).",
              "regle": "Les mesures <b>que</b> : <b>die Maßnahmen, die</b> … (relatif), jamais dass.",
              "ex": "Die Reformen, die das Land braucht, kosten Geld.",
              "exfr": "Les réformes dont le pays a besoin coûtent de l'argent.",
              "lecon": {
                "n": 22,
                "ancre": "s7",
                "titre": "Du français à l'allemand"
              },
              "carte": {
                "fr": "les mesures que…",
                "en": "die Maßnahmen, die …"
              }
            },
            {
              "re": [
                "nehmen"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "Maßnahmen nehmen",
              "juste": "Maßnahmen ergreifen",
              "test": "Die Europäische Kommission erklärte, sie begrüße die konkreten und positiven Maßnahmen, die die israelische Regierung für den Frieden, die Sicherheit und die Stabilität in der Region zu nehmen bereit ist.",
              "pourquoi": "« Prendre des mesures » ne se traduit pas mot à mot : avec Maßnahmen, l'allemand emploie ergreifen (saisir) ou treffen. Maßnahmen nehmen sonne comme un calque du français.",
              "regle": "Prendre des mesures : <b>Maßnahmen ergreifen</b> (ou treffen).",
              "ex": "Die Stadt hat Maßnahmen gegen den Lärm ergriffen.",
              "exfr": "La ville a pris des mesures contre le bruit.",
              "carte": {
                "fr": "prendre des mesures",
                "en": "Maßnahmen ergreifen"
              }
            }
          ]
        },
        {
          "fr": "en faveur de la paix, de la sécurité et de la stabilité dans la région",
          "en": "für den Frieden, die Sicherheit und die Stabilität in der Region",
          "pts": 0.75,
          "pourquoi": "En faveur de : für (+ accusatif : für den Frieden) ou zugunsten (+ génitif : zugunsten des Friedens). Dans la région, sans mouvement : in der Region (datif).",
          "ok": [
            "für (den )?frieden( die)? sicherheit und( die)? stabilität in der region",
            "zugunsten (des friedens|von frieden)( der)? sicherheit und( der)? stabilität in der region",
            "zu gunsten des friedens( der)? sicherheit und( der)? stabilität in der region",
            "im (dienst|dienste|sinne) des friedens( der)? sicherheit und( der)? stabilität in der region"
          ],
          "fautes": [
            {
              "re": [
                "zugunsten (der|den|dem) frieden"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "zugunsten dem Frieden",
              "juste": "zugunsten des Friedens",
              "test": "Die Europäische Kommission erklärte, sie begrüße die konkreten und positiven Maßnahmen, die die israelische Regierung zugunsten dem Frieden, der Sicherheit und der Stabilität in der Region zu ergreifen bereit ist.",
              "pourquoi": "Zugunsten se construit avec le génitif. Der Frieden fait son génitif en -s : des Friedens. Si le génitif paraît trop lourd, für den Frieden (accusatif) est plus simple et aussi juste.",
              "regle": "<b>zugunsten</b> + génitif : zugunsten des Friedens.",
              "ex": "Er verzichtete zugunsten seines Bruders.",
              "exfr": "Il a renoncé en faveur de son frère.",
              "lecon": {
                "n": 12,
                "ancre": "emplois",
                "titre": "Les prépositions + génitif"
              },
              "carte": {
                "fr": "en faveur de la paix",
                "en": "zugunsten des Friedens / für den Frieden"
              }
            },
            {
              "re": [
                "für (dem|der|die) frieden"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "für dem Frieden",
              "juste": "für den Frieden",
              "test": "Die Europäische Kommission erklärte, sie begrüße die konkreten und positiven Maßnahmen, die die israelische Regierung für dem Frieden, die Sicherheit und die Stabilität in der Region zu ergreifen bereit ist.",
              "pourquoi": "Der Frieden est masculin et für est toujours suivi de l'accusatif : für den Frieden. Dem serait un datif, die un féminin.",
              "regle": "<b>für</b> + accusatif : für den Frieden.",
              "ex": "Sie kämpft für den Erhalt der Wälder.",
              "exfr": "Elle se bat pour la préservation des forêts.",
              "lecon": {
                "n": 12,
                "ancre": "structures",
                "titre": "Les prépositions + accusatif"
              },
              "carte": {
                "fr": "pour la paix",
                "en": "für den Frieden"
              }
            },
            {
              "re": [
                "in die region"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "in die Region",
              "juste": "in der Region",
              "test": "Die Europäische Kommission erklärte, sie begrüße die konkreten und positiven Maßnahmen, die die israelische Regierung für den Frieden, die Sicherheit und die Stabilität in die Region zu ergreifen bereit ist.",
              "pourquoi": "In est suivi de l'accusatif pour une direction (in die Region reisen) et du datif pour un lieu (in der Region leben). La stabilité « dans la région » ne va nulle part : datif.",
              "regle": "Lieu (wo ?) : <b>in + datif</b> ; direction (wohin ?) : in + accusatif.",
              "ex": "Die Lage in der Region bleibt angespannt.",
              "exfr": "La situation dans la région reste tendue.",
              "lecon": {
                "n": 12,
                "ancre": "adverbes",
                "titre": "Accusatif ou datif ?"
              },
              "carte": {
                "fr": "dans la région (lieu)",
                "en": "in der Region"
              }
            }
          ]
        }
      ],
      "langue": "allemand"
    },
    {
      "fr": "Les deux parties [[se sont entendues sur]] « [[une feuille de route]] commune fixant des paramètres clairs pour un engagement constructif », poursuit le communiqué.",
      "cartes": [],
      "aides": [
        {
          "fr": "s'entendre sur qqch.",
          "en": "sich auf etwas (A) einigen"
        },
        {
          "fr": "une feuille de route",
          "en": "ein Fahrplan (ou eine Roadmap)"
        }
      ],
      "proposition": "Beide Seiten hätten sich auf „einen gemeinsamen Fahrplan mit klaren Parametern für ein konstruktives Engagement“ geeinigt, heißt es weiter in der Mitteilung.",
      "autres": [
        "Wie es weiter in der Mitteilung heißt, haben sich die beiden Seiten auf „einen gemeinsamen Fahrplan, der klare Parameter für ein konstruktives Engagement festlegt“, geeinigt."
      ],
      "tests": [
        "Die beiden Seiten haben sich auf einen gemeinsamen Fahrplan mit klaren Parametern für ein konstruktives Engagement geeinigt, so die Mitteilung weiter.",
        "Beide Parteien einigten sich auf eine gemeinsame Roadmap, die klare Parameter für ein konstruktives Engagement festlegt, fährt die Erklärung fort.",
        "Beide Seiten hätten sich auf einen gemeinsamen Fahrplan verständigt, der klare Parameter für ein konstruktives Engagement festlegt, heißt es weiter im Kommuniqué.",
        "Wie die Mitteilung weiter ausführt, einigten sich beide Seiten auf einen gemeinsamen Fahrplan mit klaren Parametern für ein konstruktives Engagement.",
        "Die zwei Seiten haben sich auf einen gemeinsamen Fahrplan mit klaren Vorgaben für ein konstruktives Engagement geeinigt, heißt es weiter in der Erklärung.",
        "Beide Seiten hätten sich auf einen gemeinsamen Fahrplan geeinigt, der klare Parameter für eine konstruktive Zusammenarbeit setzt, so die Pressemitteilung weiter."
      ],
      "morceaux": [
        {
          "fr": "Les deux parties se sont entendues sur",
          "en": "Beide Seiten hätten sich auf … geeinigt",
          "pts": 1.25,
          "pourquoi": "S'entendre sur quelque chose : sich auf etwas (accusatif) einigen, au parfait avec haben (sich geeinigt haben), le participe à la fin de la phrase. Les deux parties d'une négociation : beide Seiten. Au discours rapporté, le subjonctif (hätten) est le plus juste, l'indicatif (haben) reste accepté.",
          "ok": [
            "(beide|die beiden|die 2) (seiten|parteien) (haben|hätten|hatten) sich auf( [a-z0-9]+){1,16} (geeinigt|verständigt)",
            "(beide|die beiden|die 2) (seiten|parteien) (einigten|verständigten) sich( [a-z0-9]+){0,3} auf",
            "(haben|hätten|hatten) sich (beide|die beiden|die 2) (seiten|parteien) auf( [a-z0-9]+){1,16} (geeinigt|verständigt)",
            "(einigten|verständigten) sich (beide|die beiden|die 2) (seiten|parteien) auf"
          ],
          "fautes": [
            {
              "re": [
                "sich (über|um|zu)( [a-z0-9]+){1,16} (geeinigt|verständigt)",
                "(einigten|verständigten) sich( [a-z0-9]+){0,3} (über|um|zu)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "sich über … geeinigt",
              "juste": "sich auf … geeinigt",
              "test": "Beide Seiten hätten sich über einen gemeinsamen Fahrplan mit klaren Parametern für ein konstruktives Engagement geeinigt, heißt es weiter in der Mitteilung.",
              "pourquoi": "Le verbe sich einigen se construit avec la préposition auf suivie de l'accusatif : sich auf einen Fahrplan einigen. Über, calqué sur « sur », est une autre préposition qui ne va pas ici.",
              "regle": "S'entendre sur qqch. : <b>sich auf + accusatif einigen</b>.",
              "ex": "Die Parteien haben sich auf einen Kompromiss geeinigt.",
              "exfr": "Les partis se sont entendus sur un compromis.",
              "lecon": {
                "n": 13,
                "ancre": "spelling",
                "titre": "Verbes + préposition + accusatif"
              },
              "carte": {
                "fr": "s'entendre sur qqch.",
                "en": "sich auf etwas (A) einigen"
              }
            },
            {
              "re": [
                "sich( [a-z0-9]+){0,16} verstanden",
                "verstanden sich",
                "verstehen sich"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "sich verstanden",
              "juste": "sich geeinigt",
              "test": "Beide Seiten hätten sich auf einen gemeinsamen Fahrplan mit klaren Parametern für ein konstruktives Engagement verstanden, heißt es weiter in der Mitteilung.",
              "pourquoi": "Sich verstehen veut dire « bien s'entendre » (avoir de bonnes relations) : sich gut verstehen. « S'entendre sur un texte », c'est se mettre d'accord : sich einigen, ou sich verständigen.",
              "regle": "Se mettre d'accord : <b>sich einigen</b> ; bien s'entendre avec qqn : sich gut verstehen.",
              "ex": "Die beiden Minister verstehen sich gut, aber sie haben sich noch nicht geeinigt.",
              "exfr": "Les deux ministres s'entendent bien, mais ils ne se sont pas encore mis d'accord.",
              "carte": {
                "fr": "se mettre d'accord",
                "en": "sich einigen"
              }
            },
            {
              "re": [
                "(sind|seien|waren|wären) sich( [a-z0-9]+){0,16} geeinigt",
                "(beide|die beiden|die 2) (seiten|parteien) (sind|seien|wären|waren)( [a-z0-9]+){0,16} geeinigt"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "sind sich … geeinigt",
              "juste": "haben sich … geeinigt",
              "test": "Beide Seiten seien sich auf einen gemeinsamen Fahrplan mit klaren Parametern für ein konstruktives Engagement geeinigt, heißt es weiter in der Mitteilung.",
              "pourquoi": "Le français conjugue les verbes pronominaux avec être ; l'allemand, toujours avec haben : sie haben sich geeinigt. (On peut dire sie sind sich einig, avec l'adjectif einig, mais pas sind geeinigt.)",
              "regle": "Verbes pronominaux au parfait : <b>haben</b> + sich + participe.",
              "ex": "Sie haben sich gestern getroffen.",
              "exfr": "Ils se sont rencontrés hier.",
              "lecon": {
                "n": 16,
                "ancre": "s3",
                "titre": "Haben ou sein ?"
              },
              "carte": {
                "fr": "ils se sont mis d'accord",
                "en": "sie haben sich geeinigt"
              }
            }
          ]
        },
        {
          "fr": "une feuille de route commune",
          "en": "einen gemeinsamen Fahrplan",
          "pts": 1,
          "pourquoi": "Une feuille de route (programme d'étapes) : der Fahrplan, le mot de la presse allemande, ou die Roadmap. Après auf (ici + accusatif) : einen gemeinsamen Fahrplan, l'adjectif portant la marque du masculin -en.",
          "ok": [
            "(einen|den) gemeinsamen (fahrplan|zeitplan|plan)",
            "(eine|die) gemeinsame roadmap"
          ],
          "fautes": [
            {
              "re": [
                "blatt",
                "straßenblatt",
                "wegblatt",
                "routenblatt",
                "straßenkarte",
                "wegkarte",
                "routenkarte",
                "routenblatt"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "ein Straßenblatt",
              "juste": "ein Fahrplan",
              "test": "Beide Seiten hätten sich auf ein gemeinsames Straßenblatt mit klaren Parametern für ein konstruktives Engagement geeinigt, heißt es weiter in der Mitteilung.",
              "pourquoi": "« Feuille de route » est une image : on ne la traduit pas mot à mot (Blatt, Straße). L'allemand a sa propre image, celle des horaires de train : der Fahrplan. La presse emploie aussi l'anglicisme die Roadmap.",
              "regle": "Une feuille de route (diplomatie) : <b>der Fahrplan</b> ou die Roadmap.",
              "ex": "Die Regierung legte einen Fahrplan für den Kohleausstieg vor.",
              "exfr": "Le gouvernement a présenté une feuille de route pour la sortie du charbon.",
              "carte": {
                "fr": "une feuille de route",
                "en": "der Fahrplan (-pläne)"
              }
            },
            {
              "re": [
                "auf (einem|dem) gemeinsamen",
                "auf einer gemeinsamen"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "auf einem gemeinsamen Fahrplan",
              "juste": "auf einen gemeinsamen Fahrplan",
              "test": "Beide Seiten hätten sich auf einem gemeinsamen Fahrplan mit klaren Parametern für ein konstruktives Engagement geeinigt, heißt es weiter in der Mitteilung.",
              "pourquoi": "Auf peut gouverner le datif ou l'accusatif ; dans sich auf etwas einigen, il gouverne toujours l'accusatif. Der Fahrplan devient einen Fahrplan (eine Roadmap pour un féminin).",
              "regle": "<b>sich einigen auf</b> + accusatif : auf einen Fahrplan.",
              "ex": "Wir freuen uns auf den Sommer.",
              "exfr": "Nous attendons l'été avec impatience.",
              "lecon": {
                "n": 13,
                "ancre": "spelling",
                "titre": "Verbes + préposition + accusatif"
              },
              "carte": {
                "fr": "s'entendre sur une feuille de route",
                "en": "sich auf einen Fahrplan einigen"
              }
            },
            {
              "re": [
                "(einen|den) gemeinsame (fahrplan|plan|zeitplan)",
                "(einen|den) gemeinsamer (fahrplan|plan)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "einen gemeinsame Fahrplan",
              "juste": "einen gemeinsamen Fahrplan",
              "test": "Beide Seiten hätten sich auf einen gemeinsame Fahrplan mit klaren Parametern für ein konstruktives Engagement geeinigt, heißt es weiter in der Mitteilung.",
              "pourquoi": "À l'accusatif masculin, après einen ou den, l'adjectif prend toujours -en : einen gemeinsamen Fahrplan.",
              "regle": "Accusatif masculin : <b>einen gemeinsamen Fahrplan</b>.",
              "ex": "Sie haben einen neuen Vertrag unterschrieben.",
              "exfr": "Ils ont signé un nouveau traité.",
              "lecon": {
                "n": 11,
                "ancre": "spelling",
                "titre": "Après ein, kein, mein"
              },
              "carte": {
                "fr": "une feuille de route commune (accusatif)",
                "en": "einen gemeinsamen Fahrplan"
              }
            }
          ]
        },
        {
          "fr": "fixant des paramètres clairs",
          "en": "mit klaren Parametern",
          "pts": 0.75,
          "pourquoi": "Le participe présent français (fixant) se rend mieux par un groupe prépositionnel (mit klaren Parametern, au datif pluriel en -n) ou par une relative (der klare Parameter festlegt, verbe à la fin).",
          "ok": [
            "mit klaren (parametern|vorgaben|rahmenbedingungen|regeln|eckpunkten)",
            "(der|die) klare (parameter|vorgaben|rahmenbedingungen|regeln|eckpunkte)( [a-z0-9]+){0,6} (festlegt|festsetzt|vorgibt|setzt|definiert|bestimmt|enthält)"
          ],
          "fautes": [
            {
              "re": [
                "(fahrplan|roadmap|plan) (festlegend|fixierend|bestimmend|setzend|definierend)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "Fahrplan festlegend klare Parameter",
              "juste": "Fahrplan, der klare Parameter festlegt",
              "test": "Beide Seiten hätten sich auf einen gemeinsamen Fahrplan festlegend klare Parameter für ein konstruktives Engagement geeinigt, heißt es weiter in der Mitteilung.",
              "pourquoi": "Le participe présent allemand (festlegend) ne peut pas suivre le nom comme en français. Il faut une relative (der klare Parameter festlegt) ou un groupe prépositionnel (mit klaren Parametern).",
              "regle": "Participe présent français après un nom : <b>relative</b> ou <b>mit</b> + datif.",
              "ex": "Ein Gesetz, das neue Regeln festlegt, tritt in Kraft.",
              "exfr": "Une loi fixant de nouvelles règles entre en vigueur.",
              "carte": {
                "fr": "une loi fixant des règles",
                "en": "ein Gesetz, das Regeln festlegt"
              }
            },
            {
              "re": [
                "mit klare (parameter|parametern|vorgaben)",
                "mit klaren parameter"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "mit klare Parameter",
              "juste": "mit klaren Parametern",
              "test": "Beide Seiten hätten sich auf einen gemeinsamen Fahrplan mit klare Parameter für ein konstruktives Engagement geeinigt, heißt es weiter in der Mitteilung.",
              "pourquoi": "Mit gouverne le datif. Au datif pluriel, l'adjectif sans article prend -en et le nom prend un -n : mit klaren Parametern.",
              "regle": "Datif pluriel : <b>-en</b> à l'adjectif, <b>-n</b> au nom (mit klaren Parametern).",
              "ex": "Sie sprach mit deutschen Journalisten.",
              "exfr": "Elle a parlé avec des journalistes allemands.",
              "lecon": {
                "n": 4,
                "ancre": "continu",
                "titre": "La déclinaison du nom"
              },
              "carte": {
                "fr": "avec des paramètres clairs",
                "en": "mit klaren Parametern"
              }
            }
          ]
        },
        {
          "fr": "pour un engagement constructif",
          "en": "für ein konstruktives Engagement",
          "pts": 0.5,
          "pourquoi": "Pour : für (+ accusatif). Das Engagement est neutre : für ein konstruktives Engagement, l'adjectif portant la marque du neutre -es.",
          "ok": [
            "für (ein|das) konstruktive(s)? (engagement|miteinander|vorgehen|zusammenwirken)",
            "für (eine|die) konstruktive (zusammenarbeit|beteiligung|einbindung)"
          ],
          "fautes": [
            {
              "re": [
                "(einen|einem|eines) konstruktive(n|m|s)? engagement"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "für einen konstruktiven Engagement",
              "juste": "für ein konstruktives Engagement",
              "test": "Beide Seiten hätten sich auf einen gemeinsamen Fahrplan mit klaren Parametern für einen konstruktiven Engagement geeinigt, heißt es weiter in der Mitteilung.",
              "pourquoi": "Le mot français engagement est masculin, mais das Engagement, emprunté au français, est neutre en allemand. À l'accusatif neutre : ein konstruktives Engagement.",
              "regle": "<b>das Engagement</b> (neutre) : für ein konstruktives Engagement.",
              "ex": "Wir danken Ihnen für Ihr großes Engagement.",
              "exfr": "Nous vous remercions pour votre grand engagement.",
              "lecon": {
                "n": 4,
                "ancre": "structures",
                "titre": "Le genre déduit du sens"
              },
              "carte": {
                "fr": "l'engagement",
                "en": "das Engagement (neutre)"
              }
            },
            {
              "re": [
                "ein konstruktive(n|m)? engagement"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "ein konstruktiven Engagement",
              "juste": "ein konstruktives Engagement",
              "test": "Beide Seiten hätten sich auf einen gemeinsamen Fahrplan mit klaren Parametern für ein konstruktiven Engagement geeinigt, heißt es weiter in der Mitteilung.",
              "pourquoi": "Après ein au neutre (nominatif ou accusatif), l'article ne montre pas le genre : c'est l'adjectif qui le porte, avec -es. Ein konstruktives Engagement.",
              "regle": "Après <b>ein</b> au neutre : adjectif en <b>-es</b>.",
              "ex": "Das ist ein gutes Zeichen.",
              "exfr": "C'est un bon signe.",
              "lecon": {
                "n": 11,
                "ancre": "spelling",
                "titre": "Après ein, kein, mein"
              },
              "carte": {
                "fr": "un engagement constructif",
                "en": "ein konstruktives Engagement"
              }
            }
          ]
        },
        {
          "fr": "poursuit le communiqué",
          "en": "heißt es weiter in der Mitteilung",
          "pts": 0.5,
          "pourquoi": "Pour citer la suite d'un texte, l'allemand dit heißt es weiter in der Mitteilung (« il est dit plus loin dans le communiqué »), ou so die Mitteilung weiter. Fortfahren (fährt fort) est aussi juste.",
          "ok": [
            "(heißt|hieß) es weiter (in der|im|in dem) (mitteilung|erklärung|pressemitteilung|kommunique)",
            "wie es (weiter )?(in der|im|in dem) (mitteilung|erklärung|pressemitteilung|kommunique) weiter heißt",
            "wie es (in der|im|in dem) (mitteilung|erklärung|pressemitteilung|kommunique) weiter heißt",
            "wie es weiter (in der|im|in dem) (mitteilung|erklärung|pressemitteilung|kommunique) heißt",
            "so (die|das) (mitteilung|erklärung|pressemitteilung|kommunique) weiter",
            "(fährt|fuhr) (die|das) (mitteilung|erklärung|pressemitteilung|kommunique) fort",
            "(führt|führte) (die|das) (mitteilung|erklärung|pressemitteilung|kommunique) weiter aus",
            "wie (die|das) (mitteilung|erklärung|pressemitteilung|kommunique) weiter ausführt"
          ],
          "fautes": [
            {
              "re": [
                "verfolgt",
                "verfolgte"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "verfolgt die Mitteilung",
              "juste": "heißt es weiter in der Mitteilung",
              "test": "Beide Seiten hätten sich auf einen gemeinsamen Fahrplan mit klaren Parametern für ein konstruktives Engagement geeinigt, verfolgt die Mitteilung.",
              "pourquoi": "Verfolgen, c'est poursuivre au sens de pourchasser ou de suivre (ein Ziel verfolgen). Le communiqué qui « poursuit », c'est un texte qui continue : heißt es weiter, so die Mitteilung weiter.",
              "regle": "Poursuit le communiqué : <b>heißt es weiter in der Mitteilung</b>.",
              "ex": "Die Lage sei ernst, heißt es weiter in dem Bericht.",
              "exfr": "La situation est grave, poursuit le rapport.",
              "carte": {
                "fr": "poursuit le communiqué",
                "en": "heißt es weiter in der Mitteilung"
              }
            },
            {
              "re": [
                "laut (der|dem) (mitteilung|erklärung|pressemitteilung|kommunique)(?! weiter)",
                "so (die|das) (mitteilung|erklärung|pressemitteilung|kommunique)(?! weiter)",
                "(der|dem) (mitteilung|erklärung|pressemitteilung|kommunique) zufolge"
              ],
              "type": "oubli",
              "pts": 0.25,
              "faux": "so die Mitteilung",
              "juste": "so die Mitteilung weiter",
              "test": "Beide Seiten hätten sich auf einen gemeinsamen Fahrplan mit klaren Parametern für ein konstruktives Engagement geeinigt, so die Mitteilung.",
              "pourquoi": "« Poursuit » dit que la citation vient de la suite du communiqué, déjà cité plus haut. Laut der Mitteilung ou so die Mitteilung oublient cette nuance : il faut weiter (so die Mitteilung weiter, heißt es weiter in der Mitteilung).",
              "regle": "Poursuit le communiqué : <b>so die Mitteilung weiter</b>, heißt es weiter.",
              "ex": "Die Gespräche seien schwierig, so der Sprecher weiter.",
              "exfr": "Les discussions sont difficiles, poursuit le porte-parole.",
              "carte": {
                "fr": "poursuit le porte-parole",
                "en": "so der Sprecher weiter"
              }
            },
            {
              "re": [
                "setzt (die|das) (mitteilung|erklärung|pressemitteilung|kommunique) fort",
                "setzte (die|das) (mitteilung|erklärung|pressemitteilung|kommunique) fort"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "setzt die Mitteilung fort",
              "juste": "fährt die Mitteilung fort",
              "test": "Beide Seiten hätten sich auf einen gemeinsamen Fahrplan mit klaren Parametern für ein konstruktives Engagement geeinigt, setzt die Mitteilung fort.",
              "pourquoi": "Fortsetzen demande un complément : on poursuit quelque chose (die Gespräche fortsetzen). Seul, pour un texte ou une personne qui continue de parler, c'est fortfahren : fährt die Mitteilung fort.",
              "regle": "Poursuivre (parler, écrire) : <b>fortfahren</b> ; poursuivre qqch. : etwas fortsetzen.",
              "ex": "Nach einer Pause fuhr der Redner fort.",
              "exfr": "Après une pause, l'orateur a poursuivi.",
              "carte": {
                "fr": "poursuivre (son propos)",
                "en": "fortfahren"
              }
            }
          ]
        }
      ],
      "langue": "allemand"
    },
    {
      "fr": "Dans un apparent signe de bonne volonté, l'UE [[a renoncé à]] une proposition visant à [[restreindre]] l'accès d'Israël aux financements européens pour la recherche.",
      "cartes": [],
      "aides": [
        {
          "fr": "renoncer à qqch.",
          "en": "auf etwas (A) verzichten"
        },
        {
          "fr": "restreindre, limiter",
          "en": "einschränken"
        }
      ],
      "proposition": "Offenbar als Zeichen des guten Willens verzichtete die EU auf einen Vorschlag, der darauf abzielte, Israels Zugang zu europäischen Forschungsgeldern einzuschränken.",
      "autres": [
        "In einer offensichtlichen Geste des guten Willens hat die EU auf einen Vorschlag verzichtet, mit dem Israels Zugang zu europäischen Forschungsmitteln eingeschränkt werden sollte."
      ],
      "tests": [
        "In einem offenbaren Zeichen des guten Willens verzichtete die EU auf einen Vorschlag, der Israels Zugang zu den europäischen Forschungsgeldern einschränken sollte.",
        "Die EU verzichtete offenbar als Zeichen des guten Willens auf einen Vorschlag, der darauf abzielte, den Zugang Israels zu europäischen Mitteln für die Forschung einzuschränken.",
        "Anscheinend als Zeichen guten Willens zog die EU einen Vorschlag zurück, der darauf abzielte, Israels Zugang zu EU-Forschungsgeldern zu beschränken.",
        "Als offenbares Zeichen des guten Willens verzichtete die EU auf einen Vorschlag zur Einschränkung des Zugangs Israels zu europäischen Forschungsgeldern.",
        "In einer anscheinenden Geste des guten Willens hat die EU auf den Vorschlag verzichtet, der zum Ziel hatte, den Zugang von Israel zu europäischen Forschungsmitteln zu begrenzen.",
        "Offensichtlich als Zeichen von gutem Willen verzichtete die EU auf einen Vorschlag, der Israels Zugang zu europäischen Forschungsgeldern einschränken wollte."
      ],
      "morceaux": [
        {
          "fr": "Dans un apparent signe de bonne volonté",
          "en": "Offenbar als Zeichen des guten Willens",
          "pts": 0.75,
          "pourquoi": "Un signe de bonne volonté : ein Zeichen des guten Willens (der Wille, génitif des Willens). « Apparent » veut dire ici « à ce qu'il semble » : offenbar ou anscheinend, souvent placé en adverbe (offenbar als Zeichen…). Scheinbar voudrait dire « en apparence seulement ».",
          "ok": [
            "(in einem|als) (offenbaren|offensichtlichen|anscheinenden|augenscheinlichen) zeichen (des guten willens|guten willens|von gutem willen)",
            "als (offenbares|offensichtliches|anscheinendes) zeichen (des guten willens|guten willens|von gutem willen)",
            "in einer (offenbaren|offensichtlichen|anscheinenden|augenscheinlichen) geste (des guten willens|guten willens|von gutem willen)",
            "(offenbar|offensichtlich|anscheinend|augenscheinlich) (als|in einem) zeichen (des guten willens|guten willens|von gutem willen)",
            "(offenbar|offensichtlich|anscheinend|augenscheinlich) (als|in einer) geste (des guten willens|guten willens|von gutem willen)"
          ],
          "fautes": [
            {
              "re": [
                "(zeichen|geste) des guten willen",
                "(zeichen|geste) des gutes willens",
                "(zeichen|geste) der guten willen"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "Zeichen des guten Willen",
              "juste": "Zeichen des guten Willens",
              "test": "Offenbar als Zeichen des guten Willen verzichtete die EU auf einen Vorschlag, der darauf abzielte, Israels Zugang zu europäischen Forschungsgeldern einzuschränken.",
              "pourquoi": "Der Wille fait partie des quelques noms masculins (comme der Name, der Gedanke) qui ont un génitif en -ns : des Willens. L'adjectif, lui, prend -en après des : des guten Willens.",
              "regle": "Génitif de der Wille : <b>des Willens</b> (comme des Namens).",
              "ex": "Das war ein Zeichen des guten Willens.",
              "exfr": "C'était un signe de bonne volonté.",
              "lecon": {
                "n": 4,
                "ancre": "continu",
                "titre": "La déclinaison du nom"
              },
              "carte": {
                "fr": "un signe de bonne volonté",
                "en": "ein Zeichen des guten Willens"
              }
            },
            {
              "re": [
                "scheinbar(en|es|e)?"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "scheinbar",
              "juste": "offenbar",
              "test": "Scheinbar als Zeichen des guten Willens verzichtete die EU auf einen Vorschlag, der darauf abzielte, Israels Zugang zu europäischen Forschungsgeldern einzuschränken.",
              "pourquoi": "Scheinbar veut dire « en apparence seulement » : ce n'est pas vrai. Le journal ne dit pas que la bonne volonté est fausse, mais qu'elle se voit, qu'elle semble réelle : offenbar, anscheinend.",
              "regle": "À ce qu'il semble : <b>offenbar</b>, anscheinend ; en apparence seulement : scheinbar.",
              "ex": "Er war offenbar müde. Er war nur scheinbar ruhig.",
              "exfr": "Il était visiblement fatigué. Il n'était calme qu'en apparence.",
              "carte": {
                "fr": "apparemment (vraiment)",
                "en": "offenbar (≠ scheinbar)"
              }
            }
          ]
        },
        {
          "fr": "l'UE a renoncé à une proposition",
          "en": "verzichtete die EU auf einen Vorschlag",
          "pts": 1.25,
          "pourquoi": "Renoncer à : verzichten auf + accusatif (auf einen Vorschlag). Le complément de tête (offenbar als Zeichen…) prend la première place : le verbe vient en deuxième, avant le sujet (verzichtete die EU). On peut dire aussi einen Vorschlag zurückziehen (retirer).",
          "ok": [
            "verzichtete die eu( [a-z0-9]+){0,10} auf (einen|den) (vorschlag|entwurf|plan)",
            "hat die eu( [a-z0-9]+){0,10} auf (einen|den) (vorschlag|entwurf|plan)( [a-z0-9]+){0,20} verzichtet",
            "die eu (verzichtete|hat)( [a-z0-9]+){0,10} auf (einen|den) (vorschlag|entwurf|plan)",
            "(zog|hat) die eu( [a-z0-9]+){0,10} (einen|den) (vorschlag|entwurf)( [a-z0-9]+){0,20} zurück(gezogen)?",
            "(ließ|hat) die eu( [a-z0-9]+){0,10} (einen|den) (vorschlag|entwurf)( [a-z0-9]+){0,20} fallen(gelassen)?"
          ],
          "fautes": [
            {
              "re": [
                "willens die eu (verzichtete|hat|zog|ließ)",
                "geste die eu (verzichtete|hat|zog|ließ)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "…, die EU verzichtete",
              "juste": "… verzichtete die EU",
              "test": "Offenbar als Zeichen des guten Willens die EU verzichtete auf einen Vorschlag, der darauf abzielte, Israels Zugang zu europäischen Forschungsgeldern einzuschränken.",
              "pourquoi": "Le complément « als Zeichen des guten Willens » occupe la première place de la phrase : le verbe conjugué doit suivre immédiatement, avant le sujet. L'allemand n'admet qu'un seul élément devant le verbe.",
              "regle": "Un seul élément avant le <b>verbe conjugué, en 2e position</b>.",
              "ex": "Aus diesem Grund verzichtete die Regierung auf die Reform.",
              "exfr": "Pour cette raison, le gouvernement a renoncé à la réforme.",
              "lecon": {
                "n": 3,
                "ancre": "emplois",
                "titre": "Ce qui peut précéder le verbe"
              },
              "carte": {
                "fr": "complément en tête : verbe 2e",
                "en": "Deshalb verzichtete die EU …"
              }
            },
            {
              "re": [
                "verzicht[a-z]* (die eu )?(an|zu|um|von)",
                "verzicht[a-z]* (die eu )?(einen|den) (vorschlag|entwurf)",
                "(an|zu|von) (einem|einen|den|dem) (vorschlag|entwurf)( [a-z0-9]+){0,20} verzichtet"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "verzichtete einen Vorschlag",
              "juste": "verzichtete auf einen Vorschlag",
              "test": "Offenbar als Zeichen des guten Willens verzichtete die EU einen Vorschlag, der darauf abzielte, Israels Zugang zu europäischen Forschungsgeldern einzuschränken.",
              "pourquoi": "Verzichten ne prend jamais de complément direct ni la préposition zu (calque de « à ») : on renonce auf etwas, avec l'accusatif.",
              "regle": "Renoncer à qqch. : <b>auf etwas (A) verzichten</b>.",
              "ex": "Viele verzichten auf das Auto.",
              "exfr": "Beaucoup renoncent à la voiture.",
              "lecon": {
                "n": 13,
                "ancre": "spelling",
                "titre": "Verbes + préposition + accusatif"
              },
              "carte": {
                "fr": "renoncer à qqch.",
                "en": "auf etwas (A) verzichten"
              }
            },
            {
              "re": [
                "auf einem (vorschlag|entwurf)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "auf einem Vorschlag",
              "juste": "auf einen Vorschlag",
              "test": "Offenbar als Zeichen des guten Willens verzichtete die EU auf einem Vorschlag, der darauf abzielte, Israels Zugang zu europäischen Forschungsgeldern einzuschränken.",
              "pourquoi": "Après verzichten, auf gouverne toujours l'accusatif : der Vorschlag devient einen Vorschlag. Auf + datif répond à « où ? » (auf dem Tisch).",
              "regle": "<b>verzichten auf</b> + accusatif : auf einen Vorschlag.",
              "ex": "Sie hat auf ihren Anteil verzichtet.",
              "exfr": "Elle a renoncé à sa part.",
              "lecon": {
                "n": 13,
                "ancre": "spelling",
                "titre": "Verbes + préposition + accusatif"
              },
              "carte": {
                "fr": "renoncer à une proposition",
                "en": "auf einen Vorschlag verzichten"
              }
            },
            {
              "re": [
                "ist (die eu )?auf( [a-z0-9]+){0,20} verzichtet",
                "die eu ist( [a-z0-9]+){0,20} verzichtet"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "ist … verzichtet",
              "juste": "hat … verzichtet",
              "test": "Offenbar als Zeichen des guten Willens ist die EU auf einen Vorschlag verzichtet, der darauf abzielte, Israels Zugang zu europäischen Forschungsgeldern einzuschränken.",
              "pourquoi": "Verzichten n'est pas un verbe de déplacement ni de changement d'état : son parfait se forme avec haben (hat verzichtet), même si le français dit « a renoncé ».",
              "regle": "Parfait de verzichten : <b>hat verzichtet</b>.",
              "ex": "Er hat auf eine Antwort verzichtet.",
              "exfr": "Il a renoncé à répondre.",
              "lecon": {
                "n": 16,
                "ancre": "s3",
                "titre": "Haben ou sein ?"
              },
              "carte": {
                "fr": "elle a renoncé",
                "en": "sie hat verzichtet"
              }
            }
          ]
        },
        {
          "fr": "visant à restreindre",
          "en": "der darauf abzielte, … einzuschränken",
          "pts": 1,
          "pourquoi": "Viser à : darauf abzielen, etwas zu tun, dans une relative (der darauf abzielte, …), avec zu intercalé dans le verbe à particule : einzuschränken. Plus simple : der … einschränken sollte. Restreindre : einschränken, beschränken ou begrenzen.",
          "ok": [
            "(der|welcher) darauf (abzielte|abzielt|zielte|ausgerichtet war)( [a-z0-9]+){1,12} (einzuschränken|zu beschränken|zu begrenzen|einzugrenzen)",
            "(der|welcher)( [a-z0-9]+){1,12} (einschränken|beschränken|begrenzen|eingrenzen) (sollte|wollte|soll|will|würde)",
            "(der|welcher) (zum ziel hatte|das ziel hatte|zum ziel hat)( [a-z0-9]+){1,12} (einzuschränken|zu beschränken|zu begrenzen)",
            "(mit dem|durch den)( [a-z0-9]+){1,12} (eingeschränkt|beschränkt|begrenzt) werden (sollte|soll)",
            "(zur|zu einer) (einschränkung|beschränkung|begrenzung)"
          ],
          "fautes": [
            {
              "re": [
                "zu einschränken",
                "zu eingrenzen",
                "einschränken zu"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "zu einschränken",
              "juste": "einzuschränken",
              "test": "Offenbar als Zeichen des guten Willens verzichtete die EU auf einen Vorschlag, der darauf abzielte, Israels Zugang zu europäischen Forschungsgeldern zu einschränken.",
              "pourquoi": "Avec un verbe à particule séparable (ein-schränken), zu se glisse entre la particule et le verbe, en un seul mot : einzuschränken (comme anzufangen, teilzunehmen).",
              "regle": "Verbe à particule : <b>particule + zu + verbe</b> en un mot (einzuschränken).",
              "ex": "Sie hat vergessen, die Tür abzuschließen.",
              "exfr": "Elle a oublié de fermer la porte à clé.",
              "lecon": {
                "n": 23,
                "ancre": "s2",
                "titre": "La place de zu"
              },
              "carte": {
                "fr": "restreindre (avec zu)",
                "en": "einzuschränken"
              }
            },
            {
              "re": [
                "(vorschlag|entwurf) (zielend|abzielend|zielt)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "Vorschlag abzielend",
              "juste": "Vorschlag, der darauf abzielte",
              "test": "Offenbar als Zeichen des guten Willens verzichtete die EU auf einen Vorschlag abzielend, Israels Zugang zu europäischen Forschungsgeldern einzuschränken.",
              "pourquoi": "Le participe présent (abzielend) ne peut pas suivre le nom comme « visant » en français. On passe par une relative : einen Vorschlag, der darauf abzielte, … zu …",
              "regle": "« Visant à » après un nom : <b>relative</b> (…, der darauf abzielt, … zu …).",
              "ex": "Ein Gesetz, das darauf abzielt, Mieter zu schützen.",
              "exfr": "Une loi visant à protéger les locataires.",
              "lecon": {
                "n": 22,
                "ancre": "s7",
                "titre": "Du français à l'allemand"
              },
              "carte": {
                "fr": "une loi visant à…",
                "en": "ein Gesetz, das darauf abzielt, … zu …"
              }
            },
            {
              "re": [
                "(der|welcher) zielte( darauf)? ab",
                "(der|welcher) (sollte|wollte)( [a-z0-9]+){1,10} (einschränken|beschränken|begrenzen)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "der zielte darauf ab",
              "juste": "der darauf abzielte",
              "test": "Offenbar als Zeichen des guten Willens verzichtete die EU auf einen Vorschlag, der zielte darauf ab, Israels Zugang zu europäischen Forschungsgeldern einzuschränken.",
              "pourquoi": "Dans une relative, le verbe conjugué part à la fin et la particule se recolle au verbe : der darauf abzielte (pas der zielte darauf ab).",
              "regle": "Relative : <b>verbe à la fin</b>, particule recollée (der darauf abzielte).",
              "ex": "Das ist der Zug, der um acht Uhr abfährt.",
              "exfr": "C'est le train qui part à huit heures.",
              "lecon": {
                "n": 22,
                "ancre": "s6",
                "titre": "Place, ponctuation, temps composés"
              },
              "carte": {
                "fr": "une proposition qui visait à…",
                "en": "ein Vorschlag, der darauf abzielte"
              }
            }
          ]
        },
        {
          "fr": "l'accès d'Israël aux financements européens pour la recherche",
          "en": "Israels Zugang zu europäischen Forschungsgeldern",
          "pts": 1,
          "pourquoi": "L'accès à : der Zugang zu (+ datif). Le complément du nom se met au génitif, avant (Israels Zugang, sans apostrophe) ou après (der Zugang Israels). Les financements pour la recherche : un mot composé, die Forschungsgelder (ou Forschungsmittel), au datif pluriel après zu : zu europäischen Forschungsgeldern.",
          "ok": [
            "(israels zugang|den zugang israels|der zugang israels|den zugang von israel|der zugang von israel) zu (den )?(europäischen |eu )(forschungsgeldern|forschungsmitteln|forschungsfördermitteln|fördermitteln für die forschung|mitteln für die forschung|geldern für die forschung|finanzmitteln für die forschung|finanzierungen für die forschung|forschungsfinanzierungen)",
            "(israels zugang|den zugang israels|der zugang israels|den zugang von israel|der zugang von israel) zu (den )?(forschungsgeldern|forschungsmitteln|forschungsfördermitteln|fördermitteln für die forschung|mitteln für die forschung|geldern für die forschung|finanzmitteln für die forschung|finanzierungen für die forschung|forschungsfinanzierungen) der eu",
            "(israels zugang|den zugang israels|der zugang israels|den zugang von israel|der zugang von israel) zur (europäischen |eu )?forschungsförderung( der eu)?",
            "(des zugangs israels|des zugangs von israel|von israels zugang) zu (den )?(europäischen |eu )(forschungsgeldern|forschungsmitteln|forschungsfördermitteln|fördermitteln für die forschung|mitteln für die forschung|geldern für die forschung|finanzmitteln für die forschung|finanzierungen für die forschung|forschungsfinanzierungen)"
          ],
          "fautes": [
            {
              "re": [
                "israel's"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "Israel's Zugang",
              "juste": "Israels Zugang",
              "test": "Offenbar als Zeichen des guten Willens verzichtete die EU auf einen Vorschlag, der darauf abzielte, Israel's Zugang zu europäischen Forschungsgeldern einzuschränken.",
              "pourquoi": "Le génitif des noms propres se forme en allemand avec un simple -s, sans apostrophe : Israels Zugang, Deutschlands Wirtschaft. L'apostrophe est un anglicisme.",
              "regle": "Génitif d'un nom propre : <b>Israels</b>, sans apostrophe.",
              "ex": "Deutschlands Exporte sind gesunken.",
              "exfr": "Les exportations de l'Allemagne ont baissé.",
              "lecon": {
                "n": 5,
                "ancre": "adverbes",
                "titre": "Quand employer chaque cas"
              },
              "carte": {
                "fr": "l'accès d'Israël",
                "en": "Israels Zugang (sans apostrophe)"
              }
            },
            {
              "re": [
                "zugang( israels| von israel)? (an|auf|für) (den |die |der )?(europäisch[a-z]*|eu|forschung[a-z]*|finanz[a-z]*)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "Zugang an europäischen Geldern",
              "juste": "Zugang zu europäischen Geldern",
              "test": "Offenbar als Zeichen des guten Willens verzichtete die EU auf einen Vorschlag, der darauf abzielte, Israels Zugang an europäischen Forschungsgeldern einzuschränken.",
              "pourquoi": "Der Zugang se construit toujours avec zu (+ datif) : der Zugang zu Wasser, zu Bildung, zu Forschungsgeldern. An et auf calquent le « à » français.",
              "regle": "L'accès à : <b>der Zugang zu</b> + datif.",
              "ex": "Alle Kinder sollen Zugang zu Bildung haben.",
              "exfr": "Tous les enfants doivent avoir accès à l'éducation.",
              "carte": {
                "fr": "l'accès à",
                "en": "der Zugang zu (+ D)"
              }
            },
            {
              "re": [
                "zu (den )?europäische (forschung[a-z]*|finanzierungen|mittel|gelder)",
                "zu europäischen (forschungsgelder|forschungsmittel)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "zu europäische Forschungsgelder",
              "juste": "zu europäischen Forschungsgeldern",
              "test": "Offenbar als Zeichen des guten Willens verzichtete die EU auf einen Vorschlag, der darauf abzielte, Israels Zugang zu europäische Forschungsgelder einzuschränken.",
              "pourquoi": "Zu gouverne le datif. Au datif pluriel, l'adjectif sans article prend -en et le nom prend -n (s'il ne finit pas déjà par -n ou -s) : zu europäischen Forschungsgeldern.",
              "regle": "Datif pluriel : <b>zu europäischen Forschungsgeldern</b>.",
              "ex": "Er gehört zu den besten Forschern.",
              "exfr": "Il fait partie des meilleurs chercheurs.",
              "lecon": {
                "n": 4,
                "ancre": "continu",
                "titre": "La déclinaison du nom"
              },
              "carte": {
                "fr": "aux financements européens",
                "en": "zu europäischen Forschungsgeldern"
              }
            }
          ]
        }
      ],
      "langue": "allemand"
    },
    {
      "fr": "Par ailleurs l'UE a précisé que [[le ministre des affaires étrangères]] israélien, Yaïr Lapid, serait invité à participer à une prochaine réunion des chefs de la diplomatie des Vingt-Sept.",
      "cartes": [],
      "aides": [
        {
          "fr": "le ministre des affaires étrangères",
          "en": "der Außenminister"
        }
      ],
      "proposition": "Außerdem stellte die EU klar, dass der israelische Außenminister Jair Lapid zu einem der nächsten Treffen der Außenminister der 27 EU-Staaten eingeladen werde.",
      "autres": [
        "Darüber hinaus hat die EU klargestellt, der israelische Außenminister Jair Lapid werde eingeladen, an einem der nächsten Treffen der EU-Außenminister teilzunehmen."
      ],
      "tests": [
        "Zudem präzisierte die EU, dass der israelische Außenminister Yair Lapid zu einer der nächsten Sitzungen der Außenminister der Siebenundzwanzig eingeladen würde.",
        "Die EU stellte außerdem klar, dass Israels Außenminister Jair Lapid eingeladen werde, an einem der kommenden Treffen der Außenminister der 27 Mitgliedstaaten teilzunehmen.",
        "Außerdem hat die EU klargestellt, dass der israelische Außenminister Jair Lapid zur Teilnahme an einem der nächsten Treffen der EU-Außenminister eingeladen werde.",
        "Darüber hinaus erklärte die EU, dass der Außenminister Israels, Jair Lapid, zu einem der bevorstehenden Treffen der Chefdiplomaten der 27 EU-Staaten eingeladen werden solle.",
        "Außerdem stellte die EU klar, der israelische Außenminister Jair Lapid werde zu einem der nächsten Treffen der 27 EU-Außenminister eingeladen.",
        "Überdies teilte die EU mit, dass der israelische Außenminister Jair Lapid eingeladen werde, an einem der nächsten Treffen der Außenminister der EU teilzunehmen."
      ],
      "morceaux": [
        {
          "fr": "Par ailleurs l'UE a précisé",
          "en": "Außerdem stellte die EU klar",
          "pts": 1,
          "pourquoi": "Par ailleurs (pour ajouter une information) : außerdem, zudem, darüber hinaus. Préciser (une position) : klarstellen, verbe à particule séparable (stellte … klar). Le connecteur occupe la première place : le verbe suit, avant le sujet.",
          "ok": [
            "(außerdem|zudem|darüber hinaus|des weiteren|desweiteren|weiterhin|im übrigen|überdies|ferner|ebenso|auch) (stellte die eu klar|hat die eu klargestellt|hat die eu klar gestellt|präzisierte die eu|hat die eu präzisiert|erklärte die eu|hat die eu erklärt|teilte die eu( [a-z0-9]+){0,2} mit|hat die eu( [a-z0-9]+){0,2} mitgeteilt|gab die eu bekannt|hat die eu bekannt gegeben|betonte die eu|hat die eu betont)",
            "die eu (stellte (außerdem|zudem|darüber hinaus|des weiteren|desweiteren|weiterhin|im übrigen|überdies|ferner|ebenso|auch) klar|hat (außerdem|zudem|darüber hinaus|des weiteren|desweiteren|weiterhin|im übrigen|überdies|ferner|ebenso|auch) (klargestellt|klar gestellt|präzisiert|erklärt|mitgeteilt|betont)|präzisierte (außerdem|zudem|darüber hinaus|des weiteren|desweiteren|weiterhin|im übrigen|überdies|ferner|ebenso|auch)|erklärte (außerdem|zudem|darüber hinaus|des weiteren|desweiteren|weiterhin|im übrigen|überdies|ferner|ebenso|auch)|teilte (außerdem|zudem|darüber hinaus|des weiteren|desweiteren|weiterhin|im übrigen|überdies|ferner|ebenso|auch) mit|betonte (außerdem|zudem|darüber hinaus|des weiteren|desweiteren|weiterhin|im übrigen|überdies|ferner|ebenso|auch))"
          ],
          "fautes": [
            {
              "re": [
                "(außerdem|zudem|darüber hinaus|des weiteren|desweiteren|weiterhin|im übrigen|überdies|ferner|ebenso|auch) die eu (stellte|hat|präzisierte|erklärte|teilte|gab|betonte)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "Außerdem die EU stellte klar",
              "juste": "Außerdem stellte die EU klar",
              "test": "Außerdem die EU stellte klar, dass der israelische Außenminister Jair Lapid zu einem der nächsten Treffen der Außenminister der 27 EU-Staaten eingeladen werde.",
              "pourquoi": "Außerdem, zudem, darüber hinaus sont des adverbes : ils comptent comme le premier élément de la phrase, et le verbe conjugué vient juste après, avant le sujet. (Seuls und, aber, oder, denn, sondern laissent le verbe à sa place.)",
              "regle": "Après <b>außerdem, zudem, darüber hinaus</b> : verbe, puis sujet.",
              "ex": "Außerdem hat die Regierung neue Steuern angekündigt.",
              "exfr": "Par ailleurs, le gouvernement a annoncé de nouveaux impôts.",
              "lecon": {
                "n": 29,
                "ancre": "s4",
                "titre": "Où placer le verbe après un connecteur ?"
              },
              "carte": {
                "fr": "par ailleurs + verbe 2e",
                "en": "Außerdem stellte die EU klar …"
              }
            },
            {
              "re": [
                "anderswo",
                "andernorts",
                "woanders",
                "anderweitig"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "anderswo",
              "juste": "außerdem",
              "test": "Anderswo stellte die EU klar, dass der israelische Außenminister Jair Lapid zu einem der nächsten Treffen der Außenminister der 27 EU-Staaten eingeladen werde.",
              "pourquoi": "Par ailleurs n'indique pas un lieu : il ajoute une information (« en outre »). Anderswo veut dire « ailleurs, dans un autre endroit » : un Allemand chercherait où l'UE a parlé.",
              "regle": "Par ailleurs (en outre) : <b>außerdem</b>, zudem ; ailleurs (lieu) : anderswo.",
              "ex": "Das Hotel ist teuer, außerdem liegt es weit vom Zentrum.",
              "exfr": "L'hôtel est cher ; par ailleurs, il est loin du centre.",
              "lecon": {
                "n": 29,
                "ancre": "s2",
                "titre": "Ajouter, opposer, expliquer"
              },
              "carte": {
                "fr": "par ailleurs (en outre)",
                "en": "außerdem, zudem"
              }
            }
          ]
        },
        {
          "fr": "que le ministre des affaires étrangères israélien, Yaïr Lapid,",
          "en": "dass der israelische Außenminister Jair Lapid",
          "pts": 0.75,
          "pourquoi": "Le ministre des affaires étrangères : der Außenminister, un seul mot composé. L'adjectif israelisch se place devant (der israelische Außenminister) et le nom suit directement, sans virgule. Yaïr s'écrit Jair (ou Yair) en allemand.",
          "ok": [
            "(dass )?der israelische außenminister( (yair|jair|jaïr|yaïr) lapid)?",
            "(dass )?israels außenminister( (yair|jair|jaïr|yaïr) lapid)?",
            "(dass )?der außenminister israels( (yair|jair|jaïr|yaïr) lapid)?",
            "(dass )?der außenminister von israel( (yair|jair|jaïr|yaïr) lapid)?"
          ],
          "fautes": [
            {
              "re": [
                "(außenminister|minister) israelisch(e|en|er)?"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "der Außenminister israelische",
              "juste": "der israelische Außenminister",
              "test": "Außerdem stellte die EU klar, dass der Außenminister israelische Jair Lapid zu einem der nächsten Treffen der Außenminister der 27 EU-Staaten eingeladen werde.",
              "pourquoi": "L'adjectif épithète se place toujours avant le nom en allemand : der israelische Außenminister. Après le nom, il faut un génitif : der Außenminister Israels.",
              "regle": "Adjectif épithète : <b>avant le nom</b> (der israelische Außenminister).",
              "ex": "Der französische Präsident reist nach Berlin.",
              "exfr": "Le président français se rend à Berlin.",
              "lecon": {
                "n": 11,
                "ancre": "formation",
                "titre": "Attribut, adverbe ou épithète ?"
              },
              "carte": {
                "fr": "le ministre israélien",
                "en": "der israelische Minister"
              }
            },
            {
              "re": [
                "minister (der|für|von) (auswärtigen|äußeren|ausländischen) angelegenheiten",
                "minister der ausländischen",
                "minister (für|der) (fremden|ausländischen) (angelegenheiten|affären|sachen)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "der Minister der äußeren Angelegenheiten",
              "juste": "der Außenminister",
              "test": "Außerdem stellte die EU klar, dass der israelische Minister der äußeren Angelegenheiten Jair Lapid zu einem der nächsten Treffen der Außenminister der 27 EU-Staaten eingeladen werde.",
              "pourquoi": "L'allemand forme un seul mot composé : der Außenminister (le ministère : das Außenministerium, en Allemagne das Auswärtige Amt). La traduction mot à mot des « affaires étrangères » est lourde ou fausse.",
              "regle": "Le ministre des affaires étrangères : <b>der Außenminister</b>.",
              "ex": "Die Außenministerin traf ihren israelischen Amtskollegen.",
              "exfr": "La ministre des affaires étrangères a rencontré son homologue israélien.",
              "carte": {
                "fr": "le ministre des affaires étrangères",
                "en": "der Außenminister"
              }
            },
            {
              "re": [
                "dass (den|dem) israelischen außenminister"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "dass den israelischen Außenminister",
              "juste": "dass der israelische Außenminister",
              "test": "Außerdem stellte die EU klar, dass den israelischen Außenminister Jair Lapid zu einem der nächsten Treffen der Außenminister der 27 EU-Staaten eingeladen werde.",
              "pourquoi": "Au passif, celui qui est invité est le sujet de la phrase : il se met au nominatif, der israelische Außenminister. Den (accusatif) reprendrait la construction active « inviter quelqu'un ».",
              "regle": "Sujet d'un verbe au passif : <b>nominatif</b> (der Minister wird eingeladen).",
              "ex": "Der Botschafter wurde ins Ministerium einbestellt.",
              "exfr": "L'ambassadeur a été convoqué au ministère.",
              "lecon": {
                "n": 24,
                "ancre": "s1",
                "titre": "L'action vue du côté de l'objet"
              },
              "carte": {
                "fr": "il est invité (sujet)",
                "en": "der Minister wird eingeladen"
              }
            }
          ]
        },
        {
          "fr": "serait invité à participer",
          "en": "eingeladen werde",
          "pts": 1,
          "pourquoi": "Être invité : le passif avec werden (eingeladen werden). Au discours rapporté, le subjonctif I werde (ou le conditionnel würde) rend le « serait » français ; dans la subordonnée avec dass, le groupe verbal va à la fin. « À participer à » peut se dire zur Teilnahme an ou an … teilzunehmen, ou rester sous-entendu (zu einem Treffen eingeladen).",
          "ok": [
            "eingeladen (werde|wird|werden würde|würde|werden solle|werden soll|werden sollte|sei)",
            "(werde|wird|würde) ([a-z0-9]+ ){0,16}eingeladen"
          ],
          "fautes": [
            {
              "re": [
                "zu teilnehmen",
                "zu nehmen teil",
                "teil zu nehmen",
                "nehmen zu teil"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "zu teilnehmen",
              "juste": "teilzunehmen",
              "test": "Außerdem stellte die EU klar, dass der israelische Außenminister Jair Lapid eingeladen werde, an einem der nächsten Treffen der Außenminister der 27 EU-Staaten zu teilnehmen.",
              "pourquoi": "Teilnehmen est un verbe à particule séparable (teil-nehmen) : zu se glisse entre les deux, en un seul mot, teilzunehmen.",
              "regle": "Particule séparable + zu : <b>teilzunehmen</b>, en un mot.",
              "ex": "Er hat keine Zeit, an der Sitzung teilzunehmen.",
              "exfr": "Il n'a pas le temps de participer à la réunion.",
              "lecon": {
                "n": 23,
                "ancre": "s2",
                "titre": "La place de zu"
              },
              "carte": {
                "fr": "participer (avec zu)",
                "en": "teilzunehmen"
              }
            },
            {
              "re": [
                "dass( [a-z0-9]+){1,8} (werde|wird|würde|wurde|sei|ist) (zu|eingeladen)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "dass … Lapid werde eingeladen",
              "juste": "dass … Lapid eingeladen werde",
              "test": "Außerdem stellte die EU klar, dass der israelische Außenminister Jair Lapid werde zu einem der nächsten Treffen der Außenminister der 27 EU-Staaten eingeladen.",
              "pourquoi": "Dans une subordonnée avec dass, le verbe conjugué part tout à la fin, après le participe : dass … eingeladen werde. Sans dass, au discours indirect, on garde l'ordre de la principale : Lapid werde … eingeladen.",
              "regle": "Après <b>dass</b> : participe puis <b>verbe conjugué à la fin</b> (eingeladen werde).",
              "ex": "Sie sagt, dass sie eingeladen worden ist.",
              "exfr": "Elle dit qu'elle a été invitée.",
              "lecon": {
                "n": 20,
                "ancre": "s3",
                "titre": "L'ordre des verbes à la fin"
              },
              "carte": {
                "fr": "qu'il serait invité",
                "en": "dass er eingeladen werde"
              }
            },
            {
              "re": [
                "invitiert",
                "invitieren",
                "invitiere"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "invitiert",
              "juste": "eingeladen",
              "test": "Außerdem stellte die EU klar, dass der israelische Außenminister Jair Lapid zu einem der nächsten Treffen der Außenminister der 27 EU-Staaten invitiert werde.",
              "pourquoi": "Invitieren n'existe pas en allemand : c'est un mot fabriqué sur le français. Inviter quelqu'un : jemanden einladen (participe eingeladen).",
              "regle": "Inviter : <b>einladen</b> (participe eingeladen).",
              "ex": "Wir haben alle Nachbarn eingeladen.",
              "exfr": "Nous avons invité tous les voisins.",
              "carte": {
                "fr": "inviter qqn",
                "en": "jemanden einladen"
              }
            }
          ]
        },
        {
          "fr": "à une prochaine réunion des chefs de la diplomatie des Vingt-Sept",
          "en": "zu einem der nächsten Treffen der Außenminister der 27 EU-Staaten",
          "pts": 1.25,
          "pourquoi": "Une prochaine réunion : einem der nächsten Treffen (« l'une des prochaines réunions »), au datif après zu ou an. Les chefs de la diplomatie : simplement die Außenminister (ou die Chefdiplomaten). Les Vingt-Sept : die 27 EU-Staaten, ou die EU-Außenminister.",
          "ok": [
            "(zu|an|bei|zur teilnahme an) (einem|einer|dem|der) (der )?(nächsten|kommenden|bevorstehenden|anstehenden|baldigen) (treffen|sitzung|sitzungen|zusammenkunft|tagung|tagungen|ratstagung|ratstagungen) (der eu (außenminister|chefdiplomaten)( der 27 (mitgliedstaaten|mitgliedsstaaten|staaten|länder))?|der (außenminister|chefdiplomaten) der (27|eu 27|eu|27 eu staaten|27 (eu )?(mitgliedstaaten|mitgliedsstaaten|staaten|länder))|der (außenminister|chefdiplomaten) aller 27 (eu )?(mitgliedstaaten|mitgliedsstaaten|staaten|länder)|der 27 (eu )?(außenminister|chefdiplomaten))"
          ],
          "fautes": [
            {
              "re": [
                "(chefs|chef) der diplomatie",
                "diplomatiechefs",
                "chefs von der diplomatie"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "die Chefs der Diplomatie",
              "juste": "die Außenminister",
              "test": "Außerdem stellte die EU klar, dass der israelische Außenminister Jair Lapid zu einem der nächsten Treffen der Chefs der Diplomatie der 27 EU-Staaten eingeladen werde.",
              "pourquoi": "« Les chefs de la diplomatie » est une façon française d'éviter la répétition de « ministres des affaires étrangères ». L'allemand dit die Außenminister, ou die Chefdiplomaten en un mot ; die Chefs der Diplomatie ne se dit pas.",
              "regle": "Les chefs de la diplomatie : <b>die Außenminister</b>, die Chefdiplomaten.",
              "ex": "Die Außenminister der G7 trafen sich in Kyoto.",
              "exfr": "Les chefs de la diplomatie du G7 se sont réunis à Kyoto.",
              "carte": {
                "fr": "les chefs de la diplomatie",
                "en": "die Außenminister, die Chefdiplomaten"
              }
            },
            {
              "re": [
                "(einem|einer) der (nächsten|kommenden|bevorstehenden|anstehenden) (treffen|sitzung|sitzungen|zusammenkunft|tagung|tagungen|ratstagung|ratstagungen) (eingeladen|teilzunehmen)"
              ],
              "type": "oubli",
              "pts": 0.75,
              "faux": "zu einem der nächsten Treffen eingeladen",
              "juste": "zu einem der nächsten Treffen der Außenminister der 27 EU-Staaten eingeladen",
              "test": "Außerdem stellte die EU klar, dass der israelische Außenminister Jair Lapid zu einem der nächsten Treffen eingeladen werde.",
              "pourquoi": "La réunion n'est pas n'importe laquelle : c'est celle des ministres des affaires étrangères des Vingt-Sept, et c'est ce qui fait l'information. Sans ce complément, le lecteur ne sait pas qui invite Lapid.",
              "regle": "Les chefs de la diplomatie des Vingt-Sept : <b>die Außenminister der 27 EU-Staaten</b> (die EU-Außenminister).",
              "ex": "Die EU-Außenminister treffen sich jeden Monat in Brüssel.",
              "exfr": "Les ministres des affaires étrangères de l'UE se réunissent chaque mois à Bruxelles.",
              "carte": {
                "fr": "les Vingt-Sept",
                "en": "die 27 EU-Staaten"
              }
            },
            {
              "re": [
                "(zu|an|bei) (einen|ein|eine) (der )?(nächsten|kommenden|bevorstehenden|anstehenden)",
                "an (einen|ein|eine) (der )?(nächsten|kommenden) (treffen|sitzung|sitzungen|zusammenkunft|tagung|tagungen|ratstagung|ratstagungen)( [a-z0-9]+){0,8} teilzunehmen"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "zu einen der nächsten Treffen",
              "juste": "zu einem der nächsten Treffen",
              "test": "Außerdem stellte die EU klar, dass der israelische Außenminister Jair Lapid zu einen der nächsten Treffen der Außenminister der 27 EU-Staaten eingeladen werde.",
              "pourquoi": "Zu gouverne toujours le datif, et an, avec teilnehmen, aussi (an einer Sitzung teilnehmen) : einem pour das Treffen, einer pour die Sitzung.",
              "regle": "<b>zu</b> + datif ; <b>an etwas (D) teilnehmen</b>.",
              "ex": "Sie nahm an einem Treffen in Brüssel teil.",
              "exfr": "Elle a participé à une réunion à Bruxelles.",
              "lecon": {
                "n": 13,
                "ancre": "emplois",
                "titre": "Verbes + préposition + datif"
              },
              "carte": {
                "fr": "participer à une réunion",
                "en": "an einem Treffen teilnehmen"
              }
            },
            {
              "re": [
                "(einem|einer) (der )?nächste (treffen|sitzung|sitzungen|zusammenkunft|tagung|tagungen|ratstagung|ratstagungen)",
                "einem nächsten (treffen|sitzung|sitzungen|zusammenkunft|tagung|tagungen|ratstagung|ratstagungen)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "zu einem der nächste Treffen",
              "juste": "zu einem der nächsten Treffen",
              "test": "Außerdem stellte die EU klar, dass der israelische Außenminister Jair Lapid zu einem der nächste Treffen der Außenminister der 27 EU-Staaten eingeladen werde.",
              "pourquoi": "« Une prochaine réunion » veut dire l'une des réunions à venir : einem der nächsten Treffen. Après der (génitif pluriel), l'adjectif prend -en : der nächsten Treffen.",
              "regle": "L'une des prochaines réunions : <b>eines der nächsten Treffen</b> (datif : einem der nächsten).",
              "ex": "Das ist eines der größten Probleme.",
              "exfr": "C'est l'un des plus grands problèmes.",
              "lecon": {
                "n": 11,
                "ancre": "structures",
                "titre": "Après der, dieser, jeder : -e ou -en"
              },
              "carte": {
                "fr": "l'une des prochaines réunions",
                "en": "eines der nächsten Treffen"
              }
            }
          ]
        }
      ],
      "langue": "allemand"
    }
  ],
  "difficulte": {
    "note": 4
  },
  "image": {
    "src": "flashcards/themes/images/2026-12-24-ue-israel.webp",
    "alt": "Une femme et un homme se serrent la main entre deux pupitres, devant un écran bleu où l'on lit « State of Israel, Ministry of Foreign Affairs »",
    "legende": "Kaja Kallas et Yaïr Lapid se serrent la main au ministère israélien des affaires étrangères.",
    "credit": "Amir Cohen / Reuters, via Le Monde"
  }
};
