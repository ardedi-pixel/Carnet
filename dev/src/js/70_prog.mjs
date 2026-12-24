/* ===================== v9.3 : Progrès > Stats, une seule page courte =====================
   Demande de Diego (2026-12-23) : « c'est l'onglet le plus long et le moins bien fait, celui que j'utilise le moins, alors que
   c'est censé être le plus important ». Remplace 70_stats9.js, les panneaux de 70_stats6.js et la page de app.js :
   8 panneaux, 6,6 écrans, trois choix de période, deux fois les mêmes barres, un exercice à la fois dans une liste.
   Une seule période pour toute la page, puis, dans l'ordre des questions qu'on se pose :
   1. Évolution        : est-ce que je progresse, et sur quoi ? (une ligne par exercice ; toucher = sa fiche, 71_fiche.mjs)
   2. Records battus   : lesquels, quand ?
   3. Régularité       : combien par semaine, par rapport à l'objectif ? (séances, séries, temps ou volume : un seul graphique)
   4. Muscles          : séries par semaine et par groupe (77_ana.js)
   puis des lignes à ouvrir : lieux et types, récupération, EMOM / AMRAP / For Time, bilans, rapport.
   Faits observés seulement, jamais de conseil. Le filtre (lieu, type) ne touche que cette page. */
import { $, S, EXTRA, esc, fmtN, fmtDur, fmtKg, LOC, key, add, parse, monday, wkOf, pad, T, TK, arr, save, ico, ICO, unitL, dLong, dShort, isTimed, PL, TY, plN, tyN, okT, stk, sDur, sVol, plSets, pfRows, pfMain, pfTop, pfTxt, pfDelta, progList, grBars, grPoints, grSpark, anPanel, rcPanel, wodPanel, statSafe, openSheet, closeSheet, emptyArt, exSheet, trS } from './app'
if(!EXTRA.includes('db9p'))EXTRA.push('db9p');
Object.assign(ICO,{filter:'<path d="M4 6.5h16M7 12h10M10 17.5h4"/>'});
/* ---- période (une seule pour la page) et filtre ---- */
/* libellés avec espace insécable : le dictionnaire leur donne une version courte en anglais (« 3 mo ») ; le nom complet reste lu à voix haute */
const PER={'30':['1\u00a0mois',30,'du dernier mois','au mois d\'avant'],'91':['3\u00a0mois',91,'des 3 derniers mois','aux 3 mois d\'avant'],'182':['6\u00a0mois',182,'des 6 derniers mois','aux 6 mois d\'avant'],'365':['1\u00a0an',365,'de la dernière année','à l\'année d\'avant'],'0':['Tout',0]};
export function prPer(k){k=PER[k]?k:PER[S.db9p]?S.db9p:'91';const n=PER[k][1];return {k,n,cur:PER[k][2],bef:PER[k][3],from:n?key(add(T,-n+1)):'',pfrom:n?key(add(T,-2*n+1)):''}}
export function prSeg(k,at){return '<div class="mz8p" role="group" aria-label="Période">'+['30','91','182','365','0'].map(q=>'<button type="button" '+at+'="'+q+'" aria-pressed="'+(q===k)+'" aria-label="'+PER[q][0].replace('\u00a0',' ')+'">'+PER[q][0]+'</button>').join('')+'</div>'}
function prFilt(){return !!(S.fPl||S.fTy)}
export function prFiltTxt(){return [S.fPl?plN[S.fPl]:'',S.fTy?tyN[S.fTy]:''].filter(Boolean).join(' · ')}
const okF=s=>(!S.fPl||s.place===S.fPl)&&(!S.fTy||arr(s.types).includes(S.fTy));
export function prL(){return prFilt()?S.sessions.filter(okF):S.sessions}
export function prRows(x){return prFilt()?pfRows(x).filter(r=>okF(r.s)):pfRows(x)}
/* premier jour utile : le début de la période, ou la toute première séance si elle est plus récente (sinon un débutant de 3 semaines aurait une moyenne sur 3 mois) */
function first(L){return L.reduce((a,s)=>s.date<a?s.date:a,TK)}
const weeks=(a,b)=>Math.max(1,((parse(b)-parse(a))/864e5+1)/7);
/* ---- 1. évolution d'un exercice sur la période ----
   réf 'p' : meilleure série comparée à celle de la période d'avant ; 'f' : pas de période d'avant, les 3 dernières séances comparées à la première
   (la meilleure de toutes ne peut jamais être sous la première : elle disait « stable » sur une courbe qui baisse) ; '' : une seule séance */
