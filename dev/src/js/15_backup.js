/* ===================== v7.6 : sauvegarde fiable (automatique, historique, fichier, aperçu, fusion) =====================
   Trois couches, sans serveur (choix du propriétaire : pas de cloud pour l'instant) :
   1. localStorage 'carnet-seances' à chaque modification (comme avant) ; un échec d'écriture (espace plein…) est signalé.
   2. Sauvegardes automatiques dans IndexedDB 'carnet-bk' (magasin 'snap') : au plus une toutes les 3 h après une
      modification, et toujours avant une opération risquée (import, remplacement, restauration, noms d'exercices réunis au démarrage). On garde tout sur 2 jours,
      puis une par jour sur 30 jours, puis une par semaine (60 au plus). Compressées (gzip) quand le téléphone le permet.
   3. Fichier .json exporté par la personne (Fichiers, iCloud Drive, Google Drive…). Import = aperçu, puis
      « Fusionner » (rien n'est supprimé ; si un élément existe des deux côtés avec des contenus différents, on garde le plus
      récent quand on le sait, sinon celui du téléphone) ou « Remplacer » (sauvegarde automatique juste avant, annulable).
   La langue choisie sur le téléphone est toujours conservée. bkMerge() servira aussi à une future synchronisation.
   Fonctions visibles des tests : bkList(), bkGet(), bkMerge(), bkDiff(), bkCount() ; __t9.bkSnap(), __t9.bkParse(), __t9.bkApply(). */
Object.assign(ICO,{dl:'<path d="M12 4v11"/><path d="M7 10l5 5 5-5"/><path d="M5 20h14"/>',ul:'<path d="M12 16V5"/><path d="M7 10l5-5 5 5"/><path d="M5 20h14"/>'});
const BK_DB='carnet-bk',BK_GAP=3*3600e3;let bkDbP=null,bkPend=null,bkErr='';
function bkDb(){if(window.CARNET_WIPED||fini())return Promise.reject(new Error('wiped'));if(bkDbP)return bkDbP;bkDbP=new Promise((res,rej)=>{try{const r=indexedDB.open(BK_DB,1);r.onupgradeneeded=()=>{const db=r.result;if(!db.objectStoreNames.contains('snap'))db.createObjectStore('snap',{keyPath:'id'})};r.onsuccess=()=>{const db=r.result;db.onclose=()=>{bkDbP=null};db.onversionchange=()=>{db.close();bkDbP=null};res(db)};r.onerror=()=>rej(r.error)}catch(e){rej(e)}});bkDbP.catch(()=>{bkDbP=null});return bkDbP}
/* v9.3 : l'iPhone coupe parfois la connexion quand l'appli passe en arrière-plan ; sans la rouvrir, plus aucune sauvegarde automatique jusqu'au prochain démarrage */
function bkTx(mode,fn,re){return bkDb().then(db=>new Promise((res,rej)=>{const tx=db.transaction('snap',mode),st=tx.objectStore('snap');let rq;try{rq=fn(st)}catch(e){rej(e);return}tx.oncomplete=()=>res(rq&&'result' in rq?rq.result:undefined);tx.onerror=()=>rej(tx.error);tx.onabort=()=>rej(tx.error)})).catch(e=>{if(re||window.CARNET_WIPED)throw e;bkDbP=null;return bkTx(mode,fn,1)})}
const bkLs=(k,v)=>{try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,String(v))}catch(e){return null}};
/* v9.3 : date gardée sur le téléphone, 0 si elle est à venir. Horloge avancée (certains jeux s'y prêtent) puis remise à l'heure : plus aucune sauvegarde automatique jusqu'à cette date, sans rien dire */
const passe=t=>t<=Date.now()+6e4,bkT=k=>{const t=+bkLs(k)||0;return passe(t)?t:0};
/* ---- compter ce que contient une sauvegarde (aperçu, historique) ---- */
function bkCount(d){d=d||{};const ss=Array.isArray(d.sessions)?d.sessions:[],ds=ss.map(s=>s.date).filter(Boolean).sort(),meas=d.meas&&typeof d.meas==='object'?Object.values(d.meas).reduce((a,L)=>a+(Array.isArray(L)?L.length:0),0):0,
    nd=d.nut&&d.nut.days?Object.values(d.nut.days).filter(x=>x&&Object.values(x).some(L=>Array.isArray(L)&&L.length)).length:0;
  return {s:ss.length,d0:ds[0]||'',d1:ds[ds.length-1]||'',r:(d.recs||[]).length,m:(d.bw||[]).length+meas,n:(d.carnet||[]).length,c:d.supp&&Array.isArray(d.supp.list)?d.supp.list.length:0,j:nd,g:(d.goals||[]).length}}
