/* ===================== v9.0 : Progrès > Stats, première vue en trois cartes =====================
   Décision de Diego (2026-12-13) : trois indicateurs essentiels plutôt qu'une accumulation de statistiques.
   1. Évolution générale : exercices en progrès / stables / en baisse sur la période, comparée à la période d'avant
      (meilleure série : charge si l'exercice se fait avec une charge, sinon répétitions, ou secondes), les plus nets en clair,
      et les séries par semaine (aire).
   2. Records personnels : records battus sur la période (Progrès > Records), les derniers d'abord.
   3. Régularité : séances par semaine (barres ; par mois sur un an), moyenne comparée à la période d'avant.
   Tout le reste (filtres, mois, 12 semaines, progression par exercice, répartition, lieux et types) est rangé dans
   « Analyses détaillées », ouvert sur demande. Faits observés seulement, jamais de conseil. */
if(!EXTRA.includes('db9p'))EXTRA.push('db9p');
const DB9P={'30':['1 mois',30,'du dernier mois comparée au mois d\'avant'],'91':['3 mois',91,'des 3 derniers mois comparée aux 3 mois d\'avant'],'365':['1 an',365,'de la dernière année comparée à l\'année d\'avant']};
function db9Per(){const k=DB9P[S.db9p]?S.db9p:'91',n=DB9P[k][1];return {k,n,lab:DB9P[k][0],cmp:DB9P[k][2],from:key(add(T,-n+1)),pfrom:key(add(T,-2*n+1))}}
/* meilleure valeur d'un exercice sur une liste de lignes pfRows : charge, sinon répétitions, sinon secondes */
function db9Best(x,R){if(!R.length)return null;const tm=isTimed(x),kg=R.some(r=>r.kg>0);if(tm)return {k:'sec',v:Math.max(...R.map(r=>r.sec))};
  if(kg){const v=Math.max(...R.map(r=>r.kg));return {k:'kg',v,r:Math.max(...R.filter(r=>r.kg===v).map(r=>r.r))}}return {k:'r',v:Math.max(...R.map(r=>r.r))}}
function db9Evo(P){const out=[];progList().forEach(x=>{const R=pfRows(x),a=R.filter(r=>r.d>=P.pfrom&&r.d<P.from),b=R.filter(r=>r.d>=P.from);if(!a.length||!b.length)return;
  const A=db9Best(x,a),B=db9Best(x,b);if(!A||!B||A.k!==B.k)return;let d=B.v-A.v,rel=A.v?d/A.v:0,u=B.k==='kg'?'kg':B.k==='sec'?'s':'rép.',txt='';
  if(B.k==='kg'&&!d&&B.r!==A.r){d=B.r-A.r;rel=A.r?d/A.r/4:0;txt=(d>0?'+':'−')+fmtN(Math.abs(d))+' rép. à '+fmtN(B.v)+' kg'}
  else if(d)txt=(d>0?'+':'−')+fmtN(Math.abs(Math.round(d*10)/10))+' '+u+' ('+fmtN(A.v)+' → '+fmtN(B.v)+' '+u+')';
  out.push({x,d,rel,txt})});return out}
function db9Recs(P){const E=[];arr(S.recs).forEach(r=>{let m=0;arr(r.hist).slice().sort((a,b)=>a.d<b.d?-1:a.d>b.d?1:0).forEach((h,i)=>{const v=+h.v||0;if(i>0&&v>m&&h.d>=P.from)E.push({name:r.name,v,unit:r.unit,d:h.d,prev:m});if(v>m)m=v})});return E.sort((a,b)=>a.d<b.d?1:a.d>b.d?-1:0)}
function db9Reg(P){const L=fS(),cur=L.filter(s=>s.date>=P.from),prev=L.filter(s=>s.date>=P.pfrom&&s.date<P.from),wk=P.n/7,B=[];
  if(P.k==='365'){for(let i=11;i>=0;i--){const d=new Date(T.getFullYear(),T.getMonth()-i,1),mk=d.getFullYear()+'-'+pad(d.getMonth()+1);B.push({l:d.toLocaleDateString(LOC(),{month:'narrow'}),v:L.filter(s=>s.date.slice(0,7)===mk).length,cur:i===0})}}
  else{const w0=monday(T),n=Math.ceil(P.n/7);for(let i=n-1;i>=0;i--){const k=key(add(w0,-7*i)),e=key(add(w0,-7*i+6));B.push({l:dShort(k),v:L.filter(s=>s.date>=k&&s.date<=e).length,cur:i===0})}}
  const wn=L.filter(s=>s.date>=key(monday(T))).length;return {n:cur.length,avg:cur.length/wk,pavg:prev.length/wk,hasPrev:prev.length>0||L.some(s=>s.date<P.pfrom),B,wn}}
