"""Mon exemplier : les grands sujets d'anglais, rangés par idées (lu par outils/mon-exemplier.py).

Un exemple = <fiche>-<idée>-<rang> : l'exemple « expl » de outils/civi-express/fiches/<fiche>.py.
"""
# thème anglais : (nom, fiches des mots, [(idée en, idée fr, [UK], [US])])
EN=[
('The cost of living',['pauvreteuk','pauvrete'],[
 ('A job no longer keeps you out of poverty','Travailler ne suffit plus pour vivre.','pauvreteuk-3-0 pauvreteuk-3-1','pauvrete-3-0 pauvrete-3-1'),
 ('Basic needs are becoming a luxury','Se chauffer, se loger, se soigner : le nécessaire devient cher.','pauvreteuk-4-1 pauvreteuk-2-0','sante-4-0 logement-2-0'),
 ('Governments struggle to protect households','L’aide arrive tard, ou ne dure pas.','pauvreteuk-4-0 pauvreteuk-2-1','pauvrete-1-0 pauvrete-1-1'),
 ('Poverty is also a political choice','Ce sont des lois qui coupent ou qui aident.','pauvreteuk-1-1 welfare-2-1','pauvrete-4-0 pauvrete-2-1')]),
('Housing',['logementuk','logement'],[
 ('A home used to be a public promise','L’État construisait, ou aidait à acheter.','logementuk-0-0 logementuk-0-1','reve-2-1 logement-1-1'),
 ('Housing policy can shut people out','Une règle de logement peut trier les habitants.','logementuk-1-0','reve-2-0 logement-0-1'),
 ('Renters need protection','Entre propriétaire et locataire, la loi doit trancher.','logementuk-4-0 logementuk-3-1','logement-2-0 logement-2-1'),
 ('Public action can make a difference','La crise du logement n’est pas une fatalité.','logementuk-4-1 logementuk-2-1','logement-3-0 logement-4-0')]),
('Immigration',['asile','immigration'],[
 ('Tighter borders push migrants onto more dangerous routes','Fermer un passage en ouvre un autre, plus dangereux.','asile-0-0','frontiere-2-1 immigration-2-1'),
 ('The economy depends on the migrants politicians want to keep out','On les refuse, et on a besoin d’eux.','asile-2-1 asile-2-0','frontiere-1-0 frontiere-1-1'),
 ('Immigration is used as a political weapon','Un slogan ou un mur font gagner des voix.','asile-0-1 brexit-1-1','frontiere-3-0 frontiere-3-1'),
 ('Governments test the limits of the law','Pour expulser, on contourne les juges.','asile-1-1 asile-1-0','immigration-4-0 frontiere-4-1')]),
('Racism and diversity',['racisme','blm'],[
 ('Ordinary people can break segregation','Quelques anonymes font tomber une règle injuste.','racisme-1-0','droitsciviques-0-0 droitsciviques-1-0'),
 ('Racism can be built into institutions','Le racisme n’est pas qu’une affaire d’individus.','racisme-0-1 egalite-3-1','blm-1-0 minorites-2-0'),
 ('A single image can wake up a nation','Une photo, une vidéo ou une une de journal suffit.','racisme-2-0 memoire-2-0','blm-2-1 blm-2-0'),
 ('Hatred can always be stirred up again','Une rumeur ou un discours réveille la violence.','racisme-4-0 racisme-1-1','minorites-4-1')]),
('Gender equality',['egalite','genre'],[
 ('Rights were won through struggle','Aucun droit n’a été donné.','egalite-1-0 egalite-0-0','genre-0-1 genre-0-0'),
 ('Equal pay is still not a reality','La loi existe, l’écart reste.','egalite-2-0 egalite-1-1','genre-2-0 genre-2-1'),
 ('Violence against women has become a political issue','Ce qui était privé est devenu public.','egalite-3-0 egalite-3-1','genre-3-0 genre-3-1'),
 ('Power is still a man’s world','Les femmes arrivent au sommet, mais tard et peu.','egalite-4-1 egalite-4-0','genre-4-0 genre-4-1')]),
('Health care',['nhs','sante'],[
 ('Health care for all was never a consensus','Même les médecins s’y sont opposés.','nhs-0-1 nhs-1-0','sante-1-0 sante-1-1'),
 ('The market has entered health care','Soigner devient aussi une affaire d’argent.','nhs-2-0 nhs-2-1','sante-4-0 opioides-0-1'),
 ('Crises reveal the state of a health system','Une épidémie montre ce qui tient et ce qui craque.','nhs-3-1 nhs-3-0','opioides-2-0 opioides-1-1'),
 ('Reform is possible, but never easy','Chaque progrès s’arrache.','nhs-4-1 nhs-1-1','sante-2-0 sante-4-1')]),
('Education and social class',['classes','education'],[
 ('Schools sort children by class','L’adresse et les parents comptent autant que les notes.','classes-0-1 classes-1-1','education-0-0 reve-3-1'),
 ('The elite reproduces itself','Les mêmes familles gardent les meilleures places.','classes-4-0 classes-3-1','education-3-0 education-3-1'),
 ('Students pay for their degree for years','Étudier, c’est aussi s’endetter.','classes-2-1 classes-2-0','education-2-1'),
 ('The state can correct inequality','Une loi ou un déménagement change un destin.','classes-4-1 classes-1-0','reve-3-0 education-0-1')]),
('Democracy under strain',['partis','election'],[
 ('You can win without convincing a majority','Le mode de scrutin compte autant que les voix.','partis-3-1 partis-3-0','election-3-0 election-3-1'),
 ('Money weighs on politics','L’argent ouvre des portes, sans toujours acheter la victoire.','lords-2-0','argent-2-0 argent-1-0'),
 ('The rules of the game can be bent','On découpe, on suspend, on ferme un bureau.','systeme-4-0 irlandenord-0-1','vote-2-0 vote-1-1'),
 ('Voters are splitting apart','Les deux grands camps ne suffisent plus, ou se haïssent.','partis-4-0 partis-4-1','polarisation-2-1 polarisation-2-0')]),
('Memory and identity',['memoire','minorites'],[
 ('Symbols in the street can divide a nation','Une statue ou un mur peint devient un combat.','memoire-2-0 galles-1-1','blm-4-1'),
 ('Nations struggle to face their past','On cache, on oublie, on reconnaît tard.','memoire-1-0 memoire-1-1','minorites-1-0 minorites-1-1'),
 ('National identity is plural','On peut être plusieurs choses à la fois.','anglaise-3-0 anglaise-0-0','immigration-0-1 minorites-3-0'),
 ('Newcomers must keep proving they belong','Même citoyens, on leur demande des preuves.','racisme-0-1 racisme-3-1','minorites-2-0 minorites-2-1')]),
('Britain, America and the world',['special','politique'],[
 ('Military power has its limits','On gagne la bataille, pas la paix.','special-2-0','onzeseptembre-2-1 vingtcinq911-3-0'),
 ('An alliance always has a price','Être protégé, c’est aussi dépendre.','special-1-0 globalbritain-1-1','special-3-1'),
 ('A false claim can change history','Un chiffre ou une preuve fausse, et tout bascule.','brexit-1-0 irlandenord-3-0','onzeseptembre-2-0 opioides-0-0')]),
]
# photo d'illustration vraiment liée à l'exemple : elle peut servir de vignette. Les autres ne se montrent qu'en grand, avec leur légende.
OK=set('''pauvreteuk-3-0 pauvrete-3-0 pauvreteuk-2-0 pauvreteuk-4-0 pauvrete-1-0 logementuk-0-0 asile-0-0 asile-2-0 frontiere-1-0 frontiere-3-0 immigration-4-0 blm-1-0 minorites-2-0 racisme-2-0
memoire-2-0 racisme-4-0 egalite-1-0 egalite-0-0 genre-0-0 egalite-2-0 egalite-3-0 opioides-2-0 opioides-0-0 classes-4-0 classes-2-0 classes-1-0 election-3-0 argent-2-0 argent-1-0 systeme-4-0 vote-2-0 partis-4-0 polarisation-2-0
memoire-1-0 minorites-1-0 anglaise-3-0 anglaise-0-0 minorites-3-0 vingtcinq911-3-0 special-1-0 irlandenord-3-0 asile-1-0 nhs-0-0 nhs-4-0 education-3-0 onzeseptembre-2-0 nhs-3-0'''.split())
NON=set('racisme-1-0 logement-3-0 nhs-1-0 lords-2-0 egalite-4-0 brexit-1-0 special-2-0 partis-3-0'.split())
COUV=['pauvreteuk-4-0','logementuk-0-0','immigration-0-0','blm-2-0','egalite-0-0','nhs-0-0','classes-0-0','election-3-0','memoire-2-0','special-4-0']
