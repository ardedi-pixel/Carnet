/* ===================== v9.1 : comportement d'appli mobile (cahier dev/brain/MOBILE-9-1.md) =====================
   1. Nombres : champs texte avec clavier numérique (inputmode) au lieu de type="number" ; la virgule française est acceptée
      partout et affichée en français, la valeur lue par l'appli a toujours un point (iOS vidait un type="number" tapé avec une virgule).
   2. Clavier ouvert : la feuille du bas se limite à la partie visible de l'écran, le champ actif et le bouton Enregistrer restent visibles.
   3. Touche « suivant » (enterkeyhint="next") : champ suivant, puis le clavier se ferme ; toucher une zone vide ferme le clavier.
   4. Réordonner au doigt (r9Drag) : poignée, liste compacte pendant le geste, défilement automatique près des bords,
      rien ne bouge si le geste est interrompu (appel, notification, geste du système).
   5. Vibration discrète quand le téléphone le permet (Android ; Safari ne la donne pas aux applis web).
   6. Gardes contre le double toucher (once9 ; v9.3 : deuxième toucher tombé sur autre chose) et contrôle que la séance est bien écrite sur le téléphone (m9Saved). */
const M9V=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value');
function m9En(){try{return S&&S.lang==='en'}catch(e){return false}}
const m9Show=v=>{v=v===null||v===undefined?'':String(v);return m9En()?v.replace(',','.'):v.replace('.',',')};
function m9Dec(el){if(el.__m9||!M9V||!M9V.get)return;el.__m9=1;const raw=M9V.get.call(el);
  Object.defineProperty(el,'value',{configurable:true,get(){return M9V.get.call(this).replace(/\s+/g,'').replace(',','.')},set(v){M9V.set.call(this,m9Show(v))}});
  if(raw&&/[.,]/.test(raw))M9V.set.call(el,m9Show(raw))}
/* v9.3 : une rangée qui défile de côté le montre, son bord s'estompe tant qu'il reste quelque chose derrière. Avant, selon la largeur, la suite tombait juste hors de l'écran et rien ne le disait :
   à 390 px le thème « Hiver », à 393 px la plus grande taille de texte, à 430 px deux onglets de Compléments. Et chaque rangée redessinée montre son choix actif (rowSel) : dans le calendrier
   des compléments, le filtre touché en bout de rangée repartait hors de l'écran */
const RANG='.mz8m,.nb8c,.nb8ec,.nq8c,.sk8pick,#apEd .thg,#apEd .sws,#apEd .chips',rgBd=r=>{const g=r.scrollLeft;r.classList.toggle('rgG',g>4);r.classList.toggle('rgD',r.scrollWidth-r.clientWidth-g>4)},
  rgRO=new ResizeObserver(L=>L.forEach(e=>rgBd(e.target))),rang=r=>{rgRO.observe(r);rowSel(r)};
document.addEventListener('scroll',e=>{const r=e.target;if(r.nodeType===1&&r.matches(RANG))rgBd(r);if(r.id==='gbox'){const d=Math.max(0,Math.min(41,r.scrollTop));if(d!==r._d)r.style.setProperty('--d',(r._d=d)+'px')}},{capture:true,passive:true}); /* v9.5, feuille qui défile : la bande du haut descend d'autant, le contenu passe dessous et non sous la croix */
function m9Scan(r){if(!r||!r.querySelectorAll)return;if(r.matches&&r.matches(RANG))rang(r);r.querySelectorAll(RANG).forEach(rang);if(r.matches&&r.matches('input[inputmode="decimal"]'))m9Dec(r);r.querySelectorAll('input[inputmode="decimal"]').forEach(m9Dec)}
/* tout ce qui est redessiné passe ici ; v9.3 : une carte redessinée toute seule range aussi ses longues explications derrière leur « i » (elles se dépliaient et poussaient les boutons) */
try{new MutationObserver(L=>{let neuf=0;L.forEach(m=>m.addedNodes.forEach(n=>{if(n.nodeType===1){m9Scan(n);neuf=1}}));if(neuf)helpify()}).observe(document.documentElement,{childList:true,subtree:true})}catch(e){}
m9Scan(document.body);
/* ---- vibration et double toucher ---- */
function hap9(ms){try{if(navigator.vibrate&&!document.documentElement.classList.contains('rm'))navigator.vibrate(ms||8)}catch(e){}}
/* v9.3 : ce qui est tapé (note, brouillon de séance ou de programme) s'écrit à la fin de la frappe, ou tout de suite si l'appli passe en arrière-plan ou si la saisie
   est fermée (avant : dans la demi-seconde, le dernier mot était perdu). tard(f,0) : plus rien à écrire ; tardNow(f) : écrire maintenant ce qui attend */