function db9Sets(P){const L=fS(),w0=monday(T),n=P.k==='365'?52:Math.ceil(P.n/7),pts=[];for(let i=n-1;i>=0;i--){const k=key(add(w0,-7*i)),e=key(add(w0,-7*i+6));let c=0;
  L.forEach(s=>{if(s.date<k||s.date>e)return;Object.entries(s.perf||{}).forEach(([x,p])=>{const z=Array.isArray(p.sets)&&p.sets.length?p.sets.filter(q=>(+q.r||+q.kg||+q.sec)&&q.t!=='w').length:+p.s||0;c+=z})});pts.push(c)}return pts}
/* petits graphiques : aire (séries par semaine) et barres (séances) ; texte équivalent pour les lecteurs d'écran */
function db9Area(pts,lab){const W=300,H=64,mx=Math.max(1,...pts),n=pts.length,X=i=>n>1?i*(W/(n-1)):W/2,Y=v=>H-4-(v/mx)*(H-12);if(!pts.some(v=>v>0))return '';
  const line=pts.map((v,i)=>(i?'L':'M')+X(i).toFixed(1)+' '+Y(v).toFixed(1)).join(' ');
  return '<div class="db9sv" data-db9g="s"><svg class="db9a" viewBox="0 0 '+W+' '+H+'" preserveAspectRatio="none" role="img" aria-label="'+esc(lab)+'"><path d="'+line+' L'+W+' '+H+' L0 '+H+' Z" class="ar"/><path d="'+line+'" class="ln" vector-effect="non-scaling-stroke"/></svg></div>'}
function db9Bars(B,lab){const mx=Math.max(1,...B.map(b=>b.v)),st=Math.max(1,Math.ceil(B.length/6)),n=B.length;return '<div class="db9b" data-db9g="r" role="img" aria-label="'+esc(lab)+'">'+B.map((b,i)=>'<span class="'+(b.cur?'cur':'')+'" style="--h:'+(b.v/mx*100).toFixed(1)+'%"><i></i><small>'+((n-1-i)%st===0?esc(b.l):'')+'</small></span>').join('')+'</div>'}
function db9Render(){const v=$('vGr');if(!v)return;let box=$('db9');if(!box){box=document.createElement('section');box.id='db9';box.className='panel wide db9';v.prepend(box)}
  const P=db9Per(),E=db9Evo(P),up=E.filter(e=>e.d>0),eq=E.filter(e=>e.d===0),dn=E.filter(e=>e.d<0),R=db9Recs(P),G=db9Reg(P),st=db9Sets(P),flt=S.fPl||S.fTy,more=v.classList.contains('more');
  const top=up.slice().sort((a,b)=>b.rel-a.rel).slice(0,3),w0=monday(T),wl=(n,i)=>i===n-1?'Cette semaine':'Semaine du '+dShort(key(add(w0,-7*(n-1-i))));
  DB9G={s:{v:st,t:i=>wl(st.length,i)+' : '+(st[i]?st[i]+' série'+(st[i]>1?'s':''):'aucune série')},
    r:{v:G.B.map(b=>b.v),t:i=>(P.k==='365'?(i===G.B.length-1?'Ce mois-ci':(d=>d.toLocaleDateString(LOC(),{month:'long',year:'numeric'}))(new Date(T.getFullYear(),T.getMonth()-(G.B.length-1-i),1))):wl(G.B.length,i))+' : '+(G.B[i].v?G.B[i].v+' séance'+(G.B[i].v>1?'s':''):'aucune séance')}};
  const c1='<article class="db9c"><h3>Évolution générale</h3>'+(E.length?'<p class="db9k"><b>'+up.length+'</b> en progrès<span>·</span><b>'+eq.length+'</b> stable'+(eq.length>1?'s':'')+'<span>·</span><b>'+dn.length+'</b> en baisse</p>'
      +(top.length?'<ul class="db9l">'+top.map(e=>'<li><span>'+esc(e.x)+'</span><b>'+esc(e.txt)+'</b></li>').join('')+'</ul>':'')
      +'<p class="db9n">'+esc('Meilleure série '+P.cmp+'.')+'</p>'
      :'<p class="db9n">'+esc('Pas encore de comparaison : il faut un exercice noté avec des chiffres sur les deux périodes (meilleure série '+P.cmp+').')+'</p>')
    +(st.some(x=>x>0)?'<div class="db9g"><small>Séries par semaine</small>'+db9Area(st,'Séries par semaine : '+st.join(', '))+'<p class="db9tip" data-db9t="s" aria-live="polite">'+esc(DB9G.s.t(st.length-1))+'</p></div>':'')+'</article>';
  const c2='<article class="db9c"><h3>Records personnels</h3>'+(R.length?'<p class="db9k"><b>'+R.length+'</b> record'+(R.length>1?'s':'')+' battu'+(R.length>1?'s':'')+' sur '+esc(P.lab)+'</p><ul class="db9l">'+R.slice(0,3).map(r=>'<li><span>'+esc(r.name)+'</span><b>'+esc(fmtN(r.v)+' '+unitL(r.unit)+(r.prev>0?' (avant '+fmtN(r.prev)+')':''))+'</b><small>'+esc(dLong(r.d))+'</small></li>').join('')+'</ul>'
      :'<p class="db9n">'+esc('Aucun record battu sur '+P.lab+'.')+'</p>')+'<button type="button" class="lnk db9go" data-go="records">Tous les records</button></article>';
  const d=G.avg-G.pavg,c3='<article class="db9c"><h3>Régularité</h3><p class="db9k"><b>'+fmtN(Math.round(G.avg*10)/10)+'</b> séance'+(G.avg>=2?'s':'')+' par semaine'+(G.hasPrev?'<em class="'+(Math.abs(d)<.05?'eq':d>0?'up':'dn')+'">'+esc(Math.abs(d)<.05?'pareil qu\'avant':(d>0?'+':'−')+fmtN(Math.round(Math.abs(d)*10)/10)+' par rapport à avant')+'</em>':'')+'</p>'
    +db9Bars(G.B,(P.k==='365'?'Séances par mois : ':'Séances par semaine : ')+G.B.map(b=>b.v).join(', '))+'<p class="db9tip" data-db9t="r" aria-live="polite">'+esc(DB9G.r.t(G.B.length-1))+'</p><p class="db9n">'+esc(G.n+' séance'+(G.n>1?'s':'')+' sur '+P.lab+' · cette semaine : '+G.wn)+'</p></article>';
  box.innerHTML='<div class="db9h"><h2 class="t">Ta progression</h2><div class="seg" role="group" aria-label="Période">'+Object.entries(DB9P).map(([k,z])=>'<button type="button" data-db9p="'+k+'" aria-pressed="'+(k===P.k)+'">'+z[0]+'</button>').join('')+'</div></div>'
    +(flt?'<p class="db9n">Filtre actif (lieu ou type) : voir les analyses détaillées.</p>':'')+'<div class="db9w">'+c1+c2+c3+'</div>'
    +'<button type="button" class="btn ghost db9m" data-db9m="1" aria-expanded="'+more+'">'+(more?'Masquer les analyses détaillées':'Analyses détaillées')+'</button>'}
