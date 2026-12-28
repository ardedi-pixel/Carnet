/* ===================== v9.4 : 32 badges, chacun annoncé =====================
   Demande du propriétaire (2026-12-27) : plus de badges, une animation plus belle, et des badges qui changent selon la saison et le thème.
   - badgeList()   les 32 badges, calculés sur ce qui est déjà noté (rien à enregistrer en plus). Seulement de la vraie progression :
                   ni fréquence, ni série d'affilée, ni volume cumulé (D-v8.6). k = clé gardée dans S.bdSeen (les 12 d'avant n'ont pas changé).
   - renderBadges() veste de la saison + liste par famille, avec ce qu'il reste à faire pour les autres.
   - bdgSoon()     appelé à chaque enregistrement (save()) : si un badge vient d'être gagné, l'animation attend que l'écran soit libre
                   (ni saisie, ni minuteur, ni feuille ouverte). bdgAfter() : même chose à la fin d'une séance, avant le résumé.
   - bdgShow(L)    l'animation « Épinglé sur ta veste » ; plusieurs badges d'un coup = un seul écran.
   Dessins : 71_pins.mjs. Vestes : 71_jacket7.js. Réglages > Messages, « Animation des badges » (S.bdAn, allumé par défaut) : coupé, le pin's est juste sur la veste. */
import { S, $, esc, arr, obj, norm, fmtN, parse, LOC, TK, TM, form, recMax, recEv, skDone, SKILLS, noMax, plSets, wodOf, wodTot, lbTy, seaNow, jacketSvg, JK_XY, save, rmOn, buzz, tone, audioOn, ico, unitL, msg, noEmo, snackHide, undoOn, PN_FAM, pinSvg, pinOff, pinDefs, pinCoin, pinCol } from './app'
/* ---- ce qui est déjà noté, en une seule lecture ---- */
const EASY=/austral|negati|excentri|assist|elast|machine|poulie|scapul|omoplate|\bsaut|jump|kip|inclin|genou|\bmurs?\b|\bbancs?\b|bench|mains? sur/;
const GR={T:/\b(tractions?|chin[ -]?ups?|pull[ -]?ups?)\b/,D:/\bdips?\b/,P:/\b(pompes?|push[ -]?ups?)\b/,M:/\bmuscle[ -]?ups?\b/};
function lu(){const X={},R={T:0,D:0,P:0,M:0,kg:0,kgx:'',lest:0,lx:'',em:0,emt:0,pyr:0,pyt:0,am:0,ft:0},V=new Set(),P=new Set(),Q=new Set();
  const q=x=>X[x]||(X[x]=(()=>{const n=norm(x);return {g:EASY.test(n)?'':Object.keys(GR).find(k=>GR[k].test(n))||'',c:lbTy(x)==='pdc'}})());
  const kilo=(x,kg)=>{if(q(x).c){if(!R.lest||kg>R.lest){R.lest=kg;R.lx=x}}else if(kg>R.kg){R.kg=kg;R.kgx=x}};
  S.sessions.forEach(s=>{P.add(s.place);Q.add(['h','h','p','p','p','e','e','e','a','a','a','h'][+s.date.slice(5,7)-1]);arr(s.ex).forEach(x=>V.add(x));
    const w=wodOf(s);if(w){if(w.k==='emom'){R.em=1;R.emt=Math.max(R.emt,wodTot(w))}else if(w.k==='amrap')R.am=1;else if(w.k==='ft')R.ft=1}
    Object.entries(obj(s.perf)).forEach(([x,p])=>{if(!p)return;const i=q(x),nm=noMax(p);
      if(p.fm==='emom'){R.em=1;R.emt=Math.max(R.emt,+obj(p.em).tot||0)}else if(p.fm==='pyr'){R.pyr=1;R.pyt=Math.max(R.pyt,+obj(p.py).b||0)}
      plSets(p).forEach(z=>{const r=+z.r||0,kg=+z.kg||0;if(!(r||+z.sec)||+z.as>0)return;if(kg>0)kilo(x,kg);if(i.g&&(!nm||i.g==='M')&&r>R[i.g])R[i.g]=r})})});
  S.recs.forEach(r=>{const v=recMax(r),i=q(r.name);if(!(v>0))return;if(r.unit==='kg')kilo(r.name,v);else if(r.unit==='reps'&&i.g&&v>R[i.g])R[i.g]=v});
  Object.values(obj(S.tests)).forEach(m=>Object.entries(obj(m)).forEach(([x,v])=>{const g=q(x).g;if(+v>0){R.test=1;if(g&&+v>R[g])R[g]=+v}}));
  R.x=V.size;R.pl=P.size;R.sa=Q.size;return R}