const TARD=new Set(),tard=(f,ms)=>{TARD.add(f);clearTimeout(f._t);f._t=ms&&setTimeout(()=>{f._t=0;f()},ms)},tardNow=f=>{if(f._t){tard(f,0);f()}};
document.addEventListener('visibilitychange',()=>{if(document.hidden&&!window.CARNET_WIPED)TARD.forEach(tardNow)});
/* performance.now() : un temps écoulé, que l'heure du téléphone ne change pas (v9.3 : horloge reculée, le bouton ne répondait plus jusqu'à l'heure d'avant) */
function once9(k,ms){const n=performance.now(),T9=once9.t=once9.t||{};if(n-(T9[k]||-1e9)<(ms||900))return false;T9[k]=n;return true}
/* v9.3 : le deuxième toucher d'un double toucher tombait sur ce que le premier venait d'ouvrir ou de fermer (un type de séance coché, une prise notée) ou sur la
   confirmation (« touche encore pour supprimer »). Il est ignoré, sauf sur le même bouton : un « + » touché vite compte à chaque fois. Un chiffre qui change (quantité, rang dans la liste) ne fait pas un autre bouton */
(function(){let n=0,p=null;addEventListener('pointerdown',()=>{n++},true);
  const quoi=t=>{const b=t.closest('button,a,label,summary,input,select,textarea,[role=button]');return b?(b.tagName+b.id+JSON.stringify(b.dataset)+(b.getAttribute('aria-label')||b.textContent)).replace(/\d+/g,''):t.matches('.sheet')?'#':''};
  addEventListener('click',e=>{if(!e.isTrusted||!e.detail||(p&&p.n===n))return;const q={n,t:e.timeStamp,x:e.clientX,y:e.clientY,s:quoi(e.target)};
    if(p&&p.s&&q.s!==p.s&&q.t-p.t<350&&Math.abs(q.x-p.x)<24&&Math.abs(q.y-p.y)<24){e.preventDefault();e.stopImmediatePropagation()}else p=q},true)})();
/* la séance est-elle vraiment écrite sur ce téléphone ? (relue dans le stockage après l'enregistrement) */
function m9Saved(id){try{const d=JSON.parse(localStorage.getItem('carnet-seances')||'null');return !!(d&&Array.isArray(d.sessions)&&d.sessions.some(s=>s&&s.id===id))}catch(e){return false}}
/* ---- clavier ouvert : feuilles limitées à la partie visible ---- */
const m9Typing=()=>{const a=document.activeElement;return !!a&&(a.tagName==='TEXTAREA'||(a.tagName==='INPUT'&&!/^(checkbox|radio|button|submit|range|color|file|date|time|month|week|datetime-local)$/.test(a.type)))};
(function(){const vv=window.visualViewport,R=document.documentElement;if(!vv)return;let raf=0;
  function keep(){const a=document.activeElement,box=a&&a.closest&&a.closest('.sheet.open .box');if(!box||!m9Typing())return;const b=box.getBoundingClientRect(),r=a.getBoundingClientRect(),ac=box.querySelector(':scope>.acts'),foot=ac?ac.getBoundingClientRect().height:0;
    if(r.top<b.top+8||r.bottom>b.bottom-foot-8)box.scrollTop+=r.top-(b.top+Math.max(12,(b.height-foot)/3))}
  function up(){raf=0;const kb=innerHeight-vv.height>120&&m9Typing();
    if(kb){R.style.setProperty('--vvh',Math.round(vv.height)+'px');R.style.setProperty('--vvt',Math.round(vv.offsetTop)+'px');R.classList.add('kb9');keep()}
    else if(R.classList.contains('kb9')){R.classList.remove('kb9');R.style.removeProperty('--vvh');R.style.removeProperty('--vvt')}}
  const q=()=>{if(!raf)raf=requestAnimationFrame(up)};vv.addEventListener('resize',q);vv.addEventListener('scroll',q);
  document.addEventListener('focusin',()=>{q();setTimeout(q,320)});document.addEventListener('focusout',()=>setTimeout(q,160))})();
