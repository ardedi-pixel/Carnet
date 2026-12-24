/* ===================== v8.6 (audit) : notes du carnet liées aux exercices ===================== */
/* module isolé : seuls les noms exportés sont visibles ailleurs */
import { S, norm, arr, esc, ico, closeSheet, noteOpen } from './app'
/* v8.6 (audit) : liens notes ↔ exercices : la fiche d'un exercice montre les notes du carnet qui en parlent, et en crée une en un geste */
function exNotesOf(x){const k=norm(x);return arr(S.carnet).filter(n=>norm((n.t||'')+' '+(n.b||'')).includes(k)).sort((a,b)=>(b.u||0)-(a.u||0))}
export function exNotesHtml(x){const L=exNotesOf(x);return '<div class="lb8nb">'+L.slice(0,4).map(n=>'<button type="button" class="lb8nbi" data-nbgo="'+esc(n.id)+'"><b class="notr">'+esc(n.t||'Sans titre')+'</b>'+(n.b?'<small class="notr">'+esc(String(n.b).replace(/\s+/g,' ').slice(0,70))+'</small>':'')+'</button>').join('')
  +'<button type="button" class="btn ghost sm" data-nbnew="'+esc(x)+'">'+ico('add')+' Note dans le carnet</button></div>'}
document.addEventListener('click',e=>{const b=e.target.closest('[data-nbgo],[data-nbnew]');if(!b)return;const d=b.dataset,id=d.nbgo,x=d.nbnew;closeSheet();
  if(location.hash!=='#carnet')location.hash='#carnet';setTimeout(()=>{try{if(typeof noteOpen==='function')noteOpen(id||'',id?undefined:{c:'ex',t:x})}catch(er){}},320)});
