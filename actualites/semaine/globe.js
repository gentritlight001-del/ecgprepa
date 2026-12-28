/* « La semaine autour du monde » : bannière de actualites.html. Tous les articles des sept derniers jours, un arrêt par pays : semaine.json, et les
   contours dans pays.json, tous deux écrits par outils/semaine-globe.py. Images de la Terre : NASA ; contours : Natural Earth. */
(async () => {
const $=i=>document.getElementById(i),RACINE='semaine/',CHEZ=$('semaine');if(!CHEZ)return;
let S,PAYS;try{[S,PAYS]=await Promise.all(['semaine.json','pays.json'].map(f=>fetch(RACINE+f,{cache:'no-cache'}).then(r=>{if(!r.ok)throw r.status;return r.json()})))}catch(e){return}
/* Plus de trois semaines sans mise à jour : la bannière reste cachée plutôt que de montrer une vieille semaine. */
if(!S.length||Date.now()-Math.max(...S.map(s=>+new Date(s.date)))>21*864e5)return;
const nb=x=>x.replace(/ (?=[%:;?!»]|Md)/g,'\u00a0').replace(/« /g,'«\u00a0').replace(/(\d) (?=[a-zéû]{3})/g,'$1\u00a0'),esc=x=>String(x).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
S=S.map(s=>({ll:s.point,pays:s.pays,v:s.lieu,img:esc(s.image),o:esc(s.cadrage||'50% 50%'),u:esc(s.article),c:esc(s.credit),k:esc(s.etiquette),fixe:s.grave,d:nb(new Date(s.date+'T12:00').toLocaleDateString('fr-FR',{day:'numeric',month:'long'})),h:nb(esc(s.court)),t:nb(esc(s.titre)),n:nb(esc(s.chiffre)),nl:nb(esc(s.legende)),r:nb(esc(s.retenir))}));
/* Un arrêt par pays, d'ouest en est ; ses articles, du plus récent au plus ancien. */
const NB=S.length,G={};for(const a of S)(G[a.k]=G[a.k]||[]).push(a);
S=Object.values(G).map(l=>({k:l[0].k,v:l[0].v,ll:l[0].ll,img:l[0].img,o:l[0].o,arts:l})).sort((a,b)=>a.ll[0]-b.ll[0]);
$('sg-nb').textContent=`${NB} article${NB>1?'s':''}, ${S.length} pays.`;
const CALME=matchMedia('(prefers-reduced-motion:reduce)').matches;
const E=CHEZ,C=$('sg-terre'),T=$('sg-traces'),x=T.getContext('2d'),P=$('sg-pins'),K=$('sg-carte'),F=$('sg-fin'),M=$('sg-cmd'),B=$('sg-film');
const ARRET=7000,rad=Math.PI/180;
let W=1,H=1,dpr=1,q0=1,mode='accueil',n=-1,m=0,dv=1,ec=0,pa=false,pose=false,t0=performance.now(),cam={lon:-20,lat:28,R:200,cx:0,cy:0},vol=null,tire=null,vu=true,lent=0,nu=1,al=0;
/* ---- La Terre : une sphère calculée pixel par pixel (jour, nuit, nuages, reflet du soleil sur la mer) ---- */
const gl=C.getContext('webgl',{antialias:false,alpha:false});if(!gl)return;CHEZ.hidden=false;let U={},prets=0,fine=false,texture;
if(gl){const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.error(gl.getShaderInfoLog(o));return o},p=gl.createProgram();
gl.attachShader(p,sh(gl.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));
gl.attachShader(p,sh(gl.FRAGMENT_SHADER,`precision highp float;uniform vec2 c;uniform float R,lon,lat,vis,h,tps,nua,pas;uniform sampler2D jour,nuit,nuages;
float al(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec2 uv(vec3 w){return vec2(fract((lon+atan(w.x,w.z))/6.2831853+.5),.5-asin(clamp(w.y,-1.,1.))/3.14159265);}
void main(){vec2 f=vec2(gl_FragCoord.x,h-gl_FragCoord.y),q=(f-c)/R;q.y=-q.y;float d=length(q);vec3 L=normalize(vec3(-.58,.42,.7)),col=vec3(0.);
vec2 g=floor(f/pas);float e=al(g);if(e>.9972){vec2 z=fract(f/pas)-.5;col=mix(vec3(.6,.75,1.),vec3(1.,.9,.75),al(g+3.))*(.25+.75*al(g+7.))*smoothstep(.5,.1,length(z));}
if(d<1.){vec3 v=vec3(q,sqrt(1.-d*d));float cy=cos(lat),sy=sin(lat);vec3 w=vec3(v.x,v.y*cy+v.z*sy,-v.y*sy+v.z*cy);vec2 u=uv(w);
vec3 b=texture2D(jour,u).rgb,j=pow(b,vec3(.82))*1.25,k=texture2D(nuit,u).rgb;k=k*k*2.6+k*.5;float s=dot(v,L),m=smoothstep(-.14,.3,s);
float mer=smoothstep(.015,.09,b.b-b.r)*smoothstep(.5,.2,b.g);j=mix(j,j*vec3(.8,1.05,1.25)+vec3(.0,.02,.05),mer);
vec3 r=reflect(-L,v);float ec=pow(max(r.z,0.),22.)*mer;
vec2 un=vec2(fract(u.x-tps),u.y);float nn=texture2D(nuages,un).r*nua,om=texture2D(nuages,vec2(fract(un.x+.004),un.y-.003)).r*nua;
j*=1.-om*.45;j+=vec3(1.,.86,.6)*ec*.5;j=mix(j,vec3(1.02),nn*.92);k*=1.-nn*.8;
col=mix(k,j*(.28+.92*max(s,0.)),m);col+=vec3(1.,.42,.14)*.06*smoothstep(.0,.1,m)*smoothstep(.55,.1,m);
float bord=pow(1.-v.z,2.8);col+=vec3(.28,.58,1.)*bord*(.2+1.*m);col=mix(vec3(.03,.08,.17)*(.4+max(s,0.))+vec3(.2,.45,1.)*bord*.6,col,vis);col=mix(col,vec3(.12,.3,.6)*(.3+m),smoothstep(1.-1.6/R,1.,d));}
else{float a=exp(-(d-1.)*15.)*.8+exp(-(d-1.)*4.)*.1;float s=dot(vec3(q/d,0.),L);col+=vec3(.2,.5,1.)*a*(.22+.9*max(s+.35,0.));}
gl_FragColor=vec4(col,1.);}`));
gl.bindAttribLocation(p,0,'a');gl.linkProgram(p);gl.useProgram(p);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
for(const u of['c','R','lon','lat','vis','h','tps','nua','pas','jour','nuit','nuages'])U[u]=gl.getUniformLocation(p,u);
[['jour','terre-jour'],['nuit','terre-nuit'],['nuages','nuages']].forEach(([k,f],i)=>{const par=()=>{for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b)};
gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,1,1,0,gl.RGB,gl.UNSIGNED_BYTE,new Uint8Array(i>1?[0,0,0]:[6,16,32]));par();gl.uniform1i(U[k],i);
const charge=(f,fini)=>{const im=new Image();im.onload=()=>{gl.activeTexture(gl.TEXTURE0+i);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,im);par();fini&&fini()};im.src=RACINE+f+'.webp'};charge(f,()=>prets++);
if(!i)texture=()=>{if(!fine&&innerWidth>900&&gl.getParameter(gl.MAX_TEXTURE_SIZE)>=4096){fine=true;charge('terre-jour-4096')}}})}
/* ---- Géométrie ---- */
const v3=([lo,la])=>[Math.cos(la*rad)*Math.sin(lo*rad),Math.sin(la*rad),Math.cos(la*rad)*Math.cos(lo*rad)],ll=v=>[Math.atan2(v[0],v[2])/rad,Math.asin(Math.max(-1,Math.min(1,v[1])))/rad];
const angle=(a,b)=>{const p=v3(a),q=v3(b);return Math.acos(Math.min(1,p[0]*q[0]+p[1]*q[1]+p[2]*q[2]))};
const entre=(a,b,t)=>{const p=v3(a),q=v3(b),w=angle(a,b);if(w<1e-4)return p;const s=Math.sin(w),m=Math.sin((1-t)*w)/s,k=Math.sin(t*w)/s;return p.map((c,i)=>c*m+q[i]*k)};
let so,co,sa,ca;const proj=(v,h=1)=>{const X=v[0]*co-v[2]*so,Z=v[0]*so+v[2]*co,Y=v[1]*ca-Z*sa,D=v[1]*sa+Z*ca;return{x:cam.cx+X*h*cam.R,y:cam.cy-Y*h*cam.R,ok:D>0||(X*X+Y*Y)*h*h>1,d:D}};
const angles=()=>{so=Math.sin(cam.lon*rad);co=Math.cos(cam.lon*rad);sa=Math.sin(cam.lat*rad);ca=Math.cos(cam.lat*rad)};
const CONT={};for(const k in PAYS)CONT[k]=PAYS[k].map(r=>r.map(v3));
/* ---- Cadrages ---- */
const petit=()=>W<760,bande=()=>false;
const cadre=()=>mode==='accueil'?(petit()?{R:W*.5,cx:W*.58,cy:H*.98}:{R:H*.72,cx:W-H*.78,cy:H*.7}):mode==='fin'?(petit()?{R:W*.4,cx:W*.5,cy:H*.24}:{R:H*.4,cx:W*.31,cy:H*.5}):petit()?{R:W*1.02,cx:W*.5,cy:H*.2}:{R:H*.86,cx:W*.31,cy:H*.45};
const taille=()=>{const r=E.getBoundingClientRect();if(!r.width)return;W=r.width;H=r.height;dpr=Math.min(devicePixelRatio||1,W<760?2:1.5)*q0;for(const c of[C,T]){c.width=Math.round(W*dpr);c.height=Math.round(H*dpr)}if(mode!=='voyage'||pose)Object.assign(cam,cadre())};
const ro=new ResizeObserver(()=>taille());ro.observe(E);const io=new IntersectionObserver(l=>vu=l[l.length-1].isIntersecting);io.observe(E);
/* ---- Éléments ---- */
P.innerHTML=S.map((s,i)=>`<button data-i="${i}" tabindex="-1" aria-hidden="true"><img src="${s.img}" alt="" style="object-position:${s.o}"><b>${s.arts.length>1?s.arts.length:''}</b></button>`).join('');
B.innerHTML=S.map((s,i)=>`<button data-i="${i}"><img src="${s.img}" alt="" style="object-position:${s.o}"><span>${s.k}<small>${s.arts.length>1?s.arts.length+' articles':'1 article'}</small></span><i></i></button>`).join('');
for(const z of[P,B])z.onclick=e=>{const b=e.target.closest('button');if(b)va(+b.dataset.i)};
for(const b of E.querySelectorAll('[data-partir]'))b.onclick=()=>va(0);
/* ---- Voyage ---- */
let depuis=null;
const autour=v=>{for(let e=E;e!==document.body;e=e.parentElement)for(const f of e.parentElement.children)if(f!==e&&f.tagName!=='SCRIPT')f.inert=v;document.documentElement.style.overflow=v?'hidden':''};
/* Article suivant ou précédent : même pays, sinon on repart en vol. */
const pas=d=>{if(mode!=='voyage')return;const j=m+d;if(pose&&j>=0&&j<S[n].arts.length){m=j;ec=dv;fiche(true)}else if(d<0&&n===0)va(0);else va(n+d,d<0)};
const va=(i,fin)=>{const neuf=mode==='accueil';if(neuf){depuis=document.activeElement;E.classList.add('plein');autour(true);history.pushState({semaine:1},'');texture();mode='voyage';pose=false;const a=cam.R/H;taille();cam.R=neuf?H*.16:a*H}
mode='voyage';F.hidden=true;E.classList.remove('termine');K.hidden=true;pose=false;ec=0;pa=false;n=Math.max(0,i);if(n>=S.length)return finir();m=fin?S[n].arts.length-1:0;
const dep=neuf&&i===0?[S[0].ll[0]+75,30]:[cam.lon,cam.lat];vol={a:dep,b:S[n].ll,g:angle(dep,S[n].ll),R:cam.R,cx:neuf?W/2:cam.cx,cy:neuf?H/2:cam.cy,neuf};dv=CALME?1:neuf?2700:1100+Math.min(1.4,vol.g)*900;al=0;barre()};
const barre=()=>{M.innerHTML=(mode==='voyage'?'<button id="sg-g" aria-label="Article précédent">←</button><button id="sg-p" aria-label="Pause">❚❚</button><button id="sg-d" aria-label="Article suivant">→</button>':'')+'<button id="sg-x" aria-label="Fermer">✕</button>';$('sg-x').onclick=()=>fermer();if(mode==='voyage'){$('sg-p').onclick=()=>pause(!pa);$('sg-g').onclick=()=>pas(-1);$('sg-d').onclick=()=>pas(1)}[...B.children].forEach((b,k)=>{b.classList.toggle('ici',k===n&&mode==='voyage');b.style.setProperty('--p',(k<n?100:0)+'%')});if(mode==='voyage')B.scrollTo({left:B.children[n].offsetLeft-B.clientWidth/2+70,behavior:'smooth'})};
const pause=v=>{pa=v;const b=$('sg-p');if(b){b.textContent=v?'▶':'❚❚';b.setAttribute('aria-label',v?'Reprendre':'Pause')}};
const compte=(el,txt)=>{const m=txt.match(/^\d[\d\s]*\d|^\d/);if(!m||CALME)return;const v=+m[0].replace(/\s/g,''),r=txt.slice(m[0].length),d=performance.now()+480,f=()=>{const q=Math.min(1,Math.max(0,(performance.now()-d)/750));el.textContent=Math.round(v*(1-(1-q)**3)).toLocaleString('fr-FR')+r;if(q<1&&el.isConnected)requestAnimationFrame(f)};f()};
const fiche=suite=>{const s=S[n].arts[m],nb=S[n].arts.length;K.innerHTML=`<div class="ph"><img src="${s.img}" alt="" style="object-position:${s.o}"><div class="ti"><p><b>${s.k}</b> ${s.d}${nb>1?`<em>${m+1} sur ${nb}</em>`:''}</p><h2>${s.t}</h2></div></div><div class="tx"><p class="gros"><b>${s.n}</b><span>${s.nl}</span></p><p class="ret"><b>À retenir</b>${s.r}</p><div class="bas"><a class="lien" href="${s.u}">Lire l’article</a><small>Photo : ${s.c}</small></div></div>`;K.hidden=false;if(!s.fixe)compte(K.querySelector('.gros b'),s.n);
if(CALME)return;if(suite)K.animate([{transform:'translateX(40px)',opacity:.2},{transform:'none',opacity:1}],{duration:320,easing:'ease-out'});else{angles();const r=K.getBoundingClientRect(),e=E.getBoundingClientRect(),p=proj(v3(S[n].ll));K.animate([{transform:`translate(${p.x+e.left-r.left-r.width/2}px,${p.y+e.top-r.top-r.height/2}px) scale(.03)`,opacity:0},{opacity:1,offset:.3},{transform:'none',opacity:1}],{duration:700,easing:'cubic-bezier(.2,.85,.25,1)'})}};
const atterrir=()=>{pose=true;fiche()};
const finir=()=>{mode='fin';n=S.length;K.hidden=true;E.classList.add('termine');F.innerHTML=`<h2>Tu es à jour.</h2><div class="liste">${S.flatMap(p=>p.arts).map(s=>`<a href="${s.u}"><img src="${s.img}" alt="" style="object-position:${s.o}"><span><small>${s.k}</small>${s.t}</span></a>`).join('')}</div><button class="sg-re">Refaire le tour</button><small>Images de la Terre : NASA</small>`;F.hidden=false;F.querySelector('.sg-re').onclick=()=>va(0);barre()};
const fermer=()=>{if(mode==='accueil')return;if(history.state&&history.state.semaine)return history.back();replier()};
addEventListener('popstate',()=>{if(mode!=='accueil')replier()});
const replier=()=>{mode='accueil';n=-1;K.hidden=F.hidden=true;M.innerHTML='';E.classList.remove('plein','termine');autour(false);for(const b of B.children){b.classList.remove('ici');b.style.setProperty('--p','0%')}B.scrollLeft=0;cam.lon=-20;cam.lat=28;taille();depuis&&depuis.focus({preventScroll:true})};
addEventListener('keydown',e=>{if(mode==='accueil')return;if(e.key==='Escape')fermer();else if(mode==='voyage'){if(e.key==='ArrowRight')pas(1);if(e.key==='ArrowLeft')pas(-1);if(e.key===' '&&!e.target.closest('button,a')){e.preventDefault();pause(!pa)}}});
T.addEventListener('pointerdown',e=>{if(mode==='accueil'&&petit())return;tire={x:e.clientX,y:e.clientY};T.setPointerCapture(e.pointerId);if(mode==='voyage'&&pose)pause(true)});
T.addEventListener('pointermove',e=>{if(!tire||mode==='voyage'&&!pose)return;cam.lon-=(e.clientX-tire.x)/cam.R/rad;cam.lat=Math.max(-75,Math.min(75,cam.lat+(e.clientY-tire.y)/cam.R/rad));tire={x:e.clientX,y:e.clientY}});
for(const k of['pointerup','pointercancel'])T.addEventListener(k,()=>tire=null);
/* ---- Dessin par-dessus la Terre ---- */
const arc=(a,b,q,coul,ep)=>{const g=angle(a,b),N=70;x.strokeStyle=coul;x.lineWidth=ep;x.lineCap='round';x.beginPath();let lie=false,p;for(let i=0;i<=N*q;i++){const t=i/N;p=proj(entre(a,b,t),1+Math.sin(t*Math.PI)*Math.min(.12,g*.16));if(p.ok){lie?x.lineTo(p.x,p.y):x.moveTo(p.x,p.y);lie=true}else lie=false}x.stroke();if(q<1&&p&&p.ok){x.fillStyle='#fff';x.beginPath();x.arc(p.x,p.y,ep*1.5,0,7);x.fill()}};
const pays=(k,a)=>{for(const r of CONT[k]||[]){let nb=0;const pts=r.map(v=>{const p=proj(v);if(p.d>0)nb++;else{const m=Math.hypot(p.x-cam.cx,p.y-cam.cy)||1;p.x=cam.cx+(p.x-cam.cx)*cam.R/m;p.y=cam.cy+(p.y-cam.cy)*cam.R/m}return p});if(!nb)continue;x.beginPath();pts.forEach((p,i)=>i?x.lineTo(p.x,p.y):x.moveTo(p.x,p.y));x.closePath();x.fillStyle=`rgba(255,210,63,${.17*a})`;x.fill();x.lineJoin='round';x.strokeStyle=`rgba(255,210,63,${.2*a})`;x.lineWidth=8;x.stroke();x.strokeStyle=`rgba(255,224,120,${a})`;x.lineWidth=1.8;x.stroke()}};
const lisse=t=>t<.5?4*t*t*t:1-(-2*t+2)**3/2;let vis=0,osc=0,tps=0;
const dessine=t=>{requestAnimationFrame(dessine);const br=t-t0,dt=Math.max(0,Math.min(80,br));t0=t;if(E.hidden||document.hidden||!vu&&mode==='accueil')return;
/* appareil lent : on baisse la finesse du dessin plutôt que la fluidité */
if(vis>=1&&br<400){lent=lent*.95+br*.05;if(lent>30&&q0>.5){q0=Math.max(.5,q0*.8);lent=16;const c={...cam};taille();Object.assign(cam,c)}}
const q=cadre(),f=1-Math.exp(-dt/260);let prog=0;tps+=dt*2.2e-7;
if(mode==='voyage'){if(!pa)ec+=dt;const s=S[n];prog=lisse(Math.min(1,ec/dv));
if(!pose){[cam.lon,cam.lat]=ll(entre(vol.a,vol.b,prog));cam.R=(vol.R+(q.R-vol.R)*prog)*(1-Math.sin(prog*Math.PI)*Math.min(.5,vol.g*.4)*(vol.neuf?.25:1));cam.cx=vol.cx+(q.cx-vol.cx)*prog;cam.cy=vol.cy+(q.cy-vol.cy)*prog;if(ec>=dv)atterrir()}
else if(!pa&&!tire){[cam.lon,cam.lat]=ll(entre([cam.lon,cam.lat],s.ll,f*.7));cam.R+=(q.R*(1+Math.min(1,(ec-dv)/ARRET)*.1)-cam.R)*f}
if(prog>.75)al=Math.min(1,al+dt/650);B.children[n].style.setProperty('--p',(m+Math.max(0,Math.min(1,(ec-dv)/ARRET)))/s.arts.length*100+'%');if(ec>=dv+ARRET)return pas(1)}
else{cam.R+=(q.R-cam.R)*f;cam.cx+=(q.cx-cam.cx)*f;cam.cy+=(q.cy-cam.cy)*f;if(!tire&&!CALME){osc+=dt/9000;const c=mode==='fin'?-8:bande()?cam.lon+20:-22+Math.sin(osc)*32;cam.lon+=(c-cam.lon)*f*(bande()?.012:.25);cam.lat+=(26-cam.lat)*f*.25}}
nu+=((mode==='voyage'&&prog>.5?.28:1)-nu)*f*.6;if(prets>2)vis=Math.min(1,vis+dt/800);angles();
if(gl){gl.viewport(0,0,C.width,C.height);gl.uniform2f(U.c,cam.cx*dpr,cam.cy*dpr);for(const[k,v]of[['R',cam.R*dpr],['lon',cam.lon*rad],['lat',cam.lat*rad],['vis',vis],['h',C.height],['tps',tps%1],['nua',nu],['pas',4*dpr]])gl.uniform1f(U[k],v);gl.drawArrays(gl.TRIANGLES,0,3)}
x.setTransform(dpr,0,0,dpr,0,0);x.clearRect(0,0,W,H);
if(!bande()){const k=mode==='voyage'?n:S.length;for(let i=1;i<k&&i<S.length;i++)arc(S[i-1].ll,S[i].ll,1,'#ffd23f80',2);
if(mode==='voyage'){const s=S[n];if(al)for(const c of s.arts[m].pays)pays(c,al);if(n>0)arc(S[n-1].ll,s.ll,prog,'#ffd23f',3.5);
const p=proj(v3(s.ll)),z=(t%1800)/1800;if(p.ok&&al){x.globalAlpha=al;x.strokeStyle=`rgba(255,255,255,${1-z})`;x.lineWidth=3;x.beginPath();x.arc(p.x,p.y,8+z*44,0,7);x.stroke();x.fillStyle='#fff';x.beginPath();x.arc(p.x,p.y,8,0,7);x.fill();x.fillStyle='#101012';x.beginPath();x.arc(p.x,p.y,3.4,0,7);x.fill();
x.font=`700 ${petit()?18:24}px "Inter Tight",sans-serif`;x.lineWidth=5;x.lineJoin='round';x.strokeStyle='#000b';x.strokeText(s.v,p.x+18,p.y-12);x.fillStyle='#fff';x.fillText(s.v,p.x+18,p.y-12);x.globalAlpha=1}}}
[...P.children].forEach((b,i)=>{const p=proj(v3(S[i].ll)),v=!bande()&&p.d>.12&&(mode!=='voyage'||i<n);b.style.transform=`translate(${p.x}px,${p.y}px)`;b.classList.toggle('la',v)})};
requestAnimationFrame(dessine);
})();
