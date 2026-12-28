/* ===================== v7.7 : planificateur (programmes, séances prévues, prévu / réalisé) =====================
   Données S.plan (clé dans EXTRA, donc dans la sauvegarde, l'export et la fusion) :
   progs : [{id, n (nom), ds (description), d0 (début AAAA-MM-JJ), wk (durée en semaines, 0 = sans fin), act (actif), arch (archivé), u,
            ts : [{id, n (nom de la séance), dow:[1..7] (jours, 1 = lundi), pl (lieu ou ''), no (consignes),
                   ex : [{x (exercice), s (séries), r (rép. : '10', '8-12', 'max'), kg, sec, rest (s), no}]}]}]
   it : [{id, pid, tid, d (date prévue), d0 (date d'origine), st ('plan' | 'skip'), sid (séance faite liée), u,
          sn : copie de la séance prévue au moment où elle a été planifiée ({n, pl, no, ex}) }]
   Statut affiché (plSt) : faite (séance liée qui couvre le prévu), incomplète (séance liée partielle), non faite (skip),
   manquée (jour passé, rien de lié), reportée (date ≠ date d'origine), prévue.
   - Le prévu n'est jamais remplacé par le réalisé : la comparaison lit sn (prévu) et la séance (réalisé, détail par série).
   - Un seul programme actif ; en changer garde l'historique (séances faites et jours passés). Les séances prévues sont
     créées 6 semaines à l'avance, à partir d'aujourd'hui (jamais dans le passé).
   - L'appli propose (reporter, déplacer) ; rien ne change sans validation ; jamais deux séances prévues le même jour
     par une proposition automatique, jamais sur un jour de repos noté. */
if(!EXTRA.includes('plan'))EXTRA.push('plan');
const PLH=42;
function PLN(){const p=S.plan=S.plan&&typeof S.plan==='object'?S.plan:{};p.progs=Array.isArray(p.progs)?p.progs:[];p.it=Array.isArray(p.it)?p.it:[];return p}
const plId=()=>'p'+Date.now().toString(36)+Math.random().toString(36).slice(2,6);
const plDow=k=>((parse(k).getDay()+6)%7)+1;
function plAct(){return PLN().progs.find(p=>p.act&&!p.arch)||null}
function plProg(id){return PLN().progs.find(p=>p.id===id)||null}
function plEnd(p){return p&&p.wk>0?key(add(parse(p.d0),p.wk*7-1)):''}
const plSnap=t=>JSON.parse(JSON.stringify({n:t.n||'',pl:t.pl||'',no:t.no||'',ex:(t.ex||[]).filter(e=>e&&e.x)}));
/* séances prévues du programme actif, d'aujourd'hui (ou du début) jusqu'à 6 semaines */
function plGen(){const P=PLN(),p=plAct();if(!p)return 0;let n=0;const from=p.d0>TK?p.d0:TK,e0=key(add(T,PLH)),pe=plEnd(p),end=pe&&pe<e0?pe:e0;
  for(let d=parse(from);key(d)<=end;d=add(d,1)){const k=key(d),dw=plDow(k);
    (p.ts||[]).forEach(t=>{if(!(t.dow||[]).includes(dw)||P.it.some(i=>i.pid===p.id&&i.tid===t.id&&i.d0===k))return;P.it.push({id:plId(),pid:p.id,tid:t.id,d:k,d0:k,st:'plan',sn:plSnap(t),u:Date.now()});n++})}
  return n}
/* retirer les séances à venir d'un programme qui ne sont ni faites ni déplacées à la main (modification ou changement) */
function plDrop(pid,all){const P=PLN();P.it=P.it.filter(i=>!(i.pid===pid&&!i.sid&&i.d>=TK&&(all?['plan','skip'].includes(i.st):i.st==='plan'&&i.d===i.d0)))} /* changement de programme : tout l'à-venir non fait part ; modification : seulement ce qui n'a pas été touché */
/* v8.8.3 : les séances prévues pas encore faites suivent toujours le programme modifié ; les séances faites gardent leur copie (historique) */
function plFresh(pid){const P=PLN();let n=0;P.it.forEach(i=>{if(i.sid||(pid&&i.pid!==pid))return;const p=plProg(i.pid),t=p&&(p.ts||[]).find(x=>x.id===i.tid);if(!t)return;const s=plSnap(t);if(JSON.stringify(s)!==JSON.stringify(i.sn)){i.sn=s;n++}});return n}
function plRegen(p){plDrop(p.id,false);if(p.act)plGen()}
function plActivate(id){const P=PLN();P.progs.forEach(p=>{if(p.act&&p.id!==id){p.act=false;plDrop(p.id,true)}});const p=plProg(id);if(!p)return;p.act=true;p.arch=false;if(!p.d0||p.d0<TK&&!P.it.some(i=>i.pid===p.id))p.d0=TK;p.u=Date.now();plGen()}
/* v9.3 : à prendre avant un changement qu'on peut annuler ; « Annuler » rend le planning exactement comme avant (programme en cours, séances prévues ou reportées, ordre de la liste) */
function plUndo(){const bk=clone(PLN());return()=>{S.plan=bk;save();plRefresh()}}
function plStop(id){const p=plProg(id);if(!p)return;p.act=false;p.u=Date.now();plDrop(p.id,true)}
/* ---- séances faites ---- */
/* v9.3 : les séries de travail. Un échauffement ne compte dans aucun calcul (meilleure série, volume, nombre de séries, prévu / fait, plateau, propositions, bilans) : même règle que le résumé enregistré avec la séance (submitForm). Que des échauffements : on les garde. */
function plSets(p){if(!p)return [];if(Array.isArray(p.sets)&&p.sets.length){const W=p.sets.filter(z=>z&&z.t!=='w');return W.length?W:p.sets}const n=+p.s||0;return n?Array.from({length:n},()=>({r:+p.r||0,kg:+p.kg||0,sec:+p.sec||0})):[]}
function plExDone(e,s){if(!s)return 0;let x=e.x;if(!s.ex.includes(x)){const y=Object.keys(s.rp||{}).find(k=>s.rp[k]===x&&s.ex.includes(k));if(!y)return 0;x=y} /* v8.2 : remplaçant */const p=s.perf&&s.perf[x];if(!p)return 2;const n=plSets(p).length;return !e.s||!n||n>=e.s?2:1} /* 2 fait, 1 partiel, 0 non fait */
function plSt(i){if(i.st==='skip')return 'skip';const s=i.sid?S.sessions.find(x=>x.id===i.sid):null;if(s){const ex=(i.sn&&i.sn.ex)||[];return ex.every(e=>plExDone(e,s)===2)?'done':'part'}
  if(i.d<TK)return 'miss';return i.d!==i.d0?'post':'plan'}
const PLST={plan:'Prévue',post:'Reportée',done:'Faite',part:'Incomplète',skip:'Non faite',miss:'Manquée'};
function plOn(k){return PLN().it.filter(i=>i.d===k).sort((a,b)=>(a.sn&&a.sn.n||'').localeCompare(b.sn&&b.sn.n||''))}
/* lier une séance notée à la séance prévue du même jour (ou à celle choisie depuis le planning) */
function plOnSave(ss,fm){const P=PLN();if(!P.it.length)return;P.it.forEach(i=>{if(i.sid===ss.id&&(!fm||fm.plan!==i.id)&&i.d!==ss.date)i.sid=''});
  let it=fm&&fm.plan?P.it.find(i=>i.id===fm.plan):null;
  if(fm&&fm.planFree&&!it)return; /* v8.8.2 : « Séance libre » choisie : aucune liaison automatique */
  if(!it)it=P.it.find(i=>i.d===ss.date&&!i.sid&&i.st!=='skip'&&(!fm||!fm.planTs||i.tid===fm.planTs)&&(!(i.sn&&i.sn.ex||[]).length||(i.sn.ex||[]).some(e=>ss.ex.includes(e.x)))); /* v8.8.2 : seulement la séance type choisie (avant : celle du jour dès qu'un exercice était commun) */
  if(it){it.sid=ss.id;if(it.d!==ss.date)it.d=ss.date;it.st='plan';it.u=Date.now()}}
