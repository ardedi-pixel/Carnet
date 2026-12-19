/* ===================== v7.8 : analyse des performances par exercice (Progrès > Stats) =====================
   Complète la courbe « progression par exercice » : mesure (charge, répétitions, volume, 1RM estimé, durée), période
   (7 j, 30 j, 3 mois, 6 mois, 1 an, tout), records personnels, dernières séances, comparaison avec la période d'avant.
   Uniquement à partir de ce qui a été noté : pas assez de données = on le dit, sans rien inventer.
   1RM estimé (formule d'Epley, poids × (1 + rép. / 30)) : seulement pour des séries de 1 à 12 répétitions avec une charge ;
   affiché « ≈ », c'est une estimation. */
if(!EXTRA.includes('pfm'))EXTRA.push('pfm');if(!EXTRA.includes('pfp'))EXTRA.push('pfp');
const PFP={'7':7,'30':30,'90':91,'180':182,'365':365,'all':0},PFPL={'7':'7 j','30':'30 j','90':'3 mois','180':'6 mois','365':'1 an','all':'Tout'};
const pf1rm=(kg,r)=>kg>0&&r>=1&&r<=12?kg*(1+r/30):0;
/* toutes les séries d'un exercice, séance par séance (détail par série, sinon le résumé séries × rép. × kg) */
/* v8.2 : poids du corps le jour de la séance (dernière pesée connue avant), pour la charge totale estimée */
/* v8.7 (performance) : pesées triées une seule fois tant que les données ne changent pas, puis recherche dichotomique (avant : tri complet à chaque séance) */
function pfBW(d){const c=pfBW.c;let L;if(c&&c.u===S.upd&&c.n===arr(S.bw).length)L=c.L;else{L=arr(S.bw).filter(b=>b&&+b.v>0&&typeof b.d==='string').slice().sort((a,b)=>a.d<b.d?-1:a.d>b.d?1:0);pfBW.c={u:S.upd,n:arr(S.bw).length,L}}
  let lo=0,hi=L.length-1,r=-1;while(lo<=hi){const m=(lo+hi)>>1;if(L[m].d<=d){r=m;lo=m+1}else hi=m-1}return r<0?0:+L[r].v}
function pfRows(x){const k=S.upd+'|'+(S.fPl||'')+'|'+(S.fTy||'')+'|'+S.sessions.length,c=pfRows.c&&pfRows.c.k===k?pfRows.c:(pfRows.c={k,m:new Map()});if(c.m.has(x))return c.m.get(x);const r=pfRows0(x);c.m.set(x,r);return r} /* v8.7 (performance) */
function pfRows0(x){const pdc=typeof lbTy==='function'&&lbTy(x)==='pdc';const out=[];fS().forEach(s=>{const p=s.perf&&s.perf[x];if(!perfHas(p)||noMax(p))return; /* v9.2 : EMOM et pyramide hors des meilleures séries */const L=typeof plSets==='function'?plSets(p):[];const sets=L.length?L:[{r:+p.r||0,kg:+p.kg||0,sec:+p.sec||0}];
    const best=k=>Math.max(0,...sets.map(z=>+z[k]||0));const asL=sets.map(z=>+z.as||0).filter(v=>v>0),bw=pdc?pfBW(s.date):0;
    out.push({real:Array.isArray(p.sets)&&p.sets.length>0,p,d:s.date,sid:s.id,kg:best('kg'),r:best('r'),sec:best('sec'),vol:sets.reduce((a,z)=>a+((+z.r||0)*(+z.kg||0)),0),rm:Math.max(0,...sets.map(z=>pf1rm(+z.kg||0,+z.r||0))),n:sets.length,sets,
      as:asL.length?Math.min(...asL):0,eff:bw?Math.max(0,...sets.map(z=>bw+(+z.kg||0)-(+z.as||0))):0})});
  return out.sort((a,b)=>a.d<b.d?-1:a.d>b.d?1:0)}
function pfMetrics(x,R){const tm=isTimed(x),kg=R.some(r=>r.kg>0),pdc=typeof lbTy==='function'&&lbTy(x)==='pdc',M=[];if(tm)M.push(['sec','Durée']);else M.push(['r','Répétitions']);if(kg){M.unshift(['kg',pdc?'Lest':'Charge']);M.push(['vol','Volume']);if(!tm&&!pdc&&R.some(r=>r.rm>0))M.push(['rm','1RM estimé'])}
  if(R.some(r=>r.as>0))M.push(['as','Assistance']);if(pdc&&!tm&&R.some(r=>r.eff>0))M.push(['eff','Charge totale']);return M} /* v8.2 : lest, assistance (plus bas = plus fort), charge totale estimée (poids du corps + lest − assistance) */
