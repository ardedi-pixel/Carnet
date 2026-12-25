/* ===================== v8.5 : validation des données (démarrage, import, anciennes versions) =====================
   Répare sans rien inventer et sans rien perdre : les listes et nombres abîmés sont remis au bon format, les identifiants
   en double renommés, les champs inconnus gardés. Une séance sans date valide (ou un record sans aucune valeur) n'est pas
   affichée : elle est mise de côté dans S.bad (gardée dans les sauvegardes et les exports), jamais supprimée.
   dataFix() est appelée par loadExtra() (app.js), avant les migrations, donc aussi pour les sauvegardes importées. */
/* module isolé (v8.7) : seuls dataFix et vdClean sont visibles ailleurs */
import { S, EXTRA, EXG0, clone, arr } from './app'
if(!EXTRA.includes('bad'))EXTRA.push('bad');
const VD_RE=/^\d{4}-\d{2}-\d{2}$/,VD_NUM=/^\s*\d+(?:[.,]\d+)?\s*$/;
function vdDate(d){if(typeof d!=='string'||!VD_RE.test(d))return false;const t=new Date(d+'T12:00:00Z');return !isNaN(t)&&t.toISOString().slice(0,10)===d}
/* nombre propre (une chaîne comme « 8 » ou « 7,5 » devient 8 / 7.5 ; « 8-12 » reste du texte) */
function vdNum(v){if(typeof v==='number')return isFinite(v)?v:NaN;if(typeof v==='string'&&VD_NUM.test(v))return parseFloat(v.replace(',','.'));return NaN}
function vdStrs(a){return Array.isArray(a)?[...new Set(a.filter(x=>typeof x==='string').map(x=>x.trim()).filter(Boolean))]:[]}
function vdObj(o){return o&&typeof o==='object'&&!Array.isArray(o)}
/* v9.3 : identifiants, lieux, durée et ressenti sont écrits tels quels dans la page (les textes libres passent par esc) : sans ces signes, une sauvegarde piégée ne peut pas y glisser de code */
const VD_TEC=['id','pid','tid','plan','place','pl','dur','feel'];
/* nombres écrits en texte : remis en nombre (« 22,5 » devient 22.5), 0 si ce n'en est pas un */
function vdNums(o,K){K.forEach(k=>{if(typeof o[k]==='string'&&o[k])o[k]=vdNum(o[k])||0});return o}
const vdPEx=L=>arr(L).filter(vdObj).map(e=>vdNums(e,['s','sec','kg','rest']));
function vdTec(L){arr(L).forEach(x=>{if(vdObj(x))VD_TEC.forEach(k=>{if(typeof x[k]==='string')x[k]=x[k].replace(/[<>"'`]/g,'')})})}
function vdPerf(p){if(!vdObj(p))return {};Object.keys(p).forEach(x=>{const v=p[x];if(!vdObj(v)){delete p[x];return}
    ['s','r','kg','sec','as'].forEach(k=>{if(typeof v[k]==='string'){const n=vdNum(v[k]);if(!isNaN(n))v[k]=n}else if(typeof v[k]==='number'&&!isFinite(v[k]))delete v[k]});
    if(v.sets!==undefined)v.sets=Array.isArray(v.sets)?v.sets.filter(vdObj).map(z=>{['r','kg','sec','as','rpe','rir'].forEach(k=>{if(typeof z[k]==='string'&&z[k]!==''){const n=vdNum(z[k]);if(!isNaN(n))z[k]=n}});return z}):[]});return p} /* v8.8 : effort (RPE / RIR) des séries en nombre */
/* liste de mesures {d, v} : dates valides, valeurs numériques */
function vdDV(L){return arr(L).filter(m=>vdObj(m)&&vdDate(m.d)&&!isNaN(vdNum(m.v))).map(m=>{m.v=vdNum(m.v);return m})}
function vdSess(L,bad){const out=[],ids=new Set();arr(L).forEach((s,i)=>{if(!vdObj(s)||!vdDate(s.date)){if(s!==null&&s!==undefined)bad.push({k:'session',x:s});return}
    if(typeof s.id!=='string'||!s.id||ids.has(s.id)){let n=i,id;do{id='s'+s.date.replace(/-/g,'')+'v'+(n++).toString(36)}while(ids.has(id));s.id=id}ids.add(s.id);
    s.ex=vdStrs(s.ex);s.types=vdStrs(s.types);if(typeof s.place!=='string'||!s.place)s.place='street';s.perf=vdPerf(s.perf);
    if(s.note!==undefined&&s.note!==null&&typeof s.note!=='string')s.note=String(s.note);out.push(s)});return out}
export function dataFix(){const bad=[];
  S.sessions=vdSess(S.sessions,bad);
  S.rest=[...new Set(arr(S.rest).filter(vdDate))];
  S.recs=arr(S.recs).filter(r=>{if(vdObj(r)&&typeof r.name==='string'&&r.name.trim()){r.hist=vdDV(r.hist);if(r.hist.length){if(typeof r.id!=='string'||!r.id)r.id='r'+r.name.length+'x'+Math.random().toString(36).slice(2,8);if(typeof r.unit!=='string')r.unit='reps';return true}}
    if(r!==null&&r!==undefined)bad.push({k:'record',x:r});return false});
  S.exg=arr(S.exg).filter(g=>Array.isArray(g)&&typeof g[0]==='string').map(g=>[g[0],vdStrs(g[1])]);if(!S.exg.length)S.exg=clone(EXG0);
  S.bw=vdDV(S.bw);if(vdObj(S.meas))Object.keys(S.meas).forEach(k=>{if(Array.isArray(S.meas[k]))S.meas[k]=vdDV(S.meas[k])});
  S.goals=arr(S.goals).filter(vdObj);S.links=arr(S.links).filter(vdObj);
  if(vdObj(S.notes))Object.keys(S.notes).forEach(k=>{if(typeof S.notes[k]!=='string')delete S.notes[k]});
  /* v8.7 : défis et journal de récupération (entrées vides ou abîmées écartées, sinon leurs panneaux restaient vides) */
  if(S.chals!==undefined)S.chals=arr(S.chals).filter(vdObj).map(c=>{['d0','d1','dn'].forEach(k=>{if(c[k]&&!vdDate(c[k]))c[k]=''});return vdNums(c,['tgt','cur'])});
  if(vdObj(S.nut)&&vdObj(S.nut.days)){const D=S.nut.days;Object.keys(D).forEach(k=>{if(!vdObj(D[k])){delete D[k];return}Object.keys(D[k]).forEach(m=>{if(Array.isArray(D[k][m]))D[k][m]=D[k][m].filter(vdObj)})})}
  /* v9.3 : programmes (une liste abîmée empêchait l'appli de démarrer) */
  if(S.plan!==undefined){if(!vdObj(S.plan))S.plan={};const P=S.plan;P.it=arr(P.it).filter(vdObj);P.progs=arr(P.progs).filter(vdObj).map(p=>{p.ts=arr(p.ts).filter(vdObj).map(t=>{t.ex=vdPEx(t.ex);if(t.dow!==undefined)t.dow=arr(t.dow);return t});return p})}
  if(S.recov!==undefined){if(!vdObj(S.recov))S.recov={};else Object.keys(S.recov).forEach(k=>{if(!vdDate(k)||!vdObj(S.recov[k]))delete S.recov[k]})}
  if(S.carnet!==undefined)S.carnet=arr(S.carnet).filter(vdObj);
  if(vdObj(S.supp)&&vdObj(S.supp.log)){const L=S.supp.log;Object.keys(L).forEach(k=>{if(!vdDate(k)||!vdObj(L[k]))delete L[k]})}
  if(vdObj(S.plan))arr(S.plan.it).forEach(i=>{if(vdObj(i.sn))i.sn.ex=vdPEx(i.sn.ex)});
  const P=vdObj(S.plan)?S.plan:{},N=vdObj(S.nut)?S.nut:{};[S.sessions,S.recs,S.links,S.presets,S.tpls,S.chals,S.carnet,P.it,P.progs,vdObj(S.supp)&&S.supp.list,N.my,N.meals].forEach(vdTec);
  arr(P.progs).forEach(p=>vdTec(p.ts));vdTec(arr(P.it).map(i=>i.sn));
  S.bad=arr(S.bad).concat(bad);if(!S.bad.length)delete S.bad;return bad.length}
/* import : clés dangereuses retirées (pas de « __proto__ » qui changerait le comportement des objets), profondeur limitée */
export function vdClean(o,dep){dep=dep||0;if(dep>40||o===null||typeof o!=='object')return o;if(Array.isArray(o)){for(let i=0;i<o.length;i++)o[i]=vdClean(o[i],dep+1);return o}
  for(const k of Object.keys(o)){if(k==='__proto__'||k==='constructor'||k==='prototype'){delete o[k];continue}o[k]=vdClean(o[k],dep+1)}return o}