/* ---- les 32 badges, dans l'ordre de la veste : [clé, famille, motif, nom, comment l'avoir, fait, cible, précision une fois gagné] ---- */
export function badgeList(){const L=lu(),c=obj(S.cnt),N=S.sessions.length,k=SKILLS.reduce((a,s)=>a+Object.keys(skDone(s.k)).length,0),st=(s,i)=>skDone(s)[i]?1:0,
  full=SKILLS.filter(s=>Object.keys(skDone(s.k)).length>=s.st.length),nk=s=>(SKILLS.find(z=>z.k===s)||{st:[]}).st.length-1,
  rb=S.recs.some(r=>r.beat||arr(r.hist).length>1)?1:0,def=arr(S.chalH).filter(x=>x.done).length+(S.chal&&S.chal.won?1:0)+arr(S.chals).filter(x=>x&&x.st==='done').length+(+c.def||0),
  dbl=S.recs.map(r=>{const H=arr(r.hist).slice().sort((a,b)=>a.d<b.d?-1:1),a=H.length?+H[0].v:0;return {x:r.name,a,v:recMax(r),u:r.unit}}).filter(z=>z.a>0&&z.v>=2*z.a)[0],
  gl=S.goals.filter(g=>g.done),ser=v=>'Ta meilleure série : '+fmtN(v),E=recEv('').sort((a,b)=>a.d<b.d?-1:1),rk=E.length,rec=i=>E[i]?E[i].x+' : '+fmtN(E[i].v)+' '+unitL(E[i].u):'',STAT='Dans une séance ou au test max';
  return [
   ['1','p','book','Première séance','Enregistre une séance',N,1],
   ['R','r','cup','Premier record battu','Fais mieux qu\'un de tes records',rb,1,rec(0)],
   ['DF','d','cib','Défi réussi','Va au bout d\'un défi (Progrès > Records)',def,1],
   ['3L','p','pins','Street, garage et salle','Une séance dans chaque lieu',L.pl,3],
   ['EM','t','watch','Premier EMOM terminé','Au minuteur ou noté dans une séance',c.emom||L.em,1],
   ['T10','f','bar 10','10 tractions en une série',STAT,L.T,10,ser(L.T)],
   ['S1','k','step1','Première étape de skill','Valide une étape dans Progrès > Skills',k,1],
   ['PY','t','pyr','Première pyramide terminée','Au minuteur ou notée dans une séance',c.pyr||L.pyr,1],
   ['OB','d','flag','Premier objectif atteint','Fixe-le dans Progrès > Records',gl.length+(+c.obj||0),1,gl[0]?gl[0].ex+' : '+fmtN(gl[0].target)+' '+unitL(gl[0].unit):''],
   ['LE','f','lest','Premier exercice lesté','Tractions, dips… avec du poids en plus',L.lest?1:0,1,L.lx+' : +'+fmtN(L.lest)+' '+unitL('kg')],
   ['X2','r','x2','Un record doublé','Deux fois ta première valeur',dbl?1:0,1,dbl?dbl.x+' : de '+fmtN(dbl.a)+' à '+fmtN(dbl.v)+' '+unitL(dbl.u):''],
   ['MU','k','mu','Premier muscle-up','Noté dans une séance ou validé dans Skills',L.M||st('muscleup',6)?1:0,1],
   ['10R','r','cup 10','10 records battus','Chaque record battu compte',rk,10,rec(9)],
   ['4sa','p','sais','Une séance à chaque saison','Hiver, printemps, été, automne',L.sa,4],
   ['AM','t','loop','Premier AMRAP','Note-le dans une séance',L.am,1],
   ['D20','f','dips 20','20 dips en une série',STAT,L.D,20,ser(L.D)],
   ['S10','k','stair 10','10 étapes de skills','Valide-les dans Progrès > Skills',k,10],
   ['FT','t','bolt','Premier For Time','Note-le dans une séance',L.ft,1],
   ['P50','f','push 50','50 pompes en une série',STAT,L.P,50,ser(L.P)],
   ['10↑','t','pyr 10','Pyramide jusqu\'à 10','Au minuteur ou notée dans une séance',c.pyr10?10:L.pyt,10],
   ['TM','d','gauge','Premier test max','Tractions, pompes ou dips (Progrès > Records)',L.test?1:0,1],
   ['PO','k','poi','Poirier libre','5 secondes sans le mur, à valider dans Skills',st('poirier',3),1],
   ['25R','r','cup 25','25 records battus','Chaque record battu compte',rk,25,rec(24)],
   ['E100','t','watch 100','100 répétitions en un EMOM','Note le total dans une séance',L.emt,100],
   ['100','f','halt 100','100 kg sur la barre','Une série à 100 kg ou plus',L.kg,100,L.kgx+' : '+fmtN(L.kg)+' '+unitL('kg')],
   ['★','k','star','Un skill complet','Toutes les étapes d\'un même skill',full.length,1,full[0]?full[0].n:''],
   ['DR','k','dra','Drapeau complet','La dernière étape du drapeau',st('drapeau',nk('drapeau')),1],
   ['FL','k','fl','Front lever complet','La dernière étape du front lever',st('frontlever',nk('frontlever')),1],
   ['S25','k','stair 25','25 étapes de skills','Valide-les dans Progrès > Skills',k,25],
   ['25E','p','halt 25','25 exercices différents','Dans toutes tes séances réunies',L.x,25],
   ['5D','d','cib 5','5 défis réussis','Tous tes défis comptent',def,5],
   ['T20','f','bar 20','20 tractions en une série',STAT,L.T,20,ser(L.T)]
  ].map(b=>{const n=+b[5]||0;return {k:b[0],f:b[1],g:b[2],t:b[3],h:b[4],n:Math.min(n,b[6]),m:b[6],on:n>=b[6],w:b[7]||''}})}
