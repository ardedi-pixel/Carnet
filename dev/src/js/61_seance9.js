/* ===================== v9.0 : carnet après séance (saisie groupée, mémoire des exercices, brouillon) =====================
   Décision de Diego (2026-12-13) : la séance se note après l'entraînement, dans un seul écran, sans valider série par série.
   - Par exercice, un tableau de séries toujours visible : Série · Kg (lest si poids du corps) · Rép. (ou secondes) · RIR ou RPE.
     Tout se modifie sur place ; « + Série » recopie la dernière ; toucher le numéro d'une série : type (échauffement,
     dégressive, échec), dupliquer, supprimer (avec annulation).
   - Mémoire des exercices : un exercice ajouté reprend tout seul les séries de la dernière fois (sinon le prévu du programme).
     Rien à régler ; « Vider » si ce n'est pas le cas.
   - Exercices déplacés au doigt (poignée) ou par le menu de l'exercice ; superset avec l'exercice suivant ; assistance
     (élastique) ; note de l'exercice.
   - « Partir de » : dernière séance ou une séance passée (copie complète, tout reste modifiable).
   - Brouillon enregistré à chaque modification : une fermeture accidentelle ne perd rien.
   Format des séances inchangé (perf[x].sets) ; champs ajoutés, facultatifs : sets[i].t ('w' échauffement, 'd' dégressive,
   'f' échec), perf[x].sup (1 = superset avec l'exercice suivant), perf[x].n (note de l'exercice). */
/* S.run : séance en direct d'une version précédente, gardée à la lecture pour être convertie en brouillon (s9FromRun) */
if(!EXTRA.includes('run'))EXTRA.push('run');
const S9T=[['','Normale'],['w','Échauffement'],['d','Dégressive'],['f','Échec']];
const s9TL={w:'É',d:'D',f:'X'};
const s9Has=z=>!!z&&(+z.r>0||+z.kg>0||+z.sec>0);
const s9Day=d=>parse(d).toLocaleDateString(LOC(),{day:'numeric',month:'short'});
/* séries d'une performance enregistrée (détail par série, sinon le résumé « 4 × 10 · 20 kg ») */
function s9SetsOf(p,x){p=p||{};if(Array.isArray(p.sets)&&p.sets.some(s9Has))return p.sets.filter(s9Has).map(z=>{const o={r:+z.r||'',kg:+z.kg||'',sec:+z.sec||''};if(+z.as>0)o.as=+z.as;if(s9TL[z.t])o.t=z.t;if(+z.rpe>0)o.rpe=+z.rpe;else if(z.rir!==undefined&&z.rir!==''&&z.rir!==null&&!isNaN(+z.rir))o.rir=+z.rir;return o});
  if(+p.s||+p.r||+p.kg||+p.sec){const n=Math.max(1,Math.min(30,+p.s||1));return Array.from({length:n},()=>({r:+p.r||'',kg:+p.kg||'',sec:+p.sec||''}))}return []}
/* exercice réellement rempli (une valeur reprise telle quelle ne compte pas) */
function s9Touched(x){const p=form&&form.perf[x];if(!p||p.pre)return false;return (Array.isArray(p.sets)&&p.sets.some(s9Has))||+p.s>0||+p.r>0||+p.kg>0||+p.sec>0||!!String(p.n||'').trim()}
/* dernière fois (hors séance modifiée) : {d, sets} */
function s9Last(x){const ed=form&&form.editId,L=S.sessions.filter(s=>s.id!==ed&&s.perf&&s.perf[x]).sort((a,b)=>a.date<b.date?1:a.date>b.date?-1:0);if(!L.length)return null;const sets=s9SetsOf(L[0].perf[x],x);return sets.length?{d:L[0].date,sets}:null}
/* remplit un exercice qui n'a encore aucune série : dernière fois, sinon prévu du programme, sinon une ligne vide */
function s9Fill(x){if(!form)return;const p=form.perf[x]=form.perf[x]||{};if(Array.isArray(p.sets)&&p.sets.length)return;
  const keep=form.editId&&(form.ex0||[]).includes(x),l=keep?null:s9Last(x),e=form.pl&&form.pl[x];
  if(l){p.sets=l.sets.map(z=>Object.assign({},z));p.pre='last';p.preD=l.d}
  else if(e&&(+e.s||e.r||+e.kg||+e.sec)){const n=Math.max(1,Math.min(20,+e.s||1)),r=parseInt(String(e.r||'').split('-').pop())||'';p.sets=Array.from({length:n},()=>({r:isTimed(x)?'':r,sec:isTimed(x)?(+e.sec||''):'',kg:+e.kg||''}));p.pre='plan'}
  else p.sets=[{}];
  if(typeof plSum==='function')plSum(x)}
