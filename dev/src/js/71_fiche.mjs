/* ===================== v9.3 : fiche de progression d'un exercice =====================
   Une feuille ouverte en touchant un exercice (Progrès > Stats, Progrès > Records, bibliothèque « Voir l'analyse »).
   Avant : une liste déroulante au milieu d'une page de 6 écrans, avec sa propre période.
   Ordre : la valeur et sa date, la courbe, la période, l'écart avec avant, ce que montrent les données (plateau, objectif du
   programme atteint deux fois), les records (à ajuster ici), les dernières séances, ce qui a changé sur 4 semaines.
   Le 1RM reste une estimation (« ≈ »). L'appli observe et propose, elle ne change rien sans validation. */
import { $, S, esc, fmtN, LOC, parse, T, TK, arr, ico, unitL, isTimed, lbTy, pfRows, pfMetrics, pfTop, pfTxt, pfMain, perfSets, prPer, prSeg, prEvo, prRows, prFiltTxt, grLine, grPoints, anPlateauHtml, anOverHtml, pfWhy, glQ, recTop, recEdit, openSheet, rowSel } from './app'
let F=null;
const UK={reps:'r',kg:'kg',sec:'sec'};
export const fxDate=(d,y)=>parse(d).toLocaleDateString(LOC(),Object.assign({day:'numeric',month:'long'},y||parse(d).getFullYear()!==T.getFullYear()?{year:'numeric'}:{}));
/* records notés à la main, sans séance chiffrée : leur historique sert de courbe */
function rows(){const A=F.flt?prRows(F.x):pfRows(F.x);if(A.length)return A;const r=S.recs.find(q=>q.name===F.x),k=r&&UK[r.unit];
  return k?arr(r.hist).filter(h=>+h.v>0).slice().sort((a,b)=>a.d<b.d?-1:1).map(h=>Object.assign({d:h.d,kg:0,r:0,sec:0,vol:0,rm:0,as:0,eff:0,n:0,man:1,sets:[{[k]:+h.v}]},{[k]:+h.v})):[]}
