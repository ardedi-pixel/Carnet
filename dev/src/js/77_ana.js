/* ===================== v7.9 : analyses (volume par groupe musculaire, plateaux, surcharge progressive) =====================
   Tout est calculé à partir de ce qui a été noté ; l'appli observe et propose, elle ne diagnostique rien et ne change
   jamais un programme ou une charge sans validation.
   - Volume musculaire : séries par groupe, pondérées : muscle principal = 1 série, secondaire = réglage S.anw (0, ½ ou 1 ;
     ½ par défaut), d'après la carte des muscles de chaque exercice (MG / base d'exercices). « Jambes » est détaillé en
     quadriceps, ischio-jambiers, fessiers et mollets selon le type d'exercice. Un exercice noté sans séries compte pour 1.
   - Plateau : au moins 6 séances sur au moins 5 semaines ; pas de nouveau meilleur depuis 4 semaines ou plus, ou 3 baisses
     de suite. Jamais après seulement deux mauvaises séances.
   - Surcharge progressive : l'objectif prévu (séries × haut de la fourchette de répétitions à la charge prévue) atteint
     aux deux dernières séances → propositions (charge, répétition, série, garder) ; appliquer = validation explicite. */
if(!EXTRA.includes('anw'))EXTRA.push('anw');if(!EXTRA.includes('anp'))EXTRA.push('anp'); /* anp : ancienne période propre à ce panneau, plus lue depuis la 9.3 (une seule période pour la page) */
const ANG=['Pectoraux','Dos','Épaules','Biceps','Triceps','Avant-bras','Abdos','Lombaires','Fessiers','Quadriceps','Ischio-jambiers','Mollets'];
const anWsec=()=>[0,.5,1].includes(+S.anw)?+S.anw:.5;
/* carte des muscles d'un exercice, « Jambes » détaillé selon le mouvement */
function anMap(x){const m=Object.assign({},mgOf(x)||{}),n=norm(x);if(m.Jambes!==undefined){const j=m.Jambes;delete m.Jambes;
    if(/mollet|calf/.test(n))m.Mollets=Math.max(m.Mollets||0,j);
    else if(/leg curl|ischio|soulev|deadlift|romanian|good morning|nordic/.test(n)){m['Ischio-jambiers']=Math.max(m['Ischio-jambiers']||0,j);m.Fessiers=Math.max(m.Fessiers||0,j*.7)}
    else if(/hip thrust|pont|bridge/.test(n)){m.Fessiers=Math.max(m.Fessiers||0,j);m['Ischio-jambiers']=Math.max(m['Ischio-jambiers']||0,j*.5)}
    else if(/extension/.test(n))m.Quadriceps=Math.max(m.Quadriceps||0,j);
    else{m.Quadriceps=Math.max(m.Quadriceps||0,j);m.Fessiers=Math.max(m.Fessiers||0,j*.6);m['Ischio-jambiers']=Math.max(m['Ischio-jambiers']||0,j*.3);if(/saut|jump|sprint|course|corde/.test(n))m.Mollets=Math.max(m.Mollets||0,j*.5)}}
  return m}
/* v8.5 : au moins un exercice de la période noté sans nombre de séries (compté pour 1) */
function anEst(days,L){const f=key(add(T,-days+1));return (L||S.sessions).some(s=>s.date>=f&&s.date<=TK&&s.ex.some(x=>{const p=s.perf&&s.perf[x];return !p||!((typeof plSets==='function'?plSets(p).length:0)||+p.s)}))}
function anSets(s,x){const p=s.perf&&s.perf[x];if(!p)return 1;const L=typeof plSets==='function'?plSets(p):[];return L.length||(+p.s||1)}
/* séries pondérées et jours de travail par groupe, sur une période (jours) ; L : séances (toutes par défaut) */
function anVol(days,end,L){const e=end||TK,f=key(add(parse(e),-days+1)),w=anWsec(),V={},D={};ANG.forEach(g=>{V[g]=0;D[g]=new Set()});
  (L||S.sessions).filter(s=>s.date>=f&&s.date<=e).forEach(s=>s.ex.forEach(x=>{const m=anMap(x),n=anSets(s,x);for(const g in m){if(!(g in V))continue;const c=m[g]>=.9?1:w*Math.min(1,m[g]/.5);if(c<=0)continue;V[g]+=n*c;D[g].add(s.date)}}));
  const out={};ANG.forEach(g=>{out[g]={v:Math.round(V[g]*10)/10,d:D[g].size}});return out}
