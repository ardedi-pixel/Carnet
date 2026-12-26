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
/* type et matériel devinés d'après le nom, mot par mot, sauf si la fiche les dit. v9.3 : « développé » contient « velo » (tous les développés étaient du cardio) et « machine » contient « chin » (toutes les machines,
   des tractions, avec leur charge affichée en lest). Un nom inconnu n'a plus de type : sa charge s'affiche telle quelle, sans « lest » */
const LBN={cardio:/\b(course|velo|bike|cycling|burpees?|footing|jogging|running|sprints?|rameur|elliptique|natation|jumping jacks?|battle ?ropes?|treadmill|boxe|randonnee|escaliers?|stairmaster|ski ?erg|ergometre|double unders?)\b|^tapis\b|tapis (de course|roulant|incline)|sac de frappe|\bmarche\b(?!.*(fermier|haltere|kettle|charge|lest|main))|corde a sauter|saut a la corde|jump rope|cordes? ondul/,mob:/etirement|mobilite|stretch|\bhalo\b|deviation|souplesse|grand ecart|\byoga\b|foam ?roll|massage/,
  mc:/machine|smith|guidee?\b|hammer ?strength/,po:/poulie|\bcable|pull[ -]?down|push[ -]?down|\btirage (vertical|horizontal|poitrine|nuque|haut|bas|assis)|lat pull|vis[ -]a[ -]vis|triceps.*corde/,
  pdc:/\btraction|\bchin|pull[- ]?ups?\b|\bpompes?\b|push[- ]?ups?\b|\bdips?\b|muscle[ -]?up|\blever\b|\bplanche\b|poirier|handstand|hspu|pistol|\bl-?sit|(squat|fente)s? saute|jump squat|air squat|australienne|rowing inverse|inverted row|\btrx\b|anneau|\brings?\b|(montee|releve)s? de|(elevation|battement)s? des? (jambe|genou)|(leg|knee) raise|barre de singe|monkey bar|superman|dead ?hang|(toe|knee)s? to |chest to bar|flutter|ciseaux|essuie|windshield|dead ?bug|skin the cat|grimper|rope climb|crunch|sit[- ]?up|abdo|\broue\b|ab ?wheel|dragon flag|mountain climber|box jump|nordic|hyperextension|lombaire|poids du corps|body ?weight/,
  ch:/haltere|dumbbell|barbell|\bbarre\b|bench|developpe|militaire|arnold|\bpresse?\b|squat|souleve|deadlift|\bsdt\b|\brdl\b|rack ?pull|kettlebell|curl|rowing|\brows?\b|t-?bar|elevation|raises?\b|tirage|face[ -]?pull|pull[- ]?over|ecarte|\bfly(es)?\b|peck? ?deck|butterfly|oiseau|rear delt|shrug|haussement|kick[ -]?back|skull|extension|leg ext|hip thrust|good ?morning|fermier|farmer|\bcarry\b|landmine|abduct|adduct|mollet|calf|fente|lunge|step[ -]?up|arrache|epaule[ -]?jete|snatch|\bclean\b|\bjerk\b|thruster|wall ?ball|swing|disque/};
function lbTy(x){const o=lbOf(x),n=norm(x);if(isTimed(x))return 'tenue';if(o&&o.ty&&o.ty!=='tenue')return o.ty;
  const p=lbPar(x);if(p&&p!==x&&!(lbOf(p)&&lbOf(p).par===x))return lbTy(p);
  if(LBN.cardio.test(n))return 'cardio';if(LBN.mob.test(n))return 'mob';if((LBN.mc.test(n)||LBN.po.test(n))&&!/assist/.test(n))return 'charge';if(LBN.pdc.test(n))return 'pdc';
  const g=norm(lbCat(x));return /halt|charge/.test(g)||LBN.ch.test(n)?'charge':/poids du corps|body ?weight|street|calisth/.test(g)?'pdc':''}
