/* ===================== v9.0 : carnet après séance (saisie groupée, mémoire des exercices, brouillon) =====================
   Décision du propriétaire (2026-12-13) : la séance se note après l'entraînement, dans un seul écran, sans valider série par série.
   - Par exercice, un tableau de séries toujours visible : Série · Kg (lest si poids du corps) · Rép. (ou secondes) · RIR ou RPE.
     Tout se modifie sur place ; « + Série » recopie la dernière ; toucher le numéro d'une série : type (échauffement,
     dégressive, échec), dupliquer, supprimer (avec annulation).
   - Colonnes vides à chaque séance (v9.2) : « Dernière fois » et le prévu du programme sont écrits à côté, jamais remplis d'office.
   - Exercices déplacés au doigt (poignée) ou par le menu de l'exercice ; superset avec l'exercice suivant ; assistance
     (élastique) ; note de l'exercice.
   - « Partir de » : dernière séance ou une séance passée (copie complète, tout reste modifiable).
   - Brouillon enregistré à chaque modification : une fermeture accidentelle ne perd rien.
   Format des séances inchangé (perf[x].sets) ; champs ajoutés, facultatifs : sets[i].t ('w' échauffement, 'd' dégressive,
   'f' échec), perf[x].sup (1 = superset avec l'exercice suivant), perf[x].n (note de l'exercice).
   v9.2 (demande du propriétaire, 2026-12-19) :
   - Les colonnes Kg / Rép. démarrent vides : plus rien n'est repris de la dernière fois (une ligne vide, « + Série » recopie
     la ligne qu'on vient de remplir). La dernière fois reste écrite en petit au-dessus du tableau, pour mémoire.
   - Format de l'exercice : Séries (par défaut), EMOM, Pyramide ou Test de max. perf[x].fm = 'emom' | 'pyr' | 'max' ;
     perf[x].em = {n (minutes), rpm (rép. par minute), tot (total), kg, iv?} ; perf[x].py = {a (départ), b (sommet), st (pas),
     sh ('ud' | 'u' | 'd'), kg, L (marches)}. Les séries (perf[x].sets) en sont déduites à l'enregistrement (une par minute,
     total réparti ; une par marche). Les répétitions d'un EMOM ou d'une pyramide ne comptent jamais comme record d'une série
     (noMax, app.js) : ni dans les records, ni dans « meilleure série » des Progrès. */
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
function s9Touched(x){const p=form&&form.perf[x];if(!p||p.pre)return false;if(p.fm==='emom'&&p.em&&(+p.em.tot||+p.em.n||+p.em.rpm))return true;if(p.fm==='pyr'&&s9PyL(p.py).length)return true;return (Array.isArray(p.sets)&&p.sets.some(s9Has))||+p.s>0||+p.r>0||+p.kg>0||+p.sec>0||!!String(p.n||'').trim()}
/* dernière fois (hors séance modifiée) : {d, sets} */
function s9Last(x,f){const ed=form&&form.editId,sm=q=>f===undefined||(f==='emom'||f==='pyr'?q.fm===f:!noMax(q)),L=S.sessions.filter(s=>s.id!==ed&&s.perf&&s.perf[x]&&sm(s.perf[x])).sort((a,b)=>a.date<b.date?1:a.date>b.date?-1:0);if(!L.length)return null;const sets=s9SetsOf(L[0].perf[x],x);return sets.length?{d:L[0].date,sets,p:L[0].perf[x]}:null}
/* v9.2 : un exercice ajouté démarre avec une ligne vide (décision du propriétaire : rien de la dernière fois dans les colonnes) */
function s9Fill(x){if(!form)return;const p=form.perf[x]=form.perf[x]||{};if(Array.isArray(p.sets)&&p.sets.length)return;p.sets=[{}];
  if(typeof plSum==='function')plSum(x)}
/* colonne d'effort : RIR par défaut, RPE au choix, masquable dans Réglages */
const s9Eff=()=>typeof effMode==='function'?effMode():'';
function s9Vol(L,x){const W=L.filter(z=>s9Has(z)&&z.t!=='w'),pdc=typeof lbTy==='function'&&lbTy(x)==='pdc';let kg=0,r=0,sec=0;W.forEach(z=>{kg+=(+z.r||0)*(+z.kg||0);r+=+z.r||0;sec+=+z.sec||0});
  const P=[W.length+' série'+(W.length>1?'s':'')];if(sec)P.push(fmtN(sec)+' s');else if(kg&&!pdc)P.push(fmtN(Math.round(kg))+' kg');else if(r)P.push(fmtN(r)+' rép.');return P.join(' · ')}
function s9Row(x,xi,i,z,tm,ef,asOn,open){const v=k=>z[k]!==undefined&&z[k]!==null?String(z[k]):'',lab=x+' · série '+(i+1),inp=(k,ph,st,cl,mn,mx)=>'<input type="text" inputmode="'+(k==='r'||k==='sec'||k==='rir'?'numeric':'decimal')+'" autocomplete="off" enterkeyhint="next"'+(cl?' class="'+cl+'" tabindex="-1"':'')+' placeholder="'+ph+'" value="'+esc(v(k))+'" data-ps="'+esc(x)+'" data-pi="'+i+'" data-pk="'+k+'" aria-label="'+esc(lab+' · '+({kg:'kg',r:'répétitions',sec:'secondes',as:'assistance (kg)',rir:'RIR',rpe:'RPE'}[k]))+'">';
  return '<div class="s9r'+(s9TL[z.t]?' t-'+z.t:'')+'"><button type="button" class="s9n" data-s9m="'+xi+':'+i+'" aria-expanded="'+!!open+'" aria-label="'+esc(lab+' : options')+'">'+(i+1)+(s9TL[z.t]?'<small>'+s9TL[z.t]+'</small>':'')+'</button>'
   +inp('kg','–','0.5')+inp(tm?'sec':'r','–')+(ef?inp(ef,'–',ef==='rpe'?'0.5':'1','s9ef',ef==='rpe'?1:0,ef==='rpe'?10:5):'')+(asOn?inp('as','–','0.5','s9as'):'')+'</div>'
   +(open?'<div class="s9menu" role="group" aria-label="'+esc(lab)+'"><div class="chips">'+S9T.map(t=>'<button type="button" class="chip" data-s9t="'+xi+':'+i+':'+t[0]+'" aria-pressed="'+((z.t||'')===t[0])+'">'+t[1]+'</button>').join('')+'</div><div class="s9ma"><button type="button" class="btn ghost sm" data-s9dup="'+xi+':'+i+'">'+ico('copy')+' Dupliquer</button><button type="button" class="btn ghost sm" data-s9del="'+xi+':'+i+'">'+ico('trash')+' Supprimer</button></div></div>':'')}
