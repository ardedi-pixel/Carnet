/* ===================== v8.0 : journal de récupération (sommeil, énergie, fatigue, courbatures, motivation, stress) =====================
   S.recov (clé dans EXTRA) : { 'AAAA-MM-JJ': {sq, sh, en, fa, so, mo, st, rc, mu:[groupes], u} }
   - Notes de 1 à 5 (sq qualité du sommeil, en énergie, fa fatigue, so courbatures, mo motivation, st stress, rc récupération),
     sh = durée du sommeil (h), mu = groupes musculaires fatigués. Tout est facultatif ; rien n'est déduit ni conseillé.
   - Tendances : seulement descriptives, à partir des jours notés (au moins 5 jours notés et 3 séances) ; jamais de cause
     ni de diagnostic. */
if(!EXTRA.includes('recov'))EXTRA.push('recov');
const RCF=[['sq','Qualité du sommeil'],['en','Énergie'],['fa','Fatigue'],['so','Courbatures'],['mo','Motivation'],['st','Stress'],['rc','Récupération']];
function RC(){S.recov=S.recov&&typeof S.recov==='object'?S.recov:{};return S.recov}
function rcDay(k){return RC()[k]||null}
/* feuille « Comment tu te sens ? » (aujourd'hui ou un autre jour) */
let rcK='';
function rcSheet(k){rcK=k||TK;const r=Object.assign({},rcDay(rcK)||{}),mu=r.mu||[];
  const row=(f,l)=>'<div class="rc7r"><span>'+l+'</span><div class="rc7n" role="group" aria-label="'+esc(l)+'">'+[1,2,3,4,5].map(n=>'<button type="button" class="rc7b'+(r[f]===n?' on':'')+'" data-rcf="'+f+':'+n+'" aria-pressed="'+(r[f]===n)+'">'+n+'</button>').join('')+'</div></div>';
  openSheet('<h3>Récupération</h3><p class="findsub">'+esc(rcK===TK?'Aujourd\'hui':fmtDay(parse(rcK)))+'<span> · </span><span>1 = très bas, 5 = très haut. Tout est facultatif.</span></p>'
    +'<label class="pl7f"><small>Durée du sommeil (heures)</small><input type="text" inputmode="decimal" autocomplete="off" min="0" max="16" step="0.25" class="pl7in" id="rcSh" value="'+String(r.sh||'').replace('.',DEC())+'" placeholder="7,5"></label>'
    +RCF.map(z=>row(z[0],z[1])).join('')
    +'<h5 class="h5">Groupes musculaires fatigués</h5><div class="rc7mu">'+(typeof ANG!=='undefined'?ANG:[]).map(g=>'<button type="button" class="chip sm'+(mu.includes(g)?' on':'')+'" data-rcm="'+esc(g)+'" aria-pressed="'+mu.includes(g)+'">'+esc(g)+'</button>').join('')+'</div>'
    +'<div class="acts">'+(rcDay(rcK)?'<button type="button" class="btn ghost" data-rca="del">Effacer ce jour</button>':'')+'<button type="button" class="btn" data-rca="ok">Enregistrer</button></div>')}
function rcRead(){const r=Object.assign({},rcDay(rcK)||{});document.querySelectorAll('#gbox .rc7b.on').forEach(b=>{const [f,n]=b.dataset.rcf.split(':');r[f]=+n});
  RCF.forEach(z=>{if(!document.querySelector('#gbox .rc7b.on[data-rcf^="'+z[0]+':"]'))delete r[z[0]]});const sh=parseFloat(String(($('rcSh')||{}).value||'').replace(',','.'));if(sh>0)r.sh=Math.min(16,sh);else delete r.sh;
  r.mu=[...document.querySelectorAll('#gbox [data-rcm].on')].map(b=>b.dataset.rcm);if(!r.mu.length)delete r.mu;r.u=Date.now();return r}
document.addEventListener('click',e=>{const b=e.target.closest('[data-rcf],[data-rcm],[data-rca],[data-rcopen]');if(!b)return;
  if(b.dataset.rcopen!==undefined){rcSheet(b.dataset.rcopen||TK);return}
  if(b.dataset.rcf){const [f]=b.dataset.rcf.split(':'),on=b.classList.contains('on');document.querySelectorAll('#gbox [data-rcf^="'+f+':"]').forEach(x=>{x.classList.remove('on');x.setAttribute('aria-pressed','false')});if(!on){b.classList.add('on');b.setAttribute('aria-pressed','true')}return}
  if(b.dataset.rcm){b.classList.toggle('on');b.setAttribute('aria-pressed',b.classList.contains('on'));return}
  if(b.dataset.rca==='ok'){const r=rcRead(),has=Object.keys(r).some(k=>k!=='u');const bk=rcDay(rcK);if(has)RC()[rcK]=r;else delete RC()[rcK];save();closeSheet();rcRefresh();snack('Récupération notée','Annuler',()=>{if(bk)RC()[rcK]=bk;else delete RC()[rcK];save();rcRefresh()});return}
  if(b.dataset.rca==='del'){const bk=rcDay(rcK);delete RC()[rcK];save();closeSheet();rcRefresh();snack('Jour effacé','Annuler',()=>{RC()[rcK]=bk;save();rcRefresh()});return}});
