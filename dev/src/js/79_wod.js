/* ===================== v8.2 : résultats EMOM, AMRAP et For Time =====================
   Séance : wod = {k:'emom'|'amrap'|'ft', n (nom facultatif), min (durée), rd (tours), rpm (rép. par tour, EMOM),
   tot (total de rép.), xr (rép. en plus, AMRAP), t (temps en secondes, For Time), rl:[rép. de chaque tour] (EMOM, facultatif)}.
   Saisie dans « Détails » du formulaire ; comparaison avec les tentatives précédentes du même WOD (même nom, sinon même
   format et même durée) dans Progrès > Stats. Rien n'est calculé quand il manque des données. */
const WODK=[['emom','EMOM'],['amrap','AMRAP'],['ft','For Time']];
function wodOf(s){const w=s&&s.wod;return w&&w.k?w:null}
const wodN=w=>WODK.find(k=>k[0]===w.k)?WODK.find(k=>k[0]===w.k)[1]:'';
function wodTot(w){if(+w.tot>0)return +w.tot;if(w.k==='emom'&&+w.rd>0&&+w.rpm>0)return w.rd*w.rpm;if(Array.isArray(w.rl)&&w.rl.length)return w.rl.reduce((a,b)=>a+b,0);return 0}
function wodParts(w){if(!w)return [];const P=[];const t=wodTot(w);
  if(w.k==='emom'){if(+w.min)P.push(w.min+' min');if(+w.rd)P.push(w.rd+' tours');if(+w.rpm)P.push(w.rpm+' rép. par tour');if(t)P.push(t+' rép. au total')}
  else if(w.k==='amrap'){if(+w.min)P.push(w.min+' min');if(+w.rd)P.push(w.rd+' tours');if(+w.xr)P.push('+'+w.xr+' rép.');if(t)P.push(t+' rép. au total')}
  else{if(+w.t)P.push(mmss(+w.t));if(+w.rd)P.push(w.rd+' tours');if(t)P.push(t+' rép. au total')}
  return P}
function wodHtml(w,cls){if(!w)return '';const P=wodParts(w);return '<p class="'+(cls||'wod8l')+'"><b>'+esc(wodN(w))+'</b>'+(w.n?'<span class="notr"> « '+esc(w.n)+' »</span>':'')+P.map(x=>'<span> · </span><span>'+esc(x)+'</span>').join('')+'</p>'}
/* régularité (EMOM, si les répétitions de chaque tour sont notées) : descriptive seulement */
function wodReg(w){const L=Array.isArray(w.rl)?w.rl.filter(v=>v>=0):[];if(L.length<3)return '';const mn=Math.min(...L),mx=Math.max(...L);return mn===mx?'Même nombre à chaque tour ('+mn+' rép.)':'De '+mn+' à '+mx+' rép. selon les tours'}
/* ---- formulaire (dans « Détails ») ---- */
function wodForm(){const box=$('cWod');if(!box||!form)return;const w=form.wod||{},k=w.k||'';
  const f=(id,lab,ph,v,mode)=>'<label class="pl7f"><small>'+lab+'</small><input class="pl7in" data-wf="'+id+'" '+(mode==='t'?'':'type="text" inputmode="numeric" autocomplete="off" min="0"')+' value="'+esc(v===undefined||v===null?'':String(v))+'" placeholder="'+ph+'"></label>';
  let h='<h5>Format <small>facultatif</small>'+glQ(k==='amrap'?'amrap':k==='ft'?'fortime':'emom')+'</h5><div class="chips" role="group" aria-label="Format">'+[['','Aucun']].concat(WODK).map(z=>'<button type="button" class="chip" data-wk="'+z[0]+'" aria-pressed="'+(k===z[0])+'">'+esc(z[1])+'</button>').join('')+'</div>';
  if(k){h+='<div class="wod8f">'+'<label class="pl7f wod8n"><small>Nom (facultatif)</small><input class="pl7in" data-wf="n" data-wt="1" maxlength="40" value="'+esc(w.n||'')+'" placeholder="'+(k==='ft'?'Ex. Cindy, 100 tractions…':'Ex. EMOM tractions')+'"></label>';
    if(k==='emom')h+='<div class="pl7f2">'+f('min','Durée (min)','12',w.min)+f('rd','Tours','12',w.rd)+'</div><div class="pl7f2">'+f('rpm','Rép. par tour','8',w.rpm)+f('tot','Total de rép.',(+w.rd&&+w.rpm)?String(w.rd*w.rpm):'96',w.tot)+'</div>'
      +'<label class="pl7f"><small>Rép. de chaque tour (facultatif, ex. 8,8,7,7)</small><input class="pl7in" data-wf="rl" data-wt="1" maxlength="160" value="'+esc((w.rl||[]).join(','))+'" placeholder="8,8,8,7,7,6"></label>';
    else if(k==='amrap')h+='<div class="pl7f2">'+f('min','Durée (min)','15',w.min)+f('rd','Tours complets','6',w.rd)+'</div><div class="pl7f2">'+f('xr','Rép. en plus','12',w.xr)+f('tot','Total de rép.','–',w.tot)+'</div>';
    else h+='<div class="pl7f2"><label class="pl7f"><small>Temps (min)</small><input class="pl7in" type="text" inputmode="numeric" autocomplete="off" min="0" data-wf="tm" value="'+(+w.t?Math.floor(w.t/60):'')+'" placeholder="12"></label><label class="pl7f"><small>Secondes</small><input class="pl7in" type="text" inputmode="numeric" autocomplete="off" min="0" max="59" data-wf="ts" value="'+(+w.t?w.t%60:'')+'" placeholder="30"></label></div>'
      +'<div class="pl7f2">'+f('rd','Tours','5',w.rd)+f('tot','Total de rép.','100',w.tot)+'</div>';
    h+='<div id="wod8prev">'+wodPrevHtml()+'</div></div>'}
  box.innerHTML=h}
