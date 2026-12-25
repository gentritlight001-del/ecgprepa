"""Cours complet « L'extrême droite et l'AfD » (fiche 10 de l'Allemagne), contenu bilingue (fr, de).

Construit par `python3 outils/civi-express/cours/bati.py extremedroite_de`. Base : ancien chapitre civi-de-11 (historique git),
recherches de décembre 2026 (rapport 2025 du Verfassungsschutz, procédure de Cologne, Bundesrat). Ne redit pas le grand sujet
« La percée de l'AfD » (résultats et programme de 2026) : ici l'histoire longue et les réponses de la démocratie.
"""
IM = 'images/'
A = '../../../../actualites/de/images/'
S = '../sujets/images/'

META = dict(fichier='l-extreme-droite-et-l-afd', langue='allemand', dossier='allemagne', fil=('Allemagne', "L'extrême droite"),
  titre=("L'extrême droite et l'AfD · Civilisation germanophone", "Rechtsextremismus und AfD · Landeskunde"),
  og="L'extrême droite et l'AfD", photo=A + 'manifestations-anti-extreme-droite.webp', pays='Allemagne', accent='#3d3d7a', gauche=3,
  desc=("Cours complet sur l'extrême droite en Allemagne : partis d'après-guerre, violences, naissance et radicalisation de l'AfD, "
        "réponses de la démocratie et comparaisons européennes, avec 10 mots pour ta copie."))

HERO = dict(h1size=50,
  kick=('Civilisation germanophone · Allemagne · Fiche 10', 'Landeskunde · Deutschland · Blatt 10'),
  h1=("L'extrême droite<br>et l'AfD", 'Rechts&shy;extremismus<br>und die AfD'),
  chapo=("Après 1945, l'Allemagne a cru tenir l'extrême droite en marge. Elle n'a jamais disparu : des partis éphémères, des violences, puis l'<strong>AfD</strong>, née en 2013 et devenue l'une des premières forces du pays. Cette montée interroge une démocratie qui s'est construite contre le nazisme. Elle répond par le droit, la rue et le refus d'<strong>alliance</strong>.",
         "Nach 1945 glaubte Deutschland, den Rechtsextremismus am Rand zu halten. Verschwunden war er nie: kurzlebige Parteien, Gewalt und dann die <strong>AfD</strong>, 2013 gegründet und heute eine der stärksten Kräfte. Ihr Aufstieg fordert eine Demokratie heraus, die sich gegen den Nationalsozialismus gegründet hat. Sie antwortet mit Recht, Straße und der Absage an jedes <strong>Bündnis</strong>."),
  quote=("« Les partis qui cherchent à abolir l'ordre libéral et démocratique <span style=\"white-space: nowrap\">sont inconstitutionnels. »</span>",
         "„Parteien, die … darauf ausgehen, die freiheitliche demokratische Grundordnung zu beseitigen, <span style=\"white-space: nowrap\">sind verfassungswidrig.“</span>"),
  qsrc=("Loi fondamentale, article 21, extrait", "Grundgesetz, Artikel 21, Auszug"),
  img=A + 'manifestations-anti-extreme-droite.webp', pos='22% 50%',
  alt=("Une foule manifeste devant le Reichstag avec des pancartes et des drapeaux", "Eine Menschenmenge demonstriert mit Plakaten und Fahnen vor dem Reichstag"),
  cap=("Berlin : une foule manifeste devant le Reichstag contre l'extrême droite.", "Berlin: Eine Menschenmenge demonstriert vor dem Reichstag gegen Rechtsextremismus."),
  ess=(("L'essentiel en 3 idées", 'Das Wichtigste in 3 Punkten'), [
    (("Un courant ancien", "Eine alte Strömung"), ("Des partis d'extrême droite ont percé par vagues bien avant l'AfD, sans s'installer.", "Rechtsextreme Parteien hatten schon vor der AfD Erfolgswellen, ohne sich festzusetzen.")),
    (("Une rupture avec l'AfD", "Der Bruch mit der AfD"), ("Ce parti a duré, grandi et attiré des millions d'électeurs, en se radicalisant.", "Diese Partei blieb, wuchs und gewann Millionen Wähler, während sie sich radikalisierte.")),
    (("Une démocratie qui réagit", "Eine wehrhafte Demokratie"), ("Surveillance, manifestations, pare-feu et débat sur l'interdiction.", "Beobachtung, Demonstrationen, Brandmauer und die Verbotsdebatte.")),
  ]),
)