/* colonne d'effort : RIR par défaut, RPE au choix, masquable dans Réglages */
const s9Eff=()=>typeof effMode==='function'?effMode():'';
function s9Vol(L,x){const W=L.filter(z=>s9Has(z)&&z.t!=='w'),pdc=typeof lbTy==='function'&&lbTy(x)==='pdc';let kg=0,r=0,sec=0;W.forEach(z=>{kg+=(+z.r||0)*(+z.kg||0);r+=+z.r||0;sec+=+z.sec||0});
  const P=[W.length+' série'+(W.length>1?'s':'')];if(sec)P.push(fmtN(sec)+' s');else if(kg&&!pdc)P.push(fmtN(Math.round(kg))+' kg');else if(r)P.push(fmtN(r)+' rép.');return P.join(' · ')}
function s9Row(x,xi,i,z,tm,ef,asOn,open){const v=k=>z[k]!==undefined&&z[k]!==null?String(z[k]):'',lab=x+' · série '+(i+1),inp=(k,ph,st,cl,mn,mx)=>'<input type="number" inputmode="decimal" min="'+(mn||0)+'"'+(mx?' max="'+mx+'"':'')+' step="'+(st||'1')+'"'+(cl?' class="'+cl+'"':'')+' placeholder="'+ph+'" value="'+esc(v(k))+'" data-ps="'+esc(x)+'" data-pi="'+i+'" data-pk="'+k+'" aria-label="'+esc(lab+' · '+({kg:'kg',r:'répétitions',sec:'secondes',as:'assistance (kg)',rir:'RIR',rpe:'RPE'}[k]))+'">';
  return '<div class="s9r'+(s9TL[z.t]?' t-'+z.t:'')+'" data-s9i="'+i+'"><button type="button" class="s9n" data-s9m="'+xi+':'+i+'" aria-expanded="'+!!open+'" aria-label="'+esc(lab+' : options')+'">'+(i+1)+(s9TL[z.t]?'<small>'+s9TL[z.t]+'</small>':'')+'</button>'
   +inp('kg','–','0.5')+inp(tm?'sec':'r','–')+(ef?inp(ef,'–',ef==='rpe'?'0.5':'1','s9ef',ef==='rpe'?1:0,ef==='rpe'?10:5):'')+(asOn?inp('as','–','0.5','s9as'):'')+'</div>'
   +(open?'<div class="s9menu" role="group" aria-label="'+esc(lab)+'"><div class="chips">'+S9T.map(t=>'<button type="button" class="chip" data-s9t="'+xi+':'+i+':'+t[0]+'" aria-pressed="'+((z.t||'')===t[0])+'">'+t[1]+'</button>').join('')+'</div><div class="s9ma"><button type="button" class="btn ghost sm" data-s9dup="'+xi+':'+i+'">'+ico('copy')+' Dupliquer</button><button type="button" class="btn ghost sm" data-s9del="'+xi+':'+i+'">'+ico('trash')+' Supprimer</button></div></div>':'')}