/* silhouette simple, face et dos : plus c'est foncé, plus le groupe a été travaillé (relatif au groupe le plus travaillé) */
function anBody(R){const mx=Math.max(1,...ANG.map(g=>R[g].v)),op=g=>R[g]?(.12+.88*Math.min(1,R[g].v/mx)).toFixed(2):'.12';
  const P=(g,d)=>'<path d="'+d+'" fill="var(--gc)" fill-opacity="'+op(g)+'" stroke="var(--ink)" stroke-opacity=".25" stroke-width=".6"><title>'+esc(g)+'</title></path>';
  const base='<circle cx="30" cy="8" r="6" fill="var(--card2)" stroke="var(--ink)" stroke-opacity=".25" stroke-width=".6"/>';
  const front=base+P('Épaules','M15 18q4-4 8-3l-1 7q-5 1-8 3zM45 18q-4-4-8-3l1 7q5 1 8 3z')+P('Pectoraux','M22 16h16l1 9q-9 3-18 0z')+P('Biceps','M13 26l7-2 1 10-6 2zM47 26l-7-2-1 10 6 2z')+P('Avant-bras','M14 37l6-1 1 11-5 1zM46 37l-6-1-1 11 5 1z')
    +P('Abdos','M23 27q7 2 14 0l-1 17h-12z')+P('Quadriceps','M23 46h6l-1 22h-6zM31 46h6l1 22h-6z')+P('Mollets','M22 71h5l-1 16h-4zM33 71h5l1 16h-4z');
  const back=base+P('Épaules','M15 18q4-4 8-3l-1 7q-5 1-8 3zM45 18q-4-4-8-3l1 7q5 1 8 3z')+P('Dos','M22 16h16l2 14q-10 4-20 0z')+P('Triceps','M13 26l7-2 1 10-6 2zM47 26l-7-2-1 10 6 2z')+P('Avant-bras','M14 37l6-1 1 11-5 1zM46 37l-6-1-1 11 5 1z')
    +P('Lombaires','M23 32q7 2 14 0l-1 10h-12z')+P('Fessiers','M23 43h14l1 9q-8 3-16 0z')+P('Ischio-jambiers','M23 54h6l-1 15h-6zM31 54h6l1 15h-6z')+P('Mollets','M22 71h5l-1 16h-4zM33 71h5l1 16h-4z');
  return '<div class="an7body"><figure><svg viewBox="0 0 60 92" role="img" aria-label="Face">'+front+'</svg><figcaption>Face</figcaption></figure><figure><svg viewBox="0 0 60 92" role="img" aria-label="Dos">'+back+'</svg><figcaption>Dos</figcaption></figure></div>'}