function db9More(on){const v=$('vGr');if(!v)return;v.classList.toggle('more',on);try{localStorage.setItem('carnet-db9m',on?'1':'0')}catch(e){}db9Render()}
(function(){try{if(localStorage.getItem('carnet-db9m')==='1'){const v=$('vGr');if(v)v.classList.add('more')}}catch(e){}})();
document.addEventListener('click',e=>{const b=e.target.closest('[data-db9p],[data-db9m]');if(!b)return;if(b.dataset.db9p){S.db9p=b.dataset.db9p;save();db9Render();return}
  const on=!$('vGr').classList.contains('more');db9More(on);if(on){const n=$('db9').nextElementSibling;if(n)setTimeout(()=>n.scrollIntoView({block:'start',behavior:'smooth'}),60)}});
/* v9.1 : lire un graphique au doigt (toucher ou glisser le long du graphique : la semaine ou le mois et sa valeur s'affichent dessous) */
let DB9G={},db9P=null;
function db9Tip(k,i){const g=DB9G[k];if(!g||!g.v.length)return;i=Math.max(0,Math.min(g.v.length-1,i));const t=document.querySelector('[data-db9t="'+k+'"]');if(t)t.textContent=g.t(i);
  const w=document.querySelector('[data-db9g="'+k+'"]');if(!w)return;
  if(k==='r'){w.querySelectorAll(':scope>span').forEach((s,j)=>s.classList.toggle('sel',j===i));return}
  let d=w.querySelector('.db9dot');if(!d){d=document.createElement('i');d.className='db9dot';d.setAttribute('aria-hidden','true');w.appendChild(d)}const n=g.v.length,mx=Math.max(1,...g.v);
  d.style.left=(n>1?i/(n-1)*100:50)+'%';d.style.top=((64-4-(g.v[i]/mx)*(64-12))/64*100)+'%'}
function db9Pick(w,e){const k=w.dataset.db9g,g=DB9G[k];if(!g)return;const r=w.getBoundingClientRect(),n=g.v.length,x=Math.max(0,Math.min(1,(e.clientX-r.left)/(r.width||1)));db9Tip(k,k==='r'?Math.floor(x*n*.9999):Math.round(x*(n-1)))}
document.addEventListener('pointerdown',e=>{const w=e.target.closest&&e.target.closest('[data-db9g]');if(!w)return;db9P=w;db9Pick(w,e)});
document.addEventListener('pointermove',e=>{if(db9P&&(e.buttons||e.pointerType==='touch'))db9Pick(db9P,e)});
document.addEventListener('pointerup',()=>{db9P=null});document.addEventListener('pointercancel',()=>{db9P=null});
