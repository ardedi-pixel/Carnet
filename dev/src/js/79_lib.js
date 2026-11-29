/* ===================== v8.2 : bibliothèque d'exercices (fiches complètes, variantes) et remplacements =====================
   S.lib (EXTRA) : { 'Nom': {mp:[muscles principaux], ms:[secondaires], eq:[matériel], ty, dif, d, tk:[consignes], er:[erreurs], par (variante de), u} }
   Rien n'est obligatoire : ce qui manque vient des données intégrées (muscles MG / EXDB, conseils GUIDE). La catégorie
   est le groupe de la liste d'exercices (S.exg). Chaque variante est un exercice à part : son historique est le sien.
   S.eqOk (EXTRA) : matériel disponible (pour proposer des remplacements), vide = tout.
   Remplacer un exercice : les séries de l'exercice d'origine restent à lui ; le remplaçant a ses propres résultats
   (séance : rp = {remplaçant: exercice d'origine}). */
if(!EXTRA.includes('lib'))EXTRA.push('lib');if(!EXTRA.includes('eqOk'))EXTRA.push('eqOk');
const LBEQ=['Aucun','Barre fixe','Barres parallèles','Anneaux','Élastique','Haltères','Barre','Kettlebell','Machine','Poulie','Banc','Lest'];
const LBTY=[['pdc','Poids du corps'],['charge','Charge'],['tenue','Tenue (secondes)'],['cardio','Cardio'],['mob','Mobilité']];
const LBDF=['Débutant','Intermédiaire','Avancé'];
function LB(){S.lib=S.lib&&typeof S.lib==='object'?S.lib:{};return S.lib}
function lbOf(x){const o=LB()[x];return o&&typeof o==='object'?o:null}
function lbPar(x){const o=lbOf(x);return o&&o.par&&o.par!==x?o.par:''}
function lbKids(x){return Object.keys(LB()).filter(k=>LB()[k]&&LB()[k].par===x&&k!==x)}
/* catégorie = groupe de la liste */
function lbCat(x){const g=S.exg.find(g=>g[1].includes(x));return g?g[0]:''}
function lbTy(x){const o=lbOf(x);if(isTimed(x))return 'tenue';if(o&&o.ty&&o.ty!=='tenue')return o.ty;const p=lbPar(x);if(p&&p!==x&&!(lbOf(p)&&lbOf(p).par===x))return lbTy(p);const n=norm(x);
  if(/course|velo|corde|burpee|footing|sprint|rameur|elliptique|jumping/.test(n))return 'cardio';if(/etirement|mobilite|stretch|halo|deviation/.test(n))return 'mob';
  if(/traction|chin|pull|pompe|push|dips|muscle-up|lever|planche|poirier|pistol|l-sit|squat saute|australienne|montees de jambes|barre de singe|superman|dead hang/.test(n))return 'pdc';
  if(S.exg.some(g=>/halt|charge/i.test(g[0])&&g[1].includes(x))||/haltere|barre|bench|developpe|squat|souleve|kettlebell|machine|poulie|curl|rowing|presse|elevation/.test(n))return 'charge';return 'pdc'}
function lbEq(x,dp){const o=lbOf(x);if(o&&Array.isArray(o.eq)&&o.eq.length)return o.eq;const p=lbPar(x);if(p&&(dp||0)<4)return lbEq(p,(dp||0)+1);const n=norm(x),E=[];
  if(/traction|chin|pull|muscle-up|lever|dead hang|barre de singe|montees de jambes|skin the cat|grosse barre/.test(n))E.push('Barre fixe');if(/dips|l-sit/.test(n))E.push('Barres parallèles');
  if(/anneau|ring/.test(n))E.push('Anneaux');if(/elastique|band/.test(n))E.push('Élastique');if(/haltere|dumbbell/.test(n))E.push('Haltères');
  if(/bench|developpe couche|rowing a la barre|squat barre|souleve/.test(n))E.push('Barre');if(/kettlebell/.test(n))E.push('Kettlebell');if(/machine|presse/.test(n))E.push('Machine');
  if(/poulie/.test(n))E.push('Poulie');if(/lest/.test(n))E.push('Lest');return E.length?E:['Aucun']}