function wodPrevHtml(){const w=form&&form.wod;if(!w||!w.k)return '';const prev=wodPrev(w);return prev?'<p class="note wod8p">'+esc(trS('Dernière fois :'))+'</p>'+wodHtml(prev.wod,'wod8l'):''}
function wodPrev(w){const ed=form&&form.editId,L=fS().filter(s=>s.id!==ed&&wodOf(s)&&wodSame(s.wod,w)).sort((a,b)=>a.date<b.date?1:-1);return L[0]||null}
function wodSame(a,b){if(!a||!b||a.k!==b.k)return false;const na=norm(a.n||''),nb=norm(b.n||'');if(na||nb)return na===nb;return a.k==='ft'?true:(+a.min||0)===(+b.min||0)}
function wodClean(w){if(!w||!w.k)return null;const o={k:w.k};['min','rd','rpm','tot','xr','t'].forEach(f=>{const v=Math.round(+w[f]||0);if(v>0)o[f]=v});const n=String(w.n||'').trim().slice(0,40);if(n)o.n=n;
  if(Array.isArray(w.rl)){const L=w.rl.map(v=>Math.round(+v)).filter(v=>v>=0&&isFinite(v)).slice(0,60);if(L.length)o.rl=L}return Object.keys(o).length>1?o:null}
document.addEventListener('click',e=>{const b=e.target.closest('[data-wk]');if(!b||!form)return;const k=b.dataset.wk;form.wod=k?Object.assign({},form.wod||{},{k}):null;
  if(k==='emom'&&!form.types.includes('emom'))form.types.push('emom');wodForm();fDetSum()});
document.addEventListener('input',e=>{const t=e.target;if(!form||!t.dataset||t.dataset.wf===undefined)return;form.wod=form.wod||{};const f=t.dataset.wf,v=t.value;
  if(f==='tm'||f==='ts'){const box=t.closest('.wod8f'),m=+((box.querySelector('[data-wf="tm"]')||{}).value||0),s=+((box.querySelector('[data-wf="ts"]')||{}).value||0);form.wod.t=Math.max(0,Math.round(m*60+Math.min(59,s)));return}
  if(f==='rl'){form.wod.rl=String(v).split(/[,;\s]+/).map(x=>parseInt(x,10)).filter(x=>x>=0);return}
  form.wod[f]=f==='n'?v:(v===''?'':+v);if(f==='n'||f==='min'){const b=$('wod8prev');if(b)b.innerHTML=wodPrevHtml()}});
/* ---- Progrès > Stats : résultats et comparaison avec la fois d'avant ---- */
function wodPanel(){const box=$('wod8');if(!box)return;const L=fS().filter(s=>wodOf(s)).sort((a,b)=>a.date<b.date?1:-1);if(!L.length){box.hidden=true;box.innerHTML='';return}box.hidden=false;
  const groups=[];L.forEach(s=>{let g=groups.find(g=>wodSame(g[0].wod,s.wod));if(!g){g=[];groups.push(g)}g.push(s)});
  const better=(a,b)=>a.k==='ft'?(+a.t&&+b.t?(a.t<b.t?1:a.t>b.t?-1:0):0):a.k==='amrap'?(((+a.rd||0)*1000+(+a.xr||0))-((+b.rd||0)*1000+(+b.xr||0))):(wodTot(a)-wodTot(b));
  box.innerHTML='<h2 class="t">EMOM, AMRAP, For Time</h2>'+groups.slice(0,6).map(g=>{const last=g[0],prev=g[1],best=g.reduce((b,s)=>better(s.wod,b.wod)>0?s:b,g[0]),c=prev?better(last.wod,prev.wod):0;
    let cmp='';if(prev){if(last.wod.k==='ft'&&+last.wod.t&&+prev.wod.t){const d=last.wod.t-prev.wod.t;cmp=d<0?'<b class="up">'+esc('−'+mmss(-d))+'</b>':d>0?'<b class="down">'+esc('+'+mmss(d))+'</b>':'<b>=</b>'}
      else{const dt=wodTot(last.wod)-wodTot(prev.wod);if(wodTot(last.wod)&&wodTot(prev.wod))cmp='<b class="'+(dt>=0?'up':'down')+'">'+(dt>0?'+':dt<0?'−':'')+Math.abs(dt)+' '+esc(trS('rép.'))+'</b>'}}
    return '<div class="wod8g">'+wodHtml(last.wod,'wod8h')+'<p class="wod8m"><span>'+esc(dLong(last.date))+'</span>'+(cmp?'<span> · </span><span>'+esc(trS('par rapport à la fois d\'avant'))+'</span> '+cmp:'')+'</p>'
      +(last.wod.k==='emom'&&wodReg(last.wod)?'<p class="wod8m">'+esc(wodReg(last.wod))+'</p>':'')
      +(g.length>1?'<p class="wod8m"><span>'+esc(g.length+' tentatives')+'</span>'+(best!==last?'<span> · </span><span>'+esc('Meilleur : '+dLong(best.date))+'</span>':'<span> · </span><span>Meilleur résultat</span>')+'</p>':'')+'</div>'}).join('')}
