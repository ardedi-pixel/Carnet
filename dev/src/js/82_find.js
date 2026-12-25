/* ===================== v8.4 : recherche globale (loupe en haut de l'écran) =====================
   Exercices, séances, records, mensurations, objectifs, défis, compléments, notes, programmes et dates
   (« 12/03 », « 12 mars », « mars 2026 », « 2026-03-12 »). Résultats groupés, filtres, rien n'est modifié. */
const LOUPE='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/></svg>';
const FDK=[['all','Tout'],['ex','Exercices'],['ses','Séances'],['rec','Records'],['mz','Mesures'],['goal','Objectifs et défis'],['sp','Compléments'],['note','Notes'],['prog','Programmes']];
let fdQ='',fdF='all';
const MOIS=['janvier january','fevrier february','mars march','avril april','mai may','juin june','juillet july','aout august','septembre september','octobre october','novembre november','decembre december'];
const fdMois=w=>w.length<3?-1:MOIS.findIndex(x=>x.split(' ').some(y=>y.startsWith(w))); /* v9.3 : mot entier (« 14 juillet » ouvrait le 14 juin), en français ou en anglais */
/* v9.3 : date tapée sans année = la dernière fois où il y a une séance à cette date (en janvier, « décembre » est celui d'il y a un mois), sinon la plus récente ;
   un jour peut être à venir, dans le mois qui suit. Un jour qui n'existe pas (31/02) n'est pas une date */
function fdAn(a,k){const j=k.length>2,lim=j?key(add(T,31)):TK.slice(0,7),y=T.getFullYear()+1,C=(a?[a]:Array.from({length:12},(_,i)=>y-i)).map(z=>z+'-'+k).filter(d=>(!j||key(parse(d))===d)&&(a||d<=lim));
  return C.find(d=>S.sessions.some(s=>s.date.startsWith(d)))||C[0]}
/* date dans la recherche : jour précis ou mois entier */
function fdDate(q){const n=norm(q).trim();let m,a,k;
  if(m=n.match(/^(\d{4})-(\d{1,2})-(\d{1,2})$/)){a=m[1];k=pad(+m[2])+'-'+pad(+m[3])}
  else if(m=n.match(/^(\d{1,2})[\/.](\d{1,2})(?:[\/.](\d{4}|\d{2}))?$/)){a=m[3]&&m[3].length===2?'20'+m[3]:m[3];k=pad(+m[2])+'-'+pad(+m[1])}
  else if(m=n.match(/^(?:(\d{1,2}) )?([a-z]+)(?: (\d{4}))?$/)){const i=fdMois(m[2]);if(i<0)return null;a=m[3];k=pad(i+1)+(m[1]?'-'+pad(+m[1]):'')}
  else return null;
  const d=fdAn(a,k);return d?k.length>2?{d}:{m:d}:null}