function plOnDel(id){const L=PLN().it.filter(i=>i.sid===id);L.forEach(i=>{i.sid='';i.u=Date.now()});return L}
/* ---- textes ---- */
/* v8.1 : un même exercice deux fois dans une séance prévue = une seule ligne dans le formulaire (séries additionnées, consignes gardées) */
function plMerge(L){const o=[],m={};(L||[]).forEach(e=>{if(!e||!e.x)return;const c=m[e.x];if(c){if(+e.s)c.s=(+c.s||0)+(+e.s);if(e.r&&String(e.r)!==String(c.r||'')&&!String(c.r||'').split('/').includes(String(e.r)))c.r=[c.r,e.r].filter(Boolean).join('/');if(e.no&&!String(c.no||'').includes(e.no))c.no=[c.no,e.no].filter(Boolean).join(' · ')}else{m[e.x]=Object.assign({},e);o.push(m[e.x])}});return o} /* répétitions différentes : « 5/8 » */
function plRx(e){const r=e.sec?e.sec+' s':(e.r||'');return [e.s?e.s+(r?' × '+r:' séries'):r,e.kg?fmtN(+e.kg)+' kg':''].filter(Boolean).join(' · ')}
function plDone(s,x){const p=s&&s.perf&&s.perf[x];if(!p)return s&&s.ex.includes(x)?'Fait':'';const L=Array.isArray(p.sets)&&p.sets.length?p.sets:null;
  if(L){const v=L.map(z=>z.sec?z.sec+' s':z.r||'–').join(' / '),kgs=[...new Set(L.map(z=>+z.kg||0))];return v+(kgs.some(Boolean)?' · '+(kgs.length===1?fmtN(kgs[0]):kgs.map(fmtN).join('/'))+' kg':'')}
  return (p.s?p.s+' × ':'')+(p.sec?p.sec+' s':p.r||'')+(p.kg?' · '+fmtN(p.kg)+' kg':'')}
const PLDN=['Lun','Mar','Mer','Jeu','Ven','Sam','Dim'];
function plDaysTxt(dw){return (dw||[]).slice().sort().map(n=>PLDN[n-1]).join(' · ')}
function plWeekOf(p){if(!p||!p.d0)return 0;const n=Math.floor(jEntre(p.d0,TK)/7)+1;return n<1?0:n}
/* ---- propositions : reporter une séance (rien ne change sans validation) ---- */
function plFree(k){return !plOn(k).some(i=>plSt(i)!=='skip')&&!isRest(k)&&!sOf(k).length}
function plNextFree(from,lim){let d=parse(from);for(let n=0;n<(lim||21);n++){d=add(d,1);const k=key(d);if(k>=TK&&plFree(k))return k}return ''}
function plProps(i){const base=i.d<TK?key(add(T,-1)):i.d,a=plNextFree(base,14),w=key(add(parse(i.d0),7)),b=w>=TK&&plFree(w)?w:plNextFree(key(add(monday(parse(i.d0)),6)),14);
  const o=[];if(a)o.push({k:'next',d:a});if(b&&b!==a)o.push({k:'week',d:b});return o}
/* ---- calendrier : marques des séances prévues ---- */
function plCell(k){const L=plOn(k);if(!L.length)return '';const st=L.map(plSt),top=st.includes('miss')?'miss':st.includes('plan')||st.includes('post')?'plan':st.includes('part')?'part':st.includes('done')?'done':'skip';
  return top==='done'?'':'<span class="pl7c st-'+top+'" aria-hidden="true"></span>'}
function plCellLab(k){const L=plOn(k);return L.length?', '+L.map(i=>(i.sn&&i.sn.n||trS('Séance prévue'))+', '+trS(PLST[plSt(i)]).toLowerCase()).join(', '):''} /* v9.3 : lu par les lecteurs d'écran (calendrier) */
function plWeekRow(k){const L=plOn(k).filter(i=>!i.sid);if(!L.length)return '';const i=L[0],st=plSt(i),ex=(i.sn&&i.sn.ex||[]).map(e=>trS(e.x));
  return '<span class="pl7w st-'+st+'"><b>'+esc(i.sn&&i.sn.n||'Séance prévue')+'</b><span class="pl7chip st-'+st+'">'+PLST[st]+'</span><small>'+esc(ex.slice(0,3).join(', ')+(ex.length>3?' +'+(ex.length-3):''))+'</small></span>'}
/* ---- détail du jour : séance prévue (prévu / réalisé, actions) ---- */
function plDayHtml(k){const L=plOn(k);if(!L.length)return '';return L.map(i=>{const st=plSt(i),s=i.sid?S.sessions.find(x=>x.id===i.sid):null,p=plProg(i.pid),sn=i.sn||{ex:[]};
  const rows=(sn.ex||[]).map(e=>{const dn=s?plExDone(e,s):0;return '<li class="pl7x'+(s?' d'+dn:'')+'"><span class="pl7xn">'+esc(e.x)+'</span><span class="pl7xp"><small>Prévu</small><b>'+esc(plRx(e)||'—')+'</b></span>'+(s?'<span class="pl7xd"><small>Fait</small><b>'+esc(plDone(s,e.x)||'—')+'</b></span>':'')+(e.rest?'<span class="pl7xr">'+ico('timer')+'<span>'+esc(mmssL(+e.rest))+'</span></span>':'')+(e.no?'<em class="pl7xno notr">'+esc(e.no)+'</em>':'')+'</li>'}).join('');
  /* v8.1 : une ou deux actions visibles, le reste dans « ⋯ » (Reporter, Marquer non faite) */
  const more='<button type="button" class="ib sm2 pl7more2" data-pla="more:'+i.id+'" aria-label="Autres actions">'+DOTS+'</button>';
  const acts=st==='done'||st==='part'?'':st==='skip'?'<button type="button" class="btn ghost sm" data-pla="undo:'+i.id+'">Remettre au programme</button>'
    :(k<=TK?'<button type="button" class="btn sm" data-pla="log:'+i.id+'">'+ico('check')+' '+(k===TK?'Noter':'Noter cette séance')+'</button>':'<button type="button" class="btn ghost sm" data-pla="move:'+i.id+'">Reporter…</button>')+more;
  return '<div class="pl7card st-'+st+'"><div class="pl7h"><span class="pl7dot"></span><div><b>'+esc(sn.n||'Séance prévue')+'</b><small>'+esc(spJn([p?p.n:'',sn.pl?plN[sn.pl]||'':'',i.d!==i.d0?'prévue le '+dLong(i.d0):'']))+'</small></div><span class="pl7chip st-'+st+'">'+PLST[st]+'</span></div>'
    +(sn.no?'<p class="pl7no notr">'+esc(sn.no)+'</p>':'')+(rows?'<ul class="pl7xs">'+rows+'</ul>':'')+(acts?'<div class="pl7acts">'+acts+'</div>':'')+'</div>'}).join('')}
const spJn=a=>a.filter(Boolean).join(' · ');
/* ---- bandeau du programme en haut du calendrier ---- */
function plStrip(){const p=plAct();if(!p)return '<button type="button" class="pl7strip none" data-pla="page">'+ico('cal')+'<span><b>Planifier mes séances</b><small>Crée un programme : il remplit ton calendrier</small></span><span class="chev">›</span></button>';
  const nx=PLN().it.filter(i=>i.pid===p.id&&i.d>=TK&&plSt(i)!=='skip'&&!i.sid).sort((a,b)=>a.d<b.d?-1:1)[0],wk=plWeekOf(p),miss=PLN().it.filter(i=>i.pid===p.id&&plSt(i)==='miss'&&i.d>=key(add(T,-7))).length;
  return '<button type="button" class="pl7strip" data-pla="page">'+ico('cal')+'<span><b>'+esc(p.n)+'</b>'+[p.wk?'Semaine '+Math.min(wk,p.wk)+' sur '+p.wk:wk?'Semaine '+wk:'',nx?spJn(['Prochaine : '+(nx.d===TK?'aujourd\'hui':dLong(nx.d)),nx.sn&&nx.sn.n]):''].filter(Boolean).map(t=>'<small>'+esc(t)+'</small>').join('')+(miss?'<small class="pl7miss">'+esc(miss===1?'1 séance manquée cette semaine':miss+' séances manquées cette semaine')+'</small>':'')+'</span><span class="chev">›</span></button>'}
