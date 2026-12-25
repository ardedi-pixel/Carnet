/* ===================== v9.3 : Progrès > Records, une ligne par record =====================
   Avant : une grande carte par record (73 boutons, 5 écrans). Maintenant : une ligne par exercice, le dernier battu en premier ;
   toucher ouvre sa fiche (71_fiche.mjs), où l'on peut ajuster ou supprimer le record.
   S.recs = [{id, name, unit:'reps'|'kg'|'sec', hist:[{d,v}], beat}] (inchangé). */
import { $, S, esc, fmtN, parse, TK, arr, ico, unitL, save, snack, checkGoals, goalKeep, goalTxt, boomMsg, addExercise, isTimed, isLoad, recTop, renderGoals, renderTests, fxDraw, fxDate, prRefresh, emptyArt, TRASH } from './app'
let all=false,U=null;
const NR=8;
export function renderRecs(){const o=S.exg.flatMap(g=>g[1]);$('rEx').innerHTML='<option value="">Choisis un exercice…</option>'+o.filter(n=>!S.recs.some(r=>r.name===n)).map(n=>'<option>'+esc(n)+'</option>').join('')+'<option value="__autre">Autre…</option>';
  const L=S.recs.map(r=>({r,t:recTop(r)})).sort((a,b)=>a.t.d<b.t.d?1:a.t.d>b.t.d?-1:0),n=L.length;
  $('rList').innerHTML=n?'<div class="rw9">'+(all?L:L.slice(0,NR)).map(({r,t})=>'<button type="button" class="rw9b" data-fx="'+esc(r.name)+'"><span class="rw9n"><b>'+esc(r.name)+'</b><small>'+esc(fxDate(t.d))+'</small></span><span class="rw9d"><b>'+esc(fmtN(t.v)+' '+unitL(r.unit))+'</b>'+(t.p>0?'<small>'+esc('avant '+fmtN(t.p))+'</small>':'')+'</span>'+ico('chev')+'</button>').join('')+'</div>'+(n>NR?'<button type="button" class="st9m" data-rcall="1">'+(all?'Afficher moins':'Voir les '+n+' records')+'</button>':'')
    :emptyArt('Aucun record','Ajoute tes max : tractions, dips, bench press… Tu verras ta progression au fil des mois.','flex')}
/* v7.6 : changer un record (+, −, saisie) n'ouvre pas l'écran « Nouveau record » : un message court avec « Annuler »
   (plusieurs touches de suite = une seule annulation, qui remet la valeur d'avant).
   v9.3 : vers le haut = un nouveau record, aujourd'hui ; vers le bas = une erreur corrigée : ce qui dépassait est retiré, la bonne valeur garde sa date
   (avant, l'erreur restait le record : liste, objectifs et « Nouveau record » continuaient de s'y fier), et le test max qui l'avait donnée suit */
function setRec(r,v){v=Math.max(0,Math.round(v*10)/10);
  if(!U||U.id!==r.id||$('snack').hidden)U={id:r.id,hist:JSON.stringify(r.hist),beat:r.beat||0,tests:Object.keys(S.tests).filter(m=>S.tests[m]&&S.tests[m][r.name]).map(m=>[m,S.tests[m][r.name]]),gk:goalKeep()};
  /* chaque touche repart de l'état d'avant la première : « − » puis « + » redonne le même record, à la même date */
  const u=U;back(u);const H=r.hist,last=H[H.length-1],m=recTop(r).v,up=v>m;
  if(up){if(last.d===TK)last.v=v;else H.push({d:TK,v});r.beat=u.beat+1}
  else if(v<m){const d=H.filter(h=>h.v>v).map(h=>h.d).sort()[0];r.hist=H.filter(h=>h.v<=v);if(!r.hist.some(h=>h.v===v))r.hist.push({d,v});r.beat=Math.max(0,u.beat-(H.length-r.hist.length));
    if(r.unit==='reps')H.forEach(h=>{const t=h.v>v&&S.tests[h.d.slice(0,7)];if(t&&+t[r.name]===h.v)t[r.name]=v})}
  const gh=checkGoals();save();again();
  snack(up?(r.unit==='kg'?'Bien joué ! Charge augmentée':'Bien joué ! Nouveau record'):'Record mis à jour','Annuler',()=>{U=null;if(back(u)){save();again()}},3500);
  if(gh.length)setTimeout(()=>boomMsg('Objectif atteint !',goalTxt(gh[0])),600)}