const fdJour=k=>{const d=parse(k);return (fmtDay(d)+(d.getFullYear()===T.getFullYear()?'':' '+d.getFullYear())).replace(/^./,c=>c.toUpperCase())}; /* l'année, dès que ce n'est pas celle-ci */
/* cache du texte normalisé des séances (remis à zéro quand les données changent) */
function fdHay(){const k=S.upd+'|'+S.sessions.length+'|'+S.lang;if(!fdHay.c||fdHay.c.k!==k)fdHay.c={k,m:new WeakMap()};return fdHay.c.m}
function fdSesHay(s,H){let v=H.get(s);if(v===undefined){v=mots([...(s.ex||[]),plN[s.place]||'',...(s.types||[]).map(t=>tyN[t]||'')].flatMap(exNoms).concat(s.note||'').join(' \u0001 '));H.set(s,v)}return v}
/* v9.3 : en anglais, tout se trouve aussi sous le nom affiché (« pull-ups », « push-ups » ne donnaient rien) */
function fdRun(q){const n=mots(q),R={ex:[],ses:[],rec:[],mz:[],goal:[],sp:[],note:[],prog:[]};if(n.length<2)return R;const has=s=>mots(s||'').includes(n),vu=s=>exNoms(s||'').some(has),dt=fdDate(q);
  allEx().filter(x=>exHit(x,q)).forEach(x=>{const k=S.sessions.filter(s=>s.ex.includes(x)).length;R.ex.push({t:x,s:k?k+' séance'+(k>1?'s':''):'',a:'guide',v:x})});
  /* v8.7 (performance) : texte de chaque séance mis en forme une seule fois (tant qu'elle ne change pas), résultats mis en forme seulement pour ceux affichés */
  const H=fdHay();let nS=0;S.sessions.slice().sort((a,b)=>a.date<b.date?1:-1).forEach(s=>{const hit=dt?(dt.d?s.date===dt.d:s.date.startsWith(dt.m)):fdSesHay(s,H).includes(n);
    if(hit){R.ses.push(nS++<60?{t:fdJour(s.date),s:s.ex.slice(0,4).join(', ')+(s.ex.length>4?'…':''),a:'day',v:s.date}:{t:'',s:'',a:'day',v:s.date})}});
  if(dt&&dt.d&&!R.ses.length)R.ses.push({t:fdJour(dt.d),s:'Ouvrir ce jour dans le calendrier',a:'day',v:dt.d});
  S.recs.filter(r=>exHit(r.name,q)).forEach(r=>R.rec.push({t:r.name,s:fmtN(recMax(r))+' '+unitL(r.unit),a:'rec',v:r.id}));
  [['Poids',S.bw,'kg'],['Tour de taille',obj(S.meas).taille,'cm'],['Tour de bras gauche',obj(S.meas).brasG,'cm'],['Tour de bras droit',obj(S.meas).brasD,'cm']].forEach(z=>{const L=arr(z[1]);if(!L.length)return;
    if(vu(z[0])){const l=L.slice().sort((a,b)=>a.d<b.d?1:-1)[0];R.mz.push({t:z[0],s:fmtN(l.v)+' '+z[2]+' · '+dLong(l.d),a:'mz',v:''})}
    else if(dt)L.filter(m=>dt.d?m.d===dt.d:m.d.startsWith(dt.m)).forEach(m=>R.mz.push({t:z[0],s:fmtN(m.v)+' '+z[2]+' · '+dLong(m.d),a:'mz',v:''}))});
  S.goals.filter(g=>exHit(g.ex,q)).forEach(g=>R.goal.push({t:g.ex+' : '+fmtN(g.target)+' '+unitL(g.unit),s:'Objectif',a:'rec',v:''}));
  (typeof CH==='function'?CH():[]).filter(c=>has(c.n)||has(c.d)||c.x&&exHit(c.x,q)).forEach(c=>R.goal.push({t:c.n,s:'Défi'+(c.st==='done'?' réussi':c.st==='pause'?' en pause':''),a:'rec',v:''}));
  const sp=typeof SP==='function'&&S.suppOn!==false?SP():null;if(sp&&Array.isArray(sp.list))sp.list.filter(x=>has(x.n)).forEach(x=>R.sp.push({t:x.n,s:'Complément',a:'sp',v:x.id}));
  arr(S.carnet).filter(c=>has(c.t)||has(c.b)).forEach(c=>R.note.push({t:c.t||String(c.b||'').slice(0,40),s:String(c.b||'').replace(/\s+/g,' ').slice(0,70),a:'note',v:c.id}));
  Object.keys(obj(S.notes)).filter(x=>S.notes[x]&&(exHit(x,q)||has(S.notes[x]))).forEach(x=>R.note.push({t:x,s:String(S.notes[x]).replace(/\s+/g,' ').slice(0,70),a:'guide',v:x}));
  if(typeof PLN==='function')PLN().progs.filter(p=>!p.arch&&(has(p.n)||(p.ts||[]).some(t=>vu(t.n)||(t.ex||[]).some(e=>exHit(e.x,q))))).forEach(p=>R.prog.push({t:p.n,s:[p.act?trS('Actif'):'',(p.ts||[]).map(t=>t.n).join(', ')].filter(Boolean).join(' · '),a:'prog',v:p.id}));
  return R}
