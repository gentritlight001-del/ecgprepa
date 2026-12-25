"""Cours complet « Weimar et le nazisme » (fiche 01 de l'Allemagne), contenu bilingue (fr, de).

Construit par `python3 outils/civi-express/cours/bati.py weimar_de`. Base : ancien chapitre civi-de-3 (historique git), recherches
de décembre 2026 (élection de Siegmund, résolution du Bundesrat sur l'AfD).
"""
IM = 'images/'
A = '../../../../actualites/de/images/'

META = dict(fichier='weimar-et-le-nazisme', langue='allemand', dossier='allemagne', fil=('Allemagne', 'Weimar et le nazisme'),
  titre=("Weimar et le nazisme · Civilisation germanophone", "Weimar und der Nationalsozialismus · Landeskunde"),
  og="Weimar et le nazisme", photo=IM + 'weimar-partage.webp', pays='Allemagne', accent='#8a2a2a', gauche=3,
  desc=("Cours complet sur la République de Weimar et le nazisme : naissance en 1918, crises, chute de la démocratie en 1933, dictature, "
        "guerre et Shoah, leçons pour aujourd'hui, avec 10 mots pour ta copie."))

HERO = dict(h1size=54,
  kick=('Civilisation germanophone · Allemagne · Fiche 01', 'Landeskunde · Deutschland · Blatt 01'),
  h1=("Weimar et<br>le nazisme", 'Weimar und<br>der National&shy;sozialismus'),
  chapo=("La première démocratie allemande naît d'une défaite en 1918 et meurt quatorze ans plus tard. Elle laisse place à une <strong>dictature</strong> qui déclenche une guerre mondiale et commet la <strong>Shoah</strong>. Comprendre comment une démocratie peut se détruire <strong>de l'intérieur</strong> reste au cœur de la culture politique allemande.",
         "Die erste deutsche Demokratie entsteht 1918 aus einer Niederlage und stirbt vierzehn Jahre später. An ihre Stelle tritt eine <strong>Diktatur</strong>, die einen Weltkrieg beginnt und die <strong>Shoah</strong> verübt. Wie eine Demokratie sich <strong>von innen</strong> zerstören kann, steht bis heute im Zentrum der politischen Kultur Deutschlands."),
  quote=("« Le peuple allemand <span style=\"white-space: nowrap\">a vaincu sur toute la ligne. »</span>",
         "„Das deutsche Volk hat auf der <span style=\"white-space: nowrap\">ganzen Linie gesiegt.“</span>"),
  qsrc=("Philipp Scheidemann, en proclamant la République à Berlin, 9 novembre 1918",
        "Philipp Scheidemann bei der Ausrufung der Republik in Berlin, 9. November 1918"),
  img=IM + 'weimar-scheidemann.webp',
  alt=("Philipp Scheidemann parle à la foule depuis une fenêtre du Reichstag", "Philipp Scheidemann spricht von einem Fenster des Reichstags zur Menge"),
  cap=("Berlin, 9 novembre 1918 : Scheidemann s'adresse à la foule depuis une fenêtre du Reichstag.", "Berlin, 9. November 1918: Scheidemann spricht von einem Fenster des Reichstags zur Menge."),
  ess=(("L'essentiel en 3 idées", 'Das Wichtigste in 3 Punkten'), [
    (("Une démocratie sans assez de démocrates", "Eine Demokratie ohne genug Demokraten"), ("Weimar a une constitution moderne, mais une partie des élites et de la société ne l'accepte jamais.", "Weimar hat eine moderne Verfassung, doch Teile der Eliten und der Gesellschaft nehmen sie nie an.")),
    (("La crise ouvre la porte aux extrêmes", "Die Krise öffnet den Extremen die Tür"), ("L'effondrement économique de 1929 et le contournement du Parlement préparent l'arrivée de Hitler.", "Der Zusammenbruch von 1929 und die Entmachtung des Parlaments bereiten Hitlers Aufstieg vor.")),
    (("La dictature mène à la guerre et au génocide", "Die Diktatur führt zu Krieg und Völkermord"), ("Le régime nazi détruit les libertés, puis assassine des millions de personnes au nom d'une idéologie raciste.", "Das NS-Regime zerstört die Freiheit und ermordet dann Millionen im Namen einer rassistischen Ideologie.")),
  ]),
)

