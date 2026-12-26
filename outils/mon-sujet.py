"""Mon sujet (mon-sujet.html) : écrit sujet/donnees.json à partir des contenus du site.

Lit les modes focus de philo (2e année), les fiches à imprimer de L'Humanité (outils/fiche-oeuvre), les modes focus
d'HGG (outils/focus-hgg), « Dans une copie » des articles et des dossiers de culture générale. À lancer après
outils/recherche.py (il y lit titres et images). Ne jamais modifier sujet/donnees.json à la main.
"""
import json,glob,re,html,os,runpy,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';os.chdir(R)
from html.parser import HTMLParser
def tx(s):
    t=' '.join(html.unescape(re.sub(r'<[^>]+>','',re.sub(r'<(br|/p|/li|/h\d)[^>]*>',' ',s))).replace('\xa0',' ').split());return re.sub(r' ([.,])',r'\1',t)
def un(p,s,g=1):
    m=re.search(p,s,re.S);return tx(m.group(g)) if m else ''
D=[]
idx={p[0]:p for p in json.load(open('recherche-index.json'))['pages']}
def ex(p):
    if not os.path.exists(R+p): print('IMAGE ?',p); return ''
    return p
# philosophie : notions, définitions, thèses
fa={}
for f in glob.glob('outils/fiche-oeuvre/*.json'):
    d=json.load(open(f))
    if d['rubrique']=='auteur': fa[d['titre'].split()[-1].lower()]=os.path.basename(f)[:-5]
for f in sorted(glob.glob('deuxieme_annee/philosophie/notion-*.html')):
    s=open(f).read();i=s.index('id="focus"');k=s.index('</section>',i);z=s[i:k]
    n=un(r'class="fb-def"><div><h3>(.*?)</h3>',z);base='deuxieme_annee/philosophie/'
    num=re.search(r'notion-(\d+)',f).group(1)
    v=[g for g in glob.glob(base+'vignettes/*') if re.search(r'\D%s\.webp$'%num,g)]
    mots=[[tx(a),tx(b)] for a,b in re.findall(r'<div><h3>(.*?)</h3><p>(.*?)</p></div>',z[z.index('fb-mots'):z.index('fb-aut')],re.S)]
    D.append(dict(k='notion',t=n,m='Philosophie',u=f,i=v[0] if v else '',d=un(r'class="fb-def">.*?</div><p>(.*?)</p>',z),mots=mots))
    for a in re.findall(r'<article>(.*?)</article>',z,re.S):
        im=re.search(r'src="([^"]+)"',a);nom=un(r'<h3>(.*?)</h3>',a)
        cle=nom.split()[-1].lower()
        D.append(dict(k='these',t=nom,s=un(r'<small>(.*?)</small>',a),a=un(r'<h4>(.*?)</h4>',a),x=un(r'</h4><p>(.*?)</p>',a),i=ex(base+im.group(1)) if im else '',n=n,u=f+'#focus',f=('humanite/cours-humanite/Fiches auteurs/%s.html'%fa[cle]) if cle in fa else ''))
# œuvres et auteurs de L'Humanité
ru={'art':'Art','cinema':'Film','litterature':'Livre','musique':'Musique'}
for f in sorted(glob.glob('outils/fiche-oeuvre/*.json')):
    d=json.load(open(f));b=os.path.basename(f)[:-5];g={k:tx(v) if isinstance(v,str) else v for k,v in d.items()}
    ides=[[tx(a),tx(c)] for a,c in d['idees']]
    if d['rubrique']=='auteur': u='humanite/cours-humanite/Fiches auteurs/%s.html'%b;k='auteur'
    else: u='humanite/%s/%s.html'%(d['rubrique'],b);k='oeuvre'
    if not os.path.exists(u):
        c=[p for p in idx if p.startswith('humanite/'+d['rubrique']) and b.split('-')[0] in p]; print('PAGE ?',u,c)
        continue
    im=idx.get(u,['']*7)[6]
    D.append(dict(k=k,t=g['titre'],s=(g['auteur'] if k=='oeuvre' else '')+', '+g['date'] if k=='oeuvre' else g['date'],g=ru.get(d['rubrique'],'Auteur'),a=g['these'],acc=g['commencer'],arg=g['argumenter'],idees=ides,x=g['bref']+' '+g['contexte'],i=im,u=u))