/* ---- déjà vus (S.bdSeen) : un badge perdu parce qu'une séance est corrigée pourra être annoncé de nouveau ---- */
const vus=()=>Array.isArray(S.bdSeen)?S.bdSeen:[];
const marque=on=>{const a=JSON.stringify(vus()),n=on.map(b=>b.k);if(JSON.stringify(n)!==a||!Array.isArray(S.bdSeen)){S.bdSeen=n;return true}return false};
/* ---- veste + liste (Progrès > Records) ---- */
let bdAll=false;
const rot=i=>((i*37)%21)-10;
const place=(i,x)=>{const p=JK_XY[i];return 'left:'+(p[0]/3.2).toFixed(2)+'%;top:'+(p[1]/3).toFixed(2)+'%;--r:'+rot(i)+'deg'+(x||'')};
/* ordre dans la liste : du plus simple au plus dur, par famille */
const LISTE=['R','10R','25R','X2','T10','T20','D20','P50','LE','100','S1','S10','S25','MU','PO','DR','FL','★','EM','E100','PY','10↑','AM','FT','TM','OB','DF','5D','1','3L','4sa','25E'];
const reste=x=>x.m>1?fmtN(x.n)+' sur '+x.m:'à débloquer';
function veste(b){let j=$('bdJkt');if(!j){j=document.createElement('div');j.id='bdJkt';$('badges').before(j)}const sea=seaNow(),V=vus(),coupe=S.bdAn===false;let ni=0;
  j.innerHTML='<div class="jkt" data-jk="'+sea+'">'+jacketSvg(sea)+b.map((x,i)=>{const nw=coupe&&x.on&&!V.includes(x.k);return '<button type="button" class="pin'+(x.on?' on':'')+(nw?' new':'')+'" data-pin="'+i+'" style="'+place(i,nw?';--i:'+(ni++):'')+'" aria-label="'+esc(x.t)+'">'+(x.on?pinSvg(x):pinOff(x))+'</button>'}).join('')+'</div><p class="jinfo" id="bdInfo">Touche un pin\'s pour voir le badge.</p>';
  if(coupe&&marque(b.filter(x=>x.on)))save(); /* animation coupée : le pin's apparaît seulement ici */
  j.onclick=e=>{const r=e.target.closest('[data-bdre]');if(r){audioOn();bdgShow([r.dataset.bdre],null,1);return}const p=e.target.closest('[data-pin]');if(!p)return;const x=b[+p.dataset.pin];j.querySelectorAll('.pin.sel').forEach(q=>q.classList.remove('sel'));p.classList.add('sel');
    $('bdInfo').innerHTML='<b>'+esc(x.t)+'</b> · <span>'+(x.on?'débloqué':reste(x))+'</span><br>'+(x.on?'<button type="button" class="lnk" data-bdre="'+esc(x.k)+'">Revoir l\'animation</button>':'<span>'+esc(x.h)+'</span>')}}