function fdOpen(){fdQ='';fdF='all';openSheet('<h3>Rechercher</h3><div class="xsearch"><input id="fdQ" type="search" placeholder="Exercice, séance, note, date…" autocomplete="off" enterkeyhint="search" aria-label="Rechercher"></div><div class="pl7pls fd8f" id="fdF"></div><div id="fdR"></div>');fdDraw();setTimeout(()=>{const i=$('fdQ');if(i)try{i.focus()}catch(e){}},80)}
function fdDraw(){const R=fdRun(fdQ),cnt=k=>k==='all'?Object.values(R).reduce((a,L)=>a+L.length,0):R[k].length;
  const F=$('fdF');if(F)F.innerHTML=fdQ.trim().length>=2?FDK.filter(z=>z[0]==='all'||R[z[0]].length).map(z=>'<button type="button" class="chip sm'+(fdF===z[0]?' on':'')+'" data-fdf="'+z[0]+'" aria-pressed="'+(fdF===z[0])+'">'+esc(z[1])+' <small>'+cnt(z[0])+'</small></button>').join(''):'';
  const box=$('fdR');if(!box)return;if(fdQ.trim().length<2){box.innerHTML='<p class="note">Tape au moins deux lettres, ou une date (12/03, 12 mars, mars 2026).</p>';return}
  const keys=fdF==='all'?FDK.slice(1).map(z=>z[0]):[fdF],tot=keys.reduce((a,k)=>a+R[k].length,0);
  box.innerHTML=tot?keys.filter(k=>R[k].length).map(k=>'<h5 class="h5">'+esc((FDK.find(z=>z[0]===k)||[0,''])[1])+' <small>'+R[k].length+'</small></h5><div class="fd8l">'+R[k].slice(0,fdF==='all'?6:60).map(o=>'<button type="button" class="fd8r" data-fda="'+o.a+'" data-fdv="'+esc(o.v)+'"><b class="'+(o.a==='note'||o.a==='prog'?'notr':'')+'">'+esc(o.t)+'</b>'+(o.s?'<small>'+esc(o.s)+'</small>':'')+'</button>').join('')+(fdF==='all'&&R[k].length>6?'<button type="button" class="btn ghost sm" data-fdf="'+k+'">'+esc('Voir les '+R[k].length)+'</button>':fdF!=='all'&&R[k].length>60?'<p class="note">'+esc('60 premiers sur '+R[k].length+' : précise ta recherche.')+'</p>':'')+'</div>').join(''):'<p class="note">'+esc('Rien trouvé pour « '+fdQ.trim()+' ».')+'</p>'}
document.addEventListener('input',e=>{if(e.target.id!=='fdQ')return;fdQ=e.target.value;clearTimeout(fdDraw._t);fdDraw._t=setTimeout(fdDraw,120)});
document.addEventListener('click',e=>{const b=e.target.closest('[data-fdopen]');if(!b)return;e.stopPropagation();e.preventDefault();fdOpen()},true); /* avant la scène de l'accueil (toucher le perso) */
document.addEventListener('click',e=>{const b=e.target.closest('[data-fdf],[data-fda]');if(!b)return;const d=b.dataset;if(d.fdf){fdF=d.fdf;fdDraw();return}
  const v=d.fdv||'';closeSheet();
  if(d.fda==='guide'){showGuide(v);return}
  if(d.fda==='day'){sel=v;view=new Date(parse(v).getFullYear(),parse(v).getMonth(),1);location.hash='#calendrier';setTimeout(()=>{try{render()}catch(er){}const el=$('detail');if(el)el.scrollIntoView({block:'start',behavior:'smooth'})},250);return}
  if(d.fda==='rec'){location.hash='#records';return}if(d.fda==='mz'){location.hash='#mesures';return}
  if(d.fda==='sp'){location.hash='#complements';setTimeout(()=>{try{if(typeof spEdit==='function')spEdit(v)}catch(er){}},300);return}
  if(d.fda==='note'){location.hash='#carnet';setTimeout(()=>{try{if(typeof noteOpen==='function')noteOpen(v)}catch(er){}},300);return}
  if(d.fda==='prog'){location.hash='#programmes';return}});