function back(u){const x=S.recs.find(q=>q.id===u.id);if(!x)return false;x.hist=JSON.parse(u.hist);x.beat=u.beat;u.tests.forEach(([m,v])=>{if(S.tests[m])S.tests[m][x.name]=v});u.gk();return true}
function again(){if(!$('vRe').hidden){renderTests();renderRecs();renderGoals()}prRefresh();fxDraw()}
/* « Ajuster le record », dans la fiche d'un exercice */
export function recEdit(r){const u=unitL(r.unit),v=recTop(r).v;return '<details class="sk8x" data-k="rec"><summary><span>Ajuster le record</span><small>'+esc(fmtN(v)+' '+u)+'</small></summary>'
  +'<div class="rv"><button type="button" class="pm" data-rcx="-1" data-rci="'+esc(r.id)+'" aria-label="Moins 1">−</button><label class="big"><input type="text" inputmode="decimal" autocomplete="off" value="'+fmtN(v)+'" data-rcv="'+esc(r.id)+'" aria-label="'+esc('Record '+r.name)+'"><span>'+u+'</span></label><button type="button" class="pm plus" data-rcx="1" data-rci="'+esc(r.id)+'" aria-label="Plus 1">+</button></div>'
  +'<p class="st9n">Il se met à jour tout seul quand tu notes tes séances. Baisse-le seulement pour corriger une erreur.</p><button type="button" class="btn ghost sm" data-rcx="del" data-rci="'+esc(r.id)+'">'+TRASH+'<span>Supprimer ce record</span></button></details>'}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-rcx],[data-rcall],#rAdd');if(!b)return;const d=b.dataset;
  if(d.rcall){all=!all;renderRecs();if(!all)$('rcP').scrollIntoView({block:'nearest'});return}
  if(b.id==='rAdd'){let n=$('rEx').value;const msg=t=>{$('rMsg').textContent=t};if(n==='__autre')n=addExercise($('rOther').value);const v=parseFloat(String($('rVal').value).replace(',','.'));if(!n){msg('Choisis un exercice.');return}if(!(v>0)){msg('Entre ta valeur actuelle.');return}if(S.recs.some(r=>r.name===n)){msg('Ce record existe déjà.');return}
    S.recs.push({id:'r'+Date.now().toString(36),name:n,unit:$('rUnit').value,hist:[{d:TK,v}]});$('rUnit').value='reps';$('rVal').value='';$('rOther').value='';$('rOther').hidden=true;msg('');save();$('rForm').open=false;again();return}
  const r=S.recs.find(q=>q.id===d.rci);if(!r)return;
  if(d.rcx==='del'){const i=S.recs.indexOf(r),gk=goalKeep();S.recs.splice(i,1);checkGoals();save();again();snack('Record supprimé','Annuler',()=>{if(!S.recs.includes(r))S.recs.splice(Math.min(i,S.recs.length),0,r);gk();save();again()});return}
  setRec(r,recTop(r).v+(+d.rcx))});
document.addEventListener('change',e=>{const t=e.target;if(t.id==='rEx'){$('rOther').hidden=t.value!=='__autre';if(t.value&&t.value!=='__autre')$('rUnit').value=isTimed(t.value)?'sec':isLoad(t.value)?'kg':'reps';return}
  if(!t.dataset||t.dataset.rcv===undefined)return;const r=S.recs.find(q=>q.id===t.dataset.rcv),v=parseFloat(String(t.value).replace(',','.'));if(!r)return;if(v>=0&&v!==recTop(r).v)setRec(r,v);else t.value=fmtN(recTop(r).v)});