CHAPS = [
dict(
  t=("Une république née de la défaite", "Eine Republik aus der Niederlage"),
  subs=[
    (("La défaite de 1918 provoque une révolution", "Die Niederlage von 1918 löst eine Revolution aus"),
     ["À l'automne 1918, l'armée est à bout et le haut commandement réclame un armistice. Les marins de Kiel refusent un dernier combat, et des <strong>conseils d'ouvriers et de soldats</strong> se forment dans tout le pays. Le 9 novembre, l'abdication de l'empereur est annoncée et la <strong>République</strong> proclamée. L'Empire disparaît en quelques jours, sans guerre civile immédiate. Le pays vit ce basculement comme un choc, sans l'avoir préparé.",
      "Im Herbst 1918 ist die Armee am Ende, und die Oberste Heeresleitung verlangt einen Waffenstillstand. Die Matrosen in Kiel verweigern ein letztes Gefecht, im ganzen Land entstehen <strong>Arbeiter- und Soldatenräte</strong>. Am 9. November wird die Abdankung des Kaisers verkündet und die <strong>Republik</strong> ausgerufen. Das Kaiserreich verschwindet in wenigen Tagen. Das Land erlebt diesen Umbruch als Schock, auf den niemand vorbereitet ist."]),
    (("La gauche se déchire dès les premières semaines", "Die Linke spaltet sich schon in den ersten Wochen"),
     ["Friedrich Ebert, social-démocrate à la tête du gouvernement, veut une démocratie parlementaire, pas une révolution à la russe. Il s'allie à l'armée et laisse des <strong>corps francs</strong> écraser l'insurrection spartakiste de janvier 1919, au cours de laquelle Rosa Luxemburg et Karl Liebknecht sont assassinés. Le SPD et le parti communiste restent <strong>ennemis</strong> jusqu'à la fin. Cette division affaiblit durablement le camp démocratique face à l'extrême droite.",
      "Der Sozialdemokrat Friedrich Ebert an der Spitze der Regierung will eine parlamentarische Demokratie, keine Revolution nach russischem Vorbild. Er verbündet sich mit der Armee und lässt <strong>Freikorps</strong> den Spartakusaufstand vom Januar 1919 niederschlagen, bei dem Rosa Luxemburg und Karl Liebknecht ermordet werden. SPD und KPD bleiben bis zum Ende <strong>Feinde</strong>. Diese Spaltung schwächt das demokratische Lager gegen die extreme Rechte auf Dauer."]),
    (("Une constitution très moderne mais vulnérable", "Eine moderne, aber verletzliche Verfassung"),
     ["La constitution d'août 1919 garantit des <strong>libertés</strong>, des droits sociaux et le vote des femmes. La proportionnelle permet à de nombreux partis d'entrer au Parlement, ce qui rend les coalitions fragiles. Surtout, le président, élu au suffrage direct, reçoit par l'<strong>article 48</strong> le droit de gouverner par décrets en cas d'urgence. Cette porte de secours servira à vider le régime de l'intérieur. Beaucoup de juges, d'officiers et de fonctionnaires de l'Empire restent en poste.",
      "Die Verfassung vom August 1919 garantiert <strong>Freiheitsrechte</strong>, soziale Rechte und das Frauenwahlrecht. Das Verhältniswahlrecht bringt viele Parteien ins Parlament, was Koalitionen schwach macht. Vor allem darf der direkt gewählte Präsident nach <strong>Artikel 48</strong> im Notfall mit Verordnungen regieren. Diese Hintertür dient später dazu, die Demokratie von innen auszuhöhlen. Viele Richter, Offiziere und Beamte aus dem Kaiserreich bleiben im Amt."]),
  ],
  side=[
    ('pers', IM + 'weimar-portrait-ebert.webp', ("Portrait de Friedrich Ebert", "Porträt von Friedrich Ebert"),
       ("<b>Friedrich Ebert</b>, président de la République de 1919 à sa mort en 1925", "<b>Friedrich Ebert</b>, Reichspräsident von 1919 bis zu seinem Tod 1925")),
    ('lignes', ("Assemblée constituante, 19 janvier 1919", "Wahl zur Nationalversammlung, 19. Januar 1919"),
       [(("SPD", "SPD"), "37,9 %", 76, '#b3282d'), (("Zentrum (catholiques)", "Zentrum (Katholiken)"), "19,7 %", 39, '#14213d'), (("DDP (libéraux)", "DDP (Liberale)"), "18,6 %", 37, '#1f4e96'), (("Nationalistes (DNVP)", "Nationale (DNVP)"), "10,3 %", 21, '#9db4de')],
       ("Résultats officiels, premières élections avec le vote des femmes", "Amtliches Ergebnis, erste Wahl mit Frauenwahlrecht")),
    ('texte', ("La légende du « coup de poignard »", "Die „Dolchstoßlegende“"),
       [("La droite affirme que l'armée, invaincue au front, a été trahie à l'arrière : c'est faux, l'état-major avait lui-même demandé l'armistice.", "Die Rechte behauptet, das unbesiegte Heer sei von der Heimat verraten worden: falsch, die Heeresleitung selbst hatte den Waffenstillstand verlangt.")],
       ("Hindenburg la défend devant une commission en 1919", "Hindenburg vertritt sie 1919 vor einem Ausschuss")),
  ],
  ret=("La République naît dans la défaite, avec des adversaires à gauche comme à droite et une constitution qui prévoit déjà sa suspension.",
       "Die Republik entsteht aus der Niederlage, mit Gegnern links und rechts und einer Verfassung, die ihre Aushebelung möglich macht."),
),
dict(
  t=("Crises et répit, 1919-1929", "Krisen und Atempause 1919–1929"),
  subs=[
    (("Le traité de Versailles nourrit le ressentiment", "Der Versailler Vertrag nährt den Groll"),
     ["Signé en juin 1919, le traité impose à l'Allemagne des pertes de territoires, une armée réduite et de lourdes <strong>réparations</strong>. L'article 231 lui attribue la responsabilité de la guerre. Presque tous les partis le jugent injuste et parlent d'un <strong>« diktat »</strong>. Les nationalistes en accusent ceux qui l'ont signé, les démocrates, qui portent ainsi le poids d'une défaite qu'ils n'ont pas provoquée. Des assassinats politiques frappent même des ministres, dont Walther Rathenau en 1922.",
      "Der im Juni 1919 unterzeichnete Vertrag nimmt Deutschland Gebiete, begrenzt das Heer und verlangt hohe <strong>Reparationen</strong>. Artikel 231 gibt ihm die Verantwortung für den Krieg. Fast alle Parteien halten das für ungerecht und sprechen von einem <strong>„Diktat“</strong>. Die Nationalisten geben den Demokraten die Schuld, die unterschrieben haben. Politische Morde treffen sogar Minister, 1922 etwa Walther Rathenau."]),
    (("1923, l'année où la monnaie ne vaut plus rien", "1923: Das Geld verliert jeden Wert"),
     ["En janvier 1923, la France et la Belgique occupent la Ruhr après des retards de livraisons. Berlin encourage la <strong>résistance passive</strong> et imprime de la monnaie pour la financer : c'est l'hyperinflation. L'épargne des classes moyennes disparaît. En novembre, Hitler tente un <strong>putsch</strong> à Munich, qui échoue ; il décide ensuite de conquérir le pouvoir par les urnes. Beaucoup d'Allemands gardent de cette année une peur durable de l'inflation. Les gagnants sont ceux qui possèdent des biens ou des dettes.",
      "Im Januar 1923 besetzen Frankreich und Belgien nach Lieferrückständen das Ruhrgebiet. Berlin unterstützt den <strong>passiven Widerstand</strong> und druckt dafür Geld: die Folge ist die Hyperinflation. Die Ersparnisse der Mittelschicht sind weg. Im November versucht Hitler in München einen <strong>Putsch</strong>, der scheitert; danach will er die Macht über die Wahlen erobern. Viele Deutsche behalten aus diesem Jahr eine dauerhafte Angst vor Inflation. Gewinner sind alle, die Sachwerte oder Schulden haben."]),
    (("Stresemann offre à la République un répit fragile", "Stresemann verschafft der Republik eine Atempause"),
     ["À partir de 1924, une nouvelle monnaie, un plan américain pour les réparations et les accords de <strong>Locarno</strong> avec la France ramènent le calme. L'Allemagne entre à la Société des Nations. Berlin devient un foyer d'<strong>avant-garde</strong>, du Bauhaus au cinéma. Mais cette prospérité repose sur des capitaux américains prêtés à court terme, qui peuvent repartir à tout moment. En 1925, les électeurs portent pourtant à la présidence un vieux maréchal monarchiste, Hindenburg.",
      "Ab 1924 bringen eine neue Währung, ein amerikanischer Plan für die Reparationen und die <strong>Locarno-Verträge</strong> mit Frankreich Ruhe. Deutschland tritt dem Völkerbund bei. Berlin wird zum Zentrum der <strong>Avantgarde</strong>, vom Bauhaus bis zum Kino. Doch der Aufschwung hängt an kurzfristigen amerikanischen Krediten, die jederzeit abgezogen werden können. 1925 wählen die Bürger dennoch den alten, monarchistischen Feldmarschall Hindenburg zum Präsidenten."]),
  ],
  side=[
    ('fig', IM + 'weimar-inflation-1923.webp', ("Un homme tapisse un mur avec des billets de banque", "Ein Mann tapeziert eine Wand mit Geldscheinen"),
       ("1923 : des billets devenus sans valeur servent de papier peint.", "1923: Wertlose Geldscheine dienen als Tapete.")),
    ('lignes', ("Prix d'un dollar en marks", "Ein US-Dollar in Mark"),
       [(("Juillet 1914", "Juli 1914"), "4,2", 2, '#9db4de'), (("Janvier 1923", "Januar 1923"), "≈ 18 000", 8, '#1f4e96'), (("Novembre 1923", "November 1923"), "4 200 000 000 000", 100, '#b3282d')],
       ("Cours officiels de la Reichsbank (arrondis)", "Amtliche Kurse der Reichsbank (gerundet)")),
    ('texte', ("Un Nobel pour la paix en 1926", "Friedensnobelpreis 1926"),
       [("Gustav Stresemann le reçoit avec le Français Aristide Briand, pour leur rapprochement après Locarno.", "Gustav Stresemann erhält ihn mit dem Franzosen Aristide Briand für die Annäherung nach Locarno.")],
       ("Fondation Nobel", "Nobelstiftung")),
  ],
  ret=("La République survit à la violence et à l'hyperinflation, mais son calme de 1924 à 1929 repose sur des bases étroites.",
       "Die Republik übersteht Gewalt und Inflation, aber die Ruhe von 1924 bis 1929 steht auf schmalem Grund."),
),
dict(
  t=("La chute, 1929-1933", "Der Untergang 1929–1933"),
  subs=[
    (("La crise de 1929 vide le centre politique", "Die Krise von 1929 leert die politische Mitte"),
     ["Après le krach de Wall Street, les capitaux américains repartent et les faillites se multiplient. Le <strong>chômage</strong> devient massif et touche toutes les couches sociales. Les électeurs se détournent des partis modérés au profit des <strong>extrêmes</strong>, le parti nazi d'un côté, le parti communiste de l'autre, et la violence de rue s'installe. Les gouvernements successifs paraissent impuissants face à la misère.",
      "Nach dem Börsenkrach an der Wall Street werden die amerikanischen Kredite abgezogen, und die Pleiten häufen sich. Die <strong>Arbeitslosigkeit</strong> wird zur Massenerscheinung in allen Schichten. Viele Wähler verlassen die gemäßigten Parteien und wählen die <strong>Extreme</strong>, die NSDAP auf der einen, die KPD auf der anderen Seite. Straßengewalt wird alltäglich. Die Regierungen wirken gegenüber der Not hilflos."]),
    (("Le Parlement est contourné bien avant Hitler", "Das Parlament wird lange vor Hitler umgangen"),
     ["En 1930, la coalition au pouvoir éclate. Le président Hindenburg nomme alors des chanceliers sans majorité, qui gouvernent par <strong>décrets d'urgence</strong> grâce à l'article 48. Le chancelier Brüning mène une politique d'austérité qui aggrave la crise. Le Reichstag ne fait plus les lois : la République devient un <strong>régime présidentiel</strong> avant d'être une dictature.",
      "1930 zerbricht die Regierungskoalition. Reichspräsident Hindenburg ernennt nun Kanzler ohne Mehrheit, die dank Artikel 48 mit <strong>Notverordnungen</strong> regieren. Kanzler Brüning betreibt eine Sparpolitik, die die Krise verschärft. Der Reichstag macht kaum noch Gesetze: Die Republik wird zum <strong>Präsidialregime</strong>, bevor sie zur Diktatur wird."]),
    (("Hitler arrive au pouvoir par un calcul de conservateurs", "Hitler kommt durch ein Kalkül der Konservativen an die Macht"),
     ["Le parti nazi n'obtient jamais la majorité absolue dans des élections libres, et il recule même à la fin de 1932. Pourtant, des conservateurs persuadés de pouvoir <strong>« apprivoiser »</strong> Hitler poussent Hindenburg à le nommer chancelier le 30 janvier 1933. Ils entrent avec lui au gouvernement. En quelques semaines, c'est Hitler qui les écarte.",
      "Die NSDAP erreicht in freien Wahlen nie die absolute Mehrheit, Ende 1932 verliert sie sogar Stimmen. Dennoch drängen Konservative, die Hitler <strong>„zähmen“</strong> wollen, Hindenburg dazu, ihn am 30. Januar 1933 zum Kanzler zu ernennen. Sie treten mit ihm in die Regierung ein. Schon nach wenigen Wochen drängt Hitler sie beiseite."]),
  ],
  side=[
    ('lignes', ("Le parti nazi aux élections du Reichstag", "Die NSDAP bei den Reichstagswahlen"),
       [(("Mai 1928", "Mai 1928"), "2,6 %", 6, '#9db4de'), (("Septembre 1930", "September 1930"), "18,3 %", 42, '#1f4e96'), (("Juillet 1932", "Juli 1932"), "37,3 %", 85, '#b3282d'), (("Novembre 1932", "November 1932"), "33,1 %", 75, '#14213d')],
       ("Résultats officiels", "Amtliche Ergebnisse")),
    ('lignes', ("Chômeurs inscrits, en millions", "Registrierte Arbeitslose in Millionen"),
       [(("Septembre 1929", "September 1929"), "1,3", 21, '#9db4de'), (("Février 1932", "Februar 1932"), "6,1", 100, '#b3282d')],
       ("Statistiques du Reich", "Statistik des Deutschen Reichs")),
  ],
  ret=("La crise affaiblit les démocrates, mais c'est le choix d'un petit cercle autour du président qui porte Hitler au pouvoir.",
       "Die Krise schwächt die Demokraten, doch an die Macht bringt Hitler die Entscheidung eines kleinen Kreises um den Präsidenten."),
),
dict(
  t=("La dictature, 1933-1939", "Die Diktatur 1933–1939"),
  subs=[
    (("En quelques mois, la démocratie disparaît", "In wenigen Monaten verschwindet die Demokratie"),
     ["L'incendie du Reichstag, en février 1933, sert de prétexte pour suspendre les libertés. La <strong>loi des pleins pouvoirs</strong> de mars permet au gouvernement de légiférer sans le Parlement. Syndicats et partis sont interdits ou dissous, les Länder mis au pas. À l'été 1933, il ne reste qu'un seul parti. Après la mort de Hindenburg en 1934, Hitler cumule tous les pouvoirs. Cette prise de contrôle se fait avec une façade de légalité. Aucune institution n'est plus en mesure de s'y opposer.",
      "Der Reichstagsbrand im Februar 1933 dient als Vorwand, um die Grundrechte auszusetzen. Das <strong>Ermächtigungsgesetz</strong> vom März erlaubt der Regierung, ohne Parlament Gesetze zu machen. Gewerkschaften und Parteien werden verboten oder aufgelöst, die Länder gleichgeschaltet. Im Sommer 1933 gibt es nur noch eine Partei. Nach Hindenburgs Tod 1934 hält Hitler alle Macht. Diese Machtübernahme geschieht unter dem Schein der Legalität. Keine Institution kann sich noch dagegen stellen."]),
    (("La terreur et l'adhésion vont ensemble", "Terror und Zustimmung gehören zusammen"),
     ["Opposants, communistes et sociaux-démocrates sont les premiers envoyés dans des <strong>camps de concentration</strong>, dès 1933. La police politique, la Gestapo, surveille la population. Mais le régime cherche aussi l'adhésion : la propagande, les grands rassemblements, le recul du chômage, porté par le réarmement, et les succès de politique étrangère lui valent un <strong>soutien</strong> large. Les jeunes sont embrigadés dans les Jeunesses hitlériennes. Se taire devient souvent le prix de la tranquillité.",
      "Gegner, Kommunisten und Sozialdemokraten werden schon 1933 als Erste in <strong>Konzentrationslager</strong> gesperrt. Die Gestapo überwacht die Bevölkerung. Das Regime wirbt aber auch um Zustimmung: Propaganda, Massenaufmärsche, sinkende Arbeitslosigkeit dank der Aufrüstung und außenpolitische Erfolge bringen ihm breite <strong>Unterstützung</strong>. Die Jugend wird in der Hitlerjugend erfasst. Schweigen und wegsehen wird für viele zum Preis eines ruhigen Lebens."]),
    (("Les Juifs sont exclus par la loi puis par la violence", "Juden werden erst per Gesetz, dann mit Gewalt ausgegrenzt"),
     ["Le boycott des commerces juifs d'avril 1933 ouvre des années d'<strong>exclusion</strong>. Les lois de Nuremberg de 1935 privent les Juifs de la citoyenneté et interdisent les mariages avec des non-Juifs. Lors du <strong>pogrom de novembre 1938</strong>, synagogues et magasins sont détruits et des milliers d'hommes arrêtés. Beaucoup de Juifs fuient, quand d'autres pays acceptent de les accueillir. L'antisémitisme devient ainsi une loi d'État, appliquée par l'administration. Ceux qui partent doivent souvent abandonner leurs biens.",
      "Der Boykott jüdischer Geschäfte im April 1933 beginnt Jahre der <strong>Ausgrenzung</strong>. Die Nürnberger Gesetze von 1935 nehmen den Juden die Staatsbürgerschaft und verbieten Ehen mit Nichtjuden. Beim <strong>Novemberpogrom 1938</strong> werden Synagogen und Läden zerstört, Tausende Männer verhaftet. Viele Juden fliehen, wenn andere Länder sie überhaupt aufnehmen. So wird der Antisemitismus zum Staatsgesetz, das die Verwaltung ausführt. Wer geht, muss oft sein Vermögen zurücklassen."]),
  ],
  side=[
    ('fig', IM + 'weimar-reichstag-1933.webp', ("Hitler à la tribune devant le Reichstag, des députés en uniforme derrière lui", "Hitler spricht vor dem Reichstag, hinter ihm Abgeordnete in Uniform"),
       ("23 mars 1933 : Hitler défend la loi des pleins pouvoirs à l'opéra Kroll.", "23. März 1933: Hitler wirbt in der Kroll-Oper für das Ermächtigungsgesetz.")),
    ('lignes', ("Vote de la loi des pleins pouvoirs", "Abstimmung über das Ermächtigungsgesetz"),
       [(("Pour", "Dafür"), "444", 100, '#b3282d'), (("Contre (le SPD seul)", "Dagegen (nur die SPD)"), "94", 21, '#14213d')],
       ("Les députés communistes étaient arrêtés ou en fuite", "Die KPD-Abgeordneten waren verhaftet oder geflohen")),
    ('fig', IM + 'weimar-boycott-1933.webp', ("Un SA devant la vitrine d'un commerce juif à Berlin, une affiche appelle au boycott", "Ein SA-Mann vor einem jüdischen Geschäft in Berlin, ein Plakat ruft zum Boykott auf"),
       ("Berlin, 1er avril 1933 : des SA bloquent un commerce juif.", "Berlin, 1. April 1933: SA-Männer stehen vor einem jüdischen Geschäft.")),
  ],
  ret=("Le régime détruit l'État de droit en quelques mois et transforme l'antisémitisme en politique officielle.",
       "Das Regime zerstört in Monaten den Rechtsstaat und macht den Antisemitismus zur Staatspolitik."),
),
dict(
  t=("La guerre et la Shoah", "Krieg und Shoah"),
  subs=[
    (("La guerre est d'emblée une guerre d'anéantissement", "Der Krieg ist von Anfang an ein Vernichtungskrieg"),
     ["Après le réarmement, l'annexion de l'Autriche et le démembrement de la Tchécoslovaquie, l'invasion de la <strong>Pologne</strong> en septembre 1939 ouvre la guerre. Après des victoires rapides à l'Ouest, l'attaque de l'URSS en 1941 est pensée comme une conquête d'<strong>« espace vital »</strong> : des civils et des prisonniers soviétiques meurent par millions, de faim ou sous les balles.",
      "Nach Aufrüstung, Anschluss Österreichs und Zerschlagung der Tschechoslowakei beginnt mit dem Überfall auf <strong>Polen</strong> im September 1939 der Krieg. Nach schnellen Siegen im Westen ist der Angriff auf die Sowjetunion 1941 als Eroberung von <strong>„Lebensraum“</strong> geplant: Millionen Zivilisten und sowjetische Gefangene sterben an Hunger oder durch Erschießungen."]),
    (("Le génocide est organisé par l'État", "Der Völkermord wird vom Staat organisiert"),
     ["Derrière le front, des unités spéciales fusillent les Juifs par dizaines de milliers. En janvier 1942, la conférence de <strong>Wannsee</strong> coordonne la « solution finale » : les Juifs d'Europe sont déportés vers des centres de mise à mort en Pologne occupée. La <strong>Shoah</strong> mobilise administrations, chemins de fer et entreprises. Les Roms et les personnes handicapées sont eux aussi assassinés.",
      "Hinter der Front erschießen Sonderkommandos Juden zu Zehntausenden. Im Januar 1942 stimmt die <strong>Wannseekonferenz</strong> die „Endlösung“ ab: Die Juden Europas werden in Vernichtungslager im besetzten Polen deportiert. An der <strong>Shoah</strong> wirken Behörden, Reichsbahn und Firmen mit. Auch Sinti und Roma und Menschen mit Behinderungen werden ermordet."]),
    (("La résistance reste minoritaire et réprimée", "Der Widerstand bleibt eine verfolgte Minderheit"),
     ["Certains s'opposent au régime, au prix de leur vie : les étudiants de la <strong>Rose blanche</strong> distribuent des tracts à Munich, des communistes et des croyants agissent dans la clandestinité. Le 20 juillet 1944, des officiers tentent de tuer Hitler et échouent. La dictature ne tombe que par la défaite militaire : l'Allemagne <strong>capitule</strong> sans condition en mai 1945.",
      "Manche widersetzen sich und bezahlen mit dem Leben: Die Studenten der <strong>Weißen Rose</strong> verteilen in München Flugblätter, Kommunisten und Gläubige handeln im Untergrund. Am 20. Juli 1944 versuchen Offiziere, Hitler zu töten, und scheitern. Erst die militärische Niederlage beendet die Diktatur: Im Mai 1945 <strong>kapituliert</strong> Deutschland bedingungslos."]),
  ],
  side=[
    ('fig', IM + 'weimar-auschwitz.webp', ("La porte d'entrée du camp d'Auschwitz-Birkenau et la voie ferrée", "Die Einfahrt des Lagers Auschwitz-Birkenau mit den Gleisen"),
       ("Auschwitz-Birkenau après sa libération en janvier 1945, la porte et les voies.", "Auschwitz-Birkenau nach der Befreiung im Januar 1945, Tor und Gleise.")),
    ('lignes', ("Victimes du nazisme, estimations", "Opfer des NS-Regimes, Schätzungen"),
       [(("Juifs d'Europe", "Europäische Juden"), "≈ 6 millions", 100, '#b3282d'), (("Prisonniers soviétiques", "Sowjetische Gefangene"), "≈ 3 millions", 50, '#14213d'), (("Sinti et Roms", "Sinti und Roma"), "jusqu'à 500 000", 9, '#9db4de')],
       ("Estimations du musée de l'Holocauste de Washington", "Schätzungen des US Holocaust Memorial Museum")),
  ],
  ret=("La guerre voulue par Hitler devient le cadre d'un génocide, que seule la défaite militaire interrompt.",
       "Hitlers Krieg wird zum Rahmen eines Völkermords, den erst die militärische Niederlage beendet."),
),
dict(
  t=("Ce que Weimar apprend aujourd'hui", "Was Weimar heute lehrt"),
  subs=[
    (("La Loi fondamentale est écrite contre Weimar", "Das Grundgesetz ist gegen Weimar geschrieben"),
     ["En 1949, les auteurs de la constitution ouest-allemande corrigent les failles du passé. Le président perd ses grands pouvoirs, le chancelier ne tombe que si une autre majorité le remplace, la <strong>dignité humaine</strong> ouvre le texte, et les principes essentiels ne peuvent plus être supprimés par aucune majorité : c'est la <strong>clause d'éternité</strong>. La Cour constitutionnelle veille à l'application de ces principes.",
      "1949 korrigieren die Autoren des westdeutschen Grundgesetzes die Schwächen von früher. Der Präsident verliert seine große Macht, der Kanzler stürzt nur, wenn eine andere Mehrheit ihn ersetzt, die <strong>Menschenwürde</strong> steht am Anfang, und die Grundprinzipien kann keine Mehrheit mehr abschaffen: die <strong>Ewigkeitsklausel</strong>. Das Bundesverfassungsgericht wacht über diese Grundsätze."]),
    (("La démocratie peut se défendre contre ses ennemis", "Die Demokratie darf sich gegen Feinde wehren"),
     ["L'Allemagne parle de <strong>démocratie « militante »</strong> : les libertés ne doivent pas servir à les détruire. Un parti qui combat l'ordre démocratique peut être interdit par la Cour constitutionnelle, et un service de renseignement surveille les extrémistes. Cette logique revient au premier plan depuis la montée de l'<strong>AfD</strong>, avec un débat vif sur une éventuelle interdiction. Ses adversaires craignent toutefois qu'elle renforce le discours victimaire du parti.",
      "Deutschland spricht von der <strong>„wehrhaften“ Demokratie</strong>: Freiheit darf nicht dazu dienen, sie abzuschaffen. Eine Partei, die die demokratische Ordnung bekämpft, kann vom Verfassungsgericht verboten werden, und der Verfassungsschutz beobachtet Extremisten. Seit dem Aufstieg der <strong>AfD</strong> ist diese Idee wieder aktuell, über ein Verbot wird heftig gestritten. Kritiker warnen allerdings, ein Verbot könnte die Opfererzählung stärken."]),
    (("Comparer avec Weimar, sans confondre", "Weimar vergleichen, ohne gleichzusetzen"),
     ["Le mot « Weimar » revient à chaque crise politique. La comparaison rappelle qu'une démocratie peut mourir <strong>légalement</strong>. Mais l'Allemagne d'aujourd'hui n'est ni ruinée par une guerre ni privée de démocrates : ses institutions sont solides et son histoire connue. Dans une copie, mieux vaut montrer les <strong>ressemblances et les différences</strong> que d'annoncer un retour de 1933. La vigilance reste néanmoins de mise, car les institutions vivent par ceux qui les défendent. Les historiens, eux, restent prudents face à ces parallèles.",
      "Bei jeder politischen Krise fällt das Wort „Weimar“. Der Vergleich erinnert daran, dass eine Demokratie <strong>auf legalem Weg</strong> sterben kann. Doch das heutige Deutschland ist weder vom Krieg ruiniert noch ohne Demokraten: Die Institutionen sind stabil, die Geschichte ist bekannt. In einer Arbeit zeigt man besser <strong>Ähnlichkeiten und Unterschiede</strong> als eine Wiederkehr von 1933. Wachsam muss man trotzdem bleiben: Institutionen leben von denen, die sie verteidigen. Historiker mahnen bei solchen Parallelen zur Vorsicht."]),
  ],
  side=[
    ('fig', IM + 'weimar-grundgesetz.webp', ("Un exemplaire imprimé de la Loi fondamentale de 1949", "Ein gedrucktes Exemplar des Grundgesetzes von 1949"),
       ("La Loi fondamentale de 1949, exemplaire remis aux membres de l'assemblée qui l'a rédigée.", "Das Grundgesetz von 1949, wie es die Mitglieder des Parlamentarischen Rates erhielten.")),
    ('texte', ("Partis interdits en Allemagne de l'Ouest", "In der Bundesrepublik verbotene Parteien"),
       [("Le parti néonazi SRP en 1952.", "Die neonazistische SRP, 1952."), ("Le parti communiste KPD en 1956.", "Die Kommunistische Partei KPD, 1956.")],
       ("Cour constitutionnelle fédérale", "Bundesverfassungsgericht")),
    ('lignes', ("Décembre 2026 : le Bundesrat et l'AfD", "Dezember 2026: der Bundesrat und die AfD"),
       [(("Länder pour un groupe de travail sur une interdiction", "Länder für eine Arbeitsgruppe zum Verbot"), "12", 75, '#1f4e96'), (("Contre ou abstention", "Dagegen oder enthalten"), "4", 25, '#9db4de')],
       ("Résolution du 18 décembre, qui n'est qu'un appel au gouvernement", "Beschluss vom 18. Dezember, nur ein Appell an die Regierung")),
  ],
  ret=("L'Allemagne tire de Weimar une règle : une démocratie doit être capable de se protéger elle-même.",
       "Deutschland zieht aus Weimar eine Regel: Eine Demokratie muss sich selbst schützen können."),
),
]