export function exSheet(x,o){o=o||{};F={x,k:o.k||prPer().k,m:'',flt:!!o.flt};const R=rows(),P=prPer(F.k);if(P.n&&R.filter(r=>r.d>=P.from).length<2)F.k='0';openSheet('<div class="fx9" id="fx9"></div>');fxDraw();const g=$('gbox');if(g)g.scrollTop=0}
/* redessine la fiche si elle est ouverte (après un record ajusté, une proposition validée, une annulation) */
export function fxDraw(){const box=$('fx9');if(!box||!F||!$('gsheet').classList.contains('open'))return;const x=F.x,R=rows(),rc=S.recs.find(q=>q.name===x),op=[...box.querySelectorAll('details[open]')].map(d=>d.dataset.k),ses=R.filter(r=>!r.man).length;
  let h='<div class="fx9h"><div><h3>'+esc(x)+'</h3><p class="st9n">'+esc(ses?ses+' séance'+(ses>1?'s':'')+' notée'+(ses>1?'s':'')+' depuis le '+fxDate(R[0].d,1):R.length?'Record noté à la main':'')+'</p></div><button type="button" class="ib" data-guide="'+esc(x)+'" aria-label="Fiche technique de l\'exercice">'+ico('info')+'</button></div>'
    +(F.flt?'<p class="st9n">'+esc('Filtre : '+prFiltTxt())+'</p>':'');
  if(!R.length){box.innerHTML=h+'<p class="st9n">Pas encore de chiffres pour cet exercice : note tes séries (répétitions, charge ou durée) dans une séance, sa courbe apparaîtra ici.</p>'+(rc?recEdit(rc):'');return}
  const M=pfMetrics(x,R),P=prPer(F.k),C=P.n?R.filter(r=>r.d>=P.from):R,m0=pfMain(x,C.length?C:R),m=M.some(z=>z[0]===F.m)?F.m:M.some(z=>z[0]===m0)?m0:M[0][0],low=m==='as',E=prEvo(x,P,R,m);F.cur=m;
  if(M.length>1)h+='<div class="mz8m" role="group" aria-label="Mesure">'+M.map(z=>'<button type="button" data-fxm="'+z[0]+'" aria-pressed="'+(z[0]===m)+'">'+z[1]+'</button>').join('')+'</div>';
  h+=(E?'<div id="fx9c"></div>':'<p class="st9n fx9e">'+(C.length?'Pas de valeur pour cette mesure sur la période.':'Aucune séance sur cette période.')+'</p>')+prSeg(P.k,'data-fxp');
  if(E)h+='<p class="fx9d'+(E.s>0?' up':'')+'">'+(E.A?'<b>'+esc(E.t)+'</b><span>'+esc((E.ref==='p'?'comparé '+P.bef:'depuis le '+fxDate(E.d0))+' ('+pfTxt(m,x,E.A)+')')+'</span>':'<span>Une seule séance : l\'évolution apparaîtra dès la prochaine.</span>')+'</p>';
  if(m==='rm')h+='<p class="st9n">1RM estimé (formule d\'Epley) à partir des séries de 1 à 12 répétitions : une estimation, pas une mesure.'+glQ('rm')+'</p>';
  if(m==='eff')h+='<p class="st9n">Charge totale estimée : poids du corps (dernière pesée) + lest − assistance.</p>';
  if(low)h+='<p class="st9n">Assistance (élastique, machine) : plus elle baisse, plus tu progresses.</p>';
  h+=anPlateauHtml(x)+anOverHtml(x);
  /* meilleures valeurs, toutes périodes ; un record noté à la main compte aussi (« meilleur » et « record » disent la même chose) */
  const N={kg:lbTy(x)==='pdc'?'Lest max':'Charge max',r:'Répétitions max',sec:'Durée max',vol:'Volume max (séance)',rm:'1RM estimé max',as:'Assistance la plus faible'},rk=rc?UK[rc.unit]:'';
  h+='<h5 class="h5">Meilleures valeurs</h5><ul class="fx9l">'+['kg','r','sec','rm','vol','as'].map(k=>{let t=pfTop(k,R);const b=rc&&k===rk?recTop(rc):null;if(b&&b.v>t.v)t={v:b.v,r:0,d:b.d};return t.v?'<li><span>'+N[k]+'<small>'+esc(fxDate(t.d))+'</small></span><b>'+esc(pfTxt(k,x,t))+'</b></li>':''}).join('')+'</ul>'+(rc?recEdit(rc):'');
  const L=R.filter(r=>!r.man).slice(-4).reverse();if(L.length)h+='<h5 class="h5">Dernières séances</h5><ul class="fx9l">'+L.map(r=>'<li><span>'+esc(fxDate(r.d))+'</span><b>'+esc(r.real?perfSets({sets:r.sets},x):(r.p.s>1?r.p.s+' × ':'')+(isTimed(x)?r.sec+' s':r.r+' rép.')+(r.kg?' · '+fmtN(r.kg)+' kg':''))+'</b></li>').join('')+'</ul>';
  h+=pfWhy(x);box.innerHTML=h;rowSel(box.querySelector('.mz8m'));box.querySelectorAll('details').forEach(d=>{if(op.includes(d.dataset.k))d.open=true});if(!E)return;
  const g=S.goals.find(q=>q.ex===x&&!q.done&&UK[q.unit]===m),pt=grPoints(E.C,r=>Math.round((+r[m]||0)*10)/10,low).P;
  grLine('fx9c',pt.map(p=>({d:p.d,v:p.v,a:pfTxt(m,x,m==='kg'?pfTop('kg',[p.r]):{v:p.v}),b:fxDate(p.d)})),{h:210,low,int:m==='r'||m==='sec',lab:x,goal:g?{v:+g.target,l:'Objectif '+fmtN(g.target)}:null})}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-fxm],[data-fxp]');if(!b||!F)return;if(b.dataset.fxm)F.m=b.dataset.fxm;else F.k=b.dataset.fxp;fxDraw();const q=document.querySelector(b.dataset.fxm?'[data-fxm="'+b.dataset.fxm+'"]':'[data-fxp="'+b.dataset.fxp+'"]');if(q)q.focus({preventScroll:true})});