function s9Card(x,xi,N){const p=form.perf[x]=form.perf[x]||{};if(!Array.isArray(p.sets)||!p.sets.length)s9Fill(x);const tm=isTimed(x),ef=s9Eff(),asOn=!tm&&(p.asOn||p.sets.some(z=>+z.as>0)),pdc=typeof lbTy==='function'&&lbTy(x)==='pdc',om=form.s9m||'',xm=form.s9xm===xi;
  const l=s9Last(x),lt=l?'Dernière fois · '+s9Day(l.d)+' : '+perfSets({sets:l.sets.filter(s9Has)},x):'',pre=p.pre==='last'?'Repris de ta dernière fois':p.pre==='plan'?'Repris du programme':p.pre==='copy'?'Repris de la séance copiée':'';
  const cols='<div class="s9r s9hd" aria-hidden="true"><span>Série</span><span>'+(pdc?'Lest kg':'Kg')+'</span><span>'+(tm?'Secondes':'Rép.')+'</span>'+(ef?'<button type="button" class="s9efb" data-s9eff="1" tabindex="-1">'+effLab(ef)+'</button>':'')+(asOn?'<span>Assist.</span>':'')+'</div>';
  return '<div class="pf s9c'+(p.sup?' sup':'')+(asOn?' as':'')+(ef?' ef':'')+'" data-pfx="'+xi+'"><div class="s9top"><span class="s9h" data-s9drag="'+xi+'" role="button" tabindex="-1" aria-label="'+esc('Glisser pour déplacer '+x)+'">'+GRIP+'</span><b>'+esc(x)+'</b><button type="button" class="ib sm2" data-s9xm="'+xi+'" aria-expanded="'+xm+'" aria-label="'+esc('Options de '+x)+'"><svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><circle cx="5" cy="12" r="1.9"/><circle cx="12" cy="12" r="1.9"/><circle cx="19" cy="12" r="1.9"/></svg></button></div>'
   +(typeof plPerfPlan==='function'?'<span class="pfi">'+plPerfPlan(x)+'</span>':'')
   +(xm?'<div class="s9xm" role="group" aria-label="'+esc('Options de '+x)+'">'+(N>1?'<button type="button" class="btn ghost sm" data-pfmv="'+xi+':-1"'+(xi?'':' disabled')+'>'+ico('up')+' Monter</button><button type="button" class="btn ghost sm" data-pfmv="'+xi+':1"'+(xi<N-1?'':' disabled')+'>'+ico('up','dn')+' Descendre</button>':'')
     +(xi<N-1?'<button type="button" class="btn ghost sm" data-s9sup="'+xi+'" aria-pressed="'+!!p.sup+'">'+(p.sup?'Retirer le superset':'Superset avec le suivant')+'</button>':'')
     +(!tm&&!asOn&&pdc?'<button type="button" class="btn ghost sm" data-psas="'+esc(x)+'">Avec assistance</button>':'')
     +'<button type="button" class="btn ghost sm" data-s9nt="'+xi+'">'+(p.nOn||(p.n||'').trim()?'Masquer la note':'Ajouter une note')+'</button>'
     +'<button type="button" class="btn ghost sm" data-s9clr="'+xi+'">Vider les séries</button><button type="button" class="btn ghost sm danger" data-pfrm="'+xi+'">'+ico('close')+' Retirer l\'exercice</button></div>':'')
   +(lt||pre?'<p class="s9last">'+(pre?'<span class="s9pre"><span>'+esc(pre+(p.pre==='last'&&l?' ('+s9Day(l.d)+')':''))+'</span> · <button type="button" class="lnk" data-s9clr="'+xi+'">Vider</button></span>':'')+(lt&&!p.pre?'<span>'+esc(lt)+'</span>':'')+'</p>':'')
   +s9SuggHtml(x,xi,p)+'<div class="s9t">'+cols+p.sets.map((z,i)=>s9Row(x,xi,i,z,tm,ef,asOn,om===xi+':'+i)).join('')+'</div>'
   +(p.nOn||(p.n||'').trim()?'<textarea class="s9note" rows="2" maxlength="300" data-s9note="'+xi+'" placeholder="Note sur cet exercice (facultatif)" aria-label="'+esc('Note : '+x)+'">'+esc(p.n||'')+'</textarea>':'')
   +'<div class="s9f"><button type="button" class="btn ghost sm" data-s9add="'+xi+'">+ Série</button><span class="s9v">'+esc(s9Vol(p.sets,x))+'</span></div></div>'
   +(p.sup&&xi<N-1?'<div class="s9sup" aria-hidden="true"><span>Superset</span></div>':'')}
/* proposition expliquée (Réglages > Séance > Propositions) : seulement sur des séries reprises telles quelles ; « Utiliser » remplit les séries de travail */
function s9Sugg(x,p){if((p.pre!=='last'&&p.pre!=='plan')||typeof lvSugg!=='function')return null;const g=lvSugg({x,p:form.pl&&form.pl[x]||{},sets:[]});if(!g)return null;const tm=isTimed(x),W=p.sets.filter(z=>z.t!=='w');
  if(W.length&&W.every(z=>(tm?+z.sec===+g.v.sec:+z.r===+g.v.r)&&(+z.kg||0)===(+g.v.kg||0)))return null;return g}
