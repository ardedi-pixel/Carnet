/* ===================== v7.8 : performances par exercice (données seulement) =====================
   Une ligne par séance pour un exercice, les mesures possibles, la meilleure valeur et l'écart entre deux moments.
   L'affichage est dans 70_prog.mjs (liste) et 71_fiche.mjs (fiche d'un exercice).
   Uniquement à partir de ce qui a été noté : pas assez de données = on le dit, sans rien inventer.
   1RM estimé (formule d'Epley, poids × (1 + rép. / 30)) : seulement pour des séries de 1 à 12 répétitions avec une charge ;
   affiché « ≈ », c'est une estimation. */
if(!EXTRA.includes('pfm'))EXTRA.push('pfm');if(!EXTRA.includes('pfp'))EXTRA.push('pfp'); /* anciens réglages (mesure, période) : gardés dans les données, plus lus depuis la 9.3 */
const pf1rm=(kg,r)=>kg>0&&r>=1&&r<=12?kg*(1+r/30):0;
/* toutes les séries d'un exercice, séance par séance (détail par série, sinon le résumé séries × rép. × kg) */
/* v8.2 : poids du corps le jour de la séance (dernière pesée connue avant), pour la charge totale estimée */
/* v8.7 (performance) : pesées triées une seule fois tant que les données ne changent pas, puis recherche dichotomique (avant : tri complet à chaque séance) */
function pfBW(d){const c=pfBW.c;let L;if(c&&c.u===S.upd&&c.n===arr(S.bw).length)L=c.L;else{L=arr(S.bw).filter(b=>b&&+b.v>0&&typeof b.d==='string').slice().sort((a,b)=>a.d<b.d?-1:a.d>b.d?1:0);pfBW.c={u:S.upd,n:arr(S.bw).length,L}}
  let lo=0,hi=L.length-1,r=-1;while(lo<=hi){const m=(lo+hi)>>1;if(L[m].d<=d){r=m;lo=m+1}else hi=m-1}return r<0?0:+L[r].v}
/* v9.3 : toutes les séances, sans le filtre « lieu / type » de Progrès > Stats (avant : un filtre oublié changeait aussi les propositions de séries, les défis, les bilans et le rapport) */
function pfRows(x){const k=S.upd+'|'+S.sessions.length,c=pfRows.c&&pfRows.c.k===k?pfRows.c:(pfRows.c={k,m:new Map()});if(c.m.has(x))return c.m.get(x);const r=pfRows0(x);c.m.set(x,r);return r} /* v8.7 (performance) */
function pfRows0(x){const pdc=typeof lbTy==='function'&&lbTy(x)==='pdc';const out=[];S.sessions.forEach(s=>{const p=s.perf&&s.perf[x];if(!perfHas(p)||noMax(p))return; /* v9.2 : EMOM et pyramide hors des meilleures séries */const L=typeof plSets==='function'?plSets(p):[];const sets=L.length?L:[{r:+p.r||0,kg:+p.kg||0,sec:+p.sec||0}];
    const best=k=>Math.max(0,...sets.map(z=>+z[k]||0));const asL=sets.map(z=>+z.as||0).filter(v=>v>0),bw=pdc?pfBW(s.date):0;
    out.push({s,real:Array.isArray(p.sets)&&p.sets.length>0,p,d:s.date,sid:s.id,kg:best('kg'),r:best('r'),sec:best('sec'),vol:sets.reduce((a,z)=>a+((+z.r||0)*(+z.kg||0)),0),rm:Math.max(0,...sets.map(z=>pf1rm(+z.kg||0,+z.r||0))),n:sets.length,sets,
      as:asL.length?Math.min(...asL):0,eff:bw?Math.max(0,...sets.map(z=>bw+(+z.kg||0)-(+z.as||0))):0})});
  return out.sort((a,b)=>a.d<b.d?-1:a.d>b.d?1:0)}
function pfMetrics(x,R){const tm=isTimed(x),kg=R.some(r=>r.kg>0),pdc=typeof lbTy==='function'&&lbTy(x)==='pdc',M=[];if(tm)M.push(['sec','Durée']);else M.push(['r','Répétitions']);if(kg){M.unshift(['kg',pdc?'Lest':'Charge']);M.push(['vol','Volume']);if(!tm&&!pdc&&R.some(r=>r.rm>0))M.push(['rm','1RM estimé'])}
  if(R.some(r=>r.as>0))M.push(['as','Assistance']);if(pdc&&!tm&&R.some(r=>r.eff>0))M.push(['eff','Charge totale']);return M} /* v8.2 : lest, assistance (plus bas = plus fort), charge totale estimée (poids du corps + lest − assistance) */
function pfUnit(m,x){return m==='kg'||m==='vol'||m==='rm'||m==='as'||m==='eff'?'kg':m==='sec'?'s':'rép.'}
/* v9.3 : la mesure qui représente l'exercice : secondes pour une tenue, charge si au moins la moitié des séances en ont une, sinon répétitions */
function pfMain(x,R){if(isTimed(x)&&(!R.length||R.some(r=>r.sec>0)))return 'sec';const k=R.filter(r=>r.kg>0).length;return k&&k*2>=R.length?'kg':R.some(r=>r.r>0)||!R.length?'r':k?'kg':'sec'}
/* meilleure valeur d'une mesure sur des lignes ; pour une charge, avec les répétitions faites à cette charge ; assistance : la plus faible */
function pfTop(m,R){let v=0,r=0,d='';const S1=['kg','r','sec'].includes(m);R.forEach(q=>(S1?q.sets:[q]).forEach(z=>{const a=+z[m]||0,b=+z.r||0;if(!(a>0))return;if(!v||(m==='as'?a<v:a>v)||a===v&&m==='kg'&&b>r){v=a;r=m==='kg'?b:0;d=q.d}}));return {v,r,d}}
/* « 13 rép. », « 72,5 kg × 6 », « +10 kg × 5 » (lest), « ≈ 92 kg » (estimation) */
function pfTxt(m,x,t){return (m==='rm'?'≈ ':m==='kg'&&lbTy(x)==='pdc'?'+':'')+(m==='vol'?fmtKg(t.v):fmtN(t.v)+' '+pfUnit(m,x))+(m==='kg'&&t.r?' × '+t.r:'')}
/* écart entre deux meilleures valeurs ; à charge égale, ce sont les répétitions qui comptent. s : 1 mieux, -1 moins bien, 0 pareil */
function pfDelta(m,x,A,B){const d=Math.round((B.v-A.v)*10)/10,g=v=>v>0?'+':'−';if(d)return {s:(m==='as'?-1:1)*Math.sign(d),t:g(d)+(m==='vol'?fmtKg(Math.abs(d)):fmtN(Math.abs(d))+' '+pfUnit(m,x))};
  if(m==='kg'&&A.r&&B.r&&A.r!==B.r)return {s:Math.sign(B.r-A.r),t:g(B.r-A.r)+Math.abs(B.r-A.r)+' rép.'};return {s:0,t:'stable'}}