/* muscles principaux (poids 1) et secondaires */
function lbMus(x){const o=lbOf(x);if(o&&(o.mp&&o.mp.length||o.ms&&o.ms.length))return {mp:(o.mp||[]).slice(),ms:(o.ms||[]).slice()};
  const m=typeof anMap==='function'?anMap(x):mgOf(x),E=Object.entries(m||{});return {mp:E.filter(e=>e[1]>=1).map(e=>e[0]),ms:E.filter(e=>e[1]<1&&e[1]>0).map(e=>e[0])}}
function lbTips(x){const o=lbOf(x);if(o&&Array.isArray(o.tk)&&o.tk.length)return o.tk;const p=lbPar(x);if(p&&lbOf(p)&&lbOf(p).tk&&lbOf(p).tk.length)return lbOf(p).tk;return tipsFor(x).t}
function lbDif(x){const o=lbOf(x);return o&&o.dif>=1&&o.dif<=3?o.dif:0}
function lbSet(x,patch){const o=Object.assign({},lbOf(x)||{},patch,{u:Date.now()});Object.keys(o).forEach(k=>{if(o[k]===''||(Array.isArray(o[k])&&!o[k].length)||o[k]===null||o[k]===undefined)delete o[k]});LB()[x]=o;return o}
/* dernier résultat et meilleur (pour la fiche) */
function lbHist(x){const L=fS().filter(s=>s.ex.includes(x)).sort((a,b)=>a.date<b.date?1:-1);return {n:L.length,last:L[0]||null}}
/* ---- remplacements : même muscle, même mouvement, matériel disponible, même type, préférences (fréquence) ---- */
function lbFreq(){const c={};fS().forEach(s=>s.ex.forEach(x=>c[x]=(c[x]||0)+1));return c}
function lbAlts(x,n,ok){const M=lbMus(x),fam=(dbOf(x)||[])[3],ty=lbTy(x),E=ok||(Array.isArray(S.eqOk)&&S.eqOk.length?S.eqOk:null),F=lbFreq(),pre=lbPar(x);
  return allEx().filter(y=>y!==x).map(y=>{const m=lbMus(y),r=[];let s=0;const shP=m.mp.filter(g=>M.mp.includes(g)),shS=m.mp.concat(m.ms).filter(g=>M.mp.concat(M.ms).includes(g));
    if(shP.length){s+=3*shP.length;r.push(['mus',shP[0]])}else if(shS.length)s+=1;
    if(fam&&(dbOf(y)||[])[3]===fam||pre&&(y===pre||lbPar(y)===pre)||lbPar(y)===x){s+=2;r.push(['mvt'])}
    if(lbTy(y)===ty){s+=1}
    if(E){const eq=lbEq(y).filter(q=>q!=='Aucun');if(eq.every(q=>E.includes(q))){s+=1;r.push(['eq'])}else s-=4}
    if(F[y])s+=Math.min(1.5,Math.log2(1+F[y])/3);return {x:y,s,r}}).filter(o=>o.s>=3).sort((a,b)=>b.s-a.s).slice(0,n||6)}
const LBRS={mus:'Même muscle',mvt:'Même mouvement',eq:'Matériel disponible'};
function lbAltHtml(L,act){return L.length?'<div class="lb8alts">'+L.map(o=>'<button type="button" class="lb8alt" data-'+act+'="'+esc(o.x)+'"><b>'+esc(o.x)+'</b><small>'+o.r.map(z=>'<span>'+esc(LBRS[z[0]])+(z[1]?' : '+esc(z[1]):'')+'</span>').join('<span> · </span>')+'</small></button>').join('')+'</div>'
  :'<p class="note">Aucun exercice proche dans ta liste avec ce matériel. Ajoute des exercices à ta bibliothèque, ou change le matériel disponible.</p>'}