# HGG
def net(s): return re.sub(r'[{}]|\[\[|\]\]','',s)
for f in sorted(glob.glob('outils/focus-hgg/hgg*.py')):
    m=runpy.run_path(f);
    if 'SP' not in m: continue
    p=m['PAGE'];titre=idx[p][1] if p in idx else p; an='1re' if 'premiere' in p else '2e'; no=re.search(r'chapitre-(\d+)-hgg',p).group(1)
    parts=[]
    for sp in m['SP']:
        parts.append(sp['titre'])
        im=os.path.normpath(os.path.dirname(p)+'/'+sp['photo'][0])
        D.append(dict(k='hgg',t=net(sp['titre']),s='HGG %s année, chapitre %s'%(an,no),c=titre,a=net(sp['idee']),pts=[[net(a),net(b)] for a,b in sp['points']],mot=[net(x) for x in sp.get('mot',[])],aut=[net(x) for x in sp['auteur'][1:]] if sp.get('auteur') else [],i=ex(im),u=p))
    D.append(dict(k='chap',t=titre,s='HGG %s année, chapitre %s'%(an,no),m='HGG',d=m['Q'],x=' '.join(parts),i=idx.get(p,['']*7)[6],u=p))
# articles et dossiers avec « Dans une copie »
MO=['','janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']
cartes={}
for ed in('monde','fr','en','es','de'):
    s=open(f'actualites/{ed}/tous-{ed}.html').read()
    for b in re.findall(r"\{[^{}]*?externalUrl:[^{}]*?\}",s,re.S):
        g=lambda k:(re.search(k+r":\s*(?:'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\"|(\d+))",b) or [None]*4)
        v=lambda k:next((x for x in (g(k)[1],g(k)[2],g(k)[3]) if x),'')
        cartes[f'actualites/{ed}/'+v('externalUrl')]=(v('cardTitle').replace("\\'","'"),v('pays'),int(v('year') or 0),int(v('month') or 0),f'actualites/{ed}/'+v('image'),v('theme'))
for u in sorted(cartes):
    if not os.path.exists(u): continue
    s=open(u).read()
    if 'class="a-copie"' not in s: continue
    i=s.index('class="a-copie"');z=s[i:i+6000];z=z[:z.index('</section>')]
    c=[re.sub(r'\\u([0-9a-f]{4})',lambda m:chr(int(m.group(1),16)),x).replace('\xa0',' ') if isinstance(x,str) else x for x in cartes[u]]
    D.append(dict(k='actu',t=c[0],s=f'{c[1]}, {MO[c[3]]} {c[2]}',o=c[2]*12+c[3],m=c[5],acc=un(r'Accroche</h3>\s*<p>(.*?)</p>',z),arg=un(r'Idée-force</h3>\s*<p>(.*?)</p>',z),suj=[tx(x) for x in re.findall(r'<li>(.*?)</li>',z[z.index('Sujets'):],re.S)][:3],piege=un(r'Piège à éviter</h3>\s*<p>(.*?)</p>',z),i=c[4],u=u))
for f in sorted(glob.glob('Culture-Generale/*.html')):
    s=open(f).read()
    m=re.search(r'class="b cop[ "].*?</section>',s,re.S)
    if not m: print('sans copie',f);continue
    z=m.group(0)
    D.append(dict(k='dossier',t=idx.get(f,['',''])[1],s='Dossier de culture générale',acc=un(r'class="accroche">(.*?)</p>',z),arg=un(r'class="idee">(.*?)</p>',z),suj=[re.sub(r'\s*$','',tx(re.sub(r'<em>.*?</em>','',x))) for x in re.findall(r'<li>(.*?)</li>',z,re.S)][:3],i=idx.get(f,['']*7)[6],u=f))
# Notions données à la main à chaque œuvre, auteur et dossier (la plus importante d'abord)
cles=json.load(open('outils/mon-sujet-notions.json'));manque=[]
for d in D:
    if d['k'] in('oeuvre','auteur','dossier'):
        d['no']=cles.get(d['u'],'')
        if not d['no']: manque.append(d['u'])
import collections
os.makedirs('sujet',exist_ok=True)
json.dump(D,open('sujet/donnees.json','w'),ensure_ascii=False,separators=(',',':'))
c=collections.Counter(d['k'] for d in D)
print('sujet/donnees.json :',len(D),'éléments,',os.path.getsize('sujet/donnees.json')//1024,'Ko,',dict(c))
sans=[d['u'] for d in D if not d.get('i')]
if sans: print('⚠️ sans image :',*sans,sep='\n  ')
if manque: print('⚠️ à ajouter dans outils/mon-sujet-notions.json (5 à 8 notions, la plus importante d’abord) :',*manque,sep='\n  ');sys.exit(1)