function lbEq(x,dp){const o=lbOf(x);if(o&&Array.isArray(o.eq)&&o.eq.length)return o.eq;const p=lbPar(x);if(p&&(dp||0)<4)return lbEq(p,(dp||0)+1);const n=norm(x),E=[],an=/anneau|\brings?\b/.test(n),el=/elastique|\bbands?\b/.test(n),ha=/haltere|dumbbell|\bdbs?\b/.test(n),kb=/kettlebell/.test(n),
    mc=LBN.mc.test(n)||/\bpresse\b|leg (press|curl|ext)|hack|peck? ?deck|butterfly|abduct|adduct/.test(n),po=!el&&(LBN.po.test(n)||/face[ -]?pull/.test(n)),li=!mc&&!po&&!an;
  if(li&&/\btraction|\bchin|pull[- ]?ups?\b|muscle[ -]?up|\blever\b|dead ?hang|barre de singe|monkey bar|montees? de jambes|(toe|chest)s? to bar|skin the cat|barre droite|straight bar|coreen|korean/.test(n))E.push('Barre fixe');if(li&&/\bdips?\b|\bl-?sit/.test(n)&&!/banc|bench|chaise|droite|straight|coreen|korean/.test(n))E.push('Barres parallèles');
  if(an)E.push('Anneaux');if(el)E.push('Élastique');if(ha)E.push('Haltères');
  if(li&&!ha&&!kb&&!el&&/barbell|bench press|developpe (couche|militaire|incline|decline)|souleve|deadlift|\bsdt\b|\brdl\b|rack ?pull|barre (au )?front\b|good ?morning|(rowing|squat|curl|thrust|fentes?|developpe|militaire).*\bbarre\b/.test(n))E.push('Barre');if(kb)E.push('Kettlebell');if(mc)E.push('Machine');
  if(po&&!mc)E.push('Poulie');if(/\blest|weighted/.test(n))E.push('Lest');return E.length?E:['Aucun']}
/* sans matériel, vraiment ? pour une charge ou un nom inconnu, « aucun » veut dire « on ne sait pas » */
const lbNu=x=>!['charge',''].includes(lbTy(x));
/* ce que l'appli devine d'un nom, sans ce que sa fiche en dit */
function lbDev(x){const L=LB();S.lib=Object.assign({},L);delete S.lib[x];try{return Object.assign({ty:lbTy(x),eq:lbEq(x)},lbMus(x))}finally{S.lib=L}}
/* v9.3, au démarrage : avant, enregistrer une fiche enregistrait aussi ce que l'appli avait mal deviné (cardio, barre fixe, dos) ou coché d'office (« Poids du corps », « Aucun »). Ce qui contredit le nom est oublié.
   Jamais ce qui a pu être choisi : une fiche enregistrée depuis (k), des muscles qui ne sont pas mot pour mot l'ancienne erreur, « Poids du corps » pour un mouvement qui se fait aussi sans charge (squat, fentes…) */
function lbFix(){const pile=(L,V)=>arr(L).length===V.length&&V.every(v=>L.includes(v));let n=0;Object.keys(LB()).forEach(x=>{const o=lbOf(x);if(!o||o.k||o.par)return;const D=lbDev(x),t=norm(x),faux=[],nu=!arr(o.eq).length||pile(o.eq,['Aucun']),
  bf=/machine|face[ -]?pull|pull[ -]?down/.test(t)&&arr(o.eq).includes('Barre fixe')&&!D.eq.includes('Barre fixe');
  if(o.ty==='cardio'&&/developpe/.test(t)||o.ty==='pdc'&&D.ty==='charge'&&(bf||nu&&!/squat|fente|lunge|mollet|calf|thrust|step|duct|kick/.test(t)))faux.push('ty');if(bf||faux.length&&nu)faux.push('eq');
  if(/machine/.test(t)&&D.mp.length&&!D.mp.includes('Dos')&&pile(o.mp,['Dos'])&&pile(o.ms,['Biceps','Avant-bras'])||/developpe/.test(t)&&!arr(o.mp).length&&pile(o.ms,['Quadriceps','Fessiers','Ischio-jambiers']))faux.push('mp','ms');
  faux.forEach(k=>{if(k in o){delete o[k];n++}})});if(n)save();return n}
/* muscles principaux (poids 1) et secondaires */
function lbMus(x){const o=lbOf(x);if(o&&(o.mp&&o.mp.length||o.ms&&o.ms.length))return {mp:(o.mp||[]).slice(),ms:(o.ms||[]).slice()};
  const m=typeof anMap==='function'?anMap(x):mgOf(x),E=Object.entries(m||{});return {mp:E.filter(e=>e[1]>=1).map(e=>e[0]),ms:E.filter(e=>e[1]<1&&e[1]>0).map(e=>e[0])}}