/* ---- fiche (feuille du guide) ---- */
function lbCard(x){const M=lbMus(x),o=lbOf(x)||{},p=lbPar(x),K=lbKids(x),tk=lbTips(x),gen=!(o.tk&&o.tk.length)&&tipsFor(x).gen&&!(p&&lbOf(p)&&lbOf(p).tk),H=lbHist(x),tut=S.links.filter(l=>l.c==='ex'&&l.k===x),dif=lbDif(x),tm=isTimed(x),alts=lbAlts(x,5);
  const tyL=(LBTY.find(t=>t[0]===lbTy(x))||[0,''])[1],info=[...new Set([lbCat(x),lbEq(x).filter(q=>q!=='Aucun').join(', ')||'Sans matériel',tyL,dif?LBDF[dif-1]:''].filter(Boolean))]; /* sans doublon (catégorie = type) */
  return '<div class="ghead"><div class="gpic">'+picto(x)+'</div><div><h3>'+esc(x)+'</h3>'+(M.mp.length||M.ms.length?'<p class="gm lb8m">'+M.mp.map(z=>'<span class="p">'+esc(z)+'</span>').join('')+M.ms.map(z=>'<span>'+esc(z)+'</span>').join('')+'</p>':'')
    +(p?'<button type="button" class="lb8par" data-guide="'+esc(p)+'"><span>Variante de</span> <b>'+esc(p)+'</b> ›</button>':'')+'</div></div>'
    +'<p class="lb8info">'+info.map(z=>'<span>'+esc(z)+'</span>').join('<span> · </span>')+'</p>'
    +(o.d?'<p class="lb8d notr">'+esc(o.d)+'</p>':'')
    +'<h5>Consignes techniques</h5><ul class="tips">'+tk.map(t=>'<li'+(o.tk&&o.tk.length?' class="notr"':'')+'>'+esc(t)+'</li>').join('')+'</ul>'+(gen?'<p class="note">Conseils généraux : complète la fiche avec les tiens.</p>':'')
    +(o.er&&o.er.length?'<h5>Erreurs fréquentes</h5><ul class="tips lb8er">'+o.er.map(t=>'<li class="notr">'+esc(t)+'</li>').join('')+'</ul>':'')
    +'<h5>Mes notes</h5><textarea id="gNote" rows="2" maxlength="600" placeholder="Tes repères, réglages de machine, sensations…">'+esc(S.notes[x]||'')+'</textarea>'+(typeof exNotesHtml==='function'?exNotesHtml(x):'')
    +'<details class="sk8x"'+(K.length?' open':'')+'><summary><span>Variantes</span>'+(K.length?'<small>'+K.length+'</small>':'')+'</summary><div class="lb8kids">'+K.map(k=>'<button type="button" class="chip sm" data-guide="'+esc(k)+'">'+esc(k)+'</button>').join('')+'<button type="button" class="chip addx sm" data-lbnew="'+esc(x)+'">+ Ajouter une variante</button></div><p class="note">Chaque variante a son propre historique de performances.</p></details>'
    +'<details class="sk8x"><summary><span>Remplacements possibles</span>'+(alts.length?'<small>'+alts.length+'</small>':'')+'</summary>'+lbAltHtml(alts,'guide')+'</details>'
    +'<details class="sk8x"'+(tut.length?' open':'')+'><summary><span>Tutos vidéo</span>'+(tut.length?'<small>'+tut.length+'</small>':'')+'</summary><div class="sktu">'+tut.map(l=>linkHtml(l,1)).join('')+'<button type="button" class="chip addx sm" data-lknew="ex:'+esc(x)+'">+ Ajouter une vidéo</button></div></details>'
    +(H.n?'<p class="lb8h"><span>'+esc(H.n+' séance'+(H.n>1?'s':''))+'</span><span> · </span><span>'+esc('Dernière fois : '+dLong(H.last.date))+'</span>'+(perfTxt(H.last,x)?' ·'+perfTxt(H.last,x):'')+'</p><button type="button" class="btn ghost sm" data-lbstats="'+esc(x)+'">'+ico('chart')+' Voir l\'analyse</button>':'')
    +'<button type="button" class="tglrow" data-tgltimed="1" aria-pressed="'+tm+'"><span><b>Se mesure en secondes</b>Pour les tenues (gainage, dead hang, L-sit…)</span><i></i></button>'
    +'<div class="acts"><button type="button" class="ib" data-lbmore="'+esc(x)+'" aria-label="Autres actions">'+DOTS+'</button><button type="button" class="btn ghost" data-lbedit="'+esc(x)+'">'+ico('edit')+' Modifier la fiche</button><button type="button" class="btn" id="gClose">OK</button></div>'}