/* v9.3 : silhouettes à gauche, séries PAR SEMAINE à droite (comparables d'une période à l'autre), même période que le reste de la page ; les flèches disent ce qui a bougé d'au moins 20 % */
function anPanel(P,L){const box=$('an7');if(!box)return;P=P||prPer();L=L||prL();const f0=L.reduce((a,s)=>s.date<a?s.date:a,TK),from=P.n&&P.from>f0?P.from:f0,days=bilDays(from,TK),w=Math.max(1,days/7),R=anVol(days,TK,L),G=ANG.filter(g=>R[g].v>0).sort((a,b)=>R[b].v-R[a].v),h='<h2 class="t">Muscles travaillés</h2>';
  if(!G.length){box.innerHTML=h+'<p class="st9n">Note des séances avec leurs exercices : la répartition de ton travail par groupe musculaire apparaîtra ici.</p>';return}
  let A=null,aw=1;if(P.n&&f0<P.from){const a=f0>P.pfrom?f0:P.pfrom,e=key(add(parse(P.from),-1)),n=bilDays(a,e);if(n>=14){A=anVol(n,e,L);aw=n/7}}
  const mx=R[G[0]].v,per=v=>fmtN(v>=9.95?Math.round(v):Math.round(v*10)/10),dir=g=>{if(!A)return 0;const a=R[g].v/w,b=A[g].v/aw;return Math.abs(a-b)<1||Math.abs(a-b)<.2*Math.max(a,b)?0:a>b?1:-1},low=ANG.filter(g=>!R[g].v),any=G.some(dir),O=typeof obsList==='function'?obsList(days,L):null;
  box.innerHTML=h+'<p class="st9n">Séries par semaine'+(any?'<span> · </span><span>↑ ↓ : plus ou moins que la période d\'avant</span>':'')+'</p><div class="mu9">'+anBody(R)
    +'<ul class="mu9l">'+G.map(g=>{const d=dir(g);return '<li><span>'+esc(g)+'</span><b>'+(d?'<em>'+(d>0?'↑':'↓')+'</em> ':'')+per(R[g].v/w)+'</b><i><i style="width:'+(R[g].v/mx*100).toFixed(1)+'%"></i></i></li>'}).join('')+'</ul></div>'
    +(low.length?'<p class="st9n">'+esc('Pas travaillé sur la période : '+low.map(g=>trS(g)).join(', ')+'.')+'</p>':'')
    +(typeof obsHtml==='function'?'<details class="sk8x"><summary><span>Équilibre</span><small>'+(O===null?'pas assez de données':O.length?O.length+' observation'+(O.length>1?'s':''):'rien de marquant')+'</small></summary>'+obsHtml(O)+'</details>':'')
    +'<details class="sk8x an7wd"><summary><span>Réglage du calcul</span><small>'+esc(({0:'Ne pas compter',0.5:'½ série',1:'1 série'})[anWsec()]||'')+'</small></summary><p class="st9n">Un muscle principal compte pour une série. Un muscle secondaire compte pour :</p><div class="mz8m" role="group" aria-label="Muscles secondaires">'+[[0,'Ne pas compter'],[.5,'½ série'],[1,'1 série']].map(z=>'<button type="button" data-anw="'+z[0]+'" aria-pressed="'+(anWsec()===z[0])+'">'+z[1]+'</button>').join('')+'</div>'+(anEst(days,L)?'<p class="st9n">Exercice noté sans nombre de séries : compté pour 1 série.</p>':'')+'</details>'}
document.addEventListener('click',e=>{const b=e.target.closest('[data-anw]');if(!b)return;S.anw=+b.dataset.anw;save();anPanel();const d=document.querySelector('.an7wd');if(d)d.open=true});
/* ---- plateaux : observations prudentes ---- */
function anPlateau(x){const R=typeof pfRows==='function'?pfRows(x):[];if(R.length<6)return null;const span=(parse(R[R.length-1].d)-parse(R[0].d))/864e5;if(span<35)return null;
  const m=pfMain(x,R),v=r=>m==='kg'?(r.rm||r.kg):+r[m]||0;let best=0,bestD=R[0].d;R.forEach(r=>{if(v(r)>best){best=v(r);bestD=r.d}});
  const since=Math.floor((parse(TK)-parse(bestD))/864e5),last=R.slice(-4),drops=last.length===4&&v(last[1])<v(last[0])&&v(last[2])<v(last[1])&&v(last[3])<v(last[2]);
  const recent=R.filter(r=>r.d>bestD).length;if(drops)return {k:'down',d:bestD,n:recent};if(since>=28&&recent>=3)return {k:'flat',d:bestD,n:recent,w:Math.floor(since/7)};return null}
