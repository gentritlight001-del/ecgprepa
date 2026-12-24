/* Thème du jour d'espagnol, 24 décembre 2026 (voir CLAUDE.md, « Thème du jour »), le premier thème d'espagnol.
   Phrases du propriétaire, tirées du Monde, « Au Pérou, au moins 61 morts et 60 disparus, selon le dernier bilan de la
   nouvelle coulée de boue, provoquée par des pluies liées à El Niño » (23 décembre 2026) :
   https://www.lemonde.fr/international/article/2026/12/23/au-perou-au-moins-54-morts-et-60-disparus-selon-le-dernier-bilan-de-la-nouvelle-coulee-de-boue-provoquee-par-des-pluies-liees-a-el-nino_6824909_3211.html
   ((…)) = mot d'une carte du paquet d'espagnol (cartes, dans l'ordre) ; [[…]] = mot nouveau (aides, dans l'ordre).
   Motifs `ok` et `re` : expressions régulières en minuscules, sans accents ni ñ (n), nombres en chiffres, jamais de tiret
   (flashcards/theme-correcteur.js) ; les accents sont contrôlés à part, d'après la proposition, les « autres » et les tests. */
window.ECG_THEMES_DONNEES = window.ECG_THEMES_DONNEES || {};
window.ECG_THEMES_DONNEES["espagnol/2026-12-24"] = {
  "langue": "espagnol",
  "date": "2026-12-24",
  "titre": "Pérou : au moins 61 morts dans une coulée de boue",
  "source": {
    "media": "Le Monde",
    "titre": "Au Pérou, au moins 61 morts et 60 disparus, selon le dernier bilan de la nouvelle coulée de boue, provoquée par des pluies liées à El Niño",
    "date": "23 décembre 2026",
    "url": "https://www.lemonde.fr/international/article/2026/12/23/au-perou-au-moins-54-morts-et-60-disparus-selon-le-dernier-bilan-de-la-nouvelle-coulee-de-boue-provoquee-par-des-pluies-liees-a-el-nino_6824909_3211.html"
  },
  "phrases": [
    {
      "fr": "Au moins 61 personnes sont mortes et 60 autres sont encore disparues dans une [[coulée de boue]] qui a [[enseveli]] des véhicules circulant sur une route des Andes, dans le sud-est du Pérou.",
      "cartes": [],
      "aides": [
        {
          "fr": "une coulée de boue",
          "en": "un alud de lodo (au Pérou : un huaico)"
        },
        {
          "fr": "ensevelir (recouvrir entièrement)",
          "en": "sepultar"
        }
      ],
      "proposition": "Al menos 61 personas murieron y otras 60 siguen desaparecidas en un alud de lodo que sepultó vehículos que circulaban por una carretera de los Andes, en el sureste de Perú.",
      "autres": [
        "Por lo menos 61 personas han muerto y otras 60 continúan desaparecidas en un huaico que sepultó vehículos que transitaban por una carretera andina, en el sudeste del Perú."
      ],
      "tests": [
        "Han muerto al menos 61 personas y otras 60 siguen desaparecidas tras un deslizamiento de barro que sepultó varios vehículos que circulaban por una carretera de los Andes, en el sureste de Perú.",
        "Al menos 61 personas fallecieron y otras 60 personas todavía están desaparecidas en una avalancha de lodo que enterró vehículos que viajaban por una vía de los Andes, al sureste del Perú."
      ],
      "morceaux": [
        {
          "fr": "Au moins 61 personnes sont mortes",
          "en": "Al menos 61 personas murieron",
          "pts": 1,
          "pourquoi": "Au moins : al menos (ou por lo menos). Mourir : morir, verbe irrégulier (o devient u au passé simple : murieron) ; un fait daté qui vient d'avoir lieu se met au passé simple (murieron) ou au passé composé (han muerto).",
          "ok": [
            "(al|por lo) menos 61 personas (murieron|han muerto|fallecieron|han fallecido|perdieron la vida|han perdido la vida|resultaron muertas|han resultado muertas|estan muertas)",
            "(murieron|han muerto|fallecieron|han fallecido|perdieron la vida|han perdido la vida|resultaron muertas|han resultado muertas|estan muertas) (al|por lo) menos 61 personas"
          ],
          "fautes": [
            {
              "re": [
                "(son|eran) (muertas|muertos)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "son muertas",
              "juste": "murieron / han muerto",
              "test": "Al menos 61 personas son muertas y otras 60 siguen desaparecidas en un alud de lodo que sepultó vehículos que circulaban por una carretera de los Andes, en el sureste de Perú.",
              "pourquoi": "Le français conjugue mourir avec être, pas l'espagnol : tous les temps composés se font avec haber (han muerto). Son muertas se lit comme « elles sont tuées », un passif, et ne dit pas qu'elles sont mortes dans la coulée.",
              "regle": "Mourir : <b>murieron</b> ou <b>han muerto</b>, jamais ser muerto.",
              "ex": "Tres personas murieron en el accidente.",
              "exfr": "Trois personnes sont mortes dans l'accident.",
              "lecon": {
                "n": 9,
                "ancre": "formation",
                "titre": "La formation du passé composé"
              },
              "carte": {
                "fr": "ils sont morts",
                "en": "murieron, han muerto"
              }
            },
            {
              "re": [
                "morido",
                "morieron",
                "morion",
                "murido"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "han morido",
              "juste": "han muerto",
              "test": "Al menos 61 personas han morido y otras 60 siguen desaparecidas en un alud de lodo que sepultó vehículos que circulaban por una carretera de los Andes, en el sureste de Perú.",
              "pourquoi": "Morir a un participe irrégulier, muerto (han muerto), et un passé simple où le o devient u : murió, murieron. Morido et morieron n'existent pas.",
              "regle": "morir : participe <b>muerto</b>, passé simple <b>murieron</b>.",
              "ex": "Han muerto dos rescatistas.",
              "exfr": "Deux sauveteurs sont morts.",
              "lecon": {
                "n": 9,
                "ancre": "participios",
                "titre": "Les participes irréguliers"
              },
              "carte": {
                "fr": "mort (participe de morir)",
                "en": "muerto"
              }
            },
            {
              "re": [
                "a menos (de )?61"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "a menos 61",
              "juste": "al menos 61",
              "test": "A menos 61 personas murieron y otras 60 siguen desaparecidas en un alud de lodo que sepultó vehículos que circulaban por una carretera de los Andes, en el sureste de Perú.",
              "pourquoi": "A menos de, a menos que signifient « à moins de, à moins que » (a menos que llueva : à moins qu'il ne pleuve). A menos 61 personas ne veut rien dire ; « au moins » se dit al menos ou por lo menos.",
              "regle": "Au moins : <b>al menos</b>, <b>por lo menos</b>.",
              "ex": "Al menos diez casas quedaron destruidas.",
              "exfr": "Au moins dix maisons ont été détruites.",
              "carte": {
                "fr": "au moins",
                "en": "al menos, por lo menos"
              }
            }
          ]
        },
        {
          "fr": "et 60 autres sont encore disparues",
          "en": "y otras 60 siguen desaparecidas",
          "pts": 0.75,
          "pourquoi": "Otro se place avant le nombre : otras 60 (« 60 autres »). Être encore disparu est un état qui dure : seguir + participe (siguen desaparecidas) ou estar todavía.",
          "ok": [
            "y (otras|otros) 60 (personas )?(siguen|continuan|permanecen|estan todavia|estan aun|todavia estan|aun estan|aun siguen|todavia siguen|siguen estando) (desaparecidas|desaparecidos)",
            "y 60 (personas )?mas (siguen|continuan|permanecen|estan todavia|estan aun|todavia estan|aun estan) (desaparecidas|desaparecidos)"
          ],
          "fautes": [
            {
              "re": [
                "y 60 (otras|otros)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "60 otras",
              "juste": "otras 60",
              "test": "Al menos 61 personas murieron y 60 otras siguen desaparecidas en un alud de lodo que sepultó vehículos que circulaban por una carretera de los Andes, en el sureste de Perú.",
              "pourquoi": "En espagnol, otro se met devant le nombre : otras 60 personas, otros dos heridos. 60 otras calque l'ordre français et sonne faux.",
              "regle": "<b>otros / otras + nombre</b> : otras 60 personas.",
              "ex": "Otros dos heridos fueron trasladados al hospital.",
              "exfr": "Deux autres blessés ont été transportés à l'hôpital.",
              "carte": {
                "fr": "60 autres",
                "en": "otras 60"
              }
            },
            {
              "re": [
                "(son|son todavia|son aun|todavia son|aun son|siguen siendo) (desaparecidas|desaparecidos)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "son todavía desaparecidas",
              "juste": "siguen desaparecidas",
              "test": "Al menos 61 personas murieron y otras 60 son todavía desaparecidas en un alud de lodo que sepultó vehículos que circulaban por una carretera de los Andes, en el sureste de Perú.",
              "pourquoi": "Ser + participe fait un passif (une action subie), estar + participe décrit l'état qui en résulte. Être disparu est un état : están (todavía) desaparecidas, ou mieux siguen desaparecidas.",
              "regle": "État qui résulte d'un fait : <b>estar + participe</b> (ou seguir + participe).",
              "ex": "Las carreteras siguen cortadas.",
              "exfr": "Les routes sont toujours coupées.",
              "lecon": {
                "n": 2,
                "ancre": "estar",
                "titre": "Quand employer estar ?"
              },
              "carte": {
                "fr": "être porté disparu",
                "en": "estar desaparecido"
              }
            },
            {
              "re": [
                "disparecid\\w*",
                "disparid\\w*",
                "disparad\\w*"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "disparecidas",
              "juste": "desaparecidas",
              "test": "Al menos 61 personas murieron y otras 60 siguen disparecidas en un alud de lodo que sepultó vehículos que circulaban por una carretera de los Andes, en el sureste de Perú.",
              "pourquoi": "Disparaître se dit desaparecer, avec le préfixe des- (comme deshacer) : desaparecido, « disparu ». Disparecido n'existe pas, et disparado veut dire « tiré » (disparar : tirer avec une arme).",
              "regle": "Disparaître : <b>desaparecer</b> ; un disparu : un desaparecido.",
              "ex": "Decenas de personas desaparecieron en la riada.",
              "exfr": "Des dizaines de personnes ont disparu dans la crue.",
              "carte": {
                "fr": "disparu",
                "en": "desaparecido"
              }
            }
          ]
        },
        {
          "fr": "dans une coulée de boue qui a enseveli des véhicules",
          "en": "en un alud de lodo que sepultó vehículos",
          "pts": 1,
          "pourquoi": "Une coulée de boue : un alud (masculin) de lodo, ou au Pérou un huaico. Ensevelir : sepultar (comme sepultura, « la sépulture »). « Des » devant un nom pluriel ne se traduit pas : sepultó vehículos.",
          "ok": [
            "(en|por|tras|bajo|a causa de|debido a|durante) (un (alud|deslizamiento|huaico|huayco|aluvion|flujo|torrente|desprendimiento|corrimiento)|una (avalancha|corriente|riada|colada|mazamorra)) de (lodo|barro)( y piedras)? (que|el cual|la cual) (sepulto|ha sepultado|enterro|ha enterrado|cubrio|ha cubierto|soterro|ha soterrado) (varios |unos |algunos |numerosos )?vehiculos",
            "(en|por|tras|bajo|a causa de|debido a|durante) un (huaico|huayco) (que|el cual) (sepulto|ha sepultado|enterro|ha enterrado|cubrio|ha cubierto|soterro|ha soterrado) (varios |unos |algunos |numerosos )?vehiculos"
          ],
          "fautes": [
            {
              "re": [
                "ensevel\\w*"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "ensevelió",
              "juste": "sepultó",
              "test": "Al menos 61 personas murieron y otras 60 siguen desaparecidas en un alud de lodo que ensevelió vehículos que circulaban por una carretera de los Andes, en el sureste de Perú.",
              "pourquoi": "Ensevelir n'existe pas en espagnol. On dit sepultar (de la même famille que sepultura, « la sépulture ») ou enterrar, « mettre sous terre ».",
              "regle": "Ensevelir : <b>sepultar</b>, enterrar.",
              "ex": "La nieve sepultó varias casas.",
              "exfr": "La neige a enseveli plusieurs maisons.",
              "carte": {
                "fr": "ensevelir",
                "en": "sepultar"
              }
            },
            {
              "re": [
                "(sepulto|ha sepultado|enterro|ha enterrado|cubrio|ha cubierto) (de|des|de los) vehiculos"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "sepultó de vehículos",
              "juste": "sepultó vehículos",
              "test": "Al menos 61 personas murieron y otras 60 siguen desaparecidas en un alud de lodo que sepultó de vehículos que circulaban por una carretera de los Andes, en el sureste de Perú.",
              "pourquoi": "Le « des » indéfini du français ne se traduit pas : sepultó vehículos (ou unos vehículos). De vehículos se lirait comme un complément de nom, « de véhicules ».",
              "regle": "« Des » (article indéfini pluriel) : <b>rien</b>, ou unos / unas.",
              "ex": "Encontraron cuerpos en el río.",
              "exfr": "On a trouvé des corps dans la rivière.",
              "carte": {
                "fr": "des (article indéfini pluriel)",
                "en": "rien, ou unos / unas"
              }
            },
            {
              "re": [
                "una (alud|deslizamiento|huaico|huayco|aluvion|flujo|torrente|desprendimiento|corrimiento)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "una alud",
              "juste": "un alud",
              "test": "Al menos 61 personas murieron y otras 60 siguen desaparecidas en una alud de lodo que sepultó vehículos que circulaban por una carretera de los Andes, en el sureste de Perú.",
              "pourquoi": "Alud est masculin en espagnol (el alud de nieve, l'avalanche), comme deslizamiento ou huaico : un alud de lodo. Le genre de « coulée » ne compte pas.",
              "regle": "<b>el alud</b>, el deslizamiento, el huaico : masculins.",
              "ex": "El alud bloqueó la carretera.",
              "exfr": "La coulée a bloqué la route.",
              "carte": {
                "fr": "une coulée de boue",
                "en": "un alud de lodo (masculin)"
              }
            }
          ]
        },
        {
          "fr": "circulant sur une route des Andes",
          "en": "que circulaban por una carretera de los Andes",
          "pts": 0.75,
          "pourquoi": "Un participe présent qui qualifie un nom devient une relative (que circulaban), jamais un gérondif. Imparfait, car c'est le décor de la catastrophe. Circuler sur une route : circular por (on passe par la route).",
          "ok": [
            "que (circulaban|transitaban|viajaban|pasaban|iban|avanzaban|estaban circulando|estaban transitando) (por|en) (una )?(carretera|ruta|via) (de los andes|en los andes|andina)"
          ],
          "fautes": [
            {
              "re": [
                "vehiculos (circulando|transitando|viajando|pasando|yendo)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "vehículos circulando",
              "juste": "vehículos que circulaban",
              "test": "Al menos 61 personas murieron y otras 60 siguen desaparecidas en un alud de lodo que sepultó vehículos circulando por una carretera de los Andes, en el sureste de Perú.",
              "pourquoi": "Le gérondif espagnol dit ce que fait le sujet du verbe, jamais une qualité d'un nom : vehículos circulando se lit comme une légende de photo, sans lien avec la phrase. Après un nom, on passe par une relative : vehículos que circulaban.",
              "regle": "« -ant » qui qualifie un nom : <b>que + verbe</b> (vehículos que circulaban).",
              "ex": "Rescataron a los pasajeros que viajaban en el autobús.",
              "exfr": "On a secouru les passagers voyageant dans le bus.",
              "lecon": {
                "n": 6,
                "ancre": "comparaison",
                "titre": "Les pièges du gérondif"
              },
              "carte": {
                "fr": "des véhicules circulant sur une route",
                "en": "vehículos que circulaban por una carretera"
              }
            },
            {
              "re": [
                "(circulaban|transitaban|viajaban|pasaban|iban|circularon) sobre"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "circulaban sobre",
              "juste": "circulaban por",
              "test": "Al menos 61 personas murieron y otras 60 siguen desaparecidas en un alud de lodo que sepultó vehículos que circulaban sobre una carretera de los Andes, en el sureste de Perú.",
              "pourquoi": "« Sur une route » marque le trajet : l'espagnol dit por (circular por una carretera, pasear por la calle). Sobre décrit une chose posée sur une autre.",
              "regle": "Circuler sur une route : <b>circular por</b> una carretera.",
              "ex": "Los camiones circulan por la autopista.",
              "exfr": "Les camions circulent sur l'autoroute.",
              "carte": {
                "fr": "circuler sur une route",
                "en": "circular por una carretera"
              }
            },
            {
              "re": [
                "que (circularon|transitaron|viajaron|pasaron|fueron)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "que circularon",
              "juste": "que circulaban",
              "test": "Al menos 61 personas murieron y otras 60 siguen desaparecidas en un alud de lodo que sepultó vehículos que circularon por una carretera de los Andes, en el sureste de Perú.",
              "pourquoi": "Les véhicules étaient en train de rouler quand la coulée est arrivée : c'est le décor, donc l'imparfait (circulaban). Le passé simple circularon raconterait un trajet fini.",
              "regle": "Action en cours quand survient l'événement : <b>imparfait</b>.",
              "ex": "Mientras los coches circulaban, se derrumbó el cerro.",
              "exfr": "Alors que les voitures roulaient, la colline s'est effondrée.",
              "lecon": {
                "n": 11,
                "ancre": "emplois",
                "titre": "Quand employer l’imparfait ?"
              },
              "carte": {
                "fr": "ils circulaient",
                "en": "circulaban"
              }
            },
            {
              "re": [
                "(de|en) las andes"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "de las Andes",
              "juste": "de los Andes",
              "test": "Al menos 61 personas murieron y otras 60 siguen desaparecidas en un alud de lodo que sepultó vehículos que circulaban por una carretera de las Andes, en el sureste de Perú.",
              "pourquoi": "Les Andes sont masculines en espagnol : los Andes (sous-entendu los montes Andes), comme los Alpes, los Pirineos.",
              "regle": "<b>los Andes</b>, los Alpes, los Pirineos : masculins.",
              "ex": "Los Andes atraviesan Perú de norte a sur.",
              "exfr": "Les Andes traversent le Pérou du nord au sud.",
              "carte": {
                "fr": "les Andes",
                "en": "los Andes"
              }
            }
          ]
        },
        {
          "fr": "dans le sud-est du Pérou",
          "en": "en el sureste de Perú",
          "pts": 0.5,
          "pourquoi": "Sud-est : sureste (ou sudeste), en un seul mot, masculin comme tous les points cardinaux. Le Pérou : Perú, avec ou sans article (el Perú est fréquent au Pérou même).",
          "ok": [
            "(en el|al) (sureste|sudeste|sur este) (de|del) peru",
            "(en el|al) (sureste|sudeste) peruano"
          ],
          "fautes": [
            {
              "re": [
                "sud est\\w*",
                "sudest"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "sud-este",
              "juste": "sureste",
              "test": "Al menos 61 personas murieron y otras 60 siguen desaparecidas en un alud de lodo que sepultó vehículos que circulaban por una carretera de los Andes, en el sud-este de Perú.",
              "pourquoi": "Sud n'est pas un mot espagnol : le sud se dit el sur, et le sud-est el sureste (ou el sudeste), en un seul mot.",
              "regle": "Le sud-est : <b>el sureste</b> (ou el sudeste).",
              "ex": "Las lluvias golpean el sureste del país.",
              "exfr": "Les pluies frappent le sud-est du pays.",
              "carte": {
                "fr": "le sud-est",
                "en": "el sureste"
              }
            },
            {
              "re": [
                "(en la|a la) (sureste|sudeste|sur este)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "en la sureste",
              "juste": "en el sureste",
              "test": "Al menos 61 personas murieron y otras 60 siguen desaparecidas en un alud de lodo que sepultó vehículos que circulaban por una carretera de los Andes, en la sureste de Perú.",
              "pourquoi": "Les points cardinaux sont masculins : el norte, el sur, el sureste. En el sureste de Perú.",
              "regle": "Points cardinaux : <b>masculins</b> (el sureste).",
              "ex": "El huaico golpeó el sur del país.",
              "exfr": "La coulée a frappé le sud du pays.",
              "carte": {
                "fr": "le sud-est",
                "en": "el sureste"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "La catastrophe s’est produite à San Gaban, dans le département de Puno, à 1 400 kilomètres de Lima, [[à la suite de]] pluies torrentielles que les autorités attribuent au phénomène climatique El Niño.",
      "cartes": [],
      "aides": [
        {
          "fr": "à la suite de",
          "en": "tras, a raíz de"
        }
      ],
      "proposition": "La catástrofe se produjo en San Gabán, en el departamento de Puno, a 1400 kilómetros de Lima, tras unas lluvias torrenciales que las autoridades atribuyen al fenómeno climático El Niño.",
      "autres": [
        "La tragedia ocurrió en San Gaban, en la región de Puno, a 1.400 kilómetros de Lima, a raíz de unas lluvias torrenciales que las autoridades achacan al fenómeno climático El Niño."
      ],
      "tests": [
        "La catástrofe tuvo lugar en San Gabán, en el departamento de Puno, a unos 1400 km de Lima, como consecuencia de lluvias torrenciales que las autoridades atribuyen al fenómeno meteorológico El Niño.",
        "La catástrofe ha ocurrido en San Gabán, en el departamento de Puno, a mil cuatrocientos kilómetros de Lima, después de fuertes lluvias torrenciales que las autoridades vinculan con el fenómeno climático de El Niño."
      ],
      "morceaux": [
        {
          "fr": "La catastrophe s’est produite à San Gaban",
          "en": "La catástrofe se produjo en San Gabán",
          "pts": 1,
          "pourquoi": "Se produire : producirse, irrégulier au passé simple (se produjo, comme conducir → condujo). Sans mouvement, « à » devant un lieu se dit en : en San Gabán.",
          "ok": [
            "la (catastrofe|tragedia) (se produjo|se ha producido|ocurrio|ha ocurrido|sucedio|ha sucedido|tuvo lugar|ha tenido lugar|acontecio) en (la localidad de |el distrito de |el pueblo de )?san gaban"
          ],
          "fautes": [
            {
              "re": [
                "(se produjo|se ha producido|ocurrio|ha ocurrido|sucedio|ha sucedido|tuvo lugar|ha tenido lugar|acontecio|se producio) a san gaban"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "se produjo a San Gabán",
              "juste": "se produjo en San Gabán",
              "test": "La catástrofe se produjo a San Gabán, en el departamento de Puno, a 1400 kilómetros de Lima, tras unas lluvias torrenciales que las autoridades atribuyen al fenómeno climático El Niño.",
              "pourquoi": "Sans mouvement, le lieu où se passe quelque chose s'introduit par en : ocurrió en San Gabán, vivo en Lima. A marque la direction (voy a Lima), d'où le contresens de a San Gabán.",
              "regle": "Lieu où l'on est : <b>en</b> ; direction : <b>a</b>.",
              "ex": "El accidente ocurrió en Cusco.",
              "exfr": "L'accident s'est produit à Cuzco.",
              "carte": {
                "fr": "à (lieu où l'on est)",
                "en": "en (ocurrió en San Gabán)"
              }
            },
            {
              "re": [
                "producio",
                "producieron",
                "producido el"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "se produció",
              "juste": "se produjo",
              "test": "La catástrofe se produció en San Gabán, en el departamento de Puno, a 1400 kilómetros de Lima, tras unas lluvias torrenciales que las autoridades atribuyen al fenómeno climático El Niño.",
              "pourquoi": "Producir fait partie des prétérits forts : se produjo, se produjeron, sans accent, comme conducir → condujo ou traducir → tradujo. Produció n'existe pas.",
              "regle": "producir → <b>se produjo</b> (passé simple fort, sans accent).",
              "ex": "El derrumbe se produjo de madrugada.",
              "exfr": "L'effondrement s'est produit à l'aube.",
              "lecon": {
                "n": 10,
                "ancre": "irregulares",
                "titre": "Les verbes irréguliers du passé simple"
              },
              "carte": {
                "fr": "elle s'est produite",
                "en": "se produjo"
              }
            },
            {
              "re": [
                "(la|una) (catastrofa|catastrofia)",
                "el catastrofe"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "la catastrofa",
              "juste": "la catástrofe",
              "test": "La catastrofa se produjo en San Gabán, en el departamento de Puno, a 1400 kilómetros de Lima, tras unas lluvias torrenciales que las autoridades atribuyen al fenómeno climático El Niño.",
              "pourquoi": "Catástrofe garde le -e final du français, avec un accent sur -tás- : la catástrofe, féminin.",
              "regle": "<b>la catástrofe</b> (féminin, accent sur -tás-).",
              "ex": "La catástrofe dejó a miles de familias sin hogar.",
              "exfr": "La catastrophe a laissé des milliers de familles sans abri.",
              "carte": {
                "fr": "la catastrophe",
                "en": "la catástrofe"
              }
            }
          ]
        },
        {
          "fr": "dans le département de Puno",
          "en": "en el departamento de Puno",
          "pts": 0.5,
          "pourquoi": "Le Pérou est divisé en departamentos (on dit aussi regiones) : en el departamento de Puno.",
          "ok": [
            "en el departamento (peruano |andino )?de puno",
            "en la region (peruana |andina )?de puno"
          ],
          "fautes": [
            {
              "re": [
                "departemento",
                "departimiento",
                "departamiento",
                "departemiento",
                "departament"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "departemento",
              "juste": "departamento",
              "test": "La catástrofe se produjo en San Gabán, en el departemento de Puno, a 1400 kilómetros de Lima, tras unas lluvias torrenciales que las autoridades atribuyen al fenómeno climático El Niño.",
              "pourquoi": "Le mot espagnol est departamento, avec un a après departa- : c'est le nom des grandes circonscriptions du Pérou, de la Colombie ou de l'Uruguay.",
              "regle": "Le département : <b>el departamento</b>.",
              "ex": "Puno es un departamento del sur de Perú.",
              "exfr": "Puno est un département du sud du Pérou.",
              "carte": {
                "fr": "le département",
                "en": "el departamento"
              }
            },
            {
              "re": [
                "(en la|la) departamento"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "en la departamento",
              "juste": "en el departamento",
              "test": "La catástrofe se produjo en San Gabán, en la departamento de Puno, a 1400 kilómetros de Lima, tras unas lluvias torrenciales que las autoridades atribuyen al fenómeno climático El Niño.",
              "pourquoi": "Departamento est masculin, comme presque tous les noms en -mento (el momento, el documento) : en el departamento.",
              "regle": "Noms en -mento : <b>masculins</b> (el departamento).",
              "ex": "El Gobierno declaró la emergencia en el departamento.",
              "exfr": "Le gouvernement a déclaré l'état d'urgence dans le département.",
              "carte": {
                "fr": "le département",
                "en": "el departamento (masculin)"
              }
            }
          ]
        },
        {
          "fr": "à 1 400 kilomètres de Lima",
          "en": "a 1400 kilómetros de Lima",
          "pts": 0.75,
          "pourquoi": "Une distance se marque par a : a 1400 kilómetros de Lima. En espagnol, un nombre de quatre chiffres s'écrit sans séparateur (1400) ; kilómetro prend un accent sur -ló-.",
          "ok": [
            "a (unos |mas de |casi |aproximadamente |alrededor de |cerca de )?1400 (kilometros|km) (de|de distancia de|al sureste de|al sur de) lima"
          ],
          "fautes": [
            {
              "re": [
                "kilometres",
                "kilometers",
                "kilometras",
                "kilometers"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "kilometres",
              "juste": "kilómetros",
              "test": "La catástrofe se produjo en San Gabán, en el departamento de Puno, a 1400 kilometres de Lima, tras unas lluvias torrenciales que las autoridades atribuyen al fenómeno climático El Niño.",
              "pourquoi": "Kilomètre se dit kilómetro, avec un o final et un accent sur -ló- (comme metro, el metro).",
              "regle": "<b>el kilómetro</b>, los kilómetros.",
              "ex": "El pueblo está a 30 kilómetros de la frontera.",
              "exfr": "Le village est à 30 kilomètres de la frontière.",
              "carte": {
                "fr": "le kilomètre",
                "en": "el kilómetro"
              }
            },
            {
              "re": [
                "puno (es )?1400"
              ],
              "type": "oubli",
              "pts": 0.5,
              "faux": "Puno, 1400 kilómetros",
              "juste": "Puno, a 1400 kilómetros",
              "test": "La catástrofe se produjo en San Gabán, en el departamento de Puno, 1400 kilómetros de Lima, tras unas lluvias torrenciales que las autoridades atribuyen al fenómeno climático El Niño.",
              "pourquoi": "La distance s'introduit par a : a 1400 kilómetros de Lima (« à 1 400 kilomètres »). Sans a, la phrase ne dit plus où se trouve le lieu.",
              "regle": "Distance : <b>a + nombre + de</b> (a 1400 kilómetros de Lima).",
              "ex": "Machu Picchu está a 80 kilómetros de Cusco.",
              "exfr": "Le Machu Picchu est à 80 kilomètres de Cuzco.",
              "carte": {
                "fr": "à 1 400 km de Lima",
                "en": "a 1400 kilómetros de Lima"
              }
            }
          ]
        },
        {
          "fr": "à la suite de pluies torrentielles",
          "en": "tras unas lluvias torrenciales",
          "pts": 0.75,
          "pourquoi": "À la suite de : tras (« après ») ou a raíz de, a consecuencia de (« à cause de »). Torrentiel : torrencial, pluriel torrenciales.",
          "ok": [
            "(tras|despues de|a raiz de|como consecuencia de|a consecuencia de|debido a|por|a causa de|como resultado de|luego de|producto de|provocada por|causada por|desencadenada por) (unas |las |intensas |fuertes )?(lluvias|precipitaciones|aguaceros) (torrenciales|diluvianas)"
          ],
          "fautes": [
            {
              "re": [
                "a la (suite|siguiente|seguida|secuela|sequela) de"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "a la seguida de",
              "juste": "tras",
              "test": "La catástrofe se produjo en San Gabán, en el departamento de Puno, a 1400 kilómetros de Lima, a la seguida de unas lluvias torrenciales que las autoridades atribuyen al fenómeno climático El Niño.",
              "pourquoi": "À la suite de n'a pas d'équivalent mot à mot : a la seguida de, a la siguiente de n'existent pas. Selon le lien, on dit tras (« après ») ou a raíz de, a consecuencia de (« à cause de »).",
              "regle": "À la suite de : <b>tras</b>, <b>a raíz de</b>, a consecuencia de.",
              "ex": "Tras las lluvias, el río se desbordó.",
              "exfr": "À la suite des pluies, la rivière a débordé.",
              "carte": {
                "fr": "à la suite de",
                "en": "tras, a raíz de"
              }
            },
            {
              "re": [
                "torrentiales",
                "torrentieles",
                "torrencieles",
                "torrenciels"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "torrentiales",
              "juste": "torrenciales",
              "test": "La catástrofe se produjo en San Gabán, en el departamento de Puno, a 1400 kilómetros de Lima, tras unas lluvias torrentiales que las autoridades atribuyen al fenómeno climático El Niño.",
              "pourquoi": "Torrentiel se dit torrencial (pluriel torrenciales), avec un c, comme le nom el torrente donne torrencial.",
              "regle": "Torrentiel : <b>torrencial</b>, torrenciales.",
              "ex": "Las lluvias torrenciales inundaron la ciudad.",
              "exfr": "Les pluies torrentielles ont inondé la ville.",
              "carte": {
                "fr": "torrentiel",
                "en": "torrencial"
              }
            },
            {
              "re": [
                "pluvias",
                "pluvia"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "pluvias",
              "juste": "lluvias",
              "test": "La catástrofe se produjo en San Gabán, en el departamento de Puno, a 1400 kilómetros de Lima, tras unas pluvias torrenciales que las autoridades atribuyen al fenómeno climático El Niño.",
              "pourquoi": "La pluie se dit la lluvia : le groupe pl- du latin devient ll- en espagnol (pluvia → lluvia, plorare → llorar).",
              "regle": "La pluie : <b>la lluvia</b> ; pleuvoir : llover.",
              "ex": "Las lluvias de verano son cada vez más intensas.",
              "exfr": "Les pluies d'été sont de plus en plus intenses.",
              "carte": {
                "fr": "la pluie",
                "en": "la lluvia"
              }
            }
          ]
        },
        {
          "fr": "que les autorités attribuent au phénomène climatique El Niño",
          "en": "que las autoridades atribuyen al fenómeno climático El Niño",
          "pts": 1,
          "pourquoi": "Attribuer : atribuir, qui prend un y au présent (atribuyen), comme tous les verbes en -uir. Au : a + el = al. Phénomène climatique : fenómeno climático, deux mots avec accent.",
          "ok": [
            "que las autoridades (atribuyen|achacan|vinculan|relacionan|asocian|imputan) (al|con el) fenomeno (climatico|meteorologico) (de )?el nino",
            "(atribuidas|achacadas|vinculadas|asociadas) por las autoridades (al|con el) fenomeno (climatico|meteorologico) (de )?el nino"
          ],
          "fautes": [
            {
              "re": [
                "atribuen",
                "attribuen",
                "atribuin",
                "atribuien"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "atribuen",
              "juste": "atribuyen",
              "test": "La catástrofe se produjo en San Gabán, en el departamento de Puno, a 1400 kilómetros de Lima, tras unas lluvias torrenciales que las autoridades atribuen al fenómeno climático El Niño.",
              "pourquoi": "Les verbes en -uir ajoutent un y devant les terminaisons en a, e, o : atribuir → atribuyen, comme construir → construyen ou incluir → incluyen.",
              "regle": "Verbes en -uir : <b>atribuyen</b>, construyen, incluyen.",
              "ex": "Los expertos atribuyen la sequía al cambio climático.",
              "exfr": "Les experts attribuent la sécheresse au changement climatique.",
              "carte": {
                "fr": "ils attribuent",
                "en": "atribuyen"
              }
            },
            {
              "re": [
                "a el fenomeno"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "a el fenómeno",
              "juste": "al fenómeno",
              "test": "La catástrofe se produjo en San Gabán, en el departamento de Puno, a 1400 kilómetros de Lima, tras unas lluvias torrenciales que las autoridades atribuyen a el fenómeno climático El Niño.",
              "pourquoi": "A + el se contracte toujours en al : al fenómeno. Seul un nom propre qui commence par El, avec sa majuscule, peut rester séparé (a El Niño), mais ici l'article porte sur fenómeno.",
              "regle": "<b>a + el = al</b>, de + el = del.",
              "ex": "La crisis se atribuye al alza de los precios.",
              "exfr": "La crise est attribuée à la hausse des prix.",
              "carte": {
                "fr": "au phénomène",
                "en": "al fenómeno"
              }
            },
            {
              "re": [
                "(el|al|del) (fenomena|fenomene|phenomeno|fenomen)"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "el fenomena",
              "juste": "el fenómeno",
              "test": "La catástrofe se produjo en San Gabán, en el departamento de Puno, a 1400 kilómetros de Lima, tras unas lluvias torrenciales que las autoridades atribuyen al fenómena climático El Niño.",
              "pourquoi": "Phénomène se dit el fenómeno : f et non ph, terminaison -o, accent sur -nó-. C'est un nom masculin.",
              "regle": "Le phénomène : <b>el fenómeno</b>.",
              "ex": "El Niño es un fenómeno climático del Pacífico.",
              "exfr": "El Niño est un phénomène climatique du Pacifique.",
              "carte": {
                "fr": "le phénomène",
                "en": "el fenómeno"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "La puissance de la coulée de boue et de pierres a provoqué [[l’effondrement]] de la route interocéanique, qui relie le Pérou au Brésil, sur plus de 200 mètres.",
      "cartes": [],
      "aides": [
        {
          "fr": "l'effondrement",
          "en": "el derrumbe, el hundimiento"
        }
      ],
      "proposition": "La fuerza del alud de lodo y piedras provocó el derrumbe de la carretera Interoceánica, que une Perú con Brasil, a lo largo de más de 200 metros.",
      "autres": [
        "La violencia del huaico de lodo y piedras causó el hundimiento de la carretera Interoceánica, que conecta el Perú con Brasil, en más de 200 metros."
      ],
      "tests": [
        "La potencia del deslizamiento de barro y de piedras ha provocado el colapso de la carretera interoceánica, que une a Perú con Brasil, en un tramo de más de 200 metros.",
        "La fuerza de la avalancha de lodo y rocas ocasionó el desplome de la vía Interoceánica, la cual comunica Perú y Brasil, a lo largo de más de doscientos metros."
      ],
      "morceaux": [
        {
          "fr": "La puissance de la coulée de boue et de pierres",
          "en": "La fuerza del alud de lodo y piedras",
          "pts": 1,
          "pourquoi": "La puissance d'un phénomène naturel : la fuerza, la potencia ou la violencia. De + el = del (alud est masculin). Après y, la préposition de peut se répéter ou non : de lodo y (de) piedras.",
          "ok": [
            "la (fuerza|potencia|violencia|intensidad|magnitud) (del (alud|deslizamiento|huaico|huayco|aluvion|flujo|torrente|desprendimiento|corrimiento)|de la (avalancha|corriente|riada|colada|mazamorra)) de (lodo|barro) y (de )?(piedras|rocas)",
            "el (poder|empuje|impacto) (del (alud|deslizamiento|huaico|huayco|aluvion|flujo|torrente|desprendimiento|corrimiento)|de la (avalancha|corriente|riada|colada|mazamorra)) de (lodo|barro) y (de )?(piedras|rocas)"
          ],
          "fautes": [
            {
              "re": [
                "de el (alud|deslizamiento|huaico|huayco|aluvion|flujo|torrente|desprendimiento|corrimiento)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "de el alud",
              "juste": "del alud",
              "test": "La fuerza de el alud de lodo y piedras provocó el derrumbe de la carretera Interoceánica, que une Perú con Brasil, a lo largo de más de 200 metros.",
              "pourquoi": "De + el se contracte toujours en del : la fuerza del alud. De el ne se rencontre que devant un nom propre qui commence par El (de El Salvador).",
              "regle": "<b>de + el = del</b>, a + el = al.",
              "ex": "La fuerza del agua arrancó el puente.",
              "exfr": "La force de l'eau a emporté le pont.",
              "carte": {
                "fr": "de la coulée",
                "en": "del alud"
              }
            },
            {
              "re": [
                "de la (alud|deslizamiento|huaico|huayco|aluvion|flujo|torrente|desprendimiento|corrimiento)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "de la alud",
              "juste": "del alud",
              "test": "La fuerza de la alud de lodo y piedras provocó el derrumbe de la carretera Interoceánica, que une Perú con Brasil, a lo largo de más de 200 metros.",
              "pourquoi": "Alud, deslizamiento, huaico sont masculins : del alud. Le genre de « coulée » ne passe pas en espagnol.",
              "regle": "<b>el alud</b> : masculin, donc del alud.",
              "ex": "El alud arrasó con todo a su paso.",
              "exfr": "La coulée a tout emporté sur son passage.",
              "carte": {
                "fr": "une coulée de boue",
                "en": "un alud de lodo (masculin)"
              }
            },
            {
              "re": [
                "puisanza",
                "puisancia",
                "puissancia",
                "puisanzia",
                "puissanza"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "la puisanza",
              "juste": "la fuerza",
              "test": "La puisanza del alud de lodo y piedras provocó el derrumbe de la carretera Interoceánica, que une Perú con Brasil, a lo largo de más de 200 metros.",
              "pourquoi": "« Puissance » n'a pas de calque en espagnol. Pour un phénomène naturel, on parle de la fuerza, de la potencia ou de la violencia.",
              "regle": "La puissance (d'un phénomène) : <b>la fuerza</b>, la potencia.",
              "ex": "La fuerza del viento derribó varios árboles.",
              "exfr": "La puissance du vent a abattu plusieurs arbres.",
              "carte": {
                "fr": "la puissance (d'un phénomène)",
                "en": "la fuerza, la potencia"
              }
            }
          ]
        },
        {
          "fr": "a provoqué l’effondrement de la route interocéanique",
          "en": "provocó el derrumbe de la carretera Interoceánica",
          "pts": 1.25,
          "pourquoi": "Fait daté et achevé : passé simple (provocó, avec l'accent qui le distingue de provoco, « je provoque ») ou passé composé (ha provocado). L'effondrement : el derrumbe ou el hundimiento, masculins. La Interoceánica est le nom de la route, d'où l'accord au féminin.",
          "ok": [
            "(provoco|causo|ocasiono|produjo|ha provocado|ha causado|ha ocasionado|ha producido|desencadeno|ha desencadenado) el (derrumbe|hundimiento|colapso|desplome|derrumbamiento|desmoronamiento) de la (carretera|ruta|via|autopista) interoceanica"
          ],
          "fautes": [
            {
              "re": [
                "efondr\\w*",
                "efundr\\w*",
                "enfondr\\w*",
                "esfondr\\w*",
                "efondamiento"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "el efondramiento",
              "juste": "el derrumbe",
              "test": "La fuerza del alud de lodo y piedras provocó el efondramiento de la carretera Interoceánica, que une Perú con Brasil, a lo largo de más de 200 metros.",
              "pourquoi": "Effondrement n'a pas de calque : une route qui s'effondre se derrumba ou se hunde, d'où el derrumbe ou el hundimiento.",
              "regle": "S'effondrer : <b>derrumbarse</b>, hundirse ; l'effondrement : <b>el derrumbe</b>.",
              "ex": "El derrumbe del puente dejó aislado al pueblo.",
              "exfr": "L'effondrement du pont a isolé le village.",
              "carte": {
                "fr": "l'effondrement",
                "en": "el derrumbe"
              }
            },
            {
              "re": [
                "(provoco|causo|ocasiono|produjo|ha provocado|ha causado|ha ocasionado|ha producido) la (derrumbe|hundimiento|colapso|desplome|derrumbamiento)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "la derrumbe",
              "juste": "el derrumbe",
              "test": "La fuerza del alud de lodo y piedras provocó la derrumbe de la carretera Interoceánica, que une Perú con Brasil, a lo largo de más de 200 metros.",
              "pourquoi": "Derrumbe, hundimiento, colapso sont masculins : el derrumbe. L'effondrement est masculin en français aussi, mais le féminin de carretera, juste après, fait souvent dérailler.",
              "regle": "<b>el derrumbe</b>, el hundimiento : masculins.",
              "ex": "El hundimiento de la mina dejó diez muertos.",
              "exfr": "L'effondrement de la mine a fait dix morts.",
              "carte": {
                "fr": "l'effondrement",
                "en": "el derrumbe (masculin)"
              }
            },
            {
              "re": [
                "(carretera|ruta|via) interoceanico"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "la carretera interoceánico",
              "juste": "la carretera Interoceánica",
              "test": "La fuerza del alud de lodo y piedras provocó el derrumbe de la carretera interoceánico, que une Perú con Brasil, a lo largo de más de 200 metros.",
              "pourquoi": "L'adjectif s'accorde avec carretera, féminin : la carretera Interoceánica. C'est d'ailleurs le nom officiel de la route, souvent écrit avec une majuscule.",
              "regle": "L'adjectif s'accorde en genre : <b>la carretera Interoceánica</b>.",
              "ex": "La carretera Panamericana recorre todo el continente.",
              "exfr": "La route panaméricaine parcourt tout le continent.",
              "carte": {
                "fr": "la route interocéanique",
                "en": "la carretera Interoceánica"
              }
            }
          ]
        },
        {
          "fr": "qui relie le Pérou au Brésil",
          "en": "que une Perú con Brasil",
          "pts": 1,
          "pourquoi": "Relier deux lieux : unir, conectar ou comunicar A con B. Le relatif sujet qui renvoie à une chose est que. Perú et Brasil se passent souvent d'article.",
          "ok": [
            "(que|la cual|y que) (une|conecta|enlaza|comunica|vincula) (a )?(el )?peru (con|y|a|al) (el )?brasil",
            "(que|la cual) (une|conecta|enlaza|comunica|vincula) (a )?(el )?brasil (con|y) (el )?peru"
          ],
          "fautes": [
            {
              "re": [
                "(que|quien|la cual) (relie|relia|relien|religa)"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "que relia",
              "juste": "que une",
              "test": "La fuerza del alud de lodo y piedras provocó el derrumbe de la carretera Interoceánica, que relia Perú con Brasil, a lo largo de más de 200 metros.",
              "pourquoi": "Relier se dit unir, conectar ou comunicar : la carretera une Perú con Brasil. Relia et relie ne sont pas espagnols.",
              "regle": "Relier deux lieux : <b>unir</b> / <b>conectar</b> A con B.",
              "ex": "El puente une las dos orillas del río.",
              "exfr": "Le pont relie les deux rives de la rivière.",
              "carte": {
                "fr": "relier (deux lieux)",
                "en": "unir, conectar"
              }
            },
            {
              "re": [
                "quien (une|conecta|enlaza|comunica|vincula|relia|relie)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "quien une",
              "juste": "que une",
              "test": "La fuerza del alud de lodo y piedras provocó el derrumbe de la carretera Interoceánica, quien une Perú con Brasil, a lo largo de más de 200 metros.",
              "pourquoi": "Quien ne renvoie qu'à des personnes. Après une chose (la carretera), le relatif sujet est que : la carretera, que une Perú con Brasil.",
              "regle": "Relatif sujet : <b>que</b> ; quien seulement pour une personne.",
              "ex": "Es una ruta que conecta tres países.",
              "exfr": "C'est une route qui relie trois pays.",
              "carte": {
                "fr": "qui (pour une chose)",
                "en": "que"
              }
            }
          ]
        },
        {
          "fr": "sur plus de 200 mètres",
          "en": "a lo largo de más de 200 metros",
          "pts": 0.75,
          "pourquoi": "« Sur » une distance marque une étendue : a lo largo de (« tout le long de ») ou en, en un tramo de (« sur un tronçon de »). Devant un nombre, « plus de » se dit más de.",
          "ok": [
            "(a lo largo de|en|en un tramo de|a lo largo de un tramo de|en una extension de|en una longitud de) (unos )?mas de 200 metros"
          ],
          "fautes": [
            {
              "re": [
                "sobre (unos )?(mas de )?200 metros",
                "sobre mas (de|que) 200"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "sobre más de 200 metros",
              "juste": "a lo largo de más de 200 metros",
              "test": "La fuerza del alud de lodo y piedras provocó el derrumbe de la carretera Interoceánica, que une Perú con Brasil, sobre más de 200 metros.",
              "pourquoi": "Sur plus de 200 mètres exprime une étendue : a lo largo de (« tout le long de ») ou en. Sobre veut dire « au-dessus de » ou « au sujet de ».",
              "regle": "« Sur » une distance : <b>a lo largo de</b>, en.",
              "ex": "La carretera quedó cortada a lo largo de tres kilómetros.",
              "exfr": "La route a été coupée sur trois kilomètres.",
              "carte": {
                "fr": "sur plus de 200 mètres",
                "en": "a lo largo de más de 200 metros"
              }
            },
            {
              "re": [
                "mas que 200"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "más que 200 metros",
              "juste": "más de 200 metros",
              "test": "La fuerza del alud de lodo y piedras provocó el derrumbe de la carretera Interoceánica, que une Perú con Brasil, a lo largo de más que 200 metros.",
              "pourquoi": "Devant un nombre, « plus de » se dit más de : más de 200 metros. Más que sert à comparer (más alto que) et, avec no, veut dire « ne… que ».",
              "regle": "Devant un nombre : <b>más de</b>, menos de.",
              "ex": "Más de 300 familias perdieron su casa.",
              "exfr": "Plus de 300 familles ont perdu leur maison.",
              "lecon": {
                "n": 8,
                "ancre": "superiorite-inferiorite",
                "titre": "Supériorité et infériorité"
              },
              "carte": {
                "fr": "plus de 200",
                "en": "más de 200"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "« La situation est très critique. Plusieurs [[unités de secours]] ont été mobilisées. Nous avons des informations indiquant que des corps ont été [[entraînés]] par la rivière », a témoigné John Ccama.",
      "cartes": [],
      "aides": [
        {
          "fr": "les unités de secours",
          "en": "las unidades de rescate"
        },
        {
          "fr": "entraîner (emporter, pour un courant)",
          "en": "arrastrar"
        }
      ],
      "proposition": "«La situación es muy crítica. Se han movilizado varias unidades de rescate. Tenemos información de que algunos cuerpos fueron arrastrados por el río», declaró John Ccama.",
      "autres": [
        "«La situación es sumamente crítica. Varias unidades de socorro han sido movilizadas. Contamos con información que indica que el río arrastró algunos cuerpos», relató John Ccama."
      ],
      "tests": [
        "«La situación está muy crítica. Varias brigadas de rescate fueron movilizadas. Tenemos datos que indican que unos cuerpos han sido arrastrados por el río», ha declarado John Ccama.",
        "«La situación es muy crítica. Se movilizaron varios equipos de rescate. Disponemos de informaciones según las cuales algunos cadáveres fueron arrastrados por el río», contó John Ccama."
      ],
      "morceaux": [
        {
          "fr": "La situation est très critique.",
          "en": "La situación es muy crítica.",
          "pts": 0.75,
          "pourquoi": "Très, devant un adjectif : muy. Critique, d'une situation : crítica, avec ser (c'est sa nature à ce moment) ; estar se dit aussi en Amérique latine.",
          "ok": [
            "la situacion (es|esta) (muy|sumamente|extremadamente|realmente) (critica|grave)"
          ],
          "fautes": [
            {
              "re": [
                "(es|esta) mucho (critica|grave)",
                "(es|esta) muy mucho"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "es mucho crítica",
              "juste": "es muy crítica",
              "test": "«La situación es mucho crítica. Se han movilizado varias unidades de rescate. Tenemos información de que algunos cuerpos fueron arrastrados por el río», declaró John Ccama.",
              "pourquoi": "Devant un adjectif ou un adverbe, « très » se dit muy (muy crítica, muy lejos). Mucho accompagne un nom ou un verbe : mucho tiempo, llueve mucho.",
              "regle": "<b>muy + adjectif</b> ; mucho + nom ou verbe.",
              "ex": "La carretera es muy peligrosa.",
              "exfr": "La route est très dangereuse.",
              "lecon": {
                "n": 8,
                "ancre": "superlatif-absolu",
                "titre": "Le superlatif absolu"
              },
              "carte": {
                "fr": "très (+ adjectif)",
                "en": "muy"
              }
            },
            {
              "re": [
                "(es|esta) tres (critica|grave)"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "es tres crítica",
              "juste": "es muy crítica",
              "test": "«La situación es tres crítica. Se han movilizado varias unidades de rescate. Tenemos información de que algunos cuerpos fueron arrastrados por el río», declaró John Ccama.",
              "pourquoi": "Tres veut dire « trois » en espagnol : la situación es tres crítica se lit « la situation est trois critique ». « Très » se dit muy.",
              "regle": "Très : <b>muy</b> ; tres = trois.",
              "ex": "Hace muy buen tiempo.",
              "exfr": "Il fait très beau.",
              "carte": {
                "fr": "très (+ adjectif)",
                "en": "muy"
              }
            }
          ]
        },
        {
          "fr": "Plusieurs unités de secours ont été mobilisées.",
          "en": "Se han movilizado varias unidades de rescate.",
          "pts": 1,
          "pourquoi": "Plusieurs : varios, varias. Le passif français se rend volontiers par se + verbe (se han movilizado), ou par ser + participe accordé (han sido movilizadas). Mobiliser : movilizar, avec un v.",
          "ok": [
            "(se han movilizado|se movilizaron|han sido movilizadas|han sido movilizados|fueron movilizadas|fueron movilizados) (varias|varios|diversas|diversos|numerosas|numerosos) (unidades|equipos|brigadas) de (rescate|socorro|auxilio|emergencia|salvamento)",
            "(varias|varios|diversas|diversos|numerosas|numerosos) (unidades|equipos|brigadas) de (rescate|socorro|auxilio|emergencia|salvamento) (han sido movilizadas|han sido movilizados|fueron movilizadas|fueron movilizados|se han movilizado|se movilizaron|estan movilizadas|estan movilizados)"
          ],
          "fautes": [
            {
              "re": [
                "(han estado|estuvieron) (movilizadas|movilizados|mobilizadas|mobilizados)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "han estado movilizadas",
              "juste": "han sido movilizadas",
              "test": "«La situación es muy crítica. Varias unidades de rescate han estado movilizadas. Tenemos información de que algunos cuerpos fueron arrastrados por el río», declaró John Ccama.",
              "pourquoi": "Ont été mobilisées décrit une action subie : passif avec ser (han sido movilizadas) ou tournure avec se (se han movilizado). Han estado movilizadas voudrait dire « elles sont restées mobilisées ».",
              "regle": "Passif : <b>ser + participe</b> (han sido movilizadas), ou <b>se + verbe</b> (se han movilizado).",
              "ex": "Se han evacuado cien familias.",
              "exfr": "Cent familles ont été évacuées.",
              "lecon": {
                "n": 17,
                "ancre": "se-verbe",
                "titre": "Se + verbe à la 3e personne"
              },
              "carte": {
                "fr": "ont été mobilisées",
                "en": "han sido movilizadas, se han movilizado"
              }
            },
            {
              "re": [
                "plusieras",
                "plusieros",
                "plusieurs",
                "pluseras",
                "plusieuras"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "plusieras unidades",
              "juste": "varias unidades",
              "test": "«La situación es muy crítica. Se han movilizado plusieras unidades de rescate. Tenemos información de que algunos cuerpos fueron arrastrados por el río», declaró John Ccama.",
              "pourquoi": "Plusieurs se dit varios, varias, accordé avec le nom : varias unidades. Plusieras n'existe pas.",
              "regle": "Plusieurs : <b>varios, varias</b>.",
              "ex": "Varias casas quedaron destruidas.",
              "exfr": "Plusieurs maisons ont été détruites.",
              "carte": {
                "fr": "plusieurs",
                "en": "varios, varias"
              }
            },
            {
              "re": [
                "(unidades|equipos|brigadas) de (secorro|secoro|secorros|secours|secourso)"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "unidades de secorro",
              "juste": "unidades de rescate",
              "test": "«La situación es muy crítica. Se han movilizado varias unidades de secorro. Tenemos información de que algunos cuerpos fueron arrastrados por el río», declaró John Ccama.",
              "pourquoi": "Les secours se disent el rescate ou el socorro (avec un o, de socorrer). Secorro n'existe pas.",
              "regle": "Les secours : <b>el rescate</b>, el socorro.",
              "ex": "Los equipos de rescate trabajaron toda la noche.",
              "exfr": "Les secours ont travaillé toute la nuit.",
              "carte": {
                "fr": "les secours",
                "en": "el rescate, el socorro"
              }
            }
          ]
        },
        {
          "fr": "Nous avons des informations indiquant que",
          "en": "Tenemos información de que",
          "pts": 0.75,
          "pourquoi": "Información s'emploie le plus souvent au singulier : tenemos información de que… (« nous avons des informations selon lesquelles »). Le participe présent qui qualifie un nom devient une relative : información que indica que…",
          "ok": [
            "(tenemos|contamos con|disponemos de|hemos recibido|manejamos) (unas |algunas )?(informacion|informaciones|datos|reportes|informes|noticias) (de que|que (indica|indican|senala|senalan|apunta|apuntan|sugiere|sugieren) que|segun (la|las|el|los) (cual|cuales))"
          ],
          "fautes": [
            {
              "re": [
                "(informacion|informaciones|datos|reportes|informes|noticias) (indicando|senalando|apuntando|diciendo)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "informaciones indicando que",
              "juste": "información que indica que",
              "test": "«La situación es muy crítica. Se han movilizado varias unidades de rescate. Tenemos informaciones indicando que algunos cuerpos fueron arrastrados por el río», declaró John Ccama.",
              "pourquoi": "Le gérondif espagnol ne qualifie jamais un nom : informaciones indicando que est un calque du français. On passe par une relative (información que indica que) ou par de que.",
              "regle": "« -ant » qui qualifie un nom : <b>que + verbe</b>.",
              "ex": "Recibimos un mensaje que anunciaba la llegada de la ayuda.",
              "exfr": "Nous avons reçu un message annonçant l'arrivée de l'aide.",
              "lecon": {
                "n": 6,
                "ancre": "comparaison",
                "titre": "Les pièges du gérondif"
              },
              "carte": {
                "fr": "des informations indiquant que",
                "en": "información que indica que"
              }
            },
            {
              "re": [
                "(tenemos|contamos con|disponemos de) (des|de|de las|de los) (informacion|informaciones|datos|reportes|informes|noticias)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "tenemos de las informaciones",
              "juste": "tenemos información",
              "test": "«La situación es muy crítica. Se han movilizado varias unidades de rescate. Tenemos de las informaciones de que algunos cuerpos fueron arrastrados por el río», declaró John Ccama.",
              "pourquoi": "Après un verbe, le « des » français ne se traduit pas : tenemos información, tenemos datos. Tenemos de las informaciones est un calque.",
              "regle": "« Des » (article indéfini pluriel) : <b>rien</b>, ou unos / unas.",
              "ex": "Tenemos noticias de los desaparecidos.",
              "exfr": "Nous avons des nouvelles des disparus.",
              "carte": {
                "fr": "des (article indéfini pluriel)",
                "en": "rien, ou unos / unas"
              }
            }
          ]
        },
        {
          "fr": "que des corps ont été entraînés par la rivière",
          "en": "algunos cuerpos fueron arrastrados por el río",
          "pts": 0.75,
          "pourquoi": "Entraîner, pour un courant : arrastrar (los cuerpos fueron arrastrados por el río, ou el río arrastró los cuerpos). La rivière : el río, masculin.",
          "ok": [
            "(algunos |unos |varios )?(cuerpos|cadaveres) (fueron|han sido) (arrastrados|llevados|barridos) por el (rio|caudal|agua|torrente|cauce)",
            "el (rio|caudal|torrente) (arrastro|ha arrastrado|se llevo|se ha llevado) (algunos |unos |varios )?(cuerpos|cadaveres)"
          ],
          "fautes": [
            {
              "re": [
                "entrenad\\w*",
                "entreno",
                "entrenaron",
                "ha entrenado"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "fueron entrenados",
              "juste": "fueron arrastrados",
              "test": "«La situación es muy crítica. Se han movilizado varias unidades de rescate. Tenemos información de que algunos cuerpos fueron entrenados por el río», declaró John Ccama.",
              "pourquoi": "Entrenar, c'est « entraîner » au sens sportif (entrenar a un equipo). Un courant qui emporte quelque chose arrastra : los cuerpos fueron arrastrados por el río.",
              "regle": "Entraîner (emporter) : <b>arrastrar</b> ; entraîner (sport) : entrenar.",
              "ex": "La corriente arrastró varios coches.",
              "exfr": "Le courant a entraîné plusieurs voitures.",
              "carte": {
                "fr": "entraîner (emporter)",
                "en": "arrastrar"
              }
            },
            {
              "re": [
                "(la|una) (ribera|rivera)",
                "por la rio"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "por la ribera",
              "juste": "por el río",
              "test": "«La situación es muy crítica. Se han movilizado varias unidades de rescate. Tenemos información de que algunos cuerpos fueron arrastrados por la ribera», declaró John Ccama.",
              "pourquoi": "La ribera, c'est la rive, le bord de l'eau, pas le cours d'eau lui-même. La rivière se dit el río, un nom masculin.",
              "regle": "La rivière : <b>el río</b> ; la rive : la ribera.",
              "ex": "El río se desbordó durante la noche.",
              "exfr": "La rivière a débordé pendant la nuit.",
              "carte": {
                "fr": "la rivière",
                "en": "el río"
              }
            }
          ]
        },
        {
          "fr": "a témoigné John Ccama",
          "en": "declaró John Ccama",
          "pts": 0.75,
          "pourquoi": "Pour rapporter des paroles, la presse espagnole dit declarar, relatar ou contar (declaró John Ccama), avec le sujet après le verbe. Fait achevé : passé simple.",
          "ok": [
            "(declaro|relato|testimonio|atestiguo|conto|dijo|afirmo|explico|aseguro|senalo|ha declarado|ha relatado|ha testimoniado|ha contado|ha dicho|ha afirmado|ha explicado|ha asegurado|ha senalado|declara|relata|cuenta) (el testigo |el vecino )?john ccama",
            "john ccama (declaro|relato|testimonio|conto|dijo|afirmo|explico|aseguro|senalo)",
            "segun (el testimonio de )?john ccama"
          ],
          "fautes": [
            {
              "re": [
                "temoign\\w*",
                "temoin\\w*",
                "temon\\w*",
                "temoino"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "temoignó",
              "juste": "declaró",
              "test": "«La situación es muy crítica. Se han movilizado varias unidades de rescate. Tenemos información de que algunos cuerpos fueron arrastrados por el río», temoignó John Ccama.",
              "pourquoi": "Témoigner se dit testimoniar, mais pour rapporter des paroles entre guillemets la presse espagnole emploie declarar, relatar ou contar : declaró John Ccama.",
              "regle": "Pour citer quelqu'un : <b>declaró</b>, relató, contó.",
              "ex": "«No queda nada», relató una vecina.",
              "exfr": "« Il ne reste rien », a témoigné une habitante.",
              "carte": {
                "fr": "a témoigné (en citant)",
                "en": "declaró, relató"
              }
            },
            {
              "re": [
                "a (declarado|testimoniado|relatado|contado|dicho|afirmado|explicado|asegurado)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "a declarado",
              "juste": "ha declarado",
              "test": "«La situación es muy crítica. Se han movilizado varias unidades de rescate. Tenemos información de que algunos cuerpos fueron arrastrados por el río», a declarado John Ccama.",
              "pourquoi": "L'auxiliaire haber s'écrit avec un h : ha declarado. A sans h est la préposition (« à »).",
              "regle": "Passé composé : <b>ha + participe</b> (ha declarado).",
              "ex": "El alcalde ha pedido ayuda.",
              "exfr": "Le maire a demandé de l'aide.",
              "lecon": {
                "n": 9,
                "ancre": "formation",
                "titre": "La formation du passé composé"
              },
              "carte": {
                "fr": "il a déclaré",
                "en": "ha declarado (avec h)"
              }
            }
          ]
        }
      ]
    },
    {
      "fr": "Sur place, des véhicules écrasés et renversés [[gisaient]] dans [[le lit du cours d’eau]], recouverts de pierres et de boue.",
      "cartes": [],
      "aides": [
        {
          "fr": "gésir (être étendu, à terre)",
          "en": "yacer (yacían)"
        },
        {
          "fr": "le lit d'un cours d'eau",
          "en": "el cauce, el lecho"
        }
      ],
      "proposition": "En el lugar, vehículos aplastados y volcados yacían en el cauce del río, cubiertos de piedras y lodo.",
      "autres": [
        "Allí, varios vehículos destrozados y volcados yacían en el lecho del río, cubiertos de piedras y barro."
      ],
      "tests": [
        "Sobre el terreno, unos vehículos aplastados y volcados se encontraban en el cauce del río, recubiertos de piedras y de lodo.",
        "En el sitio, vehículos aplastados y volteados yacían en el lecho del arroyo, cubiertos de barro y piedras."
      ],
      "morceaux": [
        {
          "fr": "Sur place,",
          "en": "En el lugar,",
          "pts": 0.5,
          "pourquoi": "Sur place : en el lugar, en el sitio, allí, ou sobre el terreno (l'expression du journalisme).",
          "ok": [
            "en el lugar( de los hechos| del desastre| de la tragedia)?",
            "en el sitio",
            "sobre el terreno",
            "en el terreno",
            "en la zona",
            "alli",
            "in situ"
          ],
          "fautes": [
            {
              "re": [
                "(sobre|en) (la )?(place|plaza)"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "sobre plaza",
              "juste": "en el lugar",
              "test": "Sobre plaza, vehículos aplastados y volcados yacían en el cauce del río, cubiertos de piedras y lodo.",
              "pourquoi": "Sur place n'a rien à voir avec la plaza, la place publique : on dit en el lugar, allí, ou sobre el terreno.",
              "regle": "Sur place : <b>en el lugar</b>, allí, sobre el terreno.",
              "ex": "Los periodistas llegaron al lugar por la mañana.",
              "exfr": "Les journalistes sont arrivés sur place dans la matinée.",
              "carte": {
                "fr": "sur place",
                "en": "en el lugar, allí"
              }
            },
            {
              "re": [
                "sobre el (lugar|sitio)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "sobre el lugar",
              "juste": "en el lugar",
              "test": "Sobre el lugar, vehículos aplastados y volcados yacían en el cauce del río, cubiertos de piedras y lodo.",
              "pourquoi": "Sobre el lugar calque « sur place » : on se trouve en el lugar. Seul sobre el terreno est une expression figée.",
              "regle": "Sur place : <b>en el lugar</b>, sobre el terreno.",
              "ex": "En el lugar trabajan cien rescatistas.",
              "exfr": "Sur place, cent sauveteurs sont à pied d'œuvre.",
              "carte": {
                "fr": "sur place",
                "en": "en el lugar, allí"
              }
            }
          ]
        },
        {
          "fr": "des véhicules écrasés et renversés",
          "en": "vehículos aplastados y volcados",
          "pts": 1.25,
          "pourquoi": "« Des » ne se traduit pas (vehículos, ou unos vehículos). Écrasé : aplastado (de plano, « plat »). Renversé, pour un véhicule : volcado (de volcar, « se retourner »).",
          "ok": [
            "(varios |unos |algunos |numerosos )?vehiculos (aplastados|destrozados|chafados) y (volcados|volteados|dados vuelta|tumbados)",
            "(varios |unos |algunos |numerosos )?vehiculos (volcados|volteados|tumbados) y (aplastados|destrozados|chafados)"
          ],
          "fautes": [
            {
              "re": [
                "(de|des|de los) vehiculos (aplastados|destrozados|chafados|volcados|volteados|escrasados|ecrasados|renversados)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "de los vehículos aplastados",
              "juste": "vehículos aplastados",
              "test": "En el lugar, de los vehículos aplastados y volcados yacían en el cauce del río, cubiertos de piedras y lodo.",
              "pourquoi": "Le « des » indéfini français ne se traduit pas : vehículos aplastados (ou unos vehículos). De los vehículos voudrait dire « des véhicules » au sens de « de les véhicules ».",
              "regle": "« Des » (article indéfini pluriel) : <b>rien</b>, ou unos / unas.",
              "ex": "Vimos casas destruidas.",
              "exfr": "Nous avons vu des maisons détruites.",
              "carte": {
                "fr": "des (article indéfini pluriel)",
                "en": "rien, ou unos / unas"
              }
            },
            {
              "re": [
                "escras\\w*",
                "ecras\\w*",
                "ecraz\\w*",
                "escraz\\w*"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "escrasados",
              "juste": "aplastados",
              "test": "En el lugar, vehículos escrasados y volcados yacían en el cauce del río, cubiertos de piedras y lodo.",
              "pourquoi": "Écraser se dit aplastar (de plano, « plat ») : un coche aplastado, une voiture écrasée.",
              "regle": "Écraser : <b>aplastar</b> ; écrasé : aplastado.",
              "ex": "Un árbol aplastó el coche.",
              "exfr": "Un arbre a écrasé la voiture.",
              "carte": {
                "fr": "écrasé",
                "en": "aplastado"
              }
            },
            {
              "re": [
                "renvers\\w*",
                "reversad\\w*",
                "revertid\\w*"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "renversados",
              "juste": "volcados",
              "test": "En el lugar, vehículos aplastados y renversados yacían en el cauce del río, cubiertos de piedras y lodo.",
              "pourquoi": "Un véhicule renversé, roues en l'air, est un vehículo volcado (de volcar, « se retourner »). Renversado n'existe pas.",
              "regle": "Renversé (véhicule) : <b>volcado</b>.",
              "ex": "El camión volcó en la curva.",
              "exfr": "Le camion s'est renversé dans le virage.",
              "carte": {
                "fr": "renversé (véhicule)",
                "en": "volcado"
              }
            }
          ]
        },
        {
          "fr": "gisaient dans le lit du cours d’eau",
          "en": "yacían en el cauce del río",
          "pts": 1.5,
          "pourquoi": "Gésir : yacer, à l'imparfait (yacían), car c'est le décor que découvrent les secours. Le lit d'un cours d'eau : el cauce ou el lecho (jamais la cama, le lit où l'on dort). Un cours d'eau : un río.",
          "ok": [
            "(yacian|estaban|permanecian|se encontraban|quedaban|quedaron|descansaban|reposaban|yacen) en el (cauce|lecho) del (rio|riachuelo|arroyo|curso de agua|torrente|curso fluvial)"
          ],
          "fautes": [
            {
              "re": [
                "yacieron",
                "yacio",
                "han yacido"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "yacieron",
              "juste": "yacían",
              "test": "En el lugar, vehículos aplastados y volcados yacieron en el cauce del río, cubiertos de piedras y lodo.",
              "pourquoi": "Gisaient décrit la scène que découvrent les secours : c'est l'imparfait (yacían). Le passé simple yacieron raconterait un fait achevé, comme une étape du récit.",
              "regle": "Description, décor : <b>imparfait</b> (yacían).",
              "ex": "Los escombros cubrían la plaza.",
              "exfr": "Les décombres recouvraient la place.",
              "lecon": {
                "n": 11,
                "ancre": "emplois",
                "titre": "Quand employer l’imparfait ?"
              },
              "carte": {
                "fr": "ils gisaient",
                "en": "yacían"
              }
            },
            {
              "re": [
                "en (la|una) cama"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "en la cama del río",
              "juste": "en el cauce del río",
              "test": "En el lugar, vehículos aplastados y volcados yacían en la cama del río, cubiertos de piedras y lodo.",
              "pourquoi": "La cama est le lit où l'on dort. Le lit d'une rivière, le creux où coule l'eau, se dit el cauce ou el lecho.",
              "regle": "Le lit d'une rivière : <b>el cauce</b>, el lecho.",
              "ex": "El cauce del río está seco.",
              "exfr": "Le lit de la rivière est à sec.",
              "carte": {
                "fr": "le lit d'une rivière",
                "en": "el cauce, el lecho"
              }
            },
            {
              "re": [
                "gisab\\w*",
                "gisian",
                "gisaian",
                "jacian",
                "yasian",
                "gesian",
                "yaciaban"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "gisaban",
              "juste": "yacían",
              "test": "En el lugar, vehículos aplastados y volcados gisaban en el cauce del río, cubiertos de piedras y lodo.",
              "pourquoi": "Gésir se dit yacer (yacían à l'imparfait), le verbe des épitaphes : aquí yace… (« ci-gît »).",
              "regle": "Gésir : <b>yacer</b> (yacían).",
              "ex": "Los restos del avión yacían en la montaña.",
              "exfr": "Les débris de l'avion gisaient dans la montagne.",
              "carte": {
                "fr": "gésir",
                "en": "yacer (yacían)"
              }
            }
          ]
        },
        {
          "fr": "recouverts de pierres et de boue",
          "en": "cubiertos de piedras y lodo",
          "pts": 0.75,
          "pourquoi": "Recouvrir : cubrir, au participe irrégulier cubierto, accordé avec vehículos (cubiertos). La boue : el lodo ou el barro.",
          "ok": [
            "(cubiertos|recubiertos|tapados|sepultados|enterrados) (de|por|con|bajo) (piedras|rocas) y (de )?(lodo|barro)",
            "(cubiertos|recubiertos|tapados|sepultados|enterrados) (de|por|con|bajo) (lodo|barro) y (de )?(piedras|rocas)"
          ],
          "fautes": [
            {
              "re": [
                "(cubiertas|recubiertas|tapadas|sepultadas|enterradas) (de|por|con|bajo)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "cubiertas de piedras",
              "juste": "cubiertos de piedras",
              "test": "En el lugar, vehículos aplastados y volcados yacían en el cauce del río, cubiertas de piedras y lodo.",
              "pourquoi": "Recouverts se rapporte aux véhicules, masculin pluriel : cubiertos. L'accord ne se fait pas avec piedras, qui vient après.",
              "regle": "Le participe s'accorde avec le nom qu'il qualifie : <b>vehículos cubiertos</b>.",
              "ex": "Las calles quedaron cubiertas de barro.",
              "exfr": "Les rues ont été recouvertes de boue.",
              "carte": {
                "fr": "recouverts",
                "en": "cubiertos"
              }
            },
            {
              "re": [
                "cubrid\\w*",
                "recubrid\\w*",
                "covert\\w*",
                "recovert\\w*"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "cubridos",
              "juste": "cubiertos",
              "test": "En el lugar, vehículos aplastados y volcados yacían en el cauce del río, cubridos de piedras y lodo.",
              "pourquoi": "Cubrir a un participe irrégulier, cubierto (comme abrir → abierto, descubrir → descubierto). Cubrido n'existe pas.",
              "regle": "cubrir → <b>cubierto</b>.",
              "ex": "El volcán ha cubierto el pueblo de ceniza.",
              "exfr": "Le volcan a recouvert le village de cendres.",
              "lecon": {
                "n": 9,
                "ancre": "participios",
                "titre": "Les participes irréguliers"
              },
              "carte": {
                "fr": "recouvert",
                "en": "cubierto"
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
    "src": "flashcards/themes/images/2026-12-24-coulee-boue-perou.webp",
    "alt": "Vue aérienne d'un car renversé dans un lit de boue et de pierres, entouré d'habitants et de sauveteurs",
    "legende": "Un car renversé dans la boue et les pierres, après la coulée de San Gabán, dans le département de Puno.",
    "credit": "Denis Mayhua / AP, via Le Monde"
  }
};