CHAPS = [
dict(
  t=("Après 1945, des vagues successives", "Nach 1945: Wellen"),
  subs=[
    (("Interdite, puis marginale", "Verboten, dann am Rand"),
     ["Après la guerre, les Alliés dissolvent le parti nazi et interdisent sa reconstitution. La République fédérale agit aussi : en 1952, la Cour de Karlsruhe interdit le <strong>SRP</strong>, héritier direct des nazis. D'anciens responsables du régime font pourtant carrière dans l'administration et la justice. L'extrême droite ouverte reste minoritaire, mais les idées ne disparaissent pas avec les <strong>lois</strong>.",
      "Nach dem Krieg lösen die Alliierten die NSDAP auf und verbieten ihre Neugründung. Auch die Bundesrepublik handelt: 1952 verbietet Karlsruhe die <strong>SRP</strong>, eine direkte Nachfolgerin der Nazis. Viele frühere Funktionäre machen trotzdem in Verwaltung und Justiz Karriere. Der offene Rechtsextremismus bleibt eine Minderheit, doch mit <strong>Gesetzen</strong> verschwinden die Ideen nicht."]),
    (("Le NPD et les Republikaner", "NPD und Republikaner"),
     ["Le <strong>NPD</strong>, fondé en 1964, entre dans plusieurs parlements régionaux et frôle le Bundestag en 1969. Il s'efface ensuite. Vers 1990, les Republikaner puis la DVU profitent du malaise social et de l'immigration : la DVU réussit une percée en Saxe-Anhalt en 1998. Ces partis s'épuisent vite, minés par les querelles et les scandales. Aucun ne réussit à s'<strong>installer</strong>.",
      "Die 1964 gegründete <strong>NPD</strong> zieht in mehrere Landtage ein und verfehlt 1969 den Bundestag nur knapp. Danach verblasst sie. Um 1990 nutzen Republikaner und DVU soziale Unzufriedenheit und die Zuwanderung: 1998 gelingt der DVU in Sachsen-Anhalt ein Durchbruch. Diese Parteien verschleißen sich rasch an Streit und Skandalen. Keine kann sich dauerhaft <strong>halten</strong>."]),
    (("Longtemps absente du Bundestag", "Lange nicht im Bundestag"),
     ["De 1953 à 2017, aucune formation située aussi à droite n'entre au Bundestag. La mémoire du nazisme, le seuil des 5 % et la CDU/CSU, qui capte les électeurs conservateurs, jouent leur rôle. Une formule de Franz Josef Strauss (CSU) le résume : ne laisser <strong>aucun parti</strong> démocratique à sa droite. Ce verrou saute en 2017, avec l'arrivée de l'AfD.",
      "Von 1953 bis 2017 gelingt keiner so weit rechts stehenden Partei der Einzug in den Bundestag. Die Erinnerung an die NS-Zeit, die Fünfprozenthürde und die Union, die konservative Wähler bindet, wirken zusammen. Franz Josef Strauß (CSU) formulierte es so: Rechts von der CSU dürfe <strong>keine demokratische Partei</strong> entstehen. 2017 fällt diese Schranke mit der AfD."]),
  ],
  side=[
    ('lignes', ("Scores de l'extrême droite", "Ergebnisse der Rechtsaußen"),
       [(("NPD, Bade-Wurtemberg 1968", "NPD, Baden-Württemberg 1968"), "9,8 %", 76, '#3d3d7a'), (("NPD, Bundestag 1969", "NPD, Bundestag 1969"), "4,3 %", 33, '#9db4de'), (("DVU, Saxe-Anhalt 1998", "DVU, Sachsen-Anhalt 1998"), "12,9 %", 100, '#14213d')],
       ("Résultats électoraux", "Wahlergebnisse")),
    ('texte', ("D'anciens nazis à sa tête", "Ehemalige Nazis an der Spitze"),
       [("Le SRP comptait parmi ses dirigeants d'anciens cadres du régime nazi.", "Zur Führung der SRP gehörten frühere Funktionäre des NS-Regimes.")],
       ("Parti actif de 1949 à 1952", "Partei von 1949 bis 1952")),
    ('texte', ("Des vagues, pas une marée", "Wellen statt Flut"),
       [("Les chercheurs parlent de vagues : un succès dans une région, puis un reflux rapide.", "Forscher sprechen von Wellen: Erfolg in einer Region, dann rascher Rückgang.")],
       ("NPD, Republikaner, DVU", "NPD, Republikaner, DVU")),
  ],
  ret=("Avant l'AfD, l'extrême droite a connu des percées locales, sans jamais prendre racine au niveau national.",
       "Vor der AfD gab es regionale Erfolge, doch nie eine dauerhafte bundesweite Verankerung."),
),
dict(
  t=("La violence, l'autre visage", "Die Gewalt als zweites Gesicht"),
  subs=[
    (("Les attaques des années 1990", "Die Anschläge der neunziger Jahre"),
     ["Au moment de la réunification, une vague de violences vise les étrangers. En 1992, à <strong>Rostock-Lichtenhagen</strong>, des émeutiers attaquent un foyer d'asile et l'immeuble de travailleurs vietnamiens sous les applaudissements de riverains. Des incendies criminels tuent des familles d'origine turque à Mölln en 1992 et à Solingen en 1993. En réaction naissent des chaînes de <strong>lumière</strong> géantes.",
      "Um die Wiedervereinigung trifft eine Gewaltwelle Ausländer. 1992 greifen in <strong>Rostock-Lichtenhagen</strong> Randalierer unter dem Beifall von Anwohnern ein Asylheim und das Wohnhaus vietnamesischer Arbeiter an. Brandanschläge töten 1992 in Mölln und 1993 in Solingen Menschen türkischer Herkunft. Es folgen große <strong>Lichterketten</strong>."]),
    (("Le NSU, un échec de l'État", "Der NSU: ein Staatsversagen"),
     ["Entre 2000 et 2007, le groupe néonazi <strong>NSU</strong> assassine neuf hommes d'origine étrangère, pour la plupart commerçants, et une policière. La police soupçonne d'abord les familles des victimes, et les meurtres restent impunis pendant des années. Le groupe n'est découvert qu'en 2011, par hasard. Le procès de Beate Zschäpe s'achève en 2018 par une peine de <strong>prison à vie</strong>.",
      "Von 2000 bis 2007 ermordet die neonazistische Gruppe <strong>NSU</strong> neun Männer ausländischer Herkunft, meist Gewerbetreibende, und eine Polizistin. Die Polizei verdächtigt zunächst die Familien der Opfer, jahrelang bleiben die Morde ungeklärt. Erst 2011 fliegt die Gruppe zufällig auf. 2018 endet der Prozess gegen Beate Zschäpe mit <strong>lebenslanger Haft</strong>."]),
    (("Lübcke, Halle, Hanau", "Lübcke, Halle, Hanau"),
     ["En 2019, un extrémiste tue le préfet Walter Lübcke, qui défendait l'accueil des réfugiés. La même année, un attentat vise la synagogue de Halle. En 2020, à <strong>Hanau</strong>, neuf personnes d'origine immigrée sont abattues. En 2022, la police démantèle un réseau de « citoyens du Reich » accusés de préparer un coup d'État.",
      "2019 erschießt ein Extremist den Regierungspräsidenten Walter Lübcke, der die Aufnahme von Flüchtlingen verteidigt hatte. Im selben Jahr wird die Synagoge in Halle angegriffen. 2020 werden in <strong>Hanau</strong> neun Menschen mit Einwanderungsgeschichte erschossen. 2022 zerschlägt die Polizei ein Netz von „Reichsbürgern“, die einen Umsturz geplant haben sollen."]),
  ],
  side=[
    ('texte', ("Rostock, août 1992", "Rostock, August 1992"),
       [("Les violences durent plusieurs nuits, et la police tarde à protéger les habitants.", "Die Krawalle dauern mehrere Nächte, die Polizei schützt die Bewohner zu spät.")],
       ("Violences de Lichtenhagen", "Ausschreitungen in Lichtenhagen")),
    ('texte', ("Une enquête parlementaire", "Ein Untersuchungsausschuss"),
       [("Le Bundestag a créé une commission d'enquête sur les erreurs commises dans l'affaire du NSU.", "Der Bundestag setzte einen Untersuchungsausschuss zu den Fehlern im NSU-Fall ein.")],
       ("Bundestag, 2012", "Bundestag, 2012")),
    ('fig', IM + 'ext-hanau.webp', ("Une fresque à la mémoire des victimes de Hanau", "Ein Gedenkgemälde für die Opfer von Hanau"),
       ("Francfort, 2023 : une fresque en mémoire des neuf victimes de Hanau.", "Frankfurt, 2023: ein Wandbild zum Gedenken an die neun Opfer von Hanau.")),
  ],
  ret=("La violence d'extrême droite a tué à plusieurs reprises et a montré des faiblesses de l'État qui a tardé à la voir.",
       "Rechte Gewalt hat mehrfach getötet und Schwächen eines Staates offengelegt, der sie zu spät erkannte."),
),
dict(
  t=("L'AfD, d'un parti contre l'euro à la droite radicale", "Die AfD: von der Euro-Kritik nach rechts außen"),
  subs=[
    (("2013 : des professeurs contre l'euro", "2013: Professoren gegen den Euro"),
     ["En février 2013, des économistes et des conservateurs, autour de Bernd Lucke, fondent l'<strong>AfD</strong> pour contester les plans de sauvetage de l'euro. Le parti manque de peu le Bundestag puis entre au Parlement européen en 2014. Il attire d'abord des mécontents instruits, soucieux de rigueur budgétaire. Son profil est alors bien différent de l'extrême droite <strong>classique</strong>.",
      "Im Februar 2013 gründen Ökonomen und Konservative um Bernd Lucke die <strong>AfD</strong> gegen die Euro-Rettung. Die Partei verfehlt knapp den Bundestag und zieht 2014 ins Europaparlament ein. Zunächst zieht sie gut ausgebildete Unzufriedene an, denen solide Finanzen wichtig sind. Sie unterscheidet sich damals deutlich vom <strong>klassischen</strong> Rechtsextremismus."]),
    (("2015 : le tournant identitaire", "2015: die Wende zur Identität"),
     ["En juillet 2015, Lucke est évincé par l'aile nationaliste, juste avant la crise des réfugiés. L'<strong>immigration</strong> devient le thème central et la critique de l'islam s'affirme. En 2017, le parti entre au Bundestag. Les départs de modérés se succèdent. À chaque congrès, la ligne se durcit et la frontière avec l'extrême droite devient <strong>floue</strong>.",
      "Im Juli 2015 wird Lucke vom nationalistischen Flügel verdrängt, kurz vor der Flüchtlingskrise. Die <strong>Zuwanderung</strong> wird zum Leitthema, die Islamkritik schärfer. 2017 zieht die Partei in den Bundestag ein. Gemäßigte gehen nacheinander. Mit jedem Parteitag wird der Kurs härter, und die Grenze zum Rechtsextremismus <strong>verschwimmt</strong>."]),
    (("La « remigration » fait scandale", "Die „Remigration“ löst Empörung aus"),
     ["En janvier 2024, la rédaction Correctiv révèle une réunion tenue à Potsdam où des cadres de l'AfD discutent de « <strong>remigration</strong> », le renvoi massif de personnes d'origine étrangère. Le parti dit ne viser que les personnes sans droit de séjour. Le chef de Thuringe, Björn Höcke, est condamné la même année pour un slogan de la SA. En mai 2024, ses alliés européens de droite l'<strong>excluent</strong> de leur groupe.",
      "Im Januar 2024 enthüllt Correctiv ein Treffen in Potsdam, bei dem AfD-Funktionäre über „<strong>Remigration</strong>“ sprachen, die massenhafte Rückführung von Menschen ausländischer Herkunft. Die Partei sagt, sie meine nur Menschen ohne Aufenthaltsrecht. Thüringens AfD-Chef Björn Höcke wird im selben Jahr wegen einer SA-Parole verurteilt. Im Mai 2024 <strong>schließen</strong> die europäischen Verbündeten sie aus ihrer Fraktion aus."]),
  ],
  side=[
    ('lignes', ("Élections fédérales, l'AfD", "Bundestagswahlen: die AfD"),
       [(("2013", "2013"), "4,7 %", 23, '#9db4de'), (("2017", "2017"), "12,6 %", 61, '#1f4e96'), (("2021", "2021"), "10,3 %", 50, '#1f4e96'), (("2025", "2025"), "20,8 %", 100, '#14213d')],
       ("Secondes voix", "Zweitstimmen")),
    ('fig', S + 'afd-siegmund-stand.webp', ("Ulrich Siegmund à un stand de campagne", "Ulrich Siegmund an einem Wahlstand"),
       ("Juillet 2026 : Ulrich Siegmund (AfD) à un stand de campagne en Saxe-Anhalt.", "Juli 2026: Ulrich Siegmund (AfD) an einem Wahlstand in Sachsen-Anhalt.")),
  ],
  ret=("Parti d'économistes eurosceptiques, l'AfD est devenue en quelques années une formation de droite radicale assumée.",
       "Aus einer Partei euroskeptischer Ökonomen wurde in wenigen Jahren eine klar rechtsradikale Kraft."),
),
dict(
  t=("Pourquoi un succès durable", "Warum der Erfolg anhält"),
  subs=[
    (("L'Est, terrain favorable", "Der Osten als guter Boden"),
     ["L'AfD est particulièrement forte à l'Est. La désindustrialisation des années 1990, les départs des jeunes, une défiance envers les partis venus de l'Ouest et une culture démocratique plus récente jouent ensemble. Les chercheurs parlent d'un sentiment d'être un <strong>citoyen de seconde zone</strong>. Aucune de ces causes ne suffit seule, et le parti progresse désormais aussi à l'Ouest.",
      "Die AfD ist vor allem im Osten stark. Die Deindustrialisierung der neunziger Jahre, der Wegzug der Jungen, Misstrauen gegen Parteien aus dem Westen und eine jüngere demokratische Kultur wirken zusammen. Forscher sprechen vom Gefühl, <strong>Bürger zweiter Klasse</strong> zu sein. Keine Ursache erklärt es allein, und die Partei wächst inzwischen auch im Westen."]),
    (("Protestation et conviction", "Protest und Überzeugung"),
     ["Une partie des électeurs vote AfD pour protester contre le gouvernement, les prix ou la politique migratoire. Une autre adhère à ses idées sur la nation et l'identité. La frontière entre ces deux motivations s'estompe quand le vote se répète. Le discours oppose « le peuple » aux <strong>élites</strong>, trait commun aux partis populistes. Il donne un sentiment de <strong>reconnaissance</strong> à ceux qui se sentent oubliés.",
      "Ein Teil der Wähler stimmt aus Protest gegen Regierung, Preise oder Migrationspolitik für die AfD. Ein anderer teilt ihre Vorstellungen von Nation und Identität. Die Grenze zwischen beiden verwischt, wenn die Wahl sich wiederholt. Ihre Rede stellt „das Volk“ den <strong>Eliten</strong> entgegen, ein Zug aller Populisten. Sie gibt Menschen, die sich vergessen fühlen, ein Gefühl der <strong>Anerkennung</strong>."]),
    (("Les réseaux et les appuis étrangers", "Netzwerke und Hilfe von außen"),
     ["L'AfD est très active sur les réseaux sociaux, où elle touche notamment les jeunes. Elle reçoit aussi des soutiens venus de l'étranger. Début 2025, Elon Musk appelle à voter pour elle, et le vice-président américain <strong>J. D. Vance</strong> critique à Munich le pare-feu allemand. Ses adversaires dénoncent des ingérences, et s'inquiètent de sa proximité avec la <strong>Russie</strong>.",
      "Die AfD ist in den sozialen Netzwerken sehr aktiv und erreicht dort besonders Junge. Sie erhält auch Unterstützung aus dem Ausland. Anfang 2025 ruft Elon Musk zu ihrer Wahl auf, und der US-Vizepräsident <strong>J. D. Vance</strong> kritisiert in München die deutsche Brandmauer. Gegner sehen darin Einmischung und warnen vor ihrer Nähe zu <strong>Russland</strong>."]),
  ],
  side=[
    ('pers', S + 'afd-weidel-chrupalla.webp', ("Alice Weidel et Tino Chrupalla", "Alice Weidel und Tino Chrupalla"),
       ("<b>Alice Weidel</b> et <b>Tino Chrupalla</b>, à la tête du parti depuis 2022", "<b>Alice Weidel</b> und <b>Tino Chrupalla</b> führen die Partei seit 2022")),
    ('fig', A + 'victoire-afd-saxe-anhalt.webp', ("Ulrich Siegmund salue la salle devant des drapeaux allemands", "Ulrich Siegmund winkt vor deutschen Fahnen"),
       ("6 septembre 2026 : la victoire de l'AfD en Saxe-Anhalt.", "6. September 2026: Der Wahlsieg der AfD in Sachsen-Anhalt.")),
    ('texte', ("Les membres comptés comme extrémistes", "Als extremistisch gezählte Mitglieder"),
       [("Le Verfassungsschutz estime à environ 28 000 les membres de l'AfD dans le potentiel d'extrême droite.", "Der Verfassungsschutz zählt rund 28 000 AfD-Mitglieder zum rechtsextremen Potenzial.")],
       ("Rapport annuel 2025", "Jahresbericht 2025")),
  ],
  ret=("Le succès de l'AfD mêle ressentiment social, héritage de la réunification, idées et communication.",
       "Der Erfolg der AfD speist sich aus sozialem Unmut, den Folgen der Einheit, Ideen und Kommunikation."),
),
dict(
  t=("La démocratie répond", "Die Antwort der Demokratie"),
  subs=[
    (("Le renseignement intérieur observe", "Der Verfassungsschutz beobachtet"),
     ["L'Office de protection de la Constitution surveille les mouvements hostiles à l'ordre démocratique. Il classe l'AfD comme <strong>cas suspect</strong> en 2021, puis comme extrémiste avérée en mai 2025. La justice a gelé ce dernier classement en attendant le jugement, prévu à partir de mars 2027 à Cologne. Le parti dénonce une manœuvre politique, les autorités invoquent des <strong>critères</strong> juridiques. D'ici là, il reste un cas suspect aux yeux du renseignement.",
      "Der Verfassungsschutz beobachtet verfassungsfeindliche Bestrebungen. 2021 führt er die AfD als <strong>Verdachtsfall</strong>, im Mai 2025 als gesichert rechtsextremistisch. Die Justiz hat diese Einstufung bis zum Urteil gestoppt, verhandelt wird ab März 2027 vor dem Kölner Verwaltungsgericht. Die Partei spricht von einem politischen Manöver, die Behörden von rechtlichen <strong>Kriterien</strong>. Bis dahin bleibt sie für die Behörde ein Verdachtsfall."]),
    (("La société descend dans la rue", "Die Gesellschaft geht auf die Straße"),
     ["Après les révélations de Potsdam, des millions de personnes manifestent en janvier et février 2024, dans les grandes villes comme dans les petites. Le 12 décembre 2026, contre le gouvernement AfD de Saxe-Anhalt, les organisateurs comptent plus de 130 000 personnes dans une quarantaine de villes. Associations et Églises y prennent part. Ces <strong>mobilisations</strong> montrent que la question dépasse les seuls partis. Les organisateurs veulent défendre les droits fondamentaux.",
      "Nach den Enthüllungen von Potsdam demonstrieren im Januar und Februar 2024 Millionen, in großen wie in kleinen Städten. Am 12. Dezember 2026 zählen die Veranstalter gegen die AfD-Regierung in Sachsen-Anhalt mehr als 130 000 Menschen in über 40 Städten. Verbände und Kirchen sind dabei. Diese <strong>Mobilisierung</strong> zeigt, dass die Frage über die Parteien hinausgeht. Die Veranstalter wollen die Grundrechte verteidigen."]),
    (("Le pare-feu et l'interdiction", "Brandmauer und Verbot"),
     ["Les partis refusent de gouverner avec l'AfD : c'est la <strong>Brandmauer</strong>. En janvier 2025, une motion de la CDU/CSU sur la migration passe au Bundestag avec ses voix, ce qui déclenche des protestations. Quant à une interdiction, seuls le Bundestag, le Bundesrat ou le gouvernement peuvent la demander. Ce débat reste ouvert, sans demande à la Cour à <strong>ce jour</strong>. Les partis de la coalition n'y sont pas tous favorables.",
      "Die Parteien lehnen ein Regieren mit der AfD ab: die <strong>Brandmauer</strong>. Im Januar 2025 passiert ein Unionsantrag zur Migration mit ihren Stimmen den Bundestag, was Proteste auslöst. Ein Verbot können nur Bundestag, Bundesrat oder Bundesregierung beantragen. Die Debatte bleibt offen, ein Antrag liegt <strong>bisher</strong> nicht vor. Auch in der Koalition ist man sich darüber uneins."]),
  ],
  side=[
    ('lignes', ("Potentiel d'extrême droite", "Rechtsextremes Potenzial"),
       [(("Total, 2025", "Insgesamt 2025"), "58 700", 100, '#3d3d7a'), (("Dont prêts à la violence", "Davon gewaltorientiert"), "15 600", 27, '#b3282d')],
       ("Personnes, rapport du Verfassungsschutz", "Personen, Verfassungsschutzbericht")),
    ('fig', A + 'allemagne-manifestations-afd-saxe-anhalt-130000-2026.webp', ("Une manifestation sur une place en hiver", "Eine Demonstration auf einem Platz im Winter"),
       ("Décembre 2026 : une manifestation contre le gouvernement AfD de Saxe-Anhalt.", "Dezember 2026: eine Demonstration gegen die AfD-Regierung in Sachsen-Anhalt.")),
    ('texte', ("Quatre niveaux de vigilance", "Stufen der Beobachtung"),
       [("Cas d'examen, cas suspect, extrémiste avéré : le renseignement monte par degrés, sous contrôle des juges.", "Prüffall, Verdachtsfall, gesichert extremistisch: Die Behörde stuft in Schritten ein, unter Kontrolle der Gerichte.")],
       ("Office de protection de la Constitution", "Verfassungsschutz")),
  ],
  ret=("Droit, société civile et refus d'alliance forment les trois lignes de défense, toutes débattues.",
       "Recht, Zivilgesellschaft und die Absage an Bündnisse sind drei Verteidigungslinien, alle umstritten."),
),
dict(
  t=("Un débat européen", "Eine europäische Debatte"),
  subs=[
    (("Une vague qui dépasse l'Allemagne", "Eine Welle über Deutschland hinaus"),
     ["Partout en Europe, des partis nationalistes progressent. En Autriche, le <strong>FPÖ</strong> arrive en tête des élections de 2024. En Italie, Giorgia Meloni gouverne depuis 2022. En France, le RN pèse lourd. L'AfD est jugée plus radicale que certains de ses voisins, et le RN a refusé de siéger avec elle au Parlement européen. Ces différences montrent qu'il n'y a pas une seule extrême droite. Chacun a son histoire et sa stratégie.",
      "In ganz Europa legen nationalistische Parteien zu. In Österreich wird die <strong>FPÖ</strong> 2024 stärkste Kraft. In Italien regiert Giorgia Meloni seit 2022. In Frankreich ist der RN stark. Die AfD gilt als radikaler als manche Nachbarn, und der RN will im Europaparlament nicht mit ihr in einer Fraktion sitzen. Es gibt also nicht die eine extreme Rechte. Jede dieser Parteien hat ihre eigene Geschichte und Strategie."]),
    (("Les intégrer ou les isoler ?", "Einbinden oder ausgrenzen?"),
     ["Faut-il intégrer ces partis au pouvoir pour les modérer, ou les tenir à l'écart ? L'Autriche a gouverné avec le FPÖ, l'Allemagne s'y refuse. Chaque choix a ses <strong>risques</strong> : banaliser des idées, ou laisser une opposition s'ériger en seule alternative. Le ministre de l'Intérieur Alexander Dobrindt veut battre l'AfD en gouvernant mieux plutôt qu'en l'interdisant. Les juges, eux, ne tranchent que le droit. Aucune de ces voies n'est sans coût.",
      "Soll man solche Parteien in die Regierung holen, um sie zu mäßigen, oder ausgrenzen? Österreich hat mit der FPÖ regiert, Deutschland lehnt das ab. Jede Wahl hat <strong>Risiken</strong>: Ideen zu normalisieren oder eine Opposition als einzige Alternative erscheinen zu lassen. Innenminister Alexander Dobrindt will die AfD durch besseres Regieren schlagen statt durch ein Verbot. Die Richter entscheiden allein über das Recht. Keiner dieser Wege ist ohne Kosten."]),
    (("Ce que la copie peut dire", "Was man in der Arbeit sagen kann"),
     ["La question n'est pas seulement allemande : une démocratie peut-elle se protéger sans restreindre le pluralisme ? L'Allemagne répond avec des institutions conçues après 1945, mais les urnes pèsent plus que jamais. Une bonne copie distingue les <strong>niveaux</strong> : droit, politique, société. Elle évite de confondre les électeurs avec les cadres, et les sondages avec les <strong>résultats</strong>. L'exemple allemand mérite d'être comparé à d'autres pays.",
      "Die Frage ist nicht nur deutsch: Kann sich eine Demokratie schützen, ohne den Pluralismus einzuschränken? Deutschland antwortet mit Institutionen aus der Zeit nach 1945, doch die Wahlurnen wiegen schwerer denn je. Eine gute Arbeit trennt die <strong>Ebenen</strong>: Recht, Politik, Gesellschaft. Sie verwechselt weder Wähler mit Funktionären noch Umfragen mit <strong>Ergebnissen</strong>. Das deutsche Beispiel lohnt den Vergleich mit anderen Ländern."]),
  ],
  side=[
    ('lignes', ("Autriche, 2024", "Österreich 2024"),
       [(("FPÖ", "FPÖ"), "28,8 %", 100, '#3d3d7a'), (("ÖVP", "ÖVP"), "26,3 %", 91, '#14213d'), (("SPÖ", "SPÖ"), "21,1 %", 73, '#b3282d')],
       ("Élections au Conseil national", "Nationalratswahl")),
    ('texte', ("Un principe de prudence", "Ein Grundsatz der Vorsicht"),
       [("La Cour de Karlsruhe n'a jamais interdit un parti du seul fait de son score électoral.", "Das Bundesverfassungsgericht hat keine Partei allein wegen ihres Wahlergebnisses verboten.")],
       ("Jurisprudence constitutionnelle", "Verfassungsrechtsprechung")),
    ('fig', A + 'allemagne-dobrindt-schattenfront-espionnage-sabotage-2026.webp', ("Alexander Dobrindt parle devant des micros", "Alexander Dobrindt spricht vor Mikrofonen"),
       ("<b>Alexander Dobrindt</b> (CSU), ministre fédéral de l'Intérieur.", "<b>Alexander Dobrindt</b> (CSU), Bundesinnenminister.")),
  ],
  ret=("Le cas allemand est un test pour toutes les démocraties : se défendre sans renier ce qu'elles défendent.",
       "Der deutsche Fall ist ein Test für alle Demokratien: sich schützen, ohne aufzugeben, was man schützt."),
),
]