function lbTips(x){const o=lbOf(x);if(o&&Array.isArray(o.tk)&&o.tk.length)return o.tk;const p=lbPar(x);if(p&&lbOf(p)&&lbOf(p).tk&&lbOf(p).tk.length)return lbOf(p).tk;return tipsFor(x).t}
function lbDif(x){const o=lbOf(x);return o&&o.dif>=1&&o.dif<=3?o.dif:0}
function lbSet(x,patch){const o=Object.assign({},lbOf(x)||{},patch,{u:Date.now(),k:1});Object.keys(o).forEach(k=>{if(o[k]===''||(Array.isArray(o[k])&&!o[k].length)||o[k]===null||o[k]===undefined)delete o[k]});LB()[x]=o;return o}
/* dernier résultat et meilleur (pour la fiche) */
function lbHist(x){const L=S.sessions.filter(s=>s.ex.includes(x)).sort((a,b)=>a.date<b.date?1:-1);return {n:L.length,last:L[0]||null}}
/* ---- remplacements : même muscle, même mouvement, matériel disponible, même type, préférences (fréquence) ---- */
function lbFreq(){const c={};S.sessions.forEach(s=>s.ex.forEach(x=>c[x]=(c[x]||0)+1));return c}
function lbAlts(x,n,ok){const M=lbMus(x),fam=(dbOf(x)||[])[3],ty=lbTy(x),E=ok||(Array.isArray(S.eqOk)&&S.eqOk.length?S.eqOk:null),F=lbFreq(),pre=lbPar(x);
  return allEx().filter(y=>y!==x).map(y=>{const m=lbMus(y),r=[];let s=0;const shP=m.mp.filter(g=>M.mp.includes(g)),shS=m.mp.concat(m.ms).filter(g=>M.mp.concat(M.ms).includes(g));
    if(shP.length){s+=3*shP.length;r.push(['mus',shP[0]])}else if(shS.length)s+=1;
    if(fam&&fam!=='_'&&(dbOf(y)||[])[3]===fam||pre&&(y===pre||lbPar(y)===pre)||lbPar(y)===x){s+=2;r.push(['mvt'])}
    if(ty&&lbTy(y)===ty)s+=1;
    if(E){const eq=lbEq(y).filter(q=>q!=='Aucun');if(!eq.length&&!lbNu(y));else if(eq.every(q=>E.includes(q))){s+=1;r.push(['eq'])}else s-=4}
    if(F[y])s+=Math.min(1.5,Math.log2(1+F[y])/3);return {x:y,s,r}}).filter(o=>o.s>=3).sort((a,b)=>b.s-a.s).slice(0,n||6)}
const LBRS={mus:'Même muscle',mvt:'Même mouvement',eq:'Matériel disponible'};
function lbAltHtml(L,act){return L.length?'<div class="lb8alts">'+L.map(o=>'<button type="button" class="lb8alt" data-'+act+'="'+esc(o.x)+'"><b>'+esc(o.x)+'</b><small>'+o.r.map(z=>'<span>'+esc(LBRS[z[0]])+(z[1]?' : '+esc(z[1]):'')+'</span>').join('<span> · </span>')+'</small></button>').join('')+'</div>'
  :'<p class="note">Aucun exercice proche dans ta liste avec ce matériel. Ajoute des exercices à ta bibliothèque, ou change le matériel disponible.</p>'}