export function prEvo(x,P,R,m){R=R||prRows(x);const C=P.n?R.filter(r=>r.d>=P.from):R;if(!C.length)return null;m=m||pfMain(x,C);const has=L=>L.filter(r=>(+r[m]||0)>0),c=has(C),a=P.n?has(R.filter(r=>r.d>=P.pfrom&&r.d<P.from)):[];if(!c.length)return null;
  const B=pfTop(m,c),e={x,m,C:c,B,n:C.length,d:C[C.length-1].d,ref:'',s:0,t:'nouveau'};
  if(a.length){e.A=pfTop(m,a);e.ref='p'}else if(c.length>1){e.A=pfTop(m,[c[0]]);e.d0=c[0].d;e.ref='f';e.B=pfTop(m,c.slice(1).slice(-3))}
  return e.A?Object.assign(e,pfDelta(m,x,e.A,e.B)):e}
let evF='',evAll=false;
const NEV=6;
function evo(P){const box=$('stE'),E=progList(prL()).map(x=>prEvo(x,P)).filter(Boolean).sort((a,b)=>b.n-a.n||(a.d<b.d?1:a.d>b.d?-1:0)),cp=E.filter(e=>e.ref==='p'),grp=k=>cp.filter(e=>e.s===k),has=cp.length>0;
  if(!has)evF='';const L=evF?grp(+evF):E,shown=evAll?L:L.slice(0,NEV);
  let h='<h2 class="t">Évolution</h2>';
  if(!E.length){const any=S.sessions.length&&progList(S.sessions).length;box.innerHTML=h+'<p class="st9n">'+(any?'Aucun exercice avec des chiffres sur cette période.':'Note tes séries (répétitions, charge ou durée) dans tes séances : chaque exercice aura ici sa courbe et son évolution.')+'</p>'+(any&&P.n?'<button type="button" class="btn ghost sm" data-st9="0">Voir tout l\'historique</button>':'');return}
  if(has)h+='<div class="st9k" role="group" aria-label="Filtrer les exercices">'+[[1,'en progrès'],[0,'stable'],[-1,'en baisse']].map(z=>{const n=grp(z[0]).length;return '<button type="button" data-evf="'+z[0]+'" aria-pressed="'+(evF===String(z[0]))+'"'+(n?'':' disabled')+'><b>'+n+'</b><span>'+(z[0]===0&&n>1?'stables':z[1])+'</span></button>'}).join('')+'</div>';
  h+='<p class="st9n">'+esc(has?'Meilleure série '+P.cur+', comparée '+P.bef+'.':'Meilleure série des 3 dernières séances, comparée à la première.')+'</p>'
    +'<div class="rw9">'+shown.map(e=>'<button type="button" class="rw9b" data-fx="'+esc(e.x)+'"><span class="rw9n"><b>'+esc(e.x)+'</b><small>'+esc(pfTxt(e.m,e.x,e.B))+'</small></span>'+grSpark(grPoints(e.C,r=>+r[e.m]||0,e.m==='as').P.map(p=>p.v),68,28)
      +'<span class="rw9d'+(e.s>0?' up':e.s<0?' dn':'')+'"><b>'+esc(e.t)+'</b>'+(has&&e.ref==='f'?'<small>'+esc('depuis le '+dShort(e.d0))+'</small>':'')+'</span>'+ico('chev')+'</button>').join('')+'</div>'
    +(L.length>NEV?'<button type="button" class="st9m" data-evm="1">'+(evAll?'Afficher moins':'Voir les '+L.length+' exercices')+'</button>':'');
  box.innerHTML=h}
