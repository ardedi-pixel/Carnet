/* ===================== v9.2.1 : dicter sa séance (demande du propriétaire, 2026-12-23) =====================
   « J'ai fait 4 séries de 12 dips à 10 kilos, ensuite tractions 8, 8 et 7 » : les exercices, dans l'ordre, avec leurs séries.
   - Écoute : service vocal du téléphone (SpeechRecognition). S'il manque ou refuse (certaines versions d'iPhone, appli
     installée), le même champ se remplit avec le micro du clavier ou au clavier. Carnet n'enregistre aucun son.
   - Compréhension (voxParse) : faite ici, sur le téléphone, sans serveur. Rien n'est inventé : un nombre non compris n'est pas ajouté.
   - Aperçu avant l'ajout ; un exercice absent de la liste est marqué « nouveau » et créé seulement à l'ajout ; « Annuler » remet tout. */
/* module isolé : seuls les noms exportés sont visibles ailleurs */
import { S, $, esc, ico, norm, allEx, addExercise, exOf, isTimed, lbTy, trS, form, drawForm, openSheet, closeSheet, snack, toast, clone, save, perfSets, numL, noMax, s9FmOut, s9FmTxt, s9PyFrom, s9Has, PLAT, LOC, VX_CAT, VX_QUAL, VX_STOP, VX_LINK } from './app'
const U1={zero:0,deux:2,trois:3,quatre:4,cinq:5,six:6,sept:7,huit:8,neuf:9,dix:10,onze:11,douze:12,treize:13,quatorze:14,quinze:15,seize:16,two:2,three:3,four:4,five:5,seven:7,eight:8,nine:9,ten:10,eleven:11,twelve:12,thirteen:13,fourteen:14,fifteen:15,sixteen:16,seventeen:17,eighteen:18,nineteen:19};
const U10={vingt:20,vingts:20,trente:30,quarante:40,cinquante:50,soixante:60,septante:70,huitante:80,octante:80,nonante:90,twenty:20,thirty:30,forty:40,fifty:50,sixty:60,seventy:70,eighty:80,ninety:90};
const UNI=[['kg',/^(kg|kgs|kilo|kilos|kilogrammes?|kilograms?)$/],['rep',/^(reps?|repets?|repetitions?|repetes?)$/],['set',/^(series?|sets?)$/],['rnd',/^(tours?|rounds?|circuits?)$/],['x',/^(x|fois|times)$/],['sec',/^(s|secs?|secondes?|seconds?)$/],['min',/^(min|mins|mn|minutes?)$/],['km',/^(km|kms|kilometres?|kilometers?)$/]];
const KW=[['emom',/^(emom|emome|emoms|imom|immom|aimom|hemom|ehmom)$/],['pyr',/^(pyramides?|pyramids?|pyramidal|pyramidale)$/],['max',/^(max|maxi|maximum|maxs)$/],['rest',/^(repos|rest|recup|recuperation|pause)$/],['tot',/^(total|tout|totales?)$/],['vide',/^(vide)$/],['rir',/^(rir|reserve)$/],['rpe',/^(rpe)$/],['dn',/^(descendante?|descente|degressive?)$/],['up',/^(montante?)$/]];
const SEPW=/^(et|puis|ensuite|apres|enfin|and|then|next|after|finally)$/;
const sg=w=>w.length>3&&/[^s]s$/.test(w)?w.slice(0,-1):w;
const keyOf=s=>norm(s).replace(/[^a-z0-9]+/g,' ').trim().split(' ').map(sg).join(' ');
function lev(a,b,mx){if(Math.abs(a.length-b.length)>mx)return mx+1;let p=Array.from({length:b.length+1},(_,i)=>i);for(let i=1;i<=a.length;i++){const q=[i];for(let j=1;j<=b.length;j++)q[j]=Math.min(p[j]+1,q[j-1]+1,p[j-1]+(a[i-1]===b[j-1]?0:1));p=q}return p[b.length]}
/* façons de dire -> exercice : ceux de la personne d'abord, sinon le nom courant (créé à l'ajout) */
function index(){const all=allEx(),byK=new Map(all.map(x=>[keyOf(x),x])),M=new Map();
  VX_CAT.forEach(c=>{const ks=c.map(keyOf),own=ks.slice(0,2).map(k=>byK.get(k)).find(Boolean)||ks.slice(2).map(k=>byK.get(k)).find(Boolean),x=own||(S.lang==='en'?c[1]:c[0]);ks.forEach(k=>{if(!M.has(k))M.set(k,{x,neu:!own})})});
  all.forEach(x=>{M.set(keyOf(x),{x,neu:false});const t=keyOf(trS(x));if(!M.has(t))M.set(t,{x,neu:false})});
  return [...M].filter(e=>e[0]).map(([k,v])=>({k,w:k.split(' '),x:v.x,neu:v.neu})).sort((a,b)=>b.w.length-a.w.length||b.k.length-a.k.length)}