/* ---- éditeur de fiche (nouvel exercice, variante, modification) ---- */
let lbE=null;
function lbChips(name,all,sel,multi){return '<div class="lb8ch" data-lbf="'+name+'"'+(multi?' data-multi="1"':'')+'>'+all.map(v=>{const k=Array.isArray(v)?v[0]:v,l=Array.isArray(v)?v[1]:v,on=multi?sel.includes(k):sel===k;return '<button type="button" class="chip sm'+(on?' on':'')+'" data-v="'+esc(k)+'" aria-pressed="'+on+'">'+esc(l)+'</button>'}).join('')+'</div>'}
function lbEdit(x,par){const isNew=!x,o=isNew?{}:Object.assign({},lbOf(x)||{}),M=isNew?{mp:[],ms:[]}:lbMus(x),src=par||'';
  if(isNew&&src){const P=lbMus(src);M.mp=P.mp.slice();M.ms=P.ms.slice();o.eq=lbEq(src).slice();o.ty=lbTy(src)}
  lbE={x:x||'',par:isNew?src:lbPar(x),cat:isNew?(src?lbCat(src):(S.exg.find(g=>g[0]==='Mes exercices')?'Mes exercices':S.exg[0][0])):lbCat(x)};
  const cats=S.exg.map(g=>g[0]);if(!cats.includes('Mes exercices'))cats.push('Mes exercices');
  openSheet('<h3>'+(isNew?(src?'Nouvelle variante':'Nouvel exercice'):'Modifier la fiche')+'</h3>'
    +'<label class="pl7f"><small>Nom</small><input class="pl7in" id="lbN" value="'+esc(x||'')+'" maxlength="80" placeholder="'+(src?esc(src)+' lestées, prise large…':'Ex. Tractions prise large')+'"></label>'
    +(!isNew&&lbHist(x).n?'<label class="pl7chk lb8hist"><input type="checkbox" id="lbRen" checked> <span>Si je change le nom : renommer aussi dans l\'historique (séances, records, programmes)</span></label>':'')
    +'<div class="pl7f2"><label class="pl7f"><small>Catégorie</small><select id="lbC">'+cats.map(c=>'<option'+(c===lbE.cat?' selected':'')+'>'+esc(c)+'</option>').join('')+'</select></label>'
    +'<label class="pl7f"><small>Variante de</small><input class="pl7in" id="lbP" list="lb8exl" value="'+esc(lbE.par)+'" maxlength="80" placeholder="Aucune"></label></div>'
    +'<h5 class="h5">Muscles principaux</h5>'+lbChips('mp',ANG,M.mp,1)+'<h5 class="h5">Muscles secondaires</h5>'+lbChips('ms',ANG,M.ms,1)
    +'<h5 class="h5">Matériel</h5>'+lbChips('eq',LBEQ,o.eq&&o.eq.length?o.eq:(isNew?['Aucun']:lbEq(x)),1)
    +'<h5 class="h5">Type</h5>'+lbChips('ty',LBTY,o.ty||(isNew?'pdc':lbTy(x)),0)+'<h5 class="h5">Difficulté</h5>'+lbChips('dif',[['1','Débutant'],['2','Intermédiaire'],['3','Avancé']],String(o.dif||''),0)
    +'<label class="pl7f"><small>Description (facultatif)</small><textarea id="lbD" rows="2" maxlength="400" placeholder="Ce que travaille l\'exercice, comment il se fait…">'+esc(o.d||'')+'</textarea></label>'
    +'<label class="pl7f"><small>Consignes techniques (une par ligne)</small><textarea id="lbT" rows="3" maxlength="600" placeholder="Omoplates abaissées&#10;Descente contrôlée">'+esc((o.tk||[]).join('\n'))+'</textarea></label>'
    +'<label class="pl7f"><small>Erreurs fréquentes (une par ligne)</small><textarea id="lbR" rows="2" maxlength="600" placeholder="Élan avec les jambes&#10;Amplitude incomplète">'+esc((o.er||[]).join('\n'))+'</textarea></label>'
    +'<datalist id="lb8exl">'+allEx().filter(y=>y!==x).map(y=>'<option value="'+esc(y)+'">').join('')+'</datalist>'
    +'<p class="err" id="lbErr" role="alert"></p><div class="acts"><button type="button" class="btn ghost" data-lba="cancel">Annuler</button><button type="button" class="btn" data-lba="save">Enregistrer</button></div>')}
