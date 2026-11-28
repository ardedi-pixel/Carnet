/* ===================== v8.4 : déséquilibres (observations) et assistant de séance =====================
   Observations seulement descriptives, jamais de diagnostic : muscles opposés, groupes peu travaillés, fréquence,
   gauche / droite (mensurations, exercices notés « gauche » / « droite »). Assez de données exigées. */
const OBSP=[['Pectoraux','Dos','poussée (pectoraux)','tirage (dos)'],['Biceps','Triceps','biceps','triceps'],['Quadriceps','Ischio-jambiers','quadriceps','ischio-jambiers'],['Abdos','Lombaires','abdos','lombaires']];
function obsList(days){const R=anVol(days),L=fS().filter(s=>s.date>=key(add(T,-days+1))),O=[];if(L.length<6||new Set(L.map(s=>wkOf(s.date))).size<3)return null;
  OBSP.forEach(p=>{const a=R[p[0]].v,b=R[p[1]].v;if(a+b<6)return;const r=a&&b?a/b:0;
    if(!b&&a>=6)O.push('Aucune série pour '+p[3]+', '+fmtN(a)+' pour '+p[2]+'.');else if(!a&&b>=6)O.push('Aucune série pour '+p[2]+', '+fmtN(b)+' pour '+p[3]+'.');
    else if(r>=1.6)O.push(fmtN(Math.round(r*10)/10)+' fois plus de séries de '+p[2]+' que de '+p[3]+'.');else if(r<=1/1.6)O.push(fmtN(Math.round(10/r)/10)+' fois plus de séries de '+p[3]+' que de '+p[2]+'.')});
  const mx=Math.max(...ANG.map(g=>R[g].v)),low=ANG.filter(g=>R[g].v<mx*.15);if(mx>0&&low.length&&low.length<ANG.length)O.push('Peu ou pas travaillés : '+low.map(g=>trS(g)).join(', ')+'.');
  const wk=days/7,fr=ANG.map(g=>[g,R[g].d/wk]).filter(z=>z[1]>0),hi=fr.filter(z=>z[1]>=3).map(z=>z[0]),lo=fr.filter(z=>z[1]<1).map(z=>z[0]);
  if(hi.length&&lo.length)O.push('Fréquence : '+hi.map(g=>trS(g)).join(', ')+' 3 jours par semaine ou plus ; '+lo.map(g=>trS(g)).join(', ')+' moins d\'un jour par semaine.');
  const g=arr(obj(S.meas).brasG).slice().sort((a,b)=>a.d<b.d?1:-1)[0],dd=arr(obj(S.meas).brasD).slice().sort((a,b)=>a.d<b.d?1:-1)[0];
  if(g&&dd){const df=Math.round(Math.abs(g.v-dd.v)*10)/10;if(df>=1)O.push('Tour de bras : '+fmtN(df)+' cm d\'écart entre gauche et droite (dernières mesures).')}
  /* exercices notés par côté : « … gauche » / « … droite » (ou « (G) » / « (D) ») */
  const side=x=>{const n=norm(x);const m=n.match(/^(.*?)[\s(-]*(gauche|droite|\(g\)|\(d\)| g| d)\)?$/);return m?{b:m[1].trim(),s:/g/.test(m[2])&&!/droite/.test(m[2])?'G':'D'}:null};
  const by={};allEx().forEach(x=>{const z=side(x);if(z){by[z.b]=by[z.b]||{};by[z.b][z.s]=x}});
  Object.values(by).forEach(o=>{if(!o.G||!o.D)return;const bG=Math.max(0,...L.map(s=>bilBest(s,o.G)).filter(Boolean).map(v=>v.v)),bD=Math.max(0,...L.map(s=>bilBest(s,o.D)).filter(Boolean).map(v=>v.v));if(bG&&bD&&Math.abs(bG-bD)/Math.max(bG,bD)>=.15)O.push(o.G+' : '+fmtN(bG)+' ; '+o.D+' : '+fmtN(bD)+' (meilleurs de la période).')});
  return O}