function s9Card(x,xi,N){const p=form.perf[x]=form.perf[x]||{};if(!Array.isArray(p.sets)||!p.sets.length)s9Fill(x);const tm=isTimed(x),ef=s9Eff(),asOn=!tm&&(p.asOn||p.sets.some(z=>+z.as>0)),pdc=typeof lbTy==='function'&&lbTy(x)==='pdc',om=form.s9m||'',xm=form.s9xm===xi;
  const fm=tm?'':(S9FN[p.fm]!==undefined?p.fm||'':''),fx=form.s9fx===xi,sp=fm==='emom'||fm==='pyr';
  const l=s9Last(x,fm||''),lt=l?'Dernière fois · '+s9Day(l.d)+' : '+perfSets(noMax(l.p)?l.p:{sets:l.sets.filter(s9Has)},x):'',pre=p.pre==='last'?'Repris de ta dernière fois':p.pre==='plan'?'Repris du programme':p.pre==='copy'?'Repris de la séance copiée':'';
  const cols='<div class="s9r s9hd" aria-hidden="true"><span>Série</span><span>'+(pdc?'Lest kg':'Kg')+'</span><span>'+(tm?'Secondes':'Rép.')+'</span>'+(ef?'<button type="button" class="s9efb" data-s9eff="1" tabindex="-1">'+effLab(ef)+'</button>':'')+(asOn?'<span>Assist.</span>':'')+'</div>';
  return '<div class="pf s9c'+(p.sup?' sup':'')+(asOn?' as':'')+(ef?' ef':'')+'" data-pfx="'+xi+'"><div class="s9top"><span class="s9h" data-s9drag="'+xi+'" role="button" tabindex="-1" aria-label="'+esc('Glisser pour déplacer '+x)+'">'+GRIP+'</span><b>'+esc(x)+'</b>'+(tm?'':'<button type="button" class="s9fmb'+(fm?' on':'')+'" data-s9fm="'+xi+'" aria-expanded="'+fx+'">'+esc(S9FN[fm])+'</button>')+'<button type="button" class="ib sm2" data-s9xm="'+xi+'" aria-expanded="'+xm+'" aria-label="'+esc('Options '+deMot(x))+'"><svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><circle cx="5" cy="12" r="1.9"/><circle cx="12" cy="12" r="1.9"/><circle cx="19" cy="12" r="1.9"/></svg></button></div>'
   +(typeof plPerfPlan==='function'?'<span class="pfi">'+plPerfPlan(x)+'</span>':'')
   +(fx?'<div class="s9fx" role="group" aria-label="'+esc('Format : '+x)+'"><div class="chips">'+S9F.map(f=>'<button type="button" class="chip" data-s9fs="'+xi+':'+f[0]+'" aria-pressed="'+(fm===f[0])+'">'+f[1]+'</button>').join('')+'</div><p class="note">Les répétitions d\'un EMOM ou d\'une pyramide ne comptent pas comme record. Un test de max, oui.</p></div>':'')
   +(xm?'<div class="s9xm" role="group" aria-label="'+esc('Options '+deMot(x))+'">'+(N>1?'<button type="button" class="btn ghost sm" data-pfmv="'+xi+':-1"'+(xi?'':' disabled')+'>'+ico('up')+' Monter</button><button type="button" class="btn ghost sm" data-pfmv="'+xi+':1"'+(xi<N-1?'':' disabled')+'>'+ico('up','dn')+' Descendre</button>':'')
     +(xi<N-1?'<button type="button" class="btn ghost sm" data-s9sup="'+xi+'" aria-pressed="'+!!p.sup+'">'+(p.sup?'Retirer le superset':'Superset avec le suivant')+'</button>':'')
     +(!tm&&!asOn&&pdc?'<button type="button" class="btn ghost sm" data-psas="'+esc(x)+'">Avec assistance</button>':'')
     +'<button type="button" class="btn ghost sm" data-s9nt="'+xi+'">'+(p.nOn||(p.n||'').trim()?'Masquer la note':'Ajouter une note')+'</button>'
     +'<button type="button" class="btn ghost sm" data-s9clr="'+xi+'">Vider les séries</button><button type="button" class="btn ghost sm danger" data-pfrm="'+xi+'">'+ico('close')+' Retirer l\'exercice</button></div>':'')
   +(lt||pre?'<p class="s9last">'+(pre?'<span class="s9pre"><span>'+esc(pre+(p.pre==='last'&&l?' ('+s9Day(l.d)+')':''))+'</span> · <button type="button" class="lnk" data-s9clr="'+xi+'">Vider</button></span>':'')+(lt&&!p.pre?'<span>'+esc(lt)+'</span>':'')+'</p>':'')
   +(fm==='emom'?s9EmHtml(x,xi,p,pdc):fm==='pyr'?s9PyHtml(x,xi,p,pdc):s9SuggHtml(x,xi,p)+'<div class="s9t">'+cols+p.sets.map((z,i)=>s9Row(x,xi,i,z,tm,ef,asOn,om===xi+':'+i)).join('')+'</div>')
   +(p.nOn||(p.n||'').trim()?'<textarea class="s9note" rows="2" maxlength="300" data-s9note="'+xi+'" placeholder="Note sur cet exercice (facultatif)" aria-label="'+esc('Note : '+x)+'">'+esc(p.n||'')+'</textarea>':'')
   +'<div class="s9f">'+(sp?'':'<button type="button" class="btn ghost sm" data-s9add="'+xi+'">+ Série</button>')+'<span class="s9v">'+esc(sp?s9FmVol(p):s9Vol(p.sets,x))+'</span></div></div>'
   +(p.sup&&xi<N-1?'<div class="s9sup" aria-hidden="true"><span>Superset</span></div>':'')}