document.addEventListener('click',e=>{const b=e.target.closest('#gbox .lb8ch .chip');if(!b)return;const box=b.closest('.lb8ch'),multi=!!box.dataset.multi,on=b.classList.contains('on');
  if(multi){if(b.dataset.v==='Aucun'&&!on)box.querySelectorAll('.chip.on').forEach(c=>{c.classList.remove('on');c.setAttribute('aria-pressed','false')});else if(b.dataset.v!=='Aucun'){const a=box.querySelector('[data-v="Aucun"].on');if(a){a.classList.remove('on');a.setAttribute('aria-pressed','false')}}
    b.classList.toggle('on',!on);b.setAttribute('aria-pressed',String(!on));
    if(box.dataset.lbf==='mp'&&!on){const s=document.querySelector('#gbox .lb8ch[data-lbf="ms"] [data-v="'+CSS.escape(b.dataset.v)+'"].on');if(s){s.classList.remove('on');s.setAttribute('aria-pressed','false')}}
    if(box.dataset.lbf==='ms'&&!on){const s=document.querySelector('#gbox .lb8ch[data-lbf="mp"] [data-v="'+CSS.escape(b.dataset.v)+'"].on');if(s){s.classList.remove('on');s.setAttribute('aria-pressed','false')}}}
  else{box.querySelectorAll('.chip').forEach(c=>{c.classList.remove('on');c.setAttribute('aria-pressed','false')});if(!on){b.classList.add('on');b.setAttribute('aria-pressed','true')}}});
const lbSel=(f,multi)=>{const L=[...document.querySelectorAll('#gbox .lb8ch[data-lbf="'+f+'"] .chip.on')].map(c=>c.dataset.v);return multi?L:(L[0]||'')};
const lbLines=id=>String(($(id)||{}).value||'').split('\n').map(s=>s.trim()).filter(Boolean).slice(0,12);
/* renommer un exercice partout (séances, records, objectifs, notes, liens, programmes, fiche, séance en cours) */
function lbRename(a,b,hist){if(!a||!b||a===b)return;S.exg.forEach(g=>{const i=g[1].indexOf(a);if(i>=0){if(g[1].includes(b))g[1].splice(i,1);else g[1][i]=b}});
  if(LB()[a]){LB()[b]=Object.assign({},LB()[a],LB()[b]||{});delete LB()[a]}Object.values(LB()).forEach(o=>{if(o&&o.par===a)o.par=b});
  if(S.exid&&S.exid[a]){if(!S.exid[b])S.exid[b]=S.exid[a];delete S.exid[a]} /* v8.7 : l'identifiant permanent suit le nouveau nom */
  if(S.notes&&S.notes[a]!==undefined&&S.notes[b]===undefined){S.notes[b]=S.notes[a];delete S.notes[a]}S.links.forEach(l=>{if(l.c==='ex'&&l.k===a)l.k=b});if(S.tset&&a in S.tset&&!(b in S.tset)){S.tset[b]=S.tset[a];delete S.tset[a]}
  if(!hist)return;
  S.sessions.forEach(s=>{const i=s.ex.indexOf(a);if(i<0)return;if(s.ex.includes(b))s.ex.splice(i,1);else s.ex[i]=b;if(s.perf&&s.perf[a]){if(!s.perf[b])s.perf[b]=s.perf[a];delete s.perf[a]}if(s.rp){if(s.rp[a]){s.rp[b]=s.rp[a];delete s.rp[a]}Object.keys(s.rp).forEach(k=>{if(s.rp[k]===a)s.rp[k]=b})}s.u=Date.now()});
  S.recs.forEach(r=>{if(r.name===a&&!S.recs.some(q=>q.name===b))r.name=b});S.goals.forEach(g=>{if(g.ex===a)g.ex=b});
  const P=typeof PLN==='function'?PLN():null;if(P){P.progs.forEach(p=>(p.ts||[]).forEach(t=>(t.ex||[]).forEach(e=>{if(e.x===a)e.x=b})));P.it.forEach(i=>{if(i.sn&&i.sn.ex)i.sn.ex.forEach(e=>{if(e.x===a)e.x=b})})}
  if(S.run&&S.run.ex)S.run.ex.forEach(e=>{if(e.x===a)e.x=b})
  /* v8.7 : défis, tests max du mois, préréglages de pyramide et minuteur suivent aussi le nouveau nom */
  (Array.isArray(S.chals)?S.chals:[]).forEach(c=>{if(c&&c.x===a){c.x=b;c.u=Date.now()}});
  if(S.tests&&typeof S.tests==='object')Object.values(S.tests).forEach(m=>{if(m&&typeof m==='object'&&a in m&&!(b in m)){m[b]=m[a];delete m[a]}});
  (Array.isArray(S.presets)?S.presets:[]).forEach(p=>{if(p&&p.c&&p.c.pyEx===a)p.c.pyEx=b});if(S.tmc&&S.tmc.pyEx===a)S.tmc.pyEx=b}