/* page déjà affichée quand un badge change (test max, objectif, défi, record corrigé) : veste, compte et liste suivent tout de suite */
let sig='';const signe=b=>seaNow()+b.map(x=>x.k+(x.on?1:0)+x.n+x.w).join();
export function bdgSync(){const j=$('bdJkt');if(j&&j.offsetParent&&signe(badgeList())!==sig)renderBadges()}
export function renderBadges(){pinDefs();const b=badgeList(),on=b.filter(x=>x.on).length,box=$('badges');
  sig=signe(b);$('bdSub').textContent=on+' badge'+(on>1?'s':'')+' sur '+b.length;veste(b);box.hidden=!bdAll;
  box.innerHTML=bdAll?Object.keys(PN_FAM).map(f=>{const L=LISTE.map(k=>b.find(x=>x.k===k)).filter(x=>x.f===f),n=L.filter(x=>x.on).length;return '<div class="bdf"><h5 class="h5"><span>'+esc(PN_FAM[f].n)+'</span> <small>'+n+' sur '+L.length+'</small></h5>'+L.map(x=>'<div class="bd'+(x.on?' on':'')+'"><span class="bdm">'+(x.on?pinSvg(x):pinOff(x,1))+'</span><div><b>'+esc(x.t)+'</b><small>'+esc(x.on?x.w||'débloqué':x.h)+'</small>'+(!x.on&&x.m>1?'<span class="bdp"><span class="track"><i style="width:'+(x.n/x.m*100).toFixed(1)+'%"></i></span><small>'+esc(reste(x))+'</small></span>':'')+'</div></div>').join('')+'</div>'}).join(''):'';
  let more=$('bdMore');if(!more){more=document.createElement('button');more.type='button';more.id='bdMore';more.className='btn ghost sm bdmore';box.after(more)}
  more.innerHTML=bdAll?'Réduire '+ico('up'):'Voir les '+b.length+' badges '+ico('down');more.setAttribute('aria-expanded',bdAll);
  more.onclick=()=>{bdAll=!bdAll;renderBadges();if(!bdAll)box.closest('section').scrollIntoView({block:'start',behavior:rmOn()?'auto':'smooth'})}}
/* ===================== annonce ===================== */
let att=0,fin=null; // att : vérification en attente ; fin : ce qui doit s'ouvrir après (résumé de séance)
const neufs=()=>{const V=vus(),on=badgeList().filter(b=>b.on);return {on,L:on.filter(b=>!V.includes(b.k))}};
const ouvert=id=>{const e=$(id);return !!e&&!e.hidden};
const libre=()=>{const a=document.activeElement;return !document.hidden&&!form&&!TM&&!['tmo','bdgs','rec6','hey','onb','inst','bil','splash'].some(ouvert)&&!['sheet','gsheet'].some(i=>$(i).classList.contains('open'))&&!$('boom').classList.contains('on')&&!(a&&/^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName))};
export function bdgSoon(ms){if(window.__noSum9||att||fin||window.CARNET_WIPED)return;att=setTimeout(essaie,ms||900)}
function essaie(){att=0;if(fin||S.bdAn===false||!S.onb)return;if(!libre()){bdgSoon(700);return}
  const N=neufs(),c=obj(S.cnt),v=+c.bd||0;
  /* première ouverture avec les 32 badges : ceux déjà gagnés arrivent ensemble, une seule fois */
  if(v<32){S.cnt=c;c.bd=32;if(!N.L.length){marque(N.on);save();return}bdgShow(N.L.map(b=>b.k),null,0,'Grâce à ce que tu as déjà noté');return}
  if(N.L.length)bdgShow(N.L.map(b=>b.k));else if(marque(N.on))save()}