function s9SuggHtml(x,xi,p){const g=s9Sugg(x,p);if(!g)return '';const tm=isTimed(x),pdc=typeof lbTy==='function'&&lbTy(x)==='pdc',t=(tm?(g.v.sec||0)+' s':(g.v.r||0)+' rép.')+(g.v.kg?' · '+(pdc?'+':'')+fmtN(g.v.kg)+' kg':'');
  return '<p class="s9sug"><span>Proposition : <b>'+esc(t)+'</b> · '+esc(g.why)+'</span><button type="button" class="lnk" data-s9sug="'+xi+'">Utiliser</button></p>'}
/* tout le bloc des exercices (appelé par drawPerf) */
function s9Draw(){const el=$('cPerf');if(!el||!form)return;const N=form.ex.length;
  el.innerHTML=(typeof plPerfHead==='function'?plPerfHead():'')+(N?form.ex.map((x,xi)=>s9Card(x,xi,N)).join(''):'<p class="findsub s9empty">Ajoute les exercices que tu as faits : leurs séries de la dernière fois se remplissent toutes seules.</p>');
  s9FromDraw();s9DraftSave()}
/* « Partir de » : seulement pour une nouvelle séance encore vide */
function s9FromDraw(){const r=$('redo'),p=$('s9past');if(!r||!p||!form)return;const show=!form.editId&&!form.ex.length&&S.sessions.length>0;r.hidden=!show;p.hidden=!show||S.sessions.length<2}
function s9Copy(id){const s=S.sessions.find(q=>q.id===id);if(!s||!form)return;form.place=s.place||form.place;form.types=(s.types||[]).filter(okT);form.ex=s.ex.slice();form.perf={};
  s.ex.forEach(x=>{const sets=s9SetsOf(s.perf&&s.perf[x],x),q=form.perf[x]={};if(sets.length){q.sets=sets;q.pre='copy'}if(s.perf&&s.perf[x]&&s.perf[x].sup)q.sup=1;if(typeof plSum==='function')plSum(x)});
  if(s.dur&&!form.dur)form.dur=s.dur;drawForm();toast('Séance du '+s9Day(s.date)+' reprise : change ce qui a bougé')}
function s9PastSheet(){const L=S.sessions.slice().sort((a,b)=>a.date<b.date?1:a.date>b.date?-1:0).slice(0,20);
  openSheet('<h2 class="t">Partir d\'une séance passée</h2><p class="findsub">Exercices et séries sont copiés ; tu changes seulement ce qui a bougé.</p><div class="s9pl">'+L.map(s=>'<button type="button" class="s9ps" data-s9cp="'+esc(s.id)+'"><b>'+esc(fmtDay(parse(s.date)))+'</b><span>'+esc((plN[s.place]||s.place||'')+(s.ex.length?' · '+s.ex.slice(0,4).join(', ')+(s.ex.length>4?'…':''):''))+'</span></button>').join('')+'</div>')}
