/* ===================== v8.8 (audit, phase 4) : effort (RPE / RIR), propositions expliquées, analyse expliquée =====================
   - Effort facultatif (Réglages > Séance) : RPE (1 à 10) ou RIR (0 à 5) par série, en mode séance et dans le détail par série.
   - Proposition pour la première série d'un exercice, à partir de la dernière fois et du programme, toujours avec sa raison ;
     « Utiliser » remplit les réglages, rien n'est appliqué tout seul. Pas de proposition quand les données ne suffisent pas.
   - « Ce qui a changé » (Progrès > Stats) : 4 dernières semaines comparées aux 4 précédentes, faits observés seulement. */
import { S, EXTRA, $, esc, fmtN, isTimed, lbTy, pfRows, key, add, T, save, lvDraw, lvNextVals, lvEl, lvOn, lvSetVals, tgl, RC } from './app'
if(!EXTRA.includes('eff'))EXTRA.push('eff');if(!EXTRA.includes('sugg'))EXTRA.push('sugg');
/* réglage : '' (rien), 'rpe' ou 'rir' */
export function effMode(){return S.eff==='rpe'||S.eff==='rir'?S.eff:''}
export function effLab(m){return m==='rpe'?'RPE':'RIR'}
/* texte d'une série : « RPE 8 » / « RIR 2 » (vide si rien noté) */
export function effOf(z){if(!z)return '';if(+z.rpe>0)return 'RPE '+fmtN(+z.rpe);if(z.rir!==undefined&&z.rir!==''&&z.rir!==null&&!isNaN(+z.rir))return 'RIR '+fmtN(+z.rir);return ''}
/* résumé d'un ensemble de séries : « RPE 7–9 » */
export function effSum(L){const r=(L||[]).map(z=>+z.rpe).filter(v=>v>0),i=(L||[]).filter(z=>z&&z.rir!==undefined&&z.rir!==''&&z.rir!==null&&!isNaN(+z.rir)).map(z=>+z.rir);
  const f=(lab,A)=>{const a=Math.min(...A),b=Math.max(...A);return lab+' '+(a===b?fmtN(a):fmtN(a)+'–'+fmtN(b))};return r.length?f('RPE',r):i.length?f('RIR',i):''}
/* réglages > Séance */
export function renderSeEd(){const box=$('seEd');if(!box)return;const m=effMode();
  box.innerHTML='<h2 class="t">Effort ressenti</h2><p class="findsub">Facultatif : note l\'effort de chaque série en mode séance et dans le détail par série.</p>'
   +'<div class="chips" role="group" aria-label="Effort">'+[['','Ne pas noter'],['rpe','RPE (1 à 10)'],['rir','RIR (0 à 5)']].map(z=>'<button type="button" class="chip" data-effm="'+z[0]+'" aria-pressed="'+(m===z[0])+'">'+esc(z[1])+'</button>').join('')+'</div>'
   +'<p class="note">RPE : effort de 1 (très facile) à 10 (impossible d\'en faire plus). RIR : répétitions que tu aurais encore pu faire (0 = plus aucune). <button type="button" class="lnk" data-gl="'+(m==='rir'?'rir':'rpe')+'">En savoir plus</button></p>'
   +'<h2 class="t" style="margin-top:22px">Propositions</h2>'+tgl('sugg',S.sugg!==false,'Proposer la première série','D\'après ta dernière fois et ton programme, avec la raison ; tu choisis')}