/* ---- v9.2 : format de l'exercice ---- */
const S9F=[['','Séries'],['emom','EMOM'],['pyr','Pyramide'],['max','Test de max']],S9FN={'':'Séries',emom:'EMOM',pyr:'Pyramide',max:'Test de max'};
const s9Nb=v=>{const n=parseFloat(String(v===undefined||v===null?'':v).replace(',','.'));return isNaN(n)?0:n};
function s9Fld(x,xi,k,lab,ph,v,att,mode){return '<label class="s9ef2"><small>'+lab+'</small><input type="text" inputmode="'+(mode||'numeric')+'" autocomplete="off" enterkeyhint="next" '+att+'="'+xi+':'+k+'" value="'+esc(v===undefined||v===null?'':String(v))+'" placeholder="'+ph+'" aria-label="'+esc(x+' · '+lab)+'"></label>'}
function s9EmHtml(x,xi,p,pdc){const e=p.em=p.em||{},au=s9Nb(e.n)*s9Nb(e.rpm);
  return '<div class="s9em">'+s9Fld(x,xi,'n','Minutes','10',e.n,'data-s9e')+s9Fld(x,xi,'rpm','Rép./min','8',e.rpm,'data-s9e')+s9Fld(x,xi,'tot','Total',au?String(au):'–',e.tot,'data-s9e')+s9Fld(x,xi,'kg',pdc?'Lest kg':'Kg','–',e.kg,'data-s9e','decimal')+'</div>'
   +'<p class="note s9emh">Total : laisse vide s\'il vaut minutes × répétitions, sinon écris le vrai (ex. 81).</p>'}
/* marches d'une pyramide : notées telles quelles (minuteur), sinon départ → sommet → départ */
function s9PyL(py){py=py||{};if(Array.isArray(py.L)&&py.L.length)return py.L.map(v=>Math.round(+v||0)).filter(v=>v>0);const b=Math.round(s9Nb(py.b));if(!(b>0))return [];
  const a=Math.max(1,Math.round(s9Nb(py.a))||1);return pySteps({pyStart:Math.min(a,b),pyTop:b,pyStep:Math.max(1,Math.round(s9Nb(py.st))||1),pyShape:py.sh||'ud'})}
function s9PyFrom(L){L=(L||[]).map(v=>Math.round(+v||0)).filter(v=>v>0);if(!L.length)return {};const mx=Math.max(...L),f=L[0],z=L[L.length-1];return {L,a:Math.min(f,z),b:mx,st:L.length>1?Math.abs(L[1]-L[0])||1:1,sh:f===mx&&z!==mx?'d':z===mx&&f!==mx?'u':'ud'}}
const s9PyPrev=L=>L.length?esc(L.join(' · '))+' <b>= '+L.reduce((a,b)=>a+b,0)+' rép.</b>':esc('Indique le sommet de ta pyramide.');
function s9PyHtml(x,xi,p,pdc){const q=p.py=p.py||{},L=s9PyL(q);
  return '<div class="s9em">'+s9Fld(x,xi,'a','Départ','1',q.a,'data-s9y')+s9Fld(x,xi,'b','Sommet','10',q.b,'data-s9y')+s9Fld(x,xi,'st','Pas','1',q.st,'data-s9y')+s9Fld(x,xi,'kg',pdc?'Lest kg':'Kg','–',q.kg,'data-s9y','decimal')+'</div>'
   +'<div class="chips s9pys">'+[['ud','Montée et descente'],['u','Montée seule'],['d','Descente seule']].map(o=>'<button type="button" class="chip" data-s9ys="'+xi+':'+o[0]+'" aria-pressed="'+((q.sh||'ud')===o[0])+'">'+o[1]+'</button>').join('')+'</div><p class="s9pyp" data-s9yp="'+xi+'">'+s9PyPrev(L)+'</p>'}
function s9FmVol(p){if(p.fm==='emom'){const e=p.em||{},tot=s9Nb(e.tot)||s9Nb(e.n)*s9Nb(e.rpm);return tot?(s9Nb(e.n)?s9Nb(e.n)+' min · ':'')+tot+' rép. au total':'Note les minutes et les répétitions'}
  return ''} /* pyramide : le total est déjà dans l'aperçu des marches (pas de doublon) */
/* texte d'une performance EMOM ou pyramide (historique, résumé, dernière fois) */
function s9FmTxt(p,x){const pdc=typeof lbTy==='function'&&lbTy(x)==='pdc',L=(Array.isArray(p.sets)?p.sets:[]).filter(s9Has),q=(p.fm==='emom'?p.em:p.py)||{},kg=Math.max(0,s9Nb(q.kg),...L.map(z=>+z.kg||0)),K=kg?' · '+(pdc?'+':'')+fmtN(kg)+' kg':'';
  if(p.fm==='emom'){const tot=s9Nb(q.tot)||L.reduce((a,z)=>a+(+z.r||0),0);return 'EMOM'+(s9Nb(q.n)?' '+s9Nb(q.n)+' min':'')+(tot?' · '+tot+' rép.':'')+K}
  let M=s9PyL(q);if(!M.length)M=L.map(z=>+z.r||0).filter(v=>v>0);const mx=M.length?Math.max(...M):0,tot=M.reduce((a,b)=>a+b,0),pts=M.length?[M[0]]:[];if(M.length){if(mx!==pts[0])pts.push(mx);if(M[M.length-1]!==pts[pts.length-1])pts.push(M[M.length-1])}
  return 'Pyramide'+(pts.length?' '+pts.join('→'):'')+(tot?' · '+tot+' rép.':'')+K}