/* ---- page « Programmes » (dans l'onglet Calendrier) ---- */
function plPage(){const P=PLN(),L=P.progs.filter(p=>!p.arch),A=P.progs.filter(p=>p.arch);
  const card=p=>{const nd=new Set((p.ts||[]).flatMap(t=>t.dow||[])).size,done=P.it.filter(i=>i.pid===p.id&&['done','part'].includes(plSt(i))).length;
    return '<div class="pl7p'+(p.act?' on':'')+'"><div class="pl7ph"><div><b>'+esc(p.n)+'</b><small>'+esc(spJn([nd?nd+' jour'+(nd>1?'s':'')+' par semaine':'',p.wk?p.wk+' semaine'+(p.wk>1?'s':''):'Sans fin',done?done+' séance'+(done>1?'s':'')+' faite'+(done>1?'s':''):'']))+'</small></div>'+(p.act?'<span class="pl7chip st-done">Actif</span>':'')+'</div>'
      +(p.ds?'<p class="pl7ds notr">'+esc(p.ds)+'</p>':'')
      +'<ul class="pl7tl">'+(p.ts||[]).map(t=>'<li><b class="notr">'+esc(t.n||trS('Séance'))+'</b><span>'+esc(plDaysTxt(t.dow))+'</span><small>'+esc((t.ex||[]).map(e=>trS(e.x)).join(', '))+'</small></li>').join('')+'</ul>'
      +'<div class="pl7pa"><button type="button" class="btn ghost sm" data-pla="edit:'+p.id+'">'+ico('edit')+' Modifier</button>'+(p.act?'':'<button type="button" class="btn sm" data-pla="act:'+p.id+'">Commencer</button>')+'<button type="button" class="ib sm2" data-pla="pmore:'+p.id+'" aria-label="Autres actions">'+DOTS+'</button></div></div>'};
  return (typeof anOverHtml==='function'?anOverHtml():'')+(d9=>d9&&(d9.nw||plProg(d9.id))?'<p class="s9dr"><span>'+esc('Modification non enregistrée : « '+(d9.p.n||'Nouveau programme')+' »')+'</span><button type="button" class="lnk" data-pla="'+(d9.nw?'new':'edit:'+d9.id)+'">Reprendre</button></p>':'')(plDrGet())+(L.length?'':'<p class="note pl7intro">Un programme remplit ton calendrier : séances prévues avec exercices, séries, répétitions, charges et repos. Tu restes libre : tout se déplace, et ce que tu fais est comparé au prévu sans jamais le remplacer.</p>')
    +(L.length?L.map(card).join(''):'<div class="pl7empty"><b>Aucun programme</b><small>Crée ton premier programme, par exemple « Haut / Bas » sur 3 jours.</small></div>')
    +'<button type="button" class="btn'+(L.length?' ghost':'')+' pl7new" data-pla="new">'+ico('add')+' Nouveau programme</button>'
    +(A.length?'<details class="pl7arch"><summary>Programmes archivés ('+A.length+')</summary>'+A.map(p=>'<div class="pl7ar"><span class="notr">'+esc(p.n)+'</span><button type="button" class="btn ghost sm" data-pla="unarch:'+p.id+'">Restaurer</button><button type="button" class="ib" data-pla="del:'+p.id+'" aria-label="Supprimer définitivement">'+ico('trash')+'</button></div>').join('')+'</details>':'')}
/* ---- éditeur de programme (feuille) : copie de travail plEd, enregistrée seulement avec « Enregistrer » ----
   v8.1 : exercices sans limite ; ligne compacte (numéro, nom entier sur plusieurs lignes, résumé, monter / descendre),
   détails repliables (nom, séries, rép. ou secondes, kg, repos, consigne, retirer) ; un exercice tapé sans « Ajouter »
   est ajouté à l'enregistrement ; erreurs visibles (message, champ montré) ; la ligne déplacée reste sous le doigt. */
let plEd=null,plOp=new Set();
const PLRS=[0,30,45,60,90,120,150,180,240,300];
const plK=()=>Math.random().toString(36).slice(2,9);
/* séance neuve : « Séance A », ou la lettre suivante encore libre (v9.3 : dans la langue de l'appli ; jamais deux fois le même nom après une suppression) */
function plTs(L,dow){const s=trS('Séance')+' ';let i=L.length;while(L.some(t=>t.n===s+String.fromCharCode(65+i)))i++;return {id:plId(),n:s+String.fromCharCode(65+i),dow:dow||[],pl:'',no:'',ex:[]}}
function plNew(){return {id:plId(),n:'',ds:'',d0:TK,wk:0,act:false,arch:false,ts:[plTs([],[1,4])]}}
function plEdit(id){const p=id?plProg(id):null;plEd=p?JSON.parse(JSON.stringify(p)):plNew();plEd._new=!p;
  const dr=plDrGet();if(dr&&((p&&dr.id===p.id)||(!p&&dr.nw))){plEd=dr.p;plEd._new=!p;plEd._dr=dr.at} /* v9.1 : modification non enregistrée retrouvée */plEd.ts.forEach(t=>{t.ex=(t.ex||[]).filter(e=>e&&e.x);t.ex.forEach(e=>{e._k=plK()})});plOp=new Set();plEdDraw()}
