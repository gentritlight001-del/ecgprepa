/* Mon sujet : trouve ce qui peut servir pour un sujet de dissertation, sans IA. */
(function (g) {
  'use strict';
  var VIDE = ' suis ai as avons avez sommes etes soit serait devrait doit pourrait veut vouloir vivre aller faites reellement toutefois souvent parfois recul le la les l de des du d un une et en au aux a ont ou que qu qui quoi dont dans par pour sur sous avec sans ce ces cet cette c se s sa son ses est sont etre etait ne n pas plus moins il elle ils elles on nous vous je j tu leur leurs notre nos votre mais donc ni car y si tout tous toute toutes autre autres meme memes encore toujours jamais peut peuvent pouvons doit doivent faut falloir fait font faire rend rendre avoir va comment pourquoi quel quelle quels quelles quand entre comme ainsi aussi tres trop bien peu vers chez cela ca etre peuton fautil rendelle estil estelle sontils jusqu depuis contre au dela seul seule vraiment necessairement seulement necessaire possible sens chose choses question role place enjeu enjeux face apres avant aujourd hui aujourdhui siecle monde ans 1 2 sujet dissertation montrer discuter commenter analyser etudier expliquer decrire suffit suffire permet permettre devenir devient selon type types forme formes part cas ';
  // Familles de mots : un mot du sujet en appelle d'autres. Début de mot, sans accent. Première ligne d'une famille = le mot qui compte.
  var FAM = ['technique techno machine outil robot numerique progres prometh artifici', 'travail ouvrier labeur emploi salari metier alienation chomage usine', 'liberte libre liber autonomie volonte contrainte determinis esclav servitude emancip', 'justice juste injust droit equite loi tribunal juge', 'inegalit egalit pauvr riche classe privileg discrimin', 'etat souverain gouvern politique pouvoir institution contrat', 'guerre conflit arme militaire combat paix bataille violence soldat', 'violence cruaut barbar brutal crime terreur massacre genocide', 'nature naturel sauvage environnement ecolog animal', 'climat ecolog environnement carbone rechauffement transition energie', 'culture civilisation education coutume societe tradition', 'humain humanite homme inhumain deshumanis personne', 'inhumain barbar deshumanis cruaut monstr camp genocide', 'animal bete vivant espece', 'bonheur heureux plaisir joie desir satisf', 'desir passion manque amour envie plaisir', 'verite vrai mensonge illusion erreur opinion doute mentir', 'mentir mensonge verite sincer propagande', 'raison rationnel raisonnable logique', 'morale moral bien mal devoir vertu ethique', 'devoir obligation responsab morale imperatif', 'responsab devoir coupable faute', 'art artiste oeuvre beau beaute esthetique creation peinture', 'beau beaute esthetique gout art', 'religion croyance foi dieu sacre laic croire', 'science savoir connaissance scientif theorie experience', 'histoire memoire passe commemor', 'memoire souvenir oubli passe commemor temoign', 'oubli memoire pardon passe', 'temps duree avenir passe instant memoire', 'mort mortel finitude suicide deuil', 'conscience inconscient moi identite sujet penser', 'identite moi soi personne nation appartenance', 'inconscient freud reve refoul psych', 'langage langue parole mot communiquer', 'parole langage dire silence', 'dire parole langage censure verite mensonge silence', 'maitrise domination controle puissance', 'aimer amour amitie passion', 'amour amitie passion couple', 'amitie amour autrui', 'metier travail', 'gagner argent travail salaire', 'penser raison conscience esprit', 'juger justice tolerance raison', 'progres technique science croissance histoire', 'survivre survie mort', 'rire comique moquer', 'nation patrie identite nationalis', 'patrie nation', 'regard visage image', 'image regard photographie art', 'photographie image temoign', 'temoigner temoign memoire', 'temoin temoign memoire', 'esclavage servitude racisme colonis', 'faim aliment pauvrete', 'alimentation faim agriculture agricole', 'agriculture agricole paysan alimentation', 'espace spatial satellite territoire', 'sport jeux corps', 'laicite religion tolerance', 'punir justice prison peine', 'pardon justice memoire faute', 'pardonner pardon justice memoire', 'transmettre education memoire tradition', 'croire religion foi croyance', 'malheur souffrance douleur', 'heureux bonheur plaisir joie', 'risque peur incertitude danger', 'securite peur surveillance police', 'extreme populis nationalis', 'sanction embargo commerce', 'nucleaire atomique bombe uranium', 'atome nucleaire bombe', 'autrui visage rencontre altruis solitude', 'solitude seul isole autrui', 'corps ame chair souffrance douleur', 'souffrance douleur malheur victime compassion', 'peur angoisse crainte menace terreur', 'propriete possession bien terre', 'argent monnaie richesse capital marche', 'revolution revolte insurrection resistance soulevement', 'revolte resistance desobei revolution insoumission', 'obeir obeissance soumission servitude autorite desobei', 'autorite pouvoir obei maitre', 'pouvoir domination puissance autorite souverain', 'hyperpuissance puissance hegemon superpuissance etats-unis domination', 'superpuissance puissance hegemon etats-unis', 'hegemonie puissance domination superpuissance', 'oublier oubli memoire pardon passe', 'puissance hegemon influence superpuissance domination', 'democratie vote election peuple representation citoyen populis', 'populis extreme democratie peuple election', 'frontiere mur territoire limite migration', 'migration immigration migrant refugi exil asile frontiere', 'exil migrant refugi deracin', 'mondialisation echange commerce global libre-echange douane', 'commerce echange douane tarif exportation', 'ressource petrole gaz eau minerai energie matiere', 'petrole gaz energie ressource hydrocarbure', 'eau fleuve mer barrage secheresse', 'mer maritime ocean detroit canal naval', 'maritime mer ocean detroit canal naval', 'ville urbain metropole banlieue', 'developpement pauvrete croissance aide emerg', 'croissance economi developpement productivite pib', 'crise inflation dette recession', 'inflation prix monetaire banque', 'dette deficit emprunt budget', 'afrique africain sahel', 'chine chinois pekin taiwan xi', 'amerique americain etats-unis washington', 'europe europeen union bruxelles', 'russie russe moscou poutine ukraine', 'moyen-orient israel iran gaza arabe palestin', 'nationalis nation patrie identite', 'terroris attentat djihad islamis', 'drogue narco cartel trafic', 'colonis colonial empire decolonis imperial', 'empire imperial colonis', 'femme feminis genre sexe patriarc', 'genre femme feminis', 'racis race segregation discrimin noir', 'enfant education enfance jeunesse', 'education ecole eduquer apprendre enfant', 'intelligence ia artifici robot algorithme', 'media presse information journal reseau', 'information media desinformation propagande presse', 'surveillance controle panoptique donnees vie', 'utopie dystopie ideal totalitar', 'totalitar dictature nazi stalin regime', 'dictature regime totalitar autoritar', 'imagination fiction imaginaire reve', 'voyage ailleurs decouverte exil', 'heros heroisme courage gloire', 'monstre monstru inhumain creature', 'folie fou raison deraison', 'sante medecine maladie soin epidemie', 'consommation consommer besoin marchandise', 'secret mystere cache', 'tolerance fanatisme respect diversite', 'universel relativisme diversite commun', 'ordre desordre chaos paix', 'cooperation multilater onu alliance traite', 'multilater onu cooperation organisation'].map(function (l) { return l.split(' '); });
  function memeTete(m, r, t) { return r === rac(t) || t.length > 4 && m.indexOf(t) === 0 && m.length - t.length < 6; }
  var FAIBLE = ' utile utilite inutile facile difficile nouveau nouvelle nouveaux nouvelles jeu terrain marque atout malediction malheur vie seul seuls grand grande grands mal manque menace menacer ordre fin defi defis avantage frein moteur condition acteur acteurs espace mouvement forme ';
  // Expressions repérées avant de couper en mots.
  var LIEUX = /^(afri|chin|etats-unis|amerique|moyen-orient|europ|russ|ukrain|israel|iran|arab|ind[ei]|japon|taiwan|sahel|franc|allemagn|mexi|bresil|turqu)/;
  var EXPR = [[/\banimaux\b/g, 'animal'], [/intelligences? artificielles?/g, 'intelligence ia'], [/\bia\b/g, 'intelligence ia'], [/etats[- ]unis/g, 'etats-unis'], [/(proche|moyen)( et (du )?moyen)?[- ]orient/g, 'moyen-orient'], [/amerique latine/g, 'amerique-latine'], [/reseaux sociaux/g, 'reseau media'], [/changement climatique|rechauffement climatique/g, 'climat'], [/libre[- ]echange/g, 'libre-echange commerce'], [/autrui|les autres|l'autre\b/g, 'autrui'], [/etat[- ]nation/g, 'etat nation'], [/droits? de l'homme|droits? humains?/g, 'droit humain']];
  function net(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/œ/g, 'oe').replace(/[’`]/g, "'"); }
  function rac(m) {   // racine : on enlève le pluriel et les terminaisons courantes
    m = m.replace(/[sx]$/, ''); if (/^(orientation|orienter|orientent|oriente|orientee|orientera|nature?lisation|capitale|generale?)$/.test(m)) return m + '_'; if (m.length > 6) m = m.replace(/(issement|ement|ation|ition|ement|isation|ique|iste|isme|elle|euse|eux|aux|ales?|ee|er|ir|ite|if|ive|ant|ent)$/, ''); else if (m.length > 4) m = m.replace(/(er|ir|ee|e)$/, ''); return m.length > 3 ? m.replace(/e$/, '') : m;
  }
  function mots(s) { s = net(s); EXPR.forEach(function (x) { s = s.replace(x[0], ' ' + x[1] + ' '); }); return (s.match(/[a-z0-9]+(?:-[a-z0-9]+)*/g) || []); }
  // « rend-elle » : le verbe, sans le pronom. « Amérique latine » et « États-Unis » restent d'un bloc.
  function jetons(s) { var r = []; mots(s).forEach(function (m) { if (/^(etats-unis|amerique-latine|libre-echange|moyen-orient)$/.test(m)) r.push(m); else m.split('-').forEach(function (x) { if (x) r.push(x); }); }); return r; }

  function Moteur(D) {
    var N = D.length, df = {};
    var F = D.map(function (d) {
      var c = { no: 7, no2: 4.5, t: 7, a: 4, n: 6.5, suj: 6, arg: 3, acc: 1.6, id: 2.2, x: 1, m: 3 }, o = {}, vu = {};
      function mettre(s, p) { jetons(s).forEach(function (m) { if (m.length < 2 || VIDE.indexOf(' ' + m + ' ') !== -1) return; var r = rac(m); (o[r] = o[r] || {})[p] = 1; vu[r] = 1; }); }
      if (d.no) { var N3 = d.no.split(' '); mettre(N3.slice(0, 3).join(' '), 'no'); mettre(N3.slice(3).join(' '), 'no2'); }
      var titre = d.k === 'these' || d.k === 'auteur' ? 'x' : d.no ? 'id' : d.k === 'actu' ? 'id' : 't';
      mettre(d.t, titre); mettre(d.a, 'a'); mettre(d.n, 'n'); mettre((d.suj || []).join(' '), d.no ? 'id' : 'suj'); mettre(d.arg, d.k === 'actu' ? 'id' : d.no ? 'x' : 'arg'); if (d.k !== 'actu' && !d.no) mettre(d.acc, 'acc'); mettre(d.x, 'x'); mettre(d.d, 'x'); mettre(d.c, 'm'); if (d.k === 'actu') mettre(d.m + ' ' + d.s, 'm');
      mettre((d.idees || d.pts || []).map(function (y) { return y.join(' '); }).join(' '), d.no ? 'x' : 'id'); mettre((d.mot || []).join(' '), 'id'); mettre((d.aut || []).join(' '), 'x');
      Object.keys(vu).forEach(function (r) { df[r] = (df[r] || 0) + 1; });
      var w = {}; Object.keys(o).forEach(function (r) { var s = 0, best = 0; Object.keys(o[r]).forEach(function (p) { s += c[p]; best = Math.max(best, c[p]); }); w[r] = best + .35 * (s - best); }); return w;
    });
    var voc = Object.keys(df);
    function idf(r) { return Math.log(1 + N / (1 + (df[r] || 0))); }
    /* Le sujet devient une liste de notions : { mot, formes: { racine: poids } } */
    function comprendre(q) {
      var vu = {}, L = [];
      jetons(q).forEach(function (m) {
        if (m.length < 2 || VIDE.indexOf(' ' + m + ' ') !== -1) return;
        var r = rac(m); if (vu[r]) return; vu[r] = 1;
        var f = {}, connu = !!df[r];
        f[r] = 1;
        voc.forEach(function (v) { if (v !== r && r.length > 4 && v.length > 4 && (v.indexOf(r) === 0 && v.length - r.length < 5 || r.indexOf(v) === 0 && r.length - v.length < 3)) { f[v] = .8; connu = true; } });
        FAM.forEach(function (l) { var t = l[0]; if (!memeTete(m, r, t)) return; connu = true; l.slice(1).forEach(function (x, i) { voc.forEach(function (v) { var y = rac(x); if ((v === y || x.length > 4 && v.indexOf(x) === 0 && v.length - x.length < 6) && !(f[v] > .5 - i * .03)) f[v] = .5 - i * .03; }); }); });
        var tete = FAM.some(function (l) { return memeTete(m, r, l[0]); });
        L.push({ mot: m, r: r, f: f, connu: connu, p: LIEUX.test(m) ? 1.6 : tete ? 1 : FAIBLE.indexOf(' ' + m + ' ') !== -1 ? .15 : .5, tete: tete });
      });
      return L;
    }
    function chercher(q) {
      var L = comprendre(q).filter(function (n) { return n.connu; });
      var poids = L.map(function (n) { return n.p * (n.tete ? Math.max(3.2, Math.min(5, idf(n.r))) : Math.min(5, idf(n.r))); });
      var tot = poids.reduce(function (a, b) { return a + b; }, 0) || 1;
      var R = D.map(function (d, i) {
        var s = 0, cov = 0, w = F[i], par = [];
        L.forEach(function (n, k) {
          var b = 0, extra = 0; for (var r in n.f) if (w[r]) { var v = w[r] * n.f[r]; if (v > b) { extra += b; b = v; } else extra += v; }
          b += Math.min(2, extra * .12); par.push(b);
          s += b * poids[k]; cov += poids[k] * Math.min(1, b / 4);
        });
        cov /= tot; var fort = L.some(function (n, k) { return n.tete && !LIEUX.test(n.mot) && par[k] >= 6; }), hors = L.some(function (n, k) { return LIEUX.test(n.mot) && par[k] < 2; }) && /actu|hgg|chap|dossier/.test(d.k) ? fort ? 1.25 : .6 : 1;
        return { d: d, s: s / tot * (.35 + .65 * cov) * hors, par: par };
      }).filter(function (x) { return x.s > .35; }).sort(function (a, b) { return b.s - a.s || (b.d.o || 0) - (a.d.o || 0); });
      return { notions: L, tous: comprendre(q), r: R };
    }
    /* Les résultats rangés pour la page. mode : 'auto', 'cg' (philosophie et culture générale) ou 'hgg'. */
    function trier(q, mode) {
      var X = chercher(q), R = X.r, g = {}, o = {};
      R.forEach(function (x) { (g[x.d.k] = g[x.d.k] || []).push(x); });
      function top(k) { return g[k] ? g[k][0].s : 0; }
      var geo = mode === 'hgg' || mode !== 'cg' && Math.max(top('hgg'), top('chap')) * .8 > Math.max(top('notion'), top('these'), top('auteur'), top('oeuvre') * .8), max = R.length ? R[0].s : 0;
      function prendre(k, n, part, seuil) { var l = g[k] || [], t = Math.max(seuil, max * part); return l.filter(function (x) { return x.s >= t; }).slice(0, n).map(function (x) { return x.d; }); }
      // Auteurs : la fiche de L'Humanité et les thèses des cours de philosophie, une seule fois par auteur
      var vus = {}, aut = [], ta = (g.these || []).concat(g.auteur || []).sort(function (a, b) { return b.s - a.s; });
      ta.forEach(function (x) { var n = net(x.d.t).split(' ').pop(); if (vus[n] || aut.length >= 6 || x.s < Math.max(1, (ta[0].s) * .42)) return; vus[n] = 1; aut.push(x.d); });
      o.cours = (geo ? prendre('chap', 2, .2, .8) : prendre('notion', 2, .22, 1)); if (!o.cours.length) o.cours = (geo ? prendre('notion', 1, .3, 1) : prendre('chap', 1, .7, 2.4));
      var im = {}; o.hgg = mode === 'cg' ? [] : prendre('hgg', 14, geo ? .3 : .62, 1).filter(function (d) { return im[d.i] ? 0 : im[d.i] = 1; }).slice(0, geo ? 6 : 2);
      o.auteurs = mode === 'hgg' || geo && Math.max(top('these'), top('auteur')) < max * .4 ? [] : aut;
      o.oeuvres = mode === 'hgg' ? [] : prendre('oeuvre', geo ? 3 : 5, .38, 1);
      o.actu = prendre('actu', 3, .42, 1.7); o.dossiers = prendre('dossier', 2, .38, 1.2);
      // Accroches : prêtes, de sources différentes
      var acc = [], src = geo ? [o.actu, o.dossiers, o.oeuvres] : [o.oeuvres, o.auteurs.filter(function (d) { return d.acc; }), o.actu, o.dossiers];
      for (var i = 0; i < 3 && acc.length < 3; i++) src.forEach(function (l) { if (l[i] && l[i].acc && acc.length < 3) acc.push(l[i]); });
      o.accroches = acc; o.geo = geo; o.notions = X.tous; return o;
    }
    return { chercher: chercher, trier: trier };
  }
  g.MonSujet = Moteur;
})(typeof window !== 'undefined' ? window : globalThis);