/* ---- fiche (feuille du guide) ---- */
function lbCard(x){const M=lbMus(x),o=lbOf(x)||{},p=lbPar(x),K=lbKids(x),tk=lbTips(x),gen=!(o.tk&&o.tk.length)&&tipsFor(x).gen&&!(p&&lbOf(p)&&lbOf(p).tk),H=lbHist(x),tut=S.links.filter(l=>l.c==='ex'&&l.k===x),dif=lbDif(x),tm=isTimed(x),alts=lbAlts(x,5);
  const tyL=(LBTY.find(t=>t[0]===lbTy(x))||[0,''])[1],info=[...new Set([lbCat(x),lbEq(x).filter(q=>q!=='Aucun').join(', ')||(lbNu(x)?'Sans matériel':''),tyL,dif?LBDF[dif-1]:''].filter(Boolean))]; /* sans doublon (catégorie = type) */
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
    +'<label class="pl7f"><small>Nom</small><input class="pl7in" id="lbN" value="'+esc(trS(x||''))+'" maxlength="80" placeholder="'+(src?esc(src)+' lestées, prise large…':'Ex. Tractions prise large')+'"></label>'
    +(!isNew&&lbHist(x).n?'<label class="pl7chk lb8hist"><input type="checkbox" id="lbRen" checked> <span>Si je change le nom : renommer aussi dans l\'historique (séances, records, programmes)</span></label>':'')
    +'<div class="pl7f2"><label class="pl7f"><small>Catégorie</small><select id="lbC">'+cats.map(c=>'<option'+(c===lbE.cat?' selected':'')+'>'+esc(c)+'</option>').join('')+'</select></label>'
    +'<label class="pl7f"><small>Variante de</small><input class="pl7in" id="lbP" list="lb8exl" value="'+esc(trS(lbE.par))+'" maxlength="80" placeholder="Aucune"></label></div>'
    +'<h5 class="h5">Muscles principaux</h5>'+lbChips('mp',ANG,M.mp,1)+'<h5 class="h5">Muscles secondaires</h5>'+lbChips('ms',ANG,M.ms,1)
    +'<h5 class="h5">Matériel</h5>'+lbChips('eq',LBEQ,o.eq&&o.eq.length?o.eq:(isNew?[]:lbEq(x)),1)
    +'<h5 class="h5">Type</h5>'+lbChips('ty',LBTY,o.ty||(isNew?'':lbTy(x)),0)+'<h5 class="h5">Difficulté</h5>'+lbChips('dif',[['1','Débutant'],['2','Intermédiaire'],['3','Avancé']],String(o.dif||''),0)
    +'<label class="pl7f"><small>Description (facultatif)</small><textarea id="lbD" rows="2" maxlength="400" placeholder="Ce que travaille l\'exercice, comment il se fait…">'+esc(o.d||'')+'</textarea></label>'
    +'<label class="pl7f"><small>Consignes techniques (une par ligne)</small><textarea id="lbT" rows="3" maxlength="600" placeholder="Omoplates abaissées&#10;Descente contrôlée">'+esc((o.tk||[]).join('\n'))+'</textarea></label>'
    +'<label class="pl7f"><small>Erreurs fréquentes (une par ligne)</small><textarea id="lbR" rows="2" maxlength="600" placeholder="Élan avec les jambes&#10;Amplitude incomplète">'+esc((o.er||[]).join('\n'))+'</textarea></label>'
    +'<datalist id="lb8exl">'+exOpts(allEx().filter(y=>y!==x))+'</datalist>'
    +'<p class="err" id="lbErr" role="alert"></p><div class="acts"><button type="button" class="btn ghost" data-lba="cancel">Annuler</button><button type="button" class="btn" data-lba="save">Enregistrer</button></div>')}
document.addEventListener('click',e=>{const b=e.target.closest('#gbox .lb8ch .chip');if(!b)return;const box=b.closest('.lb8ch'),multi=!!box.dataset.multi,on=b.classList.contains('on');
  if(multi){if(b.dataset.v==='Aucun'&&!on)box.querySelectorAll('.chip.on').forEach(c=>{c.classList.remove('on');c.setAttribute('aria-pressed','false')});else if(b.dataset.v!=='Aucun'){const a=box.querySelector('[data-v="Aucun"].on');if(a){a.classList.remove('on');a.setAttribute('aria-pressed','false')}}
    b.classList.toggle('on',!on);b.setAttribute('aria-pressed',String(!on));
    if(box.dataset.lbf==='mp'&&!on){const s=document.querySelector('#gbox .lb8ch[data-lbf="ms"] [data-v="'+CSS.escape(b.dataset.v)+'"].on');if(s){s.classList.remove('on');s.setAttribute('aria-pressed','false')}}
    if(box.dataset.lbf==='ms'&&!on){const s=document.querySelector('#gbox .lb8ch[data-lbf="mp"] [data-v="'+CSS.escape(b.dataset.v)+'"].on');if(s){s.classList.remove('on');s.setAttribute('aria-pressed','false')}}}
  else{box.querySelectorAll('.chip').forEach(c=>{c.classList.remove('on');c.setAttribute('aria-pressed','false')});if(!on){b.classList.add('on');b.setAttribute('aria-pressed','true')}}});
const lbSel=(f,multi)=>{const L=[...document.querySelectorAll('#gbox .lb8ch[data-lbf="'+f+'"] .chip.on')].map(c=>c.dataset.v);return multi?L:(L[0]||'')};
const lbLines=id=>String(($(id)||{}).value||'').split('\n').map(s=>s.trim()).filter(Boolean);
/* la séance en cours de saisie : séries, remplacement et prévu passent au nouveau nom, dans le même ordre. Faux si rien n'a changé */
function fmRen(a,b){const f=form;if(!f||!f.ex.includes(a)||f.ex.includes(b))return false;f.ex[f.ex.indexOf(a)]=b;const v=x=>x===a?b:x&&x.x===a?Object.assign({},x,{x:b}):x;
  ['perf','rp','pl'].forEach(k=>{if(f[k])f[k]=Object.fromEntries(Object.entries(f[k]).filter(e=>e[0]!==b).map(([x,o])=>[v(x),k==='perf'?o:v(o)]))});return true}