function pfUnit(m,x){return m==='kg'||m==='vol'||m==='rm'||m==='as'||m==='eff'?'kg':m==='sec'?'s':'rép.'}
function pfPanel(x){const box=$('pf7');if(!box)return;const R=pfRows(x);if(!R.length){box.innerHTML='';return}
  const M=pfMetrics(x,R),m=M.some(z=>z[0]===S.pfm)?S.pfm:M[0][0],pk=PFP[S.pfp]!==undefined?S.pfp:'all',days=PFP[pk],from=days?key(add(T,-days+1)):'',prevFrom=days?key(add(T,-2*days+1)):'';
  const inP=R.filter(r=>!from||r.d>=from),prev=days?R.filter(r=>r.d>=prevFrom&&r.d<from):[],u=pfUnit(m,x),val=r=>+r[m]||0;
  const best=(L,k)=>L.reduce((b,r)=>(+r[k]||0)>(b?+b[k]||0:0)?r:b,null),avg=L=>L.length?L.reduce((a,r)=>a+val(r),0)/L.length:0;
  /* records notés à la main (Progrès > Records) comptés aussi, pour que « meilleur » et « record » disent la même chose */
  const rc=S.recs.find(q=>q.name===x),rk=rc?({reps:'r',kg:'kg',sec:'sec'})[rc.unit]:'',rb=rc&&rk?rc.hist.reduce((b,h)=>!b||h.v>b.v?h:b,null):null;
  const asR=R.filter(r=>r.as>0),asB=asR.length?asR.reduce((b,r)=>r.as<b.as?r:b,asR[0]):null,pdc=typeof lbTy==='function'&&lbTy(x)==='pdc';
  const recs=[['kg',pdc?'Lest max':'Charge max'],['r','Répétitions max'],['sec','Durée max'],['vol','Volume max (séance)'],['rm','1RM estimé max']].filter(z=>R.some(r=>(+r[z[0]]||0)>0)||(rb&&rk===z[0])).map(z=>{let b=best(R,z[0]),v=b?+b[z[0]]||0:0,d=b?b.d:'';if(rb&&rk===z[0]&&rb.v>v){v=rb.v;d=rb.d}
    return '<li><span>'+z[1]+'</span><b>'+(z[0]==='rm'?'≈ ':'')+fmtN(Math.round(v*10)/10)+' '+pfUnit(z[0],x)+'</b><small>'+esc(dLong(d))+'</small></li>'}).join('')+(asB?'<li><span>Assistance la plus faible</span><b>'+fmtN(asB.as)+' kg</b><small>'+esc(dLong(asB.d))+'</small></li>':'');
  const last=R.slice(-3).reverse().map(r=>'<li><span>'+esc(dLong(r.d))+'</span><b>'+esc(r.real?perfSets({sets:r.sets},x):((r.p.s>1?r.p.s+' × ':'')+(isTimed(x)?r.sec+' s':r.r+' rép.')+(r.kg?' · '+fmtN(r.kg)+' kg':'')))+'</b></li>').join('');
  const a1=avg(inP),a0=avg(prev),cmp=days&&inP.length&&prev.length?'<p class="pf7cmp"><span>'+esc('Moyenne sur la période : '+fmtN(Math.round(a1*10)/10)+' '+u)+'</span><span>'+esc('Période d\'avant : '+fmtN(Math.round(a0*10)/10)+' '+u)+'</span><b class="'+((m==='as'?a1<=a0:a1>=a0)?'up':'down')+'">'+(a1>=a0?'+':'−')+fmtN(Math.abs(Math.round((a1-a0)*10)/10))+' '+esc(u)+'</b></p>':days&&inP.length?'<p class="note">Pas de séance sur la période d\'avant pour comparer.</p>':'';
  box.innerHTML='<div class="pf7ch">'+(M.length>1?'<div class="seg pf7m">':'<div class="seg pf7m" hidden>')+M.map(z=>'<button type="button" data-pfm="'+z[0]+'" aria-pressed="'+(z[0]===m)+'">'+z[1]+'</button>').join('')+'</div><label class="pf7p"><span>Période</span><select data-pfps="1" aria-label="Période">'+Object.keys(PFP).map(k=>'<option value="'+k+'"'+(k===pk?' selected':'')+'>'+PFPL[k]+'</option>').join('')+'</select></label></div>'
    +(inP.length?'<div class="chart" id="pf7c"><svg></svg></div>':'<p class="note">Aucune séance sur cette période.</p>')+(m==='rm'?'<p class="note">1RM estimé (formule d\'Epley) à partir des séries de 1 à 12 répétitions : une estimation, pas une mesure.'+glQ('rm')+'</p>':'')+(m==='eff'?'<p class="note">Charge totale estimée : poids du corps (dernière pesée) + lest − assistance.</p>':'')+(m==='as'?'<p class="note">Assistance (élastique, machine) : plus elle baisse, plus tu progresses.</p>':'')+cmp
    +(typeof pfWhy==='function'?pfWhy(x):'')+(typeof anPlateauHtml==='function'?anPlateauHtml(x):'')+(typeof anOverHtml==='function'?anOverHtml(x):'')
    +'<div class="pf7g"><div><h5 class="h5">Records personnels</h5><ul class="pf7l">'+recs+'</ul></div><div><h5 class="h5">Dernières séances</h5><ul class="pf7l">'+last+'</ul></div></div>';
  if(inP.length){const pts=inP.map(r=>({d:r.d,v:Math.round(val(r)*10)/10,l:dShort(r.d)})).filter(p=>p.v>0);if(pts.length)vChart('pf7c',pts,u,{fmt:v=>(m==='rm'?'≈ ':'')+fmtN(v)});else $('pf7c').innerHTML='<p class="note">Pas de valeur pour cette mesure sur la période.</p>'}}
document.addEventListener('click',e=>{const b=e.target.closest('[data-pfm],[data-pfp]');if(!b)return;if(b.dataset.pfm)S.pfm=b.dataset.pfm;else S.pfp=b.dataset.pfp;save();if(typeof progSel!=='undefined'&&progSel)pfPanel(progSel)});
document.addEventListener('change',e=>{const t=e.target;if(!t.dataset||!t.dataset.pfps)return;S.pfp=t.value;save();if(typeof progSel!=='undefined'&&progSel)pfPanel(progSel)}); /* v8.1 : période en liste (moins de boutons) */
