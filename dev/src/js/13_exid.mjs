/* ===================== v8.7 (audit, données) : identifiant permanent de chaque exercice =====================
   S.exid = { nom affiché : identifiant }. L'identifiant ne change jamais : un renommage (lbRename, 79_lib.js) le déplace
   vers le nouveau nom et met à jour tout l'historique d'un coup. Les données gardent le nom affiché (lisibles, compatibles
   avec les anciennes sauvegardes) ; la fusion d'une sauvegarde reconnaît un exercice renommé sur un autre téléphone
   (exIdAlign) au lieu de créer un doublon. Module isolé : seuls les noms exportés sont visibles ailleurs. */
import { S, EXTRA, allEx, lbRename, bkWith } from './app'
if(!EXTRA.includes('exid'))EXTRA.push('exid');
const isObj=o=>o&&typeof o==='object'&&!Array.isArray(o);
function newId(used){let id;do{id='x'+Math.random().toString(36).slice(2,9)}while(used.has(id));used.add(id);return id}
/* tous les noms connus (groupes, séances, records, bibliothèque, programmes) reçoivent un identifiant ; rien n'est retiré */
export function exIdSync(){if(!isObj(S.exid))S.exid={};const M=S.exid,used=new Set(Object.values(M)),N=new Set(allEx());
  S.sessions.forEach(s=>(s.ex||[]).forEach(x=>N.add(x)));(S.recs||[]).forEach(r=>N.add(r.name));if(isObj(S.lib))Object.keys(S.lib).forEach(x=>N.add(x));
  if(isObj(S.plan))(S.plan.progs||[]).forEach(p=>(p.ts||[]).forEach(t=>(t.ex||[]).forEach(e=>{if(e)N.add(e.x)})));
  let n=0;N.forEach(x=>{if(typeof x==='string'&&x&&!M[x]){M[x]=newId(used);n++}});return n}
/* fusion : un exercice de la sauvegarde dont l'identifiant correspond ici à un autre nom est renommé comme ici, partout dans la sauvegarde */
export function exIdAlign(inc){const L=isObj(S.exid)?S.exid:{},I=inc&&isObj(inc.exid)?inc.exid:null;if(!I)return inc;const byId={};Object.keys(L).forEach(n=>{byId[L[n]]=n});
  const ren=Object.keys(I).filter(n=>byId[I[n]]&&byId[I[n]]!==n).map(n=>[n,byId[I[n]]]);if(!ren.length)return inc;
  /* v9.3 (B-110) : renommer date chaque séance d'aujourd'hui ; dans une sauvegarde plus ancienne, elles devenaient « les plus récentes » et écrasaient, sans rien dire, les séances corrigées depuis sur ce téléphone. Leurs dates restent celles de la sauvegarde */
  return bkWith(inc,()=>{const U=[...S.sessions,...(S.chals||[])].map(o=>[o,o.u]);ren.forEach(z=>lbRename(z[0],z[1],1));U.forEach(([o,u])=>{if(u===undefined)delete o.u;else o.u=u})})||inc}