MOTS = [('der Rechtsextremismus', "l'extrémisme de droite"), ('der Verdachtsfall', 'le cas suspect'), ('die Remigration', 'la « remigration »'),
        ('die Protestwahl', 'le vote protestataire'), ('die Fremdenfeindlichkeit', 'la xénophobie'), ('der Anschlag', "l'attentat"),
        ('die Zivilgesellschaft', 'la société civile'), ('der Verfassungsschutz', 'le renseignement intérieur'),
        ('die wehrhafte Demokratie', 'la démocratie militante'), ('die Hetze', 'la propagande de haine')]

ARTICLE = dict(href='../../../../actualites/de/articles/manifestations-anti-extreme-droite.html',
  img=A + 'manifestations-anti-extreme-droite.webp',
  alt=("Image de l'article sur les manifestations", "Bild zum Artikel über die Demonstrationen"),
  meta=("Allemagne · Septembre 2026", "Deutschland · September 2026"),
  titre=("La rue contre l'extrême droite", "Die Straße gegen Rechts"),
  resume=("Une semaine après la victoire de l'AfD en Saxe-Anhalt, des dizaines de milliers d'Allemands manifestent contre sa <strong>progression</strong>.",
          "Eine Woche nach dem AfD-Sieg in Sachsen-Anhalt demonstrieren Zehntausende gegen ihren <strong>Aufstieg</strong>."))