function lbSave(){const x0=lbE&&lbE.x,n=String(($('lbN')||{}).value||'').trim().replace(/\s+/g,' ').slice(0,80),err=$('lbErr');
  if(!n){err.textContent='Donne un nom à l\'exercice.';$('lbN').focus();return}
  if(n!==x0&&allEx().some(y=>norm(y)===norm(n))){err.textContent='Cet exercice existe déjà dans ta liste.';$('lbN').focus();return}
  const bk=JSON.stringify(packData()),cat=$('lbC').value,par=String($('lbP').value||'').trim();
  if(!x0){let g=S.exg.find(g=>g[0]===cat);if(!g){g=[cat,[]];S.exg.push(g)}g[1].push(n)}
  else{if(n!==x0)lbRename(x0,n,!!($('lbRen')&&$('lbRen').checked));const gi=S.exg.findIndex(g=>g[1].includes(n));if(gi>=0&&S.exg[gi][0]!==cat){S.exg[gi][1]=S.exg[gi][1].filter(y=>y!==n);let g=S.exg.find(g=>g[0]===cat);if(!g){g=[cat,[]];S.exg.push(g)}g[1].push(n)}}
  const ty=lbSel('ty'),pt={mp:lbSel('mp',1),ms:lbSel('ms',1),eq:lbSel('eq',1),ty,dif:+lbSel('dif')||'',d:String($('lbD').value||'').trim().slice(0,400),tk:lbLines('lbT'),er:lbLines('lbR'),par:par&&par!==n?par:''};
  /* variante : ce qui est identique à l'exercice d'origine n'est pas copié (hérité, suit ses changements) */
  if(pt.par){const P=lbMus(pt.par),same=(a,b)=>a.length===b.length&&a.every(v=>b.includes(v));if(same(pt.mp,P.mp)&&same(pt.ms,P.ms)){pt.mp=[];pt.ms=[]}if(same(pt.eq,lbEq(pt.par)))pt.eq=[];if(pt.ty===lbTy(pt.par))pt.ty=''}
  lbSet(n,pt);if(S.tset){if(ty==='tenue')S.tset[n]=1;else if(n in S.tset||isTimed(n))S.tset[n]=0}
  lbE=null;save();closeSheet();try{renderGuideList()}catch(e){}showGuide(n);
  snack(x0?'Fiche enregistrée':'Exercice ajouté à ta bibliothèque','Annuler',()=>{load(JSON.parse(bk));save();closeSheet();try{renderGuideList()}catch(e){}})}
function lbMore(x){openSheet('<h3 class="notr">'+esc(x)+'</h3><div class="pl7opts">'
  +'<button type="button" class="pl7opt" data-lbnew="'+esc(x)+'"><b>Ajouter une variante</b><small>Un exercice proche avec son propre historique</small></button>'
  +'<button type="button" class="pl7opt" data-lbdup="'+esc(x)+'"><b>Dupliquer</b><small>Une copie de la fiche, sous un autre nom</small></button>'
  +'<button type="button" class="pl7opt" data-lbdel="'+esc(x)+'"><b>Retirer de ma liste</b><small>Ton historique est gardé ; tu peux le remettre plus tard</small></button></div>')}