/* ---- 2. records battus sur la période ---- */
function prRecs(P){const E=[];arr(S.recs).forEach(r=>{let m=0;arr(r.hist).slice().sort((a,b)=>a.d<b.d?-1:a.d>b.d?1:0).forEach((h,i)=>{const v=+h.v||0;if(i>0&&v>m&&h.d>=P.from)E.push({x:r.name,v,u:r.unit,d:h.d,p:m});if(v>m)m=v})});return E.sort((a,b)=>a.d<b.d?1:a.d>b.d?-1:0)}
function recs(P){const R=prRecs(P);$('stC').innerHTML='<div class="st9h"><h2 class="t">Records battus</h2>'+(R.length?'<b>'+R.length+'</b>':'')+'</div>'
  +(R.length?'<div class="rw9">'+R.slice(0,3).map(r=>'<button type="button" class="rw9b" data-fx="'+esc(r.x)+'"><span class="rw9n"><b>'+esc(r.x)+'</b><small>'+esc(dLong(r.d))+'</small></span><span class="rw9d"><b>'+esc(fmtN(r.v)+' '+unitL(r.u))+'</b>'+(r.p>0?'<small>'+esc('avant '+fmtN(r.p))+'</small>':'')+'</span>'+ico('chev')+'</button>').join('')+'</div>'
    :'<p class="st9n">Aucun record battu sur cette période.</p>')
  +(S.recs.length?'<button type="button" class="st9m" data-go="records">Tous tes records</button>':'')}
/* ---- 3. régularité : un seul graphique, quatre mesures ----
   barres par semaine jusqu'à 6 mois, par mois jusqu'à 2 ans et demi, puis par trimestre */
const RG=[['n','Séances'],['st','Séries'],['dur','Temps'],['vol','Volume']];
const nSets=s=>Object.values(s.perf||{}).reduce((a,p)=>a+(Array.isArray(p.sets)&&p.sets.length?plSets(p).filter(z=>+z.r||+z.kg||+z.sec).length:+p.s||0),0);
const RGV={n:()=>1,st:nSets,dur:sDur,vol:sVol};
const big=v=>v>=1000?fmtN(v/1000)+' t':Math.round(v)+' kg';
function rgTxt(m,v){return m==='dur'?fmtDur(v):m==='vol'?big(v):m==='n'?fmtN(v)+' séance'+(v>=2?'s':''):fmtN(Math.round(v))+' série'+(v>=2?'s':'')}
function prBuckets(L,from,m){const f=RGV[m],days=(parse(TK)-parse(from))/864e5+1,g=days<=190?'w':days<=930?'m':'q',B=[],M=new Map(),loc=LOC(),D=parse(from);let d=g==='w'?monday(D):new Date(D.getFullYear(),g==='m'?D.getMonth():Math.floor(D.getMonth()/3)*3,1);
  const id=k=>g==='w'?wkOf(k):g==='m'?k.slice(0,7):k.slice(0,4)+'-'+Math.floor((+k.slice(5,7)-1)/3),mo=(z,y)=>z.toLocaleDateString(loc,y?{month:'long',year:'numeric'}:{month:'short'});
  for(let i=0;i<400&&key(d)<=TK;i++){const k=id(key(d)),nx=g==='w'?add(d,7):new Date(d.getFullYear(),d.getMonth()+(g==='m'?1:3),1),now=key(nx)>TK,b={k,v:0,cur:now,
      b:g==='w'?(now?'cette semaine':'semaine du '+dLong(key(d))):g==='m'?(now?'ce mois-ci':mo(d,1)):mo(d)+' – '+mo(add(nx,-1),1),
      l:g==='w'?(days<=63?dShort(key(d)):d.getDate()<=7?mo(d):''):g==='m'?mo(d):d.getMonth()===0||!i?String(d.getFullYear()):''};B.push(b);M.set(k,b);d=nx}
  L.forEach(s=>{if(s.date<from||s.date>TK)return;const b=M.get(id(s.date));if(b)b.v+=f(s)});return {g,B}}