SOURCES = [
  (("2025", "2025"), 'BfV', '#e3eefb', '#1d4fa0',
   ("Le rapport du Verfassungsschutz sur l'extrémisme de droite (en allemand).", "Der Verfassungsschutz zum Rechtsextremismus."),
   'https://www.verfassungsschutz.de/DE/verfassungsschutz/der-bericht/vsb-rechtsextremismus/vsb-rechtsextremismus_node.html', ("BfV : ouvrir la source", "BfV: Quelle öffnen")),
  (("En ligne", "Online"), 'bpb', '#fbe9ea', '#a3232a',
   ("Le dossier du bpb sur l'extrémisme de droite (en allemand).", "Das Dossier der bpb zum Rechtsextremismus."),
   'https://www.bpb.de/themen/rechtsextremismus/', ("bpb : ouvrir la source", "bpb: Quelle öffnen")),
  (("En ligne", "Online"), 'HdG', '#dff1ee', '#0b6158',
   ("Les défis de la démocratie depuis les années 2000, au musée Haus der Geschichte (en allemand).", "Herausforderungen seit den 2000er Jahren beim Haus der Geschichte."),
   'https://www.hdg.de/lemo/kapitel/neue-herausforderungen.html', ("LeMO : ouvrir la source", "LeMO: Quelle öffnen")),
]