document.addEventListener('click',e=>{const b=e.target.closest('[data-lbedit],[data-lbnew],[data-lbmore],[data-lbdup],[data-lbdel],[data-lba],[data-lbstats],[data-lbadd]');if(!b)return;const d=b.dataset;
  if(d.lbedit!==undefined){lbEdit(d.lbedit);return}if(d.lbnew!==undefined){lbEdit('',d.lbnew);return}if(d.lbadd!==undefined){lbEdit('');return}if(d.lbmore!==undefined){lbMore(d.lbmore);return}
  if(d.lba==='cancel'){const x=lbE&&lbE.x;lbE=null;if(x)showGuide(x);else closeSheet();return}if(d.lba==='save'){lbSave();return}
  if(d.lbstats!==undefined){closeSheet();progSel=d.lbstats;location.hash='#stats';setTimeout(()=>{const s=$('prSel');if(s&&[...s.options].some(o=>o.value===d.lbstats)){s.value=d.lbstats;s.dispatchEvent(new Event('change',{bubbles:true}))}},350);return}
  if(d.lbdup!==undefined){const x=d.lbdup;let n=x+' (copie)',k=2;while(allEx().includes(n))n=x+' (copie '+(k++)+')';const g=S.exg.find(g=>g[1].includes(x))||S.exg[0];g[1].splice(g[1].indexOf(x)+1,0,n);if(lbOf(x))LB()[n]=Object.assign({},lbOf(x),{u:Date.now()});save();lbEdit(n);return}
  if(d.lbdel!==undefined){const x=d.lbdel,gi=S.exg.findIndex(g=>g[1].includes(x));if(gi<0){closeSheet();return}const i=S.exg[gi][1].indexOf(x);S.exg[gi][1].splice(i,1);save();closeSheet();try{renderGuideList()}catch(er){}
    snack('Exercice retiré de ta liste','Annuler',()=>{if(!S.exg[gi])return;S.exg[gi][1].splice(Math.min(i,S.exg[gi][1].length),0,x);save();try{renderGuideList()}catch(er){}});return}});
/* ---- liste de la bibliothèque : recherche + filtres (muscle, matériel), « + Nouvel exercice » ---- */
let lbFm='',lbFe='';
function lbFilterHtml(){const mus=ANG.filter(g=>allEx().some(x=>lbMus(x).mp.includes(g)));
  return '<div class="lb8f"><select id="lbFm" aria-label="Muscle"><option value="">Muscles : tous</option>'+mus.map(g=>'<option value="'+esc(g)+'"'+(g===lbFm?' selected':'')+'>'+esc(g)+'</option>').join('')+'</select>'
    +'<select id="lbFe" aria-label="Matériel"><option value="">Matériel : tout</option>'+LBEQ.map(q=>'<option value="'+esc(q)+'"'+(q===lbFe?' selected':'')+'>'+esc(q==='Aucun'?'Sans matériel':q)+'</option>').join('')+'</select>'
    +'<button type="button" class="btn sm" data-lbadd="1">'+ico('plus')+' Nouvel exercice</button></div>'}
function lbPass(x){if(lbFm&&!lbMus(x).mp.includes(lbFm))return false;if(lbFe){const E=lbEq(x);if(lbFe==='Aucun'?!(E.length===1&&E[0]==='Aucun'):!E.includes(lbFe))return false}return true}
document.addEventListener('change',e=>{const t=e.target;if(t.id==='lbFm'){lbFm=t.value;renderGuideList()}else if(t.id==='lbFe'){lbFe=t.value;renderGuideList()}});
/* ---- remplacer un exercice (mode séance, formulaire) : suggestions + recherche + matériel disponible ---- */
let lbRp=null; /* {k:'lv'|'form', x, i} */
function lbReplSheet(k,x,i){lbRp={k,x,i};const E=Array.isArray(S.eqOk)?S.eqOk:[];
  openSheet('<h3>Remplacer</h3><p class="findsub"><span class="notr">'+esc(x)+'</span><span> · </span><span>pour cette séance seulement</span></p>'
    +'<details class="sk8x"'+(E.length?' open':'')+'><summary><span>Mon matériel disponible</span><small>'+(E.length?E.length:esc(trS('Tout')))+'</small></summary>'+lbChips('eqok',LBEQ.filter(q=>q!=='Aucun'),E,1)+'</details>'
    +'<div id="lb8rl">'+lbAltHtml(lbAlts(x,6),'lbpick')+'</div>'
    +'<div class="pl7add"><input class="pl7in" id="lbRq" list="lb8rpl" placeholder="Autre exercice…" maxlength="80"><button type="button" class="btn sm" data-lbpickq="1">Choisir</button></div>'
    +'<datalist id="lb8rpl">'+allEx().filter(y=>y!==x).map(y=>'<option value="'+esc(y)+'">').join('')+'</datalist>'
    +'<p class="note">Les résultats du remplaçant sont enregistrés à son nom ; ceux de l\'exercice d\'origine restent les siens.</p>')}