/* renommer un exercice partout (séances, records, objectifs, notes, liens, programmes, fiche, séance en cours) */
function lbRename(a,b,hist){if(!a||!b||a===b)return;fmRen(a,b);S.exg.forEach(g=>{const i=g[1].indexOf(a);if(i>=0){if(g[1].includes(b))g[1].splice(i,1);else g[1][i]=b}});
  if(LB()[a]){LB()[b]=Object.assign({},LB()[a],LB()[b]||{});delete LB()[a]}Object.values(LB()).forEach(o=>{if(o&&o.par===a)o.par=b});
  if(S.exid&&S.exid[a]){if(!S.exid[b])S.exid[b]=S.exid[a];delete S.exid[a]} /* v8.7 : l'identifiant permanent suit le nouveau nom */
  if(S.notes&&S.notes[a]!==undefined&&S.notes[b]===undefined){S.notes[b]=S.notes[a];delete S.notes[a]}S.links.forEach(l=>{if(l.c==='ex'&&l.k===a)l.k=b});if(S.tset&&a in S.tset&&!(b in S.tset)){S.tset[b]=S.tset[a];delete S.tset[a]}
  if(!hist)return;
  /* v9.3 (B-095) : une séance qui contient les deux, avec leurs séries, garde l'ancien nom : avant, les séries de l'un disparaissaient */
  S.sessions.forEach(s=>{const i=s.ex.indexOf(a),p=obj(s.perf);if(i<0||p[a]&&p[b])return; if(s.ex.includes(b))s.ex.splice(i,1);else s.ex[i]=b;if(s.perf&&s.perf[a]){if(!s.perf[b])s.perf[b]=s.perf[a];delete s.perf[a]}if(s.rp){if(s.rp[a]){s.rp[b]=s.rp[a];delete s.rp[a]}Object.keys(s.rp).forEach(k=>{if(s.rp[k]===a)s.rp[k]=b})}s.u=Date.now()});
  S.recs.forEach(r=>{if(r.name===a&&!S.recs.some(q=>q.name===b))r.name=b});S.goals.forEach(g=>{if(g.ex===a)g.ex=b});
  const P=typeof PLN==='function'?PLN():null;if(P){P.progs.forEach(p=>(p.ts||[]).forEach(t=>(t.ex||[]).forEach(e=>{if(e.x===a)e.x=b})));P.it.forEach(i=>{if(i.sn&&i.sn.ex)i.sn.ex.forEach(e=>{if(e.x===a)e.x=b})})}
  if(S.run&&S.run.ex)S.run.ex.forEach(e=>{if(e.x===a)e.x=b}); /* v9.3 : ce point-virgule manquait : les défis ne suivaient jamais, et renommer pendant une séance en cours s'arrêtait en route */
  /* v8.7 : défis, tests max du mois, préréglages de pyramide et minuteur suivent aussi le nouveau nom */
  (Array.isArray(S.chals)?S.chals:[]).forEach(c=>{if(c&&c.x===a){c.x=b;c.u=Date.now()}});[S.chal,...arr(S.chalH)].forEach(c=>{if(c&&c.ex===a)c.ex=b}); /* v9.3 : défi du mois compris */
  if(S.tests&&typeof S.tests==='object')Object.values(S.tests).forEach(m=>{if(m&&typeof m==='object'&&a in m&&!(b in m)){m[b]=m[a];delete m[a]}});
  [...arr(S.presets).map(p=>p&&p.c),S.tmc].forEach(c=>{if(c)['pyEx','emEx'].forEach(k=>{if(c[k]===a)c[k]=b})});arr(S.tmH).forEach(h=>{if(h)['name','ex'].forEach(k=>{if(h[k]===a)h[k]=b})})}
/* pour « Annuler » : le carnet comme avant ; dans la séance en cours, seul le nom revient (ce qui a été tapé depuis reste) */
function lbBack(a,b){const bk=JSON.stringify(packData()),f=form&&form.ex.includes(a)&&!form.ex.includes(b)?form:null;return ()=>{load(JSON.parse(bk));save();if(f&&form===f)fmRen(b,a);if(form)drawForm();try{renderGuideList()}catch(e){}}}
const exPris=(n,x0)=>allEx().some(y=>y!==x0&&exMeme(y,n)); /* ce nom est déjà celui d'un autre exercice */
/* v9.3 : « Modifier la liste », dans la saisie : le nouveau nom vaut partout, comme dans la fiche. Avant, les séries déjà tapées étaient effacées et les séances passées gardaient l'ancien nom */
function lbRenList(t,a){const b=t.value.trim().replace(/\s+/g,' ').slice(0,80),vu=trS(a);if(!b||b===a||b===vu||exPris(b,a)){t.value=vu;if(b&&b!==a&&b!==vu)toast('Cet exercice existe déjà dans ta liste.');return}
  const un=lbBack(a,b),l=t.closest('.mrow');lbRename(a,b,1);save();t.value=trS(b);l.querySelector('.hdl').setAttribute('aria-label','Glisser pour déplacer '+b);l.querySelector('[data-rm]').setAttribute('aria-label','Retirer '+b);drawPerf(); /* la liste n'est pas redessinée : le toucher suivant (autre nom, « Valider la liste ») tomberait dans le vide */
  snack('Exercice renommé, historique compris','Annuler',un)}