function obsHtml(days){const O=obsList(days);if(O===null)return '<div class="an7obs"><b>Équilibre</b><small>Pas assez de données pour des observations (au moins 6 séances sur 3 semaines).</small></div>';
  if(!O.length)return '<div class="an7obs"><b>Équilibre</b><small>Rien de marquant sur la période.</small></div>';
  return '<div class="an7obs"><b>Équilibre : ce que montrent tes séances</b>'+O.map(o=>'<small>'+esc(o)+'</small>').join('')+'<p>Des observations sur tes données, pas un diagnostic.</p></div>'}
/* ---- assistant de séance : une proposition à partir de la bibliothèque, facultative et modifiable ---- */
const ASG=[['haut','Haut du corps',['Pectoraux','Dos','Épaules','Biceps','Triceps']],['bas','Bas du corps',['Quadriceps','Ischio-jambiers','Fessiers','Mollets']],['tout','Tout le corps',ANG],['push','Poussée',['Pectoraux','Épaules','Triceps']],['pull','Tirage',['Dos','Biceps','Avant-bras']],['abdos','Gainage',['Abdos','Lombaires']]];
const AST=[['force','Force',[5,'3-5',180]],['hyp','Volume',[4,'8-12',90]],['endu','Endurance',[3,'15-20',60]],['skill','Technique et skills',[5,'3-5',120]]];
let asO={g:'haut',min:45,t:'hyp',eq:null},asP=[];
function asPlannedWeek(){const P=typeof PLN==='function'?PLN():{it:[]},w=wkOf(TK),V={};ANG.forEach(g=>V[g]=0);P.it.filter(i=>wkOf(i.d)===w&&i.d>=TK&&!i.sid&&(i.st||'plan')!=='skip').forEach(i=>(i.sn&&i.sn.ex||[]).forEach(e=>{const m=anMap(e.x);for(const g in m)if(g in V)V[g]+=(+e.s||3)*(m[g]>=.9?1:.5)}));return V}
function asBuild(){const G=(ASG.find(z=>z[0]===asO.g)||ASG[0])[2],T2=(AST.find(z=>z[0]===asO.t)||AST[1])[2],n=Math.max(2,Math.min(8,Math.round(asO.min/12))),E=asO.eq&&asO.eq.length?asO.eq:null,F=lbFreq(),PW=asPlannedWeek(),recent=new Set(fS().filter(s=>s.date>=key(add(T,-1))).flatMap(s=>s.ex));
  const cand=allEx().map(x=>{const M=lbMus(x),hit=M.mp.filter(g=>G.includes(g));if(!hit.length)return null;if(E){const eq=lbEq(x).filter(q=>q!=='Aucun');if(!eq.every(q=>E.includes(q)))return null}
    if(asO.t!=='skill'&&lbTy(x)==='mob')return null;let s=hit.length*2+(F[x]?Math.min(2,Math.log2(1+F[x])):0)-(recent.has(x)?3:0)-hit.reduce((a,g)=>a+Math.min(2,PW[g]/10),0);return {x,s,g:hit[0]}}).filter(Boolean).sort((a,b)=>b.s-a.s);
  const out=[],used={};cand.forEach(c=>{if(out.length>=n)return;if((used[c.g]||0)>=Math.ceil(n/Math.min(n,G.length)))return;used[c.g]=(used[c.g]||0)+1;out.push(c)});
  cand.forEach(c=>{if(out.length<n&&!out.includes(c))out.push(c)});
  asP=out.map(c=>{const tm=isTimed(c.x);return {x:c.x,s:T2[0]-(out.length>5?1:0),r:tm?'':T2[1],sec:tm?(asO.t==='endu'?45:20):'',rest:T2[2]}});return asP}