function plExSum(e){const rx=plRx(e);return (rx?'<span>'+esc(rx)+'</span>':'')+(+e.rest?(rx?'<span> · </span>':'')+'<span class="nowr"><span>Repos</span> <span>'+esc(mmssL(+e.rest))+'</span></span>':'')}
function plEdDraw(){const p=plEd,used=new Set(p.ts.flatMap(t=>t.dow||[])),rest=[1,2,3,4,5,6,7].filter(n=>!used.has(n)),bx=$('gbox'),st=$('gsheet').classList.contains('open')&&bx.querySelector('#plN')?bx.scrollTop:0;
  const exRow=(t,e,j,N)=>{const op=plOp.has(e._k);return '<div class="pl7er'+(op?' op':'')+'" data-t="'+t.id+'" data-j="'+j+'" data-k="'+e._k+'">'
    +'<div class="pl7er1"><span class="pl7num r9h" data-pldrag="1" role="button" tabindex="-1" aria-label="'+esc('Glisser pour déplacer '+e.x)+'">'+GRIP+'<i aria-hidden="true">'+(j+1)+'</i></span><button type="button" class="pl7ern" data-ple="open" aria-expanded="'+op+'"><b>'+esc(e.x)+'</b><small>'+plExSum(e)+'</small>'+(e.no?'<small class="pl7erno notr">'+esc(e.no)+'</small>':'')+'</button>'
    +'<span class="pl7mv"><button type="button" class="ib sm2" data-ple="up" aria-label="Monter"'+(j?'':' disabled')+'>'+ico('up')+'</button><button type="button" class="ib sm2" data-ple="dn" aria-label="Descendre"'+(j<N-1?'':' disabled')+'>'+ico('down')+'</button></span></div>'
    +(op?'<div class="pl7erd"><label class="pl7f"><small>Exercice</small><input class="pl7in" value="'+esc(trS(e.x))+'" data-plf="x" list="pl7exl" maxlength="80" aria-label="Nom de l\'exercice"></label>'
      +'<div class="pl7er2"><label><small>Séries</small><input type="text" inputmode="numeric" autocomplete="off" enterkeyhint="next" value="'+(e.s||'')+'" data-plf="s" placeholder="3"></label>'
      +(isTimed(e.x)?'<label><small>Secondes</small><input type="text" inputmode="numeric" autocomplete="off" enterkeyhint="next" value="'+(e.sec||'')+'" data-plf="sec" placeholder="30"></label>':'<label><small>Rép.</small><input value="'+esc(e.r||'')+'" data-plf="r" placeholder="8-10" maxlength="9" autocomplete="off" enterkeyhint="next"></label>')
      +'<label><small>Kg</small><input type="text" inputmode="decimal" autocomplete="off" value="'+(e.kg||'')+'" data-plf="kg" placeholder="–"></label>'
      +'<label><small>Repos</small><select data-plf="rest">'+PLRS.concat(PLRS.includes(+e.rest||0)?[]:[+e.rest]).map(v=>'<option value="'+v+'"'+((+e.rest||0)===v?' selected':'')+'>'+(v?v<60?v+' s':mmss(v):'–')+'</option>').join('')+'</select></label></div>'
      +'<label class="pl7f"><small>Consigne (facultatif)</small><input class="pl7in" value="'+esc(e.no||'')+'" data-plf="no" placeholder="Tempo, prise, amplitude…" maxlength="160"></label>'
      +'<div class="pl7erb"><button type="button" class="btn ghost sm" data-ple="rm">'+ico('trash')+' Retirer</button><button type="button" class="btn sm" data-ple="open">Terminé</button></div></div>':'')+'</div>'};
  const tBlock=t=>{const N=(t.ex||[]).length;return '<div class="pl7t" data-t="'+t.id+'"><div class="pl7th"><input class="pl7in pl7tn" value="'+esc(t.n)+'" data-plt="n" aria-label="Nom de la séance" maxlength="40"><button type="button" class="ib sm2" data-plt-rm="'+t.id+'" aria-label="Supprimer cette séance">'+ico('trash')+'</button></div>'
    +'<div class="pl7dw" role="group" aria-label="Jours">'+PLDN.map((d,n)=>'<button type="button" class="pl7d'+((t.dow||[]).includes(n+1)?' on':'')+'" data-pld="'+(n+1)+'" aria-pressed="'+(t.dow||[]).includes(n+1)+'">'+d+'</button>').join('')+'</div>'
    +((t.dow||[]).length?'':'<p class="pl7warn">Choisis au moins un jour pour placer cette séance dans le calendrier.</p>')
    +'<div class="pl7pls">'+[['','Lieu libre']].concat(PL).map(x=>'<button type="button" class="chip sm'+((t.pl||'')===x[0]?' on':'')+'" data-plp="'+x[0]+'" aria-pressed="'+((t.pl||'')===x[0])+'">'+esc(x[1])+'</button>').join('')+'</div>'
    +'<p class="pl7exh"><span>Exercices</span>'+(N?'<b>'+N+'</b>':'')+'</p>'
    +'<div class="pl7ers">'+(t.ex||[]).map((e,j)=>exRow(t,e,j,N)).join('')+'</div>'
    +'<div class="pl7add"><input class="pl7in" data-pladd="'+t.id+'" list="pl7exl" placeholder="Ajouter un exercice…" maxlength="80" enterkeyhint="done" value="'+esc(t._add||'')+'"><button type="button" class="btn sm" data-pla="addx:'+t.id+'">Ajouter</button></div>'
    +'<details class="pl7more"'+(t.no?' open':'')+'><summary>Consignes de la séance</summary><input class="pl7in" value="'+esc(t.no||'')+'" data-plt="no" placeholder="Échauffement, objectif… (facultatif)" maxlength="200"></details></div>'};
  openSheet('<h3>'+(p._new?'Nouveau programme':'Modifier le programme')+'</h3>'+(p._dr?'<p class="s9dr"><span>'+esc('Modification non enregistrée reprise ('+new Date(p._dr).toLocaleString(LOC(),{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'})+')')+'</span><button type="button" class="lnk" data-pla="fresh:'+(p._new?'':p.id)+'">Recommencer à zéro</button></p>':'')
    +'<label class="pl7f"><small>Nom</small><input class="pl7in" id="plN" value="'+esc(p.n)+'" placeholder="Ex. Force 3 jours" maxlength="40"></label>'
    +'<div class="pl7f2"><label class="pl7f"><small>Début</small><input type="date" class="pl7in" id="plD0" value="'+esc(p.d0||TK)+'"></label><label class="pl7f"><small>Durée</small><select id="plWk">'+[0,4,6,8,10,12,16].map(w=>'<option value="'+w+'"'+(+p.wk===w?' selected':'')+'>'+(w?w+' semaines':'Sans fin')+'</option>').join('')+'</select></label></div>'
    +'<details class="pl7more"'+(p.ds?' open':'')+'><summary>Description</summary><textarea id="plDs" rows="2" maxlength="300" placeholder="Objectif, niveau, remarques… (facultatif)">'+esc(p.ds||'')+'</textarea></details>'
    +'<h5 class="h5">Séances</h5><div class="pl7ts">'+p.ts.map(tBlock).join('')+'</div><button type="button" class="btn ghost sm" data-pla="addt">'+ico('add')+' Ajouter une séance</button>'
    +'<p class="pl7rest">'+(rest.length?'<span>Jours de repos</span> · <b>'+esc(plDaysTxt(rest))+'</b>':'<span>Aucun jour de repos dans la semaine</span>')+'</p>'
    +'<datalist id="pl7exl">'+exOpts(allEx())+'</datalist>'
    +(p._new?'<label class="pl7chk"><input type="checkbox" id="plGo"'+(plAct()?'':' checked')+'> <span>Commencer ce programme (remplit le calendrier)</span></label>':'')
    +'<div id="plPrev"></div><p class="err" id="plErr" role="alert"></p><div class="acts"><button type="button" class="btn ghost" data-pla="cancel">Annuler</button><button type="button" class="btn" data-pla="save">Enregistrer</button></div>');
  if(st)bx.scrollTop=st}
function plRead(){const p=plEd;if(!p||!$('plN'))return;p.n=$('plN').value.trim();p.ds=$('plDs').value.trim();p.d0=$('plD0').value||TK;p.wk=+$('plWk').value||0;
  document.querySelectorAll('#gbox .pl7t').forEach(b=>{const t=p.ts.find(x=>x.id===b.dataset.t);if(!t)return;b.querySelectorAll('[data-plt]').forEach(i=>{t[i.dataset.plt]=i.value.trim()});const ad=b.querySelector('[data-pladd]');t._add=ad?ad.value:'';
    b.querySelectorAll('.pl7er').forEach(r=>{const e=t.ex[+r.dataset.j];if(!e)return;r.querySelectorAll('[data-plf]').forEach(i=>{const f=i.dataset.plf,v=i.value.trim();
      if(f==='x'){if(v)e.x=exOf(v,e.x);return} /* nom vidé = on garde l'ancien (jamais de suppression silencieuse) */
      if(f==='r'||f==='no'){e[f]=v;return}const n=+String(v).replace(',','.');e[f]=v===''||!isFinite(n)?'':n})})})}
/* ajoute un exercice à une séance de l'éditeur : 1 ajouté, -1 déjà présent, 0 vide */
function plAddX(t,v){v=exOf(v);if(!v)return 0;if(t.ex.some(e=>norm(e.x)===norm(v)))return -1;
  t.ex.push({x:v,s:3,r:isTimed(v)?'':'10',sec:isTimed(v)?30:'',kg:'',rest:120,no:'',_k:plK()});return 1}
/* ---- v9.1 : brouillon de l'éditeur (retrouvé après fermeture de l'appli) et aperçu des changements avant d'enregistrer ---- */
const PLDK='carnet-pldraft9';
const plCmp=p=>JSON.stringify(p,(k,v)=>['_k','_add','_dr','_new','_ok','u'].includes(k)?undefined:v);
function plDrGet(){try{const d=JSON.parse(localStorage.getItem(PLDK)||'null');if(d&&d.p&&Array.isArray(d.p.ts)&&Date.now()-d.at<14*864e5)return d}catch(e){}return null}
function plDrDel(){tard(plDrNow,0);try{localStorage.removeItem(PLDK)}catch(e){}}
function plChanged(p){const o=p&&!p._new?plProg(p.id):null;return o?plCmp(o)!==plCmp(p):!!(p&&((p.n||'').trim()||p.ts.some(t=>t.ex.length||(t._add||'').trim())))}
function plDrSave(){tard(plDrNow,350)}
function plDrNow(){if(!plEd||!$('plN'))return;try{plRead();if(!plChanged(plEd)){localStorage.removeItem(PLDK);return}
  const c=JSON.parse(JSON.stringify(plEd));delete c._dr;delete c._ok;localStorage.setItem(PLDK,JSON.stringify({at:Date.now(),id:c.id,nw:!!plEd._new,p:c}))}catch(e){}}
document.addEventListener('input',e=>{if(plEd&&e.target.closest&&e.target.closest('#gbox'))plDrSave()});
document.addEventListener('click',e=>{if(plEd&&e.target.closest&&e.target.closest('#gbox'))setTimeout(()=>{if(plEd)plDrSave()},0)},true);
/* v9.3 : éditeur fermé sans « Enregistrer » ni « Annuler » (toucher à côté, bouton retour) : le brouillon est écrit et la page derrière propose tout de suite « Reprendre ». Avant, rien ne le disait jusqu'au passage suivant : la modification semblait perdue */
(()=>{const g=$('gsheet');let o=false;new MutationObserver(()=>{const n=g.classList.contains('open');if(o&&!n&&plEd&&$('plN')){tard(plDrNow,0);plDrNow();const ch=plChanged(plEd);plRefresh();
  const r=[...document.querySelectorAll('.s9dr')].find(x=>!x.closest('#gsheet,#sheet')),q=r&&r.getBoundingClientRect();if(ch&&!(q&&q.height&&q.top>=0&&q.bottom<=innerHeight))gReprend(plEdDraw)}o=n}).observe(g,{attributes:true,attributeFilter:['class']})})();
/* changements importants (jours, séances, exercices ajoutés ou retirés, début, durée) : montrés avant d'enregistrer */
function plDiff(o,n){const L=[];let big=0;if(!o)return {L,big};const sv=v=>v===undefined||v===null?'':String(v),dn=dw=>plDaysTxt(dw)||'aucun jour',wk=w=>+w?w+' semaines':'sans fin';
  if(sv(o.d0)!==sv(n.d0)){L.push('Début : '+dLong(o.d0)+' → '+dLong(n.d0));big=1}
  if(+o.wk!==+n.wk){L.push('Durée : '+wk(o.wk)+' → '+wk(n.wk));big=1}
  const ot=o.ts||[],nt=n.ts||[];
  nt.forEach(t=>{const a=ot.find(x=>x.id===t.id),nm=t.n||'Séance';if(!a){L.push('Nouvelle séance : '+nm);big=1;return}
    if(plDaysTxt(a.dow)!==plDaysTxt(t.dow)){L.push(nm+' : jours '+dn(a.dow)+' → '+dn(t.dow));big=1}
    const ax=(a.ex||[]).map(e=>e.x),bx=(t.ex||[]).map(e=>e.x),ad=bx.filter(x=>!ax.includes(x)),rm=ax.filter(x=>!bx.includes(x));
    if(ad.length){L.push(nm+' : ajouté '+ad.join(', '));big=1}if(rm.length){L.push(nm+' : retiré '+rm.join(', '));big=1}
    const ch=(t.ex||[]).filter(e=>{const b=(a.ex||[]).find(q=>q.x===e.x);return b&&['s','r','sec','kg','rest','no'].some(k=>sv(b[k])!==sv(e[k]))}).length;
    if(ch)L.push(nm+' : '+(ch>1?ch+' exercices modifiés':'1 exercice modifié')+' (séries, rép., charge, repos ou consigne)');
    if(ax.filter(x=>bx.includes(x)).join('\n')!==bx.filter(x=>ax.includes(x)).join('\n'))L.push(nm+' : ordre des exercices changé')});
  ot.forEach(t=>{if(!nt.find(x=>x.id===t.id)){L.push('Séance retirée : '+(t.n||'Séance'));big=1}});return {L,big}}
function plPrevShow(L){const b=$('plPrev');if(!b)return;const n=plEd.act?PLN().it.filter(i=>i.pid===plEd.id&&!i.sid&&i.d>=TK&&i.st==='plan').length:0;
  b.innerHTML='<div class="pl9prev" role="group" aria-label="Avant d\'enregistrer"><b>Avant d\'enregistrer</b><ul>'+L.map(x=>'<li>'+esc(x)+'</li>').join('')+'</ul>'
    +'<p>'+esc(n?(n>1?n+' séances prévues à venir seront mises à jour.':'1 séance prévue à venir sera mise à jour.'):'Le calendrier à venir suivra ces changements.')+' '+esc('Les séances déjà faites ne changent pas.')+'</p>'
    +'<div class="pl9pa"><button type="button" class="btn ghost sm" data-pla="prevx">Continuer à modifier</button><button type="button" class="btn sm" data-pla="save2">Confirmer</button></div></div>';
  hap9(8);b.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})}
function plSave(){if(!plEd||!once9('plsave'))return;plRead();const p=plEd;p.ts.forEach(t=>{if(t._add)plAddX(t,t._add);t._add=''});
  p.ts=p.ts.filter(t=>t.n||t.ex.length||(t.dow||[]).length);p.ts.forEach(t=>{t.ex=t.ex.filter(e=>e&&e.x)});if(!p.ts.length)p.ts.push(plTs([]));
  const bad=(m,sel)=>{plEdDraw();const err=$('plErr'),el=sel?document.querySelector(sel):null;err.textContent=m;toast(m);const tg=el||err;tg.scrollIntoView({block:'center',behavior:'smooth'});if(el&&el.tagName==='INPUT')setTimeout(()=>{try{el.focus({preventScroll:true})}catch(e){}},350)};
  if(!p.n){bad('Donne un nom au programme.','#plN');return}if(!p.ts.some(t=>(t.dow||[]).length)){bad('Choisis au moins un jour pour une séance.','#gbox .pl7dw');return}
  const P=PLN(),i=P.progs.findIndex(x=>x.id===p.id),go=p._new&&$('plGo')&&$('plGo').checked;delete p._new;delete p._ok;delete p._dr;p.ts.forEach(t=>{delete t._add;t.ex.forEach(e=>{delete e._k})});p.u=Date.now();if(i<0)P.progs.push(p);else P.progs[i]=p;
  plFresh(p.id);if(go)plActivate(p.id);else if(p.act)plRegen(p);plDrDel();plEd=null;plOp=new Set();closeSheet();save();plRefresh();toast(go?'Programme commencé ✓':'Programme enregistré ✓')}
/* garde la ligne déplacée à la même place à l'écran (elle reste sous le doigt pour la déplacer encore) */
function plKeep(k,y0,a){const r=document.querySelector('#gbox .pl7er[data-k="'+k+'"]');if(!r)return;const bx=$('gbox');if(y0!==null)bx.scrollTop+=r.getBoundingClientRect().top-y0;
  r.classList.add('fl');setTimeout(()=>r.classList.remove('fl'),650);const btn=r.querySelector('[data-ple="'+a+'"]');if(btn&&!btn.disabled)try{btn.focus({preventScroll:true})}catch(e){}}
function plRefresh(){try{render()}catch(e){}if(typeof renderHome==='function'&&!$('vHome').hidden)renderHome();if(typeof helpify==='function')helpify()} /* v8.1 : explications longues toujours repliées en (i) */
/* ---- v8.1 : autres actions d'une séance prévue ---- */
function plMore(id){const i=PLN().it.find(x=>x.id===id);if(!i)return;
  openSheet('<h3 class="notr">'+esc(i.sn&&i.sn.n||trS('Séance prévue'))+'</h3><p class="findsub">'+esc(fmtDay(parse(i.d)))+'</p><div class="pl7opts">'
    +'<button type="button" class="pl7opt" data-pla="move:'+i.id+'"><b>Reporter…</b><small>Choisir un autre jour</small></button>'
    +'<button type="button" class="pl7opt" data-pla="skip:'+i.id+'"><b>Marquer non faite</b><small>Elle reste visible dans l\'historique</small></button></div>')}
/* ---- reporter : propositions à valider ---- */
function plPMore(id){const p=plProg(id);if(!p)return;
  openSheet('<h3 class="notr">'+esc(p.n)+'</h3><div class="pl7opts">'
    +(p.act?'<button type="button" class="pl7opt" data-pla="stop:'+p.id+'"><b>Arrêter le programme</b><small>Les séances à venir sont retirées du calendrier, l\'historique reste</small></button>':'<button type="button" class="pl7opt" data-pla="act:'+p.id+'"><b>Commencer</b><small>Remplit le calendrier</small></button>')
    +'<button type="button" class="pl7opt" data-pla="dup:'+p.id+'"><b>Dupliquer</b><small>Une copie à modifier</small></button>'
    +'<button type="button" class="pl7opt" data-pla="arch:'+p.id+'"><b>Archiver</b><small>Rangé en bas de la page, restaurable</small></button></div>')}
function plMoveSheet(id){const i=PLN().it.find(x=>x.id===id);if(!i)return;const pr=plProps(i),nm=i.sn&&i.sn.n||'Séance prévue';
  openSheet('<h3>Reporter la séance</h3><p class="findsub"><span class="notr">'+esc(nm)+'</span> · <span>'+esc('prévue le '+dLong(i.d0))+'</span></p>'
    +'<div class="pl7opts">'+pr.map(o=>'<button type="button" class="pl7opt" data-plmv="'+i.id+'~'+o.d+'"><b>'+(o.k==='next'?'Prochain jour libre':'La semaine suivante')+'</b><small>'+esc(fmtDay(parse(o.d)))+'</small></button>').join('')
    +'<label class="pl7opt pl7od"><b>Choisir un jour</b><input type="date" id="plMvD" min="'+TK+'" value="'+(pr[0]?pr[0].d:TK)+'"><button type="button" class="btn sm" data-pla="mvd:'+i.id+'">Déplacer</button></label>'
    +'<button type="button" class="pl7opt" data-pla="keep:'+i.id+'"><b>Garder le programme</b><small>Rien ne change</small></button>'
    +'<button type="button" class="pl7opt" data-pla="skip:'+i.id+'"><b>Marquer non faite</b><small>Elle reste visible dans l\'historique</small></button></div>'
    +'<p class="note">Les jours proposés n\'ont ni autre séance prévue, ni repos noté.</p>')}
function plMoveTo(id,d,quiet){const i=PLN().it.find(x=>x.id===id);if(!i||!d)return;const from=i.d,other=plOn(d).find(x=>x.id!==id&&!x.sid&&plSt(x)!=='skip');
  /* B-001 : une séance passée (manquée) ne s'échange pas, sinon l'autre partirait dans le passé (« manquée ») ; rien n'est déplacé tout seul (D-v7.7) */
  if(other&&from<TK){toast('Ce jour a déjà une séance prévue : choisis un autre jour');return}
  if(other){other.d=from;other.u=Date.now()} /* déposer sur un jour qui a déjà une séance prévue = les échanger */
  i.d=d;i.u=Date.now();save();closeSheet();plRefresh();if(!quiet)snack(other?'Séances échangées':'Séance reportée au '+dLong(d),'Annuler',()=>{i.d=from;if(other)other.d=d;save();plRefresh()})}
/* ---- noter une séance prévue : formulaire prérempli (exercices, lieu, séries prévues en gris) ---- */
function plLog(id){const i=PLN().it.find(x=>x.id===id);if(!i)return;closeSheet();sel=i.d<=TK?i.d:TK;openForm();if(form.drafted){form.s9pl=id;return} /* v9.0 : un brouillon en cours passe avant (« Recommencer à zéro » applique la séance prévue) */const sn=i.sn||{ex:[]};form.plan=i.id;if(sn.pl)form.place=sn.pl;
  const L=plMerge(sn.ex);form.ex=L.map(e=>e.x);form.pl={};L.forEach(e=>{form.pl[e.x]=e;form.perf[e.x]={}});drawForm()}
/* ---- clics ---- */
document.addEventListener('click',e=>{const b=e.target.closest('[data-pla],[data-plmv],[data-pld],[data-plp],[data-plt-rm],[data-ple]');if(!b)return;
  if(b.dataset.plmv){const [id,d]=b.dataset.plmv.split('~');plMoveTo(id,d);return}
  if(b.dataset.pld){plRead();const t=plEd.ts.find(x=>x.id===b.closest('.pl7t').dataset.t),n=+b.dataset.pld;t.dow=(t.dow||[]).includes(n)?t.dow.filter(x=>x!==n):(t.dow||[]).concat(n);plEdDraw();return}
  if(b.dataset.plp!==undefined){plRead();const t=plEd.ts.find(x=>x.id===b.closest('.pl7t').dataset.t);t.pl=b.dataset.plp;plEdDraw();return}
  if(b.dataset.pltRm){if(!once9('rm',450))return;plRead();const p=plEd,i=p.ts.findIndex(t=>t.id===b.dataset.pltRm),t=p.ts[i];if(!t)return;p.ts.splice(i,1);const v=p.ts.length?null:plTs([]);if(v)p.ts.push(v);plEdDraw();
    snack('Séance supprimée','Annuler',()=>{if(plEd!==p||p.ts.includes(t))return;plRead();if(v&&!v.ex.length)p.ts=p.ts.filter(z=>z!==v);p.ts.splice(Math.min(i,p.ts.length),0,t);plEdDraw();plDrSave()});return} /* v9.3 : « Annuler » comme pour un exercice ; un double toucher n'en supprime plus deux */
  if(b.dataset.ple){plRead();const r=b.closest('.pl7er'),t=plEd.ts.find(x=>x.id===r.dataset.t),j=+r.dataset.j,e=t&&t.ex[j],a=b.dataset.ple;if(!e)return;
    if(a==='open'){if(plOp.has(e._k))plOp.delete(e._k);else plOp.add(e._k);plEdDraw();plKeep(e._k,null,'open');return}
    if(a==='rm'){t.ex.splice(j,1);plOp.delete(e._k);plEdDraw();snack('Exercice retiré','Annuler',()=>{if(!plEd||!plEd.ts.includes(t))return;plRead();t.ex.splice(Math.min(j,t.ex.length),0,e);plEdDraw();plDrSave()});return}
    const k=a==='up'?j-1:j+1;if(k<0||k>=t.ex.length)return;const y0=r.getBoundingClientRect().top;t.ex[j]=t.ex[k];t.ex[k]=e;plEdDraw();plKeep(e._k,y0,a);return}
  const [a,id]=String(b.dataset.pla).split(':'),P=PLN();
  if(a==='page'){location.hash='#programmes';return}if(a==='back'){location.hash='#calendrier';return}
  if(a==='new'){plEdit();return}if(a==='edit'){plEdit(id);return}
  if(a==='cancel'){plRead();const k=plEd,ch=k&&plChanged(k);plDrDel();plEd=null;plOp=new Set();closeSheet();plRefresh();if(ch)snack('Modifications abandonnées','Annuler',()=>{plEd=k;plOp=new Set();plEdDraw();plDrSave()});return}
  if(a==='fresh'){plDrDel();plEdit(id||undefined);return}
  if(a==='save'){if(!plEd)return;plRead();if(!plEd._new){const d=plDiff(plProg(plEd.id),plEd);if(d.big){plPrevShow(d.L);return}}plSave();return}
  if(a==='save2'){if(plEd){plEd._ok=1;plSave()}return}if(a==='prevx'){const pv=$('plPrev');if(pv)pv.innerHTML='';return}
  if(a==='addt'){plRead();plEd.ts.push(plTs(plEd.ts));plEdDraw();return}
  if(a==='addx'){plRead();const t=plEd.ts.find(x=>x.id===id);if(!t)return;const i0=document.querySelector('#gbox [data-pladd="'+id+'"]'),y0=i0?i0.getBoundingClientRect().top:null,v=t._add,rr=plAddX(t,v);if(rr>0)t._add='';plEdDraw();const inp=document.querySelector('#gbox [data-pladd="'+id+'"]');
    if(inp&&y0!==null&&rr>=0)$('gbox').scrollTop+=inp.getBoundingClientRect().top-y0; /* v9.1 : le champ « Ajouter » reste à la même place, la liste grandit au-dessus */
    if(rr<0){toast('Déjà dans cette séance');const ex=t.ex.find(e=>norm(e.x)===norm(exOf(v)));if(ex)plKeep(ex._k,null,'open')}else if(inp){try{inp.focus({preventScroll:true})}catch(e){}if(rr>0){const L=document.querySelectorAll('#gbox .pl7t[data-t="'+id+'"] .pl7er'),r=L[L.length-1];if(r){r.classList.add('fl');setTimeout(()=>r.classList.remove('fl'),650)}hap9(6)}}return}
  if(a==='act'){if(b.closest('#gbox'))closeSheet();plActivate(id);save();plRefresh();toast('Programme commencé ✓');return}
  if(a==='stop'){if(b.closest('#gbox'))closeSheet();const un=plUndo();plStop(id);save();plRefresh();snack('Programme arrêté','Annuler',un);return}
  if(a==='dup'){if(b.closest('#gbox'))closeSheet();const p=plProg(id);if(!p)return;const c=JSON.parse(JSON.stringify(p));c.id=plId();c.n=(p.n.length>32?p.n.slice(0,33).replace(/\s+\S*$/,''):p.n).trim()+trS(' (copie)');c.act=false;c.ts.forEach(t=>t.id=plId());P.progs.push(c);save();plRefresh();toast('Programme dupliqué ✓');return}
  if(a==='arch'){if(b.closest('#gbox'))closeSheet();const p=plProg(id);if(!p)return;const un=plUndo();if(p.act)plStop(id);p.arch=true;save();plRefresh();snack('Programme archivé','Annuler',un);return}
  if(a==='unarch'){const p=plProg(id);if(p){p.arch=false;save();plRefresh()}return}
  if(a==='del'){if(!b.dataset.sure){b.dataset.sure='1';b.classList.add('sure');b.setAttribute('aria-label','Confirmer la suppression');toast('Touche encore pour supprimer définitivement');return}
    const un=plUndo();P.progs=P.progs.filter(x=>x.id!==id);P.it=P.it.filter(i=>i.pid!==id||i.sid);save();plRefresh();snack('Programme supprimé','Annuler',un);return}
  if(a==='more'){plMore(id);return}if(a==='pmore'){plPMore(id);return}
  if(a==='log'){plLog(id);return}if(a==='live'){plLog(id);return}if(a==='move'){plMoveSheet(id);return}if(a==='keep'){closeSheet();return}
  if(a==='mvd'){const d=$('plMvD').value;if(!d||d<TK){toast('Choisis aujourd\'hui ou un jour à venir');return}plMoveTo(id,d);return}
  if(a==='skip'){const i=P.it.find(x=>x.id===id);if(!i)return;closeSheet();i.st='skip';i.u=Date.now();save();plRefresh();snack('Séance marquée non faite','Annuler',()=>{i.st='plan';save();plRefresh()});return}
  if(a==='undo'){const i=P.it.find(x=>x.id===id);if(i){i.st='plan';i.u=Date.now();save();plRefresh()}return}});
document.addEventListener('keydown',e=>{const t=e.target;if(e.key==='Enter'&&t.dataset&&t.dataset.pladd){e.preventDefault();const b=document.querySelector('[data-pla="addx:'+t.dataset.pladd+'"]');if(b)b.click()}});
/* v9.1 : glisser un exercice par sa poignée dans l'éditeur (monter / descendre restent pour un pas) */
document.addEventListener('pointerdown',e=>{const h=e.target.closest('[data-pldrag]');if(!h||!plEd)return;const r=h.closest('.pl7er'),w=r&&r.parentElement;if(!r||!w)return;
  r9Drag(e,{h,it:r,wrap:w,items:()=>[...w.querySelectorAll(':scope>.pl7er')],
    drop:(i,to,y)=>{if(!plEd)return;plRead();const t=plEd.ts.find(x=>x.id===r.dataset.t);if(!t||!t.ex[i])return;const ex=t.ex.splice(i,1)[0];t.ex.splice(to,0,ex);plEdDraw();plDrSave();r9Land(document.querySelector('#gbox .pl7er[data-k="'+ex._k+'"]'),y)},
    back:y=>r9Land(r,y)})});
/* au démarrage et chaque jour : prolonger le planning (6 semaines devant) */
function plBoot(){const a=plFresh(),b=plAct()&&plGen();if(a||b)save()}
/* ---- formulaire de séance : prérempli par la séance prévue, détail par série ---- */
function plFormOpen(es){const P=PLN();if(!P.it.length||!form)return;
  if(es){const it=P.it.find(i=>i.sid===es.id);if(it){form.plan=it.id;form.pl={};plMerge(it.sn&&it.sn.ex).forEach(e=>{form.pl[e.x]=e})}return}
  const it=plOn(form.date).find(i=>!i.sid&&plSt(i)!=='skip');if(!it)return;const sn=it.sn||{ex:[]};form.plan=it.id;form.planTs=it.tid;form.plPre=1;if(sn.pl)form.place=sn.pl;
  form.pl={};plMerge(sn.ex).forEach(e=>{form.pl[e.x]=e;if(!form.ex.includes(e.x))form.ex.push(e.x);form.perf[e.x]=form.perf[e.x]||{}})}
function plFormClear(){if(!form||!form.plan)return;const it=PLN().it.find(i=>i.id===form.plan),xs=it&&it.sn?(it.sn.ex||[]).map(e=>e.x):[];
  form.ex=form.ex.filter(x=>!xs.includes(x)||s9Touched(x));form.plan='';form.planTs='';form.planFree=1;form.pl={};form.plPre=0;drawForm()}
/* v8.8.2 : n'importe quelle séance du programme, n'importe quel jour. Les jours du programme restent des repères :
   ils ne sont jamais modifiés ; la séance faite est reliée à la séance prévue de ce type la plus proche (le jour même,
   sinon la plus récente non faite, sinon la prochaine, à 7 jours au plus), qui garde sa date d'origine (d0). */
function plPickTs(){const p=plAct();return p&&form&&!form.editId?(p.ts||[]).filter(t=>(t.ex||[]).length):[]}
function plPickDraw(){const box=$('cPlanPick');if(!box)return;const L=plPickTs();if(!L.length){box.innerHTML='';box.hidden=true;return}box.hidden=false;
  const it=form.plan?PLN().it.find(i=>i.id===form.plan):null,cur=it?it.tid:(form.planTs||'');
  box.innerHTML='<h5>Séance du programme <small class="notr">'+esc(plAct().n)+'</small></h5><div class="chips">'+L.map(t=>'<button type="button" class="chip" data-plpick="'+t.id+'" aria-pressed="'+(cur===t.id)+'"><span class="notr">'+esc(t.n||trS('Séance'))+'</span><small>'+esc(plDaysTxt(t.dow))+'</small></button>').join('')
    +'<button type="button" class="chip" data-plpick="" aria-pressed="'+(!cur)+'">Séance libre</button></div>'}
function plPick(tid){const p=plAct();if(!form||!p)return;const prev=Object.keys(form.pl||{});
  form.ex=form.ex.filter(x=>!prev.includes(x)||s9Touched(x)); /* le préremplissage précédent part s'il est vide ; ce qui est noté reste */
  form.plan='';form.planTs='';form.planFree=tid?0:1;form.pl={};form.plPre=0;
  const t=tid&&(p.ts||[]).find(x=>x.id===tid);
  if(t){const d=form.date||TK,dd=k=>Math.abs(parse(k)-parse(d)),lo=key(add(parse(d),-7)),hi=key(add(parse(d),7));
    const C=PLN().it.filter(i=>i.pid===p.id&&i.tid===tid&&!i.sid&&i.st!=='skip'&&i.d>=lo&&i.d<=hi).sort((a,b)=>dd(a.d)-dd(b.d));
    const it=C.find(i=>i.d===d)||C.find(i=>i.d<d)||C[0],sn=plSnap(t); /* v8.8.3 : toujours le programme actuel */
    if(it)form.plan=it.id;form.planTs=tid;form.plPre=1;if(sn.pl)form.place=sn.pl;
    plMerge(sn.ex).forEach(e=>{form.pl[e.x]=e;if(!form.ex.includes(e.x))form.ex.push(e.x);form.perf[e.x]=form.perf[e.x]||{}})}
  drawForm()}
document.addEventListener('click',e=>{const b=e.target.closest('[data-plpick]');if(!b||!form)return;plPick(b.dataset.plpick)});
/* résumé d'un exercice depuis ses séries (le nombre de séries = séries remplies, les valeurs = les meilleures) */
function plSum(x){const p=form.perf[x];if(!p||!Array.isArray(p.sets))return;const L=p.sets.filter(z=>+z.r||+z.kg||+z.sec);p.s=L.length||'';p.r=L.length?Math.max(...L.map(z=>+z.r||0))||'':'';p.kg=L.length?Math.max(...L.map(z=>+z.kg||0))||'':'';p.sec=L.length?Math.max(...L.map(z=>+z.sec||0))||'':'';}
function plPerfPlan(x){const e=form&&form.pl&&form.pl[x],rf=form&&form.rp&&form.rp[x];return (e?'<span class="pfpl">'+esc('Prévu : '+(plRx(e)||'—'))+'</span>':'')+(rf?'<span class="pfpl rp8"><span>à la place de</span> <span>'+esc(rf)+'</span></span>':'')+(e&&!rf?'<button type="button" class="pfrep" data-lbrepl="'+esc(x)+'">Remplacer</button>':'')} /* v8.2 : remplacer un exercice prévu */
function plPerfHead(){if(!form||!form.plan||!form.plPre)return '';const it=PLN().it.find(i=>i.id===form.plan);if(!it||plPickTs().some(t=>t.id===it.tid))return ''; /* v9.3 : la pastille choisie le dit déjà, et « Séance libre » fait la même chose */
  return '<p class="pfplh"><span>'+esc('Séance prévue : '+(it.sn&&it.sn.n||''))+'</span><button type="button" class="btn ghost sm" data-plclr="1">Ne pas l\'utiliser</button></p>'}
document.addEventListener('click',e=>{const b=e.target.closest('[data-psas],[data-plclr]');if(!b||!form)return;
  if(b.dataset.psas!==undefined){const q=form.perf[b.dataset.psas]=form.perf[b.dataset.psas]||{};q.asOn=1;form.s9xm=-1;drawPerf();return}
  if(b.dataset.plclr){plFormClear();return}});
document.addEventListener('input',e=>{const t=e.target;if(!form||!t.dataset||t.dataset.ps===undefined)return;const x=t.dataset.ps,p=form.perf[x]=form.perf[x]||{};p.sets=Array.isArray(p.sets)?p.sets:[];const i=+t.dataset.pi;p.sets[i]=p.sets[i]||{};p.sets[i][t.dataset.pk]=t.value;plSum(x)});
/* ---- glisser une séance prévue vers un autre jour (vue mois, appui long) ; déposer sur une autre séance prévue = échanger ---- */
let plDg=null,plDgT=0;
document.addEventListener('pointerdown',e=>{const day=e.target.closest('#grid.grid .day.plh');if(!day||day.classList.contains('has')||e.button>0)return;const k=day.dataset.k,x0=e.clientX,y0=e.clientY;clearTimeout(plDgT);
  const it=plOn(k).find(i=>!i.sid&&plSt(i)!=='skip');if(!it)return;
  const cancel=()=>{clearTimeout(plDgT);document.removeEventListener('pointermove',mv);document.removeEventListener('pointerup',cancel)},mv=ev=>{if(!plDg&&Math.hypot(ev.clientX-x0,ev.clientY-y0)>9)cancel()};
  document.addEventListener('pointermove',mv);document.addEventListener('pointerup',cancel);
  plDgT=setTimeout(()=>{cancel();window.__cdrag=1;lpFired=performance.now();const g=document.createElement('div');g.className='cdg pl7g';g.innerHTML='<b class="notr">'+esc(it.sn&&it.sn.n||'')+'</b>';document.body.appendChild(g);day.classList.add('lift');plDg={k,id:it.id,g,day,tgt:null};plDgMove(x0,y0)},430)});
function plDgMove(x,y){if(!plDg)return;plDg.g.style.transform='translate('+(x-40)+'px,'+(y-50)+'px) rotate(-3deg)';const el=document.elementFromPoint(x,y),d=el&&el.closest('#grid .day');document.querySelectorAll('#grid .day.drop').forEach(z=>z.classList.remove('drop'));plDg.tgt=null;
  if(d&&d.dataset.k!==plDg.k&&d.dataset.k>=TK&&!isRest(d.dataset.k)){d.classList.add('drop');plDg.tgt=d.dataset.k}}
document.addEventListener('pointermove',e=>{if(plDg)plDgMove(e.clientX,e.clientY)});
document.addEventListener('touchmove',e=>{if(plDg){e.preventDefault();const t=e.touches[0];plDgMove(t.clientX,t.clientY)}},{passive:false});
function plDgEnd(){if(!plDg)return;const c=plDg;plDg=null;c.g.remove();c.day.classList.remove('lift');document.querySelectorAll('#grid .day.drop').forEach(z=>z.classList.remove('drop'));setTimeout(()=>{window.__cdrag=0},60);if(c.tgt){sel=c.tgt;plMoveTo(c.id,c.tgt)}}
document.addEventListener('pointerup',plDgEnd);document.addEventListener('touchend',plDgEnd);document.addEventListener('pointercancel',plDgEnd);
/* ---- accueil : la séance prévue aujourd'hui (le bouton « Noter une séance » ouvre le formulaire prérempli) ---- */
function plHomeLine(){const it=plOn(TK).find(i=>!i.sid&&plSt(i)!=='skip');if(it)return '<p class="pl7home"><span class="pl7dot"></span><span>'+esc('Prévue aujourd\'hui : '+(it.sn&&it.sn.n||''))+'</span><button type="button" class="btn sm" data-pla="log:'+it.id+'">'+ico('check')+' Noter</button></p>';
  const nx=plAct()?PLN().it.filter(i=>i.d>TK&&!i.sid&&plSt(i)!=='skip').sort((a,b)=>a.d<b.d?-1:1)[0]:null;return nx?'<button type="button" class="rc7home" data-goday="'+esc(nx.d)+'"><span class="rc7hi">'+ico('cal')+'</span><span><b>'+esc(nx.sn&&nx.sn.n||trS('Séance'))+'</b><small>'+esc('Prochaine séance prévue : '+dLong(nx.d))+'</small></span><span class="chev">›</span></button>':''}