/* texte -> mots (écriture d'origine gardée pour nommer un nouvel exercice), nombres écrits en lettres compris */
function words(text){const raw=String(text||'').replace(/[’`´]/g,"'").replace(/(\d)\s*'\s*(\d\d)\b/g,(m,a,b)=>a+' min '+b+' s').replace(/(\p{L})-(?=\p{L})/gu,'$1 ').match(/\d+(?:[.,]\d+)?|\p{L}+|[^\s\p{L}\d]|\n/gu)||[],T=[];
  raw.forEach((o,i)=>{if(/^\d/.test(o)){if(/[.,]/.test(o)){const nx=norm(raw[i+1]||'');if(/^(kg|kgs|kilos?|kilogrammes?|km|kms|kilometres?|min|mn|minutes?)$/.test(nx)){T.push({n:parseFloat(o.replace(',','.')),o});return}o.split(/[.,]/).forEach((v,j)=>{if(j)T.push({sep:1});T.push({n:+v,o:v})});return}T.push({n:+o,o});return}
    if(/^\p{L}/u.test(o)){T.push({w:norm(o),o});return}
    if(/[,.;!?\n/]/.test(o))T.push({sep:1});else if(o==='×'||o==='*')T.push({w:'x',o});else if(o==='@')T.push({w:'a',o:'à'});else if(o==='+'&&!/^\d/.test(raw[i+1]||''))T.push({sep:1})});
  const R=[],hun=t=>{const p=R[R.length-1];if(p&&p.c&&t.n<100){p.n+=t.n;p.o+=' '+t.o;p.c=0}else R.push(t)}; /* « cent vingt » = 120 */
  for(let i=0;i<T.length;i++){const t=T[i],w=t.w;if(w===undefined){R.push(t);continue}const nx=j=>T[i+j]&&T[i+j].w;
    if(/^(un|une|one|a)$/.test(w)&&t.o!=='à'&&nx(1)&&UNI.some(u=>u[0]!=='kg'&&u[0]!=='km'&&nx(1).length>1&&u[1].test(nx(1)))){R.push({n:1,o:t.o});continue}
    if(U1[w]===undefined&&U10[w]===undefined&&!/^(cents?|hundred)$/.test(w)){R.push(t);continue}
    let v,j=1;if(w==='quatre'&&/^vingts?$/.test(nx(1)||'')){v=80;j=2}else if(/^(cents?|hundred)$/.test(w))v=100;else v=U1[w]!==undefined?U1[w]:U10[w];
    if(v===10&&w==='dix'&&/^(sept|huit|neuf)$/.test(nx(1)||'')){v+=U1[nx(1)];j++}
    else if(v>=20){let k=j;if(nx(k)==='et'&&/^(un|une|onze)$/.test(nx(k+1)||''))k++;const q=nx(k),u=q&&(U1[q]!==undefined?U1[q]:/^(un|une|one)$/.test(q)&&(k>j||q==='one')?1:undefined);
      if(u!==undefined&&u>0&&(u<10||((v===60||v===80)&&u<17))){v+=u;j=k+1;if((v===70||v===90)&&w!=='septante'&&/^(sept|huit|neuf)$/.test(nx(j)||'')){v+=U1[nx(j)];j++}}}
    if(v===100){const p=R[R.length-1];if(p&&p.n>1&&p.n<10&&T[i-1]&&T[i-1].w){p.n*=100;p.c=1}else R.push({n:100,o:t.o,c:1})}else hun({n:v,o:T.slice(i,i+j).map(q=>q.o).join(' ')});i+=j-1}
  return R}
/* mots -> jetons : exercices reconnus, unités, mots-clés, noms inconnus */
const LEST=/^(lest(e|ee|es|ees)?|weighted)$/;
function tokens(text){const T=words(text),IX=index(),used=new Array(T.length).fill(null),W=i=>T[i]&&T[i].w!==undefined?sg(T[i].w):null;
  const put=(i,len,e,fz)=>{for(let k=0;k<len;k++)used[i+k]=k?0:{e,len,fz}},free=(i,len)=>{for(let k=0;k<len;k++)if(W(i+k)===null||used[i+k]!==null)return false;return true};
  IX.forEach(e=>{for(let i=0;i+e.w.length<=T.length;i++)if(free(i,e.w.length)&&e.w.every((w,k)=>W(i+k)===w))put(i,e.w.length,e)});
  const plain=w=>VX_STOP.has(w)||SEPW.test(w)||UNI.some(u=>u[1].test(w))||KW.some(k=>k[1].test(w));
  /* faute d'écoute légère : « tracsion », « bulgarre »… */
  for(let len=3;len>0;len--)for(let i=0;i+len<=T.length;i++){if(!free(i,len)||plain(T[i].w)||plain(T[i+len-1].w))continue;const s=Array.from({length:len},(_,k)=>W(i+k)).join(' '),mx=s.length>=9?2:s.length>=5?1:0;if(!mx)continue;let b=null,bd=mx+1;IX.forEach(e=>{if(e.w.length!==len||e.k.length<5||e.k[0]!==s[0])return;const d=lev(s,e.k,mx);if(d<bd){bd=d;b=e}});if(b)put(i,len,b,1)}
  const O=[],name=(a,b)=>{const s=T.slice(a,b).map(t=>t.o).join(' ').replace(/\b([ldLD]) (?=\p{L})/gu,"$1'");return s[0].toUpperCase()+s.slice(1)};
  /* « lestées », dit avant ou après le nom : « à 20 » est une charge, pas une fourchette (v9.3 ; avant, les 20 kg étaient perdus sans le dire) */
  let le=0;const lest=()=>{for(let k=O.length;k--&&O[k].t!=='sep';)if(/^(ex|run)$/.test(O[k].t)){O[k].le=1;return}le=1},nom=o=>{O.push(le?Object.assign(o,{le}):o);le=0};
  for(let i=0;i<T.length;i++){const t=T[i];
    if(t.sep){O.push({t:'sep'});continue}if(t.n!==undefined){O.push({t:'n',v:t.n});continue}
    if(used[i]){const u=used[i];let j=i+u.len,end=j;if(!u.fz)while(j<T.length&&W(j)!==null&&used[j]===null&&(VX_QUAL.has(W(j))||(VX_LINK.has(T[j].w)&&W(j+1)!==null&&used[j+1]===null&&(VX_QUAL.has(W(j+1))||(VX_LINK.has(T[j+1].w)&&VX_QUAL.has(W(j+2)))))))  {j++;if(VX_QUAL.has(W(j-1)))end=j}
      if(end>i+u.len){const nm=name(i,end),ex=allEx().find(x=>keyOf(x)===keyOf(nm));nom(ex?{t:'ex',x:ex,neu:false}:{t:'ex',x:nm,neu:true,alt:u.e.x});i=end-1}else{nom({t:'ex',x:u.e.x,neu:u.e.neu});i+=u.len-1}continue}
    const w=t.w,p=T[i-1],un=UNI.find(u=>u[1].test(w)),kw=KW.find(k=>k[1].test(w));
    if(w==='toutes'&&W(i+1)==='les'&&/^minutes?$/.test(T[i+2]&&T[i+2].w||'')){O.push({t:'emom'});i+=2;continue}
    if(w==='et'&&/^demie?$/.test(T[i+1]&&T[i+1].w||'')){const l=O[O.length-1],q=O[O.length-2];if(l&&q&&q.t==='n'&&(l.t==='kg'||l.t==='min'))q.v+=.5;i++;continue}
    if(w==='et'&&O.length&&O[O.length-1].t==='min'&&T[i+1]&&T[i+1].n!==undefined)continue;
    if(w==='par'&&p&&p.n!==undefined&&T[i+1]&&T[i+1].n!==undefined){O.push({t:'x'});continue}
    if((w==='par'||w==='per'||w==='chaque'||w==='each')&&T[i+1]&&T[i+1].w){if(!/^min/.test(T[i+1].w)&&!used[i+1])i++;else if(/^min/.test(T[i+1].w)){O.push({t:'pm'});i++}continue}
    if(un&&(un[0]!=='sec'||w!=='s'||(p&&p.n!==undefined))){O.push({t:un[0]});continue}if(kw){O.push({t:kw[0]});continue}
    if(SEPW.test(w)){O.push({t:'sep'});continue}
    if((t.o==='à'||w==='avec'||w==='at'||w==='with'||w==='a'||w==='de')&&T[i+1]&&T[i+1].n!==undefined){if(w!=='de')O.push({t:'a'});continue}
    if(LEST.test(w)){lest();continue}if(VX_STOP.has(w))continue;
    /* nom inconnu : mots qui se suivent, petits mots de liaison compris */
    let j=i+1;while(j<T.length&&W(j)!==null&&used[j]===null&&!SEPW.test(T[j].w)&&!KW.some(k=>k[1].test(T[j].w))&&!UNI.some(u=>u[1].test(T[j].w))&&(!VX_STOP.has(T[j].w)||(VX_LINK.has(T[j].w)&&W(j+1)!==null&&used[j+1]===null&&(!VX_STOP.has(T[j+1].w)||VX_LINK.has(T[j+1].w)))))j++;
    while(j>i+1&&VX_STOP.has(T[j-1].w))j--;const nb=T.slice(i,j).filter(q=>!VX_STOP.has(q.w));if(nb.length<=5&&nb.some(q=>q.w.length>=3))O.push({t:'run',x:name(i,j),art:/^(du|des)$/.test(p&&p.w||'')?2:/^(la|les|l)$/.test(p&&p.w||'')?1:0});i=j-1}
  /* temps de repos : jamais des séries */
  for(let i=0;i<O.length;i++)if(O[i].t==='rest'){const tm=k=>O[k]&&O[k].t==='n'&&O[k+1]&&(O[k+1].t==='min'||O[k+1].t==='sec');let a=i,n=1;if(tm(i+1)){n=3;if(O[i+3]&&O[i+3].t==='n'&&(O[i+2].t==='min'))n=O[i+4]&&O[i+4].t==='sec'?5:4}else if(tm(i-2)){a=i-2;n=3;if(tm(i-4)){a=i-4;n=5}}else if(tm(i-3)&&O[i-1].t==='n'){a=i-3;n=4}O.splice(a,n);i=a-1}
  return O.filter((t,i)=>t.t!=='set'||(O[i-1]&&O[i-1].t==='n'))}
/* « 887 » ou « 121210 » collés par la dictée -> 8 8 7 ; 12 12 10 */
function glued(v){const s=String(v);if(v<200||!/^\d+$/.test(s))return [v];if(s.length%2===0&&s.length>=4){const P=s.match(/../g).map(Number);if(P.every(q=>q>=10&&q<=30))return P}if(/^[1-9]{3,6}$/.test(s))return s.split('').map(Number);return v<=1000?[v]:[]}
/* jetons d'un exercice -> séries */
function sets(N,x,tm,le){const o={sets:[],fm:'',note:[]},has=k=>N.some(t=>t.t===k),nums=N.filter(t=>t.t==='n').map(t=>t.v);
  if(has('emom')&&!tm){const e={};N.forEach((t,i)=>{if(t.t!=='n')return;const q=N[i+1]?N[i+1].t:'';if(q==='min'&&!e.n)e.n=t.v;else if(q==='kg')e.kg=t.v;else if(q==='set'||q==='x'){if(!e.n)e.n=t.v}else if(N.slice(i+1,i+4).some(z=>z.t==='tot')||t.v>30)e.tot=t.v;else if(e.rpm===undefined)e.rpm=t.v});if(e.n||e.rpm||e.tot)return {fm:'emom',em:e,sets:[],note:[]}}
  if(has('pyr')&&!tm&&nums.length){const p={},k=N.findIndex((t,i)=>t.t==='n'&&N[i+1]&&N[i+1].t==='kg'),V=N.filter((t,i)=>t.t==='n'&&i!==k).map(t=>t.v).filter(v=>v>0&&v<=100);if(k>=0)p.kg=N[k].v;
    if(V.length>3)Object.assign(p,s9PyFrom(V));else if(V.length){p.a=V.length>1?Math.min(V[0],V[1]):1;p.b=Math.max(...V);p.st=1;p.sh=has('dn')||(V.length===2&&V[0]>V[1])?'d':has('up')?'u':'ud'}if(p.b)return {fm:'pyr',py:p,sets:[],note:[]}}
  const G=[];let g=null;const nw=()=>{g={s:0,v:[],kg:null,x:0};G.push(g);return g},anyKg=le||has('kg')||lbTy(x)==='charge'||norm(x).split(' ').some(w=>LEST.test(w)),val=(z)=>{if(!g||g.x)nw();if(g.kg!==null&&z.kg===undefined)z.kg=g.kg;g.v.push(z)},wgt=k=>{if(!(k>=0&&k<=600))return;const L=g?g.v.filter(z=>z.kg===undefined):[];if(L.length)L.forEach(z=>{z.kg=k});else if(!g||g.v.length){nw();g.kg=k}else g.kg=k};
  for(let i=0;i<N.length;i++){const t=N[i],q=N[i+1]||{t:''},r=N[i+2]||{t:''};
    if(t.t==='vide'){wgt(0);continue}
    if(t.t==='rir'||t.t==='rpe'){if(q.t==='n'){const v=q.v;G.forEach(h=>h.v.forEach(z=>{if(z.rir===undefined&&z.rpe===undefined&&(t.t==='rir'?v<=10:v>=1&&v<=10))z[t.t]=v}));i++}continue}
    if(t.t==='a'&&q.t==='n'){ /* « à 60, 65 et 70 kilos » : une charge par série ; « 8 à 10 » : une fourchette, on garde le premier nombre */
      const L=[];let j=i+1;while(N[j]&&(N[j].t==='n'||(N[j].t==='sep'&&N[j+1]&&N[j+1].t==='n'))){if(N[j].t==='n')L.push(N[j].v);j++}
      if(N[j]&&N[j].t==='kg'&&L.length>1&&g&&((g.s===L.length&&g.v.length===1)||g.v.length===L.length)){if(g.v.length===1){const b=g.v[0];g.v=L.map(k=>Object.assign({},b,{kg:k}));g.s=0;g.x=1}else g.v.forEach((z,k)=>{z.kg=L[k]});i=j;continue}
      if(r.t==='kg'){wgt(q.v);i+=2;continue}if(!/^(rep|sec|min|set|x|km)$/.test(r.t)&&g&&g.v.length&&anyKg){wgt(q.v);i++;continue}
      if(g&&g.v.length&&(r.t==='rep'||r.t===''||r.t==='sep'||r.t==='a')){i+=r.t==='rep'?2:1;continue}continue}
    if(t.t!=='n')continue;
    if(q.t==='rir'&&r.t!=='n'){G.forEach(h=>h.v.forEach(z=>{if(z.rir===undefined&&t.v<=10)z.rir=t.v}));i++;continue}
    if(q.t==='kg'){wgt(t.v);i++;continue}if(q.t==='km'){o.note.push(numL(t.v)+' km');i++;continue}
    if(q.t==='set'||(q.t==='x'&&r.t!=='n')){if(g&&g.v.length===1&&!g.s&&!g.x&&!(r.t==='n'||(r.t==='sep'&&N[i+3]&&N[i+3].t==='n')))g.s=t.v;else{const k=g&&!g.v.length&&!g.s?g.kg:null;if(!(g&&!g.v.length&&!g.s))nw();g.s=t.v;if(k!==null)g.kg=k}i++;continue}
    if(q.t==='x'){const k=g&&!g.v.length&&!g.s?g.kg:null;if(!(g&&!g.v.length&&!g.s))nw();g.s=t.v;if(k!==null)g.kg=k;i++;continue}
    if(q.t==='min'){let s=t.v*60;i++;if(N[i+1]&&N[i+1].t==='n'&&(N[i+2]&&N[i+2].t==='sec'||(N[i+1].v>=5&&N[i+1].v<60&&(!N[i+2]||N[i+2].t==='sep')))){s+=N[i+1].v;i+=N[i+2]&&N[i+2].t==='sec'?2:1}val({sec:Math.round(s)});continue}
    if(q.t==='sec'){val({sec:t.v});i++;continue}
    const L=q.t==='rep'?[t.v]:glued(t.v);L.filter(v=>v>0&&v<=(tm?7200:1000)).forEach(v=>val(tm&&q.t!=='rep'?{sec:v}:{r:v}));if(q.t==='rep')i++}
  G.forEach(h=>{const n=Math.min(30,Math.max(0,Math.round(h.s||0)));if(n&&h.v.length===1)for(let k=0;k<n;k++)o.sets.push(Object.assign({},h.v[0]));else if(n&&!h.v.length)for(let k=0;k<n;k++)o.sets.push(h.kg!==null?{kg:h.kg}:{});else h.v.forEach(z=>o.sets.push(z))});
  o.sets=o.sets.slice(0,60);o.sets.forEach(z=>{if(!(z.kg>0))delete z.kg});if(has('max')&&o.sets.length===1&&!tm)o.fm='max';return o}
/* phrase -> [{x, neu, on, alt, sets, fm, em, py, n}] dans l'ordre dit */
export function voxParse(text){const O=tokens(text),L=[];let rnd=0;for(let i=1;i<O.length;i++)if(O[i].t==='rnd'){if(O[i-1].t==='n'){rnd=O[i-1].v;O.splice(--i,2)}else O.splice(i,1);i--} /* « 5 tours de 10 tractions et 20 pompes » : chaque exercice, 5 fois */
  let cur=null,pend=[],ch=[];const mk=t=>{cur={x:t.x,neu:t.t==='run'||!!t.neu,alt:t.alt||'',run:t.t==='run',art:t.art,le:t.le,N:pend};pend=[];L.push(cur);return cur};
  const isN=t=>!/^(ex|run|sep)$/.test(t.t),give=(e,A)=>{if(A.length){if(e.N.length)e.N.push({t:'sep'});e.N.push(...A)}};
  const flush=()=>{if(!ch.length)return;let A=ch;ch=[];if(A.some(t=>t.t==='ex')){ /* mot inconnu à côté d'un exercice connu : gardé seulement s'il a ses propres nombres */
      const nf=isN(A[0])&&A.some(t=>t.t==='n');A=A.filter((t,i)=>{if(t.t!=='run')return true;const b=A[i-1],a=A[i+1],pe=A.slice(0,i).some(q=>q.t==='ex'||q.t==='run');const nx=A.slice(i+1).findIndex(q=>!isN(q));return nf?!!b&&isN(b)&&((pe&&A.slice(0,i).reverse().findIndex(q=>q.t==='ex')>1)||(!pe&&!!a&&a.t==='n'&&nx>1)):!!a&&a.t==='n'&&(!b||isN(b))&&isN(A[A.length-1])})}
    const Es=A.map((t,i)=>isN(t)?-1:i).filter(i=>i>=0);
    if(!Es.length){if(cur)give(cur,A);else{if(pend.length)pend.push({t:'sep'});pend.push(...A)}return}
    const lead=A.slice(0,Es[0]),btw=k=>A.slice(Es[k]+1,k+1<Es.length?Es[k+1]:A.length),reps=B=>B.some((t,i)=>t.t==='n'&&!(B[i+1]&&/^(kg|km|rir)$/.test(B[i+1].t)));
    if(!lead.some(t=>t.t==='n')){Es.forEach((p,k)=>{const e=mk(A[p]);if(!k)give(e,lead);give(e,btw(k))});return}
    let nx=lead;if(cur&&lead.every(t=>t.t==='n')&&reps(btw(0))){give(cur,lead);nx=[]}
    Es.forEach((p,k)=>{const e=mk(A[p]);give(e,nx);let B=btw(k);nx=[];if(k+1<Es.length){const i=B.findIndex(t=>t.t==='kg'),c=i>=0&&i<=2?i+1:0;nx=B.slice(c);B=B.slice(0,c)}give(e,B)})};
  O.forEach(t=>{if(t.t==='sep')flush();else ch.push(t)});flush();
  const R=[];L.forEach(e=>{const num=e.N.some(t=>t.t==='n'),anyS=e.N.some(t=>t.t==='sec'||t.t==='min')&&!e.N.some(t=>t.t==='rep'||t.t==='emom'),tm=isTimed(e.x)||(e.neu&&anyS),q=sets(e.N,e.x,tm,e.le),it={x:e.x,neu:e.neu,alt:e.alt,on:(!e.run||num||e.art===2)&&!/^(echauffement|warm)/.test(keyOf(e.x)),ig:e.run&&!num&&!e.art,tm:tm?1:0,sets:q.sets,fm:q.fm,n:''};if(q.em)it.em=q.em;if(q.py)it.py=q.py;
    if(!tm){const s=it.sets.filter(z=>z.sec&&!z.r);if(s.length){q.note.push([...new Set(s.map(z=>z.sec%60?z.sec+' s':z.sec/60+' min'))].join(', '));it.sets=it.sets.filter(z=>!z.sec||z.r)}}
    it.n=q.note.join(' · ');const o=R.find(r=>keyOf(r.x)===keyOf(it.x));if(o&&!o.em&&!o.py&&!it.em&&!it.py){o.sets=o.sets.concat(it.sets);if(it.n)o.n=[o.n,it.n].filter(Boolean).join(' · ');if(o.sets.length>1)o.fm='';if(it.on)o.on=true}else if(!o)R.push(it);else if(!o.sets.some(s9Has)&&!o.em&&!o.py)Object.assign(o,it)});
  const K=R.filter(i=>!i.ig).slice(0,30);if(rnd>1)K.forEach(i=>{if(i.sets.length===1&&s9Has(i.sets[0]))i.sets=Array.from({length:Math.min(30,rnd)},()=>Object.assign({},i.sets[0]))});return K}
/* résultats de l'écoute -> texte (Android répète parfois tout le début à chaque résultat) */
function voxJoin(L){const o=[];L.forEach(t=>{t=String(t||'').trim();if(!t)return;const k=norm(t),p=o.length?norm(o[o.length-1]):'';if(p&&k.startsWith(p))o[o.length-1]=t;else if(!(p&&p.startsWith(k)&&k.length>12))o.push(t)});return o.join(', ')}

/* ---- écran ---- */
const SR=()=>window.SpeechRecognition||window.webkitSpeechRecognition;
let V=null,keep={t:'',f:null};
const live=()=>V&&$('vxT')&&$('gsheet').classList.contains('open');
const msg=(t,bad)=>{const m=$('vxM');if(m){m.textContent=t||'';m.classList.toggle('bad',!!bad)}};
const kbd=()=>'Touche le texte, puis le micro de ton clavier : ça marche pareil.';
function sumT(it){if(it.fm==='emom'||it.fm==='pyr'){const f=s9FmOut(it.x,{fm:it.fm,em:it.em,py:it.py});return f&&f.o?s9FmTxt(Object.assign({sets:f.sets},f.o),it.x):'EMOM'}
  const H=it.sets.filter(s9Has),t=H.length?perfSets({sets:H},it.x):it.sets.length?it.sets.length+' série'+(it.sets.length>1?'s':'')+' à remplir':'';return [it.fm==='max'?'Test de max':'',t,it.n].filter(Boolean).join(' · ')||'Séries à remplir'}
function draw(){if(!live())return;const L=V.L,n=L.filter(i=>i.on).length,el=$('vxL');
  el.innerHTML=L.length?L.map((it,i)=>'<div class="vxr'+(it.on?'':' off')+'"><button type="button" class="vxk" data-vx="on:'+i+'" role="checkbox" aria-checked="'+!!it.on+'" aria-label="'+esc(it.x)+'">'+(it.on?ico('check'):'')+'</button><div><b>'+esc(it.x)+'</b>'+(it.neu?'<em>nouveau</em>':'')+'<span>'+esc(sumT(it))+'</span>'+(it.alt?'<button type="button" class="chip" data-vx="alt:'+i+'">'+esc('Plutôt '+it.alt)+'</button>':'')+'</div></div>').join('')
    :V.txt.trim()?'<p class="vxe">Je n\'ai pas reconnu d\'exercice. Dis son nom, puis les séries et les répétitions.</p>':'';
  const b=$('vxOk');b.disabled=!n;b.textContent=n?'Ajouter à ma séance ('+n+')':'Ajouter à ma séance';const m=$('vxB');m.setAttribute('aria-pressed',!!V.on);m.innerHTML=ico(V.on?'stop':'mic')+'<span>'+(V.on?'Arrêter':V.txt.trim()?'Continuer à parler':'Parler')+'</span>'}
function read(){const old=new Map(V.L.map(i=>[i.x,i]));V.L=voxParse(V.txt);V.L.forEach(i=>{const o=old.get(i.x);if(o&&o.tch){i.on=o.on;i.tch=1}});V.L.forEach(i=>{const a=V.alt[i.x];if(a){i.x=a;i.neu=false;i.alt='';i.tm=isTimed(a)?1:0}});keep={t:V.txt,f:form};draw()}
const setT=t=>{V.txt=t;const a=$('vxT');if(a&&a.value!==t){a.value=t;a.scrollTop=a.scrollHeight}read()};
function voxOpen(){if(!form)return;halt();V={on:false,L:[],txt:keep.f===form?keep.t:'',alt:{}};
  openSheet('<h2 class="t">Dicte ta séance</h2><p class="findsub">Dis tes exercices dans l\'ordre, avec séries et répétitions si tu veux.</p><p class="vxx">« 4 séries de 12 dips à 10 kilos, puis tractions 8, 8 et 7, et 50 pompes »</p>'
   +'<button type="button" class="btn vxb" id="vxB" data-vx="mic" aria-pressed="false"></button><p class="vxm" id="vxM" role="status"></p>'
   +'<textarea id="vxT" rows="3" maxlength="1500" autocomplete="off" autocapitalize="sentences" placeholder="Ce que tu dis s\'écrit ici. Tu peux corriger." aria-label="Texte de ta séance"></textarea><div id="vxL" aria-live="polite"></div>'
   +'<p class="note">La voix est écrite par le service vocal de ton téléphone (Apple ou Google), parfois en ligne. Carnet n\'enregistre aucun son.</p><div class="acts"><button type="button" class="btn ghost" data-vx="close">Fermer</button><button type="button" class="btn" id="vxOk" data-vx="add" disabled>Ajouter à ma séance</button></div>');
  $('vxT').value=V.txt;read();if(!SR()){$('vxB').hidden=true;msg(kbd())}}
/* ---- écoute ---- */
function halt(){if(!V)return;V.on=false;clearTimeout(V.w);clearTimeout(V.q);const r=V.r;V.r=null;if(r){r.onend=r.onerror=r.onresult=null;try{r.stop()}catch(e){try{r.abort()}catch(er){}}}}
function fail(c){const had=V.heard;halt();draw();if(c==='no-speech'){msg(had?'':'Je n\'ai rien entendu. Réessaie, ou utilise le micro de ton clavier.',!had);return}
  if(had&&c!=='network'){msg('');return} /* reprise de l'écoute refusée après un texte déjà entendu (iPhone) : on s'arrête sans message d'erreur */
  if(c==='network')msg('Pas de réseau pour écouter. '+kbd(),1);else if(c==='not-allowed'||c==='audio-capture')msg('Micro non autorisé. '+kbd(),1);else msg('L\'écoute ne marche pas ici. '+kbd(),1)}
function quiet(){clearTimeout(V.q);V.q=setTimeout(()=>{if(V&&V.on)fail('no-speech')},20000)}
function listen(){const C=SR(),v=V;if(!C)return;let r;try{r=new C()}catch(e){fail('x');return}v.r=r;const lc=LOC(),nl=String(navigator.language||'');r.lang=nl.slice(0,2)===lc.slice(0,2)&&nl.length>2?nl:lc.slice(0,2)==='fr'?'fr-FR':'en-GB';
  r.continuous=!PLAT.and;r.interimResults=true;r.maxAlternatives=1;const base=v.txt.trim();let got=false;
  r.onstart=r.onaudiostart=()=>{clearTimeout(v.w);if(V===v&&v.on){msg('J\'écoute…');quiet()}};
  r.onresult=e=>{if(V!==v||!live()||v.r!==r)return;clearTimeout(v.w);const L=[];for(let i=0;i<e.results.length;i++)if(e.results[i][0])L.push(e.results[i][0].transcript);const t=voxJoin(L);if(!t)return;got=v.heard=true;quiet();setT(((base?base.replace(/[\s,.;]+$/,'')+', ':'')+t).slice(0,1500))};
  r.onerror=e=>{if(V!==v||v.r!==r||e.error==='aborted')return;if(e.error==='no-speech'&&v.heard){halt();draw();msg('');return}fail(e.error)};
  r.onend=()=>{if(V!==v||v.r!==r)return;clearTimeout(v.w);if(v.on&&got&&live()&&!document.hidden){listen();return}halt();draw();msg(v.heard?'':'Je n\'ai rien entendu. Réessaie, ou utilise le micro de ton clavier.',!v.heard)};
  clearTimeout(v.w);v.w=setTimeout(()=>{if(V===v&&v.on&&!got)fail('service-not-allowed')},9000);
  try{r.start()}catch(e){fail('x')}}
/* ---- ajout à la séance ---- */
function addAll(){const L=V.L.filter(i=>i.on);if(!L.length||!form)return;const f=form,bk={ex:f.ex.slice(),perf:clone(f.perf),exg:clone(S.exg),tset:clone(S.tset)};halt();
  L.forEach(it=>{const nw=!allEx().includes(exOf(it.x)),x=addExercise(it.x);if(!x)return;if(nw&&it.tm&&!isTimed(x))S.tset[x]=1;
    if(!f.ex.includes(x))f.ex.push(x);const p=f.perf[x]=f.perf[x]||{},H=(Array.isArray(p.sets)?p.sets:[]).filter(s9Has);
    if(it.fm==='emom'||it.fm==='pyr'){p.fm=it.fm;if(it.em)p.em=Object.assign({},it.em);if(it.py)p.py=Object.assign({},it.py);p.sets=[{}]}else{p.sets=p.pre?[]:H;p.sets=p.sets.concat(it.sets.map(z=>Object.assign({},z)));if(!p.sets.length)p.sets=[{}];if(it.fm==='max'&&p.sets.length===1)p.fm='max';else if(it.sets.length)delete p.fm}
    p.pre=0;if(it.n)p.n=[p.n,it.n].filter(Boolean).join(' · ').slice(0,300)});
  save();keep={t:'',f:null};V=null;closeSheet();drawForm();const c=document.querySelector('#cPerf .pf[data-pfx="'+bk.ex.length+'"]')||document.querySelector('#cPerf .pf');if(c)setTimeout(()=>c.scrollIntoView({block:'start',behavior:'smooth'}),80);
  snack(L.length+(L.length>1?' exercices ajoutés':' exercice ajouté'),'Annuler',()=>{if(form!==f)return;f.ex=bk.ex;f.perf=bk.perf;S.exg=bk.exg;S.tset=bk.tset;save();drawForm()},7000)}
document.addEventListener('click',e=>{const b=e.target.closest('#s9vox,[data-vx]');if(!b)return;if(b.id==='s9vox'){if(document.activeElement&&document.activeElement.blur)document.activeElement.blur();voxOpen();return}if(!V)return;const [k,i]=b.dataset.vx.split(':'),it=V.L[+i];
  if(k==='mic'){if(V.on){halt();draw();msg('')}else{V.on=true;V.heard=false;msg('Autorise le micro si ton téléphone le demande.');draw();listen()}return}
  if(k==='add'){addAll();return}if(k==='close'){halt();closeSheet();return}
  if(k==='on'&&it){it.on=!it.on;it.tch=1;draw();return}if(k==='alt'&&it){V.alt[it.x]=it.alt;read()}});
{const b=$('s9vox');if(b)b.innerHTML=ico('mic')+'<span>Dicter</span>'}
document.addEventListener('input',e=>{if(e.target.id!=='vxT'||!V)return;if(V.on){halt();msg('')}V.txt=e.target.value;read()});
document.addEventListener('visibilitychange',()=>{if(document.hidden&&V&&V.on){halt();draw();msg('')}});
new MutationObserver(()=>{if(V&&V.on&&!live())halt()}).observe($('gsheet'),{attributes:true,attributeFilter:['class']});
