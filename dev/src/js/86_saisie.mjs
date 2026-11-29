/* ===================== v8.6 (audit) : saisie plus rapide =====================
   « Reprendre la dernière fois » : copie séries, répétitions (ou secondes) et charge de la dernière séance de l'exercice
   dans le formulaire, en un geste ; tout reste modifiable. Rien n'est rempli sans le geste de la personne. */
/* module isolé (v8.7) : seuls pfReprise, exNotesOf et exNotesHtml sont visibles ailleurs */
import { S, form, lastPerfOf, isTimed, drawPerf, fDetSum, norm, arr, esc, ico, closeSheet, noteOpen } from './app'
export function pfReprise(x){const lp=lastPerfOf(x);if(!lp||!form)return false;const L=Array.isArray(lp.sets)&&lp.sets.length?lp.sets:null,f=L?L[0]:lp,o={};
  const s=+lp.s||(L?L.length:0),r=+f.r||+lp.r||0,kg=+f.kg||+lp.kg||0,sec=+f.sec||+lp.sec||0;if(s)o.s=s;if(isTimed(x)){if(sec)o.sec=sec}else if(r)o.r=r;if(kg)o.kg=kg;
  form.perf[x]=Object.assign({},form.perf[x]||{},o);return true}
document.addEventListener('click',e=>{const b=e.target.closest('[data-pfre]');if(!b||!form)return;e.preventDefault();const x=form.ex[+b.dataset.pfre];if(x&&pfReprise(x)){drawPerf();if(typeof fDetSum==='function')try{fDetSum()}catch(er){}}});
/* v8.6 (audit) : liens notes ↔ exercices : la fiche d'un exercice montre les notes du carnet qui en parlent, et en crée une en un geste */
export function exNotesOf(x){const k=norm(x);return arr(S.carnet).filter(n=>norm((n.t||'')+' '+(n.b||'')).includes(k)).sort((a,b)=>(b.u||0)-(a.u||0))}
export function exNotesHtml(x){const L=exNotesOf(x);return '<div class="lb8nb">'+L.slice(0,4).map(n=>'<button type="button" class="lb8nbi" data-nbgo="'+esc(n.id)+'"><b class="notr">'+esc(n.t||'Sans titre')+'</b>'+(n.b?'<small class="notr">'+esc(String(n.b).replace(/\s+/g,' ').slice(0,70))+'</small>':'')+'</button>').join('')
  +'<button type="button" class="btn ghost sm" data-nbnew="'+esc(x)+'">'+ico('add')+' Note dans le carnet</button></div>'}
document.addEventListener('click',e=>{const b=e.target.closest('[data-nbgo],[data-nbnew]');if(!b)return;const d=b.dataset,id=d.nbgo,x=d.nbnew;closeSheet();
  if(location.hash!=='#carnet')location.hash='#carnet';setTimeout(()=>{try{if(typeof noteOpen==='function')noteOpen(id||'',id?undefined:{c:'ex',t:x})}catch(er){}},320)});
