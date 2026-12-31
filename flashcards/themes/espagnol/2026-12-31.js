/* Thème 0 d'espagnol, 31 décembre 2026 (voir CLAUDE.md, « Thème du jour »).
   Phrases prises par Claude dans franceinfo, « En Espagne, le chef de la droite, Alberto Nuñez Feijoo, chargé de former un gouvernement »
   (29 décembre 2026), mot pour mot ; phrase 5 raccourcie à la fin (« chambre basse du Parlement espagnol »).
   ((…)) = mot d'une carte du paquet ; [[…]] = mot difficile (aides, dans l'ordre). */
window.ECG_THEMES_DONNEES = window.ECG_THEMES_DONNEES || {};
window.ECG_THEMES_DONNEES["espagnol/2026-12-31"] = {
  "langue": "espagnol",
  "date": "2026-12-31",
  "titre": "Espagne : Feijóo chargé de former un gouvernement",
  "source": {
    "media": "franceinfo",
    "titre": "En Espagne, le chef de la droite, Alberto Nuñez Feijoo, chargé de former un gouvernement",
    "date": "29 décembre 2026",
    "url": "https://www.franceinfo.fr/monde/espagne/en-espagne-le-chef-de-la-droite-alberto-nunez-feijoo-charge-de-former-un-gouvernement_8348765.html"
  },
  "difficulte": {
    "note": 3
  },
  "image": {
    "src": "actualites/es/images/espagne-felipe-vi-consultations-investiture-feijoo-2026.webp",
    "alt": "Le roi Felipe VI, barbe grise, costume sombre et cravate violette, debout devant un mur vert foncé",
    "legende": "Le roi d'Espagne Felipe VI, image d'illustration."
  },
  "phrases": [
    {
      "fr": "Un mois après la victoire aux [[législatives]] du Parti populaire (PP), le roi d'Espagne Felipe VI [[a chargé]], mardi 29 décembre, le conservateur Alberto Nuñez Feijoo de former un gouvernement.",
      "cartes": [],
      "aides": [
        {
          "fr": "les (élections) législatives",
          "en": "las (elecciones) legislativas"
        },
        {
          "fr": "charger quelqu'un de",
          "en": "encargar a alguien (que + subjonctif)"
        }
      ],
      "proposition": "Un mes después de la victoria del Partido Popular (PP) en las elecciones legislativas, el rey de España, Felipe VI, encargó el martes 29 de diciembre al conservador Alberto Núñez Feijóo que formara gobierno.",
      "autres": [
        "Un mes después del triunfo del Partido Popular (PP) en las legislativas, el rey Felipe VI ha encargado este martes 29 de diciembre al conservador Alberto Núñez Feijóo formar gobierno."
      ],
      "tests": [
        "Un mes tras la victoria en las legislativas del Partido Popular, el martes 29 de diciembre el rey de España Felipe VI encargó al conservador Alberto Nuñez Feijoo formar un gobierno.",
        "El martes 29 de diciembre, un mes después de que el Partido Popular ganara las elecciones generales, el rey de España, Felipe VI, confió al conservador Alberto Núñez Feijoo la tarea de formar gobierno.",
        "Un mes después de la victoria del PP en las elecciones, el rey de España Felipe VI pidió el martes 29 de diciembre al conservador Alberto Nuñez Feijóo que forme un gobierno."
      ],
      "morceaux": [
        {
          "fr": "Un mois après la victoire",
          "en": "Un mes después de la victoria",
          "pts": 0.75,
          "pourquoi": "Après devant un nom : después de, avec de (contracté en del devant el). Tras, plus soutenu, s'emploie seul : tras la victoria.",
          "ok": [
            "(un|1) mes (despues de|tras) (la victoria|haber ganado|la gran victoria)",
            "(un|1) mes (despues del|tras el) (triunfo|exito)",
            "(un|1) mes despues de que"
          ],
          "fautes": [
            {
              "re": [
                "despues (la|el) (victoria|triunfo)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "después la victoria",
              "juste": "después de la victoria",
              "pourquoi": "Después est un adverbe : il lui faut de pour introduire un nom (después de la victoria). Sans de, on emploie tras.",
              "regle": "Après + nom : <b>después de</b> ou <b>tras</b>.",
              "ex": "Después de las elecciones, empezaron las negociaciones.",
              "exfr": "Après les élections, les négociations ont commencé.",
              "carte": {
                "fr": "après la victoire",
                "en": "después de la victoria, tras la victoria"
              },
              "test": "Un mes después la victoria del Partido Popular (PP) en las elecciones legislativas, el rey de España, Felipe VI, encargó el martes 29 de diciembre al conservador Alberto Núñez Feijóo que formara gobierno."
            },
            {
              "re": [
                "mes (apres|desde|atras)"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "un mes desde",
              "juste": "un mes después de",
              "pourquoi": "Desde donne un point de départ (« depuis »). Pour situer un fait un mois plus tard : un mes después de, ou un mes tras.",
              "regle": "Depuis : desde ; <b>après : después de, tras</b>.",
              "ex": "Un año después del voto, nada ha cambiado.",
              "exfr": "Un an après le vote, rien n'a changé.",
              "carte": {
                "fr": "un mois après",
                "en": "un mes después de"
              },
              "test": "Un mes desde la victoria del Partido Popular (PP) en las elecciones legislativas, el rey de España, Felipe VI, encargó el martes 29 de diciembre al conservador Alberto Núñez Feijóo que formara gobierno."
            }
          ]
        },
        {
          "fr": "aux législatives du Parti populaire (PP)",
          "en": "del Partido Popular (PP) en las elecciones legislativas",
          "pts": 1,
          "pourquoi": "Gagner à une élection : ganar en las elecciones, donc la victoria en las legislativas. De + el se contracte : del Partido Popular.",
          "ok": [
            "(del|el|de el) (partido popular( pp)?|pp) en (las |unas )?(elecciones )?(legislativas|generales|elecciones|parlamentarias)",
            "(victoria|triunfo) electoral del (partido popular( pp)?|pp)",
            "en (las |unas )?(elecciones )?(legislativas|generales|elecciones|parlamentarias) del (partido popular( pp)?|pp)",
            "el (partido popular( pp)?|pp) (ganara|ganase|gano|venciera en|venciese en|gane) (en )?las (elecciones )?(legislativas|generales|elecciones|parlamentarias)"
          ],
          "fautes": [
            {
              "re": [
                "(victoria|triunfo|pp|popular) a (las )?(elecciones )?(legislativas|generales|elecciones|parlamentarias)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "victoria a las legislativas",
              "juste": "victoria en las legislativas",
              "pourquoi": "« Aux » législatives ne se traduit pas par a : l'espagnol situe la victoire dans l'élection, donc en : ganar en las elecciones.",
              "regle": "Une victoire à : una victoria <b>en</b>.",
              "ex": "El partido fracasó en las municipales.",
              "exfr": "Le parti a échoué aux municipales.",
              "carte": {
                "fr": "la victoire aux élections",
                "en": "la victoria en las elecciones"
              },
              "test": "Un mes después de la victoria del Partido Popular (PP) a las elecciones legislativas, el rey de España, Felipe VI, encargó el martes 29 de diciembre al conservador Alberto Núñez Feijóo que formara gobierno."
            },
            {
              "re": [
                "de el (partido|pp)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "de el Partido",
              "juste": "del Partido",
              "pourquoi": "De + el se contracte toujours en del, comme a + el en al. Seule exception : l'article d'un nom propre (de El Salvador).",
              "regle": "de + el = <b>del</b>.",
              "ex": "El líder del partido habló ayer.",
              "exfr": "Le chef du parti a parlé hier.",
              "carte": {
                "fr": "du parti",
                "en": "del partido"
              },
              "test": "Un mes después de la victoria de el Partido Popular (PP) en las elecciones legislativas, el rey de España, Felipe VI, encargó el martes 29 de diciembre al conservador Alberto Núñez Feijóo que formara gobierno."
            }
          ]
        },
        {
          "fr": "le roi d'Espagne Felipe VI a chargé",
          "en": "el rey de España, Felipe VI, encargó",
          "pts": 0.75,
          "pourquoi": "Charger quelqu'un d'une mission : encargar (algo a alguien). Fait daté : passé simple, encargó ; le passé composé (ha encargado) convient pour un fait du jour.",
          "ok": [
            "(el rey|el monarca|felipe (vi|6|sexto))( [a-z0-9]+){0,12} (encargo|ha encargado|encomendo|ha encomendado|pidio|ha pedido|confio|ha confiado|designo|ha designado)"
          ],
          "fautes": [
            {
              "re": [
                "(ha cargado|cargo|cargaba|ha cargo)"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "cargó",
              "juste": "encargó",
              "pourquoi": "Cargar veut dire charger un camion, une arme ou une batterie. Confier une mission à quelqu'un, c'est encargar, avec le préfixe en-.",
              "regle": "Charger quelqu'un de : <b>encargar</b> ; charger un camion : cargar.",
              "ex": "El ministro encargó un informe a un experto.",
              "exfr": "Le ministre a chargé un expert de rédiger un rapport.",
              "carte": {
                "fr": "charger quelqu'un de",
                "en": "encargar a alguien"
              },
              "test": "Un mes después de la victoria del Partido Popular (PP) en las elecciones legislativas, el rey de España, Felipe VI, cargó el martes 29 de diciembre al conservador Alberto Núñez Feijóo que formara gobierno."
            },
            {
              "re": [
                "(encargaba|encomendaba|pedia)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "encargaba",
              "juste": "encargó",
              "pourquoi": "L'imparfait décrit un décor ou une habitude. La décision du roi est un événement daté, terminé : passé simple, encargó.",
              "regle": "Fait daté et terminé : <b>passé simple</b>.",
              "ex": "El rey recibió a los partidos el lunes.",
              "exfr": "Le roi a reçu les partis lundi.",
              "lecon": {
                "n": 10,
                "ancre": "emplois",
                "titre": "Quand employer le passé simple ?"
              },
              "carte": {
                "fr": "il a chargé",
                "en": "encargó"
              },
              "test": "Un mes después de la victoria del Partido Popular (PP) en las elecciones legislativas, el rey de España, Felipe VI, encargaba el martes 29 de diciembre al conservador Alberto Núñez Feijóo que formara gobierno."
            }
          ]
        },
        {
          "fr": "mardi 29 décembre",
          "en": "el martes 29 de diciembre",
          "pts": 0.5,
          "pourquoi": "Le jour prend l'article el (el martes), et le mois est introduit par de : el martes 29 de diciembre. Jours et mois en minuscules.",
          "ok": [
            "(el|este|el pasado|del|el dia) (martes|martes dia) 29 de diciembre"
          ],
          "fautes": [
            {
              "re": [
                "(vi|encargo|encargado|encomendo|encomendado|espana|conservador|en|pidio) martes"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "encargó martes",
              "juste": "encargó el martes",
              "pourquoi": "En espagnol, un jour de la semaine se présente avec l'article : el martes (mardi), los martes (le mardi). Ni sans article, ni avec en.",
              "regle": "Mardi (dernier ou prochain) : <b>el martes</b>.",
              "ex": "El debate empieza el lunes.",
              "exfr": "Le débat commence lundi.",
              "carte": {
                "fr": "mardi",
                "en": "el martes"
              },
              "test": "Un mes después de la victoria del Partido Popular (PP) en las elecciones legislativas, el rey de España, Felipe VI, encargó martes 29 de diciembre al conservador Alberto Núñez Feijóo que formara gobierno."
            },
            {
              "re": [
                "29 diciembre"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "29 diciembre",
              "juste": "29 de diciembre",
              "pourquoi": "Dans une date, de relie le jour, le mois et l'année : 29 de diciembre de 2026.",
              "regle": "Date : 29 <b>de</b> diciembre <b>de</b> 2026.",
              "ex": "La ley entró en vigor el 1 de enero.",
              "exfr": "La loi est entrée en vigueur le 1er janvier.",
              "carte": {
                "fr": "le 29 décembre",
                "en": "el 29 de diciembre"
              },
              "test": "Un mes después de la victoria del Partido Popular (PP) en las elecciones legislativas, el rey de España, Felipe VI, encargó el martes 29 diciembre al conservador Alberto Núñez Feijóo que formara gobierno."
            }
          ]
        },
        {
          "fr": "le conservateur Alberto Nuñez Feijoo de former un gouvernement",
          "en": "al conservador Alberto Núñez Feijóo que formara gobierno",
          "pts": 1,
          "pourquoi": "Complément de personne : a obligatoire (al conservador). Encargar a alguien que + subjonctif (que formara) ou l'infinitif seul. Formar gobierno se dit sans article.",
          "ok": [
            "(al|a el|del|el) ((politico|lider|dirigente|candidato) )?conservador alberto nunez feijoo (que )?(forme|formara|formase|formar|constituya|constituyera)( a)? (un |el |un nuevo |nuevo |su )?gobierno",
            "(al|a el) ((politico|lider|dirigente|candidato) )?conservador alberto nunez feijoo (la (tarea|mision|responsabilidad|labor) de formar|(la )?formacion de|para (que forme|que formara|formar)) (un |el |un nuevo |nuevo |del )?gobierno",
            "(formar|que forme|que formara|la formacion de|la tarea de formar) (un |el |nuevo |un nuevo |del )?gobierno al ((politico|lider|dirigente|candidato) )?conservador alberto nunez feijoo"
          ],
          "fautes": [
            {
              "re": [
                "(diciembre|encargo|encargado|encomendo|encomendado|confio|pidio) el conservador"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "encargó el conservador",
              "juste": "encargó al conservador",
              "pourquoi": "Encargar et pedir se construisent avec a devant la personne : encargar algo a alguien. Avec el conservador, Feijóo deviendrait le sujet, celui qui donne l'ordre.",
              "regle": "Personne complément : <b>a</b> (a + el = al).",
              "ex": "El rey recibió al líder socialista.",
              "exfr": "Le roi a reçu le dirigeant socialiste.",
              "carte": {
                "fr": "charger le conservateur de",
                "en": "encargar al conservador que"
              },
              "test": "Un mes después de la victoria del Partido Popular (PP) en las elecciones legislativas, el rey de España, Felipe VI, encargó el martes 29 de diciembre el conservador Alberto Núñez Feijóo que formara gobierno."
            },
            {
              "re": [
                "feijoo (de|a) (formar|forme|formara)"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "Feijóo de formar",
              "juste": "Feijóo que formara",
              "pourquoi": "« Charger quelqu'un de faire » : encargar a alguien que haga algo, ou l'infinitif sans préposition. De calque le français.",
              "regle": "encargar a alguien <b>que + subjonctif</b>.",
              "ex": "Le encargaron que negociara con Vox.",
              "exfr": "On l'a chargé de négocier avec Vox.",
              "lecon": {
                "n": 18,
                "ancre": "emplois",
                "titre": "Quand employer le subjonctif ?"
              },
              "carte": {
                "fr": "former un gouvernement",
                "en": "formar gobierno"
              },
              "test": "Un mes después de la victoria del Partido Popular (PP) en las elecciones legislativas, el rey de España, Felipe VI, encargó el martes 29 de diciembre al conservador Alberto Núñez Feijóo de formar gobierno."
            },
            {
              "re": [
                "gouvern\\w+|govern\\w+|gobernamiento"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "governo",
              "juste": "gobierno",
              "pourquoi": "Gouvernement se dit gobierno, avec un b et la diphtongue ie, comme dans gobierna (il gouverne).",
              "regle": "Le gouvernement : <b>el gobierno</b>.",
              "ex": "El nuevo gobierno tendrá quince ministros.",
              "exfr": "Le nouveau gouvernement aura quinze ministres.",
              "carte": {
                "fr": "le gouvernement",
                "en": "el gobierno"
              },
              "test": "Un mes después de la victoria del Partido Popular (PP) en las elecciones legislativas, el rey de España, Felipe VI, encargó el martes 29 de diciembre al conservador Alberto Núñez Feijóo que formara governo."
            }
          ]
        }
      ]
    },
    {
      "fr": "Il devra [[s'appuyer sur]] le parti d'extrême droite Vox pour ((disposer d'))une majorité.",
      "cartes": [
        {
          "id": "9c309f21f6",
          "fr": "disposer de, compter sur",
          "en": "contar con",
          "re": "contar con"
        }
      ],
      "aides": [
        {
          "fr": "s'appuyer sur",
          "en": "apoyarse en"
        }
      ],
      "proposition": "Tendrá que apoyarse en el partido de extrema derecha Vox para contar con una mayoría.",
      "autres": [
        "Deberá apoyarse en el partido ultraderechista Vox para disponer de mayoría."
      ],
      "tests": [
        "Tendrá que buscar el apoyo del partido de ultraderecha Vox para tener una mayoría.",
        "Necesitará apoyarse en Vox, el partido de extrema derecha, para lograr una mayoría.",
        "Habrá de recurrir al partido de extrema derecha Vox para obtener la mayoría.",
        "Para conseguir una mayoría, tendrá que contar con el apoyo de la formación de extrema derecha Vox."
      ],
      "morceaux": [
        {
          "fr": "Il devra",
          "en": "Tendrá que",
          "pts": 1,
          "pourquoi": "Obligation au futur : tendrá que + infinitif (tener que), ou deberá. Le radical de tener change au futur : tendr-.",
          "ok": [
            "(tendra que|debera|necesitara|habra de|se vera obligado a|estara obligado a|tendra necesidad de)"
          ],
          "fautes": [
            {
              "re": [
                "(debra|devra|devera|tenera( que)?|tenerá que)"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "tenerá que",
              "juste": "tendrá que",
              "pourquoi": "Tener est irrégulier au futur : le e tombe et un d apparaît, tendrá. Deber, lui, est régulier : deberá, avec tout l'infinitif.",
              "regle": "tener → <b>tendrá</b> ; deber → <b>deberá</b>.",
              "ex": "Tendrán que negociar en enero.",
              "exfr": "Ils devront négocier en janvier.",
              "lecon": {
                "n": 13,
                "ancre": "irregulares",
                "titre": "Les verbes irréguliers au futur"
              },
              "carte": {
                "fr": "il devra",
                "en": "tendrá que, deberá"
              },
              "test": "Tenerá que apoyarse en el partido de extrema derecha Vox para contar con una mayoría."
            },
            {
              "re": [
                "tendra (de |a )?(apoyarse|apoyar|buscar|contar|recurrir)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "tendrá apoyarse",
              "juste": "tendrá que apoyarse",
              "pourquoi": "L'obligation personnelle se dit tener que + infinitif : sans que, tener veut seulement dire « posséder ».",
              "regle": "Devoir : <b>tener que</b> + infinitif.",
              "ex": "Tendremos que votar otra vez.",
              "exfr": "Nous devrons voter à nouveau.",
              "lecon": {
                "n": 7,
                "ancre": "structures",
                "titre": "L'obligation : structures"
              },
              "carte": {
                "fr": "devoir (obligation)",
                "en": "tener que + infinitif"
              },
              "test": "Tendrá apoyarse en el partido de extrema derecha Vox para contar con una mayoría."
            },
            {
              "re": [
                "(debe|tiene que|debia|tenia que|deberia|tendria que)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "tiene que",
              "juste": "tendrá que",
              "pourquoi": "« Devra » est un futur : tendrá que ou deberá. Tiene que dirait « il doit », et tendría que « il devrait ».",
              "regle": "-ra : <b>futur</b> (tendrá que).",
              "ex": "El rey tendrá que consultar a los partidos.",
              "exfr": "Le roi devra consulter les partis.",
              "lecon": {
                "n": 13,
                "ancre": "emplois",
                "titre": "Quand employer le futur ?"
              },
              "carte": {
                "fr": "il devra",
                "en": "tendrá que"
              },
              "test": "Tiene que apoyarse en el partido de extrema derecha Vox para contar con una mayoría."
            }
          ]
        },
        {
          "fr": "s'appuyer sur le parti",
          "en": "apoyarse en el partido",
          "pts": 1,
          "pourquoi": "S'appuyer sur : apoyarse en. La préposition est en, comme dans basarse en ou confiar en.",
          "ok": [
            "((apoyarse|basarse|respaldarse|sustentarse) en|(buscar|contar con|tener|obtener|conseguir|recabar|lograr) (el )?(apoyo|respaldo) (del|de)|recurrir (a|al))( [a-z]+)?"
          ],
          "fautes": [
            {
              "re": [
                "(apoyarse|basarse) (sobre|a|al|por|con)"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "apoyarse sobre",
              "juste": "apoyarse en",
              "pourquoi": "Apoyarse se construit avec en : apoyarse en un aliado. Sobre décrit une position physique (sobre la mesa).",
              "regle": "S'appuyer sur : <b>apoyarse en</b>.",
              "ex": "El gobierno se apoya en dos partidos.",
              "exfr": "Le gouvernement s'appuie sur deux partis.",
              "carte": {
                "fr": "s'appuyer sur",
                "en": "apoyarse en"
              },
              "test": "Tendrá que apoyarse sobre el partido de extrema derecha Vox para contar con una mayoría."
            },
            {
              "re": [
                "(tendra que|debera|necesitara) (apoyar|apoyer|apuyar\\w*)"
              ],
              "type": "contresens",
              "pts": 0.5,
              "faux": "apoyar en",
              "juste": "apoyarse en",
              "pourquoi": "Sans se, apoyar veut dire « soutenir » : c'est lui qui soutiendrait Vox. S'appuyer sur est pronominal : apoyarse en.",
              "regle": "apoyar : soutenir ; <b>apoyarse en</b> : s'appuyer sur.",
              "ex": "Vox apoyará al candidato.",
              "exfr": "Vox soutiendra le candidat.",
              "carte": {
                "fr": "soutenir",
                "en": "apoyar"
              },
              "test": "Tendrá que apoyar en el partido de extrema derecha Vox para contar con una mayoría."
            }
          ]
        },
        {
          "fr": "d'extrême droite Vox",
          "en": "de extrema derecha Vox",
          "pts": 1,
          "pourquoi": "Extrême droite : la extrema derecha, ou ultraderecha ; l'adjectif est ultraderechista. Droite, en politique : derecha, féminin.",
          "ok": [
            "(partido|formacion|partido politico|vox)( (el|un|la))?( (partido|formacion))? ((de la |de )?(extrema derecha|ultraderecha)|ultraderechista|ultra)( vox)?"
          ],
          "fautes": [
            {
              "re": [
                "extrem\\w* (derecho|droit\\w*|dereche|direit\\w*)|extremo derecha|extremado derecha"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "extremo derecho",
              "juste": "extrema derecha",
              "pourquoi": "La droite politique est un nom féminin, la derecha, et l'adjectif s'accorde : la extrema derecha. Derecho, au masculin, veut dire « le droit ».",
              "regle": "La droite : <b>la derecha</b> ; le droit : el derecho.",
              "ex": "La extrema derecha ha crecido en Europa.",
              "exfr": "L'extrême droite a progressé en Europe.",
              "carte": {
                "fr": "l'extrême droite",
                "en": "la extrema derecha, la ultraderecha"
              },
              "test": "Tendrá que apoyarse en el partido de extremo derecho Vox para contar con una mayoría."
            }
          ]
        },
        {
          "fr": "pour disposer d'une majorité",
          "en": "para contar con una mayoría",
          "pts": 1,
          "pourquoi": "But : para + infinitif. Disposer de : contar con ou disponer de. Majorité : mayoría, avec un y et un accent.",
          "ok": [
            "para (poder )?(contar con|disponer de|tener|lograr|conseguir|obtener|alcanzar|reunir|sumar|gozar de) (una |la )?mayoria"
          ],
          "fautes": [
            {
              "re": [
                "por (poder )?(contar|disponer|tener|lograr|conseguir|obtener|alcanzar)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "por contar con",
              "juste": "para contar con",
              "pourquoi": "Le but se marque par para + infinitif. Por + infinitif donne la cause : « pour avoir » fait quelque chose.",
              "regle": "But : <b>para</b> ; cause : por.",
              "ex": "Negocian para formar gobierno.",
              "exfr": "Ils négocient pour former un gouvernement.",
              "carte": {
                "fr": "pour (but)",
                "en": "para + infinitif"
              },
              "test": "Tendrá que apoyarse en el partido de extrema derecha Vox por contar con una mayoría."
            },
            {
              "re": [
                "majorit\\w*|majoria\\w*|mayorit\\w*|mayoridad"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "majoridad",
              "juste": "mayoría",
              "pourquoi": "La majorité au Parlement est la mayoría (de mayor, « plus grand »). Majorité légale (18 ans) : la mayoría de edad.",
              "regle": "La majorité : <b>la mayoría</b>.",
              "ex": "El PP no tiene mayoría absoluta.",
              "exfr": "Le PP n'a pas la majorité absolue.",
              "carte": {
                "fr": "une majorité",
                "en": "una mayoría"
              },
              "test": "Tendrá que apoyarse en el partido de extrema derecha Vox para contar con una majoridad."
            },
            {
              "re": [
                "disponer (una|la|mayoria)|contar (una|la) mayoria"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "contar una mayoría",
              "juste": "contar con una mayoría",
              "pourquoi": "Sans con, contar veut dire « compter » ou « raconter ». Disposer de : contar con, ou disponer de.",
              "regle": "Disposer de : <b>contar con</b>, disponer de.",
              "ex": "El partido cuenta con 150 diputados.",
              "exfr": "Le parti dispose de 150 députés.",
              "carte": {
                "fr": "disposer de",
                "en": "contar con, disponer de"
              },
              "test": "Tendrá que apoyarse en el partido de extrema derecha Vox para contar una mayoría."
            }
          ]
        }
      ]
    },
    {
      "fr": "Les négociations entre le PP et Vox [[portent actuellement sur]] l'[[élaboration]] d'un programme commun.",
      "cartes": [],
      "aides": [
        {
          "fr": "porter sur (un sujet)",
          "en": "centrarse en, versar sobre"
        },
        {
          "fr": "l'élaboration",
          "en": "la elaboración"
        }
      ],
      "proposition": "Las negociaciones entre el PP y Vox se centran actualmente en la elaboración de un programa común.",
      "autres": [
        "En la actualidad, las negociaciones entre el PP y Vox giran en torno a la elaboración de un programa conjunto."
      ],
      "tests": [
        "Las conversaciones entre el Partido Popular y Vox versan actualmente sobre la redacción de un programa común.",
        "Actualmente las negociaciones entre el PP y Vox se centran en elaborar un programa compartido.",
        "En estos momentos, las negociaciones del PP con Vox tratan de la preparación de un programa de gobierno común."
      ],
      "morceaux": [
        {
          "fr": "Les négociations entre le PP et Vox",
          "en": "Las negociaciones entre el PP y Vox",
          "pts": 1,
          "pourquoi": "Mot en -tion : -ción, féminin, pluriel en -ciones (sans accent) : las negociaciones. « Et » : y.",
          "ok": [
            "las (negociaciones|conversaciones|discusiones) (entre (el )?(partido popular( pp)?|pp) y (el partido )?vox|(del|de) (partido popular( pp)?|pp) (y|con) vox)"
          ],
          "fautes": [
            {
              "re": [
                "negociation|negociationes|negociations|negociation\\w*|negotiacion\\w*|negocations|negotiation\\w*|negociasion\\w*"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "negociationes",
              "juste": "negociaciones",
              "pourquoi": "Le français -tion devient -ción en espagnol, avec un c : la negociación, las negociaciones. Au pluriel, l'accent disparaît.",
              "regle": "-tion → <b>-ción</b>, pluriel -ciones.",
              "ex": "La negociación ha fracasado.",
              "exfr": "La négociation a échoué.",
              "carte": {
                "fr": "les négociations",
                "en": "las negociaciones"
              },
              "test": "Las negociationes entre el PP y Vox se centran actualmente en la elaboración de un programa común."
            },
            {
              "re": [
                "(pp|popular) (e|et|i) vox"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "PP e Vox",
              "juste": "PP y Vox",
              "pourquoi": "« Et » se dit y. Il ne devient e que devant un mot qui commence par le son i : Francia e Italia. Devant Vox, on garde y.",
              "regle": "y ; <b>e</b> seulement devant i- ou hi-.",
              "ex": "PP y Vox negocian; España e Italia esperan.",
              "exfr": "PP et Vox négocient ; l'Espagne et l'Italie attendent.",
              "carte": {
                "fr": "et (devant i-)",
                "en": "e"
              },
              "test": "Las negociaciones entre el PP e Vox se centran actualmente en la elaboración de un programa común."
            }
          ]
        },
        {
          "fr": "portent … sur",
          "en": "se centran … en",
          "pts": 1.25,
          "pourquoi": "Porter sur un sujet : centrarse en, versar sobre, girar en torno a. Portar et llevar (« porter » un objet) ne conviennent pas.",
          "ok": [
            "se (centran|concentran|enfocan|focalizan|estan centrando|estan concentrando)( [a-z]+){0,3} en",
            "(versan|tratan|versan actualmente)( [a-z]+){0,3} (sobre|de|acerca de)",
            "giran( [a-z]+){0,3} (en torno a|alrededor de)",
            "se refieren( [a-z]+){0,3} a",
            "tienen( [a-z]+){0,3} (por objeto|como objeto)",
            "estan( [a-z]+){0,3} (centradas|concentradas|enfocadas)( [a-z]+){0,3} en"
          ],
          "fautes": [
            {
              "re": [
                "(portan|llevan|puertan)"
              ],
              "type": "gallicisme",
              "pts": 0.75,
              "faux": "portan sobre",
              "juste": "se centran en",
              "pourquoi": "Llevar et portar se disent d'un objet qu'on porte. Pour un sujet de discussion, l'espagnol dit centrarse en ou versar sobre.",
              "regle": "Porter sur (un sujet) : <b>centrarse en</b>, <b>versar sobre</b>.",
              "ex": "El debate versa sobre la inmigración.",
              "exfr": "Le débat porte sur l'immigration.",
              "carte": {
                "fr": "porter sur (un sujet)",
                "en": "centrarse en, versar sobre"
              },
              "test": "Las negociaciones entre el PP y Vox portan actualmente sobre la elaboración de un programa común."
            },
            {
              "re": [
                "(centran|concentran|enfocan)( [a-z]+){0,3} sobre"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "se centran sobre",
              "juste": "se centran en",
              "pourquoi": "Centrarse et concentrarse se construisent avec en. Sobre va avec versar : versar sobre.",
              "regle": "centrarse <b>en</b> ; versar <b>sobre</b>.",
              "ex": "El plan se centra en la vivienda.",
              "exfr": "Le plan est centré sur le logement.",
              "carte": {
                "fr": "se concentrer sur",
                "en": "centrarse en"
              },
              "test": "Las negociaciones entre el PP y Vox se centran actualmente sobre la elaboración de un programa común."
            }
          ]
        },
        {
          "fr": "actuellement",
          "en": "actualmente",
          "pts": 0.5,
          "pourquoi": "Actuellement : actualmente, ou en la actualidad, en estos momentos. L'adverbe se forme sur l'adjectif féminin + -mente.",
          "ok": [
            "(actualmente|en la actualidad|en estos momentos|en este momento|ahora|ahora mismo|hoy en dia|por ahora|de momento|por el momento|hoy)"
          ],
          "fautes": [
            {
              "re": [
                "actuelmente|actualament\\w*|actualemente|actualement|actuellement\\w*"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "actuelmente",
              "juste": "actualmente",
              "pourquoi": "L'adjectif est actual (et non actuel) ; on y ajoute -mente : actualmente.",
              "regle": "actual → <b>actualmente</b>.",
              "ex": "Actualmente gobierna Pedro Sánchez.",
              "exfr": "Actuellement, c'est Pedro Sánchez qui gouverne.",
              "carte": {
                "fr": "actuellement",
                "en": "actualmente, en la actualidad"
              },
              "test": "Las negociaciones entre el PP y Vox se centran actuelmente en la elaboración de un programa común."
            }
          ]
        },
        {
          "fr": "l'élaboration d'un programme commun",
          "en": "la elaboración de un programa común",
          "pts": 1.25,
          "pourquoi": "El programa est masculin malgré son -a (mot d'origine grecque, comme el problema). Commun : común, avec accent, ou conjunto.",
          "ok": [
            "((la )?(elaboracion|redaccion|preparacion|creacion|definicion|confeccion) de|(el )?(desarrollo|diseno) de|elaborar|preparar|redactar|definir|disenar|crear) (un|el) programa (de gobierno )?(comun|conjunto|compartido)( de gobierno)?"
          ],
          "fautes": [
            {
              "re": [
                "una programa|la programa|programa comuna|programa conjunta"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "una programa",
              "juste": "un programa",
              "pourquoi": "Les noms d'origine grecque en -ma sont masculins : el programa, el problema, el tema, el sistema. L'adjectif aussi : un programa conjunto.",
              "regle": "Noms en -ma : souvent <b>masculins</b> (el programa).",
              "ex": "El programa incluye bajadas de impuestos.",
              "exfr": "Le programme comprend des baisses d'impôts.",
              "carte": {
                "fr": "un programme commun",
                "en": "un programa común"
              },
              "test": "Las negociaciones entre el PP y Vox se centran actualmente en la elaboración de una programa común."
            },
            {
              "re": [
                "elaboration|programme|elaboratcion"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "elaboration",
              "juste": "elaboración",
              "pourquoi": "Le suffixe français -tion s'écrit -ción en espagnol : la elaboración.",
              "regle": "-tion → <b>-ción</b>.",
              "ex": "La elaboración del plan llevó meses.",
              "exfr": "L'élaboration du plan a pris des mois.",
              "carte": {
                "fr": "l'élaboration",
                "en": "la elaboración"
              },
              "test": "Las negociaciones entre el PP y Vox se centran actualmente en la elaboration de un programa común."
            }
          ]
        }
      ]
    },
    {
      "fr": "« J'ai accepté », a confirmé [[dans la foulée]] le [[dirigeant]] conservateur, [[évoquant]] « un honneur et une responsabilité ».",
      "cartes": [],
      "aides": [
        {
          "fr": "dans la foulée",
          "en": "acto seguido, inmediatamente después"
        },
        {
          "fr": "un dirigeant",
          "en": "un líder, un dirigente"
        },
        {
          "fr": "évoquer",
          "en": "hablar de, referirse a"
        }
      ],
      "proposition": "«He aceptado», confirmó acto seguido el líder conservador, que habló de «un honor y una responsabilidad».",
      "autres": [
        "«Acepté», confirmó a continuación el dirigente conservador, evocando «un honor y una responsabilidad»."
      ],
      "tests": [
        "«He aceptado», ha confirmado inmediatamente después el líder conservador, hablando de «un honor y una responsabilidad».",
        "«He aceptado», confirmó enseguida el dirigente conservador, refiriéndose a «un honor y una responsabilidad».",
        "Acto seguido, el líder conservador confirmó: «He aceptado», y habló de «un honor y una responsabilidad»."
      ],
      "morceaux": [
        {
          "fr": "« J'ai accepté »",
          "en": "«He aceptado»",
          "pts": 1,
          "pourquoi": "Passé composé : haber conjugué + participe invariable, he aceptado. Le passé simple acepté est possible. Aceptar n'a qu'un c et un p.",
          "ok": [
            "(lo )?(he aceptado|acepte)"
          ],
          "fautes": [
            {
              "re": [
                "(tengo|soy|ho|ha|estoy|yo a) aceptado"
              ],
              "type": "grammaire",
              "pts": 0.75,
              "faux": "tengo aceptado",
              "juste": "he aceptado",
              "pourquoi": "Le passé composé espagnol se forme toujours avec haber, jamais avec tener ni ser : he, has, ha, hemos, habéis, han + participe.",
              "regle": "J'ai + participe : <b>he</b> + participe.",
              "ex": "He votado esta mañana.",
              "exfr": "J'ai voté ce matin.",
              "lecon": {
                "n": 9,
                "ancre": "formation",
                "titre": "La formation du passé composé"
              },
              "carte": {
                "fr": "j'ai accepté",
                "en": "he aceptado"
              },
              "test": "«Tengo aceptado», confirmó acto seguido el líder conservador, que habló de «un honor y una responsabilidad»."
            },
            {
              "re": [
                "accept\\w*|acceptado|azeptado"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "acceptado",
              "juste": "aceptado",
              "pourquoi": "L'espagnol ne double presque jamais ses consonnes : aceptar, ocupar, inteligente. Seules cc (acción), rr, ll et nn existent.",
              "regle": "Un seul c : <b>aceptar</b>.",
              "ex": "El candidato aceptó el resultado.",
              "exfr": "Le candidat a accepté le résultat.",
              "carte": {
                "fr": "accepter",
                "en": "aceptar"
              },
              "test": "«He acceptado», confirmó acto seguido el líder conservador, que habló de «un honor y una responsabilidad»."
            }
          ]
        },
        {
          "fr": "a confirmé dans la foulée",
          "en": "confirmó acto seguido",
          "pts": 1,
          "pourquoi": "Dans la foulée : acto seguido, inmediatamente después, a continuación. Incise de citation au passé simple : confirmó.",
          "ok": [
            "(confirmo|ha confirmado|aseguro)( [a-z]+){0,5} (acto seguido|a continuacion|inmediatamente despues|inmediatamente|enseguida|en seguida|seguidamente|poco despues|justo despues|al instante|de inmediato|luego|despues|posteriormente|minutos despues|al momento|al poco|sin demora|a renglon seguido)",
            "(acto seguido|a continuacion|inmediatamente despues|inmediatamente|enseguida|en seguida|seguidamente|poco despues|justo despues|al instante|de inmediato|luego|despues|posteriormente|minutos despues|al momento|al poco|sin demora|a renglon seguido)( [a-z]+){0,6} (confirmo|ha confirmado|aseguro)"
          ],
          "fautes": [
            {
              "re": [
                "en (la|su) (zancada|pisada|fulada|foulee|folada|multitud|marcha)|en el paso"
              ],
              "type": "contresens",
              "pts": 0.5,
              "faux": "en la zancada",
              "juste": "acto seguido",
              "pourquoi": "« La foulée » est ici une image : aussitôt après. Zancada (l'enjambée) resterait pris au sens propre. On dit acto seguido ou inmediatamente después.",
              "regle": "Dans la foulée : <b>acto seguido</b>.",
              "ex": "Habló el rey y, acto seguido, el ministro.",
              "exfr": "Le roi a parlé et, dans la foulée, le ministre.",
              "carte": {
                "fr": "dans la foulée",
                "en": "acto seguido, inmediatamente después"
              },
              "test": "«He aceptado», confirmó en la zancada el líder conservador, que habló de «un honor y una responsabilidad»."
            },
            {
              "re": [
                "(confirme|confirmaba|a confirmado|he confirmado)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "confirmé",
              "juste": "confirmó",
              "pourquoi": "Une parole rapportée est un événement : passé simple, confirmó (il a confirmé). Confirmaba, à l'imparfait, décrirait une habitude, et confirmé veut dire « j'ai confirmé ».",
              "regle": "Il a confirmé : <b>confirmó</b>.",
              "ex": "«No es posible», respondió el diputado.",
              "exfr": "« C'est impossible », a répondu le député.",
              "lecon": {
                "n": 10,
                "ancre": "emplois",
                "titre": "Quand employer le passé simple ?"
              },
              "carte": {
                "fr": "il a confirmé",
                "en": "confirmó"
              },
              "test": "«He aceptado», confirmaba acto seguido el líder conservador, que habló de «un honor y una responsabilidad»."
            }
          ]
        },
        {
          "fr": "le dirigeant conservateur",
          "en": "el líder conservador",
          "pts": 1,
          "pourquoi": "Dirigeant politique : líder ou dirigente. L'adjectif suit le nom, comme en français : el líder conservador.",
          "ok": [
            "el (lider|dirigente|jefe|politico) (del partido )?conservador"
          ],
          "fautes": [
            {
              "re": [
                "el conservador (lider|dirigente|jefe|politico)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "el conservador líder",
              "juste": "el líder conservador",
              "pourquoi": "L'adjectif qui classe (parti, nationalité) se place après le nom : un líder conservador, un diputado socialista.",
              "regle": "Adjectif qui classe : <b>après</b> le nom.",
              "ex": "El diputado socialista votó en contra.",
              "exfr": "Le député socialiste a voté contre.",
              "carte": {
                "fr": "le dirigeant conservateur",
                "en": "el líder conservador"
              },
              "test": "«He aceptado», confirmó acto seguido el conservador líder, que habló de «un honor y una responsabilidad»."
            },
            {
              "re": [
                "conservator|conservateur|conservat\\w*|conservadore|dirigant\\w*|dirigeant\\w*|dirijente"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "conservator",
              "juste": "conservador",
              "pourquoi": "Le suffixe français -teur devient -dor en espagnol : conservador, trabajador, gobernador. Et dirigeant se dit dirigente.",
              "regle": "-teur → <b>-dor</b>.",
              "ex": "Los conservadores ganaron las elecciones.",
              "exfr": "Les conservateurs ont gagné les élections.",
              "carte": {
                "fr": "conservateur",
                "en": "conservador"
              },
              "test": "«He aceptado», confirmó acto seguido el líder conservator, que habló de «un honor y una responsabilidad»."
            }
          ]
        },
        {
          "fr": "évoquant « un honneur et une responsabilité »",
          "en": "que habló de «un honor y una responsabilidad»",
          "pts": 1,
          "pourquoi": "« Évoquant » devient souvent une relative : que habló de. Le gérondif (evocando) est possible, car il dit ce que fait le sujet. El honor est masculin.",
          "ok": [
            "(que (hablo de|evoco|ha hablado de|se refirio a|menciono|dijo que era)|hablando de|evocando|mencionando|refiriendose a|aludiendo a|(y )?(hablo de|evoco|menciono)|al hablar de|en referencia a|quien (hablo de|evoco)) (un|1) honor y (una|1) responsabilidad"
          ],
          "fautes": [
            {
              "re": [
                "una honor|honneur|honnor|honour|honore"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "una honor",
              "juste": "un honor",
              "pourquoi": "Honor est masculin : un honor. Presque tous les noms en -or le sont (el color, el valor, el dolor), sauf la flor et la labor.",
              "regle": "Noms en -or : <b>masculins</b> (el honor).",
              "ex": "Es un honor para mí.",
              "exfr": "C'est un honneur pour moi.",
              "carte": {
                "fr": "un honneur",
                "en": "un honor"
              },
              "test": "«He aceptado», confirmó acto seguido el líder conservador, que habló de «una honor y una responsabilidad»."
            },
            {
              "re": [
                "responsabilitad|responsibilidad|responsibilitad|responsibil\\w*|responsabilite|responsabilitat"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "responsibilidad",
              "juste": "responsabilidad",
              "pourquoi": "Le mot suit le français jusqu'à -abili-, puis prend -dad : responsabilidad. Le i de l'anglais responsibility n'a pas sa place.",
              "regle": "-té → <b>-dad</b> : responsabilidad, libertad.",
              "ex": "Asumo mi responsabilidad.",
              "exfr": "J'assume ma responsabilité.",
              "carte": {
                "fr": "une responsabilité",
                "en": "una responsabilidad"
              },
              "test": "«He aceptado», confirmó acto seguido el líder conservador, que habló de «un honor y una responsibilidad»."
            },
            {
              "re": [
                "evocante|hablante|mencionante"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "evocante",
              "juste": "evocando / que habló de",
              "pourquoi": "L'espagnol n'a pas de participe présent en -ant. Le gérondif se termine par -ando ou -iendo : evocando, diciendo.",
              "regle": "-ant → <b>-ando, -iendo</b>, ou relative.",
              "ex": "Salió diciendo que aceptaba.",
              "exfr": "Il est sorti en disant qu'il acceptait.",
              "lecon": {
                "n": 6,
                "ancre": "formation",
                "titre": "La formation du gérondif"
              },
              "carte": {
                "fr": "en évoquant",
                "en": "evocando"
              },
              "test": "«He aceptado», confirmó acto seguido el líder conservador, evocante «un honor y una responsabilidad»."
            }
          ]
        }
      ]
    },
    {
      "fr": "Le débat au Parlement espagnol sur l'[[investiture]] d'Alberto Nuñez Feijoo comme nouveau [[Premier ministre]] a été fixé aux 12 et 13 janvier, a ensuite annoncé le Congrès des députés.",
      "cartes": [],
      "aides": [
        {
          "fr": "l'investiture",
          "en": "la investidura"
        },
        {
          "fr": "le Premier ministre (en Espagne)",
          "en": "el presidente del Gobierno"
        }
      ],
      "proposition": "El debate en el Parlamento español sobre la investidura de Alberto Núñez Feijóo como nuevo presidente del Gobierno se ha fijado para los días 12 y 13 de enero, anunció después el Congreso de los Diputados.",
      "autres": [
        "El debate parlamentario sobre la investidura de Alberto Núñez Feijóo como nuevo presidente del Gobierno ha sido fijado para el 12 y el 13 de enero, anunció luego el Congreso de los Diputados."
      ],
      "tests": [
        "El debate en el Parlamento español para la investidura de Alberto Nuñez Feijoo como nuevo primer ministro se celebrará los días 12 y 13 de enero, ha anunciado posteriormente el Congreso de los Diputados.",
        "El Congreso de los Diputados anunció a continuación que el debate en el Parlamento de España sobre la investidura de Alberto Núñez Feijoo como nuevo jefe de Gobierno se fijó para el 12 y 13 de enero.",
        "Después, el Congreso de los Diputados anunció que el debate en las Cortes sobre la investidura de Alberto Nuñez Feijóo como nuevo presidente fue fijado para los días 12 y 13 de enero."
      ],
      "morceaux": [
        {
          "fr": "Le débat au Parlement espagnol sur l'investiture",
          "en": "El debate en el Parlamento español sobre la investidura",
          "pts": 1,
          "pourquoi": "Au Parlement (lieu) : en el Parlamento. L'investiture : la investidura, avec un d. Sur un sujet : sobre.",
          "ok": [
            "el debate (parlamentario( espanol)?|(en|del) (el )?(parlamento|congreso)( espanol| de espana)?|en las cortes( generales| espanolas)?) (sobre|de|para|acerca de) (la )?investidura"
          ],
          "fautes": [
            {
              "re": [
                "investitura|investitur\\w*|investiture"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "investitura",
              "juste": "investidura",
              "pourquoi": "Le mot espagnol a un d : la investidura, comme vestidura (le vêtement). Le débat s'appelle el debate de investidura.",
              "regle": "L'investiture : la <b>investidura</b>.",
              "ex": "La investidura será en enero.",
              "exfr": "L'investiture aura lieu en janvier.",
              "carte": {
                "fr": "l'investiture",
                "en": "la investidura"
              },
              "test": "El debate en el Parlamento español sobre la investitura de Alberto Núñez Feijóo como nuevo presidente del Gobierno se ha fijado para los días 12 y 13 de enero, anunció después el Congreso de los Diputados."
            },
            {
              "re": [
                "debate al (parlamento|congreso)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "debate al Parlamento",
              "juste": "debate en el Parlamento",
              "pourquoi": "« Au » Parlement indique ici le lieu du débat : en el Parlamento. Al suppose un mouvement : ir al Parlamento.",
              "regle": "Lieu sans mouvement : <b>en</b>.",
              "ex": "El rey habló en el Congreso.",
              "exfr": "Le roi a parlé au Congrès.",
              "carte": {
                "fr": "au Parlement (lieu)",
                "en": "en el Parlamento"
              },
              "test": "El debate al Parlamento español sobre la investidura de Alberto Núñez Feijóo como nuevo presidente del Gobierno se ha fijado para los días 12 y 13 de enero, anunció después el Congreso de los Diputados."
            }
          ]
        },
        {
          "fr": "comme nouveau Premier ministre",
          "en": "como nuevo presidente del Gobierno",
          "pts": 1,
          "pourquoi": "En Espagne, le chef du gouvernement a pour titre presidente del Gobierno. Primer ministro se comprend, avec l'apocope de primero.",
          "ok": [
            "(como|para ser|para convertirse en|en calidad de) (el )?nuevo (presidente del (gobierno|ejecutivo)( espanol| de espana)?|presidente|primer ministro|jefe del? gobierno|jefe del ejecutivo)"
          ],
          "fautes": [
            {
              "re": [
                "primero ministro|premier ministro|primo ministro|primer ministre"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "primero ministro",
              "juste": "primer ministro",
              "pourquoi": "Primero perd son o devant un nom masculin singulier : el primer ministro, como buen, mal, algún, ningún, tercer. Le titre espagnol exact est presidente del Gobierno.",
              "regle": "Apocope : <b>primer</b>, tercer, buen + nom masculin.",
              "ex": "El primer ministro francés viajó a Madrid.",
              "exfr": "Le Premier ministre français s'est rendu à Madrid.",
              "carte": {
                "fr": "le Premier ministre",
                "en": "el primer ministro"
              },
              "test": "El debate en el Parlamento español sobre la investidura de Alberto Núñez Feijóo como nuevo primero ministro se ha fijado para los días 12 y 13 de enero, anunció después el Congreso de los Diputados."
            },
            {
              "re": [
                "(como|el) (nueve|nuovo|novo|neuvo|nuevos)"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "nuovo",
              "juste": "nuevo",
              "pourquoi": "Nouveau : nuevo, avec la diphtongue ue. Nuovo est italien, et nueve veut dire « neuf » (9).",
              "regle": "Nouveau : <b>nuevo</b>.",
              "ex": "El nuevo presidente prometió bajar los impuestos.",
              "exfr": "Le nouveau président a promis de baisser les impôts.",
              "carte": {
                "fr": "nouveau",
                "en": "nuevo"
              },
              "test": "El debate en el Parlamento español sobre la investidura de Alberto Núñez Feijóo como nuovo presidente del Gobierno se ha fijado para los días 12 y 13 de enero, anunció después el Congreso de los Diputados."
            }
          ]
        },
        {
          "fr": "a été fixé aux 12 et 13 janvier",
          "en": "se ha fijado para los días 12 y 13 de enero",
          "pts": 1.25,
          "pourquoi": "Passif : se ha fijado, ha sido fijado ou fue fijado. Fixer à une date : fijar para. Les dates prennent l'article : los días 12 y 13 de enero.",
          "ok": [
            "(se ha fijado|ha sido fijado|fue fijado|se fijo|quedo fijado|ha quedado fijado|esta fijado|estaba fijado|se fijaba|se celebrara|tendra lugar|sera|se ha programado|ha sido programado|se ha previsto|esta previsto)( para)? ((el|los)( dias)?) 12 y (el )?13 de enero"
          ],
          "fautes": [
            {
              "re": [
                "(fijado|fijo) (a|al|a los|en|en los|en el|a las|por|por los)( dias)? 12"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "fijado a los días",
              "juste": "fijado para los días",
              "pourquoi": "Une date fixée pour l'avenir s'introduit par para : fijar una reunión para el lunes. A calque le « aux » français.",
              "regle": "Fixer à une date : fijar <b>para</b>.",
              "ex": "La votación se fijó para el jueves.",
              "exfr": "Le vote a été fixé à jeudi.",
              "carte": {
                "fr": "fixer (une date) à",
                "en": "fijar para"
              },
              "test": "El debate en el Parlamento español sobre la investidura de Alberto Núñez Feijóo como nuevo presidente del Gobierno se ha fijado a los días 12 y 13 de enero, anunció después el Congreso de los Diputados."
            },
            {
              "re": [
                "ha estado fijado|a sido fijado|es estado fijado|ha side fijado|es fijado"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "ha estado fijado",
              "juste": "ha sido fijado / se ha fijado",
              "pourquoi": "Le passif se forme avec ser + participe : ha sido fijado. Estar décrirait un état. La tournure la plus naturelle est se ha fijado.",
              "regle": "Passif : <b>ser + participe</b>, ou se + verbe.",
              "ex": "El presupuesto ha sido aprobado.",
              "exfr": "Le budget a été adopté.",
              "lecon": {
                "n": 2,
                "ancre": "ser",
                "titre": "Quand employer ser ?"
              },
              "carte": {
                "fr": "a été fixé",
                "en": "ha sido fijado, se ha fijado"
              },
              "test": "El debate en el Parlamento español sobre la investidura de Alberto Núñez Feijóo como nuevo presidente del Gobierno ha estado fijado para los días 12 y 13 de enero, anunció después el Congreso de los Diputados."
            },
            {
              "re": [
                "13 enero|janvier|henero|13 del enero|genero"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "13 enero",
              "juste": "13 de enero",
              "pourquoi": "Le mois est introduit par de : 13 de enero. Sans de, la date est fausse.",
              "regle": "Date : 13 <b>de</b> enero.",
              "ex": "Nació el 5 de enero.",
              "exfr": "Il est né le 5 janvier.",
              "carte": {
                "fr": "le 13 janvier",
                "en": "el 13 de enero"
              },
              "test": "El debate en el Parlamento español sobre la investidura de Alberto Núñez Feijóo como nuevo presidente del Gobierno se ha fijado para los días 12 y 13 enero, anunció después el Congreso de los Diputados."
            }
          ]
        },
        {
          "fr": "a ensuite annoncé le Congrès des députés",
          "en": "anunció después el Congreso de los Diputados",
          "pts": 0.75,
          "pourquoi": "Incise : le verbe passe avant le sujet, anunció el Congreso. Ensuite : después, luego. Le nom officiel garde l'article : Congreso de los Diputados.",
          "ok": [
            "(anuncio|ha anunciado|informo|ha informado|comunico) ((acto seguido|a continuacion|inmediatamente despues|inmediatamente|enseguida|en seguida|seguidamente|poco despues|justo despues|al instante|de inmediato|luego|despues|posteriormente|minutos despues|al momento|al poco|sin demora|a renglon seguido)|mas tarde) el congreso de los diputados",
            "((acto seguido|a continuacion|inmediatamente despues|inmediatamente|enseguida|en seguida|seguidamente|poco despues|justo despues|al instante|de inmediato|luego|despues|posteriormente|minutos despues|al momento|al poco|sin demora|a renglon seguido)|mas tarde) (anuncio|ha anunciado|comunico) el congreso de los diputados",
            "(anuncio|ha anunciado) el congreso de los diputados ((acto seguido|a continuacion|inmediatamente despues|inmediatamente|enseguida|en seguida|seguidamente|poco despues|justo despues|al instante|de inmediato|luego|despues|posteriormente|minutos despues|al momento|al poco|sin demora|a renglon seguido)|mas tarde)",
            "el congreso de los diputados( [a-z]+){0,2} (anuncio|ha anunciado|comunico) ((acto seguido|a continuacion|inmediatamente despues|inmediatamente|enseguida|en seguida|seguidamente|poco despues|justo despues|al instante|de inmediato|luego|despues|posteriormente|minutos despues|al momento|al poco|sin demora|a renglon seguido)|mas tarde)",
            "((acto seguido|a continuacion|inmediatamente despues|inmediatamente|enseguida|en seguida|seguidamente|poco despues|justo despues|al instante|de inmediato|luego|despues|posteriormente|minutos despues|al momento|al poco|sin demora|a renglon seguido)|mas tarde) el congreso de los diputados (anuncio|ha anunciado|comunico)"
          ],
          "fautes": [
            {
              "re": [
                "annuncio|anoncio|annoncio|annunciado|anonciado|annunci\\w*|anonci\\w*|annonc\\w*|anunciado el|ha anuncie"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "annunció",
              "juste": "anunció",
              "pourquoi": "Anunciar n'a qu'un n et se construit sur anuncio (l'annonce) : anunció. L'espagnol ne double pas ses consonnes comme le français.",
              "regle": "Annoncer : <b>anunciar</b>, un seul n.",
              "ex": "El partido anunció su decisión.",
              "exfr": "Le parti a annoncé sa décision.",
              "carte": {
                "fr": "annoncer",
                "en": "anunciar"
              },
              "test": "El debate en el Parlamento español sobre la investidura de Alberto Núñez Feijóo como nuevo presidente del Gobierno se ha fijado para los días 12 y 13 de enero, annunció después el Congreso de los Diputados."
            },
            {
              "re": [
                "congreso (de|des) diputados|congres|congresso"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "Congreso de diputados",
              "juste": "Congreso de los Diputados",
              "pourquoi": "« Des députés » = de + les : l'article reste visible en espagnol, de los Diputados. C'est aussi le nom officiel de la chambre basse.",
              "regle": "Des (de + les) : <b>de los</b>.",
              "ex": "El Congreso de los Diputados tiene 350 escaños.",
              "exfr": "Le Congrès des députés compte 350 sièges.",
              "carte": {
                "fr": "le Congrès des députés",
                "en": "el Congreso de los Diputados"
              },
              "test": "El debate en el Parlamento español sobre la investidura de Alberto Núñez Feijóo como nuevo presidente del Gobierno se ha fijado para los días 12 y 13 de enero, anunció después el Congreso de Diputados."
            }
          ]
        }
      ]
    }
  ]
};
