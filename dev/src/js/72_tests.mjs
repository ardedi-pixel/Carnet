/* ===================== v9.3 : test max du mois (Progrès > Records) =====================
   Demande de Diego (2026-12-23) : « pouvoir cliquer sans que ça ouvre mon clavier ».
   - Toucher Tractions, Pompes ou Dips montre sa courbe, rien d'autre : ce sont des boutons, plus des champs.
   - « Noter décembre » (ou « Modifier décembre ») transforme la même rangée en champs ; « Annuler » revient en arrière.
   - v9.2.1 : une seule rangée de noms ; ce qui est tapé reste tapé (brouillon de la session), oublié une fois enregistré.
   Données : S.tests = {'2026-12':{Tractions:13,Pompes:38,Dips:22}}. */
import { S, $, esc, obj, TK, T, mName, parse, LOC, fmtN, save, toast, autoRecs, checkGoals, celebrate, boomMsg, goalTxt, grLine } from './app'
const TESTS=['Tractions','Pompes','Dips'],DK='carnet-tst';
let sel=TESTS[0],ed=false;
const mk=()=>TK.slice(0,7),months=x=>Object.keys(S.tests).filter(k=>/^\d{4}-\d\d$/.test(k)&&S.tests[k]&&+S.tests[k][x]>0).sort();
const lab=k=>parse(k+'-01').toLocaleDateString(LOC(),{month:'short'});
function draft(){try{const d=JSON.parse(sessionStorage.getItem(DK)||'null');if(d&&d.m===mk()&&d.v)return d.v}catch(e){}return null}
function keep(){const v={};document.querySelectorAll('[data-tst]').forEach(i=>{v[i.dataset.tst]=i.value});try{sessionStorage.setItem(DK,JSON.stringify({m:mk(),v}))}catch(e){}}
function drop(){try{sessionStorage.removeItem(DK)}catch(e){}}
/* case d'un exercice : dernier résultat, et l'écart avec le test d'avant */
function tile(x){const L=months(x),k=L[L.length-1],p=L[L.length-2],v=k?+S.tests[k][x]:0,d=p?v-S.tests[p][x]:0;
  return '<button type="button" class="tstt" data-tstv="'+esc(x)+'" aria-pressed="'+(x===sel)+'"><span>'+esc(x)+'</span><b>'+(k?fmtN(v):'–')+'</b><small>'+esc(!k?'pas encore':k!==mk()?'en '+lab(k):!p?'premier test':d?(d>0?'+':'−')+fmtN(Math.abs(d))+' depuis '+lab(p):'stable')+'</small></button>'}
function field(x,cur,dr){return '<label>'+esc(x)+'<input type="text" inputmode="numeric" autocomplete="off" maxlength="3" data-tst="'+esc(x)+'" value="'+esc(dr&&dr[x]!==undefined?dr[x]:cur[x]||'')+'" placeholder="–"></label>'}
export function renderTests(){const box=$('tstBox');if(!box)return;const cur=obj(S.tests[mk()]),dr=draft(),mn=mName(T.getFullYear(),T.getMonth(),'long'),done=Object.keys(cur).length>0,any=TESTS.some(x=>months(x).length);if(dr)ed=true;
  box.innerHTML='<h2 class="t">Test max du mois</h2><p class="findsub">Une fois par mois, fais le maximum de répétitions propres en une seule série, et note-le ici.</p>'
    +(ed?'<div class="tst">':'<div class="tst" role="group" aria-label="Voir la courbe">')+TESTS.map(x=>ed?field(x,cur,dr):tile(x)).join('')+'</div>'
    +(ed?'<div class="tsta"><button type="button" class="btn ghost" data-tsta="no">Annuler</button><button type="button" class="btn" id="tstSave">Enregistrer</button></div>':(any?'<div id="cTst"></div><p class="note" id="tstN" hidden></p>':'')
      +'<button type="button" class="btn'+(done?' ghost':'')+' tstb" data-tsta="ed">'+esc((done?'Modifier ':'Noter ')+mn)+'</button>');
  if(!ed&&any)graph()}
function graph(){const L=months(sel),n=$('tstN'),c=$('cTst');if(!c)return;c.hidden=L.length<2;n.hidden=L.length>=2;
  if(L.length<2){n.textContent=L.length?'La courbe apparaîtra au deuxième test.':'Pas encore de test pour cet exercice.';return}
  const g=S.goals.find(z=>z.ex===sel&&z.unit==='reps'&&!z.done);
  grLine(c,L.map(k=>({d:k+'-01',v:+S.tests[k][sel],a:fmtN(S.tests[k][sel])+' rép.',b:parse(k+'-01').toLocaleDateString(LOC(),{month:'long',year:'numeric'})})),{int:1,h:180,lab:sel,fmt:v=>fmtN(v),goal:g?{v:+g.target,l:'objectif '+fmtN(g.target)}:null})}
function saveTests(){const o={},perf={};document.querySelectorAll('[data-tst]').forEach(i=>{const v=Math.min(999,parseInt(i.value,10)||0);if(v>0){o[i.dataset.tst]=v;perf[i.dataset.tst]={s:1,r:v,kg:0,sec:0}}});
  if(!Object.keys(o).length){toast('Entre au moins un résultat');return}
  drop();ed=false;S.tests[mk()]=o;const beat=autoRecs(perf,TK),gh=checkGoals();save();renderTests();
  if(beat)celebrate(beat.name,beat.v,beat.unit);else if(gh.length)boomMsg('Objectif atteint !',goalTxt(gh[0]));else boomMsg('Test max enregistré !',Object.entries(o).map(e=>e[0]+' '+e[1]).join(' · '))}
document.addEventListener('click',e=>{const b=e.target.closest('[data-tstv],[data-tsta],#tstSave');if(!b)return;
  if(b.id==='tstSave'){saveTests();return}
  if(b.dataset.tstv){sel=b.dataset.tstv;document.querySelectorAll('[data-tstv]').forEach(t=>t.setAttribute('aria-pressed',String(t===b)));graph();return}
  ed=b.dataset.tsta==='ed';if(!ed)drop();renderTests();if(ed){const i=document.querySelector('[data-tst="'+sel+'"]');if(i){i.focus();i.select()}}});
document.addEventListener('input',e=>{if(e.target.dataset&&e.target.dataset.tst!==undefined)keep()});