function anPlateauHtml(x){const p=anPlateau(x);if(!p)return '';
  return '<div class="an7obs"><b><span>'+(p.k==='down'?'Baisse sur les dernières séances':'Stable depuis '+p.w+' semaines')+'</span>'+glQ('plateau')+'</b><small>'+esc('Meilleure série le '+dLong(p.d)+', '+p.n+' séance'+(p.n>1?'s':'')+' depuis.')+'</small>'
    +'<p>Pistes de réflexion, à toi de juger : récupération (sommeil, fatigue), volume de la semaine, progression des charges, régularité des séances, ou une variante de l\'exercice.</p></div>'}
/* ---- surcharge progressive : objectif prévu atteint deux fois de suite ---- */
function anOver(){const P=PLN(),out=[];P.progs.filter(p=>p.act).forEach(p=>(p.ts||[]).forEach(t=>(t.ex||[]).forEach((e,j)=>{if(!e.s||isTimed(e.x))return;const top=parseInt(String(e.r||'').split('-').pop())||0;if(!top)return;
    const done=P.it.filter(i=>i.pid===p.id&&i.tid===t.id&&i.sid).map(i=>S.sessions.find(s=>s.id===i.sid)).filter(Boolean).sort((a,b)=>a.date<b.date?1:-1).slice(0,2);if(done.length<2)return;
    const hit=done.every(s=>{const q=s.perf&&s.perf[e.x],L=noMax(q)?[]:typeof plSets==='function'?plSets(q):[];return L.length>=e.s&&L.slice(0,e.s).every(z=>(+z.r||0)>=top&&(+z.kg||0)>=(+e.kg||0))});
    if(hit&&!(p.ov||[]).includes(t.id+'|'+j+'|'+(e.kg||0)+'|'+e.r))out.push({p,t,e,j})})));return out}
function anOverHtml(x){const L=anOver().filter(o=>!x||o.e.x===x);if(!L.length)return '';return L.map(o=>{const k=o.p.id+'~'+o.t.id+'~'+o.j,e=o.e;
  return '<div class="an7obs ov"><b><span>'+esc('Objectif atteint deux fois : '+o.e.x)+'</span>'+glQ('surch')+'</b><small>'+esc(o.t.n+' · '+plRx(e))+'</small><p>Si tu te sens prêt, tu pourrais essayer :</p><div class="an7ovb">'
    +(e.kg?'<button type="button" class="btn sm" data-anov="'+k+'~kg">'+esc('+2,5 kg')+'</button>':'')+'<button type="button" class="btn ghost sm" data-anov="'+k+'~r">+1 répétition</button><button type="button" class="btn ghost sm" data-anov="'+k+'~s">+1 série</button><button type="button" class="btn ghost sm" data-anov="'+k+'~keep">Garder</button></div></div>'}).join('')}
document.addEventListener('click',e=>{const b=e.target.closest('[data-anov]');if(!b)return;const [pid,tid,j,a]=b.dataset.anov.split('~'),p=plProg(pid),t=p&&(p.ts||[]).find(x=>x.id===tid),ex=t&&t.ex[+j];if(!ex)return;
  const bk=JSON.stringify(ex);if(a==='kg')ex.kg=Math.round(((+ex.kg||0)+2.5)*10)/10;else if(a==='r'){const r=String(ex.r||'');ex.r=r.includes('-')?r.split('-').map(v=>String((parseInt(v)||0)+1)).join('-'):String((parseInt(r)||0)+1)}else if(a==='s')ex.s=(+ex.s||0)+1;
  p.ov=(p.ov||[]).concat(tid+'|'+j+'|'+(ex.kg||0)+'|'+ex.r);if(a!=='keep')plRegen(p);save();if(typeof plRefresh==='function')plRefresh();fxDraw(); /* v9.3 : la proposition disparaît de la fiche */
  snack(a==='keep'?'Charge gardée':'Programme mis à jour','Annuler',()=>{Object.assign(ex,JSON.parse(bk));p.ov=(p.ov||[]).slice(0,-1);plRegen(p);save();if(typeof plRefresh==='function')plRefresh();fxDraw()})});