/* après une séance : record ou objectif, puis le badge, puis f (le résumé). Sans badge : f après ms. Renvoie vrai s'il y a un badge à montrer (à partir de min) */
let rang=0;
export function bdgAfter(f,ms,min){const n=++rang;if(window.__noSum9||S.bdAn===false||!neufs().L.length){setTimeout(f,ms);return false}fin=f;const t0=Date.now();let lib=0;
  /* v9.5 : attend aussi la fin de ce que la personne a ouvert entre-temps (« C'était un EMOM ou une pyramide ? » était recouvert par les badges, la réponse perdue) ; passé une minute, plus de résumé ; une autre séance enregistrée prend la suite */
  const p=()=>{if(n!==rang)return;if(ouvert('rec6')||$('boom').classList.contains('on')||form||['sheet','gsheet'].some(i=>$(i).classList.contains('open'))||Date.now()-t0<min){lib=0;return setTimeout(p,120)}if(!lib++)return setTimeout(p,120);fin=null; /* libre deux fois de suite : une question s'ouvre 60 ms après l'écran du record */
    const L=neufs().L,g=Date.now()-t0<60000?f:null;if(!L.length)return g&&g();S.cnt=obj(S.cnt);S.cnt.bd=32;bdgShow(L.map(b=>b.k),g)};setTimeout(p,120);return true}
/* ---- sons (choix de Réglages > Sons) et étincelles ---- */
const son=L=>{if(S.snd!=='muet')L.forEach(n=>tone(...n))},ting=()=>son([[1568,.9,.12],[2349,.7,.07,'sine',.03],[3136,.5,.04,'sine',.05]]),clac=()=>son([[210,.09,.22,'square'],[1900,.05,.1,'triangle'],[2600,.16,.05,'sine',.03]]);
let P=[],cv=null,raf=0;
function boucle(){if(!cv||!cv.isConnected){raf=0;P=[];return}const c=cv.getContext('2d'),w=innerWidth,h=innerHeight;c.setTransform(cv.k,0,0,cv.k,0,0);c.clearRect(0,0,w,h);P=P.filter(p=>(p.a-=p.u)>0);
  P.forEach(p=>{p.vy+=p.g;p.vx*=.975;p.vy*=.985;p.x+=p.vx;p.y+=p.vy;c.globalAlpha=Math.min(1,p.a*1.6);
    if(p.s==='summer'){c.strokeStyle=p.c;c.lineWidth=p.w;c.lineCap='round';c.beginPath();c.moveTo(p.x-p.vx*2,p.y-p.vy*2);c.lineTo(p.x,p.y);c.stroke();return}
    c.fillStyle=p.c;c.beginPath();if(p.s==='winter')c.arc(p.x,p.y,p.w*.8,0,6.3);else c.ellipse(p.x,p.y,p.w*1.7,p.w*(p.s==='spring'?1:.75),p.r+=p.vx*.06,0,6.3);c.fill()});raf=P.length?requestAnimationFrame(boucle):0;if(!raf)c.clearRect(0,0,w,h)}