function asSheet(){asBuild();asDraw()}
function asDraw(){const E=Array.isArray(asO.eq)?asO.eq:(Array.isArray(S.eqOk)?S.eqOk:[]);
  openSheet('<h3>Préparer une séance</h3><p class="findsub">Une proposition à partir de ta bibliothèque, à modifier librement.</p>'
    +'<h5 class="h5">Groupes</h5><div class="pl7pls">'+ASG.map(z=>'<button type="button" class="chip sm'+(asO.g===z[0]?' on':'')+'" data-asg="'+z[0]+'"><span class="notr" data-tri="'+esc('Groupe : '+z[1].toLowerCase())+'">'+esc(z[1])+'</span></button>').join('')+'</div>'
    +'<h5 class="h5">Durée</h5><div class="pl7pls">'+[30,45,60,90].map(m=>'<button type="button" class="chip sm'+(asO.min===m?' on':'')+'" data-asm="'+m+'">'+esc(fmtDur(m))+'</button>').join('')+'</div>'
    +'<h5 class="h5">Type</h5><div class="pl7pls">'+AST.map(z=>'<button type="button" class="chip sm'+(asO.t===z[0]?' on':'')+'" data-ast="'+z[0]+'">'+esc(z[1])+'</button>').join('')+'</div>'
    +'<details class="sk8x"'+(E.length?' open':'')+'><summary><span>Matériel</span><small>'+(E.length?E.length:esc(trS('Tout')))+'</small></summary>'+lbChips('aseq',LBEQ.filter(q=>q!=='Aucun'),E,1)+'</details>'
    +'<h5 class="h5">Proposition</h5>'+(asP.length?'<div class="as8l">'+asP.map((e,i)=>'<div class="as8r"><div><b>'+esc(e.x)+'</b><small>'+esc(plRx(e)+(e.rest?' · repos '+mmssL(e.rest):''))+'</small></div><button type="button" class="ib sm2" data-asrep="'+i+'" aria-label="Autre exercice">'+ico('move')+'</button><button type="button" class="ib sm2" data-asrm="'+i+'" aria-label="Retirer">'+ico('close')+'</button></div>').join('')+'</div>'
      +'<p class="note">'+esc('Le volume déjà prévu cette semaine dans ton programme est pris en compte.')+'</p>':'<p class="note">Aucun exercice de ta bibliothèque ne correspond. Change les groupes ou le matériel.</p>')
    +'<div class="acts"><button type="button" class="btn ghost" data-asgo="form"'+(asP.length?'':' disabled')+'>Noter</button><button type="button" class="btn" data-asgo="live"'+(asP.length?'':' disabled')+'>'+ico('play')+' Commencer</button></div>')}
document.addEventListener('click',e=>{const b=e.target.closest('[data-asg],[data-asm],[data-ast],[data-asrm],[data-asrep],[data-asgo],[data-asopen]');if(!b)return;const d=b.dataset;
  if(d.asopen!==undefined){asSheet();return}
  if(d.asg){asO.g=d.asg;asSheet();return}if(d.asm){asO.min=+d.asm;asSheet();return}if(d.ast){asO.t=d.ast;asSheet();return}
  if(d.asrm!==undefined){asP.splice(+d.asrm,1);asDraw();return}
  if(d.asrep!==undefined){const i=+d.asrep,x=asP[i].x,A=lbAlts(x,8).filter(o=>!asP.some(p=>p.x===o.x));if(A.length){asP[i]=Object.assign({},asP[i],{x:A[0].x});asDraw()}else toast('Pas d\'autre exercice proche');return}
  if(d.asgo==='live'){const L=asP.slice();closeSheet();lvStart({ex:L});return}
  if(d.asgo==='form'){const L=asP.slice();closeSheet();openForm();form.ex=L.map(e=>e.x);form.pl={};L.forEach(e=>{form.pl[e.x]=e;form.perf[e.x]=form.perf[e.x]||{}});drawForm();return}});
document.addEventListener('click',e=>{const c=e.target.closest('#gbox .lb8ch[data-lbf="aseq"] .chip');if(!c)return;setTimeout(()=>{asO.eq=lbSel('aseq',1);asBuild();asDraw()},0)});