/* v9.3 : au démarrage, un nom resté à côté de la liste (tapé sans accent dans un programme ou un défi, ou choisi en anglais dans une liste déroulante, qui rendait le nom traduit) rejoint son exercice, partout :
   sinon le défi ou l'objectif restait à 0 et l'historique était coupé en deux. Jamais si une même séance contient les deux */
function exFix(){const L=allEx(),P=PLN(),E=t=>arr(t&&t.ex).map(e=>e&&e.x);let n=0,av=null;const garde=()=>{av=av||bkCopie()}; /* une copie d'avant est gardée dans l'historique des sauvegardes */
  const noms=()=>[...S.sessions.flatMap(s=>s.ex),...S.goals.map(g=>g.ex),...S.recs.map(r=>r.name),...arr(S.chals).map(c=>c&&c.x),S.chal&&S.chal.ex,...P.progs.flatMap(p=>arr(p.ts).flatMap(E)),...P.it.flatMap(i=>E(i.sn))],nb=a=>noms().filter(x=>x===a).length;
  new Set(noms()).forEach(a=>{if(!a||L.includes(a))return;const b=exParmi(a,L);if(!b||S.sessions.some(s=>s.ex.includes(a)&&s.ex.includes(b)))return;const k=nb(a);garde();lbRename(a,b,1);
    const ra=S.recs.find(r=>r.name===a),rb=S.recs.find(r=>r.name===b);if(ra&&rb&&ra.unit===rb.unit){rb.hist=recH({hist:rb.hist.concat(ra.hist)});S.recs=S.recs.filter(r=>r!==ra)}if(nb(a)<k)n++});
  if(S.lang!=='fr'){S.exg.slice().forEach(g=>{const h=S.exg.find(h=>h!==g&&trS(h[0])===g[0]);if(!h)return;garde();h[1].push(...g[1].filter(x=>!h[1].includes(x)));S.exg.splice(S.exg.indexOf(g),1);n++}); /* catégorie en double, créée sous son nom anglais */
    arr(obj(S.supp).list).forEach(x=>{const k=x&&x.stock,u=k&&!SPSU.includes(k.su)&&SPSU.find(u=>trS(u)===k.su);if(u){garde();k.su=u;n++}})}
  if(n){bkSnap('safe','noms',av);save()}return n}
function lbSave(){const x0=lbE&&lbE.x,n0=String(($('lbN')||{}).value||'').trim().replace(/\s+/g,' ').slice(0,80),n=x0&&n0===trS(x0)?x0:n0,err=$('lbErr');
  if(!n){err.textContent='Donne un nom à l\'exercice.';$('lbN').focus();return}
  if(n!==x0&&exPris(n,x0)){err.textContent='Cet exercice existe déjà dans ta liste.';$('lbN').focus();return}
  const un=lbBack(x0,n),cat=$('lbC').value,par=exOf($('lbP').value,lbE.par);
  if(!x0){let g=S.exg.find(g=>g[0]===cat);if(!g){g=[cat,[]];S.exg.push(g)}g[1].push(n)}
  else{if(n!==x0)lbRename(x0,n,!!($('lbRen')&&$('lbRen').checked));const gi=S.exg.findIndex(g=>g[1].includes(n));if(gi>=0&&S.exg[gi][0]!==cat){S.exg[gi][1]=S.exg[gi][1].filter(y=>y!==n);let g=S.exg.find(g=>g[0]===cat);if(!g){g=[cat,[]];S.exg.push(g)}g[1].push(n)}}
  const ty=lbSel('ty'),pt={mp:lbSel('mp',1),ms:lbSel('ms',1),eq:lbSel('eq',1),ty,dif:+lbSel('dif')||'',d:String($('lbD').value||'').trim().slice(0,400),tk:lbLines('lbT'),er:lbLines('lbR'),par:par&&par!==n?par:''};
  /* ce que l'exercice d'origine dit déjà (variante), ou ce que l'appli devine d'elle-même, n'est pas copié : seul un choix est gardé, le reste suit les corrections */
  const D=pt.par?Object.assign({ty:lbTy(pt.par),eq:lbEq(pt.par)},lbMus(pt.par)):lbDev(n),same=(a,b)=>a.length===b.length&&a.every(v=>b.includes(v));if(same(pt.mp,D.mp)&&same(pt.ms,D.ms)){pt.mp=[];pt.ms=[]}if(same(pt.eq,D.eq))pt.eq=[];if(pt.ty===D.ty)pt.ty='';
  lbSet(n,pt);if(S.tset){if(ty==='tenue')S.tset[n]=1;else if(n in S.tset||isTimed(n))S.tset[n]=0}
  lbE=null;save();closeSheet();if(form)drawForm();try{renderGuideList()}catch(e){}showGuide(n);
  snack(x0?'Fiche enregistrée':'Exercice ajouté à ta bibliothèque','Annuler',()=>{closeSheet();un()})}