/* les étincelles suivent la saison : flocons, pétales, éclats de soleil, feuilles */
const ECL={winter:['#ffffff','#cfe6fb'],spring:['#ffc4d6','#ffe3ec'],summer:['#ffe14a','#ffffff'],autumn:['#f0872f','#ffc766']};
function eclat(x,y,n,l,v,g,u){const s=seaNow(),C=[l,...ECL[s]];for(let i=0;i<n;i++){const a=i/n*6.283+Math.random()*.3,k=v*(.45+Math.random()*.75);P.push({x,y,vx:Math.cos(a)*k,vy:Math.sin(a)*k,g,a:1,u:u*(.7+Math.random()*.7),c:C[i%C.length],w:3*(.6+Math.random()*.7),r:a,s})}if(!raf)raf=requestAnimationFrame(boucle)}
/* ---- mouvements ---- */
const wait=ms=>new Promise(r=>setTimeout(r,ms));
const an=(e,k,o)=>e.animate(k,Object.assign({fill:'both',easing:'cubic-bezier(.2,.8,.25,1)'},typeof o==='number'?{duration:o}:o));
const mid=e=>{const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]};
/* rotation pilotée ici : la bonne face est choisie par l'angle, sans dépendre du moteur 3D du téléphone (WebKit montrait la mauvaise) */
const pose=(z,x,y)=>{z.style.transform='rotateX('+x.toFixed(2)+'deg) rotateY('+y.toFixed(2)+'deg)';const f=Math.cos(y*Math.PI/180)*Math.cos(x*Math.PI/180)>=0;if(z.f!==f){z.f=f;z.querySelectorAll('[data-c]').forEach(e=>{e.style.visibility=(e.dataset.c==='r')===f?'visible':'hidden'})}};
const glisse=(z,K,D,ez)=>{const id=z.an=(z.an||0)+1,t0=performance.now(),n=K.length-1;(function pas(t){if(z.an!==id||!z.isConnected)return;const k=Math.max(0,Math.min(1,(t-t0)/D)),e=(ez?ez(k):k)*n,i=Math.max(0,Math.min(n-1,Math.floor(e)));let u=e-i;if(!ez)u=u*u*(3-2*u);pose(z,K[i][0]+(K[i+1][0]-K[i][0])*u,K[i][1]+(K[i+1][1]-K[i][1])*u);if(k<1)requestAnimationFrame(pas)})(t0)};
const freine=k=>1-Math.pow(1-k,4),ressort=k=>1+2.4*Math.pow(k-1,3)+1.4*Math.pow(k-1,2);
const brille=e=>{const w=e.querySelector('.pnw');if(w)w.animate([{transform:'translate(-90px,0) rotate(24deg)'},{transform:'translate(90px,0) rotate(24deg)'}],{duration:850,easing:'ease-in-out'})};
/* faire tourner le pin's au doigt : la veste attend qu'il soit lâché */
function doigt(z,inn){let x=null,y=0,a=0,t=0;z.onpointerdown=e=>{x=e.clientX-a*1.6;y=e.clientY+t*3;try{z.setPointerCapture(e.pointerId)}catch(q){}z.tenu=1;inn.an=(inn.an||0)+1};z.onpointermove=e=>{if(x===null)return;a=(e.clientX-x)/1.6;t=Math.max(-28,Math.min(28,(y-e.clientY)/3));pose(inn,t,a)};
  z.onpointerup=z.onpointercancel=()=>{if(x===null)return;x=null;glisse(inn,[[t,a],[0,Math.round(a/360)*360]],700,ressort);a=0;t=0;z.tenu=0}}