/* ---- « suivant » sur le clavier, toucher une zone vide pour le fermer ---- */
document.addEventListener('keydown',e=>{if(e.key!=='Enter'||e.isComposing)return;const t=e.target;if(!t||!t.matches||!t.matches('input[enterkeyhint="next"]'))return;e.preventDefault();
  const sc=t.closest('.box,main,section')||document.body,L=[...sc.querySelectorAll('input,textarea')].filter(x=>!x.disabled&&!x.readOnly&&x.offsetParent&&!/^(checkbox|radio|button|submit|range|hidden|date|file)$/.test(x.type)),n=L[L.indexOf(t)+1];
  if(n){try{n.focus({preventScroll:false})}catch(err){n.focus()}if(n.select)try{n.select()}catch(err){}}else t.blur()});
(function(){let p0=null;document.addEventListener('pointerdown',e=>{p0=m9Typing()&&e.isPrimary?{x:e.clientX,y:e.clientY,t:e.target}:null},true);
  document.addEventListener('pointerup',e=>{const p=p0;p0=null;if(!p||Math.abs(e.clientX-p.x)>10||Math.abs(e.clientY-p.y)>10)return;const t=p.t;
    if(!t||!t.closest||t.closest('input,textarea,select,button,a,label,summary,[role=button],[tabindex],[contenteditable],[data-s9drag],[data-pldrag],.chip,.btn'))return;
    const a=document.activeElement;if(a&&a.blur)a.blur()},true)})();
/* ---- réordonner au doigt ----
   o = {h: poignée, it: élément déplacé, items: ()=>[éléments dans l'ordre], wrap: parent qui reçoit la classe compacte,
        drop:(de,vers)=>void (seulement si le doigt est levé normalement)} */
let R9=null;
function r9Drag(e,o){if(R9||(e.button!==undefined&&e.button>0))return;e.preventDefault();const L=o.items(),i=L.indexOf(o.it);if(i<0||L.length<2)return;
  const sc=o.it.closest('.box')||document.scrollingElement,r0=o.it.getBoundingClientRect(),off=e.clientY-r0.top;
  o.wrap.classList.add('r9on');document.documentElement.classList.add('r9drag');o.it.classList.add('r9it');
  /* la liste devient compacte : on garde la carte sous le doigt */
  const r1=o.it.getBoundingClientRect(),h=r1.height,g=Math.max(10,Math.min(off,h-10));sc.scrollTop+=r1.top-(e.clientY-g);
  const N0=o.it.getBoundingClientRect().top,S0=sc.scrollTop;
  /* barres collées (bouton Enregistrer en bas, titre en haut) : le défilement automatique démarre à leur bord, pas au bord de l'écran */
  const stk=sc===document.scrollingElement?[]:[...sc.querySelectorAll('*')].filter(x=>{const p=getComputedStyle(x).position;return p==='sticky'||p==='fixed'});
  R9={o,i,to:i,sc,g,N0,S0,stk,y:e.clientY,id:e.pointerId,h:o.h,raf:0,y0:r0.top};try{o.h.setPointerCapture(e.pointerId)}catch(err){}hap9(10);r9Move();R9.raf=requestAnimationFrame(r9Tick)}