function lbMore(x){openSheet('<h3>'+esc(x)+'</h3><div class="pl7opts">'
  +'<button type="button" class="pl7opt" data-lbnew="'+esc(x)+'"><b>Ajouter une variante</b><small>Un exercice proche avec son propre historique</small></button>'
  +'<button type="button" class="pl7opt" data-lbdup="'+esc(x)+'"><b>Dupliquer</b><small>Une copie de la fiche, sous un autre nom</small></button>'
  +'<button type="button" class="pl7opt" data-lbdel="'+esc(x)+'"><b>Retirer de ma liste</b><small>Ton historique est gardé ; tu peux le remettre plus tard</small></button></div>')}
document.addEventListener('click',e=>{const b=e.target.closest('[data-lbedit],[data-lbnew],[data-lbmore],[data-lbdup],[data-lbdel],[data-lba],[data-lbstats],[data-lbadd]');if(!b)return;const d=b.dataset;
  if(d.lbedit!==undefined){lbEdit(d.lbedit);return}if(d.lbnew!==undefined){lbEdit('',d.lbnew);return}if(d.lbadd!==undefined){lbEdit('');return}if(d.lbmore!==undefined){lbMore(d.lbmore);return}
  if(d.lba==='cancel'){const x=lbE&&lbE.x;lbE=null;if(x)showGuide(x);else closeSheet();return}if(d.lba==='save'){lbSave();return}
  if(d.lbstats!==undefined){exSheet(d.lbstats);return} /* v9.3 : la fiche s'ouvre sur place (avant : changement de page puis liste déroulante) */
  if(d.lbdup!==undefined){const x=d.lbdup,t=trS(x);let n=t+trS(' (copie)'),k=2;while(allEx().includes(n))n=t+trS(' (copie '+(k++)+')');const g=S.exg.find(g=>g[1].includes(x))||S.exg[0];g[1].splice(g[1].indexOf(x)+1,0,n);if(lbOf(x))LB()[n]=Object.assign({},lbOf(x),{u:Date.now()});save();try{renderGuideList()}catch(er){}lbEdit(n);return} /* v9.3 : la copie est tout de suite dans la liste, même si la fiche est fermée sans rien changer */
  if(d.lbdel!==undefined){const x=d.lbdel,gi=S.exg.findIndex(g=>g[1].includes(x));if(gi<0){closeSheet();return}const i=S.exg[gi][1].indexOf(x);S.exg[gi][1].splice(i,1);save();closeSheet();try{renderGuideList()}catch(er){}
    snack('Exercice retiré de ta liste','Annuler',()=>{if(!S.exg[gi])return;S.exg[gi][1].splice(Math.min(i,S.exg[gi][1].length),0,x);save();try{renderGuideList()}catch(er){}});return}});
/* ---- liste de la bibliothèque : recherche + filtres (muscle, matériel), « + Nouvel exercice » ---- */
let lbFm='',lbFe='';
function lbFilterHtml(){const mus=ANG.filter(g=>allEx().some(x=>lbMus(x).mp.includes(g)));
  return '<div class="lb8f"><select id="lbFm" aria-label="Muscle"><option value="">Muscles : tous</option>'+mus.map(g=>'<option value="'+esc(g)+'"'+(g===lbFm?' selected':'')+'>'+esc(g)+'</option>').join('')+'</select>'
    +'<select id="lbFe" aria-label="Matériel"><option value="">Matériel : tout</option>'+LBEQ.map(q=>'<option value="'+esc(q)+'"'+(q===lbFe?' selected':'')+'>'+esc(q==='Aucun'?'Sans matériel':q)+'</option>').join('')+'</select>'
    +'<button type="button" class="btn sm" data-lbadd="1">'+ico('add')+' Nouvel exercice</button></div>'}