/* rien de noté : ni séance, ni mesure, ni programme… (les réglages et les trois pyramides fournies, px0 à px2, ne comptent pas) */
function bkVide(d){return !Object.values(bkCount(d)).some(Boolean)&&!((d.plan||{}).progs||[]).length&&!arr(d.presets).some(p=>p&&!/^px\d$/.test(p.id))&&![d.nut,d].some(o=>o&&['my','meals','pins','rest','chal','chals','links','fav','notes','skills','tests','lib','recov','tpls','tmH'].some(k=>Object.keys(o[k]||{}).length))}
/* ---- sauvegardes automatiques (IndexedDB) ---- */
function bkZip(s){try{if(window.CompressionStream){const cs=new Blob([s]).stream().pipeThrough(new CompressionStream('gzip'));return new Response(cs).arrayBuffer().then(b=>new Uint8Array(b)).catch(()=>null)}}catch(e){}return Promise.resolve(null)}
function bkUnzip(u){const ds=new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'));return new Response(ds).text()}
const bkCopie=()=>JSON.parse(JSON.stringify(packData()));
async function bkSnap(k='auto',why='',av=null){try{if(k==='auto'&&Date.now()-bkT('carnet-bkt')<BK_GAP)return null;const data=av||bkCopie(); /* av : copie prise plus tôt */if(k==='auto'&&!data.sessions.length&&!(data.recs||[]).length&&!(data.bw||[]).length)return null;
    const s=JSON.stringify(data),z=await bkZip(s),t=Date.now(),o={id:'b'+t,t,k,why,n:bkCount(data),sz:s.length,v:APP_V,z:!!z,d:z||s};
    await bkTx('readwrite',st=>st.put(o));if(k==='auto')bkLs('carnet-bkt',t);await bkPrune();bkRender();return o.id}catch(e){return null}}
function bkList(){return bkTx('readonly',st=>st.getAll()).then(L=>(L||[]).map(o=>({id:o.id,t:o.t,k:o.k,why:o.why,n:o.n,sz:o.sz,v:o.v})).sort((a,b)=>b.t-a.t)).catch(()=>[])}
function bkGet(id){return bkTx('readonly',st=>st.get(id)).then(async o=>{if(!o)return null;const s=o.z?await bkUnzip(o.d):o.d;return JSON.parse(s)}).catch(()=>null)}
function bkDel(id){return bkTx('readwrite',st=>st.delete(id)).catch(()=>{})}
async function bkPrune(){const L=await bkList(),now=Date.now(),keep=new Set(),seen=new Set();
  L.filter(o=>o.k!=='auto').slice(0,20).forEach(o=>{if(now-o.t<60*864e5)keep.add(o.id)});
  L.filter(o=>o.k==='auto').forEach(o=>{const age=now-o.t;let slot;if(age<2*864e5)slot='h'+o.id;else if(age<30*864e5)slot='d'+Math.floor(o.t/864e5);else slot='w'+Math.floor(o.t/(7*864e5));if(!seen.has(slot)){seen.add(slot);keep.add(o.id)}});
  const ids=L.filter(o=>keep.has(o.id)).slice(0,60).map(o=>o.id);for(const o of L)if(!ids.includes(o.id))await bkDel(o.id)}
/* après chaque enregistrement : une sauvegarde automatique si la dernière date de plus de 3 h (5 s de calme avant) */
function bkAfterSave(){if(!window.indexedDB||Date.now()-bkT('carnet-bkt')<BK_GAP)return;clearTimeout(bkPend);bkPend=setTimeout(()=>bkSnap('auto'),5000)}
function bkSaveOk(){bkAfterSave();if(bkErr){bkErr='';const w=$('bkWarn');if(w&&!w.classList.contains('soft'))w.remove();bkRender()}}
/* enregistrement impossible (espace plein, navigation privée…) : alerte discrète, une fois par session */
function bkSaveFail(e){if(bkErr)return;bkErr=String(e&&e.name||'err');bkRender();let b=$('bkWarn');if(b)return;b=document.createElement('div');b.id='bkWarn';b.className='bk7warn';b.setAttribute('role','alert');
  b.innerHTML='<span>Impossible d\'enregistrer sur ce téléphone (espace plein ?). Exporte une sauvegarde pour ne rien perdre.</span><button type="button" class="btn sm" data-bk="exp">Exporter</button><button type="button" class="ib" data-bk="wx" aria-label="Fermer">✕</button>';document.body.prepend(b)}
/* ---- fichier de sauvegarde ---- */
function bkFile(){return new Blob([JSON.stringify({app:'carnet-de-seances',format:1,exported:new Date().toISOString(),appV:APP_V,data:bkCopie()})],{type:'application/json'})}
function bkExport(){bkSorti(shareFile(bkFile(),'carnet-sauvegarde-'+TK+'.json'))}
/* v9.3 : date notée seulement si le fichier est parti ; un partage annulé comptait comme une sauvegarde, et le rappel se taisait pendant un mois */
function bkSorti(p){p.then(ok=>{if(ok)bkLs('carnet-bkx',Date.now());bkRender()})}
/* lire un fichier, un code de transfert (CARNET6…) ou un ancien code JSON ; renvoie {data, src} ou null */
async function bkParse(txt){txt=String(txt||'').trim();if(!txt)return null;let v=null,meta={};
  try{if(txt.startsWith('CARNET6'))v=await unpackCode(txt);else{const j=JSON.parse(txt);if(ckIsEnc(j))return {enc:j}; /* v8.8 : sauvegarde chiffrée, mot de passe demandé (89_crypt.mjs) */if(j&&j.app==='carnet-de-seances'&&j.data){v=j.data;meta={at:j.exported,v:j.appV}}else v=j}}catch(e){return null}
  if(!v||typeof v!=='object'||!Array.isArray(v.sessions))return null;vdClean(v);return {data:v,meta}}
/* même nettoyage qu'au démarrage (anciennes versions mises à jour), sans toucher aux données de ce téléphone */
function bkNorm(v){return bkWith(v,()=>{})}
/* v8.7 : travailler sur une sauvegarde (nettoyée comme au démarrage) sans toucher aux données de ce téléphone */
function bkWith(v,fn){const keep=S;let out=null;try{load(v,1);fn();out=bkCopie()}catch(e){out=null}finally{S=keep}return out}
/* ---- fusion : rien n'est supprimé ; différence = le plus récent si connu (champ u ou t), sinon ce téléphone ---- */
const bkJ=x=>JSON.stringify(x),bkTs=o=>+(o&&(o.up||o.u||o.t))||0; /* up : fiche de complément (u y est l'unité) */
function bkById(A,B,R,lab){const out=(A||[]).map(x=>x),idx={};out.forEach((x,i)=>{if(x&&x.id!==undefined)idx[x.id]=i});
  (B||[]).forEach(y=>{if(!y||y.id===undefined)return;const i=idx[y.id];if(i===undefined){out.push(y);idx[y.id]=out.length-1;R.add[lab]=(R.add[lab]||0)+1;return}
    const x=out[i];if(bkJ(x)===bkJ(y))return;if(bkTs(y)>bkTs(x)){out[i]=y;R.upd[lab]=(R.upd[lab]||0)+1}else R.kept[lab]=(R.kept[lab]||0)+1});return out}
function bkByDate(A,B,R,lab){const out=(A||[]).map(x=>x),idx={};out.forEach((x,i)=>{if(x)idx[x.d]=i});
  (B||[]).forEach(y=>{if(!y||!y.d)return;const i=idx[y.d];if(i===undefined){out.push(y);idx[y.d]=out.length-1;R.add[lab]=(R.add[lab]||0)+1}else if(bkJ(out[i])!==bkJ(y))R.kept[lab]=(R.kept[lab]||0)+1});
  return out.sort((a,b)=>a.d<b.d?-1:a.d>b.d?1:0)}
const bkUnion=(A,B)=>{const o=(A||[]).slice(),h=new Set(o.map(bkJ));(B||[]).forEach(x=>{const j=bkJ(x);if(!h.has(j)){h.add(j);o.push(x)}});return o};
/* v9.3 : objectif, défi du mois : reconnus par ce qu'ils visent ; atteint d'un côté = atteint. L'objectif atteint depuis la sauvegarde revenait en double, « pas atteint » */
const bkCible=(A,B,k)=>{const o=(A||[]).slice(),h=new Set(o.map(bkJ));(B||[]).forEach(y=>{if(!y||h.has(bkJ(y)))return;const x=o.find(z=>z&&k(z)===k(y));if(!x)o.push(y);else if(y.done&&!x.done)x.done=y.done});return o};
/* v9.3 : séances prévues. Celles qu'un programme a posées et que personne n'a touchées viennent du côté dont la version du programme est gardée (la plus récente) ; celles faites, déplacées ou passées restent des deux côtés.
   Les deux listes s'ajoutaient : deux séances prévues par jour après un programme changé, un programme arrêté qui revenait. Un programme qui n'est pas en cours n'a rien à venir (même règle que plDrop) */
function bkPlan(A,B,R){const nu=i=>i.st==='plan'&&!i.sid&&i.d===i.d0,K=i=>i.pid+'|'+i.tid+'|'+i.d0,U=L=>Object.fromEntries((L||[]).map(p=>[p.id,bkTs(p)])),ua=U(A.progs),ub=U(B.progs),progs=bkById(A.progs,B.progs,R,'p');
  progs.filter(p=>p.act).sort((x,y)=>(y.u||0)-(x.u||0)).slice(1).forEach(p=>{p.act=false});
  const it=bkById((A.it||[]).filter(i=>!(nu(i)&&ub[i.pid]>ua[i.pid])),(B.it||[]).filter(i=>!(nu(i)&&ua[i.pid]>=ub[i.pid])),R,'i'),off=new Set(progs.filter(p=>!p.act).map(p=>p.id)),vu=new Set(it.filter(i=>!nu(i)).map(K));
  return Object.assign(A,{progs,it:it.filter(i=>!(off.has(i.pid)&&!i.sid&&i.d>=TK&&['plan','skip'].includes(i.st))&&!(i.pid&&nu(i)&&vu.has(K(i))))})}
function bkMerge(cur,inc){const R={add:{},upd:{},kept:{}},m=JSON.parse(JSON.stringify(cur)),b=JSON.parse(JSON.stringify(inc));
  m.sessions=bkById(m.sessions,b.sessions,R,'s');m.rest=bkUnion(m.rest,b.rest).filter(k=>!m.sessions.some(s=>s.date===k));
  /* records : même id, sinon même nom et unité ; historiques réunis par date (même jour = la plus grande valeur) */
  m.recs=(m.recs||[]).slice();(b.recs||[]).forEach(r=>{const x=m.recs.find(q=>q.id===r.id)||m.recs.find(q=>q.name===r.name&&q.unit===r.unit);if(!x){m.recs.push(r);R.add.r=(R.add.r||0)+1;return}
    const H={};(x.hist||[]).forEach(h=>{H[h.d]=h.v});let ch=0;(r.hist||[]).forEach(h=>{if(H[h.d]===undefined||h.v>H[h.d]){H[h.d]=h.v;ch=1}});if(ch){x.hist=Object.keys(H).sort().map(d=>({d,v:H[d]}));R.upd.r=(R.upd.r||0)+1}});
  m.bw=bkByDate(m.bw,b.bw,R,'m');if(b.meas&&typeof b.meas==='object'){m.meas=m.meas&&typeof m.meas==='object'?m.meas:{};for(const k in b.meas)m.meas[k]=bkByDate(m.meas[k],b.meas[k],R,'m')}
  m.carnet=bkById(m.carnet,b.carnet,R,'n');if(Array.isArray(b.chals))m.chals=bkById(m.chals||[],b.chals,R,'c'); /* v8.3 : défis */m.goals=bkCible(m.goals,b.goals,g=>bkJ([g.ex,g.unit,+g.target]));m.deloads=bkUnion(m.deloads,b.deloads).sort();m.links=bkUnion(m.links,b.links);m.chalH=bkCible(m.chalH,b.chalH,c=>c.m||bkJ(c));
  m.presets=bkById(m.presets,b.presets,R,'p');m.tpls=bkUnion(m.tpls,b.tpls);m.fav=bkUnion(m.fav,b.fav);
  if(Array.isArray(b.exg)){m.exg=Array.isArray(m.exg)?m.exg:[];const h=new Set(m.exg.flatMap(g=>g[1]||[])); /* v9.3 : un exercice rangé ici dans un autre groupe y reste, il n'est plus listé deux fois */
    b.exg.forEach(g=>{const x=m.exg.find(y=>y[0]===g[0]),L=(g[1]||[]).filter(e=>!h.has(e)&&h.add(e));if(x)x[1].push(...L);else if(L.length)m.exg.push([g[0],L])})}
  if(b.tset&&typeof b.tset==='object')m.tset=Object.assign({},b.tset,m.tset); /* v9.3 : exercices en secondes ; un exercice ajouté par la fusion revenait en répétitions */
  if(b.notes&&typeof b.notes==='object'){m.notes=m.notes||{};for(const k in b.notes){if(!m.notes[k])m.notes[k]=b.notes[k];else if(m.notes[k]!==b.notes[k])R.kept.n=(R.kept.n||0)+1}}
  if(b.skills){m.skills=m.skills||{};for(const k in b.skills){m.skills[k]=m.skills[k]||{};for(const i in b.skills[k]){const a=m.skills[k][i],c=b.skills[k][i];if(!a||(c&&c<a))m.skills[k][i]=c}}}
  if(b.tests){m.tests=m.tests||{};for(const mk in b.tests){m.tests[mk]=m.tests[mk]||{};for(const x in b.tests[mk])if(m.tests[mk][x]===undefined)m.tests[mk][x]=b.tests[mk][x]}}
  if(b.lib&&typeof b.lib==='object'){m.lib=m.lib&&typeof m.lib==='object'?m.lib:{};for(const k in b.lib){const a=m.lib[k],c=b.lib[k];if(!c||typeof c!=='object')continue;if(!a){m.lib[k]=c;R.add.l=(R.add.l||0)+1}else if((+c.u||0)>(+a.u||0)){m.lib[k]=c;R.upd.l=(R.upd.l||0)+1}}} /* v8.2 : fiches d'exercices, la plus récente gagne */
  if(Array.isArray(b.eqOk)&&!(Array.isArray(m.eqOk)&&m.eqOk.length))m.eqOk=b.eqOk;
  if(b.exid&&typeof b.exid==='object'){m.exid=m.exid&&typeof m.exid==='object'?m.exid:{};const used=new Set(Object.values(m.exid));for(const k in b.exid)if(!m.exid[k]&&!used.has(b.exid[k])){m.exid[k]=b.exid[k];used.add(b.exid[k])}} /* v8.7 : identifiants d'exercices réunis */
  if(Array.isArray(b.bad))m.bad=bkUnion(m.bad,b.bad);
  if(b.cnt){m.cnt=m.cnt||{};for(const k in b.cnt)m.cnt[k]=Math.max(+m.cnt[k]||0,+b.cnt[k]||0)}
  /* nutrition : jours réunis, entrées du même moment réunies (même heure d'ajout = même entrée ; v9.3 : même renommée depuis, sinon l'aliment comptait deux fois) */
  if(b.nut&&typeof b.nut==='object'){m.nut=m.nut&&typeof m.nut==='object'?m.nut:{};const A=m.nut.days=m.nut.days||{};for(const d in (b.nut.days||{})){const y=b.nut.days[d]||{};if(!A[d]){A[d]=y;R.add.j=(R.add.j||0)+1;continue}
      for(const mo in y){if(!Array.isArray(y[mo]))continue;const L=A[d][mo]=Array.isArray(A[d][mo])?A[d][mo]:[];const seul=(Q,e)=>Q.filter(z=>z.t===e.t).length===1;y[mo].forEach(e=>{if(!L.some(z=>bkJ(z)===bkJ(e)||(e.t&&z.t===e.t&&(z.n===e.n||seul(L,e)&&seul(y[mo],e)))))L.push(e)})}}
    m.nut.pins=bkUnion(m.nut.pins,b.nut.pins);['my','meals'].forEach(k=>{if(Array.isArray(b.nut[k]))m.nut[k]=bkById(m.nut[k],b.nut[k],R,'j')});if(!m.nut.kG&&b.nut.kG)m.nut.kG=b.nut.kG;if(!m.nut.pG&&b.nut.pG)m.nut.pG=b.nut.pG;for(const k in b.nut)if(m.nut[k]===undefined)m.nut[k]=b.nut[k]}
  /* compléments : fiches par id, prises réunies (même prise des deux côtés = la plus récente), journal réuni */
  if(b.supp&&typeof b.supp==='object'){m.supp=m.supp&&typeof m.supp==='object'?m.supp:{};m.supp.list=bkById(m.supp.list,b.supp.list,R,'c');const LG=m.supp.log=m.supp.log||{};
    for(const d in (b.supp.log||{})){LG[d]=LG[d]||{};for(const k in b.supp.log[d]){const x=LG[d][k],y=b.supp.log[d][k];if(!x||bkTs(y)>bkTs(x))LG[d][k]=y}}
    m.supp.ev=bkUnion(m.supp.ev,b.supp.ev).sort((a,c)=>(a.t||0)-(c.t||0));for(const k in b.supp)if(m.supp[k]===undefined)m.supp[k]=b.supp[k]}
  /* récupération (v8.0) : jour par jour, la note la plus récente gagne */
  if(b.recov&&typeof b.recov==='object'){m.recov=m.recov&&typeof m.recov==='object'?m.recov:{};for(const k in b.recov){const x=m.recov[k],y=b.recov[k];if(!x){m.recov[k]=y;R.add.rc=(R.add.rc||0)+1}else if(bkTs(y)>bkTs(x)){m.recov[k]=y;R.upd.rc=(R.upd.rc||0)+1}}}
  /* planificateur (v7.7) : programmes et séances prévues par id, le plus récent gagne */
  if(b.plan&&typeof b.plan==='object')m.plan=bkPlan(m.plan&&typeof m.plan==='object'?m.plan:{},b.plan,R);
  /* v9.3 : Nutrition et Compléments, masqués ici sans avoir jamais servi, reviennent si la sauvegarde les montre : repas et prises fusionnés restaient invisibles, rappels compris */
  const n0=bkCount(cur),n1=bkCount(b),j=n1.j&&!n0.j,c=n1.c&&!n0.c,vu=!arr((b.tabs||{}).off).includes('nut');if((j||c)&&vu&&m.tabs)m.tabs.off=arr(m.tabs.off).filter(k=>k!=='nut');if(c&&b.suppOn!==false)m.suppOn=true;
  /* le reste (réglages, perso, compteurs…) : ce téléphone d'abord, la sauvegarde seulement si absent ici */
  for(const k in b)if(m[k]===undefined||m[k]===null||m[k]==='')m[k]=b[k];m.onb=!!(cur.onb||inc.onb);
  return {data:m,rep:R}}
/* ---- comparer avant d'importer (aperçu) ---- */
function bkDiff(cur,inc){const o={nw:0,same:0,dif:0},ids={};(cur.sessions||[]).forEach(s=>{ids[s.id]=bkJ(s)});(inc.sessions||[]).forEach(s=>{const x=ids[s.id];if(x===undefined)o.nw++;else if(x===bkJ(s))o.same++;else o.dif++});
  o.gone=(cur.sessions||[]).filter(s=>!(inc.sessions||[]).some(y=>y.id===s.id)).length;return o}
/* ---- appliquer : fusionner ou remplacer (sauvegarde automatique avant, annulable) ---- */
async function bkApply(mode,inc,fait){const cur=bkCopie(),lang=S.lang;if(!fait)await bkSnap('safe',mode);
  let data,rep=null;if(mode==='merge'){inc=exIdAlign(inc);const r=bkMerge(cur,inc);data=r.data;rep=r.rep} /* v8.7 : un exercice renommé ailleurs est reconnu par son identifiant */else data=JSON.parse(JSON.stringify(inc));
  data.lang=lang;data.onb=true;load(data);S.lang=lang;await save();bkAfterLoad();
  const nS=rep?(rep.add.s||0):0,msg=mode==='merge'?(nS?'Fusion terminée : '+nS+' séance'+(nS>1?'s':'')+' ajoutée'+(nS>1?'s':''):'Fusion terminée'):bkVide(cur)?'Données restaurées ✓':'Données remplacées';
  snack(msg,'Annuler',()=>{load(cur);S.lang=lang;save();bkAfterLoad();toast('Données d\'avant remises')},6000);return rep}
function bkAfterLoad(){try{applyAcc();applyIcon();plBoot()}catch(e){}try{route()}catch(e){}bkRender()} /* v9.3 : plBoot : une sauvegarde ancienne n'a plus rien de prévu ; le programme en cours est complété tout de suite, sans attendre la prochaine ouverture */
/* ---- écrans ---- */
const BKK={auto:'Automatique',safe:'Avant une modification',man:'Manuelle'},BKW={merge:'Avant une fusion',replace:'Avant un remplacement',restore:'Avant une restauration',noms:'Avant de réunir des noms d\'exercices'};
function bkWhen(t,abs){const d=new Date(t),k=key(d),hm=d.toLocaleTimeString(LOC(),{hour:'2-digit',minute:'2-digit'});return (!abs&&k===TK?'Aujourd\'hui':!abs&&k===key(add(T,-1))?'Hier':d.toLocaleDateString(LOC(),{day:'numeric',month:'short',year:d.getFullYear()===T.getFullYear()?undefined:'numeric'}))+' · '+hm}
function bkNTxt(n){if(!n)return '';const p=[n.s+' séance'+(n.s>1?'s':'')];if(n.r)p.push(n.r+' record'+(n.r>1?'s':''));if(n.m)p.push(n.m+' mesure'+(n.m>1?'s':''));return p.join(' · ')}
/* l'ancienne liste reste affichée le temps de relire les sauvegardes : sinon la page raccourcit un instant et l'écran remonte */
function bkRender(){const el=$('bk7');if(!el)return;const x=bkT('carnet-bkx'),lt=bkT('carnet-bkt'),days=x?Math.floor((Date.now()-x)/864e5):-1,cnt=bkCount(packData());
  el.innerHTML='<div class="bk7st'+(bkErr?' err':'')+'"><span class="bk7ic">'+ico(bkErr?'warn':'check')+'</span><div><b>'+(bkErr?'Enregistrement impossible sur ce téléphone':'Enregistré sur ce téléphone')+'</b>'
    +'<small>'+(lt?'Sauvegarde automatique : '+bkWhen(lt):'Sauvegarde automatique : bientôt')+'</small>'
    +'<small class="'+(cnt.s>=5&&(days<0||days>=30)?'bk7old':'')+'">'+(x?'Dernier fichier exporté : '+(days===0?'aujourd\'hui':days===1?'hier':'il y a '+days+' jours'):'Aucun fichier exporté pour l\'instant')+'</small></div></div>'+instWarn()
    +'<p class="note bk7tip">Un fichier de sauvegarde garde tout (séances, records, mesures, notes, nutrition, compléments, réglages). Range-le dans Fichiers, iCloud Drive ou Google Drive pour le retrouver sur un autre appareil.</p>'
    +'<div class="row bk7acts"><button type="button" class="btn" data-bk="exp">'+ico('dl')+' Exporter</button><button type="button" class="btn ghost" data-bk="imp">'+ico('ul')+' Importer</button></div><button type="button" class="btn ghost sm bk7enc" data-ckexp="1">Exporter avec un mot de passe</button>'
    +'<details class="bk7h" id="bk7h"'+(el._open?' open':'')+'><summary>Historique des sauvegardes</summary><div id="bk7l">'+(el._open&&$('bk7l')?$('bk7l').innerHTML:'<p class="note">Chargement…</p>')+'</div><button type="button" class="btn ghost sm" data-bk="now">Créer une sauvegarde maintenant</button></details>'+errHtml();
  if(el._open)bkHist()}
function bkHist(){const box=$('bk7l');if(!box)return;bkList().then(L=>{if(!L.length){box.innerHTML='<p class="note" data-h="1">Aucune sauvegarde automatique pour l\'instant : la première sera faite après ta prochaine modification.</p>';return}
  box.innerHTML='<div class="bk7list">'+L.map(o=>'<div class="bk7row"><div><b>'+esc(bkWhen(o.t))+'</b><small>'+esc(o.k==='safe'?(BKW[o.why]||BKK.safe):(BKK[o.k]||BKK.auto))+'</small><small>'+esc(bkNTxt(o.n))+'</small></div>'
    +'<div class="bk7ra"><button type="button" class="btn ghost sm" data-bkr="'+o.id+'">Restaurer</button><button type="button" class="ib" data-bkx="'+o.id+'" aria-label="Exporter cette sauvegarde">'+ico('dl')+'</button></div></div>').join('')+'</div>'})}
/* aperçu avant import / restauration */
let bkIn=null,bkOnbBack=0;
function bkPreview(p,srcLab){const inc=bkNorm(p.data);if(!inc){toast('Sauvegarde illisible');return}bkIn=inc;const cur=bkCopie(),vide=bkVide(cur),n=bkCount(inc),df=bkDiff(cur,inc),fd=d=>d?dLong(d):''; /* v9.3 : sur un téléphone neuf, « Fusionner », coché d'avance, laissait de côté thème, taille du texte, objectif de la semaine, minuteurs, et cachait Nutrition et Compléments */
  const row=(lab,v)=>v?'<li><span>'+lab+'</span><b>'+v+'</b></li>':'';
  openSheet('<h3>'+(srcLab||'Importer une sauvegarde')+'</h3>'+(p.meta&&p.meta.at?'<p class="findsub">'+esc('Fichier du '+bkWhen(Date.parse(p.meta.at),1))+(p.meta.v?'<span> · version '+esc(p.meta.v)+'</span>':'')+'</p>':'')
    +'<ul class="bk7cnt">'+row('Séances',n.s)+(n.s?'<li class="bk7sub"><span>'+esc(fd(n.d0)+' → '+fd(n.d1))+'</span></li>':'')+row('Records',n.r)+row('Mesures',n.m)+row('Notes',n.n)+row('Jours de nutrition',n.j)+row('Compléments',n.c)+row('Objectifs',n.g)+'</ul>'
    +(vide?'<p class="note">Rien n\'est encore noté sur ce téléphone : tout est repris, réglages compris.</p>':'<p class="bk7cmp"><b>Comparé à ce téléphone</b><span>'+df.nw+' séance'+(df.nw>1?'s':'')+' en plus</span><span>'+df.same+' déjà présente'+(df.same>1?'s':'')+'</span>'+(df.dif?'<span>'+df.dif+' différente'+(df.dif>1?'s':'')+'</span>':'')+(df.gone?'<span>'+df.gone+' seulement sur ce téléphone</span>':'')+'</p>'
    +'<div class="bk7ch"><button type="button" class="bk7opt on" data-bkm="merge"><b>Fusionner</b><small>Ajoute ce qui manque, ne supprime rien. Si une séance existe des deux côtés avec des différences, la version la plus récente est gardée (sinon celle de ce téléphone).</small></button>'
    +'<button type="button" class="bk7opt" data-bkm="replace"><b>Remplacer</b><small>Remplace toutes les données de ce téléphone par cette sauvegarde. Une sauvegarde automatique est faite juste avant.</small></button></div>')
    +'<p class="note">Ta langue reste celle de ce téléphone.</p><div class="acts"><button type="button" class="btn ghost" data-bk="close">Annuler</button>'+(vide?'<button type="button" class="btn" data-bk="go" id="bkGo" data-mode="replace" data-sure="1">Restaurer':'<button type="button" class="btn" data-bk="go" id="bkGo">Fusionner')+'</button></div>')}
function bkImport(){openSheet('<h3>Importer une sauvegarde</h3><p class="findsub">Choisis un fichier de sauvegarde (.json) ou colle un code de transfert. Tu verras ce qu\'il contient avant que quoi que ce soit change.</p>'
  +'<button type="button" class="btn big" data-bk="file">'+ico('ul')+' Choisir un fichier</button><p class="bk7or"><span>ou</span></p><textarea id="bk7c" rows="3" spellcheck="false" placeholder="Colle ici un code de transfert" aria-label="Code de transfert"></textarea>'
  +'<div class="acts"><button type="button" class="btn ghost" data-bk="paste">Coller</button><button type="button" class="btn" data-bk="code">Continuer</button></div>')}
function bkPick(){const i=document.createElement('input');i.type='file';i.accept='.json,application/json,text/plain';i.onchange=()=>{const f=i.files&&i.files[0];if(!f)return;if(f.size>40e6){toast('Fichier trop volumineux pour une sauvegarde de Carnet');return} /* v8.5 */const r=new FileReader();r.onload=async()=>{const p=await bkParse(r.result);if(!p){toast('Ce fichier n\'est pas une sauvegarde de Carnet');return}if(p.enc){ckAsk(p.enc);return}bkPreview(p)};r.readAsText(f)};i.click()}
async function bkFromText(t,srcLab){const p=await bkParse(t);if(!p){toast('Code de transfert invalide');return false}if(p.enc){ckAsk(p.enc);return true}bkPreview(p,srcLab);return true}
async function bkRestore(id){const d=await bkGet(id);if(!d){toast('Sauvegarde illisible');return}bkPreview({data:d,meta:{}},'Restaurer une sauvegarde');const m=document.querySelector('[data-bkm="replace"]');if(m)m.click()}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-bk],[data-bkm],[data-bkr],[data-bkx]');if(!b)return;const a=b.dataset.bk;
  if(b.dataset.bkm){document.querySelectorAll('.bk7opt').forEach(x=>x.classList.toggle('on',x===b));const g=$('bkGo');if(g){g.dataset.mode=b.dataset.bkm;g.textContent=b.dataset.bkm==='merge'?'Fusionner':'Remplacer';delete g.dataset.sure}return}
  if(b.dataset.bkr){bkRestore(b.dataset.bkr);return}
  if(b.dataset.bkx){const d=await bkGet(b.dataset.bkx);if(d)shareFile(new Blob([JSON.stringify({app:'carnet-de-seances',format:1,exported:new Date().toISOString(),appV:APP_V,data:d})],{type:'application/json'}),'carnet-sauvegarde-'+TK+'.json');return}
  if(a==='exp'){bkExport();const w=$('bkWarn');if(w&&w.classList.contains('soft'))w.remove();return}if(a==='imp'){bkImport();return}if(a==='file'){bkPick();return}if(a==='close'){closeSheet();if(bkOnbBack&&!S.onb){bkOnbBack=0;showOnb(0)}return}if(a==='wx'){const w=$('bkWarn');if(w)w.remove();return}
  if(a==='paste'){try{$('bk7c').value=await navigator.clipboard.readText()}catch(_){toast('Appuie longuement dans la case puis « Coller »')}return}
  if(a==='code'){bkFromText(($('bk7c')||{}).value);return}
  if(a==='now'){const id=await bkSnap('man','');toast(id?'Sauvegarde créée ✓':'Sauvegarde impossible sur ce téléphone');return}
  if(a==='go'){if(!bkIn)return;const mode=b.dataset.mode||'merge';if(mode==='replace'&&!b.dataset.sure){b.disabled=true;const sv=await bkSnap('safe','replace');b.disabled=false;b.dataset.sure='1';b.textContent=sv?'Confirmer le remplacement':'Remplacer sans sauvegarde';if(!sv)toast('Sauvegarde impossible sur ce téléphone');return}const inc=bkIn;bkIn=null;closeSheet();await bkApply(mode,inc,mode==='replace');return}});