function reg(P){const box=$('stR'),L=prL(),m=RGV[S.evo]?S.evo:'n',f0=first(L),from=P.n&&P.from>f0?P.from:f0,sum=(a,b)=>L.reduce((t,s)=>s.date>=a&&s.date<=b?t+RGV[m](s):t,0),tot=sum(from,TK),av=tot/weeks(from,TK);
  let h='<h2 class="t">Régularité</h2>',cmp='';
  if(P.n&&f0<P.from){const a=f0>P.pfrom?f0:P.pfrom,e=key(add(parse(P.from),-1)),w=((parse(e)-parse(a))/864e5+1)/7;if(w>=2){const p=sum(a,e)/w,d=av-p,q=m==='n'?Math.round(d*10)/10:Math.round(d);cmp=p||tot?(q?'<em class="'+(q>0?'up':'dn')+'">'+esc((q>0?'+':'−')+(m==='dur'?fmtDur(Math.abs(q)):m==='vol'?big(Math.abs(q)):fmtN(Math.abs(q)))+' par rapport '+P.bef)+'</em>':'<em>pareil qu\'avant</em>'):''}}
  h+='<p class="st9b"><b>'+esc(m==='n'?fmtN(Math.round(av*10)/10):m==='st'?fmtN(Math.round(av)):rgTxt(m,av))+'</b><span>'+esc(m==='n'?'séance'+(av>=1.95?'s':'')+' par semaine':m==='st'?'série'+(av>=1.5?'s':'')+' par semaine':'par semaine')+'</span>'+cmp+'</p>'
    +'<div class="mz8m" role="group" aria-label="Mesure">'+RG.map(z=>'<button type="button" data-evo="'+z[0]+'" aria-pressed="'+(z[0]===m)+'">'+z[1]+'</button>').join('')+'</div>';
  if(!tot){box.innerHTML=h+'<p class="st9n">'+(m==='dur'?'Indique la durée de tes séances pour voir ton temps d\'entraînement.':m==='vol'?'Note séries × répétitions × kg dans tes séances pour voir le volume.':m==='st'?'Note tes séries dans tes séances pour les compter ici.':'Aucune séance sur cette période.')+'</p>';return}
  const {g,B}=prBuckets(L,from,m),goal=m==='n'&&g==='w',full=B.filter(b=>!b.cur||b.v>=S.goal),hit=full.filter(b=>b.v>=S.goal).length;
  box.innerHTML=h+'<div id="stRc"></div>'+(goal&&full.length>1?'<p class="st9n"><i class="gr9k"></i>'+esc('Objectif de '+S.goal+' atteint '+hit+' semaine'+(hit>1?'s':'')+' sur '+full.length+'.')+'</p>':'');
  grBars('stRc',B.map(b=>({v:b.v,l:b.l,b:b.b,a:b.v?rgTxt(m,b.v):m==='n'?'aucune séance':m==='st'?'aucune série':'rien de noté',hi:goal?b.v>=S.goal:true})),{h:170,lab:RG.find(z=>z[0]===m)[1],fmt:v=>m==='dur'?fmtDur(v):m==='vol'?big(v):fmtN(v),
    ax:m==='dur'?v=>v?fmtN(v/60)+' h':'0':m==='vol'?v=>v?big(v):'0':undefined,int:m==='n'||m==='st',steps:m==='dur'?[15,30,60,120,180,300,600,1200,3000,6000]:undefined,goal:goal?{v:S.goal}:null})}
/* ---- lieux et types : une ligne par lieu, une par type ---- */
function places(P){const L=prL().filter(s=>!P.n||s.date>=P.from),p={},t={};L.forEach(s=>{p[s.place]=(p[s.place]||0)+1;arr(s.types).filter(okT).forEach(k=>t[k]=(t[k]||0)+1)});
  const A=PL.filter(z=>p[z[0]]).sort((a,b)=>p[b[0]]-p[a[0]]),B=TY.filter(z=>t[z[0]]).sort((a,b)=>t[b[0]]-t[a[0]]),n=L.length,D=$('stT');D.hidden=!A.length;if(!A.length)return;
  const row=(lab,v)=>'<li><span>'+lab+'</span><i><i style="width:'+(v/n*100).toFixed(1)+'%"></i></i><b>'+v+'</b></li>';
  $('stTs').textContent=trS(plN[A[0][0]])+' '+Math.round(p[A[0][0]]/n*100)+' %';
  $('stTb').innerHTML='<h5 class="h5">Séances par lieu</h5><ul class="mu9l">'+A.map(z=>row(esc(z[1]),p[z[0]])).join('')+'</ul>'+(B.length?'<h5 class="h5">Séances par type</h5><ul class="mu9l">'+B.map(z=>row(esc(z[1].replace(/ \(.*\)/,'')),t[z[0]])).join('')+'</ul><p class="st9n">Une séance peut avoir plusieurs types.</p>':'')}