function lbPass(x){if(lbFm&&!lbMus(x).mp.includes(lbFm))return false;if(lbFe){const E=lbEq(x);if(lbFe==='Aucun'?!(E.length===1&&E[0]==='Aucun'):!E.includes(lbFe))return false}return true}
document.addEventListener('change',e=>{const t=e.target;if(t.id==='lbFm'){lbFm=t.value;renderGuideList()}else if(t.id==='lbFe'){lbFe=t.value;renderGuideList()}});
/* ---- remplacer un exercice (mode séance, formulaire) : suggestions + recherche + matériel disponible ---- */
let lbRp=null; /* exercice à remplacer dans la séance en cours de saisie */
const lbRpHtml=()=>lbAltHtml(lbAlts(lbRp,99).filter(o=>!form.ex.includes(o.x)).slice(0,6),'lbpick'); /* v9.3 : jamais un exercice déjà dans la séance */
function lbReplSheet(x){lbRp=x;const E=Array.isArray(S.eqOk)?S.eqOk:[];
  openSheet('<h3>Remplacer</h3><p class="findsub"><span>'+esc(x)+'</span><span> · </span><span>pour cette séance seulement</span></p>'
    +'<details class="sk8x"'+(E.length?' open':'')+'><summary><span>Mon matériel disponible</span><small>'+(E.length?E.length:esc(trS('Tout')))+'</small></summary>'+lbChips('eqok',LBEQ.filter(q=>q!=='Aucun'),E,1)+'</details>'
    +'<div id="lb8rl">'+lbRpHtml()+'</div>'
    +'<div class="pl7add"><input class="pl7in" id="lbRq" list="lb8rpl" placeholder="Autre exercice…" maxlength="80"><button type="button" class="btn sm" data-lbpickq="1">Choisir</button></div>'
    +'<datalist id="lb8rpl">'+exOpts(allEx().filter(y=>!form.ex.includes(y)))+'</datalist>'
    +'<p class="note">Les résultats du remplaçant sont enregistrés à son nom ; ceux de l\'exercice d\'origine restent les siens.</p>')}
document.addEventListener('click',e=>{const c=e.target.closest('#gbox .lb8ch[data-lbf="eqok"] .chip');if(!c||!lbRp)return;setTimeout(()=>{S.eqOk=lbSel('eqok',1);save();const L=$('lb8rl');if(L&&form)L.innerHTML=lbRpHtml()},0)});
function lbDoRepl(y){const f=form,x=lbRp,i=f&&x?f.ex.indexOf(x):-1;y=exOf(y);if(i<0||!y)return;
  if(f.ex.some(z=>norm(z)===norm(y))){toast('Déjà dans cette séance');return} /* v9.3 : le même exercice deux fois était compté deux fois */
  const exg=allEx().includes(y)?null:clone(S.exg);y=addExercise(y)||y;lbRp=null;closeSheet();
  const p=f.perf[x]||{},has=!p.pre&&Object.entries(p).some(([k,v])=>k!=='asOn'&&v&&(typeof v!=='object'||(Array.isArray(v)&&v.some(z=>+z.r||+z.kg||+z.sec))));f.rp=f.rp||{};f.pl=f.pl||{};
  const bk=[[f.perf,y],[f.rp,y],[f.pl,y],[f.pl,x]].map(([o,k])=>[o,k,o[k]]);
  f.rp[y]=f.rp[x]||x;if(f.pl[x])f.pl[y]=Object.assign({},f.pl[x],{x:y});if(has)f.ex.splice(i+1,0,y);else{f.ex[i]=y;delete f.pl[x]}f.perf[y]=f.perf[y]||{};drawForm();
  snack('Remplacé par '+y,'Annuler',()=>{if(form!==f)return;const j=f.ex.indexOf(y);if(j>=0){if(has)f.ex.splice(j,1);else f.ex[j]=x}
    bk.forEach(([o,k,v])=>{if(v===undefined)delete o[k];else o[k]=v});if(exg){S.exg=exg;save()}drawForm()})} /* v9.3 : les séries prévues reviennent, l'exercice créé repart */
document.addEventListener('click',e=>{const b=e.target.closest('[data-lbpick],[data-lbpickq],[data-lbrepl]');if(!b)return;
  if(b.dataset.lbpick){lbDoRepl(b.dataset.lbpick);return}
  if(b.dataset.lbpickq){const v=String(($('lbRq')||{}).value||'').trim().replace(/\s+/g,' ');if(!v){$('lbRq').focus();return}lbDoRepl(v);return}
  if(b.dataset.lbrepl!==undefined&&form){lbReplSheet(b.dataset.lbrepl);return}});