document.addEventListener('toggle',e=>{if(e.target&&e.target.id==='bk7h'){const el=$('bk7');if(el)el._open=e.target.open;if(e.target.open)bkHist()}},true);
/* au démarrage : sauvegarde automatique si la dernière est ancienne ; données introuvables mais sauvegarde présente = proposer de la restaurer */
function bkBoot(hadLocal,illis){setTimeout(bkNudge,6000);if(!window.indexedDB)return;setTimeout(()=>bkSnap('auto'),4000);
  if((hadLocal&&!illis)||S.sessions.length)return;bkList().then(L=>{const P=L.filter(x=>x.n&&x.n.s>0),o=P.find(x=>passe(x.t))||P[0];if(!o&&!illis)return;const ob=$('onb');if(ob){ob.remove();bkOnbBack=1}const ins=$('inst');if(ins){ins.remove();bkOnbBack=1}if(!o){abimeSheet();return}
    openSheet('<h3>Données retrouvées</h3><p class="findsub">'+esc('Sauvegarde automatique · '+bkWhen(o.t))+'</p><p class="bk7nb">'+esc(bkNTxt(o.n))+'</p><p class="note">Ce téléphone n\'a plus tes données (stockage vidé ?). Tu peux les remettre maintenant.</p><div class="acts"><button type="button" class="btn ghost" data-bk="close">Plus tard</button><button type="button" class="btn" data-bkr="'+o.id+'">Voir et restaurer</button></div>')})}
/* rappel discret (au plus une fois par mois, à partir de 10 séances) d'exporter un fichier : sans cloud, c'est la copie de
   sécurité hors du téléphone. Petit message en bas (6 s), jamais par-dessus une autre fenêtre ; sinon on réessaie plus tard. */
function bkNudge(tr){const n=S.sessions.length,x=bkT('carnet-bkx'),r=bkT('carnet-bkn'),now=Date.now(),w=instRisk();if(w?now-r<7*864e5:n<10||now-x<30*864e5||now-r<30*864e5)return; /* v9.3 : iPhone, appli pas installée : l'installer d'abord, dès la première chose notée */
  const busy=$('onb')||$('inst')||$('hey')||$('bil')||$('rec6')||!$('snack').hidden||$('gsheet').classList.contains('open')||$('sheet').classList.contains('open');
  if(busy){if((tr||0)<4)setTimeout(()=>bkNudge((tr||0)+1),30000);return}
  bkLs('carnet-bkn',now);if(w){snack('Installe l\'appli pour ne rien perdre','Installer',()=>instShow(),8000);return}snack(x?'Ta sauvegarde date de plus d\'un mois':'Pense à exporter une sauvegarde','Exporter',bkExport,6000)}