document.addEventListener('click',e=>{const b=e.target.closest('[data-effm]');if(!b)return;S.eff=b.dataset.effm||'';save();renderSeEd()});
/* ---- proposition pour la première série ---- */
export function lvSugg(e){if(S.sugg===false||!e)return null;const R=pfRows(e.x);if(!R.length)return null;const l=R[R.length-1],tm=isTimed(e.x),L=l.sets.filter(z=>+z.r||+z.sec);if(L.length<2)return null;
  const kgs=[...new Set(L.map(z=>+z.kg||0))];if(kgs.length>1)return null; /* charges différentes d'une série à l'autre : pas de proposition simple */
  const kg=kgs[0],reps=L.map(z=>tm?+z.sec||0:+z.r||0),mn=Math.min(...reps),tg=String(e.p&&e.p.r||'').split('-').map(Number).filter(n=>n>0),lo=tg[0]||0,hi=tg[1]||tg[0]||0;
  const hard=L.some(z=>(+z.rpe||0)>=9.5||(z.rir!==undefined&&z.rir!==''&&z.rir!==null&&+z.rir<=0)),pdc=typeof lbTy==='function'&&lbTy(e.x)==='pdc',inc=kg>0||!pdc?2.5:0;
  if(hard)return {v:tm?{sec:mn,kg}:{r:mn,kg},why:'Effort maximal noté la dernière fois : même charge, mêmes répétitions.'};
  if(tm)return reps.every(r=>r===reps[0])?{v:{sec:reps[0]+5,kg},why:'Toutes les séries à '+reps[0]+' s la dernière fois : 5 secondes de plus.'}:null;
  if(hi&&mn>=hi)return inc?{v:{r:lo||hi,kg:Math.round((kg+inc)*10)/10},why:'Toutes les séries à '+hi+' rép. ou plus la dernière fois : un peu plus de charge, en revenant à '+(lo||hi)+' rép.'}:{v:{r:hi+1,kg},why:'Toutes les séries à '+hi+' rép. ou plus la dernière fois : une répétition de plus.'};
  if(lo&&mn<lo)return {v:{r:mn,kg},why:'Pas toutes les séries à '+lo+' rép. la dernière fois : refaire pareil avant d\'augmenter.'};
  if(!hi&&L.length>=3&&reps.every(r=>r===reps[0]))return {v:{r:reps[0]+1,kg},why:L.length+' séries de '+reps[0]+' rép. réussies la dernière fois : une répétition de plus.'};
  return null}
export function lvSuggHtml(e){if(!e||e.sets.length)return '';const s=lvSugg(e);if(!s)return '';const tm=isTimed(e.x),pdc=typeof lbTy==='function'&&lbTy(e.x)==='pdc';
  const t=(tm?(s.v.sec||0)+' s':(s.v.r||0)+' rép.')+(s.v.kg?' · '+(pdc?'+':'')+fmtN(s.v.kg)+' kg':'');
  return '<div class="ses7sug"><p><span>Proposition</span><b>'+esc(t)+'</b><button type="button" class="tbtn" data-lvsug="1">Utiliser</button></p><small>'+esc(s.why)+'</small></div>'}
document.addEventListener('click',e=>{const b=e.target.closest('[data-lvsug]');if(!b||!lvOn())return;const ex=lvEl(),s=lvSugg(ex);if(!s)return;lvSetVals(Object.assign({},lvNextVals(ex),s.v));lvDraw()});
/* ---- « Ce qui a changé » : 4 dernières semaines et les 4 d'avant, faits observés ---- */
export function pfWhy(x){const R=pfRows(x);if(R.length<4)return '';const a=key(add(T,-27)),b=key(add(T,-55)),cur=R.filter(r=>r.d>=a),prev=R.filter(r=>r.d>=b&&r.d<a);if(cur.length<2||prev.length<2)return '';
  const tm=isTimed(x),kgOn=R.some(r=>r.kg>0),u=tm?' s':kgOn?' kg':' rép.',best=L=>Math.max(...L.map(r=>tm?r.sec:kgOn?r.kg:r.r)),sets=L=>L.reduce((s,r)=>s+(r.n||0),0);
  const rows=[['Meilleure série',fmtN(best(prev))+u,fmtN(best(cur))+u],['Séances',String(prev.length),String(cur.length)],['Séries au total',String(sets(prev)),String(sets(cur))]];
  const rc=typeof RC==='function'?RC():{},avg=(f,t,k)=>{const L=Object.keys(rc).filter(d=>d>=f&&d<t).map(d=>+rc[d][k]).filter(v=>v>0);return L.length>=3?Math.round(L.reduce((s,v)=>s+v,0)/L.length*10)/10:null};
  [['sq','Sommeil (qualité)'],['fa','Fatigue']].forEach(z=>{const p=avg(b,a,z[0]),c=avg(a,'9999',z[0]);if(p!==null&&c!==null)rows.push([z[1],fmtN(p)+' / 5',fmtN(c)+' / 5'])});
  return '<div class="pf7why"><b>Ce qui a changé</b><small>4 dernières semaines, comparées aux 4 précédentes</small><table><thead><tr><th></th><th>Avant</th><th>Maintenant</th></tr></thead><tbody>'
    +rows.map(r=>'<tr><td>'+esc(r[0])+'</td><td>'+esc(r[1])+'</td><td><b>'+esc(r[2])+'</b></td></tr>').join('')+'</tbody></table><p>Des faits observés sur tes données, pas une cause ni un diagnostic.</p></div>'}