/* enregistrement : séries déduites du format (null = séries telles quelles) */
function s9FmOut(x,p){if(!p||isTimed(x))return null;
  if(p.fm==='emom'){const e=p.em||{},n=Math.min(120,Math.round(s9Nb(e.n))),rpm=Math.round(s9Nb(e.rpm)),tot=Math.round(s9Nb(e.tot))||n*rpm,kg=Math.max(0,s9Nb(e.kg));if(!(tot>0))return {sets:[],o:null};
    let sets;if(n>0&&tot>=n){const b=Math.floor(tot/n),m=tot-b*n;sets=Array.from({length:n},(_,i)=>({r:b+(i<m?1:0),kg,sec:0}))}else sets=[{r:tot,kg,sec:0}];
    const o={n:n>0?n:0,rpm:rpm>0?rpm:0,tot};if(kg)o.kg=kg;if(+e.iv>0&&+e.iv!==60)o.iv=+e.iv;return {sets,o:{fm:'emom',em:o}}}
  if(p.fm==='pyr'){const q=p.py||{},L=s9PyL(q),kg=Math.max(0,s9Nb(q.kg));if(!L.length)return {sets:[],o:null};const o={L,b:Math.max(...L)};['a','st'].forEach(k=>{const v=Math.round(s9Nb(q[k]));if(v>0)o[k]=v});if(q.sh&&q.sh!=='ud')o.sh=q.sh;if(kg)o.kg=kg;
    return {sets:L.map(r=>({r,kg,sec:0})),o:{fm:'pyr',py:o}}}
  return null}
/* proposition expliquée (Réglages > Séance > Propositions) : seulement sur des séries reprises telles quelles ; « Utiliser » remplit les séries de travail */
function s9Sugg(x,p){if(p.fm==='emom'||p.fm==='pyr'||(p.sets.some(s9Has)&&p.pre!=='last'&&p.pre!=='plan')||typeof lvSugg!=='function')return null;const g=lvSugg({x,p:form.pl&&form.pl[x]||{},sets:[]});if(!g)return null;const tm=isTimed(x),W=p.sets.filter(z=>z.t!=='w');
  if(W.length&&W.every(z=>(tm?+z.sec===+g.v.sec:+z.r===+g.v.r)&&(+z.kg||0)===(+g.v.kg||0)))return null;return g}
function s9SuggHtml(x,xi,p){const g=s9Sugg(x,p);if(!g)return '';const tm=isTimed(x),pdc=typeof lbTy==='function'&&lbTy(x)==='pdc',t=(tm?(g.v.sec||0)+' s':(g.v.r||0)+' rép.')+(g.v.kg?' · '+(pdc?'+':'')+fmtN(g.v.kg)+' kg':'');
  return '<p class="s9sug"><span>Proposition : <b>'+esc(t)+'</b> · '+esc(g.why)+'</span><button type="button" class="lnk" data-s9sug="'+xi+'">Utiliser</button></p>'}
/* tout le bloc des exercices (appelé par drawPerf) */
function s9Draw(){const el=$('cPerf');if(!el||!form)return;const N=form.ex.length;
  el.innerHTML=(typeof plPerfHead==='function'?plPerfHead():'')+(N?form.ex.map((x,xi)=>s9Card(x,xi,N)).join(''):'<p class="findsub s9empty">Ajoute les exercices que tu as faits, puis note tes séries.</p>');
  const L=s9Inps();if(L.length)L[L.length-1].setAttribute('enterkeyhint','done');s9FromDraw();s9DraftSave()}
/* « Partir de » : seulement pour une nouvelle séance encore vide */
function s9FromDraw(){const r=$('redo'),p=$('s9past');if(!r||!p||!form)return;const show=!form.editId&&!form.ex.length&&S.sessions.length>0;r.hidden=!show;p.hidden=!show||S.sessions.length<2}
function s9Copy(id){const s=S.sessions.find(q=>q.id===id);if(!s||!form)return;form.place=s.place||form.place;form.types=(s.types||[]).filter(okT);form.ex=s.ex.slice();form.perf={};
  s.ex.forEach(x=>{const sets=s9SetsOf(s.perf&&s.perf[x],x),q=form.perf[x]={},sp=s.perf&&s.perf[x];if(sets.length){q.sets=sets;q.pre='copy'}if(sp&&sp.sup)q.sup=1;if(sp&&S9FN[sp.fm]!==undefined&&sp.fm){q.fm=sp.fm;if(sp.em)q.em=clone(sp.em);if(sp.py)q.py=clone(sp.py)}if(typeof plSum==='function')plSum(x)});
  if(s.dur&&!form.dur)form.dur=s.dur;drawForm();toast('Séance du '+s9Day(s.date)+' reprise : change ce qui a bougé')}
function s9PastSheet(){const L=S.sessions.slice().sort((a,b)=>a.date<b.date?1:a.date>b.date?-1:0).slice(0,20);
  openSheet('<h2 class="t">Partir d\'une séance passée</h2><p class="findsub">Exercices et séries sont copiés ; tu changes seulement ce qui a bougé.</p><div class="s9pl">'+L.map(s=>'<button type="button" class="s9ps" data-s9cp="'+esc(s.id)+'"><b>'+esc(fmtDay(parse(s.date)))+'</b><span>'+esc((plN[s.place]||s.place||'')+(s.ex.length?' · '+s.ex.slice(0,4).join(', ')+(s.ex.length>4?'…':''):''))+'</span></button>').join('')+'</div>')}
