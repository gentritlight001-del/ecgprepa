/* Thème 0 d'allemand, 31 décembre 2026 (voir CLAUDE.md, « Thème du jour »).
   Phrases prises par Claude dans franceinfo, « En Allemagne, une pétition pour interdire les feux d'artifice privés pendant le
   Nouvel An récolte plus de trois millions de signatures » (31 décembre 2026), mot pour mot, dans l'ordre de l'article.
   [[…]] = mot difficile (aides, dans l'ordre). Motifs `ok` et `re` : minuscules, nombres en chiffres. */
window.ECG_THEMES_DONNEES = window.ECG_THEMES_DONNEES || {};
window.ECG_THEMES_DONNEES["allemand/2026-12-31"] = {
  "langue": "allemand",
  "date": "2026-12-31",
  "titre": "Allemagne : vers la fin des feux d'artifice du Nouvel An ?",
  "source": {
    "media": "franceinfo",
    "titre": "En Allemagne, une pétition pour interdire les feux d'artifice privés pendant le Nouvel An récolte plus de trois millions de signatures",
    "date": "31 décembre 2026",
    "url": "https://www.franceinfo.fr/monde/europe/allemagne/en-allemagne-une-petition-pour-interdire-les-feux-d-artifice-prives-pendant-le-nouvel-an-recolte-plus-de-trois-millions-de-signatures_8350208.html"
  },
  "difficulte": {
    "note": 2
  },
  "image": {
    "src": "flashcards/themes/images/2026-12-31-nouvel-an-berlin.webp",
    "alt": "Un feu d'artifice éclate la nuit devant deux tours à coupole verte, à Berlin",
    "legende": "Le Nouvel An à Berlin, à la Frankfurter Tor, en janvier 2013.",
    "credit": "Mark König, CC BY-SA 4.0, Wikimedia Commons"
  },
  "phrases": [
    {
      "fr": "Interdire les [[pétards]] et les [[feux d'artifice]], la question [[fait de nouveau polémique]] en Allemagne.",
      "cartes": [],
      "aides": [
        {
          "fr": "un pétard",
          "en": "der Böller (-), der Knallkörper (-)"
        },
        {
          "fr": "le feu d'artifice",
          "en": "das Feuerwerk"
        },
        {
          "fr": "faire polémique",
          "en": "für Streit sorgen, umstritten sein"
        }
      ],
      "proposition": "Böller und Feuerwerk verbieten: Diese Frage sorgt in Deutschland erneut für Streit.",
      "autres": [
        "Knallkörper und Feuerwerk verbieten? Die Frage ist in Deutschland wieder umstritten."
      ],
      "tests": [
        "Die Böller und die Feuerwerke verbieten, diese Frage löst in Deutschland wieder eine Kontroverse aus.",
        "Ein Verbot von Böllern und Feuerwerk: In Deutschland sorgt die Frage erneut für Diskussionen.",
        "Böller und Feuerwerk zu verbieten, die Frage wird in Deutschland wieder heftig diskutiert.",
        "Soll man Knaller und Feuerwerkskörper verbieten? Diese Frage führt in Deutschland erneut zu Streit."
      ],
      "morceaux": [
        {
          "fr": "Interdire les pétards et les feux d'artifice",
          "en": "Böller und Feuerwerk verbieten",
          "pts": 1.5,
          "pourquoi": "L'infinitif se place à la fin de son groupe : Böller und Feuerwerk verbieten. Feuerwerk (littéralement « ouvrage de feu ») s'emploie surtout au singulier.",
          "ok": [
            "(die |das )?(böller|knaller|knallkörper|böllern|knallern|knallkörpern) und (die |das )?(feuerwerk|feuerwerke|feuerwerken|feuerwerkskörper|feuerwerkskörpern|raketen)( zu)? (verbieten|untersagen)",
            "(die |das )?(feuerwerk|feuerwerke|feuerwerken|feuerwerkskörper|feuerwerkskörpern|raketen) und (die |das )?(böller|knaller|knallkörper|böllern|knallern|knallkörpern)( zu)? (verbieten|untersagen)",
            "(ein |das )?(verbot|böllerverbot) von (böller|knaller|knallkörper|böllern|knallern|knallkörpern) und (feuerwerk|feuerwerke|feuerwerken|feuerwerkskörper|feuerwerkskörpern|raketen)"
          ],
          "fautes": [
            {
              "re": [
                "(verbieten|untersagen) (die |das |von )?((böller|knaller|knallkörper|böllern|knallern|knallkörpern)|(feuerwerk|feuerwerke|feuerwerken|feuerwerkskörper|feuerwerkskörpern|raketen)|petarden)"
              ],
              "type": "grammaire",
              "pts": 0.75,
              "faux": "verbieten Böller",
              "juste": "Böller verbieten",
              "pourquoi": "En allemand, les compléments précèdent l'infinitif, qui ferme le groupe : Böller verbieten, Deutsch lernen. L'ordre français (verbe d'abord) est une faute.",
              "regle": "Complément + <b>infinitif à la fin</b>.",
              "ex": "Alkohol auf der Straße verbieten: Das ist schwierig.",
              "exfr": "Interdire l'alcool dans la rue : c'est difficile.",
              "lecon": {
                "n": 23,
                "ancre": "s2",
                "titre": "La place de zu et de l'infinitif"
              },
              "carte": {
                "fr": "interdire les pétards",
                "en": "Böller verbieten"
              },
              "test": "Verbieten Böller und Feuerwerk: Diese Frage sorgt in Deutschland erneut für Streit."
            },
            {
              "re": [
                "kunstfeuer|künstliche feuer|kunstliche feuer|feuer der kunst|feuerkunst"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "Kunstfeuer",
              "juste": "Feuerwerk",
              "pourquoi": "« Feu d'artifice » ne se traduit pas mot à mot. L'allemand dit das Feuerwerk ; une fusée ou un pétard, pris un par un, est un Feuerwerkskörper.",
              "regle": "Le feu d'artifice : <b>das Feuerwerk</b>.",
              "ex": "Das Feuerwerk beginnt um Mitternacht.",
              "exfr": "Le feu d'artifice commence à minuit.",
              "carte": {
                "fr": "le feu d'artifice",
                "en": "das Feuerwerk"
              },
              "test": "Böller und Kunstfeuer verbieten: Diese Frage sorgt in Deutschland erneut für Streit."
            }
          ]
        },
        {
          "fr": "la question fait polémique",
          "en": "Diese Frage sorgt … für Streit",
          "pts": 1.5,
          "pourquoi": "Faire polémique : für Streit sorgen, umstritten sein. Le verbe conjugué reste en deuxième position : Diese Frage sorgt…",
          "ok": [
            "((diese|die) (frage|debatte)|das|dies|es) sorgt( [a-z]+){0,4} für ((heftigen|erneuten|neuen|viel|hitzige|heftige|große|neue) )?(streit|kontroversen|kontroverse|diskussionen|debatten|debatte|diskussion|polemik|zündstoff|aufregung|ärger|eine (neue )?(kontroverse|debatte|polemik|diskussion)|einem streit)",
            "sorgt (diese|die) (frage|debatte)( [a-z]+){0,4} für ((heftigen|erneuten|neuen|viel|hitzige|heftige|große|neue) )?(streit|kontroversen|kontroverse|diskussionen|debatten|debatte|diskussion|polemik|zündstoff|aufregung|ärger|eine (neue )?(kontroverse|debatte|polemik|diskussion)|einem streit)",
            "(diese|die) (frage|debatte) (ist|bleibt)( [a-z]+){0,4} (umstritten|strittig)",
            "(ist|bleibt) (diese|die) (frage|debatte)( [a-z]+){0,4} (umstritten|strittig)",
            "(ist|bleibt)( [a-z]+){0,4} (umstritten|strittig)",
            "(ein|das) verbot von [a-zäöü]+ und [a-zäöü]+ sorgt( [a-z]+){0,4} für ((heftigen|erneuten|neuen|viel|hitzige|heftige|große|neue) )?(streit|kontroversen|kontroverse|diskussionen|debatten|debatte|diskussion|polemik|zündstoff|aufregung|ärger|eine (neue )?(kontroverse|debatte|polemik|diskussion)|einem streit)",
            "(diese|die) (frage|debatte) löst( [a-z]+){0,4} ((heftigen|erneuten|neuen|viel|hitzige|heftige|große|neue) )?(streit|kontroversen|kontroverse|diskussionen|debatten|debatte|diskussion|polemik|zündstoff|aufregung|ärger|eine (neue )?(kontroverse|debatte|polemik|diskussion)|einem streit) aus",
            "löst (diese|die) (frage|debatte)( [a-z]+){0,4} ((heftigen|erneuten|neuen|viel|hitzige|heftige|große|neue) )?(streit|kontroversen|kontroverse|diskussionen|debatten|debatte|diskussion|polemik|zündstoff|aufregung|ärger|eine (neue )?(kontroverse|debatte|polemik|diskussion)|einem streit) aus",
            "(diese|die) (frage|debatte) führt( [a-z]+){0,4} zu ((heftigen|erneuten|neuen|viel|hitzige|heftige|große|neue) )?(streit|kontroversen|kontroverse|diskussionen|debatten|debatte|diskussion|polemik|zündstoff|aufregung|ärger|eine (neue )?(kontroverse|debatte|polemik|diskussion)|einem streit)",
            "führt (diese|die) (frage|debatte)( [a-z]+){0,4} zu ((heftigen|erneuten|neuen|viel|hitzige|heftige|große|neue) )?(streit|kontroversen|kontroverse|diskussionen|debatten|debatte|diskussion|polemik|zündstoff|aufregung|ärger|eine (neue )?(kontroverse|debatte|polemik|diskussion)|einem streit)",
            "(diese|die) (frage|debatte) wird( [a-z]+){0,4} diskutiert",
            "wird (diese|die) (frage|debatte)( [a-z]+){0,4} diskutiert"
          ],
          "fautes": [
            {
              "re": [
                "macht( [a-z]+){0,4} (polemik|polemisch|kontroverse|streit)|macht (die|diese) frage"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "macht Polemik",
              "juste": "sorgt für Streit",
              "pourquoi": "« Faire polémique » n'est pas machen : l'allemand dit für Streit sorgen (« pourvoir à une dispute ») ou umstritten sein.",
              "regle": "Faire polémique : <b>für Streit sorgen</b>.",
              "ex": "Das neue Gesetz sorgt für Streit.",
              "exfr": "La nouvelle loi fait polémique.",
              "carte": {
                "fr": "faire polémique",
                "en": "für Streit sorgen"
              },
              "test": "Böller und Feuerwerk verbieten: Diese Frage macht in Deutschland erneut Polemik."
            },
            {
              "re": [
                "(die|diese) frage (wieder|erneut|in deutschland|von neuem|noch einmal|nochmals)( wieder| erneut| in deutschland)? (sorgt|ist|löst|führt|wird|macht)"
              ],
              "type": "grammaire",
              "pts": 0.75,
              "faux": "Diese Frage erneut sorgt",
              "juste": "Diese Frage sorgt erneut",
              "pourquoi": "Dans une phrase énonciative, le verbe conjugué est toujours le deuxième élément : Diese Frage (1) sorgt (2). Les compléments viennent après.",
              "regle": "Verbe conjugué en <b>2e position</b>.",
              "ex": "Die Polizei sucht heute drei Männer.",
              "exfr": "La police recherche trois hommes aujourd'hui.",
              "lecon": {
                "n": 3,
                "ancre": "formation",
                "titre": "Une place fixe pour le verbe"
              },
              "carte": {
                "fr": "la question fait polémique",
                "en": "die Frage sorgt für Streit"
              },
              "test": "Böller und Feuerwerk verbieten: Diese Frage erneut sorgt in Deutschland für Streit."
            },
            {
              "re": [
                "(das|dieses|der|dieser) frage"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "dieses Frage",
              "juste": "diese Frage",
              "pourquoi": "Frage est féminin, comme presque tous les noms en -e : die Frage, diese Frage au nominatif.",
              "regle": "<b>die</b> Frage (féminin).",
              "ex": "Diese Frage ist wichtig.",
              "exfr": "Cette question est importante.",
              "lecon": {
                "n": 4,
                "ancre": "formation",
                "titre": "Majuscule, genre et nombre"
              },
              "carte": {
                "fr": "la question",
                "en": "die Frage (-n)"
              },
              "test": "Böller und Feuerwerk verbieten: Dieses Frage sorgt in Deutschland erneut für Streit."
            }
          ]
        },
        {
          "fr": "de nouveau",
          "en": "erneut",
          "pts": 0.5,
          "pourquoi": "De nouveau : erneut (écrit) ou wieder (courant).",
          "ok": [
            "(erneut|wieder|wieder einmal|abermals|von neuem|aufs neue|noch einmal|nochmals)"
          ],
          "fautes": [
            {
              "re": [
                "(neulich|neuerdings|von neu|neu für)"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "neulich",
              "juste": "erneut",
              "pourquoi": "Neulich veut dire « récemment, l'autre jour ». L'idée de répétition se dit wieder, erneut ou von Neuem.",
              "regle": "De nouveau : <b>erneut, wieder</b> ; neulich : récemment.",
              "ex": "Es regnet wieder.",
              "exfr": "Il pleut de nouveau.",
              "carte": {
                "fr": "de nouveau",
                "en": "erneut, wieder"
              },
              "test": "Böller und Feuerwerk verbieten: Diese Frage sorgt in Deutschland neulich für Streit."
            }
          ]
        },
        {
          "fr": "en Allemagne",
          "en": "in Deutschland",
          "pts": 0.5,
          "pourquoi": "Les pays neutres, la grande majorité, s'emploient sans article : in Deutschland.",
          "ok": [
            "in deutschland"
          ],
          "fautes": [
            {
              "re": [
                "(in (der|dem|die|das)|im|nach|zu) deutschland"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "im Deutschland",
              "juste": "in Deutschland",
              "pourquoi": "Deutschland est neutre et s'emploie sans article. Seuls les pays féminins, masculins ou pluriels en prennent un : in der Schweiz, im Iran, in den USA. Nach indique une direction.",
              "regle": "Pays neutre : <b>in</b> Deutschland, sans article.",
              "ex": "In Österreich ist es ähnlich.",
              "exfr": "En Autriche, c'est pareil.",
              "carte": {
                "fr": "en Allemagne",
                "en": "in Deutschland"
              },
              "test": "Böller und Feuerwerk verbieten: Diese Frage sorgt im Deutschland erneut für Streit."
            }
          ]
        }
      ]
    },
    {
      "fr": "Les [[particuliers]] sont autorisés à en acheter les trois derniers jours de l'année dans les commerces [[ordinaires]] et chez des [[détaillants]].",
      "cartes": [],
      "aides": [
        {
          "fr": "un particulier",
          "en": "die Privatperson (-en)"
        },
        {
          "fr": "ordinaire (habituel)",
          "en": "normal, gewöhnlich"
        },
        {
          "fr": "un détaillant",
          "en": "der Einzelhändler (-)"
        }
      ],
      "proposition": "Privatpersonen dürfen sie an den letzten drei Tagen des Jahres in normalen Geschäften und bei Einzelhändlern kaufen.",
      "autres": [
        "In den letzten drei Tagen des Jahres dürfen Privatpersonen welche in gewöhnlichen Läden und im Einzelhandel kaufen."
      ],
      "tests": [
        "Privatpersonen ist es erlaubt, diese an den letzten drei Tagen des Jahres in normalen Läden und bei Händlern zu kaufen.",
        "An den drei letzten Tagen des Jahres dürfen Privatleute solche in den üblichen Geschäften und bei Einzelhändlern erwerben.",
        "Die Privatpersonen dürfen sie während der letzten drei Tage des Jahres in herkömmlichen Geschäften und bei den Einzelhändlern kaufen.",
        "Privatleute sind berechtigt, sie in den letzten drei Tagen des Jahres in regulären Geschäften und bei Einzelhändlern zu kaufen."
      ],
      "morceaux": [
        {
          "fr": "Les particuliers sont autorisés à",
          "en": "Privatpersonen dürfen",
          "pts": 1.25,
          "pourquoi": "Avoir l'autorisation : dürfen, verbe de modalité, sans zu devant l'infinitif. Un particulier : die Privatperson.",
          "ok": [
            "(privatpersonen|privatleute|privatleuten|private|privaten|verbraucher|verbrauchern|privatkunden) (dürfen|ist es (erlaubt|gestattet)|sind (berechtigt|befugt)|haben (das recht|die erlaubnis))",
            "dürfen (die )?(privatpersonen|privatleute|privatleuten|private|privaten|verbraucher|verbrauchern|privatkunden)",
            "ist es (den )?(privatpersonen|privatleute|privatleuten|private|privaten|verbraucher|verbrauchern|privatkunden) (erlaubt|gestattet)",
            "(ist|wird) (den )?(privatpersonen|privatleute|privatleuten|private|privaten|verbraucher|verbrauchern|privatkunden) (erlaubt|gestattet)"
          ],
          "fautes": [
            {
              "re": [
                "partikul\\w+|partikuliere|partikularen|besonderen|einzelnen|die besondere"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "Partikulare",
              "juste": "Privatpersonen",
              "pourquoi": "Un « particulier » est ici une personne privée, par opposition à un professionnel : Privatperson. Partikular et besonders traduisent l'adjectif « particulier ».",
              "regle": "Un particulier : <b>die Privatperson</b>.",
              "ex": "Privatpersonen zahlen mehr Steuern.",
              "exfr": "Les particuliers paient plus d'impôts.",
              "carte": {
                "fr": "un particulier",
                "en": "die Privatperson (-en)"
              },
              "test": "Partikulare dürfen sie an den letzten drei Tagen des Jahres in normalen Geschäften und bei Einzelhändlern kaufen."
            },
            {
              "re": [
                "(privatpersonen|privatleute|personen) sind (erlaubt|autorisiert|gestattet)"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "sind erlaubt",
              "juste": "dürfen",
              "pourquoi": "Erlaubt qualifie l'action permise, pas la personne : es ist erlaubt. Pour quelqu'un, on dit er darf, ou es ist ihm erlaubt (datif).",
              "regle": "Être autorisé à : <b>dürfen</b>.",
              "ex": "Hier darf man parken.",
              "exfr": "On a le droit de se garer ici.",
              "lecon": {
                "n": 8,
                "ancre": "formation",
                "titre": "Les six verbes de modalité"
              },
              "carte": {
                "fr": "être autorisé à",
                "en": "dürfen"
              },
              "test": "Privatpersonen sind erlaubt, sie an den letzten drei Tagen des Jahres in normalen Geschäften und bei Einzelhändlern kaufen."
            },
            {
              "re": [
                "(privatpersonen|privatleute|privatleuten|private|privaten|verbraucher|verbrauchern|privatkunden) (können|müssen|sollen|mögen)"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "können",
              "juste": "dürfen",
              "pourquoi": "Können dit la capacité ou la possibilité, dürfen l'autorisation. La loi autorise l'achat : dürfen.",
              "regle": "Autorisation : <b>dürfen</b> ; capacité : können.",
              "ex": "Darf ich hereinkommen?",
              "exfr": "Puis-je entrer ?",
              "lecon": {
                "n": 8,
                "ancre": "formation",
                "titre": "Les six verbes de modalité"
              },
              "carte": {
                "fr": "avoir le droit de",
                "en": "dürfen"
              },
              "test": "Privatpersonen können sie an den letzten drei Tagen des Jahres in normalen Geschäften und bei Einzelhändlern kaufen."
            }
          ]
        },
        {
          "fr": "en acheter",
          "en": "sie … kaufen",
          "pts": 1,
          "pourquoi": "« En » reprend les feux d'artifice : sie (ou welche, « quelques-uns »). Avec un verbe de modalité, l'infinitif va à la fin de la phrase.",
          "ok": [
            "(sie|welche|solche|diese|es|das|davon|feuerwerkskörper|böller|feuerwerk)( [a-z0-9]+){1,22} (zu )?(kaufen|erwerben|einkaufen)"
          ],
          "fautes": [
            {
              "re": [
                "(dürfen|können|berechtigt|erlaubt) (sie |welche |solche |diese |es |davon )?(kaufen|erwerben)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "dürfen sie kaufen an…",
              "juste": "dürfen sie … kaufen",
              "pourquoi": "Le verbe de modalité est en deuxième position, l'infinitif tout à la fin : c'est le cadre verbal. Tous les compléments se placent entre les deux.",
              "regle": "dürfen … <b>infinitif à la fin</b>.",
              "ex": "Kinder dürfen dieses Spiel nicht kaufen.",
              "exfr": "Les enfants n'ont pas le droit d'acheter ce jeu.",
              "lecon": {
                "n": 3,
                "ancre": "structures",
                "titre": "Déclarative, question, impératif"
              },
              "carte": {
                "fr": "ils ont le droit d'en acheter",
                "en": "sie dürfen welche kaufen"
              },
              "test": "Privatpersonen dürfen sie kaufen an den letzten drei Tagen des Jahres in normalen Geschäften und bei Einzelhändlern."
            },
            {
              "re": [
                "dürfen( [a-z0-9]+){1,22} zu (kaufen|erwerben)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "dürfen … zu kaufen",
              "juste": "dürfen … kaufen",
              "pourquoi": "Après un verbe de modalité (dürfen, können, müssen…), l'infinitif s'emploie sans zu.",
              "regle": "Verbe de modalité + infinitif <b>sans zu</b>.",
              "ex": "Du darfst jetzt gehen.",
              "exfr": "Tu peux partir maintenant.",
              "lecon": {
                "n": 23,
                "ancre": "s3",
                "titre": "Quand employer zu ?"
              },
              "carte": {
                "fr": "avoir le droit d'acheter",
                "en": "kaufen dürfen"
              },
              "test": "Privatpersonen dürfen sie an den letzten drei Tagen des Jahres in normalen Geschäften und bei Einzelhändlern zu kaufen."
            }
          ]
        },
        {
          "fr": "les trois derniers jours de l'année",
          "en": "an den letzten drei Tagen des Jahres",
          "pts": 0.75,
          "pourquoi": "Un jour précis : an + datif, donc an den letzten drei Tagen (le datif pluriel prend -n). De l'année : génitif, des Jahres.",
          "ok": [
            "(an|in|während|nur an|nur in)? ?(den|der|die) (letzten 3|3 letzten) (tagen|tage) (des jahres|im jahr|eines jahres|vom jahr)"
          ],
          "fautes": [
            {
              "re": [
                "(an|in|nur an) (den )?(letzten 3|3 letzten) tage"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "an den letzten drei Tage",
              "juste": "an den letzten drei Tagen",
              "pourquoi": "An de temps demande le datif, et au datif pluriel le nom prend un -n : den Tagen, den Kindern, den Häusern.",
              "regle": "Datif pluriel : nom + <b>-n</b>.",
              "ex": "In den nächsten Tagen wird es kalt.",
              "exfr": "Dans les prochains jours, il fera froid.",
              "lecon": {
                "n": 21,
                "ancre": "s2",
                "titre": "Les prépositions de temps"
              },
              "carte": {
                "fr": "les trois derniers jours",
                "en": "an den letzten drei Tagen"
              },
              "test": "Privatpersonen dürfen sie an den letzten drei Tage des Jahres in normalen Geschäften und bei Einzelhändlern kaufen."
            },
            {
              "re": [
                "(tagen|tage) (von dem|der|von|das) jahr(es|e)?|(tagen|tage) des jahr"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "von dem Jahr",
              "juste": "des Jahres",
              "pourquoi": "Le complément de nom se met au génitif à l'écrit : des Jahres, avec -es au nom neutre ou masculin.",
              "regle": "« De l'année » : <b>des Jahres</b> (génitif).",
              "ex": "Der Anfang des Jahres war ruhig.",
              "exfr": "Le début de l'année a été calme.",
              "lecon": {
                "n": 5,
                "ancre": "emplois",
                "titre": "Les der-Wörter et leur déclinaison"
              },
              "carte": {
                "fr": "de l'année",
                "en": "des Jahres"
              },
              "test": "Privatpersonen dürfen sie an den letzten drei Tagen von dem Jahr in normalen Geschäften und bei Einzelhändlern kaufen."
            }
          ]
        },
        {
          "fr": "dans les commerces ordinaires et chez des détaillants",
          "en": "in normalen Geschäften und bei Einzelhändlern",
          "pts": 1,
          "pourquoi": "Lieu sans mouvement : in + datif, in normalen Geschäften. Chez une personne ou un commerçant : bei + datif.",
          "ok": [
            "in (den |allen )?((normalen|gewöhnlichen|herkömmlichen|üblichen|regulären|klassischen|gängigen) )?(geschäften|läden|supermärkten) (und|sowie|oder) (auch )?(bei (den )?(einzelhändlern|händlern|kleinhändlern|fachhändlern)|(im|beim) (einzelhandel|fachhandel))"
          ],
          "fautes": [
            {
              "re": [
                "in (den |die )?([a-z]+ )?(geschäfte|läden und bei den läden|supermärkte)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "in normale Geschäfte",
              "juste": "in normalen Geschäften",
              "pourquoi": "On achète dans le magasin, sans s'y déplacer pendant l'action : in + datif, avec -n au pluriel (Geschäften). L'accusatif (in die Geschäfte) dirait « entrer dans ».",
              "regle": "Lieu (wo?) : in + <b>datif</b>.",
              "ex": "In vielen Städten gibt es solche Läden.",
              "exfr": "Dans beaucoup de villes, il y a de tels magasins.",
              "lecon": {
                "n": 5,
                "ancre": "formation",
                "titre": "Les cas et l'article"
              },
              "carte": {
                "fr": "dans les commerces",
                "en": "in den Geschäften"
              },
              "test": "Privatpersonen dürfen sie an den letzten drei Tagen des Jahres in normale Geschäfte und bei Einzelhändlern kaufen."
            },
            {
              "re": [
                "ordinär\\w*|ordinären|ordinäre"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "ordinären Geschäften",
              "juste": "normalen Geschäften",
              "pourquoi": "Faux ami : ordinär veut dire « vulgaire, grossier ». Ordinaire au sens d'habituel se dit normal ou gewöhnlich.",
              "regle": "Ordinaire : <b>normal, gewöhnlich</b> ; ordinär : vulgaire.",
              "ex": "An normalen Tagen schließt der Laden um acht.",
              "exfr": "Les jours ordinaires, le magasin ferme à huit heures.",
              "carte": {
                "fr": "ordinaire",
                "en": "normal, gewöhnlich"
              },
              "test": "Privatpersonen dürfen sie an den letzten drei Tagen des Jahres in ordinären Geschäften und bei Einzelhändlern kaufen."
            },
            {
              "re": [
                "bei (den )?(einzelhändler|händler|kleinhändler)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "bei Einzelhändler",
              "juste": "bei Einzelhändlern",
              "pourquoi": "Bei demande toujours le datif, et le datif pluriel ajoute -n : bei Einzelhändlern, bei Freunden.",
              "regle": "<b>bei + datif</b> (pluriel en -n).",
              "ex": "Er kauft bei kleinen Händlern.",
              "exfr": "Il achète chez de petits commerçants.",
              "lecon": {
                "n": 12,
                "ancre": "formation",
                "titre": "Prépositions et cas"
              },
              "carte": {
                "fr": "chez des détaillants",
                "en": "bei Einzelhändlern"
              },
              "test": "Privatpersonen dürfen sie an den letzten drei Tagen des Jahres in normalen Geschäften und bei Einzelhändler kaufen."
            }
          ]
        }
      ]
    },
    {
      "fr": "À Berlin, le [[syndicat]] de la police [[réclame]] une interdiction [[totale]] dans toute l'Allemagne.",
      "cartes": [],
      "aides": [
        {
          "fr": "un syndicat",
          "en": "die Gewerkschaft (-en)"
        },
        {
          "fr": "réclamer",
          "en": "fordern, verlangen"
        },
        {
          "fr": "total, complet",
          "en": "vollständig, komplett"
        }
      ],
      "proposition": "In Berlin fordert die Polizeigewerkschaft ein vollständiges Verbot in ganz Deutschland.",
      "autres": [
        "Die Berliner Polizeigewerkschaft verlangt ein bundesweites Totalverbot."
      ],
      "tests": [
        "In Berlin verlangt die Gewerkschaft der Polizei ein komplettes Verbot in ganz Deutschland.",
        "Die Polizeigewerkschaft in Berlin fordert ein totales Verbot für ganz Deutschland.",
        "Die Gewerkschaft der Polizei fordert in Berlin ein generelles Verbot, und zwar deutschlandweit."
      ],
      "morceaux": [
        {
          "fr": "À Berlin … réclame",
          "en": "In Berlin fordert",
          "pts": 1,
          "pourquoi": "Un complément en tête compte comme premier élément : le verbe suit tout de suite, puis le sujet. Réclamer : fordern, verlangen.",
          "ok": [
            "in berlin (fordert|verlangt)",
            "berliner (polizeigewerkschaft|gewerkschaft der polizei|polizei gewerkschaft) (fordert|verlangt)",
            "(polizeigewerkschaft|gewerkschaft der polizei|polizei gewerkschaft) (in|von) berlin (fordert|verlangt)",
            "(polizeigewerkschaft|gewerkschaft der polizei|polizei gewerkschaft) (fordert|verlangt) in berlin"
          ],
          "fautes": [
            {
              "re": [
                "in berlin (die|der|das) ((polizeigewerkschaft|gewerkschaft der polizei|polizei gewerkschaft)|gewerkschaft|syndikat)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "In Berlin die Gewerkschaft fordert",
              "juste": "In Berlin fordert die Gewerkschaft",
              "pourquoi": "Le verbe conjugué est toujours le deuxième élément. In Berlin occupe la première place, donc fordert vient aussitôt, et le sujet passe après.",
              "regle": "Complément en tête → <b>verbe, puis sujet</b>.",
              "ex": "In München feiern viele Menschen im Freien.",
              "exfr": "À Munich, beaucoup de gens fêtent dehors.",
              "lecon": {
                "n": 3,
                "ancre": "formation",
                "titre": "Une place fixe pour le verbe"
              },
              "carte": {
                "fr": "à Berlin, le syndicat réclame",
                "en": "in Berlin fordert die Gewerkschaft"
              },
              "test": "In Berlin die Polizeigewerkschaft fordert ein vollständiges Verbot in ganz Deutschland."
            },
            {
              "re": [
                "(zu|nach|an|bei) berlin"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "zu Berlin",
              "juste": "in Berlin",
              "pourquoi": "Lieu où l'on est : in + nom de ville. Nach Berlin indique une direction ; zu Berlin est vieilli.",
              "regle": "Être à Berlin : <b>in</b> Berlin ; aller à : nach.",
              "ex": "Sie wohnt in Hamburg.",
              "exfr": "Elle habite à Hambourg.",
              "carte": {
                "fr": "à Berlin",
                "en": "in Berlin"
              },
              "test": "Zu Berlin fordert die Polizeigewerkschaft ein vollständiges Verbot in ganz Deutschland."
            },
            {
              "re": [
                "reklamier\\w*|fragt( nach)?|bittet"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "reklamiert",
              "juste": "fordert",
              "pourquoi": "Reklamieren, c'est se plaindre d'un produit défectueux, et fragen poser une question. Réclamer une mesure : fordern ou verlangen + accusatif.",
              "regle": "Réclamer : <b>fordern</b>, verlangen.",
              "ex": "Die Bürger fordern mehr Sicherheit.",
              "exfr": "Les citoyens réclament plus de sécurité.",
              "carte": {
                "fr": "réclamer",
                "en": "fordern, verlangen"
              },
              "test": "In Berlin reklamiert die Polizeigewerkschaft ein vollständiges Verbot in ganz Deutschland."
            }
          ]
        },
        {
          "fr": "le syndicat de la police",
          "en": "die Polizeigewerkschaft",
          "pts": 1,
          "pourquoi": "Le syndicat : die Gewerkschaft, féminin comme tous les noms en -schaft. Mot composé : c'est le dernier élément qui donne le genre.",
          "ok": [
            "die (berliner |deutsche )?(polizeigewerkschaft|gewerkschaft der polizei|polizei gewerkschaft)"
          ],
          "fautes": [
            {
              "re": [
                "syndikat\\w*|syndikat der polizei|polizeisyndikat|syndicat\\w*"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "das Polizeisyndikat",
              "juste": "die Polizeigewerkschaft",
              "pourquoi": "Faux ami : ein Syndikat est une organisation criminelle ou un cartel. Le syndicat de salariés est die Gewerkschaft.",
              "regle": "Le syndicat : <b>die Gewerkschaft</b>.",
              "ex": "Die Gewerkschaft ruft zum Streik auf.",
              "exfr": "Le syndicat appelle à la grève.",
              "carte": {
                "fr": "un syndicat",
                "en": "die Gewerkschaft (-en)"
              },
              "test": "In Berlin fordert das Polizeisyndikat ein vollständiges Verbot in ganz Deutschland."
            },
            {
              "re": [
                "(der|das|ein) ((berliner|deutsche) )?(polizeigewerkschaft|gewerkschaft)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "der Polizeigewerkschaft",
              "juste": "die Polizeigewerkschaft",
              "pourquoi": "Les noms en -schaft sont toujours féminins : die Gewerkschaft, die Mannschaft. Au nominatif, l'article est die.",
              "regle": "Noms en <b>-schaft</b> : féminins.",
              "ex": "Die Gesellschaft verändert sich.",
              "exfr": "La société change.",
              "lecon": {
                "n": 4,
                "ancre": "formation",
                "titre": "Majuscule, genre et nombre"
              },
              "carte": {
                "fr": "le syndicat",
                "en": "die Gewerkschaft"
              },
              "test": "In Berlin fordert der Polizeigewerkschaft ein vollständiges Verbot in ganz Deutschland."
            }
          ]
        },
        {
          "fr": "une interdiction totale",
          "en": "ein vollständiges Verbot",
          "pts": 1.25,
          "pourquoi": "Das Verbot est neutre : après ein, l'adjectif prend la marque -es à l'accusatif, ein vollständiges Verbot.",
          "ok": [
            "(ein|das) ((bundesweites|deutschlandweites|bundesweite) )?((vollständiges|komplettes|totales|generelles|absolutes|völliges|striktes|umfassendes|vollständige|komplette|totale|generelle) ((bundesweites|deutschlandweites) )?verbot|totalverbot)( [a-z]+)?|das (vollständige|komplette|totale|generelle) verbot"
          ],
          "fautes": [
            {
              "re": [
                "(eine|einen) ([a-zäöüß]+ )?(verbot|totalverbot)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "eine … Verbot",
              "juste": "ein … Verbot",
              "pourquoi": "Verbot est neutre (das Verbot), même si « interdiction » est féminin en français : ein Verbot, au nominatif comme à l'accusatif.",
              "regle": "<b>das</b> Verbot (neutre).",
              "ex": "Die Stadt plant ein Verbot.",
              "exfr": "La ville prévoit une interdiction.",
              "lecon": {
                "n": 5,
                "ancre": "formation",
                "titre": "Les cas et l'article"
              },
              "carte": {
                "fr": "une interdiction",
                "en": "das Verbot (-e)"
              },
              "test": "In Berlin fordert die Polizeigewerkschaft eine vollständige Verbot in ganz Deutschland."
            },
            {
              "re": [
                "ein (total|völlig|komplett|vollständig|vollständige|totale|komplette|völlige|generelle|generell|vollständiger|totaler|kompletter) verbot"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "ein vollständig Verbot",
              "juste": "ein vollständiges Verbot",
              "pourquoi": "Ein ne montre pas le genre neutre : c'est l'adjectif qui porte la marque, -es. Ein vollständiges Verbot, ein neues Gesetz.",
              "regle": "ein + adjectif <b>-es</b> + nom neutre.",
              "ex": "Das ist ein großes Problem.",
              "exfr": "C'est un grand problème.",
              "lecon": {
                "n": 11,
                "ancre": "formation",
                "titre": "Attribut, adverbe ou épithète ?"
              },
              "carte": {
                "fr": "une interdiction totale",
                "en": "ein vollständiges Verbot"
              },
              "test": "In Berlin fordert die Polizeigewerkschaft ein vollständig Verbot in ganz Deutschland."
            },
            {
              "re": [
                "interdikt\\w*|interdiktion|verbietung|verboten"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "Interdiktion",
              "juste": "Verbot",
              "pourquoi": "Interdiktion n'est pas employé en ce sens. Le nom tiré de verbieten est das Verbot ; verboten est le participe, « interdit ».",
              "regle": "Interdire : verbieten → <b>das Verbot</b>.",
              "ex": "Das Verbot gilt ab Januar.",
              "exfr": "L'interdiction s'applique à partir de janvier.",
              "carte": {
                "fr": "l'interdiction",
                "en": "das Verbot (-e)"
              },
              "test": "In Berlin fordert die Polizeigewerkschaft ein vollständiges Interdiktion in ganz Deutschland."
            }
          ]
        },
        {
          "fr": "dans toute l'Allemagne",
          "en": "in ganz Deutschland",
          "pts": 0.75,
          "pourquoi": "Toute l'Allemagne : ganz Deutschland. Ganz reste invariable devant un nom de pays ou de ville sans article.",
          "ok": [
            "(in|für) ganz deutschland|(deutschlandweit|bundesweit)(es|e)?|im ganzen land|auf ganz deutschland"
          ],
          "fautes": [
            {
              "re": [
                "(alles|alle|allem|ganze|ganzes|ganzen|ganzem|ganzer|gesamte|gesamt) deutschland"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "in alles Deutschland",
              "juste": "in ganz Deutschland",
              "pourquoi": "Devant un nom de pays ou de ville sans article, « tout » se dit ganz, sans aucune terminaison : ganz Europa, ganz Berlin.",
              "regle": "Tout + pays : <b>ganz</b>, invariable.",
              "ex": "Ganz Europa feiert.",
              "exfr": "Toute l'Europe fait la fête.",
              "carte": {
                "fr": "toute l'Allemagne",
                "en": "ganz Deutschland"
              },
              "test": "In Berlin fordert die Polizeigewerkschaft ein vollständiges Verbot in alles Deutschland."
            }
          ]
        }
      ]
    },
    {
      "fr": "Il a [[lancé]] une pétition qui a [[dépassé]] les 3,5 millions de [[signatures]].",
      "cartes": [],
      "aides": [
        {
          "fr": "lancer (une pétition)",
          "en": "starten, ins Leben rufen"
        },
        {
          "fr": "dépasser (un chiffre)",
          "en": "überschreiten (überschritt, überschritten)"
        },
        {
          "fr": "une signature",
          "en": "die Unterschrift (-en)"
        }
      ],
      "proposition": "Sie hat eine Petition gestartet, die die Marke von 3,5 Millionen Unterschriften überschritten hat.",
      "autres": [
        "Diese startete eine Petition, die mehr als 3,5 Millionen Unterschriften erhalten hat."
      ],
      "tests": [
        "Sie hat eine Petition ins Leben gerufen, die 3,5 Millionen Unterschriften überschritten hat.",
        "Die Gewerkschaft hat eine Petition gestartet, die über 3,5 Millionen Unterschriften gesammelt hat.",
        "Sie hat eine Petition initiiert, die die 3,5 Millionen Unterschriften überschritt."
      ],
      "morceaux": [
        {
          "fr": "Il a",
          "en": "Sie hat",
          "pts": 0.75,
          "pourquoi": "« Il » reprend le syndicat de la phrase précédente : die Gewerkschaft est féminin, donc sie. Parfait avec haben, car starten a un complément d'objet.",
          "ok": [
            "(sie|diese|die (polizei)?gewerkschaft|die gewerkschaft der polizei) hat",
            "(sie|diese|die (polizei)?gewerkschaft) (startete|initiierte|lancierte|rief)"
          ],
          "fautes": [
            {
              "re": [
                "(er|es) (hat|startete|initiierte|lancierte|rief)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "Er hat",
              "juste": "Sie hat",
              "pourquoi": "Le pronom prend le genre du nom allemand, pas du nom français. Le syndicat = die Gewerkschaft : on le reprend par sie.",
              "regle": "Pronom = <b>genre du nom allemand</b>.",
              "ex": "Die Regierung zögert. Sie will warten.",
              "exfr": "Le gouvernement hésite. Il veut attendre.",
              "lecon": {
                "n": 6,
                "ancre": "formation",
                "titre": "Les pronoms personnels"
              },
              "carte": {
                "fr": "il (le syndicat)",
                "en": "sie (die Gewerkschaft)"
              },
              "test": "Er hat eine Petition gestartet, die die Marke von 3,5 Millionen Unterschriften überschritten hat."
            },
            {
              "re": [
                "(sie|diese|gewerkschaft) (ist|haben|habt|hatt)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "Sie ist",
              "juste": "Sie hat",
              "pourquoi": "Starten avec un complément d'objet (eine Petition) forme son parfait avec haben. Sein est réservé aux déplacements et aux changements d'état.",
              "regle": "Verbe avec objet direct : <b>haben</b>.",
              "ex": "Er hat ein Projekt gestartet.",
              "exfr": "Il a lancé un projet.",
              "lecon": {
                "n": 16,
                "ancre": "s2",
                "titre": "Le parfait aux six personnes"
              },
              "carte": {
                "fr": "il a lancé",
                "en": "er / sie hat gestartet"
              },
              "test": "Sie ist eine Petition gestartet, die die Marke von 3,5 Millionen Unterschriften überschritten hat."
            }
          ]
        },
        {
          "fr": "lancé une pétition",
          "en": "eine Petition gestartet",
          "pts": 1,
          "pourquoi": "Le participe II se place à la fin du groupe : eine Petition gestartet. Petition est féminin, comme tous les noms en -tion.",
          "ok": [
            "eine petition (gestartet|lanciert|initiiert|eingeleitet|aufgesetzt|ins leben gerufen|auf den weg gebracht|eingereicht)|(startete|initiierte|lancierte) eine petition|rief eine petition ins leben"
          ],
          "fautes": [
            {
              "re": [
                "hat (gestartet|lanciert|initiiert|geworfen) eine"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "hat gestartet eine Petition",
              "juste": "hat eine Petition gestartet",
              "pourquoi": "Au parfait, l'auxiliaire est en deuxième position et le participe ferme la proposition : hat … gestartet.",
              "regle": "hat … <b>participe à la fin</b>.",
              "ex": "Sie haben gestern einen Brief geschrieben.",
              "exfr": "Ils ont écrit une lettre hier.",
              "lecon": {
                "n": 16,
                "ancre": "s4",
                "titre": "La place de l'auxiliaire et du participe"
              },
              "carte": {
                "fr": "il a lancé une pétition",
                "en": "er hat eine Petition gestartet"
              },
              "test": "Sie hat gestartet eine Petition, die die Marke von 3,5 Millionen Unterschriften überschritten hat."
            },
            {
              "re": [
                "geworfen|gelanciert|gestarten|gestart|gelauncht|abgeschossen"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "geworfen",
              "juste": "gestartet",
              "pourquoi": "Werfen, c'est lancer une balle. Pour une initiative : starten ou ins Leben rufen. Les verbes en -ieren ne prennent pas ge- (lanciert).",
              "regle": "Lancer (une initiative) : <b>starten</b>.",
              "ex": "Die Firma hat eine Kampagne gestartet.",
              "exfr": "L'entreprise a lancé une campagne.",
              "carte": {
                "fr": "lancer (une initiative)",
                "en": "starten"
              },
              "test": "Sie hat eine Petition geworfen, die die Marke von 3,5 Millionen Unterschriften überschritten hat."
            },
            {
              "re": [
                "(ein|einen|das|der) petition"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "ein Petition",
              "juste": "eine Petition",
              "pourquoi": "Les noms en -tion sont féminins : die Petition, die Nation, die Situation. À l'accusatif : eine Petition.",
              "regle": "Noms en <b>-tion</b> : féminins.",
              "ex": "Die Petition ist erfolgreich.",
              "exfr": "La pétition a du succès.",
              "lecon": {
                "n": 4,
                "ancre": "formation",
                "titre": "Majuscule, genre et nombre"
              },
              "carte": {
                "fr": "une pétition",
                "en": "die Petition (-en)"
              },
              "test": "Sie hat ein Petition gestartet, die die Marke von 3,5 Millionen Unterschriften überschritten hat."
            }
          ]
        },
        {
          "fr": "qui a dépassé",
          "en": "die … überschritten hat",
          "pts": 1.25,
          "pourquoi": "Relative : pronom die (la pétition, sujet) et verbe conjugué tout à la fin, après le participe. Überschreiten est inséparable : pas de ge-.",
          "ok": [
            "(gestartet|lanciert|initiiert|eingeleitet|aufgesetzt|gerufen|gebracht|petition|leben|eingereicht) die( [a-zäöüß0-9]+){2,12} ((überschritten|übertroffen|erreicht|gesammelt|bekommen|erhalten|überstiegen) hat|überschritt|übertraf|überstieg|erreichte|sammelte|erhielt)"
          ],
          "fautes": [
            {
              "re": [
                "die hat( [a-zäöüß0-9]+){1,12}|die( [a-zäöüß0-9]+){1,10} hat (überschritten|übertroffen|erreicht|gesammelt|bekommen|erhalten|überstiegen)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "die hat … überschritten",
              "juste": "die … überschritten hat",
              "pourquoi": "Dans une relative, comme dans toute subordonnée, le verbe conjugué va à la dernière place, même après le participe : …, die … überschritten hat.",
              "regle": "Relative : <b>verbe conjugué à la fin</b>.",
              "ex": "Das ist der Mann, der mich angerufen hat.",
              "exfr": "C'est l'homme qui m'a appelé.",
              "lecon": {
                "n": 22,
                "ancre": "s2",
                "titre": "La déclinaison du pronom relatif"
              },
              "carte": {
                "fr": "qui a dépassé",
                "en": "die … überschritten hat"
              },
              "test": "Sie hat eine Petition gestartet, die hat die Marke von 3,5 Millionen Unterschriften überschritten."
            },
            {
              "re": [
                "(gestartet|gerufen|initiiert|lanciert) (das|dass|der|den|welcher|wer|was)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "…, das",
              "juste": "…, die",
              "pourquoi": "Le pronom relatif prend le genre de son antécédent : die Petition, die… Dass, avec deux s, est la conjonction « que ».",
              "regle": "Antécédent féminin → <b>die</b>.",
              "ex": "Die Stadt, die ich liebe, ist Berlin.",
              "exfr": "La ville que j'aime est Berlin.",
              "lecon": {
                "n": 22,
                "ancre": "s2",
                "titre": "La déclinaison du pronom relatif"
              },
              "carte": {
                "fr": "la pétition qui",
                "en": "die Petition, die"
              },
              "test": "Sie hat eine Petition gestartet, das die Marke von 3,5 Millionen Unterschriften überschritten hat."
            },
            {
              "re": [
                "übergeschritten|übergeschreitet|überschreitet hat|gepasst|depassiert|übergegangen"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "übergeschritten",
              "juste": "überschritten",
              "pourquoi": "Dans überschreiten, über- est inséparable et non accentué : le participe ne prend pas ge-. Überschreiten, überschritt, überschritten.",
              "regle": "Préfixe inséparable : <b>pas de ge-</b>.",
              "ex": "Die Zahl hat eine Million überschritten.",
              "exfr": "Le nombre a dépassé un million.",
              "lecon": {
                "n": 10,
                "ancre": "formation",
                "titre": "Les verbes à particule"
              },
              "carte": {
                "fr": "dépassé (participe)",
                "en": "überschritten"
              },
              "test": "Sie hat eine Petition gestartet, die die Marke von 3,5 Millionen Unterschriften übergeschritten hat."
            }
          ]
        },
        {
          "fr": "les 3,5 millions de signatures",
          "en": "3,5 Millionen Unterschriften",
          "pts": 1,
          "pourquoi": "Virgule décimale comme en français. Die Million prend le pluriel : 3,5 Millionen. La signature : die Unterschrift.",
          "ok": [
            "(3 5|dreieinhalb) (millionen|mio) (von )?unterschriften"
          ],
          "fautes": [
            {
              "re": [
                "(3 5|dreieinhalb) million"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "3,5 Million",
              "juste": "3,5 Millionen",
              "pourquoi": "Million est un nom féminin : il prend une majuscule et, au-dessus de un, le pluriel Millionen (eine Million, 3,5 Millionen).",
              "regle": "eine Million, zwei <b>Millionen</b>.",
              "ex": "Berlin hat fast vier Millionen Einwohner.",
              "exfr": "Berlin compte presque quatre millions d'habitants.",
              "lecon": {
                "n": 30,
                "ancre": "s2",
                "titre": "Former les nombres composés"
              },
              "carte": {
                "fr": "3,5 millions",
                "en": "3,5 Millionen"
              },
              "test": "Sie hat eine Petition gestartet, die die Marke von 3,5 Million Unterschriften überschritten hat."
            },
            {
              "re": [
                "signatur|signaturen|signature|signatures"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "Signaturen",
              "juste": "Unterschriften",
              "pourquoi": "Signatur est technique (signature numérique, cote de livre). Au bas d'une pétition, on met une Unterschrift, de unterschreiben, « signer ».",
              "regle": "La signature : <b>die Unterschrift</b>.",
              "ex": "Ihre Unterschrift fehlt noch.",
              "exfr": "Il manque encore votre signature.",
              "carte": {
                "fr": "une signature",
                "en": "die Unterschrift (-en)"
              },
              "test": "Sie hat eine Petition gestartet, die die Marke von 3,5 Millionen Signaturen überschritten hat."
            }
          ]
        }
      ]
    },
    {
      "fr": "Chaque année la police de Berlin [[mobilise]] 3 000 policiers [[supplémentaires]], indique le [[porte-parole]] du syndicat.",
      "cartes": [],
      "aides": [
        {
          "fr": "mobiliser (des policiers)",
          "en": "einsetzen (setzt … ein), mobilisieren"
        },
        {
          "fr": "supplémentaire",
          "en": "zusätzlich"
        },
        {
          "fr": "un porte-parole",
          "en": "der Sprecher (-)"
        }
      ],
      "proposition": "Jedes Jahr setzt die Berliner Polizei 3.000 zusätzliche Polizisten ein, sagt der Sprecher der Gewerkschaft.",
      "autres": [
        "Jedes Jahr mobilisiert die Berliner Polizei 3.000 weitere Polizeibeamte, so der Sprecher der Gewerkschaft."
      ],
      "tests": [
        "Die Polizei in Berlin mobilisiert jedes Jahr 3.000 zusätzliche Polizisten, erklärt der Sprecher der Gewerkschaft.",
        "Laut dem Sprecher der Gewerkschaft setzt die Berliner Polizei jedes Jahr zusätzlich 3.000 Beamte ein.",
        "Jedes Jahr bietet die Berliner Polizei 3.000 zusätzliche Polizisten auf, erklärt der Gewerkschaftssprecher."
      ],
      "morceaux": [
        {
          "fr": "Chaque année",
          "en": "Jedes Jahr",
          "pts": 0.75,
          "pourquoi": "Chaque : jeder, jede, jedes. Jahr est neutre, et le complément de temps se met à l'accusatif : jedes Jahr.",
          "ok": [
            "jedes jahr|alljährlich|jährlich|in jedem jahr|jahr für jahr"
          ],
          "fautes": [
            {
              "re": [
                "(jeder|jeden|jede) jahr|jedem jahr (die|setzt|mobilisiert)|alle jahr"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "jeden Jahr",
              "juste": "jedes Jahr",
              "pourquoi": "Jahr est neutre : jedes Jahr. On dit jeden Tag (masculin), jede Woche (féminin), jedes Jahr (neutre).",
              "regle": "jeden Tag, jede Woche, <b>jedes Jahr</b>.",
              "ex": "Jedes Jahr fahren wir nach Wien.",
              "exfr": "Chaque année, nous allons à Vienne.",
              "lecon": {
                "n": 5,
                "ancre": "emplois",
                "titre": "Les der-Wörter : dieser, jeder, welcher"
              },
              "carte": {
                "fr": "chaque année",
                "en": "jedes Jahr"
              },
              "test": "Jeden Jahr setzt die Berliner Polizei 3.000 zusätzliche Polizisten ein, sagt der Sprecher der Gewerkschaft."
            }
          ]
        },
        {
          "fr": "la police de Berlin mobilise",
          "en": "setzt die Berliner Polizei … ein",
          "pts": 1.5,
          "pourquoi": "Jedes Jahr occupe la première place : verbe, puis sujet. Einsetzen est séparable : setzt … ein. De Berlin : Berliner, invariable, toujours avec majuscule.",
          "ok": [
            "(setzt|bietet|zieht|stellt) (jedes jahr |jährlich )?die (berliner polizei|polizei (von|in) berlin|polizei berlins|polizei aus berlin)( [a-zäöüß0-9]+){1,9} (ein|auf|zusammen|bereit|ab)",
            "mobilisiert (jedes jahr |jährlich )?die (berliner polizei|polizei (von|in) berlin|polizei berlins|polizei aus berlin)",
            "die (berliner polizei|polizei (von|in) berlin|polizei berlins|polizei aus berlin) (jedes jahr )?mobilisiert",
            "die (berliner polizei|polizei (von|in) berlin|polizei berlins|polizei aus berlin) (setzt|bietet|zieht|stellt)( [a-zäöüß0-9]+){1,10} (ein|auf|zusammen|bereit|ab)"
          ],
          "fautes": [
            {
              "re": [
                "(jedes|jeder|jeden|jede) jahr (die|der) ((berliner polizei|polizei (von|in) berlin|polizei berlins|polizei aus berlin)|polizei)"
              ],
              "type": "grammaire",
              "pts": 0.75,
              "faux": "Jedes Jahr die Polizei setzt",
              "juste": "Jedes Jahr setzt die Polizei",
              "pourquoi": "Après un complément de temps en tête, le verbe vient aussitôt : Jedes Jahr (1) setzt (2) die Polizei… Le français garde sujet puis verbe, l'allemand non.",
              "regle": "Complément en tête → <b>verbe, puis sujet</b>.",
              "ex": "Heute regnet es in Berlin.",
              "exfr": "Aujourd'hui, il pleut à Berlin.",
              "lecon": {
                "n": 3,
                "ancre": "formation",
                "titre": "Une place fixe pour le verbe"
              },
              "carte": {
                "fr": "chaque année, la police mobilise",
                "en": "jedes Jahr setzt die Polizei … ein"
              },
              "test": "Jedes Jahr die Berliner Polizei setzt 3.000 zusätzliche Polizisten ein, sagt der Sprecher der Gewerkschaft."
            },
            {
              "re": [
                "einsetzt (die|der|3000|jedes|jährlich)|(polizei|jahr) einsetzt"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "einsetzt",
              "juste": "setzt … ein",
              "pourquoi": "Einsetzen est un verbe à particule séparable : dans une principale, ein- se détache et va à la fin (setzt … ein).",
              "regle": "einsetzen → er <b>setzt … ein</b>.",
              "ex": "Die Stadt setzt mehr Busse ein.",
              "exfr": "La ville met en service plus de bus.",
              "lecon": {
                "n": 10,
                "ancre": "structures",
                "titre": "Les verbes à particule séparable"
              },
              "carte": {
                "fr": "elle mobilise",
                "en": "sie setzt … ein"
              },
              "test": "Jedes Jahr einsetzt die Berliner Polizei 3.000 zusätzliche Polizisten, sagt der Sprecher der Gewerkschaft."
            },
            {
              "re": [
                "mobilisier\\b|mobilisieren die|setzen die"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "setzen",
              "juste": "setzt",
              "pourquoi": "Die Polizei est un singulier en allemand comme en français : le verbe se met à la troisième personne du singulier, setzt.",
              "regle": "die Polizei + verbe au <b>singulier</b>.",
              "ex": "Die Polizei sucht Zeugen.",
              "exfr": "La police cherche des témoins.",
              "lecon": {
                "n": 1,
                "ancre": "formation",
                "titre": "La formation du présent"
              },
              "carte": {
                "fr": "la police mobilise",
                "en": "die Polizei setzt … ein"
              },
              "test": "Jedes Jahr setzen die Berliner Polizei 3.000 zusätzliche Polizisten ein, sagt der Sprecher der Gewerkschaft."
            }
          ]
        },
        {
          "fr": "3 000 policiers supplémentaires",
          "en": "3.000 zusätzliche Polizisten",
          "pts": 1,
          "pourquoi": "Pas d'article : l'adjectif prend la marque de l'accusatif pluriel, -e, zusätzliche. Der Polizist fait son pluriel en -en. Milliers séparés par un point.",
          "ok": [
            "(3000|dreitausend) (zusätzliche|weitere|extra) (polizisten|polizeibeamte|polizeikräfte|beamte|einsatzkräfte|polizistinnen und polizisten|polizeibeamten)|zusätzlich (3000|dreitausend) (polizisten|polizeibeamte|polizeikräfte|beamte|einsatzkräfte|polizistinnen und polizisten|polizeibeamten)|(3000|dreitausend) (polizisten|polizeibeamte|polizeikräfte|beamte|einsatzkräfte|polizistinnen und polizisten|polizeibeamten) (zusätzlich|mehr|extra)|(3000|dreitausend) mehr (polizisten|polizeibeamte|polizeikräfte|beamte|einsatzkräfte|polizistinnen und polizisten|polizeibeamten)"
          ],
          "fautes": [
            {
              "re": [
                "supplementär\\w*|suplementar\\w*|supplementäre|supplementar\\w*|supplementare"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "supplementäre",
              "juste": "zusätzliche",
              "pourquoi": "Supplémentaire se dit zusätzlich (de zusätzlich, « en ajout »), ou weitere devant un pluriel. Supplementär appartient à la langue savante.",
              "regle": "Supplémentaire : <b>zusätzlich</b>, weiter-.",
              "ex": "Wir brauchen zusätzliche Lehrer.",
              "exfr": "Nous avons besoin de professeurs supplémentaires.",
              "carte": {
                "fr": "supplémentaire",
                "en": "zusätzlich"
              },
              "test": "Jedes Jahr setzt die Berliner Polizei 3.000 supplementäre Polizisten ein, sagt der Sprecher der Gewerkschaft."
            },
            {
              "re": [
                "3000 (zusätzlichen|zusätzlicher|zusätzlich|weiteren) (polizisten|polizeibeamte|beamte|polizeikräfte|polizeibeamten)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "zusätzlichen Polizisten",
              "juste": "zusätzliche Polizisten",
              "pourquoi": "Après un nombre seul, sans article, l'adjectif prend les marques de l'article : -e au nominatif et à l'accusatif pluriel. 3.000 zusätzliche Polizisten.",
              "regle": "Nombre + adjectif <b>-e</b> + pluriel.",
              "ex": "Drei neue Schulen öffnen im Herbst.",
              "exfr": "Trois nouvelles écoles ouvrent à l'automne.",
              "lecon": {
                "n": 11,
                "ancre": "formation",
                "titre": "Attribut, adverbe ou épithète ?"
              },
              "carte": {
                "fr": "3 000 policiers supplémentaires",
                "en": "3.000 zusätzliche Polizisten"
              },
              "test": "Jedes Jahr setzt die Berliner Polizei 3.000 zusätzlichen Polizisten ein, sagt der Sprecher der Gewerkschaft."
            },
            {
              "re": [
                "(zusätzliche|weitere|3000) (polizist|polizister|policier|policiers|polizei|polizisters)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "Polizist",
              "juste": "Polizisten",
              "pourquoi": "Polizist est un masculin faible : il prend -en à tous les cas sauf au nominatif singulier, et au pluriel. Der Polizist, die Polizisten.",
              "regle": "der Polizist, die <b>Polizisten</b>.",
              "ex": "Zwei Polizisten wurden verletzt.",
              "exfr": "Deux policiers ont été blessés.",
              "lecon": {
                "n": 4,
                "ancre": "formation",
                "titre": "Majuscule, genre et nombre"
              },
              "carte": {
                "fr": "un policier",
                "en": "der Polizist (-en, -en)"
              },
              "test": "Jedes Jahr setzt die Berliner Polizei 3.000 zusätzliche Polizist ein, sagt der Sprecher der Gewerkschaft."
            }
          ]
        },
        {
          "fr": "indique le porte-parole du syndicat",
          "en": "sagt der Sprecher der Gewerkschaft",
          "pts": 0.75,
          "pourquoi": "Incise : le verbe passe avant le sujet, sagt der Sprecher. Du syndicat : génitif féminin, der Gewerkschaft.",
          "ok": [
            "(sagt|sagte|erklärt|erklärte|so|berichtet|betont|laut|meint|informiert|nach angaben des|wie) (der |dem |des )?((presse)?sprecher(s)? der (polizei)?gewerkschaft|gewerkschaftssprecher(s)?)|(gibt|teilt) der ((presse)?sprecher der (polizei)?gewerkschaft|gewerkschaftssprecher)( [a-z]+)? (an|mit)|der ((presse)?sprecher der (polizei)?gewerkschaft|gewerkschaftssprecher) (sagt|erklärt|berichtet|teilt mit)"
          ],
          "fautes": [
            {
              "re": [
                "(ein|auf|polizisten|beamte) der (sprecher|gewerkschaftssprecher)( der gewerkschaft)? (sagt|erklärt|teilt|gibt|berichtet)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "der Sprecher sagt",
              "juste": "sagt der Sprecher",
              "pourquoi": "La phrase citée occupe la première place, donc le verbe de l'incise vient aussitôt après : …, sagt der Sprecher.",
              "regle": "Incise : <b>verbe, puis sujet</b>.",
              "ex": "„Das ist gefährlich“, sagt der Arzt.",
              "exfr": "« C'est dangereux », dit le médecin.",
              "lecon": {
                "n": 3,
                "ancre": "formation",
                "titre": "Une place fixe pour le verbe"
              },
              "carte": {
                "fr": "indique le porte-parole",
                "en": "sagt der Sprecher"
              },
              "test": "Jedes Jahr setzt die Berliner Polizei 3.000 zusätzliche Polizisten ein, der Sprecher der Gewerkschaft sagt."
            },
            {
              "re": [
                "sprecher (des|von der|vom|von dem|die) gewerkschafts?"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "des Gewerkschaft",
              "juste": "der Gewerkschaft",
              "pourquoi": "Die Gewerkschaft est féminin : au génitif, l'article devient der et le nom ne change pas. Des … -s est réservé au masculin et au neutre.",
              "regle": "Génitif féminin : <b>der</b> + nom.",
              "ex": "Der Chef der Firma ist zurückgetreten.",
              "exfr": "Le patron de l'entreprise a démissionné.",
              "lecon": {
                "n": 5,
                "ancre": "formation",
                "titre": "Les cas et l'article"
              },
              "carte": {
                "fr": "le porte-parole du syndicat",
                "en": "der Sprecher der Gewerkschaft"
              },
              "test": "Jedes Jahr setzt die Berliner Polizei 3.000 zusätzliche Polizisten ein, sagt der Sprecher des Gewerkschaft."
            },
            {
              "re": [
                "(indiziert|zeigt|anzeigt|indikiert)( an)?|portwort|mundstück|trageswort|wortträger"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "zeigt",
              "juste": "sagt",
              "pourquoi": "Zeigen, c'est montrer du doigt ou faire voir. Pour des paroles rapportées : sagen, erklären, ou mitteilen (teilt … mit).",
              "regle": "Indiquer (dire) : <b>sagen, erklären, mitteilen</b>.",
              "ex": "Der Minister erklärt seine Pläne.",
              "exfr": "Le ministre explique ses projets.",
              "carte": {
                "fr": "indiquer (dire)",
                "en": "sagen, erklären, mitteilen"
              },
              "test": "Jedes Jahr setzt die Berliner Polizei 3.000 zusätzliche Polizisten ein, zeigt der Sprecher der Gewerkschaft."
            }
          ]
        }
      ]
    }
  ]
};