/* ---- barre du haut et page ---- */
function top(P){const on=prFilt();$('stP').innerHTML=prSeg(P.k,'data-st9')+'<button type="button" class="ib st9f'+(on?' on':'')+'" data-stf="open" aria-label="Filtrer par lieu ou par type">'+ico('filter')+'</button>'
  +(on?'<p class="st9t"><span>Filtre</span> <b>'+esc(prFiltTxt())+'</b><button type="button" class="lnk" data-stf="0">Tout afficher</button></p>':'')}
export function renderStatsPage(){const v=$('vGr');if(!v)return;const P=prPer(),none=!S.sessions.length&&!S.recs.length;v.classList.toggle('none',none);const e=$('stN');e.hidden=!none;
  if(none){e.innerHTML=emptyArt('Rien à montrer pour l\'instant','Note une séance avec tes séries : ta progression apparaîtra ici.','idle')+'<button type="button" class="btn" data-go="note">Noter une séance</button>';return}
  [top,evo,recs,reg].forEach(f=>statSafe(f,P));statSafe(()=>anPanel(P,prL()));statSafe(places,P);statSafe(rcPanel);statSafe(()=>wodPanel(prL()))}
/* après un changement de données fait depuis une feuille (record, objectif, surcharge) : la page affichée derrière */
export function prRefresh(){if(!$('vGr').hidden)renderStatsPage()}
function filt(){const ch=(L,v,at)=>'<div class="chips">'+[['','Tous']].concat(L).map(z=>'<button type="button" class="chip" '+at+'="'+z[0]+'" aria-pressed="'+(v===z[0])+'">'+esc(z[1])+'</button>').join('')+'</div>';
  openSheet('<h2 class="t">Filtrer les stats</h2><h5>Lieu</h5>'+ch(PL,S.fPl,'data-fpl')+'<h5>Type de séance</h5>'+ch(TY.map(t=>[t[0],t[1]]),S.fTy,'data-fty')+'<p class="note">Le filtre ne change que cette page.</p><div class="acts">'+(prFilt()?'<button type="button" class="btn ghost" data-stf="0">Tout afficher</button>':'')+'<button type="button" class="btn" data-stf="ok">Voir</button></div>')}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-st9],[data-evf],[data-evm],[data-evo],[data-stf],[data-fpl],[data-fty],[data-fx]');if(!b)return;const d=b.dataset;
  if(d.fx!==undefined){exSheet(d.fx,{flt:prFilt()&&!$('vGr').hidden&&!!b.closest('#vGr')});return}
  if(d.st9!==undefined){S.db9p=d.st9;save();evF='';renderStatsPage();return}
  if(d.evf!==undefined){evF=evF===d.evf?'':d.evf;evAll=false;evo(prPer());const q=document.querySelector('[data-evf="'+d.evf+'"]');if(q)q.focus();return}
  if(d.evm!==undefined){evAll=!evAll;evo(prPer());if(!evAll)$('stE').scrollIntoView({block:'nearest'});return}
  if(d.evo!==undefined){S.evo=d.evo;save();reg(prPer());return}
  if(d.fpl!==undefined||d.fty!==undefined){if(d.fpl!==undefined)S.fPl=d.fpl;else S.fTy=d.fty;save();renderStatsPage();filt();return}
  if(d.stf==='open'){filt();return}
  if(d.stf==='0'){S.fPl='';S.fTy='';save();closeSheet();renderStatsPage();return}
  if(d.stf==='ok')closeSheet()});