document.addEventListener('click',e=>{const c=e.target.closest('#gbox .lb8ch[data-lbf="eqok"] .chip');if(!c||!lbRp)return;setTimeout(()=>{S.eqOk=lbSel('eqok',1);save();const L=$('lb8rl');if(L)L.innerHTML=lbAltHtml(lbAlts(lbRp.x,6),'lbpick')},0)});
function lbDoRepl(y){const R=lbRp;if(!R||!y||y===R.x)return;y=addExercise(y)||y;lbRp=null;closeSheet();
  if(R.k==='lv'&&S.run){const r=S.run,e=r.ex[R.i];if(!e)return;
    if(e.sets.length){const n=Object.assign({},e,{x:y,rf:e.rf||e.x,sets:[]});n.p=Object.assign({},e.p,{s:Math.max(0,(+e.p.s||0)-e.sets.length)});e.p=Object.assign({},e.p,{s:e.sets.length});r.ex.splice(R.i+1,0,n);r.i=R.i+1} /* séries déjà faites : elles restent à l'exercice d'origine */
    else{e.rf=e.rf||e.x;e.x=y}
    lvVal=null;save();lvDraw();snack('Remplacé par '+y,'Annuler',()=>{lbUndoLv(R,y)});return}
  if(R.k==='form'&&form){const x=R.x,i=form.ex.indexOf(x);if(i<0)return;const has=Object.entries(form.perf[x]||{}).some(([k,v])=>k!=='asOn'&&v&&(typeof v!=='object'||(Array.isArray(v)&&v.some(z=>+z.r||+z.kg||+z.sec))));
    form.rp=form.rp||{};form.rp[y]=form.rp[x]||x;form.pl=form.pl||{};if(form.pl[x])form.pl[y]=Object.assign({},form.pl[x],{x:y});
    if(has)form.ex.splice(i+1,0,y);else{form.ex[i]=y;if(form.pl[x]&&!has)delete form.pl[x]}form.perf[y]=form.perf[y]||{};drawForm();snack('Remplacé par '+y,'Annuler',()=>{if(!form)return;const j=form.ex.indexOf(y);if(j>=0){if(has)form.ex.splice(j,1);else form.ex[j]=x}delete form.rp[y];drawForm()})}}
function lbUndoLv(R,y){const r=S.run;if(!r)return;const j=r.ex.findIndex(e=>e.x===y&&!e.sets.length);if(j<0)return;const e=r.ex[j];if(j===R.i+1&&r.ex[R.i]&&r.ex[R.i].x===(e.rf||'')){r.ex[R.i].p.s=(+r.ex[R.i].p.s||0)+(+e.p.s||0);r.ex.splice(j,1);r.i=R.i}else{e.x=e.rf;delete e.rf}lvVal=null;save();lvDraw()}
document.addEventListener('click',e=>{const b=e.target.closest('[data-lbpick],[data-lbpickq],[data-lbrepl],[data-lvrepl]');if(!b)return;
  if(b.dataset.lbpick){lbDoRepl(b.dataset.lbpick);return}
  if(b.dataset.lbpickq){const v=String(($('lbRq')||{}).value||'').trim().replace(/\s+/g,' ');if(!v){$('lbRq').focus();return}lbDoRepl(v);return}
  if(b.dataset.lbrepl!==undefined&&form){lbReplSheet('form',b.dataset.lbrepl);return}
  if(b.dataset.lvrepl!==undefined&&S.run){const e=S.run.ex[S.run.i];if(e)lbReplSheet('lv',e.x,S.run.i);return}});