function rcRefresh(){try{if(!$('vHome').hidden&&typeof renderHome==='function')renderHome()}catch(e){}try{if(typeof rcPanel==='function')rcPanel()}catch(e){}}
/* ---- accueil : ligne « Récupération » (une touche pour noter) ---- */
function rcHome(){const r=rcDay(TK);return '<button type="button" class="rc7home" data-rcopen="'+TK+'"><span class="rc7hi">'+ico('moon')+'</span><span><b>Récupération</b><small>'+esc(r?spJn([r.sq?'Sommeil '+r.sq+'/5':'',r.sh?fmtN(r.sh)+' h':'',r.en?'Énergie '+r.en+'/5':'',r.fa?'Fatigue '+r.fa+'/5':'']):'Comment tu te sens aujourd\'hui ?')+'</small></span><span class="chev">›</span></button>'}
/* ---- Progrès > Stats : courbes et tendances descriptives ---- */
/* v9.3 : dans une ligne à ouvrir de Progrès > Stats, avec la moyenne de sommeil en résumé ; même moteur de graphique que le reste */
function rcPanel(){const box=$('rc7'),sm=$('stVs');if(!box)return;const R=RC(),days=Object.keys(R).sort(),last=days.filter(k=>k>=key(add(T,-27)));
  if(!days.length){if(sm)sm.textContent='à noter';box.innerHTML='<p class="st9n">Note ton sommeil, ton énergie et ta fatigue (1 à 5) : leur évolution apparaîtra ici, à côté de ton entraînement.</p><button type="button" class="btn sm" data-rcopen="'+TK+'">Noter aujourd\'hui</button>';return}
  const avg=(L,f)=>{const v=L.map(k=>R[k][f]).filter(x=>x>0);return v.length?Math.round(v.reduce((a,b)=>a+b,0)/v.length*10)/10:null},F=[['sq','Sommeil'],['en','Énergie'],['fa','Fatigue'],['rc','Récupération']];
  const tiles=F.map(z=>{const a=avg(last,z[0]);return a===null?'':'<div><b>'+fmtN(a)+'</b><span>'+z[1]+'</span></div>'}).join('')+(avg(last,'sh')!==null?'<div><b>'+fmtN(avg(last,'sh'))+' h</b><span>Sommeil (durée)</span></div>':'');
  if(sm){const a=avg(last,'sq');sm.textContent=a===null?'':'Sommeil '+fmtN(a)+' / 5'}
  /* tendance descriptive : jours de séance vs jours sans, et séances après une nuit notée basse / haute */
  const sd=new Set(S.sessions.map(s=>s.date)),noted=days.filter(k=>R[k].en||R[k].fa||R[k].sq),trainD=noted.filter(k=>sd.has(k)),restD=noted.filter(k=>!sd.has(k));
  let obs='';if(noted.length>=5&&trainD.length>=3&&restD.length>=2){const e1=avg(trainD,'en'),e0=avg(restD,'en'),f1=avg(trainD,'fa'),f0=avg(restD,'fa');
    obs='<div class="an7obs"><b>Ce que disent tes notes</b>'+(e1!==null&&e0!==null?'<small>'+esc('Énergie moyenne : '+fmtN(e1)+' les jours de séance, '+fmtN(e0)+' les autres jours')+'</small>':'')+(f1!==null&&f0!==null?'<small>'+esc('Fatigue moyenne : '+fmtN(f1)+' les jours de séance, '+fmtN(f0)+' les autres jours')+'</small>':'')+'<p>Ce sont des moyennes de tes notes, pas une cause ni un diagnostic.</p></div>'}
  const k=S.rcc||'sq',P=last.filter(d=>R[d][k]>0).map(d=>({d,v:+R[d][k],a:fmtN(+R[d][k])+' / 5',b:dLong(d)}));
  box.innerHTML='<p class="st9n">Moyennes sur 4 semaines, d\'après tes notes (1 à 5).</p><div class="rc7t">'+tiles+'</div>'
    +'<div class="mz8m" role="group" aria-label="Mesure">'+F.map(z=>'<button type="button" data-rcc="'+z[0]+'" aria-pressed="'+(k===z[0])+'">'+z[1]+'</button>').join('')+'</div><div id="rc7c"></div>'+obs
    +'<button type="button" class="btn ghost sm" data-rcopen="'+TK+'">'+(R[TK]?'Modifier aujourd\'hui':'Noter aujourd\'hui')+'</button>';
  if(P.length>1)grLine('rc7c',P,{h:150,int:1,lab:F.find(z=>z[0]===k)[1]});else $('rc7c').innerHTML='<p class="st9n">Au moins deux jours notés pour voir la courbe.</p>'}
document.addEventListener('click',e=>{const b=e.target.closest('[data-rcc]');if(!b)return;S.rcc=b.dataset.rcc;save();rcPanel()});
if(!EXTRA.includes('rcc'))EXTRA.push('rcc');