/* ---- l'écran ---- */
let tour=0,suite=null,avant=null,annul=0; // annul : un « Annuler » était affiché (étape de skill touchée par erreur…), il attend sous l'écran et reprend ses 4 secondes à la fermeture
export function bdgClose(){const o=$('bdgs');if(o.hidden)return;tour++;P=[];const f=suite;suite=null;o.classList.remove('on');if(annul){annul=0;if(undoOn()){clearTimeout($('snack')._t);$('snack')._t=setTimeout(snackHide,4000)}}setTimeout(()=>{if(!o.classList.contains('on')){o.hidden=true;o.innerHTML=''}},rmOn()?0:200);if(avant&&avant.isConnected)try{avant.focus({preventScroll:true})}catch(e){}avant=null;if(f)setTimeout(f,rmOn()?0:220)}
/* keys : badges à montrer ; apres : à ouvrir ensuite ; re = revoir (rien n'est marqué) ; sous : précision de l'écran groupé */
export function bdgShow(keys,apres,re,sous){const b=badgeList(),L=b.filter(x=>keys.includes(x.k)),o=$('bdgs');if(!L.length){if(apres)apres();return}pinDefs();
  const V=vus(),seul=L.length===1,x=L[0],on=b.filter(z=>z.on),sea=seaNow();if(!re&&marque(on))save();if(apres)suite=apres;
  const deja=z=>z.on&&!keys.includes(z.k)&&(re||V.includes(z.k)||!seul),c=pinCol(x.f),n=++tour,ok=()=>n===tour,calme=rmOn();P=[];
  const t=seul?x.t:L.length+' badges gagnés',w=seul?x.w||'Un pin\'s de plus sur ta veste':sous||'Ils vont tous sur ta veste';
  o.style.setProperty('--f',seul?c.l:'var(--lead)');o.classList.toggle('duo',!seul);
  o.innerHTML='<div class="bgr"></div><div class="bgin"><div class="bgt"><p class="kick">'+esc(seul?noEmo(msg('aBadge')):'Tes badges')+'</p><h2 id="bdgT">'+esc(t)+'</h2><p class="bgw">'+esc(w)+'</p></div>'
   +'<div class="bgv"><div class="jkt" data-jk="'+sea+'" aria-hidden="true">'+jacketSvg(sea).replace(/\bjk(c[LRBC]|Wg)\b/g,'jr$1')+b.map((z,i)=>'<div class="pin'+(z.on?' on':'')+'" data-s="'+i+'" style="'+place(i)+'">'+(deja(z)||calme&&z.on?pinSvg(z):pinOff(z))+'</div>').join('')+'</div></div>'
   +'<p class="bgn" aria-live="polite"></p><div class="acts">'+(calme?'':'<button type="button" class="btn ghost" id="bdgRe">Revoir</button>')+'<button type="button" class="btn" id="bdgOk">Continuer</button></div></div>'+(seul&&!calme?'<div class="bgc" aria-hidden="true"><div class="in">'+pinCoin(x,parse(TK).toLocaleDateString(LOC(),{day:'numeric',month:'short',year:'numeric'}))+'</div></div>':'')+'<canvas aria-hidden="true"></canvas>';
  if(o.hidden)avant=document.activeElement;if(undoOn()){annul=1;clearTimeout($('snack')._t)}o.hidden=false;void o.offsetWidth;o.classList.add('on');
  const q=s=>o.querySelector(s),nb=q('.bgn'),dit=v=>{nb.innerHTML='<b>'+v+'</b> <span>badge'+(v>1?'s':'')+' sur '+b.length+'</span>'},slot=k=>q('[data-s="'+b.findIndex(z=>z.k===k)+'"]'),J=q('.jkt');
  $('bdgOk').onclick=bdgClose;if($('bdgRe'))$('bdgRe').onclick=()=>{audioOn();bdgShow(keys,null,1,sous)};
  o.onkeydown=e=>{if(e.key==='Escape'){e.preventDefault();bdgClose()}else if(/^Tab$/.test(e.key)){const B=[...o.querySelectorAll('button')],i=B.indexOf(document.activeElement);e.preventDefault();B[(i+(e.shiftKey?B.length-1:1))%B.length].focus()}};
  J.onclick=e=>{const p=e.target.closest('[data-s]');if(p){const z=b[+p.dataset.s];nb.innerHTML='<b>'+esc(z.t)+'</b> <span>· '+(z.on?'débloqué':reste(z))+'</span>'}};
  o.tabIndex=-1;try{o.focus({preventScroll:true})}catch(e){}
  if(calme){dit(on.length);return}
  cv=q('canvas');cv.k=Math.min(2,devicePixelRatio||1);cv.width=innerWidth*cv.k;cv.height=innerHeight*cv.k;
  if(seul)un(o,x,c.l,on.length,ok,q,slot(x.k),J,dit);else tous(L,on.length,ok,slot,J,dit,q)}