function r9Move(){const d=R9;if(!d)return;const nat=d.N0-(d.sc.scrollTop-d.S0);d.o.it.style.transform='translateY('+(d.y-d.g-nat)+'px)';
  const L=d.o.items();let to=d.i;L.forEach((r,j)=>{if(j===d.i)return;const b=r.getBoundingClientRect(),m=b.top+b.height/2;if(j<d.i&&d.y<m)to=Math.min(to,j);if(j>d.i&&d.y>m)to=Math.max(to,j)});
  if(to!==d.to){d.to=to;hap9(5)}L.forEach((r,j)=>{r.classList.toggle('r9a',j===to&&to<d.i);r.classList.toggle('r9b',j===to&&to>d.i)})}
function r9Tick(){const d=R9;if(!d)return;const vv=window.visualViewport,sr=d.sc===document.scrollingElement?{top:0,bottom:innerHeight}:d.sc.getBoundingClientRect(),
    z=64;let top=Math.max(sr.top,0),bot=Math.min(sr.bottom,vv?vv.height+vv.offsetTop:innerHeight),v=0;const mid=(top+bot)/2;
  for(const x of d.stk){const q=x.getBoundingClientRect();if(q.height<1||q.height>(bot-top)/2)continue;if(q.top>mid)bot=Math.min(bot,q.top);else if(q.bottom<mid)top=Math.max(top,q.bottom)}
  if(d.y<top+z)v=-Math.min(22,Math.ceil((top+z-d.y)/z*16));else if(d.y>bot-z)v=Math.min(22,Math.ceil((d.y-(bot-z))/z*16));
  /* jamais au-delà de la liste : on s'arrête quand la première ou la dernière carte est en vue */
  if(v){const L=d.o.items().filter(x=>x!==d.o.it);if(L.length){const a=L[0].getBoundingClientRect().top,b=L[L.length-1].getBoundingClientRect().bottom;
    if(v>0)v=Math.max(0,Math.min(v,Math.ceil(b-(bot-z/2))));else v=Math.min(0,Math.max(v,Math.floor(a-(top+z/2))))}}
  if(v){const s=d.sc.scrollTop;d.sc.scrollTop+=v;if(d.sc.scrollTop!==s)r9Move()}d.raf=requestAnimationFrame(r9Tick)}
function r9End(ok){const d=R9;if(!d)return;R9=null;cancelAnimationFrame(d.raf);try{d.h.releasePointerCapture(d.id)}catch(err){}
  d.o.it.style.transform='';d.o.it.classList.remove('r9it');d.o.items().forEach(r=>r.classList.remove('r9a','r9b'));d.o.wrap.classList.remove('r9on');document.documentElement.classList.remove('r9drag');
  if(ok&&d.to!==d.i){hap9(12);d.o.drop(d.i,d.to,d.y-d.g)}else if(d.o.back)d.o.back(d.y0)}
document.addEventListener('pointermove',e=>{if(!R9||e.pointerId!==R9.id)return;e.preventDefault();R9.y=e.clientY;r9Move()},{passive:false});
document.addEventListener('pointerup',e=>{if(R9&&e.pointerId===R9.id)r9End(true)});
document.addEventListener('pointercancel',e=>{if(R9&&e.pointerId===R9.id)r9End(false)});
document.addEventListener('keydown',e=>{if(R9&&e.key==='Escape')r9End(false)});
addEventListener('blur',()=>{if(R9)r9End(false)});document.addEventListener('visibilitychange',()=>{if(document.hidden&&R9)r9End(false)});
/* la place gardée après un déplacement : la carte reste là où était le doigt, puis un bref surlignage */
function r9Land(el,y){if(!el)return;const sc=el.closest('.box')||document.scrollingElement;if(y!==null&&y!==undefined)sc.scrollTop+=el.getBoundingClientRect().top-y;
  else{const r=el.getBoundingClientRect(),b=sc===document.scrollingElement?{top:0,bottom:innerHeight}:sc.getBoundingClientRect();if(r.top<b.top||r.bottom>b.bottom)sc.scrollTop+=r.top-b.top-(b.bottom-b.top)/3}
  el.classList.add('fl');setTimeout(()=>el.classList.remove('fl'),650)}