MOTS = [('die Weimarer Republik', 'la République de Weimar'), ('die Machtergreifung', 'la prise du pouvoir'), ('die Notverordnung', "le décret d'urgence"),
        ('das Ermächtigungsgesetz', 'la loi des pleins pouvoirs'), ('die Gleichschaltung', 'la mise au pas'), ('die Judenverfolgung', 'la persécution des Juifs'),
        ('der Völkermord', 'le génocide'), ('der Widerstand', 'la résistance'), ('das Grundgesetz', 'la Loi fondamentale'), ('die wehrhafte Demokratie', 'la démocratie militante')]

ARTICLE = dict(href='../../../../actualites/de/articles/allemagne-bundesrat-afd-groupe-travail-interdiction-2026.html',
  img='../../../../actualites/de/images/allemagne-bundesrat-afd-groupe-travail-interdiction-2026.webp',
  alt=("Image de l'article sur le vote du Bundesrat à propos de l'AfD", "Bild zum Artikel über den Bundesratsbeschluss zur AfD"),
  meta=("Allemagne · Décembre 2026", "Deutschland · Dezember 2026"),
  titre=("Faut-il interdire l'AfD ?", "Soll die AfD verboten werden?"),
  resume=("Le Bundesrat demande un <strong>groupe de travail</strong> sur une éventuelle interdiction : la démocratie militante à l'épreuve.",
          "Der Bundesrat verlangt eine <strong>Arbeitsgruppe</strong> zu einem möglichen Verbot: die wehrhafte Demokratie auf dem Prüfstand."))

SOURCES = [
  (("En ligne", "Online"), 'DHM', '#fbe9ea', '#a3232a',
   ("La République de Weimar, dossier du Musée historique allemand (en allemand).", "Die Weimarer Republik, Dossier des Deutschen Historischen Museums."),
   'https://www.dhm.de/lemo/kapitel/weimarer-republik', ("LeMO : ouvrir la source", "LeMO: Quelle öffnen")),
  (("En ligne", "Online"), 'DHM', '#e3eefb', '#1d4fa0',
   ("Le régime nazi, dossier du même musée (en allemand).", "Das NS-Regime, Dossier desselben Museums."),
   'https://www.dhm.de/lemo/kapitel/ns-regime', ("LeMO : ouvrir la source", "LeMO: Quelle öffnen")),
  (("En ligne", "Online"), 'USHMM', '#dff1ee', '#0b6158',
   ("Introduction à la Shoah, musée de l'Holocauste de Washington.", "Einführung in den Holocaust, US Holocaust Memorial Museum (auf Französisch)."),
   'https://encyclopedia.ushmm.org/content/fr/article/introduction-to-the-holocaust', ("USHMM : ouvrir la source", "USHMM: Quelle öffnen")),
]