/* un badge : il arrive en tournant, se laisse manipuler, puis la veste monte et il s'y accroche */
async function un(o,b,l,total,ok,q,s,J,dit){const c=q('.bgc'),inn=c.firstChild,tx=q('.bgt'),v=q('.bgv'),nb=q('.bgn');v.style.visibility='hidden';dit(total);nb.style.opacity=0;
  const H=innerHeight,cw=c.offsetWidth,cy=H*.36,bas=Math.max(0,Math.min(cy+cw*.62,H-tx.offsetHeight-110)-tx.getBoundingClientRect().top);
  an(q('.bgr'),[{opacity:0},{opacity:1}],{duration:700,delay:600});
  an(c,[{transform:'translate(-50%,-50%) translateY(70vh) scale(.35)'},{transform:'translate(-50%,-50%) translateY(-16px) scale(1.08)',offset:.72},{transform:'translate(-50%,-50%)'}],1150);
  glisse(inn,[[24,-1260],[0,0]],1250,freine);an(tx,[{opacity:0,transform:'translateY('+(bas+22)+'px)'},{opacity:1,transform:'translateY('+bas+'px)'}],{duration:420,delay:880});
  await wait(1080);if(!ok())return;const m=mid(c);eclat(m[0],m[1],34,l,9,.05,.02);ting();buzz(14);brille(c);doigt(c,inn);
  await wait(420);if(!ok())return;if(!c.tenu)glisse(inn,[[0,0],[5,-22],[-4,20],[0,0]],1500);
  await wait(1350);while(ok()&&c.tenu)await wait(150);if(!ok())return;
  v.style.visibility='';an(v,[{transform:'translateY(70vh)'},{transform:'none'}],{duration:620,easing:'cubic-bezier(.2,.9,.3,1.08)'});an(tx,[{opacity:1,transform:'translateY('+bas+'px)'},{opacity:0,transform:'translateY('+bas+'px)',offset:.3},{opacity:0,transform:'translateY(-14px)',offset:.31},{opacity:1,transform:'none'}],{duration:760,easing:'linear'});an(q('.bgr'),[{opacity:1},{opacity:.3}],500);
  an(c,[{transform:'translate(-50%,-50%)'},{transform:'translate(-50%,-50%) translateY(-20px) scale(.9)'}],420);
  await wait(660);if(!ok())return;const d=mid(s),X=d[0]-innerWidth/2,Y=d[1]-cy,k=s.offsetWidth/cw,R=getComputedStyle(s).getPropertyValue('--r'),B='translate(-50%,-50%) ';
  an(c,[{transform:B+'translate(0px,-20px) scale(.9) rotate(0deg)',easing:'cubic-bezier(.5,0,.6,1)'},{transform:B+'translate('+X*.7+'px,'+(Y*.45-46)+'px) scale(.62) rotate('+(X>0?14:-14)+'deg)',offset:.46,easing:'cubic-bezier(.4,0,.9,.5)'},{transform:B+'translate('+X+'px,'+Y+'px) scale('+k*1.9+') rotate('+R+')',offset:.86,easing:'cubic-bezier(.7,0,1,.6)'},{transform:B+'translate('+X+'px,'+Y+'px) scale('+k+') rotate('+R+')'}],560);
  await wait(560);if(!ok())return;c.remove();s.innerHTML=pinSvg(b,{br:1});s.style.zIndex=2;clac();buzz([10,30,18]);eclat(d[0],d[1],16,l,5,.16,.035);secoue(J);brille(s);
  const r='translate(-50%,-50%) rotate('+R+') scale(';an(s,[{transform:r+'.8)'},{transform:r+'1.7)'},{transform:r+'1.3)'}],420);an(nb,[{opacity:0,transform:'scale(.8)'},{opacity:1,transform:'none'}],280)}
const secoue=J=>J.animate([{transform:'none'},{transform:'translateY(3px) scale(1.012,.985) rotate(.7deg)'},{transform:'translateY(-1px) scale(.996,1.004) rotate(-.4deg)'},{transform:'none'}],320);
/* plusieurs d'un coup : ils tombent l'un après l'autre sur la veste, moins de 3 secondes en tout */
async function tous(L,total,ok,slot,J,dit,q){dit(total-L.length);an(q('.bgv'),[{transform:'translateY(70vh)'},{transform:'none'}],{duration:600,easing:'cubic-bezier(.2,.9,.3,1.08)'});an(q('.bgt'),[{opacity:0,transform:'translateY(-14px)'},{opacity:1,transform:'none'}],{duration:360,delay:150});
  await wait(760);const pas=Math.min(230,2400/L.length);
  for(let i=0;i<L.length;i++){if(!ok())return;const s=slot(L[i].k),R=getComputedStyle(s).getPropertyValue('--r'),r='translate(-50%,-50%) ';s.innerHTML=pinSvg(L[i]);s.style.zIndex=3;
    an(s,[{transform:r+'translateY(-3vh) rotate('+(i%2?60:-60)+'deg) scale(4.6)',opacity:0},{opacity:1,offset:.25},{transform:r+'rotate('+R+') scale(1)',opacity:1}],{duration:330,easing:'cubic-bezier(.6,0,.9,.7)'});
    setTimeout(()=>{if(!ok())return;const d=mid(s);s.style.zIndex='';clac();buzz(10);eclat(d[0],d[1],8,pinCol(L[i].f).l,4,.16,.04);if(i%2===0)secoue(J);dit(total-L.length+i+1)},325);await wait(pas)}}