/* ---- brouillon (fermeture accidentelle, appli quittée) ---- */
const S9K='carnet-draft9';
function s9DraftSave(){if(!form)return;clearTimeout(s9DraftSave._t);s9DraftSave._t=setTimeout(()=>{if(!form)return;try{const has=form.ex.length||(form.note||'').trim();if(has)localStorage.setItem(S9K,JSON.stringify({at:Date.now(),f:form}));else localStorage.removeItem(S9K)}catch(e){}},250)}
function s9DraftGet(){try{const d=JSON.parse(localStorage.getItem(S9K)||'null');if(d&&d.f&&Array.isArray(d.f.ex)&&Date.now()-d.at<14*864e5)return d}catch(e){}return null}
function s9DraftDel(){clearTimeout(s9DraftSave._t);try{localStorage.removeItem(S9K)}catch(e){}}
/* ouverture : reprend le brouillon s'il correspond (nouvelle séance, ou la même séance modifiée) */
function s9Open(es){const d=s9DraftGet();form.pick=0;form.s9m='';form.s9xm=-1;
  if(es){form.ex0=es.ex.slice();form.ex.forEach(x=>{const p=form.perf[x]=form.perf[x]||{};if(!(Array.isArray(p.sets)&&p.sets.some(s9Has))){const L=s9SetsOf(p,x);if(L.length)p.sets=L}})}
  if(d&&((es&&d.f.editId===es.id)||(!es&&!d.f.editId))){form=d.f;form.pick=0;form.s9m='';form.s9xm=-1;form.drafted=d.at}
  const b=$('s9draft');if(b)b.innerHTML=form.drafted?'<p class="s9dr"><span>'+esc('Brouillon repris ('+new Date(form.drafted).toLocaleString(LOC(),{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'})+')')+'</span><button type="button" class="lnk" data-s9fresh="1">Recommencer à zéro</button></p>':''}
/* « Annuler » : la saisie est abandonnée (brouillon effacé), avec un bandeau pour revenir en arrière */
function s9Cancel(){const f=form;s9DraftDel();close();if(f&&(f.ex.length||String(f.note||'').trim()))snack('Saisie abandonnée','Annuler',()=>{try{localStorage.setItem(S9K,JSON.stringify({at:Date.now(),f}))}catch(e){}openForm(f.editId||undefined)},6000)}
/* ---- choix des exercices (panneau par-dessus le formulaire) ---- */
function s9Pick(on){if(!form)return;form.pick=on?1:0;const p=$('s9pick');if(!p)return;p.hidden=!on;if(on){$('fxQ').value='';drawForm();p.classList.add('on');setTimeout(()=>{const q=$('fxQ');if(q&&matchMedia('(hover:hover)').matches)q.focus()},60)}else{p.classList.remove('on');const n=form.ex.length,c=document.querySelector('#cPerf .pf[data-pfx="'+(n-1)+'"]');if(c&&form.s9new)c.scrollIntoView({block:'center',behavior:'smooth'});form.s9new=0}
  s9PickN()}
function s9PickN(){const k=$('s9pickN');if(k&&form)k.textContent=form.ex.length?form.ex.length+' exercice'+(form.ex.length>1?'s':''):''}
/* ---- clics ---- */
document.addEventListener('click',e=>{if(!form)return;const b=e.target.closest('[data-s9m],[data-s9sug],[data-s9t],[data-s9dup],[data-s9del],[data-s9add],[data-s9xm],[data-s9sup],[data-s9nt],[data-s9clr],[data-s9eff],[data-s9cp],[data-s9fresh],#s9add,#s9past,#s9pickOk');if(!b)return;const d=b.dataset;
  if(b.id==='s9add'){s9Pick(1);return}
  if(b.id==='s9pickOk'){s9Pick(0);return}
  if(b.id==='s9past'){s9PastSheet();return}
  if(d.s9cp){closeSheet();s9Copy(d.s9cp);return}
  if(d.s9fresh){s9DraftDel();const ed=form.editId,pl=form.s9pl;close();if(pl)plLog(pl);else openForm(ed||undefined);return}
  if(d.s9eff){S.eff=effMode()==='rir'?'rpe':'rir';save();drawPerf();toast(effMode()==='rpe'?'RPE : effort de 1 à 10':'RIR : répétitions qui restaient');return}
  const xi=+(d.s9m||d.s9sug||d.s9t||d.s9dup||d.s9del||d.s9add||d.s9xm||d.s9sup||d.s9nt||d.s9clr||'0').split(':')[0],x=form.ex[xi];if(x===undefined)return;const p=form.perf[x]=form.perf[x]||{};p.sets=Array.isArray(p.sets)?p.sets:[];
  if(d.s9xm!==undefined){form.s9xm=form.s9xm===xi?-1:xi;form.s9m='';drawPerf();return}
  if(d.s9m!==undefined){form.s9m=form.s9m===d.s9m?'':d.s9m;form.s9xm=-1;drawPerf();return}
  if(d.s9t!==undefined){const [,i,t]=d.s9t.split(':');if(p.sets[+i]){if(t)p.sets[+i].t=t;else delete p.sets[+i].t}p.pre=0;form.s9m='';drawPerf();plSum(x);return}
  if(d.s9dup!==undefined){const i=+d.s9dup.split(':')[1],z=p.sets[i];if(!z)return;p.sets.splice(i+1,0,Object.assign({},z));p.pre=0;form.s9m='';drawPerf();plSum(x);return}
  if(d.s9del!==undefined){const i=+d.s9del.split(':')[1],z=p.sets[i];if(!z)return;p.sets.splice(i,1);if(!p.sets.length)p.sets.push({});p.pre=0;form.s9m='';drawPerf();plSum(x);snack('Série supprimée','Annuler',()=>{if(!form||!form.perf[x])return;const q=form.perf[x];if(q.sets.length===1&&!s9Has(q.sets[0]))q.sets=[];q.sets.splice(Math.min(i,q.sets.length),0,z);drawPerf();plSum(x)});return}
  if(d.s9add!==undefined){const l=p.sets[p.sets.length-1],n={};if(l)['r','kg','sec','as','rir','rpe'].forEach(k=>{if(l[k]!==undefined&&l[k]!=='')n[k]=l[k]});p.sets.push(n);p.pre=0;drawPerf();plSum(x);
    const r=document.querySelectorAll('#cPerf .pf[data-pfx="'+xi+'"] .s9r:not(.s9hd)'),last=r[r.length-1],inp=last&&last.querySelector('input[data-pk="'+(isTimed(x)?'sec':'r')+'"]');if(inp&&matchMedia('(hover:hover)').matches)inp.focus();return}
  if(d.s9sug!==undefined){const g=s9Sugg(x,p);if(!g)return;const bk=p.sets.map(z=>Object.assign({},z)),pr=p.pre,tm=isTimed(x);p.sets.forEach(z=>{if(z.t==='w')return;if(tm)z.sec=g.v.sec;else z.r=g.v.r;if(g.v.kg!==undefined)z.kg=g.v.kg||''});p.pre=0;drawPerf();plSum(x);snack('Proposition utilisée','Annuler',()=>{if(!form||!form.perf[x])return;form.perf[x].sets=bk;form.perf[x].pre=pr;drawPerf();plSum(x)});return}
  if(d.s9sup!==undefined){p.sup=p.sup?0:1;form.s9xm=-1;drawPerf();return}
  if(d.s9nt!==undefined){p.nOn=!(p.nOn||(p.n||'').trim());if(!p.nOn)p.n='';form.s9xm=-1;drawPerf();if(p.nOn){const t=document.querySelector('[data-s9note="'+xi+'"]');if(t)t.focus()}return}
  if(d.s9clr!==undefined){const bk=p.sets.map(z=>Object.assign({},z)),pr=p.pre;p.sets=[{}];p.pre=0;form.s9xm=-1;drawPerf();plSum(x);snack('Séries vidées','Annuler',()=>{if(!form||!form.perf[x])return;form.perf[x].sets=bk;form.perf[x].pre=pr;drawPerf();plSum(x)});return}
},true);
/* saisie : la mention « repris de… » disparaît dès qu'on change une valeur ; brouillon à chaque frappe */
document.addEventListener('input',e=>{const t=e.target;if(!form||!t.closest||!t.closest('#sheet'))return;
  if(t.dataset.s9note!==undefined){const x=form.ex[+t.dataset.s9note];if(x!==undefined){(form.perf[x]=form.perf[x]||{}).n=t.value}}
  if(t.dataset.ps!==undefined){const p=form.perf[t.dataset.ps];if(p&&p.pre){p.pre=0;const c=t.closest('.pf'),s=c&&c.querySelector('.s9pre');if(s)s.remove()}
    const c=t.closest('.pf'),v=c&&c.querySelector('.s9v');if(v&&p)v.textContent=s9Vol(p.sets,t.dataset.ps)}
  s9DraftSave()});
document.addEventListener('click',e=>{if(form&&e.target.closest&&e.target.closest('#sheet'))s9DraftSave()});
/* ---- glisser un exercice par sa poignée ---- */
let s9Dg=null;
document.addEventListener('pointerdown',e=>{const h=e.target.closest('[data-s9drag]');if(!h||!form||form.ex.length<2)return;e.preventDefault();const c=h.closest('.pf');s9Dg={i:+h.dataset.s9drag,c,y0:e.clientY,to:+h.dataset.s9drag};c.classList.add('drag');try{h.setPointerCapture(e.pointerId)}catch(err){}});
document.addEventListener('pointermove',e=>{if(!s9Dg)return;e.preventDefault();s9Dg.c.style.transform='translateY('+(e.clientY-s9Dg.y0)+'px)';const L=[...document.querySelectorAll('#cPerf .pf[data-pfx]')];let to=s9Dg.i;
  L.forEach(r=>{const j=+r.dataset.pfx;if(j===s9Dg.i)return;const b=r.getBoundingClientRect(),m=b.top+b.height/2;if(j<s9Dg.i&&e.clientY<m)to=Math.min(to,j);if(j>s9Dg.i&&e.clientY>m)to=Math.max(to,j)});
  s9Dg.to=to;L.forEach(r=>r.classList.toggle('drop',+r.dataset.pfx===to&&to!==s9Dg.i))},{passive:false});
function s9DgEnd(){if(!s9Dg)return;const g=s9Dg;s9Dg=null;g.c.style.transform='';g.c.classList.remove('drag');if(g.to!==g.i&&form){const x=form.ex.splice(g.i,1)[0];form.ex.splice(g.to,0,x);form.s9m='';form.s9xm=-1;drawPerf();const r=document.querySelector('#cPerf .pf[data-pfx="'+g.to+'"]');if(r){r.classList.add('fl');setTimeout(()=>r.classList.remove('fl'),650)}}else document.querySelectorAll('#cPerf .pf.drop').forEach(r=>r.classList.remove('drop'))}
document.addEventListener('pointerup',s9DgEnd);document.addEventListener('pointercancel',s9DgEnd);
/* ---- mode séance en direct retiré (v9.0) : une séance en direct restée en cours devient un brouillon du formulaire ---- */
function s9FromRun(){const r=S.run;if(!r||!Array.isArray(r.ex))return;const ex=r.ex.filter(e=>e&&e.x&&Array.isArray(e.sets)&&e.sets.length);delete S.run;
  if(ex.length){const t0=new Date(r.t0||Date.now()),d=key(t0)>TK?TK:key(t0),f={date:d,place:r.pl||'street',types:[],ex:ex.map(e=>e.x),perf:{},tod:'',dur:'',feel:0,note:''};
    ex.forEach(e=>{f.perf[e.x]={sets:e.sets.map(z=>{const o={r:+z.r||'',kg:+z.kg||'',sec:+z.sec||''};if(+z.as>0)o.as=+z.as;if(+z.rpe>0)o.rpe=+z.rpe;else if(z.rir!==undefined&&z.rir!==''&&!isNaN(+z.rir))o.rir=+z.rir;return o})}});
    const tl=Math.max(0,...r.ex.flatMap(e=>(e.sets||[]).map(z=>+z.t||0))),m=r.t0&&tl>r.t0?Math.round((tl-r.t0-(+r.pzT||0))/60000):0;if(m>0&&m<=300)f.dur=m; /* durée : jusqu'à la dernière série faite */if(r.it)f.plan=r.it;
    try{localStorage.setItem(S9K,JSON.stringify({at:Date.now(),f}))}catch(e){}
    setTimeout(()=>snack('Séance en cours gardée','Ouvrir',()=>{sel=d;openForm()},8000),1500)}
  save()}
function lvBoot(){s9FromRun()}
/* ---- résumé après l'enregistrement : faits seulement, comparés à la séance précédente du même exercice ---- */
function s9Top(L,x){const W=(L||[]).filter(z=>s9Has(z)&&z.t!=='w'),B=W.length?W:(L||[]).filter(s9Has);if(!B.length)return null;const tm=isTimed(x),kgOn=B.some(z=>+z.kg>0);
  if(tm)return {k:'sec',v:Math.max(...B.map(z=>+z.sec||0))};if(kgOn){const kg=Math.max(...B.map(z=>+z.kg||0));return {k:'kg',v:kg,r:Math.max(...B.filter(z=>(+z.kg||0)===kg).map(z=>+z.r||0))}}return {k:'r',v:Math.max(...B.map(z=>+z.r||0))}}
function s9Delta(ss,x){const P=S.sessions.filter(s=>s.id!==ss.id&&s.perf&&s.perf[x]&&(s.date<ss.date||(s.date===ss.date&&(s.u||0)<(ss.u||0)))).sort((a,b)=>a.date<b.date?1:a.date>b.date?-1:(b.u||0)-(a.u||0));if(!P.length)return '';
  const a=s9Top(s9SetsOf(P[0].perf[x],x),x),b=s9Top(s9SetsOf(ss.perf[x],x),x);if(!a||!b)return '';const pdc=typeof lbTy==='function'&&lbTy(x)==='pdc',sg=v=>(v>0?'+':v<0?'−':'')+fmtN(Math.abs(v));
  if(b.k==='kg'&&a.k==='kg'){if(b.v!==a.v)return sg(b.v-a.v)+' kg'+(pdc?' de lest':'');if(b.r!==a.r)return sg(b.r-a.r)+' rép. à '+fmtN(b.v)+' kg';return 'pareil'}
  if(b.k!==a.k)return '';const d=b.v-a.v;return d?sg(d)+(b.k==='sec'?' s':' rép.'):'pareil'}
function s9Sum(ss,recs){ss=S.sessions.find(s=>s.id===ss.id)||ss;if(document.querySelector('#gsheet.open,#sheet.open')||window.__noSum9)return snack('Séance enregistrée','Partager',()=>shareCard(ss.id));const ex=ss.ex||[];let sets=0,vol=0;
  ex.forEach(x=>{const L=s9SetsOf(ss.perf&&ss.perf[x],x).filter(z=>z.t!=='w'),pdc=typeof lbTy==='function'&&lbTy(x)==='pdc';sets+=L.length;if(!pdc)L.forEach(z=>{vol+=(+z.r||0)*(+z.kg||0)})});
  const head=[ex.length+' exercice'+(ex.length>1?'s':''),sets?sets+' série'+(sets>1?'s':''):'',vol?fmtN(Math.round(vol))+' kg soulevés':'',+ss.dur>0?fmtDur(+ss.dur):''].filter(Boolean).join(' · ');
  const rows=ex.map(x=>{const d=s9Delta(ss,x),t=ss.perf&&ss.perf[x]?perfSets({sets:s9SetsOf(ss.perf[x],x)},x):'';return '<li><b>'+esc(x)+'</b>'+(t?'<span>'+esc(t)+'</span>':'')+(d?'<em class="'+(d[0]==='+'?'up':d==='pareil'?'eq':'dn')+'">'+esc(d==='pareil'?'pareil que la dernière fois':d+' par rapport à la dernière fois')+'</em>':'')+'</li>'}).join('');
  const R=(recs||[]).map(r=>'<li><b>'+esc(r.name)+'</b><span>'+esc(fmtN(r.v)+' '+unitL(r.unit)+(r.prev>0?' (avant : '+fmtN(r.prev)+')':''))+'</span></li>').join('');
  openSheet('<h2 class="t">Séance enregistrée</h2><p class="findsub">'+esc(fmtDay(parse(ss.date))+(head?' · '+head:''))+'</p>'+(R?'<h5 class="h5">Records</h5><ul class="s9sl rec">'+R+'</ul>':'')+(rows?'<ul class="s9sl">'+rows+'</ul>':'')
    +'<div class="acts"><button type="button" class="btn ghost" data-s9se="'+esc(ss.id)+'">'+ico('edit')+' Modifier</button><button type="button" class="btn ghost" data-s9sh="'+esc(ss.id)+'">'+ico('share')+' Partager</button><button type="button" class="btn" data-s9sc="1">Fermer</button></div>')}
document.addEventListener('click',e=>{const b=e.target.closest('[data-s9se],[data-s9sh],[data-s9sc]');if(!b)return;const d=b.dataset;closeSheet();if(d.s9se){sel=(S.sessions.find(s=>s.id===d.s9se)||{}).date||sel;openForm(d.s9se)}else if(d.s9sh)shareCard(d.s9sh)});
/* accès pour les tests automatiques (lecture de l'état, ouverture du formulaire) */
window.__t9={get form(){return form},get S(){return S},goTo:w=>goTo(w),openForm:e=>openForm(e),save:()=>save(),n9Parse:t=>n9Parse(t).map(i=>({name:i.name,need:i.need,n:i.n,g:i.g,k:i.k===null?null:Math.round(i.k),p:i.p===null?null:Math.round(i.p*10)/10,q:n9Qty(i)}))};