/* ---- brouillon (fermeture accidentelle, appli quittée) ---- */
const S9K='carnet-draft9';
function s9DraftSave(){if(form)tard(s9DraftNow,250)}
function s9DraftNow(){if(!form)return;try{const has=form.ex.length||(form.note||'').trim();if(has)localStorage.setItem(S9K,JSON.stringify({at:Date.now(),f:form}));else localStorage.removeItem(S9K)}catch(e){}}
function s9DraftGet(){try{const d=JSON.parse(localStorage.getItem(S9K)||'null');if(d&&d.f&&Array.isArray(d.f.ex)&&Date.now()-d.at<14*864e5)return d}catch(e){}return null}
function s9DraftDel(){tard(s9DraftNow,0);try{localStorage.removeItem(S9K)}catch(e){}}
/* ouverture : reprend le brouillon s'il correspond (nouvelle séance, ou la même séance modifiée) */
function s9Open(es){const d=s9DraftGet();form.pick=0;form.s9m='';form.s9xm=-1;
  if(es){form.ex0=es.ex.slice();form.ex.forEach(x=>{const p=form.perf[x]=form.perf[x]||{};if(!(Array.isArray(p.sets)&&p.sets.some(s9Has))){const L=s9SetsOf(p,x);if(L.length)p.sets=L}})}
  if(d&&((es&&d.f.editId===es.id)||(!es&&!d.f.editId))){form=d.f;form.pick=0;form.s9m='';form.s9xm=-1;form.drafted=d.at}
  const b=$('s9draft');if(b)b.innerHTML=form.drafted?'<p class="s9dr"><span>'+esc('Brouillon repris ('+new Date(form.drafted).toLocaleString(LOC(),{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'})+')')+'</span><button type="button" class="lnk" data-s9fresh="1">Recommencer à zéro</button></p>':''}
/* « Annuler » : la saisie est abandonnée (brouillon effacé), avec un bandeau pour revenir en arrière */
function s9Cancel(){const f=form;s9DraftDel();close();if(f&&(f.ex.length||String(f.note||'').trim()))snack('Saisie abandonnée','Annuler',()=>{try{localStorage.setItem(S9K,JSON.stringify({at:Date.now(),f}))}catch(e){}openForm(f.editId||undefined)},6000)}
/* ---- choix des exercices (panneau par-dessus le formulaire) ---- */
function s9Pick(on){if(!form)return;form.pick=on?1:0;const p=$('s9pick');if(!p)return;p.hidden=!on;if(edit){edit=false;save();if(!on)drawForm()} /* v9.2 (bug) : ouvrir ou fermer le choix quitte « Modifier la liste » : la liste redevient cochable */if(on){$('fxQ').value='';drawForm();p.classList.add('on');p.scrollTop=0;setTimeout(()=>{const q=$('fxQ');if(q&&matchMedia('(hover:hover)').matches)q.focus()},60)}else{p.classList.remove('on');const n=form.ex.length,c=document.querySelector('#cPerf .pf[data-pfx="'+(n-1)+'"]');if(c&&form.s9new)c.scrollIntoView({block:'center',behavior:'smooth'});form.s9new=0}
  s9PickN()}
function s9PickN(){const k=$('s9pickN');if(k&&form)k.textContent=form.ex.length?form.ex.length+' exercice'+(form.ex.length>1?'s':''):''}
/* ---- clics ---- */
document.addEventListener('click',e=>{if(!form)return;const b=e.target.closest('[data-s9m],[data-s9sug],[data-s9t],[data-s9dup],[data-s9del],[data-s9add],[data-s9xm],[data-s9sup],[data-s9nt],[data-s9clr],[data-s9eff],[data-s9cp],[data-s9fresh],[data-s9fm],[data-s9fs],[data-s9ys],#s9add,#s9past,#s9pickOk');if(!b)return;const d=b.dataset;
  if(b.id==='s9add'){s9Pick(1);return}
  if(b.id==='s9pickOk'){s9Pick(0);return}
  if(b.id==='s9past'){s9PastSheet();return}
  if(d.s9cp){closeSheet();s9Copy(d.s9cp);return}
  if(d.s9fresh){s9DraftDel();const ed=form.editId,pl=form.s9pl;close();if(pl)plLog(pl);else openForm(ed||undefined);return}
  if(d.s9eff){S.eff=effMode()==='rir'?'rpe':'rir';save();drawPerf();toast(effMode()==='rpe'?'RPE : effort de 1 à 10':'RIR : répétitions qui restaient');return}
  const xi=+(d.s9m||d.s9sug||d.s9t||d.s9dup||d.s9del||d.s9add||d.s9xm||d.s9sup||d.s9nt||d.s9clr||d.s9fm||d.s9fs||d.s9ys||'0').split(':')[0],x=form.ex[xi];if(x===undefined)return;const p=form.perf[x]=form.perf[x]||{};p.sets=Array.isArray(p.sets)?p.sets:[];
  if(d.s9fm!==undefined){form.s9fx=form.s9fx===xi?-1:xi;form.s9xm=-1;form.s9m='';drawPerf();return}
  if(d.s9fs!==undefined){const f=d.s9fs.split(':')[1]||'',R0=p.sets.filter(s9Has).filter(z=>z.t!=='w'),tot=R0.reduce((a,z)=>a+(+z.r||0),0),kg=Math.max(0,...R0.map(z=>+z.kg||0));
    if(f==='emom'){p.em=p.em||{};if(!s9Nb(p.em.tot)&&!s9Nb(p.em.n)&&tot)p.em.tot=tot;if(!s9Nb(p.em.kg)&&kg)p.em.kg=kg}
    if(f==='pyr'){p.py=p.py||{};const L=R0.map(z=>+z.r||0).filter(v=>v>0);if(!s9PyL(p.py).length&&L.length)Object.assign(p.py,s9PyFrom(L));if(!s9Nb(p.py.kg)&&kg)p.py.kg=kg}
    if(f)p.fm=f;else delete p.fm;p.pre=0;form.s9fx=-1;drawPerf();if(typeof plSum==='function')plSum(x);return}
  if(d.s9ys!==undefined){p.py=p.py||{};p.py.sh=d.s9ys.split(':')[1]||'ud';delete p.py.L;drawPerf();return}
  if(d.s9xm!==undefined){form.s9xm=form.s9xm===xi?-1:xi;form.s9m='';drawPerf();return}
  if(d.s9m!==undefined){form.s9m=form.s9m===d.s9m?'':d.s9m;form.s9xm=-1;drawPerf();return}
  if(d.s9t!==undefined){const [,i,t]=d.s9t.split(':');if(p.sets[+i]){if(t)p.sets[+i].t=t;else delete p.sets[+i].t}p.pre=0;form.s9m='';drawPerf();plSum(x);return}
  if(d.s9dup!==undefined){const i=+d.s9dup.split(':')[1],z=p.sets[i];if(!z)return;p.sets.splice(i+1,0,Object.assign({},z));p.pre=0;form.s9m='';drawPerf();plSum(x);return}
  if(d.s9del!==undefined){const i=+d.s9del.split(':')[1],z=p.sets[i];if(!z)return;const pr=p.pre;p.sets.splice(i,1);if(!p.sets.length)p.sets.push({});p.pre=0;form.s9m='';drawPerf();plSum(x);const s1=JSON.stringify(p.sets);snack('Série supprimée','Annuler',()=>{if(!form||form.perf[x]!==p)return;if(JSON.stringify(p.sets)===s1)p.pre=pr;if(p.sets.length===1&&!s9Has(p.sets[0]))p.sets=[];p.sets.splice(Math.min(i,p.sets.length),0,z);drawPerf();plSum(x)});return}
  if(d.s9add!==undefined){const l=p.sets[p.sets.length-1],n={};if(l)['r','kg','sec','as','rir','rpe'].forEach(k=>{if(l[k]!==undefined&&l[k]!=='')n[k]=l[k]});p.sets.push(n);p.pre=0;drawPerf();plSum(x);
    const r=document.querySelectorAll('#cPerf .pf[data-pfx="'+xi+'"] .s9r:not(.s9hd)'),last=r[r.length-1],inp=last&&last.querySelector('input[data-pk="'+(isTimed(x)?'sec':'r')+'"]');if(inp&&(s9Kb.on||matchMedia('(hover:hover)').matches)){inp.focus();try{inp.select()}catch(er){}}return}
  if(d.s9sug!==undefined){const g=s9Sugg(x,p);if(!g)return;const bk=p.sets.map(z=>Object.assign({},z)),pr=p.pre,tm=isTimed(x);if(!p.sets.some(s9Has)){const l=s9Last(x,""),n=Math.max(1,Math.min(10,l?l.sets.filter(z=>z.t!=='w').length:1));p.sets=Array.from({length:n},()=>({}))}p.sets.forEach(z=>{if(z.t==='w')return;if(tm)z.sec=g.v.sec;else z.r=g.v.r;if(g.v.kg!==undefined)z.kg=g.v.kg||''});p.pre=0;drawPerf();plSum(x);snack('Proposition utilisée','Annuler',()=>{if(!form||form.perf[x]!==p)return;p.sets=bk;p.pre=pr;drawPerf();plSum(x)});return}
  if(d.s9sup!==undefined){p.sup=p.sup?0:1;form.s9xm=-1;drawPerf();return}
  if(d.s9nt!==undefined){p.nOn=!(p.nOn||(p.n||'').trim());if(!p.nOn)p.n='';form.s9xm=-1;drawPerf();if(p.nOn){const t=document.querySelector('[data-s9note="'+xi+'"]');if(t)t.focus()}return}
  if(d.s9clr!==undefined){const bk=p.sets.map(z=>Object.assign({},z)),pr=p.pre;p.sets=[{}];p.pre=0;form.s9xm=-1;drawPerf();plSum(x);snack('Séries vidées','Annuler',()=>{if(!form||form.perf[x]!==p)return;p.sets=bk;p.pre=pr;drawPerf();plSum(x)});return}
},true);
/* saisie : la mention « repris de… » disparaît dès qu'on change une valeur ; brouillon à chaque frappe */
document.addEventListener('input',e=>{const t=e.target;if(!form||!t.closest||!t.closest('#sheet'))return;
  if(t.dataset.s9e!==undefined||t.dataset.s9y!==undefined){const em=t.dataset.s9e!==undefined,[a,k]=(em?t.dataset.s9e:t.dataset.s9y).split(':'),x=form.ex[+a];if(x===undefined)return;const p=form.perf[x]=form.perf[x]||{},c=t.closest('.pf');
    if(em){p.em=p.em||{};p.em[k]=t.value;const ti=c&&c.querySelector('[data-s9e="'+a+':tot"]');if(ti&&k!=='tot'&&k!=='kg'){const au=s9Nb(p.em.n)*s9Nb(p.em.rpm);ti.placeholder=au?String(au):'–'}}
    else{p.py=p.py||{};p.py[k]=t.value;if(k!=='kg')delete p.py.L;const pv=c&&c.querySelector('[data-s9yp]');if(pv)pv.innerHTML=s9PyPrev(s9PyL(p.py))}
    p.pre=0;const v=c&&c.querySelector('.s9v');if(v)v.textContent=s9FmVol(p);s9DraftSave();return}
  if(t.dataset.s9note!==undefined){const x=form.ex[+t.dataset.s9note];if(x!==undefined){(form.perf[x]=form.perf[x]||{}).n=t.value}}
  if(t.dataset.ps!==undefined){const p=form.perf[t.dataset.ps];if(p&&p.pre){p.pre=0;const c=t.closest('.pf'),s=c&&c.querySelector('.s9pre');if(s)s.remove()}
    const c=t.closest('.pf'),v=c&&c.querySelector('.s9v');if(v&&p)v.textContent=s9Vol(p.sets,t.dataset.ps)}
  s9DraftSave()});
document.addEventListener('click',e=>{if(form&&e.target.closest&&e.target.closest('#sheet'))s9DraftSave()},true); /* v9.5 : avant les autres (capture) ; un bouton qui se remplace lui-même (« Effacer le ressenti ») n'était plus dans la feuille au moment de regarder, et le brouillon gardait l'ancienne valeur (B-120) */
/* ---- glisser un exercice par sa poignée (v9.1 : liste compacte pendant le geste, défilement automatique, geste interrompu = rien ne bouge) ---- */
const s9Cards=()=>[...document.querySelectorAll('#cPerf .pf[data-pfx]')];
document.addEventListener('pointerdown',e=>{const h=e.target.closest('[data-s9drag]');if(!h||!form||form.ex.length<2)return;const c=h.closest('.pf');form.s9m='';form.s9xm=-1;
  r9Drag(e,{h,it:c,items:s9Cards,wrap:$('cPerf'),
    drop:(i,to,y)=>{if(!form)return;const x=form.ex.splice(i,1)[0];form.ex.splice(to,0,x);drawPerf();r9Land(document.querySelector('#cPerf .pf[data-pfx="'+to+'"]'),y)},
    back:y=>r9Land(c,y)})});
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
function s9Delta(ss,x){const cur=ss.perf&&ss.perf[x],fk=q=>q&&(q.fm==='emom'||q.fm==='pyr')?q.fm:'';const P=S.sessions.filter(s=>s.id!==ss.id&&s.perf&&s.perf[x]&&fk(s.perf[x])===fk(cur)&&(s.date<ss.date||(s.date===ss.date&&(s.u||0)<(ss.u||0)))).sort((a,b)=>a.date<b.date?1:a.date>b.date?-1:(b.u||0)-(a.u||0));if(!P.length)return '';
  if(fk(cur)){const T2=q=>(q.sets||[]).reduce((a,z)=>a+(+z.r||0),0),dd=T2(cur)-T2(P[0].perf[x]);return dd?(dd>0?'+':'−')+fmtN(Math.abs(dd))+' rép. au total':'pareil'} /* v9.2 : un EMOM se compare à un EMOM, une pyramide à une pyramide (total) */
  const a=s9Top(s9SetsOf(P[0].perf[x],x),x),b=s9Top(s9SetsOf(ss.perf[x],x),x);if(!a||!b)return '';const pdc=typeof lbTy==='function'&&lbTy(x)==='pdc',sg=v=>(v>0?'+':v<0?'−':'')+fmtN(Math.abs(v));
  if(b.k==='kg'&&a.k==='kg'){if(b.v!==a.v)return sg(b.v-a.v)+' kg'+(pdc?' de lest':'');if(b.r!==a.r)return sg(b.r-a.r)+' rép. à '+fmtN(b.v)+' kg';return 'pareil'}
  if(b.k!==a.k)return '';const d=b.v-a.v;return d?sg(d)+(b.k==='sec'?' s':' rép.'):'pareil'}
function s9Sum(ss,recs){ss=S.sessions.find(s=>s.id===ss.id);if(!ss||undoOn())return; /* v9.3 : affiché 3 à 5 s après l'enregistrement : rien si la séance vient d'être supprimée ou si « Annuler » attend */if(document.querySelector('#gsheet.open,#sheet.open')||window.__noSum9)return snack('Séance enregistrée','Partager',()=>shareCard(ss.id));const ex=ss.ex||[];let sets=0,vol=0;
  ex.forEach(x=>{const L=s9SetsOf(ss.perf&&ss.perf[x],x).filter(z=>z.t!=='w'),pdc=typeof lbTy==='function'&&lbTy(x)==='pdc';sets+=L.length;if(!pdc)L.forEach(z=>{vol+=(+z.r||0)*(+z.kg||0)})});
  const head=[ex.length+' exercice'+(ex.length>1?'s':''),sets?sets+' série'+(sets>1?'s':''):'',vol?fmtKg(vol)+' soulevés':'',+ss.dur>0?fmtDur(+ss.dur):''].filter(Boolean).join(' · ');
  const rows=ex.map(x=>{const d=s9Delta(ss,x),q=ss.perf&&ss.perf[x],t=q?perfSets(noMax(q)?q:{sets:s9SetsOf(q,x)},x):'';return '<li><b>'+esc(x)+'</b>'+(t?'<span>'+esc(t)+'</span>':'')+(d?'<em class="'+(d[0]==='+'?'up':d==='pareil'?'eq':'dn')+'">'+esc(d==='pareil'?'pareil que la dernière fois':d+' par rapport à la dernière fois')+'</em>':'')+'</li>'}).join('');
  recs=(recs||[]).filter(r=>{const q=S.recs.find(z=>z.name===r.name);return q&&recMax(q)>=r.v}); /* v9.5 : un record corrigé entre-temps (« c'était un EMOM ») n'est plus annoncé */
  const R=recs.map(r=>'<li><b>'+esc(r.name)+'</b><span>'+esc(fmtN(r.v)+' '+unitL(r.unit)+(r.prev>0?' (avant : '+fmtN(r.prev)+')':''))+'</span>'+(r.unit==='reps'&&r.prev>0&&r.v>=r.prev*1.5?'<button type="button" class="lnk s9fxl" data-s9rf="'+esc(ss.id)+'" data-s9rx="'+esc(r.name)+'">C\'était un EMOM ou une pyramide ?</button>':'')+'</li>').join('');
  openSheet('<h2 class="t">Séance enregistrée</h2><p class="findsub">'+esc(fmtDay(parse(ss.date)).replace(/^./,c=>c.toUpperCase())+(head?' · '+head:''))+'</p>'+(R?'<h5 class="h5">Records</h5><ul class="s9sl rec">'+R+'</ul>':'')+(rows?'<ul class="s9sl">'+rows+'</ul>':'')+instWarn()
    +'<div class="acts a3"><button type="button" class="btn ghost" data-s9se="'+esc(ss.id)+'">Modifier</button><button type="button" class="btn ghost" data-s9sh="'+esc(ss.id)+'">Partager</button><button type="button" class="btn" data-s9sc="1">Fermer</button></div>')}
/* ---- v9.2 : records ----
   Un record ne vient que d'une série (format Séries ou Test de max). Si une séance est modifiée (format changé, valeur baissée),
   la valeur qu'elle avait donnée au record est retirée et le record redevient la meilleure série restante. */
function s9RecBest(x,k,d0){let b=null;const c=(d,v)=>{if(v>0&&(!b||v>b.v||(v===b.v&&d<b.d)))b={d,v}};S.sessions.forEach(s=>{const q=s.perf&&s.perf[x];if(q&&!noMax(q))c(s.date,+q[k]||0)});
  if(k==='r')Object.keys(S.tests).forEach(m=>c(d0.startsWith(m)?d0:m+'-01',+obj(S.tests[m])[x]||0)); /* v9.3 : test max du mois (seul le mois est connu) */return b}
function s9RecFix(old,ss){if(!old||!old.perf)return;Object.keys(old.perf).forEach(x=>{const r=S.recs.find(q=>q.name===x);if(!r||!Array.isArray(r.hist)||!r.hist.length)return;const k={reps:'r',kg:'kg',sec:'sec'}[r.unit],o=old.perf[x];if(!k||!o||noMax(o))return;const vo=+o[k]||0;if(!(vo>0))return;
  const np=ss&&ss.perf&&ss.perf[x],vn=np&&!noMax(np)?+np[k]||0:0;if(ss&&ss.date===old.date&&vn>=vo)return;const i=r.hist.findIndex(h=>h.d===old.date&&+h.v===vo);if(i<0)return;if(ss&&vn===vo){r.hist[i].d=ss.date;r.hist=recH(r);return} /* v9.3 : séance déplacée, le record suit sa date */r.hist.splice(i,1);if(r.beat)r.beat=Math.max(0,r.beat-1);
  const b=s9RecBest(x,k,old.date);if(!r.hist.length){if(b)r.hist.push(b);else S.recs=S.recs.filter(q=>q!==r);return}if(b&&b.v>recMax(r)){r.hist.push(b);r.hist.sort((a,c)=>a.d<c.d?-1:a.d>c.d?1:0)}})}
/* après l'enregistrement : « C'était un EMOM ou une pyramide ? » sur un record très au-dessus du précédent */
function s9RecAsk(sid,x){openSheet('<h2 class="t">'+esc(x)+'</h2><p class="findsub">Choisis ce que c\'était : le record redevient ta meilleure série.</p><div class="acts s9raa"><button type="button" class="btn ghost" data-s9ra="emom">EMOM</button><button type="button" class="btn ghost" data-s9ra="pyr">Pyramide</button><button type="button" class="btn" data-s9ra="">C\'est un vrai max</button></div>');s9RecAsk.c={sid,x}}
function s9RecAs(f){const c=s9RecAsk.c,s=c&&S.sessions.find(q=>q.id===c.sid),p=s&&s.perf&&s.perf[c.x];closeSheet();if(!p||!f)return;const old=clone(s),cw=chWon(),W=(p.sets||[]).filter(z=>z.t!=='w'),tot=W.reduce((a,z)=>a+(+z.r||0),0),kg=Math.max(0,...W.map(z=>+z.kg||0));
  if(f==='emom'){p.fm='emom';p.em={n:0,rpm:0,tot};if(kg)p.em.kg=kg}else{p.fm='pyr';p.py=Object.assign(s9PyFrom(W.map(z=>+z.r||0)),kg?{kg}:{})}s.u=Date.now();s9RecFix(old,s);checkGoals();chSync(0,cw);save();render();
  const r=S.recs.find(q=>q.name===c.x);toast(r?'Record '+deMot(c.x)+' : '+fmtN(recMax(r))+' '+unitL(r.unit):'Séance corrigée')}
document.addEventListener('click',e=>{const b=e.target.closest('[data-s9rf],[data-s9ra]');if(!b)return;if(b.dataset.s9rf){closeSheet();setTimeout(()=>s9RecAsk(b.dataset.s9rf,b.dataset.s9rx),60);return}s9RecAs(b.dataset.s9ra)});
/* ---- v9.2 : minuteur fini (EMOM, pyramide) -> exercice ajouté à la séance avec son format ---- */
function s9FromTimer(lg){if(!lg||!String(lg.ex||'').trim())return false;const x=addExercise(lg.ex);if(!x)return false;if(!form){sel=TK;openForm()}if(!form)return false;
  if(!form.ex.includes(x))form.ex.push(x);const p=form.perf[x]=form.perf[x]||{};if(!Array.isArray(p.sets)||!p.sets.length)p.sets=[{}];
  if(lg.k==='emom'){p.fm='emom';p.em={n:lg.n||'',rpm:lg.rpm||'',tot:lg.tot&&lg.tot!==(lg.n||0)*(lg.rpm||0)?lg.tot:'',iv:lg.iv||60}}else{p.fm='pyr';p.py=s9PyFrom(lg.steps)}
  p.pre=0;form.s9new=1;drawForm();setTimeout(()=>{const c=document.querySelector('#cPerf .pf[data-pfx="'+form.ex.indexOf(x)+'"]');if(c)c.scrollIntoView({block:'center',behavior:'smooth'})},350);toast('Ajouté à ta séance : '+x);return true}
/* ---- v9.2 : clavier ----
   Touche « suivant » : Kg → Rép. → ligne suivante → exercice suivant ; l'effort (RIR / RPE) et l'assistance restent au toucher ;
   dernier champ : « OK » ferme le clavier. Le bouton flottant « Suivant / OK » au-dessus du clavier est retiré : « Enregistrer la séance »
   reste visible au-dessus du clavier et enregistre en un toucher. « + Série » garde le clavier ouvert sur la nouvelle ligne. */
const s9Inps=()=>[...document.querySelectorAll('#cPerf input[data-ps],#cPerf input[data-s9e],#cPerf input[data-s9y]')].filter(i=>i.getAttribute('tabindex')!=='-1'&&i.offsetParent!==null);
document.addEventListener('keydown',e=>{if(e.key!=='Enter'||e.isComposing)return;const t=e.target;if(!t||!t.matches||!t.matches('#cPerf input'))return;e.preventDefault();e.stopImmediatePropagation();
  const A=[...document.querySelectorAll('#cPerf input')].filter(i=>i.offsetParent!==null),n=A.slice(A.indexOf(t)+1).find(i=>i.getAttribute('tabindex')!=='-1'&&(i.dataset.ps!==undefined||i.dataset.s9e!==undefined||i.dataset.s9y!==undefined));
  if(n){try{n.focus({preventScroll:false})}catch(er){n.focus()}try{n.select()}catch(er){}}else t.blur()},true);
const s9Kb={on:false};document.addEventListener('pointerdown',e=>{const a=document.activeElement,b=e.target.closest&&e.target.closest('[data-s9add]');s9Kb.on=!!(a&&a.matches&&a.matches('#cPerf input'))&&!!b;if(s9Kb.on)e.preventDefault()},true); /* le champ garde le clavier jusqu'à la nouvelle ligne */
document.addEventListener('click',e=>{const b=e.target.closest('[data-s9se],[data-s9sh],[data-s9sc]');if(!b)return;const d=b.dataset;closeSheet();if(d.s9se){sel=(S.sessions.find(s=>s.id===d.s9se)||{}).date||sel;openForm(d.s9se)}else if(d.s9sh)shareCard(d.s9sh)});
/* accès pour les tests automatiques (lecture de l'état, ouverture du formulaire) */
window.__t9={get form(){return form},set form(v){form=v},get plEd(){return typeof plEd==="undefined"?null:plEd},get S(){return S},goTo:w=>goTo(w),openForm:e=>openForm(e),save:()=>save(),bkSnap:(k,w)=>bkSnap(k,w),bkParse:t=>bkParse(t),bkApply:(m,i)=>bkApply(m,i),voxParse:t=>voxParse(t),n9Parse:t=>n9Parse(t).map(i=>({name:i.name,need:i.need,n:i.n,g:i.g,k:i.k===null?null:Math.round(i.k),p:i.p===null?null:Math.round(i.p*10)/10,q:n9Qty(i)}))};
